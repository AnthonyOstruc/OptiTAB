# -*- coding: utf-8 -*-
"""Vérification de la notion 444 « Décrire un mouvement » : dérivées (sympy), tous les calculs refaits,
données des chronophotographies, programmes exécutés (y compris celui à compléter et le tracé du cours,
avec matplotlib en mode sans écran), structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import cos, pi, sin, sqrt
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_445.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_383.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
g = 9.81


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} -> {r(x, d)} ≠ {attendu}")


t = sp.symbols("t")

# =================================================================== cours
x, y = 2 * t, sp.Rational(-49, 10) * t ** 2 + 3 * t
ok(sp.diff(y, t) == sp.Rational(-49, 5) * t + 3 and sp.diff(y, t, 2) == sp.Rational(-49, 5), "cours exemple")
a_c = 4 * pi ** 2 * 2.0 / 4.0 ** 2
egal(a_c, 4.9, 1, "cours v²/R")
# accélération approchée du programme : 2R(1 - cos(2πτ/T))/τ²
a_prog = 2 * 2.0 * (1 - cos(2 * pi * 0.25 / 4.0)) / 0.25 ** 2
egal(a_prog, 4.9, 1, "cours accélération approchée")

# =================================================================== exercice 1
x1, y1 = 2 * t ** 2 - 4 * t + 1, 3 * t
vx, vy = sp.diff(x1, t), sp.diff(y1, t)
ok(vx == 4 * t - 4 and vy == 3, "ex1 vitesse")
egal(sqrt(float(vx.subs(t, 0)) ** 2 + 9), 5.0, 1, "ex1 v(0)")
egal(sqrt(float(vx.subs(t, 1)) ** 2 + 9), 3.0, 1, "ex1 v(1)")
ok(sp.diff(vx, t) == 4 and sp.diff(vy, t) == 0, "ex1 accélération")
ok(sp.expand(vx * sp.diff(vx, t) + vy * sp.diff(vy, t)) == 16 * t - 16, "ex1 produit scalaire v.a = 16(t - 1)")
ok(r"$\vec{v}\cdot\vec{a} = 16\,(t - 1{,}0)$" in EXOS, "ex1 v.a écrit")
# cours : lancer x = 2t, y = -4,9t² + 3t : v.a = -9,8(-9,8t + 3,0), nul à 0,31 s
ok(sp.expand(sp.diff(y, t) * sp.diff(y, t, 2)) == sp.expand(sp.Rational(-49, 5) * (sp.Rational(-49, 5) * t + 3)), "cours v.a")
egal(3.0 / 9.8, 0.31, 2, "cours date du sommet")
# cours : train, aire et pente
egal(0.5 * 60 * 30, 900, 0, "cours aire du train")
egal(-30 / 60, -0.50, 2, "cours pente du train")

# =================================================================== exercice 2
egal(2.0e-2 / 0.10, 0.20, 2, "ex2 vitesse A")

# =================================================================== exercice 3
v3 = 2 * pi * 8.0 / 6.0
egal(v3, 8.4, 1, "ex3 v")
egal(8.38 ** 2 / 8.0, 8.8, 1, "ex3 a (valeur affichée)")
egal(v3 ** 2 / 8.0, 8.8, 1, "ex3 a")
egal(8.77 / g, 0.89, 2, "ex3 a/g")

# =================================================================== exercice 4
egal(10.0 / 4.0, 2.5, 1, "ex4 a")
egal(1.25 * 4.0 ** 2, 20, 0, "ex4 distance")
egal(4.0 + 80 / 10.0, 12.0, 1, "ex4 temps")

# =================================================================== exercice 5
egal(90 / 3.6, 25, 0, "ex5 v0")
tf = 25 / 8.0
egal(tf, 3.1, 1, "ex5 durée")
egal(-4.0 * tf ** 2 + 25 * tf, 39, 0, "ex5 freinage")
egal(25 + (-4.0 * tf ** 2 + 25 * tf), 64, 0, "ex5 arrêt")
egal(-2.5 * 5.0 ** 2 + 25 * 5.0, 62.5, 1, "ex5 mouillée")
egal(25 + 62.5, 88, 0, "ex5 arrêt mouillé")
egal(87.5 - (25 + 25 ** 2 / 16), 23, 0, "ex5 différence")

# =================================================================== exercice 6
tau6 = 0.040
ys = [round(4.905 * (tau6 * i) ** 2, 3) for i in range(7)]
ok(ys == [0.0, 0.008, 0.031, 0.071, 0.126, 0.196, 0.283], f"ex6 données {ys}")
v2, v4 = (ys[3] - ys[1]) / (2 * tau6), (ys[5] - ys[3]) / (2 * tau6)
egal(v2, 0.79, 2, "ex6 v2")
egal(v4, 1.56, 2, "ex6 v4")
a3 = (v4 - v2) / (2 * tau6)
egal(a3, 9.7, 1, "ex6 a3")
egal(abs(a3 - g) / g * 100, 1, 0, "ex6 écart relatif")
egal((ys[4] - ys[2]) / (2 * tau6), 1.19, 2, "ex6 v3")
egal(g * 0.120, 1.18, 2, "ex6 g t3")
v1_, v5_ = (ys[2] - ys[0]) / (2 * tau6), (ys[6] - ys[4]) / (2 * tau6)
egal(v1_, 0.39, 2, "ex6 v1")
egal(v5_, 1.96, 2, "ex6 v5")
T6 = [tau6 * i for i in range(1, 6)]
V6 = [(ys[i + 1] - ys[i - 1]) / (2 * tau6) for i in range(1, 6)]
ok([r(v, 2) for v in V6] == [0.39, 0.79, 1.19, 1.56, 1.96], f"ex6 tableau {V6}")
tm, vm = sum(T6) / 5, sum(V6) / 5
pente6 = sum((a - tm) * (b - vm) for a, b in zip(T6, V6)) / sum((a - tm) ** 2 for a in T6)
egal(pente6, 9.8, 1, "ex6 pente de la régression")
ok(abs(vm - pente6 * tm) < 0.01, "ex6 droite passant par l'origine")
egal((1.56 - 0.79) / 0.080, 9.6, 1, "ex6 erreur avec valeurs arrondies")
egal(9.81 * 0.240 ** 2, 0.565, 3, "ex6 oubli du 1/2")

# =================================================================== exercice 7
R7, T7 = 6.77e6, 92.6 * 60
egal(T7, 5556, 0, "ex7 T")
v7 = 2 * pi * R7 / T7
egal(v7 / 1e3, 7.66, 2, "ex7 v")
egal(v7 * 3.6 / 100, 276, 0, "ex7 km/h (27 600)")
egal(v7 ** 2 / R7, 8.7, 1, "ex7 a")
egal(v7 ** 2 / R7 / g * 100, 88, 0, "ex7 a/g")
egal(v7 ** 2 / R7, 8.66, 2, "ex7 a (8,66)")
a_geo = 4 * pi ** 2 * 4.22e7 / 86400 ** 2
egal(a_geo, 0.223, 3, "ex7 a géostationnaire")
egal(v7 ** 2 / R7 * R7 ** 2 / 1e14, 3.97, 2, "ex7 aR² ISS")
egal(a_geo * 4.22e7 ** 2 / 1e14, 3.97, 2, "ex7 aR² géostationnaire")
egal(8.66 * 6.77e6 ** 2 / 1e14, 3.97, 2, "ex7 aR² ISS (valeurs écrites)")
egal(0.223 * 4.22e7 ** 2 / 1e14, 3.97, 2, "ex7 aR² géo (valeurs écrites)")
egal(3.97e14 / 6.37e6 ** 2, 9.8, 1, "ex7 a au ras du sol")
egal(3600 ** 2 / 1e6, 13, 0, "ex7 facteur si T en heures")
egal(1440 / 92.6, 15.6, 1, "ex7 tours par jour")

# =================================================================== exercice 8 (programme)
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)


def executer(code):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    return s.getvalue().strip()


code8 = next(b for b in blocs if "ay = ..." in b)
ok(code8.splitlines()[5] == "    ay = ...", "ex8 ligne 6")
ok(executer(code8.replace("    ay = ...", "    ay = d2y / tau**2")) == consoles[0].strip(), "ex8 affichage")
ok("    ay = d2y / tau**2\n" in EXOS, "ex8 corrigé")
# programme du cours : exécuté sans écran, on récupère les accélérations calculées
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
code_c = next(b for b in blocs if "quiver" in b)
env = {}
plt.show = lambda *a, **k: None
exec(code_c, env)
ok(abs(sqrt(env["ax"] ** 2 + env["ay"] ** 2) - a_prog) < 1e-9, "cours programme : norme")
ok(abs(env["ax"] * env["x"][15] + env["ay"] * env["y"][15] + a_prog * 2.0) < 1e-9, "cours programme : vers le centre")
plt.close("all")

# =================================================================== exercice 9
a9 = 9 * g
egal(a9, 88.3, 1, "ex9 a")
v9 = sqrt(a9 * 8.0)
egal(v9, 26.6, 1, "ex9 v")
egal(2 * pi * 8.0, 50.3, 1, "ex9 périmètre")
egal(v9 / (2 * pi * 8.0), 0.529, 3, "ex9 tours/s")
egal(v9 / (2 * pi * 8.0) * 60, 32, 0, "ex9 tours/min")
at = v9 / 20
egal(at, 1.3, 1, "ex9 at")
v10 = at * 10
egal(v10, 13.3, 1, "ex9 v(10)")
an = v10 ** 2 / 8.0
egal(an, 22, 0, "ex9 an")
egal(sqrt(at ** 2 + an ** 2), 22, 0, "ex9 a")
# exercice 8, question 7 : sommet du lancer
egal(0.10 + 1.02 / 9.8, 0.20, 2, "ex8 date du sommet")
egal(1.02 ** 2 / (2 * 9.8), 0.053, 3, "ex8 v1²/2g")
egal(1.151 + 1.02 ** 2 / (2 * 9.8), 1.204, 3, "ex8 hauteur maximale")

# =================================================================== exercice 10
egal(24 ** 2 / 10, 58, 0, "ex10 aB")
egal(57.6 / g, 5.9, 1, "ex10 aB/g")
egal(57.6 / 14.4, 4.0, 1, "ex10 rapport B/H")
ok(24 ** 2 - 4 * g * 10 > 12 ** 2, "ex10 données compatibles avec l'énergie (vH sans frottement > 12 m/s)")
egal(9.9 ** 2 / 10, 9.8, 1, "ex10 passage lent")
egal(4 * 9.81, 39.2, 1, "ex10 4g")
egal(24 ** 2 / (4 * g), 14.7, 1, "ex10 rayon minimal au point bas")
egal(12 ** 2 / 10, 14, 0, "ex10 aH")
egal(14.4 / g, 1.5, 1, "ex10 aH/g")

# =================================================================== exercice 11
xs = [0, 0.25, 1.00, 2.25, 4.00, 6.25, 9.00]
vs = [(xs[i + 1] - xs[i - 1]) / 1.0 for i in range(1, 6)]
ok(vs == [1.0, 2.0, 3.0, 4.0, 5.0], f"ex11 vitesses {vs}")
egal((5.0 - 1.0) / 2.0, 2.0, 1, "ex11 a")
ok(all(abs(xs[i] - (0.5 * i) ** 2) < 1e-12 for i in range(7)), "ex11 x = t²")
v50 = 50 / 3.6
egal(v50, 13.9, 1, "ex11 v")
egal(v50 / 2.0, 6.9, 1, "ex11 t")
egal((v50 / 2.0) ** 2, 48, 0, "ex11 x")

# =================================================================== exercice 12
v12 = 300 / 3.6
egal(v12, 83.3, 1, "ex12 v")
egal(v12 ** 2 / 7.0e3, 0.99, 2, "ex12 a")
egal((320 / 3.6) ** 2 / 1.0 / 1e3, 7.9, 1, "ex12 R min")
egal(30 / 3.6, 8.33, 2, "ex12 voiture v")
egal((30 / 3.6) ** 2 / 15, 4.6, 1, "ex12 voiture a")
egal(7.0e3 / 15, 467, 0, "ex12 rapport des rayons")
egal((v12 / (30 / 3.6)) ** 2, 100, 0, "ex12 rapport des v²")
egal((600 / 3.6) ** 2 / 7.0e3, 3.97, 2, "ex12 vitesse doublée (figure)")
egal(sqrt(3.0 * 15), 6.7, 1, "ex12 vitesse max rond-point")
egal(sqrt(3.0 * 15) * 3.6, 24, 0, "ex12 vitesse max en km/h")
# exercice 5 : erreurs fréquentes et figure
egal(90 * 3.6, 324, 0, "ex5 conversion à l'envers")
egal((130 / 90) ** 2, 2.1, 1, "ex5 facteur de la distance de freinage")
egal(130 / 90, 1.44, 2, "ex5 facteur des vitesses")
egal(36.1 ** 2 / 16, 81.5, 1, "ex5 freinage à 130")

# =================================================================== structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Décrire un mouvement" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_445.txt').read_text(encoding='utf-8')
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

_ok(abs((300 / 3.6) ** 2 / 7.0e3 - 0.99) < 0.01, "ex. 12 : a = 0,99 m/s² (schéma ajouté)")
_ok("vecV" not in FMR.FIGURES["en9_centrifugeuse"] and "vecO" not in FMR.FIGURES["en9_centrifugeuse"], "ex. 9 : énoncé sans vecteur accélération")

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
_COURS = (_ICI / 'cours_445.txt').read_text(encoding='utf-8')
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

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
