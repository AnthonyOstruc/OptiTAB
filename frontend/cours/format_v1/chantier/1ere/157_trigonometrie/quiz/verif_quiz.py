# -*- coding: utf-8 -*-
"""Vérifications du quiz « Trigonométrie » (notion 157).

Toutes les réponses refaites par le calcul formel (sympy) : conversions, longueurs d'arc, points images
(différence multiple de 2π), signes selon le quadrant, relation fondamentale, valeurs remarquables, angles
associés, équations sin x = a et cos x = a (solveset sur l'intervalle demandé), triangle rectangle, lecture
d'un point ; épreuve de l'éolienne (conversion, arc, hauteurs, encadrement, équation, distance).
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
t = sp.Symbol("t", real=True)


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


def meme_point(a, b):
    q = sp.nsimplify((a - b) / (2 * pi))
    return q.is_integer


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_157.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_81.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("7\\pi}{9}", "140", "essuie", "100^\\circ", "23\\pi}{6}", "5}{13}", "12}{13}", "31\\pi}{4}", "\\pi}{8}",
            "13\\pi}{3}", "échelle", "2\\cos x + \\sqrt{3}", "éolienne", "pale", "300", "15\\sqrt{2}", "20\\sqrt{2}",
            "60 + 30"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "guideV", "coteV", "arcVert")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or "otGreenDark" in FIG[q["figure_corrige"]] for q in V.QUESTIONS),
     "chaque figure de corrigé porte la réponse en vert")
avec = [q["id"] for q in V.QUESTIONS if q.get("figure_corrige")]
V.ok(len(avec) >= 17, f"schémas dans {len(avec)} corrigés (sans schéma : calculs purs a1, c1, x1, x3, x5)")
V.ok(all(q.get("figure") for q in V.QUESTIONS if "(figure)" in q["enonce"] or "de la figure" in q["enonce"]),
     "énoncés qui citent une figure : figure fournie")

# ================================================================ quiz 1
V.titre("Quiz 1 : cercle trigonométrique, cosinus et sinus")
V.vf(Q["a1"], sp.Rational(7, 9) * 180 == 140)

ell = 45 * 100 * pi / 180
V.ok(sp.simplify(ell - 25 * pi) == 0 and proche(ell, 78.5, 0.05), "a2 : ℓ = 25π ≈ 78,5 cm")
V.saisies(Q["a2"], ell, 0.05)
V.ok(proche(POINTS["a2"]["ell"], ell) and 45 * 100 == 4500 and proche(5 * pi / 9, 1.745, 0.001), "a2 : figure ; distracteurs 4 500 et 1,7")

ch3 = [-pi / 6, pi / 6, 5 * pi / 6, -5 * pi / 6]
V.cle(Q["a3"], [meme_point(c, 23 * pi / 6) for c in ch3])
V.ok(proche(POINTS["a3"]["t"], -math.pi / 6), "a3 : figure M(−π/6)")

ech = [1.7, 2.0, 2.4, 2.9, 3.1]
cles4 = [[sp.cos(u) < 0, sp.sin(u) < 0, abs(math.cos(u) ** 2 + math.sin(u) ** 2 - 1) < 1e-12, sp.pi / 2 < u < sp.pi,
          sp.cos(u) > sp.sin(u)] for u in ech]
V.ok(all(c == cles4[0] for c in cles4), "a4 : mêmes conclusions pour tout t de ]π/2 ; π[ (5 valeurs testées)")
V.cle(Q["a4"], [bool(b) for b in cles4[0]])
V.ok(POINTS["a4"]["cos"] < 0 < POINTS["a4"]["sin"], "a4 : figure dans le deuxième quadrant")

s5 = sp.Rational(5, 13)
c5 = -sp.sqrt(1 - s5 ** 2)
V.ok(c5 == sp.Rational(-12, 13), "a5 : cos t = −12/13")
V.saisies(Q["a5"], c5)
V.ok(proche(POINTS["a5"]["cos"], -12 / 13) and proche(POINTS["a5"]["sin"], 5 / 13), "a5 : figure")

# ================================================================ quiz 2
V.titre("Quiz 2 : valeurs remarquables et angles associés")
V.vf(Q["b1"], sp.cos(pi / 3) == s3 / 2)
V.ok(sp.cos(pi / 3) == sp.Rational(1, 2) and proche(POINTS["b1"]["cos"], 0.5), "b1 : cos π/3 = 1/2 ; figure")

paires = [(pi / 6, (s3 / 2, sp.Rational(1, 2))), (pi / 4, (s2 / 2, s2 / 2)), (pi / 3, (sp.Rational(1, 2), s3 / 2)), (pi / 2, (0, 1))]
V.ok(all(sp.cos(a) == c and sp.sin(a) == s for a, (c, s) in paires), "b2 : coordonnées des 4 points recalculées")
V.ok(len(set(p[1] for p in paires)) == 4 and len(Q["b2"]["droite"]) == 4, "b2 : 4 paires distinctes")
V.ok(all(proche(u, math.cos(a)) and proche(v, math.sin(a)) for (u, v), a in zip(POINTS["b2"]["pts"], (math.pi / 6, math.pi / 4, math.pi / 3))),
     "b2 : figure")

ch = [-sp.Rational(1, 2), sp.Rational(1, 2), -s3 / 2, s3 / 2]
V.cle(Q["b3"], [c == sp.cos(4 * pi / 3) for c in ch])
V.ok(proche(POINTS["b3"]["cos"], -0.5), "b3 : figure")

V.ok(meme_point(31 * pi / 4, -pi / 4) and sp.sin(31 * pi / 4) == -s2 / 2 and (31 * pi / 4 + pi / 4) == 8 * pi,
     "b4 : 31π/4 = 8π − π/4, sin = −√2/2")
V.ok(len(Q["b4"]["etapes"]) == 5 and proche(POINTS["b4"]["sin"], -math.sqrt(2) / 2), "b4 : 5 étapes ; figure")

som = sp.simplify(sp.sin(pi / 8) ** 2 + sp.sin(3 * pi / 8) ** 2)
V.ok(som == 1 and sp.simplify(sp.sin(3 * pi / 8) - sp.cos(pi / 8)) == 0, "b5 : somme = 1, sin 3π/8 = cos π/8")
V.saisies(Q["b5"], som, 0)
V.ok(proche(POINTS["b5"]["sin2"], POINTS["b5"]["cos1"]), "b5 : figure (segments égaux)")

# ================================================================ quiz 3
V.titre("Quiz 3 : équations, méthodes et automatismes")
V.vf(Q["c1"], meme_point(13 * pi / 3, pi / 3))

I1 = sp.Interval.Lopen(-pi, pi)
sol2 = sp.solveset(sp.Eq(sp.sin(x), -sp.Rational(1, 2)), x, I1)
V.ok(sol2 == sp.FiniteSet(-pi / 6, -5 * pi / 6), f"c2 : solutions {sol2}")
ch2 = [-pi / 6, -5 * pi / 6, 7 * pi / 6, pi / 6, -pi / 3]
V.cle(Q["c2"], [c in sol2 for c in ch2])
V.ok(sp.sin(7 * pi / 6) == -sp.Rational(1, 2) and 7 * pi / 6 not in I1, "c2 : 7π/6 bon point mais hors intervalle")
V.ok(all(proche(v, -0.5) for v in POINTS["c2"]["sin"]), "c2 : figure")

h3 = 5 * sp.sin(pi / 3)
ch3 = [5 * s3 / 2, sp.Rational(5, 2), 5 * s3, 5 * s2 / 2]
V.cle(Q["c3"], [sp.simplify(c - h3) == 0 for c in ch3])
V.ok(proche(POINTS["c3"]["h"], h3) and proche(POINTS["c3"]["pied"], 2.5) and proche(h3, 4.33, 0.005), "c3 : h ≈ 4,33 m ; pied à 2,5 m ; figure")

V.ok(-2 * pi / 3 in I1 and meme_point(-2 * pi / 3, 4 * pi / 3) and proche(POINTS["c4"]["t"], -2 * math.pi / 3)
     and round(POINTS["c4"]["t"] / (math.pi / 6)) == -4, "c4 : M(−2π/3), 4 graduations dans le sens indirect")
V.saisies(Q["c4"], -2 * pi / 3)

sol5 = sp.solveset(2 * sp.cos(x) + s3, x, sp.Interval.Ropen(0, 2 * pi))
V.ok(sol5 == sp.FiniteSet(5 * pi / 6, 7 * pi / 6), f"c5 : solutions {sol5}")
V.saisies(Q["c5"], max(sol5))
V.ok(all(proche(v, -math.sqrt(3) / 2) for v in POINTS["c5"]["cos"]), "c5 : figure")

# ================================================================ épreuve
V.titre("Épreuve : la pale d'une éolienne")
h = 60 + 30 * sp.sin(t)
a = 300 * pi / 180
V.cle(Q["x1"], [c == a for c in (5 * pi / 3, 3 * pi / 5, 5 * pi / 6, 10 * pi / 3)])
V.ok(sp.Rational(3, 5) * 180 == 108 and sp.Rational(10, 3) * 180 == 600, "x1 : distracteurs 108° et 600°")

V.ok(30 * a == 50 * pi and proche(POINTS["x2"]["ell"], 50 * math.pi), "x2 : ℓ = 50π ; figure")
V.saisies(Q["x2"], 30 * a, 0.05)

V.ok(h.subs(t, pi / 6) == 75 and proche(60 + 15 * s3, 86, 0.05), "x3 : h(π/6) = 75 ; distracteur ≈ 86")
V.saisies(Q["x3"], h.subs(t, pi / 6), 0)

h4 = h.subs(t, 5 * pi / 3)
V.cle(Q["x4"], [sp.simplify(c - h4) == 0 for c in (60 - 15 * s3, 60 + 15 * s3, sp.Integer(45), 60 - 15 * s2)])
V.ok(proche(h4, 34.0, 0.05) and proche(POINTS["x4"]["h"], h4), "x4 : ≈ 34,0 m ; figure")

J = sp.Interval(0, 2 * pi)
V.vf(Q["x5"], sp.minimum(h, t, J) == 30 and sp.maximum(h, t, J) == 90)

sol6 = sp.solveset(h - (60 + 15 * s2), t, sp.Interval.Ropen(0, 2 * pi))
V.ok(sol6 == sp.FiniteSet(pi / 4, 3 * pi / 4), f"x6 : solutions {sol6}")
V.cle(Q["x6"], [c in sol6 for c in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4, pi / 3)])
V.ok(proche(POINTS["x6"]["y"], 60 + 15 * math.sqrt(2)) and proche(60 + 15 * s2, 81.2, 0.05), "x6 : 60 + 15√2 ≈ 81,2 ; figure")

sv = sp.Symbol("s")
st = sp.solve(sp.Eq(60 + 30 * sv, 70), sv)
ct = sp.sqrt(1 - st[0] ** 2)
d7 = 30 * ct
V.ok(60 + 30 * st[0] == 70 and sp.simplify(d7 - 20 * s2) == 0 and sp.sqrt(30 ** 2 - 10 ** 2) == 20 * s2, "x7 : sin t = 1/3, d = 20√2")
V.saisies(Q["x7"], d7, 0.05)
V.ok(proche(POINTS["x7"]["d"], d7) and proche(POINTS["x7"]["y"], 70), "x7 : figure")

V.fin()
