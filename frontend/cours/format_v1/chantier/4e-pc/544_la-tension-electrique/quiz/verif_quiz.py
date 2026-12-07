# -*- coding: utf-8 -*-
"""Vérifications du quiz « La tension électrique » (notion 544) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
Calculs exacts (Fraction) : conversions, loi d'additivité, loi d'égalité, tension nominale ; modèle d'un circuit
série avec une lampe grillée ; branchement des voltmètres (borne V côté +) relu dans le code des figures ; énoncés sans
réponse ; données absentes du cours, des exercices et de la fiche ; aucune réponse donnée avant sa question.
"""
import inspect
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
ICI = Path(__file__).resolve().parent
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_546.txt", "exercices.txt", "fiche_484.txt")).lower()
SEUIL_DANGER = 24          # « quelques dizaines de volts » : au-delà, une tension peut être dangereuse


def texte(*ids):
    return "\n".join(str(Q[i].get(c, "")) for i in ids for c in ("enonce", "choix", "etapes", "gauche", "droite", "explication"))


def code(fonction):
    return inspect.getsource(fonction)


V.titre("structure")
V.structure()
V.ok(not any("brevet" in texte(i).lower() for i in Q), "jamais le mot « brevet »")
vf = [Q[i]["reponse"] for i in Q if Q[i]["type"] == "vf"]
V.ok(sorted(vf) == [False, False, True, True], f"vrai/faux : 2 vrais et 2 faux ({vf})")
grilles = [tuple(Q[i]["bonnes"]) for i in Q if Q[i]["type"] == "multi"]
V.ok(len(set(grilles)) == len(grilles), f"grilles des questions à cocher toutes différentes ({grilles})")
V.ok({Q[i]["type"] for i in Q} == {"qcm", "vf", "associer", "ordre", "multi", "saisie"}, "les six types de questions")
for i in Q:
    e = Q[i]["explication"]
    if Q[i]["type"] == "multi":
        V.ok(e.split("::: resultat")[1].strip().startswith("Vraies :"), f"{i} : résultat qui commence par « Vraies : »")
    V.ok(bool(re.search(r"^1\. \*\*", e, re.M)) and "\n2. **" in e and "\n3. **" in e and "::: attention Erreur fréquente" in e,
         f"{i} : correction 1. / 2. / 3., résultat, erreur fréquente")
    V.ok(Q[i].get("figure_corrige") in FIG and "(figure)" in e, f"{i} : figure de correction annoncée")
P = V.QUIZ["parties"]
EXO = V.QUIZ["quiz"][3]
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D D E E E A A A")
ordre = [P.index(q["partie"]) for q in EXO["questions"]]
V.ok(ordre == sorted(ordre) and set(ordre) == set(range(6)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({ordre})")
V.ok(EXO["duree"] == 25 and len(EXO["questions"]) == 8, "épreuve : 25 min, 8 questions")
for b, bloc in enumerate(V.QUIZ["quiz"][:3], 1):
    n = "".join(q["niveau"][0] for q in bloc["questions"])
    V.ok(n == ("DDEEA" if b == 1 else "DEEEA"), f"quiz {b} : niveaux {n}")
    V.ok({q["partie"] for q in bloc["questions"]} == set(bloc["parties"]), f"quiz {b} : toutes ses parties ont une question")
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "découpage des parties [0:2] [2:4] [4:6]")
cours = (ICI.parent / "cours_546.txt").read_text(encoding="utf-8")
V.ok(all(re.search(r"^## [IVX]+\. " + re.escape(p) + "$", cours, re.M) for p in P), "parties = titres du cours")

V.titre("figures : énoncés sans réponse")
for nom in ("a3_enonce", "a4_enonce", "a5_enonce", "b5_enonce", "x_contexte"):
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
for nom in FIG:
    if nom.endswith("_corrige"):
        V.ok(vert(FIG[nom]), f"{nom} : réponse en vert")
V.ok(FIG["a4_enonce"].count("{?}") == 2 and "$0$ V" not in FIG["a4_enonce"], "a4 : les deux voltmètres affichent ?")
V.ok("grillée" not in FIG["a5_enonce"] and "V}" not in FIG["a5_enonce"].replace("$5$ V}", ""), "a5 : ni lampe grillée ni tension de lampe dessinée")
V.ok(FIG["b5_enonce"].count("$10$ V") == 1 and "$5$ V" not in FIG["b5_enonce"], "b5 : seule la tension du générateur est donnée")
V.ok(not any(m in FIG["x_contexte"] for m in ("$3$ V", "$0$ V", "dérivation", "{V}")), "contexte : ni tension de lampe ni voltmètre")

V.titre("figures : branchement des voltmètres et des piles")
V.ok('dip(0, 0, 0, H, "pile")' in code(FM.moteur1) and "voltmetre_sur(W, 1.7, 0.3, 1.1)" in code(FM.moteur1),
     "a1 : borne + en haut, voltmètre en dérivation, COM en bas (côté −)")
V.ok('dip(0, 0, 0, H, "pile")' in code(FM.inverse3) and 'None, False, "otInk")' in code(FM.inverse3),
     "a3 : COM en haut, du côté de la borne + : bornes inversées, affichage négatif")
s4 = code(FM.ouvert4)
V.ok('dip(0, 0, 0, H, "pile")' in s4 and 'dip(0, H, W, H, "K")' in s4 and "voltmetre_h(0.75, 2.25, H, 0.9, vK, col)" in s4
     and 'voltmetre_sur(W, 1.7, 0.3, 1.1, vL, "$V_2$", True, col)' in s4,
     "a4 : interrupteur ouvert ; V1 aux bornes de K (COM à droite, côté −) ; V2 aux bornes de la lampe (COM en bas)")
sm = code(FM.maison)
V.ok('dip(0, 0, 0, H, "pile")' in sm and 'dip(XA, H, 3.2, H, "Kf")' in sm and sm.count('"L"') == 4,
     "maison : bloc borne + en haut, K fermé puis L2, L3, L4 en série ; L1 en dérivation")
V.ok("voltmetre_sur(XA, 1.8, 0.4, 0.9)" in str(FIG.get("x1_corrige", "")) or "COM" in FIG["x1_corrige"], "x1 : voltmètre dessiné aux bornes de L1")
V.ok("COM" in FIG["x2_corrige"] and "$0$ V" in FIG["x2_corrige"], "x2 : voltmètre aux bornes de K, 0 V")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
V.cle(Q["a1"], [True, False, False, False])
V.ok(F(750, 1000) == F(75, 100), "a2 : 750 mV = 0,75 V")
V.vf(Q["a2"], F(750, 1000) == F(75, 100))
U3 = abs(F(-327, 100))
V.ok(U3 == F(327, 100) and 20 - U3 == F(1673, 100) and 20 + U3 == F(2327, 100), "a3 : |−3,27| = 3,27 V ; refusées 16,73 et 23,27")
V.saisies(Q["a3"], U3)


def serie_tensions(UG, coupe):
    """Circuit série dont un élément est ouvert (indice coupe) : aucun courant, U = UG aux bornes de l'élément ouvert."""
    return lambda k: UG if k == coupe else 0


tens4 = serie_tensions(8, "K")
V.ok((tens4("K"), tens4("L")) == FM.TENSIONS["a4"][1:], "a4 : K ouvert : U_K = 8 V, U_L = 0 V")
V.cle(Q["a4"], [(tens4("K"), tens4("L")) == (8, 0), (tens4("K"), tens4("L")) == (0, 8), False, False])
tens5 = serie_tensions(5, 2)
mes5 = tuple(tens5(k) for k in (1, 2, 3))
V.ok(mes5 == (0, 5, 0) == FM.TENSIONS["a5"][1:], "a5 : lampe 2 ouverte : 0 V, 5 V, 0 V")
grillee = [k for k, u in zip((1, 2, 3), mes5) if u == 5]
V.cle(Q["a5"], [grillee == [2], grillee == [1, 3], True, True, False])

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
UG1 = F(72, 10)
V.ok(UG1 / 3 == F(24, 10) and UG1 * 3 == F(216, 10) and UG1 / 2 == F(36, 10) and FM.TENSIONS["b1"] == (7.2, 2.4),
     "b1 : 7,2 / 3 = 2,4 V ; distracteurs 21,6 et 3,6")
V.cle(Q["b1"], [UG1 / 3 == F(24, 10), UG1 / 3 == UG1, UG1 / 3 == UG1 * 3, UG1 / 3 == UG1 / 2])
UM = 9 - F(56, 10)
V.ok(UM == F(34, 10) and 9 + F(56, 10) == F(146, 10) and FM.TENSIONS["b2"] == (9, 5.6, 3.4), "b2 : 9 - 5,6 = 3,4 V ; refusée 14,6")
V.saisies(Q["b2"], UM)
V.vf(Q["b3"], False)
V.ok(FM.TENSIONS["b3"] == (8, 8, 8), "b3 : 8 V aux bornes de chaque lampe en dérivation")
V.ok([g.split(",")[0] for g in Q["b4"]["gauche"]] == ["Les tensions", "Les tensions", "L’intensité", "Les intensités"]
     and Q["b4"]["droite"][0].endswith("U_1 + U_2$") and Q["b4"]["droite"][1].endswith("U_1 = U_2$")
     and "même" in Q["b4"]["droite"][2] and Q["b4"]["droite"][3].endswith("I_1 + I_2$"), "b4 : lois associées dans l'ordre")
U1, Ub = 10, 10
U2 = U3b = F(Ub, 2)
V.ok(FM.TENSIONS["b5"] == (10, U1, U2, U3b) and U2 + U3b == Ub, "b5 : L1 10 V ; L2 = L3 = 5 V")
V.cle(Q["b5"], [U1 == 10, U2 == 10, U2 == U3b == 5, False, Ub == 10])

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [230 > SEUIL_DANGER, False, False, False])
VALS = [3, 36, 230, 25000]
V.ok(VALS == sorted(VALS) and Q["c2"]["droite"] == ["$3$ V", "$36$ V", "$230$ V", "$25~000$ V"], "c2 : tensions associées, croissantes")
V.ok([v < SEUIL_DANGER for v in VALS] == [True, False, False, False], "c2 : seule la pile bouton est sous le seuil de danger")
EN_V = [F(850, 1000), F(9, 10), F(12), F(2, 100) * 1000]
V.ok(EN_V == sorted(EN_V) and [float(v) for v in EN_V] == list(FM.TENSIONS["c3"]), "c3 : 0,85 < 0,9 < 12 < 20 V")
V.ok(Q["c3"]["etapes"] == ["$850$ mV", "$0{,}9$ V", "$12$ V", "$0{,}02$ kV"], "c3 : ordre croissant")
V.vf(Q["c4"], 9 > F(28, 10))
A = F(12, 10)
c5 = {"2": 2 * A, "3": 3 * A, "3r": A + A - A, "5": 5 * A}
V.ok(c5 == {"2": F(24, 10), "3": F(36, 10), "3r": F(12, 10), "5": F(6)} and FM.TENSIONS["c5"] == ((2, 2.4), (3, 3.6), (1, 1.2), (5, 6)),
     "c5 : 2,4 V ; 3,6 V ; 1,2 V ; 6 V")
NOM = F(36, 10)
V.cle(Q["c5"], [c5["3"] == NOM, c5["2"] < NOM, c5["3r"] == NOM, c5["5"] == NOM, True])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], False)
UL = F(9, 3)
V.ok(UL == 3 and FM.TENSIONS["x"][1] == 3, "x3 : 9 / 3 = 3 V")
V.saisies(Q["x3"], UL)
U2x = (9 - F(18, 10)) / 2
V.ok(U2x == F(36, 10) and 2 * U2x + F(18, 10) == 9, "x4 : (9 - 1,8) / 2 = 3,6 V")
V.ok((9 - F(18, 10)) == F(72, 10) and (9 - F(18, 10)) * F(3, 4) == F(54, 10), "x4 : distracteurs 7,2 V et 5,4 V")
V.cle(Q["x4"], [U2x == F(36, 10), U2x == 3, U2x == F(72, 10), U2x == F(54, 10)])
V.cle(Q["x5"], [True, False, False, False])
V.cle(Q["x6"], [9 < SEUIL_DANGER, True, False, 230 > SEUIL_DANGER, F(230, 1000) == 23])
V.ok(F(230, 1000) == F(23, 100), "x6 : 230 V = 0,23 kV")
V.cle(Q["x7"], [6 < 9, 6 == 9, 6 > 9, False])
n8 = F(9) / F(15, 10)
V.ok(n8 == 6 and 9 * F(15, 10) == F(135, 10), "x8 : 9 / 1,5 = 6 lampes ; refusée 13,5")
V.saisies(Q["x8"], n8)

V.titre("révélations")
V.ok("ouvert" not in texte("a1", "a2", "a3") and "$8$" not in texte("a1", "a2", "a3"), "a4 : rien sur l'interrupteur ouvert avant")
V.ok("grillée" not in texte("a1", "a2", "a3", "a4") + FIG["a4_corrige"], "a5 : lampe grillée non évoquée avant")
V.ok("3{,}4" not in texte("b1") and "$5$ V" not in texte("b1", "b2", "b3", "b4") + FIG["b3_corrige"] + FIG["b4_corrige"],
     "b2, b5 : réponses absentes avant")
V.ok("0{,}85" not in texte("c1", "c2") + FIG["c1_corrige"] + FIG["c2_corrige"] and "$20$ V" not in texte("c1", "c2"),
     "c3 : conversions absentes avant")
V.ok("3{,}6" not in texte("c1", "c2", "c3", "c4") + FIG["c4_corrige"], "c5 : 3,6 V absent avant")
V.ok("$3$ V" not in texte("x1", "x2") + FIG["x1_corrige"] + FIG["x2_corrige"], "x3 : 3 V absent avant")
V.ok("3{,}6" not in texte("x1", "x2", "x3") + FIG["x3_corrige"], "x4 : 3,6 V absent avant")
V.ok("sous-tension" not in texte("x1", "x2", "x3", "x4", "x5", "x6"), "x7 : sous-tension absente avant")
V.ok("6$ lampes" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"), "x8 : 6 lampes absent avant")

V.titre("données nouvelles")
for jeton in ("750", "3{,}27", "7{,}2", "2{,}4", "5{,}6", "3{,}4", "36", "25~000", "850", "0{,}02", "2{,}8", "1{,}2", "3{,}6",
              "1{,}8", "poupée", "trottinette", "montre", "caténaire", "accus rechargeables", "usb", "radiocommandé", "rallonge"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des exercices et de la fiche")

V.fin()
