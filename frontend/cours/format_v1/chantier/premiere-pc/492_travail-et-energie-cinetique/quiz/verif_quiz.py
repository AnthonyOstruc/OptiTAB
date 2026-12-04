# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Travail et énergie cinétique » (physique-chimie Première, notion 492).

Énergies cinétiques, travaux F × AB × cos α, travaux du poids m g (zA − zB), théorème de l'énergie cinétique (vitesses,
forces, distances), distances de freinage proportionnelles à v² ; les trois programmes Python des énoncés sont
EXÉCUTÉS et leurs affichages comparés au texte ; forces des figures à l'échelle annoncée et en équilibre quand la vitesse
est constante ; bilans en cascade et barres égaux aux valeurs calculées ; données absentes du cours, des exercices et
de la fiche ; distracteurs des saisies = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import cos, radians, sin, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
g = 9.8


def nombre(t):
    """Premier nombre d'un texte LaTeX ($3{,}0$, $1\\,200$, $1{,}4 \\times 10^{5}$, $-1{,}6$…)."""
    m = re.search(r"(-?)(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?", t)
    v = float(m.group(2).replace("\\,", "").replace("{,}", "."))
    if m.group(3):
        v *= 10 ** int(m.group(3))
    return -v if m.group(1) == "-" else v


def programme(texte):
    code = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(code) == 1, "un seul programme par énoncé"
    return code[0]


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def courtes(code):
    return all(len(ligne) <= 36 for ligne in code.split("\n"))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_494.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_432.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
for mot in ("scooter", "poussette", "péniche", "halage", "livre", "étagère", "ascenseur", "escalier", "plongeoir",
            "plongeu", "skate", "curling", "fontaine", "tyrolienne", "montagnes russes", "wagon", "moto",
            "1\\,176", "28{,}8", "57{,}6", "1\\,813", "1\\,300", "126\\,200", "137\\,200", "14\\,700", "22{,}5",
            "13{,}6", "19{,}1", "18{,}0", "12{,}5", "13{,}1", "1{,}56", "1{,}47"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(not re.search(r"(?<![\d,\\])500\$ kg", tout), "« 500 kg » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a3_enonce", "a5_enonce", "b5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("1{,}8" not in FIG["a3_enonce"] and "cos" not in FIG["a3_enonce"], "a3_enonce : ni le résultat ni la projection")
V.ok("5{,}6" not in FIG["a5_enonce"] and "cos" not in FIG["a5_enonce"], "a5_enonce : ni travaux ni projection")
V.ok("196" not in FIG["b5_enonce"] and "1\\,176" not in FIG["b5_enonce"] and "980" not in FIG["b5_enonce"],
     "b5_enonce : ni travaux ni énergies")
V.ok("22{,}5" not in FIG["ex_enonce"] and "kJ" not in FIG["ex_enonce"], "ex_enonce : données seules")

# ================================================================ quiz 1
V.titre("Quiz 1 : énergie cinétique et travail d'une force")
q = Q["a1"]
v = 54 / 3.6
Ec = 0.5 * 150 * v ** 2
V.cle(q, [abs(nombre(c) - Ec) / Ec < 0.03 for c in q["choix"]])
V.ok(v == 15 and Ec == 16875 and abs(0.5 * 150 * 54 ** 2 - 2.187e5) < 1 and 0.5 * 150 * 15 == 1125 and 150 * 225 == 33750,
     "a1 : Ec = 16 875 J ; distracteurs km/h (2,2e5), sans carré (1,1e3), sans ½ (3,4e4)")
V.vf(Q["a2"], abs((0.5 / 2) ** 2 / 0.5 ** 2 - 0.25) < 1e-12)
q = Q["a3"]
A3 = POINTS["a3"]
W = A3["F"] * A3["AB"] * cos(radians(A3["alpha"]))
V.saisies(q, W / 1000, 0.05)
V.ok(abs(W - 1812.6) < 0.1 and A3["F"] * A3["AB"] == 2000 and abs(2000 * sin(radians(25)) - 845) < 1,
     f"a3 : W = {W:.1f} J ; distracteurs sans cosinus (2,0 kJ) et avec sinus (0,85 kJ)")
xe, ye = A3["fin"]
hx, hy = A3["H"]
V.ok(abs(sqrt((xe - hx) ** 2 + (ye - hy) ** 2) - A3["F"] / A3["ech"]) < 1e-9 and abs((hy - ye) / (xe - hx) - 0.4663) < 1e-3
     and ye > 1.15 + 0.3, "a3 : vecteur F à 25° sous l'horizontale, depuis la poignée, au-dessus de la nacelle")
V.ok("45$ N" in FIG["a3_corrige"] and abs(50 * cos(radians(25)) - 45.3) < 0.1 and abs(50 * sin(radians(25)) - 21.1) < 0.1,
     "a3_corrige : composantes 45 N et 21 N")
q = Q["a4"]
coef = [cos(radians(a)) for a in (0, 60, 90, 180)]
V.ok([round(c, 12) for c in coef] == [1, 0.5, 0, -1] and q["droite"][0].startswith(r"$W = F \times AB$")
     and "0{,}5" in q["droite"][1] and q["droite"][2].startswith("$W = 0$") and q["droite"][3].startswith("$W = -F"),
     "a4 : paires α ↔ cos α (1 ; 0,5 ; 0 ; −1)")
q = Q["a5"]
A5 = POINTS["a5"]
WT = A5["T"] * 40 * cos(radians(A5["alpha"]))
Wf = -A5["f"] * 40
V.cle(q, [abs(WT - 5.6e4) < 0.05e4, abs(A5["T"] * 40 - WT) < 1, Wf == -5.2e4, False, abs(WT + Wf - 4.4e3) < 0.05e3])
V.ok(A5["T"] * 40 == 6.0e4 and abs(WT - Wf - 1.08e5) < 0.01e5, "a5 : distracteur sans cosinus (6,0e4) ; erreur de signe → 1,1e5")
xe, ye = A5["fin_T"]
bx, by = A5["bow"]
V.ok(abs(sqrt((xe - bx) ** 2 + (ye - by) ** 2) - A5["T"] / A5["ech"]) < 1e-9
     and f"({A5['G'][0] - A5['f'] / A5['ech']:.3f},{A5['G'][1]:.3f})" in FIG["a5_enonce"],
     "a5 : T (1,2 cm) et f (1,04 cm) à l'échelle 1 cm pour 1 250 N, f depuis G")

# ================================================================ quiz 2
V.titre("Quiz 2 : travail du poids et théorème")
q = Q["b1"]
B1 = POINTS["b1"]
W = B1["m"] * g * (B1["zA"] - B1["zB"])
V.cle(q, [abs(nombre(c) - W) < 0.6 for c in q["choix"]])
V.ok(abs(W - 14.112) < 1e-9 and abs(1.2 * g * 1.8 - 21.17) < 0.01 and abs(1.2 * g * 0.6 - 7.06) < 0.01,
     "b1 : W = +14 J ; distracteurs 21 J (sol) et 7,1 J (bureau seul)")
V.ok(f"(0.6,{B1['zA'] * B1['ech'] - 0.15:.3f})" in FIG["b1_corrige"] and B1["zA"] * B1["ech"] == 3.6 and B1["zB"] * B1["ech"] == 1.2,
     "b1_corrige : altitudes à l'échelle (2 cm par mètre)")
V.vf(Q["b2"], False)
q = Q["b3"]
v = sqrt(2 * g * 10)
V.saisies(q, v, 0.2)
V.ok(abs(v - 14) < 1e-9 and 2 * g * 10 == 196 and abs(sqrt(g * 10) - 9.9) < 0.01, "b3 : v = 14 m/s ; distracteurs 196, 9,9, 98")
q = Q["b4"]
e = q["etapes"]
V.ok("bilan" in e[0] and e[1].startswith("Calculer le travail") and "E_c(B) - E_c(A)" in e[2] and e[3].startswith("Isoler"),
     "b4 : bilan des forces → travaux → théorème → résolution")
q = Q["b5"]
B5 = POINTS["b5"]
v0 = sqrt(2 * g * 3.0)
V.cle(q, [abs(B5["WP"] - 1176) < 1e-9, abs(B5["EcB"] - 980) < 1e-9, B5["Wf"] > 0, abs(v0 - 7.7) < 0.05, False])
V.ok(abs(B5["Wf"] + 196) < 1e-9 and abs(v0 - 7.668) < 1e-3, "b5 : W(f) = 980 − 1 176 = −196 J ; v sans frottements ≈ 7,7 m/s")
V.ok(f"{1176 * B5['k']:.3f}" in FIG["b5_corrige"] and f"{980 * B5['k']:.3f}" in FIG["b5_corrige"],
     "b5_corrige : barres 1 176 J et 980 J à l'échelle")

# ================================================================ quiz 3
V.titre("Quiz 3 : théorème et programmes")
q = Q["c1"]
d2 = 6.0 * (60 / 30) ** 2
V.cle(q, [nombre(c) == d2 for c in q["choix"]])
V.ok(d2 == 24 and "(axis cs:60,24)" in FIG["c1_corrige"] and "(axis cs:30,6)" in FIG["c1_corrige"]
     and "{6*(x/30)^2}" in FIG["c1_corrige"], "c1 : d ∝ v² ; 6,0 m → 24 m ; courbe et points du corrigé")
V.vf(Q["c2"], False)
q = Q["c3"]
C3 = POINTS["c3"]
fr = C3["Ec"] / C3["d"]
V.saisies(q, fr, 0.05)
V.ok(abs(C3["Ec"] - 57.6) < 1e-9 and abs(fr - 2.0) < 1e-12 and abs(C3["m"] * C3["v"] ** 2 / C3["d"] - 4.0) < 1e-12
     and abs(0.5 * C3["m"] * C3["v"] / C3["d"] - 0.833) < 1e-3 and abs(fr / (C3["m"] * g) - 0.0102) < 1e-4,
     "c3 : Ec = 57,6 J ; f = 2,0 N (≈ 1 % du poids) ; distracteurs 4,0, 57,6, 0,83")
q = Q["c4"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["4 0.8", "8 3.3", "16 13.1"] and all(f"`{l}`" in q["explication"] for l in aff.split("\n")),
     f"c4 : le programme affiche {aff.splitlines()} (cité dans le corrigé)")
V.ok(courtes(code), "c4 : lignes de code courtes (téléphone)")
V.ok("pesanteur" in q["droite"][0] and "une par une" in q["droite"][1] and q["droite"][2].startswith("Hauteur")
     and q["droite"][3].startswith("Arrondir") and q["gauche"][2] == "`v ** 2 / (2 * g)`", "c4 : paires morceau ↔ rôle")
C4 = POINTS["c4"]
V.ok(all(f"{h * C4['k']:.3f}" in FIG["c4_corrige"] for h in C4["h"]) and abs(C4["h"][2] / C4["h"][1] - 4) < 1e-12,
     "c4_corrige : hauteurs des barres à l'échelle ; vitesse × 2 → hauteur × 4")
q = Q["c5"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["0 22.1", "20 18.0", "40 12.5"] and all(f"`{l}`" in q["enonce"] for l in aff.split("\n")),
     f"c5 : le programme affiche {aff.splitlines()} (cité dans l'énoncé)")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")
try:
    executer(code.replace("[0, 20, 40]", "[60]"))
    erreur60 = False
except ValueError:
    erreur60 = True
v0 = sqrt(2 * g * 25)
v_lourd = sqrt(2 * (90 * g * 25) / 90)
V.cle(q, [abs(v0 - 22) < 0.5 and abs(v0 * 3.6 - 80) < 1, "Ec = m * g * h - f * L" in code,
          abs(18.0 / 12.5 - 2) < 0.05, erreur60, v_lourd > v0 + 1e-9])
C5 = POINTS["c5"]
V.ok(C5["Ec"] == [14700, 9700, 4700, -300] and "erreur" in FIG["c5_corrige"] and "14\\,700" in FIG["c5_corrige"],
     "c5_corrige : tableau des énergies (14 700 ; 9 700 ; 4 700 ; −300 J)")

# ================================================================ épreuve
V.titre("Épreuve de synthèse : un wagon de montagnes russes")
EX = POINTS["ex"]
m, f = EX["m"], EX["f"]
vA = 7.2 / 3.6
EcA = 0.5 * m * vA ** 2
V.ok(abs(vA - EX["vA"]) < 1e-12 and EcA == EX["EcA"] == 1000, "x : vA = 2,0 m/s ; Ec(A) = 1 000 J")
V.cle(Q["x1"], [abs(nombre(c) - EcA) < 1 for c in Q["x1"]["choix"]])
V.ok(abs(0.5 * m * 7.2 ** 2 - 1.296e4) < 1 and m * vA ** 2 == 2000 and 0.5 * m * vA == 500,
     "x1 : distracteurs km/h (1,3e4), sans ½ (2,0e3), sans carré (500)")
V.vf(Q["x2"], True)
WP = m * g * (0 - EX["zB"])
V.cle(Q["x3"], [abs(nombre(c) - WP) < 500 for c in Q["x3"]["choix"]])
V.ok(abs(WP + 1.47e5) < 1e-6 and abs(m * g * EX["AB"] - 2.94e5) < 1e-6 and m * EX["zB"] == 1.5e4,
     "x3 : W(P) = −1,47e5 J ; distracteurs rails (−2,94e5) et sans g (−1,5e4)")
WT = -(WP - f * EX["AB"])
V.saisies(Q["x4"], WT / 1e5, 0.01)
V.ok(abs(WT - 1.56e5) < 1e-6 and abs(EX["WT"] - WT) < 1e-6 and abs(-WP - f * EX["AB"] - 1.38e5) < 1e-6,
     "x4 : W(T) = 1,56e5 J ; distracteurs sans frottements (1,47) et signe (1,38)")
EcC = EcA + m * g * (EX["zB"] - EX["zC"]) - f * EX["BC"]
vC = sqrt(2 * EcC / m)
V.saisies(Q["x5"], vC, 0.05)
V.ok(abs(EcC - 126200) < 1e-6 and abs(sqrt(2 * (EcA + m * g * 28) / m) - 23.5) < 0.05
     and abs(sqrt(2 * (m * g * 28 - f * 80) / m) - 22.38) < 0.01 and round(vC ** 2) == 505 and abs(vC * 3.6 - 81) < 0.5,
     f"x5 : Ec(C) = 126 200 J ; vC = {vC:.3f} m/s ; distracteurs 23,5 (sans frottements), 22,4 (sans Ec(B)), 505 (v²)")
F = EcC / EX["CD"]
V.cle(Q["x6"], [True, False, abs(F - 5.0e3) < 0.1e3, abs(4 * EX["CD"] - 50) < 1e-9, True])
V.ok(abs(F - 5048) < 1 and 4 * EX["CD"] == 100, "x6 : F ≈ 5,0e3 N ; vitesse × 2 → 100 m")
besoin = m * g * (EX["zE"] - EX["zC"]) + f * EX["CE"]
V.cle(Q["x7"], [False, besoin > EcC and abs(besoin - 1.334e5) < 50 and abs(EcC - 1.262e5) < 50, False, False])
V.ok(abs(besoin - EcC - 7200) < 1e-6 and abs(EcA + m * g * (EX["zB"] - EX["zE"]) - 10800) < 1e-6
     and f * (EX["BC"] + EX["CE"]) == 18000 and EcA + m * g * (EX["zB"] - EX["zE"]) > 0,
     "x7 : il manque 7 200 J ; marge 1,08e4 J sans frottements, frottements 1,8e4 J sur 120 m")
q = Q["x8"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["20 13.6", "10 19.1", "2 22.5"] and all(f"`{l}`" in q["enonce"] for l in aff.split("\n")),
     f"x8 : le programme affiche {aff.splitlines()} (cité dans l'énoncé)")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")
V.ok(abs(float(aff.split("\n")[-1].split()[1]) - round(vC, 1)) < 1e-9, "x8 : la dernière ligne redonne vC (question 5)")
V.cle(q, [c.startswith("`z` est l'altitude d'un point") for c in q["choix"]])
V.ok([round(v, 1) for _, _, _, v in EX["x8"]] == [13.6, 19.1, 22.5] and "46\\,250" in FIG["x8_corrige"],
     "x8_corrige : tableau identique à l'affichage du programme")

# ================================================================ figures
V.titre("Figures")
X2 = POINTS["x2"]
P, R, T = X2["P"], X2["R"], X2["T"]
b = radians(X2["beta"])
V.ok(abs(T - (P * sin(b) + f)) < 1e-9 and abs(R - P * cos(b)) < 1e-9 and abs(T * EX["AB"] - WT) < 1e-6,
     "x2_corrige : vitesse constante → T = P sin 30° + f = 2 600 N, R = P cos 30° ; T × 60 m = W(T) de la question 4")
for nom, val, depart in (("P", P, X2["G"]), ("R", R, X2["C"])):
    xe, ye = X2["fins"][nom]
    V.ok(abs(sqrt((xe - depart[0]) ** 2 + (ye - depart[1]) ** 2) - val / X2["ech"]) < 1e-9,
         f"x2_corrige : {nom} = {val:.0f} N dessiné à l'échelle depuis son point d'application")
xe, ye = X2["fins"]["T"]
cx, cy = X2["C"]
V.ok(abs((ye - cy) - (xe - cx) * sin(b) / cos(b) - 0.3 / cos(b)) < 1e-9
     and abs(sqrt((xe - cx) ** 2 + (ye - cy) ** 2) - sqrt((0.7 + T / X2["ech"]) ** 2 + 0.3 ** 2)) < 1e-9,
     "x2_corrige : T parallèle aux rails, à l'échelle, depuis l'avant du wagon")
V.ok(abs(X2["fins"]["P"][0] - X2["G"][0]) < 1e-12 and abs((X2["fins"]["R"][0] - cx) / (X2["fins"]["R"][1] - cy) + sin(b) / cos(b)) < 1e-9,
     "x2_corrige : P vertical depuis G, R perpendiculaire aux rails")
X4, X5, X6 = POINTS["x4"], POINTS["x5"], POINTS["x6"]
V.ok(f"{157 * X4['k']:.3f}" in FIG["x4_corrige"] and f"{EcC / 1000 * X5['k']:.3f}" in FIG["x5_corrige"]
     and f"{EcC / 1000 * X6['k']:.3f}" in FIG["x6_corrige"], "x4, x5, x6 : cascades à l'échelle des travaux calculés")
X7 = POINTS["x7"]
V.ok(f"{EcC / 1000 * X7['k']:.3f}" in FIG["x7_corrige"] and f"{besoin / 1000 * X7['k']:.3f}" in FIG["x7_corrige"],
     "x7_corrige : barres 126,2 et 133,4 kJ à l'échelle")
PR = EX["profil"]
V.ok(abs(PR["B"][1] / PR["B"][0] - 30 / sqrt(60 ** 2 - 30 ** 2)) < 1e-9 and abs(PR["D"][0] - PR["C"][0] - 25 / 15) < 1e-9
     and abs(PR["C"][1] - 2.0 / 15) < 1e-9, "ex_enonce : montée de 60 m à 30°, zone CD de 25 m, même échelle (1 cm pour 15 m)")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
