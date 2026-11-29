# -*- coding: utf-8 -*-
"""Figures de la notion « Nombres réels et suites numériques » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 5) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Repères tracés en TikZ simple (classe Repere) : coordonnées calculées en Python,
graduations posées à la main, du côté libre des courbes. Largeur visée ≤ 6,6 cm
(≈ 650 px à 240 ppp) : affichage en taille réelle dans le cadre du téléphone.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  guideV/.style={otGreenDark,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  guideF/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  limite/.style={otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt},
  epais/.style={otNavy,line width=2.6pt,line cap=butt},
  chemin/.style={otGreen,line width=0.9pt},
  cheminO/.style={otOrange!85!black,line width=0.9pt},
}
"""

V = "otGreenDark"
N = "otNavy"
O = "otOrange!85!black"
M = "otMuted"

FIGURES = {}
TOLERE = {}


def _n(v):
    return f"{v:.3f}"


def tikz(lignes, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(l for l in lignes if l) + "\n\\end{tikzpicture}"


class Repere:
    """Repère : abscisse x ↦ (x - x0)·sx cm, ordonnée y ↦ (y - y0)·sy cm.

    Les axes se coupent au point (x0, y0) (en général l’origine)."""

    def __init__(self, sx, sy, xmin, xmax, ymin, ymax, x0=0.0, y0=0.0):
        self.sx, self.sy = sx, sy
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.x0, self.y0 = x0, y0

    def X(self, x):
        return (x - self.x0) * self.sx

    def Y(self, y):
        return (y - self.y0) * self.sy

    def P(self, x, y):
        return f"({_n(self.X(x))},{_n(self.Y(y))})"

    def axes(self, xlab=r"$x$", ylab=r"$y$"):
        l = [rf"\draw[axe] {self.P(self.xmin, self.y0)} -- {self.P(self.xmax, self.y0)};",
             rf"\draw[axe] {self.P(self.x0, self.ymin)} -- {self.P(self.x0, self.ymax)};"]
        if xlab:
            l.append(rf"\node[text=otMuted,anchor=west,inner sep=1.5pt] at {self.P(self.xmax, self.y0)} {{{xlab}}};")
        if ylab:
            l.append(rf"\node[text=otMuted,anchor=south,inner sep=1.5pt] at {self.P(self.x0, self.ymax)} {{{ylab}}};")
        return l

    def gx(self, x, lab, cote="c", coul="otMuted", trait=True):
        """Graduation sur l’axe des abscisses ; étiquette dessous (c), ou dessus (h)."""
        l = []
        if trait:
            l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(self.X(x))},{_n(self.Y(self.y0) - 0.06)}) -- ({_n(self.X(x))},{_n(self.Y(self.y0) + 0.06)});")
        anc = {"c": "north", "h": "south", "g": "north east", "d": "north west"}[cote]
        dy = -0.1 if cote != "h" else 0.1
        l.append(rf"\node[grad,text={coul},anchor={anc},inner sep=1pt] at ({_n(self.X(x))},{_n(self.Y(self.y0) + dy)}) {{{lab}}};")
        return l

    def gy(self, y, lab, coul="otMuted", trait=True, cote="g"):
        l = []
        if trait:
            l.append(rf"\draw[otMuted,line width=0.5pt] ({_n(self.X(self.x0) - 0.06)},{_n(self.Y(y))}) -- ({_n(self.X(self.x0) + 0.06)},{_n(self.Y(y))});")
        if cote == "g":
            l.append(rf"\node[grad,text={coul},anchor=east,inner sep=1pt] at ({_n(self.X(self.x0) - 0.1)},{_n(self.Y(y))}) {{{lab}}};")
        else:
            l.append(rf"\node[grad,text={coul},anchor=west,inner sep=1pt] at ({_n(self.X(self.x0) + 0.1)},{_n(self.Y(y))}) {{{lab}}};")
        return l

    def point(self, x, y, coul="otNavy", r=1.7):
        return rf"\fill[{coul}] {self.P(x, y)} circle ({r}pt);"

    def rond(self, x, y, coul="otGreenDark", r=2.2):
        return rf"\draw[{coul},fill=white,line width=0.9pt] {self.P(x, y)} circle ({r}pt);"

    def courbe(self, f, a, b, style="otNavy,line width=1.2pt", n=160):
        pts = []
        for k in range(n + 1):
            x = a + (b - a) * k / n
            pts.append(self.P(x, f(x)))
        return rf"\draw[{style}] plot coordinates {{{' '.join(pts)}}};"

    def hline(self, y, a, b, style):
        return rf"\draw[{style}] {self.P(a, y)} -- {self.P(b, y)};"

    def vline(self, x, a, b, style):
        return rf"\draw[{style}] {self.P(x, a)} -- {self.P(x, b)};"


def note(x, y, texte, style="noteF", anc="north"):
    return rf"\node[{style},anchor={anc}] at ({_n(x)},{_n(y)}) {{{texte}}};"


def legende(x, y, items, dy=0.42):
    """Légende en colonne : items = [(couleur, texte)], pastille colorée puis texte."""
    l = []
    for k, (coul, txt) in enumerate(items):
        yy = y - k * dy
        l.append(rf"\fill[{coul}] ({_n(x)},{_n(yy)}) circle (2pt);")
        l.append(rf"\node[noteF,anchor=west,text=otInk] at ({_n(x + 0.12)},{_n(yy)}) {{{txt}}};")
    return l


def droite_reelle(x0, x1, y=0.0):
    return rf"\draw[axe] ({_n(x0)},{_n(y)}) -- ({_n(x1)},{_n(y)});"


def tick(x, y=0.0, h=0.07, coul="otMuted", lw=0.6):
    return rf"\draw[{coul},line width={lw}pt] ({_n(x)},{_n(y - h)}) -- ({_n(x)},{_n(y + h)});"


def lab(x, y, texte, anc="north", coul="otInk", inner=1.2):
    return rf"\node[anchor={anc},inner sep={inner}pt,text={coul}] at ({_n(x)},{_n(y)}) {{{texte}}};"


def crochet(x, y, sens, coul="otGreenDark", h=0.13, w=0.07):
    """Crochet d’intervalle : sens « ] » ou « [ » (ouvert) dessiné en traits."""
    if sens == "]":   # pointe vers la gauche à gauche de l’intervalle : ]
        return rf"\draw[{coul},line width=1pt] ({_n(x - w)},{_n(y + h)}) -- ({_n(x)},{_n(y + h)}) -- ({_n(x)},{_n(y - h)}) -- ({_n(x - w)},{_n(y - h)});"
    return rf"\draw[{coul},line width=1pt] ({_n(x + w)},{_n(y + h)}) -- ({_n(x)},{_n(y + h)}) -- ({_n(x)},{_n(y - h)}) -- ({_n(x + w)},{_n(y - h)});"


# ====================================================================== COURS
# --- 1. ensembles de nombres emboîtés
def _ensembles():
    l = []
    boites = [  # (nom, largeur, hauteur, remplissage)
        (r"\mathbb{R}", 6.4, 3.5, "white"),
        (r"\mathbb{Q}", 4.85, 2.9, "otNavy!5"),
        (r"\mathbb{D}", 3.6, 2.3, "otNavy!9"),
        (r"\mathbb{Z}", 2.45, 1.7, "otNavy!13"),
        (r"\mathbb{N}", 1.3, 1.1, "otNavy!18"),
    ]
    for nom, w, h, fill in boites:
        l.append(rf"\filldraw[fill={fill},draw=otNavy,line width=0.8pt,rounded corners=4pt] (0,0) rectangle ({w},{h});")
        l.append(rf"\node[anchor=north west,inner sep=1.5pt,text=otNavy] at (0.08,{h - 0.06}) {{${nom}$}};")
    l.append(r"\node[text=otInk] at (0.42,0.32) {$0$};")
    l.append(r"\node[text=otInk] at (0.95,0.32) {$7$};")
    l.append(r"\node[text=otInk] at (1.88,0.6) {$-3$};")
    l.append(r"\node[text=otInk] at (3.02,1.15) {$2{,}5$};")
    l.append(r"\node[text=otInk] at (3.02,0.45) {$-0{,}01$};")
    l.append(r"\node[text=otInk] at (4.22,1.55) {$\dfrac{1}{3}$};")
    l.append(r"\node[text=otInk] at (4.22,0.55) {$-\dfrac{2}{7}$};")
    l.append(r"\node[text=otGreenDark] at (5.62,2.35) {$\sqrt{2}$};")
    l.append(r"\node[text=otGreenDark] at (5.62,1.5) {$\pi$};")
    l.append(r"\node[text=otGreenDark] at (5.62,0.65) {$\mathrm{e}$};")
    l.append(r"\node[noteV,anchor=north] at (3.2,-0.12) {en vert : des irrationnels,\\éléments de $\mathbb{R} \setminus \mathbb{Q}$};")
    return tikz(l)


FIGURES["c_ensembles"] = _ensembles()


# --- 2. borne supérieure atteinte ou non
def _sup():
    s = 3.3
    ox = 0.4
    l = []
    # première droite : X = [0 ; 1]
    y1 = 0.0
    l.append(droite_reelle(ox - 0.35, ox + 1.42 * s, y1))
    l.append(rf"\draw[otOrange,line width=4pt,line cap=butt,opacity=0.55] ({_n(ox + s)},{y1}) -- ({_n(ox + 1.36 * s)},{y1});")
    l.append(rf"\draw[epais] ({_n(ox)},{y1}) -- ({_n(ox + s)},{y1});")
    l.append(rf"\fill[otNavy] ({_n(ox)},{y1}) circle (2.4pt);")
    l.append(rf"\fill[otGreenDark] ({_n(ox + s)},{y1}) circle (2.6pt);")
    l.append(lab(ox, y1 - 0.14, r"$0$", "north", "otMuted"))
    l.append(lab(ox + s, y1 - 0.14, r"$1$", "north", "otGreenDark"))
    l.append(note(ox + 0.5 * s, y1 + 0.16, r"$X = [0\,;1]$", "noteN", "south"))
    l.append(note(ox + s, y1 + 0.16, r"$\sup X = \max X$", "noteV", "south west"))
    # seconde droite : A = {1 - 1/n}
    y2 = -1.45
    l.append(droite_reelle(ox - 0.35, ox + 1.42 * s, y2))
    l.append(rf"\draw[otOrange,line width=4pt,line cap=butt,opacity=0.55] ({_n(ox + s)},{y2}) -- ({_n(ox + 1.36 * s)},{y2});")
    for n in range(1, 40):
        x = 1 - 1 / n
        r = 2.3 if n < 8 else 1.5
        l.append(rf"\fill[otNavy] ({_n(ox + x * s)},{y2}) circle ({r}pt);")
    l.append(rf"\draw[otGreenDark,fill=white,line width=1pt] ({_n(ox + s)},{y2}) circle (2.6pt);")
    l.append(lab(ox, y2 - 0.14, r"$0$", "north", "otMuted"))
    l.append(lab(ox + 0.5 * s, y2 - 0.14, r"$\frac{1}{2}$", "north", "otMuted"))
    l.append(lab(ox + s, y2 - 0.14, r"$1$", "north", "otGreenDark"))
    l.append(note(ox + 0.42 * s, y2 + 0.16, r"$A = \left\{1 - \frac{1}{n},\ n \ge 1\right\}$", "noteN", "south"))
    l.append(note(ox + s, y2 + 0.16, r"$\sup A = 1 \notin A$", "noteV", "south west"))
    l.append(note(ox + 0.62 * s, y2 - 0.62, r"en orange : les majorants ;\\le plus petit est la borne supérieure", "noteO", "north"))
    return tikz(l)


FIGURES["c_sup"] = _sup()


# --- 3. caractérisation par epsilon
def _sup_eps():
    s = 1.0
    l = [droite_reelle(-0.2, 5.9)]
    l.append(r"\draw[epais] (0.3,0) -- (2.0,0);")
    pts = [2.7, 3.45, 3.95, 4.3, 4.55, 4.72, 4.84, 4.92, 4.97, 5.0]
    for x in pts:
        l.append(rf"\fill[otNavy] ({x},0) circle (1.9pt);")
    Mx, e = 5.08, 1.0
    l.append(rf"\draw[otGreen,line width=4pt,line cap=butt,opacity=0.5] ({_n(Mx - e)},0) -- ({_n(Mx)},0);")
    l.append(tick(Mx, 0, 0.16, "otGreenDark", 1.1))
    l.append(tick(Mx - e, 0, 0.16, "otOrange!85!black", 1.1))
    l.append(lab(Mx, -0.2, r"$M$", "north", "otGreenDark"))
    l.append(lab(Mx - e, -0.2, r"$M - \varepsilon$", "north", "otOrange!80!black"))
    l.append(rf"\fill[otGreenDark] (4.55,0) circle (2.5pt);")
    l.append(lab(4.55, 0.16, r"$x$", "south", "otGreenDark"))
    l.append(lab(1.15, 0.16, r"$X$", "south", "otNavy"))
    l.append(note(3.0, -0.75, r"$M$ majore $X$, et pour tout $\varepsilon > 0$,\\un élément $x$ de $X$ dépasse $M - \varepsilon$", "noteF", "north"))
    return tikz(l)


FIGURES["c_sup_eps"] = _sup_eps()


# --- 4. caractérisation des intervalles
def _intervalle():
    s = 1.8
    l = [droite_reelle(-0.25, 3.35 * s)]
    l.append(rf"\draw[epais] (0,0) -- ({s},0);")
    l.append(rf"\draw[epais] ({2 * s},0) -- ({3 * s},0);")
    for x in (0, 1, 2, 3):
        l.append(rf"\fill[otNavy] ({x * s},0) circle (2.3pt);")
        l.append(lab(x * s, -0.14, rf"${x}$", "north", "otMuted"))
    a, b = 0.5 * s, 2.5 * s
    l.append(rf"\fill[otGreenDark] ({a},0) circle (2.5pt);")
    l.append(rf"\fill[otGreenDark] ({b},0) circle (2.5pt);")
    l.append(lab(a, 0.14, r"$a$", "south", "otGreenDark"))
    l.append(lab(b, 0.14, r"$b$", "south", "otGreenDark"))
    l.append(rf"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] ({a},0.62) -- ({b},0.62);")
    l.append(rf"\draw[otGreenDark,line width=0.6pt] ({a},0.52) -- ({a},0.72) ({b},0.52) -- ({b},0.72);")
    l.append(note(1.5 * s, 0.7, r"$[a\,;b]$", "noteV", "south"))
    l.append(rf"\draw[otOrange,line width=4pt,line cap=butt,opacity=0.6] ({s + 0.08},0) -- ({2 * s - 0.08},0);")
    l.append(note(1.5 * s, -0.5, r"un trou : $\frac{3}{2} \notin X$", "noteO", "north"))
    l.append(note(1.5 * s, -1.0, r"$X = [0\,;1] \cup [2\,;3]$ n’est pas un intervalle", "noteN", "north"))
    return tikz(l)


FIGURES["c_intervalle"] = _intervalle()


# --- 5. densité : une grille de pas 10^{-n} a un point dans ]a ; b[
def _densite():
    l = [droite_reelle(-0.15, 6.1)]
    a, b = 0.45, 5.35
    pas = 0.62
    xs = [0.2 + k * pas for k in range(10)]
    for x in xs:
        coul = "otGreenDark" if abs(x - 0.82) < 1e-6 else "otMuted"
        lw = 1.2 if coul == "otGreenDark" else 0.6
        l.append(tick(x, 0, 0.1 if coul == "otMuted" else 0.16, coul, lw))
    l.append(rf"\draw[otGreen,line width=4pt,line cap=butt,opacity=0.35] ({a},0) -- ({b},0);")
    l.append(crochet(a, 0, "]", "otNavy"))
    l.append(crochet(b, 0, "[", "otNavy"))
    l.append(lab(a, -0.2, r"$a$", "north east", "otNavy"))
    l.append(lab(b, -0.2, r"$b$", "north", "otNavy"))
    l.append(rf"\fill[otGreenDark] (0.82,0) circle (2.3pt);")
    l.append(lab(0.82, 0.2, r"$d$", "south", "otGreenDark"))
    l.append(rf"\draw[cote] ({_n(xs[5])},-0.45) -- ({_n(xs[6])},-0.45) node[midway,below=1pt,font=\otRegular\fontsize{{8.5}}{{10}}\selectfont,text=otMuted] {{$10^{{-n}}$}};")
    l.append(rf"\draw[cote] ({a},0.62) -- ({b},0.62) node[midway,coteTexte] {{$b - a$}};")
    l.append(note(3.05, -1.05, r"pas $10^{-n} < b - a$ : le premier point\\de la grille après $a$, le décimal $d$,\\tombe dans $]a\,;b[$", "noteF", "north"))
    return tikz(l)


FIGURES["c_densite"] = _densite()


# --- 6. définition de la limite : bande et rang N
def _limite():
    R = Repere(0.37, 1.55, -0.4, 14.8, -0.15, 2.45)
    l = []
    ell, eps = 1.0, 0.25
    l.append(rf"\fill[otGreen!16] {R.P(0, ell - eps)} rectangle {R.P(14.4, ell + eps)};")
    l += R.axes(r"$n$", r"$u_n$")
    l.append(R.hline(ell, 0, 14.4, "otGreenDark,line width=0.7pt"))
    l.append(R.hline(ell + eps, 0, 14.4, "guideF"))
    l.append(R.hline(ell - eps, 0, 14.4, "guideF"))
    l += R.gy(ell, r"$\ell$", "otGreenDark", trait=False)
    l += R.gy(ell + eps, r"$\ell + \varepsilon$", trait=False)
    l += R.gy(ell - eps, r"$\ell - \varepsilon$", trait=False)
    Nr = 7
    l.append(R.vline(Nr, 0, 2.2, "guideF"))
    l += R.gx(Nr, r"$N$", "c", "otInk")
    for n in range(0, 15):
        u = ell + 1.1 * (-0.8) ** n
        l.append(R.point(n, u, "otGreenDark" if n >= Nr else "otNavy", 1.9))
    l.append(note(R.X(7.2), R.Y(-0.15) - 0.42, r"à partir du rang $N$, tous les termes\\(en vert) restent dans la bande\\$[\ell - \varepsilon\,;\ell + \varepsilon]$", "noteF", "north"))
    return tikz(l)


FIGURES["c_limite"] = _limite()


# --- 7. limite infinie
def _infini():
    R = Repere(0.37, 0.55, -0.4, 14.8, -0.2, 5.6)
    l = R.axes(r"$n$", r"$u_n$")
    A = 3.0
    us = [0.35 * n + 0.6 * math.sin(1.7 * n) + 0.4 for n in range(15)]
    Nr = next(k for k in range(15) if all(u >= A for u in us[k:]))
    l.append(R.hline(A, 0, 14.4, "otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt"))
    l += R.gy(A, r"$A$", "otOrange!80!black", trait=False)
    l.append(R.vline(Nr, 0, 4.8, "guideF"))
    l += R.gx(Nr, r"$N$", "c", "otInk")
    for n, u in enumerate(us):
        l.append(R.point(n, u, "otGreenDark" if n >= Nr else "otNavy", 1.9))
    l.append(note(R.X(7.2), R.Y(-0.2) - 0.42, r"à partir du rang $N$, tous les termes\\sont au-dessus de $A$", "noteF", "north"))
    return tikz(l), Nr, us


FIGURES["c_infini"], C_INFINI_N, C_INFINI_U = _infini()


# --- 8. théorème d'encadrement
def _gendarmes():
    R = Repere(0.4, 1.7, -0.4, 14.8, -0.1, 2.1)
    l = R.axes(r"$n$", "")
    ell = 1.0
    l.append(R.hline(ell, 0, 14.4, "limite"))
    l += R.gy(ell, r"$\ell$", "otGreenDark", trait=False)
    for n in range(1, 15):
        a = ell - 0.85 / (0.45 * n + 0.55)
        b = ell + 0.75 / (0.45 * n + 0.55)
        t = 0.5 + 0.45 * math.sin(2.3 * n)
        u = a + t * (b - a)
        l.append(R.point(n, a, "otMuted!80", 1.6))
        l.append(R.point(n, b, "otMuted!80", 1.6))
        l.append(R.point(n, u, "otGreenDark", 2.0))
    l += legende(0.6, R.Y(-0.1) - 0.45, [("otMuted!80", r"$a_n$ (au-dessous) et $b_n$ (au-dessus)"), ("otGreenDark", r"$u_n$, pris en étau : il tend vers $\ell$")])
    return tikz(l)


FIGURES["c_gendarmes"] = _gendarmes()


# --- 9. limite monotone
def _monotone():
    R = Repere(0.37, 1.6, -0.4, 14.8, -0.1, 2.25)
    l = []
    ell, eps = 1.8, 0.3
    l.append(rf"\fill[otGreen!16] {R.P(0, ell - eps)} rectangle {R.P(14.4, ell)};")
    l += R.axes(r"$n$", r"$u_n$")
    l.append(R.hline(ell, 0, 14.4, "limite"))
    l.append(R.hline(ell - eps, 0, 14.4, "guideF"))
    l += R.gy(ell, r"$\ell$", "otGreenDark", trait=False)
    l += R.gy(ell - eps, r"$\ell - \varepsilon$", trait=False)
    us = [ell - 1.5 * 0.78 ** n for n in range(15)]
    Nr = next(n for n, u in enumerate(us) if u > ell - eps)
    l.append(R.vline(Nr, 0, ell - eps, "guideF"))
    l += R.gx(Nr, r"$N$", "c", "otInk")
    for n, u in enumerate(us):
        l.append(R.point(n, u, "otGreenDark" if n >= Nr else "otNavy", 1.9))
    l.append(note(R.X(7.2), R.Y(-0.1) - 0.42, r"$\ell$ : borne supérieure des termes ;\\dès que $u_N > \ell - \varepsilon$, la croissance\\coince les termes suivants", "noteF", "north"))
    return tikz(l), Nr


FIGURES["c_monotone"], C_MONOTONE_N = _monotone()


# --- 10. suites adjacentes
def _adjacentes():
    R = Repere(0.4, 1.6, -0.4, 13.8, -0.1, 2.2)
    l = R.axes(r"$n$", "")
    ell = 1.0
    l.append(R.hline(ell, 0, 13.4, "otNavy,line width=0.7pt,dash pattern=on 4pt off 2.5pt"))
    l += R.gy(ell, r"$\ell$", "otNavy", trait=False)
    for n in range(1, 14):
        a = ell - 0.9 / n ** 1.1
        b = ell + 0.75 / n ** 1.1
        l.append(R.point(n, a, "otGreenDark", 1.9))
        l.append(R.point(n, b, "otOrange", 1.9))
        if n == 2:
            l.append(rf"\draw[cote] {R.P(n + 0.4, a)} -- {R.P(n + 0.4, b)};")
    l.append(rf"\node[noteF,anchor=south] at {R.P(8.5, 1.45)} {{l’écart $b_n - a_n$ tend vers $0$}};")
    l.append(lab(R.X(1) + 0.12, R.Y(ell - 0.9) - 0.02, r"$a_n$", "west", "otGreenDark"))
    l.append(lab(R.X(1) + 0.12, R.Y(ell + 0.75) + 0.02, r"$b_n$", "west", "otOrange!80!black"))
    l.append(note(R.X(6.7), R.Y(-0.1) - 0.42, r"$(a_n)$ monte, $(b_n)$ descend,\\l’écart tend vers $0$ : la limite\\commune $\ell$ reste entre $a_n$ et $b_n$", "noteF", "north"))
    return tikz(l)


FIGURES["c_adjacentes"] = _adjacentes()


# --- 11. suites extraites paires et impaires
def _extraites():
    R = Repere(0.4, 1.55, -0.4, 14.8, -0.1, 2.15)
    l = R.axes(r"$n$", r"$u_n$")
    ell = 1.0
    l.append(R.hline(ell, 0, 14.4, "limite"))
    l += R.gy(ell, r"$\ell$", "otGreenDark", trait=False)
    for n in range(0, 15):
        u = ell + (-1) ** n * 0.95 / (0.6 * n + 1)
        l.append(R.point(n, u, "otNavy" if n % 2 == 0 else "otOrange", 2.0))
    l += legende(0.6, R.Y(-0.1) - 0.45, [("otNavy", r"$(u_{2n})$ : termes d’indices pairs"), ("otOrange", r"$(u_{2n+1})$ : termes d’indices impairs")])
    return tikz(l)


FIGURES["c_extraites"] = _extraites()


# --- 12. dichotomie de Bolzano-Weierstrass
def _dichotomie():
    phi = (math.sqrt(5) - 1) / 2
    pts = [(n * phi + 0.13) % 1 for n in range(1, 41)]
    L = 4.85
    ox = 0.75
    l = []
    inter = [(0.0, 1.0)]
    choix = ["d", "g", "d", "g"]
    for c in choix:
        a, b = inter[-1]
        m = (a + b) / 2
        inter.append((m, b) if c == "d" else (a, m))
    for k, (a, b) in enumerate(inter[:4]):
        y = -0.95 * k
        l.append(rf"\draw[otRule,line width=0.8pt] ({_n(ox)},{_n(y)}) -- ({_n(ox + L)},{_n(y)});")
        for x in pts:
            dedans = a <= x <= b
            l.append(rf"\fill[{'otNavy' if dedans else 'otMuted!45'}] ({_n(ox + x * L)},{_n(y)}) circle ({1.6 if dedans else 1.2}pt);")
        na, nb = inter[k + 1]
        l.append(rf"\draw[otGreen,line width=3.2pt,line cap=butt,opacity=0.55] ({_n(ox + na * L)},{_n(y - 0.2)}) -- ({_n(ox + nb * L)},{_n(y - 0.2)});")
        l.append(rf"\draw[otNavy,line width=0.9pt] ({_n(ox + a * L)},{_n(y - 0.12)}) -- ({_n(ox + a * L)},{_n(y + 0.12)});")
        l.append(rf"\draw[otNavy,line width=0.9pt] ({_n(ox + b * L)},{_n(y - 0.12)}) -- ({_n(ox + b * L)},{_n(y + 0.12)});")
        l.append(rf"\node[noteN,anchor=east] at ({_n(ox - 0.12)},{_n(y)}) {{$k = {k}$}};")
    l.append(note(ox + L / 2, -0.95 * 3 - 0.5, r"à chaque étape, on garde (en vert)\\une moitié qui contient\\une infinité de termes", "noteF", "north"))
    return tikz(l)


FIGURES["c_dichotomie"] = _dichotomie()


# --- 13. escalier : u_{n+1} = sqrt(2 + u_n), u_0 = 0
def _escalier(corrige=True):
    R = Repere(2.35, 2.35, -0.12, 2.5, 0.0, 2.42)
    f = lambda x: math.sqrt(2 + x)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: x, 0, 2.35, "otMuted,line width=0.7pt"))
    l.append(R.courbe(f, 0, 2.35))
    u = [0.0]
    for _ in range(6):
        u.append(f(u[-1]))
    chem = [R.P(u[0], 0)]
    for k in range(6):
        chem.append(R.P(u[k], u[k + 1]))
        chem.append(R.P(u[k + 1], u[k + 1]))
    l.append(rf"\draw[chemin] {' -- '.join(chem)};")
    for k in (1, 2):
        l.append(R.vline(u[k], 0, u[k], "guideF"))
    for k, x in enumerate(u[:2]):
        l.append(R.point(x, 0, "otGreenDark", 1.8))
        l.append(lab(R.X(x), -0.12, rf"$u_{k}$", "north", "otGreenDark"))
    l.append(rf"\fill[otNavy] {R.P(2, 2)} circle (2.2pt);")
    l.append(R.vline(2, 0, 2, "guideF"))
    l += R.gx(2, r"$2$", "c", "otInk")
    l.append(lab(R.X(0.55), R.Y(1.82), r"$y = f(x)$", "south", "otNavy"))
    l.append(lab(R.X(1.95), R.Y(1.42), r"$y = x$", "north west", "otMuted"))
    l.append(note(R.X(1.2), R.Y(-0.12) - 0.55, r"$f(x) = \sqrt{2 + x}$, $u_0 = 0$ : un escalier\\qui monte vers le point fixe $2$", "noteF", "north"))
    return tikz(l)


FIGURES["c_escalier"] = _escalier()


# --- 14. escargot : u_{n+1} = 2/(1 + u_n), u_0 = 0
def _escargot():
    R = Repere(2.3, 2.3, -0.12, 2.42, 0.0, 2.35)
    f = lambda x: 2 / (1 + x)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: x, 0, 2.25, "otMuted,line width=0.7pt"))
    l.append(R.courbe(f, 0, 2.3))
    u = [0.0]
    for _ in range(8):
        u.append(f(u[-1]))
    chem = [R.P(u[0], 0)]
    for k in range(8):
        chem.append(R.P(u[k], u[k + 1]))
        chem.append(R.P(u[k + 1], u[k + 1]))
    l.append(rf"\draw[chemin] {' -- '.join(chem)};")
    for k in (1, 2, 3):
        l.append(R.vline(u[k], 0, min(u[k], u[k + 1]), "guideF"))
    for k, x in enumerate(u[:4]):
        l.append(R.point(x, 0, "otGreenDark", 1.8))
        l.append(lab(R.X(x), -0.12, rf"$u_{k}$", "north", "otGreenDark"))
    l.append(rf"\fill[otNavy] {R.P(1, 1)} circle (2.2pt);")
    l.append(lab(R.X(2.05), R.Y(0.68), r"$y = f(x)$", "south west", "otNavy"))
    l.append(lab(R.X(2.2), R.Y(2.05), r"$y = x$", "north west", "otMuted"))
    l.append(note(R.X(1.15), R.Y(-0.12) - 0.55, r"$f(x) = \frac{2}{1 + x}$ est décroissante :\\les termes tournent autour\\du point fixe $1$ (un escargot)", "noteF", "north"))
    return tikz(l), u


FIGURES["c_escargot"], C_ESCARGOT_U = _escargot()


# ================================================================= EXERCICES
# --- n1 : la partie B
def _n1_B():
    s = 2.4
    ox = 3.25
    l = [droite_reelle(ox - 1.2 * s, ox + 1.2 * s)]
    for n in range(1, 41):
        b = (-1) ** n * (1 - 1 / n)
        l.append(rf"\fill[otNavy] ({_n(ox + b * s)},0) circle ({2.2 if n <= 6 else 1.4}pt);")
    for n, anc in ((1, "north"), (2, "north"), (3, "north"), (4, "north")):
        b = (-1) ** n * (1 - 1 / n)
        l.append(lab(ox + b * s, -0.12, rf"$b_{n}$", anc, "otNavy"))
    for v, t in ((-1, r"$\inf B = -1$"), (1, r"$\sup B = 1$")):
        l.append(rf"\draw[otGreenDark,fill=white,line width=1pt] ({_n(ox + v * s)},0) circle (2.7pt);")
        l.append(lab(ox + v * s, 0.16, t, "south", "otGreenDark"))
    l.append(note(ox, -0.62, r"termes pairs à droite, impairs à gauche ;\\les bornes $\pm 1$ ne sont jamais atteintes", "noteF", "north"))
    return tikz(l)


FIGURES["n1_B"] = _n1_B()


# --- n1 : la partie C
def _n1_C():
    R = Repere(1.22, 1.0, -0.15, 4.6, -0.15, 4.7)
    f = lambda x: x + 1 / x
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(f, 0.235, 4.2))
    l.append(R.hline(2, 0, 1, "guideV"))
    l.append(R.vline(1, 0, 2, "guideV"))
    l.append(rf"\fill[otGreenDark] {R.P(1, 2)} circle (2.4pt);")
    l += R.gx(1, r"$1$")
    for x in (2, 3, 4):
        l += R.gx(x, rf"${x}$")
    l += R.gy(2, r"$2$", "otGreenDark")
    l += R.gy(4, r"$4$")
    l.append(lab(R.X(1.08), R.Y(1.9), r"$\min C = 2$", "north west", "otGreenDark"))
    l.append(rf"\draw[otOrange!85!black,line width=0.9pt,-{{Stealth[length=2mm]}}] {R.P(4.45, 3.4)} -- {R.P(4.45, 4.5)};")
    l.append(lab(R.X(4.45), R.Y(4.52), r"$+\infty$", "south", "otOrange!80!black"))
    l.append(lab(R.X(0.42), R.Y(4.0), r"$y = x + \frac{1}{x}$", "west", "otNavy"))
    return tikz(l)


FIGURES["n1_C"] = _n1_C()


# --- n2 : suite d'entiers, bande de largeur 2/3
def _n2_entiers():
    s = 2.3
    ox = 0.4
    l = [droite_reelle(ox - 0.3, ox + 2.35 * s)]
    for k, t in ((0, r"$k - 1$"), (1, r"$k$"), (2, r"$k + 1$")):
        l.append(tick(ox + k * s, 0, 0.1, "otInk", 0.8))
        l.append(lab(ox + k * s, -0.16, t, "north", "otInk"))
    ell = 1.32
    l.append(rf"\draw[otGreen,line width=5pt,line cap=butt,opacity=0.55] ({_n(ox + (ell - 1 / 3) * s)},0) -- ({_n(ox + (ell + 1 / 3) * s)},0);")
    l.append(tick(ox + ell * s, 0, 0.16, "otGreenDark", 1.1))
    l.append(lab(ox + ell * s, -0.2, r"$\ell$", "north", "otGreenDark"))
    l.append(rf"\fill[otNavy] ({_n(ox + s)},0) circle (2.6pt);")
    l.append(lab(ox + s, 0.17, r"$u_N$", "south east", "otNavy"))
    l.append(rf"\draw[cote] ({_n(ox + (ell - 1 / 3) * s)},0.68) -- ({_n(ox + (ell + 1 / 3) * s)},0.68) node[midway,coteTexte] {{$\frac{{2}}{{3}}$}};")
    l.append(rf"\draw[otMuted!70,line width=0.4pt] ({_n(ox + (ell - 1 / 3) * s)},0.12) -- ({_n(ox + (ell - 1 / 3) * s)},0.75) ({_n(ox + (ell + 1 / 3) * s)},0.12) -- ({_n(ox + (ell + 1 / 3) * s)},0.75);")
    l.append(note(ox + 1.1 * s, -0.7, r"une bande de largeur $\frac{2}{3} < 1$ contient\\au plus un entier : à partir du rang $N$,\\tous les $u_n$ valent $u_N$", "noteF", "north"))
    return tikz(l)


FIGURES["n2_entiers"] = _n2_entiers()


# --- n3 : (1 + 1/n)^n tend vers e
def _n3_e():
    R = Repere(0.26, 1.25, -0.5, 21.6, -0.1, 3.25)
    l = R.axes(r"$n$", "")
    l.append(R.hline(math.e, 0, 21, "limite"))
    l.append(R.hline(1, 0, 21, "otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt"))
    l += R.gy(math.e, r"$\mathrm{e}$", "otGreenDark", trait=False)
    l += R.gy(2, r"$2$")
    l += R.gy(1, r"$1$", "otOrange!80!black", trait=False)
    for n in range(1, 21):
        l.append(R.point(n, (1 + 1 / n) ** n, "otNavy", 1.8))
    for n in (5, 10, 15, 20):
        l += R.gx(n, rf"${n}$")
    l.append(lab(R.X(10.5), R.Y(1) + 0.08, r"la limite n’est pas $1$", "south", "otOrange!80!black"))
    l.append(note(R.X(10.5), R.Y(-0.1) - 0.45, r"$f_n = \left(1 + \frac{1}{n}\right)^n$ croît vers $\mathrm{e} \approx 2{,}718$", "noteF", "north"))
    return tikz(l)


FIGURES["n3_e"] = _n3_e()


# --- n4 : spirale des z_n
def _n4_spirale():
    a = complex(0.5, 0.5)
    zs = [0j]
    for _ in range(14):
        zs.append(a * zs[-1] + 1)
    R = Repere(3.1, 3.1, -0.12, 1.78, -0.12, 1.5)
    l = R.axes(r"$\mathrm{Re}$", r"$\mathrm{Im}$")
    l.append(rf"\draw[otNavy!55,line width=0.7pt] {' -- '.join(R.P(z.real, z.imag) for z in zs)};")
    for k, z in enumerate(zs):
        l.append(R.point(z.real, z.imag, "otNavy", 2.0 if k < 6 else 1.4))
    l.append(rf"\fill[otGreenDark] {R.P(1, 1)} circle (2.6pt);")
    l.append(lab(R.X(1.03), R.Y(1.03), r"$\Omega$", "south west", "otGreenDark"))
    l += R.gy(1, r"$1$")
    pos = {0: "north east", 1: "north", 2: "west", 3: "south west", 4: "south", 5: "east"}
    for k in range(6):
        z = zs[k]
        dx = {0: -0.09, 1: 0.0, 2: 0.08, 3: 0.05, 4: 0.0, 5: -0.08}[k]
        dy = {0: -0.1, 1: -0.12, 2: 0.0, 3: 0.05, 4: 0.1, 5: 0.0}[k]
        if k == 1:
            continue
        l.append(lab(R.X(z.real) + dx, R.Y(z.imag) + dy, rf"$z_{k}$", pos[k], "otNavy"))
    l.append(lab(R.X(1.0), R.Y(0) - 0.1, r"$z_1$", "north", "otNavy"))
    l.append(note(R.X(0.83), R.Y(-0.12) - 0.42, r"chaque pas : rotation de $\frac{\pi}{4}$ autour\\de $\Omega$, et distance à $\Omega$\\multipliée par $\frac{\sqrt{2}}{2}$", "noteF", "north"))
    return tikz(l), zs


FIGURES["n4_spirale"], N4_Z = _n4_spirale()


# --- n4 : moyenne des deux termes précédents
def _n4_moyenne():
    w = [0.0, 3.0]
    for _ in range(10):
        w.append((w[-1] + w[-2]) / 2)
    R = Repere(0.5, 1.05, -0.4, 11.8, -0.1, 3.4)
    l = R.axes(r"$n$", r"$w_n$")
    l.append(R.hline(2, 0, 11.4, "limite"))
    l += R.gy(2, r"$2$", "otGreenDark", trait=False)
    l += R.gy(3, r"$3$")
    l += R.gy(1, r"$1$")
    for n in (2, 4, 6, 8, 10):
        l += R.gx(n, rf"${n}$")
    l.append(rf"\draw[otNavy!55,line width=0.6pt] {' -- '.join(R.P(n, v) for n, v in enumerate(w))};")
    for n, v in enumerate(w):
        l.append(R.point(n, v, "otNavy", 2.0))
    l.append(note(R.X(5.7), R.Y(-0.1) - 0.45, r"$\alpha = 0$, $\beta = 3$ : les termes oscillent autour\\de la limite $\frac{\alpha + 2\beta}{3} = 2$", "noteF", "north"))
    return tikz(l), w


FIGURES["n4_moyenne"], N4_W = _n4_moyenne()


# --- n5 : les petits pas s_k = sqrt(4 + k) - 2
def _n5_pas():
    s = 3.25
    ox = 0.3
    m = 4
    a, b = 1.05, 1.3
    sk = [math.sqrt(m + k) - math.sqrt(m) for k in range(10)]
    l = [droite_reelle(ox - 0.2, ox + 1.68 * s)]
    l.append(rf"\draw[otGreen,line width=4pt,line cap=butt,opacity=0.35] ({_n(ox + a * s)},0) -- ({_n(ox + b * s)},0);")
    l.append(crochet(ox + a * s, 0, "]", "otNavy"))
    l.append(crochet(ox + b * s, 0, "[", "otNavy"))
    l.append(lab(ox + a * s, 0.17, r"$a$", "south", "otNavy"))
    l.append(lab(ox + b * s, 0.17, r"$b$", "south", "otNavy"))
    for k, x in enumerate(sk):
        if x > 1.62:
            break
        coul = "otGreenDark" if k == 6 else "otNavy"
        l.append(rf"\fill[{coul}] ({_n(ox + x * s)},0) circle ({2.6 if k == 6 else 2.0}pt);")
    for k in (0, 1, 2, 3):
        l.append(lab(ox + sk[k] * s, -0.13, rf"$s_{k}$", "north", "otNavy"))
    l.append(lab(ox + sk[6] * s, -0.13, r"$s_6$", "north", "otGreenDark"))
    l.append(note(ox + 0.82 * s, -0.75, r"$m = 4$ : les pas $s_{k+1} - s_k$ sont au plus\\$\sqrt{5} - 2 \approx 0{,}24 < b - a$ ; le premier\\terme qui dépasse $a$ tombe dans $]a\,;b[$", "noteF", "north"))
    return tikz(l), sk


FIGURES["n5_pas"], N5_S = _n5_pas()


# --- n6 : les fonctions f_n et la suite (x_n)
def _racine(n):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        c = (lo + hi) / 2
        if c ** n + c - 1 < 0:
            lo = c
        else:
            hi = c
    return lo


def _n6_courbes():
    R = Repere(4.9, 1.65, -0.08, 1.12, -1.1, 1.22)
    l = R.axes(r"$x$", r"$y$")
    styles = [(1, "otNavy"), (2, "otGreen"), (3, "otOrange"), (6, "otMuted")]
    for n, c in styles:
        l.append(R.courbe(lambda x, n=n: x ** n + x - 1, 0, 1, f"{c},line width=1.2pt"))
    l += R.gx(1, r"$1$", "c")
    l += R.gy(1, r"$1$")
    l += R.gy(-1, r"$-1$")
    l.append(R.vline(1, 0, 1, "guideF"))
    l += legende(R.X(-0.08) + 0.1, R.Y(-1.1) - 0.4, [("otNavy", r"$f_1$"), ("otGreen", r"$f_2$")], 0.42)
    l += legende(R.X(0.5), R.Y(-1.1) - 0.4, [("otOrange", r"$f_3$"), ("otMuted", r"$f_6$")], 0.42)
    return tikz(l)


FIGURES["n6_courbes"] = _n6_courbes()


def _n6_suite():
    R = Repere(0.25, 3.0, -0.6, 22.4, -0.04, 1.18)
    l = R.axes(r"$n$", "")
    l.append(R.hline(1, 0, 21.5, "limite"))
    l += R.gy(1, r"$1$", "otGreenDark", trait=False)
    l += R.gy(0.5, r"$0{,}5$")
    for n in (5, 10, 15, 20):
        l += R.gx(n, rf"${n}$")
    xs = {}
    for n in range(1, 22):
        x = _racine(n)
        xs[n] = x
        l.append(R.point(n, x, "otGreenDark", 1.8))
        l.append(R.point(n, x ** n, "otOrange", 1.8))
    l += legende(0.4, R.Y(-0.04) - 0.5, [("otGreenDark", r"$x_n$ : croissante, tend vers $1$"), ("otOrange", r"$x_n^n = 1 - x_n$ : tend vers $0$")])
    return tikz(l), xs


FIGURES["n6_suite"], N6_X = _n6_suite()


# --- n7 : f(x) = (x^2 + 2)/3
def _n7(corrige):
    R = Repere(2.0, 2.0, -0.12, 2.75, 0.0, 2.85)
    f = lambda x: (x * x + 2) / 3
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: x, 0, 2.7, "otMuted,line width=0.7pt"))
    l.append(R.courbe(f, 0, 2.55))
    l += R.gx(1, r"$1$", "c")
    l += R.gx(2, r"$2$", "c")
    l += R.gy(1, r"$1$")
    l += R.gy(2, r"$2$")
    l.append(lab(R.X(0.14), R.Y(0.92), r"$y = f(x)$", "south west", "otNavy"))
    l.append(lab(R.X(2.62), R.Y(2.5), r"$y = x$", "north west", "otMuted"))
    traj = {}
    if corrige:
        for u0, style, nb in ((0.1, "chemin", 14), (1.9, "chemin", 14), (2.12, "cheminO", 5)):
            u = [u0]
            for _ in range(nb):
                u.append(f(u[-1]))
            traj[u0] = u
            chem = [R.P(u[0], 0)]
            for k in range(nb):
                if u[k + 1] > 2.8:
                    chem.append(R.P(u[k], 2.8))
                    break
                chem.append(R.P(u[k], u[k + 1]))
                chem.append(R.P(u[k + 1], u[k + 1]))
            l.append(rf"\draw[{style}] {' -- '.join(chem)};")
        l.append(rf"\fill[otGreenDark] {R.P(1, 1)} circle (2.6pt);")
        l.append(rf"\draw[otOrange!85!black,fill=white,line width=1pt] {R.P(2, 2)} circle (2.6pt);")
        l.append(note(R.X(1.3), R.Y(-0.12) - 0.5, r"en vert : $u_0 = 0{,}1$ et $u_0 = 1{,}9$,\\limite $1$ ; en orange : $u_0 = 2{,}12$,\\la suite part vers $+\infty$", "noteF", "north"))
    return tikz(l), traj


FIGURES["n7_f"], _ = _n7(False)
FIGURES["n7_escaliers"], N7_TRAJ = _n7(True)


# --- n8 : la suite (cos n), puis b_n = cos(2n pi/3)
def _n8_cosn():
    R = Repere(0.088, 1.35, -1.5, 62.5, -1.25, 1.35, x0=0, y0=-1.25)
    l = R.axes(r"$n$", r"$\cos n$")
    l += R.gy(1, r"$1$")
    l += R.gy(0, r"$0$")
    l += R.gy(-1, r"$-1$")
    l.append(R.hline(0, 0, 61.5, "guideF"))
    for n in (0, 20, 40, 60):
        l += R.gx(n, rf"${n}$", "c")
    for n in range(0, 61):
        l.append(R.point(n, math.cos(n), "otNavy", 1.5))
    return tikz(l)


FIGURES["n8_cosn"] = _n8_cosn()


def _n8_b():
    R = Repere(0.37, 1.2, -0.4, 14.8, -0.85, 1.4)
    l = R.axes(r"$n$", r"$b_n$")
    l.append(R.hline(1, 0, 14.3, "limite"))
    l.append(R.hline(-0.5, 0, 14.3, "otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt"))
    l += R.gy(1, r"$1$", "otGreenDark", trait=False)
    l += R.gy(-0.5, r"$-\frac{1}{2}$", "otOrange!80!black", trait=False)
    for n in range(0, 15):
        v = math.cos(2 * n * math.pi / 3)
        l.append(R.point(n, v, "otGreenDark" if n % 3 == 0 else "otOrange", 2.1))
    for n in (3, 6, 9, 12):
        l += R.gx(n, rf"${n}$", "h")
    l += legende(0.4, R.Y(-0.85) - 0.42, [("otGreenDark", r"$b_{3p} = 1$"), ("otOrange", r"$b_{3p+1} = b_{3p+2} = -\frac{1}{2}$")])
    return tikz(l)


FIGURES["n8_b"] = _n8_b()


# --- n9 : point fixe d'une fonction croissante (Tarski)
def _n9(corrige):
    R = Repere(4.6, 4.6, -0.06, 1.12, -0.06, 1.12)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: x, 0, 1.0, "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt"))
    l.append(R.hline(0.25, 0, 0.5, "otNavy,line width=1.4pt"))
    l.append(R.hline(0.75, 0.5, 1.0, "otNavy,line width=1.4pt"))
    l.append(rf"\draw[otNavy,fill=white,line width=1pt] {R.P(0.5, 0.25)} circle (2.3pt);")
    l.append(rf"\fill[otNavy] {R.P(0.5, 0.75)} circle (2.3pt);")
    l.append(rf"\fill[otNavy] {R.P(1, 0.75)} circle (1.8pt);")
    l.append(R.vline(1, 0, 1, "guideF"))
    l.append(R.hline(1, 0, 1, "guideF"))
    for x, t in ((0.25, r"$\frac{1}{4}$"), (0.5, r"$\frac{1}{2}$"), (0.75, r"$\frac{3}{4}$"), (1, r"$1$")):
        l += R.gx(x, t, "c", "otGreenDark" if (corrige and x == 0.75) else "otMuted")
    for y, t in ((0.25, r"$\frac{1}{4}$"), (0.75, r"$\frac{3}{4}$"), (1, r"$1$")):
        l += R.gy(y, t)
    l.append(lab(R.X(0.62), R.Y(0.77), r"$y = f(x)$", "south", "otNavy"))
    l.append(lab(R.X(0.55), R.Y(0.6), r"$y = x$", "south east", "otMuted"))
    if corrige:
        l.append(rf"\draw[otGreen,line width=4pt,line cap=butt,opacity=0.75] {R.P(0, 0)} -- {R.P(0.25, 0)};")
        l.append(rf"\draw[otGreen,line width=4pt,line cap=butt,opacity=0.75] {R.P(0.5, 0)} -- {R.P(0.75, 0)};")
        l.append(rf"\fill[otGreenDark] {R.P(0.25, 0.25)} circle (2.4pt);")
        l.append(rf"\fill[otGreenDark] {R.P(0.75, 0.75)} circle (2.6pt);")
        l.append(R.vline(0.75, 0, 0.72, "guideV"))
        l.append(lab(R.X(0.77), R.Y(0.72), r"$M$", "north west", "otGreenDark"))
        l.append(note(R.X(0.5), R.Y(-0.06) - 0.55, r"en vert sur l’axe : $E = \left[0\,;\frac{1}{4}\right] \cup \left[\frac{1}{2}\,;\frac{3}{4}\right]$ ;\\$M = \sup E = \frac{3}{4}$ est un point fixe", "noteF", "north"))
    return tikz(l)


FIGURES["n9_tarski"] = _n9(False)
FIGURES["n9_tarski_corr"] = _n9(True)


# --- n10 : encadrement de e par a_n et b_n
def _n10():
    from fractions import Fraction
    R = Repere(0.75, 4.2, -0.3, 7.6, 1.9, 3.12, x0=0, y0=1.9)
    l = R.axes(r"$n$", "")
    e = math.e
    l.append(R.hline(e, 0, 7.3, "otNavy,line width=0.7pt,dash pattern=on 4pt off 2.5pt"))
    l += R.gy(e, r"$\mathrm{e}$", "otNavy", trait=False)
    l += R.gy(2, r"$2$")
    l += R.gy(2.5, r"$2{,}5$")
    l += R.gy(3, r"$3$")
    vals = {}
    for n in range(1, 8):
        a = sum(Fraction(1, math.factorial(k)) for k in range(n + 1))
        b = a + Fraction(1, n * math.factorial(n))
        vals[n] = (a, b)
        l.append(R.point(n, float(a), "otGreenDark", 2.1))
        l.append(R.point(n, float(b), "otOrange", 2.1))
        l += R.gx(n, rf"${n}$")
    l.append(lab(R.X(1) + 0.12, R.Y(2.0), r"$a_n$", "west", "otGreenDark"))
    l.append(lab(R.X(1) + 0.12, R.Y(3.0), r"$b_n$", "west", "otOrange!80!black"))
    l.append(note(R.X(3.9), R.Y(1.9) - 0.5, r"$a_n < \mathrm{e} < b_n$ : l’écart $\frac{1}{n \cdot n!}$ fond très vite", "noteF", "north"))
    return tikz(l), vals


FIGURES["n10_adjacentes"], N10_VALS = _n10()


# --- n11 : itérer le cosinus
def _n11(corrige):
    R = Repere(4.8, 4.8, -0.05, 1.18, -0.05, 1.14)
    l = R.axes(r"$x$", r"$y$")
    l.append(R.courbe(lambda x: x, 0, 1.1, "otMuted,line width=0.7pt"))
    l.append(R.courbe(math.cos, 0, 1.12))
    l += R.gy(1, r"$1$")
    l.append(lab(R.X(0.06), R.Y(0.9), r"$y = \cos x$", "north west", "otNavy"))
    l.append(lab(R.X(1.04), R.Y(1.06), r"$y = x$", "east", "otMuted"))
    u = [0.0]
    for _ in range(12):
        u.append(math.cos(u[-1]))
    if not corrige:
        l += R.gx(1, r"$1$", "c")
        l += R.gx(0.5, r"$0{,}5$", "c")
    else:
        chem = [R.P(u[0], 0)]
        for k in range(12):
            chem.append(R.P(u[k], u[k + 1]))
            chem.append(R.P(u[k + 1], u[k + 1]))
        l.append(rf"\draw[chemin] {' -- '.join(chem)};")
        for k in (1, 2, 3):
            l.append(R.vline(u[k], 0, min(u[k], u[k + 1]), "guideF"))
        for k in range(4):
            l.append(R.point(u[k], 0, "otGreenDark", 1.8))
            l.append(lab(R.X(u[k]), -0.12, rf"$u_{k}$", "north", "otGreenDark"))
        al = 0.7390851332151607
        l.append(rf"\fill[otNavy] {R.P(al, al)} circle (2.4pt);")
        l.append(R.vline(al, 0, al, "guideV"))
        l.append(rf"\fill[otNavy] {R.P(al, 0)} circle (1.8pt);")
        l.append(lab(R.X(al), -0.12, r"$\alpha$", "north", "otNavy"))
        l.append(note(R.X(0.58), -0.62, r"$u_0 = 0$ : les termes sautent\\de part et d’autre de $\alpha \approx 0{,}739$", "noteF", "north"))
    return tikz(l), u


FIGURES["n11_cos"], _ = _n11(False)
FIGURES["n11_escargot"], N11_U = _n11(True)


# --- n12 : z_n = (1 + 1/n) i^n
def _n12(corrige):
    R = Repere(1.4, 1.4, -1.85, 1.75, -1.6, 2.35)
    l = R.axes(r"$\mathrm{Re}$", r"$\mathrm{Im}$")
    l.append(rf"\draw[otMuted!70,line width=0.6pt,dash pattern=on 3pt off 2pt] {R.P(0, 0)} circle ({R.sx}cm);")
    pts = []
    for n in range(1, 41):
        z = (1 + 1 / n) * (1j ** n)
        pts.append(z)
        l.append(R.point(z.real, z.imag, "otNavy", 2.1 if n <= 8 else 1.4))
    # étiquettes des premiers termes, à côté des axes
    l.append(lab(R.X(0) + 0.1, R.Y(2.0), r"$z_1$", "west", "otNavy"))
    l.append(lab(R.X(-1.5), R.Y(0) + 0.1, r"$z_2$", "south", "otNavy"))
    l.append(lab(R.X(0) + 0.1, R.Y(-4 / 3), r"$z_3$", "west", "otNavy"))
    l.append(lab(R.X(1.25) + 0.05, R.Y(0) + 0.1, r"$z_4$", "south west", "otNavy"))
    if corrige:
        for z, t, anc, dx, dy in ((1, r"$1$", "north west", 0.05, -0.1), (1j, r"$\mathrm{i}$", "south east", -0.1, 0.08),
                                  (-1, r"$-1$", "north east", -0.05, -0.1), (-1j, r"$-\mathrm{i}$", "north east", -0.1, -0.08)):
            z = complex(z)
            l.append(rf"\draw[otGreenDark,fill=white,line width=1.1pt] {R.P(z.real, z.imag)} circle (3pt);")
            l.append(lab(R.X(z.real) + dx, R.Y(z.imag) + dy, t, anc, "otGreenDark"))
        l.append(note(R.X(0), R.Y(-1.6) - 0.45, r"en vert : les quatre valeurs d’adhérence", "noteV", "north"))
    else:
        l.append(note(R.X(0), R.Y(-1.6) - 0.45, r"en pointillés : le cercle\\de centre $0$ et de rayon $1$", "noteF", "north"))
    return tikz(l), pts


FIGURES["n12_points"], _ = _n12(False)
FIGURES["n12_points_corr"], N12_Z = _n12(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def suites_geom_complexes():
    import cmath, math
    s = [r"\begin{tikzpicture}[x=1.45cm,y=1.45cm,line cap=round]"]
    panneaux = [(0, 0.86 * cmath.exp(1j * math.pi / 5), 21, r"$|z| < 1$ : $z^n \longrightarrow 0$", "otGreenDark"),
                (3.3, cmath.exp(1j * 1.0), 13, r"$|z| = 1$, $z \neq 1$ : $z^n$ tourne,\\sans limite", "otOrange!85!black")]
    for ox, z, N, titre, c in panneaux:
        s.append(r"\draw[-{Stealth[length=1.8mm]},otMuted,line width=.5pt] (%.2f,0) -- (%.2f,0);" % (ox - 1.25, ox + 1.35))
        s.append(r"\draw[-{Stealth[length=1.8mm]},otMuted,line width=.5pt] (%.2f,-1.25) -- (%.2f,1.3);" % (ox, ox))
        s.append(r"\draw[otMuted,line width=.5pt,dash pattern=on 2.5pt off 2pt] (%.2f,0) circle (1);" % ox)
        pts = [z ** n for n in range(N)]
        if ox == 0:
            s.append(r"\draw[%s,line width=.6pt,opacity=.6] %s;" % (c, " -- ".join("(%.4f,%.4f)" % (ox + p.real, p.imag) for p in pts)))
        else:
            for n in (1, 2):
                q = pts[n] * 1.24
                s.append(r"\node[text=%s,font=\small] at (%.4f,%.4f) {$z^{%d}$};" % (c, ox + q.real, q.imag, n))
        for p in pts:
            s.append(r"\fill[%s] (%.4f,%.4f) circle (1.5pt);" % (c, ox + p.real, p.imag))
        s.append(r"\node[anchor=north west,text=otMuted,font=\small] at (%.2f,-.03) {$1$};" % (ox + 1.03))
        s.append(r"\node[anchor=north,text=%s,align=center] at (%.2f,-1.38) {%s};" % (c, ox, titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_suites_geom_complexes"] = suites_geom_complexes()
