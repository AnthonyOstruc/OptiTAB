# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Puissances, racines et écriture scientifique » (3e, notion 234).

Tous les calculs refaits en valeurs exactes (puissances entières et négatives, règles des exposants,
préfixes, notation scientifique, racines carrées, encadrements et arrondis) ; réponses refusées expliquées ;
nombres dessinés dans les figures relus ; aucune figure d'énoncé ; données absentes du cours, des exercices
et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "cadreV", "accolV", "otGreen!35", "otGreen!85")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_229.txt", "exercices.txt", "fiche_149.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
x = sp.Symbol("x")


def d(t):
    """'1,6384' → Fraction exacte."""
    return Fr(t.replace(",", ".").replace(r"\,", "").replace(" ", ""))


def sci(v):
    """Écriture a × 10^n (1 ≤ a < 10) d'un rationnel positif, exacte."""
    n = 0
    while v >= 10:
        v, n = v / 10, n + 1
    while v < 1:
        v, n = v * 10, n - 1
    return v, n


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:3], P[3:4]], "quiz 1 : partie I ; quiz 2 : II-III ; quiz 3 : IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les quatre parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_229.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV"), P)) and len(P) == 4,
     "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(not any(q.get("figure") for q in V.QUESTIONS), "aucun schéma d'énoncé : il donnerait la réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")

V.titre("Données")
for mot in ("centrale", "panneau", r"168\,100", "3{,}24", "650", r"16\,384", r"10\,649\,600", "1{,}3 \\times 10^3", "160",
            r"2\,500", "$55$", r"\sqrt{55}", "feuille", "170", r"35\,000", r"0{,}000\,48", "46", "GW", "µs", "0{,}64",
            "-20", "59", "0{,}49", "{25}{36}", r"\sqrt{13}", "(-6)^2", "36 + 64", r"\sqrt{75}", "(-4)^3", "6^{-2}", "7^9",
            "4^{-1}", "(-3)^3", "-2^4", "8^0", "6^9", "2^{14}", "1{,}06496", "1{,}6384", "6{,}5", "1{,}8", "410",
            "7{,}42", "8{,}7", "7{,}7", "0{,}8$", "0{,}7$", "GWh", "7^{-1}", r"42 \times 10^6", "4{,}2",
            r"6 \times 10^{-3}", r"7 \times 10^9", r"1{,}7 \times 10^{-7}"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : une centrale solaire")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in (r"$168\,100$ m²", "$2^7$ rangées de $2^7$ panneaux", "$3{,}24$ m²", "$650$ W", "$1$ MW $= 10^6$ W", "$1$ GW $= 10^9$ W")),
     "contexte : terrain 168 100 m², 2^7 × 2^7 panneaux de 3,24 m² et 650 W, MW et GW")
N = 2 ** 7 * 2 ** 7
V.ok(N == 2 ** 14 == 16384 == 128 * 128 and 2 ** 7 + 2 ** 7 == 2 ** 8 == 256, "x1 : 2^7 × 2^7 = 2^14 = 16 384 ; 2^7 + 2^7 = 2^8 = 256")
V.cle(Q["x1"], [N == 2 ** 14, N == 2 ** 49, N == 4 ** 14, N == 2 ** 8])
V.ok(DN["x1"] == {"cases": 14, "groupes": (7, 7), "base": 2, "total": N} and r"16\,384" in FIG["x1_corrige"], "x1 : figure de 7 + 7 facteurs égaux à 2")
cote = math.isqrt(168100)
V.vf(Q["x2"], cote ** 2 == 168100 and cote == 410)
V.ok(DN["x2"] == {"aire": 168100, "cote": 410}, "x2 : figure carré 168 100 m², côté 410 m")
V.ok(d("1,8") ** 2 == d("3,24") and 18 ** 2 == 324, "x3 : 1,8² = 3,24 (18² = 324)")
V.saisies(Q["x3"], sp.Rational(18, 10), tol=Q["x3"]["tolerance"])
V.ok([d(r) for r in Q["x3"]["refusees"]] == [d("3,24") / 2, d("3,24") ** 2, d("0,18")] and d("0,18") ** 2 == d("0,0324"),
     "x3 : refusées 1,62 (moitié), 10,4976 (carré au lieu de racine), 0,18 (0,18² = 0,0324)")
V.ok(DN["x3"] == {"aire": "3.24", "cote": "1.8"}, "x3 : figure carré 3,24 m², côté 1,8 m")
P_W = N * 650
V.ok(P_W == 10649600 and r"16\,384 \times 650 = 10\,649\,600" in Q["x4"]["enonce"], "x4 : 16 384 × 650 = 10 649 600 W (énoncé)")
mw = Fr(P_W, 10 ** 6)
V.ok(mw == d("10,6496") and abs(mw - d("10,6")) < Fr(1, 20) and Fr(P_W, 10 ** 3) == d("10649,6"), "x4 : 10,6496 MW ≈ 10,6 ; ÷ 10^3 donne 10 649,6 (kW)")
V.cle(Q["x4"], [abs(mw - d(v)) < Fr(1, 20) for v in ("10,6", "10649,6", "1,1", "0,0106")])
V.ok(DN["x4"]["chiffres"] == str(P_W) and DN["x4"]["depart"] - DN["x4"]["arrivee"] == 6, "x4 : figure, virgule de 10 649 600 reculée de 6 rangs")
a1, n1 = sci(Fr(N))
a2, n2 = sci(Fr(650))
V.ok((a1, n1, a2, n2) == (d("1,6384"), 4, d("6,5"), 2) and a1 * a2 == d("10,6496") and sci(a1 * a2 * 10 ** (n1 + n2)) == (d("1,06496"), 7),
     "x5 : 1,6384 × 10^4 et 6,5 × 10^2 ; 1,6384 × 6,5 = 10,6496 ; résultat 1,06496 × 10^7")
e5 = Q["x5"]["etapes"]
V.ok("(1{,}6384 \\times 10^4) \\times (6{,}5 \\times 10^2)" in e5[0] and "10^{4 + 2}" in e5[1] and "10{,}6496 \\times 10^6" in e5[2]
     and "10^1 \\times 10^6" in e5[3] and "1{,}06496 \\times 10^7" in e5[4], "x5 : écritures → regroupement → produits → normalisation → résultat")
V.ok(DN["x5"] == {"a": ("1.6384", "6.5"), "n": (4, 2)}, "x5 : figure des deux facteurs")
E = P_W * 1300
V.ok(d("1,3") * 10 ** 3 == 1300 and E == d("1,384448") * 10 ** 10 and d("1,06496") * d("1,3") == d("1,384448"), "x6 : 1,06496 × 1,3 = 1,384 448 ; E = 1,384 448 × 10^10 Wh")
V.cle(Q["x6"], [d("1,06496") * d("1,3") * 10 ** (7 + 3) == E, round(E / Fr(10 ** 9)) == 14 and abs(E - 14 * 10 ** 9) < E / 50,
                abs(E - 14 * 10 ** 20) < E / 50, round(E / Fr(10 ** 9)) == 14, abs(Fr(E) / 10 ** 6 - 14) < 1])
V.ok(DN["x6"] == {"a": ("1.06496", "1.3"), "n": (7, 3)}, "x6 : figure des deux facteurs")
ep = 160 * Fr(1, 10 ** 6)
V.cle(Q["x7"], [ep == d("1,6") * Fr(1, 10 ** 4), ep == d("1,6") * Fr(1, 10 ** 8), ep * 1000 == d("0,16"), 2500 * ep == d("0,4"), 2500 * ep == 4])
V.ok(DN["x7"] == {"um": 160, "nb": 2500, "pile": "0.4"} and "$0{,}4$ m" in FIG["x7_corrige"], "x7 : figure pile de 2 500 cellules, 0,4 m")
racines = sp.solve(x ** 2 - 55, x)
V.cle(Q["x8"], [sp.sqrt(55) ** 2 == 55, 7 ** 2 < 55 < 8 ** 2, Fr(55, 2) ** 2 == 55, sorted(racines, key=float) == [-sp.sqrt(55), sp.sqrt(55)], False])
V.ok(round(math.sqrt(55), 2) == 7.42 and DN["x8"]["encadrement"] == (7, 8), "x8 : √55 ≈ 7,42, entre 7 et 8 (figure)")

# ====================================================================== quiz 1
V.titre("Quiz 1 : puissances d'un nombre")
V.cle(Q["a1"], [(-4) ** 3 == v for v in (-64, 64, -12, 12)])
V.ok((-4) * (-4) == 16 and 16 * (-4) == -64 and (-4) * 3 == -12, "a1 : 16, puis −64 ; erreur −4 × 3 = −12")
V.vf(Q["a2"], Fr(6) ** -2 == -36)
V.ok(Fr(6) ** -2 == Fr(1, 36) and round(1 / 36, 3) == 0.028, "a2 : 6^−2 = 1/36 ≈ 0,028")
B = sp.Integer(7) ** 9 * sp.Integer(7) ** -4 / sp.Integer(7) ** 6
V.ok(B == sp.Rational(1, 7) and 9 + (-4) - 6 == -1, "a3 : 7^9 × 7^−4 ÷ 7^6 = 7^−1")
V.saisies(Q["a3"], -1)
V.ok([int(r.replace("−", "-")) for r in Q["a3"]["refusees"]] == [9 + 4 - 6, 9 - 4 + 6, 9 * (-4) // 6], "a3 : refusées 7 (+4), 11 (+6), −6 (produit des exposants ÷ 6)")
vals = [Fr(4) ** -1, Fr(-3) ** 3, -Fr(2) ** 4, Fr(8) ** 0]
V.ok(vals == [Fr(1, 4), -27, -16, 1] and Fr(-2) ** 4 == 16, "a4 : 1/4, −27, −16, 1 ; (−2)^4 = 16 (erreur)")
V.ok(Q["a4"]["droite"] == [r"$\dfrac{1}{4}$", "$-27$", "$-16$", "$1$"] and DN["a4"]["valeurs"] == ("1/4", -27, -16, 1), "a4 : associations dans l'ordre (et figure)")
V.cle(Q["a5"], [6 ** 9 * 6 ** 4 == 6 ** 13, (6 ** 9) ** 4 == 6 ** 36, 6 ** 9 + 6 ** 4 == 6 ** 13, Fr(6 ** 9, 6 ** 4) == 6 ** 5, 6 ** 9 * 6 ** 4 == 36 ** 13])
V.ok(DN["a5"] == {"cases": 13, "groupes": (9, 4)}, "a5 : figure 9 + 4 facteurs égaux à 6")

# ====================================================================== quiz 2
V.titre("Quiz 2 : puissances de 10 et notation scientifique")
ep_or = 170 * Fr(1, 10 ** 9)
V.cle(Q["b1"], [ep_or == d("1,7") * Fr(10) ** k for k in (-7, -9, -11, 11)])
V.ok(sci(ep_or) == (d("1,7"), -7) and -7 < DN["b1"]["e"] < -6 and DN["b1"]["nm"] == 170, "b1 : 1,7 × 10^−7 m, entre 10^−7 et 10^−6 (figure)")
V.vf(Q["b2"], 1 <= d("0,35") < 10 and d("0,35") * 10 ** 5 == 35000)
V.ok(d("0,35") * 10 ** 5 == 35000 and sci(Fr(35000)) == (d("3,5"), 4), "b2 : égalité juste, mais 0,35 < 1 ; 35 000 = 3,5 × 10^4")
V.ok(DN["b2"]["chiffres"] == "35000" and DN["b2"]["depart"] - DN["b2"]["arrivee"] == 4, "b2 : figure, virgule reculée de 4 rangs")
prod = 6 * Fr(1, 10 ** 3) * 7 * 10 ** 9
V.ok(prod == 42 * 10 ** 6 and sci(prod) == (d("4,2"), 7), "b3 : 42 × 10^6 = 4,2 × 10^7")
V.saisies(Q["b3"], 7)
V.ok([int(r) for r in Q["b3"]["refusees"]] == [6, -3 * 9, 3 + 9], "b3 : refusées 6 (non normalisé), −27 (produit des exposants), 12 (signe oublié)")
V.ok(d("0,00048") == d("4,8") / 10 ** 4 and sci(d("0,00048")) == (d("4,8"), -4), "b4 : 0,000 48 = 4,8 × 10^−4")
e4 = Q["b4"]["etapes"]
V.ok("$4{,}8$" in e4[0] and "$4$ rangs" in e4[1] and "négatif" in e4[2] and "10^{-4}" in e4[3] and e4[4].startswith("Contrôle"),
     "b4 : virgule → nombre de rangs → signe → écriture → contrôle")
V.ok(DN["b4"]["chiffres"] == "000048" and DN["b4"]["arrivee"] - DN["b4"]["depart"] == 4
     and Fr(int(DN["b4"]["chiffres"]), 10 ** (len(DN["b4"]["chiffres"]) - 1)) == d("0,00048"), "b4 : figure, virgule avancée de 4 rangs")
pre = dict(DN["b5"]["prefixes"])
V.ok(pre == {"µ": -6, "m": -3, "unité": 0, "k": 3, "M": 6, "G": 9}, "b5 : figure des préfixes µ, m, k, M, G")
V.cle(Q["b5"], [3 * Fr(10) ** pre["G"] == 3 * 10 ** 9, Fr(10) ** -6 == d("0,00001"), Fr(10) ** 4 * Fr(10) ** -7 == Fr(10) ** -3,
                46 * Fr(10) ** pre["m"] == d("4,6") * Fr(10) ** -2, 2 * Fr(10) ** pre["µ"] == 2 * Fr(10) ** -3])

# ====================================================================== quiz 3
V.titre("Quiz 3 : racine carrée")
V.cle(Q["c1"], [d(v) ** 2 == d("0,64") for v in ("0,8", "0,08", "0,32", "8")])
V.ok(d("0,08") ** 2 == d("0,0064") and DN["c1"] == {"n": 10, "k": 8}, "c1 : 0,08² = 0,0064 ; figure 64 cases sur 100")
V.vf(Q["c2"], sp.solveset(x ** 2 + 20, x, sp.S.Reals) == sp.EmptySet)
V.ok(DN["c2"] == {"a": -20}, "c2 : figure, −20 hors des carrés")
r59 = math.sqrt(59)
V.ok(d("7,6") ** 2 == d("57,76") and d("7,7") ** 2 == d("59,29") and d("7,65") ** 2 == d("58,5225") < 59 < d("59,29") and round(r59, 1) == 7.7,
     "c3 : 7,6² = 57,76 ; 7,65² = 58,5225 < 59 < 59,29 = 7,7² ; √59 ≈ 7,68 → 7,7")
V.saisies(Q["c3"], sp.Rational(77, 10), tol=Q["c3"]["tolerance"])
V.ok([d(r) for r in Q["c3"]["refusees"]] == [d("7,6"), Fr(59, 2), 8], "c3 : refusées 7,6 (troncature), 29,5 (moitié de l'aire), 8")
V.ok(DN["c3"]["N"] == 59 and "$58{,}5225$" in FIG["c3_corrige"], "c3 : figure du zoom de 7,6 à 7,7")
V.ok([sp.sqrt(sp.Rational(49, 100)), sp.sqrt(sp.Rational(25, 36)), sp.sqrt(13) ** 2, sp.sqrt((-6) ** 2)] == [sp.Rational(7, 10), sp.Rational(5, 6), 13, 6],
     "c4 : √0,49 = 0,7 ; √(25/36) = 5/6 ; (√13)² = 13 ; √((−6)²) = 6")
V.ok(Q["c4"]["droite"] == ["$0{,}7$", r"$\dfrac{5}{6}$", "$13$", "$6$"] and DN["c4"]["valeurs"] == ("0.7", "5/6", 13, 6), "c4 : associations dans l'ordre (et figure)")
r75 = sp.sqrt(75)
V.cle(Q["c5"], [sp.sqrt(36 + 64) == 10, sp.sqrt(36 + 64) == 6 + 8, 8 < r75 < 9, round(float(r75), 1) == 8.7, (sp.sqrt(-75)).is_real is True])
V.ok(d("8,65") ** 2 == d("74,8225") and d("8,65") ** 2 < 75 < d("8,7") ** 2 == d("75,69"), "c5 : 8,65² = 74,8225 < 75 < 75,69 = 8,7²")
V.ok(DN["c5"]["triangle"] == (6, 8, 10) and 6 ** 2 + 8 ** 2 == 10 ** 2, "c5 : figure triangle rectangle 6, 8, 10 (Pythagore)")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")
    V.ok(not re.search(r"(choix|réponse|proposition) (n° ?)?[1-5A-E]\b|\b(première|deuxième|troisième|quatrième|cinquième) (réponse|proposition|affirmation)",
                       q["explication"]), f"{q['id']} : aucun choix cité par son rang")

V.fin()
