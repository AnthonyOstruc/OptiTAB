# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Décrire un mouvement » (physique-chimie 5e, notion 556).

Trajectoires et chronophotographies relues depuis leurs positions (figures.TRAJ_A3, CHR_A4, GOLF_A5, ARRIVEE, piste) :
forme recalculée (points alignés, sur un même cercle, ou autre courbe) et évolution des écarts (égaux, croissants,
décroissants), comparées aux clés ; vitesses moyennes, conversions (÷ 3,6 ou × 3,6) et rangs recalculés en fractions
exactes ; égalités chiffrées recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé
A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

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
cours = (dossier / "cours_558.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_496.txt").read_text(encoding="utf-8")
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


DONNEES = ["Hugo", "Maya", "Malik", "Nina", "Jade", "Elio", "Margaux", "télécabine", "escalier roulant", "tramway", "carrousel",
           "robinet", "papillon", "luge", "curling", "kayak", "golf", "refuge", "drone", "moto", "rollers", "trottinette", "cheval",
           "lac", "piste cyclable", "joggeur"]
absentes = [d for d in DONNEES if not dans(d, enonces + " " + " ".join(q_["theme"] for q_ in V.QUESTIONS)
                                             + " " + " ".join(t_ for k_ in FIG if k_.endswith("_enonce") for t_ in textes_fig(k_)))]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["quai", "ascenseur", "tapis roulant", "grande roue", "bowling", "sprinteur", "TGV", "bus", "guépard", "skateur"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
toutes = [(i_, m_, j_) for i_, t_ in textes for m_, j_ in egalites(t_)]
V.ok(len(toutes) >= 8, f"{len(toutes)} égalités chiffrées relues")
fausses = [(i_, m_) for i_, m_, j_ in toutes if not j_]
V.ok(not fausses, f"aucune égalité chiffrée fausse {fausses}")

# ================================================================ outils de géométrie (indépendants de figures.py)
V.titre("Trajectoires et chronophotographies recalculées depuis les positions")


def forme(pts):
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    lg = math.hypot(x1 - x0, y1 - y0)
    if lg > 1e-9 and max(abs((x1 - x0) * (y - y0) - (y1 - y0) * (x - x0)) / lg for x, y in pts) < 1e-6:
        return "rectiligne"
    (ax, ay), (bx, by), (cx, cy) = pts[0], pts[len(pts) // 2], pts[-1]
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) > 1e-9:
        ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
        uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
        r_ = [math.hypot(x - ux, y - uy) for x, y in pts]
        if max(r_) - min(r_) < 1e-6:
            return "circulaire"
    return "curviligne"


def evolution(pts):
    e_ = [math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])]
    if max(e_) - min(e_) <= 0.03 * max(e_):
        return "uniforme"
    if all(b_ > a_ for a_, b_ in zip(e_, e_[1:])):
        return "accéléré"
    if all(b_ < a_ for a_, b_ in zip(e_, e_[1:])):
        return "ralenti"
    return "irrégulier"


types3 = [forme(p_) for _, p_ in FM.TRAJ_A3]
V.ok(types3 == ["rectiligne", "circulaire", "curviligne", "rectiligne", "curviligne"], f"a3 : formes recalculées {types3}")
V.ok(all(f"{{{t_}}}" in FIG["a3_corrige"] for t_ in types3), "a3 : le tableau du corrigé donne ces formes")
desc4 = {n_: f"{forme(p_).capitalize()} et {evolution(p_)}." for n_, p_ in FM.CHR_A4.items()}
V.ok(desc4 == FM.A4_DROITE, f"a4 : forme et vitesse recalculées = relevé {desc4}")
V.ok(len({forme(p_) for p_ in FM.CHR_A4.values()} | {evolution(p_) for p_ in FM.CHR_A4.values()}) == 6,
     "a4 : les trois formes et les trois évolutions de vitesse sont représentées")
golf = [(p_, 0.0) for p_ in FM.GOLF_A5]
ecarts5 = [b_ - a_ for a_, b_ in zip(FM.GOLF_A5, FM.GOLF_A5[1:])]
V.ok(forme(golf) == "rectiligne" and evolution(golf) == "ralenti" and ecarts5 == [24, 18, 12, 6], f"a5 : balle de golf : rectiligne, ralentie, écarts {ecarts5}")
arr = [(p_, 0.0) for p_ in FM.ARRIVEE]
V.ok(evolution(arr) == "ralenti" and [b_ - a_ for a_, b_ in zip(FM.ARRIVEE, FM.ARRIVEE[1:])] == [5, 4, 3, 2, 1], "épreuve : arrivée de Margaux ralentie (5, 4, 3, 2, 1 m)")
_, pts_piste = FM.piste()
V.ok(forme(pts_piste) == "curviligne", "épreuve : la piste cyclable est curviligne (ni droite, ni cercle)")

# ================================================================ quiz 1
V.titre("Quiz 1 : référence, trajectoire, chronophotographie")
V.cle(Q["a1"], [c_.startswith("Par rapport à son siège") for c_ in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.saisies(Q["a3"], types3.count("rectiligne"))
V.ok("1" in Q["a3"]["refusees"], "a3 : le piège de la goutte (1) est refusé")
q = Q["a4"]
V.ok([g_.lower() for g_ in q["gauche"]] == [n_.replace("\\\\", " ").lower() for n_ in FM.CHR_A4] and q["droite"] == list(FM.A4_DROITE.values()),
     "a4 : objets et descriptions de la question = relevé, dans le même ordre")
V.cle(Q["a5"], [forme(golf) == "rectiligne", evolution(golf) == "ralenti", evolution(golf) == "uniforme",
                all(a_ - b_ == 6 for a_, b_ in zip(ecarts5, ecarts5[1:])), evolution(golf) == "accéléré"])

# ================================================================ quiz 2
V.titre("Quiz 2 : vitesse moyenne, conversions, erreurs")
t1 = FM.RANDO["arrivée"][0] - FM.RANDO["départ"][0]
v1 = Fr(FM.RANDO["distance"], t1)
V.ok(v1 == Fr("4.5") and "9" in FIG["b1_enonce"] and "13" in FIG["b1_enonce"], f"b1 : {FM.RANDO['distance']} km en {t1} h : {float(v1)} km/h")
V.cle(Q["b1"], [c_ == f"${str(float(v1)).replace('.', '{,}')}$ km/h" for c_ in Q["b1"]["choix"]])
V.ok({c_ for c_ in Q["b1"]["choix"]} == {"$4{,}5$ km/h", "$72$ km/h", "$0{,}22$ km/h", "$14$ km/h"} and 18 * 4 == 72 and 18 - 4 == 14 and round(4 / 18, 2) == 0.22,
     "b1 : pièges : $d \\times t$, $t \\div d$, $d - t$")
V.vf(Q["b2"], Fr(FM.DRONE[0], FM.DRONE[1]) == 10)
V.saisies(Q["b3"], Fr(FM.B3_KMH) / Fr("3.6"))
V.ok(Fr(FM.B3_KMH) / Fr("3.6") == 15 and "194,4" in Q["b3"]["refusees"], "b3 : 54 ÷ 3,6 = 15 ; le piège × 3,6 est refusé")
rang = [n_ for n_, v_, u_ in sorted(FM.B4, key=lambda r_: Fr(r_[1]) * (Fr("3.6") if r_[2] == "m/s" else 1))]
V.ok(rang == FM.B4_RANG and all(n_.split()[0].lower() in e_.lower() for n_, e_ in zip(rang, Q["b4"]["etapes"])), f"b4 : rang recalculé {rang}")
V.ok([n_ for n_, *_ in FM.B4] != rang, "b4 : étiquettes de l'énoncé pas déjà rangées")
d5, t5 = FM.B5
V.cle(Q["b5"], [True, Fr(t5, 60) == Fr(2, 10), Fr(d5) / Fr(t5, 60) == 18, False, Fr(t5, 60) == Fr(1, 3)])

# ================================================================ épreuve
V.titre("Épreuve : la sortie au lac")
S = FM.SORTIE
V.ok("$8$ km" in EXO["contexte"] and "14 h 00" in EXO["contexte"] and "14 h 40" in EXO["contexte"] and S["distance"] == 8,
     "contexte : 8 km, de 14 h 00 à 14 h 40 (relevé)")
V.cle(EQ["x1"], [c_ == "Immobile" for c_ in EQ["x1"]["choix"]])
V.vf(EQ["x2"], forme(pts_piste) == "circulaire")
V.cle(EQ["x3"], [c_ == evolution(arr).capitalize() for c_ in EQ["x3"]["choix"]])
t4 = Fr(S["arrivée"][1] - S["départ"][1], 60)
V.saisies(EQ["x4"], Fr(S["distance"]) / t4)
V.ok(Fr(S["distance"]) / t4 == 12 and "0,2" in EQ["x4"]["refusees"] and "20" in EQ["x4"]["refusees"], "x4 : 8 km en 2/3 h = 12 km/h ; 8 ÷ 40 et 8 ÷ 0,4 refusés")
V.cle(EQ["x5"], [c_ == f"${Fr(18) / Fr('3.6')}$ m/s" for c_ in EQ["x5"]["choix"]])
kmh = {n_: Fr(v_) * (Fr("3.6") if u_ == "m/s" else 1) for n_, v_, u_ in FM.X6}
V.ok(kmh == {"joggeur": Fr("10.8"), "Elio": 18, "rollers": Fr("21.6")}, "x6 : vitesses converties : 10,8 ; 18 ; 21,6 km/h")
V.cle(EQ["x6"], [kmh["joggeur"] < kmh["Elio"], kmh["rollers"] < kmh["Elio"], Fr(6) * Fr("3.6") == Fr("21.6"), True, Fr(3) * Fr("3.6") == Fr("0.83")])
t7 = S["retour"][0] + Fr(S["retour"][1], 60)
V.saisies(EQ["x7"], Fr(S["distance"]) / t7)
V.ok(Fr(S["distance"]) / t7 == Fr("6.4") and "1 h 15 min" in EQ["x7"]["enonce"], "x7 : 1 h 15 min = 1,25 h ; 8 ÷ 1,25 = 6,4 km/h")
V.vf(EQ["x8"], True)

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "green" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")
V.ok(not any(m_ in FIG[k_] for k_ in ENONCES | {"x_contexte"} for m_ in ("rectiligne", "ralenti", "accéléré", "uniforme", "km/h $=", "m/s $=")),
     "énoncés et contexte : ni nom de trajectoire, ni nature du mouvement, ni conversion")

V.fin()
