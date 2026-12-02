# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_367.py : structure (module commun), figures
# ajoutées (TRX de figures_transition.py) recalculées sur les données des énoncés ; axes des lettres T, E, L cherchés
# indépendamment parmi tous les plis verticaux, horizontaux et diagonaux ; aucune figure ajoutée à SPECS ; les images
# du cours et de la fiche qui reprenaient exactement un exercice (et sa réponse) ne sont plus utilisées.
import importlib.util as _ilu
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig367", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
textes = {nom: (ICI / nom).read_text(encoding="utf-8") for nom in ("cours_368.txt", "fiche_306.txt", "exercices.txt")}
for nom, s in textes.items():
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")
C.ok(not any(n in FIG.SPECS for n in FIG.NOUVELLES), "aucune figure ajoutée dans SPECS")

M = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
utilisees = {e["fichier"][:-4] for k in ("cours", "fiches") for v in M[k].values() for e in v.values()}
retirees = {"cours_rect_carre": 4914, "cours_non_axe": 4914, "cours_triangle": 4921, "cours_maison": 4921, "cours_erreur": 4922,
            "cours_compter": 4917, "fiche_axes": 4915, "fiche_erreur": 4922}
C.ok(not (utilisees & set(retirees)), "cours et fiche sans image-réponse d'exercice")


def axes_de(cells):
    """Tous les axes d'une figure faite de carreaux : plis verticaux, horizontaux et diagonaux, testés un à un."""
    pts = {(Fr(a) + Fr(1, 2), Fr(b) + Fr(1, 2)) for a, b in cells}
    trouves = []
    for k in range(-2, 20):
        c = Fr(k, 2)
        if {(2 * c - x, y) for x, y in pts} == pts:
            trouves.append(("v", c))
        if {(x, 2 * c - y) for x, y in pts} == pts:
            trouves.append(("h", c))
        if {(y - c, x + c) for x, y in pts} == pts:
            trouves.append(("d+", c))
        if {(c - y, c - x) for x, y in pts} == pts:
            trouves.append(("d-", c))
    return trouves


C.ok(axes_de(FIG.LETTRES["T"]) == [("v", Fr(3, 2))], "T : un seul axe, vertical")
C.ok(axes_de(FIG.LETTRES["E"]) == [("h", Fr(5, 2))], "E : un seul axe, horizontal")
C.ok(axes_de(FIG.LETTRES["L"]) == [], "L : aucun axe")
C.ok(T["cours_tr_lettres"] == {"T": ("v", 1.5), "E": ("h", 2.5), "L": None}, "axes dessinés conformes")
d1, d2, Kp = T["cours_tr_intervalles"]
C.ok(d1 == d2 == 4 and Kp == (9, 1), "K et K' à 4 carreaux de l'axe")


def refl(p, axe):
    return (2 * axe[1] - p[0], p[1]) if axe[0] == "v" else (p[0], 2 * axe[1] - p[1])


# Corrigés : distances recalculées par réflexion.
E1, E4, E5, E7 = FIG.E1, FIG.E4, FIG.E5, FIG.E7
C.ok(T["4916_q1"] == 0 and refl(E1["pts"][0], E1["axis"]) == E1["pts"][0], "4916 Q1 : A sur l'axe")
C.ok(T["4916_q2"] == (3, True) and refl(E1["pts"][1], E1["axis"]) == (7, 4), "4916 Q2 : B' à 3 carreaux à droite")
C.ok(T["4919_q2"] == (3, True) and refl(E4["pts"][1], E4["axis"]) == (2, 1), "4919 Q2 : B' à 3 carreaux au-dessous")
C.ok(T["4917_q1"] == (2, 1) and refl(E5["pts"][0], E5["axis"]) == (1, 2) and refl(E5["pts"][1], E5["axis"]) == (3, 3), "4917 Q1")
C.ok(T["4917_q2"] == (3, True) and refl(E5["pts"][2], E5["axis"]) == (5, 7), "4917 Q2")
C.ok(T["4918_q1"] == (0, 0), "4918 Q1 : A et B sur l'axe")
C.ok(T["4922_q2"] is True, "4922 Q2 : même ligne")
C.ok(T["4921_q1"][0] == T["4921_q1"][1] == 20, "4921 Q1 : AC et BC de même longueur")
C.ok(T["4915_q1"] == (1, 2) and T["4915_q2"] == 3 and len(FIG.SQ_AXES) == 4, "4915")
C.ok(T["4914_q1"] == 1 and len(FIG.RECT_AXES) == 2, "4914")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
