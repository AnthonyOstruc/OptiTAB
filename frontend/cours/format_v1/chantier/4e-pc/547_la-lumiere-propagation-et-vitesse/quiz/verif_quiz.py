# -*- coding: utf-8 -*-
"""Vérifications du quiz « La lumière : propagation et vitesse » (notion 547) : 3 quiz de 5 questions + épreuve.

    python verif_quiz.py
Calculs exacts (Fraction) : t = d ÷ v, d = v × t, conversions d'unités, année-lumière (300 000 km/s × 365 j) ;
géométrie des figures (piquets alignés avec l'œil, branche coupée par un seul des deux trajets, rayons orientés de la
source vers l'œil) ; énoncés sans réponse ; données absentes du cours, des exercices et de la fiche ; aucune réponse
donnée avant sa question.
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
SOURCES = "\n".join((ICI.parent / nom).read_text(encoding="utf-8") for nom in ("cours_549.txt", "exercices.txt", "fiche_487.txt")).lower()
C = FM._c.C_LUM                                  # 300 000 km/s, valeur du cours
AN = 365 * 24 * 3600
AL = C * AN                                      # km parcourus en une année
MILLION = 10 ** 6
RAYON = re.compile(r"\\draw\[rayon\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)")


def texte(*ids):
    return "\n".join(str(Q[i].get(c, "")) for i in ids for c in ("enonce", "choix", "etapes", "gauche", "droite", "explication"))


def rayons(nom):
    return [tuple(float(v) for v in m) for m in RAYON.findall(FIG[nom])]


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
cours = (ICI.parent / "cours_549.txt").read_text(encoding="utf-8")
V.ok(all(re.search(r"^## [IVX]+\. " + re.escape(p) + "$", cours, re.M) for p in P), "parties = titres du cours")

V.titre("figures : énoncés sans réponse")
for nom in ("a3_enonce", "a5_enonce", "b2_enonce", "b5_enonce", "x_contexte"):
    V.ok(not vert(FIG[nom]), f"{nom} : sans vert")
for nom in FIG:
    if nom.endswith("_corrige"):
        V.ok(vert(FIG[nom]), f"{nom} : réponse en vert")
V.ok("[rayon]" not in FIG["a3_enonce"] and "[rayon]" not in FIG["a5_enonce"], "a3, a5 : l'énoncé ne trace pas les rayons")
V.ok("360" not in FIG["b2_enonce"] and "$t = ?$" in FIG["b2_enonce"], "b2 : durée inconnue")
V.ok("10^{14}" not in FIG["b5_enonce"] and "ans" not in FIG["b5_enonce"], "b5 : ni distance en km ni durée")
V.ok(not any(m in FIG["x_contexte"] for m in ("$630", "$37$", "Arcturus", "Triangle", "Saturne")), "contexte : aucune donnée des questions")

V.titre("figures : géométrie et sens des rayons")
yo = FM.VISEE["oeil"][1]
V.ok(all(y == yo for _, y in FM.VISEE["piquets"]) and [x for x, _ in FM.VISEE["piquets"]] == sorted(x for x, _ in FM.VISEE["piquets"]),
     "a3 : l'œil et les trois piquets sont sur une même droite, dans l'ordre")
V.ok(all(x2 < x1 for x1, _, x2, _ in rayons("a3_corrige")) and len(rayons("a3_corrige")) == 3, "a3 : rayons orientés des piquets vers l'œil")
V.ok(all(y2 < y1 and abs((y2 - y1) / (x2 - x1) - FM.PENTE) < 0.01 for x1, y1, x2, y2 in rayons("a5_corrige")),
     "a5 : rayons parallèles, du Soleil vers le sol (pente du faisceau)")
r2 = rayons("a2_corrige")
V.ok(r2[0][0] < r2[0][2] and r2[0][1] > r2[0][3] and r2[1][2] > r2[1][0], "a2 : du plafonnier vers la pomme, puis de la pomme vers l'œil")
E, A, B = FM.BRANCHE["etoile"], FM.BRANCHE["A"], FM.BRANCHE["B"]
V.ok(FM.intersection(E, A, *FM.BRANCHE["branche"]) is not None and FM.intersection(E, B, *FM.BRANCHE["branche"]) is None,
     "x2 : la branche coupe le trajet étoile → 1re place, pas le trajet étoile → 2e place")
V.ok(all(x1 < 1.0 for x1, _, _, _ in rayons("x2_corrige")), "x2 : rayons partant de l'étoile")
r1 = rayons("x1_corrige")
V.ok(r1[0][0] < r1[0][2] and r1[1][0] < r1[1][2] and r1[1][1] > r1[1][3], "x1 : Soleil → Jupiter → Terre")
S, Cb, r = FM.OMBRE["S"], FM.OMBRE["C"], FM.OMBRE["r"]
V.ok(Cb[0] - S[0] > r and FM.OMBRE["xe"] > Cb[0] + r, "a4 : lampe, ballon, mur dans l'ordre (ombre construite par le module du cours)")

# ---------------------------------------------------------------- quiz 1
V.titre("quiz 1")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], True)
V.cle(Q["a3"], [True, False, False, False])
et = Q["a4"]["etapes"]
V.ok(et[0].startswith("Repérer") and "frôlent" in et[1] and "Prolonger" in et[2] and "ombre portée" in et[3], "a4 : repérer, tracer, prolonger, colorier")
V.cle(Q["a5"], [True, False, True, True, False])

# ---------------------------------------------------------------- quiz 2
V.titre("quiz 2")
V.ok(Q["b1"]["droite"] == ["$d = v \\times t$", "$t = d \\div v$", "$v = d \\div t$", f"Environ $300~000$ km/s"] and C == 300000,
     "b1 : distance, durée, vitesse, valeur dans le vide")
t2 = F(108 * MILLION, C)
V.ok(t2 == 360 and t2 / 60 == 6 and 108 * MILLION * C == 32400000000000 and F(108 * MILLION, 300) == 360000
     and round(C / (108 * MILLION), 4) == 0.0028, "b2 : 108 000 000 ÷ 300 000 = 360 s ; refusées 6, 360 000, produit, inverse")
V.saisies(Q["b2"], t2)
t3 = F(3, C)
V.ok(t3 == F(1, 100000) and F(3000, C) == F(1, 100) and F(C, 3) == 100000 and 3 * C == 900000 and round(3000 / 340) == 9,
     "b3 : 3 ÷ 300 000 = 0,000 01 s ; distracteurs 0,01 s, 100 000 s, 900 000 s ; tonnerre ≈ 9 s")
V.cle(Q["b3"], [v == t3 for v in (F(1, 100000), F(1, 100), 100000, 900000)])
V.vf(Q["b4"], False)
d5 = 17 * F(946, 100) * 10 ** 12
V.ok(round(float(d5) / 1e14, 1) == 1.6 and round(AL / 1e12, 2) == 9.46, "b5 : 17 × 9,46 × 10^12 ≈ 1,6 × 10^14 km ; 1 a.l. ≈ 9,46 × 10^12 km")
V.cle(Q["b5"], [False, True, round(float(d5) / 1e14, 1) == 1.6, False, 17 > F(42, 10)])

# ---------------------------------------------------------------- quiz 3
V.titre("quiz 3")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], False)
V.ok(Q["c3"]["droite"] == ["Les infrarouges", "Les ultraviolets", "La lumière visible", "Les ondes radio"]
     and "chauffante" in Q["c3"]["gauche"][0] and "billet" in Q["c3"]["gauche"][1] and "arc-en-ciel" in Q["c3"]["gauche"][2],
     "c3 : chaleur → IR, encre des billets → UV, arc-en-ciel → visible, radio → ondes radio")
V.cle(Q["c4"], [True, False, False, False])
V.cle(Q["c5"], [True, True, False, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
tx3 = F(630 * MILLION, C)
V.ok(tx3 == 2100 and tx3 / 60 == 35 and F(630 * MILLION, 3 * 10 ** 8) == F(21, 10) and F(630, C) == F(21, 10000),
     "x3 : 630 000 000 ÷ 300 000 = 2 100 s = 35 min ; distracteurs 2,1 s et 0,002 1 s")
V.cle(Q["x3"], [True, False, False, False])
tx4 = (60 + 20) * 60
dx4 = F(C * tx4, MILLION)
V.ok(tx4 == 4800 and dx4 == 1440 and F(C * 80, MILLION) == 24 and F(C, tx4) == F(125, 2), "x4 : 300 000 × 4 800 = 1 440 millions de km ; refusées 24 et 62,5")
V.saisies(Q["x4"], dx4)
V.cle(Q["x5"], [True, False, False, False])
d6 = F(27, 10) * 10 ** 6 * F(946, 100) * 10 ** 12
V.ok(round(float(d6) / 1e19, 1) == 2.6, "x6 : 2,7 × 10^6 × 9,46 × 10^12 ≈ 2,6 × 10^19 km")
V.cle(Q["x6"], [True, False, round(float(d6) / 1e19, 1) == 2.6, F(27, 10) * 10 ** 6 < 37, True])
V.cle(Q["x7"], [True, False, False, False])
V.cle(Q["x8"], [True, False, True, False, False])

V.titre("révélations")
V.ok("alignés" not in texte("a1", "a2") + FIG["a1_corrige"] + FIG["a2_corrige"], "a3 : alignement absent avant")
V.ok("poussière" not in texte("a1", "a2", "a3", "a4") + FIG["a4_corrige"], "a5 : poussières absentes avant")
V.ok("360" not in texte("b1") + FIG["b1_corrige"], "b2 : 360 s absent avant")
V.ok("0{,}000~01" not in texte("b1", "b2") + FIG["b2_corrige"], "b3 : 0,000 01 s absent avant")
V.ok("10^{14}" not in texte("b1", "b2", "b3", "b4") + FIG["b4_corrige"], "b5 : 1,6 × 10^14 km absent avant")
V.ok("crème" not in texte("c1", "c2", "c3", "c4") + FIG["c4_corrige"], "c5 : crème solaire absente avant")
V.ok("2~100" not in EXO["contexte"] + texte("x1", "x2") + FIG["x2_corrige"], "x3 : 2 100 s absent avant")
V.ok("1~440" not in texte("x1", "x2", "x3") + FIG["x3_corrige"], "x4 : 1 440 millions de km absent avant")
V.ok("10^{19}" not in texte("x1", "x2", "x3", "x4", "x5") + FIG["x5_corrige"], "x6 : 2,6 × 10^19 km absent avant")
V.ok("infrarouge" not in EXO["contexte"] + texte("x1", "x2", "x3", "x4", "x5", "x6"), "x7 : infrarouges non évoqués avant")
V.ok("homologu" not in texte("x1", "x2", "x3", "x4", "x5", "x6", "x7"), "x8 : lunettes homologuées non évoquées avant")

V.titre("données nouvelles")
for jeton in ("guirlande", "vénus", "panneau", "pomme", "inès", "piquet", "jardinier", "volet", "108", "360", "paratonnerre",
              "nina", "0{,}000~01", "rigel", "860", "altaïr", "$17$", "10^{14}", "chauffante", "mehdi", "plage", "lina", "jupiter",
              "630", "2~100", "saturne", "1~440", "4~800", "arcturus", "$37$", "triangle", "2{,}7", "10^{19}"):
    V.ok(jeton not in SOURCES, f"« {jeton} » absent du cours, des exercices et de la fiche")

V.fin()
