# -*- coding: utf-8 -*-
"""Figures de la notion « Intégration » (MPSI / MP2I, notion 472).

Style des livres OptiTAB (livre MPSI, chapitre 15) : courbes en bleu marine,
éléments de réponse en vert (otGreenDark), objets secondaires en orange.
Compilation :
    python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les courbes, aires et rectangles sont calculés point par point à partir
des fonctions Python ci-dessous (module math) : les valeurs dessinées sont
celles que contrôle verif_472.py (qui importe ce module). Largeur visée
≤ 6,9 cm (≈ 650 px) : affichage en taille réelle sur téléphone.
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
  fin/.style={otMuted,line width=0.6pt},
  remplV/.style={fill=otGreen!22},
  remplO/.style={fill=otOrange!22},
  remplN/.style={fill=otSky},
  rectV/.style={otGreenDark,line width=0.7pt},
  rectO/.style={otOrange!85!black,line width=0.8pt},
  flecheV/.style={otGreenDark,line width=1.0pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  flecheO/.style={otOrange!85!black,line width=1.0pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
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
        except (ValueError, ZeroDivisionError, OverflowError):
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


def coords(pts):
    return " ".join(f"({x:.4f},{y:.4f})" for x, y in pts)


def plot(f, a, b, style="courbe", n=200, ymin=None, ymax=None):
    out = []
    for m in segments(f, a, b, n, ymin, ymax):
        if len(m) >= 2:
            out.append(rf"\addplot[{style}] coordinates {{" + coords(m) + "};")
    return "\n".join(out)


def plot_xy(xs, ys, style="courbe", sci=False):
    if sci:
        return rf"\addplot[{style}] coordinates {{" + " ".join(f"({x:.4e},{y:.4e})" for x, y in zip(xs, ys)) + "};"
    return rf"\addplot[{style}] coordinates {{" + coords(zip(xs, ys)) + "};"


def aire(f, a, b, style="remplV", n=120, base=0.0):
    """Domaine entre la courbe de f et la droite y = base, pour x ∈ [a ; b]."""
    pts = [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]
    chemin = f"(axis cs:{a:.4f},{base:.4f}) -- " + " -- ".join(f"(axis cs:{x:.4f},{y:.4f})" for x, y in pts) + \
        f" -- (axis cs:{b:.4f},{base:.4f}) -- cycle"
    return rf"\fill[{style}] {chemin};"


def aire_entre(f, g, a, b, style="remplV", n=120):
    """Domaine entre les courbes de f (en haut) et g (en bas) pour x ∈ [a ; b]."""
    haut = [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]
    bas = [(a + (b - a) * k / n, g(a + (b - a) * k / n)) for k in range(n, -1, -1)]
    return rf"\fill[{style}] " + " -- ".join(f"(axis cs:{x:.4f},{y:.4f})" for x, y in haut + bas) + " -- cycle;"


def rect(x0, x1, y0, y1, style):
    cmd = "fill" if style.startswith("rempl") else "draw"
    return rf"\{cmd}[{style}] (axis cs:{x0:.4f},{y0:.4f}) rectangle (axis cs:{x1:.4f},{y1:.4f});"


def seg(x0, y0, x1, y1, style="courbe"):
    return rf"\draw[{style}] (axis cs:{x0:.4f},{y0:.4f}) -- (axis cs:{x1:.4f},{y1:.4f});"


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
    if style.startswith("rempl"):
        return rf"\tikz[baseline=-0.6ex]\fill[{style}] (0,-0.09) rectangle (0.36,0.09);"
    if style.startswith("pt:"):
        return rf"\tikz[baseline=-0.6ex]\fill[{style[3:]}] (0,0) circle (2.1pt);"
    return rf"\tikz[baseline=-0.6ex]\draw[{style}] (0,0) -- (0.42,0);"


def legende(rangs, dy0=14, pas=14):
    """Légende sous l'axe : rangs = [[(style, texte), …], …], un rang par ligne."""
    out = []
    for k, rang in enumerate(rangs):
        contenu = r"\quad ".join(echantillon(st) + r"\, " + tx for st, tx in rang)
        out.append(rf"\node[legF,anchor=north] at ([yshift=-{dy0 + k * pas}pt]current axis.south) {{{contenu}}};")
    return "\n".join(out) + "\n"


def minmax(f, a, b, n=400):
    vals = [f(a + (b - a) * k / n) for k in range(n + 1)]
    return min(vals), max(vals)


# ------------------------------------------------------------------ fonctions du cours
def f_intro(x):                       # courbe de l'introduction et de l'encadrement
    return 1.55 + 0.85 * math.sin(1.25 * x - 1.1) + 0.12 * x


def phi_escalier(x):                  # fonction en escalier du paragraphe II.2 (sur les ouverts)
    if x < 1:
        return 1.0
    if x < 2:
        return 3.0
    return 2.0


PHI_POINTS = {0: 0.5, 1: 2.0, 2: 2.0, 3: 1.0}   # valeurs aux points de la subdivision


def F_escalier(x):                    # F(x) = ∫_0^x φ
    if x <= 1:
        return x
    if x <= 2:
        return 1 + 3 * (x - 1)
    return 4 + 2 * (x - 2)


def f_cpm(x):                         # fonction continue par morceaux du paragraphe II.3
    if x < 1:
        return x * x
    if x < 2:
        return 3 - x
    return (x - 1) / 2


def f_alg(x):                         # aire algébrique
    return 1.25 * math.sin(1.1 * x)


def f_bosse(x):                       # continue, positive, f(c) > 0
    return 0.2 + 1.4 * math.exp(-2 * (x - 2) ** 2)


def f_impaire(x):
    return 1.6 * x * math.exp(-x * x / 2)


T_PER = 2.0


def f_per(x):                         # fonction 2-périodique
    return 1.0 + 0.45 * math.sin(PI * x) + 0.3 * math.sin(2 * PI * x + 0.6)


def f_riem(x):                        # croissante, pour les sommes de Riemann
    return 0.55 + 0.25 * x + 0.09 * x * x


def f_trap(x):                        # concave, pour les trapèzes
    return 0.3 + 1.9 * math.sin(0.75 * x)


def f_lip(t):                         # zoom sur une maille
    return 1.0 + 0.55 * t - 0.5 * t * t + 0.35 * t ** 3


def f_ftc(x):
    return 0.7 + 0.5 * math.sin(1.1 * x) + 0.18 * x


def erreurs_exp(n):                   # erreurs des rectangles et des trapèzes pour ∫_0^1 e^t dt
    h = 1 / n
    R = sum(h * math.exp(k * h) for k in range(n))
    T = R + h * (E - 1) / 2
    return abs(R - (E - 1)), abs(T - (E - 1))


# =============================================================== COURS
# --- 1. introduction : rectangles sous la courbe et au-dessus
def _intro(a=0.5, b=4.5, n=5, nom="c_intro"):
    h = (b - a) / n
    corps = []
    for k in range(n):
        x0, x1 = a + k * h, a + (k + 1) * h
        m, Mx = minmax(f_intro, x0, x1)
        corps.append(rect(x0, x1, 0, m, "remplV"))
        corps.append(rect(x0, x1, 0, m, "rectV"))
        corps.append(rect(x0, x1, 0, Mx, "rectO"))
    corps.append(plot(f_intro, 0.15, 4.85))
    corps.append(lab(4.85, f_intro(4.85), r"$\mathscr{C}_f$", "west", N))
    return axe(
        "width=5.2cm, height=3.4cm, xmin=-0.1, xmax=5.3, ymin=-0.15, ymax=3.1, "
        "xtick={0.5,4.5}, xticklabels={}, ytick=\\empty",
        "\n".join(corps),
        legende([[("remplV", r"sous la courbe : aire trop petite")],
                 [("rectO", r"au-dessus : aire trop grande")]]))


FIGURES["c_intro"] = _intro()
XLAB["c_intro"] = [(0.5, "c", "a"), (4.5, "c", "b")]

# --- 2. continuité uniforme : même largeur, variations croissantes de x^2
_UC = [(0.5, 1.0), (2.5, 3.0)]
_uc = []
for _x0, _x1 in _UC:
    _uc.append(rect(_x0, _x1, _x0 ** 2, _x1 ** 2, "remplN"))
    _uc.append(rect(_x0, _x1, _x0 ** 2, _x1 ** 2, "otNavy!45,line width=0.6pt"))
    _uc.append(rf"\draw[flecheV] (axis cs:{_x1 + 0.12:.4f},{_x0 ** 2:.4f}) -- (axis cs:{_x1 + 0.12:.4f},{_x1 ** 2:.4f});")
FIGURES["c_uc"] = axe(
    "width=4.8cm, height=4.6cm, xmin=-0.15, xmax=3.75, ymin=-0.4, ymax=10.2, xtick={1,2,3}, ytick={2,4,6,8}",
    "\n".join(_uc + [
        plot(lambda x: x * x, 0, 3.15),
        lab(1.22, 0.62, r"$0{,}75$", "west", V),
        lab(3.22, 7.6, r"$2{,}75$", "west", V),
        lab(2.2, 9.6, r"$y = x^2$", "east", N),
    ]),
    notes([("noteF", r"même largeur $\delta = 0{,}5$ :"),
           ("noteV", r"la variation passe de $0{,}75$ à $2{,}75$")]))

# --- 3. fonction en escalier
_esc = []
for _k, (_x0, _x1) in enumerate([(0, 1), (1, 2), (2, 3)]):
    _c = phi_escalier(_x0 + 0.5)
    _esc.append(rect(_x0, _x1, 0, _c, "remplV"))
for _k, (_x0, _x1) in enumerate([(0, 1), (1, 2), (2, 3)]):
    _c = phi_escalier(_x0 + 0.5)
    _esc.append(seg(_x0, _c, _x1, _c))
    _esc.append(ptv(_x0, _c))
    _esc.append(ptv(_x1, _c))
for _x, _y in PHI_POINTS.items():
    _esc.append(pt(_x, _y, N))
FIGURES["c_escalier"] = axe(
    "width=4.8cm, height=3.6cm, xmin=-0.2, xmax=3.6, ymin=-0.3, ymax=3.7, xtick={1,2,3}, ytick={1,2,3}",
    "\n".join(_esc),
    notes([("noteN", r"constante sur $\left]0\,;1\right[$, $\left]1\,;2\right[$, $\left]2\,;3\right[$ ;"),
           ("noteF", r"valeurs quelconques en $0$, $1$, $2$, $3$ ;"),
           ("noteV", r"aire des rectangles : $1 + 3 + 2 = 6$")]))

# --- 4. fonction continue par morceaux
FIGURES["c_cpm"] = axe(
    "width=4.8cm, height=3.4cm, xmin=-0.2, xmax=3.6, ymin=-0.3, ymax=2.6, xtick={1,2,3}, ytick={1,2}",
    "\n".join([
        plot(f_cpm, 0, 0.995),
        plot(f_cpm, 1, 1.995),
        plot(f_cpm, 2, 3),
        ptv(1, 1), pt(1, 2),
        ptv(2, 1), pt(2, 0.5),
        pt(0, 0), pt(3, 1),
    ]),
    notes([("noteN", r"continue sur chaque morceau,"),
           ("noteV", r"deux sauts finis : en $x = 1$ et en $x = 2$")]))

# --- 5. encadrement par deux fonctions en escalier
def _encadrement(a=0.5, b=4.5, n=12):
    h = (b - a) / n
    corps = []
    for k in range(n):
        x0, x1 = a + k * h, a + (k + 1) * h
        m, Mx = minmax(f_intro, x0, x1)
        corps.append(rect(x0, x1, m, Mx, "remplO"))
    for k in range(n):
        x0, x1 = a + k * h, a + (k + 1) * h
        m, Mx = minmax(f_intro, x0, x1)
        corps.append(seg(x0, m, x1, m, "vert"))
        corps.append(seg(x0, Mx, x1, Mx, "orange"))
    corps.append(plot(f_intro, 0.5, 4.5))
    return axe(
        "width=5.2cm, height=3.4cm, xmin=-0.1, xmax=5.0, ymin=-0.15, ymax=3.1, "
        "xtick={0.5,4.5}, xticklabels={}, ytick=\\empty",
        "\n".join(corps),
        legende([[("vert", r"$\varphi$ en escalier"), ("courbe", r"$f$"), ("orange", r"$\psi$ en escalier")],
                 [("remplO", r"écart $\psi - \varphi \le \varepsilon$ partout")]]))


FIGURES["c_encadrement"] = _encadrement()
XLAB["c_encadrement"] = [(0.5, "c", "a"), (4.5, "c", "b")]

# --- 6. aire algébrique
_z = PI / 1.1
FIGURES["c_aire_algebrique"] = axe(
    "width=5.2cm, height=3.4cm, xmin=-0.1, xmax=5.2, ymin=-1.55, ymax=1.65, xtick={0.4,4.6}, xticklabels={}, ytick=\\empty",
    "\n".join([
        aire(f_alg, 0.4, _z, "remplV"),
        aire(f_alg, _z, 4.6, "remplO"),
        plot(f_alg, 0.1, 5.0),
        lab(1.45, 0.45, r"$+$", "center", V, r",font=\Large"),
        lab(3.65, -0.5, r"$-$", "center", O_, r",font=\Large"),
    ]),
    notes([("noteV", r"au-dessus de l’axe : compté $+$ ;"),
           ("noteO", r"au-dessous : compté $-$")]))
XLAB["c_aire_algebrique"] = [(0.4, "c", "a"), (4.6, "h", "b")]

# --- 7. continue, positive, f(c) > 0 : un petit rectangle sous la courbe
FIGURES["c_positive_nulle"] = axe(
    "width=5.0cm, height=3.4cm, xmin=-0.15, xmax=4.4, ymin=-0.15, ymax=1.95, xtick={1.5,2,2.5}, xticklabels={}, "
    "ytick={0.8,1.6}, yticklabels={$\\frac{f(c)}{2}$,$f(c)$}",
    "\n".join([
        rect(1.5, 2.5, 0, 0.8, "remplV"),
        rect(1.5, 2.5, 0, 0.8, "rectV"),
        r"\draw[guide] (axis cs:0,1.6) -- (axis cs:2,1.6) -- (axis cs:2,0.8);",
        r"\draw[guide] (axis cs:0,0.8) -- (axis cs:1.5,0.8);",
        plot(f_bosse, 0, 4.2),
        pt(2, 1.6),
        lab(3.0, f_bosse(3.0) + 0.12, r"$y = f(x)$", "south west", N),
    ]),
    notes([("noteV", r"sur $[\alpha\,;\beta]$, $f \ge \frac{f(c)}{2}$ :"),
           ("noteV", r"l’intégrale dépasse l’aire du rectangle")]))
XLAB["c_positive_nulle"] = [(1.5, "c", r"\alpha"), (2, "c", "c"), (2.5, "c", r"\beta")]

# --- 8. valeur moyenne de la racine carrée sur [0 ; 4]
_c_moy = 16 / 9
FIGURES["c_moyenne"] = axe(
    "width=5.0cm, height=3.4cm, xmin=-0.2, xmax=4.7, ymin=-0.15, ymax=2.45, xtick={1,2,3,4}, ytick={2}",
    "\n".join([
        aire(math.sqrt, 0, 4, "remplN", 200),
        rect(0, 4, 0, 4 / 3, "vertT"),
        r"\draw[guide] (axis cs:%.4f,0) -- (axis cs:%.4f,%.4f);" % (_c_moy, _c_moy, 4 / 3),
        plot(math.sqrt, 0, 4.4, "courbe", 300),
        pt(_c_moy, 4 / 3, V),
        lab(0.05, 4 / 3 + 0.04, r"$\mu = \frac{4}{3}$", "south west", V),
        lab(4.45, math.sqrt(4.45), r"$y = \sqrt{t}$", "north west", N),
    ]),
    notes([("noteF", r"aire sous la courbe = aire du rectangle"),
           ("noteV", r"de hauteur $\frac{4}{3}$ ; atteinte en $c = \frac{16}{9}$")]))
XLAB["c_moyenne"] = []

# --- 9. fonction impaire : les aires se compensent
FIGURES["c_parite"] = axe(
    "width=5.0cm, height=3.4cm, xmin=-2.9, xmax=2.9, ymin=-1.3, ymax=1.3, xtick={-2.4,2.4}, xticklabels={}, ytick=\\empty",
    "\n".join([
        aire(f_impaire, -2.4, 0, "remplO"),
        aire(f_impaire, 0, 2.4, "remplV"),
        plot(f_impaire, -2.75, 2.75),
        lab(1.15, 0.38, r"$+$", "center", V, r",font=\Large"),
        lab(-1.15, -0.38, r"$-$", "center", O_, r",font=\Large"),
    ]),
    notes([("noteF", r"$f$ impaire : aires symétriques,"),
           ("noteV", r"donc $\int_{-a}^{a} f = 0$")]))
XLAB["c_parite"] = [(-2.4, "h", "-a"), (2.4, "c", "a")]

# --- 10. fonction périodique : deux fenêtres d'une période
_a_per = 2.7
FIGURES["c_periode"] = axe(
    "width=5.6cm, height=3.0cm, xmin=-0.3, xmax=5.6, ymin=-0.15, ymax=2.0, xtick={2,2.7,4.7}, xticklabels={}, ytick=\\empty",
    "\n".join([
        aire(f_per, 0, T_PER, "remplV", 160),
        aire(f_per, _a_per, _a_per + T_PER, "remplO", 160),
        plot(f_per, -0.25, 5.45, "courbe", 400),
    ]),
    notes([("noteV", r"aire sur $[0\,;T]$"),
           ("noteO", r"$=$ aire sur $[a\,;a + T]$")], dy0=20))
XLAB["c_periode"] = [(2, "c", "T"), (2.7, "c", "a"), (4.7, "c", "a+T")]

# --- 11. sommes de Riemann à gauche et à droite
def _riemann(a=0.5, b=4.1, n=6):
    h = (b - a) / n
    corps = []
    for k in range(n):
        x0, x1 = a + k * h, a + (k + 1) * h
        corps.append(rect(x0, x1, 0, f_riem(x0), "remplV"))
        corps.append(rect(x0, x1, 0, f_riem(x0), "rectV"))
        corps.append(rect(x0, x1, 0, f_riem(x1), "orangeT"))
    corps.append(plot(f_riem, 0.2, 4.4))
    return axe(
        "width=5.2cm, height=3.6cm, xmin=-0.1, xmax=4.8, ymin=-0.15, ymax=3.4, xtick={0.5,4.1}, xticklabels={}, ytick=\\empty",
        "\n".join(corps),
        legende([[("remplV", r"$R_n(f)$ : points à gauche")],
                 [("orangeT", r"$R'_n(f)$ : points à droite")]]))


FIGURES["c_riemann"] = _riemann()
XLAB["c_riemann"] = [(0.5, "c", "a"), (4.1, "c", "b")]

# --- 12. une maille de la démonstration lipschitzienne
_K = 1.0
_h = 1.2
FIGURES["c_lipschitz_maille"] = axe(
    "width=4.8cm, height=3.8cm, xmin=-0.25, xmax=1.75, ymin=-0.05, ymax=2.5, xtick={0,1.2}, xticklabels={}, ytick=\\empty, "
    "axis y line=none",
    "\n".join([
        rf"\fill[remplO] (axis cs:0,1) -- (axis cs:{_h},{1 + _K * _h}) -- (axis cs:{_h},1) -- cycle;",
        aire_entre(f_lip, lambda t: 1.0, 0, _h, "remplV"),
        plot(lambda t: 1 + _K * t, 0, _h, "orangeT"),
        seg(0, 1, _h, 1, "vert"),
        plot(f_lip, 0, _h),
        seg(0, 1 + _K * _h, _h, 1 + _K * _h, "guide"),
        seg(_h, 0, _h, 1 + _K * _h, "guide"),
        seg(0, 0, 0, 1, "guide"),
        pt(0, 1, V),
        lab(0.62, 1.78, r"pente $K$", "south east", O_),
        lab(_h + 0.04, 1.0, r"$f(x_k)$", "west", V),
        lab(_h + 0.04, f_lip(_h), r"$f$", "west", N),
    ]),
    notes([("noteV", r"écart entre $f(t)$ et $f(x_k)$ : au plus $K(t - x_k)$,"),
           ("noteO", r"aire au plus celle du triangle : $\frac{Kh^2}{2}$")]))
XLAB["c_lipschitz_maille"] = [(0, "c", "x_k"), (1.2, "c", "x_{k+1}")]

# --- 13. méthode des trapèzes
def _trapezes(a=0.3, b=4.2, n=3):
    h = (b - a) / n
    corps = []
    for k in range(n):
        x0, x1 = a + k * h, a + (k + 1) * h
        corps.append(rf"\fill[remplV] (axis cs:{x0:.4f},0) -- (axis cs:{x0:.4f},{f_trap(x0):.4f}) -- "
                     rf"(axis cs:{x1:.4f},{f_trap(x1):.4f}) -- (axis cs:{x1:.4f},0) -- cycle;")
        corps.append(rf"\draw[rectV] (axis cs:{x0:.4f},0) -- (axis cs:{x0:.4f},{f_trap(x0):.4f}) -- "
                     rf"(axis cs:{x1:.4f},{f_trap(x1):.4f}) -- (axis cs:{x1:.4f},0);")
    corps.append(plot(f_trap, 0.1, 4.5))
    return axe(
        "width=5.2cm, height=3.4cm, xmin=-0.1, xmax=4.9, ymin=-0.15, ymax=2.4, xtick={0.3,4.3}, xticklabels={}, ytick=\\empty",
        "\n".join(corps),
        notes([("noteV", r"aire d’un trapèze : $\frac{h}{2}\big(f(x_k) + f(x_{k+1})\big)$ ;"),
               ("noteF", r"il colle mieux à la courbe qu’un rectangle")]))


FIGURES["c_trapezes"] = _trapezes()
XLAB["c_trapezes"] = [(0.3, "c", "a"), (4.2, "c", "b")]

# --- 14. erreurs des deux méthodes (échelles logarithmiques)
_NS = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
_ER = [erreurs_exp(n) for n in _NS]
FIGURES["c_erreurs"] = axe(
    "width=5.0cm, height=4.0cm, xmode=log, ymode=log, log basis x=10, log basis y=10, axis lines=left, "
    "xmin=0.7, xmax=1500, ymin=5e-8, ymax=3, xtick={1,10,100,1000}, xticklabels={$1$,$10$,$100$,$1\\,000$}, "
    "ytick={1e-7,1e-5,1e-3,1e-1}, xlabel={}, ylabel={}",
    "\n".join([
        plot_xy(_NS, [e[0] for e in _ER], "orange,mark=*,mark size=1.4pt", sci=True),
        plot_xy(_NS, [e[1] for e in _ER], "vert,mark=*,mark size=1.4pt", sci=True),
    ]),
    legende([[("orange", r"rectangles : pente $-1$")], [("vert", r"trapèzes : pente $-2$")]], dy0=22) +
    notes([("noteF", r"erreurs pour $\int_0^1 \mathrm{e}^t\,\mathrm{d}t$")], dy0=50))

# --- 15. théorème fondamental : aire F(x) et bande de largeur h
_xa, _xx, _hh = 0.5, 3.0, 0.45
FIGURES["c_ftc"] = axe(
    "width=5.2cm, height=3.4cm, xmin=-0.1, xmax=4.9, ymin=-0.15, ymax=2.1, xtick={0.5,3,3.45}, xticklabels={}, ytick=\\empty",
    "\n".join([
        aire(f_ftc, _xa, _xx, "remplV"),
        aire(f_ftc, _xx, _xx + _hh, "remplO"),
        plot(f_ftc, 0.2, 4.6),
        lab(1.75, 0.45, r"$F(x)$", "center", V),
        lab(4.6, f_ftc(4.6), r"$\mathscr{C}_f$", "west", N),
    ]),
    notes([("noteV", r"$F(x)$ : aire de $a$ à $x$ ;"),
           ("noteO", r"la bande orange vaut environ $h\,f(x)$")], dy0=20))
XLAB["c_ftc"] = [(0.5, "c", "a"), (3.0, "g", "x"), (3.45, "d", "x+h")]

# --- 16. F(x) = ∫_0^x φ pour la fonction en escalier
FIGURES["c_F_escalier"] = axe(
    "width=4.6cm, height=4.0cm, xmin=-0.2, xmax=3.6, ymin=-0.4, ymax=6.8, xtick={1,2,3}, ytick={1,2,3,4,5,6}",
    "\n".join([
        r"\draw[guide] (axis cs:1,0) -- (axis cs:1,1);",
        r"\draw[guide] (axis cs:2,0) -- (axis cs:2,4);",
        plot(F_escalier, 0, 3, "courbe", 300),
        pt(1, 1, V), pt(2, 4, V),
        lab(1.75, 5.2, r"$y = F(x)$", "south east", N),
    ]),
    notes([("noteN", r"$F$ est continue, de pentes $1$, $3$, puis $2$ ;"),
           ("noteV", r"points anguleux en $1$ et en $2$")]))

# --- 17. Taylor global : la racine carrée encadrée
_p1 = lambda x: 1 + x / 2
_p2 = lambda x: 1 + x / 2 - x * x / 8
FIGURES["c_taylor_global"] = axe(
    "width=5.0cm, height=3.8cm, xmin=-0.2, xmax=5.4, ymin=-0.1, ymax=3.6, xtick={1,2,3,4,5}, ytick={1,2,3}",
    "\n".join([
        aire_entre(_p1, _p2, 0, 5, "remplV", 200),
        plot(_p1, 0, 5, "orange"),
        plot(_p2, 0, 5, "vert"),
        plot(lambda x: math.sqrt(1 + x), 0, 5, "courbe"),
    ]),
    legende([[("orange", r"$1 + \frac{x}{2}$"), ("courbe", r"$\sqrt{1 + x}$")],
             [("vert", r"$1 + \frac{x}{2} - \frac{x^2}{8}$")]], pas=16) +
    notes([("noteV", r"pour tout $x \ge 0$, la courbe bleue"),
           ("noteV", r"reste dans la bande verte")], dy0=48))


# =============================================================== EXERCICES
# ------------------------------------------------------------------ fonctions des exercices
def simpson(f, a, b, n=400):
    """Méthode de Simpson (n pair) : sert aux valeurs dessinées, contrôlées par verif_472.py."""
    if n % 2:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for k in range(1, n):
        s += (4 if k % 2 else 2) * f(a + k * h)
    return s * h / 3


def _expm1_sur_u(u):                  # (e^u − 1)/u, prolongée par 1 en 0
    return 1.0 if abs(u) < 1e-12 else math.expm1(u) / u


def G7(x):                            # exercice 7 : ∫_x^{x²} dt / ln t (prolongée : G(1) = ln 2)
    if x == 1:
        return math.log(2)
    a = math.log(x)                   # t = e^u : G(x) = ∫_a^{2a} e^u/u du = ln 2 + ∫_a^{2a} (e^u − 1)/u du
    return math.log(2) + simpson(_expm1_sur_u, a, 2 * a, 200)


def S_exp(x, n):                      # exercice 4
    return sum(x ** k / math.factorial(k) for k in range(n + 1))


def F_abs_sin(x):                     # exercice 8 : ∫_0^x |sin t| dt, x ≥ 0
    n = math.floor(x / PI)
    return 2 * n + 1 - math.cos(x - n * PI)


def Si(x, n=2000):                    # exercice 9 : ∫_0^x sin(u)/u du
    return simpson(lambda u: 1.0 if u == 0 else math.sin(u) / u, 0, x, n)


def g10(x):                           # exercice 10
    return 4 / (1 + x * x)


def I12(x):                           # exercice 12 : valeur de l'intégrale de Poisson
    return 0.0 if abs(x) < 1 else 2 * PI * math.log(abs(x))


# --- exercice 1
_hy = [rf"\draw[guide] (axis cs:0,{k}) -- (axis cs:2.15,{k});" for k in (1, 2, 3)]
FIGURES["e1_parabole"] = axe(
    "width=4.6cm, height=4.4cm, xmin=-0.15, xmax=2.5, ymin=-0.3, ymax=4.6, xtick={1,2}, ytick={1,2,3,4}",
    "\n".join(_hy + [
        plot(lambda x: x * x, 0, 2.08),
        lab(1.0, 3.5, r"$y = x^2$", "east", N),
    ]),
    notes([("noteF", r"la parabole et les droites"),
           ("noteF", r"d’équations $y = 1$, $y = 2$, $y = 3$")]))

_sc = []
for _k in range(3):
    _x0, _x1 = _k / 3, (_k + 1) / 3
    _sc.append(rf"\fill[remplV] (axis cs:{_x0:.4f},0) -- (axis cs:{_x1:.4f},1) -- (axis cs:{_x1:.4f},0) -- cycle;")
for _k in range(3):
    _x0, _x1 = _k / 3, (_k + 1) / 3
    _sc.append(seg(_x0, 0, _x1, 1, "vert"))
    _sc.append(pt(_x0, 0, V))
    _sc.append(ptv(_x1, 1, V))
    _sc.append(seg(_x0, _k, _x1, _k))
    _sc.append(pt(_x0, _k))
    _sc.append(ptv(_x1, _k))
_sc += [pt(1, 3), pt(1, 0, V)]
FIGURES["e1_scie"] = axe(
    "width=4.8cm, height=3.8cm, xmin=-0.06, xmax=1.2, ymin=-0.3, ymax=3.5, xtick={0.3333,0.6667,1}, xticklabels={}, ytick={1,2,3}",
    "\n".join(_sc),
    legende([[("courbe", r"$g_1$ (escalier)"), ("vert", r"$g_2$ (dents de scie)")]]) +
    notes([("noteV", r"trois triangles d’aire $\frac{1}{6}$ : $\int_0^1 g_2 = \frac{1}{2}$")], dy0=30))
XLAB["e1_scie"] = [(0.3333, "c", r"\frac{1}{3}"), (0.6667, "c", r"\frac{2}{3}"), (1, "c", "1")]

_pe = []
_bornes = [0, 1, math.sqrt(2), math.sqrt(3), 2]
for _k in range(4):
    _pe.append(rect(_bornes[_k], _bornes[_k + 1], 0, _k, "remplV"))
for _k in range(4):
    _pe.append(seg(_bornes[_k], _k, _bornes[_k + 1], _k, "vert"))
    _pe.append(pt(_bornes[_k], _k, V))
    _pe.append(ptv(_bornes[_k + 1], _k, V))
    if _k:
        _pe.append(rf"\draw[guide] (axis cs:{_bornes[_k]:.4f},0) -- (axis cs:{_bornes[_k]:.4f},{_k});")
_pe.append(pt(2, 4, V))
FIGURES["e1_partie_entiere"] = axe(
    "width=4.8cm, height=4.4cm, xmin=-0.15, xmax=2.5, ymin=-0.3, ymax=4.6, xtick={1,1.4142,1.7321,2}, xticklabels={}, ytick={1,2,3,4}",
    "\n".join(_pe + [
        plot(lambda x: x * x, 0, 2.08, "courbe"),
        lab(1.0, 3.5, r"$y = x^2$", "east", N),
    ]),
    notes([("noteV", r"$\lfloor x^2 \rfloor$ vaut $0$, $1$, $2$, $3$ entre les points"),
           ("noteV", r"$0$, $1$, $\sqrt{2}$, $\sqrt{3}$, $2$ : aire $5 - \sqrt{2} - \sqrt{3}$")]))
XLAB["e1_partie_entiere"] = [(1, "c", "1"), (1.4142, "c", r"\sqrt{2}"), (1.7321, "c", r"\sqrt{3}"), (2, "c", "2")]

# --- exercice 2
FIGURES["e2_encadrement"] = axe(
    "width=4.8cm, height=3.6cm, xmin=-0.05, xmax=1.18, ymin=-0.06, ymax=1.15, xtick={0.5,1}, ytick={0.5,1}, "
    "xticklabels={$0{,}5$,$1$}, yticklabels={$0{,}5$,$1$}",
    "\n".join([
        aire(lambda x: math.exp(-x * x), 0, 1, "remplN"),
        plot(lambda x: 1 / (1 + x * x), 0, 1.1, "vert"),
        plot(lambda x: math.exp(-x), 0, 1.1, "orange"),
        plot(lambda x: math.exp(-x * x), 0, 1.1, "courbe"),
    ]),
    legende([[("orange", r"$\mathrm{e}^{-x}$"), ("courbe", r"$\mathrm{e}^{-x^2}$"), ("vert", r"$\frac{1}{1 + x^2}$")]]) +
    notes([("noteF", r"aire bleue : $I$, entre $1 - \frac{1}{\mathrm{e}}$ et $\frac{\pi}{4}$")], dy0=32))

_c1, _c2 = 0.5 - math.sqrt(3) / 6, 0.5 + math.sqrt(3) / 6
FIGURES["e2_point_fixe"] = axe(
    "width=4.4cm, height=4.0cm, xmin=-0.05, xmax=1.15, ymin=-0.05, ymax=1.3, xtick={0.2113,0.7887}, xticklabels={}, "
    "ytick={0.5,1}, yticklabels={$0{,}5$,$1$}",
    "\n".join([
        plot(lambda x: x, 0, 1.1, "orange"),
        plot(lambda x: x * x + 1 / 6, 0, 1.08),
        rf"\draw[guide] (axis cs:{_c1:.4f},0) -- (axis cs:{_c1:.4f},{_c1:.4f});",
        rf"\draw[guide] (axis cs:{_c2:.4f},0) -- (axis cs:{_c2:.4f},{_c2:.4f});",
        pt(_c1, _c1, V), pt(_c2, _c2, V),
        lab(1.08, 1.08 ** 2 + 1 / 6, r"$y = f(x)$", "south east", N),
        lab(1.1, 1.0, r"$y = x$", "north west", O_),
    ]),
    notes([("noteV", r"les deux points fixes de $f(x) = x^2 + \frac{1}{6}$")]))
XLAB["e2_point_fixe"] = [(0.2113, "c", "c_1"), (0.7887, "c", "c_2")]

# --- exercice 3
def _e3(n=8):
    corps = []
    for k in range(1, n + 1):
        corps.append(rect((k - 1) / n, k / n, 0, 1 / (1 + (k / n) ** 2), "remplV"))
        corps.append(rect((k - 1) / n, k / n, 0, 1 / (1 + (k / n) ** 2), "rectV"))
    corps.append(plot(lambda t: 1 / (1 + t * t), 0, 1.12))
    corps.append(lab(1.1, 1 / (1 + 1.1 ** 2) + 0.04, r"$y = \frac{1}{1 + t^2}$", "south west", N))
    return axe(
        "width=4.8cm, height=3.4cm, xmin=-0.05, xmax=1.45, ymin=-0.06, ymax=1.18, xtick={0.5,1}, ytick={0.5,1}, "
        "xticklabels={$0{,}5$,$1$}, yticklabels={$0{,}5$,$1$}, xlabel={$t$}",
        "\n".join(corps),
        notes([("noteV", r"$u_8$ : huit rectangles sous la courbe,"),
               ("noteV", r"donc $u_8 < \frac{\pi}{4}$")]))


FIGURES["e3_rectangles"] = _e3()

# --- exercice 4
_S4 = [(n, S_exp(-1, n)) for n in range(1, 10)]
FIGURES["e4_alternee"] = axe(
    "width=5.0cm, height=3.4cm, xmin=0.3, xmax=9.8, ymin=-0.04, ymax=0.56, xtick={1,2,3,4,5,6,7,8,9}, ytick={0.25,0.5}, "
    "yticklabels={$0{,}25$,$0{,}5$}, axis x line=bottom, axis y line=left, xlabel={$n$}",
    "\n".join([
        plot(lambda n: 1 / E, 0.6, 9.6, "vertT"),
        plot_xy([p[0] for p in _S4], [p[1] for p in _S4], "otNavy!45,line width=0.6pt"),
    ] + [pt(n, s) for n, s in _S4] + [
        lab(9.6, 1 / E + 0.03, r"$\frac{1}{\mathrm{e}}$", "south east", V),
    ]),
    notes([("noteN", r"les sommes $S_n(-1)$ sont alternativement"),
           ("noteV", r"au-dessus et au-dessous de $\frac{1}{\mathrm{e}}$")]))

# --- exercice 5
_xn, _yn = math.sqrt(4 * PI), math.sqrt(4 * PI + PI / 2)
FIGURES["e5_sinx2"] = axe(
    "width=5.6cm, height=2.8cm, xmin=-0.1, xmax=4.5, ymin=-1.35, ymax=1.45, xtick={1,2,3}, ytick={-1,1}",
    "\n".join([
        plot(lambda x: math.sin(x * x), 0, 4.1, "courbe", 900),
        rf"\draw[guide] (axis cs:{_yn:.4f},0) -- (axis cs:{_yn:.4f},1);",
        pt(_xn, 0, V), pt(_yn, 1, V),
    ]),
    notes([("noteV", r"$x_4$ et $y_4$ (points verts) sont proches,"),
           ("noteV", r"leurs images valent $0$ et $1$")]))

# --- exercice 6
FIGURES["e6_trinome"] = axe(
    "width=5.0cm, height=3.6cm, xmin=-3.3, xmax=2.6, ymin=-0.4, ymax=4.6, xtick={-2,-1,1,2}, ytick={1,2,3,4}, xlabel={$\\lambda$}",
    "\n".join([
        plot(lambda l: (l + 0.6) ** 2 + 0.9, -2.7, 1.5),
        plot(lambda l: 0.8 * (l + 1.5) ** 2, -3.2, 0.85, "vert"),
        pt(-1.5, 0, V),
        lab(-1.5, -0.08, r"$\lambda_0$", "north", V),
    ]),
    legende([[("courbe", r"cas général : $P > 0$, $\Delta < 0$")],
             [("vert", r"égalité : racine double $\lambda_0$")]]))

# --- exercice 7
_lnt = []
for _a, _b in ((0.02, 0.985), (1.015, 3.1)):
    _lnt.append(plot(lambda t: 1 / math.log(t), _a, _b, "courbe", 400, ymin=-4.3, ymax=4.3))
FIGURES["e7_integrande"] = axe(
    "width=5.2cm, height=4.0cm, xmin=-0.1, xmax=3.4, ymin=-4.6, ymax=4.6, xtick={1,2,3}, xticklabels={}, ytick={-4,-2,2,4}, xlabel={$t$}",
    "\n".join([
        aire(lambda t: 1 / math.log(t), 1.5, 2.25, "remplV"),
        r"\draw[asymptote] (axis cs:1,-4.4) -- (axis cs:1,4.4);",
    ] + _lnt + [
        lab(2.45, 1.6, r"$y = \frac{1}{\ln t}$", "south west", N),
    ]),
    notes([("noteF", r"asymptote verticale $t = 1$ ;"),
           ("noteV", r"en vert : $G(1{,}5)$, intégrale de $1{,}5$ à $2{,}25$")]))

XLAB["e7_integrande"] = [(1, "g", "1"), (2, "c", "2"), (3, "c", "3")]

FIGURES["e7_G"] = axe(
    "width=5.0cm, height=4.0cm, xmin=-0.1, xmax=2.75, ymin=-0.2, ymax=3.6, xtick={1,2}, ytick={1,2,3}",
    "\n".join([
        plot(lambda x: x * math.log(2), 0, 2.6, "orangeT"),
        plot(lambda x: x * x * math.log(2), 0, 2.2, "orangeT", ymax=3.5),
        plot(lambda x: math.log(2) + (x - 1), 0.55, 1.45, "vert"),
        plot(G7, 0.01, 2.6, "courbe", 260),
        r"\draw[guide] (axis cs:1,0) -- (axis cs:1,0.6931);",
        pt(1, math.log(2), V),
        lab(1.0, math.log(2) + 0.1, r"$(1, \ln 2)$", "south east", V),
        lab(2.6, G7(2.6), r"$y = G(x)$", "west", N),
    ]),
    legende([[("orangeT", r"$x\ln 2$ et $x^2\ln 2$"), ("vert", r"tangente en $1$")]]) +
    notes([("noteV", r"$G$ prolongée : $G(1) = \ln 2$, $G'(1) = 1$")], dy0=30))

# --- exercice 8
FIGURES["e8_abs_sin"] = axe(
    "width=5.6cm, height=2.4cm, xmin=-0.2, xmax=10.4, ymin=-0.2, ymax=1.35, xtick={3.1416,6.2832,9.4248}, xticklabels={}, ytick={1}, "
    "xlabel={$t$}",
    plot(lambda t: abs(math.sin(t)), 0, 10.0, "courbe", 400),
    notes([("noteN", r"$t \mapsto |\sin t|$ est $\pi$-périodique")], dy0=20))
XLAB["e8_abs_sin"] = [(3.1416, "c", r"\pi"), (6.2832, "c", r"2\pi"), (9.4248, "c", r"3\pi")]

FIGURES["e8_moyenne"] = axe(
    "width=5.4cm, height=3.2cm, xmin=-0.5, xmax=31, ymin=-0.05, ymax=1.12, xtick={10,20,30}, ytick={0.6366,1}, "
    "yticklabels={$\\frac{2}{\\pi}$,$1$}",
    "\n".join([
        plot(lambda x: 2 / PI, 0, 30.5, "vertT"),
        plot(lambda x: F_abs_sin(x) / x, 0.05, 30.5, "courbe", 600),
    ]),
    notes([("noteN", r"$M(x) = \frac{1}{x}\int_0^x |\sin t|\,\mathrm{d}t$"),
           ("noteV", r"oscille de moins en moins autour de $\frac{2}{\pi}$")]))

FIGURES["e8_primitive"] = axe(
    "width=5.4cm, height=3.4cm, xmin=-0.2, xmax=10.4, ymin=-0.3, ymax=6.8, xtick={3.1416,6.2832,9.4248}, xticklabels={}, ytick={2,4,6}",
    "\n".join([
        plot(lambda x: 2 * x / PI, 0, 10.0, "vertT"),
        plot(F_abs_sin, 0, 10.0, "courbe", 400),
        lab(4.4, 4.6, r"$y = \frac{2x}{\pi}$", "south east", V),
    ]),
    notes([("noteN", r"$x \mapsto \int_0^x |\sin t|\,\mathrm{d}t$ ondule"),
           ("noteV", r"autour de la droite $y = \frac{2x}{\pi}$")]))
XLAB["e8_primitive"] = [(3.1416, "c", r"\pi"), (6.2832, "c", r"2\pi"), (9.4248, "c", r"3\pi")]

# --- exercice 9
_osc = lambda t: (1 + t / 2) * math.sin(12 * t)
FIGURES["e9_oscillation"] = axe(
    "width=5.0cm, height=3.8cm, xmin=-0.15, xmax=6.9, ymin=-4.4, ymax=4.4, xtick=\\empty, ytick={-4,-2,2,4}, xlabel={$t$}",
    "\n".join([
        aire(lambda t: max(0.0, _osc(t)), 0, 2 * PI, "remplV", 900),
        aire(lambda t: min(0.0, _osc(t)), 0, 2 * PI, "remplO", 900),
        plot(lambda t: 1 + t / 2, 0, 2 * PI, "guide"),
        plot(lambda t: -1 - t / 2, 0, 2 * PI, "guide"),
        plot(_osc, 0, 2 * PI, "otNavy,line width=0.8pt", 900),
    ]),
    notes([("noteN", r"$\left(1 + \frac{t}{2}\right)\sin(12t)$ sur $[0\,;2\pi]$ :"),
           ("noteF", r"arches positives et négatives"),
           ("noteF", r"presque égales")]))
XLAB["e9_oscillation"] = []

_dir = [((2 * k + 1) * PI / 2, Si((2 * k + 1) * PI / 2)) for k in range(8)]
FIGURES["e9_dirichlet"] = axe(
    "width=5.6cm, height=3.4cm, xmin=-0.5, xmax=25.5, ymin=-0.1, ymax=2.1, xtick={5,10,15,20,25}, ytick={1,1.5708}, "
    "yticklabels={$1$,$\\frac{\\pi}{2}$}",
    "\n".join([
        plot(lambda x: PI / 2, 0, 25, "vertT"),
        plot(Si, 0.001, 25, "courbe", 400),
    ] + [pt(x, y, V) for x, y in _dir]),
    notes([("noteN", r"$x \mapsto \int_0^x \frac{\sin u}{u}\,\mathrm{d}u$ ; points en $x = (2n + 1)\frac{\pi}{2}$ :"),
           ("noteV", r"ils tendent vers $\frac{\pi}{2}$")]))

# --- exercice 10
def _e10(n=4):
    corps = []
    for k in range(n):
        x0, x1 = k / n, (k + 1) / n
        corps.append(rf"\fill[remplV] (axis cs:{x0:.4f},0) -- (axis cs:{x0:.4f},{g10(x0):.4f}) -- "
                     rf"(axis cs:{x1:.4f},{g10(x1):.4f}) -- (axis cs:{x1:.4f},0) -- cycle;")
        corps.append(rf"\draw[rectV] (axis cs:{x0:.4f},0) -- (axis cs:{x0:.4f},{g10(x0):.4f}) -- "
                     rf"(axis cs:{x1:.4f},{g10(x1):.4f}) -- (axis cs:{x1:.4f},0);")
    corps.append(plot(g10, 0, 1.15))
    corps.append(lab(1.12, g10(1.12) + 0.1, r"$y = \frac{4}{1 + x^2}$", "south west", N))
    return axe(
        "width=4.8cm, height=3.8cm, xmin=-0.05, xmax=1.55, ymin=-0.15, ymax=4.6, xtick={0.25,0.5,0.75,1}, ytick={1,2,3,4}, "
        "xticklabels={$0{,}25$,$0{,}5$,$0{,}75$,$1$}",
        "\n".join(corps),
        notes([("noteF", r"quatre trapèzes sur $[0\,;1]$")]))


FIGURES["e10_trapezes"] = _e10()

_g_e = lambda t: 0.6 + 1.4 * math.sin(1.3 * t)
_al, _be = 0.25, 2.05
FIGURES["e10_erreur"] = axe(
    "width=4.8cm, height=3.4cm, xmin=-0.1, xmax=2.5, ymin=-0.15, ymax=2.4, xtick={0.25,2.05}, xticklabels={}, ytick=\\empty",
    "\n".join([
        rf"\fill[remplV] (axis cs:{_al},0) -- (axis cs:{_al},{_g_e(_al):.4f}) -- (axis cs:{_be},{_g_e(_be):.4f}) -- (axis cs:{_be},0) -- cycle;",
        aire_entre(_g_e, lambda t: _g_e(_al) + (_g_e(_be) - _g_e(_al)) * (t - _al) / (_be - _al), _al, _be, "remplO"),
        rf"\draw[rectV] (axis cs:{_al},0) -- (axis cs:{_al},{_g_e(_al):.4f}) -- (axis cs:{_be},{_g_e(_be):.4f}) -- (axis cs:{_be},0);",
        plot(_g_e, 0.05, 2.3),
        lab(2.3, _g_e(2.3), r"$g$", "west", N),
    ]),
    notes([("noteO", r"erreur : aire entre la courbe et la corde,"),
           ("noteO", r"au plus $M\frac{(\beta - \alpha)^3}{12}$")]))
XLAB["e10_erreur"] = [(0.25, "c", r"\alpha"), (2.05, "c", r"\beta")]

# --- exercice 11
_x11, _h11 = 0.8, 1.3
_t11 = lambda t: math.sin(_x11) + math.cos(_x11) * (t - _x11)
FIGURES["e11_tangente"] = axe(
    "width=5.4cm, height=3.4cm, xmin=-1.3, xmax=3.6, ymin=-1.35, ymax=1.75, xtick={-0.5,0.8,2.1}, xticklabels={}, ytick={-1,1}",
    "\n".join([
        plot(_t11, -0.9, 2.4, "orange"),
        plot(math.sin, -1.2, 3.5),
        rf"\draw[guide] (axis cs:-0.5,0) -- (axis cs:-0.5,{math.sin(-0.5):.4f});",
        rf"\draw[guide] (axis cs:0.8,0) -- (axis cs:0.8,{math.sin(0.8):.4f});",
        rf"\draw[guide] (axis cs:2.1,0) -- (axis cs:2.1,{math.sin(2.1):.4f});",
        pt(-0.5, math.sin(-0.5)), pt(0.8, math.sin(0.8)), pt(2.1, math.sin(2.1)),
    ]),
    legende([[("courbe", r"$y = f(t)$"), ("orange", r"tangente en $x$")]]))
XLAB["e11_tangente"] = [(-0.5, "h", "x-h"), (0.8, "c", "x"), (2.1, "c", "x+h")]

FIGURES["e11_paraboles"] = axe(
    "width=5.4cm, height=3.6cm, xmin=-1.3, xmax=3.6, ymin=-1.9, ymax=2.5, xtick={-0.5,0.8,2.1}, xticklabels={}, ytick={-1,1}, yticklabels={,$1$}",
    "\n".join([
        aire_entre(lambda t: _t11(t) + (t - _x11) ** 2 / 2, lambda t: _t11(t) - (t - _x11) ** 2 / 2, -0.75, 2.35, "remplV"),
        plot(lambda t: _t11(t) + (t - _x11) ** 2 / 2, -0.75, 2.35, "vertT"),
        plot(lambda t: _t11(t) - (t - _x11) ** 2 / 2, -0.75, 2.35, "vertT"),
        plot(_t11, -0.75, 2.35, "orange"),
        plot(math.sin, -1.2, 3.5),
        pt(0.8, math.sin(0.8)),
        r"\node[font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,anchor=south west,inner sep=1pt] at (axis cs:0.05,-1) {$-1$};",
    ]),
    legende([[("vertT", r"paraboles $y = T(t) \pm \frac{M_2}{2}(t - x)^2$")]]) +
    notes([("noteF", r"$T$ : tangente en $x$ (orange) ;"),
           ("noteV", r"la courbe reste entre les deux paraboles")], dy0=30))
XLAB["e11_paraboles"] = [(-0.5, "h", "x-h"), (0.8, "c", "x"), (2.1, "c", "x+h")]

# --- exercice 12
def _e12_cercle(n=6, x=1.75, r=1.55):
    out = [r"\begin{tikzpicture}[line cap=round]",
           rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] ({-1.35 * r:.3f},0) -- ({x * r + 0.55:.3f},0);",
           rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,{-1.25 * r:.3f}) -- (0,{1.3 * r:.3f});",
           rf"\draw[otNavy!60,line width=0.8pt] (0,0) circle ({r});"]
    for k in range(2 * n):
        a = k * PI / n
        px, py = r * math.cos(a), r * math.sin(a)
        out.append(rf"\draw[guide] ({x * r:.3f},0) -- ({px:.3f},{py:.3f});")
    for k in range(2 * n):
        a = k * PI / n
        coul = "otGreenDark" if k == 1 else "otNavy"
        out.append(rf"\fill[{coul}] ({r * math.cos(a):.3f},{r * math.sin(a):.3f}) circle ({'2.6pt' if k == 1 else '2.1pt'});")
    out.append(rf"\fill[otOrange!85!black] ({x * r:.3f},0) circle (2.4pt);")
    out.append(rf"\node[anchor=north,text=otOrange!80!black] at ({x * r:.3f},-0.08) {{$x$}};")
    out.append(rf"\node[anchor=north east,text=otNavy,inner sep=1pt] at ({-r - 0.02:.3f},-0.04) {{$-1$}};")
    out.append(rf"\node[noteF,anchor=north] at (0.6,{-1.35 * r:.3f}) {{les $12$ racines $12$-ièmes de l’unité}};")
    out.append(rf"\node[noteF,anchor=north] at (0.6,{-1.35 * r - 0.42:.3f}) {{et leurs distances au point $x$ ;}};")
    out.append(rf"\node[noteV,anchor=north] at (0.6,{-1.35 * r - 0.84:.3f}) {{en vert : $\omega = \mathrm{{e}}^{{\mathrm{{i}}\pi/6}}$}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


FIGURES["e12_cercle"] = _e12_cercle()

FIGURES["e12_I"] = axe(
    "width=5.2cm, height=3.6cm, xmin=-3.4, xmax=3.6, ymin=-0.6, ymax=8.0, xtick={-3,-2,-1,1,2,3}, ytick={2,4,6}",
    "\n".join([
        plot(I12, -3.2, -1.0001, "courbe"),
        plot(I12, 1.0001, 3.2, "courbe"),
        seg(-0.985, 0, 0.985, 0, "courbe"),
        ptv(-1, 0), ptv(1, 0),
        lab(2.15, I12(2.15) + 0.4, r"$2\pi\ln|x|$", "south east", V),
    ]),
    notes([("noteV", r"$I(x) = 0$ si $|x| < 1$,"),
           ("noteV", r"$I(x) = 2\pi\ln|x|$ si $|x| > 1$")]))
