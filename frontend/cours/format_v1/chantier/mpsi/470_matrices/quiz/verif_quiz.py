# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Matrices » (MPSI, notion 470).

Tout est recalculé par sympy : matrices d'applications linéaires, produits, rangs, noyaux (nullspace), matrices de
passage et inverses, nouvelles coordonnées, formules A' = P⁻¹AP, projecteurs (A² = A), traces, opérations
élémentaires, systèmes résolus par linsolve, affirmations générales testées sur des exemples et des contre-exemples
(tirages au hasard) ; choix, paires et étapes relus dans l'ordre ; valeurs des figures relues dans POINTS ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools
import random
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
x, y, z = sp.symbols("x y z")
random.seed(470)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def M_(rows):
    return sp.Matrix(rows)


def col(v):
    return sp.Matrix(list(v))


def rang(*vs):
    return sp.Matrix.hstack(*[col(v) for v in vs]).rank()


def tup(m):
    return tuple(int(a) for a in m)


def lst(m):
    return [[int(m[i, j]) for j in range(m.cols)] for i in range(m.rows)]


def t3(v):
    return "$(" + ", ".join(str(a) for a in v) + ")$"


def pmx(rows):
    return "$" + BS + "begin{pmatrix} " + (" " + BS + BS + " ").join(" & ".join(str(v) for v in r) for r in rows) \
        + " " + BS + "end{pmatrix}$"


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def meme_noyau(Mx, base):
    """Le noyau de Mx est-il exactement Vect(base) ?"""
    ns = Mx.nullspace()
    if not base:
        return not ns
    return len(ns) == rang(*base) and sp.Matrix.hstack(*(ns + [col(b) for b in base])).rank() == len(ns)


def alea_inv(n):
    while True:
        R = sp.randMatrix(n, n, -3, 3)
        if R.det() != 0:
            return R


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice)|\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q["id"] for q in V.QUESTIONS if BS + "det" in q["explication"] + q["enonce"]],
     "aucun déterminant (chapitre suivant) : critère ad − bc des matrices 2 × 2 seulement")
V.ok(not [q["id"] for q in V.QUESTIONS for e in q.get("etapes", []) if not e.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_471.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_409.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P5[0:2], P5[2:3], P5[3:5]], "les trois quiz se partagent les cinq parties (2 + 1 + 2)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (deux parties au plus chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    r"u(x, y) = (x + 2y,\ 3x,\ -y)", r"1 & 2 & -1 & 3 & 0 \\ 2 & 4 & 0 & 2 & 2 \\ 1 & 2 & 1 & -1 & 2",
    r"1 & 0 & -1 \\ 0 & 1 & -1", r"1 & 1 & 1 \\ 1 & 0 & -2", r"2 & 1 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1",
    r"1 & -2 & 3 \\ -2 & 4 & -6", r"\big((3, 1), (5, 2)\big)", r"x = (4, 1)", r"(17, 6)", r"17 & -45 \\ 6 & -16",
    r"\operatorname{Vect}\big((3, 2)\big)", r"\operatorname{Vect}\big((4, 3)\big)", r"\mathbb{R}^5",
    r"1 & 2 & 3 \\ 2 & 4 & 6", r"0 & 0 & 0 \\ 0 & 0 & 5", r"u(P) = (X + 1)P'", r"1 & 2 & 1 \\ 2 & 5 & 3 \\ 1 & 3 & a",
    r"-2 & 3 & 3 \\ -1 & 2 & 1 \\ -1 & 1 & 2", r"f_1 = (2, 1, 1)", r"f_2 = (0, 1, -1)", r"f_3 = (3, 1, 1)",
    r"u(1, 2, 3)", r"x = (8, 2, 4)", r"(4, 1, 2)", r"(3, 2, 1)", r"A + A^2 + A^3 + \cdots + A^{10}",
    r"1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["(1, -2, 1)", "x + y + z = 0", "(1, 3, 1)", r"1 & 3 \\ 0 & 1", r"1 & 0 & 1 \\ 0 & 1 & -2", r"0 & 2 \\ 0 & 0"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(enonces)],
     "données relevées dans les sources (vecteurs, plan, matrices de l'exemple et des exercices) : aucune n'est reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : matrice d'une application linéaire, noyau, rang")
u = lambda a, b: (a + 2 * b, 3 * a, -b)  # noqa: E731
Mu = sp.Matrix.hstack(col(u(1, 0)), col(u(0, 1)))
c_a1 = [[[1, 2], [3, 0], [0, -1]], [[1, 3, 0], [2, 0, -1]], [[2, 1], [0, 3], [-1, 0]], [[1, 2], [3, 0], [-1, 0]]]
V.ok([norm(pmx(c)) for c in c_a1] == [norm(c) for c in Q["a1"]["choix"]], "a1 : choix relus comme matrices")
V.cle(Q["a1"], [M_(c) == Mu for c in c_a1])
V.ok(M_(c_a1[1]) == Mu.T and M_(c_a1[2]) == sp.Matrix.hstack(Mu[:, 1], Mu[:, 0])
     and POINTS["a1"] == [u(1, 0), u(0, 1)], "a1 : u(e₁) = (1, 3, 0), u(e₂) = (2, 0, −1) en colonnes ; transposée écartée ; tableau")
Mm, Nm = M_([[0, 3], [0, 0]]), M_([[1, 0], [0, 0]])
V.vf(Q["a2"], Mm * Nm == Nm * Mm)
V.ok(Mm * Nm == sp.zeros(2) and Nm * Mm == Mm and POINTS["a2"] == (lst(Mm * Nm), lst(Nm * Mm)),
     "a2 : MN = 0 et NM ≠ 0 : Mat(u ∘ v) = MN ≠ NM ; schéma")
A3 = M_([[1, 2, -1, 3, 0], [2, 4, 0, 2, 2], [1, 2, 1, -1, 2]])
d3 = len(A3.nullspace())
V.saisies(Q["a3"], d3, 0)
L2 = A3[1, :] - 2 * A3[0, :]
L3 = A3[2, :] - A3[0, :] - L2
V.ok(A3.rank() == 2 and d3 == 5 - 2 and POINTS["a3"] == (list(L2), list(L3)) and L3 == sp.zeros(1, 5),
     "a3 : rang 2 (pivots en x₁ et x₃), dim Ker A = 5 − 2 = 3 ; tableau")
mats = [M_([[1, 0, -1], [0, 1, -1]]), M_([[1, 1, 1], [1, 0, -2]]), M_([[2, 1, 0], [0, 1, 0], [1, 0, 1]]),
        M_([[1, -2, 3], [-2, 4, -6]])]
noyaux = [[(1, 1, 1)], [(2, -3, 1)], [], [tup(v) for v in M_([[1, -2, 3]]).nullspace()]]
table_a4 = [[meme_noyau(m, nb) for nb in noyaux] for m in mats]
V.ok(table_a4 == [[i == j for j in range(4)] for i in range(4)]
     and [norm(pmx(lst(m))) for m in mats] == [norm(g) for g in Q["a4"]["gauche"]]
     and norm(t3((1, 1, 1))[1:-1]) in norm(Q["a4"]["droite"][0]) and norm(t3((2, -3, 1))[1:-1]) in norm(Q["a4"]["droite"][1])
     and Q["a4"]["droite"][2] == r"$\{0\}$" and norm("x - 2y + 3z = 0") in norm(Q["a4"]["droite"][3])
     and POINTS["a4"] == [lst(m) for m in mats],
     "a4 : chaque matrice a son noyau et aucun autre (nullspace, paires relues dans l'ordre) ; tableau")
w0 = any(sp.randMatrix(3, 2, -4, 4).rank() == 3 for _ in range(40))
w1 = all((m.det() != 0) == (not m.nullspace()) for m in [sp.randMatrix(3, 3, -2, 2) for _ in range(40)])


def rang_colonnes(m):
    for k in range(m.cols, 0, -1):
        if any(sp.Matrix.hstack(*[m[:, j] for j in c]).rank() == k for c in itertools.combinations(range(m.cols), k)):
            return k
    return 0


w2 = all(rang_colonnes(m) == m.rank() for m in [sp.randMatrix(3, 4, -1, 1) for _ in range(25)])
A5, B5 = M_([[1, 0, 1], [0, 1, 1]]), M_([[1, 0], [0, 1], [0, 0]])
w3 = not (A5 * B5 == sp.eye(2) and B5 * A5 != sp.eye(3))
inv = [alea_inv(3) for _ in range(10)]
w4 = all(m.inv() * m == sp.eye(3) and m * m.inv() == sp.eye(3) for m in inv)
V.cle(Q["a5"], [w0, w1, w2, w3, w4])
V.ok((B5 * A5).rank() == 2 and POINTS["a5"] == (lst(A5 * B5), lst(B5 * A5)),
     "a5 : AB = I₂ mais BA de rang 2 ; rang = colonnes libres (25 tirages) ; inversible ⇔ noyau nul (40 tirages) ; schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : changements de bases")
P2 = sp.Matrix.hstack(col((3, 1)), col((5, 2)))
c_b1 = [[[3, 5], [1, 2]], [[3, 1], [5, 2]], [[2, -5], [-1, 3]], [[5, 3], [2, 1]]]
V.ok([norm(pmx(c)) for c in c_b1] == [norm(c) for c in Q["b1"]["choix"]], "b1 : choix relus comme matrices")
V.cle(Q["b1"], [M_(c) == P2 for c in c_b1])
V.ok(M_(c_b1[1]) == P2.T and M_(c_b1[2]) == P2.inv() and P2.det() == 1 and POINTS["b1"] == ((3, 1), (5, 2)),
     "b1 : P = ((3, 1), (5, 2)) en colonnes ; transposée et inverse écartées ; tableau")
Xp = P2.inv() * col((4, 1))
PX = P2 * col((4, 1))
V.vf(Q["b2"], tup(Xp) == (17, 6))
V.ok(tup(Xp) == (3, -1) and tup(PX) == (17, 6) and 3 * col((3, 1)) - col((5, 2)) == col((4, 1))
     and POINTS["b2"] == (tup(Xp), tup(PX)), "b2 : X' = P⁻¹X = (3, −1) ; (17, 6) = PX ; tableau")
A2 = M_([[17, -45], [6, -16]])
Ap2 = P2.inv() * A2 * P2
V.saisies(Q["b3"], Ap2[0, 0], 0)
V.ok(Ap2 == sp.diag(2, -1) and Ap2.trace() == A2.trace() and POINTS["b3"] == (tup(A2 * col((3, 1))), tup(A2 * col((5, 2)))),
     "b3 : A' = P⁻¹AP = diag(2, −1), même trace que A ; tableau")
P4 = sp.Matrix.hstack(col((3, 2)), col((4, 3)))
A4 = P4 * sp.diag(1, 0) * P4.inv()
faux4 = P4.inv() * sp.diag(1, 0) * P4
et4 = Q["b4"]["etapes"]
V.ok(A4 == M_([[9, -12], [6, -8]]) and A4 * A4 == A4 and A4 * col((3, 2)) == col((3, 2)) and A4 * col((4, 3)) == sp.zeros(2, 1)
     and P4.inv() == M_([[3, -4], [-2, 3]]) and faux4 == M_([[9, 12], [-6, -8]]) and faux4 * col((4, 3)) != sp.zeros(2, 1)
     and [e.split()[0] for e in et4] == ["Choisir", "Former", "Calculer", "Vérifier"]
     and norm(pmx(lst(P4))[1:-1]) in norm(et4[1]) and norm(pmx(lst(P4.inv()))[1:-1]) in norm(et4[1])
     and norm(pmx(lst(A4))[1:-1]) in norm(et4[2])
     and POINTS["b4"] == (lst(P4 * sp.diag(1, 0)), lst(A4), (3, 2), (0, 0)),
     "b4 : A = P diag(1, 0) P⁻¹ = (9, −12 ; 6, −8), A² = A ; l'ordre inverse donne (9, 12 ; −6, −8) ; étapes dans l'ordre ; schéma")
ok5 = []
for _ in range(12):
    Pr, Ar = alea_inv(3), sp.randMatrix(3, 3, -3, 3)
    coords_e = sp.Matrix.hstack(*[Pr.solve(col(e)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])
    Apr = sp.Matrix.hstack(*[Pr.solve(Ar * Pr[:, j]) for j in range(3)])
    ok5.append((coords_e == Pr.inv(), Apr == Pr * Ar * Pr.inv(), Apr.rank() == Ar.rank(), coords_e == Pr))
y0 = all(o[0] for o in ok5)
y1 = all(o[1] for o in ok5)
y2 = all(o[2] for o in ok5)
y3 = all(alea_inv(3).rank() == 3 for _ in range(10))
y4 = all(o[3] for o in ok5)
V.cle(Q["b5"], [y0, y1, y2, y3, y4])
V.ok(POINTS["b5"] == "P^{-1}AP", "b5 : coordonnées et matrices recalculées sur 12 bases au hasard ; Mat_{B,B'}(id) = P⁻¹ ; schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : matrices équivalentes, semblables, trace")
traces = set()
for _ in range(10):
    R5 = alea_inv(5)
    p5 = R5 * sp.diag(1, 1, 1, 0, 0) * R5.inv()
    traces.add((p5 * p5 == p5, p5.rank(), p5.trace()))
tr1 = list(traces)[0][2]
V.cle(Q["c1"], [tr1 == 3, tr1 == 2, tr1 == 5, tr1 == 1])
V.ok(traces == {(True, 3, 3)} and POINTS["c1"] == (1, 1, 1, 0, 0), "c1 : 10 projecteurs de rang 3 de ℝ⁵ au hasard, tous de trace 3 ; grille")
Ac2, Bc2 = M_([[1, 2, 3], [2, 4, 6]]), M_([[0, 0, 0], [0, 0, 5]])
V.vf(Q["c2"], Ac2.shape == Bc2.shape and Ac2.rank() == Bc2.rank())
V.ok(Ac2.rank() == 1 and POINTS["c2"] == (1, 1), "c2 : deux matrices 2 × 3 de rang 1, équivalentes à J₁ ; tableau")
X_ = sp.Symbol("X")
base_c3 = [sp.Integer(1), X_, X_ ** 2]
Mc3 = sp.Matrix.hstack(*[col([sp.Poly((X_ + 1) * sp.diff(b, X_), X_).coeff_monomial(X_ ** k) for k in range(3)]) for b in base_c3])
V.saisies(Q["c3"], Mc3.trace(), 0)
V.ok(Mc3 == M_([[0, 1, 0], [0, 1, 2], [0, 0, 2]]) and POINTS["c3"] == lst(Mc3), "c3 : matrice de u dans (1, X, X²), trace 0 + 1 + 2 = 3 ; tableau")
a_ = sp.Symbol("a")
Ma = M_([[1, 2, 1], [2, 5, 3], [1, 3, a_]])
r2 = Ma[1, :] - 2 * Ma[0, :]
r3 = Ma[2, :] - Ma[0, :]
r3b = r3 - r2
et4c = Q["c4"]["etapes"]
V.ok(tuple(r2) == (0, 1, 1) and tuple(r3) == (0, 1, a_ - 1) and tuple(r3b) == (0, 0, a_ - 2)
     and Ma.subs(a_, 2).rank() == 2 and all(Ma.subs(a_, k).rank() == 3 for k in (-3, 0, 1, 3, 7))
     and "L_2 - 2L_1" in et4c[0] and "L_3 - L_2" in et4c[1] and "pivots" in et4c[2] and et4c[3].startswith("Conclure")
     and POINTS["c4"] == ((0, 1, 1), (0, 1, "a - 1"), (0, 0, "a - 2")),
     "c4 : lignes (0, 1, 1), (0, 1, a − 1), (0, 0, a − 2) ; rang 3 sauf rang 2 pour a = 2 ; étapes dans l'ordre ; schéma")
T = M_([[3, 1], [0, 3]])
z0 = not (T.trace() == (3 * sp.eye(2)).trace() and T.rank() == 2 and T != 3 * sp.eye(2))
z1 = True
for _ in range(10):
    Rr, Aa = alea_inv(3), sp.randMatrix(3, 3, -3, 3)
    Bb = Rr.inv() * Aa * Rr
    z1 = z1 and Bb.trace() == Aa.trace() and Bb.rank() == Aa.rank()
I2 = sp.eye(2)
z2 = (I2 * I2).trace() == I2.trace() * I2.trace()
Sa, Sb = sp.Matrix(2, 2, sp.symbols("a11 a12 a21 a22")), sp.Matrix(2, 2, sp.symbols("b11 b12 b21 b22"))
z3 = sp.expand((Sa * Sb).trace() - (Sb * Sa).trace()) == 0
lam = sp.Symbol("lambda")
z4 = all(sp.simplify(R.inv() * (lam * sp.eye(3)) * R - lam * sp.eye(3)) == sp.zeros(3) for R in [alea_inv(3) for _ in range(5)])
V.cle(Q["c5"], [z0, z1, z2, z3, z4])
V.ok(POINTS["c5"] == (lst(T), 6), "c5 : T = (3, 1 ; 0, 3) a la trace et le rang de 3I₂ sans lui être égale ; tr(I₂I₂) = 2 ≠ 4 ; tableau")

# ================================================================ épreuve
V.titre("Épreuve : un projecteur de l'espace dans deux bases")
AE = M_([[-2, 3, 3], [-1, 2, 1], [-1, 1, 2]])
f1, f2, f3 = (2, 1, 1), (0, 1, -1), (3, 1, 1)
PE = sp.Matrix.hstack(col(f1), col(f2), col(f3))
V.ok(AE * AE == AE and AE.trace() == 2 and AE.rank() == 2 and PE.rank() == 3
     and norm(pmx(lst(AE))) in norm(EXO["contexte"]) and all(norm(f"f_{i + 1} = " + t3(f)[1:-1]) in norm(EXO["contexte"])
                                                         for i, f in enumerate((f1, f2, f3))),
     "contexte : A² = A, trace 2, rang 2 ; B' est une base ; données du contexte relues")
v1 = col((1, 2, 3))
c_x1 = [tup(AE * v1), tup(AE.T * v1), (1, 2, 3), tup(sp.diag(*[AE[i, i] for i in range(3)]) * v1)]
V.ok([norm(t3(c)) for c in c_x1] == [norm(c) for c in Q["x1"]["choix"]] and len(set(c_x1)) == 4, "x1 : choix relus")
V.cle(Q["x1"], [c == tup(AE * v1) for c in c_x1])
V.ok(tup(AE * v1) == (13, 6, 7) and POINTS["x1"] == (13, 6, 7), "x1 : u(1, 2, 3) = (13, 6, 7) ; (−7, 10, 11) = Aᵀ(1, 2, 3) ; schéma")
V.vf(Q["x2"], meme_noyau(AE, [(3, 1, 1)]))
V.ok(3 * AE[:, 0] + AE[:, 1] + AE[:, 2] == sp.zeros(3, 1) and AE[:, 2] == -3 * AE[:, 0] - AE[:, 1]
     and POINTS["x2"] == (0, 0, 0), "x2 : 3C₁ + C₂ + C₃ = 0, rang 2 ; tableau")
Xp3 = PE.inv() * col((8, 2, 4))
V.saisies(Q["x3"], Xp3[2], 0)
V.ok(tup(Xp3) == (1, -1, 2) and POINTS["x3"] == (8, 2, 4), "x3 : x = f₁ − f₂ + 2f₃, γ = 2 ; tableau")
D = PE.inv() * AE * PE
I3 = sp.eye(3)
mats4 = [D, I3 - D, 2 * D - I3, D - I3]
V.ok(D == sp.diag(1, 1, 0) and all(m.is_diagonal() for m in mats4)
     and [norm("$" + BS + "operatorname{diag}(" + ", ".join(str(m[i, i]) for i in range(3)) + ")$") for m in mats4]
     == [norm(d) for d in Q["x4"]["droite"]] and len({tuple(m) for m in mats4}) == 4
     and [norm(g) for g in Q["x4"]["gauche"]] == [norm(g) for g in ("$u$", "$" + BS + "mathrm{id} - u$", "$2u - " + BS + "mathrm{id}$", "$u - " + BS + "mathrm{id}$")]
     and POINTS["x4"] == [f1, f2, (0, 0, 0)],
     "x4 : matrices dans B' recalculées par P⁻¹(·)P (paires relues dans l'ordre) ; tableau")
N = M_([[1, 1, 0], [0, 1, 0], [0, 0, 0]])
s0 = D == sp.diag(1, 1, 0)
s1 = sp.diag(1, 0, 0).trace() == AE.trace() and sp.diag(1, 0, 0).rank() == AE.rank()
s2 = I3.rank() == AE.rank()
s3 = N * N == N
V.cle(Q["x5"], [s0, s1, s2, s3])
V.ok(N.trace() == 2 and N.rank() == 2 and N * N != N and POINTS["x5"] == (lst(N * N), lst(AE * AE)),
     "x5 : P⁻¹AP = diag(1, 1, 0) ; N a la trace et le rang de A, mais N² ≠ N ; tableau")
sub = AE[:2, :2]
t0 = AE.rank() == 2
t1 = AE.T.rank() == 2
t2 = AE.rank() == 3
t3_ = sub.det() != 0
Dd = sp.diag(1, 2, 0)
t4 = Dd.rank() == 2 and Dd.trace() == AE.trace()
V.cle(Q["x6"], [t0, t1, t2, t3_, t4])
V.ok(sub.det() == -1 and POINTS["x6"] == -1, "x6 : rang 2 (et rang de Aᵀ), matrice extraite d'ad − bc = −1 ; diag(1, 2, 0) de trace 3 ; schéma")
S7 = sum((AE ** k for k in range(1, 11)), sp.zeros(3))
V.saisies(Q["x7"], S7.trace(), 0)
V.ok(S7 == 10 * AE and S7.trace() == 20 and POINTS["x7"] == (lst(AE * AE), 20), "x7 : A^k = A, somme 10A, trace 20 ; tableau")
X3 = sp.symbols("a1:4")


def solutions(Y):
    return sp.linsolve((AE, col(Y)), list(X3))


sol_a, sol_b = solutions((4, 1, 2)), solutions((3, 2, 1))
libres = list(sol_b)[0].free_symbols if sol_b != sp.EmptySet else set()
o0 = sol_a != sp.EmptySet and not list(sol_a)[0].free_symbols
o1 = sol_b != sp.EmptySet and len(libres) >= 1
o2 = len(libres) == 2
cs = AE.columnspace()
o3 = all(c[0] - c[1] - c[2] == 0 for c in cs) and len(cs) == 2
o4 = AE * col((3, 2, 1)) == col((3, 2, 1))
V.cle(Q["x8"], [o0, o1, o2, o3, o4])
V.ok(sol_a == sp.EmptySet and len(libres) == 1 and POINTS["x8"] == (1, 0, (3, 2, 1)),
     "x8 : (4, 1, 2) hors de Im A (aucune solution) ; (3, 2, 1) + Vect((3, 1, 1)) ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
