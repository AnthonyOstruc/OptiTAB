# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Le système solaire » (physique-chimie 5e, notion 555).

Rapports de diamètres recalculés et comparés aux astres dessinés à la même échelle (Soleil, Jupiter, Terre ;
Neptune et Mercure ; Saturne et Terres ; Ganymède et Mercure) ; conversions ua ↔ millions de km et ordre des
distances en fractions exactes ; tours d'Uranus ; positions du trajet de la sonde ; queues des comètes opposées au
Soleil ; anneaux de Saturne cachés derrière la planète ; égalités chiffrées recalculées. Données absentes du cours,
des exercices et de la fiche ; aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet ».

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def calc(tex):
    t_ = tex.replace("{,}", ".").replace("~", "").replace(BS + ",", "").replace(BS + "times", "*").replace(BS + "div", "/")
    t_ = re.sub(r"\s*(kW|W)\b", "", t_).replace("−", "-").strip()
    if not t_ or not re.fullmatch(r"[\d.\s+\-*/()]+", t_):
        return None
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", t_.replace(" ", "")), {"Fr": Fr})


def egalites(texte):
    for m_ in formules(texte):
        if "=" in m_:
            vals = [v_ for v_ in (calc(p_) for p_ in m_.split("=")) if v_ is not None]
            if len(vals) >= 2:
                yield m_, all(v_ == vals[0] for v_ in vals)


def textes_fig(nom):
    return re.findall(r"\{((?:[^{}]|\{[^{}]*\}|\{(?:[^{}]|\{[^{}]*\})*\})*)\};", FIG.get(nom, ""))


def en_w(v, u):
    return Fr(str(v)) * (1000 if u == "kW" else 1)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] and "on obtient" in q_["explication"] for q_ in V.QUESTIONS),
     "chaque corrigé renvoie à son schéma et conclut par « on obtient »")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


lettres = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = [q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
        t_ += textes_fig(q_.get("figure") or "") + textes_fig(q_["figure_corrige"])
        if any(lettres_ad(x_) for x_ in t_):
            lettres.append(q_["id"])
V.ok(not lettres, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {lettres}")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
V.ok({q_["type"] for q_ in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions sont présents")
etapes_mal = [e_ for q_ in V.QUESTIONS if q_["type"] == "ordre" for e_ in q_["etapes"]
              if not (e_.endswith(".$") if e_.endswith("$") else e_.endswith("."))]
V.ok(not etapes_mal, f"étapes à ranger : point final dans la formule ou après le texte {etapes_mal}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_557.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_495.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P7)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P7[0:3], P7[3:6]],
     "5e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les six parties")
ordre_p = [P7.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and ordre_p == sorted(ordre_p) and set(ordre_p) == set(range(6)),
     f"l'épreuve a 8 questions, toutes les parties, dans l'ordre du cours {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if "$" in q_["theme"]], "thèmes en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(BS + "frac" not in tout_quiz, "aucune \\frac")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def dans(d_, texte):
    return re.search(r"(?<!\w)%s(?!\w)" % re.escape(d_.lower()), texte.lower()) is not None


DONNEES = ["Jules", "Yasmine", "Bastien", "Inaya", "Margot", "Noémie", "Malo", "Sofiane", "Clément", "Romane", "Léna",
           "Hirondelle", "Ganymède", "1781", "affiche", "panneau", "sonde"]
absentes = [d for d in DONNEES if not dans(d, enonces + " " + " ".join(q_["theme"] for q_ in V.QUESTIONS)
                                             + " " + " ".join(t_ for k_ in FIG if k_.endswith("_enonce") for t_ in textes_fig(k_)))]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Titan", "Halley", "Apollo", "planètes naines"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
toutes = [(i_, m_, j_) for i_, t_ in textes for m_, j_ in egalites(t_)]
V.ok(len(toutes) >= 10, f"{len(toutes)} égalités chiffrées relues")
fausses = [(i_, m_) for i_, m_, j_ in toutes if not j_]
V.ok(not fausses, f"aucune égalité chiffrée fausse {fausses}")

D_, PL, UA = FM.D, FM.PL, FM.UA_KM
GEOM = FM.GEOM
V.ok(UA == 150, "1 ua ≈ 150 millions de km (valeur du cours)")


def mkm(v, u):
    return Fr(str(v)) * (UA if u == "ua" else 1)


# ================================================================ quiz 1
V.titre("Quiz 1 : le Soleil, les planètes, tailles et distances")
V.cle(Q["a1"], [c_.startswith("Elle renvoie la lumière du Soleil") for c_ in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
rs_rt = GEOM["a2"]["rs"] / GEOM["a2"]["rt"]
rj_rt = GEOM["a2"]["rj"] / GEOM["a2"]["rt"]
V.ok(abs(rs_rt - FM._c.SOLEIL_D / PL["Terre"]["diam"]) < 0.5 and abs(rj_rt - PL["Jupiter"]["diam"] / PL["Terre"]["diam"]) < 0.05,
     f"a2 : Soleil, Jupiter et Terre à la même échelle (rapports {rs_rt:.1f} et {rj_rt:.1f})")
V.ok(round(FM._c.SOLEIL_D / PL["Terre"]["diam"], -1) == 110 and round(PL["Jupiter"]["diam"] / PL["Terre"]["diam"]) == 11,
     "a2 : « environ 110 fois » et « environ 11 fois » recalculés")
n3 = Fr(D_["a3"]["Neptune"], D_["a3"]["Mercure"])
V.saisies(Q["a3"], round(n3))
V.ok(round(n3) == 10 and GEOM["a3"] == 10 and abs(FM.RN3 / FM.RM3 - float(n3)) < 1e-9,
     f"a3 : {float(n3):.2f} ≈ 10 ; 10 Mercure dessinées dans Neptune, même échelle")
V.ok({"44300", "54100"} <= set(Q["a3"]["refusees"]) and 49200 - 4900 == 44300 and 49200 + 4900 == 54100,
     "a3 : la différence et la somme sont refusées")
rang4 = [n_ for n_, v_, u_ in sorted(D_["a4"], key=lambda t_: mkm(t_[1], t_[2]))]
V.ok(rang4 == ["Vénus", "La ceinture d’astéroïdes", "Uranus", "Pluton"]
     and all(n_.split()[-1].lower() in e_.lower() for n_, e_ in zip(rang4, Q["a4"]["etapes"])), f"a4 : ordre recalculé {rang4}")
V.ok(FM.A4_AFFICHE != rang4 and sorted(FM.A4_AFFICHE) == sorted(rang4), "a4 : le carnet de l'énoncé n'est pas déjà rangé")
V.ok(all(n_ in FIG["a4_enonce"] or n_ == "La ceinture d’astéroïdes" for n_ in rang4) and "d’astéroïdes" in FIG["a4_enonce"],
     "a4 : les quatre relevés figurent dans l'énoncé")
A5 = D_["a5"]
sch = FM._c.SCH
V.ok(sch[5][0] / sch[2][0] < 3 < A5["Saturne"] / A5["Terre"], "a5 : sur l'affiche, Saturne n'est pas 9,5 fois plus loin que la Terre")
V.cle(Q["a5"], [sch[5][0] / sch[2][0] < 3, round(Fr(str(A5["Jupiter"])) / A5["Terre"]) == 5,
                PL["Jupiter"]["ua"] < PL["Mars"]["ua"], mkm(A5["Saturne"], "ua") > 1000, mkm(A5["Mercure"], "ua") == Fr(60, 10 ** 6)])

# ================================================================ quiz 2
V.titre("Quiz 2 : mouvements, Lune et pièges")
V.cle(Q["b1"], [c_ == "La Terre tourne sur elle-même." for c_ in Q["b1"]["choix"]])
V.ok(FIG["b1_enonce"].index("{est}") < FIG["b1_enonce"].index("{ouest}") and "matin" in FIG["b1_enonce"],
     "b1 : face au sud, l'est (matin) à gauche, l'ouest (soir) à droite")
V.vf(Q["b2"], True)
B3 = D_["b3"]
tours = (B3["annee"] - B3["decouverte"]) // B3["periode"]
V.saisies(Q["b3"], tours)
V.ok(tours == 2 and GEOM["b3"] == [1781, 1865, 1949, 2033] and "3" in Q["b3"]["refusees"], "b3 : 219 ans = 2 tours de 84 ans (+ 51 ans) ; 3 refusé")
CLE4 = {"La Lune": "Satellite", "Une comète": "glace", "Un astéroïde": "rocheux", "Une étoile filante": "brûle"}
V.ok(all(CLE4[g_] in d_ for g_, d_ in zip(Q["b4"]["gauche"], Q["b4"]["droite"])), "b4 : chaque objet face à sa description")
V.cle(Q["b5"], [False, True, False, D_["b5"] * UA == 300, False])

# ================================================================ épreuve
V.titre("Épreuve : le voyage de la sonde Hirondelle")
X = D_["x"]
V.ok(all(f"${FM.nb(X[k_])}$" in EXO["contexte"] for k_ in ("saturne_km", "saturne_d", "terre_d", "mercure_d", "ganymede_d", "ans")),
     "contexte : toutes les données de l'épreuve (relevé)")
V.cle(EQ["x1"], [c_.startswith("Saturne est une planète gazeuse") for c_ in EQ["x1"]["choix"]])
V.ok(PL["Saturne"]["type"].startswith("gaz"), "x1 : Saturne est gazeuse (relevé du cours)")
n2 = Fr(X["saturne_d"], X["terre_d"])
V.cle(EQ["x2"], [c_ == f"Environ ${round(n2)}$." for c_ in EQ["x2"]["choix"]])
V.ok(round(n2) == 9 and GEOM["x2"] == 9, f"x2 : {float(n2):.2f} ≈ 9 ; 9 Terres dessinées")
ua3 = Fr(X["saturne_km"], UA)
V.saisies(EQ["x3"], Fr(round(ua3 * 10), 10))
V.ok(Fr(round(ua3 * 10), 10) == Fr("9.5") and str(X["saturne_km"] * UA) in EQ["x3"]["refusees"], f"x3 : 1 430 ÷ 150 = {float(ua3):.3f} ≈ 9,5 ; le piège × 150 est refusé")
POS = FM.POS4
V.cle(EQ["x4"], [POS["Terre"] < FM.CEINTURE[0] and FM.CEINTURE[1] < POS["Jupiter"], POS["Terre"] < POS["Mars"] < POS["Saturne"],
                 X["saturne_km"] - UA > 1000, POS["Terre"] < POS["Vénus"], max(p_["ua"] for p_ in PL.values()) == PL["Saturne"]["ua"]])
V.vf(EQ["x5"], X["ans"] * 365 > 2500)
V.cle(EQ["x6"], [c_.startswith("Près du Soleil, la glace") for c_ in EQ["x6"]["choix"]])
xs_ = -FM.EC
ok6 = True
for t_, ang in zip((150, 210), GEOM["x6"]):
    x_, y_ = FM.EA * math.cos(math.radians(t_)), FM.EB * math.sin(math.radians(t_))
    vers_soleil = math.degrees(math.atan2(-y_, xs_ - x_))
    ok6 = ok6 and abs(ang - vers_soleil) < 1e-6
V.ok(ok6 and abs(FM.EC - math.sqrt(FM.EA ** 2 - FM.EB ** 2)) < 1e-9, "x6 : Soleil au foyer ; queues orientées à l'opposé du Soleil")
CLE7 = ["renvoie", "millions", "rotation", "pas respectées"]
V.ok(all(c_ in d_ for c_, d_ in zip(CLE7, EQ["x7"]["droite"])), "x7 : chaque phrase fausse face à sa correction")
V.vf(EQ["x8"], False)
V.ok(X["ganymede_d"] > X["mercure_d"] and abs(GEOM["x8"][0] / GEOM["x8"][1] - X["ganymede_d"] / X["mercure_d"]) < 1e-9,
     "x8 : Ganymède plus gros que Mercure, dessinés à la même échelle")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert de réponse")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")
anneau_plein = [k_ for k_ in FIG if re.search(r"brown!50!black,line width=0\.7pt\] \([^)]*\) ellipse", FIG[k_])]
avec_anneau = [k_ for k_ in FIG if "arc[start angle=0,end angle=180" in FIG[k_]]
V.ok(not anneau_plein and {"a2_enonce", "a5_enonce", "x_contexte", "x1_corrige", "x3_corrige"} <= set(avec_anneau),
     f"anneaux de Saturne : moitié arrière cachée par la planète ({len(avec_anneau)} figures)")
V.ok(not any(m_ in " ".join(textes_fig(k_)) for k_ in ENONCES | {"x_contexte"} for m_ in ("gazeuse", "satellite", "rotation", "renvoie"))
     and "9{,}5" not in FIG["x_contexte"], "énoncés et contexte : aucune réponse écrite (9,5 ua seulement sur l'affiche, comme donnée)")

V.fin()
