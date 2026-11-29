# -*- coding: utf-8 -*-
"""Figures de la notion « Décrire un mouvement et calculer une vitesse » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chronophotographies à intervalles de temps égaux (écarts égaux = uniforme, croissants = accéléré,
décroissants = ralenti) ; flèches de vitesse dessinées depuis l'objet, tangentes à la trajectoire, de même longueur
pour une même valeur ; graphiques distance-temps tracés à partir des données ; relativité : le voyageur est immobile
par rapport au wagon. Les énoncés ne portent pas la réponse.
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



# ###################################################################### PROPRE AU CHAPITRE (mouvement et vitesse)
VIT = "red!75!black"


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


def barres_h(donnees, k, unite, h=0.4, pas=0.6, col="otNavy!45", fmt_val=None):
    s = ""
    for j, (nom, v) in enumerate(donnees):
        y = -pas * j
        c = col[j] if isinstance(col, list) else col
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({max(v * k, 0.03):.3f},{y + h:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + h / 2:.2f}) {{{nom}}};\n"
        s += f"\\node[legP,anchor=west] at ({max(v * k, 0.03) + 0.1:.3f},{y + h / 2:.2f}) {{{fmt_val(v) if fmt_val else '$' + fmt(v) + '$'} {unite}}};\n"
    return s


def fleche(x, y, dx, dy, col=VIT, ep=1.6):
    return f"\\draw[{col},line width={ep}pt,-{{Stealth[length=2.8mm]}}] ({x:.3f},{y:.3f}) -- ({x + dx:.3f},{y + dy:.3f});\n"


def voiture(x, y, col="otNavy!55", sens=1):
    def X(d):
        return x + sens * d
    s = (f"\\filldraw[fill={col},draw=otNavy,line width=0.7pt,rounded corners=3pt] ({X(-1.2):.2f},{y + 0.22:.2f}) -- ({X(1.2):.2f},{y + 0.22:.2f}) "
         f"-- ({X(1.2):.2f},{y + 0.62:.2f}) -- ({X(0.6):.2f},{y + 0.7:.2f}) -- ({X(0.3):.2f},{y + 1.05:.2f}) -- ({X(-0.55):.2f},{y + 1.05:.2f}) "
         f"-- ({X(-0.85):.2f},{y + 0.7:.2f}) -- ({X(-1.2):.2f},{y + 0.64:.2f}) -- cycle;\n")
    s += f"\\fill[cyan!15] ({X(-0.75):.2f},{y + 0.72:.2f}) -- ({X(-0.5):.2f},{y + 0.97:.2f}) -- ({X(-0.15):.2f},{y + 0.97:.2f}) -- ({X(-0.15):.2f},{y + 0.72:.2f}) -- cycle;\n"
    s += f"\\fill[cyan!15] ({X(-0.05):.2f},{y + 0.72:.2f}) -- ({X(-0.05):.2f},{y + 0.97:.2f}) -- ({X(0.25):.2f},{y + 0.97:.2f}) -- ({X(0.48):.2f},{y + 0.72:.2f}) -- cycle;\n"
    for dx in (-0.68, 0.68):
        s += f"\\filldraw[fill=black!75,draw=black,line width=0.5pt] ({X(dx):.2f},{y + 0.24:.2f}) circle (0.24);\n\\fill[otInk!35] ({X(dx):.2f},{y + 0.24:.2f}) circle (0.1);\n"
    return s


def wagon(x, y, larg=4.2, voyageur=True):
    """Voiture de train vue de côté ; coin bas-gauche de la caisse en (x, y + 0.3)."""
    s = f"\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.8pt,rounded corners=5pt] ({x:.2f},{y + 0.3:.2f}) rectangle ({x + larg:.2f},{y + 1.9:.2f});\n"
    s += f"\\fill[otNavy!55] ({x + 0.05:.2f},{y + 0.55:.2f}) rectangle ({x + larg - 0.05:.2f},{y + 0.68:.2f});\n"
    for k in range(3):
        xx = x + 0.35 + k * (larg - 0.7) / 3
        s += f"\\filldraw[fill=cyan!12,draw=otInk!60,line width=0.5pt,rounded corners=2pt] ({xx:.2f},{y + 1.0:.2f}) rectangle ({xx + (larg - 0.7) / 3 - 0.2:.2f},{y + 1.6:.2f});\n"
    for dx in (0.6, 1.1, larg - 1.1, larg - 0.6):
        s += f"\\filldraw[fill=black!70,draw=black,line width=0.4pt] ({x + dx:.2f},{y + 0.17:.2f}) circle (0.17);\n"
    if voyageur:
        xv = x + 0.35 + (larg - 0.7) / 3 + ((larg - 0.7) / 3 - 0.2) / 2
        s += f"\\fill[orange!30!white] ({xv:.2f},{y + 1.38:.2f}) circle (0.12);\n"
        s += f"\\fill[brown!65!black] ({xv - 0.12:.2f},{y + 1.4:.2f}) arc[start angle=170,end angle=10,radius=0.122] -- cycle;\n"
        s += f"\\fill[otOrange!75,rounded corners=2pt] ({xv - 0.16:.2f},{y + 1.0:.2f}) rectangle ({xv + 0.16:.2f},{y + 1.25:.2f});\n"
    return s


def bus(x, y, passager=True):
    s = f"\\filldraw[fill=yellow!55!orange!60,draw=otInk!75,line width=0.8pt,rounded corners=5pt] ({x:.2f},{y + 0.3:.2f}) rectangle ({x + 3.6:.2f},{y + 1.8:.2f});\n"
    for k in range(4):
        xx = x + 0.25 + 0.82 * k
        s += f"\\filldraw[fill=cyan!12,draw=otInk!60,line width=0.5pt,rounded corners=2pt] ({xx:.2f},{y + 1.0:.2f}) rectangle ({xx + 0.65:.2f},{y + 1.55:.2f});\n"
    for dx in (0.7, 2.9):
        s += f"\\filldraw[fill=black!75,draw=black,line width=0.5pt] ({x + dx:.2f},{y + 0.25:.2f}) circle (0.25);\n\\fill[otInk!35] ({x + dx:.2f},{y + 0.25:.2f}) circle (0.1);\n"
    if passager:
        xv = x + 0.25 + 0.82 * 2 + 0.325
        s += f"\\fill[orange!30!white] ({xv:.2f},{y + 1.33:.2f}) circle (0.11);\n"
        s += f"\\fill[brown!65!black] ({xv - 0.11:.2f},{y + 1.35:.2f}) arc[start angle=170,end angle=10,radius=0.112] -- cycle;\n"
        s += f"\\fill[otOrange!75,rounded corners=2pt] ({xv - 0.14:.2f},{y + 1.0:.2f}) rectangle ({xv + 0.14:.2f},{y + 1.22:.2f});\n"
    return s


def train(x, y, longueur=4.5):
    s = (f"\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.8pt] ({x:.2f},{y + 0.25:.2f}) -- ({x + longueur:.2f},{y + 0.25:.2f}) "
         f".. controls ({x + longueur + 0.9:.2f},{y + 0.3:.2f}) and ({x + longueur + 0.5:.2f},{y + 1.15:.2f}) .. ({x + longueur - 0.4:.2f},{y + 1.2:.2f}) "
         f"-- ({x:.2f},{y + 1.2:.2f}) -- cycle;\n")
    s += f"\\fill[otNavy!60] ({x:.2f},{y + 0.45:.2f}) -- ({x + longueur + 0.35:.2f},{y + 0.45:.2f}) -- ({x + longueur + 0.3:.2f},{y + 0.56:.2f}) -- ({x:.2f},{y + 0.56:.2f}) -- cycle;\n"
    for k in range(5):
        xx = x + 0.2 + 0.8 * k
        s += f"\\fill[cyan!20] ({xx:.2f},{y + 0.75:.2f}) rectangle ({xx + 0.55:.2f},{y + 1.02:.2f});\n"
    s += f"\\fill[cyan!20] ({x + longueur - 0.05:.2f},{y + 0.8:.2f}) -- ({x + longueur + 0.35:.2f},{y + 0.8:.2f}) -- ({x + longueur - 0.05:.2f},{y + 1.05:.2f}) -- cycle;\n"
    for dx in (0.5, 1.0, longueur - 1.0, longueur - 0.5):
        s += f"\\filldraw[fill=black!70,draw=black,line width=0.4pt] ({x + dx:.2f},{y + 0.14:.2f}) circle (0.14);\n"
    return s


def chrono_ligne(x0, y, positions, k=1.0, col="otNavy!70", r=0.09, axe_=True):
    s = ""
    if axe_:
        s += f"\\draw[otInk!35,line width=0.5pt] ({x0 - 0.2:.2f},{y - 0.25:.2f}) -- ({x0 + positions[-1] * k + 0.2:.2f},{y - 0.25:.2f});\n"
    for p in positions:
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.4pt] ({x0 + p * k:.3f},{y:.2f}) circle ({r});\n"
    return s


def chronometre(x, y, txt):
    s = f"\\filldraw[fill=white,draw=otInk!75,line width=0.9pt] ({x:.2f},{y:.2f}) circle (0.65);\n"
    s += f"\\filldraw[fill=otInk!50,draw=otInk!75,line width=0.5pt] ({x - 0.08:.2f},{y + 0.65:.2f}) rectangle ({x + 0.08:.2f},{y + 0.81:.2f});\n"
    s += f"\\node[legP] at ({x:.2f},{y:.2f}) {{{txt}}};\n"
    return s


def panneau(x, y, val, r=0.42):
    s = f"\\filldraw[fill=white,draw=red!75!black,line width=3pt] ({x:.2f},{y:.2f}) circle ({r:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{11}}{{12}}\\selectfont,text=black] at ({x:.2f},{y:.2f}) {{{val}}};\n"
    s += f"\\draw[otInk!60,line width=1.6pt] ({x:.2f},{y - r - 0.05:.2f}) -- ({x:.2f},{y - r - 0.9:.2f});\n"
    return s


def portique(x, y, h=1.6, nom="A"):
    s = f"\\draw[otInk!70,line width=1.6pt] ({x - 0.45:.2f},{y:.2f}) -- ({x - 0.45:.2f},{y + h:.2f}) -- ({x + 0.45:.2f},{y + h:.2f}) -- ({x + 0.45:.2f},{y:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.5pt] ({x - 0.15:.2f},{y + h - 0.3:.2f}) rectangle ({x + 0.15:.2f},{y + h:.2f});\n"
    s += f"\\node[legN,anchor=south] at ({x:.2f},{y + h + 0.05:.2f}) {{radar {nom}}};\n"
    return s


def roue(x, y, R=1.2, nacelles=8, marques=None):
    s = f"\\draw[otInk!70,line width=1.2pt] ({x:.2f},{y:.2f}) circle ({R:.2f});\n"
    for k in range(nacelles):
        a = 2 * math.pi * k / nacelles
        s += f"\\draw[otInk!45,line width=0.5pt] ({x:.2f},{y:.2f}) -- ({x + R * math.cos(a):.3f},{y + R * math.sin(a):.3f});\n"
        s += f"\\filldraw[fill=otOrange!60,draw=otInk!70,line width=0.4pt] ({x + R * math.cos(a):.3f},{y + R * math.sin(a):.3f}) circle (0.1);\n"
    s += f"\\draw[otInk!70,line width=1.4pt] ({x:.2f},{y:.2f}) -- ({x - 0.7 * R:.2f},{y - R - 0.45:.2f});\n"
    s += f"\\draw[otInk!70,line width=1.4pt] ({x:.2f},{y:.2f}) -- ({x + 0.7 * R:.2f},{y - R - 0.45:.2f});\n"
    s += f"\\fill[otInk!70] ({x:.2f},{y:.2f}) circle (0.07);\n"
    return s


# ###################################################################### COURS
def relatif(cor=True):
    s = "\\draw[otInk!60,line width=1pt] (-0.3,0) -- (8.0,0);\n"
    s += "\\fill[otInk!20] (-0.3,-0.35) rectangle (8.0,-0.05);\n"
    s += wagon(0.2, 0.0)
    s += personnage(6.2, 0.0, 1.7)
    s += fleche(1.2, 2.25, 2.2, 0.0, "otNavy")
    s += "\\node[legN,anchor=west] at (3.55,2.25) {le train avance};\n"
    if cor:
        s += "\\node[leg,anchor=north] at (2.3,-0.45) {voyageur assis :\\\\immobile par\\\\rapport au wagon};\n"
        s += "\\node[leg,anchor=north] at (6.2,-0.45) {pour la personne\\\\sur le quai, il est\\\\en mouvement};\n"
    return tikz(s)


FIGURES["c_relatif"] = relatif()


def trajectoires():
    s = ""
    # rectiligne
    s += "\\draw[otNavy,line width=1pt,dashed] (0.0,0.6) -- (2.2,0.6);\n" + "\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.5pt] (0.0,0.6) circle (0.12);\n"
    s += fleche(1.9, 0.6, 0.45, 0.0, "otNavy", 1.0)
    s += "\\node[leg,anchor=north] at (1.1,0.0) {rectiligne :\\\\une droite};\n"
    # circulaire
    s += "\\draw[otNavy,line width=1pt,dashed] (4.2,0.6) circle (0.75);\n\\fill[otInk!60] (4.2,0.6) circle (0.04);\n"
    s += "\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.5pt] (4.95,0.6) circle (0.12);\n"
    s += "\\node[leg,anchor=north] at (4.2,-0.3) {circulaire :\\\\un cercle};\n"
    # curviligne
    s += "\\draw[otNavy,line width=1pt,dashed] (6.0,0.0) .. controls (6.6,1.6) and (7.4,1.6) .. (8.1,0.2);\n"
    s += "\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.5pt] (6.0,0.0) circle (0.12);\n"
    s += "\\node[leg,anchor=north] at (7.05,-0.3) {curviligne :\\\\une courbe};\n"
    return tikz(s)


FIGURES["c_trajectoires"] = trajectoires()
CH_UNI = [0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
CH_ACC = [0, 0.3, 0.8, 1.5, 2.4, 3.5, 4.8]
CH_RAL = [0, 1.5, 2.8, 3.9, 4.8, 5.5, 6.0]


def chronos(noms=True, k=1.0):
    s = ""
    for j, (pos, txt) in enumerate(((CH_UNI, "uniforme : écarts égaux"), (CH_ACC, "accéléré : écarts qui augmentent"),
                                    (CH_RAL, "ralenti : écarts qui diminuent"))):
        y = -1.2 * j
        s += chrono_ligne(0.0, y, pos, k)
        lab = txt if noms else ["A", "B", "C"][j]
        s += f"\\node[leg,anchor=south west] at (-0.2,{y + 0.15:.2f}) {{{lab}}};\n"
    s += fleche(6.6 * k, 0.0, 0.6, 0.0, "otNavy", 1.0) if noms else ""
    s += f"\\node[legG,anchor=north] at ({3.0 * k:.2f},-2.75) {{positions à intervalles de temps égaux}};\n"
    return tikz(s)


FIGURES["c_chrono"] = chronos()


def formule_triangle(surligne=None):
    s = "\\draw[otNavy,line width=1.2pt] (0,0) -- (3.0,0) -- (1.5,2.4) -- cycle;\n"
    s += "\\draw[otNavy,line width=1pt] (0.62,1.0) -- (2.38,1.0);\n\\draw[otNavy,line width=1pt] (1.5,0.12) -- (1.5,0.88);\n"
    st = {k: ("legR" if surligne == k else "legN") for k in "dvt"}
    s += f"\\node[{st['d']},font=\\otRegular\\fontsize{{16}}{{18}}\\selectfont] at (1.5,1.45) {{$d$}};\n"
    s += f"\\node[{st['v']},font=\\otRegular\\fontsize{{16}}{{18}}\\selectfont] at (1.0,0.48) {{$v$}};\n"
    s += f"\\node[{st['t']},font=\\otRegular\\fontsize{{16}}{{18}}\\selectfont] at (2.0,0.48) {{$t$}};\n"
    s += "\\node[leg,anchor=west] at (3.5,1.9) {$v = \\dfrac{d}{t}$};\n\\node[leg,anchor=west] at (3.5,1.0) {$d = v \\times t$};\n"
    s += "\\node[leg,anchor=west] at (3.5,0.1) {$t = \\dfrac{d}{v}$};\n"
    s += "\\node[legG,anchor=north] at (2.6,-0.25) {on cache la grandeur cherchée :\\\\le triangle donne le calcul};\n"
    return tikz(s)


FIGURES["c_formule"] = formule_triangle()


def conversion():
    s = "\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=4pt] (0,0) rectangle (1.8,0.9);\n"
    s += "\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=4pt] (4.6,0) rectangle (6.4,0.9);\n"
    s += "\\node[legN] at (0.9,0.45) {m/s};\n\\node[legN] at (5.5,0.45) {km/h};\n"
    s += "\\draw[otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}] (1.95,0.7) .. controls (2.7,1.3) and (3.9,1.3) .. (4.45,0.7);\n"
    s += "\\draw[red!70!black,line width=1.2pt,-{Stealth[length=2.6mm]}] (4.45,0.2) .. controls (3.9,-0.4) and (2.7,-0.4) .. (1.95,0.2);\n"
    s += "\\node[legV,anchor=south] at (3.2,1.25) {$\\times 3{,}6$};\n\\node[legR,anchor=north] at (3.2,-0.35) {$\\div 3{,}6$};\n"
    s += "\\node[legG,anchor=north] at (3.2,-0.95) {$1$ m/s $= 3{,}6$ km/h, car $1$ h $= 3~600$ s et $1$ km $= 1~000$ m};\n"
    return tikz(s)


FIGURES["c_conversion"] = conversion()


def vecteur():
    s = "\\draw[otInk!60,line width=1pt] (-1.6,0) -- (4.6,0);\n" + voiture(0.0, 0.0)
    s += fleche(1.3, 0.6, 2.6, 0.0)
    s += "\\node[legR,anchor=south] at (2.6,0.72) {vitesse};\n"
    s += "\\node[leg,anchor=north] at (1.5,-0.15) {direction : celle de la route\\\\sens : vers la droite\\\\valeur : $50$ km/h};\n"
    return tikz(s)


FIGURES["c_vecteur"] = vecteur()


def circulaire(R=1.3, n=4, cor=True, x=0.0, y=0.0, lg=0.9):
    s = f"\\draw[otNavy,line width=1pt,dashed] ({x:.2f},{y:.2f}) circle ({R:.2f});\n\\fill[otInk!60] ({x:.2f},{y:.2f}) circle (0.05);\n"
    for k in range(n):
        a = math.pi / 4 + 2 * math.pi * k / n
        px, py = x + R * math.cos(a), y + R * math.sin(a)
        s += f"\\filldraw[fill=otOrange!70,draw=otInk!70,line width=0.5pt] ({px:.3f},{py:.3f}) circle (0.11);\n"
        if cor:
            s += fleche(px, py, -lg * math.sin(a), lg * math.cos(a), VIT, 1.4)
    return s


def circulaire_cours():
    s = circulaire()
    s += "\\node[leg,anchor=west] at (2.4,0.6) {même valeur :\\\\flèches de\\\\même longueur};\n"
    s += "\\node[leg,anchor=west] at (2.4,-0.75) {la direction\\\\change sans cesse};\n"
    return tikz(s)


FIGURES["c_circulaire"] = circulaire_cours()
FIGURES["c_graphe"] = courbe([([(0, 0), (2, 3), (4, 6), (6, 9), (8, 12), (10, 15)], "otNavy", "1.2pt")], 10, 0, 16, "0,2,4,6,8,10", "0,3,6,9,12,15",
                             xlabel="temps $t$ (s)", ylabel="distance $d$ (m)", points=True)


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : le bus
def bus1(cor=False):
    s = "\\draw[otInk!60,line width=1pt] (-0.3,0) -- (7.4,0);\n\\fill[otInk!15] (-0.3,-0.4) rectangle (7.4,-0.05);\n"
    s += bus(0.2, 0.0)
    s += fleche(0.9, 2.15, 2.0, 0.0, "otNavy")
    s += "\\node[legN,anchor=west] at (3.0,2.15) {le bus roule};\n"
    s += personnage(5.6, -0.05, 1.7)
    s += "\\node[leg,anchor=north] at (2.0,-0.45) {Sam, assis dans le bus};\n" if not cor else "\\node[legV,anchor=north] at (1.8,-0.45) {Sam : immobile\\\\par rapport au bus,\\\\en mouvement par\\\\rapport au trottoir};\n"
    s += "\\node[leg,anchor=north] at (5.6,-0.45) {Léo, sur le trottoir};\n" if not cor else "\\node[legV,anchor=north] at (5.8,-0.45) {Léo : immobile\\\\par rapport\\\\au trottoir};\n"
    return tikz(s)


FIGURES["en1_bus"] = bus1()
FIGURES["ex1_cor"] = bus1(cor=True)
FIGURES["ex1_cor2"] = tikz(tableau_fig([["par rapport…", "Sam", "Léo"], ["au bus", "immobile", "en mouvement"], ["au trottoir", "en mouvement", "immobile"]],
                                       [2.6, 2.8, 2.8]))


# ---------------------------------------------------------------------- ex2 : des trajectoires
def arbre(x, y):
    s = f"\\fill[brown!55!black] ({x - 0.1:.2f},{y:.2f}) rectangle ({x + 0.1:.2f},{y + 1.2:.2f});\n"
    s += f"\\fill[green!45!black!70] ({x:.2f},{y + 1.65:.2f}) circle (0.6);\n"
    return s


def panier(x, y):
    s = f"\\draw[otInk!70,line width=1.6pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 2.0:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt] ({x - 0.08:.2f},{y + 1.7:.2f}) rectangle ({x + 0.05:.2f},{y + 2.3:.2f});\n"
    s += f"\\draw[red!70!black,line width=1.2pt] ({x - 0.08:.2f},{y + 1.85:.2f}) -- ({x - 0.45:.2f},{y + 1.85:.2f});\n"
    return s


def situations2(cor=False):
    s = ""
    pos = [(0.0, 3.8), (3.8, 3.8), (0.0, 0.0), (3.8, 0.0)]
    (xa, ya), (xb, yb), (xc, yc), (xd, yd) = pos
    s += arbre(xa + 0.4, ya) + f"\\filldraw[fill=red!70,draw=red!40!black,line width=0.4pt] ({xa + 1.0:.2f},{ya + 1.2:.2f}) circle (0.11);\n"
    if cor:
        s += f"\\draw[otNavy,line width=1pt,dashed,-{{Stealth[length=2mm]}}] ({xa + 1.0:.2f},{ya + 1.05:.2f}) -- ({xa + 1.0:.2f},{ya + 0.1:.2f});\n"
    s += roue(xb + 1.0, yb + 1.3, 0.85, 8)
    if cor:
        s += f"\\draw[otNavy,line width=1pt,dashed] ({xb + 1.0:.2f},{yb + 1.3:.2f}) circle (0.85);\n"
    s += personnage(xc + 0.15, yc, 1.4) + panier(xc + 1.75, yc)
    s += f"\\filldraw[fill=orange!80,draw=brown!60!black,line width=0.4pt] ({xc + 0.35:.2f},{yc + 1.35:.2f}) circle (0.11);\n"
    if cor:
        s += (f"\\draw[otNavy,line width=1pt,dashed,-{{Stealth[length=2mm]}}] ({xc + 0.45:.2f},{yc + 1.45:.2f}) .. controls ({xc + 0.8:.2f},{yc + 2.6:.2f}) "
              f"and ({xc + 1.2:.2f},{yc + 2.6:.2f}) .. ({xc + 1.45:.2f},{yc + 1.95:.2f});\n")
    s += f"\\draw[otInk!60,line width=1pt] ({xd - 0.3:.2f},{yd:.2f}) -- ({xd + 2.4:.2f},{yd:.2f});\n" + voiture(xd + 1.0, yd)
    if cor:
        s += f"\\draw[otNavy,line width=1pt,dashed,-{{Stealth[length=2mm]}}] ({xd + 0.6:.2f},{yd + 1.35:.2f}) -- ({xd + 2.4:.2f},{yd + 1.35:.2f});\n"
    noms = ["A : pomme\\\\qui tombe", "B : nacelle\\\\de grande roue", "C : ballon\\\\lancé au panier", "D : voiture sur\\\\une route droite"]
    if cor:
        noms = ["A : rectiligne", "B : circulaire", "C : curviligne", "D : rectiligne"]
    for (x, y), txt in zip(pos, noms):
        s += f"\\node[{'legV' if cor else 'leg'},anchor=north] at ({x + 1.0:.2f},{y - 0.3:.2f}) {{{txt}}};\n"
    return tikz(s)


FIGURES["en2_situations"] = situations2()
FIGURES["ex2_cor"] = situations2(cor=True)
FIGURES["ex2_cor2"] = trajectoires()


# ---------------------------------------------------------------------- ex3 : trois chronophotographies
FIGURES["en3_chrono"] = chronos(noms=False)
FIGURES["ex3_cor"] = chronos(noms=True)


def ecarts3():
    s = ""
    k = 1.2
    for j, (pos, nom) in enumerate(((CH_UNI, "A"), (CH_ACC, "B"), (CH_RAL, "C"))):
        y = -1.3 * j
        s += chrono_ligne(0.0, y, pos, k, axe_=False)
        for i, (a, b) in enumerate(zip(pos, pos[1:])):
            anc, dy = ("south", 0.12) if i % 2 == 0 else ("north", -0.12)
            s += f"\\node[legP,anchor={anc}] at ({(a + b) / 2 * k:.2f},{y + dy:.2f}) {{${fmt(b - a)}$}};\n"
        s += f"\\node[legN,anchor=east] at (-0.25,{y:.2f}) {{{nom}}};\n"
    s += "\\node[legG,anchor=north] at (3.6,-3.05) {écarts entre deux positions successives (en cm)};\n"
    return tikz(s)


FIGURES["ex3_cor2"] = ecarts3()

# ---------------------------------------------------------------------- ex4 : calculer une vitesse moyenne
D4_COURSE, T4_COURSE = 1200, 300          # m, s
D4_VELO, T4_VELO = 15, 0.75               # km, h


def velo(x, y):
    s = ""
    for dx in (-0.6, 0.6):
        s += f"\\draw[otInk!80,line width=1.1pt] ({x + dx:.2f},{y + 0.38:.2f}) circle (0.38);\n"
    s += (f"\\draw[blue!60!black,line width=1.3pt,line join=round] ({x - 0.6:.2f},{y + 0.38:.2f}) -- ({x - 0.15:.2f},{y + 0.95:.2f}) "
          f"-- ({x + 0.05:.2f},{y + 0.38:.2f}) -- cycle;\n")
    s += f"\\draw[blue!60!black,line width=1.3pt] ({x - 0.15:.2f},{y + 0.95:.2f}) -- ({x + 0.45:.2f},{y + 0.95:.2f}) -- ({x + 0.6:.2f},{y + 0.38:.2f});\n"
    s += f"\\draw[blue!60!black,line width=1.3pt] ({x + 0.05:.2f},{y + 0.38:.2f}) -- ({x + 0.45:.2f},{y + 0.95:.2f});\n"
    s += f"\\draw[black!80,line width=2pt,line cap=round] ({x - 0.28:.2f},{y + 1.08:.2f}) -- ({x - 0.02:.2f},{y + 1.08:.2f});\n"
    s += f"\\draw[blue!60!black,line width=1.1pt] ({x - 0.15:.2f},{y + 0.95:.2f}) -- ({x - 0.15:.2f},{y + 1.08:.2f});\n"
    s += f"\\draw[black!80,line width=1.4pt,line cap=round] ({x + 0.45:.2f},{y + 0.95:.2f}) -- ({x + 0.38:.2f},{y + 1.15:.2f}) -- ({x + 0.55:.2f},{y + 1.18:.2f});\n"
    return s


def course4():
    s = personnage(0.0, 0.0, 1.6, "otGreenDark!70") + chronometre(1.25, 1.2, "$5$ min")
    s += "\\node[leg,anchor=north] at (0.5,-0.1) {Inès en courant :\\\\$1~200$ m en $5$ min};\n"
    s += velo(4.3, 0.0) + chronometre(5.85, 1.2, "$45$ min")
    s += "\\node[leg,anchor=north] at (4.8,-0.1) {son frère à vélo :\\\\$15$ km en $45$ min};\n"
    return tikz(s)


FIGURES["en4_course"] = course4()
FIGURES["ex4_cor"] = formule_triangle(surligne="v")
V4_I, V4_V = D4_COURSE / T4_COURSE, D4_VELO / T4_VELO
FIGURES["ex4_cor2"] = tikz(barres_h([("Inès", V4_I * 3.6), ("son frère", V4_V)], 0.25, "km/h", col=["otGreenDark!45", "blue!35"]),
                           "\\node[legG,anchor=north] at (2.5,-0.75) {vitesses moyennes comparées en km/h};\n")

# ---------------------------------------------------------------------- ex5 : le TGV
V5 = 300


def tgv5():
    s = "\\draw[otInk!60,line width=1pt] (-0.3,0) -- (6.2,0);\n" + train(0.0, 0.0)
    s += fleche(1.5, 1.6, 2.0, 0.0, "otNavy")
    s += "\\node[legN,anchor=west] at (3.6,1.6) {vitesse moyenne : $300$ km/h};\n"
    return tikz(s)


FIGURES["en5_tgv"] = tgv5()
FIGURES["ex5_cor"] = formule_triangle(surligne="d")
FIGURES["ex5_cor2"] = tikz(tableau_fig([["calcul", "résultat"],
                                        ["$d = 300 \\times 2$", "$600$ km"],
                                        ["$d = 300 \\times 1{,}5$", "$450$ km"],
                                        ["$t = 750 \\div 250$", "$3$ h"],
                                        ["$v = 300 \\div 3{,}6$", "$\\approx 83{,}3$ m/s"]], [3.6, 2.8]))


# ---------------------------------------------------------------------- ex6 : la grande roue
R6, T6 = 30, 600                          # m, s
P6 = 2 * 3.14 * R6


def roue6(cor=False):
    s = roue(0.0, 0.0, 1.4, 8)
    s += "\\filldraw[fill=red!70,draw=otInk!70,line width=0.5pt] (0,1.4) circle (0.15);\n\\filldraw[fill=red!70,draw=otInk!70,line width=0.5pt] (0,-1.4) circle (0.15);\n"
    s += "\\node[legN,anchor=south] at (0,1.6) {A};\n\\node[legN,anchor=north west] at (0.2,-1.5) {B};\n"
    s += "\\draw[otInk!70,line width=1pt] (-1.8,-1.85) -- (1.8,-1.85);\n"
    s += "\\draw[otNavy,line width=1pt,-{Stealth[length=2mm]}] (1.75,0.4) arc[start angle=15,end angle=-15,radius=1.6];\n"
    s += "\\node[legN,anchor=west] at (1.85,0.0) {sens de\\\\rotation};\n"
    if cor:
        s += fleche(0.0, 1.4, 1.0, 0.0) + fleche(0.0, -1.4, -1.0, 0.0)
        s += "\\node[legR,anchor=west] at (1.12,1.45) {vitesse en A};\n\\node[legR,anchor=east] at (-1.1,-1.4) {vitesse en B};\n"
    else:
        s += f"\\node[leg,anchor=west] at (2.0,1.3) {{rayon : ${R6}$ m\\\\un tour en ${T6 // 60}$ min}};\n"
    return tikz(s)


FIGURES["en6_roue"] = roue6()
FIGURES["ex6_cor"] = roue6(cor=True)
FIGURES["ex6_cor2"] = tikz(tableau_fig([["", "nacelle en A", "nacelle en B"],
                                        ["direction", "horizontale", "horizontale"],
                                        ["sens", "vers la droite", "vers la gauche"],
                                        ["valeur", "$\\approx 0{,}31$ m/s", "$\\approx 0{,}31$ m/s"]], [2.0, 2.7, 2.7]))

# ---------------------------------------------------------------------- ex7 : le radar tronçon
D7, DT7, LIM7 = 2700, 105, 90
V7_MS = D7 / DT7
V7_KMH = V7_MS * 3.6
V7_RET = V7_KMH - 5


def troncon7():
    s = "\\fill[otInk!25] (-0.6,-0.35) rectangle (7.6,0.35);\n\\draw[white,line width=1.2pt,dash pattern=on 6pt off 5pt] (-0.6,0) -- (7.6,0);\n"
    s += portique(0.6, 0.35, 1.6, "A") + portique(6.4, 0.35, 1.6, "B")
    s += "\\draw[otNavy,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (0.6,-0.65) -- (6.4,-0.65);\n"
    s += "\\node[legN,anchor=north] at (3.5,-0.72) {$2{,}7$ km};\n"
    s += "\\node[leg,anchor=north] at (0.6,-1.2) {passage en A :\\\\14 h 32 min 10 s};\n"
    s += "\\node[leg,anchor=north] at (6.4,-1.2) {passage en B :\\\\14 h 33 min 55 s};\n"
    s += panneau(3.5, 1.7, "$90$")
    return tikz(s)


FIGURES["en7_troncon"] = troncon7()
FIGURES["ex7_cor"] = tikz(tableau_fig([["étape", "calcul"],
                                       ["durée", "$33$ min $55$ s $- 32$ min $10$ s $= 105$ s"],
                                       ["vitesse (m/s)", "$2~700 \\div 105 \\approx 25{,}7$ m/s"],
                                       ["vitesse (km/h)", "$25{,}71\\ldots \\times 3{,}6 \\approx 92{,}6$ km/h"],
                                       ["vitesse retenue", "$92{,}6 - 5 = 87{,}6$ km/h"]], [2.7, 5.5]))
def barres7():
    k = 0.06
    s = ""
    for j, (nom, v, c) in enumerate((("mesurée", V7_KMH, "otOrange!55"), ("retenue", V7_RET, "otGreenDark!45"))):
        y = -0.65 * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({v * k:.3f},{y + 0.42:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.21:.2f}) {{{nom}}};\n"
        s += f"\\node[legP,anchor=west] at ({LIM7 * k + 0.25:.2f},{y + 0.21:.2f}) {{${fr(v, 1)}$ km/h}};\n"
    s += f"\\draw[red!75!black,line width=1.2pt,dashed] ({LIM7 * k:.2f},-0.8) -- ({LIM7 * k:.2f},0.95);\n"
    s += f"\\node[legR,anchor=south] at ({LIM7 * k:.2f},0.97) {{limite : $90$ km/h}};\n"
    return tikz(s)


FIGURES["ex7_cor2"] = barres7()

POS8 = [0, 0.5, 1.5, 3.0, 4.5, 6.0, 7.5]   # m, toutes les 0,5 s
DT8 = 0.5
K8 = 1.0


def skate8(cor=False):
    s = "\\draw[otInk!70,line width=0.8pt] (0,-0.45) -- (8.0,-0.45);\n"
    for m in range(9):
        s += f"\\draw[otInk!70,line width=0.6pt] ({m * K8:.2f},-0.55) -- ({m * K8:.2f},-0.35);\n\\node[legP,anchor=north] at ({m * K8:.2f},-0.58) {{${m}$}};\n"
    s += "\\node[legP,anchor=west] at (8.1,-0.45) {m};\n"
    s += chrono_ligne(0.0, 0.0, POS8, K8, axe_=False)
    for i, p in enumerate(POS8):
        s += f"\\node[legP,anchor=south] at ({p * K8:.2f},0.12) {{$M_{{{i}}}$}};\n"
    if cor:
        for a, b in zip(POS8, POS8[1:]):
            s += f"\\node[legV,anchor=north] at ({(a + b) / 2 * K8:.2f},-1.0) {{${fmt(b - a)}$}};\n"
    s += ("\\node[legG,anchor=north] at (4.0,-1.6) {une position toutes les $0{,}5$ s};\n" if not cor else
          "\\node[legG,anchor=north] at (4.0,-1.55) {en vert : écarts entre deux positions (en m)};\n")
    return tikz(s)


FIGURES["en8_skate"] = skate8()
FIGURES["ex8_cor"] = skate8(cor=True)
V8 = [(b - a) / DT8 for a, b in zip(POS8, POS8[1:])]
FIGURES["ex8_cor2"] = tikz(barres_h([(f"$M_{i}M_{i + 1}$", v) for i, v in enumerate(V8)], 0.9, "m/s", pas=0.5, h=0.36),
                           "\\node[legG,anchor=north] at (2.0,-2.75) {vitesse sur chaque intervalle de $0{,}5$ s};\n")


# ---------------------------------------------------------------------- ex9 : la Terre autour du Soleil
R9_KM = 150e6
P9 = 2 * 3.14 * R9_KM
H9 = 365 * 24
V9_KMH = P9 / H9
V9_KMS = V9_KMH / 3600


def orbite9(cor=False, fl=False):
    s = "\\draw[otNavy,line width=1pt,dashed] (0,0) circle (1.7);\n"
    s += "\\shade[ball color=yellow!80!orange] (0,0) circle (0.35);\n\\node[leg,anchor=north] at (0,-0.4) {Soleil};\n"
    s += "\\shade[ball color=blue!55!cyan] (1.7,0) circle (0.14);\n\\node[leg,anchor=west] at (1.9,0) {Terre};\n"
    if cor:
        s += "\\draw[otOrange!85!black,line width=0.8pt] (-0.35,0) -- (-1.7,0);\n\\node[legO,anchor=east] at (-1.85,0) {rayon :\\\\$150$ millions\\\\de km};\n"
    if fl:
        s += "\\shade[ball color=blue!55!cyan] (-1.7,0) circle (0.14);\n"
        s += fleche(1.7, 0.0, 0.0, 1.0) + fleche(-1.7, 0.0, 0.0, -1.0)
        s += "\\node[legR,anchor=west] at (1.78,0.85) {$\\approx 30$ km/s};\n\\node[legR,anchor=east] at (-1.78,-0.85) {$\\approx 30$ km/s};\n"
        s += "\\node[legG,anchor=north] at (0,-2.0) {même valeur, mais la direction change sans cesse};\n"
    else:
        s += "\\node[legG,anchor=north] at (0,-2.0) {orbite de la Terre vue de dessus (dessin non à l’échelle)};\n"
    s += "\\draw[otNavy,line width=1pt,-{Stealth[length=2mm]}] (-0.85,1.47) arc[start angle=120,end angle=150,radius=1.7];\n" if not fl else ""
    return tikz(s)


FIGURES["en9_orbite"] = orbite9()
FIGURES["ex9_cor"] = orbite9(cor=True)
FIGURES["ex9_cor2"] = orbite9(fl=True)

# ---------------------------------------------------------------------- ex10 : le trajet à vélo
PTS10 = [(0, 0), (20, 4), (30, 4), (60, 14)]   # (min, km)


def graphe10(cor=False):
    if not cor:
        return courbe([(PTS10, "otNavy", "1.3pt")], 60, 0, 15, "0,10,20,30,40,50,60", "0,2,4,6,8,10,12,14",
                      xlabel="temps $t$ (min)", ylabel="distance $d$ (km)", width="7.2cm", height="5.2cm", points=True)
    series = [(PTS10[0:2], "otGreenDark", "1.6pt"), (PTS10[1:3], "otOrange!85!black", "1.6pt"), (PTS10[2:4], "blue!70!black", "1.6pt")]
    extra = ("\\node[legV,anchor=west] at (axis cs:63,12) {phase 1 : $12$ km/h};\n"
             "\\node[legO,anchor=west] at (axis cs:63,9) {arrêt};\n"
             "\\node[legB,anchor=west] at (axis cs:63,6) {phase 2 : $20$ km/h};\n")
    return courbe(series, 60, 0, 15, "0,10,20,30,40,50,60", "0,2,4,6,8,10,12,14",
                  xlabel="temps $t$ (min)", ylabel="distance $d$ (km)", width="5.6cm", height="5.2cm", extra=extra, points=True)


FIGURES["en10_graphe"] = graphe10()
FIGURES["ex10_cor"] = graphe10(cor=True)
FIGURES["ex10_cor2"] = tikz(tableau_fig([["partie", "calcul", "vitesse"],
                                         ["0 à 20 min", "$4 \\div \\frac{1}{3}$ h", "$12$ km/h"],
                                         ["20 à 30 min", "distance constante", "$0$ (arrêt)"],
                                         ["30 à 60 min", "$10 \\div 0{,}5$ h", "$20$ km/h"],
                                         ["trajet entier", "$14 \\div 1$ h", "$14$ km/h"]], [2.4, 3.6, 2.4]))
