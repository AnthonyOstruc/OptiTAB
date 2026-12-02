# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_262.py : structure (module commun), valeurs des
# figures ajoutées (TRX de figures_transition.py) et nombres des corrigés réécrits, recalculés ici indépendamment.
import importlib.util as _ilu
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
sys.path.insert(0, str(ICI / "figures"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig262", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10)


def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def premier(n):
    return len(divs(n)) == 2


# 2731
C.ok(T["2731"] == ((42, 2), (43, 2), (38, 5)) and 9 * 38 == 342 and 6 * 41 + 8 == 254, "2731 divisions")
C.ok(25 == 6 * 4 + 1 and 14 == 6 * 2 + 2 and 254 + 6 == 260, "2731 étapes")
# 2726
C.ok(T["2726_m8"] == [v for v in range(50, 101) if v % 8 == 0] == [56, 64, 72, 80, 88, 96], "2726 multiples de 8")
C.ok(T["2726"] == ((13, 0), (14, 2)) and 6 * 7 == 42 and 5 * 7 == 35 and 9 * 10 == 90 and 8 * 13 == 104, "2726 Q1, Q3")
# 2730
attendu = {360: [1, 1, 1, 1, 1, 1], 1245: [0, 1, 0, 1, 0, 0], 2718: [1, 1, 0, 0, 1, 0], 5116: [1, 0, 1, 0, 0, 0]}
C.ok(all([int(x) for x in T["2730"][n]] == v for n, v in attendu.items()), "2730 tableau")
C.ok([sum(map(int, str(n))) for n in (360, 1245, 2718, 5116)] == [9, 12, 18, 13] and 18 % 4 == 2, "2730 sommes, 18")
C.ok(T["2730_min"] == 180, "2730 plus petit : 180")
# 2738
dims, per = T["2738"]
C.ok(dims == [(1, 36), (2, 18), (3, 12), (4, 9), (6, 6)] and per == [74, 40, 30, 26, 24], "2738 rectangles, périmètres")
C.ok(divs(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36] and T["2738_37"] == [1, 37] and premier(37), "2738 diviseurs, 37")
# 2737
C.ok(T["2737_q1"] == [402, 432, 462, 492] and [n for n in T["2737_q1"] if n % 9 == 0] == [432], "2737 Q1")
C.ok(T["2737_q2"] == ([72, 76], [576]) and 74 % 4 == 2, "2737 Q2")
C.ok([c for c in range(10) if (200 + 10 * c + 5) % 9 == 0] == [2] and 225 == 9 * 25 and 225 % 10, "2737 Q3")
# 2728
C.ok([n for n in range(2, 50) if premier(n)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47], "2728 crible")
C.ok(T["2728"][0] == [97] and 51 == 3 * 17 and 57 == 3 * 19 and 91 == 7 * 13, "2728 Q3")
C.ok(T["2728_impairs"] == [9, 15, 21], "2728 impairs non premiers")
# 2729
C.ok(T["2729"] == ((6, 2), (20, 5), (6, 2), 80) and 6 - 2 == 4, "2729 œufs")
# 2727
C.ok(T["2727_4"] == (4, 2) and T["2727"][2] == [1, 2, 3, 6] and divs(18) == T["2727"][0] and divs(30) == T["2727"][1], "2727")
C.ok(18 // 6 == 3 and 30 // 6 == 5 and 18 % 8 == 2 and 30 % 8 == 6, "2727 Q4, Q5")
# 2745
hA, hB, com = T["2745"]
C.ok(com == [16, 40] and T["2745_n"] == 9 and min(set(range(8, 100, 8)) & set(range(12, 100, 12))) == 24, "2745")
# 2744
C.ok(T["2744"] == (23, 6, 24, 3) and 84 % 9 == 3, "2744 minibus, 9 lots")
C.ok(T["2744"][0] * 9 == 207 and sorted(set(divs(84)) & set(divs(126))) == [1, 2, 3, 6, 7, 14, 21, 42], "2744 Q4")
C.ok(T["2744_q5"] == 14 and 84 // 14 == 6 and 126 // 14 == 9, "2744 Q5")
C.ok(T["2744_q6"] == [144] and 144 == 4 * 36 == 9 * 16, "2744 Q6")
C.ok([n for n in range(91, 100) if premier(n)] == [97] and 93 == 3 * 31 and 95 == 5 * 19 and 99 == 9 * 11, "2744 Q7")
# cours
C.ok(T["cours_158"] == (22, 4) and T["cours_p30"] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], "cours")
C.fin()
