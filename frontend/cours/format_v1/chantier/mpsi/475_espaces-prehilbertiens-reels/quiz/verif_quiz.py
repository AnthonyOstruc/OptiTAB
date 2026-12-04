# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Espaces préhilbertiens réels » (MPSI, notion 475).

Tous les calculs sont refaits en valeurs exactes avec sympy : formes bilinéaires lues dans les choix (matrice,
symétrie, caractère défini positif), produits scalaires intégraux, polarisation sur un exemple réalisé, matrices de
Gram, procédé de Gram-Schmidt, projetés et distances (contrôlés par l'orthogonalité du reste), inégalités de
Cauchy-Schwarz vues comme des formes quadratiques positives ; affirmations générales réfutées par un
contre-exemple explicite ; choix, paires et étapes relus dans l'ordre ; valeurs des figures relues dans POINTS ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
R = sp.Rational
random.seed(475)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "bigl", ""), (BS + "bigr", ""), (BS + "big", ""), (BS + "Big", ""),
                   (BS + "operatorname", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def nombre(s):
    """Valeur exacte d'un choix : entier, fraction \\frac{a}{b}, racine \\sqrt{n} ou \\frac{a}{\\sqrt{n}}."""
    t = norm(s)
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", t)
    if m:
        return (-1 if m.group(1) else 1) * R(int(m.group(2)), int(m.group(3)))
    m = re.fullmatch(r"\\sqrt\{(\d+)\}", t)
    if m:
        return sp.sqrt(int(m.group(1)))
    m = re.fullmatch(r"\\frac\{(\d+)\}\{\\sqrt\{(\d+)\}\}", t)
    if m:
        return int(m.group(1)) / sp.sqrt(int(m.group(2)))
    return R(t)


def vecteur(s):
    return tuple(int(v) for v in re.findall(r"-?\d+", norm(s)))


def forme(s):
    """Matrice M de la forme bilinéaire écrite dans le choix : φ(x, y) = Σ m_ij x_i y_j."""
    t = norm(s)
    M = sp.zeros(2, 2)
    reste = t
    for sg, c, i, j in re.findall(r"([+-]?)(\d*)x_(\d)y_(\d)", t):
        M[int(i) - 1, int(j) - 1] += (-1 if sg == "-" else 1) * (int(c) if c else 1)
    reste = re.sub(r"([+-]?)(\d*)x_(\d)y_(\d)", "", t)
    assert reste == "", reste
    return M


def ps(x, y, w=(1, 1, 1)):
    return sum(sp.nsimplify(a) * b * c for a, b, c in zip(w, x, y))


def dp(M):
    """Symétrique et définie positive (critère de Sylvester)."""
    return M == M.T and all(M[:k, :k].det() > 0 for k in range(1, M.shape[0] + 1))


def psd(M):
    """Forme quadratique positive : tous les mineurs principaux sont positifs ou nuls (calcul exact)."""
    n_ = M.shape[0]
    return M == M.T and all(M.extract(list(I), list(I)).det() >= 0
                            for k in range(1, n_ + 1) for I in itertools.combinations(range(n_), k))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nJustes : " in q["explication"] for q in V.QUESTIONS if q["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations justes par leur contenu (« Justes : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne|somme|inégalité|variable|loi|"
                     r"expression|justification|forme)|\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"] + " ".join(q.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q["id"] for q in V.QUESTIONS for e in q.get("etapes", []) if not e.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_476.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_414.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P5[0:2], P5[2:4], P5[4:5]], "les trois quiz se partagent les cinq parties (2 + 2 + 1)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 8], "durées : 8 min par quiz (deux parties au plus)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
V.ok(len(EXO["questions"]) == 8 and {q["partie"] for q in EXO["questions"]} == set(P5),
     "l'épreuve a 8 questions qui couvrent les cinq parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple (pas de formule brute)")
vfs = [q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
tout_txt = enonces + " ".join(q["explication"] for q in V.QUESTIONS)
DONNEES = [
    r"x_1y_1 - x_1y_2 - x_2y_1 + 4x_2y_2", r"\|x + y\|^2 = 29", r"\|x + y\| = 7", r"\|x - y\| = 5", r"\int_0^3",
    r"(a + 4b + 8c)^2", r"(2, -1, 3)", r"(0, 1, 1)", r"(2, 2, 1), (2, -1, -2), (1, -2, 2)", r"x = 2e_1 - e_2 + 2e_3",
    r"v_1 = (1, 0, 1)", r"v_2 = (1, 2, 0)", r"3e_1 - 4e_2", r"a = (4, 1, -1)", r"x + 2y - 2z = 0", r"a = (3, 0, 3)",
    r"u = (2, 1, 2)", r"(1, 0, -1), (0, 1, 0)", r"a = (5, -2, 1)", r"a = (2, 3, 1)", r"x + y - z = 0",
    r"x_1y_1 + 2x_2y_2 + 3x_3y_3", r"u = (1, -1, 1)", r"(a, 1, 2)", r"(1, 1, -1)", r"x = (4, 1, 1)", r"\dfrac{11}{6}",
    r"(1, -2, 3)", r"\big(u, (1, 0, 0)\big)",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"(1, 2, 2)", r"x + 2y + 3z = 0", r"(6, 0, 0)", r"P(0)Q(0) + P(1)Q(1)", r"\int_0^{2\pi} fg", r"Wallis",
        r"Stirling", r"f_1 = (1, -1)"]
manq = [d for d in deja if norm(d) not in norm(tout)]
V.ok(not manq and not [d for d in deja if norm(d) in norm(tout_txt)],
     f"exemples relevés dans les sources (Gram-Schmidt sur (1, 2, 2), projection sur x + 2y + 3z = 0, produit par "
     f"évaluations, famille trigonométrique, Wallis, Stirling, base f₁ = (1, −1)) : aucun n'est repris {manq}")

# ================================================================ quiz 1
V.titre("Quiz 1 : produit scalaire et norme")
x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2", real=True)
mats = [forme(c) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [dp(M) for M in mats])
M0 = mats[0]
qa1 = sp.expand((sp.Matrix([[x1, x2]]) * M0 * sp.Matrix([x1, x2]))[0])
V.ok(mats == [sp.Matrix([[1, -1], [-1, 4]]), sp.Matrix([[1, 0], [0, -1]]), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[1, 3], [0, 1]])]
     and sp.expand((x1 - x2) ** 2 + 3 * x2 ** 2 - qa1) == 0 and mats[3] != mats[3].T and mats[3][0, 1] == 3
     and (sp.Matrix([[0, 1]]) * mats[1] * sp.Matrix([0, 1]))[0] == -1 and (sp.Matrix([[1, -1]]) * mats[2] * sp.Matrix([1, -1]))[0] == -2,
     "a1 : φ(x, x) = (x₁ − x₂)² + 3x₂² ; contre-exemples −1, −2 et φ(e₁, e₂) = 3 ≠ 0 = φ(e₂, e₁) relus")
inv = M0.inv()
V.ok(abs(POINTS["a1"][0] - math.sqrt(inv[0, 0])) < 2e-3 and abs(POINTS["a1"][1] - math.sqrt(inv[1, 1])) < 2e-3,
     "a1 : figure = la courbe φ(x, x) = 1 (demi-largeurs √(4/3) et √(1/3) retrouvées)")
na, nb, sab = 3, 4, 2
V.vf(Q["a2"], na ** 2 + 2 * sab + nb ** 2 == 29)
V.ok(abs(sab) <= na * nb and abs(POINTS["a2"][0] - 29) < 1e-9 and POINTS["a2"][1] == sab / (na * nb),
     "a2 : 9 + 2 × 2 + 16 = 29 ; configuration réalisable (|2| ≤ 12) ; parallélogramme exact (cos θ = 1/6)")
xa3, ya3 = sp.Matrix([3, 0]), sp.Matrix([2, 2 * sp.sqrt(6)])
s3_, d3_ = (xa3 + ya3).dot(xa3 + ya3), (xa3 - ya3).dot(xa3 - ya3)
V.saisies(Q["a3"], R(49 - 25, 4), 0)
V.ok(s3_ == 49 and d3_ == 25 and xa3.dot(ya3) == 6 == R(s3_ - d3_, 4) and POINTS["a3"] == (7.0, 5.0, 6),
     "a3 : polarisation (49 − 25)/4 = 6, réalisée par x = (3, 0), y = (2, 2√6) ; 24, 12, 2 refusés ; figure")
t = sp.symbols("t", real=True)
v4 = [sp.integrate(f_, (t, 0, 3)) for f_ in (1, t, t ** 2, t ** 3)]
V.ok([nombre(d) for d in Q["a4"]["droite"]] == v4 == [3, R(9, 2), 9, R(81, 4)] and len(set(v4)) == 4
     and tuple(POINTS["a4"]) == tuple(Fr(int(sp.numer(v)), int(sp.denom(v))) for v in v4)
     and sp.integrate(1, (t, 0, 3)) * sp.integrate(t, (t, 0, 3)) != v4[1],
     "a4 : 3, 9/2, 9, 81/4 par intégration exacte (paires dans l'ordre) ; produit des intégrales ≠ intégrale du produit ; figure")
a, b, c = sp.symbols("a b c", real=True)
v5 = sp.Matrix([1, 4, 8])
s0 = psd(81 * sp.eye(3) - v5 * v5.T)
fs = [sp.Integer(1), t, t ** 2, sp.exp(t), sp.sin(3 * t), 1 - 2 * t, sp.cos(t) + t ** 3]
s1 = all(sp.N(sp.integrate(t * f_, (t, 0, 1)) ** 2 - R(1, 3) * sp.integrate(f_ ** 2, (t, 0, 1))) <= 1e-12 for f_ in fs) \
    and sp.integrate(t ** 2, (t, 0, 1)) == R(1, 3) and sp.simplify(sp.integrate(t * t, (t, 0, 1)) ** 2 - R(1, 3) * sp.integrate(t ** 2, (t, 0, 1))) == 0
ye = sp.Matrix([1, 2])
xe = 2 * ye
s2 = not (sp.sqrt((xe + ye).dot(xe + ye)) == sp.sqrt(xe.dot(xe)) + sp.sqrt(ye.dot(ye)) and xe != ye)
s3 = True
for _ in range(200):
    u_ = sp.Matrix([random.randint(-5, 5) for _ in range(3)])
    w_ = sp.Matrix([random.randint(-5, 5) for _ in range(3)])
    if u_.cross(w_) != sp.zeros(3, 1):
        s3 = s3 and u_.dot(w_) ** 2 < u_.dot(u_) * w_.dot(w_)
xp = sp.Matrix([1, 0])
s4 = (2 * xp).dot(2 * xp) == 2 * xp.dot(xp)
V.cle(Q["a5"], [s0, s1, s2, s3, s4])
V.ok(v5.dot(v5) == 81 and POINTS["a5"] == (81, Fr(1, 3)),
     "a5 : 81 − (1, 4, 8)(1, 4, 8)ᵀ positive ; (∫tf)² ≤ (1/3)∫f² sur sept fonctions (égalité pour f = t) ; x = 2y réfute ; "
     "Pythagore réfuté par x = y ; tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : orthogonalité et bases orthonormées")
u1, u2 = (2, -1, 3), (0, 1, 1)
cands = [vecteur(ch) for ch in Q["b1"]["choix"]]
V.cle(Q["b1"], [ps(w, u1) == 0 and ps(w, u2) == 0 for w in cands])
V.ok(cands == [(2, 1, -1), (1, 2, 0), (1, 1, -1), (1, 0, 1)]
     and [(int(ps(w, u1)), int(ps(w, u2))) for w in cands] == [(0, 0), (0, 2), (-2, 0), (5, 1)]
     and tuple(sp.Matrix(u1).cross(sp.Matrix(u2))) == (-4, -2, 2)
     and [(int(p), int(q)) for p, q in POINTS["b1"]] == [(0, 0), (0, 2), (-2, 0), (5, 1)],
     "b1 : seul (2, 1, −1) annule les deux produits (colinéaire au produit vectoriel (−4, −2, 2)) ; tableau")
Vb = [vecteur(s) for s in re.findall(r"\(-?\d+, -?\d+, -?\d+\)", Q["b2"]["enonce"])]
G = sp.Matrix(3, 3, lambda i, j: ps(Vb[i], Vb[j]))
V.vf(Q["b2"], G == sp.eye(3))
V.ok(Vb == [(2, 2, 1), (2, -1, -2), (1, -2, 2)] and G == 9 * sp.eye(3)
     and [[int(v) for v in r_] for r_ in POINTS["b2"]] == [[9, 0, 0], [0, 9, 0], [0, 0, 9]]
     and (sp.Matrix(Vb) / 3) * (sp.Matrix(Vb) / 3).T == sp.eye(3),
     "b2 : matrice de Gram 9·I (orthogonale, normes 3) ; divisée par 3, la famille devient orthonormée ; matrice")
Rot = sp.Matrix([[R(2, 3), R(-2, 3), R(1, 3)], [R(2, 3), R(1, 3), R(-2, 3)], [R(1, 3), R(2, 3), R(2, 3)]])
xb3, yb3 = Rot * sp.Matrix([2, -1, 2]), Rot * sp.Matrix([1, 4, -1])
V.saisies(Q["b3"], -4, 0)
V.ok(Rot.T * Rot == sp.eye(3) and xb3.dot(yb3) == -4 and POINTS["b3"] == -4,
     "b3 : −4 par la formule et dans une base orthonormée réalisée concrètement (les termes croisés disparaissent) ; tableau")
v1, v2 = sp.Matrix([1, 0, 1]), sp.Matrix([1, 2, 0])
e1 = v1 / sp.sqrt(v1.dot(v1))
cb4 = v2.dot(e1)
w2 = v2 - cb4 * e1
e2 = w2 / sp.sqrt(w2.dot(w2))
et_b4 = Q["b4"]["etapes"]
V.ok(sp.simplify(cb4 - 1 / sp.sqrt(2)) == 0 and w2 == sp.Matrix([R(1, 2), 2, R(-1, 2)])
     and sp.simplify(e2 - sp.Matrix([1, 4, -1]) / (3 * sp.sqrt(2))) == sp.zeros(3, 1)
     and sp.simplify(e1.dot(e2)) == 0 and sp.simplify(e2.dot(e2)) == 1 and w2.dot(w2) == R(9, 2)
     and [e_.split()[0] for e_ in et_b4] == ["Normaliser", "Calculer", "Retirer", "Normaliser"]
     and "\\dfrac{1}{\\sqrt{2}}(1, 0, 1).$" in et_b4[0] and "= \\dfrac{1}{\\sqrt{2}}.$" in et_b4[1]
     and "-\\dfrac{1}{2}\\right).$" in et_b4[2] and "\\dfrac{1}{3\\sqrt{2}}(1, 4, -1).$" in et_b4[3]
     and POINTS["b4"][0] == Fr(1, 2) and POINTS["b4"][1] == (Fr(1, 2), Fr(2), Fr(-1, 2)) and POINTS["b4"][2] == Fr(9, 2),
     "b4 : e₁ = (1, 0, 1)/√2, ⟨v₂, e₁⟩ = 1/√2, w₂ = (1/2, 2, −1/2), e₂ = (1, 4, −1)/(3√2) orthonormés ; étapes dans l'ordre ; figure")
Ro2 = sp.Matrix([[R(3, 5), R(-4, 5)], [R(4, 5), R(3, 5)]])
t0 = all((Ro2 * sp.Matrix(p)).dot(Ro2 * sp.Matrix(q_)) == sp.Matrix(p).dot(sp.Matrix(q_))
         for p, q_ in [((1, 2), (3, -1)), ((2, 5), (-4, 7)), ((0, 1), (6, 6))])
Bq = sp.Matrix([[1, 2], [0, 1]])
coord = Bq.solve(sp.Matrix([2, 1]))
t1 = coord.dot(coord) == sp.Matrix([2, 1]).dot(sp.Matrix([2, 1]))
xb5 = Ro2 * sp.Matrix([3, -4])
t2 = sp.sqrt(xb5.dot(xb5)) == 5
t3 = Rot.det() != 0
fam = [sp.Matrix([1, 0]), sp.Matrix([0, 0])]
t4 = not (fam[0].dot(fam[1]) == 0 and sp.Matrix.hstack(*fam).rank() < 2)
V.cle(Q["b5"], [t0, t1, t2, t3, t4])
V.ok(coord == sp.Matrix([0, 1]) and POINTS["b5"] == 25,
     "b5 : Σxᵢyᵢ juste dans une base orthonormée (rotation 3-4-5), faux dans ((1, 0), (2, 1)) : 1 ≠ 5 ; "
     "‖3e₁ − 4e₂‖ = 5 ; ((1, 0), (0, 0)) orthogonale et liée ; triangle")

# ================================================================ quiz 3
V.titre("Quiz 3 : projection orthogonale et distance")
ac1, n1 = sp.Matrix([4, 1, -1]), sp.Matrix([1, 2, -2])
pc1 = ac1 - ac1.dot(n1) / n1.dot(n1) * n1
dc1 = sp.sqrt((ac1 - pc1).dot(ac1 - pc1))
c_c1 = [nombre(ch) for ch in Q["c1"]["choix"]]
V.cle(Q["c1"], [ch == dc1 for ch in c_c1])
V.ok(dc1 == R(8, 3) and pc1.dot(n1) == 0 and c_c1[1:] == [R(8, 9), 8, R(4, 3)] and (4 + 2 - 2) == 4
     and POINTS["c1"][0] == Fr(8, 3) and abs(POINTS["c1"][2] - math.sqrt(98) / 3) < 1e-9 and abs(POINTS["c1"][1] - 8 / 3) < 1e-9,
     "c1 : d = 8/3 (projeté dans le plan, reste colinéaire à n) ; 8/9, 8, 4/3 = erreurs expliquées ; coupe exacte")
ac2, uc2 = sp.Matrix([3, 0, 3]), sp.Matrix([2, 1, 2])
kc2 = ac2.dot(uc2) / uc2.dot(uc2)
V.vf(Q["c2"], kc2 == 4)
V.ok(kc2 == R(4, 3) and (ac2 - kc2 * uc2).dot(uc2) == 0 and (ac2 - 4 * uc2).dot(uc2) != 0
     and tuple(ac2 - kc2 * uc2) == (R(1, 3), R(-4, 3), R(1, 3)) and 4 * sp.sqrt(uc2.dot(uc2)) > sp.sqrt(ac2.dot(ac2))
     and POINTS["c2"][0] == Fr(4, 3) and POINTS["c2"][1] == 4.0 and abs(POINTS["c2"][2] - math.sqrt(2)) < 1e-9,
     "c2 : projeté (4/3)u (reste orthogonal à u) ; 4u ne l'est pas et serait plus long que a ; coupe exacte")
ac3, f1, f2 = sp.Matrix([5, -2, 1]), sp.Matrix([1, 0, -1]), sp.Matrix([0, 1, 0])
pc3 = ac3.dot(f1) / f1.dot(f1) * f1 + ac3.dot(f2) / f2.dot(f2) * f2
rc3 = ac3 - pc3
Af = sp.Matrix.hstack(f1, f2)
Pf = Af * (Af.T * Af).inv() * Af.T
V.saisies(Q["c3"], rc3.dot(rc3), 0)
V.ok(f1.dot(f2) == 0 and pc3 == sp.Matrix([2, -2, -2]) and Pf * ac3 == pc3 and rc3.dot(f1) == 0 == rc3.dot(f2)
     and rc3.dot(rc3) == 18 and ac3.dot(ac3) == 30 == pc3.dot(pc3) + 18
     and POINTS["c3"] == ((Fr(2), Fr(-2), Fr(-2)), (Fr(3), Fr(0), Fr(3)), Fr(18)),
     "c3 : p_F(a) = (2, −2, −2) (aussi par la matrice de projection), reste (3, 0, 3) ⊥ F, d² = 18 = 30 − 12 ; tableau")
ac4, n4 = sp.Matrix([2, 3, 1]), sp.Matrix([1, 1, -1])
pc4 = ac4 - ac4.dot(n4) / n4.dot(n4) * n4
et_c4 = Q["c4"]["etapes"]
V.ok(ac4.dot(n4) == 4 and n4.dot(n4) == 3 and pc4 == sp.Matrix([R(2, 3), R(5, 3), R(7, 3)]) and pc4.dot(n4) == 0
     and [e_.split()[0] for e_ in et_c4] == ["Lire", "Calculer", "Retirer", "Contrôler"]
     and "n = (1, 1, -1).$" in et_c4[0] and "\\|n\\|^2 = 3.$" in et_c4[1]
     and "\\left(\\dfrac{2}{3}, \\dfrac{5}{3}, \\dfrac{7}{3}\\right).$" in et_c4[2] and "= 0.$" in et_c4[3]
     and POINTS["c4"] == (Fr(4, 3), (Fr(2, 3), Fr(5, 3), Fr(7, 3)), 0),
     "c4 : n = (1, 1, −1), ⟨a, n⟩ = 4, ‖n‖² = 3, p = (2/3, 5/3, 7/3) dans le plan ; étapes dans l'ordre ; tableau")
g1 = sp.Matrix([1, 0, -1])
Ag = sp.Matrix.hstack(g1)
PF = Ag * (Ag.T * Ag).inv() * Ag.T          # F = Vect((1, 0, -1)) ⊂ G = Vect(f1, f2)
PG = Pf
xt = sp.Matrix([1, 0, 0])
k0 = PG * PG == PG
k1 = (PG * xt).dot(PG * xt) == xt.dot(xt)
ker = PG.nullspace()
k2 = len(ker) == 1 and ker[0].dot(f1) == 0 and ker[0].dot(f2) == 0
k3 = PF * PG == PG
k4 = True
for _ in range(300):
    xr = sp.Matrix([random.randint(-6, 6) for _ in range(3)])
    yr = random.randint(-6, 6) * f1 + random.randint(-6, 6) * f2
    k4 = k4 and (xr - PG * xr).dot(xr - PG * xr) <= (xr - yr).dot(xr - yr)
V.cle(Q["c5"], [k0, k1, k2, k3, k4])
V.ok(PF * PG == PF and (PG * xt).dot(PG * xt) == R(1, 2) and abs(POINTS["c5"][0] - POINTS["c5"][1]) < 1e-9,
     "c5 : sur F = Vect((1, 0, −1), (0, 1, 0)) : p∘p = p, Ker p = F⊥, ‖p(1, 0, 0)‖² = 1/2 ≠ 1, p_F∘p_G = p_F ≠ p_G, "
     "distance minimale sur 300 tirages ; figure de Pythagore exacte")

# ================================================================ épreuve
V.titre("Épreuve : un produit scalaire pondéré")
W = (1, 2, 3)
Wm = sp.diag(*W)
uu = (1, -1, 1)
X1, X2, X3 = sp.symbols("x1 x2 x3", real=True)
xs_ = sp.Matrix([X1, X2, X3])
V.ok(sp.expand(ps(xs_, xs_, W) - (X1 ** 2 + 2 * X2 ** 2 + 3 * X3 ** 2)) == 0
     and norm(r"x_1y_1 + 2x_2y_2 + 3x_3y_3") in norm(EXO["contexte"]), "contexte : ⟨x, y⟩ = x₁y₁ + 2x₂y₂ + 3x₃y₃")
j0 = dp(Wm)
j1 = dp(sp.diag(1, -1, 1))                    # symétrique, mais pas défini positif
j2 = dp(sp.diag(1, 1, 0))                     # positif, mais nul en (0, 0, 1)
j3 = dp(sp.diag(1, 2, -3))                    # coefficients distincts, mais pas positif
V.cle(EQ["x1"], [j0, j1, j2, j3])
V.ok(abs(POINTS["x1"][0] - 1) < 2e-3 and abs(POINTS["x1"][1] - 1 / math.sqrt(2)) < 2e-3,
     "x1 : seul l'argument « somme de carrés pondérés par 1, 2, 3 > 0 » suffit ; contre-exemples diag(1, −1, 1), "
     "diag(1, 1, 0), diag(1, 2, −3) ; coupe x₃ = 0 exacte (demi-axes 1 et 1/√2)")
V.vf(EQ["x2"], sp.sqrt(ps(uu, uu, W)) == sp.sqrt(6))
V.ok(ps(uu, uu, W) == 6 and ps(uu, uu) == 3 and POINTS["x2"] == (6, 3), "x2 : ‖u‖² = 1 + 2 + 3 = 6 (canonique : 3) ; tableau")
A_ = sp.symbols("a")
sol = sp.solve(ps((A_, 1, 2), (1, 1, -1), W), A_)
solc = sp.solve(ps((A_, 1, 2), (1, 1, -1)), A_)
V.saisies(EQ["x3"], sol[0], 0)
V.ok(sol == [4] and solc == [1] and POINTS["x3"] == (4, 1), "x3 : a + 2 − 6 = 0, a = 4 ; le produit canonique donnerait 1 (refusé) ; tableau")
E = [sp.Matrix([1, 0, 0]), sp.Matrix([0, 1 / sp.sqrt(2), 0]), sp.Matrix([0, 0, 1 / sp.sqrt(3)])]
Gw = sp.Matrix(3, 3, lambda i, j: sp.simplify((E[i].T * Wm * E[j])[0]))
xx = sp.Matrix([4, 1, 1])
co = [sp.simplify((xx.T * Wm * e_)[0]) for e_ in E]
nx = (xx.T * Wm * xx)[0]
V.ok(Gw == sp.eye(3) and [nombre(d) for d in EQ["x4"]["droite"]] == co + [nx] and co == [4, sp.sqrt(2), sp.sqrt(3)]
     and nx == 21 == sum(cc ** 2 for cc in co) and sp.simplify(sum((cc * e_ for cc, e_ in zip(co, E)), sp.zeros(3, 1)) - xx) == sp.zeros(3, 1)
     and POINTS["x4"] == 21,
     "x4 : base orthonormée pour ⟨·,·⟩ (Gram = I), coordonnées 4, √2, √3 (paires dans l'ordre), ‖x‖² = 21 = 16 + 2 + 3 ; tableau")
U = sp.Matrix(uu)
kx5 = (xx.T * Wm * U)[0] / (U.T * Wm * U)[0]
c_x5 = [nombre(re.sub(r"\\,u|u", "", ch)) for ch in EQ["x5"]["choix"]]
V.cle(EQ["x5"], [ch == kx5 for ch in c_x5])
V.ok(kx5 == R(5, 6) and ((xx - kx5 * U).T * Wm * U)[0] == 0 and c_x5[1:] == [R(4, 3), 5 / sp.sqrt(6), 5]
     and xx.dot(U) / U.dot(U) == R(4, 3) and POINTS["x5"] == (Fr(5, 6), Fr(4, 3)),
     "x5 : coefficient 5/6 (reste orthogonal à u pour ⟨·,·⟩) ; 4/3 = produit canonique, 5/√6 = division par ‖u‖ ; tableau")
Wu = Wm * U
q0 = 6 * Wm - Wu * Wu.T
q1 = 3 * Wm - Wu * Wu.T
ones = sp.Matrix([1, 1, 1])
q2 = R(11, 6) * Wm - ones * ones.T
y3 = q0 * U == sp.zeros(3, 1) and q0.rank() == 2
wx = sp.Matrix([1, -2, 3])
y4 = (wx.T * q0 * wx)[0] == 0
V.cle(EQ["x6"], [psd(q0), psd(q1), psd(q2), y3, y4])
V.ok(tuple(Wu) == (1, -2, 3) and (U.T * q1 * U)[0] == -18 and q2.rank() == 2 and (wx.dot(Wu)) ** 2 == 196 and 6 * (wx.T * Wm * wx)[0] == 216
     and [tuple(int(v) for v in r_) for r_ in POINTS["x6"]] == [(36, 36, 18), (196, 216, 108)],
     "x6 : 6·W − (Wu)(Wu)ᵀ positive de noyau Vect(u) ; constante 3 réfutée par x = u (36 > 18) ; constante 11/6 positive "
     "(v = (1, 1/2, 1/3)) ; (1, −2, 3) : 196 < 216 ; tableau")
dx7 = (xx.T * Wm * U)[0] ** 2 / (U.T * Wm * U)[0]
pH = xx - kx5 * U
V.saisies(EQ["x7"], dx7)
V.ok(dx7 == R(25, 6) and (pH.T * Wm * U)[0] == 0 and ((xx - pH).T * Wm * (xx - pH))[0] == dx7
     and (pH.T * Wm * pH)[0] == R(101, 6) and xx.dot(U) ** 2 / U.dot(U) == R(16, 3)
     and abs(POINTS["x7"][0] - 25 / 6) < 1e-9 and abs(POINTS["x7"][1] - 101 / 6) < 1e-9,
     "x7 : d(x, H)² = 25/6 (projeté sur H orthogonal à u, Pythagore 21 = 25/6 + 101/6) ; 16/3 = produit canonique ; coupe exacte")
v2e = sp.Matrix([1, 0, 0])
w2e = v2e - (v2e.T * Wm * U)[0] / (U.T * Wm * U)[0] * U
fam8 = [U / sp.sqrt(6), w2e / sp.sqrt((w2e.T * Wm * w2e)[0])]
z0 = w2e == sp.Matrix([R(5, 6), R(1, 6), R(-1, 6)]) and "dfrac{5}{6}, \\dfrac{1}{6}, -\\dfrac{1}{6}" in EQ["x8"]["choix"][0]
z1 = (w2e.T * Wm * U)[0] == 0
z2 = w2e.dot(U) == 0
z3 = (w2e.T * Wm * w2e)[0] == R(5, 6)
z4 = all(sp.simplify(fam8[i].dot(fam8[j]) - (1 if i == j else 0)) == 0 for i in range(2) for j in range(2))
V.cle(EQ["x8"], [z0, z1, z2, z3, z4])
V.ok(w2e.dot(U) == R(1, 2) and all(sp.simplify((fam8[i].T * Wm * fam8[j])[0] - (1 if i == j else 0)) == 0 for i in range(2) for j in range(2))
     and POINTS["x8"] == ((Fr(5, 6), Fr(1, 6), Fr(-1, 6)), 0, Fr(1, 2), Fr(5, 6)),
     "x8 : w₂ = (5/6, 1/6, −1/6), orthogonal à u pour ⟨·,·⟩ (canonique : 1/2), ‖w₂‖² = 5/6 ; famille normalisée "
     "orthonormée pour ⟨·,·⟩ seulement ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
