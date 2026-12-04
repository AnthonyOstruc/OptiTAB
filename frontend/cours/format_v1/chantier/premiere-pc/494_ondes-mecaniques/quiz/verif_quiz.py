# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Ondes mécaniques » (physique-chimie Première, notion 494).

Nature des ondes (longitudinale, transversale, pas de transport de matière, pas de propagation dans le vide),
célérités et retards (d = v Δt, τ = d / v, écho aller-retour), ondes périodiques (T lue sur n périodes, f = 1/T,
λ = v / f = v T, phase selon d / λ) ; les quatre programmes Python des énoncés sont EXÉCUTÉS et leurs affichages
comparés au texte ; distances, durées et longueurs d'onde des figures à l'échelle ; données absentes du cours, des
exercices et de la fiche ; distracteurs des saisies = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
v_air = 340


def nombre(t):
    """Premier nombre d'un texte LaTeX ($3{,}8$, $1\\,250$, $1{,}4 \\times 10^{5}$…)."""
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


def fr(v):
    """Nombre décimal tel qu'écrit dans les saisies : 4,3 → 4.3."""
    return float(v.replace(",", "."))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_496.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_434.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les quatre parties du cours")
for mot in ("mouette", "wagon", "marchandises", "feu d'artifice", "tuyau", "arrosage", "marteau", "rail ", "tyrolienne",
            "câble", "sirène", "flûte", "bijoutier", "nettoyeur", "papillon", "moustique", "fil élastique", "816",
            "850", "1\\,250", "35\\,000", "45\\,000", "45 khz", "7{,}6", "2{,}04", "4{,}3", "12 ms", "0{,}20 ms", "20 hz"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok("chauve" in tout and "écholocation" in tout,
     "l'écholocation n'est qu'évoquée par le cours (remarque) : l'épreuve en fait une situation chiffrée nouvelle")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a4_enonce", "a5_enonce", "b5_enonce", "c1_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok("\\tau" not in FIG["a4_enonce"] and "0{,}15" not in FIG["a4_enonce"], "a4_enonce : distances seules, sans retards")
V.ok("0{,}17" not in FIG["a5_enonce"] and "2{,}5" not in FIG["a5_enonce"] and "5\\,000" not in FIG["a5_enonce"],
     "a5_enonce : ni durées ni célérités")
V.ok("\\lambda" not in FIG["b5_enonce"] and "cdot s" not in FIG["b5_enonce"], "b5_enonce : ni longueur d'onde ni célérité")
V.ok("1\\,250" not in FIG["c1_enonce"] and "0{,}80" not in FIG["c1_enonce"] and "T =" not in FIG["c1_enonce"],
     "c1_enonce : ni période ni fréquence")
V.ok("$45" not in FIG["ex_enonce"] and "kHz" not in FIG["ex_enonce"] and "7{,}6" not in FIG["ex_enonce"] and "9\\,T" not in FIG["ex_enonce"]
     and "2{,}0" not in FIG["ex_enonce"], "ex_enonce : ni fréquence, ni longueur d'onde, ni distance")

# ================================================================ quiz 1
V.titre("Quiz 1 : onde progressive, célérité et retard")
natures = ["transversale", "lumière", "longitudinale", "transversale"]
V.cle(Q["a1"], [n == "longitudinale" for n in natures])
V.ok("wagon" in Q["a1"]["choix"][2] and "corde" in Q["a1"]["choix"][0] and "lumière" in Q["a1"]["choix"][1]
     and "vagues" in Q["a1"]["choix"][3], "a1 : train longitudinal ; corde et vagues transversales ; lumière non mécanique")
V.vf(Q["a2"], False)
d3 = v_air * 2.4
V.saisies(Q["a3"], d3, 5)
V.ok(abs(d3 - 816) < 1e-9 and fr("408") == d3 / 2 and abs(v_air / 2.4 - 141.7) < 0.05 and abs(2.4 / v_air - 0.0071) < 0.00005,
     "a3 : d = 816 m ; distracteurs 408 (÷ 2 d'un écho), 142 (v / Δt), 0,0071 (Δt / v)")
A4 = POINTS["a4"]
taus = [d / 6.0 for d in (0.90, 1.5, 2.4, 4.5)]
V.ok(all(abs(nombre(dr) - t) < 1e-9 for dr, t in zip(Q["a4"]["droite"], taus))
     and all(f"{nombre(g_.replace('$M_', '').split('à ')[1]):.2f}" == f"{d:.2f}" for g_, d in zip(Q["a4"]["gauche"], A4["d"])),
     "a4 : paires distance ↔ retard τ = d / v (0,15 ; 0,25 ; 0,40 ; 0,75 s)")
V.ok(all(f"{A4['k'] * d:.3f}" in FIG["a4_enonce"] for d in A4["d"]) and all(abs(t - u) < 1e-12 for t, u in zip(A4["tau"], taus)),
     "a4_enonce : points du tuyau à l'échelle (1,3 cm/m) ; a4_corrige : retards calculés")
t1, t2 = 850 / 5000, 850 / v_air
V.cle(Q["a5"], [t1 < t2, abs(t2 - 2.5) < 0.005, abs(t2 - t1 - 2.3) < 0.05, False, False])
V.ok(abs(t1 - 0.17) < 1e-12 and abs(t2 - 2.5) < 1e-12 and abs(t2 - t1 - 2.33) < 1e-12,
     "a5 : 0,17 s par le rail, 2,5 s par l'air, écart 2,33 s")
V.ok(f"{2.4 * t1:.3f}" in FIG["a5_corrige"] and f"{2.4 * t2:.3f}" in FIG["a5_corrige"], "a5_corrige : instants d'arrivée à l'échelle (2,4 cm/s)")

# ================================================================ quiz 2
V.titre("Quiz 2 : célérité et ondes périodiques")
vb1 = 15 / 0.25
V.cle(Q["b1"], [abs(nombre(c) - vb1) < 0.5 for c in Q["b1"]["choix"]])
V.ok(vb1 == 60 and abs(15 * 0.25 - 3.75) < 1e-12 and abs(0.25 / 15 - 0.0167) < 0.0001,
     "b1 : v = 60 m/s ; distracteurs 3,8 (d × Δt), 0,017 (Δt / d), 15 (d seule)")
B1 = POINTS["b1"]
V.ok(f"{B1['x0'] + B1['k'] * 15:.3f}" in FIG["b1_corrige"], "b1_corrige : bosse déplacée de 15 m à l'échelle (0,3 cm/m)")
V.vf(Q["b2"], False)
V.ok(abs(1500 / v_air - 4.41) < 0.01 and "4{,}4" in Q["b2"]["explication"] and "4{,}4" in FIG["b2_corrige"]
     and abs(POINTS["b2"]["lam_eau"] / POINTS["b2"]["lam_air"] - 1500 / v_air) < 1e-12,
     "b2 : même f, λ(eau) / λ(air) = 1 500 / 340 ≈ 4,4, à l'échelle sur la figure")
lam3 = v_air / 850
V.saisies(Q["b3"], 100 * lam3, 0.5)
V.ok(abs(lam3 - 0.40) < 1e-12 and abs(850 / v_air - 2.5) < 1e-12 and v_air * 850 == 289000,
     "b3 : λ = 0,40 m = 40 cm ; distracteurs 0,40 (en m), 2,5 (f / v), 289 000 (v × f)")
e = Q["b4"]["etapes"]
V.ok("côte à côte" in e[0] and "Éloigner" in e[1] and "dix retours" in e[2] and "Diviser" in e[3],
     "b4 : en phase → éloigner → compter dix retours → diviser par dix")
B5 = POINTS["b5"]
lam5 = B5["lam"]
V.cle(Q["b5"], [lam5 == 0.60, abs((0.30 / lam5) % 1) < 1e-9, abs(1 / 20 - 0.050) < 1e-12, abs(lam5 * 20 - 12) < 1e-9, False])
V.ok(abs(0.30 / lam5 - 0.5) < 1e-12 and B5["L"] / lam5 == 2.5 and B5["cretes"] == [0.0, 0.6, 1.2],
     "b5 : 2,5 λ sur 1,5 m ; crêtes à 0 ; 0,60 ; 1,20 m (sur les graduations) ; 0,30 m = λ/2 : opposition")
V.ok(all(abs(cos_ - 1) < 1e-12 for cos_ in [__import__("math").cos(2 * pi * c / lam5) for c in B5["cretes"]]),
     "b5_enonce : la courbe y = A cos(2πx/λ) a bien ses crêtes aux abscisses lues")

# ================================================================ quiz 3
V.titre("Quiz 3 : ondes périodiques et programmes")
C1 = POINTS["c1"]
T1 = 4.0e-3 / 5
f1 = 1 / T1
V.cle(Q["c1"], [abs(nombre(c) - f1) < 1 for c in Q["c1"]["choix"]])
V.ok(abs(f1 - 1250) < 1e-9 and abs(1000 / 4.0 - 250) < 1e-12 and abs(1 / 0.80 - 1.25) < 1e-12 and abs(C1["T"] - 0.8) < 1e-12
     and abs(sin(2 * pi * C1["duree"] / C1["T"])) < 1e-9,
     "c1 : T = 0,80 ms, f = 1 250 Hz ; distracteurs 250 (1 / durée), 1,25 (ms non converties), 0,80 (T) ; "
     "la courbe repasse à zéro en montant à 4,0 ms")
V.vf(Q["c2"], True)
C2 = POINTS["c2"]
V.ok(abs(C2["fronts"][1] - C2["fronts"][0] - C2["lam"]) < 1e-12, "c2_corrige : le front avance d'une longueur d'onde")
lam_c3 = 100 * 1500 / 35000
V.saisies(Q["c3"], lam_c3, 0.05)
V.ok(abs(lam_c3 - 4.286) < 0.001 and abs(100 * v_air / 35000 - 0.97) < 0.005 and abs(35000 / 1500 - 23.3) < 0.05,
     "c3 : λ ≈ 4,3 cm ; distracteurs 0,043 (en m), 0,97 et 1,0 (célérité de l'air), 23 (f / v)")
q = Q["c4"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["4 5.0 800", "8 16.0 500", "3 1.2 2500"] and all(f"`{l}`" in q["explication"] for l in aff.split("\n")),
     f"c4 : le programme affiche {aff.splitlines()} (cité dans le corrigé)")
V.ok(courtes(code), "c4 : lignes de code courtes (téléphone)")
V.ok(all(g_.strip("`") in code for g_ in q["gauche"]) and "un par un" in q["droite"][0] and "Période" in q["droite"][1]
     and "Fréquence" in q["droite"][2] and "Arrondir" in q["droite"][3], "c4 : paires morceau ↔ rôle, morceaux présents dans le code")
V.ok(POINTS["c4"]["f"] == [800, 500, 2500] and "2\\,500" in FIG["c4_corrige"], "c4_corrige : tableau identique à l'affichage")
q = Q["c5"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["0.25 0.5", "0.5 1.0", "0.75 1.5", "1.1 2.2"] and all(f"`{l}`" in q["enonce"] for l in aff.split("\n")),
     f"c5 : le programme affiche {aff.splitlines()} (cité dans l'énoncé)")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")
ks = dict(zip([0.25, 0.50, 0.75, 1.1], POINTS["c5"]["kd"]))
entier = lambda k: abs(k - round(k)) < 1e-9  # noqa: E731
demi = lambda k: abs(k - round(k) - 0.5) < 1e-9 or abs(k - round(k) + 0.5) < 1e-9  # noqa: E731
V.cle(q, [True, entier(ks[0.50]), entier(ks[0.75]), demi(ks[0.25]), demi(ks[1.1])])
V.ok(ks == {0.25: 0.5, 0.50: 1.0, 0.75: 1.5, 1.1: 2.2}, "c5_corrige : k = 0,5 ; 1,0 ; 1,5 ; 2,2 comme le programme")

# ================================================================ épreuve
V.titre("Épreuve de synthèse : la chasse d'une chauve-souris")
EX = POINTS["ex"]
V.cle(Q["x1"], [False, True, False, False])
V.vf(Q["x2"], False)
d1 = v_air * 12e-3 / 2
V.cle(Q["x3"], [abs(nombre(c) - d1) < 0.05 for c in Q["x3"]["choix"]])
V.ok(abs(d1 - 2.04) < 1e-12 and abs(2 * d1 - 4.08) < 1e-12 and abs(v_air / 12 - 28.3) < 0.05,
     "x3 : d = 2,04 m ; distracteurs 4,1 (aller-retour), 28 (ms non converties)")
fx = 9 / 0.20e-3
V.saisies(Q["x4"], fx / 1000, 0.5)
V.ok(abs(fx - 45000) < 1e-6 and abs(0.20 / 9 * 1000 - 22.2) < 0.05 and abs(EX["f"] - fx) < 1e-6,
     "x4 : f = 9 / 0,20 ms = 45 kHz ; distracteurs 22 (la période en µs), 4,5 et 0,045 (puissances de dix)")
lx = 1000 * v_air / fx
V.saisies(Q["x5"], lx, 0.05)
V.ok(abs(lx - 7.556) < 0.001 and abs(fx / v_air - 132.4) < 0.1 and abs(2 * lx - 15.1) < 0.02 and abs(EX["lam_mm"] - lx) < 1e-9,
     "x5 : λ = 7,6 mm ; distracteurs 0,0076 (en m), 132 (f / v), 15 (deux longueurs d'onde)")
d2 = v_air * 10e-3 / 2
V.cle(Q["x6"], [abs(d2 - 1.7) < 0.005, abs(d1 - d2 - 0.34) < 0.005, False, True, False])
fneed = v_air / 3e-3
V.cle(Q["x7"], [False, False, lx > 3 and abs(fneed / 1000 - 110) < 5, False])
V.ok(abs(fneed - 113333) < 1 and abs(1000 * v_air / 20000 - 17) < 1e-9, "x7 : il faudrait ≈ 1,1 × 10⁵ Hz ; à 20 kHz, λ = 17 mm")
q = Q["x8"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff.split("\n") == ["12.0 2.04", "10.0 1.7", "8.2 1.39"] and all(f"`{l}`" in q["enonce"] for l in aff.split("\n")),
     f"x8 : le programme affiche {aff.splitlines()} (cité dans l'énoncé)")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")
aff_sans = executer(code.replace(" * 1e-3", ""))
V.ok(aff_sans.split("\n")[0] == "12.0 2040.0", f"x8 : sans 1e-3, plus de 2 km (erreur fréquente : {aff_sans.splitlines()[0]})")
V.cle(q, [True, False, False, False])
V.ok(POINTS["x8"]["d"] == [2.04, 1.7, 1.39] and "1{,}39" in FIG["x8_corrige"], "x8_corrige : tableau identique à l'affichage")

# ================================================================ figures
V.titre("Figures")
V.ok(abs(9 * EX["T"] - 0.20) < 1e-12 and abs(sin(2 * pi * EX["duree"] / EX["T"])) < 1e-9,
     "ex_enonce : 9 périodes exactement en 0,20 ms (le signal repasse à zéro en montant)")
X3 = POINTS["x3"]
V.ok(abs(X3["d"] - d1) < 1e-12 and f"{0.8 + X3['k'] * d1:.3f}" in FIG["x3_corrige"], "x3_corrige : 2,04 m à l'échelle (2,5 cm/m)")
X7 = POINTS["x7"]
V.ok(all(f"{X7['k'] * mm:.3f}" in FIG["x7_corrige"] for _, mm, *_ in X7["barres"])
     and [round(mm, 1) for _, mm, *_ in X7["barres"]] == [17.0, 7.6, 3.0, 3.1], "x7_corrige : barres à l'échelle (17 ; 7,6 ; 3 ; 3,1 mm)")
V.ok(POINTS["x6"]["d"] == [d1, d2] and "0{,}34" in FIG["x6_corrige"], "x6_corrige : 2,04 m puis 1,70 m")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
