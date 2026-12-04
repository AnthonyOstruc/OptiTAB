# -*- coding: utf-8 -*-
"""Figures du quiz « Équilibre chimique et sens d'évolution » (physique-chimie Terminale, notion 438).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : barres d'état final, vitesses opposées, taux d'avancement, axe de Q_r).
Données dans POINTS, recoupées par verif_quiz.py ; réponses en vert.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig438_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
tikz, axe = _c.tikz, _c.axe


def x_eq(K, c):
    """Avancement volumique à l'équilibre de HA + H2O <=> A- + H3O+ (racine positive)."""
    return (-K + math.sqrt(K * K + 4 * K * c)) / 2


def barres(acide, base, pct, titre, pas=1.25):
    """État final d'un acide faible : acide restant, ions formés (en % de l'acide apporté)."""
    R, P = "otOrange!85!black", "otNavy"
    c = [r"\begin{tikzpicture}", r"\draw[otMuted,line width=0.7pt] (-0.55,0) -- (%.2f,0);" % (2 * pas + 0.6)]
    c += _c._barre(0, 100 - pct, acide, R) + _c._barre(pas, pct, "H3O+", P) + _c._barre(2 * pas, pct, base, P)
    c += [rf"\node[titreN,anchor=south,text=otGreenDark] at ({pas:.2f},2.78) {{{titre}}};",
          r"\node[legG,anchor=north,align=center] at (%.2f,-0.62) {en \%% de la quantité\\d'acide apportée};" % pas,
          r"\end{tikzpicture}"]
    return "\n".join(c)


# --------------------------------------------------------------- a3 : acide fluorhydrique, c = 1,0e-2, pH = 2,64
A3 = dict(K=6.8e-4, c=1.0e-2, ph=2.64)
A3["tau"] = 10 ** -A3["ph"] / A3["c"]
POINTS["a3"] = A3
FIGURES["a3_corrige"] = barres("HF", "F-", round(100 * A3["tau"]), r"non totale : $\tau \approx 0{,}23$")

# --------------------------------------------------------------- a4 : vitesses des réactions opposées
POINTS["a4"] = dict(v0=10, veq=3.5, k=0.3, t_eq=17)
FIGURES["a4_enonce"] = _c.vitesses(10, 3.5, 0.3, 40, "s", "e", t_eq=17)
FIGURES["a4_corrige"] = _c.vitesses(10, 3.5, 0.3, 40, "s", "e", corrige=True, t_eq=17)

# --------------------------------------------------------------- b5 : le taux d'avancement de HF dépend de c, pas K
K_HF = A3["K"]
_pts = " ".join(f"({10 ** (-4.0 + 2.7 * i / 120):.6e},{x_eq(K_HF, 10 ** (-4.0 + 2.7 * i / 120)) / 10 ** (-4.0 + 2.7 * i / 120):.4f})"
                for i in range(121))
_mes = [(1.0e-2, x_eq(K_HF, 1.0e-2) / 1.0e-2), (1.0e-3, x_eq(K_HF, 1.0e-3) / 1.0e-3)]
POINTS["b5"] = _mes
OPT_B5 = (r"width=6.4cm, height=5.0cm, xmode=log, xmin=8e-5, xmax=6e-2, ymin=0, ymax=1.0, "
          r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
          r"y label style={at={(rel axis cs:0,1)},anchor=south}, "
          r"xtick={1e-4,1e-3,1e-2}, ytick={0,0.2,...,0.8}, "
          r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
          r"xlabel={$c$ (mol$\cdot$L$^{-1}$)}, ylabel={$\tau$}")
FIGURES["b5_corrige"] = tikz(axe(OPT_B5,
    f"\\addplot[{_c.NAVY}, smooth] coordinates {{{_pts}}};\n"
    + r"\addplot[only marks, mark=*, mark size=2.0pt, otGreenDark] coordinates {"
    + " ".join(f"({c:.6e},{t:.4f})" for c, t in _mes) + "};\n"
    + r"\node[legV,anchor=west,fill=white] at (axis cs:1.25e-3,0.62) {$\tau \approx 0{,}55$};" + "\n"
    + r"\node[legV,anchor=west,fill=white] at (axis cs:1.25e-2,0.30) {$\tau \approx 0{,}23$};" + "\n"
    + r"\node[legG,anchor=west,fill=white] at (axis cs:1.2e-4,0.12) {$K = 6{,}8 \times 10^{-4}$ partout};" + "\n"))

# --------------------------------------------------------------- c3 : I2 + I- <=> I3-, K = 7,1e2 ; Qr,i = 2,0e3
C3 = dict(K=7.1e2, I3=0.020, I2=1.0e-3, I=0.010)
C3["Q"] = C3["I3"] / (C3["I2"] * C3["I"])
POINTS["c3"] = C3
_ech = 6.0 / 2500
FIGURES["c3_corrige"] = _c.axe_qr(C3["K"] * _ech, [(C3["Q"] * _ech, "état initial", r"$2{,}0 \times 10^{3}$", "i")],
                                  r"$K = 7{,}1 \times 10^{2}$", 6.4).replace(
    r"\end{tikzpicture}", r"\node[leg,text=otGreenDark,anchor=north] at (3.2,-0.95) {$Q_{\mathrm{r,i}} > K$ : \cm{I3-} se dissocie};"
    "\n" r"\end{tikzpicture}")

# --------------------------------------------------------------- épreuve : acide propanoïque, K = 1,3e-5, c = 5,0e-3
EX = dict(K=1.3e-5, c=5.0e-3, base_ajout=1.0e-2)
EX["x"] = x_eq(EX["K"], EX["c"])
EX["ph"] = -math.log10(EX["x"])
EX["tau"] = EX["x"] / EX["c"]
EX["Q"] = EX["base_ajout"] * EX["x"] / (EX["c"] - EX["x"])
POINTS["ex"] = EX
FIGURES["x5_corrige"] = barres("C2H5COOH", "C2H5COO-", round(100 * EX["tau"]), r"$\tau \approx 0{,}050$ : $5\ \%$", pas=1.75)
# axe en échelle logarithmique : log10(Q) de -6 à -2 sur 6,4 cm
_lg = lambda q: (math.log10(q) + 6) / 4 * 6.4  # noqa: E731
FIGURES["x7_corrige"] = _c.axe_qr(_lg(EX["K"]), [(_lg(EX["Q"]), "après l'ajout", r"$5{,}2 \times 10^{-4}$", "i")],
                                  r"$K = 1{,}3 \times 10^{-5}$", 6.8).replace(
    r"\end{tikzpicture}", r"\node[legG,anchor=north] at (3.2,-0.95) {échelle logarithmique};" "\n"
    r"\node[leg,text=otGreenDark,anchor=north] at (3.2,-1.45) {$Q_{\mathrm{r,i}} \approx 40\,K$ : le pH remonte};" "\n" r"\end{tikzpicture}")
