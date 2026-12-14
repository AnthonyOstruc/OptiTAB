# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de thermodynamique : premier et second principe ».

    python -X utf8 contenu/exercices-corriges-physique-superieur/thermodynamique-premier-et-second-principe/verifier.py

1. Registre : chaque formule chiffrée de la page est recalculée ici, à partir
   des seules données de l'énoncé (R, γ, états des gaz), sans reprendre les
   calculs de figures.py ; les expressions littérales (travail isotherme,
   loi de Laplace, rendement, intégrales d'entropie) sont vérifiées avec sympy.
2. Les figures sont tracées avec les mêmes données (comparées ici) : courbes de
   Laplace et isothermes, aires, flèches proportionnelles aux énergies.
3. Les textes des images donnent les bonnes valeurs, sans donner les réponses
   dans les énoncés ; forme, référencement et FAQ (module commun).
"""
import math
import re
import sys
from math import log
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "scripts" / "ressources"))
sys.path.insert(0, str(ICI / "figures"))
from verif_exercices_superieur import VRAI, Page, approx  # noqa: E402
import figures as FIG  # noqa: E402

P = Page(ICI, matiere="physique")
ok = P.ok

# ---------------------------------------------------------------- données de l'énoncé, recalculées ici
R, G = 8.314, 1.4
CV, CP = R / (G - 1), G * R / (G - 1)
# exercice 1
n1, PA, TA, TC = 0.10, 1.0e5, 300.0, 450.0
VA = n1 * R * TA / PA
VB = VA / 2
PB = PA * VA / VB
PC = PB * TC / TA
TD = TC * VA / VB
WAB = n1 * R * TA * log(VA / VB)
QAB = -WAB
DUBC = n1 * CV * (TC - TA)
WCD = -PC * (VA - VB)
DUCD = n1 * CV * (TD - TC)
QCD = n1 * CP * (TD - TC)
W1, Q1 = WAB + 0 + WCD, QAB + DUBC + QCD
DU1 = n1 * CV * (TD - TA)
# exercice 2
P1, T1, V1, a2 = 1.0e5, 293.0, 0.50e-3, 16
n2 = P1 * V1 / (R * T1)
V2 = V1 / a2
T2 = T1 * a2 ** (G - 1)
P2 = P1 * a2 ** G
W2 = n2 * CV * (T2 - T1)
W2b = (P2 * V2 - P1 * V1) / (G - 1)
Wiso = P1 * V1 * log(a2)
# exercice 3
m, c, Ti, T0, Tm = 0.50, 385.0, 373.0, 283.0, 328.0
C = m * c
Q3 = C * (T0 - Ti)
DS3 = C * log(T0 / Ti)
SE3 = Q3 / T0
SC3 = DS3 - SE3
DS31, SE31 = C * log(Tm / Ti), C * (Tm - Ti) / Tm
DS32, SE32 = C * log(T0 / Tm), C * (T0 - Tm) / T0
SC31, SC32 = DS31 - SE31, DS32 - SE32


def sc_paliers(nb):
    """Entropie créée avec nb thermostats de températures régulièrement espacées de Ti à T0 (le dernier est le lac)."""
    ts = [Ti + (T0 - Ti) * k / nb for k in range(nb + 1)]
    return sum(C * log(ts[k + 1] / ts[k]) - C * (ts[k + 1] - ts[k]) / ts[k + 1] for k in range(nb))


# exercice 4
q1, t1, v1, a4, t3 = 1.0e5, 300.0, 0.50e-3, 9, 2000.0
n4 = q1 * v1 / (R * t1)
t2 = t1 * a4 ** (G - 1)
t4 = t3 * a4 ** (1 - G)
p2 = q1 * a4 ** G
p3 = q1 * a4 * t3 / t1
p4 = q1 * t4 / t1
ncv = n4 * CV
Q23, Q41 = ncv * (t3 - t2), ncv * (t1 - t4)
W4 = -(Q23 + Q41)
eta = -W4 / Q23
DS23 = ncv * log(t3 / t2)

# ---------------------------------------------------------------- identités littérales (sympy)
Vs, Vi, Vf, nn, RR, TT, gg, aa, T1s, T4s, Cs, Tis, T0s = sp.symbols("V V_i V_f n R T gamma a T_1 T_4 C T_i T_0", positive=True)
ISO = sp.simplify(-sp.integrate(nn * RR * TT / Vs, (Vs, Vi, Vf)) - nn * RR * TT * sp.log(Vi / Vf)) == 0
LAPLACE_W = sp.simplify(-sp.integrate(Vi ** gg / Vs ** gg, (Vs, Vi, Vf)).subs(gg, sp.Rational(7, 5))
                        - ((Vi ** sp.Rational(7, 5) / Vf ** sp.Rational(7, 5)) * Vf - Vi) / sp.Rational(2, 5)) == 0
ETA = sp.simplify(1 + (T1s - T4s) / (T4s * aa ** (gg - 1) - T1s * aa ** (gg - 1)) - (1 - aa ** (1 - gg))) == 0
INT_S = sp.simplify(sp.integrate(Cs / TT, (TT, Tis, T0s)) - Cs * sp.log(T0s / Tis)) == 0
# le travail adiabatique (P₂V₂ − P₁V₁)/(γ − 1) est bien nC_V(T₂ − T₁) ; Mayer
ADIA = abs(W2b - W2) < 1e-9 and abs(CP - CV - R) < 1e-12 and abs(CP / CV - G) < 1e-12

# ---------------------------------------------------------------- 1. registre
REG = {
    # exercice 1, bloc du travail isotherme
    r"\begin{aligned} W_{AB} &= -\int_{V_A}^{V_B} \frac{nRT_A}{V}\,\mathrm{d}V \\ &= nRT_A \ln\frac{V_A}{V_B} = nRT_A \ln 2 \\ &= 0{,}10 \times 8{,}314 \times 300 \times \ln 2 \\ &\approx 173\,\mathrm{J} \end{aligned}":
        ISO and VA / VB == 2 and abs(0.10 * 8.314 * 300 * log(2) - WAB) < 1e-9 and approx(WAB, "173"),
    r"\begin{aligned} W &= W_{AB} + W_{BC} + W_{CD} \\ &\approx 173 + 0 - 374 = -201\,\mathrm{J} \\ Q &= Q_{AB} + Q_{BC} + Q_{CD} \\ &\approx -173 + 312 + 1\,309 = 1\,448\,\mathrm{J} \end{aligned}":
        173 + 0 - 374 == -201 and approx(W1, "-201") and -173 + 312 + 1309 == 1448 and approx(Q1, "1448"),
    r"\begin{aligned} T_2 &= T_1 \left(\frac{V_1}{V_2}\right)^{\gamma - 1} = 293 \times 16^{0{,}4} \\ &\approx 293 \times 3{,}03 \approx 888\,\mathrm{K} \end{aligned}":
        approx(16 ** 0.4, "3,03") and approx(T2, "888") and approx(293 * 3.03, "888"),
    r"\begin{aligned} Q_{23} &= \frac{T_3 - T_2}{2{,}4} \approx \frac{1\,277{,}5}{2{,}4} \approx 532\,\mathrm{J} \\ Q_{41} &= \frac{T_1 - T_4}{2{,}4} \approx \frac{-530{,}5}{2{,}4} \approx -221\,\mathrm{J} \end{aligned}":
        abs(ncv - 1 / 2.4) < 1e-12 and approx(t3 - t2, "1277,5") and approx(Q23, "532") and approx(1277.5 / 2.4, "532")
        and approx(t1 - t4, "-530,5") and approx(Q41, "-221") and approx(-530.5 / 2.4, "-221"),
    r"\begin{aligned} \eta &= 1 + \frac{T_1 - T_4}{T_3 - T_2} \\ &= 1 - \frac{T_4 - T_1}{a^{\gamma - 1}\,(T_4 - T_1)} \\ &= 1 - a^{1 - \gamma} \end{aligned}":
        ETA and abs(1 + (t1 - t4) / (t3 - t2) - (1 - a4 ** (1 - G))) < 1e-12,
    # rappel
    r"R = 8{,}314\,\mathrm{J\,mol^{-1}\,K^{-1}}": R == 8.314,
    r"\gamma = \dfrac{C_{P,m}}{C_{V,m}} = 1{,}4": ADIA,
    r"C_{V,m} = \dfrac{R}{\gamma - 1} \approx 20{,}8\,\mathrm{J\,mol^{-1}\,K^{-1}}": approx(CV, "20,8"),
    r"C_{P,m} = \dfrac{\gamma R}{\gamma - 1} \approx 29{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}": approx(CP, "29,1"),
    r"S_{\text{éch}} = \dfrac{Q}{T_0}": VRAI,
    r"S_{\text{c}} \geqslant 0": SC3 > 0 and SC31 > 0 and SC32 > 0 and all(sc_paliers(k) > 0 for k in range(1, 50)),
    # exercice 1
    r"n = 0{,}10\,\mathrm{mol}": n1 == 0.10 == FIG.EX1_N,
    r"\gamma = 1{,}4": G == FIG.GAMMA == 1.4,
    r"P_A = 1{,}0\,\mathrm{bar}": PA == FIG.EX1_PA == 1.0e5,
    r"T_A = 300\,\mathrm{K}": TA == FIG.EX1_TA == 300,
    r"V_B = \dfrac{V_A}{2}": FIG.EX1_VB == FIG.EX1_VA / 2,
    r"T_C = 450\,\mathrm{K}": TC == FIG.EX1_TC == 450,
    r"\Delta U = 0": VRAI,
    r"\begin{aligned} V_A &= \frac{nRT_A}{P_A} \\ &= \frac{0{,}10 \times 8{,}314 \times 300}{1{,}0 \times 10^5} \\ &\approx 2{,}49 \times 10^{-3}\,\mathrm{m^3} \end{aligned}":
        approx(VA * 1e3, "2,49") and abs(FIG.EX1_VA - VA) < 1e-15,
    r"P_B = P_A \dfrac{V_A}{V_B} = 2{,}0\,\mathrm{bar}": abs(PB - 2.0e5) < 1e-6,
    r"\Delta U_{AB} = 0": VRAI,
    r"Q_{AB} = -W_{AB} \approx -173\,\mathrm{J}": approx(QAB, "-173"),
    r"V_A \approx 2{,}49\,\mathrm{L}": approx(VA * 1e3, "2,49"),
    r"P_B = 2{,}0\,\mathrm{bar}": abs(PB - 2.0e5) < 1e-6,
    r"W_{AB} \approx 173\,\mathrm{J}": approx(WAB, "173"),
    r"Q_{AB} \approx -173\,\mathrm{J}": approx(QAB, "-173"),
    r"Q = 0": VRAI,
    r"T_B = T_A = 300\,\mathrm{K}": TA == 300,
    r"P_C = P_B \dfrac{T_C}{T_B} = 2{,}0 \times \dfrac{450}{300} = 3{,}0\,\mathrm{bar}": abs(PC - 3.0e5) < 1e-6 and 2.0 * 450 / 300 == 3.0,
    r"W_{BC} = 0": VRAI,
    r"\mathrm{d}V = 0": VRAI,
    r"\begin{aligned} \Delta U_{BC} &= n C_{V,m} (T_C - T_B) \\ &= 0{,}10 \times 20{,}785 \times 150 \\ &\approx 312\,\mathrm{J} \end{aligned}":
        approx(CV, "20,785") and TC - TA == 150 and approx(DUBC, "312"),
    r"Q_{BC} = \Delta U_{BC} \approx 312\,\mathrm{J}": approx(DUBC, "312"),
    r"P_C = 3{,}0\,\mathrm{bar}": abs(PC - 3.0e5) < 1e-6,
    r"C_{P,m} \approx 29{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}": approx(CP, "29,1") and approx(n1 * CP * 150, "436"),
    r"T_D = T_C \dfrac{V_D}{V_C} = 450 \times 2 = 900\,\mathrm{K}": abs(TD - 900) < 1e-9,
    r"\begin{aligned} W_{CD} &= -P_C (V_D - V_C) \\ &= -3{,}0 \times 10^5 \times 1{,}247 \times 10^{-3} \\ &\approx -374\,\mathrm{J} \end{aligned}":
        approx((VA - VB) * 1e3, "1,247") and approx(WCD, "-374") and approx(-3.0e5 * 1.247e-3, "-374"),
    r"\begin{aligned} \Delta U_{CD} &= n C_{V,m} (T_D - T_C) \\ &= 2{,}0785 \times 450 \approx 935\,\mathrm{J} \\ Q_{CD} &= n C_{P,m} (T_D - T_C) \\ &= 2{,}9099 \times 450 \approx 1\,309\,\mathrm{J} \end{aligned}": (approx(n1 * CV, "2,0785") and approx(DUCD, "935")) and (approx(n1 * CP, "2,9099") and approx(QCD, "1309")),
    r"W_{CD} + Q_{CD} \approx -374 + 1\,309 = 935\,\mathrm{J}": -374 + 1309 == 935 and approx(WCD + QCD, "935") and abs(WCD + QCD - DUCD) < 1e-9,
    r"T_D = 900\,\mathrm{K}": abs(TD - 900) < 1e-9,
    r"W_{CD} \approx -374\,\mathrm{J}": approx(WCD, "-374"),
    r"\Delta U_{CD} \approx 935\,\mathrm{J}": approx(DUCD, "935"),
    r"Q_{CD} \approx 1\,309\,\mathrm{J}": approx(QCD, "1309"),
    r"\Delta V > 0": VA - VB > 0,
    r"W_{CD} < 0": WCD < 0,
    r"W_{CD} = +374\,\mathrm{J}": VRAI,
    r"\Delta U_{CD} \approx 1\,684\,\mathrm{J}": approx(-WCD + QCD, "1684"),
    r"n C_{V,m}\,\Delta T \approx 935\,\mathrm{J}": approx(DUCD, "935"),
    r"\Delta U = W + Q \approx 1\,247\,\mathrm{J}": approx(W1 + Q1, "1247") and abs(W1 + Q1 - DU1) < 1e-9,
    r"W' = 0": VRAI,
    r"\begin{aligned} Q' &= \Delta U = n C_{V,m} (T_D - T_A) \\ &= 2{,}0785 \times 600 \approx 1\,247\,\mathrm{J} \end{aligned}": abs(TD - TA - 600) < 1e-9 and approx(DU1, "1247"),
    r"W \approx -201\,\mathrm{J}": approx(W1, "-201"),
    r"Q \approx 1\,448\,\mathrm{J}": approx(Q1, "1448"),
    r"Q' \approx 1\,247\,\mathrm{J}": approx(DU1, "1247"),
    r"\Delta U \approx 1\,247\,\mathrm{J}": approx(DU1, "1247"),
    # exercice 2
    r"P_1 = 1{,}0\,\mathrm{bar}": P1 == q1 == FIG.EX2_P1 == FIG.EX4_P1 == 1.0e5,
    r"T_1 = 293\,\mathrm{K}": T1 == FIG.EX2_T1 == 293,
    r"V_1 = 0{,}50\,\mathrm{L}": V1 == v1 == FIG.EX2_V1 == FIG.EX4_V1 == 0.50e-3,
    r"V_2 = \dfrac{V_1}{16}": FIG.EX2_A == a2 == 16,
    r"a = \dfrac{V_1}{V_2} = 16": V1 / V2 == 16,
    r"T_2 V_2^{\gamma - 1} = T_1 V_1^{\gamma - 1}": abs(T2 * V2 ** (G - 1) - T1 * V1 ** (G - 1)) < 1e-9,
    r"\begin{aligned} P_2 &= P_1 \left(\frac{V_1}{V_2}\right)^{\gamma} = 1{,}0 \times 16^{1{,}4} \\ &\approx 48{,}5\,\mathrm{bar} \end{aligned}": approx(P2 / 1e5, "48,5"),
    r"\dfrac{P_2}{P_1} = \dfrac{V_1}{V_2} \times \dfrac{T_2}{T_1} \approx 16 \times 3{,}03 \approx 48{,}5":
        abs(P2 / P1 - (V1 / V2) * (T2 / T1)) < 1e-9 and approx(16 * 3.03, "48,5") and approx(P2 / P1, "48,5"),
    r"T_2 \approx 888\,\mathrm{K}": approx(T2, "888") and approx(T2 - 273.15, "615"),
    r"P_2 \approx 48{,}5\,\mathrm{bar}": approx(P2 / 1e5, "48,5"),
    r"20 \times 16^{0{,}4} \approx 61\,{}^\circ\mathrm{C}": approx(20 * 16 ** 0.4, "61"),
    r"W = \Delta U = n C_{V,m} (T_2 - T_1)": VRAI,
    r"P = P_1 \left(\dfrac{V_1}{V}\right)^{\gamma}": VRAI,
    r"W = \dfrac{P_2 V_2 - P_1 V_1}{\gamma - 1}": LAPLACE_W and abs(W2b - W2) < 1e-9,
    r"\begin{aligned} n &= \frac{P_1 V_1}{R T_1} \\ &= \frac{1{,}0 \times 10^5 \times 0{,}50 \times 10^{-3}}{8{,}314 \times 293} \\ &\approx 2{,}05 \times 10^{-2}\,\mathrm{mol} \end{aligned}": approx(n2 * 100, "2,05"),
    r"\begin{aligned} W &= n C_{V,m} (T_2 - T_1) \\ &\approx 2{,}05 \times 10^{-2} \times 20{,}8 \times 595 \\ &\approx 254\,\mathrm{J} \end{aligned}":
        approx(T2 - T1, "595") and approx(W2, "254") and approx(2.05e-2 * 20.8 * 595, "254"),
    r"\begin{aligned} P_2 V_2 &= 48{,}5 \times 10^5 \times \frac{0{,}50 \times 10^{-3}}{16} \\ &\approx 151{,}6\,\mathrm{J} \end{aligned}": approx(P2 * V2, "151,6") and approx(48.5e5 * 0.5e-3 / 16, "151,6"),
    r"P_1 V_1 = 50\,\mathrm{J}": abs(P1 * V1 - 50) < 1e-9,
    r"W = \dfrac{151{,}6 - 50}{0{,}4} \approx 254\,\mathrm{J}": approx((151.6 - 50) / 0.4, "254") and approx(W2b, "254"),
    r"n \approx 2{,}05 \times 10^{-2}\,\mathrm{mol}": approx(n2 * 100, "2,05"),
    r"W \approx 254\,\mathrm{J}": approx(W2, "254"),
    r"W = P_1 (V_1 - V_2) \approx 47\,\mathrm{J}": approx(P1 * (V1 - V2), "47") and W2 / (P1 * (V1 - V2)) > 5,
    r"W_{\text{iso}} = nRT_1 \ln\dfrac{V_1}{V_2} = P_1 V_1 \ln a": ISO and abs(n2 * R * T1 - P1 * V1) < 1e-9,
    r"P_2' = P_1 \dfrac{V_1}{V_2} = 16\,\mathrm{bar}": P1 * V1 / V2 == 16e5 and 2.9 < P2 / 16e5 < 3.1,
    r"\begin{aligned} W_{\text{iso}} &= P_1 V_1 \ln 16 = 50 \times \ln 16 \\ &\approx 139\,\mathrm{J} \end{aligned}": approx(Wiso, "139") and abs(50 * log(16) - Wiso) < 1e-9,
    r"P_2' = 16\,\mathrm{bar}": P1 * V1 / V2 == 16e5,
    r"W_{\text{iso}} \approx 139\,\mathrm{J}": approx(Wiso, "139") and Wiso < W2,
    # exercice 3
    r"m = 0{,}50\,\mathrm{kg}": m == FIG.EX3_M,
    r"c = 385\,\mathrm{J\,kg^{-1}\,K^{-1}}": c == FIG.EX3_C,
    r"T_i = 373\,\mathrm{K}": Ti == FIG.EX3_TI and approx(Ti - 273.15, "100"),
    r"T_0 = 283\,\mathrm{K}": T0 == FIG.EX3_T0 and approx(T0 - 273.15, "10"),
    r"T_m = 328\,\mathrm{K}": Tm == (Ti + T0) / 2,
    r"W = 0": VRAI,
    r"T_f = T_0": VRAI,
    r"C = mc = 0{,}50 \times 385 = 192{,}5\,\mathrm{J\,K^{-1}}": C == 192.5 == FIG.EX3_CAP,
    r"\begin{aligned} Q &= C (T_0 - T_i) \\ &= 192{,}5 \times (283 - 373) \\ &= -17\,325\,\mathrm{J} \end{aligned}": Q3 == -17325 == FIG.EX3_Q,
    r"Q \approx -17{,}3\,\mathrm{kJ}": approx(Q3 / 1e3, "-17,3"),
    r"Q = +17\,325\,\mathrm{J}": VRAI,
    r"\Delta S = \displaystyle\int_{T_i}^{T_0} \frac{C\,\mathrm{d}T}{T} = C \ln\frac{T_0}{T_i}": INT_S,
    r"\begin{aligned} \Delta S &= 192{,}5 \times \ln\frac{283}{373} \\ &\approx 192{,}5 \times (-0{,}27613) \\ &\approx -53{,}16\,\mathrm{J\,K^{-1}} \end{aligned}":
        approx(log(283 / 373), "-0,27613") and approx(DS3, "-53,16") and approx(192.5 * -0.27613, "-53,16"),
    r"\Delta S \approx -53{,}16\,\mathrm{J\,K^{-1}}": approx(DS3, "-53,16") and abs(FIG.EX3_DS - DS3) < 1e-12,
    r"\Delta S = \dfrac{Q}{T_0}": VRAI,
    r"S_{\text{éch}} = \dfrac{-17\,325}{283} \approx -61{,}22\,\mathrm{J\,K^{-1}}": approx(SE3, "-61,22") and abs(FIG.EX3_SE - SE3) < 1e-12,
    r"\begin{aligned} S_{\text{c}} &= \Delta S - S_{\text{éch}} \\ &\approx -53{,}16 + 61{,}22 \\ &= 8{,}06\,\mathrm{J\,K^{-1}} \end{aligned}": approx(-53.16 + 61.22, "8,06") and approx(SC3, "8,06"),
    r"S_{\text{éch}} \approx -61{,}22\,\mathrm{J\,K^{-1}}": approx(SE3, "-61,22"),
    r"S_{\text{c}} \approx 8{,}06\,\mathrm{J\,K^{-1}} > 0": approx(SC3, "8,06") and SC3 > 0,
    r"-53{,}16 - 61{,}22 = -114{,}38": approx(-53.16 - 61.22, "-114,38"),
    r"\begin{aligned} \Delta S_1 &= 192{,}5 \ln\frac{328}{373} \\ &\approx -24{,}75\,\mathrm{J\,K^{-1}} \\ S_{\text{éch},1} &= \frac{192{,}5 \times (328 - 373)}{328} \\ &\approx -26{,}41\,\mathrm{J\,K^{-1}} \end{aligned}": (approx(DS31, "-24,75")) and (approx(SE31, "-26,41")),
    r"S_{\text{c},1} \approx 1{,}66\,\mathrm{J\,K^{-1}}": approx(SC31, "1,66"),
    r"\begin{aligned} \Delta S_2 &= 192{,}5 \ln\frac{283}{328} \\ &\approx -28{,}41\,\mathrm{J\,K^{-1}} \\ S_{\text{éch},2} &= \frac{192{,}5 \times (283 - 328)}{283} \\ &\approx -30{,}61\,\mathrm{J\,K^{-1}} \end{aligned}": (approx(DS32, "-28,41")) and (approx(SE32, "-30,61")),
    r"S_{\text{c},2} \approx 2{,}20\,\mathrm{J\,K^{-1}}": approx(SC32, "2,20"),
    r"S_{\text{c}} = S_{\text{c},1} + S_{\text{c},2} \approx 3{,}86\,\mathrm{J\,K^{-1}}": approx(SC31 + SC32, "3,86") and abs(SC31 + SC32 - sc_paliers(2)) < 1e-9 and SC31 + SC32 < SC3 / 2,
    r"-24{,}75 - 28{,}41 = -53{,}16\,\mathrm{J\,K^{-1}}": approx(-24.75 - 28.41, "-53,16") and abs(DS31 + DS32 - DS3) < 1e-9,
    r"N = 3": approx(sc_paliers(3), "2,54") and approx(sc_paliers(5), "1,50") and approx(sc_paliers(10), "0,75") and sc_paliers(1000) < 0.01,
    r"S_{\text{c}} \approx 3{,}86\,\mathrm{J\,K^{-1}}": approx(sc_paliers(2), "3,86"),
    r"S_{\text{c}} \approx 8{,}06\,\mathrm{J\,K^{-1}}": approx(sc_paliers(1), "8,06"),
    # exercice 4
    r"V_2 = \dfrac{V_1}{a}": abs(FIG.EX4_V2 - v1 / a4) < 1e-18,
    r"a = 9": a4 == FIG.EX4_A == 9,
    r"T_1 = 300\,\mathrm{K}": t1 == FIG.EX4_T1 == 300,
    r"T_3 = 2\,000\,\mathrm{K}": t3 == FIG.EX4_T3 == 2000,
    r"\eta = 1 - a^{1 - \gamma}": ETA,
    r"\begin{aligned} n &= \frac{P_1 V_1}{R T_1} \\ &= \frac{1{,}0 \times 10^5 \times 0{,}50 \times 10^{-3}}{8{,}314 \times 300} \\ &\approx 2{,}00 \times 10^{-2}\,\mathrm{mol} \end{aligned}": approx(n4 * 100, "2,00"),
    r"\begin{aligned} T_2 &= T_1\,a^{\gamma - 1} = 300 \times 9^{0{,}4} \\ &\approx 300 \times 2{,}4082 \approx 722\,\mathrm{K} \end{aligned}": approx(9 ** 0.4, "2,4082") and approx(t2, "722") and approx(300 * 2.4082, "722"),
    r"T_4 = T_3\,a^{1 - \gamma} = \dfrac{2\,000}{2{,}4082} \approx 830\,\mathrm{K}": approx(t4, "830") and approx(2000 / 2.4082, "830"),
    r"P_2 = P_1\,a^\gamma = 1{,}0 \times 9^{1{,}4} \approx 21{,}7\,\mathrm{bar}": approx(p2 / 1e5, "21,7"),
    r"P_3 = P_1 \times 9 \times \dfrac{2\,000}{300} = 60\,\mathrm{bar}": abs(p3 - 60e5) < 1e-6 and abs(p3 - p2 * t3 / t2) < 1e-6,
    r"P_4 = P_1 \dfrac{T_4}{T_1} \approx 2{,}77\,\mathrm{bar}": approx(p4 / 1e5, "2,77") and abs(p4 - p3 * a4 ** (-G)) < 1e-6,
    r"n \approx 2{,}00 \times 10^{-2}\,\mathrm{mol}": approx(n4 * 100, "2,00"),
    r"T_2 \approx 722\,\mathrm{K}": approx(t2, "722"),
    r"T_4 \approx 830\,\mathrm{K}": approx(t4, "830"),
    r"P_2 \approx 21{,}7\,\mathrm{bar}": approx(p2 / 1e5, "21,7"),
    r"P_3 = 60\,\mathrm{bar}": abs(p3 - 60e5) < 1e-6,
    r"P_4 \approx 2{,}77\,\mathrm{bar}": approx(p4 / 1e5, "2,77"),
    r"T_3 = T_2\,a^{\gamma - 1}": approx(t2 * a4 ** (G - 1), "1740"),
    r"\Delta U_{\text{cycle}} = 0": VRAI,
    r"W + Q_{23} + Q_{41} = 0": abs(W4 + Q23 + Q41) < 1e-12,
    r"\begin{aligned} n C_{V,m} &= \frac{P_1 V_1}{T_1 (\gamma - 1)} = \frac{50}{120}\,\mathrm{J\,K^{-1}} \\ &= \frac{1}{2{,}4}\,\mathrm{J\,K^{-1}} \end{aligned}": abs(ncv - 50 / 120) < 1e-12 and 50 / 120 == 1 / 2.4,
    r"\begin{aligned} W &= -(Q_{23} + Q_{41}) \\ &\approx -(532 - 221) = -311\,\mathrm{J} \end{aligned}": -(532 - 221) == -311 and approx(W4, "-311"),
    r"311 \times 25 \approx 7{,}8 \times 10^3\,\mathrm{W}": approx(-W4 * 25 / 1e3, "7,8") and 25 * 2 * 60 == 3000,
    r"Q_{23} \approx 532\,\mathrm{J}": approx(Q23, "532"),
    r"Q_{41} \approx -221\,\mathrm{J}": approx(Q41, "-221"),
    r"W \approx -311\,\mathrm{J}": approx(W4, "-311"),
    r"532 + 221 = 753\,\mathrm{J}": 532 + 221 == 753,
    r"\eta = \dfrac{-W}{Q_{23}} = 1 + \dfrac{Q_{41}}{Q_{23}}": abs(-W4 / Q23 - (1 + Q41 / Q23)) < 1e-12,
    r"T_3 = T_4\,a^{\gamma - 1}": abs(t3 - t4 * a4 ** (G - 1)) < 1e-9,
    r"T_2 = T_1\,a^{\gamma - 1}": abs(t2 - t1 * a4 ** (G - 1)) < 1e-9,
    r"T_3 - T_2 = a^{\gamma - 1}(T_4 - T_1)": abs(t3 - t2 - a4 ** (G - 1) * (t4 - t1)) < 1e-9,
    r"\eta = 1 - 9^{-0{,}4} \approx 1 - 0{,}415 = 0{,}585": approx(9 ** -0.4, "0,415") and approx(eta, "0,585") and abs(1 - 0.415 - 0.585) < 1e-12,
    r"\dfrac{311}{532} \approx 0{,}585": approx(311 / 532, "0,585"),
    r"\eta_C = 1 - \dfrac{T_1}{T_3} = 1 - \dfrac{300}{2\,000} = 0{,}85": 1 - 300 / 2000 == 0.85,
    r"\eta = 1 - a^{1 - \gamma} \approx 58{,}5\,\%": approx(100 * eta, "58,5") and abs(eta - FIG.EX4_ETA) < 1e-12,
    r"\eta_C = 85\,\%": approx(100 * (1 - t1 / t3), "85") and eta < 1 - t1 / t3,
    r"\dfrac{|Q_{41}|}{Q_{23}} \approx 0{,}415": approx(-Q41 / Q23, "0,415"),
    r"1 - 0{,}415 = 0{,}585": abs(1 - 0.415 - 0.585) < 1e-12,
    r"\Delta S_{\text{cycle}} = 0": abs(DS23 + ncv * log(t1 / t4)) < 1e-12,
    r"S_{\text{éch}} = \dfrac{Q_{23}}{T_3} + \dfrac{Q_{41}}{T_1}": VRAI,
    r"\begin{aligned} S_{\text{éch}} &\approx \frac{532}{2\,000} + \frac{-221}{300} \\ &\approx 0{,}266 - 0{,}737 \\ &= -0{,}471\,\mathrm{J\,K^{-1}} \end{aligned}":
        approx(Q23 / t3, "0,266") and approx(-Q41 / t1, "0,737") and approx(Q23 / t3 + Q41 / t1, "-0,471") and abs(0.266 - 0.737 + 0.471) < 1e-12,
    r"S_{\text{c}} \approx 0{,}47\,\mathrm{J\,K^{-1}} > 0": approx(-(Q23 / t3 + Q41 / t1), "0,47"),
    r"\Delta S_{23} = \dfrac{1}{2{,}4} \ln\dfrac{2\,000}{722{,}5} \approx 0{,}424\,\mathrm{J\,K^{-1}}":
        approx(t2, "722,5") and approx(log(2000 / 722.5) / 2.4, "0,424") and approx(DS23, "0,424") and abs(DS23 - FIG.EX4_DS) < 1e-12,
    r"|W| \approx 311\,\mathrm{J}": approx(-W4, "311"),
    r"1\,700 \times 0{,}424 \approx 721\,\mathrm{J}": approx(1700 * 0.424, "721") and approx((t3 - t1) * DS23, "721"),
    r"S_{\text{c}} \approx 0{,}47\,\mathrm{J\,K^{-1}}": approx(-(Q23 / t3 + Q41 / t1), "0,47"),
    r"S_{\text{c}} = 0": VRAI,
}
P.registre(REG)

# ---------------------------------------------------------------- 2. phrases et résultats clés
for frag in (
    "soit environ $615\\,{}^\\circ\\mathrm{C}$",
    "Avec $N$ bassins de températures régulièrement espacées, l’entropie créée vaut environ $2{,}54$, $1{,}50$ et $0{,}75\\,\\mathrm{J\\,K^{-1}}$ pour $N = 3$, $5$ et $10$",
    "À $25$ cycles par seconde, soit un cycle tous les deux tours à $3\\,000$ tours par minute",
    "Le moteur fournit $311\\,\\mathrm{J}$ par cycle",
    "$1{,}0$ à $48{,}5\\,\\mathrm{bar}$",
    "$Q_{23} \\approx 532\\,\\mathrm{J}$, $Q_{41} \\approx -221\\,\\mathrm{J}$ et $W \\approx -311\\,\\mathrm{J}$ par cycle ; un cylindre développe environ $7{,}8\\,\\mathrm{kW}$",
    "le gaz passe de $722\\,\\mathrm{K}$ à $2\\,000\\,\\mathrm{K}$ au contact d’une source à $2\\,000\\,\\mathrm{K}$",
    "trois fois moins qu’en compression rapide",
    "plus de cinq fois moins que la bonne valeur",
    "on trouverait $436\\,\\mathrm{J}$ au lieu de $312\\,\\mathrm{J}$",
    "moins de la moitié de $8{,}06\\,\\mathrm{J\\,K^{-1}}$",
    "la chaleur reçue vaut $1\\,448\\,\\mathrm{J}$ ou $1\\,247\\,\\mathrm{J}$ selon le chemin suivi",
):
    P.ecrit(frag)
ok(approx(7.8e3 / 1e3, "7,8") and approx(-W4 * 25 / 1e3, "7,8"), "puissance 7,8 kW")
ok(abs(T2 / T1 - 16 ** 0.4) < 1e-12 and P2 / 16e5 < 3.1, "trois fois moins")

# ---------------------------------------------------------------- 3. figures (mêmes données, géométrie)
ok(abs(FIG.CV - CV) < 1e-12 and abs(FIG.CP - CP) < 1e-12 and FIG.R == R, "figures : R, C_V, C_P")
for nom, v_fig, v in (("V_A", FIG.EX1_VA, VA), ("P_C", FIG.EX1_PC, PC), ("T_D", FIG.EX1_TD, TD), ("W_AB", FIG.EX1_W["AB"], WAB),
                      ("W_CD", FIG.EX1_W["CD"], WCD), ("Q_BC", FIG.EX1_Q["BC"], DUBC), ("Q_CD", FIG.EX1_Q["CD"], QCD),
                      ("n (ex. 2)", FIG.EX2_N, n2), ("T₂ (ex. 2)", FIG.EX2_T2, T2), ("P₂ (ex. 2)", FIG.EX2_P2, P2), ("W (ex. 2)", FIG.EX2_W, W2),
                      ("W iso", FIG.EX2_WISO, Wiso), ("T₂ (ex. 4)", FIG.EX4_T2, t2), ("T₄", FIG.EX4_T4, t4), ("P₃", FIG.EX4_P3, p3),
                      ("P₄", FIG.EX4_P4, p4), ("Q₂₃", FIG.EX4_Q23, Q23), ("Q₄₁", FIG.EX4_Q41, Q41), ("W (ex. 4)", FIG.EX4_W, W4)):
    ok(abs(v_fig - v) <= 1e-9 * max(1, abs(v)), f"figures : {nom} ({v_fig} au lieu de {v})")
ok(list(FIG.EX3_N) == [1, 2, 3, 5, 10] and all(abs(FIG.ex3_s_creee(k) - sc_paliers(k)) < 1e-12 for k in FIG.EX3_N), "figures : entropie créée selon le nombre de lacs")
# courbes : l'isotherme de l'ex. 1 passe par A et B, l'adiabatique de l'ex. 2 par 1 et 2, celles de l'ex. 4 par 1, 2, 3, 4
ok(abs(FIG.iso1(VA * 1e3) - 1) < 1e-12 and abs(FIG.iso1(VB * 1e3) - 2) < 1e-12, "figures : isotherme par A et B")
ok(abs(FIG.adia2(V1 * 1e3) - 1) < 1e-12 and abs(FIG.adia2(V2 * 1e3) - P2 / 1e5) < 1e-9 and abs(FIG.iso2(V2 * 1e3) - 16) < 1e-9, "figures : adiabatique et isotherme de l'ex. 2")
ok(abs(FIG.adia_bas(v1 * 1e3) - 1) < 1e-12 and abs(FIG.adia_bas(v1 / a4 * 1e3) - p2 / 1e5) < 1e-9
   and abs(FIG.adia_haut(v1 / a4 * 1e3) - p3 / 1e5) < 1e-9 and abs(FIG.adia_haut(v1 * 1e3) - p4 / 1e5) < 1e-9, "figures : adiabatiques du cycle")
for v in (0.1, 0.2, 0.3, 0.4):
    ok(FIG.adia2(v) > FIG.iso2(v), f"figures : l'adiabatique au-dessus de l'isotherme en V = {v} L")


def nombres(nom):
    return [float(x) for x in re.findall(r"-?\d+\.\d+", FIG.FIGURES[nom])]


noms = [f["nom"] for f in P.info["figures"]]
# isochore et isobare de l'ex. 1 : segments aux bonnes coordonnées (litres, bars)
tikz_isochore = FIG.FIGURES[noms[2]]
ok(f"(axis cs:{VB * 1e3:.4f},2) -- (axis cs:{VB * 1e3:.4f},3)" in tikz_isochore, "figure isochore : de (1,25 L ; 2 bar) à (1,25 L ; 3 bar)")
tikz_isobare = FIG.FIGURES[noms[3]]
ok(f"(axis cs:{VB * 1e3:.4f},0) rectangle (axis cs:{VA * 1e3:.4f},3)" in tikz_isobare, "figure isobare : rectangle de travail sous 3 bar")
ok(f"(axis cs:{VA * 1e3:.4f},1) -- (axis cs:{VA * 1e3:.4f},3)" in FIG.FIGURES[noms[4]], "figure des chemins : chemin direct de A à D")
# cylindre : les deux volumes de gaz dans le rapport 16
gaz = [float(x) for x in re.findall(r"\\fill\[otSky\] \(0,[\d.]+\) rectangle \(([\d.]+),", FIG.FIGURES[noms[5]])]
ok(len(gaz) == 2 and abs(gaz[0] / gaz[1] - 16) < 1e-3, f"figure du cylindre : volumes dans le rapport 16 ({gaz})")
tiges = re.findall(r"\\fill\[otMuted\] \(([\d.]+),[\d.]+\) rectangle \(([\d.]+),", FIG.FIGURES[noms[5]])
longueurs = sorted({round(float(b) - float(a), 3) for a, b in tiges})
ok(len(tiges) == 4 and longueurs == [0.22, 1.4], f"figure du cylindre : deux pistons de 0,22 cm et une tige rigide de même longueur avant et après ({longueurs})")
# bilan : largeurs des flèches proportionnelles aux énergies, et 532 = 311 + 221
k = 0.0045
ok(abs(k * Q23 - (k * (-W4) + k * (-Q41))) < 1e-12, "figure du bilan : conservation de l'énergie")
tikz_bilan = FIG.FIGURES[noms[16]]
ok(f"(0.5,0) rectangle (2.72,{k * Q23:.4f})" in tikz_bilan and f"(5.0,{k * -W4:.4f}) rectangle (6.9,{k * Q23:.4f})" in tikz_bilan
   and f"(3.3,-0.3) rectangle ({3.3 + k * -W4:.4f},-1.55)" in tikz_bilan, "figure du bilan : largeurs 532, 221 et 311 J à la même échelle")
# diagramme entropique : arcs d'exponentielle et rectangle de Carnot
tikz_ts = FIG.FIGURES[noms[18]]
ok(f"(axis cs:0,300) rectangle (axis cs:{DS23:.4f},2000)" in tikz_ts, "figure T-S : rectangle de Carnot de 300 à 2 000 K")
ok(f"(axis cs:{DS23:.4f},{t4:.4f}) -- (axis cs:{DS23:.4f},2000)" in tikz_ts, "figure T-S : détente adiabatique verticale de 2 000 à 830 K")
ok(f"(axis cs:0,300) -- (axis cs:0,{t2:.4f})" in tikz_ts, "figure T-S : compression adiabatique verticale de 300 à 722 K")
ok("\\guides{9}{0.5848}" in FIG.FIGURES[noms[17]] and approx(eta, "0,5848"), "figure du rendement : point a = 9")
# entropie : rectangle C/T₀ entre 283 et 373 K, aire sous C/T
ok(f"(axis cs:373,{C / 283:.4f})" in FIG.FIGURES[noms[12]], "figure de l'entropie créée : hauteur C/T₀")
aire = sum(C / (283 + 90 * (i + 0.5) / 20000) * 90 / 20000 for i in range(20000))
ok(abs(aire + DS3) < 1e-6 and abs(C / 283 * 90 + SE3) < 1e-9, "figures : aires 53,16 et 61,22 J/K")

# chaque courbe tracée, recalculée point par point (V en litres, P en bars)
def courbes(nom):
    return [[(float(x), float(y)) for x, y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", pts)]
            for pts in re.findall(r"\\addplot\[[^\]]*\] coordinates \{([^}]*)\}", FIG.FIGURES[nom])]


def trace(nom, fn, quoi, tol=2e-3):
    ok(any(len(c) > 20 and all(abs(y - fn(x)) <= tol * max(1, abs(fn(x))) for x, y in c) for c in courbes(nom)), f"figure {nom} : courbe {quoi}")


trace(noms[1], lambda v: PA * VA * 1e3 / v / 1e5, "isotherme PV = nRT_A")
trace(noms[6], lambda v: T1 * (V1 * 1e3 / v) ** (G - 1), "T V^(γ−1) constant")
for i in (7, 8):
    trace(noms[i], lambda v: P1 / 1e5 * (V1 * 1e3 / v) ** G, "adiabatique P V^γ constant")
trace(noms[8], lambda v: P1 / 1e5 * V1 * 1e3 / v, "isotherme à 293 K")
for i in (11, 12):
    trace(noms[i], lambda tk: C / tk, "C/T")
for i in (14, 15):
    trace(noms[i], lambda v: q1 / 1e5 * (v1 * 1e3 / v) ** G, "compression adiabatique 1 → 2")
    trace(noms[i], lambda v: p3 / 1e5 * (v1 / a4 * 1e3 / v) ** G, "détente adiabatique 3 → 4")
trace(noms[17], lambda x: 1 - x ** (1 - G), "rendement 1 − a^(1−γ)")
trace(noms[18], lambda s: t2 * math.exp(s / ncv), "isochore 2 → 3 dans le diagramme entropique")
trace(noms[18], lambda s: t1 * math.exp(s / ncv), "isochore 4 → 1 dans le diagramme entropique")
ok(f"(axis cs:{DS23:.5f},{t3:.3f})" in tikz_ts and f"(axis cs:{DS23:.5f},{t4:.3f})" in tikz_ts, "figure T-S : les arcs arrivent à 2 000 K et partent de 830 K")
barres = [(float(x), float(y)) for x, y in re.findall(r"\((\d+),([\d.]+)\)", FIG.FIGURES[noms[13]].split("coordinates {", 1)[1].split("}", 1)[0])]
ok([round(y, 4) for _, y in barres] == [round(sc_paliers(k), 4) for k in (1, 2, 3, 5, 10)], f"figure des lacs successifs : hauteurs des barres {barres}")
ok("xticklabels={1,2,3,5,10}" in FIG.FIGURES[noms[13]], "figure des lacs successifs : nombres de lacs")
# phrases qui portent le sens physique (signes, sens des échanges, conclusions)
for frag in ("le gaz cède de la chaleur au milieu extérieur", "Le gaz se détend et fournit du travail au piston", "l’air cède $139\\,\\mathrm{J}$ de chaleur aux parois",
             "l’entropie du cuivre diminue, ce qui est permis, car le cuivre n’est pas un système isolé", "le cuivre cède $17{,}3\\,\\mathrm{kJ}$ au lac",
             "l’adiabatique passe au-dessus de l’isotherme", "est **irréversible**", "elle tend vers $0$ quand $N$ devient très grand",
             "le cycle est irréversible", "reste inférieur à celui de Carnot", "le travail reçu est intégralement rendu sous forme de chaleur",
             "toute la chaleur reçue sert à augmenter l’énergie interne", "une partie de la chaleur reçue repart sous forme de travail",
             "$U$ est une fonction d’état, $W$ et $Q$ n’en sont pas", "comprimer un gaz qui s’échauffe demande plus de travail",
             "seule l’entropie créée dépend du chemin", "Le rendement augmente avec le taux de compression"):
    P.ecrit(frag)

P.textes_images(
    ["P_A = 1,0 bar, T_A = 300 K et n = 0,10 mol", "A (2,49 L ; 1,0 bar) à B (1,25 L ; 2,0 bar)", "nRT_A ln 2 ≈ 173 J", "W_BC = 0", "Q_BC ≈ 312 J",
     "de 300 K à 450 K", "3,0 bar × 1,247 L ≈ 374 J", "W_CD ≈ −374 J", "Q_CD ≈ 1 309 J", "W ≈ −201 J et Q ≈ 1 448 J", "W = 0 et Q ≈ 1 247 J",
     "V₁ = 0,50 L à P₁ = 1,0 bar et T₁ = 293 K", "V₂ = V₁/16", "888 K, soit 615 °C", "T₂ = 293 × 16^0,4 ≈ 888 K", "P₂ ≈ 48,5 bar", "W = ΔU ≈ 254 J",
     "monte à 48,5 bar et demande 254 J", "16 bar et demande 139 J", "0,50 kg", "385 J·kg⁻¹·K⁻¹", "à 100 °C (373 K)", "à 10 °C (283 K)",
     "cède 17,3 kJ", "192,5 × (−90) ≈ −17,3 kJ", "C = 192,5 J/K", "vaut 53,16 J/K", "ΔS = C ln(T₀/T_i) ≈ −53,16 J/K", "|Q|/T₀ ≈ 61,22 J/K",
     "de 8,06 J/K, est l’entropie créée", "8,06 J/K avec 1 lac, 3,86 avec 2, 2,54 avec 3, 1,50 avec 5 et 0,75 avec 10", "entre les volumes V₁/9 et V₁",
     "1 (1,0 bar ; 300 K), 2 (21,7 bar ; 722 K), 3 (60 bar ; 2 000 K) et 4 (2,77 bar ; 830 K)", "Q₂₃ ≈ 532 J", "|W| ≈ 311 J", "|Q₄₁| ≈ 221 J",
     "pour a = 9, η ≈ 58,5 %", "1 (300 K), 2 (722 K), 3 (2 000 K) et 4 (830 K)", "le travail, 311 J", "entre 300 K et 2 000 K, 721 J"],
    enonces={0: r"173|312|374|201|448|247|2,0 bar|3,0 bar|900", 5: r"888|615|48,5|254|139",
             9: r"17,3|53|61|8,06|entropie", 14: r"722|830|532|221|311|58|21,7|60 bar"},
)
alts = {f["nom"]: f["alt"] for f in P.info["figures"]}
ok(approx(log(2) * n1 * R * TA, "173") and approx(3.0e5 * 1.247e-3, "374") and approx(3.0e5 * (VA - VB), "374"), "textes des images : aires 173 et 374 J")

P.forme(questions=(4, 3, 4, 4), nb_liens=3,
        retours=["physique-chimie/unites-si-constantes-physiques", "formulaires/exponentielle-logarithme", "physique-chimie/formulaire-mecanique-prepa"],
        commandes=("displaystyle", "circ", "dV", "dT"))

P.faq(
    [("reçoit 500 J de travail et cède 200 J de chaleur voit son énergie interne augmenter de 300 J", 500 - 200 == 300),
     ("W = 8,314 × 300 × ln 2 ≈ 1,73 kJ", approx(8.314 * 300 * log(2) / 1e3, "1,73")),
     ("atteint 2^1,4 ≈ 2,64 bar, et non 2 bar", approx(2 ** 1.4, "2,64")),
     ("ΔS = 900 × ln 2 ≈ 624 J/K", approx(900 * log(2), "624")),
     ("100/300 − 100/400 ≈ 0,083 J/K", approx(100 / 300 - 100 / 400, "0,083")),
     ("η_C = 1 − 300/600 = 50 %", 1 - 300 / 600 == 0.5)],
    deja=["500", "1,73", "2,64", "624", "0,083", "600\\,\\mathrm{K}"],
)
P.fin()
