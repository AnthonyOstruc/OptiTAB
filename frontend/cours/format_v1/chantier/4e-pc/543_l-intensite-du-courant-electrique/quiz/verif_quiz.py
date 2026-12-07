# -*- coding: utf-8 -*-
"""Vérifications du quiz « L'intensité du courant électrique » (notion 543) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
Calculs exacts (Fraction) : conversions A ↔ mA, loi d'unicité, loi des nœuds, fusible ; modèle logique de la diode en
série et des calibres ; orientation des piles et ordre des dipôles relus dans le code des figures ; énoncés sans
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
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_545.txt", "exercices.txt", "fiche_483.txt")).lower()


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
V.ok(ordre == sorted(ordre) and set(ordre) == set(range(7)), f"épreuve : parties dans l'ordre du cours, toutes présentes ({ordre})")
V.ok(EXO["duree"] == 25 and len(EXO["questions"]) == 8, "épreuve : 25 min, 8 questions")
for b, bloc in enumerate(V.QUIZ["quiz"][:3], 1):
    n = "".join(q["niveau"][0] for q in bloc["questions"])
    V.ok(n == ("DDEEA" if b == 1 else "DEEEA"), f"quiz {b} : niveaux {n}")
    V.ok({q["partie"] for q in bloc["questions"]} == set(bloc["parties"]), f"quiz {b} : toutes ses parties ont une question")
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:7]], "découpage des parties [0:2] [2:4] [4:7]")
cours = (ICI.parent / "cours_545.txt").read_text(encoding="utf-8")
V.ok(all(re.search(r"^## [IVX]+\. " + re.escape(p) + "$", cours, re.M) for p in P), "parties = titres du cours")

V.titre("figures : énoncés sans réponse")
ENONCES = ["a1_enonce", "a3_enonce", "a4_enonce", "a5_enonce", "b1_enonce", "b2_enonce", "b5_enonce",
           "c1_enonce", "c2_enonce", "c3_enonce", "c4_enonce", "c5_enonce", "x_contexte"]
for nom in ENONCES:
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
for nom in FIG:
    if nom.endswith("_corrige"):
        V.ok(vert(FIG[nom]), f"{nom} : réponse en vert")
V.ok("lampe" not in FIG["a1_enonce"], "a1 : le symbole n'est pas nommé")
V.ok(not any(m in FIG["a3_enonce"] for m in ("diode", "pile}", "moteur", "interrupteur")), "a3 : symboles non nommés")
V.ok("otGreen" not in FIG["a4_enonce"] and "courant" not in FIG["a4_enonce"], "a4 : ni numéros d'ordre ni flèches de courant")
V.ok("grillée" not in FIG["b1_enonce"] and "ouvert" not in FIG["b2_enonce"], "b1, b2 : la panne n'est pas dessinée")
V.ok(FIG["c1_enonce"].count("0{,}14") == 1 and "?" in FIG["c1_enonce"], "c1 : seul A1 affiche une valeur, A2 affiche ?")
V.ok("0{,}48" not in FIG["c2_enonce"] and "0{,}52" not in FIG["c3_enonce"], "c2, c3 : intensités cherchées absentes")
V.ok(not any(m in FIG[n] for n in ("c4_enonce", "c5_enonce") for m in ("éteinte", "s’arrête", "allumée", "fusible")),
     "c4, c5 : effet du court-circuit non dessiné")
V.ok("[courant]" not in FIG["c4_enonce"] and "[courant]" not in FIG["c5_enonce"], "c4, c5 : pas de trajet du courant dans l'énoncé")
V.ok(not any(m in FIG["x_contexte"] for m in ("0{,}9", "340", "0{,}34", "0{,}56", "dérivation", "générateur")),
     "contexte : ni valeur ni réponse dessinée")

V.titre("figures : rigueur des circuits")
src4 = code(FM.trajet4)
V.ok('dip(0, H, 0, 0, "pile")' in src4, "a4 : borne + de la pile en bas (second point du dipôle)")
V.ok(all(t in src4 for t in ('dip(0, 0, W, 0, "M")', 'dip(W, 0, W, H, "L"', 'dip(W, H, 0, H, "Kf")')),
     "a4 : depuis la borne + : moteur (bas), lampe (droite), interrupteur (haut)")
src5 = code(FM.ventil5)
V.ok('dip(0, H, 0, 0, "pile") if cor else dip(0, 0, 0, H, "pile")' in src5 and 'dip(0, H, W, H, "DEL")' in src5,
     "a5 : énoncé borne + en haut, diode passante vers la droite ; correction pile retournée")
V.ok("otOrange" not in FIG["a5_corrige"] and "otOrange" in FIG["a5_enonce"], "a5 : la diode bloquante n'émet plus de lumière")
srcc = code(FM.cabane)
V.ok('dip(0, 0, 0, H, "pile")' in srcc and srcc.index('"Kf"') < srcc.index('"F"') < srcc.index('dip(2.5, H, 3.6, H, "A")'),
     "cabane : borne + en haut, puis K, F, A1 dans le sens du courant")
V.ok('dip(XN, H, XN, 1.05, "A") + dip(XN, 1.05, XN, 0, "L"' in srcc, "cabane : A2 en série avec la lampe, dans sa branche")
V.ok('com(3.2, H - 0.25' in srcc and 'com(XN + 0.15, 1.22' in srcc, "cabane : COM du côté où le courant sort de chaque ampèremètre")
src1 = code(FM.serie1)
V.ok('com(0.95, H - 0.25, "north west")' in src1 and 'com(1.95, -0.14, "north east")' in src1,
     "c1 : COM à droite de A1 (courant vers la droite) et à gauche de A2 (courant vers la gauche)")
V.ok(code(FM.pile5).index('dip(0, H, 1.2, H, "F")') > 0 and "xf = 4.2, 2.0, 1.6" in code(FM.pile5),
     "c5 : fusible entre la pile et le fil du court-circuit (x de 0,25 à 0,95 < 1,6)")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)
V.ok(Q["a3"]["droite"] == ["Diode électroluminescente", "Pile", "Moteur", "Interrupteur ouvert"]
     and [k for k, _ in FM.SYM3] == ["DEL", "pile", "M", "K"], "a3 : symboles 1 à 4 = DEL, pile, moteur, interrupteur ouvert")
V.ok(Q["a4"]["etapes"] == ["Le moteur", "La lampe", "L’interrupteur", "La borne $-$ de la pile"], "a4 : moteur, lampe, interrupteur, borne −")


def diode_serie(pile_retournee, diode_retournee):
    """Circuit en série : le courant circule si la diode est passante ; renvoie (circule, sens inversé)."""
    circule = pile_retournee == diode_retournee
    return circule, circule and pile_retournee


c0, s0 = diode_serie(False, False)
c1, _ = diode_serie(True, False)
c2, s2 = diode_serie(True, True)
V.ok(c0 and not s0, "a5 : au départ, la diode est passante")
V.cle(Q["a5"], [not c1, c1 and True, not c1, c1, c2 and s2])

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], True)
V.ok(F(65, 1000) * 1000 == 65, "b3 : 0,065 × 1 000 = 65 mA")
V.saisies(Q["b3"], 65)
V.ok(Q["b4"]["etapes"][0].startswith("Ouvrir") and "série" in Q["b4"]["etapes"][1] and "plus grand" in Q["b4"]["etapes"][2],
     "b4 : ouvrir, brancher en série, grand calibre, puis le plus petit qui convient")
I5 = F(46, 100)
CALIBRES = [F(2, 10), F(2), F(10)]
possibles = [c for c in CALIBRES if c >= I5]
V.ok(I5 * 1000 == 460 and possibles == [F(2), F(10)] and min(possibles) == 2, "b5 : 460 mA ; calibres possibles 2 A et 10 A ; meilleur 2 A")
V.cle(Q["b5"], [I5 * 1000 == 460, F(2, 10) in possibles, F(10) > min(possibles), True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [True, False, False, False])
V.ok(FM.INTENSITES["c1"] == 0.14, "c1 : 0,14 A sur A1 et A2")
I, I1 = F(74, 100), F(26, 100)
V.ok(I - I1 == F(48, 100) and FM.INTENSITES["c2"] == (0.74, 0.26, 0.48), "c2 : 0,74 - 0,26 = 0,48 A")
V.saisies(Q["c2"], I - I1)
i1, i2, i3 = F(27, 100), F(90, 1000), F(16, 100)
V.ok(i1 + i2 + i3 == F(52, 100) and FM.INTENSITES["c3"] == (0.27, 0.09, 0.16, 0.52), "c3 : 0,27 + 0,09 + 0,16 = 0,52 A")
V.ok(90 + i1 + i3 == F(9043, 100) and i1 + F(9, 10) + i3 == F(133, 100), "c3 : refusées 90,43 (sans conversion) et 1,33 (90 mA = 0,9 A)")
V.saisies(Q["c3"], i1 + i2 + i3)
V.vf(Q["c4"], False)
V.cle(Q["c5"], [False, True, True, False, True])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.cle(Q["x3"], [True, False, False, False])
IA1, IL = F(9, 10), F(340, 1000)
V.ok(IL == F(34, 100), "x4 : 340 mA = 0,34 A")
V.saisies(Q["x4"], IL)
V.cle(Q["x5"], [True, False, False, False])
IM = IA1 - IL
V.ok(IM == F(56, 100) and FM.INTENSITES["x"] == (0.9, 0.34, 0.56), "x6 : 0,9 - 0,34 = 0,56 A")
V.ok(340 - IA1 == F(3391, 10) and IA1 + IL == F(124, 100), "x6 : refusées 339,1 et 1,24")
V.saisies(Q["x6"], IM)
ICH = F(75, 100)
I7 = IL + IM + ICH
V.ok(I7 == F(165, 100) and FM.INTENSITES["x7"] == (0.34, 0.56, 0.75, 1.65), "x7 : 0,34 + 0,56 + 0,75 = 1,65 A")
V.cle(Q["x7"], [I7 == F(165, 100), True, False, True, I7 == IA1])
I8 = I7 + F(11, 10)
V.ok(I8 == F(275, 100) and I8 > 2 and FM.INTENSITES["x8"] == (1.65, 1.1, 2.75, 2), "x8 : 1,65 + 1,1 = 2,75 A > 2 A")
V.cle(Q["x8"], [I8 > 2, all(v < 2 for v in (IL, IM, ICH, F(11, 10))) and I8 <= 2, False, False])

V.titre("révélations")
V.ok(not any(m in texte("a1", "a2") + FIG["a1_corrige"] + FIG["a2_corrige"] for m in ("moteur", "diode", "interrupteur")),
     "a1, a2 : aucun dipôle de a3 nommé")
V.ok("65" not in texte("b1", "b2"), "b1, b2 : 65 mA absent avant b3")
V.ok("0{,}48" not in texte("c1") and "0{,}52" not in texte("c1", "c2") + FIG["c2_corrige"], "c2, c3 : réponses absentes avant leur question")
V.ok("0{,}34" not in texte("x1", "x2", "x3") + FIG["x1_corrige"] + FIG["x2_corrige"] + FIG["x3_corrige"], "x4 : 0,34 A absent avant")
V.ok("0{,}56" not in texte("x1", "x2", "x3", "x4", "x5") + FIG["x5_corrige"], "x6 : 0,56 A absent avant")
V.ok("1{,}65" not in texte("x1", "x2", "x3", "x4", "x5", "x6") + FIG["x6_corrige"], "x7 : 1,65 A absent avant")
V.ok("2{,}75" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7") + FIG["x7_corrige"], "x8 : 2,75 A absent avant")
V.ok("dérivation" not in EXO["contexte"] and "dérivation" not in texte("x1", "x2"), "x3 : le montage n'est pas nommé avant")

V.titre("données nouvelles")
for jeton in ("règle", "ventilateur", "maquette", "train", "cabane", "pompe", "chargeur", "locomotive", "passage à niveau",
              "0{,}065", "0{,}46", "460", "0{,}14", "0{,}74", "0{,}26", "0{,}48", "0{,}27", "0{,}16", "0{,}52", "90",
              "0{,}9", "340", "0{,}34", "0{,}56", "0{,}75", "1{,}65", "1{,}1", "2{,}75"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des exercices et de la fiche")

V.fin()
