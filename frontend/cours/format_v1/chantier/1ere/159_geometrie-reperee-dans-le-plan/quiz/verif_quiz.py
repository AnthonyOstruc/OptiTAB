# -*- coding: utf-8 -*-
"""Vérifications du quiz « Géométrie repérée dans le plan » (notion 159).

Toutes les réponses refaites par le calcul exact (sympy) : vecteurs normal et directeur, équation par un point et
un vecteur normal, perpendicularité, appartenance, projetés orthogonaux et distances, centre et rayon (carrés
complétés), tangente, médiatrice, cercle de diamètre donné, position droite-cercle, cercle circonscrit,
intersection droite-cercle ; épreuve de l'antenne-relais (équation, distance, projeté, position, intersection,
longueur). Distracteurs reproduits, figures relues (POINTS = calcul), énoncés sans vert, données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, standard_transformations

_T = standard_transformations + (implicit_multiplication_application,)

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
X, Y = sp.symbols("X Y", real=True)


def droite_pn(P, n):
    """Coefficients (a, b, c) de la droite passant par P de vecteur normal n."""
    return (n[0], n[1], -(n[0] * P[0] + n[1] * P[1]))


def sur(d, P):
    return sp.simplify(d[0] * P[0] + d[1] * P[1] + d[2]) == 0


def ps(u, v):
    return sp.simplify(u[0] * v[0] + u[1] * v[1])


def vec(a, b):
    return (b[0] - a[0], b[1] - a[1])


def dist(a, b):
    return sp.sqrt(sp.simplify((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))


def proj(M, d):
    a, b, c = d
    t = sp.Rational(-(a * M[0] + b * M[1] + c), a * a + b * b)
    return (M[0] + t * a, M[1] + t * b)


def meme_droite(d1, d2):
    """d1 et d2 (coefficients) représentent la même droite."""
    return sp.Matrix([list(d1), list(d2)]).rank() == 1


def lire_droite(s):
    """« $3x + 7y - 10 = 0$ » ou « $y = 2x + 3$ » ou « $x = 5$ » → (a, b, c)."""
    g, dr = s.replace("$", "").split("=")
    loc = {"x": X, "y": Y}
    e = sp.expand(parse_expr(g, local_dict=loc, transformations=_T) - parse_expr(dr, local_dict=loc, transformations=_T))
    return (e.coeff(X), e.coeff(Y), e.subs({X: 0, Y: 0}))


def lire_point(s):
    m = re.search(r"\((-?\d+)\\,;(-?\d+)\)", s)
    return (sp.Integer(m.group(1)), sp.Integer(m.group(2)))


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_159.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_84.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("2x - 5y + 1","4x - y + 17", "(4\\,;-1)", "3x + 7y", "x - 6y", "3x - 2y + 6", "(x + 2)^2 + (y - 1)^2",
            "2x - y - 3", "M(-2\\,;3)", "M(5\\,;4)", "x + y - 3", "10y - 7", "(x + 1)^2 + (y - 3)^2", "A(1\\,;7)",
            "x + 2y - 15", "A(-3\\,;1)", "B(1\\,;5)", "A(-1\\,;-2)", "B(7\\,;4)", "x - 2y + 10", "(x + 1)^2 + (y - 2)^2 = 5",
            "C(6\\,;1)", "x^2 + y^2 = 10", "y = x - 2", "x + 2y - 13", "V(9\\,;2)", "\\Omega(2\\,;3)", "antenne"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "guideV", "droiteV", "cercleV", "vecV")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok("route" not in FIG["ex_enonce"] and "13" not in FIG["ex_enonce"], "épreuve : la route n'est pas tracée dans l'énoncé (réponse de x1, x5, x6)")
V.ok("H" not in FIG["b2_enonce"].replace("\\Huge", ""), "b2 : le projeté n'apparaît pas dans la figure de l'énoncé")

# ================================================================ quiz 1
V.titre("Quiz 1 : vecteur normal et équation de droite")
d = (2, -5, 1)
q = Q["a1"]
V.vf(q, ps((2, -5), (2, -5)) == 0)                       # (2;−5) dirige d ⇔ orthogonal au vecteur normal (2;−5)
V.ok(ps((5, 2), (2, -5)) == 0 and POINTS["a1"]["P_sur_d"] == 0 and POINTS["a1"]["ps"] == 0,
     "a1 : (5;2) directeur, (2;−5) normal, point de la figure sur d")

q = Q["a2"]
A, n = (-4, 1), (4, -1)
d = droite_pn(A, n)
V.ok(d == (4, -1, 17) and POINTS["a2"]["A_sur_d"] == 0, "a2 : 4(x + 4) − (y − 1) = 0 ⇔ 4x − y + 17 = 0 ; A sur la droite (figure)")
V.saisies(q, sp.Integer(d[2]))
V.ok(-16 + 1 == -15 and -(-16 - 1) == 17, "a2 : distracteur 15 (signe de −(y − 1)) reproduit")

q = Q["a3"]
dd = (3, 7, -10)
V.cle(q, [ps(lire_droite(c)[:2], dd[:2]) == 0 for c in q["choix"]])
V.ok(sur(dd, (1, 1)) and sur(lire_droite(q["choix"][0]), (1, 1)) and POINTS["a3"] == {"I_sur_d": 0, "I_sur_p": 0},
     "a3 : les deux droites se coupent en (1;1) (figure)")
V.ok(meme_droite((3, 7, 0), lire_droite(q["choix"][1])[:2] + (0,)), "a3 : distracteur parallèle (même vecteur normal)")

q = Q["a4"]
dirs = [lire_point(s) for s in q["droite"]]
eqs = [lire_droite(s) for s in q["gauche"]]
V.ok(all(ps(dirs[i], eqs[i][:2]) == 0 for i in range(4)), "a4 : chaque vecteur dirige la droite associée")
V.ok(all(ps(dirs[j], eqs[i][:2]) != 0 for i in range(4) for j in range(4) if i != j), "a4 : association unique")
V.ok(eqs[2] == (2, -1, 3) or meme_droite(eqs[2], (2, -1, 3)), "a4 : y = 2x + 3 ⇔ 2x − y + 3 = 0")

q = Q["a5"]
d, A = (3, -2, 6), (-2, 0)
verites = [
    sp.Matrix([[-6, 4], [3, -2]]).rank() == 1,
    ps((2, 3), d[:2]) == 0,
    sur(d, A),
    ps((2, 3), d[:2]) != 0 and sp.Matrix([[2, 3], [3, -2]]).rank() == 1,   # parallèle ⇔ normaux colinéaires
    sur(d, (0, -3)),
]
V.cle(q, verites)
V.ok(ps((2, 3), (3, -2)) == 0 and sur(d, (0, 3)), "a5 : 2x + 3y = 0 est perpendiculaire à d ; ordonnée à l'origine 3")
V.ok(POINTS["a5"] == {"A_sur_d": 0, "ord_origine": 3}, "a5 : figure (A sur d, point (0;3))")

# ================================================================ quiz 2
V.titre("Quiz 2 : projeté orthogonal et équation d'un cercle")
q = Q["b1"]
eq = sp.expand((X + 2) ** 2 + (Y - 1) ** 2 - 49)
V.ok(eq.subs({X: -2 + 7, Y: 1}) == 0 and eq.subs({X: -2, Y: 1 + 7}) == 0 and eq.subs({X: 2 + 7, Y: -1}) != 0,
     "b1 : centre (−2;1) et rayon 7 (points du cercle), pas (2;−1)")
V.vf(q, False)

q = Q["b2"]
M, d = (-2, 3), (2, -1, -3)
H = proj(M, d)
V.cle(q, [lire_point(c) == H for c in q["choix"]])
V.ok(H == (2, 1) and tuple(POINTS["b2"]["H"]) == (2, 1), "b2 : H(2;1) (calcul et figure)")
V.ok(all(sur(d, lire_point(c)) for c in q["choix"]), "b2 : les quatre propositions sont sur d (seule la perpendicularité départage)")
V.ok(lire_point(q["choix"][3])[0] == M[0], "b2 : distracteur « à la verticale de M » reproduit")
V.ok(meme_droite(droite_pn(M, (1, 2)), (1, 2, -4)), "b2 : Δ : x + 2y − 4 = 0")

q = Q["b3"]
M, d = (5, 4), (1, 1, -3)
H = proj(M, d)
D = droite_pn(M, (-1, 1))
V.ok(meme_droite(D, (-1, 1, 1)) and H == (2, 1) and tuple(POINTS["b3"]["H"]) == (2, 1), "b3 : Δ : −x + y + 1 = 0 et H(2;1) (calcul et figure)")
V.ok(dist(M, H) == 3 * sp.sqrt(2) and len(q["etapes"]) == 4, "b3 : MH = 3√2, 4 étapes")
V.ok(sur(d, (3, 0)) and dist(M, (3, 0)) == sp.sqrt(20) and abs(math.sqrt(20) - 4.47) < 0.005, "b3 : distracteur MP = √20 ≈ 4,47 reproduit")

q = Q["b4"]
eq = X ** 2 + Y ** 2 - 4 * X + 10 * Y - 7
V.ok(sp.expand((X - 2) ** 2 + (Y + 5) ** 2 - 36 - eq) == 0, "b4 : x² + y² − 4x + 10y − 7 = (x − 2)² + (y + 5)² − 36")
V.saisies(q, sp.Integer(6))
V.ok(sp.sqrt(4 + 25 + 7) == 6, "b4 : r² = 4 + 25 + 7 = 36")

q = Q["b5"]
W, A = (-1, 3), (1, 7)
T = droite_pn(A, vec(W, A))
verites = [
    (A[0] + 1) ** 2 + (A[1] - 3) ** 2 == 20,
    sp.Matrix([list(vec(W, A)), list(T[:2])]).rank() == 1,
    meme_droite(T, (1, 2, -15)),
    meme_droite(T, (2, -1, 5)),
    sp.sqrt(20) == 20,
]
V.cle(q, verites)
V.ok(sur((2, -1, 5), W) and sur((2, -1, 5), A), "b5 : distracteur 2x − y + 5 = 0 = droite (ΩA)")
V.ok(POINTS["b5"] == {"A": 20, "T_A": 0}, "b5 : figure (A sur le cercle et sur T)")

# ================================================================ quiz 3
V.titre("Quiz 3 : méthodes et configurations")
q = Q["c1"]
A, B = (-3, 1), (1, 5)
I = ((A[0] + B[0]) / sp.Integer(2), (A[1] + B[1]) / sp.Integer(2))
med = droite_pn(I, vec(A, B))
V.vf(q, meme_droite(med, (1, 1, -2)))
V.ok(meme_droite(droite_pn(A, (1, -1)), (1, -1, 4)) and sur((1, -1, 4), B), "c1 : distracteur (AB) : x − y + 4 = 0")

q = Q["c2"]
A, B = (-1, -2), (7, 4)
I = ((A[0] + B[0]) / sp.Integer(2), (A[1] + B[1]) / sp.Integer(2))
k = (dist(A, B) / 2) ** 2
V.ok(I == (3, 1) and k == 25 and dist(I, A) ** 2 == 25, "c2 : centre (3;1), k = r² = 25")
V.saisies(q, k)
V.ok(dist(A, B) ** 2 == 100, "c2 : distracteur 100 = AB² reproduit")

q = Q["c3"]
W, d = (-1, 2), (1, -2, 10)
H = proj(W, d)
r = sp.sqrt(5)
pos = "tangente" if dist(W, H) == r else ("deux" if dist(W, H) < r else "aucun")
V.ok(H == (-2, 4) and pos == "tangente" and tuple(POINTS["c3"]["H"]) == (-2, 4), "c3 : H(−2;4), ΩH = √5 = r (calcul et figure)")
V.cle(q, [pos == "tangente" and "H(-2" in q["choix"][0], pos == "deux", pos == "aucun", sur(d, W)])
sol = sp.solve([X - 2 * Y + 10, (X + 1) ** 2 + (Y - 2) ** 2 - 5], [X, Y], dict=True)
V.ok(len(sol) == 1 and (sol[0][X], sol[0][Y]) == (-2, 4), "c3 : un seul point commun (système résolu)")

q = Q["c4"]
A, B, C = (0, -1), (2, 3), (6, 1)
I = (sp.Integer(3), sp.Integer(0))
verites = [
    ps(vec(B, A), vec(B, C)) == 0,
    ps(vec(A, B), vec(A, C)) == 0,
    ((A[0] + C[0]) / sp.Integer(2), (A[1] + C[1]) / sp.Integer(2)) == I and dist(I, B) == dist(I, A),
    dist(I, A) == sp.sqrt(10) and dist(I, B) == sp.sqrt(10) and dist(I, C) == sp.sqrt(10),
    dist(I, A) ** 2 == 40,
]
V.cle(q, verites)

q = Q["c5"]
sol = sp.solve([X ** 2 + Y ** 2 - 10, Y - X + 2], [X, Y], dict=True)
pts = sorted((s[X], s[Y]) for s in sol)
EF = dist(*pts)
V.ok(pts == [(-1, -3), (3, 1)] and EF == 4 * sp.sqrt(2), "c5 : E(−1;−3), F(3;1), EF = 4√2")
V.saisies(q, EF, tol=0.005)

# ================================================================ épreuve
V.titre("Épreuve : antenne-relais et route")
W, Vg, n = (2, 3), (9, 2), (1, 2)
route = droite_pn(Vg, n)
q = Q["x1"]
V.cle(q, [meme_droite(lire_droite(c), route) for c in q["choix"]])
V.ok(meme_droite(route, (1, 2, -13)) and POINTS["antenne"]["V_route"] == 0, "x1 : x + 2y − 13 = 0, V sur la route (figure)")
V.ok(meme_droite(droite_pn(Vg, (2, -1)), (2, -1, -16)), "x1 : distracteur 2x − y − 16 = 0 (n pris comme directeur)")

q = Q["x2"]
V.vf(q, dist(W, Vg) < 7)
V.ok(dist(W, Vg) ** 2 == 50 and abs(math.sqrt(50) - 7.07) < 0.005, "x2 : ΩV = √50 ≈ 7,07")

H = proj(W, route)
q = Q["x3"]
V.ok(meme_droite(droite_pn(W, (-2, 1)), (-2, 1, 1)) and H == (3, 5) and sur(route, H), "x3 : Δ : y = 2x − 1, H(3;5) sur la route")
V.ok(tuple(POINTS["antenne"]["H"]) == (3, 5) and len(q["etapes"]) == 4, "x3 : figure et 4 étapes")

q = Q["x4"]
V.ok(dist(W, H) == sp.sqrt(5), "x4 : ΩH = √5")
V.saisies(q, dist(W, H), tol=0.005)

q = Q["x5"]
pos = "deux" if dist(W, H) < 5 else ("tangente" if dist(W, H) == 5 else "aucun")
V.cle(q, [pos == "deux", pos == "tangente", pos == "aucun", False])

q = Q["x6"]
sol = sp.solve([X + 2 * Y - 13, (X - 2) ** 2 + (Y - 3) ** 2 - 25], [X, Y], dict=True)
communs = {(s[X], s[Y]) for s in sol}
V.cle(q, [lire_point(c) in communs for c in q["choix"]])
V.ok(communs == {(-1, 7), (7, 3)} and POINTS["antenne"]["E"] == 25 and POINTS["antenne"]["F"] == 25, "x6 : E(−1;7), F(7;3) (calcul et figure)")
V.ok(all(sur(route, lire_point(c)) for c in q["choix"]), "x6 : les cinq points proposés sont sur la route")
V.ok(sp.expand((11 - 2 * Y) ** 2 + (Y - 3) ** 2 - 25) == 5 * Y ** 2 - 50 * Y + 105, "x6 : équation 5y² − 50y + 105 = 0")

q = Q["x7"]
EF = dist((-1, 7), (7, 3))
V.ok(EF == 4 * sp.sqrt(5) and 2 * sp.sqrt(25 - dist(W, H) ** 2) == EF, "x7 : EF = 4√5 = 2√(r² − ΩH²)")
V.saisies(q, EF, tol=0.005)

V.fin()
