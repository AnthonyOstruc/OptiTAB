# -*- coding: utf-8 -*-
"""Figures de la notion « Circuits en série et en dérivation » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : symboles normalisés repris du 559 ; lampes identiques et une même pile : éclat calculé par un modèle (série : faible dès deux lampes, tout s’éteint si une grille ou si la boucle est ouverte ; dérivation : chaque lampe brille normalement si sa branche et la branche principale sont fermées) ; énoncés sans état allumé
Les énoncés ne portent jamais la réponse.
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


def eprouvette(x, y, v_haut, v_max=100, nom=None, couleur=EAU, k=0.03, graduations=10, objet=None):
    """Éprouvette graduée de 0 à v_max mL (k cm par mL), liquide jusqu'à v_haut mL ; objet = couleur d'un objet immergé."""
    s = f"\\fill[{couleur}] ({x - 0.35:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y + v_haut * k:.3f});\n"
    if objet:
        s += f"\\filldraw[fill={objet},draw=otInk!70,line width=0.5pt] ({x - 0.17:.2f},{y + 0.04:.2f}) -- ({x + 0.15:.2f},{y + 0.06:.2f}) -- ({x + 0.12:.2f},{y + 0.36:.2f}) -- ({x - 0.14:.2f},{y + 0.33:.2f}) -- cycle;\n"
    s += (f"\\draw[verre] ({x - 0.45:.2f},{y + v_max * k + 0.25:.2f}) -- ({x - 0.35:.2f},{y + v_max * k + 0.15:.2f}) -- ({x - 0.35:.2f},{y:.2f}) -- "
          f"({x + 0.35:.2f},{y:.2f}) -- ({x + 0.35:.2f},{y + v_max * k + 0.15:.2f}) -- ({x + 0.45:.2f},{y + v_max * k + 0.25:.2f});\n")
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - 0.6:.2f},{y - 0.12:.2f}) rectangle ({x + 0.6:.2f},{y:.2f});\n"
    for v in range(graduations, v_max + 1, graduations):
        s += f"\\draw[otInk!70,line width=0.45pt] ({x + 0.35:.2f},{y + v * k:.3f}) -- ({x + 0.18:.2f},{y + v * k:.3f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.17:.2f}) {{{nom}}};\n"
    return s


def lecture(x, y, v, k, txt, cote="droite"):
    """Étiquette de lecture du niveau v (trait de rappel horizontal, hors du verre)."""
    if cote == "droite":
        return f"\\draw[rappel] ({x + 0.4:.2f},{y + v * k:.3f}) -- ({x + 0.8:.2f},{y + v * k:.3f});\n\\node[leg,anchor=west] at ({x + 0.82:.2f},{y + v * k:.3f}) {{{txt}}};\n"
    return f"\\draw[rappel] ({x - 0.4:.2f},{y + v * k:.3f}) -- ({x - 0.8:.2f},{y + v * k:.3f});\n\\node[leg,anchor=east] at ({x - 0.82:.2f},{y + v * k:.3f}) {{{txt}}};\n"


# ###################################################################### OUTILS COMMUNS DE LA 5e (commun5.py)
HUILE_C, MIEL_C, EAU_C = "yellow!45", "orange!45", "cyan!22"
M_PAR_ML = {"eau": 1.0, "huile": 0.92, "miel": 1.42, "éthanol": 0.79}


def de_(nom):
    return ("d’" if nom[0] in "aeéèhiouy" else "de ") + nom


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def fmt(m):
    return str(int(round(m))) if abs(m - round(m)) < 1e-9 else fr(m, 1 if abs(m * 10 - round(m * 10)) < 1e-9 else 2)


def nb(n):
    """Entier avec espace des milliers (LaTeX)."""
    return f"{int(round(n)):,}".replace(",", "~")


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


def balance2(x, y, affiche, col="otInk"):
    """Balance électronique : plateau en haut (y + 0,88), écran, touche TARE."""
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=3pt] ({x - 1.1:.2f},{y:.2f}) rectangle ({x + 1.1:.2f},{y + 0.8:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.85:.2f},{y + 0.8:.2f}) rectangle ({x + 0.85:.2f},{y + 0.88:.2f});\n"
    s += f"\\filldraw[fill=green!6,draw=otInk!70,line width=0.5pt] ({x - 0.62:.2f},{y + 0.36:.2f}) rectangle ({x + 0.62:.2f},{y + 0.72:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{10}}{{12}}\\selectfont,text={col}] at ({x:.2f},{y + 0.54:.3f}) {{{affiche}}};\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt,rounded corners=1.5pt] ({x - 0.95:.2f},{y + 0.08:.2f}) rectangle ({x - 0.4:.2f},{y + 0.28:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{5.5}}{{6.5}}\\selectfont,text=otInk] at ({x - 0.675:.3f},{y + 0.18:.3f}) {{TARE}};\n"
    return s


def becher2(x, y, niveau=0.0, fill=EAU_C, w=0.9, h=1.0):
    """Bécher posé en (x, y) (milieu du fond) ; niveau = hauteur de liquide (cm)."""
    s = ""
    if niveau > 0:
        s += f"\\fill[{fill}] ({x - w / 2 + 0.03:.2f},{y + 0.03:.2f}) rectangle ({x + w / 2 - 0.03:.2f},{y + niveau:.2f});\n"
    s += (f"\\draw[verre] ({x - w / 2 - 0.08:.2f},{y + h + 0.05:.2f}) -- ({x - w / 2:.2f},{y + h - 0.03:.2f}) -- ({x - w / 2:.2f},{y:.2f}) -- "
          f"({x + w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y + h:.2f});\n")
    return s


def bouteille(x, y, niveau_frac, fill, h=1.7, w=0.8):
    """Bouteille posée en (x, y) ; niveau_frac = fraction du corps remplie."""
    hc = h * 0.68
    s = f"\\fill[{fill}] ({x - w / 2 + 0.03:.2f},{y + 0.03:.2f}) rectangle ({x + w / 2 - 0.03:.2f},{y + hc * niveau_frac:.2f});\n" if niveau_frac > 0 else ""
    s += (f"\\draw[otInk!70,line width=0.8pt,rounded corners=2pt] ({x - 0.13:.2f},{y + h:.2f}) -- ({x - 0.13:.2f},{y + hc + 0.28:.2f}) -- "
          f"({x - w / 2:.2f},{y + hc:.2f}) -- ({x - w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y + hc:.2f}) -- "
          f"({x + 0.13:.2f},{y + hc + 0.28:.2f}) -- ({x + 0.13:.2f},{y + h:.2f});\n")
    s += f"\\filldraw[fill=otNavy!40,draw=otInk!70,line width=0.5pt] ({x - 0.16:.2f},{y + h:.2f}) rectangle ({x + 0.16:.2f},{y + h + 0.14:.2f});\n"
    return s


def menisque(x, lvl, demi=0.35, fill=EAU_C, bas=None, trait="blue!55!black"):
    """Liquide avec ménisque creux : le bas du ménisque est EXACTEMENT à lvl."""
    d = 0.07
    c = lvl - d / 3
    s = ""
    if bas is not None:
        s += (f"\\fill[{fill}] ({x - demi:.3f},{bas:.3f}) -- ({x - demi:.3f},{lvl + d:.3f}) .. controls ({x - demi * 0.55:.3f},{c:.3f}) and "
              f"({x + demi * 0.55:.3f},{c:.3f}) .. ({x + demi:.3f},{lvl + d:.3f}) -- ({x + demi:.3f},{bas:.3f}) -- cycle;\n")
    s += (f"\\draw[{trait},line width=0.7pt] ({x - demi:.3f},{lvl + d:.3f}) .. controls ({x - demi * 0.55:.3f},{c:.3f}) and "
          f"({x + demi * 0.55:.3f},{c:.3f}) .. ({x + demi:.3f},{lvl + d:.3f});\n")
    return s


def eprouvette_g(x, y, v_liq, v_max=100, k=0.035, pas=2, pas_lab=10, objet=None, labels=True, fill=EAU_C):
    """Éprouvette graduée détaillée : traits tous les `pas` mL, nombres tous les `pas_lab` mL, ménisque au niveau v_liq."""
    demi = 0.35
    H = v_max * k
    s = menisque(x, y + v_liq * k, demi, fill, bas=y)
    if objet:
        s += objet
    s += (f"\\draw[verre] ({x - demi - 0.1:.2f},{y + H + 0.3:.2f}) -- ({x - demi:.2f},{y + H + 0.2:.2f}) -- ({x - demi:.2f},{y:.2f}) -- "
          f"({x + demi:.2f},{y:.2f}) -- ({x + demi:.2f},{y + H + 0.2:.2f}) -- ({x + demi + 0.1:.2f},{y + H + 0.3:.2f});\n")
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - 0.62:.2f},{y - 0.12:.2f}) rectangle ({x + 0.62:.2f},{y:.2f});\n"
    v = pas
    while v <= v_max + 1e-9:
        long_ = abs(v / pas_lab - round(v / pas_lab)) < 1e-9
        s += f"\\draw[otInk!75,line width={0.5 if long_ else 0.35}pt] ({x + demi:.3f},{y + v * k:.3f}) -- ({x + demi - (0.2 if long_ else 0.1):.3f},{y + v * k:.3f});\n"
        if long_ and labels:
            s += f"\\node[legP,anchor=west] at ({x + demi + 0.06:.3f},{y + v * k:.3f}) {{{fmt(v)}}};\n"
        v += pas
    return s


def caillou(x, y, s_=1.0, fill="otInk!45"):
    pts = [(-0.22, 0.0), (0.18, 0.02), (0.25, 0.18), (0.12, 0.34), (-0.15, 0.32), (-0.27, 0.15)]
    return (f"\\filldraw[fill={fill},draw=otInk!75,line width=0.6pt,line join=round] "
            + " -- ".join(f"({x + a * s_:.3f},{y + b * s_:.3f})" for a, b in pts) + " -- cycle;\n")


def oeil(x, y, sens=-1):
    s = (f"\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] ({x - 0.3:.3f},{y:.3f}) .. controls ({x:.3f},{y + 0.27:.3f}) .. ({x + 0.3:.3f},{y:.3f}) "
         f".. controls ({x:.3f},{y - 0.27:.3f}) .. ({x - 0.3:.3f},{y:.3f}) -- cycle;\n")
    s += f"\\fill[cyan!45!blue] ({x + 0.08 * sens:.3f},{y:.3f}) circle (0.1);\n\\fill[black] ({x + 0.1 * sens:.3f},{y:.3f}) circle (0.045);\n"
    return s


def chaine(noms, fact="1~000", w=1.0, gap=1.35, y=0.0):
    s = ""
    for k, n in enumerate(noms):
        x = k * (w + gap)
        s += f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=4pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + 0.7:.2f});\n"
        s += f"\\node[legN] at ({x + w / 2:.2f},{y + 0.35:.2f}) {{{n}}};\n"
        if k < len(noms) - 1:
            xa, xb = x + w + 0.1, x + w + gap - 0.1
            s += fleche(xa, y + 0.5, xb, y + 0.5, "flV") + lab((xa + xb) / 2, y + 0.58, f"$\\times {fact}$", "legV", "south")
            s += fleche(xb, y + 0.2, xa, y + 0.2, "flR") + lab((xa + xb) / 2, y + 0.12, f"$\\div {fact}$", "legR", "north")
    return s


def cube3d(x, y, a, fill="cyan!12", haut_="cyan!6", cote_="cyan!20"):
    d = 0.35 * a
    return (f"\\filldraw[fill={fill},draw=otInk!70,line width=0.6pt] ({x:.3f},{y:.3f}) rectangle ({x + a:.3f},{y + a:.3f});\n"
            f"\\filldraw[fill={haut_},draw=otInk!70,line width=0.6pt] ({x:.3f},{y + a:.3f}) -- ({x + d:.3f},{y + a + d:.3f}) -- ({x + a + d:.3f},{y + a + d:.3f}) -- ({x + a:.3f},{y + a:.3f}) -- cycle;\n"
            f"\\filldraw[fill={cote_},draw=otInk!70,line width=0.6pt] ({x + a:.3f},{y:.3f}) -- ({x + a + d:.3f},{y + d:.3f}) -- ({x + a + d:.3f},{y + a + d:.3f}) -- ({x + a:.3f},{y + a:.3f}) -- cycle;\n")


def graphe_mv(series, xmax, ymax, xtick, ytick, extra="", legende=None, st_leg="legV", noms=None):
    s = (f"\\begin{{axis}}[otWeb, name=ax, axis lines=left, width=6.3cm, height=5.0cm, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, "
         f"xtick={{{xtick}}}, ytick={{{ytick}}}, grid=major, clip=false, "
         "xlabel={volume $V$ (mL)}, ylabel={masse $m$ (g)}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    for pts, col, droite in series:
        if droite:
            s += f"\\addplot[{col},line width=1.2pt] coordinates {{(0,0) ({droite[0]:g},{droite[1]:g})}};\n"
        if pts:
            s += f"\\addplot[only marks,mark=*,mark size=1.9pt,{col}] coordinates {{{' '.join(f'({a:g},{b:g})' for a, b in pts)}}};\n"
    s += extra
    s += "\\end{axis}\n"
    if noms:
        for txt, st, xa, ya in noms:
            s += f"\\node[{st},anchor=west] at ([xshift=3pt]ax.south west -| ax.east) {{}};\n" if False else ""
    if legende:
        s += f"\\node[{st_leg},anchor=north] at ([yshift=-4pt]ax.outer south) {{{legende}}};\n"
    return tikz(s)




PREAMBULE_EXTRA += r"""
\tikzset{num/.style={circle,draw=otNavy,line width=0.6pt,fill=white,inner sep=0.6pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy}}
"""


def graphe_t(series, xmax, ymin, ymax, xtick, ytick, extra="", legende=None, st_leg="legV", xlabel="durée $t$ (min)",
             ylabel="température $\\theta$ (°C)", width="6.6cm", height="5.0cm"):
    """Courbe de température (pgfplots), légende sous l'axe, aucun texte dans la grille."""
    s = (f"\\begin{{axis}}[otWeb, name=ax, axis lines=left, width={width}, height={height}, xmin=0, xmax={xmax}, ymin={ymin}, ymax={ymax}, "
         f"xtick={{{xtick}}}, ytick={{{ytick}}}, grid=major, clip=false, "
         f"xlabel={{{xlabel}}}, ylabel={{{ylabel}}}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    for pts, col in series:
        s += f"\\addplot[{col},line width=1.3pt] coordinates {{{' '.join(f'({a:g},{b:g})' for a, b in pts)}}};\n"
    s += extra + "\\end{axis}\n"
    if legende:
        s += f"\\node[{st_leg},anchor=north] at ([yshift=-4pt]ax.outer south) {{{legende}}};\n"
    return tikz(s)


# ---------------------------------------------------------------- outils ajoutés au chapitre 552
def rep(xa, ya, xt, yt, txt, anc="west", st="leg"):
    """Trait de rappel de (xa, ya) jusqu'au texte posé en (xt, yt)."""
    d = {"west": 0.04, "east": -0.04}.get(anc, 0.0)
    return f"\\draw[rappel] ({xa:.3f},{ya:.3f}) -- ({xt:.3f},{yt:.3f});\n" + lab(xt + d, yt, txt, st, anc)


def repn(xa, ya, xt, yt, n):
    """Trait de rappel terminé par une pastille numérotée."""
    return f"\\draw[rappel] ({xa:.3f},{ya:.3f}) -- ({xt:.3f},{yt:.3f});\n\\node[num] at ({xt:.3f},{yt:.3f}) {{{n}}};\n"


def points(x0, y0, x1, y1, n, graine, col="brown!65!black", r=0.03):
    g = random.Random(graine)
    return "".join(f"\\fill[{col}] ({g.uniform(x0, x1):.3f},{g.uniform(y0, y1):.3f}) circle ({r});\n" for _ in range(n))


def cristaux(x0, y0, x1, y1, n, graine, r=0.028):
    """Petits grains blancs cernés de gris (sel, sucre) tirés dans un rectangle."""
    g = random.Random(graine)
    return "".join(f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({g.uniform(x0, x1):.3f},{g.uniform(y0, y1):.3f}) circle ({r});\n"
                   for _ in range(n))


def surface(xl, xr, y, col="otInk!45"):
    return f"\\draw[{col},line width=0.5pt] ({xl:.3f},{y:.3f}) -- ({xr:.3f},{y:.3f});\n"


def coupelle2(x, y, residu=False, graine=4, n=26):
    """Coupelle vue de trois quarts ; résidu = petits grains blancs cernés de gris."""
    s = f"\\filldraw[fill=otInk!14,draw=otInk!70,line width=0.7pt] ({x:.3f},{y:.3f}) ellipse (0.62 and 0.2);\n"
    s += f"\\filldraw[fill=otInk!5,draw=otInk!45,line width=0.4pt] ({x:.3f},{y + 0.03:.3f}) ellipse (0.45 and 0.12);\n"
    if residu:
        g = random.Random(graine)
        for _ in range(n):
            a, r = g.uniform(0, 2 * math.pi), math.sqrt(g.uniform(0, 1))
            s += (f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({x + 0.34 * r * math.cos(a):.3f},"
                  f"{y + 0.03 + 0.08 * r * math.sin(a):.3f}) circle (0.028);\n")
    return s


def tube_v(x, y, couches, h=2.0, w=0.5, depot=0.0, graine=3):
    """Tube à essai vertical, fond arrondi en y ; couches = [(épaisseur, couleur), …] de bas en haut ;
    depot = épaisseur d'un dépôt de grains blancs au fond (solide non dissous)."""
    r, ri = w / 2, w / 2 - 0.03
    s = (f"\\begin{{scope}}\n\\clip ({x - ri:.3f},{y + h:.3f}) -- ({x - ri:.3f},{y + r:.3f}) arc[start angle=180,end angle=360,radius={ri:.3f}] -- "
         f"({x + ri:.3f},{y + h:.3f}) -- cycle;\n")
    yy = y
    for k, (e, c) in enumerate(couches):
        s += f"\\fill[{c}] ({x - r:.3f},{yy:.3f}) rectangle ({x + r:.3f},{yy + e:.3f});\n"
        yy += e
        s += f"\\draw[otInk!45,line width=0.5pt] ({x - r:.3f},{yy:.3f}) -- ({x + r:.3f},{yy:.3f});\n"
    if depot > 0:
        s += f"\\fill[otInk!8] ({x - r:.3f},{y:.3f}) rectangle ({x + r:.3f},{y + 0.03 + depot:.3f});\n"
        s += cristaux(x - ri + 0.04, y + 0.06, x + ri - 0.04, y + 0.03 + depot, int(10 + 60 * depot), graine)
    s += "\\end{scope}\n"
    s += (f"\\draw[verre] ({x - r:.3f},{y + h:.3f}) -- ({x - r:.3f},{y + r:.3f}) arc[start angle=180,end angle=360,radius={r:.3f}] -- "
          f"({x + r:.3f},{y + h:.3f});\n")
    return s


def cuillere(x, y, n=7, sens=1):
    """Cuillère (cuilleron en (x, y), manche vers la droite si sens = 1) contenant n grains blancs."""
    s = f"\\draw[otInk!70,line width=1.6pt,line cap=round] ({x + 0.26 * sens:.3f},{y + 0.03:.3f}) -- ({x + 1.0 * sens:.3f},{y + 0.3:.3f});\n"
    s += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] ({x:.3f},{y:.3f}) ellipse (0.3 and 0.11);\n"
    s += "".join(f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({x - 0.18 + 0.06 * j:.3f},{y + 0.02 + 0.03 * (j % 2):.3f}) circle (0.03);\n"
                 for j in range(n))
    return s


def morceau(x, y, a=0.22):
    """Morceau de sucre (cube blanc)."""
    return cube3d(x, y, a, "white", "otInk!4", "otInk!12")


# ---------------------------------------------------------------- outils de circuit (repris du 559)
PREAMBULE_EXTRA += r"""
\tikzset{
  fil/.style={otInk!85,line width=0.9pt},
  courant/.style={red!75!black,line width=1.1pt,-{Stealth[length=2.5mm,width=2.1mm]}},
}
"""


def pt(x, y, col="otInk", r=0.055):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def ligne(*pts_, st="fil"):
    return f"\\draw[{st}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts_) + ";\n"


def num_(x, y, n):
    return f"\\node[num] at ({x:.3f},{y:.3f}) {{{n}}};\n"


# ---------------------------------------------------------------- symboles normalisés (repris de la 4e ; pile : trait long et fin = borne +)
DEMI = {"pile": (0.08, 0.08), "R": (0.4, 0.4), "L": (0.25, 0.25), "M": (0.3, 0.3), "K": (0.3, 0.3), "Kf": (0.3, 0.3), "DEL": (0.18, 0.14)}


def corps(kind, allumee=False, cote=1):
    c = cote
    if kind == "pile":
        return ("\\draw[otInk!90,line width=0.9pt] (0.08,-0.34) -- (0.08,0.34);\n"
                "\\draw[otInk!90,line width=2.6pt] (-0.08,-0.18) -- (-0.08,0.18);\n"
                f"\\node[legR,inner sep=0pt] at (0.27,{0.38 * c:.2f}) {{$+$}};\n"
                f"\\node[legB,inner sep=0pt] at (-0.27,{0.38 * c:.2f}) {{$-$}};\n")
    if kind == "R":
        return "\\draw[fil,fill=white] (-0.4,-0.14) rectangle (0.4,0.14);\n"
    if kind == "L":
        s = ""
        if allumee:
            for a in (40, 140, 220, 320):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                s += f"\\draw[otOrange,line width=0.9pt,line cap=round] ({0.33 * ca:.3f},{0.33 * sa:.3f}) -- ({0.47 * ca:.3f},{0.47 * sa:.3f});\n"
        return s + ("\\draw[fil,fill=" + ("yellow!45" if allumee else "white") + "] (0,0) circle (0.25);\n"
                    "\\draw[fil] (-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177);\n")
    if kind == "M":
        return "\\draw[fil,fill=white] (0,0) circle (0.3);\n\\node[leg,inner sep=0pt] at (0,0) {M};\n"
    if kind == "K":
        return ("\\draw[fil,line cap=round] (-0.3,0) -- " + f"(0.22,{0.3 * c:.2f});\n"
                "\\fill[otInk] (-0.3,0) circle (0.05);\n\\draw[fil,fill=white] (0.3,0) circle (0.05);\n")
    if kind == "Kf":
        return ("\\draw[fil] (-0.3,0) -- (0.3,0);\n"
                "\\fill[otInk] (-0.3,0) circle (0.05);\n\\fill[otInk] (0.3,0) circle (0.05);\n")
    if kind == "DEL":
        s = "\\fill[yellow!50] (-0.02,0) circle (0.34);\n" if allumee else ""
        s += ("\\draw[fil,fill=white,line join=round] (-0.18,-0.2) -- (-0.18,0.2) -- (0.14,0) -- cycle;\n"
              "\\draw[fil] (0.14,-0.2) -- (0.14,0.2);\n")
        for dx in (-0.06, 0.08):
            s += (f"\\draw[otOrange!85!black,line width=0.7pt,-{{Stealth[length=1.4mm]}}] ({dx:.2f},{0.25 * c:.2f}) -- "
                  f"({dx + 0.17:.2f},{0.48 * c:.2f});\n")
        return s
    raise ValueError(kind)


def dip(x1, y1, x2, y2, kind, allumee=False, cote=1):
    """Dipôle au milieu du segment ; pile : borne + du côté de (x2, y2) ; DEL : sens passant de (x1, y1) vers (x2, y2) ;
    cote = côté des signes, du levier et des flèches de lumière (+1 : à gauche du sens x1 → x2)."""
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    h1, h2 = DEMI[kind]
    ang = math.degrees(math.atan2(uy, ux))
    s = f"\\draw[fil] ({x1:.3f},{y1:.3f}) -- ({cx - ux * h1:.3f},{cy - uy * h1:.3f}) ({cx + ux * h2:.3f},{cy + uy * h2:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    return s + f"\\begin{{scope}}[shift={{({cx:.3f},{cy:.3f})}},rotate={ang:.1f}]\n" + corps(kind, allumee, cote) + "\\end{scope}\n"


def I_fl(x, y, sens, txt="", ancre=None, st="legR", d=0.14):
    """Flèche de courant posée sur le fil en (x, y) ; sens parmi d, g, h, b."""
    dx, dy = {"d": (1, 0), "g": (-1, 0), "h": (0, 1), "b": (0, -1)}[sens]
    s = f"\\draw[courant] ({x - dx * 0.2:.3f},{y - dy * 0.2:.3f}) -- ({x + dx * 0.2:.3f},{y + dy * 0.2:.3f});\n"
    if txt:
        ox, oy = {"south": (0, d), "north": (0, -d), "west": (d, 0), "east": (-d, 0)}[ancre]
        s += lab(x + ox, y + oy, txt, st, ancre)
    return s


def boucle(pts_, col="green!55!black"):
    return f"\\draw[{col},line width=4pt,opacity=0.3,line join=round] " + " -- ".join(f"({x:.2f},{y:.2f})" for x, y in pts_) + " -- cycle;\n"


# ---------------------------------------------------------------- modèle : le courant passe-t-il dans une boucle unique ?
def passe(*cotes_):
    """Éléments rencontrés en partant de la borne + (pile+ : borne + en haut à gauche, sens de parcours horaire).
    K ouvert ou coupure : pas de courant ; DEL : D+ passante dans le sens horaire, D- dans le sens contraire."""
    tout = [k for c in cotes_ for k in c]
    sens = -1 if "pile-" in tout else 1
    if "K" in tout or "coupure" in tout:
        return False
    if sens == 1 and "D-" in tout:
        return False
    if sens == -1 and "D+" in tout:
        return False
    return True


def cote_sch(p, q, kinds, allumes):
    s, centres = "", []
    n = len(kinds)
    for i, k in enumerate(kinds):
        a = (p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n)
        b = (p[0] + (q[0] - p[0]) * (i + 1) / n, p[1] + (q[1] - p[1]) * (i + 1) / n)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        centres.append(m)
        if k == "fil":
            s += ligne(a, b)
        elif k == "coupure":
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
            m1, m2 = (m[0] - 0.2 * ux, m[1] - 0.2 * uy), (m[0] + 0.2 * ux, m[1] + 0.2 * uy)
            s += ligne(a, m1) + ligne(m2, b) + pt(*m1) + pt(*m2)
        elif k == "D+":
            s += dip(a[0], a[1], b[0], b[1], "DEL", allumes)
        elif k == "D-":
            s += dip(b[0], b[1], a[0], a[1], "DEL", allumes, -1)
        elif k == "pile+":
            s += dip(a[0], a[1], b[0], b[1], "pile")
        elif k == "pile-":
            s += dip(b[0], b[1], a[0], a[1], "pile", cote=-1)
        else:
            s += dip(a[0], a[1], b[0], b[1], k, allumes and k == "L")
    return s, centres


def circuit(gauche, haut, droite, bas, W=3.0, H=2.0, x0=0.0, y0=0.0, etat=None):
    """Boucle rectangulaire : gauche (de bas en haut), haut (de gauche à droite), droite (de haut en bas), bas (de droite à gauche).
    etat = None : allumé si le courant passe (modèle) ; False : rien d'allumé (énoncé)."""
    on = passe(gauche, haut, droite, bas) if etat is None else etat
    s, C = "", {}
    for nom, p, q, ks in (("g", (x0, y0), (x0, y0 + H), gauche), ("h", (x0, y0 + H), (x0 + W, y0 + H), haut),
                          ("d", (x0 + W, y0 + H), (x0 + W, y0), droite), ("b", (x0 + W, y0), (x0, y0), bas)):
        s2, c2 = cote_sch(p, q, ks, on)
        s += s2
        C[nom] = c2
    return s, C, on




# ###################################################################### PROPRE AU CHAPITRE (série et dérivation, 5e)
# éclat d'une lampe : 0 éteinte, 1 faible, 2 normal (lampes identiques, même pile)
_corps0 = corps


def corps(kind, allumee=False, cote=1):
    if kind != "L":
        return _corps0(kind, allumee, cote)
    e = int(allumee)
    s = ""
    if e:
        L = 0.43 if e == 1 else 0.5
        for a in (40, 140, 220, 320):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            s += f"\\draw[otOrange,line width={'0.6' if e == 1 else '0.9'}pt,line cap=round] ({0.33 * ca:.3f},{0.33 * sa:.3f}) -- ({L * ca:.3f},{L * sa:.3f});\n"
    fill = {0: "white", 1: "yellow!22", 2: "yellow!55"}[e]
    return s + (f"\\draw[fil,fill={fill}] (0,0) circle (0.25);\n"
                "\\draw[fil] (-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177);\n")


RAY1 = "\\draw[otOrange,line width=0.6pt,line cap=round]"     # rayon d'une lampe faible
RAY2 = "\\draw[otOrange,line width=0.9pt,line cap=round]"     # rayon d'une lampe normale


# ---------------------------------------------------------------- modèle (lampes identiques, une pile)
def eclats_serie(n, ferme=True, grillee=None):
    """n récepteurs identiques dans une seule boucle : tous éteints si la boucle est ouverte ou si l'un grille ;
    sinon éclat normal pour une lampe seule, faible pour deux lampes ou plus."""
    if not ferme or grillee is not None:
        return [0] * n
    return [2 if n == 1 else 1] * n


def eclats_deriv(branches, principal=True, grillees=()):
    """Une lampe par branche ; branches = liste de booléens (interrupteur de la branche fermé) ; chaque lampe brille
    normalement si l'interrupteur principal et celui de sa branche sont fermés et si elle n'est pas grillée."""
    return [2 if principal and b and i not in grillees else 0 for i, b in enumerate(branches)]


# ---------------------------------------------------------------- tracés
def elems_v(x, y_haut, y_bas, kinds, eclats, cote=1):
    """Éléments posés de haut en bas sur un fil vertical."""
    s = ""
    n = len(kinds)
    for i, (k, e) in enumerate(zip(kinds, eclats)):
        a = y_haut + (y_bas - y_haut) * i / n
        b = y_haut + (y_bas - y_haut) * (i + 1) / n
        s += ligne((x, a), (x, b)) if k == "fil" else dip(x, a, x, b, k, e, cote)
    return s


def elems_h(y, x_g, x_d, kinds, eclats, cote=1):
    s = ""
    n = len(kinds)
    for i, (k, e) in enumerate(zip(kinds, eclats)):
        a = x_g + (x_d - x_g) * i / n
        b = x_g + (x_d - x_g) * (i + 1) / n
        s += ligne((a, y), (b, y)) if k == "fil" else dip(a, y, b, y, k, e, cote)
    return s


def serie(x0=0.0, W=2.6, H=1.8, haut=("L",), droite=("L",), bas=("fil",), eclats=None, noms=None):
    """Une seule boucle : pile à gauche (borne + en haut), éléments en haut, à droite et en bas."""
    eh, ed, eb = eclats if eclats else ([0] * len(haut), [0] * len(droite), [0] * len(bas))
    s = dip(x0, 0, x0, H, "pile")
    s += elems_h(H, x0, x0 + W, haut, eh) + elems_v(x0 + W, H, 0, droite, ed, -1) + elems_h(0, x0 + W, x0, bas, eb)
    if noms:
        n1, n2 = noms
        s += lab(x0 + W / 2, H + 0.5, n1, "leg", "south") + lab(x0 + W - 0.55, H / 2, n2, "leg", "east")
    return s


def deriv(x0=0.0, W1=1.5, W2=1.5, H=1.8, br1=("L",), br2=("L",), e1=None, e2=None, princ=("fil",), ep=None, noms=None, noeuds=True,
          bas_princ=("fil",)):
    """Pile à gauche ; fil du haut (branche principale, éléments princ) jusqu'au nœud en x0 + W1 ; deux branches verticales
    en x0 + W1 et x0 + W1 + W2 ; fil du bas."""
    xa, xb = x0 + W1, x0 + W1 + W2
    e1 = e1 or [0] * len(br1)
    e2 = e2 or [0] * len(br2)
    ep = ep or [0] * len(princ)
    s = dip(x0, 0, x0, H, "pile")
    s += elems_h(H, x0, xa, princ, ep) + ligne((xa, H), (xb, H))
    s += elems_v(xa, H, 0, br1, e1, -1) + elems_v(xb, H, 0, br2, e2, -1)
    s += ligne((xb, 0), (xa, 0)) + elems_h(0, xa, x0, bas_princ, [0] * len(bas_princ))
    if noeuds:
        s += pt(xa, H, r=0.07) + pt(xa, 0, r=0.07)
    if noms:
        n1, n2 = noms
        s += lab(xa - 0.5, H / 2, n1, "leg", "east") + lab(xb - 0.5, H / 2, n2, "leg", "east")
    return s


def grillee(x, y, ancre="west"):
    return lab(x, y, "grillée", "legR", ancre)


# ###################################################################### COURS
def serie_deriv(boucles=True, titres=True):
    s = serie(0.0, 2.6, 1.8, eclats=([1], [1], [0]), noms=("$L_1$", "$L_2$"))
    s += deriv(4.0, 1.4, 1.5, 1.8, e1=[2], e2=[2], noms=("$L_1$", "$L_2$"))
    if boucles:
        s += boucle([(0, 0), (0, 1.8), (2.6, 1.8), (2.6, 0)])
        s += boucle([(4.0, 0), (4.0, 1.8), (5.4, 1.8), (5.4, 0)]) + boucle([(4.08, 0.08), (4.08, 1.72), (6.82, 1.72), (6.82, 0.08)], "otOrange")
    if titres:
        s += lab(1.3, -0.3, "en série :\\\\une seule boucle", "legN", "north") + lab(5.45, -0.3, "en dérivation :\\\\deux boucles", "legN", "north")
    return tikz(s)


FIGURES["c_serie_deriv"] = serie_deriv()


def noeuds_cours():
    s = deriv(0.0, 2.2, 1.6, 2.0, e1=[2], e2=[2], princ=("Kf",), noeuds=True)
    s += lab(2.2, 2.12, "nœud", "legR", "south") + lab(2.2, -0.12, "nœud", "legR", "north")
    s += f"\\draw[blue!60,line width=4pt,opacity=0.3,line join=round] (2.2,2.0) -- (0,2.0) -- (0,0) -- (2.2,0);\n"
    s += rep(0.0, 1.45, -0.9, 2.5, "branche\\\\principale", "south")
    s += rep(2.2, 0.3, 1.2, -0.55, "branche 1", "north")
    s += rep(3.8, 0.55, 4.3, 0.55, "branche 2", "west")
    return tikz(s)


FIGURES["c_noeuds"] = noeuds_cours()


def grillees_cours():
    s = serie(0.0, 2.4, 1.8, eclats=([0], [0], [0]), noms=("$L_1$", "$L_2$")) + grillee(1.55, 2.4, "west")
    s += lab(1.2, -0.3, "en série : $L_1$ grille,\\\\$L_2$ s’éteint aussi", "legR", "north")
    s += deriv(3.9, 1.5, 1.5, 1.8, e1=[0], e2=[2], noms=("$L_1$", "$L_2$")) + grillee(5.4, 1.92, "south")
    s += lab(5.4, -0.3, "en dérivation : $L_1$ grille,\\\\$L_2$ reste allumée", "legV", "north")
    return tikz(s)


FIGURES["c_grillee"] = grillees_cours()


def eclat_cours(cor=True, legendes=True):
    s = ""
    rangs = [("a", serie(0.0, 1.8, 1.6, haut=("fil",), droite=("L",), bas=("fil",), eclats=([0], eclats_serie(1) if cor else [0], [0]))),
             ("b", serie(0.0, 2.2, 1.6, haut=("L",), droite=("L",), bas=("fil",), eclats=([eclats_serie(2)[0] if cor else 0], [eclats_serie(2)[1] if cor else 0], [0]))),
             ("c", deriv(0.0, 1.2, 1.2, 1.6, e1=[eclats_deriv([True, True])[0] if cor else 0], e2=[eclats_deriv([True, True])[1] if cor else 0]))]
    txt = {"a": "une lampe seule :\\\\éclat normal", "b": "deux lampes en série :\\\\éclat faible", "c": "deux lampes en dérivation :\\\\éclat normal"}
    for k, (n, c) in enumerate(rangs):
        y0 = -2.6 * k
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n" + c + "\\end{scope}\n"
        s += num_(-0.85, y0 + 0.8, n)
        if legendes:
            s += lab(3.3, y0 + 0.8, txt[n] if cor else f"circuit {n}", ("legV" if n != "b" else "legO") if cor else "leg", "west")
    return tikz(s)


FIGURES["c_eclat"] = eclat_cours()


def inter_cours():
    s = deriv(0.0, 1.3, 1.4, 1.8, br1=("K", "L"), e1=[0, 0], e2=[2], noms=None)
    s += lab(1.35, -0.3, "interrupteur dans la\\\\branche 1 ouvert :\\\\seule $L_1$ s’éteint", "legN", "north")
    s += deriv(4.2, 1.6, 1.4, 1.8, princ=("K",), e1=[0], e2=[0])
    s += lab(5.7, -0.3, "interrupteur de la branche\\\\principale ouvert :\\\\tout s’éteint", "legR", "north")
    s += lab(0.85, 0.45, "$L_1$", "leg", "east") + lab(2.25, 0.9, "$L_2$", "leg", "east")
    return tikz(s)


FIGURES["c_interrupteur"] = inter_cours()


def appareil(x, y, txt, w=1.2):
    return (f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.8pt,rounded corners=2pt] ({x - w / 2:.2f},{y - 0.3:.2f}) rectangle ({x + w / 2:.2f},{y + 0.3:.2f});\n"
            + lab(x, y, txt, "legP", "center"))


def maison(cor=False, eteint=None):
    """Installation : le tableau électrique alimente trois branches en dérivation (lampe avec son interrupteur, télévision,
    réfrigérateur) ; noms des appareils sous le fil du bas, sauf ceux écrits dans leur boîte."""
    s = "\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.8pt,rounded corners=3pt] (-0.5,-0.2) rectangle (0.9,2.2);\n"
    s += lab(0.2, 1.0, "tableau\\\\élec-\\\\trique", "legP", "center")
    s += ligne((0.9, 1.9), (7.0, 1.9)) + ligne((0.9, 0.1), (7.0, 0.1))
    xs = (2.0, 3.8, 5.95)
    s += ligne((xs[0], 1.9), (xs[0], 1.6)) + dip(xs[0], 1.6, xs[0], 1.1, "K" if eteint == 0 else "Kf", cote=-1)
    s += dip(xs[0], 1.1, xs[0], 0.1, "L", 0 if eteint == 0 or not cor else 2, -1)
    for x, txt in ((xs[1], "télévision"), (xs[2], "réfrigérateur")):
        s += ligne((x, 1.9), (x, 1.3)) + ligne((x, 0.7), (x, 0.1)) + appareil(x, 1.0, txt, 1.75 if x < 5 else 2.0)
    s += "".join(pt(x, 1.9, r=0.07) + pt(x, 0.1, r=0.07) for x in xs[:2])
    s += lab(xs[0], -0.05, "lampe", "leg", "north")
    if cor:
        cols = ("otOrange", "green!55!black", "blue!60")
        for k, (x, c) in enumerate(zip(xs, cols)):
            st = f"\\draw[{c},line width=4pt,opacity=0.3,line join=round] "
            if k == 0:
                s += st + f"(0.9,1.9) -- ({x:.2f},1.9) -- ({x:.2f},0.1) -- (0.9,0.1);\n"
            else:
                s += st + f"(0.9,1.9) -- ({x:.2f},1.9) -- ({x:.2f},1.3);\n" + st + f"({x:.2f},0.7) -- ({x:.2f},0.1) -- (0.9,0.1);\n"
    return tikz(s)


FIGURES["c_maison"] = tikz(maison(cor=True).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""),
                           lab(3.15, -0.55, "chaque appareil a sa propre boucle :\\\\ils fonctionnent indépendamment", "legV", "north"))
N_GUIRL = 6


def guirlande(mode="serie", gr=None, cor=False):
    """Guirlande de N_GUIRL lampes identiques ; gr = indice de la lampe grillée."""
    if mode == "serie":
        e = eclats_serie(N_GUIRL, True, gr) if cor else [0] * N_GUIRL
        s = dip(0, 0, 0, 1.8, "pile")
        s += elems_h(1.8, 0, 4.2, ["L"] * 4, e[:4]) + elems_v(4.2, 1.8, 0, ["L"], e[4:5], -1) + elems_h(0, 4.2, 0, ["L", "fil", "fil", "fil"], e[5:] + [0, 0, 0])
        pos = [(0.525 + 1.05 * i, 1.8) for i in range(4)] + [(4.2, 0.9), (3.675, 0.0)]
    else:
        g = [i != gr for i in range(N_GUIRL)]
        e = [2 if ok_ else 0 for ok_ in g] if cor else [0] * N_GUIRL
        s = dip(0, 0, 0, 1.8, "pile") + ligne((0, 1.8), (0.7 + 0.65 * (N_GUIRL - 1), 1.8)) + ligne((0.7 + 0.65 * (N_GUIRL - 1), 0), (0, 0))
        pos = []
        for i in range(N_GUIRL):
            x = 0.7 + 0.65 * i
            s += dip(x, 1.8, x, 0, "L", e[i], -1) + (pt(x, 1.8, r=0.06) + pt(x, 0, r=0.06) if i < N_GUIRL - 1 else "")
            pos.append((x, 0.9))
    return s, pos


def guirlande_cours():
    s, pos = guirlande("serie", 2, True)
    s += lab(pos[2][0], 2.35, "grillée", "legR", "south")
    s += lab(2.1, -0.35, "guirlande en série : une seule lampe\\\\grillée, et toute la guirlande s’éteint", "legR", "north")
    return tikz(s)


FIGURES["c_guirlande"] = guirlande_cours()


def ordre_cours():
    s = serie(0.0, 2.3, 1.8, haut=("L",), droite=("M",), eclats=([1], [0], [0]))
    s += lab(1.15, 2.45, "lampe", "leg", "south") + lab(1.85, 0.9, "moteur", "leg", "east")
    s += serie(4.2, 2.3, 1.8, haut=("M",), droite=("L",), eclats=([0], [1], [0]))
    s += lab(5.35, 2.45, "moteur", "leg", "south") + lab(5.95, 0.9, "lampe", "leg", "east")
    s += lab(3.25, -0.3,"on échange la lampe et le moteur : la lampe brille\\\\de la même façon, le courant ne s’use pas", "legN", "north")
    return tikz(s)


FIGURES["c_ordre"] = ordre_cours()


# ###################################################################### EXERCICES
CIRC1 = {"A": ("serie", ("L", "L")), "B": ("deriv", ("L", "L")), "C": ("serie", ("L", "M")), "D": ("deriv", ("L", "M"))}


def circuits1(cor=False):
    s = ""
    for k, (n, (mode, (r1, r2))) in enumerate(CIRC1.items()):
        x0, y0 = 4.0 * (k % 2), -3.2 * (k // 2)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n"
        if mode == "serie":
            e = eclats_serie(2) if cor else [0, 0]
            s += serie(0.0, 2.4, 1.6, haut=(r1,), droite=(r2,), eclats=([e[0] if r1 == "L" else 0], [e[1] if r2 == "L" else 0], [0]))
            if cor:
                s += boucle([(0, 0), (0, 1.6), (2.4, 1.6), (2.4, 0)])
        else:
            e = eclats_deriv([True, True]) if cor else [0, 0]
            s += deriv(0.0, 1.2, 1.3, 1.6, br1=(r1,), br2=(r2,), e1=[e[0] if r1 == "L" else 0], e2=[e[1] if r2 == "L" else 0])
            if cor:
                s += boucle([(0, 0), (0, 1.6), (1.2, 1.6), (1.2, 0)]) + boucle([(0.08, 0.08), (0.08, 1.52), (2.42, 1.52), (2.42, 0.08)], "otOrange")
        s += "\\end{scope}\n"
        txt = n if not cor else f"{n} : " + ("en série" if mode == "serie" else "en dérivation")
        s += lab(x0 + 1.2, y0 - 0.35, txt, "legN" if cor else "leg", "north")
    return tikz(s)


FIGURES["en1_circuits"] = circuits1()
FIGURES["ex1_cor"] = circuits1(True)
FIGURES["ex1_cor2"] = tikz(tableau_fig([["circuit", "boucles", "montage"], ["A", "$1$", "en série"], ["B", "$2$", "en dérivation"], ["C", "$1$", "en série"],
                                         ["D", "$2$", "en dérivation"]], [1.6, 1.8, 3.0]))
PTS2 = {"A": (0.45, 2.0), "B": (2.2, 2.0), "C": (3.0, 2.0), "D": (2.2, 0.0), "E": (3.8, 0.0)}
NOEUDS2 = ("B", "D")


def circuit2(cor=0):
    s = deriv(0.0, 2.2, 1.6, 2.0, br1=("L",), br2=("M",), princ=("fil", "Kf"), noeuds=True, e1=[2] if cor else [0])
    s += lab(1.65, 2.45, "$K$", "leg", "south") + lab(3.3, 1.0, "$M$", "leg", "east")
    s += lab(1.7, 1.0, "$L$", "leg", "east") if cor != 2 else lab(0.85, 1.0, "branche\\\\de $L$", "legO", "center")
    off = {"A": (0, 0.5), "B": (0, 0.5), "C": (0, 0.5), "D": (0, -0.5), "E": (0, -0.5)}
    if cor != 2:
        for n, (x, y) in PTS2.items():
            s += repn(x, y, x + off[n][0], y + off[n][1], n)
    if cor == 1:
        for n in NOEUDS2:
            x, y = PTS2[n]
            s += f"\\draw[red!70!black,line width=1pt] ({x:.2f},{y:.2f}) circle (0.17);\n"
        s += lab(1.9, -1.0, "nœuds : B et D", "legR", "north")
    if cor == 2:
        s += f"\\draw[blue!60,line width=4pt,opacity=0.3,line join=round] (2.2,2.0) -- (0,2.0) -- (0,0) -- (2.2,0);\n"
        s += f"\\draw[otOrange,line width=4pt,opacity=0.35] (2.2,1.95) -- (2.2,0.05);\n\\draw[green!55!black,line width=4pt,opacity=0.3,line join=round] (2.2,2.0) -- (3.8,2.0) -- (3.8,0) -- (2.2,0);\n"
        s += lab(1.1, -0.3, "branche principale :\\\\pile et $K$", "legB", "north") + lab(4.25, 1.0, "branche\\\\du moteur", "legV", "west")
    return tikz(s)


FIGURES["en2_noeuds"] = circuit2()
FIGURES["ex2_cor"] = circuit2(1)
FIGURES["ex2_cor2"] = circuit2(2)


def deux_circuits3(cor=None):
    s = serie(0.0, 2.4, 1.8, eclats=([0], [0], [0]), noms=("$L_1$", "$L_2$"))
    s += deriv(3.9, 1.5, 1.5, 1.8, e1=[0], e2=[2 if cor == "deriv" else 0], noms=("$L_1$", "$L_2$"))
    s += lab(1.2, -0.3, "circuit 1", "leg", "north") + lab(5.4, -0.3, "circuit 2", "leg", "north")
    if cor:
        s += grillee(1.55, 2.4, "west") + grillee(5.4, 1.92, "south")
    return s


FIGURES["en3_grillee"] = tikz(deux_circuits3())
FIGURES["ex3_cor"] = tikz(serie(0.0, 2.6, 1.8, eclats=([0], [0], [0]), noms=("$L_1$", "$L_2$")), grillee(1.55, 2.4, "west"),
                          lab(1.3, -0.3, "une seule boucle, coupée dans $L_1$ :\\\\$L_2$ s’éteint", "legR", "north"))
FIGURES["ex3_cor2"] = tikz(deriv(0.0, 1.6, 1.6, 1.8, e1=[0], e2=[2], noms=("$L_1$", "$L_2$")), lab(1.6, 1.92, "$L_1$ grillée", "legR", "south"),
                           boucle([(0.08, 0.08), (0.08, 1.72), (3.12, 1.72), (3.12, 0.08)], "otOrange"),
                           lab(1.6, -0.3, "la boucle de $L_2$ reste fermée :\\\\$L_2$ reste allumée", "legV", "north"))
FIGURES["en4_eclat"] = eclat_cours(cor=False)
FIGURES["ex4_cor"] = eclat_cours(cor=True)
FIGURES["ex4_cor2"] = tikz(tableau_fig([["circuit", "éclat de chaque lampe"], ["a : une lampe", "normal"], ["b : deux en série", "faible"], ["c : deux en dérivation", "normal"]],
                                       [3.9, 3.9]))
K5 = ("K1", "K2", "K3")                # K1 : branche principale ; K2 : branche de L1 ; K3 : branche de L2


def etats5(ouverts):
    return eclats_deriv(["K2" not in ouverts, "K3" not in ouverts], "K1" not in ouverts)


def circuit5(ouverts=(), cor=False, noms=True):
    e = etats5(ouverts) if cor else [0, 0]
    s = deriv(0.0, 1.9, 1.7, 2.2, br1=("K2" in ouverts and "K" or "Kf", "L"), br2=("K3" in ouverts and "K" or "Kf", "L"), e1=[0, e[0]], e2=[0, e[1]],
              princ=("fil", "K1" in ouverts and "K" or "Kf"))
    if noms:
        s += lab(1.425, 2.6, "$K_1$", "leg", "south") + lab(1.3, 1.65, "$K_2$", "leg", "east") + lab(3.0, 1.65, "$K_3$", "leg", "east")
        s += lab(1.3, 0.55, "$L_1$", "leg", "east") + lab(3.0, 0.55, "$L_2$", "leg", "east")
    return s


FIGURES["en5_inter"] = tikz(circuit5())
CAS5 = [("K1",), ("K2",), ("K3",), ("K2", "K3")]


def table5():
    lignes = [["ouvert(s)", "$L_1$", "$L_2$"]]
    for c in CAS5:
        e = etats5(c)
        lignes.append([" et ".join(f"$K_{k[1]}$" for k in c), "allumée" if e[0] else "éteinte", "allumée" if e[1] else "éteinte"])
    return tikz(tableau_fig(lignes, [2.6, 2.0, 2.0]))


FIGURES["ex5_cor"] = table5()
FIGURES["ex5_cor2"] = tikz(circuit5(("K2",), True), lab(1.9, -0.3, "$K_2$ ouvert : seule $L_1$ s’éteint", "legN", "north"))
ELEM6 = [("pile", "une pile"), ("K", "deux interrupteurs"), ("L", "une lampe"), ("M", "un moteur")]


def elements6():
    s = ""
    for k, (kind, nom) in enumerate(ELEM6):
        x, y = 3.6 * (k % 2), -1.4 * (k // 2)
        s += dip(x - 0.6, y, x + 0.6, y, kind) + lab(x, y - 0.45, nom, "leg", "north")
    return tikz(s)


FIGURES["en6_elements"] = elements6()
FIGURES["ex6_cor"] = tikz(serie(0.0, 2.8, 1.8, haut=("L",), droite=("M",), bas=("Kf",), eclats=([1], [0], [0])), lab(1.4, 2.45, "$L$", "leg", "south"),
                          lab(1.4, -0.3, "montage 1 : en série", "legN", "north"))
FIGURES["ex6_cor2"] = tikz(deriv(0.0, 2.0, 1.6, 1.8, br1=("L",), br2=("M",), princ=("Kf",), e1=[2]), lab(1.55, 1.0, "$L$", "leg", "east"),
                           lab(1.0, 2.3, "interrupteur général", "leg", "south"), lab(1.8, -0.3, "montage 2 : en dérivation,\\\\un interrupteur commande tout", "legN", "north"))
FIGURES["ex6_cor3"] = tikz(deriv(0.0, 1.6, 1.8, 2.2, br1=("Kf", "L"), br2=("Kf", "M"), e1=[0, 2]), lab(1.15, 0.55, "$L$", "leg", "east"),
                           lab(1.7, -0.3, "montage 3 : en dérivation,\\\\un interrupteur par branche", "legN", "north"))
GR7 = 2


def guirlande_fig(mode, cor):
    s, pos = guirlande(mode, GR7, cor)
    if cor:
        x, y = pos[GR7]
        s += lab(x, 2.35, "grillée", "legR", "south") if mode == "serie" else lab(x, 2.15, "grillée", "legR", "south")
    return s


FIGURES["en7_guirlande"] = tikz(guirlande_fig("serie", False), lab(2.1, -0.35, "guirlande en série : toutes les lampes sont éteintes", "leg", "north"))
FIGURES["ex7_cor"] = tikz(guirlande_fig("serie", True), lab(2.1, -0.35, "une lampe grillée ouvre la boucle unique :\\\\toute la guirlande s’éteint", "legR", "north"))
FIGURES["ex7_cor2"] = tikz(guirlande_fig("deriv", True), lab(2.3, -0.35, "en dérivation : seule la lampe grillée\\\\reste éteinte", "legV", "north"))
FIGURES["en8_maison"] = maison()
FIGURES["ex8_cor"] = tikz(maison(cor=True).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""),
                          lab(3.15, -0.55, "trois boucles indépendantes", "legV", "north"))
FIGURES["ex8_cor2"] = tikz(maison(cor=False, eteint=0).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""),
                           lab(3.15, -0.55, "interrupteur de la lampe ouvert : seule la lampe\\\\s’éteint, la télévision et le réfrigérateur marchent", "legN", "north"))
FIGURES["en9_jouet"] = tikz(serie(0.0, 2.8, 1.8, haut=("L",), droite=("M",), bas=("Kf",)), lab(1.4, 2.45, "$L$", "leg", "south"),
                            lab(1.4, -0.45, "interrupteur", "leg", "north"))
FIGURES["ex9_cor"] = tikz(deriv(0.0, 1.6, 1.8, 2.2, br1=("Kf", "L"), br2=("K", "M"), e1=[0, 2]), lab(1.15, 0.55, "$L$", "leg", "east"),
                          lab(1.7, -0.3, "un interrupteur par branche :\\\\lampe et moteur indépendants", "legV", "north"))
FIGURES["ex9_cor2"] = tikz(deriv(0.0, 2.0, 1.8, 2.2, br1=("Kf", "L"), br2=("Kf", "M"), e1=[0, 2], princ=("Kf",)), lab(1.55, 0.55, "$L$", "leg", "east"),
                           lab(1.0, 2.7, "interrupteur général", "leg", "south"),
                           lab(1.9, -0.3, "l’interrupteur général, dans la branche\\\\principale, commande tout", "legN", "north"))


def boites10():
    s = ""
    for k in range(2):
        x0 = 3.8 * k
        s += f"\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.9pt,rounded corners=3pt] ({x0:.2f},0) rectangle ({x0 + 3.0:.2f},1.4);\n"
        s += f"\\node[legG,font=\\otRegular\\fontsize{{18}}{{20}}\\selectfont] at ({x0 + 1.5:.2f},0.7) {{?}};\n"
        for j, xl in enumerate((x0 + 0.8, x0 + 2.2)):
            s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({xl - 0.14:.2f},1.4) rectangle ({xl + 0.14:.2f},1.65);\n"
            s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] ({xl:.2f},1.95) circle (0.3);\n"
            s += lab(xl, 2.35, f"$L_{j + 1}$", "leg", "south")
        s += lab(x0 + 1.5, -0.12, f"boîte {k + 1}", "leg", "north")
    return tikz(s)


FIGURES["en10_boites"] = boites10()
FIGURES["ex10_cor"] = tikz(deriv(0.0, 1.6, 1.6, 1.8, e1=[2], e2=[2], noms=("$L_1$", "$L_2$")), lab(1.6, -0.3, "boîte 1 : en dérivation", "legV", "north"))
FIGURES["ex10_cor2"] = tikz(serie(0.0, 2.6, 1.8, eclats=([1], [1], [0]), noms=("$L_1$", "$L_2$")), lab(1.3, -0.3, "boîte 2 : en série", "legO", "north"))
