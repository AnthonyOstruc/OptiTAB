# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Logique et raisonnement » (notion 570).

Ensembles recalculés en Python (diviseurs, cartes de 1 à 36, produit cartésien), intervalles et complémentaires
lus dans les écritures proposées puis comparés avec sympy, négations contrôlées sur tous les modèles finis
(tables de vérité, toutes les fonctions d'un petit domaine, tous les sous-ensembles), implications testées sur
des milliers d'entiers ou de réels, identités et discriminant avec sympy ; figures relues (POINTS) ; énoncé sans vert ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from itertools import chain, combinations, product
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
x, m, k = sp.symbols("x m k")


def entiers(s):
    return [int(t) for t in re.findall(r"-?\d+", s)]


def intervalle(s):
    r"""Lit « {]}{-\infty}\,;1] \cup {]}9\,;+\infty{[} » (écriture du quiz) et renvoie l'ensemble sympy."""
    s = s.strip("$").replace("{", "").replace("}", "").replace(r"\,", "").replace(" ", "")
    s = s.replace(r"-\infty", "-oo").replace(r"+\infty", "oo")
    res = sp.EmptySet
    for morceau in s.split(r"\cup"):
        g, a, b, d = morceau[0], *morceau[1:-1].split(";"), morceau[-1]
        a, b = sp.sympify(a), sp.sympify(b)
        res = res | sp.Interval(a, b, left_open=(g == "]"), right_open=(d == "["))
    return res


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_572.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_510.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and f"## {romains[-1]}." in cours
     and "## VIII." not in cours, "parties = titres du cours (I à VII)")
for mot in ("immeuble", "balcon", "musée", "gratuit", "quatre faces", "se termine par", "6x + m", "3n + 1", "(x + 2)^2",
            "{7}{12}", "diviseurs positifs de $18$", "[-2\\,;6[", "cartes", "plus grand entier", "x^3 \\ge x", "n^2 + 3n"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(not any(s in FIG["ex_enonce"] for s in ("otGreen", "legV", "otOrange", "otNavy!")), "grille des cartes de l'énoncé neutre")

# ================================================================ quiz 1
V.titre("Quiz 1 : ensembles")
D18 = {d for d in range(1, 19) if 18 % d == 0}
D24 = {d for d in range(1, 25) if 24 % d == 0}
ch = [set(entiers(c)) for c in Q["a1"]["choix"]]
V.ok(ch[1] == D18 | D24 and ch[2] == D18 - D24 and ch[3] == {max(D18 & D24)}, "a1 : distracteurs = A ∪ B, A privé de B, PGCD seul")
V.cle(Q["a1"], [c == D18 & D24 for c in ch])
V.ok(POINTS["a1"]["commun"] == sorted(D18 & D24) and POINTS["a1"]["seulA"] == sorted(D18 - D24)
     and POINTS["a1"]["seulB"] == sorted(D24 - D18), "a1 : figure (zones du diagramme)")
V.ok(all(f"${v}$" in FIG["a1_corrige"] for v in D18 | D24), "a1 : tous les diviseurs écrits dans la figure")


def decimal(fr):
    q = fr.denominator
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return q == 1


V.ok(decimal(Fr(5, 8)) and not decimal(Fr(1, 3)) and Fr(7, 12).denominator == 12, "a2 : critère des décimaux testé (5/8 oui, 1/3 non)")
V.vf(Q["a2"], decimal(Fr(7, 12)))
V.ok(str(sp.N(sp.Rational(7, 12), 8)).startswith("0.583333"), "a2 : 7/12 = 0,58333…")

nE, nB, nC, nBC = 48, 27, 19, 11
union = nB + nC - nBC
V.ok(union == 35 and nE - union == 13, "a3 : 27 + 19 − 11 = 35 ; 48 − 35 = 13")
V.saisies(Q["a3"], 13)
V.ok([union, nE - nB - nC, (nB - nBC) + (nC - nBC), nE - nBC] == [35, 2, 24, 37], "a3 : distracteurs 35 ; 2 ; 24 ; 37")
V.ok(POINTS["a3"] == {"B": 16, "BC": 11, "C": 8, "aucun": 13} and sum(POINTS["a3"].values()) == 48, "a3 : figure (16 + 11 + 8 + 13 = 48)")

I_, J_ = sp.Interval.Ropen(-2, 6), sp.Interval.Lopen(1, 9)
V.ok(intervalle(r"$[-2\,;6[$") == I_ and intervalle(r"${]}1\,;9]$") == J_, "a4 : lecteur d'intervalles testé sur I et J")
V.ok(r"$I = [-2\,;6[$" in Q["a4"]["enonce"] and r"$J = {]}1\,;9]$" in Q["a4"]["enonce"], "a4 : I et J dans l'énoncé")
attendus = [I_ & J_, I_ | J_, sp.S.Reals - I_, sp.S.Reals - J_]
lus = [intervalle(d) for d in Q["a4"]["droite"]]
for g, a, l_ in zip(Q["a4"]["gauche"], attendus, lus):
    V.ok(a == l_, f"a4 : {g} = {a}")
V.ok(len(set(lus)) == 4, "a4 : quatre ensembles distincts")
V.ok(POINTS["a4"]["inter"] == (1, 6) and POINTS["a4"]["union"] == (-2, 9), "a4 : figure")

Om = set(product("PF", range(1, 5)))
sousP = {("P", j) for j in range(1, 5)}
V.cle(Q["a5"], [len(Om) == 8, ("F", 3) in Om, (3, "F") in Om, sousP <= Om, len(Om) == 2 + 4])
V.ok(set(POINTS["a5"]["couples"]) == Om, "a5 : figure (8 couples)")

# ================================================================ quiz 2
V.titre("Quiz 2 : propositions, quantificateurs, implications")
n15 = 15
V.vf(Q["b1"], not (n15 % 3 == 0 or n15 % 5 == 0))
V.ok(POINTS["b1"]["table"] == [(p, q, p or q) for p, q in product((True, False), repeat=2)], "b1 : figure (table de vérité du « ou »)")

cas = list(product((True, False), repeat=2))  # (ouvert le lundi, gratuit)
neg = lambda o, g: not (o and g)  # noqa: E731
cands = [lambda o, g: (not o) or (not g), lambda o, g: (not o) and (not g), lambda o, g: o or g, lambda o, g: (not o) and g]
V.cle(Q["b2"], [all(c(o, g) == neg(o, g) for o, g in cas) for c in cands])
V.ok(sorted(POINTS["b2"]["cases_negation"]) == sorted((o, g) for o, g in cas if neg(o, g)) and len(POINTS["b2"]["cases_negation"]) == 3,
     "b2 : figure (trois cases vertes)")

dom, vals = range(3), (2, 3, 4)
fonctions = list(product(vals, repeat=len(dom)))
neg3 = lambda fv: not any(v > 3 for v in fv)  # noqa: E731
c3 = [lambda fv: all(v <= 3 for v in fv), lambda fv: any(v <= 3 for v in fv),
      lambda fv: all(v < 3 for v in fv), lambda fv: all(v > 3 for v in fv)]
V.cle(Q["b3"], [all(c(fv) == neg3(fv) for fv in fonctions) for c in c3])
V.ok(abs(POINTS["b3"]["max"] - 3) < 1e-9, "b3 : la courbe de la figure atteint 3 sans le dépasser")

N = range(0, 5001)
P5 = lambda n: str(n).endswith("5")  # noqa: E731
Q5 = lambda n: n % 5 == 0  # noqa: E731
imp = all(Q5(n) for n in N if P5(n))
rec = all(P5(n) for n in N if Q5(n))
contra = all(not P5(n) for n in N if not Q5(n))
V.ok(imp and not rec and contra and Q5(20) and not P5(20), "b4 : implication vraie, réciproque fausse (20), contraposée vraie")
V.ok("n'est pas un multiple de $5$" in Q["b4"]["choix"][2] and "ne se termine pas par $5$" in Q["b4"]["choix"][2], "b4 : contraposée bien écrite")
V.cle(Q["b4"], [imp, rec, contra, rec, imp])
V.ok(all(P5(v) for v in POINTS["b4"]["in"]), "b4 : les nombres verts (5, 15, 35) se terminent par 5")
O4, I4 = POINTS["b4"]["O"], POINTS["b4"]["I"]
de = lambda p, e: ((p[0] - e[0]) / e[2]) ** 2 + ((p[1] - e[1]) / e[3]) ** 2  # noqa: E731
V.ok(all(de(p, I4) < 0.6 for p in POINTS["b4"]["in"].values()), "b4 : nombres verts bien dans l'ellipse verte")
V.ok(all(Q5(v) and not P5(v) and de(p, O4) < 0.7 and de(p, I4) > 1.2 for v, p in POINTS["b4"]["out"].items()),
     "b4 : 10, 20, 40 dans l'ellipse bleue, hors de la verte")
V.ok(all(not Q5(v) and de(p, O4) > 1.1 for v, p in POINTS["b4"]["ext"].items()), "b4 : 7 et 12 hors des ellipses")

R = [i / 4 for i in range(-80, 81)]
suff = all(t >= 2 for t in R if t > 5)
nec = all(t > 5 for t in R if t >= 2)
V.ok(suff and not nec and 3 >= 2 and not 3 > 5 and POINTS["b5"]["contre"] == 3, "b5 : suffisante, pas nécessaire (contre-exemple 3)")
V.cle(Q["b5"], [suff and not nec, nec and not suff, suff and nec, not suff and not nec])

# ================================================================ quiz 3
V.titre("Quiz 3 : égalités, lettres, raisonnements")
eg = [((x - 3) * (x + 3), x ** 2 - 9), ((x - 3) ** 2, x ** 2 - 9), (x ** 2 - 9, sp.Integer(0)), (2 * (x + 3), 2 * x + 3)]
textes = [r"$(x - 3)(x + 3) = x^2 - 9$", r"$(x - 3)^2 = x^2 - 9$", r"$x^2 - 9 = 0$", r"$2(x + 3) = 2x + 3$"]
V.ok(Q["c1"]["choix"] == textes, "c1 : les choix correspondent aux égalités testées")
V.cle(Q["c1"], [sp.expand(a - b) == 0 for a, b in eg])
V.ok(sp.solve(sp.Eq(*eg[1]), x) == [3] and sorted(sp.solve(eg[2][0], x)) == [-3, 3] and sp.solve(sp.Eq(*eg[3]), x) == [],
     "c1 : (x − 3)² = x² − 9 ⇔ x = 3 ; x² − 9 = 0 ⇔ ±3 ; 2(x + 3) = 2x + 3 sans solution")
V.ok(all(POINTS["c1"]["valeurs"][v] == [(v - 3) * (v + 3), v * v - 9, (v - 3) ** 2] for v in (-2, 0, 1, 3)), "c1 : figure (tableau de valeurs)")

disc = (-6) ** 2 - 4 * 1 * m
sol = sp.solve(sp.Eq(disc, 0), m)
V.ok(sol == [9] and sp.factor(x ** 2 - 6 * x + 9) == (x - 3) ** 2, "c2 : Δ = 36 − 4m = 0 ⇔ m = 9 ; x² − 6x + 9 = (x − 3)²")
V.saisies(Q["c2"], 9)
V.ok(POINTS["c2"]["delta"] == {5: 16, 9: 0} and abs(POINTS["c2"]["sommet9"]) < 0.01, "c2 : figure (Δ = 16 pour m = 5 ; sommet sur l'axe pour m = 9)")

vals3 = [sp.Integer(-2), sp.Integer(-3), sp.Integer(0), sp.Rational(-1, 2), sp.Integer(-1)]
V.ok([c for c in Q["c3"]["choix"]] == [r"$x = -2$", r"$x = -3$", r"$x = 0$", r"$x = -\dfrac{1}{2}$", r"$x = -1$"], "c3 : choix lus")
V.cle(Q["c3"], [not ((v + 2) ** 2 > v ** 2) for v in vals3])
V.ok(sp.expand((x + 2) ** 2 - x ** 2) == 4 * x + 4 and sp.solve(4 * x + 4, x) == [-1], "c3 : (x + 2)² − x² = 4x + 4, nul en −1")
V.ok(POINTS["c3"] == {-3: False, -2: False, -1: False, -0.5: True, 0: True}, "c3 : figure (points verts = contre-exemples)")

V.ok(sp.expand(3 * (2 * k) + 1 - (2 * (3 * k) + 1)) == 0, "c4 : 3 × 2k + 1 = 2 × 3k + 1")
V.ok(all((3 * n + 1) % 2 == 1 for n in range(0, 10001, 2)) and all(n % 2 == 1 for n in range(10001) if (3 * n + 1) % 2 == 0),
     "c4 : implication et contraposée vérifiées jusqu'à 10 000")
V.ok("contraposée" in Q["c4"]["etapes"][0] and "n = 2k" in Q["c4"]["etapes"][1] and "6k + 1" in Q["c4"]["etapes"][2], "c4 : étapes dans l'ordre logique")
V.ok(POINTS["c4"] == {n: 3 * n + 1 for n in range(8)}, "c4 : figure")

V.ok((-2) ** 3 < -2 and all((n * n + 3 * n) % 2 == 0 for n in range(10001))
     and all(n % 2 == 0 for n in range(10001) if n ** 3 % 2 == 0), "c5 : les quatre exemples de rédaction sont justes")
V.ok(Q["c5"]["droite"] == ["Contre-exemple", "Disjonction des cas", "Contraposée", "Raisonnement par l'absurde"]
     and POINTS["c5"][:3] == ["Contre-exemple", "Disjonction des cas", "Contraposée"], "c5 : associations et figure")

# ================================================================ épreuve
V.titre("Épreuve : les cartes de 1 à 36")
E = set(range(1, 37))
A = {n for n in E if n % 4 == 0}
B = {n for n in E if n % 6 == 0}
V.ok(len(A) == 9 and len(B) == 6 and A & B == {12, 24, 36} and POINTS["x1"]["AB"] == [12, 24, 36], "x1 : 9 et 6 cartes ; A ∩ B = {12 ; 24 ; 36}")
chx = [set(entiers(c)) for c in Q["x1"]["choix"]]
V.ok(chx[2] == A | B and chx[1] == {24} and chx[3] == set(), "x1 : distracteurs A ∪ B, {24}, ∅")
V.cle(Q["x1"], [c == A & B for c in chx])
V.ok(len(A | B) == 12 and 9 + 6 - 3 == 12, "x2 : Card(A ∪ B) = 12")
V.saisies(Q["x2"], 12)
V.ok(POINTS["x2"]["seulA"] == sorted(A - B) and POINTS["x2"]["seulB"] == sorted(B - A), "x2 : figure (6 + 3 + 3)")
pc = Fr(len(E - (A | B)), len(E))
V.ok(pc == Fr(2, 3) and len(POINTS["x3"]["complementaire"]) == 24, "x3 : 24/36 = 2/3 ; figure (24 cartes vertes)")
V.saisies(Q["x3"], sp.Rational(2, 3))
V.vf(Q["x4"], A <= B)
V.ok(4 in A and 4 not in B and 6 in B and 6 not in A, "x4 : contre-exemples 4 (et 6 pour B ⊂ A)")
V.ok(len(set(product(A, B))) == 54 and POINTS["x5"] == {"lignes": 9, "colonnes": 6}, "x5 : Card(A × B) = 9 × 6 = 54 ; figure")
V.saisies(Q["x5"], 54)
V.ok((12, 12) in set(product(A, B)) and (8, 30) in set(product(A, B)), "x5 : (12 ; 12) et (8 ; 30) sont des couples de A × B")

U = range(1, 7)
parties = list(chain.from_iterable(combinations(U, r) for r in range(1, 7)))
neg6 = lambda S: not all(n % 2 == 0 for n in S)  # noqa: E731
c6 = [lambda S: any(n % 2 for n in S), lambda S: not any(n % 2 == 0 for n in S),
      lambda S: all(n % 2 for n in S), lambda S: any(n % 2 == 0 for n in S)]
V.cle(Q["x6"], [all(c(S) == neg6(S) for S in parties) for c in c6])
V.ok(all(n % 2 == 0 for n in B) and POINTS["x6"]["pairs"], "x6 : les cartes de B sont paires : la négation est fausse")

M12 = {n for n in E if n % 12 == 0}
imp7 = M12 <= A
rec7 = A <= M12
contra7 = all(n not in M12 for n in E if n not in A)
V.cle(Q["x7"], [imp7, rec7, contra7, rec7, M12 == A & B])
V.ok(8 in A and 8 not in M12, "x7 : contre-exemple 8")
O7, I7 = POINTS["x7"]["O"], POINTS["x7"]["I"]
V.ok(set(POINTS["x7"]["in"]) == M12 and set(POINTS["x7"]["out"]) == A - M12, "x7 : figure (ensembles)")
V.ok(all(de(p, I7) < 0.6 for p in POINTS["x7"]["in"].values()) and all(de(p, O7) < 0.75 and de(p, I7) > 1.2 for p in POINTS["x7"]["out"].values()),
     "x7 : nombres bien placés dans les ellipses")

V.ok(not any(n % 4 == 0 and (n + 2) % 4 == 0 for n in range(100000)), "x8 : aucun n tel que n et n + 2 soient multiples de 4 (jusqu'à 100 000)")
j_, k_ = sp.symbols("j k")
V.ok(sp.solve(sp.Eq(2, 4 * (j_ - k_)), j_)[0] - k_ == sp.Rational(1, 2), "x8 : 2 = 4(j − k) ⇒ j − k = 1/2")
V.ok("4(j - k)" in Q["x8"]["etapes"][1] and r"\dfrac{1}{2}" in Q["x8"]["etapes"][2] and "Supposer" in Q["x8"]["etapes"][0], "x8 : étapes dans l'ordre logique")
V.ok(POINTS["x8"]["multiples"] == list(range(0, 25, 4)), "x8 : figure")

V.fin()
