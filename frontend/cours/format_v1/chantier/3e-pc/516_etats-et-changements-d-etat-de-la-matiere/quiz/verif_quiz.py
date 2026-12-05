# -*- coding: utf-8 -*-
r"""Vérifications du quiz « États et changements d'état de la matière » (physique-chimie 3e, notion 516).

Chaque clé est recalculée : propriétés des états et modèle particulaire relus dans le cours, nom de chaque changement
d'état déduit de (départ, arrivée), sens chauffer / refroidir, paliers et durées lus sur les points des courbes,
courbe de chauffage de l'eau recalculée à partir des énergies, masses et volumes (× 1,09), état de l'azote à chaque
température par comparaison au tableau, masse et volume de gaz. Particules des schémas comptées et placées dans les
ballons. Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert, largeurs, données absentes du cours,
des exercices et de la fiche.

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
COURS = (DOSSIER / "cours_518.txt").read_text(encoding="utf-8").replace(" ", " ")
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_518.txt", "exercices.txt", "fiche_456.txt")).replace(" ", " ")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(m in COURS for m in morceaux)


NOMS = {("s", "l"): "fusion", ("l", "s"): "solidification", ("l", "g"): "vaporisation", ("g", "l"): "liquéfaction",
        ("s", "g"): "sublimation", ("g", "s"): "condensation"}
CHAUFFER = {n for (a, b), n in NOMS.items() if "slg".index(b) > "slg".index(a)}


def etat(theta, fusion, ebullition):
    return "solide" if theta < fusion else ("liquide" if theta < ebullition else "gaz")


def paliers(pts):
    return [(t0, t1, y0) for (t0, y0), (t1, y1) in zip(pts, pts[1:]) if y0 == y1]


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[0], PP[1], PP[2], PP[3], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, tableau de l'azote en figure de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a4", "c1", "c2"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : a4, c1, c2")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("otGreen" not in FIG["x_contexte"], "contexte : tableau sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui)[eè]m?e? (réponse|choix|proposition)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("sirop", "parfum", "pompe", "étain", "lunettes", "naphtaline", "bonhomme", "étagère", "semaine", "15 °C", "120",
            "-30", "130", "130{,}8", "600", "654", "Noé", "azote", "Hugo", "-210", "-196", "808", "0{,}25", "202", "175", "700",
            "-200", "-215", "-205", "-100", "crème", "isotherme"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Inès"), "contrôle du balayage : « Inès » (exercice 6633) est bien trouvée")

# ================================================================== quiz 1
V.titre("Quiz 1 : les états de la matière et le modèle particulaire")
A1 = D["a1"]
(wv, hv), (wb, hb) = A1["verre"], A1["bol"]
V.ok(abs(wv * hv - wb * hb) < 1e-12 and A1["V"] == 250, "a1 : sur le schéma, même aire de liquide dans le verre et dans le bol (250 mL)")
V.ok(dans_cours("À l’état **liquide**, la matière a un volume propre mais **pas de forme propre**"), "cours : liquide = volume propre, pas de forme propre")
V.cle(Q["a1"], [c.startswith("Sa forme seulement") for c in Q["a1"]["choix"]])
V.ok(dans_cours("elle occupe tout l’espace disponible"), "cours : un gaz occupe tout l'espace disponible")
V.ok(len(MF.PARFUM) >= 12 and all(0 < x < 4.6 and 0 < y < 2.4 for x, y in MF.PARFUM), "a2 : points de parfum répartis dans toute la pièce")
V.vf(Q["a2"], True)
V.ok(dans_cours("particules **éloignées** les unes des autres", "elles glissent les unes sur les autres", "elles vibrent sur place",
                "les particules du liquide se touchent déjà"), "a3 : les quatre explications sont celles du cours")
V.ok(Q["a3"]["gauche"][0].startswith("Un gaz") and "éloignées" in Q["a3"]["droite"][0] and "rangées" in Q["a3"]["droite"][1]
     and "glissent" in Q["a3"]["droite"][2] and "se touchent" in Q["a3"]["droite"][3], "a3 : paires propriété → explication")
av, ap = MF.BALLON_AVANT, MF.BALLON_APRES
V.ok(len(av) == 8 and len(ap) == 16 and ap[:8] == av, "a4 : 8 particules avant, 16 après (les 8 premières gardées)")
V.ok(all(math.hypot(x, y) + 0.09 < MF.R_BALLON for x, y in ap), "a4 : toutes les particules sont dans le ballon")
dmin = lambda pts: min(math.hypot(p[0] - q[0], p[1] - q[1]) for i, p in enumerate(pts) for q in pts[i + 1:])  # noqa: E731
V.ok(dmin(ap) >= 0.18, f"a4 : particules sans chevauchement (écart minimal {dmin(ap):.2f} cm)")
V.ok("otGreen" not in FIG["a4_enonce"], "a4 : figure d'énoncé sans vert")
V.cle(Q["a4"], [c.startswith("Plus de particules") for c in Q["a4"]["choix"]])
V.cle(Q["a5"], [True, False, True, False, True])
V.ok(dans_cours("ce sont les **mêmes particules**", "particules **rapprochées** mais **désordonnées**"), "a5 : appui du cours (mêmes particules, liquide rapproché)")

# ================================================================== quiz 2
V.titre("Quiz 2 : les six changements d'état")
V.cle(Q["b1"], [c == "La " + NOMS[("l", "s")] for c in Q["b1"]["choix"]])
sens_b2 = [("g", "l"), ("s", "g"), ("g", "s"), ("s", "l")]
V.ok([NOMS[s].capitalize() for s in sens_b2] == Q["b2"]["droite"], "b2 : buée g→l, naphtaline s→g, cristaux g→s, neige s→l")
V.ok(len(set(Q["b2"]["droite"])) == 4, "b2 : quatre noms différents")
V.ok(dans_cours("En physique-chimie, le passage du gaz au **liquide** s’appelle **liquéfaction**"), "cours : gaz → liquide = liquéfaction")
V.vf(Q["b3"], NOMS[("g", "l")] == "condensation")
noms_b4 = [c.split(" ", 1)[1] for c in Q["b4"]["choix"]]
V.ok(CHAUFFER == {"fusion", "vaporisation", "sublimation"}, "b4 : vers le gaz → chauffer (fusion, vaporisation, sublimation)")
V.cle(Q["b4"], [n in CHAUFFER for n in noms_b4])
V.ok(dans_cours("l’**évaporation** est lente, se produit à **toute température**", "l’**ébullition** est rapide"), "cours : évaporation / ébullition")
V.cle(Q["b5"], [c.startswith("Deux vaporisations : une ébullition dans la casserole") for c in Q["b5"]["choix"]])

# ================================================================== quiz 3
V.titre("Quiz 3 : corps pur, mélange et conservation")
p1 = paliers(D["c1"])
V.ok(p1 == [(5, 14, 15)] and D["c1"][0][1] > 15 > D["c1"][-1][1], "c1 : un seul palier, à 15 °C, de 5 à 14 min, en refroidissant")
V.ok(14 - 5 == 9 and "$9$ minutes" in Q["c1"]["choix"][1], "c1 : le piège « mélange » cite bien la durée du palier (9 min)")
V.cle(Q["c1"], [c.startswith("C’est un corps pur, qui se solidifie à $15$") for c in Q["c1"]["choix"]])
p2 = paliers(D["c2"])
V.ok(p2 == [(4, 12, 120)] and D["c2"][0][1] < 120 < D["c2"][-1][1], "c2 : un palier à 120 °C, de 4 à 12 min, en chauffant (fusion)")
pentes = [(y1 - y0) / (t1 - t0) for (t0, y0), (t1, y1) in zip(D["c2"], D["c2"][1:]) if y1 != y0]
V.ok(all(abs(p - 9) < 1e-12 for p in pentes), "c2 : chauffage régulier, 9 °C/min avant et après le palier")
V.ok("otGreen" not in FIG["c1_enonce"] and "otGreen" not in FIG["c2_enonce"], "c1, c2 : courbes d'énoncé sans vert")
V.saisies(Q["c2"], p2[0][1] - p2[0][0])

E = D["eau"]
pts = MF.C3
q = [E["c_glace"] * 30, E["L_fus"], E["c_eau"] * 100, E["L_vap"], E["c_vap"] * 30]
cum = [sum(q[:k]) * E["duree"] / sum(q) for k in range(6)]
V.ok([th for _, th in pts] == [-30, 0, 0, 100, 100, 130] and all(abs(t - c) < 0.006 for (t, _), c in zip(pts, cum)),
     "c3 : courbe à l'échelle des énergies (glace, fusion, eau, ébullition, vapeur)")
e3 = Q["c3"]["etapes"]
V.ok("$-30$ °C à $0$ °C" in e3[0] and "fond à $0$" in e3[1] and "$0$ °C à $100$ °C" in e3[2] and "bout à $100$" in e3[3]
     and "au-dessus de $100$" in e3[4], "c3 : ordre glace, fusion, eau, ébullition, vapeur")

C4 = D["c4"]
vg = Fr(C4["m"]) * Fr("1.09")
V.ok(vg == Fr("130.8") and C4["m"] < vg, "c4 : 120 g de glace = 130,8 mL ; eau liquide 120 mL < 130,8 mL ; masse conservée")
V.vf(Q["c4"], C4["m"] < vg)
V.saisies(Q["c5"], Fr(D["c5"]["V"]) * Fr("1.09"))
V.ok(round(600 / 1.09) == 550, "c5 : l'erreur « diviser par 1,09 » donne environ 550 mL (refusée)")

# ================================================================== épreuve
V.titre("Épreuve : la glace minute du chef Hugo")
AZ = D["azote"]
V.ok(AZ["fusion"] < AZ["ebullition"] < AZ["cuisine"], "azote : fusion −210 °C < ébullition −196 °C < cuisine 20 °C")
V.ok("$-210$" in FIG["x_contexte"] and "$-196$" in FIG["x_contexte"] and "$808$" in FIG["x_contexte"] and "$700$" in FIG["x_contexte"],
     "contexte : le tableau donne les valeurs utilisées")
V.ok(abs(0.808 * 1000 / 28.0 * 0.08206 * 293.15 - 693) < 5, "contexte : 808 g d'azote (28 g/mol) à 20 °C occupent environ 690 L, soit « environ 700 L »")
V.cle(Q["x1"], [c.startswith("Son volume, mais pas sa forme") for c in Q["x1"]["choix"]])
V.ok(dans_cours("La vapeur d’eau est invisible"), "x2 : cours, un gaz (la vapeur) est invisible")
V.vf(Q["x2"], False)
V.cle(Q["x3"], [c.startswith("Des particules éloignées et désordonnées") for c in Q["x3"]["choix"]])
sens_x4 = [("l", "g"), ("l", "s"), ("g", "s"), ("s", "l")]
V.ok([NOMS[s].capitalize() for s in sens_x4] == Q["x4"]["droite"], "x4 : azote l→g, crème l→s, givre g→s, glace s→l")
V.cle(Q["x5"], [c.lower() == etat(-200, AZ["fusion"], AZ["ebullition"]) for c in Q["x5"]["choix"]])
V.ok(etat(-215, -210, -196) == "solide" and etat(-205, -210, -196) == "liquide" and etat(-100, -210, -196) == "gaz",
     "x6 : −215 °C solide, −205 °C liquide, −100 °C gaz")
V.cle(Q["x6"], [etat(-215, AZ["fusion"], AZ["ebullition"]) == "solide", etat(-205, AZ["fusion"], AZ["ebullition"]) == "liquide",
                True, etat(-100, AZ["fusion"], AZ["ebullition"]) == "liquide", False])
m = Fr(str(AZ["V_verse"])) * AZ["masse_L"]
V.ok(m == 202, "x7 : 0,25 × 808 = 202 g, masse conservée par la vaporisation")
V.saisies(Q["x7"], m)
V.ok(Fr(str(AZ["V_verse"])) * AZ["V_gaz_L"] == 175, "x8 : 0,25 × 700 = 175 L de gaz")
V.cle(Q["x8"], [c.startswith("La masse reste $202$ g") for c in Q["x8"]["choix"]])
V.fin()
