# -*- coding: utf-8 -*-
"""Vérification de la notion 446 « Mouvement dans un champ uniforme » : équations horaires (sympy),
tous les calculs refaits, programmes exécutés (affichage du cours, programme à compléter avec matplotlib sans
écran), structure, largeur des formules (centrées et en ligne ; sin, cos, tan sur trois lettres)."""
import contextlib
import io
import re
from math import cos, pi, radians, sin, sqrt, tan
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_447.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_385.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
g, e, me, mp = 9.81, 1.6e-19, 9.11e-31, 1.67e-27


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} -> {r(x, d)} ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    ex = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** ex, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{ex}")


# =================================================================== cours : équations (sympy)
t, v0, al, h, G, X = sp.symbols("t v0 alpha h g x", positive=True)
xt = v0 * sp.cos(al) * t
zt = -G * t ** 2 / 2 + v0 * sp.sin(al) * t + h
ok(sp.diff(xt, t, 2) == 0 and sp.simplify(sp.diff(zt, t, 2) + G) == 0, "cours accélération")
traj = sp.simplify(zt.subs(t, X / (v0 * sp.cos(al))))
ok(sp.simplify(traj - (-G / (2 * v0 ** 2 * sp.cos(al) ** 2) * X ** 2 + X * sp.tan(al) + h)) == 0, "cours trajectoire")
sci(sqrt(2 * e * 2000 / me), 2.7, m="cours électron")

# =================================================================== exercice 1
egal(sqrt(2 * 20 / g), 2.0, 1, "ex1 durée")
egal(g * sqrt(2 * 20 / g), 19.8, 1, "ex1 v")
egal(sqrt(2 * g * 20), 19.8, 1, "ex1 énergie")
egal(sqrt(2 * g * 20) * 3.6, 71, 0, "ex1 km/h")

# =================================================================== exercice 2
sci(200 / 0.040, 5.0, m="ex2 E")
sci(e * 5.0e3, 8.0, m="ex2 F")
sci(me * g, 8.9, m="ex2 P")
egal(__import__("math").log10(e * 5e3 / (me * g)), 14, 0, "ex2 rapport 1e14")

# =================================================================== exercice 3
t3 = sqrt(2 * 0.80 / g)
egal(t3, 0.40, 2, "ex3 durée")
egal(1.5 * t3, 0.61, 2, "ex3 x")

# =================================================================== exercice 4
Em = 0.5 * 0.060 * 64 + 0.060 * g * 1.0
egal(Em, 2.51, 2, "ex4 Em")
egal(1.0 + 64 / (2 * g), 4.3, 1, "ex4 zmax")
egal(sqrt(64 + 2 * g * 1.0), 9.1, 1, "ex4 v sol")
egal(0.060 * g * 3.9 - Em, -0.21, 2, "ex4 travail")

# =================================================================== exercice 5
sci(2.0e3 / 0.020, 1.0, m="ex5 E")
sci(e * 2.0e3, 3.2, m="ex5 W")
sci(sqrt(2 * 3.2e-16 / me), 2.7, m="ex5 v")
sci(e * 1.0e5, 1.6, m="ex5 F")
ok(e * 1.0e5 / (me * g) > 1e15, "ex5 rapport")

# =================================================================== exercice 6
a6 = radians(40)
vx6, vz6 = 13.0 * cos(a6), 13.0 * sin(a6)
egal(vx6, 9.96, 2, "ex6 vx")
egal(vz6, 8.36, 2, "ex6 vz")
egal(vz6 / g, 0.85, 2, "ex6 t sommet")
egal(2.0 + vz6 ** 2 / (2 * g), 5.6, 1, "ex6 z sommet")
egal(g / (2 * 13.0 ** 2 * cos(a6) ** 2), 0.0495, 4, "ex6 coefficient")
egal(tan(a6), 0.839, 3, "ex6 tan")
tf6 = (vz6 + sqrt(vz6 ** 2 + 2 * g * 2.0)) / g
egal(tf6, 1.92, 2, "ex6 durée")
ok(abs(-4.905 * 1.92 ** 2 + 8.36 * 1.92 + 2.0) < 0.05, "ex6 z(1,92) ≈ 0")
egal(vx6 * 1.92, 19, 0, "ex6 portée")

# =================================================================== exercice 7
egal(1.0e4 * 0.020, 200, 0, "ex7 U")
a7 = e * 1.0e4 / me
sci(a7, 1.76, 3, "ex7 a")
sci(0.050 / 2.0e7, 2.5, m="ex7 durée")
egal(0.5 * a7 * (2.5e-9) ** 2 * 1e3, 5.5, 1, "ex7 déviation (mm)")
ok(0.5 * a7 * (2.5e-9) ** 2 < 0.010, "ex7 pas de choc")

# =================================================================== exercice 8 (programme)
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == consoles[0].strip(), f"cours affichage {s.getvalue()!r}")
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
plt.show = lambda *a, **k: None
code8 = next(b for b in blocs if "Ep = ..." in b)
ok(code8.splitlines()[10] == "Ep = ...", "ex8 ligne 11")
env = {}
exec(code8.replace("Ep = ...", "Ep = [m * g * zi for zi in z]"), env)
plt.close("all")
egal(env["Em"][0], 0.524, 3, "ex8 Em(0)")
egal(env["Em"][9], 0.133, 3, "ex8 Em(0,9)")
egal(env["Ec"][0], 0.450, 3, "ex8 Ec(0)")
egal(env["Ep"][0], 0.074, 3, "ex8 Ep(0)")
egal(env["Ec"][9], 0.064, 3, "ex8 Ec(0,9)")
egal(env["Ep"][9], 0.070, 3, "ex8 Ep(0,9)")
egal(env["Em"][9] - env["Em"][0], -0.39, 2, "ex8 travail")
ok(max(range(10), key=lambda i: env["z"][i]) == 4, "ex8 sommet à 0,40 s")

# =================================================================== exercice 9
a9 = radians(50)
egal(4.60 * tan(a9), 5.48, 2, "ex9 D tan")
v9 = sqrt(g * 4.60 ** 2 / (2 * cos(a9) ** 2 * (4.60 * tan(a9) - 1.05)))
egal(v9 ** 2, 56.7, 1, "ex9 v0²")
egal(v9, 7.5, 1, "ex9 v0")
egal(4.60 ** 2, 21.2, 1, "ex9 D²")
egal(cos(a9) ** 2, 0.413, 3, "ex9 cos²")
egal(4.60 * tan(a9) - 1.05, 4.43, 2, "ex9 facteur")
egal(-g * 4.60 ** 2 / (2 * 7.0 ** 2 * cos(a9) ** 2) + 4.60 * tan(a9), 0.36, 2, "ex9 z à 7 m/s")

# =================================================================== exercice 10
sci(e * 5.0e4, 8.0, m="ex10 gain")
sci(10 * e * 5.0e4, 8.0, m="ex10 Ec")
sci(sqrt(2 * 8.0e-14 / mp), 9.8, m="ex10 v")

# =================================================================== exercice 11
egal(11.9 / 50, 0.238, 3, "ex11 t filet")
egal(2.50 - 4.905 * 0.238 ** 2, 2.22, 2, "ex11 z filet")
tf = sqrt(2 * 2.50 / g)
egal(tf, 0.714, 3, "ex11 durée")
egal(50 * tf, 35.7, 1, "ex11 portée")
v11 = 18.3 / tf
egal(v11, 25.6, 1, "ex11 v0")
egal(v11 * 3.6, 92, 0, "ex11 km/h")
egal(11.9 / 25.6, 0.465, 3, "ex11 t filet 2 (valeur affichée)")
egal(4.905 * (11.9 / v11) ** 2, 1.06, 2, "ex11 chute")
egal(2.50 - 4.905 * (11.9 / v11) ** 2, 1.44, 2, "ex11 z filet 2")

# =================================================================== exercice 12
m12 = 900 * 4 / 3 * pi * (1.0e-6) ** 3
sci(m12, 3.8, m="ex12 m")
sci(m12 * g, 3.7, m="ex12 P")
sci(m12 * g, 3.70, 3, "ex12 P 3 chiffres")
sci(1156 / 0.010, 1.16, 3, "ex12 E")
q = m12 * g / (1156 / 0.010)
sci(q, 3.2, m="ex12 q")
egal(q / e, 2.0, 1, "ex12 q/e")

# =================================================================== refonte du 2026-11-11 : cours
a_c = radians(50)
vxc, vzc = 8.0 * cos(a_c), 8.0 * sin(a_c)
egal(vxc, 5.14, 2, "cours vx")
egal(vzc, 6.13, 2, "cours vz")
egal(vzc / g, 0.62, 2, "cours t sommet")
egal(1.5 + vzc ** 2 / (2 * g), 3.4, 1, "cours z sommet")
tfc = (vzc + sqrt(vzc ** 2 + 2 * g * 1.5)) / g
egal(tfc, 1.46, 2, "cours durée")
egal(vxc * tfc, 7.5, 1, "cours portée")
egal(sqrt(64 + 2 * g * 1.5), 9.7, 1, "cours v sol")
egal(2 * g * 1.5, 29.4, 1, "cours 2gh")
ok(abs(sqrt(vxc ** 2 + (vzc - g * tfc) ** 2) - sqrt(64 + 2 * g * 1.5)) < 1e-9, "cours v sol par les équations")
egal(100 * sin(radians(90)) / g, 10.2, 1, "cours portée 45°")
egal(100 * sin(radians(60)) / g, 8.8, 1, "cours portée 30°")
egal(100 * sin(radians(120)) / g, 8.8, 1, "cours portée 60°")
xs_, ts_ = sp.symbols("xs ts")
ok(sp.simplify(sp.solve(sp.Eq(-G * X ** 2 / (2 * v0 ** 2 * sp.cos(al) ** 2) + X * sp.tan(al), 0), X)[-1]
               - 2 * v0 ** 2 * sp.sin(al) * sp.cos(al) / G) == 0, "cours portée formule")
sci(500 / 0.020, 2.5, m="cours E condensateur")
sci(e * 2.5e4, 4.0, m="cours F électron")
ok(e * 2.5e4 / (me * g) > 1e14, "cours plus de 1e14")
ac = e * 1.0e5 / me
sci(ac, 1.76, 3, "cours a électron")
tc = sqrt(2 * 0.020 / ac)
sci(tc, 1.5, m="cours durée électron")
sci(ac * tc, 2.7, m="cours v électron")
egal(ac * tc / 3e8 * 100, 9, 0, "cours 9 % de c")
ad = e * 1.5e4 / me
egal(0.040 / 3.0e7 * 1e9, 1.3, 1, "cours traversée ns")
egal(0.5 * ad * (0.040 / 3.0e7) ** 2 * 1e3, 2.3, 1, "cours déviation mm")
egal(8.0 / g, 0.82, 2, "cours sommet python")
egal(0.5 * 0.50 * 6.0 ** 2, 9.0, 1, "cours Ec sommet")

# =================================================================== refonte : exercices
egal(sqrt(2 * 20 / g), 2.02, 2, "ex1 durée 2 déc")
egal(sqrt(20 / g), 1.43, 2, "ex1 mi-hauteur")
egal(sqrt(2 * 20 / g) / 2, 1.01, 2, "ex1 demi-durée")
sci(e * 5.0e3 / (me * g), 9, 1, "ex2 rapport 9e13")
sci(e * 200, 3.2, m="ex2 travail proton")
sci(sqrt(2 * e * 200 / mp), 2.0, m="ex2 v proton")
egal(g * t3, 3.96, 2, "ex3 vz")
egal(sqrt(1.5 ** 2 + (g * t3) ** 2), 4.2, 1, "ex3 v")
egal(sqrt(1.5 ** 2 + 2 * g * 0.80), 4.2, 1, "ex3 v énergie")
egal(2 * g * 0.80, 15.7, 1, "ex3 2gh")
egal(1.5 * 0.40, 0.60, 2, "ex3 erreur d’arrondi")
egal(0.5 * 0.060 * 64, 1.92, 2, "ex4 Ec")
egal(0.060 * g, 0.59, 2, "ex4 Ep")
Etop = 0.060 * g * 3.9
egal(Etop, 2.30, 2, "ex4 E sommet")
Esol = Etop + (Etop - Em)
egal(Esol, 2.08, 2, "ex4 E sol")
egal(sqrt(2 * Esol / 0.060), 8.3, 1, "ex4 v sol frottements")
v5 = sqrt(2 * e * 2.0e3 / me)
egal(v5 / 1e7, 2.65, 2, "ex5 v 3 chiffres")
sci(2 * 0.020 / v5, 1.5, m="ex5 durée")
sci(sqrt(2 * 0.020 / (e * 1.0e5 / me)), 1.5, m="ex5 durée par a")
sci(e * 1.0e5 / me, 1.76, 3, "ex5 a")
ok(abs(0.5 * 7.26 * 13.0 ** 2 - 610) < 10, "ex6 énergie de l’athlète ≈ 610 J")
egal(sqrt(169 + 2 * g * 2.0), 14.4, 1, "ex6 v sol")
egal(2 * g * 2.0, 39.2, 1, "ex6 2gh")
ok(abs(4.905 / 9.96 ** 2 - 0.0495) < 2e-4, "ex6 coefficient")
y7 = 0.5 * a7 * (2.5e-9) ** 2
egal(y7 * 1e3, 5.49, 2, "ex7 y 3 chiffres")
sci(200 * 0.010 / y7, 3.6, m="ex7 U max")
egal(env["Em"][0] - 0.0050 * g * 1.42, 0.454, 3, "ex8 Ec sans frottement")
egal(sqrt(2 * (env["Em"][0] - 0.0050 * g * 1.42) / 0.0050), 13.5, 1, "ex8 v sans frottement")
egal(sqrt(56.7), 7.53, 2, "ex9 v0 2 déc")
egal(v9 * cos(a9), 4.84, 2, "ex9 vx")
egal(4.60 / (v9 * cos(a9)), 0.95, 2, "ex9 durée")
egal(g * 4.60 ** 2, 207.6, 1, "ex9 gD²")
egal(2 * 7.0 ** 2 * cos(a9) ** 2, 40.5, 1, "ex9 dénominateur")
v1 = sqrt(2 * e * 5.0e4 / mp)
sci(v1, 3.1, m="ex10 v1")
sci(2 * v1, 6.2, m="ex10 v4")
ok(abs(sqrt(2 * 4 * e * 5.0e4 / mp) - 2 * v1) < 1, "ex10 v4 = 2 v1")
t_filet = sqrt(2 * (2.50 - 0.914) / g)
egal(2.50 - 0.914, 1.586, 3, "ex11 chute filet")
egal(t_filet, 0.569, 3, "ex11 t filet")
egal(11.9 / t_filet, 20.9, 1, "ex11 v min")
egal(11.9 / t_filet * 3.6, 75, 0, "ex11 v min km/h")
egal(2 * 2.50, 5.00, 2, "ex11 2h")
ok(abs((2 * m12 * g - m12 * g) / m12 - g) < 1e-12, "ex12 a = g")

# chaque exercice : questions numérotées = sections du corrigé, chaque section complète
for bloc in EXOS.split("\n===\n"):
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\d+)", bloc).group(1)
    enonce = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    etapes = bloc.split("Étapes:")[1].split("Solution:")[0]
    sol = bloc.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    sections = re.split(r"^## Question \d+ : ", etapes, flags=re.M)[1:]
    ok(nq == len(sections) == len(re.findall(r"^\d+\. ", sol, re.M)), f"{ident} : {nq} questions")
    for k, sec in enumerate(sections, 1):
        ok(sec.count("::: methode") >= 1 and sec.count("::: etape") >= 1 and sec.count("::: resultat") == 1,
           f"{ident} Q{k} incomplète")
        ok(sec.index("::: methode") < sec.index("::: etape") < sec.index("::: resultat"), f"{ident} Q{k} ordre")

# =================================================================== reprise du 2026-11-19
from math import cos as _cos, radians as _rad, sqrt as _sq  # noqa: E402
# lancer du poids à 45° et à 40°
v45 = 13.0 * _cos(_rad(45))
egal(v45, 9.19, 2, "ex6 v0x à 45°")
egal(9.19 ** 2 + 4 * 4.905 * 2.0, 123.7, 1, "ex6 discriminant")
t45 = (v45 + _sq(v45 ** 2 + 4 * 4.905 * 2.0)) / 9.81
egal(t45, 2.07, 2, "ex6 date d'impact à 45°")
egal(v45 * t45, 19.0, 1, "ex6 jet à 45°")
v40x, v40z = 13.0 * _cos(_rad(40)), 13.0 * _cos(_rad(50))
t40 = (v40z + _sq(v40z ** 2 + 4 * 4.905 * 2.0)) / 9.81
egal(v40x * t40, 19.1, 1, "ex6 jet à 40°")
ok(v40x * t40 > v45 * t45, "ex6 40° meilleur que 45°")
egal(9.96 * 1.92, 19.1, 1, "ex6 jet à 40° (valeurs écrites)")
# accélérateur : longueur des tubes
v1p = _sq(2 * 8.0e-15 / 1.67e-27)
egal(v1p * 5.0e-8, 0.15, 2, "ex10 L1")
egal(_sq(10) * v1p * 5.0e-8, 0.49, 2, "ex10 L10")
egal(_sq(10), 3.2, 1, "ex10 rapport")
# erreurs fréquentes chiffrées
egal(2 * 20 / 9.81, 4.1, 1, "ex1 2h/g")
egal(round(1.67e-27 / 9.11e-31, -2), 1800, 0, "ex2 rapport des masses")
egal(2.5086 - 2 * 0.213, 2.08, 2, "ex4 énergie au sol avec frottements")
# figures
egal(_sq(20 / 9.81), 1.43, 2, "ex1 mi-hauteur (figure)")
egal(0.25 * (36 + (8 - 9.81 * 0.8155) ** 2), 9.0, 1, "cours Ec au sommet (figure)")

# =================================================================== structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Mouvement dans un champ uniforme" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


larges = []
for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            if visible(ligne) > 30:
                larges.append(f"{nom} ({visible(ligne)}) : {ligne.strip()[:110]}")
            OK[0] += 1
    sans = re.sub(r"```.*?```", "", re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S), flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        if visible(m.group(1)) > 28:
            larges.append(f"{nom} en ligne ({visible(m.group(1))}) : {m.group(1)[:110]}")
        OK[0] += 1
ok(not larges, "formules trop larges :\n" + "\n".join(larges))


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_447.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

for _n in ("en2_plaques", "en5_canon", "en6_lancer"):
    _ok("vecO" not in FMR.FIGURES[_n] and "vecV" not in FMR.FIGURES[_n], "énoncé sans champ ni force : " + _n)

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_447.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_447.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_b = [x for x in _EX.split("\n===\n") if "Id: 5983" in x][0]
_ok("le mouvement est plan" in _b and "$y(t) = 0$" in _b, "ex. 3 : la question sur le mouvement plan (capacité exigible) est présente")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
