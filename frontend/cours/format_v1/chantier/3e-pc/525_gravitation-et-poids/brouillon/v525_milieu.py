TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_
import re as re_

spec_ = importlib.util.spec_from_file_location("fig525", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
g_ = 9.8


def longueurs(nom):
    L = []
    for m in re_.finditer(r"\\draw\[f[RVOB]\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FM.FIGURES[nom]):
        x1, y1, x2, y2 = map(float, m.groups())
        L.append(round(math_.hypot(x2 - x1, y2 - y1), 2))
    return sorted(L)


# ---------------------------------------------------------------- poids vers le centre de la Terre
for m in re_.finditer(r"\\draw\[fR\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FM.FIGURES["ex3_cor"]):
    x1, y1, x2, y2 = map(float, m.groups())
    ok(abs(x1 * (y2 - y1) - y1 * (x2 - x1)) < 0.01 and math_.hypot(x2, y2) < math_.hypot(x1, y1), "ex3 : flèche alignée sur le centre et dirigée vers lui")

# ---------------------------------------------------------------- longueurs des flèches
ok(longueurs("ex2_cor") == [round(FM.M_2 * g_ / FM.ECH_2, 2)], "ex2 : flèche")
egal(FM.M_2 * g_, 63.7, 1, "ex2 : 63,7 N")
egal(FM.M_2 * g_ / FM.ECH_2, 3.2, 1, "ex2 : 3,2 cm")
egal(4.0 * g_, 39.2, 1, "ex2 : 39,2 N")
egal(2.5 * g_, 24.5, 1, "ex2 : 24,5 N")
ok(longueurs("ex5_cor") == sorted([round(150 * g_ / 500, 2), round(150 * 1.6 / 500, 2)]), "ex5 : flèches")
egal(150 * g_, 1470, 0, "ex5 : 1 470 N")
egal(150 * 1.6, 240, 0, "ex5 : 240 N")
egal(1470 / 240, 6.1, 1, "ex5 : 6,1")
egal(1470 / 500, 2.9, 1, "ex5 : 2,9 cm")
egal(240 / 500, 0.5, 1, "ex5 : 0,5 cm")
egal(240 / g_, 24.5, 1, "ex5 : enfant de 25 kg")
ok(longueurs("ex7_cor")[0] == longueurs("ex7_cor")[1], "ex7 : flèches égales")
ok(longueurs("ex8_cor") == [round(2 * 450 * g_ / 4000, 2)], "ex8 : flèche")
ok(longueurs("ex12_cor") == [round(75 * g_ / 250, 2)], "ex12 : flèche")
ok(longueurs("ex11_cor")[0] == longueurs("ex11_cor")[1], "ex11 : portance = poids")
for nom_ in ("en2_cartable", "en3_globe", "en5_astronaute", "en7_terrelune", "en8_grue", "en9_abri", "en11_avion", "en12_elastique"):
    ok(longueurs(nom_) == [], f"{nom_} : aucune force dans l’énoncé")

# ---------------------------------------------------------------- ex1, ex4, ex6
egal(2.0 * g_, 19.6, 1, "ex1 : 19,6 N")
egal(2.0 * 1.6, 3.2, 1, "ex1 : 3,2 N")
egal(1.00 / 0.100, 10.0, 1, "ex4 : 10,0")
egal(1.95 / 0.200, 9.75, 2, "ex4 : 9,75")
ok(all(9.6 <= p / (m / 1000) <= 10.0 for m, p in FM.MESURES_4), "ex4 : quotients entre 9,6 et 10")
egal(0.75 / g_, 0.077, 3, "ex4 : 0,077 kg")
ok(all(abs(p - m * g_) < 0.12 for m, p in FM.MESURES_C), "cours : mesures cohérentes")
gd_ = dict(FM.G_ASTRES)
egal(1025 * gd_["Mars"], 3792.5, 1, "ex6 : 3 792,5 N")
egal(1025 * g_, 10045, 0, "ex6 : 10 045 N")
egal(1025 * gd_["Jupiter"], 25420, 0, "ex6 : 25 420 N")
ok(min(gd_, key=gd_.get) == "Lune" and max(gd_, key=gd_.get) == "Jupiter", "ex6 : extrêmes")

# ---------------------------------------------------------------- gravitation
egal(FM.M_TERRE * FM.M_LUNE / 1e47, 4.39, 2, "ex7 : produit des masses")
egal(FM.D_TL ** 2 / 1e17, 1.47, 2, "ex7 : d²")
egal(4.39 / 1.47, 2.99, 2, "ex7 : quotient des valeurs arrondies 2,99e30")
egal(FM.F_TL / 1e20, 2.0, 1, "ex7 : 2,0e20 N")
egal(FM.F_TL / 4 / 1e19, 5.0, 1, "ex7 : 5,0e19 N")
egal(2.0e30 * 5.97e24 / 1e55, 1.19, 2, "cours : produit Soleil-Terre")
egal(6.67e-11 * 2.0e30 * 5.97e24 / (1.5e11) ** 2 / 1e22, 3.5, 1, "cours : Soleil-Terre 3,5e22 N")
egal(6.67e-11 * 50 * 50 / 1e-7, 1.7, 1, "cours : deux élèves 1,7e-7 N")
egal(FM.F_12, 736, 0, "ex12 : 736 N")
egal(6.67e-11 * FM.M_TERRE * 75 / 1e16, 2.99, 2, "ex12 : numérateur")
egal(FM.R_TERRE ** 2 / 1e13, 4.06, 2, "ex12 : R²")
egal(75 * g_, 735, 0, "ex12 : 735 N")
egal(735 / 250, 2.9, 1, "ex12 : 2,9 cm")
egal(110 * g_, 1078, 0, "ex12 : 1 078 N")

# ---------------------------------------------------------------- grue, neige, planète, avion
egal(450 * g_, 4410, 0, "ex8 : 4 410 N")
egal(3 * 4410, 13230, 0, "ex8 : 13 230 N")
egal(12000 / g_, 1224, 0, "ex8 : 1 224 kg")
egal(8820 / 4000, 2.2, 1, "ex8 : 2,2 cm")
egal(FM.S_9 * FM.E_9, 1.8, 1, "ex9 : 1,8 m³")
egal(FM.S_9 * FM.E_9 * FM.RHO_9, 270, 0, "ex9 : 270 kg")
egal(270 * g_, 2646, 0, "ex9 : 2 646 N")
egal(FM.MAX_9 / g_, 204, 0, "ex9 : 204 kg")
egal(204 / 150, 1.36, 2, "ex9 : 1,36 m³")
egal(1.36 / 6.0, 0.23, 2, "ex9 : 0,23 m")
egal(30 * 2000 / 2646, 23, 0, "ex9 : règle de trois 23 cm")
egal(FM.LECT_10 / FM.M_10, 3.7, 1, "ex10 : 3,7 N/kg")
egal(FM.M_10 * g_, 49, 0, "ex10 : 49 N")
egal(FM.V_EAU_11 * 1.0 + FM.M_VIDE_11, 18500, 0, "ex11 : 18 500 kg")
egal(18500 * g_, 181300, 0, "ex11 : 181 300 N")
egal(150 / 3.6, 41.7, 1, "ex11 : 41,7 m/s")
egal(41.7 * 12, 500, 0, "ex11 : 500 m")

# ---------------------------------------------------------------- cours
egal(50 * g_, 490, 0, "cours : 490 N")
egal(147 / g_, 15, 0, "cours : 15 kg")
egal(0.250 * g_, 2.45, 2, "cours : 2,45 N")
egal(1025 * 3.7, 3792.5, 1, "cours : rover")
egal(270 * g_, 2646, 0, "cours : neige")
