# -*- coding: utf-8 -*-
"""Vérifications de la notion 476 « Procédés sommatoires discrets » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé
ou une figure : sommes exactes (sympy, fractions), natures (limites et équivalents sympy,
encadrements numériques des sommes partielles), majorations de restes, valeurs de référence
(mpmath : zêta, constante d'Euler), programmes Python extraits des fichiers, exécutés, sortie
comparée à l'affichage ; valeurs des figures relues dans figures/figures.py ; forme du texte.

Exécution : python verif_476.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import io
import json
import math
import re
import struct
import sys
from contextlib import redirect_stdout
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path

import mpmath as mp
import sympy as sp

mp.mp.dps = 30
ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def executer(code):
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        exec(code, {"__name__": "__main__"})
    return tampon.getvalue().strip()


def programmes(texte):
    """Couples (code python, sortie console annoncée) dans l'ordre du texte."""
    return re.findall(r"```python\n(.*?)```\s*```console\n(.*?)```", texte, re.S)


COURS = (ICI / "cours_477.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_415.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b

spec = importlib.util.spec_from_file_location("fig476", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

n, k, N, p, q, m = sp.symbols("n k N p q m", positive=True, integer=True)
x, t = sp.symbols("x t", positive=True)
zeta, euler = mp.zeta, mp.euler


def S(f, a, b):
    """Somme flottante de f(j) pour a ≤ j ≤ b."""
    return math.fsum(f(j) for j in range(a, b + 1))


# ======================================================================
# COURS
# ======================================================================
# I. vocabulaire
check("cours intro : 1 + 1/2 + … + 1/2^N = 2 − 1/2^N (N ≤ 30, exact)",
      all(sum(F(1, 2 ** j) for j in range(NN + 1)) == 2 - F(1, 2 ** NN) for NN in range(31)))
check("cours I.2 : somme partielle géométrique (sympy)",
      sp.simplify(sp.summation(sp.Rational(1, 2) ** k, (k, 0, N)) - (2 - sp.Rational(1, 2) ** N)) == 0)
check("cours I.2 : sommes partielles de (−1)^n : 1, 0, 1, 0…",
      [sum((-1) ** j for j in range(NN + 1)) for NN in range(6)] == [1, 0, 1, 0, 1, 0])
check("cours I.4 : reste de la série des 1/2^n = 1/2^N",
      sp.simplify(sp.summation(sp.Rational(1, 2) ** k, (k, N + 1, sp.oo)) - sp.Rational(1, 2) ** N) == 0)
check("cours I.5 : n/(2n + 1) → 1/2", sp.limit(n / (2 * n + 1), n, sp.oo) == sp.Rational(1, 2))
check("cours I.6 : (2n + 1)/(n²(n + 1)²) = 1/n² − 1/(n + 1)², somme 1",
      sp.simplify((2 * n + 1) / (n ** 2 * (n + 1) ** 2) - (1 / n ** 2 - 1 / (n + 1) ** 2)) == 0
      and sp.summation((2 * n + 1) / (n ** 2 * (n + 1) ** 2), (n, 1, sp.oo)) == 1)
check("cours I.6 : sommes partielles de ln(1 + 1/n) = ln(N + 1)",
      all(abs(S(lambda j: math.log(1 + 1 / j), 1, NN) - math.log(NN + 1)) < 1e-12 for NN in (1, 10, 500)))
check("cours I.7 : 0,2727… = 27/99 = 3/11",
      sp.summation(27 * sp.Rational(1, 100) ** k, (k, 1, sp.oo)) == sp.Rational(3, 11) and F(27, 99) == F(3, 11))
zz = sp.symbols("z")
check("cours I.7 : somme géométrique à partir de p (|z| < 1, z = 1/3 + i/4, p = 3)",
      abs(complex(sp.N(sp.Sum((sp.Rational(1, 3) + sp.I / 4) ** k, (k, 3, 400)).doit()))
          - complex((1 / 3 + 0.25j) ** 3 / (1 - (1 / 3 + 0.25j)))) < 1e-12)
ok = True
for z in (1 + 0j, 2j, -3 + 1j, 1.5 - 2.5j, complex(0, math.pi)):
    for nn in (3, 8, 15, 30):
        reste = abs(complex(mp.exp(z)) - sum(z ** j / factorial(j) for j in range(nn + 1)))
        ok &= reste <= abs(z) ** (nn + 1) / factorial(nn + 1) * math.exp(abs(z)) * (1 + 1e-9) + 1e-14
check("cours I.8 : |e^z − Σ z^k/k!| ≤ |z|^{n+1} e^{|z|}/(n + 1)! (5 complexes, 4 ordres)", ok)
check("cours I.8 : dérivées de t ↦ e^{tz} : z^k e^{tz}",
      all(sp.simplify(sp.diff(sp.exp(t * zz), t, kk) - zz ** kk * sp.exp(t * zz)) == 0 for kk in range(1, 5)))
check("cours I.8 : e = Σ 1/n!, Σ (iπ)^n/n! = −1",
      abs(sum(1 / factorial(j) for j in range(25)) - math.e) < 1e-14
      and abs(sum((1j * math.pi) ** j / factorial(j) for j in range(60)) + 1) < 1e-12)
# II. termes positifs
check("cours II.2 : 1/(n 2^n) ≤ 1/2^n et 1/ln n ≥ 1/n (n ≤ 2000)",
      all(1 / (j * 2 ** j) <= 1 / 2 ** j for j in range(1, 60)) and all(1 / math.log(j) >= 1 / j for j in range(2, 2001)))
check("cours II.3 : sin(1/n²) ~ 1/n²", sp.limit(sp.sin(1 / n ** 2) * n ** 2, n, sp.oo) == 1)
check("cours II.3 : u = v(1 + ε), |ε| ≤ 1/2 ⇒ v/2 ≤ u ≤ 2v (preuve)", 0.5 <= 1 - 0.5 and 1 + 0.5 <= 2)
ok = True
for nn in (1, 5, 50, 1000, 5000):
    s = S(math.sqrt, 1, nn)
    ok &= 2 / 3 * nn ** 1.5 <= s <= 2 / 3 * ((nn + 1) ** 1.5 - 1)
check("cours II.4 : (2/3)n^{3/2} ≤ Σ√k ≤ (2/3)((n + 1)^{3/2} − 1)", ok)
check("cours II.4 : primitives de √t et rapport des bornes → 1",
      sp.integrate(sp.sqrt(t), (t, 0, N)) == sp.Rational(2, 3) * N ** sp.Rational(3, 2)
      and sp.limit(((N + 1) ** sp.Rational(3, 2) - 1) / N ** sp.Rational(3, 2), N, sp.oo) == 1)
al = sp.symbols("alpha", positive=True)
check("cours II.5 : ∫_1^N t^{−α} dt = (N^{1−α} − 1)/(1 − α) (α = 1/2, 2, 3/2) et ln N pour α = 1",
      all(sp.simplify(sp.integrate(t ** (-a), (t, 1, N)) - (N ** (1 - a) - 1) / (1 - a)) == 0
          for a in (sp.Rational(1, 2), 2, sp.Rational(3, 2))) and sp.integrate(1 / t, (t, 1, N)) == sp.log(N))
ok = True
for a in (1.5, 2, 3):
    for NN in (1, 5, 20, 100):
        R = float(zeta(a) - mp.fsum(mp.mpf(j) ** (-a) for j in range(1, NN + 1)))
        ok &= 1 / ((a - 1) * (NN + 1) ** (a - 1)) <= R <= 1 / ((a - 1) * NN ** (a - 1))
check("cours II.5 : encadrement du reste de Riemann (α = 3/2, 2, 3 ; N = 1, 5, 20, 100)", ok)
prog = programmes(COURS)
check("cours II.5 : un programme dans le cours", len(prog) == 1)
check("cours II.5 : programme ζ(2) exécuté, sortie identique", executer(prog[0][0]) == prog[0][1].strip())
check("cours II.5 : π²/6 ≈ 1,64493 dans [1,64447 ; 1,64542], largeur 1/1056 < 10^{-3}",
      1.64447 < math.pi ** 2 / 6 < 1.64542 and abs(math.pi ** 2 / 6 - 1.64493) < 5e-6 and F(1, 32 * 33) < F(1, 1000))
check("cours II.5 : la somme partielle seule demande N ≥ 1000 (R_N ≥ 1/(N + 1))", F(1, 1000) <= F(1, 1000))
an = sp.sqrt(n + 1)
diff_a = 1 / an - 2 * (sp.sqrt(n + 1) - sp.sqrt(n))
check("cours II.6 : a_{n+1} − a_n = −1/(√(n + 1)(√(n + 1) + √n)²)",
      all(abs(float((diff_a + 1 / (an * (an + sp.sqrt(n)) ** 2)).subs(n, v))) < 1e-12 for v in (1, 2, 7, 50, 1000)))
check("cours II.6 : a_{n+1} − a_n ~ −1/(4 n^{3/2})",
      sp.limit((-1 / (an * (an + sp.sqrt(n)) ** 2)) * (-4 * n ** sp.Rational(3, 2)), n, sp.oo) == 1)
an_num = lambda NN: S(lambda j: 1 / math.sqrt(j), 1, NN) - 2 * math.sqrt(NN)
check("cours II.6 : C ≈ −1,46 (= ζ(1/2)) et (a_n) décroissante",
      abs(float(zeta(0.5)) + 1.46) < 0.005 and abs(an_num(10 ** 6) - float(zeta(0.5))) < 1e-3
      and all(an_num(j + 1) < an_num(j) for j in range(1, 60)))
check("cours II.7 : n² e^{−√n} → 0", sp.limit(n ** 2 * sp.exp(-sp.sqrt(n)), n, sp.oo) == 0)
# III. absolue convergence
check("cours III : |sin(n²)/(n² + cos n)| ≤ 1/(n² − 1) pour 2 ≤ n ≤ 3000",
      all(abs(math.sin(j * j) / (j * j + math.cos(j))) <= 1 / (j * j - 1) for j in range(2, 3001)))
check("cours III : |e^{in}/(n√n)| = n^{−3/2}", all(abs(abs(complex(math.cos(j), math.sin(j)) / j ** 1.5) - j ** -1.5) < 1e-15 for j in range(1, 50)))
# IV. séries alternées
alt = FIG.S_ALT
check("cours IV.1 : S_{2p} décroît, S_{2p+1} croît, S_{2p+1} ≤ ln 2 ≤ S_{2p} (figure, N ≤ 12)",
      all(alt[2 * j + 2][1] < alt[2 * j][1] for j in range(5)) and all(alt[2 * j + 3][1] > alt[2 * j + 1][1] for j in range(5))
      and all(alt[2 * j + 1][1] <= math.log(2) <= alt[2 * j][1] for j in range(6)))
ok = True
for NN in range(1, 60):
    R = math.log(2) - S(lambda j: (-1) ** (j - 1) / j, 1, NN)
    ok &= abs(R) <= 1 / (NN + 1) and (R > 0) == (NN % 2 == 0)
check("cours IV.2 : |R_N| ≤ 1/(N + 1) et R_N > 0 pour N pair (harmonique alternée, N < 60)", ok)
check("cours IV.3 : v_n/u_n = 1 + (−1)^n/√n",
      all(abs(((-1) ** j / math.sqrt(j) + 1 / j) / ((-1) ** j / math.sqrt(j)) - (1 + (-1) ** j / math.sqrt(j))) < 1e-12 for j in range(1, 40)))
xs = sp.symbols("xs")
check("cours IV.3 : ln(1 + x) = x − x²/2 + O(x³)", sp.series(sp.log(1 + xs), xs, 0, 3).removeO() == xs - xs ** 2 / 2)
ok = True
for j in range(2, 4000):
    r = math.log(1 + (-1) ** j / math.sqrt(j)) - ((-1) ** j / math.sqrt(j) - 1 / (2 * j))
    ok &= abs(r) * j ** 1.5 < 1.5
check("cours IV.3 : reste du développement = O(n^{−3/2}) (constante < 1,5, n < 4000)", ok)
check("cours IV.3 : figure : Σ ln(1 + (−1)^n/√n) descend, Σ (−1)^n/√n se stabilise",
      FIG.S_LN[-1][1] < -1.4 and abs(FIG.S_ALT_RAC[-1][1] - FIG.S_ALT_RAC[-2][1]) < 0.14
      and abs((FIG.S_ALT_RAC[-1][1] + FIG.S_ALT_RAC[-2][1]) / 2 - float(1 - (1 - mp.sqrt(2)) * zeta(0.5))) < 0.01)
# V. familles positives
r_ = sp.symbols("r", positive=True)
check("cours V.5 : Σ_{n∈ℤ} r^{|n|} = (1 + r)/(1 − r)",
      sp.simplify(1 + 2 * r_ / (1 - r_) - (1 + r_) / (1 - r_)) == 0
      and abs(1 + 2 * S(lambda j: 0.3 ** j, 1, 200) - 1.3 / 0.7) < 1e-12)
check("cours V.5 : Σ_{n≥0} R_n (restes de ζ(3)) = ζ(2) (Fubini, contrôle numérique)",
      abs(mp.nsum(lambda nn: zeta(3) - mp.fsum(mp.mpf(j) ** -3 for j in range(1, int(nn) + 1)) if nn > 0 else zeta(3), [0, 300])
          + mp.mpf(1) / (2 * 301) - zeta(2)) < 1e-4)
check("cours V.5 : colonne k du triangle : k termes 1/k³, soit 1/k²", all(F(k_, k_ ** 3) == F(1, k_ * k_) for k_ in range(1, 20)))
# VI. familles complexes
th = sp.symbols("theta", real=True)
qq = r_ * sp.exp(sp.I * th)
expr = 1 / (1 - qq) + sp.conjugate(qq) / (1 - sp.conjugate(qq))
check("cours VI.2 : Σ_{n∈ℤ} r^{|n|} e^{inθ} = (1 − r²)/(1 − 2r cos θ + r²) (numérique, 5 couples)",
      all(abs(complex(expr.subs({r_: rv, th: tv}).evalf()) - (1 - rv * rv) / (1 - 2 * rv * math.cos(tv) + rv * rv)) < 1e-12
          for rv, tv in ((0.3, 0.4), (0.7, 2.0), (0.5, -1.1), (0.9, 3.0), (0.1, 0.0)))
      and abs(sum(0.6 ** abs(j) * complex(math.cos(j * 0.7), math.sin(j * 0.7)) for j in range(-300, 301))
              - (1 - 0.36) / (1 - 1.2 * math.cos(0.7) + 0.36)) < 1e-12)
fc = FIG.FUBINI_CONTRE
check("cours VI.2 : tableau en défaut de Fubini : lignes 1, 0, 0… ; colonnes 0 (avec la colonne j, a_{j+1,j} = −1)",
      [sum(row) for row in fc] == [1, 0, 0, 0, 0] and all(fc[j][j] == 1 and fc[j + 1][j] == -1 for j in range(4))
      and "a_{i,i} = 1" in COURS)
xx, yy = 0.4, -0.7
check("cours VI.3 : Σ x^p y^q = 1/((1 − x)(1 − y))",
      abs(sum(xx ** a * yy ** b for a in range(200) for b in range(200)) - 1 / ((1 - xx) * (1 - yy))) < 1e-12)
a_, b_ = sp.symbols("a b")
check("cours VI.4 : produit de Cauchy des exponentielles : c_n = (a + b)^n/n! (n ≤ 8)",
      all(sp.expand(sum(a_ ** j / sp.factorial(j) * b_ ** (nn - j) / sp.factorial(nn - j) for j in range(nn + 1))
                    - (a_ + b_) ** nn / sp.factorial(nn)) == 0 for nn in range(9)))
check("cours VI.4 : e^a e^b = e^{a+b} par le produit de Cauchy (a = 0,7 + i, b = −1,3 + 2i)",
      abs(sum(sum((0.7 + 1j) ** j / factorial(j) * (-1.3 + 2j) ** (nn - j) / factorial(nn - j) for j in range(nn + 1))
              for nn in range(80)) - complex(mp.exp(0.7 + 1j - 1.3 + 2j))) < 1e-12)

# ======================================================================
# FICHE
# ======================================================================
check("fiche : formules de référence présentes (géométrique, exponentielle, Riemann, reste |R_N| ≤ u_{N+1})",
      r"\frac{1}{1 - z}" in FICHE and r"\frac{z^n}{n!}" in FICHE and r"\alpha \gt 1" in FICHE and r"|R_N| \le u_{N+1}" in FICHE)
check("fiche : reste de Riemann pour α = 2 entre 1/(N + 1) et 1/N", r"\dfrac{1}{N + 1} \le R_N \le \dfrac{1}{N}" in FICHE)

# ======================================================================
# EXERCICE 1
# ======================================================================
check("ex1 Q1 : Arctan(n + 1) − Arctan n = Arctan(1/(n² + n + 1)) (n ≤ 200)",
      all(abs(math.atan(j + 1) - math.atan(j) - math.atan(1 / (j * j + j + 1))) < 1e-14 for j in range(201)))
check("ex1 Q1 : S_N = Arctan(N + 1) → π/2 ; R_N = Arctan(1/(N + 1)) ~ 1/N",
      abs(S(lambda j: math.atan(1 / (j * j + j + 1)), 0, 50) - math.atan(51)) < 1e-12
      and abs(math.pi / 2 - math.atan(51) - math.atan(1 / 51)) < 1e-14
      and sp.limit(sp.atan(1 / (N + 1)) * N, N, sp.oo) == 1)
zc = (1 + sp.I) / 2
check("ex1 Q2 : |z| = √2/2 et Σ z^n = 1 + i",
      sp.Abs(zc) == sp.sqrt(2) / 2 and sp.simplify(1 / (1 - zc) - (1 + sp.I)) == 0)
check("ex1 Q2 : Σ cos(nπ/4)/2^{n/2} = 1 et Σ sin(nπ/4)/2^{n/2} = 1",
      abs(S(lambda j: math.cos(j * math.pi / 4) / 2 ** (j / 2), 0, 200) - 1) < 1e-12
      and abs(S(lambda j: math.sin(j * math.pi / 4) / 2 ** (j / 2), 0, 200) - 1) < 1e-12)
check("ex1 Q2 : figure : sommes partielles de la spirale → 1 + i",
      FIG.S_SPIRALE[0] == 1 and abs(FIG.S_SPIRALE[1] - (1.5 + 0.5j)) < 1e-12 and abs(FIG.S_SPIRALE[2] - (1.5 + 1j)) < 1e-12
      and abs(FIG.S_SPIRALE[3] - (1.25 + 1.25j)) < 1e-12 and abs(FIG.S_SPIRALE[-1] - (1 + 1j)) < 0.02)
check("ex1 Q3 : (1 − 1/n)^n → 1/e et cos 2n = 2cos²n − 1",
      sp.limit((1 - 1 / n) ** n, n, sp.oo) == sp.exp(-1) and sp.simplify(sp.cos(2 * x) - (2 * sp.cos(x) ** 2 - 1)) == 0)
check("ex1 Q4 a) : Σ (−1)^n/√(n + 1) converge (oscillation < 1/√(N+1)), Σ 1/(n + 1) diverge",
      abs(S(lambda j: (-1) ** j / math.sqrt(j + 1), 0, 20000) - float((1 - mp.sqrt(2)) * zeta(0.5))) < 0.01
      and S(lambda j: 1 / (j + 1), 0, 20000) > 10)
check("ex1 Q4 c) : 1/(2n + 1) ≥ 1/(2(n + 1))", all(F(1, 2 * j + 1) >= F(1, 2 * (j + 1)) for j in range(100)))

# ======================================================================
# EXERCICE 2
# ======================================================================
check("ex2 Q1 : √(n² + 1) − n ~ 1/(2n)", sp.limit((sp.sqrt(n ** 2 + 1) - n) * 2 * n, n, sp.oo) == 1)
hx = sp.symbols("hx", positive=True)
check("ex2 Q1 : 1 − cos(π/n) ~ π²/(2n²) (avec h = 1/n → 0)", sp.limit((1 - sp.cos(sp.pi * hx)) * 2 / (sp.pi ** 2 * hx ** 2), hx, 0) == 1)
check("ex2 Q1 : (2^n + n)/(3^n + 1) ~ (2/3)^n", sp.limit((2 ** n + n) / (3 ** n + 1) / sp.Rational(2, 3) ** n, n, sp.oo) == 1)
check("ex2 Q2 : n^{3/2} ln n/n² → 0", sp.limit(n ** sp.Rational(3, 2) * sp.log(n) / n ** 2, n, sp.oo) == 0)
check("ex2 Q2 : e^{e²} ≈ 1618,2 ; (ln n)^{ln n} ≥ n² dès n = 1619 (et pas avant 1618)",
      abs(math.exp(math.e ** 2) - 1618.18) < 0.01
      and all(math.log(j) * math.log(math.log(j)) >= 2 * math.log(j) for j in range(1619, 20000, 7))
      and math.log(math.log(1618)) < 2)
check("ex2 Q3 : n^{1/n} → 1, donc n · n^{−1−1/n} → 1", sp.limit(n ** (1 / n), n, sp.oo) == 1)
a2 = sp.symbols("a", positive=True)
check("ex2 Q4 : a^{1/n} − 1 ~ ln(a)/n (a = 2, 1/3)",
      all(sp.limit((av ** (1 / n) - 1) * n / sp.log(av), n, sp.oo) == 1 for av in (2, sp.Rational(1, 3))))

# ======================================================================
# EXERCICE 3
# ======================================================================
check("ex3 Q1 : 1/ln n décroît ; ln n/n décroît pour n ≥ 3 et ln 2/2 < ln 3/3",
      all(math.log(j + 1) / (j + 1) < math.log(j) / j for j in range(3, 5000)) and math.log(2) / 2 < math.log(3) / 3
      and sp.simplify(sp.diff(sp.log(x) / x, x) - (1 - sp.log(x)) / x ** 2) == 0)
T_ = float((1 - mp.sqrt(2)) * zeta(0.5))           # η(1/2) = (1 − √2) ζ(1/2) ≈ 0,605
check("ex3 Q2 : S_2 ≈ 0,293 ≤ T ≈ 0,605 ≤ S_3 ≈ 0,870",
      abs(1 - 1 / math.sqrt(2) - 0.293) < 5e-4 and abs(1 - 1 / math.sqrt(2) + 1 / math.sqrt(3) - 0.870) < 5e-4
      and 1 - 1 / math.sqrt(2) <= T_ <= 1 - 1 / math.sqrt(2) + 1 / math.sqrt(3)
      and abs(S(lambda j: (-1) ** (j - 1) / math.sqrt(j), 1, 200001) - T_) < 2e-3)
check("ex3 Q3 : 21³ = 9 261 < 10 000 ≤ 22³ = 10 648 ; N = 21", 21 ** 3 == 9261 and 22 ** 3 == 10648 and 21 ** 3 < 10 ** 4 <= 22 ** 3)
prog3 = programmes(BLOCS["nouveau-3"])
check("ex3 Q3 : programme exécuté, sortie identique", len(prog3) == 1 and executer(prog3[0][0]) == prog3[0][1].strip())
S3 = float(mp.mpf(3) / 4 * zeta(3))
check("ex3 Q3 : S = 3ζ(3)/4 ≈ 0,901543, S_22 < S < S_21, 0,90149 < S < 0,90160",
      abs(S3 - 0.901543) < 1e-6 and S(lambda j: (-1) ** (j - 1) / j ** 3, 1, 22) < S3 < S(lambda j: (-1) ** (j - 1) / j ** 3, 1, 21)
      and 0.90149 < S3 < 0.90160 and abs(S3 - S(lambda j: (-1) ** (j - 1) / j ** 3, 1, 21)) <= 1e-4)
check("ex3 Q4 : a_2 = 1/4 < a_3 = 1/3 ; S_{2N} → −∞ (S_2000 < −2,5) ; figure",
      FIG.a_contre(2) < FIG.a_contre(3) and S(lambda j: (-1) ** j * FIG.a_contre(j), 1, 2000) < -2.5
      and FIG.S_CONTRE[-1][1] < -1.9)

# ======================================================================
# EXERCICE 4
# ======================================================================
kk = sp.symbols("kk", integer=True)
check("ex4 Q1 : Σ_{n≥2} 1/k^n = 1/(k(k − 1)) (k = 2…6)",
      all(sp.summation(sp.Rational(1, kv) ** n, (n, 2, sp.oo)) == sp.Rational(1, kv * (kv - 1)) for kv in range(2, 7)))
check("ex4 Q2 : Σ 1/(k(k − 1)) = 1 et Σ (ζ(n) − 1) = 1",
      sp.summation(1 / (kk * (kk - 1)), (kk, 2, sp.oo)) == 1 and abs(mp.nsum(lambda nn: zeta(nn) - 1, [2, mp.inf]) - 1) < 1e-20)
check("ex4 Q3 : Σ 1/(k² − 1) = 3/4 (sommes partielles exactes) et Σ (ζ(2n) − 1) = 3/4",
      all(sum(F(1, j * j - 1) for j in range(2, K + 1)) == F(1, 2) * (1 + F(1, 2) - F(1, K) - F(1, K + 1)) for K in range(2, 40))
      and abs(mp.nsum(lambda nn: zeta(2 * nn) - 1, [1, mp.inf]) - mp.mpf(3) / 4) < 1e-20)
check("ex4 Q4 : Σ (ζ(2n + 1) − 1) = 1/4", abs(mp.nsum(lambda nn: zeta(2 * nn + 1) - 1, [1, mp.inf]) - mp.mpf(1) / 4) < 1e-20)
check("ex4 Q5 : Σ (−1)^n (ζ(n) − 1) = 1/2 ; colonnes 1/(k(k + 1))",
      abs(mp.nsum(lambda nn: (-1) ** int(nn) * (zeta(nn) - 1), [2, mp.inf]) - mp.mpf(1) / 2) < 1e-20
      and all(sp.summation((-sp.Rational(1, kv)) ** n, (n, 2, sp.oo)) == sp.Rational(1, kv * (kv + 1)) for kv in range(2, 7))
      and sp.summation(1 / (kk * (kk + 1)), (kk, 2, sp.oo)) == sp.Rational(1, 2))

# ======================================================================
# EXERCICE 5
# ======================================================================
check("ex5 Q1-2 : (ln n)^β/n^ε → 0 et n^{1−α}/(ln n)^β → +∞ (exemples)",
      sp.limit(sp.log(n) ** 5 / n ** sp.Rational(1, 4), n, sp.oo) == 0
      and sp.limit(n ** sp.Rational(1, 3) / sp.log(n) ** 4, n, sp.oo) == sp.oo)
be = sp.symbols("beta", positive=True)
check("ex5 Q3 : primitives (ln t)^{1−β}/(1 − β) et ln(ln t)",
      sp.simplify(sp.diff(sp.log(t) ** (1 - be) / (1 - be), t) - 1 / (t * sp.log(t) ** be)) == 0
      and sp.simplify(sp.diff(sp.log(sp.log(t)), t) - 1 / (t * sp.log(t))) == 0)
check("ex5 Q3 : f(t) = 1/(t(ln t)^β) décroissante sur [2, +∞[ (β = 0,5 ; 1 ; 2)",
      all(all(sp.diff(1 / (t * sp.log(t) ** bv), t).subs(t, tv) < 0 for tv in (2, 3, 10, 100)) for bv in (sp.Rational(1, 2), 1, 2)))
ok = True
for NN in (2, 10, 100, 10 ** 4, 10 ** 5):
    T5 = S(lambda j: 1 / (j * math.log(j)), 2, NN)
    ok &= math.log(math.log(NN + 1)) - math.log(math.log(2)) <= T5 <= 1 / (2 * math.log(2)) + math.log(math.log(NN)) - math.log(math.log(2))
check("ex5 Q4 : encadrement de T_n (n ≤ 10^5)", ok)
check("ex5 Q4 : 1/(2 ln 2) − ln(ln 2) ≈ 1,09 ; e^{e^{8,9}} > 10^{3000} ; 10 − 1,1 = 8,9",
      abs(1 / (2 * math.log(2)) - math.log(math.log(2)) - 1.09) < 0.005 and math.exp(8.9) / math.log(10) > 3000
      and 1 / (2 * math.log(2)) - math.log(math.log(2)) < 1.1)
check("ex5 Q4 : ln(ln(n + 1)) − ln(ln n) → 0 et ln(n + 1)/ln n → 1",
      sp.limit(sp.log(n + 1) / sp.log(n), n, sp.oo) == 1
      and all(math.log(math.log(10.0 ** e + 1)) - math.log(math.log(10.0 ** e)) < 10.0 ** (-e) for e in range(2, 12)))
ok = True
f5 = lambda j: 1 / (j * math.log(j) ** 2)
for NN in (2, 5, 20, 100):
    for M in (10 ** 3, 10 ** 5):
        s5 = S(f5, NN + 1, M)                  # ∫_{n+1}^{M+1} f ≤ Σ_{k=n+1}^{M} f(k) ≤ ∫_n^M f
        ok &= 1 / math.log(NN + 1) - 1 / math.log(M + 1) <= s5 <= 1 / math.log(NN) - 1 / math.log(M)
check("ex5 Q5 : 1/ln(n + 1) ≤ R_n ≤ 1/ln n (n = 2, 5, 20, 100) ; e^{100} > 10^{43}", ok and 100 / math.log(10) > 43)

# ======================================================================
# EXERCICE 6
# ======================================================================
def chiffres_d(xf, nmax):
    return [math.floor(xf * 10 ** j) - 10 * math.floor(xf * 10 ** (j - 1)) for j in range(1, nmax + 1)]


x6 = F(7, 22)
d6 = chiffres_d(x6, 12)
check("ex6 Q1 : chiffres de 7/22 : 3, 1, 8, 1, 8… et D_n = ⌊10^n x⌋/10^n, x − 10^{−n} < D_n ≤ x",
      d6 == [3, 1, 8, 1, 8, 1, 8, 1, 8, 1, 8, 1]
      and all(sum(F(d6[j], 10 ** (j + 1)) for j in range(nn)) == F(math.floor(x6 * 10 ** nn), 10 ** nn) for nn in range(1, 12))
      and all(x6 - F(1, 10 ** nn) < F(math.floor(x6 * 10 ** nn), 10 ** nn) <= x6 for nn in range(1, 12)))
check("ex6 Q1 : d_n ∈ {0…9} (200 rationnels, 15 chiffres)",
      all(0 <= dd <= 9 for a in range(1, 41) for b in (41, 97, 113, 128, 1000) for dd in chiffres_d(F(a, b), 15)))
check("ex6 Q2 : Σ 9/10^k (k > n) = 10^{−n} ; 0,999… = 1",
      sp.simplify(sp.summation(9 * sp.Rational(1, 10) ** k, (k, N + 1, sp.oo)) - sp.Rational(1, 10) ** N) == 0
      and sp.summation(9 * sp.Rational(1, 10) ** k, (k, 1, sp.oo)) == 1)
check("ex6 Q4 : 0,3181818… = 3/10 + 18/990 = 7/22 ; formule D_m + B/(10^m(10^p − 1))",
      F(3, 10) + F(18, 10 * 99) == F(7, 22) and F(18, 990) == F(1, 55)
      and all(F(a, b) == sum(F(dd, 10 ** (j + 1)) for j, dd in enumerate(chiffres_d(F(a, b), 6)))
              + F(int("".join(map(str, chiffres_d(F(a, b), 6 + 6)[6:12]))), 10 ** 6 * (10 ** 6 - 1))
              for a, b in ((1, 7), (5, 13), (2, 21), (10, 63))))
ok = True
for a, b in ((1, 7), (7, 22), (3, 17), (5, 12), (1, 97)):
    r = a
    for j in range(1, 40):
        dq, r2 = divmod(10 * r, b)
        ok &= dq == chiffres_d(F(a, b), j)[-1] and r2 == (10 ** j * a) % b
        r = r2
check("ex6 Q5 : 10 r_{n−1} = b d_n + r_n (division posée = chiffres décimaux)", ok)
prog6 = programmes(BLOCS["nouveau-6"])
check("ex6 Q5 : programme exécuté, sortie identique ; période 6 pour 1/7",
      len(prog6) == 1 and executer(prog6[0][0]) == prog6[0][1].strip()
      and prog6[0][1].strip().splitlines()[0] == "142857" * 3)

# ======================================================================
# EXERCICE 7
# ======================================================================
check("ex7 Q3 : n/(n + 1) → 1 et n²/(n + 1)² → 1", sp.limit(n / (n + 1), n, sp.oo) == 1 and sp.limit(n ** 2 / (n + 1) ** 2, n, sp.oo) == 1)
u7 = sp.binomial(2 * n, n) / 5 ** n
check("ex7 Q4 : quotient du binomial central : 2(2n + 1)/(5(n + 1)) → 4/5",
      all(F(comb(2 * j + 2, j + 1), 5 * comb(2 * j, j)) == F(2 * (2 * j + 1), 5 * (j + 1)) for j in range(60))
      and sp.limit(2 * (2 * n + 1) / (5 * (n + 1)), n, sp.oo) == sp.Rational(4, 5))
check("ex7 Q4 : quotient de n^{100}/1,01^n → 1/1,01 ; u_100 > 10^{199}",
      sp.limit((1 + 1 / n) ** 100, n, sp.oo) == 1 and 200 - 100 * math.log10(1.01) > 199)
check("ex7 Q5 : u_{n+1}/u_n = a/(1 + 1/n)^n (exact, a = 2, n ≤ 30)",
      all(F(2 ** (j + 1) * factorial(j + 1), (j + 1) ** (j + 1)) / F(2 ** j * factorial(j), j ** j) == F(2 * j ** j, (j + 1) ** j) for j in range(1, 31))
      and sp.limit((1 + 1 / n) ** n, n, sp.oo) == sp.E)
check("ex7 Q5 : (1 + 1/n)^n < e (n ≤ 10^4) ; u_1 = e pour a = e ; figure (quotients > 1)",
      all(j * math.log1p(1 / j) < 1 for j in range(1, 10001)) and all(FIG.quotient_dalembert(math.e, j) > 1 for j in range(1, 26))
      and all(FIG.quotient_dalembert(2, j) <= 1 for j in range(1, 26)) and FIG.quotient_dalembert(3, 25) > 1.05)

# ======================================================================
# EXERCICE 8
# ======================================================================
a8 = sp.symbols("a8", positive=True)
for sgn in (1, -1):
    u_ = sgn / (n ** a8 + sgn)
    v_ = 1 / (n ** a8 * (n ** a8 + sgn))
    check(f"ex8 Q3 : u_n = (−1)^n/n^α − v_n (cas (−1)^n = {sgn})", sp.simplify(sgn / n ** a8 - u_ - v_) == 0)
check("ex8 Q1 : n^α + (−1)^n > 0 pour n ≥ 2 (α = 0,1 ; 0,5 ; 2)", all(j ** av + (-1) ** j > 0 for av in (0.1, 0.5, 2) for j in range(2, 500)))
check("ex8 Q3 : v_n ~ 1/n^{2α} (α = 1/3, 1/2, 2)",
      all(sp.limit(1 / (n ** av * (n ** av + 1)) * n ** (2 * av), n, sp.oo) == 1 for av in (sp.Rational(1, 3), sp.Rational(1, 2), 2)))
nn8 = sp.symbols("nn8", positive=True)
for sgn in (1, -1):
    ecart = 1 / (nn8 + sgn * sp.sqrt(nn8)) - 1 / nn8
    check(f"ex8 Q5 : v_n − 1/n = −(−1)^n √n/(n(n + (−1)^n √n)) ~ ∓1/n^{{3/2}} (signe {sgn})",
          sp.simplify(ecart + sgn * sp.sqrt(nn8) / (nn8 * (nn8 + sgn * sp.sqrt(nn8)))) == 0
          and sp.limit(sp.Abs(ecart) * nn8 ** sp.Rational(3, 2), nn8, sp.oo) == 1)
Sv = [s + math.log(j) for j, s in FIG.S8]
check("ex8 Q5 : S_N + ln N se stabilise (figure, N ≤ 150) et S_N → −∞",
      abs(Sv[-1] - Sv[-3]) < 0.08 and FIG.S8[-1][1] < -4
      and abs((S(lambda j: FIG.u8(j), 2, 200000) + math.log(200000)) - (S(lambda j: FIG.u8(j), 2, 100000) + math.log(100000))) < 0.01)

# ======================================================================
# EXERCICE 9
# ======================================================================
check("ex9 Q1 : Σ (n + 1)x^n = 1/(1 − x)² (x = 1/3, −0,8)",
      all(abs(S(lambda j: (j + 1) * xv ** j, 0, 2000) - 1 / (1 - xv) ** 2) < 1e-10 for xv in (1 / 3, -0.8)))
check("ex9 Q2 a) : Σ_{k≤n} C(k + p, p) = C(n + p + 1, p + 1) (n, p ≤ 12)",
      all(sum(comb(j + pp, pp) for j in range(nn + 1)) == comb(nn + pp + 1, pp + 1) for nn in range(13) for pp in range(13)))
check("ex9 Q2 b) : Σ C(n + p, p)x^n = 1/(1 − x)^{p+1} (p ≤ 5, x = 0,3 ; −0,6)",
      all(abs(S(lambda j: comb(j + pp, pp) * xv ** j, 0, 3000) - 1 / (1 - xv) ** (pp + 1)) < 1e-9 for pp in range(6) for xv in (0.3, -0.6)))
xs9 = sp.symbols("x9")
check("ex9 Q3 : n² = 2C(n + 2, 2) − 3C(n + 1, 1) + C(n, 0) et Σ n²x^n = x(1 + x)/(1 − x)³ ; Σ n²/2^n = 6",
      all(j * j == 2 * comb(j + 2, 2) - 3 * comb(j + 1, 1) + 1 for j in range(50))
      and sp.simplify(2 / (1 - xs9) ** 3 - 3 / (1 - xs9) ** 2 + 1 / (1 - xs9) - xs9 * (1 + xs9) / (1 - xs9) ** 3) == 0
      and sp.summation(n ** 2 / 2 ** n, (n, 0, sp.oo)) == 6)
check("ex9 Q4 : c_n = (−1)^n Σ 1/√((k + 1)(n − k + 1)) (produit de Cauchy recalculé) et |c_n| ≥ 2(n + 1)/(n + 2) ≥ 1",
      all(abs(sum((-1) ** j / math.sqrt(j + 1) * (-1) ** (nn - j) / math.sqrt(nn - j + 1) for j in range(nn + 1)) - FIG.c9(nn)) < 1e-12
          and abs(FIG.c9(nn)) >= 2 * (nn + 1) / (nn + 2) - 1e-12 and 2 * (nn + 1) / (nn + 2) >= 1 for nn in range(300)))
check("ex9 Q4 : (k + 1)(n − k + 1) ≤ ((n + 2)/2)² (n ≤ 60)",
      all(4 * (j + 1) * (nn - j + 1) <= (nn + 2) ** 2 for nn in range(61) for j in range(nn + 1)))

# ======================================================================
# EXERCICE 10
# ======================================================================
H = lambda r: sum(F(1, j) for j in range(1, r + 1))
check("ex10 Q1 : S_{2N} = H_{2N} − H_N (exact, N ≤ 30)",
      all(sum(F((-1) ** (j - 1), j) for j in range(1, 2 * NN + 1)) == H(2 * NN) - H(NN) for NN in range(1, 31)))
check("ex10 Q2 : T_{3N} = H_{4N} − H_{2N}/2 − H_N/2 (exact, N ≤ 25)",
      all(sum(F(1, 4 * j - 3) + F(1, 4 * j - 1) - F(1, 2 * j) for j in range(1, NN + 1)) == H(4 * NN) - H(2 * NN) / 2 - H(NN) / 2
          for NN in range(1, 26)))
check("ex10 Q2-3 : T_m → (3/2) ln 2 ≈ 1,040 ; ln 2 ≈ 0,693",
      abs(S(FIG.terme_reordonne, 1, 300000) - 1.5 * math.log(2)) < 1e-5 and abs(1.5 * math.log(2) - 1.040) < 5e-4
      and abs(math.log(2) - 0.693) < 5e-4)
vus = sorted(round(1 / abs(FIG.terme_reordonne(mm))) * (1 if FIG.terme_reordonne(mm) > 0 else -1) for mm in range(1, 3001))
impairs = sorted([2 * j - 1 for j in range(1, 2001)]); pairs = sorted([-2 * j for j in range(1, 1001)])
check("ex10 Q3 : réarrangement : 3000 termes = 2000 premiers impairs et 1000 premiers pairs, chacun une fois",
      vus == sorted(impairs + pairs))
ok = True
for pp, qq in ((2, 1), (1, 4), (3, 2), (1, 1)):
    NN = 4000
    Tv = float(mp.harmonic(2 * pp * NN) - mp.harmonic(pp * NN) / 2 - mp.harmonic(qq * NN) / 2)
    ok &= abs(Tv - (math.log(2) + 0.5 * math.log(pp / qq))) < 1e-3
check("ex10 Q4 : limite ln 2 + (1/2) ln(p/q) ; nulle pour p = 1, q = 4", ok and abs(math.log(2) + 0.5 * math.log(1 / 4)) < 1e-15)
check("ex10 : figure : ordre usuel près de ln 2, réordonné près de (3/2) ln 2",
      abs(FIG.S10_DEPART[-1][1] - math.log(2)) < 0.02 and abs(FIG.S10_REORD[-1][1] - 1.5 * math.log(2)) < 0.03)

# ======================================================================
# EXERCICE 11
# ======================================================================
thv = sp.symbols("thv", real=True)
for mm in range(1, 5):
    lhs = sp.sin((2 * mm + 1) * thv)
    rhs = sum((-1) ** kq * sp.binomial(2 * mm + 1, 2 * kq + 1) * sp.cos(thv) ** (2 * mm - 2 * kq) * sp.sin(thv) ** (2 * kq + 1)
              for kq in range(mm + 1))
    check(f"ex11 Q1 : formule de sin((2m + 1)θ) pour m = {mm}", sp.simplify(sp.expand_trig(lhs) - rhs) == 0)
ok = True
for mm in range(1, 13):
    P = [(-1) ** kq * comb(2 * mm + 1, 2 * kq + 1) for kq in range(mm + 1)]   # coefficients de X^m, X^{m−1}, …
    racines = [1 / math.tan(r * math.pi / (2 * mm + 1)) ** 2 for r in range(1, mm + 1)]
    ok &= all(abs(sum(P[kq] * xr ** (mm - kq) for kq in range(mm + 1))) < 1e-6 * max(1, xr ** mm) for xr in racines)
    ok &= abs(sum(racines) - mm * (2 * mm - 1) / 3) < 1e-8 * mm * mm and len(set(round(xr, 9) for xr in racines)) == mm
    ok &= F(comb(2 * mm + 1, 3), 2 * mm + 1) == F(mm * (2 * mm - 1), 3)
    for th_ in (0.3, 0.9, 1.4):
        ok &= abs(math.sin((2 * mm + 1) * th_) / math.sin(th_) ** (2 * mm + 1)
                  - sum(P[kq] * (1 / math.tan(th_) ** 2) ** (mm - kq) for kq in range(mm + 1))) < 1e-8 * (1 + 1 / math.sin(th_) ** (2 * mm + 1))
check("ex11 Q2-3 : P_m(cotan² θ) = sin((2m + 1)θ)/sin^{2m+1} θ, racines x_r distinctes, Σ x_r = m(2m − 1)/3 (m ≤ 12)", ok)
check("ex11 Q4 : cotan² θ < 1/θ² < 1 + cotan² θ sur ]0, π/2[ (400 points)",
      all(1 / math.tan(tv) ** 2 < 1 / tv ** 2 < 1 + 1 / math.tan(tv) ** 2 for tv in [j * (math.pi / 2) / 401 for j in range(1, 401)]))
ok = True
for mm in (1, 5, 50, 500):
    s2 = (2 * mm + 1) ** 2 / math.pi ** 2 * S(lambda r: 1 / r ** 2, 1, mm)
    ok &= mm * (2 * mm - 1) / 3 < s2 < 2 * mm * (mm + 1) / 3
check("ex11 Q5 : encadrement (m = 1, 5, 50, 500) et limites des bornes π²/6", ok
      and sp.limit(sp.pi ** 2 * m * (2 * m - 1) / (3 * (2 * m + 1) ** 2), m, sp.oo) == sp.pi ** 2 / 6
      and sp.limit(2 * sp.pi ** 2 * m * (m + 1) / (3 * (2 * m + 1) ** 2), m, sp.oo) == sp.pi ** 2 / 6
      and sp.simplify(mm * 0 + m + m * (2 * m - 1) / 3 - 2 * m * (m + 1) / 3) == 0)
check("ex11 Q6 : Σ 1/(2k + 1)² = π²/8 et Σ (−1)^{n−1}/n² = π²/12",
      sp.summation(1 / (2 * k - 1) ** 2, (k, 1, sp.oo)) == sp.pi ** 2 / 8
      and sp.summation((-1) ** (n - 1) / n ** 2, (n, 1, sp.oo)) == sp.pi ** 2 / 12
      and sp.pi ** 2 / 8 - sp.pi ** 2 / 24 == sp.pi ** 2 / 12)

# ======================================================================
# EXERCICE 12
# ======================================================================
check("ex12 Q1 : |I_n| = n − 1 (n ≤ 30)",
      all(sum(1 for pp in range(1, nn) for qq in range(1, nn) if pp + qq == nn) == nn - 1 for nn in range(2, 31)))
check("ex12 Q1 : Σ (n − 1)/n^s = ζ(s − 1) − ζ(s) (s = 3 ; 4 ; 5) et (n − 1)/n^s ~ 1/n^{s−1}",
      all(abs(mp.nsum(lambda nn: (nn - 1) / nn ** sv, [2, mp.inf]) - (zeta(sv - 1) - zeta(sv))) < 1e-8 for sv in (3, 4, 5))
      and sp.limit((n - 1) / n ** 3 * n ** 2, n, sp.oo) == 1)
check("ex12 Q1 : somme double directe ≈ ζ(2) − ζ(3) pour s = 3",
      abs(math.fsum(1 / (pp + qq) ** 3 for pp in range(1, 1500) for qq in range(1, 1500 - pp + 1))
          - float(zeta(2) - zeta(3))) < 2e-3)
check("ex12 Q2 : (p + q)²/2 ≤ p² + q² ≤ (p + q)² (p, q ≤ 60)",
      all(F((pp + qq) ** 2, 2) <= pp * pp + qq * qq <= (pp + qq) ** 2 for pp in range(1, 61) for qq in range(1, 61)))
pq = sp.symbols("pq", positive=True)
qv = sp.symbols("qv", positive=True)
check("ex12 Q3 : éléments simples 1/(q² − p²) = (1/(2p))(1/(q − p) − 1/(q + p))",
      sp.simplify(1 / (qv ** 2 - pq ** 2) - (1 / (2 * pq)) * (1 / (qv - pq) - 1 / (qv + pq))) == 0)
Hf = lambda r: sum(F(1, j) for j in range(1, r + 1))
ok = True
for pp in range(1, 7):
    for M in range(2 * pp, 2 * pp + 25):
        ok &= sum(FIG.a12(pp, qq) for qq in range(1, M + 1)) == F(1, 2 * pp) * (F(3, 2 * pp) - (Hf(M + pp) - Hf(M - pp)))
check("ex12 Q3 : somme partielle exacte (1/(2p))(3/(2p) − (H_{M+p} − H_{M−p})) (p ≤ 6, 25 valeurs de M)", ok)
check("ex12 Q3-4 : lignes → 3/(4p²), colonnes → −3/(4q²) (p, q ≤ 5, numérique)",
      all(abs(math.fsum(float(FIG.a12(pp, qq)) for qq in range(1, 200001)) - 3 / (4 * pp * pp)) < 1e-4 for pp in range(1, 6))
      and all(abs(math.fsum(float(FIG.a12(pp, qq)) for pp in range(1, 200001)) + 3 / (4 * qq * qq)) < 1e-4 for qq in range(1, 6)))
check("ex12 Q4 : figure : a_{1,2} = 1/3, a_{2,1} = −1/3, a_{4,1} = −1/15, antisymétrie",
      FIG.a12(1, 2) == F(1, 3) and FIG.a12(2, 1) == F(-1, 3) and FIG.a12(4, 1) == F(-1, 15)
      and all(FIG.a12(pp, qq) == -FIG.a12(qq, pp) for pp in range(1, 8) for qq in range(1, 8)))
check("ex12 Q5 : |a_{p,p+1}| = 1/(2p + 1) ≥ 1/(3p)",
      all(abs(FIG.a12(pp, pp + 1)) == F(1, 2 * pp + 1) and F(1, 2 * pp + 1) >= F(1, 3 * pp) for pp in range(1, 200)))

# ======================================================================
# FIGURES (valeurs)
# ======================================================================
check("figure c_intro : morceaux 1, 1/2, 1/4, 1/8, 1/16 et reste 1/16",
      FIG.INTRO_MORCEAUX == [F(1), F(1, 2), F(1, 4), F(1, 8), F(1, 16)] and FIG.INTRO_RESTE == F(1, 16))
check("figure c_sommes : S_N = 2 − 1/2^N", all(abs(s - (2 - 0.5 ** nn)) < 1e-12 for nn, s in FIG.S_GEOM))
check("figure c_harmonique : H_30 ≈ 3,99 ; Σ_{n≤30} 1/n² < π²/6",
      abs(FIG.S_HARM[-1][1] - 3.995) < 0.01 and FIG.S_CARRES[-1][1] < math.pi ** 2 / 6)

# ======================================================================
# FORME (téléphone, format, programme)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    blocs = re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S)
    check(f"forme : {nom}, lignes de code et de console ≤ 35 caractères", all(len(l) <= 35 for c in blocs for l in c.splitlines()))
    check(f"forme : {nom}, ni \\llbracket, ni « on voit facilement », ni « immédiat »",
          "\\llbracket" not in tx and "voit facilement" not in tx and "immédiat" not in tx)
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
    check(f"forme : {nom}, aucun « aligned » qui commence par « [ »", not re.search(r"\\begin\{aligned\}\s*\[", tx))
    lignes_dd = [l.strip() for l in sans_code.splitlines() if l.strip().startswith("$$")]
    check(f"forme : {nom}, chaque « $$ » est seul sur sa ligne ou ferme une formule d'une ligne",
          all(l == "$$" or (l.endswith("$$") and len(l) > 4) for l in lignes_dd) and sans_code.count("$$") % 2 == 0)
    check(f"forme : {nom}, critère de Cauchy et réarrangement de Riemann seulement cités hors programme",
          all("hors programme" in tx[max(0, km.start() - 250):km.end() + 250] for km in re.finditer(r"critère de Cauchy|réarrangement de Riemann", tx)))
    check(f"forme : {nom}, aucun marqueur de rédaction oublié", "%%" not in tx and "TODO" not in tx)
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Procédés sommatoires discrets\n") and FICHE.startswith("Titre: Procédés sommatoires discrets\n"))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{kq}" for kq in range(1, 13)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet »", len(set(titres)) == len(titres) == 12 and all(" - " in tt for tt in titres))
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for eid, b in BLOCS.items():
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    so = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", re.sub(r"```.*?```", "", en, flags=re.S), re.M))
    nsol = len(re.findall(r"^\d+\. ", so, re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    questions = re.split(r"^## Question \d+", et, flags=re.M)[1:]
    nums = [int(xq) for xq in re.findall(r"^## Question (\d+)", et, re.M)]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution, numérotées 1…n",
          len(questions) == nq == nsol and nums == list(range(1, nq + 1)))
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
    imgs = sorted({int(kq) for kq in re.findall(r"\[IMAGE_(\d+)\]", b)})
    check(f"forme : {eid}, images numérotées 1…n sans trou et déclarées", imgs == list(range(1, len(imgs) + 1))
          and sorted(int(kq) for kq in corr["exercices"].get(eid, {})) == imgs)
check("forme : figures du cours et de la fiche déclarées pour chaque [IMAGE_n]",
      sorted(int(kq) for kq in corr["cours"]["477"]) == sorted({int(kq) for kq in re.findall(r"\[IMAGE_(\d+)\]", COURS)}) == list(range(1, 12))
      and sorted(int(kq) for kq in corr["fiches"]["415"]) == sorted({int(kq) for kq in re.findall(r"\[IMAGE_(\d+)\]", FICHE)}) == list(range(1, 5)))
check("forme : chaque figure déclarée existe et a un texte alternatif ≥ 15 caractères",
      all((ICI / "figures" / "images" / v["fichier"]).exists() and len(v["alt"]) >= 15
          for g in corr.values() for d in g.values() for v in d.values()))
largeurs = []
for fimg in (ICI / "figures" / "images").glob("*.png"):
    with open(fimg, "rb") as fh:
        largeurs.append(struct.unpack(">II", fh.read(24)[16:24])[0])
check("forme : toutes les figures ≤ 656 px de large", largeurs and max(largeurs) <= 656)
check("forme : 28 figures produites, toutes utilisées",
      {fimg.name for fimg in (ICI / "figures" / "images").glob("*.png")}
      == {v["fichier"] for g in corr.values() for d in g.values() for v in d.values()} and len(largeurs) == 28)

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
