# -*- coding: utf-8 -*-
"""Vérifications du quiz « Sources, formes et conversions d'énergie » (notion 542) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
Calculs exacts (Fraction), barres d'énergie à l'échelle, chaînes énergétiques, énoncés sans réponse, données absentes
du cours, des exercices et de la fiche, aucune réponse donnée avant sa question.
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
ICI = Path(__file__).resolve().parent
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_544.txt", "exercices.txt", "fiche_482.txt")).lower()


def texte(*ids):
    return "\n".join(str(Q[i].get(c, "")) for i in ids for c in ("enonce", "choix", "etapes", "gauche", "droite", "explication"))


V.titre("structure")
V.structure()
V.ok(not any("brevet" in texte(i).lower() for i in Q), "jamais le mot « brevet »")
vf = [Q[i]["reponse"] for i in Q if Q[i]["type"] == "vf"]
V.ok(sorted(vf) == [False, False, True, True], f"vrai/faux : 2 vrais et 2 faux ({vf})")
grilles = [tuple(Q[i]["bonnes"]) for i in Q if Q[i]["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des questions à cocher toutes différentes ({grilles})")
for i in Q:
    e = Q[i]["explication"]
    if Q[i]["type"] == "multi":
        V.ok(e.split("::: resultat")[1].strip().startswith("Vraies :"), f"{i} : résultat qui commence par « Vraies : »")
    V.ok(bool(re.search(r"^1\. \*\*", e, re.M)) and "\n2. **" in e and "\n3. **" in e and "::: attention Erreur fréquente" in e,
         f"{i} : correction 1. / 2. / 3., résultat, erreur fréquente")
    V.ok(Q[i].get("figure_corrige") is not None and "(figure)" in e, f"{i} : figure de correction annoncée")
P = V.QUIZ["parties"]
EXO = V.QUIZ["quiz"][3]
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D D E E E A A A")
ordre = [P.index(q["partie"]) for q in EXO["questions"]]
V.ok(ordre == sorted(ordre) and set(ordre) == set(range(5)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({ordre})")
V.ok(EXO["duree"] == 25 and len(EXO["questions"]) == 8, "épreuve : 25 min, 8 questions")
for b, bloc in enumerate(V.QUIZ["quiz"][:3], 1):
    n = "".join(q["niveau"][0] for q in bloc["questions"])
    V.ok(n == ("DDEEA" if b == 1 else "DEEEA"), f"quiz {b} : niveaux {n}")
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "découpage des parties [0:2] [2:3] [3:5]")

V.titre("figures : énoncés sans réponse")
for nom in ("a1_enonce", "x_contexte"):
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
V.ok("mouvement" not in FIG["a1_enonce"], "a1 : la figure d'énoncé ne nomme pas la forme d'énergie")
V.ok(not any(m in FIG["x_contexte"] for m in ("chimique", "électrique}", "mouvement", "thermique", "650", "270", "240", "kW")),
     "contexte : ni forme d'énergie ni valeur dessinée")
for nom, fig in FIG.items():
    if nom.endswith("_corrige"):
        V.ok(vert(fig), f"{nom} : réponse en vert")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], True)
V.ok(Q["a3"]["droite"] == ["Énergie de mouvement", "Énergie de position", "Énergie chimique", "Énergie thermique"], "a3 : bille, valise, chocolat, bouillotte")
V.cle(Q["a4"], [True, False, False, False])
RENOUV = {"marées": True, "géothermie": True, "kérosène": False, "uranium": False}
V.cle(Q["a5"], [RENOUV["marées"], False, True, RENOUV["géothermie"], RENOUV["uranium"]])
V.ok(not any(m in FIG["a4_corrige"] + texte("a1", "a2", "a3", "a4") for m in ("marée", "géotherm", "uranium", "kérosène")),
     "a1 → a4 : aucun exemple de a5 (marées, géothermie, uranium, kérosène)")
V.ok("dioxyde" not in texte("a4"), "a4 : ne parle pas du dioxyde de carbone (a5)")

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
V.cle(Q["b1"], [True, False, False, False])
V.ok(Q["b2"]["etapes"][0].startswith("La batterie") and "moteur" in Q["b2"]["etapes"][2], "b2 : batterie → électrique → moteur → sorties")
CONV = {"dynamo": ("de mouvement", "électrique"), "grille-pain": ("électrique", "thermique"),
        "tondeuse": ("chimique", "de mouvement"), "phare": ("électrique", "lumineuse")}
V.ok(len({v for v in CONV.values()}) == 4 and len(set(Q["b3"]["droite"])) == 4, "b3 : quatre conversions distinctes")
V.ok(all(a in d.lower() or a.replace("de ", "") in d.lower() for (a, _), d in zip(CONV.values(), Q["b3"]["droite"])), "b3 : droite dans l'ordre")
V.vf(Q["b4"], False)
V.cle(Q["b5"], [True, True, False, False, True])
for nom in ("b1_corrige", "b2_corrige", "b5_corrige"):
    V.ok("ellipse" in FIG[nom] and "électrique" in FIG[nom] and "(utile)" in FIG[nom] and "(perdue)" in FIG[nom],
         f"{nom} : réservoir, transfert électrique, sorties utile et perdue")

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [True, False, False, False])
V.ok(750 - 540 == 210, "c2 : 750 - 540 = 210 J")
V.saisies(Q["c2"], 210)
V.ok([v for v, _ in FM.BARRES["c2_corrige"]] == [750, 540, 210] and all(abs(l - v * FM.K2) < 1e-9 for v, l in FM.BARRES["c2_corrige"]),
     "c2 : barre à l'échelle 750 = 540 + 210")
E3 = F(140, 1000) * F(5, 2)
V.ok(E3 == F(35, 100), "c3 : 0,14 kW × 2,5 h = 0,35 kWh")
V.saisies(Q["c3"], F(35, 100))
asp, box = F(18, 10) * F(10, 60), F(15, 1000) * 24
V.ok(asp == F(3, 10) and box == F(36, 100) and asp < box, "c4 : aspirateur 0,3 kWh < box 0,36 kWh")
V.vf(Q["c4"], asp > box)
V.ok([v for v, _ in FM.BARRES["c4_corrige"]] == [0.3, 0.36], "c4 : barres 0,3 et 0,36 kWh")
j = F(22, 10) * 3
V.ok(j == F(66, 10) and j * 30 == 198 and j * 30 * F(1, 4) == F(495, 10), "c5 : 6,6 kWh/jour ; 198 kWh ; 49,50 €")
V.cle(Q["c5"], [j == F(66, 10), F(22, 10) * 3 * 60 == j, j * 30 * F(1, 4) == F(495, 10), False, j * 3600000 == F(66, 10) * 3600000])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.ok([e.split(" :")[0] for e in Q["x3"]["etapes"]] == ["Le biogaz", "Le moteur", "L’alternateur", "Le réseau électrique"], "x3 : biogaz, moteur, alternateur, réseau")
V.cle(Q["x4"], [True, False, False, False])
V.ok(650 - 270 == 380, "x5 : 650 - 270 = 380 kJ")
V.saisies(Q["x5"], 380)
V.ok([v for v, _ in FM.BARRES["x5_corrige"]] == [650, 270, 380], "x5 : barre 650 = 270 + 380")
V.ok(FM.BILAN == [("moteur", 650, 270, 380), ("alternateur", 270, 240, 30), ("installation", 650, 240, 410)]
     and all(r == u + p for _, r, u, p in FM.BILAN), "x6 : tableau reçue = utile + perdue sur chaque ligne")
V.cle(Q["x6"], [270 - 240 == 30, 650 - 240 == 410, False, True, 240 > 270])
V.ok(250 * 20 == 5000, "x7 : 250 kW × 20 h = 5 000 kWh")
V.saisies(Q["x7"], 5000)
V.ok(F(5000) * F(18, 100) == 900, "x8 : 5 000 × 0,18 = 900 €")
V.cle(Q["x8"], [F(5000) * F(18, 100) == 900, F(250) * F(18, 100) == 900, F(20) * F(18, 100) == 900, round(5000 / 0.18) == 900])
V.ok(F(250) * F(18, 100) == 45 and F(20) * F(18, 100) == F(36, 10) and round(5000 / 0.18) == 27778, "x8 : distracteurs 45 € ; 3,60 € ; 27 778 €")

V.titre("révélations")
V.ok("380" not in texte("x1", "x2", "x3", "x4") and "380" not in FIG["x_contexte"], "x1 → x4 : 380 absent avant x5")
V.ok("410" not in texte("x1", "x2", "x3", "x4") and "410" not in FIG["x5_corrige"], "x1 → x5 : 410 absent avant x6 (hors refusées)")
V.ok("5~000" not in texte("x1", "x2", "x3", "x4", "x5", "x6") and "900" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"),
     "5 000 kWh avant x7 et 900 € avant x8 : absents")

V.titre("données nouvelles")
for jeton in ("bowling", "pot de fleurs", "balcon", "valise", "armoire", "chocolat", "bouillotte", "fioul", "marée", "kérosène",
              "géothermie", "ventilateur", "perceuse", "dynamo", "grille-pain", "tondeuse", "phare", "plaque de cuisson",
              "trottinette", "skate", "mixeur", "console", "aspirateur", "box", "ballon d", "biogaz", "fumier", "750", "540",
              "210", "140", "0{,}35", "1~800", "2{,}2", "0{,}25", "49{,}5", "650", "270", "240", "380", "410", "5~000", "0{,}18", "900"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des exercices et de la fiche")

V.fin()
