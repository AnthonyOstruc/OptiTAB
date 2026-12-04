# -*- coding: utf-8 -*-
"""Vérifications du quiz « Calcul vectoriel et produit scalaire » (notion 158).

Toutes les réponses refaites par le calcul exact (sympy) : produit scalaire par les normes et l'angle, par
projection (hexagone placé en coordonnées exactes), par les normes (polarisation), en coordonnées ; bilinéarité
développée symboliquement ; angle par arccos ; orthogonalité ; Al-Kashi ; ensemble MA·MB = k ; médiane ;
épreuve de la régate (coordonnées, norme, angle, angle droit, projeté, distance, médiane).
Distracteurs reproduits, figures relues (POINTS = calcul), énoncés sans vert, données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
pi, s2, s3 = sp.pi, sp.sqrt(2), sp.sqrt(3)
M = sp.Matrix


def ps(u, v):
    return sp.simplify(u[0] * v[0] + u[1] * v[1])


def norme(u):
    return sp.sqrt(u[0] ** 2 + u[1] ** 2)


def vec(a, b):
    return (b[0] - a[0], b[1] - a[1])


def angle_deg(u, v):
    return sp.nsimplify(sp.acos(sp.nsimplify(ps(u, v) / (norme(u) * norme(v)))) * 180 / pi)


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


def nb(s):
    return sp.nsimplify(sp.sympify(s.replace("$", "").replace("{,}", ".").replace(",", ".").replace("\\,", "")
                                    .replace("−", "-"), rational=True))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_158.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_82.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V", "VI"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("AC = 5\\sqrt{2}", "AC = 4\\sqrt{2}", "AB = 7", "hexagone", "150", "135", "13}{2}", "(5\\,;1)", "(-3\\,;2)", "-27",
            "régate", "bouée", "9\\,;7", "5\\,;9", "6\\sqrt{3}", "(7\\,;-2)", "(4\\,;14)", "(6\\,;-5)", "(4\\,;3)", "(-5\\,;12)",
            "4\\vec{i} - 9", "k\\,;7", "MA = 7", "MB = 9", "\\|\\vec{v}\\| = 12", "\\|\\vec{v}\\| = 9", "3\\vec{v}"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "guideV", "coteV", "arcV", "vecV")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")

# ================================================================ quiz 1
V.titre("Quiz 1 : définition et projection")
q = Q["a1"]
uv = 2 * 9 * sp.cos(2 * pi / 3)
V.vf(q, uv == 9)
V.ok(uv == -9 and proche(POINTS["a1"]["uv"], -9) and proche(POINTS["a1"]["proj"], -9), "a1 : u·v = −9 (calcul, figure, projeté)")

q = Q["a2"]
A, B, C = (0, 0), (6, 0), (5, 5)
V.ok(norme(vec(A, C)) == 5 * s2 and angle_deg(vec(A, B), vec(A, C)) == 45, "a2 : figure à l'échelle (AC = 5√2, angle 45°)")
r = 6 * 5 * s2 * sp.cos(pi / 4)
V.ok(r == 30 and ps(vec(A, B), vec(A, C)) == 30 and proche(POINTS["a2"]["ps"], 30), "a2 : AB·AC = 30 (cosinus = coordonnées = projection)")
V.saisies(q, sp.Integer(30))
V.ok(proche(6 * 5 * math.sqrt(2), 42.43, 0.01) and proche(6 * 5 * math.sqrt(2) / 2, 21.2, 0.03), "a2 : distracteurs 42,4 et 21,2 reproduits")

q = Q["a3"]
A, B, C = (0, 0), (5, 0), (-2, sp.Rational(5, 2))
r = ps(vec(A, B), vec(A, C))
V.cle(q, [nb(c) == r for c in q["choix"]])
V.ok(r == -10 and proche(POINTS["a3"]["ps"], -10), "a3 : AB·AC = −AB × AH = −10")

q = Q["a4"]
P = {n: (1 + 2 * sp.cos(sp.rad(-120 + 60 * i)), s3 + 2 * sp.sin(sp.rad(-120 + 60 * i))) for i, n in enumerate("ABCDEF")}
P = {n: (sp.nsimplify(sp.simplify(a)), sp.nsimplify(sp.simplify(b))) for n, (a, b) in P.items()}
V.ok(all(sp.simplify(norme(vec(P[a], P[b])) - 2) == 0 for a, b in zip("ABCDEF", "BCDEFA")), "a4 : hexagone régulier de côté 2")
AB = vec(P["A"], P["B"])
val = {n: sp.simplify(ps(AB, vec(P["A"], P[n]))) for n in "BCDEF"}
V.ok(val == {"B": 4, "C": 6, "D": 4, "E": 0, "F": -2}, f"a4 : produits AB·AX = {val}")
V.ok(all(proche(POINTS["a4"][n], val[n]) for n in val), "a4 : valeurs de la figure = calcul")
attendus = [val["E"] == 0, val["F"] == -2, val["D"] == 8, val["C"] == 6, val["B"] == 2]
V.cle(q, attendus)

q = Q["a5"]
c = sp.nsimplify(-6 * s3 / (4 * 3))
ang = sp.acos(c) * 180 / pi
V.ok(c == -s3 / 2 and sp.simplify(ang - 150) == 0 and proche(POINTS["a5"]["cos"], -math.sqrt(3) / 2), "a5 : cos = −√3/2, angle 150°")
V.saisies(q, sp.Integer(150))

# ================================================================ quiz 2
V.titre("Quiz 2 : règles de calcul et coordonnées")
q = Q["b1"]
th = sp.Symbol("th", real=True)
n2 = 25 + 2 * 5 * 12 * sp.cos(th) + 144
V.ok(n2.subs(th, pi / 2) == 169 and sp.simplify(n2.subs(th, pi / 3)) == 229, "b1 : ‖u+v‖² = 169 seulement si u ⊥ v ; 229 à 60°")
V.vf(q, False)
V.ok(proche(POINTS["b1"]["norme"], math.sqrt(229)) and proche(POINTS["b1"]["uv"], 30), "b1 : figure (√229 ≈ 15,1 ; u·v = 30)")
V.ok(abs(math.sqrt(229) - 15.1) < 0.05, "b1 : arrondi 15,1")

q = Q["b2"]
uv = sp.Rational(1, 2) * (4 + 25 - 16)
V.ok(uv == sp.Rational(13, 2) and proche(POINTS["b2"]["uv"], 6.5) and proche(POINTS["b2"]["umv"], 4), "b2 : u·v = 13/2 (calcul et figure)")
V.saisies(q, uv)

q = Q["b3"]
u1, u2, v1, v2 = sp.symbols("u1 u2 v1 v2", real=True)
u, v = (u1, u2), (v1, v2)
dev = sp.expand(ps((2 * u1 + v1, 2 * u2 + v2), (u1 - 3 * v1, u2 - 3 * v2)))
forme = sp.expand(2 * ps(u, u) - 5 * ps(u, v) - 3 * ps(v, v))
V.ok(sp.simplify(dev - forme) == 0, "b3 : (2u + v)·(u − 3v) = 2‖u‖² − 5u·v − 3‖v‖² (bilinéarité)")
V.ok(2 * 9 - 5 * 2 - 3 * 1 == 5, "b3 : valeur 5")
# exemple concret : ‖u‖ = 3, ‖v‖ = 1, u·v = 2 réalisable (|u·v| ≤ ‖u‖‖v‖)
ue, ve = (3, 0), (sp.Rational(2, 3), sp.sqrt(1 - sp.Rational(4, 9)))
V.ok(norme(ue) == 3 and sp.simplify(norme(ve)) == 1 and ps(ue, ve) == 2
     and sp.simplify(ps((2 * ue[0] + ve[0], 2 * ue[1] + ve[1]), (ue[0] - 3 * ve[0], ue[1] - 3 * ve[1]))) == 5,
     "b3 : données réalisables, résultat 5 retrouvé sur un exemple")
V.ok(len(Q["b3"]["etapes"]) == 4, "b3 : 4 étapes")

q = Q["b4"]
ang = angle_deg((5, 1), (-3, 2))
V.cle(q, [nb(c.replace("^\\circ", "")) == ang for c in q["choix"]])
V.ok(ang == 135 and proche(POINTS["b4"]["angle"], 135), "b4 : angle 135° (calcul et figure)")
V.ok(ps((5, 1), (-3, 2)) == -13 and sp.sqrt(26 * 13) == 13 * s2, "b4 : u·v = −13 et √26·√13 = 13√2")

q = Q["b5"]
kk = sp.Symbol("kk")
sol = sp.solve(ps(vec((2, 1), (5, 3)), vec((2, 1), (kk, 7))), kk)
V.ok(sol == [-2] and proche(POINTS["b5"]["ps"], 0), f"b5 : k = {sol} (calcul et figure)")
V.saisies(q, sp.Integer(-2))
V.ok(sp.solve(3 * (kk - 2) - 12, kk) == [6], "b5 : distracteur 6 (erreur de signe) reproduit")

# ================================================================ quiz 3
V.titre("Quiz 3 : triangle, cercle et automatismes")
V.vf(Q["c1"], ps((7, -2), (4, 14)) == 0)

q = Q["c2"]
res = [ps((6, -5), (4, 3)), norme((-5, 12)), 10 * 3 * sp.cos(pi / 3), ps((4, -9), (1, 1))]
V.ok(res == [nb(d) for d in q["droite"]], f"c2 : associations {res}")
V.ok(len(set(res)) == 4, "c2 : résultats distincts")

q = Q["c3"]
BC2 = 49 + 32 - 2 * 7 * 4 * s2 * sp.cos(pi / 4)
V.ok(sp.simplify(BC2) == 25 and proche(POINTS["c3"]["BC"], 5) and proche(POINTS["c3"]["AC"], 4 * math.sqrt(2)),
     "c3 : BC² = 25, BC = 5 (calcul et figure)")
V.saisies(q, sp.Integer(5))
V.ok(49 + 32 == 81 and 49 + 32 + 56 == 137, "c3 : distracteurs 9 (sans le terme en cosinus) et √137 (mauvais signe) reproduits")

q = Q["c4"]
MI2 = -27 + sp.Rational(12 ** 2, 4)
V.ok(MI2 == 9 and proche(POINTS["c4"]["ps"], -27), "c4 : MI² = 9, rayon 3 (calcul et point M de la figure)")
V.cle(q, [True, False, False, False])
V.ok(sp.Rational(144, 4) == 36, "c4 : cercle de diamètre [AB] = rayon 6 ≠ 3")

q = Q["c5"]
MIc = [s for s in sp.solve(sp.Eq(49 + 81, 2 * x ** 2 + sp.Rational(64, 2)), x) if s > 0]
V.ok(MIc == [7] and proche(POINTS["c5"]["MI"], 7) and proche(POINTS["c5"]["MA"], 7) and proche(POINTS["c5"]["MB"], 9),
     "c5 : MI = 7 (calcul et figure à l'échelle)")
V.saisies(q, sp.Integer(7))
V.ok(sp.Rational(130 - 16, 2) == 57 and 130 - 32 == 98, "c5 : distracteurs √57 et √98 reproduits")

# ================================================================ épreuve
V.titre("Épreuve : régate")
A, B, C = (1, 1), (9, 7), (5, 9)
AB, AC, CA, CB = vec(A, B), vec(A, C), vec(C, A), vec(C, B)
V.ok((FM.RA, FM.RB, FM.RC) == (A, B, C), "épreuve : bouées de la figure = énoncé")
V.saisies(Q["x1"], ps(AB, AC))
V.ok(ps(AB, AC) == 80 and AB[0] * AC[1] + AB[1] * AC[0] == 88, "x1 : AB·AC = 80 (distracteur croisé 88)")
V.ok(norme(AB) == 10, "x2 : AB = 10 unités = 1 000 m")
V.cle(Q["x2"], [nb(c.replace("\\,", "").replace(" m", "")) == norme(AB) * 100 for c in Q["x2"]["choix"]])
ang = sp.acos(ps(AB, AC) / (norme(AB) * norme(AC))) * 180 / pi
V.ok(abs(float(ang) - 26.565) < 0.001 and proche(POINTS["regate"]["angle"], float(ang)), f"x3 : angle BAC = {float(ang):.3f}°")
V.saisies(Q["x3"], sp.Float(round(float(ang), 1)), tol=0.05)
V.ok(abs(float(ang) - 26.6) <= 0.05, "x3 : arrondi au dixième 26,6")
V.vf(Q["x4"], ps(CA, CB) == 0)
AH = ps(AB, AC) / norme(AB)
H = (A[0] + AH / 10 * AB[0], A[1] + AH / 10 * AB[1])
V.ok(AH == 8 and proche(POINTS["regate"]["H"][0], H[0]) and proche(POINTS["regate"]["H"][1], H[1]), "x5 : AH = 8 unités (figure : H)")
V.ok(ps(vec(H, C), AB) == 0, "x5 : (CH) ⊥ (AB)")
V.saisies(Q["x5"], AH * 100)
CH = norme(vec(H, C))
HB = norme(vec(H, B))
V.ok(CH == 4 and HB == 2 and proche(POINTS["regate"]["CH"], 4), "x6 : CH = 4 et HB = 2 unités")
I = ((A[0] + B[0]) / sp.Integer(2), (A[1] + B[1]) / sp.Integer(2))
V.cle(Q["x6"], [0 < AH < norme(AB), CH * 100 == 400, HB * 100 == 200, H == I, CH == norme(CB)])
CI = sp.sqrt((norme(CA) ** 2 + norme(CB) ** 2 - norme(AB) ** 2 / 2) / 2)
V.ok(CI == 5 and norme(vec(C, I)) == 5 and proche(POINTS["regate"]["CI"], 5), "x7 : CI = 5 unités (médiane = calcul direct = figure)")
V.saisies(Q["x7"], CI * 100)

V.fin()
