# -*- coding: utf-8 -*-
"""Figures de la notion « Les molécules et les états de la matière » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : modèle particulaire (une bille = une molécule) ; dans un même dessin « avant / après », le NOMBRE de
molécules est le même (la vérification le recompte) ; solide : molécules rapprochées et ordonnées ; liquide :
rapprochées et désordonnées ; gaz : éloignées, désordonnées et très agitées ; glace : ordonnée mais plus « aérée »
que l'eau liquide (l'eau est une exception : son volume augmente en gelant) ; cire : le solide occupe moins de place
que le liquide (cas général). Courbes, masses, volumes et températures définis ici UNE fois et relus par
verif_533.py. Flèche rouge = il faut chauffer ; flèche bleue = il faut refroidir. Les énoncés ne portent pas la réponse.
"""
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
        s += (f"\\filldraw[fill=otInk!18,draw=otInk!75,line width=0.8pt] ({xa - 0.06:.2f},{y + haut:.2f}) .. controls ({x - 0.55:.2f},{y + haut + 0.32:.2f}) "
              f"and ({x + 0.55:.2f},{y + haut + 0.32:.2f}) .. ({xb + 0.06:.2f},{y + haut:.2f}) -- cycle;\n")
        s += f"\\filldraw[fill=black!70,draw=black!80,line width=0.5pt,rounded corners=1pt] ({x - 0.15:.2f},{y + haut + 0.24:.2f}) rectangle ({x + 0.15:.2f},{y + haut + 0.36:.2f});\n"
        if gouttes:
            for dx in (-0.75, -0.48, -0.2, 0.08, 0.36, 0.64):
                yy = y + haut - 0.07 + 0.2 * (1 - (dx / 0.95) ** 2) * 0.6
                s += f"\\fill[cyan!60!black] ({x + dx:.2f},{yy:.3f}) circle (0.045);\n"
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


# ###################################################################### COURS
# ---------------------------------------------------------------------- c_echelles : du verre d'eau aux molécules
def echelles():
    s = "\\fill[" + EAU + "] (0.04,0.04) -- (1.26,0.04) -- (1.37,1.5) -- (-0.07,1.5) -- cycle;\n"
    s += "\\draw[cyan!50!black,line width=0.6pt] (-0.07,1.5) -- (1.37,1.5);\n"
    s += "\\draw[verre,line width=1pt] (-0.15,2.0) -- (0,0) -- (1.3,0) -- (1.45,2.0);\n"
    s += "\\draw[otInk!85,line width=1.2pt] (0.65,0.75) circle (0.2);\n"
    cx, cy, RR = 3.75, 1.0, 1.2
    s += f"\\draw[otMuted,line width=0.5pt,dashed] (0.65,0.95) -- ({cx - 0.15:.2f},{cy + RR - 0.01:.2f});\n"
    s += f"\\draw[otMuted,line width=0.5pt,dashed] (0.65,0.55) -- ({cx - 0.15:.2f},{cy - RR + 0.01:.2f});\n"
    s += f"\\fill[white] ({cx},{cy}) circle ({RR});\n"
    pts = zoom_liquide(cx, cy, RR, 7)
    s += f"\\fill[{EAU}] ({cx},{cy}) circle ({RR});\n" + billes(pts)
    s += f"\\draw[otInk!85,line width=1.2pt] ({cx},{cy}) circle ({RR});\n"
    xm, ym = max(pts, key=lambda p: p[0] + 0.3 * p[1])
    s += f"\\draw[rappel] ({xm + R:.2f},{ym:.2f}) -- (5.3,{ym + 0.55:.2f});\n\\node[leg,anchor=west] at (5.32,{ym + 0.55:.2f}) {{une molécule\\\\d’eau}};\n"
    s += "\\node[leg,anchor=north] at (0.65,-0.08) {échelle macroscopique :\\\\ce que l’on voit};\n"
    s += f"\\node[leg,anchor=north] at ({cx},{cy - RR - 0.08:.2f}) {{échelle microscopique :\\\\le modèle}};\n"
    return tikz(s)


FIGURES["c_echelles"] = echelles()


# ---------------------------------------------------------------------- c_modele : les trois états
def modele_cours():
    s = ""
    for k, (etat, titre) in enumerate((("solide", "solide :\\\\rapprochées,\\\\ordonnées, elles\\\\vibrent sur place"),
                                       ("liquide", "liquide :\\\\rapprochées,\\\\en désordre,\\\\elles glissent"),
                                       ("gaz", "gaz :\\\\éloignées,\\\\en désordre,\\\\très agitées"))):
        code, _ = etat_boite(2.75 * k, etat, graine=4, agitation=True)
        s += code + f"\\node[leg,anchor=north] at ({2.75 * k + 0.95:.2f},-0.08) {{{titre}}};\n"
    return tikz(s)


FIGURES["c_modele"] = modele_cours()


# ---------------------------------------------------------------------- seringue
def air_seringue(n, x, y, vol, vol_max, L, graine, rs):
    """Molécules d'air : tirées une fois dans la seringue pleine (vol_max), puis rapprochées vers l'embout quand le
    piston descend à vol (abscisses multipliées par vol / vol_max) : avant et après, ce sont les MÊMES molécules."""
    for g in range(graine, graine + 500):
        base = disperse(n, x + 0.02, y + 0.02, x + vol_max * L / vol_max - 0.02, y + 0.68, g, dmin=0.3, r=rs)
        k = vol / vol_max
        pts = [(x + 0.02 + rs + 0.03 + (px - x - 0.02 - rs - 0.03) * k, py) for px, py in base]
        if all(math.hypot(a[0] - b[0], a[1] - b[1]) >= 2 * rs + 0.03 for i, a in enumerate(pts) for b in pts[i + 1:]):
            return pts
    raise AssertionError("aucune répartition possible")


def seringue(x, y, vol, contenu="air", n=8, graine=1, vol_max=60, L=2.4, pousse=False, legende=None, col_leg="leg"):
    """Seringue horizontale bouchée (embout à gauche) ; piston à vol mL ; renvoie (code, nombre de molécules)."""
    k = L / vol_max
    xp = x + vol * k
    s = ""
    if contenu == "eau":
        s += f"\\fill[{EAU}] ({x + 0.03:.2f},{y + 0.04:.2f}) rectangle ({xp:.3f},{y + 0.66:.2f});\n"
    rs = 0.1                                       # molécules plus petites dans la seringue (même dessin partout)
    if contenu == "air":
        pts = air_seringue(n, x, y, vol, vol_max, L, graine, rs)
    else:
        pts = desordonne(n, x + 0.02, y + 0.02, xp - x - 0.04, graine, r=rs, ymax=y + 0.68, essais=60, ecart=1.02)
    s += billes(pts, rs)
    s += f"\\draw[otInk!75,line width=0.8pt] ({x:.2f},{y:.2f}) rectangle ({x + L + 0.15:.2f},{y + 0.7:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({x + L + 0.15:.2f},{y - 0.15:.2f}) -- ({x + L + 0.15:.2f},{y + 0.85:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({x:.2f},{y + 0.27:.2f}) -- ({x - 0.25:.2f},{y + 0.3:.2f}) -- ({x - 0.25:.2f},{y + 0.4:.2f}) -- ({x:.2f},{y + 0.43:.2f});\n"
    s += f"\\filldraw[fill=black!70,draw=black!80,line width=0.5pt,rounded corners=1pt] ({x - 0.45:.2f},{y + 0.22:.2f}) rectangle ({x - 0.25:.2f},{y + 0.48:.2f});\n"
    for v in range(10, vol_max + 1, 10):
        s += f"\\draw[otInk!70,line width=0.45pt] ({x + v * k:.3f},{y + 0.7:.2f}) -- ({x + v * k:.3f},{y + 0.58:.2f});\n"
    for v in (0, 30, 60):
        s += f"\\node[legP,anchor=south] at ({x + v * k:.3f},{y + 0.72:.2f}) {{{v}}};\n"
    s += f"\\node[legP,anchor=south west] at ({x + L + 0.2:.2f},{y + 0.72:.2f}) {{mL}};\n"
    s += f"\\filldraw[fill=black!65,draw=black!80,line width=0.5pt] ({xp:.3f},{y + 0.04:.2f}) rectangle ({xp + 0.12:.3f},{y + 0.66:.2f});\n"
    s += f"\\draw[otInk!75,line width=2.2pt] ({xp + 0.12:.3f},{y + 0.35:.2f}) -- ({x + L + 0.95:.3f},{y + 0.35:.2f});\n"
    s += f"\\draw[otInk!75,line width=1.4pt] ({x + L + 0.95:.3f},{y + 0.02:.2f}) -- ({x + L + 0.95:.3f},{y + 0.68:.2f});\n"
    if pousse:
        s += f"\\draw[otOrange!85!black,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({x + L + 1.75:.2f},{y + 0.35:.2f}) -- ({x + L + 1.08:.2f},{y + 0.35:.2f});\n"
    if legende:
        s += f"\\node[{col_leg},anchor=west] at ({x + L + 1.85:.2f},{y + 0.35:.2f}) {{{legende}}};\n"
    return s, len(pts)


N_EAU_SER = 26                                      # molécules d'eau dessinées dans une seringue de 60 mL


def compression_cours():
    a, na = seringue(0.5, 3.0, 60, "air", 8, graine=2, legende="air : $60$ mL")
    b, nb = seringue(0.5, 1.6, 30, "air", 8, graine=2, pousse=True, legende="on pousse :\\\\air : $30$ mL")
    c, nc = seringue(0.5, 0.2, 60, "eau", N_EAU_SER, graine=3, pousse=True, legende="eau : le piston\\\\ne s’enfonce pas")
    COMPTES["c_compression"] = (na, nb)
    return tikz(a, b, c, "\\node[legN,anchor=east] at (-0.1,3.35) {avant};\n\\node[legN,anchor=east] at (-0.1,1.95) {après};\n")


FIGURES["c_compression"] = compression_cours()


# ---------------------------------------------------------------------- c_agitation : colorant dans l'eau froide / chaude
def agitation():
    s = becher(0.8, 2.3, [(1.3, EAU)], larg=1.5, haut=1.7)
    s += "\\fill[violet!55,opacity=0.85] (0.8,2.42) ellipse (0.33 and 0.11);\n\\fill[violet!30,opacity=0.8] (0.8,2.58) ellipse (0.22 and 0.12);\n"
    s += becher(3.6, 2.3, [(1.3, "violet!22")], larg=1.5, haut=1.7)
    s += "\\node[leg,anchor=south] at (0.8,4.05) {eau froide ($10$ °C)};\n\\node[leg,anchor=south] at (3.6,4.05) {eau chaude ($60$ °C)};\n"
    s += "\\node[legG,anchor=north] at (0.8,2.22) {colorant resté au fond};\n\\node[legG,anchor=north] at (3.6,2.22) {colorant réparti partout};\n"
    # modèles : flèches courtes (peu agitées) / longues (très agitées)
    for x0, lg, titre in ((0.05, 0.13, "molécules peu agitées"), (2.85, 0.32, "molécules très agitées")):
        pts = desordonne(13, x0, 0.0, 1.5, 11 if lg < 0.2 else 12)
        s += boite(x0, 0.0, 1.5, 1.2) + billes(pts) + fleches_agitation(pts[::2], longueur=lg, graine=5)
        s += f"\\node[leg,anchor=north] at ({x0 + 0.75:.2f},-0.08) {{{titre}}};\n"
    return tikz(s)


FIGURES["c_agitation"] = agitation()

FIGURES["c_changements"] = triangle()


# ---------------------------------------------------------------------- c_masse : fusion dans un flacon fermé
M_FLACON_C, M_GLACE_C = 54.3, 20.0
M_TOTAL_C = round(M_FLACON_C + M_GLACE_C, 1)


def masse_fusion(avant, apres, col_ap="otInk", n=9, modeles=True):
    s = flacon(0, 0.63, "glace") + balance(0, 0, avant, "avant : glaçon")
    s += flacon(3.6, 0.63, "eau") + balance(3.6, 0, apres, "après : eau liquide", col_ap)
    s += "\\draw[flR] (1.25,1.3) -- (2.35,1.3);\n\\node[legR,anchor=south] at (1.8,1.38) {fusion};\n"
    if modeles:
        p1 = ordonne(n, -0.29, -1.6, 3)
        p2 = desordonne(n, 2.9, -1.83, 1.4, 21)
        s += boite(-0.7, -1.83, 1.4, 1.05) + billes(p1) + boite(2.9, -1.83, 1.4, 1.05) + billes(p2)
        s += f"\\node[leg,anchor=north] at (0,-1.9) {{{len(p1)} molécules}};\n\\node[leg,anchor=north] at (3.6,-1.9) {{{len(p2)} molécules}};\n"
        COMPTES.setdefault("masse_fusion", (len(p1), len(p2)))
    return tikz(s)


FIGURES["c_masse"] = masse_fusion(f"${fr(M_TOTAL_C)}$ g", f"${fr(M_TOTAL_C)}$ g")


# ---------------------------------------------------------------------- c_volume : l'eau gonfle en gelant
F_GLACE = 1.09                       # 1 mL d'eau liquide donne 1,09 mL de glace


def tube(x, y, niveau, contenu, h=2.6, w=0.62):
    s = ""
    if contenu == "eau":
        s += f"\\fill[{EAU}] ({x - w / 2 + 0.04:.2f},{y + 0.04:.2f}) rectangle ({x + w / 2 - 0.04:.2f},{y + niveau:.3f});\n"
    else:
        s += f"\\fill[cyan!9] ({x - w / 2 + 0.04:.2f},{y + 0.04:.2f}) rectangle ({x + w / 2 - 0.04:.2f},{y + niveau:.3f});\n"
        for dy in (0.3, 0.7, 1.1, 1.45):
            s += f"\\draw[white,line width=1pt] ({x - 0.15:.2f},{y + dy:.2f}) -- ({x + 0.12:.2f},{y + dy + 0.12:.2f});\n"
    s += f"\\draw[cyan!50!black,line width=0.6pt] ({x - w / 2 + 0.04:.2f},{y + niveau:.3f}) -- ({x + w / 2 - 0.04:.2f},{y + niveau:.3f});\n"
    s += f"\\draw[verre] ({x - w / 2:.2f},{y + h:.2f}) -- ({x - w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y + h:.2f});\n"
    return s


def volume_cours():
    n0, yt, xa, xb = 1.6, 2.6, 0.8, 4.2
    s = tube(xa, yt, n0, "eau") + tube(xb, yt, n0 * F_GLACE, "glace")
    s += f"\\draw[otOrange!85!black,line width=0.7pt,dashed] ({xa - 0.55:.2f},{yt + n0:.2f}) -- ({xb + 0.55:.2f},{yt + n0:.2f});\n"
    s += f"\\node[legO,anchor=east] at ({xa - 0.6:.2f},{yt + n0:.2f}) {{repère}};\n"
    s += f"\\draw[flB] ({xa + 0.5:.2f},{yt + 2.2:.2f}) -- ({xb - 0.5:.2f},{yt + 2.2:.2f});\n\\node[legB,anchor=south] at ({(xa + xb) / 2:.2f},{yt + 2.28:.2f}) {{solidification}};\n"
    s += f"\\node[leg,anchor=north] at ({xa},{yt - 0.08:.2f}) {{eau liquide}};\n\\node[leg,anchor=north] at ({xb},{yt - 0.08:.2f}) {{glace : le niveau\\\\dépasse le repère}};\n"
    p1 = desordonne(12, xa - 0.75, 0.0, 1.5, 31)
    p2 = [(xb - 0.5 + 0.33 * (k % 4) + (0.0 if (k // 4) % 2 == 0 else 0.0), 0.17 + 0.33 * (k // 4)) for k in range(12)]
    s += boite(xa - 0.75, 0.0, 1.5, 1.25) + billes(p1)
    s += boite(xb - 0.75, 0.0, 1.5, 1.25) + billes(p2)
    s += f"\\node[leg,anchor=north] at ({xa},-0.08) {{$12$ molécules :\\\\serrées,\\\\en désordre}};\n"
    s += f"\\node[leg,anchor=north] at ({xb},-0.08) {{les mêmes $12$ :\\\\ordonnées, un peu\\\\plus espacées}};\n"
    COMPTES["c_volume"] = (len(p1), len(p2))
    return tikz(s)


FIGURES["c_volume"] = volume_cours()


# ---------------------------------------------------------------------- c_purmelange
def pur_melange():
    s = ""
    pts = desordonne(21, 0.0, 0.0, 1.9, 41)
    s += boite(0.0) + billes(pts)
    rnd = random.Random(8)
    autres = desordonne(21, 3.05, 0.0, 1.9, 42)
    idx = [3, 9, 16]
    s += boite(3.05) + billes([p for k, p in enumerate(autres) if k not in idx])
    s += billes([autres[k] for k in idx], r=0.16, col=SUCRE)
    s += "\\node[leg,anchor=north] at (0.95,-0.08) {eau pure :\\\\une seule sorte\\\\de molécules};\n"
    s += "\\node[leg,anchor=north] at (4.0,-0.08) {eau sucrée (mélange) :\\\\deux sortes\\\\de molécules};\n"
    s += bille(5.55, 1.5) + "\\node[leg,anchor=west] at (5.72,1.5) {molécule\\\\d’eau};\n"
    s += bille(5.55, 0.6, 0.16, SUCRE) + "\\node[leg,anchor=west] at (5.75,0.6) {molécule\\\\de sucre};\n"
    return tikz(s)


FIGURES["c_purmelange"] = pur_melange()


# ---------------------------------------------------------------------- c_palier
C_PURE = [(0, 18), (4, 0), (13, 0), (17, -8)]
C_SALEE = [(0, 18), (5, -5), (14, -10), (17, -14)]
FIGURES["c_palier"] = courbe(
    [(C_PURE, "blue!65!black", "1.3pt"), (C_SALEE, "otOrange!85!black", "1.3pt")], 17, -16, 20, "0,2,...,16", "-15,-10,...,20",
    extra=("\\node[legB,anchor=south] at (axis cs:8.5,0.8) {palier à $0$ °C};\n"
           "\\draw[blue!65!black,line width=1.3pt] (axis cs:0.5,-26) -- (axis cs:2,-26);\n"
           "\\node[legB,anchor=west] at (axis cs:2.2,-26) {eau pure};\n"
           "\\draw[otOrange!85!black,line width=1.3pt] (axis cs:8.5,-26) -- (axis cs:10,-26);\n"
           "\\node[legO,anchor=west] at (axis cs:10.2,-26) {eau salée};\n"))


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : une goutte d'eau à la loupe
N_GOUTTE, POP, TAILLE = 1.7e21, 8e9, 3e-10        # molécules dans une goutte, habitants, taille d'une molécule (m)
V_GOUTTE = 0.05                                    # mL


def goutte(cor=False):
    s = "\\fill[" + EAU + "] (-0.08,0.95) rectangle (0.08,1.55);\n"
    s += "\\draw[verre] (-0.1,2.5) -- (-0.1,1.05) -- (-0.03,0.85) -- (0.03,0.85) -- (0.1,1.05) -- (0.1,2.5);\n"
    s += "\\filldraw[fill=red!55!black,draw=red!35!black,line width=0.6pt] (-0.17,2.5) rectangle (0.17,2.62);\n"
    s += "\\filldraw[fill=red!55!black,draw=red!35!black,line width=0.6pt] (0,3.0) ellipse (0.2 and 0.4);\n"
    s += "\\filldraw[fill=" + EAU + ",draw=cyan!50!black,line width=0.6pt] (0,0.62) .. controls (0.1,0.5) and (0.13,0.35) .. (0,0.3) .. controls (-0.13,0.35) and (-0.1,0.5) .. (0,0.62);\n"
    s += "\\draw[rappel] (-0.12,2.0) -- (-0.6,2.0);\n\\node[leg,anchor=east] at (-0.62,2.0) {compte-gouttes};\n"
    s += f"\\draw[rappel] (-0.12,0.42) -- (-0.6,0.42);\n\\node[leg,anchor=east] at (-0.62,0.42) {{une goutte :\\\\${fr(V_GOUTTE, 2)}$ mL}};\n"
    cx, cy, RR = 2.4, 1.2, 1.05
    s += f"\\draw[otMuted,line width=0.5pt,dashed] (0.12,0.5) -- ({cx - 0.2:.2f},{cy + RR - 0.02:.2f});\n"
    s += f"\\draw[otMuted,line width=0.5pt,dashed] (0.05,0.33) -- ({cx - 0.2:.2f},{cy - RR + 0.02:.2f});\n"
    pts = zoom_liquide(cx, cy, RR, 3)
    s += f"\\fill[{EAU}] ({cx},{cy}) circle ({RR});\n" + billes(pts) + f"\\draw[otInk!85,line width=1.2pt] ({cx},{cy}) circle ({RR});\n"
    s += f"\\node[leg,anchor=north] at ({cx},{cy - RR - 0.08:.2f}) {{zoom très fort\\\\(modèle)}};\n"
    return tikz(s)


FIGURES["en1_goutte"] = goutte()


def rangee_1mm():
    s = ""
    xs = [0.0, 0.36, 0.72, 1.08, 1.44]
    s += billes([(x, 0) for x in xs], r=0.18)
    s += "\\node[leg] at (2.3,0) {$\\dots$};\n"
    xs2 = [3.16, 3.52, 3.88]
    s += billes([(x, 0) for x in xs2], r=0.18)
    s += "\\draw[otNavy,line width=0.8pt,decorate,decoration={brace,amplitude=5pt}] (-0.18,0.3) -- (4.06,0.3);\n"
    s += f"\\node[legN,anchor=south] at (1.94,0.48) {{environ $3$ millions de molécules}};\n"
    s += "\\draw[otGreenDark,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (-0.18,-0.45) -- (4.06,-0.45);\n"
    s += "\\node[legV,anchor=north] at (1.94,-0.52) {$1$ mm};\n"
    s += "\\node[legG,anchor=north] at (1.94,-1.0) {(dessin non à l’échelle)};\n"
    return tikz(s)


FIGURES["ex1_cor"] = rangee_1mm()


def liquide_annote():
    pts = desordonne(21, 0.0, 0.0, 1.9, 51)
    s = boite(0.0) + billes(pts)
    xh, yh = max(pts, key=lambda p: p[1] - 0.2 * abs(p[0] - 1.4))
    s += "\\draw[rappel] (1.7,0.3) -- (2.35,0.3);\n\\node[leg,anchor=west] at (2.37,0.3) {molécules au contact};\n"
    s += "\\draw[rappel] (1.6,0.65) -- (2.35,0.95);\n\\node[leg,anchor=west] at (2.37,0.95) {disposées en désordre};\n"
    s += f"\\draw[rappel] ({xh + R:.2f},{yh + 0.05:.2f}) -- (2.35,1.75);\n\\node[leg,anchor=west] at (2.37,1.75) {{elles glissent les unes\\\\sur les autres}};\n"
    return tikz(s)


FIGURES["ex1_cor2"] = liquide_annote()


# ---------------------------------------------------------------------- ex2 : les changements d'état dans la cuisine
def vignette(i, x, y, titre, col="leg"):
    s = f"\\draw[cadre] ({x:.2f},{y:.2f}) rectangle ({x + 2.7:.2f},{y + 2.3:.2f});\n"
    cx = x + 1.35
    if i == 1:
        s += soleil(x + 2.2, y + 1.85, 0.2)
        s += f"\\fill[{EAU}] ({cx - 0.52:.2f},{y + 0.32:.2f}) -- ({cx + 0.52:.2f},{y + 0.32:.2f}) -- ({cx + 0.58:.2f},{y + 1.15:.2f}) -- ({cx - 0.58:.2f},{y + 1.15:.2f}) -- cycle;\n"
        s += f"\\filldraw[fill=cyan!8,draw=cyan!50!black,line width=0.6pt,rounded corners=1.5pt,rotate around={{12:({cx:.2f},{y + 1.15:.2f})}}] ({cx - 0.25:.2f},{y + 0.92:.2f}) rectangle ({cx + 0.22:.2f},{y + 1.38:.2f});\n"
        s += f"\\draw[cyan!50!black,line width=0.6pt] ({cx - 0.58:.2f},{y + 1.15:.2f}) -- ({cx + 0.58:.2f},{y + 1.15:.2f});\n"
        s += f"\\draw[verre,line width=1pt] ({cx - 0.66:.2f},{y + 1.6:.2f}) -- ({cx - 0.55:.2f},{y + 0.28:.2f}) -- ({cx + 0.55:.2f},{y + 0.28:.2f}) -- ({cx + 0.66:.2f},{y + 1.6:.2f});\n"
    elif i == 2:
        s += casserole(cx - 0.4, y + 0.55, larg=1.45, haut=0.8, eau=0.5, couvercle=True, gouttes=True, manche=0.7)
    elif i == 3:
        s += casserole(cx - 0.4, y + 0.55, larg=1.45, haut=0.75, eau=0.6, bulles=True, manche=0.7) + fumee(cx - 0.4, y + 1.55, 1.0, 0.6)
    else:
        s += f"\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.7pt] ({cx - 0.95:.2f},{y + 0.35:.2f}) rectangle ({cx + 0.55:.2f},{y + 0.95:.2f});\n"
        for k in range(4):
            xx = cx - 0.9 + 0.36 * k
            s += f"\\fill[{EAU}] ({xx + 0.03:.2f},{y + 0.4:.2f}) rectangle ({xx + 0.3:.2f},{y + 0.85:.2f});\n"
            s += f"\\draw[otInk!60,line width=0.5pt] ({xx:.2f},{y + 0.35:.2f}) rectangle ({xx + 0.33:.2f},{y + 0.9:.2f});\n"
        s += flocon(cx + 0.85, y + 1.6, 0.25) + f"\\node[legB,anchor=west] at ({cx - 1.0:.2f},{y + 1.6:.2f}) {{$-18$ °C}};\n"
    s += f"\\node[{col},anchor=north] at ({cx:.2f},{y - 0.06:.2f}) {{{titre}}};\n"
    return s


TITRES2 = ["1. glaçon au soleil", "2. couvercle chaud", "3. eau qui bout", "4. bac au congélateur"]
REP2 = ["1. fusion", "2. liquéfaction", "3. vaporisation", "4. solidification"]


def cuisine(cor=False):
    t = REP2 if cor else TITRES2
    col = "legV" if cor else "leg"
    return tikz(vignette(1, 0, 3.0, t[0], col), vignette(2, 3.0, 3.0, t[1], col),
                 vignette(3, 0, 0, t[2], col), vignette(4, 3.0, 0, t[3], col))


FIGURES["en2_cuisine"] = cuisine()
FIGURES["ex2_cor"] = cuisine(cor=True)
FIGURES["ex2_cor2"] = triangle(surligne={"fusion", "liquéfaction", "vaporisation", "solidification"},
                               reperes={"fusion": "1", "liquéfaction": "2", "vaporisation": "3", "solidification": "4"})


# ---------------------------------------------------------------------- ex3 : la seringue bouchée
V3_AV, V3_AP, N3 = 60, 30, 8


def seringues3():
    a, _ = seringue(0.5, 1.5, V3_AV, "air", N3, graine=6, pousse=True, legende="seringue A :\\\\air")
    b, _ = seringue(0.5, 0.0, V3_AV, "eau", N_EAU_SER, graine=7, pousse=True, legende="seringue B :\\\\eau")
    return tikz(a, b)


FIGURES["en3_seringues"] = seringues3()


def air3():
    a, na = seringue(0.5, 1.5, V3_AV, "air", N3, graine=6, legende="avant : $60$ mL,\\\\$8$ molécules", col_leg="legN")
    b, nb = seringue(0.5, 0.0, V3_AP, "air", N3, graine=6, pousse=True, legende="après : $30$ mL,\\\\les mêmes $8$ molécules", col_leg="legV")
    COMPTES["ex3_cor"] = (na, nb)
    return tikz(a, b)


FIGURES["ex3_cor"] = air3()


def eau3():
    b, nb = seringue(0.5, 0.0, V3_AV, "eau", N_EAU_SER, graine=7, pousse=True)
    b += "\\node[legV,anchor=north] at (1.7,-0.1) {molécules déjà au contact :\\\\impossible de les rapprocher};\n"
    return tikz(b)


FIGURES["ex3_cor2"] = eau3()


# ---------------------------------------------------------------------- ex4 : la cire de bougie
M4, V4_L, V4_S = 46.0, 59, 51
K4 = 0.022                                         # cm de hauteur par mL dans le pot


def pot(x, y, etat, cote=None):
    s = ""
    hl = V4_L * K4 if etat == "liquide" else V4_S * K4
    if etat == "liquide":
        s += f"\\fill[{CIRE_L}] ({x - 0.6:.2f},{y + 0.04:.2f}) rectangle ({x + 0.6:.2f},{y + hl:.3f});\n"
        s += f"\\draw[otOrange!70!black,line width=0.6pt] ({x - 0.6:.2f},{y + hl:.3f}) -- ({x + 0.6:.2f},{y + hl:.3f});\n"
    else:
        creux = hl - 0.28
        s += (f"\\fill[{CIRE_S}] ({x - 0.6:.2f},{y + 0.04:.2f}) -- ({x + 0.6:.2f},{y + 0.04:.2f}) -- ({x + 0.6:.2f},{y + hl:.3f}) "
              f".. controls ({x + 0.25:.2f},{y + hl:.3f}) and ({x + 0.2:.2f},{y + creux:.3f}) .. ({x:.2f},{y + creux:.3f}) "
              f".. controls ({x - 0.2:.2f},{y + creux:.3f}) and ({x - 0.25:.2f},{y + hl:.3f}) .. ({x - 0.6:.2f},{y + hl:.3f}) -- cycle;\n")
    s += f"\\draw[black!75,line width=1pt] ({x:.2f},{y + 0.06:.2f}) -- ({x:.2f},{y + 1.75:.2f});\n"
    s += f"\\draw[verre,line width=1pt] ({x - 0.65:.2f},{y + 1.6:.2f}) -- ({x - 0.65:.2f},{y:.2f}) -- ({x + 0.65:.2f},{y:.2f}) -- ({x + 0.65:.2f},{y + 1.6:.2f});\n"
    if cote:
        s += f"\\draw[rappel] ({x + 0.68:.2f},{y + hl:.3f}) -- ({x + 0.95:.2f},{y + hl:.3f});\n\\node[legV,anchor=west] at ({x + 0.97:.2f},{y + hl:.3f}) {{{cote}}};\n"
    return s


def cire(cor=False):
    s = pot(0, 0.68, "liquide", "$59$ mL" if cor else None) + balance(0, 0, f"${fr(M4)}$ g", "cire liquide")
    s += pot(3.4, 0.68, "solide", "$51$ mL" if cor else None) + balance(3.4, 0, f"${fr(M4)}$ g" if cor else "? g", "cire solide",
                                                                           "otGreenDark" if cor else "otInk")
    s += "\\draw[flB] (1.05,2.75) -- (2.35,2.75);\n\\node[legB,anchor=south] at (1.7,2.83) {refroidissement};\n"
    s += "\\node[legG,anchor=south] at (0,2.5) {mèche};\n" if not cor else ""
    return tikz(s)


FIGURES["en4_cire"] = cire()
FIGURES["ex4_cor"] = cire(cor=True)


def modeles_cire():
    p1 = desordonne(12, 0.0, 0.0, 1.6, 61, ecart=1.22)
    p2 = ordonne(12, 2.85 + 0.37, 0.15, 4, 0.27)
    s = boite(0.0, 0.0, 1.6, 1.4) + billes(p1) + boite(2.85, 0.0, 1.6, 1.4) + billes(p2)
    s += "\\draw[flB] (1.75,0.7) -- (2.7,0.7);\n"
    s += f"\\node[leg,anchor=north] at (0.8,-0.08) {{liquide :\\\\{len(p1)} molécules\\\\en désordre}};\n"
    s += f"\\node[leg,anchor=north] at (3.65,-0.08) {{solide :\\\\les mêmes {len(p2)},\\\\ordonnées et serrées}};\n"
    COMPTES["ex4_cor2"] = (len(p1), len(p2))
    return tikz(s)


FIGURES["ex4_cor2"] = modeles_cire()


# ---------------------------------------------------------------------- ex5 : la fusion de la glace
C5 = [(0, -16), (4, 0), (12, 0), (18, 12)]
T5_A, T5_B = 4, 12
FIGURES["en5_courbe"] = courbe([(C5, "red!70!black", "1.3pt")], 18, -20, 16, "0,2,...,18", "-20,-15,...,15")
FIGURES["ex5_cor"] = courbe(
    [(C5, "red!70!black", "1.3pt")], 18, -20, 16, "0,2,...,18", "-20,-15,...,15",
    extra=("\\node[legB,anchor=west] at (axis cs:2.3,-14) {solide};\n"
           "\\node[legV,anchor=north] at (axis cs:8.4,-1.5) {solide + liquide :\\\\palier de fusion};\n"
           "\\node[legR,anchor=east] at (axis cs:15.4,9) {liquide};\n"
           "\\draw[otGreenDark,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:4,4) -- (axis cs:12,4);\n"
           "\\node[legV,anchor=south] at (axis cs:8,4) {$8$ min};\n"))


def trois_instants():
    s = ""
    pa = ordonne(16, 0.25, 0.15, 5, 0.29)[:15]
    s += boite(0.0, 0.0, 1.6, 1.3) + billes(pa)
    pb1 = ordonne(8, 3.0, 0.15, 3, 0.29)
    pb2 = [(3.9, 0.16), (4.18, 0.17), (3.92, 0.44), (4.2, 0.47), (3.82, 0.92), (3.53, 1.0), (4.15, 0.78)]
    sans_chevauchement(pb1 + pb2)
    s += boite(2.85, 0.0, 1.6, 1.3) + billes(pb1) + billes(pb2)
    pc = desordonne(15, 5.7, 0.0, 1.6, 71)
    s += boite(5.7, 0.0, 1.6, 1.3) + billes(pc)
    s += "\\node[leg,anchor=north] at (0.8,-0.08) {$t = 2$ min :\\\\solide};\n"
    s += "\\node[leg,anchor=north] at (3.65,-0.08) {$t = 8$ min :\\\\solide + liquide};\n"
    s += "\\node[leg,anchor=north] at (6.5,-0.08) {$t = 16$ min :\\\\liquide};\n"
    COMPTES["ex5_cor2"] = (len(pa), len(pb1) + len(pb2), len(pc))
    return tikz(s)


FIGURES["ex5_cor2"] = trois_instants()


# ---------------------------------------------------------------------- ex6 : identifier un liquide inconnu
C6 = [(0, 20), (3, 6.5), (11, 6.5), (15, -2)]
TABLE6 = {"eau": (0, 100), "cyclohexane": (6.5, 81), "acide acétique": (17, 118), "éthanol": (-114, 78)}
FIGURES["en6_courbe"] = courbe([(C6, "blue!65!black", "1.3pt")], 16, -4, 22, "0,2,...,16", "0,5,...,20")
FIGURES["ex6_cor"] = courbe(
    [(C6, "blue!65!black", "1.3pt")], 16, -4, 22, "0,2,...,16", "0,5,...,20",
    extra=("\\draw[otGreenDark,line width=0.7pt,dashed] (axis cs:0,6.5) -- (axis cs:3,6.5);\n"
           "\\node[legV,anchor=south] at (axis cs:7,7.2) {palier à $6{,}5$ °C};\n"
           "\\node[legB,anchor=west] at (axis cs:1.6,15) {liquide};\n"
           "\\draw[rappel] (axis cs:12.3,1.6) -- (axis cs:13.9,0.4);\n"
           "\\node[legB,anchor=north east] at (axis cs:12.4,2.6) {solide};\n"))


def echelle_acide():
    s = "\\draw[otInk!70,line width=0.7pt] (0,0) -- (0,4.4);\n"
    k = 0.12
    y17 = (17 + 10) * k
    s += f"\\fill[cyan!15] (0.05,0) rectangle (0.6,{y17:.2f});\n\\fill[otOrange!18] (0.05,{y17:.2f}) rectangle (0.6,4.4);\n"
    for t in (-10, 0, 10, 20, 26):
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.1,{(t + 10) * k:.2f}) -- (0,{(t + 10) * k:.2f});\n\\node[legP,anchor=east] at (-0.12,{(t + 10) * k:.2f}) {{${t}$ °C}};\n"
    s += f"\\draw[otNavy,line width=1pt] (-0.1,{y17:.2f}) -- (0.7,{y17:.2f});\n\\node[legN,anchor=west] at (0.75,{y17:.2f}) {{$17$ °C : fusion ou solidification}};\n"
    s += f"\\node[legB,anchor=west] at (0.75,{(5 + 10) * k:.2f}) {{solide en dessous de $17$ °C}};\n"
    s += f"\\node[legO,anchor=west] at (0.75,{(23 + 10) * k:.2f}) {{liquide au-dessus de $17$ °C}};\n"
    y15 = (15 + 10) * k
    s += f"\\fill[otGreenDark] (0.32,{y15:.2f}) circle (0.07);\n\\draw[rappel] (0.4,{y15:.2f}) -- (0.75,{y15 - 0.45:.2f});\n"
    s += f"\\node[legV,anchor=west] at (0.77,{y15 - 0.45:.2f}) {{pièce à $15$ °C : solide}};\n"
    return tikz(s)


FIGURES["ex6_cor2"] = echelle_acide()


# ---------------------------------------------------------------------- ex7 : le parfum dans la pièce
M7_AV, M7_AP = 52.4, 51.8
D7 = 4                                              # m entre le flacon et Sam


def piece(cor=False):
    s = "\\draw[otInk!70,line width=0.9pt] (0,3.0) -- (0,0) -- (6.4,0) -- (6.4,3.0);\n"
    s += "\\filldraw[fill=brown!35,draw=brown!60!black,line width=0.6pt] (0.3,0.85) rectangle (1.6,0.97);\n"
    s += "\\draw[brown!60!black,line width=1.2pt] (0.45,0.85) -- (0.45,0.02);\n\\draw[brown!60!black,line width=1.2pt] (1.45,0.85) -- (1.45,0.02);\n"
    s += flacon_parfum(0.85, 0.97, ouvert=True)
    s += personnage(5.6, 0.0, 1.9, haut="green!45!black!70", sens=-1)
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0.85,-0.3) -- (5.6,-0.3);\n"
    s += f"\\node[leg,anchor=north] at (3.2,-0.36) {{${D7}$ m}};\n"
    if not cor:
        s += "\\draw[rappel] (1.25,1.7) -- (1.7,2.3);\n\\node[leg,anchor=south west] at (1.6,2.3) {flacon ouvert};\n"
        s += "\\node[leg,anchor=south] at (5.6,2.0) {Sam};\n"
        return tikz(s)
    pts = disperse(14, 0.4, 2.0, 6.1, 2.95, 77, dmin=0.42, r=0.09)
    pts += [(1.05, 1.4), (1.35, 1.75), (0.7, 1.75), (1.6, 1.35)]
    s += billes(pts, 0.09, PARFUM)
    s += "\\draw[agit,line width=0.8pt] (1.15,1.95) -- (1.8,2.3) -- (2.4,1.6) -- (3.1,2.45) -- (3.8,1.65) -- (4.6,2.4) -- (5.3,1.85);\n"
    s += "\\node[legO,anchor=south] at (3.2,3.05) {trajet d’une molécule de parfum :\\\\chocs et changements de direction};\n"
    return tikz(s)


FIGURES["en7_parfum"] = piece()
FIGURES["ex7_cor"] = piece(cor=True)


def balances7():
    s = flacon_parfum(0, 0.63, 0.55, ouvert=False) + balance(0, 0, f"${fr(M7_AV)}$ g", "au départ")
    s += flacon_parfum(3.6, 0.63, 0.45, ouvert=False) + balance(3.6, 0, f"${fr(M7_AP)}$ g", "$2$ jours plus tard")
    s += "\\draw[flN] (1.25,1.25) -- (2.35,1.25);\n"
    s += f"\\node[legR,anchor=north] at (1.8,-0.55) {{${fr(M7_AV)} - {fr(M7_AP)} = {fr(M7_AV - M7_AP)}$ g de parfum vaporisé}};\n"
    return tikz(s)


FIGURES["ex7_cor2"] = balances7()


# ---------------------------------------------------------------------- ex8 : la buée sur les lunettes
T8_DEHORS, T8_DEDANS = -2, 20


def lunettes8():
    s = flocon(-0.4, 1.65, 0.2) + flocon(0.5, 1.9, 0.16) + flocon(1.6, 1.7, 0.2)
    s += lunettes(0.6, 0.6, buee=False)
    s += f"\\node[leg,anchor=north] at (0.6,-0.05) {{dehors, à ${T8_DEHORS}$ °C}};\n"
    s += "\\draw[flN] (2.25,0.6) -- (3.15,0.6);\n\\node[legN,anchor=south] at (2.7,0.7) {on entre};\n"
    s += lunettes(4.8, 0.6, buee=True)
    s += f"\\node[leg,anchor=north] at (4.8,-0.05) {{dans la maison, à ${T8_DEDANS}$ °C}};\n"
    s += "\\draw[rappel] (5.45,1.0) -- (5.95,1.6);\n\\node[leg,anchor=south] at (5.95,1.6) {buée};\n"
    return tikz(s)


FIGURES["en8_lunettes"] = lunettes8()


def zoom8():
    s = "\\fill[cyan!12] (3.0,0) rectangle (3.45,2.6);\n\\draw[cyan!45!black,line width=0.9pt] (3.0,0) -- (3.0,2.6);\n"
    s += "\\draw[cyan!45!black,line width=0.9pt] (3.45,0) -- (3.45,2.6);\n"
    pts = [(0.35, 2.2), (1.1, 1.9), (0.6, 1.25), (1.6, 0.55), (0.3, 0.45), (2.0, 1.55), (1.25, 2.4)]
    s += billes(pts)
    for (x, y), (x2, y2) in (((1.1, 1.9), (1.62, 1.68)), ((1.6, 0.55), (2.15, 0.75)), ((2.0, 1.55), (2.45, 1.45))):
        s += f"\\draw[agit] ({x + 0.15:.2f},{y - 0.06:.2f}) -- ({x2:.2f},{y2:.2f});\n"
    gout = [(2.86, 2.05), (2.86, 1.79), (2.63, 1.92), (2.86, 0.55), (2.86, 0.81), (2.63, 0.68), (2.63, 0.42)]
    s += billes(gout)
    s += "\\node[leg,anchor=north] at (1.1,-0.08) {vapeur d’eau de l’air :\\\\molécules éloignées};\n"
    s += "\\node[leg,anchor=west] at (3.55,2.25) {verre froid};\n"
    s += "\\draw[rappel] (2.98,1.33) -- (3.55,1.33);\n\\node[legV,anchor=west] at (3.57,1.33) {au contact du verre froid,\\\\elles se rapprochent :\\\\gouttelettes de liquide};\n"
    s += "\\draw[rappel] (2.75,1.8) -- (2.95,1.33);\n\\draw[rappel] (2.75,0.65) -- (2.95,1.33);\n"
    return tikz(s)


FIGURES["ex8_cor"] = zoom8()


def rechauffement8():
    s = ""
    for k, (t, b, txt) in enumerate((("$0$ min", True, "verres froids :\\\\buée"), ("$2$ min", "peu", "ils se réchauffent"),
                                     ("$5$ min", False, "verres à $20$ °C :\\\\buée disparue"))):
        x = 1.35 + 3.05 * k
        if b == "peu":
            s += lunettes(x, 0.6, buee=True, r=0.42, gouttes_=False)
        else:
            s += lunettes(x, 0.6, buee=b)
        s += f"\\node[legN,anchor=south] at ({x:.2f},1.25) {{{t}}};\n\\node[leg,anchor=north] at ({x:.2f},0.0) {{{txt}}};\n"
    s += "\\draw[flR] (0.2,-0.95) -- (8.4,-0.95);\n\\node[legR,anchor=north] at (4.3,-1.02) {les gouttelettes se vaporisent : vaporisation};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = rechauffement8()


# ---------------------------------------------------------------------- ex9 : la bouteille au congélateur
V9, CAP9 = 1.45, 1.5
V9_GLACE = round(V9 * F_GLACE, 2)
V9_MAX = math.floor(CAP9 / F_GLACE * 100) / 100
KB = 2.0                                            # cm de hauteur par litre dans le corps de la bouteille


def bouteille(x, y, v, cap=CAP9, glace=False, graduer=True):
    hb = cap * KB
    s = ""
    col = "cyan!9" if glace else EAU
    s += f"\\fill[{col}] ({x - 0.5:.2f},{y + 0.05:.2f}) rectangle ({x + 0.5:.2f},{y + min(v, cap) * KB:.3f});\n"
    s += f"\\draw[cyan!50!black,line width=0.6pt] ({x - 0.5:.2f},{y + min(v, cap) * KB:.3f}) -- ({x + 0.5:.2f},{y + min(v, cap) * KB:.3f});\n"
    s += (f"\\draw[otInk!70,line width=0.8pt,rounded corners=3pt] ({x - 0.16:.2f},{y + hb + 0.75:.2f}) -- ({x - 0.16:.2f},{y + hb + 0.45:.2f}) "
          f"-- ({x - 0.55:.2f},{y + hb + 0.05:.2f}) -- ({x - 0.55:.2f},{y:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- ({x + 0.55:.2f},{y + hb + 0.05:.2f}) "
          f"-- ({x + 0.16:.2f},{y + hb + 0.45:.2f}) -- ({x + 0.16:.2f},{y + hb + 0.75:.2f});\n")
    s += f"\\filldraw[fill=blue!45,draw=blue!60!black,line width=0.5pt] ({x - 0.2:.2f},{y + hb + 0.75:.2f}) rectangle ({x + 0.2:.2f},{y + hb + 0.95:.2f});\n"
    if graduer:
        for vv, t in ((0.5, "$0{,}5$ L"), (1.0, "$1{,}0$ L"), (1.5, "$1{,}5$ L")):
            s += f"\\draw[otInk!70,line width=0.5pt] ({x - 0.55:.2f},{y + vv * KB:.2f}) -- ({x - 0.4:.2f},{y + vv * KB:.2f});\n"
            s += f"\\node[legP,anchor=east] at ({x - 0.6:.2f},{y + vv * KB:.2f}) {{{t}}};\n"
    return s


def bouteille9():
    s = bouteille(0, 0, V9)
    s += f"\\draw[rappel] (0.55,{V9 * KB:.2f}) -- (0.95,{V9 * KB:.2f});\n\\node[leg,anchor=west] at (0.97,{V9 * KB:.2f}) {{eau : ${fr(V9, 2)}$ L}};\n"
    s += "\\draw[flB] (1.3,1.6) -- (2.3,1.6);\n\\node[legB,anchor=south] at (1.8,1.76) {congélateur};\n"
    s += flocon(3.15, 1.6, 0.28)
    return tikz(s)


FIGURES["en9_bouteille"] = bouteille9()


def barres9():
    k = 3.2
    s = ""
    for j, (v, t, c) in enumerate(((V9, "eau liquide", "cyan!35"), (V9_GLACE, "glace", "cyan!12"))):
        y = 1.0 - 0.75 * j
        s += f"\\filldraw[fill={c},draw=cyan!45!black,line width=0.6pt] (0,{y:.2f}) rectangle ({v * k:.3f},{y + 0.45:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.225:.2f}) {{{t}}};\n"
        s += f"\\node[leg,anchor=west] at ({v * k + 0.08:.3f},{y + 0.225:.2f}) {{${fr(v, 2)}$ L}};\n"
    s += f"\\draw[red!70!black,line width=1pt,dashed] ({CAP9 * k:.2f},-0.05) -- ({CAP9 * k:.2f},1.75);\n"
    s += f"\\node[legR,anchor=south] at ({CAP9 * k:.2f},1.75) {{contenance : $1{{,}}5$ L}};\n"
    s += f"\\node[legR,anchor=north] at ({CAP9 * k / 2:.2f},-0.12) {{${fr(V9_GLACE, 2)}$ L $>$ $1{{,}}5$ L :\\\\la bouteille se déforme ou éclate}};\n"
    return tikz(s)


FIGURES["ex9_cor"] = barres9()


def bouteilles9():
    s = bouteille(0, 0, V9_MAX) + bouteille(3.2, 0, round(V9_MAX * F_GLACE, 2), glace=True, graduer=False)
    s += "\\draw[flB] (1.0,1.6) -- (2.2,1.6);\n"
    s += f"\\node[legV,anchor=north] at (0,-0.08) {{${fr(V9_MAX, 2)}$ L d’eau}};\n"
    s += f"\\node[legV,anchor=north] at (3.2,-0.08) {{${fr(round(V9_MAX * F_GLACE, 2), 2)}$ L de glace :\\\\elle tient}};\n"
    return tikz(s)


FIGURES["ex9_cor2"] = bouteilles9()


# ---------------------------------------------------------------------- ex10 : du sel sur les routes
SEL10 = [(0, 0), (5, -3), (10, -6), (20, -13), (30, -21)]
T10_NUIT = -10
M10_LU = 10 + 10 * (T10_NUIT - (-6)) / (-13 - (-6))


def graphe10(cor=False):
    extra = ""
    if cor:
        extra += ("\\draw[otGreenDark,line width=0.7pt,dashed] (axis cs:10,0) -- (axis cs:10,-6) -- (axis cs:0,-6);\n"
                  "\\node[legV,anchor=north west] at (axis cs:17,-0.6) {lecture 1 :\\\\$10$ g $\\rightarrow$ $-6$ °C};\n"
                  f"\\draw[red!70!black,line width=0.7pt,dashed] (axis cs:0,{T10_NUIT}) -- (axis cs:{M10_LU:.2f},{T10_NUIT}) -- (axis cs:{M10_LU:.2f},0);\n"
                  "\\node[legR,anchor=north west] at (axis cs:17,-5.4) {lecture 2 :\\\\$-10$ °C $\\rightarrow$ $16$ g};\n")
    return courbe([(SEL10, "otOrange!85!black", "1.3pt")], 32, -24, 2, "0,5,...,30", "-20,-15,...,0",
                  xlabel="sel (g) pour $100$ g d’eau", ylabel="début de solidification (°C)", width="7.0cm",
                  extra=extra, points=True)


FIGURES["en10_graphe"] = graphe10()
FIGURES["ex10_cor"] = graphe10(cor=True)


def thermo10():
    k = 0.17
    s = "\\draw[otInk!70,line width=0.7pt] (0,0) -- (0,4.4);\n"
    for t in (0, -5, -10, -15, -20, -25):
        y = (t + 25) * k
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.1,{y:.2f}) -- (0,{y:.2f});\n\\node[legP,anchor=east] at (-0.12,{y:.2f}) {{${t}$ °C}};\n"
    for t, txt, st in ((0, "eau pure : gèle dès $0$ °C", "legB"), (-6, "eau + $10$ g de sel : gèle sous $-6$ °C", "legV"),
                       (-21, "limite : même très salée,\\\\l’eau gèle sous $-21$ °C", "legR")):
        y = (t + 25) * k
        s += f"\\draw[otNavy,line width=0.9pt] (-0.1,{y:.2f}) -- (0.4,{y:.2f});\n\\node[{st},anchor=west] at (0.45,{y:.2f}) {{{txt}}};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = thermo10()


# ---------------------------------------------------------------------- ex11 : la casserole d'eau qui bout
M11_AV, M11_AP = 500, 430


def casserole11(cor=False):
    s = casserole(0, 0, larg=2.2, haut=1.2, eau=0.9, bulles=True) + fumee(0, 1.85, 1.6, 1.3)
    if not cor:
        s += "\\draw[rappel] (0.62,0.4) -- (2.3,0.4);\n\\node[leg,anchor=west] at (2.32,0.4) {grosses bulles};\n"
        s += "\\draw[rappel] (0.6,2.6) -- (1.3,2.85);\n\\node[leg,anchor=west] at (1.32,2.85) {« fumée » blanche};\n"
        return tikz(s)
    s += "\\draw[rappel] (0.62,0.4) -- (2.3,0.4);\n\\node[legV,anchor=west] at (2.32,0.4) {bulles : vapeur d’eau (gaz)};\n"
    s += "\\draw[otNavy,line width=0.6pt,decorate,decoration={brace,amplitude=4pt}] (1.25,1.2) -- (1.25,1.75);\n"
    s += "\\node[legN,anchor=west] at (1.4,1.47) {vapeur d’eau : invisible};\n"
    s += "\\draw[rappel] (0.6,2.6) -- (1.3,2.85);\n\\node[legV,anchor=west] at (1.32,2.85) {gouttelettes d’eau liquide :\\\\liquéfaction dans l’air plus froid};\n"
    return tikz(s)


FIGURES["en11_casserole"] = casserole11()
FIGURES["ex11_cor2"] = casserole11(cor=True)


def bulle11():
    cx, cy, RR = 1.6, 1.3, 1.25
    pts = [p for p in zoom_liquide(cx, cy, RR, 5) if math.hypot(p[0] - cx, p[1] - cy) >= 0.62 + R + 0.03]
    s = f"\\fill[{EAU}] ({cx},{cy}) circle ({RR});\n" + billes(pts)
    s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.7pt] ({cx},{cy}) circle (0.62);\n"
    gaz = [(cx - 0.3, cy + 0.25), (cx + 0.28, cy + 0.18), (cx - 0.05, cy - 0.3)]
    s += billes(gaz) + fleches_agitation(gaz, 0.2, graine=2, centre=(cx, cy))
    s += f"\\draw[otInk!85,line width=1.2pt] ({cx},{cy}) circle ({RR});\n"
    s += f"\\draw[rappel] ({cx + 0.55:.2f},{cy + 0.3:.2f}) -- ({cx + RR + 0.35:.2f},{cy + 0.75:.2f});\n"
    s += f"\\node[legV,anchor=west] at ({cx + RR + 0.37:.2f},{cy + 0.75:.2f}) {{dans la bulle :\\\\molécules d’eau\\\\éloignées (gaz)}};\n"
    s += f"\\draw[rappel] ({cx + 0.95:.2f},{cy - 0.55:.2f}) -- ({cx + RR + 0.35:.2f},{cy - 0.75:.2f});\n"
    s += f"\\node[legN,anchor=west] at ({cx + RR + 0.37:.2f},{cy - 0.75:.2f}) {{autour : molécules\\\\d’eau au contact\\\\(liquide)}};\n"
    return tikz(s)


FIGURES["ex11_cor"] = bulle11()


# ---------------------------------------------------------------------- ex12 : la carboglace
M12, V12_PAR_G, V12_BLOC = 200, 0.55, 130            # g ; L de gaz par gramme ; cm³ du bloc
V12_GAZ = M12 * V12_PAR_G                            # L
T12 = -78


def bol(x, y):
    s = f"\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.8pt] ({x - 1.2:.2f},{y + 0.9:.2f}) arc[start angle=180,end angle=360,x radius=1.2,y radius=0.9] -- cycle;\n"
    for dx, dy in ((-0.6, 0.55), (-0.15, 0.62), (0.32, 0.58), (0.72, 0.62), (-0.35, 0.3), (0.12, 0.3), (0.5, 0.32)):
        s += f"\\filldraw[fill=white,draw=otInk!45,line width=0.5pt,rounded corners=1pt] ({x + dx - 0.17:.2f},{y + dy:.2f}) rectangle ({x + dx + 0.17:.2f},{y + dy + 0.24:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - 1.2:.2f},{y + 0.9:.2f}) -- ({x + 1.2:.2f},{y + 0.9:.2f});\n"
    return s


def carboglace():
    s = bol(0, 0)
    for dx, dy, rr in ((-1.05, 1.0, 0.24), (-1.35, 0.7, 0.22), (-1.5, 0.35, 0.2), (1.1, 1.0, 0.24), (1.38, 0.68, 0.22),
                       (1.52, 0.33, 0.2), (-0.4, 1.12, 0.22), (0.35, 1.15, 0.22), (-1.7, 0.08, 0.17), (1.72, 0.06, 0.17)):
        s += f"\\filldraw[fill=otInk!9,draw=otInk!28,line width=0.4pt] ({dx:.2f},{dy:.2f}) circle ({rr});\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!50,line width=0.5pt] (-2.4,-0.05) rectangle (2.4,0.0);\n"
    s += "\\draw[rappel] (-0.15,0.75) -- (-0.15,1.9);\n\\node[leg,anchor=south] at (-0.15,1.9) {morceaux de carboglace};\n"
    s += "\\draw[rappel] (1.6,0.75) -- (2.2,1.35);\n\\node[leg,anchor=south] at (2.25,1.35) {brouillard blanc};\n"
    return tikz(s)


FIGURES["en12_carboglace"] = carboglace()


def sublimation12():
    p1 = ordonne(12, 0.25, 0.17, 4)
    p2 = disperse(12, 3.6, 0.0, 6.4, 2.2, 81, dmin=0.6)
    s = boite(0.0, 0.0, 1.4, 1.1) + billes(p1, col="otInk!45")
    s += boite_fermee(3.6, 0.0, 2.8, 2.2) + billes(p2, col="otInk!45") + fleches_agitation(p2, 0.22, graine=4, centre=(5.0, 1.1))
    s += "\\draw[flR] (1.55,0.6) -- (3.45,0.6);\n\\node[legR,anchor=south] at (2.5,0.74) {sublimation};\n"
    s += f"\\node[leg,anchor=north] at (0.7,-0.08) {{solide :\\\\{len(p1)} molécules\\\\serrées, ordonnées}};\n"
    s += f"\\node[leg,anchor=north] at (5.0,-0.08) {{gaz : les mêmes {len(p2)} molécules,\\\\très éloignées et agitées}};\n"
    COMPTES["ex12_cor"] = (len(p1), len(p2))
    return tikz(s)


FIGURES["ex12_cor"] = sublimation12()


def cubes12():
    """Cubes en perspective à l'échelle 1/20 : bloc de 130 cm³ (5,1 cm de côté) et 110 L de gaz (48 cm de côté)."""
    def cube(x, y, a, fill, haut_, cote_):
        d = 0.35 * a
        return (f"\\filldraw[fill={fill},draw=otInk!70,line width=0.6pt] ({x:.3f},{y:.3f}) rectangle ({x + a:.3f},{y + a:.3f});\n"
                f"\\filldraw[fill={haut_},draw=otInk!70,line width=0.6pt] ({x:.3f},{y + a:.3f}) -- ({x + d:.3f},{y + a + d:.3f}) -- ({x + a + d:.3f},{y + a + d:.3f}) -- ({x + a:.3f},{y + a:.3f}) -- cycle;\n"
                f"\\filldraw[fill={cote_},draw=otInk!70,line width=0.6pt] ({x + a:.3f},{y:.3f}) -- ({x + a + d:.3f},{y + d:.3f}) -- ({x + a + d:.3f},{y + a + d:.3f}) -- ({x + a:.3f},{y + a:.3f}) -- cycle;\n")
    a1 = V12_BLOC ** (1 / 3) / 20
    a2 = (V12_GAZ * 1000) ** (1 / 3) / 20
    s = cube(0, 0, a1, "otInk!12", "otInk!6", "otInk!25") + cube(1.9, 0, a2, "cyan!10", "cyan!5", "cyan!22")
    s += f"\\node[leg,anchor=north] at ({a1 / 2 + 0.1:.2f},-0.08) {{bloc :\\\\${M12}$ g\\\\$\\approx {V12_BLOC}$ cm³}};\n"
    s += f"\\node[leg,anchor=north] at ({1.9 + a2 / 2:.2f},-0.08) {{gaz obtenu : $\\approx {V12_GAZ:.0f}$ L}};\n"
    s += f"\\node[legG,anchor=west] at ({1.9 + a2 + 0.35 * a2 + 0.15:.2f},{a2 / 2:.2f}) {{(dessin à\\\\l’échelle $1/20$)}};\n"
    return tikz(s)


FIGURES["ex12_cor2"] = cubes12()
