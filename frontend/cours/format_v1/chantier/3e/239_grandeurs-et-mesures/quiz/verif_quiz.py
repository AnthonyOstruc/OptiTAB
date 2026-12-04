# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Grandeurs et mesures » (3e, notion 239).

Tous les calculs refaits en valeurs exactes (sympy : fractions et π) : conversions d'aires, de volumes, de
contenances, de masses et de durées ; volumes du prisme, du cylindre, du cône, de la boule ; coefficients
k, k², k³ ; vitesse, énergie, débit, masse volumique ; arrondis (au plus près, à l'entier inférieur pour remplir,
à l'entier supérieur pour acheter) ; chaque choix converti en nombre et testé ; réponses refusées expliquées ;
solides dessinés à l'échelle et arêtes cachées justifiées ; une seule figure d'énoncé (b1), sans vert ; données
absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!30", "otGreen!35", "otGreen!40", "otGreen!45")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_234.txt", "exercices.txt", "fiche_154.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
pi = sp.pi


def R(v):
    return sp.Rational(str(v))


def num(s):
    r"""Premier nombre écrit en formule : « $46\,000$ cm² » → 46000, « $39{,}3$ km/h » → 393/10."""
    t = re.search(r"\$([^$]*)\$", s).group(1)
    return sp.Rational(t.replace("{,}", ".").replace(r"\,", "").replace(" ", ""))


def rnd(x, n=0):
    """Arrondi au plus près (valeur décimale exacte)."""
    return sp.Rational(str(round(float(sp.N(x, 30)), n))) if n else sp.Integer(int(sp.floor(x + sp.Rational(1, 2))))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:3], P[3:5]], "quiz 1 : partie I ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_234.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == {"b1"}, "une seule figure d'énoncé : la boîte en prisme (b1)")
V.ok("otGreen" not in FIG["b1_enonce"] and "180" not in FIG["b1_enonce"] and "12$ cm²" not in FIG["b1_enonce"],
     "b1 : figure d'énoncé sans vert, sans l'aire de la base ni le volume")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")

V.titre("Données")
for mot in ("bougie", "cire", "nappe", "sirop", "flacon", "0{,}014", "0{,}38", r"3\,200", "0{,}07", "4{,}5$ dm³", "$36$ min",
            "$27$ min", "boule décorative", "bidon", r"6\,300", r"1\,920", "$55$ km", "sèche-linge", "0{,}32", "béton", r"2\,300",
            "carreler", "$7$ L/min", "420", "camionnette", "33{,}9", "sacs", "905", r"288\pi", r"19\,792", r"240\pi", r"42\pi",
            "754", "0{,}036", "1{,}4$ L/min"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(r"\times 4^2 \times 12" in SOURCES, "le verre conique des exercices (rayon 4 cm, hauteur 12 cm) n'est pas repris : colonne 4 × 15, pointe 3 × 14")

# ====================================================================== épreuve
V.titre("Épreuve : l'atelier de bougies")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("rayon $4$ cm et de hauteur $15$ cm", "rayon $3$ cm et de hauteur $14$ cm", r"rapport $\dfrac{1}{2}$",
                            "$0{,}9$ g/cm³", "$0{,}3$ cm par heure", "$0{,}036$ m³")), "contexte : colonne, pointe, mini, cire, combustion, cuve")
Vcol, Vpte, Vmini = pi * 4 ** 2 * 15, pi * 3 ** 2 * 14 / 3, pi * 2 ** 2 * R("7.5")
rho = R("0.9")
V.ok(Vcol == 240 * pi and Vpte == 42 * pi and Vmini == 30 * pi == Vcol * sp.Rational(1, 2) ** 3, "volumes : 240π, 42π et 30π = 240π × (1/2)³")
V.ok(rho < 1 and 15 / R("0.3") == 50, "cire moins dense que l'eau ; colonne de 15 cm : 50 h de combustion (ordre de grandeur réaliste)")

c = R("0.036") * 1000
V.cle(Q["x1"], [num(ch) == c for ch in Q["x1"]["choix"]])
V.ok([num(ch) for ch in Q["x1"]["choix"][1:]] == [R("0.036") * 100, R("0.036") * 10000, R("0.036") * 10 ** 6], "x1 : distracteurs × 100, × 10 000, × 1 000 000")
V.ok(R(DN["x1"]["valeurs"][0]) * 1000 == R(DN["x1"]["valeurs"][1]) == R(DN["x1"]["valeurs"][2]), "x1 : figure")
V.vf(Q["x2"], Vcol == 240 * pi and rnd(Vcol) == 754)
V.saisies(Q["x3"], rnd(Vpte))
V.ok(rnd(Vpte) == 132 and [int(r) for r in Q["x3"]["refusees"]] == [rnd(pi * 9 * 14), rnd(pi * 6 ** 2 * 14 / 3), rnd(pi * 3 * 14 / 3)],
     "x3 : 42π ≈ 132 ; refusées 396 (sans ÷ 3), 528 (diamètre), 44 (rayon non élevé au carré)")
m = rho * Vcol
V.cle(Q["x4"], [num(ch) == rnd(m) for ch in Q["x4"]["choix"]])
V.ok([num(ch) for ch in Q["x4"]["choix"]] == [rnd(m), rnd(Vcol / rho), rnd(Vcol), rnd(rho * Vpte)] and m == 216 * pi,
     "x4 : 216π ≈ 679 g ; distracteurs 838 (÷ 0,9), 754 (masse = volume), 119 (la bougie pointe)")
e5 = Q["x5"]["etapes"]
V.ok(r"k = \dfrac{1}{2}" in e5[0] and r"k^3 = \dfrac{1}{8}" in e5[1] and r"30\pi" in e5[2] and "94" in e5[3] and "Contrôle" in e5[4]
     and rnd(Vmini) == 94 and rnd(Vcol / 2) == 377, "x5 : rapport, k³, 30π, ≈ 94, contrôle ; erreur ÷ 2 → 377")
V.ok(R(DN["x5"]["petit"][0]) / DN["x5"]["grand"][0] == R(DN["x5"]["petit"][1]) / DN["x5"]["grand"][1] == sp.Rational(1, 2),
     "x5 : figure, mini dessinée à l'échelle 1/2 de la colonne (rayon et hauteur)")
b = R("0.3")
V.cle(Q["x6"], [15 / b == 50, (2 + R(30) / 60) * b == R("0.69"), 1 / b == 3 + R(20) / 60, 15 - 30 * b == 6, b * 10 / 60 == 3])
V.ok(R("2.3") * b == R("0.69") and (2 + R(30) / 60) * b == R("0.75") and b * 10 / 60 == R("0.05"),
     "x6 : 0,69 vient de 2,30 h ; vraie valeur 0,75 cm ; 3 mm par heure = 0,05 mm par minute")
V.ok(all(DN["x6"]["h0"] - R(DN["x6"]["baisse"]) * t == hh for t, hh in DN["x6"]["points"]) and "15-0.3*x" in FIG["x6_corrige"],
     "x6 : graphique, droite h = 15 − 0,3 t, points (30 ; 6) et (50 ; 0)")
vol7 = R("1.4") * 10 * 1000
nb = vol7 / Vcol
V.saisies(Q["x7"], sp.floor(nb))
V.ok(sp.floor(nb) == 18 and [R(r.replace(",", ".")) for r in Q["x7"]["refusees"]] == [sp.ceiling(nb), rnd(14 / Vcol, 2), rnd(1400 / Vcol, 2)],
     "x7 : 14 000/(240π) ≈ 18,57 → 18 ; refusées 19 (arrondi au-dessus), 0,02 (14 L ÷ 754 cm³), 1,86 (1 400 cm³)")
V.ok(rnd(nb - 18, 2) == R(DN["x7"]["reste"]) and DN["x7"]["pleines"] == 18, "x7 : figure, 18 cases pleines et la 19e à 57 %")
mc = 50 * m / 1000
V.cle(Q["x8"], [rnd(mc, 1) == R("33.9"), rnd(R(36) / rnd(Vcol), 2) == R("0.05") and R(36) / Vcol > 1, 21 / (R(20) / 60) == 63,
                rho * Vmini / 1000 == R(85), sp.ceiling(mc / 5) == 7])
V.ok(sp.floor(36000 / Vcol) == 47 and rnd(rho * Vmini) == 85, "x8 : la cuve remplit 47 bougies ; la mini pèse environ 85 g")
V.ok(DN["x8"]["sacs"] * DN["x8"]["kg"] >= R(DN["x8"]["besoin"]) > (DN["x8"]["sacs"] - 1) * DN["x8"]["kg"] and rnd(mc, 2) == R(DN["x8"]["besoin"]),
     "x8 : figure, 7 sacs = 35 kg ≥ 33,93 kg > 30 kg")

V.titre("Solides dessinés à l'échelle")
u = R(DN["x2"]["u"])
V.ok(r"(0,3)" in FIG["x2_corrige"] and "x radius=0.8" in FIG["x2_corrige"] and 15 * u == 3 and 4 * u == R("0.8"), "x2 : cylindre r = 4 × 0,2, h = 15 × 0,2")
V.ok("(0.6,2.8)" in FIG["x3_corrige"] and 14 * u == R("2.8") and 3 * u == R("0.6"), "x3 : cône r = 3 × 0,2, sommet à 14 × 0,2")
V.ok("circle (1.2)" in FIG["b3_corrige"] and 6 * R(DN["b3"]["u"]) == R("1.2"), "b3 : boule de rayon 6 × 0,2")
V.ok("(0,2.24)" in FIG["b4_corrige"] and 15 * R(DN["b4"]["u"]) == R("1.2") and 28 * R(DN["b4"]["u"]) == R("2.24"), "b4 : bidon r = 15 × 0,08, h = 28 × 0,08")
uc = R(DN["c4"]["u"])
V.ok([d * uc for d in DN["c4"]["dims_cm"]] == [R("3.2"), R("2.0"), R("0.8")] and "rectangle" not in FIG["c4_corrige"].split("pave")[0],
     "c4 : bloc 80 × 50 × 20 cm dessiné à 0,04 (3,2 ; 2 ; 0,8)")
up = R("0.34")
b_, ht = 6 * up, 4 * up
V.ok(ht / (b_ / 2) > R("0.4") / R("0.55"), "b1 : côté gauche du triangle plus raide que la fuyante → face gauche, fond et triangle arrière cachés")
V.ok(FIG["b1_enonce"].count(r"\draw[cache]") == 1 and "$6$ cm" in FIG["b1_enonce"] and "$4$ cm" in FIG["b1_enonce"] and "$15$ cm" in FIG["b1_enonce"],
     "b1 : arêtes cachées AA', A'B', A'C' en pointillés ; cotes 6, 4 et 15 cm")
V.ok(R(DN["c2"]["largeur"]) == R(DN["c2"]["t"]) * 3 and R(DN["c2"]["hauteur"]) == DN["c2"]["P"] * R("0.6"),
     "c2 : rectangle largeur ∝ t (1,4 h), hauteur ∝ P (3 kW), aire ∝ E")

# ====================================================================== quiz 1
V.titre("Quiz 1 : conversions")
V.cle(Q["a1"], [num(ch) == R("4.6") * 10000 for ch in Q["a1"]["choix"]])
V.ok([num(ch) for ch in Q["a1"]["choix"][1:]] == [R("4.6") * 100, R("4.6") * 1000, R("4.6") * 100000], "a1 : distracteurs × 100, × 1 000, × 100 000")
V.ok([R(x) for x in DN["a1"]["valeurs"]] == [R("4.6"), R("4.6") * 100, R("4.6") * 10000], "a1 : figure")
V.vf(Q["a2"], 2 + R(36) / 60 == R("2.36"))
V.ok(2 + R(36) / 60 == R("2.6") and R("0.36") * 60 == R("21.6") and R(DN["a2"]["vertes"]) / DN["a2"]["parts"] * 60 == 36, "a2 : 2,6 h ; 2,36 h = 2 h 21,6 min ; figure 6 parts de 6 min")
n3 = R("0.014") * 1000 * 100 / 25
V.saisies(Q["a3"], n3)
V.ok(n3 == 56 and [R(r.replace(",", ".")) for r in Q["a3"]["refusees"]] == [R("0.014") * 100 * 100 / 25, R(14000) / 25, R(14) / 25],
     "a3 : 56 flacons ; refusées 5,6 (× 100), 560 (mL au lieu de cL), 0,56 (sans conversion)")
va = [R(x) for x in DN["a3"]["valeurs"]]
V.ok(va[0] * 1000 == va[1] and va[1] * 100 == va[2] and va[2] / DN["a3"]["flacon"] == va[3], "a3 : figure")
BASE = {"dm³": ("v", 1000), "cm³": ("v", 1), "m³": ("v", 10 ** 6), "L": ("v", 1000), "mL": ("v", 1), "kg": ("m", 1000), "t": ("m", 10 ** 6)}


def qte(s):
    mm = re.match(r"\$([^$]*)\$ (\S+)$", s)
    dim, k = BASE[mm.group(2)]
    return dim, num(s) * k


G, D = [qte(x) for x in Q["a4"]["gauche"]], [qte(x) for x in Q["a4"]["droite"]]
V.ok(all(G[i] == D[i] for i in range(4)), "a4 : chaque quantité égale à sa correspondante (ramenées en mL ou en g)")
V.ok(all(sum(G[i] == D[j] for j in range(4)) == 1 for i in range(4)), "a4 : appariement unique")
V.cle(Q["a5"], [R(3200) / 10000 == 32, R(100) == 10 * 10, R("4.5") * 1000 == 4500, 1 + R(27) / 60 == R("1.27"), R("0.07") * 10 ** 6 == 70000])
V.ok(R(3200) / 10000 == R("0.32") and 1 + R(27) / 60 == R("1.45") and DN["a5"]["chiffres"] == "0,3200", "a5 : 0,32 m² (figure : 0, | 32 | 00) ; 1,45 h")

# ====================================================================== quiz 2
V.titre("Quiz 2 : volumes, agrandissement et réduction")
Vb1 = R(6 * 4) / 2 * 15
V.cle(Q["b1"], [num(ch) == Vb1 for ch in Q["b1"]["choix"]])
V.ok([num(ch) for ch in Q["b1"]["choix"][1:]] == [6 * 4 * 15, R(12 * 15) / 3, R(6 * 4 * 15) / 3] and Vb1 == DN["b1"]["volume"] == 180,
     "b1 : 12 × 15 = 180 ; distracteurs 360 (rectangle), 60 (÷ 3), 120 (rectangle ÷ 3)")
V.ok(6 * 4 * 15 == 2 * Vb1, "b1 : le pavé englobant (360 cm³) vaut le double")
V.vf(Q["b2"], 3 ** 3 == 9)
V.ok(3 ** 3 == 27 == DN["b2"]["cubes"] and 3 ** 2 == 9, "b2 : × 27 (figure : 27 petits cubes), 9 = coefficient des aires")
Vb3 = sp.Rational(4, 3) * pi * 6 ** 3
V.saisies(Q["b3"], rnd(Vb3))
V.ok(Vb3 == 288 * pi and rnd(Vb3) == 905 and [int(r) for r in Q["b3"]["refusees"]] == [rnd(4 * pi * 36), rnd(sp.Rational(4, 3) * pi * 12 ** 3), rnd(sp.Rational(4, 3) * pi * 36)],
     "b3 : 288π ≈ 905 ; refusées 452 (aire de la sphère), 7 238 (diamètre), 151 (r² au lieu de r³)")
Vb4 = pi * 15 ** 2 * 28
e4 = Q["b4"]["etapes"]
V.ok(Vb4 == 6300 * pi and rnd(Vb4) == 19792 and rnd(Vb4 / 1000, 1) == R("19.8") and rnd(pi * 30 ** 2 * 28) == 79168
     and "15" in e4[0] and r"225\pi" in e4[1] and r"6\,300\pi" in e4[2] and r"19\,792" in e4[3] and "19{,}8" in e4[4],
     "b4 : r = 15, 225π, 6 300π ≈ 19 792 cm³ ≈ 19,8 L ; erreur du diamètre 79 168")
k = 4
V.cle(Q["b5"], [(2 * k, 3 * k, 5 * k) == (8, 12, 20), k ** 3 == 12, 30 * k ** 3 == 1920, 6 * k ** 2 == 96 == 8 * 12, 1920 / R(k ** 3) == 480])
V.ok(2 * 3 * 5 == 30 and 8 * 12 * 20 == 1920 and DN["b5"]["volume"] == (30, 1920) and DN["b5"]["face"] == (6, 96), "b5 : figure, tableau des coefficients 4, 16, 64")

# ====================================================================== quiz 3
V.titre("Quiz 3 : grandeurs composées, contrôler un résultat")
t1 = 1 + R(40) / 60
V.cle(Q["c1"], [num(ch) == 55 / t1 for ch in Q["c1"]["choix"]])
V.ok([num(ch) for ch in Q["c1"]["choix"][1:]] == [rnd(55 / R("1.4"), 1), rnd(55 * t1, 1), R(55) / 100] and t1 == sp.Rational(5, 3),
     "c1 : 33 km/h ; distracteurs 39,3 (1,4 h), 91,7 (d × t), 0,55 (÷ 100 min)")
V.vf(Q["c2"], 3 * (1 + R(24) / 60) == R("4.2"))
V.ok(3 * R("1.24") == R("3.72"), "c2 : l'erreur 1,24 h donne 3,72 kWh")
V.saisies(Q["c3"], R(320) / 16)
V.ok([R(r.replace(",", ".")) for r in Q["c3"]["refusees"]] == [R("0.32") / 16, R(320) * 16, R(32) / 16] and DN["c3"]["cases"] * DN["c3"]["debit"] == DN["c3"]["L"],
     "c3 : 20 min ; refusées 0,02, 5 120, 2 ; figure 20 cases de 16 L")
e4c = Q["c4"]["etapes"]
V4 = R("0.8") * R("0.5") * R("0.2")
V.ok(V4 == R("0.08") and 2300 * V4 == 184 and 80 * R("2.3") == 184 and 80 * 50 * 20 * 2300 == 184000000
     and "0{,}08" in e4c[1] and "184" in e4c[3] and "Contrôle" in e4c[4], "c4 : 0,08 m³, 184 kg, contrôle 80 L × 2,3 kg ; erreur 184 millions")
V.cle(Q["c5"], [75 * R(20) / 60 == 1500, sp.ceiling(R(23) / R("1.25")) == 19, R("1.5") * 1000 == R("1.5") * 10 ** 6, 20 * 10 * 5 == 1000, 7 * 60 == 420])
V.ok(18 * R("1.25") == R("22.5") < 23 <= 19 * R("1.25") == R("23.75") and 75 * 20 == 1500, "c5 : 18 paquets = 22,5 m² < 23 ≤ 23,75 ; 1 500 = 75 × 20 (minutes)")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
