# -*- coding: utf-8 -*-
"""Figures de la notion « Équilibre chimique et sens d'évolution » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Corrigés : ce que l'élève lit ou trace est en vert (otGreenDark).
"""
import math

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!85!black},
  titreN/.style={font=\otMedium\fontsize{9.5}{11.5}\selectfont,text=otNavy,inner sep=1.4pt},
}
"""

FIGURES = {}


def coords(points):
    return " ".join(f"({x:.3f},{y:.4f})" for x, y in points)


def axe(options, corps):
    return (r"\begin{axis}[otWeb, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            + r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*b):
    return "\\begin{tikzpicture}\n" + "".join(b) + "\\end{tikzpicture}"


def serie(f, t0, t1, n=160):
    return [(t0 + (t1 - t0) * i / n, f(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def courbe(pts, style=r"otNavy,line width=1.3pt"):
    return f"\\addplot[{style}, smooth] coordinates {{{coords(pts)}}};\n"


def segment(x0, y0, x1, y1, style):
    return f"\\draw[{style}] (axis cs:{x0:.4f},{y0:.4f}) -- (axis cs:{x1:.4f},{y1:.4f});\n"


def texte(x, y, contenu, style="leg", ancre="west"):
    return f"\\node[{style},anchor={ancre}] at (axis cs:{x},{y}) {{{contenu}}};\n"


GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt"
NAVY = r"otNavy,line width=1.3pt"
ORANGE = r"otOrange!85!black,line width=1.3pt"


# ====================================================================== vitesses des deux réactions opposées
def vitesses(v0, veq, k, tmax, unite_t, nom, corrige=False, t_eq=None):
    v1 = lambda t: veq + (v0 - veq) * math.exp(-k * t)  # noqa: E731
    v2 = lambda t: veq * (1 - math.exp(-k * t))  # noqa: E731
    corps = courbe(serie(v1, 0, tmax), NAVY) + courbe(serie(v2, 0, tmax), ORANGE)
    corps += (texte(tmax * 0.08, v0 * 0.9, r"$v_1$ : réaction directe", "legN")
              + texte(tmax * 0.55, veq * 0.45, r"$v_2$ : réaction inverse", "legO"))
    if corrige:
        corps += (segment(t_eq, 0, t_eq, veq, GUIDE_V)
                  + texte(t_eq + tmax * 0.02, veq * 1.45, r"$v_1 = v_2$ : équilibre", "legV"))
    elif t_eq is None:
        corps += texte(tmax * 0.55, veq * 1.55, r"$v_1 = v_2$ : équilibre dynamique", "legG")
    return tikz(axe(
        rf"width=6.6cm, height=4.8cm, xmin=0, xmax={tmax * 1.03}, ymin=0, ymax={v0 * 1.12}, "
        rf"xtick=\empty, ytick=\empty, xlabel={{$t$ ({unite_t})}}, ylabel={{vitesse}}" if nom == "c"
        else rf"width=6.6cm, height=4.8cm, xmin=0, xmax={tmax * 1.03}, ymin=0, ymax={v0 * 1.12}, "
        rf"xtick={{0,10,...,40}}, ytick=\empty, minor x tick num=1, xlabel={{$t$ ({unite_t})}}, ylabel={{vitesse}}",
        corps))


FIGURES["c_dynamique"] = vitesses(10, 3.0, 0.15, 40, "min", "c")
FIGURES["ex6_vitesses"] = vitesses(10, 4.0, 0.25, 40, "s", "e", t_eq=20)
FIGURES["ex6_vitesses_cor"] = vitesses(10, 4.0, 0.25, 40, "s", "e", corrige=True, t_eq=20)

# ====================================================================== critère d'évolution
FIGURES["c_critere"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.8pt,-{Stealth[length=2.4mm]}] (0,0) -- (8.2,0) node[leg,anchor=west] {$Q_{\mathrm{r}}$};
\draw[otInk,line width=0.8pt] (0,-0.12) -- (0,0.12);
\node[leg,anchor=north] at (0,-0.18) {$0$};
\draw[otNavy,line width=1.2pt] (4.0,-0.25) -- (4.0,0.25);
\node[legN,anchor=north] at (4.0,-0.3) {$K$};
\node[legN,anchor=south,align=center] at (4.0,0.35) {équilibre};
\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}] (0.6,1.05) -- (3.4,1.05);
\node[legV,anchor=north,align=center] at (2.0,-0.3) {$Q_{\mathrm{r,i}} < K$\\sens direct};
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (7.4,1.05) -- (4.6,1.05);
\node[legO,anchor=north,align=center] at (6.0,-0.3) {$Q_{\mathrm{r,i}} > K$\\sens inverse};
\node[legG,anchor=south] at (4.0,1.25) {$Q_{\mathrm{r}}$ évolue vers $K$};
\end{tikzpicture}"""


# ====================================================================== mutarotation du glucose
k = math.log(2) / 40  # demi-durée d'approche de 40 min
fa = lambda t: 36 + 64 * math.exp(-k * t)  # noqa: E731
fb = lambda t: 36 - 36 * math.exp(-k * t)  # noqa: E731
OPT11 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=310, ymin=0, ymax=108, xtick={0,50,...,300}, "
         r"ytick={0,20,...,100}, minor x tick num=1, xlabel={$t$ (min)}, ylabel={forme $\alpha$ (\%)}")
base11 = (courbe(serie(fa, 0, 300), NAVY) + courbe(serie(fb, 0, 300), ORANGE)
          + texte(28, 92, r"départ : $\alpha$ pur", "legN") + texte(60, 10, r"départ : $\beta$ pur", "legO"))
FIGURES["ex11_glucose"] = tikz(axe(OPT11, base11))
FIGURES["ex11_glucose_cor"] = tikz(axe(OPT11, base11 + segment(0, 36, 300, 36, GUIDE_V)
                                       + texte(150, 46, r"même état final : $36\ \%$", "legV")))


# ====================================================================== cours : état final, totale ou non totale
def _barre(x, pct, espece, couleur):
    h = 2.2 * pct / 100
    out = []
    if h > 0:
        out.append(rf"\filldraw[draw={couleur},fill={couleur}!35,line width=0.7pt] ({x - 0.27:.2f},0) rectangle ({x + 0.27:.2f},{h:.3f});")
    out.append(rf"\node[leg,anchor=south] at ({x:.2f},{h + 0.04:.3f}) {{${pct}\ \%$}};")
    out.append(rf"\node[leg,anchor=north] at ({x:.2f},-0.08) {{\cm{{{espece}}}}};")
    return out


_R, _P = "otOrange!85!black", "otNavy"
_c = [r"\begin{tikzpicture}",
      r"\draw[otMuted,line width=0.7pt] (-0.55,0) -- (2.55,0);",
      r"\draw[otMuted,line width=0.7pt] (2.95,0) -- (7.1,0);"]
_c += _barre(0, 0, "HCl", _R) + _barre(1.0, 100, "H3O+", _P) + _barre(2.0, 100, "Cl-", _P)
_c += _barre(3.6, 96, "CH3COOH", _R) + _barre(5.05, 4, "H3O+", _P) + _barre(6.5, 4, "CH3COO-", _P)
_c += [r"\node[titreN,anchor=south] at (1.0,2.78) {totale : $\tau = 1$};",
       r"\node[titreN,anchor=south] at (5.05,2.78) {non totale : $\tau = 0{,}04$};",
       r"\node[legG,anchor=north,align=center] at (3.3,-0.62) {hauteur : quantité finale, en \%\\de la quantité d’acide apportée};",
       r"\end{tikzpicture}"]
FIGURES["c_barres"] = "\n".join(_c)

# ====================================================================== cours : Q_r tend vers K quel que soit le départ
_q1 = lambda t: 1 - 0.8 * math.exp(-t / 2)  # noqa: E731
_q2 = lambda t: 1 + 1.5 * math.exp(-t / 2)  # noqa: E731
FIGURES["c_qr_temps"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=10.5, ymin=0, ymax=2.8, xtick=\empty, ytick={1}, "
    r"yticklabels={$K$}, xlabel={$t$}, ylabel={$Q_{\mathrm{r}}$}, minor tick num=0",
    segment(0, 1, 10.5, 1, GUIDE_G)
    + courbe(serie(_q1, 0, 10), r"otGreenDark,line width=1.3pt")
    + courbe(serie(_q2, 0, 10), ORANGE)
    + texte(1.2, 2.45, r"$Q_{\mathrm{r,i}} > K$ : sens inverse", "legO")
    + texte(1.6, 0.35, r"$Q_{\mathrm{r,i}} < K$ : sens direct", "legV")
    + texte(6.6, 1.25, r"équilibre", "legG")))


# ====================================================================== corrigés : placer Q_r,i par rapport à K
def axe_qr(K_x, pts, K_lab, longueur=7.6):
    """pts : liste (x, nom, étiquette sous l'axe, sens) avec sens 'd' (direct), 'i' (inverse) ou ''."""
    c = [r"\begin{tikzpicture}",
         rf"\draw[otMuted,line width=0.8pt,-{{Stealth[length=2.4mm]}}] (0,0) -- ({longueur},0) node[leg,anchor=west] {{$Q_{{\mathrm{{r}}}}$}};",
         rf"\draw[otNavy,line width=1.3pt] ({K_x},-0.22) -- ({K_x},0.22);",
         rf"\node[legN,anchor=north] at ({K_x},-0.26) {{{K_lab}}};"]
    for x, nom, sous, sens in pts:
        couleur = {"d": "otGreenDark", "i": "otOrange!85!black", "": "otNavy"}[sens]
        c.append(rf"\fill[{couleur}] ({x},0) circle (0.085);")
        c.append(rf"\node[leg,anchor=south] at ({x},0.14) {{{nom}}};")
        if sous:
            c.append(rf"\node[leg,anchor=north] at ({x},-0.26) {{{sous}}};")
        if sens == "d":
            c.append(rf"\draw[otGreenDark,line width=1.1pt,-{{Stealth[length=2.4mm]}}] ({x + 0.15},0.95) -- ({K_x - 0.2},0.95);")
            c.append(rf"\node[legV,anchor=south] at ({(x + K_x) / 2:.2f},1.02) {{sens direct}};")
        if sens == "i":
            c.append(rf"\draw[otOrange!85!black,line width=1.1pt,-{{Stealth[length=2.4mm]}}] ({x - 0.15},0.95) -- ({K_x + 0.2},0.95);")
            c.append(rf"\node[legO,anchor=south] at ({(x + K_x) / 2:.2f},1.02) {{sens inverse}};")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


FIGURES["ex3_axe_cor"] = axe_qr(2.8, [(0, "M1", r"$0$", "d"), (2.8, "M3", "", ""),
                                      (5.0, "M2", r"$2{,}5 \times 10^{2}$", "i")],
                                r"$K = 1{,}4 \times 10^{2}$", 6.0)
FIGURES["ex9_axe_cor"] = axe_qr(1.75, [(0.45, "exp. 1", r"$0{,}10$", "d"), (5.1, "exp. 2", r"$1{,}0$", "i")],
                                r"$K = 0{,}31$", 6.0)

# ====================================================================== cours : mettre en évidence le caractère non total
def _tube(x, couleur, haut, bas):
    return "\n".join([
        rf"\fill[{couleur}] ({x - 0.33:.2f},1.9) -- ({x - 0.33:.2f},0.35) arc[start angle=180,end angle=360,radius=0.33] -- ({x + 0.33:.2f},1.9) -- cycle;",
        rf"\draw[otInk,line width=0.8pt] ({x - 0.33:.2f},2.75) -- ({x - 0.33:.2f},0.35) arc[start angle=180,end angle=360,radius=0.33] -- ({x + 0.33:.2f},2.75);",
        rf"\node[leg,anchor=south,align=center] at ({x},2.85) {{{haut}}};",
        rf"\node[leg,anchor=north,align=center] at ({x},-0.1) {{{bas}}};"])


FIGURES["c_ajout"] = "\n".join([
    r"\begin{tikzpicture}[x=1cm,y=1cm]",
    _tube(0, "red!45!orange!70", r"état final", r"témoin"),
    _tube(2.6, "red!75!black", r"plus foncé", r"$+$ ions \cm{Fe^3+}"),
    _tube(5.2, "red!75!black", r"plus foncé", r"$+$ ions \cm{SCN-}"),
    r"\node[legV,anchor=north,align=center] at (2.6,-0.85) {chaque ajout forme encore du complexe rouge :\\les deux réactifs étaient encore présents};",
    r"\end{tikzpicture}"])

# ====================================================================== cours et exercice 5 : le taux d'avancement dépend de c, pas K
def _tau(c, K=1.7e-5):
    x = (-K + math.sqrt(K * K + 4 * K * c)) / 2
    return x / c


_pts_tau = " ".join(f"({10 ** (-4.2 + 3.4 * i / 120):.6e},{_tau(10 ** (-4.2 + 3.4 * i / 120)):.4f})" for i in range(121))
OPT_TAU = (r"width=6.6cm, height=5.0cm, xmode=log, xmin=5e-5, xmax=2e-1, ymin=0, ymax=0.45, "
           r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
           r"y label style={at={(rel axis cs:0,1)},anchor=south}, "
           r"xtick={1e-4,1e-3,1e-2,1e-1}, ytick={0,0.1,...,0.4}, "
           r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
           r"xlabel={$c$ (mol$\cdot$L$^{-1}$)}, ylabel={$\tau$}")
FIGURES["c_tau"] = tikz(axe(OPT_TAU,
    f"\\addplot[{NAVY}, smooth] coordinates {{{_pts_tau}}};\n"
    + r"\node[legN,anchor=west] at (axis cs:2e-3,0.32) {plus diluée : $\tau$ plus grand};" + "\n"
    + r"\node[legG,anchor=west] at (axis cs:2e-3,0.25) {$K = 1{,}7 \times 10^{-5}$ partout};" + "\n"))
_mes5 = [(1.0e-3, 0.124), (2.0e-3, 0.0893), (5.0e-3, 0.0573), (1.0e-2, 0.0409)]
_pts_tau5 = " ".join(f"({10 ** (-3.3 + 2.55 * i / 100):.6e},{_tau(10 ** (-3.3 + 2.55 * i / 100)):.4f})" for i in range(101))
FIGURES["ex5_tau_cor"] = tikz(axe(OPT_TAU.replace("width=6.6cm", "width=6.2cm").replace("xmin=5e-5", "xmin=4e-4").replace("ymax=0.45", "ymax=0.2")
                                  .replace("xtick={1e-4,1e-3,1e-2,1e-1}", "xtick={1e-3,1e-2,1e-1}")
                                  .replace("ytick={0,0.1,...,0.4}", "ytick={0,0.05,...,0.2}")
                                  .replace("precision=1,", "precision=2,"),
    f"\\addplot[otNavy!55,line width=1.0pt, smooth] coordinates {{{_pts_tau5}}};\n"
    + r"\addplot[only marks, mark=*, mark size=2.0pt, otGreenDark] coordinates {"
    + " ".join(f"({c:.6e},{t:.4f})" for c, t in _mes5) + "};\n"
    + r"\node[legV,anchor=west] at (axis cs:1.3e-3,0.16) {mesures : $\tau$ augmente quand on dilue};" + "\n"
    + r"\node[legG,anchor=west] at (axis cs:1.3e-2,0.075) {modèle, $K = 1{,}7 \times 10^{-5}$};" + "\n"))

# ====================================================================== exercice 1 : trois taux d'avancement (corrigé)
FIGURES["ex1_tau_cor"] = "\n".join([
    r"\begin{tikzpicture}[x=5.0cm,y=1cm]",
    r"\draw[otMuted,line width=0.6pt] (0,0.4) -- (0,3.6);",
    r"\draw[otNavy,line width=0.9pt,dash pattern=on 3pt off 2pt] (1,0.4) -- (1,3.6) node[legN,anchor=south] {$\tau = 1$ : totale};",
    r"\fill[otGreen!45] (0,2.75) rectangle (1.0,3.25); \node[leg,anchor=east] at (-0.02,3.0) {A};",
    r"\node[legV,anchor=west] at (1.03,3.0) {$1{,}0$};",
    r"\fill[otOrange!45] (0,1.75) rectangle (0.13,2.25); \node[leg,anchor=east] at (-0.02,2.0) {B};",
    r"\node[legO,anchor=west] at (0.16,2.0) {$0{,}13$ : non totale};",
    r"\fill[otOrange!45] (0,0.75) rectangle (0.67,1.25); \node[leg,anchor=east] at (-0.02,1.0) {C};",
    r"\node[legO,anchor=west] at (0.70,1.0) {$0{,}67$};",
    r"\end{tikzpicture}"])

# ====================================================================== exercice 4 : ajout de thiocyanate (corrigé)
FIGURES["ex4_axe_cor"] = axe_qr(4.6, [(2.3, "après l’ajout", r"$70$", "d")], r"$K = 1{,}4 \times 10^{2}$", 6.2)

# ====================================================================== exercice 10 : dichotomie (corrigé)
_K10, _c10 = 1.8e-4, 5.0e-3
_f10 = lambda x: x * x / (_c10 - x) - _K10  # noqa: E731
_pts10 = " ".join(f"({x * 1e3:.4f},{_f10(x) * 1e4:.4f})" for x in [i * 1.6e-3 / 160 for i in range(161)])
FIGURES["ex10_dicho_cor"] = tikz(axe(
    r"width=6.1cm, height=5.0cm, xmin=0, xmax=1.7, ymin=-3.0, ymax=4.6, "
    r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
    r"y label style={at={(rel axis cs:0,1)},anchor=south}, "
    r"xtick={0.4,0.8,1.2,1.6}, ytick={-2,0,2,4}, "
    r"xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    r"xlabel={$x$ (mmol$\cdot$L$^{-1}$)}, ylabel={$f(x)$ ($10^{-4}$)}",
    f"\\addplot[{NAVY}, smooth] coordinates {{{_pts10}}};\n"
    + r"\draw[otMuted,line width=0.6pt] (axis cs:0,0) -- (axis cs:1.7,0);" + "\n"
    + r"\fill[otGreenDark] (axis cs:0.863,0) circle (2.2pt);" + "\n"
    + r"\node[legV,anchor=south east] at (axis cs:0.82,0.25) {$x \approx 0{,}863$};" + "\n"
    + "".join(rf"\draw[otOrange!85!black,line width=1.2pt,|-|] (axis cs:{a:.3f},{y}) -- (axis cs:{b:.3f},{y});" + "\n"
              for a, b, y in ((0, 1.249, -1.0), (0.624, 1.249, -1.5), (0.624, 0.937, -2.0), (0.780, 0.937, -2.5)))
    + r"\node[legO,anchor=west] at (axis cs:1.27,-1.5) {tours 2 à 5};" + "\n"
    + r"\node[legN,anchor=west] at (axis cs:0.15,3.6) {$f(x) = \frac{x^2}{c - x} - K$};" + "\n"))

# ====================================================================== corrigé : ampoule à décanter
_corps = (r"(-0.22,3.15) -- (-0.22,2.95) .. controls (-1.35,2.55) and (-1.25,1.15) .. (-0.1,0.25)"
          r" -- (0.1,0.25) .. controls (1.25,1.15) and (1.35,2.55) .. (0.22,2.95) -- (0.22,3.15)")
FIGURES["ex12_ampoule_cor"] = "\n".join([
    r"\begin{tikzpicture}",
    r"\begin{scope}",
    rf"\clip {_corps} -- cycle;",
    r"\fill[violet!28] (-2,1.75) rectangle (2,2.5);",
    r"\fill[otNavy!10] (-2,0) rectangle (2,1.75);",
    r"\end{scope}",
    rf"\draw[otInk,line width=0.9pt] {_corps};",
    r"\draw[otMuted,line width=0.6pt] (-0.86,1.75) -- (0.86,1.75);",
    r"\filldraw[draw=otInk,fill=otRule,line width=0.7pt] (-0.3,3.15) rectangle (0.3,3.45);",
    r"\draw[otInk,line width=0.9pt] (-0.1,0.25) -- (-0.1,-0.75);",
    r"\draw[otInk,line width=0.9pt] (0.1,0.25) -- (0.1,-0.75);",
    r"\filldraw[draw=otInk,fill=otRule,line width=0.7pt] (-0.42,-0.22) rectangle (0.42,-0.04);",
    r"\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.2mm]}] (-0.35,1.2) -- (-0.35,2.05);",
    r"\draw[otMuted,line width=0.5pt] (0.75,2.15) -- (1.45,2.15);",
    r"\draw[otMuted,line width=0.5pt] (0.75,1.0) -- (1.45,1.0);",
    r"\node[leg,anchor=west,align=left] at (1.5,2.15) {phase organique\\(cyclohexane) : \cm{I2}\\très concentré, violet};",
    r"\node[leg,anchor=west,align=left] at (1.5,1.0) {phase aqueuse :\\\cm{I2} peu concentré};",
    r"\node[legV,anchor=east,align=right] at (-1.3,1.6) {\cm{I2} passe\\dans le\\cyclohexane};",
    r"\end{tikzpicture}",
])


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
# Énoncé ex. 12 : l'ampoule à décanter au moment où l'on verse le cyclohexane (avant agitation)
FIGURES["en12_ampoule"] = "\n".join([
    r"\begin{tikzpicture}",
    r"\begin{scope}",
    rf"\clip {_corps} -- cycle;",
    r"\fill[otRule!25] (-2,1.75) rectangle (2,2.5);",
    r"\fill[orange!30] (-2,0) rectangle (2,1.75);",
    r"\end{scope}",
    rf"\draw[otInk,line width=0.9pt] {_corps};",
    r"\draw[otMuted,line width=0.6pt] (-0.86,1.75) -- (0.86,1.75);",
    r"\filldraw[draw=otInk,fill=otRule,line width=0.7pt] (-0.3,3.15) rectangle (0.3,3.45);",
    r"\draw[otInk,line width=0.9pt] (-0.1,0.25) -- (-0.1,-0.75);",
    r"\draw[otInk,line width=0.9pt] (0.1,0.25) -- (0.1,-0.75);",
    r"\filldraw[draw=otInk,fill=otRule,line width=0.7pt] (-0.42,-0.22) rectangle (0.42,-0.04);",
    r"\draw[otMuted,line width=0.5pt] (0.75,2.15) -- (1.45,2.15);",
    r"\draw[otMuted,line width=0.5pt] (0.75,1.0) -- (1.45,1.0);",
    r"\node[leg,anchor=west,align=left] at (1.5,2.15) {cyclohexane versé :\\incolore, sans diiode};",
    r"\node[leg,anchor=west,align=left] at (1.5,1.0) {solution aqueuse\\de diiode, brune};",
    r"\node[legG,anchor=north] at (0,-0.85) {avant agitation};",
    r"\end{tikzpicture}",
])
