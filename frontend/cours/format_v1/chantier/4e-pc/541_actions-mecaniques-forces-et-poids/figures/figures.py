# -*- coding: utf-8 -*-
"""Figures de la notion « Actions mécaniques, forces et poids » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque force part de son point d'application (poids depuis le centre de gravité G, action d'un support
depuis la surface de contact, action d'un fil depuis le point d'attache), à l'échelle indiquée sous la figure ; une couleur
par force (poids en rouge, support ou fil en bleu, autre force en vert) ; deux forces opposées de même droite d'action sont
dessinées dans deux vignettes pour ne pas se superposer ; g = 9,8 N/kg (Terre), 1,6 N/kg (Lune), 3,7 N/kg (Mars).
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



# ###################################################################### PROPRE AU CHAPITRE (forces et poids)
COL_P = "red!75!black"          # poids
COL_S = "blue!65!black"         # action d'un support, d'un fil
COL_F = "otGreenDark"           # autre force
G_T, G_L, G_M = 9.8, 1.6, 3.7    # N/kg : Terre, Lune, Mars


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


def force(x, y, dx, dy, col, nom=None, pos="right", ep=1.7):
    """Flèche de force depuis son point d'application (x, y), avec un point marquant ce point."""
    s = f"\\draw[{col},line width={ep}pt,-{{Stealth[length=3mm]}}] ({x:.3f},{y:.3f}) -- ({x + dx:.3f},{y + dy:.3f});\n"
    s += f"\\fill[{col}] ({x:.3f},{y:.3f}) circle (0.06);\n"
    if nom:
        ex, ey = x + dx, y + dy
        anc = {"right": "west", "left": "east", "above": "south", "below": "north"}[pos]
        off = {"right": (0.15, 0), "left": (-0.15, 0), "above": (0, 0.12), "below": (0, -0.12)}[pos]
        st = "legR" if col == COL_P else ("legB" if col == COL_S else "legV")
        s += f"\\node[{st},anchor={anc}] at ({ex + off[0]:.3f},{ey + off[1]:.3f}) {{{nom}}};\n"
    return s


def point_G(x, y):
    return f"\\fill[otInk] ({x:.3f},{y:.3f}) circle (0.05);\n"


def echelle(x, y, cm=1.0, txt="$1$ cm pour $5$ N"):
    s = f"\\draw[otInk!80,line width=1pt] ({x:.2f},{y:.2f}) -- ({x + cm:.2f},{y:.2f});\n"
    s += f"\\draw[otInk!80,line width=1pt] ({x:.2f},{y - 0.08:.2f}) -- ({x:.2f},{y + 0.08:.2f});\n\\draw[otInk!80,line width=1pt] ({x + cm:.2f},{y - 0.08:.2f}) -- ({x + cm:.2f},{y + 0.08:.2f});\n"
    s += f"\\node[legP,anchor=west] at ({x + cm + 0.12:.2f},{y:.2f}) {{échelle : {txt}}};\n"
    return s


def bulle(x, y, txt, w=1.5, h=0.62, col="otNavy!8"):
    return (f"\\filldraw[fill={col},draw=otNavy,line width=0.8pt,rounded corners=8pt] ({x - w / 2:.2f},{y - h / 2:.2f}) rectangle ({x + w / 2:.2f},{y + h / 2:.2f});\n"
            f"\\node[legN] at ({x:.2f},{y:.2f}) {{{txt}}};\n")


def lien(x1, y1, x2, y2, contact=True):
    st = "solid" if contact else "dashed"
    return f"\\draw[otInk!80,line width=1.3pt,{st}] ({x1:.2f},{y1:.2f}) -- ({x2:.2f},{y2:.2f});\n"


def doi(objets, liens, legende=True, w=1.5):
    """objets : {nom: (x, y)} ; liens : [(a, b, contact)] ; l'objet étudié est le premier, coloré."""
    s = ""
    for k, (nom, (x, y)) in enumerate(objets.items()):
        s += bulle(x, y, nom, w=max(w, 0.2 * len(nom) + 0.4), col="otOrange!18" if k == 0 else "otNavy!8")
    for a, b, c in liens:
        (x1, y1), (x2, y2) = objets[a], objets[b]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        wa = max(w, 0.2 * len(a) + 0.4) / 2
        wb = max(w, 0.2 * len(b) + 0.4) / 2
        ta = min(wa / abs(ux) if abs(ux) > 1e-9 else 9, 0.31 / abs(uy) if abs(uy) > 1e-9 else 9)
        tb = min(wb / abs(ux) if abs(ux) > 1e-9 else 9, 0.31 / abs(uy) if abs(uy) > 1e-9 else 9)
        s += lien(x1 + ux * (ta + 0.05), y1 + uy * (ta + 0.05), x2 - ux * (tb + 0.05), y2 - uy * (tb + 0.05), c)
    if legende:
        xs = min(x for x, y in objets.values()) - 0.6
        ys = min(y for x, y in objets.values()) - 0.9
        s += lien(xs, ys, xs + 0.8, ys, True) + f"\\node[legP,anchor=west] at ({xs + 0.9:.2f},{ys:.2f}) {{action de contact}};\n"
        s += lien(xs + 4.1, ys, xs + 4.9, ys, False) + f"\\node[legP,anchor=west] at ({xs + 5.0:.2f},{ys:.2f}) {{action à distance}};\n"
    return s


def caisse(x, y, w=1.6, h=1.1, col="brown!35!orange!45"):
    s = f"\\filldraw[fill={col},draw=brown!60!black,line width=0.8pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"
    s += f"\\draw[brown!60!black,line width=0.5pt] ({x:.2f},{y:.2f}) -- ({x + w:.2f},{y + h:.2f});\n" if False else ""
    return s


def sol(x1, x2, y=0.0, col="otInk!20"):
    return (f"\\fill[{col}] ({x1:.2f},{y - 0.25:.2f}) rectangle ({x2:.2f},{y:.2f});\n"
            f"\\draw[otInk!70,line width=0.8pt] ({x1:.2f},{y:.2f}) -- ({x2:.2f},{y:.2f});\n")


def aimant(x, y):
    s = f"\\draw[red!70!black,line width=6pt] ({x:.2f},{y + 0.5:.2f}) -- ({x - 0.5:.2f},{y + 0.5:.2f}) arc[start angle=90,end angle=180,radius=0.0];\n" if False else ""
    s += f"\\filldraw[fill=red!65,draw=red!40!black,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + 0.7:.2f},{y + 0.3:.2f});\n"
    s += f"\\filldraw[fill=blue!55,draw=blue!40!black,line width=0.5pt] ({x:.2f},{y - 0.6:.2f}) rectangle ({x + 0.7:.2f},{y - 0.3:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] ({x - 0.5:.2f},{y - 0.6:.2f}) rectangle ({x:.2f},{y + 0.3:.2f});\n"
    return s


def trombone(x, y):
    return (f"\\draw[otInk!75,line width=1pt,rounded corners=2pt] ({x:.2f},{y - 0.1:.2f}) -- ({x + 0.6:.2f},{y - 0.1:.2f}) -- ({x + 0.6:.2f},{y + 0.1:.2f}) "
            f"-- ({x + 0.05:.2f},{y + 0.1:.2f}) -- ({x + 0.05:.2f},{y - 0.04:.2f}) -- ({x + 0.5:.2f},{y - 0.04:.2f});\n")


def livre(x, y, w=1.8, h=0.4):
    s = f"\\filldraw[fill=otNavy!45,draw=otNavy,line width=0.8pt,rounded corners=1pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"
    s += f"\\fill[white] ({x + 0.06:.2f},{y + 0.06:.2f}) rectangle ({x + w - 0.04:.2f},{y + 0.12:.2f});\n"
    return s


def table_(x, y, w=3.0):
    s = f"\\filldraw[fill=brown!45!orange!50,draw=brown!60!black,line width=0.8pt] ({x:.2f},{y - 0.15:.2f}) rectangle ({x + w:.2f},{y:.2f});\n"
    for dx in (0.15, w - 0.3):
        s += f"\\filldraw[fill=brown!45!orange!50,draw=brown!60!black,line width=0.6pt] ({x + dx:.2f},{y - 1.2:.2f}) rectangle ({x + dx + 0.15:.2f},{y - 0.15:.2f});\n"
    return s


def dynamometre(x, y_haut, lecture, nmax=10, h=2.4, masse=True, txt_masse=None):
    """Dynamomètre vertical : crochet du haut en (x, y_haut) ; graduations de 0 à nmax N ; index à « lecture »."""
    s = f"\\draw[otInk!70,line width=1pt] ({x:.2f},{y_haut + 0.25:.2f}) -- ({x:.2f},{y_haut:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=2pt] ({x - 0.25:.2f},{y_haut - h:.2f}) rectangle ({x + 0.25:.2f},{y_haut:.2f});\n"
    k = (h - 0.3) / nmax
    for n in range(nmax + 1):
        yy = y_haut - 0.15 - n * k
        s += f"\\draw[otInk!70,line width=0.4pt] ({x - 0.25:.2f},{yy:.3f}) -- ({x - 0.12 if n % 5 else x - 0.05:.2f},{yy:.3f});\n"
        if n % 5 == 0:
            s += f"\\node[legP,anchor=east] at ({x - 0.32:.2f},{yy:.3f}) {{${n}$}};\n"
    yi = y_haut - 0.15 - lecture * k
    s += f"\\draw[red!75!black,line width=1.2pt] ({x - 0.22:.2f},{yi:.3f}) -- ({x + 0.22:.2f},{yi:.3f});\n"
    s += f"\\draw[otInk!70,line width=1pt] ({x:.2f},{y_haut - h:.2f}) -- ({x:.2f},{y_haut - h - 0.3:.2f});\n"
    if masse:
        yb = y_haut - h - 0.3
        s += f"\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt,rounded corners=1pt] ({x - 0.28:.2f},{yb - 0.55:.2f}) rectangle ({x + 0.28:.2f},{yb:.2f});\n"
        if txt_masse:
            s += f"\\node[leg,anchor=west] at ({x + 0.4:.2f},{yb - 0.28:.2f}) {{{txt_masse}}};\n"
    s += f"\\node[legP,anchor=south] at ({x - 0.55:.2f},{y_haut + 0.05:.2f}) {{N}};\n"
    return s


def astronaute(x, y, h=1.7):
    s = personnage(x, y, h, "otInk!12")
    s += f"\\draw[otInk!60,line width=0.6pt] ({x:.3f},{y + 0.905 * h:.3f}) circle ({0.13 * h:.3f});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!60,line width=0.5pt] ({x - 0.17 * h:.3f},{y + 0.5 * h:.3f}) rectangle ({x - 0.11 * h:.3f},{y + 0.76 * h:.3f});\n"
    return s


# ###################################################################### COURS
def actions_cours():
    s = ""
    # contact localisé : doigt qui pousse une boîte
    s += sol(-0.2, 2.6) + caisse(1.0, 0.0, 1.2, 0.9)
    s += "\\filldraw[fill=orange!30!white,draw=brown!50!black,line width=0.6pt,rounded corners=3pt] (0.0,0.38) rectangle (1.0,0.58);\n"
    s += "\\node[leg,anchor=north] at (1.2,-0.35) {contact localisé :\\\\le doigt pousse\\\\la boîte};\n"
    # contact réparti : livre posé sur la table
    s += table_(3.3, 1.2, 2.4) + livre(3.6, 1.2, 1.8, 0.35)
    s += "\\node[leg,anchor=north] at (4.5,-0.35) {contact réparti :\\\\la table soutient\\\\tout le livre};\n"
    # à distance : aimant et trombone
    s += aimant(6.8, 0.9) + trombone(7.85, 0.75)
    s += "\\node[leg,anchor=north] at (7.6,-0.35) {à distance :\\\\l’aimant attire\\\\le trombone};\n"
    return tikz(s)


FIGURES["c_actions"] = actions_cours()
FIGURES["c_doi"] = tikz(doi({"livre": (2.0, 1.2), "table": (0.0, 0.0), "Terre": (4.0, 0.0)},
                            [("livre", "table", True), ("livre", "Terre", False)]))


def force_cours(cor=True, k=1.0):
    s = sol(-0.4, 6.4) + caisse(0.0, 0.0, 1.8, 1.2)
    s += "\\draw[brown!50!black,line width=1.4pt] (1.8,0.6) -- (2.15,0.6);\n"
    s += f"\\draw[otInk!45,line width=0.6pt,dashed] (1.8,0.6) -- ({1.8 + 3.0 * k + 0.9:.2f},0.6);\n" if cor else ""
    s += force(1.8, 0.6, 3.0 * k, 0.0, COL_F)
    if cor:
        s += "\\draw[rappel] (1.82,0.55) -- (2.2,-0.55);\n\\node[leg,anchor=north] at (2.2,-0.58) {point d’application A};\n"
        s += f"\\node[legV,anchor=south] at ({1.8 + 1.8 * k:.2f},0.72) {{valeur : $150$ N ($3$ cm)\\\\sens : vers la droite}};\n"
        s += f"\\node[legG,anchor=west] at ({1.8 + 3.0 * k + 1.0:.2f},0.6) {{direction}};\n"
        s += f"\\node[legV,anchor=north] at ({1.8 + 2.6 * k:.2f},0.42) {{sens : vers la droite}};\n" if False else ""
    s += echelle(0.0, 2.4, 1.0, "$1$ cm pour $50$ N")
    return tikz(s)


FIGURES["c_force"] = force_cours()
FIGURES["c_dynamometre"] = tikz(dynamometre(0.0, 3.0, 4.9, txt_masse="masse de $500$ g"),
                                "\\draw[rappel] (0.25,1.82) -- (0.9,2.1);\n\\node[leg,anchor=west] at (0.95,2.1) {lecture :\\\\environ $4{,}9$ N};\n")


def poids_cours():
    s = "\\shade[ball color=orange!70] (0,0) circle (0.6);\n" + point_G(0, 0)
    s += "\\node[leg,anchor=east] at (-0.12,0.15) {G};\n"
    s += "\\draw[otInk!40,line width=0.5pt,dashed] (0,0.9) -- (0,-3.0);\n"
    s += force(0, 0, 0, -2.45, COL_P, "poids $P = 4{,}9$ N", "right")
    s += "\\node[leg,anchor=west] at (0.8,0.45) {ballon de $0{,}5$ kg :\\\\$P = 0{,}5 \\times 9{,}8 = 4{,}9$ N};\n"
    s += echelle(-1.2, -3.4, 1.0, "$1$ cm pour $2$ N")
    return tikz(s)


FIGURES["c_poids"] = poids_cours()
M_ASTRO = 80


def terre_lune_cours():
    s = ""
    for j, (lieu, g, col) in enumerate((("sur la Terre", G_T, "green!40!black!30"), ("sur la Lune", G_L, "otInk!25"))):
        x0 = 4.0 * j
        s += sol(x0 - 1.2, x0 + 1.6, 0.0, col) + astronaute(x0, 0.0, 1.8)
        P = M_ASTRO * g
        s += point_G(x0 + 0.02, 0.95) + force(x0 + 0.02, 0.95, 0, -P / 200, COL_P)
        s += f"\\node[legR,anchor=west] at ({x0 + 0.5:.2f},{0.95 - P / 400:.2f}) {{$P = {fmt(P)}$ N}};\n"
        s += f"\\node[leg,anchor=north] at ({x0 + 0.2:.2f},-3.55) {{{lieu} :\\\\$m = {M_ASTRO}$ kg}};\n"
    s += echelle(-1.2, -4.6, 1.0, "$1$ cm pour $200$ N")
    return tikz(s)


FIGURES["c_terre_lune"] = terre_lune_cours()
PM = [(0, 0), (0.1, 0.98), (0.2, 1.96), (0.3, 2.94), (0.4, 3.92), (0.5, 4.9)]
FIGURES["c_graphe"] = courbe([(PM, "otNavy", "1.2pt")], 0.55, 0, 5.4, "0,0.1,0.2,0.3,0.4,0.5", "0,1,2,3,4,5",
                             xlabel="masse $m$ (kg)", ylabel="poids $P$ (N)", points=True)


def livre_forces(m=1.0, k=0.2, deux=True, cor=True):
    P = m * G_T
    L = P * k
    s = ""
    # poids
    s += table_(0.0, 0.0, 2.6) + livre(0.4, 0.0, 1.8, 0.4) + point_G(1.3, 0.2)
    s += force(1.3, 0.2, 0, -L, COL_P, "poids $P$", "right")
    s += "\\node[leg,anchor=south] at (1.3,0.5) {poids du livre};\n"
    if deux:
        x0 = 3.8
        s += table_(x0, 0.0, 2.6) + livre(x0 + 0.4, 0.0, 1.8, 0.4)
        s += force(x0 + 1.3, 0.0, 0, L, COL_S, "action de\\\\la table $R$", "right")
        s += f"\\node[leg,anchor=north] at ({x0 + 1.3:.2f},-1.3) {{action de la table}};\n"
        s += f"\\node[leg,anchor=south] at ({x0 + 1.3:.2f},{L + 0.25:.2f}) {{}};\n" if False else ""
    s += f"\\node[legG,anchor=north] at (3.2,-2.2) {{même direction, sens opposés, même valeur : ${fmt(P)}$ N}};\n"
    s += echelle(0.0, -2.9, 1.0, "$1$ cm pour $5$ N")
    return tikz(s)


FIGURES["c_livre"] = livre_forces()


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : contact ou à distance
def ballon(x, y, r=0.3):
    return f"\\shade[ball color=white] ({x:.2f},{y:.2f}) circle ({r});\n\\draw[otInk!70,line width=0.5pt] ({x:.2f},{y:.2f}) circle ({r});\n"


def chaussure(x, y):
    return (f"\\filldraw[fill=otNavy!60,draw=otNavy,line width=0.6pt,rounded corners=3pt] ({x - 0.75:.2f},{y:.2f}) -- ({x:.2f},{y:.2f}) "
            f"-- ({x:.2f},{y + 0.22:.2f}) -- ({x - 0.45:.2f},{y + 0.35:.2f}) -- ({x - 0.5:.2f},{y + 0.85:.2f}) -- ({x - 0.75:.2f},{y + 0.85:.2f}) -- cycle;\n")


def voilier(x, y):
    s = f"\\filldraw[fill=brown!45!orange!50,draw=brown!60!black,line width=0.7pt] ({x - 0.8:.2f},{y + 0.3:.2f}) -- ({x + 0.8:.2f},{y + 0.3:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- ({x - 0.55:.2f},{y:.2f}) -- cycle;\n"
    s += f"\\draw[otInk!75,line width=1pt] ({x:.2f},{y + 0.3:.2f}) -- ({x:.2f},{y + 1.8:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x + 0.05:.2f},{y + 1.75:.2f}) .. controls ({x + 0.55:.2f},{y + 1.2:.2f}) and ({x + 0.55:.2f},{y + 0.8:.2f}) .. ({x + 0.05:.2f},{y + 0.4:.2f}) -- cycle;\n"
    s += f"\\fill[cyan!20] ({x - 1.0:.2f},{y - 0.15:.2f}) rectangle ({x + 1.0:.2f},{y + 0.05:.2f});\n"
    return s


def vent(x, y):
    s = ""
    for dy in (0.0, 0.4, 0.8):
        s += f"\\draw[otInk!50,line width=0.8pt,-{{Stealth[length=1.6mm]}}] ({x:.2f},{y + dy:.2f}) .. controls ({x + 0.2:.2f},{y + dy + 0.1:.2f}) and ({x + 0.35:.2f},{y + dy - 0.1:.2f}) .. ({x + 0.55:.2f},{y + dy:.2f});\n"
    return s


def situations1(cor=False):
    s = ""
    # A : pied et ballon (en haut à gauche)
    s += sol(0.0, 2.4, 3.7) + chaussure(1.0, 3.75) + ballon(1.35, 4.0)
    # B : aimant et trombone (en haut à droite)
    s += aimant(4.3, 4.6) + trombone(5.35, 4.45)
    # C : vent et voile (en bas à gauche)
    s += vent(0.0, 0.8) + voilier(1.6, 0.15)
    # D : pomme qui tombe (en bas à droite)
    s += sol(4.0, 6.4) + "\\fill[brown!55!black] (4.4,0) rectangle (4.56,1.2);\n\\fill[green!45!black!70] (4.48,1.6) circle (0.5);\n"
    s += "\\filldraw[fill=red!70,draw=red!40!black,line width=0.4pt] (5.3,0.8) circle (0.11);\n"
    noms = ["A : le pied\\\\frappe le ballon", "B : l’aimant\\\\et le trombone", "C : le vent\\\\pousse la voile", "D : la pomme\\\\tombe"]
    if cor:
        noms = ["A : contact\\\\localisé", "B : à distance\\\\(magnétique)", "C : contact\\\\réparti", "D : à distance\\\\(attraction\\\\de la Terre)"]
    for (xc, yc), txt in zip(((1.2, 3.35), (4.9, 3.35), (1.2, -0.35), (5.0, -0.35)), noms):
        s += f"\\node[{'legV' if cor else 'leg'},anchor=north] at ({xc:.2f},{yc:.2f}) {{{txt}}};\n"
    return tikz(s)


FIGURES["en1_situations"] = situations1()
FIGURES["ex1_cor"] = situations1(cor=True)
FIGURES["ex1_cor2"] = tikz(tableau_fig([["action", "type"], ["pied sur ballon", "contact localisé"], ["aimant sur trombone", "à distance"],
                                        ["vent sur voile", "contact réparti"], ["Terre sur pomme", "à distance"]], [3.6, 3.2]))

# ---------------------------------------------------------------------- ex2 : la lampe suspendue
M2 = 0.4
P2 = M2 * G_T


def lampe2(x=0.0, y=0.0, forces_=False, k=0.5):
    s = f"\\fill[otInk!20] ({x - 1.4:.2f},{y + 3.4:.2f}) rectangle ({x + 1.4:.2f},{y + 3.65:.2f});\n\\draw[otInk!70,line width=0.8pt] ({x - 1.4:.2f},{y + 3.4:.2f}) -- ({x + 1.4:.2f},{y + 3.4:.2f});\n"
    s += f"\\draw[otInk!80,line width=1pt] ({x:.2f},{y + 3.4:.2f}) -- ({x:.2f},{y + 1.05:.2f});\n"
    s += (f"\\filldraw[fill=yellow!40,draw=otInk!75,line width=0.8pt] ({x - 0.18:.2f},{y + 1.05:.2f}) -- ({x + 0.18:.2f},{y + 1.05:.2f}) "
          f"-- ({x + 0.65:.2f},{y + 0.35:.2f}) -- ({x - 0.65:.2f},{y + 0.35:.2f}) -- cycle;\n")
    s += f"\\shade[ball color=yellow!60] ({x:.2f},{y + 0.3:.2f}) circle (0.17);\n"
    if forces_:
        s += point_G(x, y + 0.6) + "\\node[leg,anchor=west] at ({:.2f},{:.2f}) {{G}};\n".format(x + 0.08, y + 0.72)
        s += force(x, y + 0.6, 0, -P2 * k, COL_P, "poids $P$", "right")
        s += force(x, y + 1.05, 0, P2 * k, COL_S, "action du fil $T$", "right")
    return s


FIGURES["en2_lampe"] = tikz(lampe2(), "\\node[leg,anchor=west] at (0.8,0.7) {lampe de\\\\$400$ g};\n")
FIGURES["ex2_cor"] = tikz(doi({"lampe": (0.0, 1.2), "fil": (-1.8, 0.0), "Terre": (1.8, 0.0)}, [("lampe", "fil", True), ("lampe", "Terre", False)]))
FIGURES["ex2_cor2"] = tikz(lampe2(forces_=True), echelle(-1.4, -1.9, 1.0, "$1$ cm pour $2$ N"))

# ---------------------------------------------------------------------- ex3 : lire une force
F3, K3 = 150, 1 / 50


def caisse3(cor=False):
    s = sol(-0.4, 6.4) + caisse(0.0, 0.0, 1.8, 1.2)
    s += "\\draw[brown!50!black,line width=1.4pt] (1.8,0.6) -- (2.15,0.6);\n"
    s += force(1.8, 0.6, F3 * K3, 0.0, COL_F, "$F$", "right")
    s += "\\node[leg,anchor=north west] at (1.86,0.52) {A};\n"
    for i in range(4):
        s += f"\\draw[otInk!60,line width=0.5pt] ({1.8 + i:.2f},1.0) -- ({1.8 + i:.2f},1.15);\n"
    s += "\\draw[otInk!60,line width=0.5pt] (1.8,1.08) -- (4.8,1.08);\n\\node[legP,anchor=south] at (3.3,1.27) {graduations tous les $1$ cm};\n"
    s += echelle(0.0, 2.4, 1.0, "$1$ cm pour $50$ N")
    s += "\\node[leg,anchor=north] at (0.9,-0.35) {caisse tirée par une corde attachée en A};\n"
    return tikz(s)


FIGURES["en3_caisse"] = caisse3()
FIGURES["ex3_cor"] = force_cours()
FIGURES["ex3_cor2"] = tikz(tableau_fig([["caractéristique", "valeur"], ["point d’application", "A"], ["direction", "horizontale"],
                                        ["sens", "vers la droite"], ["valeur", "$3 \\times 50 = 150$ N"]], [3.4, 3.4]))

# ---------------------------------------------------------------------- ex4 : calculer un poids
OBJ4 = [("sac à dos", 5), ("élève", 45), ("voiture", 1200)]


def sac(x, y):
    s = f"\\filldraw[fill=otOrange!60,draw=otInk!75,line width=0.8pt,rounded corners=6pt] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 1.2:.2f});\n"
    s += f"\\filldraw[fill=otOrange!40,draw=otInk!75,line width=0.6pt,rounded corners=3pt] ({x - 0.35:.2f},{y + 0.15:.2f}) rectangle ({x + 0.35:.2f},{y + 0.55:.2f});\n"
    s += f"\\draw[otInk!75,line width=1pt] ({x - 0.2:.2f},{y + 1.2:.2f}) .. controls ({x - 0.2:.2f},{y + 1.45:.2f}) and ({x + 0.2:.2f},{y + 1.45:.2f}) .. ({x + 0.2:.2f},{y + 1.2:.2f});\n"
    return s


def objets4():
    s = sac(0.0, 0.0) + personnage(2.4, 0.0, 1.7) + "\\draw[otInk!60,line width=0.8pt] (4.0,0) -- (7.6,0);\n"
    s += voiture_(5.8, 0.0)
    s += "\\node[leg,anchor=north] at (0.0,-0.1) {sac à dos :\\\\$5$ kg};\n\\node[leg,anchor=north] at (2.4,-0.1) {élève :\\\\$45$ kg};\n"
    s += "\\node[leg,anchor=north] at (5.8,-0.1) {voiture :\\\\$1~200$ kg};\n"
    return tikz(s)


def voiture_(x, y):
    s = (f"\\filldraw[fill=otNavy!55,draw=otNavy,line width=0.7pt,rounded corners=3pt] ({x - 1.2:.2f},{y + 0.22:.2f}) -- ({x + 1.2:.2f},{y + 0.22:.2f}) "
         f"-- ({x + 1.2:.2f},{y + 0.62:.2f}) -- ({x + 0.6:.2f},{y + 0.7:.2f}) -- ({x + 0.3:.2f},{y + 1.05:.2f}) -- ({x - 0.55:.2f},{y + 1.05:.2f}) "
         f"-- ({x - 0.85:.2f},{y + 0.7:.2f}) -- ({x - 1.2:.2f},{y + 0.64:.2f}) -- cycle;\n")
    for dx in (-0.68, 0.68):
        s += f"\\filldraw[fill=black!75,draw=black,line width=0.5pt] ({x + dx:.2f},{y + 0.24:.2f}) circle (0.24);\n\\fill[otInk!35] ({x + dx:.2f},{y + 0.24:.2f}) circle (0.1);\n"
    return s


FIGURES["en4_objets"] = objets4()
FIGURES["ex4_cor"] = tikz(tableau_fig([["objet", "calcul", "poids"]] + [[n, f"$P = {fmt(m).replace('1200', '1~200')} \\times 9{{,}}8$", f"${fmt(m * G_T).replace('11760', '11~760')}$ N"] for n, m in OBJ4],
                                      [2.2, 3.4, 2.2]))
K4 = 1 / 20


def sac4():
    s = sac(0.0, 0.0) + point_G(0.0, 0.6) + "\\node[leg,anchor=east] at (-0.08,0.75) {G};\n"
    s += sol(-1.0, 1.0, 0.0)
    s += force(0.0, 0.6, 0, -5 * G_T * K4, COL_P, "poids $P = 49$ N", "right")
    s += echelle(-1.0, -2.6, 1.0, "$1$ cm pour $20$ N")
    return tikz(s)


FIGURES["ex4_cor2"] = sac4()

# ---------------------------------------------------------------------- ex5 : l'astronaute
M5 = 120


def lune5():
    s = sol(-1.6, 3.0, 0.0, "otInk!25") + astronaute(0.0, 0.0, 1.8)
    s += "\\shade[ball color=blue!55!cyan] (2.3,2.0) circle (0.3);\n\\node[leg,anchor=north] at (2.3,1.65) {la Terre\\\\vue de la Lune};\n"
    s += "\\node[leg,anchor=north] at (0.4,-0.35) {astronaute équipé sur la Lune : $120$ kg};\n"
    return tikz(s)


FIGURES["en5_lune"] = lune5()
FIGURES["ex5_cor"] = tikz(tableau_fig([["", "sur la Terre", "sur la Lune"], ["masse", "$120$ kg", "$120$ kg"],
                                       ["poids", "$120 \\times 9{,}8 = 1~176$ N", "$120 \\times 1{,}6 = 192$ N"]], [1.6, 3.6, 3.4]))


def fleches5():
    s = ""
    for j, (lieu, g) in enumerate((("sur la Terre", G_T), ("sur la Lune", G_L))):
        x0 = 3.6 * j
        P = M5 * g
        s += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] ({x0 - 0.3:.2f},0.6) rectangle ({x0 + 0.3:.2f},1.4);\n"
        s += point_G(x0, 1.0) + f"\\node[leg,anchor=east] at ({x0 - 0.35:.2f},1.05) {{G}};\n"
        s += force(x0, 1.0, 0, -P / 400, COL_P, f"$P = {fmt(P).replace('1176', '1~176')}$ N", "right")
        s += f"\\node[leg,anchor=south] at ({x0:.2f},1.5) {{{lieu}}};\n"
    s += echelle(-0.4, -2.6, 1.0, "$1$ cm pour $400$ N")
    return tikz(s)


FIGURES["ex5_cor2"] = fleches5()

# ---------------------------------------------------------------------- ex6 : le dynamomètre
MES6 = [(100, 0.98), (200, 1.95), (300, 2.95), (400, 3.92), (500, 4.90)]


def mesures6():
    s = dynamometre(0.0, 3.0, 1.95, nmax=5, txt_masse="$200$ g")
    s += tableau_fig([["$m$ (g)", "$P$ (N)"]] + [[f"${m}$", f"${fr(p, 2)}$"] for m, p in MES6], [1.4, 1.4], x0=2.3, y0=3.0)
    return tikz(s)


FIGURES["en6_mesures"] = mesures6()
FIGURES["ex6_cor"] = courbe([([(0, 0)] + [(m / 1000, p) for m, p in MES6], "otNavy", "1.2pt")], 0.55, 0, 5.4, "0,0.1,0.2,0.3,0.4,0.5", "0,1,2,3,4,5",
                            xlabel="masse $m$ (kg)", ylabel="poids $P$ (N)", points=True)
FIGURES["ex6_cor2"] = tikz(tableau_fig([["$m$ (kg)", "$P \\div m$ (N/kg)"]] + [[f"${fr(m / 1000, 1)}$", f"${fr(p / (m / 1000), 2)}$"] for m, p in MES6],
                                       [2.0, 3.0]))

# ---------------------------------------------------------------------- ex7 : le seau du puits
M7, K7 = 12, 1 / 40
P7 = M7 * G_T


def seau(x, y, forces_=False):
    s = f"\\filldraw[fill=otInk!10,draw=otInk!80,line width=0.8pt] ({x - 0.5:.2f},{y + 0.9:.2f}) -- ({x + 0.5:.2f},{y + 0.9:.2f}) -- ({x + 0.38:.2f},{y:.2f}) -- ({x - 0.38:.2f},{y:.2f}) -- cycle;\n"
    s += f"\\draw[otInk!80,line width=1pt] ({x - 0.5:.2f},{y + 0.9:.2f}) .. controls ({x - 0.5:.2f},{y + 1.45:.2f}) and ({x + 0.5:.2f},{y + 1.45:.2f}) .. ({x + 0.5:.2f},{y + 0.9:.2f});\n"
    if forces_:
        s += point_G(x, y + 0.45) + f"\\node[leg,anchor=east] at ({x - 0.08:.2f},{y + 0.55:.2f}) {{G}};\n"
        s += force(x, y + 0.45, 0, -P7 * K7, COL_P, "poids $P$", "right")
        s += force(x, y + 1.31, 0, P7 * K7, COL_S, "action de la corde $T$", "right")
    return s


def puits7():
    s = "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.8pt] (-1.6,0) rectangle (-1.0,1.0);\n\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.8pt] (1.0,0) rectangle (1.6,1.0);\n"
    s += "\\draw[brown!55!black,line width=2pt] (-1.3,1.0) -- (-1.3,3.2) -- (1.3,3.2) -- (1.3,1.0);\n"
    s += "\\filldraw[fill=brown!45,draw=brown!60!black,line width=0.6pt] (0,3.2) circle (0.18);\n"
    s += "\\draw[otInk!80,line width=1pt] (0,3.02) -- (0,1.81);\n" + seau(0.0, 0.5)
    s += "\\node[leg,anchor=west] at (1.8,1.4) {seau plein\\\\d’eau : $12$ kg};\n"
    return tikz(s)


FIGURES["en7_puits"] = puits7()
FIGURES["ex7_cor"] = tikz(seau(0.0, 0.0, True), echelle(-1.0, -3.4, 1.0, "$1$ cm pour $40$ N"))
FIGURES["ex7_cor2"] = tikz(doi({"seau": (0.0, 1.2), "corde": (-1.8, 0.0), "Terre": (1.8, 0.0)}, [("seau", "corde", True), ("seau", "Terre", False)]))

# ---------------------------------------------------------------------- ex8 : le robot sur Mars
M8 = 1025


def rover(x, y):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!80,line width=0.8pt,rounded corners=2pt] ({x - 1.1:.2f},{y + 0.55:.2f}) rectangle ({x + 1.1:.2f},{y + 1.0:.2f});\n"
    for dx in (-0.85, 0.0, 0.85):
        s += f"\\filldraw[fill=black!70,draw=black,line width=0.5pt] ({x + dx:.2f},{y + 0.22:.2f}) circle (0.22);\n"
        s += f"\\draw[otInk!70,line width=0.8pt] ({x + dx:.2f},{y + 0.22:.2f}) -- ({x + dx * 0.8:.2f},{y + 0.55:.2f});\n"
    s += f"\\draw[otInk!80,line width=1.2pt] ({x + 0.7:.2f},{y + 1.0:.2f}) -- ({x + 0.7:.2f},{y + 1.8:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.6pt] ({x + 0.5:.2f},{y + 1.8:.2f}) rectangle ({x + 0.95:.2f},{y + 2.05:.2f});\n"
    return s


def mars8():
    s = sol(-1.6, 3.4, 0.0, "orange!45!red!45") + rover(0.0, 0.0)
    s += "\\node[leg,anchor=west] at (1.6,1.3) {robot martien :\\\\$1~025$ kg};\n"
    return tikz(s)


FIGURES["en8_mars"] = mars8()
FIGURES["ex8_cor"] = tikz(tableau_fig([["", "calcul", "poids"], ["sur la Terre", "$1~025 \\times 9{,}8$", "$\\approx 10~045$ N"],
                                       ["sur Mars", "$1~025 \\times 3{,}7$", "$\\approx 3~793$ N"]], [2.2, 3.2, 2.4]))


def barres8():
    k = 0.00045
    s = ""
    for j, (nom, P, c) in enumerate((("sur la Terre", M8 * G_T, "green!40!black!40"), ("sur Mars", M8 * G_M, "orange!50!red!40"))):
        y = -0.65 * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({P * k:.3f},{y + 0.42:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.21:.2f}) {{{nom}}};\n"
        s += f"\\node[legP,anchor=west] at ({P * k + 0.1:.3f},{y + 0.21:.2f}) {{${fmt(int(P + 0.5)).replace('10045', '10~045').replace('3793', '3~793')}$ N}};\n"
    s += "\\node[legG,anchor=north] at (2.2,-0.85) {poids du robot ; sa masse reste $1~025$ kg};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = barres8()

# ---------------------------------------------------------------------- ex9 : l'élève sur sa chaise
M9, K9 = 50, 1 / 200
P9 = M9 * G_T


def chaise(x, y):
    s = f"\\draw[brown!60!black,line width=2.2pt] ({x - 0.5:.2f},{y:.2f}) -- ({x - 0.5:.2f},{y + 0.9:.2f}) -- ({x + 0.5:.2f},{y + 0.9:.2f}) -- ({x + 0.5:.2f},{y:.2f});\n"
    s += f"\\draw[brown!60!black,line width=2.2pt] ({x - 0.5:.2f},{y + 0.9:.2f}) -- ({x - 0.5:.2f},{y + 1.9:.2f});\n"
    return s


def eleve_assis(x, y):
    """Élève assis sur une chaise dont le siège est à la hauteur y."""
    s = f"\\draw[blue!45!black,line width=5pt,line cap=round] ({x - 0.3:.2f},{y + 0.1:.2f}) -- ({x + 0.5:.2f},{y + 0.1:.2f}) -- ({x + 0.55:.2f},{y - 0.8:.2f});\n"
    s += f"\\fill[otOrange!75,rounded corners=2pt] ({x - 0.45:.2f},{y + 0.05:.2f}) rectangle ({x - 0.05:.2f},{y + 0.85:.2f});\n"
    s += f"\\fill[orange!30!white] ({x - 0.25:.2f},{y + 1.05:.2f}) circle (0.17);\n"
    s += f"\\fill[brown!65!black] ({x - 0.42:.2f},{y + 1.08:.2f}) arc[start angle=170,end angle=10,radius=0.172] -- cycle;\n"
    s += f"\\draw[otOrange!75,line width=3pt,line cap=round] ({x - 0.2:.2f},{y + 0.7:.2f}) -- ({x + 0.15:.2f},{y + 0.4:.2f});\n"
    return s


def chaise9():
    s = sol(-1.2, 1.6) + chaise(0.0, 0.0) + eleve_assis(0.0, 0.92)
    s += "\\node[leg,anchor=north] at (0.2,-0.35) {élève de $50$ kg\\\\assis sur une chaise};\n"
    return tikz(s)


FIGURES["en9_chaise"] = chaise9()
FIGURES["ex9_cor"] = tikz(doi({"élève": (0.0, 1.2), "chaise": (-1.9, 0.0), "Terre": (1.9, 0.0)}, [("élève", "chaise", True), ("élève", "Terre", False)]))


def forces9():
    s = ""
    for j in range(2):
        x0 = 4.0 * j
        s += sol(x0 - 1.2, x0 + 1.4) + chaise(x0, 0.0) + eleve_assis(x0, 0.92)
        if j == 0:
            s += point_G(x0 - 0.2, 1.4)
            s += force(x0 - 0.2, 1.4, 0, -P9 * K9, COL_P, "poids $P$", "left")
            s += f"\\node[leg,anchor=south] at ({x0:.2f},2.3) {{poids de l’élève, appliqué en G}};\n"
        else:
            s += force(x0 - 0.05, 0.92, 0, P9 * K9, COL_S, "action de\\\\la chaise $R$", "right")
            s += f"\\node[leg,anchor=south] at ({x0:.2f},{0.92 + P9 * K9 + 0.45:.2f}) {{}};\n" if False else ""
    s += f"\\node[legG,anchor=north] at (2.0,-1.7) {{même direction, sens opposés, même valeur : $490$ N}};\n"
    s += echelle(0.0, -2.35, 1.0, "$1$ cm pour $200$ N")
    return tikz(s)


FIGURES["ex9_cor2"] = forces9()

# ---------------------------------------------------------------------- ex10 : le pèse-personne sur la Lune
M10 = 80
AFF10 = M10 * G_L / G_T


def pese(x, y, affiche):
    s = f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=3pt] ({x - 0.7:.2f},{y:.2f}) rectangle ({x + 0.7:.2f},{y + 0.22:.2f});\n"
    s += f"\\filldraw[fill=otInk!10,draw=otInk!75,line width=0.6pt] ({x - 0.45:.2f},{y - 0.55:.2f}) rectangle ({x + 0.45:.2f},{y - 0.1:.2f});\n"
    s += f"\\node[legP] at ({x:.2f},{y - 0.325:.2f}) {{{affiche}}};\n"
    return s


def pese10():
    s = ""
    for j, (lieu, aff, col) in enumerate((("sur la Terre", "$80$ kg", "green!40!black!30"), ("sur la Lune", "?", "otInk!25"))):
        x0 = 3.6 * j
        s += sol(x0 - 1.2, x0 + 1.2, -0.7, col)
        s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=3pt] ({x0 - 0.7:.2f},-0.7) rectangle ({x0 + 0.7:.2f},-0.5);\n"
        s += astronaute(x0, -0.5, 1.8)
        s += f"\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.6pt] ({x0 + 0.85:.2f},-0.2) rectangle ({x0 + 1.75:.2f},0.25);\n"
        s += f"\\node[legP] at ({x0 + 1.3:.2f},0.025) {{{aff}}};\n"
        s += f"\\node[leg,anchor=north] at ({x0:.2f},-1.05) {{{lieu}}};\n"
    s += "\\node[legG,anchor=north] at (1.8,-1.6) {astronaute de $80$ kg sur un pèse-personne\\\\réglé sur la Terre};\n"
    return tikz(s)


FIGURES["en10_pese"] = pese10()
FIGURES["ex10_cor"] = tikz(tableau_fig([["étape", "calcul"], ["poids sur la Lune", "$80 \\times 1{,}6 = 128$ N"],
                                        ["affichage", "$128 \\div 9{,}8 \\approx 13$ kg"], ["vraie masse", "$80$ kg (inchangée)"]], [3.0, 3.8]))


def balance10():
    s = "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (-0.4,0) -- (0.4,0) -- (0.1,0.2) -- (0.1,1.6) -- (-0.1,1.6) -- (-0.1,0.2) -- cycle;\n"
    s += "\\draw[otInk!80,line width=1.6pt] (-1.8,1.6) -- (1.8,1.6);\n\\fill[otInk!80] (0,1.6) circle (0.08);\n"
    for xx, txt in ((-1.6, "astronaute\\\\$80$ kg"), (1.6, "masses\\\\marquées\\\\$80$ kg")):
        s += f"\\draw[otInk!70,line width=0.6pt] ({xx:.2f},1.6) -- ({xx - 0.45:.2f},0.9);\n\\draw[otInk!70,line width=0.6pt] ({xx:.2f},1.6) -- ({xx + 0.45:.2f},0.9);\n"
        s += f"\\draw[otInk!80,line width=1.2pt] ({xx - 0.55:.2f},0.9) -- ({xx + 0.55:.2f},0.9);\n"
        s += f"\\node[leg,anchor=north] at ({xx:.2f},0.75) {{{txt}}};\n"
    s += "\\node[legV,anchor=north] at (0,-0.65) {balance à plateaux : équilibre\\\\sur la Terre comme sur la Lune};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = balance10()
