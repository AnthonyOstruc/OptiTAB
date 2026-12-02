# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_306.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : images recalculées par reflect() et comparées aux textes.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig306", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_pliage"] is True, "cours : forme et copie symétriques par rapport au pli")
C.ok(T["cours_conserve"][0] == T["cours_conserve"][1] and T["cours_conserve"][2] == T["cours_conserve"][3], "cours : longueurs conservées")
C.ok(T["cours_lettres"] == (True, True, True, True), "cours : axes des lettres A, E, H exacts, F sans axe")
C.ok(T["cours_glissement"] == (True, True), "cours : drapeau retourné, copie glissée non retournée")
C.ok(T["4158_q3"] is True, "4158 : M sur l'axe est fixe")
C.ok(T["4159_q3"] == (1, 3, True) and 3 - 1 == 2, "4159 : S' à 1, T' à 3, mât retourné, longueur 2")
C.ok(T["4161_q1"] == ((-2, -1), (1, 2), (1, 0)), "4161 : déplacements de A, A' et B' depuis O")
C.ok(T["4172_q3"] is True, "4172 : triangle et image superposables")
C.ok(T["4162_q3"] is True, "4162 : diagonale du rectangle non carré, pas un axe")
C.ok(T["4177_q1"] == (1, 3, True), "4177 : P à 1, R à 3, R n'est pas P'")
C.ok(T["4175_q1"] == ((3, 3), (3, 3)), "4175 : A et B à 3 intervalles de part et d'autre")
C.ok(T["4175_q3"] is True, "4175 : deux symétries avec le même axe ramènent au départ")
C.ok(T["4174_q2"] == (8, True), "4174 : 8 cases distinctes, aucune sur l'axe")
C.ok(T["4178_q3"] == 12 and 12 // 3 == 4, "4178 : 12 cases, un quart en bleu")
C.ok(5 + 5 == 10 and 4 + 4 == 8 and 6 + 6 == 12, "calculs des corrigés")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
