TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as m_

spec_ = importlib.util.spec_from_file_location("fig532", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
C_ = FM.C_LUM

# ---------------------------------------------------------------- données des figures
ok((FM.C_LUM, FM.V_FIBRE, FM.V_SON) == (3.0e8, 2.0e8, 340), "vitesses")
ok(FM.T_LUNE == 2.56 and FM.D4 == 1.5e11 and FM.T6 == 40e-9, "figures ex4, ex5, ex6")
ok((FM.D8, FM.T8_ATT) == (1.8e11, 7) and (FM.D9, FM.ALT9) == (6.0e6, 3.6e7), "ex8, ex9")
ok((FM.D10, FM.T10_ECLATS) == (3400.0, 5.0) and FM.ALT11 == 815e3 and (FM.E12, FM.P12) == (20.0, 5.0), "ex10 à ex12")
ok(FM.COULEURS[0].startswith("violet") and FM.COULEURS[-1].startswith("red"), "spectre : du violet au rouge")

# ---------------------------------------------------------------- cours
egal(1.5e11 / C_, 500, 0, "cours : 500 s")
egal(500 // 60, 8, 0, "cours : 8 min")
egal(500 % 60, 20, 0, "cours : 20 s")
egal(C_ * 2.56 / 2 / 1e8, 3.84, 2, "cours : 3,84e8 m")
egal(C_ * 365.25 * 24 * 3600 / 1e15, 9.5, 1, "cours : année-lumière 9,5e15 m")
ok(800000 < C_ / 340 < 1e6, "cours : presque un million de fois")
egal(300000 * 1000, C_, 0, "cours : 300 000 km/s")

# ---------------------------------------------------------------- géométrie des ombres (rayons tangents)
d_ = m_.hypot(2.4, 0.0)
a_ = m_.asin(0.45 / d_)
ok(5.4 * m_.tan(a_) > 0.45, "ombre portée plus grande que l'objet")
d2_ = 1.5
ok(m_.asin(0.45 / d2_) > a_, "objet plus proche : rayons plus écartés, ombre plus grande")

# ---------------------------------------------------------------- ex4
egal(150e6 * 1e3 / 1e11, 1.5, 1, "ex4 : 1,5e11 m")
egal(FM.D4 / C_, 500, 0, "ex4 : 500 s")
egal(3.84e8 / C_, 1.28, 2, "ex4 : 1,28 s")
ok(round(1.5e11 / 3.84e8, -1) == 390, "ex4 : 390 fois")

# ---------------------------------------------------------------- ex5
egal(C_ * FM.T_LUNE / 2 / 1e8, 3.84, 2, "ex5 : 3,84e8 m")
egal(C_ * FM.T_LUNE / 2 / 1000, 384000, 0, "ex5 : 384 000 km")
egal(C_ * FM.T_LUNE / 1000, 768000, 0, "ex5 : erreur 768 000 km")

# ---------------------------------------------------------------- ex6
egal(FM.T6 / 1e-8, 4.0, 1, "ex6 : 4,0e-8 s")
egal(C_ * FM.T6 / 2, 6.0, 1, "ex6 : 6,0 m")
egal(2 * 9.0 / C_ * 1e9, 60, 0, "ex6 : 60 ns")
egal(2 * 6.0 / 340, 0.035, 3, "ex6 : 0,035 s")
ok(800000 < (2 * 6.0 / 340) / FM.T6 < 1e6, "ex6 : près d'un million de fois")
egal(C_ * 1e-9, 0.30, 2, "ex6 : 30 cm par ns")
egal(C_ * 1e-9 / 2, 0.15, 2, "ex6 : 15 cm d'erreur")

# ---------------------------------------------------------------- ex8
egal(FM.D8 / C_, 600, 0, "ex8 : 600 s")
egal(FM.D8 / C_ / 60, 10, 0, "ex8 : 10 min")
egal(10 - FM.T8_ATT, 3, 0, "ex8 : 3 min")
egal(2 * 10, 20, 0, "ex8 : 20 min")
egal(5.6e10 / C_, 187, 0, "ex8 : 187 s")
egal(5.6e10 / C_ / 60, 3, 0, "ex8 : environ 3 min")

# ---------------------------------------------------------------- ex9
egal(C_ / FM.V_FIBRE, 1.5, 1, "ex9 : 1,5")
egal(FM.D9 / FM.V_FIBRE, 0.030, 3, "ex9 : 30 ms")
egal(2 * FM.ALT9 / C_, 0.24, 2, "ex9 : 0,24 s")
egal((2 * FM.ALT9 / C_) / (FM.D9 / FM.V_FIBRE), 8, 0, "ex9 : 8 fois")
egal(2 * FM.ALT9 / FM.D9, 12, 0, "ex9 : 12 fois plus long")

# ---------------------------------------------------------------- ex10
egal(FM.D10 / C_ * 1e6, 11, 0, "ex10 : 11 µs")
egal(FM.D10 / C_ / 1e-5, 1.1, 1, "ex10 : 1,1e-5 s")
egal(FM.D10 / FM.V_SON, 10, 0, "ex10 : 10 s")
egal(60 / FM.T10_ECLATS, 12, 0, "ex10 : 12 éclats")

# ---------------------------------------------------------------- ex11
egal(2 * FM.ALT11 / C_ * 1000, 5.43, 2, "ex11 : 5,43 ms")
egal(FM.ALT11 / C_ * 1000, 2.72, 2, "ex11 : erreur 2,72 ms")
egal(2 * 1.0 / C_ / 1e-9, 6.7, 1, "ex11 : 6,7 ns")

# ---------------------------------------------------------------- ex12
egal(FM.E12 / FM.P12, 4.0, 1, "ex12 : 4,0 h")

# ---------------------------------------------------------------- figures et réponses absentes des énoncés
ok("$t = 500$ s" in FM.FIGURES["ex4_cor"] and "$t = " not in FM.FIGURES["en4_soleil"], "figure ex4")
ok("approx 384" in FM.FIGURES["ex5_cor"] and "approx 384" not in FM.FIGURES["en5_lune"], "figure ex5")
ok("= 6{,}0$ m" in FM.FIGURES["ex6_cor"] and "6{,}0$ m" not in FM.FIGURES["en6_telemetre"], "figure ex6")
ok("$600$ s" in FM.FIGURES["ex8_cor"] and "$600$" not in FM.FIGURES["en8_mars"], "figure ex8")
ok("30$ ms" in FM.FIGURES["ex9_cor"] and "ms" not in FM.FIGURES["en9_fibre"], "figure ex9")
ok("$815$ km" in FM.FIGURES["ex11_cor"] and "$815$" not in FM.FIGURES["en11_satellite"], "figure ex11")
ok("correct" in FM.FIGURES["ex2_cor"] and "correct" not in FM.FIGURES["en2_schemas"], "figure ex2")

egal(300000 / 40000, 7.5, 1, "cours : 7,5 tours de la Terre")
egal(1e11 / 1e8, 1000, 0, "cours : puissances de dix")
