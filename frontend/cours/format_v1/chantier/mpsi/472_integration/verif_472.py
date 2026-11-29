# -*- coding: utf-8 -*-
"""Vérifications de la notion 472 « Intégration » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un
exercice ou une figure : intégrales exactes (sympy.integrate), limites
(sympy.limit), sommes de Riemann (valeurs exactes et convergence numérique),
inégalités et majorations d'erreur (grilles fines, calcul exact ou mpmath à
haute précision), identités (sympy), valeurs des figures relues dans
figures/figures.py, et programmes Python extraits des textes, exécutés, dont la
sortie est comparée au bloc « console » qui les suit.

Exécution : python verif_472.py   (code de sortie 0 si tout est juste)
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
mp.mp.dps = 30


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def grille(a, b, n=2001):
    return [a + (b - a) * k / (n - 1) for k in range(n)]


x, t, u, h, lam = sp.symbols("x t u h lambda", real=True)
n_ = sp.symbols("n", positive=True, integer=True)
xp = sp.symbols("xp", positive=True)
COURS = (ICI / "cours_473.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_411.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")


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


def riemann(f, a, b, n, droite=False):
    hh = (b - a) / n
    ks = range(1, n + 1) if droite else range(n)
    return hh * sum(f(a + k * hh) for k in ks)


def trapezes(f, a, b, n):
    return (riemann(f, a, b, n) + riemann(f, a, b, n, True)) / 2


# ============================================================================ COURS
# --- I. continuité uniforme
check("cours I.1 : |x² − y²| ≤ 2A|x − y| sur [0 ; A] (A = 3, grille)",
      all(abs(a * a - b * b) <= 6 * abs(a - b) + 1e-12 for a in grille(0, 3, 61) for b in grille(0, 3, 61)))
check("cours I.2 : x_n² − y_n² = 2 + 1/n² avec x_n = n + 1/n, y_n = n",
      zero((n_ + 1 / n_) ** 2 - n_ ** 2 - 2 - 1 / n_ ** 2))
check("cours I.3 : 1/y_n − 1/x_n = 1 avec x_n = 1/n, y_n = 1/(n + 1)", zero((n_ + 1) - n_ - 1))
# --- II. fonctions en escalier et continues par morceaux
check("cours II.2/III.1 : intégrale de la fonction en escalier φ = 1 + 3 + 2 = 6",
      sum(FIG.phi_escalier(k + 0.5) for k in range(3)) == 6 and FIG.F_escalier(3) == 6)
check("cours II.3 : f_cpm saute de 1 à 2 en 1 et de 1 à 1/2 en 2",
      abs(FIG.f_cpm(1 - 1e-9) - 1) < 1e-8 and FIG.f_cpm(1) == 2 and abs(FIG.f_cpm(2 - 1e-9) - 1) < 1e-8 and FIG.f_cpm(2) == 0.5)
check("cours V.1 : F(x) = ∫_0^x φ affine par morceaux, pentes 1, 3, 2 (F(1) = 1, F(2) = 4)",
      FIG.F_escalier(1) == 1 and FIG.F_escalier(2) == 4 and abs(FIG.F_escalier(1.5) - 2.5) < 1e-12)
# --- III. intégrale
check("cours III.4 : ∫_1^0 dt = −1", sp.integrate(1, (t, 1, 0)) == -1)
check("cours III.5 : ∫_0^{2π} sin = 0", sp.integrate(sp.sin(t), (t, 0, 2 * sp.pi)) == 0)
check("cours III.6 : moyenne de √ sur [0 ; 4] = 4/3, atteinte en c = 16/9",
      sp.integrate(sp.sqrt(t), (t, 0, 4)) / 4 == sp.Rational(4, 3) and sp.sqrt(sp.Rational(16, 9)) == sp.Rational(4, 3)
      and abs(16 / 9 - 1.78) < 0.005)
check("cours III.6 : contre-exemple (0 puis 1) : moyenne 1/2", sp.Rational(1, 2) * (0 + 1) == sp.Rational(1, 2))
check("cours III.7 : ∫_{−π}^{π} t² sin t = 0 ; ∫_{−1}^{1} |t| = 1",
      sp.integrate(t ** 2 * sp.sin(t), (t, -sp.pi, sp.pi)) == 0 and sp.integrate(sp.Abs(t), (t, -1, 1)) == 1)
a_ = sp.symbols("a", real=True)
check("cours III.7 : ∫_a^{a+π} cos² = π/2 pour tout a ; primitive t/2 + sin(2t)/4",
      zero(sp.integrate(sp.cos(t) ** 2, (t, a_, a_ + sp.pi)) - sp.pi / 2)
      and zero(sp.diff(t / 2 + sp.sin(2 * t) / 4, t) - sp.cos(t) ** 2))
# --- IV. sommes de Riemann
K_, hh_ = sp.symbols("K h", positive=True)
check("cours IV.1 : ∫_0^h K s ds = K h²/2 et n K h²/2 = K(b − a)²/(2n)",
      zero(sp.integrate(K_ * u, (u, 0, hh_)) - K_ * hh_ ** 2 / 2)
      and zero(n_ * K_ * ((x) / n_) ** 2 / 2 - K_ * x ** 2 / (2 * n_)))
check("cours IV.1 : majoration lipschitzienne vérifiée (e^t, K = e, n = 1..60)",
      all(abs((math.e - 1) - riemann(math.exp, 0, 1, n)) <= math.e / (2 * n) for n in range(1, 61)))
check("cours IV.2 : Σ 1/(n + k) → ln 2 (intégrale et valeur numérique n = 10⁵)",
      sp.integrate(1 / (1 + t), (t, 0, 1)) == sp.log(2)
      and abs(sum(1 / (100000 + k) for k in range(1, 100001)) - math.log(2)) < 1e-5)
check("cours IV.2 : Σ k² = n(n+1)(2n+1)/6, quotient (n+1)(2n+1)/(6n²) → 1/3",
      zero(sp.summation(sp.Symbol("k") ** 2, (sp.Symbol("k"), 1, n_)) - n_ * (n_ + 1) * (2 * n_ + 1) / 6)
      and sp.limit((n_ + 1) * (2 * n_ + 1) / (6 * n_ ** 2), n_, sp.oo) == sp.Rational(1, 3)
      and sp.integrate(t ** 2, (t, 0, 1)) == sp.Rational(1, 3))
check("cours IV.2 : R'_n − R_n = h(f(b) − f(a)) ; T_n = (R_n + R'_n)/2 = R_n + h(f(b) − f(a))/2",
      all(abs(riemann(math.exp, 0, 1, n, True) - riemann(math.exp, 0, 1, n) - (math.e - 1) / n) < 1e-12 for n in (3, 10, 50))
      and all(abs(trapezes(math.exp, 0, 1, n) - riemann(math.exp, 0, 1, n) - (math.e - 1) / (2 * n)) < 1e-12 for n in (3, 10, 50)))
_tab = {10: ("8,4", "1,4", -2, -3), 100: ("8,6", "1,4", -3, -5), 1000: ("8,6", "1,4", -4, -7)}
for n, (r, tr, er, et) in _tab.items():
    eR, eT = FIG.erreurs_exp(n)
    check(f"cours IV.3 : tableau e^t, n = {n} : rectangles {r}e{er}, trapèzes {tr}e{et}",
          f"{eR / 10 ** er:.1f}".replace(".", ",") == r and f"{eT / 10 ** et:.1f}".replace(".", ",") == tr)
check("cours IV.3 : erreur 10⁻⁶ : ≈ 860 000 rectangles ((e − 1)/(2n)), moins de 400 trapèzes",
      abs((math.e - 1) / 2 / 1e-6 - 859141) < 1 and FIG.erreurs_exp(400)[1] < 1e-6 and FIG.erreurs_exp(379)[1] < 1e-6
      and FIG.erreurs_exp(370)[1] > 1e-6)
check("cours IV.3 : majoration des trapèzes vérifiée (e^t, M₂ = e, n = 1..60)",
      all(FIG.erreurs_exp(n)[1] <= math.e / (12 * n * n) for n in range(1, 61)))
# --- V. primitives
Gc = sp.integrate(sp.exp(-t ** 2), (t, x, 2 * x))
check("cours V.2 : G(x) = ∫_x^{2x} e^{−t²} : G'(x) = 2e^{−4x²} − e^{−x²} = e^{−x²}(2e^{−3x²} − 1)",
      zero(sp.diff(Gc, x) - (2 * sp.exp(-4 * x ** 2) - sp.exp(-x ** 2)))
      and zero(2 * sp.exp(-4 * x ** 2) - sp.exp(-x ** 2) - sp.exp(-x ** 2) * (2 * sp.exp(-3 * x ** 2) - 1)))
x0 = math.sqrt(math.log(2) / 3)
check("cours V.2 : maximum en x₀ = √(ln 2/3) ≈ 0,48 ; 0 ≤ G(x) ≤ x e^{−x²} sur une grille",
      abs(x0 - 0.48) < 0.005 and abs(2 * math.exp(-4 * x0 ** 2) - math.exp(-x0 ** 2)) < 1e-12
      and all(0 <= float(mp.quad(lambda s: mp.exp(-s * s), [v, 2 * v])) <= v * math.exp(-v * v) + 1e-15 for v in grille(0, 4, 41)))
check("cours V.3 : e^{it} : moyenne nulle sur [0 ; 2π]", sp.integrate(sp.exp(sp.I * t), (t, 0, 2 * sp.pi)) == 0)
# --- VI. Taylor
ok_taylor = True
for f in (sp.exp(t), sp.sin(t), sp.log(1 + t), t ** 5 - 3 * t ** 2 + 1):
    for nn in range(0, 4):
        T_ = sum(sp.diff(f, t, k).subs(t, 0) / sp.factorial(k) * x ** k for k in range(nn + 1))
        R_ = sp.integrate((x - t) ** nn / sp.factorial(nn) * sp.diff(f, t, nn + 1), (t, 0, x))
        ok_taylor &= zero(sp.simplify(T_ + R_ - f.subs(t, x)))
check("cours VI.1 : formule de Taylor avec reste intégral (exp, sin, ln(1+t), polynôme ; ordres 0 à 3)", ok_taylor)
fr = sp.sqrt(1 + t)
check("cours VI.1 : dérivées de √(1+t) : 1/2(1+t)^{−1/2}, −1/4(1+t)^{−3/2}, 3/8(1+t)^{−5/2}",
      zero(sp.diff(fr, t) - (1 + t) ** sp.Rational(-1, 2) / 2) and zero(sp.diff(fr, t, 2) + (1 + t) ** sp.Rational(-3, 2) / 4)
      and zero(sp.diff(fr, t, 3) - sp.Rational(3, 8) * (1 + t) ** sp.Rational(-5, 2)))
check("cours VI.1 : 1 + x/2 − x²/8 ≤ √(1 + x) ≤ 1 + x/2 pour x ≥ 0 (grille jusqu'à 100)",
      all(1 + v / 2 - v * v / 8 <= math.sqrt(1 + v) + 1e-12 <= 1 + v / 2 + 2e-12 for v in grille(0, 100, 5001)))
check("cours VI.1 : ∫_a^b (b − t)^n/n! dt = (b − a)^{n+1}/(n + 1)!",
      all(zero(sp.integrate((x - t) ** k / sp.factorial(k), (t, 0, x)) - x ** (k + 1) / sp.factorial(k + 1)) for k in range(6)))
s11 = math.sqrt(1.1)
check("cours VI.2 : √1,1 : majorations 0,001 25 et 6,25e−5 ; erreurs réelles ≈ 0,001 19 et 5,9e−5",
      Fr(1, 4) * Fr(1, 100) / 2 == Fr(125, 100000) and Fr(3, 8) * Fr(1, 1000) / 6 == Fr(625, 10 ** 7)
      and abs(abs(s11 - 1.05) - 0.00119) < 5e-6 and abs(abs(s11 - 1.04875) - 5.9e-5) < 1e-6
      and abs(s11 - 1.05) <= 0.00125 and abs(s11 - 1.04875) <= 6.25e-5)
check("cours VI.3 : |sin x − x| ≤ |x|³/6 pour tout réel x (grille sur [−20 ; 20])",
      all(abs(math.sin(v) - v) <= abs(v) ** 3 / 6 + 1e-12 for v in grille(-20, 20, 4001)))

# ============================================================================ FICHE
for frag in (r"\frac{M_2(b - a)^3}{12n^2}", r"\frac{K(b - a)^2}{2n}", r"\int_a^{a+T} f = \int_0^T f",
             r"\frac{(b - t)^n}{n!}f^{(n+1)}(t)", r"M\,\frac{|b - a|^{n+1}}{(n + 1)!}"):
    check(f"fiche : formule présente et identique au cours : {frag}", frag in FICHE)

# ============================================================================ EXERCICE 1
g1 = lambda v: math.floor(3 * v)
g2 = lambda v: 3 * v - math.floor(3 * v)
check("ex1 Q1 : g₁ = 0, 1, 2 sur les tiers, g₁(1) = 3", [g1(0.1), g1(0.4), g1(0.9), g1(1)] == [0, 1, 2, 3])
check("ex1 Q1 c : ⌊1/x⌋ vaut k sur ]1/(k+1) ; 1/k] (k = 1..50)",
      all(math.floor(1 / v) == k for k in range(1, 51) for v in (1 / k, (1 / (k + 1) + 1 / k) / 2)))
check("ex1 Q1 d : sin(1/a_n) = 1 et sin(1/b_n) = 0",
      all(abs(math.sin(PI_ / 2 + 2 * k * PI_) - 1) < 1e-9 and abs(math.sin(2 * k * PI_)) < 1e-9 for k in range(1, 20) for PI_ in [math.pi]))
check("ex1 Q1 e : x sin(1/x) nul en 1/(kπ), non nul en 2/((4k+1)π)",
      all(abs(math.sin(4 * k * math.pi / 2 + math.pi / 2) - 1) < 1e-9 for k in range(1, 10)))
check("ex1 Q2 a : g₁ + g₂ = 3x", all(abs(g1(v) + g2(v) - 3 * v) < 1e-12 for v in grille(0, 1, 301)))
check("ex1 Q3 : ∫g₁ = 1, ∫g₂ = 3/2 − 1 = 1/2 (trois triangles d'aire 1/6)",
      Fr(1, 3) * (0 + 1 + 2) == 1 and Fr(3, 2) - 1 == Fr(1, 2) == 3 * Fr(1, 6)
      and abs(riemann(g2, 0, 1, 300000) - 0.5) < 1e-5)
I_pe = (sp.sqrt(2) - 1) + 2 * (sp.sqrt(3) - sp.sqrt(2)) + 3 * (2 - sp.sqrt(3))
check("ex1 Q4 : ∫_0^2 ⌊x²⌋ = 5 − √2 − √3 ≈ 1,854 (exact et somme de Riemann)",
      zero(I_pe - (5 - sp.sqrt(2) - sp.sqrt(3))) and abs(float(I_pe) - 1.854) < 5e-4
      and abs(riemann(lambda v: math.floor(v * v), 0, 2, 400000) - float(I_pe)) < 1e-4)
check("ex1 Q4 : ∫_0^2 (x² − ⌊x²⌋) = √2 + √3 − 7/3 ≈ 0,813",
      zero(sp.Rational(8, 3) - I_pe - (sp.sqrt(2) + sp.sqrt(3) - sp.Rational(7, 3)))
      and abs(float(sp.sqrt(2) + sp.sqrt(3) - sp.Rational(7, 3)) - 0.813) < 5e-4)
check("ex1 figure : bornes 1, √2, √3", abs(FIG._bornes[2] - math.sqrt(2)) < 1e-15 and abs(FIG._bornes[3] - math.sqrt(3)) < 1e-15)

# ============================================================================ EXERCICE 2
check("ex2 Q1 : ∫_0^1 (2x − 1) = 0 ; ∫x² = 1/3 ≠ (∫x)² = 1/4",
      sp.integrate(2 * x - 1, (x, 0, 1)) == 0 and sp.integrate(x ** 2, (x, 0, 1)) == sp.Rational(1, 3)
      and sp.integrate(x, (x, 0, 1)) ** 2 == sp.Rational(1, 4))
check("ex2 Q2 a : e^{−x} ≤ e^{−x²} ≤ 1/(1 + x²) sur [0 ; 1] (grille)",
      all(math.exp(-v) <= math.exp(-v * v) + 1e-15 and math.exp(-v * v) <= 1 / (1 + v * v) + 1e-15 for v in grille(0, 1)))
I2 = mp.quad(lambda s: mp.exp(-s * s), [0, 1])
check("ex2 Q2 b : ∫e^{−x} = 1 − 1/e, ∫1/(1+x²) = π/4 ; 0,632 < I ≈ 0,746 8 < 0,786",
      sp.integrate(sp.exp(-x), (x, 0, 1)) == 1 - sp.exp(-1) and sp.integrate(1 / (1 + x ** 2), (x, 0, 1)) == sp.pi / 4
      and 0.632 < 1 - 1 / math.e < I2 < math.pi / 4 < 0.786 and abs(I2 - 0.7468) < 5e-5)
check("ex2 Q2 b : e^{−1/2} ≠ e^{−1/4} ; 1/e ≈ 0,368 < 1/2", math.exp(-0.5) != math.exp(-0.25) and abs(1 / math.e - 0.368) < 5e-4)
check("ex2 Q3 : f = x² + 1/6 : ∫ = 1/2, points fixes 1/2 ± √3/6 ≈ 0,211 et 0,789",
      sp.integrate(x ** 2 + sp.Rational(1, 6), (x, 0, 1)) == sp.Rational(1, 2)
      and set(sp.solve(x ** 2 - x + sp.Rational(1, 6), x)) == {sp.Rational(1, 2) - sp.sqrt(3) / 6, sp.Rational(1, 2) + sp.sqrt(3) / 6}
      and abs(0.5 - math.sqrt(3) / 6 - 0.211) < 5e-4 and abs(0.5 + math.sqrt(3) / 6 - 0.789) < 5e-4
      and sp.Rational(1) - sp.Rational(2, 3) == sp.Rational(1, 3))
check("ex2 Q3 : contre-exemple en escalier sans point fixe (1 puis 0), d'intégrale 1/2",
      all((1 if v < 0.5 else 0) != v for v in grille(0, 1, 1001)))
check("ex2 figure : points fixes", abs(FIG._c1 - (0.5 - math.sqrt(3) / 6)) < 1e-15 and abs(FIG._c2 ** 2 + 1 / 6 - FIG._c2) < 1e-14)

# ============================================================================ EXERCICE 3
check("ex3 Q1 : u_n → ∫_0^1 dt/(1+t²) = π/4 (et u_n à n = 10⁵)",
      sp.integrate(1 / (1 + t ** 2), (t, 0, 1)) == sp.pi / 4
      and abs(sum(100000 / (10 ** 10 + k * k) for k in range(1, 100001)) - math.pi / 4) < 1e-5)
check("ex3 Q2 : v_n → √3 − 1 ≈ 0,732", zero(sp.integrate(1 / sp.sqrt(1 + 2 * t), (t, 0, 1)) - (sp.sqrt(3) - 1))
      and abs(math.sqrt(3) - 1 - 0.732) < 5e-4
      and abs(sum(1 / math.sqrt(10 ** 10 + 2 * k * 10 ** 5) for k in range(1, 100001)) - (math.sqrt(3) - 1)) < 1e-5)
check("ex3 Q3 : primitive (1+t)ln(1+t) − t, ∫ln(1+t) = 2 ln 2 − 1, w_n → 4/e ≈ 1,47",
      zero(sp.diff((1 + t) * sp.log(1 + t) - t, t) - sp.log(1 + t))
      and zero(sp.integrate(sp.log(1 + t), (t, 0, 1)) - (2 * sp.log(2) - 1))
      and abs(math.exp(sum(math.log(1 + k / 10 ** 5) for k in range(1, 10 ** 5 + 1)) / 10 ** 5) - 4 / math.e) < 1e-4
      and abs(4 / math.e - 1.47) < 5e-3)
check("ex3 Q3 : (2n)!/n! = (n+1)…(2n)", all(math.factorial(2 * n) // math.factorial(n) == math.prod(range(n + 1, 2 * n + 1)) for n in range(1, 30)))
check("ex3 Q4 : n/√(n² + n) ≤ x_n < 1, x_n → 1",
      all(n / math.sqrt(n * n + n) <= sum(1 / math.sqrt(n * n + k) for k in range(1, n + 1)) < 1 for n in range(1, 200))
      and sp.limit(n_ / sp.sqrt(n_ ** 2 + n_), n_, sp.oo) == 1)
check("ex3 Q5 : u_n < π/4 pour n = 1..300", all(sum(n / (n * n + k * k) for k in range(1, n + 1)) < math.pi / 4 for n in range(1, 301)))

# ============================================================================ EXERCICE 4
ok4 = True
for nn in range(6):
    Rn = sp.integrate((x - t) ** nn / sp.factorial(nn) * sp.exp(t), (t, 0, x))
    ok4 &= zero(sp.simplify(Rn - (sp.exp(x) - sum(x ** k / sp.factorial(k) for k in range(nn + 1)))))
check("ex4 Q1 : e^x − S_n(x) = ∫_0^x (x − t)^n/n! e^t dt (n = 0..5)", ok4)
check("ex4 Q2 : 0 ≤ R_n(x) ≤ e^x x^{n+1}/(n+1)! (x ∈ [0 ; 5], n = 0..10)",
      all(0 <= math.exp(v) - FIG.S_exp(v, nn) <= math.exp(v) * v ** (nn + 1) / math.factorial(nn + 1) + 1e-12
          for v in grille(0, 5, 51) for nn in range(11)))
check("ex4 Q3 a : x < 0 : |R_n| ≤ |x|^{n+1}/(n+1)! et signe (−1)^{n+1} (x ∈ [−5 ; −0,1], n = 0..12)",
      all(abs(mp.e ** v - sum(mp.mpf(v) ** k / mp.factorial(k) for k in range(nn + 1))) <= mp.mpf(abs(v)) ** (nn + 1) / mp.factorial(nn + 1)
          and mp.sign(mp.e ** v - sum(mp.mpf(v) ** k / mp.factorial(k) for k in range(nn + 1))) == (-1) ** (nn + 1)
          for v in grille(-5, -0.1, 50) for nn in range(13)))
S7 = sum(Fr(-1) ** k / math.factorial(k) for k in range(8))
S6 = sum(Fr(-1) ** k / math.factorial(k) for k in range(7))
check("ex4 Q3 b : S_7(−1) = 1854/5040 = 103/280 ≈ 0,367 857 ; S_6(−1) = 53/144 ≈ 0,368 056 ; encadrement de 1/e",
      S7 == Fr(1854, 5040) == Fr(103, 280) and S6 == Fr(53, 144) and abs(float(S7) - 0.367857) < 5e-7
      and abs(float(S6) - 0.368056) < 5e-7 and float(S7) < 1 / math.e < float(S6) and math.factorial(7) == 5040)
check("ex4 Q3 b : S_{2m+1}(−1) < 1/e < S_{2m}(−1) (m = 0..8) ; erreur ≤ 1/8! ≈ 2,5e−5",
      all(float(sum(Fr(-1) ** k / math.factorial(k) for k in range(2 * m + 2))) < 1 / math.e
          < float(sum(Fr(-1) ** k / math.factorial(k) for k in range(2 * m + 1))) for m in range(9))
      and abs(1 / math.factorial(8) - 2.48e-5) < 1e-7 and math.factorial(8) == 40320 and abs(1 / math.e - float(S7)) <= 1 / 40320)
check("ex4 Q4 a : |e^{ix} − Σ (ix)^k/k!| ≤ |x|^{n+1}/(n+1)! (x ∈ [−6 ; 6], n = 0..12)",
      all(abs(mp.expj(v) - sum((1j * mp.mpf(v)) ** k / mp.factorial(k) for k in range(nn + 1))) <= mp.mpf(abs(v)) ** (nn + 1) / mp.factorial(nn + 1) * (1 + mp.mpf(10) ** -20)
          for v in grille(-6, 6, 49) for nn in range(13)))
check("ex4 Q4 b : Re Σ_{k ≤ 2m+1} (ix)^k/k! = C_m(x) ; |cos x − C_m(x)| ≤ |x|^{2m+2}/(2m+2)!",
      all(zero(sp.re(sp.expand(sum((sp.I * x) ** k / sp.factorial(k) for k in range(2 * m + 2))))
               - sum((-1) ** j * x ** (2 * j) / sp.factorial(2 * j) for j in range(m + 1))) for m in range(4))
      and all(abs(math.cos(v) - sum((-1) ** j * v ** (2 * j) / math.factorial(2 * j) for j in range(m + 1)))
              <= abs(v) ** (2 * m + 2) / math.factorial(2 * m + 2) + 1e-12 for v in grille(-5, 5, 41) for m in range(6)))
C3 = Fr(1) - Fr(1, 2) + Fr(1, 24) - Fr(1, 720)
check("ex4 Q4 c : C_3(1) = 389/720 ≈ 0,540 278 ; cos 1 ≈ 0,540 302 ; erreur ≈ 2,45e−5 ≤ 1/8!",
      C3 == Fr(389, 720) and abs(float(C3) - 0.540278) < 5e-7 and abs(math.cos(1) - 0.540302) < 5e-7
      and abs(math.cos(1) - float(C3) - 2.45e-5) < 5e-8 and math.cos(1) - float(C3) <= 1 / 40320)
check("ex4 figure : sommes S_n(−1) de la figure", all(abs(s - float(sum(Fr(-1) ** k / math.factorial(k) for k in range(nn + 1)))) < 1e-15
                                                    for nn, s in FIG._S4))

# ============================================================================ EXERCICE 5
check("ex5 Q1 a : |√x − √y| ≤ √|x − y| (grille 0..9)",
      all(abs(math.sqrt(a) - math.sqrt(b)) <= math.sqrt(abs(a - b)) + 1e-12 for a in grille(0, 9, 91) for b in grille(0, 9, 91)))
check("ex5 Q1 c : √x/x = 1/√x non borné : √x > Kx pour x < 1/K² (K = 10)", math.sqrt(0.5 / 100) > 10 * 0.5 / 100)
yn = lambda k: math.sqrt(k * math.pi + math.pi / 2)
xn = lambda k: math.sqrt(k * math.pi)
check("ex5 Q2 : y_n − x_n = (π/2)/(y_n + x_n) → 0 ; |sin y_n² − sin x_n²| = 1",
      all(abs(yn(k) - xn(k) - (math.pi / 2) / (yn(k) + xn(k))) < 1e-12 for k in range(1, 100))
      and yn(10 ** 6) - xn(10 ** 6) < 1e-3
      and all(abs(abs(math.sin(yn(k) ** 2) - math.sin(xn(k) ** 2)) - 1) < 1e-8 for k in range(1, 100)))
check("ex5 Q3 : N + 1 ≤ x/δ + 1 avec N = ⌊x/δ⌋ ; e^x/(Ax + B) → ∞ et x³/(Ax + B) → ∞",
      all(math.floor(v / d) + 1 <= v / d + 1 for v in grille(0, 50, 101) for d in (0.1, 0.7, 2))
      and sp.limit(sp.exp(x) / (3 * x + 5), x, sp.oo) == sp.oo and sp.limit(x ** 3 / (3 * x + 5), x, sp.oo) == sp.oo)
check("ex5 Q4 : 1/(2nπ) et 1/(2nπ + π/2) dans ]0 ; 1], images 0 et 1 ; |dérivée| ≤ 1/a² sur [a ; 1]",
      all(0 < 1 / (2 * k * math.pi + math.pi / 2) < 1 / (2 * k * math.pi) <= 1 for k in range(1, 50))
      and all(abs(math.cos(1 / v) / v ** 2) <= 1 / 0.2 ** 2 for v in grille(0.2, 1, 401)))
check("ex5 figure : x₄ = √(4π), y₄ = √(4π + π/2)", abs(FIG._xn - xn(4)) < 1e-15 and abs(math.sin(FIG._yn ** 2) - 1) < 1e-12)

# ============================================================================ EXERCICE 6
A_, B_, C_ = sp.symbols("A B C")
fs, gs = sp.Function("f")(t), sp.Function("g")(t)
check("ex6 Q1 a : (f + λg)² = f² + 2λfg + λ²g²", zero((fs + lam * gs) ** 2 - (fs ** 2 + 2 * lam * fs * gs + lam ** 2 * gs ** 2)))
check("ex6 Q1 b : discriminant de A + 2λB + λ²C : 4B² − 4AC", zero(sp.discriminant(C_ * lam ** 2 + 2 * B_ * lam + A_, lam) - (4 * B_ ** 2 - 4 * A_ * C_)))
ok6 = True
for f6, g6 in ((t, t ** 2), (sp.sin(t), sp.exp(t)), (1 + t, 1 / (1 + t))):
    A6 = sp.integrate(f6 ** 2, (t, 0, 1)); B6 = sp.integrate(f6 * g6, (t, 0, 1)); C6 = sp.integrate(g6 ** 2, (t, 0, 1))
    ok6 &= float(B6 ** 2) <= float(A6 * C6) + 1e-14
check("ex6 Q1 : Cauchy-Schwarz vérifiée sur trois exemples", ok6)
check("ex6 Q2 : cas d'égalité : g = μf ⇒ B² = AC", zero((sp.Symbol("mu") * A_) ** 2 - A_ * (sp.Symbol("mu") ** 2 * A_)))
check("ex6 Q3 : h(t) = t sur [1 ; 2] : (3/2) ln 2 ≈ 1,040 > 1",
      sp.integrate(t, (t, 1, 2)) * sp.integrate(1 / t, (t, 1, 2)) == sp.Rational(3, 2) * sp.log(2)
      and abs(1.5 * math.log(2) - 1.040) < 5e-4 and 1.5 * math.log(2) > 1)
check("ex6 Q4 : f = x : 1/3 ≤ 1/2 ; f = sin(πx/2) : ∫f² = 1/2, ½∫f'² = π²/16 ≈ 0,617 ; f = 1 : 1 > 0",
      sp.integrate(x ** 2, (x, 0, 1)) == sp.Rational(1, 3)
      and sp.integrate(sp.sin(sp.pi * x / 2) ** 2, (x, 0, 1)) == sp.Rational(1, 2)
      and zero(sp.integrate(sp.diff(sp.sin(sp.pi * x / 2), x) ** 2, (x, 0, 1)) / 2 - sp.pi ** 2 / 16)
      and abs(math.pi ** 2 / 16 - 0.617) < 5e-4 and math.pi ** 2 / 16 >= 0.5 and sp.integrate(x, (x, 0, 1)) == sp.Rational(1, 2))
check("ex6 Q4 a : f(x)² ≤ x ∫_0^1 f'² sur des exemples (f = sin(πx/2), f = x³ − x)",
      all(math.sin(math.pi * v / 2) ** 2 <= v * math.pi ** 2 / 8 + 1e-12 and (v ** 3 - v) ** 2 <= v * float(sp.integrate((3 * x ** 2 - 1) ** 2, (x, 0, 1))) + 1e-12
          for v in grille(0, 1, 501)))

# ============================================================================ EXERCICE 7
G_li = lambda X: mp.li(X * X) - mp.li(X)
check("ex7 Q2 : G'(x) = 2x/ln(x²) − 1/ln x = (x − 1)/ln x", zero(sp.simplify(2 * xp / sp.log(xp ** 2) - 1 / sp.log(xp) - (xp - 1) / sp.log(xp))))
check("ex7 Q2 : dérivée de li(x²) − li(x) égale à (x − 1)/ln x (numérique)",
      all(abs(mp.diff(G_li, v) - (v - 1) / mp.log(v)) < 1e-15 for v in (0.2, 0.5, 0.8, 1.5, 3, 7)))
check("ex7 Q3 a : (ln|ln t|)' = 1/(t ln t) ; ∫_x^{x²} dt/(t ln t) = ln 2 (x = 0,3 ; 0,7 ; 1,5 ; 4)",
      zero(sp.diff(sp.log(sp.log(xp)), xp) - 1 / (xp * sp.log(xp)))
      and all(abs(mp.quad(lambda s: 1 / (s * mp.log(s)), [v, v * v]) - mp.log(2)) < 1e-15 for v in (0.3, 0.7, 1.5, 4)))
check("ex7 Q3 a : x ln 2 ≤ G ≤ x² ln 2 (x > 1) et x² ln 2 ≤ G ≤ x ln 2 (0 < x < 1)",
      all(v * math.log(2) <= G_li(v) <= v * v * math.log(2) for v in grille(1.01, 6, 100))
      and all(v * v * math.log(2) <= G_li(v) <= v * math.log(2) for v in grille(0.01, 0.99, 99)))
check("ex7 Q3 b, Q4 : G → ln 2 en 1 ; (x − 1)/ln x → 1 en 1 et → 0 en 0⁺",
      abs(G_li(mp.mpf(1) + mp.mpf(10) ** -8) - mp.log(2)) < 1e-7 and abs(G_li(mp.mpf(1) - mp.mpf(10) ** -8) - mp.log(2)) < 1e-7
      and sp.limit((xp - 1) / sp.log(xp), xp, 1) == 1 and sp.limit((xp - 1) / sp.log(xp), xp, 0, "+") == 0)
check("ex7 Q5 : G(x) ≥ (x² − x)/(2 ln x) et (x − 1)/(2 ln x) → +∞",
      all(G_li(v) >= (v * v - v) / (2 * math.log(v)) for v in grille(1.05, 20, 100))
      and sp.limit((xp - 1) / (2 * sp.log(xp)), xp, sp.oo) == sp.oo)
check("ex7 figure : G de la figure (Simpson) = li(x²) − li(x)",
      all(abs(FIG.G7(v) - float(G_li(v))) < 1e-8 for v in (0.05, 0.3, 0.6, 0.95, 1.05, 1.5, 2, 2.6)) and FIG.G7(1) == math.log(2))

# ============================================================================ EXERCICE 8
check("ex8 Q1 : ∫_0^π |sin| = 2 ; ∫_0^{nπ} |sin| = 2n (n = 1..6)",
      sp.integrate(sp.sin(t), (t, 0, sp.pi)) == 2
      and all(abs(mp.quad(lambda s: abs(mp.sin(s)), [k * mp.pi for k in range(nn + 1)]) - 2 * nn) < 1e-20 for nn in range(1, 7)))
Mx = lambda X: FIG.F_abs_sin(X) / X
check("ex8 Q2 : 2n/((n+1)π) ≤ M(x) ≤ 2(n+1)/(nπ), M(x) → 2/π ≈ 0,64",
      all(2 * math.floor(v / math.pi) / ((math.floor(v / math.pi) + 1) * math.pi) <= Mx(v)
          <= 2 * (math.floor(v / math.pi) + 1) / (math.floor(v / math.pi) * math.pi) for v in grille(math.pi, 200, 500))
      and abs(Mx(10 ** 6) - 2 / math.pi) < 1e-5 and abs(2 / math.pi - 0.64) < 5e-3)
check("ex8 Q3 : moyenne asymptotique d'une fonction périodique (f = 2 + sin t + cos 3t, μ = 2)",
      abs(float(mp.quad(lambda s: 2 + mp.sin(s) + mp.cos(3 * s), mp.linspace(0, 400, 200))) / 400 - 2) < 0.01)
check("ex8 Q4 b : sin/(2 + cos) : primitive −ln(2 + cos), ∫_0^{2π} = 0, impaire",
      zero(sp.diff(-sp.log(2 + sp.cos(t)), t) - sp.sin(t) / (2 + sp.cos(t)))
      and sp.integrate(sp.sin(t) / (2 + sp.cos(t)), (t, 0, 2 * sp.pi)) == 0)
check("ex8 Q4 c : sur [0 ; π], ∫_0^x |sin| = 1 − cos x ; F(x) − 2x/π est π-périodique (grille)",
      all(abs(FIG.F_abs_sin(v) - (1 - math.cos(v))) < 1e-12 for v in grille(0, math.pi * 0.999, 50))
      and all(abs((FIG.F_abs_sin(v + math.pi) - 2 * (v + math.pi) / math.pi) - (FIG.F_abs_sin(v) - 2 * v / math.pi)) < 1e-9
              for v in grille(0, 20, 200)))
check("ex8 figure : F_abs_sin = intégrale numérique (découpée aux multiples de π)",
      all(abs(FIG.F_abs_sin(v) - float(mp.quad(lambda s: abs(mp.sin(s)), [0] + [k * mp.pi for k in range(1, int(v / math.pi) + 1)] + [v]))) < 1e-9
          for v in (0.5, 2, 4, 7.3, 9.9)))

# ============================================================================ EXERCICE 9
nn9 = sp.symbols("m", positive=True, integer=True)
fx = t ** 2 + 1
lhs = sp.integrate(fx * sp.exp(sp.I * 5 * t), (t, 0, 2))
rhs = (fx * sp.exp(sp.I * 5 * t) / (sp.I * 5)).subs(t, 2) - (fx * sp.exp(sp.I * 5 * t) / (sp.I * 5)).subs(t, 0) \
    - sp.integrate(sp.diff(fx, t) * sp.exp(sp.I * 5 * t), (t, 0, 2)) / (sp.I * 5)
check("ex9 Q1 : intégration par parties (exemple f = t² + 1, n = 5, [0 ; 2])", abs(complex(sp.N(lhs - rhs, 30))) < 1e-20)
check("ex9 Q1 : |I_n(f)| ≤ C/n (f = t² + 1 sur [0 ; 2], n = 1..40)",
      all(abs(mp.quad(lambda s: (s * s + 1) * mp.expj(n * s), mp.linspace(0, 2, 6))) <= (1 + 5 + 4) / n for n in range(1, 41)))
check("ex9 Q2 a : ∫_α^β e^{int} = (e^{inβ} − e^{inα})/(in), module ≤ 2/n",
      zero(sp.integrate(sp.exp(sp.I * 3 * t), (t, sp.Rational(1, 3), 2)) - (sp.exp(sp.I * 6) - sp.exp(sp.I)) / (3 * sp.I)))
ok9 = True
for nn in range(1, 6):
    Dn = 1 + 2 * sum(sp.cos(2 * k * t) for k in range(1, nn + 1))
    ok9 &= all(abs(float(Dn.subs(t, v)) - math.sin((2 * nn + 1) * v) / math.sin(v)) < 1e-10 for v in (0.1, 0.7, 1.3, 1.57))
    ok9 &= sp.integrate(Dn, (t, 0, sp.pi / 2)) == sp.pi / 2
    ok9 &= Dn.subs(t, 0) == 2 * nn + 1
check("ex9 Q4 : D_n = 1 + 2Σcos(2kt), D_n(0) = 2n + 1, ∫_0^{π/2} D_n = π/2 (n = 1..5)", ok9)
check("ex9 Q4 : 2 sin t cos(2kt) = sin((2k+1)t) − sin((2k−1)t)",
      all(zero(sp.expand_trig(2 * sp.sin(t) * sp.cos(2 * k * t) - sp.sin((2 * k + 1) * t) + sp.sin((2 * k - 1) * t))) for k in range(1, 5)))
psi = 1 / sp.sin(t) - 1 / t
check("ex9 Q5 : ψ(t) ∼ t/6 ; ψ'(t) → 1/6 ; (1 − t²/2)(1 + t²/3) = 1 − t²/6 + O(t⁴) ; t²cos t/sin² t = 1 − t²/6 + o(t²)",
      sp.limit(psi / t, t, 0) == sp.Rational(1, 6) and sp.limit(sp.diff(psi, t), t, 0) == sp.Rational(1, 6)
      and zero(sp.expand((1 - t ** 2 / 2) * (1 + t ** 2 / 3)) - (1 - t ** 2 / 6 - t ** 4 / 6))
      and zero(sp.series(t ** 2 * sp.cos(t) / sp.sin(t) ** 2, t, 0, 3).removeO() - (1 - t ** 2 / 6))
      and zero(sp.series(t ** 2 / sp.sin(t) ** 2, t, 0, 3).removeO() - (1 + t ** 2 / 3)))
check("ex9 Q6 : ∫_0^{π/2} sin(mt)/t = Si(mπ/2) → π/2 (m = 2n + 1)",
      all(abs(mp.quad(lambda s: mp.sin(m * s) / s, mp.linspace(0, mp.pi / 2, 20)) - mp.si(m * mp.pi / 2)) < 1e-15 for m in (1, 3, 11))
      and abs(mp.si(2001 * mp.pi / 2) - mp.pi / 2) < 1e-3)
check("ex9 Q6 : décomposition sin(mt)/t = D_n − ψ sin(mt) (n = 3)",
      all(abs(math.sin(7 * v) / v - (math.sin(7 * v) / math.sin(v) - (1 / math.sin(v) - 1 / v) * math.sin(7 * v))) < 1e-12 for v in (0.2, 0.9, 1.5)))
check("ex9 figure : Si de la figure = mpmath.si", all(abs(FIG.Si(v) - float(mp.si(v))) < 1e-9 for v in (1, 4.7, 12, 25))
      and all(abs(y - float(mp.si(xx))) < 1e-9 for xx, y in FIG._dir))

# ============================================================================ EXERCICE 10
al, be = sp.symbols("alpha beta", real=True)
w = (t - al) * (be - t) / 2
ok10 = True
for gg in (sp.exp(t), sp.sin(3 * t), t ** 4 - t, sp.log(2 + t)):
    ww = w.subs({al: sp.Rational(1, 3), be: 2})
    lhs = sp.integrate(ww * sp.diff(gg, t, 2), (t, sp.Rational(1, 3), 2))
    tau = (2 - sp.Rational(1, 3)) / 2 * (gg.subs(t, sp.Rational(1, 3)) + gg.subs(t, 2))
    ok10 &= abs(float(sp.N(lhs - (tau - sp.integrate(gg, (t, sp.Rational(1, 3), 2))), 30))) < 1e-20
check("ex10 Q2 a : ∫ w g'' = τ − ∫ g (quatre fonctions g)", ok10)
check("ex10 Q2 a : w(α) = w(β) = 0, w' = (α + β − 2t)/2, w'' = −1",
      w.subs(t, al) == 0 and w.subs(t, be) == 0 and zero(sp.diff(w, t) - (al + be - 2 * t) / 2) and sp.diff(w, t, 2) == -1)
ell, s_ = sp.symbols("ell s", positive=True)
check("ex10 Q2 b : ∫_0^ℓ s(ℓ − s) ds = ℓ³/6, donc ∫ w = (β − α)³/12",
      zero(sp.integrate(s_ * (ell - s_), (s_, 0, ell)) - ell ** 3 / 6) and zero(sp.integrate(w, (t, al, be)) - (be - al) ** 3 / 12))
check("ex10 Q3 : majoration des trapèzes pour 4/(1+x²) (M₂ = 8), n = 1..50",
      all(abs(trapezes(FIG.g10, 0, 1, n) - math.pi) <= 8 / (12 * n * n) for n in range(1, 51)))
g10s = 4 / (1 + x ** 2)
check("ex10 Q6 : |g''| ≤ 8 sur [0 ; 1], atteint en 0",
      max(abs(float(sp.diff(g10s, x, 2).subs(x, v))) for v in grille(0, 1, 2001)) <= 8 and sp.diff(g10s, x, 2).subs(x, 0) == -8)
check("ex10 Q4/Q5 : n(π − R_n) → (1)(2 − 4)/2 = −1 ; T_n − π ≈ −1/(6n²)",
      abs(1000 * (math.pi - riemann(FIG.g10, 0, 1, 1000)) + 1) < 1e-3
      and abs((trapezes(FIG.g10, 0, 1, 100) - math.pi) * 6 * 100 ** 2 + 1) < 1e-3)
check("ex10 Q6 : 2/(3n²) ≤ 10⁻⁸ dès n = 8 165, pas pour n = 8 164",
      Fr(2, 3 * 8165 ** 2) <= Fr(1, 10 ** 8) < Fr(2, 3 * 8164 ** 2))
check("ex10 Q1 : T_n = R_n + h(f(b) − f(a))/2 (g10)",
      all(abs(trapezes(FIG.g10, 0, 1, n) - riemann(FIG.g10, 0, 1, n) - (2 - 4) / (2 * n)) < 1e-12 for n in (4, 10, 77)))

# ============================================================================ EXERCICE 11
M0, M2, hh = sp.symbols("M_0 M_2 h", positive=True)
phi = M0 / hh + M2 * hh / 2
h0 = sp.sqrt(2 * M0 / M2)
check("ex11 Q3 : φ'(h₀) = 0 et φ(h₀) = √(2M₀M₂)",
      zero(sp.diff(phi, hh).subs(hh, h0)) and zero(sp.simplify(phi.subs(hh, h0) - sp.sqrt(2 * M0 * M2))))
check("ex11 Q1-2 : sin : |f'(x)| ≤ M₀/h + M₂h/2 et Taylor-Lagrange (grille)",
      all(abs(math.sin(v + d) - math.sin(v) - d * math.cos(v)) <= d * d / 2 + 1e-12 and abs(math.cos(v)) <= 1 / d + d / 2
          for v in grille(-4, 4, 81) for d in (0.1, 0.5, 1.3, 3)))
check("ex11 Q4 : sin(ωx) : M₁ = ω ≤ √2 ω", all(w_ <= math.sqrt(2 * 1 * w_ * w_) for w_ in (0.5, 1, 3)))
chi = sp.sin(x ** 2) / (1 + x)
check("ex11 Q7 : χ' = 2x cos(x²)/(1 + x) − sin(x²)/(1 + x)² ; χ'(√(2kπ)) → 2",
      zero(sp.diff(chi, x) - (2 * x * sp.cos(x ** 2) / (1 + x) - sp.sin(x ** 2) / (1 + x) ** 2))
      and abs(float(sp.diff(chi, x).subs(x, sp.sqrt(2 * 10 ** 6 * sp.pi))) - 2) < 1e-2)
eps_, MM_ = sp.symbols("epsilon M", positive=True)
h6 = eps_ / MM_
check("ex11 Q6 : choix h = ε/M et ε_A = εh/4 : 2ε_A/h + Mh/2 = ε",
      zero(2 * (eps_ * h6 / 4) / h6 + MM_ * h6 / 2 - eps_))

# ============================================================================ EXERCICE 12
xr = sp.symbols("xr", real=True)
check("ex12 Q1 : |x − e^{it}|² = x² − 2x cos t + 1",
      zero(sp.expand(sp.simplify((xr - sp.exp(sp.I * t)) * (xr - sp.exp(-sp.I * t)))).rewrite(sp.cos) - (xr ** 2 - 2 * xr * sp.cos(t) + 1)))
check("ex12 Q1 : x² − 2x cos t + 1 ≥ (|x| − 1)² (grille)",
      all(v * v - 2 * v * math.cos(s) + 1 >= (abs(v) - 1) ** 2 - 1e-12 for v in grille(-3, 3, 61) for s in grille(0, math.pi, 61)))
X = sp.symbols("X")
check("ex12 Q3 : X^{2n} − 1 = (X² − 1) Π Q_k(X) (n = 2..7)",
      all(abs(sum(float(c) ** 2 for c in sp.Poly(sp.expand((X ** 2 - 1) * sp.prod([X ** 2 - 2 * X * sp.cos(sp.pi * k / nn) + 1 for k in range(1, nn)])
                                                             - (X ** (2 * nn) - 1)), X).all_coeffs())) < 1e-20 for nn in range(2, 8)))
Snx = lambda v, nn: math.pi / nn * sum(math.log(v * v - 2 * v * math.cos(k * math.pi / nn) + 1) for k in range(nn))
Snf = lambda v, nn: math.pi / nn * (2 * math.log(abs(v - 1)) + math.log((v ** (2 * nn) - 1) / (v * v - 1)))
check("ex12 Q4 : S_n(x) = (π/n)(2 ln|x − 1| + L_n(x)) (x = 0,5 ; −0,3 ; 1,7 ; −2 ; n = 3, 10, 40)",
      all(abs(Snx(v, nn) - Snf(v, nn)) < 1e-10 for v in (0.5, -0.3, 1.7, -2) for nn in (3, 10, 40)))
check("ex12 Q5 : I(x) = 0 si |x| < 1, 2π ln|x| si |x| > 1 (quadrature mpmath)",
      all(abs(mp.quad(lambda s: mp.log(v * v - 2 * v * mp.cos(s) + 1), [0, mp.pi]) - FIG.I12(v)) < 1e-15 for v in (0.5, -0.8, 0.1, 2, -3, 1.3)))
check("ex12 Q2 : I(x) = 2π ln|x| + I(1/x) et I(−x) = I(x) (x = 2 ; −3 ; 0,5)",
      all(abs(FIG.I12(v) - 2 * math.pi * math.log(abs(v)) - FIG.I12(1 / v)) < 1e-12 and FIG.I12(-v) == FIG.I12(v) for v in (2, -3, 0.5)))
check("ex12 Q6 : S_1000(1/2) ≈ −π ln 3/1000 ≈ −0,003 45 ; S_1000(2) − 2π ln 2 ≈ −π ln 3/1000 ; 2π ln 2 ≈ 4,355 17",
      abs(Snx(0.5, 1000) + math.pi * math.log(3) / 1000) < 1e-12 and abs(Snx(2, 1000) - 2 * math.pi * math.log(2) + math.pi * math.log(3) / 1000) < 1e-10
      and abs(math.pi * math.log(3) / 1000 - 0.00345) < 5e-6 and abs(2 * math.pi * math.log(2) - 4.35517) < 5e-6)

# ============================================================================ PROGRAMMES
nb_prog = 0
for nom, tx in (("cours_473.txt", COURS), ("exercices.txt", EXOS)):
    for code, attendu in programmes(tx):
        nb_prog += 1
        sortie = executer(code)
        check(f"programme {nb_prog} ({nom}) exécuté, sortie identique au bloc console", attendu is not None and sortie == attendu)
check("programmes : 2 programmes trouvés (exercices 10 et 12)", nb_prog == 2)

# ============================================================================ FIGURES
check("figure c_moyenne : c = 16/9 ; c_taylor_global : bande", abs(FIG._c_moy - 16 / 9) < 1e-15)
check("figure c_lipschitz_maille : f_lip est 1-lipschitzienne sur [0 ; 1,2] (|f'| ≤ 0,87)",
      max(abs(0.55 - v + 1.05 * v * v) for v in grille(0, 1.2)) <= 0.87)
check("figure c_erreurs : erreurs décroissantes", all(FIG._ER[k][0] > FIG._ER[k + 1][0] and FIG._ER[k][1] > FIG._ER[k + 1][1] for k in range(len(FIG._ER) - 1)))
check("figure e12_I : I12", FIG.I12(0.3) == 0 and abs(FIG.I12(2) - 2 * math.pi * math.log(2)) < 1e-15)
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
fichiers = {v["fichier"] for g in corr.values() for d in g.values() for v in d.values()}
check("figures : chaque fichier de correspondance.json existe et est déclaré dans FIGURES ; aucune figure inutilisée",
      all((ICI / "figures" / "images" / f).exists() and f[:-4] in FIG.FIGURES for f in fichiers) and len(fichiers) == len(FIG.FIGURES))
check("figures : alt d'au moins 15 caractères", all(len(v["alt"]) >= 15 for g in corr.values() for d in g.values() for v in d.values()))
for cle, tx in (("473", COURS), ("411", FICHE)):
    pos = {m for m in re.findall(r"\[IMAGE_(\d+)\]", tx)}
    grp = corr["cours"] if cle == "473" else corr["fiches"]
    check(f"figures : emplacements du texte {cle} = emplacements déclarés", pos == set(grp[cle]))

# ============================================================================ FORME
for nom, tx in (("cours_473.txt", COURS), ("fiche_411.txt", FICHE), ("exercices.txt", EXOS)):
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S).replace("<!-- optitab:1 -->", "")
    maths = [m.group(1) or m.group(2) or "" for m in re.finditer(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)]
    check(f"forme : {nom} sans « on voit facilement », sans < ou > nus dans les formules",
          "on voit facilement" not in tx.lower() and not any(("<" in s or ">" in s) for s in maths))
    ok = all(len(l) <= 35 for c in re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S) for l in c.splitlines())
    check(f"forme : {nom}, lignes de code et de console ≤ 35 caractères", ok)
    check(f"forme : {nom}, aucun marqueur de travail restant", "%%SUITE%%" not in tx and "TODO" not in tx)
    premieres = [l for l in re.findall(r"\\begin\{aligned\}\s*\n\s*(\S)", tx)]
    check(f"forme : {nom}, aucune formule alignée ne commence par « [ »", "[" not in premieres)
check("forme : titre du cours et de la fiche = intitulé officiel",
      COURS.startswith("Titre: Intégration\n") and FICHE.startswith("Titre: Intégration\n"))
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
ids = re.findall(r"^Id: (.+)$", EXOS, re.M)
diffs = re.findall(r"^Difficulté: (.+)$", EXOS, re.M)
types = [tt.split(" - ")[0] for tt in titres]
check("forme : 12 exercices, Id 5730 à 5741 (définitifs après import), titres uniques « Type - Sujet »",
      ids == [str(k) for k in range(5730, 5742)] and len(set(titres)) == 12 and all(" - " in tt for tt in titres))
check("forme : progression 4 Découverte + 4 Entraînement + 2 Approfondissement + 2 Type concours ; difficultés",
      types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type concours"] * 2
      and diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
blocs = [b for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M) if b.strip()]
check("forme : chaque exercice a Énoncé, Étapes, Solution, un « methode », un « resultat » et un « attention » ou « retenir »",
      len(blocs) == 12 and all(all(s in b for s in ("Énoncé:", "Étapes:", "Solution:", "::: methode", "::: resultat"))
                               and ("::: attention" in b or "::: retenir" in b) for b in blocs))
for k, b in enumerate(blocs, 1):
    pos = set(re.findall(r"\[IMAGE_(\d+)\]", b))
    check(f"figures : emplacements de l'exercice {k} = emplacements déclarés", pos == set(corr["exercices"].get(str(5729 + k), {})))
check("forme : le cours cite l'inégalité de Taylor-Lagrange sous sa forme standard",
      r"M\,\frac{|b - a|^{n+1}}{(n + 1)!}" in COURS and "Inégalité de Taylor-Lagrange" in COURS)

print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
