# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les équations de droites : Seconde ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/equations-de-droites-seconde --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
repères sont orthonormés (même unité sur les deux axes), sauf celui des bougies
où les axes portent deux grandeurs différentes ; chaque droite est tracée à
partir de son équation, chaque point à ses coordonnées. Les bougies et les
pièces sont dessinées à l'échelle. ../verifier.py relit ces données et les
compare à la page.

Les étiquettes des repères (graduations comprises) sont posées par la classe
Repere : chaque trait tracé est mémorisé, et une étiquette n'est écrite qu'à
une place où elle ne touche ni un trait, ni un point, ni une autre étiquette
(sinon la génération s'arrête avec un message).

La page a 4 exercices : ex1_* (équation réduite, pente, appartenance, droite
parallèle à l'axe des ordonnées), ex2_* (vecteur directeur, équation
cartésienne, alignement, parallélisme), ex3_* (intersection et position de deux
droites) et
ex4_* (type bac : deux bougies qui se consument).
"""
import re
from fractions import Fraction as F

PETIT = r"\fontsize{9}{11}\selectfont"
TXT = r"\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{9}{10}\selectfont"
NAVY, VERT, ROUGE, ORANGE = "otNavy", "otGreenDark", "otRed", "otOrange!85!black"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_A, EX1_B = (-2, 3), (4, 0)
EX1_C, EX1_D = (10, -3), (-6, 4)                 # appartiennent-ils à (AB) ?
EX1_E, EX1_PENTE = (1, -2), 3                    # droite d : passe par E, pente 3
EX1_F, EX1_G = (3, -1), (3, 4)                   # droite (FG), parallèle à l'axe des ordonnées
EX2_H, EX2_K, EX2_L, EX2_P = (-1, -2), (1, 1), (5, 7), (0, 5)
EX2_DPRIME = (-6, 4, 17)                         # d' : −6x + 4y + 17 = 0
EX3_Q1 = ((2, -1, 0), (1, 3, 7))                 # d1 : y = 2x (2x − y = 0) ; d2 : x + 3y = 7
EX3_Q2 = ((3, 2, 4), (5, -3, 13))                # d3 : 3x + 2y = 4 ; d4 : 5x − 3y = 13
EX3_PARA = ((2, -4, 6), (-1, 2, 1))              # d5, d6 : strictement parallèles
EX3_CONF = ((1, 2, 2), (3, 6, 6))                # d7, d8 : confondues
EX3_PIECES, EX3_EUROS = 46, 71                   # pièces de 1 € et de 2 €, somme en euros
EX4_A = (24, F(3, 2))                            # bougie A : hauteur (cm), cm consumés chaque heure
EX4_B = (18, F(3, 4))                            # bougie B


def dec(x):
    """Écriture décimale française exacte d'un nombre (pour LaTeX)."""
    x = F(x)
    d = 0
    while (x * 10 ** d).denominator != 1 and d < 15:
        d += 1
    return f"{float(x):.{d}f}".replace(".", "{,}")


def r4(x):
    return f"{float(x):.4f}"


def droite(a, b, c):
    """y en fonction de x pour la droite ax + by = c (b non nul)."""
    return lambda x: (F(c) - a * F(x)) / b


def resoudre(s):
    """Solution unique du système ((a, b, c), (a', b', c')) : ax + by = c."""
    (a, b, c), (a2, b2, c2) = s
    det = a * b2 - a2 * b
    return F(c * b2 - c2 * b, det), F(a * c2 - a2 * c, det)


# ---------------------------------------------------------------------------
# Outils (repère qui pose ses étiquettes à des places libres)
# ---------------------------------------------------------------------------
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



def figure_tikz(t):
    return "\n".join([r"\begin{tikzpicture}[x=1cm,y=1cm]"] + t + [r"\end{tikzpicture}"])


def noeud(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({x:.3f},{y:.3f}) {{{texte}}};")


# ---------------------------------------------------------------------------
# Exercice 1 : équation réduite, pente, appartenance
# ---------------------------------------------------------------------------
M1 = F(EX1_B[1] - EX1_A[1], EX1_B[0] - EX1_A[0])         # pente de (AB)
P1 = EX1_A[1] - M1 * EX1_A[0]                           # ordonnée à l'origine


def ab(x):
    return M1 * F(x) + P1


P_D = EX1_E[1] - EX1_PENTE * EX1_E[0]


def dd(x):
    return EX1_PENTE * F(x) + P_D


def repere1(x0=-3.5, x1=5.5, y0=-3.5, y1=5.5, u=0.6, pas=1):
    """Repère orthonormé : u cm pour une unité sur les deux axes."""
    return Repere(x0, x1, y0, y1, [v for v in range(int(x0) - 1, int(x1) + 1) if v and x0 < v < x1 and v % pas == 0],
                  [v for v in range(int(y0) - 1, int(y1) + 1) if v and y0 < v < y1 and v % pas == 0], w=(x1 - x0) * u, h=(y1 - y0) * u)


def trace(r, f, style, xa=None, xb=None, marge=F(1, 10)):
    """Trace la droite y = f(x) (f affine) dans le cadre du repère, entre xa et xb si on les donne."""
    lo = F(str(r.x0)) if xa is None else F(xa)
    hi = F(str(r.x1)) if xb is None else F(xb)
    m = f(1) - f(0)
    if m != 0:
        u, v = sorted(((F(str(r.y0)) - f(0)) / m, (F(str(r.y1)) - f(0)) / m))
        if u > lo:
            lo = u + marge
        if v < hi:
            hi = v - marge
    r.seg(lo, f(lo), hi, f(hi), style)
    return lo, hi


def points(r, liste, coul=NAVY):
    for nom, (x, y) in liste:
        r.pnt(x, y, coul)
    for nom, (x, y) in liste:
        r.etiquette(x, y, rf"${nom}$", coul)


def ex1_enonce():
    r = repere1()
    points(r, [("A", EX1_A), ("B", EX1_B), ("E", EX1_E), ("F", EX1_F), ("G", EX1_G)])
    r.graduations()
    return figure(r)


def ex1_corrige(qn):
    if qn == 2:
        r = repere1(-7.5, 11.5, -4.5, 6.5, u=0.36, pas=2)
        trace(r, ab, "courbe")
        xd = EX1_D[0]
        r.seg(xd, EX1_D[1], xd, ab(xd), f"{ROUGE}, line width=0.9pt, dash pattern=on 2pt off 1.6pt")
        r.pnt(*EX1_A)
        r.pnt(*EX1_B)
        r.pnt(*EX1_C, VERT)
        r.pnt(xd, ab(xd), NAVY)
        r.pnt(*EX1_D, ROUGE, vide=True)
        r.etiquette(*EX1_A, r"$A$")
        r.etiquette(*EX1_B, r"$B$")
        r.etiquette(*EX1_C, rf"$C({EX1_C[0]}\,;{EX1_C[1]})$", VERT)
        r.etiquette(*EX1_D, rf"$D({EX1_D[0]}\,;{EX1_D[1]})$", ROUGE, ("south east", "east", "south", "south west"))
        r.etiquette(xd, ab(xd), rf"$({xd}\,;{dec(ab(xd))})$", NAVY, ("west", "south west", "north west"))
        r.etiquette(F(17, 2), ab(F(17, 2)), r"$(AB)$", NAVY, ("south west", "south"))
        r.legende([(rf"${dec(M1)} \times {EX1_C[0]} + {dec(P1)} = {dec(ab(EX1_C[0]))}$ : $C$ est sur $(AB)$", VERT),
                   (rf"${dec(M1)} \times ({xd}) + {dec(P1)} = {dec(ab(xd))} \neq {EX1_D[1]}$ : $D$ n’est pas sur $(AB)$", ROUGE)])
        r.graduations()
        return figure(r)
    if qn == 3:
        r = repere1(-2.5, 4.5, -6.5, 3.5)
        xa, xb = trace(r, dd, "courbe2")
        xe, ye = EX1_E
        r.seg(xe, ye, xe + 1, ye, f"{ORANGE}, line width=1pt")
        r.seg(xe + 1, ye, xe + 1, ye + EX1_PENTE, f"{ORANGE}, line width=1pt")
        r.pnt(xe, ye, NAVY)
        r.pnt(0, P_D, ROUGE)
        r.etiquette(xe, ye, r"$E$", NAVY, ("south east", "east", "north east"))
        r.etiquette(xe + F(1, 2), ye, r"$+1$", ORANGE, ("north",), d=0.12)
        r.etiquette(xe + 1, ye + F(EX1_PENTE, 2), rf"$+{EX1_PENTE}$", ORANGE, ("west",), d=0.12)
        r.etiquette(0, P_D, rf"$p = {P_D}$", ROUGE, ("west", "north west", "south west"))
        r.etiquette(xb, dd(xb), r"$d$", VERT, ("east", "south east", "north east", "west"))
        r.legende([(rf"${ye} = {EX1_PENTE} \times {xe} + p$, donc $p = {P_D}$", "otInk"),
                   (rf"$d$ : $y = {EX1_PENTE}x - {-P_D}$", VERT)])
        r.graduations(sauf_y=(P_D,))
        return figure(r)
    r = repere1()
    trace(r, ab, "courbe")
    (xa, ya), (xb, yb) = EX1_A, EX1_B
    if qn == 1:
        r.seg(xa, ya, xb, ya, f"{ORANGE}, line width=1pt")
        r.seg(xb, ya, xb, yb, f"{ORANGE}, line width=1pt")
        r.pnt(xa, ya)
        r.pnt(xb, yb)
        r.pnt(0, P1, ROUGE)
        r.etiquette(xa, ya, rf"$A({xa}\,;{ya})$", NAVY, ("north east", "north", "south west", "west"))
        r.etiquette(xb, yb, rf"$B({xb}\,;{yb})$", NAVY, ("north west", "south west", "north east", "south east"))
        r.etiquette((xa + xb) / 2, ya, rf"$+{xb - xa}$", ORANGE, ("south",), d=0.12)
        r.etiquette(xb, F(ya + yb, 2), rf"${yb - ya}$", ORANGE, ("west",), d=0.12)
        r.etiquette(0, P1, rf"$p = {dec(P1)}$", ROUGE, ("south west", "north east", "south east", "west"))
        r.legende([(rf"$m = \dfrac{{{yb} - {ya}}}{{{xb} - ({xa})}} = \dfrac{{{yb - ya}}}{{{xb - xa}}} = {dec(M1)}$", ORANGE),
                   (rf"$(AB)$ : $y = {dec(M1)}x + {dec(P1)}$", NAVY)], decale=10, pas=27)
        r.graduations(sauf_y=(P1,))
    else:
        xf = EX1_F[0]
        r.seg(xf, -3.5, xf, 5.5, "courbe2")
        r.pnt(*EX1_F, VERT)
        r.pnt(*EX1_G, VERT)
        r.pnt(xf, ab(xf), ROUGE)
        r.etiquette(*EX1_F, r"$F$", VERT, ("north east", "east", "south east"))
        r.etiquette(*EX1_G, r"$G$", VERT, ("north east", "east", "south east"))
        r.etiquette(xf, ab(xf), rf"$({xf}\,;{dec(ab(xf))})$", ROUGE, ("south east", "north east", "east"))
        r.etiquette(xf, F(-29, 10), rf"$x = {xf}$", VERT, ("east", "west"))
        r.etiquette(-2.9, ab(-2.9), r"$(AB)$", NAVY, ("north east", "north", "north west"))
        r.legende([(rf"$(FG)$ : $x = {xf}$ \quad $(AB)$ : $y = {dec(M1)}x + {dec(P1)}$", "otInk"),
                   (rf"$y = {dec(M1)} \times {xf} + {dec(P1)} = {dec(ab(xf))}$ : point commun $({xf}\,;{dec(ab(xf))})$", ROUGE)])
        r.graduations()
    return figure(r)


# ---------------------------------------------------------------------------
# Exercice 2 : vecteur directeur, équation cartésienne, alignement, parallélisme
# ---------------------------------------------------------------------------
U2 = (EX2_K[0] - EX2_H[0], EX2_K[1] - EX2_H[1])          # vecteur HK
A2, B2 = U2[1], -U2[0]                                   # (HK) : a x + b y + c = 0
C2 = -(A2 * EX2_H[0] + B2 * EX2_H[1])


def hk(x):
    return F(-A2 * F(x) - C2, B2)


def dprime(x):
    a, b, c = EX2_DPRIME
    return F(-a * F(x) - c, b)


C_DELTA = -(A2 * EX2_P[0] + B2 * EX2_P[1])


def delta(x):
    return F(-A2 * F(x) - C_DELTA, B2)


def repere2():
    return repere1(-2.5, 6.5, -3.5, 8.5, u=0.5)


def fleche(r, xa, ya, xb, yb, coul):
    r.seg(xa, ya, xb, yb, f"{coul}, line width=1.3pt, -{{Stealth[length=2.6mm]}}")


def ex2_enonce():
    r = repere2()
    points(r, [("H", EX2_H), ("K", EX2_K), ("P", EX2_P)])
    r.graduations()
    return figure(r)


def ex2_corrige(qn):
    r = repere2()
    (xh, yh), (xk, yk) = EX2_H, EX2_K
    trace(r, hk, "courbe")
    r.etiquette(F(55, 10), hk(F(55, 10)), r"$(HK)$", NAVY, ("west", "north west", "south east", "east"))
    eq = rf"$(HK)$ : ${A2}x - {-B2}y - {-C2} = 0$"
    if qn == 1:
        r.seg(xh, yh, xk, yh, f"{ORANGE}, line width=0.9pt, dash pattern=on 3pt off 2pt")
        r.seg(xk, yh, xk, yk, f"{ORANGE}, line width=0.9pt, dash pattern=on 3pt off 2pt")
        fleche(r, xh, yh, xk, yk, ROUGE)
        r.pnt(xh, yh)
        r.pnt(xk, yk)
        r.etiquette(xh, yh, rf"$H({xh}\,;{yh})$", NAVY, ("north east", "east", "south east"))
        r.etiquette(xk, yk, rf"$K({xk}\,;{yk})$", NAVY, ("north west", "west", "south east"))
        r.etiquette(xk - F(1, 2), yh, rf"${U2[0]}$", ORANGE, ("north",), d=0.12)
        r.etiquette(xk, yh + F(1, 2), rf"${U2[1]}$", ORANGE, ("west",), d=0.12)
        r.legende([(rf"$\overrightarrow{{HK}}({U2[0]}\,;{U2[1]})$ dirige $(HK)$", ROUGE), (eq, NAVY)])
    elif qn == 2:
        (xl, yl) = EX2_L
        r.seg(xh, yh, xh, yk, f"{ORANGE}, line width=0.9pt, dash pattern=on 3pt off 2pt")
        r.seg(xh, yk, xk, yk, f"{ORANGE}, line width=0.9pt, dash pattern=on 3pt off 2pt")
        r.seg(xh, yh, xl, yh, f"{VERT}, line width=0.9pt, dash pattern=on 3pt off 2pt")
        r.seg(xl, yh, xl, yl, f"{VERT}, line width=0.9pt, dash pattern=on 3pt off 2pt")
        for x, y in (EX2_H, EX2_K, EX2_L):
            r.pnt(x, y, VERT if (x, y) == EX2_L else NAVY)
        r.etiquette(xh, yh, r"$H$", NAVY, ("north east", "east", "south east"))
        r.etiquette(xk, yk, r"$K$", NAVY, ("south east", "east", "north west"))
        r.etiquette(xl, yl, rf"$L({xl}\,;{yl})$", VERT, ("north west", "west", "east"))
        r.etiquette(xh, yh + F(1, 2), rf"${U2[1]}$", ORANGE, ("east",), d=0.12)
        r.etiquette(xk - F(1, 2), yk, rf"${U2[0]}$", ORANGE, ("south",), d=0.12)
        r.etiquette(F(xh + xl, 2), yh, rf"${xl - xh}$", VERT, ("north",), d=0.12)
        r.etiquette(xl, F(yh + yl, 2), rf"${yl - yh}$", VERT, ("east",), d=0.12)
        r.legende([(rf"$\overrightarrow{{HK}}({U2[0]}\,;{U2[1]})$ \quad $\overrightarrow{{HL}}({xl - xh}\,;{yl - yh})$", "otInk"),
                   (rf"${U2[0]} \times {yl - yh} - {U2[1]} \times {xl - xh} = {U2[0] * (yl - yh) - U2[1] * (xl - xh)}$ : $H$, $K$, $L$ alignés", VERT)])
    elif qn == 3:
        a, b, c = EX2_DPRIME
        v = (-b, a)
        trace(r, dprime, "courbe2")
        fleche(r, xh, yh, xk, yk, ROUGE)
        xv = F(5)
        fleche(r, xv, dprime(xv), xv + v[0], dprime(xv) + v[1], ORANGE)
        r.pnt(xh, yh)
        r.etiquette(xh, yh, r"$H$", NAVY, ("north east", "east", "south east"))
        r.etiquette(F(1, 2) * (xh + xk), F(1, 2) * (yh + yk), r"$\vec{u}$", ROUGE, ("north west", "west", "south east"))
        r.etiquette(xv + F(v[0], 2), dprime(xv) + F(v[1], 2), r"$\vec{v}$", ORANGE, ("south east", "east", "north west"))
        r.etiquette(F(63, 10), dprime(F(63, 10)), r"$d'$", VERT, ("north west", "west", "south east"))
        r.legende([(rf"$\vec{{u}}({U2[0]}\,;{U2[1]})$, $\vec{{v}}({v[0]}\,;{v[1]})$ : ${U2[0]} \times ({v[1]}) - {U2[1]} \times ({v[0]}) = 0$", "otInk"),
                   (rf"$H$ : ${a} \times ({xh}) + {b} \times ({yh}) + {c} = {a * xh + b * yh + c} \neq 0$ : strictement parallèles", VERT)])
    else:
        xp, yp = EX2_P
        trace(r, delta, "courbe2")
        fleche(r, xh, yh, xk, yk, ROUGE)
        fleche(r, xp, yp, xp + U2[0], yp + U2[1], ROUGE)
        r.pnt(xp, yp, VERT)
        r.etiquette(xp, yp, rf"$P({xp}\,;{yp})$", VERT, ("north west", "west", "south east", "east"))
        r.etiquette(F(-2), delta(-2), r"$\Delta$", VERT, ("north west", "west", "south east"))
        r.legende([(rf"$\Delta$ : ${A2}x - {-B2}y + c = 0$ et ${A2} \times {xp} - {-B2} \times {yp} + c = 0$", "otInk"),
                   (rf"$c = {C_DELTA}$ : \ $\Delta$ : ${A2}x - {-B2}y + {C_DELTA} = 0$, soit $y = {dec(F(-A2, B2))}x + {dec(F(-C_DELTA, B2))}$", VERT)])
    r.graduations()
    return figure(r)


# ---------------------------------------------------------------------------
# Exercice 3 : intersection et position de deux droites
# ---------------------------------------------------------------------------
SOL_Q1 = resoudre(EX3_Q1)
SOL_Q2 = resoudre(EX3_Q2)
DEUX = EX3_EUROS - EX3_PIECES                     # pièces de 2 € : x + 2y = 71 et x + y = 46
UN = EX3_PIECES - DEUX


def piece(t, x, y, valeur, r=None):
    """Pièce de 1 € (couronne dorée, cœur argenté) ou de 2 € (couronne argentée, cœur doré) ; diamètres 23,25 et 25,75 mm."""
    r = r or (0.2325 if valeur == 1 else 0.2575)
    dore, argent = "otOrange!55", "otMuted!30"
    ext, cur = (dore, argent) if valeur == 1 else (argent, dore)
    t.append(rf"\filldraw[fill={ext}, draw=otInk!70, line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r:.4f});")
    t.append(rf"\filldraw[fill={cur}, draw=otInk!45, line width=0.35pt] ({x:.3f},{y:.3f}) circle ({r * 0.7:.4f});")


def ex3_enonce():
    t = []
    # tirelire : un coffre aux coins arrondis, une fente sur le dessus
    t.append(r"\filldraw[fill=otSky, draw=otNavy, line width=1pt, rounded corners=8pt] (0,0) rectangle (3.2,2.0);")
    t.append(r"\fill[otNavy] (1.2,1.93) rectangle (2.0,2.07);")
    piece(t, 1.25, 2.75, 1, 0.2325 * 1.6)
    piece(t, 2.05, 2.75, 2, 0.2575 * 1.6)
    noeud(t, 1.25, 3.3, r"1 €", "south", police=PETIT)
    noeud(t, 2.05, 3.33, r"2 €", "south", police=PETIT)
    noeud(t, 1.6, 1.0, r"tirelire", coul="otMuted", police=PETIT)
    noeud(t, 3.75, 1.45, rf"${EX3_PIECES}$ pièces de 1 € et de 2 €", "west", police=TXT)
    noeud(t, 3.75, 0.8, rf"${EX3_EUROS}$ € en tout", "west", police=TXT)
    return figure_tikz(t)


def repere3(x0=-1.5, x1=4.5, y0=-1.5, y1=4.5, u=0.7):
    return repere1(x0, x1, y0, y1, u)


def reduite(a, b, c):
    """Équation réduite « y = mx + p » de la droite ax + by = c, écrite en décimal."""
    m, p = F(-a, b), F(c, b)
    tm = "" if m == 1 else "-" if m == -1 else dec(m)
    return rf"$y = {tm}x {'+' if p >= 0 else '-'} {dec(abs(p))}$"


def cartesienne(a, b, c):
    tx = "" if a == 1 else "-" if a == -1 else str(a)
    ty = "" if abs(b) == 1 else str(abs(b))
    return rf"${tx}x {'+' if b > 0 else '-'} {ty}y = {c}$"


def ex3_corrige(qn):
    if qn == 1:
        r = repere1(-1.5, 4.5, -1.5, 4.5, u=0.7)
        (a, b, c), (a2, b2, c2) = EX3_Q1
        f1, f2 = droite(a, b, c), droite(a2, b2, c2)
        assert (F(-a, b), F(-a2, b2)) == (2, F(-1, 3)) and f1(0) == 0
        trace(r, f1, "courbe")
        trace(r, f2, "courbe2")
        x, y = SOL_Q1
        assert (x, y) == (1, 2) and x + 3 * 2 * x == 7 and y == 2 * x
        r.guides(x, y)
        r.pnt(x, y, ROUGE)
        r.etiquette(x, y, rf"$({dec(x)}\,;{dec(y)})$", ROUGE, ("west", "north west", "south east", "east"))
        r.etiquette(F(2), f1(2), r"$d_1$ : $y = 2x$", NAVY, ("west", "north west", "east"))
        r.etiquette(F(39, 10), f2(F(39, 10)), r"$d_2$ : $x + 3y = 7$", VERT, ("south", "north", "south west", "north west"))
        # la première ligne porte une fraction : les deux suivantes partent plus bas, à intervalle normal
        r.legende([(r"pentes $2 \neq -\dfrac{1}{3}$ : droites sécantes", "otInk")], decale=8)
        r.legende([(rf"$x + 3 \times 2x = 7$, donc $7x = 7$ : $x = {dec(x)}$ et $y = 2 \times {dec(x)} = {dec(y)}$", ROUGE),
                   (rf"contrôle : ${dec(x)} + 3 \times {dec(y)} = 7$", "otInk")], decale=36)
        r.graduations()
        return figure(r)
    if qn == 2:
        r = repere1(-1.5, 4.5, -4.5, 3.5, u=0.85)
        (a, b, c), (a2, b2, c2) = EX3_Q2
        f1, f2 = droite(a, b, c), droite(a2, b2, c2)
        m3, p3, m4, p4 = F(-a, b), F(c, b), F(-a2, b2), F(c2, b2)
        assert (m3, p3, m4, p4) == (F(-3, 2), 2, F(5, 3), F(-13, 3))
        assert (6 * m3, 6 * p3, 6 * m4, 6 * p4) == (-9, 12, 10, -26)
        trace(r, f1, "courbe")
        trace(r, f2, "courbe2")
        x, y = SOL_Q2
        assert (x, y) == (2, -1) and -9 * x - 10 * x == -26 - 12 and -19 * x == -38 and m3 * x + p3 == y
        r.guides(x, y)
        r.pnt(x, y, ROUGE)
        r.etiquette(x, y, rf"$({dec(x)}\,;{dec(y)})$", ROUGE, ("north west", "west", "south east", "east"))
        r.etiquette(F(-1, 2), f1(F(-1, 2)), r"$d_3$", NAVY, ("south west", "north east", "west"))
        r.etiquette(F(7, 2), f2(F(7, 2)), r"$d_4$", VERT, ("north west", "south east", "west"))
        r.legende([(r"$d_3$ : $y = -1{,}5x + 2$ \quad $d_4$ : $y = \dfrac{5}{3}x - \dfrac{13}{3}$", "otInk"),
                   (r"$-1{,}5x + 2 = \dfrac{5}{3}x - \dfrac{13}{3}$, soit $-9x + 12 = 10x - 26$", "otInk"),
                   (rf"$-19x = -38$, donc $x = {dec(x)}$ et $y = -1{{,}}5 \times {dec(x)} + 2 = {dec(y)}$", ROUGE)], decale=8, pas=27)
        r.graduations()
        return figure(r)
    if qn == 3:
        hauts = []
        for s_, noms, verdict, coul in ((EX3_PARA, ("d_5", "d_6"), r"même pente, $-1{,}5 \neq 0{,}5$ : strictement parallèles", ROUGE),
                                        (EX3_CONF, ("d_7", "d_8"), "même équation réduite : droites confondues", VERT)):
            r = repere1(-2.5, 5.5, -3.5, 2.5, u=0.7)
            (a, b, c), (a2, b2, c2) = s_
            f1, f2 = droite(a, b, c), droite(a2, b2, c2)
            assert f1(1) - f1(0) == f2(1) - f2(0)
            if s_ == EX3_PARA:
                assert (f1(0), f2(0)) == (F(-3, 2), F(1, 2))
                trace(r, f1, "courbe")
                trace(r, f2, "courbe2")
                r.etiquette(F(-19, 10), f1(F(-19, 10)), rf"${noms[0]}$", NAVY, ("north west", "north", "south east"))
                r.etiquette(F(-19, 10), f2(F(-19, 10)), rf"${noms[1]}$", VERT, ("north west", "north", "south east"))
            else:
                assert f1(0) == f2(0) == 1
                trace(r, f1, "otNavy, line width=3.2pt, opacity=0.3")
                trace(r, f2, f"{VERT}, line width=1.2pt, dash pattern=on 4pt off 3pt")
                r.etiquette(F(-19, 10), f1(F(-19, 10)), rf"${noms[0]} = {noms[1]}$", VERT, ("north east", "south west", "north", "south"))
            r.legende([(rf"${noms[0]}$ : {cartesienne(a, b, c)}, soit {reduite(a, b, c)}", "otInk"),
                       (rf"${noms[1]}$ : {cartesienne(a2, b2, c2)}, soit {reduite(a2, b2, c2)}", "otInk"),
                       (verdict, coul)])
            r.graduations()
            hauts.append(r)
        return figure(*hauts, ecart=2.7)
    if qn == 4:
        r = Repere(-4, 52, -4, 52, range(10, 51, 10), range(10, 51, 10), w=6.0, h=6.0)
        g1 = lambda x: EX3_PIECES - F(x)                 # x + y = 46
        g2 = lambda x: (EX3_EUROS - F(x)) / 2            # x + 2y = 71
        assert g1(UN) == g2(UN) == DEUX
        r.seg(0, g1(0), EX3_PIECES, 0, "courbe")
        r.seg(0, g2(0), 51, g2(51), "courbe2")
        r.guides(UN, DEUX)
        r.pnt(UN, DEUX, ROUGE)
        r.etiquette(UN, DEUX, rf"$({UN}\,;{DEUX})$", ROUGE, ("south west", "west", "north east", "south"))
        r.etiquette(F(38), g1(38), rf"$x + y = {EX3_PIECES}$", NAVY, ("north east", "south west", "north"))
        r.etiquette(F(8), g2(8), rf"$x + 2y = {EX3_EUROS}$", VERT, ("south west", "north east", "south"))
        r.legende([(rf"$x + y = {EX3_PIECES}$, soit $y = -x + {EX3_PIECES}$", NAVY),
                   (rf"$x + 2y = {EX3_EUROS}$, soit $y = -0{{,}}5x + {dec(F(EX3_EUROS, 2))}$", VERT),
                   (rf"$-x + {EX3_PIECES} = -0{{,}}5x + {dec(F(EX3_EUROS, 2))}$, donc ${dec(EX3_PIECES - F(EX3_EUROS, 2))} = 0{{,}}5x$", "otInk"),
                   (rf"$x = {UN}$ et $y = -{UN} + {EX3_PIECES} = {DEUX}$", ROUGE)])
        r.graduations()
        return figure(r)
    t = []
    for k in range(UN):
        piece(t, 0.35 + 0.55 * (k % 7), -0.55 * (k // 7), 1)
    for k in range(DEUX):
        piece(t, 4.55 + 0.6 * (k % 5), -0.6 * (k // 5), 2)
    noeud(t, 0.1, 0.45, rf"${UN}$ pièces de 1 €", "south west", NAVY, TXT)
    noeud(t, 4.3, 0.45, rf"${DEUX}$ pièces de 2 €", "south west", NAVY, TXT)
    noeud(t, 0.1, -3.05, rf"${UN} + {DEUX} = {EX3_PIECES}$ pièces", "west", "otInk", TXT)
    noeud(t, 0.1, -3.65, rf"${UN} \times 1 + {DEUX} \times 2 = {UN} + {2 * DEUX} = {EX3_EUROS}$ €", "west", VERT, TXT)
    return figure_tikz(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, deux bougies
# ---------------------------------------------------------------------------
(HA, VA), (HB, VB) = EX4_A, EX4_B
DUREE_A, DUREE_B = HA / VA, HB / VB
T_EGAL = (HA - HB) / (VA - VB)
H_EGAL = HA - VA * T_EGAL
T_DOUBLE = (2 * HA - HB) / (2 * VA - VB)


def ha(t):
    return HA - VA * F(t)


def hb(t):
    return HB - VB * F(t)


KB = 0.13                                          # cm du dessin pour 1 cm de bougie


def bougie(t, x, haut, reste, nom, coul, cote=True):
    """Bougie de hauteur initiale haut (cm), dont il reste reste cm ; la partie brûlée en pointillés."""
    w = 0.62
    h = float(reste) * KB
    t.append(rf"\filldraw[fill={coul}!18, draw={coul}, line width=0.9pt] ({x:.3f},0) rectangle ({x + w:.3f},{h:.3f});")
    if reste < haut:
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({x:.3f},{h:.3f}) -- ({x:.3f},{float(haut) * KB:.3f}) -- ({x + w:.3f},{float(haut) * KB:.3f}) -- ({x + w:.3f},{h:.3f});")
    xc = x + w / 2
    t.append(rf"\draw[otInk, line width=0.9pt] ({xc:.3f},{h:.3f}) -- ({xc:.3f},{h + 0.1:.3f});")
    y0 = h + 0.07
    t.append(rf"\fill[otOrange] ({xc:.3f},{y0:.3f}) .. controls ({xc + 0.17:.3f},{y0 + 0.1:.3f}) and ({xc + 0.07:.3f},{y0 + 0.28:.3f}) .. ({xc:.3f},{y0 + 0.42:.3f}) .. controls ({xc - 0.07:.3f},{y0 + 0.28:.3f}) and ({xc - 0.17:.3f},{y0 + 0.1:.3f}) .. ({xc:.3f},{y0:.3f}) -- cycle;")
    t.append(rf"\fill[yellow!70!otOrange] ({xc:.3f},{y0 + 0.03:.3f}) .. controls ({xc + 0.08:.3f},{y0 + 0.08:.3f}) and ({xc + 0.03:.3f},{y0 + 0.17:.3f}) .. ({xc:.3f},{y0 + 0.24:.3f}) .. controls ({xc - 0.03:.3f},{y0 + 0.17:.3f}) and ({xc - 0.08:.3f},{y0 + 0.08:.3f}) .. ({xc:.3f},{y0 + 0.03:.3f}) -- cycle;")
    noeud(t, xc, -0.12, nom, "north", "otInk", TXT)
    if cote:
        t.append(rf"\draw[cote] ({x - 0.22:.3f},0) -- ({x - 0.22:.3f},{h:.3f});")
        noeud(t, x - 0.3, h / 2, rf"${dec(reste)}$ cm", "east", "otInk", PETIT)


def ex4_enonce():
    t = []
    t.append(r"\draw[otInk, line width=1pt] (0.2,0) -- (7.2,0);")
    bougie(t, 1.6, HA, HA, "bougie A", NAVY)
    bougie(t, 5.4, HB, HB, "bougie B", "otGreen")
    noeud(t, 1.91, -0.6, rf"$-{dec(VA)}$ cm chaque heure", "north", NAVY, PETIT)
    noeud(t, 5.71, -0.6, rf"$-{dec(VB)}$ cm chaque heure", "north", VERT, PETIT)
    return figure_tikz(t)


def ex4_corrige(qn):
    if qn == 1:
        t = []
        k = 0.3
        t.append(r"\draw[otInk, line width=0.8pt, -{Stealth[length=2mm]}] (0,0) -- (7.75,0);")
        for g in range(0, 25, 4):
            t.append(rf"\draw[otInk, line width=0.6pt] ({g * k:.3f},0) -- ({g * k:.3f},-0.08);")
            noeud(t, g * k, -0.12, f"${g}$", "north", "otMuted", PETIT)
        noeud(t, 7.75, 0.08, r"temps (h)", "south east", "otMuted", PETIT)
        for y, d, nom, coul in ((1.35, DUREE_A, "bougie A", NAVY), (0.55, DUREE_B, "bougie B", VERT)):
            t.append(rf"\filldraw[fill={coul}!25, draw={coul}, line width=0.8pt] (0,{y:.2f}) rectangle ({float(d) * k:.3f},{y + 0.42:.2f});")
            noeud(t, float(d) * k / 2, y + 0.21, nom, coul="otInk", police=PETIT)
            noeud(t, float(d) * k + 0.1, y + 0.21, rf"${dec(d)}$ h", "west", coul, PETIT)
        noeud(t, 0.0, -0.75, rf"bougie A : ${HA} \div {dec(VA)} = {dec(DUREE_A)}$ h", "north west", NAVY, TXT)
        noeud(t, 0.0, -1.35, rf"bougie B : ${HB} \div {dec(VB)} = {dec(DUREE_B)}$ h", "north west", VERT, TXT)
        return figure_tikz(t)
    if qn in (2, 3):
        r = Repere(-1.5, 26.5, -1.5, 26.5, range(4, 25, 4), range(4, 21, 4), w=6.2, h=6.4)
        r.seg(0, HA, DUREE_A, 0, "courbe")
        r.seg(0, HB, DUREE_B, 0, "courbe2")
        r.pnt(0, HA)
        r.pnt(0, HB, VERT)
        r.etiquette(0, HA, rf"${HA}$", NAVY, ("east",), d=0.15)
        r.etiquette(0, HB, rf"${HB}$", VERT, ("east",), d=0.15)
        if qn == 3:
            r.guides(T_EGAL, H_EGAL)
            r.pnt(T_EGAL, H_EGAL, ROUGE)
            r.etiquette(T_EGAL, H_EGAL, rf"$({dec(T_EGAL)}\,;{dec(H_EGAL)})$", ROUGE, ("south west", "north east", "south", "west"))
        r.etiquette(F(5), ha(5), r"$d_A$", NAVY, ("south west", "west", "north east"))
        r.etiquette(F(19), hb(19), r"$d_B$", VERT, ("south west", "north east", "south"))
        if qn == 2:
            r.legende([(rf"$d_A$ : $y = -{dec(VA)}x + {HA}$ \quad $d_B$ : $y = -{dec(VB)}x + {HB}$", "otInk"),
                       (rf"pentes $-{dec(VA)} \neq -{dec(VB)}$ : droites sécantes", ROUGE)])
        else:
            r.legende([(rf"$-{dec(VA)}x + {HA} = -{dec(VB)}x + {HB}$, donc ${dec(VA - VB)}x = {HA - HB}$", "otInk"),
                       (rf"$x = {HA - HB} \div {dec(VA - VB)} = {dec(T_EGAL)}$ et $y = -{dec(VA)} \times {dec(T_EGAL)} + {HA} = {dec(H_EGAL)}$", ROUGE)])
        r.graduations()
        return figure(r)
    t = []
    t.append(r"\draw[otInk, line width=1pt] (0.2,0) -- (7.2,0);")
    bougie(t, 1.6, HA, ha(T_DOUBLE), "bougie A", NAVY)
    bougie(t, 5.4, HB, hb(T_DOUBLE), "bougie B", "otGreen")
    noeud(t, 0.2, float(HA) * KB + 0.35, rf"au bout de $\dfrac{{{T_DOUBLE.numerator}}}{{{T_DOUBLE.denominator}}}$ h, soit 13 h 20 min :", "south west", "otInk", TXT)
    noeud(t, 0.2, -0.85, rf"${dec(hb(T_DOUBLE))} = 2 \times {dec(ha(T_DOUBLE))}$ : la bougie B est deux fois plus haute", "north west", VERT, TXT)
    return figure_tikz(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Équations de droites};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Équation réduite et pente", "Équation cartésienne", "Intersection de deux droites", "Type bac : deux bougies"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    t.append(r"\draw[otMuted, line width=0.8pt, -{Stealth[length=1.6mm]}] (6.2,0.75) -- (8.6,0.75);")
    t.append(r"\draw[otMuted, line width=0.8pt, -{Stealth[length=1.6mm]}] (6.4,0.55) -- (6.4,3.4);")
    t.append(r"\draw[otNavy, line width=1.3pt] (6.55,3.1) -- (8.45,0.95);")
    t.append(r"\draw[otGreen, line width=1.3pt] (6.55,1.2) -- (8.45,2.9);")
    (xa, ya, xb, yb), (xc, yc, xd, yd) = (6.55, 3.1, 8.45, 0.95), (6.55, 1.2, 8.45, 2.9)
    k = ((xc - xa) * (yd - yc) - (yc - ya) * (xd - xc)) / ((xb - xa) * (yd - yc) - (yb - ya) * (xd - xc))
    t.append(rf"\fill[otRed] ({xa + k * (xb - xa):.3f},{ya + k * (yb - ya):.3f}) circle (0.09);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "points-a-b-e-f-g-dans-un-repere": ex1_enonce(),
    "pente-de-ab-moins-0-5-et-ordonnee-a-l-origine-2": ex1_corrige(1),
    "point-c-sur-la-droite-ab-point-d-en-dehors": ex1_corrige(2),
    "droite-de-pente-3-passant-par-e-y-egal-3x-moins-5": ex1_corrige(3),
    "droite-x-egal-3-et-intersection-avec-ab": ex1_corrige(4),
    "points-h-k-et-p-dans-un-repere": ex2_enonce(),
    "vecteur-directeur-hk-et-equation-cartesienne": ex2_corrige(1),
    "points-h-k-l-alignes-determinant-nul": ex2_corrige(2),
    "droite-d-prime-parallele-a-hk": ex2_corrige(3),
    "parallele-a-hk-passant-par-p": ex2_corrige(4),
    "tirelire-46-pieces-de-1-et-2-euros": ex3_enonce(),
    "intersection-de-d1-et-d2-au-point-1-2": ex3_corrige(1),
    "intersection-de-d3-et-d4-au-point-2-moins-1": ex3_corrige(2),
    "droites-paralleles-et-droites-confondues": ex3_corrige(3),
    "intersection-des-droites-de-la-tirelire-en-21-25": ex3_corrige(4),
    "21-pieces-de-1-euro-et-25-pieces-de-2-euros": ex3_corrige(5),
    "deux-bougies-de-24-cm-et-18-cm": ex4_enonce(),
    "duree-des-bougies-16-h-et-24-h": ex4_corrige(1),
    "droites-da-et-db-des-hauteurs-des-bougies": ex4_corrige(2),
    "meme-hauteur-12-cm-au-bout-de-8-h": ex4_corrige(3),
    "bougie-b-deux-fois-plus-haute-que-la-bougie-a": ex4_corrige(4),
    "carte-exercices-equations-de-droites-seconde": carte(),
}
