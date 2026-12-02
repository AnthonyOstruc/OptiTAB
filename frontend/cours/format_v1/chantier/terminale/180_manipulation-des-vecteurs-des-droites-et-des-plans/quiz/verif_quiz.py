# -*- coding: utf-8 -*-
"""Vérifications sympy du quiz « Manipulation des vecteurs, des droites et des plans » (notion 180).

Calculs exacts (Rational), sections du cube recalculées arête par arête, pointillés des côtés de section
contrôlés face par face, coïncidences de perspective contrôlées par le calcul.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
R = sp.Rational
vec = lambda *c: sp.Matrix([sp.nsimplify(v) for v in c])
colin = lambda u, v: u.cross(v) == sp.zeros(3, 1)
det = lambda u, v, w: sp.Matrix.hstack(u, v, w).det()

# cube d'arête 1, repère (A ; AB, AD, AE)
S = {k: vec(*c) for k, c in zip("ABCDEFGH", [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)])}
A, B, Cc, D, E, F, G, H = (S[k] for k in "ABCDEFGH")
ARETES = ["AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE", "AE", "BF", "CG", "DH"]
# faces vues dans la perspective du cube (fuite vers la droite et vers le haut) : avant y = 0, dessus z = 1, droite x = 1
FACES = {"avant": (1, 0), "arrière": (1, 1), "dessous": (2, 0), "dessus": (2, 1), "gauche": (0, 0), "droite": (0, 1)}
VUES = {"avant", "dessus", "droite"}


def section(n, d):
    """Sommets de la section du cube par le plan n·X = d (intersection avec les 12 arêtes)."""
    pts = []
    for a in ARETES:
        P, Q2 = S[a[0]], S[a[1]]
        fp, fq = n.dot(P) - d, n.dot(Q2) - d
        if fp == 0:
            pts.append(P)
        if fq == 0:
            pts.append(Q2)
        if fp * fq < 0:
            pts.append(P + (Q2 - P) * fp / (fp - fq))
    uniq = []
    for p in pts:
        if all(p != u for u in uniq):
            uniq.append(p)
    return uniq


def face(P, Q2):
    """Face du cube qui contient le segment [PQ] (None si intérieur)."""
    for nom, (i, v) in FACES.items():
        if P[i] == v and Q2[i] == v:
            return nom
    return None


def styles(fig):
    return re.findall(r"\\draw\[(eRepC|eRep|eDroiteVC|eDroiteV|eDroiteC|eDroite)\b", fig)


def plan(P1, P2, P3):
    n = (P2 - P1).cross(P3 - P1)
    return n, n.dot(P1)


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — Chasles")
s = (F - E) + (G - F) + (Cc - G)
V.cle(Q["a1"], [s == Cc - E, s == G - E, s == E - Cc, s == Cc - A])
uy = POINTS["a1_vue"]
proj = lambda P: (float(P[0] + uy[0] * P[1]), float(uy[1] * P[1] + P[2]))
pe, pc = proj(E), proj(Cc)
dx, dy = pc[0] - pe[0], pc[1] - pe[1]
dmin = min(abs(dx * (proj(S[k])[1] - pe[1]) - dy * (proj(S[k])[0] - pe[0])) / math.hypot(dx, dy) * 3.6 for k in "ABDFGH")
ang = lambda P, Q2: math.degrees(math.atan2(proj(Q2)[1] - proj(P)[1], proj(Q2)[0] - proj(P)[0]))
amin = min(abs((ang(E, Cc) - ang(P1, P2) + 90) % 180 - 90) for P1, P2 in ((E, F), (F, G), (G, Cc)))
V.ok(dmin > 1.2, f"figure a1 : [EC] passe à {dmin:.2f} cm au moins de chaque autre sommet (pas de coïncidence)")
V.ok(amin > 20, f"figure a1 : [EC] fait au moins {amin:.0f}° avec [EF], [FG], [GC] sur le dessin")

V.titre("a2 — vecteurs égaux")
V.vf(Q["a2"], H - E == Cc - B)

V.titre("a3 — w = a u + b v")
a, b, z = sp.symbols("a b z")
u, v, w = vec(1, 2, 0), vec(0, 1, 1), vec(2, 5, 1)
sol = sp.solve(list(a * u + b * v - w), [a, b], dict=True)
V.ok(sol == [{a: 2, b: 1}], f"système compatible : {sol}")
V.saisies(Q["a3"], 1)

V.titre("a4 — non coplanaires")
u, v, w = vec(1, 0, 2), vec(0, 1, 1), vec(1, 2, 5)
V.ok(det(u, v, w) != 0, f"déterminant = {det(u, v, w)} ≠ 0")
V.ok(sp.solve(list(a * u + b * v - w), [a, b], dict=True) == [], "aucun couple (a ; b)")
V.ok((1 * u + 2 * v)[2] == 4, "a = 1, b = 2 donnent la cote 4 (et non 5)")

V.titre("a5 — plans et coplanarité")
u, v = vec(1, 2, 0), vec(0, 1, 1)
V.cle(Q["a5"], [True, det(u, v, 3 * u - 2 * v) == 0, False, det(F - E, H - E, G - E) == 0, det(F - E, H - E, A - E) == 0])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — milieu")
M = (vec(1, 4, -2) + vec(3, 0, 4)) / 2
V.ok(M == vec(2, 2, 1), "milieu (2 ; 2 ; 1)")
V.saisies(Q["b1"], M[2])

V.titre("b2 — alignement")
Pa, Pb, Pc = vec(1, 0, 2), vec(2, 1, 1), vec(4, 3, -1)
al = colin(Pb - Pa, Pc - Pa)
V.cle(Q["b2"], [al, not al, Pa == Pb == Pc, False])

V.titre("b3 — coordonnées")
P, Qp = vec(1, 2, 3), vec(2, 0, 5)
vals = [Qp - P, (P + Qp) / 2, 2 * (Qp - P), P - Qp]


def fmt(t):
    c = []
    for x in t:
        s_ = str(x) if x.q == 1 else str(float(x)).replace(".", "{,}")
        c.append(s_)
    return "$(" + r"\,;".join(c) + ")$"


V.ok([fmt(t) for t in vals] == Q["b3"]["droite"], f"droite = {[fmt(t) for t in vals]}")

V.titre("b4 — (EF) et (CG)")
s_, t_ = sp.symbols("s t")
inter = sp.solve(list(E + s_ * (F - E) - Cc - t_ * (G - Cc)), [s_, t_], dict=True)
nc = det(F - E, G - Cc, Cc - E) != 0
V.ok(inter == [] and nc and not colin(F - E, G - Cc), "aucun point commun, non parallèles : non coplanaires")
V.cle(Q["b4"], [nc, colin(F - E, G - Cc), inter != [], False])
V.ok("otGreen" not in FIG["b4_enonce"] and "eDroiteO" in FIG["b4_enonce"], "énoncé b4 : droites en orange, sans vert")

V.titre("b5 — positions relatives")
V.ok(colin(B - A, vec(1, 0, 0)) and (B - A)[2] == 0 and (D - A)[2] == 0 and not colin(B - A, D - A),
     "contre-exemple : (AB) et (AD) parallèles au plan (EFG) et sécantes en A")
V.cle(Q["b5"], [False, True, True, True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — faces parallèles")
V.vf(Q["c1"], True)

V.titre("c2 — section (IJE)")
I2, J2 = vec(*POINTS["c2"]["I"]), vec(*POINTS["c2"]["J"])
V.ok(I2 == (A + B) / 2 and J2 == (A + D) / 2, "figure c2 : I milieu de [AB], J milieu de [AD]")
n, d = plan(I2, J2, E)
sec = section(n, d)
V.ok(len(sec) == 3 and all(any(p == q for q in sec) for p in (I2, J2, E)), f"section = {len(sec)} sommets : I, J, E")
V.cle(Q["c2"], [len(sec) == 3, False, False, len(sec) == 6])
attendu = ["eRep" if face(P1, P2) in VUES else "eRepC" for P1, P2 in ((E, I2), (I2, J2), (J2, E))]
V.ok(styles(FIG["c2_corrige"]) == attendu, f"c2 : côtés {attendu} (cachés en pointillés)")

V.titre("c3 — D dans (ABC)")
Pa, Pb, Pc = vec(0, 0, 0), vec(1, 2, 0), vec(0, 1, 1)
sol = sp.solve(list(a * (Pb - Pa) + b * (Pc - Pa) - (vec(2, 5, 0) + vec(0, 0, z) - Pa)), [a, b, z], dict=True)
V.ok(sol == [{a: 2, b: 1, z: 1}], f"a = 2, b = 1, z = 1 ({sol})")
V.saisies(Q["c3"], 1)

V.titre("c5 — vrai ou faux")
hexa = section(vec(1, 1, 1), R(3, 2))
V.ok(len(hexa) == 6, "plan x + y + z = 3/2 (médiateur de [AG]) : section hexagonale")
V.ok(vec(1, 1, 1) == G - A, "ce plan est orthogonal à [AG] en son milieu")
Pb, Pc, Pd = B, Cc, 2 * (B - A) + (Cc - A)
V.cle(Q["c5"], [len(hexa) == 6, False, G - E == Cc - A, det(Pb - A, Pc - A, Pd - A) == 0, False])

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — section du cube par (ACJ)")
Ie, Je = (E + F) / 2, (F + G) / 2
V.ok(vec(*POINTS["ex"]["I"]) == Ie and vec(*POINTS["ex"]["J"]) == Je, "figures : I(0,5 ; 0 ; 1), J(1 ; 0,5 ; 1)")
V.cle(Q["x1"], [Je == t for t in (vec(1, R(1, 2), 1), vec(R(1, 2), 1, 1), vec(1, 1, R(1, 2)), vec(R(1, 2), 0, 1))])
k = sp.symbols("k")
solk = sp.solve(list(Je - Ie - k * (Cc - A)), k, dict=True)
V.ok(solk == [{k: R(1, 2)}], "IJ = 1/2 AC")
V.saisies(Q["x2"], R(1, 2))
V.vf(Q["x3"], colin(Je - Ie, Cc - A) and not colin(Ie - A, Cc - A))
cop = det(Cc - A, Je - A, Ie - A) == 0
V.cle(Q["x4"], [cop, not cop, colin(Cc - A, Je - A) and colin(Cc - A, Ie - A), False])
sol = sp.solve(list(a * (Cc - A) + b * (Je - A) - (Ie - A)), [a, b], dict=True)
V.ok(sol == [{a: R(-1, 2), b: 1}], "AI = -0,5 AC + AJ")
V.ok((Ie - A)[2] == 1 and (Cc - A)[2] == 0 and (Je - A)[2] == 1, "x5 : la cote donne b = 1 directement")
n, d = plan(A, Cc, Je)
V.ok(n.dot(Ie) == d, f"I dans le plan {n[0]}x + {n[1]}y + {n[2]}z = {d}")
para = n.dot(G - E) == 0
dansE = n.dot(E) == d
V.ok(G - E == Cc - A, "EG = AC")
V.cle(Q["x6"], [para and not dansE, para and dansE, not para, not para])
sec = section(n, d)
trap = len(sec) == 4 and colin(Je - Ie, Cc - A) and (Je - Ie) != (Cc - A) and not colin(Ie - A, Je - Cc)
V.ok(len(sec) == 4 and all(any(p == q for q in sec) for p in (A, Cc, Je, Ie)), "section = A, C, J, I")
V.cle(Q["x7"], [trap, len(sec) == 3, (Je - Ie) == (Cc - A), len(sec) == 5])
attendu = ["eRepC" if face(P1, P2) not in VUES else "eRep" for P1, P2 in ((A, Cc), (Cc, Je), (Je, Ie), (Ie, A))]
V.ok(styles(FIG["x7_corrige"]) == attendu, f"x7 : côtés {attendu}")
V.ok(styles(FIG["x6_corrige"]) == ["eDroite", "eDroite", "eDroite", "eDroiteVC", "eDroiteV"]
     and face(A, Cc) not in VUES and face(E, G) in VUES, "x6 : [AC] cachée en pointillés, [EG] vue en trait plein")
s_, t_ = sp.symbols("s t")
pt = sp.solve(list(A + s_ * (Ie - A) - Cc - t_ * (Je - Cc)), [s_, t_], dict=True)
X = A + pt[0][s_] * (Ie - A)
V.ok(X == vec(1, 0, 2) and colin(X - B, F - B), "(AI) et (CJ) se coupent en (1 ; 0 ; 2), sur (BF)")
V.ok(face(Cc, Je) == "droite", "[CJ] sur la face BCGF")
V.cle(Q["x8"], [Je - Ie == (Cc - A) / 2, dansE, face(Cc, Je) == "droite" and n.dot(Cc) == d and n.dot(Je) == d,
                 colin(X - B, F - B), not para])
V.ok(not any(m in FIG["ex_contexte"] for m in ("otGreen", "eSection", "eRep")), "figure du contexte : ni section ni vert")


def dseg(p, a, b):
    ax, ay = a
    bx, by = b
    t = max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(p[0] - ax - t * (bx - ax), p[1] - ay - t * (by - ay))


def coincidences(uy, s, pts, sur, traces):
    """Plus petite distance (cm, sur le dessin) entre un point et une arête ou un tracé qui ne le contient pas."""
    pr = lambda q: (float(q[0] + uy[0] * q[1]), float(uy[1] * q[1] + q[2]))
    tous = {**S, **pts}
    res = []
    for k, q in pts.items():
        for e in ARETES:
            if e != sur[k] and k not in e:
                res.append((dseg(pr(q), pr(S[e[0]]), pr(S[e[1]])) * s, f"{k} / [{e}]"))
    for t in traces:
        for k, q in tous.items():
            if k not in t and not (k in sur and sur[k] == t):
                vrai = float((tous[t[1]] - tous[t[0]]).cross(q - tous[t[0]]).norm() / (tous[t[1]] - tous[t[0]]).norm())
                if vrai > 0.4:     # point réellement loin du tracé : il ne doit pas sembler dessus
                    res.append((dseg(pr(q), pr(tous[t[0]]), pr(tous[t[1]])) * s, f"{k} / [{t}]"))
    return min(res)


dm, quoi = coincidences(POINTS["ex_vue"], 3.8, {"I": Ie, "J": Je}, {"I": "EF", "J": "FG"}, ["AI", "CJ", "IJ", "AC", "EG"])
V.ok(dm > 0.45, f"épreuve : aucun point ne semble posé sur un trait (plus petit écart {dm:.2f} cm, {quoi})")
dm, quoi = coincidences(POINTS["c2_vue"], 3.8, {"I": I2, "J": J2}, {"I": "AB", "J": "DA"}, ["EI", "IJ", "JE"])
V.ok(dm > 0.45, f"c2 : aucun point ne semble posé sur un trait (plus petit écart {dm:.2f} cm, {quoi})")

V.fin()
