TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig528", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- données des figures = données des textes
ok(FM.C_NOEUDS == (0.30, 0.18, 0.12) and FM.C_SERIE == (6.0, 3.5, 2.5) and FM.C_DERIV == 4.5, "figures du cours")
ok(FM.I3 == 0.25 and (FM.I4, FM.I4_L) == (0.45, 0.12) and (FM.U5_G, FM.U5_M) == (9.0, 5.6), "figures ex3 à ex5")
ok((FM.U6, FM.I6) == (4.5, (0.20, 0.30)) and (FM.U7, FM.N7, FM.I7, FM.I7_B) == (24.0, 10, 0.15, 0.10), "figures ex6, ex7")
ok(FM.I8 == (("radiateur", 8.7), ("bouilloire", 9.6), ("ordinateur", 0.6)) and FM.IMAX8 == 16, "figures ex8")
ok((FM.U9, FM.I9_L, FM.N9, FM.I9_P, FM.FUS9, FM.I9_C) == (12.0, 0.40, 3, 2.5, 5.0, 2.0), "données ex9")
ok(FM.U10 == 6.0 and (FM.I11, FM.I11_F, FM.I11_G) == (3.0, 1.2, 0.3), "figures ex10, ex11")
ok((FM.U12_P, FM.N12, FM.U12_D, FM.I12) == (1.5, 3, 3.2, 0.020), "figures ex12")

# ---------------------------------------------------------------- cours
I_, I1_, I2_ = FM.C_NOEUDS
egal(I1_ + I2_, I_, 2, "cours : loi des nœuds 0,30 = 0,18 + 0,12")
UG_, U1_, U2_ = FM.C_SERIE
egal(UG_ - U1_, U2_, 1, "cours : 6,0 − 3,5 = 2,5")
egal(0.25 * 1000, 250, 0, "cours : 250 mA")
egal(0.15 - 0.12, 0.03, 2, "cours : 0,03 A")
egal((0.15 - 0.12) * 1000, 30, 0, "cours : 30 mA")
egal(0.2 + 50 / 1000, 0.25, 2, "cours : 0,2 A + 50 mA = 0,25 A")
egal(8.7 + 9.6, 18.3, 1, "cours : multiprise 18,3 A")
ok(8.7 + 9.6 > 16, "cours : surcharge")
egal(12 - 8.9, 3.1, 1, "cours : 12 − 8,9 = 3,1 V")
egal(3 * 1.5, 4.5, 1, "cours : 3 piles de 1,5 V")

# ---------------------------------------------------------------- ex3 : ampèremètre
egal(FM.I3 * 1000, 250, 0, "ex3 : 250 mA")

# ---------------------------------------------------------------- ex4 : maquette de train
egal(FM.I4 - FM.I4_L, 0.33, 2, "ex4 : I2 = 0,33 A")
egal((FM.I4 - FM.I4_L) * 1000, 330, 0, "ex4 : 330 mA")
egal(FM.I4_L * 1000, 120, 0, "ex4 : 120 mA")
ok(2.5 < (FM.I4 - FM.I4_L) / FM.I4_L < 3, "ex4 : presque trois fois")
egal(FM.I4_L + FM.I4_L + (FM.I4 - FM.I4_L), 0.57, 2, "ex4 : 0,57 A")

# ---------------------------------------------------------------- ex5 : additivité
egal(FM.U5_G - FM.U5_M, 3.4, 1, "ex5 : U_L = 3,4 V")
egal(3.4 + 5.6, 9.0, 1, "ex5 : vérification")

# ---------------------------------------------------------------- ex6 : dérivation
egal(sum(FM.I6), 0.50, 2, "ex6 : 0,50 A")
egal(sum(FM.I6) * 1000, 500, 0, "ex6 : 500 mA")
egal(FM.U6 / 2, 2.25, 2, "ex6 : erreur 2,25 V")
egal(0 + FM.I6[1], 0.30, 2, "ex6 : 0,30 A")

# ---------------------------------------------------------------- ex7 : guirlandes
egal(FM.U7 / FM.N7, 2.4, 1, "ex7 : 2,4 V")
egal(FM.N7 * FM.I7_B, 1.0, 1, "ex7 : 1,0 A")
egal(FM.U7 / (FM.U7 / FM.N7), 10, 6, "ex7 : 10 fois trop de tension")
egal(FM.N7 - 1, 9, 0, "ex7 : 9 autres lampes")

# ---------------------------------------------------------------- ex8 : multiprise
tot8 = sum(i for _, i in FM.I8)
egal(tot8, 18.9, 1, "ex8 : 18,9 A")
ok(tot8 > FM.IMAX8, "ex8 : surcharge")
egal(8.7 + 0.6, 9.3, 1, "ex8 : 9,3 A sans la bouilloire")
ok(8.7 + 0.6 < 16, "ex8 : sous 16 A")

# ---------------------------------------------------------------- ex9 : fourgon
egal(FM.N9 * FM.I9_L, 1.2, 1, "ex9 : 1,2 A")
egal(FM.N9 * FM.I9_L + FM.I9_P, 3.7, 1, "ex9 : 3,7 A")
ok(FM.N9 * FM.I9_L + FM.I9_P < FM.FUS9, "ex9 : fusible tient")
egal(FM.N9 * FM.I9_L + FM.I9_P + FM.I9_C, 5.7, 1, "ex9 : 5,7 A")
ok(FM.N9 * FM.I9_L + FM.I9_P + FM.I9_C > FM.FUS9, "ex9 : fusible fond")

# ---------------------------------------------------------------- ex10 : court-circuit
egal(FM.U10 / 2, 3.0, 1, "ex10 : 3,0 V")
egal(FM.U10 - 0, 6.0, 1, "ex10 : 6,0 V")

# ---------------------------------------------------------------- ex11 : voilier
egal(FM.I11 - FM.I11_F - FM.I11_G, 1.5, 1, "ex11 : pompe 1,5 A")
egal(FM.I11_F + FM.I11_G, 1.5, 1, "ex11 : pompe arrêtée 1,5 A")
egal(1.2 + 0.3 + 1.5, 3.0, 1, "ex11 : vérification")

# ---------------------------------------------------------------- ex12 : lampe frontale
egal(FM.N12 * FM.U12_P, 4.5, 1, "ex12 : 4,5 V")
egal(FM.N12 * FM.U12_P - FM.U12_D, 1.3, 1, "ex12 : U_R = 1,3 V")
egal(20 / 1000, FM.I12, 3, "ex12 : 0,020 A")
egal(1.3 + 3.2, 4.5, 1, "ex12 : vérification")

# ---------------------------------------------------------------- valeurs écrites dans les figures
ok("$I = 0{,}30$ A" in FM.FIGURES["c_noeuds"] and "$I_1 = 0{,}18$ A" in FM.FIGURES["c_noeuds"] and "$I_2 = 0{,}12$ A" in FM.FIGURES["c_noeuds"], "figure c_noeuds")
ok("$U_2 = 2{,}5$ V" in FM.FIGURES["c_tensions"] and "$U_1 = 4{,}5$ V" in FM.FIGURES["c_tensions"], "figure c_tensions")
ok("$0{,}33$ A" in FM.FIGURES["ex4_cor"] and "$0{,}33$ A" not in FM.FIGURES["en4_train"], "figure ex4 : réponse absente de l'énoncé")
ok("$U_L = 3{,}4$ V" in FM.FIGURES["ex5_cor"] and "3{,}4" not in FM.FIGURES["en5_tensions"], "figure ex5")
ok("$I = 0{,}50$ A" in FM.FIGURES["ex6_cor"] and "0{,}50" not in FM.FIGURES["en6_derivation"], "figure ex6")
ok("18{,}9" in FM.FIGURES["ex8_cor"] and "18{,}9" not in FM.FIGURES["en8_multiprise"], "figure ex8")
ok("$1{,}5$ A" in FM.FIGURES["ex11_cor"] and "$1{,}5$ A" not in FM.FIGURES["en11_voilier"], "figure ex11")
ok("$U_R = 1{,}3$ V" in FM.FIGURES["ex12_cor"] and "1{,}3" not in FM.FIGURES["en12_frontale"], "figure ex12")
ok("$0{,}25$ A" in FM.FIGURES["ex3_cor"] and FM.FIGURES["en3_ampere"].count("$0{,}25$ A") == 1, "figure ex3 : position 2 inconnue dans l'énoncé")
