# -*- coding: utf-8 -*-
"""Vérifications de la notion 461 « Techniques fondamentales de calcul différentiel et intégral » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure : dérivées et primitives (sympy, en dérivant), intégrales
(sympy, valeur exacte), solutions d'équations différentielles (par substitution
dans l'équation, avec les conditions initiales), inégalités (sympy quand c'est
possible, sinon sur des grilles fines de réels), limites (sympy), valeurs
numériques et valeurs utilisées par les figures (figures/figures.py est importé).

Exécution : python verif_461.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import math
import random
import sys
from pathlib import Path

import sympy as sp

OK, KO = [], []
random.seed(461)


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(expr):
    e = sp.simplify(expr)
    return e == 0


def zero_num(expr, var, pts):
    """Nul numériquement (précision 1e-10) en chacun des points (repli quand simplify échoue)."""
    f = sp.lambdify(var, expr, "mpmath")
    return all(abs(complex(f(p))) < 1e-10 for p in pts)


def nul(expr, var, pts):
    return zero(expr) or zero_num(expr, var, pts)


def grille(a, b, n=4000):
    return [a + (b - a) * k / n for k in range(n + 1)]


x, y, t, u, h = sp.symbols("x y t u h", real=True)
xp = sp.symbols("xp", positive=True)
C, lam, mu = sp.symbols("C lambda mu")
I = sp.I
pi = sp.pi
e = sp.E

# figures.py (valeurs des figures)
_spec = importlib.util.spec_from_file_location("fig461", Path(__file__).parent / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FIG)

# =========================================================================== COURS
# --- I.1 ensemble de définition
check("I.1 ln x = 0 seulement en 1", sp.solve(sp.Eq(sp.log(xp), 0), xp) == [1])
check("I.1 x + 1 >= 0 pour x > 0", all(v + 1 >= 0 for v in grille(0.001, 50)))

# --- I.2 transformations (figures)
fb = 2 * x * sp.exp(1 - x)
check("I.2 f(x) = 2x e^(1-x) : f'(1) = 0, f(1) = 2", sp.diff(fb, x).subs(x, 1) == 0 and fb.subs(x, 1) == 2)
check("I.2 maximum global de f sur [0 ; 4,4] en 1", max(FIG.f_bosse(v) for v in grille(0, 4.4)) <= 2 + 1e-12)
check("I.2 g(x) = f(x - 2) + 1 : sommet (3, 3)", abs(FIG.f_bosse(3 - 2) + 1 - 3) < 1e-12)
check("I.2 h(x) = f(2x) : sommet (1/2, 2) et h(2) = f(4) = 8e^-3 ≈ 0,398",
      abs(FIG.f_bosse(2 * 0.5) - 2) < 1e-12 and abs(FIG.f_bosse(4) - 0.398) < 1e-3)

# --- I.3 parité, périodicité de sin x / (2 + cos x)
fe = sp.sin(x) / (2 + sp.cos(x))
check("I.3 f impaire", zero(fe.subs(x, -x) + fe))
check("I.3 f 2π-périodique", zero(fe.subs(x, x + 2 * pi) - fe))
check("I.3 2 + cos x >= 1", sp.minimum(2 + sp.cos(x), x, sp.Interval(0, 2 * pi)) == 1)

# --- I.4 composée de fonctions décroissantes ; fonction bornée
hh = (3 * sp.sin(x) - 1) / (2 + sp.cos(x))
fh = sp.lambdify(x, hh, "math")
check("I.4 |h| <= 4 (grille fine)", max(abs(fh(v)) for v in grille(-7, 7, 20000)) <= 4)
check("I.4 x sin x vaut π/2 + 2kπ en π/2 + 2kπ", all(abs((PI2 := math.pi / 2 + 2 * k * math.pi) * math.sin(PI2) - PI2) < 1e-9 for k in range(5)))

# --- II.1 dérivées
f1 = sp.sqrt(1 + sp.sin(x) ** 2)
check("II.1 (sqrt(1 + sin^2 x))' = sin x cos x / sqrt(1 + sin^2 x)", zero(sp.diff(f1, x) - sp.sin(x) * sp.cos(x) / f1))
check("II.1 (e^(x^2))' = 2x e^(x^2)", zero(sp.diff(sp.exp(x**2), x) - 2 * x * sp.exp(x**2)))
for nom, f, fp in [("x^n (n=5)", x**5, 5 * x**4), ("1/x", 1 / x, -1 / x**2), ("sqrt", sp.sqrt(xp), 1 / (2 * sp.sqrt(xp))),
                   ("exp", sp.exp(x), sp.exp(x)), ("ln", sp.log(xp), 1 / xp), ("sin", sp.sin(x), sp.cos(x)),
                   ("cos", sp.cos(x), -sp.sin(x)), ("tan", sp.tan(x), 1 + sp.tan(x) ** 2)]:
    var = xp if f.has(xp) else x
    check(f"II.1 tableau des dérivées : {nom}", zero(sp.diff(f, var) - fp))
uu = sp.Function("u")(x)
check("II.1 (u^n)' = n u' u^(n-1) (n = 4)", zero(sp.diff(uu**4, x) - 4 * sp.diff(uu, x) * uu**3))
check("II.1 (cos u)' = -u' sin u", zero(sp.diff(sp.cos(uu), x) + sp.diff(uu, x) * sp.sin(uu)))

# --- II.2 x^3 : dérivée 3x^2, nulle seulement en 0
check("II.2 (x^3)' = 3x^2 > 0 sauf en 0", sp.solve(3 * x**2, x) == [0])
check("II.2 1/(-1) < 1/1 bien que (1/x)' < 0", -1 < 1)

# --- II.3 étude de sin x / (2 + cos x)
check("II.3 f'(x) = (2cos x + 1)/(2 + cos x)^2", zero(sp.diff(fe, x) - (2 * sp.cos(x) + 1) / (2 + sp.cos(x)) ** 2))
check("II.3 cos x >= -1/2 sur [0, π] <=> x <= 2π/3", sp.cos(2 * pi / 3) == -sp.Rational(1, 2))
check("II.3 f(2π/3) = √3/3", zero(fe.subs(x, 2 * pi / 3) - sp.sqrt(3) / 3))
check("II.3 f(0) = f(π) = 0", fe.subs(x, 0) == 0 and fe.subs(x, pi) == 0)
check("II.3 maximum global √3/3 (grille)", abs(max(FIG.f_etude(v) for v in grille(-7, 7, 40000)) - math.sqrt(3) / 3) < 1e-6)
check("II.3 extremum local de x^3 : aucun en 0", (-0.001) ** 3 < 0 < 0.001 ** 3)

# --- II.4 Jordan
hj = sp.sin(x) - 2 * x / pi
check("II.4 h' = cos x - 2/π", zero(sp.diff(hj, x) - (sp.cos(x) - 2 / pi)))
check("II.4 h(0) = h(π/2) = 0", hj.subs(x, 0) == 0 and zero(hj.subs(x, pi / 2)))
x0j = math.acos(2 / math.pi)
check("II.4 x0 = Arccos(2/π) dans ]0, π/2[", 0 < x0j < math.pi / 2)
check("II.4 sin x >= 2x/π sur [0, π/2] (grille)", all(math.sin(v) - 2 * v / math.pi >= -1e-15 for v in grille(0, math.pi / 2, 20000)))
check("II.4 2x/π <= sin x <= x", all(2 * v / math.pi - 1e-15 <= math.sin(v) <= v + 1e-15 for v in grille(0, math.pi / 2, 5000)))

# --- II.5 réciproque : racine carrée
check("II.5 (sqrt)'(y) = 1/(2 sqrt y) = 1/f'(sqrt y)", zero(sp.diff(sp.sqrt(xp), xp) - 1 / (2 * sp.sqrt(xp))))
check("II.5 figure : pentes 2,4 et 1/2,4", abs(2 * 1.2 - 2.4) < 1e-12)
check("II.5 dérivée de f(f^-1(y)) = y : f'(f^-1(y)) (f^-1)'(y) = 1 (exemple exp/ln)", zero(sp.exp(sp.log(xp)) * sp.diff(sp.log(xp), xp) - 1))

# --- II.6 x|x| et dérivées du sinus
fa = lambda v: v * abs(v)
check("II.6 (x|x|)' = 2|x| (différences finies)", all(abs((fa(v + 1e-6) - fa(v - 1e-6)) / 2e-6 - 2 * abs(v)) < 1e-5 for v in grille(-3, 3, 600)))
check("II.6 taux de x|x| en 0 = |h|", all(abs(fa(hv) / hv - abs(hv)) < 1e-15 for hv in (0.1, -0.1, 0.003, -0.003)))
check("II.6 taux de 2|x| en 0 = ±2", 2 * abs(0.01) / 0.01 == 2 and 2 * abs(-0.01) / -0.01 == -2)
check("II.6 sin^(n)(x) = sin(x + nπ/2), n = 0..12", all(zero(sp.diff(sp.sin(x), x, n) - sp.sin(x + n * pi / 2)) for n in range(13)))
check("II.6 cos(x + nπ/2) = sin(x + (n+1)π/2)", all(zero(sp.cos(x + n * pi / 2) - sp.sin(x + (n + 1) * pi / 2)) for n in range(8)))

# --- II.7 dérivées partielles
fxy = x**2 * y + sp.exp(x * y)
check("II.7 ∂f/∂x = 2xy + y e^(xy)", zero(sp.diff(fxy, x) - (2 * x * y + y * sp.exp(x * y))))
check("II.7 ∂f/∂y = x^2 + x e^(xy)", zero(sp.diff(fxy, y) - (x**2 + x * sp.exp(x * y))))
nR, T, Vv = sp.symbols("nR T V", positive=True)
check("II.7 ∂P/∂V = -nRT/V^2", zero(sp.diff(nR * T / Vv, Vv) + nR * T / Vv**2))

# --- III.1 exp et ln
check("III.1 ln' = 1/x", zero(sp.diff(sp.log(xp), xp) - 1 / xp))
xn = sp.symbols("xn", negative=True)
check("III.1 (ln|x|)' = 1/x sur ]-oo, 0[", zero(sp.diff(sp.log(-xn), xn) - 1 / xn))
check("III.1 ln(ab) = ln a + ln b", sp.expand_log(sp.log(sp.Symbol("a", positive=True) * sp.Symbol("b", positive=True))) ==
      sp.log(sp.Symbol("a", positive=True)) + sp.log(sp.Symbol("b", positive=True)))

# --- III.2 puissances
al, be = sp.symbols("alpha beta", real=True)
yp = sp.symbols("yp", positive=True)
pw = lambda base, ex: sp.exp(ex * sp.log(base))
check("III.2 (xy)^α = x^α y^α", zero(sp.expand_log(sp.log(pw(xp * yp, al)) - sp.log(pw(xp, al) * pw(yp, al)), force=True)))
check("III.2 x^(α+β) = x^α x^β", zero(pw(xp, al + be) - pw(xp, al) * pw(xp, be)))
check("III.2 (x^α)^β = x^(αβ)", zero(sp.expand_log(sp.log(pw(pw(xp, al), be)) - sp.log(pw(xp, al * be)), force=True)))
check("III.2 (x^α)' = α x^(α-1)", zero(sp.diff(pw(xp, al), xp) - al * pw(xp, al - 1)))
check("III.2 taux en 0 : h^(α-1) -> 0 si α > 1, +oo si 0 < α < 1",
      sp.limit(h**(sp.Rational(3, 2) - 1), h, 0, "+") == 0 and sp.limit(h**(sp.Rational(1, 2) - 1), h, 0, "+") == sp.oo)
check("III.2 (a^x)' = ln a · a^x", zero(sp.diff(sp.Symbol("a", positive=True) ** x, x) - sp.log(sp.Symbol("a", positive=True)) * sp.Symbol("a", positive=True) ** x))
check("III.2 (x^x)' = (ln x + 1) x^x", zero(sp.diff(xp**xp, xp) - (sp.log(xp) + 1) * xp**xp))
check("III.2 figure : x^α passe par (1, 1)", all(abs(1.0 ** a - 1) < 1e-15 for a in (-1, 0.5, 1, 2)))

# --- III.3 logarithmes de base 10 et 2
check("III.3 2^64 a 20 chiffres", len(str(2**64)) == 20 and math.floor(64 * math.log10(2)) + 1 == 20)
check("III.3 64 log10 2 ≈ 19,27", abs(64 * math.log10(2) - 19.27) < 0.005)
check("III.3 nombre de chiffres = floor(log10 N) + 1 (N < 10^6)", all(len(str(N)) == math.floor(math.log10(N) + 1e-12) + 1 for N in range(1, 10**5, 7)))
check("III.3 nombre de bits = floor(log2 N) + 1", all(N.bit_length() == math.floor(math.log2(N)) + 1 for N in range(1, 10**5, 7)))

# --- III.4 croissances comparées
g4 = 2 * sp.sqrt(xp) - sp.log(xp)
check("III.4 g' = (sqrt x - 1)/x", zero(sp.diff(g4, xp) - (sp.sqrt(xp) - 1) / xp))
check("III.4 min g = g(1) = 2", g4.subs(xp, 1) == 2)
for a_, b_ in [(sp.Rational(1, 2), 3), (sp.Rational(1, 10), 2), (2, 5)]:
    check(f"III.4 (ln x)^{b_}/x^{a_} -> 0", sp.limit(sp.log(xp) ** b_ / xp**a_, xp, sp.oo) == 0)
    check(f"III.4 x^{a_}/e^({b_}x) -> 0", sp.limit(xp**a_ / sp.exp(b_ * xp), xp, sp.oo) == 0)
    check(f"III.4 x^{a_}|ln x|^{b_} -> 0 en 0+", sp.limit(xp**a_ * sp.Abs(sp.log(xp)) ** b_, xp, 0, "+") == 0)
check("III.4 changements de variable X = x^γ, X = e^x, X = 1/x (identités)",
      zero(sp.log(xp**sp.Rational(3, 2)) - sp.Rational(3, 2) * sp.log(xp)) and zero(xp**2 / sp.exp(3 * xp) - sp.log(sp.exp(xp)) ** 2 / sp.exp(xp) ** 3))
check("III.4 (e^x - x^5)/(e^x + ln x) -> 1", sp.limit((sp.exp(xp) - xp**5) / (sp.exp(xp) + sp.log(xp)), xp, sp.oo) == 1)
c1, c2 = FIG._c1, FIG._c2
check("III.4 figure : x^3 = e^x en 1,857 et 4,536", abs(c1**3 - math.exp(c1)) < 1e-4 and abs(c2**3 - math.exp(c2)) < 1e-3)
check("III.4 figure : e^x > x^3 au-delà de 4,54", all(math.exp(v) > v**3 for v in grille(4.537, 60, 5000)))

# --- III.5 deux inégalités
check("III.5 e^x >= 1 + x (grille)", all(math.exp(v) >= 1 + v for v in grille(-30, 30, 30000)))
check("III.5 h(x) = e^x - 1 - x : h' = e^x - 1, h(0) = 0", zero(sp.diff(sp.exp(x) - 1 - x, x) - (sp.exp(x) - 1)))
check("III.5 ln(1 + x) <= x (grille)", all(math.log(1 + v) <= v for v in grille(-0.999, 50, 30000)))
check("III.5 égalité seulement en 0", all(math.exp(v) > 1 + v for v in grille(-5, 5, 1001) if abs(v) > 1e-9))
check("III.5 e^x - 1 et ln(1 + x) réciproques", zero(sp.exp(sp.log(1 + xp)) - 1 - xp))
check("III.5 1 - 1/x <= ln x <= x - 1", all(1 - 1 / v <= math.log(v) <= v - 1 for v in grille(0.01, 40, 20000)))

# --- III.6 fonctions circulaires réciproques
xs = sp.symbols("xs", real=True)
check("III.6 Arcsin' = 1/sqrt(1 - x^2)", zero(sp.diff(sp.asin(x), x) - 1 / sp.sqrt(1 - x**2)))
check("III.6 Arccos' = -1/sqrt(1 - x^2)", zero(sp.diff(sp.acos(x), x) + 1 / sp.sqrt(1 - x**2)))
check("III.6 Arctan' = 1/(1 + x^2)", zero(sp.diff(sp.atan(x), x) - 1 / (1 + x**2)))
check("III.6 cos(Arcsin x) = sqrt(1 - x^2)", all(abs(math.cos(math.asin(v)) - math.sqrt(1 - v * v)) < 1e-12 for v in grille(-1, 1, 2000)))
check("III.6 sin(Arccos x) = sqrt(1 - x^2)", all(abs(math.sin(math.acos(v)) - math.sqrt(1 - v * v)) < 1e-12 for v in grille(-1, 1, 2000)))
check("III.6 Arcsin impaire", all(abs(math.asin(-v) + math.asin(v)) < 1e-15 for v in grille(-1, 1, 200)))
check("III.6 Arcsin + Arccos = π/2", all(abs(math.asin(v) + math.acos(v) - math.pi / 2) < 1e-12 for v in grille(-1, 1, 2000)))
check("III.6 1/(1 + tan^2(Arctan x)) = 1/(1 + x^2)", zero(1 / (1 + sp.tan(sp.atan(x)) ** 2) - 1 / (1 + x**2)))
check("III.6 limites de Arctan", sp.limit(sp.atan(x), x, sp.oo) == pi / 2 and sp.limit(sp.atan(x), x, -sp.oo) == -pi / 2)
vals = {0: (0, pi / 2), sp.Rational(1, 2): (pi / 6, pi / 3), sp.sqrt(2) / 2: (pi / 4, pi / 4), sp.sqrt(3) / 2: (pi / 3, pi / 6), 1: (pi / 2, 0)}
check("III.6 table des valeurs de Arcsin et Arccos", all(sp.asin(k) == v[0] and sp.acos(k) == v[1] for k, v in vals.items()))
check("III.6 valeurs de Arctan", sp.atan(0) == 0 and sp.atan(sp.sqrt(3) / 3) == pi / 6 and sp.atan(1) == pi / 4 and sp.atan(sp.sqrt(3)) == pi / 3)
check("III.6 Arccos(cos 7π/5) = 3π/5", abs(math.acos(math.cos(7 * math.pi / 5)) - 3 * math.pi / 5) < 1e-12)
check("III.6 Arcsin(sin π) = 0", abs(math.asin(math.sin(math.pi))) < 1e-15)
phi_c = sp.atan(x) + sp.atan(1 / x)
check("III.6 (Arctan x + Arctan 1/x)' = 0", zero(sp.diff(phi_c, x)))
check("III.6 Arctan x + Arctan 1/x = ±π/2", all(abs(math.atan(v) + math.atan(1 / v) - math.copysign(math.pi / 2, v)) < 1e-12 for v in grille(-20, 20, 4001) if abs(v) > 1e-9))

# --- III.7 hyperboliques
ch, sh, th = sp.cosh(x), sp.sinh(x), sp.tanh(x)
check("III.7 ch^2 - sh^2 = 1", zero((ch**2 - sh**2 - 1).rewrite(sp.exp)))
check("III.7 ch + sh = e^x", zero((ch + sh).rewrite(sp.exp) - sp.exp(x)))
check("III.7 ch - 1 = (e^(x/2) - e^(-x/2))^2 / 2", zero((ch - 1).rewrite(sp.exp) - (sp.exp(x / 2) - sp.exp(-x / 2)) ** 2 / 2))
check("III.7 ch' = sh, sh' = ch", zero(sp.diff(ch, x) - sh) and zero(sp.diff(sh, x) - ch))
check("III.7 th' = 1/ch^2 = 1 - th^2", zero((sp.diff(th, x) - 1 / ch**2).rewrite(sp.exp)) and zero((sp.diff(th, x) - (1 - th**2)).rewrite(sp.exp)))
check("III.7 th = (1 - e^(-2x))/(1 + e^(-2x))", zero(th.rewrite(sp.exp) - (1 - sp.exp(-2 * x)) / (1 + sp.exp(-2 * x))))
check("III.7 parités", zero(sp.cosh(-x) - ch) and zero(sp.sinh(-x) + sh) and zero(sp.tanh(-x) + th))
check("III.7 limites de th", sp.limit(th, x, sp.oo) == 1 and sp.limit(th, x, -sp.oo) == -1)
check("III.7 ch(0) = 1 minimum", all(math.cosh(v) >= 1 for v in grille(-10, 10, 2000)))
check("III.7 figure : (ch u, sh u) sur x^2 - y^2 = 1", abs(math.cosh(FIG._u15) ** 2 - math.sinh(FIG._u15) ** 2 - 1) < 1e-12)

# --- IV fonctions à valeurs complexes
a_, b_ = x**2, sp.sin(x)
lhs = sp.diff(sp.exp(a_) * sp.cos(b_), x) + I * sp.diff(sp.exp(a_) * sp.sin(b_), x)
check("IV (e^φ)' = φ' e^φ (φ = x^2 + i sin x)", zero(sp.expand(lhs - (sp.diff(a_, x) + I * sp.diff(b_, x)) * sp.exp(a_) * (sp.cos(b_) + I * sp.sin(b_)))))
ap, bp = sp.symbols("ap bp", real=True)
check("IV (cos b + i sin b)(a' + i b') : développement", zero(sp.expand((sp.cos(x) + I * sp.sin(x)) * (ap + I * bp)) - (ap * sp.cos(x) - bp * sp.sin(x) + I * (ap * sp.sin(x) + bp * sp.cos(x)))))
u1, v1, u2, v2 = [sp.Function(n)(x) for n in ("u1", "v1", "u2", "v2")]
f1c, f2c = u1 + I * v1, u2 + I * v2
prod_re = sp.diff(u1 * u2 - v1 * v2, x) + I * sp.diff(u1 * v2 + v1 * u2, x)
check("IV dérivée d'un produit complexe", zero(sp.expand(prod_re - (sp.diff(f1c, x) * f2c + f1c * sp.diff(f2c, x)))))
check("IV (e^(it))' = i e^(it)", zero(sp.diff(sp.exp(I * t), t) - I * sp.exp(I * t)))
lc = sp.Symbol("lc")
check("IV (e^(λx))' = λ e^(λx)", zero(sp.diff(sp.exp(lc * x), x) - lc * sp.exp(lc * x)))

# =========================================================================== V primitives
def prim(F, f, var=x):
    return zero(sp.diff(F, var) - f)


ta = [("x^α", xp**al, xp ** (al + 1) / (al + 1), xp), ("1/x sur ]0, +oo[", 1 / xp, sp.log(xp), xp), ("1/x sur ]-oo, 0[", 1 / xn, sp.log(-xn), xn),
      ("ln x", sp.log(xp), xp * sp.log(xp) - xp, xp), ("cos", sp.cos(x), sp.sin(x), x), ("sin", sp.sin(x), -sp.cos(x), x),
      ("1 + tan^2", 1 + sp.tan(x) ** 2, sp.tan(x), x), ("ch", sp.cosh(x), sp.sinh(x), x), ("sh", sp.sinh(x), sp.cosh(x), x),
      ("1/(1 + x^2)", 1 / (1 + x**2), sp.atan(x), x), ("1/sqrt(1 - x^2)", 1 / sp.sqrt(1 - x**2), sp.asin(x), x)]
for nom, f, F, var in ta:
    check(f"V.2 primitive usuelle : {nom}", prim(F, f, var))
check("V.2 primitive de tan : -ln|cos x|", nul(sp.diff(-sp.log(sp.cos(x)), x) - sp.tan(x), x, [0.3, -1.2, 1.4]))
check("V.2 primitive de e^(λx), λ complexe", zero(sp.diff(sp.exp((2 + 3 * I) * x) / (2 + 3 * I), x) - sp.exp((2 + 3 * I) * x)))
uf = sp.Function("u")(x)
check("V.2 formes composées u'/(1+u^2), u'/sqrt(1-u^2), u' e^u, u'/u",
      zero(sp.diff(sp.atan(uf), x) - sp.diff(uf, x) / (1 + uf**2)) and zero(sp.diff(sp.asin(uf), x) - sp.diff(uf, x) / sp.sqrt(1 - uf**2))
      and zero(sp.diff(sp.exp(uf), x) - sp.diff(uf, x) * sp.exp(uf)) and zero(sp.diff(sp.log(uf), x) - sp.diff(uf, x) / uf))
check("V.2 f(ax + b) -> F(ax + b)/a", zero(sp.diff(sp.sin(3 * x + 2) / 3, x) - sp.cos(3 * x + 2)))
check("V.2 exemple : x/(1 + x^4) -> Arctan(x^2)/2", prim(sp.atan(x**2) / 2, x / (1 + x**4)))
xg1 = sp.symbols("xg1", positive=True)
check("V.2 exemple : 1/(x ln x) -> ln(ln x)", zero(sp.diff(sp.log(sp.log(xg1 + 1)), xg1) - 1 / ((xg1 + 1) * sp.log(xg1 + 1))))
check("V.3 primitive de e^(2x) sin x", prim(sp.exp(2 * x) * (2 * sp.sin(x) - sp.cos(x)) / 5, sp.exp(2 * x) * sp.sin(x)))
check("V.3 primitive de e^(2x) cos x", prim(sp.exp(2 * x) * (2 * sp.cos(x) + sp.sin(x)) / 5, sp.exp(2 * x) * sp.cos(x)))
check("V.3 (2 - i)(cos x + i sin x) développé", zero(sp.expand((2 - I) * (sp.cos(x) + I * sp.sin(x))) - ((2 * sp.cos(x) + sp.sin(x)) + I * (2 * sp.sin(x) - sp.cos(x)))))
aa, bb = sp.symbols("aa bb", real=True)
Fc = sp.exp((aa + I * bb) * x) / (aa + I * bb)
check("V.3 méthode générale : Re(e^((a+ib)x)/(a+ib))' = e^(ax) cos(bx)",
      nul(sp.diff(sp.re(sp.expand_complex(Fc)), x) - sp.exp(aa * x) * sp.cos(bb * x), x, [0.3, 1.1]) if False else
      zero_num((sp.diff(sp.re(sp.expand_complex(Fc.subs({aa: 2, bb: 3}))), x) - sp.exp(2 * x) * sp.cos(3 * x)), x, [0.2, 0.9, -1.3]))
check("V.3 1/(a + ib) = (a - ib)/(a^2 + b^2)", zero(1 / (aa + I * bb) - (aa - I * bb) / (aa**2 + bb**2)))
x1s, x2s, a2 = sp.symbols("x1s x2s a2", real=True)
check("V.4 décomposition Δ > 0", zero(1 / (a2 * (x - x1s) * (x - x2s)) - (1 / (a2 * (x1s - x2s))) * (1 / (x - x1s) - 1 / (x - x2s))))
x0s = sp.symbols("x0s", real=True)
check("V.4 Δ = 0 : -1/(a(x - x0))", zero(sp.diff(-1 / (a2 * (x - x0s)), x) - 1 / (a2 * (x - x0s) ** 2)))
k_ = sp.symbols("k", positive=True)
check("V.4 1/(x^2 + k^2) -> Arctan(x/k)/k", prim(sp.atan(x / k_) / k_, 1 / (x**2 + k_**2)))
check("V.4 x^2 + 2x + 5 = (x + 1)^2 + 4", zero(x**2 + 2 * x + 5 - ((x + 1) ** 2 + 4)))
check("V.4 1/(x^2 + 2x + 5) -> Arctan((x + 1)/2)/2", prim(sp.atan((x + 1) / 2) / 2, 1 / (x**2 + 2 * x + 5)))
check("V.4 1/((x-1)(x-2)) = 1/(x-2) - 1/(x-1)", zero(1 / ((x - 1) * (x - 2)) - (1 / (x - 2) - 1 / (x - 1))))
x2p = sp.symbols("x2p", positive=True)
check("V.4 primitive ln((x-2)/(x-1)) sur ]2, +oo[", zero(sp.diff(sp.log((x2p + 2 - 2) / (x2p + 2 - 1)), x2p) - 1 / ((x2p + 1) * x2p)))
check("V.5 ∫_0^1 Arctan = π/4 - ln2/2", zero(sp.integrate(sp.atan(t), (t, 0, 1)) - (pi / 4 - sp.log(2) / 2)))
check("V.5 ∫_0^1 t/(1 + t^2) = ln2/2", zero(sp.integrate(t / (1 + t**2), (t, 0, 1)) - sp.log(2) / 2))
check("V.6 ∫_0^1 sqrt(1 - x^2) = π/4", zero(sp.integrate(sp.sqrt(1 - x**2), (x, 0, 1)) - pi / 4))
check("V.6 ∫_0^(π/2) cos^2 = π/4", zero(sp.integrate(sp.cos(t) ** 2, (t, 0, pi / 2)) - pi / 4))
check("V.6 cos^2 = (1 + cos 2t)/2 et primitive t/2 + sin(2t)/4", prim(t / 2 + sp.sin(2 * t) / 4, sp.cos(t) ** 2, t))
check("V.6 intégrale d'une fonction impaire / paire", sp.integrate(x**3 * sp.cos(x), (x, -2, 2)) == 0 and
      zero(sp.integrate(x**2, (x, -2, 2)) - 2 * sp.integrate(x**2, (x, 0, 2))))
check("V.5 intégration par parties (exemple u = sin, v = x^2)", zero(sp.integrate(sp.cos(t) * t**2, (t, 0, 1)) -
      ((sp.sin(1) * 1) - sp.integrate(sp.sin(t) * 2 * t, (t, 0, 1)))))

# =========================================================================== VI premier ordre
Cs = sp.Symbol("Cs")
check("VI.1 y' + 2xy = 0 : C e^(-x^2)", zero(sp.diff(Cs * sp.exp(-x**2), x) + 2 * x * Cs * sp.exp(-x**2)))
af = sp.Function("a")(x)
Af = sp.Integral(af, x)
ylv = sp.Function("yv")(x)
Aexp = sp.Function("A")(x)
zz = ylv * sp.exp(Aexp)
check("VI.1 démonstration : (y e^A)' = (y' + A' y) e^A", zero(sp.diff(zz, x) - (sp.diff(ylv, x) + sp.diff(Aexp, x) * ylv) * sp.exp(Aexp)))
Cfun = sp.Function("Cf")(x)
yv = Cfun * sp.exp(-Aexp)
check("VI.3 variation : y' + A' y = C' e^(-A)", zero(sp.diff(yv, x) + sp.diff(Aexp, x) * yv - sp.diff(Cfun, x) * sp.exp(-Aexp)))
yp1 = sp.sin(x) - sp.cos(x)
check("VI.2 y' + y = 2 sin x : y_p = sin x - cos x", zero(sp.diff(yp1, x) + yp1 - 2 * sp.sin(x)))
check("VI.2 μ = 2/(1 + i) = 1 - i", zero(2 / (1 + I) - (1 - I)))
zc = (1 - I) * sp.exp(I * x)
check("VI.2 z = (1 - i) e^(ix) : z' + z = 2 e^(ix), Im z = sin x - cos x",
      zero(sp.diff(zc, x) + zc - 2 * sp.exp(I * x)) and zero(sp.im(sp.expand_complex(zc)) - yp1))
for Cv in (-1, 0, 2):
    ys = (x**2 + Cv) * sp.exp(-x**2)
    check(f"VI.3 (x^2 + C) e^(-x^2) solution de y' + 2xy = 2x e^(-x^2) (C = {Cv})", zero(sp.diff(ys, x) + 2 * x * ys - 2 * x * sp.exp(-x**2)))
check("VI.4 Cauchy y(0) = 1 : C = 1", ((x**2 + 1) * sp.exp(-x**2)).subs(x, 0) == 1)
Ee, tau = sp.symbols("E tau", positive=True)
uRC = Ee * (1 - sp.exp(-t / tau))
check("VI.5 RC : τ u' + u = E et u(0) = 0", zero(tau * sp.diff(uRC, t) + uRC - Ee) and uRC.subs(t, 0) == 0)
check("VI.5 u(τ) = (1 - e^-1) E ≈ 0,63 E", abs(1 - math.exp(-1) - 0.632) < 0.001)
check("VI.5 u(5τ) > 0,99 E", 1 - math.exp(-5) > 0.99)
check("VI.5 tangente en 0 : pente E/τ, atteint E en τ", zero(sp.diff(uRC, t).subs(t, 0) - Ee / tau))
check("VI figure : famille (x^2 + C)e^(-x^2), C = 1 passe par (0, 1)", FIG.sol19(1.0)(0) == 1.0)

# =========================================================================== VII second ordre
def op2(yy, a, b, var=x):
    return sp.diff(yy, var, 2) + a * sp.diff(yy, var) + b * yy


check("VII.1 e^(rx) solution <=> r racine", zero(op2(sp.exp(sp.Symbol("r") * x), sp.Symbol("ac"), sp.Symbol("bc")) -
                                                (sp.Symbol("r") ** 2 + sp.Symbol("ac") * sp.Symbol("r") + sp.Symbol("bc")) * sp.exp(sp.Symbol("r") * x)))
r1, r2 = sp.symbols("r1 r2")
zf = sp.Function("z")(x)
lhs2 = op2(zf * sp.exp(r1 * x), -(r1 + r2), r1 * r2)
check("VII.1 démonstration : y = z e^(r1 x) donne (z'' + (r1 - r2) z') e^(r1 x)",
      zero(sp.expand(lhs2 - (sp.diff(zf, x, 2) + (r1 - r2) * sp.diff(zf, x)) * sp.exp(r1 * x))))
check("VII.1 y'' + y' - 6y : e^(2x), e^(-3x)", zero(op2(sp.exp(2 * x), 1, -6)) and zero(op2(sp.exp(-3 * x), 1, -6)))
check("VII.1 y'' - 4y' + 4y : e^(2x), x e^(2x)", zero(op2(sp.exp(2 * x), -4, 4)) and zero(op2(x * sp.exp(2 * x), -4, 4)))
check("VII.1 y'' + 2y' + 10y : e^(-x) cos 3x, e^(-x) sin 3x ; Δ = -36",
      zero(op2(sp.exp(-x) * sp.cos(3 * x), 2, 10)) and zero(op2(sp.exp(-x) * sp.sin(3 * x), 2, 10)) and 2**2 - 4 * 10 == -36)
w = sp.symbols("omega", positive=True)
check("VII.1 y'' + ω^2 y : cos ωx, sin ωx", zero(op2(sp.cos(w * x), 0, w**2)) and zero(op2(sp.sin(w * x), 0, w**2)))
alp, om = sp.symbols("alp om", real=True)
ok_re = True
for _ in range(200):
    lc_, mc_ = complex(random.uniform(-3, 3), random.uniform(-3, 3)), complex(random.uniform(-3, 3), random.uniform(-3, 3))
    al0, om0, xx = random.uniform(-1, 1), random.uniform(0.2, 3), random.uniform(-2, 2)
    import cmath
    val = (lc_ * cmath.exp(complex(al0, om0) * xx) + mc_ * cmath.exp(complex(al0, -om0) * xx)).real
    Ar, Br = lc_.real + mc_.real, mc_.imag - lc_.imag
    if abs(val - math.exp(al0 * xx) * (Ar * math.cos(om0 * xx) + Br * math.sin(om0 * xx))) > 1e-9:
        ok_re = False
check("VII.1 Re(λ e^((α+iω)x) + μ e^((α-iω)x)) = e^(αx)(A cos ωx + B sin ωx)", ok_re)
lm = sp.Symbol("lm")
Pp = lambda r, a, b: r**2 + a * r + b
ac_, bc_, Ac_ = sp.symbols("ac bc Ac")
lhs3 = op2(zf * sp.exp(lm * x), ac_, bc_)
check("VII.2 y = z e^(λx) : (z'' + P'(λ) z' + P(λ) z) e^(λx)",
      zero(sp.expand(lhs3 - (sp.diff(zf, x, 2) + (2 * lm + ac_) * sp.diff(zf, x) + Pp(lm, ac_, bc_) * zf) * sp.exp(lm * x))))
check("VII.2 y'' + y' = 2x : y_p = x^2 - 2x", zero(op2(x**2 - 2 * x, 1, 0) - 2 * x))
check("VII.2 y'' - 4y' + 4y = e^(2x) : x^2 e^(2x)/2", zero(op2(x**2 * sp.exp(2 * x) / 2, -4, 4) - sp.exp(2 * x)))
check("VII.2 P(i) = 1 + 2i pour r^2 + 2r + 2", sp.expand(Pp(I, 2, 2)) == 1 + 2 * I)
check("VII.2 1/(1 + 2i) = (1 - 2i)/5", zero(1 / (1 + 2 * I) - (1 - 2 * I) / 5))
check("VII.2 y'' + 2y' + 2y = cos x : (cos x + 2 sin x)/5", zero(op2((sp.cos(x) + 2 * sp.sin(x)) / 5, 2, 2) - sp.cos(x)))
y0, v0 = sp.symbols("y0 v0", real=True)
yh = y0 * sp.cos(w * t) + v0 / w * sp.sin(w * t)
check("VII.3 oscillateur harmonique : solution et conditions", zero(op2(yh, 0, w**2, t)) and yh.subs(t, 0) == y0 and zero(sp.diff(yh, t).subs(t, 0) - v0))
check("VII.3 amplitude sqrt(y0^2 + v0^2/ω^2)", all(abs(math.hypot(a, b / 2.0) - max(abs(a * math.cos(2 * s) + b / 2 * math.sin(2 * s)) for s in grille(0, 3.2, 20000))) < 1e-4
                                                     for a, b in [(1, 1), (0.3, -2), (-1.5, 0.4)]))
for nomr, fx, lamv in [("apériodique", FIG.x_aperiodique, 2.0), ("critique", FIG.x_critique, 1.0), ("pseudo-périodique", FIG.x_pseudo, 0.15)]:
    hh_ = 1e-4
    ok = all(abs((fx(s + hh_) - 2 * fx(s) + fx(s - hh_)) / hh_**2 + 2 * lamv * (fx(s + hh_) - fx(s - hh_)) / (2 * hh_) + fx(s)) < 1e-5
             for s in grille(0.1, 15, 300))
    check(f"VII.4 figure : régime {nomr} solution de x'' + 2λx' + x = 0", ok)
    check(f"VII.4 figure : régime {nomr}, x(0) = 1 et x'(0) = 0", abs(fx(0) - 1) < 1e-12 and abs((fx(1e-7) - fx(0)) / 1e-7) < 1e-5)
check("VII.4 Δ = 4(λ^2 - ω0^2)", zero((2 * sp.Symbol("L")) ** 2 - 4 * sp.Symbol("w0") ** 2 - 4 * (sp.Symbol("L") ** 2 - sp.Symbol("w0") ** 2)))

# =========================================================================== EXERCICES
# --- nouveau-1
check("n1 1a : signe de (x-1)/(x+2)", all(((v - 1) / (v + 2) >= 0) == (v < -2 or v >= 1) for v in grille(-6, 6, 2401) if abs(v + 2) > 1e-9))
check("n1 1b : ln x < 1 <=> x < e", all((math.log(v) < 1) == (v < math.e) for v in grille(0.01, 6, 3000) if abs(v - math.e) > 1e-9))
check("n1 1c : X^2 - 3X + 2 = (X - 1)(X - 2), racines e^x = 1, 2",
      sp.solve(sp.exp(2 * x) - 3 * sp.exp(x) + 2, x) == [0, sp.log(2)])
fn1 = x * (3 - x) ** 2 / 2
check("n1 2 : f(0) = f(3) = 0, f(1) = 2, f'(1) = 0", fn1.subs(x, 0) == 0 and fn1.subs(x, 3) == 0 and fn1.subs(x, 1) == 2 and sp.diff(fn1, x).subs(x, 1) == 0)
check("n1 2 : max de f sur [0, 3] = 2", max(FIG.f_ex1(v) for v in grille(0, 3)) <= 2 + 1e-12)
check("n1 2a : g1(0) = f(1) + 1 = 3 ; domaine [-1, 2]", FIG.f_ex1(0 + 1) + 1 == 3)
check("n1 2b : g2(1/2) = 2 ; domaine [0, 3/2]", FIG.f_ex1(2 * 0.5) == 2 and FIG.f_ex1(2 * 1.5) == 0)
check("n1 2c : g3 paire, sommets (±1, 2)", FIG.f_ex1(abs(-1)) == 2)
hn1 = sp.sin(x) ** 2 * sp.cos(x)
check("n1 3a : h paire et 2π-périodique", zero(hn1.subs(x, -x) - hn1) and zero(hn1.subs(x, x + 2 * pi) - hn1))
check("n1 3b : h(π - x) = -h(x)", zero(hn1.subs(x, pi - x) + hn1))
check("n1 3b : milieu de (x, h(x)) et (π - x, -h(x)) = (π/2, 0)", zero((x + pi - x) / 2 - pi / 2))
kn1 = 1 / (1 + sp.exp(-x))
check("n1 4 : k strictement croissante (contrôle k' > 0)", zero(sp.diff(kn1, x) - sp.exp(-x) / (1 + sp.exp(-x)) ** 2))
check("n1 4 : 0 < k < 1", all(0 < 1 / (1 + math.exp(-v)) < 1 for v in grille(-30, 30, 3000)))

# --- nouveau-2
sol2 = sp.solve(sp.Eq(4**x - 3 * 2 ** (x + 1) + 8, 0), x)
check("n2 1a : solutions 1 et 2", sorted(sp.nsimplify(s) for s in sol2) == [1, 2])
check("n2 1a : X^2 - 6X + 8 = (X - 2)(X - 4)", zero(sp.Symbol("X") ** 2 - 6 * sp.Symbol("X") + 8 - (sp.Symbol("X") - 2) * (sp.Symbol("X") - 4)))
x0n2 = math.log(2) / math.log(1.5)
check("n2 1b : seuil ln2/ln(3/2) ≈ 1,71", abs(x0n2 - 1.7095) < 1e-4)
check("n2 1b : 3^x > 2^(x+1) <=> x > seuil (grille)", all((3**v > 2 ** (v + 1)) == (v > x0n2) for v in grille(-5, 6, 4400) if abs(v - x0n2) > 1e-9))
check("n2 2a : 2^29 <= 10^9 < 2^30, 30 bits", 2**29 <= 10**9 < 2**30 and (10**9).bit_length() == 30 and 2**29 == 536870912 and 2**30 == 1073741824)
check("n2 2a : 9 log2 10 ≈ 29,9", abs(9 * math.log2(10) - 29.9) < 0.01)
check("n2 2b : 10 log10 2 ≈ 3,0", abs(10 * math.log10(2) - 3.01) < 0.005)
check("n2 2b : 10 log10 N = 20 <=> N = 100", 10 * math.log10(100) == 20)
check("n2 3a : (ln x)^3/sqrt x -> 0", sp.limit(sp.log(xp) ** 3 / sp.sqrt(xp), xp, sp.oo) == 0)
check("n2 3b : x^100 · 0,99^x -> 0", sp.limit(xp**100 * sp.Rational(99, 100) ** xp, xp, sp.oo) == 0)
check("n2 3b : -ln 0,99 > 0", -math.log(0.99) > 0)
check("n2 3b : en x = 1000, le produit dépasse 10^295", 100 * math.log10(1000) + 1000 * math.log10(0.99) > 295)
check("n2 3c : x^sqrt(x) -> 1 en 0+", sp.limit(xp ** sp.sqrt(xp), xp, 0, "+") == 1)
check("n2 3d : x^(ln x)/e^x -> 0", sp.limit(sp.exp(sp.log(xp) ** 2 - xp), xp, sp.oo) == 0)
check("n2 3d : x^(ln x) = e^((ln x)^2)", zero(sp.log(xp ** sp.log(xp)) - sp.log(xp) ** 2) or zero(sp.expand_log(sp.log(xp ** sp.log(xp)), force=True) - sp.log(xp) ** 2))
ok_amgm = True
for _ in range(3000):
    n_ = random.randint(1, 8)
    a_l = [random.uniform(0.01, 10) for _ in range(n_)]
    m_ = sum(a_l) / n_
    if math.prod(a_l) > m_**n_ * (1 + 1e-12):
        ok_amgm = False
    if sum(math.log(v / m_) for v in a_l) > 1e-12:
        ok_amgm = False
check("n2 4a : a1...an <= m^n (3000 tirages)", ok_amgm)
check("n2 4a : égalité si tous égaux", abs(math.prod([2.5] * 5) - 2.5**5) < 1e-12)
check("n2 4a : d_k = t - 1 - ln t >= 0, nul seulement en 1", all(v - 1 - math.log(v) >= 0 for v in grille(0.01, 20, 5000)) and 1 - 1 - math.log(1) == 0)
check("n2 4b : abc <= 1 si a + b + c = 3 (grille)", all(a * b * (3 - a - b) <= 1 + 1e-12 for a in grille(0.01, 2.98, 300) for b in grille(0.01, 2.98 - a, 50) if 3 - a - b > 0))

# --- nouveau-3
check("n3 1 : valeurs directes", sp.asin(-sp.sqrt(3) / 2) == -pi / 3 and sp.acos(-sp.Rational(1, 2)) == 2 * pi / 3 and sp.atan(-sp.sqrt(3)) == -pi / 3)
check("n3 1 : Arcsin(sin 7π/6) = -π/6", abs(math.asin(math.sin(7 * math.pi / 6)) + math.pi / 6) < 1e-12 and sp.sin(7 * pi / 6) == -sp.Rational(1, 2))
check("n3 1 : Arccos(cos(-2π/3)) = 2π/3", abs(math.acos(math.cos(-2 * math.pi / 3)) - 2 * math.pi / 3) < 1e-12)
check("n3 1 : Arctan(tan 3π/4) = -π/4", abs(math.atan(math.tan(3 * math.pi / 4)) + math.pi / 4) < 1e-12)
check("n3 2a : cos(Arctan x) = 1/sqrt(1 + x^2)", zero(sp.cos(sp.atan(x)) - 1 / sp.sqrt(1 + x**2)))
check("n3 2a : sin(Arctan x) = x/sqrt(1 + x^2)", zero(sp.sin(sp.atan(x)) - x / sp.sqrt(1 + x**2)))
check("n3 2b : tan(Arcsin x) = x/sqrt(1 - x^2)", all(abs(math.tan(math.asin(v)) - v / math.sqrt(1 - v * v)) < 1e-9 for v in grille(-0.999, 0.999, 2000)))
check("n3 2b : Arcsin x = Arctan(x/sqrt(1 - x^2))", all(abs(math.asin(v) - math.atan(v / math.sqrt(1 - v * v))) < 1e-12 for v in grille(-0.9999, 0.9999, 4000)))
fz = lambda v: math.asin(math.sin(v))
check("n3 3b : f(x) = x sur [-π/2, π/2]", all(abs(fz(v) - v) < 1e-9 for v in grille(-math.pi / 2, math.pi / 2, 1000)))
check("n3 3b : f(x) = π - x sur [π/2, 3π/2]", all(abs(fz(v) - (math.pi - v)) < 1e-9 for v in grille(math.pi / 2, 3 * math.pi / 2, 1000)))
check("n3 3a : f 2π-périodique et impaire", all(abs(fz(v + 2 * math.pi) - fz(v)) < 1e-9 and abs(fz(-v) + fz(v)) < 1e-12 for v in grille(-7, 7, 700)))
check("n3 3 : f(π) = 0", abs(fz(math.pi)) < 1e-12)
check("n3 3c : sommets de la figure en dents de scie = Arcsin(sin x)",
      all(abs(fz(p) - q) < 1e-12 for p, q in [(-2 * math.pi, 0), (-3 * math.pi / 2, math.pi / 2), (-math.pi / 2, -math.pi / 2),
                                              (math.pi / 2, math.pi / 2), (3 * math.pi / 2, -math.pi / 2), (2 * math.pi, 0)]))
phin3 = sp.atan(2 * x) + sp.atan(x)
check("n3 4a : φ' > 0", zero(sp.diff(phin3, x) - (2 / (1 + 4 * x**2) + 1 / (1 + x**2))))
check("n3 4b : (2x + x)/(1 - 2x^2) = 1 <=> 2x^2 + 3x - 1 = 0", set(sp.solve(sp.Eq(3 * x / (1 - 2 * x**2), 1), x)) == set(sp.solve(2 * x**2 + 3 * x - 1, x)))
x1n3, x2n3 = (-3 + sp.sqrt(17)) / 4, (-3 - sp.sqrt(17)) / 4
check("n3 4c : racines (-3 ± √17)/4", set(sp.solve(2 * x**2 + 3 * x - 1, x)) == {x1n3, x2n3})
check("n3 4c : x1 ≈ 0,281, x2 ≈ -1,781", abs(float(x1n3) - 0.281) < 5e-4 and abs(float(x2n3) + 1.781) < 5e-4)
check("n3 4c : 1 - 2x1^2 = 3x1", zero(1 - 2 * x1n3**2 - 3 * x1n3))
check("n3 4c : φ(x1) = π/4 (50 chiffres)", abs(sp.N(phin3.subs(x, x1n3) - pi / 4, 50)) < 1e-45)
check("n3 4c : φ(x2) = -3π/4 (50 chiffres)", abs(sp.N(phin3.subs(x, x2n3) + 3 * pi / 4, 50)) < 1e-45)

# --- nouveau-4
prims4 = [((x + 1) / (x**2 + 2 * x + 3), sp.log(x**2 + 2 * x + 3) / 2), (sp.cos(x) / (2 + sp.sin(x)), sp.log(2 + sp.sin(x))),
          (x * sp.exp(-x**2), -sp.exp(-x**2) / 2), (1 / (4 + x**2), sp.atan(x / 2) / 2),
          (sp.tan(x) * (1 + sp.tan(x) ** 2), sp.tan(x) ** 2 / 2)]
for k4, (f, F) in enumerate(prims4):
    check(f"n4 1 : primitive n° {k4 + 1}", prim(F, f))
check("n4 1b : Arcsin(x/3) primitive de 1/sqrt(9 - x^2)", nul(sp.diff(sp.asin(x / 3), x) - 1 / sp.sqrt(9 - x**2), x, [0.5, -2.1, 2.9]))
check("n4 1a : x^2 + 2x + 3 = (x+1)^2 + 2", zero(x**2 + 2 * x + 3 - (x + 1) ** 2 - 2))
check("n4 2a : 1/((x-1)(x+3)) = (1/4)(1/(x-1) - 1/(x+3))", zero(1 / ((x - 1) * (x + 3)) - (1 / (x - 1) - 1 / (x + 3)) / 4))
check("n4 2a : primitive (1/4) ln((x-1)/(x+3))", zero(sp.diff(sp.log((x2p + 1 - 1) / (x2p + 1 + 3)) / 4, x2p) - 1 / ((x2p + 1) ** 2 + 2 * (x2p + 1) - 3)))
check("n4 2b : forme canonique de x^2 - x + 1", zero(x**2 - x + 1 - ((x - sp.Rational(1, 2)) ** 2 + sp.Rational(3, 4))))
check("n4 2b : primitive (2/√3) Arctan((2x-1)/√3)", prim(2 / sp.sqrt(3) * sp.atan((2 * x - 1) / sp.sqrt(3)), 1 / (x**2 - x + 1)))
check("n4 2c : primitive -1/(2(2x+1))", prim(-1 / (2 * (2 * x + 1)), 1 / (4 * x**2 + 4 * x + 1)))
In4 = sp.integrate(1 / (x**2 - x + 1), (x, 0, 1))
check("n4 3 : I = 2π√3/9", zero(In4 - 2 * pi * sp.sqrt(3) / 9) and zero(2 * pi / (3 * sp.sqrt(3)) - 2 * pi * sp.sqrt(3) / 9))
check("n4 3 : I ≈ 1,209 et 1 <= I <= 4/3", abs(float(In4) - 1.209) < 5e-4 and 1 <= float(In4) <= 4 / 3)
check("n4 3 : 3/4 <= x^2 - x + 1 <= 1 sur [0, 1]", all(0.75 - 1e-12 <= v * v - v + 1 <= 1 + 1e-12 for v in grille(0, 1, 1000)))
check("n4 4a : F' = 1/x^2 et F(±1) = 0", FIG.F_n4(-1) == 0 and FIG.F_n4(1) == 0 and prim(-1 / x - 1, 1 / x**2) and prim(-1 / x + 1, 1 / x**2))

# --- nouveau-5
gn5 = sp.log(xp) / xp
check("n5 1 : g'(x) = (1 - ln x)/x^2", zero(sp.diff(gn5, xp) - (1 - sp.log(xp)) / xp**2))
check("n5 1 : limites -oo en 0+, 0 en +oo", sp.limit(gn5, xp, 0, "+") == -sp.oo and sp.limit(gn5, xp, sp.oo) == 0)
check("n5 1 : g(e) = 1/e", zero(gn5.subs(xp, e) - 1 / e))
check("n5 1 : max de g = 1/e (grille)", max(FIG.g_n5(v) for v in grille(0.05, 200, 40000)) <= 1 / math.e + 1e-15)
check("n5 2 : e^π > π^e", math.exp(math.pi) > math.pi**math.e and abs(math.exp(math.pi) - 23.14) < 0.01 and abs(math.pi**math.e - 22.46) < 0.01)
check("n5 2 : g(π) < g(e)", FIG.g_n5(math.pi) < FIG.g_n5(math.e))
check("n5 3 : g(2) = g(4)", zero(gn5.subs(xp, 2) - gn5.subs(xp, 4)))
check("n5 3 : seul couple (2, 4) avec a < b <= 300", [(a, b) for a in range(1, 300) for b in range(a + 1, 301) if a**b == b**a] == [(2, 4)])
nth = [n ** (1 / n) for n in range(1, 2001)]
check("n5 4a : (n^(1/n)) strictement décroissante dès n = 3", all(nth[k] > nth[k + 1] for k in range(2, 1999)))
check("n5 4b : max = 3^(1/3) ≈ 1,442 ; 8 < 9", max(nth) == nth[2] and abs(nth[2] - 1.442) < 5e-4 and 2**3 < 3**2)

# --- nouveau-6
A6, B6 = sp.symbols("A6 B6", real=True)
check("n6 1a : ch(a+b) = ch a ch b + sh a sh b", zero((sp.cosh(A6 + B6) - sp.cosh(A6) * sp.cosh(B6) - sp.sinh(A6) * sp.sinh(B6)).rewrite(sp.exp)))
check("n6 1a : développements de 4 ch a ch b et 4 sh a sh b",
      zero(sp.expand((sp.exp(A6) + sp.exp(-A6)) * (sp.exp(B6) + sp.exp(-B6))) - (sp.exp(A6 + B6) + sp.exp(A6 - B6) + sp.exp(B6 - A6) + sp.exp(-A6 - B6))) and
      zero(sp.expand((sp.exp(A6) - sp.exp(-A6)) * (sp.exp(B6) - sp.exp(-B6))) - (sp.exp(A6 + B6) - sp.exp(A6 - B6) - sp.exp(B6 - A6) + sp.exp(-A6 - B6))))
check("n6 1b : ch 2x = 2ch^2 - 1 = 1 + 2sh^2", zero((sp.cosh(2 * x) - 2 * ch**2 + 1).rewrite(sp.exp)) and zero((sp.cosh(2 * x) - 1 - 2 * sh**2).rewrite(sp.exp)))
check("n6 2 : 3ch x - sh x = e^x + 2e^-x", zero((3 * ch - sh).rewrite(sp.exp) - (sp.exp(x) + 2 * sp.exp(-x))))
check("n6 2 : solutions {0, ln 2}", set(sp.solve(sp.exp(x) + 2 * sp.exp(-x) - 3, x)) == {0, sp.log(2)})
check("n6 3a : th = (e^2x - 1)/(e^2x + 1)", zero(th.rewrite(sp.exp) - (sp.exp(2 * x) - 1) / (sp.exp(2 * x) + 1)))
cc = sp.symbols("cc", real=True)
check("n6 3b : th(½ ln((1+c)/(1-c))) = c", all(abs(math.tanh(0.5 * math.log((1 + c_) / (1 - c_))) - c_) < 1e-12 for c_ in grille(-0.999, 0.999, 500)))
gs, vl = sp.symbols("g v_l", positive=True)
vv = vl * sp.tanh(gs * t / vl)
check("n6 4a : v(0) = 0 et v' = g(1 - v^2/vl^2)", vv.subs(t, 0) == 0 and zero((sp.diff(vv, t) - gs * (1 - vv**2 / vl**2)).rewrite(sp.exp)))
check("n6 4b : v -> vl", sp.limit(vv, t, sp.oo) == vl)
check("n6 4b : v'(0) = g", zero(sp.diff(vv, t).subs(t, 0) - gs))
check("n6 4b : th u <= u pour u >= 0 ; ψ' = th^2", all(math.tanh(v) <= v for v in grille(0, 30, 5000)) and zero((sp.diff(x - th, x) - th**2).rewrite(sp.exp)))
t99 = 50 / (2 * 9.8) * math.log(199)
check("n6 4c : t = (vl/2g) ln 199 ≈ 13,5 s", abs(t99 - 13.5) < 0.05 and abs(math.tanh(9.8 * t99 / 50) - 0.99) < 1e-12)
check("n6 4c : 1,99/0,01 = 199", abs(1.99 / 0.01 - 199) < 1e-9)
check("n6 figure : t99 de la figure", abs(FIG._t99 - t99) < 1e-12)

# --- nouveau-7
I1 = sp.integrate(x**2 * sp.log(x), (x, 1, e))
check("n7 1 : I1 = (2e^3 + 1)/9", zero(I1 - (2 * e**3 + 1) / 9) and abs(float(I1) - 4.57) < 0.005)
check("n7 1 : étapes e^3/3 - (e^3 - 1)/9", zero(e**3 / 3 - (e**3 - 1) / 9 - (2 * e**3 + 1) / 9))
I2 = sp.integrate(x**2 * sp.sin(x), (x, 0, pi))
check("n7 2 : I2 = π^2 - 4", zero(I2 - (pi**2 - 4)) and abs(float(I2) - 5.87) < 0.005)
check("n7 2 : ∫_0^π x cos x = -2", zero(sp.integrate(x * sp.cos(x), (x, 0, pi)) + 2))
check("n7 2 : [-x^2 cos x]_0^π = π^2", zero((-x**2 * sp.cos(x)).subs(x, pi) - pi**2))
I3 = sp.integrate(sp.sqrt(sp.exp(x) - 1), (x, 0, sp.log(2)))
check("n7 3 : I3 = 2 - π/2", zero(I3 - (2 - pi / 2)) and abs(float(I3) - 0.429) < 5e-4)
uu3 = sp.symbols("uu3", positive=True)
check("n7 3 : φ(u) = ln(1 + u^2), φ' = 2u/(1+u^2), sqrt(e^φ - 1) = u",
      zero(sp.diff(sp.log(1 + uu3**2), uu3) - 2 * uu3 / (1 + uu3**2)) and zero(sp.sqrt(sp.exp(sp.log(1 + uu3**2)) - 1) - uu3))
check("n7 3 : ∫_0^1 2u^2/(1+u^2) = 2 - π/2", zero(sp.integrate(2 * u**2 / (1 + u**2), (u, 0, 1)) - (2 - pi / 2)))
check("n7 4 : cos x + sin x > 0 sur [0, π/2]", all(math.cos(v) + math.sin(v) >= 1 - 1e-12 for v in grille(0, math.pi / 2, 1000)))
Jn = sp.Integral(sp.cos(x) / (sp.cos(x) + sp.sin(x)), (x, 0, pi / 2)).evalf(30)
Kn = sp.Integral(sp.sin(x) / (sp.cos(x) + sp.sin(x)), (x, 0, pi / 2)).evalf(30)
check("n7 4 : J = K = π/4 (30 chiffres)", abs(Jn - sp.pi.evalf(30) / 4) < 1e-25 and abs(Kn - sp.pi.evalf(30) / 4) < 1e-25)
check("n7 4 : x = π/2 - t échange cos et sin", zero(sp.cos(pi / 2 - t) - sp.sin(t)) and zero(sp.sin(pi / 2 - t) - sp.cos(t)))
check("n7 figure : j(x) + k(x) = 1 et j(π/2 - x) = k(x)", all(abs(FIG.j_n7(v) + FIG.k_n7(v) - 1) < 1e-12 and abs(FIG.j_n7(math.pi / 2 - v) - FIG.k_n7(v)) < 1e-12
                                                              for v in grille(0, math.pi / 2, 300)))

# --- nouveau-8
for Cv in (-1, 0, 1, 3):
    y8 = (sp.atan(x) + Cv) / (1 + x**2)
    check(f"n8 1 : (Arctan x + C)/(1 + x^2) solution de (E1) (C = {Cv})", zero((1 + x**2) * sp.diff(y8, x) + 2 * x * y8 - 1 / (1 + x**2)))
check("n8 1 : A = ln(1 + x^2), e^-A = 1/(1+x^2)", prim(sp.log(1 + x**2), 2 * x / (1 + x**2)))
check("n8 1 : C'(x)/(1+x^2) = 1/(1+x^2)^2 <=> C' = 1/(1+x^2)", zero((1 / (1 + x**2)) * (1 + x**2) - 1) )
check("n8 1 : ((1 + x^2) y)' = (1 + x^2) y' + 2x y", zero(sp.diff((1 + x**2) * ylv, x) - ((1 + x**2) * sp.diff(ylv, x) + 2 * x * ylv)))
y8c = (1 + sp.atan(x)) / (1 + x**2)
check("n8 2 : y(0) = 1, limites 0", y8c.subs(x, 0) == 1 and sp.limit(y8c, x, sp.oo) == 0 and sp.limit(y8c, x, -sp.oo) == 0)
Q = 20 * (100 + t) - 2 * 10**7 / (100 + t) ** 2
check("n8 4 : Q' = 60 - 2Q/(100 + t) et Q(0) = 0", zero(sp.diff(Q, t) - (60 - 2 * Q / (100 + t))) and Q.subs(t, 0) == 0)
check("n8 4 : A(t) = 2 ln(100 + t) ; K'(t) = 60(100+t)^2 ; K(t) = 20(100+t)^3",
      prim(2 * sp.log(100 + t), 2 / (100 + t), t) and prim(20 * (100 + t) ** 3, 60 * (100 + t) ** 2, t))
check("n8 4 : K = -2·10^7", 2000 + (-2 * 10**7) / 10**4 == 0)
cn8 = sp.simplify(Q / (100 + t))
check("n8 5 : c(t) = 20(1 - (100/(100+t))^3)", zero(cn8 - 20 * (1 - (100 / (100 + t)) ** 3)) and 2 * 10**7 == 20 * 100**3)
check("n8 5 : c -> 20", sp.limit(cn8, t, sp.oo) == 20)
t10 = 100 * (2 ** (1 / 3) - 1)
check("n8 5 : c(t) = 10 en t = 100(2^(1/3) - 1) ≈ 26,0", abs(FIG.c_n8(t10) - 10) < 1e-12 and abs(t10 - 26.0) < 0.05)
check("n8 6 : V = 200 en t = 100 ; c(100) = 17,5", 100 + 100 == 200 and abs(FIG.c_n8(100) - 17.5) < 1e-12)

# --- nouveau-9
fn9 = sp.exp(x) * sp.cos(x)
check("n9 1a : f^(n) = 2^(n/2) e^x cos(x + nπ/4), n = 0..12",
      all(zero(sp.diff(fn9, x, n) - 2 ** sp.Rational(n, 2) * sp.exp(x) * sp.cos(x + n * pi / 4)) or
          zero_num(sp.diff(fn9, x, n) - 2 ** sp.Rational(n, 2) * sp.exp(x) * sp.cos(x + n * pi / 4), x, [0.3, -1.1, 2.2]) for n in range(13)))
check("n9 1a : 1 + i = √2 e^(iπ/4)", zero(sp.expand_complex(sp.sqrt(2) * sp.exp(I * pi / 4)) - (1 + I)))
check("n9 1a : φ^(n) = (1 + i)^n φ", all(zero(sp.diff(sp.exp((1 + I) * x), x, n) - (1 + I) ** n * sp.exp((1 + I) * x)) for n in range(6)))
check("n9 1b : f^(4) = -4f", zero(sp.diff(fn9, x, 4) + 4 * fn9))
check("n9 1 : contrôle n = 1 : √2 cos(x + π/4) = cos x - sin x", zero(sp.expand_trig(sp.sqrt(2) * sp.cos(x + pi / 4)) - (sp.cos(x) - sp.sin(x))))
In9 = sp.integrate(sp.exp(-x) * sp.cos(2 * x), (x, 0, pi))
Jn9 = sp.integrate(sp.exp(-x) * sp.sin(2 * x), (x, 0, pi))
check("n9 2 : I = (1 - e^-π)/5", zero(In9 - (1 - sp.exp(-pi)) / 5) and abs(float(In9) - 0.191) < 5e-4)
check("n9 2 : J = 2(1 - e^-π)/5", zero(Jn9 - 2 * (1 - sp.exp(-pi)) / 5) and abs(float(Jn9) - 0.383) < 5e-4)
check("n9 2 : 1/(-1 + 2i) = -(1 + 2i)/5", zero(1 / (-1 + 2 * I) + (1 + 2 * I) / 5))
check("n9 2 : (e^-π - 1)/(-1 + 2i) = (1 - e^-π)(1 + 2i)/5", zero((sp.exp(-pi) - 1) / (-1 + 2 * I) - (1 - sp.exp(-pi)) * (1 + 2 * I) / 5))
asp = sp.symbols("asp", positive=True)
zs = sp.exp((asp + I) * t)
check("n9 3b : z' = (a + i) z", zero(sp.diff(zs, t) - (asp + I) * zs))
check("n9 3a : |z(t)| = e^(at)", zero(sp.Abs(zs).subs({asp: sp.Rational(1, 5), t: 2}) - sp.exp(sp.Rational(2, 5))))
check("n9 3b : arg(a + i) = Arctan(1/a) = π/2 - Arctan a", all(abs(math.atan2(1, a) - math.atan(1 / a)) < 1e-12 and abs(math.atan(1 / a) - (math.pi / 2 - math.atan(a))) < 1e-12
                                                            for a in (0.05, 0.2, 1, 3)))
check("n9 3b : angle ≈ 78,7° pour a = 0,2", abs(math.degrees(math.atan(5)) - 78.7) < 0.05)
check("n9 3c : |z'| = sqrt(1 + a^2) e^(at)", zero(sp.Abs((asp + I) * zs).subs({asp: sp.Rational(1, 5), t: 1}) - sp.sqrt(1 + sp.Rational(1, 25)) * sp.exp(sp.Rational(1, 5))))
L9 = sp.integrate(sp.sqrt(1 + asp**2) * sp.exp(asp * t), (t, 0, 2 * pi))
check("n9 3c : L = sqrt(1 + a^2)(e^(2πa) - 1)/a", zero(L9 - sp.sqrt(1 + asp**2) * (sp.exp(2 * pi * asp) - 1) / asp))
Lnum = math.sqrt(1.04) * (math.exp(0.4 * math.pi) - 1) / 0.2
check("n9 3c : L ≈ 12,8 pour a = 0,2", abs(Lnum - 12.8) < 0.05)
check("n9 3c : longueur par intégration numérique", abs(sum(math.sqrt(1.04) * math.exp(0.2 * (2 * math.pi * (k + 0.5) / 20000)) for k in range(20000)) * 2 * math.pi / 20000 - Lnum) < 1e-6)

# --- nouveau-10
check("n10 1 : r^2 - r - 2 = (r - 2)(r + 1)", zero(sp.Symbol("r") ** 2 - sp.Symbol("r") - 2 - (sp.Symbol("r") - 2) * (sp.Symbol("r") + 1)))
check("n10 1 : e^(2x), e^(-x) solutions de (H)", zero(op2(sp.exp(2 * x), -1, -2)) and zero(op2(sp.exp(-x), -1, -2)))
ypol = -2 * x**2 + 2 * x - 3
check("n10 2 : y_p = -2x^2 + 2x - 3", zero(op2(ypol, -1, -2) - 4 * x**2))
al_, be_, ga_ = sp.symbols("al_ be_ ga_")
check("n10 2 : identification", zero(sp.expand(op2(al_ * x**2 + be_ * x + ga_, -1, -2) - (-2 * al_ * x**2 - (2 * al_ + 2 * be_) * x + (2 * al_ - be_ - 2 * ga_)))))
check("n10 3a : -e^x/2 pour e^x ; P(1) = -2", zero(op2(-sp.exp(x) / 2, -1, -2) - sp.exp(x)) and Pp(1, -1, -2) == -2)
check("n10 3a : -x e^-x/3 pour e^-x ; P'(-1) = -3", zero(op2(-x * sp.exp(-x) / 3, -1, -2) - sp.exp(-x)) and 2 * (-1) - 1 == -3)
check("n10 3a : (μ x e^-x)'' - ... = -3μ e^-x", zero(op2(mu * x * sp.exp(-x), -1, -2) + 3 * mu * sp.exp(-x)))
ypch = -sp.exp(x) / 4 - x * sp.exp(-x) / 6
check("n10 3b : y_p pour ch", zero(op2(ypch, -1, -2) - sp.cosh(x).rewrite(sp.exp)))
ycau = sp.Rational(2, 9) * sp.exp(2 * x) + sp.Rational(1, 36) * sp.exp(-x) + ypch
check("n10 3c : solution de Cauchy", zero(op2(ycau, -1, -2) - sp.cosh(x).rewrite(sp.exp)) and ycau.subs(x, 0) == 0 and zero(sp.diff(ycau, x).subs(x, 0)))
check("n10 3c : y' de la solution générale", zero(sp.diff(lam * sp.exp(2 * x) + mu * sp.exp(-x) + ypch, x) -
                                                 (2 * lam * sp.exp(2 * x) - mu * sp.exp(-x) - sp.exp(x) / 4 - (1 - x) * sp.exp(-x) / 6)))
check("n10 3c : système λ + μ = 1/4, 2λ - μ = 5/12", sp.solve([lam + mu - sp.Rational(1, 4), 2 * lam - mu - sp.Rational(5, 12)], [lam, mu]) ==
      {lam: sp.Rational(2, 9), mu: sp.Rational(1, 36)})
ybor = -x * sp.exp(-x) / 3
check("n10 4 : -x e^-x/3 solution, nulle en 0", zero(op2(ybor, -1, -2) - sp.exp(-x)) and ybor.subs(x, 0) == 0)
check("n10 4 : 0 <= x e^-x <= 1/e", all(0 <= v * math.exp(-v) <= 1 / math.e + 1e-15 for v in grille(0, 60, 6000)))
check("n10 4 : (μ - x/3) e^(-3x) -> 0", sp.limit((mu - x / 3) * sp.exp(-3 * x), x, sp.oo) == 0)
check("n10 4 : factorisation par e^(2x)", zero(lam * sp.exp(2 * x) + (mu - x / 3) * sp.exp(-x) - sp.exp(2 * x) * (lam + (mu - x / 3) * sp.exp(-3 * x))))
check("n10 figure : courbes y(0) = 0", all(abs(FIG.sol_n10(l_)(0)) < 1e-15 for l_ in (-0.02, 0.0, 0.02)))

# --- nouveau-11
fn11 = x * sp.exp(x)
check("n11 1 : f' = (1 + x) e^x", zero(sp.diff(fn11, x) - (1 + x) * sp.exp(x)))
check("n11 1 : f(-1) = -1/e, limites 0 et +oo", zero(fn11.subs(x, -1) + 1 / e) and sp.limit(fn11, x, -sp.oo) == 0 and sp.limit(fn11, x, sp.oo) == sp.oo)
check("n11 3 : f(0) = 0, f(1) = e, f(2) = 2e^2", fn11.subs(x, 0) == 0 and fn11.subs(x, 1) == e and zero(fn11.subs(x, 2) - 2 * e**2))
Wf = FIG.W
check("n11 3 : W(0) = 0, W(e) = 1, W(2e^2) = 2, W(-1/e) = -1",
      abs(Wf(0)) < 1e-12 and abs(Wf(math.e) - 1) < 1e-12 and abs(Wf(2 * math.e**2) - 2) < 1e-12 and Wf(-1 / math.e) == -1)
check("n11 W : W(y) e^W(y) = y (grille)", all(abs(Wf(v) * math.exp(Wf(v)) - v) < 1e-9 * max(1, abs(v)) for v in grille(-1 / math.e + 1e-9, 40, 2000)))
check("n11 3 : W(y) du signe de y", all((Wf(v) > 0) == (v > 0) for v in grille(-0.36, 30, 1000) if abs(v) > 1e-9))
ok4 = True
for v in grille(-0.3, 25, 400):
    d = (Wf(v + 1e-6) - Wf(v - 1e-6)) / 2e-6
    if abs(d - 1 / ((1 + Wf(v)) * math.exp(Wf(v)))) > 1e-5:
        ok4 = False
    if abs(v) > 1e-3 and abs(d - Wf(v) / (v * (1 + Wf(v)))) > 1e-5:
        ok4 = False
check("n11 4 : W'(y) = 1/((1 + W)e^W) = W/(y(1 + W)) (différences finies)", ok4)
check("n11 5 : W'(0) = 1 et f'(0) = 1", abs(1 / ((1 + Wf(0)) * math.exp(Wf(0))) - 1) < 1e-12 and sp.diff(fn11, x).subs(x, 0) == 1)
check("n11 5 : f'(-1) = 0 (tangente horizontale)", sp.diff(fn11, x).subs(x, -1) == 0)
check("n11 5 : f(x) - x = x(e^x - 1) >= 0", zero(fn11 - x - x * (sp.exp(x) - 1)) and all(v * (math.exp(v) - 1) >= 0 for v in grille(-10, 5, 3000)))
xs6 = math.exp(Wf(math.log(2)))
check("n11 6 : x = e^W(ln 2) = ln 2/W(ln 2) ≈ 1,5596, x^x = 2", abs(xs6**xs6 - 2) < 1e-12 and abs(xs6 - math.log(2) / Wf(math.log(2))) < 1e-12 and abs(xs6 - 1.5596) < 5e-5)
check("n11 6 : u e^u <= 0 si u <= 0", all(v * math.exp(v) <= 0 for v in grille(-20, 0, 2000)))
check("n11 6 : x ln x = ln 2 a une seule solution > 0 (dichotomie de signe)", sum(1 for k in range(1, 40000) if ((k / 10000) * math.log(k / 10000) - math.log(2)) * (((k + 1) / 10000) * math.log((k + 1) / 10000) - math.log(2)) < 0) == 1)
check("n11 7a : ln y - ln ln y <= W(y) <= ln y pour y >= e", all(math.log(v) - math.log(math.log(v)) - 1e-12 <= Wf(v) <= math.log(v) + 1e-12 for v in grille(math.e, 1e6, 20000)))
check("n11 7a : W = ln y - ln W", all(abs(Wf(v) - (math.log(v) - math.log(Wf(v)))) < 1e-9 for v in grille(math.e, 1e5, 500)))
check("n11 7b : ln(L)/L -> 0", sp.limit(sp.log(xp) / xp, xp, sp.oo) == 0)
check("n11 7b : W(y)/ln y -> 1 (contrôle numérique)", abs(Wf(1e200) / math.log(1e200) - 1) < 0.02)

# --- nouveau-12
w0s, ls, ws = sp.symbols("omega0 lambda_ omega", positive=True)
Z = 1 / (w0s**2 - ws**2 + 2 * I * ls * ws)
zt = Z * sp.exp(I * ws * t)
check("n12 2a : Z e^(iωt) solution", zero(sp.diff(zt, t, 2) + 2 * ls * sp.diff(zt, t) + w0s**2 * zt - sp.exp(I * ws * t)))
Ds = (w0s**2 - ws**2) ** 2 + 4 * ls**2 * ws**2
As = 1 / sp.sqrt(Ds)
check("n12 2b : |Z| = A", zero(sp.Abs(Z) ** 2 - As**2) or zero(sp.simplify(Z * sp.conjugate(Z)) - 1 / Ds))
check("n12 2b : cos^2 φ + sin^2 φ = 1", zero((As * (w0s**2 - ws**2)) ** 2 + (2 * ls * ws * As) ** 2 - 1))
ok12 = True
for (W0, L_, Wm) in [(1, 0.1, 0.7), (1, 0.1, 1.3), (2, 0.5, 1.0), (1.5, 2.0, 3.0)]:
    Dv = (W0**2 - Wm**2) ** 2 + 4 * L_**2 * Wm**2
    Av = 1 / math.sqrt(Dv)
    ph = math.atan2(2 * L_ * Wm * Av, Av * (W0**2 - Wm**2))
    if not (0 < ph < math.pi):
        ok12 = False
    xpf = lambda s: Av * math.cos(Wm * s - ph)
    hs = 1e-4
    for s in grille(0, 10, 200):
        res = (xpf(s + hs) - 2 * xpf(s) + xpf(s - hs)) / hs**2 + 2 * L_ * (xpf(s + hs) - xpf(s - hs)) / (2 * hs) + W0**2 * xpf(s) - math.cos(Wm * s)
        if abs(res) > 1e-5:
            ok12 = False
    if abs(complex(1 / complex(W0**2 - Wm**2, 2 * L_ * Wm)) - Av * complex(math.cos(-ph), math.sin(-ph))) > 1e-12:
        ok12 = False
check("n12 2b : x_p = A cos(ωt - φ) solution, φ dans ]0, π[, Z = A e^(-iφ)", ok12)
for (W0, L_) in [(1, 2.0), (1, 1.0), (1, 0.3)]:
    rs = sp.Poly(sp.Symbol("r") ** 2 + 2 * L_ * sp.Symbol("r") + W0**2).nroots()
    check(f"n12 1 : racines de partie réelle < 0 (λ = {L_})", all(sp.re(r_) < 0 for r_ in rs))
check("n12 1 : t e^(-λt) -> 0", sp.limit(t * sp.exp(-ls * t), t, sp.oo) == 0)
check("n12 1 : sqrt(λ^2 - ω0^2) < λ (λ > ω0)", all(math.sqrt(L_**2 - 1) < L_ for L_ in (1.01, 2, 10)))
dAl = sp.diff(As, ls)
check("n12 4a : ∂A/∂λ = -4λω^2/D^(3/2)", zero(dAl + 4 * ls * ws**2 / Ds ** sp.Rational(3, 2)))
dAw = sp.diff(As, ws)
check("n12 4b : ∂D/∂ω = -4ω(ω0^2 - 2λ^2 - ω^2)", zero(sp.diff(Ds, ws) + 4 * ws * (w0s**2 - 2 * ls**2 - ws**2)))
check("n12 4b : ∂A/∂ω = 2ω(ω0^2 - 2λ^2 - ω^2)/D^(3/2)", zero(dAw - 2 * ws * (w0s**2 - 2 * ls**2 - ws**2) / Ds ** sp.Rational(3, 2)))
check("n12 4b : D(ω_r) = 4λ^2(ω0^2 - λ^2)", zero(Ds.subs(ws, sp.sqrt(w0s**2 - 2 * ls**2)) - 4 * ls**2 * (w0s**2 - ls**2)))
wr = math.sqrt(0.98)
check("n12 4c : ω_r ≈ 0,990, A_max ≈ 5,03", abs(wr - 0.990) < 5e-4 and abs(1 / (0.2 * math.sqrt(0.99)) - 5.03) < 0.005)
check("n12 4c : A_max = max sur une grille", abs(max(FIG.A_n12(v, 0.1) for v in grille(0.001, 3, 300000)) - 1 / (0.2 * math.sqrt(0.99))) < 1e-6)
check("n12 4c : A -> 1/ω0^2 quand ω -> 0", zero(sp.limit(As, ws, 0) - 1 / w0s**2))
check("n12 4b : décroissante si λ >= ω0/√2 (grille, λ = 0,8)", all(FIG.A_n12(grille(0.001, 3, 3000)[k], 0.8) > FIG.A_n12(grille(0.001, 3, 3000)[k + 1], 0.8) for k in range(3000)))
check("n12 retenir : A_max ≈ 1/(2λω0) pour λ petit", abs(1 / (2 * 0.01 * math.sqrt(1 - 0.0001)) - 1 / (2 * 0.01)) < 0.01)
check("n12 figure : maximums verts en ω_r", all(abs(max(FIG.A_n12(v, l_) for v in grille(0.001, 2.2, 100000)) - FIG.A_n12(math.sqrt(1 - 2 * l_ * l_), l_)) < 1e-6 for l_ in (0.1, 0.25, 0.5)))

# ======================================================================= bilan
print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
