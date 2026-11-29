# -*- coding: utf-8 -*-
"""Figures de la notion « Sources, formes et conversions d'énergie » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaînes énergétiques avec réservoirs (ellipses) et convertisseurs (rectangles), flèches de transfert colorées
selon la forme d'énergie et légendées à côté du trait ; conservation de l'énergie (reçue = utile + perdue) ; E = P × t avec
des unités cohérentes (W et s pour des joules, kW et h pour des kWh). Les énoncés ne portent pas la réponse.
"""
from collections import Counter
import math
import random

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!85!black},
  rappel/.style={otMuted,line width=0.45pt},
  verre/.style={otInk!70,line width=0.8pt},
  flR/.style={red!70!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flB/.style={blue!65!black,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
  flG/.style={otMuted,line width=0.6pt,-{Stealth[length=1.6mm]}},
  agit/.style={otOrange!85!black,line width=0.6pt,-{Stealth[length=1.5mm]}},
  etat/.style={draw=otNavy,line width=0.8pt,fill=otNavy!6,rounded corners=4pt,minimum width=1.9cm,minimum height=0.8cm,
              font=\otRegular\fontsize{10}{12}\selectfont},
  cadre/.style={otInk!35,line width=0.6pt,rounded corners=3pt},
}
\usetikzlibrary{decorations.pathreplacing}
"""

FIGURES = {}
EAU, CIRE_L, CIRE_S, PARFUM = "cyan!22", "yellow!40", "yellow!55!orange!35", "otOrange!70"
MOL, SUCRE = "otNavy!55", "otOrange!75"
R = 0.13                                   # rayon d'une molécule dans les modèles (cm)
COMPTES = {}                               # figure -> nombre(s) de molécules dessinées (relu par la vérification)


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== molécules
def bille(x, y, r=R, col=MOL):
    return f"\\shade[ball color={col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def billes(pts, r=R, col=MOL):
    return "".join(bille(x, y, r, col) for x, y in pts)


def sans_chevauchement(pts, r=R, marge=1.9):
    for i, (xa, ya) in enumerate(pts):
        for xb, yb in pts[i + 1:]:
            assert math.hypot(xa - xb, ya - yb) >= marge * r - 1e-6, (xa, ya, xb, yb)
    return pts


def ordonne(n, x0, y0, par_ligne, pas=0.29):
    """Solide : n molécules alignées, par_ligne par rangée, à partir du coin (x0, y0) (centre de la 1re)."""
    return [(x0 + pas * (k % par_ligne), y0 + pas * (k // par_ligne)) for k in range(n)]


def desordonne(n, x0, y0, larg, graine, r=R, ecart=1.04, essais=14, ymax=None):
    """Liquide : n molécules au contact mais en désordre. Chaque molécule « tombe » à la verticale et se pose sur
    celles déjà en place (dépôt par gravité) : on garde la position la plus basse parmi quelques essais."""
    rnd = random.Random(graine)
    d = 2 * r * ecart
    xmin, xmax = x0 + r + 0.02, x0 + larg - r - 0.02
    pts = []
    for _ in range(n):
        meilleur = None
        for _ in range(essais):
            x = rnd.uniform(xmin, xmax)
            y = y0 + r + 0.02
            for a, b in pts:
                dx = abs(x - a)
                if dx < d:
                    y = max(y, b + math.sqrt(d * d - dx * dx))
            if meilleur is None or y < meilleur[1]:
                meilleur = (x, y)
        pts.append(meilleur)
    if ymax is not None:
        assert max(p[1] for p in pts) + r <= ymax + 1e-6, "liquide trop haut"
    return sans_chevauchement(pts, r)


def disperse(n, x0, y0, x1, y1, graine, dmin=0.62, r=R):
    """Gaz : n molécules éloignées les unes des autres, n'importe où dans le rectangle."""
    rnd = random.Random(graine)
    for _ in range(200):                              # on recommence tant que le tirage se bloque
        pts = []
        while len(pts) < n:
            # « meilleur candidat » : parmi 40 tirages, celui qui est le plus loin des molécules déjà placées
            cands = [(rnd.uniform(x0 + r + 0.03, x1 - r - 0.03), rnd.uniform(y0 + r + 0.03, y1 - r - 0.03)) for _ in range(40)]
            x, y = max(cands, key=lambda c: min((math.hypot(c[0] - a, c[1] - b) for a, b in pts), default=9))
            if pts and min(math.hypot(x - a, y - b) for a, b in pts) < dmin:
                break
            pts.append((x, y))
        if len(pts) == n:
            return pts
    raise AssertionError("place insuffisante")


def fleches_agitation(pts, longueur=0.28, graine=3, r=R, centre=None):
    """Petites flèches orange : sens du mouvement de chaque molécule. Avec centre=(x, y), chaque flèche part
    à peu près vers l'intérieur de la boîte (± 60°) pour ne jamais traverser une paroi."""
    rnd = random.Random(graine)
    s = ""
    for x, y in pts:
        if centre:
            a = math.atan2(centre[1] - y, centre[0] - x) + rnd.uniform(-1.05, 1.05)
        else:
            a = rnd.uniform(0, 2 * math.pi)
        c, d = math.cos(a), math.sin(a)
        s += f"\\draw[agit] ({x + (r + 0.03) * c:.3f},{y + (r + 0.03) * d:.3f}) -- ({x + (r + longueur) * c:.3f},{y + (r + longueur) * d:.3f});\n"
    return s


def zoom_liquide(cx, cy, RR, graine):
    """Molécules d'un liquide vues dans une loupe circulaire : dépôt par gravité dans le carré, puis on garde
    les molécules entièrement à l'intérieur du cercle."""
    n = int(4 * RR * RR / (0.27 * 0.24)) + 40
    pts = desordonne(n, cx - RR, cy - RR - 0.02, 2 * RR, graine)
    return [p for p in pts if math.hypot(p[0] - cx, p[1] - cy) <= RR - R - 0.04]


def boite(x0, y0=0.0, larg=1.9, haut=1.9):
    return f"\\draw[otInk!70,line width=0.8pt] ({x0:.2f},{y0 + haut:.2f}) -- ({x0:.2f},{y0:.2f}) -- ({x0 + larg:.2f},{y0:.2f}) -- ({x0 + larg:.2f},{y0 + haut:.2f});\n"


def boite_fermee(x0, y0=0.0, larg=1.9, haut=1.9):
    return f"\\draw[otInk!70,line width=0.8pt] ({x0:.2f},{y0:.2f}) rectangle ({x0 + larg:.2f},{y0 + haut:.2f});\n"


def etat_boite(x0, etat, n=None, graine=1, larg=1.9, haut=1.9, agitation=False, y0=0.0):
    """Une boîte et ses molécules ; renvoie (code, nombre de molécules)."""
    if etat == "solide":
        pts = ordonne(n or 24, x0 + 0.2, y0 + 0.15, 6)
    elif etat == "liquide":
        pts = desordonne(n or 21, x0, y0, larg, graine)
    else:
        pts = disperse(n or 7, x0, y0, x0 + larg, y0 + haut, graine)
    s = boite(x0, y0, larg, haut) + billes(pts)
    if agitation and etat == "gaz":
        s += fleches_agitation(pts, graine=graine, centre=(x0 + larg / 2, y0 + haut / 2))
    return s, len(pts)


# ====================================================================== dessins d'objets
def becher(x, y, liquides, nom=None, larg=1.2, haut=1.5):
    s = ""
    yy = y
    for h, c in liquides:
        s += f"\\fill[{c}] ({x - larg / 2 + 0.03:.2f},{yy:.2f}) rectangle ({x + larg / 2 - 0.03:.2f},{yy + h:.2f});\n"
        yy += h
    s += f"\\draw[verre] ({x - larg / 2:.2f},{y + haut:.2f}) -- ({x - larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y + haut:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def balance(x, y, affiche, nom=None, col="otInk"):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.8:.2f},{y + 0.55:.2f}) rectangle ({x + 0.8:.2f},{y + 0.63:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.7:.2f},{y + 0.1:.2f}) rectangle ({x + 0.7:.2f},{y + 0.45:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text={col}] at ({x:.2f},{y + 0.275:.3f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def flacon(x, y, contenu, h=1.25):
    """Flacon fermé posé en (x, y) : contenu 'glace' (un glaçon), 'eau', 'parfum' ou None."""
    s = f"\\draw[otInk!70,line width=0.7pt,rounded corners=3pt] ({x - 0.55:.2f},{y:.2f}) rectangle ({x + 0.55:.2f},{y + h:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!70,line width=0.6pt] ({x - 0.38:.2f},{y + h:.2f}) rectangle ({x + 0.38:.2f},{y + h + 0.2:.2f});\n"
    if contenu == "glace":
        s += f"\\filldraw[fill=cyan!12,draw=cyan!50!black,line width=0.6pt,rounded corners=2pt] ({x - 0.27:.2f},{y + 0.06:.2f}) rectangle ({x + 0.27:.2f},{y + 0.58:.2f});\n"
    elif contenu == "eau":
        s += f"\\fill[{EAU}] ({x - 0.51:.2f},{y + 0.04:.2f}) rectangle ({x + 0.51:.2f},{y + 0.4:.2f});\n"
        s += f"\\draw[cyan!50!black,line width=0.6pt] ({x - 0.51:.2f},{y + 0.4:.2f}) -- ({x + 0.51:.2f},{y + 0.4:.2f});\n"
    return s


def flacon_parfum(x, y, niveau=0.55, ouvert=True):
    """Petit flacon de parfum (verre épais), bouchon posé à côté s'il est ouvert."""
    s = f"\\fill[otOrange!25] ({x - 0.32:.2f},{y + 0.05:.2f}) rectangle ({x + 0.32:.2f},{y + niveau:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt,rounded corners=4pt] ({x - 0.36:.2f},{y:.2f}) rectangle ({x + 0.36:.2f},{y + 0.85:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - 0.1:.2f},{y + 0.85:.2f}) rectangle ({x + 0.1:.2f},{y + 1.0:.2f});\n"
    if ouvert:
        s += f"\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.6pt,rounded corners=1pt] ({x + 0.5:.2f},{y:.2f}) rectangle ({x + 0.72:.2f},{y + 0.28:.2f});\n"
    else:
        s += f"\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.6pt,rounded corners=1pt] ({x - 0.11:.2f},{y + 1.0:.2f}) rectangle ({x + 0.11:.2f},{y + 1.28:.2f});\n"
    return s


def soleil(x, y, r=0.28):
    s = ""
    for k in range(8):
        a = k * math.pi / 4
        s += f"\\draw[otOrange!85!black,line width=0.8pt] ({x + (r + 0.08) * math.cos(a):.3f},{y + (r + 0.08) * math.sin(a):.3f}) -- ({x + (r + 0.24) * math.cos(a):.3f},{y + (r + 0.24) * math.sin(a):.3f});\n"
    return s + f"\\filldraw[fill=yellow!70,draw=otOrange!85!black,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def flocon(x, y, r=0.22, col="blue!55!black"):
    s = ""
    for k in range(6):
        a = k * math.pi / 3
        c, d = math.cos(a), math.sin(a)
        s += f"\\draw[{col},line width=0.7pt] ({x:.3f},{y:.3f}) -- ({x + r * c:.3f},{y + r * d:.3f});\n"
        for sg in (1, -1):
            b = a + sg * math.pi / 4
            s += f"\\draw[{col},line width=0.6pt] ({x + 0.6 * r * c:.3f},{y + 0.6 * r * d:.3f}) -- ({x + 0.6 * r * c + 0.35 * r * math.cos(b):.3f},{y + 0.6 * r * d + 0.35 * r * math.sin(b):.3f});\n"
    return s


def thermometre(x, y, h=1.5, frac=0.5, col="red!70!black"):
    """Thermomètre vertical (réservoir en (x, y)) ; frac = hauteur de la colonne (0 à 1)."""
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt,rounded corners=0.8mm] ({x - 0.07:.2f},{y + 0.05:.2f}) rectangle ({x + 0.07:.2f},{y + h:.2f});\n"
    s += f"\\fill[{col}] ({x - 0.03:.3f},{y + 0.05:.2f}) rectangle ({x + 0.03:.3f},{y + 0.12 + frac * (h - 0.2):.3f});\n"
    s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.6pt] ({x:.2f},{y:.2f}) circle (0.13);\n"
    return s


def plaque(x, y, larg=2.6, chaude=True):
    s = f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt,rounded corners=1.5pt] ({x - larg / 2:.2f},{y - 0.3:.2f}) rectangle ({x + larg / 2:.2f},{y:.2f});\n"
    if chaude:
        s += f"\\fill[red!65] ({x - 0.75:.2f},{y - 0.06:.2f}) rectangle ({x + 0.75:.2f},{y:.2f});\n"
    return s


def casserole(x, y, larg=2.0, haut=1.05, eau=0.75, couvercle=False, gouttes=False, bulles=False, plaque_=True,
              manche=0.95):
    s = plaque(x, y, larg + 0.4) if plaque_ else ""
    xa, xb = x - larg / 2, x + larg / 2
    s += f"\\fill[{EAU}] ({xa + 0.05:.2f},{y + 0.05:.2f}) rectangle ({xb - 0.05:.2f},{y + eau:.2f});\n"
    s += f"\\draw[cyan!50!black,line width=0.6pt] ({xa + 0.05:.2f},{y + eau:.2f}) -- ({xb - 0.05:.2f},{y + eau:.2f});\n"
    if bulles:
        k = larg / 2.0
        for dx, dy, rr in ((-0.6, 0.2, 0.05), (-0.25, 0.42, 0.07), (0.1, 0.18, 0.05), (0.42, 0.38, 0.08), (0.7, 0.16, 0.05),
                           (-0.48, 0.58, 0.09), (0.2, 0.6, 0.1), (-0.05, 0.36, 0.06), (0.62, 0.6, 0.07)):
            if dy * k + rr < eau - 0.04:
                s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.45pt] ({x + dx * k:.2f},{y + dy * k:.2f}) circle ({rr * k:.3f});\n"
    s += f"\\draw[otInk!80,line width=1.1pt,rounded corners=2pt] ({xa:.2f},{y + haut:.2f}) -- ({xa:.2f},{y:.2f}) -- ({xb:.2f},{y:.2f}) -- ({xb:.2f},{y + haut:.2f});\n"
    s += f"\\draw[black!75,line width=3pt,line cap=round] ({xb + 0.02:.2f},{y + haut - 0.18:.2f}) -- ({xb + manche:.2f},{y + haut - 0.05:.2f});\n"
    if couvercle:
        s += (f"\\filldraw[fill=cyan!5,draw=otInk!75,line width=0.8pt] ({xa - 0.06:.2f},{y + haut:.2f}) .. controls ({x - 0.55:.2f},{y + haut + 0.32:.2f}) "
              f"and ({x + 0.55:.2f},{y + haut + 0.32:.2f}) .. ({xb + 0.06:.2f},{y + haut:.2f}) -- cycle;\n")
        s += f"\\filldraw[fill=black!70,draw=black!80,line width=0.5pt,rounded corners=1pt] ({x - 0.15:.2f},{y + haut + 0.24:.2f}) rectangle ({x + 0.15:.2f},{y + haut + 0.36:.2f});\n"
        if gouttes:
            hw = larg / 2 + 0.06
            for f in (-0.78, -0.52, -0.26, 0.0, 0.26, 0.52, 0.78):
                dx = f * hw
                yy = y + haut + 0.24 * (1 - f * f) - 0.07
                if abs(dx) < 0.2:
                    yy = y + haut + 0.24 - 0.09
                s += f"\\fill[cyan!55!black] ({x + dx:.3f},{yy:.3f}) circle (0.04);\n"
            s += f"\\fill[cyan!55!black] ({x - 0.35 * hw:.3f},{y + haut - 0.12:.3f}) circle (0.035);\n"
    return s


def fumee(x, y, larg=1.4, haut=1.3):
    """Panache blanc de gouttelettes (visible), au-dessus d'un intervalle transparent."""
    s = ""
    k = min(larg / 1.4, haut / 1.3)
    for dx, dy, rr in ((-0.35, 0.15, 0.24), (0.05, 0.1, 0.26), (0.4, 0.2, 0.22), (-0.15, 0.48, 0.3), (0.3, 0.55, 0.27),
                       (0.0, 0.88, 0.3), (-0.35, 0.95, 0.22), (0.38, 1.0, 0.22)):
        s += f"\\filldraw[fill=otInk!9,draw=otInk!28,line width=0.4pt] ({x + dx * larg / 1.4:.2f},{y + dy * haut / 1.3:.2f}) circle ({rr * k:.3f});\n"
    return s


def lunettes(x, y, buee=False, r=0.42, gouttes_=True):
    s = ""
    for dx in (-0.55, 0.55):
        fill = "otInk!14" if buee else "cyan!5"
        s += f"\\filldraw[fill={fill},draw=otInk!85,line width=1.4pt] ({x + dx:.2f},{y:.2f}) circle ({r});\n"
        if buee and gouttes_:
            for ex, ey in ((-0.2, 0.12), (0.05, 0.22), (0.18, -0.05), (-0.08, -0.18), (0.22, 0.15), (-0.22, -0.08), (0.02, 0.0)):
                s += f"\\fill[otInk!45] ({x + dx + ex:.3f},{y + ey:.3f}) circle (0.025);\n"
    s += f"\\draw[otInk!85,line width=1.4pt] ({x - 0.55 + r:.2f},{y + 0.05:.2f}) .. controls ({x - 0.05:.2f},{y + 0.22:.2f}) and ({x + 0.05:.2f},{y + 0.22:.2f}) .. ({x + 0.55 - r:.2f},{y + 0.05:.2f});\n"
    s += f"\\draw[otInk!85,line width=1.4pt] ({x - 0.55 - r:.2f},{y + 0.1:.2f}) -- ({x - 1.25:.2f},{y + 0.2:.2f});\n"
    s += f"\\draw[otInk!85,line width=1.4pt] ({x + 0.55 + r:.2f},{y + 0.1:.2f}) -- ({x + 1.25:.2f},{y + 0.2:.2f});\n"
    return s


PEAU, CHEVEUX, PANTALON = "orange!30!white", "brown!65!black", "blue!45!black"


def personnage(x, y, h=1.2, haut="otOrange!75", sens=1):
    """Silhouette pleine debout, pieds en (x, y)."""
    L = lambda f: f"{f * h:.3f}cm"
    s = ""
    for dx in (-0.055, 0.055):
        s += f"\\draw[{PANTALON},line width={L(0.1)},line cap=round] ({x + dx * h:.3f},{y + 0.47 * h:.3f}) -- ({x + 1.4 * dx * h:.3f},{y + 0.06 * h:.3f});\n"
        s += f"\\fill[black!80] ({x + 1.4 * dx * h + sens * 0.03 * h:.3f},{y + 0.03 * h:.3f}) ellipse ({0.06 * h:.3f} and {0.03 * h:.3f});\n"
    s += f"\\fill[{haut},rounded corners={L(0.05)}] ({x - 0.11 * h:.3f},{y + 0.44 * h:.3f}) rectangle ({x + 0.11 * h:.3f},{y + 0.8 * h:.3f});\n"
    s += f"\\fill[{PEAU}] ({x:.3f},{y + 0.905 * h:.3f}) circle ({0.088 * h:.3f});\n"
    s += f"\\fill[{CHEVEUX}] ({x - 0.09 * h:.3f},{y + 0.92 * h:.3f}) arc[start angle=170,end angle=10,radius={0.092 * h:.3f}] -- cycle;\n"
    for t, e in (((x - 0.15 * h, y + 0.5 * h), (x - 0.09 * h, y + 0.76 * h)), ((x + 0.15 * h, y + 0.5 * h), (x + 0.09 * h, y + 0.76 * h))):
        s += f"\\draw[{haut},line width={L(0.075)},line cap=round] ({e[0]:.3f},{e[1]:.3f}) -- ({t[0]:.3f},{t[1]:.3f});\n"
        s += f"\\fill[{PEAU}] ({t[0]:.3f},{t[1]:.3f}) circle ({0.04 * h:.3f});\n"
    return s


# ====================================================================== courbes
XLAB = "xlabel style={at={(axis description cs:0.5,0)},anchor=north,yshift=-15pt}, "


def courbe(series, xmax, ymin, ymax, xtick, ytick, xlabel="temps $t$ (min)", ylabel="$\\theta$ (°C)", width="6.3cm",
           height="5.0cm", extra="", points=False):
    s = (f"\\begin{{axis}}[otWeb, axis lines=left, width={width}, height={height}, xmin=0, xmax={xmax}, ymin={ymin}, ymax={ymax}, "
         f"xtick={{{xtick}}}, ytick={{{ytick}}}, grid=major, clip=false, "
         f"xlabel={{{xlabel}}}, ylabel={{{ylabel}}}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    for pts, col, ep in series:
        coords = " ".join(f"({t:g},{th:g})" for t, th in pts)
        mark = ",mark=*,mark size=1.4pt" if points else ""
        s += f"\\addplot[{col},line width={ep}{mark}] coordinates {{{coords}}};\n"
    return tikz(s + extra + "\\end{axis}\n")


# ====================================================================== triangle des changements d'état
ETATS = {"S": (0.0, 0.0, "solide"), "L": (6.0, 0.0, "liquide"), "G": (3.0, 3.8, "gaz")}
CHANGEMENTS = [("S", "L", "fusion", True), ("L", "S", "solidification", False),
               ("L", "G", "vaporisation", True), ("G", "L", "liquéfaction", False),
               ("S", "G", "sublimation", True), ("G", "S", "condensation", False)]
NUMEROS = {"fusion": 1, "vaporisation": 2, "sublimation": 3, "solidification": 4, "liquéfaction": 5, "condensation": 6}


def triangle(surligne=None, reperes=None, legende=True, noms=True):
    """surligne : noms des changements mis en valeur (les autres en gris) ; reperes : {nom: texte du repère}."""
    s = ""
    for k, (x, y, nom) in ETATS.items():
        s += f"\\node[etat] ({k}) at ({x},{y}) {{{nom}}};\n"
    cx, cy = 3.0, 1.27
    for a, b, nom, endo in CHANGEMENTS:
        (xa, ya, _), (xb, yb, _) = ETATS[a], ETATS[b]
        ux, uy = (xb - xa), (yb - ya)
        L = math.hypot(ux, uy)
        ux, uy = ux / L, uy / L
        nx, ny = -uy, ux
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        vers_ext = 1 if (nx * (mx - cx) + ny * (my - cy)) > 0 else -1
        cote = vers_ext if endo else -vers_ext
        o = 0.16 * cote
        d0, d1 = 1.05, 1.05
        if a == "G" or b == "G":
            d0, d1 = (0.75, 1.05) if a == "G" else (1.05, 0.75)
        x0, y0 = xa + ux * d0 + nx * o, ya + uy * d0 + ny * o
        x1, y1 = xb - ux * d1 + nx * o, yb - uy * d1 + ny * o
        actif = surligne is None or nom in surligne
        st = ("flR" if endo else "flB") if actif else "flG"
        s += f"\\draw[{st}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
        rep = (reperes or {}).get(nom, str(NUMEROS[nom]))
        if actif:
            lx, ly = mx + nx * 0.45 * cote, my + ny * 0.45 * cote
            s += f"\\node[{'legR' if endo else 'legB'},circle,draw,inner sep=0.8pt,minimum size=0.42cm] at ({lx:.3f},{ly:.3f}) {{{rep}}};\n"
    y0 = -0.95
    if noms:
        rouges = [n for n in ("fusion", "vaporisation", "sublimation") if surligne is None or n in surligne]
        bleus = [n for n in ("solidification", "liquéfaction", "condensation") if surligne is None or n in surligne]
        for k, nom in enumerate(rouges):
            s += f"\\node[legR,anchor=west] at (-0.9,{y0 - 0.45 * k:.2f}) {{{(reperes or {}).get(nom, NUMEROS[nom])} : {nom}}};\n"
        for k, nom in enumerate(bleus):
            s += f"\\node[legB,anchor=west] at (3.3,{y0 - 0.45 * k:.2f}) {{{(reperes or {}).get(nom, NUMEROS[nom])} : {nom}}};\n"
        y0 -= 0.45 * max(len(rouges), len(bleus)) + 0.1
    if legende:
        s += f"\\draw[flR] (-0.9,{y0:.2f}) -- (-0.3,{y0:.2f});\n\\node[legR,anchor=west] at (-0.25,{y0:.2f}) {{il faut chauffer : le corps reçoit de l’énergie}};\n"
        s += f"\\draw[flB] (-0.9,{y0 - 0.45:.2f}) -- (-0.3,{y0 - 0.45:.2f});\n\\node[legB,anchor=west] at (-0.25,{y0 - 0.45:.2f}) {{il faut refroidir : le corps cède de l’énergie}};\n"
    return tikz(s)



# ###################################################################### PROPRE AU CHAPITRE (énergie)
COUL = {"électrique": "blue!65!black", "lumineuse": "orange!85!black", "thermique": "red!75!black", "de mouvement": "otGreenDark",
        "chimique": "violet!70!black", "de position": "brown!70!black"}


def fmt(m):
    return str(int(round(m))) if abs(m - round(m)) < 1e-9 else fr(m, 1 if abs(m * 10 - round(m * 10)) < 1e-9 else 2)


def tableau_fig(lignes, largeurs, x0=0.0, y0=0.0, entete=True, h_ligne=0.42):
    s = ""
    y = y0
    for i, ligne in enumerate(lignes):
        n = max(c.count("\\\\") + 1 for c in ligne)
        h = 0.22 + h_ligne * n
        x = x0
        for j, (c, w) in enumerate(zip(ligne, largeurs)):
            fill = "otNavy!10" if (entete and i == 0) or j == 0 else "white"
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({x:.2f},{y - h:.2f}) rectangle ({x + w:.2f},{y:.2f});\n"
            s += f"\\node[{'legN' if (entete and i == 0) else 'leg'}] at ({x + w / 2:.2f},{y - h / 2:.2f}) {{{c}}};\n"
            x += w
        y -= h
    return s


def barres_h(donnees, k, unite, h=0.4, pas=0.6, fmt_val=None):
    s = ""
    for j, (nom, v, c) in enumerate(donnees):
        y = -pas * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({max(v * k, 0.03):.3f},{y + h:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + h / 2:.2f}) {{{nom}}};\n"
        s += f"\\node[legP,anchor=west] at ({max(v * k, 0.03) + 0.1:.3f},{y + h / 2:.2f}) {{{fmt_val(v) if fmt_val else '$' + fmt(v) + '$'} {unite}}};\n"
    return s


def bloc(x, y, typ, txt, w=3.0, h=0.8):
    if typ == "res":
        return (f"\\filldraw[fill=otOrange!10,draw=otOrange!85!black,line width=0.8pt] ({x:.2f},{y:.2f}) ellipse ({w / 2:.2f} and {h / 2 + 0.05:.2f});\n"
                f"\\node[leg] at ({x:.2f},{y:.2f}) {{{txt}}};\n")
    return (f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=3pt] ({x - w / 2:.2f},{y - h / 2:.2f}) rectangle ({x + w / 2:.2f},{y + h / 2:.2f});\n"
            f"\\node[leg] at ({x:.2f},{y:.2f}) {{{txt}}};\n")


def chaine(blocs, transferts, sorties, x=0.0, y=0.0, w=3.0, pas=1.8):
    """Chaîne énergétique verticale : blocs [(type, texte)], transferts [forme], sorties [(forme, 'utile'/'perdue')]."""
    s = ""
    yy = y
    for k, (typ, txt) in enumerate(blocs):
        s += bloc(x, yy, typ, txt, w)
        if k < len(blocs) - 1:
            f = transferts[k]
            s += f"\\draw[{COUL[f]},line width=1.4pt,-{{Stealth[length=2.6mm]}}] ({x:.2f},{yy - 0.47:.2f}) -- ({x:.2f},{yy - pas + 0.47:.2f});\n"
            s += f"\\node[leg,text={COUL[f]},anchor=west] at ({x + 0.15:.2f},{yy - pas / 2:.2f}) {{énergie {f}}};\n"
            yy -= pas
    n = len(sorties)
    for i, (f, statut) in enumerate(sorties):
        dx = (i - (n - 1) / 2)
        xs = x + dx * 2.8
        s += f"\\draw[{COUL[f]},line width=1.4pt,-{{Stealth[length=2.6mm]}}] ({x + dx * 0.9:.2f},{yy - 0.42:.2f}) -- ({xs:.2f},{yy - 1.25:.2f});\n"
        s += f"\\node[leg,text={COUL[f]},anchor=north] at ({xs:.2f},{yy - 1.3:.2f}) {{énergie\\\\{f}\\\\({statut})}};\n"
    return s


def legende_chaine(x, y):
    s = f"\\filldraw[fill=otOrange!10,draw=otOrange!85!black,line width=0.8pt] ({x:.2f},{y:.2f}) ellipse (0.35 and 0.2);\n\\node[legP,anchor=west] at ({x + 0.45:.2f},{y:.2f}) {{réservoir}};\n"
    s += f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=2pt] ({x + 2.0:.2f},{y - 0.2:.2f}) rectangle ({x + 2.7:.2f},{y + 0.2:.2f});\n\\node[legP,anchor=west] at ({x + 2.8:.2f},{y:.2f}) {{convertisseur}};\n"
    return s


# ---------------------------------------------------------------------- petits dessins
def eclair(x, y, k=1.0):
    pts = [(0.1, 0.5), (-0.15, 0.0), (0.02, 0.0), (-0.1, -0.5), (0.2, 0.08), (0.03, 0.08), (0.18, 0.5)]
    return f"\\filldraw[fill=yellow!70,draw=blue!65!black,line width=0.7pt] " + " -- ".join(f"({x + a * k:.2f},{y + b * k:.2f})" for a, b in pts) + " -- cycle;\n"


def ampoule(x, y, allumee=True, k=1.0, rayons=True):
    s = ""
    if allumee and rayons:
        for a in range(0, 360, 45):
            if 200 < a < 340:
                continue
            r = math.radians(a)
            s += f"\\draw[orange!80!black,line width=0.8pt] ({x + 0.5 * k * math.cos(r):.2f},{y + 0.5 * k * math.sin(r):.2f}) -- ({x + 0.72 * k * math.cos(r):.2f},{y + 0.72 * k * math.sin(r):.2f});\n"
    s += f"\\filldraw[fill={'yellow!55' if allumee else 'white'},draw=otInk!70,line width=0.7pt] ({x:.2f},{y:.2f}) circle ({0.38 * k:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] ({x - 0.15 * k:.2f},{y - 0.6 * k:.2f}) rectangle ({x + 0.15 * k:.2f},{y - 0.34 * k:.2f});\n"
    return s


def flamme_(x, y, h=0.8, w=0.3):
    s = (f"\\filldraw[fill=orange!70!yellow,draw=orange!80!red,line width=0.5pt] ({x:.3f},{y:.3f}) .. controls ({x - w:.3f},{y + 0.3 * h:.3f}) and "
         f"({x - 0.4 * w:.3f},{y + 0.75 * h:.3f}) .. ({x:.3f},{y + h:.3f}) .. controls ({x + 0.4 * w:.3f},{y + 0.75 * h:.3f}) and ({x + w:.3f},{y + 0.3 * h:.3f}) .. ({x:.3f},{y:.3f});\n")
    s += f"\\fill[yellow!60] ({x:.3f},{y + 0.3 * h:.3f}) ellipse ({0.35 * w:.3f} and {0.25 * h:.3f});\n"
    return s


def pile(x, y, k=1.0):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({x - 0.25 * k:.2f},{y - 0.5 * k:.2f}) rectangle ({x + 0.25 * k:.2f},{y + 0.4 * k:.2f});\n"
    s += f"\\fill[otOrange!70] ({x - 0.25 * k:.2f},{y + 0.05 * k:.2f}) rectangle ({x + 0.25 * k:.2f},{y + 0.4 * k:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({x - 0.08 * k:.2f},{y + 0.4 * k:.2f}) rectangle ({x + 0.08 * k:.2f},{y + 0.5 * k:.2f});\n"
    return s


def radiateur(x, y):
    s = ""
    for i in range(6):
        s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,rounded corners=3pt] ({x - 0.75 + 0.25 * i:.2f},{y:.2f}) rectangle ({x - 0.55 + 0.25 * i:.2f},{y + 1.1:.2f});\n"
    s += f"\\draw[otInk!70,line width=1pt] ({x - 0.8:.2f},{y + 0.15:.2f}) -- ({x + 0.75:.2f},{y + 0.15:.2f});\n"
    for i in range(3):
        xx = x - 0.4 + 0.4 * i
        s += f"\\draw[red!60,line width=0.8pt] ({xx:.2f},{y + 1.25:.2f}) .. controls ({xx + 0.12:.2f},{y + 1.4:.2f}) and ({xx - 0.12:.2f},{y + 1.55:.2f}) .. ({xx:.2f},{y + 1.7:.2f});\n"
    return s


def eolienne(x, y, h=2.6, k=1.0):
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] ({x - 0.08:.2f},{y:.2f}) -- ({x + 0.08:.2f},{y:.2f}) -- ({x + 0.04:.2f},{y + h:.2f}) -- ({x - 0.04:.2f},{y + h:.2f}) -- cycle;\n"
    for a in (90, 210, 330):
        r = math.radians(a)
        px, py = x + 1.0 * k * math.cos(r), y + h + 1.0 * k * math.sin(r)
        nx, ny = -math.sin(r) * 0.09, math.cos(r) * 0.09
        s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x:.2f},{y + h:.2f}) -- ({px + nx:.2f},{py + ny:.2f}) -- ({px:.2f},{py:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x:.2f},{y + h:.2f}) circle (0.1);\n"
    return s


def panneau_solaire(x, y):
    s = f"\\draw[otInk!70,line width=1pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 0.6:.2f});\n"
    s += f"\\filldraw[fill=blue!50!black!70,draw=otInk!80,line width=0.7pt] ({x - 0.9:.2f},{y + 0.5:.2f}) -- ({x + 0.7:.2f},{y + 0.5:.2f}) -- ({x + 0.95:.2f},{y + 1.3:.2f}) -- ({x - 0.65:.2f},{y + 1.3:.2f}) -- cycle;\n"
    for t_ in (0.25, 0.5, 0.75):
        s += f"\\draw[white,line width=0.4pt] ({x - 0.9 + 1.6 * t_:.2f},{y + 0.5:.2f}) -- ({x - 0.65 + 1.6 * t_:.2f},{y + 1.3:.2f});\n"
    s += f"\\draw[white,line width=0.4pt] ({x - 0.78:.2f},{y + 0.9:.2f}) -- ({x + 0.82:.2f},{y + 0.9:.2f});\n"
    return s


def soleil_(x, y, r=0.32):
    s = ""
    for kk in range(8):
        a = kk * math.pi / 4
        s += f"\\draw[otOrange!85!black,line width=0.8pt] ({x + (r + 0.08) * math.cos(a):.3f},{y + (r + 0.08) * math.sin(a):.3f}) -- ({x + (r + 0.24) * math.cos(a):.3f},{y + (r + 0.24) * math.sin(a):.3f});\n"
    return s + f"\\filldraw[fill=yellow!70,draw=otOrange!85!black,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def velo_(x, y):
    s = ""
    for dx in (-0.6, 0.6):
        s += f"\\draw[otInk!80,line width=1.1pt] ({x + dx:.2f},{y + 0.38:.2f}) circle (0.38);\n"
    s += f"\\draw[blue!60!black,line width=1.3pt,line join=round] ({x - 0.6:.2f},{y + 0.38:.2f}) -- ({x - 0.15:.2f},{y + 0.95:.2f}) -- ({x + 0.05:.2f},{y + 0.38:.2f}) -- cycle;\n"
    s += f"\\draw[blue!60!black,line width=1.3pt] ({x - 0.15:.2f},{y + 0.95:.2f}) -- ({x + 0.45:.2f},{y + 0.95:.2f}) -- ({x + 0.6:.2f},{y + 0.38:.2f});\n"
    s += f"\\draw[blue!60!black,line width=1.3pt] ({x + 0.05:.2f},{y + 0.38:.2f}) -- ({x + 0.45:.2f},{y + 0.95:.2f});\n"
    s += f"\\draw[black!80,line width=2pt,line cap=round] ({x - 0.28:.2f},{y + 1.08:.2f}) -- ({x - 0.02:.2f},{y + 1.08:.2f});\n"
    s += f"\\draw[blue!60!black,line width=1.1pt] ({x - 0.15:.2f},{y + 0.95:.2f}) -- ({x - 0.15:.2f},{y + 1.08:.2f});\n"
    s += f"\\draw[black!80,line width=1.4pt,line cap=round] ({x + 0.45:.2f},{y + 0.95:.2f}) -- ({x + 0.38:.2f},{y + 1.15:.2f}) -- ({x + 0.55:.2f},{y + 1.18:.2f});\n"
    for dy in (0.3, 0.6, 0.9):
        s += f"\\draw[otGreenDark,line width=0.7pt] ({x - 1.5:.2f},{y + dy:.2f}) -- ({x - 1.1:.2f},{y + dy:.2f});\n"
    return s


def pomme(x, y):
    s = f"\\filldraw[fill=red!65,draw=red!45!black,line width=0.6pt] ({x:.2f},{y:.2f}) circle (0.38);\n"
    s += f"\\draw[brown!60!black,line width=1.2pt] ({x:.2f},{y + 0.35:.2f}) -- ({x + 0.05:.2f},{y + 0.6:.2f});\n"
    s += f"\\fill[green!50!black] ({x + 0.22:.2f},{y + 0.52:.2f}) ellipse (0.14 and 0.07);\n"
    return s


def barrage_mini(x, y):
    s = f"\\fill[cyan!25] ({x - 1.0:.2f},{y + 0.1:.2f}) rectangle ({x:.2f},{y + 1.2:.2f});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.7pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 1.35:.2f}) -- ({x + 0.3:.2f},{y + 1.35:.2f}) -- ({x + 0.65:.2f},{y:.2f}) -- cycle;\n"
    s += f"\\fill[cyan!25] ({x + 0.65:.2f},{y + 0.05:.2f}) rectangle ({x + 1.2:.2f},{y + 0.25:.2f});\n"
    return s


def tuile(x, y, dessin, txt, st="leg", w=2.6, h=2.3):
    return (f"\\draw[cadre] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n" + dessin
            + f"\\node[{st},anchor=north] at ({x + w / 2:.2f},{y - 0.08:.2f}) {{{txt}}};\n")


def boule_mvt(x, y):
    s = f"\\shade[ball color=otOrange!70] ({x:.2f},{y:.2f}) circle (0.32);\n"
    for dy in (-0.18, 0.0, 0.18):
        s += f"\\draw[otGreenDark,line width=0.8pt] ({x - 0.95:.2f},{y + dy:.2f}) -- ({x - 0.45:.2f},{y + dy:.2f});\n"
    return s


def objet_haut(x, y):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] ({x - 0.15:.2f},{y:.2f}) rectangle ({x + 0.15:.2f},{y + 1.2:.2f});\n"
    s += f"\\shade[ball color=otOrange!70] ({x:.2f},{y + 1.45:.2f}) circle (0.25);\n"
    s += f"\\draw[otInk!80,line width=0.8pt] ({x - 0.9:.2f},{y:.2f}) -- ({x + 0.9:.2f},{y:.2f});\n"
    s += f"\\draw[brown!70!black,line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({x + 0.55:.2f},{y + 0.05:.2f}) -- ({x + 0.55:.2f},{y + 1.4:.2f});\n"
    return s


# ###################################################################### COURS
def formes_cours(noms=True, lettres=False):
    items = [(boule_mvt(1.6, 1.1), "de mouvement"), (objet_haut(1.3, 0.25), "de position"), (flamme_(1.3, 0.55, 1.1, 0.4), "thermique"),
             (ampoule(1.3, 1.25), "lumineuse"), (eclair(1.3, 1.1, 1.4), "électrique"), (pile(1.3, 1.05, 1.4), "chimique")]
    s = ""
    for k, (d, nom) in enumerate(items):
        x0, y0 = 2.9 * (k % 3), -3.45 * (k // 3)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + d + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.3:.2f});\n"
        s += f"\\node[leg,text={COUL[nom]},anchor=north] at ({x0 + 1.3:.2f},{y0 - 0.08:.2f}) {{énergie\\\\{nom}}};\n"
    return tikz(s)


FIGURES["c_formes"] = formes_cours()


def sources_cours(cor=True):
    s = ""
    for j, (titre, liste, col) in enumerate((("sources\\\\renouvelables", ["Soleil", "vent", "eau des rivières", "bois (biomasse)", "chaleur du sous-sol"], "otGreenDark"),
                                             ("sources non\\\\renouvelables", ["pétrole", "charbon", "gaz naturel", "uranium"], "red!70!black"))):
        x0 = 4.3 * j
        s += f"\\filldraw[fill=white,draw={col},line width=1pt,rounded corners=5pt] ({x0:.2f},0) rectangle ({x0 + 4.0:.2f},3.7);\n"
        s += f"\\node[leg,text={col},anchor=north] at ({x0 + 2.0:.2f},3.6) {{{titre}}};\n"
        for i, it in enumerate(liste):
            s += f"\\fill[{col}] ({x0 + 0.4:.2f},{2.45 - 0.5 * i:.2f}) circle (0.06);\n\\node[leg,anchor=west] at ({x0 + 0.55:.2f},{2.45 - 0.5 * i:.2f}) {{{it}}};\n"
    s += "\\node[legG,anchor=north] at (4.15,-0.1) {renouvelable : se reconstitue rapidement à notre échelle de temps};\n" if False else ""
    return tikz(s)


FIGURES["c_sources"] = sources_cours()
FIGURES["c_chaine_lampe"] = tikz(chaine([("res", "pile"), ("conv", "lampe")], ["électrique"], [("lumineuse", "utile"), ("thermique", "perdue")]),
                                 legende_chaine(-1.6, -4.6))


def conservation(recu=100, utile=80, perdu=20, nom_u="de mouvement", nom_p="thermique", k=0.05, conv="moteur"):
    s = f"\\filldraw[fill=blue!25,draw=otInk!60,line width=0.5pt] (0,0.75) rectangle ({recu * k:.2f},1.2);\n"
    s += f"\\filldraw[fill=green!35,draw=otInk!60,line width=0.5pt] (0,0) rectangle ({utile * k:.2f},0.45);\n"
    s += f"\\filldraw[fill=red!30,draw=otInk!60,line width=0.5pt] ({utile * k:.2f},0) rectangle ({(utile + perdu) * k:.2f},0.45);\n"
    s += f"\\node[leg,anchor=east] at (-0.1,0.97) {{reçue}};\n\\node[leg,anchor=east] at (-0.1,0.22) {{fournie}};\n"
    s += f"\\node[legP,anchor=west] at ({recu * k + 0.1:.2f},0.97) {{${recu}$ J électrique}};\n"
    s += f"\\node[legV,anchor=north west] at (0,-0.1) {{${utile}$ J {nom_u} (utile)}};\n"
    s += f"\\node[legR,anchor=north east] at ({(utile + perdu) * k:.2f},-0.55) {{${perdu}$ J {nom_p} (perdue)}};\n"
    s += f"\\node[legG,anchor=south] at ({recu * k / 2:.2f},1.3) {{{conv} : ${utile} + {perdu} = {recu}$ J}};\n"
    return tikz(s)


FIGURES["c_conservation"] = conservation()


def eolienne_cours():
    s = eolienne(0.0, 0.0, 2.6)
    s += "\\draw[otInk!60,line width=0.8pt] (-1.2,0) -- (1.2,0);\n"
    for dy in (2.2, 2.6, 3.0):
        s += f"\\draw[otGreenDark,line width=0.8pt,-{{Stealth[length=1.6mm]}}] (-2.2,{dy:.2f}) .. controls (-1.9,{dy + 0.1:.2f}) and (-1.7,{dy - 0.1:.2f}) .. (-1.4,{dy:.2f});\n"
    s += "\\node[legV,anchor=north] at (-1.8,1.95) {vent};\n"
    s += chaine([("conv", "éolienne")], [], [("électrique", "utile"), ("thermique", "perdue")], x=3.9, y=2.4, w=2.4)
    s += "\\draw[otGreenDark,line width=1.4pt,-{Stealth[length=2.6mm]}] (3.9,3.9) -- (3.9,2.87);\n"
    s += "\\node[legV,anchor=west] at (4.05,3.4) {énergie de\\\\mouvement (vent)};\n"
    return tikz(s)


FIGURES["c_eolienne"] = eolienne_cours()


def panneau_cours():
    s = panneau_solaire(0.0, 0.0) + soleil_(-1.2, 2.6)
    for dx in (-0.3, 0.1):
        s += f"\\draw[orange!80!black,line width=0.9pt,-{{Stealth[length=1.8mm]}}] ({-0.85 + dx:.2f},2.25) -- ({-0.2 + dx:.2f},1.45);\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-1.4,0) -- (1.4,0);\n"
    s += chaine([("conv", "panneau solaire")], [], [("électrique", "utile"), ("thermique", "perdue")], x=3.9, y=2.4, w=3.1)
    s += "\\draw[orange!85!black,line width=1.4pt,-{Stealth[length=2.6mm]}] (3.9,3.9) -- (3.9,2.87);\n"
    s += "\\node[legO,anchor=west] at (4.05,3.4) {énergie lumineuse};\n"
    return tikz(s)


FIGURES["c_panneau"] = panneau_cours()


def formule_E():
    s = "\\node[legN,font=\\otRegular\\fontsize{14}{16}\\selectfont] at (2.3,1.6) {$E = P \\times t$};\n"
    s += tableau_fig([["$E$ (énergie)", "$P$ (puissance)", "$t$ (durée)"], ["joule (J)", "watt (W)", "seconde (s)"],
                      ["wattheure (Wh)", "watt (W)", "heure (h)"], ["kilowattheure (kWh)", "kilowatt (kW)", "heure (h)"]],
                     [3.6, 2.6, 2.2], x0=-1.8, y0=1.0)
    return tikz(s)


FIGURES["c_formule"] = formule_E()


def compteur(x, y, valeur="0~4~5~1~7", txt=True):
    s = f"\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.9pt,rounded corners=4pt] ({x - 1.6:.2f},{y - 0.9:.2f}) rectangle ({x + 1.6:.2f},{y + 0.9:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({x - 1.2:.2f},{y - 0.05:.2f}) rectangle ({x + 1.2:.2f},{y + 0.55:.2f});\n"
    s += f"\\node[legN] at ({x:.2f},{y + 0.25:.2f}) {{${valeur}$ kWh}};\n"
    if txt:
        s += f"\\node[legP] at ({x:.2f},{y - 0.45:.2f}) {{compteur électrique}};\n"
    return s


FIGURES["c_compteur"] = tikz(compteur(0.0, 0.0), "\\node[leg,anchor=west] at (1.8,0.0) {il compte l’énergie\\\\électrique consommée\\\\en kilowattheures};\n")


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : reconnaître des formes d'énergie
SIT1 = [("A : vélo\\\\qui roule", "de mouvement"), ("B : radiateur\\\\chaud", "thermique"), ("C : lampe\\\\allumée", "lumineuse"),
        ("D : pomme\\\\(aliment)", "chimique"), ("E : eau en haut\\\\d’un barrage", "de position"), ("F : pile\\\\neuve", "chimique")]


def situations1(cor=False):
    dessins = [velo_(1.5, 0.45), radiateur(1.3, 0.3), ampoule(1.3, 1.2), pomme(1.3, 1.0), barrage_mini(1.3, 0.4), pile(1.3, 1.05, 1.4)]
    s = ""
    for k, (d, (txt, forme)) in enumerate(zip(dessins, SIT1)):
        x0, y0 = 2.9 * (k % 3), -3.45 * (k // 3)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + d + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.3:.2f});\n"
        lab = f"{txt.split(' : ')[0]} : énergie\\\\{forme}" if cor else txt
        st = f"leg,text={COUL[forme]}" if cor else "leg"
        s += f"\\node[{st},anchor=north] at ({x0 + 1.3:.2f},{y0 - 0.08:.2f}) {{{lab}}};\n"
    return tikz(s)


FIGURES["en1_situations"] = situations1()
FIGURES["ex1_cor"] = situations1(cor=True)
FIGURES["ex1_cor2"] = formes_cours()

# ---------------------------------------------------------------------- ex2 : sources renouvelables ou non
CARTES2 = ["pétrole", "vent", "charbon", "Soleil", "uranium", "bois", "gaz\\\\naturel", "eau des\\\\rivières"]


def cartes2():
    s = ""
    for k, c in enumerate(CARTES2):
        x, y = 2.15 * (k % 4), -1.25 * (k // 4)
        s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.6pt,rounded corners=3pt] ({x:.2f},{y - 1.05:.2f}) rectangle ({x + 1.95:.2f},{y:.2f});\n"
        s += f"\\node[leg] at ({x + 0.975:.2f},{y - 0.525:.2f}) {{{c}}};\n"
    return tikz(s)


FIGURES["en2_cartes"] = cartes2()


def classement2():
    s = ""
    for j, (titre, liste, col) in enumerate((("renouvelables", ["vent", "Soleil", "bois", "eau des rivières"], "otGreenDark"),
                                             ("non renouvelables", ["pétrole", "charbon", "uranium", "gaz naturel"], "red!70!black"))):
        x0 = 4.3 * j
        s += f"\\filldraw[fill=white,draw={col},line width=1pt,rounded corners=5pt] ({x0:.2f},0) rectangle ({x0 + 4.0:.2f},2.8);\n"
        s += f"\\node[leg,text={col},anchor=north] at ({x0 + 2.0:.2f},2.7) {{{titre}}};\n"
        for i, it in enumerate(liste):
            s += f"\\fill[{col}] ({x0 + 0.4:.2f},{1.95 - 0.5 * i:.2f}) circle (0.06);\n\\node[leg,anchor=west] at ({x0 + 0.55:.2f},{1.95 - 0.5 * i:.2f}) {{{it}}};\n"
    return tikz(s)


FIGURES["ex2_cor"] = classement2()
FIGURES["ex2_cor2"] = tikz(tableau_fig([["source", "temps pour se reformer"], ["bois", "quelques dizaines d’années"], ["vent, Soleil", "renouvelés chaque jour"],
                                        ["pétrole, charbon", "des millions d’années"], ["uranium", "ne se reforme pas"]], [3.2, 4.9]))

# ---------------------------------------------------------------------- ex3 : la lampe de poche
def torche(x, y, allumee=True):
    s = f"\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.8pt,rounded corners=3pt] ({x:.2f},{y - 0.3:.2f}) rectangle ({x + 2.2:.2f},{y + 0.3:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.8pt] ({x + 2.2:.2f},{y - 0.3:.2f}) -- ({x + 2.7:.2f},{y - 0.5:.2f}) -- ({x + 2.7:.2f},{y + 0.5:.2f}) -- ({x + 2.2:.2f},{y + 0.3:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.6pt,rounded corners=1pt] ({x + 1.0:.2f},{y + 0.3:.2f}) rectangle ({x + 1.4:.2f},{y + 0.42:.2f});\n"
    if allumee:
        s += f"\\fill[yellow!40,opacity=0.8] ({x + 2.72:.2f},{y - 0.48:.2f}) -- ({x + 4.6:.2f},{y - 1.0:.2f}) -- ({x + 4.6:.2f},{y + 1.0:.2f}) -- ({x + 2.72:.2f},{y + 0.48:.2f}) -- cycle;\n"
    return s


FIGURES["en3_torche"] = tikz(torche(0.0, 0.0), "\\node[leg,anchor=north] at (1.1,-1.15) {lampe de poche à piles allumée};\n")
FIGURES["ex3_cor"] = FIGURES["c_chaine_lampe"]
FIGURES["ex3_cor2"] = conservation(100, 30, 70, "lumineuse", "thermique", conv="lampe")

# ---------------------------------------------------------------------- ex4 : radiateur et bouilloire
P4_RAD, T4_RAD = 1500, 3          # W, h
P4_BOU, T4_BOU = 2000, 180        # W, s


def bouilloire(x, y):
    s = (f"\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.8pt] ({x - 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y:.2f}) -- ({x + 0.4:.2f},{y + 1.1:.2f}) "
         f"-- ({x - 0.4:.2f},{y + 1.1:.2f}) -- cycle;\n")
    s += f"\\draw[otInk!75,line width=1.4pt] ({x + 0.45:.2f},{y + 0.9:.2f}) .. controls ({x + 0.85:.2f},{y + 0.85:.2f}) and ({x + 0.85:.2f},{y + 0.25:.2f}) .. ({x + 0.48:.2f},{y + 0.2:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - 0.55:.2f},{y - 0.15:.2f}) rectangle ({x + 0.55:.2f},{y:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({x - 0.4:.2f},{y + 1.1:.2f}) -- ({x - 0.62:.2f},{y + 1.3:.2f});\n"
    return s


def appareils4():
    s = radiateur(0.0, 0.0) + bouilloire(4.0, 0.15)
    s += "\\node[leg,anchor=north] at (0.0,-0.1) {radiateur :\\\\$1~500$ W, allumé\\\\pendant $3$ h};\n"
    s += "\\node[leg,anchor=north] at (4.0,-0.1) {bouilloire :\\\\$2~000$ W, allumée\\\\pendant $3$ min};\n"
    return tikz(s)


FIGURES["en4_appareils"] = appareils4()
E4_RAD = P4_RAD / 1000 * T4_RAD          # kWh
E4_BOU_J = P4_BOU * T4_BOU              # J
E4_BOU = E4_BOU_J / 3.6e6               # kWh
FIGURES["ex4_cor"] = tikz(tableau_fig([["appareil", "calcul", "énergie"],
                                       ["radiateur", "$1{,}5$ kW $\\times 3$ h", "$4{,}5$ kWh"],
                                       ["bouilloire", "$2~000$ W $\\times 180$ s", "$360~000$ J"],
                                       ["bouilloire", "$2$ kW $\\times 0{,}05$ h", "$0{,}1$ kWh"]], [2.2, 3.4, 2.2]))
FIGURES["ex4_cor2"] = tikz(barres_h([("radiateur", E4_RAD, "red!35"), ("bouilloire", E4_BOU, "otNavy!35")], 1.2, "kWh"),
                           "\\node[legG,anchor=north] at (2.5,-0.75) {énergie électrique consommée};\n")

# ---------------------------------------------------------------------- ex5 : chaînes énergétiques
def seche_cheveux(x, y):
    s = f"\\filldraw[fill=otOrange!50,draw=otInk!75,line width=0.8pt,rounded corners=6pt] ({x - 0.6:.2f},{y + 0.5:.2f}) rectangle ({x + 0.7:.2f},{y + 1.1:.2f});\n"
    s += f"\\filldraw[fill=otOrange!50,draw=otInk!75,line width=0.8pt,rounded corners=3pt] ({x - 0.35:.2f},{y - 0.3:.2f}) rectangle ({x:.2f},{y + 0.52:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x + 0.7:.2f},{y + 0.6:.2f}) rectangle ({x + 0.85:.2f},{y + 1.0:.2f});\n"
    return s


def objets5():
    s = panneau_solaire(0.0, 0.0) + soleil_(-1.0, 2.1) + seche_cheveux(3.4, 0.3) + eolienne(6.2, 0.0, 1.9, 0.7)
    s += "\\node[leg,anchor=north] at (0.0,-0.1) {A : panneau\\\\solaire};\n\\node[leg,anchor=north] at (3.4,-0.1) {B : sèche-\\\\cheveux};\n"
    s += "\\node[leg,anchor=north] at (6.2,-0.1) {C : éolienne};\n"
    return tikz(s)


FIGURES["en5_objets"] = objets5()
FIGURES["ex5_cor"] = tikz(chaine([("res", "Soleil"), ("conv", "panneau solaire")], ["lumineuse"], [("électrique", "utile"), ("thermique", "perdue")]))
FIGURES["ex5_cor2"] = tikz(chaine([("res", "réseau électrique"), ("conv", "sèche-cheveux")], ["électrique"],
                                  [("thermique", "utile"), ("de mouvement", "utile")]))

# ---------------------------------------------------------------------- ex6 : la télévision
P6, H6, J6, PRIX6 = 100, 4, 30, 0.20
E6 = P6 / 1000 * H6 * J6


def tele(x, y):
    s = f"\\filldraw[fill=otInk!80,draw=otInk,line width=0.8pt,rounded corners=2pt] ({x - 1.2:.2f},{y + 0.3:.2f}) rectangle ({x + 1.2:.2f},{y + 1.7:.2f});\n"
    s += f"\\fill[cyan!25] ({x - 1.08:.2f},{y + 0.42:.2f}) rectangle ({x + 1.08:.2f},{y + 1.58:.2f});\n"
    s += f"\\filldraw[fill=otInk!50,draw=otInk!75,line width=0.6pt] ({x - 0.1:.2f},{y:.2f}) rectangle ({x + 0.1:.2f},{y + 0.3:.2f});\n"
    s += f"\\filldraw[fill=otInk!50,draw=otInk!75,line width=0.6pt] ({x - 0.5:.2f},{y - 0.08:.2f}) rectangle ({x + 0.5:.2f},{y:.2f});\n"
    return s


def tele6():
    s = tele(0.0, 0.0)
    s += "\\node[leg,anchor=north] at (0.0,-0.2) {téléviseur : $100$ W};\n"
    s += "\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.6pt,rounded corners=3pt] (2.0,0.1) rectangle (5.4,1.6);\n"
    s += "\\node[leg] at (3.7,0.85) {allumé $4$ h par jour\\\\pendant $30$ jours\\\\prix : $0{,}20$ € le kWh};\n"
    return tikz(s)


FIGURES["en6_tele"] = tele6()
FIGURES["ex6_cor"] = tikz(tableau_fig([["étape", "calcul", "résultat"], ["puissance", "$100$ W $= 0{,}1$ kW", "$0{,}1$ kW"],
                                       ["durée", "$4 \\times 30$", "$120$ h"], ["énergie", "$0{,}1 \\times 120$", "$12$ kWh"],
                                       ["coût", "$12 \\times 0{,}20$", "$2{,}40$ €"]], [2.0, 3.4, 2.0]))
FIGURES["ex6_cor2"] = tikz(compteur(0.0, 0.0, "0~4~5~1~7"), compteur(4.2, 0.0, "0~4~5~2~9"),
                           "\\draw[flN] (1.75,0.0) -- (2.45,0.0);\n\\node[legN,anchor=north] at (2.1,-1.05) {un mois plus tard : $4~529 - 4~517 = 12$ kWh};\n")

# ---------------------------------------------------------------------- ex7 : deux lampes
P7_INC, P7_LED, H7 = 60, 8, 1000
E7_INC, E7_LED = P7_INC * H7 / 1000, P7_LED * H7 / 1000


def lampes7():
    s = ampoule(0.0, 1.0, True, 1.3) + "\\node[leg,anchor=north] at (0.0,0.1) {lampe à\\\\incandescence\\\\$60$ W};\n"
    s += "\\filldraw[fill=yellow!55,draw=otInk!70,line width=0.7pt] (3.4,0.55) rectangle (4.2,1.55);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (3.6,0.25) rectangle (4.0,0.55);\n"
    for a in (30, 60, 90, 120, 150):
        r = math.radians(a)
        s += f"\\draw[orange!80!black,line width=0.8pt] ({3.8 + 0.75 * math.cos(r):.2f},{1.05 + 0.75 * math.sin(r):.2f}) -- ({3.8 + 0.98 * math.cos(r):.2f},{1.05 + 0.98 * math.sin(r):.2f});\n"
    s += "\\node[leg,anchor=north] at (3.8,0.1) {lampe à DEL\\\\$8$ W};\n"
    s += "\\node[legG,anchor=north] at (1.9,-1.3) {même quantité de lumière ; allumées $1~000$ h};\n"
    return tikz(s)


FIGURES["en7_lampes"] = lampes7()
FIGURES["ex7_cor"] = tikz(tableau_fig([["lampe", "calcul", "énergie"], ["incandescence", "$0{,}06$ kW $\\times 1~000$ h", "$60$ kWh"],
                                       ["DEL", "$0{,}008$ kW $\\times 1~000$ h", "$8$ kWh"]], [2.6, 3.6, 1.8]))
FIGURES["ex7_cor2"] = tikz(barres_h([("incandescence", E7_INC, "red!30"), ("DEL", E7_LED, "green!35")], 0.08, "kWh"),
                           "\\node[legG,anchor=north] at (2.4,-0.75) {pour $1~000$ h d’éclairage};\n")

# ---------------------------------------------------------------------- ex8 : le barrage
P8_MW, H8 = 100, 24
E8_KWH = P8_MW * 1000 * H8
FOYER8 = 4800


def barrage8():
    s = "\\fill[cyan!25] (-3.2,0.2) rectangle (0,2.4);\n\\draw[cyan!50!black,line width=0.6pt] (-3.2,2.4) -- (0,2.4);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.8pt] (0,0) -- (0,2.7) -- (0.4,2.7) -- (1.3,0) -- cycle;\n"
    s += "\\draw[otInk!75,line width=2.4pt] (-0.1,0.6) -- (1.6,0.35);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt] (1.6,0) rectangle (2.8,1.0);\n"
    s += "\\fill[cyan!25] (2.8,0.0) rectangle (4.4,0.3);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-3.2,0) -- (4.4,0);\n"
    s += "\\draw[otInk!60,line width=1pt] (2.8,0.9) -- (3.6,1.6);\n\\draw[otInk!60,line width=1pt] (3.6,1.6) -- (4.4,1.6);\n"
    s += "\\node[leg,anchor=north] at (-1.6,-0.1) {lac de retenue :\\\\l’eau est en hauteur};\n"
    s += "\\node[leg,anchor=south] at (2.2,1.05) {usine};\n"
    s += "\\node[leg,anchor=north] at (2.9,-0.1) {turbine et\\\\alternateur};\n"
    return tikz(s)


FIGURES["en8_barrage"] = barrage8()
FIGURES["ex8_cor"] = tikz(chaine([("res", "eau en hauteur"), ("conv", "turbine"), ("conv", "alternateur")], ["de mouvement", "de mouvement"],
                                 [("électrique", "utile"), ("thermique", "perdue")], w=3.6))
FIGURES["ex8_cor2"] = tikz(tableau_fig([["étape", "calcul", "résultat"], ["puissance", "$100$ MW $= 100~000$ kW", "$100~000$ kW"],
                                        ["énergie en 1 jour", "$100~000 \\times 24$", "$2~400~000$ kWh"],
                                        ["foyers alimentés", "$2~400~000 \\div 4~800$", "$500$ foyers"]], [2.9, 3.6, 2.3]))

# ---------------------------------------------------------------------- ex9 : la voiture électrique
BAT9, CONSO9, BORNE9 = 50, 15, 7      # kWh, kWh/100 km, kW
AUTO9 = BAT9 / CONSO9 * 100
T9 = BAT9 / BORNE9


def voiture9():
    s = (f"\\filldraw[fill=otGreenDark!45,draw=otGreenDark,line width=0.7pt,rounded corners=3pt] (-1.2,0.22) -- (1.2,0.22) -- (1.2,0.62) -- (0.6,0.7) "
         f"-- (0.3,1.05) -- (-0.55,1.05) -- (-0.85,0.7) -- (-1.2,0.64) -- cycle;\n")
    for dx in (-0.68, 0.68):
        s += f"\\filldraw[fill=black!75,draw=black,line width=0.5pt] ({dx:.2f},0.24) circle (0.24);\n\\fill[otInk!35] ({dx:.2f},0.24) circle (0.1);\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-1.6,0) -- (4.6,0);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.8pt,rounded corners=2pt] (2.6,0) rectangle (3.2,1.5);\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.5pt] (2.7,1.0) rectangle (3.1,1.35);\n"
    s += "\\draw[otInk!80,line width=1.4pt] (2.9,0.6) .. controls (2.2,0.6) and (1.8,0.9) .. (1.2,0.55);\n"
    s += "\\node[leg,anchor=west] at (3.35,1.1) {borne de\\\\recharge : $7$ kW};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.1) {batterie : $50$ kWh\\\\consommation : $15$ kWh\\\\pour $100$ km};\n"
    return tikz(s)


FIGURES["en9_voiture"] = voiture9()
FIGURES["ex9_cor"] = tikz(chaine([("res", "batterie"), ("conv", "moteur électrique")], ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")], w=3.5))
FIGURES["ex9_cor2"] = tikz(tableau_fig([["question", "calcul", "résultat"], ["autonomie", "$50 \\div 15 \\times 100$", "$\\approx 333$ km"],
                                        ["durée de recharge", "$50 \\div 7$", "$\\approx 7{,}1$ h"]], [3.3, 3.0, 2.0]))

# ---------------------------------------------------------------------- ex10 : la maison solaire
PROD10, CONSO10, J10, PRIX10 = 10, 12, 30, 0.20


def maison10():
    s = "\\filldraw[fill=otOrange!20,draw=otInk!75,line width=0.8pt] (0,0) rectangle (3.0,1.8);\n"
    s += "\\filldraw[fill=red!45!brown!50,draw=otInk!75,line width=0.8pt] (-0.2,1.8) -- (1.5,3.0) -- (3.2,1.8) -- cycle;\n"
    # panneaux posés sur le pan droit du toit (pente de 1,2 / 1,7)
    s += "\\filldraw[fill=blue!50!black!70,draw=otInk!80,line width=0.6pt] (1.75,2.62) -- (2.75,1.92) -- (2.95,2.1) -- (1.95,2.8) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (0.3,0) rectangle (0.9,1.0);\n\\filldraw[fill=cyan!15,draw=otInk!70,line width=0.6pt] (1.6,0.7) rectangle (2.4,1.3);\n"
    s += soleil_(4.4, 3.0)
    s += "\\draw[otInk!60,line width=0.8pt] (-0.6,0) -- (5.2,0);\n"
    s += "\\node[leg,anchor=west] at (3.4,1.3) {production : $10$ kWh\\\\par jour en été ;\\\\consommation :\\\\$12$ kWh par jour};\n"
    return tikz(s)


FIGURES["en10_maison"] = maison10()
FIGURES["ex10_cor"] = tikz(chaine([("res", "Soleil"), ("conv", "panneaux du toit")], ["lumineuse"], [("électrique", "utile"), ("thermique", "perdue")]))
FIGURES["ex10_cor2"] = tikz(tableau_fig([["question", "calcul", "résultat"], ["production\\\\(30 jours)", "$10 \\times 30$", "$300$ kWh"],
                                         ["consommation", "$12 \\times 30$", "$360$ kWh"], ["part couverte", "$300 \\div 360$", "$\\approx 83$ \\%"],
                                         ["économie", "$300 \\times 0{,}20$", "$60$ €"]], [3.2, 2.6, 1.9]))
