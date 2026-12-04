# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Énergie et puissance électriques » (physique-chimie Première, notion 491).

Charges (Q = I Δt, 1 Ah = 3 600 C), nombres d'électrons, caractéristique U = E − r I (pente, court-circuit),
puissances P = U I, énergies et conversions, pertes R I², bilans E I = U I + r I², rendements recalculés ; les trois
programmes Python des énoncés sont EXÉCUTÉS et leurs affichages comparés au texte ; barres, bandes et tableaux des
figures égaux aux valeurs calculées ; données absentes du cours, des exercices et de la fiche ; distracteurs des
saisies = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
e = 1.6e-19


def nombre(t):
    """Premier nombre d'un texte LaTeX ($3{,}0$, $1\\,200$, $1{,}4 \\times 10^{5}$, $-1{,}6$…)."""
    m = re.search(r"(-?)(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?", t)
    v = float(m.group(2).replace("\\,", "").replace("{,}", "."))
    if m.group(3):
        v *= 10 ** int(m.group(3))
    return -v if m.group(1) == "-" else v


def executer(texte):
    code = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(code) == 1, "un seul programme par énoncé"
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code[0], {})
    return sortie.getvalue().strip(), code[0]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_493.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_431.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les six parties du cours")
for mot in ("lampe torche", "batterie externe", "frontale", "sèche-cheveux", "induction", "perceuse", "processeur",
            "décodeur", "tondeuse", "micro-ondes", "10\\,000$ mAh", "0{,}32$ A", "1\\,800$ W", "3\\,680", "2{,}5\\ \\Omega",
            "200$ kW", "1{,}6\\ \\Omega", "420$ W", "0{,}40\\ \\Omega", "5{,}6\\ \\Omega", "0{,}25\\ \\Omega",
            "5{,}0$ Ah", "132$ W", "176$ W", "1\\,200$ W", "8760"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(not re.search(r"(?<![\d,])600\$ W", tout), "« 600$ W » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a5_enonce", "b5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("domain" not in FIG["a5_enonce"], "a5_enonce : points de mesure seuls, sans droite")
V.ok("électrons" not in FIG["ex_enonce"] and FIG["ex_enonce"].count("Stealth[length=2mm]") == 1, "ex_enonce : seul le sens de I est donné")

# ================================================================ quiz 1
V.titre("Quiz 1 : courant électrique et source réelle")
V.cle(Q["a1"], [c.startswith("De la borne $-$") for c in Q["a1"]["choix"]])
V.ok(FIG["a1_corrige"].count("électrons") >= 2, "a1_corrige : électrons dessinés en sens opposé au courant")
V.vf(Q["a2"], True)
V.ok(10000 / 1000 * 3600 == 3.6e4, "a2 : 10 000 mAh = 10 Ah = 3,6e4 C")
q = Q["a3"]
N = 0.32 * 5.0 * 60 / e
V.saisies(q, N / 1e20, 0.05)
V.ok(abs(0.32 * 300 - 96) < 1e-9 and abs(0.32 * 5.0 / e / 1e20 - 0.10) < 1e-9, f"a3 : Q = 96 C ; N = {N:.3g} ; durée en minutes → 0,10e20")
q = Q["a4"]
V.ok(len(q["etapes"]) == 4 and q["etapes"][0].startswith("Mesurer") and "Tracer" in q["etapes"][1]
     and "tension à vide" in q["etapes"][2] and "opposé" in q["etapes"][3], "a4 : mesurer, tracer, lire E, calculer r")
A4 = POINTS["a4"]
V.ok(abs(A4["U1"] - (A4["E"] - A4["E"] / A4["Icc"] * A4["I1"])) < 1e-12
     and f"(0,{A4['E']:.3f}) -- ({A4['Icc']:.3f},0)" in FIG["a4_corrige"], "a4_corrige : droite de E à I_cc ; r I mesuré sur la droite")
q = Q["a5"]
A5 = POINTS["a5"]
Is, Us = A5["I"], A5["U"]
pentes = {round((Us[k + 1] - Us[k]) / (Is[k + 1] - Is[k]), 9) for k in range(len(Is) - 1)}
E5, r5 = Us[0], -pentes.pop()
U125, Icc5 = E5 - r5 * 1.25, E5 / r5
V.ok(not pentes and E5 == 6.0 and abs(r5 - 1.6) < 1e-9 and Us == [6.0, 5.6, 5.2, 4.8, 4.4], f"a5 : points alignés, E = {E5} V, r = {r5:g} Ω")
V.cle(q, [E5 == 6.0, False, abs(U125 - 4.0) < 1e-9, abs(Icc5 - 9.6) < 1e-9, abs(r5 * 0.25 - 0.40) < 1e-9])
V.ok(abs(E5 * r5 - 9.6) < 1e-9 and abs(Icc5 - 3.75) < 1e-9, f"a5 : distracteur 9,6 = E × r ; vrai court-circuit {Icc5} A")
V.ok(all(f"({i},{u})" in FIG["a5_enonce"] for i, u in zip(Is, Us)) and "6.0-1.6*x" in FIG["a5_corrige"]
     and "(1.25,4)" in FIG["a5_corrige"], "a5 : points mesurés, droite U = 6,0 − 1,6 I et point (1,25 ; 4,0)")

# ================================================================ quiz 2
V.titre("Quiz 2 : puissance, énergie et effet Joule")
q = Q["b1"]
Eb = 1.8 * 10 / 60
V.cle(q, [abs(nombre(c) - Eb) < 1e-9 for c in q["choix"]])
V.ok(abs(1.8 * 0.10 - 0.18) < 1e-12 and abs(1800 * 10 / 1000 - 18) < 1e-12, "b1 : distracteurs 0,18 (10 min = 0,10 h) et 18 (W × min)")
V.vf(Q["b2"], False)
B2 = POINTS["b2"]
V.ok(B2["lampe"] > B2["micro"] and 1200 > 8 and abs(B2["lampe"] - 0.8) < 1e-12 and abs(B2["micro"] - 0.6) < 1e-12,
     "b2 : la lampe (8 W, 100 h : 0,80 kWh) consomme plus que le micro-ondes (1 200 W, 30 min : 0,60 kWh)")
V.ok(f"({B2['lampe'] * B2['k']:.3f}," in FIG["b2_corrige"] and f"({B2['micro'] * B2['k']:.3f}," in FIG["b2_corrige"],
     "b2_corrige : barres proportionnelles aux énergies")
q = Q["b3"]
V.saisies(q, 3680 / 230, 0.1)
V.ok(3680 / 230 == 16 and abs(230 / 3680 - 0.0625) < 1e-12, "b3 : I = 16 A ; distracteur U/P = 0,0625")
q = Q["b4"]
cles = [("grille-pain", "Utile", "dore"), ("fusible", "Utile", "fond"), ("ligne", "Nuisible", "haute tension"),
        ("processeur", "Nuisible", "ventilateur")]
V.ok(all(a in gch.lower() and b in dr and c in dr for (a, b, c), gch, dr in zip(cles, q["gauche"], q["droite"])),
     "b4 : effet Joule utile (grille-pain, fusible) et nuisible (ligne, processeur)")
q = Q["b5"]
B5 = POINTS["b5"]
I1, I2 = B5["I"]
P1, P2 = B5["PJ"]
V.ok(I1 == 40 and I2 == 4 and P1 == 4000 and P2 == 40 and P1 / B5["P"] == 0.02, f"b5 : I = {I1:g} et {I2:g} A ; pertes {P1:g} et {P2:g} W")
V.cle(q, [I1 == 40, abs(P1 - 4.0e3) < 1e-9 and abs(P1 / 2.0e5 - 0.02) < 1e-12, P1 / P2 == 10, P2 == 40, False])
V.ok(P1 / P2 == 100 and all(s in FIG["b5_corrige"] for s in ("$40$ A", "$4{,}0$ kW ($2{,}0\\ \\%$)", "$4{,}0$ A", "$40$ W")),
     "b5_corrige : tableau = valeurs calculées ; pertes divisées par 100")

# ================================================================ quiz 3
V.titre("Quiz 3 : bilan de puissance, rendement et programmes")
q = Q["c1"]
eta = 420 / 600
V.cle(q, [abs(nombre(c) - eta) < 1e-9 and "W" not in c for c in q["choix"]])
V.ok(abs(600 / 420 - 1.43) < 0.01 and abs(1 - eta - 0.30) < 1e-12 and 600 - 420 == 180, "c1 : distracteurs 1,4 (inverse), 0,30 (pertes), 180 W")
V.vf(Q["c2"], False)
q = Q["c3"]
C3 = POINTS["c3"]
I3 = 12 / (5.6 + 0.40)
eta3 = 5.6 * I3 ** 2 / (12 * I3)
V.saisies(q, 100 * eta3, 0.5)
V.ok(abs(I3 - 2.0) < 1e-12 and abs(C3["Pu"] - 22.4) < 1e-9 and abs(C3["Pt"] - 24) < 1e-9 and abs(C3["Pj"] - 1.6) < 1e-9
     and abs(C3["Pu"] + C3["Pj"] - C3["Pt"]) < 1e-9, f"c3 : I = 2,0 A ; 24 W = 22,4 W + 1,6 W ; η = {100 * eta3:.2f} %")
V.ok(abs(100 / eta3 - 107.1) < 0.1 and abs(100 * (1 - eta3) - 6.67) < 0.01, "c3 : distracteurs 107 (inverse) et 6,7 (pertes)")
q = Q["c4"]
aff, code = executer(q["enonce"])
V.ok(aff == "184.0 kWh" and "`184.0 kWh`" in q["explication"] and abs(21 * 8760 / 1000 * 0.20 - 36.8) < 0.01,
     f"c4 : le programme affiche « {aff} » ; environ 37 € par an")
V.ok(all(len(l) <= 36 for l in code.split("\n")), "c4 : lignes de code courtes (téléphone)")
cles = [("total = 0", "nulle"), ("for nom, P", "un par un"), ("P * 8760", "wattheures"), ("/ 1000", "kilowattheures")]
V.ok(all(a in gch and b in dr for (a, b), gch, dr in zip(cles, q["gauche"], q["droite"])), "c4 : chaque morceau associé à son rôle")
q = Q["c5"]
aff, code = executer(q["enonce"])
V.ok(aff.split("\n") == ["400 132 1.7", "1200 44 5.2"] and "`400 132 1.7`" in q["enonce"] and "`1200 44 5.2`" in q["enonce"],
     f"c5 : le programme affiche « {' / '.join(aff.split(chr(10)))} »")
V.ok(all(len(l) <= 36 for l in code.split("\n")), "c5 : lignes de code courtes (téléphone)")
C5 = POINTS["c5"]
V.cle(q, [True, C5["R"][1] > C5["R"][0], abs(C5["I"][1] - 5.2) < 0.05, True, False])
V.ok(all(abs(230 * i - p) < 1e-9 for i, p in zip(C5["I"], C5["P"])), "c5 : U × I redonne bien 400 W et 1 200 W")

# ================================================================ épreuve
V.titre("Épreuve de synthèse : un robot tondeuse")
E, r, I, cap, Pm = 24.0, 0.25, 8.0, 5.0, 132.0
V.cle(Q["x1"], [c.startswith("Des électrons libres, de la borne $-$") for c in Q["x1"]["choix"]])
Qx = cap * 3600
V.saisies(Q["x2"], Qx / 1e4, 0.02)
V.ok(Qx == 18000 and abs(cap * 60 / 1e4 - 0.03) < 1e-12 and abs(Qx / e - 1.125e23) < 1e18, "x2 : Q = 1,8e4 C ; distracteur ×60 ; N ≈ 1,1e23")
U = E - r * I
V.cle(Q["x3"], [abs(nombre(c) - U) < 1e-9 for c in Q["x3"]["choix"]])
V.ok(U == 22 and E - I == 16 and E + r * I == 26, "x3 : U = 22 V ; distracteurs 16 et 26")
P = U * I
V.saisies(Q["x4"], P, 1)
V.ok(P == 176 and E * I == 192 and U / I == 2.75 and r * I ** 2 == 16, "x4 : P = 176 W ; distracteurs 192, 2,75, 16")
dt = cap / I
En = P * dt
V.saisies(Q["x5"], En, 1)
V.ok(dt == 0.625 and En == 110 and E * cap == 120 and P * cap == 880 and P * I == 1408 and abs(En * 3600 - 3.96e5) < 1e-6,
     "x5 : Δt = 0,625 h ; 110 Wh (4,0e5 J) ; distracteurs 120, 880, 1 408")
V.cle(Q["x6"], [E * I == 192, r * I ** 2 == 2.0, r * I ** 2 == 16, r * (2 * I) ** 2 == 2 * r * I ** 2, E * I - r * I ** 2 == P])
V.ok(r * I == 2.0 and r * (2 * I) ** 2 == 64, "x6 : 2,0 V = r I (tension, pas puissance) ; 64 W à 16 A")
eta_g = Pm / (E * I)
V.saisies(Q["x7"], 100 * eta_g, 0.6)
V.ok(abs(eta_g - 0.6875) < 1e-12 and abs(Pm / P - 0.75) < 1e-12 and round(100 * P / (E * I)) == 92 and round(100 * E * I / Pm) == 145
     and abs(eta_g - (P / (E * I)) * (Pm / P)) < 1e-12 and E * I - Pm == 60 and P - Pm == 44,
     "x7 : η = 68,75 % = 0,92 × 0,75 ; pertes 16 + 44 = 60 W ; distracteurs 75, 92, 145")
q = Q["x8"]
aff, code = executer(q["enonce"])
V.ok(aff == "0.15 3.6" and "`0.15 3.6`" in q["enonce"] and abs(E * cap / 1000 - 0.12) < 1e-12,
     f"x8 : le programme affiche « {aff} » ; 0,12 kWh ≈ E × capacité")
V.ok(all(len(l) <= 36 for l in code.split("\n")), "x8 : lignes de code courtes (téléphone)")
V.cle(q, [c.startswith("Chaque recharge prend") for c in q["choix"]])
X3 = POINTS["x3"]
V.ok(X3["U"] == U and f"rectangle (1.0,{X3['U'] * X3['k']:.3f})" in FIG["x3_corrige"] and X3["k"] == 0.125,
     "x3_corrige : barre E = U + r I à l'échelle 1 cm pour 8 V")
X6 = POINTS["x6"]
V.ok(X6["EI"] == E * I and X6["UI"] == P and X6["rI2"] == r * I ** 2, "x6_corrige : bandes 192 = 176 + 16 W")

# ================================================================ figures
V.titre("Figures")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
