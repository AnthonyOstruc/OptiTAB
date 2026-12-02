# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (30/11), lancés par verif_290.py : structure (module commun) et valeurs
# des figures ajoutées (TRX de figures_transition.py) et des textes ajoutés, recalculées ici indépendamment.
import importlib.util as _ilu
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
sys.path.insert(0, str(ICI / "figures"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig290", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=10, retires=[3713, 3715, 3717, 3719, 3721, 3722, 3723, 3726, 3728, 3730, 3731])


def tableau_calcul(x):
    """Programme de 3714 : mettre y à x * 3 ; mettre y à y - 5."""
    y = x * 3
    return y, y - 5


# 3714 : tableau avec 4, erreurs fréquentes
C.ok(T["3714"] == tableau_calcul(4) == (12, 7), "3714 tableau : y = 12 puis 7")
C.ok(-2 * 3 == -6 and tableau_calcul(-2)[1] == -11 and tableau_calcul(0)[1] == -5, "3714 avec -2 et 0")
xs = sp.Symbol("x")
C.ok(sp.expand(tableau_calcul(xs)[1] - 3 * (xs - 5)) != 0, "3714 erreur : 3x - 5 n'est pas 3(x - 5)")
C.ok(F(10, 3) != 5 and F(10 + 5, 3) == 5, "3714 erreur : 10/3 n'est pas la réponse, (10 + 5)/3 = 5")
C.dans("y vaut $4 \\times 3 = 12$, puis $12 - 5 = 7$.", "3714 étape courte")

# 3716 : valeur frontière, condition avec non
C.ok(not (17 > 17) and 18 > 17, "3716 frontière : 17 > 17 est faux")
C.ok(all((a > 17) == (not (a < 18)) for a in range(0, 121)), "3716 « non (réponse < 18) » = « réponse > 17 »")
C.ok(all((a < 18) != (a > 17) for a in range(0, 121)), "3716 sans « non », les messages sont inversés")

# 3718 : répéter jusqu'à n > 100
n, k = 1, 0
while not n > 100:
    n, k = n * 2, k + 1
C.ok(T["3718"] == (n, k) == (128, 7), "3718 tableau : 128 en 7 tours")
n, k = 1, 0
while not n > 1000:
    n, k = n * 2, k + 1
C.ok((n, k) == (1024, 10) and not 512 > 1000, "3718 avec n > 1000 : 1 024 en 10 tours")
C.dans("La dernière ligne donne n $= 128$ et étapes $= 7$.", "3718 étape de la question 3")

# 3720 : angles extérieurs du pentagone
C.ok(T["3720"] == 360 and F(360, 5) == 72 and 5 * 72 == 360 and 180 - 72 == 108, "3720 5 × 72 = 360, intérieur 108")
C.ok(5 * 108 == 540 != 360, "3720 erreur : la somme des angles intérieurs n'est pas 360")
C.ok(F(360, 6) == 60 and F(360, 8) == 45 and 5 * 80 == 400 and 36 * 10 == 360, "3720 hexagone, octogone, longueurs")

# 3724 : vol d'oiseau
C.ok(round(math.hypot(60, 40), 1) == 72.1 and math.hypot(60, 40) < 60 + 40, "3724 72,1 < 100")

# 3725 : triangle équilatéral
C.ok(F(360, 3) == 120 and 180 - 60 == 120 and 4 * 60 == 240 < 360, "3725 angle 120, ligne brisée de 240°")

# 3727 : nombre mystère
C.ok(T["3727_q2"] == ["« Trop grand ! »", "« Trop petit ! »", "« Gagné ! »", 3], "3727 partie avec 37")


def propositions(mystere, haut):
    bas_, props = 1, []
    while True:
        p = (bas_ + haut) // 2
        props.append(p)
        if p == mystere:
            return props
        if p < mystere:
            bas_ = p + 1
        else:
            haut = p - 1


C.ok(T["3727_props"] == propositions(81, 100) == [50, 75, 88, 81], "3727 propositions 50, 75, 88, 81")
C.ok(max(len(propositions(m, 100)) for m in range(1, 101)) == 7, "3727 au plus 7 essais (1 à 100)")
C.ok(max(len(propositions(m, 1000)) for m in range(1, 1001)) == 10 and 10 - 7 == 3, "3727 au plus 10 essais (1 à 1 000)")
C.ok(T["3727_k"] == 7 and 2 ** 6 == 64 < 100 <= 128 == 2 ** 7, "3727 2^6 < 100 <= 2^7")


# 3729 : rendre la monnaie
def monnaie(somme, valeurs):
    rendu = []
    for v in valeurs:
        k = 0
        while not somme < v:
            somme -= v
            k += 1
        rendu.append(k)
    return rendu, somme


C.ok(T["3729"] == (3, 1) and monnaie(7, [2]) == ([3], 1), "3729 7 € : 3 pièces de 2 € et 1 de 1 €")
C.ok(monnaie(10, [2]) == ([5], 0) and monnaie(1, [2]) == ([0], 1) and monnaie(15, [2]) == ([7], 1), "3729 10 €, 1 €, 15 €")
C.ok(T["3729_q5"] == (3, 1, 1) and monnaie(18, [5, 2]) == ([3, 1], 1) and 3 * 5 + 2 + 1 == 18, "3729 18 € avec billets")
C.ok(monnaie(18, [2, 5]) == ([9, 0], 0), "3729 erreur : pièces d'abord, aucun billet")
C.ok(all(monnaie(s, [2])[1] in (0, 1) for s in range(0, 200)), "3729 pièces1 vaut 0 ou 1")

# 3732 : carrés emboîtés
cotes, lg = [], 20
for _ in range(4):
    cotes.append(lg)
    lg += 30
C.ok(T["3732_q1"] == (cotes, lg) == ([20, 50, 80, 110], 140), "3732 côtés 20, 50, 80, 110 ; longueur 140")
C.ok(4 * sum(cotes) == 1040 and all(30 * k - 10 == c for k, c in enumerate(cotes, 1)), "3732 1 040 pas ; 30n - 10")
C.ok(30 * 7 - 10 == 200 > 180 and -200 + 200 == 0 and -170 + 200 == 30, "3732 7e carré 200 ; coin (0 ; 30)")

# 3733 : deux lutins
def deux_lutins(x):
    r = x + 4
    r = r * x
    return r - x * x


C.ok(T["3733"] == deux_lutins(3) == 12 and (21 - 3) * 3 != 12, "3733 avec 3 : 12 (pas (21 - 3) × 3)")
C.ok(T["3733_q2"] == (-1, 5, -20) and deux_lutins(-5) == -20 and (-5) * (-5) == 25, "3733 avec -5 : -1, 5, -20")
C.ok(deux_lutins(F(5, 2)) == 10 and F(13, 2) * F(5, 2) == F(1625, 100), "3733 avec 2,5 : 10")
C.ok(3 + 9 == 12 and -5 + 9 != -20, "3733 erreur : x + 9 ne marche pas pour -5")
C.ok(sp.expand(deux_lutins(xs)) == 4 * xs and F(30, 4) == F(15, 2), "3733 4x ; 30/4 = 7,5")
C.fin()
