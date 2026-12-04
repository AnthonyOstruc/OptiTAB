# -*- coding: utf-8 -*-
"""Vérifications du quiz « Mouvement dans un champ uniforme » (notion 446).

Équations horaires refaites avec sympy (primitives et conditions initiales), portée, identification de la trajectoire
du jet d'eau, champs et forces des condensateurs, déviations des électrons et des gouttes (avec et sans la droite
après les plaques), énergies (conservation, accélérateur, travail des frottements), programme Python exécuté ;
distracteurs reproduits ; sens des flèches et trajectoires des figures relus dans le code TikZ.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
G, E_CH, M_E, M_P = FM.G, FM.E_CH, FM.M_E, FM.M_P
t = sp.symbols("t", real=True)


def executer(enonce):
    code = re.search(r"```python\n(.*?)```", enonce, re.S).group(1)
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def deux_chiffres(x):
    if x == 0:
        return 0.0
    e = math.floor(math.log10(abs(x)))
    return round(x / 10 ** e, 1) * 10 ** e


def val(choix, unite):
    """« $3{,}5 \\times 10^{15}\\ \\mathrm{m\\cdot s^{-2}}$ » -> 3.5e15 (premier nombre suivi de l'unité)."""
    m = re.search(r"(\d+(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?\\ \\mathrm\{" + re.escape(unite), choix)
    x = float(m.group(1).replace("{,}", "."))
    return x * 10 ** int(m.group(2)) if m.group(2) else x


V.titre("Structure")
V.structure()
for nom, code in FIG.items():
    if nom.endswith("_corrige"):
        V.ok("otGreenDark" in code, f"{nom} : vert « réponse » écrit en clair")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS if q["type"] != "vf"),
     "chaque question (hors vrai/faux) signale une erreur fréquente")
cours = (Path(__file__).resolve().parents[1] / "cours_447.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")

# ====================================================================== quiz 1
V.titre("a1 : accélération au sommet")
P = POINTS["a1"]
vz0 = P["v0"] * math.sin(math.radians(P["alpha"]))
z = -G / 2 * t ** 2 + vz0 * t
ts = sp.solve(sp.diff(z, t), t)[0]
V.ok(sp.diff(z, t, 2) == -G and proche(float(sp.diff(z, t).subs(t, ts)), 0, 1e-12), "a1 : a_z = −g partout, v_z = 0 au sommet")
V.vf(Q["a1"], False)
V.ok(FIG["a1_corrige"].count("\\draw[vecV]") == 3 and all(m == "-0.600" for m in re.findall(r"\\draw\[vecV\] \([\d.]+,[\d.]+\) -- \+\+\(0,(-[\d.]+)\)", FIG["a1_corrige"])),
     "a1 : trois flèches a = g identiques, verticales vers le bas")
vs = re.findall(r"\\draw\[vecN\] \([\d.]+,[\d.]+\) -- \+\+\(([-\d.]+),([-\d.]+)\)", FIG["a1_corrige"])
V.ok(len(vs) == 3 and float(vs[0][1]) > 0 and proche(float(vs[1][1]), 0, 2e-3) and float(vs[2][1]) < 0 and len({v[0] for v in vs}) == 1,
     "a1 : v monte, horizontale au sommet, descend ; v_x identique aux trois points")

V.titre("a2 : falaise")
P = POINTS["a2"]
a = P["alpha"] * sp.pi / 180
vz = sp.integrate(-G, t) + P["v0"] * sp.sin(a)
zt = sp.integrate(vz, t) + P["h"]
V.ok(proche(float(zt.subs(t, 0)), 20) and proche(float(vz.subs(t, 0)), 7.5, 1e-9), "a2 : z(0) = 20 m, v_z(0) = 7,5 m/s")
V.ok(proche(float(sp.Poly(zt, t).coeffs()[0]), -4.905), "a2 : coefficient de t² = −g/2 ≈ −4,9")
coeffs = []
for c in Q["a2"]["choix"]:
    m = re.search(r"z\(t\) = (-?)(\d+\{,\}\d+)\\,t\^2 \+ (\d+(?:\{,\}\d+)?)\\,t(?: \+ (\d+))?\$", c)
    coeffs.append((-1 if m.group(1) else 1) * float(m.group(2).replace("{,}", ".")))
    coeffs[-1] = (coeffs[-1], float(m.group(3).replace("{,}", ".")), float(m.group(4) or 0))
V.cle(Q["a2"], [proche(c[0], -4.9) and proche(c[1], 7.5) and proche(c[2], 20) for c in coeffs])
V.ok(proche(coeffs[1][1], round(P["v0"] * math.cos(math.radians(P["alpha"])))), "a2 : distracteur v0 cos α ≈ 13")
V.ok("7{,}5\\,t + 20" in FIG["a2_corrige"] and "7{,}5" not in FIG["a2_enonce"], "a2 : figures")

V.titre("a3 : portée")
P = POINTS["a3"]
al = math.radians(P["alpha"])
tf = 2 * P["v0"] * math.sin(al) / G
xp = P["v0"] * math.cos(al) * tf
V.ok(proche(xp, P["v0"] ** 2 * math.sin(2 * al) / G, 1e-9) and abs(xp - 13.79) < 0.01, f"a3 : portée {xp:.3f} m")
V.saisies(Q["a3"], xp, tol=Q["a3"]["tolerance"])
V.ok(abs(P["v0"] ** 2 * math.sin(al) / G - 8.42) < 0.01 and abs(xp / 2 - 6.9) < 0.01, "a3 : distracteurs sin α et sommet")
V.ok("13{,}8$ m" in FIG["a3_corrige"], "a3 : portée sur la figure")

V.titre("a4 : grandeurs du mouvement")
V.ok("\\cos" in Q["a4"]["droite"][0] and "sommet" in Q["a4"]["droite"][1] and "-g" in Q["a4"]["droite"][2] and "0" in Q["a4"]["droite"][3], "a4 : appariement")

V.titre("a5 : jet d'eau")
P = POINTS["a5"]
alpha = math.degrees(math.atan(P["B"]))
v0 = math.sqrt(G / (-2 * P["A"] * math.cos(math.radians(alpha)) ** 2))
V.ok(proche(alpha, 45, 1e-9) and abs(v0 - 7.0) < 0.01, f"a5 : α = {alpha}°, v0 = {v0:.3f} m/s")
V.ok(abs(math.sqrt(G / (-2 * P["A"])) - 4.95) < 0.01 and abs(v0 ** 2 - 49) < 0.1 and abs(math.degrees(math.atan(P["C"])) - 26.6) < 0.1,
     "a5 : distracteurs cos² oublié, racine oubliée, arctan(0,50)")
V.cle(Q["a5"], [True, False, False, False])
V.ok("z = -0{,}20\\,x^2 + 1{,}0\\,x + 0{,}50" in Q["a5"]["enonce"], "a5 : équation de l'énoncé = figure")

# ====================================================================== quiz 2
V.titre("b1 : champ d'un condensateur")
P = POINTS["b1"]
E1 = P["U"] / P["d"]
vals = [val(c, "V") for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [proche(v, E1) for v in vals])
V.ok(proche(vals[1], P["U"] / (P["d"] * 100)) and proche(vals[2], P["U"] * P["d"]) and proche(vals[3], P["d"] / P["U"], 1e-15), "b1 : distracteurs")
V.ok("2{,}0 \\times 10^{4}" in FIG["b1_corrige"] and "Stealth" not in FIG["b1_enonce"].replace("<->", ""), "b1 : champ seulement dans le corrigé")

V.titre("b2 : proton et électron")
V.cle(Q["b2"], [True, True, True, proche(M_P / M_E, 1)])
V.ok(1800 < M_P / M_E < 1850, f"b2 : m_p / m_e = {M_P / M_E:.0f} (≈ 1 800)")
V.ok("\\draw[vecV] (1.4,0.7) -- (1.4,0.2)" in FIG["b2_corrige"] and "\\draw[vecV] (2.9,0.9) -- (2.9,1.4)" in FIG["b2_corrige"]
     and "at (-0.1,1.680) {$+$}" in FIG["b2_enonce"], "b2 : plaque + en haut ; proton vers le bas (plaque −), électron vers le haut (plaque +)")

V.titre("b3 : trajectoires")
P = POINTS["b3"]
V.cle(Q["b3"], [True, False, False, False])


def bout(code):
    return [tuple(map(float, m)) for m in re.findall(r"\(([-\d.]+),([-\d.]+)\)", code.split("\\path")[0])][-1]


ya, yb, yc, yd = (bout(FIG["b3_" + c])[1] for c in "abcd")
y0 = P["d"] / 2
V.ok(ya > y0 and yb < y0 and proche(yc, y0) and yd > ya, "b3 : a vers +, b vers −, c tout droit, d parabole prolongée (plus haut)")
xe = P["L"] + P["apres"]
V.ok(proche(ya, y0 + P["ye"] + 2 * P["ye"] / P["L"] * P["apres"], 2e-3) and proche(yd, y0 + P["ye"] * (xe / P["L"]) ** 2, 2e-3), "b3 : droite tangente à la sortie (a)")

V.titre("b4 : accélération d'un électron")
a4 = E_CH * POINTS["b4"]["E"] / M_E
vals = [val(c, "m") for c in Q["b4"]["choix"]]
V.cle(Q["b4"], [proche(v, deux_chiffres(a4), 1e-3 * a4) and "haut" in c for v, c in zip(vals, Q["b4"]["choix"])])
V.ok(proche(vals[3], deux_chiffres(E_CH * POINTS["b4"]["E"] / M_P), 1e9), "b4 : distracteur masse du proton")
V.ok(a4 / G > 1e14, "b4 : poids plus de 10^14 fois plus faible")
V.ok("\\draw[vecV] (2.0,0.9) -- (2.0,1.45)" in FIG["b4_corrige"], "b4 : a vers le haut sur la figure")

V.titre("b5 : déviation d'un électron")
P = POINTS["b5"]
t1 = P["L"] / P["v0"]
y5 = E_CH * P["E"] * t1 ** 2 / (2 * M_E)
V.ok(proche(t1, 2.5e-9, 1e-15) and abs(y5 * 1e3 - 5.49) < 0.01, f"b5 : t1 = {t1:.2e} s, y = {y5 * 1e3:.3f} mm")
V.saisies(Q["b5"], y5 * 1e3, tol=Q["b5"]["tolerance"])
V.ok("5{,}5$ mm" in FIG["b5_corrige"] and "2{,}5 \\times 10^{-9}" in Q["b5"]["explication"], "b5 : figure et étapes")

# ====================================================================== quiz 3
V.titre("c1 : conservation")
V.vf(Q["c1"], True)

V.titre("c2 : pierre du pont")
P = POINTS["c2"]
v2 = math.sqrt(P["v0"] ** 2 + 2 * G * P["h"])
pts, vx, vz, tf = FM.lancer(P["v0"], P["alpha"], P["h"])
vfin = math.hypot(vx, vz - G * tf)
V.ok(proche(v2, vfin, 1e-9), f"c2 : énergie et équations horaires donnent {v2:.3f} m/s")
V.saisies(Q["c2"], v2, tol=Q["c2"]["tolerance"])
V.ok(abs(math.sqrt(2 * G * P["h"]) - 15.3) < 0.05, "c2 : distracteur sans v0")
V.ok("16{,}1$ m/s" in FIG["c2_corrige"], "c2 : figure")

V.titre("c3 : accélérateur linéaire")
P = POINTS["c3"]
Ec3 = P["n"] * P["z"] * E_CH * P["U"]
vals = [val(c, "J") for c in Q["c3"]["choix"]]
V.cle(Q["c3"], [proche(v, deux_chiffres(Ec3), 1e-18) for v in vals])
V.ok(proche(vals[1], deux_chiffres(P["n"] * E_CH * P["U"]), 1e-18) and proche(vals[2], deux_chiffres(P["z"] * E_CH * P["U"]), 1e-18)
     and proche(vals[3], P["n"] * P["U"]), "c3 : distracteurs charge e, un intervalle, n U")
V.ok(FIG["c3_enonce"].count("rectangle") == 1 + P["n"] + 1, "c3 : 7 tubes (6 intervalles) et la source")
V.ok("7{,}7 \\times 10^{-14}" in FIG["c3_corrige"], "c3 : figure")

V.titre("c4 : programme Python")
P = POINTS["c4"]
sortie = executer(Q["c4"]["enonce"])
V.ok(sortie == "0.62 1.6", f"c4 : le programme affiche « {sortie} »")
V.cle(Q["c4"], [c.strip("`") == sortie for c in Q["c4"]["choix"]])
V.ok(proche(FM.ec_c4(0), 5.2, 1e-9) and proche(2 * P["v0z"] / G, 1.22, 0.005) and proche(FM.ec_c4(P["v0z"] / G), 1.6, 1e-9), "c4 : distracteurs (Ec au lancer, retour), Ec au sommet")
V.ok("m, g = 0.20, 9.81" in Q["c4"]["enonce"] and "vx, v0z = 4.0, 6.0" in Q["c4"]["enonce"], "c4 : données du programme = figure")

V.titre("c5 : travail des frottements")
P = POINTS["c5"]
W = P["m"] * P["vB"] ** 2 / 2 - (P["m"] * P["v0"] ** 2 / 2 + P["m"] * G * P["h"])
V.ok(abs(W + 6.07) < 0.01, f"c5 : W = {W:.3f} J")
V.saisies(Q["c5"], W, tol=Q["c5"]["tolerance"])
V.ok(abs(P["m"] * (P["vB"] ** 2 - P["v0"] ** 2) / 2 - 5.7) < 0.01, "c5 : distracteur Ep oubliée")
V.ok("-6{,}1$ J" in FIG["c5_corrige"] and "36{,}1" in FIG["c5_corrige"], "c5 : figure")

# ====================================================================== épreuve
V.titre("Épreuve : imprimante")
P = POINTS["ex"]
E, a, t1, y1, vy, Y = FM.deviations()
V.cle(Q["x1"], [True, False, False, False])
V.ok("A : $+$" in FIG["x1_corrige"] and "(1.6,0.78) -- (1.6,1.22)" in FIG["x1_corrige"], "x1 : A positive, force vers le haut")
V.ok(proche(E, 5.0e5), f"x2 : E = {E:.3g} V/m")
V.saisies(Q["x2"], E, tol=Q["x2"]["tolerance"])
F = abs(P["q"]) * E
Pp = P["m"] * G
V.ok(proche(F, 1.0e-7, 1e-15) and 95 < F / Pp < 110, f"x3 : F = {F:.2e} N, P = {Pp:.2e} N, rapport {F / Pp:.0f}")
V.ok(proche(abs(P["q"]) * P["U"], 2.0e-10, 1e-18), "x3 : distracteur |q| U")
V.cle(Q["x3"], [True, False, False, False])
V.ok(proche(a, 1.0e3, 1e-6), "x4 : a = 1,0 × 10³ m/s²")
yt = sp.integrate(sp.integrate(sp.Float(a), t), t)
V.ok(proche(float(yt.subs(t, 1)), 500, 1e-9) and proche(float(sp.integrate(sp.Float(P["v0"]), t).subs(t, 1)), 20), "x4 : x = 20 t, y = 500 t²")
V.cle(Q["x4"], [True, False, False, False])
V.ok(proche(t1, 5.0e-4, 1e-12) and proche(y1 * 1e3, 0.125, 1e-9), f"x5 : t1 = {t1:.1e} s, y(L) = {y1 * 1e3:.3f} mm")
V.saisies(Q["x5"], y1 * 1e3, tol=Q["x5"]["tolerance"])
V.ok(len(Q["x6"]["etapes"]) == 5 and "deuxième loi" in Q["x6"]["etapes"][0] and "ligne droite" in Q["x6"]["etapes"][-1], "x6 : de la deuxième loi à la ligne droite")
V.ok(proche(Y * 1e3, 0.50, 1e-9) and proche(Y, y1 * (1 + 2 * P["D"] / P["L"]), 1e-12), f"x7 : Y = {Y * 1e3:.3f} mm (droite issue du milieu des plaques)")
y_parab = a * ((P["L"] + P["D"]) / P["v0"]) ** 2 / 2
vals = [float(re.search(r"(\d+\{,\}\d+)", c).group(1).replace("{,}", ".")) for c in Q["x7"]["choix"]]
V.cle(Q["x7"], [proche(v, Y * 1e3, 0.006) for v in vals])
V.ok(proche(vals[1], y1 * 1e3, 0.006) and proche(vals[2], y_parab * 1e3, 0.006) and proche(vals[3], (Y - y1) * 1e3, 0.006), "x7 : distracteurs sortie, parabole prolongée, sans la déviation")
dEc = P["m"] * vy ** 2 / 2
V.ok(proche(dEc, F * y1, 1e-20) and proche(dEc, 1.25e-11, 1e-16), f"x8 : ΔEc = ½ m vy² = F y(L) = {dEc:.3e} J")
V.ok(proche(P["m"] * P["v0"] ** 2 / 2, 2.0e-8, 1e-15), "x8 : distracteur Ec initiale")
V.cle(Q["x8"], [True, False, False, False])
V.ok("0{,}50$ mm" in FIG["x7_corrige"] and "0{,}125$ mm" in FIG["x5_corrige"], "épreuve : valeurs des figures")
V.ok("A : $+$" not in FIG["ex_enonce"] and "Stealth[length=2mm]" not in FIG["ex_enonce"], "épreuve : la figure ne donne pas la réponse (pas de signes, pas de champ)")

V.fin()
