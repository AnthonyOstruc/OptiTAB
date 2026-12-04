# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Théorème de Thalès et triangles semblables » (3e, notion 232).

Longueurs recalculées en fractions exactes (produits en croix) ; rapports de la réciproque comparés exactement ;
agrandissements (k, k²) ; ombres (pentes des rayons égales sur les figures) ; portique à l'échelle (3-4-5) ;
réponses refusées expliquées ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("geoReponse", "noteV", "cadreV", "flecheV", "parV", "otGreen!18", "otGreen!14")  # verts (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_227.txt", "exercices.txt", "fiche_147.txt"))


def d(x):
    return Fr(str(x))


def nb(t):
    return d(t.replace(",", "."))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les six parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_227.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)) and len(P) == 6,
     "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")

V.titre("Données")
for mot in ("portique", "balançoire", "lampadaire", "jalon", "mât", "immeuble", "1{,}75", "2{,}1$", "0{,}49", "1{,}3$",
            "0{,}48", "0{,}52", "2{,}7", "2{,}25", "9{,}8", "9{,}5", "3{,}8", "23{,}75", "11{,}2", "4{,}375", "5{,}2",
            "0{,}65", "2{,}2", "3{,}3", "0{,}55", "1{,}96", "$28$", "$49$", "6{,}3", "8{,}4", "RUSVT", "$OP = 6$", "$QS = 12$",
            "$EK", "$XY", "$TU", "$RK"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : le portique d'une balançoire")
SA, SB, AB, SE = d(2.5), d(2.5), d(3), d(1.75)
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$2{,}5$ m", "$AB = 3$ m", "$SE = 1{,}75$ m", "parallèlement au sol")), "contexte : SA = SB = 2,5 m, AB = 3 m, SE = 1,75 m")
V.ok((AB / 2) ** 2 + d(2) ** 2 == SA ** 2 and MF.S0 == (1.5 * MF.U, 2 * MF.U), "portique à l'échelle : 1,5² + 2² = 2,5² (sommet à 2 m, figure)")
V.cle(Q["x1"], [c.startswith(r"$S$, $E$, $A$ sont alignés") for c in Q["x1"]["choix"]])
SF = SE * SB / SA
V.vf(Q["x2"], SF == d(1.75))
EF = SE * AB / SA
V.ok(EF == d(2.1), "x3 : EF = 1,75 × 3 / 2,5 = 2,1 m")
V.saisies(Q["x3"], float(EF), Q["x3"]["tolerance"])
V.ok([nb(r) for r in Q["x3"]["refusees"]] == [(SA - SE) * AB / SA, round(SA * AB / SE, 2), SE], "x3 : refusés 0,9 (EA), 4,29 (rapport renversé), 1,75 (SE)")
rg, rh = d(1.2) / SA, d(1.3) / SB
V.ok(rg == d(0.48) and rh == d(0.52) and rg != rh, "x4 : 1,2/2,5 = 0,48 ≠ 1,3/2,5 = 0,52")
V.cle(Q["x4"], [c.startswith("non") for c in Q["x4"]["choix"]])
e5 = Q["x5"]["etapes"]
V.ok("alignés" in e5[0] and "parallèles" in e5[1] and "théorème de Thalès" in e5[2] and "\\dfrac{1{,}75}{2{,}5}" in e5[3] and "2{,}1" in e5[4],
     "x5 : alignements → parallélisme → théorème → valeurs → calcul")
k = SE / SA
V.ok(k == d(0.7) and k ** 2 == d(0.49), "x6 : k = 0,7 ; aires × 0,49")
V.cle(Q["x6"], [True, k == d(0.7), True, k ** 2 == k, False])
h = d(2) * d(7) / d(2.8)
V.ok(h == 5 and d(2.8) * 7 / 2 == d(9.8) and d(2) / d(2.8) == h / 7, "x7 : h = 2 × 7 / 2,8 = 5 m ; 9,8 m avec le rapport renversé ; rayons de même pente")
V.cle(Q["x7"], [True, h == 5, h == d(9.8), True, False])
SK = SA * d(2.7) / AB
V.ok(SK == d(2.25) and SA - SK == d(0.25) and SA * AB / d(2.7) > SA and SK > SE, "x8 : SK = 2,25 m, KA = 0,25 m ; 2,5 × 3 / 2,7 > SA ; K plus bas que E")
V.cle(Q["x8"], [True, SK == d(2.25), SA * AB / d(2.7) == SK, SA - SK == d(0.25), SK < SE])

V.titre("Quiz 1 : le théorème et le calcul d'une longueur")
V.cle(Q["a1"], [c.startswith(r"$\dfrac{RU}{RS} = \dfrac{RV}{RT}") for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
EL = d(2.8) * d(9.5) / 7
V.ok(EL == d(3.8) and abs(2.8 / 7 - 0.4) < 1e-12, "a3 : EL = 2,8 × 9,5 / 7 = 3,8 cm (figure : EK/EF = 0,4)")
V.saisies(Q["a3"], float(EL), Q["a3"]["tolerance"])
V.ok([nb(r) for r in Q["a3"]["refusees"]] == [7 * d(9.5) / d(2.8), round(d(2.8) * 7 / d(9.5), 2), d(9.5) - d(2.8)],
     "a3 : refusés 23,75 (rapport renversé), 2,06 (mauvais rapport), 6,7 (soustraction)")
V.ok(Q["a4"]["gauche"] == [r"le côté $[EK]$", r"le côté $[EL]$", r"le côté $[KL]$", r"le triangle $EKL$"]
     and Q["a4"]["droite"] == [r"le côté $[EF]$", r"le côté $[EG]$", r"le côté $[FG]$", r"une réduction du triangle $EFG$"], "a4 : associations dans l'ordre")
OQ = d(6) + 3
PR = d(6) * 12 / OQ
V.ok(OQ == 9 and PR == 8 and d(6) / OQ == Fr(2, 3), "a5 : OQ = 9 cm, PR = 6 × 12 / 9 = 8 cm, OP/OQ = 2/3")
V.cle(Q["a5"], [OQ == 9, PR == 8, d(6) * 12 / 3 == PR, d(6) / OQ == Fr(2, 3), d(6) / 3 == PR / 12])

V.titre("Quiz 2 : réciproque et triangles semblables")
V.cle(Q["b1"], [c.startswith("que les points sont alignés dans le même ordre") for c in Q["b1"]["choix"]])
V.vf(Q["b2"], True)
kb = d(8) / 5
YZ = kb * 7
V.ok(kb == d(1.6) and YZ == d(11.2), "b3 : k = 8/5 = 1,6 ; YZ = 11,2 cm")
V.saisies(Q["b3"], float(YZ), Q["b3"]["tolerance"])
V.ok([nb(r) for r in Q["b3"]["refusees"]] == [d(7) * 5 / 8, d(7) + 3, kb], "b3 : refusés 4,375 (rapport renversé), 10 (ajout de 3 cm), 1,6 (k)")
r1, r2 = d(2.6) / 4, d(5.2) / 8
V.ok(r1 == r2 == d(0.65), "b4 : 2,6/4 = 5,2/8 = 0,65")
e4 = Q["b4"]["etapes"]
V.ok("calculer" in e4[0] and "égaux" in e4[1] and "ordre" in e4[2] and "réciproque" in e4[3] and "conclure" in e4[4], "b4 : calculer → égalité → ordre → réciproque → conclure")
kk = d(1.4)
V.ok(20 * kk == 28 and kk ** 2 == d(1.96) and 25 * kk ** 2 == 49 and 25 * kk == 35 and 1 / kk == Fr(5, 7), "b5 : 28 cm ; 25 × 1,96 = 49 cm² ; 35 = 25 × 1,4 ; 1/1,4 = 5/7")
V.cle(Q["b5"], [20 * kk == 28, 25 * kk ** 2 == 35, 25 * kk ** 2 == 49, False, 1 / kk == Fr(5, 7)])

V.titre("Quiz 3 : longueurs inaccessibles et rédaction")
V.cle(Q["c1"], [c.startswith("les rayons du soleil sont parallèles") for c in Q["c1"]["choix"]])
V.vf(Q["c2"], False)
hm = d(1.2) * d(6.3) / d(0.9)
V.ok(hm == d(8.4) and d(1.2) / d(0.9) == hm / d(6.3) and d(2) / d(1.5) == d(12) / 9, "c3 : h = 1,2 × 6,3 / 0,9 = 8,4 m ; rayons de même pente (c1 aussi)")
V.saisies(Q["c3"], float(hm), Q["c3"]["tolerance"])
V.ok([nb(r) for r in Q["c3"]["refusees"]] == [d(0.9) * d(6.3) / d(1.2), d(1.2) * d(6.3), d(6.3) + d(0.3)], "c3 : refusés 4,725 (renversé), 7,56 (oubli de ÷ 0,9), 6,6 (ajout)")
V.ok(Q["c4"]["gauche"][0] == "calculer une longueur" and Q["c4"]["droite"][1] == "la réciproque du théorème de Thalès"
     and Q["c4"]["droite"][2] == "deux rapports différents" and "k^2" in Q["c4"]["droite"][3], "c4 : associations dans l'ordre")
V.ok(d(2.2) / 4 == d(3.3) / 6 == d(0.55), "c5 : 2,2/4 = 3,3/6 = 0,55")
V.cle(Q["c5"], [d(2.2) / 4 == d(3.3) / 6 == d(0.55), True, False, False, True])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
