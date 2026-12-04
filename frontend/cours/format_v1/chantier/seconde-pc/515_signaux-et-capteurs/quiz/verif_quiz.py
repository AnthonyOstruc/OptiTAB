# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Signaux et capteurs » (physique-chimie Seconde, notion 515).

Lois des nœuds et des mailles recalculées ; loi d'Ohm avec conversions d'unités ; point de fonctionnement recalculé ;
modèles de la thermistance (R25 = 22 kΩ, B = 3 800 K) et de la photorésistance relus sur les figures (POINTS) ;
programmes Python exécutés, y compris avec les valeurs des affirmations ; réponses refusées expliquées ; énoncés sans
vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "courbeV", "lectV", "triV", "anneauV", "boucleV", "boiteV", "zoneV")  # styles verts (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_517.txt", "exercices.txt", "fiche_455.txt"))


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def nb(t):
    return float(t.replace("−", "-").replace("{,}", ".").replace(",", ".").replace(" ", ""))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:4]], "quiz 1 : mesures et lois ; quiz 2 : caractéristique ; quiz 3 : capteurs")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les quatre parties du cours")
cours = (DOSSIER / "cours_517.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV"), P)) and len(P) == 4, "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("veilleuse", "$5{,}0$ V", "$22$ k", "0{,}10$ mA", "$2{,}8$ V", "2{,}2$ V", "$28$ k", "$24$ k", "$8$ lux", "$10$ lux",
            "7{,}8", "0{,}08", "1{,}76", "16{,}7", "ventilateur", "0{,}085", "$85$ mA", "8{,}5$ mA", "0{,}84", "0{,}26", "0{,}35",
            "0{,}23", "1{,}45", "7{,}5", "4{,}1", "2{,}1$", "1{,}3$", "$330", "$21$ mA", "6{,}9", "0{,}021", "1\\,500", "0{,}006",
            "0{,}40", "7{,}2", "$18\\ \\Omega", "8{,}0", "lampe de bureau", "congélateur", "$-18$", "$23$ °C", "bébé", "13{,}4",
            "$37$", "12{,}9", "14{,}5", "15.0", "$38$", "$35$ °C", "humidité", "pot de fleurs"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : une veilleuse automatique")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$U_G = 5{,}0$ V", "$R = 22$ k$\\Omega$", "$0{,}10$ mA", "$U_{\\text{LDR}} = 2{,}8$ V", "en série")),
     "contexte : U_G = 5,0 V, R = 22 kΩ, I = 0,10 mA, U_LDR = 2,8 V, en série")
ur, ur_ohm, r_ldr = POINTS["veilleuse"]
V.ok(abs(ur - 2.2) < 1e-9 and abs(ur_ohm - 2.2) < 1e-9 and abs(22000 * 0.10e-3 - ur) < 1e-9,
     f"U_R = 5,0 − 2,8 = {ur:.2f} V (mailles) = 22 000 × 1,0 × 10⁻⁴ = {22000 * 0.10e-3:.2f} V (Ohm) : données cohérentes")
V.ok(abs(r_ldr - 28) < 1e-9 and abs(MF.ldr(8) - 28) < 1e-9, f"R_LDR = 2,8 / 0,10 = {r_ldr:.1f} kΩ ; courbe d'étalonnage : 8 lux ↔ 28 kΩ")
V.cle(Q["x1"], [c.startswith("l'ampèremètre en série, le voltmètre en dérivation") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], abs(0.10e-3 - 1.0e-4) < 1e-15)
V.saisies(Q["x3"], 5.0 - 2.8, Q["x3"]["tolerance"])
V.ok([nb(r) for r in Q["x3"]["refusees"]] == [5.0 + 2.8, 2.8, 5.0], "x3 : refusés 7,8 (tensions additionnées), 2,8 (U_LDR), 5 (U_G)")
V.cle(Q["x4"], [c.startswith("$0{,}10$ mA") for c in Q["x4"]["choix"]])
u_ldr = [5.0 * r / (22 + r) for r in (28, 35, 45)]
V.ok(abs(u_ldr[0] - 2.8) < 1e-9 and u_ldr == sorted(u_ldr), f"x5 : quand R_LDR augmente, U_LDR augmente ({', '.join(f'{u:.2f}' for u in u_ldr)} V)")
e5 = Q["x5"]["etapes"]
V.ok("diminue" in e5[0] and "résistance" in e5[1] and "augmente" in e5[1] and "tension" in e5[2] and "compare" in e5[3] and "allume" in e5[4],
     "x5 : éclairement ↓ → R ↑ → U_LDR ↑ → comparaison → allumage")
V.ok(POINTS["x6"] == (22 * 0.08, 22 * 0.10) and abs(22000 * 0.08e-3 - 1.76) < 1e-9, "x6 : 22 000 × 8 × 10⁻⁵ = 1,76 V (figure : mêmes valeurs)")
V.cle(Q["x6"], [True, False, abs(r_ldr - 28) < 1e-9, False, abs(22000 * 0.08e-3 - 1.76) < 1e-9])
l8, l10, d1, d2 = POINTS["x7"]
V.ok(abs(l8 - 28) < 1e-9 and round(l10) == 24 and round(d1) == 17 and round(d2, 1) == 1.3,
     f"x7 : R(8 lux) = {l8:.1f} ; R(10 lux) = {l10:.2f} ; −{d1:.1f} kΩ de 4 à 8 lux ; −{d2:.2f} kΩ de 40 à 50 lux")
V.cle(Q["x7"], [abs(l8 - 28) < 1e-9, True, round(l10) == 24, False, d2 > d1])
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
out8b = executer(code8.replace("U = 2.8 ", "U = 2.0 ").replace("I = 0.10", "I = 0.12"))
out8c = executer(code8.replace("U = 2.8 ", "U = 1.5 "))   # lumière allumée : R = 15 kΩ
V.ok(out8 == ["veilleuse allumée"] and out8b == ["veilleuse éteinte"] and out8c == ["veilleuse éteinte"] and round(POINTS["x8"], 1) == 16.7,
     f"x8 : affichage exécuté {out8} ; avec U = 2.0 et I = 0.12 : {out8b} (R = {POINTS['x8']:.1f}) ; R plus petite : {out8c}")
V.cle(Q["x8"], [True, out8 == ["veilleuse allumée"], out8c == ["veilleuse éteinte"], False, out8b == ["veilleuse allumée"]])

V.titre("Quiz 1 : mesures et lois des circuits")
V.cle(Q["a1"], [c.startswith("en série avec le moteur, le courant entrant par la borne A") for c in Q["a1"]["choix"]])
V.vf(Q["a2"], abs(0.085 * 1000 - 8.5) < 1e-9)
V.ok(abs(0.085 * 1000 - 85) < 1e-9, "a2 : 0,085 A = 85 mA")
a3 = 0.84 - 0.26 - 0.35
V.saisies(Q["a3"], a3, Q["a3"]["tolerance"])
V.ok(all(t in Q["a3"]["enonce"] for t in ("$0{,}84$ A", "$0{,}26$ A", "$0{,}35$ A"))
     and [nb(r) for r in Q["a3"]["refusees"]] == [round(0.84 + 0.26 + 0.35, 2), round(0.84 - 0.26, 2), round(0.84 - 0.35, 2)],
     "a3 : I3 = 0,84 − 0,26 − 0,35 = 0,23 A ; refusés 1,45 (tout additionné), 0,58 et 0,49 (une seule mesure retirée)")
V.ok(Q["a4"]["gauche"] == ["un nœud", "une maille", "deux dipôles en série", "deux dipôles en dérivation"]
     and "trois fils" in Q["a4"]["droite"][0] and "chemin fermé" in Q["a4"]["droite"][1] and "même courant" in Q["a4"]["droite"][2]
     and "même tension" in Q["a4"]["droite"][3], "a4 : nœud, maille, série → même courant, dérivation → même tension (définitions du cours)")
a5 = 7.5 - 4.1 - 2.1
V.ok(round(a5, 2) == 1.3 and all(t in Q["a5"]["enonce"] for t in ("$U_G = 7{,}5$ V", "$U_M = 4{,}1$ V", "$U_L = 2{,}1$ V")),
     f"a5 : U_R = 7,5 − 4,1 − 2,1 = {a5:.2f} V")
V.cle(Q["a5"], [True, round(a5, 2) == 1.3, False, False, abs(7.5 - (4.1 + 2.1 + a5)) < 1e-9])

V.titre("Quiz 2 : caractéristique et loi d'Ohm")
lin = abs(MF.lampe_b1(0.4) / 0.4 - MF.lampe_b1(0.2) / 0.2) > 0.5
V.ok(MF.pile_b1(0) == 7.0 and MF.lampe_b1(0) == 0 and lin, "b1 : (a) ne passe pas par l'origine (pile) ; (c) par l'origine mais U/I varie (lampe)")
V.cle(Q["b1"], [c.startswith("la caractéristique (b)") for c in Q["b1"]["choix"]])
V.vf(Q["b2"], round(330 * 0.021, 1) == 6.9)
V.ok(abs(POINTS["b2"] - 6.93) < 1e-9, "b2 : 330 × 0,021 = 6,93 V")
V.saisies(Q["b3"], 9 / 0.006, Q["b3"]["tolerance"])
V.ok(abs(POINTS["b3"] - 1500) < 1e-9 and abs(12 / 8 - 9 / 6) < 1e-12 and [nb(r) for r in Q["b3"]["refusees"]] == [9 / 6, round(6 / 9, 2), 9],
     "b3 : la droite passe par (6 mA ; 9 V) ; R = 1 500 Ω ; refusés 1,5 (kΩ), 0,67 (I/U), 9 (U seul)")
e4 = Q["b4"]["etapes"]
V.ok("série" in e4[0] and "couples" in e4[1] and "placer" in e4[2] and "droite" in e4[3] and "pente" in e4[4], "b4 : branchements → mesures → points → droite → pente")
i_p, u_p = POINTS["b5"]
V.ok(abs(i_p - 0.40) < 1e-12 and abs(u_p - 7.2) < 1e-12 and abs((8.0 - 2.0 * i_p) - u_p) < 1e-12,
     f"b5 : intersection de U = 18 I et U = 8,0 − 2,0 I : ({i_p:.2f} A ; {u_p:.2f} V)")
V.cle(Q["b5"], [True, round(i_p, 2) == 0.40 and round(u_p, 1) == 7.2, False, abs(u_p / i_p - 18) < 1e-9, abs(u_p - 8.0) < 1e-9])

V.titre("Quiz 3 : les capteurs")
V.cle(Q["c1"], [c.startswith("diminue") for c in Q["c1"]["choix"]])
r1, r2 = POINTS["c2"]
V.vf(Q["c2"], r1 < r2)
V.ok(r1 > r2 and round(r1, -1) == 190 and round(r2) == 24, f"c2 : R(−18 °C) = {r1:.1f} kΩ > R(23 °C) = {r2:.1f} kΩ")
t3 = POINTS["c3"]
V.saisies(Q["c3"], t3, Q["c3"]["tolerance"])
V.ok(abs(t3 - 37) < 0.1 and abs(MF.ctn(*MF.CTN_Q, t3) - 13.4) < 1e-9, f"c3 : 13,4 kΩ → θ = {t3:.2f} °C (courbe)")
e4c = Q["c4"]["etapes"]
V.ok("connue" in e4c[0] and "chaque" in e4c[1] and "courbe" in e4c[2] and "pot" in e4c[3] and "lire" in e4c[4], "c4 : étalonnage (3 étapes) puis utilisation (2 étapes)")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
t_haut, t_bas, t15 = POINTS["c5"]
V.ok(out5 == ["trop froid"] and executer(code5.replace("R = 15.0", "R = 13.4")) == ["bain prêt"]
     and executer(code5.replace("R = 15.0", "R = 12.0")) == ["trop chaud"], f"c5 : affichage exécuté {out5} ; 13.4 → bain prêt ; 12.0 → trop chaud")
V.ok(round(t_haut) == 38 and round(t_bas) == 35 and round(t15) == 34, f"c5 : 12,9 kΩ ↔ {t_haut:.2f} °C ; 14,5 kΩ ↔ {t_bas:.2f} °C ; 15,0 kΩ ↔ {t15:.2f} °C")
V.cle(Q["c5"], [out5 == ["trop froid"], MF.ctn(*MF.CTN_Q, 38) < MF.ctn(*MF.CTN_Q, 35), round(t_haut) == 38 and round(t_bas) == 35, False,
                MF.ctn(*MF.CTN_Q, 40) > MF.ctn(*MF.CTN_Q, 37)])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
