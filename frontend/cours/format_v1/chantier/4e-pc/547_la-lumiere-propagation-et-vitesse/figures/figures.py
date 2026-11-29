# -*- coding: utf-8 -*-
"""Figures de la notion « La lumière : propagation et vitesse » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : on voit un objet quand de la lumière qui vient de lui entre dans l'œil (source primaire ou objet diffusant) ;
rayons rectilignes fléchés dans le sens de propagation ; ombres construites avec les rayons tangents à l'objet (calculés) ;
vitesse de la lumière 300 000 km/s ; 1 a.l. = 300 000 km/s × 365 j ≈ 9,46 × 10^12 km ; schémas d'astres signalés
« tailles et distances non respectées ». Les énoncés ne portent pas la réponse.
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

# ###################################################################### PROPRE AU CHAPITRE (la lumière, 4e)
PREAMBULE_EXTRA += r"""
\usetikzlibrary{decorations.markings}
\tikzset{rayon/.style={otOrange!90!black,line width=1.0pt,postaction={decorate},
  decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.4mm,width=2mm]}}}}}
"""
C_LUM = 300000          # km/s
D_LUNE, D_SOLEIL = 384000, 150000000


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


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
    s = f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({x1:.3f},{y:.3f}) -- ({x2:.3f},{y:.3f});\n"
    s += lab((x1 + x2) / 2, y - 0.12 if dessous else y + 0.12, txt, st, "north" if dessous else "south")
    return s


def rayon(p1, p2):
    return f"\\draw[rayon] ({p1[0]:.3f},{p1[1]:.3f}) -- ({p2[0]:.3f},{p2[1]:.3f});\n"


def ampoule(x, y, allumee=True, r=0.3):
    s = ""
    if allumee:
        for k in range(8):
            a = math.radians(90 + 45 * k)
            if k == 4:
                continue
            s += f"\\draw[otOrange!85!black,line width=0.7pt] ({x + (r + 0.07) * math.cos(a):.3f},{y + (r + 0.07) * math.sin(a):.3f}) -- ({x + (r + 0.2) * math.cos(a):.3f},{y + (r + 0.2) * math.sin(a):.3f});\n"
    s += f"\\filldraw[fill={'yellow!60' if allumee else 'white'},draw=otInk!75,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - 0.13:.3f},{y - r - 0.24:.3f}) rectangle ({x + 0.13:.3f},{y - r + 0.03:.3f});\n"
    return s


def livre(x, y):
    return (f"\\filldraw[fill=red!35,draw=otInk!75,line width=0.7pt] ({x - 0.45:.2f},{y:.2f}) rectangle ({x + 0.45:.2f},{y + 0.55:.2f});\n"
            f"\\draw[otInk!60,line width=0.6pt] ({x - 0.33:.2f},{y:.2f}) -- ({x - 0.33:.2f},{y + 0.55:.2f});\n")


def oeil(x, y, sens=-1):
    s = (f"\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] ({x - 0.32:.3f},{y:.3f}) .. controls ({x:.3f},{y + 0.3:.3f}) .. ({x + 0.32:.3f},{y:.3f}) "
         f".. controls ({x:.3f},{y - 0.3:.3f}) .. ({x - 0.32:.3f},{y:.3f}) -- cycle;\n")
    s += f"\\fill[cyan!45!blue] ({x + 0.08 * sens:.3f},{y:.3f}) circle (0.11);\n\\fill[black] ({x + 0.1 * sens:.3f},{y:.3f}) circle (0.05);\n"
    return s


def astre(x, y, r, fill, draw):
    return f"\\filldraw[fill={fill},draw={draw},line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def lune(x, y, r=0.32):
    return astre(x, y, r, "otInk!22", "otInk!60")


def terre(x, y, r=0.5):
    s = astre(x, y, r, "blue!30", "blue!60!black")
    s += f"\\fill[green!45!black!45] ({x - 0.12 * r / 0.5:.3f},{y + 0.1 * r / 0.5:.3f}) ellipse ({0.16 * r / 0.5:.3f} and {0.11 * r / 0.5:.3f});\n"
    return s


def mars(x, y, r=0.32):
    return astre(x, y, r, "red!45!orange!60", "red!60!black")


def bougie(x, y):
    s = f"\\filldraw[fill=otInk!6,draw=otInk!75,line width=0.6pt] ({x - 0.13:.2f},{y:.2f}) rectangle ({x + 0.13:.2f},{y + 0.6:.2f});\n"
    s += (f"\\filldraw[fill=orange!75,draw=otOrange!80!black,line width=0.5pt] ({x:.2f},{y + 0.66:.2f}) .. controls ({x + 0.17:.2f},{y + 0.8:.2f}) and ({x + 0.06:.2f},{y + 1.0:.2f}) .. "
          f"({x:.2f},{y + 1.08:.2f}) .. controls ({x - 0.06:.2f},{y + 1.0:.2f}) and ({x - 0.17:.2f},{y + 0.8:.2f}) .. ({x:.2f},{y + 0.66:.2f});\n")
    return s


def telephone(x, y):
    return (f"\\filldraw[fill=otInk!70,draw=otInk!85,line width=0.6pt,rounded corners=2pt] ({x - 0.3:.2f},{y:.2f}) rectangle ({x + 0.3:.2f},{y + 1.0:.2f});\n"
            f"\\fill[cyan!20] ({x - 0.23:.2f},{y + 0.1:.2f}) rectangle ({x + 0.23:.2f},{y + 0.88:.2f});\n")


def sol_ligne(x0, x1, y=0.0):
    return f"\\draw[otInk!70,line width=0.9pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


# ###################################################################### COURS
def voir(rayons=True, legende=True):
    s = ampoule(0.0, 2.0) + livre(2.6, 0.0) + sol_ligne(1.7, 3.5) + oeil(5.3, 1.4)
    s += lab(0.0, 2.55, "lampe :\\\\source primaire", "leg", "south") + lab(2.6, -0.12, "livre :\\\\objet diffusant", "leg", "north")
    s += lab(5.3, 1.05, "œil", "leg", "north")
    if rayons:
        s += rayon((0.22, 1.78), (2.42, 0.6)) + rayon((2.8, 0.6), (4.95, 1.34))
    if legende:
        s += lab(2.6, -1.0, "on voit le livre parce qu’il renvoie vers l’œil\\\\une partie de la lumière qu’il reçoit", "legG", "north")
    return tikz(s)


FIGURES["c_voir"] = voir()


def lune_vue(rayons=True):
    s = soleil(0.0, 1.5, 0.5) + lune(3.5, 1.5) + oeil(6.3, 0.6)
    s += lab(0.0, 0.75, "Soleil :\\\\source primaire", "leg", "north") + lab(3.5, 1.05, "Lune :\\\\objet diffusant", "leg", "north")
    s += lab(6.3, 0.25, "observateur\\\\sur Terre", "leg", "north")
    if rayons:
        s += rayon((0.78, 1.5), (3.16, 1.5)) + rayon((3.8, 1.35), (5.95, 0.72))
    s += lab(3.2, -0.6, "(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["c_lune"] = lune_vue()


def cartons(x0, decale=False, rayon_=True, oeil_=True):
    s = ampoule(x0, 1.0)
    for k, x in enumerate((x0 + 1.5, x0 + 2.9, x0 + 4.3)):
        h = 1.0 + (0.5 if (decale and k == 1) else 0.0)
        s += f"\\fill[otInk!45] ({x - 0.06:.2f},-0.2) rectangle ({x + 0.06:.2f},{h - 0.12:.2f});\n"
        s += f"\\fill[otInk!45] ({x - 0.06:.2f},{h + 0.12:.2f}) rectangle ({x + 0.06:.2f},2.2);\n"
    if oeil_:
        s += oeil(x0 + 5.7, 1.0)
    if rayon_:
        s += rayon((x0 + 0.33, 1.0), (x0 + 2.84 if decale else x0 + 5.36, 1.0))
    return s


FIGURES["c_rayon"] = tikz(cartons(0.0), lab(2.9, -0.4, "trous alignés : la lumière passe\\\\en ligne droite jusqu’à l’œil", "legG", "north"))


def ombre(rayons=True, noms=True, S=(0.0, 1.2), C=(2.8, 1.2), r=0.55, xe=6.0):
    s = f"\\draw[otInk!75,line width=2pt] ({xe:.2f},-0.8) -- ({xe:.2f},3.2);\n"
    d = math.hypot(C[0] - S[0], C[1] - S[1])
    a = math.asin(r / d)
    L = math.sqrt(d * d - r * r)
    T = [(S[0] + L * math.cos(sg * a), S[1] + L * math.sin(sg * a)) for sg in (1, -1)]
    E = [(xe, S[1] + (xe - S[0]) * math.tan(sg * a)) for sg in (1, -1)]
    if rayons:
        s += (f"\\fill[otInk!12] ({T[0][0]:.3f},{T[0][1]:.3f}) -- ({E[0][0]:.3f},{E[0][1]:.3f}) -- ({E[1][0]:.3f},{E[1][1]:.3f}) -- "
              f"({T[1][0]:.3f},{T[1][1]:.3f}) -- cycle;\n")
        s += f"\\draw[black!80,line width=3.2pt] ({xe + 0.06:.2f},{E[1][1]:.3f}) -- ({xe + 0.06:.2f},{E[0][1]:.3f});\n"
    s += astre(C[0], C[1], r, "otOrange!45", "otInk!75")
    if rayons:
        ang = math.degrees(math.atan2(T[0][1] - C[1], T[0][0] - C[0]))
        s += f"\\fill[otInk!55] ({T[0][0]:.3f},{T[0][1]:.3f}) arc[start angle={ang:.2f},end angle={-ang:.2f},radius={r}] -- cycle;\n"
        s += f"\\draw[otInk!75,line width=0.7pt] ({C[0]:.3f},{C[1]:.3f}) circle ({r});\n"
        s += rayon((S[0] + 0.25 * math.cos(a), S[1] + 0.25 * math.sin(a)), E[0]) + rayon((S[0] + 0.25 * math.cos(a), S[1] - 0.25 * math.sin(a)), E[1])
    s += ampoule(S[0], S[1], True, 0.22)
    if noms:
        s += lab(S[0], S[1] - 0.6, "lampe", "leg", "north") + lab(C[0], C[1] - r - 0.15, "balle", "leg", "north")
        s += lab(xe, 3.25, "écran", "leg", "south")
    if rayons:
        s += lab(C[0] - 0.8, C[1] + r + 0.75, "ombre propre", "leg", "south")
        s += f"\\draw[otInk!60,line width=0.5pt] ({C[0] - 0.5:.2f},{C[1] + r + 0.72:.2f}) -- ({C[0] + 0.25:.2f},{C[1] + 0.2:.2f});\n"
        s += lab(xe + 0.25, S[1], "ombre\\\\portée", "leg", "west")
    return s


FIGURES["c_ombre"] = tikz(ombre())
VIT = [["milieu", "vitesse de la lumière"], ["vide, air", "environ $300~000$ km/s"], ["eau", "environ $225~000$ km/s"],
       ["verre", "environ $200~000$ km/s"]]
FIGURES["c_vitesses"] = tikz(tableau_fig(VIT, [2.2, 4.0]))
TRAJ = [["trajet de la lumière", "distance", "durée"], ["Lune – Terre", "$384~000$ km", "$1{,}3$ s"],
        ["Soleil – Terre", "$150$ millions\\\\de km", "$8$ min $20$ s"], ["Proxima – Terre", "$4{,}2$ a.l.", "$4{,}2$ ans"]]
FIGURES["c_trajets"] = tikz(tableau_fig(TRAJ, [3.2, 2.6, 2.2]))
FIGURES["c_annee"] = tikz(carte([("$1$ an $= 365 \\times 24 \\times 3~600$ s", "leg"), ("$1$ an $= 31~536~000$ s", "leg"),
                                 ("$d = 300~000 \\times 31~536~000$", "leg"), ("$1$ a.l. $\\approx 9{,}46 \\times 10^{12}$ km", "legV")],
                                titre="l’année-lumière (a.l.)", larg=6.0))


def spectre(noms=True, exemples=True, inconnus=False):
    s = "\\filldraw[fill=violet!14,draw=otInk!55,line width=0.6pt] (0,0) rectangle (1.6,0.6);\n"
    cols = ["violet!80", "blue!70", "cyan!70", "green!65", "yellow!85", "orange!85", "red!75"]
    for k, c in enumerate(cols):
        s += f"\\fill[{c}] ({1.6 + 0.6 * k:.2f},0) rectangle ({2.2 + 0.6 * k:.2f},0.6);\n"
    s += "\\draw[otInk!55,line width=0.6pt] (1.6,0) rectangle (5.8,0.6);\n"
    s += "\\filldraw[fill=red!12,draw=otInk!55,line width=0.6pt] (5.8,0) rectangle (7.4,0.6);\n"
    if noms:
        a, b = ("A", "B") if inconnus else ("ultraviolet\\\\(UV)", "infrarouge\\\\(IR)")
        s += lab(0.8, 0.7, a, "legN", "south") + lab(3.7, 0.7, "lumière visible", "legN", "south") + lab(6.6, 0.7, b, "legN", "south")
        s += lab(0.8, -0.12, "invisible", "legG", "north") + lab(3.7, -0.12, "visible", "legG", "north") + lab(6.6, -0.12, "invisible", "legG", "north")
    if exemples:
        s += lab(0.8, -0.6, "coups\\\\de soleil", "leg", "north") + lab(3.7, -0.6, "arc-en-ciel", "leg", "north")
        s += lab(6.6, -0.6, "télécommande,\\\\chaleur", "leg", "north")
    return tikz(s)


FIGURES["c_spectre"] = spectre()

# ###################################################################### EXERCICES
OBJ1 = [("Soleil", True), ("Lune", False), ("lampe\\\\allumée", True), ("livre", False), ("flamme\\\\de bougie", True), ("écran\\\\allumé", True)]


def objets1():
    s = ""
    for k, (nom, _) in enumerate(OBJ1):
        x, y = 2.7 * (k % 3), -2.5 * (k // 3)
        if nom == "Soleil":
            s += soleil(x, y + 0.5, 0.35)
        elif nom == "Lune":
            s += lune(x, y + 0.5, 0.38)
        elif nom.startswith("lampe"):
            s += ampoule(x, y + 0.6, True, 0.28)
        elif nom == "livre":
            s += livre(x, y + 0.2)
        elif nom.startswith("flamme"):
            s += bougie(x, y - 0.05)
        else:
            s += telephone(x, y)
        s += lab(x, y - 0.25, f"{k + 1}. {nom}", "leg", "north")
    return tikz(s)


FIGURES["en1_objets"] = objets1()
FIGURES["ex1_cor"] = tikz(tableau_fig([["sources primaires", "objets diffusants"], ["Soleil", "Lune"], ["lampe allumée", "livre"],
                                       ["flamme de bougie", ""], ["écran allumé", ""]], [3.4, 3.0], entete=True))
FIGURES["ex1_cor2"] = voir(legende=True)

FIGURES["en2_lune"] = lune_vue(rayons=False)
FIGURES["ex2_cor"] = lune_vue(rayons=True)


def chambre_noire():
    s = "\\filldraw[fill=otInk!75,draw=otInk!90,line width=0.8pt] (0,0) rectangle (5.0,2.4);\n"
    s += livre(1.3, 0.3) + oeil(3.9, 1.3)
    s += lab(2.5, -0.15, "pièce sans aucune lumière :\\\\le livre ne renvoie rien, on ne le voit pas", "legG", "north")
    return tikz(s)


FIGURES["ex2_cor2"] = chambre_noire()
FIGURES["en3_cartons"] = tikz(cartons(0.0, False, False, True), lab(2.9, -0.4, "montage A : trous alignés", "leg", "north"),
                              "\\begin{scope}[shift={(0,-3.4)}]\n", cartons(0.0, True, False, True),
                              lab(2.9, -0.4, "montage B : trou du milieu décalé", "leg", "north"), "\\end{scope}\n")
FIGURES["ex3_cor"] = tikz(cartons(0.0, False, True, True), lab(2.9, -0.4, "A : la lumière arrive à l’œil", "legV", "north"),
                          "\\begin{scope}[shift={(0,-3.4)}]\n", cartons(0.0, True, True, True),
                          lab(2.9, -0.4, "B : la lumière est arrêtée par le carton", "legR", "north"), "\\end{scope}\n")


def modele_rayon():
    s = rayon((0, 1.6), (3.0, 1.6)) + lab(1.5, 1.85, "rayon lumineux :\\\\droite fléchée", "leg", "south")
    s += ampoule(4.2, 1.0, True, 0.25)
    for dy in (-0.55, 0.0, 0.55):
        s += rayon((4.5, 1.0 + dy * 0.3), (6.7, 1.0 + dy * 2.0))
    s += lab(5.5, -0.4, "faisceau :\\\\ensemble de rayons", "leg", "north")
    return tikz(s)


FIGURES["ex3_cor2"] = modele_rayon()


def distances(cor=False):
    s = terre(0.0, 0.0) + lune(2.2, 0.0, 0.18) + soleil(6.8, 0.0, 0.6)
    s += cote_h(0.0, 2.2, -0.75, "$384~000$ km", "leg") + cote_h(0.0, 6.8, -1.6, "$150~000~000$ km", "leg")
    s += lab(0.0, 0.6, "Terre", "leg", "south") + lab(2.2, 0.3, "Lune", "leg", "south") + lab(6.8, 0.95, "Soleil", "leg", "south")
    s += lab(3.4, -2.25, "(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["en4_distances"] = distances()
FIGURES["ex4_cor"] = tikz(carte([("Lune : $t = 384~000 \\div 300~000 = 1{,}28$ s", "legV"),
                                 ("Soleil : $t = 150~000~000 \\div 300~000$", "leg"), ("$t = 500$ s $= 8$ min $20$ s", "legV")],
                                titre="$t = d \\div v$", larg=6.6))
FIGURES["ex4_cor2"] = tikz(tableau_fig([["astre", "distance", "durée"], ["Lune", "$384~000$ km", "$1{,}28$ s"],
                                        ["Soleil", "$150$ millions\\\\de km", "$500$ s"]], [1.8, 2.8, 1.8]))

FIGURES["en5_ombre"] = tikz(ombre(rayons=False))
FIGURES["ex5_cor"] = tikz(ombre())


def eclipse():
    s = soleil(0.0, 1.2, 0.8)
    s += lune(3.6, 1.2, 0.25) + terre(6.2, 1.2, 0.6)
    s += "\\fill[otInk!25] (3.6,1.45) -- (5.75,1.38) -- (5.75,1.02) -- (3.6,0.95) -- cycle;\n" + lune(3.6, 1.2, 0.25)
    s += lab(0.0, 0.1, "Soleil", "leg", "north") + lab(3.6, 0.8, "Lune", "leg", "north") + lab(6.2, 0.45, "Terre", "leg", "north")
    s += lab(3.1, -0.45, "éclipse de Soleil : l’ombre de la Lune\\\\tombe sur la Terre\\\\(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["ex5_cor2"] = eclipse()
FIGURES["en6_donnees"] = tikz(carte([("vitesse de la lumière : $300~000$ km/s", "leg"), ("$1$ an $= 365$ jours", "leg"),
                                     ("étoile Proxima du Centaure : $4{,}2$ a.l.", "leg")], titre="données", larg=6.4))
FIGURES["ex6_cor"] = tikz(tableau_fig([["durée", "en secondes"], ["$1$ heure", "$3~600$ s"], ["$1$ jour", "$86~400$ s"],
                                       ["$1$ an", "$31~536~000$ s"]], [2.4, 3.2]),
                          lab(2.8, -hauteur_tableau([["a"]] * 4) - 0.2, "$1$ a.l. $= 300~000 \\times 31~536~000 \\approx 9{,}46 \\times 10^{12}$ km", "legV", "north"))
FIGURES["ex6_cor2"] = tikz(carte([("$d = 4{,}2 \\times 9{,}46 \\times 10^{12}$ km", "leg"), ("$d \\approx 3{,}97 \\times 10^{13}$ km", "legV"),
                                  ("environ $40~000$ milliards de km", "legV")], titre="Proxima du Centaure", larg=6.0))

T7 = 2.56


def laser(cor=False):
    s = terre(0.0, 0.0, 0.6) + lune(6.2, 0.0, 0.3)
    s += lab(0.0, -0.75, "Terre", "leg", "north") + lab(6.2, -0.45, "Lune", "leg", "north")
    if cor:
        s += "\\draw[red!75!black,line width=1.0pt,-{Stealth[length=2.3mm]}] (0.62,0.15) -- (5.88,0.15);\n"
        s += "\\draw[red!75!black,line width=1.0pt,-{Stealth[length=2.3mm]}] (5.88,-0.15) -- (0.62,-0.15);\n"
        s += lab(3.25, 0.3, "aller : $384~000$ km", "legR", "south") + lab(3.25, -0.3, "retour : $384~000$ km", "legR", "north")
    else:
        s += "\\draw[red!75!black,line width=1.0pt,-{Stealth[length=2.3mm]}] (0.62,0.0) -- (5.88,0.0);\n"
        s += lab(3.25, 0.15, "faisceau laser", "legR", "south")
        s += lab(3.25, -1.25, "le retour est capté $2{,}56$ s après l’émission", "legG", "north")
    s += lab(3.1, -1.85 if not cor else -1.3, "(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["en7_laser"] = laser()
FIGURES["ex7_cor"] = laser(True)
FIGURES["ex7_cor2"] = tikz(carte([("aller-retour : $300~000 \\times 2{,}56 = 768~000$ km", "leg"),
                                  ("distance : $768~000 \\div 2 = 384~000$ km", "legV")], titre="Terre – Lune", larg=6.8))
ASTRES8 = [["astre", "distance à la Terre"], ["Soleil", "$8$ min $20$ s de lumière"], ["Sirius", "$8{,}6$ années-lumière"],
           ["galaxie d’Andromède", "$2{,}5$ millions d’a.l."]]
FIGURES["en8_astres"] = tikz(tableau_fig(ASTRES8, [3.9, 4.0]))
FIGURES["ex8_cor"] = tikz(tableau_fig([["astre", "la lumière reçue\\\\est partie il y a"], ["Soleil", "$8$ min $20$ s"], ["Sirius", "$8{,}6$ ans"],
                                       ["Andromède", "$2{,}5$ millions d’années"]], [2.4, 4.0]))


def frise8():
    s = "\\draw[otInk!75,line width=0.9pt,-{Stealth[length=2.3mm]}] (0,0) -- (7.0,0);\n"
    for x, t, txt, st in ((0.4, "$0$", "le Soleil\\\\s’éteindrait", "legR"), (5.2, "$8$ min $20$ s", "on le verrait\\\\s’éteindre", "legV")):
        s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},-0.12) -- ({x:.2f},0.12);\n"
        s += lab(x, 0.18, t, "leg", "south") + lab(x, -0.2, txt, st, "north")
    s += lab(7.05, 0, "temps", "legG", "west")
    return tikz(s)


FIGURES["ex8_cor2"] = frise8()
FIGURES["en9_spectre"] = spectre(noms=True, exemples=False, inconnus=True)
FIGURES["ex9_cor"] = spectre(noms=True, exemples=True)
FIGURES["ex9_cor2"] = tikz(tableau_fig([["rayonnement", "utilisations"], ["infrarouge", "télécommande,\\\\caméra thermique"],
                                        ["ultraviolet", "lampe de contrôle\\\\des billets"]], [2.6, 3.6]))

D10 = 225000000


def mars_fig(cor=False):
    s = terre(0.0, 0.0, 0.5) + mars(6.4, 0.0, 0.32)
    s += lab(0.0, -0.65, "Terre", "leg", "north") + lab(6.4, -0.45, "Mars", "leg", "north")
    s += "\\draw[otNavy,line width=1.0pt,dashed,-{Stealth[length=2.3mm]}] (0.55,0.0) -- (6.0,0.0);\n"
    s += lab(3.2, 0.15, "signal radio" if not cor else "$t = 225~000~000 \\div 300~000 = 750$ s", "legN" if not cor else "legV", "south")
    s += cote_h(0.0, 6.4, -1.25, "$225$ millions de km", "leg")
    s += lab(3.2, -1.9, "(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["en10_mars"] = mars_fig()
FIGURES["ex10_cor"] = mars_fig(True)


def frise10():
    s = "\\draw[otInk!75,line width=0.9pt,-{Stealth[length=2.3mm]}] (0,0) -- (7.0,0);\n"
    for x, t, txt, st in ((0.9, "$0$", "ordre envoyé\\\\depuis la Terre", "legN"), (3.6, "$12{,}5$ min", "ordre reçu\\\\par le robot", "legB"),
                          (6.3, "$25$ min", "image reçue\\\\sur Terre", "legV")):
        s += f"\\draw[otInk!80,line width=0.9pt] ({x:.2f},-0.12) -- ({x:.2f},0.12);\n"
        s += lab(x, 0.18, t, "leg", "south") + lab(x, -0.2, txt, st, "north")
    s += lab(7.05, 0, "temps", "legG", "west")
    return tikz(s)


FIGURES["ex10_cor2"] = frise10()
