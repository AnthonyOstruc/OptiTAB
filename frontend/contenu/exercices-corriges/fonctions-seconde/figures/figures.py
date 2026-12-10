# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les fonctions : Seconde ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fonctions-seconde --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Chaque
courbe est tracée point par point à partir de sa fonction Python ; les points,
les droites et les intervalles marqués sont ceux du corrigé. ../verifier.py
compare ces fonctions et ces données à celles de la page.

Les étiquettes des repères (graduations comprises) sont posées par la classe
Repere : chaque trait tracé est mémorisé, et une étiquette n'est écrite qu'à
une place où elle ne touche ni un trait, ni un point, ni une autre étiquette
(sinon la génération s'arrête avec un message).

La page a 4 exercices : ex1_* (image, antécédent, point sur la courbe), ex2_*
(fonction carré, résolution graphique), ex3_* (variations et extremums d'une
fonction donnée par sa courbe) et ex4_* (type bac : l'aire d'un enclos).
"""
import re
from fractions import Fraction as F

PETIT = r"\fontsize{9}{11}\selectfont"
TXT = r"\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{9}{10}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_IMAGES = (0, -2, F(7, 2))          # images calculées à la question 1
EX1_POINTS = ((4, -5), (6, 5))         # A sur la courbe, B hors de la courbe
EX1_NIVEAUX = (0, -9, -12)             # antécédents cherchés à la question 4
EX2_NIVEAUX = (4, -1, 1)               # x² = 4, x² = −1, x² ⩾ 1 (et x² < 4)
EX3_DOMAINE = (0, 4)
EX3_COMPARE = ((F(3, 2), F(5, 2)), (F(16, 5), F(19, 5)))
EX3_NIVEAUX = (3, 5, 6)
EX4_GRILLAGE = 40
EX4_X_ENONCE = 7                       # proportions de l'enclos dessiné dans l'énoncé
EX4_X = (5, 12)                        # deux enclos dessinés à la question 1
EX4_SEUIL = 150


def f1(x):
    return (x - 2) ** 2 - 9


def carre(x):
    return x ** 2


def d2(x):
    return x + 2


def k3(x):
    return x ** 3 - 6 * x ** 2 + 9 * x + 1


def A4(x):
    return x * (EX4_GRILLAGE - 2 * x)


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
def r4(x):
    return f"{float(x):.4f}"


def dec(x):
    """Écriture décimale française exacte d'un nombre (pour LaTeX)."""
    x = F(x)
    d = 0
    while (x * 10 ** d).denominator != 1 and d < 15:
        d += 1
    return f"{float(x):.{d}f}".replace(".", "{,}")


def largeur(texte, pt=10):
    """Largeur approchée (en cm) d'un texte LaTeX d'une ligne."""
    s = re.sub(r"\\(left|right)\b", "", texte)
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
    for a, b in ((r"\,", " "), (r"\;", " "), (r"\!", ""), (r"\quad", "   "), (r"\ ", " "), ("{,}", ",")):
        s = s.replace(a, b)
    s = re.sub(r"\\(mathcal|mathbb|text|mathrm)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"\\[a-zA-Z]+", "X", s)
    s = re.sub(r"[{}$^_]", "", s)
    return len(s) * 0.155 * pt / 10 + 0.12


def hauteur(texte, pt=10):
    return (0.62 if "frac" in texte else 0.38) * pt / 10


class Repere:
    """Un repère pgfplots qui mémorise ses traits pour poser les étiquettes à des places libres."""

    def __init__(self, x0, x1, y0, y1, xt, yt, w, h, autres=""):
        self.x0, self.x1, self.y0, self.y1, self.w, self.h = x0, x1, y0, y1, w, h
        self.xt, self.yt = list(xt), list(yt)
        xs = ",".join(str(v) for v in xt)
        ys = ",".join(str(v) for v in yt)
        self.tete = (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
                     rf"  xtick={{{xs}}}, ytick={{{ys}}}, xticklabels={{}}, yticklabels={{}}{autres}]")
        self.traits, self.noeuds, self.obst, self.boites = [], [], [], []
        if y0 < 0 < y1:
            self._ligne([(x0, 0), (x1, 0)])
        if x0 < 0 < x1:
            self._ligne([(0, y0), (0, y1)])
        # les deux titres d'axes, x au bout de l'axe des abscisses et y au-dessus de l'axe des ordonnées
        X, Y = self.cm(x1, 0)
        self.boites.append((X, Y - 0.2, X + 0.35, Y + 0.2))
        X, Y = self.cm(0, y1)
        self.boites.append((X - 0.18, Y, X + 0.18, Y + 0.42))

    # -- coordonnées et obstacles -----------------------------------------
    def cm(self, x, y):
        return ((float(x) - self.x0) / (self.x1 - self.x0) * self.w, (float(y) - self.y0) / (self.y1 - self.y0) * self.h)

    def _ligne(self, pts):
        c = [self.cm(x, y) for x, y in pts]
        for (xa, ya), (xb, yb) in zip(c, c[1:]):
            n = max(1, int(((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5 / 0.02))
            self.obst += [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n) for i in range(n + 1)]

    def _point(self, x, y, r=0.075):
        X, Y = self.cm(x, y)
        self.boites.append((X - r, Y - r, X + r, Y + r))

    # -- tracés ---------------------------------------------------------------
    def courbe(self, fn, a, b, style="courbe", n=360):
        pts = [(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]
        self.traits.append(rf"  \addplot[{style}] coordinates {{{' '.join(f'({x:.4f},{y:.4f})' for x, y in pts)}}};")
        self._ligne(pts)

    def seg(self, xa, ya, xb, yb, style):
        self.traits.append(rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(ya)}) -- (axis cs:{r4(xb)},{r4(yb)});")
        self._ligne([(xa, ya), (xb, yb)])

    def horiz(self, y, style, xa=None, xb=None):
        self.seg(self.x0 if xa is None else xa, y, self.x1 if xb is None else xb, y, style)

    def guides(self, x, y):
        self.traits.append(rf"  \guides{{{r4(x)}}}{{{r4(y)}}}")
        self._ligne([(x, 0), (x, y), (0, y)])

    def guidev(self, x, y):
        self.traits.append(rf"  \guidev{{{r4(x)}}}{{{r4(y)}}}")
        self._ligne([(x, 0), (x, y)])

    def pnt(self, x, y, coul="otNavy", vide=False):
        self.traits.append(rf"  \{'pntv' if vide else 'pnt'}[{coul}]{{{r4(x)}}}{{{r4(y)}}}")
        self._point(x, y)

    def sol(self, a, b, bornes):
        """Intervalle solution sur l'axe des abscisses ; bornes = {abscisse: True (fermée) / False (ouverte)}."""
        self.traits.append(rf"  \sol{{{r4(a)}}}{{{r4(b)}}}")
        X, Y = self.cm(a, 0)
        X2, _ = self.cm(b, 0)
        self.boites.append((X, Y - 0.06, X2, Y + 0.06))
        for x, ferme in bornes.items():
            self.traits.append(rf"  \{'borneF' if ferme else 'borneO'}{{{r4(x)}}}")
            self._point(x, 0, 0.1)

    def entre(self, fn, gn, a, b, coul="otGreen", opac=0.22, n=120):
        """Zone entre les courbes de fn (en haut) et de gn (en bas), pour x de a à b."""
        xs = [a + (b - a) * i / n for i in range(n + 1)]
        haut = " -- ".join(f"(axis cs:{x:.4f},{fn(x):.4f})" for x in xs)
        bas = " -- ".join(f"(axis cs:{x:.4f},{gn(x):.4f})" for x in reversed(xs))
        self.traits.append(rf"  \fill[{coul}, fill opacity={opac}] {haut} -- {bas} -- cycle;")

    def fleche_le_long(self, fn, a, b, cote, coul, ecart=0.3):
        """Flèche parallèle à la corde de la courbe entre a et b, décalée de ecart cm (cote = +1 à gauche du sens de parcours)."""
        (Xa, Ya), (Xb, Yb) = self.cm(a, fn(a)), self.cm(b, fn(b))
        L = ((Xb - Xa) ** 2 + (Yb - Ya) ** 2) ** 0.5
        nx, ny = -(Yb - Ya) / L * ecart * cote, (Xb - Xa) / L * ecart * cote

        def retour(X, Y):
            return self.x0 + X / self.w * (self.x1 - self.x0), self.y0 + Y / self.h * (self.y1 - self.y0)

        (xa, ya), (xb, yb) = retour(Xa + nx, Ya + ny), retour(Xb + nx, Yb + ny)
        self.seg(xa, ya, xb, yb, f"{coul}, line width=1.1pt, -{{Stealth[length=2.4mm]}}")

    # -- étiquettes -----------------------------------------------------------
    ORDRE = ("north west", "south west", "north east", "south east", "west", "east", "north", "south")

    def _boite(self, X, Y, ancre, L, H, d, s=0.0):
        """Boîte (en cm) d'une étiquette ; s la décale encore verticalement (en s'éloignant du point)."""
        dx = {"west": d, "east": -d}.get(ancre.split()[-1], 0) if ancre not in ("north", "south") else 0
        dy = {"north": -d, "south": d}.get(ancre.split()[0], 0) if ancre not in ("west", "east") else 0
        dy += -s if ancre.startswith("north") else s   # pour west / east, s est signé
        X, Y = X + dx, Y + dy
        if ancre in ("north", "south"):
            xa, xb = X - L / 2, X + L / 2
        else:
            xa, xb = (X, X + L) if ancre.endswith("west") else (X - L, X)
        if ancre in ("west", "east"):
            ya, yb = Y - H / 2, Y + H / 2
        else:
            ya, yb = (Y - H, Y) if ancre.startswith("north") else (Y, Y + H)
        return (xa, ya, xb, yb), (dx, dy)

    def _gene(self, b, marge=0.07):
        """None si la boîte b (en cm) est libre, sinon ce qui la gêne."""
        xa, ya, xb, yb = b
        if ya < -0.22 or xa < -1.4 or xb > self.w + 2.4 or yb > self.h + 0.6:
            return "hors du cadre"
        for X, Y in self.obst:
            if xa - marge < X < xb + marge and ya - marge < Y < yb + marge:
                return f"trait en ({X:.2f} ; {Y:.2f}) cm"
        for (ua, va, ub, vb) in self.boites:
            if xa < ub + 0.03 and ua < xb + 0.03 and ya < vb + 0.03 and va < yb + 0.03:
                return f"étiquette ou point ({ua:.2f} ; {va:.2f}) cm"
        return None

    def _libre(self, b, marge=0.07):
        return self._gene(b, marge) is None

    def _sur_la_grille(self, b):
        """Vrai si une ligne horizontale de la grille traverse le corps du texte : le bord des
        lettres s'y confondrait avec elle (le contrôle des figures le signale)."""
        _, ya, _, yb = b
        return any(ya + 0.05 < self.cm(0, v)[1] < yb - 0.05 for v in self.yt)

    def etiquette(self, x, y, texte, coul="otNavy", ancres=ORDRE, d=0.17, pt=10, obligatoire=True, loin=True):
        X, Y = self.cm(x, y)
        L, H = largeur(texte, pt), hauteur(texte, pt)
        # décalages verticaux supplémentaires : en s'éloignant du point (vers le haut ou le bas pour west/east)
        pas = [0.05 * i for i in range(9)] if loin else [0.0]
        essais = [(dd, ancre, s) for dd in ((d, d + 0.12, d + 0.27) if loin else (d,)) for ancre in ancres
                  for s in (sorted({t * sg for t in pas for sg in (1, -1)}, key=abs) if ancre in ("west", "east") else pas)]
        for dd, ancre, s in essais:
            b, (dx, dy) = self._boite(X, Y, ancre, L, H, dd, s)
            # une graduation est collée à son axe (marge réduite) ; une étiquette garde ses distances
            if self._libre(b, 0.07 if loin else 0.025) and not (loin and self._sur_la_grille(b)):
                self.boites.append(b)
                fonte = GRAD if pt == 9 else TXT
                self.noeuds.append(rf"  \node[anchor={ancre}, text={coul}, fill=white, inner sep=1.2pt, font={fonte}, xshift={dx:.3f}cm, yshift={dy:.3f}cm] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};")
                return ancre
        if obligatoire:
            raisons = "\n".join(f"  {ancre} à {dd:.2f} cm : {self._gene(self._boite(X, Y, ancre, L, H, dd)[0])}" for dd, ancre, s in essais if s == 0)
            raise ValueError(f"aucune place libre pour l'étiquette {texte!r} en ({x} ; {y}), point à ({X:.2f} ; {Y:.2f}) cm\n{raisons}")
        return None

    def graduations(self, sauf_x=(), sauf_y=()):
        for v in self.xt:
            if v not in sauf_x:
                self.etiquette(v, 0, rf"${v}$", "otMuted", ("north", "south"), d=0.13, pt=9, obligatoire=False, loin=False)
        # comme dans le style otWeb : le nombre au-dessus de la ligne de la grille, pas sur elle
        for v in self.yt:
            if v not in sauf_y:
                self.etiquette(0, v, rf"${v}$", "otMuted", ("south east", "south west"), d=0.05, pt=9, obligatoire=False, loin=False)

    def legende(self, lignes, decale=8, pas=17):
        self.noeuds += [rf"  \node[anchor=north, text={coul}, inner sep=1pt, font={TXT}, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
                        for k, (texte, coul) in enumerate(lignes)]

    def lignes(self, nom=None, sous=None, ecart=1.8):
        tete = self.tete
        if nom:
            tete = tete.replace("[otWeb,", f"[otWeb, name={nom},", 1)
        if sous:
            tete = tete.replace("[otWeb,", rf"[otWeb, at={{({sous}.south west)}}, anchor=north west, yshift=-{ecart}cm,", 1)
        return [tete] + self.traits + self.noeuds + [r"\end{axis}"]


def figure(*reperes, ecart=1.8):
    t = [r"\begin{tikzpicture}"]
    for i, r in enumerate(reperes):
        t += r.lignes(nom=f"p{i}", sous=f"p{i - 1}" if i else None, ecart=ecart)
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def chaine(lignes, notes):
    """Calcul en cadres empilés reliés par des flèches ; notes[i] est écrite à droite de la flèche i."""
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boite = r"draw=otNavy, line width=0.8pt, rounded corners=4pt, fill=otSky, inner sep=5pt, anchor=west"
    for i, texte in enumerate(lignes):
        y = -1.25 * i
        couleur = ", fill=otGreen!12, draw=otGreenDark" if i == len(lignes) - 1 else ""
        t.append(rf"\node[{boite}{couleur}, font={TXT}] (L{i}) at (0,{y:.2f}) {{{texte}}};")
        if i:
            t.append(rf"\draw[otNavy, line width=1pt, -{{Stealth[length=2.2mm]}}] (0.6,{y + 1.25 - 0.34:.2f}) -- (0.6,{y + 0.34:.2f});")
            t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0.95,{y + 0.625:.3f}) {{{notes[i - 1]}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 1 : f(x) = (x − 2)² − 9
# ---------------------------------------------------------------------------
def ex1_enonce():
    return chaine([r"nombre choisi : $x$", r"$x - 2$", r"$(x - 2)^2$", r"$(x - 2)^2 - 9$, \ c’est $f(x)$"],
                  [r"soustraire $2$", r"élever au carré", r"soustraire $9$"])


def repere1():
    r = Repere(-3.4, 7.4, -13.2, 9.4, range(-3, 8), [v for v in range(-12, 9, 2) if v], w=6.4, h=6.4)
    a = 2 - 18 ** 0.5
    r.courbe(f1, a, 4 - a)
    return r


def ex1_corrige(qn):
    r = repere1()
    if qn == 1:
        pts = ((0, -5, r"$(0\,;-5)$"), (-2, 7, r"$(-2\,;7)$"), (F(7, 2), F(-27, 4), r"$\left(\frac{7}{2}\,;-6{,}75\right)$"))
        for x0, y0, _ in pts:
            r.guides(x0, y0)
        for x0, y0, _ in pts:
            r.pnt(x0, y0, "otRed")
        for x0, y0, t in pts:
            r.etiquette(x0, y0, t, "otRed")
        r.legende([(r"$f(0) = -5$, \ $f(-2) = 7$, \ $f\!\left(\frac{7}{2}\right) = -6{,}75$", "otRed")])
    elif qn == 3:
        (xa, ya), (xb, yb) = EX1_POINTS
        r.guides(xa, ya)
        r.guidev(xb, f1(xb))
        r.pnt(xa, ya, "otRed")
        r.pnt(xb, f1(xb), "otNavy")
        r.pnt(xb, yb, "otOrange!85!black", vide=True)
        r.etiquette(xa, ya, rf"$A({xa}\,;{ya})$", "otRed")
        r.etiquette(xb, yb, rf"$B({xb}\,;{yb})$", "otOrange!85!black", ("east", "north east", "west", "north west", "south east"))
        r.etiquette(xb, f1(xb), rf"$({xb}\,;{f1(xb)})$", "otNavy", ("east", "south east", "north east", "west"))
        r.legende([(rf"$f({xa}) = {f1(xa)}$ : $A$ est sur la courbe", "otRed"),
                   (rf"$f({xb}) = {f1(xb)} \neq {yb}$ : $B$ n’est pas sur la courbe", "otOrange!85!black")])
    else:
        r.horiz(-9, "otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt")
        r.horiz(-12, "asymptote")
        for x0 in (-1, 5):
            r.pnt(x0, 0, "otRed")
        r.pnt(2, -9, "otGreenDark")
        r.etiquette(-1, 0, r"$-1$", "otRed", ("north east", "south west", "south east", "north west"))
        r.etiquette(5, 0, r"$5$", "otRed", ("north west", "south east", "south west", "north east"))
        r.etiquette(2, -9, r"$2$", "otGreenDark", ("south", "north"))
        r.etiquette(7.4, -9, r"$y = -9$", "otGreenDark", ("south west", "west"), d=0.06)
        r.etiquette(7.4, -12, r"$y = -12$", "otRed", ("south west", "west"), d=0.06)
        r.legende([(r"$0$ a deux antécédents, $-1$ et $5$ ; \ $-9$ en a un seul, $2$", "otInk"),
                   (r"$-12$ n’en a aucun : la courbe ne descend pas sous $y = -9$", "otRed")])
        r.graduations(sauf_x=(-1, 5))
        return figure(r)
    r.graduations()
    return figure(r)


def ex1_developper():
    return chaine([r"$f(x) = (x - 2)^2 - 9$", r"$f(x) = x^2 - 4x + 4 - 9$", r"$f(x) = x^2 - 4x - 5$"],
                  [r"$(a - b)^2 = a^2 - 2ab + b^2$, \ avec $a = x$ et $b = 2$", r"$4 - 9 = -5$"])


# ---------------------------------------------------------------------------
# Exercice 2 : la fonction carré et la droite y = x + 2
# ---------------------------------------------------------------------------
def repere2(h=5.6, y0=-1.9, y1=9.6, yt=range(1, 10)):
    return Repere(-3.3, 3.3, y0, y1, range(-3, 4), yt, w=5.6, h=h)


def droite_d(r):
    r.seg(-3.2, d2(-3.2), 3.3, d2(3.3), "courbe2")


def ex2_enonce():
    r = repere2()
    r.courbe(carre, -3, 3)
    droite_d(r)
    r.etiquette(-2.6, carre(-2.6), r"$\mathcal{P}$", "otNavy", ("east", "north east", "south east"))
    r.etiquette(2.9, d2(2.9), r"$d$", "otGreenDark", ("north west", "south east", "west", "north"))
    r.legende([(r"$\mathcal{P}$ : $y = x^2$ \quad $d$ : $y = x + 2$", "otInk")])
    r.graduations()
    return figure(r)


def ex2_corrige(qn):
    if qn == 2:
        haut = repere2(h=3.4, y0=-0.9, y1=6.4, yt=range(1, 7))
        haut.courbe(carre, -2.5, -2, "pale")
        haut.courbe(carre, 2, 2.5, "pale")
        haut.courbe(carre, -2, 2)
        haut.horiz(4, "asymptote")
        haut.sol(-2, 2, {-2: False, 2: False})
        haut.etiquette(3.3, 4, r"$y = 4$", "otRed", ("west",), d=0.06)
        haut.legende([(r"$x^2 < 4$ pour $x \in \left]-2\,;2\right[$", "otGreenDark")])
        haut.graduations(sauf_y=(4,))
        bas = repere2(h=3.4, y0=-0.9, y1=6.4, yt=range(1, 7))
        bas.courbe(carre, -1, 1, "pale")
        bas.courbe(carre, -2.5, -1)
        bas.courbe(carre, 1, 2.5)
        bas.horiz(1, "asymptote")
        bas.sol(-3.3, -1, {-1: True})
        bas.sol(1, 3.3, {1: True})
        bas.etiquette(3.3, 1, r"$y = 1$", "otRed", ("west",), d=0.06)
        bas.legende([(r"$x^2 \geqslant 1$ pour $x \in \left]-\infty\,;-1\right] \cup \left[1\,;+\infty\right[$", "otGreenDark")])
        bas.graduations(sauf_y=(1,))
        return figure(haut, bas, ecart=1.6)
    r = repere2()
    if qn == 1:
        r.courbe(carre, -3, 3)
        r.horiz(4, "otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt")
        r.horiz(-1, "asymptote")
        for x0 in (-2, 2):
            r.guidev(x0, 4)
        for x0 in (-2, 2):
            r.pnt(x0, 4, "otRed")
        r.etiquette(3.3, 4, r"$y = 4$", "otGreenDark", ("west",), d=0.06)
        r.etiquette(3.3, -1, r"$y = -1$", "otRed", ("west",), d=0.06)
        r.legende([(r"$x^2 = 4$ : deux solutions, $-2$ et $2$", "otGreenDark"),
                   (r"$x^2 = -1$ : aucune solution, un carré est positif", "otRed")])
        r.graduations(sauf_y=(4,))
    elif qn == 3:
        r.courbe(carre, -3, 3)
        droite_d(r)
        for x0 in (-1, 2):
            r.guides(x0, x0 ** 2)
        for x0 in (-1, 2):
            r.pnt(x0, x0 ** 2, "otRed")
        r.legende([(r"$x^2 = x + 2 \iff (x + 1)(x - 2) = 0$", "otInk"),
                   (r"points communs : $(-1\,;1)$ et $(2\,;4)$", "otRed")])
        r.graduations()
    else:
        r.entre(d2, carre, -1, 2)
        r.courbe(carre, -3, 3)
        droite_d(r)
        for x0 in (-1, 2):
            r.guidev(x0, x0 ** 2)
        r.sol(-1, 2, {-1: True, 2: True})
        r.legende([(r"$\mathcal{P}$ est sous $d$ pour $x \in [-1\,;2]$", "otGreenDark")])
        r.graduations(sauf_y=(1,))   # le 1 tomberait dans la zone colorée
    return figure(r)


# ---------------------------------------------------------------------------
# Exercice 3 : k(x) = x³ − 6x² + 9x + 1 sur [0 ; 4]
# ---------------------------------------------------------------------------
def repere3():
    return Repere(-0.45, 4.9, -0.6, 6.9, range(1, 5), range(1, 7), w=6.0, h=4.8)


def ex3_enonce():
    r = repere3()
    r.courbe(k3, 0, 4)
    r.pnt(0, 1)
    r.pnt(4, 5)
    r.etiquette(2.3, k3(2.3), r"$\mathcal{C}_k$", "otNavy", ("south west", "west"))
    r.legende([(r"courbe de $k$ sur $[0\,;4]$", "otMuted")])
    r.graduations()
    return figure(r)


def ex3_corrige(qn):
    r = repere3()
    if qn == 1:
        r.courbe(k3, 0, 1, "courbe2")
        r.courbe(k3, 1, 3, "otOrange, line width=1.35pt")
        r.courbe(k3, 3, 4, "courbe2")
        r.fleche_le_long(k3, 0.15, 0.85, -1, "otGreenDark")
        r.fleche_le_long(k3, 1.35, 2.65, 1, "otOrange!85!black")
        r.fleche_le_long(k3, 3.2, 3.85, -1, "otGreenDark")
        r.legende([(r"croissante sur $[0\,;1]$ et sur $[3\,;4]$", "otGreenDark"),
                   (r"décroissante sur $[1\,;3]$", "otOrange!85!black")])
    elif qn == 2:
        r.courbe(k3, 0, 4)
        r.horiz(5, "guide", 0, 4.45)
        r.horiz(1, "guide", 0, 4.45)
        for x0 in (1, 4):
            r.guidev(x0, 5)
        r.guidev(3, 1)
        for x0 in (1, 4):
            r.pnt(x0, 5, "otRed")
        for x0 in (0, 3):
            r.pnt(x0, 1, "otGreenDark")
        r.etiquette(4.45, 5, r"max $5$", "otRed", ("west",), d=0.06)
        r.etiquette(4.45, 1, r"min $1$", "otGreenDark", ("west",), d=0.06)
        r.legende([(r"maximum $5$, atteint en $1$ et en $4$", "otRed"),
                   (r"minimum $1$, atteint en $0$ et en $3$", "otGreenDark")])
        r.graduations(sauf_y=(1, 5))
        return figure(r)
    elif qn == 3:
        r.courbe(k3, 0, 4)
        (a, b), (u, v) = EX3_COMPARE
        for x0, coul in ((a, "otOrange!85!black"), (b, "otOrange!85!black"), (u, "otGreenDark"), (v, "otGreenDark")):
            r.pnt(x0, k3(x0), coul)
        r.etiquette(a, k3(a), rf"$k({dec(a)})$", "otOrange!85!black", ("north east", "east", "south west", "north west"))
        r.etiquette(b, k3(b), rf"$k({dec(b)})$", "otOrange!85!black", ("north east", "south west", "east", "north west"))
        r.etiquette(u, k3(u), rf"$k({dec(u)})$", "otGreenDark", ("north west", "west", "south east"))
        r.etiquette(v, k3(v), rf"$k({dec(v)})$", "otGreenDark", ("north west", "west", "south east"))
        r.legende([(r"sur $[1\,;3]$, $k$ décroît : $k(1{,}5) > k(2{,}5)$", "otOrange!85!black"),
                   (r"sur $[3\,;4]$, $k$ croît : $k(3{,}2) < k(3{,}8)$", "otGreenDark")])
    else:
        r.courbe(k3, 0, 4)
        r.horiz(3, "otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt", -0.1, 4.45)
        r.horiz(5, "otNavy!70, line width=0.9pt, dash pattern=on 4pt off 2.5pt", -0.1, 4.45)
        r.horiz(6, "asymptote", -0.1, 4.45)
        for x0 in (2 - 3 ** 0.5, 2, 2 + 3 ** 0.5):
            r.pnt(x0, 3, "otGreenDark")
        for x0 in (1, 4):
            r.pnt(x0, 5, "otNavy")
        r.etiquette(4.45, 3, r"$y = 3$", "otGreenDark", ("west",), d=0.06)
        r.etiquette(4.45, 5, r"$y = 5$", "otNavy", ("west",), d=0.06)
        r.etiquette(4.45, 6, r"$y = 6$", "otRed", ("west",), d=0.06)
        r.legende([(r"$k(x) = 3$ : trois solutions ; \ $k(x) = 5$ : deux", "otInk"),
                   (r"$k(x) = 6$ : aucune, car $6$ dépasse le maximum $5$", "otRed")])
        r.graduations(sauf_y=(3, 5, 6))
        return figure(r)
    r.graduations()
    return figure(r)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, l'enclos contre un mur
# ---------------------------------------------------------------------------
def enclos(t, x0, y0, prof, larg, echelle, texte=None):
    """Enclos de profondeur prof et de largeur larg (en m), le mur en haut ; coin haut gauche en (x0 ; y0)."""
    w, h = larg * echelle, prof * echelle
    t.append(rf"\fill[otMuted!35] ({x0 - 0.25:.3f},{y0:.3f}) rectangle ({x0 + w + 0.25:.3f},{y0 + 0.18:.3f});")
    t.append(rf"\draw[otMuted, line width=0.8pt] ({x0 - 0.25:.3f},{y0:.3f}) -- ({x0 + w + 0.25:.3f},{y0:.3f});")
    t.append(rf"\fill[otGreen!12] ({x0:.3f},{y0:.3f}) rectangle ({x0 + w:.3f},{y0 - h:.3f});")
    t.append(rf"\draw[otGreenDark, line width=1.4pt] ({x0:.3f},{y0:.3f}) -- ({x0:.3f},{y0 - h:.3f}) -- ({x0 + w:.3f},{y0 - h:.3f}) -- ({x0 + w:.3f},{y0:.3f});")
    if texte:
        t.append(rf"\node[text=otGreenDark, font={PETIT}] at ({x0 + w / 2:.3f},{y0 - h / 2:.3f}) {{{texte}}};")
    return w, h


def ex4_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    x_ = EX4_X_ENONCE
    w, h = enclos(t, 0.5, 2.6, x_, EX4_GRILLAGE - 2 * x_, 0.2)
    t.append(rf"\node[anchor=south, text=otMuted, font={PETIT}] at ({0.5 + w / 2:.3f},2.8) {{mur}};")
    t.append(rf"\draw[cote] (0.1,2.6) -- (0.1,{2.6 - h:.3f}) node[midway, coteTexte, anchor=east] {{$x$}};")
    t.append(rf"\draw[cote] ({0.9 + w:.3f},2.6) -- ({0.9 + w:.3f},{2.6 - h:.3f}) node[midway, coteTexte, anchor=west] {{$x$}};")
    # le côté parallèle au mur est noté ℓ : son expression 40 − 2x est la réponse de la question 1
    t.append(rf"\draw[cote] (0.5,{2.6 - h - 0.35:.3f}) -- ({0.5 + w:.3f},{2.6 - h - 0.35:.3f}) node[midway, coteTexte, anchor=north] {{$\ell$}};")
    t.append(rf"\node[anchor=north, text=otInk, font={TXT}, align=center] at ({0.5 + w / 2:.3f},{2.6 - h - 1.05:.3f}) "
             r"{$40$ m de grillage sur trois côtés ;\\ le mur ferme le quatrième côté (longueurs en mètres)};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_deux_enclos():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    ech = 0.12
    hmax = max(EX4_X) * ech
    for x_, x0 in zip(EX4_X, (0.3, 5.0)):
        larg = EX4_GRILLAGE - 2 * x_
        w, h = enclos(t, x0, 2.4, x_, larg, ech, texte=rf"${A4(x_)}$ m$^2$")
        t.append(rf"\node[anchor=north, text=otNavy, font={PETIT}] at ({x0 + w / 2:.3f},{2.4 - hmax - 0.15:.3f}) {{$x = {x_}$ : ${x_}$ m sur ${larg}$ m}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def repere4():
    r = Repere(-1.2, 22, -18, 245, (5, 10, 15, 20), (50, 100, 150, 200), w=6.4, h=4.8)
    r.courbe(A4, 0, 20)
    return r


def ex4_developper():
    return chaine([r"$200 - 2(x - 10)^2$", r"$200 - 2\left(x^2 - 20x + 100\right)$", r"$200 - 2x^2 + 40x - 200$",
                   r"$40x - 2x^2 = x(40 - 2x)$"],
                  [r"$(x - 10)^2 = x^2 - 20x + 100$", r"on distribue $-2$", r"$200 - 200 = 0$"])


def ex4_corrige(qn):
    r = repere4()
    if qn == 3:
        r.horiz(200, "asymptote", 0, 21)
        r.guides(10, 200)
        r.pnt(10, 200, "otRed")
        r.etiquette(10, 200, r"$(10\,;200)$", "otRed", ("south west", "south east", "south"), d=0.14)
        r.legende([(r"$A(x) = 200 - 2(x - 10)^2 \leqslant 200$", "otInk"),
                   (r"maximum $200$ m$^2$ pour $x = 10$", "otRed")])
    else:
        r.horiz(EX4_SEUIL, "seuil", 0, 21)
        for x0 in (5, 15):
            r.guidev(x0, EX4_SEUIL)
        r.sol(5, 15, {5: True, 15: True})
        for x0 in (5, 15):
            r.pnt(x0, EX4_SEUIL, "otRed")
        r.etiquette(21, EX4_SEUIL, r"$y = 150$", "otOrange!85!black", ("west",), d=0.06)
        r.legende([(r"$A(x) \geqslant 150$ pour $x \in [5\,;15]$", "otGreenDark")])
    r.graduations()
    return figure(r)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Fonctions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Image et antécédent", "Résolution graphique", "Variations et extremums", "Sujet type bac"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    pts = " -- ".join(f"({6.3 + 0.55 * (x + 1.9):.3f},{0.75 + 0.62 * x * x:.3f})" for x in [i / 20 - 1.9 for i in range(77)])
    t.append(rf"\draw[otNavy, line width=1.3pt] {pts};")
    t.append(r"\draw[otGreen, line width=1.3pt] (6.3,1.05) -- (8.4,3.35);")
    t.append(r"\draw[otMuted, line width=0.8pt] (6.15,0.75) -- (8.6,0.75);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "programme-de-calcul-de-la-fonction-x-moins-2-au-carre-moins-9": ex1_enonce(),
    "images-de-0-de-moins-2-et-de-7-demis-sur-la-parabole": ex1_corrige(1),
    "developper-x-moins-2-au-carre-moins-9": ex1_developper(),
    "point-a-sur-la-courbe-point-b-hors-de-la-courbe": ex1_corrige(3),
    "antecedents-de-0-de-moins-9-et-de-moins-12": ex1_corrige(4),
    "parabole-y-egal-x-carre-et-droite-y-egal-x-plus-2": ex2_enonce(),
    "equations-x-carre-egal-4-et-x-carre-egal-moins-1": ex2_corrige(1),
    "inequations-x-carre-inferieur-a-4-et-x-carre-superieur-a-1": ex2_corrige(2),
    "intersections-de-la-parabole-et-de-la-droite-en-moins-1-et-2": ex2_corrige(3),
    "parabole-sous-la-droite-pour-x-entre-moins-1-et-2": ex2_corrige(4),
    "courbe-de-la-fonction-k-sur-0-4": ex3_enonce(),
    "variations-de-k-croissante-decroissante-croissante": ex3_corrige(1),
    "maximum-5-et-minimum-1-de-k-sur-0-4": ex3_corrige(2),
    "comparer-deux-images-avec-le-sens-de-variation": ex3_corrige(3),
    "nombre-de-solutions-de-k-x-egal-3-5-et-6": ex3_corrige(4),
    "enclos-rectangulaire-contre-un-mur-40-m-de-grillage": ex4_enonce(),
    "enclos-pour-x-egal-5-et-x-egal-12": ex4_deux_enclos(),
    "forme-200-moins-2-fois-x-moins-10-au-carre": ex4_developper(),
    "aire-maximale-200-m2-pour-x-egal-10": ex4_corrige(3),
    "aire-superieure-a-150-pour-x-entre-5-et-15": ex4_corrige(4),
    "carte-exercices-fonctions-seconde": carte(),
}
