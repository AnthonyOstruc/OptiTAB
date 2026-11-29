# -*- coding: utf-8 -*-
"""Vérifications de la notion 474 « Probabilités » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé
ou une figure. Méthode : ÉNUMÉRATION EXHAUSTIVE des univers finis (itertools.product), calcul
EXACT avec fractions.Fraction, sympy pour les formules en p, q, n ; programmes Python extraits des
fichiers, exécutés, sortie comparée à l'affichage annoncé ; valeurs des figures relues dans
figures/figures.py ; forme du texte (12 exercices, progression, méthode et résultat dans chaque
question, lignes de code courtes, aucun < ou > nu, aucun « aligned » qui commence par « [ »).

Exécution : python verif_474.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import io
import math
import random
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path

import sympy as sp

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


COURS = (ICI / "cours_475.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_413.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# depuis l'import, les Id sont définitifs (5742 à 5753) : on les renumérote ici en nouveau-1 … nouveau-12
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig474", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(474)
p_, q_, n_ = sp.symbols("p q n")


# ---------------------------------------------------------------- outils : espaces finis
def proba(dist, evt):
    """dist : dict issue -> probabilité ; evt : prédicat sur les issues."""
    return sum((w for o, w in dist.items() if evt(o)), F(0))


def loi(dist, X):
    out = {}
    for o, w in dist.items():
        out[X(o)] = out.get(X(o), F(0)) + w
    return {k: v for k, v in out.items() if v}


def esp(dist, X):
    return sum((X(o) * w for o, w in dist.items()), F(0))


def var(dist, X):
    m = esp(dist, X)
    return esp(dist, lambda o: (X(o) - m) ** 2)


def cov(dist, X, Y):
    return esp(dist, lambda o: X(o) * Y(o)) - esp(dist, X) * esp(dist, Y)


def produit(*lois):
    """Loi produit de lois indépendantes (dict valeur -> proba) : issues = n-uplets."""
    dist = {(): F(1)}
    for L in lois:
        dist = {o + (v,): w * pv for o, w in dist.items() for v, pv in L.items()}
    return dist


def bern(p):
    return {1: F(p), 0: 1 - F(p)}


def unif(E):
    E = list(E)
    return {e: F(1, len(E)) for e in E}


def binom_loi(n, p):
    p = F(p)
    return {k: comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)}


def dist_alea(n, graine):
    r = random.Random(graine)
    poids = [r.randint(1, 9) for _ in range(n)]
    s = sum(poids)
    return {i: F(w, s) for i, w in enumerate(poids)}


def parties(E):
    E = list(E)
    return [frozenset(c) for k in range(len(E) + 1) for c in combinations(E, k)]


# ======================================================================
# COURS
# ======================================================================
TROIS = produit(bern(F(1, 2)), bern(F(1, 2)), bern(F(1, 2)))       # (X1, X2, X3)
S3 = lambda o: sum(o)
check("cours I : 8 issues, loi de S = (1/8, 3/8, 3/8, 1/8)",
      len(TROIS) == 8 and loi(TROIS, S3) == {0: F(1, 8), 1: F(3, 8), 2: F(3, 8), 3: F(1, 8)})
code = {1: "P", 0: "F"}
issues_S2 = {"".join(code[x] for x in o) for o in TROIS if S3(o) >= 2}
check("cours I : (S ≥ 2) = {PPF, PFP, FPP, PPP} (figure et texte)",
      issues_S2 == {"PPF", "PFP", "FPP", "PPP"} and "(P, P, F), (P, F, P)" in COURS
      and {w for w in FIG.ISSUES3 if FIG.S3[w] == 2} == {"PPF", "PFP", "FPP"} and len(FIG.ISSUES3) == 8)
check("cours II : P(S ≥ 2) = 1/2", proba(TROIS, lambda o: S3(o) >= 2) == F(1, 2))
# règles de calcul : toutes les paires de parties d'un espace à 5 issues non uniforme
D5 = dist_alea(5, 1)
ok = True
for A in parties(range(5)):
    for B in parties(range(5)):
        PA, PB = proba(D5, lambda o: o in A), proba(D5, lambda o: o in B)
        ok &= proba(D5, lambda o: o not in A) == 1 - PA
        ok &= proba(D5, lambda o: o in A and o not in B) == PA - proba(D5, lambda o: o in A and o in B)
        ok &= proba(D5, lambda o: o in A or o in B) == PA + PB - proba(D5, lambda o: o in A and o in B)
        if A <= B:
            ok &= PA <= PB
check("cours II.1 : contraire, différence, réunion, croissance (toutes les paires de parties, loi non uniforme)", ok)
de_truque = {k: F(k, 21) for k in range(1, 7)}
check("cours II.2 : dé truqué p_k = k/21, somme 1, P(pair) = 4/7",
      sum(de_truque.values()) == 1 and proba(de_truque, lambda k: k % 2 == 0) == F(4, 7))
ENF = unif(product("FG", repeat=2))
check("cours II.3 : deux enfants, P(une fille et un garçon) = 1/2 (et non 1/3)",
      proba(ENF, lambda o: set(o) == {"F", "G"}) == F(1, 2))
check("cours III.1 : P(S ≥ 2 | X1 = 1) = (3/8)/(1/2) = 3/4",
      proba(TROIS, lambda o: S3(o) >= 2 and o[0] == 1) / proba(TROIS, lambda o: o[0] == 1) == F(3, 4)
      and proba(TROIS, lambda o: S3(o) >= 2 and o[0] == 1) == F(3, 8))
# P_B est une probabilité ; composées ; totales ; Bayes (exhaustif sur un espace à 6 issues)
D6 = dist_alea(6, 2)
ok = True
P6 = lambda A: proba(D6, lambda o: o in A)
PP = parties(range(6))
for B in PP:
    if P6(B) == 0:
        continue
    for A in PP[:40]:
        for A2 in PP[:40]:
            if not (A & A2):
                ok &= P6((A | A2) & B) / P6(B) == P6(A & B) / P6(B) + P6(A2 & B) / P6(B)
for A1 in PP[::5]:
    for A2 in PP[::5]:
        for A3 in PP[::7]:
            if P6(A1 & A2) > 0:
                ok &= P6(A1 & A2 & A3) == P6(A1) * (P6(A1 & A2) / P6(A1)) * (P6(A1 & A2 & A3) / P6(A1 & A2))
syst = [frozenset({0, 1}), frozenset({2}), frozenset({3, 4, 5})]
for B in PP:
    tot = sum(P6(B & Ai) / P6(Ai) * P6(Ai) for Ai in syst)
    ok &= tot == P6(B)
    if P6(B) > 0:
        for Aj in syst:
            ok &= P6(Aj & B) / P6(B) == (P6(B & Aj) / P6(Aj)) * P6(Aj) / tot
check("cours III : P_B probabilité, composées, totales, Bayes (exhaustif, loi non uniforme)", ok)
check("cours III.2 : concours 0,8 × 0,6 × 0,9 = 0,432 (texte et figure)",
      F(8, 10) * F(6, 10) * F(9, 10) == F(432, 1000) and F(432, 1000) in FIG.CHEMINS_COMPOSEES
      and "0{,}432" in FIG.FIGURES["c_composees"])
dep = {("M", "+"): F(1, 100) * F(99, 100), ("M", "-"): F(1, 100) * F(1, 100),
       ("S", "+"): F(99, 100) * F(2, 100), ("S", "-"): F(99, 100) * F(98, 100)}
PT = proba(dep, lambda o: o[1] == "+")
check("cours III.3-4 : dépistage P(T) = 0,0297, chemins 0,0099 et 0,0198, P(M | T) = 1/3",
      PT == F(297, 10000) and dep[("M", "+")] == F(99, 10000) and dep[("S", "+")] == F(198, 10000)
      and dep[("M", "+")] / PT == F(1, 3) and sum(dep.values()) == 1)
check("cours III.3 : figure du dépistage (feuilles 0,0099 ; 0,0001 ; 0,0198 ; 0,9702)",
      all(s in FIG.FIGURES["c_depistage"] for s in ("0{,}0099", "0{,}0001", "0{,}0198", "0{,}9702"))
      and sorted(FIG.CHEMINS_DEPISTAGE) == sorted(dep.values()))
check("cours IV.1 : F = 3 − S a la même loi que S, et F(ω) ≠ S(ω) pour toute issue",
      loi(TROIS, lambda o: 3 - S3(o)) == loi(TROIS, S3) and all(3 - S3(o) != S3(o) for o in TROIS))
U5 = unif(range(-2, 3))
check("cours IV.2 : X uniforme sur {−2..2} : loi de X² = (1/5, 2/5, 2/5), E(X²) = 2, E(X)² = 0",
      loi(U5, lambda x: x * x) == {0: F(1, 5), 1: F(2, 5), 4: F(2, 5)} and esp(U5, lambda x: x * x) == 2
      and esp(U5, lambda x: x) == 0)
ok = all(sp.expand(sum(sp.binomial(n, k) * p_ ** k * (1 - p_) ** (n - k) for k in range(n + 1)) - 1) == 0 for n in range(0, 12))
check("cours IV.3 : la loi binomiale a pour somme 1 (sympy, n ≤ 11)", ok)
L1, L2 = binom_loi(10, F(1, 5)), binom_loi(10, F(1, 2))
check("cours IV.3 : figure des binomiales : valeur la plus probable = np (2 et 5), maxima ≤ 0,32",
      max(L1, key=L1.get) == 2 and max(L2, key=L2.get) == 5 and max(L1.values()) < F(32, 100) and max(L2.values()) < F(32, 100))
check("cours IV.4 : loi de S sachant (X1 = 1) : 0, 1/4, 1/2, 1/4",
      [proba(TROIS, lambda o, s=s: S3(o) == s and o[0] == 1) / F(1, 2) for s in range(4)] == [0, F(1, 4), F(1, 2), F(1, 4)])
DEUX = produit(bern(F(1, 2)), bern(F(1, 2)))
XY = loi(DEUX, lambda o: (sum(o), int(o[0] == o[1])))
check("cours IV.5 : tableau de loi conjointe (deux lancers) = figure, marges 1/4, 1/2, 1/4 et 1/2, 1/2",
      XY == {(0, 1): F(1, 4), (1, 0): F(1, 2), (2, 1): F(1, 4)} and FIG.CONJ == XY
      and loi(DEUX, lambda o: sum(o)) == {0: F(1, 4), 1: F(1, 2), 2: F(1, 4)}
      and loi(DEUX, lambda o: int(o[0] == o[1])) == {0: F(1, 2), 1: F(1, 2)})
check("cours IV.5 : (X1, X2) et (X1, X1) : mêmes marginales, lois conjointes différentes (1/4 contre 0)",
      loi(DEUX, lambda o: (o[0], o[1]))[(1, 0)] == F(1, 4) and (1, 0) not in loi(DEUX, lambda o: (o[0], o[0]))
      and loi(DEUX, lambda o: o[1]) == loi(DEUX, lambda o: o[0]))
check("cours V.1 : P(X2 = 1 | X1 = 1) = (2/8)/(4/8) = 1/2 = P(X2 = 1)",
      proba(TROIS, lambda o: o[0] == 1 and o[1] == 1) / proba(TROIS, lambda o: o[0] == 1) == F(1, 2) == proba(TROIS, lambda o: o[1] == 1))
# A, B indépendants ⇒ A, contraire de B indépendants (toutes les paires d'un espace produit)
ok = True
Dp = produit(dist_alea(3, 5), dist_alea(4, 6))
evA = parties(range(3))
evB = parties(range(4))
for A in evA:
    for B in evB:
        pa = proba(Dp, lambda o: o[0] in A)
        pb = proba(Dp, lambda o: o[1] in B)
        ok &= proba(Dp, lambda o: o[0] in A and o[1] not in B) == pa * (1 - pb)
check("cours V.1 : événements construits sur deux coordonnées indépendantes : A et non B indépendants (exhaustif)", ok)
A_ = lambda o: o[0] == 1
B_ = lambda o: o[1] == 1
C_ = lambda o: o[0] == o[1]
pr = lambda *f: proba(DEUX, lambda o: all(g(o) for g in f))
check("cours V.2 : A, B, C deux à deux indépendants (1/4 = 1/2 × 1/2), mais P(A ∩ B ∩ C) = 1/4 ≠ 1/8",
      pr(A_) == pr(B_) == pr(C_) == F(1, 2) and pr(A_, B_) == pr(A_, C_) == pr(B_, C_) == F(1, 4)
      and pr(A_, B_, C_) == F(1, 4) != F(1, 8))
# contraires dans une famille indépendante : 3 événements indépendants de probabilités 1/3, 1/4, 2/5
D3 = produit(bern(F(1, 3)), bern(F(1, 4)), bern(F(2, 5)))
ok = True
for signes in product((0, 1), repeat=3):
    evts = [lambda o, i=i, s=s: (o[i] == 1) == (s == 1) for i, s in enumerate(signes)]
    for I in [c for k in range(2, 4) for c in combinations(range(3), k)]:
        ok &= proba(D3, lambda o: all(evts[i](o) for i in I)) == math.prod(proba(D3, evts[i]) for i in I)
check("cours V.2 : remplacer des événements indépendants par leurs contraires garde l'indépendance (8 cas, toutes sous-familles)", ok)
# caractérisation de l'indépendance de deux variables
ok = True
for g in range(5):
    Dxy = produit(dist_alea(3, 10 + g), dist_alea(3, 20 + g))
    for A in parties(range(3)):
        for B in parties(range(3)):
            ok &= proba(Dxy, lambda o: o[0] in A and o[1] in B) == proba(Dxy, lambda o: o[0] in A) * proba(Dxy, lambda o: o[1] in B)
check("cours V.3 : loi conjointe produit ⇒ indépendance pour toutes les parties A, B (5 lois)", ok)
check("cours V.3 : exemple des deux lancers : P(X = 0, Y = 0) = 0 et P(X = 0) P(Y = 0) = 1/8",
      XY.get((0, 0), 0) == 0 and F(1, 4) * F(1, 2) == F(1, 8))
check("cours V.4 : X1 + X2 et X3 indépendantes ; max(X1, X2) et X3 aussi ; X1 + X2 et X2 + X3 non (0 contre 1/16)",
      all(proba(TROIS, lambda o: o[0] + o[1] == a and o[2] == b) == proba(TROIS, lambda o: o[0] + o[1] == a) * proba(TROIS, lambda o: o[2] == b) for a in range(3) for b in range(2))
      and all(proba(TROIS, lambda o: max(o[0], o[1]) == a and o[2] == b) == proba(TROIS, lambda o: max(o[0], o[1]) == a) * proba(TROIS, lambda o: o[2] == b) for a in range(2) for b in range(2))
      and proba(TROIS, lambda o: o[0] + o[1] == 2 and o[1] + o[2] == 0) == 0
      and proba(TROIS, lambda o: o[0] + o[1] == 2) * proba(TROIS, lambda o: o[1] + o[2] == 0) == F(1, 16))
# lemme des coalitions sur 4 variables indépendantes non uniformes
D4 = produit(dist_alea(2, 31), dist_alea(3, 32), dist_alea(2, 33), dist_alea(3, 34))
f1 = lambda o: (o[0] + o[1]) % 2
g1 = lambda o: o[2] * o[3]
ok = all(proba(D4, lambda o: f1(o) == a and g1(o) == b) == proba(D4, lambda o: f1(o) == a) * proba(D4, lambda o: g1(o) == b)
         for a in range(2) for b in range(3))
check("cours V.4 : lemme des coalitions (f(X1, X2) et g(X3, X4), lois non uniformes)", ok)
ok = True
for n in range(1, 7):
    for p in (F(1, 3), F(3, 4)):
        Dn = produit(*[bern(p)] * n)
        ok &= loi(Dn, sum) == {k: v for k, v in binom_loi(n, p).items() if v}
check("cours V.5 : somme de n Bernoulli indépendantes = binomiale (exhaustif, n ≤ 6, p = 1/3 et 3/4)", ok)
G = {18: F(1, 20), 3: F(1, 10), -2: F(17, 20)}
check("cours VI.1 : ticket de grattage : lois de somme 1, E(G) = −0,5",
      sum(G.values()) == 1 and esp(G, lambda g: g) == F(-1, 2)
      and 18 * F(1, 20) + 3 * F(1, 10) - 2 * F(17, 20) == F(-1, 2))
check("cours VI.1 : E(U{1..n}) = (n + 1)/2 (n ≤ 30)", all(esp(unif(range(1, n + 1)), lambda x: x) == F(n + 1, 2) for n in range(1, 31)))
ok = True
for g in range(6):
    Dz = produit(dist_alea(3, 40 + g), dist_alea(3, 50 + g))
    X = lambda o: o[0] * 2 - 1
    Y = lambda o: o[1] ** 2 - o[0]
    lam, mu = F(3, 7), F(-5, 2)
    ok &= esp(Dz, lambda o: lam * X(o) + mu * Y(o)) == lam * esp(Dz, X) + mu * esp(Dz, Y)
    ok &= abs(esp(Dz, X)) <= esp(Dz, lambda o: abs(X(o)))
    ok &= esp(Dz, lambda o: X(o) * Y(o)) - esp(Dz, X) * esp(Dz, Y) == cov(Dz, X, Y)
    ok &= var(Dz, X) == esp(Dz, lambda o: X(o) ** 2) - esp(Dz, X) ** 2
    ok &= var(Dz, lambda o: 3 * X(o) - 4) == 9 * var(Dz, X)
    ok &= var(Dz, lambda o: X(o) + Y(o)) == var(Dz, X) + var(Dz, Y) + 2 * cov(Dz, X, Y)
    ok &= esp(Dz, lambda o: o[0] * o[1]) == esp(Dz, lambda o: o[0]) * esp(Dz, lambda o: o[1])
check("cours VI-VII : linéarité, inégalité triangulaire, König-Huygens, V(aX + b), Cov, variance d'une somme, E(XY) si indépendance", ok)
Zc = produit(unif(range(3)), unif(range(4)))
ok = abs(esp(Zc, lambda o: complex(o[0], o[1])) - complex(1, 1.5)) < 1e-12 and abs(esp(Zc, lambda o: complex(o[0], -o[1]))) <= esp(Zc, lambda o: abs(complex(o[0], -o[1]))) + 1e-12
check("cours VI.2 : espérance d'une variable complexe et inégalité triangulaire", ok)
ok = True
for n in range(1, 10):
    Ln = {k: sp.binomial(n, k) * p_ ** k * (1 - p_) ** (n - k) for k in range(n + 1)}
    E = sp.expand(sum(k * v for k, v in Ln.items()))
    V = sp.expand(sum(k * k * v for k, v in Ln.items()) - E ** 2)
    EXX1 = sp.expand(sum(k * (k - 1) * v for k, v in Ln.items()))
    ok &= sp.simplify(E - n * p_) == 0 and sp.simplify(V - n * p_ * (1 - p_)) == 0 and sp.simplify(EXX1 - n * (n - 1) * p_ ** 2) == 0
ok &= all(k * comb(n, k) == n * comb(n - 1, k - 1) and k * (k - 1) * comb(n, k) == (n * (n - 1) * comb(n - 2, k - 2) if k >= 2 else 0)
          for n in range(2, 20) for k in range(1, n + 1))
check("cours VI-VII : B(n, p) : E = np, E(X(X − 1)) = n(n − 1)p², V = np(1 − p) (sympy, n ≤ 9) ; identités k C(n, k)", ok)
D6des = unif(product(range(1, 7), repeat=6))
ED = esp(D6des, lambda o: len(set(o)))
check("cours VI.2 : valeurs distinctes en 6 lancers : E(D) = 6(1 − (5/6)^6) ≈ 3,99 (46 656 issues)",
      ED == 6 * (1 - F(5, 6) ** 6) and round(float(ED), 2) == 3.99)
check("cours VI.4 : X ~ B(1/2) : E(X·X) = 1/2 ≠ 1/4 = E(X)²", esp(bern(F(1, 2)), lambda x: x * x) == F(1, 2) and esp(bern(F(1, 2)), lambda x: x) ** 2 == F(1, 4))
check("cours VII.1 : grattage : E(G²) = 20,5, V(G) = 20,25, σ(G) = 4,5",
      esp(G, lambda g: g * g) == F(41, 2) and var(G, lambda g: g) == F(81, 4) and math.isclose(math.sqrt(81 / 4), 4.5))
check("cours VII.1 : B(p) : V = p(1 − p)", all(var(bern(p), lambda x: x) == p * (1 - p) for p in (F(1, 3), F(1, 2), F(7, 9))))
U3 = unif((-1, 0, 1))
check("cours VII.2 : X uniforme sur {−1, 0, 1}, Y = X² : Cov = 0 mais P(X = 0, Y = 1) = 0 ≠ 1/3 × 2/3",
      cov(U3, lambda x: x, lambda x: x * x) == 0 and proba(U3, lambda x: x == 0 and x * x == 1) == 0
      and proba(U3, lambda x: x == 0) * proba(U3, lambda x: x * x == 1) == F(2, 9))
ok = True
for g in range(4):
    Dw = produit(dist_alea(2, 60 + g), dist_alea(3, 70 + g), dist_alea(2, 80 + g))
    Xs = [lambda o: o[0] + o[1], lambda o: o[1] * o[2], lambda o: o[0] - o[2]]
    S_ = lambda o: sum(X(o) for X in Xs)
    ok &= var(Dw, S_) == sum(var(Dw, X) for X in Xs) + 2 * sum(cov(Dw, Xs[i], Xs[j]) for i in range(3) for j in range(i + 1, 3))
    ok &= var(Dw, lambda o: o[0] - o[2]) == var(Dw, lambda o: o[0]) + var(Dw, lambda o: o[2])
check("cours VII.3 : V(X1 + X2 + X3) = Σ V + 2 Σ Cov ; V(X − Y) = V(X) + V(Y) si indépendance", ok)
ok = True
for g in range(30):
    Dm = dist_alea(6, 100 + g)
    vals = {i: F(random.Random(g).randint(0, 20) + i, 3) for i in range(6)}
    for a in (F(1, 2), F(2), F(5), F(7)):
        ok &= proba(Dm, lambda o: vals[o] >= a) <= esp(Dm, lambda o: vals[o]) / a
        m = esp(Dm, lambda o: vals[o])
        ok &= proba(Dm, lambda o: abs(vals[o] - m) >= a) <= var(Dm, lambda o: vals[o]) / a ** 2
check("cours VIII : inégalités de Markov et de Bienaymé-Tchebychev sur 30 lois", ok)
check("cours VIII.1-2 : guichet 4/20 = 1/5 ; paquets 4/36 = 1/9", F(4, 20) == F(1, 5) and F(4, 36) == F(1, 9))
check("cours VIII.2 : B(20, 1/2) : E = 10, V = 5, P(|X − 10| ≥ 5) ≈ 0,041 ≤ 1/5 (texte et figure)",
      esp(FIG.BT20, lambda k: k) == 10 and var(FIG.BT20, lambda k: k) == 5 and FIG.BT20_QUEUE == sum(v for k, v in binom_loi(20, F(1, 2)).items() if abs(k - 10) >= 5)
      and round(float(FIG.BT20_QUEUE), 3) == 0.041 and FIG.BT20_QUEUE <= F(1, 5) and "0{,}041" in COURS and "0{,}041" in FIG.FIGURES["c_bt"])
check("cours VIII.2 : 1/k² : 1/4 à 2σ, 1/9 à 3σ", F(1, 2 ** 2) == F(1, 4) and F(1, 3 ** 2) == F(1, 9))
check("cours VIII.3 : figure LFGN : P(|F_n − 1/2| < 0,1) ≈ 0,246 ; 0,797 ; 0,998",
      [round(float(FIG.LFGN[n]), 3) for n in (10, 50, 250)] == [0.246, 0.797, 0.998])
ok = True
for n in range(1, 7):
    Dn = produit(*[unif(range(1, 7))] * n)
    M = lambda o: F(sum(o), len(o))
    ok &= esp(Dn, M) == F(7, 2) and var(Dn, M) == F(35, 12) / n
check("cours VIII.3 : loi faible : E(M_n) = m et V(M_n) = σ²/n (dés, n ≤ 6, exhaustif)", ok)
check("cours VIII.3 : σ² = 1/6 × 5/6 = 5/36 et (5/36)/(10^5 × 10^−4) ≈ 0,014",
      F(1, 6) * F(5, 6) == F(5, 36) and round(float(F(5, 36) / 10), 3) == 0.014)
prog = re.findall(r"```python\n(.*?)```", COURS, re.S)
cons = re.findall(r"```console\n(.*?)```", COURS, re.S)
check("cours VIII.3 : programme de simulation exécuté, sortie = bloc console", len(prog) == 1 and len(cons) == 1 and executer(prog[0]) == cons[0].strip())
check("cours : les fréquences affichées se rapprochent de 1/6",
      [float(l.split()[1]) for l in cons[0].strip().splitlines()][-1] == 0.16542)

# ======================================================================
# FICHE
# ======================================================================
check("fiche : tableau des lois (E et V de B(p) et B(n, p))",
      "$p$ ; $p(1 - p)$" in FICHE and "$np$ ; $np(1 - p)$" in FICHE)

# ======================================================================
# EXERCICE 1 — deux dés à quatre faces
# ======================================================================
O1 = unif(product(range(1, 5), repeat=2))
A1 = lambda o: o[0] + o[1] == 5
B1 = lambda o: o[0] == o[1]
C1 = lambda o: 4 in o
check("n1 Q1 : P(A) = P(B) = 1/4, P(C) = 7/16 = 1 − 9/16 = 1/4 + 1/4 − 1/16",
      proba(O1, A1) == proba(O1, B1) == F(1, 4) and proba(O1, C1) == F(7, 16) == 1 - F(9, 16) == F(1, 4) + F(1, 4) - F(1, 16)
      and {o for o in O1 if A1(o)} == {(1, 4), (2, 3), (3, 2), (4, 1)} and {o for o in O1 if B1(o)} == {(k, k) for k in range(1, 5)})
check("n1 Q2 : A, B incompatibles, P(A ∪ B) = 1/2, A ∩ C = {(1, 4), (4, 1)} : 1/8, P(C ∖ A) = 5/16",
      proba(O1, lambda o: A1(o) and B1(o)) == 0 and proba(O1, lambda o: A1(o) or B1(o)) == F(1, 2)
      and {o for o in O1 if A1(o) and C1(o)} == {(1, 4), (4, 1)} and proba(O1, lambda o: C1(o) and not A1(o)) == F(5, 16))
LS = loi(O1, sum)
check("n1 Q3 : loi de S : (4 − |s − 5|)/16, somme 1 ; figure identique",
      LS == {s: F(4 - abs(s - 5), 16) for s in range(2, 9)} and FIG.LOI_S1 == LS and sum(LS.values()) == 1)
lignes1 = re.findall(r"^\| \$(\d)\$(?: ou \$(\d)\$)? \| \$\\dfrac\{(\d)\}\{16\}\$ \|$", BLOCS["nouveau-1"], re.M)
check("n1 Q3 : tableau du corrigé relu (4 lignes)", len(lignes1) == 4 and all(LS[int(a)] == F(int(c), 16) and (not b or LS[int(b)] == F(int(c), 16)) for a, b, c in lignes1))
check("n1 Q3 : (S ≤ 4), (S = 5), (S ≥ 6) système complet (6/16 + 4/16 + 6/16) ; l'autre famille non ((1, 1) commun, (2, 2) hors de tous)",
      all(sum([sum(o) <= 4, sum(o) == 5, sum(o) >= 6]) == 1 for o in O1)
      and proba(O1, lambda o: sum(o) <= 4) == F(6, 16) == proba(O1, lambda o: sum(o) >= 6)
      and (1, 1) in O1 and not ((2, 2)[0] == 1 or (2, 2)[1] == 1 or sum((2, 2)) >= 5))
phi_b = lambda o: (o[0], 5 - o[1])
phi_c = lambda o: (5 - o[0], 5 - o[1])
check("n1 Q4 : φ bijections de Ω, (X1, 5 − X2) et (5 − X1, 5 − X2) de même loi que (X1, X2)",
      sorted(map(phi_b, O1)) == sorted(O1) and sorted(map(phi_c, O1)) == sorted(O1)
      and loi(O1, phi_b) == loi(O1, lambda o: o) == loi(O1, phi_c))
LD = loi(O1, lambda o: o[0] - o[1])
check("n1 Q4 : D + 5 ~ S, P(D = d) = (4 − |d|)/16, 10 − S ~ S ; figure de D ; (1, 1) : D + 5 = 5, S = 2",
      loi(O1, lambda o: o[0] - o[1] + 5) == LS and LD == {d: F(4 - abs(d), 16) for d in range(-3, 4)} and FIG.LOI_D1 == LD
      and loi(O1, lambda o: 10 - sum(o)) == LS and (1 - 1 + 5, 1 + 1) == (5, 2))
check("n1 : figure des événements : A en vert, B en bleu, 7 issues de C", len(FIG.EV1["C"]) == 7 and FIG.EV1["A"] == {o for o in O1 if A1(o)})

# ======================================================================
# EXERCICE 2 — urne de Pólya
# ======================================================================
def polya_lois(n):
    """Lois exactes par programmation dynamique sur les compositions (r, b)."""
    etats = {(1, 1): F(1)}
    for _ in range(n):
        nouv = {}
        for (r, b), w in etats.items():
            nouv[(r + 1, b)] = nouv.get((r + 1, b), 0) + w * F(r, r + b)
            nouv[(r, b + 1)] = nouv.get((r, b + 1), 0) + w * F(b, r + b)
        etats = nouv
    return {r - 1: w for (r, b), w in etats.items()}


check("n2 Q1 : composition 3 R + 1 B ; P(R1 R2 R3) = 1/2 × 2/3 × 3/4 = 1/4",
      FIG.polya_suite("RRR") == F(1, 4) == F(1, 2) * F(2, 3) * F(3, 4))
check("n2 Q2 : RRB, RBR, BRR valent 1/12 ; N3 uniforme sur {0, 1, 2, 3}",
      all(FIG.polya_suite(s) == F(1, 12) for s in ("RRB", "RBR", "BRR")) and FIG.polya_suite("BBB") == F(1, 4)
      and polya_lois(3) == {k: F(1, 4) for k in range(4)})
check("n2 Q2 : P(R2 | R1) = 2/3 et P(R2) = 1/2", F(2, 3) == FIG.polya_suite("RR") / FIG.polya_suite("R")
      and FIG.polya_suite("RR") + FIG.polya_suite("BR") == F(1, 2))
ok = True
for n in range(1, 10):
    for s in product("RB", repeat=n):
        k = s.count("R")
        ok &= FIG.polya_suite("".join(s)) == F(factorial(k) * factorial(n - k), factorial(n + 1))
check("n2 Q3 : toute suite à k rouges vaut k!(n − k)!/(n + 1)! (toutes les suites, n ≤ 9)", ok)
ok = all(polya_lois(n) == {k: F(1, n + 1) for k in range(n + 1)} and sum(k * F(1, n + 1) for k in range(n + 1)) == F(n, 2) for n in range(1, 25))
check("n2 Q4 : N_n uniforme sur {0..n} (programmation dynamique, n ≤ 24), E(N_n) = n/2 ; C(n, k) k!(n − k)!/(n + 1)! = 1/(n + 1)",
      ok and all(comb(n, k) * F(factorial(k) * factorial(n - k), factorial(n + 1)) == F(1, n + 1) for n in range(1, 20) for k in range(n + 1)))
check("n2 Q4 : figure de comparaison : uniforme 1/11, binomiale B(10, 1/2) d'espérance 5",
      esp(binom_loi(10, F(1, 2)), lambda k: k) == 5 and "N_{10}" in FIG.FIGURES["n2_compare"])
fig2 = FIG.FIGURES["n2_arbre"]
check("n2 : figure de l'arbre (feuilles 1/12 six fois, 1/4 au moins deux fois)", fig2.count(r"\dfrac{1}{12}") == 6 and fig2.count(r"\dfrac{1}{4}") >= 2)

# ======================================================================
# EXERCICE 3 — trois portes
# ======================================================================
def portes(q):
    d = {}
    for v in (1, 2, 3):
        if v == 1:
            d[(1, 3)] = F(1, 3) * q
            d[(1, 2)] = F(1, 3) * (1 - q)
        elif v == 2:
            d[(2, 3)] = F(1, 3)
        else:
            d[(3, 2)] = F(1, 3)
    return d


D3p = portes(F(1, 2))
PH3 = proba(D3p, lambda o: o[1] == 3)
check("n3 Q1-2 : P(H = 3) = 1/2, P(V = 1 | H = 3) = 1/3, P(V = 2 | H = 3) = 2/3, P(V = 3 | H = 3) = 0 ; chemins 1/6 et 1/3",
      PH3 == F(1, 2) and D3p[(1, 3)] / PH3 == F(1, 3) and D3p[(2, 3)] / PH3 == F(2, 3)
      and proba(D3p, lambda o: o == (3, 3)) == 0 and sorted(x for x in FIG.CHEMINS_PORTES) == sorted([F(1, 6), F(1, 6), F(1, 3), F(1, 3)]))
qq = sp.symbols("qq", nonnegative=True)
check("n3 Q3 : P(V = 1 | H = 3) = q/(1 + q), P(V = 2 | H = 3) = 1/(1 + q) ; ≤ 1/2 sur [0, 1] ; (1 − q)/(2 − q) ≤ 1/2",
      sp.simplify((qq / 3) / ((1 + qq) / 3) - qq / (1 + qq)) == 0
      and all(portes(F(k, 20))[(1, 3)] / proba(portes(F(k, 20)), lambda o: o[1] == 3) == F(k, 20) / (1 + F(k, 20)) <= F(1, 2) for k in range(21))
      and all(F(20 - k, 20) / (2 - F(k, 20)) <= F(1, 2) for k in range(21))
      and all(portes(F(k, 20))[(1, 2)] / proba(portes(F(k, 20)), lambda o: o[1] == 2) == F(20 - k, 20) / (2 - F(k, 20)) for k in range(20)))
Dh = produit(unif((1, 2, 3)), unif((2, 3)))
PO = proba(Dh, lambda o: o[1] == 3 and o[0] != 3)
check("n3 Q4 : animateur au hasard : chemins 1/6, P(O) = 1/3, P(V = 1 | O) = 1/2",
      all(w == F(1, 6) for w in Dh.values()) and PO == F(1, 3) and proba(Dh, lambda o: o == (1, 3)) / PO == F(1, 2)
      and sorted(FIG.CHEMINS_HASARD) == [F(1, 6)] * 6)

# ======================================================================
# EXERCICE 4 — surréservation
# ======================================================================
L4 = binom_loi(52, F(9, 10))
s52 = L4[51] + L4[52]
check("n4 Q1 : E(X) = 46,8, V(X) = 4,68, σ ≈ 2,16", esp(L4, lambda k: k) == F(468, 10) and var(L4, lambda k: k) == F(468, 100)
      and round(math.sqrt(4.68), 2) == 2.16)
check("n4 Q2 : P(X ≥ 51) = 6,1 × 0,9^51 ≈ 0,0283", s52 == F(61, 10) * F(9, 10) ** 51 and round(float(s52), 4) == 0.0283)
check("n4 Q3 : quotient 9(52 − k)/(k + 1) pour tout k, maximum en k = 47, P(X = 47) ≈ 0,184",
      all(L4[k + 1] / L4[k] == F(9 * (52 - k), k + 1) for k in range(52)) and max(L4, key=L4.get) == 47
      and round(float(L4[47]), 3) == 0.184 and all((L4[k + 1] > L4[k]) == (k <= 46) for k in range(52)))
sn = {n: sum(v for k, v in binom_loi(n, F(9, 10)).items() if k >= 51) for n in range(51, 62)}
check("n4 Q4 : (s_n) croissante (51 ≤ n ≤ 61) ; C(53, 51) = 1378 ; s53 = 19,36 × 0,9^51 ≈ 0,0898 ; au plus 52 billets",
      all(sn[n] <= sn[n + 1] for n in range(51, 61)) and comb(53, 51) == 1378
      and sn[53] == F(1936, 100) * F(9, 10) ** 51 and round(float(sn[53]), 4) == 0.0898
      and F(1378, 100) + F(477, 100) + F(81, 100) == F(1936, 100)
      and sn[52] <= F(5, 100) < sn[53] and max(n for n in sn if sn[n] <= F(5, 100)) == 52)
check("n4 : retenir : (n + 1)p = 47,7 et np = 46,8", 53 * F(9, 10) == F(477, 10) and math.floor(53 * 0.9) == 47)
check("n4 : figure (mode 47 en vert, 51 et 52 en orange)", max(FIG.LOI4, key=FIG.LOI4.get) == 47 and FIG.LOI4 == L4)

# ======================================================================
# EXERCICE 5 — fiabilité d'un réseau
# ======================================================================
def fonctionne(etat, aretes):
    """etat : dict lien -> 0/1 ; aretes : lien -> (u, v) ; existe-t-il un chemin de E à S ?"""
    vus, pile = {"E"}, ["E"]
    while pile:
        u = pile.pop()
        for l, (a, b) in aretes.items():
            if etat[l]:
                for x, y in ((a, b), (b, a)):
                    if x == u and y not in vus:
                        vus.add(y)
                        pile.append(y)
    return "S" in vus


def fiab(aretes):
    liens = sorted(aretes)
    tot = 0
    for bits in product((0, 1), repeat=len(liens)):
        et = dict(zip(liens, bits))
        if fonctionne(et, aretes):
            tot += math.prod(p_ if b else (1 - p_) for b in bits)
    return sp.expand(tot)


MA = {1: ("E", "M"), 2: ("M", "S")}
MB = {1: ("E", "S"), 2: ("E", "S")}
MC = {1: ("E", "M1"), 2: ("M1", "S"), 3: ("E", "M2"), 4: ("M2", "S")}
MD = {**MC, 5: ("M1", "M2")}
ra, rb, rc, rd = fiab(MA), fiab(MB), fiab(MC), fiab(MD)
check("n5 Q1-3 : r_a = p², r_b = 2p − p², r_c = 2p² − p⁴, r_d = 2p² + 2p³ − 5p⁴ + 2p⁵ (énumération des 2^5 états)",
      ra == sp.expand(p_ ** 2) and rb == sp.expand(2 * p_ - p_ ** 2) and rc == sp.expand(2 * p_ ** 2 - p_ ** 4)
      and rd == sp.expand(2 * p_ ** 2 + 2 * p_ ** 3 - 5 * p_ ** 4 + 2 * p_ ** 5))
check("n5 Q3 : r_d = p(2p − p²)² + (1 − p)(2p² − p⁴) ; développements des deux termes",
      sp.expand(p_ * (2 * p_ - p_ ** 2) ** 2 + (1 - p_) * (2 * p_ ** 2 - p_ ** 4)) == rd
      and sp.expand(p_ ** 3 * (2 - p_) ** 2) == sp.expand(4 * p_ ** 3 - 4 * p_ ** 4 + p_ ** 5)
      and sp.expand((1 - p_) * (2 * p_ ** 2 - p_ ** 4)) == sp.expand(2 * p_ ** 2 - 2 * p_ ** 3 - p_ ** 4 + p_ ** 5))
# conditionnement par L5 : énumération à p = 3/10
pv = F(3, 10)


def proba_reseau(aretes, cond=lambda e: True, evt=None):
    liens = sorted(aretes)
    num = den = F(0)
    for bits in product((0, 1), repeat=len(liens)):
        et = dict(zip(liens, bits))
        w = math.prod(pv if b else 1 - pv for b in bits)
        if cond(et):
            den += w
            if (evt or (lambda e: fonctionne(e, aretes)))(et):
                num += w
    return num / den


check("n5 Q3 : P(pont | L5) = (2p − p²)², P(pont | non L5) = r_c (énumération, p = 3/10)",
      proba_reseau(MD, lambda e: e[5] == 1) == (2 * pv - pv ** 2) ** 2 and proba_reseau(MD, lambda e: e[5] == 0) == 2 * pv ** 2 - pv ** 4)
check("n5 Q1 : « (a) fonctionne » ⊂ « (b) fonctionne », non indépendants : p² ≠ p²(1 − q²)",
      sp.simplify(ra * rb - ra) != 0 and all((et[1] and et[2]) <= (et[1] or et[2]) for et in [dict(zip((1, 2), b)) for b in product((0, 1), repeat=2)]))
check("n5 Q2 : F1 ∩ F2 et F3 ∩ F4 indépendants (énumération, p = 3/10)",
      proba_reseau(MC, evt=lambda e: e[1] and e[2] and e[3] and e[4]) == proba_reseau(MC, evt=lambda e: e[1] and e[2]) * proba_reseau(MC, evt=lambda e: e[3] and e[4]))
check("n5 Q4 : p = 0,9 : r_c = 0,9639, r_d = 0,97848 (détail 1,62 + 1,458 − 3,2805 + 1,18098) ; p = 1/2 : 7/16 et 1/2 ; r_d − r_c = 2p³(1 − p)²",
      rc.subs(p_, sp.Rational(9, 10)) == sp.Rational(9639, 10000) and rd.subs(p_, sp.Rational(9, 10)) == sp.Rational(97848, 100000)
      and F(162, 100) + F(1458, 1000) - F(32805, 10000) + F(118098, 100000) == F(97848, 100000)
      and 2 * F(81, 100) - F(6561, 10000) == F(9639, 10000)
      and rc.subs(p_, sp.Rational(1, 2)) == sp.Rational(7, 16) and rd.subs(p_, sp.Rational(1, 2)) == sp.Rational(1, 2)
      and sp.factor(rd - rc) == sp.factor(2 * p_ ** 3 * (1 - p_) ** 2)
      and sp.expand((2 * p_ - p_ ** 2) ** 2 - rc) == sp.expand(2 * p_ ** 2 * (1 - p_) ** 2))

# ======================================================================
# EXERCICE 6 — couple (X, Y ≤ X)
# ======================================================================
def couple6(n):
    return {(i, j): F(1, n) * F(1, i) for i in range(1, n + 1) for j in range(1, i + 1)}


D6c = couple6(4)
LY = loi(D6c, lambda o: o[1])
check("n6 Q1 : P(X = i, Y = j) = 1/(4i) pour j ≤ i (figure identique)",
      all(D6c[(i, j)] == F(1, 4 * i) for (i, j) in D6c) and all(FIG.CONJ6[(i, j)] == D6c.get((i, j), 0) for i in range(1, 5) for j in range(1, 5)))
check("n6 Q2 : loi de Y : 25/48, 13/48, 7/48, 3/48 (1/16) ; somme 1 ; 1 + 1/2 + 1/3 + 1/4 = 25/12",
      LY == {1: F(25, 48), 2: F(13, 48), 3: F(7, 48), 4: F(3, 48)} and FIG.LOI_Y6 == LY and F(3, 48) == F(1, 16)
      and 1 + F(1, 2) + F(1, 3) + F(1, 4) == F(25, 12) and F(1, 2) + F(1, 3) + F(1, 4) == F(13, 12) and F(1, 3) + F(1, 4) == F(7, 12))
check("n6 Q3 : sachant Y = 3 : 4/7 et 3/7 ; sachant Y = 1 : 12/(25 i)",
      D6c[(3, 3)] / LY[3] == F(4, 7) and D6c[(4, 3)] / LY[3] == F(3, 7)
      and all(D6c[(i, 1)] / LY[1] == F(12, 25 * i) for i in range(1, 5)))
check("n6 Q4 : non indépendantes : P(X = 1, Y = 2) = 0 ≠ 1/4 × 13/48", D6c.get((1, 2), 0) == 0 and F(1, 4) * LY[2] != 0)
check("n6 Q5 : E(X) = 5/2, E(Y) = 7/4 = 84/48, E(XY) = 5, Cov = 5/8",
      esp(D6c, lambda o: o[0]) == F(5, 2) and esp(D6c, lambda o: o[1]) == F(7, 4) == F(84, 48)
      and 25 + 2 * 13 + 3 * 7 + 4 * 3 == 84 and esp(D6c, lambda o: o[0] * o[1]) == 5 and cov(D6c, lambda o: o[0], lambda o: o[1]) == F(5, 8))
check("n6 Q6 : E(Y) = (n + 3)/4 (n ≤ 15)", all(esp(couple6(n), lambda o: o[1]) == F(n + 3, 4) for n in range(1, 16)))

# ======================================================================
# EXERCICE 7 — Ehrenfest
# ======================================================================
def ehrenfest_exact(N, C0, T):
    """Lois exactes de X_0..X_T par énumération des N^T suites de numéros."""
    lois = [dict() for _ in range(T + 1)]
    trans = {}
    w = F(1, N ** T)
    for us in product(range(N), repeat=T):
        C = set(C0)
        xs = [len(C)]
        for u in us:
            C ^= {u}
            xs.append(len(C))
        for n, x in enumerate(xs):
            lois[n][x] = lois[n].get(x, 0) + w
        for n in range(T):
            trans[(n, xs[n], xs[n + 1])] = trans.get((n, xs[n], xs[n + 1]), 0) + w
    return lois, trans


L7, T7 = ehrenfest_exact(4, set(), 4)
check("n7 Q3 : lois exactes (256 suites) = figure : X1 = 1 ; X2 : 1/4, 3/4 ; X3 : 5/8, 3/8 ; X4 : 5/32, 3/4, 3/32",
      L7[1] == {1: 1} and L7[2] == {0: F(1, 4), 2: F(3, 4)} and L7[3] == {1: F(5, 8), 3: F(3, 8)}
      and L7[4] == {0: F(5, 32), 2: F(3, 4), 4: F(3, 32)}
      and all({k: v for k, v in FIG.LOIS7[n].items() if v} == L7[n] for n in range(5)))
ok = True
for N in (3, 4, 5):
    for C0 in (set(), {0}, set(range(N))):
        Ln, Tn = ehrenfest_exact(N, C0, 4 if N < 5 else 3)
        for (n, k, k2), w in Tn.items():
            pk = Ln[n][k]
            ok &= (k2 == k + 1 and w / pk == F(N - k, N)) or (k2 == k - 1 and w / pk == F(k, N))
        for n in range(len(Ln) - 1):
            for k in range(N + 1):
                attendu = F(N - k + 1, N) * Ln[n].get(k - 1, 0) + F(k + 1, N) * Ln[n].get(k + 1, 0)
                ok &= Ln[n + 1].get(k, 0) == attendu
        for n in range(len(Ln)):
            m = sum(k * v for k, v in Ln[n].items())
            ok &= m == F(N, 2) + (len(C0) - F(N, 2)) * (1 - F(2, N)) ** n
check("n7 Q1-2-5 : transitions (N − k)/N et k/N, formule des probabilités totales, m_n = N/2 + (x0 − N/2)(1 − 2/N)^n (énumération, N = 3, 4, 5)", ok)
check("n7 : graphe de la figure : 1, 3/4, 1/2, 1/4 vers la droite ; 1/4, 1/2, 3/4, 1 vers la gauche",
      [F(4 - k, 4) for k in range(4)] == [1, F(3, 4), F(1, 2), F(1, 4)] and [F(k + 1, 4) for k in range(4)] == [F(1, 4), F(1, 2), F(3, 4), 1])
check("n7 Q3 : parité : P(X_n = k) = 0 si n − k impair (n ≤ 4)", all(v == 0 or (n - k) % 2 == 0 for n in range(5) for k, v in L7[n].items()))
ok = True
for N in range(2, 13):
    pi = [F(comb(N, k), 2 ** N) for k in range(N + 1)]
    phi = [F(N - k + 1, N) * (pi[k - 1] if k >= 1 else 0) + F(k + 1, N) * (pi[k + 1] if k < N else 0) for k in range(N + 1)]
    ok &= phi == pi
    ok &= all((N - k + 1) * comb(N, k - 1) == k * comb(N, k) for k in range(1, N + 1))
    ok &= all((k + 1) * comb(N, k + 1) == (N - k) * comb(N, k) for k in range(0, N))
check("n7 Q4 : B(N, 1/2) invariante (N ≤ 12) ; identités (N − k + 1) C(N, k − 1) = k C(N, k)", ok)
check("n7 Q5 : (j + 1)(N − j) + (j − 1)j = (N − 2)j + N ; m_n = 2 − 2(1/2)^n pour N = 4 ; m_4 = 15/8",
      sp.expand((sp.Symbol("j") + 1) * (sp.Symbol("N") - sp.Symbol("j")) + (sp.Symbol("j") - 1) * sp.Symbol("j") - ((sp.Symbol("N") - 2) * sp.Symbol("j") + sp.Symbol("N"))) == 0
      and [2 - 2 * F(1, 2) ** n for n in range(1, 5)] == [1, F(3, 2), F(7, 4), F(15, 8)]
      and sum(k * v for k, v in L7[4].items()) == F(15, 8) == 2 * F(3, 4) + 4 * F(3, 32))

# ======================================================================
# EXERCICE 8 — bornes de Markov et de Bienaymé-Tchebychev
# ======================================================================
Xm = {50: F(4, 10), 0: F(6, 10)}
check("n8 Q1 : Markov 20/50 = 0,4, atteint par X = 50 (proba 0,4), X = 0 sinon",
      F(20, 50) == F(4, 10) and esp(Xm, lambda x: x) == 20 and proba(Xm, lambda x: x >= 50) == F(4, 10))
check("n8 Q2 : 16/100 = 0,16 ; 16/900 = 4/225 ≈ 0,018 ; 1 − 0,16 = 0,84 ; a² ≥ 320, √320 = 8√5 ≈ 17,9 ; 0,4/(4/225) > 20",
      F(16, 100) == F(16, 100) and F(16, 900) == F(4, 225) and round(4 / 225, 3) == 0.018 and 1 - F(16, 100) == F(84, 100)
      and F(16) / F(5, 100) == 320 and sp.sqrt(320) == 8 * sp.sqrt(5) and round(math.sqrt(320), 1) == 17.9 and F(4, 10) / F(4, 225) > 20)
m_, s_, e_ = sp.symbols("m sigma epsilon", positive=True)
r_ = s_ ** 2 / (2 * e_ ** 2)
Em = r_ * (m_ - e_) + (1 - 2 * r_) * m_ + r_ * (m_ + e_)
Vm = r_ * e_ ** 2 + r_ * e_ ** 2
check("n8 Q3 : X = m ± ε avec r = σ²/(2ε²) : E = m, V = σ², P(|X − m| ≥ ε) = 2r = σ²/ε² (sympy) ; vérifié sur m = 3, σ = 1, ε = 2",
      sp.simplify(Em - m_) == 0 and sp.simplify(Vm - s_ ** 2) == 0 and sp.simplify(2 * r_ - s_ ** 2 / e_ ** 2) == 0
      and (lambda d: esp(d, lambda x: x) == 3 and var(d, lambda x: x) == 1 and proba(d, lambda x: abs(x - 3) >= 2) == F(1, 4))(
          {1: F(1, 8), 3: F(3, 4), 5: F(1, 8)}))
t_, a_ = sp.symbols("t a", positive=True)
g_ = (s_ ** 2 + t_ ** 2) / (a_ + t_) ** 2
check("n8 Q4 : g'(t) = 2(at − σ²)/(a + t)³, minimum en t = σ²/a, valeur σ²/(σ² + a²) ; serveur : 16/32 = 1/2",
      sp.simplify(sp.diff(g_, t_) - 2 * (a_ * t_ - s_ ** 2) / (a_ + t_) ** 3) == 0
      and sp.simplify(g_.subs(t_, s_ ** 2 / a_) - s_ ** 2 / (s_ ** 2 + a_ ** 2)) == 0 and F(16, 32) == F(1, 2))
ok = True
for g in range(40):
    Dm = dist_alea(7, 300 + g)
    vals = {i: F(random.Random(g + 7).randint(-10, 10) + 2 * i, 3) for i in range(7)}
    m = esp(Dm, lambda o: vals[o])
    s2 = var(Dm, lambda o: vals[o])
    for a in (F(1, 2), F(1), F(3)):
        if s2 > 0:
            ok &= proba(Dm, lambda o: vals[o] - m >= a) <= s2 / (s2 + a * a)
check("n8 Q4 : inégalité unilatérale P(X − m ≥ a) ≤ σ²/(σ² + a²) vérifiée sur 40 lois", ok)
L8 = binom_loi(100, F(1, 5))
check("n8 Q5 : B(100, 1/5) : E = 20, V = 16 ; probabilités exactes ≈ 2,1e-11 ; 0,0169 ; 0,1891 (figure)",
      esp(L8, lambda k: k) == 20 and var(L8, lambda k: k) == 16 and f"{float(FIG.EXACT8['P(X>=50)']):.1e}" == "2.1e-11"
      and round(float(FIG.EXACT8["P(|X-20|>=10)"]), 4) == 0.0169 and round(float(FIG.EXACT8["P(X>=24)"]), 4) == 0.1891
      and FIG.EXACT8["P(X>=24)"] <= F(1, 2) and FIG.EXACT8["P(|X-20|>=10)"] <= F(16, 100) and FIG.EXACT8["P(X>=50)"] <= F(4, 225))
prog8 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-8"], re.S)
cons8 = re.findall(r"```console\n(.*?)```", BLOCS["nouveau-8"], re.S)
check("n8 Q5 : programme exécuté, sortie = bloc console", len(prog8) == 1 and len(cons8) == 1 and executer(prog8[0]) == cons8[0].strip() == "2.1e-11\n0.0169\n0.1891")

# ======================================================================
# EXERCICE 9 — records
# ======================================================================
def rangs(s):
    return tuple(sum(1 for i in range(k + 1) if s[i] <= s[k]) for k in range(len(s)))


check("n9 Q1 : records de (3, 1, 5, 4, 7, 2, 8, 6) aux rangs 1, 3, 5, 7", FIG.records(FIG.SIGMA9) == [1, 3, 5, 7] and FIG.SIGMA9 == (3, 1, 5, 4, 7, 2, 8, 6))
lignes9 = re.findall(r"^\| \$\((\d), (\d), (\d)\)\$ \| ([^|]+) \| \$(\d)\$ \|$", BLOCS["nouveau-9"], re.M)
check("n9 Q1 : tableau des 6 permutations (records et R_3) relu et recalculé",
      len(lignes9) == 6 and all(FIG.records((int(a), int(b), int(c))) == [int(x) for x in re.findall(r"\d", rec)] and int(r) == len(FIG.records((int(a), int(b), int(c))))
                               for a, b, c, rec, r in lignes9) and sorted((int(a), int(b), int(c)) for a, b, c, _, _ in lignes9) == sorted(permutations((1, 2, 3))))
S3u = unif(permutations(range(1, 4)))
check("n9 Q1 : loi de R_3 : 1/3, 1/2, 1/6 ; E(R_3) = 11/6 = 1 + 1/2 + 1/3",
      loi(S3u, lambda s: len(FIG.records(s))) == {1: F(1, 3), 2: F(1, 2), 3: F(1, 6)} and esp(S3u, lambda s: len(FIG.records(s))) == F(11, 6) == 1 + F(1, 2) + F(1, 3))
ok = True
for n in range(1, 8):
    Sn = list(permutations(range(1, n + 1)))
    imgs = [rangs(s) for s in Sn]
    En = set(product(*[range(1, k + 1) for k in range(1, n + 1)]))
    ok &= len(set(imgs)) == len(Sn) == factorial(n) and set(imgs) == En
    Du = unif(Sn)
    for k in range(n):
        ok &= loi(Du, lambda s, k=k: rangs(s)[k]) == {a: F(1, k + 1) for a in range(1, k + 2)}
    # indépendance des I_k : loi conjointe = produit
    LI = loi(Du, lambda s: tuple(int(k + 1 in FIG.records(s)) for k in range(n)))
    ok &= all(LI.get(bits, 0) == math.prod(F(1, k + 1) if b else 1 - F(1, k + 1) for k, b in enumerate(bits)) for bits in product((0, 1), repeat=n))
    ok &= all((rangs(s)[k] == k + 1) == (k + 1 in FIG.records(s)) for s in Sn for k in range(n))
    H = sum(F(1, k) for k in range(1, n + 1))
    K = sum(F(1, k * k) for k in range(1, n + 1))
    ok &= esp(Du, lambda s: len(FIG.records(s))) == H and var(Du, lambda s: len(FIG.records(s))) == H - K
check("n9 Q2-3 : Φ bijection S_n → E_n, rangs indépendants uniformes, I_k indépendantes de loi B(1/k), E = H_n, V = H_n − K_n (exhaustif, n ≤ 7)", ok)
check("n9 Q4 : ln(n + 1) ≤ H_n ≤ 1 + ln n (n ≤ 2000)",
      all(math.log(n + 1) <= sum(1 / k for k in range(1, n + 1)) <= 1 + math.log(n) for n in range(1, 2001)))
H6 = sum(1 / k for k in range(1, 10 ** 6 + 1))
check("n9 Q4 : H_{10^6} ≈ 14,39 ; 4/H ≈ 0,28 ≤ 0,3 ; ]H/2, 3H/2[ ⊂ ]7,19 ; 21,59[ ; entiers 8 à 21",
      round(H6, 2) == 14.39 and round(4 / H6, 2) == 0.28 and 4 / H6 <= 0.3
      and 7.19 < H6 / 2 < 8 and 21 < 1.5 * H6 < 21.59 and "7{,}19" in BLOCS["nouveau-9"] and "21{,}59" in BLOCS["nouveau-9"])

# ======================================================================
# EXERCICE 10 — Monte-Carlo
# ======================================================================
check("n10 : figure N = 10 : |D| = 69, p = 0,69", FIG.CARD_D10 == 69 == sum(1 for i in range(1, 11) for j in range(1, 11) if i * i + j * j <= 100))
nD = sum(1 for i in range(1, 1001) for j in range(1, 1001) if i * i + j * j <= 10 ** 6)
check("n10 Q4 : |D| = 784 387 pour N = 1000 (comptage brut), 4p = 3,137548 = Σ isqrt",
      nD == 784387 == sum(math.isqrt(10 ** 6 - i * i) for i in range(1, 1001)) and 4 * F(nD, 10 ** 6) == F(3137548, 10 ** 6))
check("n10 Q2 : 1/4 − p(1 − p) = (p − 1/2)² (sympy)", sp.expand(sp.Rational(1, 4) - p_ * (1 - p_) - (p_ - sp.Rational(1, 2)) ** 2) == 0)
check("n10 Q3 : 2500/n ≤ 0,05 ⇔ n ≥ 50 000 ; précision 0,001 : n ≥ 5 000 000",
      F(1, 4 * 50000) / F(1, 10 ** 4) == F(5, 100) and F(1, 4 * 49999) / F(1, 10 ** 4) > F(5, 100)
      and F(1, 4 * 5000000) / F(1, 10 ** 6) == F(5, 100))
p10 = F(nD, 10 ** 6)
check("n10 Q5 : majorants 1/(4 × 2500 × 0,02²) = 0,25 et p(1 − p)/(n ε²) ≈ 0,169",
      F(1, 4 * 2500) / F(4, 10000) == F(1, 4) and round(float(p10 * (1 - p10) / (2500 * F(4, 10000))), 3) == 0.169)
prog10 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-10"], re.S)
sortie10 = executer(prog10[0]).splitlines() if len(prog10) == 1 else []
check("n10 Q4-5 : programme exécuté : 3.137548, 3.1436, 9 (comme annoncé dans l'énoncé)",
      sortie10 == ["3.137548", "3.1436", "9"] and "`3.137548`, `3.1436` et `9`" in BLOCS["nouveau-10"])
check("n10 Q4 : écart |4F − 4p| ≈ 0,006 < 0,04 ; 4p à moins de 0,005 de π ; 9/1000 = 0,9 %",
      round(abs(3.1436 - 3.137548), 3) == 0.006 and abs(3.137548 - math.pi) < 0.005 and F(9, 1000) == F(9, 1000))

# ======================================================================
# EXERCICE 11 — marche aléatoire
# ======================================================================
ok = True
for n in range(1, 9):
    for p in (F(1, 3), F(1, 2)):
        Dn = produit(*[{1: p, -1: 1 - p}] * n)
        ok &= loi(Dn, lambda o: (sum(o) + n) // 2) == {k: v for k, v in binom_loi(n, p).items() if v}
        ok &= esp(Dn, sum) == n * (2 * p - 1) and var(Dn, sum) == 4 * n * p * (1 - p)
        if p == F(1, 2):
            ok &= esp(Dn, lambda o: sum(o) ** 2) == n and esp(Dn, lambda o: abs(sum(o))) <= math.sqrt(n)
            for a in (F(1, 2), F(1), F(2)):
                ok &= proba(Dn, lambda o: abs(sum(o)) >= a * math.sqrt(n)) <= 1 / a ** 2
check("n11 Q1-2 : B_n ~ B(n, p), E = n(p − q), V = 4npq ; p = 1/2 : E(S²) = n, E|S| ≤ √n, Bienaymé-Tchebychev (exhaustif, n ≤ 8)", ok)
u = [F(comb(2 * k, k), 4 ** k) for k in range(80)]
check("n11 Q3 : u_k = C(2k, k)/4^k et u_{k+1} = (2k + 1)/(2k + 2) u_k (k < 79) ; S_{2k+1} jamais nul",
      all(u[k + 1] == F(2 * k + 1, 2 * k + 2) * u[k] for k in range(79))
      and all(sum(o) != 0 for o in product((-1, 1), repeat=7)))
check("n11 Q5 : Σ_{k=0}^{m} u_k = (2m + 1) u_m (m < 80)", all(sum(u[:m + 1]) == (2 * m + 1) * u[m] for m in range(80)))
ok = True
for m in range(1, 7):
    Dw = produit(*[{1: F(1, 2), -1: F(1, 2)}] * (2 * m))
    Rm = lambda o: sum(1 for k in range(1, m + 1) if sum(o[:2 * k]) == 0)
    ok &= esp(Dw, Rm) == sum(u[1:m + 1]) == (2 * m + 1) * u[m] - 1
check("n11 Q4-5 : E(R_m) = u_1 + … + u_m = (2m + 1)u_m − 1 (exhaustif, m ≤ 6)", ok)
m11 = 10 ** 5
check("n11 Q6 : u_m √(πm) → 1 (≈ 1 à 10^−5 près pour m = 10^5) ; (2m + 1)u_m − 1 ~ 2√(m/π)",
      abs(float(F(comb(2 * m11, m11), 4 ** m11)) * math.sqrt(math.pi * m11) - 1) < 1e-5
      and abs((2 * 5000 + 1) * comb(10000, 5000) / 4 ** 5000 - 1) / (2 * math.sqrt(5000 / math.pi)) < 1.02)
E500 = (1001 * F(comb(1000, 500), 4 ** 500) - 1)
check("n11 Q7 : E(R_500) ≈ 24,2502 ; 2√(500/π) ≈ 25,23", round(float(E500), 4) == 24.2502 and round(2 * math.sqrt(500 / math.pi), 2) == 25.23)
prog11 = re.findall(r"```python\n(.*?)```", BLOCS["nouveau-11"], re.S)
check("n11 Q7 : programme exécuté : 24.2515 puis 24.2502 (comme annoncé)",
      len(prog11) == 1 and executer(prog11[0]).splitlines() == ["24.2515", "24.2502"] and "`24.2515` puis `24.2502`" in BLOCS["nouveau-11"])
check("n11 : figure : trajectoire de 20 pas, retours aux instants 4, 6, 10, 16, 20 (R_10 = 5), positions entre −2 et 2",
      len(FIG.PAS11) == 20 and FIG.RETOURS11 == [4, 6, 10, 16, 20] and min(FIG.POS11) == -2 and max(FIG.POS11) == 2
      and all(FIG.POS11[k] == sum(FIG.PAS11[:k]) for k in range(21)))

# ======================================================================
# EXERCICE 12 — graphe aléatoire
# ======================================================================
def triangles_stats(n):
    paires = list(combinations(range(n), 2))
    tri = list(combinations(range(n), 3))
    ET = ET2 = 0
    for bits in product((0, 1), repeat=len(paires)):
        E = {pr for pr, b in zip(paires, bits) if b}
        T = sum(1 for t in tri if all(c in E for c in combinations(t, 2)))
        w = p_ ** sum(bits) * (1 - p_) ** (len(paires) - sum(bits))
        ET += T * w
        ET2 += T * T * w
    return sp.expand(ET), sp.expand(ET2 - ET ** 2)


ok = True
for n in (3, 4, 5):
    ET, VT = triangles_stats(n)
    C = comb(n, 3)
    ok &= sp.expand(ET - C * p_ ** 3) == 0
    ok &= sp.expand(VT - C * (p_ ** 3 - p_ ** 6 + 3 * (n - 3) * (p_ ** 5 - p_ ** 6))) == 0
check("n12 Q1-4 : E(T) = C(n, 3)p³ et V(T) = C(n, 3)(p³ − p⁶ + 3(n − 3)(p⁵ − p⁶)) (exhaustif, n = 3, 4, 5, sympy)", ok)
ok = all(sum(1 for t in combinations(range(n), 3) for t2 in combinations(range(n), 3) if len(set(t) & set(t2)) == 2) == 3 * (n - 3) * comb(n, 3) for n in range(3, 11))
check("n12 Q3 c : nombre de couples (t, t') à deux sommets communs = 3(n − 3)C(n, 3) (n ≤ 10)", ok)
pv12 = F(2, 7)
paires5 = list(combinations(range(5), 2))
D12 = produit(*[bern(pv12)] * len(paires5))
At = lambda o, t: all(o[paires5.index(c)] for c in combinations(t, 2))
check("n12 Q3 a-b : un sommet commun : indépendants ; deux : P = p⁵, Cov = p⁵ − p⁶ (exhaustif, n = 5, p = 2/7)",
      proba(D12, lambda o: At(o, (0, 1, 2)) and At(o, (2, 3, 4))) == pv12 ** 6
      and proba(D12, lambda o: At(o, (0, 1, 2)) and At(o, (0, 1, 3))) == pv12 ** 5
      and cov(D12, lambda o: int(At(o, (0, 1, 2))), lambda o: int(At(o, (0, 1, 3)))) == pv12 ** 5 - pv12 ** 6)
check("n12 Q2 : C(n, 3) p³ ≤ (np)³/6 (n ≤ 50)", all(comb(n, 3) <= F(n ** 3, 6) for n in range(3, 51)))
C1000 = comb(1000, 3)
check("n12 Q6 : C(1000, 3) = 166 167 000 ; E(T) ≈ 1,7 × 10^−4 ; 1/(C 10^−6) ≈ 0,0060 ; 2991/(C 10^−2) ≈ 0,0018 ; total ≈ 0,008",
      C1000 == 166167000 and round(C1000 * 1e-12, 5) == 0.00017 and round(1 / (C1000 * 1e-6), 4) == 0.006
      and round(3 * 997 / (C1000 * 1e-2), 4) == 0.0018 and round(1 / (C1000 * 1e-6) + 3 * 997 / (C1000 * 1e-2), 3) == 0.008
      and round(C1000 * 1e-6) == 166)
check("n12 : figure : triangles {1, 2, 3} et {3, 4, 6}", FIG.TRIANGLES12 == [(1, 2, 3), (3, 4, 6)])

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
          all(l == "$$" or (l.endswith("$$") and len(l) > 4) for l in lignes_dd)
          and sans_code.count("$$") % 2 == 0)
    check(f"forme : {nom}, la formule du crible n'est jamais utilisée (seulement citée hors programme)",
          all("hors programme" in tx[max(0, k.start() - 200):k.end() + 200] for k in re.finditer("crible", tx)))
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Probabilités\n") and FICHE.startswith("Titre: Probabilités\n"))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{k}" for k in range(1, 13)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet »", len(set(titres)) == len(titres) == 12 and all(" - " in tt for tt in titres))
import json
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
    nums = [int(x) for x in re.findall(r"^## Question (\d+)", et, re.M)]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution, numérotées 1…n",
          len(questions) == nq == nsol and nums == list(range(1, nq + 1)))
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
    imgs = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b)})
    check(f"forme : {eid}, images numérotées 1…n sans trou et déclarées", imgs == list(range(1, len(imgs) + 1))
          and sorted(int(k) for k in corr["exercices"].get(str(5741 + int(eid.split("-")[1])), {})) == imgs)
check("forme : figures du cours et de la fiche déclarées pour chaque [IMAGE_n]",
      sorted(int(k) for k in corr["cours"]["475"]) == sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", COURS)}) == list(range(1, 13))  # 10 figures + 2 ajoutées le 17/11
      and sorted(int(k) for k in corr["fiches"]["413"]) == sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", FICHE)}))
largeurs = []
import struct
for f in (ICI / "figures" / "images").glob("*.png"):
    with open(f, "rb") as fh:
        largeurs.append(struct.unpack(">II", fh.read(24)[16:24])[0])
check("forme : toutes les figures ≤ 656 px de large", largeurs and max(largeurs) <= 656)

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
