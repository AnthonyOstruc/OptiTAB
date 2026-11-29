TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_

spec_ = importlib.util.spec_from_file_location("fig522", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

PL_ = {n: (d, dist, rho, tell) for n, d, dist, rho, _, tell in FM.PLANETES}
C_ = FM.C_KMS
UA_ = 1.5e8
AL_ = 9.5e12

# ---------------------------------------------------------------- données des planètes
ok([n for n, *_ in FM.PLANETES] == ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"], "ordre des planètes")
ok([n for n, v in PL_.items() if v[3]] == ["Mercure", "Vénus", "Terre", "Mars"], "telluriques")
ok(all(PL_[a][1] < PL_[b][1] for a, b in zip(list(PL_)[:-1], list(PL_)[1:])), "distances croissantes")
ok(max(PL_, key=lambda n: PL_[n][0]) == "Jupiter", "Jupiter la plus grosse")
ok(max(PL_, key=lambda n: PL_[n][2]) == "Terre", "Terre la plus dense")
ok([n for n, v in PL_.items() if v[2] < 1] == ["Saturne"], "seule Saturne moins dense que l'eau")
egal(143000 / 12760, 11.2, 1, "Jupiter / Terre")
egal(PL_["Neptune"][1] / 150, 30, 0, "Neptune 30 ua")
egal(PL_["Mars"][1] / 150, 1.52, 2, "Mars 1,52 ua")
egal(5.2 * 150, 780, 0, "Jupiter 780 Mkm")
egal(PL_["Saturne"][1] / 150, 9.53, 2, "Saturne 9,53 ua")
egal(165 * 1.5e8 / 1e10, 2.475, 3, "Voyager 2,5e10 km")
egal(165 / 30, 5.5, 1, "Voyager 5,5 fois Neptune")
# figures : rayons à l'échelle, rapport Jupiter / Terre
r_ = {n: d / 2 * FM.K_PL for n, (d, *_) in PL_.items()}
egal(r_["Jupiter"] / r_["Terre"], 11.2, 1, "figure planètes : rapport des rayons")
egal(4.5e9 / (1 / FM.K_PL) / 100 / 100, 4.2, 1, "Neptune à l'échelle des tailles : ≈ 415 m (centaines de m)")
ok(min(b - a for a, b in zip(FM.X_PL, FM.X_PL[1:])) >= 0.849, "planètes espacées")

# ---------------------------------------------------------------- lumière
egal(1.5e8 / C_, 500, 0, "Soleil 500 s")
ok(divmod(500, 60) == (8, 20), "8 min 20 s")
egal(3.84e5 / C_, 1.28, 2, "Lune 1,28 s")
egal(3.0e5 * 365 * 24 * 3600 / 1e12, 9.46, 2, "année-lumière 9,46e12 km")
egal(365 * 24 * 3600 / 1e7, 3.15, 2, "un an 3,15e7 s")
egal(4.2 * AL_ / 1e13, 3.99, 2, "Proxima 4,0e13 km")
egal(2.25e8 / C_, 750, 0, "Mars 750 s")
egal(750 / 60, 12.5, 1, "12,5 min")
egal(2.25e8 / 3.84e5, 586, 0, "Mars / Lune 586")
egal(FM.D9_KM / C_, 2100, 0, "sonde 2 100 s")
egal(2100 / 60, 35, 0, "35 min")
egal(FM.D9_KM / UA_, 4.2, 1, "sonde 4,2 ua")
egal(5.2 - 1, 4.2, 1, "Terre entre Soleil et Jupiter")
egal(1.5e6 / C_, 5, 0, "Webb 5 s")
egal(8.6 * AL_ / 1e13, 8.17, 2, "Sirius 8,2e13 km")
egal(13.8 - 13, 0.8, 1, "0,8 milliard d'années")
ok(round(4.2 * AL_ / UA_, -4) == 270000, "Proxima ≈ 270 000 ua")
t_h = 4.0e13 / 6.0e4
egal(t_h / 1e8, 6.67, 2, "voyage 6,7e8 h")
ok(round(t_h / 8760, -3) == 76000, "voyage 76 000 ans")
ok(round(4.2 * AL_ / 6.0e4 / 8760, -3) == 76000, "voyage (valeur non arrondie) 76 000 ans")

# ---------------------------------------------------------------- tailles
egal(10 ** -10 / 10 ** -15, 1e5, 0, "atome / noyau")
egal(1.3e7 / 1e3, 1.3e4, 0, "Terre en km")
egal(1e21 / 1e13, 1e8, 0, "Voie lactée / système solaire")
ok([e for _, e, _ in FM.TAILLES] == sorted(e for _, e, _ in FM.TAILLES), "tailles rangées")
ok(-10 < math_.log10(3e-10) < -5, "molécule d'eau entre B et C")
ok([n for n, _, _ in FM.TAILLES2] == ["noyau", "atome", "cellule", "être humain", "Terre"], "ex2 : A à E")

# ---------------------------------------------------------------- éléments
ok(sum(p for _, p in FM.UNIVERS) == 100 and sum(p for _, p in FM.CORPS) == 100, "compositions à 100 %")
egal(74 + 24, 98, 0, "H + He")
egal(65 + 18 + 10 + 3, 96, 0, "O C H N")
egal(4 - 2, 2, 0, "hélium : 2 neutrons")

# ---------------------------------------------------------------- masses volumiques
egal(6.42e23 / 1.63e20, 3939, 0, "Mars 3 940 kg/m3")
egal(5.97e24 / 1.08e21, 5528, 0, "Terre 5 500 kg/m3")
egal(FM.FACT10 * FM.RHO_TERRE, 8.8, 1, "planète X 8,8")
ok(FM.FACT10 * FM.RHO_TERRE > 7.9, "X plus dense que le fer")
egal(5.5 / 1.6, 3.4, 1, "rapport tellurique / géante min")
egal(5.5 / 0.69, 8.0, 0, "rapport max ≈ 8")
egal(3.9 / 1.6, 2.4, 1, "rapport min ≈ 2")

# ---------------------------------------------------------------- maquette
pos_ = {n: u * FM.MAQ_M_PAR_UA for n, u in FM.UA_MAQ}
egal(pos_["Terre"], 2.0, 1, "maquette Terre")
egal(pos_["Mars"], 3.04, 2, "maquette Mars")
egal(pos_["Jupiter"], 10.4, 1, "maquette Jupiter")
egal(pos_["Saturne"], 19.08, 2, "maquette Saturne")
egal(pos_["Uranus"], 38.4, 1, "maquette Uranus")
egal(pos_["Neptune"], 60.2, 1, "maquette Neptune")
ok(pos_["Neptune"] < FM.COUR_M, "Neptune dans la cour")
egal(1.4e6 / 1.5e8, 0.0093, 4, "rapport Soleil")
egal(1.4e6 / 1.5e8 * 2, 0.0187, 4, "Soleil 1,9 cm")
egal(12760 / 1.5e8 * 2 * 1e4, 1.70, 2, "Terre 1,7e-4 m")

# ---------------------------------------------------------------- transfert Terre-Mars : demi-ellipse tangente aux deux orbites
egal(FM.C11 + FM.A11, round(FM.R_T11, 6), 6, "périhélie sur l'orbite terrestre")
egal(FM.C11 - FM.A11, round(-FM.R_M11, 6), 6, "aphélie sur l'orbite de Mars")
egal(math_.sqrt(FM.A11 ** 2 - FM.B11 ** 2), round(abs(FM.C11), 6), 6, "Soleil au foyer de l'ellipse")
egal(sum(FM.MOIS11), 30, 0, "mission 30 mois")
egal(30 / 12, 2.5, 1, "2,5 ans")
