# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Proportionnalité et pourcentages » (4e, notion 257).

Tous les calculs refaits en nombres exacts (fractions) : coefficients, quatrièmes proportionnelles, pourcentages,
coefficients multiplicateurs, échelles, vitesses et durées ; chaque choix relu et comparé à la bonne valeur ;
réponses refusées et leurres expliqués ; tableaux et graphiques dessinés relus ; figures d'énoncé sans vert ;
données absentes du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("noteV",)  # notes vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_252.txt", "exercices.txt", "fiche_172.txt"))
DN = MF.DONNEES


def num(t):
    r"""« $367{,}20$ € », « $2\,800$ m² », « Environ $4{,}89$ € » → Fraction (premier nombre écrit)."""
    m = re.search(r"-?\d[\d\\, {}]*", t.replace("$", ""))
    return F(m.group(0).replace(r"\,", "").replace(" ", "").replace("{,}", ".").replace(",", ".").rstrip("."))


def minutes(t):
    """« $1$ h $3$ min », « $57$ min », « $2$ h $30$ min » → nombre de minutes."""
    t = t.replace("$", "")
    h = re.search(r"(\d+) h", t)
    m = re.search(r"(\d+) min", t)
    return (int(h.group(1)) * 60 if h else 0) + (int(m.group(1)) if m else 0)


def sym(x):
    return sp.Rational(x.numerator, x.denominator)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[3], P[3], P[4], P[4]],
     "épreuve : parties I, II, III, III, IV, IV, V, V (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_252.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5, "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([q["id"] for q in V.QUESTIONS if q.get("figure")] == ["a2"] and EXO.get("contexte_figure") == "x_contexte"
     and all("otGreen" not in FIG[n] for n in ("a2", "x_contexte")), "figures d'énoncé (a2, contexte) sans vert ni réponse")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 3, "les trois questions à cocher ont des grilles différentes")

V.titre("Données")
for mot in ("parc animalier", "$102$", "$170$", "$255$", "$459$", r"367{,}20", r"300\,000", "$21$ cm", r"2\,000", "girafe", "$54$ min",
            "$63$ km", "taxi", r"9{,}80", "stylos", "farine", "$56$", "$220$", "$35$ €", r"39{,}90", "$14\\ \\%", "cinéma", "$3\\ \\%",
            "$91$ €", "$35\\ \\%", r"\dfrac{1}{40}", "$4{,}6$ cm", "$35$ m", "$240$ km/h", "$2$ h $45$ min", "$42$ km", "$80$ km/h",
            "$1$ h $24$ min"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la sortie au parc animalier")
PRIX = DN["contexte"]
coef = {F(p, n) for n, p in PRIX}
V.ok(PRIX == [(12, 102), (20, 170), (30, 255)] and coef == {F(17, 2)}, "contexte : 102/12 = 170/20 = 255/30 = 8,5")
V.ok("20\\ \\%" in EXO["contexte"] and "50$ élèves" in EXO["contexte"] and r"\dfrac{1}{300\,000}" in EXO["contexte"] and "$21$ cm" in EXO["contexte"],
     "contexte : réduction de 20 % au-delà de 50 élèves, carte au 1/300 000, 21 cm")
V.cle(Q["x1"], [num(c) == F(17, 2) and "prix d'un billet" in c for c in Q["x1"]["choix"]])
V.ok(abs(12 / 102 - 0.12) < .005 and 102 - 12 == 90, "x1 : leurres 0,12 (quotient inversé) et 90 (écart)")
p54 = 54 * F(17, 2)
V.saisies(Q["x2"], sym(p54))
V.ok(p54 == 459 and 255 + 170 + 4 * F(17, 2) == 459 and 102 + (54 - 12) == 144 and abs(54 / 8.5 - 6.35) < .005,
     "x2 : 459 € ; contrôle 255 + 170 + 34 ; refusés 144 (écart ajouté), 6,35 (division)")
red = p54 * F(4, 5)
V.cle(Q["x3"], [num(c) == red for c in Q["x3"]["choix"]])
V.ok(red == F(1836, 5) and [num(c) for c in Q["x3"]["choix"][1:]] == [p54 - 20, p54 / 5, p54 * F(6, 5)], "x3 : 367,20 € ; leurres 439 (−20 €), 91,80 (réduction), 550,80 (×1,2)")
V.vf(Q["x4"], red * F(6, 5) == p54)
V.ok(red * F(6, 5) == F(44064, 100) and red / F(4, 5) == p54, "x4 : 367,20 × 1,2 = 440,64 ; 367,20 ÷ 0,8 = 459")
km = F(DN["x5"]["carte"] * DN["x5"]["echelle"], 100000)
V.saisies(Q["x5"], sym(km))
V.ok(km == 63 and DN["x5"]["km"] == 63 and [num(r) for r in Q["x5"]["refusees"]] == [630, F(63, 10), 6300000], "x5 : 63 km ; refusés 630, 6,3, 6 300 000 (conversions)")
lo, la = (F(c).limit_denominator() * DN["x6"]["echelle"] / 100 for c in DN["x6"]["plan"])
aire = lo * la
V.cle(Q["x6"], [num(c) == aire for c in Q["x6"]["choix"]])
V.ok((lo, la) == (70, 40) and DN["x6"]["reel_m"] == (70, 40) and aire == 2800 == DN["x6"]["aire"]
     and [num(c) for c in Q["x6"]["choix"][1:]] == [F(35, 10) * 2 * 2000 / 10000, F(35, 10) * 2 * 2000, 2 * (lo + la)],
     "x6 : 70 m sur 40 m, 2 800 m² ; leurres 1,4 m² et 14 000 (aire du plan × 2 000), 220 (périmètre)")
v = F(63) / F(54, 60)
V.saisies(Q["x7"], sym(v))
V.ok(v == 70 and abs(63 / .54 - 116.7) < .05 and abs(63 / 54 - 1.17) < .005, "x7 : 70 km/h ; refusés 116,7 / 117 (54 min = 0,54 h), 1,17 (km/min)")
t = F(63, 60) * 60
V.cle(Q["x8"], [minutes(c) == t for c in Q["x8"]["choix"]])
V.ok(t == 63 and [minutes(c) for c in Q["x8"]["choix"][1:]] == [65, 57, 90] and round(60 / 63 * 60) == 57,
     "x8 : 1,05 h = 1 h 3 min ; leurres 1 h 5 min (1,05 lu), 57 min (60/63 h), 1 h 30 min")

# ====================================================================== quiz 1
V.titre("Quiz 1 : reconnaître et calculer")


def colonnes(c):
    return [(num(a), num(b)) for a, b in re.findall(r"\$([\d{},]+) \\to ([\d{},]+)\$", c)]


tab = [colonnes(c) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [len({b / a for a, b in t}) == 1 for t in tab])
V.ok(all(len(t) == 3 and [a for a, _ in t] == [4, 10, 14] for t in tab) and [(tuple(b for _, b in t), len({b / a for a, b in t}) == 1) for t in tab]
     == [((6, 15, 21), True), ((8, 20, 30), False), ((7, 13, 17), False), ((2, 5, 8), False)] and
     [((tuple(x), ok)) for x, ok in DN["a1"]] == [((6, 15, 21), True), ((8, 20, 30), False), ((7, 13, 17), False), ((2, 5, 8), False)],
     "a1 : tableau des quotients relu (seul 6 ; 15 ; 21 a des quotients égaux, 1,5)")
tx = DN["a2"]
V.vf(Q["a2"], tx["fixe"] == 0)
V.ok(all(y == tx["fixe"] + tx["par_km"] * x for x, y in tx["points"]) and F(7, 2) != F(13, 6) and "{1.5*x+4}" in FIG["a2"],
     "a2 : 4 € + 1,50 €/km ; 7/2 ≠ 13/6 ; droite tracée 1,5x + 4")
p12 = F(98, 10) / 7 * 12
V.saisies(Q["a3"], sym(p12))
V.ok(p12 == F(168, 10) and F(98, 10) + 5 == num(Q["a3"]["refusees"][0]), "a3 : 16,80 € ; refusé 14,80 (+5 €)")
farine = F(250 * 15, 6)
V.ok(farine == 625 and 15 * 250 == 3750 and "625" in Q["a4"]["etapes"][3] and "3\\,750" in Q["a4"]["etapes"][3]
     and Q["a4"]["etapes"][0].startswith("La masse de farine est proportionnelle"), "a4 : 625 g ; ordre justifier, quotients, produits en croix, diviser")
k5 = F(14, 5)
V.ok(k5 == F(56, 20) and all(F(b).limit_denominator() == k5 * a for a, b in DN["a5"]), "a5 : coefficient 2,8 ; tableau de la figure relu")
corr = [(int(a), num(b)) for a, b in (re.match(r"\$(\d+)\$ correspond à \$([\d{},]+)\$", c).groups() for c in Q["a5"]["choix"] if "correspond" in c)]
V.cle(Q["a5"], [corr[0][1] == k5 * corr[0][0], num(Q["a5"]["choix"][1]) == k5, corr[1][1] == k5 * corr[1][0], corr[2][1] == k5 * corr[2][0],
                corr[3][1] == k5 * corr[3][0]])
V.ok([c for c, _ in corr] == [25, 7, 10, 100] and corr[1][1] == 14 + 2 and corr[3][1] == 14 * 56, "a5 : leurres 16 (+2) et 784 (produit de colonnes)")

# ====================================================================== quiz 2
V.titre("Quiz 2 : pourcentages")
b1 = F(45, 100) * 220
V.cle(Q["b1"], [num(c) == b1 for c in Q["b1"]["choix"]])
V.ok(b1 == 99 and [num(c) for c in Q["b1"]["choix"][1:]] == [175, F(489, 100), F(99, 10)] and abs(220 / 45 - 4.89) < .005,
     "b1 : 99 € ; leurres 175 (220 − 45), 4,89 (220 ÷ 45), 9,90")
V.vf(Q["b2"], 35 * F(114, 100) == F(399, 10))
V.saisies(Q["b3"], sym(F(72, 240) * 100))
V.ok(F(72, 240) * 100 == 30 and abs(240 / 72 - 3.33) < .005, "b3 : 30 % ; refusés 0,3 (oubli du × 100), 3,33 (quotient inversé)")
for g, d in zip(Q["b4"]["gauche"], Q["b4"]["droite"]):
    tt = int(re.search(r"\$(\d+)\\ \\%\$", g).group(1))
    att = 1 + F(tt, 100) if "hausse" in g else 1 - F(tt, 100)
    V.ok(num(d) == att, f"b4 : {g} → {d}")
V.ok([(s, t, num(c)) for s, t, c in DN["b4"]] == [("+", 3, F(103, 100)), ("-", 3, F(97, 100)), ("+", 70, F(17, 10)), ("-", 70, F(3, 10))],
     "b4 : tableau de la figure relu")
ini = F(91) / (1 - F(35, 100))
V.cle(Q["b5"], [1 - F(35, 100) == F(65, 100), num(Q["b5"]["choix"][1]) == ini, num(Q["b5"]["choix"][2]) == ini,
                num(Q["b5"]["choix"][3]) == ini - 91, 91 * F(135, 100) == ini])
V.ok(ini == 140 and 91 * F(135, 100) == F(12285, 100), "b5 : prix initial 140 €, réduction 49 € ; 91 × 1,35 = 122,85 € (faux)")

# ====================================================================== quiz 3
V.titre("Quiz 3 : échelles et vitesse")
c1 = F(46, 10) * 40 / 100
V.cle(Q["c1"], [num(c) == c1 for c in Q["c1"]["choix"]])
V.ok(c1 == F(184, 100) and [num(c) for c in Q["c1"]["choix"][1:]] == [c1 * 10, F(46, 10), c1 * 100], "c1 : 1,84 m ; leurres 18,4, 4,6, 184 m")
V.vf(Q["c2"], F(7, 3500) == F(1, 500))
d3 = 240 * F(275, 100)
V.saisies(Q["c3"], sym(d3))
V.ok(d3 == 660 and 240 * F(245, 100) == 588, "c3 : 660 km ; refusé 588 (2 h 45 min lu 2,45 h)")
V.ok(F(42) / F(3, 2) == 28 and "28" in Q["c4"]["etapes"][3] and "0{,}5" in Q["c4"]["etapes"][0] and "1{,}5" in Q["c4"]["etapes"][1],
     "c4 : 42 ÷ 1,5 = 28 km/h ; étapes : minutes, heures décimales, formule, conclusion")


def c5(c):
    kms = [int(x) for x in re.findall(r"\$(\d+(?:\{,\}\d+)?)\$ km", c.replace("{,}", "."))] if "{,}" not in c else [float(re.search(r"\$([\d{},]+)\$ km", c).group(1).replace("{,}", "."))]
    mn = minutes(re.sub(r"\$[\d{},]+\$ km", "", c))
    return kms[0], mn


V.cle(Q["c5"], [F(c5(c)[0]).limit_denominator() == F(80 * c5(c)[1], 60) for c in Q["c5"]["choix"]])
V.ok([c5(c) for c in Q["c5"]["choix"]] == [(60, 45), (99.2, 84), (200, 150), (200, 170), (112, 84)] and 80 * 1.24 == 99.2,
     "c5 : 60 km en 45 min, 112 km en 1 h 24 min, 200 km en 2 h 30 ; leurres 99,2 (1,24 h), 2 h 50 (2,5 h lu)")
V.ok([(d, h, k) for d, h, k in DN["c5"]] == [("45 min", 0.75, 60), ("1 h 24 min", 1.4, 112), ("2 h 30 min", 2.5, 200)]
     and all(abs(80 * h - k) < 1e-9 for _, h, k in DN["c5"]), "c5 : tableau de la figure relu")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
