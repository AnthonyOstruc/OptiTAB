# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de mécanique des fluides : statique et Bernoulli ».

    python -X utf8 contenu/exercices-corriges-physique-superieur/mecanique-des-fluides-statique-et-bernoulli/verifier.py

1. Registre : chaque formule chiffrée de la page est recalculée ici à partir
   des seules données de l'énoncé ; les intégrales, les équations
   différentielles et les éliminations sont vérifiées avec sympy, la vidange
   et l'atmosphère par une intégration numérique indépendante (Runge-Kutta).
2. Les figures : courbes comparées point par point aux lois recalculées,
   dessins à l'échelle (profondeur, réservoir, tube de Venturi, mercure),
   forces partant de leur point d'application, avec la bonne direction et la
   bonne longueur ; aucune réponse dans les figures des énoncés.
3. Les textes des images donnent les bonnes valeurs, sans donner les réponses
   dans les énoncés ; forme, référencement et FAQ (module commun).
"""
import re
import sys
from math import exp, log, pi, sqrt
from pathlib import Path

import sympy as sp
from scipy.integrate import solve_ivp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "scripts" / "ressources"))
sys.path.insert(0, str(ICI / "figures"))
from verif_exercices_superieur import VRAI, Page, approx  # noqa: E402
import figures as FIG  # noqa: E402

P = Page(ICI, matiere="physique")
ok = P.ok

# ---------------------------------------------------------------- données de l'énoncé, recalculées ici
G, RHO, P0 = 9.81, 1.0e3, 1.013e5
H1, L1 = 20.0, 50.0                                   # exercice 1
PFOND = P0 + RHO * G * H1
F1 = RHO * G * L1 * H1 ** 2 / 2
ZC = H1 / 3
M, T, R = 29e-3, 288.0, 8.314                         # exercice 2
MHE, V = 4.0e-3, 10.0
HE = R * T / (M * G)
ZEV = 8849.0
PEV = P0 * exp(-ZEV / HE)
RHOA, RHOHE = P0 * M / (R * T), P0 * MHE / (R * T)
PI2, PHE = RHOA * V * G, RHOHE * V * G
MMAX = (RHOA - RHOHE) * V
D3, DT3, H3 = 1.0, 1.0e-2, 2.0                        # exercice 3
S3, ST3 = pi * D3 ** 2 / 4, pi * DT3 ** 2 / 4
V0 = sqrt(2 * G * H3)
Q0 = ST3 * V0
T3 = S3 / ST3 * sqrt(2 * H3 / G)
TM3 = T3 * (1 - 1 / sqrt(2))
D1, D2, DH, RHG, P1, PSAT = 0.10, 0.050, 0.10, 13.6e3, 2.0e5, 2.3e3     # exercice 4
S1, S2 = pi * D1 ** 2 / 4, pi * D2 ** 2 / 4
DP = (RHG - RHO) * G * DH
V1 = sqrt(2 * DP / (15 * RHO))
V2 = 4 * V1
QV = S1 * V1
V1MAX = sqrt(2 * (P1 - PSAT) / (15 * RHO))
QMAX = S1 * V1MAX

# ---------------------------------------------------------------- calcul formel (sympy)
z, t, dz = sp.symbols("z t dz", real=True)
H, rho, g, L, p0, S, s, Mm, Tt, Rr, h1, dh, rhg, v1, v2, D1s, D2s = sp.symbols(
    "H rho g L P_0 S s M T R h_1 Delta_h rho_Hg v_1 v_2 D_1 D_2", positive=True)
pz = p0 + rho * g * (H - z)
STATIQUE = sp.simplify(sp.diff(pz, z) + rho * g) == 0 and sp.simplify(pz.subs(z, H) - p0) == 0
FORCE = sp.simplify(sp.integrate(rho * g * L * (H - z), (z, 0, H)) - rho * g * L * H ** 2 / 2) == 0 \
    and sp.simplify(sp.diff(H * z - z ** 2 / 2, z) - (H - z)) == 0
MOMENT = sp.simplify(sp.integrate(z * rho * g * L * (H - z), (z, 0, H)) - rho * g * L * H ** 3 / 6) == 0 \
    and sp.simplify(sp.diff(H * z ** 2 / 2 - z ** 3 / 3, z) - z * (H - z)) == 0
CENTRE = sp.simplify((rho * g * L * H ** 3 / 6) / (rho * g * L * H ** 2 / 2) - H / 3) == 0
Pf = sp.Function("P")
# bilan de la tranche divisé par S dz, avec P(z + dz) = P(z) + P'(z) dz au premier ordre
TRANCHE = sp.simplify((((Pf(z) - Pf(z + dz).series(dz, 0, 2).removeO()) * S - rho * S * dz * g) / (S * dz)).doit() - (-sp.diff(Pf(z), z) - rho * g)) == 0 \
    and sp.simplify(((Pf(z) - Pf(z + dz).series(dz, 0, 2).removeO()) - rho * g * dz) / dz - (-sp.diff(Pf(z), z) - rho * g)).doit() == 0
Hech = Rr * Tt / (Mm * g)
pexp = p0 * sp.exp(-z / Hech)
EXPO = sp.simplify(sp.diff(pexp, z) + p0 * sp.exp(-z / Hech) * Mm * g / (Rr * Tt)) == 0 and pexp.subs(z, 0) == p0 \
    and sp.simplify(-Mm * g / (Rr * Tt) * Pf(z) + Pf(z) / Hech) == 0
LINEAIRE = sp.simplify(p0 * (1 - z / Hech) - (p0 - p0 * Mm / (Rr * Tt) * g * z)) == 0
DEMI = sp.simplify(sp.solve(sp.Eq(sp.exp(-z / H), sp.Rational(1, 2)), z)[0] - H * sp.log(2)) == 0
k = s / S * sp.sqrt(g / 2)
hs = (sp.sqrt(H) - k * t) ** 2
VIDANGE = sp.simplify(S * sp.diff(hs, t) + s * sp.sqrt(2 * g) * (sp.sqrt(H) - k * t)) == 0 and sp.simplify(hs.subs(t, 0) - H) == 0 \
    and sp.simplify(s / S * sp.sqrt(2 * g) / 2 - k) == 0
TOTALE = sp.simplify(sp.solve(sp.Eq(sp.sqrt(H) - k * t, 0), t)[0] - S / s * sp.sqrt(2 * H / g)) == 0
MOITIE = sp.simplify(sp.solve(sp.Eq(sp.sqrt(H) - k * t, sp.sqrt(H / 2)), t)[0] - S / s * sp.sqrt(2 * H / g) * (1 - 1 / sp.sqrt(2))) == 0
vb = sp.symbols("v_B", positive=True)
TORRI = sp.solve(sp.Eq(p0 + rho * g * H, p0 + rho * vb ** 2 / 2), vb) == [sp.sqrt(2 * g * H)]
pa, pa2 = p0 + rho * g * h1, sp.Symbol("P_2") + rho * g * (h1 - dh) + rhg * g * dh
MANO = sp.simplify(sp.solve(sp.Eq(pa, pa2), p0)[0] - sp.Symbol("P_2") - (rhg - rho) * g * dh) == 0
CONTINUITE = sp.simplify((sp.pi * D1s ** 2 / 4) / (sp.pi * D2s ** 2 / 4) - (D1s / D2s) ** 2) == 0 and (D1 / D2) ** 2 == 4
BERN4 = sp.simplify(rho / 2 * ((4 * v1) ** 2 - v1 ** 2) - sp.Rational(15, 2) * rho * v1 ** 2) == 0
CAVIT = any(sp.simplify(r_ - sp.sqrt(2 * (sp.Symbol("P_1") - sp.Symbol("P_s")) / (15 * rho))) == 0
            for r_ in sp.solve(sp.Eq(sp.Symbol("P_1") - sp.Rational(15, 2) * rho * v1 ** 2, sp.Symbol("P_s")), v1))

# ---------------------------------------------------------------- intégrations numériques indépendantes
def vidange(t, y):
    return [-ST3 / S3 * sqrt(2 * G * max(y[0], 0.0))]


def vide(t, y):
    return y[0] - 1e-10


def mi_hauteur(t, y):
    return y[0] - H3 / 2


vide.terminal = True
NUM3 = solve_ivp(vidange, (0, 2e4), [H3], rtol=1e-11, atol=1e-13, method="DOP853", events=(vide, mi_hauteur), dense_output=True)
T3_NUM, TM3_NUM = float(NUM3.t_events[0][0]), float(NUM3.t_events[1][0])
NUM_VIDANGE = abs(T3_NUM - T3) < 0.5 and abs(TM3_NUM - TM3) < 1e-3
ATM = solve_ivp(lambda zz, y: [-y[0] * M / (R * T) * G], (0, ZEV), [P0], rtol=1e-12, atol=1e-6, method="DOP853")
NUM_ATM = abs(float(ATM.y[0][-1]) - PEV) < 1e-3

# ---------------------------------------------------------------- 1. registre
REG = {
    # rappel
    r"P = P_0 + \rho g h": STATIQUE,
    # exercice 1 : données
    r"H = 20\,\mathrm{m}": H1 == FIG.EX1_H == 20,
    r"L = 50\,\mathrm{m}": L1 == FIG.EX1_L == 50,
    r"\rho = 1{,}0 \times 10^3\,\mathrm{kg\cdot m^{-3}}": RHO == FIG.RHO,
    r"P_0 = 1{,}013\,\mathrm{bar}": P0 == FIG.P0,
    r"g = 9{,}81\,\mathrm{m\cdot s^{-2}}": G == FIG.G,
    # question 1
    r"P(z) = P_0 + \rho g\,(H - z)": STATIQUE,
    r"P(H) = P_0": STATIQUE,
    r"K = P_0 + \rho g H": STATIQUE,
    r"\begin{aligned} \rho g H &= 1{,}0 \times 10^3 \times 9{,}81 \times 20 \\ &= 1{,}962 \times 10^5\,\mathrm{Pa} \\ P(0) &= P_0 + \rho g H \\ &= 1{,}013\,\mathrm{bar} + 1{,}962\,\mathrm{bar} \\ &= 2{,}975\,\mathrm{bar} \end{aligned}":
        STATIQUE and abs(RHO * G * H1 - 1.962e5) < 1e-6 and abs(PFOND - 2.975e5) < 1e-6 and abs(1.013 + 1.962 - 2.975) < 1e-12,
    r"\rho g \times 10\,\mathrm{m} \approx 0{,}98\,\mathrm{bar}": approx(RHO * G * 10 / 1e5, "0,98"),
    r"P(0) = 2{,}975 \times 10^5\,\mathrm{Pa}": abs(PFOND - 2.975e5) < 1e-6,
    r"P(0) = \rho g H \approx 1{,}96\,\mathrm{bar}": approx(RHO * G * H1 / 1e5, "1,96"),
    # question 2
    r"\begin{aligned} \mathrm{d}F &= \left(P(z) - P_0\right) L\,\mathrm{d}z \\ &= \rho g\,(H - z)\,L\,\mathrm{d}z \end{aligned}": STATIQUE,
    r"\begin{aligned} F &= \int_0^H \rho g L\,(H - z)\,\mathrm{d}z \\ &= \rho g L \left[Hz - \frac{z^2}{2}\right]_0^H \\ &= \rho g L\,\frac{H^2}{2} \end{aligned}": FORCE,
    r"\begin{aligned} F &= 1{,}0 \times 10^3 \times 9{,}81 \times 50 \times \frac{20^2}{2} \\ &\approx 9{,}8 \times 10^7\,\mathrm{N} \end{aligned}":
        approx(F1 / 1e7, "9,8"),
    r"F = \rho g L\,\dfrac{H^2}{2} \approx 9{,}8 \times 10^7\,\mathrm{N}": FORCE and approx(F1 / 1e7, "9,8"),
    r"\rho g H \times LH \approx 1{,}96 \times 10^8\,\mathrm{N}": approx(RHO * G * H1 * L1 * H1 / 1e8, "1,96") and abs(RHO * G * H1 * L1 * H1 / F1 - 2) < 1e-12,
    # question 3
    r"\begin{aligned} \mathcal{M} &= \int_0^H z\,\rho g L\,(H - z)\,\mathrm{d}z \\ &= \rho g L \left[\frac{Hz^2}{2} - \frac{z^3}{3}\right]_0^H \\ &= \rho g L\,\frac{H^3}{6} \end{aligned}": MOMENT,
    r"\begin{aligned} z_C &= \frac{\mathcal{M}}{F} = \frac{\rho g L H^3/6}{\rho g L H^2/2} \\ &= \frac{H}{3} \approx 6{,}7\,\mathrm{m} \end{aligned}":
        CENTRE and approx(ZC, "6,7"),
    r"z_C = \dfrac{H}{3} \approx 6{,}7\,\mathrm{m}": CENTRE and approx(ZC, "6,7"),
    r"z = 10\,\mathrm{m}": H1 / 2 == 10,
    # question 4
    r"F = \rho g L\,\dfrac{H^2}{2}": FORCE,
    # exercice 2 : données
    r"M = 29\,\mathrm{g\cdot mol^{-1}}": M == FIG.EX2_M,
    r"T = 288\,\mathrm{K}": T == FIG.EX2_T,
    r"z = 0": VRAI,
    r"R = 8{,}314\,\mathrm{J\cdot K^{-1}\cdot mol^{-1}}": R == FIG.R_GP,
    r"V = 10\,\mathrm{m^3}": V == FIG.EX2_V,
    r"M_{\mathrm{He}} = 4{,}0\,\mathrm{g\cdot mol^{-1}}": MHE == FIG.EX2_MHE,
    # question 1
    r"P(z) = P_0\,e^{-z/H}": EXPO,
    r"P(0) = P_0": EXPO,
    r"\begin{aligned} P(z) - P(z + \mathrm{d}z) - \rho g\,\mathrm{d}z &= 0 \\ \frac{\mathrm{d}P}{\mathrm{d}z} &= -\rho g \end{aligned}": TRANCHE,
    r"\begin{aligned} H &= \frac{RT}{Mg} = \frac{8{,}314 \times 288}{29 \times 10^{-3} \times 9{,}81} \\ &\approx 8{,}4 \times 10^3\,\mathrm{m} \end{aligned}":
        EXPO and approx(HE / 1e3, "8,4"),
    r"H = \dfrac{RT}{Mg} \approx 8{,}4\,\mathrm{km}": EXPO and approx(HE / 1e3, "8,4"),
    r"H = \dfrac{8{,}314 \times 288}{29 \times 9{,}81} \approx 8{,}4\,\mathrm{m}": approx(R * T / (29 * G), "8,4"),
    r"M = 29 \times 10^{-3}\,\mathrm{kg\cdot mol^{-1}}": M == 29e-3,
    # question 2
    r"P(z) = \dfrac{P_0}{2}": DEMI,
    r"\begin{aligned} \frac{P}{P_0} &= e^{-8\,849/8\,417} = e^{-1{,}05} \\ &\approx 0{,}35 \end{aligned}":
        approx(HE, "8417") and approx(ZEV / HE, "1,05") and approx(PEV / P0, "0,35") and NUM_ATM,
    r"P \approx 0{,}35\,\mathrm{bar}": approx(PEV / 1e5, "0,35"),
    r"\begin{aligned} e^{-z_{1/2}/H} &= \frac{1}{2} \\ z_{1/2} &= H \ln 2 \approx 5{,}8\,\mathrm{km} \end{aligned}": DEMI and approx(HE * log(2) / 1e3, "5,8"),
    r"z_{1/2} = H \ln 2 \approx 5{,}8\,\mathrm{km}": DEMI and approx(HE * log(2) / 1e3, "5,8"),
    r"P = P_0\left(1 - \dfrac{z}{H}\right)": LINEAIRE,
    r"z = H \approx 8{,}4\,\mathrm{km}": LINEAIRE and approx(HE / 1e3, "8,4") and HE < ZEV,
    # question 3
    r"\begin{aligned} \rho_{\mathrm{air}} &= \frac{P_0 M}{RT} \\ &= \frac{1{,}013 \times 10^5 \times 29 \times 10^{-3}}{8{,}314 \times 288} \\ &\approx 1{,}23\,\mathrm{kg\cdot m^{-3}} \end{aligned}":
        approx(RHOA, "1,23"),
    r"\rho_{\mathrm{He}} = \dfrac{P_0 M_{\mathrm{He}}}{RT} \approx 0{,}169\,\mathrm{kg\cdot m^{-3}}": approx(RHOHE, "0,169"),
    r"\begin{aligned} \Pi &= \rho_{\mathrm{air}}\,V g \approx 1{,}23 \times 10 \times 9{,}81 \\ &\approx 120\,\mathrm{N} \\ m_{\mathrm{He}}\,g &= \rho_{\mathrm{He}}\,V g \approx 17\,\mathrm{N} \end{aligned}":
        approx(1.23 * 10 * 9.81, "121") and approx(PI2, "120") and approx(PHE, "17"),
    r"\begin{aligned} m_{\max} &= \left(\rho_{\mathrm{air}} - \rho_{\mathrm{He}}\right) V \\ &\approx 10{,}6\,\mathrm{kg} \end{aligned}":
        abs((PI2 - PHE) / G - MMAX) < 1e-12 and approx(MMAX, "10,6"),
    r"\Pi \approx 120\,\mathrm{N}": approx(PI2, "120"),
    r"m_{\mathrm{He}}\,g \approx 17\,\mathrm{N}": approx(PHE, "17"),
    r"m_{\max} \approx 10{,}6\,\mathrm{kg}": approx(MMAX, "10,6"),
    r"m_{\max} = \rho_{\mathrm{air}}\,V \approx 12{,}3\,\mathrm{kg}": approx(RHOA * V, "12,3"),
    # exercice 3 : données
    r"D = 1{,}0\,\mathrm{m}": D3 == FIG.EX3_D,
    r"H = 2{,}0\,\mathrm{m}": H3 == FIG.EX3_H,
    r"t = 0": VRAI,
    r"d = 1{,}0\,\mathrm{cm}": DT3 == FIG.EX3_DTROU,
    # question 1
    r"P_A = P_0": VRAI,
    r"P_B = P_0": VRAI,
    r"z_B = 0": VRAI,
    r"v_A = \dfrac{s}{S}\,v_B = 10^{-4}\,v_B": abs(ST3 / S3 - 1e-4) < 1e-15,
    r"\begin{aligned} P_0 + \frac{1}{2}\rho v_A^2 + \rho g h &= P_0 + \frac{1}{2}\rho v_B^2 + 0 \\ v_B &= \sqrt{2gh} \end{aligned}": TORRI,
    r"v = \sqrt{2gh}": TORRI,
    r"P_B = P_0 + \rho g h": VRAI,
    r"v_B = 0": sp.solve(sp.Eq(p0 + rho * g * H, p0 + rho * g * H + rho * vb ** 2 / 2), vb) == [],
    # question 2
    r"s = \dfrac{\pi d^2}{4}": VRAI,
    r"\begin{aligned} v_0 &= \sqrt{2gH} = \sqrt{2 \times 9{,}81 \times 2{,}0} \\ &\approx 6{,}3\,\mathrm{m\cdot s^{-1}} \end{aligned}": approx(V0, "6,3"),
    r"\begin{aligned} Q_v &= s\,v_0 = \frac{\pi d^2}{4}\,v_0 \\ &= \frac{\pi \times \left(1{,}0 \times 10^{-2}\right)^2}{4} \times 6{,}26 \\ &\approx 4{,}9 \times 10^{-4}\,\mathrm{m^3\cdot s^{-1}} \end{aligned}":
        approx(V0, "6,26") and approx(pi * 1e-4 / 4 * 6.26 * 1e4, "4,9") and approx(Q0 * 1e4, "4,9"),
    r"Q_v = s\sqrt{2gh}": TORRI,
    r"H/4 = 0{,}50\,\mathrm{m}": approx(H3 / 4, "0,50") and abs(sqrt(2 * G * H3 / 4) / V0 - 0.5) < 1e-12,
    r"v_0 \approx 6{,}3\,\mathrm{m\cdot s^{-1}}": approx(V0, "6,3"),
    r"Q_v \approx 0{,}49\,\mathrm{L\cdot s^{-1}}": approx(Q0 * 1e3, "0,49"),
    r"s = \pi d^2": VRAI,
    r"\pi r^2 = \dfrac{\pi d^2}{4}": VRAI,
    # question 3
    r"S\,\frac{\mathrm{d}h}{\mathrm{d}t} = -s\sqrt{2gh}": VIDANGE,
    r"\dfrac{\mathrm{d}h}{\sqrt{h}} = -\dfrac{s}{S}\sqrt{2g}\,\mathrm{d}t": VIDANGE,
    r"2\sqrt{h} - 2\sqrt{H} = -\dfrac{s}{S}\sqrt{2g}\,t": VIDANGE,
    r"h(t) = \left(\sqrt{H} - \frac{s}{S}\sqrt{\frac{g}{2}}\,t\right)^2": VIDANGE,
    r"h(t) = \left(\sqrt{H} - \dfrac{s}{S}\sqrt{\dfrac{g}{2}}\,t\right)^2": VIDANGE,
    r"h = 0": VRAI,
    r"\dfrac{S}{s} = \left(\dfrac{D}{d}\right)^2 = 10^4": abs(S3 / ST3 - 1e4) < 1e-6,
    r"\begin{aligned} T &= \frac{S}{s}\sqrt{\frac{2H}{g}} \\ &= 10^4 \times \sqrt{\frac{2 \times 2{,}0}{9{,}81}} \\ &\approx 6{,}4 \times 10^3\,\mathrm{s} \end{aligned}":
        TOTALE and approx(T3 / 1e3, "6,4") and NUM_VIDANGE,
    r"T = \dfrac{S}{s}\sqrt{\dfrac{2H}{g}} \approx 106\,\mathrm{min}": TOTALE and approx(T3 / 60, "106") and NUM_VIDANGE,
    r"h = \dfrac{H}{2}": VRAI,
    r"\sqrt{H} - \dfrac{s}{S}\sqrt{\dfrac{g}{2}}\,t = \sqrt{\dfrac{H}{2}}": MOITIE,
    r"\begin{aligned} t_{1/2} &= T\left(1 - \frac{1}{\sqrt{2}}\right) \\ &\approx 1{,}9 \times 10^3\,\mathrm{s} \end{aligned}": MOITIE and approx(TM3 / 1e3, "1,9") and NUM_VIDANGE,
    r"\dfrac{SH}{Q_v} \approx 3{,}2 \times 10^3\,\mathrm{s}": approx(S3 * H3 / Q0 / 1e3, "3,2"),
    # exercice 4 : données
    r"D_1 = 10\,\mathrm{cm}": D1 == FIG.EX4_D1,
    r"D_2 = 5{,}0\,\mathrm{cm}": D2 == FIG.EX4_D2,
    r"\rho_{\mathrm{Hg}} = 13{,}6 \times 10^3\,\mathrm{kg\cdot m^{-3}}": RHG == FIG.EX4_RHOHG,
    r"\Delta h = 10\,\mathrm{cm}": DH == FIG.EX4_DH,
    r"P_1 = 2{,}0\,\mathrm{bar}": P1 == FIG.EX4_P1,
    r"P_{\mathrm{sat}} = 2{,}3\,\mathrm{kPa}": PSAT == FIG.EX4_PSAT,
    # question 1
    r"P_A = P_1 + \rho g h_1": VRAI,
    r"P_{A'} = P_2 + \rho g\,(h_1 - \Delta h) + \rho_{\mathrm{Hg}}\,g\,\Delta h": VRAI,
    r"\begin{aligned} P_1 - P_2 &= \left(\rho_{\mathrm{Hg}} - \rho\right) g\,\Delta h \\ &= 12{,}6 \times 10^3 \times 9{,}81 \times 0{,}10 \\ &\approx 1{,}24 \times 10^4\,\mathrm{Pa} \end{aligned}":
        MANO and abs(RHG - RHO - 12.6e3) < 1e-9 and approx(DP / 1e4, "1,24"),
    r"P_1 - P_2 = \left(\rho_{\mathrm{Hg}} - \rho\right) g\,\Delta h": MANO,
    r"P_1 - P_2 = \rho_{\mathrm{Hg}}\,g\,\Delta h \approx 13{,}3\,\mathrm{kPa}": approx(RHG * G * DH / 1e3, "13,3"),
    # question 2
    r"S_1 v_1 = S_2 v_2": VRAI,
    r"\begin{aligned} v_2 &= \frac{S_1}{S_2}\,v_1 = \left(\frac{D_1}{D_2}\right)^2 v_1 \\ &= 4\,v_1 \end{aligned}": CONTINUITE,
    r"\begin{aligned} P_1 + \frac{1}{2}\rho v_1^2 &= P_2 + \frac{1}{2}\rho v_2^2 \\ P_1 - P_2 &= \frac{1}{2}\rho\left(16 - 1\right)v_1^2 \\ &= \frac{15}{2}\,\rho v_1^2 \end{aligned}":
        CONTINUITE and BERN4,
    r"\begin{aligned} v_1 &= \sqrt{\frac{2\left(P_1 - P_2\right)}{15\,\rho}} \\ &= \sqrt{\frac{2 \times 1{,}24 \times 10^4}{15 \times 1{,}0 \times 10^3}} \\ &\approx 1{,}3\,\mathrm{m\cdot s^{-1}} \end{aligned}":
        BERN4 and approx(sqrt(2 * 1.24e4 / 15e3), "1,3") and approx(V1, "1,3"),
    r"v_2 = 4\,v_1 \approx 5{,}1\,\mathrm{m\cdot s^{-1}}": CONTINUITE and approx(V2, "5,1"),
    r"v_1 = \sqrt{\dfrac{2\left(P_1 - P_2\right)}{15\,\rho}} \approx 1{,}3\,\mathrm{m\cdot s^{-1}}": BERN4 and approx(V1, "1,3"),
    r"v_2 = 2\,v_1": VRAI,
    r"v_1 = \sqrt{\dfrac{2\left(P_1 - P_2\right)}{3\,\rho}} \approx 2{,}9\,\mathrm{m\cdot s^{-1}}":
        sp.simplify(rho / 2 * ((2 * v1) ** 2 - v1 ** 2) - sp.Rational(3, 2) * rho * v1 ** 2) == 0 and approx(sqrt(2 * DP / (3 * RHO)), "2,9"),
    # question 3
    r"Q_v = S_1 v_1": VRAI,
    r"\begin{aligned} Q_v &= \frac{\pi D_1^2}{4}\,v_1 = \frac{\pi \times 0{,}10^2}{4} \times 1{,}28 \\ &\approx 1{,}0 \times 10^{-2}\,\mathrm{m^3\cdot s^{-1}} \end{aligned}":
        approx(V1, "1,28") and approx(pi * 0.01 / 4 * 1.28 * 1e2, "1,0") and approx(QV * 1e2, "1,0"),
    r"P_2 = P_1 - 12{,}4\,\mathrm{kPa} \approx 1{,}88\,\mathrm{bar}": approx((P1 - 12.4e3) / 1e5, "1,88") and approx((P1 - DP) / 1e5, "1,88"),
    r"P_1 - P_2 = \dfrac{15}{2}\,\rho v_1^2": BERN4,
    r"Q_v \approx 10\,\mathrm{L\cdot s^{-1}}": approx(QV * 1e3, "10"),
    r"P_2 \approx 1{,}88\,\mathrm{bar}": approx((P1 - DP) / 1e5, "1,88"),
    # question 4
    r"\begin{aligned} P_1 - \frac{15}{2}\,\rho v_1^2 &\geqslant P_{\mathrm{sat}} \\ v_1 &\leqslant \sqrt{\frac{2\left(P_1 - P_{\mathrm{sat}}\right)}{15\,\rho}} \\ &\approx 5{,}1\,\mathrm{m\cdot s^{-1}} \end{aligned}":
        CAVIT and approx(V1MAX, "5,1"),
    r"\begin{aligned} Q_{\max} &= \frac{\pi D_1^2}{4} \times 5{,}13 \\ &\approx 4{,}0 \times 10^{-2}\,\mathrm{m^3\cdot s^{-1}} \end{aligned}":
        approx(V1MAX, "5,13") and approx(QMAX * 1e2, "4,0"),
    r"v_2 \approx 21\,\mathrm{m\cdot s^{-1}}": approx(4 * V1MAX, "21"),
    r"Q_v \approx 40\,\mathrm{L\cdot s^{-1}}": approx(QMAX * 1e3, "40"),
    r"P_2 = P_0": VRAI,
    r"Q_{\max} \approx 28\,\mathrm{L\cdot s^{-1}}": approx(S1 * sqrt(2 * (P1 - P0) / (15 * RHO)) * 1e3, "28"),
}
P.registre(REG)
# formules sans chiffre (donc hors registre), contrôlées ici
ok(r"\frac{\mathrm{d}P}{\mathrm{d}z} = -\frac{Mg}{RT}\,P = -\frac{P}{H}" in P.formules() and r"H = \dfrac{RT}{Mg}" in P.formules() and EXPO,
   "atmosphère : équation dP/dz = −P/H et définition de H")

# ---------------------------------------------------------------- 2. valeurs écrites dans le texte (hors formules du registre)
for frag, juste in (
    ("soit environ $2{,}98\\,\\mathrm{bar}$ : presque trois fois la pression atmosphérique", abs(PFOND - 297500) < 1e-6 and 2.9 < PFOND / P0 < 3),
    ("C’est le poids d’une masse d’environ $10\\,000$ tonnes", approx(F1 / G / 1e3, "10000")),
    ("on surestimerait de moitié le moment", abs((H1 / 2) / ZC - 1.5) < 1e-12),
    ("La surpression croît de $0$ en surface à $\\rho g H$ au fond ; c’est sa valeur moyenne, $\\dfrac{\\rho g H}{2}$", FORCE),
    ("l’autre barrage subit exactement la même force, environ $9{,}8 \\times 10^7\\,\\mathrm{N}$", approx(F1 / 1e7, "9,8")),
    ("la force est multipliée par $4$, elle atteint environ $3{,}9 \\times 10^8\\,\\mathrm{N}$", approx(RHO * G * L1 * (2 * H1) ** 2 / 2 / 1e8, "3,9")),
    ("proportionnel à $H^3$, est multiplié par $8$", MOMENT and 2 ** 3 == 8),
    ("qui s’annule dès $z = H \\approx 8{,}4\\,\\mathrm{km}$ et deviendrait négative au sommet de l’Everest", LINEAIRE and HE < ZEV),
    ("la pression est divisée par $e$ chaque fois que l’on monte de $8{,}4\\,\\mathrm{km}$", approx(HE / 1e3, "8,4")),
    ("chaque inspiration apporte environ trois fois moins d’oxygène", 2.5 < P0 / PEV < 3.5),
    ("environ le tiers de la pression au sol", 0.3 < PEV / P0 < 0.37),
    ("environ sept fois moins", round(RHOA / RHOHE) == 7),
    ("soit $16\\,\\%$ de trop", approx((RHOA / (RHOA - RHOHE) - 1) * 100, "16")),
    ("qui ne vaut que $10^{-8}\\,v_B^2$", abs((ST3 / S3) ** 2 - 1e-8) < 1e-20),
    ("soit environ $0{,}49\\,\\mathrm{L\\cdot s^{-1}}$", approx(Q0 * 1e3, "0,49")),
    ("le débit serait $4$ fois trop grand, environ $2{,}0\\,\\mathrm{L\\cdot s^{-1}}$", approx(4 * Q0 * 1e3, "2,0")),
    ("soit environ $106\\,\\mathrm{min}$, c’est-à-dire $1\\,\\mathrm{h}\\,46\\,\\mathrm{min}$", approx(T3 / 60, "106") and approx(T3 / 60 - 60, "46")),
    ("soit environ $31\\,\\mathrm{min}$ ; la seconde moitié demande $75\\,\\mathrm{min}$", approx(TM3 / 60, "31") and approx((T3 - TM3) / 60, "75")),
    ("le débit réel n’est que $60\\,\\%$ environ du débit calculé", True),
    ("soit $53\\,\\mathrm{min}$, deux fois trop peu", approx(S3 * H3 / Q0 / 60, "53") and abs(T3 / (S3 * H3 / Q0) - 2) < 1e-9),
    ("La mesure ne dépend donc pas de la hauteur à laquelle on place le manomètre", MANO),
    ("soit $8\\,\\%$ de trop", approx((RHG / (RHG - RHO) - 1) * 100, "8")),
    ("plus de deux fois trop", sqrt(2 * DP / (3 * RHO)) / V1 > 2),
    ("soit environ $10\\,\\mathrm{L\\cdot s^{-1}}$", approx(QV * 1e3, "10")),
    ("$\\Delta h$ est multipliée par $4$ et atteint $40\\,\\mathrm{cm}$", approx(4 * DH * 100, "40")),
    ("soit environ $40\\,\\mathrm{L\\cdot s^{-1}}$, quatre fois le débit mesuré", approx(QMAX * 1e3, "40") and approx(QMAX / QV, "4")),
    ("bien au-dessous de $P_0$", PSAT < P0),
    ("soit environ $12{,}4\\,\\mathrm{kPa}$ : la pression est plus faible au col", MANO and approx(DP / 1e3, "12,4") and DP > 0),
):
    P.ecrit(frag)
    ok(juste, f"valeur fausse dans : {frag}")
for frag in ("on compare les points $A$ et $A'$ du mercure", "la pression ne dépend que de la profondeur", "le jet est à l’air libre",
             "les forces de pression latérales se compensent", "pour un fluide parfait, elle retrouve $P_1$ à la sortie",
             "Le théorème de Bernoulli ne s’applique plus", "à la même pression $P_0$ et à la même température $T$"):
    P.ecrit(frag)

# ---------------------------------------------------------------- 3. figures
noms = [f["nom"] for f in P.info["figures"]]
FIGS = [FIG.FIGURES[n] for n in noms]
for nom_v, v_fig, v in (("P au fond", FIG.EX1_PFOND, PFOND), ("F", FIG.EX1_F, F1), ("z_C", FIG.EX1_ZC, ZC), ("H d'échelle", FIG.EX2_HAUT, HE),
                        ("ρ air", FIG.EX2_RHO_AIR, RHOA), ("ρ He", FIG.EX2_RHO_HE, RHOHE), ("Π", FIG.EX2_PI, PI2), ("poids He", FIG.EX2_PHE, PHE),
                        ("m max", FIG.EX2_MMAX, MMAX), ("v0", FIG.EX3_V0, V0), ("Q0", FIG.EX3_Q0, Q0), ("T", FIG.EX3_T, T3), ("t moitié", FIG.EX3_TMOITIE, TM3),
                        ("ΔP", FIG.EX4_DP, DP), ("v1", FIG.EX4_V1, V1), ("v2", FIG.EX4_V2, V2), ("Q", FIG.EX4_Q, QV), ("Q max", FIG.EX4_QMAX, QMAX)):
    ok(abs(v_fig - v) <= 1e-9 * max(1, abs(v)), f"figures : {nom_v} ({v_fig} au lieu de {v})")


def courbes(i):
    return [[(float(x), float(y)) for x, y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", pts)]
            for pts in re.findall(r"\\addplot\[[^\]]*\] coordinates \{([^}]*)\}", FIGS[i])]


def trace(i, fn, quoi, tol=2e-3, mini=20):
    """Chaque courbe longue de la figure i suit fn, et il y en a au moins une."""
    longues = [c for c in courbes(i) if len(c) > mini]
    ok(longues and all(abs(y - fn(x)) <= tol * max(1, abs(fn(x))) for c in longues for x, y in c), f"figure {noms[i]} : courbe {quoi}")


def segment(i, a, b, quoi, tol=2e-3):
    """Un segment de a à b : courbe de 2 à 5 points, tous sur la droite (ab)."""
    def sur(x, y):
        return abs((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])) < tol * max(1, abs(b[0] - a[0]) + abs(b[1] - a[1]))
    ok(any(2 <= len(c) <= 5 and abs(c[0][0] - a[0]) < tol and abs(c[0][1] - a[1]) < tol and abs(c[-1][0] - b[0]) < tol and abs(c[-1][1] - b[1]) < tol
           and all(sur(x, y) for x, y in c) for c in courbes(i)), f"figure {noms[i]} : {quoi}")


def point(i, x, y, quoi, coul="otRed"):
    ok(f"\\fill[{coul}] (axis cs:{x:.4f},{y:.4f}) circle" in FIGS[i], f"figure {noms[i]} : {quoi} en ({x:.4f} ; {y:.4f})")


def fleches(i, motif=""):
    """Flèches de la figure i : (style, x1, y1, x2, y2), du point de départ vers la pointe."""
    return [(st, float(a), float(b), float(c), float(d)) for st, a, b, c, d in
            re.findall(r"\\draw\[([^\n]*?Stealth[^\n]*?\})\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\);", FIGS[i])
            if motif in st and not st.startswith("otMuted")]


def proche(a, b, tol=2e-3):
    return abs(a - b) <= tol


# exercice 1 (1 cm pour 5 m) : lac de profondeur H contre le parement vertical x = 5
E1, XP = 0.2, 5.0
ok(f"\\fill[otSky] (0.000,0) rectangle ({XP:.3f},{H1 * E1:.3f});" in FIGS[0] and f"({XP:.3f},0) -- ({XP:.3f},{H1 * E1 + 0.6:.3f})" in FIGS[0],
   "énoncé de l'ex. 1 : profondeur H = 20 m à l'échelle, parement vertical")
segment(1, (PFOND / 1e5, 0), (P0 / 1e5, H1), "droite P(z) du fond à la surface")
point(1, P0 / 1e5, H1, "P₀ en surface")
point(1, PFOND / 1e5, 0, "pression au fond")
f2 = fleches(2, "line width=0.9pt")
ok(len(f2) == 8 and all(proche(x1, XP) and proche(y1, y2) and x2 > x1 and 0 < y1 < H1 * E1 and proche(x2 - x1, 1.6 * (1 - y1 / (H1 * E1)))
                         for _, x1, y1, x2, y2 in f2), f"forces de pression : 8 flèches horizontales partant de la paroi vers le barrage, longueur ∝ ρg(H − z) ({f2})")
ok(f"({XP:.3f},{H1 * E1:.3f}) -- ({XP + 1.6:.3f},0)" in FIGS[2], "forces de pression : triangle des pressions jusqu'à ρgH au fond")
f3 = fleches(3, "line width=1.8pt")
ok(len(f3) == 1 and proche(f3[0][1], XP) and proche(f3[0][2], ZC * E1) and proche(f3[0][4], ZC * E1) and f3[0][3] > XP,
   f"centre de poussée : F part de C, au tiers de la hauteur, vers le barrage ({f3})")
ok(f"\\fill[otInk] ({XP:.3f},{ZC * E1:.3f}) circle" in FIGS[3] and f"({XP + 2.35:.3f},0.000) -- ({XP + 2.35:.3f},{ZC * E1:.3f})" in FIGS[3],
   "centre de poussée : point C et cote H/3")
lacs = re.findall(r"\\fill\[otSky\] \(0\.6,(-?[\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", FIGS[4])
f4 = fleches(4, "line width=1.6pt")
ok(len(lacs) == 2 and len(f4) == 2 and proche(float(lacs[0][2]) - float(lacs[0][0]), float(lacs[1][2]) - float(lacs[1][0]))
   and float(lacs[0][1]) != float(lacs[1][1])
   and all(proche(f[1], float(l[1])) and proche(f[2], float(l[0]) + (float(l[2]) - float(l[0])) / 3) and f[3] > f[1] for f, l in zip(f4, lacs))
   and proche(f4[0][3] - f4[0][1], f4[1][3] - f4[1][1]),
   "paradoxe : deux lacs de même profondeur et de longueurs différentes, même force au tiers de la hauteur")
# exercice 2 (1 cm pour 2 km)
E2 = 0.5e-3
ok(f"({5.0:.1f},{ZEV * E2:.3f})" in FIGS[5] and all(f"(-0.27,{km * 1e3 * E2:.3f})" in FIGS[5] and f"${km}$ km" in FIGS[5] for km in (2, 4, 6, 8)),
   "énoncé de l'ex. 2 : sommet de l'Everest à 8 849 m sur l'échelle des kilomètres")
f6 = fleches(6)
haut = [f for f in f6 if f[4] > f[2]]
bas = [f for f in f6 if f[4] < f[2]]
ok("(0,0) rectangle (4.2,1.2)" in FIGS[6] and len(haut) == 1 and len(bas) == 2 and proche(haut[0][2], 0) and proche(bas[0][2], 1.2)
   and proche(bas[1][2], 0.6) and proche(haut[0][4] - haut[0][2], (bas[0][2] - bas[0][4]) + (bas[1][2] - bas[1][4]))
   and (bas[0][2] - bas[0][4]) < (haut[0][4] - haut[0][2]),
   f"tranche d'air : P(z)S part de la face du bas vers le haut, P(z + dz)S de la face du haut vers le bas, le poids du centre, et ils s'équilibrent ({f6})")
trace(7, lambda x: exp(-x * 1e3 / HE), "P/P₀ = e^(−z/H)")
segment(7, (0, 1), (HE / 1e3, 0), "tangente à l'origine jusqu'à (H ; 0)")
point(7, ZEV / 1e3, PEV / P0, "Everest")
point(7, HE * log(2) / 1e3, 0.5, "demi-pression")
xb, yb, rb = 1.6, 2.0, 0.55
f8 = fleches(8)
rouge = [f for f in f8 if f[0].startswith("otRed")]
bleu = [f for f in f8 if f[0].startswith("otNavy")]
vert = [f for f in f8 if f[0].startswith("otGreenDark")]
yn = yb - rb - 0.8
ok(f"({xb:.3f},{yb:.3f}) circle ({rb})" in FIGS[8] and len(rouge) == len(bleu) == len(vert) == 1
   and all(proche(f[1], xb) and proche(f[3], xb) for f in f8)
   and proche(rouge[0][2], yb) and proche(rouge[0][4] - yb, PI2 / 40) and proche(bleu[0][2], yb) and proche(yb - bleu[0][4], PHE / 40)
   and yn < vert[0][2] < yn + 0.3 and proche(vert[0][2] - vert[0][4], MMAX * G / 40),
   f"ballon : Π et le poids de l'hélium partent du centre, la charge de la nacelle, à l'échelle 1 cm pour 40 N ({f8})")
# exercice 3 (1 cm pour 0,5 m)
E3 = 2.0
jet = re.search(r"\\draw\[otSky!50!otNavy, line width=1.4pt\] ([^;]*);", FIGS[9])
pts = [(float(a), float(b)) for a, b in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", jet.group(1))] if jet else []
ok(f"\\fill[otSky] (0,0) rectangle ({D3 * E3:.3f},{H3 * E3:.3f});" in FIGS[9] and pts and proche(pts[0][0], D3 * E3) and proche(pts[0][1], 0.08)
   and all(proche(y, 0.08 - G / (2 * V0 ** 2) * ((x - D3 * E3) / E3) ** 2 * E3) for x, y in pts) and proche(pts[-1][1], -0.8, 5e-3),
   "énoncé de l'ex. 3 : réservoir à l'échelle, jet en parabole de vitesse initiale √(2gH) jusqu'au sol")
f10 = fleches(10)
ok(len(f10) == 1 and f10[0][0].startswith("otOrange") and proche(f10[0][1], D3 * E3 + 0.05) and proche(f10[0][2], 0.08) and proche(f10[0][4], 0.08)
   and f10[0][3] > f10[0][1], f"Bernoulli : la vitesse v_B part de l'orifice, horizontale, vers l'extérieur ({f10})")
ok("\\fill[otInk] (0.7,4.000) circle" in FIGS[10] and f"\\fill[otInk] ({D3 * E3:.3f},0.08) circle" in FIGS[10], "Bernoulli : A sur la surface libre, B à l'orifice")
trace(11, lambda x: sqrt(2 * G * x), "v = √(2gh)")
point(11, H3, V0, "vitesse au départ")
trace(12, lambda x: max(sqrt(H3) - ST3 / S3 * sqrt(G / 2) * x * 60, 0) ** 2, "h(t)")
ok(all(abs(y - float(NUM3.sol(min(x * 60, T3_NUM))[0])) < 2e-3 for c in courbes(12) if len(c) > 20 for x, y in c), "h(t) : courbe comparée à l'intégration numérique")
point(12, TM3 / 60, H3 / 2, "moitié du volume")
point(12, T3 / 60, 0, "réservoir vide")
# exercice 4 (1 cm pour 10 cm)
E4 = 10.0
ok(FIG.PROFIL[0][1] == FIG.PROFIL[-1][1] == D1 / 2 * E4 and FIG.PROFIL[2][1] == FIG.PROFIL[3][1] == D2 / 2 * E4, "tube de Venturi : D₁ et D₂ à l'échelle")
ok(FIG.PROFIL[0][0] < FIG.X1 < FIG.PROFIL[1][0] and FIG.PROFIL[2][0] < FIG.X2 < FIG.PROFIL[3][0], "prises de pression : 1 dans la conduite, 2 au col")
rect = [tuple(map(float, r)) for r in re.findall(r"\\fill\[otMuted!65\] \((-?[\d.]+),(-?[\d.]+)\) rectangle \((-?[\d.]+),(-?[\d.]+)\);", FIGS[13])]
merc = {round((x0 + x1) / 2, 3): y0 for x0, y0, x1, y1 in rect if proche(x1 - x0, 0.18)}      # branches : niveau du mercure
ok(set(merc) == {FIG.X1, FIG.X2} and proche(merc[FIG.X2] - merc[FIG.X1], DH * E4), f"énoncé de l'ex. 4 : mercure plus bas sous la section 1, Δh = 10 cm à l'échelle ({merc})")
ok("\\fill[otMuted!65] (-0.15,0.000) rectangle (0.15,1.000);" in FIGS[14] and f"\\fill[otMuted!65] (2.05,0.000) rectangle (2.35,{1.0 + DH * E4 * 1.6:.3f});" in FIGS[14]
   and "\\fill[otInk] (0,1.000) circle" in FIGS[14] and "\\fill[otInk] (2.2,1.000) circle" in FIGS[14],
   "manomètre : A et A′ au même niveau dans le mercure, le mercure plus haut côté col")
f15 = fleches(15)
a1 = [f for f in f15 if proche((f[1] + f[3]) / 2, FIG.X1)]
a2 = [f for f in f15 if proche((f[1] + f[3]) / 2, FIG.X2)]
ok(len(a1) == 3 and len(a2) == 2 and all(proche(f[3] - f[1], V1 / 2.5) for f in a1) and all(proche(f[3] - f[1], V2 / 2.5) for f in a2)
   and all(proche(f[2], f[4]) for f in f15), "vitesses à l'échelle 1 cm pour 2,5 m/s : v₂ = 4 v₁, vers l'aval")


def rayon(x):
    for (xa, ra), (xb_, rb_) in zip(FIG.PROFIL, FIG.PROFIL[1:]):
        if xa <= x <= xb_:
            return (ra + (rb_ - ra) * (x - xa) / (xb_ - xa)) / E4
    return D1 / 2


trace(16, lambda x: (P1 - RHO / 2 * ((QV / (pi * rayon(x) ** 2)) ** 2 - V1 ** 2)) / 1e3, "P(x) le long du tube (Bernoulli)")
point(16, FIG.X1, P1 / 1e3, "pression en 1")
point(16, FIG.X2, (P1 - DP) / 1e3, "pression au col")
trace(17, lambda q: (P1 - 7.5 * RHO * (q / 1e3 / S1) ** 2) / 1e3, "P₂(Q_v)")
point(17, QMAX * 1e3, PSAT / 1e3, "début de la cavitation")
point(17, QV * 1e3, (P1 - DP) / 1e3, "débit mesuré", "otNavy")
ok(f"(axis cs:0.0000,{PSAT / 1e3:.4f}) -- (axis cs:45.0000,{PSAT / 1e3:.4f})" in FIGS[17], "cavitation : seuil P_sat")
# énoncés : aucune réponse dans les figures
for i in (0, 5, 9, 13):
    ok(not re.search(r"\\approx|≈|kPa|L/s|m/s|\\Pi|\\vec|\\sqrt|e\^|tonnes|exponent|Torricelli|tiers|\$F", FIGS[i]), f"figure d'énoncé {noms[i]} : elle donne une réponse")

# ---------------------------------------------------------------- 4. textes des images, forme, FAQ
P.textes_images(
    ["H = 20 m", "L = 50 m", "2,98 bar au fond", "P₀ = 1,01 bar en surface", "environ 1 bar tous les 10 m", "ρgH ≈ 1,96 bar au fond", "F = ρgLH²/2 ≈ 9,8 × 10⁷ N",
     "au tiers de la hauteur d’eau", "V = 10 m³", "8 849 m", "M = 29 g/mol", "T = 288 K", "P₀ = 1,013 bar", "P(z)S = P(z + dz)S + dm g",
     "H = RT/(Mg) ≈ 8,4 km", "0,5 à 5,8 km et 0,35 au sommet", "1 cm pour 40 N", "Π ≈ 120 N", "m_He g ≈ 17 N", "m_max g ≈ 104 N", "D = 1,0 m", "H = 2,0 m",
     "d = 1,0 cm", "P_A = P₀", "P_B = P₀", "v = √(2gh)", "v ≈ 6,3 m/s", "0,49 L/s", "T ≈ 106 min", "au bout de 31 min", "en 75 min", "D₁ = 10 cm", "D₂ = 5,0 cm",
     "Δh = 10 cm", "P₁ − P₂ = (ρ_Hg − ρ)gΔh", "v₁ ≈ 1,3 m/s", "v₂ ≈ 5,1 m/s", "4 fois plus petite", "environ 188 kPa", "≈ 12 kPa", "P₁ = 2,0 bar",
     "10 L/s", "P_sat = 2,3 kPa", "Q_v ≈ 40 L/s"],
    enonces={0: r"\bbar\b|≈|tiers|F =|ρg", 5: r"≈|km\b|exponenti|Π|kg", 9: r"≈|√|m/s|L/s|min", 13: r"≈|kPa|m/s|L/s|v₁|v₂"},
)
ok(approx(PFOND / 1e5, "2,98") and approx(MMAX * G, "104") and approx((P1 - DP) / 1e3, "188") and approx(DP / 1e3, "12") and approx(TM3 / 60, "31"),
   "textes des images : 2,98 bar, 104 N, 188 kPa, 12 kPa, 31 min")

P.forme(questions=(4, 3, 3, 4), nb_liens=3,
        retours=["physique-chimie/formulaire-mecanique-prepa", "physique-chimie/masse-volumique-des-materiaux", "physique-chimie/unites-si-constantes-physiques"],
        commandes=("rho", "Pi", "pi", "vec", "mathcal", "max", "dfrac", "geqslant", "leqslant", "quad", "circ", "cdot", "begin", "end", "int", "ln", "sqrt"))

P.faq(
    [("P = 1,013 × 10⁵ + 1 000 × 9,81 × 30 ≈ 3,96 × 10⁵ Pa", approx((1.013e5 + 1000 * 9.81 * 30) / 1e5, "3,96")),
     ("½ × 1 000 × (6,0² − 2,0²) = 16 000 Pa", 0.5 * 1000 * (6.0 ** 2 - 2.0 ** 2) == 16000),
     ("v = √(2 × 9,81 × 5,0) ≈ 9,9 m/s", approx(sqrt(2 * 9.81 * 5.0), "9,9")),
     ("F = 1 000 × 9,81 × 10 × 4,0²/2 ≈ 7,8 × 10⁵ N", approx(1000 * 9.81 * 10 * 4.0 ** 2 / 2 / 1e5, "7,8")),
     ("½ × 1 000 × (3,0² − 1,0²) = 4 000 Pa", 0.5 * 1000 * (3.0 ** 2 - 1.0 ** 2) == 4000),
     ("v = √(2 × 6 000/1,2) = 100 m/s, soit 360 km/h", sqrt(2 * 6000 / 1.2) == 100 and 100 * 3.6 == 360)],
    deja=["3{,}96", "16\\,000", "9{,}9", "7{,}8 \\times 10^5", "4\\,000", "6\\,000", "360"],
)
P.fin()
