# -*- coding: utf-8 -*-
"""Chapitre 572 « Épreuve anticipée : sujets types » (Première, écrit le 27/11) : toutes les réponses des trois sujets
recalculées (fractions exactes, sympy), barème additionné (6 + 6 + 6 + 2 de langue), programmes Python exécutés, et
contrôle que les exemples du cours ne reprennent pas les données des sujets."""
import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_574.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_512.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]
x = sp.symbols("x")


def ok(c, m):
    N_[0] += 1
    assert c, m


S = [b for b in EXOS.split("\n===\n") if re.search(r"^Id: \S+", b, re.M)]
ok(len(S) == 3 and all(re.search(rf"^=== Type examen - Sujet 0{k} : ", s, re.M) for k, s in zip((1, 2, 3), S)), "trois sujets numérotés")


def points(txt):
    return [F(v.replace("{,}", ".")) for v in re.findall(r"::: point Barème\n\$([\d{},]+)\$ point", txt)]


for k, s in enumerate(S, 1):
    en = s.split("Énoncé:")[1].split("Étapes:")[0]
    et = s.split("Étapes:")[1].split("Solution:")[0]
    p1, ex1, ex2 = et.split("## Exercice 1")[0], et.split("## Exercice 1")[1].split("## Exercice 2")[0], et.split("## Exercice 2")[1]
    nq = [len(re.findall(r"^## Question \d+ : ", t, re.M)) for t in (p1, ex1, ex2)]
    ok(nq[0] == 12, f"sujet {k} : douze questions à réponses courtes")
    ok(points(p1) == [F(1, 2)] * 12, f"sujet {k} : 0,5 point par question courte")
    ok(sum(points(ex1)) == 6 and sum(points(ex2)) == 6 and len(points(ex1)) == nq[1] and len(points(ex2)) == nq[2],
       f"sujet {k} : barème des exercices {sum(points(ex1))} + {sum(points(ex2))}")
    ok(et.count("::: retenir") == 3, f"sujet {k} : un « À retenir » par partie")
    ok("::: remarque Consignes de l’épreuve" in en and "**2 heures**" in en and "**n’est pas autorisé**" in en, f"sujet {k} : consignes")
    ok("| Langue | Rédaction, vocabulaire, orthographe | $2$ |" in en and "| **Total** | | $20$ |" in en, f"sujet {k} : tableau du barème")
    ok("QCM" not in s and "calculatrice" in en, f"sujet {k} : pas de QCM")

# ================================================================ sujet 01
ok(F(5, 6) - F(3, 4) == F(1, 12) and 5 - 3 - 4 == -2 and 45 / F("0.75") == 60 and F("1.1") * F("1.2") == F("1.32"), "s1 Q1-Q4")
ok(set(sp.solve(x ** 2 - 3 * x, x)) == {0, 3} and all(((2 - t) * (t + 3) > 0) == (-3 < t < 2) for t in (-4, -3, 0, 1.9, 2, 3)), "s1 Q5-Q6")
ok(F(0 - 4, 2 - 0) == -2 and sp.diff(x ** 3 - 2 * x, x) == 3 * x ** 2 - 2 and 7 + 10 * (-2) == -13, "s1 Q7-Q9")
ok(sp.simplify(sp.exp(3 * x) * sp.exp(-x) / sp.exp(2 * x)) == 1 and F(12, 30) == F(2, 5), "s1 Q10-Q11")
g = -x ** 2 + 4 * x
ok(g.subs(x, 1) == 3 and sp.diff(g, x).subs(x, 1) == 2 and sp.expand(2 * (x - 1) + 3) == 2 * x + 1, "s1 Q12 : g(1) = 3, g'(1) = 2, T : y = 2x + 1")
A, B, C = sp.Matrix([1, 2]), sp.Matrix([5, 4]), sp.Matrix([3, -2])
AB, AC, BC = B - A, C - A, C - B
ok(list(AB) == [4, 2] and list(AC) == [2, -4] and AB.dot(AC) == 0, "s1 ex1 Q1")
ok(list(BC) == [-2, -6] and -2 * 1 - 6 * 2 + 14 == 0 and 1 + 3 * 2 - 7 == 0, "s1 ex1 Q2")
I = (B + C) / 2
ok(list(I) == [4, 1] and BC.dot(BC) == 40 and (1 - 4) ** 2 + (2 - 1) ** 2 == 10, "s1 ex1 Q3")
ok(3 * 5 - 4 - 11 == 0 and 3 * 3 - (-2) - 11 == 0, "s1 ex1 Q4 : (BC) : 3x - y - 11 = 0")
H = sp.solve([3 * x - sp.Symbol("y") - 11, x + 3 * sp.Symbol("y") - 7], [x, sp.Symbol("y")])
ok(H == {x: 4, sp.Symbol("y"): 1}, "s1 ex1 Q4 : H(4 ; 1)")
ok(AB.dot(AB) == 20 and AC.dot(AC) == 20 and F(20, 2) == 10 and math.isqrt(400) == 20, "s1 ex1 Q5 : aire 10")
Bx = -x ** 2 + 8 * x - 12
ok(Bx.subs(x, 2) == 0 and Bx.subs(x, 6) == 0 and sp.expand(-(x - 2) * (x - 6)) == Bx, "s1 ex2 Q1")
ok(all((Bx.subs(x, t) > 0) == (2 < t < 6) for t in (0, 1, 2, 3, 5.9, 6, 7, 8)), "s1 ex2 Q2")
ok(sp.diff(Bx, x) == -2 * x + 8 and Bx.subs(x, 4) == 4 and Bx.subs(x, 0) == -12 and Bx.subs(x, 8) == -12, "s1 ex2 Q3")
ok(sp.expand(sp.diff(Bx, x).subs(x, 2) * (x - 2) + Bx.subs(x, 2)) == 4 * x - 8, "s1 ex2 Q4")
M = sp.expand(Bx / x)
ok(sp.simplify(sp.diff(M, x) - (12 - x ** 2) / x ** 2) == 0, "s1 ex2 Q5 : M'(x)")
x0 = 2 * sp.sqrt(3)
ok(sp.simplify(M.subs(x, x0) - (8 - 4 * sp.sqrt(3))) == 0 and round(float(x0), 3) == 3.464 and round(8 - 4 * 1.732, 3) == 1.072, "s1 ex2 Q5 : maximum")
# ================================================================ sujet 02
ok(F(2, 3) * F(9, 4) - 1 == F(1, 2) and sp.sqrt(48) == 4 * sp.sqrt(3) and F(92 - 80, 80) == F("0.15"), "s2 Q1-Q3")
ok(1 / F("1.25") == F("0.8") and F("1.25") * F("0.75") == F("0.9375"), "s2 Q4")
ok(sp.expand((3 * x - 2) ** 2) == 9 * x ** 2 - 12 * x + 4 and set(sp.solve((x - 5) * (2 * x + 1), x)) == {5, sp.Rational(-1, 2)}, "s2 Q5-Q6")
ok(all((t * t - 4 < 0) == (-2 < t < 2) for t in (-3, -2, 0, 1.9, 2, 3)) and F(-3 - 3, 2 - (-1)) == -2, "s2 Q7-Q8")
ok(3 * 2 ** 5 == 96 and sp.diff(4 * sp.exp(2 * x), x) == 8 * sp.exp(2 * x) and sp.cos(2 * sp.pi / 3) == sp.Rational(-1, 2), "s2 Q9-Q11")
ok(15 - 9 == 6 and 18 - 6 == 12, "s2 Q12")
pBR = F(3, 5) * F(1, 10)
pR = pBR + F(2, 5) * F(1, 20)
ok(pBR == F(3, 50) and pR == F(2, 25) and pBR / pR == F(3, 4), "s2 ex1 Q2-Q4")
ok(F(3, 5) * F(9, 10) == F(27, 50) and F(2, 5) * F(19, 20) == F(19, 50), "s2 ex1 : chemins de l’arbre (0,54 et 0,38)")
p = F(2, 25)
loi = {0: (1 - p) ** 2, 1: 2 * p * (1 - p), 2: p ** 2}
ok(loi == {0: F("0.8464"), 1: F("0.1472"), 2: F("0.0064")} and sum(loi.values()) == 1, "s2 ex1 Q5")
ok(F("0.92") ** 2 == F("0.8464") and F("0.08") * F("0.92") == F("0.0736"), "s2 ex1 : aide au calcul")
ok(sum(k * v for k, v in loi.items()) == F("0.16") == 2 * p, "s2 ex1 Q6")
u = [F(400)]
for _ in range(20):
    u.append(F(4, 5) * u[-1] + 100)
ok(u[1] == 420 and u[2] == 436 and all(u[n] == 500 - 100 * F(4, 5) ** n for n in range(21)), "s2 ex2 Q1-Q4")
ok(all(u[n] < u[n + 1] for n in range(20)) and min(n for n in range(21) if u[n] > 480) == 8, "s2 ex2 Q4-Q5")
ok(round(0.8 ** 7, 2) == 0.21 and round(0.8 ** 8, 2) == 0.17 and round(float(u[8]), 1) == 483.2, "s2 ex2 : aide au calcul, figure")
code = re.findall(r"```python\n(.*?)```", S[1].split("Étapes:")[1], re.S)
ok(len(code) == 1, "s2 : un programme dans le corrigé")
ns = {}
exec(code[0], ns)
ok(ns["seuil"]() == 8, "s2 ex2 Q5 : seuil() renvoie 8")
# ================================================================ sujet 03
ok(1 - F(1, 3) + F(1, 9) == F(7, 9) and F("0.00045") * 2000 == F("0.9") and F("1.05") ** 2 == F("1.1025"), "s3 Q1-Q3")
ok(F("0.35") * 60 == 21 and sp.factor(x ** 2 - 10 * x + 25) == (x - 5) ** 2, "s3 Q4-Q5")
ok(all((2 * t - 7 > 3 * t + 1) == (t < -8) for t in (-10, -8, -7, 0)) and (-3) ** 2 - 4 * 2 * (-2) == 25, "s3 Q6-Q7")
ok(sp.expand(-1 * (x - 2) + 3) == -x + 5 and 20 * 21 // 2 == 210 and sum(range(21)) == 210, "s3 Q8-Q9")
fp = lambda t: 2 * t + 2  # noqa: E731
ok(fp(-1) == 0 and fp(0) == 2 and all((fp(t / 10) >= 0) == (t / 10 >= -1) for t in range(-30, 21)), "s3 Q10")
ok(0 * F("0.1") + 1 * F("0.3") + 2 * F("0.4") + 3 * F("0.2") == F("1.7") and F("0.1") + F("0.3") + F("0.4") + F("0.2") == 1, "s3 Q11")
ok(F("0.5") * F("0.4") == F("0.2"), "s3 Q12")
f = (x + 1) * sp.exp(-x)
ok(sp.simplify(sp.diff(f, x) + x * sp.exp(-x)) == 0, "s3 ex1 Q1")
ok(f.subs(x, -2) == -sp.exp(2) and f.subs(x, 0) == 1 and f.subs(x, 4) == 5 * sp.exp(-4), "s3 ex1 Q2")
ok(sp.solve(f, x) == [-1] and sp.diff(f, x).subs(x, -1) == sp.E and f.subs(x, -1) == 0, "s3 ex1 Q3-Q4")
ok(all(float(f.subs(x, t / 10)) <= 1 + 1e-12 for t in range(-20, 41)), "s3 ex1 Q5")
A3, B3, D3 = sp.Matrix([0, 0]), sp.Matrix([4, 0]), sp.Matrix([0, 4])
C3 = sp.Matrix([4, 4])
I3, J3 = (C3 + D3) / 2, (B3 + C3) / 2
ok(list(I3) == [2, 4] and list(J3) == [4, 2] and (B3 - A3).dot(I3 - A3) == 8 == 4 * 2, "s3 ex2 Q1-Q2")
ok((I3 - A3).dot(J3 - A3) == 16 and (I3 - A3).dot(I3 - A3) == 20 and F(16, 20) == F(4, 5), "s3 ex2 Q2-Q3")
ok(20 + 20 - 2 * 16 == 8 and (J3 - I3).dot(J3 - I3) == 8, "s3 ex2 Q4")
ok((J3 - D3).dot(I3 - A3) == 0 and list(J3 - D3) == [4, -2], "s3 ex2 Q5")
P_ = sp.Matrix([sp.Rational(8, 5), sp.Rational(16, 5)])
ok((P_ - A3).dot(sp.Matrix([4, -2])) == 0 and (P_ - D3).dot(sp.Matrix([2, 4])) == 0, "figure : pied de la perpendiculaire en (1,6 ; 3,2)")

# ================================================================ cours et fiche : exemples distincts des sujets
code = re.findall(r"```python\n(.*?)```", COURS, re.S)
ns = {}
exec(code[0], ns)
v = [F(20)]
for _ in range(8):
    v.append(F(1, 2) * v[-1] + 30)
ok(ns["seuil"]() == 6 and v[5] == F("58.75") and v[6] == F("59.375") and all(v[n] == 60 - 40 * F(1, 2) ** n for n in range(9)), "cours : suite et seuil")
ok(F("0.96") ** 2 == F("0.9216") and F("0.5") * 36 + 30 == 48 and F("0.06") / F("0.09") == F(2, 3) and round(5 - 2 * 1.414, 3) == 2.172, "cours III")
ok(sp.expand(-(x - 1) * (x - 5)) == -x ** 2 + 6 * x - 5 and (-x ** 2 + 6 * x - 5).subs(x, 3) == 4, "cours : signe, maximum 4 en 3")
ok(sp.expand(9 * (x - 2) + 2) == 9 * x - 16 and (x ** 3 - 3 * x).subs(x, 2) == 2 and sp.diff(x ** 3 - 3 * x, x).subs(x, 2) == 9, "cours : tangente")
ok(sp.simplify(sp.diff((2 * x - 1) * sp.exp(-x), x) - (3 - 2 * x) * sp.exp(-x)) == 0, "cours : (2x - 1)e^(-x)")
ok(sp.cos(3 * sp.pi / 4) == -sp.sqrt(2) / 2 and sp.sin(-sp.pi / 6) == sp.Rational(-1, 2), "cours : trigonométrie")
ok(F(2, 5) * F(3, 20) + F(3, 5) * F(1, 20) == F(9, 100) and F(6, 100) / F(9, 100) == F(2, 3), "cours : bus et retards")
ok([k ** 2 for k in range(5)] == [0, 1, 4, 9, 16], "cours : liste en compréhension")
gx = x ** 2 - 6 * x + 8
ok(gx.subs(x, 2) == 0 and gx.subs(x, 4) == 0 and gx.subs(x, 3) == -1, "cours : exemple de rédaction")
for interdit in ("0{,}92^2", "0{,}8 \\times 420", "x^2 - 4 \\lt 0", "x^3 - 2x", "\\cos\\frac{2\\pi}{3}", "(x + 1)e^{-x}",
                 "-x^2 + 8x - 12", "$346$", "0{,}06}{0{,}08}"):
    ok(interdit not in COURS and interdit not in FICHE, f"cours et fiche ne donnent pas la réponse d’un sujet : {interdit}")
ok(len(COURS) >= 14000 and COURS.count("[IMAGE_") == 3, "cours : longueur, trois figures")
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
