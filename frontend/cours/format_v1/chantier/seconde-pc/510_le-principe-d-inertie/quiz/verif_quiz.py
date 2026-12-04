# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Le principe d’inertie » (physique-chimie Seconde, notion 510).

Positions du colis recalculées (tableau du contexte) ; sommes de forces, poids, poussée et variations de vitesse
recalculées, réponses refusées expliquées ; longueurs de flèches relues sur les schémas (POINTS) ; chronophotographies
relues (écarts) ; programmes Python exécutés et affichages comparés aux affirmations ; énoncés sans vert ; données
absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import hypot
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV", "vitV")  # notes et flèches vertes de ce chapitre (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_512.txt", "exercices.txt", "fiche_450.txt"))
g = 9.8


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


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:2], P[2:4]], "quiz 1 : partie I ; quiz 2 : II ; quiz 3 : III-IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les quatre parties du cours")
cours = (DOSSIER / "cours_512.txt").read_text(encoding="utf-8")
V.ok(all(f". {p}" in cours for p in P) and len(P) == 4, "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("ballon", "rugby", "bouée", "ciment", "palette", "glaçon", "cycliste", "montgolfière", "skieuse", "bowling", "golf", "footballeur",
            "train", "grande roue", "escalator", "drone", "colis", "caillou", "puits", "35$ N", "15$ N", "120$ N", "$50$ N", "130$ N",
            "245", "600$ kg", "360$ N", "22$ km/h", "7{,}0$ kg", "46$ g", "0{,}43", "860", "0{,}010", "$0{,}06$", "4{,}0$ kg", "1{,}5$ kg",
            "8{,}0$ m/s", "$12$ N", "0{,}20$ s", "25$ kg", "39{,}2", "6\\,240", "5\\,880", "$9$ N", "$21$ N", "$11$ N", "$60$ N", "$61$ N",
            "20{,}00", "19{,}80", "19{,}22", "18{,}24", "16{,}86", "pour $40$ N", "pour $100$ N", "pour $10$ N", "pour $25$ N",
            "pour $2{,}5$ m/s", "pour $1{,}5$ m", "pour $1\\,500$ N", "pour $2$ m/s", "pour $500$ N", "0.06", "0.0176"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : un drone lâche un colis")
ctx = EXO["contexte"]
lignes = [l for l in ctx.split("\n") if l.startswith("| $\\mathrm{M")]
tab = [(nb(l.split("|")[2].strip().strip("$")), nb(l.split("|")[3].strip().strip("$")), nb(l.split("|")[4].strip().strip("$"))) for l in lignes]
calc = [(round(0.20 * i, 2), round(8.0 * 0.20 * i, 1), round(20.0 - 0.5 * g * (0.20 * i) ** 2, 2)) for i in range(5)]
V.ok(tab == calc and [(x, y) for _, x, y in tab] == POINTS["ex"]["tab"], f"contexte : tableau = x = 8,0 t et y = 20 − 4,9 t² arrondis ({[y for *_, y in tab]})")
V.ok(all(t in ctx for t in ("$4{,}0$ kg", "$1{,}5$ kg", "$8{,}0$ m/s", "$12$ N", "$0{,}20$ s", "9{,}8$ N/kg", "orienté vers le haut")), "contexte : toutes les données")
V.cle(Q["x1"], [c == "les forces qui s'exercent sur le drone se compensent" for c in Q["x1"]["choix"]])
V.ok(POINTS["x6"] and all(abs(POINTS["x6"][i + 1] - POINTS["x6"][i] - 1.6 / 1.5) < 1e-9 for i in range(4)), "x1, x6 : 1,6 m toutes les 0,20 s (1 cm pour 1,5 m)")
V.vf(Q["x2"], True)
P_tot, f_air = 4.0 * g, 12.0
S = hypot(P_tot, f_air)
V.saisies(Q["x3"], S, Q["x3"]["tolerance"])
V.ok(round(S, 1) == 41.0 and abs(P_tot ** 2 + f_air ** 2 - 1680.64) < 1e-9 and ecrit(Q["x3"], "1\\,680{,}64"), f"x3 : √(39,2² + 12²) = {S:.3f} N")
V.ok([nb(r) for r in Q["x3"]["refusees"]] == [round(P_tot + f_air, 1), round(P_tot - f_air, 1), round(P_tot, 1)], "x3 : refusés 51,2 (somme), 27,2 (différence), 39,2 (poids seul)")
V.ok(abs(POINTS["x3"]["somme"] - S / 10) < 1e-9 and abs(POINTS["x3"]["P"] - 3.92) < 1e-9 and abs(POINTS["x3"]["f"] - 1.2) < 1e-9,
     f"x3 : flèches 3,92 cm et 1,2 cm, somme {POINTS['x3']['somme']:.2f} cm (1 cm pour 10 N)")
Fx, Fy = POINTS["x4"]["F"]
V.ok(Fx > 0 and Fy > 0 and abs(hypot(Fx, Fy) - S / 25) < 1e-9, f"x4 : F⃗ dessinée vers le haut et l'avant, {hypot(Fx, Fy):.2f} cm (1 cm pour 25 N), {POINTS['x4']['angle']:.0f}° de la verticale")
V.cle(Q["x4"], [("41" in c and "haut" in c and "avant" in c) for c in Q["x4"]["choix"]])
v1, v2 = POINTS["x5"]["v1"], POINTS["x5"]["v2"]
V.ok(abs(v1[0] - 8.0) < 1e-9 and abs(v1[1] + 2.9) < 1e-9 and abs(v2[0] - 8.0) < 1e-9 and abs(v2[1] + 4.9) < 1e-9, "x5 : v⃗1 (8,0 ; −2,9) et v⃗2 (8,0 ; −4,9) d'après le tableau")
dv = hypot(v2[0] - v1[0], v2[1] - v1[1])
V.saisies(Q["x5"], dv, Q["x5"]["tolerance"])
V.ok(abs(dv - 2.0) < 1e-9 and abs(POINTS["x5"]["L_dv"] - 0.8) < 1e-9 and abs((18.24 - 19.22) - (19.22 - 19.80) + 0.40) < 1e-9,
     "x5 : Δv = 2,0 m/s (0,8 cm pour 1 cm pour 2,5 m/s) ; −0,98 − (−0,58) = −0,40 refusé")
V.ok(abs(g * 0.20 - 1.96) < 1e-9, "x6 : g Δt = 1,96 m/s")
V.cle(Q["x6"], [abs(dv - g * 0.20) < 0.1, False, True, False, all(abs(MF.POS_X[i][0] - 8.0 * MF.T_X[i]) < 1e-9 for i in range(5))])
P_dr = 2.5 * g
somme7 = P_tot - P_dr
dv7 = somme7 * 0.10 / 2.5
V.ok(abs(somme7 - 14.7) < 1e-9 and abs(POINTS["x7"]["N"] - somme7) < 1e-9 and abs(POINTS["x7"]["somme"] - 1.47) < 1e-9 and round(dv7, 2) == 0.59,
     f"x7 : 39,2 − 24,5 = 14,7 N vers le haut (flèche 1,47 cm) ; Δv = {dv7:.3f} m/s")
V.cle(Q["x7"], [True, abs(somme7 - 14.7) < 1e-9, False, round(dv7, 2) == 0.59, False])
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["-1.9", "-2.0", "-2.0"] and [float(o) for o in out8] == POINTS["x8"], f"x8 : affichage exécuté {out8} = tableau du corrigé")
V.ok("y = [20.00, 19.80, 19.22,\n     18.24, 16.86]" in code8 and "dt = 0.20" in code8, "x8 : données du programme = tableau du contexte")
xs = [x for _, x, _ in tab]
V.cle(Q["x8"], [all(float(o) < 0 for o in out8), all(abs(float(o) + 1.96) < 0.1 for o in out8), len(out8) == 4, False,
                len({round(xs[i + 1] - xs[i], 6) for i in range(4)}) == 1])

V.titre("Quiz 1 : système et somme des forces")
V.cle(Q["a1"], [c.startswith("son centre de gravité G ; on ne décrit plus sa rotation") for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.ok(POINTS["a2"] == (35 - 15) / 10, "a2 : somme 20 N, flèche de 2,0 cm (1 cm pour 10 N)")
S3 = hypot(120, 50)
V.saisies(Q["a3"], S3, Q["a3"]["tolerance"])
V.ok(S3 == 130 and abs(POINTS["a3"]["somme"] - 3.25) < 1e-9 and POINTS["a3"]["F1"] == 3.0 and POINTS["a3"]["F2"] == 1.25
     and [nb(r) for r in Q["a3"]["refusees"]] == [170, 70, round(hypot(120, 0) ** 2 - 50 ** 2) ** 0.5 // 1],
     "a3 : √(120² + 50²) = 130 N ; flèches 3,0 / 1,25 / 3,25 cm ; refusés 170, 70, 109")
attendu4 = [12 + 9, 12 - 9, 0, hypot(11, 60)]
V.ok(hypot(11, 60) == 61 and Q["a4"]["droite"][0].startswith("$21$") and Q["a4"]["droite"][1].startswith("$3$") and "nul" in Q["a4"]["droite"][2]
     and Q["a4"]["droite"][3] == "$61$ N" and attendu4 == [21, 3, 0, 61], "a4 : 21 N, 3 N, vecteur nul, 61 N")
V.ok(round(25 * g) == 245 and abs(POINTS["a5"] - 2.45) < 1e-9, "a5 : 25 × 9,8 = 245 N ; flèches de 2,45 cm (1 cm pour 100 N)")
V.cle(Q["a5"], [True, False, False, True, True])

V.titre("Quiz 2 : le principe d'inertie")
V.cle(Q["b1"], [c == "rectiligne uniforme" for c in Q["b1"]["choix"]])
V.vf(Q["b2"], True)
P3 = 600 * g
V.saisies(Q["b3"], P3 + 360, Q["b3"]["tolerance"])
V.ok(abs(P3 - 5880) < 1e-9 and [nb(r) for r in Q["b3"]["refusees"]] == [5880, 5520, 360], "b3 : 600 × 9,8 = 5 880 N ; poussée 6 240 N ; refusés 5 880, 5 520, 360")
V.ok(abs(POINTS["b3"]["haut"] - (POINTS["b3"]["P"] + POINTS["b3"]["f"])) < 1e-9 and abs(POINTS["b3"]["haut"] - 6240 / 1500) < 1e-9,
     f"b3 : barres de même longueur ({POINTS['b3']['haut']:.2f} cm, 1 cm pour 1 500 N)")
V.ok(len(Q["b4"]["etapes"]) == 4 and "cercle" in Q["b4"]["etapes"][0] and "Contraposée" in Q["b4"]["etapes"][2], "b4 : observation → non rectiligne → contraposée → attraction")
b5 = POINTS["b5"]
V.ok(len({round(e, 9) for e in b5["A"]}) == 1 and all(b5["B"][i] < b5["B"][i + 1] for i in range(3)) and max(b5["C"]) - min(b5["C"]) < 1e-3,
     f"b5 : A écarts égaux {b5['A'][0]} ; B croissants {b5['B']} ; C écarts égaux sur un arc {b5['C']}")
V.cle(Q["b5"], [True, False, False, True, True])

V.titre("Quiz 3 : variation du vecteur vitesse, chute libre")
c1 = POINTS["c1"]
V.ok(all(c1["ecarts"][i] < c1["ecarts"][i + 1] for i in range(3)) and c1["v2"] > c1["v1"], f"c1 : écarts croissants {c1['ecarts']} ; v⃗2 plus long que v⃗1")
V.cle(Q["c1"], [c == "parallèle à la piste, dans le sens du mouvement" for c in Q["c1"]["choix"]])
V.vf(Q["c2"], False)
V.ok(all(abs(POINTS["c2"][i] - g * 0.20 * (i + 1)) < 1e-9 for i in range(3)), "c2 : vitesses 1,96 ; 3,92 ; 5,88 m/s pour les deux objets")
v3 = 860 * 0.010 / 0.43
V.saisies(Q["c3"], v3, Q["c3"]["tolerance"])
V.ok(abs(v3 - 20) < 1e-9 and round(860 / 0.43) == 2000 and round(860 * 0.010, 1) == 8.6 and round(860 * 0.010 * 0.43, 1) == 3.7
     and abs(POINTS["c3"]["F"] - 1.72) < 1e-9 and abs(POINTS["c3"]["dv"] - 2.0) < 1e-9, "c3 : 20 m/s ; refusés 2 000, 8,6, 3,7 ; flèches 1,72 et 2,0 cm")
V.ok(round(0.43 * g, 1) == 4.2, "c3 : poids 4,2 N, négligeable devant 860 N")
V.ok(Q["c4"]["droite"] == ["$\\Delta\\vec{v}$ dans le sens du mouvement", "$\\Delta\\vec{v}$ opposé au mouvement",
                           "$\\Delta\\vec{v}$ perpendiculaire au mouvement", "$\\Delta\\vec{v}$ nul"]
     and "démarre" in Q["c4"]["gauche"][0] and "monter" in Q["c4"]["gauche"][1] and "tourne" in Q["c4"]["gauche"][2] and "vitesse constante" in Q["c4"]["gauche"][3],
     "c4 : démarre / monte / tourne / vitesse constante en ligne droite")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
V.ok(out5 == ["9.8", "9.8", "9.8"], f"c5 : affichage exécuté {out5}")
y5 = [4.9 * (0.06 * i) ** 2 for i in range(5)]
V.ok([round(y, 4) for y in y5] == MF.Y_C5 and "y = [0, 0.0176, 0.0706,\n     0.1588, 0.2822]" in code5, "c5 : positions = 4,9 t² arrondies au dixième de mm")
V.ok([round(v, 2) for v in POINTS["c5"]] == [0.29, 0.88, 1.47, 2.06], "c5 : vitesses 0,29 ; 0,88 ; 1,47 ; 2,06 m/s (corrigé)")
V.cle(Q["c5"], [out5 == ["9.8"] * 3, len(POINTS["c5"]) == 5, True, False, all(POINTS["c5"][i] < POINTS["c5"][i + 1] for i in range(3))])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
