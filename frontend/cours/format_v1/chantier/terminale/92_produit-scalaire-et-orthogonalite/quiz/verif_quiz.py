# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Orthogonalité et distances dans l'espace » (notion 92) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
"""
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
M = sp.Matrix
R = sp.Rational


def vec(*c):
    return M([sp.nsimplify(v) for v in c])


def colin(u, v):
    return u.cross(v) == M([0, 0, 0])


V.titre("structure")
V.structure()

CUBE = {k: vec(*v) for k, v in {"A": (0, 0, 0), "B": (1, 0, 0), "C": (1, 1, 0), "D": (0, 1, 0),
                                  "E": (0, 0, 1), "F": (1, 0, 1), "G": (1, 1, 1), "H": (0, 1, 1)}.items()}
V.ok(all(vec(*v) == CUBE[k] for k, v in V.FIGM.CUBE.items()), "figures : cube d'arête 1, mêmes sommets que l'énoncé")

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — u.v")
V.ok(vec(2, -1, 3).dot(vec(1, 4, 2)) == 4, "u.v = 4")
V.saisies(Q["a1"], 4)

V.titre("a2 — norme")
V.cle(Q["a2"], [vec(2, -1, 2).norm() == c for c in (3, 9, sp.sqrt(5), 5)])

V.titre("a3 — (AE) et (BC)")
AE, BC = CUBE["E"] - CUBE["A"], CUBE["C"] - CUBE["B"]
orth = AE.dot(BC) == 0
s, t = sp.symbols("s t")
secantes = len(sp.solve(list(CUBE["A"] + s * AE - (CUBE["B"] + t * BC)), [s, t], dict=True)) > 0
V.ok(orth and not secantes and not colin(AE, BC), "orthogonales, non sécantes, non parallèles")
V.cle(Q["a3"], [orth and not secantes, orth and secantes, colin(AE, BC), not orth and not colin(AE, BC)])
V.ok("otGreen" not in FIG["a3_enonce"], "énoncé a3 sans réponse")

V.titre("a4 — (DF) orthogonale à (BEG)")
DF, BE, BG = CUBE["F"] - CUBE["D"], CUBE["E"] - CUBE["B"], CUBE["G"] - CUBE["B"]
V.ok(DF.dot(BE) == 0 and DF.dot(BG) == 0 and not colin(BE, BG), "DF.BE = DF.BG = 0, BE et BG non colinéaires")
V.vf(Q["a4"], True)
K = vec(*POINTS["a4"]["K"])
V.ok(colin(K - CUBE["D"], DF) and (K - CUBE["B"]).dot(DF) == 0, "figure a4 : K sur (DF) et dans le plan (BEG)")
V.ok(K == vec(R(2, 3), R(1, 3), R(2, 3)), "K(2/3 ; 1/3 ; 2/3)")

V.titre("a5 — angle BAC")
A5, B5, C5 = vec(1, 0, 0), vec(2, 1, 0), vec(1, 1, 1)
p = (B5 - A5).dot(C5 - A5)
cosv = p / ((B5 - A5).norm() * (C5 - A5).norm())
V.cle(Q["a5"], [p == 1, cosv == R(1, 2), sp.acos(cosv) == sp.pi / 3, p == 0, (B5 - A5).norm() == 2])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — vecteur normal")
V.cle(Q["b1"], [True, False, False, False])
V.ok(colin(vec(3, -1, 2), vec(3, -1, 2)) and not colin(vec(3, -1, -5), vec(3, -1, 2)), "seul (3 ; -1 ; 2) est colinéaire aux coefficients")

V.titre("b2 — d")
d = sp.symbols("d")
V.ok(sp.solve(2 * 1 + (-2) - 3 + d, d) == [3], "d = 3")
V.saisies(Q["b2"], 3)

V.titre("b3 — positions relatives")
n = vec(1, 2, -1)
V.ok(colin(vec(2, 4, -2), n) and R(3, 2) != -1, "plan 1 : normaux colinéaires, plans distincts (parallèles)")
V.ok(vec(1, -1, -1).dot(n) == 0, "plan 2 : normaux orthogonaux (perpendiculaires)")
V.ok(colin(vec(1, 2, -1), n), "droite 1 : u colinéaire à n (orthogonale)")
V.ok(vec(1, 0, 1).dot(n) == 0, "droite 2 : u.n = 0 (parallèle)")
V.ok([x.split("à")[0].strip() for x in Q["b3"]["droite"]] == ["plan parallèle", "plan perpendiculaire", "droite orthogonale", "droite parallèle"], "associations dans l'ordre")

V.titre("b4 — plan (ABC), A(1;0;0), B(0;2;0), C(0;0;3)")
Ab, Bb, Cb = vec(1, 0, 0), vec(0, 2, 0), vec(0, 0, 3)
nb = vec(6, 3, 2)
V.ok(nb.dot(Bb - Ab) == 0 and nb.dot(Cb - Ab) == 0 and not colin(Bb - Ab, Cb - Ab), "n(6 ; 3 ; 2) normal")
V.ok(all(nb.dot(P) - 6 == 0 for P in (Ab, Bb, Cb)), "6x + 3y + 2z - 6 = 0 contient A, B, C")
V.ok(V.FIGM.TA == {"O": (0, 0, 0), "A": (1, 0, 0), "B": (0, 2, 0), "C": (0, 0, 3)}, "figure b4 : mêmes points que l'énoncé")

V.titre("b5 — plan médiateur")
Am, Bm = vec(1, 2, 0), vec(3, 0, 4)
I = (Am + Bm) / 2
nm = vec(1, -1, 2)
eq = lambda P: nm.dot(P) - 5
V.ok(I == vec(2, 1, 2) and colin(Bm - Am, nm) and eq(I) == 0, "I(2 ; 1 ; 2), n colinéaire à AB, I vérifie x - y + 2z - 5 = 0")
x_, y_, z_ = sp.symbols("x y z")
Pm = vec(x_, y_, z_)
V.ok(sp.expand((Pm - Am).dot(Pm - Am) - (Pm - Bm).dot(Pm - Bm)) == sp.expand(4 * (x_ - y_ + 2 * z_ - 5)), "MA² - MB² = 4(x - y + 2z - 5)")
O = vec(0, 0, 0)
V.cle(Q["b5"], [eq(I) == 0, colin(Bm - Am, nm), True, Am.dot(Am) == Bm.dot(Bm), eq(Am) == 0])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — projeté sur z = 0")
V.vf(Q["c1"], vec(3, -1, 0) - vec(3, -1, 5) == vec(0, 0, -5))

V.titre("c2 — distance de M(2;1;4) à x + y + z - 1 = 0")
nc = vec(1, 1, 1)
tt = sp.solve(nc.dot(vec(2, 1, 4) + t * nc) - 1, t)[0]
Hc = vec(2, 1, 4) + tt * nc
V.ok(tt == -2 and Hc == vec(0, -1, 2), "t = -2, H(0 ; -1 ; 2)")
dist = (Hc - vec(2, 1, 4)).norm()
V.ok(dist == 2 * sp.sqrt(3) and dist == abs(nc.dot(vec(2, 1, 4)) - 1) / nc.norm(), "distance 2√3 (et formule |ax+by+cz+d|/‖n‖)")
V.saisies(Q["c2"], 2 * sp.sqrt(3))
V.ok(r"2\sqrt{3}" in FIG["c2_corrige"], "figure c2 : distance affichée 2√3")

V.titre("c3 — projeté sur une droite")
Hd = vec(1, 0, 0) + t * vec(1, 1, 0)
td = sp.solve((Hd - vec(3, 3, 2)).dot(vec(1, 1, 0)), t)[0]
V.ok(td == R(5, 2) and Hd.subs(t, td) == vec(R(7, 2), R(5, 2), 0), "t = 5/2, H(7/2 ; 5/2 ; 0)")
V.ok((Hd.subs(t, td) - vec(3, 3, 2)).norm() == 3 * sp.sqrt(2) / 2, "MH = 3√2/2 (explication)")

V.titre("c4 — volume OABC")
Vol = R(1, 3) * R(1, 2) * 3 * 3 * 6
V.ok(Vol == 9 and abs(vec(3, 0, 0).cross(vec(0, 3, 0)).dot(vec(0, 0, 6))) / 6 == 9, "V = 9 (et produit mixte / 6)")
V.saisies(Q["c4"], 9)
V.ok(V.FIGM.TC == {"O": (0, 0, 0), "A": (3, 0, 0), "B": (0, 3, 0), "C": (0, 0, 6)}, "figure c4 : mêmes points que l'énoncé")

V.titre("c5 — vrai ou faux")
V.cle(Q["c5"], [secantes, True, False, True, False])

# ---------------------------------------------------------------- épreuve de synthèse (quiz 4)
V.titre("épreuve — A(3;0;0), B(0;6;0), C(0;0;3), n(2;1;2)")
A, B, C = vec(3, 0, 0), vec(0, 6, 0), vec(0, 0, 3)
ne = vec(2, 1, 2)
V.ok(ne.dot(B - A) == 0 and ne.dot(C - A) == 0, "n.AB = n.AC = 0")
V.saisies(Q["x1"], 0)
plan = lambda P: ne.dot(P) - 6
V.ok(all(plan(P) == 0 for P in (A, B, C)), "2x + y + 2z - 6 = 0 contient A, B, C")
autres = [lambda P: ne.dot(P), lambda P: P[0] + 2 * P[1] + P[2] - 3, lambda P: 3 * P[0] + 6 * P[1] + 3 * P[2] - 6]
V.cle(Q["x2"], [True] + [all(f(P) == 0 for P in (A, B, C)) for f in autres])
V.vf(Q["x3"], plan(vec(1, 2, 1)) == 0)
te = sp.solve(plan(t * ne), t)[0]
He = te * ne
V.ok(te == R(2, 3) and He == vec(R(4, 3), R(2, 3), R(4, 3)), "t = 2/3, H(4/3 ; 2/3 ; 4/3)")
V.ok(vec(*POINTS["ex"]["H"]) == He and all(vec(*POINTS["ex"][k]) == P for k, P in (("A", A), ("B", B), ("C", C))), "figure : mêmes points que l'énoncé, H exact")
V.ok(plan(ne) != 0, "H(2 ; 1 ; 2) n'est pas dans le plan (erreur fréquente)")
OH = He.norm()
V.ok(OH == 2, "OH = 2")
V.saisies(Q["x5"], 2)
Ve = R(1, 3) * R(1, 2) * 3 * 6 * 3
V.ok(Ve == 9, "V = 9")
V.saisies(Q["x6"], 9)
aire = 3 * Ve / OH
V.ok(aire == R(27, 2) and aire == (B - A).cross(C - A).norm() / 2, "aire ABC = 27/2 (contrôle par le produit vectoriel)")
V.saisies(Q["x7"], R(27, 2))
V.cle(Q["x8"], [He.dot(B - A) == 0, True, A.norm() == OH, (B - A).dot(C - A) == 0])
V.ok("otGreen" not in FIG["ex_contexte"] and "H$" not in FIG["ex_contexte"], "figure du contexte : sans H")
# figure de l'épreuve : aucune coïncidence de perspective entre [OH] et une arête
uy = POINTS["ex_vue"]
proj = lambda P: (float(P[0] + uy[0] * P[1]), float(uy[1] * P[1] + P[2]))
import math
ang = lambda P: math.degrees(math.atan2(proj(P)[1], proj(P)[0]))
V.ok(min(abs(ang(He) - ang(P)) for P in (A, B, C)) > 10, f"[OH] à plus de 10° des arêtes issues de O sur la figure ({min(abs(ang(He) - ang(P)) for P in (A, B, C)):.1f}°)")

V.fin()
