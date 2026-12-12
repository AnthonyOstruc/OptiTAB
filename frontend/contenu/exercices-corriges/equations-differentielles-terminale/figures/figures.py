# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les équations différentielles : Terminale ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/equations-differentielles-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Chaque courbe est tracée point par point à partir des données ci-dessous ;
les courbes « en gris » d'une famille sont des solutions exactes de
l'équation (une valeur de C par courbe, écrite dans la légende) ; le champ de
directions donne, en chaque point, la pente de l'équation ; la truite, la
barre des altitudes et les flèches des forces sont à l'échelle. Les classes
Schema et Repere gardent la trace de ce qu'elles dessinent : ../verifier.py
relit ces données, recalcule tout avec sympy et compare à la page.

La page a 4 exercices : ex1_* (y′ = ay et y′ = ay + b), ex2_* (second membre
affine), ex3_* (croissance d'une truite) et ex4_* (type bac : chute d'un
parachutiste).
"""
import math
import re
from fractions import Fraction as F

PETIT = r"\fontsize{9}{11}\selectfont"
TXT = r"\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{9}{10}\selectfont"
SANS = r"\otRegular\fontsize{9.5}{12}\selectfont"
NAVY, VERT, ROUGE, ORANGE, GRIS = "otNavy", "otGreenDark", "otRed", "otOrange!85!black", "otMuted"
FAMILLE = "otMuted!75, line width=0.8pt"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_F = (3, -5)                 # f(x) = 3e^{-5x}, solution de (E1) : y' + 5y = 0
EX1_E2 = (-4, 10)               # (E2) : y' = -4y + 10
EX1_G0 = 0                      # g(0) = 0
EX1_E3 = (3, 2, 8)              # (E3) : 3y' + 2y = 8
EX2_E = (2, 6, 1)               # (E) : y' + 2y = 6x + 1
EX2_F0 = 1                      # f(0) = 1
EX3_K, EX3_LMAX, EX3_L0 = F(1, 4), 64, 4      # L'(t) = 0,25(64 - L(t)), L(0) = 4
EX3_T, EX3_SEUIL = 4, 50                       # L(4), puis L(t) > 50
EX4_G, EX4_K = 10, F(1, 5)                     # v'(t) = 10 - 0,2v(t), v(0) = 0
EX4_SEUIL, EX4_T, EX4_ALT, EX4_OUV = 45, 15, 1500, 1000

# Valeurs qui en découlent (refaites indépendamment par verifier.py)
C2 = F(-EX1_E2[1], EX1_E2[0])                  # solution constante de (E2) : 2,5
A3, B3 = F(-EX1_E3[1], EX1_E3[0]), F(EX1_E3[2], EX1_E3[0])
C3 = -B3 / A3                                  # solution constante de (E3) : 4
M2 = F(EX2_E[1], EX2_E[0])                     # u(x) = mx + p
P2 = (EX2_E[2] - M2) / EX2_E[0]
CF2 = EX2_F0 - P2                              # f = C e^{-2x} + u, f(0) = 1
CL = EX3_L0 - EX3_LMAX                         # L = 64 + C e^{-t/4}
VL = F(EX4_G) / EX4_K                          # vitesse limite


def f_ex1(x):
    return EX1_F[0] * math.exp(EX1_F[1] * x)


def g_ex1(x):
    return float(C2) + (EX1_G0 - float(C2)) * math.exp(EX1_E2[0] * x)


def u_ex2(x):
    return float(M2) * x + float(P2)


def f_ex2(x):
    return float(CF2) * math.exp(-EX2_E[0] * x) + u_ex2(x)


def L_ex3(t):
    return EX3_LMAX + CL * math.exp(-float(EX3_K) * t)


def v_ex4(t):
    return float(VL) - float(VL) * math.exp(-float(EX4_K) * t)


def d_ex4(T):
    """Distance parcourue de 0 à T : intégrale de v."""
    return float(VL) * T + float(VL) / float(EX4_K) * (math.exp(-float(EX4_K) * T) - 1)


T_EX3 = 4 * math.log(F(60, 14))                # L(t) = 50 ⟺ t = 4 ln(30/7)
T_EX4 = math.log(10) / float(EX4_K)            # v(t) = 45 ⟺ t = 5 ln 10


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
# Repère qui pose ses étiquettes à des places libres (repris de la page des identités remarquables)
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
        autres = ", xlabel={$t$}" if var == "t" else ""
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


def famille(r, gen, Cs, a, b):
    """Courbes grises de la famille gen(C, x), une par valeur de C."""
    for C in Cs:
        r.courbe(lambda v, C=C: gen(C, v), a, b, FAMILLE, marge=0.02 * (r.y1 - r.y0))


def liste_c(Cs):
    return ", ".join(f"${nb(C)}$" for C in Cs)


# ---------------------------------------------------------------------------
# Exercice 1 : y' = ay et y' = ay + b
# ---------------------------------------------------------------------------
def ex1_enonce():
    s = Schema()
    W, H, G = 4.1, 1.3, 0.5
    boites = [((0, H + 0.55), r"\textbf{1.} Écrire l’équation", r"sous la forme $y' = ay + b$"),
              ((W + G, H + 0.55), r"\textbf{2.} Solution constante :", r"$y = c$ avec $ac + b = 0$"),
              ((W + G, 0), r"\textbf{3.} Ajouter les solutions", r"$C\mathrm{e}^{ax}$ de $y' = ay$"),
              ((0, 0), r"\textbf{4.} La condition", r"initiale donne $C$")]
    for (x0, y0), l1, l2 in boites:
        s.boite(x0, y0, x0 + W, y0 + H)
        s.noeud(x0 + W / 2, y0 + H / 2, rf"{l1}\\{l2}", police=SANS, extra=", align=center")
    yh = H + 0.55 + H / 2
    s.fleche((W + 0.08, yh), (W + G - 0.08, yh), NAVY)
    s.fleche((W + G + W / 2, H + 0.47), (W + G + W / 2, H + 0.08), NAVY)
    s.fleche((W + G - 0.08, H / 2), (W + 0.08, H / 2), NAVY)
    s.noeud(W + G / 2, -0.32, r"$a$ et $b$ réels, $a \neq 0$ ; $C$ réel quelconque.", "north", police=SANS)
    return garde("methode-resoudre-equation-differentielle-y-prime-egal-ay-plus-b", s)


def gen_e1(C, x):
    return C * math.exp(EX1_F[1] * x)


FAM_Q1 = (-2, -1, 1, 2)
FAM_Q2 = (-2, -1, 1, 2)


def ex1_q1():
    r = Repere(-0.03, 1.3, -2.6, 3.6, [F(1, 2), 1], [-2, -1, 1, 2, 3], w=7.0, h=5.2)
    famille(r, gen_e1, FAM_Q1, 0, 1.27)
    r.courbe(f_ex1, 0, 1.27, "courbe")
    r.pnt(0, EX1_F[0], NAVY)
    r.etiquette(0, EX1_F[0], rf"$(0\,;{EX1_F[0]})$", NAVY, ("west", "south west", "north east"))
    r.sur_courbe(f_ex1, [F(k, 50) for k in range(12, 30)], rf"$y = {EX1_F[0]}\mathrm{{e}}^{{{EX1_F[1]}x}}$", NAVY, ("south west", "west"))
    r.graduations(sauf_y=(3,))
    r.legende([(rf"en gris : $x \mapsto C\mathrm{{e}}^{{{EX1_F[1]}x}}$ pour $C =$ {liste_c(FAM_Q1)}", GRIS)], decale=14)
    return figure("solutions-y-prime-plus-5y-egal-0-famille-c-e-moins-5x", r,
                  fonctions=["3*exp(-5*x)"], familles=[("E1", FAM_Q1)], points=[(0, 3)], droites=[])


def gen_e2(C, x):
    return C * math.exp(EX1_E2[0] * x) + float(C2)


def ex1_q2():
    r = Repere(-0.22, 1.15, -0.8, 4.8, [F(1, 2), 1], [1, 2, 3, 4], w=7.0, h=5.2)
    famille(r, gen_e2, FAM_Q2, -0.22, 1.12)
    r.horiz(C2, "otGreenDark, line width=1.35pt", -0.22, 1.12)
    r.etiquette(F(9, 10), C2, rf"$y = {nb(C2)}$", VERT, ("south", "north", "south west"))
    r.graduations()
    r.legende([(rf"en gris : $x \mapsto C\mathrm{{e}}^{{{EX1_E2[0]}x}} + {nb(C2)}$ pour $C =$ {liste_c(FAM_Q2)}", GRIS),
               ("en vert : la solution constante, pour $C = 0$", VERT)], decale=14)
    return figure("solutions-y-prime-egal-moins-4y-plus-10-solution-constante-2-5", r,
                  fonctions=[], familles=[("E2", FAM_Q2)], points=[], droites=[C2])


def ex1_q3():
    r = Repere(-0.2, 1.6, -1.3, 3.3, [F(1, 2), 1, F(3, 2)], [-1, 1, 2, 3], w=7.0, h=5.2)
    r.horiz(C2, "asymptote", -0.2, 1.58)
    r.courbe(g_ex1, -0.08, 1.56, "courbe")
    r.pnt(0, EX1_G0, NAVY)
    r.etiquette(0, EX1_G0, rf"$(0\,;{EX1_G0})$", NAVY, ("north west", "south east", "north east"))
    r.etiquette(F(6, 5), C2, rf"$y = {nb(C2)}$", ROUGE, ("south", "north"))
    r.etiquette(F(1, 4), g_ex1(0.25), r"$y = g(x)$", NAVY, ("north west", "west", "south east"))
    r.graduations()
    return figure("solution-g-de-y-prime-egal-moins-4y-plus-10-avec-g-de-0-egal-0", r,
                  fonctions=["5/2 - 5/2*exp(-4*x)"], familles=[], points=[(0, 0)], droites=[C2])


def ex1_q4():
    s = Schema()
    W, H, X0 = 4.6, 0.9, 0.0
    lignes = [r"$3y' + 2y = 8$", r"$3y' = -2y + 8$", r"$y' = -\dfrac{2}{3}y + \dfrac{8}{3}$"]
    notes = [r"on isole $3y'$", r"on divise par $3$"]
    ys = [3.5, 1.95, 0.0]
    hs = [H, H, 1.25]
    for y0, h, txt in zip(ys, hs, lignes):
        s.boite(X0, y0, X0 + W, y0 + h)
        s.noeud(X0 + W / 2, y0 + h / 2, txt)
    for (ya, yb), note in zip(((ys[0], ys[1] + hs[1]), (ys[1], ys[2] + hs[2])), notes):
        s.fleche((X0 + W / 2, ya - 0.06), (X0 + W / 2, yb + 0.06), NAVY)
        s.noeud(X0 + W / 2 + 0.2, (ya + yb) / 2, note, "west", coul=GRIS, police=SANS)
    s.noeud(X0 + W + 0.35, 0.95, rf"$a = {nb(A3)}$", "west")
    s.noeud(X0 + W + 0.35, 0.3, rf"$b = {nb(B3)}$", "west")
    s.noeud(X0, -0.3, rf"Solution constante : $-\dfrac{{b}}{{a}} = {nb(C3)}$.", "north west", police=SANS)
    s.mesures["coefficients"] = (A3, B3, C3)
    return garde("ecrire-3y-prime-plus-2y-egal-8-sous-la-forme-y-prime-egal-ay-plus-b", s)


# ---------------------------------------------------------------------------
# Exercice 2 : second membre affine
# ---------------------------------------------------------------------------
def pente_e(x, y):
    return EX2_E[1] * x + EX2_E[2] - EX2_E[0] * y


def ex2_enonce():
    r = Repere(-1.2, 2.7, -3.4, 8.6, [-1, 1, 2], [-2, 2, 4, 6, 8], w=6.9, h=5.6)
    r.graduations()
    xs = [F(-1) + F(1, 4) * i for i in range(15)]
    ys = [F(-3) + F(3, 4) * j for j in range(16)]
    r.champ(pente_e, [float(v) for v in xs], [float(v) for v in ys], L=0.3)
    r.legende([(r"En chaque point $M(x\,;y)$, le segment a pour pente", GRIS),
               (r"$6x + 1 - 2y$ : la direction de la tangente", GRIS),
               (r"à la solution qui passe par $M$.", GRIS)], decale=14)
    return figure("champ-de-directions-equation-differentielle-y-prime-plus-2y-egal-6x-plus-1", r,
                  fonctions=[], familles=[], points=[], droites=[], pente="6*x + 1 - 2*y")


def ex2_q1():
    s = Schema()
    x0, lc, lt, h = 0.0, 2.75, 2.95, 0.8
    colonnes = [r"coefficient de $x$", "constante"]
    lignes_ = [(r"$u'(x) + 2u(x)$", [r"$2m$", r"$m + 2p$"]), (r"$6x + 1$", [r"$6$", r"$1$"])]
    y = 0.0
    s.t.append(rf"\draw[otNavy, line width=0.8pt, fill=otSky] ({f3(x0)},{f3(y)}) rectangle ({f3(x0 + lt)},{f3(y - h)});")
    for j, c in enumerate(colonnes):
        xa = x0 + lt + j * lc
        s.t.append(rf"\draw[otNavy, line width=0.8pt, fill=otSky] ({f3(xa)},{f3(y)}) rectangle ({f3(xa + lc)},{f3(y - h)});")
        s.noeud(xa + lc / 2, y - h / 2, c, police=SANS)
    cases = []
    for i, (tete, vals) in enumerate(lignes_):
        ya = y - (i + 1) * h
        s.t.append(rf"\draw[otNavy, line width=0.8pt, fill=otSky] ({f3(x0)},{f3(ya)}) rectangle ({f3(x0 + lt)},{f3(ya - h)});")
        s.noeud(x0 + lt / 2, ya - h / 2, tete)
        for j, v in enumerate(vals):
            xa = x0 + lt + j * lc
            fond = "otOrange!22" if j == 0 else "otGreen!22"
            s.t.append(rf"\draw[otNavy, line width=0.8pt, fill={fond}] ({f3(xa)},{f3(ya)}) rectangle ({f3(xa + lc)},{f3(ya - h)});")
            s.noeud(xa + lc / 2, ya - h / 2, v)
        cases.append((tete, vals))
    yb = y - 3 * h
    s.noeud(x0 + lt + lc / 2, yb - 0.25, r"$2m = 6$", "north", coul=ORANGE)
    s.noeud(x0 + lt + lc / 2, yb - 0.85, rf"$m = {nb(M2)}$", "north", coul=ORANGE)
    s.noeud(x0 + lt + 1.5 * lc, yb - 0.25, r"$m + 2p = 1$", "north", coul=VERT)
    s.noeud(x0 + lt + 1.5 * lc, yb - 0.85, rf"$p = {nb(P2)}$", "north", coul=VERT)
    s.noeud(x0 + lt / 2, yb - 0.55, "on identifie :", "north", coul=GRIS, police=SANS)
    s.mesures["tableau"] = cases
    return garde("identifier-les-coefficients-m-et-p-solution-particuliere-affine", s)


def gen_e(C, x):
    return C * math.exp(-EX2_E[0] * x) + u_ex2(x)


FAM_EX2 = (-2, -1, 1, 3)


def ex2_q2():
    r = Repere(-0.7, 2.5, -4.6, 8.4, [1, 2], [-4, -2, 2, 4, 6, 8], w=7.0, h=5.6)
    famille(r, gen_e, FAM_EX2, -0.7, 2.45)
    r.courbe(u_ex2, -0.7, 2.45, "otGreenDark, line width=1.35pt", marge=0.05)
    r.etiquette(F(21, 10), u_ex2(2.1), rf"$y = {nb(M2)}x - {nb(-P2)}$", VERT, ("north west", "west", "south east"))
    r.graduations()
    r.legende([(rf"en gris : $x \mapsto C\mathrm{{e}}^{{-2x}} + {nb(M2)}x - {nb(-P2)}$ pour $C =$ {liste_c(FAM_EX2)}", GRIS),
               (r"en vert : la solution particulière $u$, pour $C = 0$", VERT)], decale=14)
    return figure("solutions-de-y-prime-plus-2y-egal-6x-plus-1-famille-et-droite-y-egal-3x-moins-1", r,
                  fonctions=["3*x - 1"], familles=[("E", FAM_EX2)], points=[], droites=[])


def ex2_q3():
    r = Repere(-0.7, 2.5, -2.6, 8.4, [1, 2], [-2, 2, 4, 6, 8], w=7.0, h=5.6)
    r.courbe(f_ex2, -0.7, 2.45, "courbe", marge=0.05)
    r.pnt(0, EX2_F0, NAVY)
    r.etiquette(0, EX2_F0, rf"$(0\,;{EX2_F0})$", NAVY, ("south west", "north west", "south east", "west"))
    r.etiquette(F(19, 10), f_ex2(1.9), r"$y = f(x)$", NAVY, ("north west", "west", "south east"))
    r.graduations()
    return figure("solution-f-de-y-prime-plus-2y-egal-6x-plus-1-passant-par-0-1", r,
                  fonctions=["2*exp(-2*x) + 3*x - 1"], familles=[], points=[(0, 1)], droites=[])


ECARTS_EX2 = (0, F(1, 2), 1)


def ex2_q4():
    r = Repere(-0.4, 2.5, -2.6, 8.4, [1, 2], [-2, 2, 4, 6, 8], w=7.0, h=5.6)
    r.courbe(u_ex2, -0.4, 2.45, "otGreenDark, line width=1.2pt, dash pattern=on 4pt off 2.5pt", marge=0.05)
    r.courbe(f_ex2, -0.4, 2.45, "courbe", marge=0.05)
    for xv in ECARTS_EX2:
        r.seg(xv, u_ex2(float(xv)), xv, f_ex2(float(xv)), "otOrange!85!black, line width=1.1pt, {Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}")
    r.etiquette(F(21, 10), f_ex2(2.1), r"$\mathcal{C}$", NAVY, ("north west", "west"))
    r.etiquette(F(22, 10), u_ex2(2.2), r"$D$", VERT, ("south east", "east", "north west"))
    r.graduations()
    r.legende([(r"en orange : l’écart $f(x) - (3x - 1) = 2\mathrm{e}^{-2x} > 0$", ORANGE)], decale=14)
    return figure("position-de-la-courbe-de-f-et-de-la-droite-y-egal-3x-moins-1", r,
                  fonctions=["2*exp(-2*x) + 3*x - 1", "3*x - 1"], familles=[], points=[], droites=[], ecarts=ECARTS_EX2)


# ---------------------------------------------------------------------------
# Exercice 3 : croissance d'une truite
# ---------------------------------------------------------------------------
ECH_TRUITE = 0.11   # cm du dessin par cm de truite


def truite(s, x0, y0, L, style, remplir=None):
    """Truite tournée vers la droite, queue en x0, museau en x0 + L (cm du dessin)."""
    def P(u, v):
        return f"({f3(x0 + u * L)},{f3(y0 + v * L)})"
    chemin = (f"{P(0.17, 0.035)} .. controls {P(0.36, 0.2)} and {P(0.76, 0.19)} .. {P(1, 0.0)}"
              f" .. controls {P(0.76, -0.15)} and {P(0.36, -0.13)} .. {P(0.17, -0.035)}"
              f" -- {P(0.0, -0.15)} -- {P(0.06, 0.0)} -- {P(0.0, 0.15)} -- cycle")
    s.t.append(rf"\draw[{style}{', fill=' + remplir if remplir else ''}] {chemin};")
    s.t.append(rf"\fill[otNavy] {P(0.87, 0.04)} circle ({max(0.012 * L, 0.018):.3f});")
    return x0, x0 + L


def regle(s, y, maxi=70, pas=10):
    k = ECH_TRUITE
    s.trait([(0, y), (maxi * k, y)], "otMuted, line width=0.8pt")
    for v in range(0, maxi + 1, 5):
        h = 0.16 if v % pas == 0 else 0.09
        s.trait([(v * k, y), (v * k, y - h)], "otMuted, line width=0.6pt")
        if v % pas == 0:
            s.noeud(v * k, y - 0.2, f"${v}$", "north", coul=GRIS, police=GRAD)
    s.noeud(maxi * k + 0.15, y, "cm", "west", coul=GRIS, police=SANS)


def ex3_enonce():
    s = Schema()
    k = ECH_TRUITE
    regle(s, 0.0)
    xa, xb = truite(s, 0, 2.05, EX3_LMAX * k, "otNavy, line width=0.9pt, dash pattern=on 4pt off 2.5pt")
    xc, xd = truite(s, 0, 0.42, EX3_L0 * k, "otNavy, line width=0.6pt", "otNavy!45")
    s.noeud((xa + xb) / 2, 2.05 + 0.17 * (xb - xa) + 0.12, rf"taille maximale : ${EX3_LMAX}$ cm", "south", coul=NAVY, police=SANS)
    s.fleche((1.35, 0.62), (xd + 0.08, 0.47), NAVY, 0.7)
    s.noeud(1.42, 0.62, rf"à la mise en bassin : ${EX3_L0}$ cm", "west", coul=NAVY, police=SANS)
    s.mesures["truites"] = [(xb - xa, EX3_LMAX), (xd - xc, EX3_L0)]
    s.mesures["echelle"] = k
    return garde("truite-de-4-cm-a-la-mise-en-bassin-taille-maximale-64-cm-regle", s)


def ex3_q1():
    s = Schema()
    k = ECH_TRUITE
    LT = 40   # une longueur quelconque L(t), pour illustrer
    y0, h = 0.0, 0.55
    s.t.append(rf"\fill[otNavy!30] (0,{f3(y0)}) rectangle ({f3(LT * k)},{f3(y0 + h)});")
    s.t.append(rf"\fill[pattern=north east lines, pattern color=otOrange] ({f3(LT * k)},{f3(y0)}) rectangle ({f3(EX3_LMAX * k)},{f3(y0 + h)});")
    s.t.append(rf"\draw[otNavy, line width=0.9pt] (0,{f3(y0)}) rectangle ({f3(EX3_LMAX * k)},{f3(y0 + h)});")
    s.trait([(LT * k, y0), (LT * k, y0 + h)], "otNavy, line width=0.9pt")
    s.t.append(rf"\draw[decorate, decoration={{brace, amplitude=5pt}}, otNavy, line width=0.8pt] (0,{f3(y0 + h + 0.1)}) -- ({f3(LT * k)},{f3(y0 + h + 0.1)});")
    s.noeud(LT * k / 2, y0 + h + 0.32, r"déjà grandi : $L(t)$", "south", coul=NAVY, police=SANS)
    s.t.append(rf"\draw[decorate, decoration={{brace, amplitude=5pt, mirror}}, otOrange!85!black, line width=0.8pt] ({f3(LT * k)},{f3(y0 - 0.1)}) -- ({f3(EX3_LMAX * k)},{f3(y0 - 0.1)});")
    s.noeud((LT + EX3_LMAX) * k / 2, y0 - 0.32, r"reste à grandir : $64 - L(t)$", "north", coul=ORANGE, police=SANS)
    s.noeud(EX3_LMAX * k + 0.1, y0 + h / 2, rf"${EX3_LMAX}$ cm", "west", coul=NAVY)
    s.noeud(0, -1.1, r"$L'(t) = 0{,}25\,(64 - L(t)) = -0{,}25\,L(t) + 16$", "north west")
    s.mesures["barre"] = (EX3_LMAX * k, k)
    return garde("vitesse-de-croissance-proportionnelle-a-ce-qui-reste-a-grandir-64-moins-l", s)


def gen_l(C, t):
    return C * math.exp(-float(EX3_K) * t) + EX3_LMAX


FAM_EX3 = (-40, -20, 20, 40)


def ex3_q2():
    r = Repere(-1.2, 21, -8, 112, [5, 10, 15, 20], [20, 40, 60, 80, 100], w=7.2, h=5.6, var="t")
    famille(r, gen_l, FAM_EX3, 0, 20.5)
    r.horiz(EX3_LMAX, "otGreenDark, line width=1.35pt", 0, 20.5)
    r.courbe(L_ex3, 0, 20.5, "courbe")
    r.pnt(0, EX3_L0, NAVY)
    r.etiquette(0, EX3_L0, rf"$(0\,;{EX3_L0})$", NAVY, ("south east", "west", "north west", "east"))
    r.etiquette(F(33, 2), EX3_LMAX, rf"$y = {EX3_LMAX}$", VERT, ("south", "north"))
    r.etiquette(F(9, 2), L_ex3(4.5), r"$y = L(t)$", NAVY, ("north west", "west", "south east"))
    r.graduations()
    r.legende([(rf"en gris : $t \mapsto C\mathrm{{e}}^{{-0{{,}}25t}} + {EX3_LMAX}$ pour $C =$ {liste_c(FAM_EX3)}", GRIS)], decale=14)
    return figure("solutions-de-y-prime-egal-moins-0-25y-plus-16-et-courbe-de-l", r,
                  fonctions=["64 - 60*exp(-t/4)"], familles=[("L", FAM_EX3)], points=[(0, 4)], droites=[EX3_LMAX])


def ex3_q3():
    r = Repere(-1.2, 21, -8, 78, [5, 10, 15, 20], [10, 20, 30, 40, 50, 60, 70], w=7.2, h=5.6, var="t")
    r.horiz(EX3_LMAX, "asymptote", 0, 20.5)
    r.courbe(L_ex3, 0, 20.5, "courbe")
    yv = L_ex3(EX3_T)
    r.guides(EX3_T, yv)
    r.pnt(EX3_T, yv, NAVY)
    r.etiquette(EX3_T, yv, rf"$(4\,;{arr(yv, 1)})$", NAVY, ("south east", "east", "north west"))
    r.etiquette(F(33, 2), EX3_LMAX, rf"$y = {EX3_LMAX}$", ROUGE, ("south", "north"))
    r.etiquette(F(25, 2), L_ex3(12.5), r"$y = L(t)$", NAVY, ("north west", "north", "south east"))
    r.graduations(sauf_x=(5,), sauf_y=(40,))
    r.etiquette(EX3_T, 0, f"${EX3_T}$", NAVY, ("north",), d=0.13, pt=9, loin=False)
    return figure("longueur-de-la-truite-au-bout-de-4-ans-et-limite-64-cm", r,
                  fonctions=["64 - 60*exp(-t/4)"], familles=[], points=[(EX3_T, yv)], droites=[EX3_LMAX], arrondis={yv: 1})


def ex3_q4():
    r = Repere(-1.2, 21, -8, 78, [5, 10, 15, 20], [10, 20, 30, 40, 60, 70], w=7.2, h=5.6, var="t")
    r.horiz(EX3_LMAX, "asymptote", 0, 20.5)
    r.horiz(EX3_SEUIL, "otGreenDark, line width=1.1pt", 0, 20.5)
    r.courbe(L_ex3, 0, 20.5, "courbe")
    r.guidev(T_EX3, EX3_SEUIL)
    r.pnt(T_EX3, EX3_SEUIL, VERT)
    r.etiquette(T_EX3, 0, rf"${arr(T_EX3, 2)}$", VERT, ("north",), d=0.13, pt=9, loin=False)
    r.etiquette(F(33, 2), EX3_SEUIL, rf"$y = {EX3_SEUIL}$", VERT, ("south", "north"))
    r.etiquette(F(33, 2), EX3_LMAX, rf"$y = {EX3_LMAX}$", ROUGE, ("south", "north"))
    r.graduations(sauf_x=(5,))
    r.traits.append(rf"  \sol{{{r4(T_EX3)}}}{{20.5}}")
    return figure("la-truite-depasse-50-cm-au-bout-de-5-82-ans", r,
                  fonctions=["64 - 60*exp(-t/4)"], familles=[], points=[(T_EX3, EX3_SEUIL)], droites=[EX3_LMAX, EX3_SEUIL], arrondis={T_EX3: 2})


# ---------------------------------------------------------------------------
# Exercice 4 : chute d'un parachutiste
# ---------------------------------------------------------------------------
def ex4_enonce():
    s = Schema()
    # le parachutiste, à plat ventre, vu de côté ; G au milieu du buste
    s.t.append(r"\draw[otNavy, line width=1pt, fill=otSky, rotate around={-4:(0,0)}] (0,0) ellipse (0.95 and 0.3);")
    s.t.append(r"\draw[otNavy, line width=1pt, fill=otSky] (1.25,0.06) circle (0.24);")
    for pts in (((0.55, 0.16), (0.88, 0.58), (1.35, 0.7)), ((0.35, 0.18), (0.6, 0.62), (1.05, 0.8)),
                ((-0.8, 0.1), (-1.3, 0.3), (-1.55, 0.72)), ((-0.75, 0.0), (-1.38, 0.1), (-1.75, 0.5))):
        s.trait(list(pts), "otNavy, line width=2.4pt, line cap=round, line join=round")
    s.t.append(r"\fill[otInk] (0,0) circle (1.6pt);")
    s.noeud(-0.09, 0, "$G$", "east", coul="otInk", police=PETIT)
    LP, LF = 1.9, 0.95
    s.trait([(0, 0), (0, -LP)], "otRed, line width=1.5pt, -{Stealth[length=2.8mm]}")
    s.trait([(0, 0), (0, LF)], "otGreenDark, line width=1.5pt, -{Stealth[length=2.8mm]}")
    s.noeud(0.12, -LP + 0.15, r"poids $\vec{P}$", "west", coul=ROUGE, police=SANS)
    s.noeud(-0.12, LF + 0.1, r"frottement de l’air $\vec{f}$", "south", coul=VERT, police=SANS)
    s.trait([(2.65, 0.75), (2.65, -1.6)], "otMuted, line width=1pt, -{Stealth[length=2.6mm]}")
    s.noeud(2.8, -0.45, r"\begin{tabular}{l}sens de la chute,\\vitesse $v(t)$\end{tabular}", "west", coul=GRIS, police=SANS)
    s.mesures["forces"] = {"P": ((0, 0), (0, -LP), "otRed"), "f": ((0, 0), (0, LF), "otGreenDark"), "G": (0, 0)}
    return garde("parachutiste-en-chute-poids-et-frottement-de-l-air-appliques-en-g", s)


def gen_v(C, t):
    return C * math.exp(-float(EX4_K) * t) + float(VL)


FAM_EX4 = (-75, -25, 25)


def ex4_q1():
    r = Repere(-1.4, 26, -32, 92, [5, 10, 15, 20, 25], [-20, 20, 40, 60, 80], w=7.2, h=5.6, var="t")
    famille(r, gen_v, FAM_EX4, 0, 25.5)
    r.horiz(VL, "otGreenDark, line width=1.35pt", 0, 25.5)
    r.courbe(v_ex4, 0, 25.5, "courbe")
    r.pnt(0, 0, NAVY)
    r.etiquette(F(43, 2), VL, rf"$y = {nb(VL)}$", VERT, ("south", "north"))
    r.graduations()
    r.legende([(rf"en gris : $t \mapsto C\mathrm{{e}}^{{-0{{,}}2t}} + {nb(VL)}$ pour $C =$ {liste_c(FAM_EX4)}", GRIS),
               (r"en bleu : la solution $v$, telle que $v(0) = 0$", NAVY)], decale=14)
    return figure("solutions-de-v-prime-egal-10-moins-0-2v-et-vitesse-v-avec-v-de-0-egal-0", r,
                  fonctions=["50 - 50*exp(-t/5)"], familles=[("V", FAM_EX4)], points=[(0, 0)], droites=[VL])


def ex4_q2():
    r = Repere(-1.4, 26, -6, 62, [5, 10, 15, 20, 25], [10, 20, 30, 40, 50], w=7.2, h=5.6, var="t")
    r.horiz(VL, "asymptote", 0, 25.5)
    tau = float(VL) / EX4_G
    r.seg(0, 0, tau, float(VL), "otOrange!85!black, line width=1.1pt")
    r.courbe(v_ex4, 0, 25.5, "courbe")
    r.pnt(tau, float(VL), ORANGE)
    r.etiquette(F(43, 2), VL, rf"$y = {nb(VL)}$", ROUGE, ("south", "north"))
    r.sur_courbe(lambda v: EX4_G * v, [F(k, 4) for k in range(20, 3, -1)], rf"$y = {EX4_G}t$", ORANGE, ("south east", "east", "south west", "north west"))
    r.etiquette(15, v_ex4(15), r"$y = v(t)$", NAVY, ("north", "north west", "south east"))
    r.graduations(sauf_y=(50,))
    return figure("vitesse-du-parachutiste-tangente-y-egal-10t-et-vitesse-limite-50", r,
                  fonctions=["50 - 50*exp(-t/5)"], familles=[], points=[(tau, float(VL))], droites=[VL],
                  tangente=(0, EX4_G))


def ex4_q3():
    r = Repere(-1.4, 26, -6, 62, [5, 10, 15, 20, 25], [10, 20, 30, 40, 50], w=7.2, h=5.6, var="t")
    r.horiz(VL, "asymptote", 0, 25.5)
    r.horiz(EX4_SEUIL, "otGreenDark, line width=1.1pt", 0, 25.5)
    r.courbe(v_ex4, 0, 25.5, "courbe")
    r.guidev(T_EX4, EX4_SEUIL)
    r.pnt(T_EX4, EX4_SEUIL, VERT)
    r.etiquette(T_EX4, 0, rf"${arr(T_EX4, 2)}$", VERT, ("north",), d=0.13, pt=9, loin=False)
    r.etiquette(F(43, 2), EX4_SEUIL, rf"$y = {EX4_SEUIL}$", VERT, ("north", "south"))
    r.etiquette(F(43, 2), VL, rf"$y = {nb(VL)}$", ROUGE, ("south", "north"))
    r.graduations(sauf_x=(10,), sauf_y=(40, 50))
    r.traits.append(rf"  \sol{{{r4(T_EX4)}}}{{25.5}}")
    return figure("la-vitesse-depasse-45-metres-par-seconde-apres-11-51-secondes", r,
                  fonctions=["50 - 50*exp(-t/5)"], familles=[], points=[(T_EX4, EX4_SEUIL)], droites=[VL, EX4_SEUIL], arrondis={T_EX4: 2})


def ex4_q4():
    r = Repere(-1.4, 23, -6, 62, [5, 10, 15, 20], [10, 20, 30, 40, 50], w=7.2, h=5.6, var="t")
    r.entre(v_ex4, lambda t: 0.0, 0, EX4_T, "otGreen", 0.3)
    r.horiz(VL, "asymptote", 0, 22.5)
    r.courbe(v_ex4, 0, 22.5, "courbe")
    r.guidev(EX4_T, v_ex4(EX4_T))
    r.pnt(EX4_T, v_ex4(EX4_T), NAVY)
    dist = d_ex4(EX4_T)
    r.etiquette(F(19, 2), 14, rf"$d(15) \approx {arr(dist, 2)}$", VERT, ("north", "south"))
    r.etiquette(F(39, 2), VL, rf"$y = {nb(VL)}$", ROUGE, ("south", "north"))
    r.sur_courbe(v_ex4, [F(k, 4) for k in range(8, 30)], r"$y = v(t)$", NAVY, ("south east", "east"))
    r.graduations()
    return figure("distance-parcourue-en-15-secondes-aire-sous-la-courbe-de-la-vitesse", r,
                  fonctions=["50 - 50*exp(-t/5)"], familles=[], points=[(EX4_T, v_ex4(EX4_T))], droites=[VL],
                  zone=(0, EX4_T), arrondis={dist: 2})


def ex4_q5():
    s = Schema()
    e = 6.0 / EX4_ALT          # cm par mètre (barre complète)
    dist = d_ex4(EX4_T)
    alt = EX4_ALT - dist
    x0, l = 0.0, 0.55
    s.t.append(rf"\fill[otNavy!12] ({f3(x0)},0) rectangle ({f3(x0 + l)},{f3(alt * e)});")
    s.t.append(rf"\fill[otOrange!30] ({f3(x0)},{f3(alt * e)}) rectangle ({f3(x0 + l)},{f3(EX4_ALT * e)});")
    s.t.append(rf"\draw[otNavy, line width=0.9pt] ({f3(x0)},0) rectangle ({f3(x0 + l)},{f3(EX4_ALT * e)});")
    s.trait([(x0 - 0.35, 0), (x0 + l + 0.35, 0)], "otInk, line width=1.2pt")
    s.noeud(x0 + l / 2, -0.08, "sol", "north", coul=GRIS, police=SANS)
    s.trait([(x0, alt * e), (x0 + l, alt * e)], "otNavy, line width=0.9pt")
    s.trait([(x0 - 0.15, EX4_OUV * e), (x0 + l + 0.15, EX4_OUV * e)], "otRed, line width=1pt, dash pattern=on 3pt off 2pt")
    s.noeud(x0 + l / 2, EX4_ALT * e + 0.06, rf"saut à ${nb(EX4_ALT)}$ m", "south", coul=NAVY, police=SANS)
    s.t.append(rf"\draw[decorate, decoration={{brace, amplitude=5pt, mirror}}, otOrange!85!black, line width=0.8pt] ({f3(x0 - 0.12)},{f3(EX4_ALT * e)}) -- ({f3(x0 - 0.12)},{f3(alt * e)});")
    s.noeud(x0 - 0.35, (EX4_ALT + alt) / 2 * e, rf"$d(15) \approx {arr(dist, 2)}$ m", "east", coul=ORANGE)
    # zoom autour de 1 000 m
    za, zb = 960, 1020
    ez = 3.2 / (zb - za)
    X0, Y0, LZ = 1.75, 1.6, 0.7

    def zy(v):
        return Y0 + (v - za) * ez
    s.t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f3(x0 + l + 0.04)},{f3(za * e)}) -- ({f3(X0)},{f3(Y0)});")
    s.t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f3(x0 + l + 0.04)},{f3(zb * e)}) -- ({f3(X0)},{f3(zy(zb))});")
    s.t.append(rf"\draw[otMuted, line width=0.6pt] ({f3(x0 - 0.04)},{f3(za * e)}) rectangle ({f3(x0 + l + 0.04)},{f3(zb * e)});")
    s.t.append(rf"\fill[otNavy!12] ({f3(X0)},{f3(Y0)}) rectangle ({f3(X0 + LZ)},{f3(zy(alt))});")
    s.t.append(rf"\fill[otOrange!30] ({f3(X0)},{f3(zy(alt))}) rectangle ({f3(X0 + LZ)},{f3(zy(zb))});")
    s.t.append(rf"\draw[otMuted, line width=0.8pt] ({f3(X0)},{f3(Y0)}) rectangle ({f3(X0 + LZ)},{f3(zy(zb))});")
    s.trait([(X0, zy(alt)), (X0 + LZ, zy(alt))], "otNavy, line width=0.9pt")
    s.t.append(rf"\fill[otNavy] ({f3(X0 + LZ / 2)},{f3(zy(alt))}) circle (2pt);")
    s.trait([(X0 - 0.12, zy(EX4_OUV)), (X0 + LZ + 0.12, zy(EX4_OUV))], "otRed, line width=1pt, dash pattern=on 3pt off 2pt")
    xc = X0 + LZ + 0.3
    s.t.append(rf"\draw[cote] ({f3(xc)},{f3(zy(alt))}) -- ({f3(xc)},{f3(zy(EX4_OUV))});")
    s.noeud(xc + 0.08, (zy(alt) + zy(EX4_OUV)) / 2, rf"${arr(EX4_OUV - alt, 2)}$ m", "west", coul=ROUGE)
    s.noeud(xc - 0.1, zy(EX4_OUV) + 0.1, rf"limite : ${nb(EX4_OUV)}$ m", "south west", coul=ROUGE, police=SANS)
    s.noeud(xc - 0.1, zy(alt) - 0.1, rf"au bout de $15$ s :\\${arr(alt, 2)}$ m", "north west", coul=NAVY, police=SANS, extra=", align=left")
    s.noeud(X0 + LZ / 2, zy(zb) + 0.06, "zoom", "south", coul=GRIS, police=SANS)
    s.mesures["barre"] = {"e": e, "alt": alt, "dist": dist, "haut": EX4_ALT * e, "limite": EX4_OUV * e,
                          "zoom": (za, zb, ez, Y0), "trait_alt": alt * e}
    return garde("altitude-du-parachutiste-au-bout-de-15-secondes-sous-1000-metres", s)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Équations différentielles};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"$y' = ay$ et $y' = ay + b$", "Second membre affine", "Croissance d’une truite", "Type bac : parachutiste"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite famille de solutions qui rejoint la solution constante
    x0, y0, w, h = 5.75, 0.6, 2.7, 2.2
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2mm]}}] ({x0},{y0}) -- ({x0 + w + 0.15},{y0});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2mm]}}] ({x0},{y0}) -- ({x0},{y0 + h + 0.15});")
    t.append(rf"\draw[otGreenDark, line width=1.2pt] ({x0},{y0 + 1.3}) -- ({x0 + w},{y0 + 1.3});")
    for C in (-1.2, -0.6, 0.45, 0.85):
        pts = " ".join(f"({x0 + w * i / 40:.3f},{y0 + 1.3 + C * math.exp(-3 * i / 40):.3f})" for i in range(41))
        t.append(rf"\draw[otNavy, line width=1pt] plot[smooth] coordinates {{{pts}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "methode-resoudre-equation-differentielle-y-prime-egal-ay-plus-b": ex1_enonce(),
    "solutions-y-prime-plus-5y-egal-0-famille-c-e-moins-5x": ex1_q1(),
    "solutions-y-prime-egal-moins-4y-plus-10-solution-constante-2-5": ex1_q2(),
    "solution-g-de-y-prime-egal-moins-4y-plus-10-avec-g-de-0-egal-0": ex1_q3(),
    "ecrire-3y-prime-plus-2y-egal-8-sous-la-forme-y-prime-egal-ay-plus-b": ex1_q4(),
    "champ-de-directions-equation-differentielle-y-prime-plus-2y-egal-6x-plus-1": ex2_enonce(),
    "identifier-les-coefficients-m-et-p-solution-particuliere-affine": ex2_q1(),
    "solutions-de-y-prime-plus-2y-egal-6x-plus-1-famille-et-droite-y-egal-3x-moins-1": ex2_q2(),
    "solution-f-de-y-prime-plus-2y-egal-6x-plus-1-passant-par-0-1": ex2_q3(),
    "position-de-la-courbe-de-f-et-de-la-droite-y-egal-3x-moins-1": ex2_q4(),
    "truite-de-4-cm-a-la-mise-en-bassin-taille-maximale-64-cm-regle": ex3_enonce(),
    "vitesse-de-croissance-proportionnelle-a-ce-qui-reste-a-grandir-64-moins-l": ex3_q1(),
    "solutions-de-y-prime-egal-moins-0-25y-plus-16-et-courbe-de-l": ex3_q2(),
    "longueur-de-la-truite-au-bout-de-4-ans-et-limite-64-cm": ex3_q3(),
    "la-truite-depasse-50-cm-au-bout-de-5-82-ans": ex3_q4(),
    "parachutiste-en-chute-poids-et-frottement-de-l-air-appliques-en-g": ex4_enonce(),
    "solutions-de-v-prime-egal-10-moins-0-2v-et-vitesse-v-avec-v-de-0-egal-0": ex4_q1(),
    "vitesse-du-parachutiste-tangente-y-egal-10t-et-vitesse-limite-50": ex4_q2(),
    "la-vitesse-depasse-45-metres-par-seconde-apres-11-51-secondes": ex4_q3(),
    "distance-parcourue-en-15-secondes-aire-sous-la-courbe-de-la-vitesse": ex4_q4(),
    "altitude-du-parachutiste-au-bout-de-15-secondes-sous-1000-metres": ex4_q5(),
    "carte-exercices-equations-differentielles-terminale": carte(),
}
