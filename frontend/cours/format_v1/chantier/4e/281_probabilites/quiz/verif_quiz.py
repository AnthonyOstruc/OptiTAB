# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Probabilités » (4e, notion 281).

Tous les calculs refaits en nombres exacts (fractions) par dénombrement des issues : boîte de 20 jetons, tickets
de 1 à 15, bocal de 12 billes, roue à secteurs inégaux, roue à 10 secteurs, élèves à lunettes, tombola, dé à
6 faces, arbres à deux épreuves (roue à 3 secteurs tournée deux fois, pièce puis dé à 4 faces) parcourus chemin
par chemin ; fréquences ; chaque choix relu et comparé ; nombres dessinés relus ; figures d'énoncé et du
contexte sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "legendeV", "brancheV", "issueV")  # notes, légendes et branches vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_276.txt", "exercices.txt", "fiche_196.txt"))
DN = MF.DONNEES


def proba(issues, evt):
    issues = list(issues)
    return F(sum(1 for i in issues if evt(i)), len(issues))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[0], P[1], P[1], P[2], P[3], P[3], P[4]],
     "épreuve : parties I, I, II, II, III, IV, IV, V (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_276.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5, "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("a4", "a4")]
     and EXO.get("contexte_figure") == "x_contexte" and all("otGreen" not in FIG[n] for n in ("a4", "x_contexte")),
     "figures d'énoncé (a4, contexte) sans vert")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat\n")[1].startswith("Vraies : ") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultats des questions à cocher : « Vraies : … »")

V.titre("Données")
for mot in ("jeton", "doré", "fête", "étoile", "lune", "soleil", "ticket", "billes", "bocal", "$135", "$12$ faces", "lunettes",
            "tombola", "billet", "bouchon", "$4$ faces", "A1:A800", "$136$", "$0{,}45$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le stand de la fête")
BOITE = [c for c, n in DN["jetons"] for _ in range(n)]
V.ok(len(BOITE) == 20 and DN["jetons"] == [("jaune", 9), ("bleue", 6), ("rouge", 4), ("doré", 1)]
     and all(s in EXO["contexte"] for s in ("$20$ jetons", "$9$ jaunes", "$6$ bleus", "$4$ rouges", "$1$ doré")),
     "contexte : 20 jetons, 9 jaunes, 6 bleus, 4 rouges, 1 doré (texte = figure)")
V.ok(FIG["x_contexte"].count("circle (0.2") >= 20, "contexte : 20 jetons dessinés")
evts_x1 = [lambda c: c in ("jaune", "bleue", "rouge", "doré"), lambda c: c == "jaune", lambda c: c == "vert", lambda c: c != "doré"]
V.cle(Q["x1"], [proba(BOITE, e) == 1 for e in evts_x1])
V.ok(proba(BOITE, evts_x1[2]) == 0 and proba(BOITE, evts_x1[3]) == F(19, 20), "x1 : « vert » impossible ; « pas doré » 19/20 (pas certain)")
V.vf(Q["x2"], BOITE.count("rouge") == 4)
pj = proba(BOITE, lambda c: c == "jaune")
V.ok(pj == F(9, 20), "x3 : P(jaune) = 9/20")
V.cle(Q["x3"], [c == r"$\dfrac{9}{20}$" for c in Q["x3"]["choix"]])
plot = proba(BOITE, lambda c: c in ("rouge", "doré"))
V.ok(plot == F(1, 4), "x4 : P(lot) = 5/20 = 1/4")
V.saisies(Q["x4"], plot)
pnd = 1 - proba(BOITE, lambda c: c == "doré")
V.ok(pnd == F(19, 20) == proba(BOITE, lambda c: c != "doré"), "x5 : P(pas doré) = 1 − 1/20 = 19/20 (et par comptage)")
V.saisies(Q["x5"], pnd)
fr = F(22, 400)
V.ok(fr == F(55, 1000) and abs(fr - F(1, 20)) == F(5, 1000), "x6 : fréquence 22/400 = 0,055 ; écart 0,005 avec 0,05")
V.cle(Q["x6"], [c.startswith(r"La fréquence du jeton doré est $0{,}055$ : elle est proche") for c in Q["x6"]["choix"]])
V.cle(Q["x7"], [True, False, True, True, False])
ISS8 = list(itertools.product("ELS", repeat=2))
p8 = proba(ISS8, lambda t: t[0] == t[1])
V.ok(len(ISS8) == 9 and p8 == F(1, 3), "x8 : 9 chemins, 3 gagnants, P = 1/3")
V.cle(Q["x8"], [c == r"$\dfrac{1}{3}$" for c in Q["x8"]["choix"]])
V.ok(all(f"${a}{b}$" in FIG["x8_corrige"] for a, b in ISS8), "x8 : les 9 issues de l'arbre dessinées")

# ====================================================================== quiz 1
V.titre("Quiz 1 : vocabulaire et probabilité")
T = range(1, 16)
evts_a1 = [lambda n: n > 15, lambda n: n % 7 == 0, lambda n: n % 2 == 0, lambda n: n < 16]
V.cle(Q["a1"], [proba(T, e) == 0 for e in evts_a1])
V.ok([n for n in T if n % 7 == 0] == [7, 14] and proba(T, evts_a1[3]) == 1, "a1 : multiples de 7 : 7 et 14 ; « inférieur à 16 » certain")
V.vf(Q["a2"], [n for n in T if n % 5 == 0] == [5, 10, 15])
BI = [c for c, n in DN["billes"] for _ in range(n)]
V.ok(len(BI) == 12, "a3 : 12 billes")
V.ok([proba(BI, lambda c, k=k: c == k) for k in ("bleue", "rouge", "blanche", "noire")] == [F(1, 2), F(1, 3), F(1, 6), 0],
     "a3 : 1/2, 1/3, 1/6, 0")
V.ok(Q["a3"]["droite"] == [r"$\dfrac{1}{2}$", r"$\dfrac{1}{3}$", r"$\dfrac{1}{6}$", r"$0$"], "a3 : paires dans l'ordre du calcul")
RA = DN["roue_a4"]
V.ok(sum(a for _, a in RA) == 360 and F(RA[0][1], 360) == F(3, 8), "a4 : 135 + 90 + 135 = 360 ; P(rouge) = 3/8")
V.saisies(Q["a4"], F(3, 8))
V.ok(all(r"$%d^\circ$" % a in FIG["a4"] for _, a in RA), "a4 : angles écrits sur la roue")
v_a5 = [not (0 <= 1.2 <= 1), False, F(1, 12) == F(1, 12), F(25, 100) < F(2, 10), 1 - F(5, 10) - F(3, 10) == F(2, 10)]
V.cle(Q["a5"], v_a5)

# ====================================================================== quiz 2
V.titre("Quiz 2 : événement contraire")
R10 = range(1, 11)
A = {n for n in R10 if n < 4}
non_A = set(R10) - A
V.ok(non_A == {n for n in R10 if n >= 4} and non_A != {n for n in R10 if n > 4}, "b1 : contraire = supérieur ou égal à 4 (pas « supérieur à 4 »)")
V.cle(Q["b1"], [c == r"Obtenir un nombre supérieur ou égal à $4$." for c in Q["b1"]["choix"]])
V.vf(Q["b2"], 1 - F(45, 100) == F(65, 100))
V.ok(1 - F(45, 100) == F(55, 100), "b2 : P(non A) = 0,55")
p3 = 1 - F(7, 28)
V.ok(p3 == F(21, 28) == F(3, 4), "b3 : 1 − 7/28 = 21/28 = 3/4")
V.saisies(Q["b3"], p3)
V.ok(F(30, 250) == F(12, 100) and 1 - F(30, 250) == F(88, 100) == F(220, 250), "b4 : P(gagnant) = 0,12 ; P(perdant) = 0,88 = 220/250")
D2 = list(itertools.product(range(1, 7), repeat=2))
au_moins_un_6 = {d for d in D2 if 6 in d}
contraire = set(D2) - au_moins_un_6
DE = range(1, 7)
v_b5 = [contraire == {(6, 6)}, True, F(3, 10) + F(6, 10) == 1, 1 - 0 == 1,
        set(DE) - {n for n in DE if n >= 3} == {1, 2}]
V.cle(Q["b5"], v_b5)
V.ok(len(contraire) == 25, "b5 : contraire de « au moins un 6 » = « aucun 6 » (25 issues sur 36)")

# ====================================================================== quiz 3
V.titre("Quiz 3 : fréquence et deux épreuves")
V.ok(F(18, 50) == F(36, 100), "c1 : fréquence 18/50 = 0,36")
V.cle(Q["c1"], [c == r"$0{,}36$" for c in Q["c1"]["choix"]])
V.vf(Q["c2"], F(1, 4) > F(1, 4))
ISS3 = [(a, b) for a in "PF" for b in range(1, 5)]
pc3 = [proba(ISS3, lambda t: t == ("P", 4)), proba(ISS3, lambda t: t[0] == "P" and t[1] <= 3),
       proba(ISS3, lambda t: t[0] == "F"), proba(ISS3, lambda t: t != ("P", 1))]
V.ok(len(ISS3) == 8 and pc3 == [F(1, 8), F(3, 8), F(1, 2), F(7, 8)], "c3 : 8 chemins ; 1/8, 3/8, 1/2, 7/8")
V.ok(Q["c3"]["droite"] == [r"$\dfrac{1}{8}$", r"$\dfrac{3}{8}$", r"$\dfrac{1}{2}$", r"$\dfrac{7}{8}$"], "c3 : paires dans l'ordre du calcul")
V.ok(all(f"${a}{b}$" in FIG["c3_corrige"] for a, b in ISS3), "c3 : les 8 issues de l'arbre dessinées")
V.ok(F(136, 800) == F(17, 100) and abs(float(F(136, 800)) - 1 / 6) < .01, "c4 : 136/800 = 0,17, proche de 1/6")
V.saisies(Q["c4"], F(17, 100))
V.cle(Q["c5"], [False, True, True, False, True])

V.fin()
