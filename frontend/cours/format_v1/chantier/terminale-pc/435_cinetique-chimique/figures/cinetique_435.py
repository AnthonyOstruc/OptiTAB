# -*- coding: utf-8 -*-
"""Données numériques de la notion 435 « Cinétique chimique » (Terminale, physique-chimie).

Une seule source pour les énoncés, les figures (figures.py) et les vérifications (verif_435.py) :
toutes les mesures « expérimentales » des exercices sont calculées ici à partir d'un modèle
(loi d'ordre 1 le plus souvent), puis arrondies comme dans les énoncés.
"""
import math

LN2 = math.log(2)


def ordre1(c0, k, t):
    """Concentration d'un réactif qui disparaît selon une loi d'ordre 1."""
    return c0 * math.exp(-k * t)


def produit_ordre1(cf, k, t):
    """Concentration d'un produit quand le réactif limitant disparaît selon une loi d'ordre 1."""
    return cf * (1 - math.exp(-k * t))


# ---------------------------------------------------------------- cours
# Tangentes : réactif R, [R]0 = 10,0 mmol/L, k = 0,10 min-1 (tangentes à 0 et 10 min,
# qui coupent l'axe des temps 10 min plus tard : lecture facile).
TAN = {"c0": 10.0, "k": 0.10, "t1": 10.0}
# Temps de demi-réaction : produit P, [P]f = 8,0 mmol/L, t1/2 = 6,0 min.
DEMI = {"cf": 8.0, "t12": 6.0}
DEMI["k"] = LN2 / DEMI["t12"]
# Ordre 1 : [R]0 = 10,0 mmol/L, t1/2 = 5,0 min (divisions successives par deux).
COURS = {"c0": 10.0, "t12": 5.0}
COURS["k"] = LN2 / COURS["t12"]
# Facteurs cinétiques : même produit final 8,0 mmol/L, t1/2 = 12 min (20 °C) et 4 min (40 °C).
FACT = {"cf": 8.0, "t12_froid": 12.0, "t12_chaud": 4.0}
# Catalyse : sans catalyseur t1/2 = 40 min, avec catalyseur t1/2 = 5 min, même état final.
CATA = {"cf": 6.0, "t12_sans": 40.0, "t12_avec": 5.0}
# Programme Python du cours : [R]0 = 10,0 mmol/L, k = 0,0277 min-1 (t1/2 = 25 min), pas de 5 min.
PY_COURS = {"c0": 10.0, "t12": 25.0, "pas": 5, "n": 9}
PY_COURS["k"] = LN2 / PY_COURS["t12"]
PY_COURS["t"] = [i * PY_COURS["pas"] for i in range(PY_COURS["n"])]
PY_COURS["c"] = [round(ordre1(PY_COURS["c0"], PY_COURS["k"], t), 2) for t in PY_COURS["t"]]

# ---------------------------------------------------------------- exercice 2 : diiode, lecture de t1/2
EX2 = {"cf": 5.0, "t12": 10.0}  # mmol/L, min
EX2["k"] = LN2 / EX2["t12"]

# ---------------------------------------------------------------- exercice 3 : facteurs cinétiques
EX3 = {"t12": {1: 12.0, 2: 6.0, 3: 4.0, 4: 1.5}, "cf": 1.0}  # min ; [I2]f = 1,0 mmol/L

# ---------------------------------------------------------------- exercice 4 : tangentes
EX4 = {"c0": 20.0, "k": 0.050}  # mmol/L, min-1 (tangentes : axe coupé 20 min plus tard)
EX4["t12"] = LN2 / EX4["k"]

# ---------------------------------------------------------------- exercice 5 : suivi spectrophotométrique
EX5 = {"V1": 10.0e-3, "c1": 1.0e-2, "V2": 40.0e-3, "c2": 0.10, "kA": 2.5e2, "t12": 10.0,
       "t": [0, 2, 4, 6, 8, 10, 15, 20, 25, 30, 40, 50]}
EX5["n_H2O2"] = EX5["c1"] * EX5["V1"]
EX5["n_I"] = EX5["c2"] * EX5["V2"]
EX5["V"] = EX5["V1"] + EX5["V2"]
EX5["I2f"] = EX5["n_H2O2"] / EX5["V"]          # mol/L (H2O2 limitant)
EX5["Af"] = EX5["kA"] * EX5["I2f"]
EX5["k"] = LN2 / EX5["t12"]
EX5["A"] = [round(EX5["Af"] * (1 - math.exp(-EX5["k"] * t)), 3) for t in EX5["t"]]
EX5["v0"] = EX5["I2f"] * EX5["k"]              # mol/L/min, pente à l'origine

# ---------------------------------------------------------------- exercice 7 : titrages de prélèvements
EX7 = {"Vp": 10.0, "c": 2.00e-2, "t12": 12.0, "VE0": 16.0, "t": [0, 5, 10, 15, 20, 30, 40, 60]}
EX7["k"] = LN2 / EX7["t12"]
EX7["VE"] = [round(EX7["VE0"] * math.exp(-EX7["k"] * t), 1) for t in EX7["t"]]
EX7["coef"] = 5 / 2 * EX7["c"] / EX7["Vp"]     # [H2O2] (mol/L) = coef × VE (mL)
EX7["H2O2"] = [EX7["coef"] * v for v in EX7["VE"]]

# ---------------------------------------------------------------- exercice 8 : caféine
EX8 = {"C1": 3.60, "t12": 5.0, "t": [1, 2, 4, 6, 8, 12]}  # mg/L, h
EX8["k"] = LN2 / EX8["t12"]
EX8["C"] = [round(EX8["C1"] * math.exp(-EX8["k"] * (t - 1)), 2) for t in EX8["t"]]

# ---------------------------------------------------------------- exercice 9 : cristal violet (Python)
EX9 = {"c0": 20.0, "k": 0.025, "t": list(range(0, 44, 4))}  # µmol/L, min-1, min
EX9["c"] = [round(ordre1(EX9["c0"], EX9["k"], t), 2) for t in EX9["t"]]


def vitesses_centrees(t, c):
    """Ce que calcule le programme : vitesse approchée par le taux de variation centré."""
    V, C = [], []
    for i in range(1, len(t) - 1):
        V.append(-(c[i + 1] - c[i - 1]) / (t[i + 1] - t[i - 1]))
        C.append(c[i])
    return V, C


# ---------------------------------------------------------------- exercice 10 : catalase
EX10 = {"V_H2O2": 20.0e-3, "Vm": 24.0, "VO2f": 48.0, "t12": {"B": 6.0, "C": 0.5}, "t_max": 20}
EX10["nO2"] = EX10["VO2f"] * 1e-3 / EX10["Vm"]
EX10["nH2O2"] = 2 * EX10["nO2"]
EX10["c"] = EX10["nH2O2"] / EX10["V_H2O2"]

# ---------------------------------------------------------------- exercice 11 : lentilles
EX11 = {"w0": 3.0, "seuil": 0.01, "t12_neuf": 30.0, "t12_use": 45.0, "duree": 360.0}  # %, min

# ---------------------------------------------------------------- exercice 12 : chlorure de tertiobutyle
EX12 = {"sinf": 1.62, "k": 2.30e-3, "t": list(range(100, 1300, 100))}  # mS/cm, s-1, s
# petites fluctuations de mesure (déterministes) pour un relevé réaliste
_BRUIT = [0.004, -0.003, 0.002, -0.004, 0.003, 0.001, -0.002, 0.003, -0.001, 0.002, -0.002, 0.001]
EX12["s"] = [round(EX12["sinf"] * (1 - math.exp(-EX12["k"] * t)) + b, 3) for t, b in zip(EX12["t"], _BRUIT)]
EX12["t12"] = LN2 / EX12["k"]
EX12["t12_35"] = 100.0


if __name__ == "__main__":
    print("PY_COURS c =", PY_COURS["c"])
    print("EX5 A =", EX5["A"], "Af =", EX5["Af"], "I2f =", EX5["I2f"], "v0 =", EX5["v0"])
    print("EX7 VE =", EX7["VE"], "H2O2 =", [round(x, 4) for x in EX7["H2O2"]])
    print("EX8 C =", EX8["C"])
    print("EX9 c =", EX9["c"])
    V, C = vitesses_centrees(EX9["t"], EX9["c"])
    print("EX9 V =", [round(v, 3) for v in V])
    print("EX9 V/C =", [round(v / c, 4) for v, c in zip(V, C)])
    print("EX12 s =", EX12["s"], "t12 =", EX12["t12"])
    print("EX4 t12 =", EX4["t12"])
    print("EX10 c =", EX10["c"])
