# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Décrire un mouvement » (physique-chimie Seconde, notion 508).

Positions du lancer recalculées (tableau du contexte, portée, sommet) ; distances, vitesses et conversions recalculées ;
longueurs des vecteurs vitesse relues sur les schémas (POINTS) ; chronophotographies relues (écarts, échelles) ;
programmes Python exécutés et affichages comparés aux affirmations ; énoncés sans vert ; données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import atan2, cos, hypot, pi, radians, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV", "trajV", "numV")  # notes, flèches, trajectoires et numéros verts de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_510.txt", "exercices.txt", "fiche_448.txt"))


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


def nb(texte):
    return float(texte.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[1:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
cours = (DOSSIER / "cours_510.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P), "parties = titres des sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")
V.ok(all("\\mathrm{M_iM" not in q["enonce"] + q["explication"] + "".join(q.get("choix", [])) for q in V.QUESTIONS),
     "écritures M_iM_{i+1} avec accolades (MathJax)")

V.titre("Données")
for mot in ("drone", "télécabine", "kayak", "ferry", "comète", "toupie", "plongeur", "paquebot", "aiguille", "Station spatiale",
            "trottinette", "guépard", "skieur", "tennis", "éolienne", "semi-marathon", "vélo électrique", "poids", "chariot",
            "0{,}25", "0{,}080", "0{,}30", "21{,}1", "12{,}8", "1{,}28", "0{,}12"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : le lancer du poids")
pos, DT = MF.pos, MF.DT
ctx = EXO["contexte"]
lignes = {l.split("|")[1].strip(): [nb(c.strip().strip("$")) for c in l.split("|")[2:-1]] for l in ctx.split("\n") if l.startswith("| $")}
V.ok(lignes["$x$ (m)"] == [round(pos(i * DT)[0], 1) for i in range(4)] and lignes["$y$ (m)"] == [round(pos(i * DT)[1], 1) for i in range(4)],
     f"contexte : tableau = positions calculées toutes les 0,10 s ({lignes['$y$ (m)']})")
xs = POINTS["ex"]["x_sol"]
V.ok(18.5 <= xs < 19.5 and "$19$ m" in ctx and "$12$ cm" in ctx and POINTS["ex"]["n"] == 20, f"contexte : portée {xs:.2f} m ≈ 19 m ; 20 positions dessinées")
V.ok(abs(POINTS["x1"] - 158.3) < 0.1 and ecrit(Q["x1"], "\\approx 160"), "x1 : 19 / 0,12 ≈ 160")
V.cle(Q["x1"], ["très petit" in c for c in Q["x1"]["choix"]])
V.vf(Q["x2"], True)
# x3 : ni droite ni cercle
M = [pos(i * DT) for i in range(POINTS["ex"]["n"])]


def cercle(a, b, c):
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
    return (ux, uy), hypot(ax - ux, ay - uy)


c0, r0 = cercle(M[0], M[9], M[19])
ecart_cercle = max(abs(hypot(m[0] - c0[0], m[1] - c0[1]) - r0) for m in M)
pente = [(M[i + 1][1] - M[i][1]) / (M[i + 1][0] - M[i][0]) for i in range(len(M) - 1)]
V.ok(ecart_cercle > 0.3 and max(pente) - min(pente) > 1, f"x3 : ni droite (pentes {min(pente):.2f} à {max(pente):.2f}) ni cercle (écart {ecart_cercle:.2f} m)")
d_ecarts = [hypot(M[i + 1][0] - M[i][0], M[i + 1][1] - M[i][1]) for i in range(len(M) - 1)]
i_min = d_ecarts.index(min(d_ecarts))
V.ok(all(d_ecarts[i] > d_ecarts[i + 1] for i in range(i_min)) and all(d_ecarts[i] < d_ecarts[i + 1] for i in range(i_min, len(d_ecarts) - 1)),
     "x3 : écarts décroissants jusqu'au sommet puis croissants")
V.cle(Q["x3"], [c == "curviligne" for c in Q["x3"]["choix"]])
d01 = POINTS["x4"]["d"]
V.ok(f"{d01:.2f}" == "1.28" and f"{POINTS['x4']['dx']:.1f}" == "1.0" and f"{POINTS['x4']['dy']:.2f}" == "0.80", f"x4 : M0M1 = √(1,0² + 0,80²) = {d01:.4f} m")
V.saisies(Q["x4"], 1.28 / DT, Q["x4"]["tolerance"])
V.ok(abs(d01 / DT - 12.8) < 0.05, f"x4 : vitesse exacte entre M0 et M1 : {d01 / DT:.3f} m/s")
V.saisies(Q["x5"], 12.8 * 3.6, Q["x5"]["tolerance"])
V.ok(round(12.8 / 3.6, 1) == 3.6 and "3,6" in Q["x5"]["refusees"], "x5 : 12,8 / 3,6 ≈ 3,6 refusé (division au lieu de multiplication)")
L0 = POINTS["x6"]["L0"]
dir01 = atan2(M[1][1] - M[0][1], M[1][0] - M[0][0])
dir910 = atan2(M[10][1] - M[9][1], M[10][0] - M[9][0])
vitesses = [d / DT for d in d_ecarts]
vy_sommet = 8.5 - 9.8 * MF.T_S
V.ok(abs(L0 - POINTS["x6"]["v0"] / 5) < 1e-9 and abs(L0 - 2.56) < 0.01 and POINTS["x6"]["LS"] == 10 / 5 and POINTS["x6"]["dirS"] == 0,
     f"x6 : flèches dessinées {L0:.3f} cm (M0) et {POINTS['x6']['LS']:.1f} cm horizontale (sommet), 1 cm pour 5 m/s")
V.cle(Q["x6"], [True, abs(dir01 - dir910) < 1e-6, abs(L0 - 2.6) < 0.05, max(vitesses) - min(vitesses) < 1e-6, abs(vy_sommet) < 1e-12])
V.ok(all(abs(x) < 1e-9 for x in POINTS["x7"]) and all(abs(pos(i * DT)[0] - 10 * i * DT) < 1e-9 for i in range(20)),
     "x7 : dans le référentiel du chariot (10 m/s), x' = x − 10 t = 0 : trajectoire verticale")
V.cle(Q["x7"], [True, True, False, False, True])
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["10 8", "10 7", "10 6"], f"x8 : affichage exécuté {out8}")
V.ok("x = [0, 1.0, 2.0, 3.0]" in code8 and "y = [2.0, 2.8, 3.5, 4.1]" in code8 and "dt = 0.10" in code8, "x8 : données du programme = tableau du contexte")
vx8, vy8 = [int(l.split()[0]) for l in out8], [int(l.split()[1]) for l in out8]
V.cle(Q["x8"], [set(vx8) == {10}, vy8 == sorted(vy8, reverse=True) and len(set(vy8)) == 3, len(set(out8)) == 1, out8[1] == "10 7", len(out8) == 4])

V.titre("Quiz 1 : système, modèle du point, référentiel")
V.ok(POINTS["a1"] == 8000 and ecrit(Q["a1"], "$8\\,000$"), "a1 : 4 000 m / 0,50 m = 8 000")
V.cle(Q["a1"], ["orientation" in c for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.saisies(Q["a3"], 2.5 + 1.5, Q["a3"]["tolerance"])
V.ok(POINTS["a3"] == 4.0 and "1,0" in Q["a3"]["refusees"], "a3 : 2,5 + 1,5 = 4,0 m/s ; 2,5 − 1,5 = 1,0 refusé")
attendu4 = {"satellite": "géocentrique", "comète": "héliocentrique", "cycliste": "terrestre", "ferry": "du ferry"}
V.ok(all(attendu4[next(k for k in attendu4 if k in g)] in d for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"])), "a4 : paires satellite, comète, cycliste, ferry")
r5 = POINTS["a5"]
V.ok(abs(r5["Terre"] - 74016) < 1 and r5["camion"] == 62500 and r5["paquebot"] == 2500
     and ecrit(Q["a5"], "$74\\,000$", "$62\\,500$", "$2\\,500$"), "a5 : rapports 74 000, 62 500 et 2 500")
V.cle(Q["a5"], [(r5[n] or 0) > 100 for n in ("Terre", "toupie", "camion", "plongeur", "paquebot")])

V.titre("Quiz 2 : référentiel, trajectoire, chronophotographie")
dist = [hypot(MF.RB * cos(radians(90 - 30 * k)), MF.RB * sin(radians(90 - 30 * k))) for k in range(12)]
V.ok(max(dist) - min(dist) < 1e-9, "b1 : les 12 positions dessinées sont à la même distance de l'axe")
V.cle(Q["b1"], [c == "circulaire" for c in Q["b1"]["choix"]])
V.vf(Q["b2"], False)
v_iss = 2 * pi * 6770 / 1.5
V.ok(abs(POINTS["b2"]["alt_km"] - 400) < 1e-6 and round(v_iss, -3) == 28000 and ecrit(Q["b2"], "$28\\,000$ km/h", "$1$ h $30$"),
     f"b2 : orbite à 400 km dessinée à l'échelle ; 2π × 6 770 km / 1,5 h = {v_iss:.0f} km/h")
V.saisies(Q["b3"], 0.8 * 2.0 / 0.25, Q["b3"]["tolerance"])
V.ok(abs(POINTS["b3"]["ecart"] - 0.8) < 1e-9 and abs(POINTS["b3"]["v"] - 6.4) < 1e-9 and "3,2" in Q["b3"]["refusees"] and "0,4" in Q["b3"]["refusees"],
     "b3 : écart dessiné 0,8 cm ; 0,8 / 0,25 = 3,2 et 1,6 × 0,25 = 0,4 refusés")
V.ok(abs(6.4 * 3.6 - 23) < 0.1, "b3 : 6,4 m/s ≈ 23 km/h")
et = Q["b4"]["etapes"]
V.ok(abs(POINTS["b4"]["ecart"] - 1.5) < 1e-9 and abs(1.5 * 1.6 - 2.4) < 1e-9 and abs(2.4 / 0.080 - 30) < 1e-9 and abs(30 * 3.6 - 108) < 1e-9
     and abs(POINTS["b4"]["v"] - 30) < 1e-9, "b4 : 1,5 cm × 1,6 = 2,4 m ; 2,4 / 0,080 = 30 m/s ; 108 km/h")
V.ok(["1{,}5$ cm" in et[0], "2{,}4$ m" in et[1], "= 30$ m/s" in et[2], "108$ km/h" in et[3], "100$ km/h" in et[4]] == [True] * 5,
     "b4 : chaque étape utilise le résultat de la précédente")
e5 = POINTS["b5"]
V.ok(e5 == [0.6, 1.0, 1.4, 1.8] and ecrit(Q["b5"], "$0{,}6$ cm, $1{,}0$ cm, $1{,}4$ cm puis $1{,}8$ cm"), "b5 : écarts dessinés 0,6 ; 1,0 ; 1,4 ; 1,8 cm")
V.cle(Q["b5"], [True, len(set(e5)) == 1, e5 == sorted(e5) and len(set(e5)) == 4, abs(e5[3] / e5[0] - 3) < 1e-9, False])

V.titre("Quiz 3 : vitesse, vecteur vitesse, Python")
V.cle(Q["c1"], [abs(nb(re.search(r"\$(\d+)\$", c).group(1)) - 50 * 3.6) < 1e-9 for c in Q["c1"]["choix"]])
V.ok(round(50 / 3.6) == 14, "c1 : 50 / 3,6 ≈ 14 (erreur fréquente)")
V.vf(Q["c2"], False)
V.saisies(Q["c3"], 21100 / 4500, Q["c3"]["tolerance"])
V.ok(abs(POINTS["c3"] - 4.6889) < 1e-3 and round(21.1 / 1.25, 1) == 16.9 and round(21.1 / 75, 2) == 0.28 and round(21100 / (1.15 * 3600), 1) == 5.1,
     "c3 : 21 100 / 4 500 ≈ 4,7 ; refusés 16,9 (km/h), 0,28 (km/min), 5,1 (1 h 15 = 1,15 h)")
V.ok([("même longueur" in g or "sa longueur augmente" in g or "sa longueur diminue" in g or "tourne" in g) for g in Q["c4"]["gauche"]] == [True] * 4
     and Q["c4"]["droite"] == ["rectiligne uniforme", "rectiligne accéléré", "rectiligne ralenti", "circulaire uniforme"]
     and "augmente" in Q["c4"]["gauche"][1] and "diminue" in Q["c4"]["gauche"][2] and "tourne" in Q["c4"]["gauche"][3],
     "c4 : paires vecteur constant / croissant / décroissant / tournant")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
V.ok(out5 == ["2.0", "3.0", "4.0", "5.0"] and [float(o) for o in out5] == POINTS["c5"] and MF.X5 == [0, 0.6, 1.5, 2.7, 4.2] and "dt = 0.30" in code5,
     f"c5 : affichage exécuté {out5}, positions du schéma = liste du programme")
v5 = [float(o) for o in out5]
V.cle(Q["c5"], [out5[0] == "0.6", len(out5) == 4, len(set(v5)) == 1, all(abs(b - a - 1.0) < 1e-9 for a, b in zip(v5, v5[1:])), out5[-1] == "5.0"])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
