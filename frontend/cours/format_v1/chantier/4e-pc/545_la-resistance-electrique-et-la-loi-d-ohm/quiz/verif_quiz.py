# -*- coding: utf-8 -*-
"""Vérifications du quiz « La résistance électrique et la loi d'Ohm » (notion 545) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
Calculs exacts (Fraction) : conversions, loi d'Ohm sous ses trois formes, proportionnalité, résistances de protection
et d'adaptation ; code des anneaux de couleur relu dans les figures ; branchements (ampèremètre COM en aval, voltmètre
COM côté −, DEL passante ou bloquante) relus dans le code des figures ; énoncés sans réponse ; données absentes du
cours, des exercices et de la fiche ; aucune réponse donnée avant sa question.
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
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_547.txt", "exercices.txt", "fiche_485.txt")).lower()
SEUIL = F(30, 1000)          # 30 mA : seuil de danger du cours
CODE = {"noir": 0, "brun": 1, "rouge": 2, "orange": 3, "jaune": 4, "vert": 5, "bleu": 6, "violet": 7, "gris": 8, "blanc": 9}


def texte(*ids):
    return "\n".join(str(Q[i].get(c, "")) for i in ids for c in ("enonce", "choix", "etapes", "gauche", "droite", "explication"))


def code(fonction):
    return inspect.getsource(fonction)


def anneaux(b):
    return (10 * CODE[b[0]] + CODE[b[1]]) * 10 ** CODE[b[2]]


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
    V.ok(not re.search(r"(première|deuxième|troisième|quatrième|dernière) (réponse|proposition|affirmation)", e), f"{i} : aucun choix cité par sa place")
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
cours = (ICI.parent / "cours_547.txt").read_text(encoding="utf-8")
V.ok(all(re.search(r"^## [IVX]+\. " + re.escape(p) + "$", cours, re.M) for p in P), "parties = titres du cours")

V.titre("figures : énoncés sans réponse")
ENONCES = ("a1_enonce", "a3_enonce", "a5_enonce", "b2_enonce", "b3_enonce", "b5_enonce", "c2_enonce", "c5_enonce",
           "x_contexte", "x2_enonce", "x4_enonce", "x7_enonce")
for nom in ENONCES:
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
for nom in FIG:
    if nom.endswith("_corrige"):
        V.ok(vert(FIG[nom]), f"{nom} : réponse en vert")
V.ok("{?}" in FIG["a1_enonce"] and "0{,}10" not in FIG["a1_enonce"] and "allumee" not in code(FM.position)
     and FIG["a1_enonce"].count("otOrange,line width=0.9pt") == 0, "a1 : ampèremètre B affiche ?, lampes non dessinées allumées")
V.ok("3{,}30" not in FIG["a5_enonce"] and "20 k" not in FIG["a5_enonce"], "a5 : ni la valeur ni le bon calibre")
V.ok("9{,}9" not in FIG["c2_enonce"] and "{?}" in FIG["c2_enonce"], "c2 : le voltmètre affiche ?")
V.ok("10~\\Omega" not in FIG["x7_enonce"] and "3{,}0$ V" not in FIG["x7_enonce"], "x7 : ni R ni U_R")
V.ok(not any(m in FIG["x_contexte"] for m in ("360", "1{,}8", "20$ mA", "0{,}360")), "contexte : ni valeur de R, ni tension de la DEL, ni intensité")
V.ok("axis cs:10" not in FIG["x4_enonce"], "x4 : aucune lecture tracée dans l'énoncé")
V.ok("10~\\Omega" not in FIG["x2_enonce"] and "360~" not in FIG["x2_enonce"], "x2 : l'énoncé montre l'affichage, pas la conversion")

V.titre("figures : anneaux, branchements, sens des DEL")
V.ok(anneaux(FM.BANDES["a3"]) == 6800, "a3 : bleu, gris, rouge = 68 × 100 = 6 800 Ω")
V.ok(anneaux(FM.BANDES["a5"]) == 3300 == round(FM.VALEURS["a5"] * 1000), "a5 : orange, orange, rouge = 3 300 Ω = 3,30 kΩ")
V.ok(anneaux(FM.BANDES["x2"]) == 360, "x2 : orange, bleu, brun = 36 × 10 = 360 Ω")
sp = code(FM.position)
V.ok('dip(x0, 0, x0, H, "pile")' in sp and "amp(x0 + 0.6, x0 + 1.8, 0, val, haut=False, sens=-1)" in sp,
     "a2 : borne + en haut, courant vers la gauche sur le fil du bas : COM à gauche (en aval)")
sm = code(FM._c.montage)
V.ok("gen_reglable(0, 0, H)" in sm and "amp(0, 1.6, H, val_A)" in sm and "voltmetre_sur(W, H - 0.25, 0.25, 1.1, val_V, True, col_V)" in sm,
     "montages b3, c2 : ampèremètre en série (COM en aval), voltmètre en dérivation, COM en bas (côté −)")
V.ok('dip(W, 0, W, H, "DEL", cote=-1)' in code(FM.del_inverse), "b2 : triangle tourné vers la borne + : sens bloquant")
sv = code(FM.veilleuse)
V.ok('dip(0, 0, 0, H, "pile")' in sv and 'dip(W, H, W, 0, "DEL", cote=1)' in sv, "veilleuse : DEL dans le sens passant (+ en haut, triangle vers le bas)")
V.ok('dip(W, H, W, 0, "DEL", cote=1)' in code(FM._c.del_circuit), "b1 : DEL du cours dans le sens passant")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
IA, IB = F(25, 100), F(10, 100)
V.ok((float(IA), float(IB)) == FM.VALEURS["a1"], "a1 : 0,25 A puis 0,10 A")
V.cle(Q["a1"], [0 < v < IA for v in (IB, IA, F(40, 100), F(0))])
V.vf(Q["a2"], False)          # en série, l'intensité est la même partout : la place de R ne change rien
R3 = F(68, 10) * 1000
V.ok(R3 == 6800 and F(68, 10) * 10 == 68 and F(68, 10) * 100 == 680, "a3 : 6,8 kΩ = 6 800 Ω ; refusées 68 et 680")
V.saisies(Q["a3"], R3)
V.ok(Q["a4"]["etapes"][0].startswith("Ouvrir") and "zone" in Q["a4"]["etapes"][1] and "COM" in Q["a4"]["etapes"][2]
     and Q["a4"]["etapes"][3].startswith("Lire"), "a4 : retirer, régler, brancher, lire")
R5, CAL2, CAL20 = 3300, 2000, 20000
V.cle(Q["a5"], [R5 > CAL2, R5 == 1, CAL2 < R5 <= CAL20, False, True])

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], False)          # DEL bloquante : aucun courant
k3 = F(48, 16)
U3 = 4 * k3
V.ok(k3 == 3 and U3 == 12 and FM.VALEURS["b3"] == (16, 4.0, 48, 12), "b3 : 48 = 3 × 16, donc U = 3 × 4,0 = 12 V")
V.ok(4 + 48 == 52 and 4 * 48 == 192, "b3 : distracteurs 52 et 192")
V.saisies(Q["b3"], U3)
V.ok(all(F(str(u)) / (F(i) / 1000) == 250 for i, u in FM.VALEURS["b4"][1:]), "b4 : la droite tracée est celle d'une résistance de 250 Ω")
V.ok(Q["b4"]["droite"][0].startswith("L’intensité") and Q["b4"]["droite"][1].startswith("La tension")
     and "origine" in Q["b4"]["droite"][2] and "résistance" in Q["b4"]["droite"][3], "b4 : associations dans l'ordre")
quot = [F(str(u)) / (F(i) / 1000) for i, u in FM.VALEURS["b5"][1:]]
V.ok(quot == [20, 30, 40], f"b5 : U ÷ I = {quot}")
prop = len(set(quot)) == 1
V.cle(Q["b5"], [not prop, not prop, prop, prop, not prop])

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [True, False, False, False])
U2 = 330 * F(30, 1000)
V.ok(U2 == F(99, 10) and 330 * 30 == 9900 and F(330, 30) == 11, "c2 : U = 330 × 0,030 = 9,9 V ; refusées 9 900 et 11")
V.saisies(Q["c2"], U2)
R3c = F(81, 10) / F(27, 1000)
V.ok(R3c == 300 and F(81, 10) / 27 == F(3, 10) and F(81, 10) * 27 == F(2187, 10) and F(81, 10) * F(27, 1000) == F(2187, 10000),
     "c3 : R = 8,1 ÷ 0,027 = 300 Ω ; distracteurs 0,3 ; 218,7 ; 0,2187")
V.cle(Q["c3"], [v == R3c for v in (F(300), F(3, 10), F(2187, 10), F(2187, 10000))])
I4 = F(230, 25)
V.ok(I4 == F(92, 10), "c4 : I = 230 ÷ 25 = 9,2 A")
V.vf(Q["c4"], I4 == F(92, 10))
Im, Is, Ib = F(230, 1000), F(230, 23000), F(12, 1000)
V.ok((Im, Is, Ib) == (F(230, 1000), F(10, 1000), F(12, 1000)), "c5 : 230 mA, 10 mA, 12 mA")
V.cle(Q["c5"], [Im == F(230, 1000), Is == F(10, 1000), 1000 > 23000, Ib == F(12, 1000), Im < SEUIL])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [True, False, False, False])
Rx = F(360, 1000) * 1000
V.ok(Rx == 360 == anneaux(FM.BANDES["x2"]), "x2 : 0,360 kΩ = 360 Ω, cohérent avec les anneaux")
V.vf(Q["x2"], Rx == 360)
V.cle(Q["x3"], [True, False, False, False])
V.ok(all(F(str(u)) / (F(i) / 1000) == Rx for i, u in FM.VALEURS["x4"][1:]), "x4 : la caractéristique tracée est celle de 360 Ω")
U4 = Rx * F(10, 1000)
V.ok(U4 == F(36, 10), "x4 : U = 360 × 0,010 = 3,6 V")
V.cle(Q["x4"], [v == U4 for v in (F(36, 10), F(10), F(18, 10), F(36))])
UR = 9 - F(18, 10)
I5 = UR / Rx
V.ok(UR == F(72, 10) and I5 == F(20, 1000) and Rx * UR == F(2592) and Rx / UR == 50, "x5 : I = 7,2 ÷ 360 = 0,020 A = 20 mA ; refusées 2 592 et 50")
V.saisies(Q["x5"], I5 * 1000)
R6 = (9 - 3) / F(15, 1000)
V.ok(R6 == 400 and 9 / F(15, 1000) == 600 and 3 / F(15, 1000) == 200 and F(6, 15) == F(4, 10) and 6 * 15 == 90,
     "x6 : R = 6,0 ÷ 0,015 = 400 Ω ; refusées 600, 200, 0,4 et 90")
V.saisies(Q["x6"], R6)
R7 = (9 - 6) / F(30, 100)
V.ok(R7 == 10 and 9 / F(30, 100) == 30 and 6 / F(30, 100) == 20 and F(30, 100) / 3 == F(1, 10), "x7 : R = 3,0 ÷ 0,30 = 10 Ω")
V.cle(Q["x7"], [v == R7 for v in (F(10), F(30), F(20), F(1, 10))])
V.cle(Q["x8"], [False, 9 > 6, True, True, False])

V.titre("révélations")
V.ok("dépasse" not in texte("a1", "a2", "a3", "a4") + FIG["a4_corrige"], "a5 : dépassement du calibre non évoqué avant")
V.ok("bloquant" not in texte("b1") + FIG["b1_corrige"], "b2 : sens bloquant non évoqué avant")
V.ok("$12$" not in texte("b1", "b2") + FIG["b1_corrige"] + FIG["b2_corrige"], "b3 : 12 V absent avant")
V.ok("filament" not in texte("b1", "b2", "b3", "b4") + FIG["b4_corrige"], "b5 : la lampe n'est pas évoquée avant")
V.ok("9{,}9" not in texte("c1") and "$300" not in texte("c1", "c2") + FIG["c2_corrige"], "c2, c3 : réponses absentes avant")
V.ok("9{,}2" not in texte("c1", "c2", "c3") and "230$ mA" not in texte("c1", "c2", "c3", "c4") + FIG["c4_corrige"], "c4, c5 : réponses absentes avant")
V.ok("360" not in EXO["contexte"] + texte("x1") + FIG["x1_corrige"], "x2 : 360 Ω absent avant")
V.ok("3{,}6" not in texte("x1", "x2", "x3") + FIG["x2_corrige"] + FIG["x3_corrige"], "x4 : 3,6 V absent avant")
V.ok("20$ mA" not in texte("x1", "x2", "x3", "x4") + FIG["x4_corrige"], "x5 : 20 mA absent avant")
V.ok("400~" not in texte("x1", "x2", "x3", "x4", "x5") + FIG["x5_corrige"], "x6 : 400 Ω absent avant")
V.ok("10~\\Omega" not in texte("x1", "x2", "x3", "x4", "x5", "x6") + FIG["x6_corrige"], "x7 : 10 Ω absent avant")
V.ok("Joule" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"), "x8 : effet Joule non évoqué avant")

V.titre("données nouvelles")
for jeton in ("6{,}8", "3{,}30", "0{,}16", "0{,}25", "330", "8{,}1", "9{,}9", "9{,}2", "23~000", "360", "veilleuse", "malo",
              "$25~\\omega", "48", "16$ mA", "batterie de $12$", "0{,}2187", "218{,}7"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des exercices et de la fiche")

V.fin()
