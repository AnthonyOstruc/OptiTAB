# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_365.py : structure (module commun), figures
# ajoutées (TRX de figures_transition.py) recalculées à partir des données des énoncés ; aucune figure ajoutée à POLYS
# ni à SPECS ; les images du cours et de la fiche qui reprenaient exactement un exercice ne sont plus utilisées.
import importlib.util as _ilu
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig365", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
textes = {nom: (ICI / nom).read_text(encoding="utf-8") for nom in ("cours_366.txt", "fiche_304.txt", "exercices.txt")}
for nom, s in textes.items():
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")
for reg in ("POLYS", "SPECS"):
    C.ok(not any(n in getattr(FIG, reg) for n in FIG.NOUVELLES), "aucune figure ajoutée dans " + reg)

M = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
utilisees = {e["fichier"][:-4] for k in ("cours", "fiches") for v in M[k].values() for e in v.values()}
retirees = {"cours_milieu": 4896, "cours_compas": 4898, "cours_rectangle": 4899, "cours_triangle": 4901, "cours_assemblage": 4902,
            "cours_quadrillage": 4903, "cours_quadrillage2": 4903, "fiche_milieu": 4896, "fiche_cercle": 4897}
C.ok(not (utilisees & set(retirees)), "cours et fiche sans image-réponse d'exercice")
cours = textes["cours_366.txt"].replace(" ", " ")
C.ok(not any(x in cours for x in ("8 cm", "7 cm", "10 cm et", "rayon de 3 cm", "rayon de 4 cm")), "cours sans les données des exercices")

# Cours.
C.ok(T["cours_tr_regle"] == 5 and T["cours_tr_quadrillage"] == (3, 1) and T["cours_tr_equerre"] == 0, "règle, quadrillage, angle droit")
C.ok(T["cours_tr_diametre"] == (5, 10) and T["cours_tr_milieu"] == 4 and T["cours_tr_compas"] == 3, "diamètre et méthodes")
# Corrigés, recalculés depuis les énoncés.
C.ok(T["4896_q1"] == 8 and T["4896_q2"] == (8 // 2, 8 // 2), "4896")
C.ok(T["4897_q1"] == 3 and T["4897_q2"] == "un tour", "4897")
C.ok(T["4898_q1"] == "B" and T["4898_q2"] == (3, 3, 6), "4898")
C.ok(T["4899_q1"] == 3 == T["4899_q2"], "4899")
C.ok(T["4900_q1"] == 6 and T["4901_q1"] == 10 and T["4901_q2"] == 4, "4900 et 4901")
C.ok(T["4902_q2"] == ("A", 4) and 4 < 6, "4902 : le cercle n'atteint ni B ni D")
p = FIG.POLYS["ex4903_enonce"][0]["points"]
C.ok(T["4903_q1"] == ((round(p[1][0] - p[0][0]), round(p[1][1] - p[0][1])), (round(p[2][0] - p[1][0]), round(p[2][1] - p[1][1]))), "4903")
h = FIG.SPECS["ex4904_enonce"]["points"]
C.ok(T["4904_q1"] == (h[3][1] - h[0][1], h[2][1] - h[1][1]) == (2, 2) and T["4904_q2"][2] == "[DC]", "4904")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
