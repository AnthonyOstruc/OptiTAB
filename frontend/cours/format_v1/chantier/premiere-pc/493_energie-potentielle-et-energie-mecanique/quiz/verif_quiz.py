# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Énergie potentielle et énergie mécanique » (physique-chimie Première, notion 493).

Énergies potentielles m g z (signe selon l'origine, dénivellation h = L sin α), énergies mécaniques, conservation
(hauteur atteinte, vitesse d'arrivée, masse qui se simplifie), ΔEm = W(Fnc) (énergie dissipée, force de frottement
moyenne, travail d'un câble) ; les trois programmes Python des énoncés sont EXÉCUTÉS et leurs affichages comparés au
texte ; barres d'énergie et forces des figures à l'échelle ; données absentes du cours, des exercices et de la fiche ;
distracteurs des saisies = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import asin, cos, degrees, radians, sin, sqrt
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


def proche(a, b, rel=0.02):
    return abs(a - b) <= rel * abs(b)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_495.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_433.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les quatre parties du cours")
for mot in ("palette", "grue", "gouffre", "spéléo", "funiculaire", "noix de coco", "cocotier", "toboggan", "dauphin",
            "parapent", "roue libre", "cycliste", "téléphérique", "glaçon", "saladier", "goulotte", "colis", "luge",
            "grêlon", "fusée", "parachute", "freine", "82\\,320", "2\\,367", "19\\,816", "10\\,816", "54{,}9", "22{,}4",
            "20{,}6", "50{,}5", "11{,}8", "12{,}6", "6{,}2", "4\\,704"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a3_enonce", "a4_enonce", "a5_enonce", "b3_enonce", "b5_enonce", "c1_enonce", "c3_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok("103" not in FIG["a3_enonce"] and "sin" not in FIG["a3_enonce"], "a3_enonce : ni la dénivellation ni le sinus")
V.ok("220" not in FIG["a4_enonce"] and "176" not in FIG["a4_enonce"], "a4_enonce : positions seules, sans énergies")
V.ok("12{,}6" not in FIG["a5_enonce"] and "2\\,367" not in FIG["a5_enonce"], "a5_enonce : ni vitesse d'arrivée ni énergie")
V.ok("27" not in FIG["b3_enonce"] and "J" not in FIG["b3_enonce"], "b3_enonce : données seules")
V.ok("10^{7}" not in FIG["b5_enonce"] and "$600" not in FIG["b5_enonce"], "b5_enonce : ni dénivelé calculé ni énergie")
V.ok("10^{-3}" not in FIG["c1_enonce"] and "perdu" not in FIG["c1_enonce"], "c1_enonce : hauteurs seules")
V.ok("6{,}5" not in FIG["c3_enonce"] and "618" not in FIG["c3_enonce"], "c3_enonce : ni vitesse de sortie ni énergie")
V.ok("22{,}4" not in FIG["ex_enonce"] and "54{,}9" not in FIG["ex_enonce"] and "J" not in FIG["ex_enonce"],
     "ex_enonce : données seules (ni altitude sans frottements ni énergie)")

# ================================================================ quiz 1
V.titre("Quiz 1 : énergie potentielle et énergie mécanique")
A1 = POINTS["a1"]
Epp = 350 * g * 24
V.cle(Q["a1"], [abs(nombre(c) - Epp) < 0.05e4 for c in Q["a1"]["choix"]])
V.ok(Epp == A1["Epp"] and abs(Epp - 82320) < 1e-6 and 350 * 24 == 8400 and abs(350 * g - 3430) < 1e-9,
     "a1 : Epp = 82 320 J ; distracteurs sans g (8,4e3), sans z (3,4e3), signe (−8,2e4)")
V.ok("82\\,320" in FIG["a1_corrige"] and f"{24 * A1['k']:.3f}" in FIG["a1_corrige"], "a1_corrige : toit à 24 m (échelle 0,15 cm/m)")
V.vf(Q["a2"], -120 * g * 70 < 0)
V.ok(f"{-120 * POINTS['a2']['k']:.3f}" in FIG["a2_corrige"], "a2_corrige : fond à −120 m à l'échelle")
A3 = POINTS["a3"]
h = 300 * sin(radians(20))
dE = 6000 * g * h
V.saisies(Q["a3"], dE / 1e6, 0.05)
V.ok(abs(h - 102.6) < 0.05 and abs(dE / 1e6 - 6.03) < 0.01 and abs(6000 * g * 300 / 1e6 - 17.64) < 1e-9
     and abs(6000 * g * 300 * cos(radians(20)) / 1e6 - 16.58) < 0.01 and abs(6000 * 300 * sin(radians(20)) / 1e6 - 0.62) < 0.01,
     "a3 : h ≈ 103 m, ΔEpp ≈ 6,0 MJ ; distracteurs 17,6 (longueur), 16,6 (cos), 0,62 (sans g)")
T = A3["T"]
V.ok(abs(sqrt(T[0] ** 2 + T[1] ** 2) - 300 / A3["ech"]) < 1e-9 and abs(degrees(asin(T[1] / (300 / A3["ech"]))) - 20) < 1e-9,
     "a3 : voie de 300 m à 20°, à l'échelle 1 cm pour 50 m")
A4 = POINTS["a4"]
Em = 1.5 * g * 15
attendus = [(0, Em), (Em - 1.5 * g * 12, 1.5 * g * 12), (Em / 2, Em / 2), (Em, 0)]
V.ok(abs(Em - 220.5) < 1e-9 and abs(attendus[1][0] - 44.1) < 1e-9 and abs(attendus[1][1] - 176.4) < 1e-9
     and abs(Em / 2 - 110.25) < 1e-9, "a4 : Em = 220 J ; à 12 m : 44 J et 176 J ; à mi-hauteur : 110 J chacune")
d = Q["a4"]["droite"]
V.ok(d[0].startswith("$E_c = 0$") and "44" in d[1] and "176" in d[1] and "E_c = E_{pp}" in d[2] and "110" in d[2]
     and d[3].endswith("$E_{pp} = 0$"), "a4 : paires position ↔ énergies")
V.ok(abs(sqrt(Em / 2 / Em) - 0.707) < 1e-3, "a4 : à mi-hauteur, v = 71 % de la vitesse finale (erreur fréquente)")
V.ok(all(abs(ep + ec - Em) < 1e-9 for ep, ec in zip(A4["Epp"], A4["Ec"])) and f"{Em * A4['kb']:.3f}" in FIG["a4_corrige"],
     "a4_corrige : barres empilées Ec + Epp = Em à l'échelle")
A5 = POINTS["a5"]
EmA = 0.5 * 30 * 1.0 ** 2 + 30 * g * 8.0
vB = sqrt(2 * EmA / 30)
V.cle(Q["a5"], [True, abs(EmA - 2.4e3) < 0.05e3, sqrt(2 * (0.5 * 60 + 60 * g * 8) / 60) > 1.5 * vB, False, abs(vB - 12.6) < 0.05])
V.ok(abs(EmA - 2367) < 1e-9 and abs(sqrt(1 + 2 * g * 8) - vB) < 1e-9 and abs(sqrt(2 * g * 8) - 12.52) < 0.01,
     "a5 : Em(A) = 2 367 J ; vB = √(vA² + 2gh) ≈ 12,6 m/s, indépendante de la masse")
V.ok(abs(A5["Em"] - EmA) < 1e-9 and f"{EmA * A5['kb']:.3f}" in FIG["a5_corrige"] and f"{8.0 * A5['k']:.3f}" in FIG["a5_enonce"],
     "a5 : barres à l'échelle ; départ à 8,0 m sur l'énoncé")

# ================================================================ quiz 2
V.titre("Quiz 2 : conservation ou non de l'énergie mécanique")
hd = 11 ** 2 / (2 * g)
V.cle(Q["b1"], [abs(nombre(c) - hd) < 0.06 for c in Q["b1"]["choix"]])
V.ok(abs(hd - 6.17) < 0.01 and abs(11 / (2 * g) - 0.56) < 0.01 and abs(11 ** 2 / g - 12.3) < 0.1 and abs(11 / g - 1.12) < 0.01,
     "b1 : h = v²/2g ≈ 6,2 m ; distracteurs 0,56 (sans carré), 12 (sans 2), 1,1 (v/g)")
V.ok(f"{hd * POINTS['b1']['k']:.3f}" in FIG["b1_corrige"], "b1_corrige : sommet à l'échelle (0,5 cm/m)")
V.vf(Q["b2"], False)
B3 = POINTS["b3"]
EmA = 0.5 * 80 * 25 + 80 * g * 24
EmB = 0.5 * 80 * 225
fr = (EmA - EmB) / 400
V.saisies(Q["b3"], fr, 0.5)
V.ok(abs(EmA - 19816) < 1e-9 and EmB == 9000 and abs(fr - 27.04) < 1e-9 and abs((80 * g * 24 - EmB) / 400 - 24.54) < 0.01
     and abs((EmA + EmB) / 400 - 72.04) < 0.01 and abs(B3["f"] - fr) < 1e-9,
     "b3 : Em(A) = 19 816 J, Em(B) = 9 000 J, f ≈ 27 N ; distracteurs 24,5 (sans Ec(A)), 72 (signe)")
V.ok(f"{EmA * B3['k']:.3f}" in FIG["b3_corrige"] and f"{EmB * B3['k']:.3f}" in FIG["b3_corrige"], "b3_corrige : cascade à l'échelle")
e = Q["b4"]["etapes"]
V.ok("bilan des forces" in e[0] and "origine" in e[1] and "E_m(A)" in e[2] and "-f \\times L" in e[3],
     "b4 : forces → origine → énergies mécaniques → force")
B5 = POINTS["b5"]
dEpp = 2400 * g * 600
V.cle(Q["b5"], [True, False, abs(dEpp - 1.4e7) < 0.05e7, abs(dEpp - 1.4e7) < 0.05e7, -dEpp > 0])
V.ok(abs(dEpp - 1.4112e7) < 1 and abs(B5["dE"] - dEpp) < 1e-6, "b5 : ΔEpp = W(câble) ≈ 1,4e7 J ; W(P) = −1,4e7 J")
P, R, Tt = B5["P"], B5["R"], B5["T"]
b = radians(B5["beta"])
fins, Gc, C = B5["fins"], B5["G"], B5["C"]
V.ok(abs(R - P * cos(b)) < 1e-12 and abs(Tt - P * sin(b)) < 1e-12 and abs(R ** 2 + Tt ** 2 - P ** 2) < 1e-12,
     "b5_corrige : vitesse constante → R = P cos β, T = P sin β (somme nulle)")
V.ok(abs(fins["P"][0] - Gc[0]) < 1e-12 and abs(Gc[1] - fins["P"][1] - P) < 1e-12
     and abs(sqrt((fins["R"][0] - C[0]) ** 2 + (fins["R"][1] - C[1]) ** 2) - R) < 1e-9
     and abs(sqrt((fins["T"][0] - C[0]) ** 2 + (fins["T"][1] - C[1]) ** 2) - Tt) < 1e-9
     and abs((fins["T"][1] - C[1]) / (fins["T"][0] - C[0]) - sin(b) / cos(b)) < 1e-9
     and abs(Gc[0] - C[0]) < 1e-12,
     "b5_corrige : P vertical depuis G ; R et T depuis le chariot, à l'échelle ; T parallèle au câble ; G sous le chariot")

# ================================================================ quiz 3
V.titre("Quiz 3 : frottements et programmes")
C1 = POINTS["c1"]
dE = 0.020 * g * (0.054 - 0.060)
V.cle(Q["c1"], [abs(nombre(c) - abs(dE)) < 0.05e-3 if "J :" not in c else dE == 0 for c in Q["c1"]["choix"]])
V.ok(abs(dE + 1.176e-3) < 1e-12 and abs(0.020 * g * 0.6 - 0.1176) < 1e-12 and abs(0.020 * g * 0.054 - 1.06e-2) < 0.01e-2
     and abs(abs(dE) / (0.020 * g * 0.060) - 0.10) < 1e-9,
     "c1 : ΔEm = −1,2e-3 J (10 %) ; distracteurs cm (0,12 J), altitude finale seule (1,1e-2 J)")
A, B = C1["A"], C1["B"]
V.ok(abs(A[1] - 0.060 * C1["k"]) < 1e-9 and abs(B[1] - 0.054 * C1["k"]) < 1e-9
     and abs(A[0] ** 2 + (A[1] - C1["R"]) ** 2 - C1["R"] ** 2) < 1e-9 and abs(B[0] ** 2 + (B[1] - C1["R"]) ** 2 - C1["R"] ** 2) < 1e-9,
     "c1 : A et B sur la paroi du saladier, aux hauteurs 6,0 et 5,4 cm (échelle)")
V.vf(Q["c2"], False)
C3 = POINTS["c3"]
EmA = 0.5 * 15 * 4 + 15 * g * 4
vB = sqrt(2 * (EmA - 300) / 15)
V.saisies(Q["c3"], vB, 0.05)
V.ok(EmA == 618 and abs(vB - 6.51) < 0.01 and abs(sqrt(2 * EmA / 15) - 9.08) < 0.01 and abs(sqrt(2 * (588 - 300) / 15) - 6.20) < 0.01
     and abs(sqrt(2 * (EmA + 300) / 15) - 11.06) < 0.01 and abs(2 * 318 / 15 - 42.4) < 1e-9 and abs(C3["vB"] - vB) < 1e-12,
     "c3 : Em(A) = 618 J, vB ≈ 6,5 m/s ; distracteurs 9,1 (sans frottements), 6,2 (sans Ec(A)), 11,1 (signe), 42,4 (v²)")
V.ok(f"{618 * C3['kb']:.3f}" in FIG["c3_corrige"] and f"{318 * C3['kb']:.3f}" in FIG["c3_corrige"], "c3_corrige : cascade à l'échelle")
q = Q["c4"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["12 12.2", "10 18.0", "8 22.8"] and all(f"`{l}`" in q["explication"] for l in aff.split("\n")),
     f"c4 : le programme affiche {aff.splitlines()} (cité dans le corrigé)")
V.ok(courtes(code), "c4 : lignes de code courtes (téléphone)")
V.ok(q["gauche"] == ["`for v in [12, 10, 8]:`", "`m * g * h`", "`0.5 * m * v**2`", "`(Em_A - Em_B) / L`"]
     and all(g_.strip("`") in code for g_ in q["gauche"]) and "vitesse" in q["droite"][0] and "$A$" in q["droite"][1]
     and "$B$" in q["droite"][2] and "frottement" in q["droite"][3], "c4 : paires morceau ↔ rôle, morceaux présents dans le code")
C4 = POINTS["c4"]
V.ok([round(x, 1) for x in C4["f"]] == [12.2, 18.0, 22.8] and "22{,}8" in FIG["c4_corrige"] and "4\\,704" in FIG["c4_corrige"],
     "c4_corrige : tableau identique à l'affichage du programme")
q = Q["c5"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["0 11.8", "0.0001 0.8"] and all(f"`{l}`" in q["enonce"] for l in aff.split("\n")),
     f"c5 : le programme affiche {aff.splitlines()} (cité dans l'énoncé)")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")
C5 = POINTS["c5"]
Em0 = 0.004 * g * 300
vlim = sqrt(0.004 * g / 0.0001)
V.cle(q, [abs(Em0 - 11.8) < 0.05, False, 0.8 / Em0 < 0.10, False, abs(sqrt(2 * g * 300) - 77) < 0.5])
V.ok(abs(vlim - 19.8) < 0.05 and abs(0.5 * 0.004 * vlim ** 2 - 0.8) < 0.05 and abs(1 - 0.8 / 11.76 - 0.93) < 0.01
     and abs(vlim * 3.6 - 71) < 1, "c5 : vitesse limite √(mg/k) ≈ 20 m/s (≈ 70 km/h) ; 93 % dissipés")
fins = C5["fins"]
V.ok(abs((1.6 - fins["P"][1]) - (fins["f"][1] - 1.6)) < 1e-9, "c5_corrige : à la vitesse limite, f et P de même longueur")

# ================================================================ épreuve
V.titre("Épreuve de synthèse : le vol d'une fusée à eau")
EX = POINTS["ex"]
m = 0.250
Epp0 = m * g * 2.0
Ec0 = 0.5 * m * 20 ** 2
Em0 = Ec0 + Epp0
V.cle(Q["x1"], [abs(nombre(c) - Epp0) < 0.05 for c in Q["x1"]["choix"]])
V.ok(abs(Epp0 - 4.9) < 1e-12 and abs(m * 2.0 - 0.5) < 1e-12 and abs(250 * g * 2.0 - 4900) < 1e-9 and abs(m * g - 2.45) < 1e-12,
     "x1 : Epp = 4,9 J ; distracteurs sans g (0,50), grammes (4,9e3), sans z (2,5)")
V.vf(Q["x2"], True)
V.cle(Q["x3"], [abs(nombre(c) - Em0) < 0.05 for c in Q["x3"]["choix"]])
V.ok(Ec0 == 50 and abs(Em0 - 54.9) < 1e-12 and abs(m * 400 + Epp0 - 104.9) < 1e-9, "x3 : Em = 54,9 J ; distracteur sans ½ (105)")
zmax = Em0 / (m * g)
V.saisies(Q["x4"], zmax, 0.05)
V.ok(abs(zmax - 22.41) < 0.01 and abs(zmax - (2 + 400 / (2 * g))) < 1e-9 and abs(400 / g - 40.8) < 0.02
     and abs(2 + 400 / g - 42.8) < 0.02, "x4 : zmax = 2,0 + 20,4 = 22,4 m ; distracteurs 20,4 (sans z0), 40,8 et 42,8 (sans 2)")
EmS = m * g * 20.6
dis = Em0 - EmS
V.saisies(Q["x5"], dis, 0.05)
V.ok(abs(EmS - 50.47) < 1e-9 and abs(dis - 4.43) < 1e-9 and abs(m * g * (zmax - 20.6) - dis) < 1e-9,
     "x5 : Em(S) = 50,5 J ; 4,4 J dissipés = m g (22,4 − 20,6) ; distracteurs 50,5, 1,8, 54,9")
fm = dis / (20.6 - 2.0)
V.cle(Q["x6"], [False, abs(fm - 0.24) < 0.005, False, abs(fm / (m * g) - 0.1) < 0.01, True])
V.ok(abs(fm - 0.238) < 0.001 and abs(dis / 20.6 - 0.215) < 0.001 and abs(EX["f"] - fm) < 1e-12,
     "x6 : f = 4,43 / 18,6 ≈ 0,24 N (≈ P/10) ; avec 20,6 m : 0,215 N (faux)")
X6 = POINTS["x6"]
Gc, fins = X6["G"], X6["fins"]
V.ok(abs(Gc[1] - fins["P"][1] - m * g / X6["ech"]) < 1e-9 and abs(Gc[1] - fins["f"][1] - fm / X6["ech"]) < 1e-9
     and abs(fins["P"][0] - Gc[0]) < 1e-9 and fins["f"][1] < Gc[1], "x6_corrige : P (2,45 N) et f (0,24 N) vers le bas, à l'échelle 1 cm pour 0,5 N")
Emsol = 0.5 * m * 4.0 ** 2
dis2 = EmS - Emsol
V.cle(Q["x7"], [False, False, False, abs(dis2 - 48) < 0.6])
V.ok(Emsol == 2.0 and abs(dis2 - 48.47) < 1e-9 and dis2 / EmS > 0.95, "x7 : 50,5 − 2,0 ≈ 48 J dissipés (plus de 95 %)")
q = Q["x8"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["0.0008 21.2", "0.0012 20.6", "0.0016 20.1"] and all(f"`{l}`" in q["enonce"] for l in aff.split("\n")),
     f"x8 : le programme affiche {aff.splitlines()} (cité dans l'énoncé)")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")
aff0 = executer(code.replace("[0.0008, 0.0012, 0.0016]", "[0]"))
V.ok(aff0 == "0 22.4", f"x8 : avec k = 0, le programme redonne zmax = 22,4 m de la question 4 ({aff0})")
V.cle(q, [False, False, True, False])
X8 = POINTS["x8"]
V.ok([round(z, 1) for z in X8["z"]] == [22.4, 21.2, 20.6, 20.1] and "20{,}6" in FIG["x8_corrige"],
     "x8_corrige : tableau identique aux affichages du programme")

# ================================================================ figures
V.titre("Figures")
V.ok(abs(EX["zmax"] - zmax) < 1e-12 and f"{zmax * POINTS['x4']['k']:.3f}" in FIG["x4_corrige"]
     and f"{20.6 * POINTS['x4']['k']:.3f}" in FIG["x4_corrige"], "x4_corrige : 22,4 m et 20,6 m à l'échelle")
V.ok(f"{Em0 * POINTS['x2']['k']:.3f}" in FIG["x2_corrige"] and f"{Epp0 * POINTS['x2']['k']:.3f}" in FIG["x2_corrige"],
     "x2_corrige : barres 4,9 + 50 = 54,9 J à l'échelle")
V.ok(f"{EmS * POINTS['x5']['k']:.3f}" in FIG["x5_corrige"] and f"{Emsol * POINTS['x7']['k']:.3f}" in FIG["x7_corrige"],
     "x5, x7 : cascades à l'échelle des énergies calculées")
V.ok(f"{20.6 * EX['k']:.3f}" in FIG["ex_enonce"] and f"{2.0 * EX['k']:.3f}" in FIG["ex_enonce"], "ex_enonce : altitudes à l'échelle")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
