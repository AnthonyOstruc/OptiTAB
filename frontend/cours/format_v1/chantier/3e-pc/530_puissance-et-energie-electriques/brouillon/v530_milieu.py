TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig530", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
KWH = 3.6e6

# ---------------------------------------------------------------- données des figures = données des textes
ok(FM.PRIX == 0.20 and FM.P_BOUIL == 2200, "prix et bouilloire")
ok((FM.P1, FM.U1, FM.T1_MIN, FM.P2) == (1800, 230, 10, 3000), "ex1, ex2")
ok((FM.P3_INC, FM.P3_LED, FM.H3, FM.J3) == (60, 8, 5, 365), "ex3")
ok((FM.U4, FM.CAL4) == (230, 16) and FM.APP4 == (("bouilloire", 2200), ("cuiseur à riz", 700), ("micro-ondes", 1200)), "ex4")
ok((FM.E5, FM.P5, FM.P5_VEILLE, FM.P5_CHARGE) == (16.0, 6.4, 0.2, 18.0), "ex5")
ok([(p, t) for _, p, t, _ in FM.APP6] == [(10, 24), (100, 8), (80, 3), (40, 5)], "ex6")
ok((FM.U7, FM.E7, FM.P7_LAMPE, FM.P7_FRIGO) == (12.0, 1200.0, 6.0, 60.0), "ex7")
ok((FM.P8_IND, FM.T8_IND, FM.P8_RAD, FM.T8_RAD) == (1.8, 6, 2.0, 9), "ex8")
ok((FM.E9_JOUR, FM.E9_BAT, FM.P9_CHARGE) == (1.6, 0.5, 100), "ex9")
ok((FM.P10, FM.H10, FM.J10, FM.BAISSE10) == (1500, 4, 150, 0.14), "ex10")
ok((FM.U11, FM.P11_PLAQUES, FM.CAL11_PLAQUES, FM.P11_PRISES, FM.CAL11_PRISES) == (230, 7000, 32, 4000, 16), "ex11")
ok((FM.M12, FM.E12, FM.P12, FM.V12, FM.G12, FM.ECH12) == (1.2, 55.0, 150.0, 10.0, 9.8, 5.0), "ex12")

# ---------------------------------------------------------------- cours
egal(2200 / 230, 9.6, 1, "cours : bouilloire 9,6 A")
egal(6 / 12, 0.5, 1, "cours : lampe 0,5 A")
egal((2200 + 1800) / 230, 17.4, 1, "cours : 17,4 A")
egal(8 * 5, 40, 0, "cours : 40 Wh")
egal(1.5 * 4, 6, 0, "cours : 6 kWh")
egal(6 / 0.040, 150, 0, "cours : 150 fois")
egal(1800 * 600, 1080000, 0, "cours : 1 080 000 J")
egal(1.8 * 10 / 60, 0.30, 2, "cours : 0,30 kWh")
egal(10 / 60, 0.17, 2, "cours : 0,17 h")
egal(10 * 24, 240, 0, "cours : box 240 Wh")
egal(80 * 3, 240, 0, "cours : téléviseur 240 Wh")
egal(16 / 6.4, 2.5, 1, "cours : 2,5 h")
egal(1.5 * 4 * 150, 900, 0, "cours : 900 kWh")
egal(900 * 0.20, 180, 0, "cours : 180 €")
egal(4824 - 4512, 312, 0, "cours : 312 kWh")
egal(8 * 5 * 365 / 1000, 14.6, 1, "cours : 14,6 kWh")
egal(60 * 5 * 365 / 1000, 109.5, 1, "cours : 109,5 kWh")
ok(109.5 - 14.6 > 94, "cours : plus de 94 kWh")
egal(1 * 24, 24, 0, "cours : veille 24 Wh")
egal(24 * 365 / 1000, 9, 0, "cours : près de 9 kWh")
egal(1000 * 3600, 3.6e6, 0, "1 kWh en J")
egal(20 / 4, 5, 0, "cours : chargeur 5 V")
ok(round(15 * 365, -2) == 5500, "cours : 5 500 Wh")
egal(5.5 * 0.20, 1.10, 2, "cours : 1,10 €")
egal(800 / 230, 3.5, 1, "cours : aspirateur 3,5 A")
egal(8 / 230, 0.035, 3, "cours : lampe 0,035 A")
egal(0.30 * 365, 109.5, 1, "cours : 109,5 kWh")
egal(109.5 * 0.20, 22, 0, "cours : 22 €")
egal(1000 * 24, 24000, 0, "cours : 24 000 MWh")
egal(180 / 3600, 0.05, 2, "cours : 180 s = 0,05 h")
egal(2000 * 180, 360000, 0, "cours : 360 000 J")
egal(2000 * 0.05, 100, 0, "cours : 100 Wh")
egal(2 * 0.05, 0.1, 1, "cours : 0,1 kWh")
egal(0.1 * KWH, 360000, 0, "cours : 0,1 kWh = 360 000 J")
ok(abs(230 * 7.8 - 1800) < 10, "ex1 : 230 × 7,8 ≈ 1 800")
egal(6.4 / 0.2, 32, 0, "ex5 : 32 fois")
egal(60 * 20, 1200, 0, "ex7 : vérification 1 200 Wh")
egal(100 * 5, 500, 0, "ex9 : vérification 500 Wh")
egal(2 * 1500 / 230, 13, 0, "ex10 : deux radiateurs 13 A")
ok("$0{,}60$ kWh" not in FM.FIGURES["c_energie"], "figure c_energie : étiquettes sans valeurs")
for nom_, P_, c_ in FM.PUISSANCES_C:
    ok(f"${FM.fr(P_, 0)}$ W" in FM.FIGURES["c_puissances"], f"figure c_puissances : {nom_}")

# ---------------------------------------------------------------- ex1
egal(FM.P1 / 1000, 1.8, 1, "ex1 : 1,8 kW")
egal(FM.P1 / FM.U1, 7.8, 1, "ex1 : 7,8 A")
egal(FM.P1 / 1000 * FM.T1_MIN / 60, 0.30, 2, "ex1 : 0,30 kWh")
egal(FM.P1 * FM.T1_MIN * 60 / 1e6, 1.08, 2, "ex1 : 1,08e6 J")
egal(0.30 * KWH / 1e6, 1.08, 2, "ex1 : 0,30 kWh en J")

# ---------------------------------------------------------------- ex2
egal(4512 * KWH / 1e10, 1.6, 1, "ex2 : 1,6e10 J")

# ---------------------------------------------------------------- ex3
egal(FM.P3_INC * FM.H3, 300, 0, "ex3 : 300 Wh")
egal(FM.P3_LED * FM.H3, 40, 0, "ex3 : 40 Wh")
egal(FM.E3[0][1], 109.5, 1, "ex3 : 109,5 kWh")
egal(FM.E3[1][1], 14.6, 1, "ex3 : 14,6 kWh")
egal(FM.E3[0][1] - FM.E3[1][1], 94.9, 1, "ex3 : 94,9 kWh")
egal(FM.E3[0][1] / FM.E3[1][1], 7.5, 1, "ex3 : 7,5 fois")
egal(60 / 8, 7.5, 1, "ex3 : 60/8")
egal(94.9 * 0.20, 19, 0, "ex3 : 19 €")
ok(10 * 94.9 * 0.20 > 150, "ex3 : plus de 150 € pour dix lampes")

# ---------------------------------------------------------------- ex4
I4_ = [P / FM.U4 for _, P in FM.APP4]
for v_, a_ in zip(I4_, (9.6, 3.0, 5.2)):
    egal(v_, a_, 1, f"ex4 : {a_} A")
egal(sum(I4_), 17.8, 1, "ex4 : 17,8 A")
egal(9.6 + 3.0 + 5.2, 17.8, 1, "ex4 : somme arrondie")
egal(sum(P for _, P in FM.APP4), 4100, 0, "ex4 : 4 100 W")
egal(2900 / 230, 12.6, 1, "ex4 : 12,6 A")
ok(sum(I4_) > 16 > 2900 / 230, "ex4 : coupe avec trois, pas avec deux")

# ---------------------------------------------------------------- ex5
egal(FM.E5 * 3600, 57600, 0, "ex5 : 57 600 J")
egal(FM.E5 / FM.P5, 2.5, 1, "ex5 : 2,5 h")
egal(FM.E5 / FM.P5_VEILLE, 80, 0, "ex5 : 80 h")
egal(FM.E5 / FM.P5_CHARGE, 0.89, 2, "ex5 : 0,89 h")
egal(FM.E5 / FM.P5_CHARGE * 60, 53, 0, "ex5 : 53 min")
egal(FM.P5 * 1.5, 9.6, 1, "ex5 : 9,6 Wh")
egal(FM.E5 - FM.P5 * 1.5, 6.4, 1, "ex5 : 6,4 Wh")

# ---------------------------------------------------------------- ex6
E6_ = [P * t for _, P, t, _ in FM.APP6]
ok(E6_ == [240, 800, 240, 200], "ex6 : énergies par appareil")
egal(sum(E6_), 1480, 0, "ex6 : 1 480 Wh")
egal(sum(E6_) * 365 / 1000, 540, 0, "ex6 : 540 kWh")
egal(540 * 0.20, 108, 0, "ex6 : 108 €")
egal(10 * 8 * 365 / 1000, 29, 0, "ex6 : 29 kWh")
egal(29.2 * 0.20, 6, 0, "ex6 : 6 €")
egal(80 / 10, 8, 0, "ex6 : 8 fois")

# ---------------------------------------------------------------- ex7
egal(FM.P7_LAMPE / FM.U7, 0.5, 1, "ex7 : 0,5 A")
egal(FM.P7_FRIGO / FM.U7, 5.0, 1, "ex7 : 5,0 A")
egal(66 / 12, 5.5, 1, "ex7 : 5,5 A")
egal(FM.E7 / FM.P7_FRIGO, 20, 0, "ex7 : 20 h")
egal(FM.E7 / 66, 18.2, 1, "ex7 : 18,2 h")
egal(FM.E7 * 0.5 / 66, 9.1, 1, "ex7 : 9,1 h")

# ---------------------------------------------------------------- ex8
egal(1800 / 230, 7.8, 1, "ex8 : 7,8 A")
egal(2000 / 230, 8.7, 1, "ex8 : 8,7 A")
egal(FM.E8[0][1], 0.18, 2, "ex8 : 0,18 kWh")
egal(FM.E8[1][1], 0.30, 2, "ex8 : 0,30 kWh")
egal((0.30 - 0.18) / 0.30 * 100, 40, 0, "ex8 : 40 %")
egal(0.12 * 365, 43.8, 1, "ex8 : 43,8 kWh")
egal(43.8 * 0.20, 8.8, 1, "ex8 : 8,8 €")

# ---------------------------------------------------------------- ex9
egal(FM.E9_JOUR * KWH / 1e6, 5.76, 2, "ex9 : 5,76e6 J")
egal(FM.E9_JOUR / FM.E9_BAT, 3.2, 1, "ex9 : 3,2")
ok(int(FM.E9_JOUR / FM.E9_BAT + 1e-9) == 3, "ex9 : 3 recharges complètes")
egal(FM.E9_JOUR - 3 * FM.E9_BAT, 0.1, 1, "ex9 : 0,1 kWh restant")
egal(500 / FM.P9_CHARGE, 5, 0, "ex9 : 5 h")
egal(500 * 0.60 / FM.P9_CHARGE, 3, 0, "ex9 : 3 h")

# ---------------------------------------------------------------- ex10
egal(FM.P10 / 230, 6.5, 1, "ex10 : 6,5 A")
egal(FM.P10 / 1000 * FM.H10, 6, 0, "ex10 : 6 kWh")
egal(FM.E10, 900, 0, "ex10 : 900 kWh")
egal(FM.E10 * 0.20, 180, 0, "ex10 : 180 €")
egal(2 * 0.07, FM.BAISSE10, 2, "ex10 : 14 %")
egal(FM.E10 * (1 - FM.BAISSE10), 774, 0, "ex10 : 774 kWh")
egal(900 - 774, 126, 0, "ex10 : 126 kWh")
egal(126 * 0.20, 25, 0, "ex10 : 25 €")

# ---------------------------------------------------------------- ex11
egal(FM.P11_PLAQUES / FM.U11, 30.4, 1, "ex11 : 30,4 A")
ok(FM.P11_PLAQUES / FM.U11 < FM.CAL11_PLAQUES, "ex11 : plaques sous 32 A")
egal(2200 + 900 + 900, FM.P11_PRISES, 0, "ex11 : 4 000 W")
egal(FM.P11_PRISES / FM.U11, 17.4, 1, "ex11 : 17,4 A")
ok(FM.P11_PRISES / FM.U11 > FM.CAL11_PRISES, "ex11 : prises au-dessus de 16 A")
egal(7.0 * 0.75, 5.25, 2, "ex11 : 5,25 kWh")
egal(5.25 * 0.20, 1.05, 2, "ex11 : 1,05 €")

# ---------------------------------------------------------------- ex12
egal(FM.M12 * FM.G12, 11.8, 1, "ex12 : 11,8 N")
egal(FM.M12 * FM.G12 / FM.ECH12, 2.4, 1, "ex12 : flèches de 2,4 cm")
egal(FM.E12 / FM.P12, 0.367, 3, "ex12 : 0,367 h")
egal(FM.E12 / FM.P12 * 60, 22, 0, "ex12 : 22 min")
egal(22 * 60, 1320, 0, "ex12 : 1 320 s")
egal(FM.V12 * 1320, 13200, 0, "ex12 : 13 200 m")
egal(13.2 / 2, 6.6, 1, "ex12 : 6,6 km")
egal(FM.E12 / 60, 0.92, 2, "ex12 : 0,92 h")
egal(FM.E12 / 60 * 60, 55, 0, "ex12 : 55 min")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok("17{,}8" not in FM.FIGURES["en4_cuisine"] and "7{,}8" not in FM.FIGURES["en1_seche"], "énoncés ex1, ex4")
ok("17{,}4" not in FM.FIGURES["en11_tableau"] and "11{,}8" not in FM.FIGURES["en12_drone"], "énoncés ex11, ex12")
ok("0{,}5$ A" not in FM.FIGURES["en7_camping"], "énoncé ex7")
