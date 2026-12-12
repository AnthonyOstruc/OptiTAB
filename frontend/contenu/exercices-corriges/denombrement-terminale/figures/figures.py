# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de dénombrement : Terminale ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/denombrement-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Tous les nombres écrits sur les schémas sont calculés ici à partir des données
ci-dessous (math.comb, math.perm, math.factorial) ; les barres partagées sont
à l'échelle ; la courbe de l'exercice 4 est tracée point par point. Les
classes Schema et Repere gardent la trace de ce qu'elles dessinent :
../verifier.py relit ces données, recompte tout par énumération ou avec sympy
et compare à la page.

La page a 4 exercices : ex1_* (ordre et répétitions dans une playlist),
ex2_* (combinaisons avec conditions : la pizzeria), ex3_* (permutations au
cinéma) et ex4_* (type bac : probabilités sur un jeu de tirage).
"""
import itertools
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
N_CHANSONS, K_REP, K_ARR, K_COMP = 13, 4, 3, 3          # exercice 1
LEGUMES = ("champignons", "poivrons", "oignons", "olives", "artichauts", "aubergines")
VIANDES = ("jambon", "chorizo", "poulet", "merguez", "lardons")
K_PIZZA = 3                                             # exercice 2
AMIS, SIEGES2 = 9, 12                                   # exercice 3
GRILLE = (49, 5, 10)                                    # exercice 4 : 5 numéros parmi 49, 1 numéro chance parmi 10
SEUIL = F(3, 4)


def arr_sci(v, d):
    """Écriture scientifique a × 10^n, a arrondi à d décimales, en LaTeX."""
    e = math.floor(math.log10(abs(v)))
    a = round(v / 10 ** e, d)
    if abs(a) >= 10:
        a, e = a / 10, e + 1
    return f"{a:.{d}f}".replace(".", "{,}") + rf" \times 10^{{{e}}}"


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
# Outils de dessin propres à la page : cases, barres à l'échelle, sièges
# ---------------------------------------------------------------------------
CM_CAR = 0.2      # largeur moyenne d'un caractère du texte des schémas (cm), mesurée sur les images


def esp(n):
    """Entier en LaTeX avec l'espace fine des milliers."""
    s = f"{abs(int(n)):,}".replace(",", r"\,")
    return ("-" if n < 0 else "") + s


def long_texte(texte):
    """Largeur approchée (cm) d'un texte du schéma, formules comprises."""
    s = re.sub(r"\\d?binom\{([^{}]*)\}\{([^{}]*)\}", lambda m: "(" + max(m.group(1), m.group(2), key=len) + ")", texte)
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
    s = s.replace(r"\,", "").replace(r"\ ", " ").replace("{,}", ",")
    s = re.sub(r"\\textsuperscript\{[^{}]*\}", "e", s)
    s = re.sub(r"\\[a-zA-Z]+", "x", s)
    s = re.sub(r"[{}$^_]", "", s)
    return len(s) * CM_CAR


def cases(s, x0, y0, valeurs, l=0.78, h=0.66, sep=0.46, signe=r"$\times$", coul="otNavy", fond="otSky", police=TXT):
    """Une case par choix, avec le nombre de choix dedans et un signe entre deux cases.
    Renvoie les abscisses des centres ; s.mesures['cases'] garde les nombres écrits."""
    centres = []
    for i, v in enumerate(valeurs):
        xa = x0 + i * (l + sep)
        s.t.append(rf"\draw[{coul}, line width=0.9pt, fill={fond}, rounded corners=2.5pt] ({f3(xa)},{f3(y0)}) rectangle ({f3(xa + l)},{f3(y0 + h)});")
        s.noeud(xa + l / 2, y0 + h / 2, f"${v}$", police=police)
        centres.append(xa + l / 2)
        if signe and i < len(valeurs) - 1:
            s.noeud(xa + l + sep / 2, y0 + h / 2, signe, coul="otMuted", police=police)
    s.mesures.setdefault("cases", []).append(list(valeurs))
    return centres


def barre(s, x0, y0, parts, longueur, h=0.62, nom="barre"):
    """Barre partagée à l'échelle : parts = [(valeur, couleur)], longueur = longueur totale en cm.
    s.mesures[nom] = [(valeur, abscisse de début, abscisse de fin)]."""
    total = sum(v for v, _ in parts)
    x, faites = x0, []
    for v, coul in parts:
        lg = longueur * v / total
        s.t.append(rf"\fill[{coul}] ({f3(x)},{f3(y0)}) rectangle ({f3(x + lg)},{f3(y0 + h)});")
        faites.append((v, x, x + lg))
        x += lg
    for _, xa, _ in faites[1:]:
        s.trait([(xa, y0), (xa, y0 + h)], "white, line width=1.4pt")
    s.t.append(rf"\draw[otNavy, line width=0.9pt] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + longueur)},{f3(y0 + h)});")
    s.mesures[nom] = faites
    return faites


def accolade(s, xa, xb, y, texte, dessous=True, coul="otNavy", police=SANS):
    """Accolade horizontale de xa à xb, avec son texte (dessous ou dessus), sur une ou deux lignes."""
    m = ", mirror" if dessous else ""
    s.t.append(rf"\draw[decorate, decoration={{brace, amplitude=5pt{m}}}, {coul}, line width=0.8pt] ({f3(xa)},{f3(y)}) -- ({f3(xb)},{f3(y)});")
    s.noeud((xa + xb) / 2, y + (-0.32 if dessous else 0.32), texte, "north" if dessous else "south", coul=coul, police=police,
            extra=", align=center" if "\\\\" in texte else "")
    s.mesures.setdefault("accolades", []).append((xa, xb, texte))


def siege(s, x, y, occupe=None, l=0.62, coul="otNavy", fond="white"):
    """Fauteuil de cinéma vu de dos : dossier arrondi et assise ; occupe = texte dans le dossier."""
    s.t.append(rf"\draw[{coul}, line width=0.8pt, fill={fond}, rounded corners=3pt] ({f3(x)},{f3(y + 0.18)}) rectangle ({f3(x + l)},{f3(y + 0.18 + l * 0.85)});")
    s.t.append(rf"\draw[{coul}, line width=0.8pt, fill={fond}, rounded corners=1.5pt] ({f3(x - 0.04)},{f3(y)}) rectangle ({f3(x + l + 0.04)},{f3(y + 0.2)});")
    if occupe is not None:
        s.noeud(x + l / 2, y + 0.18 + l * 0.425, occupe, police=SANS, coul=coul)


# ---------------------------------------------------------------------------
# Exercice 1 : ordre et répétitions dans une playlist
# ---------------------------------------------------------------------------
def ex1_enonce():
    """Arbre de décision : l'ordre compte-t-il ? un élément peut-il revenir ?"""
    s = Schema()

    def boite(xc, y0, w, h, lignes, fond="otSky", trait="otNavy"):
        s.boite(xc - w / 2, y0, xc + w / 2, y0 + h, fond, trait)
        s.noeud(xc, y0 + h / 2, r"\\".join(lignes), police=SANS, extra=", align=center")
        s.mesures.setdefault("boites", []).append((xc - w / 2, xc + w / 2, y0, y0 + h, lignes[0]))

    def fleche(a, b, texte):
        s.fleche(a, b, NAVY)
        s.mesures.setdefault("fleches", []).append((texte, a, b))
        xm, ym = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        droite = b[0] > a[0]
        s.noeud(xm + (0.2 if droite else -0.2), ym + 0.08, texte, "west" if droite else "east", coul=VERT if texte == "oui" else ROUGE, police=SANS)

    LF, HF, G = 2.8, 1.9, 0.25                # feuilles : largeur, hauteur, écart
    xa_, xb_, xc_ = LF / 2, LF * 1.5 + G, LF * 2.5 + 2 * G
    GR = r"\fontsize{12.5}{17}\selectfont"     # formules des feuilles, en plus grand
    boite(xa_, 0, LF, HF, [r"\textbf{$k$-uplets}", GR + r"$n^k$"], "otGreen!14", VERT)
    boite(xb_, 0, LF, HF, [r"\textbf{Arrangements}", GR + r"$\dfrac{n!}{(n - k)!}$", r"si $k = n$ : $n!$"], "otGreen!14", VERT)
    boite(xc_, 0, LF, HF, [r"\textbf{Combinaisons}", GR + r"$\dbinom{n}{k}$"], "otGreen!14", VERT)
    x2 = (xa_ + xb_) / 2
    boite(x2, 2.75, 5.4, 0.62, [r"Un élément peut-il revenir ?"])
    x1 = (x2 + xc_) / 2
    boite(x1, 4.15, 4.2, 0.62, [r"L’ordre compte-t-il ?"])
    boite(x1, 5.55, 5.7, 0.62, [r"On choisit $k$ éléments parmi $n$"])
    s.fleche((x1, 5.51), (x1, 4.81), NAVY)
    fleche((x1 - 0.7, 4.11), (x2 + 0.7, 3.41), "oui")
    fleche((x1 + 0.7, 4.11), (xc_, HF + 0.06), "non")
    fleche((x2 - 0.8, 2.71), (xa_, HF + 0.06), "oui")
    fleche((x2 + 0.8, 2.71), (xb_, HF + 0.06), "non")
    s.mesures["feuilles"] = ["n^k", "n!/(n-k)!", "binom(n,k)"]
    return garde("methode-choisir-k-uplet-arrangement-permutation-ou-combinaison", s)


def rangs(s, centres, y, debut=1):
    for i, xc in enumerate(centres):
        s.noeud(xc, y, rf"{i + debut}\textsuperscript{{{'re' if i + debut == 1 else 'e'}}}", "south", coul=GRIS, police=SANS)


def ex1_q1():
    s = Schema()
    centres = cases(s, 0, 0, [N_CHANSONS] * K_REP)
    rangs(s, centres, 0.74)
    s.noeud(centres[-1] + 0.62, 0.33, "rang de la chanson", "west", coul=GRIS, police=SANS)
    s.noeud(0, -0.2, rf"une chanson peut revenir : ${N_CHANSONS}$ choix à chaque rang", "north west", coul=GRIS, police=SANS)
    s.noeud(0, -0.74, "$" + r" \times ".join([str(N_CHANSONS)] * K_REP) + rf" = {N_CHANSONS}^{K_REP} = {esp(N_CHANSONS ** K_REP)}$", "north west")
    s.mesures["resultat"] = N_CHANSONS ** K_REP
    return garde("playlist-suites-de-4-chansons-avec-repetitions-13-puissance-4", s)


def ex1_q2():
    s = Schema()
    l = 0.56
    vals = list(range(N_CHANSONS, 0, -1))
    centres = cases(s, 0, 0, vals, l=l, h=0.6, sep=0.0, signe=None, police=PETIT)
    s.noeud(centres[0], 0.68, r"1\textsuperscript{re}", "south", coul=GRIS, police=SANS)
    s.noeud(centres[-1], 0.68, rf"{N_CHANSONS}\textsuperscript{{e}}", "south", coul=GRIS, police=SANS)
    s.fleche((centres[0] + 0.45, 0.86), (centres[-1] - 0.45, 0.86), "otMuted", 0.7)
    s.noeud(centres[0] - l / 2, -0.2, "chansons encore possibles à chaque rang", "north west", coul=GRIS, police=SANS)
    s.noeud(centres[0] - l / 2, -0.75, rf"${N_CHANSONS} \times {N_CHANSONS - 1} \times \dots \times 1 = {N_CHANSONS}! = {esp(math.factorial(N_CHANSONS))}$", "north west")
    s.mesures["resultat"] = math.factorial(N_CHANSONS)
    return garde("ordre-des-13-chansons-permutation-13-factorielle", s)


def ex1_q3():
    s = Schema()
    vals = [N_CHANSONS - i for i in range(K_ARR)]
    centres = cases(s, 0, 0, vals)
    rangs(s, centres, 0.74)
    res = math.perm(N_CHANSONS, K_ARR)
    s.noeud(centres[-1] + 0.62, 0.33, "rang de la chanson", "west", coul=GRIS, police=SANS)
    s.noeud(0, -0.2, "une chanson de moins à chaque rang", "north west", coul=GRIS, police=SANS)
    s.noeud(0, -0.74, "$" + r" \times ".join(str(v) for v in vals) + rf" = {esp(res)}$", "north west")
    s.mesures["resultat"] = res
    return garde("trois-premieres-chansons-arrangement-13-fois-12-fois-11", s)


def ex1_q4():
    s = Schema()
    lettres = "ABC"
    s.boite(0, 1.25, 3.2, 2.55, "otGreen!14", VERT)
    s.noeud(1.6, 2.22, rf"${K_COMP}$ favorites", police=SANS, coul=VERT)
    s.noeud(1.6, 1.6, r"$\{A,\ B,\ C\}$", coul=VERT)
    ordres = ["".join(p) for p in itertools.permutations(lettres)]
    x0, y0, lb = 4.05, 3.2, 1.3
    for i, o in enumerate(ordres):
        col, lig = i % 2, i // 2
        xa, ya = x0 + col * 1.5, y0 - (lig + 1) * 0.78
        s.boite(xa, ya, xa + lb, ya + 0.58)
        s.noeud(xa + lb / 2, ya + 0.29, "$" + r"\ ".join(o) + "$")
    s.fleche((3.3, 1.9), (3.93, 1.9), NAVY)
    xb = x0 + 1.5 + lb + 0.15
    s.t.append(rf"\draw[decorate, decoration={{brace, amplitude=6pt}}, otNavy, line width=0.8pt] ({f3(xb)},{f3(y0 - 0.06)}) -- ({f3(xb)},{f3(y0 - 3 * 0.78 - 0.14)});")
    s.noeud(xb + 0.32, y0 - 1.25, rf"${K_COMP}! = {math.factorial(K_COMP)}$" + r"\\ordres", "west", police=SANS, extra=", align=left")
    s.noeud(0, 0.62, r"$A$, $B$, $C$ : trois chansons de la playlist", "north west", coul=GRIS, police=SANS)
    s.noeud(0, 0.05, rf"${esp(math.comb(N_CHANSONS, K_COMP))}$ choix $\times$ ${math.factorial(K_COMP)}$ ordres $= {esp(math.perm(N_CHANSONS, K_ARR))}$ listes", "north west")
    s.mesures["ordres"] = ordres
    s.mesures["resultat"] = math.comb(N_CHANSONS, K_COMP)
    return garde("trois-chansons-favorites-correspondent-a-6-listes-ordonnees", s)


# ---------------------------------------------------------------------------
# Exercice 2 : combinaisons avec conditions, la pizzeria
# ---------------------------------------------------------------------------
def ex2_enonce():
    s = Schema()
    s.t.append(r"\draw[otNavy, line width=1pt, fill=otSky!40, rounded corners=6pt] (0,0) rectangle (6.6,4.55);")
    s.noeud(3.3, 4.18, rf"\textbf{{Garnitures au choix}}", coul=NAVY, police=SANS)
    s.trait([(0.35, 3.82), (6.25, 3.82)], "otNavy!40, line width=0.6pt")
    for (x, titre, items, coul) in ((0.45, rf"Légumes (${len(LEGUMES)}$)", LEGUMES, VERT), (3.55, rf"Viandes (${len(VIANDES)}$)", VIANDES, ORANGE)):
        s.noeud(x, 3.48, rf"\textbf{{{titre}}}", "west", coul=coul, police=SANS)
        for i, it in enumerate(items):
            y = 2.98 - i * 0.48
            s.t.append(rf"\fill[{coul}] ({f3(x + 0.1)},{f3(y)}) circle (0.06);")
            s.noeud(x + 0.28, y, it.capitalize(), "west", police=SANS)
    s.mesures["legumes"] = list(LEGUMES)
    s.mesures["viandes"] = list(VIANDES)
    return garde("carte-de-la-pizzeria-6-legumes-et-5-viandes", s)


def ex2_q1():
    s = Schema()
    n = len(LEGUMES) + len(VIANDES)
    vals = [n - i for i in range(K_PIZZA)]
    centres = cases(s, 0, 1.0, vals)
    ordonnees = math.perm(n, K_PIZZA)
    s.noeud(centres[-1] + 0.7, 1.33, rf"$= {esp(ordonnees)}$ listes ordonnées", "west")
    s.fleche((1.4, 0.92), (1.4, 0.42), NAVY)
    s.noeud(1.6, 0.67, rf"chaque pizza est comptée ${K_PIZZA}! = {math.factorial(K_PIZZA)}$ fois", "west", coul=GRIS, police=SANS)
    s.noeud(0, 0.3, rf"$\dbinom{{{n}}}{{{K_PIZZA}}} = \dfrac{{{esp(ordonnees)}}}{{{math.factorial(K_PIZZA)}}} = {esp(math.comb(n, K_PIZZA))}$ pizzas du jour", "north west")
    s.mesures["resultat"] = math.comb(n, K_PIZZA)
    return garde("pizza-du-jour-3-garnitures-parmi-11-combinaison", s)


def groupe(s, x0, y0, n, pris, coul, titre, par_ligne=6, r=0.17, pas=0.48):
    """Un groupe de n jetons, dont « pris » coloriés (les éléments choisis) ; le cadre est assez large pour son titre."""
    lignes = (n + par_ligne - 1) // par_ligne
    wj = min(n, par_ligne) * pas
    w = max(wj + 0.2, long_texte(titre) + 0.4)
    hh = lignes * pas + 0.62
    s.t.append(rf"\draw[{coul}, line width=0.9pt, rounded corners=4pt] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + w)},{f3(y0 + hh)});")
    s.noeud(x0 + w / 2, y0 + hh - 0.28, titre, coul=coul, police=SANS)
    xj = x0 + (w - wj) / 2
    for i in range(n):
        c, l = i % par_ligne, i // par_ligne
        x, y = xj + pas / 2 + c * pas, y0 + hh - 0.62 - pas / 2 - l * pas + 0.06
        s.t.append(rf"\draw[{coul}, line width=0.8pt, fill={coul + '!' + '85' if i < pris else 'white'}] ({f3(x)},{f3(y)}) circle ({r});")
    s.mesures.setdefault("groupes", []).append((n, pris))
    return w, hh


def ex2_q2():
    s = Schema()
    nv, nl = len(VIANDES), len(LEGUMES)
    w1, h1 = groupe(s, 0, 0.9, nv, 2, ORANGE, rf"${nv}$ viandes")
    w2, h2 = groupe(s, w1 + 0.9, 0.9, nl, 1, VERT, rf"${nl}$ légumes")
    s.noeud(w1 + 0.45, 0.9 + h1 / 2, r"$\times$", coul=GRIS)
    s.noeud(w1 / 2, 0.78, rf"$\dbinom{{{nv}}}{{2}} = {math.comb(nv, 2)}$", "north", coul=ORANGE)
    s.noeud(w1 + 0.9 + w2 / 2, 0.78, rf"$\dbinom{{{nl}}}{{1}} = {nl}$", "north", coul=VERT)
    s.noeud(w1 + 0.9 + w2 + 0.3, 0.9 + h1 / 2, rf"$= {math.comb(nv, 2) * nl}$", "west")
    s.mesures["resultat"] = math.comb(nv, 2) * nl
    return garde("pizza-avec-exactement-deux-viandes-et-un-legume", s)


def ex2_q3():
    s = Schema()
    nv, nl = len(VIANDES), len(LEGUMES)
    parts = [math.comb(nl, K_PIZZA - j) * math.comb(nv, j) for j in range(K_PIZZA + 1)]
    couleurs = ["otGreen!35"] + [f"otOrange!{10 + 15 * j}" for j in range(1, K_PIZZA + 1)]
    L = 7.2
    faites = barre(s, 0, 0, list(zip(parts, couleurs)), L)
    for v, xa, xb in faites:
        if xb - xa > 0.6:                      # la part la plus étroite n'a son nombre que dans la légende
            s.noeud((xa + xb) / 2, 0.31, rf"${v}$", police=PETIT)
    accolade(s, faites[1][1], faites[-1][2], 0.72, rf"au moins une viande : ${sum(parts[1:])}$", dessous=False, coul=ORANGE)
    accolade(s, 0, L, -0.1, rf"les ${sum(parts)}$ pizzas du jour, à l’échelle", dessous=True)
    noms = ["aucune viande"] + [f"{j} viande{'s' if j > 1 else ''}" for j in range(1, K_PIZZA + 1)]
    for j, (nom, coul) in enumerate(zip(noms, couleurs)):
        x, y = (j % 2) * 3.7, -1.2 - (j // 2) * 0.48
        s.t.append(rf"\fill[{coul}] ({f3(x)},{f3(y - 0.13)}) rectangle ({f3(x + 0.36)},{f3(y + 0.13)});")
        s.noeud(x + 0.5, y, rf"{nom} : ${parts[j]}$", "west", police=SANS)
    s.mesures["parts"] = parts
    return garde("pizzas-sans-viande-et-avec-au-moins-une-viande", s)


def ex2_q4():
    s = Schema()
    n = len(LEGUMES) + len(VIANDES)
    vals = [math.comb(n, k) for k in range(n + 1)]
    ech = 3.0 / max(vals)
    lb, pas = 0.46, 0.62
    s.trait([(-0.1, 0), (pas * (n + 1) - 0.06, 0)], "otMuted, line width=0.8pt")
    hauteurs = []
    for k, v in enumerate(vals):
        x = k * pas
        coul = "otMuted!45" if k < 2 else "otNavy!70"
        s.t.append(rf"\fill[{coul}] ({f3(x)},0) rectangle ({f3(x + lb)},{f3(v * ech)});")
        hauteurs.append((k, v, v * ech))
        s.noeud(x + lb / 2, v * ech + 0.04, rf"${v}$", "south", coul=GRIS if k < 2 else NAVY, police=GRAD)
        s.noeud(x + lb / 2, -0.08, rf"${k}$", "north", coul=GRIS, police=GRAD)
    s.noeud(pas * (n + 1) / 2 - 0.1, -0.5, r"nombre $k$ de garnitures", "north", coul=GRIS, police=SANS)
    s.noeud(0, -1.05, rf"en tout : ${' + '.join(str(v) for v in vals[:3])} + \dots + {vals[-1]} = 2^{{{n}}} = {esp(2 ** n)}$", "north west")
    s.noeud(0, -1.6, rf"en gris, $0$ ou $1$ garniture : ${vals[0]} + {vals[1]} = {vals[0] + vals[1]}$", "north west", coul=GRIS, police=SANS)
    s.mesures["barres"] = hauteurs
    s.mesures["echelle"] = ech
    return garde("nombre-de-pizzas-a-composer-selon-le-nombre-de-garnitures", s)


# ---------------------------------------------------------------------------
# Exercice 3 : permutations au cinéma
# ---------------------------------------------------------------------------
PAS_SIEGE = 0.84


def ecran(s, x0, x1, y):
    """Écran vu d'en haut, légèrement courbé ; son nom au-dessus de la courbe."""
    s.t.append(rf"\draw[otMuted, line width=2.2pt, line cap=round] ({f3(x0)},{f3(y)}) .. controls ({f3((x0 + x1) / 2)},{f3(y + 0.28)}) .. ({f3(x1)},{f3(y)});")
    s.noeud((x0 + x1) / 2, y + 0.3, "écran", "south", coul=GRIS, police=SANS)


def ex3_enonce():
    s = Schema()
    for i in range(AMIS):
        siege(s, i * PAS_SIEGE, 0)
        s.noeud(i * PAS_SIEGE + 0.31, -0.08, rf"${i + 1}$", "north", coul=GRIS, police=GRAD)
    ecran(s, 0.2, (AMIS - 1) * PAS_SIEGE + 0.42, 1.35)
    s.noeud(0, -0.62, rf"${AMIS}$ sièges réservés, côte à côte", "north west", coul=GRIS, police=SANS)
    s.mesures["sieges"] = AMIS
    return garde("rangee-de-9-sieges-de-cinema-reserves-cote-a-cote", s)


def ex3_q1():
    s = Schema()
    for i in range(AMIS):
        siege(s, i * PAS_SIEGE, 0, rf"${AMIS - i}$")
    s.noeud(0, -0.1, "choix pour chaque siège, de gauche à droite", "north west", coul=GRIS, police=SANS)
    s.noeud(0, -0.62, rf"${AMIS} \times {AMIS - 1} \times \dots \times 1 = {AMIS}! = {esp(math.factorial(AMIS))}$", "north west")
    s.mesures["sieges"] = [AMIS - i for i in range(AMIS)]
    return garde("placement-des-9-amis-sur-9-sieges-9-factorielle", s)


def ex3_q2():
    s = Schema()
    bloc = 2                      # le bloc occupe les sièges 3 et 4 (exemple)
    pris = (bloc, bloc + 1)
    s.mesures["bloc"] = list(pris)
    for i in range(AMIS):
        dans = i in pris
        siege(s, i * PAS_SIEGE, 0, ("$I$" if i == bloc else "$M$") if dans else None, fond="otOrange!25" if dans else "white")
    xa, xb = bloc * PAS_SIEGE - 0.11, (bloc + 1) * PAS_SIEGE + 0.62 + 0.11
    s.t.append(rf"\draw[otOrange!85!black, line width=1.1pt, rounded corners=4pt] ({f3(xa)},{f3(-0.1)}) rectangle ({f3(xb)},{f3(0.9)});")
    s.noeud((xa + xb) / 2, 1.0, "le bloc", "south", coul=ORANGE, police=SANS)
    s.noeud(0, -0.22, rf"le bloc et ${AMIS - 2}$ amis : ${AMIS - 1}$ places à donner", "north west", police=SANS)
    s.noeud(0, -0.74, r"dans le bloc : $I\,M$ ou $M\,I$", "north west", coul=ORANGE, police=SANS)
    s.noeud(0, -1.3, rf"$2 \times {AMIS - 1}! = {esp(2 * math.factorial(AMIS - 1))}$", "north west")
    s.mesures["objets"] = AMIS - 1
    s.mesures["resultat"] = 2 * math.factorial(AMIS - 1)
    return garde("ines-et-malik-cote-a-cote-un-bloc-et-7-autres-amis", s)


def ex3_q3():
    s = Schema()
    tot, cote = math.factorial(AMIS), 2 * math.factorial(AMIS - 1)
    L = 7.2
    faites = barre(s, 0, 0, [(cote, "otOrange!35"), (tot - cote, "otNavy!15")], L, h=0.9)
    (_, a0, b0), (_, a1, b1) = faites
    s.noeud((a0 + b0) / 2, 0.45, rf"${nb(F(cote, tot))}$", police=PETIT)
    s.noeud((a1 + b1) / 2, 0.45, rf"${nb(F(tot - cote, tot))}$", police=PETIT)
    accolade(s, a0, b0, 1.0, rf"côte à côte\\${esp(cote)}$", dessous=False, coul=ORANGE)
    accolade(s, a1, b1, 1.0, rf"séparés\\${esp(tot - cote)}$", dessous=False, coul=NAVY)
    accolade(s, 0, L, -0.1, rf"les ${AMIS}! = {esp(tot)}$ placements, à l’échelle", dessous=True)
    s.mesures["parts"] = [cote, tot - cote]
    return garde("placements-cote-a-cote-ou-separes-parmi-les-9-factorielle", s)


def ex3_q4():
    s = Schema()
    vides = (3, 7, 10)                         # un exemple : les sièges 4, 8 et 11 restent vides
    pas, l = 0.6, 0.48
    k = 0
    for i in range(SIEGES2):
        if i in vides:
            siege(s, i * pas, 0, None, l=l)
        else:
            k += 1
            siege(s, i * pas, 0, rf"${k}$", l=l, fond="otNavy!14")
    ecran(s, 0.2, (SIEGES2 - 1) * pas + 0.28, 1.25)
    s.noeud(0, -0.1, r"exemple : l’ami n\textsuperscript{o} $k$ sur le siège marqué $k$", "north west", coul=GRIS, police=SANS)
    fac = list(range(SIEGES2, SIEGES2 - AMIS, -1))
    s.noeud(0, -0.62, r"choix de chaque ami, l’un après l’autre :", "north west", police=SANS)
    s.noeud(0, -1.12, "$" + r" \times ".join(str(v) for v in fac) + "$", "north west")
    s.noeud(0, -1.66, rf"$= \dfrac{{{SIEGES2}!}}{{{SIEGES2 - AMIS}!}} = {esp(math.perm(SIEGES2, AMIS))}$", "north west")
    s.mesures["sieges"] = (SIEGES2, SIEGES2 - len(vides), len(vides))
    s.mesures["facteurs"] = fac
    return garde("rangee-de-12-sieges-9-amis-et-3-sieges-vides", s)


# ---------------------------------------------------------------------------
# Exercice 4 (type bac) : probabilités sur un jeu de tirage
# ---------------------------------------------------------------------------
NB_N, NB_K, NB_C = GRILLE
COCHES, CHANCE_COCHE = (4, 17, 23, 38, 45), 7     # une grille remplie, pour l'exemple


def ex4_enonce():
    s = Schema()
    c = 0.5

    def case(x, y, n, trait, fond, cochee):
        if cochee:
            s.t.append(rf"\draw[otRed, line width=1.3pt, fill=otRed!22] ({f3(x + 0.04)},{f3(y + 0.04)}) rectangle ({f3(x + c - 0.04)},{f3(y + c - 0.04)});")
        else:
            s.t.append(rf"\draw[{trait}, line width=0.5pt, fill={fond}] ({f3(x)},{f3(y)}) rectangle ({f3(x + c)},{f3(y + c)});")
        s.noeud(x + c / 2, y + c / 2, f"${n}$", police=GRAD, coul="otRed!80!black" if cochee else "otInk")

    s.noeud(0, 7 * c + 0.3, rf"${NB_N}$ numéros", "south west", coul=NAVY, police=SANS)
    for n in range(1, NB_N + 1):
        i, j = (n - 1) % 7, (n - 1) // 7
        case(i * c, (6 - j) * c, n, "otNavy!60", "white", n in COCHES)
    x0 = 7 * c + 0.9
    s.noeud(x0, 7 * c + 0.3, rf"${NB_C}$ numéros chance", "south west", coul=ORANGE, police=SANS)
    for n in range(1, NB_C + 1):
        i, j = (n - 1) % 2, (n - 1) // 2
        case(x0 + i * c, (6 - j) * c, n, "otOrange!85!black", "otOrange!10", n == CHANCE_COCHE)
    s.noeud(0, -0.2, rf"en rouge, une grille jouée : ${NB_K}$ numéros", "north west", coul=ROUGE, police=SANS)
    s.noeud(0, -0.68, r"et $1$ numéro chance", "north west", coul=ROUGE, police=SANS)
    s.mesures["grille"] = (NB_N, NB_C, sorted(COCHES), CHANCE_COCHE)
    return garde("grille-du-jeu-49-numeros-et-10-numeros-chance", s)


def ex4_q1():
    s = Schema()
    s.boite(0, 0.9, 4.1, 2.55, "otSky", "otNavy")
    s.noeud(2.05, 2.15, rf"${NB_K}$ numéros parmi ${NB_N}$", police=SANS)
    s.noeud(2.05, 1.42, rf"$\dbinom{{{NB_N}}}{{{NB_K}}} = {esp(math.comb(NB_N, NB_K))}$")
    s.noeud(4.45, 1.72, r"$\times$", coul=GRIS)
    s.boite(4.8, 0.9, 8.6, 2.55, "otOrange!10", "otOrange!85!black")
    s.noeud(6.7, 2.15, r"$1$ numéro chance", police=SANS, coul=ORANGE)
    s.noeud(6.7, 1.42, rf"parmi ${NB_C}$ : ${NB_C}$ choix", police=SANS, coul=ORANGE)
    tot = math.comb(NB_N, NB_K) * NB_C
    s.noeud(4.3, 0.55, rf"${esp(math.comb(NB_N, NB_K))} \times {NB_C} = {esp(tot)}$ grilles", "north")
    s.mesures["resultat"] = tot
    return garde("nombre-de-grilles-5-numeros-parmi-49-et-1-numero-chance", s)


def ex4_q2():
    s = Schema()
    tot = math.comb(NB_N, NB_K) * NB_C
    w = 6.4
    s.boite(0, 1.3, w, 2.0, "otGreen!14", VERT)
    s.noeud(w / 2, 1.65, r"$1$ cas favorable : la grille jouée", police=SANS, coul=VERT)
    s.trait([(0.3, 1.08), (w - 0.3, 1.08)], "otNavy, line width=1.2pt")
    s.boite(0, 0.15, w, 0.85, "otSky", "otNavy")
    s.noeud(w / 2, 0.5, rf"${esp(tot)}$ cas équiprobables", police=SANS)
    s.noeud(0, -0.15, rf"$p = \dfrac{{1}}{{{esp(tot)}}} \approx {arr_sci(1 / tot, 1)}$", "north west")
    s.mesures["proba"] = (1, tot)
    return garde("probabilite-du-gros-lot-1-chance-sur-19068840", s)


def ex4_q3():
    s = Schema()
    w1, h1 = groupe(s, 0, 0.9, NB_K, 3, VERT, rf"${NB_K}$ bons numéros", par_ligne=5)
    w2, h2 = groupe(s, w1 + 0.9, 0.9, NB_N - NB_K, 2, "otMuted", rf"${NB_N - NB_K}$ autres numéros", par_ligne=11, r=0.09, pas=0.27)
    s.noeud(w1 + 0.45, 0.9 + max(h1, h2) / 2, r"$\times$", coul=GRIS)
    a, b = math.comb(NB_K, 3), math.comb(NB_N - NB_K, 2)
    s.noeud(w1 / 2, 0.78, rf"$\dbinom{{{NB_K}}}{{3}} = {a}$", "north", coul=VERT)
    s.noeud(w1 + 0.9 + w2 / 2, 0.78, rf"$\dbinom{{{NB_N - NB_K}}}{{2}} = {b}$", "north", coul=GRIS)
    s.noeud(0, -0.3, rf"${a} \times {b} = {esp(a * b)}$ choix de ${NB_K}$ numéros", "north west")
    s.mesures["resultat"] = a * b
    return garde("exactement-3-bons-numeros-3-parmi-5-et-2-parmi-44", s)


def ex4_q4():
    s = Schema()
    tot, aucun = math.comb(NB_N, NB_K), math.comb(NB_N - NB_K, NB_K)
    L = 7.2
    faites = barre(s, 0, 0, [(aucun, "otMuted!20"), (tot - aucun, "otGreen!35")], L)
    (_, a0, b0), (_, a1, b1) = faites
    s.noeud((a0 + b0) / 2, 0.31, rf"$\approx {arr(aucun / tot, 3)}$", police=PETIT)
    s.noeud((a1 + b1) / 2, 0.31, rf"$\approx {arr(1 - aucun / tot, 3)}$", police=PETIT)
    accolade(s, a0, b0, 0.72, rf"aucun bon numéro\\${esp(aucun)}$", dessous=False, coul=GRIS)
    accolade(s, a1, b1, 0.72, rf"au moins un\\${esp(tot - aucun)}$", dessous=False, coul=VERT)
    accolade(s, 0, L, -0.1, rf"les ${esp(tot)}$ choix de ${NB_K}$ numéros", dessous=True)
    s.mesures["parts"] = [aucun, tot - aucun]
    return garde("aucun-bon-numero-ou-au-moins-un-bon-numero", s)


P3 = F(math.comb(NB_K, 3) * math.comb(NB_N - NB_K, 2), math.comb(NB_N, NB_K))
N_SEUIL = math.log(1 - float(SEUIL)) / math.log(1 - float(P3))


def g_ex4(n):
    return 1 - (1 - float(P3)) ** n


def ex4_q5():
    r = Repere(-25, 640, -0.09, 1.16, [100, 200, 300, 400, 500, 600], [F(1, 4), F(1, 2), F(3, 4), 1], w=7.2, h=5.0, var="n")
    r.horiz(1, "asymptote", 0, 630)
    r.horiz(SEUIL, "otGreenDark, line width=1.1pt", 0, 630)
    r.courbe(g_ex4, 0, 630, "courbe")
    r.guidev(N_SEUIL, SEUIL)
    r.pnt(N_SEUIL, SEUIL, VERT)
    r.etiquette(N_SEUIL, 0, rf"${arr(N_SEUIL, 1)}$", VERT, ("north",), d=0.13, pt=9, loin=False)
    r.etiquette(F(1050, 2), SEUIL, rf"$y = {nb(SEUIL)}$", VERT, ("north", "south"))
    r.sur_courbe(g_ex4, [F(k * 10) for k in range(4, 60)], r"$y = 1 - (1 - p)^n$", NAVY)
    r.graduations(sauf_x=(300,))
    r.legende([(r"en abscisse : le nombre $n$ de semaines", GRIS)], decale=14)
    return figure("probabilite-d-au-moins-une-semaine-a-3-bons-numeros-seuil-75-pour-cent", r,
                  points=[(N_SEUIL, SEUIL)], droites=[1, SEUIL])


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Dénombrement};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Ordre et répétitions", "Combinaisons avec conditions", "Permutations au cinéma", "Type bac : jeu de tirage"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # trois cases et un coefficient binomial
    for i, v in enumerate(("A", "B", "C")):
        x = 5.95 + i * 0.85
        t.append(rf"\draw[otNavy, line width=0.9pt, fill=otSky, rounded corners=2.5pt] ({x:.2f},4.45) rectangle ({x + 0.65:.2f},5.1);")
        t.append(rf"\node[text=otNavy, font=\otRegular\fontsize{{11}}{{13}}\selectfont] at ({x + 0.325:.2f},4.775) {{${v}$}};")
    t.append(r"\node[text=otNavy, font=\fontsize{17}{20}\selectfont] at (7.75,1.55) {$\dbinom{n}{k}$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "methode-choisir-k-uplet-arrangement-permutation-ou-combinaison": ex1_enonce(),
    "playlist-suites-de-4-chansons-avec-repetitions-13-puissance-4": ex1_q1(),
    "ordre-des-13-chansons-permutation-13-factorielle": ex1_q2(),
    "trois-premieres-chansons-arrangement-13-fois-12-fois-11": ex1_q3(),
    "trois-chansons-favorites-correspondent-a-6-listes-ordonnees": ex1_q4(),
    "carte-de-la-pizzeria-6-legumes-et-5-viandes": ex2_enonce(),
    "pizza-du-jour-3-garnitures-parmi-11-combinaison": ex2_q1(),
    "pizza-avec-exactement-deux-viandes-et-un-legume": ex2_q2(),
    "pizzas-sans-viande-et-avec-au-moins-une-viande": ex2_q3(),
    "nombre-de-pizzas-a-composer-selon-le-nombre-de-garnitures": ex2_q4(),
    "rangee-de-9-sieges-de-cinema-reserves-cote-a-cote": ex3_enonce(),
    "placement-des-9-amis-sur-9-sieges-9-factorielle": ex3_q1(),
    "ines-et-malik-cote-a-cote-un-bloc-et-7-autres-amis": ex3_q2(),
    "placements-cote-a-cote-ou-separes-parmi-les-9-factorielle": ex3_q3(),
    "rangee-de-12-sieges-9-amis-et-3-sieges-vides": ex3_q4(),
    "grille-du-jeu-49-numeros-et-10-numeros-chance": ex4_enonce(),
    "nombre-de-grilles-5-numeros-parmi-49-et-1-numero-chance": ex4_q1(),
    "probabilite-du-gros-lot-1-chance-sur-19068840": ex4_q2(),
    "exactement-3-bons-numeros-3-parmi-5-et-2-parmi-44": ex4_q3(),
    "aucun-bon-numero-ou-au-moins-un-bon-numero": ex4_q4(),
    "probabilite-d-au-moins-une-semaine-a-3-bons-numeros-seuil-75-pour-cent": ex4_q5(),
    "carte-exercices-denombrement-terminale": carte(),
}
