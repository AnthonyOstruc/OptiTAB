# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de circuits RC, RL et RLC : régime transitoire ».

    python -X utf8 contenu/exercices-corriges-physique-superieur/circuits-rc-rl-rlc-regime-transitoire/verifier.py

1. Registre : chaque formule chiffrée de la page est recalculée ici à partir
   des seules données de l'énoncé ; les solutions des équations
   différentielles sont vérifiées avec sympy (équation ET conditions
   initiales), puis par une intégration numérique indépendante (Runge-Kutta).
2. Les figures : chaque courbe est comparée point par point à la solution
   intégrée numériquement ; points remarquables, tangentes, barres, plan
   complexe ; orientation des flèches (convention récepteur) sur les circuits.
3. Les textes des images donnent les bonnes valeurs, sans donner les réponses
   dans les énoncés ; forme, référencement et FAQ (module commun).
"""
import math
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
E1, R1, C1 = 12.0, 10e3, 100e-6
TAU1 = R1 * C1
E2, R2, L2, T02 = 10.0, 100.0, 0.50, 50e-3
TAU2, I2 = L2 / R2, E2 / R2
L3, C3, U03 = 0.10, 10e-6, 10.0
W03, Z3 = 1 / sqrt(L3 * C3), sqrt(L3 / C3)
RC3 = 2 * Z3
LAM3 = 20.0 / (2 * L3)
OM3 = sqrt(W03 ** 2 - LAM3 ** 2)
T3 = 2 * pi / OM3
E4, R4, L4, C4 = 5.0, 40.0, 10e-3, 1.0e-6
W04, Q4 = 1 / sqrt(L4 * C4), sqrt(L4 / C4) / R4
LAM4 = R4 / (2 * L4)
OM4 = sqrt(W04 ** 2 - LAM4 ** 2)
T14 = pi / OM4
UMAX4 = E4 * (1 + exp(-LAM4 * T14))

# ---------------------------------------------------------------- intégrations numériques indépendantes
def rk(f, y0, t1):
    """Solution continue (Runge-Kutta d'ordre 8) : t ↦ liste de flottants Python."""
    s = solve_ivp(f, (0, t1), y0, rtol=1e-11, atol=1e-14, method="DOP853", dense_output=True)

    def val(tt):
        return [float(v) for v in s.sol(tt)]
    val.tableau = lambda ts: s.sol(ts).tolist()                # une liste de flottants par composante
    return val


def f4(_, y):
    """RLC série sous E (ex. 4) : u_C, du_C/dt, énergie fournie ∫E i dt, énergie dissipée ∫R i² dt."""
    return [y[1], (E4 - y[0] - R4 * C4 * y[1]) / (L4 * C4), E4 * C4 * y[1], R4 * (C4 * y[1]) ** 2]


U3 = {r: rk(lambda _, y, r=r: [y[1], (-y[0] - r * C3 * y[1]) / (L3 * C3)], [U03, 0.0], 0.041) for r in (20.0, 200.0, 400.0)}
GRILLE3 = [k * 1e-5 for k in range(3051)]                    # 0 → 30,5 ms
NUM3 = {r: dict(zip(GRILLE3, U3[r].tableau(GRILLE3)[0])) for r in U3}
S4 = rk(f4, [0.0, 0.0, 0.0, 0.0], 40e-3)                     # 40 ms ≈ 80 fois 1/λ : régime permanent atteint
GRILLE4 = [k * 1e-7 for k in range(31001)]                   # 0 → 3,1 ms
V4 = S4.tableau(GRILLE4)
U4N, I4N, WG4N, WJ4N = V4[0], [C4 * v for v in V4[1]], V4[2], V4[3]
WG4_FIN, WJ4_FIN = S4(40e-3)[2], S4(40e-3)[3]
S1 = rk(lambda _, y: [(E1 - y[0]) / TAU1, E1 * (E1 - y[0]) / R1, (E1 - y[0]) ** 2 / R1], [0.0, 0.0, 0.0], 40.0)
WG1_FIN, WJ1_FIN = S1(40.0)[1], S1(40.0)[2]
k_max = max(range(len(GRILLE4)), key=lambda k: U4N[k])
T1_NUM, UMAX_NUM = GRILLE4[k_max], U4N[k_max]
WSTOCK_MAX = max(C4 * u * u / 2 + L4 * i * i / 2 for u, i in zip(U4N, I4N))
DIDT0 = (S4(1e-9)[1] - S4(0.0)[1]) * C4 / 1e-9               # di/dt à t = 0⁺, par différence finie sur 1 ns

# ---------------------------------------------------------------- identités littérales (sympy)
t, tau, E, R, L, C, U0, lam, om, w0, A, I, t0 = sp.symbols("t tau E R L C U_0 lambda omega omega_0 A I t_0", positive=True)
y0s, yinf = sp.symbols("y_0 y_inf", real=True)
uc1 = E * (1 - sp.exp(-t / tau))
CHARGE = sp.simplify(tau * sp.diff(uc1, t) + uc1 - E) == 0 and uc1.subs(t, 0) == 0
y1 = yinf + (y0s - yinf) * sp.exp(-t / tau)
PREMIER = sp.simplify(tau * sp.diff(y1, t) + y1 - yinf) == 0 and sp.simplify(y1.subs(t, 0) - y0s) == 0
DSOL = sp.dsolve(sp.Eq(tau * sp.Function("u")(t).diff(t) + sp.Function("u")(t), E), ics={sp.Function("u")(0): 0})
CHARGE = CHARGE and sp.simplify(DSOL.rhs - uc1) == 0
COURANT1 = sp.simplify(C * sp.diff(uc1, t).subs(tau, R * C) - E / R * sp.exp(-t / (R * C))) == 0
JOULE1 = sp.simplify(sp.integrate(R * (E / R) ** 2 * sp.exp(-2 * t / tau), (t, 0, sp.oo)) - E ** 2 / R * tau / 2) == 0 \
    and sp.simplify((E ** 2 / R * tau / 2).subs(tau, R * C) - C * E ** 2 / 2) == 0
GENE1 = sp.simplify(sp.integrate(E * E / R * sp.exp(-t / (R * C)), (t, 0, sp.oo)) - C * E ** 2) == 0
il = E / R * (1 - sp.exp(-t / tau))
RL_OK = sp.simplify((L * sp.diff(il, t) + R * il - E).subs(tau, L / R)) == 0 and il.subs(t, 0) == 0
UL_OK = sp.simplify((L * sp.diff(il, t)).subs(tau, L / R) - E * sp.exp(-t * R / L)) == 0
ir = I * sp.exp(-(t - t0) / tau)
RUPT_OK = sp.simplify((L * sp.diff(ir, t) + R * ir).subs(tau, L / R)) == 0 and ir.subs(t, t0) == I
JOULE2 = sp.simplify(sp.integrate((R * ir ** 2).subs(tau, L / R), (t, t0, sp.oo)) - L * I ** 2 / 2) == 0
# second ordre : ω0² = 1/(LC), ω0/Q = R/L, λ = ω0/(2Q) = R/(2L), ω = ω0 √(1 − 1/(4Q²)) = √(ω0² − λ²)
Rs = sp.symbols("R_s", positive=True)
w0e, Qe = 1 / sp.sqrt(L * C), sp.sqrt(L / C) / Rs
CANON = sp.simplify(w0e / Qe - Rs / L) == 0 and sp.simplify(w0e / (2 * Qe) - Rs / (2 * L)) == 0 and sp.simplify(L * w0e / Rs - Qe) == 0
OMEGA = sp.simplify(sp.sqrt(w0e ** 2 - (w0e / (2 * Qe)) ** 2) - w0e * sp.sqrt(1 - 1 / (4 * Qe ** 2))) == 0
DISCR = sp.expand((w0 / sp.Symbol("Q")) ** 2 - 4 * w0 ** 2 - w0 ** 2 * (1 / sp.Symbol("Q") ** 2 - 4)) == 0
libre = U0 * sp.exp(-lam * t) * (sp.cos(om * t) + lam / om * sp.sin(om * t))
eq_libre = sp.diff(libre, t, 2) + 2 * lam * sp.diff(libre, t) + (lam ** 2 + om ** 2) * libre
LIBRE = sp.simplify(eq_libre) == 0 and libre.subs(t, 0) == U0 and sp.simplify(sp.diff(libre, t).subs(t, 0)) == 0
T_s = 2 * sp.pi / om
PERIODE = sp.simplify(libre.subs(t, t + T_s) / libre - sp.exp(-lam * T_s)) == 0
force = E * (1 - sp.exp(-lam * t) * (sp.cos(om * t) + lam / om * sp.sin(om * t)))
eq_force = sp.diff(force, t, 2) + 2 * lam * sp.diff(force, t) + (lam ** 2 + om ** 2) * (force - E)
FORCE = sp.simplify(eq_force) == 0 and force.subs(t, 0) == 0 and sp.simplify(sp.diff(force, t).subs(t, 0)) == 0
DERIVEE4 = sp.simplify(sp.diff(force, t) - E * (lam ** 2 + om ** 2) / om * sp.exp(-lam * t) * sp.sin(om * t)) == 0
MAX4 = sp.simplify(force.subs(t, sp.pi / om) - E * (1 + sp.exp(-lam * sp.pi / om))) == 0
MODULE = sp.simplify(sp.Abs(-lam + sp.I * om) - sp.sqrt(lam ** 2 + om ** 2)) == 0

# ---------------------------------------------------------------- 1. registre
NUM_OK = abs(WG1_FIN - C1 * E1 ** 2) < 1e-6 * C1 * E1 ** 2 and abs(WJ1_FIN - C1 * E1 ** 2 / 2) < 1e-6 * C1 * E1 ** 2
REG = {
    # rappel
    r"y(t) = y_\infty + \left(y(0^+) - y_\infty\right)e^{-t/\tau}": PREMIER,
    r"\dfrac{\mathrm{d}^2y}{\mathrm{d}t^2} + \dfrac{\omega_0}{Q}\,\dfrac{\mathrm{d}y}{\mathrm{d}t} + \omega_0^2\,y = \omega_0^2\,y_\infty": VRAI,
    r"\omega_0 = \dfrac{1}{\sqrt{LC}}": CANON,
    r"Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}}": CANON,
    r"Q > \dfrac{1}{2}": VRAI,
    r"Q = \dfrac{1}{2}": VRAI,
    r"Q < \dfrac{1}{2}": VRAI,
    r"\omega = \omega_0\sqrt{1 - \dfrac{1}{4Q^2}}": OMEGA,
    r"\lambda = \dfrac{\omega_0}{2Q}": CANON,
    # exercice 1 : données
    r"E = 12\,\mathrm{V}": E1 == FIG.EX1_E == 12,
    r"R = 10\,\mathrm{k\Omega}": R1 == FIG.EX1_R == 10e3,
    r"C = 100\,\mu\mathrm{F}": C1 == FIG.EX1_C == 100e-6,
    r"t = 0": VRAI,
    r"t = 0^+": VRAI,
    # exercice 1, question 1
    r"\begin{aligned} \tau &= RC \\ &= 10 \times 10^3 \times 100 \times 10^{-6} \\ &= 1{,}0\,\mathrm{s} \end{aligned}": abs(10e3 * 100e-6 - 1.0) < 1e-12 and approx(TAU1, "1,0"),
    r"1\,\Omega \times 1\,\mathrm{F} = 1\,\mathrm{s}": VRAI,
    r"u_C(0^+) = u_C(0^-) = 0": VRAI,
    r"\tau = RC = 1{,}0\,\mathrm{s}": approx(TAU1, "1,0"),
    r"u_C(0^+) = 0": VRAI,
    # question 2
    r"\tau\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = 0": VRAI,
    r"u_C(0^+) = A + E = 0": CHARGE,
    r"u_C(t) = E\left(1 - e^{-t/\tau}\right)": CHARGE,
    r"\begin{aligned} u_C(\tau) &= E\left(1 - e^{-1}\right) \\ &= 12 \times 0{,}632 \\ &\approx 7{,}6\,\mathrm{V} \end{aligned}":
        approx(1 - exp(-1), "0,632") and approx(12 * 0.632, "7,6") and approx(E1 * (1 - exp(-1)), "7,6"),
    r"e^{-t/\tau} = 0{,}05": VRAI,
    r"\begin{aligned} t_{95} &= \tau \ln 20 \\ &\approx 3{,}0\,\mathrm{s} \end{aligned}": abs(exp(-log(20)) - 0.05) < 1e-12 and approx(TAU1 * log(20), "3,0"),
    r"u_C(\tau) \approx 7{,}6\,\mathrm{V}": approx(E1 * (1 - exp(-1)), "7,6"),
    r"t_{95} = \tau \ln 20 \approx 3{,}0\,\mathrm{s}": approx(TAU1 * log(20), "3,0"),
    r"u_C(0) = 12\,\mathrm{V}": E1 * exp(0) == 12,              # la loi de décharge, fausse ici, donnerait bien 12 V
    # question 3
    r"i(0^-) = 0": VRAI,
    r"\begin{aligned} i(0^+) &= \frac{E}{R} = \frac{12}{10 \times 10^3} \\ &= 1{,}2 \times 10^{-3}\,\mathrm{A} \end{aligned}": COURANT1 and approx(E1 / R1 * 1e3, "1,2"),
    r"i(0^+) = 1{,}2\,\mathrm{mA}": approx(E1 / R1 * 1e3, "1,2"),
    # question 4
    r"\begin{aligned} W_g &= \int_0^{\infty} E\,i\,\mathrm{d}t \\ &= E \times CE = CE^2 \\ &= 100 \times 10^{-6} \times 12^2 \\ &= 14{,}4\,\mathrm{mJ} \end{aligned}":
        GENE1 and NUM_OK and approx(100e-6 * 144 * 1e3, "14,4"),
    r"\begin{aligned} W_C &= \frac{1}{2}CE^2 = 7{,}2\,\mathrm{mJ} \\ W_J &= \int_0^{\infty} R\,\frac{E^2}{R^2}\,e^{-2t/\tau}\,\mathrm{d}t \\ &= \frac{E^2}{R} \times \frac{\tau}{2} = \frac{1}{2}CE^2 \\ &= 7{,}2\,\mathrm{mJ} \end{aligned}":
        JOULE1 and NUM_OK and approx(C1 * E1 ** 2 / 2 * 1e3, "7,2"),
    r"CE^2 = 14{,}4\,\mathrm{mJ}": approx(C1 * E1 ** 2 * 1e3, "14,4"),
    r"W_J = \dfrac{1}{2}CE^2": JOULE1,
    r"R = 1\,\mathrm{k\Omega}": VRAI,
    r"\tau = 0{,}10\,\mathrm{s}": approx(1e3 * C1, "0,10"),
    # exercice 2 : données
    r"L = 0{,}50\,\mathrm{H}": L2 == FIG.EX2_L == 0.50,
    r"R = 100\,\Omega": R2 == FIG.EX2_R == 100,
    r"E = 10\,\mathrm{V}": E2 == FIG.EX2_E == 10,
    r"t_0 = 50\,\mathrm{ms}": T02 == FIG.EX2_T0 == 50e-3,
    r"0 < t < t_0": VRAI,
    r"t \geqslant t_0": VRAI,
    # question 1
    r"\begin{aligned} \tau &= \frac{L}{R} = \frac{0{,}50}{100} \\ &= 5{,}0 \times 10^{-3}\,\mathrm{s} \end{aligned}": approx(TAU2 * 1e3, "5,0"),
    r"i(0^+) = i(0^-) = 0": VRAI,
    r"\tau = \dfrac{L}{R} = 5{,}0\,\mathrm{ms}": RL_OK and approx(TAU2 * 1e3, "5,0"),
    r"i(0^+) = 0": VRAI,
    # question 2
    r"i(t) = \frac{E}{R}\left(1 - e^{-t/\tau}\right)": RL_OK,
    r"i(t) = \dfrac{E}{R}\left(1 - e^{-t/\tau}\right)": RL_OK,
    r"\begin{aligned} I &= \frac{E}{R} = \frac{10}{100} \\ &= 0{,}10\,\mathrm{A} = 100\,\mathrm{mA} \end{aligned}": approx(I2, "0,10") and approx(I2 * 1e3, "100"),
    r"e^{-t/\tau} = 0{,}01": VRAI,
    r"t = \tau \ln 100 \approx 23\,\mathrm{ms}": abs(1 - exp(-log(100)) - 0.99) < 1e-12 and approx(TAU2 * log(100) * 1e3, "23"),
    r"t_0 = 50\,\mathrm{ms} = 10\,\tau": abs(T02 / TAU2 - 10) < 1e-12,
    r"i(t_0) \approx 100\,\mathrm{mA}": approx(I2 * (1 - exp(-T02 / TAU2)) * 1e3, "100"),
    r"I = \dfrac{E}{R} = 100\,\mathrm{mA}": approx(I2 * 1e3, "100"),
    r"\tau \ln 100 \approx 23\,\mathrm{ms}": approx(TAU2 * log(100) * 1e3, "23"),
    # question 3
    r"u_L(0^+) = E = 10\,\mathrm{V}": UL_OK and E2 == 10,
    r"\tau \ln 2 \approx 3{,}5\,\mathrm{ms}": approx(TAU2 * log(2) * 1e3, "3,5") and abs(E2 * exp(-log(2)) - E2 / 2) < 1e-12,
    r"u_L(0^+) = 10\,\mathrm{V}": UL_OK and E2 == 10,
    # question 4
    r"u_R + u_L = 0": VRAI,
    r"L\,\dfrac{\mathrm{d}i}{\mathrm{d}t} + Ri = 0": RUPT_OK,
    r"i(t) = B\,e^{-(t - t_0)/\tau}": RUPT_OK,
    r"i(t_0^+) = i(t_0^-) \approx I": VRAI,
    r"i(t) = I\,e^{-(t - t_0)/\tau} \quad \text{pour } t \geqslant t_0": RUPT_OK,
    r"i(t) = I\,e^{-(t - t_0)/\tau}": RUPT_OK,
    r"\begin{aligned} W_J &= \frac{1}{2}LI^2 \\ &= \frac{1}{2} \times 0{,}50 \times 0{,}10^2 \\ &= 2{,}5 \times 10^{-3}\,\mathrm{J} \end{aligned}":
        JOULE2 and approx(0.5 * L2 * I2 ** 2 * 1e3, "2,5"),
    r"RI^2 \times \dfrac{\tau}{2} = \dfrac{1}{2}LI^2": JOULE2,
    r"|u_L| \approx 0{,}50 \times \dfrac{0{,}10}{10^{-6}} = 5 \times 10^4\,\mathrm{V}": abs(L2 * I2 / 1e-6 - 5e4) < 1e-6,
    r"\dfrac{1}{2}LI^2 = 2{,}5\,\mathrm{mJ}": approx(0.5 * L2 * I2 ** 2 * 1e3, "2,5"),
    r"\tau = 5{,}0\,\mathrm{ms}": approx(TAU2 * 1e3, "5,0"),
    # exercice 3 : données
    r"C = 10\,\mu\mathrm{F}": C3 == FIG.EX3_C == 10e-6,
    r"U_0 = 10\,\mathrm{V}": U03 == FIG.EX3_U0 == 10,
    r"L = 0{,}10\,\mathrm{H}": L3 == FIG.EX3_L == 0.10,
    r"R = 20\,\Omega": tuple(FIG.EX3_R) == (20.0, 200.0, 400.0),
    r"R = 200\,\Omega": tuple(FIG.EX3_R) == (20.0, 200.0, 400.0),
    r"R = 400\,\Omega": tuple(FIG.EX3_R) == (20.0, 200.0, 400.0),
    r"\dfrac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + \dfrac{\omega_0}{Q}\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + \omega_0^2\,u_C = 0": CANON,
    # question 1
    r"u_R + u_C + u_L = 0": VRAI,
    r"\begin{aligned} 0 &= Ri + u_C + L\,\frac{\mathrm{d}i}{\mathrm{d}t} \\ &= RC\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + u_C + LC\,\frac{\mathrm{d}^2u_C}{\mathrm{d}t^2} \end{aligned}": VRAI,
    r"\frac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + \frac{R}{L}\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + \frac{u_C}{LC} = 0": VRAI,
    r"\omega_0^2 = \dfrac{1}{LC}": CANON,
    r"\dfrac{\omega_0}{Q} = \dfrac{R}{L}": CANON,
    r"\begin{aligned} \omega_0 &= \frac{1}{\sqrt{LC}} \\ &= \frac{1}{\sqrt{0{,}10 \times 10^{-5}}} \\ &= 1{,}0 \times 10^3\,\mathrm{rad\,s^{-1}} \\ Q &= \frac{L\omega_0}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} \\ &= \frac{100\,\Omega}{R} \end{aligned}":
        CANON and abs(L3 * C3 - 0.10e-5) < 1e-18 and approx(W03 / 1e3, "1,0") and abs(L3 * W03 - 100) < 1e-9 and abs(Z3 - 100) < 1e-9,
    r"u_C(0^+) = U_0 = 10\,\mathrm{V}": VRAI,
    r"\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = \dfrac{i(0^+)}{C} = 0": VRAI,
    r"\omega_0 = \dfrac{1}{\sqrt{LC}} = 1{,}0 \times 10^3\,\mathrm{rad\,s^{-1}}": approx(W03 / 1e3, "1,0"),
    r"u_C(0^+) = 10\,\mathrm{V}": VRAI,
    r"\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = 0": VRAI,
    r"Q = 0{,}2": approx(20 * sqrt(C3 / L3), "0,2"),       # la formule du RLC parallèle, fausse ici, donne bien 0,2
    # question 2
    r"r^2 + \dfrac{\omega_0}{Q}\,r + \omega_0^2 = 0": VRAI,
    r"\begin{aligned} \Delta &= \frac{\omega_0^2}{Q^2} - 4\omega_0^2 \\ &= \omega_0^2\left(\frac{1}{Q^2} - 4\right) \end{aligned}": DISCR,
    r"\begin{aligned} R_c &= 2\sqrt{\frac{L}{C}} \\ &= 2 \times 100 = 200\,\Omega \end{aligned}": abs(RC3 - 200) < 1e-9 and abs(Z3 / RC3 - 0.5) < 1e-12,
    r"Q = \dfrac{100\,\Omega}{R}": abs(Z3 - 100) < 1e-9,
    r"Q = 5": abs(Z3 / 20 - 5) < 1e-12,
    r"Q = \dfrac{1}{4}": abs(Z3 / 400 - 0.25) < 1e-12,
    r"R_c = 2\sqrt{\dfrac{L}{C}} = 200\,\Omega": abs(RC3 - 200) < 1e-9,
    r"R_c = 200\,\Omega": abs(RC3 - 200) < 1e-9,
    # question 3
    r"\lambda = \dfrac{R}{2L}": CANON,
    r"\omega = \sqrt{\omega_0^2 - \lambda^2}": OMEGA,
    r"\begin{aligned} \lambda &= \frac{R}{2L} = \frac{20}{0{,}20} = 100\,\mathrm{s^{-1}} \\ \omega &= \sqrt{10^6 - 10^4} \\ &\approx 995\,\mathrm{rad\,s^{-1}} \end{aligned}":
        abs(LAM3 - 100) < 1e-9 and abs(W03 ** 2 - 1e6) < 1e-3 and approx(OM3, "995"),
    r"u_C(0^+) = A = U_0": LIBRE,
    r"\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = -\lambda A + \omega B = 0": LIBRE,
    r"B = \dfrac{\lambda}{\omega}\,U_0": LIBRE,
    r"u_C(t) = U_0\,e^{-\lambda t}\left(\cos\omega t + \frac{\lambda}{\omega}\sin\omega t\right)": LIBRE,
    r"u_C(t) = U_0\,e^{-\lambda t}\left(\cos\omega t + \dfrac{\lambda}{\omega}\sin\omega t\right)": LIBRE,
    r"\begin{aligned} T &= \frac{2\pi}{\omega} \approx 6{,}3 \times 10^{-3}\,\mathrm{s} \\ \frac{u_C(t + T)}{u_C(t)} &= e^{-\lambda T} \\ &\approx e^{-0{,}63} \approx 0{,}53 \end{aligned}":
        PERIODE and approx(T3 * 1e3, "6,3") and approx(LAM3 * T3, "0,63") and approx(exp(-0.63), "0,53") and approx(exp(-LAM3 * T3), "0,53"),
    r"\sin\omega t = 0": VRAI,
    r"\delta = \lambda T \approx 0{,}63": approx(LAM3 * T3, "0,63"),
    r"T \approx 6{,}3\,\mathrm{ms}": approx(T3 * 1e3, "6,3"),
    r"e^{-\lambda T} \approx 0{,}53": approx(exp(-LAM3 * T3), "0,53"),
    r"T = \dfrac{2\pi}{\omega}": VRAI,
    r"T_0 = \dfrac{2\pi}{\omega_0} \approx 6{,}28\,\mathrm{ms}": approx(2 * pi / W03 * 1e3, "6,28"),
    r"Q = 1": VRAI,
    # exercice 4 : données
    r"E = 5{,}0\,\mathrm{V}": E4 == FIG.EX4_E == 5,
    r"R = 40\,\Omega": R4 == FIG.EX4_R == 40,
    r"L = 10\,\mathrm{mH}": L4 == FIG.EX4_L == 10e-3,
    r"C = 1{,}0\,\mu\mathrm{F}": C4 == FIG.EX4_C == 1e-6,
    # question 1
    r"u_R(0^+) = Ri(0^+) = 0": VRAI,
    r"u_L(0^+) = E = 5{,}0\,\mathrm{V}": E4 == 5,
    r"\begin{aligned} \frac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) &= \frac{i(0^+)}{C} = 0 \\ \frac{\mathrm{d}i}{\mathrm{d}t}(0^+) &= \frac{u_L(0^+)}{L} \\ &= \frac{5{,}0}{10 \times 10^{-3}} \\ &= 500\,\mathrm{A\,s^{-1}} \end{aligned}":
        abs(E4 / L4 - 500) < 1e-9 and abs(DIDT0 - 500) < 0.01,
    r"i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} = 0": VRAI,
    r"u_L = 0": VRAI,
    r"u_R = 0": VRAI,
    r"u_C = E = 5{,}0\,\mathrm{V}": abs(S4(40e-3)[0] - 5.0) < 1e-6 and abs(S4(40e-3)[1]) < 1e-6,
    r"u_C = 0": VRAI,
    r"\dfrac{\mathrm{d}u_C}{\mathrm{d}t} = 0": VRAI,
    r"\dfrac{\mathrm{d}i}{\mathrm{d}t} = \dfrac{E}{L} = 500\,\mathrm{A\,s^{-1}}": abs(E4 / L4 - 500) < 1e-9,
    r"i = 0": VRAI,
    r"u_L(0^+) = 5{,}0\,\mathrm{V}": E4 == 5,
    # question 2
    r"LC\,\frac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + RC\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = E": VRAI,
    r"\dfrac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + \dfrac{\omega_0}{Q}\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + \omega_0^2\,u_C = \omega_0^2\,E": CANON,
    r"\begin{aligned} \omega_0 &= \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{10^{-8}}} \\ &= 1{,}0 \times 10^4\,\mathrm{rad\,s^{-1}} \\ Q &= \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{100}{40} = 2{,}5 \end{aligned}":
        abs(L4 * C4 - 1e-8) < 1e-20 and approx(W04 / 1e4, "1,0") and abs(sqrt(L4 / C4) - 100) < 1e-9 and abs(Q4 - 2.5) < 1e-12,
    r"\begin{aligned} \lambda &= \frac{\omega_0}{2Q} = \frac{R}{2L} \\ &= 2{,}0 \times 10^3\,\mathrm{s^{-1}} \\ \omega &= \sqrt{\omega_0^2 - \lambda^2} \\ &\approx 9{,}8 \times 10^3\,\mathrm{rad\,s^{-1}} \end{aligned}":
        CANON and abs(W04 / (2 * Q4) - LAM4) < 1e-9 and approx(LAM4 / 1e3, "2,0") and approx(OM4 / 1e3, "9,8"),
    r"\sqrt{\lambda^2 + \omega^2} = \omega_0": MODULE and abs(sqrt(LAM4 ** 2 + OM4 ** 2) - W04) < 1e-6,
    r"\omega_0 = 1{,}0 \times 10^4\,\mathrm{rad\,s^{-1}}": approx(W04 / 1e4, "1,0"),
    r"Q = 2{,}5": abs(Q4 - 2.5) < 1e-12,
    r"\lambda = 2{,}0 \times 10^3\,\mathrm{s^{-1}}": approx(LAM4 / 1e3, "2,0"),
    r"\omega \approx 9{,}8 \times 10^3\,\mathrm{rad\,s^{-1}}": approx(OM4 / 1e3, "9,8"),
    # question 3
    r"u_C(0^+) = E + A = 0": FORCE,
    r"\dfrac{\mathrm{d}u_C}{\mathrm{d}t} = \dfrac{E\omega_0^2}{\omega}\,e^{-\lambda t}\sin\omega t": DERIVEE4,
    r"t_1 = \dfrac{\pi}{\omega}": DERIVEE4 and abs(T1_NUM - T14) < 2e-6,
    r"\cos\omega t_1 = -1": VRAI,
    r"\begin{aligned} t_1 &= \frac{\pi}{\omega} \approx 3{,}2 \times 10^{-4}\,\mathrm{s} \\ u_C(t_1) &= E\left(1 + e^{-\lambda \pi/\omega}\right) \\ &= 5{,}0 \times (1 + 0{,}527) \\ &\approx 7{,}6\,\mathrm{V} \end{aligned}":
        MAX4 and approx(T14 * 1e4, "3,2") and approx(exp(-LAM4 * T14), "0,527") and approx(5.0 * 1.527, "7,6") and approx(UMAX4, "7,6") and abs(UMAX_NUM - UMAX4) < 1e-6,
    r"t_1 = \dfrac{\pi}{\omega} \approx 0{,}32\,\mathrm{ms}": approx(T14 * 1e3, "0,32"),
    r"u_C(t_1) \approx 7{,}6\,\mathrm{V}": approx(UMAX4, "7,6"),
    # question 4
    r"\displaystyle\int_0^{\infty} E\,i\,\mathrm{d}t = E\,q_\infty": abs(WG4_FIN - C4 * E4 ** 2) < 1e-6 * C4 * E4 ** 2,
    r"\begin{aligned} W_g &= E \times CE = CE^2 \\ &= 1{,}0 \times 10^{-6} \times 5{,}0^2 \\ &= 25\,\mu\mathrm{J} \end{aligned}": approx(C4 * E4 ** 2 * 1e6, "25") and approx(WG4_FIN * 1e6, "25"),
    r"\dfrac{1}{2}CE^2 = 12{,}5\,\mu\mathrm{J}": approx(C4 * E4 ** 2 / 2 * 1e6, "12,5"),
    r"\begin{aligned} W_J &= CE^2 - \frac{1}{2}CE^2 \\ &= \frac{1}{2}CE^2 = 12{,}5\,\mu\mathrm{J} \end{aligned}": approx(WJ4_FIN * 1e6, "12,5"),
    r"W_g = CE^2 = 25\,\mu\mathrm{J}": approx(C4 * E4 ** 2 * 1e6, "25"),
    r"t_1 \approx 0{,}32\,\mathrm{ms}": approx(T14 * 1e3, "0,32"),
    r"\dfrac{1}{2}Cu_C^2 \approx 29\,\mu\mathrm{J}": approx(C4 * UMAX4 ** 2 / 2 * 1e6, "29") and approx(WSTOCK_MAX * 1e6, "29"),
}
P.registre(REG)
# réponse à l'échelon, écrite sans chiffre (donc hors registre) : contrôlée ici, deux fois (étape et résultat)
REPONSE4 = r"\begin{aligned} u_C(t) &= E - E\,e^{-\lambda t}\cos\omega t \\ &\quad - \frac{\lambda E}{\omega}\,e^{-\lambda t}\sin\omega t \end{aligned}"
ok(P.formules().count(REPONSE4) == 2 and FORCE
   and sp.simplify(E - E * sp.exp(-lam * t) * sp.cos(om * t) - lam * E / om * sp.exp(-lam * t) * sp.sin(om * t) - force) == 0,
   "réponse à l'échelon u_C(t) : absente, modifiée ou fausse")

# ---------------------------------------------------------------- 2. nombres écrits sans relation, phrases qui portent le sens physique
for frag, juste in (
    ("on trouverait $10^8$", abs(R1 / C1 - 1e8) < 1e-3),
    ("soit $63\\,\\%$ de $E$", approx(100 * (1 - exp(-1)), "63")),
    ("on obtiendrait $200$, qui s’exprime en $\\mathrm{s^{-1}}$", R2 / L2 == 200),
    ("soit environ $4{,}6\\,\\tau$", approx(log(100), "4,6")),
    ("le courant ne vaut que $63\\,\\mathrm{mA}$ à l’instant $\\tau$", approx(I2 * (1 - exp(-1)) * 1e3, "63")),
    ("il faut $23\\,\\mathrm{ms}$ pour atteindre $99\\,\\%$", approx(TAU2 * log(100) * 1e3, "23")),
    ("la charge serait dix fois plus rapide", abs(TAU1 / (1e3 * C1) - 10) < 1e-9),
    ("elle dissiperait toujours $7{,}2\\,\\mathrm{mJ}$", approx(C1 * E1 ** 2 / 2 * 1e3, "7,2")),
    ("passe brusquement de $0$ à $10\\,\\mathrm{V}$", E2 == 10),
    ("il vaut toujours $100\\,\\mathrm{mA}$ juste après $t_0$", approx(I2 * (1 - exp(-T02 / TAU2)) * 1e3, "100")),
    ("s’il s’annulait en une microseconde", True),
    ("on trouverait $Q = 0{,}2$ au lieu de $5$", abs(Z3 / 20 - 5) < 1e-12),
    ("$Q = 5$ et le régime est pseudo-périodique", Z3 / 20 > 0.5),
    ("$Q = \\dfrac{1}{2}$ et il est critique", abs(Z3 / 200 - 0.5) < 1e-12),
    ("$Q = \\dfrac{1}{4}$ et il est apériodique", Z3 / 400 < 0.5),
    ("l’amplitude est presque divisée par deux", 0.5 < exp(-LAM3 * T3) < 0.55),
    ("la pseudo-période serait plus longue de $15\\,\\%$", approx(100 * (1 / sqrt(1 - 1 / 4) - 1), "15")),
    ("elles sont très proches ici", abs(T3 / (2 * pi / W03) - 1) < 0.01),
    ("$u_C$ dépasse $E$ de $53\\,\\%$", approx(100 * exp(-LAM4 * T14), "53")),
    ("$u_C$ monte jusqu’à $7{,}6\\,\\mathrm{V}$ pour $E = 5{,}0\\,\\mathrm{V}$", approx(UMAX4, "7,6")),
    ("plus que les $12{,}5\\,\\mu\\mathrm{J}$ de l’état final", WSTOCK_MAX > C4 * E4 ** 2 / 2),
    ("$12{,}5\\,\\mu\\mathrm{J}$ dissipés par effet Joule", approx(WJ4_FIN * 1e6, "12,5")),
    ("l’autre moitié, $7{,}2\\,\\mathrm{mJ}$, est dissipée par effet Joule", approx(WJ1_FIN * 1e3, "7,2")),
):
    P.ecrit(frag)
    ok(juste, f"valeur fausse dans : {frag}")
# la plus rapide sans oscillation : le régime critique revient sous 1 % de U₀ avant l'apériodique, et sans changer de signe
def retour(r, seuil=0.01):
    """Instant à partir duquel |u_C| reste sous 1 % de U₀."""
    return max(t for t in GRILLE3 if abs(NUM3[r][t]) >= seuil * U03)


ok(retour(200.0) < retour(400.0) and min(NUM3[200.0].values()) > -1e-9 and min(NUM3[400.0].values()) > -1e-9 and min(NUM3[20.0].values()) < -5,
   "régimes : le critique revient le plus vite sans oscillation, l'apériodique est plus lent, le pseudo-périodique oscille")
ok(abs(Z3 / 20 * (20 / sqrt(L3 / C3)) - 1) < 1e-12, "Q diminue quand R augmente (Q = 100 Ω / R)")
# l'énergie fournie par le générateur repasse par un maximum (le courant change de signe) : « l'excédent repart vers le générateur »
ok(max(WG4N) * 1e6 > 38 and approx(max(WG4N) * 1e6, "38") and min(I4N) < 0, "énergie du générateur : maximum de 38 µJ, puis le courant change de signe")
for frag in ("le courant est discontinu à la fermeture, alors que la tension $u_C$ est continue",
             "quelle que soit la valeur de $R$", "la bobine se comporte alors comme un fil", "sans discontinuité",
             "c’est le rôle de la diode de roue libre", "Dans un RLC série, $Q$ diminue quand $R$ augmente",
             "c’est au contraire celui qui ramène $u_C$ à $0$ le plus vite sans oscillation", "la tension du condensateur dépasse $E$",
             "la moitié de l’énergie fournie est perdue", "L’excédent repart vers le générateur ou est dissipé",
             "car $i$ désigne le courant", "en convention récepteur"):
    P.ecrit(frag)

# ---------------------------------------------------------------- 3. figures
noms = [f["nom"] for f in P.info["figures"]]
for nom_v, v_fig, v in (("τ (ex. 1)", FIG.EX1_TAU, TAU1), ("τ (ex. 2)", FIG.EX2_TAU, TAU2), ("I (ex. 2)", FIG.EX2_I, I2), ("ω0 (ex. 3)", FIG.EX3_W0, W03),
                        ("ω0 (ex. 4)", FIG.EX4_W0, W04), ("Q (ex. 4)", FIG.EX4_Q, Q4), ("λ (ex. 4)", FIG.EX4_LAMBDA, LAM4), ("ω (ex. 4)", FIG.EX4_W, OM4),
                        ("t1 (ex. 4)", FIG.EX4_T1, T14)):
    ok(abs(v_fig - v) <= 1e-9 * max(1, abs(v)), f"figures : {nom_v} ({v_fig} au lieu de {v})")


def courbes(nom):
    return [[(float(x), float(y)) for x, y in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", pts)]
            for pts in re.findall(r"\\addplot\[[^\]]*\] coordinates \{([^}]*)\}", FIG.FIGURES[nom])]


def trace(nom, fn, quoi, tol=2e-3, mini=20, tous=False):
    """Une courbe de la figure suit fn ; avec tous=True, chaque courbe de plus de `mini` points la suit (courbe en plusieurs arcs)."""
    bonne = [len(c) > mini and all(abs(y - fn(x)) <= tol * max(1, abs(fn(x))) for x, y in c) for c in courbes(nom)]
    longues = [len(c) > mini for c in courbes(nom)]
    ok(all(b for b, l in zip(bonne, longues) if l) and any(bonne) if tous else any(bonne), f"figure {nom} : courbe {quoi}")


def segment(nom, a, b, quoi, tol=2e-3):
    ok(any(len(c) == len([a, b]) + 1 or len(c) >= 2 for c in courbes(nom)) and
       any(abs(c[0][0] - a[0]) < tol and abs(c[0][1] - a[1]) < tol and abs(c[-1][0] - b[0]) < tol and abs(c[-1][1] - b[1]) < tol for c in courbes(nom)),
       f"figure {nom} : {quoi}")


def point(nom, x, y, quoi):
    ok(f"(axis cs:{x:.4f},{y:.4f}) circle" in FIG.FIGURES[nom], f"figure {nom} : {quoi} en ({x:.4f} ; {y:.4f})")


# exercice 1 (t en s, u en V, i en mA, énergies en mJ)
trace(noms[2], lambda x: E1 * (1 - exp(-x / TAU1)), "u_C = E(1 − e^(−t/τ))")
segment(noms[2], (0, 0), (TAU1, E1), "tangente à l'origine jusqu'à (τ ; E)")
point(noms[2], TAU1, E1 * (1 - exp(-1)), "point à t = τ")
point(noms[2], 3.0, E1 * (1 - exp(-3)), "point à t = 3τ")
ok(f"(axis cs:0.0000,{E1:.4f}) -- (axis cs:5.3000,{E1:.4f})" in FIG.FIGURES[noms[2]], "figure de charge : asymptote u = E")
trace(noms[3], lambda x: E1 / R1 * 1e3 * exp(-x / TAU1), "i = (E/R) e^(−t/τ)")
segment(noms[3], (0, E1 / R1 * 1e3), (TAU1, 0), "tangente à l'origine jusqu'à (τ ; 0)")
segment(noms[3], (-1.15, 0), (0, 0), "courant nul avant la fermeture")
point(noms[3], 0, E1 / R1 * 1e3, "saut à E/R")
barres = re.findall(r"\\fill\[[^\]]*\] \(([\d.]+),0\) rectangle \(([\d.]+),([\d.]+)\)", FIG.FIGURES[noms[4]])
ok([round(float(h) / 0.2, 6) for _, _, h in barres] == [round(C1 * E1 ** 2 * 1e3, 6), round(C1 * E1 ** 2 / 2 * 1e3, 6), round(C1 * E1 ** 2 / 2 * 1e3, 6)]
   and len({round(float(b) - float(a), 6) for a, b, _ in barres}) == 1, f"figure du bilan : hauteurs des barres {barres}")
ok(all(s in FIG.FIGURES[noms[4]] for s in ("$= 14{,}4$ mJ", "$= 7{,}2$ mJ")), "figure du bilan : 14,4 et 7,2 mJ")
# exercice 2 (t en ms, i en mA, tensions en V)
trace(noms[7], lambda x: I2 * 1e3 * (1 - exp(-x / (TAU2 * 1e3))), "i = (E/R)(1 − e^(−t/τ))")
segment(noms[7], (0, 0), (TAU2 * 1e3, I2 * 1e3), "tangente à l'origine jusqu'à (τ ; E/R)")
point(noms[7], TAU2 * 1e3, I2 * 1e3 * (1 - exp(-1)), "point à t = τ")
trace(noms[8], lambda x: E2 * exp(-x / (TAU2 * 1e3)), "u_L = E e^(−t/τ)")
trace(noms[8], lambda x: E2 * (1 - exp(-x / (TAU2 * 1e3))), "u_R = E − u_L")
point(noms[8], TAU2 * 1e3 * log(2), E2 / 2, "croisement à τ ln 2")


def i_ex2(x):
    tt = x / 1e3
    return I2 * 1e3 * ((1 - exp(-tt / TAU2)) if tt < T02 else (1 - exp(-T02 / TAU2)) * exp(-(tt - T02) / TAU2))


trace(noms[9], i_ex2, "établissement puis rupture (chaque arc)", tol=5e-3, tous=True)
ok(sum(1 for c in courbes(noms[9]) if len(c) > 20) == 2 and all(abs(c[-1][0] - T02 * 1e3) < 1e-9 or abs(c[0][0] - T02 * 1e3) < 1e-9
                                                                 for c in courbes(noms[9]) if len(c) > 20), "figure de rupture : deux arcs raccordés en t₀")
segment(noms[9], (T02 * 1e3, I2 * 1e3), (T02 * 1e3 + TAU2 * 1e3, 0), "tangente en t₀ jusqu'à t₀ + τ")
ok(f"(axis cs:{T02 * 1e3:.4f},0.0000) -- (axis cs:{T02 * 1e3:.4f}," in FIG.FIGURES[noms[9]], "figure de rupture : pointillés en t₀")
# exercice 3 (t en ms, u en V) : chaque courbe comparée à l'intégration numérique
for r in (20.0, 200.0, 400.0):
    trace(noms[12], lambda x, r=r: U3[r](x / 1e3)[0], f"u_C pour R = {r:g} Ω (intégration numérique)", mini=200)
trace(noms[13], lambda x: U03 * exp(-LAM3 * x / 1e3) * (math.cos(OM3 * x / 1e3) + LAM3 / OM3 * math.sin(OM3 * x / 1e3)), "u_C pseudo-périodique")
trace(noms[13], lambda x: U03 * exp(-LAM3 * x / 1e3), "enveloppe +U₀ e^(−λt)")
trace(noms[13], lambda x: -U03 * exp(-LAM3 * x / 1e3), "enveloppe −U₀ e^(−λt)")
for k in range(3):
    point(noms[13], k * T3 * 1e3, U03 * exp(-LAM3 * k * T3), f"maximum n° {k}")
ok(f"(axis cs:0,11.3) -- (axis cs:{T3 * 1e3:.4f},11.3)" in FIG.FIGURES[noms[13]], "figure pseudo-période : flèche de longueur T")
for k in range(1, 3):
    ok(abs(FIG.ex3_u(k * T3, 20.0) - U03 * exp(-LAM3 * k * T3)) < 1e-9, f"maximum n° {k} sur l'enveloppe")
# exercice 4
rayon = FIG.RAYON_W0
pts = [(float(x), float(y)) for x, y in re.findall(r"\\fill\[otRed\] \((-?[\d.]+),(-?[\d.]+)\) circle", FIG.FIGURES[noms[16]])]
ok(len(pts) == 2 and all(abs(sqrt(x * x + y * y) - rayon) < 2e-3 for x, y in pts) and abs(pts[0][1] + pts[1][1]) < 1e-9
   and abs(pts[0][0] + LAM4 / W04 * rayon) < 1e-3 and abs(abs(pts[0][1]) - OM4 / W04 * rayon) < 1e-3, f"plan complexe : racines −λ ± jω sur le cercle ω0 {pts}")
ok(f"(0,0) circle ({rayon})" in FIG.FIGURES[noms[16]], "plan complexe : cercle de rayon ω0")
trace(noms[17], lambda x: S4(x / 1e3)[0], "u_C (intégration numérique)", mini=300)
point(noms[17], T14 * 1e3, UMAX4, "premier maximum")
ok(f"(axis cs:0.0000,{E4:.4f}) -- (axis cs:3.1000,{E4:.4f})" in FIG.FIGURES[noms[17]], "figure de la réponse : asymptote u = E")
def stockee(x):
    v = S4(x / 1e3)
    return (C4 * v[0] ** 2 / 2 + L4 * (C4 * v[1]) ** 2 / 2) * 1e6


for quoi, ref in (("fournie par le générateur", lambda x: S4(x / 1e3)[2] * 1e6), ("stockée dans L et C", stockee),
                  ("dissipée par effet Joule", lambda x: S4(x / 1e3)[3] * 1e6)):
    trace(noms[18], ref, f"énergie {quoi} (intégration numérique de E i et de R i²)", mini=300)


# circuits : flèches de tension en convention récepteur (opposées au courant dans R, L, C), en convention générateur pour E
def fleches(nom):
    code = FIG.FIGURES[nom]
    motif = r"\\draw\[{}[^\n]*?\}}\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\);\n[^\n]*\{{(\$[^$]+\$)\}}"
    vert = re.findall(motif.format("otGreenDark"), code)
    orange = re.findall(motif.format("otOrange"), code)
    sens = {}
    for x1, y1, x2, y2, lab in vert + orange:
        dx, dy = float(x2) - float(x1), float(y2) - float(y1)
        sens[lab] = "droite" if dx > 0.05 else "gauche" if dx < -0.05 else "haut" if dy > 0.05 else "bas"
    return sens


ATTENDU = {
    noms[0]: {"$E$": "haut", "$u_R$": "gauche", "$u_C$": "haut", "$i$": "droite"},
    noms[1]: {"$E$": "haut", "$u_R$": "gauche", "$u_C$": "haut", "$i$": "droite"},
    noms[5]: {"$E$": "haut", "$u_R$": "gauche", "$u_L$": "haut", "$i$": "bas"},
    noms[6]: {"$E$": "haut", "$u_R$": "gauche", "$u_L$": "haut", "$i$": "bas"},
    noms[10]: {"$u_R$": "gauche", "$u_C$": "haut", "$u_L$": "bas", "$i$": "droite"},
    noms[11]: {"$u_R$": "gauche", "$u_C$": "haut", "$u_L$": "bas", "$i$": "droite"},
    noms[14]: {"$E$": "haut", "$u_R$": "gauche", "$u_L$": "haut", "$u_C$": "haut", "$i$": "droite"},
    noms[15]: {"$E$": "haut", "$u_R$": "gauche", "$u_L = E$": "haut", "$i$": "droite"},
}
for nom, attendu in ATTENDU.items():
    ok(fleches(nom) == attendu, f"figure {nom} : sens des flèches {fleches(nom)} au lieu de {attendu}")
# commutateur : en position 1 dans l'énoncé de l'ex. 2 ; interrupteur ouvert dans les énoncés, fermé dans les corrigés
ok("\\draw[otInk, line width=0.9pt] (1.6,2.4) -- (1.0,2.4);" in FIG.FIGURES[noms[5]], "commutateur de l'ex. 2 en position 1")
for i, ferme in ((0, False), (1, True), (10, False), (11, True), (14, False), (15, True)):
    code = FIG.FIGURES[noms[i]]
    ouvert = re.search(r"-- \((-?[\d.]+),(-?[\d.]+)\);\n  \\fill\[otInk\] \((-?[\d.]+),[\d.]+\) circle \(1.6pt\);\n  \\draw\[[^\]]*fill=white\]", code)
    ok(ouvert is not None and (abs(float(ouvert.group(2)) - float(re.search(r"circle \(1.6pt\);\n  \\draw\[[^\]]*\] \((-?[\d.]+),(-?[\d.]+)\)", code).group(2))) < 1e-9) == ferme,
       f"figure {noms[i]} : interrupteur {'fermé' if ferme else 'ouvert'}")
# énoncés : aucune réponse dans les figures
for i in (0, 5, 10, 14):
    code = FIG.FIGURES[noms[i]]
    ok(not re.search(r"\\tau|\\omega|Q =|mA|mJ|tend|maximum|critique", code), f"figure d'énoncé {noms[i]} : elle donne une réponse")

# ---------------------------------------------------------------- 4. textes des images, forme, FAQ
P.textes_images(
    ["E = 12 V", "R = 10 kΩ", "C = 100 µF", "τ = RC = 1,0 s", "tend vers E = 12 V", "(7,6 V, soit 63 % de E)", "à t = 3 s (95 % de E)", "E/R = 1,2 mA",
     "à t = τ = 1,0 s", "CE² = 14,4 mJ", "en stocke 7,2 mJ", "en dissipe 7,2 mJ", "E = 10 V", "R = 100 Ω", "L = 0,50 H", "t₀ = 50 ms",
     "τ = L/R = 5,0 ms", "E/R = 100 mA", "il vaut 63 mA", "t = τ ln 2 ≈ 3,5 ms", "chacune vaut 5 V", "½LI² = 2,5 mJ", "5 ms après t₀",
     "L = 0,10 H", "C = 10 µF", "U₀ = 10 V", "R = 20 Ω", "Q = 5", "R = 200 Ω", "Q = 1/2", "R = 400 Ω", "Q = 1/4", "T ≈ 6,3 ms", "τ = 2L/R = 10 ms",
     "e^(−T/τ) ≈ 0,53", "E = 5,0 V", "R = 40 Ω", "L = 10 mH", "C = 1,0 µF", "λ = 2,0 × 10³ s⁻¹", "ω ≈ 9,8 × 10³ rad/s", "7,6 V, à t₁ = π/ω ≈ 0,32 ms",
     "jusqu’à 38 µJ", "CE² = 25 µJ", "passe par 29 µJ", "½CE² = 12,5 µJ", "croît vers 12,5 µJ"],
    enonces={0: r"τ|1,0 s|7,6|3,0|1,2 mA|14,4|7,2|e\^", 5: r"τ|5,0 ms|100 mA|2,5 mJ|23|63|e\^",
             10: r"ω|Q =|200 Ω|6,3|0,53|critique|pseudo|e\^", 14: r"ω|λ|Q =|7,6|0,32|500|25 µJ|12,5|pseudo|dépass|e\^"},
)
ok(approx(2 * L3 / 20 * 1e3, "10") and approx(TAU2 * 1e3, "5") and approx(max(WG4N) * 1e6, "38"), "textes des images : 10 ms, 5 ms, 38 µJ")

P.forme(questions=(4, 4, 3, 4), nb_liens=3,
        retours=["physique-chimie/electrocinetique", "formulaires/equations-differentielles", "physique-chimie/lois-de-l-electricite"],
        commandes=("displaystyle", "omega", "lambda", "tau", "pi", "cos", "sin", "quad", "geqslant", "Omega", "mu", "infty", "delta", "pm", "begin", "end"))

P.faq(
    [("τ = 2 200 × 470 × 10⁻⁶ ≈ 1,03 s", approx(2200 * 470e-6, "1,03")),
     ("1 − e^(−1) ≈ 0,63", approx(1 - exp(-1), "0,63")),
     ("atteint 6,3 V au bout de 0,20 s, alors τ = 0,20 s", approx(0.63 * 10, "6,3")),
     ("½ × 0,20 × 2,0² = 0,40 J", approx(0.5 * 0.20 * 2.0 ** 2, "0,40")),
     ("R_c = 2√(10⁶) = 2 000 Ω ; avec R = 500 Ω, le circuit oscille", 2 * sqrt(1.0 / 1.0e-6) == 2000 and 500 < 2000),
     ("le courant saute à 9/1 000 = 9 mA", 9 / 1000 == 0.009),
     ("le générateur fournit 0,20 J, dont 0,10 J sont perdus", approx(2.0e-3 * 10 ** 2, "0,20") and approx(2.0e-3 * 10 ** 2 / 2, "0,10"))],
    deja=["470", "0{,}40", "2\\,000\\,\\Omega", "9\\,\\mathrm{mA}", "2{,}0\\,\\mathrm{mF}", "6{,}3\\,\\mathrm{V}", "2{,}2"],
)
P.fin()
