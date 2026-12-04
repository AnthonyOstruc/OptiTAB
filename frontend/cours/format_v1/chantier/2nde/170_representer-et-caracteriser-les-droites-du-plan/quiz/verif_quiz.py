# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Représenter et caractériser les droites du plan » (mathématiques Seconde, notion 170).

Tout est recalculé en valeurs exactes (Fraction, sympy) : vecteurs directeurs (colinéarité par le déterminant),
appartenance d'un point, équation cartésienne par det(AM, u) = 0, vecteur (−b ; a), pente et ordonnée à
l'origine, parallèle par un point, alignement, intersections, système des roses et des tulipes, positions
relatives, affirmations-réflexes ; épreuve de la piste cyclable (vecteur, pente, p, équation cartésienne,
carrefour, piste parallèle, système sans solution, bilan) ; droites et points des figures relus dans POINTS ;
graduations des figures (aucune ne touche un trait) ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM
x, y = sp.symbols("x y", real=True)


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def col(u, v):
    return det(u, v) == 0


def sur(eq, p):
    a, b, c = eq
    return a * p[0] + b * p[1] + c == 0


def directeur(eq):
    a, b, _ = eq
    return (-b, a)


def inter(e1, e2):
    s = sp.solve([e1[0] * x + e1[1] * y + e1[2], e2[0] * x + e2[1] * y + e2[2]], [x, y], dict=True)
    return s


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("(figure" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_226.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_140.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les sept parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(V.QUIZ["parties"]), "l'épreuve a une question dans chaque partie")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")

# --- données absentes des sources (points, vecteurs, équations des énoncés)
BS = chr(92)


def couples(t):
    t = t.replace("−", "-")
    p = re.findall(r"\((-?[0-9]+)\s*(?:" + re.escape(BS) + r",)?\s*;\s*(-?[0-9]+)\)", t)
    return {(int(a), int(b)) for a, b in p}


def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "")
    return re.sub(r"\s+", "", t)


src_couples = couples(tout)
src_norm = norm(tout)
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
mes_couples = couples(enonces)
# (1 ; 2) n'est pas une donnée choisie : c'est le couple (a ; b) des coefficients de l'avenue x + 2y − 22 = 0 (piège de x8)
communs = sorted(mes_couples & src_couples - {(1, 2)})
V.ok(not communs, f"aucun point ni vecteur des énoncés ({len(mes_couples)} couples) n'est repris des sources {communs}")
EQS = ["3x + 5y - 7", "4x - 3y + c", "4x - 3y + 13", "4x - y + 2", "x + 4y - 6", "2x + 5 = 0", "y - 7 = 0", "9x - 6y + 3",
       "3x - 2y + 1", "y = \\frac{2}{3}x - 2", "y = \\frac{3}{2}x - 2", "2x - 5y + 1", "2x - 3y + 6", "y = 2x + 3",
       "y = -x + 12", "y = 4x + 3", "y = -3x + 2", "y = -3x - 4", "3x - y + 2", "-6x + 2y - 4", "y = 2x + 6",
       "y = -x + 6", "5x + 2y - 1", "y = 4x - 1", "y = 4x + 7", "x + 2y = 3", "2x + 4y = 5", "y = -2x + 6",
       "x + 2y - 22", "3x - 4y + 4", "3x - 4y = -4", "6x - 8y = 5", "y = \\frac{3}{4}x + 1", "y = -\\frac{1}{2}x + 11"]
V.ok(all(norm(e) in norm(enonces + " ".join(" ".join(q.get("etapes", [])) for q in V.QUESTIONS)
                          + " ".join(q["explication"] for q in V.QUESTIONS)) for e in EQS),
     f"les {len(EQS)} équations contrôlées figurent bien dans le quiz")
reprises = [e for e in EQS if norm(e) in src_norm]
V.ok(not reprises, f"aucune des {len(EQS)} équations du quiz n'est reprise des sources {reprises}")
for mot in ("piste", "fleuriste", "tulipe", "rose", "carrefour", "avenue", "gare"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# --- figures d'énoncé : ni vert ni réponse
for nom in ("a1_enonce", "b2_enonce", "ex_enonce"):
    V.ok("otGreen" not in FIG[nom], f"{nom} : énoncé sans vert")
V.ok(not any(s in FIG["a1_enonce"] for s in ("+2", "-3", "overrightarrow", "otOrange")), "a1_enonce : ni vecteur ni escalier (réponse)")
V.ok(not any(s in FIG["b2_enonce"] for s in ("frac", "Delta x", "Delta y", "p =")), "b2_enonce : ni pente ni p écrits")
V.ok(not any(s in FIG["ex_enonce"] for s in ("frac", "$I$", "$a$", "Delta'", "otOrange")), "ex_enonce : données seulement")


# --- graduations : recalcul indépendant (aucune étiquette d'axe ne touche un trait de la figure)
def etiquettes_axes(code):
    return re.findall(r"legG,fill=white,anchor=([a-z ]+)\] at \(([-0-9.]+),([-0-9.]+)\) \{\$(O|[0-9]+)\$\}", code)


def segments(code):
    return [((float(a), float(b)), (float(c), float(d))) for a, b, c, d in
            re.findall(r"\\draw\[(?:otNavy|otGreenDark|otOrange)[^\]]*\] \(([-0-9.]+),([-0-9.]+)\) -- \(([-0-9.]+),([-0-9.]+)\);", code)]


graduees = [n for n, c in FIG.items() if "Stealth[length=1.6mm]" in c]
probleme = []
for nom in graduees:
    code = FIG[nom]
    for anc, sx, sy, t in etiquettes_axes(code):
        w = 0.38 if t == "O" else 0.19 * len(t) + 0.12
        b = FM._boite(float(sx), float(sy), w, 0.36, anc)
        if any(FM._coupe(p, q, b, 0.03) for p, q in segments(code)):
            probleme.append((nom, t))
V.ok(not probleme, f"{len(graduees)} repères : O et les graduations ne touchent aucune droite ni aucun vecteur {probleme}")
V.ok(not any(re.search(r"legG,fill=white,anchor=[a-z ]+\] at \([-0-9.]+,[-0-9.]+\) \{\$-[0-9]+\$\}", FIG[n]) for n in graduees),
     "aucune graduation négative (le signe − se confondrait avec une ligne du quadrillage)")
reperes_ep = [n for n in graduees if n == "ex_enonce" or n.startswith("x")]
V.ok(len({tuple(t for *_, t in etiquettes_axes(FIG[n]) if t != "O") for n in reperes_ep}) == 1,
     "épreuve : mêmes graduations sur les huit figures")

# ================================================================ quiz 1
V.titre("Quiz 1 : vecteur directeur et équation cartésienne")
A1, B1 = (-4, 5), (0, -1)
AB = (B1[0] - A1[0], B1[1] - A1[1])
V.ok(AB == (4, -6), "a1 : AB = (4 ; −6)")
V.cle(Q["a1"], [col(AB, (2, -3)), col(AB, (-3, 2)), col(AB, (-6, -4)), col(AB, (-4, 5))])
V.ok(POINTS["a1"]["A"] == A1 and POINTS["a1"]["B"] == B1 and sur(POINTS["a1"]["eq"], A1) and sur(POINTS["a1"]["eq"], B1),
     "a1_enonce : la droite tracée passe par A et B")
V.ok(sur(FM.D1, (A1[0] + 2, A1[1] - 3)), "a1_corrige : l'escalier +2 / −3 retombe sur la droite")
V.ok(det((-3, 2), (2, -3)) != 0 and det((-4, 5), AB) != 0, "a1 : distracteurs (−3 ; 2) (coordonnées inversées) et (−4 ; 5) (coordonnées de A)")

V.vf(Q["a2"], sur((3, 5, -7), (9, -4)))
V.ok(POINTS["a2"]["sur"] and FM.D2 == (3, 5, -7), "a2_corrige : M tracé sur d")

A3, U3 = (-4, -1), (3, 4)
c3 = sp.Symbol("c")
cval = sp.solve(4 * A3[0] - 3 * A3[1] + c3, c3)[0]
V.ok(cval == 13 and sp.expand(det((x + 4, y + 1), U3)) == 4 * x - 3 * y + 13, "a3 : c = 13 (det(AM, u) = 4(x + 4) − 3(y + 1))")
V.ok(sur((4, -3, 13), (A3[0] + U3[0], A3[1] + U3[1])) and directeur((4, -3, 13)) == U3, "a3 : (−b ; a) = (3 ; 4) = u")
V.ok(16 + 3 == 19 and -cval == -13, "a3 : distracteurs 19 (signe de −3 × 1) et −13")
V.saisies(Q["a3"], 13, 0)
V.ok(POINTS["a3"]["sur"] and FM.D3 == (4, -3, 13), "a3_corrige : droite tracée = 4x − 3y + 13 = 0")

A4 = [(4, -1, 2), (1, 4, -6), (2, 0, 5), (0, 1, -7)]
D4 = [(1, 4), (-4, 1), (0, -1), (1, 0)]
V.ok(all(col(directeur(e), D4[i]) for i, e in enumerate(A4)), "a4 : chaque vecteur de droite est colinéaire à (−b ; a)")
V.ok(all(sum(col(directeur(e), v) for v in D4) == 1 for e in A4), "a4 : chaque droite n'a qu'un vecteur associé possible")
V.ok(Q["a4"]["droite"] == ["$(1\\,;4)$", "$(-4\\,;1)$", "$(0\\,;-1)$", "$(1\\,;0)$"], "a4 : paires dans l'ordre")
V.ok(all(r[2].startswith(v) for r, v in zip(FM.A4, ["$(1\\,;4)$", "$(-4\\,;1)$", "$(0\\,;-1)$", "$(1\\,;0)$"])),
     "a4_corrige : tableau conforme")

E5 = (9, -6, 3)
V.cle(Q["a5"], [all(sp.Rational(u, v) == sp.Rational(3, 1) for u, v in zip(E5, (3, -2, 1))),
                col(directeur(E5), (9, -6)), col(directeur(E5), (-2, -3)), sur(E5, (5, 8)), sur(E5, (-1, 0))])
V.ok(POINTS["a5"] == {"P_sur": True, "Q_sur": False} and sur(E5, (3, 5)), "a5_corrige : (5 ; 8) sur d, vecteur jusqu'à (3 ; 5) sur d, (−1 ; 0) hors de d")

# ================================================================ quiz 2
V.titre("Quiz 2 : équation réduite, pente, parallèles, alignement")
m1 = F(-3 - 5, 3 - (-1))
V.ok(m1 == -2, "b1 : m = −8/4 = −2")
V.cle(Q["b1"], [m1 == -2, m1 == F(-1, 2), m1 == 2, m1 == F(1, 2)])
V.ok(F(3 - (-1), -3 - 5) == F(-1, 2), "b1 : distracteur −1/2 (Δx/Δy)")
V.ok(POINTS["b1"]["sur"], "b1_corrige : A et B sur la droite tracée")

V.ok(FM.Db2 == (3, -2, -4) and all(POINTS["b2"]["sur"]), "b2_enonce : la droite tracée est y = 3/2 x − 2 (points (0 ; −2), (2 ; 1), (4 ; 4))")
V.vf(Q["b2"], F(3, 2) == F(2, 3))

m3 = F(-5 - 7, 6 - (-2))
p3 = 7 - m3 * (-2)
V.ok(m3 == F(-3, 2) and p3 == 4, "b3 : m = −3/2, p = 4")
V.saisies(Q["b3"], 4, 0)
V.ok(7 + m3 * (-2) == 10 and -p3 == -4, "b3 : distracteurs 10 (signe) et −4")
V.ok(POINTS["b3"]["sur"], "b3_corrige : A, B et (0 ; 4) sur la droite")

m4 = F(2, 5)
p4 = -3 - m4 * 5
V.ok(sp.solve(2 * x - 5 * y + 1, y)[0] == sp.Rational(2, 5) * x + sp.Rational(1, 5) and p4 == -5, "b4 : y = 2/5 x + 1/5 ; p = −5")
et4 = Q["b4"]["etapes"]
V.ok("isole" in et4[0] and "même pente" in et4[1] and "P \\in d'" in et4[2] and "p = -5" in et4[3] and "x - 5" in et4[4],
     "b4 : étapes dans l'ordre du raisonnement")
V.ok(POINTS["b4"]["P_sur"] and POINTS["b4"]["parallele"] and FM.Db4p == (2, -5, -25), "b4_corrige : d' parallèle à d, passe par P")

A5, B5, C5p = (-5, -4), (1, 0), (7, 4)
AB5, AC5 = (6, 4), (12, 8)
V.cle(Q["b5"], [col(AB5, AC5), F(4, 6) == F(3, 2), col(AB5, directeur((2, -3, 6))),
                col(AB5, directeur((2, -3, 6))) and sur((2, -3, 6), B5), F(4, 6) == F(-3, 2)])
V.ok(POINTS["b5"] == {"ABC": True, "B_delta": False}, "b5_corrige : A, B, C sur (AB) ; B hors de Δ")

# ================================================================ quiz 3
V.titre("Quiz 3 : intersections, système, réflexes")
s1 = inter((2, -1, 3), (1, 1, -12))
V.ok(s1 == [{x: 3, y: 9}], "c1 : intersection (3 ; 9)")
V.cle(Q["c1"], [all(sur(e, p) for e in ((2, -1, 3), (1, 1, -12))) for p in ((3, 9), (9, 3), (9, 21), (-3, -3))])
V.ok(POINTS["c1"]["I"] == (3, 9) and POINTS["c1"]["sur"], "c1_corrige : I(3 ; 9) sur les deux droites")

V.vf(Q["c2"], inter((1, 0, 2), (4, -1, 3)) == [{x: -2, y: -5}])
V.ok(POINTS["c2"]["sur"], "c2_corrige : (−2 ; −5) sur les deux droites")

r, t = sp.symbols("r t")
s3 = sp.solve([3 * r + 2 * t - 13, r + 4 * t - 11], [r, t], dict=True)
V.ok(s3 == [{r: 3, t: 2}], "c3 : rose 3 €, tulipe 2 €")
V.saisies(Q["c3"], 3, 0)
V.ok(POINTS["c3"]["sur"], "c3_corrige : (3 ; 2) sur les deux droites")


def position(e1, e2):
    if det(directeur(e1), directeur(e2)) != 0:
        s = inter(e1, e2)[0]
        return ("sécantes", (s[x], s[y]))
    k = [F(a, b) for a, b in zip(e2, e1) if b != 0]
    return ("confondues", None) if all(sp.Matrix([e1, e2]).rank() == 1 for _ in [0]) else ("parallèles et distinctes", None)


C4 = [((3, 1, -2), (3, 1, 4)), ((3, -1, 2), (-6, 2, -4)), ((2, -1, 6), (1, 1, -6)), ((1, 0, 1), (0, 1, -7))]
pos4 = [position(*c) for c in C4]
V.ok(pos4 == [("parallèles et distinctes", None), ("confondues", None), ("sécantes", (0, 6)), ("sécantes", (-1, 7))],
     "c4 : positions recalculées (rang de la matrice des coefficients, intersection)")
V.ok(Q["c4"]["droite"] == ["parallèles et distinctes", "confondues", "sécantes en $(0\\,;6)$", "sécantes en $(-1\\,;7)$"],
     "c4 : paires dans l'ordre")
V.ok(all(sur(e, p) for e, p in [((3, 1, -2), (0, 2)), ((3, 1, 4), (0, -4))]), "c4 : y = −3x + 2 et y = −3x − 4 bien écrites")

sys5 = sp.Matrix([[1, 2], [2, 4]])
V.ok(sys5.det() == 0 and sp.solve([x + 2 * y - 3, 2 * x + 4 * y - 5], [x, y], dict=True) == [], "c5 : système sans solution")
V.cle(Q["c5"], [col(directeur((5, 2, -1)), (5, 2)), True, True, False, sp.solve(-2 * x + 6, x) == [6]])
V.ok(POINTS["c5"] == [False, True, True, False, False], "c5_corrige : verdicts du tableau")

# ================================================================ épreuve
V.titre("Épreuve : la piste cyclable")
G, M, E = (-4, -2), (4, 4), (4, -3)
GM = (M[0] - G[0], M[1] - G[1])
DD, DA = (3, -4, 4), (1, 2, -22)
V.ok(GM == (8, 6) and sur(DD, G) and sur(DD, M), "piste : GM = (8 ; 6) ; Δ : 3x − 4y + 4 = 0 passe par G et M")
V.ok(POINTS["piste"] == {"G": G, "M": M, "E": E, "I": (8, 7), "eq": DD}, "ex_enonce : G, M, E et Δ tracés")
V.cle(Q["x1"], [col(GM, v) for v in ((-4, -3), (3, 4), (6, 8), (8, -6))])
mE = F(GM[1], GM[0])
V.ok(mE == F(3, 4), "x2 : pente 6/8 = 3/4")
V.vf(Q["x2"], mE == F(4, 3))
pE = G[1] - mE * G[0]
V.ok(pE == 1 and M[1] - mE * M[0] == 1, "x3 : p = 1 (avec G comme avec M)")
V.saisies(Q["x3"], 1, 0)
V.cle(Q["x4"], [sur(e, G) and sur(e, M) for e in ((3, -4, 4), (4, -3, 4), (3, 4, 4), (3, -4, -4))])
sI = inter(DD, DA)
V.ok(sI == [{x: 8, y: 7}] and sur(DA, (8, 7)), "x5 : carrefour I(8 ; 7)")
V.ok(sp.solve(DA[0] * x + DA[1] * y + DA[2], y)[0] == -x / 2 + 11 and F(3, 4) != F(-1, 2), "x5 : a : y = −x/2 + 11, pentes différentes")
et5 = Q["x5"]["etapes"]
V.ok("réduite de $a$" in et5[0] and "différentes" in et5[1] and "x = 8" in et5[2] and "= 7" in et5[3] and "Contrôle" in et5[4],
     "x5 : étapes dans l'ordre du raisonnement")
V.ok(POINTS["x5"]["I_sur"], "x5_corrige : I sur Δ et sur a")
p6 = E[1] - mE * E[0]
V.ok(p6 == -6, "x6 : p' = −3 − 3 = −6")
V.saisies(Q["x6"], -6, 0)
V.ok(POINTS["x6"]["E_sur"] and FM.DDp == (3, -4, -24), "x6_corrige : Δ' : 3x − 4y − 24 = 0 passe par E")
V.ok(sp.Matrix([[3, -4], [6, -8]]).det() == 0, "x7 : déterminant nul")
V.vf(Q["x7"], len(sp.solve([3 * x - 4 * y + 4, 6 * x - 8 * y - 5], [x, y], dict=True)) == 1)
V.ok(sp.solve([3 * x - 4 * y + 4, 6 * x - 8 * y - 5], [x, y], dict=True) == [] and FM.DS == (6, -8, -5),
     "x7_corrige : aucune solution, droite 6x − 8y = 5 tracée")
V.cle(Q["x8"], [sur(DD, (12, 10)), sur(DD, (8, 7)), False, col(directeur(DA), (1, 2)), det(directeur(DD), directeur(FM.DDp)) == 0 and pE != p6])
V.ok(POINTS["x8"] == [True, True, False, False, True], "x8_corrige : verdicts du tableau")

V.fin()
