# -*- coding: utf-8 -*-
"""Vérification (sympy) de tous les calculs de la notion 433 « Méthodes physiques d'analyse ».

    python verif_433.py

Chaque contrôle compare la valeur écrite dans le cours, la fiche ou un corrigé
(arrondie, avec le nombre de chiffres significatifs annoncé) à la valeur exacte
calculée par sympy. Les programmes Python des exercices sont exécutés à la fin.
"""
import math
import subprocess
import sys
import textwrap

import sympy as sp

R = sp.Rational
N_OK = 0
ECHECS = []


def cs(x, n):
    """Arrondi de x à n chiffres significatifs (float)."""
    x = float(x)
    if x == 0:
        return 0.0
    return round(x, -int(math.floor(math.log10(abs(x)))) + (n - 1))


def ok(nom, calcule, ecrit, n=None, tol=None):
    """Contrôle : ecrit == arrondi de calcule à n chiffres significatifs (ou |écart| <= tol)."""
    global N_OK
    c = float(calcule)
    if n is not None:
        bon = abs(cs(c, n) - float(ecrit)) <= 1e-12 * max(1, abs(float(ecrit)))
    else:
        bon = abs(c - float(ecrit)) <= (tol if tol is not None else 1e-9)
    if bon:
        N_OK += 1
    else:
        ECHECS.append(f"{nom} : calculé {c!r}, écrit {ecrit!r}")


def vrai(nom, condition):
    global N_OK
    if condition:
        N_OK += 1
    else:
        ECHECS.append(f"{nom} : condition fausse")


def pente_origine(xs, ys):
    """Modèle linéaire y = k x par les moindres carrés (droite passant par l'origine)."""
    xs = [sp.nsimplify(x) for x in xs]
    ys = [sp.nsimplify(y) for y in ys]
    return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)


def affine(xs, ys):
    xs = [sp.nsimplify(x) for x in xs]
    ys = [sp.nsimplify(y) for y in ys]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return a, my - a * mx


def ecart_max_relatif(xs, ys, k):
    return max(abs(float(y) - float(k) * float(x)) / (float(k) * float(x)) for x, y in zip(xs, ys))


Rgp = R(8314, 1000)          # J/(mol.K)
lam = {"H3O+": R(350, 10), "HO-": R(199, 10), "Na+": R(501, 100), "K+": R(735, 100),
       "Ca2+": R(119, 10), "Mg2+": R(106, 10), "Cl-": R(763, 100), "NO3-": R(714, 100),
       "HCO3-": R(445, 100), "SO42-": R(160, 10), "CH3COO-": R(409, 100), "NH4+": R(735, 100)}  # mS.m2/mol

# =========================================================== COURS
# Absorbance : A = log(I0/I) ; transmission
ok("cours A=1 -> I/I0 = 10 %", 10 ** -1, 0.10)
ok("cours A=2 -> 1 %", 10 ** -2, 0.01)
# Exemple Beer-Lambert permanganate : eps = 2,4e3, l = 1,00 cm, c = 2,0e-4 mol/L
ok("cours A permanganate", R(24, 10) * 10 ** 3 * 1 * R(2, 10) * R(1, 1000), 0.48, 2)
# Droite d'étalonnage du cours (permanganate, c en mmol/L)
cA = [R(5, 100), R(1, 10), R(2, 10), R(3, 10), R(4, 10)]
AA = [R(121, 1000), R(238, 1000), R(482, 1000), R(718, 1000), R(962, 1000)]
kA = pente_origine(cA, AA)
ok("cours k permanganate", kA, 2.40, 3)
vrai("cours points alignés à 2 % près", ecart_max_relatif(cA, AA, kA) < 0.02)
ok("cours c inconnue", R(600, 1000) / kA, 0.250, 3)
ok("cours eps = k/l (L/mol/cm)", kA * 1000, 2.40e3, 3)
# Python du cours : sortie affichée
ok("cours python k (round 3)", round(float(kA), 3), 2.401, tol=1e-12)
ok("cours python c (round 3)", round(0.600 / round(float(kA), 3), 3), 0.25, tol=1e-12)

# Conductivité NaCl, exemple du cours : c = 1,50 mmol/L
ok("cours sigma NaCl mS/m", (lam["Na+"] + lam["Cl-"]) * R(150, 100), 19.0, 3)
ok("cours sigma NaCl mS/cm", (lam["Na+"] + lam["Cl-"]) * R(150, 100) / 100, 0.190, 3)
# Conductance d'une cellule S = 1,0 cm2, L = 1,0 cm : G = sigma * S / L
sig = (lam["Na+"] + lam["Cl-"]) * R(150, 100) / 1000          # S/m
ok("cours G (mS)", sig * R(1, 10000) / R(1, 100) * 1000, 0.190, 3)
# Étalonnage conductimétrique du cours (KCl)
cK = [2, 4, 6, 8, 10]
sK = [R(30, 100), R(59, 100), R(89, 100), R(118, 100), R(147, 100)]
kK = pente_origine(cK, sK)
ok("cours k KCl", kK, 0.147, 3)
vrai("cours KCl alignés à 2 %", ecart_max_relatif(cK, sK, kK) < 0.02)
ok("cours c KCl inconnue", R(75, 100) / kK, 5.1, 2)
ok("cours Kohlrausch KCl théorique", (lam["K+"] + lam["Cl-"]) / 100, 0.1498, 4)

# Gaz parfait : volume molaire 20 °C, 1,013e5 Pa
ok("cours Vm 20 °C", Rgp * R(29315, 100) / 101300 * 1000, 24.1, 3)
# Exemple du cours : V = 0,500 L, 20 °C, p = 1,20e5 Pa
ok("cours n gaz", R(120000) * R(5, 10000) / (Rgp * R(29315, 100)), 2.46e-2, 3)
# Nombre d'onde : lambda = 3,0 µm -> sigma = 1/lambda = 3 333 cm-1
ok("cours sigma IR", 1 / (R(3, 1) * R(1, 10000)), 3333, 4)

# =========================================================== EXERCICE 1 (Beer-Lambert, Cu2+)
eps1, l1 = 12, R(100, 100)
ok("ex1 A", eps1 * l1 * R(50, 1000), 0.60, 2)
ok("ex1 I/I0", 10 ** -0.60, 0.25, 2)
ok("ex1 c", R(42, 100) / (eps1 * l1), 3.5e-2, 2)
ok("ex1 A cuve 2 cm", eps1 * 2 * R(50, 1000), 1.2, 2)
ok("ex1 c max (A=1,5)", R(15, 10) / 12, 0.125, 3)
ok("ex1 A=3,2 -> transmis %", 10 ** -3.2 * 100, 0.06, 1)
ok("ex1 dilution 5 : 10,0 mL -> 50,0 mL", R(500, 10) / R(100, 10), 5)

# =========================================================== EXERCICE 2 (Kohlrausch, conductance)
c2 = R(200, 100)  # mol/m3
s_nacl = (lam["Na+"] + lam["Cl-"]) * c2
ok("ex2 sigma NaCl mS/m", s_nacl, 25.3, 3)
ok("ex2 sigma NaCl mS/cm", s_nacl / 100, 0.253, 3)
s_kno3 = (lam["K+"] + lam["NO3-"]) * c2
ok("ex2 sigma KNO3 mS/m", s_kno3, 29.0, 3)
G2 = s_nacl / 1000 * R(1, 10000) / R(1, 100)   # S
ok("ex2 G (mS)", G2 * 1000, 0.253, 3)
ok("ex2 I (mA) sous 1,00 V", G2 * 1 * 1000, 0.253, 3)
ok("ex2 KNO3/NaCl", s_kno3 / s_nacl, 1.15, 3)

# =========================================================== EXERCICE 3 (couleur, colorant)
# lambda_max = 482 nm : bleu-cyan absorbé, perçu orangé -> E110 (jaune orangé S)
vrai("ex3 482 nm entre bleu (430-490)", 430 <= 482 <= 490)

# =========================================================== EXERCICE 4 (E133)
c4 = [R(1), R(2), R(4), R(6), R(8)]
A4 = [R(13, 100), R(26, 100), R(52, 100), R(79, 100), R(104, 100)]
k4 = pente_origine(c4, A4)
ok("ex4 k", k4, 0.130, 3)
vrai("ex4 points alignés à 2 %", ecart_max_relatif(c4, A4, k4) < 0.02)
ok("ex4 eps", k4 * 10 ** 6, 1.3e5, 2)
cdil4 = R(62, 100) / k4
ok("ex4 c diluée", cdil4, 4.8, 2)
c_boisson = 2 * cdil4
ok("ex4 c boisson", c_boisson, 9.5, 2)
cm4 = c_boisson * R(1, 10 ** 6) * R(7928, 10)  # g/L
ok("ex4 cm (mg/L)", cm4 * 1000, 7.5, 2)
ok("ex4 DJA mg", 6 * 60, 360)
ok("ex4 volume DJA (L)", 360 / (cm4 * 1000), 48, 2)
# dilution des étalons : solution mère 20,0 µmol/L ; fille 4,0 µmol/L, 50,0 mL
ok("ex4 V mère (mL)", R(40, 10) * R(500, 10) / R(200, 10), 10.0, 3)
ok("ex4 facteur dilution", R(200, 10) / R(40, 10), 5)

# =========================================================== EXERCICE 5 (conductance, sérum)
U5 = R(150, 100)
c5 = [2, 4, 6, 8, 10]
I5 = [R(369, 1000), R(732, 1000), R(109, 100), R(144, 100), R(179, 100)]   # mA
G5 = [i / U5 for i in I5]                                                  # mS
for g, e in zip(G5, [0.246, 0.488, 0.727, 0.960, 1.19]):
    ok(f"ex5 G = I/U ({e})", g, e, 3)
k5 = pente_origine(c5, G5)
ok("ex5 k", k5, 0.120, 3)
vrai("ex5 alignés à 3 %", ecart_max_relatif(c5, G5, k5) < 0.03)
Gs = R(1404, 1000) / U5
ok("ex5 G sérum dilué", Gs, 0.936, 3)
cdil5 = Gs / k5
ok("ex5 c diluée", cdil5, 7.79, 3)
csérum = 20 * cdil5
ok("ex5 c sérum mmol/L", csérum, 156, 3)
cm5 = csérum / 1000 * R(5844, 100)
ok("ex5 cm sérum g/L", cm5, 9.11, 3)
ok("ex5 c non arrondie écrite 0,155 9", csérum / 1000, 0.1559, 4)
ok("ex5 0,155 9 x 58,44", R(1559, 10000) * R(5844, 100), 9.11, 3)
ok("ex5 k arrondi -> c diluée lecture", R(936, 1000) / R(120, 1000), 7.8, 2)
ok("ex5 k affiché 0,120 1", k5, 0.1201, 4)
ok("ex5 0,936 / 0,120 1", R(936, 1000) / R(1201, 10000), 7.79, 3)
ok("ex8 A tartrazine à 500 nm (très faible)", 0.495 * math.exp(-((500 - 427) / 45) ** 2), 0.04, 1)
ok("ex5 G 1,19 (1,79/1,50)", R(179, 100) / U5, 1.19, 3)
ok("ex5 cm 2 CS", cm5, 9.1, 2)
z5 = abs(cs(cm5, 2) - 9.0) / 0.2
ok("ex5 z", z5, 0.5, 1)
vrai("ex5 compatible (z <= 2)", z5 <= 2)
ok("ex5 c attendue sérum", R(90, 10) / R(5844, 100) * 1000, 154, 3)
ok("ex5 facteur dilution", R(1000, 10) / R(50, 10), 20)

# =========================================================== EXERCICE 7 (comprimé effervescent)
T7 = R(29315, 100)
dp = (1352 - 1015) * 100
ok("ex7 dp Pa", dp, 3.37e4, 3)
n7 = dp * R(110, 100) / 1000 / (Rgp * T7)
ok("ex7 n CO2", n7, 1.52e-2, 3)
m7 = n7 * R(840, 10)
ok("ex7 m NaHCO3", m7, 1.28, 3)
ok("ex7 écart relatif %", (R(130, 100) - cs(m7, 3)) / R(130, 100) * 100, 1.5, 2)
ok("ex7 p max bar", R(1352, 1000), 1.352, 4)

# =========================================================== EXERCICE 8 (sirop de menthe)
epsB638, epsB427, epsJ427 = R(106, 1) * 1000, R(30, 10) * 1000, R(270, 10) * 1000
cB = R(53, 100) / epsB638
ok("ex8 cB", cB, 5.0e-6, 2)
cJ = (R(51, 100) - epsB427 * cB) / epsJ427
ok("ex8 cJ", cJ, 1.8e-5, 2)
ok("ex8 cJ 3 CS (calcul intermédiaire)", cJ, 1.83e-5, 3)
ok("ex8 A bleu à 427", epsB427 * cB, 0.015, 2)
cJfaux = R(51, 100) / epsJ427
ok("ex8 cJ faux", cJfaux, 1.89e-5, 3)
ok("ex8 erreur relative %", (cJfaux - cJ) / cJ * 100, 3, 1)
ok("ex8 cB sirop", 10 * cB, 5.0e-5, 2)
ok("ex8 cJ sirop", 10 * cJ, 1.8e-4, 2)
ok("ex8 part bleu à 427 %", epsB427 * cB / R(51, 100) * 100, 2.9, 2)

# =========================================================== EXERCICE 9 (eau minérale)
eau = {"Ca2+": (80, R(4008, 100), 2), "Mg2+": (26, R(2431, 100), 2), "Na+": (R(65, 10), R(2299, 100), 1),
       "HCO3-": (360, R(6102, 100), 1), "SO42-": (14, R(9606, 100), 2), "Cl-": (10, R(3545, 100), 1)}
attendu = {"Ca2+": 2.00, "Mg2+": 1.07, "Na+": 0.283, "HCO3-": 5.90, "SO42-": 0.146, "Cl-": 0.282}
conc = {}
for ion, (cm, M, z) in eau.items():
    conc[ion] = sp.nsimplify(cm) / M          # mmol/L
    ok(f"ex9 c({ion})", conc[ion], attendu[ion], 3)
plus = 2 * conc["Ca2+"] + 2 * conc["Mg2+"] + conc["Na+"]
moins = conc["HCO3-"] + 2 * conc["SO42-"] + conc["Cl-"]
ok("ex9 charges +", plus, 6.41, 3)
ok("ex9 charges -", moins, 6.47, 3)
ok("ex9 écart électroneutralité %", abs(moins - plus) / moins * 100, 0.9, 1)
contrib = {ion: lam[ion] * conc[ion] for ion in conc}
att_contrib = {"Ca2+": 23.8, "Mg2+": 11.3, "Na+": 1.42, "HCO3-": 26.3, "SO42-": 2.33, "Cl-": 2.15}
for ion in contrib:
    ok(f"ex9 contribution {ion}", contrib[ion], att_contrib[ion], 3)
s9 = sum(contrib.values())
ok("ex9 sigma mS/m", s9, 67.2, 3)
ok("ex9 sigma mS/cm", s9 / 100, 0.672, 3)
ok("ex9 rapport mesuré/calculé %", R(58, 100) / (s9 / 100) * 100, 86, 2)
ok("ex9 part HCO3- %", contrib["HCO3-"] / s9 * 100, 39, 2)
ok("ex9 part Ca2+ %", contrib["Ca2+"] / s9 * 100, 35, 2)
# Calculs du corrigé, faits avec les concentrations arrondies à 3 chiffres significatifs (comme l'élève)
cr = {ion: sp.nsimplify(v) for ion, v in attendu.items()}
ok("ex9 charges + (arrondies)", 2 * cr["Ca2+"] + 2 * cr["Mg2+"] + cr["Na+"], 6.42, 3)
ok("ex9 charges - (arrondies)", cr["HCO3-"] + 2 * cr["SO42-"] + cr["Cl-"], 6.47, 3)
vrai("ex9 écart < 1 %", abs(6.474 - 6.423) / 6.474 < 0.01)
contrib_r = {ion: lam[ion] * cr[ion] for ion in cr}
for ion, e in {"Ca2+": 23.8, "Mg2+": 11.3, "Na+": 1.42, "HCO3-": 26.3, "SO42-": 2.34, "Cl-": 2.15}.items():
    ok(f"ex9 contribution arrondie {ion}", contrib_r[ion], e, 3)
s_r = 23.8 + 11.3 + 1.42 + 26.3 + 2.34 + 2.15
ok("ex9 somme des contributions écrites (mS/m)", s_r, 67, 2)
ok("ex9 sigma non arrondie 0,673", s_r / 100, 0.673, 3)
ok("ex9 sigma 0,67 mS/cm", s_r / 100, 0.67, 2)
ok("ex9 rapport 0,58/0,673", 0.58 / 0.673, 0.86, 2)
ok("ex9 part HCO3 (écrite)", 26.3 / s_r * 100, 39, 2)
ok("ex9 part Ca (écrite)", 23.8 / s_r * 100, 35, 2)
ok("ex9 total ionique ~10 mmol/L", sum(attendu.values()), 10, 1)

# =========================================================== EXERCICE 10 (eau de mer, Python)
c10 = [2, 4, 6, 8, 10]
s10 = [R(246, 1000), R(488, 1000), R(727, 1000), R(962, 1000), R(1195, 1000)]
a10, b10 = affine(c10, s10)
ok("ex10 a", a10, 0.1186, 4)
ok("ex10 b", b10, 0.012, 2)
cd10 = (R(712, 1000) - b10) / a10
ok("ex10 c diluée", cd10, 5.90, 3)
c_mer = 100 * cd10 / 1000        # mol/L
ok("ex10 c mer mol/L", c_mer, 0.590, 3)
ok("ex10 salinité g/L", c_mer * R(5844, 100), 34.5, 3)
s_mer = (lam["Na+"] + lam["Cl-"]) * (c_mer * 1000)   # mS/m
ok("ex10 sigma mer mS/m", s_mer, 7.46e3, 3)
ok("ex10 sigma mer mS/cm", s_mer / 100, 74.6, 3)
ok("ex10 35 g/kg -> g/L", 35 * R(1025, 1000), 35.9, 3)
ok("ex10 écart relatif %", (35.875 - 34.5) / 35.875 * 100, 3.8, 2)
k10 = pente_origine(c10, s10)
ok("ex10 c avec modèle linéaire", R(712, 1000) / k10, 5.92, 3)

# =========================================================== EXERCICE 11 (antiseptique)
c11 = [20, 40, 60, 80, 100]
A11 = [R(49, 1000), R(95, 1000), R(145, 1000), R(191, 1000), R(241, 1000)]
k11 = pente_origine(c11, A11)
ok("ex11 k", k11, 2.40e-3, 3)
vrai("ex11 alignés à 4 %", ecart_max_relatif(c11, A11, k11) < 0.04)
mes = [R(148, 1000), R(152, 1000), R(150, 1000), R(149, 1000), R(151, 1000)]
moy = sum(mes) / 5
ok("ex11 moyenne", moy, 0.150, 3)
s_ech = sp.sqrt(sum((x - moy) ** 2 for x in mes) / 4)
ok("ex11 écart-type", s_ech, 0.0016, 2)
uA = s_ech / sp.sqrt(5)
ok("ex11 u(A)", uA, 0.0007, 1)
k11r = R(240, 100) / 1000                      # pente arrondie écrite dans le corrigé
c_anti = moy / k11r
ok("ex11 c µmol/L", c_anti, 62.5, 3)
ok("ex11 c avec pente non arrondie (lecture graphique)", moy / k11, 62.4, 3)
M_kmno4 = R(3910, 100) + R(5494, 100) + 4 * R(1600, 100)
ok("ex11 M KMnO4", M_kmno4, 158.04, 5)
m100g = c_anti * R(1, 10 ** 6) * R(1, 10) * M_kmno4   # g dans 100 mL
ok("ex11 m (g/100 mL)", m100g, 9.88e-4, 3)
m100 = m100g * 1000
ok("ex11 m (mg/100 mL)", m100, 0.988, 3)
ok("ex11 écart relatif %", abs(cs(m100, 3) - 1) / 1 * 100, 1.2, 2)
ok("ex11 u relative %", uA / moy * 100, 0.5, 1)
um = m100 * uA / moy
ok("ex11 u(m) mg", um, 0.005, 1)
ok("ex11 m - 2u", 0.988 - 2 * 0.005, 0.978, 3)
ok("ex11 m + 2u", 0.988 + 2 * 0.005, 0.998, 3)
vrai("ex11 conforme : 0,95 <= m <= 1,05", 0.95 <= float(m100) <= 1.05)
ok("ex11 somme des 5 mesures", sum(mes), 0.750, 3)

# =========================================================== EXERCICE 12 (arôme de banane, IR)
# formules brutes : acide éthanoïque C2H4O2 ; 3-méthylbutan-1-ol C5H12O ; ester C7H14O2 ; eau H2O
vrai("ex12 conservation C", 2 + 5 == 7)
vrai("ex12 conservation H", 4 + 12 == 14 + 2)
vrai("ex12 conservation O", 2 + 1 == 2 + 1)
ok("ex12 sigma -> lambda (1740 cm-1 -> µm)", 1 / 1740 * 1e4, 5.75, 3)

# =========================================================== calculs refaits avec les valeurs arrondies écrites
ok("cours c KCl avec k = 0,147", R(75, 100) / R(147, 1000), 5.1, 2)
ok("cours c permanganate avec k = 2,40", R(600, 1000) / R(240, 100), 0.250, 3)
ok("ex4 c diluée avec k = 0,130", R(62, 100) / R(130, 1000), 4.8, 2)
ok("ex4 c boisson avec k = 0,130", 2 * R(62, 100) / R(130, 1000), 9.5, 2)
ok("ex4 cm avec 9,5 µmol/L (mg/L)", R(95, 10) * R(7928, 10) / 1000, 7.5, 2)
ok("ex4 eps avec k = 0,130", R(130, 1000) * 10 ** 6, 1.3e5, 2)
ok("ex8 cJ sirop (10 x 1,83e-5)", 10 * R(183, 100) * R(1, 10 ** 5), 1.8e-4, 2)
ok("ex8 erreur relative avec 1,89 et 1,83", (R(189, 100) - R(183, 100)) / R(183, 100) * 100, 3, 1)
ok("ex10 b / sigma_dil %", R(12, 1000) / R(712, 1000) * 100, 1.7, 2)
ok("ex10 rapport 74,6 / 1,195", R(746, 10) / R(1195, 1000), 60, 1)
ok("ex10 salinité avec 0,590", R(590, 1000) * R(5844, 100), 34.5, 3)
ok("ex10 écart (35,9 - 34,5)/35,9", (R(359, 10) - R(345, 10)) / R(359, 10) * 100, 4, 1)
ok("ex7 m avec 1,52e-2", R(152, 100) / 100 * 84, 1.28, 3)
ok("ex7 hPa x L : facteur", R(1, 100) * 1000, 10)

# =========================================================== PROGRAMMES PYTHON (exécutés)
# Copies exactes des programmes du cours et de l'exercice 10 (ligne manquante complétée)
COURS_PY = textwrap.dedent("""
    import numpy as np

    # gamme : c en mmol/L, absorbances A
    c = np.array([0.050, 0.10, 0.20,
                  0.30, 0.40])
    A = np.array([0.121, 0.238, 0.482,
                  0.718, 0.962])

    # modèle A = k × c (passe par 0)
    k = np.sum(c * A) / np.sum(c ** 2)
    print(round(k, 3))

    A_inc = 0.600   # solution inconnue
    print(round(A_inc / k, 3))
""")
EX10_PY = textwrap.dedent("""
    import numpy as np

    # gamme : c en mmol/L, s en mS/cm
    c = np.array([2.0, 4.0, 6.0,
                  8.0, 10.0])
    s = np.array([0.246, 0.488, 0.727,
                  0.962, 1.195])

    # modèle affine s = a × c + b
    a, b = np.polyfit(c, s, 1)
    print(round(a, 4), round(b, 3))

    s_dil = 0.712   # eau de mer diluée
    c_dil = (s_dil - b) / a
    print(round(c_dil, 2))
""")


def bloc_code(fichier, debut):
    """Premier bloc python du fichier qui contient `debut` (pour comparer au programme vérifié)."""
    import re
    from pathlib import Path
    t = (Path(__file__).parent / fichier).read_text(encoding="utf-8")
    for b in re.findall(r"```python\n(.*?)```", t, flags=re.S):
        if debut in b:
            return b
    return ""


vrai("programme du cours identique au fichier", bloc_code("cours_434.txt", "A_inc").strip() == COURS_PY.strip())
vrai("programme de l'exercice 10 identique au fichier (hors ligne à compléter)",
     bloc_code("exercices.txt", "c_dil = ...").strip() == EX10_PY.replace("c_dil = (s_dil - b) / a", "c_dil = ...").strip())


def executer(nom, code, attendu):
    global N_OK
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    sortie = r.stdout.strip().splitlines()
    if r.returncode == 0 and sortie == attendu:
        N_OK += 1
    else:
        ECHECS.append(f"{nom} : sortie {sortie!r} (attendu {attendu!r}) {r.stderr[-200:]}")


# k exact = 2,401… : round(k, 3) affiche 2.401 ; 0.600/k = 0.2499 -> 0.25
executer("python du cours", COURS_PY, ["2.401", "0.25"])
executer("python exercice 10", EX10_PY, ["0.1186 0.012", "5.9"])


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_434.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

_ok(all(s in FMR.FIGURES["en4_gamme"] for s in ("{1,0}", "{2,0}", "{4,0}", "{6,0}", "{8,0}", "boisson")), "énoncé ex. 4 : cinq étalons et la boisson")
_ok("(240:1.25) -- (60:1.25)" in FMR.FIGURES["ex3_cercle_cor"], "corrigé ex. 3 : bleu-cyan (240°) et orangé opposé (60°)")
for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_434.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"{N_OK} contrôles justes, {len(ECHECS)} erreur(s)")
for e in ECHECS:
    print("  ✗", e)
print("TOUT EST JUSTE" if not ECHECS else "À CORRIGER")
sys.exit(1 if ECHECS else 0)
