# -*- coding: utf-8 -*-
"""Figures de la notion « Les combustions » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : triangle du feu (combustible, comburant = dioxygène, source de chaleur) ; flamme toujours dirigée vers le haut ;
combustion complète = flamme bleue (virole ouverte), incomplète = flamme jaune qui dépose de la suie ; tests de l'eau
(sulfate de cuivre anhydre) et du dioxyde de carbone (eau de chaux) ; équations dessinées molécule par molécule et
ajustées (la vérification recompte les boules) ; effet de serre : lumière visible reçue, infrarouge émis par le sol et
en partie renvoyé par les gaz à effet de serre. Les énoncés ne portent pas la réponse.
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
\usetikzlibrary{decorations.pathreplacing,decorations.pathmorphing}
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


# ###################################################################### AIDES REPRISES DE 536 (verrerie, tests)
CHAUX, TROUBLE, SULF_BLANC, SULF_BLEU, ROUILLE = "cyan!6", "otInk!22", "white", "blue!55", "brown!60!orange"


def tube(x, y, liq=None, niveau=1.0, h=2.0, w=0.5, trouble=False, bouchon=False):
    """Tube à essai : fond arrondi en (x, y) ; liquide jusqu'à « niveau » (cm au-dessus du fond)."""
    r = w / 2
    s = ""
    if liq:
        col = TROUBLE if trouble else liq
        s += f"\\fill[{col}] ({x - r + 0.03:.2f},{y + r:.2f}) arc[start angle=180,end angle=360,radius={r - 0.03:.2f}] -- ({x + r - 0.03:.2f},{y + niveau:.2f}) -- ({x - r + 0.03:.2f},{y + niveau:.2f}) -- cycle;\n"
        s += f"\\draw[cyan!45!black,line width=0.5pt] ({x - r + 0.03:.2f},{y + niveau:.2f}) -- ({x + r - 0.03:.2f},{y + niveau:.2f});\n"
        if trouble:
            for dx, dy in ((-0.1, 0.25), (0.08, 0.4), (-0.05, 0.6), (0.1, 0.18), (0.0, 0.8)):
                if dy < niveau - 0.05:
                    s += f"\\fill[white] ({x + dx:.2f},{y + dy:.2f}) circle (0.025);\n"
    s += f"\\draw[verre,line width=0.9pt] ({x - r:.2f},{y + h:.2f}) -- ({x - r:.2f},{y + r:.2f}) arc[start angle=180,end angle=360,radius={r:.2f}] -- ({x + r:.2f},{y + h:.2f});\n"
    if bouchon:
        s += f"\\filldraw[fill=brown!45,draw=brown!60!black,line width=0.5pt] ({x - r - 0.04:.2f},{y + h - 0.05:.2f}) rectangle ({x + r + 0.04:.2f},{y + h + 0.22:.2f});\n"
    return s


def support(x, y):
    return ""


def coupelle_poudre(x, y, col, bleu_part=0.0):
    s = f"\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] ({x - 0.55:.2f},{y + 0.25:.2f}) -- ({x - 0.4:.2f},{y:.2f}) -- ({x + 0.4:.2f},{y:.2f}) -- ({x + 0.55:.2f},{y + 0.25:.2f});\n"
    s += f"\\filldraw[fill={col},draw=otInk!40,line width=0.4pt] ({x - 0.32:.2f},{y + 0.04:.2f}) .. controls ({x - 0.1:.2f},{y + 0.32:.2f}) and ({x + 0.1:.2f},{y + 0.32:.2f}) .. ({x + 0.32:.2f},{y + 0.04:.2f}) -- cycle;\n"
    if bleu_part:
        s += f"\\fill[{SULF_BLEU}] ({x:.2f},{y + 0.12:.2f}) ellipse (0.16 and 0.07);\n"
    return s


def compte_gouttes(x, y, liq="cyan!25"):
    """Compte-gouttes vertical, pointe en (x, y) ; une goutte juste en dessous."""
    s = f"\\fill[{liq}] ({x - 0.07:.2f},{y + 0.15:.2f}) rectangle ({x + 0.07:.2f},{y + 0.6:.2f});\n"
    s += f"\\draw[verre] ({x - 0.09:.2f},{y + 1.3:.2f}) -- ({x - 0.09:.2f},{y + 0.18:.2f}) -- ({x - 0.03:.2f},{y:.2f}) -- ({x + 0.03:.2f},{y:.2f}) -- ({x + 0.09:.2f},{y + 0.18:.2f}) -- ({x + 0.09:.2f},{y + 1.3:.2f});\n"
    s += f"\\filldraw[fill=red!55!black,draw=red!35!black,line width=0.5pt] ({x:.2f},{y + 1.55:.2f}) ellipse (0.16 and 0.28);\n"
    s += f"\\filldraw[fill={liq},draw=cyan!50!black,line width=0.5pt] ({x:.2f},{y - 0.1:.2f}) .. controls ({x + 0.07:.2f},{y - 0.18:.2f}) and ({x + 0.08:.2f},{y - 0.28:.2f}) .. ({x:.2f},{y - 0.3:.2f}) .. controls ({x - 0.08:.2f},{y - 0.28:.2f}) and ({x - 0.07:.2f},{y - 0.18:.2f}) .. ({x:.2f},{y - 0.1:.2f});\n"
    return s


def flamme(x, y, h=0.45, w=0.18):
    s = f"\\filldraw[fill=orange!70!yellow,draw=orange!80!red,line width=0.5pt] ({x:.3f},{y:.3f}) .. controls ({x - w:.3f},{y + 0.3 * h:.3f}) and ({x - 0.4 * w:.3f},{y + 0.75 * h:.3f}) .. ({x:.3f},{y + h:.3f}) .. controls ({x + 0.4 * w:.3f},{y + 0.75 * h:.3f}) and ({x + w:.3f},{y + 0.3 * h:.3f}) .. ({x:.3f},{y:.3f});\n"
    s += f"\\fill[yellow!60] ({x:.3f},{y + 0.3 * h:.3f}) ellipse ({0.35 * w:.3f} and {0.25 * h:.3f});\n"
    return s


def buchette(x, y, etat="incandescente", angle=0):
    """Bûchette verticale, extrémité basse en (x, y) : incandescente (point rouge) ou enflammée."""
    s = f"\\draw[brown!55!orange,line width=2.6pt,line cap=round] ({x:.2f},{y + 0.08:.2f}) -- ({x:.2f},{y + 1.7:.2f});\n"
    if etat == "incandescente":
        s += f"\\fill[red!80!orange] ({x:.2f},{y + 0.06:.2f}) circle (0.07);\n\\fill[black!70] ({x:.2f},{y + 0.18:.2f}) circle (0.045);\n"
    else:
        s += flamme(x, y - 0.04, 0.55, 0.2)
    return s


def bougie(x, y, h=0.9, allumee=True):
    s = f"\\filldraw[fill=yellow!25,draw=otInk!70,line width=0.6pt] ({x - 0.15:.2f},{y:.2f}) rectangle ({x + 0.15:.2f},{y + h:.2f});\n"
    s += f"\\draw[black!80,line width=0.8pt] ({x:.2f},{y + h:.2f}) -- ({x:.2f},{y + h + 0.1:.2f});\n"
    if allumee:
        s += flamme(x, y + h + 0.06, 0.4, 0.13)
    return s


def clou(x, y, rouille=False, l=1.1):
    col = ROUILLE if rouille else "otInk!45"
    s = f"\\fill[{col}] ({x - 0.05:.2f},{y + 0.12:.2f}) rectangle ({x + 0.05:.2f},{y + l:.2f});\n"
    s += f"\\fill[{col}] ({x - 0.05:.2f},{y + 0.12:.2f}) -- ({x:.2f},{y:.2f}) -- ({x + 0.05:.2f},{y + 0.12:.2f}) -- cycle;\n"
    s += f"\\fill[{col}] ({x - 0.14:.2f},{y + l:.2f}) rectangle ({x + 0.14:.2f},{y + l + 0.07:.2f});\n"
    if rouille:
        for dy in (0.3, 0.55, 0.8):
            s += f"\\fill[brown!75!black] ({x + 0.02:.2f},{y + dy:.2f}) circle (0.03);\n"
    return s


def bulles(x, y, h, n=6, graine=1, w=0.5):
    rnd = random.Random(graine)
    s = ""
    for k in range(n):
        s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.4pt] ({x + rnd.uniform(-w / 2, w / 2):.2f},{y + 0.1 + k * h / n:.2f}) circle ({rnd.uniform(0.035, 0.065):.3f});\n"
    return s


def cadre(x, y, w=2.7, h=2.3):
    return f"\\draw[cadre] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"


def bouteille_ballon(x, y, gonfle=False, liq="cyan!14", poudre=False, ballon=True):
    """Bouteille fermée par un ballon de baudruche (gonflé ou non), posée en (x, y)."""
    s = f"\\fill[{liq}] ({x - 0.38:.2f},{y + 0.05:.2f}) rectangle ({x + 0.38:.2f},{y + 0.6:.2f});\n"
    if poudre:
        s += f"\\fill[white!85!otInk] ({x - 0.3:.2f},{y + 0.05:.2f}) rectangle ({x + 0.3:.2f},{y + 0.14:.2f});\n"
    s += (f"\\draw[otInk!70,line width=0.8pt,rounded corners=3pt] ({x - 0.12:.2f},{y + 1.6:.2f}) -- ({x - 0.12:.2f},{y + 1.35:.2f}) "
          f"-- ({x - 0.42:.2f},{y + 1.05:.2f}) -- ({x - 0.42:.2f},{y:.2f}) -- ({x + 0.42:.2f},{y:.2f}) -- ({x + 0.42:.2f},{y + 1.05:.2f}) "
          f"-- ({x + 0.12:.2f},{y + 1.35:.2f}) -- ({x + 0.12:.2f},{y + 1.6:.2f});\n")
    if not ballon:
        pass
    elif gonfle:
        s += f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] ({x:.2f},{y + 2.05:.2f}) ellipse (0.42 and 0.5);\n"
    else:
        s += f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] ({x - 0.14:.2f},{y + 1.55:.2f}) -- ({x + 0.14:.2f},{y + 1.55:.2f}) -- ({x + 0.08:.2f},{y + 1.95:.2f}) -- ({x - 0.08:.2f},{y + 1.95:.2f}) -- cycle;\n"
    return s


# ###################################################################### PROPRE AU CHAPITRE (combustions)
COMB, COMBUR, CHAL = "brown!70!orange", "blue!65!black", "red!70!black"
HUILE = "yellow!55!orange!45"
G_EXTRA = {"C4H10": [("H", -0.86, 0.0), ("H", -0.68, 0.27), ("H", -0.19, 0.29), ("H", 0.19, 0.29), ("H", 0.68, 0.27), ("H", 0.86, 0.0),
                     ("C", -0.57, 0.0), ("C", -0.19, 0.0), ("C", 0.19, 0.0), ("C", 0.57, 0.0),
                     ("H", -0.68, -0.27), ("H", -0.19, -0.29), ("H", 0.19, -0.29), ("H", 0.68, -0.27)]}
_geom_base = geom


def geom(nom):
    return G_EXTRA[nom] if nom in G_EXTRA else _geom_base(nom)


PAS["C4H10"] = 2.0
EQ_METHANE = ([(1, "CH4"), (2, "O2")], [(1, "CO2"), (2, "H2O")])
EQ_CARBONE = ([(1, "C"), (1, "O2")], [(1, "CO2")])


def legende_couleurs(x, y, els=("H", "C", "N", "O"), pas=1.5):
    s = ""
    for k, el in enumerate(els):
        s += boule(x + pas * k, y, el) + f"\\node[legP,anchor=west] at ({x + pas * k + 0.25:.2f},{y:.2f}) {{{el}}};\n"
    return s


def fmt(m):
    return str(int(m)) if abs(m - round(m)) < 1e-9 else fr(m, 1 if abs(m * 10 - round(m * 10)) < 1e-9 else 2)


def flamme_bleue(x, y, h=0.5, w=0.16):
    s = (f"\\filldraw[fill=blue!25,draw=blue!60,line width=0.5pt] ({x:.3f},{y:.3f}) .. controls ({x - w:.3f},{y + 0.3 * h:.3f}) and "
         f"({x - 0.4 * w:.3f},{y + 0.75 * h:.3f}) .. ({x:.3f},{y + h:.3f}) .. controls ({x + 0.4 * w:.3f},{y + 0.75 * h:.3f}) and "
         f"({x + w:.3f},{y + 0.3 * h:.3f}) .. ({x:.3f},{y:.3f});\n")
    s += (f"\\fill[cyan!45] ({x:.3f},{y + 0.04:.3f}) .. controls ({x - 0.55 * w:.3f},{y + 0.2 * h:.3f}) and ({x - 0.2 * w:.3f},{y + 0.4 * h:.3f}) .. "
          f"({x:.3f},{y + 0.5 * h:.3f}) .. controls ({x + 0.2 * w:.3f},{y + 0.4 * h:.3f}) and ({x + 0.55 * w:.3f},{y + 0.2 * h:.3f}) .. ({x:.3f},{y + 0.04:.3f});\n")
    return s


def croix(x, y, r=0.2):
    return (f"\\draw[red!80!black,line width=1.6pt] ({x - r:.2f},{y - r:.2f}) -- ({x + r:.2f},{y + r:.2f});\n"
            f"\\draw[red!80!black,line width=1.6pt] ({x - r:.2f},{y + r:.2f}) -- ({x + r:.2f},{y - r:.2f});\n")


def triangle_feu(x0=0.0, y0=0.0, c=3.0, textes=None, barre=None, feu=True, ep=2.4):
    """Triangle du feu : côté gauche combustible, côté droit comburant, base source de chaleur."""
    h = c * math.sqrt(3) / 2
    A, B, C = (x0, y0), (x0 + c, y0), (x0 + c / 2, y0 + h)
    cotes = {"combustible": (A, C, COMB), "comburant": (C, B, COMBUR), "chaleur": (A, B, CHAL)}
    s = ""
    for P, Q, col in cotes.values():
        s += f"\\draw[{col},line width={ep}pt,line cap=round] ({P[0]:.2f},{P[1]:.2f}) -- ({Q[0]:.2f},{Q[1]:.2f});\n"
    if textes:
        mL, mR = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), ((C[0] + B[0]) / 2, (C[1] + B[1]) / 2)
        s += f"\\node[leg,text={COMB},anchor=east] at ({mL[0] - 0.42:.2f},{mL[1]:.2f}) {{{textes[0]}}};\n"
        s += f"\\node[leg,text={COMBUR},anchor=west] at ({mR[0] + 0.42:.2f},{mR[1]:.2f}) {{{textes[1]}}};\n"
        s += f"\\node[leg,text={CHAL},anchor=north] at ({x0 + c / 2:.2f},{y0 - 0.38:.2f}) {{{textes[2]}}};\n"
    if barre:
        P, Q, _ = cotes[barre]
        s += croix((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2, 0.16 * c / 1.6 if c < 2 else 0.24)
    if feu and not barre:
        hf = 0.42 * h
        s += flamme(x0 + c / 2, y0 + 0.12 * h, hf, 0.16 * c)
    return s


def bruleur(x, y, allume=True, n=5, larg=1.0, bleu=True):
    """Brûleur de gazinière posé sur le plan de cuisson (dessus en y)."""
    s = f"\\filldraw[fill=otInk!20,draw=otInk!65,line width=0.6pt] ({x - 1.2:.2f},{y - 0.3:.2f}) rectangle ({x + 1.2:.2f},{y:.2f});\n"
    s += f"\\filldraw[fill=black!65,draw=black!80,line width=0.5pt] ({x - larg / 2:.2f},{y:.2f}) rectangle ({x + larg / 2:.2f},{y + 0.12:.2f});\n"
    if allume:
        for k in range(n):
            xx = x - larg / 2 + 0.1 + k * (larg - 0.2) / (n - 1)
            s += flamme_bleue(xx, y + 0.12, 0.3, 0.07) if bleu else flamme(xx, y + 0.12, 0.38, 0.08)
    return s


def bunsen(x, y, ouverte=True):
    """Bec Bunsen posé en (x, y) ; flamme bleue (virole ouverte) ou jaune qui fume (virole fermée)."""
    s = f"\\draw[otInk!60,line width=2.2pt] ({x - 0.5:.2f},{y + 0.1:.2f}) -- ({x - 1.0:.2f},{y + 0.1:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({x - 0.55:.2f},{y:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- ({x + 0.35:.2f},{y + 0.2:.2f}) -- ({x - 0.35:.2f},{y + 0.2:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=otInk!22,draw=otInk!75,line width=0.6pt] ({x - 0.1:.2f},{y + 0.2:.2f}) rectangle ({x + 0.1:.2f},{y + 1.6:.2f});\n"
    s += f"\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.6pt] ({x - 0.15:.2f},{y + 0.36:.2f}) rectangle ({x + 0.15:.2f},{y + 0.62:.2f});\n"
    if ouverte:
        s += f"\\fill[white] ({x:.2f},{y + 0.49:.2f}) circle (0.07);\n\\draw[otInk!80,line width=0.4pt] ({x:.2f},{y + 0.49:.2f}) circle (0.07);\n"
        s += flamme_bleue(x, y + 1.6, 0.95, 0.2)
    else:
        s += flamme(x, y + 1.6, 1.3, 0.3)
    return s


def fumee_noire(x, y):
    s = ""
    for dx, dy, rr in ((0.0, 0.0, 0.09), (0.07, 0.17, 0.1), (-0.05, 0.34, 0.11), (0.06, 0.52, 0.1)):
        s += f"\\fill[black!70,opacity=0.75] ({x + dx:.2f},{y + dy:.2f}) circle ({rr:.2f});\n"
    return s


def soucoupe(x, y, depot=False):
    """Soucoupe de porcelaine tenue par une pince, face inférieure en (x, y)."""
    s = f"\\draw[otInk!60,line width=1.6pt] ({x + 0.5:.2f},{y + 0.06:.2f}) -- ({x + 1.25:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!65,line width=0.6pt] ({x:.2f},{y + 0.06:.2f}) ellipse (0.6 and 0.1);\n"
    if depot:
        s += f"\\fill[black!80] ({x:.2f},{y:.2f}) ellipse (0.3 and 0.055);\n"
    return s


def bocal(x, y, w=1.5, h=2.1, couvercle=True, chaux=None):
    s = ""
    if chaux:
        s += f"\\fill[{TROUBLE if chaux == 'trouble' else CHAUX}] ({x - w / 2 + 0.04:.2f},{y + 0.04:.2f}) rectangle ({x + w / 2 - 0.04:.2f},{y + 0.38:.2f});\n"
        s += f"\\draw[cyan!45!black,line width=0.5pt] ({x - w / 2 + 0.04:.2f},{y + 0.38:.2f}) -- ({x + w / 2 - 0.04:.2f},{y + 0.38:.2f});\n"
        if chaux == "trouble":
            for dx, dy in ((-0.45, 0.12), (-0.2, 0.25), (0.05, 0.1), (0.3, 0.27), (0.5, 0.14), (-0.55, 0.28), (0.15, 0.2)):
                s += f"\\fill[white] ({x + dx:.2f},{y + dy:.2f}) circle (0.025);\n"
    s += f"\\draw[verre,line width=1pt,rounded corners=4pt] ({x - w / 2:.2f},{y + h:.2f}) -- ({x - w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y + h:.2f});\n"
    if couvercle:
        s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({x - w / 2 - 0.07:.2f},{y + h:.2f}) rectangle ({x + w / 2 + 0.07:.2f},{y + h + 0.14:.2f});\n"
    return s


def charbon(x, y, etat="rouge", r=0.16):
    pts = [(math.cos(a) * r * f, math.sin(a) * r * f * 0.8) for a, f in zip([i * math.pi / 4 for i in range(8)], (1.0, 0.85, 1.05, 0.9, 1.0, 0.88, 1.05, 0.92))]
    poly = " -- ".join(f"({x + px:.3f},{y + py:.3f})" for px, py in pts)
    s = f"\\filldraw[fill=black!80,draw=black,line width=0.4pt] {poly} -- cycle;\n"
    if etat == "rouge":
        s += f"\\fill[red!75!orange] ({x - 0.04:.3f},{y + 0.02:.3f}) circle ({0.45 * r:.3f});\n"
    elif etat == "vive":
        s += f"\\fill[yellow!85!orange] ({x:.3f},{y:.3f}) circle ({0.7 * r:.3f});\n\\fill[yellow!35] ({x:.3f},{y:.3f}) circle ({0.35 * r:.3f});\n"
        for k in range(8):
            a = k * math.pi / 4 + math.pi / 8
            s += (f"\\draw[orange!90!yellow,line width=0.8pt] ({x + math.cos(a) * (r + 0.09):.3f},{y + math.sin(a) * (r + 0.09):.3f}) -- "
                  f"({x + math.cos(a) * (r + 0.24):.3f},{y + math.sin(a) * (r + 0.24):.3f});\n")
    return s


def cuillere(x, y_haut, y_bas, etat="rouge", r=0.16):
    """Cuillère à combustion : tige verticale de y_haut à y_bas, coupelle et morceau de charbon."""
    s = f"\\draw[otInk!70,line width=1.1pt] ({x:.2f},{y_haut:.2f}) -- ({x:.2f},{y_bas + 0.05:.2f});\n"
    s += f"\\draw[otInk!70,line width=1.6pt] ({x - 0.22:.2f},{y_haut:.2f}) -- ({x + 0.22:.2f},{y_haut:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - 0.24:.2f},{y_bas + 0.08:.2f}) arc[start angle=180,end angle=360,radius=0.24] -- cycle;\n"
    if etat:
        s += charbon(x, y_bas + 0.12, etat, r)
    return s


def verre(x, y, w_bas=0.8, w_haut=1.0, h=1.2, retourne=False, buee=False, liq=None, trouble=False):
    """Verre à boire ; retourné : ouverture en bas (y), fond en haut."""
    if retourne:
        a, b = (x - w_haut / 2, y), (x + w_haut / 2, y)
        c_, d_ = (x + w_bas / 2, y + h), (x - w_bas / 2, y + h)
        s = f"\\draw[verre,line width=1pt] ({a[0]:.2f},{a[1]:.2f}) -- ({d_[0]:.2f},{d_[1]:.2f}) -- ({c_[0]:.2f},{c_[1]:.2f}) -- ({b[0]:.2f},{b[1]:.2f});\n"
        s += f"\\draw[otInk!70,line width=2.2pt] ({d_[0]:.2f},{d_[1]:.2f}) -- ({c_[0]:.2f},{c_[1]:.2f});\n"
        if buee:
            for f, cote in ((0.25, -1), (0.45, 1), (0.6, -1), (0.8, 1), (0.85, -1), (0.35, 1)):
                yy = y + f * h
                xx = x + cote * (w_haut / 2 - (w_haut - w_bas) / 2 * f - 0.09)
                s += f"\\fill[cyan!45!black] ({xx:.2f},{yy:.2f}) circle (0.035);\n"
            for dx in (-0.25, 0.0, 0.25):
                s += f"\\fill[cyan!45!black] ({x + dx:.2f},{y + h - 0.1:.2f}) circle (0.035);\n"
        return s
    s = ""
    if liq:
        hl = 0.45
        s += f"\\fill[{TROUBLE if trouble else liq}] ({x - w_bas / 2 + 0.04:.2f},{y + 0.04:.2f}) rectangle ({x + w_bas / 2 + (w_haut - w_bas) / 2 * hl / h - 0.04:.2f},{y + hl:.2f});\n"
        s += f"\\draw[cyan!45!black,line width=0.5pt] ({x - w_bas / 2 - (w_haut - w_bas) / 2 * hl / h + 0.05:.2f},{y + hl:.2f}) -- ({x + w_bas / 2 + (w_haut - w_bas) / 2 * hl / h - 0.05:.2f},{y + hl:.2f});\n"
        if trouble:
            for dx, dy in ((-0.2, 0.12), (0.05, 0.28), (0.22, 0.15), (-0.08, 0.36), (0.15, 0.06)):
                s += f"\\fill[white] ({x + dx:.2f},{y + dy:.2f}) circle (0.025);\n"
    s += f"\\draw[verre,line width=1pt] ({x - w_haut / 2:.2f},{y + h:.2f}) -- ({x - w_bas / 2:.2f},{y:.2f}) -- ({x + w_bas / 2:.2f},{y:.2f}) -- ({x + w_haut / 2:.2f},{y + h:.2f});\n"
    s += f"\\draw[otInk!70,line width=2.2pt] ({x - w_bas / 2:.2f},{y:.2f}) -- ({x + w_bas / 2:.2f},{y:.2f});\n"
    return s


def feu_camp(x, y, etat="feu"):
    s = ""
    for dx in (-1.05, -0.6, 0.6, 1.05):
        s += f"\\filldraw[fill=otInk!35,draw=otInk!60,line width=0.5pt] ({x + dx:.2f},{y + 0.12:.2f}) ellipse (0.24 and 0.14);\n"
    if etat == "sable":
        s += (f"\\filldraw[fill=yellow!45!brown!45,draw=brown!55!black,line width=0.6pt] ({x - 0.95:.2f},{y:.2f}) .. controls ({x - 0.5:.2f},{y + 0.95:.2f}) "
              f"and ({x + 0.5:.2f},{y + 0.95:.2f}) .. ({x + 0.95:.2f},{y:.2f}) -- cycle;\n")
        for dx, dy in ((-0.4, 0.25), (-0.1, 0.45), (0.25, 0.3), (0.5, 0.15), (-0.6, 0.12), (0.05, 0.18)):
            s += f"\\fill[brown!55] ({x + dx:.2f},{y + dy:.2f}) circle (0.025);\n"
        return s
    s += f"\\draw[brown!60!black,line width=5pt,line cap=round] ({x - 0.8:.2f},{y + 0.08:.2f}) -- ({x + 0.45:.2f},{y + 0.5:.2f});\n"
    s += f"\\draw[brown!50!black,line width=5pt,line cap=round] ({x + 0.8:.2f},{y + 0.08:.2f}) -- ({x - 0.45:.2f},{y + 0.5:.2f});\n"
    if etat == "feu":
        s += flamme(x - 0.32, y + 0.3, 0.75, 0.26) + flamme(x + 0.34, y + 0.3, 0.8, 0.26) + flamme(x, y + 0.28, 1.25, 0.45)
    return s


def allumettes(x, y):
    s = f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] ({x:.2f},{y:.2f}) rectangle ({x + 0.9:.2f},{y + 0.5:.2f});\n"
    s += f"\\fill[brown!45!black] ({x:.2f},{y + 0.38:.2f}) rectangle ({x + 0.9:.2f},{y + 0.5:.2f});\n"
    s += f"\\draw[yellow!35!brown,line width=1.8pt,line cap=round] ({x + 1.15:.2f},{y + 0.05:.2f}) -- ({x + 1.5:.2f},{y + 0.75:.2f});\n"
    s += f"\\fill[red!70!black] ({x + 1.52:.2f},{y + 0.79:.2f}) circle (0.06);\n" + flamme(x + 1.53, y + 0.84, 0.42, 0.13)
    return s


def poele(x, y, feu=True, couvercle=False, gaz=True, eau=False):
    """Casserole d'huile sur un brûleur ; plan de cuisson en y."""
    s = f"\\filldraw[fill=otInk!20,draw=otInk!65,line width=0.6pt] ({x - 1.4:.2f},{y - 0.3:.2f}) rectangle ({x + 1.4:.2f},{y:.2f});\n"
    s += f"\\filldraw[fill=black!65,draw=black!80,line width=0.5pt] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.06:.2f});\n"
    if gaz:
        for k in range(5):
            s += flamme_bleue(x - 0.4 + 0.2 * k, y + 0.06, 0.16, 0.05)
    s += f"\\fill[{HUILE}] ({x - 0.86:.2f},{y + 0.26:.2f}) -- ({x + 0.86:.2f},{y + 0.26:.2f}) -- ({x + 0.92:.2f},{y + 0.5:.2f}) -- ({x - 0.92:.2f},{y + 0.5:.2f}) -- cycle;\n"
    s += f"\\draw[orange!70!black,line width=0.5pt] ({x - 0.92:.2f},{y + 0.5:.2f}) -- ({x + 0.92:.2f},{y + 0.5:.2f});\n"
    if eau:
        for dx in (-0.5, -0.1, 0.3, 0.6):
            s += f"\\filldraw[fill=cyan!55,draw=cyan!40!black,line width=0.4pt] ({x + dx:.2f},{y + 0.33:.2f}) circle (0.06);\n"
    s += f"\\draw[otInk!85,line width=1.3pt] ({x - 1.0:.2f},{y + 0.8:.2f}) -- ({x - 0.9:.2f},{y + 0.22:.2f}) -- ({x + 0.9:.2f},{y + 0.22:.2f}) -- ({x + 1.0:.2f},{y + 0.8:.2f});\n"
    s += f"\\draw[black!75,line width=3.2pt,line cap=round] ({x + 1.02:.2f},{y + 0.68:.2f}) -- ({x + 1.9:.2f},{y + 0.85:.2f});\n"
    if couvercle:
        s += (f"\\filldraw[fill=otInk!25,draw=otInk!80,line width=0.8pt] ({x - 1.08:.2f},{y + 0.8:.2f}) .. controls ({x - 0.6:.2f},{y + 1.12:.2f}) "
              f"and ({x + 0.6:.2f},{y + 1.12:.2f}) .. ({x + 1.08:.2f},{y + 0.8:.2f}) -- cycle;\n")
        s += f"\\filldraw[fill=black!70,draw=black!80,line width=0.5pt,rounded corners=1pt] ({x - 0.15:.2f},{y + 1.03:.2f}) rectangle ({x + 0.15:.2f},{y + 1.15:.2f});\n"
    elif feu:
        s += flamme(x - 0.48, y + 0.5, 0.8, 0.28) + flamme(x + 0.48, y + 0.5, 0.85, 0.28) + flamme(x, y + 0.5, 1.25, 0.42)
    return s


def lampe_alcool(x, y):
    s = f"\\fill[cyan!8] ({x - 0.5:.2f},{y + 0.05:.2f}) rectangle ({x + 0.5:.2f},{y + 0.45:.2f});\n"
    s += f"\\draw[cyan!45!black,line width=0.5pt] ({x - 0.5:.2f},{y + 0.45:.2f}) -- ({x + 0.5:.2f},{y + 0.45:.2f});\n"
    s += (f"\\draw[verre,line width=1pt] ({x - 0.55:.2f},{y:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- ({x + 0.55:.2f},{y + 0.5:.2f}) .. controls ({x + 0.55:.2f},{y + 0.85:.2f}) "
          f"and ({x + 0.25:.2f},{y + 0.9:.2f}) .. ({x + 0.15:.2f},{y + 0.95:.2f}) -- ({x - 0.15:.2f},{y + 0.95:.2f}) .. controls ({x - 0.25:.2f},{y + 0.9:.2f}) "
          f"and ({x - 0.55:.2f},{y + 0.85:.2f}) .. ({x - 0.55:.2f},{y + 0.5:.2f}) -- cycle;\n")
    s += f"\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.5pt] ({x - 0.13:.2f},{y + 0.95:.2f}) rectangle ({x + 0.13:.2f},{y + 1.1:.2f});\n"
    s += f"\\draw[otInk!35,line width=2pt] ({x:.2f},{y + 1.1:.2f}) -- ({x:.2f},{y + 1.24:.2f});\n"
    s += f"\\draw[otInk!60,line width=0.6pt] ({x:.2f},{y + 0.95:.2f}) -- ({x:.2f},{y + 0.12:.2f});\n"
    s += flamme_bleue(x, y + 1.22, 0.6, 0.17)
    return s


def bougie_balance(x, y, affiche, h_bougie=1.0, flux=False):
    s = balance(x, y, affiche)
    s += bougie(x, y + 0.63, h_bougie)
    return s


def tableau_fig(lignes, largeurs, x0=0.0, y0=0.0, entete=True, h_ligne=0.42, couleurs=None):
    s = ""
    y = y0
    for i, ligne in enumerate(lignes):
        n = max(c.count("\\\\") + 1 for c in ligne)
        h = 0.22 + h_ligne * n
        x = x0
        for j, (c, w) in enumerate(zip(ligne, largeurs)):
            fill = "otNavy!10" if (entete and i == 0) or j == 0 else "white"
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({x:.2f},{y - h:.2f}) rectangle ({x + w:.2f},{y:.2f});\n"
            st = "legN" if (entete and i == 0) else ("leg" if not couleurs else couleurs.get((i, j), "leg"))
            s += f"\\node[{st}] at ({x + w / 2:.2f},{y - h / 2:.2f}) {{{c}}};\n"
            x += w
        y -= h
    return s


def barres2(reactifs, produits, unite="g", k=0.06, noms=True):
    """Barres de masses (réactifs en haut, produits en bas) avec les sommes écrites."""
    s = ""
    for ligne, yb, titre in ((reactifs, 0.7, "réactifs"), (produits, 0.0, "produits")):
        x = 0.0
        for nom, m, c in ligne:
            s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] ({x:.3f},{yb:.2f}) rectangle ({x + m * k:.3f},{yb + 0.45:.2f});\n"
            x += m * k
        tot = sum(m for _, m, _ in ligne)
        txt = (" + ".join(fmt(m) for _, m, _ in ligne) + f" = {fmt(tot)}") if len(ligne) > 1 else fmt(tot)
        s += f"\\node[leg,anchor=west] at ({x + 0.12:.3f},{yb + 0.22:.2f}) {{${txt}$ {unite}}};\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{yb + 0.22:.2f}) {{{titre}}};\n"
    if noms:
        for ligne, yl in ((reactifs, -0.62), (produits, -1.05)):
            xl = -1.6
            for nom, m, c in ligne:
                s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.4pt] ({xl:.2f},{yl - 0.13:.2f}) rectangle ({xl + 0.3:.2f},{yl + 0.12:.2f});\n"
                s += f"\\node[legP,anchor=west] at ({xl + 0.35:.2f},{yl:.2f}) {{{nom}}};\n"
                xl += 0.75 + 0.19 * len(nom)
    return s


# ###################################################################### COURS
def triangle_cours():
    s = triangle_feu(0, 0, 3.0, ("combustible :\\\\bois, gaz,\\\\cire, essence…", "comburant :\\\\le dioxygène\\\\de l’air",
                                 "source de chaleur : flamme, étincelle"))
    return tikz(s)


FIGURES["c_triangle"] = triangle_cours()


def eteindre_cours():
    s = ""
    for i, (barre, txt) in enumerate((("combustible", "fermer le gaz :\\\\plus de\\\\combustible"),
                                      ("comburant", "couvrir le feu :\\\\plus de\\\\dioxygène"),
                                      ("chaleur", "arroser d’eau :\\\\le feu est\\\\refroidi"))):
        x0 = 3.1 * i
        s += triangle_feu(x0, 0.0, 1.7, None, barre=barre, ep=2.0)
        s += f"\\node[leg,anchor=north] at ({x0 + 0.85:.2f},-0.4) {{{txt}}};\n"
    return tikz(s)


FIGURES["c_eteindre"] = eteindre_cours()


def carbone_cours(trois=True, apres_txt=True):
    s = cuillere(0.0, 2.4, 0.9, "rouge")
    s += "\\node[leg,anchor=north] at (0.0,0.5) {à l’air libre :\\\\le charbon\\\\rougeoie};\n"
    s += bocal(3.1, 0.55, couvercle=True) + cuillere(3.1, 3.0, 1.35, "vive")
    s += "\\node[leg,anchor=north] at (3.1,0.49) {dans du\\\\dioxygène pur :\\\\il brille vivement};\n"
    if trois:
        s += bocal(6.2, 0.55, couvercle=True, chaux="trouble")
        s += "\\node[leg,anchor=north] at (6.2,0.49) {eau de chaux\\\\ajoutée et agitée :\\\\elle se trouble};\n"
    return tikz(s)


FIGURES["c_carbone_exp"] = carbone_cours()
FIGURES["c_eq_carbone"] = tikz(equation(*EQ_CARBONE))


def tests_methane_cours():
    s = bruleur(0.0, 0.0) + verre(0.0, 0.62, retourne=True, buee=True)
    s += "\\draw[rappel] (0.55,1.5) -- (1.05,1.75);\n\\node[leg,anchor=west] at (1.07,1.75) {buée};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.36) {verre froid retourné\\\\au-dessus de la flamme :\\\\de la buée se dépose};\n"
    s += verre(4.2, -0.1, liq=CHAUX, trouble=True)
    s += "\\node[leg,anchor=north] at (4.2,-0.36) {on verse de l’eau\\\\de chaux dans le verre\\\\et on agite : trouble};\n"
    return tikz(s)


FIGURES["c_tests_methane"] = tests_methane_cours()
FIGURES["c_eq_methane"] = tikz(equation(*EQ_METHANE))


XB = 4.0


def bunsen_cours(cor=True, soucoupes=False):
    s = bunsen(0.0, 0.0, True) + bunsen(XB, 0.0, False)
    if soucoupes:
        s += soucoupe(0.0, 2.6, depot=False) + soucoupe(XB, 2.95, depot=True)
    else:
        s += fumee_noire(XB + 0.02, 3.0)
    if cor:
        s += "\\node[leg,anchor=north] at (0.0,-0.06) {virole ouverte :\\\\flamme bleue,\\\\combustion\\\\complète};\n"
        s += f"\\node[leg,anchor=north] at ({XB},-0.06) {{virole fermée :\\\\flamme jaune\\\\qui fume, combustion\\\\incomplète}};\n"
    return s


FIGURES["c_bunsen"] = tikz(bunsen_cours())


def bougie_cours():
    s = bougie_balance(0.0, 0.0, "$85{,}0$ g", 1.1) + bougie_balance(3.6, 0.0, "$83{,}8$ g", 0.85)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {au début};\n\\node[leg,anchor=north] at (3.6,-0.06) {après 30 minutes};\n"
    for dx in (-0.25, 0.25):
        s += f"\\draw[flG] ({3.6 + dx:.2f},2.15) -- ({3.6 + 1.6 * dx:.2f},2.75);\n"
    s += "\\node[legG,anchor=south] at (3.6,2.8) {gaz qui s’échappent};\n"
    return tikz(s)


FIGURES["c_bougie_balance"] = bougie_cours()


def serre():
    s = "\\fill[cyan!10] (0,2.2) rectangle (6.4,2.75);\n"
    s += "\\fill[brown!35] (0,0) rectangle (6.4,0.35);\n\\fill[green!45!black!55] (0,0.35) rectangle (6.4,0.42);\n"
    s += soleil(0.45, 3.65)
    s += "\\draw[yellow!70!orange,line width=1.6pt,-{Stealth[length=2.6mm]}] (0.85,3.3) -- (2.0,0.5);\n"
    s += "\\node[leg,anchor=east] at (1.05,1.5) {lumière\\\\du Soleil};\n"
    s += "\\draw[red!70!black,line width=1.2pt,decorate,decoration={snake,amplitude=0.6mm,segment length=2.2mm,post length=2.5mm}," \
         "-{Stealth[length=2.3mm]}] (2.9,0.5) -- (3.3,2.12);\n"
    s += "\\draw[red!70!black,line width=1.2pt,decorate,decoration={snake,amplitude=0.6mm,segment length=2.2mm,post length=2.5mm}," \
         "-{Stealth[length=2.3mm]}] (3.75,2.12) -- (4.15,0.5);\n"
    s += "\\draw[red!70!black,line width=1.2pt,decorate,decoration={snake,amplitude=0.6mm,segment length=2.2mm,post length=2.5mm}," \
         "-{Stealth[length=2.3mm]}] (5.3,0.5) -- (5.75,3.6);\n"
    s += "\\node[legR,anchor=north] at (3.2,-0.06) {infrarouge émis par le sol chauffé ;\\\\les gaz à effet de serre en renvoient\\\\une partie vers le sol};\n"
    s += "\\node[legN,anchor=south] at (2.75,2.82) {couche de gaz\\\\à effet de serre};\n"
    s += "\\node[legP,anchor=west] at (5.95,3.55) {vers\\\\l’espace};\n"
    return tikz(s)


FIGURES["c_serre"] = serre()


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : le feu de camp
def feu1():
    s = feu_camp(0.0, 0.0, "feu") + allumettes(1.7, 0.0)
    s += "\\node[leg,anchor=north] at (0.0,-0.1) {feu de camp};\n\\node[leg,anchor=north] at (2.45,-0.1) {allumettes};\n"
    return tikz(s)


FIGURES["en1_feu"] = feu1()
FIGURES["ex1_cor"] = tikz(triangle_feu(0, 0, 3.0, ("combustible :\\\\le bois", "comburant :\\\\le dioxygène\\\\de l’air",
                                                     "source de chaleur : l’allumette")))


def sable1():
    s = feu_camp(0.0, 0.0, "sable")
    s += "\\node[leg,anchor=north] at (0.0,-0.1) {feu recouvert\\\\de sable};\n"
    s += triangle_feu(2.3, 0.0, 1.8, None, barre="comburant", ep=2.0)
    s += "\\node[leg,anchor=north] at (3.2,-0.4) {le sable empêche\\\\l’air d’arriver :\\\\plus de dioxygène};\n"
    return tikz(s)


FIGURES["ex1_cor2"] = sable1()


# ---------------------------------------------------------------------- ex2 : l'huile qui s'enflamme
def poele2():
    s = poele(0.0, 0.0, feu=True)
    for i, txt in enumerate(("A : verser\\\\un verre\\\\d’eau", "B : poser un\\\\couvercle et\\\\couper le gaz", "C : souffler\\\\fort sur\\\\les flammes")):
        x = -2.8 + 2.8 * i
        s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.6pt,rounded corners=3pt] ({x - 1.3:.2f},-2.2) rectangle ({x + 1.3:.2f},-0.7);\n"
        s += f"\\node[leg] at ({x:.2f},-1.45) {{{txt}}};\n"
    return tikz(s)


FIGURES["en2_poele"] = poele2()


def couvercle2():
    s = poele(0.0, 0.0, feu=False, couvercle=True, gaz=False)
    s += "\\node[legV,anchor=north] at (0.2,-0.4) {B : le couvercle prive\\\\l’huile de dioxygène ; le gaz\\\\coupé, l’huile n’est plus chauffée};\n"
    return tikz(s)


FIGURES["ex2_cor"] = couvercle2()


def eau2():
    s = poele(0.0, 0.0, feu=True, eau=True, gaz=True)
    for dx, dy, ax, ay in ((-0.95, 1.5, -1.45, 1.95), (0.95, 1.6, 1.45, 2.05), (-0.6, 1.95, -0.85, 2.45)):
        s += f"\\fill[orange!85!red] ({dx:.2f},{dy:.2f}) circle (0.06);\n\\draw[flR] ({dx * 1.05:.2f},{dy + 0.08:.2f}) -- ({ax:.2f},{ay:.2f});\n"
    s += "\\draw[rappel] (-0.5,0.33) -- (-2.0,0.5);\n\\node[leg,anchor=east] at (-2.02,0.5) {eau au fond :\\\\plus dense\\\\que l’huile};\n"
    s += "\\node[legR,anchor=north] at (0.2,-0.4) {A : l’eau se vaporise d’un coup\\\\et projette l’huile enflammée};\n"
    return tikz(s)


FIGURES["ex2_cor2"] = eau2()


# ---------------------------------------------------------------------- ex3 : la lampe à alcool
def lampe3():
    s = lampe_alcool(0.0, 0.0) + verre(0.0, 2.0, retourne=True, buee=True)
    s += "\\draw[rappel] (0.5,2.75) -- (1.05,2.95);\n\\node[leg,anchor=west] at (1.07,2.95) {verre froid :\\\\de la buée\\\\apparaît};\n"
    s += "\\node[leg,anchor=west] at (0.75,0.55) {lampe à alcool};\n"
    return tikz(s)


FIGURES["en3_lampe"] = lampe3()


def tests3():
    s = coupelle_poudre(0.0, 0.0, SULF_BLEU)
    s += tube(4.0, 0.0, CHAUX, 1.0, h=2.0, trouble=True) + "\\draw[otInk!75,line width=1.4pt] (4.0,2.6) -- (4.0,0.3);\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {buée sur le sulfate\\\\de cuivre anhydre :\\\\il bleuit (eau)};\n"
    s += "\\node[leg,anchor=north] at (4.0,-0.06) {gaz dans l’eau\\\\de chaux : elle\\\\se trouble (dioxyde\\\\de carbone)};\n"
    return tikz(s)


FIGURES["ex3_cor"] = tests3()
FIGURES["ex3_cor2"] = tikz(tableau_fig([["atome", "produit", "il vient de"],
                                        ["C", "dioxyde\\\\de carbone", "l’alcool"],
                                        ["H", "eau", "l’alcool"],
                                        ["O", "les deux\\\\produits", "le dioxygène\\\\(et peut-être\\\\l’alcool)"]], [1.3, 2.6, 2.9]))


# ---------------------------------------------------------------------- ex4 : le charbon dans le dioxygène
FIGURES["en4_flacon"] = carbone_cours(trois=False)


def flacon4():
    s = bocal(0.0, 0.0, couvercle=True, chaux="trouble") + cuillere(0.0, 2.45, 0.8, "eteint", 0.09)
    s += "\\draw[rappel] (0.6,0.2) -- (1.15,0.45);\n\\node[leg,anchor=west] at (1.17,0.45) {eau de chaux\\\\troublée : dioxyde\\\\de carbone};\n"
    s += "\\draw[rappel] (0.2,0.95) -- (1.15,1.75);\n\\node[leg,anchor=west] at (1.17,1.75) {morceau de charbon\\\\plus petit};\n"
    return tikz(s)


FIGURES["ex4_cor"] = flacon4()
FIGURES["ex4_cor2"] = tikz(equation(*EQ_CARBONE))

# ---------------------------------------------------------------------- ex5 : la gazinière
FIGURES["en5_gaz"] = tikz(equation(*EQ_METHANE, decompte=False))
FIGURES["ex5_cor"] = tikz(equation(*EQ_METHANE))
FIGURES["ex5_cor2"] = tikz(barres2([("méthane", 16, "otInk!25"), ("dioxygène", 64, "red!35")],
                                   [("dioxyde de carbone", 44, "otInk!45"), ("eau", 36, "cyan!30")], k=0.055))


# ---------------------------------------------------------------------- ex6 : le réchaud de camping
def cartouche_camping(x, y):
    s = (f"\\filldraw[fill=blue!45,draw=blue!40!black,line width=0.7pt] ({x - 0.55:.2f},{y:.2f}) -- ({x - 0.55:.2f},{y + 0.8:.2f}) "
         f".. controls ({x - 0.55:.2f},{y + 1.15:.2f}) and ({x + 0.55:.2f},{y + 1.15:.2f}) .. ({x + 0.55:.2f},{y + 0.8:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- cycle;\n")
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({x - 0.12:.2f},{y + 1.06:.2f}) rectangle ({x + 0.12:.2f},{y + 1.3:.2f});\n"
    return s


def butane6():
    s = cartouche_camping(0.0, 0.0)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {cartouche\\\\de butane};\n"
    s += molecule(3.2, 0.75, "C4H10", 1.3)
    s += "\\node[leg,anchor=north] at (3.2,-0.06) {molécule de butane};\n"
    s += legende_couleurs(2.3, 1.75, ("H", "C"))
    return tikz(s)


FIGURES["en6_butane"] = butane6()


def butane6_cor():
    s = molecule(0.0, 0.0, "C4H10", 1.6)
    s += "\\node[leg,anchor=north] at (0.0,-0.82) {$4$ atomes C (noirs)\\\\et $10$ atomes H (blancs)\\\\formule $\\mathrm{C_4H_{10}}$ : $14$ atomes};\n"
    COMPTES["butane"] = dict(compte(["C4H10"]))
    return tikz(s)


FIGURES["ex6_cor"] = butane6_cor()
FIGURES["ex6_cor2"] = tikz(tableau_fig([["atome", "à gauche", "à droite"],
                                        ["C", "$2 \\times 4 = 8$", "$8 \\times 1 = 8$"],
                                        ["H", "$2 \\times 10 = 20$", "$10 \\times 2 = 20$"],
                                        ["O", "$13 \\times 2 = 26$", "$8 \\times 2 + 10 = 26$"]], [1.3, 2.6, 3.2]))


# ---------------------------------------------------------------------- ex7 : flamme bleue, flamme jaune
def bunsen7(cor=False):
    s = bunsen_cours(cor=False, soucoupes=True)
    if cor:
        s += "\\node[legB,anchor=north] at (0.0,-0.06) {A : flamme bleue,\\\\combustion\\\\complète};\n"
        s += "\\node[legO,anchor=north] at (4.0,-0.06) {B : flamme jaune,\\\\combustion\\\\incomplète};\n"
        s += "\\draw[rappel] (4.25,2.9) -- (4.95,2.4);\n\\node[leg,anchor=north] at (5.15,2.38) {suie :\\\\carbone};\n"
    else:
        s += "\\node[leg,anchor=north] at (0.0,-0.06) {A : virole\\\\ouverte};\n\\node[leg,anchor=north] at (4.0,-0.06) {B : virole\\\\fermée};\n"
    return tikz(s)


FIGURES["en7_bunsen"] = bunsen7()
FIGURES["ex7_cor"] = bunsen7(cor=True)
FIGURES["ex7_cor2"] = tikz(tableau_fig([["", "flamme bleue", "flamme jaune"],
                                        ["air", "entre par\\\\la virole", "n’entre pas"],
                                        ["dioxygène", "suffisant", "insuffisant"],
                                        ["combustion", "complète", "incomplète"],
                                        ["produits", "dioxyde de\\\\carbone, eau", "en plus : suie,\\\\monoxyde de\\\\carbone"]],
                                       [2.3, 2.75, 3.0]))


# ---------------------------------------------------------------------- ex8 : maux de tête dans la salle de bain
def salle8():
    s = "\\draw[otInk!60,line width=0.8pt] (-0.4,-0.9) -- (6.0,-0.9);\n\\draw[otInk!60,line width=0.8pt] (-0.4,3.2) -- (6.0,3.2);\n"
    # chauffe-eau
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt,rounded corners=3pt] (0.2,1.0) rectangle (1.5,2.6);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] (0.65,2.6) rectangle (1.05,3.2);\n"
    s += "\\filldraw[fill=black!10,draw=otInk!70,line width=0.5pt] (0.55,1.25) rectangle (1.15,1.75);\n" + flamme(0.85, 1.3, 0.4, 0.14)
    s += "\\draw[otInk!60,line width=1.4pt] (0.55,1.0) -- (0.55,0.55);\n\\draw[otInk!60,line width=1.4pt] (1.15,1.0) -- (1.15,0.55);\n"
    s += "\\node[leg,anchor=north] at (0.85,0.5) {chauffe-eau\\\\à gaz};\n"
    # fenêtre fermée
    s += "\\filldraw[fill=cyan!8,draw=otInk!75,line width=0.9pt] (2.3,1.4) rectangle (3.5,2.7);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (2.9,1.4) -- (2.9,2.7);\n\\draw[otInk!75,line width=0.9pt] (2.3,2.05) -- (3.5,2.05);\n"
    s += "\\node[leg,anchor=north] at (2.9,1.33) {fenêtre\\\\fermée};\n"
    s += personnage(4.9, -0.9, 2.6)
    s += "\\node[leg,anchor=west] at (5.5,1.3) {maux de tête,\\\\vertiges};\n"
    return tikz(s)


FIGURES["en8_salle"] = salle8()


def reactifs8():
    s = ""
    for j, (titre, n_o2, st) in enumerate((("complète", 4, "legB"), ("incomplète", 3, "legO"))):
        y = -1.25 * j
        x = 0.0
        for _ in range(2):
            s += molecule(x + 0.42, y, "CH4")
            x += 0.85
        s += f"\\node[leg] at ({x + 0.2:.2f},{y:.2f}) {{$+$}};\n"
        x += 0.4
        for _ in range(n_o2):
            s += molecule(x + 0.47, y, "O2")
            x += 0.95
        s += f"\\node[{st},anchor=east] at (-0.15,{y:.2f}) {{{titre} :}};\n"
        s += f"\\node[legP,anchor=north] at ({x / 2:.2f},{y - 0.32:.2f}) {{$2$ molécules de méthane, ${n_o2}$ de dioxygène}};\n"
    return tikz(s)


FIGURES["ex8_cor"] = reactifs8()
EQ_INCOMP = ([(2, "CH4"), (3, "O2")], [(2, "CO"), (4, "H2O")])
EQS.append((EQ_INCOMP[0], EQ_INCOMP[1], compte([m for k, m in EQ_INCOMP[0] for _ in range(k)]), compte([m for k, m in EQ_INCOMP[1] for _ in range(k)])))


def co8():
    s = molecule(0.0, 0.0, "CO", 1.4) + molecule(3.8, 0.0, "CO2", 1.4)
    s += "\\node[legR,anchor=north] at (0.0,-0.45) {monoxyde de carbone\\\\$\\mathrm{CO}$ : très toxique,\\\\sans couleur ni odeur};\n"
    s += "\\node[leg,anchor=north] at (3.8,-0.45) {dioxyde de carbone\\\\$\\mathrm{CO_2}$ : un atome\\\\d’oxygène de plus};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = co8()


# ---------------------------------------------------------------------- ex9 : la bougie sur la balance
M9_AV, M9_AP = 152.0, 147.0
R9 = {"dioxygène": 3.4, "dioxyde de carbone": 3.1, "eau": 1.3}       # g par gramme de cire


def bougie9():
    s = bougie_balance(0.0, 0.0, f"${fr(M9_AV)}$ g", 1.1) + bougie_balance(3.6, 0.0, f"${fr(M9_AP)}$ g", 0.75)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {à 14 h 00};\n\\node[leg,anchor=north] at (3.6,-0.06) {à 15 h 00};\n"
    return tikz(s)


FIGURES["en9_bougie"] = bougie9()


def flux9():
    s = "\\filldraw[fill=otInk!10,draw=otInk!60,line width=0.5pt] (-1.0,0) rectangle (1.0,0.08);\n" + bougie(0.0, 0.08, 1.0)
    s += "\\draw[flB] (-1.5,1.35) -- (-0.35,1.35);\n\\draw[flB] (1.5,1.35) -- (0.35,1.35);\n"
    s += "\\node[legB,anchor=east] at (-1.55,1.35) {dioxygène\\\\de l’air};\n"
    s += "\\draw[flG] (-0.1,1.75) -- (-0.4,2.55);\n\\draw[flG] (0.1,1.75) -- (0.4,2.55);\n"
    s += "\\node[legG,anchor=south] at (0.0,2.6) {dioxyde de carbone et\\\\vapeur d’eau s’échappent};\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {la cire brûle : les produits,\\\\gazeux, partent dans l’air};\n"
    return tikz(s)


FIGURES["ex9_cor"] = flux9()
M9_CIRE = M9_AV - M9_AP
FIGURES["ex9_cor2"] = tikz(barres2([("cire", M9_CIRE, "yellow!40"), ("dioxygène", M9_CIRE * R9["dioxygène"], "red!35")],
                                   [("dioxyde de carbone", M9_CIRE * R9["dioxyde de carbone"], "otInk!45"), ("eau", M9_CIRE * R9["eau"], "cyan!30")],
                                   k=0.17))


# ---------------------------------------------------------------------- ex10 : un trajet en voiture
D10, C10, CO2_L, RHO_ESS = 250, 6, 2.3, 0.75


def voiture(x, y):
    s = (f"\\filldraw[fill=otNavy!55,draw=otNavy,line width=0.7pt,rounded corners=3pt] ({x - 1.2:.2f},{y + 0.22:.2f}) -- ({x + 1.2:.2f},{y + 0.22:.2f}) "
         f"-- ({x + 1.2:.2f},{y + 0.62:.2f}) -- ({x + 0.6:.2f},{y + 0.7:.2f}) -- ({x + 0.3:.2f},{y + 1.05:.2f}) -- ({x - 0.55:.2f},{y + 1.05:.2f}) "
         f"-- ({x - 0.85:.2f},{y + 0.7:.2f}) -- ({x - 1.2:.2f},{y + 0.64:.2f}) -- cycle;\n")
    s += f"\\fill[cyan!15] ({x - 0.75:.2f},{y + 0.72:.2f}) -- ({x - 0.5:.2f},{y + 0.97:.2f}) -- ({x - 0.15:.2f},{y + 0.97:.2f}) -- ({x - 0.15:.2f},{y + 0.72:.2f}) -- cycle;\n"
    s += f"\\fill[cyan!15] ({x - 0.05:.2f},{y + 0.72:.2f}) -- ({x - 0.05:.2f},{y + 0.97:.2f}) -- ({x + 0.25:.2f},{y + 0.97:.2f}) -- ({x + 0.48:.2f},{y + 0.72:.2f}) -- cycle;\n"
    for dx in (-0.68, 0.68):
        s += f"\\filldraw[fill=black!75,draw=black,line width=0.5pt] ({x + dx:.2f},{y + 0.24:.2f}) circle (0.24);\n\\fill[otInk!35] ({x + dx:.2f},{y + 0.24:.2f}) circle (0.1);\n"
    s += f"\\draw[otInk!70,line width=1.6pt] ({x - 1.2:.2f},{y + 0.3:.2f}) -- ({x - 1.38:.2f},{y + 0.3:.2f});\n"
    for dx, dy, rr in ((-1.6, 0.36, 0.1), (-1.85, 0.45, 0.13), (-2.15, 0.56, 0.16)):
        s += f"\\filldraw[fill=otInk!12,draw=otInk!30,line width=0.4pt] ({x + dx:.2f},{y + dy:.2f}) circle ({rr:.2f});\n"
    return s


def voiture10():
    s = "\\draw[otInk!60,line width=1pt] (-2.6,0) -- (5.2,0);\n" + voiture(0.4, 0.0)
    s += "\\draw[otNavy,line width=0.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (-2.4,-0.35) -- (5.0,-0.35);\n"
    s += f"\\node[legN,anchor=north] at (1.3,-0.42) {{trajet : ${D10}$ km}};\n"
    s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.6pt,rounded corners=3pt] (2.15,0.45) rectangle (5.35,1.75);\n"
    s += f"\\node[leg] at (3.75,1.1) {{consommation :\\\\${C10}$ L d’essence\\\\pour $100$ km}};\n"
    return tikz(s)


FIGURES["en10_voiture"] = voiture10()
L10 = D10 / 100 * C10
M_CO2_10 = L10 * CO2_L
M_ESS_10 = L10 * RHO_ESS


def masses10():
    k = 0.12
    s = f"\\filldraw[fill=yellow!45!orange!40,draw=otInk!60,line width=0.5pt] (0,0.7) rectangle ({M_ESS_10 * k:.3f},1.15);\n"
    s += f"\\node[leg,anchor=west] at ({M_ESS_10 * k + 0.12:.3f},0.92) {{${fr(M_ESS_10, 2)}$ kg}};\n"
    s += "\\node[leg,anchor=east] at (-0.1,0.92) {essence brûlée};\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!60,line width=0.5pt] (0,0) rectangle ({M_CO2_10 * k:.3f},0.45);\n"
    s += f"\\node[leg,anchor=west] at ({M_CO2_10 * k + 0.12:.3f},0.22) {{${fr(M_CO2_10)}$ kg}};\n"
    s += "\\node[leg,anchor=east] at (-0.1,0.22) {dioxyde de\\\\carbone formé};\n"
    s += "\\node[leg,anchor=north] at (1.6,-0.3) {le dioxyde de carbone est plus lourd\\\\que l’essence brûlée : ses atomes O\\\\viennent du dioxygène de l’air};\n"
    return tikz(s)


FIGURES["ex10_cor"] = masses10()
P10 = 4


def partage10():
    k = 0.12
    s = ""
    for j, (txt, m) in enumerate((("une personne\\\\seule", M_CO2_10), (f"${P10}$ personnes :\\\\pour chacune", M_CO2_10 / P10))):
        y = 0.85 - 0.95 * j
        s += f"\\filldraw[fill=otInk!45,draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({m * k:.3f},{y + 0.45:.2f});\n"
        s += f"\\node[leg,anchor=west] at ({m * k + 0.12:.3f},{y + 0.22:.2f}) {{${fr(m)}$ kg}};\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.22:.2f}) {{{txt}}};\n"
    s += "\\node[legV,anchor=north] at (1.6,-0.3) {dioxyde de carbone rejeté\\\\pour le trajet de 250 km};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = partage10()
