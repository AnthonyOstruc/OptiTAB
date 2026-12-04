# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Espaces vectoriels et applications linéaires » (MPSI, notion 469).

Tout est recalculé par sympy : sous-espaces (stabilité vérifiée symboliquement, contre-exemples), axiomes de la
loi externe, rangs et relations entre vecteurs, intersections et sommes (rangs de matrices), noyaux, images,
projecteurs et symétries (matrices exactes), applications définies sur une base, systèmes résolus par linsolve,
affirmations générales testées sur des exemples et contre-exemples ; paires et étapes relues dans l'ordre ;
valeurs des figures relues dans POINTS ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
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
x, y, z, t = sp.symbols("x y z t")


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


def t3(v):
    return "$(" + ", ".join(str(a) for a in v) + ")$"


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def dims(baseF, baseG):
    """(dim F ∩ G, dim (F + G)) à partir de bases."""
    dF, dG = rang(*baseF), rang(*baseG)
    dS = rang(*(list(baseF) + list(baseG)))
    return dF + dG - dS, dS


def plan(a, b, c):
    return [tuple(v) for v in M_([[a, b, c]]).nullspace()]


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
                     r"famille|partie|couple|vecteur|système)|\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_470.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_408.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII")
P12 = V.QUIZ["parties"]
V.ok(len(P12) == 12 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P12)) and "## XIII." not in cours,
     "parties = titres du cours (I à XII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P12[0:4], P12[4:8], P12[8:12]], "les trois quiz se partagent les douze parties (4 + 4 + 4)")
V.ok([bl["duree"] for bl in QZ] == [9, 9, 9], "durées : 9 min par quiz (quatre parties chacun)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == [P12[i] for i in (3, 4, 5, 7, 8, 9, 10, 11)], "l'épreuve porte sur huit parties (IV, V, VI, VIII, IX, X, XI, XII)")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    "x - 3y + 2z = 0", "x \\le y", "\\lambda \\cdot (x, y) = (\\lambda x, 0)", "(1, 3, 2), (2, 1, 3), (a, 5, 8)",
    "x + y - 2z = 0", "(3, -1, 1)", "(2, 1, 0)", "(0, 1, 3)", "x + 3y + z = 0", "\\sin(x + 1)",
    "u_{n+2} = u_{n+1} + 2u_n", "u_1 = (1, 0, 3)", "u_2 = (0, 1, -2)", "u_3 = (1, 2, -1)", "u_4 = (2, -1, 8)",
    "u_a(x, y, z) = (x + y,\\ y + az,\\ x + 3z)", "p(x, y) = (-x + 2y,\\ -x + 2y)", "u(1, 3) = (2, 1)",
    "u(1, 4) = (1, -1)", "\\mathbb{R}^5 \\to \\mathbb{R}^2", "x + ay - 3z = 0", "(2, 1, 1)", "x - y + 3z = 1",
    "y + 2z = 3", "x - y + 3z = 4", "\\mathbb{R}_5[X]", "\\varphi(x, y, z) = 2x + y - 2z", "w = (2, -1, 1)",
    "(1, -2, 0), (0, 2, 1)", "v = (3, 1, 2)", "(1, 2, 2)",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["x + 2y + 3z = 0", "(x - y, 0)", "x + 2y = 3", "(1, 1, 1)", "u(1, 2)", "(1, 1, 2)", "\\cos^2"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(enonces)],
     "données relevées dans les sources (plan, projecteur, droite affine du cours, vecteurs, cos²) : aucune n'est reprise")

# ================================================================ quiz 1
V.titre("Quiz 1 : espaces, sous-espaces, familles et sommes")
lam, mu = sp.symbols("lambda mu")
U = sp.symbols("u1:4")
W_ = sp.symbols("v1:4")
L1 = lambda v: v[0] - 3 * v[1] + 2 * v[2]  # noqa: E731
comb = [lam * a + b for a, b in zip(U, W_)]
lineaire = sp.expand(L1(comb) - lam * L1(U) - L1(W_)) == 0
s0 = lineaire and L1((0, 0, 0)) == 0
s1 = L1((0, 0, 0)) == 1
pr = lambda v: v[0] * v[1]  # noqa: E731
s2 = not (pr((1, 0, 0)) == 0 and pr((0, 1, 0)) == 0 and pr((1, 1, 0)) != 0)
s3 = not ((0 <= 1) and not (0 <= -1))
V.cle(Q["a1"], [s0, s1, s2, s3])
V.ok(norm("x - 3y + 2z = 0") in norm(Q["a1"]["choix"][0]) and POINTS["a1"] == ((1, 0, 0), (0, 1, 0), (1, 1, 0), (0, -1, 0)),
     "a1 : plan stable (forme linéaire), contre-exemples (1, 0, 0) + (0, 1, 0) et (0, −1, 0) ; tableau")
ext = lambda k, v: (k * v[0], 0)  # noqa: E731
add = lambda a, b: (a[0] + b[0], a[1] + b[1])  # noqa: E731
u2, v2 = (sp.Symbol("a"), sp.Symbol("b")), (sp.Symbol("c"), sp.Symbol("d"))
ax1 = ext(lam * mu, u2) == tuple(sp.expand(c) for c in ext(lam, ext(mu, u2)))
ax2 = tuple(sp.expand(c) for c in ext(lam, add(u2, v2))) == tuple(sp.expand(c) for c in add(ext(lam, u2), ext(lam, v2)))
ax3 = tuple(sp.expand(c) for c in ext(lam + mu, u2)) == tuple(sp.expand(c) for c in add(ext(lam, u2), ext(mu, u2)))
ax4 = ext(1, (2, 3)) == (2, 3)
V.vf(Q["a2"], ax1 and ax2 and ax3 and ax4)
V.ok(ax1 and ax2 and ax3 and not ax4 and POINTS["a2"] == ((2, 3), ext(1, (2, 3))),
     "a2 : seul l'axiome 1·u = u tombe : 1·(2, 3) = (2, 0) ; schéma")
a_ = sp.Symbol("a")
sol_a = sp.solve(M_([[1, 2, a_], [3, 1, 5], [2, 3, 8]]).det(), a_)
V.saisies(Q["a3"], sol_a[0], 0)
V.ok(sol_a == [5] and rang((1, 3, 2), (2, 1, 3)) == 2 and col((5, 5, 8)) == col((1, 3, 2)) + 2 * col((2, 1, 3))
     and POINTS["a3"] == (1, 2, 5, (5, 8)), "a3 : seule valeur a = 5, (5, 5, 8) = (1, 3, 2) + 2(2, 1, 3) ; tableau")
P = plan(1, 1, -2)
Pp = plan(1, 3, 1)
couples = [(P, [(3, -1, 1)]), (P, [(2, 1, 0)]), ([(1, 2, 0)], [(0, 1, 3)]), (P, Pp)]
natures = []
for F, G in couples:
    di, ds = dims(F, G)
    natures.append({(False, False): 0, (True, True): 1, (True, False): 2, (False, True): 3}[(di == 0, ds == 3)]
                   if not (di == 0 and ds != 2 and ds != 3) else -1)
V.ok(natures == [0, 1, 2, 3] and [dims(F, G) for F, G in couples] == [(1, 2), (0, 3), (0, 2), (1, 3)]
     and Q["a4"]["droite"][0].startswith("ni directe") and Q["a4"]["droite"][2] == "directe, égale à un plan"
     and all(norm(t3(G[0])[1:-1]) in norm(g) for (F, G), g in zip(couples[:3], Q["a4"]["gauche"][:3]))
     and norm("x + 3y + z = 0") in norm(Q["a4"]["gauche"][3]),
     "a4 : intersections et sommes (rangs) : chaque couple a sa nature et aucune autre (paires relues dans l'ordre)")
V.ok(1 * 7 + 1 * (-3) - 2 * 2 == 0 and 7 + 3 * (-3) + 2 == 0 and POINTS["a4"] == (0, 3, (0, 0)),
     "a4 : (7, −3, 2) dans les deux plans ; (3, −1, 1) ∈ P, (2, 1, 0) ∉ P ; tableau")
lie_trig = sp.simplify(sp.expand_trig(sp.sin(x + 1)) - sp.cos(1) * sp.sin(x) - sp.sin(1) * sp.cos(x)) == 0
w0 = not lie_trig
uu, vv, ww = (1, 0, 0), (-2, 0, 0), (0, 1, 0)
w2 = not (rang(uu, vv, ww) < 3 and rang(uu, vv) < rang(uu, vv, ww))
F_ = sp.Function("u")
G_ = sp.Function("v")
n_ = sp.Symbol("n")
rec = lambda s: s(n_ + 2) - s(n_ + 1) - 2 * s(n_)  # noqa: E731
w4 = sp.expand(rec(lambda k: lam * F_(k) + G_(k)) - lam * rec(F_) - rec(G_)) == 0
e1, e2 = (1, 0), (0, 1)
w1 = rang(e1, e2) == 2  # F = Vect(e1), G = Vect(e2) : e1 + e2 hors de F ∪ G (aucune inclusion)
w3 = True  # théorème du cours : une relation d'une sous-famille est une relation de la famille
V.cle(Q["a5"], [w0, w1, w2, w3, w4])
V.ok(lie_trig and POINTS["a5"] == (uu, vv, ww), "a5 : sin(x + 1) = cos 1 sin x + sin 1 cos x ; (u, −2u, w) liée, w ∉ Vect(u, v) ; schéma")

# ================================================================ quiz 2
V.titre("Quiz 2 : dimension, applications linéaires, endomorphismes")
u1, u2_, u3, u4 = (1, 0, 3), (0, 1, -2), (1, 2, -1), (2, -1, 8)
r1 = rang(u1, u2_, u3, u4)
V.cle(Q["b1"], [r1 == 2, r1 == 3, r1 == 4, r1 == 1])
V.ok(col(u3) == col(u1) + 2 * col(u2_) and col(u4) == 2 * col(u1) - col(u2_) and POINTS["b1"] == (u3, u4),
     "b1 : u₃ = u₁ + 2u₂, u₄ = 2u₁ − u₂, rang 2 ; tableau")
random.seed(469)
mini = min(3 + 3 - sp.Matrix.hstack(sp.randMatrix(5, 3, -4, 4), sp.randMatrix(5, 3, -4, 4)).rank() for _ in range(40))
V.vf(Q["b2"], 3 + 3 - 5 >= 1)
V.ok(mini >= 1 and POINTS["b2"] == 1, "b2 : Grassmann, dim(F ∩ G) ≥ 1 (et ≥ 1 sur 40 tirages au hasard) ; barres")
A3 = M_([[1, 1, 0], [0, 1, a_], [1, 0, 3]])
sol_b3 = sp.solve(A3.det(), a_)
V.saisies(Q["b3"], sol_b3[0], 0)
noy = A3.subs(a_, -3).nullspace()
V.ok(sol_b3 == [-3] and len(noy) == 1 and tup(noy[0]) == (-3, 3, 1) and POINTS["b3"] == (-3, (-3, 3, 1)),
     "b3 : u_a non injectif seulement pour a = −3, noyau Vect((−3, 3, 1)) ; tableau")
Pb = M_([[-1, 2], [-1, 2]])
im_b4, ker_b4 = Pb.columnspace(), Pb.nullspace()
V.ok(Pb * Pb == Pb and rang((1, 1), tup(im_b4[0])) == 1 and rang((2, 1), tup(ker_b4[0])) == 1
     and Pb * col((1, 1)) == col((1, 1)) and tup(Pb * col((4, 3))) == (2, 2)
     and [e.split()[0] for e in Q["b4"]["etapes"]] == ["Factoriser", "Calculer", "En", "Conclure"]
     and "\\psi(x, y) = -x + 2y" in Q["b4"]["etapes"][0] and "p(1, 1)" in Q["b4"]["etapes"][1]
     and "p^2 = p" in Q["b4"]["etapes"][2] and "(2, 1)" in Q["b4"]["etapes"][3]
     and POINTS["b4"] == ((4, 3), (2, 2), (2, 1)),
     "b4 : p² = p, Im p = Vect((1, 1)), Ker p = Vect((2, 1)), p(4, 3) = (2, 2) ; étapes dans l'ordre ; schéma")
X_ = sp.Symbol("X")
x0 = sp.expand((2 * X_) ** 2) == sp.expand(2 * X_ ** 2)
x1 = Pb * Pb == Pb and sp.Matrix.hstack(*(Pb.nullspace() + Pb.columnspace())).rank() == 2  # théorème, vu sur p
N2 = M_([[0, 1], [0, 0]])
x2 = all((N2 * N2 * v).is_zero_matrix for v in N2.nullspace()) and all((Pb * Pb * v).is_zero_matrix for v in Pb.nullspace())
Um, Vm = M_([[1, -2], [1, -2]]), M_([[0, 2], [0, 1]])
x3 = not (Um * Vm == sp.zeros(2) and Um != sp.zeros(2) and Vm != sp.zeros(2))
Sg = sp.Matrix(2, 2, sp.symbols("s11 s12 s21 s22"))
q_ = (sp.eye(2) + Sg) / 2
x4 = (q_ * q_ - q_ - (Sg * Sg - sp.eye(2)) / 4).applyfunc(sp.expand) == sp.zeros(2)
V.cle(Q["b5"], [x0, x1, x2, x3, x4])
V.ok(Um * Vm == sp.zeros(2) and tup(Vm * col((1, 2))) == (4, 2) and POINTS["b5"] == ((1, 2), (4, 2)),
     "b5 : u ∘ v = 0 avec u, v non nuls ; (2P)² ≠ 2P² ; q² − q = (s² − id)/4 ; schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : bases, rang, hyperplans, sous-espaces affines")
Ac = M_([[2, 1], [1, -1]]) * M_([[1, 1], [3, 4]]).inv()


def lin2(Mx):
    def terme(c, v, premier):
        if c == 0:
            return ""
        sg = "-" if c < 0 else ("" if premier else "+")
        a = abs(c)
        s = ("" if a == 1 else str(a)) + v
        return (sg + " " + s) if not premier else (sg + s)
    out = []
    for i in range(2):
        e1_ = terme(Mx[i, 0], "x", True)
        e2_ = terme(Mx[i, 1], "y", e1_ == "")
        out.append((e1_ + " " + e2_).strip())
    return "$(" + out[0] + ",\\ " + out[1] + ")$"


cands = [M_([[5, -1], [7, -2]]), M_([[2, 1], [1, -1]]), M_([[5, 7], [-1, -2]]), M_([[-5, 1], [-7, 2]])]
V.ok([norm(lin2(m)) for m in cands] == [norm(c) for c in Q["c1"]["choix"]], "c1 : choix relus comme matrices")
V.cle(Q["c1"], [m == Ac for m in cands])
V.ok(Ac == cands[0] and Ac * col((1, 3)) == col((2, 1)) and Ac * col((1, 4)) == col((1, -1))
     and POINTS["c1"] == ((2, 1), (1, -1), (5, 7), (-1, -2)), "c1 : u(x, y) = (5x − y, 7x − 2y) ; tableau")
noyaux = [5 - sp.randMatrix(2, 5, -3, 3).rank() for _ in range(40)]
V.vf(Q["c2"], 5 - 2 >= 3)
V.ok(min(noyaux) >= 3 and 5 - sp.zeros(2, 5).rank() == 5 and POINTS["c2"] == 3,
     "c2 : dim Ker u = 5 − rg u ≥ 3 (40 tirages au hasard, et l'application nulle) ; barres")
sol_c3 = sp.solve(2 + a_ * 1 - 3 * 1, a_)
V.saisies(Q["c3"], sol_c3[0], 0)
supp = [rang(*(plan(1, k, -3) + [(2, 1, 1)])) == 3 for k in (0, 1, 2, -5)]
V.ok(sol_c3 == [1] and supp == [True, False, True, True] and POINTS["c3"] == [(0, -1), (1, 0), (2, 1)],
     "c3 : (2, 1, 1) ∈ H_a seulement pour a = 1 ; supplémentaires sinon (rangs) ; tableau")
syst = [[x - y + 3 * z - 1, y + 2 * z - 3], [x - y + 3 * z - 1, y + 2 * z], [x - y + 3 * z - 1],
        [x - y + 3 * z - 1, x - y + 3 * z - 4]]
attendus = [((4, 3, 0), [(5, 2, -1)]), ((1, 0, 0), [(5, 2, -1)]), ((1, 0, 0), [(0, 3, 1), (3, 0, -1)]), None]


def conforme(eqs, att):
    sol = sp.linsolve(eqs, [x, y, z])
    if att is None:
        return sol == sp.EmptySet
    pt, dirs = att
    sub = dict(zip((x, y, z), pt))
    if not all(e.subs(sub) == 0 for e in eqs):
        return False
    homog = M_([[sp.diff(e, v) for v in (x, y, z)] for e in eqs])
    return all((homog * col(d)).is_zero_matrix for d in dirs) and rang(*dirs) == 3 - homog.rank()


table_c4 = [[conforme(e, a) for a in attendus] for e in syst]
V.ok(table_c4 == [[i == j for j in range(4)] for i in range(4)]
     and [norm(d) for d in Q["c4"]["droite"][:3]] == [norm("$" + t3(a[0])[1:-1] + " + \\operatorname{Vect}\\big("
                                                           + ", ".join(t3(d)[1:-1] for d in a[1]) + "\\big)$") for a in attendus[:3]]
     and POINTS["c4"] == ((4, 3, 0), (1, 0, 0), (5, 2, -1), (0, 3, 1), (3, 0, -1)),
     "c4 : chaque système a son ensemble de solutions et aucun autre (linsolve, paires relues dans l'ordre) ; tableau")
y0 = True  # injectif ⇒ rg = 3 (théorème du rang) ⇒ surjectif
y1 = not (sp.linsolve([x - z - 1, x - z - 3], [x, y, z]) == sp.EmptySet)
phi1 = M_([[1] * 6])  # P ↦ P(1) sur ℝ₅[X], dans la base canonique
y2 = 6 - phi1.rank() == 5
Dg = sp.diag(1, 1, 0, 0)
ker_d = sp.Matrix.hstack(*Dg.nullspace())
im_d = sp.Matrix.hstack(*Dg.columnspace())
y3 = sp.Matrix.hstack(ker_d, im_d).rank() == 2
y4 = dims(P, Pp)[0] == 1 and dims(plan(1, -1, 3), plan(0, 1, 2))[0] == 1
V.cle(Q["c5"], [y0, y1, y2, y3, y4])
V.ok(Dg.rank() == 2 and len(Dg.nullspace()) == 2 and sp.Matrix.hstack(ker_d, im_d).rank() == 4 and POINTS["c5"] == (2, 2),
     "c5 : (x, y, z, t) ↦ (x, y, 0, 0) : Ker et Im de dimension 2, d'intersection nulle ; système x − z = 1, x − z = 3 vide ; barres")

# ================================================================ épreuve
V.titre("Épreuve : hyperplan H, projecteur p et symétrie s")
phi = M_([[2, 1, -2]])
w = col((2, -1, 1))
Pp_ = sp.eye(3) - w * phi
S_ = 2 * Pp_ - sp.eye(3)
V.ok((phi * w)[0] == 1 and Pp_ * Pp_ == Pp_ and S_ * S_ == sp.eye(3)
     and norm("\\varphi(x, y, z) = 2x + y - 2z") in norm(EXO["contexte"]) and norm("w = (2, -1, 1)") in norm(EXO["contexte"]),
     "contexte : φ(w) = 1, p² = p, s² = id ; données du contexte relues")
fams = [[(1, -2, 0), (0, 2, 1)], [(1, -2, 0), (-2, 4, 0)], [(1, -2, 0), (2, -1, 1)], [(1, -2, 0), (0, 2, 1), (2, -2, 1)]]
V.ok([norm("$\\big(" + ", ".join(t3(v)[1:-1] for v in f) + "\\big)$") for f in fams] == [norm(c) for c in Q["x1"]["choix"]],
     "x1 : familles relues")
base = lambda f: len(f) == 2 and rang(*f) == 2 and all((phi * col(v))[0] == 0 for v in f)  # noqa: E731
V.cle(Q["x1"], [base(f) for f in fams])
V.ok(POINTS["x1"] == [(phi * col(v))[0] for v in [(1, -2, 0), (0, 2, 1), (-2, 4, 0), (2, -1, 1), (2, -2, 1)]],
     "x1 : valeurs de φ du tableau")
baseH = [tup(v) for v in phi.nullspace()]
V.vf(Q["x2"], rang(*(baseH + [tup(w)])) == 3 and len(baseH) + 1 == 3)
V.ok(POINTS["x2"] == (1, 3), "x2 : φ(w) = 1 ≠ 0, 2 + 1 = 3 ; barres")
v3 = col((3, 1, 2))
lam3 = (phi * v3)[0]
h3 = v3 - lam3 * w
V.saisies(Q["x3"], lam3, 0)
V.ok(lam3 == 3 and (phi * h3)[0] == 0 and tup(h3) == (-3, 4, -1) and POINTS["x3"] == (3, (-3, 4, -1), 0),
     "x3 : λ = φ(v) = 3, h = (−3, 4, −1) ∈ H ; tableau")
gauche4 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (2, -1, 1)]
images = [tup(Pp_ * col(v)) for v in gauche4]
V.ok([norm(t3(v)) for v in gauche4] == [norm(g) for g in Q["x4"]["gauche"]]
     and [norm(t3(v)) for v in images] == [norm(d) for d in Q["x4"]["droite"]]
     and len(set(images)) == 4 and POINTS["x4"] == images,
     "x4 : p(e₁), p(e₂), p(e₃), p(w) = 0 calculés par la matrice de p (paires relues dans l'ordre) ; tableau")
V.ok(Pp_ == M_([[-3, -2, 4], [2, 2, -2], [-2, -1, 3]]), "x4 : p(x, y, z) = (−3x − 2y + 4z, 2x + 2y − 2z, −2x − y + 3z)")
r5 = Pp_.rank()
V.cle(Q["x5"], [r5 == 2, r5 == 3, r5 == 1, r5 == 0])
V.ok(2 * Pp_[:, 0] - Pp_[:, 1] + Pp_[:, 2] == sp.zeros(3, 1) and POINTS["x5"] == (0, 0, 0),
     "x5 : 2p(e₁) − p(e₂) + p(e₃) = p(w) = 0, rang 2 ; tableau")
fixes = (Pp_ - sp.eye(3)).nullspace()
z0 = len(fixes) == 1 and rang(tup(fixes[0]), tup(w)) == 1
z1 = S_ * S_ == sp.eye(3)
Sinv = 2 * (sp.eye(3) - Pp_) - sp.eye(3)
z2 = S_ == Sinv
z3 = S_ * w == -w
z4 = Pp_ * S_ == Pp_
V.cle(Q["x6"], [z0, z1, z2, z3, z4])
V.ok(len(fixes) == 2 and Sinv == -S_ and POINTS["x6"] == ((0, 0, 0), (-2, 1, -1)),
     "x6 : Ker(p − id) = H (dimension 2), la symétrie par rapport à D vaut −s ; tableau")
F7 = sp.eye(3) - Pp_
rmax = 3 - Pp_.rank()
V.cle(Q["x7"], [rmax == 1, rmax == 2, rmax == 0, rmax == 3])
V.ok(F7 * Pp_ == sp.zeros(3) and F7.rank() == 1 and POINTS["x7"] == 1, "x7 : f = id − p vérifie f ∘ p = 0 et rg f = 1 ; barres")
b8 = col((1, 2, 2))
kerp = Pp_.nullspace()
o0 = Pp_ * b8 == b8 and len(kerp) == 1 and rang(tup(kerp[0]), tup(w)) == 1
o1 = len(kerp) == 2
o2 = sp.Matrix.hstack(Pp_, w).rank() > Pp_.rank()
o3 = Pp_ * sp.zeros(3, 1) == b8
o4 = len(kerp) == 1 and rang(tup(kerp[0]), tup(w)) == 1
V.cle(Q["x8"], [o0, o1, o2, o3, o4])
V.ok(POINTS["x8"] == [(phi * col(b))[0] for b in [(1, 2, 2), (2, -1, 1), (0, 0, 0)]],
     "x8 : φ(1, 2, 2) = 0, φ(w) = 1 ; S₍₀₎ = Ker p = D ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
