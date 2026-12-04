# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lumière et spectres » (physique-chimie Seconde, notion 512).

Ombres recalculées par Thalès et relues sur les schémas (POINTS) ; durées de propagation recalculées ; conversions de
longueurs d'onde et domaines UV / visible / IR ; ordre des radiations ; lecture d'une raie sur un axe gradué ; raies
des tubes et des éléments comparées ensemble par ensemble ; profils des corps chauds (loi de Planck : maximum relu,
émission plus forte partout quand T augmente) ; programme Python exécuté ; réponses refusées expliquées ; énoncés sans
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

quiz_verif_commun.VERTS += ("legV", "celV", "coteV", "rayonV", "flecheV")  # notes, cotes et tracés verts (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_514.txt", "exercices.txt", "fiche_452.txt"))
C = 3.00e8


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def nb(t):
    return float(t.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def domaine(l):
    return "UV" if l < 400 else ("IR" if l > 800 else "visible")


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:2], P[2:3]], "quiz 1 : partie I ; quiz 2 : II ; quiz 3 : III")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les trois parties du cours")
cours = (DOSSIER / "cours_514.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P) and len(P) == 3, "parties = titres des trois sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")
tout = "".join(q["enonce"] + q["explication"] + "".join(q.get("choix", [])) for q in V.QUESTIONS)
V.ok("énergie" not in tout and "fréquence" not in tout.replace("Erreur fréquente", ""), "pas d'énergie ni de fréquence de la lumière (hors programme de Seconde)")

V.titre("Données")
for mot in ("cathédrale", "statue", "halogène", "638", "3\\,200", "3\\,400", "argon", "krypton", "xénon", "640", "703", "697", "707",
            "$750$ nm", "557", "462", "467", "473", "cartes", "$25$ années", "Saturne", "1{,}35", "4\\,500", "$75$ min", "$400$ km",
            "6\\,000$ km", "Jupiter", "7{,}8", "$300$ nm", "8{,}5", "850", "520", "Aldébaran", "Capella", "Procyon", "Spica",
            "3\\,900", "4\\,900", "6\\,500", "22\\,000", "lithium", "cadmium", "zinc", "460", "468", "480", "509", "610", "644",
            "671", "472", "636", "616", "$5{,}0$ cm", "$2{,}7$ cm", "$6{,}5$ cm", "$35$ cm", "1{,}05", "19{,}5", "$7{,}5$ m",
            "$24$ m", "$8{,}0$ m", "$2{,}5$ m", "fibre", "station spatiale", "New York"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : un spectacle de lumière sur une cathédrale")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$24$ m", "$3\\,200$ K", "$638$ nm", "$2{,}5$ m", "$8{,}0$ m", "source ponctuelle")), "contexte : toutes les données")
tubes = {t: [int(x) for x in re.findall(r"\$(\d+)\$", re.search(t + r" : (.*?)(?: ;|\.|$)", ctx.split("Raies relevées")[1].split("\n")[0]).group(1))]
         for t in "ABCD"}
ref_txt = ctx.split("Raies de référence")[1]
refs = {g: [int(x) for x in re.findall(r"\$(\d+)\$", re.search(g + r" : (.*?)(?: ;|\.|$)", ref_txt).group(1))] for g in ("néon", "argon", "krypton", "xénon")}
V.ok(tubes == MF.TUBES and all(MF.TUBES[t] == refs[MF.GAZ[t]] for t in "ABCD"), f"x5 : tubes {tubes} = schéma ; chaque tube = son gaz de référence")
V.cle(Q["x1"], [c.startswith("elle est opaque") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], domaine(638) == "visible" and 620 <= 638 <= 800)
V.ok(abs(POINTS["x2"] - (638 - 400) * MF.K_V) < 1e-12, "x2 : 638 nm placé dans le rouge, sur l'axe proportionnel")
h_ombre = 2.5 * 24 / 8.0
V.saisies(Q["x3"], h_ombre, Q["x3"]["tolerance"])
V.ok(h_ombre == 7.5 and [nb(r) for r in Q["x3"]["refusees"]] == [round(2.5 * 8.0 / 24, 2), 2.5 * (24 - 8.0) / 8.0, 2.5] and abs(POINTS["x3"] - 7.5) < 1e-9,
     "x3 : 2,5 × 24 ÷ 8,0 = 7,5 m ; refusés 0,83 (rapport inversé), 5 (distance statue-façade), 2,5 (hauteur de la statue) ; schéma 7,5 m")
V.ok(MF.XF == 24 / MF.K_EX and MF.XS == 8.0 / MF.K_EX and MF.HS == 2.5 / MF.K_EX, "épreuve : scène à l'échelle 1 cm pour 5 m")
V.cle(Q["x4"], [c.startswith("un spectre continu, d'origine") for c in Q["x4"]["choix"]])
V.ok(Q["x5"]["droite"] == [MF.GAZ[t] for t in "ABCD"], "x5 : A krypton, B néon, C xénon, D argon")
neon, xenon, kr = MF.TUBES["B"], MF.TUBES["C"], MF.TUBES["A"]
V.cle(Q["x6"], [min(neon) >= 585, max(xenon) < 490, False, domaine(750) == "UV", sorted(neon + kr) == [557, 585, 587, 640, 703]])
p32 = [MF.planck(l, 3200) for l in range(200, 2401, 10)]
p34 = [MF.planck(l, 3400) for l in range(200, 2401, 10)]
pics = POINTS["x7"]
V.ok(all(b > a for a, b in zip(p32, p34)) and pics[1] < pics[0] and abs(pics[0] - 2898e3 / 3200) < 10 and abs(pics[1] - 2898e3 / 3400) < 10,
     f"x7 : 3 400 K au-dessus de 3 200 K partout ; maxima {pics} nm (Wien : {2898e3 / 3200:.0f} et {2898e3 / 3400:.0f})")
ir = sum(MF.planck(l, 3400) for l in range(800, 20000, 2)) / sum(MF.planck(l, 3400) for l in range(100, 20000, 2))
V.ok(ir > 0.5, f"x7 : à 3 400 K, {100 * ir:.0f} % du rayonnement dans l'infrarouge")
V.cle(Q["x7"], [True, pics[1] < pics[0], False, ir == 0, True])
out8 = executer(programme(Q["x8"]["enonce"]))
V.ok(out8 == ["4 15.0", "6 10.0", "8 7.5"] and POINTS["x8"] == [15.0, 10.0, 7.5, 5.0, 2.5], f"x8 : affichage exécuté {out8} = tableau du corrigé")
V.cle(Q["x8"], [out8 == ["4 15.0", "6 10.0", "8 7.5"], True, 2.5 * 24 / 12 == 10.0, 2.5 * 24 / 24 == 2.5, False])

V.titre("Quiz 1 : propagation de la lumière")
V.cle(Q["a1"], [c == "la lumière se propage en ligne droite" for c in Q["a1"]["choix"]])
V.vf(Q["a2"], True)
hA3 = 6.5 * 105 / 35
V.saisies(Q["a3"], hA3, Q["a3"]["tolerance"])
V.ok(abs(hA3 - 19.5) < 1e-12 and [nb(r) for r in Q["a3"]["refusees"]] == [round(6.5 * 35 / 105, 1), 6.5 * 70 / 35, 105 / 35] and abs(POINTS["a3"] - 19.5) < 1e-9,
     "a3 : 6,5 × 105 ÷ 35 = 19,5 cm ; refusés 2,2 (rapport inversé), 13 (distance carte-écran), 3 (rapport seul) ; schéma 19,5 cm")
d4 = [POINTS["a4"][0] * 1e3, POINTS["a4"][1], POINTS["a4"][2] / 60]
V.ok(round(d4[0], 1) == 1.3 and abs(d4[1] - 0.020) < 1e-12 and round(d4[2]) == 43 and Q["a4"]["droite"] == ["$1{,}3$ ms", "$0{,}020$ s", "$43$ min", "un an"],
     f"a4 : {d4[0]:.3f} ms ; {d4[1]:.4f} s ; {d4[2]:.1f} min ; une année-lumière en un an")
t5 = 1.35e12 / C
V.ok(t5 == 4500 and abs(POINTS["a5"] - 75) < 1e-9, "a5 : 1,35 × 10¹² ÷ 3,00 × 10⁸ = 4 500 s = 75 min ; schéma 75 min")
V.cle(Q["a5"], [t5 / 60 == 75, 2 * t5 / 3600 == 2.5, abs(1.35e12 / 9.5e15 - 1.35) < 0.1, True, False])

V.titre("Quiz 2 : lumière blanche et lumières colorées")
V.cle(Q["b1"], [c == {"UV": "ultraviolet"}.get(domaine(300)) for c in Q["b1"]["choix"]])
V.ok(abs(POINTS["b1"] - MF.xL(300)) < 1e-12 and MF.xL(300) < MF.xL(400), "b1 : 300 nm placé à gauche de 400 nm")
V.vf(Q["b2"], True)
l3 = 8.5e-7 / 1e-9
V.saisies(Q["b3"], l3, Q["b3"]["tolerance"])
V.ok(round(l3) == 850 and domaine(l3) == "IR" and [nb(r) for r in Q["b3"]["refusees"]] == [round(8.5e-7 / 1e-6, 2), 85, 8500] and abs(POINTS["b3"] - MF.xL(850)) < 1e-12,
     "b3 : 8,5 × 10⁻⁷ m = 850 nm, infrarouge ; refusés 0,85 (µm), 85 et 8 500 (puissances de 10)")
ordre = [l for _, l, _ in MF.ORDRE_B4]
V.ok(Q["b4"]["etapes"] == [n for n, _, _ in MF.ORDRE_B4] and ordre == sorted(ordre) and domaine(ordre[0]) == "UV" and domaine(ordre[-1]) == "IR"
     and POINTS["b4"] == sorted(POINTS["b4"]), "b4 : UV < violet < vert < orange < rouge < IR (schéma dans le même ordre)")
V.cle(Q["b5"], [True, 495 <= 520 <= 570, False, False, True])

V.titre("Quiz 3 : spectres d'émission")
V.cle(Q["c1"], [c.startswith("un spectre de raies") for c in Q["c1"]["choix"]])
V.vf(Q["c2"], False)
pc2 = POINTS["c2"]
V.ok(pc2[1] < pc2[0] and abs(pc2[0] - 2898e3 / 2500) < 10 and abs(pc2[1] - 2898e3 / 7000) < 10, f"c2 : maxima {pc2} nm : plus chaud, plus court")
l_c3 = 400 + 2.7 * (800 - 400) / 5.0
V.saisies(Q["c3"], l_c3, Q["c3"]["tolerance"])
V.ok(abs(l_c3 - 616) < 1e-9 and [nb(r) for r in Q["c3"]["refusees"]] == [2.7 * 80, 400 + 2.7 * 100, 2.7 * 100] and abs(POINTS["c3"] - 2.7) < 1e-9
     and 616 in MF.RAIES_C3, "c3 : 400 + 2,7 × 80 = 616 nm ; refusés 216 (oubli des 400 nm), 670 et 270 (100 nm par cm) ; schéma raie à 2,7 cm")
V.ok(Q["c4"]["droite"] == ["$3\\,900$ K", "$4\\,900$ K", "$6\\,500$ K", "$22\\,000$ K"] and POINTS["c4"] == sorted(POINTS["c4"]) == [3900, 4900, 6500, 22000]
     and [g.split(",")[0] for g in Q["c4"]["gauche"]] == [n for n, _, _ in MF.ETOILES], "c4 : orangée < jaune < blanche < bleutée (températures croissantes)")
lampe = [int(x) for x in re.findall(r"\$(\d+)\$", Q["c5"]["enonce"].split("lampe :")[1].split(";")[0])]
li = [int(x) for x in re.findall(r"\$(\d+)\$", Q["c5"]["enonce"].split("lithium :")[1].split(";")[0])]
cd = [int(x) for x in re.findall(r"\$(\d+)\$", Q["c5"]["enonce"].split("cadmium :")[1].split(";")[0])]
zn = [int(x) for x in re.findall(r"\$(\d+)\$", Q["c5"]["enonce"].split("zinc :")[1].split(".")[0])]
V.ok(lampe == MF.LAMPE_C5 and li == MF.RAIES_LI and cd == MF.RAIES_CD and zn == MF.RAIES_ZN, "c5 : lectures de l'énoncé = raies du schéma")
V.cle(Q["c5"], [set(cd) <= set(lampe), set(li) <= set(lampe), set(zn) <= set(lampe), False, set(lampe) == set(li) | set(cd)])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
