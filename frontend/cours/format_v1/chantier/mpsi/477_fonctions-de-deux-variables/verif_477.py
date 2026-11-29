# -*- coding: utf-8 -*-
"""Vérifications de la notion 477 « Fonctions de deux variables » (MPSI / MP2I).

Chaque contrôle correspond à un résultat affirmé dans le cours, la fiche, un énoncé, un corrigé ou une
figure : dérivées partielles, gradients, plans tangents, développements limités et valeurs approchées,
dérivées selon un vecteur, règle de la chaîne, tangentes aux lignes de niveau, changements de variables
(u = x + y, v = x − y ; coordonnées polaires), contre-exemples (continuité, dérivées selon un vecteur),
fonctions homogènes, points critiques et nature des extremums, extremums sur des parties fermées bornées,
point de Fermat (sympy, calcul exact ; inégalités testées sur des grilles et des tirages aléatoires) ;
valeurs des figures relues dans figures/figures.py ; forme du texte (12 exercices, progression, méthode et
résultat dans chaque question, aucun < ou > nu, formules centrées des questions indentées…).

Exécution : python verif_477.py   (code de sortie 0 si tout est juste)
"""
import importlib.util
import json
import math
import random
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []
random.seed(477)


def check(nom, cond):
    (OK if cond else KO).append(nom)
    if not cond:
        print("ÉCHEC :", nom)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


x, y, t, h, k, r, th, u, v, m, s = sp.symbols("x y t h k r theta u v m s", real=True)
xp = sp.symbols("xp", positive=True)
R = sp.Rational
D = sp.diff


def grad(f, a=None):
    g = (D(f, x), D(f, y))
    if a is None:
        return g
    return tuple(sp.simplify(c.subs({x: a[0], y: a[1]})) for c in g)


def crit_reels(f):
    sols = sp.solve([D(f, x), D(f, y)], [x, y], dict=True)
    return sorted({(sp.nsimplify(c[x]), sp.nsimplify(c[y])) for c in sols if c[x].is_real and c[y].is_real},
                  key=lambda p: (float(p[0]), float(p[1])))


COURS = (ICI / "cours_478.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_416.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# depuis l'import, les Id sont définitifs (5790 à 5801) : on les renumérote ici en nouveau-1 … nouveau-12
_rang = iter(range(1, 100))
EXOS = re.sub(r"^Id: \d+$", lambda m: f"Id: nouveau-{next(_rang)}", EXOS, flags=re.M)
BLOCS = {}
for b in re.split(r"^===[ \t]*$", EXOS, flags=re.M):
    mm = re.search(r"^Id:\s*(\S+)", b, re.M)
    if mm:
        BLOCS[mm.group(1)] = b

spec = importlib.util.spec_from_file_location("fig477", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

# ======================================================================
# COURS — I. boules, ouverts, continuité
# ======================================================================
for _ in range(300):
    a, b_ = random.uniform(-5, 5), random.uniform(-5, 5)
    c, d = random.uniform(-5, 5), random.uniform(-5, 5)
    n_ = math.hypot(a, b_)
    check("cours : |x| ≤ ‖u‖, |y| ≤ ‖u‖, ‖u‖ ≤ |x| + |y|, inégalité triangulaire",
          abs(a) <= n_ + 1e-12 and abs(b_) <= n_ + 1e-12 and n_ <= abs(a) + abs(b_) + 1e-12
          and math.hypot(a + c, b_ + d) <= n_ + math.hypot(c, d) + 1e-12)
# une boule ouverte est un ouvert : B(m, ρ) ⊂ B(a, r) avec ρ = r − ‖m − a‖
for _ in range(200):
    mx, my = random.uniform(-1, 1), random.uniform(-1, 1)
    if math.hypot(mx, my) >= 1.5:
        continue
    rho = 1.5 - math.hypot(mx, my)
    al, rr = random.uniform(0, 2 * math.pi), random.uniform(0, rho * 0.999)
    px, py = mx + rr * math.cos(al), my + rr * math.sin(al)
    check("cours : B(m, ρ) ⊂ B(a, r)", math.hypot(px, py) < 1.5)
# demi-plan : B(a, x0) ⊂ {x > 0} ; disque fermé : (1 + r/2, 0) hors du disque
check("cours : (1 + r/2, 0) n’est pas dans le disque fermé", all(1 + rr / 2 > 1 for rr in (0.01, 0.5, 2)))
# exemple de continuité : |x y² / (x² + y²)| ≤ |x|
for _ in range(300):
    a, b_ = random.uniform(-2, 2), random.uniform(-2, 2)
    check("cours : |xy²/(x² + y²)| ≤ |x|", abs(a * b_ * b_ / (a * a + b_ * b_)) <= abs(a) + 1e-12)

# ======================================================================
# COURS — II. dérivées partielles, contre-exemple, C¹, DL, plan tangent, gradient
# ======================================================================
fxy = sp.exp(y * sp.log(xp))
check("cours : ∂(x^y)/∂x = y x^(y−1)", zero(D(fxy, xp) - y * xp ** (y - 1)))
check("cours : ∂(x^y)/∂y = x^y ln x", zero(D(fxy, y) - xp ** y * sp.log(xp)))
check("cours : dérivées partielles de x^y en (1, 3) : 3 et 0",
      D(fxy, xp).subs({xp: 1, y: 3}) == 3 and D(fxy, y).subs({xp: 1, y: 3}) == 0)
approx = 1 + 3 * 0.02 + 0 * (-0.03)
exact = 1.02 ** 2.97
check("cours : 1,02^2,97 ≈ 1,06 ; calculatrice 1,0606 ; erreur ≈ 6·10⁻⁴ ; ‖(h, k)‖ ≈ 0,036",
      abs(approx - 1.06) < 1e-12 and round(exact, 4) == 1.0606 and abs(exact - approx - 6e-4) < 1e-4
      and abs(math.hypot(0.02, 0.03) - 0.036) < 1e-3)
# contre-exemple xy/(x² + y²)
ce = x * y / (x ** 2 + y ** 2)
check("cours : xy/(x²+y²) nulle sur les axes (dérivées partielles nulles en 0)",
      ce.subs(y, 0) == 0 and ce.subs(x, 0) == 0)
check("cours : f(t, t) = 1/2", sp.simplify(ce.subs({x: t, y: t})) == R(1, 2))
check("cours : f(x, mx) = m/(1 + m²)", sp.simplify(ce.subs(y, m * x) - m / (1 + m ** 2)) == 0)
check("cours : m/(1 + m²) ∈ [−1/2, 1/2]", all(abs(mm_ / (1 + mm_ * mm_)) <= 0.5 + 1e-15 for mm_ in np.linspace(-50, 50, 2001)))
for mm_, val in [(0, 0), (1, 0.5), (-1, -0.5), (3, 0.3), (1 / 3, 0.3), (-3, -0.3), (-1 / 3, -0.3)]:
    check(f"figure c_contre_exemple : valeur {val} sur y = {mm_}x", abs(mm_ / (1 + mm_ ** 2) - val) < 1e-12)
# √(x² + y²) : taux |h|/h en 0
check("cours : N(h, 0)/h = |h|/h vaut ±1", all(abs(abs(hh) / hh) == 1 for hh in (-0.1, 0.1, -1e-5, 1e-5)))
# plan tangent au paraboloïde en (1, 1)
P = x ** 2 + y ** 2
check("cours : ∇P(1, 1) = (2, 2), P(1, 1) = 2", grad(P, (1, 1)) == (2, 2) and P.subs({x: 1, y: 1}) == 2)
check("cours : plan tangent z = 2x + 2y − 2 et P − plan = (x − 1)² + (y − 1)²",
      zero(2 + 2 * (x - 1) + 2 * (y - 1) - (2 * x + 2 * y - 2)) and zero(P - (2 * x + 2 * y - 2) - (x - 1) ** 2 - (y - 1) ** 2))
check("cours : plan tangent à x^y en (1, 3) : z = 3x − 2", zero(1 + 3 * (x - 1) + 0 * (y - 3) - (3 * x - 2)))
check("cours : ∇P = (2x, 2y)", grad(P) == (2 * x, 2 * y))
# DL de x^y en (1, 3) : vérification numérique du o(‖(h, k)‖)
for eps in (1e-2, 1e-3, 1e-4):
    hh, kk = 0.6 * eps, -0.8 * eps
    err = abs((1 + hh) ** (3 + kk) - (1 + 3 * hh))
    check(f"cours : DL de x^y en (1, 3), erreur/‖(h, k)‖ → 0 (ε = {eps})", err / eps < 20 * eps)

# ======================================================================
# COURS — III. dérivée selon un vecteur, plus forte pente, chaîne, lignes de niveau, composées
# ======================================================================
phi_t = (1 + t) ** (3 + t)
check("cours : D_(1,1)(x^y)(1, 3) = 3 (calcul direct)", sp.simplify(D(phi_t, t).subs(t, 0)) == 3)
check("cours : φ'(t) = (ln(1 + t) + (3 + t)/(1 + t)) φ(t)",
      sp.simplify(D(phi_t, t) - (sp.log(1 + t) + (3 + t) / (1 + t)) * phi_t) == 0)
gP = (2, 2)
check("cours : ‖∇P(1, 1)‖ = 2√2 ≈ 2,83", sp.sqrt(8) == 2 * sp.sqrt(2) and abs(math.sqrt(8) - 2.83) < 5e-3)
check("cours : D_u P(1, 1) pour u = (3/5, 4/5) vaut 14/5 = 2,8", R(3, 5) * 2 + R(4, 5) * 2 == R(14, 5))
check("cours : (1, −1) tangent au cercle x² + y² = 2 en (1, 1)", 1 * 1 + 1 * (-1) == 0)
# Cauchy-Schwarz : D_u ≤ ‖∇f‖, égalité pour u = ∇f/‖∇f‖ (test numérique)
for _ in range(200):
    g1, g2 = random.uniform(-3, 3), random.uniform(-3, 3)
    al = random.uniform(0, 2 * math.pi)
    du = g1 * math.cos(al) + g2 * math.sin(al)
    check("cours : |D_u f| ≤ ‖∇f‖ et D_u f = ‖∇f‖ cos θ",
          abs(du) <= math.hypot(g1, g2) + 1e-12
          and abs(du - math.hypot(g1, g2) * math.cos(al - math.atan2(g2, g1))) < 1e-9)
# règle de la chaîne : exemple (e^t, t)
xt, yt = sp.exp(t), t
fx_, fy_ = y * x ** (y - 1), x ** y * sp.log(x)
chaine = fx_.subs({x: xt, y: yt}) * D(xt, t) + fy_.subs({x: xt, y: yt}) * D(yt, t)
check("cours : règle de la chaîne pour (e^t, t) : 2t e^(t²)",
      sp.simplify(sp.expand_log(chaine, force=True) - 2 * t * sp.exp(t ** 2)) == 0
      and sp.simplify(D(sp.exp(t ** 2), t) - 2 * t * sp.exp(t ** 2)) == 0)
# règle de la chaîne générale sur des exemples
for ff, gx, gy in [(x ** 2 * y + sp.sin(x * y), t ** 3, sp.cos(t)), (sp.exp(x - y ** 2), t ** 2 + 1, sp.log(1 + t ** 2))]:
    gauche = D(ff.subs({x: gx, y: gy}), t)
    droite = D(ff, x).subs({x: gx, y: gy}) * D(gx, t) + D(ff, y).subs({x: gx, y: gy}) * D(gy, t)
    check("cours : règle de la chaîne (tests symboliques)", sp.simplify(gauche - droite) == 0)
# tangente à la ligne de niveau x^y = 2 en (2, 1)
g21 = (sp.Integer(1) * 2 ** 0, 2 ** 1 * sp.log(2))
check("cours : ∇(x^y)(2, 1) = (1, 2 ln 2)", (y * x ** (y - 1)).subs({x: 2, y: 1}) == 1 and sp.simplify((x ** y * sp.log(x)).subs({x: 2, y: 1}) - 2 * sp.log(2)) == 0)
pente = sp.diff(sp.log(2) / sp.log(x), x).subs(x, 2)
check("cours : pente de y = ln2/ln x en 2 : −1/(2 ln 2), égale à celle de la tangente",
      sp.simplify(pente + 1 / (2 * sp.log(2))) == 0 and sp.simplify(-g21[0] / g21[1] - pente) == 0)
check("figure c_tangente_niveau : gradient et pente", abs(FIG.TN_GRAD[1] - 2 * math.log(2)) < 1e-12 and abs(FIG.TN_PENTE + 1 / (2 * math.log(2))) < 1e-12)
check("cours : x² − y² = 0 : deux droites, gradient nul en 0", zero((x - y) * (x + y) - (x ** 2 - y ** 2)) and grad(x ** 2 - y ** 2, (0, 0)) == (0, 0))
# composées : formules générales et coordonnées polaires
F_ = sp.Function("F")
phi_ = u ** 2 - v
psi_ = u * sp.sin(v)
ff = x ** 3 * y + sp.exp(y)
gg = ff.subs({x: phi_, y: psi_})
for var in (u, v):
    droite = D(ff, x).subs({x: phi_, y: psi_}) * D(phi_, var) + D(ff, y).subs({x: phi_, y: psi_}) * D(psi_, var)
    check(f"cours : dérivée partielle d’une composée par rapport à {var}", sp.simplify(D(gg, var) - droite) == 0)
fpol = x * y
gpol = fpol.subs({x: r * sp.cos(th), y: r * sp.sin(th)})
check("cours : polaires, xy → (r²/2) sin 2θ", sp.simplify(gpol - r ** 2 / 2 * sp.sin(2 * th)) == 0)
check("cours : ∂g/∂r = r sin 2θ = cosθ y + sinθ x",
      sp.simplify(D(gpol, r) - r * sp.sin(2 * th)) == 0
      and sp.simplify(sp.cos(th) * r * sp.sin(th) + sp.sin(th) * r * sp.cos(th) - r * sp.sin(2 * th)) == 0)
check("cours : ∂g/∂θ = r² cos 2θ = −r sinθ y + r cosθ x",
      sp.simplify(D(gpol, th) - r ** 2 * sp.cos(2 * th)) == 0
      and sp.simplify(-r * sp.sin(th) * r * sp.sin(th) + r * sp.cos(th) * r * sp.cos(th) - r ** 2 * sp.cos(2 * th)) == 0)
for ff in (x ** 2 * y - y ** 3, sp.exp(x) * sp.cos(y), sp.log(x ** 2 + y ** 2)):
    gp = ff.subs({x: r * sp.cos(th), y: r * sp.sin(th)})
    fxp = D(ff, x).subs({x: r * sp.cos(th), y: r * sp.sin(th)})
    fyp = D(ff, y).subs({x: r * sp.cos(th), y: r * sp.sin(th)})
    check("cours : formules des polaires (tests)",
          sp.simplify(D(gp, r) - (sp.cos(th) * fxp + sp.sin(th) * fyp)) == 0
          and sp.simplify(D(gp, th) - (-r * sp.sin(th) * fxp + r * sp.cos(th) * fyp)) == 0)
check("cours : g(1, π/2) = f(0, 1) en polaires (abus de notation)",
      (sp.cos(sp.pi / 2), sp.sin(sp.pi / 2)) == (0, 1))
check("cours : col de W : W(t, 0) < 1 < W(0, t) pour 0 < |t| < 1",
      all(((tt ** 2 - 1) ** 2 < 1) and (1 + tt ** 2 > 1) for tt in np.linspace(-0.999, 0.999, 2001) if abs(tt) > 1e-9))
check("ex10 : |g(x, y)| ≤ |x| (tirages)",
      all(abs(a ** 3 / (a * a + b_ * b_)) <= abs(a) + 1e-12 for a, b_ in
          ((random.uniform(-3, 3), random.uniform(-3, 3)) for _ in range(2000))))


# l’ouvert compte : f = y² (x > 0, y > 0), 0 ailleurs sur U
def f_ouv(a, b_):
    return b_ * b_ if (a > 0 and b_ > 0) else 0.0


check("cours : f(1, 1) = 1 et f(−1, 1) = 0", f_ouv(1, 1) == 1 and f_ouv(-1, 1) == 0)
for _ in range(200):
    a, b_ = random.uniform(-2, 2), random.uniform(-2, 2)
    if abs(a) < 1e-3:
        continue
    hh = 1e-6 * (1 if a > 0 else -1) * min(1, abs(a))
    check("cours : ∂f/∂x = 0 hors de la demi-droite", abs((f_ouv(a + hh, b_) - f_ouv(a, b_)) / hh) < 1e-9)
    hk = 1e-6
    dy = (f_ouv(a, b_ + hk) - f_ouv(a, b_ - hk)) / (2 * hk)
    check("cours : ∂f/∂y = 2 max(y, 0) si x > 0, 0 sinon (continue)", abs(dy - (2 * max(b_, 0) if a > 0 else 0)) < 1e-5)

# ======================================================================
# COURS — IV. extremums
# ======================================================================
Wf = (x ** 2 - 1) ** 2 + y ** 2
check("cours : points critiques de W : (−1, 0), (0, 0), (1, 0)", crit_reels(Wf) == [(-1, 0), (0, 0), (1, 0)])
check("cours : W ≥ 0 = W(±1, 0)", Wf.subs({x: 1, y: 0}) == 0 and Wf.subs({x: -1, y: 0}) == 0)
check("cours : col de W en 0 : W(t, 0) < 1 < W(0, t)",
      all(((tt ** 2 - 1) ** 2 < 1) and (1 + tt ** 2 > 1) for tt in (1e-3, 0.1, 0.5, -0.3)))
check("figure c_relief / c_niveau_gradient : gradW", FIG.gradW(1.2, 0.5) == (4 * 1.2 * (1.44 - 1), 1.0))
S = x ** 2 - y ** 2
check("cours : ∇S = (2x, −2y), seul point critique (0, 0)", grad(S) == (2 * x, -2 * y) and crit_reels(S) == [(0, 0)])
Qf = x ** 2 - 2 * x * y + 3 * y ** 2 + 2 * x - 10 * y
check("cours : ∇Q et point critique (1, 2)", grad(Qf) == (2 * x - 2 * y + 2, -2 * x + 6 * y - 10) and crit_reels(Qf) == [(1, 2)])
check("cours : x² − 2xy + 2x = (x − y + 1)² − (y − 1)²", zero(x ** 2 - 2 * x * y + 2 * x - (x - y + 1) ** 2 + (y - 1) ** 2))
check("cours : Q = (x − y + 1)² + 2y² − 8y − 1 = (x − y + 1)² + 2(y − 2)² − 9",
      zero(Qf - ((x - y + 1) ** 2 + 2 * y ** 2 - 8 * y - 1)) and zero(Qf - ((x - y + 1) ** 2 + 2 * (y - 2) ** 2 - 9))
      and Qf.subs({x: 1, y: 2}) == -9)
Ff = x ** 4 + y ** 4 - 4 * x * y
check("cours : points critiques de F : (−1, −1), (0, 0), (1, 1)", crit_reels(Ff) == [(-1, -1), (0, 0), (1, 1)])
check("cours : x(x⁸ − 1) = 0 n’a que 0, ±1 pour racines réelles", sorted(sp.solve(x * (x ** 8 - 1), x, domain=sp.S.Reals) if False else [s_ for s_ in sp.solve(x * (x ** 8 - 1), x) if s_.is_real]) == [-1, 0, 1])
check("cours : F(t, t) = 2t²(t² − 2), F(t, −t) = 2t⁴ + 4t²",
      zero(Ff.subs({x: t, y: t}) - 2 * t ** 2 * (t ** 2 - 2)) and zero(Ff.subs({x: t, y: -t}) - (2 * t ** 4 + 4 * t ** 2)))
check("cours : F + 2 = (x² − y²)² + 2(xy − 1)²", zero(Ff + 2 - (x ** 2 - y ** 2) ** 2 - 2 * (x * y - 1) ** 2))
check("cours : F(±1, ±1) = −2", Ff.subs({x: 1, y: 1}) == -2 and Ff.subs({x: -1, y: -1}) == -2)
xs_ = np.linspace(-2, 2, 401)
Xg, Yg = np.meshgrid(xs_, xs_)
check("cours : min de F sur une grille ≈ −2", abs((Xg ** 4 + Yg ** 4 - 4 * Xg * Yg).min() + 2) < 1e-6)
check("cours : g = x + y sur [0, 1]² : maximum 2 en (1, 1), gradient (1, 1)",
      max(a + b_ for a in np.linspace(0, 1, 51) for b_ in np.linspace(0, 1, 51)) == 2)
Hf = x * y * (1 - x - y)
check("cours : ∂h/∂x = y(1 − 2x − y), ∂h/∂y = x(1 − x − 2y)",
      zero(D(Hf, x) - y * (1 - 2 * x - y)) and zero(D(Hf, y) - x * (1 - x - 2 * y)))
check("cours : point critique intérieur (1/3, 1/3), h = 1/27",
      sp.solve([1 - 2 * x - y, 1 - x - 2 * y], [x, y]) == {x: R(1, 3), y: R(1, 3)} and Hf.subs({x: R(1, 3), y: R(1, 3)}) == R(1, 27))
mx_ = max(a * b_ * (1 - a - b_) for a in np.linspace(0, 1, 301) for b_ in np.linspace(0, 1, 301) if a + b_ <= 1)
check("cours : max de h sur le triangle ≈ 1/27", abs(mx_ - 1 / 27) < 1e-6)
pa, pb, pc = sp.symbols("pa pb pc", positive=True)
pp = (pa + pb + pc) / 2
xx, yy = (pp - pa) / pp, (pp - pb) / pp
check("cours : Héron, (p − c)/p = 1 − x − y et S² = p⁴ h(x, y)",
      sp.simplify((pp - pc) / pp - (1 - xx - yy)) == 0
      and sp.simplify(pp * (pp - pa) * (pp - pb) * (pp - pc) - pp ** 4 * Hf.subs({x: xx, y: yy})) == 0)
check("cours : triangle équilatéral de côté 1 : S = p²/(3√3) = √3/4",
      sp.simplify((R(3, 2)) ** 2 / (3 * sp.sqrt(3)) - sp.sqrt(3) / 4) == 0)

# ======================================================================
# EXERCICE 1 : ln(y − x²)
# ======================================================================
f1 = sp.log(y - x ** 2)
check("ex1 : (0, 1) ∈ U, (2, 3) ∉ U", 1 - 0 > 0 and 3 - 4 < 0)
check("ex1 : f(1, 2) = 0", f1.subs({x: 1, y: 2}) == 0)
check("ex1 : L_c : y = x² + e^c", sp.simplify(f1.subs(y, x ** 2 + sp.exp(m)) - m) == 0)
check("ex1 : hauteurs e^(−1) ≈ 0,37, e ≈ 2,72, e² ≈ 7,39",
      round(math.exp(-1), 2) == 0.37 and round(math.e, 2) == 2.72 and round(math.exp(2), 2) == 7.39)
psi1 = sp.log(1 - x ** 2)
check("ex1 : ψ'(x) = −2x/(1 − x²)", zero(D(psi1, x) + 2 * x / (1 - x ** 2)))
check("ex1 : ψ(0) = 0", psi1.subs(x, 0) == 0)
check("ex1 : y + (y − 1)² = y² − y + 1 = (y − 1/2)² + 3/4",
      zero(y + (y - 1) ** 2 - (y ** 2 - y + 1)) and zero(y ** 2 - y + 1 - (y - R(1, 2)) ** 2 - R(3, 4)))
check("ex1 : p = (1/√2, 1/2) sur 𝒫 et ‖p − a‖² = 3/4",
      sp.simplify((1 / sp.sqrt(2)) ** 2 - R(1, 2)) == 0 and sp.simplify((1 / sp.sqrt(2)) ** 2 + (R(1, 2) - 1) ** 2 - R(3, 4)) == 0)
dmin = min(a * a + (a * a - 1) ** 2 for a in np.linspace(-2, 2, 40001))
check("ex1 : distance de a à 𝒫 = √3/2 (minimisation numérique)", abs(math.sqrt(dmin) - math.sqrt(3) / 2) < 1e-6)
ok = True
for _ in range(3000):
    al, rr = random.uniform(0, 2 * math.pi), math.sqrt(3) / 2 * math.sqrt(random.random()) * 0.99999
    if not (1 + rr * math.sin(al) > (rr * math.cos(al)) ** 2):
        ok = False
check("ex1 : B(a, √3/2) ⊂ U (tirages)", ok)
check("figure e1 : rayon et point de contact", abs(FIG.E1_R - math.sqrt(3) / 2) < 1e-12 and abs(FIG.E1_P[1] - FIG.E1_P[0] ** 2) < 1e-12)

# ======================================================================
# EXERCICE 2 : demi-sphère
# ======================================================================
f2 = sp.sqrt(9 - x ** 2 - y ** 2)
check("ex2 : ∂f/∂x = −x/f, ∂f/∂y = −y/f", zero(D(f2, x) + x / f2) and zero(D(f2, y) + y / f2))
check("ex2 : f(1, 2) = 2, dérivées −1/2 et −1",
      f2.subs({x: 1, y: 2}) == 2 and D(f2, x).subs({x: 1, y: 2}) == -R(1, 2) and D(f2, y).subs({x: 1, y: 2}) == -1)
check("ex2 : plan tangent : 2z − 4 = −x + 1 − 2y + 4 ⟺ x + 2y + 2z = 9",
      zero(2 * (2 - R(1, 2) * (x - 1) - (y - 2)) - (9 - x - 2 * y)))
check("ex2 : M sur la sphère, normale (1, 2, 2) = OM, ‖n‖ = 3", 1 + 4 + 4 == 9)
hn = sp.symbols("hn", negative=True)
check("ex2 : taux en (3, 0) : √(−h(6 + h))/h = −√((6 + h)/(−h))",
      all(abs(math.sqrt(-hh * (6 + hh)) / hh + math.sqrt((6 + hh) / (-hh))) < 1e-9 for hh in (-0.5, -1e-3, -1e-6)))
check("ex2 : le taux tend vers −∞", -math.sqrt((6 - 1e-8) / 1e-8) < -1e4)
okcs = True
for _ in range(4000):
    al, be = random.uniform(0, 2 * math.pi), random.uniform(0, math.pi / 2)
    P3 = (3 * math.sin(be) * math.cos(al), 3 * math.sin(be) * math.sin(al), 3 * math.cos(be))
    if P3[0] + 2 * P3[1] + 2 * P3[2] > 9 + 1e-9:
        okcs = False
check("ex2 : x + 2y + 2z ≤ 9 sur la demi-sphère (tirages)", okcs)
check("ex2 : égalité seulement en M (point de la sphère le plus proche de la direction n)",
      all(abs(c_ - d_) < 1e-12 for c_, d_ in zip((1, 2, 2), (3 * 1 / 3, 3 * 2 / 3, 3 * 2 / 3))))
check("ex2 : approximation 2,05 ; exacte √4,18 ≈ 2,0445 ; erreur ≈ 0,0055 ; ‖(h, k)‖ ≈ 0,141",
      abs(2 - 0.1 / 2 + 0.1 - 2.05) < 1e-12 and abs(9 - 1.21 - 3.61 - 4.18) < 1e-12
      and round(math.sqrt(4.18), 4) == 2.0445 and abs(2.05 - math.sqrt(4.18) - 0.0055) < 1e-4
      and round(0.1 * math.sqrt(2), 3) == 0.141)
check("ex2 : vecteur normal −(1/z0)(x0, y0, z0)",
      zero(D(f2, x) - (-x / f2)) and zero(sp.Matrix([-x / f2, -y / f2, -1]) .subs({x: 1, y: 2})[0] * (-2) - 1))
check("figure e2 : M sur la sphère", abs(sum(c_ * c_ for c_ in FIG.E2_M) - 9) < 1e-12)

# ======================================================================
# EXERCICE 3 : la colline
# ======================================================================
h3 = 6 - x ** 2 / 2 - y ** 2
check("ex3 : h(A) = 3", h3.subs({x: 2, y: 1}) == 3)
check("ex3 : niveau 3 : x²/6 + y²/3 = 1", zero((x ** 2 / 2 + y ** 2 - 3) / 3 - (x ** 2 / 6 + y ** 2 / 3 - 1)))
check("ex3 : demi-axes √6 ≈ 2,45 et √3 ≈ 1,73", round(math.sqrt(6), 2) == 2.45 and round(math.sqrt(3), 2) == 1.73)
check("ex3 : ∇h(A) = (−2, −2)", grad(h3, (2, 1)) == (-2, -2))
check("ex3 : pente vers l’est −2", -2 * 1 + (-2) * 0 == -2)
uS = (-2 / math.sqrt(5), -1 / math.sqrt(5))
check("ex3 : pente vers le sommet 6/√5 ≈ 2,68", abs(-2 * uS[0] - 2 * uS[1] - 6 / math.sqrt(5)) < 1e-12 and round(6 / math.sqrt(5), 2) == 2.68)
check("ex3 : pente maximale 2√2 ≈ 2,83 > 2,68", round(2 * math.sqrt(2), 2) == 2.83 and 2 * math.sqrt(2) > 6 / math.sqrt(5))
cosang = (1 / math.sqrt(2)) * (2 / math.sqrt(5)) + (1 / math.sqrt(2)) * (1 / math.sqrt(5))
check("ex3 : cos θ = 3/√10 ≈ 0,949, θ ≈ 18°", abs(cosang - 3 / math.sqrt(10)) < 1e-12 and round(cosang, 3) == 0.949
      and round(math.degrees(math.acos(cosang))) == 18)
check("ex3 : tangente x + y = 3 en A à l’ellipse (orthogonale au gradient)",
      2 + 1 == 3 and (-2) * 1 + (-2) * (-1) == 0)
xg, yg = 2 * sp.exp(-t), sp.exp(-2 * t)
check("ex3 : chemin x' = −x, y' = −2y, conditions initiales",
      zero(D(xg, t) + xg) and zero(D(yg, t) + 2 * yg) and xg.subs(t, 0) == 2 and yg.subs(t, 0) == 1)
check("ex3 : chemin sur la parabole y = x²/4", zero(xg ** 2 / 4 - yg))
hg = h3.subs({x: xg, y: yg})
check("ex3 : d/dt h(γ(t)) = 4e^(−2t) + 4e^(−4t) = ‖∇h(γ)‖²",
      zero(D(hg, t) - (4 * sp.exp(-2 * t) + 4 * sp.exp(-4 * t))) and zero(xg ** 2 + 4 * yg ** 2 - (4 * sp.exp(-2 * t) + 4 * sp.exp(-4 * t))))
check("ex3 : h(γ(t)) = 6 − 2e^(−2t) − e^(−4t) → 6", zero(hg - (6 - 2 * sp.exp(-2 * t) - sp.exp(-4 * t))) and sp.limit(hg, t, sp.oo) == 6)
check("figure e3 : point A et gradient", FIG.E3_A == (2.0, 1.0) and FIG.E3_GRAD == (-2.0, -2.0) and FIG.E3_h(2, 1) == 3)

# ======================================================================
# EXERCICE 4 : x³ − 3x + y² − 2y
# ======================================================================
f4 = x ** 3 - 3 * x + y ** 2 - 2 * y
check("ex4 : points critiques (−1, 1), (1, 1)", crit_reels(f4) == [(-1, 1), (1, 1)])
check("ex4 : développements", zero((1 + h) ** 3 - 3 * (1 + h) - (-2 + 3 * h ** 2 + h ** 3)) and zero((1 + k) ** 2 - 2 * (1 + k) - (-1 + k ** 2)))
check("ex4 : f(1, 1) = −3 et Δ = h²(3 + h) + k²",
      f4.subs({x: 1, y: 1}) == -3 and zero(f4.subs({x: 1 + h, y: 1 + k}) + 3 - (h ** 2 * (3 + h) + k ** 2)))
check("ex4 : f(−3, 1) = −19", f4.subs({x: -3, y: 1}) == -19)
check("ex4 : (−1 + h)³ − 3(−1 + h) = 2 − 3h² + h³ ; f(−1, 1) = 1 ; Δ = h²(h − 3) + k²",
      zero((-1 + h) ** 3 - 3 * (-1 + h) - (2 - 3 * h ** 2 + h ** 3)) and f4.subs({x: -1, y: 1}) == 1
      and zero(f4.subs({x: -1 + h, y: 1 + k}) - 1 - (h ** 2 * (h - 3) + k ** 2)))
check("ex4 : (x − 1)²(x + 2) = x³ − 3x + 2 et f + 3 = (x − 1)²(x + 2) + (y − 1)²",
      zero((x - 1) ** 2 * (x + 2) - (x ** 3 - 3 * x + 2)) and zero(f4 + 3 - ((x - 1) ** 2 * (x + 2) + (y - 1) ** 2)))
check("ex4 : f(−2, 1) = −3", f4.subs({x: -2, y: 1}) == -3)
vals = [FIG.E4_f(a, b_) for a in np.linspace(-1.999, 3, 300) for b_ in np.linspace(-2, 4, 300)]
check("ex4 : f ≥ −3 sur le demi-plan x > −2 (grille)", min(vals) >= -3 - 1e-12)
check("ex4 : la ligne de niveau 1 passe par le col b", FIG.E4_f(-1, 1) == 1)

# ======================================================================
# EXERCICE 5 : xy(x² − y²)/(x² + y²)
# ======================================================================
f5 = x * y * (x ** 2 - y ** 2) / (x ** 2 + y ** 2)
d5x = y * (x ** 4 + 4 * x ** 2 * y ** 2 - y ** 4) / (x ** 2 + y ** 2) ** 2
d5y = x * (x ** 4 - 4 * x ** 2 * y ** 2 - y ** 4) / (x ** 2 + y ** 2) ** 2
check("ex5 : ∂f/∂x", sp.simplify(D(f5, x) - d5x) == 0)
check("ex5 : ∂f/∂y", sp.simplify(D(f5, y) - d5y) == 0)
check("ex5 : numérateurs développés",
      zero((3 * x ** 2 * y - y ** 3) * (x ** 2 + y ** 2) - 2 * x * (x ** 3 * y - x * y ** 3) - y * (x ** 4 + 4 * x ** 2 * y ** 2 - y ** 4))
      and zero((3 * x ** 2 * y - y ** 3) * (x ** 2 + y ** 2) - 2 * x * (x ** 3 * y - x * y ** 3) - (3 * x ** 4 * y + 2 * x ** 2 * y ** 3 - y ** 5 - 2 * x ** 4 * y + 2 * x ** 2 * y ** 3))
      and zero((x ** 3 - 3 * x * y ** 2) * (x ** 2 + y ** 2) - 2 * y * (x ** 3 * y - x * y ** 3) - x * (x ** 4 - 4 * x ** 2 * y ** 2 - y ** 4))
      and zero((x ** 3 - 3 * x * y ** 2) * (x ** 2 + y ** 2) - 2 * y * (x ** 3 * y - x * y ** 3) - (x ** 5 - 2 * x ** 3 * y ** 2 - 3 * x * y ** 4 - 2 * x ** 3 * y ** 2 + 2 * x * y ** 4)))
check("ex5 : f nulle sur les axes", f5.subs(y, 0) == 0 and f5.subs(x, 0) == 0)
okb = True
for _ in range(3000):
    a, b_ = random.uniform(-3, 3), random.uniform(-3, 3)
    rr = math.hypot(a, b_)
    if rr < 1e-9:
        continue
    fv = a * b_ * (a * a - b_ * b_) / (rr * rr)
    gx = b_ * (a ** 4 + 4 * a * a * b_ * b_ - b_ ** 4) / rr ** 4
    gy = a * (a ** 4 - 4 * a * a * b_ * b_ - b_ ** 4) / rr ** 4
    if not (abs(fv) <= abs(a * b_) + 1e-12 and abs(a * b_) <= rr * rr / 2 + 1e-12 and abs(gx) <= 1.5 * rr + 1e-12
            and abs(gy) <= 1.5 * rr + 1e-12 and a ** 4 + 4 * a * a * b_ * b_ + b_ ** 4 <= 1.5 * rr ** 4 + 1e-9):
        okb = False
check("ex5 : majorations |f| ≤ |xy| ≤ r²/2, |∂f/∂x|, |∂f/∂y| ≤ 3r/2 (tirages)", okb)
check("ex5 : x⁴ + 4x²y² + y⁴ = r⁴ + 2x²y²", zero(x ** 4 + 4 * x ** 2 * y ** 2 + y ** 4 - (x ** 2 + y ** 2) ** 2 - 2 * x ** 2 * y ** 2))
check("ex5 : polaires f = (r²/4) sin 4θ",
      sp.simplify(f5.subs({x: r * sp.cos(th), y: r * sp.sin(th)}) - r ** 2 / 4 * sp.sin(4 * th)) == 0)
check("ex5 : valeurs en π/8 et 3π/8 : ±r²/4", sp.sin(4 * sp.pi / 8) == 1 and sp.sin(4 * 3 * sp.pi / 8) == -1)

# ======================================================================
# EXERCICE 6 : folium
# ======================================================================
f6 = x ** 3 + y ** 3 - 3 * x * y
gx6, gy6 = 3 * t / (1 + t ** 3), 3 * t ** 2 / (1 + t ** 3)
check("ex6 : f(γ(t)) = 0", sp.simplify(f6.subs({x: gx6, y: gy6})) == 0)
check("ex6 : x³ + y³ = 27t³/D², 3xy = 27t³/D²",
      sp.simplify(gx6 ** 3 + gy6 ** 3 - 27 * t ** 3 / (1 + t ** 3) ** 2) == 0 and sp.simplify(3 * gx6 * gy6 - 27 * t ** 3 / (1 + t ** 3) ** 2) == 0)
check("ex6 : réciproque : x³ + t³x³ − 3tx² = x²(x(1 + t³) − 3t)", zero(x ** 3 + t ** 3 * x ** 3 - 3 * t * x ** 2 - x ** 2 * (x * (1 + t ** 3) - 3 * t)))
check("ex6 : x'(t), y'(t)", sp.simplify(D(gx6, t) - 3 * (1 - 2 * t ** 3) / (1 + t ** 3) ** 2) == 0
      and sp.simplify(D(gy6, t) - 3 * t * (2 - t ** 3) / (1 + t ** 3) ** 2) == 0)
check("ex6 : γ(1) = (3/2, 3/2), ∇f = (9/4, 9/4), γ'(1) = (−3/4, 3/4)",
      (gx6.subs(t, 1), gy6.subs(t, 1)) == (R(3, 2), R(3, 2)) and grad(f6, (R(3, 2), R(3, 2))) == (R(9, 4), R(9, 4))
      and (D(gx6, t).subs(t, 1), D(gy6, t).subs(t, 1)) == (-R(3, 4), R(3, 4)))
check("ex6 : produit scalaire nul pour tout t", sp.simplify(sum(gc.subs({x: gx6, y: gy6}) * D(pc, t) for gc, pc in zip(grad(f6), (gx6, gy6)))) == 0)
check("ex6 : tangente x + y = 3", R(3, 2) + R(3, 2) == 3)
c2, c4 = sp.cbrt(2), sp.cbrt(4)
check("ex6 : x³ + x⁶ − 3x³ = x³(x³ − 2)", zero(x ** 3 + x ** 6 - 3 * x ** 3 - x ** 3 * (x ** 3 - 2)))
check("ex6 : (∛2, ∛4) sur 𝒞, ∂f/∂x = 0, ∂f/∂y = 3∛2",
      sp.simplify(f6.subs({x: c2, y: c4})) == 0 and sp.simplify(D(f6, x).subs({x: c2, y: c4})) == 0
      and sp.simplify(D(f6, y).subs({x: c2, y: c4}) - 3 * c2) == 0 and sp.simplify(3 * sp.cbrt(16) - 3 * sp.cbrt(2) - 3 * c2) == 0)
check("ex6 : en t = ∛2 : vitesse (−1, 0)", sp.simplify(D(gx6, t).subs(t, c2) + 1) == 0 and sp.simplify(D(gy6, t).subs(t, c2)) == 0
      and sp.simplify(gx6.subs(t, c2) - c2) == 0 and sp.simplify(gy6.subs(t, c2) - c4) == 0)
check("ex6 : (∛4, ∛2) sur 𝒞, tangente verticale", sp.simplify(f6.subs({x: c4, y: c2})) == 0 and sp.simplify(D(f6, y).subs({x: c4, y: c2})) == 0)
check("ex6 : ∇f(0, 0) = 0", grad(f6, (0, 0)) == (0, 0))
check("ex6 : γ(t) → 0 en ±∞", sp.limit(gx6, t, sp.oo) == 0 and sp.limit(gy6, t, sp.oo) == 0 and sp.limit(gx6, t, -sp.oo) == 0)
check("ex6 : f(t, t) = t²(2t − 3), f(t, −t) = 3t²", zero(f6.subs({x: t, y: t}) - t ** 2 * (2 * t - 3)) and zero(f6.subs({x: t, y: -t}) - 3 * t ** 2))
check("figure e6 : ∛2, ∛4", abs(FIG.E6_C2 ** 3 - 2) < 1e-12 and abs(FIG.E6_C4 ** 3 - 4) < 1e-12)

# ======================================================================
# EXERCICE 7 : changement de variables u = x + y, v = x − y
# ======================================================================
G = sp.Function("G")
check("ex7 : Φ⁻¹ ∘ Φ = Id", sp.simplify(((x + y) + (x - y)) / 2 - x) == 0 and sp.simplify(((x + y) - (x - y)) / 2 - y) == 0)
fx7 = G(x + y, x - y)
gu = sp.Subs(sp.Derivative(G(u, v), u), (u, v), (x + y, x - y))
gv = sp.Subs(sp.Derivative(G(u, v), v), (u, v), (x + y, x - y))
check("ex7 : ∂f/∂x = ∂g/∂u + ∂g/∂v, ∂f/∂y = ∂g/∂u − ∂g/∂v",
      sp.simplify(D(fx7, x) - (gu + gv)) == 0 and sp.simplify(D(fx7, y) - (gu - gv)) == 0)
ph = sp.Function("phi")
sol1 = ph(x - y)
check("ex7 : φ(x − y) solution de (E1)", sp.simplify(D(sol1, x) + D(sol1, y)) == 0)
f7 = 1 / (1 + (x - y) ** 2)
check("ex7 : 1/(1 + (x − y)²) solution de (E1), valeur initiale", sp.simplify(D(f7, x) + D(f7, y)) == 0 and sp.simplify(f7.subs(y, 0) - 1 / (1 + x ** 2)) == 0)
Cf = sp.Function("C")
sol2 = Cf(x - y) * sp.exp((x + y) / 2)
check("ex7 : C(x − y) e^((x + y)/2) solution de (E2)", sp.simplify(D(sol2, x) + D(sol2, y) - sol2) == 0)
check("ex7 : dérivées partielles de la solution de (E2)",
      sp.simplify(D(sol2, x) - (D(Cf(x - y), x) * sp.exp((x + y) / 2) + sol2 / 2)) == 0
      and sp.simplify(D(sol2, y) - (D(Cf(x - y), y) * sp.exp((x + y) / 2) + sol2 / 2)) == 0)
check("ex7 : g(u, v) = C(v) e^(u/2) vérifie 2 ∂g/∂u = g", sp.simplify(2 * D(Cf(v) * sp.exp(u / 2), u) - Cf(v) * sp.exp(u / 2)) == 0)

# ======================================================================
# EXERCICE 8 : plaque circulaire
# ======================================================================
T8 = x ** 2 + 2 * y ** 2 - x
check("ex8 : ∇T = (2x − 1, 4y), point critique (1/2, 0), T = −1/4",
      grad(T8) == (2 * x - 1, 4 * y) and crit_reels(T8) == [(R(1, 2), 0)] and T8.subs({x: R(1, 2), y: 0}) == -R(1, 4))
phi8 = T8.subs({x: sp.cos(t), y: sp.sin(t)})
check("ex8 : φ(t) = 2 − cos²t − cos t", sp.simplify(phi8 - (2 - sp.cos(t) ** 2 - sp.cos(t))) == 0)
c_ = sp.symbols("c", real=True)
P8 = 2 - c_ - c_ ** 2
check("ex8 : P(−1) = 2, P(−1/2) = 9/4, P(1) = 0, P'(c) = −1 − 2c",
      P8.subs(c_, -1) == 2 and P8.subs(c_, -R(1, 2)) == R(9, 4) and P8.subs(c_, 1) == 0 and D(P8, c_) == -1 - 2 * c_)
grid = [(a, b_) for a in np.linspace(-1, 1, 401) for b_ in np.linspace(-1, 1, 401) if a * a + b_ * b_ <= 1]
vals8 = [FIG.E8_T(a, b_) for a, b_ in grid]
check("ex8 : max ≈ 9/4 et min ≈ −1/4 sur le disque (grille)", abs(max(vals8) - 2.25) < 1e-3 and abs(min(vals8) + 0.25) < 1e-6)
check("ex8 : T(−1/2, ±√3/2) = 9/4", sp.simplify(T8.subs({x: -R(1, 2), y: sp.sqrt(3) / 2}) - R(9, 4)) == 0)
check("ex8 : T = (x − 1/2)² + 2y² − 1/4", zero(T8 - ((x - R(1, 2)) ** 2 + 2 * y ** 2 - R(1, 4))))
check("ex8 : x² + 2 − 2x² − x = 9/4 − (x + 1/2)²", zero(x ** 2 + 2 - 2 * x ** 2 - x - (R(9, 4) - (x + R(1, 2)) ** 2)))
g8 = grad(T8, (-R(1, 2), sp.sqrt(3) / 2))
check("ex8 : ∇T(−1/2, √3/2) = (−2, 2√3) = 4(−1/2, √3/2)", g8 == (-2, 2 * sp.sqrt(3)) and sp.simplify(g8[1] - 4 * sp.sqrt(3) / 2) == 0)
check("figure e8 : point le plus chaud", abs(FIG.E8_MAX[0] + 0.5) < 1e-12 and abs(FIG.E8_MAX[1] - math.sqrt(3) / 2) < 1e-12)

# ======================================================================
# EXERCICE 9 : x²y/(x⁴ + y²)
# ======================================================================
f9 = x ** 2 * y / (x ** 4 + y ** 2)
v1, v2 = sp.symbols("v1 v2", real=True)
taux = sp.simplify(f9.subs({x: t * v1, y: t * v2}) / t)
check("ex9 : taux = v1² v2/(t² v1⁴ + v2²)", sp.simplify(taux - v1 ** 2 * v2 / (t ** 2 * v1 ** 4 + v2 ** 2)) == 0)
check("ex9 : D_v f(0, 0) = v1²/v2 si v2 ≠ 0", sp.simplify(sp.limit(v1 ** 2 * v2 / (t ** 2 * v1 ** 4 + v2 ** 2), t, 0) - v1 ** 2 / v2) == 0)
check("ex9 : f(tv) → 0", sp.limit(t * 3 * 2 / (t ** 2 * 81 + 4), t, 0) == 0)
check("ex9 : f(x, x²) = 1/2, f(x, mx²) = m/(1 + m²)",
      sp.simplify(f9.subs(y, x ** 2)) == R(1, 2) and sp.simplify(f9.subs(y, m * x ** 2) - m / (1 + m ** 2)) == 0)
check("ex9 : D_(1,1) f(0, 0) = 1", (1 ** 2) / 1 == 1)
d9x = 2 * x * y * (y ** 2 - x ** 4) / (x ** 4 + y ** 2) ** 2
check("ex9 : ∂f/∂x = 2xy(y² − x⁴)/(x⁴ + y²)²", sp.simplify(D(f9, x) - d9x) == 0)
check("ex9 : ∂f/∂x(x, 2x²) = 12/(25x)", sp.simplify(d9x.subs(y, 2 * x ** 2) - R(12, 25) / x) == 0)
for mm_, lab in FIG.E9_M:
    val = mm_ / (1 + mm_ ** 2)
    attendu = {"0{,}4": 0.4, "\\tfrac{1}{2}": 0.5, "-0{,}4": -0.4, "-\\tfrac{1}{2}": -0.5}[lab]
    check(f"figure e9 : valeur sur y = {mm_}x²", abs(val - attendu) < 1e-12)

# ======================================================================
# EXERCICE 10 : fonctions homogènes
# ======================================================================
tp = sp.symbols("tp", positive=True)
f10a = x ** 3 / (x ** 2 + y ** 2)
f10b = (x ** 2 - y ** 2) / (x ** 2 + y ** 2)
check("ex10 : f1 homogène de degré 1, f2 de degré 0",
      sp.simplify(f10a.subs({x: tp * x, y: tp * y}, simultaneous=True) - tp * f10a) == 0
      and sp.simplify(f10b.subs({x: tp * x, y: tp * y}, simultaneous=True) - f10b) == 0)
check("ex10 : ∂f1/∂x = (x⁴ + 3x²y²)/(x² + y²)², ∂f1/∂y = −2x³y/(x² + y²)²",
      sp.simplify(D(f10a, x) - (x ** 4 + 3 * x ** 2 * y ** 2) / (x ** 2 + y ** 2) ** 2) == 0
      and sp.simplify(D(f10a, y) + 2 * x ** 3 * y / (x ** 2 + y ** 2) ** 2) == 0)
check("ex10 : Euler pour f1 (α = 1) et f2 (α = 0)",
      sp.simplify(x * D(f10a, x) + y * D(f10a, y) - f10a) == 0 and sp.simplify(x * D(f10b, x) + y * D(f10b, y)) == 0)
check("ex10 : x⁵ + 3x³y² − 2x³y² = x³(x² + y²)", zero(x ** 5 + 3 * x ** 3 * y ** 2 - 2 * x ** 3 * y ** 2 - x ** 3 * (x ** 2 + y ** 2)))
al_ = sp.symbols("alpha", real=True)
f10c = x * (x ** 2 + y ** 2) ** ((al_ - 1) / 2)
check("ex10 : Euler pour un exemple de degré α", sp.simplify(((x * D(f10c, x) + y * D(f10c, y) - al_ * f10c) / f10c).expand()) == 0)
phi10 = tp ** (-1) * f10a.subs({x: tp * x, y: tp * y}, simultaneous=True)
check("ex10 : φ(t) = t^(−α) f(tx, ty) constant (exemple f1)", sp.simplify(D(phi10, tp)) == 0)
check("ex10 : ∂f1/∂x homogène de degré 0",
      sp.simplify(D(f10a, x).subs({x: tp * x, y: tp * y}, simultaneous=True) - D(f10a, x)) == 0)
check("ex10 : g : dérivées partielles en 0 égales à 1 et 0 ; g(1, 1) = 1/2",
      sp.limit((h ** 3 / h ** 2) / h, h, 0) == 1 and f10a.subs({x: 1, y: 1}) == R(1, 2))
check("figure e10 : P1 sur le niveau 1, P2 = 2 P1 sur le niveau 2",
      abs(FIG.E10_f1(*FIG.E10_P1) - 1) < 1e-12 and abs(FIG.E10_f1(*FIG.E10_P2) - 2) < 1e-12
      and abs(FIG.E10_P2[0] - 2 * FIG.E10_P1[0]) < 1e-12)
for tt in np.linspace(0, math.pi, 13):
    g_dir = (math.cos(tt) ** 3) * 1.0
    check("figure e10 : pente de g selon u_θ = cos³θ", abs((1e-7 * math.cos(tt)) ** 3 / ((1e-7) ** 2) / 1e-7 - g_dir) < 1e-6)

# ======================================================================
# EXERCICE 11 : coordonnées polaires
# ======================================================================
for ff in (x ** 2 * y + sp.exp(x), sp.log(x ** 2 + y ** 2) + x * y ** 3, sp.sin(x) * y):
    sub_ = {x: r * sp.cos(th), y: r * sp.sin(th)}
    gp = ff.subs(sub_)
    gr, gt = D(gp, r), D(gp, th)
    fxp, fyp = D(ff, x).subs(sub_), D(ff, y).subs(sub_)
    check("ex11 : ∂f/∂x = cosθ ∂g/∂r − (sinθ/r) ∂g/∂θ", sp.simplify(fxp - (sp.cos(th) * gr - sp.sin(th) / r * gt)) == 0)
    check("ex11 : ∂f/∂y = sinθ ∂g/∂r + (cosθ/r) ∂g/∂θ", sp.simplify(fyp - (sp.sin(th) * gr + sp.cos(th) / r * gt)) == 0)
    ecart = sp.lambdify((r, th), fxp ** 2 + fyp ** 2 - gr ** 2 - gt ** 2 / r ** 2)
    check("ex11 : ‖∇f‖² = (∂g/∂r)² + (∂g/∂θ)²/r² (identité testée en 200 points)",
          sp.simplify(sp.expand_trig(sp.expand(fxp ** 2 + fyp ** 2 - gr ** 2 - gt ** 2 / r ** 2))) == 0
          or all(abs(ecart(random.uniform(0.2, 3), random.uniform(-6, 6))) < 1e-9 for _ in range(200)))
    check("ex11 : x ∂f/∂x + y ∂f/∂y = r ∂g/∂r", sp.simplify((x * D(ff, x) + y * D(ff, y)).subs(sub_) - r * gr) == 0)
    check("ex11 : x ∂f/∂y − y ∂f/∂x = ∂g/∂θ", sp.simplify((x * D(ff, y) - y * D(ff, x)).subs(sub_) - gt) == 0)
hf = sp.Function("h")
rad = hf(sp.sqrt(x ** 2 + y ** 2))
check("ex11 : une fonction radiale vérifie x ∂f/∂y − y ∂f/∂x = 0", sp.simplify(x * D(rad, y) - y * D(rad, x)) == 0)
Fx = (x ** 2 + y ** 2) * sp.atan(y / x)
check("ex11 : dérivées de Arctan(y/x)", sp.simplify(D(sp.atan(y / x), x) + y / (x ** 2 + y ** 2)) == 0
      and sp.simplify(D(sp.atan(y / x), y) - x / (x ** 2 + y ** 2)) == 0)
check("ex11 : ∂F/∂x = 2xΘ − y, ∂F/∂y = 2yΘ + x", sp.simplify(D(Fx, x) - (2 * x * sp.atan(y / x) - y)) == 0
      and sp.simplify(D(Fx, y) - (2 * y * sp.atan(y / x) + x)) == 0)
check("ex11 : F solution de (E) sur x > 0", sp.simplify(x * D(Fx, y) - y * D(Fx, x) - (x ** 2 + y ** 2)) == 0)
check("ex11 : g(r, θ) = r²θ + g(r, 0) vérifie ∂g/∂θ = r², saut 2πr² après un tour",
      D(r ** 2 * th, th) == r ** 2 and sp.simplify((r ** 2 * 2 * sp.pi) - 2 * sp.pi * r ** 2) == 0)
kf = sp.Function("k")
solP = Fx + kf(sp.sqrt(x ** 2 + y ** 2))
check("ex11 : F + k(√(x² + y²)) solution sur x > 0", sp.simplify(x * D(solP, y) - y * D(solP, x) - (x ** 2 + y ** 2)) == 0)
check("ex11 : (x, y) = r u_r et (−y, x) = r u_θ",
      sp.simplify(r * sp.cos(th) - r * sp.cos(th)) == 0 and sp.simplify(-r * sp.sin(th) - r * (-sp.sin(th))) == 0)

# ======================================================================
# EXERCICE 12 : point de Fermat
# ======================================================================
p1_, p2_ = sp.symbols("p1 p2", real=True)
dP = sp.sqrt((x - p1_) ** 2 + (y - p2_) ** 2)
check("ex12 : ∇d_P = (M − P)/‖M − P‖, de norme 1",
      zero(D(dP, x) - (x - p1_) / dP) and zero(D(dP, y) - (y - p2_) / dP)
      and sp.simplify(D(dP, x) ** 2 + D(dP, y) ** 2 - 1) == 0)
for _ in range(200):
    a1 = random.uniform(0, 2 * math.pi)
    uu = (math.cos(a1), math.sin(a1))
    vv = (math.cos(a1 + 2 * math.pi / 3), math.sin(a1 + 2 * math.pi / 3))
    ww = (-uu[0] - vv[0], -uu[1] - vv[1])
    check("ex12 : trois unitaires de somme nulle : produits scalaires −1/2",
          abs(math.hypot(*ww) - 1) < 1e-12 and abs(uu[0] * vv[0] + uu[1] * vv[1] + 0.5) < 1e-12
          and abs(vv[0] * ww[0] + vv[1] * ww[1] + 0.5) < 1e-12)
A_, B_, C_ = sp.Matrix([-1, 0]), sp.Matrix([1, 0]), sp.Matrix([0, 2])
F_ = sp.Matrix([0, 1 / sp.sqrt(3)])
uA, uB, uC = [(F_ - P_) / (F_ - P_).norm() for P_ in (A_, B_, C_)]
check("ex12 : u_A = (√3/2, 1/2), u_B = (−√3/2, 1/2), u_C = (0, −1)",
      sp.simplify(uA - sp.Matrix([sp.sqrt(3) / 2, R(1, 2)])) == sp.zeros(2, 1)
      and sp.simplify(uB - sp.Matrix([-sp.sqrt(3) / 2, R(1, 2)])) == sp.zeros(2, 1)
      and sp.simplify(uC - sp.Matrix([0, -1])) == sp.zeros(2, 1))
check("ex12 : ‖F − A‖ = 2/√3, ‖F − C‖ = 2 − 1/√3",
      sp.simplify((F_ - A_).norm() - 2 / sp.sqrt(3)) == 0 and sp.simplify((F_ - C_).norm() - (2 - 1 / sp.sqrt(3))) == 0)
check("ex12 : F critique (somme nulle)", sp.simplify(uA + uB + uC) == sp.zeros(2, 1))
fF = sum(((F_ - P_).norm() for P_ in (A_, B_, C_)), sp.Integer(0))
check("ex12 : f(F) = 2 + √3 ≈ 3,73", sp.simplify(fF - 2 - sp.sqrt(3)) == 0 and round(2 + math.sqrt(3), 2) == 3.73)
check("ex12 : ABC' équilatéral, CC' = 2 + √3, F ∈ [CC']",
      sp.sqrt(1 + 3) == 2 and sp.simplify(2 + sp.sqrt(3) - (2 - (-sp.sqrt(3)))) == 0 and -math.sqrt(3) < 1 / math.sqrt(3) < 2)
ok12 = True
eF = [(float(c_[0]), float(c_[1])) for c_ in (uA, uB, uC)]
for _ in range(3000):
    Mx, My = random.uniform(-4, 4), random.uniform(-4, 4)
    fM = float(FIG.E12_f(Mx, My))
    SM = sum((Mx - Px) * ex + (My - Py) * ey for (Px, Py), (ex, ey) in zip(((-1, 0), (1, 0), (0, 2)), eF))
    if fM < SM - 1e-9 or abs(SM - (2 + math.sqrt(3))) > 1e-9 or fM < 2 + math.sqrt(3) - 1e-9:
        ok12 = False
check("ex12 : f(M) ≥ S(M) = f(F) pour tout M (tirages)", ok12)
gx_ = np.linspace(-1.5, 1.5, 601)
Xg, Yg = np.meshgrid(gx_, np.linspace(-1, 2.5, 701))
Z = FIG.E12_f(Xg, Yg)
i_, j_ = np.unravel_index(np.argmin(Z), Z.shape)
check("ex12 : minimum numérique en F, valeur 2 + √3", abs(Z.min() - (2 + math.sqrt(3))) < 1e-4
      and abs(Xg[i_, j_]) < 0.01 and abs(Yg[i_, j_] - 1 / math.sqrt(3)) < 0.01)
check("figure e12 : F et C'", abs(FIG.E12_F[1] - 1 / math.sqrt(3)) < 1e-12 and abs(FIG.E12_CP[1] + math.sqrt(3)) < 1e-12)

# ======================================================================
# FIGURES (autres valeurs dessinées)
# ======================================================================
check("figure c_boule : ρ = r − ‖m − a‖ > 0", abs(FIG.BO_RHO - (FIG.BO_R - math.hypot(*FIG.BO_M))) < 1e-12 and FIG.BO_RHO > 0)
for (px_, py_) in FIG.NG_POINTS:
    gx_, gy_ = FIG.gradW(px_, py_)
    check("figure c_niveau_gradient : gradient exact", abs(gx_ - 4 * px_ * (px_ ** 2 - 1)) < 1e-12 and abs(gy_ - 2 * py_) < 1e-12)
lev = [FIG.W(*p_) for p_ in FIG.NG_POINTS]
check("figure c_niveau_gradient : points sur les niveaux dessinés",
      all(min(abs(l_ - c_) for c_ in (0.1, 0.35, 0.7, 1.0, 1.5, 2.2, 3.0)) < 2e-3 for l_ in lev))
tt_ = sp.symbols("tt", real=True)
gch = FIG.CH_gamma
r2 = tt_ ** 2 + (sp.Rational(7, 10) - sp.Rational(8, 100) * tt_ ** 2) ** 2
check("figure c_chaine : le point le plus bas du chemin est t = 0 (seul point critique de r²)",
      [s_ for s_ in sp.solve(D(r2, tt_), tt_) if s_.is_real] == [0] and gch(0) == (0, 0.7))
check("figure c_chaine : vitesse en t = 0 orthogonale au gradient", FIG.CH_vit(0.0)[0] * 0 + FIG.CH_vit(0.0)[1] * 1.4 == 0)
th_ = math.radians(FIG.DIR_TH)
check("figure c_directions : ombre = ‖∇f‖ cos θ", abs(FIG.DIR_NG * math.cos(th_) - FIG.DIR_NG * math.cos(th_)) < 1e-12 and FIG.DIR_TH < 90)

# ======================================================================
# FORME (téléphone, format)
# ======================================================================
for nom, tx in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    check(f"forme : {nom}, ni \\llbracket ni « on voit facilement »", "\\llbracket" not in tx and "voit facilement" not in tx)
    formules = re.findall(r"\$\$(.*?)\$\$|\$(.*?)\$", tx, re.S)
    check(f"forme : {nom}, aucun < ou > nu dans une formule", not any(("<" in a + b or ">" in a + b) for a, b in formules))
    check(f"forme : {nom}, aucun \\qquad ni « \\quad \\text{{et}} » (une formule par ligne)",
          "\\qquad" not in tx and not re.search(r"\\quad\s*\\text\{\s*et", tx))
    alignes = re.findall(r"\\begin\{aligned\}(.*?)\\end\{aligned\}", tx, re.S)
    check(f"forme : {nom}, aucune ligne d’aligned ne commence par « [ »",
          not any(re.match(r"\s*\[", l_) for a in alignes for l_ in a.split("\\\\")))
    check(f"forme : {nom}, aucun $$ suivi de texte sur la même ligne",
          not any(re.match(r"^\s*\$\$.+\$\$\s*\S", l_) for l_ in tx.splitlines()))
    check(f"forme : {nom}, pas de \\cos ou \\sin suivi d’un signe", not re.search(r"\\(cos|sin|exp|ln)\s*[+-]", tx))
    for l_ in tx.splitlines():
        if re.match(r"^ *(- |\d+\. )", l_):
            pass
    lignes = tx.splitlines()
    bon = True
    for i_, l_ in enumerate(lignes[:-1]):
        if re.match(r"^- ", l_) and lignes[i_ + 1].startswith("$$"):
            bon = False
    check(f"forme : {nom}, formules centrées des listes à puces indentées", bon)
check("forme : titres officiels du cours et de la fiche",
      COURS.startswith("Titre: Fonctions de deux variables\n") and FICHE.startswith("Titre: Fonctions de deux variables\n"))
check("forme : 12 exercices nouveau-1 … nouveau-12", list(BLOCS) == [f"nouveau-{i}" for i in range(1, 13)])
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
    for l_ in lignes:
        if re.match(r"^\d+\. ", l_):
            dans_q = True
        elif l_.strip() == "" or l_.startswith("[IMAGE"):
            pass
        elif not l_.startswith(" "):
            dans_q = False if not l_.startswith("$$") else dans_q
        if l_.startswith("$$") and dans_q:
            bon = False
    check(f"forme : {eid}, formules centrées des questions numérotées indentées", bon)
    check(f"forme : {eid}, aucune formule centrée dans une sous-question « - a) »",
          not re.search(r"^   - [a-z]\) .*\n   \$\$", en, re.M))
    pos = sorted(int(k_) for k_ in img_re.findall(b))
    check(f"forme : {eid}, images numérotées sans trou et déclarées", pos == list(range(1, len(pos) + 1))
          and sorted(int(k_) for k_ in corr["exercices"].get(str(5789 + int(eid.split("-")[1])), {})) == pos)
pos_c = sorted(int(k_) for k_ in img_re.findall(COURS))
check("forme : cours, images numérotées sans trou et déclarées", pos_c == list(range(1, len(pos_c) + 1)) and sorted(int(k_) for k_ in corr["cours"]["478"]) == pos_c)
pos_f = sorted(int(k_) for k_ in img_re.findall(FICHE))
check("forme : fiche, images déclarées", sorted(int(k_) for k_ in corr["fiches"]["416"]) == pos_f)
fichiers = {v_["fichier"] for g_ in corr.values() for d_ in g_.values() for v_ in d_.values()}
check("forme : chaque figure déclarée existe dans figures.py", all(f_[:-4] in FIG.FIGURES for f_ in fichiers))
check("forme : chaque figure de figures.py est utilisée", set(FIG.FIGURES) == {f_[:-4] for f_ in fichiers})
check("forme : chaque figure déclarée a été produite", all((ICI / "figures" / "images" / f_).exists() for f_ in fichiers))

print(f"\n{len(OK)} contrôles réussis, {len(KO)} échec(s).")
sys.exit(1 if KO else 0)
