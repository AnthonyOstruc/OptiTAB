# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Méthode : réussir l'épreuve de mathématiques du brevet » (3e, notion 253).

Chaque clé est recalculée : déroulement de l'épreuve relu dans le cours (6 points, 20 minutes, 14 points, 2 points de
rédaction, 7 à 8 minutes par point, 5 minutes de blocage), calculs d'automatismes en fractions exactes, fonctions,
médiane et étendue, réciproque de Pythagore, tangente, tarifs balayés séance par séance, remise, conversions,
rampe de Malo (Pythagore, arc tangente en radians et en degrés, nombre de bandes). Géométrie relue sur les
coordonnées des figures. Structure, parties, niveaux, vrai-faux, figure d'énoncé sans vert, largeurs des images,
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
D = MF.DONNEES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
COURS = (DOSSIER / "cours_248.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_248.txt", "exercices.txt", "fiche_168.txt")).replace(" ", " ")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def ang(o, p, q):
    a1 = math.atan2(p[1] - o[1], p[0] - o[0])
    a2 = math.atan2(q[1] - o[1], q[0] - o[0])
    d = abs(math.degrees(a1 - a2)) % 360
    return min(d, 360 - d)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:7]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[5], PP[5], PP[6]],
     "épreuve : les sept parties dans l'ordre (deux questions pour les pièges)")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_rampe", "épreuve : 30 minutes au plus, rampe en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(len(PP) == 7 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des sept sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"b3"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figure d'énoncé : b3 (la rampe est la figure du contexte)")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("figure" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("otGreen" not in FIG["x_rampe"] and "?" not in FIG["x_rampe"], "contexte : la rampe sans vert ni réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet blanc" in q["enonce"] for q in V.QUIZ["quiz"][0]["questions"]), "le brevet blanc n'apparaît que dans l'épreuve")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Malo", "brevet blanc", "rampe", "0{,}27", "20{,}3229", "4{,}51", "0{,}06", "3{,}43", "bandes", "antidérapant",
            "bâche", "3{,}4", "36^\\circ", "5{,}1", "\\sqrt{40}", "6{,}3", "escalade", "8 €", "30 €", "Nolan", "veste", "92", "115",
            "110{,}40", "2{,}3", "23\\,000", "2 h 12", "1 h 24", "x^2 - 5", "3x - 6", "x^2 = 81", "000\\,58", "-6 + 4", "(2 - 6)",
            "9 ; 3 ; 7", "7 ; 2 ; 9", "-3 ; 5", "crayons", "deux pièces", "8 h 00", "8 h 20", "28 min"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Inès"), "contrôle du balayage : « Inès » (sujets d'entraînement) est bien trouvée")

# ================================================================== quiz 1
V.titre("Quiz 1 : l'épreuve et les automatismes")
V.ok(dans_cours("**Partie 1 — Automatismes** : $6$ points, $20$ minutes, **sans calculatrice**",
                "**Partie 2 — Raisonnement et résolution de problèmes** : $14$ points, 1 h 40, **avec calculatrice**"),
     "cours : partie 1 = 6 points, 20 min, sans calculatrice ; partie 2 = 14 points, 1 h 40, avec calculatrice")
V.cle(Q["a1"], [c == r"$6$ points, sans calculatrice" for c in Q["a1"]["choix"]])
V.ok(dans_cours("Sur ces $14$ points, **$2$ points** évaluent la rédaction et la clarté des raisonnements"), "cours : 2 des 14 points pour la rédaction")
V.vf(Q["a2"], True)

a3 = [Fr(-6) + 4 * 3 == 6, Fr(3, 4) - Fr(1, 8) == Fr(5, 8), 3 ** 2 * 3 ** 5 == 9 ** 7,
      Fr(58, 100000) == Fr(58, 10) * Fr(1, 10 ** 4), 2 * 3 * 5 == 90]
V.ok(3 ** 2 * 3 ** 5 == 3 ** 7 and 2 * 3 ** 2 * 5 == 90, "a3 : 3² × 3⁵ = 3⁷ et 90 = 2 × 3² × 5 (corrections du schéma)")
V.cle(Q["a3"], a3)

V.ok(Fr(24, 60) == Fr(2, 5), "a4 : 24 min = 24/60 h = 0,4 h")
V.saisies(Q["a4"], Fr(1) + Fr(24, 60))


def f_(x):
    return x * x - 5


def mediane(serie):
    s = sorted(serie)
    return s[len(s) // 2]


ant = [x for x in range(-50, 51) if 3 * x - 6 == 9]
s_med, s_et = [7, 2, 9, 4, 6], [-3, 5, 1, 8]
val = [f_(-2), ant[0], mediane(s_med), max(s_et) - min(s_et)]
V.ok(val == [-1, 5, 6, 11] and len(ant) == 1, f"a5 : image de −2 = {val[0]}, antécédent de 9 = {val[1]}, médiane = {val[2]}, étendue = {val[3]}")
V.ok(s_med[len(s_med) // 2] == 9, "a5 : sans ranger, la valeur du milieu serait 9 (erreur fréquente)")
V.ok(Q["a5"]["droite"] == [r"$-1$", r"$5$", r"$6$", r"$11$"] and len(set(val)) == 4, "a5 : paires dans l'ordre des données, réponses toutes différentes")

# ================================================================== quiz 2
V.titre("Quiz 2 : résoudre un problème et rédiger")
a, b, c = (Fr(str(v)) for v in D["voile"])
V.ok(c * c == a * a + b * b == Fr(1156, 100), "b1 : 3,4² = 1,6² + 3² = 11,56 : la bâche est rectangle (réciproque)")
V.ok("1{,}6" in Q["b1"]["enonce"] and "3{,}4" in Q["b1"]["enonce"], "b1 : énoncé conforme aux données")
V.cle(Q["b1"], [ch.startswith("La réciproque du théorème de Pythagore") for ch in Q["b1"]["choix"]])
V.ok(Q["b2"]["droite"] == ["Trigonométrie", "Plus grand diviseur commun", "Équation ou graphique", "Arbre de probabilités"]
     and "angle" in Q["b2"]["gauche"][0] and "lots identiques" in Q["b2"]["gauche"][1] and "tarif" in Q["b2"]["gauche"][2]
     and "deux pièces" in Q["b2"]["gauche"][3], "b2 : chaque situation face à son outil")

T = D["trigo"]
ef = T["DE"] * math.tan(math.radians(T["angle"]))
V.ok(round(ef, 1) == 5.1, f"b3 : EF = 7 × tan 36° = {ef:.4f} ≈ 5,1 m")
Bd, Be, Bf = (0.0, 0.0), (T["DE"] * .62, 0.0), (T["DE"] * .62, ef * .62)
V.ok(abs(ang(Be, Bd, Bf) - 90) < 1e-9 and abs(ang(Bd, Be, Bf) - 36) < 1e-9, "b3 : figure à l'échelle (angle droit en E, 36° en D)")
V.ok("otGreen" not in FIG["b3_enonce"] and "5{,}1" not in FIG["b3_enonce"], "b3 : figure d'énoncé sans vert ni réponse")
e3 = Q["b3"]["etapes"]
V.ok(e3[0].startswith("Dans le triangle $DEF$ rectangle en $E$") and "tan" in e3[1] and "7 \\times" in e3[2] and "\\approx 5{,}1" in e3[3]
     and "environ $5{,}1$ m" in e3[4], "b3 : ordre hypothèse, formule, calcul, arrondi, phrase")

V.ok(abs(math.sqrt(40) - 6.324555) < 1e-6 and Fr(63, 10) ** 2 == Fr(3969, 100) != 40, "b4 : √40 = 6,324 555… ; 6,3² = 39,69 ≠ 40")
V.vf(Q["b4"], False)

TA = D["tarifs"]
moins_cher = [k for k in range(0, 100) if TA["B_fixe"] + TA["B"] * k < TA["A"] * k]
V.ok(TA["A"] * 10 == TA["B_fixe"] + TA["B"] * 10 == 80 and TA["A"] * 11 == 88 and TA["B_fixe"] + TA["B"] * 11 == 85,
     "b5 : 10 séances : 80 € partout ; 11 séances : 88 € contre 85 €")
V.ok(moins_cher == list(range(11, 100)), "b5 : B strictement moins cher pour toutes les séances à partir de 11 (balayage)")
V.saisies(Q["b5"], moins_cher[0])

# ================================================================== quiz 3
V.titre("Quiz 3 : temps, pièges et jour J")
V.ok(dans_cours("Bloqué depuis plus de $5$ minutes : passer à la question suivante, revenir ensuite."), "cours : bloqué plus de 5 min → passer")
V.cle(Q["c1"], [ch.startswith("Passer à la question suivante") for ch in Q["c1"]["choix"]])

R = D["remise"]
depart = Fr(R["solde"]) / (1 - Fr(str(R["taux"])))
V.ok(depart == 115 and depart * Fr(4, 5) == 92, "c2 : 92 ÷ 0,8 = 115 € ; 115 × 0,8 = 92")
V.ok(Fr(92) * Fr(6, 5) == Fr(11040, 100) and Fr(11040, 100) * Fr(4, 5) == Fr(8832, 100), "c2 : 92 × 1,2 = 110,40 € ; 110,40 × 0,8 = 88,32 ≠ 92")
V.vf(Q["c2"], Fr(92) * Fr(6, 5) == depart)

V.ok(100 * 100 == 10000, "c3 : 1 m² = 100 × 100 cm²")
V.saisies(Q["c3"], Fr(23, 10) * 10000)

c4 = [Fr(2) + Fr(12, 60) == Fr(22, 10), Fr(1, 2) ** 3 == Fr(1, 8),
      [x for x in range(-100, 101) if x * x == 81] == [9], mediane([9, 3, 7, 1, 5]) == 7, 1000 == 100]
V.ok([x for x in range(-100, 101) if x * x == 81] == [-9, 9] and mediane([9, 3, 7, 1, 5]) == 5, "c4 : x² = 81 → −9 et 9 ; médiane rangée = 5 ; 1 m³ = 1 000 L")
V.cle(Q["c4"], c4)

e5 = Q["c5"]["etapes"]
V.ok(e5[0].startswith("La veille") and e5[1].startswith("Partie 1") and e5[2].startswith("Partie 2 : lire") and "le plus sûr" in e5[3]
     and "relire" in e5[4], "c5 : ordre veille, partie 1, lecture, exercice le plus sûr, relecture")
V.ok(dans_cours("lire tout le sujet, commencer par l'exercice le plus sûr", "toutes les cases remplies avant le ramassage",
                "$5$ minutes pour relire"), "cours : chronologie de la check-list et des 5 min de relecture")
V.ok(len(MF.ETAPES_JOUR_J) == 5, "c5 : le schéma reprend les 5 étapes")

# ================================================================== épreuve
V.titre("Épreuve : le brevet blanc de Malo")
RA = D["rampe"]
AB, BC = Fr(str(RA["AB"])), Fr(str(RA["BC"]))
AC2 = AB * AB + BC * BC
AC = math.sqrt(float(AC2))
V.ok(AC2 == Fr(203229, 10000) and round(AC, 2) == 4.51, f"rampe : AC² = 20,3229 ; AC = {AC:.5f} ≈ 4,51 m")
A, B, C = MF.rampe_pts()
V.ok(abs(ang(B, A, C) - 90) < 1e-9 and abs(dist(B, C) / dist(A, B) - float(BC / AB)) < 1e-12, "rampe : figure à l'échelle, angle droit en B")
V.ok("0{,}27" in EXO["contexte"] and "4{,}5" in EXO["contexte"] and "8 h 00" in EXO["contexte"], "contexte conforme aux données")

V.ok(8 * 60 + 20 == 8 * 60 + 0 + 20, "x1 : 8 h 00 + 20 min = 8 h 20")
V.cle(Q["x1"], [ch == "8 h 20" for ch in Q["x1"]["choix"]])
V.saisies(Q["x2"], 5 - 3 * (2 - 6))
V.ok((5 - 3) * (2 - 6) == -8, "x2 : l'erreur « 5 − 3 d'abord » donne −8 (refusée)")
V.cle(Q["x3"], [ch.startswith("Le théorème de Pythagore") for ch in Q["x3"]["choix"]])
e4 = Q["x4"]["etapes"]
V.ok("rectangle en $B$" in e4[0] and "AB^2 + BC^2" in e4[1] and "20{,}3229" in e4[2] and "\\approx 4{,}51" in e4[3] and "4{,}51$ m" in e4[4],
     "x4 : ordre hypothèses, égalité, valeurs, racine, phrase")
V.ok(dans_cours("$7$ à $8$ minutes par point") and RA["points_ex3"] * RA["min_par_point"] == 28, "x5 : 4 points × 7 min = 28 min (cours : 7 à 8 min par point)")
V.vf(Q["x5"], RA["points_ex3"] * RA["min_par_point"] == 28)
t = float(BC / AB)
rad, deg = math.atan(t), math.degrees(math.atan(t))
V.ok(t == 0.06 and f"{rad:.5f}" == "0.05993" and round(deg, 2) == 3.43, f"x6 : tan = 0,06 ; arctan = {rad:.5f} rad = {deg:.4f}°")
V.ok("0{,}059\\,93" in Q["x6"]["enonce"] and "3{,}433\\,6" in FIG["x6_corrige"], "x6 : valeurs de l'énoncé et du schéma")
V.cle(Q["x6"], [ch.startswith("Sa calculatrice est en radians") and "3^\\circ" in ch for ch in Q["x6"]["choix"]])
nb = math.ceil(AC / RA["plaque"])
V.ok(nb == 4 and 3 * RA["plaque"] < AC and round((AC - 3 * RA["plaque"]) * 1000) == 8, f"x7 : {AC:.3f} ÷ 1,5 = {AC / 1.5:.4f} → 4 bandes ; 3 bandes : 8 mm de moins")
V.saisies(Q["x7"], nb)
V.cle(Q["x8"], [True, False, True, False, True])
V.ok(dans_cours("**sans calculatrice**", "toutes les cases remplies", "commencer par l'exercice le plus sûr", "conclure par une phrase"),
     "x8 : chaque verdict s'appuie sur la check-list du cours")
V.fin()
