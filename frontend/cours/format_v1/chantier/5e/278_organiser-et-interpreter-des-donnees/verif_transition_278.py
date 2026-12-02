# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_278.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py, calculées sur DONNEES, les mêmes valeurs que les énoncés).
# verif_278_origine.py contrôle déjà les figures d'origine, les réponses et toutes les égalités écrites.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig278", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_trompeur"] == (3.0, 52 / 48), "cours : B paraît 3 fois plus haut, rapport réel 52/48")
C.ok(T["3062_enonce"] == 24 and T["3064_enonce"] == 30, "énoncés : 24 cartes (3062), 30 bulletins (3064)")
C.ok(T["3071_enonce"] == 40 and T["3073_enonce"] == 40, "énoncés : 40 points (3071, 3073)")
C.ok(T["3072_enonce"] == [12, 9, 15, 10, 14], "énoncé 3072 : notes de Yanis")
C.ok(T["3062_q3"] == (9, 15) and T["3062_q4"] == (8.0, True), "3062 : fraise 9, 15 autres, plus d'un tiers")
C.ok(T["3071_q4"] == (14, 14, 35.0) and T["3071_q5"] == (10.0, 35.0, True), "3071 : culturel 14 = sport, 5e C 10")
C.ok(T["3066_q2"] == ("Mar", "Ven", 12) and T["3066_q5"] == (30, 30.0), "3066 : mardi, vendredi, 12 ; 30 = moitié")
C.ok(T["3063_q3"] == (8, 32.0) and T["3063_q5"] == (17, 68.0), "3063 : 8 élèves 32 %, 17 élèves 68 %")
C.ok(T["3073_q4"] == (90.0, 90.0), "3073 : à pied 90° = un quart")
C.ok(T["3072_q3"] == (12.0, 12.0, 6, 2) and T["3072_q4"] == (78, 18), "3072 : moyennes 12, écarts 6 et 2, note 18")
C.ok(T["3075_q2"] == ([200, 0, 400, 600, 800], "juin") and T["3075_q5"] == (2400, 3.5), "3075 : hausses, 3,5 fois")
C.ok(T["3065_q4"] == (24.0, ["Jeu", "Ven"]), "3065 : moyenne 24, jeudi et vendredi au-dessus")
C.ok(T["3064_q2"] == (12, 15.0, False), "3064 : parc 12, pas de majorité")
C.ok(T["3082_q4"] == (1200, 27.5), "3082 : vendredi 27,5 %")
C.fin()
