# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_272.py : structure (module commun) et valeurs des
# figures ajoutées (TRX de figures_transition.py), recalculées ici à partir des DONNEES du chapitre.
# verif_272_origine.py vérifie déjà les réponses, les passages exigés et les figures d'origine.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig272", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T, D, FG = FIG.TRX, FIG.DONNEES, FIG.FIGURES
C = Controle(ICI)
C.structure(nb=10)

C.ok(T["2940"] == [D["cuve"](t) for t in (0, 2, 4, 6, 8, 12)] == [0, 5, 10, 15, 20, 30], "2940 tableau")
C.ok(T["2938"] == (9, 12, 13), "2938 lectures et écart")
C.ok(T["2937"] == (11, 1, 13) and 11 <= 12 < 13, "2937 budget")
C.ok(T["2946_q2"] == [c * c for c, _ in D["carre"]], "2946 tableau")
C.ok(T["2949"] == (3, 2) and dict(D["velo"])[20] == 6 and dict(D["velo"])[60] == 12, "2949 vitesses")
C.ok(T["2944_q3"] == 18 and T["2944_q5"] == [7], "2944")
C.ok(T["2954"] == (12, 18, 30, 30, 18, 22, 42, 38, 7, 8), "2954")
C.ok(T["2956"] == (2000, 2) and D["tom"][1] == (4, 400) and D["tom"][-1] == (22, 1200), "2956")
C.ok(T["2945"] == (9, -1, 10, 5, 7.5), "2945")
C.ok(T["2952"] == ([20, 60, 100, 200], 230, (3, 50), 650), "2952")
# lectures dessinées = données du chapitre
C.ok(r"\lirev{8}{20}" in FG["tr2940_q5"] and r"\lirev{10}{9}" in FG["tr2938_q1"] and r"\liry{7}{20}" in FG["tr2944_q5"], "lectures dessinées")
C.ok(r"\lirev{4}{400}" in FG["tr2956_q2"] and r"\pv{5}{1850}" in FG["tr2952_q5"], "points remarquables")
C.fin()
