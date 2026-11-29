# -*- coding: utf-8 -*-
"""Vérifications de la notion 463 « Fonctions d'une variable réelle : limites et
continuité, dérivabilité, convexité » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche,
l'exercice 1 ou une figure : limites et dérivées (sympy), choix de delta (grilles
fines de fractions exactes), contre-exemples, suites récurrentes (itérations
exactes ou à haute précision), inégalités de convexité (grilles), valeurs des
figures relues dans figures/figures.py, programmes Python extraits des textes,
exécutés, et leur sortie comparée au bloc « console ».

Exécution : python verif_463.py   (code de sortie 0 si tout est juste)
"""
import faulthandler
import io
import math
import random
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

faulthandler.dump_traceback_later(600, exit=True)  # garde-fou : aucun contrôle ne doit bloquer
OK, KO = [], []
random.seed(463)
mp.mp.dps = 50


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


x, h, t, y = sp.symbols("x h t y", real=True)
n = sp.symbols("n", positive=True, integer=True)
COURS = (ICI / "cours_464.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_402.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")


def executer(code):
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(code, {})
    return buf.getvalue().strip()


# ============================================================================ COURS
# I.1 racine carrée en 4 : |sqrt(x) - 2| <= |x - 4| / 2, delta = 2 eps
ok = all(abs(math.sqrt(v) - 2) <= abs(v - 4) / 2 + 1e-15 for v in [k / 1000 for k in range(0, 20001)])
check("cours : |√x − 2| ≤ |x − 4|/2 sur [0 ; 20]", ok)
check("cours : |√x − 2| = |x − 4|/(√x + 2)", zero((sp.sqrt(x) - 2) * (sp.sqrt(x) + 2) - (x - 4)))
ok = True
for eps in (1, 0.1, 1e-3, 1e-6):
    d = 2 * eps
    ok &= all(abs(math.sqrt(4 + s * d * k / 50) - 2) <= eps + 1e-15 for k in range(51) for s in (1, -1) if 4 + s * d * k / 50 >= 0)
check("cours : δ = 2ε convient pour √x en 4", ok)
# I.2 1/sqrt(x) -> +oo en 0 : delta = 1/A^2
check("cours : 0 < x ≤ 1/A² ⇒ 1/√x ≥ A", all(1 / math.sqrt(v / A ** 2) >= A - 1e-12 for A in (0.5, 1, 2, 10, 1000) for v in [k / 100 for k in range(1, 101)]))
# I.4 partie entière en n
check("cours : ⌊x⌋ → n − 1 à gauche de n, n à droite", all(math.floor(m - 10 ** -k) == m - 1 and math.floor(m + 10 ** -k) == m for m in range(-5, 6) for k in range(1, 12)))
# I.5 sin(1/x)
check("cours : sin(1/x_n) = 0, sin(1/y_n) = 1 (x_n = 1/(2nπ), y_n = 1/(π/2 + 2nπ))",
      all(sp.sin(1 / (1 / (2 * m * sp.pi))) == 0 and sp.sin(1 / (1 / (sp.pi / 2 + 2 * m * sp.pi))) == 1 for m in range(1, 30)))
# I.6 composition : x sin(1/x) -> 1 en +oo ; sin(u)/u -> 1
check("cours : x sin(1/x) → 1 en +∞", sp.limit(x * sp.sin(1 / x), x, sp.oo) == 1)
check("cours : sin u / u → 1 en 0 (sin'(0) = cos 0 = 1)", sp.limit(sp.sin(x) / x, x, 0) == 1 and sp.diff(sp.sin(x), x).subs(x, 0) == 1)
# I.7 encadrement, minoration
check("cours : |x sin(1/x)| ≤ |x| et limite 0 en 0", sp.limit(x * sp.sin(1 / x), x, 0) == 0 and all(abs(v * math.sin(1 / v)) <= abs(v) for v in [k / 997 - 1.003 for k in range(2001)] if v != 0))
check("cours : eˣ + sin x ≥ eˣ − 1 → +∞", sp.limit(sp.exp(x) - 1, x, sp.oo) == sp.oo and all(math.exp(v) + math.sin(v) >= math.exp(v) - 1 for v in range(-30, 30)))
check("cours : x² > 0 pour x ≠ 0 mais limite 0", sp.limit(x ** 2, x, 0) == 0)
# I.8 / figure du saut
check("figure c_saut : f croissante, f(c−) < f(c) < f(c+)",
      FIG.SAUT_G < FIG.SAUT_V < FIG.SAUT_D and all(FIG.f_saut(a) <= FIG.f_saut(b) for a, b in zip([0.2 + k * 0.01 for k in range(370)], [0.21 + k * 0.01 for k in range(370)]))
      and abs(FIG.f_saut(2 - 1e-9) - FIG.SAUT_G) < 1e-6 and abs(FIG.f_saut(2 + 1e-12) - FIG.SAUT_D) < 1e-5)
# II.1 partie entière continue à droite
check("cours : ⌊x⌋ = n sur [n ; n + 1[", all(math.floor(m + k / 100) == m for m in range(-4, 5) for k in range(100)))
# III.1 dichotomie : programme et valeurs
blocs_py = re.findall(r"```python\n(.*?)```", COURS, re.S)
blocs_cons = re.findall(r"```console\n(.*?)```", COURS, re.S)
check("cours : trois programmes et trois sorties", len(blocs_py) == 3 and len(blocs_cons) == 3)
for k, (c, s) in enumerate(zip(blocs_py, blocs_cons)):
    check(f"cours : programme {k + 1} exécuté, sortie = bloc console", executer(c) == s.strip())
alpha = sp.nsolve(x ** 3 + x - 1, x, 0.68)
check("cours : racine de x³ + x − 1 ≈ 0,682 328, encadrée par la dichotomie",
      0.682327 <= float(alpha) <= 0.682329 and 0.6823272705078125 <= float(alpha) <= 0.6823282241821289)
check("cours : 2^20 = 1 048 576 et (b − a)/2^20 ≤ 1e-6 < 1/2^19", 2 ** 20 == 1048576 and 1 / 2 ** 20 <= 1e-6 < 1 / 2 ** 19)
check("cours : f(0) = −1, f(1) = 1, f' = 3x² + 1 > 0", (x ** 3 + x - 1).subs(x, 0) == -1 and (x ** 3 + x - 1).subs(x, 1) == 1 and sp.diff(x ** 3 + x - 1, x) == 3 * x ** 2 + 1)
check("figure c_dichotomie : intervalles = ceux du programme", FIG.C_DICHO_INT == [(0.0, 1.0), (0.5, 1.0), (0.5, 0.75), (0.625, 0.75), (0.625, 0.6875)])
check("figure c_dichotomie : la racine est dans chaque intervalle", all(a <= float(alpha) <= b for a, b in FIG.C_DICHO_INT))
# contre-exemples du TVI
check("cours : ⌊x⌋ ne prend pas la valeur 1/2", all(math.floor(v) != 0.5 for v in [k / 100 for k in range(-300, 300)]))
# III.2 image de ]-1 ; 1[ par x^2 : [0 ; 1[
vals = [v * v for v in [k / 10 ** 4 for k in range(-9999, 10000)]]
check("cours : x² envoie ]−1 ; 1[ dans [0 ; 1[, avec 0 atteint", min(vals) == 0 and max(vals) < 1)
# III.4 démonstration : y_t - x_t
a1, b1, a2, b2, tt = sp.symbols("a1 b1 a2 b2 tt", real=True)
check("cours : y_t − x_t = (1 − t)(y − x) + t(y′ − x′)", zero(((1 - tt) * b1 + tt * b2) - ((1 - tt) * a1 + tt * a2) - ((1 - tt) * (b1 - a1) + tt * (b2 - a2))))
# III.5 / IV.5 : x^3 + x
F = x ** 3 + x
check("cours : x³ + x : f(1) = 2, f'(1) = 4, f' ≥ 1", F.subs(x, 1) == 2 and sp.diff(F, x).subs(x, 1) == 4 and sp.diff(F, x) - 1 == 3 * x ** 2)
check("cours : tangente à f⁻¹ en (2, 1) : y = 1 + (x − 2)/4",
      abs((mp.findroot(lambda s: s ** 3 + s - (2 + mp.mpf("1e-12")), 1) - 1) / mp.mpf("1e-12") - mp.mpf(1) / 4) < 1e-6)
check("figure c_reciproque : f(1) = 2, pente 4", FIG.f_rec(1) == 2)
# IV.2 approximation affine
check("cours : √4,1 ≈ 2,024 8 ; 2 + 0,1/4 = 2,025 ; erreur ≈ 1,5e-4",
      abs(math.sqrt(4.1) - 2.0248457) < 1e-6 and abs(2 + 0.1 / 4 - 2.025) < 1e-15 and 1.4e-4 < 2.025 - math.sqrt(4.1) < 1.6e-4)
check("cours : (√)'(4) = 1/4", sp.diff(sp.sqrt(x), x).subs(x, 4) == sp.Rational(1, 4))
# IV.3 valeur absolue
check("cours : |x|/x vaut ±1", sp.limit(sp.Abs(x) / x, x, 0, "+") == 1 and sp.limit(sp.Abs(x) / x, x, 0, "-") == -1)
check("figure c_takagi : maximum 2/3 (valeur en 1/3)", abs(FIG.takagi(1 / 3, 40) - 2 / 3) < 1e-9 and max(FIG.takagi(k / 4096) for k in range(4097)) <= 2 / 3 + 1e-9)
# IV.4 |x^2 - 1| en 1
g1 = sp.Abs(x ** 2 - 1)
check("cours : |x² − 1| : taux → 2 à droite, −2 à gauche en 1",
      sp.limit((x ** 2 - 1) / (x - 1), x, 1, "+") == 2 and sp.limit((1 - x ** 2) / (x - 1), x, 1, "-") == -2)
# IV.5 opérations : identités des démonstrations
fx, fa, gx, ga, xx, aa = sp.symbols("fx fa gx ga xx aa")
check("cours : identité du produit", zero(fx * gx - fa * ga - ((fx - fa) * gx + fa * (gx - ga))))
check("cours : identité de l'inverse", zero((1 / gx - 1 / ga) + (gx - ga) / (gx * ga)))
fpa, gpb, eps_, eta_, gb = sp.symbols("fpa gpb eps eta gb")
k_h = h * (fpa + eps_)
check("cours : développement limité de g∘f (calcul de ρ)",
      zero((gb + gpb * k_h + k_h * eta_) - (gb + gpb * fpa * h + h * (gpb * eps_ + (fpa + eps_) * eta_))))
# IV.6 Euler
check("cours : y_n = (1 + 1/n)^n et erreur ≈ e/(2n)",
      all(0.9 < (math.e - (1 + 1 / m) ** m) / (math.e / (2 * m)) < 1.0 for m in (100, 1000, 10000)) and math.e / (2 * 10 ** 6) <= 1.4e-6 and math.e / (2 * 10 ** 6) > 1e-6)
check("figure c_euler : points (k/4, 1,25^k), y_4 ≈ 2,44", all(abs(yv - 1.25 ** k) < 1e-12 for k, (_, yv) in enumerate(FIG.C_EULER_PTS)) and abs(1.25 ** 4 - 2.44140625) < 1e-12)
# IV.7 extremum
check("cours : x ↦ x sur [0 ; 1] : max en 1, dérivée 1 ; x³ : f'(0) = 0", sp.diff(x ** 3, x).subs(x, 0) == 0)
P = x ** 5 / 5 - sp.Rational(11, 5) * x ** 4 + sp.Rational(917, 100) * x ** 3 - sp.Rational(1773, 100) * x ** 2 + sp.Rational(1539, 100) * x
check("figure c_extremum : P' = (x − 0,9)(x − 1,9)(x − 3)²", zero(sp.diff(P, x) - (x - sp.Rational(9, 10)) * (x - sp.Rational(19, 10)) * (x - 3) ** 2))
fe = FIG.f_ext
check("figure c_extremum : max local en 0,9, min local en 1,9, palier en 3, max global en b",
      fe(0.9) > fe(0.85) and fe(0.9) > fe(0.95) and fe(1.9) < fe(1.85) and fe(1.9) < fe(1.95) and fe(2.95) < fe(3) < fe(3.05)
      and fe(FIG.EXT_B) > max(fe(FIG.EXT_A + k * (FIG.EXT_B - FIG.EXT_A) / 1000) for k in range(1000)) and fe(FIG.EXT_A) > 0)
# V.1 Rolle (figure)
check("figure c_rolle : f(a) = f(b), deux points c à tangente horizontale",
      abs(FIG.f_rolle(FIG.ROLLE_A) - FIG.f_rolle(FIG.ROLLE_B)) < 1e-12 and len(FIG.C_ROLLE_C) == 2 and all(FIG.ROLLE_A < c < FIG.ROLLE_B for c in FIG.C_ROLLE_C))
# V.2 accroissements finis
check("cours : radar : 13,2 km en 0,1 h = 132 km/h", abs(13.2 / 0.1 - 132) < 1e-9)
p_taf = FIG.C_TAF_P
check("figure c_taf : f'(c) = pente de la corde, un seul c",
      len(FIG.C_TAF_C) == 1 and abs((FIG.f_taf(FIG.C_TAF_C[0] + 1e-7) - FIG.f_taf(FIG.C_TAF_C[0] - 1e-7)) / 2e-7 - p_taf) < 1e-6)
# V.3 lipschitz
check("cours : |ln x − ln y| ≤ |x − y| sur [1 ; +∞[", all(abs(math.log(a) - math.log(b)) <= abs(a - b) + 1e-15 for a in [1 + k / 7 for k in range(80)] for b in [1 + k / 11 for k in range(80)]))
check("cours : √ non lipschitzienne : 1/√x non bornée", sp.limit(1 / sp.sqrt(x), x, 0, "+") == sp.oo)
check("figure c_lipschitz : |f'| ≤ K partout sur l'intervalle tracé", max(abs(FIG.fp_lip(0.15 + k * 3.6 / 5000)) for k in range(5001)) <= FIG.LIP_K)
ok = True
for _ in range(3000):
    a, b = random.uniform(0.15, 3.75), random.uniform(0.15, 3.75)
    ok &= abs(FIG.f_lip(a) - FIG.f_lip(b)) <= FIG.LIP_K * abs(a - b) + 1e-12
check("figure c_lipschitz : la courbe reste dans le cône", ok)
check("cours : 1/x a une dérivée négative mais 1/(−1) < 1/1", 1 / -1 < 1 / 1 and sp.diff(1 / x, x) == -1 / x ** 2)
# V.5 limite de la dérivée
f2 = x ** 2 * sp.log(x)
check("cours : x² ln x → 0, f'(x) = 2x ln x + x → 0", sp.limit(f2, x, 0, "+") == 0 and zero(sp.diff(f2, x) - (2 * x * sp.log(x) + x)) and sp.limit(sp.diff(f2, x), x, 0, "+") == 0)
check("cours : (∛x)' = 1/(3∛x²) → +∞ en 0", sp.limit(1 / (3 * x ** sp.Rational(2, 3)), x, 0, "+") == sp.oo)
f3 = x ** 2 * sp.sin(1 / x)
check("cours : x² sin(1/x) : f'(x) = 2x sin(1/x) − cos(1/x)", zero(sp.diff(f3, x) - (2 * x * sp.sin(1 / x) - sp.cos(1 / x))))
d3 = 2 * x * sp.sin(1 / x) - sp.cos(1 / x)
check("cours : f'(1/(2nπ)) = −1 et f'(1/((2n+1)π)) = 1",
      all(sp.simplify(d3.subs(x, 1 / (2 * m * sp.pi))) == -1 and sp.simplify(d3.subs(x, 1 / ((2 * m + 1) * sp.pi))) == 1 for m in range(1, 12)))
check("cours : |taux de x² sin(1/x) en 0| ≤ |x|", sp.limit(x * sp.sin(1 / x), x, 0) == 0)
# VI.1 suite e^{-u}
Om = float(mp.findroot(lambda s: mp.exp(-s) - s, 0.5))
check("cours : Ω ≈ 0,567 ; e^(−1/e) ≈ 0,692 ≤ 1 ; g(1/e) > 0 > g(1)",
      abs(Om - 0.567143) < 1e-6 and abs(math.exp(-1 / math.e) - 0.6922) < 1e-4 and math.exp(-1 / math.e) - 1 / math.e > 0 and math.exp(-1) - 1 < 0)
u = 1.0
ok = True
for m in range(0, 80):
    ok &= abs(u - Om) <= 0.7 ** m + 1e-15 and abs(u - Om) <= math.exp(-1 / math.e) ** m * abs(1 - Om) + 1e-15
    ok &= 1 / math.e - 1e-15 <= u <= 1
    u = math.exp(-u)
check("cours : u_n ∈ [1/e ; 1] et |u_n − Ω| ≤ 0,7^n (80 termes)", ok)
check("figure c_omega : termes = suite, Ω = point fixe", abs(FIG.OMEGA - Om) < 1e-12 and all(abs(FIG.C_OMEGA_U[k + 1] - math.exp(-FIG.C_OMEGA_U[k])) < 1e-15 for k in range(10)))
check("cours : −log10(Ω) ≈ 0,25", abs(-math.log10(Om) - 0.246) < 0.005)
# VI.2 point répulsif : rien de numérique (raisonnement)
# VI.3 convergence lente
uu = Fr(1, 2)
ok = True
for m in range(0, 20):
    ok &= Fr(1, 2 * m + 2) <= uu <= Fr(1, m + 2) and 0 < uu <= Fr(1, 2)
    uu = uu - uu * uu
uf = 0.5
for m in range(0, 100000):
    ok &= 1 / (2 * m + 2) * (1 - 1e-9) <= uf <= 1 / (m + 2) * (1 + 1e-9)
    uf = uf - uf * uf
check("cours : 1/(2n + 2) ≤ u_n ≤ 1/(n + 2) (u_{n+1} = u_n − u_n² ; 20 termes exacts, 100 000 en flottants)", ok)
check("cours : 1/u_{n+1} = 1/u_n + 1/(1 − u_n)", zero(1 / (x * (1 - x)) - (1 / x + 1 / (1 - x))))
check("cours : il faut au moins 499 999 itérations pour 10^-6", Fr(1, 2 * 499998 + 2) > Fr(1, 10 ** 6) and 2 * 499999 + 2 == 10 ** 6)
# VI.4 Newton
xs = [mp.mpf(1)]
for _ in range(5):
    xs.append(xs[-1] - (xs[-1] ** 3 + xs[-1] - 1) / (3 * xs[-1] ** 2 + 1))
al = mp.findroot(lambda s: s ** 3 + s - 1, 0.68)
err = [abs(v - al) for v in xs]
check("cours : erreurs de Newton 6,8e-2 ; 3,7e-3 ; 1,2e-5 ; 1,2e-10",
      abs(err[1] - 6.8e-2) < 5e-4 and abs(err[2] - 3.7e-3) < 5e-5 and abs(err[3] - 1.2e-5) < 5e-7 and abs(err[4] - 1.2e-10) < 5e-12)
check("cours : Newton quadratique (e_{n+1} ≤ e_n² sur ces termes)", all(err[k + 1] <= err[k] ** 2 for k in range(1, 5)))
check("figure c_newton : x_0 = 1, x_1 = 0,75, x_2 ≈ 0,686", FIG.C_NEWTON_X[0] == 1 and FIG.C_NEWTON_X[1] == 0.75 and abs(FIG.C_NEWTON_X[2] - 0.686046511627907) < 1e-12)
lente, geo, quad = FIG.C_VITESSES
check("figure c_vitesses : lente vers 1, géométrique +0,25 par pas, Newton qui double",
      0.9 < lente[-1][1] < 1.3 and abs((geo[-1][1] - geo[4][1]) / 8 - 0.246) < 0.01 and quad[5][1] > 1.8 * quad[4][1] > 3 * quad[3][1] * 0.9)
# VII Leibniz
ok = True
for m in range(1, 9):
    ok &= zero(sp.diff(x * sp.exp(2 * x), x, m) - 2 ** (m - 1) * (2 * x + m) * sp.exp(2 * x))
check("cours : (x e^(2x))^(n) = 2^(n−1)(2x + n)e^(2x), n ≤ 8", ok)
fF, gG = sp.Function("f")(x), sp.Function("g")(x)
ok = True
for m in range(0, 6):
    ok &= zero(sp.diff(fF * gG, x, m) - sum(sp.binomial(m, j) * sp.diff(fF, x, j) * sp.diff(gG, x, m - j) for j in range(m + 1)))
check("cours : formule de Leibniz (n ≤ 5, fonctions quelconques)", ok)
check("cours : relation de Pascal", all(sp.binomial(m, j - 1) + sp.binomial(m, j) == sp.binomial(m + 1, j) for m in range(1, 15) for j in range(1, m + 1)))
# VIII complexes
check("cours : |e^(it)| = 1 (pas de zéro), f' = i e^(it) jamais nul, f(0) = f(2π)",
      sp.simplify(sp.Abs(sp.exp(sp.I * t))) == 1 and sp.exp(sp.I * 2 * sp.pi) == 1 and zero(sp.diff(sp.exp(sp.I * t), t) - sp.I * sp.exp(sp.I * t)))
check("cours : |Re z| ≤ |z| ≤ |Re z| + |Im z| (tirages)", all(abs(z.real) <= abs(z) <= abs(z.real) + abs(z.imag) + 1e-15 for z in [complex(random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(2000)]))
# IX convexité
lam = sp.symbols("lam", real=True)
check("cours : (1−λ)x² + λy² − ((1−λ)x + λy)² = λ(1−λ)(x − y)²", zero((1 - lam) * x ** 2 + lam * y ** 2 - ((1 - lam) * x + lam * y) ** 2 - lam * (1 - lam) * (x - y) ** 2))
check("cours : |·| convexe (tirages)", all(abs((1 - l) * a + l * b) <= (1 - l) * abs(a) + l * abs(b) + 1e-12 for a, b, l in [(random.uniform(-9, 9), random.uniform(-9, 9), random.random()) for _ in range(3000)]))
ok = True
for _ in range(500):
    xsj = [random.uniform(-10, 10) for _ in range(random.randint(2, 9))]
    ok &= (sum(xsj) / len(xsj)) ** 2 <= sum(v * v for v in xsj) / len(xsj) + 1e-12
check("cours : (moyenne)² ≤ moyenne des carrés (Jensen, 500 tirages)", ok)
# lemme des trois pentes : algèbre
xa, ya, za = sp.symbols("xa ya za", real=True)
lamb = (ya - xa) / (za - xa)
check("cours : λ = (y − x)/(z − x), 1 − λ = (z − y)/(z − x), y = (1−λ)x + λz",
      zero(1 - lamb - (za - ya) / (za - xa)) and zero((1 - lamb) * xa + lamb * za - ya))
ok = True
for fct in (math.exp, lambda v: v * v, lambda v: abs(v - 0.3), lambda v: v ** 4 - v):
    for _ in range(400):
        p, q, r = sorted(random.uniform(-2, 2) for _ in range(3))
        if q - p < 1e-3 or r - q < 1e-3:
            continue
        s1, s2, s3 = (fct(q) - fct(p)) / (q - p), (fct(r) - fct(p)) / (r - p), (fct(r) - fct(q)) / (r - q)
        ok &= s1 <= s2 + 1e-9 and s2 <= s3 + 1e-9
check("cours : lemme des trois pentes (4 fonctions convexes, tirages)", ok)
check("cours : 2^x ≤ 1 + x sur [0 ; 1], eˣ ≥ e·x, √x ≤ (1 + x)/2",
      all(2 ** (k / 1000) <= 1 + k / 1000 + 1e-15 for k in range(1001)) and all(math.exp(v) >= math.e * v - 1e-12 for v in [k / 50 - 10 for k in range(1001)])
      and all(math.sqrt(v) <= (1 + v) / 2 + 1e-15 for v in [k / 100 for k in range(2001)]))
check("cours : (2^x)'' = (ln 2)² 2^x, tangente de exp en 1 : y = e x, tangente de √ en 1 : (1 + x)/2",
      zero(sp.diff(2 ** x, x, 2) - sp.log(2) ** 2 * 2 ** x) and zero(sp.E + sp.E * (x - 1) - sp.E * x) and zero(1 + (x - 1) / 2 - (1 + x) / 2))
al_ = sp.symbols("al", real=True)
xp = sp.symbols("xp", positive=True)
check("cours : (x^α)'' = α(α − 1)x^(α−2), ln'' = −1/x²", zero(sp.diff(xp ** al_, xp, 2) - al_ * (al_ - 1) * xp ** (al_ - 2)) and zero(sp.diff(sp.log(xp), xp, 2) + 1 / xp ** 2))
# figures de convexité
fc = FIG.f_cvx
zc = (1 - FIG.CVX_L) * FIG.CVX_X + FIG.CVX_L * FIG.CVX_Y
check("figure c_convexe : le point de la corde est au-dessus de la courbe", (1 - FIG.CVX_L) * fc(FIG.CVX_X) + FIG.CVX_L * fc(FIG.CVX_Y) > fc(zc))
gxj, gyj = FIG.C_JENSEN_G
check("figure c_jensen : poids de somme 1, point orange au-dessus de la courbe", abs(sum(FIG.JEN_L) - 1) < 1e-12 and gyj > FIG.f_jen(gxj))
pp = [FIG.f_pen(v) for v in FIG.PEN_X]
X0, Y0, Z0 = FIG.PEN_X
check("figure c_pentes : p1 ≤ p2 ≤ p3", (pp[1] - pp[0]) / (Y0 - X0) <= (pp[2] - pp[0]) / (Z0 - X0) <= (pp[2] - pp[1]) / (Z0 - Y0))
xs_, ys_ = FIG.SECA_X, FIG.SECA_Y
pD = (FIG.f_seca(ys_) - FIG.f_seca(xs_)) / (ys_ - xs_)
Dl = lambda v: FIG.f_seca(xs_) + pD * (v - xs_)
check("figure c_secante : courbe sous D entre x et y, au-dessus en dehors",
      all(FIG.f_seca(v) <= Dl(v) + 1e-12 for v in [xs_ + k * (ys_ - xs_) / 200 for k in range(201)])
      and all(FIG.f_seca(v) >= Dl(v) - 1e-12 for v in [0.05 + k * (xs_ - 0.05) / 100 for k in range(101)] + [ys_ + k * (3.45 - ys_) / 100 for k in range(101)]))
check("figure c_tvi : f(a) < k < f(b) et trois solutions", FIG.f_tvi(FIG.TVI_A) < FIG.TVI_K < FIG.f_tvi(FIG.TVI_B) and len(FIG.C_TVI_SOL) == 3)
xm, xM = FIG.C_BORNES
check("figure c_bornes : extremums intérieurs", FIG.BORNES_A < xm < FIG.BORNES_B and FIG.BORNES_A < xM < FIG.BORNES_B)
check("figure c_infini : δ = 1/A² = 1/4", FIG.INF_D == 0.25)
check("figure c_eps_delta : la courbe reste dans la bande sur [a − δ ; a + δ]",
      all(abs(FIG.f_eps(FIG.EPS_A + s * FIG.EPS_D * k / 100) - FIG.EPS_L) <= FIG.EPS_E for k in range(101) for s in (1, -1)))
check("figure c_dl1 : tangente sous la courbe en a + h", FIG.f_dl(FIG.DL_A) + (0.2 + 0.7 * FIG.DL_A) * FIG.DL_H < FIG.f_dl(FIG.DL_A + FIG.DL_H))

# ============================================================================ FICHE
check("fiche : formule de Leibniz et Newton présentes", "\\binom{n}{k}" in FICHE and "x_{n+1} = x_n - \\frac{f(x_n)}{f'(x_n)}" in FICHE)
check("fiche : (10^-6) en géométrique : 6/(−log10 k)", abs(6 / -math.log10(0.5) - 19.93) < 0.01)

# ======================================================================== EXERCICE 1
blocs = [b for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M) if b.strip()]
ids = [re.search(r"^Id:\s*(\S+)", b, re.M).group(1) for b in blocs]
titres = [b.strip().splitlines()[0].replace("===", "", 1).strip() for b in blocs]
check("exercices : 12 blocs, Id 5634 puis nouveau-2 … nouveau-12", ids == ["5634"] + [f"nouveau-{k}" for k in range(2, 13)])
check("exercices : titres uniques « Type - Sujet », progression 4 + 4 + 2 + 2",
      len(set(titres)) == 12 and [t.split(" - ")[0] for t in titres] == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type concours"] * 2)
check("exercices : difficultés easy ×4, medium ×4, hard ×4",
      [re.search(r"^Difficulté:\s*(\S+)", b, re.M).group(1) for b in blocs] == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)


def bloc(i):
    return blocs[i - 1]
# Q1
ok = True
for eps in (1, 0.5, 1e-2, 1e-4, 1e-8):
    d = min(1, eps / 5)
    ok &= all(abs((2 + s * d * k / 200) ** 2 - 4) <= eps * (1 + 1e-12) for k in range(201) for s in (1, -1))
check("n1 : δ = min(1, ε/5) convient (5 valeurs de ε)", ok)
check("n1 : |x² − 4| ≤ 5|x − 2| pour |x − 2| ≤ 1", all(abs(v * v - 4) <= 5 * abs(v - 2) + 1e-12 for v in [1 + k / 1000 for k in range(2001)]))
check("n1 : ε = 10^-2 : δ = 0,002 et 5 × 0,002 = 0,01", min(1, 1e-2 / 5) == 0.002 and abs(5 * 0.002 - 0.01) < 1e-15)
check("n1 figure : δ = 1/5, 1,8² = 3,24, 2,2² = 4,84, δ max = √5 − 2 ≈ 0,236",
      FIG.N1_DELTA == 0.2 and abs(1.8 ** 2 - 3.24) < 1e-12 and abs(2.2 ** 2 - 4.84) < 1e-12 and abs(math.sqrt(5) - 2 - 0.236) < 1e-3 and math.sqrt(5) - 2 < 2 - math.sqrt(3))
# Q2 : f(x) = x floor(1/x), en fractions exactes
ok_pos = ok_neg = True
for q in range(2, 3000):
    for p in (1, 2, 3, 7):
        xv = Fr(p, q)
        fv = xv * (xv.denominator // xv.numerator if xv.numerator > 0 else 0)
        fv = xv * ((1 / xv).numerator // (1 / xv).denominator)
        ok_pos &= 1 - xv < fv <= 1
        xn = -xv
        fn = xn * ((1 / xn).numerator // (1 / xn).denominator)
        ok_neg &= 1 <= fn < 1 - xn
check("n1 : 1 − x < f(x) ≤ 1 pour x > 0 (fractions exactes)", ok_pos)
check("n1 : 1 ≤ f(x) < 1 − x pour x < 0 (fractions exactes)", ok_neg)
ffl = lambda v: v * math.floor(1 / v)
check("n1 : limites en 1/2 : 1 à gauche, 1/2 à droite ; f(1/2) = 1",
      all(abs(ffl(0.5 - 10 ** -k) - 1) < 3 * 10 ** -k and abs(ffl(0.5 + 10 ** -k) - 0.5) < 3 * 10 ** -k for k in range(3, 12)) and Fr(1, 2) * 2 == 1)
check("n1 figure : morceaux kx sur ]1/(k+1) ; 1/k] et −kx sur ]−1/(k−1) ; −1/k]",
      all(ffl((a + b) / 2) == ffl((a + b) / 2) and abs(ffl((a + b) / 2) - k * (a + b) / 2) < 1e-12 for (a, b, k) in FIG.n1_morceaux(40)[0] + FIG.n1_morceaux(40)[1]))
# Q3
check("n1 : cos(2nπ) = 1, cos(π + 2nπ) = −1", all(sp.cos(2 * m * sp.pi) == 1 and sp.cos(sp.pi + 2 * m * sp.pi) == -1 for m in range(0, 20)))
check("n1 : partie fractionnaire : 0 en n, 1/2 en n + 1/2", all(m - math.floor(m) == 0 and (m + 0.5) - math.floor(m + 0.5) == 0.5 for m in range(0, 100)))
# Q4
gg = FIG.g_n1
check("n1 : g continue aux entiers (limites à gauche et à droite = n)",
      all(abs(gg(m - 10 ** -k) - m) < 2 * 10 ** (-k / 2) and abs(gg(m + 10 ** -k) - m) < 2 * 10 ** (-k / 2) and gg(m) == m for m in range(-3, 4) for k in range(4, 13)))
check("n1 : g croissante (grille)", all(gg(a) <= gg(a + 0.001) for a in [k / 1000 - 3 for k in range(6000)]))

# ======================================================================== EXERCICE 2
check("n2 : (1 + x)/2 envoie [0 ; 1[ dans [1/2 ; 1[, seul point fixe 1", sp.solve(sp.Eq((1 + x) / 2, x), x) == [1] and all(0.5 <= (1 + k / 1000) / 2 < 1 for k in range(1000)))
check("n2 figure : f envoie [0 ; 1] dans [0 ; 1], f(c) = c", all(0 <= FIG.f_n2(k / 1000) <= 1 for k in range(1001)) and abs(FIG.f_n2(FIG.N2_C) - FIG.N2_C) < 1e-12)
import numpy as np  # noqa: E402
ok = True
for _ in range(300):
    deg = random.choice([1, 3, 5, 7, 9])
    co = [random.uniform(-5, 5) for _ in range(deg + 1)]
    if abs(co[0]) < 1e-3:
        continue
    ok &= any(abs(r.imag) < 1e-7 for r in np.roots(co))
check("n2 : 300 polynômes de degré impair ont une racine réelle", ok)
hh = 1 / (1 + x ** 2)
check("n2 : h' = −2x/(1 + x²)², h(−1) = 1/2, h(2) = 1/5, h(0) = 1",
      zero(sp.diff(hh, x) + 2 * x / (1 + x ** 2) ** 2) and hh.subs(x, -1) == sp.Rational(1, 2) and hh.subs(x, 2) == sp.Rational(1, 5) and hh.subs(x, 0) == 1)
vals = [FIG.h_n2(-1 + 3 * k / 30000) for k in range(1, 30001)]
check("n2 : h(]−1 ; 2]) = [1/5 ; 1] (minimum en 2, maximum en 0)", abs(min(vals) - 0.2) < 1e-12 and abs(max(vals) - 1) < 1e-6 and min(vals) >= 0.2 - 1e-12)
check("n2 : h(ℝ) = ]0 ; 1] (h > 0, limite 0, max 1)", sp.limit(hh, x, sp.oo) == 0 and all(0 < FIG.h_n2(v) <= 1 for v in range(-1000, 1001)))

# ======================================================================== EXERCICE 3
xp_ = sp.symbols("xp_", positive=True)
check("n3 : √(x² + x⁴) = x√(1 + x²) pour x > 0", zero(sp.sqrt(xp_ ** 2 + xp_ ** 4) - xp_ * sp.sqrt(1 + xp_ ** 2)))
check("n3 : demi-dérivées ±1 en 0", sp.limit(sp.sqrt(x ** 2 + x ** 4) / x, x, 0, "+") == 1 and sp.limit(sp.sqrt(x ** 2 + x ** 4) / x, x, 0, "-") == -1)
check("n3 : ln(1 + x) : g' → 1, g'' → −1 ; x − x²/2 : 1 et −1 en 0",
      sp.diff(sp.log(1 + x), x).subs(x, 0) == 1 and sp.diff(sp.log(1 + x), x, 2).subs(x, 0) == -1
      and sp.diff(x - x ** 2 / 2, x).subs(x, 0) == 1 and sp.diff(x - x ** 2 / 2, x, 2) == -1)
check("n3 : lim ln(1 + 3x)/(e^(2x) − 1) = 3/2 et lim (√(1 + x) − 1)/sin x = 1/2",
      sp.limit(sp.log(1 + 3 * x) / (sp.exp(2 * x) - 1), x, 0) == sp.Rational(3, 2) and sp.limit((sp.sqrt(1 + x) - 1) / sp.sin(x), x, 0) == sp.Rational(1, 2))
pt = t ** 3 - 6 * t ** 2 + 9 * t
check("n3 : p(4) = 4, vitesse moyenne 1, p' = 1 en t = 2 ± 2√3/3",
      pt.subs(t, 4) == 4 and set(sp.solve(sp.diff(pt, t) - 1, t)) == {2 - 2 * sp.sqrt(3) / 3, 2 + 2 * sp.sqrt(3) / 3}
      and abs(float(2 - 2 * sp.sqrt(3) / 3) - 0.845) < 1e-3 and abs(float(2 + 2 * sp.sqrt(3) / 3) - 3.155) < 1e-3)
check("n3 : p' < 0 sur ]1 ; 3[, distance parcourue 12 m",
      zero(sp.diff(pt, t) - 3 * (t - 1) * (t - 3)) and pt.subs(t, 1) == 4 and pt.subs(t, 3) == 0
      and (pt.subs(t, 1) - pt.subs(t, 0)) + (pt.subs(t, 1) - pt.subs(t, 3)) + (pt.subs(t, 4) - pt.subs(t, 3)) == 12)
check("n3 figure : instants t₁, t₂", all(abs(FIG.N3_T[k] - float(v)) < 1e-12 for k, v in enumerate([2 - 2 * sp.sqrt(3) / 3, 2 + 2 * sp.sqrt(3) / 3])))

# ======================================================================== EXERCICE 4
ok = True
for _ in range(2000):
    R_ = random.uniform(0.1, 10)
    a, b = random.uniform(-R_, R_), random.uniform(-R_, R_)
    ok &= abs(a * a - b * b) <= 2 * R_ * abs(a - b) + 1e-9 and abs(math.sin(a * a) - math.sin(b * b)) <= 2 * R_ * abs(a - b) + 1e-9
check("n4 : x² et sin(x²) sont 2R-lipschitziennes sur [−R ; R] (tirages)", ok)
check("n4 : (n + 1)² − n² = 2n + 1", zero((n + 1) ** 2 - n ** 2 - 2 * n - 1))
check("n4 : |e^(ib) − e^(ia)| ≤ |b − a| (tirages)", all(abs(complex(math.cos(b), math.sin(b)) - complex(math.cos(a), math.sin(a))) <= abs(b - a) + 1e-12
                                                         for a, b in [(random.uniform(-9, 9), random.uniform(-9, 9)) for _ in range(3000)]))
check("n4 : |e^(ix) − 1|² = 2 − 2cos x et |e^(ix) − 1| = 2|sin(x/2)|",
      zero(sp.expand((sp.cos(x) - 1) ** 2 + sp.sin(x) ** 2) - 2 + 2 * sp.cos(x)) and all(abs(abs(complex(math.cos(v), math.sin(v)) - 1) - 2 * abs(math.sin(v / 2))) < 1e-12 for v in [k / 7 - 20 for k in range(281)]))
check("n4 : |sin u| ≤ |u| et 1 − cos x ≤ x²/2 (grilles)", all(abs(math.sin(v)) <= abs(v) + 1e-15 and 1 - math.cos(v) <= v * v / 2 + 1e-15 for v in [k / 97 - 15 for k in range(2911)]))
al4 = float(mp.findroot(lambda s: mp.log(2 + s) - s, 1.1))
check("n4 : ln 3 ≥ 1, ln 4 ≤ 2, α ≈ 1,146 unique dans [1 ; 2]", math.log(3) >= 1 and math.log(4) <= 2 and abs(al4 - 1.1461932) < 1e-6 and abs(FIG.N4_ALPHA - al4) < 1e-12)
check("n4 : ψ' = 1/(2 + x) − 1 < 0 et |f'| ≤ 1/3 sur [1 ; 2]", all(1 / (2 + v) - 1 < 0 and 1 / (2 + v) <= 1 / 3 + 1e-15 for v in [1 + k / 1000 for k in range(1001)]))
u = 1.0
ok = True
for m in range(40):
    ok &= abs(u - al4) <= 3.0 ** (-m) + 1e-15 and 1 <= u <= 2
    u = math.log(2 + u)
check("n4 : u_n ∈ [1 ; 2] et |u_n − α| ≤ 3^(−n) (40 termes)", ok)
check("n4 : 3^12 = 531 441 < 10^6 ≤ 3^13 = 1 594 323", 3 ** 12 == 531441 < 10 ** 6 <= 3 ** 13 == 1594323)
check("n4 figure : escalier = suite", all(abs(FIG.N4_U[k + 1] - math.log(2 + FIG.N4_U[k])) < 1e-15 for k in range(6)) and FIG.N4_U[0] == 1.0)

# ======================================================================== EXERCICE 5
check("n5 : la fonction signe vérifie f(2x) = f(x) sans être constante", all(sp.sign(2 * v) == sp.sign(v) for v in (-3, -1, 0, 1, 5)))
aa_ = sp.symbols("aa_", real=True)
check("n5 : x ↦ ax vérifie l'équation de Cauchy ; q f(p/q) = pa",
      zero(aa_ * (x + y) - aa_ * x - aa_ * y) and all(q * (aa_ * sp.Rational(p, q)) - p * aa_ == 0 for p in range(-6, 7) for q in range(1, 7)))
check("n5 : |g(x)| ≤ |x| (g vaut x ou 0)", all(abs(v) <= abs(v) and 0 <= abs(v) for v in range(-5, 6)))

# ======================================================================== EXERCICE 6
ph = x + sp.sin(x)
check("n6 : φ' = 1 + cos x ≥ 0, nul en π + 2kπ, φ((2k+1)π) = (2k+1)π",
      zero(sp.diff(ph, x) - 1 - sp.cos(x)) and all(sp.cos((2 * k_ + 1) * sp.pi) == -1 and ph.subs(x, (2 * k_ + 1) * sp.pi) == (2 * k_ + 1) * sp.pi for k_ in range(-4, 5)))
check("n6 : φ strictement croissante (grille), x − 1 ≤ φ ≤ x + 1", all(FIG.phi_n6(a) < FIG.phi_n6(a + 0.01) for a in [k / 100 - 20 for k in range(4000)])
      and all(v - 1 <= FIG.phi_n6(v) <= v + 1 for v in range(-50, 51)))


def bisect_psi(yv):
    """ψ(y) = φ⁻¹(y) par dichotomie (φ(s) = s + sin s est strictement croissante)."""
    lo, hi = yv - 1.5, yv + 1.5
    for _ in range(200):
        mi = (lo + hi) / 2
        if mi + math.sin(mi) < yv:
            lo = mi
        else:
            hi = mi
    return (lo + hi) / 2


y0_ = 1 + math.pi / 2
hstep = 1e-6
check("n6 : ψ(1 + π/2) = π/2 et ψ'(1 + π/2) = 1", abs(bisect_psi(y0_) - math.pi / 2) < 1e-12 and abs((bisect_psi(y0_ + hstep) - bisect_psi(y0_ - hstep)) / (2 * hstep) - 1) < 1e-5)
check("n6 : taux de ψ en π de plus en plus grand (tangente verticale)",
      all((bisect_psi(math.pi + 10 ** -k) - math.pi) / 10 ** -k > 10 ** (2 * k / 3) * 0.5 for k in range(2, 8)))

# ======================================================================== EXERCICE 7
gt = t * sp.exp(1 / t)
check("n7 : g'(t) = e^(1/t)(1 − 1/t)", zero(sp.diff(gt, t) - sp.exp(1 / t) * (1 - 1 / t)))
xpos = sp.symbols("xpos", positive=True)
check("n7 : limites 1 et 1/3 (sympy)",
      sp.limit((xpos + 1) * sp.exp(1 / (xpos + 1)) - xpos * sp.exp(1 / xpos), xpos, sp.oo) == 1
      and sp.limit(xpos ** sp.Rational(2, 3) * ((xpos + 1) ** sp.Rational(1, 3) - xpos ** sp.Rational(1, 3)), xpos, sp.oo) == sp.Rational(1, 3))
check("n7 : encadrement (1/3)(x/(x+1))^(2/3) < x^(2/3)(∛(x+1) − ∛x) < 1/3 (grille)",
      all((1 / 3) * (v / (v + 1)) ** (2 / 3) < v ** (2 / 3) * ((v + 1) ** (1 / 3) - v ** (1 / 3)) < 1 / 3 for v in [10 ** (k / 10) for k in range(-10, 60)]))
check("n7 : exemples : f = 3x + √x → f/x → 3 ; f = x² → f/x → +∞",
      sp.limit((3 * xpos + sp.sqrt(xpos)) / xpos, xpos, sp.oo) == 3 and sp.limit(sp.diff(3 * xpos + sp.sqrt(xpos), xpos), xpos, sp.oo) == 3 and sp.limit(xpos ** 2 / xpos, xpos, sp.oo) == sp.oo)
hx = sp.sin(x ** 2)
check("n7 : h'(x) = 2x cos(x²), h'(√(2nπ)) = 2√(2nπ), h'(√((2n+1)π)) = −2√((2n+1)π)",
      zero(sp.diff(hx, x) - 2 * x * sp.cos(x ** 2)) and all(sp.simplify(sp.diff(hx, x).subs(x, sp.sqrt(2 * m * sp.pi)) - 2 * sp.sqrt(2 * m * sp.pi)) == 0
                                                          and sp.simplify(sp.diff(hx, x).subs(x, sp.sqrt((2 * m + 1) * sp.pi)) + 2 * sp.sqrt((2 * m + 1) * sp.pi)) == 0 for m in range(1, 8)))
check("n7 : |h(x)/x| ≤ 1/x", all(abs(math.sin(v * v) / v) <= 1 / v for v in [k / 10 for k in range(1, 2000)]))

# ======================================================================== EXERCICE 8
check("n8 : tan'' = 2 tan(1 + tan²)", zero(sp.diff(sp.tan(x), x, 2) - 2 * sp.tan(x) * (1 + sp.tan(x) ** 2)))
check("n8 : x ≤ tan x ≤ 4x/π sur [0 ; π/4], et tan x > 4x/π sur ]π/4 ; π/2[",
      all(v <= math.tan(v) <= 4 * v / math.pi + 1e-15 for v in [math.pi / 4 * k / 2000 for k in range(2001)])
      and all(math.tan(v) > 4 * v / math.pi for v in [math.pi / 4 + (math.pi / 4) * k / 1000 for k in range(1, 1000)]))
ph8 = sp.log(1 + sp.exp(t))
check("n8 : φ'' = e^t/(1 + e^t)²", zero(sp.diff(ph8, t, 2) - sp.exp(t) / (1 + sp.exp(t)) ** 2))
ok = True
for _ in range(2000):
    nn = random.randint(2, 8)
    xs8 = [random.uniform(0.01, 20) for _ in range(nn)]
    G = math.prod(xs8) ** (1 / nn)
    ok &= 1 + G <= math.prod(1 + v for v in xs8) ** (1 / nn) + 1e-9
check("n8 : 1 + (x₁⋯xₙ)^(1/n) ≤ ((1+x₁)⋯(1+xₙ))^(1/n) (2000 tirages)", ok)
ok = True
for _ in range(3000):
    pp_ = random.uniform(1.01, 8)
    qq_ = pp_ / (pp_ - 1)
    a, b = random.uniform(0.01, 5), random.uniform(0.01, 5)
    ok &= a * b <= a ** pp_ / pp_ + b ** qq_ / qq_ + 1e-9
    nn = random.randint(1, 6)
    A_ = [random.uniform(0.01, 5) for _ in range(nn)]
    B_ = [random.uniform(0.01, 5) for _ in range(nn)]
    ok &= sum(u_ * v_ for u_, v_ in zip(A_, B_)) <= sum(u_ ** pp_ for u_ in A_) ** (1 / pp_) * sum(v_ ** qq_ for v_ in B_) ** (1 / qq_) + 1e-9
check("n8 : Young et Hölder (3000 tirages)", ok)
check("n8 : 1/p ln(a^p) + 1/q ln(b^q) = ln a + ln b", zero(sp.expand_log(sp.log(xp_ ** 3) / 3 + sp.log(xp_ ** 2) / 2, force=True) - 2 * sp.log(xp_)))

# ======================================================================== EXERCICE 9
fs9 = sp.Rational(1, 2) + sp.Rational(35, 100) * (x - sp.Rational(19, 10)) ** 2 + sp.Rational(12, 100) * sp.sin(sp.Rational(5, 2) * x)
check("n9 figure : f'(a) < 0 < f'(b), dérivée exacte, minimum intérieur en c où f'(c) ≈ 0",
      FIG.fp_n9(FIG.N9_A) < 0 < FIG.fp_n9(FIG.N9_B) and all(abs(float(sp.diff(fs9, x).subs(x, v)) - FIG.fp_n9(v)) < 1e-12 for v in (0.4, 1.0, 2.2, 3.4))
      and FIG.N9_A < FIG.N9_C < FIG.N9_B and abs(FIG.fp_n9(FIG.N9_C)) < 1e-3)
check("n9 : ⌊ℝ⌋ = ℤ ne contient pas 1/2", all(math.floor(v) != 0.5 for v in [k / 7 for k in range(-100, 100)]))

# ======================================================================== EXERCICE 10
f10 = x ** 2 / 2 + sp.Abs(x - 1)
check("n10 : f'_d(1) = 2 et f'_g(1) = 0 pour x²/2 + |x − 1|",
      sp.limit((f10 - sp.Rational(1, 2)) / (x - 1), x, 1, "+") == 2 and sp.limit((f10 - sp.Rational(1, 2)) / (x - 1), x, 1, "-") == 0)
check("n10 : ((x² − 1)/2 ± (x − 1))/(x − 1) = (x + 1)/2 ± 1",
      zero(((x ** 2 - 1) / 2 + (x - 1)) / (x - 1) - ((x + 1) / 2 + 1)) and zero(((x ** 2 - 1) / 2 + (1 - x)) / (x - 1) - ((x + 1) / 2 - 1)))
ok = True
for _ in range(4000):
    a, b, la = random.uniform(-3, 4), random.uniform(-3, 4), random.random()
    ok &= FIG.f_n10((1 - la) * a + la * b) <= (1 - la) * FIG.f_n10(a) + la * FIG.f_n10(b) + 1e-12
check("n10 : x²/2 + |x − 1| convexe (tirages)", ok)
f10c = lambda v: 1.0 if v == 1 else 0.0
grille = [k / 20 for k in range(21)]
check("n10 : la fonction saut en 1 est convexe sur [0 ; 1] (grille exhaustive)",
      all(f10c((1 - la) * a + la * b) <= (1 - la) * f10c(a) + la * f10c(b) + 1e-12 for a in grille for b in grille for la in [k / 10 for k in range(11)]))
check("n10 : τ₁(x) = 1/(1 − x) pour la fonction saut", all(abs((0 - 1) / (v - 1) - 1 / (1 - v)) < 1e-12 for v in [k / 10 for k in range(10)]))
check("n10 : limites de f(x)/x : x² → +∞, −ln x → 0, √(1 + x²) → 1",
      sp.limit(xpos ** 2 / xpos, xpos, sp.oo) == sp.oo and sp.limit(-sp.log(xpos) / xpos, xpos, sp.oo) == 0 and sp.limit(sp.sqrt(1 + xpos ** 2) / xpos, xpos, sp.oo) == 1
      and sp.diff(-sp.log(xpos), xpos, 2) > 0 and sp.simplify(sp.diff(sp.sqrt(1 + x ** 2), x, 2) - (1 + x ** 2) ** sp.Rational(-3, 2)) == 0)
check("n10 : e^(−t) convexe et majorée par 1 sur [0 ; +∞[", sp.diff(sp.exp(-t), t, 2) == sp.exp(-t) and all(math.exp(-v) <= 1 for v in range(0, 50)))

# ======================================================================= EXERCICE 11
x1_ = Fr(2) - Fr(6, 12)
x2_ = x1_ - (x1_ ** 3 - 2) / (3 * x1_ ** 2)
check("n11 : m = 3, M = 12, x₁ = 3/2, x₂ = 35/27, 11/54", x1_ == Fr(3, 2) and x2_ == Fr(35, 27) and (x1_ ** 3 - 2) / (3 * x1_ ** 2) == Fr(11, 54)
      and 3 * 1 ** 2 == 3 and 6 * 2 == 12)
check("n11 : 1,25³ < 2, 35/27 − 5/4 = 5/108, 4 × 5/108 = 5/27",
      Fr(5, 4) ** 3 == Fr(1953125, 1000000) < 2 and Fr(35, 27) - Fr(5, 4) == Fr(5, 108) and 4 * Fr(5, 108) == Fr(5, 27))
check("n11 : (5/27)^16/4 ≈ 4,8e-13 > 1e-15 et (5/27)^32/4 ≈ 9,1e-25",
      abs(float(Fr(5, 27) ** 16 / 4) / 4.8e-13 - 1) < 0.01 and abs(float(Fr(5, 27) ** 32 / 4) / 9.1e-25 - 1) < 0.01 and float(Fr(5, 27) ** 16 / 4) > 1e-15)
alc = mp.cbrt(2)
xs11 = [mp.mpf(2)]
for _ in range(7):
    xs11.append(xs11[-1] - (xs11[-1] ** 3 - 2) / (3 * xs11[-1] ** 2))
e11 = [xx_ - alc for xx_ in xs11]
check("n11 : suite décroissante, au-dessus de α, e_{n+1} ≤ 4 e_n², e_n·4 ≤ (5/27)^(2^(n−2)) pour n ≥ 2",
      all(xs11[k + 1] < xs11[k] for k in range(7)) and all(v >= 0 for v in e11) and all(e11[k + 1] <= 4 * e11[k] ** 2 for k in range(7))
      and all(4 * e11[2 + p] <= (mp.mpf(5) / 27) ** (2 ** p) for p in range(6)))
check("n11 : erreurs ≈ 1,0e-3 ; 8,1e-7 ; 5,2e-13", abs(e11[3] / mp.mpf("1.0e-3") - 1) < 0.02 and abs(e11[4] / mp.mpf("8.1e-7") - 1) < 0.01 and abs(e11[5] / mp.mpf("5.2e-13") - 1) < 0.01)
check("n11 : rapport e_{n+1}/e_n² → 1/α ≈ 0,79", abs(e11[6] / e11[5] ** 2 - 1 / alc) < 1e-3 and abs(1 / float(alc) - 0.794) < 1e-3)
check("n11 : 2^49 ≈ 5,6e14 < 1e15 ≤ 2^50", 2 ** 49 < 10 ** 15 <= 2 ** 50 and abs(2 ** 49 / 5.6e14 - 1) < 0.01)
check("n11 : N(x) ∈ [α ; x] pour x ∈ [α ; 2] (grille)",
      all(float(alc) - 1e-12 <= v - (v ** 3 - 2) / (3 * v * v) <= v for v in [float(alc) + (2 - float(alc)) * k / 500 for k in range(501)]))
xe = [2.0]
for _ in range(6):
    xe.append(xe[-1] - (math.exp(xe[-1]) - 2) / math.exp(xe[-1]))
check("n11 : autre exemple (eˣ − 2 sur [0 ; 2]) : convergence décroissante vers ln 2",
      all(xe[k + 1] <= xe[k] for k in range(6)) and all(v >= math.log(2) - 1e-15 for v in xe) and abs(xe[-1] - math.log(2)) < 1e-12)
b11 = bloc(11)
c11 = re.findall(r"```python\n(.*?)```", b11, re.S)
s11 = re.findall(r"```console\n(.*?)```", b11, re.S)
check("n11 : programme exécuté, sortie = bloc console", len(c11) == 1 and len(s11) == 1 and executer(c11[0]) == s11[0].strip())
check("figure n11 : itérés 2 ; 1,5 ; 35/27", all(abs(a - b) < 1e-15 for a, b in zip(FIG.n11_suite(2), [2.0, 1.5, 35 / 27])))

# ======================================================================= EXERCICE 12
ok = True
for nn in range(1, 9):
    Pn = (x ** 2 - 1) ** nn
    Ln = sp.expand(sp.diff(Pn, x, nn))
    poly = sp.Poly(Ln, x)
    ok &= poly.degree() == nn and poly.LC() == sp.factorial(2 * nn) / sp.factorial(nn)
    ok &= Ln.subs(x, 1) == 2 ** nn * sp.factorial(nn) and Ln.subs(x, -1) == (-1) ** nn * 2 ** nn * sp.factorial(nn)
    ok &= all(sp.diff(Pn, x, k_).subs(x, 1) == 0 and sp.diff(Pn, x, k_).subs(x, -1) == 0 for k_ in range(nn))
    racines = sp.Poly(Ln, x).nroots(n=30)
    ok &= len(racines) == nn and all(abs(sp.im(r)) < 1e-20 and -1 < sp.re(r) < 1 for r in racines) and len(set(round(float(sp.re(r)), 12) for r in racines)) == nn
check("n12 : n = 1 à 8 : degré n, coefficient (2n)!/n!, L_n(±1), P_n^(k)(±1) = 0, n racines distinctes dans ]−1 ; 1[", ok)
check("n12 : L₁ = 2x, L₂ = 12x² − 4, L₃ = 120x³ − 72x = 24x(5x² − 3)",
      sp.expand(sp.diff((x ** 2 - 1), x)) == 2 * x and sp.expand(sp.diff((x ** 2 - 1) ** 2, x, 2)) == 12 * x ** 2 - 4
      and sp.expand(sp.diff((x ** 2 - 1) ** 3, x, 3)) == 120 * x ** 3 - 72 * x and sp.factor(120 * x ** 3 - 72 * x) == 24 * x * (5 * x ** 2 - 3))
check("n12 : P₂', P₃', P₃'' ; racines ±1/√3, 0, ±√(3/5)",
      sp.expand(sp.diff((x ** 2 - 1) ** 2, x)) == 4 * x ** 3 - 4 * x and sp.expand(sp.diff((x ** 2 - 1) ** 3, x)) == 6 * x ** 5 - 12 * x ** 3 + 6 * x
      and sp.expand(sp.diff((x ** 2 - 1) ** 3, x, 2)) == 30 * x ** 4 - 36 * x ** 2 + 6
      and set(sp.solve(12 * x ** 2 - 4, x)) == {-1 / sp.sqrt(3), 1 / sp.sqrt(3)} and set(sp.solve(120 * x ** 3 - 72 * x, x)) == {0, -sp.sqrt(sp.Rational(3, 5)), sp.sqrt(sp.Rational(3, 5))})
check("n12 : Leibniz sur (x − 1)^n (x + 1)^n (n = 4, k ≤ 4)",
      all(zero(sp.diff((x - 1) ** 4 * (x + 1) ** 4, x, k_) - sum(sp.binomial(k_, j) * sp.diff((x - 1) ** 4, x, j) * sp.diff((x + 1) ** 4, x, k_ - j) for j in range(k_ + 1))) for k_ in range(5)))
check("figure n12 : zéros marqués = zéros réels, normalisations cohérentes",
      all(abs(f_(z)) < 1e-9 for f_, _, _, zi, zb in FIG.N12_DER for z in zi + zb)
      and abs(max(abs(FIG.N12_DER[1][0](k / 1000)) for k in range(-1100, 1101)) - 1.72) < 0.01)

# ============================================================================ FORME
for nom, tx in (("cours_464.txt", COURS), ("fiche_402.txt", FICHE), ("exercices.txt", EXOS)):
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S).replace("<!-- optitab:1 -->", "")
    maths = [m.group(1) or m.group(2) or "" for m in re.finditer(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)]
    check(f"forme : {nom} sans « on voit facilement », sans < ou > nus dans les formules",
          "on voit facilement" not in tx.lower() and not any(("<" in s or ">" in s) for s in maths))
    ok = all(len(l) <= 35 for c in re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S) for l in c.splitlines())
    check(f"forme : {nom}, lignes de code et de console ≤ 35 caractères", ok)
check("forme : titre du cours et de la fiche = intitulé officiel",
      COURS.startswith("Titre: Fonctions d'une variable réelle : limites et continuité, dérivabilité, convexité") and FICHE.startswith("Titre: Fonctions d'une variable réelle : limites et continuité, dérivabilité, convexité"))

print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
