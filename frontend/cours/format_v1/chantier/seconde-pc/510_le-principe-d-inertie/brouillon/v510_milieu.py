TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
import re as re_
from math import atan2 as atan2_, degrees as degrees_, sqrt as sqrt_

spec_ = importlib.util.spec_from_file_location("fig510", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
RE_F = r"\\draw\[(fP|fR|fT|fF|fM|fS|dv|vit|copieV)\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)"


def fleches(nom, styles=("fP", "fR", "fT", "fF", "fM", "fS")):
    """(style, origine, extrémité, longueur) des flèches d’une figure."""
    res = []
    for st, a, b, c, d in re_.findall(RE_F, FM.FIGURES[nom]):
        if st in styles:
            a, b, c, d = map(float, (a, b, c, d))
            res.append((st, (a, b), (c, d), sqrt_((c - a) ** 2 + (d - b) ** 2)))
    return res


def longueurs(nom, styles=("fP", "fR", "fT", "fF", "fM", "fS")):
    return sorted(f[3] for f in fleches(nom, styles))


def proche(mesures, attendues, tol=0.006):
    attendues = sorted(attendues)
    return len(mesures) == len(attendues) and all(abs(a - b) < tol for a, b in zip(mesures, attendues))


g_ = FM.G_T
# ---------------------------------------------------------------- énoncés : ni somme, ni Δv, ni construction
for nom in FM.FIGURES:
    if nom.startswith("en"):
        ok(fleches(nom, ("fS", "dv", "copieV")) == [], f"{nom} : aucune réponse dans le schéma d'énoncé")
        ok("copie" not in FM.FIGURES[nom], f"{nom} : aucune construction dans l'énoncé")
for nom in ("en2_palet", "en3_sonde", "en5_balle", "en6_chute", "en7_parachute", "en8_ascenseur", "en9_chute",
            "en10_rondpoint", "en11_lune", "en12_autoroute"):
    ok(fleches(nom, ("fP", "fR", "fT", "fF", "fM")) == [], f"{nom} : aucune force dans l'énoncé")

# ---------------------------------------------------------------- poids toujours vertical vers le bas
for nom in FM.FIGURES:
    for st, o, e, L in fleches(nom, ("fP",)):
        ok(abs(e[0] - o[0]) < 1e-6 and e[1] < o[1], f"{nom} : poids vertical vers le bas")

# ---------------------------------------------------------------- cours
ok(proche(longueurs("c_somme"), [3.0, 4.0, 5.0]), "cours : 60 N, 80 N et somme 100 N -> 3, 4 et 5 cm")
egal(sqrt_(60 ** 2 + 80 ** 2), 100, 0, "cours Pythagore")
ok("$5{,}0 \\times 20 = 100$ N" in COURS and "$60 + 80 = 140$ N" in COURS, "cours : somme écrite")
egal(300 - 250, 50, 0, "cours tir à la corde")
egal(FM.M_PAL_C * g_, 2.94, 2, "cours poids du palet")
ok(proche(longueurs("c_inertie"), [1.96, 1.96]), "cours : flèches du palet 1,96 cm")
ecarts = [FM.X_PAL_C[i + 1] - FM.X_PAL_C[i] for i in range(3)]
ok(max(ecarts) - min(ecarts) < 1e-9, "cours : positions du palet également espacées")
egal(0.50 * g_, 4.9, 1, "cours livre")
egal(FM.V_C[1][0], 2.0, 1, "cours v1x")
egal(FM.V_C[1][1], 1.03, 2, "cours v1y")
egal(FM.V_C[2][1], 0.05, 2, "cours v2y")
egal(FM.V_C[2][1] - FM.V_C[1][1], -0.98, 2, "cours Δv")
egal(20 * 0.50 / 10, 1.0, 1, "cours chariot vide")
egal(20 * 0.50 / 20, 0.50, 2, "cours chariot chargé")
for i, attendu in enumerate([4.9, 14.7, 24.5, 34.3]):
    egal((FM.Y_CH[i + 1] - FM.Y_CH[i]) * 100, attendu, 1, f"cours chute : déplacement {i}")
for i, attendu in enumerate([0.49, 1.47, 2.45, 3.43]):
    egal(FM.V_CH[i], attendu, 2, f"cours chute : v{i}")
egal(g_ * 0.10, 0.98, 2, "cours g Δt")
ok(proche(longueurs("c_chute"), [FM.M_BILLE_CH * g_ / FM.ECH_FCH]) and abs(FM.M_BILLE_CH * g_ / FM.ECH_FCH - 1.96) < 1e-9, "cours : poids de la bille 1,96 cm")
ok([round(y, 3) for y in FM.Y_CH] == [0, 0.049, 0.196, 0.441, 0.784], "cours : positions du programme = figure")
pc = [b for b in BLOCS_PYTHON if "0.784" in b][0]
ok(lance(pc) == "0.98\n0.98\n0.98", "programme du cours")
ok("```console\n0.98\n0.98\n0.98\n```" in COURS, "console du cours")
egal(FM.K_V_C, 0.5, 1, "cours : échelle des vitesses")
dvc = fleches("c_deltav", ("dv",))
ok(len(dvc) == 1 and abs(dvc[0][3] - 0.98 / FM.K_V_C) < 0.006 and abs(dvc[0][1][0] - dvc[0][2][0]) < 1e-6 and dvc[0][2][1] < dvc[0][1][1],
   "cours : Δv vertical, vers le bas, 1,96 cm")

# ---------------------------------------------------------------- exercice 1
ok(proche(longueurs("en1_situations"), [1.0] * 4 + [1.96, 1.96, 1.2]), "ex1 énoncé : longueurs des flèches")
ok(proche(longueurs("ex1_cor"), [1.0] * 4 + [1.96, 1.96, 1.2]), "ex1 corrigé : longueurs des flèches")
egal(1.0 * 5, 5.0, 1, "ex1 livre")
egal(FM.M_VOIT1 * g_, 9800, 0, "ex1 poids voiture")
egal(1.96 * 5000, 9800, 0, "ex1 1,96 cm")
egal(1.2 * 5000, 6000, 0, "ex1 1,2 cm")
for st, o, e, L in fleches("en1_situations", ("fR",)):
    ok(abs(e[0] - o[0]) < 1e-6 and e[1] > o[1] and abs(o[1]) < 1e-6, "ex1 : R vertical vers le haut, depuis le contact")

# ---------------------------------------------------------------- exercice 2
egal(1.4 * 2, 2.8, 1, "ex2 distance réelle")
egal(FM.V_PAL2, 0.70, 2, "ex2 vitesse")
egal(0.028 / 0.040, 0.70, 2, "ex2 calcul")
egal(FM.M_PAL2 * g_, 1.96, 2, "ex2 poids")
ok(proche(longueurs("ex2_cor2"), [1.96, 1.96]), "ex2 forces 1,96 cm")
vs2 = fleches("ex2_cor", ("vit",))
ok(len(vs2) == 5 and all(abs(f[3] - FM.V_PAL2 / FM.ECH_V2) < 0.006 for f in vs2), "ex2 : cinq vecteurs vitesse de 0,70 cm")
ec2 = [sqrt_((FM.P2[i + 1][0] - FM.P2[i][0]) ** 2 + (FM.P2[i + 1][1] - FM.P2[i][1]) ** 2) for i in range(5)]
ok(all(abs(e - 1.4) < 1e-9 for e in ec2), "ex2 : écarts de 1,4 cm")

# ---------------------------------------------------------------- exercice 3
sci(17 * 3.15e7, 5.4, 2, "ex3 distance en un an")
egal(FM.DV_SONDE3, 5.0, 1, "ex3 Δv")
ok(proche(longueurs("ex3_cor2", ("fM", "dv")), [2.0, 2.0]), "ex3 : F 2,0 cm et Δv 2,0 cm")
for st, o, e, L in fleches("ex3_cor2", ("fM", "dv")):
    ok(e[0] < o[0] and abs(e[1] - o[1]) < 1e-6, "ex3 : F et Δv vers l'arrière")
vs3 = fleches("ex3_cor", ("vit",))
ok(len(vs3) == 5 and len({round(f[3], 3) for f in vs3}) == 1, "ex3 : vecteurs vitesse identiques")

# ---------------------------------------------------------------- exercice 4
egal(FM.S4, 34641, 0, "ex4 somme")
egal(FM.S4 / FM.ECH_F4, 3.46, 2, "ex4 flèche de la somme")
sci(2.0e4 * 0.866, 1.73, 3, "ex4 composante")
sci(2 * 1.73e4, 3.46, 3, "ex4 somme calculée")
sci(3.46e4 / (2 * 0.707), 2.4, 2, "ex4 câbles à 45°")
ok(proche(longueurs("en4_peniche"), [2.0, 2.0]), "ex4 énoncé : deux flèches de 2,0 cm")
ok(proche(longueurs("ex4_cor"), [2.0, 2.0, FM.S4 / FM.ECH_F4]), "ex4 corrigé : 2,0 ; 2,0 ; 3,46 cm")
ok(proche(longueurs("ex4_cor2"), [2.0] * 4 + [FM.S4 / FM.ECH_F4] * 2), "ex4 bilan : chaîne fermée")
f4 = fleches("ex4_cor2")
sx = sum(e[0] - o[0] for st, o, e, L in f4[3:])
sy = sum(e[1] - o[1] for st, o, e, L in f4[3:])
ok(abs(sx) < 0.01 and abs(sy) < 0.01, "ex4 : la chaîne des trois forces se referme")

# ---------------------------------------------------------------- exercice 5
ok(FM.POS5[2] == (0.3, 0.604) and FM.POS5[3] == (0.45, 0.759) and FM.POS5[4] == (0.6, 0.816), "ex5 : tableau = positions")
ok(FM.V5[2] == (1.5, 1.55) and FM.V5[3] == (1.5, 0.57), "ex5 : v2 et v3")
egal(FM.V5[3][1] - FM.V5[2][1], -0.98, 2, "ex5 Δv")
egal(FM.M_BALLE5 * g_, 0.57, 2, "ex5 poids")
egal(FM.M_BALLE5 * 0.98, 0.057, 3, "ex5 m Δv")
egal(FM.M_BALLE5 * g_ * 0.10, 0.057, 3, "ex5 P Δt")
egal(FM.M_BALLE5 * g_, 0.568, 3, "ex5 poids écrit 0,568")
dv5 = fleches("ex5_cor", ("dv",))
ok(len(dv5) == 1 and abs(dv5[0][3] - 1.96) < 0.006, "ex5 : Δv de 1,96 cm")
ok(proche(longueurs("ex5_cor", ("vit",)), [sqrt_(3.0 ** 2 + 1.14 ** 2)]), "ex5 : v3 (3,0 ; 1,14) cm")
ok(proche(longueurs("ex5_cor", ("copieV",)), [sqrt_(3.0 ** 2 + 3.1 ** 2)]), "ex5 : v2 (3,0 ; 3,1) cm")

# ---------------------------------------------------------------- exercice 6
for i, attendu in zip(range(1, 5), [0.734, 1.226, 1.714, 2.206]):
    egal(FM.V6[i], attendu, 3, f"ex6 v{i}")
for i, attendu in zip(range(1, 4), [0.492, 0.488, 0.492]):
    egal(FM.V6[i + 1] - FM.V6[i], attendu, 3, f"ex6 Δv{i}")
for i, attendu in zip(range(1, 5), [1.47, 2.45, 3.43, 4.41]):
    egal(FM.V6[i] / FM.ECH_V6, attendu, 2, f"ex6 longueur v{i}")
egal(g_ * 0.050, 0.49, 2, "ex6 g Δt")
egal(FM.M_BILLE6 * g_, 0.20, 2, "ex6 poids")
for k, y in enumerate(FM.Y6):
    ok(abs(y - 4.9 * (0.05 * k) ** 2 * 100) < 0.006, f"ex6 : M{k} conforme à la chute libre")

# ---------------------------------------------------------------- exercice 7
egal(FM.v_para7(20), 55, 0, "ex7 v à 20 s")
egal(FM.v_para7(35), 5, 0, "ex7 v à 35 s")
ok(FM.v_para7(15) > 54 and FM.v_para7(29) < 5.4, "ex7 : phases B et D à vitesse constante")
egal(55 * 3.6, 198, 0, "ex7 km/h")
egal(5 * 3.6, 18, 0, "ex7 km/h D")
egal(FM.M_PARA7 * g_, 784, 0, "ex7 poids")
ok(FM.F7["A"] == 400 and FM.F7["C"] == 1200, "ex7 : forces de l'air de l'énoncé = modèle")
egal(784 - 400, 384, 0, "ex7 somme A")
egal(1200 - 784, 416, 0, "ex7 somme C")
egal(FM.v_para7(5), 39, 0, "ex7 v à 5 s")
ok(proche(longueurs("ex7_cor2", ("fP", "fF")), [1.96] * 6 + [1.0, 3.0]), "ex7 : longueurs des forces")

# ---------------------------------------------------------------- exercice 8
egal(FM.M_ASC8 * g_, 7840, 0, "ex8 poids")
ok(FM.T8 == [8640, 7840, 7040] or all(abs(a - b) < 1e-6 for a, b in zip(FM.T8, [8640, 7840, 7040])), "ex8 tensions")
egal(800 * 0.50 / 800, 0.50, 2, "ex8 Δv")
egal((FM.PTS8[1][1] - FM.PTS8[0][1]) / (FM.PTS8[1][0] - FM.PTS8[0][0]) * 0.5, 0.50, 2, "ex8 pente du graphique")
for T, attendu in zip(FM.T8, [2.88, 2.61, 2.35]):
    egal(T / FM.ECH_F8, attendu, 2, "ex8 longueur de T")
egal(7840 / 3000, 2.61, 2, "ex8 longueur de P")
ok(proche(longueurs("ex8_cor2"), sorted([7840 / 3000] * 3 + [T / 3000 for T in FM.T8])), "ex8 : flèches de la figure")
for st, o, e, L in fleches("ex8_cor2", ("fT",)):
    ok(abs(o[1] - 1.0) < 1e-6, "ex8 : T au point d'attache (haut de la cabine)")
for st, o, e, L in fleches("ex8_cor2", ("fP",)):
    ok(abs(o[1] - 0.5) < 1e-6, "ex8 : P en G (centre de la cabine)")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if "0.3170" in b][0]
ok(lance(p9) == "0 0.39\n1 0.39\n2 0.39\n3 0.39", "ex9 sortie")
p9b = "m = 0.050\n" + p9.replace("    print(i, round(dv, 2))", "    print(i, round(m * dv / dt, 2))")
ok(lance(p9b) == "0 0.49\n1 0.49\n2 0.49\n3 0.49", "ex9 programme modifié")
ok("    print(i, round(m * dv / dt, 2))" in EXOS, "ex9 ligne modifiée écrite")
egal(FM.V9[0], 0.80, 2, "ex9 v0")
egal(FM.V9[1], 1.19, 2, "ex9 v1")
ok([round(v, 4) for v in FM.V9] == [0.8, 1.1925, 1.585, 1.9775, 2.37], "ex9 vitesses")
egal(0.050 * 0.3925 / 0.040, 0.4906, 4, "ex9 m Δv / Δt")
egal(0.050 * g_, 0.49, 2, "ex9 poids")
for i in range(5):
    ok(abs((FM.Y9[i + 1] - FM.Y9[i]) - (FM.Y9[1] - FM.Y9[0]) - 1.57 * i) < 0.006, f"ex9 : incréments réguliers {i}")
egal(g_ * 0.040 ** 2 * 100, 1.57, 2, "ex9 g Δt² en cm")

# ---------------------------------------------------------------- exercice 10
egal(FM.V10, 10, 0, "ex10 vitesse")
egal(10 * 3.6, 36, 0, "ex10 km/h")
egal(FM.DV10, 5.0, 1, "ex10 Δv")
egal(FM.S10, 6000, 0, "ex10 somme des forces")
dv10 = fleches("ex10_cor", ("dv",))[0]
egal(dv10[3], 1.25, 2, "ex10 longueur de Δv")
bx, by = FM.PT10[2]
ang_dv = degrees_(atan2_(dv10[2][1] - dv10[1][1], dv10[2][0] - dv10[1][0]))
ang_o = degrees_(atan2_(-by, -bx))
ok(abs(ang_dv - ang_o) < 1.0, f"ex10 : Δv dirigé vers O ({ang_dv:.1f}° / {ang_o:.1f}°)")
cordes = [sqrt_((FM.PT10[i + 1][0] - FM.PT10[i][0]) ** 2 + (FM.PT10[i + 1][1] - FM.PT10[i][1]) ** 2) * FM.K10 for i in range(5)]
ok(all(abs(c - 10) < 1e-6 for c in cordes), "ex10 : positions distantes de 10 m")
ok(proche(longueurs("ex10_cor", ("fS",)), [2.0]), "ex10 : somme 6 000 N -> 2,0 cm")

# ---------------------------------------------------------------- exercice 11
ok(FM.POS11[3] == (3.0, 2.7) and FM.POS11[4] == (4.0, 2.8) and FM.POS11[5] == (5.0, 2.5), "ex11 tableau")
ok(FM.V11[3] == (2.0, 0.2) and FM.V11[4] == (2.0, -0.6), "ex11 v3 et v4")
egal(FM.V11[4][1] - FM.V11[3][1], -0.8, 1, "ex11 Δv")
egal(0.80 / 0.50, 1.6, 1, "ex11 g Lune")
egal(FM.M_BALLE11 * FM.G_L11, 0.32, 2, "ex11 poids lunaire")
egal(FM.M_BALLE11 * g_, 1.96, 2, "ex11 poids terrestre")
egal(1.96 / 0.32, 6.1, 1, "ex11 rapport")
ok(proche(longueurs("ex11_cor3"), [1.6]), "ex11 : poids lunaire 1,6 cm")
dv11 = fleches("ex11_cor2", ("dv",))
ok(len(dv11) == 1 and abs(dv11[0][3] - 1.6) < 0.006, "ex11 : Δv 1,6 cm")

# ---------------------------------------------------------------- exercice 12
egal(FM.M_VOIT12 * g_, 12740, 0, "ex12 poids")
egal(12740 / 5000, 2.55, 2, "ex12 longueur P")
egal(650 / 250, 2.6, 1, "ex12 longueur f")
egal(FM.DV12, 0.50, 2, "ex12 pied levé")
egal(130 / 3.6, 36.1, 1, "ex12 vitesse en m/s")
egal(36.1 - 0.50, 35.6, 1, "ex12 nouvelle vitesse")
egal(35.6 * 3.6, 128, 0, "ex12 en km/h")
egal(FM.DV12B, 1.0, 1, "ex12 dépassement")
egal(1950 - 650, 1300, 0, "ex12 somme dépassement")
ok(proche(longueurs("ex12_cor"), [12740 / 5000] * 2 + [2.6, 2.6]), "ex12 : forces de la figure")
ok(proche(longueurs("ex12_cor2", ("fF", "dv")), [2.6, 2.0]), "ex12 : f 2,6 cm, Δv 2,0 cm")
ok(proche(longueurs("ex12_cor3", ("fM", "fF", "fS", "dv")), [3.9, 1.3, 2.6, 2.0]), "ex12 : dépassement")
