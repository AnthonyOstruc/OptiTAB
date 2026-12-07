# -*- coding: utf-8 -*-
"""Vérifications du quiz « Le son : propagation et vitesse » (notion 546) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
Calculs exacts (Fraction) : d = v × t et ses formes, aller-retour de l'écho, fréquence = vibrations par seconde,
domaine audible, paliers de 3 dB ; vitesses reprises du module des figures du cours ; placement des fréquences sur
l'échelle ; énoncés sans réponse ; données absentes du cours, des exercices et de la fiche ; aucune réponse donnée
avant sa question.
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
ICI = Path(__file__).resolve().parent
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_548.txt", "exercices.txt", "fiche_486.txt")).lower()
VA, VE, VAC = FM._c.V_AIR, FM._c.V_EAU, FM._c.V_ACIER
F_MIN, F_MAX, SEUIL_DB = 20, 20000, 85


def texte(*ids):
    return "\n".join(str(Q[i].get(c, "")) for i in ids for c in ("enonce", "choix", "etapes", "gauche", "droite", "explication"))


def domaine(fr_):
    return "infrason" if fr_ < F_MIN else ("audible" if fr_ <= F_MAX else "ultrason")


def duree_max(db):
    """Règle du cours : 480 min à 85 dB, divisée par 2 tous les 3 dB."""
    n = F(db - SEUIL_DB, 3)
    assert n.denominator == 1
    return F(480, 2 ** int(n))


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
cours = (ICI.parent / "cours_548.txt").read_text(encoding="utf-8")
V.ok(all(re.search(r"^## [IVX]+\. " + re.escape(p) + "$", cours, re.M) for p in P), "parties = titres du cours")

V.titre("figures : énoncés sans réponse")
for nom in ("a5_enonce", "b2_enonce", "b3_enonce", "b4_enonce", "b5_enonce", "c4_enonce", "x_contexte"):
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
for nom in FIG:
    if nom.endswith("_corrige"):
        V.ok(vert(FIG[nom]), f"{nom} : réponse en vert")
V.ok("otNavy!60" not in FIG["a5_enonce"], "a5 : l'énoncé ne dessine pas le modèle des molécules")
V.ok("$d = ?$" in FIG["b2_enonce"] and "6~000" not in FIG["b2_enonce"], "b2 : distance inconnue")
V.ok("2~380" not in FIG["b3_enonce"] and "$d = ?$" in FIG["b3_enonce"], "b3 : distance inconnue")
V.ok(not any(m in FIG["b4_enonce"] for m in ("119", "238", "aller")), "b4 : ni distance ni aller-retour")
V.ok(not any(m in FIG["b5_enonce"] for m in ("10{,}2", "20{,}4")), "b5 : ni distance ni aller-retour")
V.ok(not any(m in FIG["x_contexte"] for m in ("850", "374", "$d")), "contexte : aucune distance")

V.titre("figures : échelle des fréquences, paliers")
for cle_, vals in FM.FREQ.items():
    for fr_ in vals:
        x = FM.x_freq(fr_)
        zone = "infrason" if x < FM.X20 else ("audible" if x <= FM.X20K else "ultrason")
        V.ok(zone == domaine(fr_), f"{cle_} : {fr_} Hz placé dans la bonne zone ({zone})")
V.ok(FM.x_freq(50) < FM.x_freq(5000) and FM.x_freq(12) < FM.x_freq(4000) < FM.x_freq(25000), "échelle croissante")
V.ok("7{,}5$ min" in FIG["c5_corrige"] and "103$ dB" in FIG["c5_corrige"] and "106" not in FIG["c5_corrige"], "c5 : tableau jusqu'à 103 dB")
V.ok("3{,}75$ min" in FIG["x8_corrige"] and "106$ dB" in FIG["x8_corrige"], "x8 : tableau jusqu'à 106 dB")
V.ok(duree_max(85) == 480 and duree_max(100) == 15, "règle du cours retrouvée : 85 dB → 8 h, 100 dB → 15 min")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], True)
V.ok(Q["a3"]["etapes"][0].startswith("L’archet") and "caisse" in Q["a3"]["etapes"][1] and "proche en proche" in Q["a3"]["etapes"][2]
     and "tympan" in Q["a3"]["etapes"][3], "a3 : source, voisinage, propagation, récepteur")
V.cle(Q["a4"], [True, False, False, False])
V.cle(Q["a5"], [True, False, True, True, False])

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
V.ok(Q["b1"]["droite"][:3] == [f"Environ ${VA}$ m/s", "Environ $1~500$ m/s", "Environ $5~000$ m/s"] and (VE, VAC) == (1500, 5000)
     and "pas" in Q["b1"]["droite"][3], "b1 : vitesses du cours associées dans l'ordre air, eau, acier, vide")
d2 = VE * 4
V.ok(d2 == 6000 and VA * 4 == 1360 and F(VE, 4) == 375, "b2 : 1 500 × 4 = 6 000 m ; refusées 1 360 et 375")
V.saisies(Q["b2"], d2)
d3 = VA * 7
V.ok(d3 == 2380 and round(F(VA, 7)) == 49 and 7 * 3 == 21, "b3 : 340 × 7 = 2 380 m ; distracteurs 49 m et 21 km")
V.cle(Q["b3"], [v == d3 for v in (2380, 49, 21000, 2380000)])
ar4 = VA * F(7, 10)
V.ok(ar4 == 238 and ar4 / 2 == 119, "b4 : 340 × 0,7 = 238 m aller-retour, immeuble à 119 m")
V.vf(Q["b4"], ar4 / 2 == 238)
ar5 = VA * F(6, 100)
d5 = ar5 / 2
V.ok(ar5 == F(204, 10) and d5 == F(102, 10), "b5 : 20,4 m aller-retour, insecte à 10,2 m")
V.cle(Q["b5"], [d5 == F(204, 10), ar5 == F(204, 10), d5 == F(102, 10), False, True])

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [5000 > 50, False, False, False])
V.vf(Q["c2"], domaine(30000) == "ultrason")
f3 = F(2640, 3)
V.ok(f3 == 880 and domaine(880) == "audible" and 2640 * 3 == 7920, "c3 : 2 640 ÷ 3 = 880 Hz ; refusée 7 920")
V.saisies(Q["c3"], f3)
V.cle(Q["c4"], [96 >= SEUIL_DB, False, False, False])
t5 = duree_max(103)
V.ok(t5 == F(15, 2), "c5 : 103 dB → 480 ÷ 64 = 7,5 min")
V.cle(Q["c5"], [103 > SEUIL_DB, t5 == F(15, 2), 60 <= t5, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], False)
t3 = F(900, VE)
V.ok(t3 == F(6, 10) and round(900 / VA, 1) == 2.6 and round(VE / 900, 1) == 1.7 and 900 * VE == 1350000,
     "x3 : 900 ÷ 1 500 = 0,6 s ; distracteurs 2,6 s ; 1,7 s ; 1 350 000 s")
V.cle(Q["x3"], [t3 == F(6, 10), False, False, False])
d4 = VA * F(25, 10)
V.ok(d4 == 850 and F(VA) / F(25, 10) == 136 and VA * 25 == 8500, "x4 : 340 × 2,5 = 850 m ; refusées 136 et 8 500")
V.saisies(Q["x4"], d4)
ar = VA * F(22, 10)
dx5 = ar / 2
V.ok(ar == 748 and dx5 == 374 and round(VA / 2.2) == 155 and 2 * ar == 1496, "x5 : 748 m aller-retour, colline à 374 m")
V.cle(Q["x5"], [v == dx5 for v in (374, 748, 155, 1496)])
V.ok([domaine(x) for x in FM.FREQ["x6"]] == ["infrason", "audible", "ultrason"], "x6 : 12 Hz infrason, 4 000 Hz audible, 25 000 Hz ultrason")
V.cle(Q["x6"], [domaine(4000) == "audible", domaine(12) == "ultrason", domaine(25000) == "ultrason", 4000 < 12, True])
V.cle(Q["x7"], [True, False, False, False])
t8 = duree_max(106)
V.ok(t8 == F(375, 100) and duree_max(103) == F(75, 10) and F(480, 3) == 160, "x8 : 106 dB → 480 ÷ 128 = 3,75 min ; refusées 7,5 et 160")
V.saisies(Q["x8"], t8)

V.titre("révélations")
V.ok("molécules" not in texte("a1", "a2", "a3", "a4") + FIG["a3_corrige"] + FIG["a4_corrige"], "a5 : modèle des molécules absent avant")
V.ok("119" not in texte("b1", "b2", "b3") and "10{,}2" not in texte("b1", "b2", "b3", "b4") + FIG["b4_corrige"], "b4, b5 : réponses absentes avant")
V.ok("880" not in texte("c1", "c2") + FIG["c1_corrige"] + FIG["c2_corrige"], "c3 : 880 Hz absent avant")
V.ok("7{,}5" not in texte("c1", "c2", "c3", "c4") + FIG["c4_corrige"], "c5 : 7,5 min absent avant")
V.ok("850" not in EXO["contexte"] + texte("x1", "x2", "x3") + FIG["x3_corrige"], "x4 : 850 m absent avant")
V.ok("374" not in texte("x1", "x2", "x3", "x4") + FIG["x4_corrige"], "x5 : 374 m absent avant")
V.ok("3{,}75" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7") + FIG["x7_corrige"], "x8 : 3,75 min absent avant")
V.ok("acouphène" not in texte("x1", "x2", "x3", "x4", "x5", "x6"), "x7 : acouphènes non évoqués avant")

V.titre("données nouvelles")
for jeton in ("règle en plastique", "bille", "violon", "baleine", "hydrophone", "malik", "immeuble", "0{,}06", "10{,}2", "20{,}4",
              "119", "238", "2~380", "6~000", "xylophone", "2~640", "880", "30~000", "sifflet", "$96$ dB", "103", "106", "zoé",
              "ponton", "374", "850", "2{,}2", "25~000", "4~000", "900"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des exercices et de la fiche")

V.fin()
