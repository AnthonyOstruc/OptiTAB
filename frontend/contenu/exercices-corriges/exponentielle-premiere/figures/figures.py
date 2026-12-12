# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur la fonction exponentielle : Première ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/exponentielle-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Tous les nombres écrits sur les schémas sont calculés ici à partir des données
ci-dessous ; les courbes sont tracées point par point, les barres sont à
l'échelle. Les classes Schema et Repere gardent la trace de ce qu'elles
dessinent : ../verifier.py relit ces données, refait les calculs avec sympy
et compare à la page.

La page a 4 exercices : ex1_* (calculs, équations et inéquations), ex2_*
(dérivée, variations et tangente de f(x) = (5 − 2x)e^x), ex3_* (la lumière
sous l'eau, E(x) = 100e^(−0,15x)) et ex4_* (type bac : la recharge d'une
batterie, f(t) = 100 − 80e^(−0,05t)).
"""
import math
import re
from fractions import Fraction as F

PETIT = r"\fontsize{9}{11}\selectfont"
TXT = r"\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{9}{10}\selectfont"
SANS = r"\otRegular\fontsize{9.5}{12}\selectfont"
NAVY, VERT, ROUGE, ORANGE, GRIS = "otNavy", "otGreenDark", "otRed", "otOrange!85!black", "otMuted"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_A = ((2, 7), (3, -5))           # A = e^(2x + 7) × e^(3x − 5) : exposants a·x + b
EX1_B = ((3, 0), 2, (4, 5))         # B = (e^(3x))^2 / e^(4x + 5)
EX1_EQ = ((4, -7), (1, 8))          # e^(4x − 7) = e^(x + 8)
EX1_INEQ = ((1, -4), 12)            # e^(x² − 4x) ≤ e^12 : x² + (−4)x ≤ 12
EX2 = (5, -2)                       # f(x) = (5 − 2x) e^x
EX3 = (100, F(-3, 20), 5, 30)       # E(x) = 100 e^(−0,15x) sur [0 ; 30], seuil de 5 %
EX4 = (100, 80, F(-1, 20), 90, 90, 20)   # f(t) = 100 − 80 e^(−0,05t) sur [0 ; 90], seuil 90 %, pas de 20 min


def nb(v):
    """Nombre en LaTeX : entier, décimal exact (virgule) ou fraction."""
    v = F(v)
    if v.denominator == 1:
        n = abs(v.numerator)
        s = f"{n:,}".replace(",", r"\,") if n >= 1000 else str(n)
        return ("-" if v < 0 else "") + s
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        k = 0
        while (v * 10 ** k).denominator != 1:
            k += 1
        return f"{float(v):.{k}f}".replace(".", "{,}")
    return ("-" if v < 0 else "") + rf"\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def arr(v, d):
    """Valeur approchée à d décimales, en LaTeX."""
    s = f"{v:.{d}f}".replace(".", "{,}")
    ent, _, dec = s.partition("{,}")
    n = int(ent.lstrip("-"))
    if n >= 1000:
        ent = ("-" if ent.startswith("-") else "") + f"{n:,}".replace(",", r"\,")
    return ent + ("{,}" + dec if dec else "")


def f3(v):
    return f"{float(v):.3f}"


def r4(x):
    return f"{float(x):.4f}"


# ---------------------------------------------------------------------------
# Un schéma qui garde la trace de ce qu'il dessine
# ---------------------------------------------------------------------------
TOUS = {}   # nom de figure → Schema (relu par verifier.py)


class Schema:
    def __init__(self):
        self.t, self.textes = [], []
        self.mesures = {}      # données à l'échelle, propres à chaque figure

    def noeud(self, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
        self.t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f3(x)},{f3(y)}) {{{texte}}};")
        self.textes.append(texte)

    def trait(self, pts, style):
        self.t.append(rf"\draw[{style}] " + " -- ".join(f"({f3(a)},{f3(b)})" for a, b in pts) + ";")

    def fleche(self, a, b, coul="otMuted", ep=0.9):
        self.trait([a, b], f"{coul}, line width={ep}pt, -{{Stealth[length=2.2mm]}}")

    def boite(self, x0, y0, x1, y1, fond="otSky", trait="otNavy"):
        self.t.append(rf"\draw[{trait}, line width=0.9pt, fill={fond}, rounded corners=4pt] ({f3(x0)},{f3(y0)}) rectangle ({f3(x1)},{f3(y1)});")

    def tikz(self):
        return "\n".join([r"\begin{tikzpicture}[x=1cm,y=1cm]"] + self.t + [r"\end{tikzpicture}"])


def garde(nom, s):
    TOUS[nom] = s
    return s.tikz()


# ---------------------------------------------------------------------------
# Repère qui pose ses étiquettes à des places libres (repris de la page des équations différentielles)
# ---------------------------------------------------------------------------
def largeur(texte, pt=10):
    """Largeur approchée (en cm) d'un texte LaTeX d'une ligne."""
    s = re.sub(r"\\(left|right)\b", "", texte)
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
    for a, b in ((r"\,", " "), (r"\;", " "), (r"\!", ""), (r"\quad", "   "), (r"\ ", " "), ("{,}", ","), (r"\mathrm{e}", "e")):
        s = s.replace(a, b)
    s = re.sub(r"\\(mathcal|mathbb|text|mathrm)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"\\[a-zA-Z]+", "X", s)
    s = re.sub(r"\^\{([^{}]*)\}", lambda m: "." * max(1, round(len(m.group(1)) * 0.7)), s)
    s = re.sub(r"[{}$^_]", "", s)
    return len(s) * 0.155 * pt / 10 + 0.12


def hauteur(texte, pt=10):
    return (0.62 if "frac" in texte else 0.42 if "^{" in texte else 0.38) * pt / 10


COURBES = {}   # nom → données du repère (relues par verifier.py)


class Repere:
    """Un repère pgfplots qui mémorise ses traits pour poser les étiquettes à des places libres."""
    ORDRE = ("north west", "south west", "north east", "south east", "west", "east", "north", "south")

    def __init__(self, x0, x1, y0, y1, xt, yt, w, h, var="x"):
        self.x0, self.x1, self.y0, self.y1, self.w, self.h, self.var = x0, x1, y0, y1, w, h, var
        self.xt, self.yt = list(xt), list(yt)
        xs = ",".join(str(v) for v in xt)
        ys = ",".join(str(v) for v in yt)
        autres = rf", xlabel={{${var}$}}" if var != "x" else ""
        self.tete = (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
                     rf"  xtick={{{xs}}}, ytick={{{ys}}}, xticklabels={{}}, yticklabels={{}}{autres}]")
        self.traits, self.noeuds, self.obst, self.boites = [], [], [], []
        # données relues par le vérificateur
        self.trace = []        # (style, points) de chaque courbe
        self.horizontales = []  # ordonnées des droites horizontales
        self.segments = []     # (xa, ya, xb, yb, style)
        self.points = []       # (x, y)
        self.champ_segs = []   # (x, y, xa, ya, xb, yb)
        self.zones = []        # (a, b, n)
        self.textes = []
        if y0 < 0 < y1:
            self._ligne([(x0, 0), (x1, 0)])
        if x0 < 0 < x1:
            self._ligne([(0, y0), (0, y1)])
        X, Y = self.cm(x1, 0)
        self.boites.append((X, Y - 0.2, X + 0.35, Y + 0.2))
        X, Y = self.cm(0, y1)
        self.boites.append((X - 0.18, Y, X + 0.18, Y + 0.42))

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
    def dans(self, fn, a, b, marge=0.0):
        """Plus grand intervalle [a', b'] ⊂ [a, b] où la courbe de fn reste dans le cadre."""
        n = 4000
        xs = [a + (b - a) * i / n for i in range(n + 1)]
        ok_ = [self.y0 + marge <= fn(v) <= self.y1 - marge for v in xs]
        meilleur, debut = (0, -1), None
        for i, o in enumerate(ok_ + [False]):
            if o and debut is None:
                debut = i
            if not o and debut is not None:
                if i - 1 - debut > meilleur[1] - meilleur[0]:
                    meilleur = (debut, i - 1)
                debut = None
        return xs[meilleur[0]], xs[meilleur[1]]

    def courbe(self, fn, a, b, style="courbe", n=360, marge=0.0):
        a, b = self.dans(fn, a, b, marge)
        pts = [(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]
        self.traits.append(rf"  \addplot[{style}] coordinates {{{' '.join(f'({x:.4f},{y:.4f})' for x, y in pts)}}};")
        self._ligne(pts)
        self.trace.append((style, pts))

    def seg(self, xa, ya, xb, yb, style):
        self.traits.append(rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(ya)}) -- (axis cs:{r4(xb)},{r4(yb)});")
        self._ligne([(xa, ya), (xb, yb)])
        self.segments.append((xa, ya, xb, yb, style))

    def horiz(self, y, style, xa=None, xb=None):
        self.seg(self.x0 if xa is None else xa, y, self.x1 if xb is None else xb, y, style)
        self.horizontales.append(y)

    def guides(self, x, y):
        self.traits.append(rf"  \guides{{{r4(x)}}}{{{r4(y)}}}")
        self._ligne([(x, 0), (x, y), (0, y)])

    def guidev(self, x, y):
        self.traits.append(rf"  \guidev{{{r4(x)}}}{{{r4(y)}}}")
        self._ligne([(x, 0), (x, y)])

    def pnt(self, x, y, coul="otNavy", vide=False):
        self.traits.append(rf"  \{'pntv' if vide else 'pnt'}[{coul}]{{{r4(x)}}}{{{r4(y)}}}")
        self._point(x, y)
        self.points.append((x, y))

    def entre(self, fn, gn, a, b, coul="otGreen", opac=0.22, n=120):
        """Zone entre les courbes de fn (en haut) et de gn (en bas), pour x de a à b."""
        xs = [a + (b - a) * i / n for i in range(n + 1)]
        haut = " -- ".join(f"(axis cs:{x:.4f},{fn(x):.4f})" for x in xs)
        bas = " -- ".join(f"(axis cs:{x:.4f},{gn(x):.4f})" for x in reversed(xs))
        self.traits.append(rf"  \fill[{coul}, fill opacity={opac}] {haut} -- {bas} -- cycle;")
        self.zones.append((a, b, [(x, fn(x), gn(x)) for x in xs]))

    def champ(self, pente, xs, ys, L=0.3):
        """Champ de directions : en chaque point (x, y), un segment de L cm et de pente pente(x, y)."""
        kx, ky = self.w / (self.x1 - self.x0), self.h / (self.y1 - self.y0)
        morceaux = []
        for x in xs:
            for y in ys:
                X, Y = self.cm(x, y)
                if any(ua - 0.12 < X < ub + 0.12 and va - 0.12 < Y < vb + 0.12 for ua, va, ub, vb in self.boites):
                    continue
                p = pente(x, y)
                n = math.hypot(kx, ky * p)
                dx, dy = (L / 2) / n, (L / 2) * p / n
                self.champ_segs.append((x, y, x - dx, y - dy, x + dx, y + dy))
                morceaux.append(f"(axis cs:{r4(x - dx)},{r4(y - dy)}) -- (axis cs:{r4(x + dx)},{r4(y + dy)})")
        for i in range(0, len(morceaux), 40):
            self.traits.append(r"  \draw[otNavy!55, line width=0.55pt, line cap=round] " + " ".join(morceaux[i:i + 40]) + ";")

    # -- étiquettes -----------------------------------------------------------
    def _boite(self, X, Y, ancre, L, H, d, s=0.0):
        dx = {"west": d, "east": -d}.get(ancre.split()[-1], 0) if ancre not in ("north", "south") else 0
        dy = {"north": -d, "south": d}.get(ancre.split()[0], 0) if ancre not in ("west", "east") else 0
        dy += -s if ancre.startswith("north") else s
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

    def _sur_la_grille(self, b):
        _, ya, _, yb = b
        return any(ya + 0.05 < self.cm(0, v)[1] < yb - 0.05 for v in self.yt)

    def etiquette(self, x, y, texte, coul="otNavy", ancres=ORDRE, d=0.17, pt=10, obligatoire=True, loin=True):
        X, Y = self.cm(x, y)
        L, H = largeur(texte, pt), hauteur(texte, pt)
        pas = [0.05 * i for i in range(9)] if loin else [0.0]
        essais = [(dd, ancre, s) for dd in ((d, d + 0.12, d + 0.27) if loin else (d,)) for ancre in ancres
                  for s in (sorted({t * sg for t in pas for sg in (1, -1)}, key=abs) if ancre in ("west", "east") else pas)]
        for dd, ancre, s in essais:
            b, (dx, dy) = self._boite(X, Y, ancre, L, H, dd, s)
            if self._gene(b, 0.07 if loin else 0.025) is None and not (loin and self._sur_la_grille(b)):
                self.boites.append(b)
                fonte = GRAD if pt == 9 else TXT
                self.noeuds.append(rf"  \node[anchor={ancre}, text={coul}, fill=white, inner sep=1.2pt, font={fonte}, xshift={dx:.3f}cm, yshift={dy:.3f}cm] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};")
                self.textes.append(texte)
                return ancre
        if obligatoire:
            raisons = "\n".join(f"  {ancre} à {dd:.2f} cm : {self._gene(self._boite(X, Y, ancre, L, H, dd)[0])}" for dd, ancre, s in essais if s == 0)
            raise ValueError(f"aucune place libre pour l'étiquette {texte!r} en ({x} ; {y}), point à ({X:.2f} ; {Y:.2f}) cm\n{raisons}")
        return None

    def sur_courbe(self, fn, xs, texte, coul, ancres=ORDRE):
        """Étiquette d'une courbe : premier point (x, fn(x)) de xs où elle trouve une place libre."""
        for xv in xs:
            if self.etiquette(xv, fn(float(xv)), texte, coul, ancres, obligatoire=False):
                return xv
        raise ValueError(f"aucune place libre pour {texte!r} le long de la courbe")

    def graduations(self, sauf_x=(), sauf_y=()):
        for v in self.xt:
            if v not in sauf_x:
                self.etiquette(v, 0, rf"${nb(F(str(v)))}$", "otMuted", ("north", "south"), d=0.13, pt=9, obligatoire=False, loin=False)
        for v in self.yt:
            if v not in sauf_y:
                self.etiquette(0, v, rf"${nb(F(str(v)))}$", "otMuted", ("south east", "south west"), d=0.05, pt=9, obligatoire=False, loin=False)

    def legende(self, lignes, decale=8, pas=17):
        self.noeuds += [rf"  \node[anchor=north, text={coul}, inner sep=1pt, font={TXT}, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
                        for k, (texte, coul) in enumerate(lignes)]
        self.textes += [texte for texte, _ in lignes]

    def lignes(self):
        return [self.tete] + self.traits + self.noeuds + [r"\end{axis}"]


def figure(nom, r, **donnees):
    """Enregistre le repère (et ce qu'il représente) pour le vérificateur, puis renvoie le TikZ."""
    COURBES[nom] = dict(repere=r, **donnees)
    return "\n".join([r"\begin{tikzpicture}"] + r.lignes() + [r"\end{tikzpicture}"])




# ---------------------------------------------------------------------------
# Outils propres à la page
# ---------------------------------------------------------------------------
CM_CAR = 0.2      # largeur moyenne d'un caractère du texte des schémas (cm)


def aff(a, b, var="x", cst_d=False):
    """a·var + b en LaTeX : 3x - 1 ; avec cst_d, la constante d'abord : 2 - x."""
    def mono(c):
        return var if c == 1 else "-" + var if c == -1 else f"{nb(c)}{var}"
    if b == 0:
        return mono(a)
    if cst_d:
        return f"{nb(b)} {'+' if a > 0 else '-'} {mono(abs(a))}"
    return f"{mono(a)} {'+' if b > 0 else '-'} {nb(abs(b))}"


def fr(v):
    """Fraction en LaTeX (\\dfrac), comme dans le texte de la page."""
    v = F(v)
    return nb(v) if v.denominator == 1 else ("-" if v < 0 else "") + rf"\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def ex_(expo):
    return rf"\mathrm{{e}}^{{{expo}}}"


def pile(s, x0, w, ytop, boites, fleches, gap=0.85):
    """Boîtes empilées (texte, hauteur, fond, trait, couleur du texte), reliées par des flèches légendées à droite."""
    y = ytop
    bas = []
    for k, (texte, h, fond, trait, coul) in enumerate(boites):
        s.boite(x0, y - h, x0 + w, y, fond, trait)
        s.noeud(x0 + w / 2, y - h / 2, texte, coul=coul)
        bas.append(y - h)
        if k < len(fleches):
            xm = x0 + w / 2
            s.fleche((xm, y - h - 0.06), (xm, y - h - gap + 0.06), NAVY)
            s.noeud(xm + 0.22, y - h - gap / 2, fleches[k], "west", coul=GRIS, police=SANS)
        y = y - h - gap
    s.mesures["pile"] = [b[0] for b in boites]
    return y + gap


def f_ex2(x):
    return (EX2[0] + EX2[1] * x) * math.exp(x)


def e_ex3(x):
    return EX3[0] * math.exp(float(EX3[1]) * x)


def f_ex4(t):
    return EX4[0] - EX4[1] * math.exp(float(EX4[2]) * t)


def fp_ex4(t):
    return -EX4[1] * float(EX4[2]) * math.exp(float(EX4[2]) * t)


def sol(r, a, b):
    """Intervalle solution [a ; b] en vert sur l'axe des abscisses, bornes comprises."""
    r.traits.append(rf"  \sol{{{r4(a)}}}{{{r4(b)}}}")
    r.traits.append(rf"  \borneF{{{r4(a)}}}")
    r.traits.append(rf"  \borneF{{{r4(b)}}}")
    r._ligne([(a, 0), (b, 0)])
    r._point(a, 0)
    r._point(b, 0)
    r.solutions = getattr(r, "solutions", []) + [(a, b)]


# ---------------------------------------------------------------------------
# Exercice 1 : calculs, équations et inéquations
# ---------------------------------------------------------------------------
A_M, B_M = F(-1, 2), F(3, 2)     # exemple d'abscisses a < b pour le schéma de méthode


def ex1_enonce():
    r = Repere(-2.7, 2.35, -0.7, 6.4, [-2, -1, 1, 2], [1, 2, 3, 4, 5, 6], w=6.4, h=5.2)
    r.courbe(math.exp, -2.7, 2.35, "courbe")
    for v, nom in ((A_M, "a"), (B_M, "b")):
        r.guides(v, math.exp(float(v)))
        r.pnt(v, math.exp(float(v)), NAVY)
    r.etiquette(A_M, 0, "$a$", NAVY, ("north",), d=0.13, loin=False)
    r.etiquette(B_M, 0, "$b$", NAVY, ("north",), d=0.13, loin=False)
    r.etiquette(0, math.exp(float(A_M)), f"${ex_('a')}$", NAVY, ("west", "south west"), d=0.12)
    r.etiquette(0, math.exp(float(B_M)), f"${ex_('b')}$", NAVY, ("east", "north east"), d=0.12)
    r.sur_courbe(math.exp, [F(k, 10) for k in range(18, -25, -1)], r"$y = \mathrm{e}^{x}$", NAVY)
    r.graduations()
    r.legende([(r"si $a < b$, alors $\mathrm{e}^{a} < \mathrm{e}^{b}$ : la fonction est strictement croissante", GRIS)])
    return figure("methode-la-fonction-exponentielle-est-strictement-croissante", r, a=A_M, b=B_M)


def ex1_q1():
    s = Schema()
    (a1, b1), (a2, b2) = EX1_A
    som = (a1 + a2, b1 + b2)
    pile(s, 0, 5.8, 3.4, [
        (rf"${ex_(aff(a1, b1))} \times {ex_(aff(a2, b2))}$", 0.72, "otSky", NAVY, "otInk"),
        (rf"$({aff(a1, b1)}) + ({aff(a2, b2)}) = {aff(*som)}$", 0.72, "otSky", NAVY, "otInk"),
        (rf"$A = {ex_(aff(*som))}$", 0.72, "otGreen!14", VERT, VERT),
    ], ["on ajoute les exposants", "on garde la base e"])
    s.noeud(0, -0.55, rf"pour $x = 0$ : ${ex_(nb(b1))} \times {ex_(nb(b2))} = {ex_(nb(b1 + b2))}$", "north west", coul=GRIS, police=SANS)
    s.mesures["exposant"] = som
    return garde("produit-d-exponentielles-on-ajoute-les-exposants", s)


def ex1_q2():
    s = Schema()
    (a, _), n, (c, d) = EX1_B
    pile(s, 0, 4.6, 5.4, [
        (rf"$\dfrac{{\left({ex_(aff(a, 0))}\right)^{{{n}}}}}{{{ex_(aff(c, d))}}}$", 1.12, "otSky", NAVY, "otInk"),
        (rf"$\dfrac{{{ex_(aff(n * a, 0))}}}{{{ex_(aff(c, d))}}}$", 1.12, "otSky", NAVY, "otInk"),
        (rf"${aff(n * a, 0)} - ({aff(c, d)}) = {aff(n * a - c, -d)}$", 0.72, "otSky", NAVY, "otInk"),
        (rf"$B = {ex_(aff(n * a - c, -d))}$", 0.72, "otGreen!14", VERT, VERT),
    ], [rf"puissance : on multiplie par ${n}$", "quotient : on soustrait", "on enlève les parenthèses"])
    s.mesures["exposant"] = (n * a - c, -d)
    return garde("puissance-et-quotient-d-exponentielles", s)


def ex1_q3():
    (a1, b1), (a2, b2) = EX1_EQ
    xs = F(b2 - b1, a1 - a2)
    ys = a1 * xs + b1
    r = Repere(-0.8, 6.6, -8.6, 17.8, [1, 2, 3, 4, 5, 6], [-5, 5, 10, 15], w=6.4, h=5.6)
    d1 = lambda x: a1 * x + b1
    d2 = lambda x: a2 * x + b2
    r.courbe(d1, -0.8, 6.6, "courbe")
    r.courbe(d2, -0.8, 6.6, "courbe2")
    r.guides(xs, ys)
    r.pnt(xs, ys, VERT)
    r.etiquette(xs, ys, rf"$({nb(xs)}\,;{nb(ys)})$", VERT, ("north west", "south east", "west", "east"))
    r.sur_courbe(d1, [F(k, 10) for k in range(56, 0, -2)], rf"$y = {aff(a1, b1)}$", NAVY)
    r.sur_courbe(d2, [F(k, 10) for k in range(10, 60, 2)], rf"$y = {aff(a2, b2)}$", VERT)
    r.graduations()
    r.legende([(rf"les deux exposants sont égaux pour $x = {nb(xs)}$", GRIS)])
    return figure("equation-exponentielle-on-egale-les-exposants-x-egal-5", r, droites=[(a1, b1), (a2, b2)], point=(xs, ys))


def ex1_q4():
    (a, b), c = EX1_INEQ
    # racines de x² + b x − c = 0 (ici x² − 4x − 12 = 0)
    delta = b * b + 4 * c
    rd = math.isqrt(delta)
    x1, x2 = F(-b - rd, 2), F(-b + rd, 2)
    r = Repere(-3.4, 7.4, -6.6, 17.4, [-3, -2, -1, 1, 2, 3, 4, 5, 6, 7], [-5, 5, 10, 15], w=6.6, h=5.2)
    p = lambda x: x * x + b * x
    r.courbe(p, -3.4, 7.4, "courbe")
    r.horiz(c, "seuil", -3.4, 7.4)
    sol(r, x1, x2)
    for v in (x1, x2):
        r.guidev(v, c)
        r.pnt(v, c, NAVY)
    r.sur_courbe(p, [F(k, 10) for k in range(66, 40, -1)], rf"$y = x^2 {'-' if b < 0 else '+'} {aff(abs(b), 0)}$", NAVY, ("east", "south east", "north west"))
    r.etiquette(F(2), c, rf"$y = {c}$", ORANGE, ("south", "north"))
    r.graduations()
    r.legende([(rf"en vert, $x^2 - {aff(abs(b), 0)} \leqslant {c}$ : $x$ entre ${nb(x1)}$ et ${nb(x2)}$", GRIS)])
    return figure("inequation-exponentielle-x-carre-moins-4x-inferieur-a-12", r, racines=(x1, x2), seuil=c)


# ---------------------------------------------------------------------------
# Exercice 2 : f(x) = (5 − 2x) e^x
# ---------------------------------------------------------------------------
XM2 = F(-(EX2[0] + EX2[1]), EX2[1])           # f'(x) = (3 − 2x)e^x s'annule en 3/2
X0_2 = F(-EX2[0], EX2[1])                      # f(x) = 0 en 5/2


def repere_ex2(x1=3.3):
    return Repere(-4.4, x1, -9.4, 11.4, [-4, -3, -2, -1, 1, 2, 3], [-5, 5, 10], w=6.6, h=5.6)


def ex2_enonce():
    r = repere_ex2()
    r.courbe(f_ex2, -4.35, 3.2, "courbe")
    r.sur_courbe(f_ex2, [F(k, 10) for k in range(-38, 0, 2)], r"$\mathcal{C}_f$", NAVY, ("south", "south east", "north west"))
    r.graduations()
    return figure("courbe-de-f-x-egal-5-moins-2x-fois-exponentielle", r)


def ex2_q1():
    s = Schema()
    a, b = EX2
    cols = ((0, "u", aff(b, a, cst_d=True), nb(b)), (3.9, "v", r"\mathrm{e}^{x}", r"\mathrm{e}^{x}"))
    for x0, nom, fx, fpx in cols:
        s.boite(x0, 1.9, x0 + 3.4, 3.9, "otSky", NAVY)
        s.noeud(x0 + 1.7, 3.45, rf"${nom}(x) = {fx}$")
        s.fleche((x0 + 0.85, 3.14), (x0 + 0.85, 2.6), NAVY)
        s.noeud(x0 + 1.02, 2.87, "on dérive", "west", coul=GRIS, police=SANS)
        s.noeud(x0 + 1.7, 2.3, rf"${nom}'(x) = {fpx}$", coul=VERT)
    s.noeud(0, 1.42, r"$(uv)' = u'v + uv'$", "north west", coul=NAVY)
    s.noeud(0, 0.72, rf"$f'(x) = {nb(b)}\,\mathrm{{e}}^{{x}} + ({aff(b, a, cst_d=True)})\,\mathrm{{e}}^{{x}}$", "north west")
    s.noeud(0.92, 0.02, rf"$= ({aff(b, a + b, cst_d=True)})\,\mathrm{{e}}^{{x}}$", "north west", coul=VERT)
    s.mesures["derivee"] = (a + b, b)
    return garde("derivee-d-un-produit-u-v-avec-exponentielle", s)


def ex2_q2():
    r = repere_ex2()
    ym = f_ex2(float(XM2))
    r.courbe(f_ex2, -4.35, 3.2, "courbe")
    r.seg(float(XM2) - 0.9, ym, float(XM2) + 0.9, ym, "otOrange, line width=1.1pt")
    r.guides(XM2, ym)
    r.pnt(XM2, ym, VERT)
    r.etiquette(XM2, 0, rf"${fr(XM2)}$", VERT, ("north",), d=0.12, loin=False)
    r.etiquette(XM2, ym, rf"maximum $\approx {arr(ym, 2)}$", VERT, ("south west", "south east", "north west"))
    r.graduations(sauf_x=(1, 2))
    r.legende([(rf"tangente horizontale en $x = {fr(XM2)}$ : $f'\left({fr(XM2)}\right) = 0$", GRIS)], pas=24)
    return figure("maximum-de-f-en-x-egal-1-5", r, points=[(XM2, ym)])


def ex2_q3():
    r = repere_ex2(2.9)
    a, b = EX2
    pente = a + b      # f'(0) = (3 − 0)e^0
    t = lambda x: pente * x + a
    r.courbe(f_ex2, -4.35, 2.85, "courbe")
    r.courbe(t, -4.4, 2.9, "courbe2")
    r.pnt(0, a, NAVY)
    r.etiquette(0, a, rf"$A(0\,;{a})$", NAVY, ("north west", "south east", "east"))
    r.sur_courbe(t, [F(k, 10) for k in range(-38, 10, 2)], rf"$T : y = {aff(pente, a)}$", VERT, ("north west", "south east", "west", "east"))
    r.sur_courbe(f_ex2, [F(k, 10) for k in range(-40, 0, 2)], r"$\mathcal{C}_f$", NAVY, ("south", "north west", "south east"))
    r.graduations()
    return figure("tangente-en-0-y-egal-3x-plus-5", r, tangente=(pente, a), point=(0, a))


def ex2_q4():
    r = repere_ex2()
    r.courbe(f_ex2, -4.35, float(X0_2), "otGreenDark, line width=1.35pt")
    r.courbe(f_ex2, float(X0_2), 3.2, "otRed, line width=1.35pt")
    r.pnt(X0_2, 0, NAVY)
    r.etiquette(X0_2, 0, rf"${fr(X0_2)}$", NAVY, ("south west", "north east", "south east"), d=0.12)
    r.etiquette(F(-3, 2), f_ex2(-1.5), r"$f(x) > 0$", VERT, ("south", "north west", "south east"))
    r.etiquette(F(27, 10), f_ex2(2.7), r"$f(x) < 0$", ROUGE, ("west", "north west", "south west"))
    r.graduations(sauf_x=(2, 3))
    r.legende([(rf"$f(x) = 0$ seulement pour $x = {fr(X0_2)}$", GRIS)])
    return figure("signe-de-f-racine-2-5", r, racine=X0_2)


# ---------------------------------------------------------------------------
# Exercice 3 : la lumière sous l'eau
# ---------------------------------------------------------------------------
E0, K3, SEUIL3, XMAX3 = EX3
U3 = [E0 * math.exp(float(K3) * n) for n in range(XMAX3 + 1)]
N3 = next(n for n in range(XMAX3 + 1) if U3[n] < SEUIL3)       # première profondeur sous le seuil
PROF = 0.15     # cm par mètre de profondeur sur le schéma de l'énoncé


def ex3_enonce():
    s = Schema()
    x0, x1, xp = 1.3, 8.2, 4.6       # bord du lac, bord droit, pied de la pente
    yb = -XMAX3 * PROF
    fond = f"({f3(x0)},0) -- ({f3(xp)},{f3(yb)}) -- ({f3(x1)},{f3(yb)}) -- ({f3(x1)},0) -- cycle"
    s.t.append(rf"\fill[otOrange!12] ({f3(x0 - 0.1)},0) -- ({f3(xp)},{f3(yb)}) -- ({f3(x1)},{f3(yb)}) -- ({f3(x1)},{f3(yb - 0.45)}) -- ({f3(x0 - 0.1)},{f3(yb - 0.45)}) -- cycle;")
    s.t.append(r"\begin{scope}")
    s.t.append(rf"\clip {fond};")
    for k in range(6):
        s.t.append(rf"\fill[otNavy!{6 + 5 * k}] ({f3(x0)},{f3(-k * 5 * PROF)}) rectangle ({f3(x1)},{f3(-(k + 1) * 5 * PROF)});")
    for xr in (3.2, 4.6, 6.0):        # rayons de lumière qui s'affaiblissent
        for k, op in enumerate((0.95, 0.7, 0.45, 0.25)):
            ya, yb_ = -k * 0.55, -(k + 1) * 0.55
            s.t.append(rf"\draw[otOrange, line width={1.6 - 0.3 * k:.1f}pt, opacity={op}] ({f3(xr + 0.18 * k)},{f3(ya)}) -- ({f3(xr + 0.18 * (k + 1))},{f3(yb_)});")
    s.t.append(r"\end{scope}")
    s.t.append(rf"\draw[otNavy, line width=0.9pt] ({f3(x0 - 0.1)},0) -- ({f3(xp)},{f3(yb)}) -- ({f3(x1)},{f3(yb)});")
    s.t.append(rf"\draw[otNavy, line width=1.3pt] ({f3(x0)},0) -- ({f3(x1)},0);")
    # soleil et rayons au-dessus de l'eau
    s.t.append(r"\fill[otOrange!70] (2.3,1.25) circle (0.32);")
    for ang in range(0, 360, 45):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        s.t.append(rf"\draw[otOrange, line width=1pt] ({f3(2.3 + 0.45 * c)},{f3(1.25 + 0.45 * sn)}) -- ({f3(2.3 + 0.62 * c)},{f3(1.25 + 0.62 * sn)});")
    for xr in (3.2, 4.6, 6.0):
        s.t.append(rf"\draw[otOrange, line width=1.6pt] ({f3(2.55 + (xr - 3.2) * 0.2)},{f3(0.95)}) -- ({f3(xr)},0);")
    # une algue sur la pente, près du bord
    xa = x0 + (xp - x0) * 0.22
    pente_fond = yb / (xp - x0)
    for dx, h in ((-0.12, 0.55), (0.0, 0.75), (0.13, 0.5)):
        ya = (xa + dx - x0) * pente_fond
        s.t.append(rf"\draw[otGreenDark, line width=1.3pt, line cap=round] ({f3(xa + dx)},{f3(ya)}) .. controls ({f3(xa + dx + 0.15)},{f3(ya + h / 2)}) .. ({f3(xa + dx - 0.05)},{f3(ya + h)});")
    # échelle des profondeurs
    xe = 0.55
    s.t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2.2mm]}}] ({f3(xe)},0.15) -- ({f3(xe)},{f3(yb - 0.35)});")
    for m in range(0, XMAX3 + 1, 10):
        s.trait([(xe - 0.08, -m * PROF), (xe + 0.08, -m * PROF)], "otMuted, line width=0.8pt")
        s.noeud(xe - 0.15, -m * PROF, rf"${m}$ m", "east", coul=GRIS, police=GRAD)
    s.noeud(xe + 0.18, yb - 0.3, "profondeur $x$", "west", coul=GRIS, police=SANS)
    s.noeud(x1, 0.12, "surface", "south east", coul=NAVY, police=SANS)
    s.noeud((xp + x1) / 2, yb - 0.08, "fond du lac", "north", coul=GRIS, police=SANS)
    s.mesures["echelle"] = (PROF, XMAX3)
    return garde("eclairement-sous-l-eau-dans-un-lac", s)


def repere_ex3():
    return Repere(-1.6, 32, -9, 112, [5, 10, 15, 20, 25, 30], [20, 40, 60, 80, 100], w=6.6, h=4.8)


def ex3_q1():
    r = repere_ex3()
    r.courbe(e_ex3, 0, XMAX3, "courbe")
    r.pnt(0, E0, NAVY)
    r.guides(10, U3[10])
    r.pnt(10, U3[10], VERT)
    r.etiquette(0, E0, rf"$(0\,;{E0})$", NAVY, ("west", "south west", "north east"))
    r.etiquette(10, U3[10], rf"$(10\,;{arr(U3[10], 1)})$", VERT, ("south west", "north east", "east"))
    r.sur_courbe(e_ex3, [F(k, 2) for k in range(8, 24)], r"$y = E(x)$", NAVY, ("north east", "south west"))
    r.graduations()
    r.legende([(r"$x$ : profondeur en mètres ; $E(x)$ : éclairement en \%", GRIS)])
    return figure("eclairement-a-0-et-10-metres-de-profondeur", r, points=[(0, E0), (10, U3[10])])


def ex3_q2():
    r = repere_ex3()
    pente = E0 * K3
    r.courbe(e_ex3, 0, XMAX3, "courbe")
    xt = F(6)
    r.seg(0, E0, xt, E0 + pente * xt, "otOrange, line width=1.2pt")
    r.pnt(0, E0, NAVY)
    r.etiquette(xt, E0 + pente * xt, rf"pente $E'(0) = {nb(pente)}$", ORANGE, ("west", "south west", "north west"))
    r.sur_courbe(e_ex3, [F(k) for k in range(22, 8, -1)], r"$y = E(x)$", NAVY, ("north east", "south west", "south"))
    r.graduations()
    r.legende([(rf"$E'(x) = {nb(pente)}\,\mathrm{{e}}^{{{nb(K3)}x}} < 0$ : $E$ est décroissante", GRIS)])
    return figure("eclairement-decroissant-tangente-de-pente-moins-15", r, tangente=(pente, E0))


def barres(s, x0, valeurs, ech, lb, pas, couleurs, etiq_haut, etiq_bas, dedans=False):
    """Barres à l'échelle (ech cm par unité) ; s.mesures['barres'] = [(valeur, x, hauteur)]."""
    faites = []
    for k, v in enumerate(valeurs):
        x = x0 + k * pas
        h = v * ech
        s.t.append(rf"\fill[{couleurs[k]}] ({f3(x)},0) rectangle ({f3(x + lb)},{f3(h)});")
        s.t.append(rf"\draw[otNavy, line width=0.7pt] ({f3(x)},0) rectangle ({f3(x + lb)},{f3(h)});")
        faites.append((v, x, h))
        if etiq_haut:
            if dedans:
                s.noeud(x + lb / 2, h / 2, etiq_haut[k], police=PETIT)
            else:
                s.noeud(x + lb / 2, h + 0.05, etiq_haut[k], "south", police=PETIT)
        s.noeud(x + lb / 2, -0.1, etiq_bas[k], "north", coul=GRIS, police=SANS)
    s.trait([(x0 - 0.2, 0), (x0 + (len(valeurs) - 1) * pas + lb + 0.2, 0)], "otMuted, line width=0.8pt")
    s.mesures["barres"] = faites
    s.mesures["echelle"] = ech
    return faites


def ex3_q3():
    s = Schema()
    q = math.exp(float(K3))
    vals = U3[:7]
    faites = barres(s, 0, vals, 0.036, 0.62, 1.05, ["otNavy!22"] * 7, [rf"${arr(v, 1) if v != E0 else E0}$" for v in vals],
                    [rf"$u_{{{n}}}$" for n in range(7)])
    (v0, xa, ha), (v1, xb, hb) = faites[0], faites[1]
    s.t.append(rf"\draw[otOrange!85!black, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f3(xa + 0.62)},{f3(ha + 0.2)}) to[bend left=25] ({f3(xb + 0.66)},{f3(hb + 0.55)});")
    s.noeud(xb + 0.78, hb + 0.62, rf"$\times {arr(q, 3)}$", "west", coul=ORANGE)
    s.noeud(0, -0.62, rf"d’une barre à la suivante : $\times\,\mathrm{{e}}^{{{nb(K3)}}} \approx {arr(q, 3)}$", "north west", police=SANS)
    s.mesures["raison"] = q
    return garde("suite-geometrique-de-raison-exponentielle-moins-0-15", s)


def ex3_q4():
    s = Schema()
    ns = list(range(N3 - 4, N3 + 3))
    vals = [U3[n] for n in ns]
    ech = 0.36
    coul = ["otGreen!35" if v >= SEUIL3 else "otMuted!20" for v in vals]
    barres(s, 0, vals, ech, 0.84, 1.08, coul, [rf"${arr(v, 2)}$" for v in vals], [rf"${n}$ m" for n in ns], dedans=True)
    L = (len(ns) - 1) * 1.08 + 0.84
    s.trait([(-0.2, SEUIL3 * ech), (L + 0.2, SEUIL3 * ech)], "otRed, line width=1pt, dash pattern=on 4pt off 2.5pt")
    s.noeud(L + 0.3, SEUIL3 * ech, rf"${SEUIL3}\,\%$", "west", coul=ROUGE, police=SANS)
    s.noeud(0, -0.62, rf"l’algue pousse jusqu’à ${N3 - 1}$ m ; à ${N3}$ m, $u_{{{N3}}} \approx {arr(U3[N3], 2)} < {SEUIL3}$", "north west", police=SANS)
    s.mesures["profondeurs"] = ns
    s.mesures["seuil"] = SEUIL3 * ech
    return garde("seuil-de-5-pour-cent-a-19-et-20-metres", s)


# ---------------------------------------------------------------------------
# Exercice 4 (type bac) : la recharge d'une batterie
# ---------------------------------------------------------------------------
C4, D4, K4, S4, T4, PAS4 = EX4
CH0 = C4 - D4                     # charge au branchement
T_SEUIL = next(t for t in range(T4 + 1) if f_ex4(t) >= S4)


def ex4_enonce():
    s = Schema()
    w, h = 3.6, 1.6
    s.t.append(rf"\draw[otNavy, line width=1.2pt, rounded corners=4pt] (0,0) rectangle ({f3(w)},{f3(h)});")
    s.t.append(rf"\fill[otNavy] ({f3(w)},{f3(h * 0.32)}) rectangle ({f3(w + 0.22)},{f3(h * 0.68)});")
    pl = (w - 0.24) * CH0 / 100
    s.t.append(rf"\fill[otGreen!55, rounded corners=2pt] (0.12,0.12) rectangle ({f3(0.12 + pl)},{f3(h - 0.12)});")
    s.noeud((0.12 + pl + w) / 2, h / 2, rf"${CH0}\,\%$", coul=NAVY, police=r"\otRegular\fontsize{14}{16}\selectfont")
    # câble et prise
    s.t.append(rf"\draw[otMuted, line width=2pt] ({f3(w + 0.22)},{f3(h / 2)}) .. controls ({f3(w + 0.9)},{f3(h / 2)}) and ({f3(w + 0.7)},{f3(-0.5)}) .. ({f3(w + 1.5)},{f3(-0.5)});")
    s.t.append(rf"\draw[otMuted, line width=1pt, fill=otRule, rounded corners=1.5pt] ({f3(w + 1.5)},{f3(-0.75)}) rectangle ({f3(w + 2.1)},{f3(-0.25)});")
    s.noeud(0, -0.35, r"au branchement : $t = 0$ min", "north west", coul=GRIS, police=SANS)
    s.mesures["charge"] = CH0
    s.mesures["remplissage"] = pl / (w - 0.24)
    return garde("batterie-de-telephone-chargee-a-20-pour-cent", s)


def repere_ex4():
    return Repere(-4.5, 97, -9, 113, [10, 20, 30, 40, 50, 60, 70, 80, 90], [20, 40, 60, 80, 100], w=6.6, h=4.8, var="t")


def ex4_q1():
    r = repere_ex4()
    r.horiz(C4, "asymptote", 0, T4 + 3)
    r.courbe(f_ex4, 0, T4, "courbe")
    r.pnt(0, CH0, NAVY)
    r.guides(PAS4, f_ex4(PAS4))
    r.pnt(PAS4, f_ex4(PAS4), VERT)
    r.etiquette(0, CH0, rf"$(0\,;{CH0})$", NAVY, ("west", "north east", "south east"))
    r.etiquette(PAS4, f_ex4(PAS4), rf"$({PAS4}\,;{arr(f_ex4(PAS4), 1)})$", VERT, ("north west", "south east", "east"))
    r.etiquette(F(80), C4, rf"${C4}\,\%$", ROUGE, ("south", "north"))
    r.graduations()
    r.legende([(r"$t$ en minutes ; niveau de charge $f(t)$ en \%", GRIS)])
    return figure("courbe-de-charge-de-la-batterie", r, points=[(0, CH0), (PAS4, f_ex4(PAS4))])


def ex4_q2():
    r = Repere(-4.5, 97, -0.4, 4.8, [10, 20, 30, 40, 50, 60, 70, 80, 90], [1, 2, 3, 4], w=6.6, h=4.2, var="t")
    zero = lambda t: 0.0
    r.entre(fp_ex4, zero, 0, T4, "otGreen", 0.2)
    r.courbe(fp_ex4, 0, T4, "courbe")
    r.etiquette(F(3), F(3, 5), r"$f'(t) > 0$", VERT, ("west",), d=0.05, loin=False)
    r.sur_courbe(fp_ex4, [F(k) for k in range(30, 5, -1)], rf"$y = f'(t) = {nb(-D4 * K4)}\,\mathrm{{e}}^{{{nb(K4)}t}}$", NAVY, ("south west", "north east", "south"))
    r.graduations()
    r.legende([(r"la courbe de $f'$ est au-dessus de l’axe : $f$ est croissante", GRIS)])
    return figure("vitesse-de-charge-f-prime-positive", r)


def ex4_q3():
    r = repere_ex4()
    pente = -D4 * K4
    t_plein = (C4 - CH0) / pente
    r.horiz(C4, "asymptote", 0, T4 + 3)
    r.courbe(f_ex4, 0, T4, "courbe")
    r.courbe(lambda t: pente * t + CH0, 0, float(t_plein), "courbe2")
    r.pnt(0, CH0, NAVY)
    r.pnt(t_plein, C4, VERT, vide=True)
    r.seg(t_plein, f_ex4(float(t_plein)), t_plein, C4, "guide")
    r.pnt(t_plein, f_ex4(float(t_plein)), NAVY)
    r.etiquette(t_plein, f_ex4(float(t_plein)), rf"${arr(f_ex4(float(t_plein)), 1)}$", NAVY, ("west", "south east", "north east"))
    r.sur_courbe(lambda t: pente * t + CH0, [F(k, 2) for k in range(14, 2, -1)], rf"$y = {aff(pente, CH0, 't')}$", VERT, ("north west", "west", "south east"))
    r.etiquette(F(80), C4, rf"${C4}\,\%$", ROUGE, ("south", "north"))
    r.graduations()
    r.legende([(rf"à vitesse constante, la batterie serait pleine en ${nb(t_plein)}$ min", GRIS)])
    return figure("tangente-a-l-origine-y-egal-4t-plus-20", r, tangente=(pente, CH0), plein=t_plein)


def ex4_q4():
    s = Schema()
    ts = [0, PAS4, 2 * PAS4, 3 * PAS4]
    vals = [D4 * math.exp(float(K4) * t) for t in ts]
    faites = barres(s, 0, vals, 0.045, 0.8, 1.7, ["otOrange!35"] * 4, [rf"${arr(v, 1) if v != D4 else D4}$" for v in vals],
                    [rf"$t = {t}$" for t in ts])
    for k in range(3):
        xa = faites[k][1] + 0.4
        xb = faites[k + 1][1] + 0.4
        s.t.append(rf"\draw[otNavy, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f3(xa + 0.15)},-0.95) -- ({f3(xb - 0.15)},-0.95);")
        s.noeud((xa + xb) / 2, -1.0, r"$\div\,\mathrm{e}$", "north", coul=NAVY)
    s.noeud(0, -1.62, rf"charge manquante $100 - f(t)$, toutes les ${PAS4}$ minutes", "north west", coul=GRIS, police=SANS)
    s.mesures["temps"] = ts
    return garde("charge-manquante-divisee-par-e-toutes-les-20-minutes", s)


def ex4_q5():
    s = Schema()
    va, vb = f_ex4(T_SEUIL - 1), f_ex4(T_SEUIL)
    lo, hi, ech = F(S4) - F(1, 2), F(S4) + F(1, 2), 7.0
    X = lambda v: 0.5 + (float(v) - float(lo)) * ech
    s.trait([(0.2, 0), (X(hi) + 0.35, 0)], "otMuted, line width=0.9pt, -{Stealth[length=2.2mm]}")
    for k in range(11):
        v = lo + F(k, 10)
        s.trait([(X(v), -0.07 if k % 5 else -0.13), (X(v), 0.07 if k % 5 else 0.13)], "otMuted, line width=0.7pt")
        if k % 5 == 0:
            s.noeud(X(v), -0.2, rf"${nb(v)}$", "north", coul=GRIS, police=GRAD)
    s.trait([(X(S4), 0.0), (X(S4), 1.75)], "otOrange, line width=1.1pt, dash pattern=on 4pt off 2.5pt")
    s.noeud(X(S4), 1.8, rf"seuil ${S4}\,\%$", "south", coul=ORANGE, police=SANS)
    for v, t, coul in ((va, T_SEUIL - 1, ROUGE), (vb, T_SEUIL, VERT)):
        s.t.append(rf"\fill[{coul}] ({f3(X(v))},0) circle (0.085);")
        s.noeud(X(v), 0.22, rf"${arr(v, 2)}$", "south", coul=coul)
        s.noeud(X(v), 0.78, rf"$t = {t}$", "south", coul=coul, police=SANS)
    s.noeud(0.2, -0.85, rf"$f({T_SEUIL - 1}) < {S4}$ et $f({T_SEUIL}) \geqslant {S4}$ : la fonction renvoie ${T_SEUIL}$", "north west", police=SANS)
    s.mesures["points"] = [(T_SEUIL - 1, va, X(va)), (T_SEUIL, vb, X(vb))]
    s.mesures["axe"] = (float(lo), ech, 0.5, X(S4))
    return garde("seuil-de-90-pour-cent-atteint-en-42-minutes", s)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Fonction exponentielle};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculs et équations", "Dérivée et tangente", "La lumière sous l’eau", "Type bac : une batterie"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite courbe de l'exponentielle et sa tangente en 0, à l'échelle 0,55 cm par unité
    ox, oy, u = 7.0, 0.7, 0.5
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox - 1.7:.2f},{oy:.2f}) -- ({ox + 1.6:.2f},{oy:.2f});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox:.2f},{oy - 0.2:.2f}) -- ({ox:.2f},{oy + 2.35:.2f});")
    pts = " -- ".join(f"({ox + u * x:.3f},{oy + u * math.exp(x):.3f})" for x in [-3.3 + 4.55 * i / 80 for i in range(81)])
    t.append(rf"\draw[otNavy, line width=1.5pt] {pts};")
    t.append(rf"\draw[otGreenDark, line width=1.1pt] ({ox + u * -1.4:.3f},{oy + u * -0.4:.3f}) -- ({ox + u * 1.5:.3f},{oy + u * 2.5:.3f});")
    t.append(rf"\fill[otNavy] ({ox:.2f},{oy + u:.3f}) circle (0.07);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "methode-la-fonction-exponentielle-est-strictement-croissante": ex1_enonce(),
    "produit-d-exponentielles-on-ajoute-les-exposants": ex1_q1(),
    "puissance-et-quotient-d-exponentielles": ex1_q2(),
    "equation-exponentielle-on-egale-les-exposants-x-egal-5": ex1_q3(),
    "inequation-exponentielle-x-carre-moins-4x-inferieur-a-12": ex1_q4(),
    "courbe-de-f-x-egal-5-moins-2x-fois-exponentielle": ex2_enonce(),
    "derivee-d-un-produit-u-v-avec-exponentielle": ex2_q1(),
    "maximum-de-f-en-x-egal-1-5": ex2_q2(),
    "tangente-en-0-y-egal-3x-plus-5": ex2_q3(),
    "signe-de-f-racine-2-5": ex2_q4(),
    "eclairement-sous-l-eau-dans-un-lac": ex3_enonce(),
    "eclairement-a-0-et-10-metres-de-profondeur": ex3_q1(),
    "eclairement-decroissant-tangente-de-pente-moins-15": ex3_q2(),
    "suite-geometrique-de-raison-exponentielle-moins-0-15": ex3_q3(),
    "seuil-de-5-pour-cent-a-19-et-20-metres": ex3_q4(),
    "batterie-de-telephone-chargee-a-20-pour-cent": ex4_enonce(),
    "courbe-de-charge-de-la-batterie": ex4_q1(),
    "vitesse-de-charge-f-prime-positive": ex4_q2(),
    "tangente-a-l-origine-y-egal-4t-plus-20": ex4_q3(),
    "charge-manquante-divisee-par-e-toutes-les-20-minutes": ex4_q4(),
    "seuil-de-90-pour-cent-atteint-en-42-minutes": ex4_q5(),
    "carte-exercices-exponentielle-premiere": carte(),
}
