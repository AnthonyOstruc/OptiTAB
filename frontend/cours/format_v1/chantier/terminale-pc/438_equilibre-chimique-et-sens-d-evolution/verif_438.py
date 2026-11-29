# -*- coding: utf-8 -*-
"""Vérification de la notion 438 « Équilibre chimique et sens d'évolution » : calculs refaits,
équations du second degré résolues par sympy, programmes exécutés, structure, largeur des formules."""
import contextlib
import io
import math
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_439.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_377.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def proche(x, y, rel=0.01, m=""):
    ok(abs(x - y) <= rel * abs(y), f"{m} : {x} au lieu de {y}")


def dans(t, s):
    ok(s in t, f"absent : {s!r}")


# =================================================================== cours
proche(10 ** -3.4, 4.0e-4, 0.01, "[H3O+] acide éthanoïque")
proche(4.0e-4 * 0.1, 4.0e-5, 1e-9, "xf")
proche(4.0e-5 / 1.0e-3, 0.040, 1e-9, "tau cours")
proche((4.0e-4) ** 2 / 9.6e-3, 1.7e-5, 0.02, "K acide éthanoïque")
proche(0.050 * 0.20 / 0.10, 0.10, 1e-9, "Qr fer argent")

# =================================================================== programmes (cours, exercice 10)
for code, attendu in re.findall(r"```python\n((?:(?!```).)*)```\n\n```console\n((?:(?!```).)*)```", TOUT, re.S):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    ok(s.getvalue().strip() == attendu.strip(), f"affichage : {s.getvalue()} ≠ {attendu}")
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")

# =================================================================== exercices
# 1
proche(10 ** -2.9 * 0.1 / 1e-3, 0.13, 0.04, "tau B")
# 2
proche(0.010 ** 2 * 5.0e-3 / (0.020 ** 2 * 0.10 ** 2), 0.125, 1e-9, "Qr fer iodure")
# 3
proche(5.0e-4 / (2.0e-3 * 1.0e-3), 250, 1e-9, "M2")
proche(2.8e-4 / (1.0e-3 * 2.0e-3), 140, 1e-9, "M3")
# 4
proche(3.15e-4 / (1.5e-3) ** 2, 140, 1e-9, "équilibre initial")
proche(3.15e-4 / (1.5e-3 * 3.0e-3), 70, 1e-9, "après ajout")
# 5
L = 35.0 + 4.09
for c, s, h, tau in [(1.0e-3, 4.84, 0.124, 0.12), (2.0e-3, 6.98, 0.179, 0.089),
                     (5.0e-3, 11.2, 0.287, 0.057), (1.0e-2, 16.0, 0.409, 0.041)]:
    x = s / L  # mmol/L
    proche(x, h, 0.005, f"[H3O+] {c}")
    proche(x * 1e-3 / c, tau, 0.04, f"tau {c}")
    K = (x * 1e-3) ** 2 / (c - x * 1e-3)
    ok(1.6e-5 < K < 1.85e-5, f"Qr {c} : {K}")
proche((1.24e-4) ** 2 / (1.0e-3 - 1.24e-4), 1.8e-5, 0.03, "Qr première")
proche((4.09e-4) ** 2 / (1.0e-2 - 4.09e-4), 1.7e-5, 0.03, "Qr dernière")
# 7 estérification
x = sp.symbols("x")
sols = sp.solve(sp.Eq(x ** 2, 4 * (1 - x) ** 2), x)
ok(sp.Rational(2, 3) in sols, "x = 2/3")
ok(sp.expand(x ** 2 - 4 * (1 - x) * (3 - x)) == sp.expand(-(3 * x ** 2 - 16 * x + 12)), "3x²-16x+12")
r = sorted(float(v) for v in sp.solve(3 * x ** 2 - 16 * x + 12, x))
proche(r[0], 0.90, 0.005, "racine 0,90")
proche(r[1], 4.4, 0.01, "racine 4,4")
proche(16 ** 2 - 4 * 3 * 12, 112, 1e-9, "Δ")
# 8 spectrophotométrie
xe = 0.52 / 4.7e3
proche(xe, 1.1e-4, 0.01, "[FeSCN]")
proche(xe / 1e-3, 0.11, 0.01, "tau")
proche(1e-3 - 1.1e-4, 8.9e-4, 1e-9, "[Fe3+]éq")
proche(1.1e-4 / (8.9e-4) ** 2, 1.4e2, 0.01, "K FeSCN")
# 9 fer/argent
proche(0.10 * 0.10 / 0.010, 1.0, 1e-9, "Qr exp 2")
y = sp.symbols("y")
R = sp.Rational
ok(sp.expand((R(1, 10) - y) ** 2 - R(31, 100) * (R(1, 100) + y) - (y ** 2 - R(51, 100) * y + R(69, 10000))) == 0, "équation y")
proche(0.51 ** 2 - 4 * 0.0069, 0.2325, 1e-9, "Δ y")
yr = (0.51 - math.sqrt(0.2325)) / 2
proche(yr, 0.014, 0.01, "y")
proche(0.010 + yr, 0.024, 0.01, "[Fe3+]")
proche(0.10 - yr, 0.086, 0.01, "[Fe2+]")
proche(0.086 ** 2 / 0.024, 0.31, 0.01, "Qr éq")
# 10 acide méthanoïque
K, c = 1.8e-4, 5.0e-3
xm = (-K + math.sqrt(K * K + 4 * K * c)) / 2
proche(xm, 8.63e-4, 0.001, "x méthanoïque")
proche(-math.log10(xm), 3.06, 0.002, "pH")
proche(K * c, 9.0e-7, 1e-9, "Kc")
ok(0.999 * c / 2 ** 23 < 1e-9 < 0.999 * c / 2 ** 22, "23 tours")
# 11 glucose
proche(0.64 / 0.36, 1.8, 0.02, "K glucose")
proche(0.064 / 0.100, 0.64, 1e-9, "tau glucose")
# 12 extraction
proche(100 / (100 + 50 * 20), 0.091, 0.005, "A restant")
proche(100 / (100 + 50 * 10), 1 / 6, 1e-9, "1/6")
proche((1 / 6) ** 2, 0.028, 0.01, "B restant")
proche(1 - 1 / 36, 0.972, 0.001, "B extrait")
n, n0, Vo, Va, Kp = sp.symbols("n n0 Vo Va Kp", positive=True)
s = sp.solve(sp.Eq(Kp * n / Va * Vo, (n0 - n)), n)[0]
ok(sp.simplify(s / n0 - Va / (Va + Kp * Vo)) == 0, "fraction restante")

# =================================================================== refonte du 2026-11-11 (cours et questions ajoutées)
# cours : acide benzoïque
Kb, cb = 6.3e-5, 1.0e-2
proche(Kb * cb, 6.3e-7, 1e-9, "Kc benzoïque")
proche(math.sqrt(Kb ** 2 + 4 * Kb * cb), 1.59e-3, 0.002, "racine Δ benzoïque")
xb = (-Kb + math.sqrt(Kb ** 2 + 4 * Kb * cb)) / 2
proche(xb, 7.6e-4, 0.01, "x benzoïque")
proche(cb - xb, 9.24e-3, 0.001, "c - x benzoïque")
proche((7.6e-4) ** 2 / 9.24e-3, 6.3e-5, 0.01, "vérification K benzoïque")
proche(-math.log10(xb), 3.12, 0.002, "pH benzoïque")
proche(xb / cb, 0.076, 0.01, "tau benzoïque")
# cours : réaction inverse, mélange qui évolue dans le sens inverse
proche(1 / 1.7e-5, 5.9e4, 0.01, "K' = 1/K")
proche(1.0e-2 * 1.0e-3 / 1.0e-2, 1.0e-3, 1e-9, "Qr tampon")
proche(1.0e-3 / 1.7e-5, 60, 0.03, "60 fois K")
proche(1.0 - 0.040, 0.96, 1e-9, "0,96 mmol")
# ex1 : acide restant
proche(1.0e-3 - 10 ** -2.9 * 0.1, 8.7e-4, 0.01, "HCOOH restant")
# ex2 : erreur sans les carrés
proche(0.010 * 5.0e-3 / (0.020 * 0.10), 0.025, 1e-9, "sans carrés")
proche(0.125 / 0.025, 5, 1e-9, "cinq fois")
# ex3 : dilution de M3
proche(1.4e-4 / (5.0e-4 * 1.0e-3), 280, 1e-9, "Qr dilué")
# ex4 : nouvel équilibre
proche((1.5e-3) ** 2, 2.25e-6, 1e-9, "(1,5e-3)²")
xs = sp.symbols("xs")
ok(sp.expand(sp.Rational(315, 10 ** 6) + xs - 140 * (sp.Rational(15, 10 ** 4) - xs) * (sp.Rational(3, 10 ** 3) - xs))
   == sp.expand(-(140 * xs ** 2 - sp.Rational(163, 100) * xs + sp.Rational(315, 10 ** 6))), "équation ex4")
proche(1.63 ** 2 - 4 * 140 * 3.15e-4, 2.48, 0.001, "Δ ex4")
x4 = (1.63 - math.sqrt(1.63 ** 2 - 4 * 140 * 3.15e-4)) / 280
proche(x4, 2.0e-4, 0.02, "x ex4")
proche((1.63 + math.sqrt(1.63 ** 2 - 4 * 140 * 3.15e-4)) / 280, 1.1e-2, 0.05, "autre racine ex4")
proche(3.15e-4 + x4, 5.1e-4, 0.01, "[FeSCN] nouvel équilibre")
proche((3.15e-4 + x4) / ((1.5e-3 - x4) * (3.0e-3 - x4)), 140, 0.001, "Qr nouvel équilibre")
proche((3.15e-4 + x4) / 3.15e-4, 1.6, 0.03, "×1,6")
# ex5 : τ multiplié par 3 environ quand c est divisée par 10
proche((4.84 / L / 1.0) / (16.0 / L / 10.0), 3.0, 0.02, "τ ×3")
# ex6 (Id 5891) : autre racine impossible
ok(1.0 - 4.4 < 0, "4,4 mol impossible")
# ex9 : autre racine
proche((0.51 + math.sqrt(0.2325)) / 2, 0.50, 0.01, "autre racine ex9")
# ex10 : pH faux avec c, largeur finale
proche(-math.log10(5.0e-3), 2.3, 0.002, "pH si totale")
proche(5e-3 / 2 ** 23, 6e-10, 0.01, "5e-3 / 2^23")
# ex12 : 100/600
ok(100 / (100 + 50 * 10) == 100 / 600, "100/600")
# figures des corrigés présentes dans les étapes
for i in (5887, 5890, 5893, 5895, 5896):
    bloc = EXOS.split(f"Id: {i}")[1].split("Solution:")[0].split("Étapes:")[1]
    ok("[IMAGE_" in bloc, f"figure de corrigé absente : {i}")

# =================================================================== structure et largeur
titres = [t for t in re.findall(r"^=== (.+)$", EXOS, re.M) if t.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
dans(FICHE, "Titre: Résumé : Équilibre chimique et sens d’évolution")
dans(COURS, "Fiche de synthèse dans l’onglet Fiches !")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|longrightarrow|to|iff)", " x ", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            ok(visible(ligne) <= 30, f"{nom} : formule trop large ({visible(ligne)}) : {ligne.strip()[:90]}")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_439.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_439.txt').read_text(encoding='utf-8')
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
