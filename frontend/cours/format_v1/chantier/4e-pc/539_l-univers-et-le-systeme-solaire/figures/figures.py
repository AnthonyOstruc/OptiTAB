# -*- coding: utf-8 -*-
"""Figures de la notion « L'Univers et le système solaire » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : données arrondies usuelles (lumière 300 000 km/s, 1 UA = 150 millions de km, 1 al = 9,46 × 10^12 km,
distances des planètes en UA, diamètres en km) ; les figures « à l'échelle » sont calculées à partir de ces données
(tailles des planètes, distances au Soleil, Terre-Lune) et l'indiquent ; les autres portent « non à l'échelle ».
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



# ###################################################################### PROPRE AU CHAPITRE (Univers)
# Données (valeurs arrondies usuelles)
C_KM_S = 300000                       # vitesse de la lumière (km/s)
UA_KM = 150e6                         # unité astronomique (km)
AL_KM = C_KM_S * 3600 * 24 * 365      # année-lumière (km), année de 365 jours
PLANETES = [  # nom, distance au Soleil (UA), diamètre (km), type, couleur
    ("Mercure", 0.39, 4880, "rocheuse", "gray!60"),
    ("Vénus", 0.72, 12100, "rocheuse", "yellow!60!orange!45"),
    ("Terre", 1.0, 12700, "rocheuse", "blue!55!cyan"),
    ("Mars", 1.52, 6800, "rocheuse", "red!65!orange"),
    ("Jupiter", 5.2, 143000, "gazeuse", "orange!45!brown!55"),
    ("Saturne", 9.5, 120500, "gazeuse", "yellow!45!brown!35"),
    ("Uranus", 19.2, 51100, "gazeuse", "cyan!45"),
    ("Neptune", 30.1, 49500, "gazeuse", "blue!60"),
]
D_SOLEIL, D_TERRE, D_LUNE, TERRE_LUNE = 1392000, 12700, 3500, 384000


def astre(x, y, r, col):
    return f"\\shade[ball color={col}] ({x:.3f},{y:.3f}) circle ({max(r, 0.025):.3f});\n"


def saturne(x, y, r, anneau=2.2):
    s = f"\\draw[yellow!45!brown!60,line width=1.4pt] ({x:.3f},{y:.3f}) ellipse ({r * anneau / 2 + 0.3 * r:.3f} and {0.28 * r:.3f});\n"
    s += astre(x, y, r, "yellow!45!brown!35")
    s += (f"\\draw[yellow!45!brown!60,line width=1.4pt] ({x - r * anneau / 2 - 0.3 * r:.3f},{y:.3f}) arc[start angle=180,end angle=360,"
          f"x radius={r * anneau / 2 + 0.3 * r:.3f},y radius={0.28 * r:.3f}];\n")
    return s


def soleil_bord(x_bord, y, R, hmax):
    """Bord du Soleil (cercle de rayon R) dont le point le plus à droite est en x_bord ; coupé à ±hmax."""
    cx = x_bord - R
    return (f"\\begin{{scope}}\n\\clip ({x_bord - 0.9:.3f},{y - hmax:.3f}) rectangle ({x_bord + 0.05:.3f},{y + hmax:.3f});\n"
            f"\\filldraw[fill=yellow!75!orange,draw=orange!80!black,line width=0.6pt] ({cx:.3f},{y:.3f}) circle ({R:.3f});\n\\end{{scope}}\n")


def etoile(x, y, r=0.12, col="yellow!80!orange"):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"({x + rr * math.cos(a):.3f},{y + rr * math.sin(a):.3f})")
    return f"\\filldraw[fill={col},draw=orange!70!black,line width=0.4pt] " + " -- ".join(pts) + " -- cycle;\n"


def galaxie(x, y, R=1.6, graine=3, soleil_=False, bras=2):
    rnd = random.Random(graine)
    s = f"\\fill[otNavy!10] ({x:.2f},{y:.2f}) circle ({R * 1.02:.2f});\n"
    for b in range(bras):
        for k in range(70):
            t = k / 69
            ang = b * math.pi + t * 3.4 * math.pi / 2 * 1.3
            rr = 0.12 * R + t * 0.88 * R
            px = x + rr * math.cos(ang) + rnd.uniform(-0.05, 0.05) * R
            py = y + rr * math.sin(ang) + rnd.uniform(-0.05, 0.05) * R
            s += f"\\fill[otNavy!{rnd.randint(35, 70)}] ({px:.3f},{py:.3f}) circle ({rnd.uniform(0.012, 0.03) * R / 1.6:.3f});\n"
    for k in range(60):
        rr = abs(rnd.gauss(0, 0.45 * R))
        a = rnd.uniform(0, 2 * math.pi)
        if rr < R:
            s += f"\\fill[otNavy!30] ({x + rr * math.cos(a):.3f},{y + rr * math.sin(a):.3f}) circle ({0.012 * R / 1.6:.3f});\n"
    s += f"\\shade[inner color=yellow!70,outer color=otNavy!10] ({x:.2f},{y:.2f}) ellipse ({0.25 * R:.2f} and {0.2 * R:.2f});\n"
    return s


def axe(x0, y0, longueur, vmax, pas, unite, graduations_txt=True, fin=None, zero=True):
    """Axe horizontal gradué de 0 à vmax ; renvoie (code, fonction position)."""
    k = longueur / vmax
    s = f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] ({x0:.2f},{y0:.2f}) -- ({x0 + longueur + 0.35:.2f},{y0:.2f});\n"
    v = 0
    while v <= vmax + 1e-9:
        xx = x0 + v * k
        s += f"\\draw[otInk!70,line width=0.6pt] ({xx:.3f},{y0 - 0.08:.2f}) -- ({xx:.3f},{y0 + 0.08:.2f});\n"
        if graduations_txt and (zero or v > 0):
            s += f"\\node[legP,anchor=north] at ({xx:.3f},{y0 - 0.1:.2f}) {{${fmt(v)}$}};\n"
        v += pas
    if fin:
        s += f"\\node[legP,anchor=west] at ({x0 + longueur + 0.4:.2f},{y0:.2f}) {{{fin}}};\n"
    return s, (lambda d: x0 + d * k)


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


def barres_h(donnees, k, unite, x_noms=-0.1, h=0.4, pas=0.6, col="otNavy!45", fmt_val=None):
    s = ""
    for j, (nom, v) in enumerate(donnees):
        y = -pas * j
        c = col[j] if isinstance(col, list) else col
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({max(v * k, 0.03):.3f},{y + h:.2f});\n"
        s += f"\\node[leg,anchor=east] at ({x_noms:.2f},{y + h / 2:.2f}) {{{nom}}};\n"
        s += f"\\node[legP,anchor=west] at ({max(v * k, 0.03) + 0.1:.3f},{y + h / 2:.2f}) {{{fmt_val(v) if fmt_val else fmt(v)} {unite}}};\n"
    return s


# ###################################################################### COURS
XS_SYS = [0.95, 1.6, 2.25, 2.9, 3.95, 5.1, 6.2, 7.2]
R_SYS = [0.07, 0.12, 0.125, 0.09, 0.34, 0.29, 0.19, 0.185]


def systeme(noms=True, numeros=False, types=False):
    s = soleil_bord(0.35, 0.0, 2.2, 1.1)
    for k, ((nom, d, diam, typ, col), x, r) in enumerate(zip(PLANETES, XS_SYS, R_SYS)):
        s += saturne(x, 0, r) if nom == "Saturne" else astre(x, 0, r, col)
        y_lab = -0.55 if k % 2 == 0 else 0.55
        anc = "north" if k % 2 == 0 else "south"
        if noms:
            st = "leg" if not types else ("legO" if typ == "rocheuse" else "legB")
            s += f"\\node[{st},anchor={anc}] at ({x:.2f},{y_lab:.2f}) {{{nom}}};\n"
        elif numeros:
            s += f"\\node[legN,anchor={anc}] at ({x:.2f},{y_lab:.2f}) {{${k + 1}$}};\n"
    s += "\\node[leg,anchor=north] at (-0.6,-1.2) {Soleil};\n"
    s += "\\node[legG,anchor=north] at (3.8,-1.25) {tailles et distances non respectées};\n"
    return tikz(s)


FIGURES["c_systeme"] = systeme()

ECH_T = 150000                         # km par cm pour les tailles


def tailles():
    s = soleil_bord(0.0, 0.0, D_SOLEIL / ECH_T / 2, 1.25)
    x = 0.0
    r_prec = 0.0
    xs = []
    for k, (nom, d, diam, typ, col) in enumerate(PLANETES):
        r = diam / ECH_T / 2
        lr = r * 2.2 / 2 + 0.3 * r if nom == "Saturne" else r
        x = x + max(r_prec + lr + 0.2, 0.85) if k else 0.5
        xs.append(x)
        s += saturne(x, 0, r) if nom == "Saturne" else astre(x, 0, r, col)
        y_lab = -1.0 if k % 2 == 0 else -1.45
        s += f"\\node[legP,anchor=north] at ({x:.2f},{y_lab:.2f}) {{{nom}}};\n"
        r_prec = lr
    s += "\\node[leg,anchor=north] at (-0.7,-1.35) {Soleil};\n"
    s += f"\\node[legG,anchor=north] at (4.0,-2.0) {{tailles à l’échelle : $1$ cm pour ${fmt(ECH_T).replace('150000', '150~000')}$ km}};\n"
    TAILLES_X.extend(xs)
    return tikz(s)


TAILLES_X = []
FIGURES["c_tailles"] = tailles()


def distances(valeurs=True, noms=True, km=False):
    s = ""
    sA, posA = axe(0.0, 2.6, 6.5, 2.0, 0.5, "UA", fin="UA")
    sB, posB = axe(0.0, 0.0, 7.0, 30.0, 10.0, "UA", fin="UA")
    s += sA + sB
    s += "\\node[legG,anchor=south west] at (0.0,3.65) {les quatre planètes les plus proches du Soleil};\n"
    s += "\\node[legG,anchor=south west] at (0.0,1.05) {tout le système solaire};\n"
    for k, (nom, d, diam, typ, col) in enumerate(PLANETES):
        if k < 4:
            x, y0 = posA(d), 2.6
        else:
            x, y0 = posB(d), 0.0
        s += astre(x, y0, 0.09, col)
        if k >= 4 or True:
            txt = nom if noms else ""
            if valeurs:
                txt += f"\\\\${fmt(d)}$" if noms else f"${fmt(d)}$"
            anc, dx = {0: ("south east", 0.12), 4: ("south east", 0.12), 5: ("south west", -0.12)}.get(k, ("south", 0.0))
            s += f"\\node[legP,anchor={anc}] at ({x + dx:.2f},{y0 + 0.14:.2f}) {{{txt}}};\n"
    x1 = posB(1.52)
    s += f"\\draw[otOrange!85!black,line width=0.8pt] ({posB(0.3):.2f},-0.62) -- ({posB(0.3):.2f},-0.72) -- ({x1:.2f},-0.72) -- ({x1:.2f},-0.62);\n"
    s += f"\\node[legO,anchor=north] at ({posB(0.9):.2f},-0.76) {{planètes rocheuses}};\n"
    return tikz(s)


FIGURES["c_distances"] = distances()
T_TERRE = UA_KM / C_KM_S
T_LUNE = TERRE_LUNE / C_KM_S


def lumiere_cours():
    s = astre(0.0, 0.0, 0.75, "yellow!80!orange")
    s += astre(6.3, 0.0, 0.22, "blue!55!cyan") + astre(6.3, 1.6, 0.07, "otInk!30")
    s += "\\draw[yellow!75!orange,line width=1.4pt,-{Stealth[length=2.6mm]}] (0.85,0.0) -- (6.0,0.0);\n"
    s += "\\draw[otInk!55,line width=1.1pt,-{Stealth[length=2.3mm]}] (6.3,1.45) -- (6.3,0.32);\n"
    s += "\\node[leg,anchor=south] at (3.4,0.12) {$150$ millions de km :\\\\$8$ min $20$ s};\n"
    s += "\\node[leg,anchor=west] at (6.45,0.9) {$384~000$ km :\\\\$1{,}3$ s};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.85) {Soleil};\n\\node[leg,anchor=north] at (6.3,-0.3) {Terre};\n"
    s += "\\node[leg,anchor=south] at (6.3,1.72) {Lune};\n"
    s += "\\node[legN,anchor=north] at (3.5,-1.4) {la lumière parcourt $300~000$ km en $1$ seconde};\n"
    return tikz(s)


FIGURES["c_lumiere"] = lumiere_cours()


def galaxie_cours():
    s = galaxie(0.0, 0.0, 1.9, 3)
    xs, ys = 26000 / 50000 * 1.9 * math.cos(math.radians(200)), 26000 / 50000 * 1.9 * math.sin(math.radians(200))
    s += f"\\fill[red!80!black] ({xs:.3f},{ys:.3f}) circle (0.06);\n"
    s += f"\\draw[rappel] ({xs - 0.05:.3f},{ys - 0.05:.3f}) -- (-2.3,-1.6);\n\\node[legR,anchor=north east] at (-2.3,-1.6) {{le Soleil}};\n"
    s += "\\draw[otNavy,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (-1.94,-2.25) -- (1.94,-2.25);\n"
    s += "\\node[legN,anchor=north] at (0.0,-2.32) {environ $100~000$ années-lumière};\n"
    s += "\\node[leg,anchor=west] at (2.15,0.6) {la Voie lactée\\\\vue de dessus\\\\(dessin) : plus de\\\\$100$ milliards\\\\d’étoiles};\n"
    return tikz(s)


FIGURES["c_galaxie"] = galaxie_cours()


def emboite():
    s = ""
    boites = [("Univers : des milliards de galaxies", 0.0, 8.6, 4.6, "otNavy!5"),
              ("Voie lactée : $100~000$ années-lumière", 0.3, 8.0, 3.7, "otNavy!10"),
              ("système solaire : $9$ milliards de km", 0.6, 7.4, 2.8, "yellow!12"),
              ("Terre : $12~700$ km", 0.9, 4.6, 1.9, "cyan!10")]
    for txt, m, w, h, col in boites:
        s += f"\\filldraw[fill={col},draw=otNavy!60,line width=0.7pt,rounded corners=4pt] ({m:.2f},{m:.2f}) rectangle ({m + w:.2f},{m + h:.2f});\n"
        s += f"\\node[legN,anchor=north west] at ({m + 0.1:.2f},{m + h - 0.06:.2f}) {{{txt}}};\n"
    s += astre(2.0, 1.45, 0.25, "blue!55!cyan")
    s += "\\node[legG,anchor=north] at (4.3,-0.1) {chaque ensemble contient le suivant\\\\(dessin non à l’échelle)};\n"
    return tikz(s)


FIGURES["c_emboite"] = emboite()
ORDRES = [(-10, "atome"), (-5, "cellule"), (0, "élève"), (7, "Terre"), (9, "Soleil"), (11, "distance Terre-Soleil"),
          (13, "système solaire"), (16, "année-lumière"), (21, "Voie lactée"), (27, "Univers observable")]


def ordres(objets=ORDRES, k=0.25, noms=True):
    lo, hi = min(e for e, _ in objets), max(e for e, _ in objets)
    s = f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,{lo * k - 0.2:.2f}) -- (0,{hi * k + 0.35:.2f});\n"
    for e, nom in objets:
        y = e * k
        s += f"\\draw[otInk!70,line width=0.6pt] (-0.08,{y:.3f}) -- (0.08,{y:.3f});\n"
        s += f"\\node[legP,anchor=east] at (-0.14,{y:.3f}) {{$10^{{{e}}}$ m}};\n"
        if noms:
            s += f"\\fill[otOrange!85!black] (0,{y:.3f}) circle (0.05);\n\\node[leg,anchor=west] at (0.2,{y:.3f}) {{{nom}}};\n"
    s += f"\\node[legG,anchor=south] at (0,{hi * k + 0.4:.2f}) {{taille ou distance}};\n"
    return tikz(s)


FIGURES["c_ordres"] = ordres()
AND_AL, PROX_AL = 2.5e6, 4.2


def passe(cor=True):
    s = ""
    lignes = [("Soleil", "$8$ min $20$ s"), ("Proxima du Centaure", "$4{,}2$ ans"), ("galaxie d’Andromède", "$2{,}5$ millions d’années")]
    for j, (nom, t) in enumerate(lignes):
        y = -1.75 * j
        if j == 0:
            s += astre(0.0, y, 0.3, "yellow!80!orange")
        elif j == 1:
            s += etoile(0.0, y, 0.22, "red!40!yellow")
        else:
            s += galaxie(0.0, y, 0.38, 7)
        s += f"\\draw[yellow!70!orange,line width=1.2pt,-{{Stealth[length=2.3mm]}}] (0.55,{y:.2f}) -- (5.2,{y:.2f});\n"
        s += astre(5.5, y, 0.18, "blue!55!cyan")
        s += f"\\node[leg,anchor=north] at (2.85,{y - 0.1:.2f}) {{{nom}}};\n"
        if cor:
            s += f"\\node[legN,anchor=south] at (2.85,{y + 0.1:.2f}) {{lumière partie\\\\il y a {t}}};\n"
    s += "\\node[leg,anchor=west] at (5.8,0.0) {Terre};\n"
    return tikz(s)


FIGURES["c_passe"] = passe()


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : le système solaire
FIGURES["en1_systeme"] = systeme(noms=False, numeros=True)
FIGURES["ex1_cor"] = systeme()


def classes1(details=False):
    s = ""
    yb = -1.25 if details else -0.55
    for j, (titre, typ, st, col, det) in enumerate((("planètes rocheuses\\\\(telluriques)", "rocheuse", "legO", "otOrange!8", "proches du Soleil,\\\\petites"),
                                                    ("planètes gazeuses\\\\(géantes)", "gazeuse", "legB", "blue!6", "loin du Soleil,\\\\très grosses"))):
        x0 = 4.6 * j
        s += f"\\filldraw[fill={col},draw=otInk!50,line width=0.6pt,rounded corners=4pt] ({x0:.2f},{yb:.2f}) rectangle ({x0 + 4.4:.2f},2.6);\n"
        s += f"\\node[{st},anchor=north] at ({x0 + 2.2:.2f},2.5) {{{titre}}};\n"
        if details:
            s += f"\\node[{st},anchor=north] at ({x0 + 2.2:.2f},-0.38) {{{det}}};\n"
        n = 0
        for nom, d, diam, tp, c in PLANETES:
            if tp != typ:
                continue
            xx = x0 + 0.75 + 0.95 * n
            r = 0.13 if tp == "rocheuse" else 0.32
            s += saturne(xx, 0.95, 0.24) if nom == "Saturne" else astre(xx, 0.95, r, c)
            s += f"\\node[legP,anchor=north] at ({xx:.2f},{(0.55 if n % 2 == 0 else 0.15):.2f}) {{{nom}}};\n"
            n += 1
    return tikz(s)


FIGURES["ex1_cor2"] = classes1()


# ---------------------------------------------------------------------- ex2 : la Terre et la Lune
def terre_lune2():
    rT = 0.9
    rL = rT * D_LUNE / D_TERRE
    s = astre(0.0, 0.0, rT, "blue!55!cyan") + astre(2.4, 0.0, rL, "otInk!30")
    s += f"\\node[leg,anchor=north] at (0.0,{-rT - 0.08:.2f}) {{Terre :\\\\$12~700$ km\\\\de diamètre}};\n"
    s += f"\\node[leg,anchor=north] at (2.4,{-rT - 0.08:.2f}) {{Lune :\\\\$3~500$ km\\\\de diamètre}};\n"
    s += "\\node[legG,anchor=west] at (3.3,0.35) {tailles à l’échelle,\\\\distance non respectée};\n"
    s += "\\node[legN,anchor=west] at (3.3,-0.6) {distance Terre-Lune :\\\\$384~000$ km};\n"
    return tikz(s)


FIGURES["en2_terre_lune"] = terre_lune2()
N_TERRES = TERRE_LUNE / D_TERRE


def echelle2():
    L = 7.8
    k = L / TERRE_LUNE
    s = astre(0.0, 0.0, D_TERRE * k / 2, "blue!55!cyan") + astre(L, 0.0, D_LUNE * k / 2, "otInk!35")
    s += f"\\draw[otNavy,line width=0.8pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (0.0,-0.4) -- ({L:.2f},-0.4);\n"
    s += f"\\node[legN,anchor=north] at ({L / 2:.2f},-0.47) {{$384~000$ km, soit environ\\\\$30$ diamètres terrestres}};\n"
    s += "\\node[leg,anchor=south] at (0.0,0.25) {Terre};\n"
    s += f"\\node[leg,anchor=south] at ({L:.2f},0.25) {{Lune}};\n"
    s += f"\\node[legG,anchor=south] at ({L / 2:.2f},0.25) {{tailles et distance à la même échelle}};\n"
    return tikz(s)


FIGURES["ex2_cor"] = echelle2()


def lumiere_lune2():
    s = astre(0.0, 0.0, 0.5, "blue!55!cyan") + astre(6.0, 0.0, 0.14, "otInk!30")
    s += "\\draw[yellow!70!orange,line width=1.3pt,-{Stealth[length=2.4mm]}] (5.75,0.0) -- (0.62,0.0);\n"
    s += f"\\node[legN,anchor=south] at (3.2,0.12) {{$384~000 \\div 300~000 \\approx 1{{,}}3$ s}};\n"
    s += "\\node[leg,anchor=north] at (3.2,-0.12) {lumière renvoyée par la Lune};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.6) {Terre};\n\\node[leg,anchor=south] at (6.0,0.2) {Lune};\n"
    return tikz(s)


FIGURES["ex2_cor2"] = lumiere_lune2()

# ---------------------------------------------------------------------- ex3 : puissances de dix
OBJ3 = [("atome", "$0{,}000\\,000\\,000\\,1$ m", "$10^{-10}$ m", -10),
        ("grain de sable", "$0{,}001$ m", "$10^{-3}$ m", -3),
        ("diamètre\\\\de la Terre", "$12\\,700\\,000$ m", "$1{,}27 \\times 10^{7}$ m", 7),
        ("distance\\\\Terre-Soleil", "$150\\,000\\,000\\,000$ m", "$1{,}5 \\times 10^{11}$ m", 11)]
FIGURES["en3_tailles"] = tikz(tableau_fig([["objet", "taille ou distance"]] + [[o, d] for o, d, p, e in OBJ3], [3.4, 4.4]))
FIGURES["ex3_cor"] = tikz(tableau_fig([["objet", "puissance de dix"]] + [[o, p] for o, d, p, e in OBJ3], [3.4, 3.6]))
FIGURES["ex3_cor2"] = ordres([(e, o) for o, d, p, e in OBJ3], k=0.3)

# ---------------------------------------------------------------------- ex4 : la lumière du Soleil
D4 = [("Terre", 150e6, "blue!55!cyan"), ("Mars", 228e6, "red!65!orange"), ("Neptune", 4.5e9, "blue!60")]
T4 = [d / C_KM_S for _, d, _ in D4]


def soleil4():
    s = astre(0.0, 0.0, 0.6, "yellow!80!orange")
    txt_d = ["$150$ millions de km", "$228$ millions de km", "$4{,}5$ milliards de km"]
    for j, ((nom, d, col), td) in enumerate(zip(D4, txt_d)):
        y = 1.0 - 1.0 * j
        s += f"\\draw[yellow!70!orange,line width=1.1pt,-{{Stealth[length=2.2mm]}}] (0.65,{0.3 * (1 - j):.2f}) -- (3.55,{y:.2f});\n"
        s += astre(3.8, y, 0.16, col)
        s += f"\\node[leg,anchor=west] at (4.05,{y:.2f}) {{{nom}\\\\{td}}};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.7) {Soleil};\n"
    return tikz(s)


FIGURES["en4_soleil"] = soleil4()
FIGURES["ex4_cor"] = tikz(tableau_fig([["planète", "durée du trajet de la lumière"],
                                       ["Terre", "$150~000~000 \\div 300~000 = 500$ s"],
                                       ["Mars", "$228~000~000 \\div 300~000 = 760$ s"],
                                       ["Neptune", "$4~500~000~000 \\div 300~000 = 15~000$ s"]], [1.8, 6.6]))
LAB4 = {"Terre": "$8$ min $20$ s", "Mars": "$12$ min $40$ s", "Neptune": "$4$ h $10$ min"}
FIGURES["ex4_cor2"] = tikz(barres_h([("Terre", T4[0] / 60), ("Mars", T4[1] / 60), ("Neptune", T4[2] / 60)], 0.016, "",
                                    col=["blue!55!cyan", "red!65!orange", "blue!60"],
                                    fmt_val=lambda v: LAB4["Terre"] if v < 10 else (LAB4["Mars"] if v < 100 else LAB4["Neptune"])),
                           "\\node[legG,anchor=north] at (2.0,-1.35) {durée du trajet de la lumière depuis le Soleil};\n")

D5 = [("Mars", 228e6), ("Jupiter", 780e6), ("Neptune", 4500e6)]
UA5 = [d / UA_KM for _, d in D5]


def ua5(cor=False):
    s, pos = axe(0.0, 0.0, 7.0, 30.0, 5.0 if cor else 30.0, "UA", graduations_txt=cor, fin="UA" if cor else None, zero=False)
    s += astre(0.0, 0.0, 0.13, "yellow!80!orange")
    for j, ((nom, d), v) in enumerate(zip(D5, UA5)):
        x = pos(v)
        col = PLANETES[[p[0] for p in PLANETES].index(nom)][4]
        s += astre(x, 0.0, 0.1, col)
        txt = f"{nom}\\\\${fmt(round(v, 2))}$ UA" if cor else f"{nom}\\\\${fmt(d / 1e6).replace('4500', '4~500')}$ millions\\\\de km"
        anc, dx = {0: ("south east", 0.12), 1: ("south west", -0.12)}.get(j, ("south", 0.0))
        s += f"\\node[legP,anchor={anc}] at ({x + dx:.2f},0.3) {{{txt}}};\n"
    s += "\\node[leg,anchor=north] at (-0.2,-0.45) {Soleil};\n" if cor else "\\node[leg,anchor=north] at (0.0,-0.3) {Soleil};\n"
    s += "\\node[legG,anchor=north] at (4.0,-0.95) {distances au Soleil, à l’échelle};\n"
    return tikz(s)


FIGURES["en5_ua"] = ua5()
FIGURES["ex5_cor"] = ua5(cor=True)
FIGURES["ex5_cor2"] = tikz(tableau_fig([["planète", "en km", "en UA"],
                                        ["Mars", "$228$ millions", "$228 \\div 150 \\approx 1{,}52$"],
                                        ["Jupiter", "$780$ millions", "$780 \\div 150 = 5{,}2$"],
                                        ["Neptune", "$4~500$ millions", "$4~500 \\div 150 = 30$"]], [1.8, 2.8, 3.6]))

# ---------------------------------------------------------------------- ex6 : l'année-lumière
CH6 = [("$1$ s", "$300~000$ km", None), ("$1$ h $= 3~600$ s", "$1{,}08 \\times 10^{9}$ km", 3600),
       ("$1$ jour $= 24$ h", "$2{,}592 \\times 10^{10}$ km", 24), ("$1$ an $= 365$ jours", "$9{,}46 \\times 10^{12}$ km", 365)]


def chaine6(cor=False):
    s = ""
    for j, (duree, dist, f) in enumerate(CH6):
        y = -1.0 * j
        s += f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.6pt,rounded corners=3pt] (0,{y - 0.35:.2f}) rectangle (3.3,{y + 0.35:.2f});\n"
        s += f"\\node[leg] at (1.65,{y:.2f}) {{{duree}}};\n"
        s += f"\\draw[flN] (3.45,{y:.2f}) -- (4.15,{y:.2f});\n"
        s += f"\\node[{'legN' if (cor or j == 0) else 'leg'},anchor=west] at (4.3,{y:.2f}) {{{dist if (cor or j == 0) else '?'}}};\n"
        if f and cor:
            s += f"\\node[legP,anchor=west] at (7.7,{y + 0.5:.2f}) {{$\\times {f}$}};\n"
    s += "\\node[legG,anchor=south] at (1.65,0.45) {durée};\n\\node[legG,anchor=south west] at (4.3,0.45) {distance parcourue\\\\par la lumière};\n"
    return tikz(s)


FIGURES["en6_chaine"] = chaine6()
FIGURES["ex6_cor"] = chaine6(cor=True)
D_PROX_KM = PROX_AL * AL_KM


def proxima6():
    s = astre(0.0, 0.0, 0.3, "yellow!80!orange") + etoile(7.0, 0.0, 0.25, "red!40!yellow")
    s += "\\draw[otNavy,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (0.4,0.0) -- (6.65,0.0);\n"
    s += "\\node[legN,anchor=south] at (3.5,0.1) {$4{,}2$ années-lumière};\n"
    s += "\\node[legN,anchor=north] at (3.5,-0.1) {$4{,}2 \\times 9{,}46 \\times 10^{12} \\approx 4 \\times 10^{13}$ km};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.45) {Soleil};\n\\node[leg,anchor=north] at (7.0,-0.45) {Proxima\\\\du Centaure};\n"
    return tikz(s)


FIGURES["ex6_cor2"] = proxima6()


# ---------------------------------------------------------------------- ex7 : voir dans le passé
def ciel7():
    s = "\\filldraw[fill=otNavy!6,draw=otNavy!40,line width=0.6pt,rounded corners=4pt] (-0.4,-0.6) rectangle (8.1,2.6);\n"
    s += astre(1.0, 1.75, 0.35, "yellow!80!orange") + etoile(3.7, 1.95, 0.2, "red!40!yellow") + galaxie(6.5, 1.75, 0.55, 11)
    s += "\\node[leg,anchor=north] at (1.0,1.3) {Soleil :\\\\$150$ millions\\\\de km};\n"
    s += "\\node[leg,anchor=north] at (3.7,1.6) {Proxima :\\\\$4{,}2$ al};\n"
    s += "\\node[leg,anchor=north] at (6.5,1.1) {Andromède :\\\\$2{,}5$ millions al};\n"
    return tikz(s)


FIGURES["en7_ciel"] = ciel7()
FIGURES["ex7_cor"] = passe()


def eteinte7():
    s = etoile(0.0, 0.0, 0.26, "otInk!15")
    s += "\\draw[red!75!black,line width=1.2pt] (-0.3,-0.3) -- (0.3,0.3);\n\\draw[red!75!black,line width=1.2pt] (-0.3,0.3) -- (0.3,-0.3);\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.4) {étoile qui\\\\vient de\\\\disparaître};\n"
    for xx in (1.4, 2.5, 3.6):
        s += f"\\draw[yellow!70!orange,line width=1.4pt,-{{Stealth[length=2.3mm]}}] ({xx:.2f},0.0) -- ({xx + 0.75:.2f},0.0);\n"
    s += "\\node[leg,anchor=north] at (2.9,-0.2) {sa lumière\\\\voyage encore};\n"
    s += astre(5.4, 0.0, 0.25, "blue!55!cyan") + "\\node[leg,anchor=north] at (5.4,-0.35) {Terre : on\\\\la voit\\\\toujours};\n"
    return tikz(s)


FIGURES["ex7_cor2"] = eteinte7()

# ---------------------------------------------------------------------- ex8 : une maquette
ECH8 = 100000                                  # km par cm
M8 = {"Soleil": D_SOLEIL / ECH8, "Terre": D_TERRE / ECH8, "Terre-Soleil": UA_KM / ECH8, "Neptune": 4.5e9 / ECH8}


def maquette8():
    s = astre(0.0, 0.0, 1.0, "yellow!80!orange")
    s += "\\node[leg,anchor=north] at (0.0,-1.1) {ballon « Soleil »\\\\de $14$ cm de diamètre};\n"
    s += "\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.6pt,rounded corners=3pt] (1.4,-0.6) rectangle (6.4,0.6);\n"
    s += "\\node[leg] at (3.9,0.0) {échelle de la maquette :\\\\$1$ cm pour $100~000$ km};\n"
    return tikz(s)


FIGURES["en8_maquette"] = maquette8()
FIGURES["ex8_cor"] = tikz(tableau_fig([["objet", "réel", "maquette"],
                                       ["diamètre\\\\du Soleil", "$1~392~000$ km", "$13{,}92$ cm"],
                                       ["diamètre\\\\de la Terre", "$12~700$ km", "$0{,}127$ cm"],
                                       ["Terre-Soleil", "$150$ millions\\\\de km", "$1~500$ cm\\\\$= 15$ m"],
                                       ["jusqu’à\\\\Neptune", "$4{,}5$ milliards\\\\de km", "$45~000$ cm\\\\$= 450$ m"]], [2.4, 2.9, 2.6]))


def vide8():
    s = astre(0.0, 0.0, 0.35, "yellow!80!orange")
    s += astre(6.6, 0.0, 0.03, "blue!55!cyan")
    s += "\\draw[otNavy,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (0.45,-0.55) -- (6.6,-0.55);\n"
    s += "\\node[legN,anchor=north] at (3.5,-0.62) {$15$ m sur la maquette};\n"
    s += "\\draw[rappel] (6.6,0.06) -- (6.6,0.5);\n\\node[leg,anchor=south] at (6.6,0.52) {Terre : grain\\\\de $1{,}3$ mm};\n"
    s += "\\node[leg,anchor=south] at (0.0,0.45) {Soleil : $14$ cm};\n"
    s += "\\node[legG,anchor=north] at (3.5,-1.1) {dessin non à l’échelle : entre les deux, du vide};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = vide8()

# ---------------------------------------------------------------------- ex9 : la sonde Voyager 1
D9_KM = 25e9
UA9 = D9_KM / UA_KM
T9_H = D9_KM / C_KM_S / 3600


def sonde(x, y, k=1.0):
    s = f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{y:.2f}) -- ({x + 0.9 * k:.2f},{y + 0.35 * k:.2f});\n"
    s += (f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt] ({x - 0.45 * k:.2f},{y + 0.15 * k:.2f}) .. controls ({x - 0.3 * k:.2f},{y - 0.35 * k:.2f}) "
          f"and ({x + 0.3 * k:.2f},{y - 0.35 * k:.2f}) .. ({x + 0.45 * k:.2f},{y + 0.15 * k:.2f}) -- cycle;\n")
    s += f"\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.6pt] ({x - 0.2 * k:.2f},{y - 0.45 * k:.2f}) rectangle ({x + 0.2 * k:.2f},{y - 0.2 * k:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{y - 0.45 * k:.2f}) -- ({x - 0.5 * k:.2f},{y - 0.9 * k:.2f});\n"
    return s


def voyager9():
    s = sonde(0.0, 0.3)
    s += "\\node[leg,anchor=west] at (1.2,0.5) {sonde Voyager 1, lancée en 1977 ;\\\\en 2025, à environ $25$ milliards\\\\de km de la Terre};\n"
    return tikz(s)


FIGURES["en9_voyager"] = voyager9()


def ua9():
    s, pos = axe(0.0, 0.0, 7.5, 175.0, 25.0, "UA", fin="UA", zero=False)
    s += astre(0.0, 0.0, 0.13, "yellow!80!orange")
    s += "\\node[legP,anchor=north] at (0.0,-0.15) {Soleil};\n"
    xN, xV = pos(30.1), pos(UA9)
    s += astre(xN, 0.0, 0.08, "blue!60")
    s += f"\\node[legP,anchor=south] at ({xN:.2f},0.16) {{Neptune\\\\$30$ UA}};\n"
    s += sonde(xV, 0.75, 0.45)
    s += f"\\node[legN,anchor=south] at ({xV - 0.15:.2f},1.15) {{Voyager 1 : $\\approx {fmt(round(UA9))}$ UA}};\n"
    s += f"\\draw[rappel] ({xV:.2f},0.33) -- ({xV:.2f},0.1);\n"
    return tikz(s)


FIGURES["ex9_cor"] = ua9()


def signal9():
    s = astre(0.0, 0.0, 0.3, "blue!55!cyan") + sonde(6.6, 0.15, 0.7)
    s += "\\draw[otNavy,line width=1.1pt,dashed,-{Stealth[length=2.3mm]}] (0.4,0.0) -- (5.9,0.0);\n"
    s += f"\\node[legN,anchor=south] at (3.1,0.1) {{signal radio : environ ${fmt(round(T9_H))}$ h}};\n"
    s += "\\node[leg,anchor=north] at (3.1,-0.12) {$25 \\times 10^{9} \\div 300~000 \\approx 83~000$ s};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.4) {Terre};\n"
    return tikz(s)


FIGURES["ex9_cor2"] = signal9()

# ---------------------------------------------------------------------- ex10 : les planètes en tableau
FIGURES["en10_tableau"] = tikz(tableau_fig([["planète", "distance au\\\\Soleil (UA)", "diamètre (km)"]] +
                                           [[n, f"${fmt(d)}$", f"${diam:,}$".replace(",", "~")] for n, d, diam, t, c in PLANETES],
                                           [2.0, 2.5, 2.6], h_ligne=0.38))
FIGURES["ex10_cor"] = tikz(barres_h([(n, diam) for n, d, diam, tp, c in PLANETES], 0.035 / 1000, "km",
                                    col=[c for *_, c in PLANETES], pas=0.5, h=0.36,
                                    fmt_val=lambda v: f"${int(v):,}$".replace(",", "~")))
FIGURES["ex10_cor2"] = classes1(details=True)
