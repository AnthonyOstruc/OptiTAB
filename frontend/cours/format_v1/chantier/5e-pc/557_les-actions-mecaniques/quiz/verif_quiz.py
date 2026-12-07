# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les actions mécaniques » (physique-chimie 5e, notion 557).

Chaque diagramme objet-interactions est relu depuis son relevé (figures.DOI) : objets dessinés, nombre de traits pleins
(contact) et de pointillés (à distance) comparés au relevé ; clés recalculées depuis ce relevé (objet manquant, traits
pleins comptés, affirmations cochées) ; actions à distance des vignettes, effets, pôles des aimants et métaux attirés
relevés puis recalculés ; trajectoire du jet d'eau relue (départ horizontal, courbée vers le sol). Niveau 5e : jamais
« force ». Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une question à
boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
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
cours = (dossier / "cours_559.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_497.txt").read_text(encoding="utf-8")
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
textes_figs = " ".join(t_ for k_ in FIG for t_ in textes_fig(k_))
V.ok(not re.search(r"\bforces?\b|newton", (tout_quiz + textes_figs).lower()), "niveau 5e : jamais « force » ni newton (quiz et figures)")
V.ok(BS + "frac" not in tout_quiz, "aucune \\frac")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def dans(d_, texte):
    return re.search(r"(?<!\w)%s(?!\w)" % re.escape(d_.lower()), texte.lower()) is not None


DONNEES = ["Gaspard", "Ambre", "Zoé", "Léa", "Clément", "Inès", "Tom", "Romane", "Nathan", "Sami", "pétanque", "cochonnet", "rivière",
           "moulinet", "goutte de pluie", "compas", "agrafe", "piscine", "matelas", "balançoire", "trottinette", "mini-golf",
           "coussin", "dictionnaire", "trampoline", "tuyau", "luge", "neige", "cerf-volant", "réfrigérateur", "carte postale",
           "canard", "bassine", "canne"]
absentes = [d for d in DONNEES if not dans(d, enonces + " " + " ".join(q_["theme"] for q_ in V.QUESTIONS)
                                             + " " + " ".join(t_ for k_ in FIG if k_.endswith("_enonce") for t_ in textes_fig(k_)))]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["footballeur", "clavier", "trombone", "raquette", "voilier", "parachutiste", "billard", "canettes", "chariot", "pâte à modeler"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris")

# ================================================================ diagrammes objet-interactions
V.titre("Diagrammes objet-interactions : relevé DOI et figures")


def traits(nom):
    f_ = FIG[nom]
    return f_.count("line width=1.3pt,solid"), f_.count("line width=1.3pt,dashed")


for cle_, (centre, voisins) in FM.DOI.items():
    nom_ = {"b4_romane": "b4_enonce"}.get(cle_, f"{cle_}_corrige")
    pleins, pointilles = traits(nom_)
    n_c = sum(1 for c_ in voisins.values() if c_)
    V.ok(all(f"{{{o_}}}" in FIG[nom_] for o_ in [centre, *voisins]) and (pleins, pointilles) == (n_c + 1, len(voisins) - n_c + 1),
         f"{nom_} : « {centre} » et ses {len(voisins)} voisins dessinés ; {n_c} trait(s) plein(s), {len(voisins) - n_c} pointillé(s) (+ légende)")
V.ok(all(not c_ for (_, v_) in FM.DOI.values() for o_, c_ in v_.items() if o_ == "Terre"), "la Terre agit toujours à distance")
V.ok(all(v_.get("air") for k_, (_, v_) in FM.DOI.items() if k_ != "b4_romane"), "l'air touche chaque objet étudié (sauf dans le diagramme fautif de Romane)")

# ================================================================ quiz 1
V.titre("Quiz 1 : acteur, contact, effets")
q = Q["a1"]
V.cle(q, [c_ == "La boule" for c_ in q["choix"]])
V.vf(Q["a2"], False)
V.ok("l’eau (acteur)" in FIG["a2_corrige"] and "receveur" not in FIG["a2_enonce"], "a2 : corrigé : l'eau est l'acteur ; énoncé sans la réponse")
q = Q["a3"]
V.ok([c_ for *_, c_ in FM.A3] == [True, False, True, False, True], "a3 : air, compas, eau : contact ; Terre, aimant : à distance (cours)")
V.saisies(q, FM.A3_DISTANCE)
V.ok(FM.A3_DISTANCE == 2 and "3" in q["refusees"], "a3 : 2 actions à distance ; le piège de l'air (3) est refusé")
V.ok(all(f"{k_ + 1}. {a_}" in FIG["a3_enonce"] for k_, (a_, *_) in enumerate(FM.A3)), "a3 : vignettes numérotées dans l'ordre du relevé")
q = Q["a4"]
MOTS = {"met en mouvement": "en mouvement", "augmente la vitesse": "augmente la vitesse", "modifie la trajectoire": "trajectoire", "déforme": "déforme"}
objets4 = ["balançoire", "trottinette", "balle", "coussin"]
V.ok(all(o_ in g_ and o_ in a_.lower() and MOTS[e_] in d_ for o_, g_, (a_, e_), d_ in zip(objets4, q["gauche"], FM.A4, q["droite"])),
     "a4 : chaque action associée à l'effet du relevé (mouvement, vitesse, trajectoire, forme)")
V.ok(len(set(MOTS[e_] for _, e_ in FM.A4)) == 4, "a4 : quatre effets différents")
V.cle(Q["a5"], [True, True, False, True, False])

# ================================================================ quiz 2
V.titre("Quiz 2 : Terre, aimants, diagrammes, erreurs")
q = Q["b1"]
jet = FM.JET
pentes = [(y2 - y1) / (x2 - x1) for (x1, y1), (x2, y2) in zip(jet, jet[1:])]
V.ok(abs(pentes[0]) < 0.05 and all(p2 < p1 for p1, p2 in zip(pentes, pentes[1:])) and jet[-1][1] < 0.2,
     "b1 : jet tracé : départ horizontal, trajectoire de plus en plus courbée vers le sol")
V.cle(q, [c_.startswith("La Terre") for c_ in q["choix"]])
g2, d2 = FM.B2
V.ok(g2[-1] == d2[0] == "S", f"b2 : pôles face à face : {g2[-1]} et {d2[0]}")
V.vf(Q["b2"], g2[-1] == d2[0])
q = Q["b3"]
_, v3 = FM.DOI["b3"]
contacts3 = [o_ for o_, c_ in v3.items() if c_]
V.ok(all(o_ in q["etapes"][1] and o_ in q["etapes"][3] for o_ in contacts3) and "Terre" in q["etapes"][2] and "luge" in q["etapes"][0],
     f"b3 : étapes conformes au relevé : contacts {contacts3}, puis la Terre")
q = Q["b4"]
_, vr = FM.DOI["b4_romane"]
_, vc = FM.DOI["b4"]
manque = [o_ for o_ in vc if o_ not in vr]
V.ok(manque == ["air"] and vc["air"], "b4 : il manque l'air, action de contact")
V.cle(q, [c_ == "L’air (le vent), relié par un trait plein" for c_ in q["choix"]])
V.ok("diagramme de Romane" in FIG["b4_enonce"] and "{air}" not in FIG["b4_enonce"], "b4 : énoncé : diagramme de Romane sans l'air")
q = Q["b5"]
V.cle(q, [True, False, not FM.METAUX["aluminium"], False, True])

# ================================================================ épreuve
V.titre("Épreuve : la pêche aux canards")
V.cle(EQ["x1"], [c_ == "L’aimant" for c_ in EQ["x1"]["choix"]])
V.vf(EQ["x2"], True)
V.cle(EQ["x3"], [c_ == "Elle modifie sa trajectoire" for c_ in EQ["x3"]["choix"]])
V.ok(FM.METAUX == {"fer": True, "aluminium": False, "acier": True, "cuivre": False, "nickel": True}, "métaux attirés : fer, acier, nickel (cours)")
V.ok(all(m_ in EQ["x4"]["enonce"] for m_ in FM.METAUX), "x4 : les cinq métaux de l'énoncé = relevé")
V.saisies(EQ["x4"], sum(FM.METAUX.values()))
V.ok(str(len(FM.METAUX)) in EQ["x4"]["refusees"], "x4 : le piège « tous les métaux » est refusé")
V.ok([("aimant" in e_, "décroche" in e_, "Terre" in e_, "eau" in e_) for e_ in EQ["x5"]["etapes"]] ==
     [(True, False, False, True), (True, True, False, False), (False, False, True, False), (False, False, False, True)],
     "x5 : soulevé, décroché, attiré par la Terre, freiné par l'eau")
_, v6 = FM.DOI["x6"]
V.cle(EQ["x6"], [v6.get("eau") is True, v6.get("Terre") is False, v6.get("aimant") is False, v6.get("bassine") is True, v6.get("Terre") is True])
_, v7 = FM.DOI["x7"]
n7 = sum(1 for c_ in v7.values() if c_)
V.saisies(EQ["x7"], n7)
V.ok(n7 == 3 and str(n7 + 1) in EQ["x7"]["refusees"] and str(n7 - 1) in EQ["x7"]["refusees"], "x7 : 3 traits pleins ; Terre comptée (4) ou air oublié (2) refusés")
V.vf(EQ["x8"], FM.METAUX["aluminium"])

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "green" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")
V.ok(not any(m_ in FIG[k_] for k_ in ("a1_enonce", "a3_enonce", "b2_enonce") for m_ in ("acteur", "distance", "repoussent")),
     "énoncés a1, a3, b2 : ni acteur, ni « à distance », ni « repoussent »")

V.fin()
