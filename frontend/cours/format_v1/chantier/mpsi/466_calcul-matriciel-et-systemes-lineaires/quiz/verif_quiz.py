# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calcul matriciel et systèmes linéaires » (MPSI, notion 466).

Tout est recalculé par sympy : produits et puissances de matrices exactes, matrices génériques à coefficients
symboliques (affirmations générales : produit par une colonne, transposée d'un produit, antisymétrie, inverse de
la transposée, opérations élémentaires), systèmes résolus par linsolve, inverses exacts ; paires et étapes relues
dans l'ordre ; valeurs des figures relues dans POINTS ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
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


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def Em(i, j, n=3, p=None):
    M = sp.zeros(n, p or n)
    M[i - 1, j - 1] = 1
    return M


def T(i, j, lam, n=3):
    return sp.eye(n) + lam * Em(i, j, n)


def gen(n, p, nom):
    return sp.Matrix(n, p, lambda i, j: sp.Symbol(f"{nom}{i + 1}{j + 1}"))


def M_(rows):
    return sp.Matrix(rows)


def nul(M):
    return M.applyfunc(sp.simplify) == sp.zeros(*M.shape)


def tex(M):
    def c(v):
        v = sp.nsimplify(v)
        if v.q != 1:
            return ("-" if v < 0 else "") + "\\frac{%d}{%d}" % (abs(v.p), v.q)
        return str(v)
    lignes = [" & ".join(c(M[i, j]) for j in range(M.cols)) for i in range(M.rows)]
    return "$\\begin{pmatrix} " + " \\\\ ".join(lignes) + " \\end{pmatrix}$"


def indices(t):
    """« $E_{2,3}E_{3,1}$ » → [(2, 3), (3, 1)]."""
    return [(int(a), int(b)) for a, b in re.findall(r"E_\{(\d),(\d)\}", t)]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                  r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne)", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_467.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_405.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P7[0:2], P7[2:4], P7[4:7]], "les trois quiz se partagent les sept parties (2 + 2 + 3)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 9], "durées : 8, 8 et 9 min (9 min pour le quiz à trois parties)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les sept parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    "\\mathcal{M}_{2,3}(\\mathbb{R})$ et $B \\in \\mathcal{M}_{3,4}",
    "\\begin{pmatrix} 2 & -1 \\\\ 0 & 3 \\end{pmatrix}",
    "\\begin{pmatrix} 2 & 0 & -1 \\\\ 1 & 3 & 2 \\end{pmatrix}",
    "\\begin{pmatrix} 1 & 4 \\\\ -2 & 5 \\\\ 3 & 1 \\end{pmatrix}",
    "E_{2,3}E_{3,1}", "E_{3,2}E_{1,2}", "E_{1,3}E_{3,1}", "E_{3,1}E_{1,2}",
    "\\begin{pmatrix} 1 & 2 \\\\ 0 & 1 \\end{pmatrix}", "\\begin{pmatrix} 1 & 0 \\\\ 3 & 1 \\end{pmatrix}",
    "\\begin{pmatrix} 1 & -1 \\\\ 1 & 0 \\end{pmatrix}",
    "\\begin{pmatrix} 0 & 4 \\\\ -4 & 0 \\end{pmatrix}", "\\begin{pmatrix} 3 & -9 \\\\ 1 & -3 \\end{pmatrix}",
    "\\begin{pmatrix} 0 & 2 \\\\ \\frac{1}{2} & 0 \\end{pmatrix}", "\\begin{pmatrix} 1 & 2 \\\\ 0 & 0 \\end{pmatrix}",
    "T_{3,1}(4)", "3x - y = 2", "-6x + 2y = 1", "\\begin{pmatrix} 3 & 5 \\\\ 1 & 2 \\end{pmatrix}",
    "x + y + z = 6", "x + 2y + 3z = 14", "x + 3y + 6z = 25",
    "\\begin{pmatrix} 1 & 3 & 0 \\\\ 0 & 1 & 3 \\\\ 0 & 0 & 1 \\end{pmatrix}", "3E_{1,2} + 3E_{2,3}", "9E_{1,3}",
    "T_{1,2}(-3)", "T_{2,3}(-3)", "\\begin{pmatrix} 6 \\\\ 9 \\\\ m \\end{pmatrix}",
    "T_{2,3}(3)\\,T_{1,2}(3)", "D_2(3)",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["0 & 1 \\\\ 1 & 0", "1 & 0 \\\\ 0 & 0", "1 & 1 \\\\ 0 & 1", "0 & 2 \\\\ -2 & 0"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(enonces)],
     "matrices relevées dans les sources (permutation, projection, transvection, antisymétrique) : aucune n'est reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : matrices et produit matriciel")
A1, B1 = gen(2, 3, "a"), gen(3, 4, "b")
AB1 = A1 * B1
V.cle(Q["a1"], [AB1.shape == (2, 4) and B1.cols != A1.rows, AB1.shape == (3, 3), B1.cols == A1.rows, False])
V.ok(B1.cols != A1.rows and POINTS["a1"] == ((2, 3), (3, 4), (2, 4)), "a1 : (2 × 3)(3 × 4) = 2 × 4 ; BA exigerait 4 = 2 ; schéma")
M2 = M_([[2, -1], [0, 3]])
V.vf(Q["a2"], M2 == 2 * Em(1, 1, 2) - Em(1, 2, 2) + 3 * Em(2, 2, 2))
V.ok(POINTS["a2"] == [[2, -1], [0, 3]], "a2 : tableau des coefficients")
A3, B3 = M_([[2, 0, -1], [1, 3, 2]]), M_([[1, 4], [-2, 5], [3, 1]])
V.saisies(Q["a3"], (A3 * B3)[1, 1], 0)
V.ok(A3 * B3 == M_([[-1, 7], [1, 21]]) and M_(POINTS["a3"]) == A3 * B3, "a3 : AB = ((−1, 7), (1, 21)) ; schéma")
paires = [indices(g) for g in Q["a4"]["gauche"]]
prods = [Em(*p) * Em(*q) for p, q in paires]
attendus = [Em(*indices(d)[0]) if indices(d) else sp.zeros(3) for d in Q["a4"]["droite"]]
V.ok(prods == attendus and len({tuple(m) for m in attendus}) == 4
     and [M_(m) for m in POINTS["a4"]] == prods, "a4 : paires relues dans l'ordre, quatre valeurs distinctes ; tableau")
A5, X5 = gen(2, 3, "a"), gen(3, 1, "x")
B5 = gen(3, 4, "b")
v0 = nul(A5 * X5 - sum((X5[j] * A5[:, j] for j in range(3)), sp.zeros(2, 1)))
E12 = Em(1, 2, 2)
v1 = not (nul(E12 * E12) and E12 != sp.zeros(2))
v2 = all(nul((A5 * B5)[:, j] - A5 * B5[:, j]) for j in range(4))
v3 = A5 * M_([0, 1, 0]) == A5[:, 1]
v4 = A5.cols == A5.rows
V.cle(Q["a5"], [v0, v1, v2, v3, v4])
A5n, X5n = M_([[2, 1], [-1, 3]]), M_([3, 2])
V.ok(nul(E12 * E12) and A5n * X5n == M_([8, 3]) == 3 * A5n[:, 0] + 2 * A5n[:, 1]
     and POINTS["a5"] == ([[8], [3]], [[8], [3]], [[0, 0], [0, 0]]),
     "a5 : AX = 3C₁ + 2C₂ = (8, 3) ; E₁,₂² = 0 avec E₁,₂ ≠ 0 ; schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : transposée et anneau des matrices carrées")
Ab, Bb = gen(2, 3, "a"), gen(3, 2, "b")
ABt = (Ab * Bb).T
V.cle(Q["b1"], [nul(ABt - Bb.T * Ab.T), (Ab.T * Bb.T).shape == ABt.shape and nul(ABt - Ab.T * Bb.T),
                nul(ABt - Ab * Bb), (Bb * Ab).shape == ABt.shape and nul(ABt - Bb * Ab)])
V.ok((Ab.T * Bb.T).shape == (3, 3) and (Bb * Ab).shape == (3, 3) and POINTS["b1"] == ((2, 2), (2, 2), (3, 3)),
     "b1 : A^T B^T et BA sont de taille 3 × 3 ; (AB)^T = B^T A^T ; tableau des tailles")
U, Vm = M_([[1, 2], [0, 1]]), M_([[1, 0], [3, 1]])
V.vf(Q["b2"], U * Vm == Vm * U)
V.ok(U * Vm == M_([[7, 2], [3, 1]]) and Vm * U == M_([[1, 2], [3, 7]]) and POINTS["b2"] == ([[7, 2], [3, 1]], [[1, 2], [3, 7]]),
     "b2 : UV = ((7, 2), (3, 1)) ≠ VU = ((1, 2), (3, 7)) ; schéma")
R = M_([[1, -1], [1, 0]])
ordre = next(n for n in range(1, 50) if R ** n == sp.eye(2))
V.saisies(Q["b3"], ordre, 0)
V.ok(ordre == 6 and R ** 3 == -sp.eye(2) and [M_(p) for p in POINTS["b3"]] == [R ** k for k in range(1, 7)],
     "b3 : A³ = −I₂, premier n tel que Aⁿ = I₂ : 6 ; tableau des puissances")
Ms = [M_([[0, 4], [-4, 0]]), M_([[3, -9], [1, -3]]), M_([[0, 2], [sp.Rational(1, 2), 0]]), M_([[1, 2], [0, 0]])]
props = [lambda m: m.T == -m, lambda m: m ** 2 == sp.zeros(2), lambda m: m ** 2 == sp.eye(2), lambda m: m ** 2 == m]
table = [[bool(pr(m)) for pr in props] for m in Ms]
V.ok([norm(g) for g in Q["b4"]["gauche"]] == [norm(tex(m)) for m in Ms]
     and Q["b4"]["droite"] == ["$A^\\top = -A$", "$A^2 = 0$", "$A^2 = I_2$", "$A^2 = A$"]
     and table == [[i == j for j in range(4)] for i in range(4)],
     "b4 : chaque matrice vérifie sa propriété et aucune autre (paires relues dans l'ordre)")
V.ok([M_(c) for c in POINTS["b4"][0]] == [m ** 2 for m in Ms] and [M_(t) for t in POINTS["b4"][1]] == [m.T for m in Ms],
     "b4 : transposées et carrés du tableau")
a, b_, c = sp.symbols("a b c")
Asym = M_([[0, a, b_], [-a, 0, c], [-b_, -c, 0]])
w0 = nul((Asym ** 2).T - Asym ** 2)
Nst = M_([[0, a, b_], [0, 0, c], [0, 0, 0]])
w1 = nul(Nst ** 3)
w2 = not (E12 ** 2 == sp.zeros(2) and E12 != sp.zeros(2))
U5, V5 = M_([[1, 1], [0, 2]]), M_([[2, 0], [0, 1]])
w3 = U5 * V5 == V5 * U5
G = gen(2, 2, "g")
w4 = nul((G.T).inv() - (G.inv()).T)
V.cle(Q["b5"], [w0, w1, w2, w3, w4])
V.ok(U5 * V5 == M_([[2, 1], [0, 2]]) and V5 * U5 == M_([[2, 2], [0, 2]])
     and [M_(m) for m in POINTS["b5"]] == [M_([[0, 2, 5], [0, 0, -1], [0, 0, 0]]) ** k for k in (2, 3)]
     and POINTS["b5"][1] == [[0] * 3] * 3, "b5 : contre-exemples UV ≠ VU et E₁,₂ ; N³ = 0 sur le schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : opérations élémentaires, systèmes et inverse")
A3g = gen(3, 3, "a")
P3 = T(3, 1, 4) * A3g
L = [A3g[i, :] for i in range(3)]
C = [A3g[:, j] for j in range(3)]


def lignes(*Ls):
    return sp.Matrix.vstack(*Ls)


def colonnes(*Cs):
    return sp.Matrix.hstack(*Cs)


V.cle(Q["c1"], [nul(P3 - lignes(L[0], L[1], L[2] + 4 * L[0])), nul(P3 - lignes(L[0] + 4 * L[2], L[1], L[2])),
                nul(P3 - colonnes(C[0], C[1], C[2] + 4 * C[0])), nul(P3 - colonnes(C[0] + 4 * C[2], C[1], C[2]))])
V.ok(M_(POINTS["c1"]) == T(3, 1, 4), "c1 : T₃,₁(4) du schéma")
xx, yy, zz = sp.symbols("x y z")
sol2 = sp.linsolve([3 * xx - yy - 2, -6 * xx + 2 * yy - 1], [xx, yy])
V.vf(Q["c2"], sol2 == sp.EmptySet)
d1, d2 = (lambda t: 3 * t - 2), (lambda t: 3 * t + sp.Rational(1, 2))
V.ok((-6 * xx + 2 * yy - 1) + 2 * (3 * xx - yy - 2) == -5 and abs(POINTS["c2"][0] - 2.5) < 1e-9
     and all(abs(px - qx) < 1e-9 for p, q in zip(POINTS["c2"][1], [(0, d1(0), d2(0)), (1, d1(1), d2(1))]) for px, qx in zip(p, q)),
     "c2 : L₂ + 2L₁ donne 0 = 5 ; droites y = 3x − 2 et y = 3x + 1/2 (écart 5/2) sur le schéma")
A3c = M_([[3, 5], [1, 2]])
V.saisies(Q["c3"], A3c.inv()[0, 1], 0)
V.ok(A3c.det() == 1 and A3c.inv() == M_([[2, -5], [-1, 3]])
     and POINTS["c3"] == (1, [[2, -5], [-1, 3]], [[1, 0], [0, 1]]), "c3 : ad − bc = 1, A⁻¹ = ((2, −5), (−1, 3)) ; schéma")
eqs = [xx + yy + zz - 6, xx + 2 * yy + 3 * zz - 14, xx + 3 * yy + 6 * zz - 25]
e2, e3 = sp.expand(eqs[1] - eqs[0]), sp.expand(eqs[2] - eqs[0])
e3b = sp.expand(e3 - 2 * e2)
V.ok(sp.linsolve(eqs, [xx, yy, zz]) == sp.FiniteSet((1, 2, 3)) and e2 == yy + 2 * zz - 8 and e3 == 2 * yy + 5 * zz - 19
     and e3b == zz - 3 and [q_.split()[0] for q_ in Q["c4"]["etapes"]] == ["$L_2", "$L_3", "Remontée", "Enfin"]
     and "y + 2z = 8" in Q["c4"]["etapes"][0] and "2y + 5z = 19" in Q["c4"]["etapes"][0] and "z = 3" in Q["c4"]["etapes"][1]
     and POINTS["c4"] == [[1, 1, 1, 6], [0, 1, 2, 8], [0, 0, 1, 3]],
     "c4 : éliminations relues, système échelonné, solution unique (1, 2, 3) ; étapes dans l'ordre ; tableau")
sing = M_([[2, 5], [0, 0]])
u0 = sing.det() == 0 and sing * M_([5, -2]) == sp.zeros(2, 1) and all(
    m.nullspace() == [] for m in (A3c, R, U, Vm, M_([[1, 3, 0], [0, 1, 3], [0, 0, 1]])))
X0, Y0 = M_([1, 2]), M_([5, -2])
u1 = sing * (X0 + 7 * Y0) == sing * X0
Bc = A3c.inv()
u2 = A3c * Bc == sp.eye(2) and Bc * A3c == sp.eye(2) and nul(G * (G.inv()) - sp.eye(2)) and nul(G.inv() * G - sp.eye(2))
lam = sp.Symbol("lambda", nonzero=True)
u3 = nul(T(1, 2, lam, 2) * T(1, 2, 1 / lam, 2) - sp.eye(2))
tri = M_([[a, b_, c], [0, 0, a], [0, 0, b_]])
u4 = sp.expand(tri.det()) != 0
V.cle(Q["c5"], [u0, u1, u2, u3, u4])
V.ok(nul(T(1, 2, lam, 2) * T(1, 2, -lam, 2) - sp.eye(2)) and (T(1, 2, lam, 2) * T(1, 2, 1 / lam, 2))[0, 1] == lam + 1 / lam
     and POINTS["c5"][0] == [[0], [0]] and [sp.Rational(v.numerator, v.denominator) for v in POINTS["c5"][1]]
     == [l + sp.Rational(1, l) for l in (1, 2, 3)],
     "c5 : T₁,₂(λ)T₁,₂(−λ) = I, mais T₁,₂(λ)T₁,₂(1/λ) = I + (λ + 1/λ)E₁,₂ ; (2, 5 ; 0, 0)(5, −2) = 0 ; schéma")

# ================================================================ épreuve
V.titre("Épreuve : A = I₃ + N")
A = M_([[1, 3, 0], [0, 1, 3], [0, 0, 1]])
N = A - sp.eye(3)
V.ok(norm(tex(A)) in norm(EXO["contexte"]), "contexte : la matrice A de l'énoncé est celle des calculs")
V.cle(Q["x1"], [N == 3 * Em(1, 2) + 3 * Em(2, 3), N == 3 * Em(2, 1) + 3 * Em(3, 2), N == Em(1, 2) + Em(2, 3),
                N == 3 * Em(1, 1) + 3 * Em(2, 2)])
V.ok(M_(POINTS["x1"]) == N, "x1 : N du schéma")
V.vf(Q["x2"], A.T.is_lower and (A + A.T).is_symmetric())
V.ok(not A.T.is_upper and [M_(m) for m in POINTS["x2"]] == [A.T, A + A.T], "x2 : A^T et A + A^T du schéma")
V.saisies(Q["x3"], (N ** 2)[0, 2], 0)
V.ok(N ** 2 == 9 * Em(1, 3) and N ** 3 == sp.zeros(3) and Em(1, 2) * Em(2, 3) == Em(1, 3)
     and [M_(m) for m in POINTS["x3"]] == [Em(1, 2) ** 2, Em(1, 2) * Em(2, 3), Em(2, 3) * Em(1, 2), Em(2, 3) ** 2, N ** 2],
     "x3 : N² = 9E₁,₃ (seul E₁,₂E₂,₃ survit), N³ = 0 ; tableau")
binome = all(A ** n == sp.eye(3) + n * N + sp.binomial(n, 2) * N ** 2 for n in range(0, 12))
V.ok(binome and [q_.split()[0] for q_ in Q["x4"]["etapes"]] == ["$A", "$N^2", "Formule", "Coefficient"]
     and "N^k = 0" in Q["x4"]["etapes"][1] and all((A ** n)[0, 2] == 9 * sp.binomial(n, 2) for n in range(0, 12))
     and POINTS["x4"] == [(3 * n, 9 * n * (n - 1) // 2) for n in range(1, 5)],
     "x4 : Aⁿ = I₃ + nN + C(n, 2)N² pour n = 0 à 11, [Aⁿ]₁,₃ = 9C(n, 2) ; étapes dans l'ordre ; tableau")
P23 = M_([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
LA = [A[i, :] for i in range(3)]
CA = [A[:, j] for j in range(3)]
ops = [lignes(LA[0] - 3 * LA[1], LA[1], LA[2]), lignes(LA[0], LA[1] - 3 * LA[2], LA[2]),
       colonnes(CA[0], CA[1], CA[2] - 3 * CA[1]), lignes(LA[0], LA[2], LA[1])]
produits = [T(1, 2, -3) * A, T(2, 3, -3) * A, A * T(2, 3, -3), P23 * A]
V.ok(Q["x5"]["droite"] == ["$T_{1,2}(-3)\\,A$", "$T_{2,3}(-3)\\,A$", "$A\\,T_{2,3}(-3)$", "$P_{2,3}\\,A$"]
     and [[ops[i] == produits[j] for j in range(4)] for i in range(4)] == [[i == j for j in range(4)] for i in range(4)],
     "x5 : chaque opération est réalisée par son produit et par aucun autre (paires relues dans l'ordre)")
nulg = nul(T(2, 3, -3) * A3g - lignes(L[0], L[1] - 3 * L[2], L[2])) and nul(A3g * T(2, 3, -3) - colonnes(C[0], C[1], C[2] - 3 * C[1]))
V.ok(nulg and [M_(m) for m in POINTS["x5"][:4]] == produits and M_(POINTS["x5"][4]) == T(1, 2, -3) * T(2, 3, -3) * A,
     "x5 : vérifié aussi sur une matrice générique ; tableau")
compat = [k for k in range(-10, 11) if sp.linsolve((N, M_([6, 9, k])), [xx, yy, zz]) != sp.EmptySet]
V.saisies(Q["x6"], compat[0], 0)
V.ok(compat == [0] and N * M_([7, 2, 3]) == M_([6, 9, 0]) and POINTS["x6"] == ([[0, 3, 0], [0, 0, 3], [0, 0, 0]], [[6], [9], [0]]),
     "x6 : seul m = 0 rend le système compatible ; alors y = 2, z = 3, x libre ; tableau")
Ai = A.inv()
V.cle(Q["x7"], [Ai == sp.eye(3) - N + N ** 2, Ai == sp.eye(3) - N, Ai[0, 2] == 9,
                Ai == sp.eye(3) + (-1) * N + sp.Rational(-1 * -2, 2) * N ** 2, A.det() == 0])
V.ok(A.det() == 1 and N.det() == 0 and A * (sp.eye(3) - N) == sp.eye(3) - N ** 2 != sp.eye(3)
     and [M_(m) for m in POINTS["x7"]] == [Ai, sp.eye(3), (sp.eye(3) + N) * (sp.eye(3) - N)],
     "x7 : A⁻¹ = I₃ − N + N² = ((1, −3, 9), (0, 1, −3), (0, 0, 1)) ; (I + N)(I − N) = I − N² ≠ I ; schéma")
D2 = sp.diag(1, 3, 1)
V.cle(Q["x8"], [T(2, 3, 3) * T(1, 2, 3) == A, T(1, 2, 3) * T(2, 3, 3) == A, T(1, 2, 3) + T(2, 3, 3) == A,
                D2 * T(1, 2, 1) == A])
V.ok(T(1, 2, 3) * T(2, 3, 3) == A + 9 * Em(1, 3) and [M_(m) for m in POINTS["x8"]] == [A, A + 9 * Em(1, 3)],
     "x8 : T₂,₃(3)T₁,₂(3) = A, T₁,₂(3)T₂,₃(3) = A + 9E₁,₃ ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
