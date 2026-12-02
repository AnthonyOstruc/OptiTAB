# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (01/12), lancés par verif_280.py : structure (module commun) et figures
# ajoutées (TRX de figures_transition.py), recoupées avec l'exécution réelle des scripts Scratch (moteur scratch.py
# de la notion). verif_280_origine.py exécute déjà tous les scripts et contrôle les figures d'origine.
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
sys.path.insert(0, str(ICI / "figures"))
from transition_controles import Controle  # noqa: E402
import figures as FG  # noqa: E402
from scratch import executer  # noqa: E402

T = FG.TRX
C = Controle(ICI)
C.structure(nb=10)


def dit(cle, *entrees):
    return executer(FG.SCRIPTS[cle], entrees=list(entrees)).dits


C.ok(T["3104_q4"] == [26, 16.0, 6] and dit("3104", 5) == [26] and dit("3104", 0) == [6], "3104 : 4x + 6, script exécuté")
C.ok(T["3104_q5"] == (11.0, 50) and dit("3104", 11) == [50], "3104 : 11 donne bien 50")
C.ok(T["3106_q3"] == (False, [6, 9, 9]) and dit("3106", 12) == [9] and dit("3106", 10) == [6],
     "3106 : 12 < 12 faux, 9 € à 12 ans (script exécuté)")
C.ok(T["3114_q4"] == (4, (0, 0)), "3114 : 4 appuis pour revenir en (0 ; 0)")
C.ok(T["3115_q3"] == ([30 + 15 * n for n in range(9)], 12) and dit("3115") == [150], "3115 : 30 + 15n, 12 semaines")
C.fin()
