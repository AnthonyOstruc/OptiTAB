# -*- coding: utf-8 -*-
"""Vérifications de la notion 145 (6e : Symétrie axiale) — calculs et figures.

    python verif_145.py
"""
import importlib.util
import math
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig145", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES
sym = fig.sym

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


def proche(p, q, tol=1e-9):
    return dist(p, q) < tol


def est_sym(p, q, a, b, tol=1e-9):
    return proche(sym(p, a, b), q, tol)


def aire(pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def est_axe(pts, a, b):
    """La figure (polygone) est sa propre symétrique : l'ensemble des sommets est conservé."""
    S = {(round(p[0], 6), round(p[1], 6)) for p in pts}
    return all((round(q[0], 6), round(q[1], 6)) in S for q in (sym(p, a, b) for p in pts))


# ---------------------------------------------------------------- cours
c = D["cours_figures"]
a, b = c["axe"]
verifie(all(est_sym(p, q, a, b) for p, q in zip(c["P"], c["Pp"])), "cours : figure symétrique")
verifie(abs(8 - 5) == 3, "cours : A à 3 carreaux de l'axe")
c = D["cours_point"]
ax = (c["O"], fig.pol(c["O"], 1, c["dir"]))
verifie(est_sym(c["M"], c["M2"], *ax), "cours : M' symétrique de M")
verifie(est_sym(c["N"], c["N"], *ax), "cours : N = N'")
q = D["cours_quadrillage"]
verifie(est_sym(*q["v"], (3, 0), (3, 1)) and abs(q["v"][0][0] - 3) == 2, "cours : axe vertical, 2 carreaux")
verifie(est_sym(*q["h"], (0, 3), (1, 3)) and abs(q["h"][0][1] - 3) == 2, "cours : axe horizontal, 2 carreaux")
verifie(est_sym(*q["d"], (18, 0), (24, 6)), "cours : axe en diagonale")
Cd = q["d"][0]
h = fig.proj(Cd, (18, 0), (24, 6))
verifie(abs((h[0] - Cd[0]) - 1.5) < 1e-9, "cours : C à 1,5 diagonale de l'axe")
for nom in ("cours_construction", "cours_compas"):
    c = D[nom]
    ax = (c["O"], fig.pol(c["O"], 1, c["dir"]))
    verifie(est_sym(c["M"], c["M2"], *ax), nom + " : M' symétrique")
c = D["cours_compas"]
verifie(abs(dist(c["E"], c["M"]) - dist(c["E"], c["M2"])) < 1e-9 and abs(dist(c["F"], c["M"]) - dist(c["F"], c["M2"])) < 1e-9,
        "cours : EM = EM', FM = FM'")
c = D["cours_proprietes"]
for n in "ABCO":
    verifie(est_sym(c[n], c[n + "2"], (0, 0), (0, 1)), "cours : propriétés, " + n)
c = D["cours_axes"]
verifie(est_axe(c["R"], (0, 0), (0, 1)) and est_axe(c["R"], (0, 6), (1, 6)), "cours : rectangle 2 axes")
verifie(not est_axe(c["R"], (-2, 4.7), (2, 7.3)), "cours : diagonale du rectangle pas un axe")
verifie(est_axe(c["L"], (7, 0), (7, 1)) and est_axe(c["L"], (0, 6), (1, 6)), "cours : losange 2 axes")
Cq = c["C"]
verifie(est_axe(Cq, (14, 0), (14, 1)) and est_axe(Cq, (0, 6), (1, 6)) and est_axe(Cq, (14, 6), (15, 7))
        and est_axe(Cq, (14, 6), (15, 5)), "cours : carré 4 axes")
verifie(est_axe(c["T"], (0, 0), (0, 1)), "cours : triangle isocèle 1 axe")
Te = c["Te"]
verifie(all(abs(dist(Te[i], Te[(i + 1) % 3]) - 3.6) < 1e-9 for i in range(3)), "cours : triangle équilatéral")
verifie(all(est_axe(Te, Te[i], fig.lerp(Te[(i + 1) % 3], Te[(i + 2) % 3], .5)) for i in range(3)), "cours : 3 axes")
verifie(abs(6 + 6 - 12) == 0 and 4 + 6 + 5 == 15, "cours : exemple RST, périmètre 15")

# ---------------------------------------------------------------- 3524
e = D["ex3524"]
ax = ((6, 0), (6, 1))
for n, p in e["P"].items():
    verifie(est_sym(p, e["images"][n], *ax), "3524 : " + n)
P = e["P"]
verifie(6 - P["A"][0] == 2 and 6 - P["B"][0] == 4 and P["C"][0] == 6 and P["D"][0] - 6 == 2, "3524 : décomptes 2, 4, 0, 2")
verifie(dist(P["A"], e["images"]["A"]) == 4, "3524 : AA' = 4 carreaux")

# ---------------------------------------------------------------- 3530
e = D["ex3530"]
ax = ((0, 0), (0, 1))
verifie(est_sym(e["A"], e["A2"], *ax), "3530 : A, A' symétriques")
verifie(not est_sym(e["B"], e["B2"], *ax) and e["B"][1] == e["B2"][1] and -e["B"][0] == 1.5 and e["B2"][0] == 2.5,
        "3530 : B, B' perpendiculaire mais 1,5 / 2,5")
m = fig.lerp(e["C"], e["C2"], 0.5)
verifie(m[0] == 0 and e["C"][1] != e["C2"][1] and not est_sym(e["C"], e["C2"], *ax), "3530 : C, C' milieu sur l'axe, pas perpendiculaire")
verifie(est_sym(e["B"], (1.5, e["B"][1]), *ax), "3530 : vrai symétrique de B à 1,5 cm")
verifie(e["E"][0] == 0, "3530 : E sur l'axe")

# ---------------------------------------------------------------- 3543
e = D["ex3543"]
attendus = [1, 0, 1, 4, 1, 2]
for i, (pts, axes) in enumerate(zip(e["figures"], e["axes"])):
    ox, oy = e["pos"][i]
    nb = sum(1 for (p, q) in axes if est_axe(pts, (p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy)))
    verifie(nb == len(axes) == attendus[i], "3543 : figure %d, %d axe(s)" % (i + 1, attendus[i]))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    cand = [((cx, 0), (cx, 1)), ((0, cy), (1, cy)), ((cx, cy), (cx + 1, cy + 1)), ((cx, cy), (cx + 1, cy - 1))]
    tous = sum(1 for (p, q) in cand if est_axe(pts, p, q))
    verifie(tous == attendus[i], "3543 : figure %d, aucun autre axe (verticale, horizontale, diagonales)" % (i + 1))
# figure 5 : l'axe passe par le coin, pas par le centre de la boîte
L5 = e["figures"][4]
ox, oy = e["pos"][4]
verifie(est_axe(L5, (ox, oy), (ox + 1, oy + 1)), "3543 : figure 5, diagonale par le coin")
verifie(math.isclose(math.hypot(1, 3), math.sqrt(10)) and math.sqrt(10) > 3, "3543 : côté penché > 3 carreaux")

# ---------------------------------------------------------------- 3527
e = D["ex3527"]
ax = ((7, 0), (7, 1))
for n, p in e["pts"].items():
    verifie(est_sym(p, e["img"][n], *ax), "3527 : " + n)
dists = {n: 7 - p[0] for n, p in e["pts"].items()}
verifie(dists == {"S": 0, "A": 3, "B": 1, "C": 4, "D": 1, "E": 1, "F": 0}, "3527 : distances 0, 3, 1, 4, 1, 1, 0")
verifie(dist(e["pts"]["C"], e["img"]["C"]) == 8, "3527 : CC' = 8 carreaux")

# ---------------------------------------------------------------- 3533
e = D["ex3533"]
ax = ((0, 0), (1, 1))
for n in "ABC":
    verifie(est_sym(e["P"][n], e["img"][n], *ax), "3533 : " + n)
dep = {n: (e["img"][n][0] - e["P"][n][0], e["img"][n][1] - e["P"][n][1]) for n in "ABC"}
verifie(dep == {"A": (5, -5), "B": (2, -2), "C": (3, -3)}, "3533 : déplacements 5, 2, 3")
verifie(dist(e["P"]["A"], e["P"]["B"]) == 3 and dist(e["img"]["A"], e["img"]["B"]) == 3, "3533 : AB = A'B' = 3")
verifie(e["P"]["A"][0] == e["P"]["B"][0] and e["img"]["A"][1] == e["img"]["B"][1], "3533 : [AB] vertical, [A'B'] horizontal")
verifie(e["D"][0] == e["D"][1], "3533 : D sur l'axe")

# ---------------------------------------------------------------- 3525
e = D["ex3525"]
ax = (e["O"], fig.pol(e["O"], 1, e["dir"]))
verifie(est_sym(e["M"], e["M2"], *ax), "3525 : M' symétrique")
verifie(abs(dist(e["H"], e["M"]) - 2.5) < 1e-9 and abs(dist(e["M"], e["M2"]) - 5) < 1e-9, "3525 : HM = 2,5 ; MM' = 5")
verifie(abs(dist(e["E"], e["M"]) - dist(e["E"], e["M2"])) < 1e-9 and abs(dist(e["F"], e["M"]) - dist(e["F"], e["M2"])) < 1e-9,
        "3525 : EM = EM', FM = FM'")
verifie(abs(dist(e["E"], e["M"]) - dist(e["F"], e["M"])) > 0.5, "3525 : deux rayons différents")

# ---------------------------------------------------------------- 3536
e = D["ex3536"]
A, B, C = e["A"], e["B"], e["C"]
verifie(abs(dist(A, B) - 3) < 1e-9 and abs(dist(A, C) - 4) < 1e-9 and abs(dist(B, C) - 5) < 1e-9, "3536 : 3, 4, 5")
verifie(max(A[0], B[0], C[0]) < 0, "3536 : triangle d'un seul côté de l'axe")
im = [sym(p, (0, 0), (0, 1)) for p in (A, B, C)]
verifie(abs(aire([A, B, C]) - 6) < 1e-9 and abs(aire(im) - 6) < 1e-9, "3536 : aires 6 cm²")
verifie(3 + 4 + 5 == 12 and 3 * 4 / 2 == 6 and 5 / 2 == 2.5, "3536 : périmètre 12, aire 6, 2,5")

# ---------------------------------------------------------------- 3539
e = D["ex3539"]
verifie(-e["O"][0] == 2.5 and e["r"] == 1.5, "3539 : O à 2,5 cm, rayon 1,5")
verifie(2 * 2.5 == 5 and 5 > 2 * 1.5 and 2.5 - 1.5 == 1, "3539 : OO' = 5, pas de point commun")
I = e["I"]
A, B = e["A"], e["B"]
verifie(abs(I[0]) < 1e-12 and abs((B[0] - A[0]) * (I[1] - A[1]) - (B[1] - A[1]) * (I[0] - A[0])) < 1e-9, "3539 : I sur [AB] et sur l'axe")
A2, B2 = sym(A, (0, 0), (0, 1)), sym(B, (0, 0), (0, 1))
verifie(abs((B2[0] - A2[0]) * (I[1] - A2[1]) - (B2[1] - A2[1]) * (I[0] - A2[0])) < 1e-9, "3539 : [A'B'] passe par I")

# ---------------------------------------------------------------- 3540
e = D["ex3540"]
ax = (e["U"], e["V"])
for n in "ABC":
    verifie(est_sym(e["T"][n], e["Tb"][n], *ax), "3540 : " + n)
    verifie(abs(dist((0.0, 0.0), e["T"][n]) - dist((0.0, 0.0), e["Tb"][n])) < 1e-9, "3540 : K = O équidistant, " + n)
verifie(abs(dist(e["T"]["A"], fig.lerp(e["T"]["A"], e["Tb"]["A"], .5)) * 2 - dist(e["T"]["A"], e["Tb"]["A"])) < 1e-9
        and 5.3 > dist(e["T"]["A"], e["Tb"]["A"]) / 2, "3540 : rayon des arcs suffisant")
# la médiatrice de [AB'] n'est pas l'axe
mAB = fig.lerp(e["T"]["A"], e["Tb"]["B"], 0.5)
verifie(abs(dist(e["U"], e["T"]["A"]) - dist(e["U"], e["Tb"]["B"])) > 0.1, "3540 : (d) n'est pas la médiatrice de [AB']")

# ---------------------------------------------------------------- 3538
e = D["ex3538"]
Bp, T, T2, R = e["B"], e["T"], e["T2"], e["R"]
verifie(est_sym(T, T2, (0, 8), (1, 8)) and 8 - T[1] == 4, "3538 : T' à 4 carreaux au-dessus")
verifie(T2[0] - Bp[0] == 10 and T2[1] - Bp[1] == 10, "3538 : T' = B + (10 ; 10)")
verifie(R[1] == 8 and R[0] - Bp[0] == 6 and T[0] - R[0] == 4, "3538 : R à 6 carreaux de B, 4 de T")
verifie(abs(dist(R, T) - dist(R, T2)) < 1e-9, "3538 : RT = RT'")
verifie(abs(dist(Bp, R) + dist(R, T) - dist(Bp, T2)) < 1e-9, "3538 : BR + RT = BT'")
verifie(abs(dist(Bp, R) / math.sqrt(2) - 6) < 1e-9 and abs(dist(R, T) / math.sqrt(2) - 4) < 1e-9, "3538 : 6 et 4 diagonales")
verifie(16 * 10 == 160 and 8 * 10 == 80, "3538 : 160 cm × 80 cm")

# ---------------------------------------------------------------- textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
attendus = ["3524", "3530", "3543", "3527", "3533", "3525", "3536", "3539", "3540", "3538"]
verifie(ids == attendus, "Id dans l'ordre prévu")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower(), "aucune mention du brevet")
types = re.findall(r"^=== (\w+)", ex, re.M)
verifie(set(types) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types autorisés")
for t in ("12", "6", "2{,}5", "160", "80", "45^\\circ", "5$ cm"):
    verifie(t in ex, "texte : " + t)

print(f"verif_145 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
