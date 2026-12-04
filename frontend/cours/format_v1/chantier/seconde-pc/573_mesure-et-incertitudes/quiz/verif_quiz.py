# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mesure et incertitudes » (physique-chimie Seconde, notion 573).

Moyennes, étendues, écarts-types (n − 1) et incertitudes-types recalculés avec le module statistics à partir des séries
des figures ; arrondis et chiffres significatifs contrôlés ; écarts rapportés à u ; programmes Python exécutés ;
réponses refusées expliquées ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import statistics as st
import sys
from math import sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "moyV", "coteV", "cadreV", "chifV")  # styles verts (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_575.txt", "exercices.txt", "fiche_513.txt"))


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def nb(t):
    return float(t.replace("−", "-").replace("{,}", ".").replace(",", ".").replace(" ", ""))


def u_de(v):
    return st.stdev(v) / sqrt(len(v))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les six parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_575.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)) and len(P) == 6,
     "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("pendule", "oscillation", "15{,}65", "15{,}86", "15{,}29", "15{,}59", "155{,}9", "0{,}182", "0{,}058", "0{,}0182",
            "1{,}559", "0{,}0058", "0{,}009", "1{,}55", "fourche", "160{,}2", "159{,}8", "$60$ m", "bouchon", "12{,}9", "12{,}5",
            "63{,}5", "12{,}70", "204{,}2", "203{,}7", "204{,}8", "208", "0{,}0480", "bain-marie", "45{,}1", "0{,}36", "0{,}12",
            "25{,}4372", "0{,}0618", "25{,}44", "12{,}46", "1{,}90", "3{,}205", "0{,}0062", "98{,}7", "21{,}30", "9{,}74", "9{,}81",
            "pesanteur", "masse marquée", "200{,}8", "199{,}8", "sablier", "173{,}6", "180", "6{,}4", "rebond", "62{,}4", "61{,}8",
            "62{,}9", "62{,}3", "0{,}39", "0{,}14", "62.3"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : la période d'un pendule")
D = MF.DUREES
ctx = EXO["contexte"]
V.ok(all(f"${('%.2f' % d).replace('.', '{,}')}$" in ctx for d in D) and len(D) == 10 and "$\\sigma = 0{,}182$ s" in ctx and "$T = 1{,}55$ s" in ctx,
     "contexte : les dix durées de la figure, σ = 0,182 s et T = 1,55 s")
m, sd, u = st.mean(D), st.stdev(D), u_de(D)
V.ok(abs(sum(D) - 155.90) < 1e-9 and abs(m - 15.59) < 1e-9 and round(sd, 3) == 0.182 and round(0.182 / sqrt(10), 3) == 0.058,
     f"somme 155,90 s ; moyenne {m:.3f} s ; σ = {sd:.4f} s ; u = 0,182/√10 = {0.182 / sqrt(10):.4f} s")
V.ok(abs(max(D) - min(D) - 0.57) < 1e-9, "étendue : 15,86 − 15,29 = 0,57 s")
V.cle(Q["x1"], [c.startswith("l'erreur due au temps de réaction") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], abs(max(D) - min(D) - 0.57) < 1e-9)
V.saisies(Q["x3"], m, Q["x3"]["tolerance"])
V.ok([nb(r) for r in Q["x3"]["refusees"]] == [round(sum(D), 1), round(m / 10, 3), 0.57], "x3 : refusés 155,9 (somme), 1,559 (période), 0,57 (étendue)")
V.cle(Q["x4"], [c == r"$0{,}058$ s" for c in Q["x4"]["choix"]])
V.ok([nb(c.strip("$ s")) for c in Q["x4"]["choix"]] == [round(0.182 / sqrt(10), 3), round(0.182 / 10, 4), 0.182, 0.57],
     "x4 : 0,182/√10 ; distracteurs 0,182/10, σ, étendue")
T, uT = round(m / 10, 3), 0.182 / sqrt(10) / 10
V.ok(T == 1.559 and round(uT, 4) == 0.0058 and round(uT, 3) == 0.006, f"x5 : T = {m / 10:.4f} → 1,559 s ; u = {uT:.5f} → 0,006 s")
e5 = Q["x5"]["etapes"]
V.ok("lire" in e5[0] and "diviser" in e5[1] and "arrondir $u$" in e5[2] and "millième" in e5[3] and "1{,}559 \\pm 0{,}006" in e5[4],
     "x5 : lire → diviser par dix → arrondir u → arrondir T̄ → écrire")
ecart = round(1.559 - 1.55, 3)
V.ok(ecart == 0.009 and abs(ecart / 0.006 - 1.5) < 1e-9, "x6 : écart 0,009 s = 1,5 u ≤ 2 u → accord")
V.cle(Q["x6"], [ecart == 0.009, ecart / 0.006 <= 2, False, True, False])
code7 = programme(Q["x7"]["enonce"])
V.ok(code7.count("15.") == 10 and all(f"{d:.2f}" in code7 for d in D), "x7 : le programme contient les dix durées")
out7 = executer(code7)
V.ok(out7 == ["1.559 0.0058"], f"x7 : affichage exécuté {out7}")
V.ok("n - 1" in code7 and "s / sqrt(n)" in code7, "x7 : écart-type divisé par n − 1, u = s/√n")
V.cle(Q["x7"], [len(D) == 10, out7 == ["1.559 0.0058"], False, True, False])
V.ok(abs(sqrt(40 / 10) - 2) < 1e-12 and abs(sqrt(20 / 10) - 2) > 0.5, "x8 : 40 mesures → u ÷ 2 ; 20 mesures → u ÷ 1,4 seulement")
V.cle(Q["x8"], [True, False, True, True, False])

V.titre("Quiz 1 : variabilité et série de mesures")
TB = MF.TABLE
V.ok(all(f"${('%.1f' % v).replace('.', '{,}')}$ cm" in Q["a1"]["enonce"] for v in TB) and len(TB) == 5, "a1 : les cinq longueurs de la figure")
V.cle(Q["a1"], [c.startswith("c'est normal") for c in Q["a1"]["choix"]])
V.vf(Q["a2"], st.stdev(MF.CELL60) >= st.stdev(MF.MAIN60))
V.ok(st.stdev(MF.CELL60) < st.stdev(MF.MAIN60) / 5, f"a2 (figure) : σ cellules {st.stdev(MF.CELL60):.4f} s ≪ σ main {st.stdev(MF.MAIN60):.3f} s")
B = MF.BOUCHON
V.ok(all(f"${('%.1f' % v).replace('.', '{,}')}$ g" in Q["a3"]["enonce"] for v in B), "a3 : les cinq masses de la figure")
V.saisies(Q["a3"], st.mean(B), Q["a3"]["tolerance"])
V.ok(abs(sum(B) - 63.5) < 1e-9 and abs(st.mean(B) - 12.7) < 1e-9 and [nb(r) for r in Q["a3"]["refusees"]] == [63.5, round(max(B) - min(B), 1), max(B)],
     "a3 : 63,5/5 = 12,70 g ; refusés 63,5 (somme), 0,4 (étendue), 12,9 (maximum)")
V.ok(Q["a4"]["gauche"] == ["l'étendue", "l'histogramme", "la moyenne", "l'écart-type"] and "plus grande et la plus petite" in Q["a4"]["droite"][0]
     and "classe" in Q["a4"]["droite"][1] and "somme" in Q["a4"]["droite"][2] and "moyenne" in Q["a4"]["droite"][3], "a4 : associations dans l'ordre")
PO = MF.PORTE
eff = MF._cours.effectifs(PO, 203.0, 0.5, 5)
mp, sp = st.mean(PO), st.stdev(PO)
dedans = sum(1 for v in PO if mp - sp <= v <= mp + sp)
V.ok(eff == [2, 6, 9, 5, 3] and len(PO) == 25 and round(mp, 1) == 204.2 and round(sp, 2) == 0.55,
     f"a5 : effectifs {eff}, moyenne {mp:.3f} cm, σ = {sp:.4f} cm")
V.ok(round(mp - sp, 1) == 203.7 and round(mp + sp, 1) == 204.8 and 15 <= dedans <= 19,
     f"a5 : de {mp - sp:.2f} à {mp + sp:.2f} cm : {dedans} mesures sur 25 (environ deux tiers)")
V.ok(max(PO) - min(PO) > 1.5 > sp, f"a5 : étendue {max(PO) - min(PO):.1f} cm > 1,5 cm > σ")
V.cle(Q["a5"], [sum(eff) == 25, eff.index(max(eff)) == 2, 15 <= dedans <= 19, sp > max(PO) - min(PO), False])

V.titre("Quiz 2 : incertitude-type et écriture du résultat")
V.ok(abs(sqrt(24) / sqrt(6) - 2) < 1e-12, "b1 : √24 / √6 = 2")
V.cle(Q["b1"], [c == "divisée par 2" for c in Q["b1"]["choix"]])
sig = "0480"
V.vf(Q["b2"], len(sig.lstrip("0")) == 3)
V.saisies(Q["b3"], 0.36 / sqrt(9), Q["b3"]["tolerance"])
V.ok([nb(r) for r in Q["b3"]["refusees"]] == [0.04, round(0.36 * 3, 2), 0.36], "b3 : refusés 0,04 (÷ 9), 1,08 (× 3), 0,36 (σ)")
V.ok(round(0.0618, 2) == 0.06 and round(25.4372, 2) == 25.44, "b4 : u → 0,06 g (centième) ; m̄ → 25,44 g")
e4 = Q["b4"]["etapes"]
V.ok("lire" in e4[0] and "arrondir $u$" in e4[1] and "centième" in e4[2] and "25{,}44$ g" in e4[3] and "25{,}44 \\pm 0{,}06" in e4[4],
     "b4 : lire → arrondir u → repérer → arrondir m̄ → écrire")


def bien_ecrit(val, inc):
    """Un seul chiffre significatif pour u et valeur arrêtée à la même position."""
    ent, dec = inc.split(",")
    chiffres = (ent + dec).lstrip("0")
    rang = len(dec)
    return len(chiffres) == 1 and len(val.split(",")[1]) == rang


ecr = [("12,46", "0,03"), ("1,9", "0,04"), ("3,205", "0,0062"), ("98,7", "0,2"), ("21,30", "0,05")]
V.ok(all(f"{v.replace(',', '{,}')} \\pm {i.replace(',', '{,}')}" in c for (v, i), c in zip(ecr, Q["b5"]["choix"])), "b5 : écritures relues")
V.cle(Q["b5"], [bien_ecrit(v, i) for v, i in ecr])

V.titre("Quiz 3 : comparer et exploiter avec Python")
V.ok(abs((9.81 - 9.74) / 0.05 - 1.4) < 1e-9, "c1 : écart 0,07 = 1,4 u ≤ 2 u → accord")
V.cle(Q["c1"], [c.startswith("le résultat est en accord") for c in Q["c1"]["choix"]])
zA, zB = (200.8 - 200.0) / 0.1, (200.0 - 199.8) / 0.3
V.ok(round(zA, 6) == 8 and zB < 1, f"c2 : A à {zA:.0f} u (désaccord) ; B à {zB:.2f} u (accord)")
V.vf(Q["c2"], zA <= 2)
V.saisies(Q["c3"], (180 - 173.6) / 0.8, Q["c3"]["tolerance"])
V.ok(abs((180 - 173.6) / 0.8 - 8) < 1e-9 and [nb(r) for r in Q["c3"]["refusees"]] == [round(180 - 173.6, 1), round(0.8 / 6.4, 3), 0.8],
     "c3 : 6,4/0,8 = 8 ; refusés 6,4 (écart), 0,125 (inverse), 0,8 (u)")
V.ok(Q["c4"]["gauche"] == ["n = len(t)", "m = sum(t) / n", "s = sqrt(somme / (n - 1))", "u = s / sqrt(n)"]
     and Q["c4"]["droite"] == ["le nombre de mesures", "la moyenne", "l'écart-type", "l'incertitude-type sur la moyenne"], "c4 : associations dans l'ordre")
code5 = programme(Q["c5"]["enonce"])
RB = MF.REBOND
V.ok(all(f"{v:.1f}" in code5 for v in RB) and code5.count("6") >= 8, "c5 : le programme contient les huit hauteurs de la figure")
out5 = executer(code5)
V.ok(out5 == ["62.3 0.39 0.14"], f"c5 : affichage exécuté {out5}")
V.ok(round(st.mean(RB), 2) == 62.3 and round(st.stdev(RB), 2) == 0.39 and round(u_de(RB), 2) == 0.14 and round(sqrt(8), 1) == 2.8,
     f"c5 : moyenne {st.mean(RB):.3f}, σ = {st.stdev(RB):.4f}, u = {u_de(RB):.4f} ; √8 = {sqrt(8):.3f}")
V.cle(Q["c5"], [len(RB) == 8, out5 == ["62.3 0.39 0.14"], round(sqrt(8), 1) == 2.8, bien_ecrit("62,30", "0,14"), False])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
