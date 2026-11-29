TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
import re as re_
from math import cos as cos_, pi as pi_, sin as sin_, sqrt as sqrt_

spec_ = importlib.util.spec_from_file_location("fig508", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def fleches(nom):
    """Longueurs (cm) et extrémités des flèches de vitesse dessinées dans une figure."""
    res = []
    for a, b, c, d in re_.findall(r"\\draw\[vit\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)", FM.FIGURES[nom]):
        a, b, c, d = map(float, (a, b, c, d))
        res.append(((a, b), (c, d), sqrt_((c - a) ** 2 + (d - b) ** 2)))
    return res


def longueurs(nom):
    return sorted(round(L, 2) for _, _, L in fleches(nom))


# ---------------------------------------------------------------- cours : vecteur vitesse construit
P_ = FM.POINTS_C
egal(sqrt_((P_[4][0] - P_[3][0]) ** 2 + (P_[4][1] - P_[3][1]) ** 2) * FM.ECH_C, 1.5, 2, "cours M3M4 = 1,5 m")
for i in range(5):
    egal(sqrt_((P_[i + 1][0] - P_[i][0]) ** 2 + (P_[i + 1][1] - P_[i][1]) ** 2), 1.5, 2, f"cours écart {i} constant")
egal(1.5 / FM.DT_C, 3.0, 1, "cours v3")
ok(longueurs("c_vitesse") == [1.0, 3.0], f"cours : flèche v3 de 3,0 cm et flèche d'échelle ({longueurs('c_vitesse')})")
(o_, b_, _) = [f for f in fleches("c_vitesse") if abs(f[2] - 3.0) < 0.01][0]
ok(abs(o_[0] - P_[3][0]) < 0.002 and abs(o_[1] - P_[3][1]) < 0.002, "cours : v3 part de M3")
u1 = ((b_[0] - o_[0]) / 3.0, (b_[1] - o_[1]) / 3.0)
u2 = ((P_[4][0] - P_[3][0]) / 1.5, (P_[4][1] - P_[3][1]) / 1.5)
ok(abs(u1[0] - u2[0]) < 0.01 and abs(u1[1] - u2[1]) < 0.01, "cours : v3 dirigé vers M4")
# chronophotographies du cours
dU = [b - a for a, b in zip(FM.CHRONO_U, FM.CHRONO_U[1:])]
dA = [b - a for a, b in zip(FM.CHRONO_A, FM.CHRONO_A[1:])]
ok(max(dU) - min(dU) < 1e-9 and all(b > a for a, b in zip(dA, dA[1:])), "cours : uniforme / accéléré")
# cycloïde : point au sommet à mi-tour, courbe au-dessus du sol
ok(abs(-FM.R_P * cos_(pi_) - FM.R_P) < 1e-9 and FM.R_P < FM.R_ROUE, "cycloïde : P en haut à mi-tour, sans toucher le sol")
# exemples chiffrés du cours
egal(2.4 * 0.50, 1.2, 1, "cours cycliste distance")
egal(1.2 / 0.40, 3.0, 1, "cours cycliste vitesse")
egal(300 / 3.6, 83, 0, "cours TGV")
sci(5.0 / 3600, 1.4, 2, "cours escargot m/s")
sci(5.0 / 3600 * 3.6, 5.0, 2, "cours escargot km/h")
egal(30 + 1.5, 31.5, 1, "cours train avant")
egal(30 - 1.5, 28.5, 1, "cours train arrière")
egal(130 - 110, 20, 0, "cours autoroute")
egal(2 * pi_ * 384000 / 1e6, 2.4, 1, "cours orbite lunaire")
ok(650 < 2.4e6 / 3500 < 720, "cours Lune : près de 700")
ok(-60 / 4.0 == -15, "cours vitesse algébrique")
pc = [b for b in BLOCS_PYTHON if "v = 2.5" in b][0]
ok(lance(pc) == "0.0 0.0\n0.4 1.0\n0.8 2.0\n1.2 3.0\n1.6 4.0", "programme du cours")
ok("```console\n0.0 0.0\n0.4 1.0\n0.8 2.0\n1.2 3.0\n1.6 4.0\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercice 1
sci(5.8e6 / 70, 8, 1, "ex1 avion / trajet")
ok(11 - (-2) == 13, "ex1 treize puissances")
ok([n for n, _ in FM.LONG1] == ["fourmi", "avion", "Paris–New York", "Terre–Soleil"], "ex1 longueurs du schéma")

# ---------------------------------------------------------------- exercice 2
egal(FM.X_BUS2 - FM.X_BUS1, 4.0, 1, "ex2 déplacement sur le schéma")
egal((FM.X_BUS2 - FM.X_BUS1) * FM.ECH2, 20, 0, "ex2 distance réelle")
egal(20 / FM.DT2, 10, 0, "ex2 vitesse")
egal(10 * 3.6, 36, 0, "ex2 km/h")
egal(FM.L_BUS / FM.ECH2, 2.4, 1, "ex2 bus de 12 m à l'échelle")

# ---------------------------------------------------------------- exercice 4
egal((FM.X4[1] - FM.X4[0]) / FM.ECH4, 1.4, 2, "ex4 écart sur la figure")
egal(5 * 1.4, 7.0, 1, "ex4 M0M5 figure")
egal(7.0 * 0.50, 3.5, 1, "ex4 M0M5 réel")
egal(3.5 / (5 * FM.DT4), 3.5, 1, "ex4 vitesse moyenne")
egal(3.5 * 3.6, 12.6, 1, "ex4 km/h")
egal(0.70 / FM.DT4, 3.5, 1, "ex4 v2")
ok(longueurs("ex4_cor") == [0.7, 0.7, 0.7, 0.7, 1.0], f"ex4 flèches {longueurs('ex4_cor')}")
egal(7.0 / 0.50, 14, 0, "ex4 erreur fréquente")

# ---------------------------------------------------------------- exercice 5
egal(100 / 9.58, 10.4, 1, "ex5 moyenne")
egal(100 / 9.58 * 3.6, 37.6, 1, "ex5 km/h")
egal(10 / 1.89, 5.3, 1, "ex5 dix premiers mètres")
egal(10 / (7.10 - 6.29), 12.3, 1, "ex5 60-70 m")
egal(10 / 0.81 * 3.6, 44, 0, "ex5 60-70 km/h")
V5 = [round(10 / (FM.T5[k + 1] - FM.T5[k]), 1) for k in range(10)]
ok(V5 == [5.3, 10.1, 11.1, 11.6, 12.0, 12.2, 12.3, 12.2, 12.0, 12.0], f"ex5 barres {V5}")
for v in ("$5{,}3$ m/s à $10{,}1$ puis $11{,}1$ m/s", "($12{,}0$ à $12{,}3$ m/s)"):
    ok(v in EXOS, f"ex5 texte : {v}")

# ---------------------------------------------------------------- exercice 6
D6 = [sqrt_((FM.P6[i + 1][0] - FM.P6[i][0]) ** 2 + (FM.P6[i + 1][1] - FM.P6[i][1]) ** 2) for i in range(6)]
egal(D6[1] * 100, 5.2, 1, "ex6 M1M2")
egal(D6[3] * 100, 6.1, 1, "ex6 M3M4")
egal(D6[5] * 100, 7.4, 1, "ex6 M5M6")
ok("$\\mathrm{M_1M_2} = 5{,}2$ cm, $\\mathrm{M_3M_4} = 6{,}1$ cm et $\\mathrm{M_5M_6} = 7{,}4$ cm" in EXOS, "ex6 données écrites")
egal(0.061 / FM.DT6, 0.61, 2, "ex6 v3")
egal(0.052 / FM.DT6, 0.52, 2, "ex6 v1")
egal(0.074 / FM.DT6, 0.74, 2, "ex6 v5")
ok(longueurs("ex6_cor") == sorted([round(D6[1] / FM.DT6 / FM.VEC6, 2), round(D6[3] / FM.DT6 / FM.VEC6, 2), round(D6[5] / FM.DT6 / FM.VEC6, 2), 1.0]),
   f"ex6 flèches {longueurs('ex6_cor')}")

# ---------------------------------------------------------------- exercice 7
egal(FM.V_TAPIS + FM.V_PERS, 1.8, 1, "ex7 vitesse / sol")
egal(60 / 1.8, 33, 0, "ex7 durée sur le tapis")
egal(60 / 0.80, 75, 0, "ex7 voyageur immobile")
egal(1.0 - 0.80, 0.20, 2, "ex7 à contresens")
egal((FM.V_TAPIS + FM.V_PERS) / FM.VEC7, 3.6, 1, "ex7 flèche résultante")

# ---------------------------------------------------------------- exercice 8
g_ = 9.81
for i, y in enumerate(FM.Y8):
    ok(abs(y - (0.5 * g_ * (0.05 * (i + 1)) ** 2 - 0.5 * g_ * 0.05 ** 2)) < 0.0006, f"ex8 position M{i} conforme à une chute libre")
ecarts8 = [round(b - a, 3) for a, b in zip(FM.Y8, FM.Y8[1:])]
ok(ecarts8 == [0.037, 0.061, 0.086, 0.110, 0.135], f"ex8 écarts {ecarts8}")
V8 = [round(e / FM.DT8, 2) for e in ecarts8]
ok(V8 == [0.74, 1.22, 1.72, 2.2, 2.7], f"ex8 vitesses {V8}")
ok([round(b - a, 2) for a, b in zip(V8, V8[1:])] == [0.48, 0.5, 0.48, 0.5], "ex8 différences")
for i, v in enumerate(("3{,}7", "9{,}8", "18{,}4", "29{,}4", "42{,}9")):
    ok(f"| $\\mathrm{{M_{i + 1}}}$ | ${v}$ cm |" in EXOS, f"ex8 tableau M{i + 1}")
egal(2.70 + 0.49, 3.19, 2, "ex8 v5")
egal(42.9 + 3.19 * 0.050 * 100, 58.9, 1, "ex8 M0M6")
egal((0.5 * g_ * 0.35 ** 2 - 0.5 * g_ * 0.05 ** 2) * 100, 58.9, 1, "ex8 M0M6 exact")
ok(longueurs("ex8_cor") == sorted([round(v / FM.VEC8, 2) for v in V8] + [1.0]), f"ex8 flèches {longueurs('ex8_cor')}")

# ---------------------------------------------------------------- exercice 9 (Python)
p9 = [b for b in BLOCS_PYTHON if "x = [0, 8, 17, 27, 38]" in b][0]
ok(lance(p9) == "0 8.0\n1 9.0\n2 10.0\n3 11.0", "ex9 sortie")
ok("```console\n0 8.0\n1 9.0\n2 10.0\n3 11.0\n```" in EXOS, "ex9 console")
p9b = p9.replace("print(i, v)", "print(i, round(v * 3.6, 1))")
ok(lance(p9b) == "0 28.8\n1 32.4\n2 36.0\n3 39.6", "ex9 km/h")
ok("```console\n0 28.8\n1 32.4\n2 36.0\n3 39.6\n```" in EXOS, "ex9 console km/h")
p9c = p9.replace("x = [0, 8, 17, 27, 38]", "x = [0, 10, 20, 30, 40]")
ok(lance(p9c) == "0 10.0\n1 10.0\n2 10.0\n3 10.0", "ex9 uniforme")
ok(FM.X9 == [0, 8, 17, 27, 38], "ex9 schéma = programme")
ok(longueurs("ex9_cor") == [0.8, 0.9, 1.0, 1.0, 1.1], f"ex9 flèches {longueurs('ex9_cor')}")

# ---------------------------------------------------------------- exercice 10
v10 = 2 * pi_ * FM.R_TERRE / FM.T_ROT
sci(2 * pi_ * FM.R_TERRE, 4.01, 3, "ex10 circonférence")
egal(v10, 465, 0, "ex10 vitesse géocentrique")
ok(1665 < v10 * 3.6 < 1680, "ex10 environ 1 670 km/h")
egal(465 / 3.6, 129, 0, "ex10 erreur fréquente")
sci(2 * pi_ * FM.D_TS, 9.42, 3, "ex10 orbite")
sci(2 * pi_ * FM.D_TS / FM.T_REV, 2.99, 3, "ex10 vitesse héliocentrique")

# ---------------------------------------------------------------- exercice 11
inc11 = [round(b - a, 1) for a, b in zip(FM.X11, FM.X11[1:])]
ok(inc11 == [2.0, 1.8, 1.6, 1.4, 1.2], f"ex11 écarts {inc11}")
egal(sum(inc11), 8.0, 1, "ex11 M0M5")
egal(8.0 + 1.0 + 0.8 + 0.6 + 0.4 + 0.2, 11.0, 1, "ex11 distance totale")
ok(11.0 > 10, "ex11 cible atteinte")
egal(2.1 ** 2 / (2 * 0.2), 11.0, 1, "ex11 distance d'arrêt (modèle continu)")
ok(longueurs("ex11_cor") == [0.6, 0.7, 0.8, 0.9, 1.0, 1.0], f"ex11 flèches {longueurs('ex11_cor')}")

# ---------------------------------------------------------------- exercice 12
egal(2 * pi_ * FM.R12, 157, 0, "ex12 tour")
egal(2 * pi_ * FM.R12 / FM.T12, 0.44, 2, "ex12 vitesse")
corde = 2 * FM.R12 * sin_(pi_ / 12)
egal(corde, 12.9, 1, "ex12 corde")
egal(12.9 / FM.DT12, 0.43, 2, "ex12 vitesse approchée")
egal(157 / 12, 13.1, 1, "ex12 arc")
egal(0.43 / FM.VEC12, 0.86, 2, "ex12 flèche")
ok(longueurs("ex12_cor") == [0.86, 0.86, 0.86, 0.86, 1.0], f"ex12 flèches {longueurs('ex12_cor')}")
egal(157 / 6, 26, 0, "ex12 erreur fréquente")
ok(True, "fin")
