# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de développements limités : calculs et limites ».

    python -X utf8 contenu/exercices-corriges-maths-superieur/developpements-limites-calculs-et-limites/verifier.py

1. Registre : chaque formule chiffrée de la page est recalculée ici avec sympy
   (séries de Taylor, limites, dérivées) ou numériquement (solutions de
   tan x = x, à 40 chiffres) ; les formules fausses citées dans les erreurs
   fréquentes sont contrôlées comme fausses.
2. Les figures : chaque courbe est comparée point par point à sa fonction, les
   polynômes tracés sont ceux de la page, les points marqués (limites, minimum,
   solutions xₙ) sont aux bonnes places.
3. Les textes des images donnent les bonnes valeurs, sans donner les réponses
   dans les énoncés ; forme, référencement et FAQ (module commun).
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import mpmath as mp
import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "scripts" / "ressources"))
sys.path.insert(0, str(ICI / "figures"))
from verif_exercices_superieur import VRAI, Page, approx  # noqa: E402
import figures as FIG  # noqa: E402

P = Page(ICI, matiere="maths")
ok = P.ok
x, u, v, h, al, a = sp.symbols("x u v h alpha a")
R = sp.Rational
E = sp.E


def dl(f, poly, n, var=x):
    """f = poly + o(var^n) en 0 : la série de f − poly n'a aucun terme de degré ⩽ n."""
    return sp.simplify(sp.series(f - poly, var, 0, n + 1).removeO()) == 0


def lim0(f):
    return sp.limit(f, x, 0)


# ---------------------------------------------------------------- les solutions de tan x = x
mp.mp.dps = 40
XN = {n: FIG.racine_tan(n) for n in range(1, 11)}


def xn_mp(n):
    """xₙ à 40 chiffres (Newton sur sin x − x cos x, à partir de la valeur des figures)."""
    return mp.findroot(lambda t: mp.sin(t) - t * mp.cos(t), mp.mpf(n) * mp.pi + mp.pi / 2 - 1 / (mp.mpf(n) * mp.pi))


for n in (1, 2, 3, 10, 100, 1000):
    s = xn_mp(n)
    ok(n * mp.pi < s < n * mp.pi + mp.pi / 2 and abs(mp.tan(s) - s) < mp.mpf(10) ** -25, f"x_{n} : solution de tan x = x dans ]nπ, nπ + π/2[")
    if n in XN:
        ok(abs(XN[n] - float(s)) < 1e-12, f"figures : x_{n}")
eps = {n: float(n * mp.pi + mp.pi / 2 - xn_mp(n)) for n in (1, 10, 100, 1000)}
reste = [n * (eps[n] - 1 / (n * math.pi)) for n in (10, 100, 1000)]
ok(abs(reste[0]) > abs(reste[1]) > abs(reste[2]) and abs(reste[2]) < 1e-3, "ex4 : n(εₙ − 1/(nπ)) tend vers 0")
ok(all(n * math.pi + math.pi / 2 - FIG.racine_tan(n) < 1 / (n * math.pi) for n in range(1, 11)), "ex4 : εₙ < 1/(nπ), car 1/xₙ < 1/(nπ)")
ecart = [float(xn_mp(n) - n * mp.pi - mp.pi / 2) for n in (10, 100, 1000)]
ok(all(abs(ecart[k + 1]) < abs(ecart[k]) for k in range(2)) and abs(ecart[2]) < 1e-3, "ex4 : xₙ − nπ − π/2 tend vers 0")

# ---------------------------------------------------------------- 1. registre
cos, sin, tan, exp, log, sqrt = sp.cos, sp.sin, sp.tan, sp.exp, sp.log, sp.sqrt
f_ex3 = (exp(x) - 1) / x
g_ex3 = x * exp(1 / x)
h_ex3 = cos(x) + x ** 2 / 2
uq = 1 - cos(x)                  # u de la question 3 de l'exercice 1 : cos x = 1 − u
x1 = float(xn_mp(1))
REG = {
    # rappels
    r"\begin{aligned} e^x &= 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + o(x^3) \\ \sin x &= x - \frac{x^3}{6} + o(x^3) \\ \cos x &= 1 - \frac{x^2}{2} + \frac{x^4}{24} + o(x^4) \\ \ln(1 + x) &= x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3) \\ \frac{1}{1 - x} &= 1 + x + x^2 + x^3 + o(x^3) \end{aligned}":
        dl(exp(x), 1 + x + x ** 2 / 2 + x ** 3 / 6, 3) and dl(sin(x), x - x ** 3 / 6, 3) and dl(cos(x), 1 - x ** 2 / 2 + x ** 4 / 24, 4)
        and dl(log(1 + x), x - x ** 2 / 2 + x ** 3 / 3, 3) and dl(1 / (1 - x), 1 + x + x ** 2 + x ** 3, 3),
    r"\begin{aligned} (1 + x)^\alpha = 1 &+ \alpha x + \frac{\alpha(\alpha - 1)}{2}x^2 \\ &+ \frac{\alpha(\alpha - 1)(\alpha - 2)}{6}x^3 + o(x^3) \end{aligned}":
        sp.simplify(sp.series((1 + x) ** al, x, 0, 4).removeO() - (1 + al * x + al * (al - 1) / 2 * x ** 2 + al * (al - 1) * (al - 2) / 6 * x ** 3)) == 0,
    r"f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!}x^k + o(x^n)": VRAI,
    # exercice 1, question 1
    r"e^x = 1 + x + \frac{x^2}{2} + o(x^2)": dl(exp(x), 1 + x + x ** 2 / 2, 2),
    r"\sin x = x - \frac{x^3}{6} + o(x^3)": dl(sin(x), x - x ** 3 / 6, 3),
    r"1 \times x = x": True,
    r"x \times x = x^2": x * x == x ** 2,
    r"\left(\frac{1}{2} - \frac{1}{6}\right)x^3 = \frac{x^3}{3}":
        R(1, 2) - R(1, 6) == R(1, 3) and dl(exp(x) * sin(x), x + x ** 2 + x ** 3 / 3, 3)
        and sum(t for t in sp.Add.make_args(sp.expand((1 + x + x ** 2 / 2) * (x - x ** 3 / 6))) if sp.degree(t, x) <= 3) == x + x ** 2 + x ** 3 / 3,
    r"f''(x) = 2e^x\cos x": sp.simplify(sp.diff(exp(x) * sin(x), x, 2) - 2 * exp(x) * cos(x)) == 0,
    r"f'''(x) = 2e^x(\cos x - \sin x)": sp.simplify(sp.diff(exp(x) * sin(x), x, 3) - 2 * exp(x) * (cos(x) - sin(x))) == 0,
    r"f'''(0) = 2": sp.diff(exp(x) * sin(x), x, 3).subs(x, 0) == 2,
    r"\frac{f'''(0)}{3!} = \frac{2}{6} = \frac{1}{3}": R(2, 6) == R(1, 3) == sp.series(exp(x) * sin(x), x, 0, 4).removeO().coeff(x, 3),
    r"e^x \sin x = x + x^2 + \frac{x^3}{3} + o(x^3)": dl(exp(x) * sin(x), x + x ** 2 + x ** 3 / 3, 3),
    # question 2
    r"\alpha = \frac{1}{2}": VRAI,
    r"u^3 = 8x^3": (2 * x) ** 3 == 8 * x ** 3,
    r"\alpha - 1 = -\frac{1}{2}": R(1, 2) - 1 == R(-1, 2),
    r"\alpha - 2 = -\frac{3}{2}": R(1, 2) - 2 == R(-3, 2),
    r"\alpha(\alpha - 1) = -\frac{1}{4}": R(1, 2) * R(-1, 2) == R(-1, 4),
    r"\alpha(\alpha - 1)(\alpha - 2) = \frac{3}{8}": R(1, 2) * R(-1, 2) * R(-3, 2) == R(3, 8),
    r"\begin{aligned} \frac{\alpha(\alpha - 1)}{2} &= -\frac{1}{8} \\ \frac{\alpha(\alpha - 1)(\alpha - 2)}{6} &= \frac{3}{48} = \frac{1}{16} \end{aligned}":
        (R(1, 2) * (R(1, 2) - 1) / 2 == R(1, 2) * R(-1, 2) / 2 == R(-1, 8))
        and (R(1, 2) * (R(1, 2) - 1) * (R(1, 2) - 2) / 6 == R(1, 2) * R(-1, 2) * R(-3, 2) / 6 == R(3, 48) == R(1, 16)),
    r"\sqrt{1 + u} = 1 + \frac{u}{2} - \frac{u^2}{8} + \frac{u^3}{16} + o(u^3)": dl(sqrt(1 + u), 1 + u / 2 - u ** 2 / 8 + u ** 3 / 16, 3, u),
    r"\frac{2x}{2} = x": 2 * x / 2 == x,
    r"\frac{(2x)^2}{8} = \frac{4x^2}{8} = \frac{x^2}{2}": (2 * x) ** 2 / 8 == 4 * x ** 2 / 8 == x ** 2 / 2,
    r"\frac{(2x)^3}{16} = \frac{8x^3}{16} = \frac{x^3}{2}": (2 * x) ** 3 / 16 == 8 * x ** 3 / 16 == x ** 3 / 2,
    "x = 0{,}1": VRAI,
    r"1 + 0{,}1 - 0{,}005 + 0{,}0005 = 1{,}0955": 1 + Fr("0.1") - Fr("0.005") + Fr("0.0005") == Fr("1.0955") and abs(FIG.p_racine(0.1) - 1.0955) < 1e-12,
    r"\sqrt{1{,}2} \approx 1{,}09545": approx(math.sqrt(1.2), "1,09545"),
    r"\sqrt{1 + 2x} = 1 + x - \frac{x^2}{2} + \frac{x^3}{2} + o(x^3)": dl(sqrt(1 + 2 * x), 1 + x - x ** 2 / 2 + x ** 3 / 2, 3),
    r"-\frac{(2x)^2}{8} = -\frac{x^2}{2}": -(2 * x) ** 2 / 8 == -x ** 2 / 2,
    r"-\frac{2x^2}{8} = -\frac{x^2}{4}": -2 * x ** 2 / 8 == -x ** 2 / 4 and not dl(sqrt(1 + 2 * x), 1 + x - x ** 2 / 4, 2),
    # question 3
    r"\tan x = \sin x \times \frac{1}{\cos x}": sp.simplify(tan(x) - sin(x) / cos(x)) == 0,
    r"\cos x = 1 - u": VRAI,
    r"\frac{1}{1 - u} = 1 + u + u^2 + o(u^2)": dl(1 / (1 - u), 1 + u + u ** 2, 2, u),
    r"u = \frac{x^2}{2} + o(x^3)": dl(uq, x ** 2 / 2, 3),
    r"u^2 = \frac{x^4}{4} + o(x^4)": dl(uq ** 2, x ** 4 / 4, 4) and dl((cos(x) - 1) ** 2, x ** 4 / 4, 4),
    r"\frac{1}{\cos x} = 1 + \frac{x^2}{2} + o(x^3)": dl(1 / cos(x), 1 + x ** 2 / 2, 3),
    r"\begin{aligned} \tan x &= \left(x - \frac{x^3}{6}\right)\left(1 + \frac{x^2}{2}\right) \\ &\qquad + o(x^3) \\ &= x + \left(\frac{1}{2} - \frac{1}{6}\right)x^3 + o(x^3) \\ &= x + \frac{x^3}{3} + o(x^3) \end{aligned}":
        dl(tan(x), sp.expand((x - x ** 3 / 6) * (1 + x ** 2 / 2)), 3) and R(1, 2) - R(1, 6) == R(1, 3) and dl(tan(x), x + x ** 3 / 3, 3),
    "x = 0{,}2": VRAI,
    r"0{,}2 + \frac{0{,}008}{3} \approx 0{,}20267": Fr("0.2") ** 3 == Fr("0.008") and approx(0.2 + 0.008 / 3, "0,20267") and abs(FIG.p_tan(0.2) - (0.2 + 0.008 / 3)) < 1e-15,
    r"\tan 0{,}2 \approx 0{,}20271": approx(math.tan(0.2), "0,20271"),
    r"\tan x = x + \frac{x^3}{3} + o(x^3)": dl(tan(x), x + x ** 3 / 3, 3),
    # erreur fréquente : les deux formules fausses citées le sont bien
    r"\frac{1}{\cos x} = 1 - \frac{x^2}{2}": not dl(1 / cos(x), 1 - x ** 2 / 2, 2),
    r"\tan x = x - \frac{2x^3}{3} + o(x^3)": dl(sp.expand((x - x ** 3 / 6) * (1 - x ** 2 / 2)), x - 2 * x ** 3 / 3, 3) and not dl(tan(x), x - 2 * x ** 3 / 3, 3),
    # question 4
    r"e^{\cos x} = e \times e^{\cos x - 1}": sp.simplify(E * exp(cos(x) - 1) - exp(cos(x))) == 0,
    r"u = \cos x - 1": VRAI,
    r"u = \cos x - 1 = -\frac{x^2}{2} + \frac{x^4}{24} + o(x^4)": dl(cos(x) - 1, -x ** 2 / 2 + x ** 4 / 24, 4),
    r"\begin{aligned} e^{u} &= 1 + u + \frac{u^2}{2} + o(x^4) \\ &= 1 - \frac{x^2}{2} + \left(\frac{1}{24} + \frac{1}{8}\right)x^4 \\ &\qquad + o(x^4) \\ &= 1 - \frac{x^2}{2} + \frac{x^4}{6} + o(x^4) \end{aligned}":
        dl(exp(cos(x) - 1), (1 + u + u ** 2 / 2).subs(u, cos(x) - 1), 4) and R(1, 24) + R(1, 8) == R(1, 6)
        and dl(exp(cos(x) - 1), 1 - x ** 2 / 2 + x ** 4 / 6, 4),
    r"e^{\cos x} = e\left(1 - \frac{x^2}{2} + \frac{x^4}{6}\right) + o(x^4)": dl(exp(cos(x)), E * (1 - x ** 2 / 2 + x ** 4 / 6), 4),
    "x = 0": VRAI,
    r"e^{\cos 0} = e": exp(cos(0)) == E,
    r"e^{\cos x} = e - \frac{e}{2}x^2 + \frac{e}{6}x^4 + o(x^4)": dl(exp(cos(x)), E - E / 2 * x ** 2 + E / 6 * x ** 4, 4),
    r"1 + 1 + \frac{1}{2} = 2{,}5": 1 + 1 + Fr(1, 2) == Fr(5, 2),
    r"e \approx 2{,}718": approx(math.e, "2,718"),
    # exercice 2, question 1
    r"x - \sin x = \frac{x^3}{6} + o(x^3)": dl(x - sin(x), x ** 3 / 6, 3),
    r"x \neq 0": VRAI,
    r"\frac{x - \sin x}{x^3} = \frac{1}{6} + o(1)": lim0((x - sin(x)) / x ** 3) == R(1, 6),
    r"\frac{1}{6} \approx 0{,}16667": approx(1 / 6, "0,16667"),
    r"\lim_{x \to 0} \frac{x - \sin x}{x^3} = \frac{1}{6}": lim0((x - sin(x)) / x ** 3) == R(1, 6),
    "x - x = 0": True,
    # question 2
    r"\frac{1}{\sin^2 x} - \frac{1}{x^2} = \frac{x^2 - \sin^2 x}{x^2 \sin^2 x}": sp.simplify(1 / sin(x) ** 2 - 1 / x ** 2 - (x ** 2 - sin(x) ** 2) / (x ** 2 * sin(x) ** 2)) == 0,
    r"\begin{aligned} \sin^2 x &= \left(x - \frac{x^3}{6} + o(x^3)\right)^2 \\ &= x^2 - \frac{x^4}{3} + o(x^4) \end{aligned}": dl(sin(x) ** 2, x ** 2 - x ** 4 / 3, 4),
    r"2 \times x \times \left(-\frac{x^3}{6}\right) = -\frac{x^4}{3}": 2 * x * (-x ** 3 / 6) == -x ** 4 / 3,
    r"x^2 - \sin^2 x = \frac{x^4}{3} + o(x^4)": dl(x ** 2 - sin(x) ** 2, x ** 4 / 3, 4),
    r"x^2 \sin^2 x = x^4 + o(x^4)": dl(x ** 2 * sin(x) ** 2, x ** 4, 4),
    r"\frac{x^2 - \sin^2 x}{x^2 \sin^2 x} = \frac{\frac{1}{3} + o(1)}{1 + o(1)}": lim0((x ** 2 - sin(x) ** 2) / x ** 4) == R(1, 3) and lim0(x ** 2 * sin(x) ** 2 / x ** 4) == 1,
    r"\lim_{x \to 0} \left(\frac{1}{\sin^2 x} - \frac{1}{x^2}\right) = \frac{1}{3}": lim0(1 / sin(x) ** 2 - 1 / x ** 2) == R(1, 3),
    r"\sin^2 x = x^2 + o(x^2)": dl(sin(x) ** 2, x ** 2, 2),
    r"x^2 - \sin^2 x = o(x^2)": dl(x ** 2 - sin(x) ** 2, 0, 2),
    # question 3
    r"h = \frac{1}{x}": VRAI,
    "x > 0": VRAI,
    r"x = \frac{1}{h}": VRAI,
    r"\left(1 + \frac{1}{x}\right)^x = e^{x \ln(1 + 1/x)}": all(abs((1 + 1 / t) ** t - math.exp(t * math.log(1 + 1 / t))) < 1e-12 for t in (0.3, 1, 7.5, 100)),
    r"\ln(1 + h) = h - \frac{h^2}{2} + o(h^2)": dl(log(1 + h), h - h ** 2 / 2, 2, h),
    r"x \ln\left(1 + \frac{1}{x}\right) = 1 - \frac{1}{2x} + o\left(\frac{1}{x}\right)": dl(log(1 + h) / h, 1 - h / 2, 1, h),
    r"e^v = 1 + v + o(v)": dl(exp(v), 1 + v, 1, v),
    r"\begin{aligned} \left(1 + \frac{1}{x}\right)^x &= e \times e^{-\frac{1}{2x} + o(1/x)} \\ &= e - \frac{e}{2x} + o\left(\frac{1}{x}\right) \end{aligned}":
        dl(exp(log(1 + h) / h), E - E * h / 2, 1, h),
    "x = 100": VRAI,
    r"\frac{e}{200} \approx 0{,}01359": approx(math.e / 200, "0,01359"),
    "1^x = 1": True,
    r"1{,}01^{100} \approx 2{,}705": approx(1.01 ** 100, "2,705"),
    # question 4
    r"\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} + o(x^4)": dl(cos(x), 1 - x ** 2 / 2 + x ** 4 / 24, 4),
    r"e^u = 1 + u + \frac{u^2}{2} + o(u^2)": dl(exp(u), 1 + u + u ** 2 / 2, 2, u),
    r"e^{-x^2/2} = 1 - \frac{x^2}{2} + \frac{x^4}{8} + o(x^4)": dl(exp(-x ** 2 / 2), 1 - x ** 2 / 2 + x ** 4 / 8, 4),
    r"\begin{aligned} \cos x - e^{-x^2/2} &= \left(\frac{1}{24} - \frac{1}{8}\right)x^4 \\ &\qquad + o(x^4) \\ &= -\frac{x^4}{12} + o(x^4) \end{aligned}":
        R(1, 24) - R(1, 8) == R(-1, 12) and dl(cos(x) - exp(-x ** 2 / 2), -x ** 4 / 12, 4),
    r"-\frac{1}{12} \approx -0{,}0833": approx(-1 / 12, "-0,0833"),
    r"\lim_{x \to 0} \frac{\cos x - e^{-x^2/2}}{x^4} = -\frac{1}{12}": lim0((cos(x) - exp(-x ** 2 / 2)) / x ** 4) == R(-1, 12),
    # exercice 3
    r"\begin{aligned} f(x) &= \frac{e^x - 1}{x} \text{ si } x \neq 0, \quad f(0) = 1 \\ g(x) &= x\,e^{1/x} \text{ si } x \neq 0 \\ h(x) &= \cos x + \frac{x^2}{2} \end{aligned}": VRAI,
    r"h''(0) = 0": sp.diff(h_ex3, x, 2).subs(x, 0) == 0,
    r"f(x) = a + bx + cx^2 + o(x^2)": VRAI,
    "a = f(0)": VRAI,
    "f'(0) = b": VRAI,
    r"c \neq 0": VRAI,
    r"e^x - 1 = x + \frac{x^2}{2} + \frac{x^3}{6} + o(x^3)": dl(exp(x) - 1, x + x ** 2 / 2 + x ** 3 / 6, 3),
    r"f(x) = 1 + \frac{x}{2} + \frac{x^2}{6} + o(x^2)": dl(f_ex3, 1 + x / 2 + x ** 2 / 6, 2) and lim0(f_ex3) == 1,
    "f(0) = 1": lim0(f_ex3) == 1,
    r"f(x) = 1 + \frac{x}{2} + o(x)": dl(f_ex3, 1 + x / 2, 1),
    r"f'(0) = \frac{1}{2}": lim0((f_ex3 - 1) / x) == R(1, 2),
    r"y = 1 + \frac{x}{2}": lim0((f_ex3 - 1) / x) == R(1, 2) and lim0(f_ex3) == 1,
    r"f(x) - \left(1 + \frac{x}{2}\right) = \frac{x^2}{6} + o(x^2)": dl(f_ex3 - 1 - x / 2, x ** 2 / 6, 2),
    "f(x) = 1 + o(1)": dl(f_ex3, 1, 0),
    r"u = \frac{1}{x}": VRAI,
    r"g(x) = ax + b + \frac{c}{x} + o\left(\frac{1}{x}\right)": VRAI,
    r"\begin{aligned} g(x) &= x\left(1 + \frac{1}{x} + \frac{1}{2x^2} + o\left(\frac{1}{x^2}\right)\right) \\ &= x + 1 + \frac{1}{2x} + o\left(\frac{1}{x}\right) \end{aligned}":
        sp.expand(x * (1 + 1 / x + 1 / (2 * x ** 2))) == x + 1 + 1 / (2 * x)
        and sp.simplify(sp.series(exp(u) / u, u, 0, 2).removeO() - (1 / u + 1 + u / 2)) == 0,
    r"g(x) - (x + 1) = \frac{1}{2x} + o\left(\frac{1}{x}\right)": sp.simplify(sp.series(exp(u) / u - 1 / u - 1, u, 0, 2).removeO() - u / 2) == 0,
    "y = x + 1": sp.limit(g_ex3 - x - 1, x, sp.oo) == 0 and sp.limit(g_ex3 - x - 1, x, -sp.oo) == 0,
    r"g'(x) = e^{1/x}\left(1 - \frac{1}{x}\right)": sp.simplify(sp.diff(g_ex3, x) - exp(1 / x) * (1 - 1 / x)) == 0,
    "x = 1": sp.diff(g_ex3, x).subs(x, 1) == 0,
    "g(1) = e": g_ex3.subs(x, 1) == E,
    "g(x) = x + 1 + o(1)": sp.limit(g_ex3 - x - 1, x, sp.oo) == 0,
    "x = 10": VRAI,
    "x = -10": VRAI,
    "h'(0) = 0": sp.diff(h_ex3, x).subs(x, 0) == 0,
    r"h''(x) = 1 - \cos x": sp.simplify(sp.diff(h_ex3, x, 2) - (1 - cos(x))) == 0,
    r"\begin{aligned} h(x) &= 1 - \frac{x^2}{2} + \frac{x^4}{24} + \frac{x^2}{2} + o(x^4) \\ &= 1 + \frac{x^4}{24} + o(x^4) \end{aligned}":
        sp.expand(1 - x ** 2 / 2 + x ** 4 / 24 + x ** 2 / 2) == 1 + x ** 4 / 24 and dl(h_ex3, 1 + x ** 4 / 24, 4),
    r"h(x) - h(0) = \frac{x^4}{24} + o(x^4)": dl(h_ex3 - h_ex3.subs(x, 0), x ** 4 / 24, 4),
    "h(x) > h(0)": all(FIG.g_extremum(t) > FIG.g_extremum(0) for t in (-3, -1, -0.1, 0.1, 1, 3)),
    "h(0) = 1": h_ex3.subs(x, 0) == 1,
    # exercice 4
    r"n \geqslant 1": VRAI,
    r"I_n = \left]n\pi - \frac{\pi}{2}, n\pi + \frac{\pi}{2}\right[": VRAI,
    r"n\pi < x_n < n\pi + \frac{\pi}{2}": all(n * math.pi < XN[n] < n * math.pi + math.pi / 2 for n in XN),
    r"\varepsilon_n = n\pi + \frac{\pi}{2} - x_n": VRAI,
    r"\tan \varepsilon_n = \frac{1}{x_n}": all(abs(math.tan(n * math.pi + math.pi / 2 - XN[n]) - 1 / XN[n]) < 1e-9 for n in XN),
    r"\varphi'(x) = 1 + \tan^2 x - 1 = \tan^2 x": sp.simplify(sp.diff(tan(x) - x, x) - tan(x) ** 2) == 0,
    r"\varphi(n\pi) = \tan(n\pi) - n\pi = -n\pi < 0": all(tan(k * sp.pi) == 0 for k in range(1, 6)),
    r"x_1 \approx 4{,}4934": approx(x1, "4,4934"),
    "n = 1": VRAI,
    r"\varphi'(\pi) = \tan^2 \pi = 0": tan(sp.pi) ** 2 == 0,
    r"1 < \frac{x_n}{n\pi} < 1 + \frac{1}{2n}": all(1 < XN[n] / (n * math.pi) < 1 + 1 / (2 * n) for n in XN)
        and sp.simplify((a * sp.pi + sp.pi / 2) / (a * sp.pi) - (1 + 1 / (2 * a))) == 0,
    r"n\pi > 0": True,
    "n = 10": VRAI,
    r"x_{10} \approx 32{,}956": approx(XN[10], "32,956"),
    r"\frac{\pi}{2} \approx 1{,}571": approx(math.pi / 2, "1,571"),
    r"x_n = n\pi + \frac{\pi}{2} + o(1)": abs(ecart[2]) < 1e-3,
    r"\arctan(\tan x_1) \approx 1{,}352": approx(math.atan(math.tan(x1)), "1,352") and abs(math.atan(math.tan(x1)) - (x1 - math.pi)) < 1e-12,
    r"x_1 \approx 4{,}493": approx(x1, "4,493"),
    r"\varepsilon_n = \frac{\pi}{2} - (x_n - n\pi)": True,
    r"\tan\left(\frac{\pi}{2} - a\right) = \frac{1}{\tan a}": sp.simplify(tan(sp.pi / 2 - a) - 1 / tan(a)) == 0,
    r"\tan \varepsilon_n = \frac{1}{\tan(x_n - n\pi)} = \frac{1}{x_n}": all(abs(math.tan(n * math.pi + math.pi / 2 - XN[n]) - 1 / math.tan(XN[n] - n * math.pi)) < 1e-9 for n in XN),
    r"\varepsilon_n = \frac{1}{n\pi} + o\left(\frac{1}{n}\right)": abs(reste[2]) < 1e-3,
    r"\varepsilon_{10} \approx 0{,}0303": approx(eps[10], "0,0303"),
    r"\frac{1}{10\pi} \approx 0{,}0318": approx(1 / (10 * math.pi), "0,0318"),
    r"x_n = n\pi + \frac{\pi}{2} - \frac{1}{n\pi} + o\left(\frac{1}{n}\right)": abs(reste[2]) < 1e-3,
    r"\tan 1 \approx 1{,}557": approx(math.tan(1), "1,557"),
}
P.registre(REG)

# valeurs numériques écrites sans relation (non inventoriées par le registre)
for texte, juste in (
    ("Pour $x = 0{,}1$, la calculatrice donne $0{,}16658$", approx((0.1 - math.sin(0.1)) / 0.001, "0,16658")),
    ("Pour $x = 0{,}1$, l’expression vaut environ $0{,}3340$", approx(1 / math.sin(0.1) ** 2 - 100, "0,3340")),
    ("l’écart vaut environ $0{,}01347$", approx(math.e - 1.01 ** 100, "0,01347")),
    ("la calculatrice donne environ $-0{,}0831$", approx(float((mp.cos(mp.mpf("0.1")) - mp.exp(mp.mpf("-0.005"))) / mp.mpf("0.0001")), "-0,0831")),
    ("L’écart, environ $5 \\times 10^{-5}$", round((1.0955 - math.sqrt(1.2)) * 1e5) == 5),
    ("l’écart vaut environ $0{,}05$ en $x = 10$ et $-0{,}05$ en $x = -10$", approx(10 * math.exp(0.1) - 11, "0,05") and approx(-10 * math.exp(-0.1) + 9, "-0,05")),
    ("le quotient vaut environ $1{,}049$", approx(XN[10] / (10 * math.pi), "1,049")),
    ("Le rapport, environ $0{,}95$", approx(eps[10] * 10 * math.pi, "0,95")),
):
    P.ecrit(texte)
    ok(juste, f"valeur fausse : {texte}")

# phrases qui portent le raisonnement
for frag in ("Comme $\\sin x$ commence par $x$, le développement de $e^x$ à l’ordre $2$ suffit", "les termes en $x$ s’annulent",
             "On ne soustrait pas des équivalents", "c’est justement la forme indéterminée $1^\\infty$", "il faut d’abord mettre $e$ en facteur",
             "Le terme $u^2 = \\frac{x^4}{4} + o(x^4)$ est négligeable devant $x^3$", "L’inverse de $1 - u$ est $1 + u + \\ldots$ : le signe change",
             "la courbe est au-dessus de sa tangente près de $0$", "elle est positive en $+\\infty$ et négative en $-\\infty$",
             "de degré pair et de coefficient positif, donne un minimum", "mais en ce seul point", "$x_n - n\\pi = \\arctan x_n$",
             "il faut d’abord retrancher $n\\pi$", "C’est la question 3 qui justifie ce remplacement", "par valeurs inférieures"):
    P.ecrit(frag)
ok(all(FIG.q_puiss(t) < math.e for t in (1, 2, 5, 20, 1000)), "ex2 : (1 + 1/x)^x < e (par valeurs inférieures)")

# ---------------------------------------------------------------- 2. figures
F = FIG.FIGURES
noms = list(F)
ok(len(noms) == 20, "20 figures")

# fonctions des figures = fonctions de la page
t = sp.symbols("t")
for fn, expr in ((FIG.f_produit, exp(t) * sin(t)), (FIG.f_racine, sqrt(1 + 2 * t)), (FIG.f_expcos, exp(cos(t))),
                 (FIG.p_produit, t + t ** 2 + t ** 3 / 3), (FIG.p_racine, 1 + t - t ** 2 / 2 + t ** 3 / 2), (FIG.p_tan, t + t ** 3 / 3),
                 (FIG.p_expcos, E * (1 - t ** 2 / 2 + t ** 4 / 6)), (FIG.q_sin, (t - sin(t)) / t ** 3), (FIG.q_inv, 1 / sin(t) ** 2 - 1 / t ** 2),
                 (FIG.q_puiss, (1 + 1 / t) ** t), (FIG.q_cos, (cos(t) - exp(-t ** 2 / 2)) / t ** 4), (FIG.g_tangente, (exp(t) - 1) / t),
                 (FIG.g_asymptote, t * exp(1 / t)), (FIG.g_extremum, cos(t) + t ** 2 / 2)):
    ok(all(abs(fn(s) - float(expr.subs(t, s))) < 1e-9 * (1 + abs(fn(s))) for s in (0.3, 0.45, 1.1, 2.7)), f"figures : {fn.__name__}")
ok(FIG.g_tangente(0) == 1, "figures : f(0) = 1")

FONC = "otNavy, line width=1.4pt"
POLY = "otOrange!85!black, line width=1.3pt, dash pattern=on 5pt off 2.5pt"
OR = "otOrange!85!black, line width={}pt"


def courbes(code):
    return [(s, [(float(p), float(q)) for p, q in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", c)])
            for s, c in re.findall(r"\\addplot\[(.*?)\] coordinates \{(.*?)\};", code)]


def sur(pts, fn):
    """Chaque point (arrondi à 5 décimales) est sur la courbe de fn, à la pente près."""
    for p, q in pts:
        pente = abs(fn(p + 1e-6) - fn(p - 1e-6)) / 2e-6
        if abs(q - fn(p)) > 2e-5 + 6e-6 * pente:
            return False
    return len(pts) > 1


ATTENDU = {
    0: {OR.format(1.1): lambda s: 1 + s, "otGreenDark, line width=1.1pt": lambda s: 1 + s + s ** 2 / 2,
        "otRed, line width=1.1pt": lambda s: 1 + s + s ** 2 / 2 + s ** 3 / 6, FONC: math.exp},
    1: {POLY: FIG.p_produit, FONC: FIG.f_produit},
    2: {POLY: FIG.p_racine, FONC: lambda s: math.sqrt(max(1 + 2 * s, 0))},
    3: {POLY: FIG.p_tan, FONC: math.tan},
    4: {POLY: FIG.p_expcos, FONC: FIG.f_expcos},
    5: {OR.format(1.3): lambda s: s, FONC: math.sin},
    6: {FONC: FIG.q_sin}, 7: {FONC: FIG.q_inv},
    8: {POLY: lambda s: math.e - math.e / (2 * s), FONC: FIG.q_puiss},
    9: {FONC: FIG.q_cos},
    11: {OR.format(1.2): lambda s: 1 + s / 2, FONC: FIG.g_tangente},
    12: {OR.format(1.2): lambda s: s + 1, FONC: FIG.g_asymptote},
    13: {POLY: lambda s: 1 + s ** 4 / 24, FONC: FIG.g_extremum},
    14: {FONC: math.tan, OR.format(1.2): lambda s: s},
    15: {FONC: lambda s: math.tan(s) - s},
    18: {POLY: lambda s: 1 / (s * math.pi)},
}
for i, attendu in ATTENDU.items():
    cs = courbes(F[noms[i]])
    ok(cs and all(s in attendu for s, _ in cs), f"{noms[i]} : courbe inattendue {[s for s, _ in cs if s not in attendu]}")
    ok({s for s, _ in cs} == set(attendu), f"{noms[i]} : courbe manquante")
    for s, pts in cs:
        if s in attendu:
            ok(sur(pts, attendu[s]), f"{noms[i]} : la courbe « {s} » n’est pas celle de sa fonction")


def point(code, p, q, coul):
    return rf"\fill[{coul}] (axis cs:{p:.4f},{q:.4f})" in code


# exercice 1 : point (0, e) ; exercice 2 : limites (rond vide, droite, valeur écrite)
ok(point(F[noms[4]], 0, math.e, "otRed"), "figure 5 : le point (0, e)")
for i, lim, ecrit in ((6, 1 / 6, r"$\frac{1}{6}$"), (7, 1 / 3, r"$\frac{1}{3}$"), (9, -1 / 12, r"$-\frac{1}{12}$")):
    code = F[noms[i]]
    ok(rf"(axis cs:0.0000,{lim:.4f}) circle (2.4pt)" in code and re.search(rf"\\draw\[asymptote\] \(axis cs:-?[\d.]+,{lim:.4f}\) -- \(axis cs:-?[\d.]+,{lim:.4f}\)", code)
       and "{" + ecrit + "}" in code, f"figure {i + 1} : la limite {ecrit}")
    ok(abs(FIG.q_sin(1e-3) - 1 / 6) < 1e-6 and abs(FIG.q_inv(1e-3) - 1 / 3) < 1e-6 and abs(FIG.q_cos(1e-3) + 1 / 12) < 1e-6, "figures : les fonctions tendent vers leurs limites")
ok(re.search(rf"\\draw\[asymptote\] \(axis cs:[\d.]+,{math.e:.4f}\)", F[noms[8]]) and point(F[noms[8]], 1, 2, "otNavy"), "figure 9 : droite y = e et point (1, 2)")
# exercice 3
ok(point(F[noms[11]], 0, 1, "otRed"), "figure 12 : point de tangence (0, 1)")
ok(point(F[noms[12]], 1, math.e, "otRed"), "figure 13 : minimum (1, e)")
ok(point(F[noms[13]], 0, 1, "otRed") and r"\draw[guide] (axis cs:-2.6000,1.0000) -- (axis cs:2.6000,1.0000)" in F[noms[13]], "figure 14 : minimum (0, 1) et droite y = 1")
# exercice 4
rouges = re.findall(r"\\fill\[otRed\] \(axis cs:([\d.]+),([\d.]+)\)", F[noms[14]])
ok([(float(p), float(q)) for p, q in rouges] == [(round(XN[n], 4), round(XN[n], 4)) for n in (1, 2, 3)], "figure 15 : les points x₁, x₂, x₃ sur la droite y = x")
ok(all(f"$x_{n}$" in F[noms[14]] for n in (1, 2, 3)), "figure 15 : noms x₁, x₂, x₃")
ok(point(F[noms[15]], XN[1], 0, "otRed"), "figure 16 : x₁ sur l’axe")
for i, valeur in ((16, lambda n: XN[n] / (n * math.pi)), (17, lambda n: XN[n] - n * math.pi), (18, lambda n: n * math.pi + math.pi / 2 - XN[n])):
    bleus = [(float(p), float(q)) for p, q in re.findall(r"\\fill\[otNavy\] \(axis cs:([\d.]+),(-?[\d.]+)\)", F[noms[i]])]
    ok(bleus == [(float(n), round(valeur(n), 4)) for n in FIG.N_SUITE], f"figure {i + 1} : les points de la suite")
for i, y in ((16, 1), (17, math.pi / 2)):
    ok(re.search(rf"\\draw\[asymptote\] \(axis cs:[\d.]+,{y:.4f}\)", F[noms[i]]) is not None, f"figure {i + 1} : la droite limite")

# ---------------------------------------------------------------- 3. textes des images, forme, FAQ
P.textes_images(
    ["1 + x + x²/2 + x³/6", "x + x² + x³/3", "1 + x − x²/2 + x³/2", "s’écarte au-delà de x = 0,5", "x + x³/3", "e(1 − x²/2 + x⁴/6)",
     "maximum e ≈ 2,72", "la hauteur 1/6", "la hauteur 1/3", "elle part de 2", "y = e ≈ 2,718", "e − e/(2x)", "la hauteur −1/12",
     "y = 1 + x/2", "y = x + 1", "g(1) = e", "1 + x⁴/24", "h(0) = 1", "φ(π) = −π", "x₁ ≈ 4,493",
     "1,43 ; 1,23 ; 1,16 ; 1,12", "1,05 pour n = 10", "1,352 ; 1,442 ; 1,479", "1,540 pour n = 10", "π/2 ≈ 1,571",
     "0,219 pour n = 1 puis 0,129, 0,091", "0,030 pour n = 10"],
    enonces={0: r"sin|tan|cos|√|x³/3|ordre", 5: r"1/6|limite|tend|x³", 10: r"x \+ 1|1 \+ x/2|au-dessus|au-dessous|minimum",
             14: r"∼|1/\(nπ\)|4,4|7,7|10,9|tend|équivalent|≈"},
)
ok(all(approx(XN[n] / (n * math.pi), s) for n, s in ((1, "1,43"), (2, "1,23"), (3, "1,16"), (4, "1,12"), (10, "1,05"))), "textes des images : xₙ/(nπ)")
ok(all(approx(XN[n] - n * math.pi, s) for n, s in ((1, "1,352"), (2, "1,442"), (3, "1,479"), (10, "1,540"))), "textes des images : xₙ − nπ")
ok(all(approx(n * math.pi + math.pi / 2 - XN[n], s) for n, s in ((1, "0,219"), (2, "0,129"), (3, "0,091"), (10, "0,030"))), "textes des images : εₙ")
ok(approx(math.exp(1), "2,72") and FIG.q_puiss(1) == 2 and approx(x1, "4,493"), "textes des images : e, départ en 2, x₁")
ok(abs(FIG.p_racine(0.5) - math.sqrt(2)) < 0.03 < abs(FIG.p_racine(1) - math.sqrt(3)), "texte de l’image 3 : le polynôme s’écarte au-delà de 0,5")

P.forme(questions=(4, 4, 3, 4), nb_liens=3,
        retours=["formulaires/developpements-limites", "formulaires/equivalents-usuels", "formulaires/limites"],
        commandes=("begin", "end", "qquad", "lim", "to", "sum", "varepsilon", "varphi", "arctan", "tan", "sin", "cos", "alpha", "quad", "neq",
                   "geqslant", "pi", "ldots", "pm", "cdot"))

P.faq(
    [("eˣ cos x = (1 + x + x²/2)(1 − x²/2) + o(x²) = 1 + x + o(x²)",
      dl(exp(x) * cos(x), 1 + x, 2) and dl(sp.expand((1 + x + x ** 2 / 2) * (1 - x ** 2 / 2)), 1 + x, 2)),
     ("x²/2 − x²/2 = 0", True),
     ("eˣ − 1 − x = x²/2 + o(x²), donc (eˣ − 1 − x)/x² = 1/2 + o(1) tend vers 1/2", dl(exp(x) - 1 - x, x ** 2 / 2, 2) and lim0((exp(x) - 1 - x) / x ** 2) == R(1, 2)),
     ("ln(1 + x) − x = o(x)", dl(log(1 + x) - x, 0, 1)),
     ("ln(1 + x) − x = −x²/2 + o(x²), et la limite vaut −1/2", dl(log(1 + x) - x, -x ** 2 / 2, 2) and lim0((log(1 + x) - x) / x ** 2) == R(-1, 2)),
     ("√(x² + x) = x√(1 + 1/x) = x + 1/2 − 1/(8x) + o(1/x)", sp.simplify(sp.series(sqrt(1 + u) / u, u, 0, 2).removeO() - (1 / u + R(1, 2) - u / 8)) == 0),
     ("la droite y = x + 1/2 est asymptote, et la courbe est au-dessous", all(math.sqrt(s * s + s) < s + 0.5 for s in (1, 10, 1000))),
     ("ln(1 + x) = x − x²/2 + o(x²)", dl(log(1 + x), x - x ** 2 / 2, 2)),
     ("sin x = x + o(x²), donc e^(sin x) = 1 + x + x²/2 + o(x²)", dl(sin(x), x, 2) and dl(exp(sin(x)), 1 + x + x ** 2 / 2, 2))],
    deja=[r"e^x \cos x", r"e^x - 1 - x", r"\ln(1 + x) - x", r"\sqrt{x^2 + x}", r"e^{\sin x}"],
)
P.fin()
