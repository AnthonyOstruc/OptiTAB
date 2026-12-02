# -*- coding: utf-8 -*-
"""Vérifications de la notion 143 (6e : Quadrilatères) — calculs exacts (sympy) et figures.

    python verif_143.py
"""
import importlib.util
import math
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig143", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES

ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def scal(o, p, q):
    return (p[0] - o[0]) * (q[0] - o[0]) + (p[1] - o[1]) * (q[1] - o[1])


def droit(o, p, q, tol=1e-9):
    return abs(scal(o, p, q)) < tol


def angle(o, p, q):
    return math.degrees(math.acos(scal(o, p, q) / (dist(o, p) * dist(o, q))))


def paralleles(p, q, r, s, tol=1e-9):
    return abs((q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])) < tol


def rectangle(pts):
    return all(droit(pts[i], pts[i - 1], pts[(i + 1) % 4]) for i in range(4))


def cotes(pts):
    return [dist(pts[i], pts[(i + 1) % 4]) for i in range(4)]


def egaux(vals, tol=1e-9):
    return max(vals) - min(vals) < tol


# ---------------------------------------------------------------- figures du cours
f = D["cours_famille"]
verifie(rectangle(f["R"]) and not egaux(cotes(f["R"])), "famille : rectangle non carré")
verifie(egaux(cotes(f["L"])) and not rectangle(f["L"]), "famille : losange non carré")
verifie(rectangle(f["C"]) and egaux(cotes(f["C"])), "famille : carré")
T = f["T"]
verifie(paralleles(T[0], T[1], T[3], T[2]) and not paralleles(T[0], T[3], T[1], T[2]), "famille : trapèze")
verifie(abs(dist(T[0], T[3]) - dist(T[1], T[2])) < 1e-9, "famille : trapèze symétrique (côtés non parallèles égaux)")
TR = f["TR"]
verifie(paralleles(TR[0], TR[1], TR[3], TR[2]) and droit(TR[0], TR[1], TR[3]) and droit(TR[3], TR[0], TR[2]),
        "famille : trapèze rectangle, deux angles droits")
g = D["cours_diagonales"]
R, L, C = g["R"], g["L"], g["C"]
verifie(abs(dist(R[0], R[2]) - dist(R[1], R[3])) < 1e-9, "diagonales du rectangle de même longueur")
verifie(abs(scal((0, 0), (L[2][0] - L[0][0], L[2][1] - L[0][1]), (L[3][0] - L[1][0], L[3][1] - L[1][1]))) < 1e-9,
        "diagonales du losange perpendiculaires")
verifie(egaux(cotes(L)) and rectangle(C) and egaux(cotes(C)), "losange et carré des diagonales")
r = D["cours_constr_rect"]
verifie(rectangle([r["A"], r["B"], r["C"], r["D"]]) and dist(r["A"], r["B"]) == 5 and dist(r["A"], r["D"]) == 3,
        "construction du rectangle 5 × 3")
lo = D["cours_constr_losange"]
verifie(egaux(cotes([lo["A"], lo["B"], lo["C"], lo["D"]]) + [5.0]) and dist(lo["A"], lo["C"]) == 6,
        "losange de côté 5 cm et de diagonale 6 cm")

# ---------------------------------------------------------------- 3776 : noms du quadrilatère
contour = "EFGH"
cotes_ok = {frozenset((contour[i], contour[(i + 1) % 4])) for i in range(4)}


def nom_ok(nom):
    return all(frozenset((nom[i], nom[(i + 1) % 4])) in cotes_ok for i in range(4))


attendus = {"FGHE": True, "EGFH": False, "HGFE": True, "GHEF": True, "EFHG": False}
for n, v in attendus.items():
    verifie(nom_ok(n) == v, "3776 : nom " + n)
verifie(not nom_ok("ABDC".replace("A", "E").replace("B", "F").replace("D", "H").replace("C", "G")),
        "cours : ABDC n'est pas un nom correct")
verifie(nom_ok("CDAB".translate(str.maketrans("ABCD", "EFGH"))), "cours : CDAB est un nom correct")
verifie(not nom_ok("ACBD".translate(str.maketrans("ABCD", "EFGH"))), "cours : ACBD n'est pas un nom correct")

# ---------------------------------------------------------------- 3768 : figures codées
e = D["ex3768"]
verifie(rectangle(e["f1"]), "3768 : figure 1 rectangle")
verifie(egaux(cotes(e["f2"])), "3768 : figure 2 losange")
verifie(rectangle(e["f3"]) and egaux(cotes(e["f3"])), "3768 : figure 3 carré")
verifie(egaux(cotes(e["f4"])) and not rectangle(e["f4"]), "3768 : figure 4 losange non carré")
verifie(rectangle(e["f6"]) and egaux(cotes(e["f6"])), "3768 : figure 6 carré")

# ---------------------------------------------------------------- 3769 : rectangle 6 × 4
q = D["ex3769"]
verifie(rectangle([q["A"], q["B"], q["C"], q["D"]]), "3769 : rectangle")
verifie(dist(q["D"], q["C"]) == 6 and dist(q["A"], q["D"]) == 4, "3769 : DC = 6, AD = 4")
verifie(2 * (6 + 4) == 20, "3769 : périmètre 20 cm")

# ---------------------------------------------------------------- 3771 : losange RSTU
q = D["ex3771"]
pts = [q["R"], q["S"], q["T"], q["U"]]
verifie(all(abs(c - 4) < 1e-12 for c in cotes(pts)), "3771 : côtés de 4 cm")
verifie(dist(q["R"], q["T"]) == 6, "3771 : RT = 6 cm")
SU = 2 * sp.sqrt(16 - 9)
verifie(sp.simplify(SU - 2 * sp.sqrt(7)) == 0 and round(float(SU), 1) == 5.3, "3771 : SU ≈ 5,3 cm")
verifie(abs(dist(q["S"], q["U"]) - float(SU)) < 1e-12, "3771 : SU sur la figure")

# ---------------------------------------------------------------- 3770 : carré de 4,5 cm
q = D["ex3770"]
pts = [q["A"], q["B"], q["C"], q["D"]]
verifie(rectangle(pts) and all(abs(c - 4.5) < 1e-12 for c in cotes(pts)), "3770 : carré de 4,5 cm")
verifie(sp.Rational(9, 2) * 4 == 18, "3770 : périmètre 18 cm")
verifie(18 / 2 - 6 == 3, "3770 : largeur 3 cm")

# ---------------------------------------------------------------- 3773 : trapèze rectangle
q = D["ex3773"]
A, B, C_, Dd = q["A"], q["B"], q["C"], q["D"]
verifie(paralleles(A, B, Dd, C_) and droit(A, B, Dd) and droit(Dd, A, C_), "3773 : trapèze rectangle")
verifie(dist(A, B) == 6 and dist(A, Dd) == 3 and dist(Dd, C_) == 4, "3773 : données")
BC = sp.sqrt(13)
verifie(abs(dist(B, C_) - float(BC)) < 1e-12 and round(float(BC), 1) == 3.6, "3773 : BC ≈ 3,6 cm")
verifie(round(6 + float(BC) + 4 + 3, 1) == 16.6, "3773 : périmètre ≈ 16,6 cm")
verifie(round(angle(B, A, C_)) == 56, "3773 : angle ABC ≈ 56°")

# ---------------------------------------------------------------- 3779 : figures du programme
q = D["ex3779"]
pts = [q["E"], q["F"], q["G"], q["H"]]
verifie(rectangle(pts) and all(c == 4 for c in cotes(pts)), "3779 : carré EFGH de 4 cm")
verifie(all(abs(dist(q["K"], p) - q["r"]) < 1e-12 for p in pts), "3779 : le cercle de centre K passe par les quatre sommets")

# ---------------------------------------------------------------- 3775 : terrain de handball
q = D["ex3775"]
verifie(40 / 5 == 8 and 20 / 5 == 4, "3775 : 8 cm sur 4 cm")
verifie(rectangle([q["A"], q["B"], q["C"], q["D"]]) and dist(q["A"], q["B"]) == 8 and dist(q["B"], q["C"]) == 4,
        "3775 : plan 8 × 4")
verifie(abs(dist(q["A"], q["P"]) - 4) < 1e-12 and abs(dist(q["B"], q["P"]) - 6) < 1e-12, "3775 : PA = 4 cm, PB = 6 cm")
verifie(0 < q["P"][0] < 8 and 0 < q["P"][1] < 4, "3775 : P à l'intérieur du terrain")
x = sp.Rational(11, 4)
PH = sp.sqrt(16 - x ** 2)
verifie(abs(float(PH) - q["P"][1]) < 1e-12 and round(float(PH), 1) == 2.9, "3775 : PH ≈ 2,9 cm")
verifie(round(2.9 * 5, 1) == 14.5, "3775 : environ 14,5 m")
verifie(2 * (40 + 20) == 120 and 120 / 5 == 24 == 2 * (8 + 4), "3775 : périmètres 120 m et 24 cm")

# ---------------------------------------------------------------- 3774 : jardin
q = D["ex3774"]
A, B, C_, Dd, I, J, K, L_ = (q[k] for k in "ABCDIJKL")
verifie(I == ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2) and J == ((B[0] + C_[0]) / 2, (B[1] + C_[1]) / 2)
        and K == ((C_[0] + Dd[0]) / 2, (C_[1] + Dd[1]) / 2) and L_ == ((Dd[0] + A[0]) / 2, (Dd[1] + A[1]) / 2),
        "3774 : milieux")
sym_IK = lambda p: (2 * I[0] - p[0], p[1])       # axe vertical x = 4
sym_LJ = lambda p: (p[0], 2 * J[1] - p[1])       # axe horizontal y = 3
verifie(sym_IK(J) == L_ and sym_IK(B) == A and sym_IK(C_) == Dd, "3774 : symétrique de J par (IK) est L")
verifie(sym_LJ(I) == K and sym_LJ(A) == Dd, "3774 : symétrique de I par (LJ) est K")
verifie(egaux(cotes([I, J, K, L_])) and dist(I, J) == 5, "3774 : IJKL losange de côté 5")
verifie(2 * (8 + 6) == 28 and 4 * 5 == 20, "3774 : 28 m et 20 m")

# ---------------------------------------------------------------- textes : nombres annoncés
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
for t in ("5{,}3", "3{,}6", "16{,}6", "56^\\circ", "14{,}5", "2{,}9", "120", "24", "28", "20 = 20" if False else "20"):
    verifie(t in ex, "texte : " + t)
blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(sorted(ids) == sorted(["3776", "3768", "3778", "3769", "3771", "3770", "3773", "3779", "3775", "3774"]), "Id gardés")
verifie("brevet" not in ex.lower(), "aucune mention du brevet")

print(f"verif_143 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
