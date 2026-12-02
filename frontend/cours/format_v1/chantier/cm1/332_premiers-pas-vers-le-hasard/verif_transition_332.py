# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_332.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py) : issues, effectifs pour et contre, positions sur le segment.
import importlib.util as _ilu
import re
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig332", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)
de = range(1, 7)


def pos(nom, lettre):
    """Abscisse d'une lettre posée en vert au-dessus du segment (segment de longueur 5)."""
    m = re.search(r"\\node\[text=otGreenDark\] at \(([-\d.]+),0.700000\) \{" + re.escape(lettre) + r"\};", FIG.FIGURES[nom])
    return float(m[1]) / 5 if m else None


C.ok(T["cours_tr_aleatoire"] == len(de) and T["cours_tr_trois"] == (0, 1, 6), "cours : dé")
C.ok(T["cours_tr_issues"] == (4, 3) and T["cours_tr_comparer"] == (1, 4) and abs(pos("cours_tr_comparer", "V") - F(1, 5)) < 1e-6, "cours : jetons et segment")
C.ok(T["4587_q2"] == list(de) and Counter([1, 2, 3, 3, 4, 5, 6, 7])[3] == 2, "4587 : liste de Tom corrigée")
C.ok(T["4589_q3"] == (8, 24, 16, 16) and 8 < 16, "4589 : cœur moins probable que rouge")
C.ok(T["4588_q2"] == (1, 3) and abs(pos("tr4588_q2_corrige", "R") - .25) < 1e-6, "4588 : rouge au quart du segment")
C.ok(T["4590_q1"] == (4, 3, 1) and sum(T["4590_q1"]) == len(FIG.WHEEL) and Counter(FIG.WHEEL) == Counter(P=4, B=3, L=1), "4590 : secteurs")
C.ok(T["4591_q3"] == (10, 490) and pos("tr4591_q3_corrige", "G") < .5 < pos("tr4591_q3_corrige", "P"), "4591 : gagner à gauche, perdre à droite")
C.ok(T["4592_q1"] == [0, 1, len([v for v in de if v % 2 == 0]), 6], "4592 : faces par évènement")
C.ok(T["4593_q3"] == (2, 4) and abs(pos("tr4593_q3_corrige", "V") - F(2, 6)) < 1e-6, "4593 : deux verts sur six")
C.ok(T["4595_q3"] == (270, 90) and 270 + 90 == 360, "4595 : zones de la roue inégale (90° orange)")
C.ok(T["4601_q1"] == (2, 3, 5, 10) and T["4601_q3"] == (5, 5), "4601 : sac de 10 jetons")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
