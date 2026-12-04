# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lentilles minces et vision » (physique-chimie Seconde, notion 514).

Positions d'images recalculées (relation de conjugaison, en interne) et relues sur les constructions (POINTS) ;
grandissements γ = OA'/OA avec leurs signes ; tailles sur la rétine par Thalès ; programme Python exécuté ;
réponses refusées expliquées ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("legV", "celV", "rayV", "coteV", "ecranV", "tacheV")  # notes, cotes, rayons et écrans verts (corrigés)

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_516.txt", "exercices.txt", "fiche_454.txt"))


def conj(f, oa):
    """Position de l'image (relation de conjugaison, contrôle interne seulement)."""
    return 1 / (1 / f + 1 / oa)


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def nb(t):
    return float(t.replace("−", "-").replace("{,}", ".").replace(",", "."))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : lentilles et foyers ; quiz 2 : construction ; quiz 3 : grandissement et œil")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
cours = (DOSSIER / "cours_516.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5, "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Données")
for mot in ("maquette", "club", "$9{,}5$", "$35$ cm", "$14$ cm", "23", "$3{,}8$", "0{,}4$", "4{,}6", "4{,}5", "9{,}2", "18{,}4",
            "bijoutier", "$2{,}5$ cm", "$11$ cm", "carton", "bougie", "7{,}2", "$28$", "$21$", "7{,}0", "la Lune", "avion", "aiguille",
            "2{,}5$ fois", "2{,}2", "5{,}5", "-1{,}6$", "$55$", "$88$", "éolienne", "$120$", "1{,}9", "0{,}95", "140"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Épreuve : une maquette d'œil")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$14$ cm de la lentille", "$9{,}5$ cm", "$35$ cm", "distance focale $10$ cm", "recule l'écran", "très éloigné")),
     "contexte : écran à 14 cm, AB = 9,5 cm à 35 cm, f'2 = 10 cm, image floue avec L1")
oa1, ab1 = POINTS["L1"]
oa2, ab2 = POINTS["L2"]
V.ok(oa1 > MF.ECRAN and abs(oa1 - conj(14, -35)) < 1e-12 and round(oa1, 1) == 23.3, f"L1 (f' = 14 cm) : image à {oa1:.2f} cm, derrière l'écran (floue)")
V.ok(abs(oa2 - 14) < 1e-12 and abs(ab2 / 9.5 + 0.4) < 1e-12, f"L2 (f' = 10 cm) : image à {oa2:.2f} cm = écran, γ = {ab2 / 9.5:.3f}")
V.cle(Q["x1"], [c == "ses bords sont plus minces que son centre" for c in Q["x1"]["choix"]])
V.vf(Q["x2"], POINTS["x2"] == 14)
x3 = POINTS["x3"]
V.ok(abs(x3[0] - oa1) < 1e-9 and abs(x3[1] - ab1) < 1e-9 and x3[2] - x3[3] > 3, f"x3 : B'1 à {x3[0]:.2f} cm (schéma) ; tache de {x3[2] - x3[3]:.1f} cm sur l'écran")
V.cle(Q["x3"], [oa1 > 14, oa1 < 14, 35 < 14, False])
V.ok([g.split(",")[0] for g in Q["x4"]["gauche"]] == ["le diaphragme", "la lentille convergente", "l'écran", r"le remplacement de $L_1$ par $L_2$"]
     and Q["x4"]["droite"] == ["l'iris", "la cornée et le cristallin", "la rétine", "l'accommodation"], "x4 : diaphragme → iris, lentille → cornée et cristallin, écran → rétine, L1 → L2 : accommodation")
g5 = 14 / -35
V.saisies(Q["x5"], g5, Q["x5"]["tolerance"])
V.ok([nb(r) for r in Q["x5"]["refusees"]] == [-g5, -35 / 14, 35 / 14] and abs(POINTS["x5"][0] - 14) < 1e-9 and abs(POINTS["x5"][1] - 9.5 * g5) < 1e-9
     and round(9.5 * abs(g5), 1) == 3.8, "x5 : γ = −0,4 (construction : A' sur l'écran, A'B' = −3,8 cm) ; refusés 0,4 (signe), −2,5 et 2,5 (quotient inversé)")
V.cle(Q["x6"], [10 < 14, False, 10 < 14, 2 * 10 == 20, False])
out7 = executer(programme(Q["x7"]["enonce"]))
V.ok(out7 == ["-35 -0.4 3.8", "-70 -0.2 1.9", "-140 -0.1 0.95"] and [round(t, 2) for t in POINTS["x7"]] == [3.8, 1.9, 0.95],
     f"x7 : affichage exécuté {out7} = tableau du corrigé")
V.cle(Q["x7"], [True, False, out7[1].endswith("1.9"), False, out7[-1] == "-140 -0.1 0.95"])
x8 = 95 * 17 / 350
V.ok(round(x8, 1) == 4.6 and POINTS["x8"] == x8, f"x8 : A'B' = 95 × 17 / 350 = {x8:.3f} mm")
V.cle(Q["x8"], [True, round(x8, 1) == 4.6, False, True, False])

V.titre("Quiz 1 : lentilles et foyers")
V.cle(Q["a1"], [c.startswith("est convergente : ses bords sont plus minces") for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
a3 = 4.6 * 4 / 2
V.saisies(Q["a3"], a3, Q["a3"]["tolerance"])
V.ok(round(a3, 1) == 9.2 and POINTS["a3"] == a3 and [nb(r) for r in Q["a3"]["refusees"]] == [round(4.6 * 4, 1), 4.6 / 2, 4.6],
     "a3 : f' = 4,6 × 4 / 2 = 9,2 cm ; refusés 18,4 (FF'), 2,3 (sans échelle), 4,6 (FF' sur le schéma)")
V.ok(Q["a4"]["droite"][0].startswith("la droite perpendiculaire") and "extérieur" in Q["a4"]["droite"][2] and "intérieur" in Q["a4"]["droite"][3],
     "a4 : axe, centre, symboles convergente (pointes vers l'extérieur) et divergente (vers l'intérieur)")
V.cle(Q["a5"], [2.5 < 11, False, True, 2 * 2.5 == 5.0, False])

V.titre("Quiz 2 : construire l'image")
xi, yi, y3 = POINTS["b1"]
V.ok(abs(xi - conj(MF.B1_F, MF.B1_XB)) < 1e-12 and abs(y3 - yi) < 1e-12, "b1 : le rayon (3) corrigé, parallèle à l'axe, passe par B' (intersection de (1) et (2))")
V.cle(Q["b1"], [c.startswith("le rayon (3)") for c in Q["b1"]["choix"]])
V.vf(Q["b2"], False)
oa3, ab3 = POINTS["b3"]
V.ok(abs(oa3 - conj(12, -28)) < 1e-9 and round(oa3, 1) == 21.0 and round(oa3 / 10, 2) == 2.1 and round(ab3, 1) == -5.4,
     f"b3 : OA' = {oa3:.2f} cm (2,1 cm sur le schéma), A'B' = {ab3:.2f} cm")
V.saisies(Q["b3"], oa3, Q["b3"]["tolerance"])
V.ok([nb(r) for r in Q["b3"]["refusees"]] == [2.1, 12, 28], "b3 : refusés 2,1 (sans échelle), 12 (écran au foyer), 28 (distance de l'objet)")
V.ok(Q["b4"]["etapes"][0].startswith("choisir une échelle") and "placer" in Q["b4"]["etapes"][1] and "deux rayons" in Q["b4"]["etapes"][2]
     and "intersection" in Q["b4"]["etapes"][3] and "perpendiculaire" in Q["b4"]["etapes"][4], "b4 : échelle → placement → rayons → B' → A'")
b5 = POINTS["b5"]
V.ok(abs(b5[14.0][0] - 14) < 1e-9 and abs(b5[14.0][1] + 1) < 1e-9 and b5[10.0][0] > 14 and abs(b5[10.0][1]) > 1 and 5.0 < 7.0,
     f"b5 : à 14 cm, image à 14 cm, γ = −1 ; à 10 cm, image à {b5[10.0][0]:.1f} cm, agrandie ; à 5,0 cm < f', pas d'image réelle")
V.cle(Q["b5"], [True, True, False, abs(b5[10.0][1]) < 1, True])

V.titre("Quiz 3 : grandissement et œil")
V.ok(abs(POINTS["c1"] + 5.5) < 1e-12, "c1 : 2,2 cm × (−2,5) = −5,5 cm")
V.cle(Q["c1"], [c == "renversée et $2{,}5$ fois plus grande que l'objet" for c in Q["c1"]["choix"]])
xr2, fb = POINTS["c2"]
V.vf(Q["c2"], fb > xr2)
V.ok(fb < xr2, f"c2 : cristallin bombé, f' = {fb:.2f} < {xr2} (unités du schéma)")
g3 = 88 / -55
V.saisies(Q["c3"], g3, Q["c3"]["tolerance"])
V.ok(abs(POINTS["c3"] - g3) < 1e-12 and [nb(r) for r in Q["c3"]["refusees"]] == [-g3, -55 / 88, 55 / 88], "c3 : γ = 88 / (−55) = −1,6 (schéma) ; refusés 1,6 et ±0,625")
V.ok(len(Q["c4"]["gauche"]) == 4 and "repos" in Q["c4"]["droite"][0] and "bombé" in Q["c4"]["droite"][1] and "iris" in Q["c4"]["droite"][2]
     and "presbytie" in Q["c4"]["droite"][3], "c4 : avion → repos ; aiguille → bombé ; soleil → iris ; 60 ans → presbytie")
c5 = 120 * 0.017 / 2000
V.ok(round(c5 * 1000, 1) == 1.0 and round(0.017 / 2000 * 1e6, 1) == 8.5 and round(120 * 0.017 / 1000 * 1000, 1) == 2.0 and POINTS["c5"] == c5,
     f"c5 : A'B' = {c5 * 1000:.2f} mm ; γ = −8,5 × 10⁻⁶ ; à 1,0 km : {120 * 0.017 / 1000 * 1000:.2f} mm")
V.cle(Q["c5"], [True, True, False, True, False])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
