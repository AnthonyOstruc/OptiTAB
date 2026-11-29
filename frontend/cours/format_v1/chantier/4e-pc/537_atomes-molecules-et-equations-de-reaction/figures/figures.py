# -*- coding: utf-8 -*-
"""Figures de la notion « Atomes, molécules et équations de réaction » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque molécule est dessinée atome par atome à partir de sa formule (geom) ; couleurs conventionnelles des
modèles compacts : H blanc, C noir, O rouge, N bleu ; les équations dessinées sont ajustées et la vérification recompte
les boules (conservation des atomes). Modèle de l'atome insécable (la structure de l'atome est vue en 3e).
Les énoncés ne portent pas la réponse.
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



# ###################################################################### PROPRE AU CHAPITRE
COULA = {"H": "white", "C": "black!75", "O": "red!75!black", "N": "blue!70!black"}
RAYA = {"H": 0.13, "C": 0.2, "O": 0.2, "N": 0.2}
NOMS_EL = {"H": "hydrogène", "C": "carbone", "O": "oxygène", "N": "azote"}


def boule(x, y, el, k=1.0):
    return f"\\shade[ball color={COULA[el]}] ({x:.3f},{y:.3f}) circle ({RAYA[el] * k:.3f});\n"


def geom(nom):
    G = {
        "H2O": [("O", 0, 0), ("H", -0.24, -0.2), ("H", 0.24, -0.2)],
        "CO2": [("C", 0, 0), ("O", -0.36, 0), ("O", 0.36, 0)],
        "O2": [("O", -0.17, 0), ("O", 0.17, 0)],
        "H2": [("H", -0.11, 0), ("H", 0.11, 0)],
        "N2": [("N", -0.17, 0), ("N", 0.17, 0)],
        "CH4": [("H", -0.2, 0.2), ("H", 0.2, 0.2), ("C", 0, 0), ("H", -0.2, -0.2), ("H", 0.2, -0.2)],
        "NH3": [("H", 0, 0.24), ("N", 0, 0), ("H", -0.24, -0.14), ("H", 0.24, -0.14)],
        "N2O": [("N", -0.36, 0), ("N", 0, 0), ("O", 0.36, 0)],
        "CO": [("C", -0.17, 0), ("O", 0.17, 0)],
        "C": [("C", 0, 0)],
        "O": [("O", 0, 0)],
        "C3H8": [("H", -0.62, 0.18), ("H", -0.62, -0.18), ("H", -0.5, 0.3), ("C", -0.38, 0), ("H", 0, 0.42), ("H", -0.14, 0.34),
                 ("C", 0, 0.12), ("H", 0.62, 0.18), ("H", 0.62, -0.18), ("H", 0.5, 0.3), ("C", 0.38, 0)],
    }
    return G[nom]


def formule_txt(nom):
    """Formule écrite en LaTeX (indices)."""
    t = ""
    for c in nom:
        t += f"_{c}" if c.isdigit() else c
    return f"${t.replace('_', '_')}$".replace("$", "$")


def ftex(nom):
    out = ""
    i = 0
    while i < len(nom):
        c = nom[i]
        if c.isdigit():
            j = i
            while j < len(nom) and nom[j].isdigit():
                j += 1
            out += "_{" + nom[i:j] + "}"
            i = j
        else:
            out += "\\mathrm{" + c + "}"
            i += 1
    return "$" + out + "$"


def molecule(x, y, nom, k=1.0):
    atomes = geom(nom)
    ordre = sorted(atomes, key=lambda a: (a[0] == "H" and a[2] < 0, a[0] != "H"))
    return "".join(boule(x + dx * k, y + dy * k, el, k) for el, dx, dy in ordre)


def compte(noms):
    c = Counter()
    for n in noms:
        for el, _, _ in geom(n):
            c[el] += 1
    return c


PAS = {"H2O": 0.95, "CO2": 1.3, "O2": 0.95, "H2": 0.65, "N2": 0.95, "CH4": 0.85, "NH3": 0.9, "C": 0.6, "N2O": 1.3, "CO": 0.95, "O": 0.6}


def equation(gauche, droite, decompte=True, coef_txt=True, y=0.0):
    """gauche / droite : listes de (coefficient, molécule) ; chaque molécule dessinée autant de fois que le coefficient."""
    s, x = "", 0.0
    noms_g, noms_d = [], []
    xm = 0.0
    for cote, liste, noms in (("g", gauche, noms_g), ("d", droite, noms_d)):
        for j, (k, m) in enumerate(liste):
            if j:
                s += f"\\node[leg] at ({x + 0.18:.2f},{y:.2f}) {{$+$}};\n"
                x += 0.36
            x0 = x
            for _ in range(k):
                s += molecule(x + PAS[m] / 2, y, m)
                noms.append(m)
                x += PAS[m]
            if coef_txt:
                s += f"\\node[legN,anchor=north] at ({(x0 + x) / 2:.2f},{y - 0.42:.2f}) {{{str(k) + ' ' if k > 1 else ''}{ftex(m)}}};\n"
        if cote == "g":
            s += f"\\draw[flN] ({x + 0.12:.2f},{y:.2f}) -- ({x + 0.82:.2f},{y:.2f});\n"
            xm = x + 0.47
            x += 0.95
    if decompte:
        cg, cd = compte(noms_g), compte(noms_d)
        ordre = [e for e in ("C", "H", "O", "N") if e in cg or e in cd]
        txt_g = " ; ".join(f"{cg[e]} {e}" for e in ordre)
        txt_d = " ; ".join(f"{cd[e]} {e}" for e in ordre)
        s += f"\\node[legV,anchor=north] at ({xm / 2:.2f},{y - 0.95:.2f}) {{{txt_g}}};\n"
        s += f"\\node[legV,anchor=north] at ({(xm + 0.5 + x) / 2:.2f},{y - 0.95:.2f}) {{{txt_d}}};\n"
    EQS.append((gauche, droite, compte(noms_g), compte(noms_d)))
    return s


EQS = []


# ###################################################################### COURS
def atomes_cours():
    s = ""
    for i, el in enumerate(("H", "C", "N", "O")):
        x = 2.2 * i
        s += boule(x, 0, el, 1.5)
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.4) {{{NOMS_EL[el]}\\\\({el})}};\n"
    return tikz(s)
FIGURES["c_atomes"] = atomes_cours()

TABLEAU = [["H", "", "", "", "", "", "", "He"], ["Li", "Be", "B", "C", "N", "O", "F", "Ne"], ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"]]


def tableau(surligne=(), w=0.72, h=0.62):
    s = ""
    for i, ligne in enumerate(TABLEAU):
        for j, sym in enumerate(ligne):
            if not sym:
                continue
            x, y = j * w, -i * h
            fill = {"H": "otInk!6", "C": "otInk!25", "N": "blue!18", "O": "red!18"}.get(sym, "white")
            if sym in surligne:
                fill = "yellow!55"
            s += f"\\filldraw[fill={fill},draw=otInk!60,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"
            s += f"\\node[font=\\otRegular\\fontsize{{10}}{{12}}\\selectfont,text=otInk] at ({x + w / 2:.2f},{y + h / 2:.2f}) {{{sym}}};\n"
    return s


FIGURES["c_tableau"] = tikz(tableau(), "\\node[legG,anchor=north] at (2.88,-1.3) {les trois premières lignes du tableau périodique};\n")

MOL_COURS = [("H2", "dihydrogène"), ("O2", "dioxygène"), ("N2", "diazote"), ("H2O", "eau"),
             ("CO2", "dioxyde\\\\de carbone"), ("CH4", "méthane"), ("N2O", "protoxyde\\\\d’azote")]


def molecules_cours():
    s = ""
    for i, (m, nom) in enumerate(MOL_COURS):
        x, y = 2.3 * (i % 4), -2.0 * (i // 4)
        s += molecule(x, y, m)
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.45:.2f}) {{{nom}\\\\{ftex(m)}}};\n"
    return tikz(s)


FIGURES["c_molecules"] = molecules_cours()


def lire_formule():
    s = molecule(0, 0, "H2O", 2.2)
    s += "\\draw[rappel] (-0.53,-0.44) -- (-1.3,-0.9);\n\\draw[rappel] (0.53,-0.44) -- (1.3,-0.9);\n"
    s += "\\node[leg,anchor=north] at (-1.3,-0.95) {atome\\\\d’hydrogène};\n\\node[leg,anchor=north] at (1.3,-0.95) {atome\\\\d’hydrogène};\n"
    s += "\\draw[rappel] (0.3,0.35) -- (1.0,0.75);\n\\node[leg,anchor=west] at (1.02,0.75) {atome d’oxygène};\n"
    s += "\\node[legN,anchor=north] at (0,-1.85) {$\\mathrm{H}_{2}\\mathrm{O}$ : indice $2$, donc $2$ atomes H ;\\\\pas d’indice après O, donc $1$ atome O};\n"
    return tikz(s)


FIGURES["c_formule"] = lire_formule()


def coef_indice():
    s = molecule(0.0, 0, "H2O") + molecule(0.95, 0, "H2O")
    s += "\\node[legN,anchor=north] at (0.47,-0.45) {$2\\,\\mathrm{H}_{2}\\mathrm{O}$};\n"
    s += "\\node[leg,anchor=west] at (1.8,0.15) {coefficient $2$ : deux molécules d’eau};\n"
    s += "\\node[leg,anchor=west] at (1.8,-0.35) {indice $2$ : deux atomes H dans chacune};\n"
    s += "\\node[legV,anchor=north] at (2.9,-0.85) {en tout : $4$ atomes H et $2$ atomes O};\n"
    return tikz(s)


FIGURES["c_coef"] = coef_indice()
EQ_METHANE = ([(1, "CH4"), (2, "O2")], [(1, "CO2"), (2, "H2O")])
FIGURES["c_methane"] = tikz(equation(*EQ_METHANE))
EQ_CARBONE = ([(1, "C"), (1, "O2")], [(1, "CO2")])
FIGURES["c_carbone"] = tikz(equation(*EQ_CARBONE))


def boite_atomes(x0, molecules_, larg=2.6, haut=1.6, graine=1):
    """Molécules réparties dans une boîte (positions fixées pour éviter les chevauchements)."""
    s = f"\\draw[otInk!70,line width=0.8pt,rounded corners=3pt] ({x0:.2f},0) rectangle ({x0 + larg:.2f},{haut:.2f});\n"
    n = len(molecules_)
    cols = 2 if n <= 4 else 3
    for k, m in enumerate(molecules_):
        cx = x0 + larg * (0.25 + 0.5 * (k % cols)) if cols == 2 else x0 + larg * (0.18 + 0.32 * (k % cols))
        cy = haut * (0.72 - 0.45 * (k // cols)) if n > cols else haut * 0.5
        s += molecule(cx, cy, m)
    return s


def masse_atomes():
    av = ["CH4", "O2", "O2"]
    ap = ["CO2", "H2O", "H2O"]
    s = boite_atomes(0.0, av) + boite_atomes(3.6, ap)
    s += "\\draw[flN] (2.75,0.8) -- (3.45,0.8);\n"
    ca, cp = compte(av), compte(ap)
    s += f"\\node[leg,anchor=north] at (1.3,-0.06) {{avant : {ca['C']} C, {ca['H']} H, {ca['O']} O}};\n"
    s += f"\\node[leg,anchor=north] at (4.9,-0.06) {{après : {cp['C']} C, {cp['H']} H, {cp['O']} O}};\n"
    s += "\\node[legV,anchor=north] at (3.1,-0.6) {mêmes atomes, en même nombre : même masse};\n"
    COMPTES["c_masse"] = (dict(ca), dict(cp))
    return tikz(s)


FIGURES["c_masse"] = masse_atomes()


# ###################################################################### EXERCICES
def legende_couleurs(x, y, els=("H", "C", "N", "O"), pas=1.5):
    s = ""
    for k, el in enumerate(els):
        s += boule(x + pas * k, y, el) + f"\\node[legP,anchor=west] at ({x + pas * k + 0.25:.2f},{y:.2f}) {{{el}}};\n"
    return s


# ---------------------------------------------------------------------- ex1 : lire des modèles
MOD1 = [("A", "H2O", "eau"), ("B", "CO2", "dioxyde de\\\\carbone"), ("C", "CH4", "méthane"), ("D", "N2O", "protoxyde\\\\d’azote")]


def modeles1(cor=False):
    s = ""
    for i, (l, m, nom) in enumerate(MOD1):
        x = 2.0 * i
        s += molecule(x, 0, m)
        txt = f"{l} : {ftex(m)}\\\\{nom}" if cor else f"modèle {l}"
        s += f"\\node[{'legV' if cor else 'leg'},anchor=north] at ({x:.2f},-0.5) {{{txt}}};\n"
    s += legende_couleurs(0.4, 1.0)
    return tikz(s)


FIGURES["en1_modeles"] = modeles1()
FIGURES["ex1_cor"] = modeles1(cor=True)


def n2o_annote():
    s = molecule(0, 0, "N2O", 2.0)
    s += "\\draw[rappel] (-0.72,-0.42) -- (-1.1,-0.85);\n\\draw[rappel] (0.0,-0.42) -- (-0.5,-0.85);\n"
    s += "\\node[legN,anchor=north] at (-0.8,-0.9) {$2$ atomes d’azote (N)};\n"
    s += "\\draw[rappel] (0.72,0.42) -- (1.2,0.8);\n\\node[legR,anchor=west] at (1.22,0.8) {$1$ atome d’oxygène (O)};\n"
    s += f"\\node[legV,anchor=west] at (1.4,-0.2) {{formule : {ftex('N2O')}}};\n"
    return tikz(s)


FIGURES["ex1_cor2"] = n2o_annote()

# ---------------------------------------------------------------------- ex2 : le tableau périodique
SUR2 = ("O", "C", "N", "Na", "Cl")
FIGURES["en2_tableau"] = tikz(tableau(), "\\node[legG,anchor=north] at (2.88,-1.3) {extrait du tableau périodique};\n")
FIGURES["ex2_cor"] = tikz(tableau(SUR2), "\\node[legV,anchor=north] at (2.88,-1.3) {en jaune : O, C, N, Na, Cl};\n")


def co_cobalt():
    s = "\\shade[ball color=otInk!40] (0,0) circle (0.24);\n"
    s += "\\node[leg,anchor=north] at (0,-0.4) {Co : un atome\\\\de cobalt};\n"
    s += molecule(3.4, 0, "CO", 1.2)
    s += "\\node[leg,anchor=north] at (3.4,-0.4) {CO : une molécule\\\\de monoxyde de carbone\\\\(un atome C, un atome O)};\n"
    return tikz(s)


FIGURES["ex2_cor2"] = co_cobalt()

# ---------------------------------------------------------------------- ex3 : la boîte de modèles
KIT3 = {"H": 4, "C": 2, "O": 4}


def kit3():
    s = "\\draw[otInk!60,line width=0.8pt,rounded corners=4pt] (-0.35,-0.45) rectangle (3.9,1.45);\n"
    s += "".join(boule(0.1 + 0.5 * k, 1.0, "H") for k in range(KIT3["H"]))
    s += "".join(boule(2.6 + 0.6 * k, 1.0, "C") for k in range(KIT3["C"]))
    s += "".join(boule(0.1 + 0.6 * k, 0.0, "O") for k in range(KIT3["O"]))
    s += "\\node[leg,anchor=north] at (1.8,-0.5) {$4$ atomes H, $2$ atomes C, $4$ atomes O};\n"
    return tikz(s)


FIGURES["en3_kit"] = kit3()


def construits3():
    s = molecule(0.0, 0, "CO2") + molecule(1.5, 0, "CO2") + molecule(3.4, 0, "H2") + molecule(4.2, 0, "H2")
    s += f"\\node[legV,anchor=north] at (0.75,-0.45) {{$2$ molécules {ftex('CO2')}}};\n"
    s += f"\\node[legV,anchor=north] at (3.8,-0.45) {{$2$ molécules {ftex('H2')}}};\n"
    COMPTES["ex3_cor"] = dict(compte(["CO2", "CO2", "H2", "H2"]))
    return tikz(s)


FIGURES["ex3_cor"] = construits3()


def atome_molecule3():
    s = molecule(0, 0, "O", 1.3) + molecule(3.0, 0, "O2", 1.3)
    s += "\\node[leg,anchor=north] at (0,-0.4) {un atome\\\\d’oxygène : O};\n"
    s += f"\\node[leg,anchor=north] at (3.0,-0.4) {{une molécule de\\\\dioxygène : {ftex('O2')}}};\n"
    return tikz(s)


FIGURES["ex3_cor2"] = atome_molecule3()

# ---------------------------------------------------------------------- ex4 : compter les atomes
FORM4 = [("propane", "C3H8"), ("éthanol", "C2H6O"), ("glucose", "C6H12O6"), ("caféine", "C8H10N4O2")]


def nb_atomes(f):
    tot, i = 0, 0
    while i < len(f):
        j = i + 1
        while j < len(f) and f[j].isdigit():
            j += 1
        tot += int(f[i + 1:j]) if j > i + 1 else 1
        i = j
    return tot


def etiquettes4():
    s = ""
    for k, (nom, f) in enumerate(FORM4):
        x, y = 2.9 * (k % 2), -1.2 * (k // 2)
        s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=3pt] ({x:.2f},{y:.2f}) rectangle ({x + 2.6:.2f},{y + 0.95:.2f});\n"
        s += f"\\node[leg] at ({x + 1.3:.2f},{y + 0.475:.2f}) {{{nom}\\\\{ftex(f)}}};\n"
    return tikz(s)


FIGURES["en4_etiquettes"] = etiquettes4()


def propane4():
    s = molecule(0, 0, "C3H8", 1.4)
    s += "\\node[legV,anchor=north] at (0,-0.6) {propane : $3$ atomes C (noirs)\\\\et $8$ atomes H (blancs)};\n"
    COMPTES["propane"] = dict(compte(["C3H8"]))
    return tikz(s)


FIGURES["ex4_cor"] = propane4()


def barres4():
    k = 0.12
    s = ""
    for j, (nom, f) in enumerate(FORM4):
        n = nb_atomes(f)
        y = 1.8 - 0.6 * j
        s += f"\\filldraw[fill=otNavy!30,draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({n * k:.3f},{y + 0.4:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.2:.2f}) {{{nom}}};\n\\node[legP,anchor=west] at ({n * k + 0.08:.3f},{y + 0.2:.2f}) {{${n}$ atomes}};\n"
    return tikz(s)


FIGURES["ex4_cor2"] = barres4()

# ---------------------------------------------------------------------- ex5 : la combustion du carbone
M5 = {"C": 12, "O2": 32}
FIGURES["en5_carbone"] = tikz(equation(*EQ_CARBONE, decompte=False))
FIGURES["ex5_cor"] = tikz(equation(*EQ_CARBONE))


def barres_masses(reactifs, produits, unite="g", k=0.06):
    s = ""
    x = 0.0
    for nom, m, c in reactifs:
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] ({x:.3f},0.7) rectangle ({x + m * k:.3f},1.15);\n"
        x += m * k
    tot_r = sum(m for _, m, _ in reactifs)
    s += f"\\node[leg,anchor=west] at ({x + 0.12:.3f},0.92) {{${' + '.join(str(m) for _, m, _ in reactifs)} = {tot_r}$ {unite}}};\n"
    x = 0.0
    for nom, m, c in produits:
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] ({x:.3f},0) rectangle ({x + m * k:.3f},0.45);\n"
        x += m * k
    tot_p = sum(m for _, m, _ in produits)
    s += f"\\node[leg,anchor=west] at ({x + 0.12:.3f},0.22) {{${tot_p}$ {unite}}};\n"
    s += "\\node[leg,anchor=east] at (-0.1,0.92) {réactifs};\n\\node[leg,anchor=east] at (-0.1,0.22) {produits};\n"
    xl = -1.6
    for nom, m, c in reactifs + produits:
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.4pt] ({xl:.2f},-0.75) rectangle ({xl + 0.3:.2f},-0.5);\n"
        s += f"\\node[legP,anchor=west] at ({xl + 0.35:.2f},-0.62) {{{nom}}};\n"
        xl += 0.55 + 0.17 * len(nom)
    return tikz(s)
FIGURES["ex5_cor2"] = barres_masses([("carbone", 12, "otInk!40"), ("dioxygène", 32, "red!35")], [("dioxyde de carbone", 44, "otInk!20")])

# ---------------------------------------------------------------------- ex6 : le moteur de la fusée
EQ_EAU = ([(2, "H2"), (1, "O2")], [(2, "H2O")])
FIGURES["en6_fusee"] = tikz(equation(*EQ_EAU, decompte=False))
FIGURES["ex6_cor"] = tikz(equation(*EQ_EAU))
FIGURES["ex6_cor2"] = barres_masses([("dihydrogène", 4, "otInk!10"), ("dioxygène", 32, "red!35")], [("eau", 36, "cyan!30")], k=0.075)

# ---------------------------------------------------------------------- ex7 : choisir la bonne équation
def bruleur7():
    s = "\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.7pt] (-0.5,0) rectangle (0.5,0.9);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] (-0.15,0.9) rectangle (0.15,1.6);\n"
    s += "\\filldraw[fill=blue!35,draw=blue!60,line width=0.5pt] (0,1.6) .. controls (-0.22,1.9) and (-0.1,2.3) .. (0,2.6) .. controls (0.1,2.3) and (0.22,1.9) .. (0,1.6);\n"
    s += "\\fill[cyan!30] (0,1.75) ellipse (0.06 and 0.18);\n"
    s += "\\node[leg,anchor=west] at (0.7,2.3) {flamme bleue du méthane};\n"
    s += "\\node[leg,anchor=west] at (0.7,1.2) {produits identifiés par les tests :\\\\eau et dioxyde de carbone};\n"
    s += "\\node[leg,anchor=north] at (0,-0.06) {bec de gaz};\n"
    return tikz(s)


FIGURES["en7_bruleur"] = bruleur7()
FIGURES["ex7_cor"] = tikz(equation(*EQ_METHANE))
EQ_FAUX = ([(1, "CH4"), (1, "O2")], [(1, "CO2"), (1, "H2O")])
FIGURES["ex7_cor2"] = tikz(equation(*EQ_FAUX))

# ---------------------------------------------------------------------- ex8 : le mélange qui réagit
AVANT8 = ["CH4", "CH4", "O2", "O2", "O2", "O2", "O2"]
APRES8 = ["CO2", "CO2", "H2O", "H2O", "H2O", "H2O", "O2"]
POS8 = [(0.65, 1.75), (1.9, 1.75), (3.15, 1.75), (0.65, 1.05), (1.9, 1.05), (3.15, 1.05), (1.9, 0.35)]


def melange8(cor=False, surligne=False):
    s = ""
    for x0, mols, titre in ((0.0, AVANT8, "avant"), (4.4, APRES8, "après")):
        s += f"\\draw[otInk!70,line width=0.8pt,rounded corners=3pt] ({x0:.2f},0) rectangle ({x0 + 3.8:.2f},2.2);\n"
        for (px, py), m in zip(POS8, mols):
            s += molecule(x0 + px, py, m)
        c = compte(mols)
        txt = f"{titre} : {c['C']} C, {c['H']} H, {c['O']} O" if cor else titre
        s += f"\\node[{'legV' if cor else 'leg'},anchor=north] at ({x0 + 1.9:.2f},-0.06) {{{txt}}};\n"
    if surligne:
        s += f"\\draw[otOrange!85!black,line width=1.2pt] ({4.4 + 1.9:.2f},0.35) ellipse (0.42 and 0.3);\n"
        s += "\\node[legO,anchor=south] at (6.3,2.25) {le dioxygène entouré\\\\n’a pas réagi (excès)};\n"
    s += "\\draw[flN] (3.88,1.1) -- (4.32,1.1);\n"
    COMPTES["ex8"] = (dict(compte(AVANT8)), dict(compte(APRES8)))
    return tikz(s)
FIGURES["en8_melange"] = melange8()
FIGURES["ex8_cor"] = melange8(cor=True)
FIGURES["ex8_cor2"] = melange8(cor=True, surligne=True)

# ---------------------------------------------------------------------- ex9 : le protoxyde d'azote
def cartouche9():
    s = "\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt,rounded corners=6pt] (0,0) rectangle (0.7,1.8);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] (0.25,1.8) rectangle (0.45,2.05);\n"
    s += "\\node[leg,anchor=north] at (0.35,-0.06) {cartouche\\\\de gaz};\n"
    s += molecule(3.5, 1.0, "N2O", 1.6)
    s += "\\node[leg,anchor=north] at (3.5,0.5) {molécule du gaz\\\\contenu dans\\\\la cartouche};\n"
    return tikz(s)
FIGURES["en9_cartouche"] = cartouche9()
FIGURES["ex9_cor"] = n2o_annote()
EQ_N2O = ([(2, "N2O")], [(2, "N2"), (1, "O2")])
FIGURES["ex9_cor2"] = tikz(equation(*EQ_N2O))

# ---------------------------------------------------------------------- ex10 : de l'air à l'engrais
EQ_NH3 = ([(1, "N2"), (3, "H2")], [(2, "NH3")])
FIGURES["en10_ammoniac"] = tikz(equation(*EQ_NH3, decompte=False))
FIGURES["ex10_cor"] = tikz(equation(*EQ_NH3))
FIGURES["ex10_cor2"] = barres_masses([("diazote", 28, "blue!25"), ("dihydrogène", 6, "otInk!10")], [("ammoniac", 34, "otNavy!25")], k=0.09)
