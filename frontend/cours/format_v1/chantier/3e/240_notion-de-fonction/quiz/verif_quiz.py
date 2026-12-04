# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Notion de fonction » (3e, notion 240).

Tous les calculs refaits en valeurs exactes (sympy) : images, antécédents (équations résolues), tableaux de
valeurs, points d'une courbe, lectures graphiques sur la courbe de f(x) = 0,2x³ − 1,8x + 1 (zéros, maximum,
images), fonction volume V(x) = x(24 − 2x)² (maximum en 4, antécédents de 500, 972 et 1 100) ; chaque choix
recalculé ; réponses refusées expliquées ; figures d'énoncé sans vert ni réponse ; données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!22", "otGreen!25")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_235.txt", "exercices.txt", "fiche_155.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    return sp.Rational(str(v).replace(",", "."))


def reels(expr, a=None, b=None):
    """Solutions réelles de expr = 0, éventuellement dans ]a ; b[."""
    s = list(dict.fromkeys(sp.Poly(sp.expand(expr), x).real_roots()))  # racines exactes (CRootOf si besoin)
    if a is not None:
        s = [r for r in s if a < r < b]
    return sorted(s, key=float)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:5]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_235.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
ENONCES = {"b1", "b3", "b4", "b5", "x4", "x6"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : tableaux b1 et x4, courbes b3, b4, b5 et x6")
for i in sorted(ENONCES):
    code = FIG[Q[i]["figure"]]
    V.ok(not any(m in code for m in ("otGreen", "lirev", "lirex", "niveau", "seuil", "noteV", "noteO", "pnt")),
         f"{i} : figure d'énoncé sans vert, sans lecture tracée ni point marqué")
V.ok(FIG["b3_enonce"] == FIG["b4_enonce"] == FIG["b5_enonce"] and "0.2*x^3-1.8*x+1" in FIG["b3_enonce"], "b3, b4, b5 : la même courbe")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")
V.ok(not any(re.search(r"(proposition|réponse|choix) (n°|[A-D]\b|\d)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa position")

V.titre("Données")
for mot in ("plaque", "carton", "boîte", "fleuriste", "rose", "vase", "bouquet", "$120$ km/h", "$360$", "x^2 + 4", "4x - 7",
            "2x^2 - x + 1", "x^2 + 2x - 5", "0{,}2x^3", "g(6)", "h(9)", "k(4)", "k(1)", "972", "864", "980", r"1\,024", "800",
            "x^2$ et", "35{,}5", "2{,}5x", "A(-1", "$-17$", r"1\,805", r"1\,100", "$500$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(r"f(-2) &= 4 - (-2)^2" in SOURCES and "3x^2 - 12" in SOURCES,
     "f(−2) des exercices porte sur 4 − x² et la fonction des exercices est 3x² − 12 : ici 3x² − 5, autre fonction")

V.titre("Quiz 1 : image et antécédent")
V.cle(Q["a1"], [c == r"$-1$ est l'image de $6$ par $g$." for c in Q["a1"]["choix"]])
V.ok(Q["a1"]["choix"][1:] == [r"$6$ est l'image de $-1$ par $g$.", r"$-1$ est un antécédent de $6$ par $g$.", r"$g(-1) = 6$."],
     "a1 : distracteurs = inversions des rôles")
fa2 = 3 * x ** 2 - 5
V.vf(Q["a2"], fa2.subs(x, -2) == -17)
V.ok(fa2.subs(x, -2) == 7 and 3 * (-4) - 5 == -17, "a2 : f(−2) = 7 ; l'erreur −2² = −4 donne −17")
g3 = 4 * x - 7
V.ok(reels(g3 - 13) == [5], "a3 : 4x − 7 = 13 a une seule solution, 5")
V.saisies(Q["a3"], 5)
V.ok([R(r) for r in Q["a3"]["refusees"]] == [g3.subs(x, 13), R(13 - 7) / 4, R(20) * 4],
     "a3 : refusées 45 = g(13), 1,5 (oubli de + 7), 80 (× 4 au lieu de ÷ 4)")
V.ok(Q["a4"]["droite"] == [r"$h(4) = 9$", r"$h(9) = 4$", r"$k(4) = 1$", r"$k(1) = 4$"]
     and Q["a4"]["gauche"][0].startswith(r"L'image de $4$ par $h$ est $9$") and Q["a4"]["gauche"][1].startswith(r"$4$ est l'image de $9$")
     and Q["a4"]["gauche"][2].startswith(r"$4$ est un antécédent de $1$ par $k$") and r"$(1\ ;\ 4)$" in Q["a4"]["gauche"][3],
     "a4 : chaque phrase face à son égalité (le nombre de départ entre parenthèses)")
f5 = x ** 2 + 4
V.cle(Q["a5"], [reels(f5 - 4) == [], f5.subs(x, -3) == 13, f5.subs(x, -3) == f5.subs(x, 3), reels(f5 - 20) == [4], reels(f5 - 2) == []])
V.ok(reels(f5 - 20) == [-4, 4] and reels(f5 - 4) == [0], "a5 : 20 a deux antécédents (−4 et 4) ; 4 en a un (0)")

V.titre("Quiz 2 : tableau de valeurs et courbe")
f1 = x ** 2 + 2 * x - 5
V.ok(DN["b1"]["ys"] == [f1.subs(x, a) for a in DN["b1"]["xs"]] and DN["b1"]["xs"] == list(range(-3, 3)),
     "b1 : tableau de x² + 2x − 5 pour x de −3 à 2")
ant = [a for a, b in zip(DN["b1"]["xs"], DN["b1"]["ys"]) if b == -2]
V.cle(Q["b1"], [c == r"$-3$ et $1$" and ant == [-3, 1] for c in Q["b1"]["choix"]])
V.ok(f1.subs(x, -2) == -5 and reels(f1 + 2) == [-3, 1], "b1 : −5 est l'image de −2 (distracteur) ; −2 n'a pas d'autre antécédent")
f2 = 2 * x ** 2 - x + 1
V.vf(Q["b2"], f2.subs(x, -1) == 4)
V.ok(2 - 1 + 1 == 2, "b2 : l'oubli de −(−1) = +1 donne 2")
fc = R("0.2") * x ** 3 - R("1.8") * x + 1
V.saisies(Q["b3"], fc.subs(x, -2))
V.ok(fc.subs(x, -2) == 3 and fc.subs(x, 2) == -1, "b3 : f(−2) = 3 ; refusée −1 = f(2) (signe oublié)")
V.ok(reels(fc - 1) == [-3, 0, 3], "b4 : f(x) = 1 a exactement trois solutions, −3, 0 et 3")
e4 = Q["b4"]["etapes"]
V.ok("ordonnées" in e4[0] and "horizontale" in e4[1] and "tous" in e4[2] and "$-3$, $0$ et $3$" in e4[3] and "trois" in e4[4],
     "b4 : axe des ordonnées → horizontale → tous les points → abscisses → trois antécédents")
mx = max(fc.subs(x, -sp.sqrt(3)), fc.subs(x, R("3.5")))
V.cle(Q["b5"], [fc.subs(x, 2) == -1, len(reels(fc, R("-3.5"), R("3.5"))) == 1, fc.subs(x, 0) == 1, mx >= 4, fc.subs(x, 3) == fc.subs(x, -3)])
z = reels(fc, R("-3.5"), R("3.5"))
V.ok(len(z) == 3 and mx < 4 and fc.subs(x, R("-3.5")) > -2, "b5 : trois zéros dans le cadre, maximum < 4, la courbe reste dans le cadre")
V.ok(all(abs(float(a) - b) < 1e-6 for a, b in zip(z, DN["courbe"]["zeros"])), "b5 : figure, les trois zéros marqués au bon endroit")

V.titre("Quiz 3 : modéliser")
Pr = R("2.5") * x + 8
choix_c1 = [Pr, 8 * x + R("2.5"), R("10.5") * x, R("2.5") * (x + 8)]
V.cle(Q["c1"], [V.egal(c, Pr) for c in choix_c1])
V.ok([Q["c1"]["choix"][i] for i in range(4)] == [r"$P(x) = 2{,}5x + 8$", r"$P(x) = 8x + 2{,}5$", r"$P(x) = 10{,}5x$", r"$P(x) = 2{,}5(x + 8)$"]
     and Pr.subs(x, 4) == 18, "c1 : expressions des choix relues ; contrôle P(4) = 18")
V.vf(Q["c2"], Pr.subs(x, 6) == 23)
V.ok(Pr.subs(x, 23) == R("65.5"), "c2 : l'erreur P(23) = 65,5")
V.ok(reels(Pr - R("35.5")) == [11], "c3 : 2,5x + 8 = 35,5 a pour solution 11, un nombre entier de roses")
V.saisies(Q["c3"], 11)
V.ok([R(r) for r in Q["c3"]["refusees"]] == [Pr.subs(x, R("35.5")), R("35.5") / R("2.5"), (R("35.5") + 8) / R("2.5")],
     "c3 : refusées 96,75 = P(35,5), 14,2 (vase oublié), 17,4 (vase ajouté au lieu d'être retiré)")
d = 120 * x
e4c = Q["c4"]["etapes"]
V.ok(R(360) / 120 == 3 and d.subs(x, 3) == 360 and d.subs(x, R("1.5")) == 180 == R(360) / 2 and d.subs(x, 4) == 480,
     "c4 : d(3) = 360, d(1,5) = 180 (moitié du trajet), d(4) = 480 hors du trajet")
V.ok("heures" in e4c[0] and "120t" in e4c[1] and r"0 \leqslant t \leqslant 3" in e4c[2] and "180" in e4c[3] and "Contrôle" in e4c[4],
     "c4 : variable → expression → valeurs possibles → calcul → contrôle")
A, p = x ** 2, 4 * x
V.cle(Q["c5"], [A.subs(x, 3) == p.subs(x, 3), True, A.subs(x, 4) / 4 == A.subs(x, 2) / 2, A.subs(x, 4) == p.subs(x, 4), True])
V.ok(reels(A - p, 0, 100) == [4] and A.subs(x, 3) == 9 and p.subs(x, 3) == 12, "c5 : A(x) = p(x) seulement pour x = 4 (x > 0) ; A(3) = 9, p(3) = 12")

V.titre("Épreuve : la boîte en carton")
ctx = EXO["contexte"]
Vx = x * (24 - 2 * x) ** 2
V.ok("$24$ cm de côté" in ctx and "V(x) = x(24 - 2x)^2" in ctx and "sans couvercle" in ctx, "contexte : plaque de 24 cm, V(x) = x(24 − 2x)²")
V.ok(V.egal((24 - 2 * x) * (24 - 2 * x) * x, Vx), "V(x) = (24 − 2x) × (24 − 2x) × x : la formule admise est juste")
V.cle(Q["x1"], [V.egal(a, Vx) for a in ((24 - 2 * x) ** 2 * x, (24 - x) ** 2 * x, 24 ** 2 * x, (24 - 2 * x) ** 2 * 2 * x)])
V.vf(Q["x2"], Vx.subs(x, 5) == 1805)
V.ok(Vx.subs(x, 5) == 980 and 5 * 19 ** 2 == 1805, "x2 : V(5) = 980 ; l'erreur 5 × 19² = 1 805")
V.saisies(Q["x3"], Vx.subs(x, 2))
V.ok(Vx.subs(x, 2) == 800 and [R(r) for r in Q["x3"]["refusees"]] == [2 * (24 - 2) ** 2, 20 ** 2, 2 * 20],
     "x3 : V(2) = 800 ; refusées 968 (2x oublié), 400 (facteur x oublié), 40 (produit avant le carré)")
V.ok(DN["x4"]["xs"] == [1, 2, 3, 4, 5, 6] and DN["x4"]["ys"] == [Vx.subs(x, a) for a in range(1, 7)], "x4 : tableau de V pour x de 1 à 6")
r972 = reels(Vx - 972, 0, 12)
V.ok(len(r972) == 2 and r972[0] == 3 and abs(float(r972[1] - (21 - sp.sqrt(117)) / 2)) < 1e-12 and 5 < r972[1] < 6,
     "x4 / x8 : 972 a exactement deux antécédents dans ]0 ; 12[ : 3 et (21 − √117)/2 ≈ 5,09")
V.cle(Q["x4"], [len(r972) >= 1 and 3 in r972 and len(r972) > 1, len(r972) == 1, False, False])
V.ok(abs(DN["V"]["z972"][0] - 3) < 1e-6 and abs(DN["V"]["z972"][1] - float(r972[1])) < 1e-6, "x8 : figure, les deux antécédents de 972")
e5 = Q["x5"]["etapes"]
V.ok(Vx.subs(x, 6) == 864 and "abscisse" in e5[0] and r"12^2" in e5[2] and "864" in e5[2] and "ordonnée" in e5[3] and "appartient" in e5[4],
     "x5 : V(6) = 6 × 12² = 864 ; abscisse → calcul → comparaison avec l'ordonnée → conclusion")
crit = reels(sp.diff(Vx, x), 0, 12)
Vmax = Vx.subs(x, crit[0])
r500 = reels(Vx - 500, 0, 12)
V.ok(crit == [4] and Vmax == 1024 and all(Vx.subs(x, b) <= 1024 for b in (0, 12)), "x6 : sur [0 ; 12], le maximum de V est V(4) = 1 024")
V.cle(Q["x6"], [len(reels(Vx - 1100, 0, 12)) > 0, crit == [4], len(r500) == 2, Vx.subs(x, 2) == Vx.subs(x, 6), Vx.subs(x, 12) == 0])
V.ok(1 < r500[0] < 2 and 8 < r500[1] < 9, "x6 : antécédents de 500 entre 1 et 2, puis entre 8 et 9 (correction)")
V.ok(all(abs(a - float(b)) < 1e-6 for a, b in zip(DN["V"]["z500"], r500)), "x6 : figure, les deux antécédents de 500")
V.ok(reels(24 - 2 * x - 16) == [4], "x7 : 24 − 2x = 16 donne x = 4")
V.saisies(Q["x7"], Vx.subs(x, 4))
V.ok([R(r) for r in Q["x7"]["refusees"]] == [8 * 16 ** 2, 4 * 16, 16 ** 2] and Vx.subs(x, 8) == 512,
     "x7 : refusées 2 048 (x = 8 avec 16²), 64 (carré oublié), 256 (hauteur oubliée) ; V(8) = 512")
V.ok(DN["patron"] == {"cote": 24, "x1": 3, "x7": 4} and 24 - 2 * DN["patron"]["x7"] == 16, "x1 / x7 : patron, fond de 16 cm pour x = 4")
V.cle(Q["x8"], [True, Vx.subs(x, 800) == 2, len(r972) == 2, False, len(r972) == 2 and 5 < r972[1] < 6])
V.ok(Vx.subs(x, 4) == 1024, "x8 : V(4) = 1 024, donc 1 024 est l'image de 4 (et non l'inverse)")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
