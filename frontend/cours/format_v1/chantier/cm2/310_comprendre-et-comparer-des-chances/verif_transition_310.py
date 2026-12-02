# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_310.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : issues listées et comptées, chances comparées en fractions exactes.
import importlib.util as _ilu
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig310", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["cours_compter"] == (2, 5), "cours : 2 rouges sur 5 jetons")
C.ok(T["cours_contraire"] == (3, 3), "cours : pair 3, impair 3 sur 6")
C.ok(T["cours_meme_total"] is True, "cours : 3 sur 8 = 6 sur 16")
C.ok(T["cours_remise"] == ((2, 5), (1, 4)), "cours : avec remise 2 sur 5, sans remise 1 sur 4")
C.ok(T["cours_moitie"] == (False, False, True), "cours : seul 4 sur 6 dépasse la moitié")
C.ok(T["4242_q3"] == (6, 0), "4242 : certain 6 sur 6, impossible 0 sur 6")
C.ok(T["4243_q3"] == (5, 5) and F(5, 10) == F(1, 2), "4243 : bleu et pas bleu, 5 sur 10")
C.ok(T["4246_q2"] == (F(1, 2), F(1, 4), F(1, 4)), "4246 : une moitié et deux quarts")
C.ok(T["4249_q3"] == (13, 4, 26), "4249 : 13 piques, 4 as, moitié 26")
C.ok(T["4255_q2"] == (True, True) and F(3, 6) > F(4, 10), "4255 : A une chance sur deux, B moins")
C.ok(F(4 + 2, 10 + 2) == F(1, 2), "4255 : deux rouges de plus dans B")
C.ok(T["4251_q3"] == (6, 10), "4251 : 6 piles sur 10 lancers possibles")
C.ok(T["4252_q2"] == (2, 3), "4252 : exactement un P 2 sur 4, au moins un 3 sur 4")
C.ok(T["4254_q2"] == 4 and sum(1 for a in range(1, 5) for b in range(1, 5) if a == b) == 4, "4254 : somme 5 et doubles, 4 sur 16")
C.ok(T["4257_q3"] == (4, 8, 1) and F(6, 8) == F(3, 4), "4257 : un jeton recolorié ; 6 verts pour 3 sur 4")
C.ok(T["4262_q2"] == (True, True) and F(3 + 2, 8 + 2) == F(1, 2), "4262 : A meilleur ; 2 verts pour la moitié")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
