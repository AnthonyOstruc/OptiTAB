# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de trigonométrie : Première ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/trigonometrie-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Tous les nombres écrits sur les schémas sont calculés ici à partir des données
ci-dessous ; chaque point du cercle est placé à partir de son angle exact
(cercle à l'échelle), chaque arc est tracé avec ses vrais angles. La classe
Schema garde la trace de ce qu'elle dessine : ../verifier.py relit ces
données, refait les calculs avec sympy, relit le code TikZ et compare à la page.

La page a 4 exercices : ex1_* (radians, arcs et points images), ex2_* (valeurs
exactes et angles associés), ex3_* (équations sur le cercle) et ex4_* (type
bac : l'horloge de la gare).
"""
import math
from fractions import Fraction as F

TXT = r"\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{9}{10}\selectfont"
SANS = r"\otRegular\fontsize{9.5}{12}\selectfont"
NAVY, VERT, ROUGE, ORANGE, GRIS = "otNavy", "otGreenDark", "otRed", "otOrange!85!black", "otMuted"
PI = math.pi

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) ; les angles sont des multiples de π
# ---------------------------------------------------------------------------
EX1_DEG = 165                       # 165° en radians
EX1_RAD = F(7, 8)                   # 7π/8 rad en degrés
EX1_ARC = (6, 4)                    # arc de 6 cm sur un cercle de rayon 4 cm
EX1_REELS = (F(23, 4), F(-19, 6))   # réels à ramener dans ]−π ; π] (points M et N)
EX2_SIN = F(-3, 4)                  # sin(−3π/4)
EX2_COS = F(10, 3)                  # cos(10π/3)
EX2_D = (F(1, 7), F(5, 14))         # D = sin²(π/7) + sin²(5π/14)
EX2_SINX = F(8, 17)                 # sin x = 8/17 avec x dans [π/2 ; π]
EX3_Q1 = F(1, 3)                    # 2 sin x − √3 = 0 : solutions π/3 et π − π/3
EX3_Q2 = F(3, 4)                    # √2 cos x + 1 = 0 : 3π/4 et 2π − 3π/4 dans [0 ; 2π[
EX3_Q3 = (F(2, 3), F(1, 2))         # (2 cos x + 1)(sin x − 1) = 0 : ±2π/3 et π/2
EX3_Q4 = F(1, 3)                    # 2 cos x = 1 sur [0 ; 4π[ : π/3, 5π/3 et + 2π
EX4_H0, EX4_R = F(7, 2), F(4, 5)    # centre O à 3,5 m du sol, aiguille de 0,8 m
EX4_M = (25, 20, 45)                # 25 minutes (arc), 20 minutes (position), 45 minutes (hauteur)
EX4_SEUIL = F(39, 10)               # hauteur de 3,9 m


def nb(v):
    """Nombre en LaTeX : entier ou décimal exact (virgule)."""
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    k = 0
    while (v * 10 ** k).denominator != 1:
        k += 1
    return f"{float(v):.{k}f}".replace(".", "{,}")


def arr(v, d):
    return f"{v:.{d}f}".replace(".", "{,}")


def tpi(k):
    """k × π en LaTeX (k fraction) : 0, \\pi, -\\dfrac{3\\pi}{4}…"""
    k = F(k)
    if k == 0:
        return "0"
    a, b = abs(k).numerator, abs(k).denominator
    num = r"\pi" if a == 1 else rf"{a}\pi"
    return ("-" if k < 0 else "") + (num if b == 1 else rf"\dfrac{{{num}}}{{{b}}}")


def fr(v):
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def f3(x):
    return f"{float(x):.3f}"


def reduit(k):
    """Multiple de π ramené dans ]−1 ; 1] (réel de ]−π ; π] de même point image)."""
    k = F(k)
    while k > 1:
        k -= 2
    while k <= -1:
        k += 2
    return k


# ---------------------------------------------------------------------------
# Un schéma qui garde la trace de ce qu'il dessine
# ---------------------------------------------------------------------------
TOUS = {}   # nom de figure → Schema (relu par verifier.py)


class Schema:
    def __init__(self):
        self.t, self.textes = [], []
        self.mesures = {"points": [], "cercles": [], "arcs": [], "droites": [], "noeuds": []}

    def noeud(self, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
        self.t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f3(x)},{f3(y)}) {{{texte}}};")
        self.textes.append(texte)
        self.mesures["noeuds"].append((x, y, texte))

    def trait(self, pts, style):
        self.t.append(rf"\draw[{style}] " + " -- ".join(f"({f3(a)},{f3(b)})" for a, b in pts) + ";")

    def fleche(self, a, b, coul=GRIS, ep=0.9):
        self.trait([a, b], f"{coul}, line width={ep}pt, -{{Stealth[length=2.2mm]}}")

    def boite(self, x0, y0, x1, y1, fond="otSky", trait="otNavy"):
        self.t.append(rf"\draw[{trait}, line width=0.9pt, fill={fond}, rounded corners=4pt] ({f3(x0)},{f3(y0)}) rectangle ({f3(x1)},{f3(y1)});")

    def tikz(self):
        return "\n".join([r"\begin{tikzpicture}[x=1cm,y=1cm]"] + self.t + [r"\end{tikzpicture}"])


def garde(nom, s):
    TOUS[nom] = s
    return s.tikz()


class Cercle:
    """Cercle de centre (cx ; cy) et de rayon R cm : 1 unité = R cm sur les axes."""

    def __init__(self, s, cx, cy, R, axes=True, g=0.45, d=0.55, b=0.45, h=0.55, nom_o=True, trait=NAVY, ep=1.1, o="north east"):
        self.s, self.cx, self.cy, self.R = s, cx, cy, R
        s.mesures["cercles"].append((cx, cy, R))
        if axes:
            s.fleche((cx - R - g, cy), (cx + R + d, cy), GRIS, 0.6)
            s.fleche((cx, cy - R - b), (cx, cy + R + h), GRIS, 0.6)
        s.t.append(rf"\draw[{trait}, line width={ep}pt] ({f3(cx)},{f3(cy)}) circle ({f3(R)});")
        s.t.append(rf"\fill[otInk] ({f3(cx)},{f3(cy)}) circle (1.3pt);")
        if nom_o:
            dx = {"east": -0.05, "west": 0.05}.get(o.split()[-1], 0.0)
            dy = {"north": -0.05, "south": 0.05}.get(o.split()[0], 0.0)
            s.noeud(cx + dx, cy + dy, "$O$", o)

    def xy(self, a, r=None):
        r = self.R if r is None else r
        return self.cx + r * math.cos(a), self.cy + r * math.sin(a)

    def point(self, cle, a, coul=NAVY, texte=None, d=0.13, ancre=None, police=TXT, rayon=None):
        """Point du cercle d'angle a (radians) ; étiquette posée à l'extérieur, dans la direction de a."""
        x, y = self.xy(a)
        if rayon:
            self.s.trait([(self.cx, self.cy), (x, y)], f"{rayon}, line width=0.8pt")
        self.s.t.append(rf"\fill[{coul}] ({f3(x)},{f3(y)}) circle (2.4pt);")
        self.s.mesures["points"].append((cle, a, x, y, (self.cx, self.cy, self.R)))
        if texte:
            X, Y = self.xy(a, self.R + d)
            self.s.noeud(X, Y, texte, ancre or str(round(math.degrees(a) + 180) % 360), coul, police)
        return x, y

    def guide_x(self, a):
        x, y = self.xy(a)
        self.s.trait([(x, y), (x, self.cy)], "guide")

    def guide_y(self, a):
        x, y = self.xy(a)
        self.s.trait([(x, y), (self.cx, y)], "guide")

    def arc(self, cle, a0, a1, r=None, style=None, fleche=False):
        """Arc de centre O, de l'angle a0 à l'angle a1 (radians, sens direct si a1 > a0)."""
        r = self.R if r is None else r
        style = style or f"{VERT}, line width=2.6pt"
        if fleche:
            style += ", -{Stealth[length=2.6mm]}"
        x0, y0 = self.xy(a0, r)
        self.s.t.append(rf"\draw[{style}] ({f3(x0)},{f3(y0)}) arc[start angle={math.degrees(a0):.3f}, end angle={math.degrees(a1):.3f}, radius={f3(r)}];")
        self.s.mesures["arcs"].append((cle, a0, a1, r, (self.cx, self.cy)))

    def verticale(self, cle, v, coul=ORANGE, depasse=0.35):
        """Droite verticale d'abscisse v (en unités du cercle)."""
        x = self.cx + v * self.R
        h = math.sqrt(max(0.0, 1 - v * v)) * self.R + depasse
        self.s.trait([(x, self.cy - h), (x, self.cy + h)], f"{coul}, line width=1.1pt")
        self.s.mesures["droites"].append((cle, "v", v, x, (self.cx, self.cy, self.R)))

    def horizontale(self, cle, v, coul=ORANGE, depasse=0.35, xg=None, xd=None):
        """Droite horizontale d'ordonnée v (en unités du cercle)."""
        y = self.cy + v * self.R
        L = math.sqrt(max(0.0, 1 - v * v)) * self.R + depasse
        self.s.trait([(self.cx - L if xg is None else xg, y), (self.cx + L if xd is None else xd, y)], f"{coul}, line width=1.1pt")
        self.s.mesures["droites"].append((cle, "h", v, y, (self.cx, self.cy, self.R)))


def angle_au_centre(s, c, a0, a1, r, texte, rt, coul=NAVY, police=TXT):
    """Petit arc d'angle au centre et son nom, posé à la bissectrice."""
    x0, y0 = c.xy(a0, r)
    s.t.append(rf"\draw[{coul}, line width=0.7pt] ({f3(x0)},{f3(y0)}) arc[start angle={math.degrees(a0):.3f}, end angle={math.degrees(a1):.3f}, radius={f3(r)}];")
    X, Y = c.xy((a0 + a1) / 2, rt)
    s.noeud(X, Y, texte, "center", coul, police)


# ---------------------------------------------------------------------------
# Exercice 1 : radians, arcs et points images
# ---------------------------------------------------------------------------
def ex1_enonce():
    s = Schema()
    R = 1.5                         # 1 unité = 1,5 cm : la droite des réels est graduée à la même échelle
    c = Cercle(s, 0, 0, R, d=0.3, h=0.5)
    s.noeud(R + 0.06, -0.06, "$I$", "north west")
    # droite des réels, tangente en I, graduée de −1 à 2
    s.fleche((R, -1.55 * R), (R, 2.55 * R), NAVY, 1.0)
    for k in (-1, 0, 1, 2):
        s.trait([(R - 0.08, k * R), (R + 0.08, k * R)], "otNavy, line width=0.8pt")
        if k:
            s.noeud(R + 0.25, k * R, rf"${k}$", "west", NAVY)
    s.noeud(R + 0.25, 2.55 * R - 0.05, "droite des réels", "north west", GRIS, SANS)
    # les réels 1 et 2 enroulés : le segment [0 ; 1] de la droite (vert) devient l'arc de longueur 1
    # depuis I, puis le segment [1 ; 2] (orange) l'arc suivant, de longueur 1 aussi (même échelle)
    for k0, k1, coul in ((0, 1, VERT), (1, 2, ORANGE)):
        s.trait([(R, k0 * R), (R, k1 * R)], f"{coul}, line width=2.6pt")
        c.arc(f"enroule_{k1}", k0, k1, R, f"{coul}, line width=2.6pt")
    c.point("image_1", 1, VERT)
    c.point("image_2", 2, ORANGE)
    x1, y1 = c.xy(1)
    s.noeud(0.5, R + 0.55, "image de $1$", "south", VERT, SANS)
    s.trait([(0.5, R + 0.55), (x1 + 0.03, y1 + 0.09)], "otGreenDark, line width=0.5pt")
    X, Y = c.xy(2, R + 0.3)
    s.noeud(X, Y, "image de $2$", "south east", ORANGE, SANS)
    s.mesures["graduations"] = [-1, 0, 1, 2]
    return garde("enroulement-de-la-droite-des-reels-sur-le-cercle-trigonometrique", s)


def demi_cercle(s, ox, R, a, haut, bas, coul):
    """Demi-cercle de rayon R centré en (ox ; 0), angle a (radians) mesuré depuis la droite."""
    s.trait([(ox - R, 0), (ox + R, 0)], "otMuted, line width=0.8pt")
    s.t.append(rf"\draw[otMuted, line width=0.8pt] ({f3(ox + R)},0) arc[start angle=0, end angle=180, radius={f3(R)}];")
    s.t.append(rf"\fill[otInk] ({f3(ox)},0) circle (1.3pt);")
    xa, ya = ox + R * math.cos(a), R * math.sin(a)
    s.trait([(ox, 0), (ox + R, 0)], f"{NAVY}, line width=1.2pt")
    s.trait([(ox, 0), (xa, ya)], f"{NAVY}, line width=1.2pt")
    s.t.append(rf"\draw[{coul}, line width=1.6pt] ({f3(ox + 0.55)},0) arc[start angle=0, end angle={math.degrees(a):.3f}, radius=0.55];")
    s.mesures["arcs"].append((f"angle_{haut}", 0.0, a, 0.55, (ox, 0)))
    s.noeud(ox + R + 0.05, -0.12, r"$0^\circ$", "north", GRIS, GRAD)
    s.noeud(ox - R - 0.05, -0.12, r"$180^\circ = \pi$", "north", GRIS, GRAD)
    s.noeud(ox, R + 0.25, haut, "south", coul)
    s.noeud(ox, -0.75, bas, "north", coul)


def ex1_q1():
    s = Schema()
    R = 1.62
    a1 = EX1_DEG * PI / 180
    a2 = float(EX1_RAD) * PI
    demi_cercle(s, 0, R, a1, rf"${EX1_DEG}^\circ$", rf"$= {tpi(F(EX1_DEG, 180))}$ rad", VERT)
    demi_cercle(s, 2 * R + 1.25, R, a2, rf"${tpi(EX1_RAD)}$ rad", rf"$= {nb(EX1_RAD * 180)}^\circ$", ORANGE)
    s.mesures["angles"] = [(EX1_DEG, a1), (EX1_RAD, a2)]
    return garde("conversion-165-degres-et-7-pi-sur-8-radian", s)


def ex1_q2():
    s = Schema()
    ech = 0.55                                  # 1 cm réel = 0,55 cm sur le schéma
    L, Rr = EX1_ARC
    R = Rr * ech
    alpha = L / Rr
    c = Cercle(s, 0, 0, R, axes=False, trait="otNavy!45", ep=0.9)
    s.trait([(0, 0), (R, 0)], f"{NAVY}, line width=1.1pt")
    s.trait([(0, 0), c.xy(alpha)], f"{NAVY}, line width=1.1pt")
    c.arc("arc_6cm", 0, alpha)
    angle_au_centre(s, c, 0, alpha, 0.55, r"$\alpha$", 0.82)
    s.noeud(R / 2, -0.08, rf"${Rr}$ cm", "north", NAVY)
    X, Y = c.xy(alpha / 2, R + 0.14)
    s.noeud(X, Y, rf"${L}$ cm", "south west", VERT)
    s.noeud(0, -R - 0.3, rf"$\alpha = \dfrac{{{L}}}{{{Rr}}} = {nb(F(L, Rr))}$ rad $\approx {arr(alpha * 180 / PI, 1)}^\circ$", "north", "otInk")
    s.mesures["echelle"] = (ech, R, alpha)
    return garde("arc-de-6-cm-sur-un-cercle-de-rayon-4-cm", s)


def ex1_q3():
    s = Schema()
    R = 2.25
    c = Cercle(s, 0, 0, R)
    s.noeud(R + 0.06, -0.06, "$I$", "north west")
    km, kn = (reduit(k) for k in EX1_REELS)
    c.arc("arc_M", 0, float(km) * PI, R, f"{VERT}, line width=2.6pt", fleche=True)
    c.arc("arc_N", 0, float(kn) * PI, R, f"{ORANGE}, line width=2.6pt", fleche=True)
    c.point("M", float(km) * PI, VERT, "$M$")
    c.point("N", float(kn) * PI, ORANGE, "$N$")
    X, Y = c.xy(float(km) * PI / 2, R + 0.16)
    s.noeud(X, Y, rf"${tpi(km)}$", "west", VERT)
    X, Y = c.xy(float(kn) * PI / 2, R + 0.16)
    s.noeud(X, Y, rf"${tpi(kn)}$", "south west", ORANGE)
    t1 = EX1_REELS[0] - km
    t2 = EX1_REELS[1] - kn
    s.noeud(-R - 0.45, -R - 0.75, rf"${tpi(EX1_REELS[0])} = {tpi(t1)} {'-' if km < 0 else '+'} {tpi(abs(km))}$ : trois tours, puis ${tpi(km)}$", "north west", VERT, SANS)
    s.noeud(-R - 0.45, -R - 1.65, rf"${tpi(EX1_REELS[1])} = {tpi(t2)} {'-' if kn < 0 else '+'} {tpi(abs(kn))}$ : deux tours en arrière, puis ${tpi(kn)}$", "north west", ORANGE, SANS)
    s.mesures["tours"] = [(EX1_REELS[0], t1, km), (EX1_REELS[1], t2, kn)]
    return garde("points-images-de-23-pi-sur-4-et-de-moins-19-pi-sur-6", s)


def ex1_q4():
    s = Schema()
    R = 2.4
    c = Cercle(s, 0, 0, R)
    km, kn = (reduit(k) for k in EX1_REELS)
    am, an = float(km) * PI, float(kn) * PI
    for a in (am, an):
        c.guide_x(a)
        c.guide_y(a)
    c.point("M", am, VERT, "$M$", rayon="otGreenDark!60")
    c.point("N", an, ORANGE, "$N$", rayon="otOrange!60")
    xm, ym = c.xy(am)
    xn, yn = c.xy(an)
    s.noeud(xm, 0.06, r"$\dfrac{\sqrt{2}}{2}$", "south", VERT)
    s.noeud(-0.06, ym, r"$-\dfrac{\sqrt{2}}{2}$", "east", VERT)
    s.noeud(xn, -0.06, r"$-\dfrac{\sqrt{3}}{2}$", "north", ORANGE)
    s.noeud(0.06, yn, r"$\dfrac{1}{2}$", "west", ORANGE)
    s.mesures["coordonnees"] = [("M", math.cos(am), math.sin(am)), ("N", math.cos(an), math.sin(an))]
    return garde("coordonnees-des-points-m-et-n-sur-le-cercle", s)


# ---------------------------------------------------------------------------
# Exercice 2 : valeurs exactes et angles associés
# ---------------------------------------------------------------------------
X_GEN = 0.6     # un réel x quelconque de ]0 ; π/2[ (schémas de méthode)


def ex2_enonce():
    s = Schema()
    R = 2.4
    c = Cercle(s, 0, 0, R)
    x = X_GEN
    pts = [("x", x, NAVY, "$x$"), ("-x", -x, VERT, "$-x$"), ("pi-x", PI - x, ORANGE, r"$\pi - x$"), ("pi+x", PI + x, ROUGE, r"$\pi + x$")]
    coins = [c.xy(a) for _, a, _, _ in pts]
    s.trait([coins[0], coins[2], coins[3], coins[1], coins[0]], "otMuted, line width=0.6pt, dash pattern=on 3pt off 2pt")
    for cle, a, coul, t in pts:
        c.point(cle, a, coul, t, rayon=coul if cle == "x" else None)
    angle_au_centre(s, c, 0, x, 0.6, "$x$", 0.88)
    return garde("angles-associes-x-moins-x-pi-moins-x-pi-plus-x", s)


def ex2_q1():
    s = Schema()
    R = 2.4
    c = Cercle(s, 0, 0, R, o="south west")
    ap = float(EX2_SIN) * PI
    kq = reduit(EX2_COS)
    aq = float(kq) * PI
    c.guide_y(ap)
    c.guide_x(aq)
    c.point("P", ap, VERT, "$P$", rayon="otGreenDark!60")
    c.point("Q", aq, ORANGE, "$Q$", rayon="otOrange!60")
    xp, yp = c.xy(ap)
    xq, yq = c.xy(aq)
    s.noeud(0.06, yp, r"$-\dfrac{\sqrt{2}}{2}$", "west", VERT)
    s.noeud(xq, 0.06, r"$-\dfrac{1}{2}$", "south", ORANGE)
    s.noeud(-R - 0.45, -R - 0.8, rf"$P$ : point image de ${tpi(EX2_SIN)}$", "north west", VERT, SANS)
    s.noeud(-R - 0.45, -R - 1.6, rf"$Q$ : point image de ${tpi(EX2_COS)} = {tpi(EX2_COS - kq)} {'-' if kq < 0 else '+'} {tpi(abs(kq))}$", "north west", ORANGE, SANS)
    s.mesures["valeurs"] = [("P", "sin", math.sin(ap)), ("Q", "cos", math.cos(aq))]
    return garde("sinus-de-moins-3-pi-sur-4-et-cosinus-de-10-pi-sur-3", s)


def ex2_q2():
    s = Schema()
    R = 2.6
    c = Cercle(s, 0, 0, R)
    a, b = (float(k) * PI for k in EX2_D)
    s.trait([(0, 0), c.xy(PI / 4, R + 0.45)], "otMuted, line width=0.6pt, dash pattern=on 3pt off 2pt")
    X, Y = c.xy(PI / 4, R + 0.45)
    s.noeud(X + 0.04, Y, "$y = x$", "west", GRIS)
    c.guide_x(a)
    c.guide_y(b)
    xa, _ = c.xy(a)
    _, yb = c.xy(b)
    s.trait([(0, 0), (xa, 0)], f"{VERT}, line width=2.6pt")
    s.trait([(0, 0), (0, yb)], f"{VERT}, line width=2.6pt")
    c.point("A", a, NAVY, rf"${tpi(EX2_D[0])}$", rayon="otNavy!50")
    c.point("B", b, NAVY, rf"${tpi(EX2_D[1])}$", rayon="otNavy!50")
    s.noeud(xa / 2, -0.08, rf"$\cos{tpi(EX2_D[0])}$", "north", VERT)
    s.noeud(-0.08, yb / 2, rf"$\sin{tpi(EX2_D[1])}$", "east", VERT)
    s.mesures["longueurs"] = (xa / R, yb / R)
    return garde("sinus-de-5-pi-sur-14-egal-cosinus-de-pi-sur-7", s)


TERMES_B = [   # (terme, transformé, symétrie, couleur) ; vérifiés par verifier.py
    (r"$\cos(-x)$", r"$\cos x$", "symétrie d’axe (Ox)", VERT),
    (r"$\sin(\pi + x)$", r"$-\sin x$", "symétrie de centre O", ROUGE),
    (r"$\cos(\pi - x)$", r"$-\cos x$", "symétrie d’axe (Oy)", ORANGE),
    (r"$\sin\left(\dfrac{\pi}{2} - x\right)$", r"$\cos x$", "symétrie d’axe $y = x$", NAVY),
]


def ex2_q3():
    s = Schema()
    w1, w2, gap, h, pas = 2.7, 1.8, 3.9, 0.85, 1.15
    y = 0.0
    for terme, image, sym, coul in TERMES_B:
        s.boite(0, y - h, w1, y, "otSky", "otNavy")
        s.noeud(w1 / 2, y - h / 2, terme)
        s.boite(w1 + gap, y - h, w1 + gap + w2, y, "white", coul)
        s.noeud(w1 + gap + w2 / 2, y - h / 2, image, coul=coul)
        s.fleche((w1 + 0.1, y - h / 2), (w1 + gap - 0.1, y - h / 2), coul, 1.0)
        s.noeud(w1 + gap / 2, y - h / 2 + 0.06, sym, "south", GRIS, SANS)
        y -= pas
    s.noeud((w1 + gap + w2) / 2, y - 0.1, r"$B(x) = \cos x - \sin x - \cos x + \cos x = \cos x - \sin x$", "north")
    s.mesures["termes"] = [(t, i) for t, i, _, _ in TERMES_B]
    return garde("simplifier-avec-les-angles-associes", s)


def ex2_q4():
    s = Schema()
    R = 2.6
    c = Cercle(s, 0, 0, R, o="north west")
    sx = float(EX2_SINX)
    a = PI - math.asin(sx)
    x, y = c.xy(a)
    s.t.append(rf"\fill[otSky] (0,0) -- ({f3(x)},0) -- ({f3(x)},{f3(y)}) -- cycle;")
    s.trait([(0, 0), (x, y)], f"{NAVY}, line width=1.1pt")
    s.trait([(x, 0), (x, y)], f"{VERT}, line width=1.6pt")
    s.trait([(0, 0), (x, 0)], f"{ORANGE}, line width=1.6pt")
    q = 0.22
    s.trait([(x + q, 0), (x + q, q), (x, q)], "otNavy, line width=0.6pt")
    c.point("P", a, NAVY)
    angle_au_centre(s, c, 0, a, 0.5, "$x$", 0.78)
    s.noeud(x + 0.1, y / 2, rf"${fr(EX2_SINX)}$", "west", VERT)
    s.noeud(x / 2, -0.08, rf"$\cos x = {fr(-F(15, 17))}$", "north", ORANGE)
    s.noeud(x / 2 - 0.12, y / 2 + 0.12, "$1$", "south east", NAVY)
    X, Y = c.xy(a, R + 0.13)
    s.noeud(X, Y, "point image de $x$", "south east", NAVY, SANS)
    s.mesures["triangle"] = (math.cos(a), math.sin(a))
    return garde("sinus-8-sur-17-et-cosinus-moins-15-sur-17", s)


# ---------------------------------------------------------------------------
# Exercice 3 : équations sur le cercle
# ---------------------------------------------------------------------------
A_GEN = 0.42    # un nombre a quelconque de ]−1 ; 1[ (schéma de méthode)


def ex3_enonce():
    s = Schema()
    R = 1.55
    for k, (cx, titre) in enumerate(((0, r"$\cos x = a$"), (4.75, r"$\sin x = a$"))):
        c = Cercle(s, cx, 0, R, g=0.35, d=0.45, b=0.35, h=0.45, nom_o=False)
        if k == 0:
            alpha = math.acos(A_GEN)
            c.verticale("v_a", A_GEN, depasse=0.2)
            x, y = c.point("alpha_c", alpha, NAVY)
            s.noeud(x + 0.1, y + 0.08, r"$\alpha$", "south west", NAVY)
            x, y = c.point("-alpha_c", -alpha, NAVY)
            s.noeud(x + 0.1, y - 0.08, r"$-\alpha$", "north west", NAVY)
            s.noeud(cx + A_GEN * R - 0.08, -0.06, "$a$", "north east", ORANGE)
        else:
            alpha = math.asin(A_GEN)
            c.horizontale("h_a", A_GEN, depasse=0.2)
            c.point("alpha_s", alpha, NAVY, r"$\alpha$")
            c.point("pi-alpha_s", PI - alpha, NAVY, r"$\pi - \alpha$")
            s.noeud(cx - 0.06, A_GEN * R + 0.08, "$a$", "south east", ORANGE)
        s.noeud(cx, -R - 0.55, titre, "north", NAVY)
    return garde("resoudre-cos-x-egal-a-et-sin-x-egal-a-sur-le-cercle", s)


def ex3_q1():
    s = Schema()
    R = 2.4
    c = Cercle(s, 0, 0, R)
    a = float(EX3_Q1) * PI
    c.horizontale("h", math.sin(a))
    c.point("S1", a, NAVY, rf"${tpi(EX3_Q1)}$", rayon="otNavy!50")
    c.point("S2", PI - a, NAVY, rf"${tpi(1 - EX3_Q1)}$", rayon="otNavy!50")
    s.noeud(-0.06, R * math.sin(a) + 0.06, r"$\dfrac{\sqrt{3}}{2}$", "south east", ORANGE)
    return garde("sin-x-egal-racine-de-3-sur-2-deux-solutions", s)


def ex3_q2():
    s = Schema()
    R = 2.4
    c = Cercle(s, 0, 0, R, o="north west")
    a = float(EX3_Q2) * PI
    c.verticale("v", math.cos(a), depasse=0.25)
    c.point("S1", a, NAVY, rf"${tpi(EX3_Q2)}$", rayon="otNavy!50")
    c.point("S2", 2 * PI - a, NAVY, rf"${tpi(2 - EX3_Q2)}$", rayon="otNavy!50")
    s.noeud(R * math.cos(a) + 0.08, -0.06, r"$-\dfrac{\sqrt{2}}{2}$", "north west", ORANGE)
    s.noeud(R + 0.06, 0.06, "$0$", "south west", GRIS)
    return garde("cos-x-egal-moins-racine-de-2-sur-2-dans-0-2-pi", s)


def ex3_q3():
    s = Schema()
    R = 2.4
    c = Cercle(s, 0, 0, R, h=0.75, o="north west")
    a, b = (float(k) * PI for k in EX3_Q3)
    c.verticale("v", math.cos(a), depasse=0.25)
    c.horizontale("h", 1.0, VERT, depasse=1.0)
    x, y = c.point("S1", a, ORANGE)
    s.noeud(x - 0.12, y + 0.12, rf"${tpi(EX3_Q3[0])}$", "south east", ORANGE)
    x, y = c.point("S2", -a, ORANGE)
    s.noeud(x - 0.12, y - 0.12, rf"${tpi(-EX3_Q3[0])}$", "north east", ORANGE)
    c.point("S3", b, VERT)
    s.noeud(-0.12, R + 0.1, rf"${tpi(EX3_Q3[1])}$", "south east", VERT)
    s.noeud(R * math.cos(a) - 0.1, -0.06, r"$-\dfrac{1}{2}$", "north east", ORANGE)
    s.noeud(-R - 0.45, -R - 0.75, r"$\cos x = -\dfrac{1}{2}$ : deux points", "north west", ORANGE, SANS)
    s.noeud(-R - 0.45, -R - 1.55, r"$\sin x = 1$ : un seul point", "north west", VERT, SANS)
    return garde("equation-produit-trois-solutions-sur-le-cercle", s)


def ex3_q4():
    s = Schema()
    u = 2.0                                     # π = 2 cm
    X = lambda k: float(k) * u
    s.fleche((-0.3, 0), (X(4) + 0.55, 0), GRIS, 0.8)
    for j in range(13):
        k = F(j, 3)
        haut = 0.16 if j % 3 == 0 else 0.09
        s.trait([(X(k), -haut), (X(k), haut)], "otMuted, line width=0.7pt")
        if j % 3 == 0:
            s.noeud(X(k), -0.22, rf"${tpi(k)}$", "north", GRIS, GRAD)
    s.noeud(X(0) - 0.02, 0, r"$\big[$", "east", NAVY)
    s.noeud(X(4) + 0.02, 0, r"$\big[$", "west", NAVY)
    sols = [EX3_Q4, 2 - EX3_Q4, EX3_Q4 + 2, 4 - EX3_Q4]
    for k in sols:
        s.t.append(rf"\fill[{VERT}] ({f3(X(k))},0) circle (2.6pt);")
        s.mesures["points"].append((f"x_{k}", float(k) * PI, X(k), 0.0, None))
        s.noeud(X(k), 0.2, rf"${tpi(k)}$", "south", VERT)
    for k0, k1, hb in ((sols[0], sols[2], 1.2), (sols[1], sols[3], 1.2)):
        s.t.append(rf"\draw[otNavy!70, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f3(X(k0))},0.95) .. controls ({f3(X(k0) + 0.6)},{f3(0.95 + hb)}) and ({f3(X(k1) - 0.6)},{f3(0.95 + hb)}) .. ({f3(X(k1))},0.95);")
        s.noeud((X(k0) + X(k1)) / 2, 0.95 + 0.75 * hb + 0.05, r"$+\,2\pi$", "south", NAVY)
    for a, b, t in ((0, 2, "premier tour"), (2, 4, "second tour")):
        s.t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, mirror, amplitude=5pt}}] ({f3(X(a) + 0.05)},-0.85) -- ({f3(X(b) - 0.05)},-0.85);")
        s.noeud((X(a) + X(b)) / 2, -1.05, t, "north", GRIS, SANS)
    return garde("cos-x-egal-un-demi-sur-deux-tours", s)


# ---------------------------------------------------------------------------
# Exercice 4 : l'horloge de la gare
# ---------------------------------------------------------------------------
def theta(m):
    """Angle θ = π/2 − πm/30 (en multiple de π)."""
    return F(1, 2) - F(m, 30)


def cadran(s, cx, cy, Rd, chiffres=(12, 3, 6, 9), police=GRAD):
    """Cadran : bord, 60 graduations (heures plus marquées), chiffres demandés."""
    s.t.append(rf"\draw[otNavy, line width=1.2pt, fill=white] ({f3(cx)},{f3(cy)}) circle ({f3(Rd)});")
    for j in range(60):
        a = PI / 2 - j * PI / 30
        r0 = Rd * (0.86 if j % 5 == 0 else 0.92)
        s.trait([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + Rd * 0.98 * math.cos(a), cy + Rd * 0.98 * math.sin(a))],
                f"otNavy, line width={0.9 if j % 5 == 0 else 0.35}pt")
    for h in chiffres:
        a = PI / 2 - h * PI / 6
        s.noeud(cx + Rd * 0.7 * math.cos(a), cy + Rd * 0.7 * math.sin(a), f"${h}$", "center", GRIS, police)


def ex4_enonce():
    s = Schema()
    k = 1.55                                    # 1 m = 1,55 cm
    h0, r = float(EX4_H0) * k, float(EX4_R) * k
    Rd = 0.95 * k
    s.t.append(r"\fill[otMuted!25] (-2.6,-0.22) rectangle (2.4,0);")
    s.trait([(-2.6, 0), (2.4, 0)], "otInk, line width=1pt")
    s.t.append(rf"\fill[otMuted!55] (-0.09,0) rectangle (0.09,{f3(h0 - Rd)});")
    cadran(s, 0, h0, Rd, chiffres=())
    s.trait([(0, h0), (0, h0 + r)], f"{NAVY}, line width=2.2pt")
    s.t.append(rf"\fill[{NAVY}] (0,{f3(h0)}) circle (2.2pt);")
    s.noeud(-0.08, h0 + r - 0.02, "$A$", "north east", NAVY)
    s.noeud(0.12, h0 - 0.05, "$O$", "north west")
    s.noeud(0.12, h0 + r / 2, rf"${nb(EX4_R)}$ m", "west", NAVY, SANS)
    s.t.append(rf"\draw[{ORANGE}, line width=1.1pt, -{{Stealth[length=2.4mm]}}] ({f3(Rd + 0.25)},{f3(h0 + 0.35)}) arc[start angle=75, end angle=15, radius={f3(Rd + 0.3)}];")
    xc = -1.9
    s.trait([(xc, 0), (xc, h0)], "cote")
    s.trait([(xc - 0.1, h0), (-0.12, h0)], "guide")
    s.noeud(xc - 0.1, h0 / 2, rf"${nb(EX4_H0)}$ m", "east", "otInk", SANS)
    s.noeud(2.35, 0.05, "sol", "south east", GRIS, SANS)
    s.mesures["horloge"] = (k, h0, r, Rd)
    return garde("horloge-de-la-gare-aiguille-des-minutes", s)


def ex4_q1():
    s = Schema()
    R = 2.2                                     # le cercle décrit par A (0,8 m)
    Rd = 2.6
    cadran(s, 0, 0, Rd, chiffres=(3, 6, 9))
    m = EX4_M[0]
    a0, a1 = PI / 2, float(theta(m)) * PI
    s.t.append(rf"\fill[otGreen, fill opacity=0.22] (0,0) -- (0,{f3(R)}) arc[start angle=90, end angle={math.degrees(a1):.3f}, radius={f3(R)}] -- cycle;")
    c = Cercle(s, 0, 0, R, axes=False, nom_o=False, trait="otNavy!35", ep=0.6)
    c.arc("arc_25", a0, a1, R, f"{VERT}, line width=2.4pt", fleche=True)
    s.trait([(0, 0), c.xy(a0)], "otNavy!45, line width=1.4pt, dash pattern=on 3pt off 2pt")
    s.trait([(0, 0), c.xy(a1)], f"{NAVY}, line width=2.2pt")
    s.t.append(rf"\fill[{NAVY}] (0,0) circle (2.2pt);")
    angle_au_centre(s, c, a1, a0, 0.6, rf"${tpi(F(m, 30))}$", 1.15)
    X, Y = c.xy((a0 + a1) / 2, Rd + 0.12)
    s.noeud(X, Y, rf"arc $\approx {arr(float(EX4_R) * m * PI / 30, 2)}$ m", "west", VERT, SANS)
    s.noeud(0, -Rd - 0.12, rf"en ${m}$ minutes : ${m} \times \dfrac{{\pi}}{{30}} = {tpi(F(m, 30))}$ rad $= {m * 6}^\circ$", "north", "otInk", SANS)
    s.mesures["horloge"] = (m, a0, a1)
    return garde("arc-parcouru-par-l-aiguille-en-25-minutes", s)


def ex4_q2():
    s = Schema()
    R = 2.7                                     # 0,8 m = 2,7 cm
    c = Cercle(s, 0, 0, R, o="south east")
    m = EX4_M[1]
    a = float(theta(m)) * PI
    c.arc("tour_20", PI / 2, a + 0.16, R + 0.35, "otMuted, line width=0.8pt", fleche=True)
    X, Y = c.xy(PI / 4, R + 0.47)
    s.noeud(X, Y, rf"${m}$ min", "south west", GRIS, SANS)
    c.guide_x(a)
    c.guide_y(a)
    c.point("A", a, NAVY, "$A$", rayon=NAVY)
    angle_au_centre(s, c, a, 0, 0.9, rf"${tpi(theta(m))}$", 1.9, VERT)
    x, y = c.xy(a)
    s.noeud(x - 0.05, 0.06, r"$0{,}4\sqrt{3}$", "south east", NAVY)
    s.noeud(-0.06, y, r"$-0{,}4$", "east", NAVY)
    s.mesures["horloge"] = (m, a, float(EX4_R) * math.cos(a), float(EX4_R) * math.sin(a))
    return garde("position-de-l-aiguille-a-20-minutes", s)


def ex4_q3():
    s = Schema()
    k = 1.5                                     # 1 m = 1,5 cm
    h0, r = float(EX4_H0) * k, float(EX4_R) * k
    Rd = 0.95 * k
    s.t.append(r"\fill[otMuted!25] (-3.2,-0.22) rectangle (2.9,0);")
    s.trait([(-3.2, 0), (2.9, 0)], "otInk, line width=1pt")
    s.t.append(rf"\fill[otMuted!55] (-0.09,0) rectangle (0.09,{f3(h0 - Rd)});")
    cadran(s, 0, h0, Rd, chiffres=())
    mesures = []
    for m, coul, xc, cote in ((EX4_M[1], NAVY, 2.25, "west"), (EX4_M[2], ORANGE, -2.45, "east")):
        a = float(theta(m)) * PI
        xa, ya = r * math.cos(a), h0 + r * math.sin(a)
        s.trait([(0, h0), (xa, ya)], f"{coul}, line width=2.2pt")
        s.t.append(rf"\fill[{coul}] ({f3(xa)},{f3(ya)}) circle (2.4pt);")
        s.trait([(xa, ya), (xc, ya)], "guide")
        s.trait([(xc, 0), (xc, ya)], "cote")
        hauteur = EX4_H0 + EX4_R * F(round(math.sin(a) * 2), 2)
        s.noeud(xc + (0.1 if cote == "west" else -0.1), ya / 2, rf"${nb(hauteur)}$ m", cote, coul, SANS)
        heure = f"$10$ h ${m}$"
        s.noeud(xc + (0.1 if cote == "west" else -0.1), ya + 0.12, heure, "south " + cote, coul, SANS)
        mesures.append((m, a, ya / k, float(hauteur)))
    s.t.append(rf"\fill[otInk] (0,{f3(h0)}) circle (1.6pt);")
    s.noeud(0.08, h0 + 0.1, "$O$", "south west")
    s.noeud(2.85, 0.05, "sol", "south east", GRIS, SANS)
    s.mesures["hauteurs"] = mesures
    s.mesures["echelle"] = (k, h0)
    return garde("hauteur-de-l-aiguille-a-10-h-20-et-10-h-45", s)


def ex4_q4():
    s = Schema()
    R = 2.4
    Rd = 2.75
    cadran(s, 0, 0, Rd, chiffres=())
    c = Cercle(s, 0, 0, R, axes=False, nom_o=False, trait="otNavy!60", ep=0.9)
    v = float((EX4_SEUIL - EX4_H0) / EX4_R)
    c.horizontale("h", v, ORANGE, depasse=0.0, xg=-Rd - 0.3, xd=Rd + 0.3)
    s.noeud(Rd + 0.35, R * v, rf"${nb(EX4_SEUIL)}$ m", "west", ORANGE, SANS)
    for cle, kth, m in (("m10", F(1, 6), 10), ("m50", F(5, 6), 50)):
        a = float(kth) * PI
        c.point(cle, a, NAVY, rayon=NAVY)
        X, Y = c.xy(a, Rd + 0.3)
        s.noeud(X, Y, rf"${m}$ min", "south west" if m == 10 else "south east", NAVY, SANS)
    s.t.append(rf"\fill[otInk] (0,0) circle (1.6pt);")
    s.noeud(0, -0.1, "$O$", "north")
    s.noeud(0, -Rd - 0.12, rf"$\theta = \dfrac{{\pi}}{{6}}$ : $m = 10$ ; $\theta = \dfrac{{5\pi}}{{6}} - 2\pi = -\dfrac{{7\pi}}{{6}}$ : $m = 50$", "north", "otInk", SANS)
    s.mesures["seuil"] = (v, R)
    return garde("hauteur-de-3-9-m-a-10-et-50-minutes", s)


def ex4_q5():
    s = Schema()
    R = 2.4
    Rd = 2.75
    cadran(s, 0, 0, Rd, chiffres=())
    c = Cercle(s, 0, 0, R, axes=False, nom_o=False, trait="otNavy!60", ep=0.9)
    v = float((EX4_SEUIL - EX4_H0) / EX4_R)
    a0, a1 = math.asin(v), PI - math.asin(v)
    c.horizontale("h", v, ORANGE, depasse=0.0, xg=-Rd - 0.3, xd=Rd + 0.3)
    c.arc("au_dessus", a0, a1, R, f"{VERT}, line width=3pt")
    for cle, a in (("m10", a0), ("m50", a1)):
        c.point(cle, a, NAVY)
    s.t.append(rf"\fill[otInk] (0,0) circle (1.6pt);")
    s.noeud(0, -0.1, "$O$", "north")
    s.noeud(Rd + 0.35, R * v, rf"${nb(EX4_SEUIL)}$ m", "west", ORANGE, SANS)
    s.noeud(0, R * 0.78, r"$\dfrac{2\pi}{3}$ rad", "center", VERT)
    s.noeud(0, R * v - 0.12, r"$20$ min", "north", VERT, SANS)
    s.noeud(0, -Rd - 0.12, r"de $m = 50$ à $60$, puis de $0$ à $10$ : $20$ minutes", "north", "otInk", SANS)
    s.mesures["arc"] = (a0, a1, R)
    return garde("aiguille-au-dessus-de-3-9-m-pendant-20-minutes", s)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Trigonométrie};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Première};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Radians et points images", "Angles associés", "Équations sur le cercle", "Type bac : une horloge"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy, r, a = 6.95, 2.35, 1.35, PI / 3
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox - r - 0.3:.2f},{oy:.2f}) -- ({ox + r + 0.35:.2f},{oy:.2f});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox:.2f},{oy - r - 0.3:.2f}) -- ({ox:.2f},{oy + r + 0.35:.2f});")
    t.append(rf"\draw[otNavy, line width=1.4pt] ({ox:.2f},{oy:.2f}) circle ({r:.2f});")
    px, py = ox + r * math.cos(a), oy + r * math.sin(a)
    t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.6pt] ({px:.3f},{oy:.2f}) -- ({px:.3f},{py:.3f}) -- ({ox:.2f},{py:.3f});")
    t.append(rf"\draw[otGreenDark, line width=2.2pt] ({ox:.2f},{oy:.2f}) -- ({px:.3f},{oy:.2f});")
    t.append(rf"\draw[otOrange!85!black, line width=2.2pt] ({ox:.2f},{oy:.2f}) -- ({ox:.2f},{py:.3f});")
    t.append(rf"\draw[otNavy, line width=0.9pt] ({ox:.2f},{oy:.2f}) -- ({px:.3f},{py:.3f});")
    t.append(rf"\fill[otNavy] ({px:.3f},{py:.3f}) circle (0.075);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "enroulement-de-la-droite-des-reels-sur-le-cercle-trigonometrique": ex1_enonce(),
    "conversion-165-degres-et-7-pi-sur-8-radian": ex1_q1(),
    "arc-de-6-cm-sur-un-cercle-de-rayon-4-cm": ex1_q2(),
    "points-images-de-23-pi-sur-4-et-de-moins-19-pi-sur-6": ex1_q3(),
    "coordonnees-des-points-m-et-n-sur-le-cercle": ex1_q4(),
    "angles-associes-x-moins-x-pi-moins-x-pi-plus-x": ex2_enonce(),
    "sinus-de-moins-3-pi-sur-4-et-cosinus-de-10-pi-sur-3": ex2_q1(),
    "sinus-de-5-pi-sur-14-egal-cosinus-de-pi-sur-7": ex2_q2(),
    "simplifier-avec-les-angles-associes": ex2_q3(),
    "sinus-8-sur-17-et-cosinus-moins-15-sur-17": ex2_q4(),
    "resoudre-cos-x-egal-a-et-sin-x-egal-a-sur-le-cercle": ex3_enonce(),
    "sin-x-egal-racine-de-3-sur-2-deux-solutions": ex3_q1(),
    "cos-x-egal-moins-racine-de-2-sur-2-dans-0-2-pi": ex3_q2(),
    "equation-produit-trois-solutions-sur-le-cercle": ex3_q3(),
    "cos-x-egal-un-demi-sur-deux-tours": ex3_q4(),
    "horloge-de-la-gare-aiguille-des-minutes": ex4_enonce(),
    "arc-parcouru-par-l-aiguille-en-25-minutes": ex4_q1(),
    "position-de-l-aiguille-a-20-minutes": ex4_q2(),
    "hauteur-de-l-aiguille-a-10-h-20-et-10-h-45": ex4_q3(),
    "hauteur-de-3-9-m-a-10-et-50-minutes": ex4_q4(),
    "aiguille-au-dessus-de-3-9-m-pendant-20-minutes": ex4_q5(),
    "carte-exercices-trigonometrie-premiere": carte(),
}
