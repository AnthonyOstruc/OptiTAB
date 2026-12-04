# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Couleurs et vision » (physique-chimie Première, notion 496).

Modèle du cours recalculé composante par composante : synthèse additive (réunion des composantes R, V, B),
synthèse soustractive (un filtre ne transmet que les composantes de sa couleur), couleur perçue d'un objet
(composantes à la fois présentes dans l'éclairage et diffusées) ; puissances transmises par deux filtres,
dénombrement des réglages, mode nuit, lunettes 3D, végétaux de la vitrine sous chaque éclairage ; les quatre
programmes Python des énoncés sont EXÉCUTÉS et leurs affichages comparés au texte et aux figures ; données absentes du
cours, des exercices et de la fiche ; distracteurs des saisies = erreurs typiques.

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

# ---------------------------------------------------------------- modèle du cours
COMPO = {"R": "R", "V": "V", "B": "B", "J": "RV", "C": "VB", "M": "RB", "W": "RVB", "N": ""}
NOM = {"R": "rouge", "V": "vert", "B": "bleu", "J": "jaune", "C": "cyan", "M": "magenta", "W": "blanc", "N": "noir"}


def nom(c):
    """Nom de la couleur d'un ensemble de composantes."""
    for k, v in COMPO.items():
        if set(v) == set(c):
            return k
    raise ValueError(c)


def additive(*lumieres):
    return set().union(*(set(COMPO[x]) for x in lumieres))


def filtres(lumiere, *fs):
    c = set(COMPO[lumiere])
    for x in fs:
        c &= set(COMPO[x])
    return c


def percue(eclairage, objet):
    return set(COMPO[eclairage]) & set(COMPO[objet])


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


def allumees(rgb, seuil=128):
    """Composantes nettement allumées d'un code RVB (0 à 255)."""
    return {c for c, v in zip("RVB", rgb) if v >= seuil}


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_498.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_436.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
for mot in ("vidéoprojecteur", "ampoule", "mode nuit", "magenta pâle", "fluorescent", "fixateur", "chambre noire",
            "4{,}5", "lunettes", "discothèque", "tee-shirt", "écharpe", "négatif", "fleuriste", "tulipe", "iris", "lys",
            "pull", "clair de lune", "250, 120, 40", "200, 200, 200", "125", "gélatine"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a5_enonce", "b5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok("0.405" in FIG["a5_enonce"] and "jaunâtre" not in FIG["a5_enonce"], "a5_enonce : barre bleue réduite à 27 %, sans conclusion")
V.ok("black" not in FIG["b5_enonce"], "b5_enonce : aucun dessin noirci (la réponse est dans le corrigé)")
V.ok(all(c in FIG["ex_enonce"] for c in ("cR", "cJ", "cB", "cV")) and "paraît" not in FIG["ex_enonce"],
     "ex_enonce : végétaux dans leurs couleurs en lumière blanche, sans résultat")

# ================================================================ quiz 1
V.titre("Quiz 1 : la vision et la synthèse additive")
V.cle(Q["a1"], [False, True, False, False])
V.vf(Q["a2"], nom(additive("R", "B")) == "M")
V.saisies(Q["a3"], 5 ** 3, 0)
V.ok(5 * 3 == 15 and 3 ** 5 == 243 and 5 * 4 * 3 == 60 and 2 ** 3 == 8,
     "a3 : 5³ = 125 ; distracteurs 5 × 3 (additionner), 3⁵ (puissance inversée), 5 × 4 × 3, 2³ (allumé / éteint)")
q = Q["a4"]
V.ok("bâtonnets" in q["droite"][0] and "clair de lune" in q["gauche"][0] and "même façon" in q["droite"][1]
     and "manque" in q["droite"][2] and "cerveau" in q["droite"][3] and "magenta" in q["gauche"][3],
     "a4 : chaque observation en face de son explication")
# mode nuit : bleu × 0,27 ; on regarde ce que devient chaque zone
k = 0.27
nuit = lambda z: (z[0], z[1], z[2] * k)
blanc, bleu, rouge, cyan = nuit((1, 1, 1)), nuit((0, 0, 1)), nuit((1, 0, 0)), nuit((0, 1, 1))
V.cle(Q["a5"], [blanc[2] < blanc[0] == blanc[1], False, bleu[2] < 1, rouge == (1, 0, 0), cyan[0] > 0])
V.ok([z[1] for z in POINTS["a5"]] == [(255, 255, 69), (235, 25, 0), (20, 40, 69), (0, 230, 69)],
     "a5_corrige : couleurs « mode nuit » = bleu × 0,27, rouge et vert inchangés")

# ================================================================ quiz 2
V.titre("Quiz 2 : filtres et couleur des objets")
V.cle(Q["b1"], [False, False, "V" not in COMPO["M"] and set("RB") <= set(COMPO["M"]), False])
etiquette, encre = percue("R", "W"), percue("R", "R")
V.vf(Q["b2"], etiquette != encre)
V.ok(etiquette == encre == {"R"}, "b2 : étiquette et encre renvoient toutes deux le rouge seul")
P = 4.5 / 3
sortie = P * len(filtres("W", "C", "M"))
V.saisies(Q["b3"], sortie, 0.05)
V.ok(filtres("W", "C", "M") == {"B"} and abs(P * len(filtres("W", "C")) - 3.0) < 1e-12 and abs(4.5 * (2 / 3) ** 2 - 2.0) < 1e-12,
     "b3 : 1,5 W de bleu ; distracteurs 3,0 (un seul filtre), 2,0 (un tiers de ce que reçoit chaque filtre), 4,5")
q = Q["b4"]
V.ok(percue("J", "M") == {"R"} and "rouge" in q["etapes"][-1] and "rouge et vert" in q["etapes"][0],
     "b4 : jaune ∩ magenta = rouge ; étapes dans l'ordre de la méthode")
# lunettes 3D : ce que voit chaque œil
fond_r, rouge_r, cyan_r = percue("R", "W"), percue("R", "R"), percue("R", "C")
fond_c, rouge_c, cyan_c = percue("C", "W"), percue("C", "R"), percue("C", "C")
V.cle(Q["b5"], [nom(fond_r) == "R", nom(cyan_r) == "C", rouge_r == fond_r, not rouge_c, bool(cyan_r) and bool(rouge_c)])
V.ok(not cyan_r and cyan_c == fond_c, "b5 : chaque œil voit un seul dessin, en noir")

# ================================================================ quiz 3
V.titre("Quiz 3 : éclairages et couleurs numériques")
V.cle(Q["c1"], [NOM[nom(percue("B", "C"))] == c.lower() for c in Q["c1"]["choix"]])
V.vf(Q["c2"], 200 > 100 and len({200, 200, 200}) == 1)
q = Q["c3"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == "150" and "150" not in q["enonce"], "c3 : le programme affiche 150 (absent de l'énoncé)")
V.saisies(q, int(aff), 0.4)
V.ok(round((250 + 120 + 40) / 3) == 137 and (250 + 120 + 40) // 3 == 136 and 250 + 120 + 40 == 410,
     "c3 : distracteurs 137 et 136 (moyenne simple), 410 (somme), 250 (maximum)")
V.ok(courtes(code), "c3 : lignes de code courtes (téléphone)")
q = Q["c4"]
code = programme(q["enonce"])
lignes = executer(code).split("\n")
V.ok(len(lignes) == 4 and all(l.split(" ", 1)[0] in g.lower() and f"`{l.split(' ', 1)[1]}`" in d
                              for l, g, d in zip(lignes, q["gauche"], q["droite"])),
     f"c4 : programme exécuté {lignes} ; chaque lampe en face de son affichage")
for l, d in zip(lignes, q["droite"]):
    lst = eval(l.split(" ", 1)[1])
    c = nom({x for x, v in zip("RVB", lst) if v})
    V.ok(NOM[c].rstrip("e") in d, f"c4 : {lst} se lit « {NOM[c]} »")
V.ok(courtes(code) and all(f"`{l.split(' ', 1)[1]}`" not in q["enonce"] for l in lignes),
     "c4 : code court ; affichages absents de l'énoncé")
q = Q["c5"]
code = programme(q["enonce"])
lignes = executer(code).split("\n")
V.ok(lignes == ["25 255 255", "255 55 255", "15 15 255", "195 195 195"] and all(f"`{l}`" in q["enonce"] for l in lignes),
     f"c5 : le programme affiche {lignes} (cité dans l'énoncé)")
neg = [tuple(int(v) for v in l.split()) for l in lignes]
V.cle(q, [nom(allumees(neg[0])) == "C", nom(allumees(neg[1])) == "V", nom(allumees(neg[2])) == "B",
          len(set(neg[3])) == 1 and neg[3][0] > 60, False])
V.ok(nom(allumees(neg[1])) == "M", "c5 : le négatif du vert est magenta")
V.ok(courtes(code), "c5 : lignes de code courtes (téléphone)")
V.ok(POINTS["c5"] == [((230, 0, 0), neg[0]), ((0, 200, 0), neg[1]), ((240, 240, 0), neg[2]), ((60, 60, 60), neg[3])],
     "c5_corrige : tableau identique à l'affichage")

# ================================================================ épreuve
V.titre("Épreuve : la vitrine du fleuriste")
EX = {q["id"]: q for q in EXO["questions"]}
VEG = {"roses": "R", "tulipes": "J", "iris": "B", "lys": "W", "feuillage": "V"}
V.cle(EX["x1"], [False, True, False, False])
V.vf(EX["x2"], nom(additive("R", "V")) == "J")
inchanges = [v for v, c in VEG.items() if nom(percue("J", c)) == c]
V.saisies(EX["x3"], len(inchanges), 0)
V.ok(inchanges == ["roses", "tulipes", "feuillage"], f"x3 : inchangés en lumière jaune : {inchanges} ; 4 = en comptant les lys")
V.cle(EX["x4"], [filtres("W", *p) == {"B"} for p in (("C", "J"), ("C", "M"), ("M", "J"), ("C", "M", "J"))])
sous_b = {v: NOM[nom(percue("B", c))] for v, c in VEG.items()}
V.cle(EX["x5"], [sous_b["iris"] == "bleu", sous_b["roses"] == "noir", sous_b["lys"] == "blanc",
                 sous_b["tulipes"] == "vert", sous_b["feuillage"] == "noir"])
choix = [("R", "V"), ("V", "B"), ("R", "B"), ("R", "V", "B")]
V.cle(EX["x6"], [nom(percue(nom(additive(*d)), "W")) == "M" and percue(nom(additive(*d)), "R") == {"R"}
                 and percue(nom(additive(*d)), "B") == {"B"} for d in choix])
lys, iris = filtres("W", "J"), filtres("B", "J")
V.cle(EX["x7"], [False, False, False, nom(lys) == "J" and not iris])
q = EX["x8"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == "[1, 1, 0] [0, 1, 0]" and f"`{aff}`" in q["enonce"], f"x8 : le programme affiche {aff} (cité dans l'énoncé)")
V.ok(courtes(code), "x8 : lignes de code courtes (téléphone)")
V.cle(q, [False, False, True, False])
for cle_, ecl in (("RV", "J"), ("B", "B"), ("BR", "M")):
    attendu = [(v, nom(percue(ecl, c))) for v, c in VEG.items()]
    V.ok(POINTS["vitrine"][cle_] == attendu, f"tableau de la vitrine en lumière {NOM[ecl]} recalculé")

# ================================================================ figures
V.titre("Figures")
V.ok("4{,}5" in FIG["b3_corrige"] and "3{,}0" in FIG["b3_corrige"] and "1{,}5" in FIG["b3_corrige"],
     "b3_corrige : 4,5 W → 3,0 W → 1,5 W")
V.ok("150{,}2" in FIG["c3_corrige"] and "70{,}8" in FIG["c3_corrige"], "c3_corrige : calcul identique au programme")
V.ok("125" in FIG["a3_corrige"], "a3_corrige : 125 réglages")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
