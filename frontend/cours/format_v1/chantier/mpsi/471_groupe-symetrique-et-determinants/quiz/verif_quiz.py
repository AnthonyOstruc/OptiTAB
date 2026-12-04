# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Groupe symétrique et déterminants » (MPSI, notion 471).

Tout est recalculé : permutations composées, cycles, ordres et signatures par sympy.combinatorics (convention
στ = σ ∘ τ, on applique τ d'abord ; sympy compose dans l'autre sens, d'où rond()) ; déterminants, mineurs,
comatrices (adjugate transposée) et inverses par sympy ; affirmations générales testées sur tout S₄ ou sur des
matrices tirées au hasard ; choix, paires et étapes relus dans l'ordre ; valeurs des figures relues dans POINTS ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools
import random
import re
import sys
from pathlib import Path

import sympy as sp
from sympy.combinatorics import Permutation as SP

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
random.seed(471)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "bigl", ""), (BS + "bigr", ""),
                   (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


# ---------------------------------------------------------------- permutations (ligne du bas, entiers 1..n)
def sp_(l):
    return SP([v - 1 for v in l])


def bas(p, n):
    return [v + 1 for v in (p.array_form + list(range(len(p.array_form), n)))]


def rond(s, t):
    """s ∘ t : on applique t, puis s."""
    return bas(sp_(t) * sp_(s), len(s))


def inv(s):
    return bas(~sp_(s), len(s))


def cyc(n, *c):
    p = list(range(1, n + 1))
    for i, a in enumerate(c):
        p[a - 1] = c[(i + 1) % len(c)]
    return p


def eps(s):
    return sp_(s).signature()


def produit(n, facteurs):
    """Produit de cycles écrit de gauche à droite (le dernier agit en premier)."""
    p = list(range(1, n + 1))
    for c in facteurs:
        p = rond(p, cyc(n, *c))
    return p


def deux_lignes(t):
    """Ligne du bas d'une permutation écrite sur deux lignes (pmatrix)."""
    m = re.search(r"begin\{pmatrix\}(.*)" + re.escape(BS) + r"end\{pmatrix\}", t)
    haut, bas_ = m.group(1).split(BS + BS)
    return [int(v) for v in bas_.split("&")]


def cycles_de(t):
    """Cycles écrits « (a\\ b\\ c) » dans un texte, dans l'ordre."""
    return [tuple(int(v) for v in c.split(BS + " ")) for c in re.findall(r"\(([0-9](?:" + re.escape(BS) + r" [0-9])+)\)", t)]


M_ = sp.Matrix
S4 = [list(p) for p in itertools.permutations(range(1, 5))]
S3 = [list(p) for p in itertools.permutations(range(1, 4))]


def alea(n, a=-3, b=3):
    return sp.randMatrix(n, n, a, b)


def alea_inv(n):
    while True:
        R = alea(n)
        if R.det() != 0:
            return R


def com(A):
    return A.adjugate().T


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
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne)|\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q["id"] for q in V.QUESTIONS for e in q.get("etapes", []) if not e.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
tout_txt = " ".join(q["enonce"] + q["explication"] + " ".join(q.get("choix", []) + q.get("etapes", []) + q.get("gauche", []) + q.get("droite", []))
                    for q in V.QUESTIONS) + EXO["contexte"]
V.ok(BS + "big(-" not in tout_txt and BS + "det" + BS + "big(" not in tout_txt,
     "parenthèses : \\bigl( après \\det et devant un signe moins (pas d'espace parasite)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_472.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_410.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P6[0:2], P6[2:4], P6[4:6]], "les trois quiz se partagent les six parties (2 + 2 + 2)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (deux parties chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok([q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"].count(True) >= 2
     and [q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"].count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    r"1 & 4 & 2 & 5 & 3", r"2 & 5 & 4 & 1 & 3", r"(1\ 2\ 3)(1\ 4)", r"4 & 6 & 8 & 7 & 2 & 3 & 1 & 5",
    r"3 & 1 & 2 & 5 & 4", r"3 & 4 & 5 & 1 & 2", r"1 & 2 & 5 & 4 & 3", r"4 & 2 & 5 & 1 & 3",
    r"(1\ 3)(3\ 2)(4\ 5)", r"(1\ 3)(3\ 5)(5\ 2)(2\ 4)", r"(1\ 4)(3\ 5)",
    r"u = (3, -2)", r"v = (4, 3)", r"f(y, z, x)", r"(1, 2, 1), (2, a, 0), (0, 1, 2)", r"\det A = 4", r"\det B = 6",
    r"-2A^{-1}B", r"2 & 5 & -1 \\ 0 & -3 & 4 \\ 0 & 0 & 2", r"3L_2 - 4L_1", r"1 & 1 & 1 \\ -1 & 2 & 3 \\ 1 & 4 & 9",
    r"1 & 0 & 2 & 1 \\ 3 & 0 & 1 & 0 \\ 2 & 5 & 1 & 3 \\ 1 & 0 & 0 & 2", r"4 & 7 \\ 1 & 2",
    r"1 & 2 & 1 \\ 3 & m & 0 \\ 1 & 1 & 2", r"(1\ 3) \circ (2\ 3)", r"C_3, C_1, C_2",
    r"2 & 4 & 2 & 0 \\ 3 & 11 & 0 & 0 \\ 1 & 1 & 2 & 0 \\ 7 & -2 & 5 & -1",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["(5, 1)", r"(1\ 3)(1\ 2)", r"3A^{-1}", r"2 & 3 & 1 & 4", r"(1\ 2)(3\ 4)", r"(1\ 2)(2\ 3)", r"(1\ 5)"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(enonces)],
     "données relevées dans les sources (point B, produits de transpositions, exemple de comatrice) : aucune n'est reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : groupe symétrique, transpositions, signature")
sg1, ta1 = deux_lignes(Q["a1"]["enonce"].split(r"\tau =")[0]), deux_lignes(Q["a1"]["enonce"].split(r"\tau =")[1])
st1 = rond(sg1, ta1)
c_a1 = [deux_lignes(c) for c in Q["a1"]["choix"]]
V.ok(sg1 == [1, 4, 2, 5, 3] and ta1 == [2, 5, 4, 1, 3] and len({tuple(c) for c in c_a1}) == 4, "a1 : σ, τ et choix relus")
V.cle(Q["a1"], [c == st1 for c in c_a1])
V.ok(c_a1[1] == rond(ta1, sg1) and c_a1[2] == inv(st1) and c_a1[3] == rond(inv(sg1), inv(ta1))
     and all(st1[i] == sg1[ta1[i] - 1] for i in range(5)) and POINTS["a1"] == (st1, rond(ta1, sg1)),
     "a1 : στ = (4, 3, 5, 1, 2) ; τσ, (στ)⁻¹ et σ⁻¹τ⁻¹ écartées ; tableau")
c123, t14 = cyc(4, 1, 2, 3), cyc(4, 1, 4)
p1, p2 = rond(c123, t14), rond(t14, c123)
V.vf(Q["a2"], p1 == p2)
V.ok(p1 == cyc(4, 1, 4, 2, 3) and p2 == cyc(4, 1, 2, 3, 4) and p1[0] == 4 and p2[0] == 2 and POINTS["a2"] == (p1, p2),
     "a2 : (1 2 3)(1 4) = (1 4 2 3) ≠ (1 2 3 4) = (1 4)(1 2 3) ; tableau")
sg3 = deux_lignes(Q["a3"]["enonce"])
P3 = sp_(sg3)
V.saisies(Q["a3"], P3.order(), 0)
cyc3 = sorted(tuple(v + 1 for v in c) for c in P3.cyclic_form)
V.ok(P3.order() == 15 and cyc3 == [(1, 4, 7), (2, 6, 3, 8, 5)] and (P3 ** 8) != SP(list(range(8)))
     and POINTS["a3"] == [[1, 4, 7], [2, 6, 3, 8, 5]], "a3 : σ = (1 4 7)(2 6 3 8 5), ordre PPCM(3, 5) = 15, σ⁸ ≠ id ; dessin")
gau = [deux_lignes(g) for g in Q["a4"]["gauche"]]
dro = [(produit(5, cycles_de(d)), int(re.search(r"varepsilon = (-?1)", d).group(1))) for d in Q["a4"]["droite"]]
table_a4 = [[dro[j][0] == g for j in range(4)] for g in gau]
V.ok(table_a4 == [[i == j for j in range(4)] for i in range(4)] and all(eps(g) == dro[i][1] for i, g in enumerate(gau))
     and [len(cycles_de(d)) for d in Q["a4"]["droite"]] == [3, 4, 1, 2]
     and POINTS["a4"] == (gau, [eps(g) for g in gau]),
     "a4 : chaque produit de transpositions redonne sa permutation et aucune autre ; signatures (−1)^k (paires dans l'ordre) ; tableau")
V.ok(produit(5, [(1, 3), (3, 2)]) == cyc(5, 1, 3, 2) and produit(5, [(3, 2), (1, 3)]) == cyc(5, 1, 2, 3),
     "a4 : (1 3)(3 2) = (1 3 2), l'ordre inverse donne (1 2 3)")
w0 = eps(cyc(4, 1, 2, 3, 4)) == 1
w1 = all(eps(inv(s)) == eps(s) for s in S4)
w2 = sum(1 for s in S4 if eps(s) == 1) == 12
w3 = not (produit(4, [(1, 3), (2, 3), (1, 3)]) == cyc(4, 1, 2))
w4 = all(eps(rond(rond(s, t), inv(s))) == eps(t) for s in S4 for t in S4)
V.cle(Q["a5"], [w0, w1, w2, w3, w4])
types = {}
for s in S4:
    cle_ = tuple(sorted((len(c) for c in sp_(s).cyclic_form), reverse=True))
    types[cle_] = types.get(cle_, 0) + 1
V.ok(types == POINTS["a5"] == {(): 1, (2,): 6, (3,): 8, (4,): 6, (2, 2): 3},
     "a5 : S₄ = 1 + 6 + 8 + 6 + 3 permutations, 12 paires ; (1 2) = (1 3)(2 3)(1 3) ; ε(στσ⁻¹) = ε(τ) sur S₄ × S₄ ; tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : formes alternées, déterminant d'un endomorphisme")
u, v = (3, -2), (4, 3)
d_uv = M_([[u[0], v[0]], [u[1], v[1]]]).det()
c_b1 = [int(norm(c)) for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [c == d_uv for c in c_b1])
V.ok(d_uv == 17 and c_b1[1] == M_([[v[0], u[0]], [v[1], u[1]]]).det() and c_b1[2] == 9 - 8 and c_b1[3] == u[0] * v[0] + u[1] * v[1]
     and POINTS["b1"] == (17, (7, 1)), "b1 : det(u, v) = 17 ; −17 = det(v, u), 1 = erreur de signe, 6 = produit scalaire ; schéma")
X3 = M_(3, 3, sp.symbols("x1:4 y1:4 z1:4")).T
f_xyz = X3.det()
f_yzx = M_.hstack(X3[:, 1], X3[:, 2], X3[:, 0]).det()
V.vf(Q["b2"], sp.expand(f_yzx - f_xyz) == 0)
V.ok(sp.expand(M_.hstack(X3[:, 1], X3[:, 0], X3[:, 2]).det() + f_xyz) == 0 and POINTS["b2"] == (4, -4, 4),
     "b2 : f(y, z, x) = f(x, y, z) (cycle de longueur 3), f(y, x, z) = −f(x, y, z) ; schéma")
a = sp.Symbol("a")
Mb3 = M_([[1, 2, 0], [2, a, 1], [1, 0, 2]])
V.saisies(Q["b3"], sp.solve(Mb3.det(), a)[0], 0)
V.ok(sp.expand(Mb3.det() - (2 * a - 6)) == 0 and sp.solve(Mb3.det(), a) == [3]
     and 2 * M_([1, 2, 1]) - M_([0, 1, 2]) == M_([2, 3, 0]) and Mb3.minor(0, 1) == 3
     and POINTS["b3"] == ("2a", 3, "-a", (2, 3, 0)), "b3 : det = 2a − 6, nul pour a = 3 ; (2, 3, 0) = 2(1, 2, 1) − (0, 1, 2) ; tableau")
ok4 = True
for _ in range(15):
    A_, B_ = alea_inv(3), alea(3)
    ok4 = ok4 and (-2 * A_.inv() * B_).det() == (-2) ** 3 * B_.det() / A_.det()
et4 = Q["b4"]["etapes"]
V.ok(ok4 and sp.Rational(-8) * sp.Rational(1, 4) * 6 == -12 and [e.split()[0].rstrip(",") for e in et4] == ["Sortir", "Utiliser", "Remplacer", "Conclure"]
     and et4[3].endswith("-12.$") and POINTS["b4"] == (-8, sp.Rational(1, 4), -12),
     "b4 : det(−2A⁻¹B) = (−2)³ det B / det A = −12 (vérifié sur 15 tirages) ; étapes dans l'ordre ; schéma")
y0 = (sp.eye(2) + sp.eye(2)).det() == 2 * sp.eye(2).det()
y1 = all((A_ * B_).det() == (B_ * A_).det() for A_, B_ in [(alea(3), alea(3)) for _ in range(15)])
y2 = (2 * sp.eye(3)).det() == 1
orth = [M_([[sp.Rational(3, 5), -sp.Rational(4, 5)], [sp.Rational(4, 5), sp.Rational(3, 5)]]), M_([[0, 1], [1, 0]]),
        M_([[sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(2, 3)], [sp.Rational(2, 3), sp.Rational(1, 3), -sp.Rational(2, 3)],
            [sp.Rational(2, 3), -sp.Rational(2, 3), sp.Rational(1, 3)]])]
y3 = all(O.T * O == sp.eye(O.rows) and O.det() in (1, -1) for O in orth)
y4 = all((R * sp.diag(1, 1, -1) * R.inv()).det() == -1 for R in [alea_inv(3) for _ in range(10)])
V.cle(Q["b5"], [y0, y1, y2, y3, y4])
V.ok(POINTS["b5"] == (4, 8, -1), "b5 : det(2I₂) = 4 ≠ 2 ; det(AB) = det(BA) sur 15 tirages ; matrices orthogonales ; symétries sur 10 bases ; tableau")

# ================================================================ quiz 3
V.titre("Quiz 3 : calcul des déterminants, comatrice")
Mc1 = M_([[2, 5, -1], [0, -3, 4], [0, 0, 2]])
c_c1 = [int(norm(c)) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [c == Mc1.det() for c in c_c1])
V.ok(Mc1.det() == -12 and c_c1[2] == Mc1.trace() and POINTS["c1"] == -12, "c1 : produit de la diagonale −12 ; 1 = trace ; schéma")
ok2 = []
for _ in range(15):
    A_ = alea(3)
    B_ = A_.copy()
    B_[1, :] = 3 * A_[1, :] - 4 * A_[0, :]
    ok2.append((B_.det() == A_.det(), B_.det() == 3 * A_.det()))
V.vf(Q["c2"], all(o[0] for o in ok2))
V.ok(all(o[1] for o in ok2) and M_([[1, 0, 0], [-4, 3, 0], [0, 0, 1]]).det() == 3 and POINTS["c2"] == 3,
     "c2 : L₂ ← 3L₂ − 4L₁ multiplie le déterminant par 3 (15 tirages) ; exemple de I₃ ; tableau")
al = [-1, 2, 3]
Mc3 = M_([[1, 1, 1], al, [t * t for t in al]])
V.saisies(Q["c3"], Mc3.det(), 0)
V.ok(Mc3.det() == 12 == (al[1] - al[0]) * (al[2] - al[0]) * (al[2] - al[1]) and POINTS["c3"][1] == 12
     and [d for _, _, d in POINTS["c3"][0]] == [3, 4, 1], "c3 : V(−1, 2, 3) = 3 × 4 × 1 = 12 ; tableau")
Mc4 = M_([[1, 0, 2, 1], [3, 0, 1, 0], [2, 5, 1, 3], [1, 0, 0, 2]])
et4c = Q["c4"]["etapes"]
V.ok(Mc4.det() == 55 and Mc4.minor(2, 1) == -11 and Mc4.cofactor(2, 1) == 11 and [Mc4[i, 1] for i in range(4)] == [0, 0, 5, 0]
     and [e.split()[0] for e in et4c] == ["Choisir", "Développer", "Calculer", "Conclure"] and et4c[3].endswith("55.$")
     and POINTS["c4"] == (-11, 55), "c4 : colonne 2 = (0, 0, 5, 0), mineur −11, Δ = 55 ; étapes dans l'ordre ; schéma")
z0 = all(A_ * com(A_).T == A_.det() * sp.eye(3) for A_ in [alea(3) for _ in range(10)])
Ans = M_([[4, 7], [1, 2]])
z1 = Ans.inv() == com(Ans) / Ans.det()
z2 = com(M_([[1, 0], [0, 0]])) == sp.zeros(2)
z3 = com(Ans) == M_([[2, -1], [-7, 4]])
uni = []
for _ in range(10):
    U = sp.eye(3)
    for _ in range(6):
        i, j = random.sample(range(3), 2)
        E = sp.eye(3)
        E[i, j] = random.randint(-2, 2)
        U = U * E
    uni.append(U)
z4 = all(U.det() in (1, -1) and all(c.is_integer for c in U.inv()) for U in uni)
V.cle(Q["c5"], [z0, z1, z2, z3, z4])
V.ok(Ans.det() == 1 and Ans.inv() == M_([[2, -7], [-1, 4]]) and com(M_([[1, 0], [0, 0]])) == M_([[0, 0], [0, 1]])
     and POINTS["c5"] == ([[2, -1], [-7, 4]], 1, [[1, 0], [0, 1]]),
     "c5 : A Com(A)ᵀ = det(A) I (10 tirages) ; inverse = Com(A)ᵀ ≠ Com(A) ; comatrice non nulle d'une matrice singulière ; unimodulaires ; schéma")

# ================================================================ épreuve
V.titre("Épreuve : une matrice et ses colonnes permutées")
m = sp.Symbol("m")
Am = M_([[1, 2, 1], [3, m, 0], [1, 1, 2]])
A = Am.subs(m, 11)
sg = rond(cyc(3, 1, 3), cyc(3, 2, 3))
V.ok(sp.expand(Am.det() - (m - 9)) == 0 and A.det() == 2 and sg == [3, 1, 2] and A == M_(FM.AM11),
     "contexte : det A_m = m − 9, det A₁₁ = 2, σ = (1 3)∘(2 3) = (1 3 2)")
c_x1 = [deux_lignes(c) for c in EQ["x1"]["choix"]]
V.cle(EQ["x1"], [c == sg for c in c_x1])
V.ok(c_x1[1] == rond(cyc(3, 2, 3), cyc(3, 1, 3)) == inv(sg) and len({tuple(c) for c in c_x1}) == 4
     and POINTS["x1"] == ([1, 3, 2], sg, inv(sg)), "x1 : σ = (1 3 2) ; l'ordre inverse donne σ⁻¹ ; tableau")
V.vf(EQ["x2"], eps(sg) == 1)
V.ok(eps(cyc(3, 1, 3)) == eps(cyc(3, 2, 3)) == -1 and POINTS["x2"] == (1, 1), "x2 : ε(σ) = (−1)² = 1 ; dessin du cycle")
V.saisies(EQ["x3"], sp.solve(Am.det(), m)[0], 0)
V.ok(sp.solve(Am.det(), m) == [9] and Am.minor(0, 2) == 3 - m and Am.minor(2, 2) == m - 6 and Am.minor(1, 2) == -1
     and POINTS["x3"] == ("3 - m", -1, "m - 6", "m - 9"), "x3 : développement selon la colonne 3 : (3 − m) + 2(m − 6) = m − 9 ; tableau")
vals4 = [(2 * A).det(), A.inv().det(), (A.T * A).det(), (-A).det()]
V.ok([norm(g) for g in EQ["x4"]["gauche"]] == [norm(t) for t in (r"\det(2A)", r"\det(A^{-1})", r"\det(A^\top A)", r"\det(-A)")]
     and [sp.sympify(norm(d).replace(BS + "frac{1}{2}", "1/2")) for d in EQ["x4"]["droite"]] == vals4
     and len(set(vals4)) == 4 and POINTS["x4"] == (2, 16, 4, -2),
     "x4 : 16, 1/2, 4, −2 recalculés (paires relues dans l'ordre) ; tableau")
C = [A[:, j] for j in range(3)]
d_x5 = M_.hstack(C[2], C[0], C[1]).det()
c_x5 = [sp.sympify(norm(c).replace(BS + "frac{1}{2}", "1/2")) for c in EQ["x5"]["choix"]]
V.cle(EQ["x5"], [c == d_x5 for c in c_x5])
V.ok(d_x5 == eps(sg) * A.det() == 2 and [C[sg[i] - 1] for i in range(3)] == [C[2], C[0], C[1]]
     and POINTS["x5"] == (2, -2, 2), "x5 : det(C₃, C₁, C₂) = ε(σ) det A = 2 ; deux échanges ; schéma")
CoA = com(A)
o0 = A.inv() == CoA / 2
o1 = CoA[0, 0] == 22
o2 = A.inv()[0, 1] == sp.Rational(-3, 2)
o3 = A * CoA.T == 2 * sp.eye(3)
o4 = all(c.is_integer for c in A.inv())
V.cle(EQ["x6"], [o0, o1, o2, o3, o4])
V.ok(CoA == M_(POINTS["x6"][0]) == M_([[22, -6, -8], [-3, 1, 1], [-11, 3, 5]]) and (CoA / 2)[0, 1] == -3
     and norm(r"22 & -6 & -8 \\ -3 & 1 & 1 \\ -11 & 3 & 5") in norm(EQ["x6"]["explication"]),
     "x6 : Com(A) recalculée, A⁻¹ = Com(A)ᵀ/2, [A⁻¹]₁,₂ = −3/2 ; ½Com(A) donne −3 ; schéma")
M7 = M_([[2, 4, 2, 0], [3, 11, 0, 0], [1, 1, 2, 0], [7, -2, 5, -1]])
V.saisies(EQ["x7"], M7.det(), 0)
V.ok(M7.det() == -4 and M7.minor(3, 3) == 2 * A.det() and M7[:3, :3] == M_.vstack(2 * A[0, :], A[1:, :])
     and POINTS["x7"] == (4, -4), "x7 : colonne 4, mineur 2 det A = 4, Δ = −4 ; schéma")


def Mt(t):
    return M_.hstack(*[C[t[j] - 1] for j in range(3)])


q0 = all(Mt(t).det() == eps(t) * A.det() for t in S3)
q1 = sum(Mt(t).det() for t in S3) == 6 * A.det()
q2 = sum(1 for t in S3 if Mt(t).det() == 2) == 3
q3 = all(Mt(rond(t, t2)).det() == Mt(t).det() * Mt(t2).det() for t in S3 for t2 in S3)
q4 = all(Mt(inv(t)).det() == Mt(t).det() for t in S3)
V.cle(EQ["x8"], [q0, q1, q2, q3, q4])
V.ok(sum(Mt(t).det() for t in S3) == 0 and POINTS["x8"][1] == [Mt(t).det() for t in POINTS["x8"][0]]
     and sorted(map(tuple, POINTS["x8"][0])) == sorted(map(tuple, S3)),
     "x8 : six déterminants ±2, somme nulle ; det M_{ττ'} ≠ det M_τ det M_{τ'} ; tableau des six τ")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
