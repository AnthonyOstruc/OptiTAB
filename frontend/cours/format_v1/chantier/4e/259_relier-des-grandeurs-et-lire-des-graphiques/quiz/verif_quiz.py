# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Relier des grandeurs et lire des graphiques » (4e, notion 259).

Tous les calculs refaits en nombres exacts (fractions) : formules testées, formules de tableur évaluées avec les
priorités, coordonnées des points, lectures sur les graphiques (distance du kayak interpolée segment par segment,
puissance du panneau solaire, volume de la cuve), maximum, variations, paliers, pentes, proportionnalité ; chaque
choix relu et comparé ; figures d'énoncé et du contexte sans vert ; données absentes du cours, des exercices et
de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", r"pv{", "[vert,", "lecture")  # notes, points et lectures vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_254.txt", "exercices.txt", "fiche_174.txt"))
DN = MF.DONNEES


def sym(x):
    x = F(x)
    return sp.Rational(x.numerator, x.denominator)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[3], P[3], P[4], P[5], P[5]],
     "épreuve : parties I, II, III, IV, IV, V, VI, VI (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_254.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)) and len(P) == 6, "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("b2", "b2"), ("b3", "b3"), ("b4", "b3"), ("b5", "b3"), ("c4", "c4")]
     and EXO.get("contexte_figure") == "x_contexte" and all("otGreen" not in FIG[n] and r"\pv" not in FIG[n] and "lecture" not in FIG[n]
                                                             for n in ("b2", "b3", "c4", "x_contexte")),
     "figures d'énoncé (b2, b3, c4, contexte) sans vert ni lecture")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 4, "les quatre questions à cocher ont des grilles différentes")

V.titre("Données")
for mot in ("kayak", "Noé", "ponton", "5 + 7t", "équilatéral", "citerne", "$60$ L", "=A2^3", "=3*A2", "=2*A2^2-5", "$8$ cm", "livres",
            "panneau", "$225$", r"1{,}5x", r"(2\ ;\ 5)", "ascenseur", "arrosoir", "glaçon", "balle", "cuve", "pommes", "disque",
            "$15$ €", r"0{,}5x"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la sortie en kayak")
K = [(F(t).limit_denominator(), F(d).limit_denominator()) for t, d in DN["kayak"]]


def dist(t):
    t = F(t)
    for (t0, d0), (t1, d1) in zip(K, K[1:]):
        if t0 <= t <= t1:
            return d0 + (d1 - d0) * (t - t0) / (t1 - t0)
    raise ValueError(t)


def instants(d):
    """Tous les instants où la distance vaut d (segments non horizontaux)."""
    out = set()
    for (t0, d0), (t1, d1) in zip(K, K[1:]):
        if d0 != d1 and min(d0, d1) <= d <= max(d0, d1):
            out.add(t0 + (d - d0) * (t1 - t0) / (d1 - d0))
    return sorted(out)


V.ok(K == [(0, 0), (F(3, 2), F(9, 2)), (2, F(9, 2)), (F(5, 2), 6), (4, 0)] and all(r"(axis cs:%g,%g)" % p in FIG["x_contexte"] for p in DN["kayak"]),
     "contexte : courbe (0 ; 0), (1,5 ; 4,5), (2 ; 4,5), (2,5 ; 6), (4 ; 0) dessinée")
prix = lambda t: 5 + 7 * F(t)  # noqa: E731
V.ok(DN["prix"] == (5, 7) and "$5$ € pour le gilet" in EXO["contexte"] and "$7$ € par heure" in EXO["contexte"], "contexte : 5 € puis 7 € par heure")
V.cle(Q["x1"], [c == r"$P = 5 + 7t$" for c in Q["x1"]["choix"]])
V.ok(prix(2) == 19 and 12 * 2 == 24 and 7 + 5 * 2 == 17, "x1 : test 2 h → 19 € ; leurres 12t (24 €), 7 + 5t")
V.cle(Q["x2"], [c == "`=5+7*A2`" for c in Q["x2"]["choix"]])
V.ok(all(prix(t) == p for t, p in DN["tableur"]), "x2 : tableur de la figure relu (0 → 5, 1 → 12, 2 → 19)")
V.vf(Q["x3"], prix(26) == 3)
V.ok(prix(3) == 26 and prix(26) == 187, "x3 : le point est (3 ; 26) ; (26 ; 3) est faux")
V.saisies(Q["x4"], sym(dist(3)))
V.ok(dist(3) == 4 and r"\lirev{3}{4}" in FIG["x4_corrige"], "x4 : à 3 h, 4 km (lecture dessinée) ; refusés 3, 6, 4,5")
dmax = max(d for _, d in K)
tmax = [t for t, d in K if d == dmax]
verites = [dist(1) == 3, dist(F(13, 4)) == 3, len(instants(3)) == 1, dmax == 6 and tmax == [F(5, 2)], dist(4) == 6]
V.cle(Q["x5"], verites)
V.ok(instants(3) == [1, F(13, 4)] and r"\lirex{3.25}{3}" in FIG["x5_corrige"] and r"\lirex{1}{3}" in FIG["x5_corrige"],
     "x5 : 3 km à 1 h et à 3 h 15 min (deux lectures dessinées) ; maximum 6 km à 2 h 30")
V.cle(Q["x6"], [c.startswith("Non : les points sont alignés") for c in Q["x6"]["choix"]])
V.ok(prix(0) == 5 and prix(1) - prix(0) == prix(2) - prix(1) == 7 and prix(1) / 1 != prix(2) / 2,
     "x6 : points alignés (+7 € par heure) mais P(0) = 5 ≠ 0 ; quotients 12 et 9,5 différents")
paliers = [(t1 - t0) for (t0, d0), (t1, d1) in zip(K, K[1:]) if d0 == d1]
V.saisies(Q["x7"], sym(paliers[0] * 60))
V.ok(paliers == [F(1, 2)], "x7 : un seul palier, de 1,5 h à 2 h : 30 min")
vit = [abs(d1 - d0) / (t1 - t0) for (t0, d0), (t1, d1) in zip(K, K[1:])]
V.ok(vit == [3, 0, 3, 4] and max(vit) == vit[3], "x8 : vitesses 3, 0, 3 et 4 km/h ; la plus grande au retour")
V.cle(Q["x8"], [c.startswith("Au retour") for c in Q["x8"]["choix"]])
V.ok(F(6) / F(3, 2) == 4 and F(9, 2) / F(3, 2) == 3 and F(3, 2) / F(1, 2) == 3, "x8 : 6 ÷ 1,5 = 4 ; 4,5 ÷ 1,5 = 3 ; 1,5 ÷ 0,5 = 3")

# ====================================================================== quiz 1
V.titre("Quiz 1 : formules et tableur")
c = sp.symbols("c", positive=True)
formules = {r"$P = 3c$": 3 * c, r"$P = c^3$": c ** 3, r"$P = c + 3$": c + 3, r"$P = c^2$": c ** 2}
V.cle(Q["a1"], [sp.simplify(formules[ch] - (c + c + c)) == 0 for ch in Q["a1"]["choix"]])
V.vf(Q["a2"], all(v == 60 - 4 * t for t, v in DN["citerne"]))
V.ok(DN["citerne"] == [(0, 60), (1, 56), (5, 40), (15, 0)], "a2 : tableau de la figure relu (vide au bout de 15 min)")
A2 = 6
attendu = {"le triple du nombre de A2": ("`=3*A2`", 3 * A2), "le cube du nombre de A2": ("`=A2^3`", A2 ** 3),
           "le nombre de A2 augmenté de $3$": ("`=A2+3`", A2 + 3), "le tiers du nombre de A2": ("`=A2/3`", A2 // 3)}
V.ok([attendu[g][0] for g in Q["a3"]["gauche"]] == Q["a3"]["droite"]
     and all("$%d$" % v in FIG["a3_corrige"] for _, v in attendu.values()), "a3 : triple, cube, +3, tiers ; exemple A2 = 6 relu (18, 216, 9, 2)")
V.saisies(Q["a4"], sym(2 * 4 ** 2 - 5))
V.ok(2 * 4 ** 2 - 5 == 27 and (2 * 4) ** 2 - 5 == 59 and 2 * 4 - 5 == 3 and 2 * 4 ** 2 == 32 and 4 ** 2 - 5 == 11,
     "a4 : 27 ; refusés 59 (produit d'abord), 3 (sans puissance), 32 (sans − 5), 11 (sans × 2)")
x = sp.symbols("x", positive=True)
Pr, Ar = 2 * 8 + 2 * x, 8 * x
verites = [sp.expand(16 + 2 * x - Pr) == 0, sp.expand(8 * x - Ar) == 0, Pr.subs(x, 3) == 22, sp.expand(8 + x - Pr) == 0, Ar.subs(x, 5) == 13]
V.cle(Q["a5"], verites)
V.ok(Ar.subs(x, 5) == 40, "a5 : aire 40 cm² pour x = 5 (et non 13)")

# ====================================================================== quiz 2
V.titre("Quiz 2 : représenter et lire un graphique")
V.cle(Q["b1"], [ch.startswith("Non : le nombre de livres") for ch in Q["b1"]["choix"]])
V.ok(all(abs(m - .8 * n) < 1e-9 for n, m in DN["livres"]) and "ligne" not in FIG["b1_corrige"].split(r"\begin{axis}")[1].split(r"\end{axis}")[0].replace("lecture", ""),
     "b1 : points de la pile de livres non reliés")
g = [int(v) for v in DN["graduation"]]
ecarts = [b - a for a, b in zip(g, g[1:])]
V.vf(Q["b2"], len(set(ecarts)) == 1)
V.ok(ecarts == [5, 5, 10, 20] and all("$+%d$" % e in FIG["b2_corrige"] for e in set(ecarts)), "b2 : écarts 5, 5, 10, 20 (écrits dans le corrigé)")
t = sp.symbols("t", real=True)
Ps = 300 - sp.Rational(25, 3) * (t - 12) ** 2
V.saisies(Q["b3"], sp.maximum(Ps, t, sp.Interval(6, 18)))
V.ok(sp.maximum(Ps, t, sp.Interval(6, 18)) == 300 and Ps.subs(t, 12) == 300 and r"\pv{12}{300}" in FIG["b3_corrige"], "b3 : maximum 300 W à 12 h")
sol = sorted(sp.solve(sp.Eq(Ps, 225), t))
V.ok(sol == [9, 15] and "$9$ h et $15$ h" in Q["b4"]["etapes"][3] and r"\lirex{9}{225}" in FIG["b4_corrige"] and r"\lirex{15}{225}" in FIG["b4_corrige"]
     and Q["b4"]["etapes"][0].startswith("Repérer $225$ W sur l'axe vertical"), "b4 : 225 W à 9 h et à 15 h ; ordre axe vertical → horizontale → points → abscisses")
deriv = sp.diff(Ps, t)
verites = [all(deriv.subs(t, v) > 0 for v in (6.5, 9, 11.5)) and all(deriv.subs(t, v) < 0 for v in (12.5, 15, 17.5)), False,
           Ps.subs(t, 6) == 0 and Ps.subs(t, 18) == 0, Ps.subs(t, 10) == Ps.subs(t, 14), Ps.subs(t, 16) > Ps.subs(t, 9)]
V.cle(Q["b5"], verites)
V.ok(Ps.subs(t, 16) == sp.Rational(500, 3) and abs(float(Ps.subs(t, 10)) - 266.67) < .01 and "constante" in Q["b5"]["explication"],
     "b5 : 0 W constant avant 6 h ; P(10) = P(14) ≈ 266,7 ; P(16) ≈ 167 < 225")

# ====================================================================== quiz 3
V.titre("Quiz 3 : proportionnalité et allure")
X = sp.symbols("X")
fs = {r"$y = 1{,}5x$": sp.Rational(3, 2) * X, r"$y = 1{,}5x + 2$": sp.Rational(3, 2) * X + 2, r"$y = x^2$": X ** 2, r"$y = 12 - x$": 12 - X}
V.cle(Q["c1"], [sp.simplify(fs[ch] - fs[ch].subs(X, 1) * X) == 0 for ch in Q["c1"]["choix"]])
V.vf(Q["c2"], len({F(y, x_) for x_, y in DN["c2"]}) == 1)
V.ok({F(y, x_) for x_, y in DN["c2"]} == {F(5, 2)} and all(r"\fill[otNavy] (axis cs:%g,%g)" % p in FIG["c2_corrige"] for p in DN["c2"]),
     "c2 : quotients 2,5 ; points dessinés")
V.ok(list(zip(Q["c3"]["gauche"], Q["c3"]["droite"])) == [
    ("un ascenseur arrêté à un étage : son altitude", "un palier horizontal"),
    ("un arrosoir rempli à un robinet au débit constant : le volume d'eau", "une droite qui monte"),
    ("un glaçon qui fond : sa masse", "une courbe qui descend"),
    ("une balle lancée vers le haut : sa hauteur", "une courbe qui monte puis redescend")], "c3 : palier, droite, descente, sommet")
pentes = [F(d1 - d0, t1 - t0) for (t0, d0), (t1, d1) in zip(DN["cuve"], DN["cuve"][1:])]
V.saisies(Q["c4"], sym(max(pentes)))
V.ok(pentes == [5, 2] and r"\pv{4}{20}" in FIG["c4_corrige"], "c4 : 20 L en 4 min (5 L/min) puis 12 L en 6 min (2 L/min)")
r_, n_ = sp.symbols("r n", positive=True)
lin = lambda e, v: sp.simplify(e - e.subs(v, 1) * v) == 0  # noqa: E731
verites = [lin(sp.Rational(12, 5) * r_, r_), lin(sp.pi * r_ ** 2, r_), lin(2 * sp.pi * r_, r_), lin(15 + 3 * n_, n_), F(1, 2) * 8 == 4]
V.cle(Q["c5"], verites)

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
