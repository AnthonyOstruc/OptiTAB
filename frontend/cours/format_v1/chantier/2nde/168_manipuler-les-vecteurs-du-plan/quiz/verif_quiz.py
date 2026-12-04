# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Manipuler les vecteurs du plan » (mathématiques Seconde, notion 168).

Tout est recalculé en fractions exactes : vecteurs lus sur le quadrillage de la figure, propriétés générales
(parallélogramme, milieu, Chasles, règle du parallélogramme) testées sur 200 configurations de points tirés au
hasard, décomposition w = a·u + b·v (système résolu), distances, milieux, déterminants, paramètre de colinéarité,
sens des vecteurs colinéaires ; épreuve du drone (coordonnées, distances, quatrième sommet, point aux trois
quarts, alignement et position sur le segment, parallélisme) ; valeurs des figures relues dans POINTS ; données
absentes du cours, des exercices et de la fiche ; distracteurs = erreurs typiques.

    python verif_quiz.py
"""
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
random.seed(168)


def fr(x):
    return F(str(x)) if isinstance(x, float) else F(x)


def vec(a, b):
    return (fr(b[0]) - fr(a[0]), fr(b[1]) - fr(a[1]))


def add(*us):
    return (sum(fr(u[0]) for u in us), sum(fr(u[1]) for u in us))


def mul(k, u):
    return (F(k) * u[0], F(k) * u[1])


def mil(a, b):
    return ((fr(a[0]) + fr(b[0])) / 2, (fr(a[1]) + fr(b[1])) / 2)


def det(u, v):
    return F(u[0]) * F(v[1]) - F(v[0]) * F(u[1])


def n2(u):
    return F(u[0]) ** 2 + F(u[1]) ** 2


def alea():
    return (F(random.randint(-40, 40), random.randint(1, 6)), F(random.randint(-40, 40), random.randint(1, 6)))


def couple(v):
    def t(x):
        x = F(x)
        if x.denominator == 1:
            return str(x.numerator)
        return f"{float(x):g}".replace(".", "{,}")
    return f"$({t(v[0])}\\,;{t(v[1])})$"


def tirages(n=200):
    return [tuple(alea() for _ in range(4)) for _ in range(n)]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_224.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_138.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V", "VI")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les six parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(V.QUIZ["parties"]), "l'épreuve a une question dans chaque partie")
for c in ("(-3\\,;5)", "(2\\,;-7)", "(6\\,;-1)", "(8\\,;-3)", "(5\\,;-2)", "(-2\\,;-1)", "(8\\,;6)", "(m\\,;6)",
          "(-2\\,;1)", "(4\\,;9)", "(10\\,;1)", "(7\\,;13)", "(2\\,;-1)", "(-1\\,;-5)", "(14\\,;-5)", "(-0{,}5\\,;-1)", "(4\\,;-6)", "(3\\,;6)"):
    V.ok(c.lower() not in tout, f"les coordonnées {c} sont absentes du cours, des exercices et de la fiche")
for mot in ("drone", "pylône", "livraison", "klmn", "rstu", "efg", "-\\dfrac{3}{4}", "-\\frac{3}{4}", "-\\dfrac{1}{2}\\vec"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for nom in ("a1_enonce", "a5_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom], f"{nom} : énoncé sans vert")
V.ok(not any(s in FIG["ex_enonce"] for s in ("(6", "12", "D(", "M(", "Q(")), "ex_enonce : points E, L, B et trajet seulement")
V.ok(not any(s in FIG["a5_enonce"] for s in ("Stealth", "overrightarrow")), "a5_enonce : le parallélogramme, sans vecteur")

# ================================================================ quiz 1
V.titre("Quiz 1 : égalité de vecteurs et somme")
A1 = POINTS["a1"]
u = A1["u"]
V.ok(u == (3, 2) and A1["a"] == u and A1["b"] == mul(-1, u) and A1["c"] == mul(2, u)
     and n2(A1["d"]) == n2(u) and det(A1["d"], u) != 0, "a1 : figure lue : a = u, b = −u, c = 2u, d même norme √13, autre direction")
V.cle(Q["a1"], [A1[n] == u for n in "abcd"])
V.ok(all(FM.A1[n][0] != FM.A1["u"][0] for n in "abcd"), "a1 : chaque vecteur a une autre origine que u")
ok2 = True
for R, S, U, _ in tirages():
    T = add(S, U, mul(-1, R))           # [RT] et [SU] de même milieu
    ok2 &= mil(R, T) == mil(S, U) and vec(R, S) == vec(U, T) and vec(R, S) != vec(T, U)
V.vf(Q["a2"], ok2)
A2 = POINTS["a2"]
V.ok(mil(A2["R"], A2["T"]) == mil(A2["S"], A2["U"]) and vec(A2["R"], A2["S"]) == vec(A2["U"], A2["T"]),
     "a2_corrige : RSTU dessiné est bien un parallélogramme (diagonales de même milieu)")
ks = set()
for A, B, C, _ in tirages():
    I = mil(B, C)
    s_ = add(vec(A, B), vec(A, C))
    ai = vec(A, I)
    ks.add(s_[0] / ai[0] if ai[0] else s_[1] / ai[1])
V.ok(ks == {2}, "a3 : AB + AC = 2 AI sur 200 triangles")
V.saisies(Q["a3"], 2, 0)
P3 = POINTS["a3"]
V.ok(all(abs(float(a_) - float(b_)) < 1e-9 for a_, b_ in zip(P3["D"], add(FM.A3["B"], vec(FM.A3["A"], FM.A3["C"])))) and abs(P3["AD_sur_AI"] - 2) < 1e-12,
     "a3_corrige : D = quatrième sommet de ABDC et AD = 2 AI")
ok4 = True
for E, Fp, G, _ in tirages():
    cand = {"EG": vec(E, G), "GF": vec(G, Fp), "0": (0, 0), "FG": vec(Fp, G)}
    expr = [add(vec(E, Fp), vec(Fp, G)), add(vec(E, Fp), mul(-1, vec(E, G))),
            add(vec(G, E), vec(E, Fp), vec(Fp, G)), add(vec(Fp, E), mul(-1, vec(G, E)))]
    ok4 &= [[e == c for c in cand.values()] for e in expr] == [[i == j for j in range(4)] for i in range(4)]
V.ok(ok4 and Q["a4"]["droite"] == ["$\\overrightarrow{EG}$", "$\\overrightarrow{GF}$", "$\\vec{0}$", "$\\overrightarrow{FG}$"],
     "a4 : EG, GF, 0, FG (dans l'ordre), et chaque expression n'est égale qu'à son vecteur (200 triangles)")
res5 = None
for K, L, N, _ in tirages():
    M = add(L, N, mul(-1, K))
    O = mil(K, M)
    t = [vec(K, L) == vec(N, M), add(vec(K, L), vec(K, N)) == vec(K, M), add(vec(O, K), vec(O, M)) == (0, 0),
         vec(K, L) == vec(M, N), add(vec(L, K), vec(L, M)) == vec(K, M)]
    res5 = t if res5 is None else [x and y for x, y in zip(res5, t)]
V.cle(Q["a5"], res5)
P5 = FM.A5
V.ok(add(P5["L"], P5["N"], mul(-1, P5["K"])) == tuple(fr(x) for x in P5["M"]), "a5_enonce : KLMN dessiné est bien un parallélogramme")

# ================================================================ quiz 2
V.titre("Quiz 2 : produit par un réel et coordonnées")
t = F(-3, 4)
V.cle(Q["b1"], [t < 0 and abs(t) == F(3, 4), 0 < t < 1, t > 1, False])
V.ok(POINTS["b1"] == {"A": 0, "B": 4, "M": -3} and F(-3 - 0, 4 - 0) == t, "b1_corrige : M à −3 graduations, B à 4")
k = F(-1, 2)
V.vf(Q["b2"], k < 0 and abs(k) == F(1, 2))
V.ok(POINTS["b2"] == (4, 2), "b2_corrige : longueurs 4 et 2")
uu, vv, ww = (2, 1), (-1, 3), (8, -3)
dd = det(uu, vv)
a = det(ww, vv) / dd
b = det(uu, ww) / dd
V.ok((a, b) == (3, -2) and add(mul(a, uu), mul(b, vv)) == ww, "b3 : w = 3u − 2v (système résolu par Cramer)")
V.saisies(Q["b3"], a, 0)
P3b = POINTS["b3"]
V.ok(P3b["w"] == ww and P3b["chaine"][3] == mul(3, uu), "b3_corrige : 3u puis −2v bout à bout mènent à w")
P, Qp = (-3, 5), (2, -7)
pq = vec(P, Qp)
V.ok(pq == (5, -12) and n2(pq) == 169 and mil(P, Qp) == (F(-1, 2), -1) and n2(vec(mil(P, Qp), P)) * 4 == 169,
     "b4 : PQ(5 ; −12), 25 + 144 = 169, PQ = 13, milieu (−0,5 ; −1) à 6,5 de P")
et = Q["b4"]["etapes"]
V.ok(len(et) == 5 and "(5\\,;-12)" in et[0] and "144" in et[1] and "169" in et[2] and "= 13" in et[3] and "6{,}5" in et[4],
     "b4 : les 5 étapes dans l'ordre du calcul")
V.ok(POINTS["b4"]["PQ"] == 13 and POINTS["b4"]["IP"] == 6.5, "b4_corrige : PQ = 13, IP = 6,5")
u5, v5 = (6, -1), (-2, 3)
V.cle(Q["b5"], [add(u5, v5) == (4, 2), add(mul(2, u5), mul(-1, v5)) == (14, -5), n2(u5) == 37,
                n2(add(u5, v5)) == (37 ** 0.5 + 13 ** 0.5) ** 2, mul(-1, v5) == (-2, -3)])
V.ok(n2(add(u5, v5)) == 20 and n2(v5) == 13 and POINTS["b5"]["S"] == (4, 2), "b5 : ‖u + v‖ = √20, ‖v‖ = √13")

# ================================================================ quiz 3
V.titre("Quiz 3 : déterminant et réflexes")
d1 = det((5, -2), (3, 4))
V.cle(Q["c1"], [int(c.strip("$")) == d1 for c in Q["c1"]["choix"]])
V.ok(d1 == 26 == POINTS["c1"] and 20 - 6 == 14 and 5 * 3 + (-2) * 4 == 7, "c1 : 26 ; distracteurs 14, −26, 7")
R2, S2, T2 = (-2, -1), (1, 1), (8, 6)
d2 = det(vec(R2, S2), vec(R2, T2))
V.vf(Q["c2"], d2 == 0)
V.ok(d2 == 1 and abs(POINTS["c2"]["y8"] - 17 / 3) < 1e-12, "c2 : déterminant 1 ; (RS) passe à 17/3 en x = 8")
m = F(2 * 6, 3)
V.ok(det((m, 6), (2, 3)) == 0 and m == 4 and det((9, 6), (2, 3)) != 0, "c3 : 3m − 12 = 0, m = 4 ; m = 9 (produits mal croisés) faux")
V.saisies(Q["c3"], m, 0)
V.ok(POINTS["c3"] == ((4, 6), (2, 3)), "c3_corrige : u(4 ; 6) = 2 v(2 ; 3)")


def nature(u, v):
    if u == (0, 0) or v == (0, 0):
        return "colinéaires, car l'un des deux est nul"
    if det(u, v) != 0:
        return "non colinéaires"
    kk = F(v[0], u[0]) if u[0] else F(v[1], u[1])
    return "colinéaires, de même sens" if kk > 0 else "colinéaires, de sens contraires"


V.ok([nature(u_, v_) for u_, v_ in FM.C4] == Q["c4"]["droite"] and POINTS["c4"] == [0, 0, 5, 0]
     and [couple(u_)[1:-1] for u_, _ in FM.C4[:3]] == [g.split("$")[1].replace("\\vec{u}\\,", "") for g in Q["c4"]["gauche"][:3]],
     "c4 : sens contraires, même sens, non colinéaires, l'un est nul (dans l'ordre)")
# c5 : vérités testées sur des points tirés au hasard et contre-exemples
al = True
for A, B, _, _ in tirages():
    C = add(A, mul(F(random.randint(-9, 9), 4), vec(A, B)))   # AC colinéaire à AB
    al &= det(vec(A, B), vec(A, C)) == 0 and det(vec(B, A), vec(B, C)) == 0
contre_conf = ((0, 0), (1, 1), (2, 2), (3, 3))          # det nul et droites confondues
A_, B_ = (1, 2), (4, 7)
ok_par = True
for A, B, D_, _ in tirages():
    C = add(D_, vec(A, B))                              # AB = DC
    ok_par &= mil(A, C) == mil(B, D_)
V.cle(Q["c5"], [al, det(vec(*contre_conf[:2]), vec(*contre_conf[2:])) != 0,
                (F(A_[0] - B_[0]), F(A_[1] - B_[1])) == vec(A_, B_), n2((3, 4)) == n2((5, 0)) and (3, 4) == (5, 0), ok_par])
V.ok(det(vec(*contre_conf[:2]), vec(*contre_conf[2:])) == 0 and det(vec(contre_conf[0], contre_conf[1]), vec(contre_conf[0], contre_conf[2])) == 0,
     "c5 : contre-exemple, droites (AB) et (CD) confondues avec un déterminant nul")
V.ok(POINTS["c5"] == [True, False, False, False, True], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : le drone de livraison")
Dr = POINTS["drone"]
E, L, B = Dr["E"], Dr["L"], Dr["B"]
V.ok((E, L, B) == ((-2, 1), (4, 9), (10, 1)) and FM.DR == {"E": E, "L": L, "B": B}, "E(−2 ; 1), L(4 ; 9), B(10 ; 1) dessinés")
EL, LB = vec(E, L), vec(L, B)
V.ok([couple(v) for v in ((6, 8), (-6, -8), (2, 10), (8, 6))] == Q["x1"]["choix"], "x1 : choix lus")
V.cle(Q["x1"], [v == EL for v in ((6, 8), (-6, -8), (2, 10), (8, 6))])
V.ok(add(E, L) == (2, 10) and vec(L, E) == (-6, -8), "x1 : distracteurs E + L et LE")
V.vf(Q["x2"], n2(EL) == 100)
EB = add(EL, LB)
V.ok(EB == vec(E, B) == (12, 0) and n2(EB) == 144 and n2(LB) == 100, "x3 : EL + LB = EB(12 ; 0), EB = 12, trajet 10 + 10 = 20")
V.saisies(Q["x3"], 12, 0)
D = add(B, mul(-1, EL))
dch = [(4, -7), (16, 9), (-8, 9), (4, 7)]
V.ok([couple(v).replace("$(", "$D(") for v in dch] == Q["x4"]["choix"], "x4 : choix lus")
V.cle(Q["x4"], [vec(v, B) == EL for v in dch])
V.ok(D == (4, -7) == Dr["D"] and mil(E, B) == mil(L, D) == (4, 1) and add(B, EL) == (16, 9) and POINTS["x4"] == ((4, 1), (4, 1)),
     "x4 : D(4 ; −7), diagonales de même milieu (4 ; 1) ; distracteur BD = EL → (16 ; 9)")
M = add(E, mul(F(3, 4), EL))
mch = [(F(5, 2), 7), (F(9, 2), 6), (3, F(27, 4)), (1, 5)]
V.ok([couple(v).replace("$(", "$M(") for v in mch] == Q["x5"]["choix"], "x5 : choix lus")
V.cle(Q["x5"], [v == M for v in mch])
V.ok(Dr["M"] == M and mul(F(3, 4), EL) == mch[1] and mul(F(3, 4), L) == mch[2] and mil(E, L) == mch[3],
     "x5 : M(2,5 ; 7) ; distracteurs EM, 3/4 de L, milieu")
EQ = vec(E, Dr["Q"])
kq = EQ[0] / EL[0]
V.ok(det(EL, EQ) == 0 and kq == F(3, 2) and EQ == mul(kq, EL), "x6 : Q aligné, EQ = 3/2 EL")
V.vf(Q["x6"], det(EL, EQ) == 0 and 0 <= kq <= 1)
RS, ER = vec(Dr["R"], Dr["S"]), vec(E, Dr["R"])
V.ok(det(EL, RS) == 0 and det(EL, ER) == -44 and EL == mul(-2, RS), "x7 : det(EL, RS) = 0, det(EL, ER) = −44, EL = −2 RS")
V.cle(Q["x7"], [det(EL, RS) == 0 and det(EL, ER) != 0, det(EL, RS) == 0 and det(EL, ER) == 0, det(EL, RS) != 0, False])
V.ok(abs(POINTS["x7"][0] + 5) < 1e-12 and abs(POINTS["x7"][1] - 9) < 1e-12, "x7_corrige : les droites tracées passent par S et L")
V.cle(Q["x8"], [n2(EB) == 400, EL == (F(4 - (-2)), F(9 - 1)), det(EL, EQ) == 0 and 0 <= kq <= 1,
                vec(E, L) == vec(D, B) and mil(E, B) == mil(L, D), EL == LB])
V.ok(POINTS["x8"] == [False, True, False, True, False] and n2(EL) == n2(LB), "x8_corrige : verdicts du tableau ; EL et LB de même norme")

V.fin()
