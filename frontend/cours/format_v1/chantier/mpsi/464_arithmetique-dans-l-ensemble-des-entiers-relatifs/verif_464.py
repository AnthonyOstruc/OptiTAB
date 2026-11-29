# -*- coding: utf-8 -*-
"""Vérifications de la notion 464 « Arithmétique dans l'ensemble des entiers relatifs » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé,
un corrigé ou une figure. Calculs exacts (entiers Python, sympy) ; théorèmes du cours
contrôlés EXHAUSTIVEMENT sur des plages d'entiers ; équations diophantiennes et
congruences résolues par recherche exhaustive et comparées aux solutions annoncées ;
programmes Python du cours et des exercices extraits des fichiers, exécutés, et leur
sortie comparée au bloc « console » affiché ; valeurs des figures relues dans
figures/figures.py.

Exécution : python verif_464.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import io
import itertools
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction
from math import comb, factorial, floor, gcd, isqrt, lcm, log, prod
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def premier(n):
    return sp.isprime(n)


def divs(n):
    """Diviseurs dans Z de n ≠ 0."""
    n = abs(n)
    d = [k for k in range(1, n + 1) if n % k == 0]
    return sorted(d + [-k for k in d])


def v(p, n):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def euclide(a, b):
    """Liste des divisions (dividende, quotient, diviseur, reste)."""
    out = []
    while b:
        q, r = divmod(a, b)
        out.append((a, q, b, r))
        a, b = b, r
    return out


def executer(code):
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        exec(code, {})
    return tampon.getvalue().strip()


COURS = (ICI / "cours_465.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_403.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# Après l'import, les Id définitifs (5646…) remplacent les Id provisoires « nouveau-N » :
# on les renumérote dans l'ordre pour garder les contrôles tels quels.
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    chemin = ICI / "figures" / "figures.py"
    spec = importlib.util.spec_from_file_location("fig464", chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()

# ======================================================================
# THÉORÈMES DU COURS, CONTRÔLÉS EXHAUSTIVEMENT SUR DES PLAGES
# ======================================================================
R = range(-40, 41)
RP = range(1, 61)
# règles de calcul de la divisibilité
ok = True
for a, b, c in itertools.product(range(-12, 13), repeat=3):
    if a != 0 and b % a == 0 and b != 0 and abs(a) > abs(b):
        ok = False
    if a != 0 and b != 0 and b % a == 0 and c % b == 0 and c % a != 0:
        ok = False
check("cours I : |a| <= |b| si a | b, b != 0 ; transitivité", ok)
ok = all((a * u + b * w) % d == 0 for d in range(1, 9) for a in range(-16, 17) for b in range(-16, 17)
         if a % d == 0 and b % d == 0 for u in range(-3, 4) for w in range(-3, 4))
check("cours I : d | a et d | b => d | au + bv", ok)
# entiers associés
ok = all(((a == 0 and b == 0) or (a != 0 and b != 0 and b % a == 0 and a % b == 0)) == (abs(a) == abs(b))
         for a in R for b in R)
check("cours I : a | b et b | a <=> |a| = |b|", ok)
# division euclidienne : existence, unicité, lien avec la partie entière
ok = True
for a in range(-60, 61):
    for b in range(1, 13):
        couples = [(q, r) for q in range(-70, 71) for r in range(b) if a == b * q + r]
        if couples != [(floor(a / b), a - b * floor(a / b))] or couples[0] != divmod(a, b):
            ok = False
check("cours I : division euclidienne unique, q = partie entière de a/b, = divmod", ok)
# lemme clé, algorithme d'Euclide, (ka)∧(kb)
ok = True
for a in range(0, 61):
    for b in range(1, 41):
        q, r = divmod(a, b)
        com_ab = {d for d in range(1, 61) if a % d == 0 and b % d == 0}
        com_br = {d for d in range(1, 61) if b % d == 0 and r % d == 0}
        if com_ab != com_br:
            ok = False
        dern = euclide(a, b)[-1][2]
        if dern != gcd(a, b) or com_ab != {d for d in range(1, 61) if gcd(a, b) % d == 0}:
            ok = False
        for k in range(1, 6):
            if gcd(k * a, k * b) != k * gcd(a, b):
                ok = False
check("cours II : lemme clé, dernier reste non nul = PGCD, diviseurs communs = diviseurs du PGCD, (ka)∧(kb)", ok)
# Bézout par Euclide étendu (fonction du cours) + théorème de Bézout
NS = {}
codes_cours = re.findall(r"```python\n(.*?)```", COURS, re.S)
exec(codes_cours[1].split("print(")[0], NS)
ee = NS["euclide_etendu"]
ok = all(ee(a, b)[0] == gcd(a, b) and a * ee(a, b)[1] + b * ee(a, b)[2] == gcd(a, b) for a in range(0, 80) for b in range(0, 80) if a or b)
check("cours II : euclide_etendu(a, b) donne d = a∧b = au + bv (0 <= a, b < 80)", ok)
ok = all((gcd(a, b) == 1) == any(a * u + b * w == 1 for u in range(-25, 26) for w in range(-25, 26))
         for a in range(-12, 13) for b in range(-12, 13) if a or b)
check("cours III : théorème de Bézout (petites valeurs)", ok)
# Gauss et conséquences
ok = True
for a in range(1, 25):
    for b in range(-24, 25):
        for c in range(-24, 25):
            if gcd(a, b) == 1 and (b * c) % a == 0 and c % a != 0:
                ok = False
check("cours III : lemme de Gauss", ok)
ok = all(not (n % a == 0 and n % b == 0 and gcd(a, b) == 1) or n % (a * b) == 0
         for a in range(1, 16) for b in range(1, 16) for n in range(-200, 201))
check("cours III : a | n, b | n, a∧b = 1 => ab | n", ok)
ok = all(not (gcd(a, n) == 1 and gcd(b, n) == 1) or gcd(a * b, n) == 1
         for a in range(-20, 21) for b in range(-20, 21) for n in range(1, 30))
check("cours III : a∧n = b∧n = 1 => ab∧n = 1", ok)
ok = all(gcd(a, b) * lcm(a, b) == abs(a * b) for a in R for b in R if a and b)
check("cours III : (a∧b)(a∨b) = |ab|", ok)
ok = all(lcm(a, b) == min(m for m in range(1, abs(a * b) + 1) if m % a == 0 and m % b == 0)
         for a in range(1, 25) for b in range(1, 25))
check("cours II : PPCM = plus petit multiple commun > 0", ok)
ok = all(all((m % lcm(a, b) == 0) == (m % a == 0 and m % b == 0) for m in range(-300, 301))
         for a in range(1, 16) for b in range(1, 16))
check("cours II : multiples communs = multiples du PPCM", ok)
# forme irréductible : unicité
ok = True
for p in range(-15, 16):
    for q in range(1, 16):
        r = Fraction(p, q)
        formes = [(x, y) for x in range(-15, 16) for y in range(1, 16) if gcd(x, y) == 1 and Fraction(x, y) == r]
        if len(formes) != 1:
            ok = False
check("cours III : forme irréductible unique", ok)
# a∧b = d, a = da', b = db' avec a'∧b' = 1
ok = all(gcd(a // gcd(a, b), b // gcd(a, b)) == 1 for a in R for b in R if a or b)
check("cours III : quotients par le PGCD premiers entre eux", ok)
# PGCD de plusieurs entiers, de proche en proche
ok = all(gcd(gcd(a, b), c) == max(d for d in range(1, 61) if a % d == 0 and b % d == 0 and c % d == 0)
         for a in range(1, 31) for b in range(1, 31) for c in range(1, 31))
check("cours III : a∧b∧c = (a∧b)∧c", ok)
# nombres premiers
ok = all(sp.isprime(min(d for d in range(2, n + 1) if n % d == 0)) for n in range(2, 2000))
check("cours IV : le plus petit diviseur >= 2 est premier", ok)
ok = all(sp.isprime(n) or min(d for d in range(2, n + 1) if n % d == 0) ** 2 <= n for n in range(2, 2000))
check("cours IV : n composé => plus petit diviseur <= √n", ok)
ok = all(not (p * 1 and (a * b) % p == 0) or a % p == 0 or b % p == 0
         for p in sp.primerange(2, 30) for a in range(-30, 31) for b in range(-30, 31))
check("cours IV : lemme d'Euclide", ok)
ok = all(gcd(p, a) in (1, p) and ((a % p == 0) == (gcd(p, a) == p)) for p in sp.primerange(2, 40) for a in range(-50, 51))
check("cours IV : p | a ou p∧a = 1", ok)
ok = all(prod(p ** e for p, e in sp.factorint(n).items()) == n for n in range(1, 3000))
check("cours IV : décomposition (sympy) recompose n", ok)
ok = all(v(p, a * b) == v(p, a) + v(p, b) for p in (2, 3, 5, 7) for a in range(1, 80) for b in range(1, 80))
check("cours IV : v_p(ab) = v_p(a) + v_p(b)", ok)
PR = list(sp.primerange(2, 100))
ok = all((b % a == 0) == all(v(p, a) <= v(p, b) for p in PR) for a in range(1, 90) for b in range(1, 90))
check("cours IV : a | b <=> v_p(a) <= v_p(b) pour tout p", ok)
ok = all(gcd(a, b) == prod(p ** min(v(p, a), v(p, b)) for p in PR) and lcm(a, b) == prod(p ** max(v(p, a), v(p, b)) for p in PR)
         for a in range(1, 90) for b in range(1, 90))
check("cours IV : PGCD = exposants min, PPCM = exposants max", ok)
ok = all(len(sp.divisors(n)) == prod(e + 1 for e in sp.factorint(n).values()) for n in range(1, 2000))
check("cours IV : nombre de diviseurs = produit des (alpha_i + 1)", ok)
# congruences
ok = all(((a - b) % n == 0) == (a % n == b % n) for n in range(1, 12) for a in R for b in R)
check("cours V : a ≡ b [n] <=> même reste", ok)
ok = True
for n in range(1, 10):
    for a, b, c, d in itertools.product(range(-9, 10), repeat=4):
        if (a - b) % n == 0 and (c - d) % n == 0:
            if ((a + c) - (b + d)) % n or (a * c - b * d) % n or (a ** 3 - b ** 3) % n:
                ok = False
check("cours V : compatibilité somme, produit, puissance", ok)
ok = all((gcd(a, n) == 1) == any((a * u - 1) % n == 0 for u in range(n)) for n in range(2, 40) for a in range(-40, 41))
check("cours V : inverse modulo n <=> a∧n = 1", ok)
ok = all(len([u for u in range(n) if (a * u - 1) % n == 0]) == 1 for n in range(2, 40) for a in range(1, 40) if gcd(a, n) == 1)
check("cours V : inverse unique modulo n", ok)
ok = True
for n in range(2, 25):
    for a in range(1, 25):
        d = gcd(a, n)
        for b in range(0, 25):
            sols = [x for x in range(n) if (a * x - b) % n == 0]
            if b % d:
                ok &= sols == []
            else:
                n2 = n // d
                ok &= sols == [x for x in range(n) if ((a // d) * x - b // d) % n2 == 0]
check("cours V : cas a∧n = d > 1 (aucune solution si d ∤ b, sinon division par d)", ok)
ok = all(pow(a, p - 1, p) == 1 for p in sp.primerange(2, 200) for a in range(-60, 61) if a % p)
ok &= all(pow(a, p, p) == a % p for p in sp.primerange(2, 200) for a in range(-60, 61))
check("cours V : petit théorème de Fermat (p < 200, |a| <= 60)", ok)
ok = all(sorted((k * a) % p for k in range(1, p)) == list(range(1, p)) for p in sp.primerange(2, 60) for a in range(1, p))
check("cours V : k -> ka mod p permute 1..p-1 (démonstration de Fermat)", ok)

# ======================================================================
# EXEMPLES ET VALEURS DU COURS
# ======================================================================
check("cours : D(18)", divs(18) == sorted([1, 2, 3, 6, 9, 18, -1, -2, -3, -6, -9, -18]))
check("cours : n-2 | n+5 <=> n ∈ {-5,1,3,9}", [n for n in range(-300, 300) if n != 2 and (n + 5) % (n - 2) == 0] == [-5, 1, 3, 9])
check("cours : 2026 = 7×289 + 3", 2026 == 7 * 289 + 3 and divmod(2026, 7) == (289, 3))
check("cours : -17 = 5×(-4) + 3 et 17 = 5×3 + 2", -17 == 5 * (-4) + 3 and divmod(-17, 5) == (-4, 3) and 17 == 5 * 3 + 2 and 3 == 5 - 2)
check("cours : carrés modulo 3", {(n * n) % 3 for n in range(-50, 50)} == {0, 1}
      and all((3 * q + 1) ** 2 == 3 * (3 * q * q + 2 * q) + 1 and (3 * q + 2) ** 2 == 3 * (3 * q * q + 4 * q + 1) + 1 for q in range(-20, 20)))
check("cours : diviseurs de 26 et 10, 26∧10 = 2", sp.divisors(26) == [1, 2, 13, 26] and sp.divisors(10) == [1, 2, 5, 10] and gcd(26, 10) == 2)
check("cours : divisions d'Euclide 1037 / 799",
      euclide(1037, 799) == [(1037, 1, 799, 238), (799, 3, 238, 85), (238, 2, 85, 68), (85, 1, 68, 17), (68, 4, 17, 0)])
check("cours : 1037 = 17×61, 799 = 17×47", 1037 == 17 * 61 and 799 == 17 * 47 and gcd(61, 47) == 1)
check("cours : (-1037)∧799 = 17", gcd(-1037, 799) == 17)
# remontée
etapes = [85 - 68, 85 - (238 - 2 * 85), 3 * 85 - 238, 3 * (799 - 3 * 238) - 238, 3 * 799 - 10 * 238,
          3 * 799 - 10 * (1037 - 799), 13 * 799 - 10 * 1037]
check("cours : remontée 17 = 13×799 - 10×1037 (chaque ligne)", all(e == 17 for e in etapes))
check("cours : tableau d'Euclide étendu (figure) 1037, 799",
      FIG.TABLE_COURS == [[1037, None, 1, 0], [799, 1, 0, 1], [238, 3, 1, -1], [85, 2, -3, 4], [68, 1, 7, -9], [17, 4, -10, 13], [0, None, 47, -61]]
      and all(r == 1037 * u + 799 * w for r, _, u, w in FIG.TABLE_COURS))
check("cours : ligne 4 = ligne 2 - 2 × ligne 3", (238 - 2 * 85, 1 - 2 * (-3), -1 - 2 * 4) == (68, 7, -9))
check("cours : -10370 + 10387 = 17", -10370 + 10387 == 17 and 1037 * 10 == 10370 and 799 * 13 == 10387)
check("cours : 1037×47 - 799×61 = 0 et couples (-10 + 47k, 13 - 61k)", 1037 * 47 == 799 * 61
      and all(1037 * (-10 + 47 * k) + 799 * (13 - 61 * k) == 17 for k in range(-10, 11)))
check("cours : 6∨10 = 30", lcm(6, 10) == 30)
check("cours : 2×3 + 4×1 = 10 mais 2∧4 = 2", 2 * 3 + 4 * 1 == 10 and gcd(2, 4) == 2)
check("cours : 7 | 3n => 7 | n (Gauss) et 6 | 4×9 sans diviser 4 ni 9",
      all(n % 7 == 0 for n in range(-100, 100) if (3 * n) % 7 == 0) and 36 % 6 == 0 and 4 % 6 and 9 % 6)
check("cours : 4 et 6 divisent 12 mais 24 ∤ 12 ; 4∧9 = 1 ; 36", 12 % 4 == 0 and 12 % 6 == 0 and 12 % 24 and gcd(4, 9) == 1
      and all(n % 36 == 0 for n in range(-400, 400) if n % 4 == 0 and n % 9 == 0))
check("cours : 1037/799 = 61/47 irréductible", Fraction(1037, 799) == Fraction(61, 47) and gcd(61, 47) == 1)
check("cours : 1037∨799 = 61×799 = 48 739", lcm(1037, 799) == 61 * 799 == 48739 == 1037 * 799 // 17)
# 15x + 21y = 9
sols = sorted((x, y) for x in range(-60, 61) for y in range(-60, 61) if 15 * x + 21 * y == 9)
attendu = sorted((2 + 7 * k, -1 - 5 * k) for k in range(-20, 20) if -60 <= 2 + 7 * k <= 60 and -60 <= -1 - 5 * k <= 60)
check("cours : 15x + 21y = 9 <=> (2 + 7k, -1 - 5k) (recherche exhaustive)", sols == attendu)
check("cours : 15∧21 = 3, 5×2 + 7×(-1) = 3", gcd(15, 21) == 3 and 5 * 2 + 7 * (-1) == 3 and 10 - 7 == 3)
check("cours : figure droite 5x + 7y = 3", FIG.DIOPH_COURS == {"a": 5, "b": 7, "c": 3, "x0": 2, "y0": -1}
      and all(5 * x + 7 * y == 3 for x, y in [(-5, 4), (2, -1), (9, -6)]))
# 10, 14, 35
check("cours : 10, 14, 35 deux à deux non premiers entre eux", (gcd(10, 14), gcd(10, 35), gcd(14, 35)) == (2, 5, 7))
check("cours : 10∧14∧35 = 1", gcd(gcd(10, 14), 35) == 1)
check("cours : 2 = 3×10 - 2×14, 1 = 18×2 - 35, 1 = 54×10 - 36×14 - 35",
      3 * 10 - 2 * 14 == 2 and 18 * 2 - 35 == 1 and 54 * 10 - 36 * 14 - 35 == 1)
check("cours : 1 n'est pas premier, 2 seul premier pair", not premier(1) and [p for p in sp.primerange(2, 10000) if p % 2 == 0] == [2])
check("cours : 221 = 13×17, √221 < 15, 223 premier", 221 == 13 * 17 and 15 ** 2 > 221 and premier(223)
      and all(223 % p for p in (2, 3, 5, 7, 11, 13)) and 17 ** 2 > 223 and 13 ** 2 < 223)
check("cours : 11² = 121 > 100 ; 25 premiers <= 100", 11 ** 2 == 121 and len(list(sp.primerange(2, 101))) == 25)
check("cours : crible jusqu'à 100 = multiples de 2, 3, 5, 7 rayés",
      [n for n in range(2, 101) if all(n == p or n % p for p in (2, 3, 5, 7))] == list(sp.primerange(2, 101)))
check("cours : 2×3×5×7×11×13 + 1 = 30 031 = 59 × 509", 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509 and premier(59) and premier(509))
check("cours : 3960 = 2³ × 3² × 5 × 11 = 40 × 99 = 8 × 495", sp.factorint(3960) == {2: 3, 3: 2, 5: 1, 11: 1}
      and 40 * 99 == 3960 and 4 * 10 == 40 and 9 * 11 == 99 and 8 * 495 == 3960 and 2 * 2 == 4 and 2 * 5 == 10 and 3 * 3 == 9)


def feuilles(arbre):
    if isinstance(arbre, int):
        return [arbre]
    n, (g, d) = arbre
    fg, fd = feuilles(g), feuilles(d)
    return fg + fd if prod(fg) * prod(fd) == n else [None]


f_arbre = feuilles(FIG.ARBRE)
check("figure arbre : produits des nœuds et feuilles premières", None not in f_arbre and sorted(f_arbre) == [2, 2, 2, 3, 3, 5, 11]
      and all(premier(x) for x in f_arbre))
check("cours : valuations de 3960", (v(2, 3960), v(3, 3960), v(5, 3960), v(11, 3960), v(7, 3960)) == (3, 2, 1, 1, 0))
check("cours : 1050 = 2 × 3 × 5² × 7", sp.factorint(1050) == {2: 1, 3: 1, 5: 2, 7: 1})
check("cours : 3960∧1050 = 30, 3960∨1050 = 138 600", gcd(3960, 1050) == 30 and lcm(3960, 1050) == 138600
      and 2 ** 3 * 3 ** 2 * 5 ** 2 * 7 * 11 == 138600)
check("cours : 30 × 138 600 = 4 158 000 = 3960 × 1050", 30 * 138600 == 4158000 == 3960 * 1050)
check("cours : 72 a 12 diviseurs 2^i 3^j", sorted(2 ** i * 3 ** j for i in range(4) for j in range(3)) == sp.divisors(72) and len(sp.divisors(72)) == 12)
check("figure treillis : 12∧18 = 6, 12∨18 = 36, diviseurs communs 1, 2, 3, 6",
      gcd(12, 18) == 6 and lcm(12, 18) == 36 and [d for d in sp.divisors(72) if 12 % d == 0 and 18 % d == 0] == [1, 2, 3, 6]
      and 12 == 2 ** 2 * 3 and 18 == 2 * 3 ** 2)
check("figure horloge : 5 + 9 = 14 ≡ 2 [12]", (5 + 9) % 12 == 2)
check("cours : 2026 = 3 × 675 + 1, 2³ ≡ -1 [9], 2^2026 ≡ 7 [9]", 2026 == 3 * 675 + 1 and (8 + 1) % 9 == 0 and pow(2, 2026, 9) == 7 and (-2) % 9 == 7)
check("cours : 2026 ≡ 2 + 0 + 2 + 6 = 10 ≡ 1 [9]", 2026 % 9 == 1 and (2 + 0 + 2 + 6) % 9 == 1
      and all(n % 9 == sum(map(int, str(n))) % 9 and n % 3 == sum(map(int, str(n))) % 3 for n in range(0, 5000)))
check("cours : 12 ≡ 2 [10], 6 ≢ 1 [10], 4×5 ≡ 0 [10]", (12 - 2) % 10 == 0 and (6 - 1) % 10 and (4 * 5) % 10 == 0)
check("cours : 8x ≡ 5 [27] : Euclide, inverse 17, x ≡ 4",
      euclide(27, 8) == [(27, 3, 8, 3), (8, 2, 3, 2), (3, 1, 2, 1), (2, 2, 1, 0)]
      and 3 - 2 == 1 and 3 - (8 - 2 * 3) == 1 and 3 * 3 - 8 == 1 and 3 * (27 - 3 * 8) - 8 == 1 and 3 * 27 - 10 * 8 == 1
      and (-10) % 27 == 17 and pow(8, -1, 27) == 17 and (17 * 5) % 27 == 4 and 85 % 27 == 4
      and [x for x in range(27) if (8 * x - 5) % 27 == 0] == [4] and 8 * 4 == 27 + 5)
check("cours : puissances de 3 modulo 7 : 3, 2, 6, 4, 5, 1 ; 2^6 = 64 = 9×7 + 1",
      [pow(3, k, 7) for k in range(1, 7)] == [3, 2, 6, 4, 5, 1] and 64 == 9 * 7 + 1)
check("figure Fermat : k -> 3k mod 7 est une permutation", sorted((3 * k) % 7 for k in range(1, 7)) == [1, 2, 3, 4, 5, 6]
      and pow(3, 6, 7) == 1 and (pow(3, 6) * factorial(6) - factorial(6)) % 7 == 0)
check("cours : 2026 = 12 × 168 + 10, 1024 = 13 × 78 + 10, 2^2026 ≡ 10 [13]",
      2026 == 12 * 168 + 10 and 1024 == 13 * 78 + 10 and pow(2, 2026, 13) == 10 and sp.n_order(2, 13) == 12)
check("cours : 341 = 11 × 31 et 2^340 ≡ 1 [341]", 341 == 11 * 31 and pow(2, 340, 341) == 1 and not premier(341))

# programmes du cours : exécution et comparaison avec les blocs console
consoles_cours = re.findall(r"```console\n(.*?)```", COURS, re.S)
check("cours : 4 programmes et 4 sorties", len(codes_cours) == 4 and len(consoles_cours) == 4)
for k, (c, s) in enumerate(zip(codes_cours, consoles_cours)):
    check(f"cours : programme {k + 1} exécuté, sortie = bloc console", executer(c) == s.strip())
check("cours : sorties attendues", [s.strip() for s in consoles_cours] == ["(289, 3)\n(-4, 3)\n-4 3", "(17, -10, 13)",
                                                                          "[2, 3, 5, 7, 11, 13, 17, 19]\n25\n168", "10\n10"])
NS2 = {}
exec(codes_cours[3].split("print(")[0], NS2)
pm = NS2["puissance_mod"]
check("cours : puissance_mod = pow (exhaustif, n >= 2)", all(pm(a, k, n) == pow(a, k, n) for a in range(0, 30) for k in range(0, 60) for n in range(2, 25)))
NS3 = {}
exec(codes_cours[2].split("print(")[0], NS3)
check("cours : crible(n) = nombres premiers <= n", all(NS3["crible"](n) == list(sp.primerange(2, n + 1)) for n in range(2, 400)))

# ======================================================================
# FICHE
# ======================================================================
check("fiche : 6 | 4×9, 6 ∤ 4, 6 ∤ 9 ; 4, 6 | 12, 24 ∤ 12", 36 % 6 == 0 and 4 % 6 and 9 % 6 and 12 % 24)
check("fiche : 12 ≡ 2 [10] mais 6 ≢ 1 [10] ; 341", (12 - 2) % 10 == 0 and (6 - 1) % 10 and pow(2, 340, 341) == 1)

# ======================================================================
# EXERCICE nouveau-1
# ======================================================================
check("n1 Q1 : 2026 = 9×225 + 1, -2026 = 9×(-226) + 8", divmod(2026, 9) == (225, 1) and divmod(-2026, 9) == (-226, 8)
      and 9 * 225 == 2025 and 9 * 226 == 2034)
check("n1 Q1 : -2026 = 9×(-225) - 1 (vrai, mais reste négatif)", 9 * (-225) - 1 == -2026)
ok = all(divmod(-a, b) == ((-(a // b) - 1, b - a % b) if a % b else (-(a // b), 0)) for a in range(-300, 300) for b in range(1, 20))
check("n1 Q1 : -a = b(-q-1) + (b-r) si r > 0 (exhaustif)", ok)
check("n1 Q2 : quotient = reste par 23 <=> a = 24q, q <= 22",
      [a for a in range(0, 2000) if divmod(a, 23)[0] == divmod(a, 23)[1]] == [24 * q for q in range(23)] and 24 * 22 == 528)
check("n1 Q2 : 552 = 23×24 + 0", divmod(552, 23) == (24, 0))
ok = all(divmod(n * n + 5 * n + 9, n + 2) == ((n + 3, 3) if n >= 2 else {0: (4, 1), 1: (5, 0)}[n]) for n in range(0, 500))
check("n1 Q3 : division de n² + 5n + 9 par n + 2", ok and (2 * 4 + 1, 3 * 5) == (9, 15))
check("n1 Q4 : n + 2 | n² + 5n + 9 <=> n ∈ {-5,-3,-1,1}",
      [n for n in range(-500, 500) if n != -2 and (n * n + 5 * n + 9) % (n + 2) == 0] == [-5, -3, -1, 1]
      and [(n + 2, n * n + 5 * n + 9) for n in (-5, -3, -1, 1)] == [(-3, 9), (-1, 3), (1, 5), (3, 15)])
check("n1 Q5 : a et 2a + 3 se divisent <=> a ∈ {-3, -1}",
      [a for a in range(-500, 500) if a != 0 and 2 * a + 3 != 0 and (2 * a + 3) % a == 0 and a % (2 * a + 3) == 0] == [-3, -1])
check("figure n1 : graduations et restes", 2025 == 9 * 225 and 2034 == 9 * 226 and -2034 == 9 * -226 and -2025 == 9 * -225
      and 2026 - 2025 == 1 and -2026 - (-2034) == 8)

# ======================================================================
# EXERCICE nouveau-2
# ======================================================================
check("n2 Q1 : divisions d'Euclide 1560 / 559",
      euclide(1560, 559) == [(1560, 2, 559, 442), (559, 1, 442, 117), (442, 3, 117, 91), (117, 1, 91, 26), (91, 3, 26, 13), (26, 2, 13, 0)])
check("n2 Q1 : 1560 = 13 × 120, 559 = 13 × 43, 43 premier ∤ 120", 1560 == 13 * 120 and 559 == 13 * 43 and premier(43) and 120 % 43)
check("n2 Q2 : tableau (figure)", FIG.TABLE_EX2 == [[1560, None, 1, 0], [559, 2, 0, 1], [442, 1, 1, -2], [117, 3, -1, 3],
                                                  [91, 1, 4, -11], [26, 3, -5, 14], [13, 2, 19, -53], [0, None, -43, 120]]
      and all(r == 1560 * u + 559 * w for r, _, u, w in FIG.TABLE_EX2))
check("n2 Q2 : calculs des lignes", (1 - 2 * 0, 0 - 2 * 1, 0 - 1 * 1, 1 - 1 * (-2), 1 - 3 * (-1), -2 - 3 * 3, -1 - 4, 3 - (-11),
                                     4 - 3 * (-5), -11 - 3 * 14) == (1, -2, -1, 3, 4, -11, -5, 14, 19, -53))
check("n2 Q2 : 1560×19 = 29 640, 559×53 = 29 627, différence 13", 1560 * 19 == 29640 and 559 * 53 == 29627 and 29640 - 29627 == 13)
check("n2 Q2 : ligne 4 : 6 240 - 6 149 = 91", 1560 * 4 == 6240 and 559 * 11 == 6149 and 6240 - 6149 == 91)
check("n2 Q3a : a∨b = 67 080, 559/1560 = 43/120", lcm(1560, 559) == 67080 == 120 * 559 and Fraction(559, 1560) == Fraction(43, 120) and gcd(43, 120) == 1)
check("n2 Q3b : 46 800∧16 770 = 390", 46800 == 30 * 1560 and 16770 == 30 * 559 and gcd(46800, 16770) == 390)
check("n2 Q4a : 1560∧86 = 2, 559∧86 = 43 et divisions", gcd(1560, 86) == 2 and gcd(559, 86) == 43
      and euclide(1560, 86) == [(1560, 18, 86, 12), (86, 7, 12, 2), (12, 6, 2, 0)] and euclide(559, 86) == [(559, 6, 86, 43), (86, 2, 43, 0)])
check("n2 Q4a : 13∧86 = 1, 86 = 6×13 + 8, 1560∧559∧86 = 1", gcd(13, 86) == 1 and 86 == 6 * 13 + 8 and gcd(gcd(1560, 559), 86) == 1)
check("n2 Q4b : restes de k×86 modulo 13 : 8, 3, 11, 6, 1", [(k * 86) % 13 for k in range(1, 6)] == [8, 3, 11, 6, 1]
      and 5 * 86 == 430 == 33 * 13 + 1)
check("n2 Q4b : 1 = -627 a + 1749 b + 5 c", -627 * 1560 + 1749 * 559 + 5 * 86 == 1 and 33 * 19 == 627 and 33 * 53 == 1749
      and -627 * 1560 == -978120 and 1749 * 559 == 977691 and -978120 + 977691 == -429)

# ======================================================================
# EXERCICE nouveau-3
# ======================================================================
check("n3 Q1 : décompositions", sp.factorint(2700) == {2: 2, 3: 3, 5: 2} and sp.factorint(3150) == {2: 1, 3: 2, 5: 2, 7: 1}
      and 2700 == 2 * 1350 and 1350 == 2 * 675 and 675 == 27 * 25 and 3150 == 2 * 1575 and 1575 == 9 * 175 and 175 == 25 * 7)
check("n3 Q1 : tableau des valuations (et figure)", all(v(p, 2700) == FIG.VAL_A[p] and v(p, 3150) == FIG.VAL_B[p] for p in (2, 3, 5, 7))
      and FIG.VAL_A == {2: 2, 3: 3, 5: 2, 7: 0} and FIG.VAL_B == {2: 1, 3: 2, 5: 2, 7: 1})
check("n3 Q2 : 450 et 18 900, produit 8 505 000", gcd(2700, 3150) == 450 == 2 * 9 * 25 and lcm(2700, 3150) == 18900 == 4 * 27 * 25 * 7
      and 450 * 18900 == 8505000 == 2700 * 3150)
check("n3 Q3 : 36 diviseurs, 18 communs, 8 carrés", len(sp.divisors(2700)) == 36 and len(sp.divisors(450)) == 18
      and [d for d in sp.divisors(2700) if isqrt(d) ** 2 == d] == [1, 4, 9, 25, 36, 100, 225, 900]
      and len([d for d in sp.divisors(2700) if 3150 % d == 0]) == 18)
check("n3 Q4 : plus petit k (carré) = 3, plus petit l (cube) = 10",
      min(k for k in range(1, 1000) if isqrt(2700 * k) ** 2 == 2700 * k) == 3 and 3 * 2700 == 8100 == 90 ** 2
      and min(l for l in range(1, 1000) if round((2700 * l) ** (1 / 3)) ** 3 == 2700 * l) == 10 and 10 * 2700 == 27000 == 30 ** 3)
check("n3 Q5 : a | b², b ∤ a²", (3150 ** 2) % 2700 == 0 and (2700 ** 2) % 3150 != 0 and sp.factorint(3150 ** 2) == {2: 2, 3: 4, 5: 4, 7: 2})

# ======================================================================
# EXERCICE nouveau-4
# ======================================================================
check("n4 Q1 : 7^4 = 2401 ≡ 1 [100], 2026 = 4×506 + 2, 7^2026 ≡ 49 [100]",
      7 ** 4 == 2401 and 2401 % 100 == 1 and 2026 == 4 * 506 + 2 and pow(7, 2026, 100) == 49)
check("n4 Q2 : 7 | 3^(2n+1) + 2^(n+2) (n <= 300)", all((3 ** (2 * n + 1) + 2 ** (n + 2)) % 7 == 0 for n in range(0, 301)) and 9 % 7 == 2)
check("n4 Q3a : 1001 = 7×11×13", 7 * 11 == 77 and 77 * 13 == 1001)


def tranches(N):
    s, k = 0, 0
    while N:
        s += (-1) ** k * (N % 1000)
        N //= 1000
        k += 1
    return s


check("n4 Q3b : critère des tranches (exhaustif jusqu'à 2·10^5 + aléatoires)",
      all((N - tranches(N)) % 1001 == 0 for N in list(range(0, 200001)) + [10 ** 12 + 12345, 98765432123456789]))
check("n4 Q3c : 314159265 : 265 - 159 + 314 = 420, divisible par 7 seulement",
      tranches(314159265) == 420 == 265 - 159 + 314 and 420 == 7 * 60 and 420 == 11 * 38 + 2 and 420 == 13 * 32 + 4
      and 314159265 % 7 == 0 and 314159265 % 11 == 2 and 314159265 % 13 == 4)
check("n4 Q4a : carrés modulo 8", [(x * x) % 8 for x in range(8)] == [0, 1, 4, 1, 0, 1, 4, 1] and 25 == 3 * 8 + 1 and 36 == 4 * 8 + 4)
sommes = sorted({a + b + c for a in (0, 1, 4) for b in (0, 1, 4) for c in (0, 1, 4)})
check("n4 Q4b : sommes de trois carrés {0,1,2,3,4,5,6,8,9,12}, jamais ≡ 7 [8]",
      sommes == [0, 1, 2, 3, 4, 5, 6, 8, 9, 12] and 7 not in {s % 8 for s in sommes})
trois_carres = {a * a + b * b + c * c for a in range(0, 46) for b in range(0, 46) for c in range(0, 46)}
check("n4 Q4b : aucun n ≡ 7 [8] (n <= 2025) n'est somme de 3 carrés ; 2023 = 8×252 + 7",
      all(n not in trois_carres for n in range(7, 2026, 8)) and 2023 == 8 * 252 + 7)

# ======================================================================
# EXERCICE nouveau-5
# ======================================================================
check("n5 Q1 : Euclide 391 / 323", euclide(391, 323) == [(391, 1, 323, 68), (323, 4, 68, 51), (68, 1, 51, 17), (51, 3, 17, 0)])
check("n5 Q1 : 323 = 17×19, 391 = 17×23, 612 = 17×36", 323 == 17 * 19 and 391 == 17 * 23 and 612 == 17 * 36 and gcd(323, -391) == 17)
check("n5 Q2 : 23 = 19 + 4, 19 = 4×4 + 3, 4 = 3 + 1 ; 1 = 5×23 - 6×19",
      euclide(23, 19) == [(23, 1, 19, 4), (19, 4, 4, 3), (4, 1, 3, 1), (3, 3, 1, 0)] and 5 * 23 - 6 * 19 == 1
      and 4 - 3 == 1 and 5 * 4 - 19 == 1 and 5 * (23 - 19) - 19 == 1 and 19 * (-6) - 23 * (-5) == 1)
check("n5 Q2 : (-216, -180) solution, (14, 10) = (-216, -180) + 10 × (23, 19)",
      323 * (-216) - 391 * (-180) == 612 and (-216 + 230, -180 + 190) == (14, 10) and 19 * 14 - 23 * 10 == 36 and 266 - 230 == 36)
sols5 = sorted((x, y) for x in range(-300, 301) for y in range(-300, 301) if 323 * x - 391 * y == 612)
check("n5 Q3 : solutions (14 + 23k, 10 + 19k) (recherche exhaustive)",
      sols5 == sorted((14 + 23 * k, 10 + 19 * k) for k in range(-40, 40) if -300 <= 14 + 23 * k <= 300 and -300 <= 10 + 19 * k <= 300))
check("n5 Q3 : avec x = x0 + 391k on n'aurait qu'une solution sur 17", 391 == 17 * 23)
check("n5 Q4 : points entiers du carré [0;100]² (et figure)",
      [(x, y) for x, y in sols5 if 0 <= x <= 100 and 0 <= y <= 100] == [(14, 10), (37, 29), (60, 48), (83, 67)] == FIG.POINTS_EX5)
check("n5 Q4 : bornes 86/23 ≈ 3,7 et 90/19 ≈ 4,7", 3 < 86 / 23 < 4 and round(86 / 23, 1) == 3.7 and 4 < 90 / 19 < 5 and round(90 / 19, 1) == 4.7)

# ======================================================================
# EXERCICE nouveau-6
# ======================================================================
check("n6 Q1 : d_n ∈ {1, 5}, = 5 <=> n ≡ 1 [5] (n <= 2000)", all(gcd(2 * n + 3, n + 4) == (5 if n % 5 == 1 else 1) for n in range(0, 2001))
      and (2 * 7 + 3) - 2 * (7 + 4) == -5 and gcd(3, 4) == 1)
check("n6 Q1 : fraction irréductible <=> n ≢ 1 [5]",
      all((Fraction(2 * n + 3, n + 4).denominator == n + 4) == (n % 5 != 1) for n in range(0, 500)))
ok = all(gcd(a + b, a * b) == 1 for a in range(-60, 61) for b in range(-60, 61) if gcd(a, b) == 1 and (a or b) and (a + b or a * b))
check("n6 Q2 : a∧b = 1 => (a+b)∧ab = 1", ok)
# théorème des racines rationnelles, vérifié sur des polynômes aléatoires
import random
random.seed(464)
ok = True
X = sp.symbols("X")
for _ in range(300):
    d = random.randint(1, 4)
    coeffs = [random.randint(-12, 12) for _ in range(d + 1)]
    if coeffs[0] == 0 or coeffs[-1] == 0:
        continue
    P = sp.Poly(coeffs, X)
    for r in sp.roots(P, filter="Q"):
        r = sp.Rational(r)
        if coeffs[-1] % r.p != 0 or coeffs[0] % r.q != 0:
            ok = False
check("n6 Q3 : p | a0 et q | ad pour toute racine rationnelle p/q (300 polynômes)", ok)
P6 = 3 * X ** 3 + X ** 2 + X - 2
cands = sorted({sp.Rational(s * p, q) for s in (1, -1) for p in (1, 2) for q in (1, 3)})
check("n6 Q4 : candidats et valeurs", {c: P6.subs(X, c) for c in cands} == {
    1: 3, -1: -5, 2: 28, -2: -24, sp.Rational(1, 3): sp.Rational(-13, 9), sp.Rational(-1, 3): sp.Rational(-7, 3),
    sp.Rational(2, 3): 0, sp.Rational(-2, 3): sp.Rational(-28, 9)})
check("n6 Q4 : P = (3X - 2)(X² + X + 1), seule racine rationnelle 2/3",
      sp.expand((3 * X - 2) * (X ** 2 + X + 1) - P6) == 0 and sp.discriminant(X ** 2 + X + 1, X) == -3
      and list(sp.roots(sp.Poly(P6, X), filter="Q")) == [sp.Rational(2, 3)]
      and sp.Rational(8, 9) + sp.Rational(4, 9) + sp.Rational(6, 9) - 2 == 0)
check("n6 Q5 : √n rationnel <=> n carré (n <= 3000) ; √12 et ∛2 irrationnels",
      all(sp.sqrt(n).is_rational == (isqrt(n) ** 2 == n) for n in range(0, 3001)) and not sp.sqrt(12).is_rational
      and not sp.cbrt(2).is_rational and 9 < 12 < 16 and all(c ** 3 != 2 for c in (1, -1, 2, -2)))
check("n6 attention : 4/6 = 2/3 racine de 3x - 2 mais 4 ∤ -2", Fraction(4, 6) == Fraction(2, 3) and (-2) % 4 != 0)
check("figure n6 : barres d_n, n = 0..19", [gcd(2 * n + 3, n + 4) for n in range(20)] == [5 if n % 5 == 1 else 1 for n in range(20)])

# ======================================================================
# EXERCICE nouveau-7
# ======================================================================
check("n7 Q1 : inversibles modulo 12 : 1, 5, 7, 11, chacun son propre inverse",
      [a for a in range(1, 12) if gcd(a, 12) == 1] == [1, 5, 7, 11] and all((a * a) % 12 == 1 for a in (1, 5, 7, 11))
      and 25 == 2 * 12 + 1 and 49 == 4 * 12 + 1 and 121 == 10 * 12 + 1 and not any((4 * u) % 12 == 1 for u in range(12)))
check("n7 Q2 : 11² = 121 = 4×30 + 1, 11x ≡ 7 [30] <=> x ≡ 17", 121 == 4 * 30 + 1 and [x for x in range(30) if (11 * x - 7) % 30 == 0] == [17]
      and 77 % 30 == 17 and 11 * 17 == 187 == 6 * 30 + 7)
check("n7 Q3a : 12x ≡ 18 [30] <=> x ≡ 4 [5] (et figure)", [x for x in range(30) if (12 * x - 18) % 30 == 0] == [4, 9, 14, 19, 24, 29] == FIG.SOL_EX7
      and all(((12 * x - 18) % 30 == 0) == ((2 * x - 3) % 5 == 0) == (x % 5 == 4) for x in range(-200, 200)) and (2 * 3) % 5 == 1 and 9 % 5 == 4
      and 12 * 4 == 48 == 30 + 18 and gcd(12, 30) == 6)
check("n7 Q3b : 12x ≡ 20 [30] sans solution", not any((12 * x - 20) % 30 == 0 for x in range(30)) and 20 % 6)
check("n7 Q4a : N ≡ 4 [9], N ≡ 6 [14] <=> N ≡ 76 [126] ; N ∈ {76, 202}",
      all(((N % 9 == 4) and (N % 14 == 6)) == (N % 126 == 76) for N in range(-1000, 1000))
      and [N for N in range(300) if N % 9 == 4 and N % 14 == 6] == [76, 202]
      and 9 * 11 == 99 == 7 * 14 + 1 and 22 % 14 == 8 and 4 + 9 * 8 == 76 and 9 * 14 == 126
      and 76 == 8 * 9 + 4 == 5 * 14 + 6)
check("n7 Q4b : N = 202", [N for N in (76, 202) if N % 5 == 2] == [202] and 76 == 15 * 5 + 1 and 202 == 40 * 5 + 2)

# ======================================================================
# EXERCICE nouveau-8
# ======================================================================
check("n8 Q1 : 3^2026 ≡ 8 [17] et étapes", pow(3, 2026, 17) == 8 and 2026 == 16 * 126 + 10 and 81 == 4 * 17 + 13
      and pow(3, 8, 17) == 16 and pow(3, 10, 17) == 8 and (-9) % 17 == 8 and (-4) ** 2 == 16)
check("figure n8 : puissances de 3 modulo 17", FIG.PUISS_3_MOD_17 == [pow(3, k, 17) for k in range(16)]
      and sorted(FIG.PUISS_3_MOD_17) == list(range(1, 17)) and sp.n_order(3, 17) == 16)
check("n8 Q2 : 2730 = 2·3·5·7·13, p - 1 | 12", 2730 == 2 * 3 * 5 * 7 * 13 and all(12 % (p - 1) == 0 for p in (2, 3, 5, 7, 13)))
check("n8 Q2 : 2730 | n^13 - n (|n| <= 500)", all((n ** 13 - n) % 2730 == 0 for n in range(-500, 501)))
check("n8 Q2 : 2^13 - 2 = 8190 non divisible par 11", 2 ** 13 - 2 == 8190 and 8190 % 11 != 0 and 12 % 10 != 0)
check("n8 Q3 : 7 | 2222^5555 + 5555^2222", (pow(2222, 5555, 7) + pow(5555, 2222, 7)) % 7 == 0
      and 2222 == 7 * 317 + 3 and 5555 == 7 * 793 + 4 and 5555 == 6 * 925 + 5 and 243 == 7 * 34 + 5 and 2222 == 6 * 370 + 2
      and pow(3, 5555, 7) == 5 and pow(4, 2222, 7) == 2)
check("n8 Q4 : a^(p-2) inverse de a modulo p", all((a * pow(a, p - 2, p)) % p == 1 for p in sp.primerange(3, 100) for a in range(1, p)))
check("n8 Q4b : 5^21 ≡ 14 [23] et étapes ; x ≡ 19", pow(5, 21, 23) == 14 and 25 % 23 == 2 and 256 == 11 * 23 + 3 and 21 == 16 + 4 + 1
      and (3 * 4 * 5) % 23 == 14 and 5 * 14 == 70 == 3 * 23 + 1 and 42 % 23 == 19 and 5 * 19 == 95 == 4 * 23 + 3
      and [x for x in range(23) if (5 * x - 3) % 23 == 0] == [19])

# ======================================================================
# EXERCICE nouveau-9
# ======================================================================
check("n9 Q1 : nombre de multiples de m dans [1, n] = n // m", all(len([k for k in range(1, n + 1) if k % m == 0]) == n // m
                                                                    for n in range(1, 120) for m in range(1, 40)))
ok = all(v(p, factorial(n)) == sum(v(p, k) for k in range(1, n + 1)) == sum(n // p ** j for j in range(1, 20))
         for p in (2, 3, 5, 7, 11) for n in range(1, 200))
check("n9 Q2 : formule de Legendre (p <= 11, n < 200)", ok)
check("n9 Q3 : v2(20!) = 18 = 10 + 5 + 2 + 1", v(2, factorial(20)) == 18 and [20 // 2 ** j for j in range(1, 6)] == [10, 5, 2, 1, 0])
check("figure n9 : hauteurs des colonnes = v2(k)", all(FIG.v2(k) == v(2, k) for k in range(1, 21)))
check("n9 Q3 : v5(2026!) = 505 = 405 + 81 + 16 + 3", v(5, factorial(2026)) == 505 and [2026 // 5 ** j for j in range(1, 6)] == [405, 81, 16, 3, 0]
      and 5 ** 5 == 3125)
sys.set_int_max_str_digits(0)
s2026 = str(factorial(2026))
check("n9 Q3 : 2026! se termine par 505 zéros, v2 >= 1013", len(s2026) - len(s2026.rstrip("0")) == 505 and v(2, factorial(2026)) >= 1013)
ok = all(floor(2 * x) - 2 * floor(x) in (0, 1) for x in [Fraction(k, 37) for k in range(-500, 500)])
check("n9 Q4a : ⌊2x⌋ - 2⌊x⌋ ∈ {0, 1}", ok)
ok = True
for n in range(1, 120):
    c = comb(2 * n, n)
    for p in sp.primerange(2, 2 * n + 1):
        vp = v(p, c)
        terms = [(2 * n) // p ** j - 2 * (n // p ** j) for j in range(1, 30)]
        e = max(j for j in range(0, 30) if p ** j <= 2 * n)
        if vp != sum(terms) or any(t not in (0, 1) for t in terms) or p ** vp > 2 * n or vp > e:
            ok = False
        if any(t for j, t in enumerate(terms, start=1) if p ** j > 2 * n):
            ok = False
check("n9 Q4b : v_p(C(2n,n)) = Σ termes ∈ {0,1}, p^v <= 2n (n < 120)", ok)


def L_n(n):
    return prod(p ** max(j for j in range(0, 40) if p ** j <= 2 * n) for p in sp.primerange(2, 2 * n + 1))


ok = all(L_n(n) % k == 0 for n in range(1, 80) for k in range(1, 2 * n + 1)) and all(L_n(n) % comb(2 * n, n) == 0 for n in range(1, 150))
ok &= all(L_n(n) == lcm(*range(1, 2 * n + 1)) for n in range(1, 80))
check("n9 Q5 : 1..2n divisent L_n, C(2n,n) | L_n, L_n = PPCM(1..2n)", ok)
check("n9 Q5 : n = 5 : L_5 = 2520 = 10 × 252", L_n(5) == 2520 == 2 ** 3 * 3 ** 2 * 5 * 7 and comb(10, 5) == 252 and 2520 == 10 * 252)

# ======================================================================
# EXERCICE nouveau-10
# ======================================================================
ok = all(any(p % 4 == 3 for p in sp.factorint(N)) for N in range(3, 20000, 4))
ok &= all(all(p % 2 == 1 for p in sp.factorint(N)) for N in range(3, 20000, 4))
check("n10 Q1 : tout N ≡ 3 [4] a un facteur premier impair ≡ 3 [4] (N < 20 000)", ok)
check("n10 Q2 : N = 4×3 - 1 = 11 ≥ 11 et ≡ 3 [4] ; 4·3·7·11·19 - 1 a un facteur ≡ 3 [4] hors liste",
      4 * 3 - 1 == 11 and (4 * 3 * 7 * 11 * 19 - 1) % 4 == 3
      and any(p % 4 == 3 and p not in (3, 7, 11, 19) for p in sp.factorint(4 * 3 * 7 * 11 * 19 - 1)))
check("n10 attention : 21 = 3 × 7 ≡ 1 [4] sans facteur ≡ 1 [4]", 21 % 4 == 1 and all(p % 4 == 3 for p in sp.factorint(21)))
F = [2 ** (2 ** n) + 1 for n in range(9)]
check("n10 Q3 : F0..F4 = 3, 5, 17, 257, 65537 premiers ; F5 = 641 × 6700417",
      F[:5] == [3, 5, 17, 257, 65537] and all(premier(x) for x in F[:5]) and F[5] == 4294967297 == 641 * 6700417)
check("n10 Q3a : F0⋯F(n-1) = Fn - 2 (n <= 8)", all(prod(F[:n]) == F[n] - 2 for n in range(1, 9)))
check("n10 Q3b : Fm∧Fn = 1 (m < n <= 8)", all(gcd(F[m], F[n]) == 1 for m in range(9) for n in range(m + 1, 9)))
check("n10 Q4 : n! + k composé, divisible par k (2 <= k <= n <= 12)",
      all((factorial(n) + k) % k == 0 and not premier(factorial(n) + k) for n in range(2, 13) for k in range(2, n + 1)))
check("n10 Q4 et figure : 719 et 727 premiers, 720..726 composés, 722..726 divisibles par 2..6, 721 = 7 × 103",
      premier(719) and premier(727) and not any(premier(n) for n in range(720, 727)) and factorial(6) == 720
      and all((720 + k) % k == 0 for k in range(2, 7)) and 721 == 7 * 103 and 720 % 2 == 0)
check("n10 attention : 113 et 127 premiers consécutifs", premier(113) and premier(127) and not any(premier(n) for n in range(114, 127))
      and sp.nextprime(89) == 97 and 97 - 89 == 8)

# ======================================================================
# EXERCICE nouveau-11
# ======================================================================
def non_realisables(a, b):
    rea = {a * x + b * y for x in range(0, a * b) for y in range(0, a * b)}
    return [n for n in range(0, 3 * a * b) if n not in rea]


nr58 = non_realisables(5, 8)
check("n11 Q1 : non réalisables pour (5, 8)", nr58 == [1, 2, 3, 4, 6, 7, 9, 11, 12, 14, 17, 19, 22, 27] and len(nr58) == 14 and max(nr58) == 27)
check("n11 Q1 : multiples de 5 et restes modulo 8", [(5 * k) % 8 for k in range(8)] == [0, 5, 2, 7, 4, 1, 6, 3])
check("figure n11 : coloriage (réalisable)", all(FIG.realisable(n) == (n not in nr58) for n in range(40)))
ok = True
for a in range(2, 13):
    for b in range(2, 13):
        if gcd(a, b) != 1:
            continue
        nr = non_realisables(a, b)
        g = a * b - a - b
        # écriture réduite unique, y >= 0 <=> réalisable, symétrie n <-> g - n
        for n in range(-60, 3 * a * b):
            ecr = [(x, (n - a * x) // b) for x in range(b) if (n - a * x) % b == 0]
            if len(ecr) != 1:
                ok = False
                continue
            if n >= 0 and ((ecr[0][1] >= 0) != (n not in nr)):
                ok = False
        if max(nr) != g or len(nr) != (a - 1) * (b - 1) // 2:
            ok = False
        if any((n in nr) == ((g - n) in nr) for n in range(0, g + 1)):
            ok = False
check("n11 Q2-Q5 : écriture réduite, critère y >= 0, g = ab - a - b, (a-1)(b-1)/2, symétrie (a, b <= 12)", ok)
check("n11 Q5 : (5,8) : g = 27, 14 ; (7,11) : 59, 30 ; paires 1/26 et 6/21", 40 - 13 == 27 and 4 * 7 // 2 == 14
      and 77 - 7 - 11 == 59 and 6 * 10 // 2 == 30 and len(non_realisables(7, 11)) == 30 and max(non_realisables(7, 11)) == 59
      and 1 in nr58 and 26 not in nr58 and 6 in nr58 and 21 not in nr58)
code11 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-11"], re.S)
cons11 = re.findall(r"```console\n(.*?)```", BLOCS["nouveau-11"], re.S)
check("n11 : programme exécuté, sortie = bloc console", len(code11) == 1 and len(cons11) == 1 and executer(code11[0]) == cons11[0].strip() == "14 27\n30 59")
check("n11 : 'à colorier' : la grille de l'énoncé est sans couleurs", "otGreenSoft" not in FIG.FIGURES["n11_grille"])

# ======================================================================
# EXERCICE nouveau-12
# ======================================================================
p, q, e = 47, 59, 17
n12, phi = p * q, (p - 1) * (q - 1)
check("n12 Q4 : n = 2773, φ = 2668, e∧φ = 1, d = 157", n12 == 2773 and phi == 2668 == 46 * 58 and gcd(e, phi) == 1
      and pow(e, -1, phi) == 157 and 17 * 157 == 2669 == phi + 1 and 2668 == 156 * 17 + 16 and 17 == 16 + 1
      and 157 * 17 - 2668 == 1 and [d for d in range(1, phi + 1) if (e * d) % phi == 1] == [157])
check("n12 Q2 : a^φ ≡ 1 [n] pour a∧n = 1", all(pow(a, phi, n12) == 1 for a in range(1, 3000) if gcd(a, n12) == 1))
check("n12 Q3 : m^(ed) ≡ m [n] pour tout m (0 <= m < n)", all(pow(m, e * 157, n12) == m for m in range(n12)))
ok = True
for pp, qq in [(3, 5), (5, 7), (7, 11), (11, 13), (3, 11)]:
    nn, ph = pp * qq, (pp - 1) * (qq - 1)
    for ee in range(2, ph):
        if gcd(ee, ph) == 1:
            dd = pow(ee, -1, ph)
            ok &= all(pow(m, ee * dd, nn) == m % nn for m in range(-nn, 2 * nn))
check("n12 Q3 : RSA correct pour tous les exposants de petits exemples", ok)
check("n12 Q5 : 2^16 = 65536 = 23 × 2773 + 1757, c = 741", 2 ** 16 == 65536 == 23 * 2773 + 1757 and 2 * 1757 == 3514
      and 3514 - 2773 == 741 and pow(2, 17, 2773) == 741 and pow(741, 157, 2773) == 2)
code12 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-12"], re.S)
cons12 = re.findall(r"```console\n(.*?)```", BLOCS["nouveau-12"], re.S)
check("n12 : programme exécuté, sortie = bloc console", len(code12) == 1 and len(cons12) == 1 and executer(code12[0]) == cons12[0].strip() == "741\n2")
Y = sp.symbols("Y")
check("n12 Q6 : p + q = 106, Δ = 144, racines 47 et 59", n12 - phi + 1 == 106 == p + q and 106 ** 2 == 11236 and 4 * 2773 == 11092
      and 11236 - 11092 == 144 == 12 ** 2 and sorted(sp.solve(Y ** 2 - 106 * Y + 2773, Y)) == [47, 59]
      and (106 + 12) // 2 == 59 and (106 - 12) // 2 == 47)
check("n12 Q6 : identité φ = n - (p + q) + 1", all((a - 1) * (b - 1) == a * b - (a + b) + 1 for a in range(-20, 20) for b in range(-20, 20)))

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    blocs = re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S)
    check(f"forme : {nom}, lignes de code et de console <= 35 caractères", all(len(l) <= 35 for c in blocs for l in c.splitlines()))
    check(f"forme : {nom}, pas de \\llbracket ni d'étoile de produit", "\\llbracket" not in tx and not re.search(r"\$[^$]*\d\s*\*\s*\d[^$]*\$", tx))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{k}" for k in range(1, 13)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques", len(set(titres)) == len(titres) == 12)
for eid, b in BLOCS.items():
    et = b.split("Étapes:")[1].split("Solution:")[0]
    nq = len(re.findall(r"^\d+\. ", b.split("Énoncé:")[1].split("Étapes:")[0], re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    check(f"forme : {eid}, autant de « ## Question » que de questions", len(re.findall(r"^## Question \d+", et, re.M)) == nq)

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
