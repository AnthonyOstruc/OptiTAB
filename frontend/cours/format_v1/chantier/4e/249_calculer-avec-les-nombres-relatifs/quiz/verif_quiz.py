# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer avec les nombres relatifs » (4e, notion 249).

Tous les calculs refaits en nombres exacts (sommes, produits, quotients, priorités évaluées par Python, problèmes) ;
réponses refusées expliquées ; leurres des QCM tous faux et expliqués ; nombres dessinés dans les figures relus
(bonds, facteurs, niveaux) ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "deplV", "accolV")  # verts (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_244.txt", "exercices.txt", "fiche_164.txt"))
DN = MF.DONNEES


def nb(t):
    """'-3,5' ou '-7/2' → Fraction."""
    return Fr(t.replace(",", ".").replace("−", "-").lstrip("+"))


def ev(expr):
    """Évalue une expression écrite comme au collège (: pour la division, crochets), en nombres exacts."""
    e = expr.replace("−", "-").replace("×", "*").replace(":", "/").replace("[", "(").replace("]", ")").replace(",", ".")
    return sp.nsimplify(sp.sympify(e, rational=True))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[3], P[3], P[4], P[4]], "épreuve : parties I, II, III, III, IV, IV, V, V")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_244.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(all(not q.get("figure") for q in V.QUESTIONS), "aucune figure d'énoncé (le contexte de l'épreuve a la sienne)")

V.titre("Données")
for mot in ("(-13) + 8", r"(-5) \times (-9)", r"(-12) + (-3)", r"(-3) \times (-8)", r"(-4) \times 6", r"0{,}4 \times (-15)",
            "(-0{,}25)", r"(-0{,}25) \times (-40)", r"7 \times (-20)", r"2\,100", "(-56) : 8", "{-48}{-6}", "26 : (-4)", "6{,}5", "{-36}{-4}",
            "{36}{-4}", "{0}{-4}", "{-4}{0}", "12{,}5", r"8 - 3 \times (-5)", "-42 : 7", "(-4 + 1)", "2{,}75", "congélateur",
            "ascenseur", "réservoir", "barrage", "vanne", "0{,}5$ cm", "3{,}5", "3{,}8", "(-7) + (-9)", "-1 + 3", "-19}{5}"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le réservoir du barrage")
n0, var = 18, (-7, -9, 4, -12, 5)
V.ok(MF.X["n0"] == n0 and tuple(MF.X["variations"]) == var, "figure du contexte : 18 cm et variations −7, −9, +4, −12, +5")
ctx_fig = FIG["x_contexte"]
V.ok(all(f"${'+' if v > 0 else ''}{v}$" in ctx_fig for v in var) and "$18$" in ctx_fig, "contexte : tableau des cinq variations et niveau de départ")
soirs = []
n = n0
for v in var:
    n += v
    soirs.append(n)
V.ok(soirs == [11, 2, 6, -6, -1] and MF.soirs() == soirs, "niveaux du soir : 11, 2, 6, −6, −1")
V.cle(Q["x1"], [c == f"${n0 + var[0] + var[1]}$ cm" for c in Q["x1"]["choix"]])
V.ok(n0 - var[0] - var[1] == 34 and var[0] + var[1] == -16 and -(n0 + var[0] + var[1]) == -2, "x1 : leurres 34 (signes), −16 (variation seule), −2")
V.ok(DN["x1"]["niveaux"] == (18, 11, 2), "x1 : jauge 18 → 11 → 2")
V.vf(Q["x2"], 24 * Fr(-1, 2) == var[3])
V.ok(ev("3*(-4)") == -12, "contrôle de l'évaluateur")
V.saisies(Q["x3"], sp.Rational(-9, 6))
V.ok(Fr(var[1], 6) == Fr(-3, 2) and [nb(r) for r in Q["x3"]["refusees"]] == [Fr(3, 2), Fr(var[1] * 6), Fr(var[1] - 6)],
     "x3 : (−9) : 6 = −1,5 ; refusés 1,5 (signe), −54 (produit), −15 (−9 − 6)")
V.ok(DN["x3"] == {"bonds": 6, "pas": -1.5} and 6 * -1.5 == var[1], "x3 : figure 6 bonds de −1,5")
q4 = Fr(-28) / Fr(-7, 2)
V.cle(Q["x4"], [c == f"${q4}$ jours" for c in Q["x4"]["choix"]])
V.ok(q4 == 8 and 28 * Fr(7, 2) == 98 and 28 - Fr(7, 2) == Fr(49, 2), "x4 : 8 jours ; leurres 98 (produit), 24,5 (différence), −8 (signe)")
V.ok(DN["x4"] == {"bonds": 8, "pas": -3.5}, "x4 : figure 8 bonds de −3,5")
N = ev("-1 + 3*(-4) + 2*5")
V.ok(N == -3 and soirs[-1] == -1, "x5 : N = −1 + 3 × (−4) + 2 × 5 = −3 ; départ = niveau de vendredi soir")
V.cle(Q["x5"], [c == f"${N}$ cm" for c in Q["x5"]["choix"]])
V.ok(ev("(-1 + 3)*(-4) + 2*5") == 2 and ev("((-1 + 3)*(-4) + 2)*5") == -30 and ev("-1 + 12 + 10") == 21,
     "x5 : leurres 2 (parenthèse), −30 (gauche à droite), 21 (signe)")
M = Fr(sum(var), 5)
V.ok(sum(var) == -19 and M == Fr(-19, 5) == Fr("-3.8") and -sum(abs(v) for v in var) == -37, "x6 : numérateur −19 ; M = −3,8 ; leurre −37")
V.cle(Q["x6"], [True, sum(var) == -37, M == Fr("-3.8"), M > 0, M == Fr("-3.8")])
releves = [n0] + soirs
ecart = max(releves) - min(releves)
V.ok(max(releves) == 18 and min(releves) == -6 and ecart == 24, "x7 : plus haut 18, plus bas −6, écart 24")
V.saisies(Q["x7"], sp.Integer(ecart))
V.ok([nb(r) for r in Q["x7"]["refusees"]] == [max(releves) + min(releves), -ecart, max(soirs) - min(soirs)],
     "x7 : refusés 12 (somme), −24 (signe), 17 (soirs seulement)")
V.ok(DN["x7"]["niveaux"] == releves, "x7 : figure des six niveaux relevés")
v8 = 10 - soirs[-1]
V.cle(Q["x8"], [c == f"$+{v8}$ cm" for c in Q["x8"]["choix"]])
V.ok(v8 == 11 and soirs[-1] + v8 == 10 and 10 + soirs[-1] == 9, "x8 : 10 − (−1) = 11 ; leurre 9 = 10 + (−1)")

# ====================================================================== quiz 1
V.titre("Quiz 1 : additionner, soustraire, multiplier")
V.cle(Q["a1"], [c == "$" + str(-13 + 8) + "$" for c in Q["a1"]["choix"]])
V.ok(-13 + 8 == -5 and 13 + 8 == 21 and DN["a1"] == {"depart": -13, "pas": 8, "arrivee": -5}, "a1 : −5 ; figure −13 → −5 (bond +8)")
V.vf(Q["a2"], (-5) * (-9) < 0)
V.ok((-5) * (-9) == 45 and (-5) + (-9) == -14, "a2 : produit 45, somme −14")
B = ev("-7 - (-12) + (-3)")
V.saisies(Q["a3"], B)
V.ok(B == 2 and [nb(r) for r in Q["a3"]["refusees"]] == [ev("-7 - 12 - 3"), ev("-7 + 12 + 3"), -B], "a3 : refusés −22, 8, −2")
V.ok(DN["a3"] == {"depart": -7, "bonds": (12, -3), "etapes": (5, 2)}, "a3 : figure −7 → 5 → 2")
prods = [Fr(str(a)) * Fr(str(b)) for (a, b), _ in MF.A4]
V.ok(prods == [24, -24, -6, 10], "a4 : 24, −24, −6, 10")
V.ok([t for _, t in MF.A4] == Q["a4"]["gauche"] and Q["a4"]["droite"] == [f"${p}$" for p in prods], "a4 : produits et valeurs associés dans l'ordre (figure = énoncé)")
fac = DN["a5"]["facteurs"]
Pv = 1
for x in fac:
    Pv *= x
V.ok(fac == [-5, 7, -20, -1, 3] and Pv == -2100 and DN["a5"]["negatifs"] == 3 and (-5) * (-20) == 100 and 7 * 3 == 21, "a5 : P = −2 100, 3 facteurs négatifs")
V.ok(r"(-5) \times 7 \times (-20) \times (-1) \times 3" in Q["a5"]["enonce"], "a5 : énoncé = facteurs de la figure")
V.cle(Q["a5"], [sum(x < 0 for x in fac) == 3 and Pv < 0, Pv > 0, (-5) * (-20) == 100, Pv == 2100, 0 * (-5) * (-20) * (-1) * 3 == 0])

# ====================================================================== quiz 2
V.titre("Quiz 2 : diviser")
V.cle(Q["b1"], [c == f"${Fr(-56, 8)}$" for c in Q["b1"]["choix"]])
V.ok(-56 + 8 == -48 and -56 - 8 == -64, "b1 : leurres −48 (somme), −64 (différence)")
V.vf(Q["b2"], Fr(-48, -6) == Fr(48, 6) == 8)
r3 = Fr(26) / Fr(-4)
V.saisies(Q["b3"], sp.Rational(-13, 2))
V.ok(r3 == Fr(-13, 2) and [nb(r) for r in Q["b3"]["refusees"]] == [-r3, Fr(26 + (-4)), Fr(26 * (-4))], "b3 : −6,5 ; refusés 6,5, 22, −104")
vals = []
for a, b in MF.B4:
    vals.append(None if b == 0 else Fr(a, b))
V.ok(vals == [9, -9, 0, None], "b4 : 9, −9, 0, division par zéro")
V.ok(Q["b4"]["droite"] == ["$9$", "$-9$", "$0$", "n'existe pas"] and all(f"{{{a}}}{{{b}}}" in g for (a, b), g in zip(MF.B4, Q["b4"]["gauche"])),
     "b4 : associations dans l'ordre")
V.ok("$-0$" not in FIG["b4_corrige"] and "$-0 " not in FIG["b4_corrige"], "b4 : pas de « −0 » dans la figure")
p5 = Fr(-25, 2) * Fr(-8)
V.ok(p5 == 100, "b5 : (−12,5) × (−8) = 100")
V.cle(Q["b5"], [Fr(100) / -8 == Fr(-25, 2), Fr(100) / Fr(-25, 2) == 8, Fr(-100) / -8 == Fr(25, 2), Fr(-100) / 8 == Fr(25, 2),
                Fr(100) / Fr(-25, 2) == Fr(-100) / Fr(25, 2)])

# ====================================================================== quiz 3
V.titre("Quiz 3 : priorités et problèmes")
c1 = ev("8 - 3*(-5)")
V.cle(Q["c1"], [c == f"${c1}$" for c in Q["c1"]["choix"]])
V.ok(c1 == 23 and ev("(8 - 3)*(-5)") == -25 and ev("8 - 15") == -7, "c1 : 23 ; leurres −25 (gauche à droite), −7 (signe)")
c2 = ev("-42/7*(-3)")
V.vf(Q["c2"], c2 == 2)
V.ok(c2 == 18 and ev("-42/(7*(-3))") == 2, "c2 : 18 de gauche à droite ; 2 avec une parenthèse inventée")
e3 = Q["c3"]["etapes"]
vals3 = [ev(t.split("=")[1].replace("$", "").replace(r"\left", "").replace(r"\right", "").replace(r"\times", "*")) for t in e3]
V.ok(ev("-2*(7 - 3*(-4 + 1))") == -32 and vals3 == [-32, -32, -32, -32], "c3 : chaque étape vaut −32")
V.ok([len(t) for t in e3] == sorted([len(t) for t in e3], reverse=True), "c3 : étapes de plus en plus courtes (ordre du calcul)")
t1 = Fr(4) + 8 * Fr(-11, 4)
V.saisies(Q["c4"], sp.Integer(t1))
V.ok(t1 == -18 and [nb(r) for r in Q["c4"]["refusees"]] == [4 + 22, Fr(-22), -t1] and DN["c4"] == {"t0": 4, "t1": -18}, "c4 : −18 °C ; refusés 26, −22, 18")
V.ok(MF.C4 == {"t0": 4, "pente": -2.75, "heures": 8}, "c4 : données de la figure = énoncé")
niv = DN["c5"]["niveaux"]
V.ok(niv == [2, -3, 6, -1] and sum(MF.C5["trajets"]) == -3 and max(niv) - min(niv) == 9, "c5 : 2 → −3 → 6 → −1 ; variation −3 ; écart 9")
V.cle(Q["c5"], [niv[1] == -3, niv[-1] == 1, sum(MF.C5["trajets"]) == -3, max(niv) - min(niv) == 3, niv[-1] == -1])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
