# -*- coding: utf-8 -*-
"""Figures de la notion « Procédés sommatoires discrets » (MPSI / MP2I, notion 476).

Style des livres OptiTAB : objets en bleu marine, éléments de réponse en vert
(otGreenDark), objets secondaires en orange. Compilation :
    python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les valeurs dessinées (sommes partielles, rectangles, quotients…) sont
calculées ici en Python ; verif_476.py importe ce module et les contrôle.
Largeur visée ≤ 6,6 cm (≈ 650 px) : affichage en taille réelle sur téléphone.
"""
import math
from fractions import Fraction as Fr

PI = math.pi
E = math.e
LN2 = math.log(2)

PREAMBULE_EXTRA = r"""
\tikzset{
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  legF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otInk,align=center},
  vert/.style={otGreenDark,line width=1.35pt},
  vertT/.style={otGreenDark,line width=1.1pt,dash pattern=on 4pt off 2.5pt},
  orange/.style={otOrange!85!black,line width=1.2pt},
  orangeT/.style={otOrange!85!black,line width=1.0pt,dash pattern=on 4pt off 2.5pt},
  fin/.style={otMuted!70,line width=0.5pt},
  remplV/.style={fill=otGreen!22},
  remplO/.style={fill=otOrange!22},
  remplN/.style={fill=otSky},
  rectV/.style={otGreenDark,line width=0.7pt},
  rectO/.style={otOrange!85!black,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=otSky,align=center,
    font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,inner sep=3pt,execute at begin node={\hyphenpenalty=10000}},
  boiteV/.style={draw=otGreenDark,line width=0.7pt,rounded corners=2pt,fill=otGreen!12,align=center,
    font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,inner sep=3pt,execute at begin node={\hyphenpenalty=10000}},
  boiteO/.style={draw=otOrange!85!black,line width=0.7pt,rounded corners=2pt,fill=otOrange!12,align=center,
    font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,inner sep=3pt,execute at begin node={\hyphenpenalty=10000}},
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2mm]}},
  rep/.style={font=\otRegular\fontsize{8}{9}\selectfont,text=otMuted},
  cellule/.style={draw=white,line width=0.8pt},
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


def coords(pts):
    return " ".join(f"({x:.4f},{y:.4f})" for x, y in pts)


def plot(f, a, b, style="courbe", n=200):
    pts = [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]
    return rf"\addplot[{style}] coordinates {{" + coords(pts) + "};"


def ligne(pts, style="courbe"):
    return rf"\addplot[{style}] coordinates {{" + coords(pts) + "};"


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


def pt(x, y, coul=N, r=2.1):
    return rf"\fill[{coul}] (axis cs:{_n(x)},{_n(y)}) circle ({r}pt);"


def notes(lignes, dy0=14, pas=13):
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
    out = []
    for k, rang in enumerate(rangs):
        contenu = r"\quad ".join(echantillon(st) + r"\, " + tx for st, tx in rang)
        out.append(rf"\node[legF,anchor=north] at ([yshift=-{dy0 + k * pas}pt]current axis.south) {{{contenu}}};")
    return "\n".join(out) + "\n"


def tex_slash(fr):
    fr = Fr(fr)
    if fr.denominator == 1:
        return f"{fr.numerator}"
    return f"{'-' if fr < 0 else ''}{abs(fr.numerator)}/{fr.denominator}"


def tex_frac(fr):
    """Fraction exacte en LaTeX (signe devant)."""
    fr = Fr(fr)
    if fr.denominator == 1:
        return f"{fr.numerator}"
    s = "-" if fr < 0 else ""
    return rf"{s}\frac{{{abs(fr.numerator)}}}{{{fr.denominator}}}"


# ------------------------------------------------------------------ données (contrôlées par verif_476.py)
def sommes_partielles(u, n0, n1):
    """[(N, S_N)] pour N de n0 à n1, S_N = somme des u(n) pour n0 ≤ n ≤ N."""
    s, out = 0.0, []
    for n in range(n0, n1 + 1):
        s += u(n)
        out.append((n, s))
    return out


INTRO_MORCEAUX = [Fr(1, 2 ** k) for k in range(5)]          # 1, 1/2, 1/4, 1/8, 1/16
INTRO_RESTE = 2 - sum(INTRO_MORCEAUX)                          # 1/16
S_GEOM = sommes_partielles(lambda n: 0.5 ** n, 0, 8)
S_HARM = sommes_partielles(lambda n: 1 / n, 1, 30)
S_CARRES = sommes_partielles(lambda n: 1 / n ** 2, 1, 30)
S_ALT = sommes_partielles(lambda n: (-1) ** n / (n + 1), 0, 12)
S_ALT_RAC = sommes_partielles(lambda n: (-1) ** n / math.sqrt(n), 2, 60)
S_LN = sommes_partielles(lambda n: math.log(1 + (-1) ** n / math.sqrt(n)), 2, 60)
FUBINI_CONTRE = [[1 if i == j else (-1 if i == j + 1 else 0) for j in range(5)] for i in range(5)]

# exercice 1 : sommes partielles de la série géométrique de raison (1 + i)/2
Z1 = complex(0.5, 0.5)
S_SPIRALE = []
_s = 0
for _k in range(14):
    _s += Z1 ** _k
    S_SPIRALE.append(_s)


def a_contre(n):                       # exercice 3, question 4
    return 1 / n if n % 2 else 1 / n ** 2


S_CONTRE = sommes_partielles(lambda n: (-1) ** n * a_contre(n), 1, 40)


def f_bertrand(t):                     # exercice 5
    return 1 / (t * math.log(t))


def quotient_dalembert(a, n):          # exercice 7 : u_{n+1}/u_n pour u_n = a^n n!/n^n
    return a / (1 + 1 / n) ** n


def u8(n, al=0.5):                     # exercice 8
    return (-1) ** n / (n ** al + (-1) ** n)


S8 = sommes_partielles(u8, 2, 150)


def c9(n):                             # exercice 9 : produit de Cauchy de (-1)^n/sqrt(n+1) par elle-même
    return (-1) ** n * sum(1 / math.sqrt((k + 1) * (n - k + 1)) for k in range(n + 1))


def terme_reordonne(m):                # exercice 10 : m-ième terme (m ≥ 1) de la série réordonnée
    bloc, r = divmod(m - 1, 3)
    k = bloc + 1
    if r == 0:
        return 1 / (4 * k - 3)
    if r == 1:
        return 1 / (4 * k - 1)
    return -1 / (2 * k)


S10_DEPART = sommes_partielles(lambda n: (-1) ** (n - 1) / n, 1, 45)
S10_REORD = sommes_partielles(terme_reordonne, 1, 45)


def a12(p, q):                         # exercice 12
    return Fr(0) if p == q else Fr(1, q * q - p * p)


# =============================================================== COURS
# --- 1. introduction : la barre de longueur 2
def _intro():
    u = 3.0                            # 1 unité = 3 cm
    corps = [r"\begin{tikzpicture}[x=2.6cm,y=1cm]"]
    x = 0
    teintes = ["otNavy!22", "otGreen!30", "otNavy!22", "otGreen!30", "otNavy!22"]
    for k, m in enumerate(INTRO_MORCEAUX):
        x1 = x + float(m)
        corps.append(rf"\fill[{teintes[k]}] ({x:.4f},0) rectangle ({x1:.4f},0.45);")
        x = x1
    corps.append(rf"\fill[otOrange!70] ({x:.4f},0) rectangle (2,0.45);")
    x = 0
    for m in INTRO_MORCEAUX:
        x1 = x + float(m)
        corps.append(rf"\draw[otNavy,line width=0.6pt] ({x:.4f},0) rectangle ({x1:.4f},0.45);")
        x = x1
    corps.append(r"\draw[otOrange!85!black,line width=0.6pt] (%.4f,0) rectangle (2,0.45);" % x)
    for k, txt in enumerate([r"$1$", r"$\frac{1}{2}$", r"$\frac{1}{4}$", r"$\frac{1}{8}$"]):
        c = float(sum(INTRO_MORCEAUX[:k])) + float(INTRO_MORCEAUX[k]) / 2
        corps.append(rf"\node[anchor=south,text=otNavy,inner sep=1.5pt] at ({c:.4f},0.5) {{{txt}}};")
    for t in (0, 1, 2):
        corps.append(rf"\draw[otMuted,line width=0.5pt] ({t},0) -- ({t},-0.1);")
        corps.append(rf"\node[anchor=north,font=\otRegular\fontsize{{9}}{{10}}\selectfont,text=otMuted] at ({t},-0.12) {{{t}}};")
    corps.append(r"\node[noteF,anchor=north] at (1,-0.6) {$1 + 1/2 + 1/4 + 1/8 + 1/16 = 2 - 1/16$};")
    corps.append(r"\node[noteO,anchor=north] at (1,-1.15) {en orange : il manque $1/16$};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["c_intro"] = _intro()

# --- 2. sommes partielles de la série géométrique
def _sommes():
    corps = [seg(-0.3, 2, 8.6, 2, "orangeT")]
    prec = None
    for nn, s in S_GEOM:
        if prec is not None:
            corps.append(seg(nn - 1, prec, nn, prec, "fin"))
            corps.append(seg(nn, prec, nn, s, "vert"))
        prec = s
    for nn, s in S_GEOM:
        corps.append(pt(nn, s))
    corps.append(lab(8.6, 2.0, r"$2$", "south east", O_))
    return axe("width=5.0cm, height=3.4cm, xmin=-0.4, xmax=8.8, ymin=0, ymax=2.35, "
               "xtick={0,2,4,6,8}, ytick={1,1.5}, xlabel={$N$}, ylabel={}",
               "\n".join(corps),
               legende([[("pt:otNavy", r"$S_N$"), ("vert", r"terme $u_N = \frac{1}{2^N}$ ajouté")],
                        [("orangeT", r"la somme $2$")]]))


FIGURES["c_sommes"] = _sommes()

# --- 3. harmonique / carrés
def _harmonique():
    corps = [seg(0, PI ** 2 / 6, 31, PI ** 2 / 6, "vertT")]
    for nn, s in S_HARM:
        corps.append(pt(nn, s, N, 1.6))
    for nn, s in S_CARRES:
        corps.append(pt(nn, s, V, 1.6))
    corps.append(lab(31, PI ** 2 / 6, r"$\frac{\pi^2}{6}$", "north east", V))
    return axe("width=5.0cm, height=3.6cm, xmin=0, xmax=32, ymin=0, ymax=4.3, "
               "xtick={10,20,30}, ytick={1,2,3,4}, xlabel={$N$}, ylabel={}",
               "\n".join(corps),
               legende([[("pt:otNavy", r"sommes partielles de $\sum 1/n$")],
                        [("pt:otGreenDark", r"sommes partielles de $\sum 1/n^2$")]]) +
               notes([("noteF", r"le terme tend vers $0$ dans les deux cas ;"), ("noteF", r"la première diverge, la seconde converge")], dy0=46))


FIGURES["c_harmonique"] = _harmonique()

# --- 4. comparaison série-intégrale : deux panneaux
def _panneau_si(nom, haut, yshift):
    f = lambda t: 1.6 / t
    corps = []
    if haut:
        for k in range(1, 6):
            corps.append(rect(k, k + 1, 0, f(k), "remplO"))
            corps.append(rect(k, k + 1, 0, f(k), "rectO"))
    else:
        for k in range(2, 7):
            corps.append(rect(k - 1, k, 0, f(k), "remplV"))
            corps.append(rect(k - 1, k, 0, f(k), "rectV"))
    corps.append(plot(f, 0.75, 6.8))
    corps.append(lab(6.8, f(6.8) + 0.05, r"$y = f(t)$", "south east", N))
    opts = ("width=5.0cm, height=2.2cm, xmin=0.4, xmax=7.2, ymin=0, ymax=2.0, "
            "xtick={1,2,3,4,5,6}, ytick=\\empty, xlabel={$t$}, ylabel={}, name=" + nom)
    if yshift:
        opts += ", at={(0,-3.55cm)}"
    return "\\begin{axis}[otWeb, " + opts + "]\n" + "\n".join(corps) + "\n\\end{axis}\n"


FIGURES["c_serie_integrale"] = (
    "\\begin{tikzpicture}\n" + _panneau_si("A", True, False) +
    r"\node[noteO,anchor=north] at ([yshift=-14pt]A.south) {rectangles à droite de $k$ : au-dessus,};" "\n"
    r"\node[noteO,anchor=north] at ([yshift=-27pt]A.south) {$f(k) \geq \displaystyle\int_k^{k+1} f$};" "\n" +
    _panneau_si("B", False, True) +
    r"\node[noteV,anchor=north] at ([yshift=-14pt]B.south) {rectangles à gauche de $k$ : au-dessous,};" "\n"
    r"\node[noteV,anchor=north] at ([yshift=-27pt]B.south) {$f(k) \leq \displaystyle\int_{k-1}^{k} f$};" "\n"
    "\\end{tikzpicture}")

# --- 5. série alternée : oscillation qui se resserre
def _alternee():
    corps = [seg(-0.5, LN2, 12.6, LN2, "orangeT"),
             ligne([(nn, s) for nn, s in S_ALT], "fin")]
    for nn, s in S_ALT:
        corps.append(pt(nn, s, N if nn % 2 == 0 else V))
    return axe("width=5.0cm, height=3.4cm, xmin=-0.6, xmax=12.8, ymin=0.45, ymax=1.06, "
               "xtick={0,2,4,6,8,10,12}, ytick={0.5,1}, xlabel={$N$}, ylabel={}, "
               "yticklabels={$0{,}5$,$1$}",
               "\n".join(corps),
               legende([[("pt:otNavy", r"$S_{2p}$ décroît"), ("pt:otGreenDark", r"$S_{2p+1}$ croît")],
                        [("orangeT", r"la somme $\ln 2$, entre les deux")]]) +
               notes([("noteF", r"$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots$ : écart $\leq$ terme suivant")], dy0=44))


FIGURES["c_alternee"] = _alternee()

# --- 6. signe non constant : équivalents trompeurs
def _signe():
    corps = [ligne(S_ALT_RAC, "otGreenDark,line width=0.6pt"),
             ligne(S_LN, "otOrange!85!black,line width=0.6pt")]
    for nn, s in S_ALT_RAC:
        corps.append(pt(nn, s, V, 1.3))
    for nn, s in S_LN:
        corps.append(pt(nn, s, O_, 1.3))
    return axe("width=5.0cm, height=3.6cm, xmin=0, xmax=62, ymin=-2.2, ymax=1.0, "
               "xtick={20,40,60}, ytick={-2,-1,1}, xlabel={$N$}, ylabel={}",
               "\n".join(corps),
               legende([[("vert", r"$\sum \frac{(-1)^n}{\sqrt{n}}$ : converge")],
                        [("orange", r"$\sum \ln\left(1 + \frac{(-1)^n}{\sqrt{n}}\right)$ : diverge")]]) +
               notes([("noteF", r"termes équivalents, natures différentes")], dy0=48))


FIGURES["c_signe"] = _signe()

# --- 7. paquets : lignes, colonnes, diagonales
def _grille_paquets(x0, mode):
    c = 0.38
    out = []
    teintes = ["otNavy!30", "otGreen!40", "otOrange!45", "otSky!100!otNavy!12"]
    for i in range(4):
        for j in range(4):
            if mode == "lignes":
                t = teintes[i % 4]
            elif mode == "colonnes":
                t = teintes[j % 4]
            else:
                t = teintes[(i + j) % 4]
            x, y = x0 + j * c, -i * c
            out.append(rf"\fill[{t}] ({x:.3f},{y:.3f}) rectangle ({x + c:.3f},{y - c:.3f});")
            out.append(rf"\draw[cellule] ({x:.3f},{y:.3f}) rectangle ({x + c:.3f},{y - c:.3f});")
    out.append(rf"\node[rep,anchor=west] at ({x0 + 4 * c + 0.02:.3f},{-2 * c:.3f}) {{$\cdots$}};")
    out.append(rf"\node[rep,anchor=north] at ({x0 + 2 * c:.3f},{-4 * c - 0.02:.3f}) {{$\vdots$}};")
    return out


def _paquets():
    corps = [r"\begin{tikzpicture}"]
    titres = ["lignes", "colonnes", "diagonales"]
    for k, mode in enumerate(["lignes", "colonnes", "diagonales"]):
        x0 = k * 2.0
        corps += _grille_paquets(x0, mode)
        corps.append(rf"\node[noteN,anchor=north] at ({x0 + 0.76:.3f},-2.05) {{{titres[k]}}};")
    corps.append(r"\node[noteV,anchor=north] at (2.75,-2.5) {famille positive :}; \node[noteV,anchor=north] at (2.75,-2.88) {le même total dans les trois cas};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["c_paquets"] = _paquets()

# --- 8. la somme des restes de zeta(3) : famille triangulaire
def _triangle():
    c, h = 0.82, 0.62
    corps = [r"\begin{tikzpicture}"]
    for k in range(1, 6):
        corps.append(rf"\node[rep] at ({k * c:.3f},0.42) {{$k = {k}$}};")
    for n in range(0, 4):
        y = -n * h
        corps.append(rf"\node[rep,anchor=east] at ({0.5 * c:.3f},{y:.3f}) {{$n = {n}$}};")
        for k in range(1, 6):
            x = k * c
            if n < k:
                corps.append(rf"\fill[otSky] ({x - c / 2 + 0.02:.3f},{y - h / 2 + 0.02:.3f}) rectangle ({x + c / 2 - 0.02:.3f},{y + h / 2 - 0.02:.3f});")
                corps.append(rf"\node[text=otNavy,font=\small] at ({x:.3f},{y:.3f}) {{{'$1$' if k == 1 else f'$1/{k ** 3}$'}}};")
        corps.append(rf"\node[rep,anchor=west] at ({5.5 * c:.3f},{y:.3f}) {{$\cdots$}};")
        corps.append(rf"\node[text=otNavy,anchor=west] at ({5.5 * c + 0.38:.3f},{y:.3f}) {{$R_{n}$}};")
    yb = -3.55 * h - 0.15
    for k in range(1, 6):
        corps.append(rf"\node[text=otGreenDark,font=\small] at ({k * c:.3f},{yb:.3f}) {{{'$1$' if k == 1 else f'$1/{k * k}$'}}};")
    corps.append(rf"\node[noteN,anchor=north] at ({3 * c + 0.3:.3f},{yb - 0.42:.3f}) {{ligne $n$ : le reste $R_n$}};")
    corps.append(rf"\node[noteV,anchor=north] at ({3 * c + 0.3:.3f},{yb - 0.82:.3f}) {{colonne $k$ : $k$ termes $1/k^3$, soit $1/k^2$}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["c_triangle"] = _triangle()

# --- 9. Fubini en défaut
def _fubini_contre():
    c = 0.72
    corps = [r"\begin{tikzpicture}"]
    for j in range(5):
        corps.append(rf"\node[rep] at ({j * c:.3f},0.5) {{$j = {j}$}};")
    for i in range(5):
        y = -i * c
        corps.append(rf"\node[rep,anchor=east] at ({-0.42:.3f},{y:.3f}) {{$i = {i}$}};")
        for j in range(5):
            v = FUBINI_CONTRE[i][j]
            if v == 1:
                corps.append(rf"\fill[otSky] ({j * c - 0.33:.3f},{y - 0.3:.3f}) rectangle ({j * c + 0.33:.3f},{y + 0.3:.3f});")
                corps.append(rf"\node[text=otNavy] at ({j * c:.3f},{y:.3f}) {{$1$}};")
            elif v == -1:
                corps.append(rf"\fill[otOrange!18] ({j * c - 0.33:.3f},{y - 0.3:.3f}) rectangle ({j * c + 0.33:.3f},{y + 0.3:.3f});")
                corps.append(rf"\node[text=otOrange!85!black] at ({j * c:.3f},{y:.3f}) {{$-1$}};")
            else:
                corps.append(rf"\node[text=otMuted!70] at ({j * c:.3f},{y:.3f}) {{$0$}};")
        s = sum(FUBINI_CONTRE[i])
        corps.append(rf"\node[rep] at ({5 * c - 0.1:.3f},{y:.3f}) {{$\cdots$}};")
        corps.append(rf"\node[text=otGreenDark,anchor=west] at ({5 * c + 0.25:.3f},{y:.3f}) {{${s}$}};")
    yb = -5 * c + 0.05
    for j in range(5):
        corps.append(rf"\node[text=otOrange!85!black] at ({j * c:.3f},{yb:.3f}) {{$0$}};")
    corps.append(rf"\node[noteV,anchor=north] at ({2 * c + 0.3:.3f},{yb - 0.4:.3f}) {{lignes (en vert) : $1 + 0 + 0 + \dots = 1$}};")
    corps.append(rf"\node[noteO,anchor=north] at ({2 * c + 0.3:.3f},{yb - 0.82:.3f}) {{colonnes (en bas) : $0 + 0 + \dots = 0$}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["c_fubini_contre"] = _fubini_contre()

# --- 10. produit de Cauchy : diagonales
def teinte_diag(n, mise_en_valeur):
    if n == mise_en_valeur:
        return "otOrange!40"
    return "otNavy!16" if n % 2 == 0 else "otGreen!22"


def _cauchy():
    c, h = 1.12, 0.62
    corps = [r"\begin{tikzpicture}"]
    for l in range(4):
        corps.append(rf"\node[rep] at ({l * c:.3f},0.42) {{$\ell = {l}$}};")
    for k in range(4):
        y = -k * h
        corps.append(rf"\node[rep,anchor=east] at ({-0.6:.3f},{y:.3f}) {{$k = {k}$}};")
        for l in range(4):
            corps.append(rf"\fill[{teinte_diag(k + l, 2)}] ({l * c - c / 2 + 0.02:.3f},{y - h / 2 + 0.02:.3f}) rectangle ({l * c + c / 2 - 0.02:.3f},{y + h / 2 - 0.02:.3f});")
            corps.append(rf"\node[text=otInk] at ({l * c:.3f},{y:.3f}) {{$a_{k}b_{l}$}};")
    yb = -4 * h + 0.1
    corps.append(rf"\node[noteV,anchor=north] at ({1.5 * c:.3f},{yb:.3f}) {{diagonales $k + \ell = n$ en teintes alternées ;}};")
    corps.append(rf"\node[noteV,anchor=north] at ({1.5 * c:.3f},{yb - 0.4:.3f}) {{$c_2 = a_0b_2 + a_1b_1 + a_2b_0$ (en orange)}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["c_cauchy"] = _cauchy()

# --- 11. méthode : organigramme
def _methode():
    q = [
        ("q1", r"$u_n \to 0$ ?", 0.0),
        ("q2", r"série connue\\ou télescopage ?", -1.7),
        ("q3", r"termes positifs\\à partir d’un rang ?", -3.4),
        ("q4", r"$\sum |u_n|$ converge ?", -5.1),
    ]
    r_ = [
        ("r1", "boiteO", r"non : diverge\\grossièrement", 0.0),
        ("r2", "boiteV", r"oui : conclure,\\souvent avec\\la somme", -1.7),
        ("r3", "boiteV", r"oui : équivalent,\\comparaison,\\$n^\alpha u_n$, intégrale", -3.4),
        ("r4", "boiteV", r"oui : convergence\\absolue", -5.1),
    ]
    corps = [r"\begin{tikzpicture}"]
    for nom, txt, y in q:
        corps.append(rf"\node[boite,text width=2.55cm,minimum height=0.95cm] ({nom}) at (0,{y}) {{{txt}}};")
    for nom, st, txt, y in r_:
        corps.append(rf"\node[{st},text width=2.55cm,minimum height=0.95cm] ({nom}) at (3.55,{y}) {{{txt}}};")
    corps.append(r"\node[boite,text width=5.95cm] (q5) at (1.775,-6.75) {non : séries alternées,\\ou développement asymptotique\\(alterné $+$ signe constant $+$ absolument convergent)};")
    for a, b in (("q1", "r1"), ("q2", "r2"), ("q3", "r3"), ("q4", "r4")):
        corps.append(rf"\draw[fl] ({a}.east) -- ({b}.west);")
    corps.append(r"\draw[fl] (q1.south) -- (q2.north) node[rep,midway,anchor=west,xshift=2pt] {oui};")
    corps.append(r"\draw[fl] (q2.south) -- (q3.north) node[rep,midway,anchor=west,xshift=2pt] {non};")
    corps.append(r"\draw[fl] (q3.south) -- (q4.north) node[rep,midway,anchor=west,xshift=2pt] {non};")
    corps.append(r"\draw[fl] (q4.south) -- (q4.south |- q5.north);")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["c_methode"] = _methode()

# =============================================================== EXERCICES
# --- ex. 1 : spirale des sommes partielles de sum ((1+i)/2)^n
def _spirale():
    corps = [r"\begin{tikzpicture}[x=3.0cm,y=3.0cm]",
             r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (-0.08,0) -- (1.78,0);",
             r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (0,-0.08) -- (0,1.45);",
             r"\draw[otMuted,line width=0.5pt] (0,1) -- (-0.03,1);",
             r"\node[rep,anchor=east] at (-0.04,1) {$1$};",
             r"\node[rep,anchor=north west] at (1.7,-0.01) {$\mathrm{Re}$};",
             r"\node[rep,anchor=south west] at (0.01,1.4) {$\mathrm{Im}$};",
             r"\draw[guide] (1,0.05) -- (1,1) -- (0.05,1);"]
    prec = complex(0, 0)
    for s in S_SPIRALE:
        corps.append(rf"\draw[otNavy,line width=0.8pt,-{{Stealth[length=1.6mm]}}] ({prec.real:.4f},{prec.imag:.4f}) -- ({s.real:.4f},{s.imag:.4f});")
        prec = s
    for s in S_SPIRALE[:8]:
        corps.append(rf"\fill[otNavy] ({s.real:.4f},{s.imag:.4f}) circle (1.4pt);")
    corps.append(r"\fill[otGreenDark] (1,1) circle (2.3pt);")
    corps.append(r"\node[text=otNavy,anchor=north] at (1,-0.04) {$S_0 = 1$};")
    corps.append(rf"\node[text=otNavy,anchor=west] at ({S_SPIRALE[1].real + 0.03:.4f},{S_SPIRALE[1].imag:.4f}) {{$S_1$}};")
    corps.append(rf"\node[text=otNavy,anchor=west] at ({S_SPIRALE[2].real + 0.03:.4f},{S_SPIRALE[2].imag:.4f}) {{$S_2$}};")
    corps.append(rf"\node[text=otNavy,anchor=south] at ({S_SPIRALE[3].real:.4f},{S_SPIRALE[3].imag + 0.03:.4f}) {{$S_3$}};")
    corps.append(r"\node[noteF,anchor=north] at (0.85,-0.2) {chaque flèche est un terme $z^n$ ;};")
    corps.append(r"\node[noteV,anchor=north] at (0.85,-0.33) {elles tournent vers $1 + \mathrm{i}$ (point vert)};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e1_spirale"] = _spirale()

# --- ex. 3 : sans décroissance, la série diverge
def _contre():
    corps = [ligne(S_CONTRE, "otOrange!85!black,line width=0.6pt")]
    for nn, s in S_CONTRE:
        corps.append(pt(nn, s, O_, 1.4))
    C3 = (S_CONTRE[-1][1] + S_CONTRE[-2][1]) / 2 + 0.5 * math.log(39.5)
    corps.append(plot(lambda x: -0.5 * math.log(x) + C3, 1.5, 41, "vertT"))
    return axe("width=5.0cm, height=3.3cm, xmin=0, xmax=42, ymin=-2.6, ymax=0.3, "
               "xtick={10,20,30,40}, ytick={-2,-1}, xlabel={$N$}, ylabel={}",
               "\n".join(corps),
               legende([[("orange", r"sommes partielles $S_N$")],
                        [("vertT", r"elles descendent comme $-\frac{1}{2}\ln N$")]]))


FIGURES["e3_contre"] = _contre()

# --- ex. 4 : tableau des 1/k^n
def _tableau_zeta(corrige):
    c, h = 0.8, 0.66
    corps = [r"\begin{tikzpicture}"]
    for k in range(2, 6):
        corps.append(rf"\node[rep] at ({(k - 1) * c:.3f},0.45) {{$k = {k}$}};")
    corps.append(rf"\node[rep,anchor=west] at ({4.9 * c:.3f},0.45) {{ligne}};")
    for n in range(2, 6):
        y = -(n - 2) * h
        corps.append(rf"\node[rep,anchor=east] at ({0.45 * c:.3f},{y:.3f}) {{$n = {n}$}};")
        for k in range(2, 6):
            x = (k - 1) * c
            corps.append(rf"\fill[otSky] ({x - c / 2 + 0.02:.3f},{y - h / 2 + 0.02:.3f}) rectangle ({x + c / 2 - 0.02:.3f},{y + h / 2 - 0.02:.3f});")
            corps.append(rf"\node[text=otNavy,font=\small] at ({x:.3f},{y:.3f}) {{$1/{k}^{n}$}};")
        corps.append(rf"\node[rep] at ({4.62 * c:.3f},{y:.3f}) {{$\cdots$}};")
        corps.append(rf"\node[text=otNavy,font=\small,anchor=west] at ({4.9 * c:.3f},{y:.3f}) {{$\zeta({n}) - 1$}};")
    yb = -4 * h + 0.12
    corps.append(rf"\node[rep,anchor=east] at ({0.45 * c:.3f},{yb:.3f}) {{colonne}};")
    for k in range(2, 6):
        x = (k - 1) * c
        if corrige:
            corps.append(rf"\node[text=otGreenDark,font=\small] at ({x:.3f},{yb:.3f}) {{$1/{k * (k - 1)}$}};")
        else:
            corps.append(rf"\node[text=otMuted] at ({x:.3f},{yb:.3f}) {{?}};")
    if corrige:
        corps.append(rf"\node[noteV,anchor=north] at ({2.6 * c:.3f},{yb - 0.38:.3f}) {{colonne $k$ : somme $1/(k(k - 1))$}};")
        corps.append(rf"\node[noteV,anchor=north] at ({2.6 * c:.3f},{yb - 0.8:.3f}) {{total : $1/2 + 1/6 + 1/12 + \dots = 1$}};")
    else:
        corps.append(rf"\node[noteF,anchor=north] at ({2.6 * c:.3f},{yb - 0.38:.3f}) {{chaque ligne a pour somme $\zeta(n) - 1$}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e4_tableau"] = _tableau_zeta(False)
FIGURES["e4_tableau_corr"] = _tableau_zeta(True)

# --- ex. 5 : séries de Bertrand
def _bertrand_rect():
    corps = []
    pts = [(2 + 7 * k / 160, f_bertrand(2 + 7 * k / 160)) for k in range(161)]
    corps.append(r"\fill[remplV] " + " -- ".join(f"(axis cs:{x:.4f},{y:.4f})" for x, y in [(2, 0)] + pts + [(9, 0)]) + " -- cycle;")
    for k in range(2, 9):
        corps.append(rect(k, k + 1, 0, f_bertrand(k), "rectO"))
    corps.append(plot(f_bertrand, 1.75, 9.3))
    corps.append(lab(4.2, f_bertrand(4.2) + 0.12, r"$y = \frac{1}{t\ln t}$", "south west", N))
    return axe("width=5.0cm, height=3.2cm, xmin=1.3, xmax=9.8, ymin=0, ymax=0.95, "
               "xtick={2,3,4,5,6,7,8,9}, ytick={0.5}, yticklabels={$0{,}5$}, xlabel={$t$}, ylabel={}",
               "\n".join(corps),
               notes([("noteO", r"rectangles : $\sum_{k=2}^{n} f(k)$ ;"),
                      ("noteV", r"aire verte : $\int_2^{n+1} f = \ln(\ln(n + 1)) - \ln(\ln 2)$")]))


FIGURES["e5_bertrand_rect"] = _bertrand_rect()


def _bertrand_carte():
    corps = [
        r"\fill[remplV] (axis cs:1,-1) rectangle (axis cs:2.4,3);",
        r"\fill[remplO] (axis cs:0,-1) rectangle (axis cs:1,3);",
        seg(1, 1, 1, 3, "otGreenDark,line width=2.4pt"),
        seg(1, -1, 1, 1, "otOrange!85!black,line width=2.4pt"),
        r"\fill[white] (axis cs:1,1) circle (2.6pt);",
        r"\draw[otOrange!85!black,line width=1pt] (axis cs:1,1) circle (2.6pt);",
        lab(1.7, 2.55, r"converge", "center", V),
        lab(0.5, 2.55, r"diverge", "center", O_),
        lab(1.08, 1.7, r"$\beta > 1$", "west", V),
        lab(1.08, -0.3, r"$\beta \leq 1$", "west", O_),
    ]
    return axe("width=4.6cm, height=3.6cm, xmin=0, xmax=2.4, ymin=-1, ymax=3, "
               "xtick={1,2}, ytick={1,2}, xlabel={$\\alpha$}, ylabel={$\\beta$}, axis lines=left",
               "\n".join(corps),
               notes([("noteV", r"convergence : $\alpha > 1$, ou $\alpha = 1$ et $\beta > 1$")]))


FIGURES["e5_carte"] = _bertrand_carte()
TOLERE["e5_carte"] = "les mots « converge » / « diverge » sont posés sur des aplats clairs (remplissages à 22 %), pas sur des traits"

# --- ex. 6 : intervalles emboîtés pour x = 7/22
def _zoom():
    x = 7 / 22
    L = 4.4
    niveaux = [(0.0, 1.0, 0.1, 0.3, r"$0$", r"$1$", r"$D_1 = 0{,}3$"),
               (0.3, 0.4, 0.01, 0.31, r"$0{,}3$", r"$0{,}4$", r"$D_2 = 0{,}31$"),
               (0.31, 0.32, 0.001, 0.318, r"$0{,}31$", r"$0{,}32$", r"$D_3 = 0{,}318$")]
    corps = [r"\begin{tikzpicture}"]
    for i, (a, b, pas, d, ta, tb, td) in enumerate(niveaux):
        y = -1.25 * i
        X = lambda v: (v - a) / (b - a) * L
        corps.append(rf"\draw[otMuted,line width=0.7pt] (0,{y}) -- ({L},{y});")
        for k in range(11):
            corps.append(rf"\draw[otMuted,line width=0.5pt] ({k * L / 10:.4f},{y - 0.07:.3f}) -- ({k * L / 10:.4f},{y + 0.07:.3f});")
        corps.append(rf"\draw[otGreenDark,line width=3.2pt] ({X(d):.4f},{y}) -- ({X(d + pas):.4f},{y});")
        corps.append(rf"\fill[otNavy] ({X(x):.4f},{y}) circle (2.2pt);")
        corps.append(rf"\node[rep,anchor=north] at (0,{y - 0.1:.3f}) {{{ta}}};")
        corps.append(rf"\node[rep,anchor=north] at ({L},{y - 0.1:.3f}) {{{tb}}};")
        corps.append(rf"\node[text=otGreenDark,anchor=west,font=\small] at ({L + 0.15:.3f},{y:.3f}) {{{td}}};")
        if i < 2:
            corps.append(rf"\draw[guide] ({X(d):.4f},{y - 0.1:.3f}) -- (0,{y - 1.15:.3f});")
            corps.append(rf"\draw[guide] ({X(d + pas):.4f},{y - 0.1:.3f}) -- ({L},{y - 1.15:.3f});")
    corps.append(rf"\node[noteN,anchor=north] at ({L / 2 + 0.7},-2.95) {{point bleu : $x = 7/22$ ; à chaque étape,}};")
    corps.append(rf"\node[noteV,anchor=north] at ({L / 2 + 0.7},-3.35) {{$D_n \leq x < D_n + 10^{{-n}}$ (segment vert)}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e6_zoom"] = _zoom()

# --- ex. 7 : quotients de d'Alembert
def _quotients():
    corps = [seg(0, 1, 26, 1, "guide")]
    for a, coul in ((3, N), (E, V), (2, O_)):
        corps.append(seg(0, a / E, 26, a / E, coul + ",line width=0.4pt,dash pattern=on 1.5pt off 1.5pt"))
        for nn in range(1, 26):
            corps.append(pt(nn, quotient_dalembert(a, nn), coul, 1.5))
    return axe("width=5.0cm, height=3.4cm, xmin=0, xmax=26.5, ymin=0.6, ymax=1.62, "
               "xtick={5,10,15,20,25}, ytick={0.8,1,1.2,1.4}, yticklabels={$0{,}8$,$1$,$1{,}2$,$1{,}4$}, "
               "xlabel={$n$}, ylabel={}",
               "\n".join(corps),
               legende([[("pt:otNavy", r"$a = 3$"), ("pt:otGreenDark", r"$a = \mathrm{e}$"), ("pt:otOrange!80!black", r"$a = 2$")]]) +
               notes([("noteF", r"$\frac{u_{n+1}}{u_n}$ tend vers $\frac{a}{\mathrm{e}}$ ;"),
                      ("noteV", r"pour $a = \mathrm{e}$, il reste au-dessus de $1$")], dy0=30))


FIGURES["e7_quotients"] = _quotients()

# --- ex. 8 : carte selon alpha, puis sommes partielles pour alpha = 1/2
def _carte_alpha():
    L = 5.4
    X = lambda a: a / 1.5 * L
    corps = [r"\begin{tikzpicture}",
             rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] (0,0) -- ({L + 0.3},0);",
             rf"\draw[otOrange!85!black,line width=3pt] (0.03,0) -- ({X(0.5):.3f},0);",
             rf"\draw[otNavy,line width=3pt] ({X(0.5) + 0.05:.3f},0) -- ({X(1):.3f},0);",
             rf"\draw[otGreenDark,line width=3pt] ({X(1) + 0.05:.3f},0) -- ({L},0);"]
    for a, t in ((0, r"$0$"), (0.5, r"$\frac{1}{2}$"), (1, r"$1$")):
        corps.append(rf"\draw[otMuted,line width=0.5pt] ({X(a):.3f},-0.1) -- ({X(a):.3f},-0.22);")
        corps.append(rf"\node[rep,anchor=north] at ({X(a):.3f},-0.24) {{{t}}};")
    corps.append(rf"\node[rep,anchor=north west] at ({L + 0.05},-0.05) {{$\alpha$}};")
    corps.append(rf"\node[noteO,anchor=south] at ({X(0.25):.3f},0.15) {{diverge}};")
    corps.append(rf"\node[noteN,anchor=south] at ({X(0.75) - 0.12:.3f},0.15) {{convergente}};")
    corps.append(rf"\node[noteN,anchor=south] at ({X(0.75) - 0.12:.3f},0.47) {{semi-}};")
    corps.append(rf"\node[noteV,anchor=south] at ({X(1.25) + 0.15:.3f},0.15) {{convergente}};")
    corps.append(rf"\node[noteV,anchor=south] at ({X(1.25) + 0.15:.3f},0.47) {{absolument}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e8_carte"] = _carte_alpha()


def _sommes8():
    K = S8[-1][1] + math.log(S8[-1][0])
    corps = [ligne(S8, "otNavy,line width=0.5pt")]
    for nn, s in S8[::2]:
        corps.append(pt(nn, s, N, 1.1))
    corps.append(plot(lambda x: -math.log(x) + K, 2, 152, "vertT"))
    return axe("width=5.0cm, height=3.3cm, xmin=0, xmax=156, ymin=-5.2, ymax=1.2, "
               "xtick={50,100,150}, ytick={-4,-2}, xlabel={$N$}, ylabel={}",
               "\n".join(corps),
               legende([[("courbe", r"$S_N$ pour $\alpha = \frac{1}{2}$")],
                        [("vertT", r"$-\ln N + C$")]]))


FIGURES["e8_sommes"] = _sommes8()

# --- ex. 9 : diagonales du carré de la série géométrique, puis le contre-exemple
def _diag9():
    c, h = 0.95, 0.6
    corps = [r"\begin{tikzpicture}"]
    for l in range(4):
        corps.append(rf"\node[rep] at ({l * c:.3f},0.42) {{$x^{l}$}};")
    for k in range(4):
        y = -k * h
        corps.append(rf"\node[rep,anchor=east] at ({-0.55:.3f},{y:.3f}) {{$x^{k}$}};")
        for l in range(4):
            corps.append(rf"\fill[{teinte_diag(k + l, 3)}] ({l * c - c / 2 + 0.02:.3f},{y - h / 2 + 0.02:.3f}) rectangle ({l * c + c / 2 - 0.02:.3f},{y + h / 2 - 0.02:.3f});")
            e = k + l
            corps.append(rf"\node[text=otInk] at ({l * c:.3f},{y:.3f}) {{{'$1$' if e == 0 else ('$x$' if e == 1 else f'$x^{e}$')}}};")
    yb = -4 * h + 0.1
    corps.append(rf"\node[noteV,anchor=north] at ({1.5 * c:.3f},{yb:.3f}) {{diagonale $k + \ell = n$ (en orange : $n = 3$) :}};")
    corps.append(rf"\node[noteV,anchor=north] at ({1.5 * c:.3f},{yb - 0.4:.3f}) {{$n + 1$ termes égaux à $x^n$, d’où $c_n = (n + 1)x^n$}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e9_diagonales"] = _diag9()


def _cn9():
    corps = [seg(0, 1, 31, 1, "orangeT"), seg(0, -1, 31, -1, "orangeT"),
             ligne([(nn, c9(nn)) for nn in range(31)], "fin")]
    for nn in range(31):
        corps.append(pt(nn, c9(nn), N, 1.5))
    return axe("width=5.0cm, height=3.4cm, xmin=-0.5, xmax=31.5, ymin=-3.6, ymax=3.6, "
               "xtick={10,20,30}, ytick={-3,-1,1,3}, xlabel={$n$}, ylabel={}, axis lines=left",
               "\n".join(corps),
               legende([[("pt:otNavy", r"$c_n$"), ("orangeT", r"$|c_n| \geq 1$ : pas de limite nulle")]]))


FIGURES["e9_cn"] = _cn9()

# --- ex. 10 : réarrangement
def _rearrangement():
    corps = [seg(0, LN2, 46, LN2, "otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt"),
             seg(0, 1.5 * LN2, 46, 1.5 * LN2, "vertT")]
    for nn, s in S10_DEPART:
        corps.append(pt(nn, s, N, 1.3))
    for nn, s in S10_REORD:
        corps.append(pt(nn, s, V, 1.3))
    return axe("width=5.0cm, height=3.4cm, xmin=0, xmax=46, ymin=0.45, ymax=1.38, "
               "xtick={15,30,45}, ytick={0.5,1}, yticklabels={$0{,}5$,$1$}, xlabel={$m$}, ylabel={}",
               "\n".join(corps),
               legende([[("pt:otNavy", r"ordre usuel : vers $\ln 2$")],
                        [("pt:otGreenDark", r"deux $+$, un $-$ : vers $\frac{3}{2}\ln 2$")]]))


FIGURES["e10_rearrangement"] = _rearrangement()

# --- ex. 11 : encadrement de 1/theta^2
def _cotan():
    cot2 = lambda t: (math.cos(t) / math.sin(t)) ** 2
    corps = [plot(lambda t: 1 + cot2(t), 0.36, PI / 2, "pale"),
             plot(lambda t: 1 / t ** 2, 0.36, PI / 2, "vert"),
             plot(cot2, 0.34, PI / 2, "courbe"),
             seg(PI / 2, 0, PI / 2, 8.4, "guide")]
    return axe("width=4.8cm, height=3.6cm, xmin=0, xmax=1.8, ymin=0, ymax=8.6, "
               "xtick={0.5,1,1.5708}, xticklabels={$0{,}5$,$1$,$\\frac{\\pi}{2}$}, ytick={2,4,6,8}, "
               "xlabel={$\\theta$}, ylabel={}",
               "\n".join(corps),
               legende([[("pale", r"$1 + \mathrm{cotan}^2\,\theta$"), ("vert", r"$\frac{1}{\theta^2}$"),
                         ("courbe", r"$\mathrm{cotan}^2\,\theta$")]]))


FIGURES["e11_cotan"] = _cotan()
XLAB["e11_cotan"] = [(0.5, "c", r"0{,}5"), (1, "c", "1"), (1.5708, "c", r"\frac{\pi}{2}")]

# --- ex. 12 : grille et diagonales, puis signes de a_{p,q}
def _grille12(corrige):
    c, d = 0.6, 0.75                    # pas de la grille, décalage (place des étiquettes I_n)
    X = lambda p: d + (p - 1) * c
    corps = [r"\begin{tikzpicture}",
             rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] (0,0) -- ({X(6) + 0.5:.3f},0);",
             rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] (0,0) -- (0,{X(6) + 0.5:.3f});",
             rf"\node[rep,anchor=north west] at ({X(6) + 0.4:.3f},-0.02) {{$p$}};",
             rf"\node[rep,anchor=south east] at (-0.02,{X(6) + 0.4:.3f}) {{$q$}};"]
    for t in range(1, 7):
        corps.append(rf"\node[rep,anchor=north] at ({X(t):.3f},-0.04) {{{t}}};")
        corps.append(rf"\node[rep,anchor=east] at (-0.04,{X(t):.3f}) {{{t}}};")
    teintes = ["otNavy", "otGreenDark", "otOrange!85!black"]
    for n in range(2, 8):
        coul = teintes[n % 3] if corrige else "otMuted!80"
        corps.append(rf"\draw[{coul},line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({X(n - 1) + 0.15:.3f},{X(1) - 0.15:.3f}) -- ({X(1) - 0.3:.3f},{X(n - 1) + 0.3:.3f});")
    for p in range(1, 7):
        for q in range(1, 7):
            n = p + q
            coul = teintes[n % 3] if (corrige and n <= 7) else "otNavy"
            corps.append(rf"\fill[{coul}] ({X(p):.3f},{X(q):.3f}) circle (1.8pt);")
    for n in range(2, 8):
        coul = teintes[n % 3] if corrige else "otMuted"
        corps.append(rf"\node[text={coul},anchor=south east,font=\small,inner sep=1pt] at ({X(1) - 0.3:.3f},{X(n - 1) + 0.3:.3f}) {{$I_{{{n}}}$}};")
    if corrige:
        corps.append(rf"\node[noteV,anchor=north] at ({X(3.5):.3f},-0.45) {{$I_2$ : 1 couple, $I_3$ : 2 couples… ;}};")
        corps.append(rf"\node[noteV,anchor=north] at ({X(3.5):.3f},-0.85) {{$I_n$ : $n - 1$ couples, tous de valeur $1/n^s$}};")
    else:
        corps.append(rf"\node[noteF,anchor=north] at ({X(3.5):.3f},-0.45) {{les paquets $I_n$ : les diagonales $p + q = n$}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e12_grille"] = _grille12(False)
FIGURES["e12_grille_corr"] = _grille12(True)


def _signes12():
    c, h = 0.9, 0.62
    corps = [r"\begin{tikzpicture}"]
    for q in range(1, 5):
        corps.append(rf"\node[rep] at ({q * c:.3f},0.42) {{$q = {q}$}};")
    corps.append(rf"\node[rep] at ({5.4 * c:.3f},0.42) {{ligne}};")
    for p in range(1, 5):
        y = -(p - 1) * h
        corps.append(rf"\node[rep,anchor=east] at ({0.5 * c:.3f},{y:.3f}) {{$p = {p}$}};")
        for q in range(1, 5):
            v = a12(p, q)
            x = q * c
            if v > 0:
                corps.append(rf"\fill[otGreen!20] ({x - c / 2 + 0.02:.3f},{y - h / 2 + 0.02:.3f}) rectangle ({x + c / 2 - 0.02:.3f},{y + h / 2 - 0.02:.3f});")
                corps.append(rf"\node[text=otGreenDark,font=\small] at ({x:.3f},{y:.3f}) {{${tex_slash(v)}$}};")
            elif v < 0:
                corps.append(rf"\fill[otOrange!18] ({x - c / 2 + 0.02:.3f},{y - h / 2 + 0.02:.3f}) rectangle ({x + c / 2 - 0.02:.3f},{y + h / 2 - 0.02:.3f});")
                corps.append(rf"\node[text=otOrange!85!black,font=\small] at ({x:.3f},{y:.3f}) {{${tex_slash(v)}$}};")
            else:
                corps.append(rf"\node[text=otMuted!70,font=\small] at ({x:.3f},{y:.3f}) {{$0$}};")
        corps.append(rf"\node[rep] at ({4.68 * c:.3f},{y:.3f}) {{$\cdots$}};")
        corps.append(rf"\node[text=otGreenDark,font=\small] at ({5.4 * c:.3f},{y:.3f}) {{${tex_slash(Fr(3, 4 * p * p))}$}};")
    yb = -4 * h + 0.1
    corps.append(rf"\node[rep,anchor=east] at ({0.5 * c:.3f},{yb:.3f}) {{colonne}};")
    for q in range(1, 5):
        corps.append(rf"\node[text=otOrange!85!black,font=\small] at ({q * c:.3f},{yb:.3f}) {{${tex_slash(Fr(-3, 4 * q * q))}$}};")
    corps.append(rf"\node[noteV,anchor=north] at ({2.9 * c:.3f},{yb - 0.4:.3f}) {{vert : positif ; orange : négatif}};")
    corps.append(rf"\node[noteF,anchor=north] at ({2.9 * c:.3f},{yb - 0.8:.3f}) {{lignes : $3/(4p^2)$ ; colonnes : $-3/(4q^2)$}};")
    corps.append(r"\end{tikzpicture}")
    return "\n".join(corps)


FIGURES["e12_signes"] = _signes12()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def absolue_convergence():
    import math
    S, T, s_, t_ = [], [], 0.0, 0.0
    for n in range(16):
        u = (-1) ** n / (n + 1) ** 2
        s_ += u
        t_ += abs(u)
        S.append((n, s_))
        T.append((n, t_))
    c = r"  \draw[otNavy!60,line width=.7pt,dash pattern=on 3pt off 2pt] (axis cs:0,%.5f) -- (axis cs:15.6,%.5f);" % (math.pi ** 2 / 6, math.pi ** 2 / 6) + "\n"
    c += r"  \draw[otGreenDark!70,line width=.7pt,dash pattern=on 3pt off 2pt] (axis cs:0,%.5f) -- (axis cs:15.6,%.5f);" % (math.pi ** 2 / 12, math.pi ** 2 / 12) + "\n"
    c += r"  \draw[otGreenDark!55,line width=.5pt] " + " -- ".join("(axis cs:%d,%.5f)" % p for p in S) + ";\n"
    c += "".join(r"  \fill[otNavy] (axis cs:%d,%.5f) circle (1.8pt);" % p + "\n" for p in T)
    c += "".join(r"  \fill[otGreenDark] (axis cs:%d,%.5f) circle (1.8pt);" % p + "\n" for p in S)
    # 19/11 : largeur ramenée sous 656 px, légendes sous le graphique au style du chapitre
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, name=ax, grid=none, width=5.3cm, height=4.2cm, xmin=-0.5, xmax=16, ymin=0, ymax=1.95,
  xtick={0,5,10,15}, ytick={0.8225,1.6449}, yticklabels={$\frac{\pi^2}{12}$,$\frac{\pi^2}{6}$}, xlabel={$N$}, ylabel={}]
""" + c + r"""\end{axis}
\node[noteN,anchor=north,yshift=-0.1cm] (l1) at (ax.outer south) {en bleu : sommes partielles de $\sum |u_n|$,\\croissantes, de limite $\frac{\pi^2}{6}$ ;};
\node[noteV,anchor=north] at (l1.south) {en vert : sommes partielles de $\sum u_n$,\\elles oscillent, de limite $\frac{\pi^2}{12}$};
\end{tikzpicture}"""


FIGURES["cours_absolue_convergence"] = absolue_convergence()
