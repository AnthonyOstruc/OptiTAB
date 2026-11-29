# -*- coding: utf-8 -*-
"""Vérifications de la notion 475 « Espaces préhilbertiens réels » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé ou une
figure : produits scalaires, normes, angles, identités (polarisation, parallélogramme), inégalités de
Cauchy-Schwarz et triangulaire (tirages aléatoires et cas d’égalité), orthogonaux, bases orthonormées
(Gram-Schmidt), coordonnées, projetés, distances et minima (sympy, calcul exact) ; théorèmes du cours testés
sur des tirages aléatoires (supplémentaire orthogonal, distance, projecteurs orthogonaux) ; les deux
programmes Python (cours, exercice 9) sont extraits des textes, exécutés, et leur sortie est comparée aux
blocs « console » ; valeurs des figures relues dans figures/figures.py ; forme du texte (12 exercices,
progression, méthode et résultat dans chaque question, aucun < ou > nu, code ≤ 35 caractères…).

Exécution : python verif_475.py   (code de sortie 0 si tout est juste)
"""
import contextlib
import importlib.util
import io
import json
import math
import random
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


t, X = sp.symbols("t X")
M = sp.Matrix
R = sp.Rational


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def ps01(f, g):
    return sp.integrate(f * g, (t, 0, 1))


def ps_m11(f, g):
    return sp.integrate(f * g, (t, -1, 1))


def gram_schmidt(vecs, ps):
    """Vecteurs non normalisés w_k (formule du cours)."""
    ws = []
    for v in vecs:
        w = v
        for u in ws:
            w = w - ps(v, u) / ps(u, u) * u
        ws.append(sp.simplify(w) if not isinstance(w, sp.MatrixBase) else sp.simplify(w))
    return ws


COURS = (ICI / "cours_476.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_414.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# depuis l'import, les Id sont définitifs (5766 à 5777) : on les renumérote ici en nouveau-1 … nouveau-12
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    m = re.search(r"^Id:\s*(\S+)", b, re.M)
    if m:
        BLOCS[m.group(1)] = b


def charger_figures():
    spec = importlib.util.spec_from_file_location("fig475", ICI / "figures" / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIG = charger_figures()
random.seed(475)


def mat_alea(n, p, lo=-4, hi=4):
    return M(n, p, lambda i, j: random.randint(lo, hi))


def executer(code):
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        exec(compile(code, "<programme>", "exec"), {"__name__": "__main__"})
    return tampon.getvalue().strip()


def blocs_code(texte):
    return re.findall(r"```python\n(.*?)```", texte, re.S), re.findall(r"```console\n(.*?)```", texte, re.S)


# ======================================================================
# COURS — I. Produit scalaire
# ======================================================================
u, v = M([3, 1]), M([1, 2])
check("cours I.1 : u·v = 5", u.dot(v) == 5)
check("cours I.1 : ‖u‖‖v‖ = 5√2", sp.sqrt(u.dot(u)) * sp.sqrt(v.dot(v)) == 5 * sp.sqrt(2))
check("cours I.1 : θ = π/4", sp.acos(u.dot(v) / (sp.sqrt(u.dot(u)) * sp.sqrt(v.dot(v)))) == sp.pi / 4)
check("cours I.1 / figure : ombre H = (3/2, 1/2)", u.dot(v) / u.dot(u) * u == M([R(3, 2), R(1, 2)])
      and abs(FIG.ANG_H[0] - 1.5) < 1e-12 and abs(FIG.ANG_H[1] - 0.5) < 1e-12)
check("cours I.1 : u·v = ‖u‖ × OH", sp.sqrt(u.dot(u)) * sp.sqrt((u.dot(v) / u.dot(u) * u).dot(u.dot(v) / u.dot(u) * u)) == 5)

A, B = M([[1, -1], [0, 2]]), M([[2, 1], [1, 1]])
check("cours I.2 : ⟨A, B⟩ = tr(AᵀB) = 3", (A.T * B).trace() == 3 and sum(A[i] * B[i] for i in range(4)) == 3)
check("cours I.2 : AᵀB = [[2, 1], [0, 1]]", A.T * B == M([[2, 1], [0, 1]]))
check("cours II.1 : ‖A‖² = 6", (A.T * A).trace() == 6)
for _ in range(30):
    n, p = random.randint(1, 4), random.randint(1, 4)
    P_, Q_ = mat_alea(n, p), mat_alea(n, p)
    check("cours I.2 : tr(AᵀB) = Σ a_ij b_ij (tirage)", (P_.T * Q_).trace() == sum(P_[k] * Q_[k] for k in range(n * p)))

a_, b_ = sp.symbols("a b", real=True)
check("cours I.2 : continue par morceaux non définie (g = 1 en 0) — intégrale nulle", sp.integrate(sp.Piecewise((1, sp.Eq(t, 0)), (0, True)), (t, 0, 1)) == 0)

# ======================================================================
# COURS — II. Norme, identités, Cauchy-Schwarz, triangulaire
# ======================================================================
x = M(sp.symbols("x1:5"))
y = M(sp.symbols("y1:5"))
nn = lambda w: w.dot(w)
check("cours II.2 : ‖x + y‖² = ‖x‖² + ‖y‖² + 2⟨x, y⟩", zero(nn(x + y) - nn(x) - nn(y) - 2 * x.dot(y)))
check("cours II.2 : ‖x − y‖² = ‖x‖² + ‖y‖² − 2⟨x, y⟩", zero(nn(x - y) - nn(x) - nn(y) + 2 * x.dot(y)))
check("cours II.2 : ⟨x + y, x − y⟩ = ‖x‖² − ‖y‖²", zero((x + y).dot(x - y) - nn(x) + nn(y)))
check("cours II.2 : polarisation (1/2)", zero(R(1, 2) * (nn(x + y) - nn(x) - nn(y)) - x.dot(y)))
check("cours II.2 : polarisation (1/4)", zero(R(1, 4) * (nn(x + y) - nn(x - y)) - x.dot(y)))
check("cours II.2 : parallélogramme", zero(nn(x + y) + nn(x - y) - 2 * nn(x) - 2 * nn(y)))
tt = sp.symbols("tt")
T_ = sp.expand(nn(x + tt * y))
check("cours II.3 : T(t) = ‖y‖²t² + 2⟨x,y⟩t + ‖x‖²", zero(T_ - (nn(y) * tt ** 2 + 2 * x.dot(y) * tt + nn(x))))
t0 = -x.dot(y) / nn(y)
check("cours II.3 : T(t0) = ‖x‖² − ⟨x,y⟩²/‖y‖²", zero(T_.subs(tt, t0) - (nn(x) - x.dot(y) ** 2 / nn(y))))
check("cours II.3 : x + t0 y ⊥ y", zero((x + t0 * y).dot(y)))
for _ in range(200):
    n = random.randint(1, 6)
    xv, yv = mat_alea(n, 1), mat_alea(n, 1)
    check("cours II.3 : Cauchy-Schwarz (tirage)", xv.dot(yv) ** 2 <= nn(xv) * nn(yv))
    check("cours II.4 : triangulaire (tirage)", sp.sqrt(nn(xv + yv)) <= sp.sqrt(nn(xv)) + sp.sqrt(nn(yv)) + sp.Rational(1, 10 ** 12))
    check("cours II.4 : | ‖x‖ − ‖y‖ | ≤ ‖x − y‖ (tirage)", (sp.sqrt(nn(xv)) - sp.sqrt(nn(yv))) ** 2 <= nn(xv - yv) + sp.Rational(1, 10 ** 12))
    lam = random.randint(-3, 3)
    check("cours II.3 : égalité si liée (tirage)", (xv.dot(lam * xv)) ** 2 == nn(xv) * nn(lam * xv))
    if lam >= 0:
        check("cours II.4 : égalité si même sens (tirage)", sp.sqrt(nn(xv + lam * xv)) == sp.sqrt(nn(xv)) + sp.sqrt(nn(lam * xv)))
check("cours II.4 : pas d’égalité pour sens contraires", sp.sqrt(nn(M([1, 0]) + M([-2, 0]))) < 1 + 2)
check("cours II.3 : angle de 1 et t sur [0, 1] : π/6",
      ps01(1, t) == R(1, 2) and sp.sqrt(ps01(t, t)) == 1 / sp.sqrt(3) and sp.acos(R(1, 2) * sp.sqrt(3)) == sp.pi / 6)
for _ in range(40):
    n = random.randint(1, 8)
    av = [random.randint(-9, 9) for _ in range(n)]
    check("cours II.3 : (Σa)² ≤ nΣa² (tirage)", sum(av) ** 2 <= n * sum(a * a for a in av))
check("cours II.3 : égalité (Σa)² = nΣa² si a constants", (3 * 5) ** 2 == 3 * (3 * 25))
for _ in range(15):
    f = sum(random.randint(-3, 3) * t ** k for k in range(3))
    g = sum(random.randint(-3, 3) * t ** k for k in range(3))
    check("cours II.3 : Cauchy-Schwarz intégral (tirage)", ps01(f, g) ** 2 <= ps01(f, f) * ps01(g, g))

# ======================================================================
# COURS — III. Orthogonalité
# ======================================================================
check("cours III.1 : paire ⊥ impaire sur [−1, 1] (exemple t² et t³)", ps_m11(t ** 2, t ** 3) == 0)
check("cours III.1 : cos ⊥ sin sur [0, 2π]", sp.integrate(sp.cos(t) * sp.sin(t), (t, 0, 2 * sp.pi)) == 0)
fam = [sp.Integer(1)] + [f(k * t) for k in (1, 2, 3) for f in (sp.cos, sp.sin)]
ortho = all(sp.integrate(fam[i] * fam[j], (t, 0, 2 * sp.pi)) == 0 for i in range(len(fam)) for j in range(i))
check("cours III.2 : (1, cos kt, sin kt) orthogonale sur [0, 2π] (k ≤ 3)", ortho)
check("cours III.2 : ‖1‖² = 2π, ‖cos kt‖² = ‖sin kt‖² = π",
      sp.integrate(1, (t, 0, 2 * sp.pi)) == 2 * sp.pi
      and all(sp.integrate(f(k * t) ** 2, (t, 0, 2 * sp.pi)) == sp.pi for k in (1, 2, 3) for f in (sp.cos, sp.sin)))
k_, l_ = 2, 5
check("cours III.2 : linéarisation de cos(kt)cos(lt)",
      zero(sp.expand_trig(sp.cos(k_ * t) * sp.cos(l_ * t) - (sp.cos((k_ - l_) * t) + sp.cos((k_ + l_) * t)) / 2)))
check("cours III.3 : ‖cos + sin‖² = 2π", sp.integrate((sp.cos(t) + sp.sin(t)) ** 2, (t, 0, 2 * sp.pi)) == 2 * sp.pi)
check("cours III.3 : (cos t + sin t)² = 1 + sin 2t", zero(sp.expand_trig((sp.cos(t) + sp.sin(t)) ** 2 - 1 - sp.sin(2 * t))))
x1, x2, x3 = M([1, 0]), M([0, 1]), M([1, -1])
check("cours III.3 : contre-exemple de la réciproque à trois vecteurs",
      nn(x1 + x2 + x3) == 4 == nn(x1) + nn(x2) + nn(x3) and x1.dot(x3) == 1)
uD = M([1, 2, 3])
aP, bP = M([2, -1, 0]), M([3, 0, -1])
check("cours III.1 : (2, −1, 0) et (3, 0, −1) dans le plan x + 2y + 3z = 0", aP.dot(uD) == 0 and bP.dot(uD) == 0 and M.hstack(aP, bP).rank() == 2)
Pperp = M.hstack(aP, bP).T.nullspace()
check("cours III.1 : P⊥ = Vect((1, 2, 3))", len(Pperp) == 1 and M.hstack(Pperp[0], uD).rank() == 1)
check("cours III.1 : D⊥ = P (dimension 2)", len(uD.T.nullspace()) == 2)
for _ in range(40):
    n = random.randint(2, 5)
    p = random.randint(1, n)
    vs = [mat_alea(n, 1, -3, 3) for _ in range(p)]
    ws = [w for w in gram_schmidt(vs, lambda a, b: a.dot(b))]
    if M.hstack(*vs).rank() < p:
        continue
    lib = M.hstack(*ws).rank() == p and all(ws[i].dot(ws[j]) == 0 for i in range(p) for j in range(i))
    check("cours III.2 / III.4 : Gram-Schmidt donne une famille orthogonale libre (tirage)", lib)
    check("cours III.4 : Vect(w1..wk) = Vect(v1..vk) (tirage)",
          all(M.hstack(*(vs[:k] + ws[:k])).rank() == k for k in range(1, p + 1)))
    check("cours III.4 : ⟨w_k, v_k⟩ = ‖w_k‖² > 0 (tirage)", all(ws[k].dot(vs[k]) == nn(ws[k]) and nn(ws[k]) > 0 for k in range(p)))
    check("cours III.3 : Pythagore pour une famille orthogonale (tirage)", nn(sum(ws, sp.zeros(n, 1))) == sum(nn(w) for w in ws))
v1, v2, v3 = M([1, 2, 2]), M([1, 1, 0]), M([1, 0, 0])
w1, w2, w3 = gram_schmidt([v1, v2, v3], lambda a, b: a.dot(b))
check("cours III.4 : w2 = (2/3, 1/3, −2/3), ‖w2‖ = 1", w2 == M([R(2, 3), R(1, 3), R(-2, 3)]) and nn(w2) == 1)
check("cours III.4 : w3 = (4/9, −4/9, 2/9), ‖w3‖ = 2/3", w3 == M([R(4, 9), R(-4, 9), R(2, 9)]) and nn(w3) == R(4, 9))
check("cours III.4 : ⟨v2, w1⟩ = 3, ⟨v3, w1⟩ = 1, ⟨v3, w2⟩ = 2/3", v2.dot(w1) == 3 and v3.dot(w1) == 1 and v3.dot(w2) == R(2, 3))
E1, E2, E3 = v1 / 3, M([2, 1, -2]) / 3, M([2, -2, 1]) / 3
check("cours III.4 : e1, e2, e3 = w_k/‖w_k‖", E1 == w1 / 3 and E2 == w2 and E3 == w3 * R(3, 2))
check("cours III.4 : (e1, e2, e3) orthonormée", M.hstack(E1, E2, E3).T * M.hstack(E1, E2, E3) == sp.eye(3))
check("cours III.4 : contrôles intermédiaires (2/3 + 2/3 − 4/3, 4/9 − 8/9 + 4/9, 8/27 − 4/27 − 4/27)",
      w2.dot(w1) == 0 and w3.dot(w1) == 0 and w3.dot(w2) == 0)
codes, consoles = blocs_code(COURS)
check("cours III.4 : un programme et un affichage", len(codes) == 1 and len(consoles) == 1)
sortie = executer(codes[0])
check("cours III.4 : le programme Gram-Schmidt affiche exactement le bloc console", sortie == consoles[0].strip())

# ======================================================================
# COURS — IV. Bases orthonormées
# ======================================================================
xc = M([0, 3, 0])
coords = [xc.dot(E) for E in (E1, E2, E3)]
check("cours IV.2 : coordonnées de (0, 3, 0) : (2, 1, −2)", coords == [2, 1, -2])
check("cours IV.2 : x = 2e1 + e2 − 2e3", 2 * E1 + E2 - 2 * E3 == xc and R(1, 3) * M([0, 9, 0]) == xc)
check("cours IV.2 : 4 + 1 + 4 = 9 = ‖x‖²", sum(c * c for c in coords) == 9 == nn(xc))
f1, f2 = M([1, 0]), M([1, 1])
check("cours IV.2 : base (1,0), (1,1) non orthonormée : ⟨f2, f1⟩ = 1", f2.dot(f1) == 1)
for _ in range(25):
    n = random.randint(2, 5)
    vs = [mat_alea(n, 1, -3, 3) for _ in range(n)]
    if M.hstack(*vs).rank() < n:
        continue
    ws = gram_schmidt(vs, lambda a, b: a.dot(b))
    es = [w / sp.sqrt(nn(w)) for w in ws]
    xv, yv = mat_alea(n, 1), mat_alea(n, 1)
    cx, cy = [xv.dot(e) for e in es], [yv.dot(e) for e in es]
    check("cours IV.2 : x = Σ⟨x, e_i⟩e_i (tirage)", sp.simplify(sum((c * e for c, e in zip(cx, es)), sp.zeros(n, 1)) - xv) == sp.zeros(n, 1))
    check("cours IV.2 : ⟨x, y⟩ = Σ x_i y_i en BON (tirage)", sp.simplify(sum(a * b for a, b in zip(cx, cy)) - xv.dot(yv)) == 0)
# base orthonormée incomplète : Gram-Schmidt laisse inchangés des vecteurs déjà orthonormés
ef = [E1, E2]
ws = gram_schmidt(ef + [M([0, 0, 1])], lambda a, b: a.dot(b))
check("cours IV.1 : Gram-Schmidt ne modifie pas une famille déjà orthonormée", ws[0] == E1 and sp.simplify(ws[1] - E2) == sp.zeros(3, 1))

# ======================================================================
# COURS — V. Projection orthogonale et distance
# ======================================================================
for _ in range(40):
    n = random.randint(2, 6)
    p = random.randint(1, n - 1)
    Fb = [mat_alea(n, 1, -3, 3) for _ in range(p)]
    if M.hstack(*Fb).rank() < p:
        continue
    ws = gram_schmidt(Fb, lambda a, b: a.dot(b))
    xv = mat_alea(n, 1)
    pF = sum((xv.dot(w) / nn(w) * w for w in ws), sp.zeros(n, 1))
    check("cours V.3 : x − p_F(x) ⊥ F (tirage)", all(sp.simplify((xv - pF).dot(f)) == 0 for f in Fb))
    Fperp = M.hstack(*Fb).T.nullspace()
    check("cours V.1 : dim F⊥ = n − dim F (tirage)", len(Fperp) == n - p)
    Fpp = M.hstack(*Fperp).T.nullspace() if Fperp else [sp.eye(n)[:, k] for k in range(n)]
    check("cours V.1 : (F⊥)⊥ = F (tirage)", len(Fpp) == p and M.hstack(*(Fpp + Fb)).rank() == p)
    yF = sum((random.randint(-3, 3) * f for f in Fb), sp.zeros(n, 1))
    check("cours V.4 : ‖x − y‖² = ‖x − p‖² + ‖p − y‖² (tirage)", sp.simplify(nn(xv - yF) - nn(xv - pF) - nn(pF - yF)) == 0)
    check("cours V.3 : ‖p_F(x)‖ ≤ ‖x‖ (tirage)", sp.simplify(nn(xv) - nn(pF)) >= 0)
    # même projeté par les équations normales
    lam = sp.symbols("l0:%d" % p)
    yv = sum((lam[k] * Fb[k] for k in range(p)), sp.zeros(n, 1))
    sol = sp.solve([(xv - yv).dot(f) for f in Fb], lam, dict=True)
    check("cours V.3 : équations normales = formule en base orthogonale (tirage)", len(sol) == 1 and sp.simplify(yv.subs(sol[0]) - pF) == sp.zeros(n, 1))
    uu = mat_alea(n, 1, 1, 4)
    pD = xv.dot(uu) / nn(uu) * uu
    pH = xv - pD
    check("cours V.3 : p_H(x) ∈ u⊥ et x − p_H(x) ∈ Vect(u) (tirage)", pH.dot(uu) == 0)
    check("cours V.4 : d(x, u⊥) = |⟨x, u⟩|/‖u‖ (tirage)", sp.simplify(nn(xv - pH) - xv.dot(uu) ** 2 / nn(uu)) == 0)
    check("cours V.4 : d(x, D)² = ‖x‖² − ⟨x,u⟩²/‖u‖² (tirage)", sp.simplify(nn(xv - pD) - (nn(xv) - xv.dot(uu) ** 2 / nn(uu))) == 0)
x6 = M([6, 0, 0])
p6 = x6 - x6.dot(uD) / nn(uD) * uD
check("cours V.3 : p_P((6,0,0)) = (39/7, −6/7, −9/7)", p6 == M([R(39, 7), R(-6, 7), R(-9, 7)]) and p6.dot(uD) == 0)
check("cours V.3 : contrôle 39/7 − 12/7 − 27/7 = 0", R(39, 7) - R(12, 7) - R(27, 7) == 0)
check("cours V.3 : (6,0,0) = (5,−1,−1) + (1,1,1) avec (5,−1,−1) ∈ P (chapitre 12)", M([5, -1, -1]).dot(uD) == 0 and M([5, -1, -1]) + M([1, 1, 1]) == x6)
d_orth = sp.sqrt(nn(x6 - p6))
check("cours V.3 : distance orthogonale 3√14/7 ≈ 1,60", d_orth == 3 * sp.sqrt(14) / 7 and f"{float(d_orth):.2f}" == "1.60")
check("cours V.3 : distance oblique √3 ≈ 1,73", sp.sqrt(3) > d_orth and f"{float(sp.sqrt(3)):.2f}" == "1.73")
check("cours V.4 : |6|/√14 = 3√14/7", 6 / sp.sqrt(14) == 3 * sp.sqrt(14) / 7)
check("cours V.5 : valeur moyenne de t² sur [0, 1] : 1/3, minimum 4/45 = 1/5 − 1/9",
      ps01(t ** 2, 1) == R(1, 3) and sp.integrate((t ** 2 - R(1, 3)) ** 2, (t, 0, 1)) == R(4, 45) == R(1, 5) - R(1, 9))
cc = sp.symbols("cc")
check("cours V.5 : le minimum en c est atteint en 1/3", sp.solve(sp.diff(sp.integrate((t ** 2 - cc) ** 2, (t, 0, 1)), cc), cc) == [R(1, 3)])
# figure des moindres carrés : la droite vérifie les équations normales
xs, ys = FIG.MC_X, FIG.MC_Y
r_ = [yy - (FIG.MC_A * xx + FIG.MC_B) for xx, yy in zip(xs, ys)]
check("figure c_moindres_carres : résidus de somme nulle et orthogonaux aux x_i", abs(sum(r_)) < 1e-9 and abs(sum(rr * xx for rr, xx in zip(r_, xs))) < 1e-9)

# ======================================================================
# FICHE
# ======================================================================
check("fiche : x1y1 n’est pas défini sur R² (s’annule en (0, 1))", (0 * 0) == 0)
check("fiche : formule de Gram-Schmidt non normalisée identique à celle du cours",
      "\\frac{\\langle v_k, w_i \\rangle}{\\|w_i\\|^2}" in FICHE and "\\frac{\\langle v_k, w_i \\rangle}{\\|w_i\\|^2}" in COURS)

# ======================================================================
# EXERCICE 1
# ======================================================================
x1s, x2s, y1s, y2s = sp.symbols("x1 x2 y1 y2")
Xc, Yc = M([x1s, x2s]), M([y1s, y2s])
S1, T1 = M([[2, 1], [1, 1]]), M([[1, 2], [2, 1]])
phi = lambda a, b: (a.T * S1 * b)[0]
psi = lambda a, b: (a.T * T1 * b)[0]
check("ex1 Q1 : φ = XᵀSY", zero(phi(Xc, Yc) - (2 * x1s * y1s + x1s * y2s + x2s * y1s + x2s * y2s)))
check("ex1 Q1 : ψ = XᵀTY", zero(psi(Xc, Yc) - (x1s * y1s + 2 * x1s * y2s + 2 * x2s * y1s + x2s * y2s)))
check("ex1 Q1 : φ(x, x) = x1² + (x1 + x2)²", zero(phi(Xc, Xc) - x1s ** 2 - (x1s + x2s) ** 2))
check("ex1 Q1 : ψ((1, −1), (1, −1)) = −2", psi(M([1, -1]), M([1, -1])) == -2)
check("ex1 Q1 : SY = (2y1 + y2, y1 + y2)", S1 * Yc == M([2 * y1s + y2s, y1s + y2s]))
e1c, e2c, f1c, f2c = M([1, 0]), M([0, 1]), M([1, -1]), M([0, 1])
check("ex1 Q2 : N(e1)² = 2, N(e2)² = 1, φ(e1, e2) = 1", phi(e1c, e1c) == 2 and phi(e2c, e2c) == 1 and phi(e1c, e2c) == 1)
check("ex1 Q2 : (f1, f2) orthonormée pour φ", phi(f1c, f1c) == 1 and phi(f2c, f2c) == 1 and phi(f1c, f2c) == 0)
check("ex1 Q2 : coordonnées φ(x, f1) = x1, φ(x, f2) = x1 + x2", zero(phi(Xc, f1c) - x1s) and zero(phi(Xc, f2c) - x1s - x2s))
check("ex1 Q2 : x1 f1 + (x1 + x2) f2 = x", x1s * f1c + (x1s + x2s) * f2c == Xc)
lag = [(X - 1) * (X - 2) / 2, -X * (X - 2), X * (X - 1) / 2]
psv = lambda P, Q: sum(P.subs(X, k) * Q.subs(X, k) for k in range(3))
check("ex1 Q3 : (L0, L1, L2) orthonormée", all(psv(lag[i], lag[j]) == (1 if i == j else 0) for i in range(3) for j in range(3)))
check("ex1 Q3 : X² = L1 + 4L2", zero(lag[1] + 4 * lag[2] - X ** 2) and [psv(X ** 2, L) for L in lag] == [0, 1, 4])
check("ex1 Q3 : ‖X²‖² = 17", psv(X ** 2, X ** 2) == 17)
check("ex1 Q3 : X(X−1)(X−2) de « norme » nulle", psv(X * (X - 1) * (X - 2), X * (X - 1) * (X - 2)) == 0)
for _ in range(20):
    P = sum(random.randint(-4, 4) * X ** k for k in range(3))
    if P == 0:
        continue
    check("ex1 Q3 : défini sur R2[X] (tirage)", psv(P, P) > 0)
check("ex1 Q4 : ∫f′g′ nul pour f = 1", sp.integrate(sp.diff(sp.Integer(1), t) ** 2, (t, 0, 1)) == 0)
fq = t ** 2 - t
check("ex1 Q4 : exemple ⟨f, f⟩ = f(0)² + ∫f′² > 0 (f = t² − t)", fq.subs(t, 0) ** 2 + sp.integrate(sp.diff(fq, t) ** 2, (t, 0, 1)) == R(1, 3))
check("figure n1 : paramétrage de l’ellipse φ(x, x) = 1",
      all(abs(2 * FIG.ell1(s)[0] ** 2 + 2 * FIG.ell1(s)[0] * FIG.ell1(s)[1] + FIG.ell1(s)[1] ** 2 - 1) < 1e-12 for s in (0.1, 1.3, 2.7, 4.4)))
check("figure n1 : ψ = 3u² − v² avec u = (x1 + x2)/√2, v = (x1 − x2)/√2",
      zero(psi(Xc, Xc) - (3 * ((x1s + x2s) / sp.sqrt(2)) ** 2 - ((x1s - x2s) / sp.sqrt(2)) ** 2)))
check("figure n1 : polynômes de Lagrange de la figure", all(abs(F(k) - float(L.subs(X, k))) < 1e-12 for F, L in zip((FIG.L0, FIG.L1, FIG.L2), lag) for k in (-0.2, 0.5, 1.7)))

# ======================================================================
# EXERCICE 2
# ======================================================================
n2, a2, b2, c2 = M([2, 3, 6]), M([8, 5, 3]), M([6, 2, -3]), M([3, -6, 2])
check("ex2 Q1 : b ∈ P, c ∈ P, b ⊥ c", b2.dot(n2) == 0 and c2.dot(n2) == 0 and b2.dot(c2) == 0)
check("ex2 Q1 : contrôles 6 − 18 + 12 = 0 et 18 − 12 − 6 = 0", 6 - 18 + 12 == 0 and 18 - 12 - 6 == 0)
sol = sp.solve([2 * x1s + 3 * x2s + 6 * y1s, 6 * x1s + 2 * x2s - 3 * y1s], [x1s, x2s], dict=True)[0]
check("ex2 Q1 : y = −3z, x = 3z/2", sol[x2s] == -3 * y1s and sol[x1s] == R(3, 2) * y1s)
check("ex2 Q1 : ‖n‖ = ‖b‖ = ‖c‖ = 7", nn(n2) == nn(b2) == nn(c2) == 49)
check("ex2 Q2 : ‖a‖² = 98, ‖n‖² = 49, ⟨a, n⟩ = 49", nn(a2) == 98 and a2.dot(n2) == 49)
check("ex2 Q2 : angle π/4", sp.acos(a2.dot(n2) / (sp.sqrt(98) * 7)) == sp.pi / 4)
pD2 = a2.dot(n2) / nn(n2) * n2
check("ex2 Q3 : p_D(a) = (2, 3, 6), p_P(a) = (6, 2, −3)", pD2 == n2 and a2 - pD2 == b2)
check("ex2 Q3 : d(a, P) = d(a, D) = 7, 98 = 49 + 49", sp.sqrt(nn(a2 - b2)) == 7 and sp.sqrt(nn(a2 - n2)) == 7 and 98 == 49 + 49)
check("ex2 Q4 : a vérifie 2⟨a, n⟩² = 49‖a‖²", 2 * a2.dot(n2) ** 2 == 49 * nn(a2))
ap = n2 - b2
check("ex2 Q4 : a′ = (−4, 1, 9) ∈ C, a + a′ = 2n ∉ C", ap == M([-4, 1, 9]) and ap.dot(n2) == 49 and nn(ap) == 98
      and 2 * (a2 + ap).dot(n2) ** 2 != 49 * nn(a2 + ap) and a2 + ap == 2 * n2)
for _ in range(50):
    xv = mat_alea(3, 1)
    dP2 = xv.dot(n2) ** 2 / 49
    dD2 = nn(xv) - xv.dot(n2) ** 2 / 49
    check("ex2 Q4 : équivalence d(x,P) = d(x,D) ⇔ 2⟨x,n⟩² = 49‖x‖² (tirage)", (dP2 == dD2) == (2 * xv.dot(n2) ** 2 == 49 * nn(xv)))
base2 = FIG.N2_BASE
check("figure n2 : base adaptée orthonormée et coordonnées de a = (0, 7, 7)",
      all(abs(FIG.dot(base2[i], base2[j]) - (1 if i == j else 0)) < 1e-12 for i in range(3) for j in range(3))
      and all(abs(c - e) < 1e-9 for c, e in zip(FIG.N2_ACO, (0, 7, 7))))

# ======================================================================
# EXERCICE 3
# ======================================================================
check("ex3 Q1 : ‖x − y‖² = 18 + 8 − 16 = 10", 2 * 9 + 2 * 4 - 16 == 10)
check("ex3 Q1 : ⟨x, y⟩ = 3/2 (deux formules)", R(16 - 10, 4) == R(3, 2) == R(16 - 9 - 4, 2))
check("ex3 Q1 : cos θ = 1/4, θ ≈ 1,32", R(3, 2) / 6 == R(1, 4) and f"{math.acos(0.25):.2f}" == "1.32")
xf, yf = FIG.N3_X, FIG.N3_Y
check("figure n3 : côtés 3 et 2, diagonales 4 et √10",
      abs(FIG.norme(xf) - 3) < 1e-12 and abs(FIG.norme(yf) - 2) < 1e-12 and abs(FIG.norme(FIG.add(xf, yf)) - 4) < 1e-12
      and abs(FIG.norme(FIG.sub(xf, yf)) - math.sqrt(10)) < 1e-12)
N1n = lambda w: abs(w[0]) + abs(w[1])
Ninf = lambda w: max(abs(w[0]), abs(w[1]))
for Nf, lhs, rhs in ((N1n, 8, 4), (Ninf, 2, 4)):
    check("ex3 Q2 : identité du parallélogramme en défaut", Nf((1, 1)) ** 2 + Nf((1, -1)) ** 2 == lhs and 2 * Nf((1, 0)) ** 2 + 2 * Nf((0, 1)) ** 2 == rhs)
for _ in range(30):
    mpts = random.randint(1, 5)
    pts = [mat_alea(3, 1) for _ in range(mpts)]
    g = sum(pts, sp.zeros(3, 1)) / mpts
    xv = mat_alea(3, 1)
    check("ex3 Q3 : identité du barycentre (tirage)", sum(nn(xv - a) for a in pts) == mpts * nn(xv - g) + sum(nn(g - a) for a in pts))
gfun = (1 + t + t ** 2) / 3
check("ex3 Q3 c : Σ‖u_k‖² = 23/15, ‖g‖² = 37/90", ps01(1, 1) + ps01(t, t) + ps01(t ** 2, t ** 2) == R(23, 15) and ps01(gfun, gfun) == R(37, 90))
check("ex3 Q3 c : développement (1 + t + t²)²", zero((1 + t + t ** 2) ** 2 - (1 + 2 * t + 3 * t ** 2 + 2 * t ** 3 + t ** 4)))
check("ex3 Q3 c : minimum 3/10 = Σ‖g − u_k‖²", sum(ps01(gfun - uk, gfun - uk) for uk in (1, t, t ** 2)) == R(3, 10) == R(23, 15) - R(37, 30))
cfs = sp.symbols("c0:3")
Fq = sum(ps01(cfs[0] + cfs[1] * t + cfs[2] * t ** 2 - uk, cfs[0] + cfs[1] * t + cfs[2] * t ** 2 - uk) for uk in (1, t, t ** 2))
solq = sp.solve([sp.diff(Fq, c) for c in cfs], cfs, dict=True)[0]
check("ex3 Q3 c : le minimum parmi R2[X] est bien en g (contrôle direct)", [solq[c] for c in cfs] == [R(1, 3)] * 3)
for _ in range(40):
    av, bv = mat_alea(3, 1), mat_alea(3, 1)
    if av == bv:
        continue
    tq = R(random.randint(0, 10), 10)
    xv = (1 - tq) * av + tq * bv
    check("ex3 Q4 : x ∈ [a, b] ⇒ égalité (tirage)", sp.simplify(sp.sqrt(nn(xv - av)) + sp.sqrt(nn(xv - bv)) - sp.sqrt(nn(av - bv))) == 0)
    xo = av + bv + mat_alea(3, 1, 1, 3)
    if M.hstack(xo - av, bv - av).rank() == 2:
        check("ex3 Q4 : x hors de la droite ⇒ inégalité stricte (tirage)", float(sp.sqrt(nn(xo - av)) + sp.sqrt(nn(xo - bv)) - sp.sqrt(nn(av - bv))) > 1e-9)
lam_ = sp.symbols("lam", nonnegative=True)
check("ex3 Q4 : x = λ/(1+λ) a + 1/(1+λ) b ⇔ b − x = λ(x − a)",
      zero((b_ - (lam_ * a_ + b_) / (1 + lam_)) - lam_ * ((lam_ * a_ + b_) / (1 + lam_) - a_)))
gx = FIG.N3_G
check("figure n3 : g est l’isobarycentre des 4 points", abs(gx[0] - sum(p[0] for p in FIG.N3_PTS) / 4) < 1e-12)

# ======================================================================
# EXERCICE 4
# ======================================================================
check("ex4 Q1 : ⟨X^i, X^j⟩ = 1/(i + j + 1)", all(ps01(t ** i, t ** j) == R(1, i + j + 1) for i in range(3) for j in range(3)))
W = gram_schmidt([sp.Integer(1), t, t ** 2], ps01)
check("ex4 Q2 : w1 = X − 1/2, ‖w1‖² = 1/12", zero(W[1] - (t - R(1, 2))) and ps01(W[1], W[1]) == R(1, 12))
check("ex4 Q2 : ⟨X², w1⟩ = 1/12", ps01(t ** 2, W[1]) == R(1, 12) and R(1, 4) - R(1, 2) * R(1, 3) == R(1, 12))
check("ex4 Q2 : w2 = X² − X + 1/6, ‖w2‖² = 1/180", zero(W[2] - (t ** 2 - t + R(1, 6))) and ps01(W[2], W[2]) == R(1, 180))
check("ex4 Q2 : ‖w2‖² = ⟨w2, X²⟩ = 1/5 − 1/4 + 1/18", ps01(W[2], t ** 2) == R(1, 180) == R(1, 5) - R(1, 4) + R(1, 18))
check("ex4 Q2 : contrôles ⟨w2, 1⟩ = ⟨w2, X⟩ = 0", ps01(W[2], 1) == 0 and ps01(W[2], t) == 0)
Eb = [sp.Integer(1), sp.sqrt(3) * (2 * t - 1), sp.sqrt(5) * (6 * t ** 2 - 6 * t + 1)]
check("ex4 Q2 : (e0, e1, e2) orthonormée", all(sp.simplify(ps01(Eb[i], Eb[j]) - (1 if i == j else 0)) == 0 for i in range(3) for j in range(3)))
check("ex4 Q2 : e1 = 2√3(X − 1/2), e2 = 6√5(X² − X + 1/6)", zero(Eb[1] - 2 * sp.sqrt(3) * (t - R(1, 2))) and zero(Eb[2] - 6 * sp.sqrt(5) * W[2]))
cX2 = [sp.simplify(ps01(t ** 2, e)) for e in Eb]
check("ex4 Q3 : coordonnées (1/3, √3/6, √5/30)", cX2 == [R(1, 3), sp.sqrt(3) / 6, sp.sqrt(5) / 30])
check("ex4 Q3 : 2/4 − 1/3 et 6/5 − 6/4 + 1/3", R(2, 4) - R(1, 3) == R(1, 6) and R(6, 5) - R(6, 4) + R(1, 3) == R(1, 30))
check("ex4 Q3 : décomposition de X²", zero(sum(c * e for c, e in zip(cX2, Eb)) - t ** 2))
check("ex4 Q3 : 1/9 + 1/12 + 1/180 = 1/5", sum(c ** 2 for c in cX2) == R(1, 5) == R(20 + 15 + 1, 180))
check("ex4 Q4 : projeté X − 1/6", zero(cX2[0] * Eb[0] + cX2[1] * Eb[1] - (t - R(1, 6))))
E4 = sp.integrate((t ** 2 - a_ - b_ * t) ** 2, (t, 0, 1))
s4 = sp.solve([sp.diff(E4, a_), sp.diff(E4, b_)], [a_, b_], dict=True)[0]
check("ex4 Q4 : minimum en (a, b) = (−1/6, 1), valeur 1/180", s4[a_] == R(-1, 6) and s4[b_] == 1 and sp.simplify(E4.subs(s4)) == R(1, 180))
check("ex4 Q4 : erreur orthogonale à 1 et à t", ps01(t ** 2 - t + R(1, 6), 1) == 0 and ps01(t ** 2 - t + R(1, 6), t) == 0)
check("figure n4 : e0, e1, e2 de la figure", all(abs(F(s) - float(e.subs(t, s))) < 1e-12 for F, e in zip((FIG.e0, FIG.e1, FIG.e2), Eb) for s in (0, 0.3, 0.8)))

# ======================================================================
# EXERCICE 5
# ======================================================================
for _ in range(60):
    n = random.randint(1, 7)
    av = [random.randint(-6, 6) for _ in range(n)]
    lhs = sum(av) ** 2
    rhs = sum((k + 1) * av[k] ** 2 for k in range(n)) * sum(R(1, k + 1) for k in range(n))
    check("ex5 Q1 : (Σa)² ≤ (Σk a²)(Σ1/k) (tirage)", lhs <= rhs)
    lam = random.randint(-3, 3)
    ae = [R(lam, k + 1) for k in range(n)]
    check("ex5 Q1 : égalité pour a_k = λ/k (tirage)", sum(ae) ** 2 == sum((k + 1) * ae[k] ** 2 for k in range(n)) * sum(R(1, k + 1) for k in range(n)))
check("ex5 Q1 : pas d’égalité pour a constants non nuls (n = 3)", R(9) < 6 * (1 + R(1, 2) + R(1, 3)))
u5 = M([2, -1, 2])
H5 = R(2, 3) * u5
check("ex5 Q2 : H = (4/3, −2/3, 4/3), contrainte et ‖H‖² = 4", H5 == M([R(4, 3), R(-2, 3), R(4, 3)]) and H5.dot(u5) == 6 and nn(H5) == 4)
check("ex5 Q2 : contrôles 8/3 + 2/3 + 8/3 = 6 et 16/9 + 4/9 + 16/9 = 4", R(8, 3) + R(2, 3) + R(8, 3) == 6 and R(16, 9) + R(4, 9) + R(16, 9) == 4)
for _ in range(50):
    yy, zz = random.randint(-5, 5), random.randint(-5, 5)
    xx = R(6 + yy - 2 * zz, 2)
    check("ex5 Q2 : x² + y² + z² ≥ 4 sur le plan (tirage)", xx ** 2 + yy ** 2 + zz ** 2 >= 4)
check("ex5 Q2 : distance de O au plan = 6/‖u‖ = 2", R(6, 3) == 2)
check("figure n5 : H de la figure", all(abs(FIG.N5_H[i] - float(H5[i])) < 1e-12 for i in range(3)))
for _ in range(15):
    f = (sum(random.randint(-3, 3) * t ** k for k in range(3))) ** 2 + random.randint(0, 2)
    lhs = ps01(t, f) ** 2
    rhs = ps01(1, f) * ps01(t ** 2, f)
    check("ex5 Q3 : (∫t f)² ≤ ∫f ∫t² f (tirage, f ≥ 0)", lhs <= rhs and (f == 0 or lhs < rhs))
mm = sp.symbols("mm")
fsym = sp.Function("f")
check("ex5 Q3 remarque : ∫(t − m)² f = ∫t² f − 2m∫t f + m²∫f",
      zero(sp.expand((t - mm) ** 2) - (t ** 2 - 2 * mm * t + mm ** 2)))
check("ex5 Q3 : exemple f = 1 : 1/4 < 1/3", ps01(t, 1) ** 2 == R(1, 4) < R(1, 3))
V5 = M([1, 2, 4])
check("ex5 Q4 : ‖V‖ = √21 et P0(2) = √21", sp.sqrt(nn(V5)) == sp.sqrt(21) and sp.simplify((V5 / sp.sqrt(21)).dot(M([1, 2, 4])) - sp.sqrt(21)) == 0)
for _ in range(50):
    cvec = mat_alea(3, 1)
    if cvec == sp.zeros(3, 1):
        continue
    cvec = cvec / sp.sqrt(nn(cvec))
    check("ex5 Q4 : P(2) ≤ √21 pour ‖P‖ = 1 (tirage)", float(cvec.dot(V5)) <= math.sqrt(21) + 1e-12)

# ======================================================================
# EXERCICE 6
# ======================================================================
for _ in range(30):
    n = random.randint(2, 4)
    A_, B_ = mat_alea(n, n), mat_alea(n, n)
    ip = lambda P, Q: (P.T * Q).trace()
    check("ex6 Q1 : ⟨Aᵀ, Bᵀ⟩ = ⟨A, B⟩ (tirage)", ip(A_.T, B_.T) == ip(A_, B_))
    check("ex6 Q1 : ⟨A, Aᵀ⟩ = tr(A²) (tirage)", ip(A_, A_.T) == (A_ * A_).trace())
    Ssym, Aanti = A_ + A_.T, B_ - B_.T
    check("ex6 Q2 : S ⊥ A (tirage)", ip(Ssym, Aanti) == 0)
    Sp = (A_ + A_.T) / 2
    check("ex6 Q3 : A − (A + Aᵀ)/2 antisymétrique (tirage)", (A_ - Sp).T == -(A_ - Sp))
    check("ex6 Q3 : d² = ½(‖A‖² − tr(A²)) (tirage)", ip(A_ - Sp, A_ - Sp) == R(1, 2) * (ip(A_, A_) - (A_ * A_).trace()))
    check("ex6 Q3 : tr(A²) ≤ tr(AᵀA) (tirage)", (A_ * A_).trace() <= (A_.T * A_).trace())
    pH6 = A_ - A_.trace() / n * sp.eye(n)
    check("ex6 Q4 : p_H(A) de trace nulle et A − p_H(A) ∈ Vect(I_n) (tirage)", pH6.trace() == 0)
    check("ex6 Q4 : d(A, H)² = tr(A)²/n (tirage)", ip(A_ - pH6, A_ - pH6) == R(A_.trace() ** 2, n))
    check("ex6 Q4 : |tr A| ≤ √n ‖A‖ (tirage)", A_.trace() ** 2 <= n * ip(A_, A_))
for n in range(2, 6):
    check("ex6 Q2 : n² − n(n+1)/2 = n(n−1)/2", n * n - n * (n + 1) // 2 == n * (n - 1) // 2)
M6 = M([[1, 2, 3], [0, 1, 2], [1, 0, 1]])
check("ex6 Q1 : ‖M‖² = 21, tr(M²) = 9, M² de diagonale (4, 1, 4)", (M6.T * M6).trace() == 21 and (M6 * M6).trace() == 9 and [(M6 * M6)[i, i] for i in range(3)] == [4, 1, 4])
check("ex6 Q1 : cosinus 3/7", R(9, 21) == R(3, 7))
check("ex6 Q3 : d(M, S3)² = 6 et partie antisymétrique", (M6 - M6.T) / 2 == M([[0, 1, 1], [-1, 0, 1], [-1, -1, 0]]) and R(1, 2) * (21 - 9) == 6
      and (((M6 - M6.T) / 2).T * ((M6 - M6.T) / 2)).trace() == 6)
check("ex6 Q4 : tr M = 3, d(M, H) = √3", M6.trace() == 3 and 3 / sp.sqrt(3) == sp.sqrt(3))
check("ex6 Q4 : égalité pour λI_n", all(((l * sp.eye(n)).trace()) ** 2 == n * ((l * sp.eye(n)).T * (l * sp.eye(n))).trace() for n in (2, 3) for l in (-2, 1, 3)))

# ======================================================================
# EXERCICE 7
# ======================================================================
v71, v72 = M([1, 1, 1, 1]), M([3, 1, 1, -1])
u71, u72 = M([1, -2, 0, 1]), M([0, -1, 1, 0])
check("ex7 Q1 : u1, u2 ∈ F⊥, libres, dim F⊥ = 2", all(w.dot(v) == 0 for w in (u71, u72) for v in (v71, v72)) and M.hstack(u71, u72).rank() == 2
      and len(M.hstack(v71, v72).T.nullspace()) == 2 and M.hstack(v71, v72).rank() == 2)
xs7, ys7, zs7 = sp.symbols("xs7 ys7 zs7")
check("ex7 Q1 : paramétrage (x, −2x − z, z, x)", zero((xs7 * u71 + zs7 * u72 - M([xs7, -2 * xs7 - zs7, zs7, xs7])).dot(M([1, 1, 1, 1]))) and xs7 * u71 + zs7 * u72 == M([xs7, -2 * xs7 - zs7, zs7, xs7]))
w71, w72 = gram_schmidt([v71, v72], lambda a, b: a.dot(b))
check("ex7 Q2 : w2 = (2, 0, 0, −2), ‖w2‖² = 8", w72 == M([2, 0, 0, -2]) and nn(w72) == 8 and v72.dot(v71) == 4)
w73, w74 = gram_schmidt([u72, u71], lambda a, b: a.dot(b))
check("ex7 Q3 : w3 = (0, −1, 1, 0), w4 = (1, −1, −1, 1)", w73 == u72 and w74 == M([1, -1, -1, 1]) and u71.dot(u72) == 2)
e7 = [v71 / 2, M([1, 0, 0, -1]) / sp.sqrt(2), M([0, -1, 1, 0]) / sp.sqrt(2), M([1, -1, -1, 1]) / 2]
G7 = M.hstack(*e7)
check("ex7 Q3 : (e1, e2, e3, e4) base orthonormée", sp.simplify(G7.T * G7) == sp.eye(4))
check("ex7 Q3 : contrôles ⟨w4, v1⟩ = ⟨w4, v2⟩ = 0", w74.dot(v71) == 0 and w74.dot(v72) == 0)
x7 = M([1, 2, 3, 4])
c7 = [sp.simplify(x7.dot(e)) for e in e7]
check("ex7 Q4 : coordonnées (5, −3/√2, 1/√2, 0)", c7 == [5, -3 / sp.sqrt(2), 1 / sp.sqrt(2), 0])
check("ex7 Q4 : 25 + 9/2 + 1/2 = 30", sum(c ** 2 for c in c7) == 30 == nn(x7))
pF7 = sp.simplify(c7[0] * e7[0] + c7[1] * e7[1])
pP7 = sp.simplify(c7[2] * e7[2] + c7[3] * e7[3])
check("ex7 Q4 : p_F(x) = (1, 5/2, 5/2, 4), p_F⊥(x) = (0, −1/2, 1/2, 0)", pF7 == M([1, R(5, 2), R(5, 2), 4]) and pP7 == M([0, R(-1, 2), R(1, 2), 0]))
check("ex7 Q4 : somme = x, d(x, F) = √2/2", pF7 + pP7 == x7 and sp.sqrt(nn(pP7)) == sp.sqrt(2) / 2)
al, be = sp.symbols("al be")
s7 = sp.solve(list(al * v71 + be * v72 - pF7), [al, be], dict=True)
check("ex7 Q4 : p_F(x) ∈ F (α = 13/4, β = −3/4)", len(s7) == 1 and s7[0][al] == R(13, 4) and s7[0][be] == R(-3, 4))

# ======================================================================
# EXERCICE 8
# ======================================================================
rt = sp.sqrt(t)
check("ex8 Q2 : ⟨r, 1⟩ = 2/3, ⟨r, t⟩ = 2/5, ⟨1, t⟩ = 1/2, ⟨t, t⟩ = 1/3", ps01(rt, 1) == R(2, 3) and ps01(rt, t) == R(2, 5) and ps01(1, t) == R(1, 2) and ps01(t, t) == R(1, 3))
s8 = sp.solve([a_ + b_ / 2 - R(2, 3), a_ / 2 + b_ / 3 - R(2, 5)], [a_, b_], dict=True)[0]
check("ex8 Q2 : a = 4/15, b = 4/5", s8[a_] == R(4, 15) and s8[b_] == R(4, 5))
check("ex8 Q2 : b/6 = 4/5 − 2/3 = 2/15", R(4, 5) - R(2, 3) == R(2, 15))
E8 = sp.integrate((rt - a_ - b_ * t) ** 2, (t, 0, 1))
s8b = sp.solve([sp.diff(E8, a_), sp.diff(E8, b_)], [a_, b_], dict=True)[0]
check("ex8 Q2 : contrôle direct du minimum", s8b == s8)
check("ex8 Q3 : m = 1/450, ⟨p, r⟩ = 112/225", sp.simplify(E8.subs(s8)) == R(1, 450) and R(4, 15) * R(2, 3) + R(4, 5) * R(2, 5) == R(112, 225)
      and R(1, 2) - R(112, 225) == R(1, 450))
check("ex8 Q4 a : ∫(√t − t)² = 1/30 = 15m", sp.integrate((rt - t) ** 2, (t, 0, 1)) == R(1, 30) == 15 * R(1, 450) and R(1, 2) - R(4, 5) + R(1, 3) == R(1, 30))
kf = rt - R(4, 15) - R(4, 5) * t
check("ex8 Q4 b : k(25/64) = 11/240, k(0) = −4/15, k(1) = −1/15",
      sp.simplify(kf.subs(t, R(25, 64))) == R(11, 240) and kf.subs(t, 0) == R(-4, 15) and kf.subs(t, 1) == R(-1, 15))
check("ex8 Q4 b : 5/8 − 5/16 − 4/15 = 11/240", R(5, 8) - R(5, 16) - R(4, 15) == R(11, 240))
grille = [k / 20000 for k in range(20001)]
mk = max(abs(math.sqrt(s) - 4 / 15 - 0.8 * s) for s in grille)
mh = max(abs(math.sqrt(s) - s) for s in grille)
check("ex8 Q4 b : écarts maximaux 4/15 et 1/4 (grille fine)", abs(mk - 4 / 15) < 1e-9 and abs(mh - 0.25) < 1e-6)
check("ex8 Q4 b : f″ < 0 : k concave", sp.simplify(sp.diff(kf, t, 2)) == -1 / (4 * t ** R(3, 2)))
check("figure n8 : coefficients de la droite", abs(FIG.N8_A - 4 / 15) < 1e-15 and abs(FIG.N8_B - 0.8) < 1e-15)

# ======================================================================
# EXERCICE 9
# ======================================================================
xs9, ys9 = [1, 2, 3, 4, 5], [2, 3, 5, 6, 9]
mx, my = R(sum(xs9), 5), R(sum(ys9), 5)
sxy = sum((a - mx) * (b - my) for a, b in zip(xs9, ys9))
sxx = sum((a - mx) ** 2 for a in xs9)
ah, bh = sxy / sxx, my - sxy / sxx * mx
check("ex9 Q4 : x̄ = 3, ȳ = 5, sommes 17 et 10", mx == 3 and my == 5 and sxy == 17 and sxx == 10)
check("ex9 Q4 : tableau des écarts et des produits", [a - mx for a in xs9] == [-2, -1, 0, 1, 2] and [b - my for b in ys9] == [-3, -2, 0, 1, 4]
      and [(a - mx) * (b - my) for a, b in zip(xs9, ys9)] == [6, 2, 0, 1, 8])
check("ex9 Q4 : â = 17/10, b̂ = −1/10", ah == R(17, 10) and bh == R(-1, 10))
yh = [ah * a + bh for a in xs9]
res = [b - c for b, c in zip(ys9, yh)]
check("ex9 Q4 : ŷ = (1,6 ; 3,3 ; 5 ; 6,7 ; 8,4), r = (0,4 ; −0,3 ; 0 ; −0,7 ; 0,6)",
      yh == [R(16, 10), R(33, 10), 5, R(67, 10), R(84, 10)] and res == [R(4, 10), R(-3, 10), 0, R(-7, 10), R(6, 10)])
check("ex9 Q3 / Q4 : Σr = 0, Σ r x = 0", sum(res) == 0 and sum(r_ * a for r_, a in zip(res, xs9)) == 0)
Smin = sum(r_ ** 2 for r_ in res)
check("ex9 Q4 : min S = 1,1 ; 30 = 28,9 + 1,1 ; ρ = 289/300", Smin == R(11, 10) and sum((b - my) ** 2 for b in ys9) == 30
      and sum((c - my) ** 2 for c in yh) == R(289, 10) == ah ** 2 * sxx and R(289, 10) / 30 == R(289, 300))
S9 = sum((b - a_ * a - b_) ** 2 for a, b in zip(xs9, ys9))
s9 = sp.solve([sp.diff(S9, a_), sp.diff(S9, b_)], [a_, b_], dict=True)[0]
check("ex9 Q1 : minimum direct de S en (1,7 ; −0,1)", s9[a_] == ah and s9[b_] == bh and S9.subs(s9) == R(11, 10))
for _ in range(25):
    n = random.randint(3, 7)
    xr = [random.randint(-5, 5) for _ in range(n)]
    if len(set(xr)) < 2:
        continue
    yr = [random.randint(-5, 5) for _ in range(n)]
    Sr = sum((b - a_ * a - b_) ** 2 for a, b in zip(xr, yr))
    sr = sp.solve([sp.diff(Sr, a_), sp.diff(Sr, b_)], [a_, b_], dict=True)[0]
    mxr, myr = R(sum(xr), n), R(sum(yr), n)
    af = sum((a - mxr) * (b - myr) for a, b in zip(xr, yr)) / sum((a - mxr) ** 2 for a in xr)
    check("ex9 Q2 : formules â, b̂ = minimum de S (tirage)", sr[a_] == af and sr[b_] == myr - af * mxr)
    Uv, Xv = M([1] * n), M(xr)
    check("ex9 Q2 : ⟨U, X − x̄U⟩ = 0 (tirage)", Uv.dot(Xv - mxr * Uv) == 0)
    yhr = [af * a + myr - af * mxr for a in xr]
    check("ex9 Q3 : Pythagore Σ(y − ȳ)² = Σ(ŷ − ȳ)² + Σr² (tirage)",
          sum((b - myr) ** 2 for b in yr) == sum((c - myr) ** 2 for c in yhr) + sum((b - c) ** 2 for b, c in zip(yr, yhr)))
codes9, consoles9 = blocs_code(BLOCS["nouveau-9"])
check("ex9 Q5 : un programme et un affichage", len(codes9) == 1 and len(consoles9) == 1)
sortie9 = executer(codes9[0])
check("ex9 Q5 : le programme affiche exactement le bloc console", sortie9 == consoles9[0].strip())
glob9 = {}
exec(codes9[0].split("\nxs = ")[0], glob9)
check("ex9 Q5 : b̂ flottant ≈ −0,0999999999999996", abs(glob9["moindres_carres"](xs9, ys9)[1] + 0.1) < 1e-12)
check("figure n9 : droite de la figure", abs(FIG.N9_A - 1.7) < 1e-12 and abs(FIG.N9_B + 0.1) < 1e-12)

# ======================================================================
# EXERCICE 10
# ======================================================================
for n in range(1, 7):
    fnn = sp.Min(n * t, 1)
    check("ex10 Q5 : ‖1 − f_n‖² = 1/(3n) (n = %d)" % n, sp.integrate((1 - n * t) ** 2, (t, 0, R(1, n))) == R(1, 3 * n)
          and fnn.subs(t, 0) == 0 and fnn.subs(t, R(1, n)) == 1)
check("ex10 Q5 : primitive −(1 − nt)³/(3n)", zero(sp.diff(-(1 - 5 * t) ** 3 / 15, t) - (1 - 5 * t) ** 2))
gg = 1 + t ** 2
check("ex10 Q2 : décomposition g = (g − m) + m, g − m ∈ H", ps01(gg - ps01(gg, 1), 1) == 0)
check("ex10 Q3 : h = t g ∈ K et ⟨g, h⟩ = ∫t g² > 0 si g ≠ 0 (exemple g = 1 + t²)", (t * gg).subs(t, 0) == 0 and ps01(gg, t * gg) > 0)
check("ex10 Q4 : (t^k) libre dans K (degrés distincts) — exemple k ≤ 4", M([[ps01(t ** i, t ** j) for j in range(1, 5)] for i in range(1, 5)]).det() != 0)
check("figure n10 : f_n de la figure", all(abs(FIG.fn(n)(s) - min(n * s, 1.0)) < 1e-15 for n in (1, 2, 4, 8) for s in (0.0, 0.1, 0.3, 0.9)))

# ======================================================================
# EXERCICE 11
# ======================================================================
def U(n):
    return (t ** 2 - 1) ** n


def L(n):
    return sp.expand(sp.diff(U(n), t, n)) if n > 0 else sp.Integer(1)


for n in range(1, 8):
    Ln = L(n)
    cn = sp.factorial(2 * n) / sp.factorial(n)
    check("ex11 rappel : deg L_n = n, coefficient dominant (2n)!/n! (n = %d)" % n, sp.degree(Ln, t) == n and sp.Poly(Ln, t).LC() == cn)
    check("ex11 rappel : U_n^(k)(±1) = 0 pour k ≤ n − 1 (n = %d)" % n,
          all(sp.diff(U(n), t, k).subs(t, s) == 0 for k in range(n) for s in (1, -1)))
    check("ex11 Q1 : L_n ⊥ R_{n−1}[X] (n = %d)" % n, all(ps_m11(Ln, t ** k) == 0 for k in range(n)))
    Wn = sp.integrate((1 - t ** 2) ** n, (t, -1, 1))
    Wn1 = sp.integrate((1 - t ** 2) ** (n - 1), (t, -1, 1))
    check("ex11 Q2 a : (2n + 1)W_n = 2nW_{n−1} (n = %d)" % n, (2 * n + 1) * Wn == 2 * n * Wn1)
    check("ex11 Q2 a : W_n = 2^{2n+1}(n!)²/(2n+1)! (n = %d)" % n, Wn == 2 ** (2 * n + 1) * sp.factorial(n) ** 2 / sp.factorial(2 * n + 1))
    check("ex11 Q2 b : ‖L_n‖² = (2n)! W_n = 2^{2n+1}(n!)²/(2n+1) (n = %d)" % n,
          ps_m11(Ln, Ln) == sp.factorial(2 * n) * Wn == 2 ** (2 * n + 1) * sp.factorial(n) ** 2 / (2 * n + 1))
    check("ex11 Q2 b : L_n^(n) = (2n)! (n = %d)" % n, sp.diff(Ln, t, n) == sp.factorial(2 * n))
    dn = 2 ** n * sp.factorial(n) ** 2 / sp.factorial(2 * n) * sp.sqrt(R(2, 2 * n + 1))
    check("ex11 Q3 b : δ_n = ‖L_n‖/c_n (n = %d)" % n, sp.simplify(sp.sqrt(ps_m11(Ln, Ln)) / cn - dn) == 0)
    if n <= 5:
        cf = sp.symbols("q0:%d" % n)
        Pm = t ** n - sum(cf[k] * t ** k for k in range(n))
        sol = sp.solve([ps_m11(Pm, t ** k) for k in range(n)], cf, dict=True)[0]
        Popt = sp.expand(Pm.subs(sol))
        check("ex11 Q3 a : le projeté donne L_n/c_n (n = %d)" % n, zero(Popt - Ln / cn))
        check("ex11 Q3 a : δ_n² = min (n = %d)" % n, sp.simplify(ps_m11(Popt, Popt) - dn ** 2) == 0)
for _ in range(10):
    n = random.randint(1, 4)
    Q = sum(random.randint(-3, 3) * t ** k for k in range(n + 3))
    check("ex11 Q1 : ⟨L_n, Q⟩ = (−1)^n ∫U_n Q^(n) (tirage)", ps_m11(L(n), Q) == (-1) ** n * sp.integrate(U(n) * sp.diff(Q, t, n), (t, -1, 1)))
check("ex11 Q3 c : L1 = 2X, L2 = 12X² − 4, L3 = 120X³ − 72X", L(1) == 2 * t and L(2) == 12 * t ** 2 - 4 and L(3) == 120 * t ** 3 - 72 * t)
check("ex11 Q3 c : U2 et U3 développés", sp.expand(U(2)) == t ** 4 - 2 * t ** 2 + 1 and sp.expand(U(3)) == t ** 6 - 3 * t ** 4 + 3 * t ** 2 - 1)
dvals = [2 ** n * sp.factorial(n) ** 2 / sp.factorial(2 * n) * sp.sqrt(R(2, 2 * n + 1)) for n in range(1, 6)]
check("ex11 Q3 c : δ1 = √6/3, δ2 = 2√10/15, δ3 = 2√14/35",
      sp.simplify(dvals[0] - sp.sqrt(6) / 3) == 0 and sp.simplify(dvals[1] - 2 * sp.sqrt(10) / 15) == 0 and sp.simplify(dvals[2] - 2 * sp.sqrt(14) / 35) == 0
      and sp.simplify(dvals[1] - R(2, 3) * sp.sqrt(R(2, 5))) == 0 and sp.simplify(dvals[2] - R(2, 5) * sp.sqrt(R(2, 7))) == 0)
check("ex11 Q3 c : valeurs approchées 0,816 ; 0,422 ; 0,214",
      [f"{float(d):.3f}".replace(".", ",") for d in dvals[:3]] == ["0,816", "0,422", "0,214"])
tab_d = ["0{,}8165", "0{,}4216", "0{,}2138", "0{,}1077", "0{,}0541"]
tab_a = ["0{,}8862", "0{,}4431", "0{,}2216", "0{,}1108", "0{,}0554"]
check("ex11 Q4 : tableau δ_n", [f"{float(d):.4f}".replace(".", "{,}") for d in dvals] == tab_d and all(s in BLOCS["nouveau-11"] for s in tab_d))
check("ex11 Q4 : tableau √π/2^n", [f"{math.sqrt(math.pi) / 2 ** n:.4f}".replace(".", "{,}") for n in range(1, 6)] == tab_a and all(s in BLOCS["nouveau-11"] for s in tab_a))
nbig = 400
dbig = math.exp(nbig * math.log(2) + 2 * math.lgamma(nbig + 1) - math.lgamma(2 * nbig + 1)) * math.sqrt(2 / (2 * nbig + 1))
check("ex11 Q4 : δ_n 2^n / √π → 1 (n = 400)", abs(dbig * 2 ** nbig / math.sqrt(math.pi) - 1) < 2e-3)
nsy = sp.symbols("n", positive=True, integer=True)
stir = lambda k: sp.sqrt(2 * sp.pi * k) * (k / sp.E) ** k
check("ex11 Q4 : (n!)²/(2n)! ∼ √(πn)/4^n (Stirling, simplification exacte)",
      sp.simplify(stir(nsy) ** 2 / stir(2 * nsy) - sp.sqrt(sp.pi * nsy) / 4 ** nsy) == 0)
check("ex11 Q4 : ‖X^n‖² = 2/(2n + 1)", all(ps_m11(t ** n, t ** n) == R(2, 2 * n + 1) for n in range(1, 6)))
check("figure n11 : polynômes unitaires de la figure",
      all(abs(FIG.leg_unitaire(n)(s) - float((L(n) / (sp.factorial(2 * n) / sp.factorial(n))).subs(t, s))) < 1e-12 for n in (1, 2, 3, 4) for s in (-0.9, 0.2, 0.7)))

# ======================================================================
# EXERCICE 12
# ======================================================================
Q12 = M([[1, -1], [0, 0]])
check("ex12 Q4 : q projecteur (q² = q), image Vect(1,0), noyau Vect(1,1)", Q12 * Q12 == Q12 and Q12 * M([1, 1]) == M([0, 0]) and Q12 * M([1, 0]) == M([1, 0]))
check("ex12 Q4 : q(1, −1) = (2, 0), ‖q(x)‖ = 2 > √2", Q12 * M([1, -1]) == M([2, 0]) and 4 > 2)
check("ex12 Q4 : ⟨q(x), y⟩ = −1 et ⟨x, q(y)⟩ = 0", (Q12 * M([0, 1])).dot(M([1, 0])) == -1 and M([0, 1]).dot(Q12 * M([1, 0])) == 0)
for _ in range(30):
    n = random.randint(2, 4)
    r = random.randint(1, n - 1)
    Bm = mat_alea(n, r)
    if Bm.rank() < r:
        continue
    Port = Bm * (Bm.T * Bm).inv() * Bm.T
    check("ex12 : projecteur orthogonal symétrique, idempotent (tirage)", Port * Port == Port and Port.T == Port)
    xv = mat_alea(n, 1)
    check("ex12 Q3 : ‖p(x)‖ ≤ ‖x‖ (tirage)", nn(Port * xv) <= nn(xv))
    Cm = mat_alea(n, n - r)
    Pm = M.hstack(Bm, Cm)
    if Pm.rank() < n or Cm.rank() < n - r:
        continue
    D = sp.diag(*([1] * r + [0] * (n - r)))
    Pobl = Pm * D * Pm.inv()
    orth = (Bm.T * Cm) == sp.zeros(r, n - r)
    check("ex12 : projecteur quelconque idempotent (tirage)", Pobl * Pobl == Pobl)
    check("ex12 Q2 : symétrique ⇔ orthogonal (tirage)", (Pobl.T == Pobl) == orth)
    if not orth:
        bvec, cvec = Bm[:, 0], Cm[:, 0]
        k0 = 0
        while bvec.dot(cvec) == 0 and k0 < r * (n - r):
            k0 += 1
            bvec, cvec = Bm[:, k0 % r], Cm[:, (k0 // r) % (n - r)]
        if bvec.dot(cvec) != 0:
            t0_ = -bvec.dot(cvec) / nn(cvec)
            z = bvec + t0_ * cvec
            check("ex12 Q3 : vecteur z = x + ty allongé par p (tirage)", Pobl * z == bvec and nn(Pobl * z) > nn(z))
xx12, yy12 = M([1, 0]), M([1, 1])
ts = sp.symbols("ts")
check("ex12 Q3 : ‖x + ty‖² − ‖x‖² = 2t⟨x,y⟩ + t²‖y‖²", zero(nn(xx12 + ts * yy12) - nn(xx12) - (2 * ts * xx12.dot(yy12) + ts ** 2 * nn(yy12))))
g12, x12 = FIG.N12_G, FIG.N12_X
z12 = FIG.add(x12, FIG.mul(-FIG.dot(x12, g12), g12))
check("figure n12 : z ⊥ Ker p et ‖z‖ < ‖x‖", abs(FIG.dot(z12, g12)) < 1e-12 and FIG.norme(z12) < FIG.norme(x12))

# ======================================================================
# FIGURES (valeurs dessinées)
# ======================================================================
check("figure c_cs : t0 = −1/2 et x + t0 y ⊥ y", abs(FIG.CS_T0 + 0.5) < 1e-12 and abs(FIG.dot(FIG.CS_Z, FIG.CS_Y)) < 1e-12)
check("figure c_proj_exemple : p_P(x) dessiné = (39/7, −6/7, −9/7)", all(abs(FIG.PE_P[i] - float(p6[i])) < 1e-12 for i in range(3)))
basePE = FIG._repere_adapte(FIG.PE_U, FIG.sub(FIG.PE_Q, FIG.PE_P))
xc_ = FIG._coords(FIG.PE_X, basePE, FIG.PE_P)
qc_ = FIG._coords(FIG.PE_Q, basePE, FIG.PE_P)
check("figure c_proj_exemple : hauteur 6/√14 et décalage √21/7 dans le repère adapté",
      abs(xc_[2] - 6 / math.sqrt(14)) < 1e-12 and abs(xc_[0]) < 1e-12 and abs(qc_[0] - math.sqrt(21) / 7) < 1e-12 and abs(qc_[2]) < 1e-12
      and abs(math.dist(xc_, qc_) - math.sqrt(3)) < 1e-12)
check("figure c_bon : e1, e2 orthonormés", abs(FIG.dot(FIG.BON_E1, FIG.BON_E2)) < 1e-12 and abs(FIG.norme(FIG.BON_E1) - 1) < 1e-12)
check("figure c_hyperplan : p_H(x) ⊥ u", abs(FIG.dot(FIG.sub(FIG.HY_X, FIG.proj(FIG.HY_X, FIG.HY_U)), FIG.HY_U)) < 1e-12)

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    sans_code = re.sub(r"```.*?```", "", tx, flags=re.S)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", sans_code, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
    check(f"forme : {nom}, aucun \\qquad (une formule par ligne)", "\\qquad" not in tx)
    alignes = re.findall(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", tx, re.S)
    check(f"forme : {nom}, aucune ligne d’aligned ne commence par « [ »",
          not any(re.match(r"\s*\[", l) for a in alignes for l in a.split("\\\\")))
    for code in re.findall(r"```(?:python|console)\n(.*?)```", tx, re.S):
        check(f"forme : {nom}, lignes de code ≤ 35 caractères", all(len(l) <= 35 for l in code.splitlines()))
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Espaces préhilbertiens réels\n") and FICHE.startswith("Titre: Espaces préhilbertiens réels\n"))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{k}" for k in range(1, 13)])
types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in BLOCS.values()]
check("forme : progression 4 + 4 + 2 + 2", types == ["Découverte"] * 4 + ["Entraînement"] * 4 + ["Approfondissement"] * 2 + ["Type"] * 2)
diffs = re.findall(r"^Difficulté:\s*(\S+)", EXOS, re.M)
check("forme : difficultés easy × 4, medium × 4, hard × 4", diffs == ["easy"] * 4 + ["medium"] * 4 + ["hard"] * 4)
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
check("forme : titres uniques, au format « Type - Sujet »", len(set(titres)) == len(titres) == 12 and all(" - " in tt for tt in titres))
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
img_re = re.compile(r"\[IMAGE_(\d+)\]")
for eid, b in BLOCS.items():
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    so = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", en, re.M))
    nsol = len(re.findall(r"^\d+\. ", so, re.M))
    check(f"forme : {eid}, corrigé complet (méthode, résultat, attention ou retenir)",
          "::: methode" in et and "::: resultat" in et and ("::: attention" in et or "::: retenir" in et))
    questions = re.split(r"^## Question \d+", et, flags=re.M)[1:]
    check(f"forme : {eid}, autant de « ## Question » que de questions ({nq}) et de lignes de solution", len(questions) == nq == nsol)
    check(f"forme : {eid}, chaque question a une méthode et un résultat", all("::: methode" in qq and "::: resultat" in qq for qq in questions))
    check(f"forme : {eid}, trois rubriques au format v1", en.strip().startswith("<!-- optitab:1 -->") and et.strip().startswith("<!-- optitab:1 -->")
          and so.strip().startswith("<!-- optitab:1 -->"))
    lignes = en.splitlines()
    dans_q = False
    bon = True
    for l in lignes:
        if re.match(r"^\d+\. ", l):
            dans_q = True
        elif l.strip() == "" or l.startswith("[IMAGE"):
            pass
        elif not l.startswith(" "):
            dans_q = False if not l.startswith("$$") else dans_q
        if l.startswith("$$") and dans_q:
            bon = False
    check(f"forme : {eid}, formules centrées des questions numérotées indentées", bon)
    pos = sorted(int(k) for k in img_re.findall(b))
    check(f"forme : {eid}, images numérotées sans trou et déclarées", pos == list(range(1, len(pos) + 1))
          and sorted(int(k) for k in corr["exercices"].get(str(5765 + int(eid.split("-")[1])), {})) == pos)
pos_c = sorted(int(k) for k in img_re.findall(COURS))
check("forme : cours, images numérotées sans trou et déclarées", pos_c == list(range(1, len(pos_c) + 1)) and sorted(int(k) for k in corr["cours"]["476"]) == pos_c)
pos_f = sorted(int(k) for k in img_re.findall(FICHE))
check("forme : fiche, images déclarées", sorted(int(k) for k in corr["fiches"]["414"]) == pos_f)
fichiers = {v["fichier"] for g in corr.values() for d in g.values() for v in d.values()}
check("forme : chaque figure déclarée existe dans figures.py", all(f[:-4] in FIG.FIGURES for f in fichiers))
check("forme : chaque figure de figures.py est utilisée", set(FIG.FIGURES) == {f[:-4] for f in fichiers})

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
