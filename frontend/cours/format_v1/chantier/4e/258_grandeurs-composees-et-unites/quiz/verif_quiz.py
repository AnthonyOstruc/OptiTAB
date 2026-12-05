# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Grandeurs composées et unités » (4e, notion 258).

Tous les calculs refaits en nombres exacts (fractions) : durées en base 60, vitesses moyennes, consommations,
masses volumiques, débits, énergies en kWh, passagers-kilomètres, conversions de volumes et de vitesses ;
chaque choix relu et comparé à la bonne valeur ; réponses refusées et leurres expliqués ; tableaux dessinés
relus ; figure du contexte sans vert ; données absentes du cours, des exercices et de la fiche.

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
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_253.txt", "exercices.txt", "fiche_173.txt"))
DN = MF.DONNEES


def num(t):
    r"""« $12{,}6$ km/h », « $2\,600$ kg/m³ », « Environ $0{,}04$ km/h » → Fraction (premier nombre écrit)."""
    m = re.search(r"-?\d[\d\\, {}]*", t.replace("$", ""))
    return F(m.group(0).replace(r"\,", "").replace(" ", "").replace("{,}", ".").replace(",", ".").rstrip("."))


def sym(x):
    return sp.Rational(x.numerator, x.denominator)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[3], P[4], P[5], P[5]],
     "épreuve : parties I, II, III, III, IV, V, VI, VI (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_253.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)) and len(P) == 6, "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(not [q["id"] for q in V.QUESTIONS if q.get("figure")] and EXO.get("contexte_figure") == "x_contexte"
     and "otGreen" not in FIG["x_contexte"], "figure du contexte sans vert ni réponse")
V.ok("$72$" not in FIG["x_contexte"] and "72" not in FIG["x_contexte"], "contexte : la vitesse de l'aller n'est pas donnée")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 3, "les trois questions à cocher ont des grilles différentes")

V.titre("Données")
for mot in ("camping", "$306$", "$4$ h $15$ min", r"1\,800", "$16$ L/min", "$135$", "$171$", "$57$ km/h", r"$3{,}5$ m/s", r"3{,}45",
            "$3$ h $35$ min", "$1$ h $50$ min", "$92$ km", "$300$ km/h", "$25$ min", "granit", r"1\,300", "$12$ L/min", "$420$", "abreuvoir",
            r"4\,800", r"$2{,}5$ L", "$9$ L/min", r"11{,}40", r"19{,}3", "$40$ W", r"$0{,}25$ m", "$63$ km/h", r"$3{,}2$ m", "$650$",
            r"4\,200", "$300$ passagers", r"2\,400", "$800$ W", "$8$ W", r"$1{,}2$ kW", "skieur", "aspirateur", "$10$ L de carburant"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le voyage en camping-car")
C = DN["contexte"]
V.ok(C == {"km": 306, "duree": "4 h 15 min", "conso": (10, 100), "W": 1800, "debit": 16}
     and all(t in EXO["contexte"] for t in ("$306$ km", "$4$ h $15$ min", "$10$ L de carburant pour $100$ km", r"$1\,800$ W", "$16$ L/min"))
     and all(t in FIG["x_contexte"] for t in ("$306$ km", "$4$ h $15$ min", r"$1\,800$ W", "$16$ L/min")),
     "contexte : 306 km en 4 h 15 min, 10 L/100 km, 1 800 W, 16 L/min (texte et figure)")
V.cle(Q["x1"], ["kWh" in c for c in Q["x1"]["choix"]])
V.ok(all("/" in c for c in Q["x1"]["choix"][1:]), "x1 : les trois leurres ont une unité avec barre oblique (quotients)")
t_aller = 4 + F(15, 60)
V.saisies(Q["x2"], sym(t_aller))
V.ok(t_aller == F(17, 4) and 4 * 60 + 15 == 255, "x2 : 4,25 h ; refusés 4,15 (minutes recopiées), 255 (minutes), 4,5")
v_aller = 306 / t_aller
V.saisies(Q["x3"], sym(v_aller))
V.ok(v_aller == 72 and 72 * F(17, 4) == 306 and abs(306 / 4.15 - 73.7) < .05 and F(306, 255) == F(6, 5) and 306 * F(17, 4) == F(26010, 20),
     "x3 : 72 km/h ; refusés 73,7 (÷ 4,15), 1,2 (km/min), 1 300,5 (produit)")
d1, d2 = 90 * F(3, 2), 57 * 3
T = F(3, 2) + 3
v_ret = (d1 + d2) / T
V.cle(Q["x4"], [num(c) == v_ret for c in Q["x4"]["choix"]])
V.ok((d1, d2, d1 + d2, T, v_ret) == (135, 171, 306, F(9, 2), 68) and DN["x4"] == [(1.5, 90, 135), (3, 57, 171)]
     and [num(c) for c in Q["x4"]["choix"][1:]] == [F(90 + 57, 2), F(712, 10), 147] and abs(306 / 4.3 - 71.2) < .05,
     "x4 : 135 + 171 = 306 km en 4,5 h, 68 km/h ; leurres 73,5 (moyenne des vitesses), 71,2 (1 h 30 lu 1,3 h), 147 (somme)")
conso = 306 * F(10, 100)
V.vf(Q["x5"], conso == F(306, 10))
V.ok(conso == F(153, 5) and "30{,}6" in Q["x5"]["enonce"] and 10 * 306 == 3060, "x5 : 306 × 0,1 = 30,6 L ; piège 3 060 L")
E6 = F(18, 10) * (2 + F(20, 60))
V.saisies(Q["x6"], sym(E6))
V.ok(E6 == F(21, 5) and F(18, 10) * F(22, 10) == F(396, 100) and 1800 * 140 == 252000 and F(18, 10) * 2 == F(36, 10),
     "x6 : 1,8 × 7/3 = 4,2 kWh ; refusés 3,96 (2,2 h), 4 200 (Wh), 252 000 (W × min), 3,6 (20 min oubliées)")
deb = F(16 * 60, 1000)
V.saisies(Q["x7"], sym(deb))
V.ok(deb == F(96, 100) and abs(16 / 60 - 0.27) < .005 and F(16, 1000) == F(16, 1000), "x7 : 0,96 m³/h ; refusés 960 (L/h), 9,6, 0,27 (÷ 60), 0,016")
v8 = F(35, 10) * 3600 / 1000
V.cle(Q["x8"], [c.startswith("Non") and num(c) == v8 for c in Q["x8"]["choix"]])
V.ok(v8 == F(126, 10) and v8 > 10 and abs(3.5 / 3.6 - 0.97) < .005 and F(35, 10) * 60 == 210,
     "x8 : 3,5 m/s = 12,6 km/h > 10 ; leurres 0,97 (÷ 3,6), 3,5 < 10 (unités mélangées), 210 (× 60)")

# ====================================================================== quiz 1
V.titre("Quiz 1 : quotients, produits et durées")
V.cle(Q["a1"], ["divise le volume" in c and "par la durée" in c for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.ok("kWh" in Q["a2"]["enonce"] and "quotient" in Q["a2"]["enonce"], "a2 : le kWh (produit kW × h) annoncé comme quotient : faux")
V.ok(list(zip(Q["a3"]["gauche"], Q["a3"]["droite"])) == [("la vitesse d'un nageur", "m/s"), ("le débit d'un fleuve", "m³/h"),
                                                         ("la masse volumique d'un métal", "g/cm³"), ("l'activité d'une ligne de bus", "passagers-kilomètres")],
     "a3 : vitesse m/s, débit m³/h, masse volumique g/cm³, activité en passagers-kilomètres")
mn = F(45, 100) * 60
V.saisies(Q["a4"], sym(mn))
V.ok(mn == 27, "a4 : 0,45 h = 27 min ; refusés 45 (lu 3 h 45), 4,5 et 2,7")
verites = [F(12, 10) * 60 == 60 + 12, 3 * 60 + 35 == F(335, 100) * 60, F(40, 60) == F(2, 3), 60 + 50 == F(15, 10) * 60, F(4, 10) * 60 == 24]
V.cle(Q["a5"], verites)
V.ok([(t, m) for t, m in DN["a5"]] == [("1,2", 72), ("2/3", 40), ("0,4", 24), ("3,58", 215), ("1,83", 110)]
     and F(12, 10) * 60 == 72 and F(2, 3) * 60 == 40 and F(4, 10) * 60 == 24 and round(215 / 60, 2) == 3.58 and round(110 / 60, 2) == 1.83,
     "a5 : tableau de la figure relu (72, 40, 24 min ; 3 h 35 ≈ 3,58 h ; 1 h 50 ≈ 1,83 h)")

# ====================================================================== quiz 2
V.titre("Quiz 2 : vitesse et grandeurs quotients")
v1 = F(92, 4)
V.cle(Q["b1"], [num(c) == v1 for c in Q["b1"]["choix"]])
V.ok(v1 == 23 and [num(c) for c in Q["b1"]["choix"][1:]] == [92 * 4, 92 - 4, F(4, 100)] and abs(4 / 92 - 0.04) < .005,
     "b1 : 23 km/h ; leurres 368 (produit), 88 (différence), 0,04 (quotient inversé)")
d2b = 300 * F(25, 60)
V.vf(Q["b2"], d2b == 125)
V.ok(d2b == 125 and DN["b2"] == [(60, 300), (5, 25), (25, 125)] and all(d == 5 * m for m, d in DN["b2"]) and 300 * F(1, 4) == 75,
     "b2 : 300 × 25/60 = 125 km ; tableau 60 → 300, 5 → 25, 25 → 125 relu ; piège 75 km (0,25 h)")
rho = F(1300) / F(1, 2)
V.saisies(Q["b3"], sym(rho))
V.ok(rho == 2600 and 1300 * F(1, 2) == 650, "b3 : 2 600 kg/m³ ; refusés 650 (× 0,5), 1 300")
V.ok(F(420, 12) == 35 and "35" in Q["b4"]["etapes"][2] and "35" in Q["b4"]["etapes"][3] and "débit" in Q["b4"]["etapes"][0]
     and "volume $\\div$ débit" in Q["b4"]["etapes"][1] and 420 * 12 == 5040, "b4 : 420 ÷ 12 = 35 min ; étapes dans l'ordre ; piège 5 040")
verites = [F(4800, 16) == 300, F(25, 10) * F(240, 100) == 6, F(12, 9) == 1 + F(20, 60), F(1140, 100) * F(25, 100) == F(456, 100),
           abs(F(193, 10) * 3 - F(64, 10)) < F(1, 10)]
V.cle(Q["b5"], verites)
V.ok(F(1140, 100) * F(25, 100) == F(285, 100) and F(193, 10) * 3 == F(579, 10) and abs(19.3 / 3 - 6.4) < .05 and abs(11.4 / 2.5 - 4.56) < 1e-9,
     "b5 : beurre 2,85 € (leurre 4,56 = 11,40 ÷ 2,5) ; or 57,9 g (leurre 6,4 = 19,3 ÷ 3)")

# ====================================================================== quiz 3
V.titre("Quiz 3 : grandeurs produits et conversions")
E1 = F(40, 1000) * 6
V.cle(Q["c1"], [num(c) == E1 for c in Q["c1"]["choix"]])
V.ok(E1 == F(24, 100) and [num(c) for c in Q["c1"]["choix"][1:]] == [240, F(24, 10), F(667, 100)] and abs(40 / 6 - 6.67) < .005,
     "c1 : 0,24 kWh ; leurres 240 (Wh), 2,4, 6,67 (40 ÷ 6)")
V.vf(Q["c2"], F(25, 100) * 1000 == 25)
V.ok(F(25, 100) * 1000 == 250, "c2 : 0,25 m³ = 250 L, pas 25 L")
vs = F(63000, 3600)
V.saisies(Q["c3"], sym(vs))
V.ok(vs == F(35, 2) and F(63) / F(36, 10) == vs and F(63) * F(36, 10) == F(2268, 10) and F(63, 60) == F(105, 100),
     "c3 : 17,5 m/s ; refusés 226,8 (× 3,6), 1,05 (÷ 60), 63 000")
vol = {r"$3{,}2$ m³": F(32, 10) * 1000, r"$650$ cm³": F(650, 1000), r"$3$ dm³": F(3), r"$4\,200$ mL": F(4200, 1000)}
V.ok([vol[g] for g in Q["c4"]["gauche"]] == [num(d) for d in Q["c4"]["droite"]] and len(set(Q["c4"]["droite"])) == 4,
     "c4 : 3,2 m³ = 3 200 L ; 650 cm³ = 0,65 L ; 3 dm³ = 3 L ; 4 200 mL = 4,2 L")
verites = [300 * 120 == 36000, F(24, 10) * F(45, 60) == F(18, 10), F(8, 10) * F(3, 2) == 1200, F(8, 1000) * 1000 == 8, F(12, 10) * F(30, 60) == 36]
V.cle(Q["c5"], verites)
V.ok(all(abs(p * t - e) < 1e-9 for _, p, t, e in DN["c5"]) and [n for n, *_ in DN["c5"]] == ["plaque", "aspirateur", "ampoule", "radiateur"]
     and F(12, 10) * 30 == 36 and 800 * F(3, 2) == 1200, "c5 : tableau de la figure relu ; pièges 1 200 (Wh) et 36 (minutes)")

V.titre("Figures : valeurs des corrigés")
for nom, motifs in {"x2_corrige": ["4{,}25"], "x3_corrige": ["72$ km/h"], "x4_corrige": ["$68$ km/h", "73{,}5"], "x5_corrige": ["30{,}6"],
                    "x6_corrige": ["4{,}2$ kWh", r"\dfrac{7}{3}"], "x7_corrige": ["0{,}96"], "x8_corrige": ["12{,}6"],
                    "a4_corrige": ["$27$ min"], "b1_corrige": ["$23$"], "b3_corrige": [r"2\,600"], "b4_corrige": ["$35$ min"],
                    "c1_corrige": ["0{,}24$ kWh"], "c2_corrige": ["250$ L"], "c3_corrige": ["17{,}5$ m/s"], "c4_corrige": ["0{,}65$ L"],
                    "c5_corrige": [r"36\,000"]}.items():
    V.ok(all(m in FIG[nom] for m in motifs), f"{nom} : {', '.join(motifs)} écrit dans la figure")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
