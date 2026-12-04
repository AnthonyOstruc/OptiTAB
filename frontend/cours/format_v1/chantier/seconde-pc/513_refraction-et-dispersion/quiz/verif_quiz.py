# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Réfraction et dispersion » (physique-chimie Seconde, notion 513).

Angles de réfraction recalculés par n1 sin i1 = n2 sin i2 (et relus sur les schémas, POINTS) ; réflexions (r = i1,
miroirs en angle droit : rayon de retour antiparallèle) ; vitesses v = c / n ; mesures de l'épreuve cohérentes avec
n = 2,17 et pente ajustée ; dispersion (violet plus dévié, au prisme comme au dioptre) ; programme Python exécuté ;
réponses refusées expliquées ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import asin, degrees, radians, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "celV", "arcV", "rayV")  # notes, angles et rayons verts (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_515.txt", "exercices.txt", "fiche_453.txt"))
C = 3.00e8


def refr(n1, n2, i1):
    return degrees(asin(n1 * sin(radians(i1)) / n2))


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def nb(t):
    return float(t.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:3], P[3:5], P[5:6]], "quiz 1 : sous-parties 1 à 3 ; quiz 2 : 4 et 5 ; quiz 3 : dispersion")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les six parties du cours")
cours = (DOSSIER / "cours_515.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P) and len(P) == 6, "parties = titres des cinq sous-parties de la section I et de la section II du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("gemmologue", "zircone", "2{,}17", "9{,}1", "15{,}3", "20{,}7", "24{,}7", "22{,}0", "13{,}7", "$2{,}15$", "2{,}22",
            "20{,}9", "20{,}2", "glycérine", "2{,}04", "1{,}47", "saphir", "$1{,}77$", "moissanite", "2{,}65", "$28°$", "$62°$",
            "quartz", "1{,}54", "18{,}9", "52{,}6", "45{,}0", "hublot", "sous-marin", "1{,}52", "$1{,}34$", "46{,}8", "fontaine",
            "49{,}7", "0{,}763", "silicone", "1{,}40", "0{,}71", "crown", "1{,}514", "1{,}532", "34{,}4", "34{,}9", "lustre", "arrosage",
            "brûlante", "catadioptre", "0{,}461", "1{,}38", "6{,}51"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : diamant ou imitation ?")
ctx = EXO["contexte"]
mes = [(int(a), nb(b)) for a, b in re.findall(r"\$i_1 = (\d+)°\$ : \$i_2 = ([\d{},]+)°\$", ctx)]
V.ok(mes == MF.MESURES and all(round(refr(1.0, 2.17, a), 1) == b for a, b in mes), f"contexte : mesures {mes} = schémas, cohérentes avec n = 2,17")
V.ok(all(t in ctx for t in ("$c = 3{,}00 \\times 10^{8}$ m/s", "$2{,}42$", "$2{,}17$", "laser vert", "($n = 1{,}00$)")), "contexte : toutes les données")
V.cle(Q["x1"], [c == "le rayon réfracté" for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
V.ok(90 - 35 == 55, "x2 : r = 35° avec la normale, 55° avec la surface")
v3 = C / 2.17
V.ok(round(v3 / 1e8, 2) == 1.38 and abs(POINTS["x3"] - v3 / 1e8) < 1e-12 and round(C * 2.17 / 1e8, 2) == 6.51, f"x3 : v = {v3:.4g} m/s ; refusé 6,51 (c × n)")
V.cle(Q["x3"], [c.startswith("$1{,}38") for c in Q["x3"]["choix"]])
i4 = refr(1.0, 2.42, 65)
V.saisies(Q["x4"], i4, Q["x4"]["tolerance"])
rad4 = degrees(asin(sin(65) / 2.42))
V.ok(round(i4, 1) == 22.0 and [nb(r) for r in Q["x4"]["refusees"]] == [round(65 / 2.42, 1), 90 - round(i4), round(rad4)] and abs(POINTS["x4"] - i4) < 1e-12,
     f"x4 : i2 = {i4:.3f}° ; refusés 26,9 (angles divisés), 68 (angle avec la surface), 20 (calculatrice en radians : {rad4:.2f}°)")
V.ok(Q["x5"]["etapes"][0].startswith("mesurer") and "calculer" in Q["x5"]["etapes"][1] and "placer" in Q["x5"]["etapes"][2]
     and "alignés" in Q["x5"]["etapes"][3] and "pente" in Q["x5"]["etapes"][4], "x5 : mesures → sinus → points → alignement → indice par la pente")
pts6, p6 = POINTS["x6"]
ecart = max(abs(y - p6 * x) for x, y in pts6)
ratios = [b / a for a, b in MF.MESURES]
V.ok(ecart < 0.003 and round(p6, 3) == 0.461 and round(1 / p6, 2) == 2.17 and max(ratios) - min(ratios) > 0.05,
     f"x6 : pente ajustée {p6:.4f} (écart max {ecart:.4f}), n = {1 / p6:.3f} ; rapports i2/i1 de {min(ratios):.2f} à {max(ratios):.2f}")
V.cle(Q["x6"], [ecart < 0.003, max(ratios) - min(ratios) < 0.01, round(p6, 2) == 0.46, False, round(1 / p6, 2) == 2.17])
t_r, t_v = refr(1.0, 2.15, 50), refr(1.0, 2.22, 50)
V.ok(round(t_r, 1) == 20.9 and round(t_v, 1) == 20.2 and POINTS["x7"] == (t_r, t_v), f"x7 : rouge {t_r:.2f}°, violet {t_v:.2f}° (schéma)")
V.cle(Q["x7"], [round(t_r, 1) == 20.9 and round(t_v, 1) == 20.2, t_v < t_r, False, False, True])
out8 = executer(programme(Q["x8"]["enonce"]))
V.ok(out8 == ["20 2.16", "35 2.17", "65 2.17"] and POINTS["x8"] == [2.16, 2.17, 2.17], f"x8 : affichage exécuté {out8} = tableau du corrigé")
V.cle(Q["x8"], [True, out8 == ["20 2.16", "35 2.17", "65 2.17"], False, round(refr(1.0, 2.42, 35), 1) == 13.7, False])

V.titre("Quiz 1 : vocabulaire, réflexion et indice")
V.cle(Q["a1"], [c == "$0°$" for c in Q["a1"]["choix"]])
V.vf(Q["a2"], 90 - 20 == 20)
V.ok(POINTS["a2"] == 70 and MF.I_A2 == 70, "a2 : i1 = 90 − 20 = 70° ; r = 70° (schéma)")
n3 = 3.00 / 2.04
V.saisies(Q["a3"], n3, Q["a3"]["tolerance"])
V.ok(round(n3, 2) == 1.47 and [nb(r) for r in Q["a3"]["refusees"]] == [round(2.04 / 3.00, 2), round(3.00 * 2.04, 2), round(3.00 - 2.04, 2)],
     "a3 : n = 3,00 / 2,04 ≈ 1,47 ; refusés 0,68 (v/c), 6,12 (c × v), 0,96 (c − v)")
vit = [3.00 / n for _, n in MF.A4]
V.ok([f"${fr_}" for fr_ in [f"{v:.2f}".replace(".", "{,}") for v in vit]] == [d.split(" \\times")[0] for d in Q["a4"]["droite"]]
     and [g.split(" (")[0] for g in Q["a4"]["gauche"]] == [n for n, _ in MF.A4] and POINTS["a4"] == vit,
     "a4 : v = c / n : 3,00 ; 2,29 ; 1,69 ; 1,13 (× 10⁸ m/s), barres proportionnelles")
a5 = POINTS["a5"]
V.ok(all(abs(a + b) < 1e-12 for a, b in zip(a5["d_retour"], a5["d_aller"])) and abs(degrees(asin(abs(a5["d_aller"][1]))) - 62) < 1e-9,
     "a5 : rayon de retour antiparallèle ; incidence sur le miroir vertical : 62°")
V.cle(Q["a5"], [True, False, True, True, False])

V.titre("Quiz 2 : loi de la réfraction")
b1 = refr(1.0, 1.54, 30)
V.ok(round(b1, 1) == 18.9 and b1 < 30 and abs(POINTS["b1"] - b1) < 1e-12, f"b1 : i2 = {b1:.2f}° < 30°")
V.cle(Q["b1"], [c == "se rapproche de la normale" for c in Q["b1"]["choix"]])
b2 = refr(1.0, 1.33, 70)
V.vf(Q["b2"], abs(b2 - 70 / 1.33) < 0.1)
V.ok(round(b2, 1) == 45.0 and round(70 / 1.33, 1) == 52.6 and POINTS["b2"] == (b2, 70 / 1.33), f"b2 : i2 = {b2:.2f}°, et non {70 / 1.33:.1f}°")
b3 = refr(1.52, 1.34, 40)
V.saisies(Q["b3"], b3, Q["b3"]["tolerance"])
V.ok(round(b3, 1) == 46.8 and [nb(r) for r in Q["b3"]["refusees"]] == [round(refr(1.34, 1.52, 40), 1), round(40 * 1.52 / 1.34, 1), 40] and abs(POINTS["b3"] - b3) < 1e-12,
     f"b3 : i2 = {b3:.2f}° ; refusés 34,5 (indices inversés), 45,4 (angles), 40 (pas de déviation)")
b4 = refr(1.33, 1.0, 35)
V.ok(round(b4, 1) == 49.7 and abs(POINTS["b4"] - b4) < 1e-12 and Q["b4"]["etapes"][0].startswith("tracer") and "sin^{-1}" in Q["b4"]["etapes"][3]
     and Q["b4"]["etapes"][4].startswith("vérifier"), f"b4 : normale → indices → sin i2 → sin⁻¹ → contrôle ; i2 = {b4:.2f}°")
V.ok(round(sin(35), 3) == -0.428 and round(sin(radians(35)), 3) == 0.574 and round(1.33 * sin(radians(35)), 3) == 0.763,
     "b4 : sin 35 en radians ≈ −0,428 au lieu de 0,574 ; 1,33 × sin 35° ≈ 0,763")
pts5 = POINTS["b5"]
V.ok(all(abs(y - x / MF.N_SIL) < 1e-12 for x, y in pts5) and abs(0.50 / 0.70 - 1 / 1.40) < 1e-12, "b5 : points sur la droite de pente 1/1,40, qui passe par (0,70 ; 0,50)")
V.cle(Q["b5"], [True, round(0.50 / 0.70, 2) == 0.71, 1.40 < 1, False, round(0.70 / 0.50, 2) == 1.40])

V.titre("Quiz 3 : dispersion")
nv, nr = POINTS["c1"]
V.ok(abs(nv - 1.532) < 1e-9 and abs(nr - 1.514) < 1e-9 and nv > nr, "c1 : indice du crown 1,532 (400 nm) > 1,514 (700 nm)")
V.cle(Q["c1"], [c == "violette" for c in Q["c1"]["choix"]])
dev = POINTS["c2"]
V.vf(Q["c2"], dev[700] > dev[410])
V.ok(dev[410] > dev[700], f"c2 : déviations au prisme : violet {dev[410]:.1f}°, rouge {dev[700]:.1f}°")
c_r, c_v = refr(1.0, 1.514, 60), refr(1.0, 1.532, 60)
V.saisies(Q["c3"], c_v, Q["c3"]["tolerance"])
V.ok(round(c_v, 1) == 34.4 and [nb(r) for r in Q["c3"]["refusees"]] == [round(c_r, 1), round(60 / 1.532, 1), round(60 - round(c_v, 1), 1)] and POINTS["c3"] == (c_r, c_v),
     f"c3 : violet {c_v:.2f}° ; refusés 34,9 (indice du rouge), 39,2 (angles), 25,6 (déviation 60 − 34,4)")
V.ok(len(Q["c4"]["gauche"]) == 4 and "prismes" in Q["c4"]["droite"][0] and "gouttelettes" in Q["c4"]["droite"][1] and "température" in Q["c4"]["droite"][2]
     and "traits" in Q["c4"]["droite"][3], "c4 : lustre → prismes ; jet → gouttelettes ; route → indice de l'air ; spectroscope → réseau")
s5 = POINTS["c5"]
V.ok(s5[410][0] < s5[700][0] and s5[410][1] < s5[700][1], "c5 : dans la plaque, le violet plus près de la normale ; sorties parallèles à l'incident (même direction tracée)")
V.cle(Q["c5"], [True, True, False, True, False])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
