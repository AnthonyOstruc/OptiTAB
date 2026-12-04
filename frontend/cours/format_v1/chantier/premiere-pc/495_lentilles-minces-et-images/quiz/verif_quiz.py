# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lentilles minces et images » (physique-chimie Première, notion 495).

Vergences (f' en mètres), relation de conjugaison avec les signes, grandissement, nature des images (réelle ou
virtuelle, droite ou renversée, réduite ou agrandie), mesure graphique de f', accommodation (distance cristallin-
rétine fixe) ; les trois programmes Python des énoncés sont EXÉCUTÉS et leurs affichages comparés au texte ; les
constructions des figures sont recalculées (les rayons particuliers passent exactement par l'image donnée par la
conjugaison) ; données absentes du cours, des exercices et de la fiche ; distracteurs des saisies = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def nombre(t):
    """Premier nombre d'un texte LaTeX ($6{,}7$, $-20$, $1\\,500$…)."""
    m = re.search(r"(-?)(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?", t)
    v = float(m.group(2).replace("\\,", "").replace("{,}", "."))
    if m.group(3):
        v *= 10 ** int(m.group(3))
    return -v if m.group(1) == "-" else v


def programme(texte):
    code = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(code) == 1, "un seul programme par énoncé"
    return code[0]


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def courtes(code):
    return all(len(ligne) <= 36 for ligne in code.split("\n"))


def conj(fp, oa):
    oap = 1 / (1 / fp + 1 / oa)
    return oap, oap / oa


def nature(oap, g):
    """Description de l'image d'après la position et le grandissement."""
    reelle = "réelle" if oap > 0 else "virtuelle"
    sens = "renversée" if g < 0 else "droite"
    t = "même taille" if abs(abs(g) - 1) < 1e-9 else ("agrandie" if abs(g) > 1 else "réduite")
    return reelle, sens, t


def aligne(p, q, r, tol=1e-6):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_497.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_435.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
for mot in ("compte-fils", "imprimeur", "gobo", "théâtre", "éclairagiste", "maquette", "ordinateur", "lettre f",
            "15{,}4", "16{,}4", "6{,}25", "6{,}7", "40\\ \\delta", "f' = 6{,}0", "f' = 4{,}0 cm", "f' = 15",
            "f' = 12$ cm", "= 0{,}08", "58{,}9", "61{,}3", "-39"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a4_enonce", "a5_enonce", "b5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok("otOrange!85!black,line width=0.9pt" not in FIG["a5_enonce"] and "A'" not in FIG["a5_enonce"],
     "a5_enonce : ni rayon ni image (la construction est dans le corrigé)")
V.ok("F'" not in FIG["b5_enonce"] and "12" not in FIG["b5_enonce"].replace("1.2", ""), "b5_enonce : ni foyer ni distance focale")
V.ok("15{,}4" not in FIG["ex_enonce"] and "78" not in FIG["ex_enonce"] and "39" not in FIG["ex_enonce"]
     and "15$" not in FIG["ex_enonce"], "ex_enonce : ni position du gobo, ni grandissement, ni distance focale")

# ================================================================ quiz 1
V.titre("Quiz 1 : la lentille et la construction des images")
V.cle(Q["a1"], [False, True, False, False])
A1 = POINTS["a1"]
V.ok(aligne(A1["p0"], (-A1["fp"], 0), A1["pl"]) and abs(A1["pl"][0]) < 1e-12 and "-- (3.800," in FIG["a1_corrige"],
     "a1_corrige : le rayon passe par F, atteint la lentille puis repart parallèle à l'axe")
V.vf(Q["a2"], abs(1 / 2.0 - 0.020) < 1e-12)
V.ok(abs(1 / 2.0 - 0.50) < 1e-12, "a2 : f' = 1 / 2,0 = 0,50 m = 50 cm")
V.saisies(Q["a3"], 1 / 0.025, 0.5)
V.ok(abs(1 / 0.025 - 40) < 1e-9 and abs(1 / 2.5 - 0.40) < 1e-12, "a3 : C = 40 δ ; distracteurs 0,40 (cm), 2,5 (f'), 0,025 (f' en m)")
A4 = POINTS["a4"]
attendu = [nature(*conj(4.0, oa)) for oa in (-12.0, -8.0, -6.0, -2.0)]
V.ok(attendu == [("réelle", "renversée", "réduite"), ("réelle", "renversée", "même taille"),
                 ("réelle", "renversée", "agrandie"), ("virtuelle", "droite", "agrandie")],
     "a4 : 12 cm → réduite ; 8,0 cm (2f') → même taille ; 6,0 cm → agrandie ; 2,0 cm → virtuelle droite agrandie")
TAILLE = {"réduite": "plus petite", "même taille": "même taille", "agrandie": "plus grande"}
V.ok(all(a in d and TAILLE[c] in d and b in d for (a, b, c), d in zip(attendu, Q["a4"]["droite"]))
     and all(f"{nombre(g_.split('à ')[1]):.1f}" == f"{-oa:.1f}" for g_, oa in zip(Q["a4"]["gauche"], A4["OA"])),
     "a4 : paires position ↔ image alignées")
V.ok(all(f"{A4['s'] * oa:.3f}" in FIG["a4_enonce"] for oa in A4["OA"]) and f"{A4['s'] * 4.0:.3f}" in FIG["a4_enonce"],
     "a4_enonce : objets et foyers à l'échelle (0,45 cm par cm)")
oap5, g5 = conj(6.0, -3.6)
V.cle(Q["a5"], [oap5 < 0, g5 > 1, oap5 > 0, oap5 < 0, oap5 > 0])
V.ok(abs(oap5 + 9.0) < 1e-9 and abs(g5 - 2.5) < 1e-9, "a5 : OA' = −9,0 cm, γ = 2,5 (image de 3,75 cm)")
F5 = POINTS["a5_fig"]
V.ok(aligne((0, F5["yb"]), (F5["fp"], 0), (F5["xi"], F5["yi"])) and aligne((F5["xa"], F5["yb"]), (0, 0), (F5["xi"], F5["yi"]))
     and abs(F5["xi"] - 0.42 * oap5) < 1e-9, "a5_corrige : prolongements du rayon émergent par F' et du rayon par O concourants en B'")

# ================================================================ quiz 2
V.titre("Quiz 2 : conjugaison, grandissement et œil")
oap1, _ = conj(15, -60)
V.cle(Q["b1"], [abs(nombre(c.replace("\\overline{OA'} = ", "")) - oap1) < 0.01 for c in Q["b1"]["choix"]])
V.ok(abs(oap1 - 20) < 1e-9 and abs(1 / (1 / 15 + 1 / 60) - 12) < 1e-9, "b1 : OA' = 20 cm ; distracteurs 12 (OA positif), −20, 45")


def reelle_ok(P, nom, k, fpr, oar):
    oap, g = conj(fpr, oar)
    xi, yi = k * oap, g * P["abf"]
    V.ok(abs(P["xi"] - xi) < 1e-9 and abs(P["yi"] - yi) < 1e-9 and abs(P["yl"] - yi) < 1e-9
         and aligne((0, P["abf"]), (P["fp"], 0), (xi, yi)) and aligne((P["xa"], P["abf"]), (-P["fp"], 0), (0, P["yl"])),
         f"{nom} : le rayon parallèle (→ F') et le rayon par F (→ parallèle) se croisent en B' calculé")


reelle_ok(POINTS["b1"], "b1_corrige", 0.09, 15, -60)
V.vf(Q["b2"], False)
oap3, g3 = conj(12, -36)
V.saisies(Q["b3"], abs(g3 * 3.0), 0.05)
V.ok(abs(oap3 - 18) < 1e-9 and abs(g3 + 0.5) < 1e-9 and abs(36 / 18 * 3.0 - 6.0) < 1e-12
     and abs(abs(conj(12, 36)[0] / 36) * 3.0 - 0.75) < 1e-9,
     "b3 : OA' = 18 cm, γ = −0,50, A'B' = −1,5 cm ; distracteurs 6,0 (rapport inversé), 0,75 (OA positif), 0,5 (γ)")
reelle_ok(POINTS["b3"], "b3_corrige", 0.12, 12, -36)
e = Q["b4"]["etapes"]
V.ok("couples" in e[0] and "inverses" in e[1] and "Tracer" in e[2] and "ordonnée à l'origine" in e[3],
     "b4 : mesures → inverses → droite → ordonnée à l'origine")
B4 = POINTS["b4"]
V.ok(all(abs(y - x - 1 / B4["fp"]) < 1e-9 for x, y in B4["pts"]) and abs(1 / B4["fp"] - 4.0) < 1e-12,
     "b4_corrige : points sur la droite y = x + 4,0 (f' = 25 cm)")
B5 = POINTS["b5"]
fp5 = 1 / (1 / 16 + 1 / 48)
V.cle(Q["b5"], [abs(1 / 0.16 - 6.25) < 1e-9, abs(fp5 - 12) < 1e-9, False, 1 / (fp5 / 100) < 1 / 0.16, 16 / -48 < 0])
V.ok(abs(B5["fp"] - 12) < 1e-9 and abs(B5["C_pres"] - 8.33) < 0.01 and abs(B5["C_loin"] - 6.25) < 1e-9,
     "b5 : 6,25 δ de loin ; à 48 cm, f' = 12 cm et C ≈ 8,3 δ")
F = POINTS["b5_fig"]
V.ok(abs(F["yi"] - F["yl"]) < 1e-9 and abs(F["xe"] - 0.11 * 16) < 1e-9 and f"{0.11 * -48:.3f}" in FIG["b5_enonce"],
     "b5 : écran à 16 cm, objet à 48 cm (échelle 0,11) ; les deux rayons se croisent sur l'écran")

# ================================================================ quiz 3
V.titre("Quiz 3 : l'œil et les programmes")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], False)
fc3 = 1 / (1 / 17 + 1 / 500)
V.saisies(Q["c3"], fc3, 0.05)
V.ok(abs(fc3 - 16.44) < 0.01 and abs(1 / (1 / 17 - 1 / 500) - 17.6) < 0.01 and abs(POINTS["c3"]["fp"] - fc3) < 1e-9,
     "c3 : f' ≈ 16,4 mm ; distracteurs 17,6 (signe), 17 (sans accommoder), 0,016 et 0,0164 (en m)")
q = Q["c4"]
code = programme(q["enonce"])
aff = executer(code)
lignes = aff.split("\n")
V.ok(lignes == ["-0.4 0.1 -0.25", "-0.16 0.16 -1.0", "-0.1 0.4 -4.0", "-0.05 -0.133 2.67"]
     and all(f"`{l}`" in q["enonce"] for l in lignes), f"c4 : le programme affiche {lignes} (cité dans l'énoncé)")
V.ok(courtes(code), "c4 : lignes de code courtes (téléphone)")
ok = True
for g_, d in zip(q["gauche"], q["droite"]):
    oa, oap, g = (float(x) for x in g_.strip("`").split())
    r, sens, t = nature(oap, g)
    ok = ok and r in d.lower() and sens in d and t in d
V.ok(ok and [g_.strip("`") for g_ in q["gauche"]] == lignes, "c4 : chaque ligne affichée ↔ nature de l'image (signe de OAp, signe et taille de g)")
q = Q["c5"]
code = programme(q["enonce"])
aff = executer(code)
lignes = aff.split("\n")
V.ok(lignes == ["20 58.9 16.99", "2.0 59.3 16.86", "0.4 61.3 16.31"] and all(f"`{l}`" in q["enonce"] for l in lignes),
     f"c5 : le programme affiche {lignes} (cité dans l'énoncé)")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")
C5 = POINTS["c5"]
V.cle(q, [True, C5["C"][0] < C5["C"][1] < C5["C"][2], False, abs(C5["f"][2] - 16.3) < 0.05, C5["C"][0] > C5["C"][1]])

# ================================================================ épreuve
V.titre("Épreuve de synthèse : le projecteur de théâtre")
EX = POINTS["ex"]
V.cle(Q["x1"], [abs(nombre(c) - 1 / 0.15) < 0.05 for c in Q["x1"]["choix"]])
V.vf(Q["x2"], False)
oa_g = 1 / (1 / 600 - 1 / 15)
V.saisies(Q["x3"], -oa_g, 0.1)
V.ok(abs(oa_g + 600 / 39) < 1e-9 and abs(1 / (1 / 15 + 1 / 600) - 14.63) < 0.01 and abs(EX["OA"] - oa_g) < 1e-9,
     "x3 : OA = −600/39 ≈ −15,4 cm ; distracteurs 14,6 (signe), 15 (au foyer), 0,154 (en m)")
g_x = 600 / oa_g
V.saisies(Q["x4"], abs(g_x) * 2.0, 0.5)
V.ok(abs(g_x + 39) < 1e-9 and abs(600 / 15 * 2.0 - 80) < 1e-9 and abs(2.0 / 39 - 0.051) < 0.001,
     "x4 : γ = −39, étoile de 78 cm ; distracteurs 80 (OA arrondi à −15), 39 (γ), 0,051 (inverse)")
V.cle(Q["x5"], [True, g_x < 0, abs(abs(g_x) - 39) < 1e-9, g_x > 0, False])
oa2 = 1 / (1 / 900 - 1 / 15)
g2 = 900 / oa2
V.ok(abs(abs(oa_g) - abs(oa2) - 0.131) < 0.001 and abs(abs(g2) * 2.0 - 118) < 1e-9 and abs(EX["OA2"] - oa2) < 1e-9,
     "x6 : gobo rapproché de 0,13 cm = 1,3 mm ; étoile de 118 cm ≈ 1,2 m")
V.cle(Q["x6"], [abs(oa2) < abs(oa_g), abs(oa2) > abs(oa_g), False, False])
dC = 1 / 20
V.cle(Q["x7"], [False, abs(dC - 0.05) < 1e-12, False, False])
q = Q["x8"]
code = programme(q["enonce"])
aff = executer(code)
lignes = aff.split("\n")
V.ok(lignes == ["3.0 -0.1579 -19", "6.0 -0.1538 -39", "12.0 -0.1519 -79"] and all(f"`{l}`" in q["enonce"] for l in lignes),
     f"x8 : le programme affiche {lignes} (cité dans l'énoncé)")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")
X8 = POINTS["x8"]
V.ok(all(abs(X8["OA"][i]) > abs(X8["OA"][i + 1]) > 0.15 for i in range(2)) and all(abs(X8["g"][i]) < abs(X8["g"][i + 1]) for i in range(2))
     and lignes[1].split()[1] == f"{oa_g / 100:.4f}", "x8 : |OA| décroît vers f' = 0,15 m, |γ| croît ; 6,0 m redonne la question 3")
V.cle(q, [True, False, False, False])

# ================================================================ figures
V.titre("Figures")
reelle_ok(POINTS["x5"], "x5_corrige (sans échelle)", 1.0, 1.6, -2.4)
V.ok("15{,}38" in FIG["x6_corrige"] and "15{,}25" in FIG["x6_corrige"] and "118" in FIG["x6_corrige"], "x6_corrige : 15,38 → 15,25 cm ; 78 → 118 cm")
V.ok("15{,}79" in FIG["x8_corrige"] and "15{,}19" in FIG["x8_corrige"], "x8_corrige : tableau identique à l'affichage")
V.ok("16{,}31" in FIG["c5_corrige"] and "61{,}3" in FIG["c5_corrige"], "c5_corrige : tableau identique à l'affichage")
V.ok("-0{,}133" in FIG["c4_corrige"] and "2{,}67" in FIG["c4_corrige"], "c4_corrige : tableau identique à l'affichage")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
