# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de diagonalisation : valeurs propres et vecteurs propres ».

    python -X utf8 contenu/exercices-corriges-maths-superieur/diagonalisation-valeurs-propres/verifier.py

1. Registre : chaque formule chiffrée de la page est recalculée ici avec sympy
   (polynômes caractéristiques, noyaux, matrices de passage, puissances,
   inverses, solutions du système différentiel), à partir des seules matrices
   de l'énoncé. Les matrices écrites dans la page sont reconstruites à partir
   des calculs : une seule erreur de coefficient rend la formule inconnue.
2. Les figures sont tracées avec les mêmes matrices (comparées ici) : images
   des vecteurs, droites propres, vue en perspective (rotation directe, plan
   x + y + z = 0, partie cachée), ellipse, champ de vecteurs, trajectoires.
3. Les textes des images donnent les bonnes valeurs, sans donner les réponses
   dans les énoncés ; forme, référencement et FAQ (module commun).
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "scripts" / "ressources"))
sys.path.insert(0, str(ICI / "figures"))
from verif_exercices_superieur import VRAI, Page, approx  # noqa: E402
import figures as FIG  # noqa: E402

P = Page(ICI, matiere="maths")
ok = P.ok
lam, t, n = sp.symbols("lambda t n")
a, b = sp.symbols("a b")
I2, I3 = sp.eye(2), sp.eye(3)


def pm(M):
    """Écriture LaTeX d'une matrice, telle que la page l'écrit."""
    M = sp.Matrix(M)
    return r"\begin{pmatrix} " + r" \\ ".join(" & ".join(sp.latex(M[i, j]) for j in range(M.cols)) for i in range(M.rows)) + r" \end{pmatrix}"


def car(M):
    return sp.expand((lam * sp.eye(M.rows) - M).det())


def vec(v):
    return "(" + ", ".join(sp.latex(sp.nsimplify(x)) for x in v) + ")"


# ---------------------------------------------------------------- les matrices de l'énoncé, et celles des figures
A1 = sp.Matrix([[4, 1], [2, 3]])
A2 = sp.Matrix([[2, 1, 1], [1, 2, 1], [1, 1, 2]])
M1 = sp.Matrix([[3, 1], [-1, 1]])
M2 = sp.Matrix([[0, -1], [1, 0]])
M3 = sp.Matrix([[1, 2], [2, 1]])
A4 = sp.Matrix([[-2, 1], [1, -2]])
ok(A1 == sp.Matrix(FIG.EX1_A) and A2 == sp.Matrix(FIG.EX2_A) and A4 == sp.Matrix(FIG.EX4_A), "figures : matrices des exercices 1, 2 et 4")
ok(M1 == sp.Matrix(FIG.EX3_M1) and M2 == sp.Matrix(FIG.EX3_M2) and M3 == sp.Matrix(FIG.EX3_M3), "figures : matrices de l’exercice 3")

# ---------------------------------------------------------------- exercice 1
chi1 = car(A1)
ok(chi1 == lam ** 2 - 7 * lam + 10 and sp.factor(chi1) == (lam - 2) * (lam - 5), "ex1 : polynôme caractéristique")
v1, v2 = sp.Matrix(FIG.EX1_V[5]), sp.Matrix(FIG.EX1_V[2])
ok(A1 * v1 == 5 * v1 and A1 * v2 == 2 * v2 and list(v1) == [1, 1] and list(v2) == [1, -2], "ex1 : vecteurs propres")
ok((A1 - 5 * I2).rank() == 1 and (A1 - 2 * I2).rank() == 1, "ex1 : sous-espaces propres de dimension 1")
P1, D1 = sp.Matrix.hstack(v1, v2), sp.diag(5, 2)
ok(P1 * D1 * P1.inv() == A1 and P1.det() == -3, "ex1 : A = PDP⁻¹")
Dn = sp.diag(5 ** n, 2 ** n)
An = sp.Rational(1, 3) * sp.Matrix([[2 * 5 ** n + 2 ** n, 5 ** n - 2 ** n], [2 * 5 ** n - 2 ** (n + 1), 5 ** n + 2 ** (n + 1)]])
ok(all(An.subs(n, k) == A1 ** k for k in range(8)), "ex1 : formule de Aⁿ")
ok(sp.simplify(P1 * Dn * P1.inv() - An) == sp.zeros(2), "ex1 : PDⁿP⁻¹")
ok(sp.simplify(P1 * Dn - sp.Matrix([[5 ** n, 2 ** n], [5 ** n, -2 ** (n + 1)]])) == sp.zeros(2), "ex1 : PDⁿ")
ok(3 * P1.inv() == sp.Matrix([[2, 1], [1, -1]]), "ex1 : 3P⁻¹")
rapport = (2 * 5 ** n - 2 ** (n + 1)) / (2 * 5 ** n + 2 ** n)
for k in range(1, 9):
    x, y = FIG.puissance_e1(k)
    ok(sp.Rational(y.numerator * x.denominator, y.denominator * x.numerator) == rapport.subs(n, k), f"ex1 : rapport y_n/x_n pour n = {k}")
ok(sp.limit(rapport, n, sp.oo) == 1, "ex1 : le rapport tend vers 1")

# ---------------------------------------------------------------- exercice 2
w1, w2, w3 = (sp.Matrix(v) for v in FIG.EX2_V)
ok((A2 - I3).rank() == 1 and (A2 - I3) == sp.ones(3, 3), "ex2 : A − I₃ de rang 1")
ok(A2 * w1 == w1 and A2 * w2 == w2 and A2 * w3 == 4 * w3, "ex2 : vecteurs propres")
ok(sp.Matrix.hstack(w1, w2).rank() == 2 and all(sum(v) == 0 for v in (w1, w2)), "ex2 : base du plan x + y + z = 0")
ok(sp.factor(car(A2)) == (lam - 1) ** 2 * (lam - 4), "ex2 : valeurs propres 1 (double) et 4")
P2, D2 = sp.Matrix.hstack(w1, w2, w3), sp.diag(1, 1, 4)
ok(P2.det() == 3 and P2 * D2 * P2.inv() == A2, "ex2 : diagonalisation")
ok(P2[0, 0] * P2.minor(0, 0) - P2[0, 1] * P2.minor(0, 1) + P2[0, 2] * P2.minor(0, 2) == 3 and P2.minor(0, 0) == 2 and P2.minor(0, 2) == 1,
   "ex2 : développement du déterminant de P")
ok(A2 ** 2 - 5 * A2 + 4 * I3 == sp.zeros(3) and A2.inv() == (5 * I3 - A2) / 4, "ex2 : polynôme annulateur et inverse")
ok((A2 - 5 * I3).det() == -16 and w1.dot(w3) == 0 and w2.dot(w3) == 0, "ex2 : det(A − 5I₃) = −16, E₄ orthogonale à E₁")
P.ecrit(r"son déterminant vaut $-16$")
ok((A2 - I3).rank() == 1, "ex2 : rang de A − I₃")
P.ecrit("Ses trois lignes sont égales et non nulles : son rang vaut $1$")

# ---------------------------------------------------------------- exercice 3
ok(sp.factor(car(M1)) == (lam - 2) ** 2 and (M1 - 2 * I2).rank() == 1 and M1 * sp.Matrix([1, -1]) == 2 * sp.Matrix([1, -1]), "ex3 : M₁")
ok(car(M2) == lam ** 2 + 1 and all(not r.is_real for r in sp.solve(car(M2), lam)), "ex3 : M₂ sans valeur propre réelle")
PC = sp.Matrix([[1, 1], [-sp.I, sp.I]])
ok(sp.simplify(PC * sp.diag(sp.I, -sp.I) * PC.inv() - M2) == sp.zeros(2), "ex3 : M₂ diagonalisable sur C")
ok(sp.factor(car(M3)) == (lam - 3) * (lam + 1), "ex3 : M₃")
Q3 = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
ok(sp.simplify(Q3.T * Q3) == I2 and sp.simplify(Q3 * sp.diag(3, -1) * Q3.T - M3) == sp.zeros(2), "ex3 : M₃ = PDPᵀ")

# ---------------------------------------------------------------- exercice 4
ok(sp.factor(car(A4)) == (lam + 1) * (lam + 3), "ex4 : valeurs propres −1 et −3")
P4, D4 = sp.Matrix([[1, 1], [1, -1]]), sp.diag(-1, -3)
ok(P4 * D4 * P4.inv() == A4 and P4.inv() == sp.Matrix([[1, 1], [1, -1]]) / 2, "ex4 : diagonalisation")
Xg = a * sp.exp(-t) * sp.Matrix([1, 1]) + b * sp.exp(-3 * t) * sp.Matrix([1, -1])
ok(sp.simplify(Xg.diff(t) - A4 * Xg) == sp.zeros(2, 1), "ex4 : solution générale")
X = Xg.subs({a: 2, b: 1})
x_t, y_t = X[0], X[1]
ok(X.subs(t, 0) == sp.Matrix(FIG.EX4_X0) and list(FIG.EX4_X0) == [3, 1], "ex4 : conditions initiales")
ok(all(abs(float(x_t.subs(t, s)) - FIG.ex4_x(s)) < 1e-12 and abs(float(y_t.subs(t, s)) - FIG.ex4_y(s)) < 1e-12 for s in (0, 0.3, 1, 2.5)), "ex4 : courbes des figures")
ok(all(abs(FIG.ex4_sol(2, 1, s)[0] - FIG.ex4_x(s)) < 1e-12 for s in (0, 0.7, 3)), "ex4 : ex4_sol")
tstar = sp.log(sp.Rational(3, 2)) / 2
ok(sp.simplify(sp.diff(y_t, t).subs(t, tstar)) == 0 and sp.diff(y_t, t).subs(t, 0) == 1, "ex4 : maximum de y")
ymax = sp.Rational(4, 3) * sp.sqrt(sp.Rational(2, 3))
ok(sp.simplify(y_t.subs(t, tstar) - ymax) == 0 and approx(float(ymax), "1,09") and approx(float(tstar), "0,20"), "ex4 : valeur du maximum")
ok(abs(FIG.T_MAX - float(tstar)) < 1e-12, "figures : instant du maximum")
ok(round(float(tstar) * 60) == 12, "ex4 : environ 12 minutes")
P.ecrit("soit environ $12$ minutes")
ok(approx(float(x_t.subs(t, 1)), "0,79"), "ex4 : x(1) ≈ 0,79")
P.ecrit("la bonne valeur, calculée à la question 3, est $0{,}79$")
seuil = sp.log(50) / 2
ok(approx(float(seuil), "1,96") and abs(math.exp(-2 * float(seuil)) / 2 - 0.01) < 1e-12, "ex4 : seuil de 1 %")

# ---------------------------------------------------------------- 1. registre
L = sp.latex
REG = {
    # rappels
    r"\chi_A(\lambda) = \lambda^2 - \mathrm{tr}(A)\,\lambda + \det(A)":
        (lambda M: sp.expand(car(M) - (lam ** 2 - M.trace() * lam + M.det())) == 0)(sp.Matrix(2, 2, sp.symbols("p q r s"))),
    r"X \neq 0": VRAI,
    r"A = PDP^{-1}": VRAI,
    r"\chi_A(\lambda) = \det(\lambda I_2 - A)": VRAI,
    r"E_\lambda = \ker(A - \lambda I_2)": VRAI,
    r"(A - \lambda I_2)X = 0": VRAI,
    r"\dim E_\lambda = 3 - \mathrm{rg}(A - \lambda I_3)": VRAI,
    # exercice 1
    f"A = {pm(A1)}": True,
    "Ae_1 = (4, 2)": list(A1 * sp.Matrix([1, 0])) == [4, 2],
    "Ae_2 = (1, 3)": list(A1 * sp.Matrix([0, 1])) == [1, 3],
    r"\mathrm{tr}(A) = 4 + 3 = 7": A1.trace() == 7 and (A1[0, 0], A1[1, 1]) == (4, 3),
    r"\det(A) = 4 \times 3 - 1 \times 2 = 10": A1.det() == 4 * 3 - 1 * 2 == 10,
    rf"\begin{{aligned}} \chi_A(\lambda) &= \lambda^2 - {A1.trace()}\lambda + {A1.det()} \\ &= (\lambda - 2)(\lambda - 5) \end{{aligned}}":
        sp.factor(chi1) == (lam - 2) * (lam - 5),
    "2 + 5 = 7": 2 + 5 == A1.trace(),
    r"2 \times 5 = 10": 2 * 5 == A1.det(),
    r"\chi_A(\lambda) = (\lambda - 2)(\lambda - 5)": sp.factor(chi1) == (lam - 2) * (lam - 5),
    r"6 \times 5 - 1 \times 2 = 28": (A1 + 2 * I2) == sp.Matrix([[6, 1], [2, 5]]) and (A1 + 2 * I2).det() == 28,
    f"A - 5I_2 = {pm(A1 - 5 * I2)}": True,
    "-x + y = 0": list((A1 - 5 * I2).row(0)) == [-1, 1],
    r"E_5 = \mathrm{Vect}(v_1)": len((A1 - 5 * I2).nullspace()) == 1 and sp.Matrix.hstack((A1 - 5 * I2).nullspace()[0], v1).rank() == 1,
    "v_1 = (1, 1)": list(v1) == [1, 1],
    f"A - 2I_2 = {pm(A1 - 2 * I2)}": True,
    "2x + y = 0": list((A1 - 2 * I2).row(0)) == [2, 1],
    "y = -2x": v2[1] == -2 * v2[0],
    r"E_2 = \mathrm{Vect}(v_2)": sp.Matrix.hstack((A1 - 2 * I2).nullspace()[0], v2).rank() == 1,
    "v_2 = (1, -2)": list(v2) == [1, -2],
    "Av_1 = (4 + 1, 2 + 3) = (5, 5) = 5v_1": list(A1 * v1) == [4 + 1, 2 + 3] == [5, 5],
    "Av_2 = (4 - 2, 2 - 6) = (2, -4) = 2v_2": list(A1 * v2) == [4 - 2, 2 - 6] == [2, -4],
    "A(3, 3) = (15, 15)": list(A1 * sp.Matrix([3, 3])) == [15, 15],
    rf"\begin{{aligned}} P &= {pm(P1)} \\ D &= {pm(D1)} \end{{aligned}}": P1 * D1 * P1.inv() == A1,
    r"\det(P) = 1 \times (-2) - 1 \times 1 = -3": P1.det() == 1 * (-2) - 1 * 1 == -3,
    rf"P^{{-1}} = \frac{{1}}{{3}}{pm(3 * P1.inv())}": True,
    f"AP = {pm(A1 * P1)} = PD": A1 * P1 == P1 * D1,
    "Av_1 = 5v_1": A1 * v1 == 5 * v1,
    "Av_2 = 2v_2": A1 * v2 == 2 * v2,
    r"D = \mathrm{diag}(5, 2)": D1 == sp.diag(5, 2),
    r"D' = \mathrm{diag}(2, 5)": VRAI,
    r"PD'P^{-1} \neq A": P1 * sp.diag(2, 5) * P1.inv() != A1,
    "2v_1 = (2, 2)": list(2 * v1) == [2, 2],
    "Av_1 = (5, 5)": list(A1 * v1) == [5, 5],
    r"A^n = PD^nP^{-1}": all(P1 * D1 ** k * P1.inv() == A1 ** k for k in range(6)),
    r"D^n = \begin{pmatrix} 5^n & 0 \\ 0 & 2^n \end{pmatrix}": D1 == sp.diag(5, 2),
    r"\begin{aligned} PD^n &= \begin{pmatrix} 5^n & 2^n \\ 5^n & -2^{n+1} \end{pmatrix} \\ A^n &= \frac{1}{3}\,PD^n\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix} \end{aligned}":
        sp.simplify(P1 * Dn * sp.Matrix([[2, 1], [1, -1]]) / 3 - An) == sp.zeros(2),
    "n = 1": VRAI,
    "n = 2": VRAI,
    rf"\frac{{1}}{{3}}{pm(3 * An.subs(n, 1))} = A": An.subs(n, 1) == A1,
    r"A^ne_1 = (x_n, y_n)": VRAI,
    r"\frac{y_n}{x_n} = \frac{2 \cdot 5^n - 2^{n+1}}{2 \cdot 5^n + 2^n}": all(rapport.subs(n, k) == (A1 ** k)[1, 0] / (A1 ** k)[0, 0] for k in range(6)),
    r"A^n = \frac{1}{3}\begin{pmatrix} 2 \cdot 5^n + 2^n & 5^n - 2^n \\ 2 \cdot 5^n - 2^{n+1} & 5^n + 2^{n+1} \end{pmatrix}": all(An.subs(n, k) == A1 ** k for k in range(8)),
    f"A^2 = {pm(A1 ** 2)}": True,
    # exercice 2
    f"A = {pm(A2)}": True,
    f"A - I_3 = {pm(A2 - I3)}": True,
    r"E_1 = \ker(A - I_3)": VRAI,
    "x + y + z = 0": all(sum(v) == 0 for v in (A2 - I3).nullspace()) and len((A2 - I3).nullspace()) == 2,
    "3 - 1 = 2": 3 - (A2 - I3).rank() == 2,
    "v_1 = (1, -1, 0)": list(w1) == [1, -1, 0],
    "v_2 = (0, 1, -1)": list(w2) == [0, 1, -1],
    r"\mathrm{rg}(A - I_3) = 1": (A2 - I3).rank() == 1,
    r"\dim E_1 = 3 - 1 = 2": len((A2 - I3).nullspace()) == 2,
    r"\dim E_1 = 2": len((A2 - I3).nullspace()) == 2,
    "1 + 1 + 1 = 3": 1 + 1 + 1 == 3 != A2.trace(),
    r"\mathrm{tr}(A) = 2 + 2 + 2 = 6": A2.trace() == 6,
    r"1 + 1 + \lambda = 6": 1 + 1 + 4 == A2.trace(),
    r"\lambda = 4": A2 * w3 == 4 * w3,
    "A(1, 1, 1) = (4, 4, 4)": list(A2 * sp.Matrix([1, 1, 1])) == [4, 4, 4],
    "v_3 = (1, 1, 1)": list(w3) == [1, 1, 1],
    r"E_4 = \mathrm{Vect}(v_3)": len((A2 - 4 * I3).nullspace()) == 1,
    r"1 + \lambda = 6": (A2 - 5 * I3).det() != 0,
    r"\lambda = 5": 1 + 5 == 6 and (A2 - 5 * I3).det() == -16,
    r"\dim E_1 + \dim E_4 = 2 + 1 = 3": len((A2 - I3).nullspace()) + len((A2 - 4 * I3).nullspace()) == 3,
    rf"\begin{{aligned}} P &= {pm(P2)} \\ D &= {pm(D2)} \end{{aligned}}": P2 * D2 * P2.inv() == A2,
    r"1 \times 2 - 0 + 1 \times 1 = 3": P2.det() == 1 * 2 - 0 + 1 * 1,
    "Av_1 = v_1": A2 * w1 == w1,
    "Av_2 = v_2": A2 * w2 == w2,
    "Av_3 = 4v_3": A2 * w3 == 4 * w3,
    r"\begin{aligned} Av_1 &= (2 - 1, 1 - 2, 1 - 1) \\ &= (1, -1, 0) \end{aligned}": list(A2 * w1) == [2 - 1, 1 - 2, 1 - 1] == [1, -1, 0],
    r"D = \mathrm{diag}(1, 1, 4)": D2 == sp.diag(1, 1, 4),
    "-2v_1 = (-2, 2, 0)": list(-2 * w1) == [-2, 2, 0] and sp.Matrix.hstack(w1, -2 * w1, w3).det() == 0,
    r"\begin{aligned} &(A - I_3)(A - 4I_3) \\ &= P(D - I_3)(D - 4I_3)P^{-1} \end{aligned}": (A2 - I3) * (A2 - 4 * I3) == P2 * (D2 - I3) * (D2 - 4 * I3) * P2.inv(),
    r"D - I_3 = \mathrm{diag}(0, 0, 3)": D2 - I3 == sp.diag(0, 0, 3),
    r"D - 4I_3 = \mathrm{diag}(-3, -3, 0)": D2 - 4 * I3 == sp.diag(-3, -3, 0),
    "A^2 - 5A + 4I_3 = 0": A2 ** 2 - 5 * A2 + 4 * I3 == sp.zeros(3),
    f"A^2 = {pm(A2 ** 2)} = 5A - 4I_3": A2 ** 2 == 5 * A2 - 4 * I3,
    "A(5I_3 - A) = 5A - A^2 = 4I_3": A2 * (5 * I3 - A2) == 4 * I3,
    rf"A^{{-1}} = \frac{{1}}{{4}}{pm(4 * A2.inv())}": True,
    r"A^{-1} = \frac{1}{4}(5I_3 - A)": A2.inv() == (5 * I3 - A2) / 4,
    "(A - I_3)(A - 4I_3) = 0": (A2 - I3) * (A2 - 4 * I3) == sp.zeros(3),
    "A = I_3": A2 != I3,
    "A = 4I_3": A2 != 4 * I3,
    r"1 \times (-2) + 1 \times 1 + 1 \times 1 = 0": ((A2 - I3).row(0) * (A2 - 4 * I3).col(0))[0] == 1 * (-2) + 1 * 1 + 1 * 1 == 0,
    # exercice 3
    f"M_1 = {pm(M1)}": True,
    f"M_2 = {pm(M2)}": True,
    f"M_3 = {pm(M3)}": True,
    r"\mathrm{tr}(M_1) = 4": M1.trace() == 4,
    r"\det(M_1) = 3 + 1 = 4": M1.det() == 3 * 1 - 1 * (-1) == 3 + 1,
    r"\chi_{M_1}(\lambda) = \lambda^2 - 4\lambda + 4 = (\lambda - 2)^2": car(M1) == lam ** 2 - 4 * lam + 4 == sp.expand((lam - 2) ** 2),
    f"M_1 - 2I_2 = {pm(M1 - 2 * I2)}": True,
    "x + y = 0": list((M1 - 2 * I2).row(0)) == [1, 1],
    "w = (1, -1)": M1 * sp.Matrix([1, -1]) == 2 * sp.Matrix([1, -1]),
    "M_1 = P(2I_2)P^{-1} = 2I_2": M1 != 2 * I2,
    "M_1e_1 = (3, -1)": list(M1 * sp.Matrix([1, 0])) == [3, -1],
    "e_1 = (1, 0)": VRAI,
    r"\chi_{M_2}(\lambda) = \lambda^2 + 1": car(M2) == lam ** 2 + 1,
    r"\lambda^2 + 1 = (\lambda - i)(\lambda + i)": sp.expand((lam - sp.I) * (lam + sp.I)) == lam ** 2 + 1,
    r"\begin{aligned} M_2(1, -i) &= (i, 1) = i(1, -i) \\ M_2(1, i) &= (-i, 1) = -i(1, i) \end{aligned}":
        M2 * sp.Matrix([1, -sp.I]) == sp.Matrix([sp.I, 1]) == sp.I * sp.Matrix([1, -sp.I])
        and M2 * sp.Matrix([1, sp.I]) == sp.Matrix([-sp.I, 1]) == sp.expand(-sp.I * sp.Matrix([1, sp.I])),
    r"M_2 = P\,\mathrm{diag}(i, -i)\,P^{-1}": sp.simplify(PC * sp.diag(sp.I, -sp.I) * PC.inv() - M2) == sp.zeros(2),
    "M_2(1, i) = (-i, 1)": M2 * sp.Matrix([1, sp.I]) == sp.Matrix([-sp.I, 1]),
    "i(1, i) = (i, -1)": sp.expand(sp.I * sp.Matrix([1, sp.I])) == sp.Matrix([sp.I, -1]) != M2 * sp.Matrix([1, sp.I]),
    r"P^{-1} = P^{\top}": sp.simplify(Q3.inv() - Q3.T) == sp.zeros(2),
    r"\mathrm{tr}(M_3) = 2": M3.trace() == 2,
    r"\det(M_3) = 1 - 4 = -3": M3.det() == 1 - 4,
    r"\begin{aligned} \chi_{M_3}(\lambda) &= \lambda^2 - 2\lambda - 3 \\ &= (\lambda - 3)(\lambda + 1) \end{aligned}": car(M3) == lam ** 2 - 2 * lam - 3 == sp.expand((lam - 3) * (lam + 1)),
    r"\begin{aligned} w_1 &= \tfrac{1}{\sqrt{2}}(1, 1) \\ w_2 &= \tfrac{1}{\sqrt{2}}(1, -1) \end{aligned}":
        sp.simplify(M3 * Q3.col(0) - 3 * Q3.col(0)) == sp.zeros(2, 1) and sp.simplify(M3 * Q3.col(1) + Q3.col(1)) == sp.zeros(2, 1)
        and sp.simplify(Q3.col(0).norm() - 1) == 0 and sp.simplify(Q3.col(0).dot(Q3.col(1))) == 0,
    rf"P = \frac{{1}}{{\sqrt{{2}}}}{pm(sp.Matrix([[1, 1], [1, -1]]))}": sp.simplify(Q3.T * Q3) == I2,
    r"P^{\top}P = I_2": sp.simplify(Q3.T * Q3) == I2,
    r"M_3 = PDP^{\top}": sp.simplify(Q3 * sp.diag(3, -1) * Q3.T - M3) == sp.zeros(2),
    r"D = \mathrm{diag}(3, -1)": True,
    r"Q^{\top}Q = 2I_2": sp.Matrix([[1, 1], [1, -1]]).T * sp.Matrix([[1, 1], [1, -1]]) == 2 * I2,
    r"Q^{-1} = \frac{1}{2}Q^{\top}": sp.Matrix([[1, 1], [1, -1]]).inv() == sp.Matrix([[1, 1], [1, -1]]).T / 2,
    # exercice 4
    r"\begin{aligned} x'(t) &= -2x(t) + y(t) \\ y'(t) &= x(t) - 2y(t) \end{aligned}": A4 == sp.Matrix([[-1 - 1, 1], [1, -1 - 1]]),
    "x(0) = 3": FIG.EX4_X0[0] == 3,
    "y(0) = 1": FIG.EX4_X0[1] == 1,
    f"A = {pm(A4)}": True,
    "Y = P^{-1}X": VRAI,
    r"\mathrm{tr}(A) = -4": A4.trace() == -4,
    r"\det(A) = 4 - 1 = 3": A4.det() == 4 - 1,
    r"\begin{aligned} \chi_A(\lambda) &= \lambda^2 + 4\lambda + 3 \\ &= (\lambda + 1)(\lambda + 3) \end{aligned}": car(A4) == lam ** 2 + 4 * lam + 3 == sp.expand((lam + 1) * (lam + 3)),
    rf"\begin{{aligned}} P &= {pm(P4)} \\ D &= {pm(D4)} \\ P^{{-1}} &= \frac{{1}}{{2}}{pm(2 * P4.inv())} \end{{aligned}}": P4 * D4 * P4.inv() == A4,
    r"D = \mathrm{diag}(-1, -3)": D4 == sp.diag(-1, -3),
    r"e \approx 2{,}72": approx(math.e, "2,72"),
    r"z(t) = z(0)\,e^{\lambda t}": sp.simplify(sp.diff(sp.exp(lam * t), t) - lam * sp.exp(lam * t)) == 0,
    "Y' = P^{-1}APY = DY": P4.inv() * A4 * P4 == D4,
    "Y = (y_1, y_2)": VRAI,
    r"\begin{aligned} y_1' &= -y_1 \\ y_2' &= -3y_2 \end{aligned}": D4 == sp.diag(-1, -3),
    "y_1(t) = ae^{-t}": True,
    "y_2(t) = be^{-3t}": True,
    r"\begin{aligned} X(t) &= PY(t) \\ &= ae^{-t}\begin{pmatrix} 1 \\ 1 \end{pmatrix} + be^{-3t}\begin{pmatrix} 1 \\ -1 \end{pmatrix} \end{aligned}":
        sp.simplify(P4 * sp.Matrix([a * sp.exp(-t), b * sp.exp(-3 * t)]) - Xg) == sp.zeros(2, 1),
    "X(t) = ae^{-t}(1, 1) + be^{-3t}(1, -1)": sp.simplify(Xg.diff(t) - A4 * Xg) == sp.zeros(2, 1),
    "t = 1": VRAI,
    r"x(1) = 3e^{-2} + e^{1} \approx 3{,}12": approx(3 * math.exp(-2) + math.exp(1), "3,12") and 3 * math.exp(-2) + math.exp(1) > 3,
    "X(0) = (a + b, a - b) = (3, 1)": list(Xg.subs({t: 0, a: 2, b: 1})) == [3, 1],
    "a + b = 3": 2 + 1 == 3,
    "a - b = 1": 2 - 1 == 1,
    "a = 2": True,
    "b = 1": True,
    r"\begin{aligned} x(t) &= 2e^{-t} + e^{-3t} \\ y(t) &= 2e^{-t} - e^{-3t} \end{aligned}": sp.simplify(x_t - (2 * sp.exp(-t) + sp.exp(-3 * t))) == 0,
    "x(t) = 2e^{-t} + e^{-3t}": sp.simplify(x_t - (2 * sp.exp(-t) + sp.exp(-3 * t))) == 0,
    "y(t) = 2e^{-t} - e^{-3t}": sp.simplify(y_t - (2 * sp.exp(-t) - sp.exp(-3 * t))) == 0,
    r"\begin{aligned} y'(t) &= -2e^{-t} + 3e^{-3t} \\ &= e^{-3t}\left(3 - 2e^{2t}\right) \end{aligned}":
        sp.simplify(sp.diff(y_t, t) - sp.exp(-3 * t) * (3 - 2 * sp.exp(2 * t))) == 0,
    "y'(0) = 1": sp.diff(y_t, t).subs(t, 0) == 1,
    r"e^{2t} = \frac{3}{2}": sp.simplify(sp.exp(2 * tstar) - sp.Rational(3, 2)) == 0,
    r"t^* = \frac{1}{2}\ln\frac{3}{2} \approx 0{,}20\,\mathrm{h}": approx(float(tstar), "0,20"),
    r"e^{-t^*} = \sqrt{\frac{2}{3}}": sp.simplify(sp.exp(-tstar) - sp.sqrt(sp.Rational(2, 3))) == 0,
    r"\begin{aligned} y(t^*) &= 2\sqrt{\tfrac{2}{3}} - \tfrac{2}{3}\sqrt{\tfrac{2}{3}} \\ &= \tfrac{4}{3}\sqrt{\tfrac{2}{3}} \approx 1{,}09\,\mathrm{mg} \end{aligned}":
        sp.simplify(2 * sp.sqrt(sp.Rational(2, 3)) - sp.Rational(2, 3) * sp.sqrt(sp.Rational(2, 3)) - ymax) == 0 and approx(float(ymax), "1,09"),
    "a = 1": VRAI,
    "b = 2": VRAI,
    "y(0) = 1 - 2 = -1": Xg.subs({t: 0, a: 1, b: 2})[1] == -1 and Xg.subs({t: 0, a: 1, b: 2})[0] == 3,
    "x + y = 4e^{-t}": sp.simplify(x_t + y_t - 4 * sp.exp(-t)) == 0,
    "x - y = 2e^{-3t}": sp.simplify(x_t - y_t - 2 * sp.exp(-3 * t)) == 0,
    r"\frac{x - y}{x + y} = \frac{e^{-2t}}{2}": sp.simplify((x_t - y_t) / (x_t + y_t) - sp.exp(-2 * t) / 2) == 0,
    r"\frac{e^{-2t}}{2} < 0{,}01": True,
    r"e^{-2t} < 0{,}02": True,
    r"2t > \ln 50": abs(math.log(1 / 0.02) - math.log(50)) < 1e-12,
    r"t > \frac{\ln 50}{2} \approx 1{,}96\,\mathrm{h}": approx(math.log(50) / 2, "1,96"),
    "t = 2": VRAI,
    r"e^{-6} \approx 0{,}0025": approx(math.exp(-6), "0,0025"),
    r"2e^{-2} \approx 0{,}27": approx(2 * math.exp(-2), "0,27"),
}
P.registre(REG)

# phrases qui portent le raisonnement
for frag in ("deux valeurs propres distinctes, $5$ et $2$ : elle est diagonalisable", "Seule une matrice **diagonale** s’élève à la puissance",
             "Elle n’est pas triple", "il faut **deux** vecteurs indépendants", "un produit de deux matrices non nulles peut être nul",
             "$M_1$ n’est pas diagonalisable. Elle est seulement trigonalisable", "mais elle l’est dans $\\mathcal{M}_2(\\mathbb{C})$",
             "tangente à la droite propre $y = x$, celle de la valeur propre $-1$, la plus proche de $0$", "c’est l’inverse",
             "Le compartiment 2 se remplit d’abord", "les deux compartiments s’équilibrent", "$y$ commence par augmenter",
             "celle de la plus grande valeur propre"):
    P.ecrit(frag)

# ---------------------------------------------------------------- 2. figures
F = FIG.FIGURES
noms = list(F)


def segments(code):
    """Les tracés « \\draw … (x,y) -- (x,y) … » : style et points."""
    sortie = []
    for ligne in code.splitlines():
        m = re.match(r"\\(draw|fill)\[(.*?)\] (\(.*)$", ligne.strip())
        if m:
            pts = [(float(x), float(y)) for x, y in re.findall(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)", m.group(3))]
            sortie.append((m.group(2), pts))
    return sortie


def contient(code, pts):
    return all(f"({x:.4f},{y:.4f})" in code for x, y in pts)


def proche(u, v, eps=1e-3):
    return all(abs(p - q) < eps for p, q in zip(u, v))


# exercice 1
ok(contient(F[noms[0]], [(4, 2), (1, 3), (5, 5)]), "figure 1 : image du carré unité")
courbe = re.search(r"\\addplot\[otNavy, line width=1.4pt\] coordinates \{(.*?)\}", F[noms[1]]).group(1)
pts = [(float(x), float(y)) for x, y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", courbe)]
ok(len(pts) > 100 and all(abs(y - float(chi1.subs(lam, x))) < 1e-4 for x, y in pts), "figure 2 : la courbe est celle de χ_A")
ok(all(f"(axis cs:{r:.4f},0.0000)" in F[noms[1]] for r in (2, 5)) and "(axis cs:3.5000,-2.2500)" in F[noms[1]], "figure 2 : racines et minimum")
segs = segments(F[noms[2]])
ok(any(s[1] == [(0, 0), (5, 5)] and "otNavy!40" in s[0] for s in segs) and any(s[1] == [(0, 0), (2, -4)] and "!40" in s[0] for s in segs),
   "figure 3 : images 5v₁ et 2v₂")
ok(any(s[1] == [(0, 0), (1, 1)] for s in segs) and any(s[1] == [(0, 0), (1, -2)] for s in segs), "figure 3 : v₁ et v₂")
for style, (p0, p1) in [(s, q) for s, q in segs if "dash pattern=on 4pt" in s]:
    ok(abs(p0[0] * p1[1] - p0[1] * p1[0]) < 1e-9, "figure 3 : droites propres passant par l’origine")
ok(r"D = \begin{pmatrix} 5 & 0 \\ 0 & 2 \end{pmatrix}" in F[noms[3]] and r"P = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}" in F[noms[3]], "figure 4 : P et D")
pts = re.findall(r"\\fill\[otNavy\] \(axis cs:(\d+)\.0000,(-?[\d.]+)\)", F[noms[4]])
ok([int(k) for k, _ in pts] == list(FIG.EX1_N) and all(abs(float(r) - float(rapport.subs(n, int(k)))) < 1e-4 for k, r in pts[1:]) and float(pts[0][1]) == 0,
   "figure 5 : rapports y_n/x_n")

# exercice 2 : vue en perspective
d, u, o = FIG.DROITE, FIG.HAUT, FIG.OEIL
ok(abs(FIG.dot(d, d) - 1) < 1e-12 and abs(FIG.dot(u, u) - 1) < 1e-12 and abs(FIG.dot(d, u)) < 1e-12, "vue : repère orthonormé")
croix = (d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0])
ok(proche(croix, o, 1e-12), "vue : rotation directe (pas de figure en miroir)")
ok(FIG.dot(o, FIG.N_HAT) > 0, "vue : le plan est vu par-dessus, du côté de v₃")
ok(all(abs(FIG.dot(FIG.N_HAT, v)) < 1e-12 for v in FIG.EX2_V[:2]) and proche(FIG.proj(FIG.EX2_V[2])[:1], (0,), 1e-12), "vue : E₄ verticale, v₁ et v₂ dans le plan")
coins = [FIG.comb(s * FIG.PATCH, FIG.EX2_V[0], tt * FIG.PATCH, FIG.EX2_V[1]) for s, tt in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
ok(all(abs(sum(X)) < 1e-12 for X in coins), "vue : coins du morceau de plan dans x + y + z = 0")
for nom in (noms[6], noms[7], noms[8]):
    ok(contient(F[nom], [FIG.proj(X) for X in coins]), f"{nom} : losange du plan")
for nom in (noms[7], noms[8]):
    code = F[nom]
    tirets = re.search(r"dash pattern=on 3pt off 2.5pt\] \(0\.0000,(-?[\d.]+)\) -- \(0,0\)", code)
    y_bas = min(FIG.proj(X)[1] for X in coins)
    ok(tirets is not None and abs(float(tirets.group(1)) - y_bas) < 1e-4, f"{nom} : la partie cachée s’arrête au bord du plan")
ok(contient(F[noms[8]], [FIG.proj(tuple(4 * x for x in FIG.EX2_V[2])), FIG.proj(FIG.EX2_V[0]), FIG.proj(FIG.EX2_V[1])]), "figure 9 : Av₃ = 4v₃, Av₁ = v₁, Av₂ = v₂")
cases = re.findall(r"\{\$(-?\d)\$\}", F[noms[5]])
ok([int(c) for c in cases[:9]] == [A2[i, j] for i in range(3) for j in range(3)], "figure 6 : coefficients de A")
cases = [int(c) for c in re.findall(r"\{\$(-?\d)\$\}", F[noms[9]])]
attendu = [A2[i, j] for i in range(3) for j in range(3)] + [(5 * I3 - A2)[i, j] for i in range(3) for j in range(3)] + [4 * (i == j) for i in range(3) for j in range(3)]
ok(cases == attendu, "figure 10 : A × (5I₃ − A) = 4I₃")
u1 = tuple(x / math.sqrt(2) for x in FIG.EX2_V[0])
ok(contient(F[noms[7]], [FIG.proj(tuple(0.3 * x for x in u1)), FIG.proj(tuple(0.3 * (u1[i] + FIG.N_HAT[i]) for i in range(3)))]), "figure 8 : angle droit sur v₁")

# exercice 3
for M, dx in ((M1, 0.0), (M2, 7.2), (M3, 10.6)):
    im = [tuple(M * sp.Matrix(v)) for v in ((0, 0), (1, 0), (1, 1), (0, 1))]
    ok(contient(F[noms[10]], [(float(x) + dx, float(y)) for x, y in im]), f"figure 11 : image du carré par la matrice décalée de {dx}")
segs = segments(F[noms[11]])
ok(any(s[1] == [(0, 0), (2, -2)] for s in segs) and any(s[1] == [(0, 0), (3, -1)] for s in segs) and any(s[1] == [(0, 0), (1, -1)] for s in segs), "figure 12 : M₁w = 2w et M₁e₁")
segs = [q for s, q in segments(F[noms[12]]) if "Stealth[length=2.6mm]" in s]
ok([q[1] for q in segs] == [(2, 1), (-1, 2), (-2, -1), (1, -2)], "figure 13 : quart de tour")
ell = [q for s, q in segments(F[noms[13]]) if s.startswith("otNavy, line width=1.3pt")][0]
ok(len(ell) == 120 and all(abs((x + y) ** 2 / 18 + (x - y) ** 2 / 2 - 1) < 1e-3 for x, y in ell), "figure 14 : ellipse d’axes 3 et 1 sur les droites propres")
r2 = 1 / math.sqrt(2)
ok(contient(F[noms[13]], [(3 * r2, 3 * r2), (-r2, r2), (r2, r2), (r2, -r2)]), "figure 14 : 3w₁ et −w₂")

# exercice 4
fl = [q for s, q in segments(F[noms[15]]) if "Stealth[length=1.7mm]" in s]
ok(len(fl) > 20, "figure 16 : champ de vecteurs")
for (x0, y0), (x1, y1) in fl:
    vx, vy = (A4 * sp.Matrix([x0, y0]))
    nv = math.hypot(vx, vy)
    ok(proche(((x1 - x0) / 0.42, (y1 - y0) / 0.42), (vx / nv, vy / nv), 2e-3), f"figure 16 : flèche en ({x0}, {y0})")
traj = [q for s, q in segments(F[noms[16]]) if s == "otInk, line width=0.9pt" and len(q) > 50]
ok(len(traj) == 8, f"figure 17 : {len(traj)} trajectoires")
for q in traj:
    x0, y0 = q[0]
    aa, bb = (x0 + y0) / 2, (x0 - y0) / 2
    ok(abs(math.hypot(x0, y0) - 3) < 1e-3 and all(proche(q[k], FIG.ex4_sol(aa, bb, 6 * k / 160), 2e-4) for k in range(0, 161, 20)), "figure 17 : trajectoire exacte")
departs = sorted((round(float(x), 3), round(float(y), 3)) for x, y in re.findall(r"\\fill\[otInk\] \((-?[\d.]+),(-?[\d.]+)\) circle \(1\.5pt\)", F[noms[16]]))
ok(departs == sorted((round(q[0][0], 3), round(q[0][1], 3)) for q in traj), "figure 17 : chaque point de départ est le début d’une trajectoire")
courbes = re.findall(r"\\addplot\[(otNavy|otOrange!85!black), line width=1.4pt\] coordinates \{(.*?)\}", F[noms[17]])
for coul, cs in courbes:
    fn = FIG.ex4_x if coul == "otNavy" else FIG.ex4_y
    ok(all(abs(float(y) - fn(float(x))) < 1e-4 for x, y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", cs)), f"figure 18 : courbe {coul}")
ok(len(courbes) == 2, "figure 18 : deux courbes")
ok(rf"\fill[otRed] (axis cs:{FIG.T_MAX:.4f},{FIG.ex4_y(FIG.T_MAX):.4f})" in F[noms[17]], "figure 18 : le maximum est sur la courbe de y")
traj = [q for s, q in segments(F[noms[18]]) if s == "otInk, line width=1.3pt"][0]
ok(proche(traj[0], (3, 1)) and all(proche(traj[k], FIG.ex4_sol(2, 1, 6 * k / 160), 2e-4) for k in range(0, 161, 10)), "figure 19 : trajectoire depuis (3, 1)")
ok(contient(F[noms[18]], [FIG.ex4_sol(2, 1, s) for s in FIG.EX4_T]) and FIG.EX4_T == (0, 0.5, 1, 2), "figure 19 : instants marqués")

# ---------------------------------------------------------------- 3. textes des images, forme, FAQ
P.textes_images(
    ["e₁ = (1, 0) et e₂ = (0, 1)", "Ae₁ = (4, 2) et Ae₂ = (1, 3)", "(5, 5)", "χ_A(λ) = λ² − 7λ + 10 = (λ − 2)(λ − 5)", "λ = 2 et λ = 5",
     "−2,25, est atteint en λ = 3,5", "Av₁ = (5, 5) = 5v₁", "Av₂ = (2, −4) = 2v₂", "D = diag(5, 2)", "P de lignes (1, 1) et (1, −2)",
     "0, 1/2, 7/9 ≈ 0,78, puis 0,91, 0,96, 0,98 et 0,99", "(2x + y + z, x + 2y + z, x + y + 2z)", "x + y + z = 0",
     "v₁ = (1, −1, 0) et v₂ = (0, 1, −1)", "v₃ = (1, 1, 1)", "Av₃ = 4v₃", "D = diag(1, 1, 4)", "le résultat est 4I₃", "A⁻¹ = (5I₃ − A)/4",
     "(0, 0), (3, −1), (4, 0) et (1, 1)", "(0, 0), (0, 1), (−1, 1) et (−1, 0)", "(0, 0), (1, 2), (3, 3) et (2, 1)",
     "M₁w = (2, −2) = 2w", "M₁e₁ = (3, −1)", "M₂u = (−1, 2), M₂²u = −u = (−2, −1) et M₂³u = (1, −2)", "rayon √5",
     "demi-grand axe 3", "demi-petit axe 1", "x(t) = 2e^(−t) + e^(−3t)", "y(t) = 2e^(−t) − e^(−3t)", "1,09 mg en t ≈ 0,20 h",
     "t = 0 ; 0,5 ; 1 et 2", "x − y = 2e^(−3t)", "x + y = 4e^(−t)", "Huit trajectoires"],
    enonces={0: r"valeur propre|E₅|E₂|5v|2v|\(1, −2\)|diag\(", 5: r"valeur propre|plan|\(1, 1, 1\)|= 0|diag\(|4",
             10: r"valeur propre|diagonalisable|rotation|ellipse|droite|i\b", 14: r"e\^|valeur propre|1,09|0,20|maximum|−1|−3"},
)
ok(approx(7 / 9, "0,78") and all(approx(float(rapport.subs(n, k)), s) for k, s in ((3, "0,91"), (4, "0,96"), (5, "0,98"), (6, "0,99"))), "textes des images : rapports")
ok(float(chi1.subs(lam, 3.5)) == -2.25, "textes des images : minimum de χ_A")

P.forme(questions=(4, 4, 3, 4), nb_liens=3,
        retours=["formulaires/matrices-determinants", "formulaires/nombres-complexes", "formulaires/equations-differentielles"],
        commandes=("begin", "end", "dim", "ker", "det", "lambda", "chi", "top", "cdot", "mathcal", "quad", "tfrac", "neq"))

B = sp.Matrix([[2, 0], [1, 3]])
C = sp.Matrix([[6, -2], [1, 3]])
J = sp.Matrix([[1, 1], [0, 1]])
S = sp.Matrix([[4, -2], [-2, 1]])
P.faq(
    [("la matrice de lignes (2, 0) et (1, 3) est triangulaire ; ses valeurs propres sont ses coefficients diagonaux 2 et 3",
      set(B.eigenvals()) == {2, 3}),
     ("avec les vecteurs propres (1, −1) pour 2 et (0, 1) pour 3", B * sp.Matrix([1, -1]) == 2 * sp.Matrix([1, -1]) and B * sp.Matrix([0, 1]) == 3 * sp.Matrix([0, 1])),
     ("(6 × 2 − 2 × 1, 1 × 2 + 3 × 1) = (10, 5) = 5 × (2, 1)", C * sp.Matrix([2, 1]) == sp.Matrix([10, 5]) == 5 * sp.Matrix([2, 1])),
     ("n’a que la valeur propre 1, double, et son sous-espace propre est la droite engendrée par (1, 0)",
      J.eigenvals() == {1: 2} and len((J - I2).nullspace()) == 1 and list((J - I2).nullspace()[0]) == [1, 0]),
     ("si D = diag(2, 3), alors D⁴ = diag(16, 81)", sp.diag(2, 3) ** 4 == sp.diag(16, 81)),
     ("λ² − 6λ + 8 = (λ − 2)(λ − 4) = 0", sp.expand((lam - 2) * (lam - 4)) == lam ** 2 - 6 * lam + 8),
     ("leur somme est bien 6 et leur produit 8", 2 + 4 == 6 and 2 * 4 == 8),
     ("a pour valeurs propres 0 et 5, de vecteurs propres (1, 2) et (2, −1)",
      S * sp.Matrix([1, 2]) == sp.zeros(2, 1) and S * sp.Matrix([2, -1]) == 5 * sp.Matrix([2, -1])),
     ("1 × 2 + 2 × (−1) = 0", 1 * 2 + 2 * (-1) == 0)],
    deja=["(10, 5)", "diag(2, 3)", "16, 81", r"6\lambda + 8", "4 & -2", "6 & -2", r"2 & 0 \\ 1 & 3", r"1 & 1 \\ 0 & 1"],
)
P.fin()
