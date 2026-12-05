# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les molécules et les états de la matière » (physique-chimie 4e, notion 533).

Chaque clé est recalculée : échelles et modèle des états relus dans le cours, nom de chaque changement d'état déduit
de (départ, arrivée), agitation rangée par température, conversions (6 × 10⁻¹⁰ m, m/s → km/h, × 1,09), paliers lus
sur les points des courbes et comparés au tableau, masses conservées. Molécules des schémas comptées (mêmes nombres
avant / après) et liquide posé au fond, au contact. Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert,
largeurs, données absentes du cours, des exercices et de la fiche.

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
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
D = MF.DONNEES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_535.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_535.txt", "exercices.txt", "fiche_473.txt")).replace(" ", " ")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


NOMS = {("s", "l"): "fusion", ("l", "s"): "solidification", ("l", "g"): "vaporisation", ("g", "l"): "liquéfaction",
        ("s", "g"): "sublimation", ("g", "s"): "condensation"}


def paliers(pts):
    return [(t0, t1, y0) for (t0, y0), (t1, y1) in zip(pts, pts[1:]) if y0 == y1]


def monotone(pts, sens):
    return all((y1 - y0) * sens > 0 for (_, y0), (_, y1) in zip(pts, pts[1:]))


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[3], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_courbe", "épreuve : 25 minutes, courbe de chauffage en figure de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections de contenu du cours")
V.ok("## VI. Les erreurs à éviter" in COURS, "section VI = récapitulatif des pièges, repris dans les erreurs fréquentes")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         and "::: resultat\n" in q["explication"] for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a2", "a5", "b5", "c3", "c4", "c5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : a2, a5, b5, c3, c4, c5")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
QX = {q["id"] for q in EXO["questions"]}
V.ok(all("figure" in Q[i]["enonce"] for i in ENONCES)
     and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES | QX),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok([q["id"] for q in EXO["questions"] if "figure" in q["enonce"]] == ["x7"] and "(figure du contexte)" in Q["x7"]["enonce"],
     "épreuve : seule x7 renvoie à la courbe du contexte")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_courbe"], "contexte : renvoie à la courbe, courbe sans vert")
V.ok(all("otGreen" not in FIG[i + "_enonce"] for i in ENONCES), "figures d'énoncé sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
grilles = [tuple(sorted(q["bonnes"])) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des multi toutes différentes ({grilles})")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]).lower() for q in V.QUESTIONS), "jamais le mot « brevet »")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Noa", "Léo", "chocolat", "vitamine C", "6 \\times 10^{-10}", "470", "1\\,692", "359{,}7", "330", "gourde",
            "128{,}4", "acétone", "stéarique", "palmitique", "naphtalène", "paraffine", "menthol", "cacao", "encre", "rosée",
            "hélium", "miel", "cuivre", "45", "312", "320", "349", "69", "17 °C", "43", "thé", "carafe", "$-18$", "$-5$"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("cyclohexane") and not absent("Théo"), "contrôle du balayage : « cyclohexane » (cours) et « Théo » (exercices) sont trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : les molécules et les trois états")
V.ok(dans_cours("L’**échelle macroscopique** est celle de ce que l’on voit et de ce que l’on mesure",
                "L’**échelle microscopique** est celle des constituants de la matière"), "cours : les deux échelles")
V.cle(Q["a1"], ["molécules" in c for c in Q["a1"]["choix"]])
R = MF._c.R
PL = MF._PL
voisin = all(any(math.hypot(p[0] - q[0], p[1] - q[1]) <= 2 * R * 1.08 for q in PL if q is not p) for p in PL)
dmin = lambda pts: min(math.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(pts) for q in pts[i + 1:])  # noqa: E731
V.ok(voisin and dmin(PL) >= 2 * R - 1e-9, f"a2 : molécules au contact de leurs voisines, sans chevauchement ({len(PL)} molécules)")
V.ok(max(y for _, y in PL) + R < 1.9 * 0.75 and min(y for _, y in PL) - R < 0.05, "a2 : liquide posé au fond, sans remplir la boîte")
V.vf(Q["a2"], False)
V.ok(dans_cours("| Liquide | au contact, en désordre, elles glissent", "| Gaz | très éloignées, en désordre, très agitées"),
     "cours : liquide au contact et en désordre ; gaz éloigné")
DR = Q["a3"]["droite"]
V.ok(dans_cours("elles glissent les unes sur les autres", "elles vibrent sur place", "pratiquement **incompressibles** : leurs molécules sont déjà au contact"),
     "a3 : explications appuyées sur le cours")
V.ok("miel" in Q["a3"]["gauche"][0].lower() and "glissent" in DR[0] and "cuivre" in Q["a3"]["gauche"][1] and "vibrent" in DR[1]
     and "hélium" in Q["a3"]["gauche"][2].lower() and "éloignées" in DR[2] and "huile" in Q["a3"]["gauche"][3].lower() and "au contact" in DR[3],
     "a3 : liquide → glissent ; solide → vibrent ; gaz → éloignées ; liquide incompressible → au contact")
V.ok(Fr(3, 1000) / Fr(6, 10 ** 10) == 5 * 10 ** 6, "a4 : 3 × 10⁻³ ÷ (6 × 10⁻¹⁰) = 5 × 10⁶, soit 5 millions")
V.saisies(Q["a4"], 5)
V.ok(Fr(3, 6) == Fr("0.5") and 3 * 6 == 18, "a4 : erreurs refusées 0,5 (puissance oubliée) et 18 (multiplication)")
A5 = D["a5"]
V.ok(MF.COMPTES["a5"][0] == MF.COMPTES["a5"][1] == A5["n"], f"a5 : mêmes molécules avant et après ({MF.COMPTES['a5']})")
V.ok(f"${A5['avant']}$ mL" in Q["a5"]["enonce"] and f"${A5['apres']}$ mL" in Q["a5"]["enonce"], "a5 : énoncé et figure, mêmes volumes")
V.ok(dans_cours("Un **gaz** est **compressible**"), "cours : un gaz est compressible, un liquide non")
V.cle(Q["a5"], [True, False, True, Fr(A5["avant"], A5["apres"]) == 3, False])

# ================================================================== quiz 2
V.titre("Quiz 2 : température et agitation")
V.ok(dans_cours("**Plus la température est élevée, plus les molécules sont agitées**"), "cours : température et agitation")
V.ok(MF.COMPTES["b1"][0] == MF.COMPTES["b1"][1], f"b1 : mêmes molécules, en même nombre ({MF.COMPTES['b1']})")
V.cle(Q["b1"], ["plus vite" in c for c in Q["b1"]["choix"]])
temps = [int(re.search(r"\$(-?\d+)\$ °C", e).group(1)) for e in Q["b2"]["etapes"]]
V.ok(temps == sorted(temps) == [-18, 12, 65, 100], f"b2 : températures croissantes {temps}")
V.vf(Q["b3"], -5 > -18)
V.ok(Fr(470) * 3600 / 1000 == 1692, "b4 : 470 × 3 600 ÷ 1 000 = 1 692 km/h")
V.saisies(Q["b4"], 1692)
V.ok(round(470 / 3.6, 1) == 130.6 and round(470 * 60 / 1000, 1) == 28.2, "b4 : erreurs refusées 130,6 (÷ 3,6) et 28,2 (× 60)")
B5 = D["b5"]
ts = sorted(B5)
V.ok([B5[t] for t in ts] == sorted(B5.values(), reverse=True), "b5 : plus l'eau est chaude, plus la durée est courte")
V.ok(all(f"${t}$ °C" in Q["b5"]["enonce"] and f"${B5[t]}$ min" in Q["b5"]["enonce"] for t in ts), "b5 : données de l'énoncé = DONNEES")
V.cle(Q["b5"], [B5[70] == 4, False, True, False, ts[1] < 50 < ts[2] and B5[70] == 4 and B5[25] == 15])

# ================================================================== quiz 3
V.titre("Quiz 3 : changements d'état, corps pur et mélange")
V.ok(dans_cours("| liquéfaction | gaz → liquide |", "| condensation | gaz → solide |"), "cours : liquéfaction g → l, condensation g → s")
V.cle(Q["c1"], [c == "La " + NOMS[("g", "l")] + "." for c in Q["c1"]["choix"]])
V.ok(dans_cours("$1$ L d’eau liquide donne environ $1{,}09$ L de glace"), "cours : 1 L d'eau donne 1,09 L de glace")
V.saisies(Q["c2"], Fr(330) * Fr("1.09"))
V.ok(round(330 / 1.09, 1) == 302.8, "c2 : erreur refusée 302,8 (division par 1,09)")
V.ok(D["c3"] == 128.4 and "128{,}4" in FIG["c3_enonce"] and FIG["c3_corrige"].count("128{,}4") == 2, "c3 : même masse affichée avant et après")
V.ok(dans_cours("**la masse se conserve**"), "cours : la masse se conserve lors d'un changement d'état")
V.vf(Q["c3"], 128.4 < D["c3"])
C4 = D["c4"]
p4 = paliers(C4["courbe"])
V.ok(p4 == [(3, 9, 69)] and monotone(C4["courbe"][:2], 1) and monotone(C4["courbe"][2:], 1), "c4 : chauffage, un palier à 69 °C de 3 à 9 min")
espece = [nom for nom, t in C4["table"].items() if t == p4[0][2]]
lo, hi = C4["paraffine"]
V.ok(espece == ["acide stéarique"] and not (lo <= p4[0][2] <= hi), "c4 : 69 °C → acide stéarique ; paraffine (50 à 60 °C) exclue")
V.cle(Q["c4"], [espece[0] in c.lower() for c in Q["c4"]["choix"]])
pA, pB = paliers(D["c5"]["A"]), paliers(D["c5"]["B"])
V.ok(pA == [(4, 12, 17)] and pB == [] and monotone(D["c5"]["B"], -1), "c5 : A palier à 17 °C ; B refroidit sans palier")
V.ok(dans_cours("Pendant le palier de fusion, on continue de chauffer"), "cours : pendant le palier, on continue l'échange d'énergie")
V.cle(Q["c5"], [bool(pA), bool(pA), bool(pB), False, not pB])

# ================================================================== épreuve
V.titre("Épreuve : l'atelier du chocolatier")
CH = D["chocolat"]
V.ok(paliers(CH["courbe"]) == [] and monotone(CH["courbe"], 1), "chocolat : courbe toujours croissante, sans palier")
pentes = [(y1 - y0) / (t1 - t0) for (t0, y0), (t1, y1) in zip(CH["courbe"], CH["courbe"][1:])]
V.ok(pentes[1] < pentes[0] and pentes[1] < pentes[2] and CH["courbe"][1:3] == [(4, 29), (10, 34)],
     "chocolat : montée plus lente de 4 à 10 min, de 29 à 34 °C (citée dans x7)")
V.ok(dans_cours("toutes ses molécules sont identiques", "même au microscope optique"), "x1 : corps pur = molécules identiques ; invisibles au microscope")
V.cle(Q["x1"], [c.startswith("Elles sont toutes identiques") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], dans_cours("| Solide | au contact, rangées, elles vibrent sur place"))
V.cle(Q["x3"], ["plus agitées" in c for c in Q["x3"]["choix"]])
V.ok(f"${CH['m']}$ g" in EXO["contexte"] and f"${CH['V_liq']}$ mL" in Q["x4"]["enonce"] and f"${CH['V_sol']}$ mL" in Q["x4"]["enonce"],
     "x4 : données = DONNEES")
V.saisies(Q["x4"], CH["m"])
V.ok(Fr(400 * 312, 320) == 390 and 400 - 8 == 392, "x4 : erreurs refusées 390 (masse × 312/320) et 392 (400 − 8)")
sens_x5 = [("s", "l"), ("l", "s"), ("l", "g"), ("g", "l")]
V.ok([NOMS[s] for s in sens_x5] == Q["x5"]["droite"], "x5 : fond s→l, durcit l→s, niveau qui baisse l→g, gouttelettes g→l")
dV = CH["V_liq"] - CH["V_sol"]
glace = Fr(CH["V_liq"]) * Fr("1.09")
V.ok(dV == 8 and round(glace) == 349, f"x6 : 320 − 312 = 8 mL ; 320 × 1,09 = {float(glace)} ≈ 349 mL")
V.cle(Q["x6"], [CH["V_sol"] > CH["V_liq"], dV == 8, True, False, round(glace) == 349])
V.cle(Q["x7"], [not paliers(CH["courbe"]), False, False, False])
X8 = D["x8"]
pm, pb = paliers(X8["menthol"]), paliers(X8["beurre"])
V.ok(pm == [(3, 8, 43)] and pb == [] and X8["beurre"][1][1] == 30 and X8["beurre"][2][1] == 36,
     "x8 : menthol palier à 43 °C ; beurre de cacao de 30 à 36 °C sans palier")
V.cle(Q["x8"], [bool(pm) and not pb, False, False, False])
V.fin()
