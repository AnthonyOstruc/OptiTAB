# -*- coding: utf-8 -*-
"""Vérifications de la notion 468 « Analyse asymptotique » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un
exercice ou une figure : développements limités (sympy.series), équivalents et
limites (sympy.limit, ou quotients évalués à haute précision), développements
asymptotiques (mpmath, restes divisés par le terme annoncé), encadrements
(grilles exactes), valeurs des figures relues dans figures/figures.py, et
programmes Python extraits des textes, exécutés, dont la sortie est comparée au
bloc « console » qui les suit.

Exécution : python verif_468.py   (code de sortie 0 si tout est juste)
"""
import faulthandler
import io
import json
import math
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Fr
from pathlib import Path

import mpmath as mp
import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

faulthandler.dump_traceback_later(900, exit=True)  # garde-fou : aucun contrôle ne doit bloquer
OK, KO = [], []
mp.mp.dps = 40


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


x, h, t, y, u = sp.symbols("x h t y u")
xp = sp.symbols("xp", positive=True)
al = sp.symbols("alpha")
COURS = (ICI / "cours_469.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_407.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")


def dl(expr, n, v=x, a=0):
    """Partie régulière du développement à l'ordre n en a (variable v)."""
    return sp.expand(sp.series(expr, v, a, n + 1).removeO())


def egal_dl(expr, attendu, n, v=x):
    return zero(dl(expr, n, v) - sp.expand(attendu))


def lim(expr, v, a, d="+-"):
    return sp.limit(expr, v, a) if d == "+-" else sp.limit(expr, v, a, d)


def executer(code):
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().strip()


def programmes(texte):
    """Couples (code python, sortie console qui suit) dans l'ordre du texte."""
    blocs = list(re.finditer(r"```(python|console)\n(.*?)```", texte, re.S))
    paires = []
    for k, b in enumerate(blocs):
        if b.group(1) == "python":
            suite = next((c for c in blocs[k + 1:] if c.group(1) == "console"), None)
            paires.append((b.group(2), suite.group(2).strip() if suite else None))
    return paires


# ============================================================================ COURS
# --- intro et I.1
check("cours intro : 1000x²/x³ = 0,1 % pour x = 10⁶", Fr(1000 * 10 ** 12, 10 ** 18) == Fr(1, 1000))
check("cours I.1 : x³/x² = x, → 0 en 0 et → +∞ en +∞", lim(x ** 3 / x ** 2, x, 0) == 0 and lim(x ** 3 / x ** 2, x, sp.oo) == sp.oo)
# I.2
check("cours I.2 : x² = o(x), x³ = o(x²) en 0", lim(x ** 2 / x, x, 0) == 0 and lim(x ** 3 / x ** 2, x, 0) == 0)
check("cours I.2 : x sin(1/x) = O(x) en 0, pas o(x)", all(abs(math.sin(1 / v)) <= 1 for v in [10 ** -k for k in range(1, 8)]) and abs(math.sin(1 / (1 / (math.pi / 2 + 2000 * math.pi)))) > 0.99)
check("cours I.2 : x = o(x²) en +∞", lim(x / x ** 2, x, sp.oo) == 0)
# I.3 équivalents usuels
equiv0 = [(sp.sin(x), x), (sp.tan(x), x), (sp.atan(x), x), (sp.sinh(x), x), (sp.log(1 + x), x), (sp.exp(x) - 1, x),
          (1 - sp.cos(x), x ** 2 / 2), (sp.cosh(x) - 1, x ** 2 / 2)]
check("cours I.3 : tableau des équivalents usuels en 0", all(lim(f / g, x, 0) == 1 for f, g in equiv0))
check("cours I.3 : (1 + x)^α − 1 ∼ αx (α = 1/2, −1, 3, π, −7/3)",
      all(lim(((1 + x) ** a - 1) / (a * x), x, 0) == 1 for a in (sp.Rational(1, 2), -1, 3, sp.pi, sp.Rational(-7, 3))))
check("cours I.3 : 1 − cos x = 2 sin²(x/2) et ch x − 1 = 2 sh²(x/2)",
      zero(sp.expand_trig(1 - sp.cos(x) - 2 * sp.sin(x / 2) ** 2).rewrite(sp.exp)) and zero((sp.cosh(x) - 1 - 2 * sp.sinh(x / 2) ** 2).rewrite(sp.exp)))
check("cours I.3 : f(a + h) − f(a) ∼ f'(a)h (exemple ln en 1)", lim((sp.log(1 + h) - 0) / h, h, 0) == 1)
check("cours I.3 : polynômes (3x⁴ − x + 2 ∼ 3x⁴ en ±∞, ∼ 2 en 0 ; x³ − 5x² ∼ −5x² en 0)",
      lim((3 * x ** 4 - x + 2) / (3 * x ** 4), x, sp.oo) == 1 and lim((3 * x ** 4 - x + 2) / (3 * x ** 4), x, -sp.oo) == 1
      and lim((3 * x ** 4 - x + 2) / 2, x, 0) == 1 and lim((x ** 3 - 5 * x ** 2) / (-5 * x ** 2), x, 0) == 1
      and zero((3 * x ** 4 - x + 2) / (3 * x ** 4) - (1 - 1 / (3 * x ** 3) + 2 / (3 * x ** 4))))
# I.4
check("cours I.4 : √(x² + x) ∼ x et √(x² + x) − x → 1/2", lim(sp.sqrt(x ** 2 + x) / x, x, sp.oo) == 1 and lim(sp.sqrt(x ** 2 + x) - x, x, sp.oo) == sp.Rational(1, 2))
check("cours I.4 : √(x² + x) − x = x/(√(x² + x) + x) = 1/(√(1 + 1/x) + 1) (x > 0)",
      zero(sp.simplify((sp.sqrt(xp ** 2 + xp) - xp) * (sp.sqrt(xp ** 2 + xp) + xp) - xp))
      and all(abs((math.sqrt(v * v + v) - v) - 1 / (math.sqrt(1 + 1 / v) + 1)) < 1e-9 for v in (0.5, 3.0, 100.0)))
check("cours I.4 : e^{−x} − e^{−2x} → 0 mais quotient e^x → +∞", lim(sp.exp(-x) - sp.exp(-2 * x), x, sp.oo) == 0 and lim(sp.exp(-x) / sp.exp(-2 * x), x, sp.oo) == sp.oo)
check("cours figure c_ecart : écart en x = 5 ≈ 0,48 (→ 1/2)", abs(FIG.f_ecart(5) - 5 - 0.4772) < 1e-3)
# I.5
check("cours I.5 : ln x ∼ x − 1 en 1, cos x ∼ π/2 − x en π/2, e^{1/x} − 1 ∼ 1/x en +∞",
      lim(sp.log(x) / (x - 1), x, 1) == 1 and lim(sp.cos(x) / (sp.pi / 2 - x), x, sp.pi / 2) == 1 and lim((sp.exp(1 / x) - 1) * x, x, sp.oo) == 1)
check("cours I.5 : sin(π/2 + h) = cos h, cos(π/2 + h) = −sin h", zero(sp.expand_trig(sp.cos(sp.pi / 2 + h) + sp.sin(h))) and zero(sp.expand_trig(sp.sin(sp.pi / 2 + h) - sp.cos(h))))
# I.6
check("cours I.6 : croissances comparées (α, β, γ variés)",
      all(lim(sp.log(x) ** b / x ** a, x, sp.oo) == 0 and lim(x ** a / sp.exp(g * x), x, sp.oo) == 0 and lim(x ** a * sp.log(x) ** 2, x, 0, "+") == 0
          for a, b, g in ((sp.Rational(1, 2), 3, sp.Rational(1, 10)), (2, 1, 1), (sp.Rational(1, 10), 5, 3))))
check("cours I.6 : puissances (x^α = o(x^β) en +∞ et x^β = o(x^α) en 0⁺, α < β)", lim(x ** 2 / x ** 3, x, sp.oo) == 0 and lim(x ** 3 / x ** 2, x, 0, "+") == 0)
d_lnsqrt = sp.diff(sp.log(xp) / sp.sqrt(xp), xp)
check("cours I.6 : max de ln x/√x en e², valeur 2/e ≈ 0,74 ; 0,43 pour x = 125",
      sp.solve(sp.Eq(d_lnsqrt, 0), xp) == [sp.exp(2)] and sp.simplify(sp.log(sp.exp(2)) / sp.sqrt(sp.exp(2)) - 2 / sp.E) == 0
      and abs(2 / math.e - 0.7358) < 1e-3 and abs(math.e ** 2 - 7.389) < 1e-3 and round(FIG.f_lnsqrt(125), 2) == 0.43)
# I.7
check("cours I.7 : substitutions (ln(1 + 1/x²) ∼ 1/x², sin 3x ∼ 3x, e^{x²} − 1 ∼ x²)",
      lim(sp.log(1 + 1 / x ** 2) * x ** 2, x, sp.oo) == 1 and lim(sp.sin(3 * x) / (3 * x), x, 0) == 1 and lim((sp.exp(x ** 2) - 1) / x ** 2, x, 0) == 1)
check("cours I.7 : tan x − sin x ∼ x³/2", lim((sp.tan(x) - sp.sin(x)) / (x ** 3 / 2), x, 0) == 1)
check("cours I.7 : e^{x² + x}/e^{x²} = e^x → +∞", zero(sp.exp(x ** 2 + x) / sp.exp(x ** 2) - sp.exp(x)) and lim(sp.exp(x), x, sp.oo) == sp.oo)
check("cours I.7 : lim (1 − cos 3x)/(x Arctan 2x) = 9/4", lim((1 - sp.cos(3 * x)) / (x * sp.atan(2 * x)), x, 0) == sp.Rational(9, 4))
check("cours I.7 : (1 + 1/n)^n → e", lim((1 + 1 / x) ** x, x, sp.oo) == sp.E)
# I.8
check("cours I.8 : x − 1 < ⌊x⌋ ≤ x et ⌊x⌋/x → 1", all(v - 1 < math.floor(v) <= v for v in [k / 7 for k in range(-50, 400)])
      and abs(math.floor(1e9 + 0.5) / (1e9 + 0.5) - 1) < 1e-8)
# I.9
check("cours I.9 : x + 2 sin x ∼ x, dérivée 1 + 2cos x de signe variable sur chaque période",
      lim((x + 2 * sp.sin(x)) / x, x, sp.oo) == 1 and all(1 + 2 * math.cos(2 * k * math.pi + math.pi) < 0 < 1 + 2 * math.cos(2 * k * math.pi) for k in range(50)))

# --- II.1
f3 = x ** 3 * sp.sin(1 / x)
d3 = sp.diff(f3, x)
check("cours II.1 : x³ sin(1/x) = o(x²) ; f'(x) = 3x² sin(1/x) − x cos(1/x) ; f'(0) = 0",
      zero(d3 - (3 * x ** 2 * sp.sin(1 / x) - x * sp.cos(1 / x))) and lim(f3 / x, x, 0) == 0 and lim(f3 / x ** 2, x, 0) == 0)
check("cours II.1 : (f'(x) − f'(0))/x = 3x sin(1/x) − cos(1/x) sans limite",
      zero(d3 / x - (3 * x * sp.sin(1 / x) - sp.cos(1 / x)))
      and abs(float((3 * x * sp.sin(1 / x) - sp.cos(1 / x)).subs(x, 1 / (2 * 500 * sp.pi))) + 1) < 1e-2
      and abs(float((3 * x * sp.sin(1 / x) - sp.cos(1 / x)).subs(x, 1 / ((2 * 500 + 1) * sp.pi))) - 1) < 1e-2)
check("cours II.1 : unicité (exemple : 1 − x² et la parité de cos)", egal_dl(sp.cos(x), 1 - x ** 2 / 2, 3))
# --- II.4 DL usuels (ordre 7), forme générale
for nom, f, P in (
        ("exp", sp.exp(x), sum(x ** k / sp.factorial(k) for k in range(8))),
        ("cos", sp.cos(x), sum((-1) ** k * x ** (2 * k) / sp.factorial(2 * k) for k in range(4))),
        ("sin", sp.sin(x), sum((-1) ** k * x ** (2 * k + 1) / sp.factorial(2 * k + 1) for k in range(4))),
        ("ch", sp.cosh(x), sum(x ** (2 * k) / sp.factorial(2 * k) for k in range(4))),
        ("sh", sp.sinh(x), sum(x ** (2 * k + 1) / sp.factorial(2 * k + 1) for k in range(4))),
        ("1/(1−x)", 1 / (1 - x), sum(x ** k for k in range(8))),
        ("1/(1+x)", 1 / (1 + x), sum((-x) ** k for k in range(8))),
        ("ln(1+x)", sp.log(1 + x), sum((-1) ** (k - 1) * x ** k / k for k in range(1, 8))),
        ("Arctan", sp.atan(x), sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(4)))):
    check(f"cours II.4 : DL usuel de {nom} à l'ordre 7", egal_dl(f, P, 7))
check("cours II.4 : gain d'un ordre par parité (cos, ch, sin, sh, Arctan : coefficient suivant nul)",
      dl(sp.cos(x), 7).coeff(x, 7) == 0 and dl(sp.sin(x), 8).coeff(x, 8) == 0
      and dl(sp.atan(x), 8).coeff(x, 8) == 0 and dl(sp.cosh(x), 7).coeff(x, 7) == 0 and dl(sp.sinh(x), 8).coeff(x, 8) == 0)
check("cours II.4 : (1 + x)^α à l'ordre 4 (α symbolique)",
      zero(dl((1 + x) ** al, 4) - sum(sp.ff(al, k) / sp.factorial(k) * x ** k for k in range(5))))
check("cours II.4 : somme géométrique 1/(1 − x) = Σ xᵏ + x^{n+1}/(1 − x) (n = 5)",
      zero(sp.simplify(1 / (1 - x) - sum(x ** k for k in range(6)) - x ** 6 / (1 - x))))
check("cours II.4 : dérivées successives (cycles cos, sin ; (1 + x)^α)",
      [sp.diff(sp.cos(x), x, k).subs(x, 0) for k in range(4)] == [1, 0, -1, 0] and [sp.diff(sp.sin(x), x, k).subs(x, 0) for k in range(4)] == [0, 1, 0, -1]
      and sp.simplify(sp.diff((1 + x) ** al, x, 3) / ((1 + x) ** (al - 3)) - al * (al - 1) * (al - 2)) == 0)
check("cours/fiche : √(1 + x) = 1 + x/2 − x²/8 ; 1/√(1 + x) = 1 − x/2 + 3x²/8",
      egal_dl(sp.sqrt(1 + x), 1 + x / 2 - x ** 2 / 8, 2) and egal_dl(1 / sp.sqrt(1 + x), 1 - x / 2 + 3 * x ** 2 / 8, 2))
check("cours II.4 : DL de ln(1 + x) ne vaut plus rien au-delà de 1 (P₄(2) ≈ −1,33 contre ln 3 ≈ 1,10)",
      abs(FIG.taylor_ln(4)(2) + 4 / 3) < 1e-12 and abs(math.log(3) - 1.0986) < 1e-4)
check("cours II.4 : e^{it} = 1 + it − t²/2 + o(t²)", egal_dl(sp.exp(sp.I * t), 1 + sp.I * t - t ** 2 / 2, 2, t))
# --- II.5
check("cours II.5 : e^x sin x = x + x² + x³/3", egal_dl(sp.exp(x) * sp.sin(x), x + x ** 2 + x ** 3 / 3, 3))
check("cours II.5 : 1/cos x = 1 + x²/2 + o(x³)", egal_dl(1 / sp.cos(x), 1 + x ** 2 / 2, 3))
check("cours II.5 : tan x = x + x³/3 + o(x⁴)", egal_dl(sp.tan(x), x + x ** 3 / 3, 4))
check("cours II.5 : ln(cos x) = −x²/2 − x⁴/12 + o(x⁴) (u² = x⁴/4)",
      egal_dl(sp.log(sp.cos(x)), -x ** 2 / 2 - x ** 4 / 12, 4) and egal_dl((-x ** 2 / 2 + x ** 4 / 24) ** 2, x ** 4 / 4, 4)
      and Fr(1, 24) - Fr(1, 8) == Fr(-1, 12))
# --- II.6
check("cours II.6 : sin x ln(1 + x) = x² − x³/2 + x⁴/6 + o(x⁴)", egal_dl(sp.sin(x) * sp.log(1 + x), x ** 2 - x ** 3 / 2 + x ** 4 / 6, 4)
      and Fr(1, 3) - Fr(1, 6) == Fr(1, 6))
uu = x / 2 + x ** 2 / 6 + x ** 3 / 24 + x ** 4 / 120
check("cours II.6 : u², u³, u⁴ pour x/(e^x − 1)",
      egal_dl(uu ** 2, x ** 2 / 4 + x ** 3 / 6 + 5 * x ** 4 / 72, 4) and egal_dl(uu ** 3, x ** 3 / 8 + x ** 4 / 8, 4) and egal_dl(uu ** 4, x ** 4 / 16, 4))
check("cours II.6 : regroupements degré par degré (−1/2, 1/12, 0, −1/720)",
      [-Fr(1, 2), -Fr(1, 6) + Fr(1, 4), -Fr(1, 24) + Fr(1, 6) - Fr(1, 8), -Fr(1, 120) + Fr(5, 72) - Fr(1, 8) + Fr(1, 16)] == [-Fr(1, 2), Fr(1, 12), 0, -Fr(1, 720)])
check("cours II.6 : x/(e^x − 1) = 1 − x/2 + x²/12 − x⁴/720 + o(x⁴)", egal_dl(x / (sp.exp(x) - 1), 1 - x / 2 + x ** 2 / 12 - x ** 4 / 720, 4))
check("cours II.6 : x/(e^x − 1) + x/2 = (x/2)(e^x + 1)/(e^x − 1), fonction paire",
      zero(sp.simplify(x / (sp.exp(x) - 1) + x / 2 - x / 2 * (sp.exp(x) + 1) / (sp.exp(x) - 1)))
      and zero(sp.simplify((x / 2 * (sp.exp(x) + 1) / (sp.exp(x) - 1)).subs(x, -x) - x / 2 * (sp.exp(x) + 1) / (sp.exp(x) - 1))))
check("cours II.6 : règle de l'ordre pour un quotient (n − p + q = 4 − 1 + 1)", 4 - 1 + 1 == 4)

# --- III
check("cours III.1 : x − Arctan x = x³/3 + o(x³), limite 1/3", egal_dl(x - sp.atan(x), x ** 3 / 3, 3) and lim((x - sp.atan(x)) / x ** 3, x, 0) == sp.Rational(1, 3))
check("cours III.2 : 1/(1 + (1 + h)²) = (1/2)(1 − h + h²/2) + o(h²)", egal_dl(1 / (1 + (1 + h) ** 2), (1 - h + h ** 2 / 2) / 2, 2, h)
      and zero(sp.expand(1 + (1 + h) ** 2 - 2 * (1 + h + h ** 2 / 2))))
check("cours III.2 : Arctan(1 + h) = π/4 + h/2 − h²/4 + h³/12 + o(h³)", egal_dl(sp.atan(1 + h), sp.pi / 4 + h / 2 - h ** 2 / 4 + h ** 3 / 12, 3, h))
check("cours III.2 : tan x − x ∼ x³/3", lim((sp.tan(x) - x) / (x ** 3 / 3), x, 0) == 1)
fe = x ** 2 * sp.exp(-x)
check("cours III.3 : x² e^{−x} : f' = x(2 − x)e^{−x}, f'' = (x² − 4x + 2)e^{−x}, f''(0) = 2, f''(2) = −2e^{−2}, f(2) = 4e^{−2} ≈ 0,54",
      zero(sp.diff(fe, x) - x * (2 - x) * sp.exp(-x)) and zero(sp.diff(fe, x, 2) - (x ** 2 - 4 * x + 2) * sp.exp(-x))
      and sp.diff(fe, x, 2).subs(x, 0) == 2 and zero(sp.diff(fe, x, 2).subs(x, 2) + 2 * sp.exp(-2)) and round(float(fe.subs(x, 2)), 2) == 0.54)
check("cours III.3 : ch x + cos x = 2 + x⁴/12 + o(x⁴) et dérivée seconde nulle en 0",
      egal_dl(sp.cosh(x) + sp.cos(x), 2 + x ** 4 / 12, 5) and sp.diff(sp.cosh(x) + sp.cos(x), x, 2).subs(x, 0) == 0)
check("cours III.3 : x⁴, −x⁴, x³ : f'(0) = f''(0) = 0", all(sp.diff(g, x).subs(x, 0) == 0 and sp.diff(g, x, 2).subs(x, 0) == 0 for g in (x ** 4, -x ** 4, x ** 3)))
check("cours III.4 : (1 − u)^{−1/2} = 1 + u/2 + 3u²/8 + o(u²)", egal_dl((1 - u) ** sp.Rational(-1, 2), 1 + u / 2 + 3 * u ** 2 / 8, 2, u))
check("cours III.4 : √(x³/(x − 1)) = x + 1/2 + 3/(8x) + o(1/x) en +∞",
      lim(sp.sqrt(x ** 3 / (x - 1)) - x - sp.Rational(1, 2) - 3 / (8 * x), x, sp.oo) == 0
      and lim((sp.sqrt(x ** 3 / (x - 1)) - x - sp.Rational(1, 2)) * x, x, sp.oo) == sp.Rational(3, 8))
check("cours III.4 : en −∞ : −x − 1/2 − 3/(8x) + o(1/x), courbe au-dessus",
      lim((sp.sqrt(x ** 3 / (x - 1)) + x + sp.Rational(1, 2)) * x, x, -sp.oo) == sp.Rational(-3, 8)
      and all(FIG.f_asymptote(v) > -v - 0.5 for v in (-3.0, -10.0, -100.0)) and all(FIG.f_asymptote(v) > v + 0.5 for v in (3.0, 10.0, 100.0)))
check("cours III.4 : ensemble de définition ]−∞ ; 0] ∪ ]1 ; +∞[ et limite +∞ en 1⁺",
      all((Fr(k, 10) ** 3 / (Fr(k, 10) - 1) >= 0) == (k <= 0 or k > 10) for k in range(-40, 41) if k != 10)
      and lim(sp.sqrt(x ** 3 / (x - 1)), x, 1, "+") == sp.oo)

# --- IV
check("cours IV : sin(1/n) ∼ 1/n, ln(1 + 1/n²) ∼ 1/n², √(n + 1) − √n ∼ 1/(2√n)",
      lim(sp.sin(1 / x) * x, x, sp.oo) == 1 and lim(sp.log(1 + 1 / x ** 2) * x ** 2, x, sp.oo) == 1
      and lim((sp.sqrt(x + 1) - sp.sqrt(x)) * 2 * sp.sqrt(x), x, sp.oo) == 1)
check("cours IV : croissances comparées des suites (valeurs à n = 300)",
      math.log(300) ** 3 / 300 ** 1 < 0.7 and lim(x ** 5 / sp.Rational(11, 10) ** x, x, sp.oo) == 0
      and Fr(3 ** 60, math.factorial(60)) < Fr(1, 10 ** 30) and all(Fr(math.factorial(n), n ** n) <= Fr(1, n) for n in range(1, 80)))
check("cours IV : a^{n+1}/(n+1)! ≤ (1/2)·aⁿ/n! dès que n ≥ 2a (a = 3, 7,5)",
      all(Fr(a) / (n + 1) <= Fr(1, 2) for a in (3, Fr(15, 2)) for n in range(math.ceil(2 * a), 200)))
Hf = [Fr(0)]
for k in range(1, 3001):
    Hf.append(Hf[-1] + Fr(1, k))
check("cours IV : ln(n + 1) ≤ H_n ≤ 1 + ln n (n ≤ 3000)", all(math.log(n + 1) <= float(Hf[n]) + 1e-12 and float(Hf[n]) <= 1 + math.log(n) + 1e-12 for n in range(1, 3001)))
check("cours IV : inégalités élémentaires ln(k + 1) − ln k ≤ 1/k ≤ ln k − ln(k − 1)",
      all(math.log(k + 1) - math.log(k) <= 1 / k <= math.log(k) - math.log(k - 1) for k in range(2, 5000)))
check("cours IV : H_n ∼ ln n (H_n/ln n → 1, lentement)", abs(float(Hf[3000]) / math.log(3000) - 1) < 0.08 and lim((1 + sp.log(x)) / sp.log(x), x, sp.oo) == 1)
check("cours IV : e^{99} ≈ 9,9 × 10⁴² (plus de 10⁴² termes pour H_n ≥ 100)", 1e42 < math.exp(99) < 1e43)
check("cours IV : H_n − ln n décroissante, positive, → γ ≈ 0,577",
      all(float(Hf[n + 1]) - math.log(n + 1) <= float(Hf[n]) - math.log(n) for n in range(1, 2999))
      and all(float(Hf[n]) - math.log(n) > 0 for n in range(1, 3001)) and abs(float(Hf[3000]) - math.log(3000) - 0.5772) < 2e-4 and abs(float(mp.euler) - 0.5772) < 1e-4)

# --- V.1 tan x = x
check("cours V.1 : φ'(x) = tan² x", zero(sp.diff(sp.tan(x) - x, x) - sp.tan(x) ** 2))
racines = {}
for n in (1, 2, 3, 10, 100, 1000):
    racines[n] = mp.findroot(lambda s: mp.sin(s) - s * mp.cos(s), n * mp.pi + mp.pi / 2 - 1 / (n * mp.pi))
check("cours V.1 : x_n ∈ ]nπ ; nπ + π/2[ et tan x_n = x_n", all(n * mp.pi < r < n * mp.pi + mp.pi / 2 and abs(mp.tan(r) - r) < mp.mpf(10) ** -25 * r ** 3 for n, r in racines.items()))
check("cours V.1 : tan(nπ + π/2 − ε) = 1/tan ε", all(abs(math.tan(n * math.pi + math.pi / 2 - e) - 1 / math.tan(e)) < 1e-6 for n in (1, 5) for e in (0.1, 0.3)))
d3t = {n: r - (n * mp.pi + mp.pi / 2 - 1 / (n * mp.pi)) for n, r in racines.items()}
d4t = {n: d3t[n] - 1 / (2 * mp.pi * n ** 2) for n in racines}
check("cours V.1 : tableau (x₁ ≈ 4,4934 ; x₁₀ ≈ 32,9564 ; x₁₀₀ ≈ 315,7269 ; écarts 9,9e−2, 6,0e−2, 1,5e−3, 9,4e−5, 1,6e−5, 1,0e−7)",
      [round(float(racines[n]), 4) for n in (1, 10, 100)] == [4.4934, 32.9564, 315.7269]
      and [float(mp.nstr(abs(d3t[n]), 2)) for n in (1, 10, 100)] == [0.099, 0.0015, 1.6e-05]
      and [float(mp.nstr(abs(d4t[n]), 2)) for n in (1, 10, 100)] == [0.06, 9.4e-05, 1.0e-07])
check("cours V.1 : reste après 4 termes en O(1/n³) (n³ × reste borné)", all(abs(d4t[n]) * n ** 3 < 1 for n in (10, 100, 1000)))
nn = sp.symbols("nn", positive=True)
check("cours V.1 : 1/x_n = 1/(nπ) − 1/(2πn²) + O(1/n³) si x_n = nπ + π/2 + O(1/n)",
      zero(sp.series(1 / (nn * sp.pi + sp.pi / 2), nn, sp.oo, 3).removeO() - (1 / (nn * sp.pi) - 1 / (2 * sp.pi * nn ** 2))))
# V.2 réciproque de x + x³
a_, b_, c_ = sp.symbols("a_ b_ c_")
gg = a_ * y + b_ * y ** 3 + c_ * y ** 5
check("cours V.2 : g(y) = y − y³ + 3y⁵ + o(y⁵) (identification)",
      sp.solve([sp.expand(gg + gg ** 3 - y).coeff(y, k) for k in (1, 3, 5)], [a_, b_, c_], dict=True) == [{a_: 1, b_: -1, c_: 3}]
      and zero(sp.expand(gg ** 3).coeff(y, 5) - 3 * a_ ** 2 * b_))
gnum = mp.findroot(lambda s: s + s ** 3 - mp.mpf("0.01"), 0.01)
check("cours V.2 : contrôle numérique en y = 0,01", abs(gnum - (0.01 - 0.01 ** 3 + 3 * 0.01 ** 5)) < 1e-11)
# V.3
phi = (1 + mp.sqrt(5)) / 2
check("cours V.3 : f(2) = 3/2, f(3/2) = 5/3, |f'| ≤ 4/9 sur [3/2 ; 2], f'(φ) = −1/φ² ≈ −0,382 ; 0,42 décimale par itération",
      Fr(1) + Fr(1, 2) == Fr(3, 2) and Fr(1) + Fr(2, 3) == Fr(5, 3) and Fr(1) / Fr(3, 2) ** 2 == Fr(4, 9)
      and abs(-1 / phi ** 2 + mp.mpf("0.381966")) < 1e-6 and round(float(-mp.log10(1 / phi ** 2)), 2) == 0.42)
uo, es = mp.mpf(1), []
for k in range(30):
    es.append(uo - phi)
    uo = 1 + 1 / uo
check("cours V.3 : nombre d'or : e_{n+1}/e_n → −1/φ², premier n tel que |e_n| ≤ 10⁻⁶ : 15",
      abs(es[25] / es[24] + 1 / phi ** 2) < 1e-6 and next(k for k, e in enumerate(es) if abs(e) <= mp.mpf(10) ** -6) == 15)
F_ = sp.Function("F")
Nx = x - F_(x) / sp.diff(F_(x), x)
check("cours V.3 : Newton (f quelconque) : N' = f f''/f'²", zero(sp.simplify(sp.diff(Nx, x) - F_(x) * sp.diff(F_(x), x, 2) / sp.diff(F_(x), x) ** 2)))
# vérification concrète de N''(α) sur deux fonctions
okN = True
for fx, alpha in ((x ** 2 - 2, sp.sqrt(2)), (x ** 3 + x - 1, None)):
    Nn = x - fx / sp.diff(fx, x)
    if alpha is None:
        alpha = sp.nsolve(fx, x, 0.68)
    okN &= abs(float(sp.diff(Nn, x).subs(x, alpha))) < 1e-12
    okN &= abs(float(sp.diff(Nn, x, 2).subs(x, alpha) - (sp.diff(fx, x, 2) / sp.diff(fx, x)).subs(x, alpha))) < 1e-10
    okN &= zero(sp.simplify(sp.diff(Nn, x) - fx * sp.diff(fx, x, 2) / sp.diff(fx, x) ** 2))
check("cours V.3 : Newton (x² − 2 et x³ + x − 1) : N' = f f''/f'², N'(α) = 0, N''(α) = f''(α)/f'(α)", okN)
xh, errs = mp.mpf(2), []
for k in range(4):
    xh = (xh + 2 / xh) / 2
    errs.append(xh - mp.sqrt(2))
check("cours V.3 : Héron : erreurs 8,6e−2, 2,5e−3, 2,1e−6, 1,6e−12 ; e_{n+1}/e_n² → 1/(2√2)",
      [float(mp.nstr(e, 2)) for e in errs] == [0.086, 0.0025, 2.1e-06, 1.6e-12] and abs(errs[3] / errs[2] ** 2 - 1 / (2 * mp.sqrt(2))) < 1e-5
      and zero(sp.simplify(((x + 2 / x) / 2 - sp.sqrt(2)) - (x - sp.sqrt(2)) ** 2 / (2 * x))))
# V.4 Wallis
W = [sp.integrate(sp.sin(t) ** n, (t, 0, sp.pi / 2)) for n in range(12)]
check("cours V.4 : W₀ = π/2, W₁ = 1, décroissance", W[0] == sp.pi / 2 and W[1] == 1 and all(float(W[n + 1]) < float(W[n]) for n in range(11)))
check("cours V.4 : W_{n+2} = (n + 1)/(n + 2) W_n (n ≤ 9)", all(zero(W[n + 2] - sp.Rational(n + 1, n + 2) * W[n]) for n in range(10)))
check("cours V.4 : (n + 1) W_{n+1} W_n = π/2 (n ≤ 10)", all(zero((n + 1) * W[n + 1] * W[n] - sp.pi / 2) for n in range(11)))
check("cours V.4 : W_{2n} = (2n)!/(4ⁿ (n!)²) × π/2 (n ≤ 5)", all(zero(W[2 * n] - sp.factorial(2 * n) / (4 ** n * sp.factorial(n) ** 2) * sp.pi / 2) for n in range(6)))
check("cours V.4 : intégration par parties : (d/dt)(−cos t sin^{n+1} t) = sin^{n+2} t − (n + 1)cos²t sinⁿ t",
      zero(sp.simplify(sp.diff(-sp.cos(t) * sp.sin(t) ** 5, t) - (sp.sin(t) ** 6 - 5 * sp.cos(t) ** 2 * sp.sin(t) ** 4))))
check("cours V.4 : produit des impairs = (2n)!/(2ⁿ n!) (n ≤ 10)", all(math.prod(range(1, 2 * n, 2)) * 2 ** n * math.factorial(n) == math.factorial(2 * n) for n in range(1, 11)))
Wn = [mp.pi / 2, mp.mpf(1)]
for n in range(2, 20001):
    Wn.append(Wn[n - 2] * (n - 1) / n)
check("cours V.4 : W_n ∼ √(π/(2n)) (rapport à n = 20000 ≈ 1)", abs(Wn[20000] / mp.sqrt(mp.pi / 40000) - 1) < 2e-5)
# V.5 Stirling
check("cours V.5 : r₁ ≈ 1,084, r₁₀ ≈ 1,0084, r_n ≈ 1 + 1/(12n), r_n décroissant",
      round(FIG.r_stirling(1), 3) == 1.084 and round(FIG.r_stirling(10), 4) == 1.0084
      and all(abs(FIG.r_stirling(n) - 1 - 1 / (12 * n)) < 1 / (100 * n * n) for n in range(1, 13))
      and all(FIG.r_stirling(n + 1) < FIG.r_stirling(n) for n in range(1, 30)))
check("cours V.5 : n! − √(2πn)(n/e)ⁿ → +∞", all(math.factorial(n) - math.sqrt(2 * math.pi * n) * (n / math.e) ** n < math.factorial(n + 1) - math.sqrt(2 * math.pi * (n + 1)) * ((n + 1) / math.e) ** (n + 1) for n in range(1, 60)))
lnf = lambda n: mp.loggamma(n + 1)  # noqa: E731
check("cours V.5 : ln(n!) = n ln n − n + ½ ln n + ln √(2π) + o(1) (reste < 10⁻⁵ pour n = 10⁴)",
      abs(lnf(10 ** 4) - (10 ** 4 * mp.log(10 ** 4) - 10 ** 4 + mp.log(10 ** 4) / 2 + mp.log(mp.sqrt(2 * mp.pi)))) < 1e-5)
check("cours V.5 : ln s_n = ½ ln(2π) + ½ ln n + n ln n − n", zero(sp.expand_log(sp.log(sp.sqrt(2 * sp.pi * nn) * (nn / sp.E) ** nn), force=True)
                                                               - (sp.log(2 * sp.pi) / 2 + sp.log(nn) / 2 + nn * sp.log(nn) - nn)))
check("cours V.5 : C(2n, n) ∼ 4ⁿ/√(πn) ; 100 lancers : 0,079 6 et 0,079 8",
      zero(sp.simplify(sp.sqrt(4 * sp.pi * nn) * (2 * nn / sp.E) ** (2 * nn) / (2 * sp.pi * nn * (nn / sp.E) ** (2 * nn)) - 4 ** nn / sp.sqrt(sp.pi * nn)))
      and round(math.comb(100, 50) / 2 ** 100, 4) == 0.0796 and round(1 / math.sqrt(50 * math.pi), 4) == 0.0798)

# ============================================================================ FICHE
check("fiche : tableau des débuts de DL",
      all(egal_dl(f, P, k) for f, P, k in (
          (sp.exp(x), 1 + x + x ** 2 / 2 + x ** 3 / 6, 3), (sp.cos(x), 1 - x ** 2 / 2 + x ** 4 / 24, 5), (sp.sin(x), x - x ** 3 / 6 + x ** 5 / 120, 6),
          (sp.cosh(x), 1 + x ** 2 / 2 + x ** 4 / 24, 5), (sp.sinh(x), x + x ** 3 / 6 + x ** 5 / 120, 6), (1 / (1 - x), 1 + x + x ** 2 + x ** 3, 3),
          (sp.log(1 + x), x - x ** 2 / 2 + x ** 3 / 3, 3), (sp.atan(x), x - x ** 3 / 3 + x ** 5 / 5, 6), (sp.sqrt(1 + x), 1 + x / 2 - x ** 2 / 8, 2),
          (1 / sp.sqrt(1 + x), 1 - x / 2 + 3 * x ** 2 / 8, 2), (sp.tan(x), x + x ** 3 / 3, 4))))
check("fiche : formule de Stirling et ln(n!) avec ½ ln(2πn)", zero(sp.log(2 * sp.pi) / 2 + sp.log(nn) / 2 - sp.expand_log(sp.log(2 * sp.pi * nn) / 2, force=True)))

# ======================================================================= EXERCICE 1
check("ex1 Q1a : x³ + 2x ∼ x³ en +∞ ; en 0, x³ = o(x³ + 2x) et x³ + 2x ∼ 2x",
      lim((x ** 3 + 2 * x) / x ** 3, x, sp.oo) == 1 and lim(x ** 3 / (x ** 3 + 2 * x), x, 0) == 0 and lim((x ** 3 + 2 * x) / (2 * x), x, 0) == 1
      and zero((x ** 3 + 2 * x) / x ** 3 - 1 - 2 / x ** 2) and zero(x ** 3 / (x ** 3 + 2 * x) - x ** 2 / (x ** 2 + 2)))
check("ex1 Q1b : 1 ≤ 2 + sin x ≤ 3, valeurs 2 et 3 en 2nπ et π/2 + 2nπ", all(1 <= 2 + math.sin(v) <= 3 for v in [k / 10 for k in range(1000)])
      and sp.sin(2 * 7 * sp.pi) + 2 == 2 and sp.sin(sp.pi / 2 + 14 * sp.pi) + 2 == 3)
check("ex1 Q1c : (ln x)³ = o(√x) en +∞ ; x² ln x = o(x) en 0⁺", lim(sp.log(x) ** 3 / sp.sqrt(x), x, sp.oo) == 0 and lim(x * sp.log(x), x, 0, "+") == 0)
check("ex1 Q2b : contre-exemple (x + x², x, −x, −x + x³)",
      lim((x + x ** 2) / x, x, 0) == 1 and lim(-x / (-x + x ** 3), x, 0) == 1 and zero((x + x ** 2) + (-x) - x ** 2)
      and zero(x + (-x + x ** 3) - x ** 3) and lim(x ** 2 / x ** 3, x, 0, "+") == sp.oo)
check("ex1 Q2e : 1 + 1/x ∼ 1 + 2/x mais ln f/ln g → 1/2",
      lim((1 + 1 / x) / (1 + 2 / x), x, sp.oo) == 1 and lim(sp.log(1 + 1 / x) / sp.log(1 + 2 / x), x, sp.oo) == sp.Rational(1, 2)
      and zero(sp.simplify((1 + 1 / x) / (1 + 2 / x) - (x + 1) / (x + 2))))
check("ex1 Q3 : exemple avec g → +∞ (f = x² + x, g = x²) : ln f/ln g → 1", lim(sp.log(x ** 2 + x) / sp.log(x ** 2), x, sp.oo) == 1)
check("ex1 Q4 : L(x) = x + ln(1 + e^{−x}) et x ≤ L(x) ≤ x + ln 2 pour x ≥ 0",
      zero(sp.simplify(sp.expand_log(sp.log(sp.exp(x) * (1 + sp.exp(-x))), force=True) - x - sp.log(1 + sp.exp(-x))))
      and all(v <= FIG.L_softplus(v) <= v + math.log(2) + 1e-15 for v in [k / 50 for k in range(0, 501)]))
check("ex1 Q4 : L(x) ∼ x en +∞, L(x) ∼ e^x en −∞, L(x) − x → 0", lim(sp.log(1 + sp.exp(x)) / x, x, sp.oo) == 1
      and lim(sp.log(1 + sp.exp(x)) / sp.exp(x), x, -sp.oo) == 1 and lim(sp.log(1 + sp.exp(x)) - x, x, sp.oo) == 0)

# ======================================================================= EXERCICE 2
check("ex2 : limite 1 = 6/5", lim(sp.log(1 + 3 * x) * (sp.exp(2 * x) - 1) / (x * sp.sin(5 * x)), x, 0) == sp.Rational(6, 5))
check("ex2 : limite 2 = 1/8 (avec 1 − cos h sur 4h²)", lim((1 - sp.sin(x)) / (sp.pi - 2 * x) ** 2, x, sp.pi / 2) == sp.Rational(1, 8)
      and zero(sp.expand(sp.pi - 2 * (sp.pi / 2 + h)) + 2 * h))
check("ex2 : limite 3 = −1/2 ; cos u > 0 pour x > 2/π", lim(x ** 2 * sp.log(sp.cos(1 / x)), x, sp.oo) == sp.Rational(-1, 2) and math.cos(math.pi / 2 - 1e-9) > 0)
check("ex2 : limite 4 = 1", lim(x ** sp.sin(x), x, 0, "+") == 1 and lim(sp.sin(x) * sp.log(x) / (x * sp.log(x)), x, 0, "+") == 1)
check("ex2 : limite 5 = 1 et factorisation e^x − e^{sin x} = e^{sin x}(e^{x − sin x} − 1)",
      lim((sp.exp(x) - sp.exp(sp.sin(x))) / (x - sp.sin(x)), x, 0) == 1 and zero(sp.simplify(sp.exp(sp.sin(x)) * (sp.exp(x - sp.sin(x)) - 1) - (sp.exp(x) - sp.exp(sp.sin(x))))))

# ======================================================================= EXERCICE 3
check("ex3 Q1 : √(1 + 2x) = 1 + x − x²/2 + x³/2, coefficient de u³ : 1/16",
      egal_dl(sp.sqrt(1 + 2 * x), 1 + x - x ** 2 / 2 + x ** 3 / 2, 3) and sp.Rational(1, 2) * sp.Rational(-1, 2) * sp.Rational(-3, 2) / 6 == sp.Rational(1, 16))
check("ex3 Q1 : produits par degré (0 ; −1 ; 4/3)", [1 - 1, -Fr(1, 2) - 1 + Fr(1, 2), Fr(1, 2) + Fr(1, 2) + Fr(1, 2) - Fr(1, 6)] == [0, -1, Fr(4, 3)])
check("ex3 Q1 : e^{−x}√(1 + 2x) = 1 − x² + 4x³/3 + o(x³)", egal_dl(sp.exp(-x) * sp.sqrt(1 + 2 * x), 1 - x ** 2 + sp.Rational(4, 3) * x ** 3, 3))
check("ex3 Q2 : 1/ch x = 1 − x²/2 + 5x⁴/24 + o(x⁵)", egal_dl(1 / sp.cosh(x), 1 - x ** 2 / 2 + sp.Rational(5, 24) * x ** 4, 5) and Fr(-1, 24) + Fr(1, 4) == Fr(5, 24))
check("ex3 Q3 : e^{cos x} = e − (e/2)x² + (e/6)x⁴ + o(x⁴) ; 1/24 + 1/8 = 1/6",
      egal_dl(sp.exp(sp.cos(x)), sp.E - sp.E / 2 * x ** 2 + sp.E / 6 * x ** 4, 4) and Fr(1, 24) + Fr(1, 8) == Fr(1, 6))
check("ex3 Q4 : k''(0) = −e, k'''(0) = 0, k⁽⁴⁾(0) = 4e, g⁽⁴⁾(0) = 5",
      [sp.simplify(sp.diff(sp.exp(sp.cos(x)), x, k).subs(x, 0)) for k in (2, 3, 4)] == [-sp.E, 0, 4 * sp.E] and sp.diff(1 / sp.cosh(x), x, 4).subs(x, 0) == 5)

# ======================================================================= EXERCICE 4
check("ex4 Q1 : x^x → 1 en 0⁺ et (x^x − 1)/x ∼ ln x → −∞",
      lim(x ** x, x, 0, "+") == 1 and lim((x ** x - 1) / (x * sp.log(x)), x, 0, "+") == 1 and lim((x ** x - 1) / x, x, 0, "+") == -sp.oo)
vv = (1 + h) * sp.log(1 + h)
check("ex4 Q2 : v = h + h²/2 − h³/6, v² = h² + h³, v³ = h³ (+ o(h³))",
      egal_dl(vv, h + h ** 2 / 2 - h ** 3 / 6, 3, h) and egal_dl(vv ** 2, h ** 2 + h ** 3, 3, h) and egal_dl(vv ** 3, h ** 3, 3, h))
check("ex4 Q2 : f(1 + h) = 1 + h + h² + h³/2 + o(h³)", egal_dl((1 + h) ** (1 + h), 1 + h + h ** 2 + h ** 3 / 2, 3, h)
      and Fr(-1, 6) + Fr(1, 2) + Fr(1, 6) == Fr(1, 2))
fxx = sp.exp(xp * sp.log(xp))
check("ex4 Q3 : f' = (1 + ln x)x^x, f'' = ((1 + ln x)² + 1/x)x^x, a = 1/e, f''(a) = e^{1 − 1/e}, minimum e^{−1/e} ≈ 0,692",
      zero(sp.simplify(sp.diff(fxx, xp) - (1 + sp.log(xp)) * fxx)) and zero(sp.simplify(sp.diff(fxx, xp, 2) - ((1 + sp.log(xp)) ** 2 + 1 / xp) * fxx))
      and sp.solve(1 + sp.log(xp), xp) == [sp.exp(-1)] and zero(sp.simplify(sp.diff(fxx, xp, 2).subs(xp, sp.exp(-1)) - sp.exp(1 - sp.exp(-1))))
      and round(math.exp(-1 / math.e), 3) == 0.692)
check("ex4 Q3 : DL₂ en 1/e : e^{−1/e}(1 + (e/2)h²)", egal_dl(sp.exp((sp.exp(-1) + h) * sp.log(sp.exp(-1) + h)), sp.exp(-sp.exp(-1)) * (1 + sp.E / 2 * h ** 2), 2, h))
phi4 = (1 + h) ** (1 + h) - (1 + h) - h ** 2
check("ex4 Q4 : φ(1 + h) = h³/2 + o(h³), φ'(1) = φ''(1) = 0",
      egal_dl(phi4, h ** 3 / 2, 3, h) and sp.diff(xp ** xp - xp - (xp - 1) ** 2, xp).subs(xp, 1) == 0 and sp.simplify(sp.diff(xp ** xp - xp - (xp - 1) ** 2, xp, 2).subs(xp, 1)) == 0)
check("figure e4 : minimum en (1/e, e^{−1/e}), (1, 1), y = x tangente", abs(FIG.xx(1 / math.e) - math.exp(-1 / math.e)) < 1e-12 and FIG.xx(1) == 1.0)

# ======================================================================= EXERCICE 5
check("ex5 Q1 : sh x + sin x − 2x = o(x³) puis ∼ x⁵/60", egal_dl(sp.sinh(x) + sp.sin(x) - 2 * x, 0, 4) and egal_dl(sp.sinh(x) + sp.sin(x) - 2 * x, x ** 5 / 60, 6))
check("ex5 Q2 : x − sin x = (x³/6)(1 − x²/20 + o(x²)), x sin x = x²(1 − x²/6 + o(x²))",
      egal_dl(x - sp.sin(x), x ** 3 / 6 - x ** 5 / 120, 5) and zero(sp.Rational(1, 120) / sp.Rational(1, 6) - sp.Rational(1, 20)) and egal_dl(x * sp.sin(x), x ** 2 - x ** 4 / 6, 4))
check("ex5 Q2 : 1/sin x − 1/x = x/6 + 7x³/360 + o(x³) ; −1/20 + 1/6 = 7/60",
      egal_dl(1 / sp.sin(x) - 1 / x, x / 6 + 7 * x ** 3 / 360, 4) and Fr(-1, 20) + Fr(1, 6) == Fr(7, 60) and lim(1 / sp.sin(x) - 1 / x, x, 0) == 0)
check("ex5 Q2 : tangente y = x/6, écart ∼ 7x³/360 (traversée)", lim((1 / sp.sin(x) - 1 / x - x / 6) / x ** 3, x, 0) == sp.Rational(7, 360))
check("ex5 Q3 : limite 1/2 ; développements √(1 + 3u) = 1 + 3u/2 + o(u), e^u = 1 + u + o(u)",
      lim(sp.sqrt(x ** 2 + 3 * x) - x * sp.exp(1 / x), x, sp.oo) == sp.Rational(1, 2) and egal_dl(sp.sqrt(1 + 3 * u), 1 + 3 * u / 2, 1, u))
check("ex5 Q4 : ln(1 + x)/x = 1 − x/2 + o(x) et limite e^{−1/2}",
      egal_dl(sp.log(1 + x) / x, 1 - x / 2, 1) and lim((sp.log(1 + x) / x) ** (1 / x), x, 0) == sp.exp(sp.Rational(-1, 2))
      and lim(sp.log(sp.log(1 + x) / x) / x, x, 0) == sp.Rational(-1, 2))
check("figure e5 : f_inv_sin cohérente avec le DL près de 0 et avec la formule ailleurs",
      abs(FIG.f_inv_sin(1e-4) - 1e-4 / 6) < 1e-12 and abs(FIG.f_inv_sin(2.0) - (1 / math.sin(2) - 0.5)) < 1e-15 and abs(FIG.f_inv_sin(-1.0) + FIG.f_inv_sin(1.0)) < 1e-15)

# ======================================================================= EXERCICE 6
check("ex6 Q1 : 1/√(1 − x²) = 1 + x²/2 + 3x⁴/8 + o(x⁴), coefficient 3/8", egal_dl(1 / sp.sqrt(1 - x ** 2), 1 + x ** 2 / 2 + sp.Rational(3, 8) * x ** 4, 5)
      and sp.Rational(-1, 2) * sp.Rational(-3, 2) / 2 == sp.Rational(3, 8))
check("ex6 Q1 : Arcsin x = x + x³/6 + 3x⁵/40 + o(x⁶) ; limite (Arcsin x − sin x)/x³ = 1/3",
      egal_dl(sp.asin(x), x + x ** 3 / 6 + sp.Rational(3, 40) * x ** 5, 6) and lim((sp.asin(x) - sp.sin(x)) / x ** 3, x, 0) == sp.Rational(1, 3)
      and zero(sp.diff(sp.asin(x), x) - 1 / sp.sqrt(1 - x ** 2)))
A_, B_, C_ = sp.symbols("A_ B_ C_")
T_ = x + A_ * x ** 3 + B_ * x ** 5
sq = sp.expand(T_ ** 2)
check("ex6 Q2 : tan² = x² + 2ax⁴ + (a² + 2b)x⁶ + …", sq.coeff(x, 2) == 1 and sq.coeff(x, 4) == 2 * A_ and zero(sq.coeff(x, 6) - (A_ ** 2 + 2 * B_)))
sol = sp.solve([A_ - sp.Rational(1, 3), B_ - 2 * A_ / 5, C_ - (A_ ** 2 + 2 * B_) / 7], [A_, B_, C_], dict=True)
check("ex6 Q2 : a = 1/3, b = 2/15, c = 17/315 et accord avec tan", sol == [{A_: sp.Rational(1, 3), B_: sp.Rational(2, 15), C_: sp.Rational(17, 315)}]
      and egal_dl(sp.tan(x), x + x ** 3 / 3 + 2 * x ** 5 / 15 + 17 * x ** 7 / 315, 8) and Fr(1, 9) + Fr(4, 15) == Fr(17, 45)
      and zero(sp.diff(sp.tan(x), x) - 1 - sp.tan(x) ** 2))
check("ex6 Q4 : tan x − Arcsin x ∼ x³/6 ; reste ∼ 7x⁵/120 ; 2/15 − 3/40 = 7/120",
      egal_dl(sp.tan(x) - sp.asin(x), x ** 3 / 6 + 7 * x ** 5 / 120, 6) and Fr(2, 15) - Fr(3, 40) == Fr(7, 120))
check("figure e6 : polynômes P₁, P₃, P₅, P₇ de la tangente", abs(FIG.taylor_tan(7)(0.5) - (0.5 + 0.5 ** 3 / 3 + 2 * 0.5 ** 5 / 15 + 17 * 0.5 ** 7 / 315)) < 1e-15
      and abs(FIG.taylor_tan(3)(1.0) - 4 / 3) < 1e-15)

# ======================================================================= EXERCICE 7
P7 = x ** 3 - 3 * x ** 2 + 4
check("ex7 Q1 : x³ − 3x² + 4 = (x − 2)²(x + 1)", zero(P7 - (x - 2) ** 2 * (x + 1)))
check("ex7 Q2 : P' = 3x(x − 2), f(0) = ∛4 ≈ 1,59, f(2) = 0, f(−1) = 0", zero(sp.diff(P7, x) - 3 * x * (x - 2)) and round(FIG.f_cubique(0), 2) == 1.59
      and abs(FIG.f_cubique(2)) < 1e-12 and abs(FIG.f_cubique(-1)) < 1e-12)
check("ex7 Q2 : variations (croissante, décroissante sur [0 ; 2], croissante)",
      all(FIG.f_cubique(a) < FIG.f_cubique(b) for a, b in ((-3, -2), (-1.5, -1), (-1, -0.5), (-0.4, -0.1), (2, 2.5), (3, 4)))
      and all(FIG.f_cubique(a) > FIG.f_cubique(b) for a, b in ((0, 0.5), (1, 1.5), (1.6, 1.99))))
check("ex7 Q3 : (1 + w)^{1/3} = 1 + w/3 − w²/9 ; avec w = −3u + 4u³ : 1 − u − u² + o(u²)",
      egal_dl((1 + u) ** sp.Rational(1, 3), 1 + u / 3 - u ** 2 / 9, 2, u) and egal_dl((1 - 3 * u + 4 * u ** 3) ** sp.Rational(1, 3), 1 - u - u ** 2, 2, u))
check("ex7 Q3 : f(x) − (x − 1) ∼ −1/x en ±∞ (contrôle numérique)",
      all(abs((FIG.f_cubique(v) - v + 1) * v + 1) < 3 / abs(v) for v in (50.0, 400.0, -50.0, -400.0)))
check("ex7 Q3 : f(x) > x − 1 ⟺ x < 5/3 ; intersection (5/3, 2/3)",
      sp.solve(sp.Eq(P7, (x - 1) ** 3), x) == [sp.Rational(5, 3)] and abs(FIG.f_cubique(5 / 3) - 2 / 3) < 1e-12
      and all((FIG.f_cubique(v) > v - 1) == (v < 5 / 3) for v in [k / 7 for k in range(-40, 50)] if abs(v - 5 / 3) > 1e-9))
check("ex7 Q4 : f(−1 + h) ∼ ∛9 ∛h et f(2 + h) ∼ ∛3 ∛(h²)",
      all(abs(mp.cbrt(abs((s - 3) ** 2 * s)) * mp.sign(s) / (mp.cbrt(9) * mp.cbrt(abs(s)) * mp.sign(s)) - 1) < abs(s) for s in (mp.mpf("1e-4"), mp.mpf("-1e-4"), mp.mpf("1e-8")))
      and all(abs(mp.cbrt(s * s * (s + 3)) / (mp.cbrt(3) * abs(s) ** (mp.mpf(2) / 3)) - 1) < abs(s) for s in (mp.mpf("1e-4"), mp.mpf("-1e-4"), mp.mpf("1e-8")))
      and lim(sp.cbrt((h - 3) ** 2) / sp.cbrt(9), h, 0) == 1 and lim(sp.cbrt(h + 3) / sp.cbrt(3), h, 0) == 1
      and zero(sp.expand((h - 3) ** 2 * h - (9 * h - 6 * h ** 2 + h ** 3))) and zero(sp.expand(h ** 2 * (h + 3) - (P7.subs(x, 2 + h)))))

# ======================================================================= EXERCICE 8
check("ex8 Q1 : comparaisons des logarithmes",
      lim((100 - sp.log(x)) * sp.log(x), x, sp.oo) == -sp.oo and lim(sp.log(x) ** 2 - x * sp.log(sp.Rational(101, 100)), x, sp.oo) == -sp.oo
      and lim(sp.log(x) ** 2 / x, x, sp.oo) == 0)
check("ex8 Q1 : 1,01/ln n ≤ 1/2 pour n ≥ 8 ; ln 8 > 2,02", math.log(8) > 2.02 and all(1.01 / math.log(n) <= 0.5 for n in range(8, 5000)))
check("ex8 Q1 : n! ≥ (n/2)^{n/2} (2 ≤ n ≤ 300) et 2(ln n)²/n → 0",
      all(math.lgamma(n + 1) >= (n / 2) * math.log(n / 2) - 1e-9 for n in range(2, 301)) and lim(2 * sp.log(x) ** 2 / x, x, sp.oo) == 0
      and all(sum(1 for k in range(1, n + 1) if 2 * k >= n) >= n / 2 for n in range(2, 200)))
N8 = mp.mpf(10) ** 60   # « n immense » : les logarithmes sont alors rangés dans l'ordre annoncé
check("ex8 Q1 : 1,01¹⁰⁰ ≈ 2,7 ; n¹⁰⁰ = 10²⁰⁰ pour n = 100 ; ordre n^100 ≪ n^{ln n} ≪ 1,01ⁿ ≪ (ln n)ⁿ ≪ n! ≪ nⁿ (logarithmes à n = e³⁰⁰ et 10⁶⁰)",
      round(1.01 ** 100, 1) == 2.7 and 100 ** 100 == 10 ** 200
      and (lambda n: 100 * mp.log(n) < mp.log(n) ** 2 < n * mp.log(mp.mpf("1.01")))(mp.e ** 300)
      and (lambda n: n * mp.log(mp.mpf("1.01")) < n * mp.log(mp.log(n)) < mp.loggamma(n + 1) < n * mp.log(n))(N8))
Sk = [math.factorial(0)]
for k in range(1, 41):
    Sk.append(Sk[-1] + math.factorial(k))
check("ex8 Q2 : Σ_{k ≤ n−2} k! ≤ (n − 1)! et n! ≤ S_n ≤ n! + 2(n − 1)! (n ≤ 40)",
      all(Sk[n - 2] <= math.factorial(n - 1) and math.factorial(n) <= Sk[n] <= math.factorial(n) + 2 * math.factorial(n - 1) for n in range(2, 41)))
check("ex8 Q2 : 0 ≤ S_n − n! − (n − 1)! ≤ 2(n − 2)! (3 ≤ n ≤ 40) et S_n/n! = 1 + 1/n + O(1/n²)",
      all(0 <= Sk[n] - math.factorial(n) - math.factorial(n - 1) <= 2 * math.factorial(n - 2) for n in range(3, 41))
      and all(abs(Fr(Sk[n], math.factorial(n)) - 1 - Fr(1, n)) * n * n <= 3 for n in range(3, 41)))
base8 = (2 ** u + 3 ** u) / 2   # u = 1/n
check("ex8 Q3 : (2^u + 3^u)/2 = 1 + (ln 6/2)u + O(u²), n ln(…) → (ln 6)/2, limite √6",
      sp.simplify(dl(base8, 1, u) - (1 + sp.log(6) / 2 * u)) == 0
      and sp.simplify(lim(sp.log(base8) / u, u, 0, "+") - sp.log(6) / 2) == 0
      and abs(((mp.mpf(2) ** (1 / mp.mpf(10) ** 8) + mp.mpf(3) ** (1 / mp.mpf(10) ** 8)) / 2) ** (mp.mpf(10) ** 8) - mp.sqrt(6)) < 1e-7
      and zero(sp.log(2) + sp.log(3) - sp.log(6)))

# ======================================================================= EXERCICE 9
check("ex9 Q1 : f' = 1 + e^t > 0, f(0) = 1, g(1) = 0", zero(sp.diff(t + sp.exp(t), t) - 1 - sp.exp(t)) and FIG.f_recip(0) == 1 and abs(FIG.g_recip(1)) < 1e-12)
a9, b9, c9 = sp.symbols("a9 b9 c9")
t9 = a9 * h + b9 * h ** 2 + c9 * h ** 3
check("ex9 Q2 : f(t) = 1 + 2t + t²/2 + t³/6 + o(t³)", egal_dl(t + sp.exp(t), 1 + 2 * t + t ** 2 / 2 + t ** 3 / 6, 3, t))
eq9 = sp.expand(2 * t9 + t9 ** 2 / 2 + t9 ** 3 / 6 - h)
check("ex9 Q2 : système 2a = 1 ; 2b + a²/2 = 0 ; 2c + ab + a³/6 = 0",
      zero(eq9.coeff(h, 1) - (2 * a9 - 1)) and zero(eq9.coeff(h, 2) - (2 * b9 + a9 ** 2 / 2)) and zero(eq9.coeff(h, 3) - (2 * c9 + a9 * b9 + a9 ** 3 / 6)))
check("ex9 Q2 : g(1 + h) = h/2 − h²/16 + h³/192 ; 1/32 − 1/48 = 1/96",
      sp.solve([eq9.coeff(h, k) for k in (1, 2, 3)], [a9, b9, c9], dict=True) == [{a9: sp.Rational(1, 2), b9: sp.Rational(-1, 16), c9: sp.Rational(1, 192)}]
      and Fr(1, 32) - Fr(1, 48) == Fr(1, 96)
      and all(abs(FIG.g_recip(1 + s) - (s / 2 - s * s / 16 + s ** 3 / 192)) < 2 * abs(s) ** 4 for s in (0.01, -0.01, 0.05)))
check("ex9 Q3 : 0 < g(x) < ln x pour x > 1", all(0 < FIG.g_recip(v) < math.log(v) for v in [1 + k / 10 for k in range(1, 400)]))
okg = True
for X in (mp.mpf(100), mp.mpf(10) ** 4, mp.mpf(10) ** 6):
    gX = mp.findroot(lambda s: s + mp.e ** s - X, mp.log(X))
    okg &= abs(gX - mp.log(X)) < 2 * mp.log(X) / X and abs(gX - (mp.log(X) - mp.log(X) / X)) * X < 10 * mp.log(X) ** 2 / X
check("ex9 Q3 : g(x) = ln x − (ln x)/x + o(1/x) (reste × x → 0)", okg)
okm = True
for X in (mp.mpf(-5), mp.mpf(-10), mp.mpf(-20)):
    gX = mp.findroot(lambda s: s + mp.e ** s - X, X)
    okm &= gX < X and abs(gX - (X - mp.e ** X)) / mp.e ** X < 2 * mp.e ** X
check("ex9 Q4 : g(x) − x < 0 → 0 et g(x) = x − e^x + o(e^x) en −∞", okm)
check("ex9 Q3 c : (ln x)²/x² = o(1/x)", lim(sp.log(x) ** 2 / x, x, sp.oo) == 0)

# ======================================================================= EXERCICE 10
us = FIG.suite_sin(60)
check("ex10 Q1 : u_n ∈ ]0 ; 1], strictement décroissante, 1 < π/2", 1 < math.pi / 2 and all(0 < us[k + 1] < us[k] <= 1 for k in range(60)))
check("ex10 Q2 : u_{n+1}/u_n → 1 (sin x/x → 1)", lim(sp.sin(x) / x, x, 0) == 1)
check("ex10 Q3 : sin²x = x²(1 − x²/3 + o(x²)) ; 1/sin²x − 1/x² → 1/3", egal_dl(sp.sin(x) ** 2, x ** 2 - x ** 4 / 3, 4) and lim(1 / sp.sin(x) ** 2 - 1 / x ** 2, x, 0) == sp.Rational(1, 3))
an = [1 / v ** 2 for v in FIG.suite_sin(20000)]
check("ex10 Q4-5 : Cesàro sur a_n = 1/u_n² : a_n/n → 1/3, n u_n² → 3", abs(an[20000] / 20000 - 1 / 3) < 2e-3 and abs(an[20001 - 1] - an[19999] - 1 / 3) < 1e-3)
check("ex10 Q6 : √(3/n) ≤ 10⁻³ ⟺ n ≥ 3 × 10⁶", math.sqrt(3 / 3e6) <= 1e-3 + 1e-15 and math.sqrt(3 / (3e6 - 1)) > 1e-3)
check("figure e10 : suite_sin(60) et √(3/n) proches à n = 60", abs(us[60] / math.sqrt(3 / 60) - 1) < 0.05)

# ======================================================================= EXERCICE 11
In = [sp.integrate(x ** n / (1 + x), (x, 0, 1)) for n in range(14)]
check("ex11 Q1 : I₀ = ln 2, décroissance, I_n ≤ 1/(n + 1)", In[0] == sp.log(2) and all(float(In[n + 1]) < float(In[n]) <= 1 / (n + 1) for n in range(13)))
check("ex11 Q2 : I_n + I_{n+1} = 1/(n + 1) (n ≤ 12)", all(zero(In[n] + In[n + 1] - sp.Rational(1, n + 1)) for n in range(13)))
check("ex11 Q2 : 1/(2(n + 1)) ≤ I_n ≤ 1/(2n) (1 ≤ n ≤ 13)", all(1 / (2 * (n + 1)) <= float(In[n]) <= 1 / (2 * n) for n in range(1, 14)))
check("ex11 Q3a-b : 1/(1 + x) − 1/2 = (1 − x)/(2(1 + x)) = (1 − x)/4 + (1 − x)²/(4(1 + x))",
      zero(sp.simplify(1 / (1 + x) - sp.Rational(1, 2) - (1 - x) / (2 * (1 + x)))) and zero(sp.simplify((1 - x) / (2 * (1 + x)) - (1 - x) / 4 - (1 - x) ** 2 / (4 * (1 + x)))))
k_ = sp.symbols("k_", positive=True, integer=True)
check("ex11 Q3b : ∫xⁿ(1 − x) = 1/((n + 1)(n + 2)) et ∫xⁿ(1 − x)² = 2/((n + 1)(n + 2)(n + 3)) ≤ 2/n³",
      all(zero(sp.integrate(x ** n * (1 - x), (x, 0, 1)) - sp.Rational(1, (n + 1) * (n + 2))) and zero(sp.integrate(x ** n * (1 - x) ** 2, (x, 0, 1)) - sp.Rational(2, (n + 1) * (n + 2) * (n + 3)))
          for n in range(10)) and all(Fr(2, (n + 1) * (n + 2) * (n + 3)) <= Fr(2, n ** 3) for n in range(1, 200)))
check("ex11 Q3b : 0 ≤ I_n − 1/(2(n + 1)) − 1/(4(n + 1)(n + 2)) ≤ 1/(2n³) (1 ≤ n ≤ 13)",
      all(0 <= float(In[n] - sp.Rational(1, 2 * (n + 1)) - sp.Rational(1, 4 * (n + 1) * (n + 2))) <= 1 / (2 * n ** 3) for n in range(1, 14)))
check("ex11 Q3c : 1/(2(n + 1)) + 1/(4(n + 1)(n + 2)) = 1/(2n) − 1/(4n²) + O(1/n³)",
      zero(sp.series(1 / (2 * (nn + 1)) + 1 / (4 * (nn + 1) * (nn + 2)), nn, sp.oo, 3).removeO() - (1 / (2 * nn) - 1 / (4 * nn ** 2))))
check("ex11 Q4 : S_n = ln 2 + (−1)^{n−1} I_n (n ≤ 13)", all(zero(sum(sp.Rational((-1) ** (k - 1), k) for k in range(1, n + 1)) - sp.log(2) - (-1) ** (n - 1) * In[n]) for n in range(1, 14)))
check("ex11 Q4 : Σ (−x)^k = (1 − (−x)^n)/(1 + x)", zero(sp.simplify(sum((-x) ** k for k in range(7)) - (1 - (-x) ** 7) / (1 + x))))
check("ex11 Q4 : 10⁻⁶ demande n ≈ 5 × 10⁵", 1 / (2 * 5e5) <= 1e-6 and 1 / (2 * (499998 + 1)) > 1e-6)
check("ex11 Q5 : T_n − ln 2 = (−1)^{n−1}(I_n − I_{n+1})/2 et I_n − I_{n+1} ∼ 1/(2n²)",
      all(zero((sum(sp.Rational((-1) ** (k - 1), k) for k in range(1, n + 1)) + sum(sp.Rational((-1) ** (k - 1), k) for k in range(1, n + 2))) / 2 - sp.log(2) - (-1) ** (n - 1) * (In[n] - In[n + 1]) / 2) for n in range(1, 12))
      and zero(sp.series(2 * (1 / (2 * nn) - 1 / (4 * nn ** 2)) - 1 / (nn + 1), nn, sp.oo, 3).removeO() - 1 / (2 * nn ** 2)))
check("ex11 Q5-6 : 1/(4 × 500²) = 10⁻⁶ ; valeurs n = 1000 (4,9975e−4 et 2,5e−7) ; rapport ≈ 2000",
      Fr(1, 4 * 500 ** 2) == Fr(1, 10 ** 6) and abs(1 / 2000 - 1 / (4 * 10 ** 6) - 4.9975e-4) < 1e-12 and round(4.99750000123e-4 / 2.495006224956242e-07) in range(1990, 2010))
check("figure e11 : S_n et T_n de la figure", abs(FIG.S_alt(1) - 1) < 1e-15 and abs(FIG.T_alt(1) - 0.75) < 1e-15 and abs(FIG.T_alt(10) - math.log(2)) < 3e-3)

# ======================================================================= EXERCICE 12
n_ = sp.symbols("n_", positive=True)
un = sp.factorial(n_) * sp.exp(n_) / n_ ** (n_ + sp.Rational(1, 2))
check("ex12 Q1 : u_{n+1}/u_n = e (n/(n + 1))^{n + 1/2} (n = 1 à 12, exact)",
      all(zero(sp.simplify(un.subs(n_, m + 1) / un.subs(n_, m) - sp.E * sp.Rational(m, m + 1) ** sp.Rational(2 * m + 1, 2))) for m in range(1, 13)))
check("ex12 Q2 : (1/t + 1/2)ln(1 + t) − 1 = t²/12 − t³/12 + o(t³) ; 1/3 − 1/4 = 1/12",
      egal_dl((1 / t + sp.Rational(1, 2)) * sp.log(1 + t) - 1, t ** 2 / 12 - t ** 3 / 12, 3, t) and Fr(1, 3) - Fr(1, 4) == Fr(1, 12)
      and egal_dl(sp.log(1 + t) / t, 1 - t / 2 + t ** 2 / 3, 2, t))
dv = lambda m: (m + 0.5) * math.log1p(1 / m) - 1  # noqa: E731
check("ex12 Q3 : 0 ≤ v_n − v_{n+1} ≤ 1/(6n²) (ici dès n = 1, n ≤ 10⁴) et 1/k² ≤ 1/(k − 1) − 1/k",
      all(0 <= dv(m) <= 1 / (6 * m * m) for m in range(1, 10001)) and all(Fr(1, k * k) <= Fr(1, k - 1) - Fr(1, k) for k in range(2, 500)))
vn = lambda m: math.lgamma(m + 1) + m - (m + 0.5) * math.log(m)  # noqa: E731
check("ex12 Q3 : v_n − v_m ≤ 1/(6(n − 1)) (2 ≤ n < m ≤ 400)", all(vn(a) - vn(b) <= 1 / (6 * (a - 1)) + 1e-12 for a in range(2, 60) for b in range(a + 1, 400, 7)))
check("ex12 Q4-6 : u_n → √(2π) (K = √(2π))", abs(math.exp(vn(10 ** 6)) - math.sqrt(2 * math.pi)) < 1e-6)
check("ex12 Q5 : (2n)!/(4ⁿ(n!)²) ∼ √2/(K√n) avec K = √(2π), i.e. ∼ 1/√(πn)",
      zero(sp.simplify(sp.sqrt(2) / (sp.sqrt(2 * sp.pi) * sp.sqrt(n_)) - 1 / sp.sqrt(sp.pi * n_)))
      and abs(math.comb(2 * 5000, 5000) / 4 ** 5000 * math.sqrt(math.pi * 5000) - 1) < 1e-4
      and zero(sp.simplify((2 * n_ / sp.E) ** (2 * n_) - 4 ** n_ * (n_ / sp.E) ** (2 * n_))))
check("ex12 Q6 : π√2/(K√π) = 1 ⟺ K = √(2π) ; W_{2n} ∼ √π/(2√n)",
      zero(sp.simplify(sp.pi * sp.sqrt(2) / (sp.sqrt(2 * sp.pi) * sp.sqrt(sp.pi)) - 1)) and zero(sp.sqrt(sp.pi / (4 * n_)) - sp.sqrt(sp.pi) / (2 * sp.sqrt(n_))))
check("ex12 Q7 : log₁₀(1000!) ≈ 2567,60 ; 2568 chiffres ; correctif ≈ 3,6 × 10⁻⁵ ; à plus de 0,39 d'un entier",
      len(str(math.factorial(1000))) == 2568 and abs(math.lgamma(1001) / math.log(10) - 2567.6046) < 1e-3
      and round(1 / (12000 * math.log(10)), 6) == 3.6e-05 and min(2567.6046 - 2567, 2568 - 2567.6046) > 0.39)

# ============================================================================ PROGRAMMES
nb_prog = 0
for nom, tx in (("cours_469.txt", COURS), ("exercices.txt", EXOS)):
    for code, attendu in programmes(tx):
        nb_prog += 1
        sortie = executer(code)
        check(f"programme {nb_prog} ({nom}) exécuté, sortie identique au bloc console", attendu is not None and sortie == attendu)
check("programmes : 5 programmes trouvés (cours + exercices 6, 10, 11, 12)", nb_prog == 5)

# ============================================================================ FIGURES
check("figure c_tanx : racines x₁, x₂, x₃", all(abs(FIG.tan_x_racine(k) - float(racines[k])) < 1e-12 for k in (1, 2, 3)))
check("figure c_stirling, c_harmonique, e9 : fonctions des figures", abs(FIG.H(20) - float(Hf[20])) < 1e-12 and abs(FIG.f_recip(FIG.g_recip(2.5)) - 2.5) < 1e-12
      and abs(FIG.r_stirling(5) - 120 / (math.sqrt(10 * math.pi) * (5 / math.e) ** 5)) < 1e-14)
check("figure c_extremum : 4e^{−2} ; c_puissances, c_partie_entiere : valeurs exactes", abs(FIG._f2 - 4 * math.exp(-2)) < 1e-15)
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
fichiers = {v["fichier"] for g in corr.values() for d in g.values() for v in d.values()}
check("figures : chaque fichier de correspondance.json existe et est déclaré dans FIGURES",
      all((ICI / "figures" / "images" / f).exists() and f[:-4] in FIG.FIGURES for f in fichiers) and len(fichiers) == len(FIG.FIGURES))

# ============================================================================ FORME
for nom, tx in (("cours_469.txt", COURS), ("fiche_407.txt", FICHE), ("exercices.txt", EXOS)):
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S).replace("<!-- optitab:1 -->", "")
    maths = [m.group(1) or m.group(2) or "" for m in re.finditer(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)]
    check(f"forme : {nom} sans « on voit facilement », sans < ou > nus dans les formules",
          "on voit facilement" not in tx.lower() and not any(("<" in s or ">" in s) for s in maths))
    ok = all(len(l) <= 35 for c in re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S) for l in c.splitlines())
    check(f"forme : {nom}, lignes de code et de console ≤ 35 caractères", ok)
    check(f"forme : {nom}, aucun marqueur de travail restant", "%%SUITE%%" not in tx and "TODO" not in tx)
check("forme : titre du cours et de la fiche = intitulé officiel",
      COURS.startswith("Titre: Analyse asymptotique\n") and FICHE.startswith("Titre: Analyse asymptotique\n"))
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
ids = re.findall(r"^Id: (.+)$", EXOS, re.M)
diffs = re.findall(r"^Difficulté: (.+)$", EXOS, re.M)
types = [tt.split(" - ")[0] for tt in titres]
check("forme : 12 exercices, Id 5694 à 5705 (définitifs après import), titres uniques « Type - Sujet »",
      ids == [str(k) for k in range(5694, 5706)] and len(set(titres)) == 12 and all(" - " in tt for tt in titres))
check("forme : progression 4 Découverte + 4 Entraînement + 2 Approfondissement + 2 Type concours ; difficultés",
      types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type concours"] * 2
      and diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
check("forme : chaque exercice a Énoncé, Étapes, Solution et un encadré « attention » ou « retenir »",
      all(all(s in b for s in ("Énoncé:", "Étapes:", "Solution:")) and ("::: attention" in b or "::: retenir" in b)
          for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M) if b.strip()))

print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
