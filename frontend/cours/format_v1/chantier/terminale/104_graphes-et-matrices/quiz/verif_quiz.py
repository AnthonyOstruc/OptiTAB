# -*- coding: utf-8 -*-
"""Vérifications du quiz « Graphes et matrices » (notion 104) : calcul matriciel exact (sympy), matrices LaTeX
relues depuis le quiz, chemins d'un graphe orienté énumérés un par un et comparés aux puissances de M.

    python verif_quiz.py
"""
import itertools
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
Mx = sp.Matrix


def lit(tex):
    """Toutes les matrices NUMÉRIQUES pmatrix d'un texte LaTeX, en sympy (virgule décimale acceptée)."""
    res = []
    for corps in re.findall(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", tex, re.S):
        lignes = [l.strip() for l in corps.split(r"\\")]
        cellules = [[c.strip().replace("{,}", ".") for c in l.split("&")] for l in lignes]
        if all(re.fullmatch(r"-?\d+(\.\d+)?", c) for l in cellules for c in l):
            res.append(Mx([[sp.nsimplify(c) for c in l] for l in cellules]))
    return res


def une(tex):
    m = lit(tex)
    assert len(m) == 1, tex
    return m[0]


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — taille du produit")
A, B = sp.ones(3, 2), sp.ones(2, 4)
V.ok((A * B).shape == (3, 4), "3 × 2 par 2 × 4 : 3 × 4")
V.cle(Q["a1"], [True, False, False, False])

V.titre("a2 — non commutatif")
a2 = lit(Q["a2"]["explication"])
V.ok(a2[0] * a2[1] == a2[2] and a2[1] * a2[0] == a2[3] and a2[2] != a2[3], "contre-exemple du corrigé")
V.vf(Q["a2"], a2[0] * a2[1] == a2[1] * a2[0])

V.titre("a3 — (AB)21")
A3, B3 = lit(Q["a3"]["enonce"])
V.ok([list(A3.row(i)) for i in range(2)] == POINTS["a3"][0] and [list(B3.row(i)) for i in range(2)] == POINTS["a3"][1], "figure a3 : mêmes matrices")
V.ok((A3 * B3)[1, 0] == 11 and (B3 * A3)[1, 0] != 11, f"AB = {(A3 * B3).tolist()}")
V.saisies(Q["a3"], (A3 * B3)[1, 0])

V.titre("a4 — déterminants")
V.ok([une(g).det() for g in Q["a4"]["gauche"]] == [int(d.strip("$")) for d in Q["a4"]["droite"]], "déterminants associés")

V.titre("a5 — inverse et système")
A5 = une(Q["a5"]["enonce"])
inv = lit(Q["a5"]["choix"][0])[0]
V.ok(A5.det() == 1 and A5 * inv == sp.eye(2) and inv * A5 == sp.eye(2), "A⁻¹ conforme")
sol = A5.inv() * Mx([4, 7])
P, Qm = Mx([[1, 2], [3, 5]]), Mx([[2, 1], [1, 1]])
V.cle(Q["a5"], [A5 * inv == sp.eye(2), une(Q["a5"]["choix"][1]).det() != 0, sol == Mx([1, 1]),
                (P * Qm).inv() == P.inv() * Qm.inv(), True])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — D^5")
D = une(Q["b1"]["enonce"])
V.cle(Q["b1"], [une(c) == D ** 5 for c in Q["b1"]["choix"]])

V.titre("b2 — symétrie d'axe (Oy)")
S = une(Q["b2"]["enonce"])
x, y = sp.symbols("x y")
V.vf(Q["b2"], S * Mx([x, y]) == Mx([-x, y]))

V.titre("b3 — A^10")
A = une(Q["b3"]["enonce"].split("On admet")[0])
V.ok(all(A ** k == Mx([[1, 2 * k], [0, 1]]) for k in range(0, 15)), "A^n = [[1, 2n], [0, 1]] (n < 15)")
V.saisies(Q["b3"], (A ** 10)[0, 1])

V.titre("b4 — U(n+1) = AU(n) + C")
A, C = lit(Q["b4"]["enonce"])
L = (sp.eye(2) - A).inv() * C
V.ok(L == Mx([4, 5]) and L == A * L + C, "L = (4 ; 5) = AL + C")
U0 = Mx([sp.Rational(1, 3), -2])
U = U0
for n in range(1, 8):
    U = A * U + C
    V.ok(U == A ** n * (U0 - L) + L, f"U_{n} = A^n(U0 - L) + L") if n in (1, 7) else None

V.titre("b5 — rotations")
R = une(Q["b5"]["enonce"])
V.ok(R == Mx([[sp.cos(sp.pi / 2), -sp.sin(sp.pi / 2)], [sp.sin(sp.pi / 2), sp.cos(sp.pi / 2)]]), "R = rotation π/2")
M, Mp = POINTS["b5"]
V.ok(R * Mx(M) == Mx(Mp) == Mx([1, 3]), "figure : M(3 ; -1) → M'(1 ; 3)")
H = une(Q["b5"]["choix"][1])
Aa, Bb = Mx([[1, 2], [0, 1]]), Mx([[0, 1], [1, 0]])
V.cle(Q["b5"], [R * Mx([3, -1]) == Mx([1, 3]), H == 2 * sp.eye(2), Bb * Aa == Aa * Bb, R ** 2 == -sp.eye(2), R ** 4 == sp.eye(2)])

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — K6")
V.cle(Q["c1"], [int(re.search(r"\d+", c).group()) == len(list(itertools.combinations(range(6), 2))) for c in Q["c1"]["choix"]])

V.titre("c2 — somme des degrés")
existe = False
for aretes in itertools.chain.from_iterable(itertools.combinations(list(itertools.combinations(range(4), 2)), k) for k in range(7)):
    deg = sorted(sum(1 for a in aretes if s in a) for s in range(4))
    existe = existe or deg == [1, 2, 3, 3]
V.vf(Q["c2"], existe)

IDS_AD = ['c4']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("c3, c4, c5 — graphe K")
S_ = POINTS["K"]["sommets"]
arcs = set(POINTS["K"]["arcs"])
Mk = Mx([[1 if (u, v) in arcs else 0 for v in S_] for u in S_])
M4 = une(Q["c4"]["enonce"])
V.ok(Mk == M4, "matrice de l'énoncé = arcs de la figure")


def chemins(u, v, n):
    return [c for c in itertools.product(S_, repeat=n - 1)
            if all((a, b) in arcs for a, b in zip((u,) + c, c + (v,)))]


ch = chemins("E", "H", 2)
V.ok(len(ch) == 2 == (Mk ** 2)[0, 3] and set(ch) == {("F",), ("G",)}, f"chemins E→H de longueur 2 : {ch}")
V.saisies(Q["c3"], len(ch))
V.ok(all(len(chemins(u, v, n)) == (Mk ** n)[S_.index(u), S_.index(v)] for u in S_ for v in S_ for n in (1, 2, 3, 4)),
     "théorème : (M^n)ij = nombre de chemins (n ≤ 4, tous les couples)")
M2 = Mk ** 2
V.ok([list(M2.row(i)) for i in range(4)] == [list(une(d)) for d in Q["c4"]["droite"]], f"lignes de M² : {M2.tolist()}")
fort = all(any((Mk ** n)[i, j] > 0 for n in range(1, 5)) for i in range(4) for j in range(4))
V.cle(Q["c5"], [True, (Mk ** 3)[0, 0] == 2, M2[2, 0] == 0, False, fort])
V.ok(len(chemins("E", "E", 3)) == 2, "2 chemins E → E de longueur 3 (énumérés)")

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — u(n+2) = 3u(n+1) - 2u(n)")
u = [1, 3]
for _ in range(30):
    u.append(3 * u[-1] - 2 * u[-2])
A = Mx([[3, -2], [1, 0]])
V.cle(Q["x1"], [all(une(c) * Mx([u[n + 1], u[n]]) == Mx([u[n + 2], u[n + 1]]) for n in range(10)) for c in Q["x1"]["choix"]])
V.saisies(Q["x2"], u[2])
P = lit(EXO["contexte"])[0]
Pi = une(Q["x3"]["enonce"])
V.vf(Q["x3"], P.det() != 0 and P * Pi == sp.eye(2))
Dd = P.inv() * A * P
V.ok(Dd == Mx([[2, 0], [0, 1]]) and lit(Q["x4"]["explication"])[-1] == Dd, "D = P⁻¹AP = diag(2, 1)")
V.saisies(Q["x4"], Dd[0, 0])
V.ok(all(A ** n == P * Dd ** n * P.inv() for n in range(12)), "A^n = P D^n P⁻¹ (n < 12)")
U0 = Mx([u[1], u[0]])
V.cle(Q["x6"], [une(c) == P.inv() * U0 for c in Q["x6"]["choix"]])
n = sp.symbols("n", integer=True, nonnegative=True)
Un = P * sp.diag(2 ** n, 1) * P.inv() * U0
V.ok(sp.simplify(Un[1] - (2 ** (n + 1) - 1)) == 0 and sp.simplify(Un[0] - (2 ** (n + 2) - 1)) == 0, "U_n = (2^(n+2) - 1 ; 2^(n+1) - 1)")
V.ok(all(u[k] == 2 ** (k + 1) - 1 for k in range(30)), "u_n = 2^(n+1) - 1 (n < 30)")
V.saisies(Q["x7"], 2)
V.cle(Q["x8"], [u[10] == 2047, True, A ** 2 == A.applyfunc(lambda c: c ** 2), all(u[k] % 2 == 0 for k in range(1, 30)),
                all(Mx([u[k + 1], u[k]]) == A ** k * U0 for k in range(15))])

V.fin()
