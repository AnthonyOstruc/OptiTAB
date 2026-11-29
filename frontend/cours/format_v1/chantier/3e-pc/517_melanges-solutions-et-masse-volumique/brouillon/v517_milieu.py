TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig517", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- cours
egal(FM.M_BECHER_C + FM.M_EAU_C + FM.M_SEL_C, 305.0, 1, "cours : 305,0 g")
ok("$305{,}0$ g" in COURS and "$10{,}0$ g de sel dans $200{,}0$ g" in COURS, "cours : masses de la dissolution")
egal(300 + 15, 315, 0, "cours : 315 g")
egal(360 * 0.20, 72, 0, "cours : 72 g")
egal(100 - 72, 28, 0, "cours : 28 g")
egal(FM.M_C / FM.V_C, 0.79, 2, "cours : éthanol 0,79")
egal(62.0 - 50.0, 12.0, 1, "cours : caillou 12,0 mL")
egal(32.4 / 12.0, 2.70, 2, "cours : aluminium")
egal(2.70 * 50, 135, 0, "cours : lingot 135 g")
egal(81 / 90, 0.90, 2, "cours : bougie")
egal(50 * 1000, 50000, 0, "cours : piscine")
ok(FM.position(FM.COUCHES_C, 0.24) == "huile" and FM.position(FM.COUCHES_C, 0.96) == "eau" and FM.position(FM.COUCHES_C, 2.50) is None,
   "cours : bouchon sur l'huile, perle sur l'eau, bille au fond")
for n_, r_ in (("éthanol", "0{,}79"), ("huile", "0{,}92"), ("eau", "1{,}00"), ("aluminium", "2{,}70"), ("fer", "7{,}87"), ("or", "19{,}3")):
    ok(f"| {n_} | ${r_}$ |" in COURS, f"cours : tableau {n_}")

# ---------------------------------------------------------------- exercices 1 à 4
ok([v[3] for v in FM.VERRES1] == ["homogène", "hétérogène", "hétérogène", "homogène"], "ex1 : réponses du schéma")
egal(FM.M_EAU2 + FM.M_SUCRE2, 270.0, 1, "ex2 : 270,0 g")
egal(FM.SOLU_SUCRE * 0.250, 500, 0, "ex2 : 500 g max")
egal(FM.M3 / FM.V3, 0.92, 2, "ex3 : huile 0,92")
egal(50.0 / 46.0, 1.09, 2, "ex3 : erreur fréquente 1,09")
egal(0.92 * 1000, 920, 0, "ex3 : 920 g")
egal(FM.V4_APRES - FM.V4_AVANT, 20.0, 1, "ex4 : volume")
egal(FM.M4 / 20.0, 7.87, 2, "ex4 : fer")
ok(min(FM.METAUX4, key=lambda k: abs(FM.METAUX4[k] - FM.M4 / 20.0)) == "fer", "ex4 : identification")
egal(2.70 * 20.0, 54.0, 1, "ex4 : aluminium 54,0 g")
for n_, r_ in FM.METAUX4.items():
    ok(f"| {n_} | ${str(r_).replace('.', '{,}')}" in EXOS, f"ex4 : tableau {n_}")

# ---------------------------------------------------------------- exercices 5 à 8
egal(FM.M_DISSOUS5, 90, 0, "ex5 : 90 g")
egal(FM.RESTE5, 10, 0, "ex5 : 10 g")
egal(250 + 90, 340, 0, "ex5 : 340 g")
egal(100 / 360, 0.278, 3, "ex5 : 0,278 L")
egal(278 - 250, 28, 0, "ex5 : 28 mL de plus")
egal(FM.L6 * FM.l6 * FM.H6, 144, 0, "ex6 : volume")
egal(FM.RHO_AIR * 144, 172.8, 1, "ex6 : masse d'air")
egal(1000 * 144, 144000, 0, "ex6 : eau")
egal(1000 / 1.2, 833, 0, "ex6 : rapport")
egal(144000 / 172.8, 833, 0, "ex6 : rapport des masses")
ok([n for n, *_ in FM.COUCHES8] == ["miel", "eau", "huile"] and all(a[1] > b[1] for a, b in zip(FM.COUCHES8, FM.COUCHES8[1:])),
   "ex8 : couches de bas en haut par masse volumique décroissante")
pos8 = {n: FM.position(FM.COUCHES8, r) for n, r, *_ in FM.OBJETS8}
ok(pos8 == {"bille d’acier": None, "raisin sec": "miel", "perle en plastique": "eau", "bouchon": "huile"}, f"ex8 : positions {pos8}")

# ---------------------------------------------------------------- exercices 9 à 12
egal(FM.V9_APRES - FM.V9_AVANT, 60, 0, "ex9 : volume")
egal(FM.M9 / 60, 10.5, 1, "ex9 : argent")
ok(min(FM.METAUX9, key=lambda k: abs(FM.METAUX9[k] - FM.M9 / 60)) == "argent", "ex9 : identification")
egal(19.3 * 60, 1158, 0, "ex9 : en or")
egal(FM.RHO_MER * FM.V10, 3.075, 3, "ex10 : 3,075 kg")
egal(FM.SEL_MER * FM.V10, 105, 0, "ex10 : 105 g")
egal(1025 - 1000, 25, 0, "ex10 : 25 g")
egal(FM.M11_PLEIN - FM.M11_VIDE, 50.4, 1, "ex11 : masse")
egal((FM.M11_PLEIN - FM.M11_VIDE) / FM.V11, 1.26, 2, "ex11 : glycérol")
egal(FM.M11_PLEIN / FM.V11, 3.81, 2, "ex11 : erreur fréquente")
ok(min(FM.RHO11, key=lambda k: abs(FM.RHO11[k] - 1.26)) == "glycérol", "ex11 : identification")
tot12_ = FM.M_EAU12 + FM.M_SUCRE12 + FM.M_SEL12
egal(tot12_, 531.5, 1, "ex12 : masse")
egal(tot12_ / FM.V12, 1.022, 3, "ex12 : masse volumique")
egal(2000 * 0.5, 1000, 0, "ex12 : sucre max")
egal(360 * 0.5, 180, 0, "ex12 : sel max")
ok(0.92 < 1.02, "ex12 : le glaçon flotte")
