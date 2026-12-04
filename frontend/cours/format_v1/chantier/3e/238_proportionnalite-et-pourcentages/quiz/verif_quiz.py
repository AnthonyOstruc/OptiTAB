# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Proportionnalité et pourcentages » (3e, notion 238).

Tous les calculs refaits en fractions exactes (sympy.Rational) : coefficients de proportionnalité, quatrièmes
proportionnelles, ratios, échelles et conversions, pourcentages, coefficients multiplicateurs, valeurs de départ,
taux d'évolution, évolutions successives, points de pourcentage ; chaque choix converti en nombre et testé ;
réponses refusées expliquées ; nombres des figures relus ; une seule figure d'énoncé (a2), sans vert ; données
absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "valeurV", "flV")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_233.txt", "exercices.txt", "fiche_153.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    """Nombre exact : 2.8 → 14/5 (passé par sa chaîne décimale)."""
    return sp.Rational(str(v))


def num(s):
    r"""Choix « $2{,}80$ € », « $+18\ \%$ » → nombre exact."""
    t = s.replace("$", "").replace("{,}", ".").replace(r"\,", "").replace(r"\ \%", "").replace("€", "").replace("L", "").strip()
    return sp.Rational(t.replace("+", "").replace(" ", ""))


def pc(t):
    return R(t) / 100


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:3], P[3:4], P[4:5]], "quiz 1 : parties I-III ; quiz 2 : IV ; quiz 3 : V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_233.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == {"a2"}, "une seule figure d'énoncé : le graphique à lire (a2)")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in q["theme"].lower() for q in V.QUESTIONS), "aucun thème « brevet » dans le quiz")

V.titre("Données")
for mot in ("coopérative", "cocktail", "cassis", "verger", r"2\,616", r"2\,400", "208", "325", "0{,}64", "6{,}80", "25{,}50", "kayak",
            "stylo", "8{,}70", r"25\,000", r"1\,000\,000", r"\dfrac{1}{20}", "Lina", "91", "360", "0{,}94", "chorale", "588", "1{,}12",
            "0{,}55", "1{,}4$", "0{,}95", "0{,}82", "69{,}30", "29{,}50", "musée", r"2\,816", "$88$", "1{,}05", r"0{,}75 \times 1{,}25",
            "taux de réussite", "2{,}94", "1{,}82"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la coopérative de jus de pomme")
ctx = EXO["contexte"]
V.ok("$50$ kg" in ctx and "$32$ L" in ctx and "$2{,}80$ €" in ctx and r"\dfrac{1}{2\,000}" in ctx and r"$2\,400$ L" in ctx and r"$2\,616$ L" in ctx,
     "contexte : 50 kg → 32 L, 2,80 €, échelle 1/2 000, 2 400 L → 2 616 L")
k = R(32) / 50
V.ok(k == R("0.64") and R(32) / R(50) > R("0.6") and R(32) / R(50) < R("0.75"), "rendement réaliste : 0,64 L de jus par kg de pommes")
V.cle(Q["x1"], [num(ch) == k for ch in Q["x1"]["choix"]])
V.ok([num(ch) for ch in Q["x1"]["choix"][1:]] == [R(50) / 32, 50 - 32, 50 + 32], "x1 : distracteurs 50/32 (sens inverse), 50 − 32, 50 + 32")
V.ok(all(R(v) == R(m) * k for m, v in zip(DN["x1"]["masses"], DN["x1"]["volumes"])), "x1 : figure, tableau 50 → 32 et 100 → 64")
V.vf(Q["x2"], 125 * k == 80)
V.ok(all(R(v) == R(m) * k for m, v in zip(DN["x2"]["masses"], DN["x2"]["volumes"])) and R(125) / 50 == R("2.5"), "x2 : figure, 125 = 2,5 × 50")
V.saisies(Q["x3"], 325)
V.ok([num(r.replace(",", "{,}")) for r in Q["x3"]["refusees"]] == [208 * k, 208 + 18, 208 - 32] and R(208) / k == 325 and R(208 * 50) / 32 == 325,
     "x3 : 208 ÷ 0,64 = 325 ; refusées 133,12 (× au lieu de ÷), 226 et 176 (différences)")
V.ok(all(R(v) == R(m) * k for m, v in zip(DN["x3"]["masses"], DN["x3"]["volumes"])), "x3 : figure")
V.cle(Q["x4"], [num(ch) == R(54) * 5 / 6 for ch in Q["x4"]["choix"]])
V.ok([num(ch) for ch in Q["x4"]["choix"][1:]] == [R(54) / 6, R(54) / 5, R(54) * 5] and DN["x4"]["part"] * 6 == 54,
     "x4 : 6 parts de 9 L ; distracteurs 9 (le cassis), 10,8 (÷ 5), 270 (× 5)")
e5 = Q["x5"]["etapes"]
V.ok(R("6.5") * 2000 == 13000 and R(13000) / 100 == 130 and r"2\,000" in e5[0] and r"13\,000" in e5[2] and "130" in e5[3],
     "x5 : 6,5 × 2 000 = 13 000 cm = 130 m, étapes dans l'ordre")
V.ok(DN["x5"]["plan"] * DN["x5"]["echelle"] == DN["x5"]["reel_cm"] == 100 * DN["x5"]["reel_m"], "x5 : figure")
p = R("2.8")
V.cle(Q["x6"], [p * (1 - pc(35)) == R("1.82"), 1 - pc(35) == R("0.65"), p * (1 + pc(10)) == R("2.90"),
                R("2.94") / (1 + pc(5)) == p, R(9) / 60 == pc(9)])
V.ok(p * R("1.1") == R("3.08") and R(9) / 60 == pc(15), "x6 : +10 % donne 3,08 € ; 9 sur 60 = 15 %")
V.ok(all(p * R(c) == R(v) for c, v in DN["x6"]["lignes"]), "x6 : figure, tableau des calculs")
V.saisies(Q["x7"], 9)
t7 = (R(2616) - 2400) / 2400
V.ok(t7 == pc(9) and [num(r.replace(",", "{,}")) for r in Q["x7"]["refusees"]] == [216, R(str(round(float(R(216) / 2616 * 100), 2))), 109],
     "x7 : t = 216/2 400 = 9 % ; refusées 216 (l'écart), 8,26 (÷ valeur d'arrivée), 109 (coefficient)")
V.ok(DN["x7"]["arrivee"] - DN["x7"]["depart"] == DN["x7"]["ecart"] == 216, "x7 : figure, barres 2 400 et 2 616")
g = (1 + pc(10)) * (1 - pc(10))
V.cle(Q["x8"], [g == R("0.99"), 2616 * g == 2616, 2616 * g == R("2589.84"), g == 1 - pc(1), (R(22) - 20) / 20 == pc(2)])
V.ok(2616 * R("1.1") == R("2877.6") and [R(v) for v in DN["x8"]["valeurs"]] == [2616, R("2877.6"), R("2589.84")] and (R(22) - 20) / 20 == pc(10),
     "x8 : figure 2 616 → 2 877,6 → 2 589,84 ; 20 % → 22 % = +2 points = +10 %")

# ====================================================================== quiz 1
V.titre("Quiz 1 : proportionnalité, ratios et échelles")
voy, prix = (4, 10, 15), (R("6.8"), R(17), R("25.5"))
quot = {pz / n for n, pz in zip(voy, prix)}
prop = len(quot) == 1
V.cle(Q["a1"], [prop and quot == {R("1.7")}, False, not prop, not prop])
V.ok(R(17) - R("6.8") == R("10.2") and R("25.5") - 17 == R("8.5") and DN["a1"]["voyages"] == voy, "a1 : écarts 10,20 € (6 voyages) et 8,50 € (5 voyages) ; figure")
V.vf(Q["a2"], DN["a2"]["fixe"] == 0)
V.ok(R(DN["a2"]["fixe"]) + R(DN["a2"]["par_heure"]) == R("6.5") and (4 + 2 * R("2.5")) / 2 != R("6.5"), "a2 : 6,50 € pour 1 h, 9 € pour 2 h, quotients différents")
V.ok("{4+2.5*x}" in FIG["a2_enonce"] and r"\fill" not in FIG["a2_enonce"], "a2 : figure d'énoncé = la droite seule, sans point marqué")
V.saisies(Q["a3"], R("20.3"))
V.ok([num(r.replace(",", "{,}")) for r in Q["a3"]["refusees"]] == [R("8.7") + 8, R("8.7") * 14, R("8.7") / 6] and R("8.7") / 6 * 14 == R("20.3"),
     "a3 : refusées 16,7 (ajout), 121,8 (division oubliée), 1,45 (prix d'un stylo)")
d3 = DN["a3"]
V.ok(R(d3["p1"]) / d3["n1"] == R(d3["u"]) and R(d3["u"]) * d3["n2"] == R(d3["p2"]), "a3 : figure, passage à l'unité")
CM = {"m": 100, "km": 100000}
ok4 = []
for gch, dr in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    m = re.match(r"\$([\d{},]+)\$ cm à l'échelle \$\\dfrac\{1\}\{([\d\\, ]+)\}\$", gch)
    lg, ech = num(m.group(1)), int(m.group(2).replace(r"\,", "").replace(" ", ""))
    v, u = re.match(r"\$([\d{},]+)\$ (k?m)", dr).groups()
    ok4.append(lg * ech == num(v) * CM[u])
V.ok(all(ok4) and len(ok4) == 4, "a4 : chaque longueur réelle = longueur × dénominateur, convertie (m, km)")
V.ok(len({num(re.match(r"\$([\d{},]+)\$ (k?m)", d).group(1)) * CM[re.match(r"\$([\d{},]+)\$ (k?m)", d).group(2)] for d in Q["a4"]["droite"]}) == 4,
     "a4 : quatre longueurs réelles différentes, appariement unique")
V.ok(all(R(a) * b == c for a, b, c in DN["a4"]["lignes"]), "a4 : figure")
part = R(91) / 7
V.cle(Q["a5"], [part == 13, (3 * part, 4 * part) == (39, 52), (3 * part, 4 * part) == (52, 39), 4 * part - 3 * part == 13, 3 * part == sp.Rational(3, 4) * 91])
V.ok(DN["a5"]["part"] * sum(DN["a5"]["parts"]) == DN["a5"]["total"], "a5 : figure, 7 parts de 13 €")

# ====================================================================== quiz 2
V.titre("Quiz 2 : pourcentages et coefficient multiplicateur")
V.cle(Q["b1"], [num(ch) == 360 * pc(35) for ch in Q["b1"]["choix"]])
V.ok(360 * pc(10) * 3 + 360 * pc(5) == 126 and DN["b1"]["total"] / DN["b1"]["parts"] * DN["b1"]["pris"] == 126, "b1 : 3 × 36 + 18 = 126 ; figure 7 parts de 18")
V.vf(Q["b2"], 1 - pc(6) == R("0.94"))
V.saisies(Q["b3"], R("37.5"))
V.ok(R(24) / 64 * 100 == R("37.5") and [num(r.replace(",", "{,}")) for r in Q["b3"]["refusees"]] == [R(str(round(64 / 24, 2))), 40, R("0.375")],
     "b3 : 24/64 = 3/8 = 37,5 % ; refusées 2,67 (tout ÷ partie), 40 (différence), 0,375 (pas × 100)")
V.ok(R(DN["b3"]["hommes"]) / DN["b3"]["total"] == sp.Rational(3, DN["b3"]["groupes"]), "b3 : figure, 3 groupes sur 8")
V.ok(R(588) / (1 + pc(12)) == 525 and R(588) * (1 - pc(12)) == R("517.44") and "525" in Q["b4"]["etapes"][3] and "Contrôle" in Q["b4"]["etapes"][4],
     "b4 : 588 ÷ 1,12 = 525 (et non 517,44) ; contrôle en dernier")
V.ok(DN["b4"]["depart"] * R(DN["b4"]["coef"]) == DN["b4"]["final"], "b4 : figure")
V.cle(Q["b5"], [1 - pc(45) == R("0.55"), R("1.4") == 1 + pc(40), R("0.95") == 1 - pc(95), 50 * (1 - pc(18)) == 41, R(63) / (1 - pc(10)) == R("69.3")])
V.ok(R(63) / R("0.9") == 70 and R(63) * R("1.1") == R("69.3"), "b5 : 63 ÷ 0,9 = 70 ; le piège 69,30 = 63 × 1,1")
V.ok(all((1 - pc(t) if t > 0 else 1 + pc(-t)) == R(c) for t, c in DN["b5"]["lignes"]), "b5 : figure, tableau des coefficients")

# ====================================================================== quiz 3
V.titre("Quiz 3 : évolutions")
t1 = (R("29.5") - 25) / 25
V.cle(Q["c1"], [num(ch) == t1 * 100 for ch in Q["c1"]["choix"]])
V.ok([num(ch) for ch in Q["c1"]["choix"][1:]] == [R("4.5"), R(str(round(4.5 / 29.5 * 100, 1))), 100 + t1 * 100],
     "c1 : distracteurs 4,5 (l'écart), 15,3 (÷ prix d'arrivée), 118 (coefficient)")
V.vf(Q["c2"], (1 + pc(50)) * (1 - pc(50)) == 1)
V.ok((1 + pc(50)) * (1 - pc(50)) == 1 - pc(25) and DN["c2"]["valeurs"] == (100, 150, 75), "c2 : × 0,75, baisse de 25 % ; figure 100 → 150 → 75")
V.saisies(Q["c3"], 12)
t3 = (R(2816) - 3200) / 3200
V.ok(t3 == -pc(12) and [num(r.replace(",", "{,}")) for r in Q["c3"]["refusees"]] == [88, R(str(round(384 / 2816 * 100, 2))), 384],
     "c3 : t = −0,12 ; refusées 88 (coefficient), 13,64 (÷ valeur d'arrivée), 384 (l'écart)")
V.ok(88 * R("1.25") == 110 and 110 * R("0.8") == 88 and R("1.25") * R("0.8") == 1 and DN["c4"]["valeurs"] == (88, 110, 88),
     "c4 : 88 → 110 → 88, coefficient global 1")
V.cle(Q["c5"], [(1 + pc(5)) ** 2 == 1 + pc("10.25"), (1 - pc(25)) * (1 + pc(25)) == 1 - pc("6.25"), (R(10) - 8) / 8 == pc(2),
                2 == 1 + pc(200), (R(35) - 50) / 50 == -pc(30)])
V.ok((R(10) - 8) / 8 == pc(25) and 2 == 1 + pc(100), "c5 : 8 % → 10 % = +25 % ; doubler = +100 %")
V.ok(all(sp.prod([R(c) for c in cs]) == 1 + pc(t) for cs, t in DN["c5"]["lignes"]), "c5 : figure, tableau des coefficients")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
