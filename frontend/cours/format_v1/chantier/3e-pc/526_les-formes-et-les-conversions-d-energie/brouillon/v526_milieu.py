TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig526", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
g_ = 9.8

# ---------------------------------------------------------------- conservation de l'énergie dans les diagrammes chiffrés
recu, utile, perdu = FM.LAMPE_J
ok(recu == utile + perdu, "ex2 : 100 = 30 + 70")
egal(utile / recu, 0.30, 2, "ex2 : rendement 30 %")
egal(FM.E4 * FM.REND4, 450, 0, "ex4 : 450 J")
egal(FM.E4 * (1 - FM.REND4), 50, 0, "ex4 : 50 J")
egal(FM.E9 * FM.REND9, 200, 0, "ex9 : 200 J")
egal(FM.E9 * (1 - FM.REND9), 800, 0, "ex9 : 800 J")
egal(FM.MOTEUR_C[1] / FM.MOTEUR_C[0], 0.80, 2, "cours : moteur 80 %")
for n_, r_, u_ in FM.LAMPES6:
    ok(u_ < r_, f"ex6 : {n_} utile < reçue")
egal(100 - 5, 95, 0, "ex6 : 95 J")
egal(100 - 40, 60, 0, "ex6 : 60 J")
egal(40 / 5, 8, 0, "ex6 : 8 fois")
egal(40 / 0.05, 800, 0, "ex6 : 800 J")

# ---------------------------------------------------------------- formes d'énergie (exercice 1) et sources (exercice 3)
ok(FM.SITU1 == ["cinétique", "de position", "chimique", "lumineuse", "thermique", "électrique"], "ex1 : ordre A à F")
ok([n for n, r in FM.SOURCES3 if r] == ["Soleil", "vent", "eau des barrages", "bois"], "ex3 : renouvelables")
ok([i + 1 for i, (n, r) in enumerate(FM.SOURCES3) if not r] == [3, 4, 5], "ex3 : non renouvelables 3, 4, 5")

# ---------------------------------------------------------------- balle de tennis (ex7)
E7 = FM.M7 * g_ * FM.H7
egal(E7, 1.12, 2, "ex7 : 1,12 J")
egal(FM.M7 * g_ * 1.4, 0.78, 2, "ex7 : 0,78 J")
egal(E7 - FM.M7 * g_ * 1.4, 0.34, 2, "ex7 : 0,34 J")
egal(57 * g_ * 2.0, 1117, 0, "ex7 : erreur 1 117 J")

# ---------------------------------------------------------------- barrage (ex8 et cours)
E8 = FM.V8 * FM.RHO8 * g_ * FM.H8
egal(E8 / 1e6, 3.92, 2, "ex8 : 3,92e6 J")
egal(E8 * FM.REND8 / 1e6, 3.53, 2, "ex8 : 3,53e6 J")
egal(E8 * (1 - FM.REND8) / 1e6, 0.39, 2, "ex8 : 0,39e6 J")
egal(E8 * FM.REND8 / 3.6e6, 0.98, 2, "ex8 : 0,98 kWh")

# ---------------------------------------------------------------- perche (ex10)
Ec10 = 0.5 * FM.M10 * FM.V10 ** 2
egal(FM.V10 ** 2, 90.25, 2, "ex10 : 9,5²")
egal(Ec10, 3159, 0, "ex10 : 3 159 J")
egal(FM.M10 * g_ * (FM.H10_1 - FM.H10_0), 3087, 0, "ex10 : 3 087 J")
egal(0.5 * 70 * 9.5, 332.5, 1, "ex10 : erreur sans carré")

# ---------------------------------------------------------------- voiture électrique (ex11)
egal(50 / 15 * 100, 333, 0, "ex11 : 333 km")
egal(0.90 * 15, 13.5, 1, "ex11 : 13,5 kWh")
egal(15 - 13.5, 1.5, 1, "ex11 : 1,5 kWh")
egal(1.5 * 3.6e6 / 1e6, 5.4, 1, "ex11 : 5,4e6 J")
egal(15 / 50, 0.3, 1, "ex11 : erreur 0,3")
egal(3 - 1, 2, 0, "ex11 : Li+ 2 électrons")

# ---------------------------------------------------------------- chaudière (ex12)
E12 = FM.BESOIN12 / FM.REND12
egal(E12, 14118, 0, "ex12 : 14 118 kWh")
egal(E12 / FM.PCI12, 3529, 0, "ex12 : 3 529 kg")

# ---------------------------------------------------------------- cours
egal(0.057 * g_ * 2.0, 1.1, 1, "cours : balle 1,1 J")
egal(1000 * g_ * 400 / 1e6, 3.92, 2, "cours : barrage 3,92e6 J")
egal(200 / 0.20, 1000, 0, "cours : panneau 1 000 J")
egal(50 * 32e6 / 1e9, 1.6, 1, "cours : plein d'essence 1,6e9 J")
egal(0.1 * g_ * 1, 1.0, 1, "cours : pomme 1 J")

# ---------------------------------------------------------------- équations
ce_ = [e for e in re_.findall(r"\\ce\{([^{}]*)\}", TOUT) if "->" in e]
for e_ in ce_:
    ok(bilan(e_), f"équation non ajustée : {e_}")
ok("C + O2 -> CO2" in ce_, "ex12 : combustion du carbone")
