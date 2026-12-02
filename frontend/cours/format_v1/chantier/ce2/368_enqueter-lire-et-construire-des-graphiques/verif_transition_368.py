# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_368.py : structure (module commun), figures
# ajoutées (TRX de figures_transition.py) recalculées sur les données des énoncés ; les diagrammes, tableaux et comptages
# ajoutés sont enregistrés dans SPECS sous leur propre nom (donc recontrôlés par verif_368_origine) ; énoncés ajoutés
# sans vert ; les images du cours et de la fiche qui reprenaient exactement un exercice ne sont plus utilisées.
import importlib.util as _ilu
import json
import sys
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig368", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
textes = {nom: (ICI / nom).read_text(encoding="utf-8") for nom in ("cours_369.txt", "fiche_307.txt", "exercices.txt")}
for nom, s in textes.items():
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")

M = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
utilisees = {e["fichier"][:-4] for k in ("cours", "fiches") for v in M[k].values() for e in v.values()}
retirees = {"cours_cartes": 4923, "cours_tri": 4923, "cours_barres": 4926, "cours_lire": 4926, "cours_construire": 4925,
            "cours_echelle10": 4930, "cours_tableau": 4928, "cours_totaux": 4928, "fiche_tri": 4923, "fiche_tableau": 4928,
            "fiche_barres": 4926, "fiche_echelle": 4930}
C.ok(not (utilisees & set(retirees)), "cours et fiche sans image-réponse d'exercice")

# Figures ajoutées aux énoncés : en tête de l'énoncé, sans vert.
for e, nom in ((4928, "en4928"), (4927, "en4927"), (4931, "en4931")):
    C.ok(M["exercices"][str(e)]["1"]["fichier"] == nom + ".png", f"{e} : figure d'énoncé en IMAGE_1")
    C.ok(FIG.G not in FIG.FIGURES[nom] and "otGreen" not in FIG.FIGURES[nom], f"{e} : énoncé sans vert")
C.ok(T["en4931"] == [7, 3, 5] == FIG.V9 and len(FIG.FR15) == 15, "4931 : cartes conformes à l'énoncé")

# Diagrammes, tableaux et comptages ajoutés : enregistrés sous leur nom (contrôlés par verif_368_origine).
for nom in ("cours_tr_tri", "cours_tr_effectifs", "cours_tr_double", "cours_tr_totaux", "cours_tr_diagramme", "cours_tr_echelle5",
            "cours_tr_entre", "en4928", "en4927", "en4931", "tr4931_q3_corrige"):
    C.ok(nom in FIG.SPECS and len(FIG.SPECS[nom]) == 1, nom + " : enregistré une fois dans SPECS")
C.ok(T["cours_tr_tri"] == ([6, 5, 3], 14) and 6 + 5 + 3 == 14, "cours : effectifs et total")
C.ok(T["cours_tr_totaux"] == [13 + 6, 9 + 12] == [19, 21] and T["cours_tr_double"] == "12", "cours : tableau des repas")
C.ok(T["cours_tr_choix"] == (45, 10, 5) and 45 <= 5 * 10 and T["cours_tr_entre"] == (45, 40, 50), "cours : échelles")
C.ok(T["cours_tr_comparer"] == 6 - 3 == 3, "cours : comparaison")
C.ok(sorted(FIG.SORTIES[1]) != sorted(FIG.V7) and FIG.VA != FIG.C1[:3], "données du cours différentes des exercices")

# Corrigés, recalculés indépendamment.
R1 = Counter(FIG.R1)
C.ok(T["4923_q1"] == (R1[0], R1[1]) == (3, 5) and T["4923_q2"] == (R1[2], R1[3]) == (3, 1), "4923")
R2 = Counter(FIG.R2)
C.ok(T["4924_q2"] == (R2["rouge"], R2["bleu"]) == (4, 6), "4924")
C.ok(T["4925_q2"] == (5, 6) and max(FIG.C1) <= 6, "4925")
C.ok(T["4928_q1"] == 12 + 8 == 20, "4928")
C.ok(T["4927_q2"] == 10 and T["4927_q3"] == 9 + 6 == 15, "4927")
C.ok(T["4929_q1"] == 25 + 15 == 40 and T["4929_q2"] == 40 + 10 == 50, "4929")
C.ok(T["4926_q1"] == (3, 15, 5, 25) and T["4926_q2"] == (2, 10, 35), "4926")
C.ok(T["4930_q1"] == 6 and T["4930_q2"] * 6 == 60, "4930")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
