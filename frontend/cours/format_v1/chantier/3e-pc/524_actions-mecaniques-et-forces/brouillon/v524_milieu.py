TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_
import re as re_

spec_ = importlib.util.spec_from_file_location("fig524", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def longueurs(nom):
    """Longueurs (cm) des segments fléchés de forces dessinés dans une figure."""
    L = []
    for m in re_.finditer(r"\\draw\[f[RVOBM]\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FM.FIGURES[nom]):
        x1, y1, x2, y2 = map(float, m.groups())
        L.append(round(math_.hypot(x2 - x1, y2 - y1), 2))
    return sorted(L)


# ---------------------------------------------------------------- longueurs des flèches = valeur / échelle
ok(longueurs("c_force") == [3.0], "cours : 30 N → 3 cm")
ok(longueurs("c_equilibre") == [2.0, 2.0], "cours : livre 2 cm")
ok(longueurs("en2_luge") == [3.0] and FM.F_2 / FM.ECH_2 == 3, "ex2 : 3 cm = 60 N")
ok(longueurs("en4_caisse") == [1.5, 1.5, 3.0, 3.0], "ex4 : longueurs")
egal(3 * FM.ECH_4, 300, 0, "ex4 : 300 N")
egal(1.5 * FM.ECH_4, 150, 0, "ex4 : 150 N")
ok(longueurs("ex5_cor") == sorted([3.0, 0.5, round(math_.hypot(*FM.VENT_5) / FM.ECH_5, 2)]), "ex5 : longueurs")
egal(FM.T_5 / FM.ECH_5, 3, 0, "ex5 : 3 cm")
egal(FM.P_5 / FM.ECH_5, 0.5, 1, "ex5 : 0,5 cm")
ok(FM.VENT_5[0] > 0 and FM.VENT_5[1] > 0, "ex5 : vent vers le haut et à l’opposé de l’enfant")
egal(12 * 4, 48, 0, "ex5 : erreur 48 cm")
ok(longueurs("ex6_cor") == [1.2, 1.2], "ex6 : flèches égales")
egal(40 / 40, 1, 0, "ex6 : 1 cm")
egal(FM.LECT_7, 4.5, 1, "ex7 : lecture")
egal(4.5 / 1.5, 3, 0, "ex7 : 3 cm")
egal(2 * 4.5, 9, 0, "ex7 : 9 N")
egal(FM.P_8 / FM.ECH_8, 1.5, 2, "ex8 : poids 1,5 cm")
egal(FM.F_8 / FM.ECH_8, 1.75, 2, "ex8 : poussée 1,75 cm")
egal(5000 / FM.ECH_8, 1.25, 2, "ex8 : schéma B 1,25 cm")
ok(longueurs("en8_montgolfiere") == sorted([1.75, 1.5, 1.25, 1.5, 1.75, 1.5]), "ex8 : longueurs des trois schémas")
egal(FM.P_9 / FM.ECH_9, 3, 0, "ex9 : 3 cm")
egal(FM.T_9 / FM.ECH_9, 0.75, 2, "ex9 : 0,75 cm")
ok(longueurs("ex9_cor") == [0.75, 0.75, 3.0, 3.0], "ex9 : longueurs")
egal(1 * FM.ECH_9 - FM.T_9, 20, 0, "ex9 : erreur de 20 N")
egal(FM.P_10 / FM.ECH_10, 2.8, 1, "ex10 : 2,8 cm")
egal(FM.A_10 / FM.ECH_10, 3, 0, "ex10 : 3 cm")
egal((FM.A_10 - FM.P_10) / FM.PLOMB_10, 5, 0, "ex10 : 5 plombs")
egal(FM.F_11 / FM.ECH_11, 3, 0, "ex11 : 3 cm")
egal(FM.P_11 / FM.ECH_11, 1.75, 2, "ex11 : 1,75 cm")
egal(FM.F_11 / FM.P_11, 1.7, 1, "ex11 : 1,7")
ok(longueurs("en11_fusee") == sorted([3.0, 1.75, 1.75, 3.0, 3.0, 1.75]), "ex11 : longueurs")
egal(FM.P_12 / FM.ECH_12, 3, 0, "ex12 : 3 cm")
ok(FM.P_12 < FM.TMAX_12, "ex12 : le câble tient")
egal(1025 * 7.0, 7175, 0, "ex12 : 7 175 kg")
egal(FM.P_12 - 70000, 20000, 0, "ex12 : 20 000 N")
egal(60 / 30, 2, 0, "ex2 : 2 cm")
egal(30 / 10, 3, 0, "cours : 3 cm")
egal(4.5 * 10, 45, 0, "cours : 45 N")
egal(60 / 20, 3, 0, "cours : cartable 3 cm")
egal(900 - 850, 50, 0, "cours : 50 N")

# ---------------------------------------------------------------- énoncés : pas de force dessinée là où il faut la tracer
for nom_ in ("en5_cerf", "en6_skates", "en9_luge", "en10_plongeur", "en12_sousmarin"):
    ok(longueurs(nom_) == [], f"{nom_} : aucune force dans l’énoncé")

# ---------------------------------------------------------------- équations
ce_ = [e for e in re_.findall(r"\\ce\{([^{}]*)\}", TOUT) if "->" in e]
for e_ in ce_:
    ok(bilan(e_), f"équation non ajustée : {e_}")
ok("2 H2 + O2 -> 2 H2O" in ce_, "ex11 : combustion du dihydrogène")
