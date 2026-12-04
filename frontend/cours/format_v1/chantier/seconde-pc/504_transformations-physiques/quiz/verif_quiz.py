# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Transformations physiques » (physique-chimie Seconde, notion 504).

Noms des changements d'état recalculés à partir des états initial et final ; sens des échanges d'énergie
(endothermique si les entités s'éloignent) ; équations contrôlées (même formule, bons états) ; Q = m × L, m = Q / L et
L = Q / m recalculés et comparés aux valeurs écrites ; courbe de chauffage relue (paliers proportionnels à L) ;
clés des qcm, vrai-faux et cases à cocher recalculées ; programmes Python exécutés et affichages comparés aux
affirmations ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV", "flVV")  # notes et flèches vertes de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_506.txt", "exercices.txt", "fiche_444.txt"))
L_FUS, L_VAP = 3.34e5, 2.26e6
NOMS = {("s", "l"): "fusion", ("l", "s"): "solidification", ("l", "g"): "vaporisation", ("g", "l"): "liquéfaction",
        ("s", "g"): "sublimation", ("g", "s"): "condensation"}
RANG = {"s": 0, "l": 1, "g": 2}


def endo(i, f):
    return RANG[f] > RANG[i]          # les entités s'éloignent : énergie reçue


def dec(v, nd):
    return f"{v:.{nd}f}".replace(".", "{,}")


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def ecrit(q, *morceaux):
    texte = q["enonce"] + q.get("explication", "") + "".join(q.get("choix", []))
    return all(m in texte for m in morceaux)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:3], P[3:5], P[5:7]], "quiz 1 : parties I-III ; quiz 2 : IV-V ; quiz 3 : VI-VII")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les sept parties du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
V.ok(MF.L_FUS == L_FUS and MF.L_VAP == L_VAP, "énergies massiques de l'eau = celles du cours")
for mot in ("mercure", "paraffine", "antimite", "chocolat", "canette", "bougie", "750", "plomb", "diiode", "diazote", "soufre",
            "cruche", "bronze", "aluminium", "3{,}97", "hammam", "6{,}78", "gallium", "éthanoïque", "vinaigre", "enneigeur",
            "neige de culture", "1{,}5 \\times 10^{6}", "250$ W", "6{,}0$ kg"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
# ordres de grandeur réels des données ajoutées (J/kg, °C)
V.ok(abs(3.97e5 - 397e3) < 1 and abs(MF.L_AL - 3.97e5) < 1, "aluminium : L_fus = 397 kJ/kg (tables)")
V.ok(abs(MF.Q_GA / MF.M_GA - 80.1e3) / 80.1e3 < 0.01, "gallium : L_fus ≈ 80,1 kJ/kg (tables)")
V.ok(abs(MF.L_FUS_AC - 192e3) / 192e3 < 0.02 and abs(MF.L_VAP_AC - 395e3) / 395e3 < 0.02 and MF.T_FUS == 17 and MF.T_EB == 118,
     "acide éthanoïque : L_fus ≈ 192 kJ/kg, L_vap ≈ 395 kJ/kg, fusion 16,6 °C, ébullition 118 °C (tables)")

V.titre("Quiz 1 : états, changements d'état, équations")
V.cle(Q["a1"], [True, False, False, False])
V.ok(Q["a1"]["choix"][0] == "rapprochées et désordonnées", "a1 : liquide = rapprochées et désordonnées")
V.vf(Q["a2"], False)
for (sit, et, nom), g, d in zip(POINTS["a3"], Q["a3"]["gauche"], Q["a3"]["droite"]):
    i, f = et.split(" → ")
    V.ok(NOMS[(i, f)] == nom == d and sit.rstrip("s") in g, f"a3 : {sit} ({i} → {f}) → {nom}")
m4 = 0.92 * 750
V.saisies(Q["a4"], m4 / 1.00, Q["a4"]["tolerance"])
V.ok(abs(POINTS["a4"]["m"] - 690) < 1e-9 and "815" in Q["a4"]["refusees"] and round(750 / 0.92) == 815, "a4 : 690 g, 690 mL ; refusée 750 / 0,92 = 815")
equations = []
for ch in Q["a5"]["choix"]:
    eq = re.search(r"\\mathrm\{(.*)\}", ch).group(1)
    gauche, droite = eq.split(" \\rightarrow ")
    gi = re.fullmatch(r"(.+)\(([slg])\)", gauche)
    dr = re.fullmatch(r"(.+)\(([slg])\)", droite)
    nom = ch.split(" ")[0]
    equations.append(bool(gi and dr and gi.group(1) == dr.group(1) and NOMS[(gi.group(2), dr.group(2))] == nom))
V.cle(Q["a5"], equations)
V.ok([a[2] for a in POINTS["a5"]] == equations, "a5 : schéma = clé (corrigées en orange)")

V.titre("Quiz 2 : énergie et énergie massique")
V.cle(Q["b1"], [endo("l", "g"), not endo("l", "g"), False, False])
V.vf(Q["b2"], not endo("l", "s"))
Q3 = 2.0 * 3.97e5
V.saisies(Q["b3"], Q3 / 1000, Q["b3"]["tolerance"])
V.ok(ecrit(Q["b3"], "7{,}94 \\times 10^{5}") and abs(POINTS["b3"]["Q"] - Q3) < 1e-6, f"b3 : Q = {Q3:.4g} J = {Q3 / 1000:.0f} kJ")
m4b = 6.78e6 / L_VAP
V.ok(dec(m4b, 2) == "3{,}00" and ecrit(Q["b4"], "3{,}00", dec(6.78e6 / L_FUS, 1)), f"b4 : m = {m4b:.3f} kg ; avec L_fus {6.78e6 / L_FUS:.3g} kg")
V.ok([e.split(" ")[0] for e in Q["b4"]["etapes"]] == ["Nommer", "Choisir", "Exprimer", "Calculer", "Contrôler"], "b4 : ordre nommer, choisir, exprimer, calculer, contrôler")
Lga = 3.2e3 / 0.040
qgl = 0.040 * L_FUS
V.ok(dec(Lga / 1e4, 1) == "8{,}0" and abs(3.2e3 / 40 - 80) < 1e-9 and dec(qgl / 1e4, 1) == "1{,}3" and round(qgl / 3.2e3) == 4,
     f"b5 : L = {Lga:.3g} J/kg ; glace {qgl:.4g} J ≈ {qgl / 3.2e3:.1f} fois plus")
V.cle(Q["b5"], [abs(Lga - 8.0e4) < 1, abs(3.2e3 / 40 - 80) < 1e-9, qgl < 3.2e3, True, not endo("s", "l")])

V.titre("Quiz 3 : courbe de chauffage et Python")
C = {n: (q, t) for n, q, t in POINTS["courbe"]}
V.ok(abs((C["C"][0] - C["B"][0]) * 1000 - 0.200 * 1.9e5) < 1e-6 and abs((C["E"][0] - C["D"][0]) * 1000 - 0.200 * 4.0e5) < 1e-6,
     "courbe : paliers de 38 kJ et 80 kJ = m × L")
V.ok(C["B"][1] == C["C"][1] == 17 and C["D"][1] == C["E"][1] == 118 and C["A"][1] < 17 < C["D"][1] < C["F"][1], "courbe : paliers à 17 et 118 °C, températures croissantes ailleurs")
V.ok(all(f"{C[n][0]:g}" in FIG["c_courbe"] for n in "BCDE"), "courbe : abscisses des paliers graduées")
V.cle(Q["c1"], [C["D"][1] == C["E"][1] and C["D"][1] > C["B"][1], False, False, False])
V.vf(Q["c2"], False)
L3 = (C["E"][0] - C["D"][0]) * 1000 / 0.200
V.saisies(Q["c3"], L3 / 1e5, Q["c3"]["tolerance"])
V.ok(f"{C['E'][0] * 1000 / 0.2 / 1e5:.1f}".replace(".", ",") in Q["c3"]["refusees"] and ecrit(Q["c3"], "164 - 84 = 80"),
     f"c3 : L_vap = {L3:.3g} J/kg ; refusée = abscisse de fin du palier")
V.ok(Q["c4"]["droite"] == ["du solide seul", "du solide et du liquide", "du liquide seul", "du liquide et du gaz"]
     and C["B"][1] == C["C"][1] and C["D"][1] == C["E"][1], "c4 : [AB] solide, [BC] palier de fusion, [CD] liquide, [DE] palier d'ébullition")
out5 = executer(programme(Q["c5"]["enonce"]))
V.ok(out5 == ["190000.0 38000 152", "400000.0 80000 320"], f"c5 : affichage exécuté {out5}")
t1, t2 = int(out5[0].split()[2]), int(out5[1].split()[2])
code5 = programme(Q["c5"]["enonce"])
out5b = executer(code5.replace("P = 250", "P = 500"))
V.cle(Q["c5"], ["t = Q / P" in code5, t1 == 152, t2 > 2 * t1, int(out5b[0].split()[2]) == 2 * t1, False])
V.ok(dec(t2 / t1, 1) in FIG["c5_corrige"] and ecrit(Q["c5"], dec(t2 / t1, 1)), f"c5 : rapport {t2 / t1:.2f}")

V.titre("Épreuve : la neige de culture")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], NOMS[("l", "s")] == "condensation")
V.cle(Q["x3"], [c == r"$\mathrm{H_2O(l) \rightarrow H_2O(s)}$" for c in Q["x3"]["choix"]])
V.vf(Q["x4"], not endo("l", "s"))
Q5 = 6.0 * L_FUS
V.saisies(Q["x5"], Q5 / 1e6, Q["x5"]["tolerance"])
V.ok(ecrit(Q["x5"], "2{,}0 \\times 10^{6}", "5{,}6 \\times 10^{4}") and f"{L_FUS / 6.0 / 1e6:.3f}".replace(".", ",") == Q["x5"]["refusees"][1],
     f"x5 : Q = {Q5:.4g} J ; erreur L/m = {L_FUS / 6.0:.3g} J")
R = POINTS["x6"]
V.ok(R[1][1] == R[2][1] == 0 and R[0][1] > 0 > R[3][1], "x6 : palier à 0 °C entre une phase liquide et une phase solide")
V.cle(Q["x6"], [R[1][1] == 0, False, True, False, R[3][1] < R[2][1]])
m7 = 1.5e6 / L_FUS
V.saisies(Q["x7"], m7, Q["x7"]["tolerance"])
V.ok(m7 < 6.0 and dec(L_FUS / 1.5e6, 2) == "0{,}22" and ecrit(Q["x7"], "0{,}22"), f"x7 : m = {m7:.3f} kg < 6,0 kg ; erreur L/Q = {L_FUS / 1.5e6:.3f}")
code8 = programme(EXO["questions"][7]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["1 21.6 7214", "2 43.2 14429", "8 172.8 57715"] and out8 == POINTS["x8"]["lignes"], f"x8 : affichage exécuté {out8}")
out8k = executer(code8.replace("1e6", "1e3"))
V.cle(Q["x8"], ["3600" in code8, "1 21.6 7214" in out8, False, int(out8k[0].split()[2]) == int(out8[0].split()[2]), len(out8) == 3])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
