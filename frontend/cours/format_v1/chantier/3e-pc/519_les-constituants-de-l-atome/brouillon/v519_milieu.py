TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig519", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def particules_(nom, leg_e=True):
    """(protons, neutrons, électrons) dessinés, sans compter la légende."""
    f = FM.FIGURES[nom]
    p = f.count("ball color=red!75!black]") - 1
    n = f.count("ball color=otInk!45]") - 1
    e = f.count("\\fill[blue!70!black]") - (1 if leg_e else 0)
    return p, n, e


# ---------------------------------------------------------------- atomes dessinés = textes
ok(particules_("c_atome", leg_e=False) == (6, 6, 6), f"cours : carbone {particules_('c_atome', False)}")
for nom_ in ("en1_lithium", "ex1_cor"):
    ok(particules_(nom_) == (3, 4, 3), f"{nom_} : lithium {particules_(nom_)}")
for nom_ in ("en3_helium", "ex3_cor"):
    ok(particules_(nom_) == (2, 2, 2), f"{nom_} : hélium {particules_(nom_)}")
for nom_ in ("en9_sodium", "ex9_cor"):
    ok(particules_(nom_) == (11, 12, 11), f"{nom_} : sodium {particules_(nom_)}")

# ---------------------------------------------------------------- tableau périodique
ok(FM.ELEMENTS[7] == "O" and FM.ELEMENTS[10] == "Na" and FM.ELEMENTS[16] == "Cl" and FM.ELEMENTS[5] == "C", "tableau : O 8, Na 11, Cl 17, C 6")
ok(FM.ELEMENTS[2] == "Li" and FM.ELEMENTS[1] == "He" and FM.ELEMENTS[12] == "Al" and FM.ELEMENTS[17] == "Ar", "tableau : Li, He, Al, Ar")
ok(sum(1 for z in range(1, 19) if FM.POS[z][0] == 2) == 8, "tableau : 8 éléments dans la 3e ligne")
ok(len(set(FM.POS.values())) == 18, "tableau : cases distinctes")

# ---------------------------------------------------------------- compositions
for nom_, sym_, Z_, A_ in FM.ATOMES4:
    ok(f"${Z_}$ protons, ${A_ - Z_}$ neutrons et ${Z_}$ électrons" in EXOS, f"ex4 : {nom_}")
for (Z_, A_) in ((11, 23), (13, 27), (26, 56), (29, 63), (2, 4), (8, 16), (17, 35), (6, 12), (6, 14), (8, 18)):
    ok(A_ - Z_ >= 0, f"neutrons {Z_}/{A_}")
egal(23 - 11, 12, 0, "sodium : 12 neutrons")
egal(56 - 26, 30, 0, "fer : 30 neutrons")
egal(63 - 29, 34, 0, "cuivre : 34 neutrons")
egal(29 - 2, 27, 0, "Cu2+ : 27 électrons")
egal(FM.Z8 + FM.N8, 56, 0, "ex8 : A = 56")
egal(26 + 32, 58, 0, "ex8 : isotope 58")
egal(35 - 17, 18, 0, "cours : chlore 18 neutrons")

# ---------------------------------------------------------------- tailles et masses
egal(FM.D_ATOME / FM.D_NOYAU, 1e5, 0, "atome / noyau = 10^5")
egal(1 * 1e5 / 1e5, 1, 0, "1 cm × 10^5 = 1 km")
egal(3e-7 / 3e-10, 1000, 0, "feuille d'or : 1 000 atomes")
egal(8e-5 / 1e-10, 8e5, 0, "cheveu : 800 000 atomes")
egal(FM.M_P / FM.M_E, 1833, 0, "proton / électron")
egal(4 * FM.M_P * 1e27, 6.68, 2, "noyau d'hélium")
egal(2 * FM.M_E * 1e30, 1.82, 2, "deux électrons")
ok(abs(6.68e-27 / 1.82e-30 - 3670) < 1, "noyau / électrons hélium")
egal(12 * FM.M_P * 1e26, 2.0, 1, "atome de carbone")
egal(6 * FM.M_E * 1e30, 5.5, 1, "6 électrons")
egal(23 * FM.M_P * 1e26, 3.84, 2, "atome de sodium")
ok(round(FM.EP10 / FM.D_AL, -3) == 55000, "feuille d'aluminium : 55 000 atomes")
ok(round(2.9e-10 / 7e-15, -3) == 41000, "aluminium : noyau 41 000 fois plus petit")
egal(0.016e-3, FM.EP10, 7, "0,016 mm = 1,6 × 10^-5 m")
egal(FM.L11 * FM.S11, 1.5, 1, "fil : 1,5 cm³")
egal(FM.RHO_CU * 1.5, 13.44, 2, "fil : 13,44 g")
egal(FM.RHO_HE * FM.V12 * 1000, 1.8, 1, "ballon : 1,8 g d'hélium")
egal(FM.RHO_AIR * FM.V12 * 1000, 12, 0, "ballon : 12 g d'air")
egal(1.8 + 3.0, 4.8, 1, "ballon : 4,8 g")
ok(4.8 < 12, "le ballon s'envole")
