# -*- coding: utf-8 -*-
"""Recalcule tous les nombres de la page « Électrochimie et corrosion :
exercices corrigés » et vérifie qu'ils sont écrits tels quels dans formulaire.md.

    python frontend/contenu/exercices-corriges-chimie-superieur/electrochimie-corrosion/verifier.py

Conventions de la page : 25 °C, (RT/F) ln 10 = 0,059 V, F = 96 485 C/mol,
1 an = 365,25 jours. Chaque contrôle compare la valeur calculée à la valeur
arrondie écrite dans la page (tolérance = demi-unité du dernier chiffre).
"""
import math
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")

ICI = pathlib.Path(__file__).resolve().parent
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8").replace(" ", " ")  # espaces insécables

F = 96485.0
K = 0.059
AN = 365.25 * 24 * 3600
log = math.log10

echecs = []
n = 0


def ok(nom, calcule, ecrit, tol=None, texte=None):
    """Vérifie calcule ≈ ecrit (tolérance : demi-unité du dernier chiffre de ecrit)
    et, si texte est donné, que ce texte figure dans la page."""
    global n
    n += 1
    if tol is None:
        s = repr(ecrit)
        dec = len(s.split(".")[1]) if "." in s and "e" not in s else 0
        tol = 0.5 * 10 ** (-dec) * 1.0001
    if abs(calcule - ecrit) > tol:
        echecs.append(f"{nom} : calculé {calcule!r}, écrit {ecrit!r}")
    if texte is not None and texte not in TEXTE:
        echecs.append(f"{nom} : texte « {texte} » absent de la page")


def rel(nom, calcule, ecrit, r=0.006, texte=None):
    """Comparaison relative (puissances de 10)."""
    global n
    n += 1
    if abs(calcule - ecrit) > r * abs(ecrit):
        echecs.append(f"{nom} : calculé {calcule:.4g}, écrit {ecrit:.4g}")
    if texte is not None and texte not in TEXTE:
        echecs.append(f"{nom} : texte « {texte} » absent de la page")


# ------------------------------------------------------------- Exercice 1 : Nernst
E_Ag = 0.80 + K * log(1.0e-2)
ok("1a E(Ag)", E_Ag, 0.682, texte="0{,}682")
E_Fe = 0.77 + K * log(0.050 / 0.010)
ok("1b E(Fe3+/Fe2+)", E_Fe, 0.811, texte="0{,}811")
E_Mn = 1.51 + K / 5 * log((10 ** -2.0) ** 8)          # [MnO4-] = [Mn2+]
ok("1c pente MnO4-", 8 * K / 5, 0.094, tol=0.0005, texte="0{,}094")
ok("1c E(MnO4-) pH 2", E_Mn, 1.32, texte="1{,}32")
E_Mn_pH5 = 1.51 - 8 * K / 5 * 5
ok("1c E(MnO4-) pH 5", E_Mn_pH5, 1.04, texte="1{,}04")
E_ECS = 0.244
E_fer_ESH = -0.680 + E_ECS
ok("1d fer / ESH", E_fer_ESH, -0.436, texte="-0{,}436")

# ------------------------------------------------------------- Exercice 2 : pile cuivre-argent
E_Cu = 0.34 + K / 2 * log(0.10)
E_Ag2 = 0.80 + K * log(0.050)
ok("2.1 E(Cu)", E_Cu, 0.311, texte="0{,}311")
ok("2.1 E(Ag)", E_Ag2, 0.723, texte="0{,}723")
fem = E_Ag2 - E_Cu
ok("2.2 fem", fem, 0.41, texte="0{,}41")
dG = -2 * F * (0.80 - 0.34) / 1000
ok("2.4 ΔrG°", dG, -88.8, texte="-88{,}8")
logK = 2 * (0.80 - 0.34) / K
ok("2.4 log K", logK, 15.6, texte="15{,}6")
Kc = 10 ** logK
rel("2.4 K", Kc, 3.9e15, r=0.02, texte="3{,}9 \\times 10^{15}")
V = 0.050
nAg0 = 0.050 * V
nCu0 = 0.10 * V
xmax = nAg0 / 2
ok("2.5 xmax", xmax * 1e3, 1.25, texte="1{,}25")
cCu_f = (nCu0 + xmax) / V
ok("2.5 [Cu2+] final", cCu_f, 0.125, texte="0{,}125")
cAg_f = math.sqrt(cCu_f / Kc)
rel("2.5 [Ag+] final", cAg_f, 5.7e-9, r=0.02, texte="5{,}7 \\times 10^{-9}")
Q = nAg0 * F
ok("2.6 Q", Q, 241, texte="241")
t = Q / 2.0e-3
ok("2.6 t (s)", t, 1.21e5, tol=0.005e5)
ok("2.6 t (h)", t / 3600, 33.5, texte="33{,}5")

# ------------------------------------------------------------- Exercice 3 : prévision
logK31 = 2 * (0.34 - (-0.44)) / K
ok("3.1 log K", logK31, 26.4, texte="26{,}4")
rel("3.1 K", 10 ** logK31, 2.7e26, r=0.03, texte="10^{26}")
logK33 = 2 * (0.77 - 0.34) / K
ok("3.3 log K", logK33, 14.6, texte="14{,}6")
rel("3.3 K", 10 ** logK33, 3.8e14, r=0.02, texte="3{,}8 \\times 10^{14}")
logK34 = 2 * (0.00 - (-0.13)) / K
ok("3.4 log K Pb", logK34, 4.4, texte="4{,}4")
# masse de cuivre gravée : 1,0 L de FeCl3 à 0,50 mol/L
nFe3 = 0.50 * 1.0
m_cu = nFe3 / 2 * 63.5
ok("3.5 m(Cu)", m_cu, 15.9, texte="15{,}9")
ep = m_cu / 8.96 / (0.035e-1 * 1.0)      # cm³ / (épaisseur 35 µm en cm) = surface en cm²
ok("3.5 surface (cm²)", ep, 506, tol=1, texte="506")

# ------------------------------------------------------------- Exercice 4 : diagramme E-pH du nickel
c = 1.0e-2
pKs = 15.2
pOH = (pKs + log(c)) / 2
pH_prec = 14 - pOH
ok("4.2 pH précipitation", pH_prec, 7.4, texte="7{,}4")
E1 = -0.25 + K / 2 * log(c)
ok("4.3 frontière Ni2+/Ni", E1, -0.309, texte="-0{,}309")
b = E1 + K * pH_prec
ok("4.4 ordonnée à l'origine", b, 0.128, texte="0{,}128")
E0_hyd = -0.25 + K / 2 * (-pKs) + K * 14
ok("4.4 E° Ni(OH)2/Ni", E0_hyd, 0.128)
pH_cross = -E1 / K
ok("4.6 pH croisement", pH_cross, 5.2, texte="5{,}2")
ok("4.5 O2 à pH 7", 1.23 - K * 7, 0.82, texte="0{,}82")

# ------------------------------------------------------------- Exercice 5 : acier galvanisé
M_Zn, rho_Zn = 65.4, 7.14
i5 = 0.25e-6                                   # A/cm²
dm_m2 = M_Zn * i5 * 1e4 * AN / (2 * F)        # g/m²/an
ok("5.2 perte de masse", dm_m2, 26.7, texte="26{,}7")
v5_um = M_Zn * i5 / (2 * F * rho_Zn) * AN * 1e4
ok("5.3 vitesse (µm/an)", v5_um, 3.7, texte="3{,}7")
ok("5.3 contrôle", dm_m2 / (rho_Zn * 1e4) * 1e4, 3.7)   # g/m² / (g/cm³) → µm
duree = 85 / v5_um
ok("5.4 durée de vie", duree, 23, tol=0.5, texte="23 ans")

# ------------------------------------------------------------- Exercice 6 : Evans / Tafel
def croisement(i0c):
    # anodique : E = -0,50 + 0,060 (L + 6) ; cathodique : E = -0,059 - 0,120 (L - log i0c)
    L = (-0.059 + 0.120 * log(i0c) + 0.50 - 0.36) / (0.060 + 0.120)
    return 10 ** L, -0.50 + 0.060 * (L + 6)

E_eqFe = -0.44 + K / 2 * log(1.0e-2)
ok("6.1 E eq Fe", E_eqFe, -0.50, texte="-0{,}50")
E_eqH = -K * 1
ok("6.1 E eq H", E_eqH, -0.059, texte="-0{,}059")
i_c, E_c = croisement(1e-7)
rel("6.2 icorr", i_c, 6.1e-5, r=0.01, texte="6{,}1 \\times 10^{-5}")
ok("6.2 Ecorr", E_c, -0.39, texte="-0{,}39")
M_Fe, rho_Fe = 55.8, 7.87
v6 = M_Fe * i_c / (2 * F * rho_Fe) * AN * 10     # mm/an
ok("6.3 vitesse (mm/an)", v6, 0.70, texte="0,70 mm")
i_c2, E_c2 = croisement(1e-8)
rel("6.4 icorr inhibiteur", i_c2, 1.3e-5, r=0.02, texte="1{,}3 \\times 10^{-5}")
ok("6.4 Ecorr inhibiteur", E_c2, -0.43, texte="-0{,}43")
ok("6.4 rapport", i_c / i_c2, 4.6, texte="4{,}6")

# ------------------------------------------------------------- Exercice 7 : anodes sacrificielles
S, j = 40, 20e-3
I7 = S * j
ok("7.1 courant", I7, 0.80, texte="0{,}80")
t7 = 2 * AN
q7 = I7 * t7
rel("7.2 charge", q7, 5.05e7, r=0.003, texte="5{,}05 \\times 10^{7}")
m_zn_th = 65.4 * q7 / (2 * F)
ok("7.2 Zn théorique (kg)", m_zn_th / 1000, 17.1, texte="17{,}1")
ok("7.2 Zn réel (kg)", m_zn_th / 1000 / 0.90, 19.0, texte="19{,}0")
m_mg_th = 24.3 * q7 / (2 * F)
ok("7.3 Mg théorique (kg)", m_mg_th / 1000, 6.36, texte="6{,}36")
ok("7.3 Mg réel (kg)", m_mg_th / 1000 / 0.50, 12.7, texte="12{,}7")
ok("7.3 capacité Zn (A h/kg)", 2 * F / 65.4 / 3.6, 820, tol=1, texte="820")
ok("7.3 capacité Mg (A h/kg)", 2 * F / 24.3 / 3.6, 2206, tol=1)

# ------------------------------------------------------------- Exercice 8 : rapport des surfaces
iL = 10e-6           # A/cm²
Sa, Sc = 2.0, 400.0  # cm²
IA = iL * Sc
ok("8.1 courant cas A (mA)", IA * 1e3, 4.0, texte="4{,}0")
jA = IA / Sa
ok("8.1 densité anodique cas A (mA/cm²)", jA * 1e3, 2.0, texte="2{,}0")
vA = M_Fe * jA / (2 * F * rho_Fe) * AN * 10
ok("8.1 vitesse cas A (mm/an)", vA, 23, tol=0.5, texte="23")
IB = iL * Sa
jB = IB / Sc
ok("8.2 courant cas B (µA)", IB * 1e6, 20, texte="20")
ok("8.2 densité cas B (µA/cm²)", jB * 1e6, 0.05, texte="0{,}05")
vB = M_Fe * jB / (2 * F * rho_Fe) * AN * 1e4      # µm/an
ok("8.2 vitesse cas B (µm/an)", vB, 0.6, texte="0{,}6")
ok("8.3 rapport", vA / (vB / 1000), 40000, tol=1, texte="40\\,000")
ok("8.3 rapport des surfaces au carré", (Sc / Sa) ** 2, 40000, tol=0)
ok("1 µA/cm² de fer (µm/an)", M_Fe * 1e-6 / (2 * F * rho_Fe) * AN * 1e4, 12, tol=0.5, texte="environ 12 µm par an")

# ------------------------------------------------------------- formules rappelées
ok("RT ln10 / F", 8.314 * 298.15 * math.log(10) / F, 0.059, tol=0.0005, texte="0{,}059")
ok("Tafel b (alpha 0,5, n 1)", 8.314 * 298.15 * math.log(10) / (0.5 * F), 0.118, tol=0.002, texte="0{,}12")

# ------------------------------------------------------------- rubrique et adresse (11/12/2026, puis 14/12/2026 :
# rubrique « exercices corrigés de chimie du supérieur », section = thème ; les deux anciennes adresses renvoient ici)
import json  # noqa: E402
INFO = json.loads(TEXTE.split("\n---\n")[0].removeprefix("---\n"))
for nom_, vrai_ in (
    ("rubrique", ICI.parent.name == "exercices-corriges-chimie-superieur"),
    ("adresse", INFO["slug"] == ICI.name == "electrochimie-corrosion"),
    ("thème et niveau", INFO.get("section") == "electrochimie" and INFO["niveaux"] == ["Supérieur"]),
    ("thème et titre court", INFO["theme"] == "Électrochimie et corrosion" and INFO["titreCourt"] == "Électrochimie et corrosion"),
    ("anciennes adresses à rediriger", INFO.get("anciennesAdresses") == [
        "/ressources-gratuites/physique-chimie/electrochimie-corrosion-exercices-corriges/",
        "/ressources-gratuites/exercices-corriges-physique-chimie/electrochimie-corrosion/"]),
):
    n += 1
    if not vrai_:
        echecs.append(f"en-tête : {nom_}")

print(f"{n} contrôles")
if echecs:
    print("ÉCHECS :")
    for e in echecs:
        print(" -", e)
    sys.exit(1)
print("Tout est juste.")
