# -*- coding: utf-8 -*-
"""Figures de la notion « Analyse asymptotique » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 11) : courbes en bleu marine,
éléments de réponse en vert (otGreenDark), objets secondaires en orange.
Compilation :
    python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les courbes sont tracées point par point à partir des fonctions Python
ci-dessous (module math) : les valeurs affichées sont exactement celles que
contrôle verif_468.py (qui importe ce module). Largeur visée ≤ 6,9 cm
(≈ 650 px) : affichage en taille réelle sur téléphone.
"""
import math

PI = math.pi
E = math.e

PREAMBULE_EXTRA = r"""
\tikzset{
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  legF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otInk,align=center},
  vert/.style={otGreenDark,line width=1.35pt},
  vertT/.style={otGreenDark,line width=1.1pt,dash pattern=on 4pt off 2.5pt},
  vertC/.style={otGreen,line width=1.2pt},
  orange/.style={otOrange!85!black,line width=1.2pt},
  orangeT/.style={otOrange!85!black,line width=1.0pt,dash pattern=on 4pt off 2.5pt},
  diag/.style={otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt},
  fin/.style={otMuted,line width=0.6pt},
  flecheV/.style={otGreenDark,line width=1.2pt,-{Stealth[length=2.4mm]}},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!80!black"
M = "otMuted"

FIGURES = {}
XLAB = {}
TOLERE = {}


# ------------------------------------------------------------------ outils
def _n(v):
    return f"{v:.4f}"


def segments(f, a, b, n=200, ymin=None, ymax=None):
    """Points (x, f(x)) de a à b, coupés en morceaux là où f sort de [ymin ; ymax]."""
    morceaux, cur = [], []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        try:
            y = f(x)
        except (ValueError, ZeroDivisionError):
            y = None
        dedans = y is not None and (ymin is None or y >= ymin) and (ymax is None or y <= ymax)
        if dedans:
            cur.append((x, y))
        elif cur:
            morceaux.append(cur)
            cur = []
    if cur:
        morceaux.append(cur)
    return morceaux


def plot(f, a, b, style="courbe", n=200, ymin=None, ymax=None):
    out = []
    for m in segments(f, a, b, n, ymin, ymax):
        if len(m) >= 2:
            out.append(rf"\addplot[{style}] coordinates {{" + " ".join(f"({x:.4f},{y:.4f})" for x, y in m) + "};")
    return "\n".join(out)


def plot_xy(xs, ys, style="courbe"):
    return rf"\addplot[{style}] coordinates {{" + " ".join(f"({x:.4f},{y:.4f})" for x, y in zip(xs, ys)) + "};"


def axe(opts, corps, apres="", style="otWeb"):
    return ("\\begin{tikzpicture}\n\\begin{axis}[" + style + ", " + opts + "]\n" + corps +
            "\n\\end{axis}\n" + apres + "\\end{tikzpicture}")


def lab(x, y, texte, anchor="west", coul=N, extra=""):
    return rf"\node[anchor={anchor},text={coul},inner sep=1.2pt{extra}] at (axis cs:{_n(x)},{_n(y)}) {{{texte}}};"


def pt(x, y, coul=N):
    return rf"\fill[{coul}] (axis cs:{_n(x)},{_n(y)}) circle (2.1pt);"


def ptv(x, y, coul=N):
    return rf"\draw[{coul},fill=white,line width=0.9pt] (axis cs:{_n(x)},{_n(y)}) circle (2.3pt);"


def notes(lignes, dy0=14, pas=13):
    """Notes centrées sous l'axe : lignes = [(style, texte)]."""
    return "".join(
        rf"\node[{st},anchor=north] at ([yshift=-{dy0 + k * pas}pt]current axis.south) {{{tx}}};" "\n"
        for k, (st, tx) in enumerate(lignes))


def echantillon(style):
    return rf"\tikz[baseline=-0.6ex]\draw[{style}] (0,0) -- (0.42,0);"


def legende(rangs, dy0=14, pas=14):
    """Légende sous l'axe : rangs = [[(style, texte), …], …], un rang par ligne."""
    out = []
    for k, rang in enumerate(rangs):
        contenu = r"\quad ".join(echantillon(st) + r"\, " + tx for st, tx in rang)
        out.append(rf"\node[legF,anchor=north] at ([yshift=-{dy0 + k * pas}pt]current axis.south) {{{contenu}}};")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ fonctions utilisées
def f_ecart(x):                       # cours I.4
    return math.sqrt(x * x + x)


def f_lnsqrt(x):                      # cours I.6
    return math.log(x) / math.sqrt(x)


def taylor_exp(n):
    return lambda x: sum(x ** k / math.factorial(k) for k in range(n + 1))


def taylor_ln(n):
    return lambda x: sum((-1) ** (k - 1) * x ** k / k for k in range(1, n + 1))


def f_extremum(x):                    # cours III.3
    return x * x * math.exp(-x)


def f_asymptote(x):                   # cours III.4 : sqrt(x^3 / (x - 1))
    return math.sqrt(x ** 3 / (x - 1))


def H(n):                             # nombres harmoniques
    return sum(1 / k for k in range(1, n + 1))


def tan_x_racine(n):                  # solution de tan x = x dans ]nπ ; nπ + π/2[
    x = n * PI + PI / 2               # point fixe de x ↦ nπ + π/2 − Arctan(1/x) (contractant)
    for _ in range(200):
        x = n * PI + PI / 2 - math.atan(1 / x)
    return x


def r_stirling(n):
    return math.factorial(n) / (math.sqrt(2 * PI * n) * (n / E) ** n)


def L_softplus(x):                    # exercice 1
    return math.log(1 + math.exp(x))


def xx(x):                            # exercice 4
    return math.exp(x * math.log(x)) if x > 0 else 1.0


def f_inv_sin(x):                     # exercice 5 : 1/sin x - 1/x, prolongée par 0
    if abs(x) < 1e-3:
        return x / 6 + 7 * x ** 3 / 360
    return 1 / math.sin(x) - 1 / x


def taylor_tan(n):                    # exercice 6
    c = {1: 1, 3: 1 / 3, 5: 2 / 15, 7: 17 / 315}
    return lambda x: sum(v * x ** k for k, v in c.items() if k <= n)


def cbrt(t):
    return math.copysign(abs(t) ** (1 / 3), t)


def f_cubique(x):                     # exercice 7
    return cbrt(x ** 3 - 3 * x * x + 4)


def f_recip(t):                       # exercice 9 : f(t) = t + e^t
    return t + math.exp(t)


def g_recip(x):                       # réciproque de f (dichotomie)
    lo, hi = min(x, 0.0) - 1.0, max(x, 1.0) + 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if f_recip(m) < x:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def suite_sin(n0=60):                 # exercice 10 : u_0 = 1, u_{n+1} = sin u_n
    u = [1.0]
    for _ in range(n0):
        u.append(math.sin(u[-1]))
    return u


def S_alt(n):                         # exercice 11
    return sum((-1) ** (k - 1) / k for k in range(1, n + 1))


def T_alt(n):
    return (S_alt(n) + S_alt(n + 1)) / 2


# =============================================================== COURS
# --- 1. puissances près de 0 et au-delà de 1
FIGURES["c_puissances"] = axe(
    "width=4.6cm, height=4.0cm, xmin=-0.1, xmax=1.62, ymin=-0.1, ymax=2.35, xtick={0.5,1,1.5}, ytick={1,2}",
    "\n".join([
        r"\draw[guide] (axis cs:1,0) -- (axis cs:1,1) -- (axis cs:0,1);",
        plot(lambda x: x, 0, 1.6, "orange"),
        plot(lambda x: x * x, 0, 1.5, "vert"),
        plot(lambda x: x ** 3, 0, 1.31, "courbe"),
        pt(1, 1, M),
        lab(1.63, 1.6, r"$y = x$", "west", O_),
        lab(1.55, 2.25, r"$y = x^2$", "west", V),
        lab(1.2, 2.2, r"$y = x^3$", "east", N),
    ]),
    notes([("noteF", r"près de $0$ : $x^3 \ll x^2 \ll x$ ;"),
           ("noteF", r"après $1$, l’ordre s’inverse")]))

# --- 2. équivalentes, mais écart qui tend vers 1/2
_x2 = 5.0
FIGURES["c_ecart"] = axe(
    "width=4.8cm, height=4.4cm, xmin=-0.2, xmax=6.3, ymin=-0.2, ymax=6.8, xtick={1,2,3,4,5,6}, ytick={1,2,3,4,5,6}",
    "\n".join([
        plot(lambda x: x, 0, 6.2, "orange"),
        plot(f_ecart, 0, 6.2, "courbe", 300),
        rf"\draw[otGreenDark,line width=0.9pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (axis cs:{_x2},{_x2}) -- (axis cs:{_x2},{f_ecart(_x2):.4f});",
        lab(1.0, 4.65, r"$y = \sqrt{x^2 + x}$", "west", N),
        lab(3.6, 2.6, r"$y = x$", "west", O_),
    ]),
    notes([("noteF", r"le quotient tend vers $1$,"),
           ("noteV", r"mais l’écart tend vers $\frac{1}{2}$")]))

# --- 3. le quotient ln x / sqrt x
_e2 = E * E
FIGURES["c_lnx_sqrt"] = axe(
    "width=5.4cm, height=3.0cm, xmin=-4, xmax=128, ymin=-0.05, ymax=0.88, xtick={25,50,75,100,125}, ytick={0.25,0.5,0.75}, "
    "yticklabels={$0{,}25$,$0{,}5$,$0{,}75$}",
    "\n".join([
        plot(f_lnsqrt, 1, 125, "courbe", 400),
        rf"\draw[guide] (axis cs:{_e2:.4f},0) -- (axis cs:{_e2:.4f},{2 / E:.4f});",
        pt(_e2, 2 / E, V),
        lab(14, 0.8, r"maximum $\frac{2}{\mathrm{e}}$ en $\mathrm{e}^2$", "west", V, r",font=\otRegular\fontsize{8.5}{10}\selectfont"),
        lab(95, 0.56, r"$y = \frac{\ln x}{\sqrt{x}}$", "south", N),
    ]),
    notes([("noteF", r"le quotient tend vers $0$, mais lentement :"),
           ("noteF", r"il vaut encore $0{,}43$ pour $x = 125$")]))

# --- 4. partie entière entre x - 1 et x
_pe = []
for _k in range(0, 6):
    _pe.append(rf"\draw[otNavy,line width=1.35pt] (axis cs:{_k},{_k}) -- (axis cs:{_k + 1},{_k});")
    _pe.append(rf"\fill[otNavy] (axis cs:{_k},{_k}) circle (2.1pt);")
    _pe.append(rf"\draw[otNavy,fill=white,line width=0.9pt] (axis cs:{_k + 1},{_k}) circle (2.2pt);")
FIGURES["c_partie_entiere"] = axe(
    "width=4.8cm, height=4.4cm, xmin=-0.3, xmax=6.5, ymin=-1.3, ymax=6.6, xtick={1,2,3,4,5,6}, ytick={1,2,3,4,5}",
    "\n".join([
        plot(lambda x: x, -0.2, 6.4, "vert"),
        plot(lambda x: x - 1, 0, 6.4, "vertT"),
    ] + _pe + [
        lab(5.0, 5.9, r"$y = x$", "east", V),
        lab(6.45, 3.0, r"$y = x - 1$", "north east", V),
    ]),
    notes([("noteN", r"$y = \lfloor x \rfloor$ reste entre les deux droites :"),
           ("noteV", r"$\lfloor x \rfloor \sim x$ en $+\infty$")]))

# --- 5. exponentielle et polynômes de Taylor
FIGURES["c_taylor_exp"] = axe(
    "width=5.0cm, height=4.2cm, xmin=-2.6, xmax=2.3, ymin=-1.6, ymax=6.3, xtick={-2,-1,1,2}, ytick={1,2,3,4,5,6}",
    "\n".join([
        plot(taylor_exp(1), -2.5, 2.2, "orange", ymin=-1.55, ymax=6.2),
        plot(taylor_exp(2), -2.5, 2.2, "vertC", ymin=-1.55, ymax=6.2),
        plot(taylor_exp(3), -2.5, 2.2, "vert", ymin=-1.55, ymax=6.2),
        plot(math.exp, -2.5, 2.2, "courbe", ymin=-1.55, ymax=6.2),
        pt(0, 1, N),
    ]),
    legende([[("courbe", r"$\mathrm{e}^x$"), ("orange", r"$1 + x$")],
             [("vertC", r"$P_2$ (ordre $2$)"), ("vert", r"$P_3$ (ordre $3$)")]]))

# --- 6. ln(1 + x) : un développement est local
FIGURES["c_ln_local"] = axe(
    "width=5.0cm, height=4.2cm, xmin=-1.0, xmax=2.35, ymin=-2.4, ymax=2.6, xtick={0.5,1,1.5,2}, ytick={-2,-1,1,2}, "
    "xticklabels={$0{,}5$,$1$,$1{,}5$,$2$}",
    "\n".join([
        r"\draw[guide] (axis cs:1,-2.35) -- (axis cs:1,2.55);",
        plot(taylor_ln(1), -0.95, 2.3, "orange", ymin=-2.35, ymax=2.55),
        plot(taylor_ln(2), -0.95, 2.3, "vertC", ymin=-2.35, ymax=2.55),
        plot(taylor_ln(3), -0.95, 2.3, "vert", ymin=-2.35, ymax=2.55),
        plot(taylor_ln(4), -0.95, 2.3, "otGreenDark,line width=1.1pt,dash pattern=on 4pt off 2pt", ymin=-2.35, ymax=2.55),
        plot(lambda x: math.log(1 + x), -0.9, 2.3, "courbe", 300, ymin=-2.35, ymax=2.55),
    ]),
    legende([[("courbe", r"$\ln(1 + x)$"), ("orange", r"$P_1$"), ("vertC", r"$P_2$")],
             [("vert", r"$P_3$"), ("otGreenDark,line width=1.1pt,dash pattern=on 4pt off 2pt", r"$P_4$"),
              ("guide", r"$x = 1$")]]))

# --- 7. Arctan au point d'abscisse 1
FIGURES["c_arctan1"] = axe(
    "width=5.0cm, height=3.2cm, xmin=-0.3, xmax=3.3, ymin=-0.25, ymax=1.75, xtick={1,2,3}, ytick={0.7854}, "
    "yticklabels={$\\frac{\\pi}{4}$}",
    "\n".join([
        plot(lambda x: PI / 4 + (x - 1) / 2, -0.2, 2.25, "vert"),
        plot(math.atan, -0.2, 3.2, "courbe"),
        r"\draw[guide] (axis cs:1,0) -- (axis cs:1,0.7854);",
        pt(1, PI / 4, N),
        lab(2.1, 1.35, r"tangente", "south east", V, r",font=\otRegular\fontsize{8.5}{10}\selectfont"),
        lab(2.75, 1.2, r"$y = \operatorname{Arctan} x$", "north", N),
    ]),
    notes([("noteV", r"près de $1$, la courbe est sous sa tangente :"),
           ("noteV", r"écart $\sim -\frac{(x - 1)^2}{4}$")]))

# --- 8. point d'inflexion : tan en 0
FIGURES["c_inflexion"] = axe(
    "width=4.2cm, height=4.2cm, xmin=-1.35, xmax=1.4, ymin=-2.7, ymax=2.8, xtick={-1,1}, ytick={-2,-1,1,2}",
    "\n".join([
        plot(lambda x: x, -1.3, 1.35, "vert"),
        plot(math.tan, -1.2, 1.2, "courbe", ymin=-2.65, ymax=2.75),
        pt(0, 0, N),
        lab(-1.0, 1.9, r"$y = \tan x$", "north", N),
        lab(1.42, 1.0, r"$y = x$", "west", V),
    ]),
    notes([("noteV", r"$\tan x - x \sim \frac{x^3}{3}$ change de signe :"),
           ("noteV", r"la courbe traverse sa tangente")]))

# --- 9. extremums de x^2 e^{-x} et paraboles d'ordre 2
_f2 = 4 * math.exp(-2)
FIGURES["c_extremum"] = axe(
    "width=5.4cm, height=3.4cm, xmin=-0.6, xmax=6.6, ymin=-0.08, ymax=0.78, xtick={1,2,3,4,5,6}, xticklabels={}, ytick=\\empty",
    "\n".join([
        plot(lambda x: x * x, -0.5, 0.62, "vertT"),
        plot(lambda x: _f2 - math.exp(-2) * (x - 2) ** 2, 0.75, 3.25, "vertT"),
        plot(f_extremum, -0.45, 6.5, "courbe"),
        r"\draw[guide] (axis cs:2,0) -- (axis cs:2,%.4f);" % _f2,
        pt(0, 0, V), pt(2, _f2, V),
        lab(2, _f2 + 0.03, r"$4\mathrm{e}^{-2}$", "south", V),
        lab(4.3, 0.34, r"$y = x^2\mathrm{e}^{-x}$", "south west", N),
    ]),
    notes([("noteV", r"en pointillés, les paraboles"),
           ("noteV", r"$y = f(a) + \frac{f''(a)}{2}(x - a)^2$ ;"),
           ("noteV", r"minimum en $0$, maximum en $2$")]))
XLAB["c_extremum"] = [(1, "c", "1"), (2, "c", "2"), (3, "c", "3"), (4, "c", "4"), (5, "c", "5"), (6, "c", "6")]

# --- 10. asymptotes de sqrt(x^3/(x - 1))
FIGURES["c_asymptote"] = axe(
    "width=5.6cm, height=4.4cm, xmin=-5.3, xmax=5.6, ymin=-0.4, ymax=7.0, xtick={-4,-2,2,4}, ytick={2,4,6}",
    "\n".join([
        r"\draw[asymptote] (axis cs:1,-0.3) -- (axis cs:1,6.9);",
        plot(lambda x: x + 0.5, 0.6, 5.5, "vertT"),
        plot(lambda x: -x - 0.5, -5.2, -0.4, "vertT"),
        plot(f_asymptote, -5.2, 0, "courbe", 300),
        plot(f_asymptote, 1.0001, 5.5, "courbe", 600, ymin=0, ymax=6.9),
        lab(5.5, 1.5, r"$y = x + \frac{1}{2}$", "north east", V),
        lab(-5.2, 1.3, r"$y = -x - \frac{1}{2}$", "north west", V),
        lab(1.15, 6.6, r"$x = 1$", "west", "otRed!85"),
    ]),
    notes([("noteV", r"deux asymptotes obliques ;"),
           ("noteV", r"la courbe est au-dessus de chacune")]))

# --- 11. nombres harmoniques
FIGURES["c_harmonique"] = axe(
    "width=5.4cm, height=3.6cm, xmin=-0.5, xmax=21, ymin=-0.2, ymax=4.3, xtick={5,10,15,20}, ytick={1,2,3,4}",
    "\n".join([
        plot(lambda x: 1 + math.log(x), 1, 20.5, "vert"),
        plot(lambda x: math.log(x + 1), 1, 20.5, "orange"),
    ] + [pt(k, H(k), N) for k in range(1, 21)]),
    legende([[("vert", r"$1 + \ln n$"), ("orange", r"$\ln(n + 1)$")]]) +
    r"\node[legF,anchor=north] at ([yshift=-28pt]current axis.south) {\tikz[baseline=-0.6ex]\fill[otNavy] (0,0) circle (2.1pt);\, $H_n$, toujours entre les deux} ;" "\n")

# --- 12. les solutions de tan x = x
_xs = [tan_x_racine(k) for k in (1, 2, 3)]
_tanx = [r"\draw[asymptote] (axis cs:%.4f,-2.2) -- (axis cs:%.4f,12.2);" % ((2 * k + 1) * PI / 2, (2 * k + 1) * PI / 2) for k in range(4)]
FIGURES["c_tanx"] = axe(
    "width=5.6cm, height=4.6cm, xmin=-0.3, xmax=11.9, ymin=-2.3, ymax=12.3, xtick={3.1416,6.2832,9.4248}, xticklabels={}, ytick={4,8,12}",
    "\n".join(_tanx + [
        plot(lambda x: x, -0.2, 11.8, "orange"),
        plot(math.tan, 0, 11.8, "courbe", 1600, ymin=-2.2, ymax=12.2),
    ] + [pt(x, x, V) for x in _xs] + [
        lab(_xs[0] - 0.15, _xs[0] + 0.1, r"$x_1$", "south east", V),
        lab(_xs[1] - 0.15, _xs[1] + 0.1, r"$x_2$", "south east", V),
        lab(_xs[2] - 0.15, _xs[2] + 0.1, r"$x_3$", "south east", V),
    ]),
    notes([("noteO", r"en orange : la droite $y = x$ ;"),
           ("noteF", r"en pointillés rouges : $x = n\pi + \frac{\pi}{2}$ ;"),
           ("noteV", r"$x_n$ se rapproche de $n\pi + \frac{\pi}{2}$ par la gauche")]))
XLAB["c_tanx"] = [(3.1416, "d", r"\pi"), (6.2832, "d", r"2\pi"), (9.4248, "d", r"3\pi")]

# --- 13. Wallis : sin^n t
_cw = {1: "courbe", 4: "orange", 16: "vertC", 64: "vert"}
FIGURES["c_wallis"] = axe(
    "width=5.0cm, height=3.2cm, xmin=-0.08, xmax=1.75, ymin=-0.06, ymax=1.18, xtick={0.7854,1.5708}, xticklabels={}, ytick={1}",
    "\n".join(plot(lambda t, n=n: math.sin(t) ** n, 0, PI / 2, st, 300) for n, st in _cw.items()),
    legende([[("courbe", r"$n = 1$"), ("orange", r"$n = 4$"), ("vertC", r"$n = 16$"), ("vert", r"$n = 64$")]], dy0=22) +
    notes([("noteF", r"$t \mapsto \sin^n t$ s’écrase partout, sauf près de $\frac{\pi}{2}$")], dy0=38))
XLAB["c_wallis"] = [(0.7854, "c", r"\frac{\pi}{4}"), (1.5708, "c", r"\frac{\pi}{2}")]

# --- 14. Stirling : le rapport tend vers 1
FIGURES["c_stirling"] = axe(
    "width=5.2cm, height=3.3cm, xmin=-0.3, xmax=12.8, ymin=0.993, ymax=1.092, xtick={2,4,6,8,10,12}, ytick={1,1.02,1.04,1.06,1.08}, "
    "yticklabels={$1$,$1{,}02$,$1{,}04$,$1{,}06$,$1{,}08$}, axis x line=bottom, axis y line=left",
    "\n".join([
        r"\draw[fin] (axis cs:0,1) -- (axis cs:12.6,1);",
        plot(lambda x: 1 + 1 / (12 * x), 0.92, 12.6, "vertT"),
    ] + [pt(k, r_stirling(k), N) for k in range(1, 13)]),
    legende([[("vertT", r"$1 + \frac{1}{12n}$")]]) +
    r"\node[legF,anchor=north] at ([yshift=-28pt]current axis.south) {\tikz[baseline=-0.6ex]\fill[otNavy] (0,0) circle (2.1pt);\, $r_n = \frac{n!}{\sqrt{2\pi n}\,(n/\mathrm{e})^n}$} ;" "\n")

# =============================================================== FICHE
def _panneau(x0, cube, signe, texte):
    pts_ = []
    for k in range(41):
        t = -0.9 + 1.8 * k / 40
        y = 0.3 * t + (0.9 * t ** 3 if cube else signe * 0.7 * t * t)
        pts_.append(f"({x0 + t:.3f},{y:.3f})")
    return "\n".join([
        rf"\draw[vert] ({x0 - 0.98:.3f},{-0.294:.3f}) -- ({x0 + 0.98:.3f},{0.294:.3f});",
        rf"\draw[courbe] plot coordinates {{{' '.join(pts_)}}};",
        rf"\fill[otNavy] ({x0:.3f},0) circle (2pt);",
        rf"\node[noteF,anchor=north] at ({x0:.3f},-1.25) {{{texte}}};",
    ])


FIGURES["f_positions"] = (
    "\\begin{tikzpicture}[line cap=round,line join=round,yscale=0.85]\n" +
    _panneau(0, False, 1, r"$p$ pair,\\$c_p > 0$ :\\au-dessus") + "\n" +
    _panneau(2.1, False, -1, r"$p$ pair,\\$c_p < 0$ :\\au-dessous") + "\n" +
    _panneau(4.2, True, 1, r"$p$ impair :\\inflexion") + "\n" +
    r"\node[noteV,anchor=south] at (2.1,1.05) {en vert : la tangente ;};" "\n" +
    r"\node[noteV,anchor=south] at (2.1,0.62) {écart $\sim c_p(x - a)^p$};" +
    "\n\\end{tikzpicture}")

# =============================================================== EXERCICES
# --- ex 1 : L(x) = ln(1 + e^x) (corrigé)
FIGURES["e1_softplus"] = axe(
    "width=5.4cm, height=3.8cm, xmin=-4.3, xmax=4.4, ymin=-0.5, ymax=5.0, xtick={-4,-2,2,4}, ytick={1,2,3,4}",
    "\n".join([
        plot(lambda x: x, 0, 4.3, "vert"),
        plot(lambda x: x + math.log(2), 0, 4.2, "vertT"),
        plot(math.exp, -4.2, 0.6, "orangeT"),
        plot(L_softplus, -4.2, 4.3, "courbe"),
        lab(-3.0, 1.45, r"$y = \ln(1 + \mathrm{e}^x)$", "south", N),
        lab(4.35, 2.6, r"$y = x$", "north east", V),
        lab(0.2, 4.45, r"$y = x + \ln 2$", "west", V),
        lab(-2.3, 0.55, r"$y = \mathrm{e}^x$", "south", O_),
    ]),
    notes([("noteV", r"en $+\infty$ : entre $y = x$ et $y = x + \ln 2$ ;"),
           ("noteO", r"en $-\infty$ : comme $\mathrm{e}^x$")]))

# --- ex 4 : x^x (énoncé, puis corrigé)
_a4 = 1 / E
_m4 = xx(_a4)


def _xx(corrige):
    corps = [plot(xx, 0.0005, 1.75, "courbe", 500)]
    if corrige:
        corps = [plot(lambda x: x, 0.45, 1.75, "vert"),
                 r"\draw[flecheV] (axis cs:0,1) -- (axis cs:0,0.42);",
                 rf"\draw[guide] (axis cs:{_a4:.4f},0) -- (axis cs:{_a4:.4f},{_m4:.4f});",
                 r"\draw[guide] (axis cs:1,0) -- (axis cs:1,1);"] + corps + [
            pt(_a4, _m4, V), pt(1, 1, V), pt(0, 1, N),
            lab(1.72, 1.55, r"$y = x$", "north west", V)]
    else:
        corps += [ptv(0, 1, N), r"\draw[guide] (axis cs:1,0) -- (axis cs:1,1);", pt(1, 1, N)]
    corps.append(lab(1.42, 2.15, r"$y = x^x$", "east", N))
    return axe("width=4.4cm, height=4.0cm, xmin=-0.12, xmax=1.95, ymin=-0.1, ymax=2.75, xtick={0.3679,1,1.5}, xticklabels={}, ytick={1,2}",
               "\n".join(corps),
               notes([("noteV", r"tangente $y = x$ en $(1, 1)$, minimum en $\frac{1}{\mathrm{e}}$,"),
                      ("noteV", r"demi-tangente verticale en $(0, 1)$")]) if corrige else "")


FIGURES["e4_xx"] = _xx(False)
FIGURES["e4_xx_cor"] = _xx(True)
XLAB["e4_xx"] = [(1, "c", "1"), (1.5, "c", r"1{,}5")]
XLAB["e4_xx_cor"] = [(0.3679, "c", r"\frac{1}{\mathrm{e}}"), (1, "c", "1"), (1.5, "c", r"1{,}5")]

# --- ex 5 : 1/sin x - 1/x et sa tangente en 0 (corrigé)
FIGURES["e5_inflexion"] = axe(
    "width=5.0cm, height=3.8cm, xmin=-2.85, xmax=2.95, ymin=-1.85, ymax=1.95, xtick={-2,-1,1,2}, xticklabels={}, ytick={-1,1}",
    "\n".join([
        plot(lambda x: x / 6, -2.75, 2.75, "vert"),
        plot(f_inv_sin, -2.7, 2.7, "courbe", 400),
        pt(0, 0, V),
    ]),
    legende([[("courbe", r"$y = \frac{1}{\sin x} - \frac{1}{x}$"), ("vert", r"$y = \frac{x}{6}$")]]) +
    notes([("noteV", r"la courbe traverse sa tangente en $O$ :"),
           ("noteV", r"écart $\sim \frac{7x^3}{360}$, point d’inflexion")], dy0=30))
XLAB["e5_inflexion"] = [(-2, "h", "-2"), (-1, "h", "-1"), (1, "c", "1"), (2, "c", "2")]

# --- ex 6 : tan et ses polynômes de Taylor (corrigé)
FIGURES["e6_tan"] = axe(
    "width=4.8cm, height=4.2cm, xmin=-0.06, xmax=1.62, ymin=-0.25, ymax=6.3, xtick={0.5,1,1.5708}, xticklabels={}, ytick={1,2,3,4,5,6}",
    "\n".join([
        r"\draw[asymptote] (axis cs:1.5708,-0.2) -- (axis cs:1.5708,6.2);",
        plot(taylor_tan(1), 0, 1.55, "orange", ymax=6.2),
        plot(taylor_tan(3), 0, 1.55, "vertC", ymax=6.2),
        plot(taylor_tan(5), 0, 1.55, "otGreenDark,line width=1.1pt,dash pattern=on 4pt off 2pt", ymax=6.2),
        plot(taylor_tan(7), 0, 1.55, "vert", ymax=6.2),
        plot(math.tan, 0, 1.45, "courbe", 300, ymax=6.2),
    ]),
    legende([[("courbe", r"$\tan$"), ("orange", r"$P_1$"), ("vertC", r"$P_3$")],
             [("otGreenDark,line width=1.1pt,dash pattern=on 4pt off 2pt", r"$P_5$"), ("vert", r"$P_7$")]]))
XLAB["e6_tan"] = [(0.5, "c", r"0{,}5"), (1, "c", "1"), (1.5708, "d", r"\frac{\pi}{2}")]

# --- ex 7 : la courbe de f(x) = cbrt(x^3 - 3x^2 + 4) (corrigé)
_x7 = [-4.2 + 9.4 * k / 2000 for k in range(2001)]
FIGURES["e7_courbe"] = axe(
    "width=5.4cm, height=5.0cm, xmin=-4.4, xmax=5.4, ymin=-5.3, ymax=4.8, xtick={-4,-3,-2,-1,1,2,3,4,5}, xticklabels={}, ytick={-4,-2,2,4}, yticklabels={$-4$,,$2$,$4$}",
    "\n".join([
        plot(lambda x: x - 1, -4.2, 5.3, "vertT"),
        r"\draw[otGreenDark,line width=1.2pt] (axis cs:-1,-1.1) -- (axis cs:-1,1.1);",
        r"\draw[otGreenDark,line width=1.2pt] (axis cs:2,0) -- (axis cs:2,1.2);",
        plot_xy(_x7, [f_cubique(x) for x in _x7]),
        r"\draw[guide] (axis cs:0,1.5874) -- (axis cs:0.9,1.5874);",
        pt(0, 1.5874, V), pt(-1, 0, V), pt(2, 0, V), pt(5 / 3, 2 / 3, V),
        lab(4.1, 2.35, r"$\Delta : y = x - 1$", "north west", V, r",font=\otRegular\fontsize{8.5}{10}\selectfont"),
        lab(-3.2, -3.0, r"$\mathcal{C}_f$", "south east", N),
        lab(0.95, 1.5874, r"$\sqrt[3]{4}$", "west", V),
        lab(-1.22, 0.08, r"$-1$", "south east", M, r",font=\otRegular\fontsize{9}{10}\selectfont"),
        # « -2 » à droite de l'axe : à gauche, l'asymptote passe par (-1, -2)
        r"\node[anchor=south west,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont,inner sep=1.2pt] at (axis cs:0,-2) [xshift=1pt,yshift=1pt] {$-2$};",
    ]),
    notes([("noteV", r"tangente verticale en $(-1, 0)$ ;"),
           ("noteV", r"rebroussement en $(2, 0)$ ;"),
           ("noteV", r"$\mathcal{C}_f$ coupe $\Delta$ en $\left(\frac{5}{3}, \frac{2}{3}\right)$")]))
XLAB["e7_courbe"] = [(-4, "c", "-4"), (2, "d", "2"), (4, "c", "4")]

# --- ex 9 : t + e^t et sa réciproque (énoncé, puis corrigé)
_t9 = [-4.1 + (1.32 + 4.1) * k / 400 for k in range(401)]


def _recip(corrige):
    corps = [
        plot(lambda x: x, -4.2, 5.1, "vertT" if corrige else "diag"),
        plot_xy(_t9, [f_recip(t) for t in _t9], "pale"),
        plot_xy([f_recip(t) for t in _t9], _t9, "courbe"),
        lab(-1.2, 2.6, r"$\mathcal{C}_f$", "east", "otNavy!60"),
        lab(4.4, 0.95, r"$\mathcal{C}_g$", "north", N),
    ]
    if corrige:
        corps = [plot(lambda x: math.log(x), 0.9, 5.1, "orangeT"),
                 plot(lambda x: (x - 1) / 2, -0.6, 3.6, "vert")] + corps + [pt(1, 0, V)]
    else:
        corps.append(lab(5.35, 3.3, r"$y = x$", "north east", M))
    return axe("width=5.0cm, height=5.0cm, xmin=-4.4, xmax=5.4, ymin=-4.4, ymax=5.4, xtick={-4,-2,2,4}, ytick={-4,-2,2,4}",
               "\n".join(corps),
               legende([[("vert", r"tangente en $(1, 0)$"), ("vertT", r"$y = x$")],
                        [("orangeT", r"$y = \ln x$ : $g(x) \sim \ln x$ en $+\infty$")]]) if corrige else
               notes([("noteF", r"$\mathcal{C}_f$ et $\mathcal{C}_g$ sont symétriques"),
                      ("noteF", r"par rapport à la droite $y = x$")]))


FIGURES["e9_recip"] = _recip(False)
FIGURES["e9_recip_cor"] = _recip(True)

# --- ex 10 : itérer le sinus (énoncé : escalier ; corrigé : équivalent)
_u10 = suite_sin(60)
_esc = []
for _k in range(9):
    a, b = _u10[_k], _u10[_k + 1]
    _esc.append(rf"\draw[otOrange!85!black,line width=0.8pt] (axis cs:{a:.4f},{a:.4f}) -- (axis cs:{a:.4f},{b:.4f}) -- (axis cs:{b:.4f},{b:.4f});")
FIGURES["e10_escalier"] = axe(
    "width=4.6cm, height=4.4cm, xmin=-0.05, xmax=1.18, ymin=-0.05, ymax=1.18, xtick={0.25,0.5,0.75}, xticklabels={}, ytick={0.5,1}, "
    "yticklabels={$0{,}5$,$1$}",
    "\n".join([
        plot(lambda x: x, 0, 1.12, "diag"),
        plot(math.sin, 0, 1.12, "courbe"),
        rf"\draw[otOrange!85!black,line width=0.8pt] (axis cs:1,0) -- (axis cs:1,{_u10[1]:.4f});",
    ] + _esc + [
        r"\draw[guide] (axis cs:%.4f,0) -- (axis cs:%.4f,%.4f);" % (_u10[1], _u10[1], _u10[1]),
        lab(1.14, 0.9, r"$y = \sin x$", "west", N),
        lab(0.62, 0.68, r"$y = x$", "south east", M),
    ]),
    notes([("noteO", r"les marches rétrécissent très vite :"),
           ("noteO", r"la suite avance de moins en moins")]))
XLAB["e10_escalier"] = [(1, "c", "u_0"), (_u10[1], "c", "u_1"), (0.5, "c", r"0{,}5")]

FIGURES["e10_equiv"] = axe(
    "width=5.4cm, height=3.4cm, xmin=-1.5, xmax=61, ymin=-0.05, ymax=1.12, xtick={10,20,30,40,50,60}, ytick={0.5,1}, "
    "yticklabels={$0{,}5$,$1$}",
    "\n".join([
        plot(lambda x: math.sqrt(3 / x), 2.75, 60, "vert", 300),
    ] + [pt(k, _u10[k], N) for k in range(0, 61, 2)]),
    legende([[("vert", r"$\sqrt{3/n}$")]]) +
    r"\node[legF,anchor=north] at ([yshift=-28pt]current axis.south) {\tikz[baseline=-0.6ex]\fill[otNavy] (0,0) circle (2.1pt);\, $u_n$ (un terme sur deux)} ;" "\n")

# --- ex 11 : concentration (énoncé) et accélération (corrigé)
_c11 = {1: "courbe", 4: "orange", 16: "vertC", 64: "vert"}
FIGURES["e11_concentration"] = axe(
    "width=5.0cm, height=3.2cm, xmin=-0.04, xmax=1.12, ymin=-0.04, ymax=0.66, xtick={0.25,0.5,0.75,1}, ytick={0.5}, "
    "xticklabels={$0{,}25$,$0{,}5$,$0{,}75$,$1$}, yticklabels={$\\frac{1}{2}$}",
    "\n".join([r"\draw[guide] (axis cs:0,0.5) -- (axis cs:1.05,0.5);"] +
              [plot(lambda x, n=n: x ** n / (1 + x), 0, 1, st, 300) for n, st in _c11.items()]),
    legende([[("courbe", r"$n = 1$"), ("orange", r"$n = 4$"), ("vertC", r"$n = 16$"), ("vert", r"$n = 64$")]]) +
    notes([("noteF", r"courbes de $x \mapsto x^n/(1 + x)$")], dy0=30))

FIGURES["e11_acceleration"] = axe(
    "width=5.2cm, height=3.4cm, xmin=-0.2, xmax=10.8, ymin=0.44, ymax=1.06, xtick={2,4,6,8,10}, ytick={0.5,0.6931,1}, "
    "yticklabels={$0{,}5$,$\\ln 2$,$1$}, axis x line=bottom, axis y line=left",
    "\n".join([
        r"\draw[fin] (axis cs:0,0.6931) -- (axis cs:10.6,0.6931);",
        plot_xy(list(range(1, 11)), [S_alt(k) for k in range(1, 11)], "otNavy!45,line width=0.7pt"),
    ] + [pt(k, S_alt(k), N) for k in range(1, 11)] + [pt(k, T_alt(k), V) for k in range(1, 11)]),
    r"\node[legF,anchor=north] at ([yshift=-16pt]current axis.south) {\tikz[baseline=-0.6ex]\fill[otNavy] (0,0) circle (2.1pt);\, $S_n$\quad \tikz[baseline=-0.6ex]\fill[otGreenDark] (0,0) circle (2.1pt);\, $T_n = \frac{S_n + S_{n+1}}{2}$} ;" "\n" +
    notes([("noteV", r"les moyennes $T_n$ collent à $\ln 2$")], dy0=32))
