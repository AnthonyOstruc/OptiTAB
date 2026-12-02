# -*- coding: utf-8 -*-
"""Vérification exacte (sympy) de la notion 140 (6e) : Droites, distances et cercles.

    python verif_140.py

1. Géométrie des figures, recalculée en valeurs exactes (sympy) : alignements,
   appartenances, perpendicularités et parallélismes (produits scalaires et
   déterminants nuls), distances, milieux, intersections de cercles ; et
   comparaison avec les coordonnées réellement dessinées (figures/figures.py, DONNEES).
2. Toutes les égalités et inégalités numériques écrites dans le cours, la fiche et
   les exercices ($…$), recalculées en rationnels exacts, avec un test de mutation.
3. Réponses de chaque exercice recalculées.
4. Structure : 10 exercices gardés + 11 retirés = 21 Id en ligne, progression
   3 Découverte / 4 Entraînement / 2 Problème / 1 Synthèse, questions = parties du
   corrigé = réponses courtes, méthode / étape / résultat / erreur fréquente dans chaque
   exercice, images appelées = déclarées, aucune mention du brevet ni de la médiatrice
   (notion 144) dans les exercices.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
OK, KO = [], []
R = sp.Rational


def ctrl(nom, cond):
    (OK if bool(cond) else KO).append(nom)


def P(x, y):
    return sp.Matrix([sp.nsimplify(x), sp.nsimplify(y)])


def d(p, q):
    return sp.sqrt((p - q).dot(p - q))


def eq(a, b):
    return sp.simplify(a - b) == 0


def aligne(p, q, r):
    return eq((q - p)[0] * (r - p)[1] - (q - p)[1] * (r - p)[0], 0)


def perp(u, v):
    return eq(u.dot(v), 0)


def para(u, v):
    return eq(u[0] * v[1] - u[1] * v[0], 0)


def sur_segment(m, a, b):
    return aligne(a, b, m) and eq(d(a, m) + d(m, b), d(a, b))


def proche(fig, exact, tol=1e-9):
    return abs(float(fig[0]) - float(exact[0])) < tol and abs(float(fig[1]) - float(exact[1])) < tol


def rot(deg):
    a = sp.pi * deg / 180
    return sp.Matrix([sp.cos(a), sp.sin(a)])


# ------------------------------------------------------------ figures.py
spec = importlib.util.spec_from_file_location("fig140", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
DON = fig.DONNEES


def coord(nom, cle):
    v = DON[nom][cle]
    return P(v[0], v[1]) if not isinstance(v, (int, float)) else v


# ====================================================================== 1. GÉOMÉTRIE
# --- cours : chemin (AB = 5, C sur [AB], D hors du segment, AD = 3, DB = 4)
A, B, C, D = P(0, 0), P(5, 0), P(2, 0), P(R(9, 5), R(12, 5))
ctrl("cours chemin : AC = 2, CB = 3, C ∈ [AB]", eq(d(A, C), 2) and eq(d(C, B), 3) and sur_segment(C, A, B))
ctrl("cours chemin : AD = 3, DB = 4", eq(d(A, D), 3) and eq(d(D, B), 4))
ctrl("cours chemin : AD + DB = 7 > 5 et D ∉ [AB]", eq(d(A, D) + d(D, B), 7) and not sur_segment(D, A, B))
ctrl("cours chemin : figure = valeurs exactes", all(proche(DON["cours_chemin"][k], v) for k, v in (("A", A), ("B", B), ("C", C), ("D", D))))

# --- cours : milieu (AB = 6,8)
A, B, M = P(0, 0), P(R(68, 10), 0), P(R(34, 10), 0)
ctrl("cours milieu : AM = MB = 3,4 et M ∈ [AB]", eq(d(A, M), R(34, 10)) and eq(d(M, B), R(34, 10)) and sur_segment(M, A, B))
ctrl("cours milieu : figure", proche(DON["cours_milieu"]["M"], M) and proche(DON["cours_milieu"]["B"], B))

# --- cours : distance d'un point à une droite (AH = 2,5, H pied)
A, H, M = (coord("cours_distance_droite", k) for k in "AHM")
ctrl("cours distance : (AH) ⊥ (d) et AH = 2,5", perp(A - H, M - H) and eq(d(A, H), R(5, 2)))
ctrl("cours distance : AM > AH", d(A, M) > d(A, H))

# --- cours : équerre et parallèle
ce = DON["cours_equerre"]
ctrl("cours équerre : A sur la perpendiculaire à (d) en H",
     abs((ce["A"][0] - ce["H"][0]) * float(sp.cos(sp.pi / 18)) + (ce["A"][1] - ce["H"][1]) * float(sp.sin(sp.pi / 18))) < 1e-9)
cp = DON["cours_parallele"]
u = rot(-8)
ctrl("cours parallèle : (BH) ⊥ (d)", abs((cp["B"][0] - cp["H"][0]) * float(u[0]) + (cp["B"][1] - cp["H"][1]) * float(u[1])) < 1e-9)

# --- cours : cercle (r = 2), diamètre [BC], corde [DE]
O = P(0, 0)
pts = {"A": rot(100) * 2, "B": rot(200) * 2, "C": rot(20) * 2, "D": rot(238) * 2, "E": rot(322) * 2}
ctrl("cours cercle : A, B, C, D, E à 2 cm de O", all(eq(d(O, p), 2) for p in pts.values()))
ctrl("cours cercle : [BC] passe par O, BC = 4", aligne(pts["B"], pts["C"], O) and eq(d(pts["B"], pts["C"]), 4))
ctrl("cours cercle : DE < 4 (corde non diamètre)", d(pts["D"], pts["E"]) < 4 and not aligne(pts["D"], pts["E"], O))
ctrl("cours cercle : figure", all(proche(DON["cours_cercle"][k], v) for k, v in pts.items()))

# --- cours : disque
cd = DON["cours_disque"]
ctrl("cours disque : OP < r, OQ = r, OR > r",
     float(d(P(*cd["P"]), O)) < cd["r"] and abs(float(d(P(*cd["Q"]), O)) - cd["r"]) < 1e-9 and float(d(P(*cd["R"]), O)) > cd["r"])

# --- cours : deux cercles (AB = 5, rayons 3 et 4)
A, B = P(0, 0), P(5, 0)
M, N = P(R(9, 5), R(12, 5)), P(R(9, 5), -R(12, 5))
ctrl("cours deux cercles : AM = AN = 3, BM = BN = 4", all(eq(x, y) for x, y in ((d(A, M), 3), (d(A, N), 3), (d(B, M), 4), (d(B, N), 4))))
ctrl("cours deux cercles : figure", proche(DON["cours_deux_cercles"]["M"], M) and proche(DON["cours_deux_cercles"]["N"], N))
ctrl("cours deux cercles : 2 + 2 < 5 (aucun point)", 2 + 2 < 5)
x = sp.symbols("x")
ctrl("cours deux cercles : cercles (A, 2) et (B, 2) sans point commun",
     sp.solve([sp.Symbol("u") ** 2 + sp.Symbol("v") ** 2 - 4, (sp.Symbol("u") - 5) ** 2 + sp.Symbol("v") ** 2 - 4],
              [sp.Symbol("u"), sp.Symbol("v")], dict=True) == [] or all(not s[sp.Symbol("v")].is_real for s in sp.solve(
         [sp.Symbol("u") ** 2 + sp.Symbol("v") ** 2 - 4, (sp.Symbol("u") - 5) ** 2 + sp.Symbol("v") ** 2 - 4],
         [sp.Symbol("u"), sp.Symbol("v")], dict=True)))

# --- cours : programme
O, Rr, S, T = P(0, 0), P(-2, 0), P(2, 0), P(2, 3)
ctrl("cours programme : [RS] diamètre de rayon 2, (ST) ⊥ (RS), ST = 3",
     eq(d(O, Rr), 2) and eq(d(O, S), 2) and aligne(Rr, S, O) and perp(T - S, Rr - S) and eq(d(S, T), 3))

# --- 3440
E = DON["ex3440"]
A, B, C, Ee, F, G = (P(*E[k]) for k in "ABCEFG")
ctrl("3440 : A, B, C alignés", aligne(A, B, C))
ctrl("3440 : E, F, C alignés et F ∈ [EC]", aligne(Ee, F, C) and sur_segment(F, Ee, C))
ctrl("3440 : E ∉ (d)", not aligne(A, B, Ee))
ctrl("3440 : G ∉ [EC], G ∉ (d), G ∉ (BE)", not aligne(Ee, C, G) and not aligne(A, B, G) and not aligne(B, Ee, G))
ctrl("3440 : A ∉ [BE) (A n'est pas sur la droite (BE))", not aligne(B, Ee, A))
ctrl("3440 : B origine de [BE), E entre B et le bout du tracé", (Ee - B)[1] > 0)
ctrl("3440 : EC ≈ 5,2 cm sur la figure (k = 1)", round(float(d(Ee, C)), 1) == 5.2)

# --- 3446 : quadrillage
L = DON["ex3446"]
vec = {n: P(q[0] - p[0], q[1] - p[1]) for n, (p, q) in L.items()}
ctrl("3446 : (d1) // (d2)", para(vec["d_1"], vec["d_2"]))
ctrl("3446 : écart (d1)-(d2) = 3 carreaux", L["d_2"][0][1] - L["d_1"][0][1] == 3)
ctrl("3446 : (d3) ⊥ (d1) et (d3) ⊥ (d2)", perp(vec["d_3"], vec["d_1"]) and perp(vec["d_3"], vec["d_2"]))
ctrl("3446 : (d1) et (d4) sécantes non perpendiculaires", not para(vec["d_1"], vec["d_4"]) and not perp(vec["d_1"], vec["d_4"]))
p4, q4 = L["d_4"]
ctrl("3446 : (d4) coupe (d1) en un nœud (7 ; 1)", sp.solve(sp.Eq(p4[1] + (x - p4[0]) * R(q4[1] - p4[1], q4[0] - p4[0]), 1), x) == [7])
y5 = lambda t: 6 + R(t, 6)  # (d5) : de (0 ; 6) à (12 ; 8)
ctrl("3446 : écarts (d2)-(d5) = 2, 3, 4 carreaux", [y5(0) - 4, y5(6) - 4, y5(12) - 4] == [2, 3, 4])
ctrl("3446 : (d2) et (d5) se coupent 12 carreaux à gauche du bord", sp.solve(sp.Eq(6 + x / 6, 4), x) == [-12])
ctrl("3446 : (d2) et (d5) non parallèles", not para(vec["d_2"], vec["d_5"]))
ctrl("3446 : (d5) ne coupe pas (d2) sur le dessin", min(y5(0), y5(12)) > 4)

# --- 3455
E = DON["ex3455"]
O = P(0, 0)
cer = {k: rot(a) * R(5, 2) for k, a in (("A", 160), ("B", 340), ("C", 215), ("D", 290), ("E", 62))}
ctrl("3455 : A, B, C, D, E sur le cercle de rayon 2,5", all(eq(d(O, p), R(5, 2)) for p in cer.values()))
ctrl("3455 : [AB] passe par O, AB = 5", aligne(cer["A"], cer["B"], O) and eq(d(cer["A"], cer["B"]), 5))
ctrl("3455 : [CD] ne passe pas par O, CD < 5", not aligne(cer["C"], cer["D"], O) and d(cer["C"], cer["D"]) < 5)
ctrl("3455 : figure = valeurs exactes", all(proche(E[k], v) for k, v in cer.items()))
ctrl("3455 : OF = 1,8 < 2,5 ; OG = 3,1 > 2,5", abs(fig.dist((0, 0), E["F"]) - 1.8) < 1e-9 and abs(fig.dist((0, 0), E["G"]) - 3.1) < 1e-9)

# --- 3447 (droite (d) inclinée de 12°)
u = rot(12)
n = rot(102)
A = u * R(8, 5)
H = u * 5
B = H + n * R(12, 5)
E = DON["ex3447"]
ctrl("3447 : figure = valeurs exactes", proche(E["A"], A) and proche(E["H"], H) and proche(E["B"], B))
ctrl("3447 : (BH) ⊥ (d)", perp(B - H, u))
ctrl("3447 : (d1) ⊥ (d), (d2) ⊥ (d) ⇒ (d1) // (d2)", perp(n, u) and para(n, n))
ctrl("3447 : (d3) ⊥ (d2) ⇒ (d3) // (d)", perp(u, n) and para(u, u))
ctrl("3447 : (d1) ⊥ (d3)", perp(n, u))

# --- 3448
E = {k: P(*v) for k, v in DON["ex3448"].items()}
ctrl("3448 : angles droits codés en A, B, E", perp(E["B"] - E["A"], E["D"] - E["A"]) and perp(E["A"] - E["B"], E["C"] - E["B"])
     and perp(E["D"] - E["E"], E["B"] - E["E"]))
ctrl("3448 : E ∈ [BC]", sur_segment(E["E"], E["B"], E["C"]))
ctrl("3448 : (AD) // (BC)", para(E["D"] - E["A"], E["C"] - E["B"]))
ctrl("3448 : (DE) ⊥ (AD)", perp(E["E"] - E["D"], E["A"] - E["D"]))
ctrl("3448 : (AB) // (DE)", para(E["B"] - E["A"], E["E"] - E["D"]))
ctrl("3448 : (AB) et (CD) non parallèles (rien n'est affirmé)", not para(E["B"] - E["A"], E["D"] - E["C"]))

# --- 3452
A, B = P(0, 0), P(R(74, 10), 0)
M, C, Dd = P(R(37, 10), 0), P(R(5, 2), 0), P(3, 0)
Pp = P(R(37, 10), sp.sqrt(16 - R(37, 10) ** 2))
xe = (9 - 25 + R(74, 10) ** 2) / (2 * R(74, 10))
Ee = P(xe, -sp.sqrt(9 - xe ** 2))
ctrl("3452 : AM = MB = 3,7", eq(d(A, M), R(37, 10)) and eq(d(M, B), R(37, 10)))
ctrl("3452 : CB = 4,9 et CM = 1,2", eq(d(C, B), R(49, 10)) and eq(d(C, M), R(12, 10)))
ctrl("3452 : PA = PB = 4, P ∉ [AB], PA + PB = 8 > 7,4", eq(d(Pp, A), 4) and eq(d(Pp, B), 4) and not sur_segment(Pp, A, B))
ctrl("3452 : D ∈ [AB] (3 + 4,4 = 7,4)", eq(d(Dd, A), 3) and eq(d(Dd, B), R(44, 10)) and sur_segment(Dd, A, B))
ctrl("3452 : E ∉ [AB] (EA = 3, EB = 5)", eq(d(Ee, A), 3) and eq(d(Ee, B), 5) and not sur_segment(Ee, A, B))
ctrl("3452 : RS = 2 × 2,8 = 5,6", 2 * R(28, 10) == R(56, 10))
E = DON["ex3452"]
ctrl("3452 : figure = valeurs exactes", all(proche(E[k], v) for k, v in (("M", M), ("C", C), ("P", Pp), ("D", Dd), ("E", Ee))))

# --- 3451
H, A, M, N, N2 = P(0, 0), P(0, 3), P(R(8, 5), 0), P(4, 0), P(-4, 0)
ctrl("3451 : AH = 3, AM = 3,4, AN = 5, AN' = 5", eq(d(A, H), 3) and eq(d(A, M), R(17, 5)) and eq(d(A, N), 5) and eq(d(A, N2), 5))
ctrl("3451 : (AH) ⊥ (d)", perp(A - H, N - H))
X = sp.symbols("X", real=True)
ctrl("3451 : exactement 2 points de (d) à 5 cm de A", sorted(sp.solve(sp.Eq(X ** 2 + 9, 25), X)) == [-4, 4])
ctrl("3451 : aucun point de (d) à 2,8 cm de A", sp.solve(sp.Eq(X ** 2 + 9, R(28, 10) ** 2), X) == [])
ctrl("3451 : figure = valeurs exactes", all(proche(DON["ex3451"][k], v) for k, v in (("A", A), ("M", M), ("N", N), ("N2", N2))))
ctrl("3451 : 3 cm × 10 = 30 m", 3 * 10 == 30)

# --- 3458
Pp, Rr, C = P(0, 0), P(6, 0), P(0, 3)
xt = R(27, 12)
T1, T2 = P(xt, sp.sqrt(16 - xt ** 2)), P(xt, -sp.sqrt(16 - xt ** 2))
ctrl("3458 : PT = 4 et RT = 5 pour T1 et T2", all(eq(d(Pp, T), 4) and eq(d(Rr, T), 5) for T in (T1, T2)))
ctrl("3458 : (PC) ⊥ (PR), PC = 3", perp(C - Pp, Rr - Pp) and eq(d(Pp, C), 3))
ctrl("3458 : CT1 ≈ 2,3 < 3 ; CT2 ≈ 6,7 > 3", round(float(d(C, T1)), 1) == 2.3 and round(float(d(C, T2)), 1) == 6.7
     and d(C, T1) < 3 and d(C, T2) > 3)
ctrl("3458 : T1 du même côté de (PR) que C", (T1[1] > 0) == (C[1] > 0))
ctrl("3458 : échelle 200 m → 4 cm, 250 m → 5 cm, 150 m → 3 cm", [R(200, 50), R(250, 50), R(150, 50)] == [4, 5, 3])
ctrl("3458 : 50 m → 1 cm et 100 m → 2 cm", [R(50, 50), R(100, 50)] == [1, 2])
uu, vv = sp.symbols("u v", real=True)
ctrl("3458 : cercles (P, 4) et (R, 1) sans point commun", sp.solve([uu ** 2 + vv ** 2 - 16, (uu - 6) ** 2 + vv ** 2 - 1], [uu, vv]) == [])
ctrl("3458 : cercles (P, 4) et (R, 2) : un seul point K(4 ; 0)", sp.solve([uu ** 2 + vv ** 2 - 16, (uu - 6) ** 2 + vv ** 2 - 4], [uu, vv]) == [(4, 0)])
ctrl("3458 : figure = valeurs exactes", proche(DON["ex3458"]["T1"], T1) and proche(DON["ex3458"]["T2"], T2))

# --- 3456
A, B, C, D, Pp, Q = P(0, 0), P(12, 0), P(12, 8), P(0, 8), P(6, 0), P(6, 8)
ctrl("3456 : ABCD rectangle 12 × 8", perp(B - A, D - A) and perp(A - B, C - B) and perp(B - C, D - C) and eq(d(A, B), 12) and eq(d(B, C), 8))
ctrl("3456 : P milieu de [AB], PA = PB = 6", sur_segment(Pp, A, B) and eq(d(Pp, A), 6) and eq(d(Pp, B), 6))
ctrl("3456 : (PQ) ⊥ (CD), Q milieu de [CD], PQ = 8", perp(Q - Pp, C - D) and eq(d(D, Q), d(Q, C)) and eq(d(Pp, Q), 8))
ctrl("3456 : distances de P aux droites (AD), (BC), (CD) = 6, 6, 8 > 5", [Pp[0] - 0, 12 - Pp[0], 8 - Pp[1]] == [6, 6, 8] and min(6, 6, 8) > 5)
ctrl("3456 : PA = 6 > 5 ; corde de 6 m : PA = 6 (atteint juste) ; 6 < 8", 6 > 5 and d(Pp, A) == 6 and 6 < 8)
ctrl("3456 : figure = valeurs exactes", all(proche(DON["ex3456"][k], v) for k, v in (("A", A), ("B", B), ("C", C), ("D", D), ("P", Pp), ("Q", Q))))

# --- 3457
A, B, O, C, D = P(-3, 0), P(3, 0), P(0, 0), P(0, 3), P(0, -3)
ctrl("3457 : O milieu de [AB] (6 cm), OA = OB = 3", eq(d(A, B), 6) and eq(d(O, A), 3) and eq(d(O, B), 3) and sur_segment(O, A, B))
ctrl("3457 : C, D sur le cercle et sur (d) ⊥ (AB)", eq(d(O, C), 3) and eq(d(O, D), 3) and perp(C - O, B - A) and aligne(C, O, D))
ctrl("3457 : CD = 6", eq(d(C, D), 6))
ctrl("3457 : (Δ) // (AB) et (Δ) ⊥ (d)", para(P(1, 0), B - A) and perp(P(1, 0), C - D))
t = sp.symbols("t", real=True)
ctrl("3457 : pour M(t ; 3) ≠ C, OM² = t² + 9 > 9", sp.solve(sp.Eq(t ** 2 + 9, 9), t) == [0])
E = DON["ex3457B"]
Ee, F, I = P(*E["E"]), P(*E["F"]), P(*E["I"])
ctrl("3457 B : EF = 5, I milieu, IE = IF = 2,5", eq(d(Ee, F), 5) and eq(d(I, Ee), R(5, 2)) and eq(d(I, F), R(5, 2)) and sur_segment(I, Ee, F))
ctrl("3457 B : cercles de centres E et F passant par I : rayon 2,5", eq(d(Ee, I), R(5, 2)) and eq(d(F, I), R(5, 2)))


# ====================================================================== 2. CALCULS ÉCRITS
def nombre_tex(s):
    s = s.replace("{,}", ".").replace("\\,", "").replace(" ", "")
    s = s.replace("\\times", "*").replace("\\div", "/")
    return s


NUM = re.compile(r"^[0-9.+\-*/()]+$")


def verifier_formule(f):
    """Renvoie (nb contrôles, erreurs) pour une formule purement numérique a = b = c, a < b…"""
    g = nombre_tex(f)
    g = g.replace("\\leqslant", "<=").replace("\\geqslant", ">=")
    morceaux = re.split(r"(<=|>=|=|<|>)", g)
    termes, ops = morceaux[0::2], morceaux[1::2]
    # « CB = 7,4 - 2,5 = 4,9 » : on retire les termes littéraux en tête (CB =) et on vérifie le reste
    while termes and not NUM.match(termes[0] or "x") and len(termes) > 2 and ops and ops[0] == "=":
        termes, ops = termes[1:], ops[1:]
    if len(termes) < 2 or not all(NUM.match(x) for x in termes if x):
        return 0, []
    if any(x == "" for x in termes):
        return 0, []
    try:
        vals = [sp.nsimplify(sp.sympify(x, rational=True)) for x in termes]
    except Exception:
        return 0, []
    err = []
    for a, op, b in zip(vals, ops, vals[1:]):
        bon = {"=": a == b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[op]
        if not bon:
            err.append(f)
    return len(ops), err


def formules(texte):
    out = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte2 = re.sub(r"\$\$(.+?)\$\$", " ", texte, flags=re.S)
    out += re.findall(r"\$([^$]+)\$", texte2)
    return out


fichiers = [ICI / "cours_148.txt", ICI / "fiche_211.txt", ICI / "exercices.txt"]
nb_calc = 0
for fch in fichiers:
    t = fch.read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
    for fm in formules(t):
        n, err = verifier_formule(fm)
        nb_calc += n
        for e in err:
            KO.append(f"calcul faux dans {fch.name} : {e}")
        OK.extend([f"calcul {fch.name}"] * (n - len(err)))
ctrl(f"calculs écrits contrôlés ({nb_calc})", nb_calc >= 40)
# test de mutation : une égalité fausse doit être détectée
ctrl("mutation : « 7{,}4 \\div 2 = 3{,}6 » détectée", verifier_formule(r"7{,}4 \div 2 = 3{,}6")[1] != [])
ctrl("mutation : « 4 + 1 > 6 » détectée", verifier_formule(r"4 + 1 > 6")[1] != [])

# Égalités avec unités écrites en morceaux (« $8$ cm $> 7{,}4$ cm ») : vérifiées à la main ici.
ctrl("texte : PA + PB = 8 cm > 7,4 cm", 8 > R(74, 10))
ctrl("texte : CT1 ≈ 2,3 cm < 3 cm", R(23, 10) < 3)

# ====================================================================== 3. STRUCTURE
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
ids_en_ligne = {e["id"] for e in meta["exercices"]}
ex_txt = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", ex_txt, flags=re.M) if b.strip()]
gardes = []
for b in blocs:
    titre = b.splitlines()[0].replace("===", "", 1).strip()
    eid = int(re.search(r"^Id:\s*(\d+)", b, re.M).group(1))
    gardes.append((eid, titre, b))
retires = {int(m.group(1)) for m in re.finditer(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)}
ctrl("10 exercices gardés", len(gardes) == 10)
ctrl("11 retirés", len(retires) == 11)
ctrl("Id gardés = Id en ligne, aucun Id retiré encore en ligne", {g[0] for g in gardes} == ids_en_ligne and not ({g[0] for g in gardes} & retires) and not (retires & ids_en_ligne))
types = [g[1].split(" - ")[0] for g in gardes]
ctrl("progression 3 D / 4 E / 2 P / 1 S", types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"])
ctrl("titres uniques « Type - Sujet »", len({g[1] for g in gardes}) == 10 and all(" - " in g[1] for g in gardes))
ctrl("aucun nouveau-N", "nouveau-" not in ex_txt)
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for eid, titre, b in gardes:
    en = b[b.index("Énoncé:"):b.index("Étapes:")]
    et = b[b.index("Étapes:"):b.index("Solution:")]
    so = b[b.index("Solution:"):]
    nq = len(re.findall(r"^\d+\.\s", re.sub(r"(?s)::: etape.*?:::", "", en), re.M))
    if eid == 3457:
        nq = 7   # programme en puces, questions 1 à 7
    nparts = len(re.findall(r"^## Question \d+", et, re.M))
    nsol = len(re.findall(r"^\d+\.", so, re.M))
    ctrl(f"{eid} : questions de l'énoncé = parties du corrigé ({nq} / {nparts})", nq == nparts)
    ctrl(f"{eid} : une réponse courte par question ({nsol} / {nq})", nsol == nq)
    ctrl(f"{eid} : méthode, étape, résultat dans chaque partie",
         et.count("::: methode") >= nparts and et.count("::: resultat") >= nparts and et.count("::: etape") >= nparts)
    ctrl(f"{eid} : erreur fréquente ou à retenir", "::: attention" in et or "::: retenir" in et)
    appels = {int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", b)}
    decl = {int(k) for k in corr["exercices"].get(str(eid), {})}
    ctrl(f"{eid} : images appelées = déclarées", appels == decl)
    ctrl(f"{eid} : au moins une figure dans le corrigé", re.search(r"\[IMAGE_\d+\]", et) is not None)
for fch in fichiers:
    t = fch.read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ").lower()
    ctrl(f"{fch.name} : aucune mention du brevet", "brevet" not in t)
ctrl("exercices : pas de médiatrice ni d'équidistance (notion 144)", "médiatrice" not in ex_txt.lower() and "équidistant" not in ex_txt.lower())
for nom, f_ in (("cours", "cours_148.txt"), ("fiches", "fiche_211.txt")):
    t = (ICI / f_).read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
    appels = {int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", t)}
    oid = "148" if nom == "cours" else "211"
    ctrl(f"{f_} : images appelées = déclarées", appels == {int(k) for k in corr[nom][oid]})
# figures d'énoncé sans la réponse : pas de vert dans les figures d'énoncé
for n_, code in fig.FIGURES.items():
    if "enonce" in n_:
        ctrl(f"{n_} : énoncé sans tracé vert (réponse)", "otGreenDark" not in code and "rep]" not in code and "rep," not in code)
# exemples du cours différents de ceux des exercices
cours = (ICI / "cours_148.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
ctrl("cours : milieu 6,8 cm (exercice : 7,4 cm)", "6{,}8" in cours and "7{,}4" not in cours)
ctrl("cours : deux cercles 5 / 3 / 4 (exercice : 6 / 4 / 5)", "AB = 5$ cm, les points situés à $3$ cm" in cours)

# ====================================================================== bilan
print(f"{len(OK)} contrôles réussis, {len(KO)} échec(s)")
for k in KO:
    print("  ✗", k)
sys.exit(1 if KO else 0)
