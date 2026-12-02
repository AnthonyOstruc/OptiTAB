# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Représentations paramétriques et équations cartésiennes » (notion 93).

    python verif_quiz.py
"""
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x as X_SAISIE  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
M, R = sp.Matrix, sp.Rational
t, s, k = sp.symbols("t s k")


def vec(*c):
    return M([sp.nsimplify(v) for v in c])


def colin(u, v):
    return u.cross(v) == M([0, 0, 0])


def droite(P, u, par=t):
    return vec(*P) + par * vec(*u)


def sur(Pt, D, par=t):
    """Le point Pt est-il sur la droite D(par) ? (même paramètre pour les trois coordonnées)"""
    sol = sp.solve(list(D - vec(*Pt)), par, dict=True)
    return len(sol) > 0


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — représentation de d")
d = droite((2, -1, 0), (1, 3, -2))
cands = [M([2 + t, -1 + 3 * t, -2 * t]), M([1 + 2 * t, 3 - t, -2]), M([2 + t, -1 + 3 * t, t]), M([2 * t, -t, 0])]
V.cle(Q["a1"], [c == d for c in cands])

V.titre("a2 — B(4;5;-4) sur d")
V.vf(Q["a2"], sur((4, 5, -4), d))
V.ok(d.subs(t, 2) == vec(4, 5, -4), "paramètre 2")

V.titre("a3 — d ∩ (x + y + z = 7)")
ta = sp.solve(sum(d) - 7, t)[0]
V.ok(ta == 3 and d.subs(t, ta) == vec(5, 8, -6), "t = 3, I(5 ; 8 ; -6)")
V.saisies(Q["a3"], 5)

V.titre("a4 — plans parallèles à d")
u = vec(1, 3, -2)
normaux = [vec(1, 1, 2), vec(3, -1, 0), vec(1, 3, -2), vec(0, 0, 1), vec(2, -2, -2)]
V.cle(Q["a4"], [u.dot(n) == 0 for n in normaux])
V.ok(u.dot(vec(1, 3, -2)) == 14, "u.n = 14 pour x + 3y - 2z = 1 (explication)")

V.titre("a5 — intersection avec x + y + z = 10")
d5 = droite((1, 0, 3), (1, 2, -1))
V.ok(vec(1, 2, -1).dot(vec(1, 1, 1)) == 2, "u.n = 2")
t5 = sp.solve(sum(d5) - 10, t)[0]
V.ok(t5 == 3 and d5.subs(t, t5) == vec(4, 6, 0), "t = 3, I(4 ; 6 ; 0)")

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — (AB) et (CG) dans le cube")
A, B, C, G = vec(0, 0, 0), vec(1, 0, 0), vec(1, 1, 0), vec(1, 1, 1)
AB, CG = B - A, G - C
inter = sp.solve(list(A + t * AB - (C + s * CG)), [t, s], dict=True)
coplan = (C - A).dot(AB.cross(CG)) == 0
V.ok(not colin(AB, CG) and not inter and not coplan, "ni parallèles ni sécantes : produit mixte non nul (non coplanaires)")
V.cle(Q["b1"], [not coplan, colin(AB, CG), bool(inter), False])
V.ok("otGreen" not in FIG["b1_enonce"], "énoncé b1 sans réponse")

V.titre("b2 — plans parallèles")
n1, n2 = vec(1, 2, -1), vec(-2, -4, 2)
V.ok(colin(n1, n2) and R(-2, 1) * 1 != 5, "normaux colinéaires, plans distincts")
V.vf(Q["b2"], colin(n1, n2))

V.titre("b3 — d1 et d2 sécantes")
d1, d2 = droite((1, 0, 2), (1, 1, 1)), droite((0, 3, 1), (1, -1, 1), s)
sol = sp.solve(list(d1 - d2), [t, s], dict=True)
V.ok(sol == [{t: 1, s: 2}] and d1.subs(t, 1) == vec(2, 1, 3), "t = 1, s = 2, point (2 ; 1 ; 3)")
V.ok(not colin(vec(1, 1, 1), vec(1, -1, 1)), "vecteurs non colinéaires")

V.titre("b4 — intersection de deux plans")
x_, y_, z_ = sp.symbols("x y z")
sol = sp.solve([x_ + y_ + z_ - 4, x_ - y_], [y_, z_], dict=True)[0]
V.ok(sp.simplify(sol[z_] - (4 - 2 * x_)) == 0 and sp.simplify(sol[y_] - x_) == 0, "y = x et z = 4 - 2x")
V.saisies(Q["b4"], 4 - 2 * X_SAISIE)

V.titre("b5 — vrai ou faux")
V.cle(Q["b5"], [True, not (not coplan), not colin(vec(1, 1, 1), vec(1, -1, 2)), False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — segment, demi-droite")
V.ok(Q["c1"]["droite"] == [r"la droite $(PQ)$", r"le segment $[PQ]$", r"la demi-droite $[PQ)$", r"le milieu de $[PQ]$"], "associations dans l'ordre")

V.titre("c2 — distance de O à 2x - y + 2z - 18 = 0")
n = vec(2, -1, 2)
kk = sp.solve(n.dot(k * n) - 18, k)[0]
H = kk * n
V.ok(kk == 2 and H == vec(4, -2, 4) and H.norm() == 6, "k = 2, H(4 ; -2 ; 4), OH = 6")
V.saisies(Q["c2"], 6)

V.titre("c3 — même droite")
d3 = M([2 - t, 1 + 2 * t, 3 * t])
u3 = vec(-1, 2, 3)
cands = [(vec(1, 3, 3), vec(1, -2, -3)), (vec(2, 1, 0), vec(1, 2, 3)), (vec(2, 1, 1), vec(-2, 4, 6)), (vec(2, 1, 3), vec(-1, 2, 3))]
meme = [colin(w, u3) and sur(list(P), d3) for P, w in cands]
V.cle(Q["c3"], meme)

V.titre("c4 — plan 2x + z - 2 = 0 et arête [EF]")
E_, F_ = vec(0, 0, 1), vec(1, 0, 1)
tc = sp.solve(sp.Matrix([2, 0, 1]).dot(E_ + t * (F_ - E_)) - 2, t)[0]
V.ok(tc == R(1, 2), "t = 1/2 ∈ [0 ; 1] : milieu de [EF]")
V.cle(Q["c4"], [tc == R(1, 2), tc == 0, tc == 1, not (0 <= tc <= 1)])
plan = lambda P: 2 * P[0] + P[2] - 2
V.ok(all(plan(vec(*POINTS["c4"][nm])) == 0 for nm in ("I", "J", "B", "C")), "figure c4 : B, C, I, J dans le plan (section rectangle)")
V.ok(vec(*POINTS["c4"]["J"]) == vec(R(1, 2), 1, 1), "J milieu de [HG]")

V.titre("c5 — projeté de M(0;9;0) sur d")
d5 = droite((0, 0, 0), (1, 2, 2))
tt = sp.solve((d5 - vec(0, 9, 0)).dot(vec(1, 2, 2)), t)[0]
H5 = d5.subs(t, tt)
V.ok(tt == 2 and H5 == vec(2, 4, 4) and (H5 - vec(0, 9, 0)).norm() == 3 * sp.sqrt(5), "t = 2, H(2 ; 4 ; 4), MH = 3√5")
V.cle(Q["c5"], [H5 == vec(2, 4, 4), True, (H5 - vec(0, 9, 0)).norm() == 3 * sp.sqrt(5), colin(H5 - vec(0, 9, 0), vec(1, 2, 2))])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — cube, (HB) et (ACF)")
Hh, Bb, Cc, Ff, Dd, Gg, Ee = vec(0, 1, 1), vec(1, 0, 0), vec(1, 1, 0), vec(1, 0, 1), vec(0, 1, 0), vec(1, 1, 1), vec(0, 0, 1)
dHB = Hh + t * (Bb - Hh)
cands = [M([t, 1 - t, 1 - t]), M([t, 1 + t, 1 + t]), M([1 - t, t, 1 - t]), M([t, t, t])]
V.cle(Q["x1"], [c == dHB for c in cands])
nA = vec(1, -1, -1)
pl = lambda P: nA.dot(P)
V.ok(not colin(Cc, Ff) and all(pl(P) == 0 for P in (vec(0, 0, 0), Cc, Ff)), "x - y - z = 0 contient A, C, F (non alignés)")
V.vf(Q["x2"], True)
tk = sp.solve(pl(dHB), t)[0]
V.ok(tk == R(2, 3), "t = 2/3")
V.saisies(Q["x3"], R(2, 3))
K = dHB.subs(t, tk)
V.ok(K == vec(R(2, 3), R(1, 3), R(1, 3)) and K == vec(*POINTS["ex"]["K"]), "K(2/3 ; 1/3 ; 1/3), comme sur la figure")
V.cle(Q["x4"], [K == c for c in (vec(R(2, 3), R(1, 3), R(1, 3)), vec(R(1, 3), R(1, 3), R(1, 3)), vec(R(1, 3), R(2, 3), R(2, 3)), vec(R(2, 3), R(2, 3), R(1, 3)))])
V.vf(Q["x5"], colin(Bb - Hh, nA))
V.ok((K - Hh).norm() == 2 * sp.sqrt(3) / 3 and abs(pl(Hh)) / nA.norm() == 2 * sp.sqrt(3) / 3, "HK = 2√3/3 (et formule)")
V.saisies(Q["x6"], 2 * sp.sqrt(3) / 3)
DG = Gg - Dd
V.cle(Q["x7"], [DG.dot(nA) == 0 and pl(Dd) != 0, DG.dot(nA) == 0 and pl(Dd) == 0, DG.dot(nA) != 0, colin(DG, nA)])
centre = (vec(0, 0, 0) + Cc + Ff) / 3
tEH = sp.solve(pl(Ee + t * (Hh - Ee)), t)[0]
V.cle(Q["x8"], [centre == K, Cc.norm() == (Ff - Cc).norm() == Ff.norm() == sp.sqrt(2),
                abs(pl(Bb)) / nA.norm() == sp.sqrt(3) / 3, 0 <= tEH <= 1])
V.ok("otGreen" not in FIG["ex_contexte"] and "K$" not in FIG["ex_contexte"], "figure du contexte : sans K")

V.fin()
