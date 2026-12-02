# -*- coding: utf-8 -*-
"""Vérifications de la notion 144 (6e : Médiatrice et équidistance) — calculs et figures.

    python verif_144.py
"""
import importlib.util
import math
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig144", ICI / "figures" / "figures.py")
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


def milieu(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def sur_mediatrice(p, a, b, tol=1e-9):
    return abs(dist(p, a) - dist(p, b)) < tol


def r1(x):
    return round(x + 1e-9, 1)


# ---------------------------------------------------------------- cours
c = D["cours_definition"]
verifie(c["M"] == milieu(c["A"], c["B"]), "cours : M milieu de [AB]")
c = D["cours_compas"]
verifie(abs(dist(c["P"], c["A"]) - c["r"]) < 1e-9 and abs(dist(c["P"], c["B"]) - c["r"]) < 1e-9, "cours : P à r de A et B")
verifie(abs(dist(c["Q"], c["A"]) - c["r"]) < 1e-9 and abs(dist(c["Q"], c["B"]) - c["r"]) < 1e-9, "cours : Q à r de A et B")
verifie(c["r"] > dist(c["A"], c["B"]) / 2, "cours : écartement > moitié")
c = D["cours_propriete"]
verifie(sur_mediatrice(c["P"], c["A"], c["B"]), "cours : PA = PB")
verifie(not sur_mediatrice(c["Q"], c["A"], c["B"]) and dist(c["Q"], c["A"]) < dist(c["Q"], c["B"]), "cours : Q plus près de A")
c = D["cours_isocele"]
verifie(sur_mediatrice(c["A"], c["B"], c["C"]), "cours : triangle isocèle en A")
# exemples du cours
verifie(5 / 2 == 2.5 and 6.8 / 2 == 3.4, "cours : moitiés 2,5 et 3,4")
verifie(4 > 6 / 2, "cours : écartement 4 cm > 3 cm")

# ---------------------------------------------------------------- 3462
e = D["ex3462"]
verifie(dist(e["A"], e["B"]) == 7 and e["M"] == (3.5, 0.0), "3462 : AB = 7, M à 3,5")
N = (3.5, 3.0)
verifie(r1(dist(N, e["A"])) == 4.6 and r1(dist(N, e["B"])) == 4.6, "3462 : NA = NB ≈ 4,6")
verifie(7 - 3 == 4, "3462 : 3 cm et 4 cm pour Tom")

# ---------------------------------------------------------------- 3464
e = D["ex3464"]
A, B = e["A"], e["B"]
verifie(dist(A, B) == 6, "3464 : AB = 6")
verifie(abs(dist(e["M"], A) - 5) < 1e-9 and sur_mediatrice(e["M"], A, B), "3464 : MA = MB = 5")
verifie(abs(dist(e["N"], B) - 4.2) < 1e-9 and sur_mediatrice(e["N"], A, B), "3464 : NA = NB = 4,2")
verifie(5 + 5 + 6 == 16, "3464 : périmètre 16")
verifie(r1(dist(e["P"], A)) == 2.8 and r1(dist(e["P"], B)) == 5.4, "3464 : PA ≈ 2,8 ; PB ≈ 5,4")
verifie(abs((5 + 5 + 4.2 + 4.2) - 18.4) < 1e-9, "3464 : périmètre 18,4")

# ---------------------------------------------------------------- 3467
e = D["ex3467"]
verifie(abs(dist(e["A"], e["B"]) - 9) < 1e-9, "3467 : AB = 9")
verifie(4 < 4.5 and 4 + 4 < 9, "3467 : 4 cm trop petit")
for p in ("P", "Q"):
    verifie(abs(dist(e[p], e["A"]) - 6) < 1e-9 and abs(dist(e[p], e["B"]) - 6) < 1e-9, "3467 : %s à 6 cm" % p)
M = milieu(e["A"], e["B"])
verifie(abs(dist(M, e["A"]) - 4.5) < 1e-9, "3467 : MA = 4,5")
verifie(5 > 4.5, "3467 : 5 cm convient")

# ---------------------------------------------------------------- 3470
e = D["ex3470"]
A, B = e["A"], e["B"]
verifie(dist(A, B) == 8, "3470 : AB = 8")
verifie(sur_mediatrice(e["C"], A, B) and dist(e["C"], e["D"]) == 3 and dist(e["C"], A) == 5, "3470 : C, CA = CB = 5")
verifie(e["D"] == milieu(A, B), "3470 : D milieu")
verifie(dist(e["E"], A) == 3 and dist(e["E"], B) == 5, "3470 : EA = 3, EB = 5")
verifie(abs(dist(e["F"], A) - 6) < 1e-9 and sur_mediatrice(e["F"], A, B), "3470 : FA = FB = 6")
verifie(abs(dist(e["G"], A) - 6) < 1e-9 and abs(dist(e["G"], B) - 6.5) < 1e-9, "3470 : GA = 6, GB = 6,5")

# ---------------------------------------------------------------- 3468
e = D["ex3468"]
verifie(dist(e["B"], e["C"]) == 7, "3468 : BC = 7")
verifie(abs(dist(e["A"], e["B"]) - 6) < 1e-9 and sur_mediatrice(e["A"], e["B"], e["C"]), "3468 : AB = AC = 6")
verifie(r1(dist(e["A"], milieu(e["B"], e["C"]))) == 4.9, "3468 : AH ≈ 4,9")
verifie(6 + 6 + 7 == 19, "3468 : périmètre 19")

# ---------------------------------------------------------------- 3473
e = D["ex3473"]
A, B, K = e["A"], e["B"], e["K"]
verifie(B == (A[0] + 5, A[1] + 2), "3473 : B = 5 à droite, 2 plus haut")
verifie(K[1] == 4.0 and A[1] == 0.0, "3473 : A à 4 cm de la route, K sur la route")
verifie(sur_mediatrice(K, A, B), "3473 : KA = KB")
verifie(r1(dist(K, A)) == 4.2 and round(dist(K, A) * 100, -1) == 420, "3473 : KA ≈ 4,2 cm ≈ 420 m")
verifie(r1(dist(A, B)) == 5.4 and 4 > dist(A, B) / 2, "3473 : AB ≈ 5,4, rayon 4 convient")
verifie(e["M"] == milieu(A, B) and 4.0 - e["M"][1] == 3.0, "3473 : milieu à 3 cm de la route")
# médiatrice non parallèle à la route : direction perpendiculaire à AB, AB non vertical
verifie(B[0] - A[0] != 0, "3473 : médiatrice sécante à la route")

# ---------------------------------------------------------------- 3476
AB = 8.0
for r, n in ((5.0, 2), (4.0, 1), (3.0, 0)):
    h2 = r * r - (AB / 2) ** 2
    nb = 2 if h2 > 1e-12 else (1 if abs(h2) < 1e-12 else 0)
    verifie(nb == n, "3476 : rayon %s → %d point(s)" % (r, n))
verifie(math.sqrt(25 - 16) == 3, "3476 : points à 3 cm de [AB] pour r = 5")

# ---------------------------------------------------------------- 3479
e = D["ex3479"]
A, B, C, Dd, I = e["A"], e["B"], e["C"], e["D"], e["I"]
verifie(dist(A, B) == 6, "3479 : AB = 6")
verifie(abs(dist(C, A) - 4) < 1e-9 and sur_mediatrice(C, A, B), "3479 : CA = CB = 4")
verifie(abs(dist(Dd, A) - 7) < 1e-9 and sur_mediatrice(Dd, A, B), "3479 : DA = DB = 7")
verifie(I == milieu(A, B), "3479 : I milieu")
verifie(r1(dist(I, C)) == 2.6 and r1(dist(I, Dd)) == 6.3 and r1(dist(C, Dd)) == 9.0, "3479 : IC, ID, CD")
verifie(4 + 4 + 7 + 7 == 22, "3479 : périmètre 22")

# ---------------------------------------------------------------- 3475
e = D["ex3475"]
A, B, C, Dd, O, S = (e[k] for k in "ABCDOS")
verifie(dist(A, B) == 6 and dist(B, C) == 6 and 60 / 10 == 6, "3475 : carré de 6 cm")
verifie(sur_mediatrice(O, A, B) and sur_mediatrice(O, B, C) and sur_mediatrice(O, C, Dd), "3475 : O équidistant des 4 coins")
verifie(r1(dist(O, A)) == 4.2 and round(dist(O, A) * 10) == 42, "3475 : OA ≈ 4,2 cm ≈ 42 m")
verifie(dist(S, A) == 5 and sur_mediatrice(S, A, B) and 0 < S[1] < 6, "3475 : S, SA = SB = 5, intérieur")
verifie(S[1] == 4, "3475 : S à 4 cm de [AB]")
verifie((3.0, -4.0)[1] < 0, "3475 : l'autre intersection est hors du square")

# ---------------------------------------------------------------- textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
attendus = ["3461", "3462", "3464", "3467", "3470", "3468", "3473", "3476", "3479", "3475"]
verifie(ids == attendus, "Id dans l'ordre prévu")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "aucune mention du brevet")
for t in ("4{,}6", "18{,}4", "2{,}8", "5{,}4", "4{,}9", "420", "42", "9{,}0", "22", "19", "16"):
    verifie(t in ex, "texte : " + t)
types = re.findall(r"^=== (\w+)", ex, re.M)
verifie(set(types) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types autorisés")

print(f"verif_144 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
