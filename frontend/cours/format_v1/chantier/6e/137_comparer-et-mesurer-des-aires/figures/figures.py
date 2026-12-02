# -*- coding: utf-8 -*-
r"""Figures de la notion 137 « Comparer et mesurer des aires » (6e), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion> [--planche]
Conventions : énoncé = données seules (bleu marine, surfaces en bleu pâle) ; corrigé =
éléments de réponse en vert (otGreenDark) : pavages, demi-carreaux, découpages,
morceaux déplacés, longueurs trouvées. Orange = morceau déplacé ou partie retirée
dans le cours, unités d'aire de l'exercice 3402.
- Quadrillages : chaque figure est dessinée dans un repère où 1 unité = 1 carreau
  (x = y = S cm) ; le quadrillage est tracé avec step=1 : il est donc exactement
  aligné sur les sommets des figures (coordonnées entières).
- Figures cotées : dessinées à l'échelle (1 m ou 1 cm réel = k cm sur la figure).
Toutes les données géométriques (polygones, carreaux, demi-carreaux, cotes) sont
rangées dans DONNEES et recontrôlées par verif_137.py (aires par la formule du
lacet, comptage des carreaux, inclusion de C dans D…).
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  nom/.style={text=otNavy,inner sep=1pt,font=\large},
  nomV/.style={text=otGreenDark,inner sep=1pt,font=\large},
  txt/.style={font=\normalsize,inner sep=1pt,text=otInk},
  txtV/.style={font=\normalsize,inner sep=1pt,text=otGreenDark},
  txtO/.style={font=\normalsize,inner sep=1pt,text=otOrange!75!black},
  mot/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=1pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt,text=otMuted},
  quad/.style={otRule,line width=.5pt},
  quadF/.style={otNavy!30,line width=.45pt},
  bord/.style={otNavy,line width=1.1pt,line join=round},
  bordV/.style={otGreenDark,line width=1.7pt,line join=round},
  coupe/.style={otNavy,line width=.85pt,dash pattern=on 3pt off 2pt},
  coupeV/.style={otGreenDark,line width=1.05pt,dash pattern=on 3.5pt off 2pt},
  coupeO/.style={otOrange!85!black,line width=1pt,dash pattern=on 3.5pt off 2pt},
  flecheV/.style={otGreenDark,line width=.95pt,-{Stealth[length=2.6mm]}},
  flecheO/.style={otOrange!85!black,line width=.95pt,-{Stealth[length=2.6mm]}},
  coteV/.style={otGreenDark!55,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteVTexte/.style={fill=white,inner sep=1.2pt,text=otGreenDark,font=\normalsize},
}
"""

FIGURES = {}
DONNEES = {}

SKY = "otSky"
DEMI = "otGreen!45"
VERT = "otGreenDark"
ORANGE = "otOrange!85!black"
ORF = "otOrange!28"


def f(x):
    s = ("%.3f" % x).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def P(p):
    return "(%s,%s)" % (f(p[0]), f(p[1]))


def chemin(pts, ferme=True):
    return " -- ".join(P(p) for p in pts) + (" -- cycle" if ferme else "")


def translate(pts, dx, dy):
    return [(x + dx, y + dy) for (x, y) in pts]


class Fig:
    """Figure TikZ ; S = taille (en cm) d'une unité ; les décalages de texte sont en cm."""

    def __init__(self, S):
        self.S = S
        self.s = []

    def u(self, cm):
        return cm / self.S

    def add(self, *l):
        self.s += list(l)

    def code(self):
        return "\n".join([r"\begin{tikzpicture}[x=%scm,y=%scm,line cap=round,line join=round]" % (f(self.S), f(self.S))]
                         + self.s + [r"\end{tikzpicture}"])

    # ------------------------------------------------------------ tracés de base
    def fill(self, pts, coul=SKY):
        self.add(r"\fill[%s] %s;" % (coul, chemin(pts)))

    def poly(self, pts, style="bord", ferme=True):
        self.add(r"\draw[%s] %s;" % (style, chemin(pts, ferme)))

    def seg(self, p, q, style="bord"):
        self.add(r"\draw[%s] %s -- %s;" % (style, P(p), P(q)))

    def grille(self, x0, y0, x1, y1, style="quad"):
        self.add(r"\draw[%s,step=1] %s grid %s;" % (style, P((x0, y0)), P((x1, y1))))

    def cellules(self, cells, coul=SKY):
        for (i, j) in cells:
            self.add(r"\fill[%s] (%d,%d) rectangle (%d,%d);" % (coul, i, j, i + 1, j + 1))

    def demis(self, tris, coul=DEMI):
        for t in tris:
            self.fill(t, coul)

    def texte(self, p, t, style="txt", anchor=None):
        a = ",anchor=%s" % anchor if anchor else ""
        self.add(r"\node[%s%s] at %s {%s};" % (style, a, P(p), t))

    def angle_droit(self, a, b, c, taille=0.2):
        """Angle droit en b (taille en cm)."""
        t = self.u(taille)

        def unit(p, q):
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            return ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        ua, uc = unit(b, a), unit(b, c)
        p1 = (b[0] + t * ua[0], b[1] + t * ua[1])
        p3 = (b[0] + t * uc[0], b[1] + t * uc[1])
        p2 = (p1[0] + t * uc[0], p1[1] + t * uc[1])
        self.add(r"\draw[otNavy,line width=.6pt] %s -- %s -- %s;" % (P(p1), P(p2), P(p3)))

    def cote(self, p, q, t, off=0.42, vert=False, rot=False):
        """Cote parallèle à [pq], décalée de off cm vers la gauche du sens p → q.

        Cote verticale à texte horizontal : le décalage est augmenté pour que le texte
        (largeur estimée) ne touche pas le côté coté. rot=True : texte tourné le long de la cote.
        """
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        if abs(dx) < 1e-9 and not rot and off != 0:
            import re as _re
            visible = _re.sub(r"\\[a-z]+|[${}]", "", t)
            mini = 0.19 * len(visible) / 2 + 0.14
            off = math.copysign(max(abs(off), mini), off)
        o = self.u(off)
        g, d = self.u(0.07), self.u(0.1)
        a = (p[0] + nx * o, p[1] + ny * o)
        b = (q[0] + nx * o, q[1] + ny * o)
        st, sty = ("coteV", "coteVTexte") if vert else ("cote", "coteTexte")
        col = "otGreenDark!60" if vert else "otMuted!70"
        self.add(r"\draw[%s,line width=.4pt] %s -- %s %s -- %s;" % (
            col, P((p[0] + nx * g, p[1] + ny * g)), P((a[0] + nx * d, a[1] + ny * d)),
            P((q[0] + nx * g, q[1] + ny * g)), P((b[0] + nx * d, b[1] + ny * d))))
        r = ",rotate=90" if rot else ""
        self.add(r"\draw[%s] %s -- %s node[midway,%s%s] {%s};" % (st, P(a), P(b), sty, r, t))


def aire_poly(pts):
    s = 0
    for k in range(len(pts)):
        x1, y1 = pts[k]
        x2, y2 = pts[(k + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def perim_poly(pts):
    return sum(math.hypot(pts[(k + 1) % len(pts)][0] - pts[k][0], pts[(k + 1) % len(pts)][1] - pts[k][1])
               for k in range(len(pts)))


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def cells_rect(x0, y0, x1, y1):
    return [(i, j) for j in range(y0, y1) for i in range(x0, x1)]


# =================================================================== COURS
# --------------------------------------------------------------- 1. comparer sans mesurer
def cours_comparer():
    F = Fig(0.6)
    Q = [(0, 0), (4.2, 0.2), (4.6, 2.4), (2.6, 3.4), (0.3, 2.6)]
    Pp = [(0.9, 0.7), (2.9, 0.6), (3.3, 2.2), (1.4, 2.5)]
    F.fill(Q)
    F.poly(Q)
    F.fill(Pp, ORF)
    F.poly(Pp, "coupeO")
    F.texte((2.05, 1.5), "$P$", "nom")
    F.texte((3.85, 1.15), "$Q$", "nom")
    F.texte((2.3, -0.65), "Superposition", "mot")
    dx = 6.6
    chev = translate([(0, 0), (4, 0), (5, 1), (4, 2), (0, 2), (1, 1)], dx, 0.5)
    pointe = translate([(4, 0), (5, 1), (4, 2)], dx, 0.5)
    encoche = translate([(0, 0), (1, 1), (0, 2)], dx, 0.5)
    F.fill(chev)
    F.fill(pointe, ORF)
    F.poly(encoche, "coupeO")
    F.seg((dx + 4, 0.5), (dx + 4, 2.5), "coupeO")
    F.poly(chev)
    F.add(r"\draw[flecheO] (%s,2.75) .. controls (%s,3.9) and (%s,3.9) .. (%s,1.75);" % (
        f(dx + 4.55), f(dx + 3.4), f(dx + 1.2), f(dx + 0.38)))
    F.texte((dx + 2.5, -0.65), "Découpage et recollement", "mot")
    FIGURES["cours_comparer"] = F.code()
    DONNEES["cours_comparer"] = {"Q": Q, "P": Pp, "chevron": [(0, 0), (4, 0), (5, 1), (4, 2), (0, 2), (1, 1)]}


# --------------------------------------------------------------- 2. pavage d'un parallélogramme
PARA = [(1, 1), (5, 1), (7, 3), (3, 3)]
PARA_ENTIERS = [(2, 1), (3, 1), (4, 1), (3, 2), (4, 2), (5, 2)]
PARA_DEMIS = [[(1, 1), (2, 1), (2, 2)], [(5, 1), (6, 2), (5, 2)], [(2, 2), (3, 2), (3, 3)], [(6, 2), (7, 3), (6, 3)]]


def cours_pavage():
    F = Fig(0.6)
    F.cellules(PARA_ENTIERS)
    F.demis(PARA_DEMIS)
    F.grille(0, 0, 8, 4)
    F.poly(PARA)
    # légende
    F.fill(rect(9, 2.4, 10, 3.4))
    F.poly(rect(9, 2.4, 10, 3.4), "quadF")
    F.texte((10.3, 2.9), "carreau entier", "mot", "west")
    F.fill([(9, 0.6), (10, 0.6), (10, 1.6)], DEMI)
    F.poly(rect(9, 0.6, 10, 1.6), "quadF")
    F.texte((10.3, 1.1), "demi-carreau", "mot", "west")
    FIGURES["cours_pavage"] = F.code()
    DONNEES["cours_pavage"] = {"poly": PARA, "entiers": PARA_ENTIERS, "demis": PARA_DEMIS}


# --------------------------------------------------------------- 3. deux unités
def cours_unites():
    F = Fig(0.52)
    R = rect(0, 0, 4, 2)
    F.fill(R)
    F.grille(0, 0, 4, 2, "quadF")
    F.poly(R)
    F.texte((2, -0.7), "$8$ carreaux", "txt")
    dx = 6
    R2 = translate(R, dx, 0)
    F.fill(R2)
    for (x0, y0) in [(0, 0), (2, 0), (0, 1), (2, 1)]:
        F.add(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (ORF, f(dx + x0 + 0.08), f(y0 + 0.08), f(dx + x0 + 1.92), f(y0 + 0.92)))
        F.add(r"\draw[%s,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (ORANGE, f(dx + x0 + 0.08), f(y0 + 0.08), f(dx + x0 + 1.92), f(y0 + 0.92)))
    F.poly(R2)
    F.texte((dx + 2, -0.7), "$4$ dominos", "txt")
    # unités
    F.fill(rect(11.5, 1.3, 12.5, 2.3))
    F.poly(rect(11.5, 1.3, 12.5, 2.3), "quadF")
    F.texte((13.0, 1.8), "un carreau", "petit", "west")
    F.add(r"\fill[%s] (11.5,-0.3) rectangle (13.5,0.7);" % ORF)
    F.add(r"\draw[%s,line width=.9pt] (11.5,-0.3) rectangle (13.5,0.7);" % ORANGE)
    F.seg((12.5, -0.3), (12.5, 0.7), "quadF")
    F.texte((14.0, 0.2), "un domino", "petit", "west")
    FIGURES["cours_unites"] = F.code()
    DONNEES["cours_unites"] = {"rectangle": (4, 2), "domino": 2}


# --------------------------------------------------------------- 4. 1 dm² = 100 cm²
def carre_100(nom, unite_cote, unite_petit, total, corrige=False, S=0.36):
    F = Fig(S)
    F.fill(rect(0, 0, 10, 10))
    if corrige:
        F.fill(rect(0, 0, 10, 1), "otGreen!30")
    F.fill(rect(0, 0, 1, 1), "otGreen!70" if corrige else "otGreen!45")
    F.grille(0, 0, 10, 10, "quadF")
    F.poly(rect(0, 0, 10, 10))
    F.cote((10, 0), (0, 0), "$1$ %s $= 10$ %s" % (unite_cote, unite_petit), 0.42)
    F.cote((0, 0), (0, 10), "$1$ %s" % unite_cote, 0.42)
    return F


def cours_dm2():
    F = carre_100("cours_dm2", "dm", "cm", 100)
    F.texte((11.2, 8.2), "$1$ petit carré :", "txt", "west")
    F.texte((11.2, 6.9), "$1$ cm²", "txt", "west")
    F.texte((11.2, 4.6), "$10$ rangées de $10$ :", "txt", "west")
    F.texte((11.2, 3.3), "$1$ dm² $= 100$ cm²", "txt", "west")
    FIGURES["cours_dm2"] = F.code()
    DONNEES["cours_dm2"] = {"n": 10}


# --------------------------------------------------------------- 5. rectangle 5 × 3 pavé
def cours_rectangle():
    F = Fig(0.55)
    F.fill(rect(0, 0, 5, 3))
    F.grille(0, 0, 5, 3, "quadF")
    F.poly(rect(0, 0, 5, 3))
    F.cote((5, 0), (0, 0), "$5$ cm", 0.42)
    F.cote((0, 0), (0, 3), "$3$ cm", 0.42)
    F.texte((6, 2.2), "$3$ rangées de $5$ carreaux", "txt", "west")
    F.texte((6, 0.9), r"$3 \times 5 = 15$ cm²", "txt", "west")
    FIGURES["cours_rectangle"] = F.code()
    DONNEES["cours_rectangle"] = {"L": 5, "l": 3}


# --------------------------------------------------------------- 6. figure en L : découper / compléter
LC = [(0, 0), (7, 0), (7, 2), (3, 2), (3, 5), (0, 5)]


def cours_composee():
    F = Fig(0.4)
    # découper
    F.fill(LC)
    F.seg((0, 2), (3, 2), "coupeV")
    F.poly(LC)
    F.texte((4.6, 1.0), "$14$ cm²", "txtV")
    F.texte((1.5, 3.5), "$9$ cm²", "txtV")
    F.cote((7, 0), (0, 0), "$7$ cm", 0.4)
    F.cote((0, 0), (0, 5), "$5$ cm", 0.4)
    F.cote((7, 2), (7, 0), "$2$ cm", 0.4, vert=True)
    F.cote((0, 5), (3, 5), "$3$ cm", 0.4, vert=True)
    F.texte((3.5, -2.0), r"Découper : $14 + 9 = 23$ cm²", "txt")
    # compléter
    dx = 11.0
    Lb = translate(LC, dx, 0)
    F.fill(Lb)
    coin = translate(rect(3, 2, 7, 5), dx, 0)
    F.fill(coin, ORF)
    F.poly(coin, "coupeO")
    F.poly(Lb)
    F.texte((dx + 5, 3.5), "$12$ cm²", "txtO")
    F.cote((dx + 7, 0), (dx + 0, 0), "$7$ cm", 0.4)
    F.cote((dx + 0, 0), (dx + 0, 5), "$5$ cm", 0.4)
    F.cote((dx + 3, 5), (dx + 7, 5), "$4$ cm", 0.4)
    F.cote((dx + 7, 5), (dx + 7, 2), "$3$ cm", 0.4)
    F.texte((dx + 3.5, -2.0), r"Compléter : $35 - 12 = 23$ cm²", "txt")
    FIGURES["cours_composee"] = F.code()
    DONNEES["cours_composee"] = {"L": LC}


# --------------------------------------------------------------- 7. aire et périmètre
def forme_cellules(F, x0, y0, w, h):
    R = rect(x0, y0, x0 + w, y0 + h)
    F.fill(R)
    F.grille(x0, y0, x0 + w, y0 + h, "quadF")
    F.poly(R)


def cours_aire_perimetre():
    F = Fig(0.5)
    # même aire
    yA = 5.4
    F.texte((-0.1, yA + 2.8), "Même aire", "mot", "west")
    forme_cellules(F, 0, yA, 3, 2)
    forme_cellules(F, 5, yA, 6, 1)
    F.texte((1.5, yA - 0.7), "$6$ cm² ; $P = 10$ cm", "txt")
    F.texte((8, yA - 0.7), "$6$ cm² ; $P = 14$ cm", "txt")
    # même périmètre
    yB = -0.6
    F.texte((-0.1, yB + 3.8), "Même périmètre", "mot", "west")
    forme_cellules(F, 0, yB, 3, 3)
    forme_cellules(F, 5, yB, 5, 1)
    F.texte((1.5, yB - 0.7), "$9$ cm² ; $P = 12$ cm", "txt")
    F.texte((7.5, yB - 0.7), "$5$ cm² ; $P = 12$ cm", "txt")
    FIGURES["cours_aire_perimetre"] = F.code()
    DONNEES["cours_aire_perimetre"] = {"formes": [(3, 2), (6, 1), (3, 3), (5, 1)]}


# =================================================================== EXERCICES
# --------------------------------------------------------------- 3398 comparer sans mesurer
A3398 = rect(0, 8.6, 4, 10.6)
B3398 = [(6, 8.6), (10, 8.6), (9, 10.6), (5, 10.6)]
C3398 = [(0.4, 4.4), (2.8, 4.3), (3.2, 5.8), (1.2, 6.3)]
D3398 = [(5, 4), (9.5, 4.2), (10, 6), (7.5, 6.8), (5.2, 6.2)]
DEC_C = 5.4
E3398 = rect(0, 0, 2, 2)
F3398 = [(5, 0), (9, 0), (7, 2)]


def ex3398(corrige):
    F = Fig(0.6)
    # ligne 1 : A et B
    if corrige:
        F.fill(A3398)
        F.fill([(0, 8.6), (1, 8.6), (0, 10.6)], DEMI)
        F.fill(B3398)
        F.fill([(9, 8.6), (10, 8.6), (9, 10.6)], DEMI)
    else:
        F.fill(A3398)
        F.fill(B3398)
    F.seg((1, 8.6), (0, 10.6), "coupeV" if corrige else "coupe")
    F.seg((9, 8.6), (9, 10.6), "coupeV" if corrige else "coupe")
    F.poly(A3398)
    F.poly(B3398)
    if corrige:
        F.add(r"\draw[flecheV] (0.3,10.85) .. controls (3,12.1) and (8,12.1) .. (9.35,10.85);")
    F.texte((2, 8.05), "$A$", "nom")
    F.texte((7.5, 8.05), "$B$", "nom")
    # ligne 2 : C et D
    F.fill(C3398)
    F.poly(C3398)
    F.fill(D3398)
    F.poly(D3398)
    if corrige:
        Cc = translate(C3398, DEC_C, 0)
        F.fill(Cc, DEMI)
        F.poly(Cc, "coupeV")
        F.add(r"\draw[flecheV] (3.35,5.2) -- (5.55,5.2);")
    F.texte((1.8, 3.65), "$C$", "nom")
    F.texte((7.5, 3.45), "$D$", "nom")
    # ligne 3 : E et F
    if corrige:
        F.fill(E3398)
        F.fill([(0, 0), (2, 2), (0, 2)], DEMI)
        F.fill(F3398)
        F.fill([(7, 0), (9, 0), (7, 2)], DEMI)
    else:
        F.fill(E3398)
        F.fill(F3398)
    F.seg((0, 0), (2, 2), "coupeV" if corrige else "coupe")
    F.seg((7, 0), (7, 2), "coupeV" if corrige else "coupe")
    F.poly(E3398)
    F.poly(F3398)
    if corrige:
        F.add(r"\draw[flecheV] (0.55,2.3) .. controls (3,3.6) and (7.6,3.0) .. (7.75,0.95);")
    F.texte((1, -0.55), "$E$", "nom")
    F.texte((7, -0.55), "$F$", "nom")
    return F


def ex3398_figs():
    FIGURES["ex3398_enonce"] = ex3398(False).code()
    FIGURES["ex3398_corrige"] = ex3398(True).code()
    DONNEES["ex3398"] = {"A": A3398, "B": B3398, "C": C3398, "D": D3398, "dec": DEC_C, "E": E3398, "F": F3398}


# --------------------------------------------------------------- 3399 mesurer sur quadrillage
A3399 = [(1, 1), (5, 1), (5, 2), (3, 2), (3, 3), (2, 3), (2, 4), (1, 4)]
A3399_E = [(1, 1), (2, 1), (3, 1), (4, 1), (1, 2), (2, 2), (1, 3)]
B3399 = [(6, 1), (8, 1), (8, 3), (7, 4), (6, 3)]
B3399_E = [(6, 1), (7, 1), (6, 2), (7, 2)]
B3399_D = [[(6, 3), (7, 3), (7, 4)], [(7, 3), (8, 3), (7, 4)]]
C3399 = [(9, 1), (14, 1), (12, 3), (11, 3)]
C3399_E = [(10, 1), (11, 1), (12, 1), (11, 2)]
C3399_D = [[(9, 1), (10, 1), (10, 2)], [(13, 1), (14, 1), (13, 2)], [(10, 2), (11, 2), (11, 3)], [(12, 2), (13, 2), (12, 3)]]
D3399 = rect(15, 1, 17, 4)
D3399_E = cells_rect(15, 1, 17, 4)


def ex3399(corrige):
    F = Fig(0.5)
    if corrige:
        for cells in (A3399_E, B3399_E, C3399_E, D3399_E):
            F.cellules(cells)
        for d in (B3399_D, C3399_D):
            F.demis(d)
    else:
        for p in (A3399, B3399, C3399, D3399):
            F.fill(p)
    F.grille(0, 0, 18, 5)
    for p in (A3399, B3399, C3399, D3399):
        F.poly(p)
    for x, n, a in ((3, "A", 7), (7, "B", 5), (11.5, "C", 6), (16, "D", 6)):
        F.texte((x, -0.5), "$%s$" % n, "nom")
        if corrige:
            F.texte((x, -1.35), "$%d$ cm²" % a, "txtV")
    return F


def ex3399_figs():
    FIGURES["ex3399_enonce"] = ex3399(False).code()
    FIGURES["ex3399_corrige"] = ex3399(True).code()
    DONNEES["ex3399"] = {"A": (A3399, A3399_E, []), "B": (B3399, B3399_E, B3399_D), "C": (C3399, C3399_E, C3399_D),
                         "D": (D3399, D3399_E, [])}


# --------------------------------------------------------------- 3402 différentes unités
S3402 = [(1, 1), (5, 1), (5, 3), (3, 3), (3, 5), (1, 5)]
S3402_CELLS = cells_rect(1, 1, 5, 3) + cells_rect(1, 3, 3, 5)
DOMINOS = [rect(1, 1, 3, 2), rect(3, 1, 5, 2), rect(1, 2, 3, 3), rect(3, 2, 5, 3), rect(1, 3, 3, 4), rect(1, 4, 3, 5)]
GRANDS = [rect(1, 1, 3, 3), rect(3, 1, 5, 3), rect(1, 3, 3, 5)]


def ex3402_enonce():
    F = Fig(0.5)
    F.fill(S3402)
    F.grille(0, 0, 6, 6)
    F.poly(S3402)
    F.texte((3, -0.5), "$S$", "nom")
    # unités
    F.fill(rect(8, 4, 9, 5), ORF)
    F.poly(rect(8, 4, 9, 5), "draw=%s,line width=.9pt" % ORANGE)
    F.texte((8.5, 3.45), "$u$", "nom")
    F.fill(rect(10.5, 4, 12.5, 5), ORF)
    F.seg((11.5, 4), (11.5, 5), "quadF")
    F.poly(rect(10.5, 4, 12.5, 5), "draw=%s,line width=.9pt" % ORANGE)
    F.texte((11.5, 3.45), "$v$", "nom")
    F.fill(rect(8, 0, 10, 2), ORF)
    F.seg((9, 0), (9, 2), "quadF")
    F.seg((8, 1), (10, 1), "quadF")
    F.poly(rect(8, 0, 10, 2), "draw=%s,line width=.9pt" % ORANGE)
    F.texte((9, -0.5), "$w$", "nom")
    F.poly(rect(11, 0.5, 12, 1.5), "quadF")
    F.fill([(11, 0.5), (12, 0.5), (11, 1.5)], ORF)
    F.poly([(11, 0.5), (12, 0.5), (11, 1.5)], "draw=%s,line width=.9pt" % ORANGE)
    F.texte((11.5, -0.05), "$t$", "nom")
    FIGURES["ex3402_enonce"] = F.code()


def ex3402_corrige():
    F = Fig(0.5)
    for k, (pieces, lab) in enumerate(((DOMINOS, r"$6\,v$"), (GRANDS, r"$3\,w$"), (None, r"$24\,t$"))):
        dx = 6 * k
        Sd = translate(S3402, dx, 0)
        F.fill(Sd)
        if pieces is None:
            for (i, j) in S3402_CELLS:
                F.fill([(i + dx, j), (i + dx + 1, j), (i + dx, j + 1)], DEMI)
        F.add(r"\begin{scope}\clip %s;" % chemin(Sd))
        F.grille(dx, 0, dx + 6, 6, "quadF")
        F.add(r"\end{scope}")
        if pieces is None:
            for (i, j) in S3402_CELLS:
                F.seg((i + dx + 1, j), (i + dx, j + 1), "draw=%s,line width=.55pt" % VERT)
        else:
            for n, r in enumerate(pieces, start=1):
                rr = [(x + dx, y) for (x, y) in r]
                a = (rr[0][0] + 0.09, rr[0][1] + 0.09)
                b = (rr[2][0] - 0.09, rr[2][1] - 0.09)
                F.add(r"\draw[%s,line width=1.2pt] %s rectangle %s;" % (VERT, P(a), P(b)))
                cx, cy = (rr[0][0] + rr[2][0]) / 2, (rr[0][1] + rr[2][1]) / 2
                # numéro au centre de la pièce (les lignes du quadrillage y sont très claires)
                F.texte((cx, cy), "$%d$" % n, "txtV")
        F.poly(Sd)
        F.texte((dx + 3, -0.55), lab, "txtV")
    FIGURES["ex3402_corrige"] = F.code()
    DONNEES["ex3402"] = {"S": S3402, "cells": S3402_CELLS, "dominos": DOMINOS, "grands": GRANDS}


# --------------------------------------------------------------- 3401 1 m² = 100 dm²
def ex3401_figs():
    F = carre_100("ex3401_enonce", "m", "dm", 100, corrige=False, S=0.34)
    # dans l'énoncé, pas de petit carré mis en avant
    F.s = [l for l in F.s if "otGreen!45" not in l]
    FIGURES["ex3401_enonce"] = F.code()
    G = Fig(0.34)
    G.fill(rect(0, 0, 10, 10))
    G.fill(rect(0, 0, 10, 1), "otGreen!40")
    G.grille(0, 0, 10, 10, "quadF")
    G.poly(rect(0, 0, 10, 10))
    G.add(r"\draw[%s,line width=1.3pt] (0,0) rectangle (10,1);" % VERT)
    G.cote((10, 0), (0, 0), "$1$ m $= 10$ dm", 0.42)
    G.cote((0, 0), (0, 10), "$1$ m", 0.42)
    G.texte((10.9, 0.5), "$10$ dm²", "txtV", "west")
    G.texte((10.9, 6.6), r"$10 \times 10 = 100$", "txtV", "west")
    G.texte((10.9, 5.1), "$1$ m² $= 100$ dm²", "txtV", "west")
    FIGURES["ex3401_corrige"] = G.code()


# --------------------------------------------------------------- 3404 aires de carrés et rectangles
def ex3404_enonce():
    F = Fig(1.0)
    k = 0.4  # cm par cm (figures A et B)
    A = rect(0, 0, 7 * k, 4 * k)
    B = rect(4.4, 0, 4.4 + 6 * k, 6 * k)
    m = 0.8  # cm par m (tapis)
    yC = -3.9
    C = rect(0, yC, 3.5 * m, yC + 2.4 * m)
    m2 = 1.6  # cm par m (étagère)
    D = rect(4.4, yC, 4.4 + 1.5 * m2, yC + 0.6 * m2)
    for R, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")):
        F.fill(R)
        F.poly(R)
        F.angle_droit(R[1], R[0], R[3])
        F.texte(((R[0][0] + R[2][0]) / 2, (R[0][1] + R[2][1]) / 2), "$%s$" % n, "nom")
    for k2 in range(4):
        F.add(r"\path[postaction={decorate,decoration={markings,mark=at position 0.5 with {\draw[otNavy,line width=.7pt] (0,-3.2pt) -- (0,3.2pt);}}}] %s -- %s;" % (P(B[k2]), P(B[(k2 + 1) % 4])))
    F.cote(A[1], A[0], "$7$ cm")
    F.cote(A[0], A[3], "$4$ cm")
    F.cote(B[1], B[0], "$6$ cm")
    F.cote(C[1], C[0], "$3{,}5$ m")
    F.cote(C[0], C[3], "$2{,}4$ m")
    F.cote(D[1], D[0], "$1{,}5$ m")
    F.cote(D[0], D[3], "$60$ cm")
    F.texte(((C[0][0] + C[1][0]) / 2, yC - 1.05), "le tapis", "petit")
    F.texte(((D[0][0] + D[1][0]) / 2, yC - 1.05), "l'étagère", "petit")
    FIGURES["ex3404_enonce"] = F.code()
    DONNEES["ex3404"] = {"A": (7, 4, k), "B": (6, k), "C": (3.5, 2.4, m), "D": (1.5, 0.6, m2)}


def ex3404_corrige():
    F = Fig(0.45)
    A = rect(0, 0, 7, 4)
    F.fill(A)
    F.grille(0, 0, 7, 4, "draw=otGreen,line width=.6pt")
    F.poly(A)
    F.cote((7, 0), (0, 0), "$7$ cm")
    F.cote((0, 0), (0, 4), "$4$ cm")
    F.texte((3.5, -2.05), "$4$ rangées de $7$ : $28$ cm²", "txtV")
    dx = 10.2
    D = rect(dx, 1, dx + 15 * 0.4, 1 + 6 * 0.4)
    F.fill(D)
    F.add(r"\begin{scope}\clip %s;" % chemin(D))
    for i in range(1, 15):
        F.seg((dx + 0.4 * i, 1), (dx + 0.4 * i, 1 + 2.4), "draw=otGreen,line width=.45pt")
    for j in range(1, 6):
        F.seg((dx, 1 + 0.4 * j), (dx + 6, 1 + 0.4 * j), "draw=otGreen,line width=.45pt")
    F.add(r"\end{scope}")
    F.poly(D)
    F.cote(D[1], D[0], "$15$ dm", vert=True)
    F.cote(D[0], D[3], "$6$ dm", vert=True)
    F.texte((dx + 3, -2.05), "$90$ dm² $= 0{,}9$ m²", "txtV")
    FIGURES["ex3404_corrige"] = F.code()


# --------------------------------------------------------------- 3406 figures composées
L3406 = [(0, 0), (11, 0), (11, 3), (5, 3), (5, 7), (0, 7)]


def ex3406_enonce():
    F = Fig(0.4)
    F.texte((-1.2, 9.6), "Figure 1", "mot", "west")
    F.fill(L3406)
    F.poly(L3406)
    F.cote((11, 0), (0, 0), "$11$ m")
    F.cote((0, 0), (0, 7), "$7$ m")
    F.cote((11, 3), (11, 0), "$3$ m")
    F.cote((0, 7), (5, 7), "$5$ m")
    # cadre (1 cm réel = 0,13 cm ; unités de la figure : 0,13 / 0,4)
    k = 0.13 / 0.4
    y0 = -14.2
    ext = rect(0, y0, 30 * k, y0 + 24 * k)
    photo = rect(4 * k, y0 + 4 * k, 26 * k, y0 + 20 * k)
    F.texte((-1.2, y0 + 24 * k + 1.5), "Figure 2", "mot", "west")
    F.fill(ext, "otNavy!22")
    F.fill(photo, "white")
    F.poly(ext)
    F.poly(photo, "otNavy,line width=.8pt")
    F.texte(((photo[0][0] + photo[1][0]) / 2, y0 + 9.5 * k), "photo", "petit")
    F.cote(ext[1], ext[0], "$30$ cm")
    F.cote(ext[0], ext[3], "$24$ cm")
    F.cote(photo[3], photo[2], "$22$ cm", -0.35)
    F.cote(photo[1], photo[2], "$16$ cm", -1.1)
    FIGURES["ex3406_enonce"] = F.code()
    DONNEES["ex3406"] = {"L": L3406, "cadre": (30, 24, 22, 16)}


def ex3406_corrige():
    F = Fig(0.3)
    # découper
    F.fill(L3406)
    F.seg((0, 3), (5, 3), "coupeV")
    F.poly(L3406)
    F.texte((5.5, 1.5), "$33$ m²", "txtV")
    F.texte((2.5, 5.0), "$20$ m²", "txtV")
    F.cote((11, 0), (0, 0), "$11$ m")
    F.cote((11, 3), (11, 0), "$3$ m")
    F.cote((0, 7), (5, 7), "$5$ m")
    F.cote((5, 7), (5, 3), "$4$ m", vert=True)
    F.texte((5.5, -3.0), "$33 + 20 = 53$ m²", "txtV")
    # compléter
    dx = 16.5
    Lb = translate(L3406, dx, 0)
    coin = rect(dx + 5, 3, dx + 11, 7)
    F.fill(Lb)
    F.fill(coin, ORF)
    F.poly(coin, "coupeO")
    F.poly(Lb)
    F.texte((dx + 8, 5), "$24$ m²", "txtO")
    F.texte((dx + 2.5, 3.5), "$77$ m²", "txtV")
    F.cote((dx + 11, 0), (dx, 0), "$11$ m")
    F.cote((dx, 0), (dx, 7), "$7$ m")
    F.cote((dx + 5, 7), (dx + 11, 7), "$6$ m", vert=True)
    F.cote((dx + 11, 7), (dx + 11, 3), "$4$ m", vert=True)
    F.texte((dx + 5.5, -3.0), "$77 - 24 = 53$ m²", "txtV")
    FIGURES["ex3406_corrige_L"] = F.code()
    G = Fig(0.13)
    ext = rect(0, 0, 30, 24)
    photo = rect(4, 4, 26, 20)
    G.fill(ext, "otGreen!40")
    G.fill(photo, "white")
    G.poly(ext)
    G.poly(photo, "otNavy,line width=.8pt")
    G.texte((15, 13.2), "photo", "petit")
    G.texte((15, 9.6), "$352$ cm²", "txt")
    G.cote((30, 0), (0, 0), "$30$ cm")
    G.cote((0, 0), (0, 24), "$24$ cm")
    G.texte((15, -6.6), "cadre : $720 - 352 = 368$ cm²", "txtV")
    FIGURES["ex3406_corrige_cadre"] = G.code()


# --------------------------------------------------------------- 3411 aire et périmètre
E3411 = rect(1, 1, 5, 4)
F3411 = [(6, 1), (10, 1), (10, 3), (8, 3), (8, 5), (6, 5)]
G3411 = [(11, 1), (15, 1), (15, 3), (13, 3), (13, 4), (11, 4)]
H3411 = rect(16, 1, 17, 9)
FORMES3411 = {"E": E3411, "F": F3411, "G": G3411, "H": H3411}


def ex3411(corrige):
    F = Fig(0.48)
    for p in FORMES3411.values():
        F.fill(p)
    F.grille(0, 0, 18, 10)
    for p in FORMES3411.values():
        F.poly(p, "bordV" if corrige else "bord")
    res = {"E": (12, 14), "F": (12, 16), "G": (10, 14), "H": (8, 18)}
    for n, x in (("E", 3), ("F", 8), ("G", 13), ("H", 16.5)):
        F.texte((x, -0.5), "$%s$" % n, "nom")
        if corrige:
            a, p = res[n]
            F.texte((x, -1.2), "$%d$ cm²" % a, "txt")
            F.texte((x, -1.85), "$%d$ cm" % p, "txtV")
    return F


def ex3411_figs():
    FIGURES["ex3411_enonce"] = ex3411(False).code()
    FIGURES["ex3411_corrige"] = ex3411(True).code()
    DONNEES["ex3411"] = FORMES3411


# --------------------------------------------------------------- 3417 carreler une pièce
def ex3417(corrige):
    F = Fig(1.3)   # 1 unité = 1 m
    R = rect(0, 0, 4, 3.5)
    F.fill(R)
    if corrige:
        for i in range(1, 8):
            F.seg((0.5 * i, 0), (0.5 * i, 3.5), "draw=otGreen,line width=.7pt")
        for j in range(1, 7):
            F.seg((0, 0.5 * j), (4, 0.5 * j), "draw=otGreen,line width=.7pt")
    F.add(r"\draw[otNavy,line width=2.2pt] (0,0) rectangle (4,3.5);")
    F.cote((4, 0), (0, 0), "$4$ m", 0.5)
    F.cote((0, 0), (0, 3.5), "$3{,}5$ m", 0.5)
    if corrige:
        F.cote((0, 3.5), (4, 3.5), "$8$ carreaux", 0.45, vert=True)
        F.cote((4, 0), (4, 3.5), "$7$ carreaux", -0.45, vert=True, rot=True)
    else:
        F.fill(rect(4.9, 1.5, 5.4, 2.0), "otOrange!30")
        F.poly(rect(4.9, 1.5, 5.4, 2.0), "draw=%s,line width=.9pt" % ORANGE)
        F.cote((5.4, 1.5), (4.9, 1.5), "$50$ cm", 0.38)
        F.texte((5.15, 2.35), "un carreau", "petit")
    return F


def ex3417_figs():
    FIGURES["ex3417_enonce"] = ex3417(False).code()
    FIGURES["ex3417_corrige"] = ex3417(True).code()
    DONNEES["ex3417"] = {"piece": (4, 3.5), "carreau": 0.5}


# --------------------------------------------------------------- 3403 repeindre un mur
MUR = (5, 2.6)
PORTE = (0.6, 0, 1.5, 2.1)
FENETRE = (2.9, 1.0, 4.1, 2.0)


def ex3403(corrige):
    F = Fig(1.3)
    W = rect(0, 0, *MUR)
    po = rect(*PORTE)
    fe = rect(*FENETRE)
    F.fill(W, "otGreen!40" if corrige else SKY)
    F.fill(po, "white")
    F.fill(fe, "white")
    F.poly(W)
    F.poly(po, "otNavy,line width=.9pt")
    F.poly(fe, "otNavy,line width=.9pt")
    if not corrige:
        F.seg(((FENETRE[0] + FENETRE[2]) / 2, FENETRE[1]), ((FENETRE[0] + FENETRE[2]) / 2, FENETRE[3]), "otNavy,line width=.6pt")
    F.add(r"\fill[otNavy] (1.36,1.0) circle (1.6pt);")
    F.cote((5, 0), (0, 0), "$5$ m", 0.45)
    F.cote((0, 0), (0, 2.6), "$2{,}6$ m", 0.45)
    if corrige:
        F.texte((1.05, 1.55), "porte", "petit")
        F.texte((1.05, 0.62), "$1{,}89$ m²", "txt")
        F.texte((3.5, 1.72), "fenêtre", "petit")
        F.texte((3.5, 1.3), "$1{,}2$ m²", "txt")
        F.texte((2.5, -1.0), r"surface à peindre : $13 - 1{,}89 - 1{,}2 = 9{,}91$ m²", "txtV")
    else:
        F.cote((0.6, 2.1), (1.5, 2.1), "$90$ cm", 0.3)
        F.cote((1.05, 0), (1.05, 2.1), "$2{,}10$ m", 0.0, rot=True)
        F.cote((2.9, 2.0), (4.1, 2.0), "$1{,}20$ m", 0.3)
        F.cote((4.1, 1.0), (4.1, 2.0), "$1$ m", -0.42)
    return F


def ex3403_figs():
    FIGURES["ex3403_enonce"] = ex3403(False).code()
    FIGURES["ex3403_corrige"] = ex3403(True).code()
    DONNEES["ex3403"] = {"mur": MUR, "porte": PORTE, "fenetre": FENETRE}


# --------------------------------------------------------------- 3400 jardin de l'école
JARDIN = rect(0, 0, 12, 8)
POTAGER = rect(1, 4, 6, 7)
MASSIF = [(8, 0), (12, 0), (12, 4)]
MASSIF_E = [(9, 0), (10, 0), (11, 0), (10, 1), (11, 1), (11, 2)]
MASSIF_D = [[(8, 0), (9, 0), (9, 1)], [(9, 1), (10, 1), (10, 2)], [(10, 2), (11, 2), (11, 3)], [(11, 3), (12, 3), (12, 4)]]


def ex3400(corrige):
    F = Fig(0.55)
    if corrige:
        F.fill(POTAGER, "otOrange!25")
        F.cellules(MASSIF_E)
        F.demis(MASSIF_D)
    else:
        F.fill(POTAGER, "otOrange!25")
        F.fill(MASSIF, "otRed!18")
    F.grille(0, 0, 12, 8)
    F.poly(POTAGER, "draw=%s,line width=1pt" % ORANGE)
    F.poly(MASSIF, "draw=otRed!80!black,line width=1pt")
    F.add(r"\draw[otNavy,line width=1.6pt] (0,0) rectangle (12,8);")
    if corrige:
        # étiquette + aire dans UN seul nœud (un seul fond blanc : aucun trait de quadrillage entre les deux lignes)
        F.texte((3.5, 5.55), r"potager\\[2pt]{\rmfamily\normalsize\textcolor{otGreenDark}{$15$ m²}}", "petit,align=center")
        F.texte((5, 1.5), r"pelouse\\[2pt]{\rmfamily\normalsize\textcolor{otGreenDark}{$73$ m²}}", "petit,align=center")
        F.texte((10.5, 5.2), r"massif\\[2pt]{\rmfamily\normalsize\textcolor{otGreenDark}{$8$ m²}}", "petit,align=center")
        F.add(r"\draw[otGreenDark!70,line width=.6pt,-{Stealth[length=1.8mm]}] (10.5,4.25) -- (10.5,1.75);")
        F.cote((12, 0), (0, 0), "$12$ m", 0.45, vert=True)
        F.cote((0, 0), (0, 8), "$8$ m", 0.45, vert=True)
    else:
        F.texte((3.5, 5.5), "potager", "mot")
        F.texte((5, 1.5), "pelouse", "mot")
        F.texte((10.5, 5.3), r"massif\\de fleurs", "mot,align=center")
        F.add(r"\draw[otMuted,line width=.6pt,-{Stealth[length=1.8mm]}] (10.5,4.4) -- (10.5,1.75);")
        # échelle : un carreau = 1 m
        F.add(r"\draw[cote] (0,8.55) -- (1,8.55);")
        F.add(r"\draw[otMuted!70,line width=.4pt] (0,8.1) -- (0,8.7) (1,8.1) -- (1,8.7);")
        F.texte((1.25, 8.55), "$1$ m", "petit", "west")
    return F


def ex3400_figs():
    FIGURES["ex3400_enonce"] = ex3400(False).code()
    FIGURES["ex3400_corrige"] = ex3400(True).code()
    DONNEES["ex3400"] = {"jardin": JARDIN, "potager": POTAGER, "massif": MASSIF, "entiers": MASSIF_E, "demis": MASSIF_D}


for _fn in (cours_comparer, cours_pavage, cours_unites, cours_dm2, cours_rectangle, cours_composee,
            cours_aire_perimetre, ex3398_figs, ex3399_figs, ex3402_enonce, ex3402_corrige, ex3401_figs,
            ex3404_enonce, ex3404_corrige, ex3406_enonce, ex3406_corrige, ex3411_figs, ex3417_figs,
            ex3403_figs, ex3400_figs):
    _fn()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3400_q7():
    F = Fig(0.55)
    for x0, w, h, titre, bord in ((0, 5, 3, "actuel : $5$ m sur $3$ m", "$16$ m"),
                                  (7.2, 7.5, 2, "nouveau : $7{,}5$ m sur $2$ m", "$19$ m")):
        R = rect(x0, 0, x0 + w, h)
        F.fill(R, "otOrange!25")
        F.grille(x0, 0, x0 + w, h, "quadF")
        F.poly(R, "bordV")
        F.texte((x0, 3.7), titre, "mot", "west")
        F.texte((x0, -0.45), r"aire : $15$ m²", "txtV", "north west")
        F.texte((x0, -1.35), r"bordure : %s" % bord, "txtV", "north west")
    F.texte((0, -2.4), r"un carreau : $1$ m² ; même aire, mais pas le même périmètre", "petit", "north west")
    FIGURES["ex3400_q7_corrige"] = F.code()
    DONNEES["ex3400_q7"] = {"actuel": (5, 3), "nouveau": (7.5, 2)}


ex3400_q7()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
