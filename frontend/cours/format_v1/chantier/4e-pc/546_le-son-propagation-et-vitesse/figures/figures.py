# -*- coding: utf-8 -*-
"""Figures de la notion « Le son : propagation et vitesse » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : un son naît d'une vibration et a besoin d'un milieu matériel (aucun son dans le vide, la lumière oui) ;
vitesses retenues : air 340 m/s, eau 1 500 m/s, acier 5 000 m/s ; d = v × t avec un aller-retour pour l'écho et le sonar ;
domaine audible 20 Hz – 20 000 Hz ; danger auditif à partir de 85 dB. Les énoncés ne portent pas la réponse.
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

# ###################################################################### PROPRE AU CHAPITRE (le son, 4e)
V_AIR, V_EAU, V_ACIER = 340, 1500, 5000


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def fmt(m):
    return str(int(round(m))) if abs(m - round(m)) < 1e-9 else fr(m, 1 if abs(m * 10 - round(m * 10)) < 1e-9 else 2)


def tableau_fig(lignes, largeurs, x0=0.0, y0=0.0, entete=True, h_ligne=0.42):
    s = ""
    y = y0
    for i, ligne_ in enumerate(lignes):
        n = max(c.count("\\\\") + 1 for c in ligne_)
        h = 0.22 + h_ligne * n
        x = x0
        for j, (c, w) in enumerate(zip(ligne_, largeurs)):
            fill = "otNavy!10" if (entete and i == 0) or j == 0 else "white"
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({x:.2f},{y - h:.2f}) rectangle ({x + w:.2f},{y:.2f});\n"
            s += f"\\node[{'legN' if (entete and i == 0) else 'leg'}] at ({x + w / 2:.2f},{y - h / 2:.2f}) {{{c}}};\n"
            x += w
        y -= h
    return s


def hauteur_tableau(lignes, h_ligne=0.42):
    return sum(0.22 + h_ligne * max(c.count("\\\\") + 1 for c in l) for l in lignes)


def carte(lignes, larg=5.6, h_l=0.62, titre=None, col="otNavy", x=0.0, y=0.0):
    n = len(lignes) + (1 if titre else 0)
    H = 0.35 + h_l * n
    s = f"\\filldraw[fill={col}!5,draw={col},line width=0.8pt,rounded corners=4pt] ({x - larg / 2:.2f},{y:.2f}) rectangle ({x + larg / 2:.2f},{y + H:.2f});\n"
    yy = y + H - 0.18 - h_l / 2
    if titre:
        s += f"\\node[legN] at ({x:.2f},{yy:.2f}) {{{titre}}};\n"
        yy -= h_l
    for txt, st in lignes:
        s += f"\\node[{st}] at ({x:.2f},{yy:.2f}) {{{txt}}};\n"
        yy -= h_l
    return s


def fleche(x1, y1, x2, y2, st="flN"):
    return f"\\draw[{st}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"


def cote_h(x1, x2, y, txt, st="leg", dessous=True):
    """Cote horizontale à double flèche, texte en dessous (ou au-dessus)."""
    s = f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({x1:.3f},{y:.3f}) -- ({x2:.3f},{y:.3f});\n"
    s += lab((x1 + x2) / 2, y - 0.12 if dessous else y + 0.12, txt, st, "north" if dessous else "south")
    return s


def ondes(x, y, sens=1, n=3, col="otNavy!70", r0=0.2, dr=0.16):
    s = ""
    for k in range(n):
        r = r0 + dr * k
        a0, a1 = (-40, 40) if sens > 0 else (140, 220)
        s += (f"\\draw[{col},line width=0.8pt,line cap=round] ({x + r * math.cos(math.radians(a0)):.3f},{y + r * math.sin(math.radians(a0)):.3f}) "
              f"arc[start angle={a0},end angle={a1},radius={r:.2f}];\n")
    return s


def haut_parleur(x, y):
    s = f"\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.7pt] ({x - 0.45:.2f},{y - 0.32:.2f}) rectangle ({x:.2f},{y + 0.32:.2f});\n"
    s += f"\\filldraw[fill=otInk!12,draw=otInk!80,line width=0.7pt] ({x:.2f},{y - 0.32:.2f}) -- ({x + 0.45:.2f},{y - 0.7:.2f}) -- ({x + 0.45:.2f},{y + 0.7:.2f}) -- ({x:.2f},{y + 0.32:.2f}) -- cycle;\n"
    return s


def air_couches(x0, x1, y0, y1, lam=0.9, graine=4, n=170, r=0.045):
    rnd = random.Random(graine)
    pts = []
    essais = 0
    while len(pts) < n and essais < 40000:
        essais += 1
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if rnd.random() > (1 + 0.85 * math.cos(2 * math.pi * (x - x0) / lam)) / 1.85:
            continue
        if all((x - a) ** 2 + (y - b) ** 2 > 0.115 ** 2 for a, b in pts):
            pts.append((x, y))
    return "".join(f"\\fill[otNavy!60] ({a:.3f},{b:.3f}) circle ({r});\n" for a, b in pts)


def reveil(x, y, sonne=True):
    s = ""
    for dx in (-0.22, 0.22):
        s += f"\\filldraw[fill=otOrange!55,draw=otInk!75,line width=0.6pt] ({x + dx - 0.15:.2f},{y + 0.3:.2f}) arc[start angle=180,end angle=0,radius=0.15] -- cycle;\n"
    s += f"\\draw[otInk!75,line width=0.9pt] ({x:.2f},{y + 0.36:.2f}) -- ({x:.2f},{y + 0.5:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] ({x:.2f},{y:.2f}) circle (0.33);\n"
    s += f"\\draw[otInk!85,line width=0.8pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 0.22:.2f}) ({x:.2f},{y:.2f}) -- ({x + 0.15:.2f},{y:.2f});\n"
    for dx in (-0.2, 0.2):
        s += f"\\draw[otInk!75,line width=0.9pt] ({x + dx * 0.9:.2f},{y - 0.27:.2f}) -- ({x + dx * 1.3:.2f},{y - 0.42:.2f});\n"
    return s


def cloche(x, y, air=True, pompe=True, sonne=True, entendu=True):
    """Réveil sous une cloche posée sur un plateau ; air (points) ou vide ; pompe reliée au plateau."""
    s = f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt] ({x - 1.3:.2f},{y - 0.15:.2f}) rectangle ({x + 1.3:.2f},{y:.2f});\n"
    s += (f"\\filldraw[fill=cyan!4,draw=otInk!65,line width=0.9pt] ({x - 1.0:.2f},{y:.2f}) -- ({x - 1.0:.2f},{y + 1.0:.2f}) "
          f"arc[start angle=180,end angle=0,radius=1.0] -- ({x + 1.0:.2f},{y:.2f});\n")
    if air:
        rnd = random.Random(7)
        pts = []
        while len(pts) < 26:
            a, b = rnd.uniform(x - 0.9, x + 0.9), rnd.uniform(y + 0.1, y + 1.85)
            if (b > y + 1.0 and (a - x) ** 2 + (b - y - 1.0) ** 2 > 0.85 ** 2) or (abs(a - x) < 0.6 and y + 0.05 < b < y + 1.15):
                continue
            if all((a - p) ** 2 + (b - q) ** 2 > 0.2 ** 2 for p, q in pts):
                pts.append((a, b))
        s += "".join(f"\\fill[otNavy!55] ({a:.3f},{b:.3f}) circle (0.045);\n" for a, b in pts)
    s += reveil(x, y + 0.55)
    if sonne:
        s += ondes(x + 0.42, y + 0.6, 1, 2, "otOrange!85!black", 0.12, 0.13)
    if entendu:
        s += ondes(x + 1.15, y + 0.8, 1, 3, "otOrange!85!black", 0.15, 0.16)
    if pompe:
        px = x + (2.4 if entendu else 1.9)
        s += f"\\draw[otInk!70,line width=1.6pt] ({x + 1.3:.2f},{y - 0.08:.2f}) -- ({px:.2f},{y - 0.08:.2f}) -- ({px:.2f},{y + 0.25:.2f});\n"
        s += f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({px - 0.3:.2f},{y + 0.25:.2f}) rectangle ({px + 0.3:.2f},{y + 0.9:.2f});\n"
        s += lab(px + 0.35, y + 0.6, "pompe", "legP", "west")
    return s


def nuage(x, y, w=1.0):
    s = ""
    for dx, dy, r in ((-0.6, 0, 0.42), (-0.1, 0.18, 0.55), (0.5, 0.05, 0.45), (0.05, -0.12, 0.42)):
        s += f"\\fill[otInk!22] ({x + dx * w:.2f},{y + dy * w:.2f}) circle ({r * w:.2f});\n"
    return s


def eclair(x, y, h=1.6):
    k = h / 1.6
    pts = [(0.12, 0), (-0.18, -0.75), (0.02, -0.75), (-0.2, -1.6), (0.32, -0.55), (0.1, -0.55), (0.34, 0)]
    return "\\filldraw[fill=yellow!85!orange,draw=otOrange!80!black,line width=0.6pt,line join=round] " + " -- ".join(
        f"({x + a * k:.3f},{y + b * k:.3f})" for a, b in pts) + " -- cycle;\n"


def sol(x0, x1, y=0.0):
    return f"\\draw[otInk!70,line width=0.9pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


def falaise(x0, y0=0.0, h=2.6):
    return (f"\\filldraw[fill=brown!22,draw=brown!60!black,line width=0.8pt,line join=round] ({x0:.2f},{y0:.2f}) -- ({x0 + 0.15:.2f},{y0 + h * 0.4:.2f}) -- "
            f"({x0 - 0.05:.2f},{y0 + h * 0.7:.2f}) -- ({x0 + 0.1:.2f},{y0 + h:.2f}) -- ({x0 + 1.4:.2f},{y0 + h:.2f}) -- ({x0 + 1.4:.2f},{y0:.2f}) -- cycle;\n")


def bateau(x, y):
    s = f"\\filldraw[fill=otNavy!35,draw=otInk!80,line width=0.7pt,line join=round] ({x - 1.0:.2f},{y + 0.25:.2f}) -- ({x + 1.0:.2f},{y + 0.25:.2f}) -- ({x + 0.7:.2f},{y - 0.2:.2f}) -- ({x - 0.75:.2f},{y - 0.2:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=white,draw=otInk!80,line width=0.7pt] ({x - 0.35:.2f},{y + 0.25:.2f}) rectangle ({x + 0.3:.2f},{y + 0.65:.2f});\n"
    return s


def corde(x0, x1, y, vibre=False):
    s = f"\\filldraw[fill=otInk!35,draw=otInk!75] ({x0 - 0.1:.2f},{y - 0.25:.2f}) rectangle ({x0:.2f},{y + 0.25:.2f});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!75] ({x1:.2f},{y - 0.25:.2f}) rectangle ({x1 + 0.1:.2f},{y + 0.25:.2f});\n"
    s += f"\\draw[otInk!85,line width=0.9pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"
    if vibre:
        xm = (x0 + x1) / 2
        for dy in (0.22, -0.22):
            s += f"\\draw[otOrange!85!black,line width=0.8pt,dashed] ({x0:.2f},{y:.2f}) .. controls ({xm - 0.3:.2f},{y + dy * 1.3:.2f}) and ({xm + 0.3:.2f},{y + dy * 1.3:.2f}) .. ({x1:.2f},{y:.2f});\n"
    return s


def tambour(x, y, vibre=False):
    s = f"\\filldraw[fill=red!35,draw=otInk!80,line width=0.7pt] ({x - 0.6:.2f},{y:.2f}) rectangle ({x + 0.6:.2f},{y + 0.6:.2f});\n"
    s += f"\\filldraw[fill=otInk!8,draw=otInk!80,line width=0.7pt] ({x:.2f},{y + 0.6:.2f}) ellipse (0.6 and 0.15);\n"
    s += f"\\draw[brown!70!black,line width=1.6pt,line cap=round] ({x + 0.2:.2f},{y + 0.75:.2f}) -- ({x + 0.9:.2f},{y + 1.35:.2f});\n"
    if vibre:
        for dx in (-0.25, 0.0, 0.25):
            s += f"\\draw[otOrange!85!black,line width=0.8pt,line cap=round] ({x + dx - 0.08:.2f},{y + 0.95:.2f}) -- ({x + dx + 0.08:.2f},{y + 1.05:.2f});\n"
    return s


def chaine_boites(noms, st="legN", w=2.1, gap=0.7, h=1.0):
    s = ""
    for k, n in enumerate(noms):
        x = k * (w + gap)
        s += f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=4pt] ({x:.2f},0) rectangle ({x + w:.2f},{h:.2f});\n"
        s += f"\\node[{st}] at ({x + w / 2:.2f},{h / 2:.2f}) {{{n}}};\n"
        if k < len(noms) - 1:
            s += fleche(x + w + 0.08, h / 2, x + w + gap - 0.08, h / 2, "flN")
    return s


# ###################################################################### COURS
def vibration_cours():
    s = corde(0.0, 3.0, 1.0, vibre=True)
    s += lab(1.5, 0.45, "corde de guitare\\\\pincée : elle vibre", "leg", "north")
    s += haut_parleur(5.4, 1.0)
    s += f"\\draw[otOrange!85!black,line width=0.8pt,dashed] (5.95,0.3) -- (5.95,1.7);\n"
    s += lab(5.6, 0.2, "membrane du\\\\haut-parleur : elle vibre", "leg", "north")
    return tikz(s)


FIGURES["c_vibration"] = vibration_cours()


def propagation_cours():
    s = haut_parleur(0.0, 1.0)
    s += air_couches(0.65, 5.0, 0.2, 1.8)
    s += personnage(5.7, 0.2, 1.7, "otOrange!75", -1)
    s += cote_h(0.65, 5.0, -0.15, "air : zones serrées et zones espacées qui se déplacent", "legG")
    s += fleche(1.6, 2.15, 4.0, 2.15, "flN") + lab(2.8, 2.25, "propagation du son", "legN", "south")
    return tikz(s)


FIGURES["c_propagation"] = propagation_cours()
FIGURES["c_cloche"] = tikz(cloche(0.0, 0.0, True, False, True, True), lab(0.3, -0.3, "avec de l’air :\\\\on entend la sonnerie", "legV", "north"),
                           cloche(4.0, 0.0, False, True, True, False), lab(4.3, -0.3, "presque vide :\\\\on n’entend plus rien", "legR", "north"))
VIT = [["milieu", "vitesse du son"], ["air", "environ $340$ m/s"], ["eau", "environ $1~500$ m/s"], ["acier", "environ $5~000$ m/s"],
       ["vide", "pas de son"]]
FIGURES["c_vitesses"] = tikz(tableau_fig(VIT, [2.2, 3.6]))
FIGURES["c_formule"] = tikz(carte([("\\fontsize{16}{19}\\selectfont $d = v \\times t$", "legN"), ("$d$ : distance en mètres (m)", "leg"),
                                   ("$v$ : vitesse en mètres par seconde (m/s)", "leg"), ("$t$ : durée en secondes (s)", "leg"),
                                   ("donc $v = d \\div t$ et $t = d \\div v$", "legV")], larg=6.6, h_l=0.66))


def orage(d_txt="$d$", t_txt=None, legende=True, x_obs=6.2):
    s = nuage(0.4, 2.9, 1.0) + eclair(0.25, 2.55, 2.5)
    s += sol(-0.6, x_obs + 0.6)
    s += personnage(x_obs, 0.0, 1.5, "otOrange!75", -1)
    s += cote_h(0.5, x_obs - 0.3, -0.35, d_txt, "leg")
    if t_txt:
        s += lab(1.5, 2.9, t_txt, "legB", "west")
    if legende:
        s += lab(1.4, 3.25, "lumière : l’éclair est vu presque aussitôt", "legO", "west")
        s += lab(1.4, 2.7, "son : le tonnerre arrive à $340$ m/s", "legB", "west")
    return tikz(s)


FIGURES["c_orage"] = orage()


def echo(d_txt="$d$", legende="le son parcourt l’aller et le retour : $2 \\times d$", st_leg="legV", allers=("aller", "retour")):
    s = sol(-0.6, 6.4) + personnage(0.0, 0.0, 1.5, "otOrange!75", 1) + falaise(4.9, 0.0, 2.6)
    s += fleche(0.45, 1.35, 4.85, 1.35, "flN") + lab(2.65, 1.45, allers[0], "legN", "south")
    s += fleche(4.85, 0.85, 0.45, 0.85, "flB") + lab(2.65, 0.75, allers[1], "legB", "north")
    s += cote_h(0.0, 4.9, -0.35, d_txt, "leg")
    if legende:
        s += lab(2.6, -0.95, legende, st_leg, "north")
    return tikz(s)


FIGURES["c_echo"] = echo()


def echelle_freq(marques=None, exemples=True):
    s = ""
    for x0, x1, col, nom in ((0.0, 1.4, "blue!12", "infrasons"), (1.4, 5.6, "green!14", "sons audibles"), (5.6, 7.0, "orange!18", "ultrasons")):
        s += f"\\filldraw[fill={col},draw=otInk!55,line width=0.6pt] ({x0:.2f},0) rectangle ({x1:.2f},0.5);\n"
        s += lab((x0 + x1) / 2, -0.75 if marques else -0.12, nom, "legN", "north")
    s += f"\\draw[otInk!75,line width=0.8pt,-{{Stealth[length=2.2mm]}}] (7.0,0.25) -- (7.6,0.25);\n"
    s += lab(7.65, 0.25, "$f$ (Hz)", "leg", "west")
    for x, t in ((1.4, "$20$ Hz"), (5.6, "$20~000$ Hz")):
        if marques:
            s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},0) -- ({x:.2f},-0.2);\n" + lab(x, -0.22, t, "leg", "north")
        else:
            s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},0.5) -- ({x:.2f},0.75);\n" + lab(x, 0.78, t, "leg", "south")
    if exemples:
        s += lab(0.7, -0.65, "éléphant", "legG", "north") + lab(3.5, -0.65, "voix, musique", "legG", "north")
        s += lab(6.3, -0.65, "chauve-souris,\\\\dauphin", "legG", "north")
    if marques:
        for x, nom in marques:
            s += f"\\fill[red!70!black] ({x:.2f},0.5) -- ({x - 0.1:.2f},0.72) -- ({x + 0.1:.2f},0.72) -- cycle;\n" + lab(x, 0.74, nom, "legR", "south")
    return tikz(s)


FIGURES["c_frequences"] = echelle_freq()

DB = [(0, "seuil d’audibilité"), (30, "chuchotement"), (60, "conversation"), (85, "début du danger"), (100, "baladeur au maximum"),
      (120, "seuil de douleur")]


def echelle_db(points, danger=True, kdb=0.042):
    """Échelle verticale des niveaux sonores (0 à 140 dB)."""
    s = (f"\\shade[bottom color=green!45,top color=red!55,middle color=yellow!45] (0,0) rectangle (0.5,{140 * kdb:.2f});\n"
         f"\\draw[otInk!70,line width=0.6pt] (0,0) rectangle (0.5,{140 * kdb:.2f});\n")
    for v, nom in points:
        y = v * kdb
        st = "legR" if (danger and v >= 85) else "leg"
        s += f"\\draw[otInk!80,line width=0.8pt] (0.5,{y:.2f}) -- (0.75,{y:.2f});\n"
        s += lab(0.8, y, f"${v}$ dB : {nom}", st, "west")
    if danger:
        s += f"\\draw[red!75!black,line width=1.1pt,dashed] (-0.3,{85 * kdb:.2f}) -- (0.5,{85 * kdb:.2f});\n"
    s += lab(0.25, 140 * kdb + 0.15, "niveau sonore", "legN", "south")
    return tikz(s)


FIGURES["c_decibels"] = echelle_db(DB)

# ###################################################################### EXERCICES
def sources(vibre=False):
    s = corde(0.0, 2.0, 0.6, vibre) + haut_parleur(3.9, 0.6) + tambour(6.6, 0.25, vibre)
    if vibre:
        s += f"\\draw[otOrange!85!black,line width=0.8pt,dashed] (4.45,-0.1) -- (4.45,1.3);\n"
    for x, n, nom in ((1.0, 1, "corde\\\\de guitare"), (4.05, 2, "haut-parleur"), (6.6, 3, "tambour")):
        s += lab(x, -0.3, f"{n}. {nom}", "leg", "north")
    if vibre:
        s += lab(3.6, -1.3, "chaque source sonore vibre", "legV", "north")
    return tikz(s)


FIGURES["en1_sources"] = sources()
FIGURES["ex1_cor"] = sources(True)
FIGURES["ex1_cor2"] = tikz(chaine_boites(["source :\\\\objet\\\\qui vibre", "milieu :\\\\l’air", "récepteur :\\\\l’oreille"], w=2.3, h=1.5))

FIGURES["en2_cloche"] = tikz(cloche(0.0, 0.0, True, True, True, True), lab(0.3, -0.3, "on commence à pomper l’air", "leg", "north"))
FIGURES["ex2_cor"] = tikz(cloche(0.0, 0.0, False, True, True, False),
                          lab(0.3, -0.3, "presque vide : le marteau bouge,\\\\mais on n’entend plus rien", "legR", "north"))
FIGURES["ex2_cor2"] = tikz(tableau_fig([["", "dans l’air", "dans le vide"], ["son", "se propage", "ne se propage\\\\pas"],
                                        ["lumière", "se propage", "se propage"]], [1.8, 2.6, 2.6]))

SONS3 = [("A", 10), ("B", 440), ("C", 15000), ("D", 40000)]


def x_freq(f):
    """Position sur l’échelle (non proportionnelle) : 20 Hz en 1,4 ; 20 000 Hz en 5,6."""
    if f < 20:
        return 1.4 * f / 20
    if f <= 20000:
        return 1.4 + 4.2 * (math.log10(f) - math.log10(20)) / 3
    return 5.6 + 1.4 * min(1.0, (math.log10(f) - math.log10(20000)) / 1.0)


FIGURES["en3_sons"] = tikz(tableau_fig([["son", "fréquence"]] + [[n, f"${fmt(f) if f < 1000 else '{:,}'.format(f).replace(',', '~')}$ Hz"] for n, f in SONS3],
                                       [1.6, 2.6]))
FIGURES["ex3_cor"] = echelle_freq([(x_freq(f), n) for n, f in SONS3], exemples=False)
FIGURES["ex3_cor2"] = tikz(tableau_fig([["son", "domaine"], ["A : $10$ Hz", "infrason"], ["B : $440$ Hz", "son audible"],
                                        ["C : $15~000$ Hz", "son audible (aigu)"], ["D : $40~000$ Hz", "ultrason"]], [2.8, 3.2]))

T4 = 4.5
FIGURES["en4_orage"] = orage("$d = ?$", "durée entre l’éclair et le tonnerre :\\\\$t = 4{,}5$ s", legende=False)
FIGURES["ex4_cor"] = tikz(carte([("$d = v \\times t$", "leg"), ("$d = 340 \\times 4{,}5$", "leg"), ("$d = 1~530$ m $\\approx 1{,}5$ km", "legV")],
                                titre="distance de l’orage", larg=5.0))
FIGURES["ex4_cor2"] = tikz(tableau_fig([["durée", "distance"], ["$3$ s", "environ $1$ km"], ["$4{,}5$ s", "environ $1{,}5$ km"],
                                        ["$6$ s", "environ $2$ km"]], [2.2, 3.0]),
                           lab(2.6, -hauteur_tableau([["a"], ["a"], ["a"], ["a"]]) - 0.2, "règle : $3$ s par kilomètre", "legV", "north"))

D5, D5_EAU = 170, 300


def concert(cor=False):
    s = sol(-0.8, 6.8) + haut_parleur(0.0, 1.0)
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70] (-0.55,0) rectangle (0.5,0.3);\n"
    s += personnage(6.0, 0.0, 1.5, "otOrange!75", -1)
    s += cote_h(0.5, 5.7, -0.35, f"${D5}$ m", "leg")
    s += ondes(0.65, 1.0, 1, 3, "otOrange!85!black")
    if cor:
        s += lab(3.1, 1.9, f"$t = {D5} \\div {V_AIR} = 0{{,}}5$ s", "legV", "south")
    return tikz(s)


FIGURES["en5_concert"] = concert()
FIGURES["ex5_cor"] = concert(True)


def barres_durees(vals, k=4.0, unite="s"):
    s = ""
    for i, (nom, t, col) in enumerate(vals):
        y = -0.75 * i
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.6pt] (0,{y:.2f}) rectangle ({t * k:.3f},{y + 0.45:.2f});\n"
        s += lab(-0.15, y + 0.225, nom, "leg", "east") + lab(t * k + 0.12, y + 0.225, f"${fr(t, 2)}$ {unite}", "leg", "west")
    s += f"\\draw[otInk!70,line width=0.8pt] (0,0.6) -- (0,{-0.75 * (len(vals) - 1) - 0.15:.2f});\n"
    return s


FIGURES["ex5_cor2"] = tikz(barres_durees([("dans l’air", D5_EAU / V_AIR, "otNavy!35"), ("dans l’eau", D5_EAU / V_EAU, "cyan!40")], k=4.0),
                           lab(1.8, -1.2, f"même distance : ${D5_EAU}$ m", "legG", "north"))

D6 = 1000


def rail(cor=False):
    s = ""
    for k in range(13):
        x = -0.2 + 0.55 * k
        s += f"\\fill[brown!45] ({x:.2f},-0.12) rectangle ({x + 0.22:.2f},0.12);\n"
    s += "\\draw[otInk!80,line width=2.2pt] (-0.4,0.05) -- (6.6,0.05);\n"
    s += "\\draw[brown!70!black,line width=1.6pt,line cap=round] (-0.1,0.15) -- (0.5,0.9);\n\\filldraw[fill=otInk!60,draw=otInk!85] (0.35,0.78) rectangle (0.75,1.02);\n"
    s += lab(0.3, 1.1, "coup de marteau", "leg", "south")
    s += personnage(6.2, 0.15, 1.4, "otOrange!75", -1)
    s += cote_h(0.0, 6.2, -0.45, f"${D6:,}$ m".replace(",", "~"), "leg")
    return tikz(s)


FIGURES["en6_rail"] = rail()
T6_ACIER, T6_AIR = D6 / V_ACIER, D6 / V_AIR
FIGURES["ex6_cor"] = tikz(tableau_fig([["milieu", "vitesse", "durée"], ["acier", "$5~000$ m/s", "$0{,}20$ s"],
                                       ["air", "$340$ m/s", "$2{,}9$ s"]], [1.8, 2.4, 1.8]))
FIGURES["ex6_cor2"] = tikz(barres_durees([("rail (acier)", T6_ACIER, "otInk!35"), ("air", T6_AIR, "otNavy!35")], k=1.4),
                           lab(1.8, -1.2, "écart : environ $2{,}7$ s", "legV", "north"))

T7, T7b = 2.0, 1.2
FIGURES["en7_echo"] = echo("$d = ?$", legende="écho entendu $2{,}0$ s après le cri", st_leg="legG", allers=("cri", "écho"))
FIGURES["ex7_cor"] = echo("$d = 340$ m", legende="$340 \\times 2{,}0 = 680$ m pour l’aller et le retour", allers=("aller : $340$ m", "retour : $340$ m"))
FIGURES["ex7_cor2"] = tikz(tableau_fig([["durée de l’écho", "aller-retour", "distance $d$"], ["$2{,}0$ s", "$680$ m", "$340$ m"],
                                        ["$1{,}2$ s", "$408$ m", "$204$ m"], ["$0{,}1$ s", "$34$ m", "$17$ m"]], [2.6, 2.2, 2.0]))

T8, T8b = 0.080, 0.020


def sonar(cor=False):
    s = "\\fill[cyan!10] (-2.2,-3.0) rectangle (2.6,0);\n"
    s += "\\draw[blue!55!black,line width=0.9pt] (-2.2,0) -- (2.6,0);\n"
    s += "\\filldraw[fill=brown!30,draw=brown!60!black,line width=0.8pt] (-2.2,-3.0) -- (-1.2,-2.9) -- (0,-3.05) -- (1.3,-2.92) -- (2.6,-3.0) -- (2.6,-3.4) -- (-2.2,-3.4) -- cycle;\n"
    s += bateau(0.0, 0.0)
    if cor:
        s += fleche(-0.15, -0.3, -0.15, -2.95, "flN") + fleche(0.15, -2.95, 0.15, -0.3, "flB")
        s += lab(-0.3, -1.6, "aller", "legN", "east") + lab(0.3, -1.6, "retour", "legB", "west")
        s += f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (1.9,-0.05) -- (1.9,-2.92);\n"
        s += lab(2.0, -1.5, "$60$ m", "legV", "west")
    else:
        for k in range(3):
            s += f"\\draw[otOrange!85!black,line width=0.8pt] ({-0.3 - 0.12 * k:.2f},{-0.45 - 0.2 * k:.2f}) arc[start angle=200,end angle=340,radius={0.32 + 0.13 * k:.2f}];\n"
        s += f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (1.9,-0.05) -- (1.9,-2.92);\n"
        s += lab(2.0, -1.5, "?", "legG", "west")
    s += lab(0.2, -3.45, "fond de la mer", "leg", "north")
    return tikz(s)


FIGURES["en8_sonar"] = sonar()
FIGURES["ex8_cor"] = sonar(True)
FIGURES["ex8_cor2"] = tikz(carte([("aller-retour : $1~500 \\times 0{,}080 = 120$ m", "leg"), ("profondeur : $120 \\div 2 = 60$ m", "legV"),
                                  ("poissons : $1~500 \\times 0{,}020 \\div 2 = 15$ m", "legV")], titre="sonar", larg=6.6))

T9a, T9b, DT9 = 9.0, 3.0, 600
FIGURES["en9_mesures"] = tikz(tableau_fig([["heure", "durée éclair-tonnerre"], ["$14$ h $00$", "$9{,}0$ s"], ["$14$ h $10$", "$3{,}0$ s"]], [2.0, 3.8]))
FIGURES["ex9_cor"] = tikz(tableau_fig([["heure", "durée", "distance"], ["$14$ h $00$", "$9{,}0$ s", "$3~060$ m"], ["$14$ h $10$", "$3{,}0$ s", "$1~020$ m"]],
                                      [2.0, 1.8, 2.2]),
                          lab(3.0, -hauteur_tableau([["a"], ["a"], ["a"]]) - 0.2, "$d = 340 \\times t$", "legV", "north"))


def carte_orage():
    k = 2.0 / 1000
    s = sol(-0.3, 7.0)
    s += f"\\filldraw[fill=otOrange!40,draw=otInk!80,line width=0.7pt] (-0.25,0) rectangle (0.25,0.45);\n"
    s += f"\\filldraw[fill=red!40!brown!50,draw=otInk!80,line width=0.7pt] (-0.35,0.45) -- (0,0.75) -- (0.35,0.45) -- cycle;\n"
    s += lab(0.0, -0.12, "maison", "leg", "north")
    for d, h in ((3060, "$14$ h $00$"), (1020, "$14$ h $10$")):
        x = d * k
        s += nuage(x, 1.6, 0.55) + lab(x, 2.05, h, "legN", "south")
        s += f"\\draw[otInk!50,line width=0.5pt,dashed] ({x:.2f},1.25) -- ({x:.2f},0);\n"
    s += fleche(5.6, 1.6, 2.6, 1.6, "flR") + lab(4.1, 1.15, "$2~040$ m en $10$ min", "legR", "north")
    s += cote_h(0.0, 3060 * k, -0.75, "$3~060$ m", "leg")
    return tikz(s)


FIGURES["ex9_cor2"] = carte_orage()

DB10 = [(30, "chuchotement"), (60, "conversation"), (100, "baladeur au maximum"), (110, "concert, près des enceintes"),
        (130, "avion au décollage, de près")]
FIGURES["en10_niveaux"] = echelle_db(DB10, danger=False, kdb=0.05)
FIGURES["ex10_cor"] = echelle_db(DB10[:2] + [(85, "début du danger")] + DB10[2:], danger=True, kdb=0.05)
EXPO = [(85, "$8$ h"), (88, "$4$ h"), (91, "$2$ h"), (94, "$1$ h"), (97, "$30$ min"), (100, "$15$ min")]
FIGURES["ex10_cor2"] = tikz(tableau_fig([["niveau sonore", "durée maximale\\\\par jour"]] + [[f"${v}$ dB", t] for v, t in EXPO], [2.8, 2.8]))
