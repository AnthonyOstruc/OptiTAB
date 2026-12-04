# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Émission et perception d’un son » (physique-chimie Seconde, notion 511).

Distances, durées, périodes, fréquences et niveaux recalculés ; réponses refusées expliquées ; lectures
d'oscillogrammes relues sur les schémas (périodes en divisions, POINTS) ; barres de durées proportionnelles ;
domaines de fréquences recalculés ; programme Python exécuté et affichage comparé aux affirmations ; énoncés sans
vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import log10
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "celV", "coteV", "signalV", "trajetR")  # notes, cotes et tracés verts (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_513.txt", "exercices.txt", "fiche_451.txt"))
V_AIR, V_EAU = 340.0, 1500.0


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def ecrit(q, *morceaux):
    texte = q["enonce"] + q.get("explication", "") + "".join(q.get("choix", [])) + "".join(q.get("etapes", []))
    return all(m in texte for m in morceaux)


def nb(t):
    return float(t.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def domaine(f):
    return "infrason" if f < 20 else ("ultrason" if f > 2e4 else "audible")


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:4]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les quatre parties du cours")
cours = (DOSSIER / "cours_513.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P) and len(P) == 4, "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("djembé", "sable", "spéléologue", "grotte", "0{,}30$ s", "rail", "promeneuse", "850", "5\\,100", "harpe", "flûte de Pan",
            "xylophone", "moustique", "harmonica", "125$ Hz", "0{,}2$ ms", "tuba", "$5$ ms", "0{,}25$ ms", "6{,}4", "5{,}0$ div",
            "7{,}2", "éolienne", "$12$ Hz", "aspirateur", "$72$ dB", "$75$ dB", "volcan", "27{,}5", "4\\,186", "dauphin", "120$ kHz",
            "clarinette", "5{,}1", "196", "294", "$2$ ms", "$4$ ms", "phare", "corne", "4{,}5$ s", "1\\,530", "161", "6{,}2", "31{,}0",
            "$79$", "$121$", "$36$ dB", "24{,}8", "49{,}6", "2\\,500", "1\\,250", "800$ Hz", "0{,}80$ ms", "83$ Hz", "$51$ m", "102$ m",
            "$8{,}0$ ms", "8{,}0$ div"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : la corne de brume d'un phare")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$4{,}5$ s", "$5$ périodes", "$31{,}0$ ms", "$79$ dB", "$121$ dB", "$340$ m/s", "$1\\,500$ m/s", "$85$ dB", "$120$ dB")),
     "contexte : toutes les données")
V.ok("91" not in "".join(q["enonce"] + "".join(q.get("choix", [])) for q in EXO["questions"]), "épreuve : pas de 91 dB / 2 h (données de l'exercice 7)")
V.cle(Q["x1"], [c.startswith("sa membrane vibre") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
d = V_AIR * 4.5
V.saisies(Q["x3"], d, Q["x3"]["tolerance"])
V.ok(d == 1530 and [nb(r) for r in Q["x3"]["refusees"]] == [d / 2, round(V_AIR / 4.5, 1), V_EAU * 4.5] and POINTS["x3"] == 4.5,
     "x3 : 340 × 4,5 = 1 530 m ; refusés 765 (÷ 2), 75,6 (340 ÷ 4,5), 6 750 (vitesse dans l'eau)")
T = 31.0 / 5
f = 1000 / T
V.saisies(Q["x4"], f, Q["x4"]["tolerance"])
V.ok(abs(T - 6.2) < 1e-12 and round(f) == 161 and [nb(r) for r in Q["x4"]["refusees"]] == [round(1 / 6.2, 2), round(1000 / 31.0), round(5 * f)],
     f"x4 : T = 6,2 ms, f = {f:.2f} Hz ; refusés 0,16 (ms non converties), 32 (31 ms prises pour T), 806 (5 f)")
V.ok(abs(POINTS["x4"]["T_div"] * POINTS["x4"]["base"] - 6.2) < 1e-12 and abs(POINTS["x4"]["cinq"] - 31.0) < 1e-9,
     "x4 : schéma, T = 1,55 div × 4 ms = 6,2 ms ; 5T = 31,0 ms")
V.cle(Q["x5"], [domaine(f) == "audible" and f < 300, domaine(f) == "infrason", False, domaine(f) == "ultrason"])
V.ok(abs(POINTS["x5"] - MF.K_F * log10(161)) < 1e-12 and MF.xf(20) < POINTS["x5"] < MF.xf(2e4), "x5 : 161 Hz placé dans la bande audible (échelle logarithmique)")
t_eau, t_air = d / V_EAU, d / V_AIR
V.ok(round(t_eau, 1) == 1.0 and round(t_air - t_eau, 1) == 3.5 and round(V_EAU / V_AIR, 1) == 4.4,
     f"x6 : eau {t_eau:.3f} s ; écart {t_air - t_eau:.2f} s ; rapport {V_EAU / V_AIR:.2f}")
V.ok(abs(POINTS["x6"]["eau"] - t_eau) < 1e-12 and abs(POINTS["x6"]["air"] - t_air) < 1e-12, "x6 : barres proportionnelles (1 cm par seconde)")
V.cle(Q["x6"], [round(t_eau, 1) == 1.0, t_eau > t_air, True, round(V_EAU / V_AIR) == 4, V_EAU < V_AIR])
L4 = 79 + 10 * log10(4)
V.ok(round(L4) == 85 and 121 - 36 == 85 and 121 > 120 and 79 < 85 and POINTS["x7"] == [79, 85, 120, 121],
     f"x7 : 4 cornes : {L4:.1f} dB ; casque 121 − 36 = 85 dB ; échelle 79 / 85 / 120 / 121")
V.cle(Q["x7"], [False, 121 > 120, round(L4) == 85, False, 121 - 36 == 85])
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["5 161", "4 161", "8 161"] and POINTS["x8"] == [161, 161, 161], f"x8 : affichage exécuté {out8} = tableau du corrigé")
sans_n = round(1 / (31.0 / 1000))
V.cle(Q["x8"], [all(o.endswith(" 161") for o in out8), True, sans_n > 161, True, False])
V.ok(sans_n == 32, "x8 : sans la division par n, 32 Hz : cinq fois trop petite")

V.titre("Quiz 1 : émission et propagation")
V.cle(Q["a1"], [c.startswith("la peau vibre") for c in Q["a1"]["choix"]])
tA2 = 1000 / V_AIR
V.vf(Q["a2"], abs(tA2 - 3) < 0.1)
V.ok(round(tA2, 1) == 2.9 and abs(POINTS["a2"] - tA2) < 1e-12, f"a2 : 1 000 ÷ 340 = {tA2:.3f} s")
dA3 = V_AIR * 0.30 / 2
V.saisies(Q["a3"], dA3, Q["a3"]["tolerance"])
V.ok(round(dA3) == 51 and [nb(r) for r in Q["a3"]["refusees"]] == [round(2 * dA3), round(V_AIR / 0.30), round(V_AIR / 0.30 / 2)] and abs(POINTS["a3"] - dA3) < 1e-9,
     "a3 : 340 × 0,30 ÷ 2 = 51 m ; refusés 102 (sans ÷ 2), 1 133 (340 ÷ 0,30), 567")
V.ok(Q["a4"]["gauche"] == ["une harpe", "une flûte de Pan", "un xylophone", "un moustique en vol"]
     and [w.split()[0] for w in Q["a4"]["droite"]] == ["des", "l'air", "des", "des"] and "cordes" in Q["a4"]["droite"][0] and "lames" in Q["a4"]["droite"][2]
     and "ailes" in Q["a4"]["droite"][3], "a4 : harpe → cordes ; flûte de Pan → air ; xylophone → lames ; moustique → ailes")
t_rail, t_air5 = 850 / 5100, 850 / V_AIR
V.ok(t_air5 == 2.5 and round(t_rail, 2) == 0.17 and round(t_air5 - t_rail, 1) == 2.3, f"a5 : air 2,5 s ; rail {t_rail:.3f} s ; écart {t_air5 - t_rail:.2f} s")
V.ok(abs(POINTS["a5"]["rail"] - 1.8 * t_rail) < 1e-12 and abs(POINTS["a5"]["air"] - 1.8 * t_air5) < 1e-12, "a5 : barres proportionnelles (1,8 cm par seconde)")
V.cle(Q["a5"], [t_rail < t_air5, t_air5 == 2.5, abs(t_rail - 6) < 0.5, round(t_air5 - t_rail, 1) == 2.3, False])

V.titre("Quiz 2 : signaux sonores périodiques")
V.cle(Q["b1"], [c.startswith("il se reproduit identique") for c in Q["b1"]["choix"]])
V.vf(Q["b2"], abs(1 / 125 - 0.008) < 1e-15)
V.ok(POINTS["b2"] == 8.0, "b2 : schéma, T = 2 div × 4 ms = 8,0 ms")
T3 = 8.0 * 0.2 / 4
f3 = 1000 / T3
V.saisies(Q["b3"], f3, Q["b3"]["tolerance"])
V.ok(round(f3) == 2500 and [nb(r) for r in Q["b3"]["refusees"]] == [round(1000 / (4 * T3)), round(T3, 1), round(1000 / (2 * T3))]
     and POINTS["b3"]["quatre"] == 8.0, "b3 : 4T = 1,6 ms, T = 0,40 ms, f = 2 500 Hz ; refusés 625 (4T pris pour T), 0,4 (T), 1 250 (2T) ; schéma 4T = 8,0 div")
V.ok(len(Q["b4"]["etapes"]) == 5 and "motif" in Q["b4"]["etapes"][0] and "Multiplier" in Q["b4"]["etapes"][2] and "Diviser" in Q["b4"]["etapes"][3]
     and "inverse" in Q["b4"]["etapes"][4], "b4 : motif → divisions → × base de temps → ÷ nombre de périodes → inverse")
T4 = 7.2 * 5 / 3
V.ok(abs(T4 - 12) < 1e-12 and round(1000 / T4) == 83 and abs(POINTS["b4"]["trois"] - 7.2) < 1e-12, f"b4 : 3T = 36 ms, T = 12 ms, f = {1000 / T4:.1f} Hz ; schéma 3T = 7,2 div")
TA, TB = 6.4 * 0.25 / 2, 5.0 * 0.25
fA, fB = 1000 / TA, 1000 / TB
V.ok(abs(TA - 0.8) < 1e-12 and round(fA) == 1250 and round(fB) == 800 and POINTS["b5"] == {"A": 3.2, "B": 5.0},
     "b5 : T_A = 0,80 ms (1 250 Hz) ; T_B = 1,25 ms (800 Hz) ; schéma 3,2 et 5,0 div")
V.cle(Q["b5"], [abs(TA - 0.8) < 1e-12, round(fB) == 800, fA < fB, abs(10 / TA - 12.5) < 1e-9, False])

V.titre("Quiz 3 : perception d'un son")
V.cle(Q["c1"], [c == "sa fréquence est grande" for c in Q["c1"]["choix"]])
V.vf(Q["c2"], domaine(12) == "ultrason")
V.ok(domaine(12) == "infrason" and POINTS["c2"] < MF.xf(20), "c2 : 12 Hz, infrason (placé à gauche de 20 Hz)")
L3 = 72 + 10 * log10(2)
V.saisies(Q["c3"], L3, Q["c3"]["tolerance"])
V.ok(round(L3) == 75 and [nb(r) for r in Q["c3"]["refusees"]] == [144, 74, 72], f"c3 : 72 + 10 log 2 = {L3:.2f} dB ; refusés 144 (× 2), 74, 72")
attendu4 = {"infrason": "infrason", "audible": None, "ultrason": "ultrason"}
freqs4 = [3, 27.5, 4186, 1.2e5]
V.ok([domaine(x) for x in freqs4] == ["infrason", "audible", "audible", "ultrason"] and Q["c4"]["droite"] == ["infrason", "son audible, grave", "son audible, aigu", "ultrason"]
     and all(abs(POINTS["c4"][i] - MF.xf(freqs4[i])) < 1e-12 for i in range(4)), "c4 : 3 Hz infrason ; 27,5 Hz grave et 4 186 Hz aigu (audibles) ; 120 kHz ultrason")
TA5, TC5 = 5.1 * 2 / 2, 5.1 * 2 / 3
V.ok(round(1000 / TA5) == 196 and round(1000 / TC5) == 294 and abs(TC5 - 3.4) < 1e-12, f"c5 : T_A = 5,1 ms ({1000 / TA5:.1f} Hz) ; T_C = 3,4 ms ({1000 / TC5:.1f} Hz)")
pc5 = POINTS["c5"]
V.ok(abs(2 * pc5["A"] - 5.1) < 0.01 and pc5["A"] == pc5["B"] and abs(3 * pc5["C"] - 5.1) < 0.01 and MF.C5["B"][2] < MF.C5["A"][2],
     f"c5 : schéma, 2T_A = 2T_B = {2 * pc5['A']:.3f} div ; 3T_C = {3 * pc5['C']:.3f} div ; amplitude de B plus petite")
V.cle(Q["c5"], [pc5["A"] == pc5["B"], MF.C5["A"][0] is MF.C5["B"][0], TC5 < TA5, TC5 > TA5, MF.C5["B"][2] < MF.C5["A"][2]])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
