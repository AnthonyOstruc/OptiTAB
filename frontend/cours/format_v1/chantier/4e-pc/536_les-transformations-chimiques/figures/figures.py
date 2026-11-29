# -*- coding: utf-8 -*-
"""Figures de la notion « Les transformations chimiques » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : tests caractéristiques du programme de 4e (eau : sulfate de cuivre anhydre blanc qui bleuit ; dioxyde de
carbone : eau de chaux qui se trouble ; dioxygène : bûchette incandescente qui se rallume) ; masses relues par
verif_536.py (conservation de la masse en récipient fermé ; en récipient ouvert, le gaz formé s'échappe).
Aucune formule chimique (les atomes sont vus au chapitre suivant). Les énoncés ne portent pas la réponse.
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



# ###################################################################### PROPRE AU CHAPITRE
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


# ###################################################################### COURS
def vignette_signe(i, x, y, titre):
    s = cadre(x, y)
    cx = x + 1.35
    if i == 1:
        s += becher(cx, y + 0.45, [(1.0, EAU)], larg=1.1, haut=1.4)
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.5pt] ({cx - 0.2:.2f},{y + 0.5:.2f}) rectangle ({cx + 0.2:.2f},{y + 0.6:.2f});\n"
        s += bulles(cx, y + 0.55, 0.85, 7, 3, 0.7)
    elif i == 2:
        s += tube(cx - 0.55, y + 0.35, "violet!35", 1.0, h=1.6) + tube(cx + 0.55, y + 0.35, "green!45", 1.0, h=1.6)
        s += f"\\draw[flN] ({cx - 0.22:.2f},{y + 1.1:.2f}) -- ({cx + 0.22:.2f},{y + 1.1:.2f});\n"
    elif i == 3:
        s += tube(cx, y + 0.35, CHAUX, 1.05, h=1.6, trouble=True)
        s += f"\\draw[rappel] ({cx - 0.27:.2f},{y + 0.8:.2f}) -- ({cx - 0.6:.2f},{y + 0.95:.2f});\n\\node[legP,anchor=east] at ({cx - 0.62:.2f},{y + 0.95:.2f}) {{trouble}};\n"
    else:
        s += f"\\draw[brown!55!orange,line width=2.4pt,line cap=round] ({cx - 0.6:.2f},{y + 0.5:.2f}) -- ({cx + 0.2:.2f},{y + 1.05:.2f});\n"
        s += f"\\fill[red!65!black] ({cx + 0.24:.2f},{y + 1.08:.2f}) circle (0.07);\n" + flamme(cx + 0.27, y + 1.1, 0.55, 0.2)
        s += f"\\draw[otOrange!85!black,line width=0.6pt] ({cx + 0.6:.2f},{y + 1.5:.2f}) -- ({cx + 0.85:.2f},{y + 1.65:.2f});\n\\draw[otOrange!85!black,line width=0.6pt] ({cx + 0.65:.2f},{y + 1.25:.2f}) -- ({cx + 0.95:.2f},{y + 1.25:.2f});\n"
    s += f"\\node[leg,anchor=north] at ({cx:.2f},{y - 0.06:.2f}) {{{titre}}};\n"
    return s


def signes():
    return tikz(vignette_signe(1, 0, 3.15, "dégagement\\\\d’un gaz"), vignette_signe(2, 3.2, 3.15, "changement\\\\de couleur"),
                vignette_signe(3, 0, 0, "apparition\\\\d’un solide"), vignette_signe(4, 3.2, 0, "chaleur\\\\et lumière"))


FIGURES["c_signes"] = signes()


def bilan(reactifs, produits, x0=0.0, y0=0.0, titre=True):
    s = ""
    hr = 0.55 * len(reactifs) + 0.25
    hp = 0.55 * len(produits) + 0.25
    H = max(hr, hp)
    s += f"\\filldraw[fill=red!6,draw=red!55!black,line width=0.7pt,rounded corners=4pt] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.8:.2f},{y0 + H:.2f});\n"
    s += f"\\filldraw[fill=green!6,draw=otGreenDark,line width=0.7pt,rounded corners=4pt] ({x0 + 4.0:.2f},{y0:.2f}) rectangle ({x0 + 7.4:.2f},{y0 + H:.2f});\n"
    for k, t in enumerate(reactifs):
        s += f"\\node[leg] at ({x0 + 1.4:.2f},{y0 + H - 0.4 - 0.55 * k:.2f}) {{{t}}};\n"
    for k, t in enumerate(produits):
        s += f"\\node[leg] at ({x0 + 5.7:.2f},{y0 + H - 0.4 - 0.55 * k:.2f}) {{{t}}};\n"
    s += f"\\draw[otNavy,line width=1.2pt,-{{Stealth[length=2.6mm]}}] ({x0 + 2.95:.2f},{y0 + H / 2:.2f}) -- ({x0 + 3.85:.2f},{y0 + H / 2:.2f});\n"
    if titre:
        s += f"\\node[legR,anchor=south] at ({x0 + 1.4:.2f},{y0 + H + 0.05:.2f}) {{réactifs :\\\\ils disparaissent}};\n"
        s += f"\\node[legV,anchor=south] at ({x0 + 5.7:.2f},{y0 + H + 0.05:.2f}) {{produits :\\\\ils apparaissent}};\n"
    return s


def bilan_cours():
    s = bilan(["fer", "dioxygène"], ["oxyde de fer", "(rouille)"])
    s += clou(0.7, -1.9) + "\\node[leg,anchor=north] at (0.7,-1.95) {clou neuf};\n"
    s += clou(5.7, -1.9, rouille=True) + "\\node[leg,anchor=north] at (5.7,-1.95) {clou rouillé};\n"
    s += "\\draw[flN] (1.6,-1.3) -- (4.8,-1.3);\n\\node[legN,anchor=south] at (3.2,-1.25) {à l’air humide,\\\\quelques jours};\n"
    return tikz(s)


FIGURES["c_bilan"] = bilan_cours()


def test_eau(cor=True, liq="cyan!25"):
    s = coupelle_poudre(0.0, 0.0, SULF_BLANC) + compte_gouttes(0.0, 0.75, liq)
    s += "\\draw[flN] (0.9,0.3) -- (2.3,0.3);\n"
    s += coupelle_poudre(3.2, 0.0, SULF_BLANC if not cor else SULF_BLEU)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {sulfate de cuivre\\\\anhydre : blanc};\n"
    s += "\\node[leg,anchor=north] at (3.2,-0.06) {avec de l’eau :\\\\il devient bleu};\n" if cor else ""
    return tikz(s)
FIGURES["c_test_eau"] = test_eau()


def test_co2(cor=True):
    s = tube(0.0, 0.0, CHAUX, 1.0, h=2.0) + tube(3.2, 0.0, CHAUX, 1.0, h=2.0, trouble=cor)
    s += "\\draw[otInk!75,line width=1.4pt] (3.2,2.6) -- (3.2,0.3);\n" + bulles(3.2, 0.3, 0.6, 4, 2, 0.2)
    s += "\\node[leg,anchor=south] at (3.2,2.62) {gaz à tester};\n\\draw[flN] (0.6,1.0) -- (2.5,1.0);\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {eau de chaux\\\\limpide};\n"
    s += "\\node[leg,anchor=north] at (3.2,-0.06) {dioxyde de\\\\carbone : elle\\\\se trouble};\n" if cor else ""
    return tikz(s)
FIGURES["c_test_co2"] = test_co2()


def test_o2(cor=True):
    s = tube(0.0, 0.0, None, h=2.2, bouchon=True) + buchette(1.7, 2.35, "incandescente")
    s += tube(3.6, 0.0, None, h=2.2) + buchette(3.6, 0.8, "enflammee" if cor else "incandescente")
    s += "\\draw[flN] (1.0,1.0) -- (2.8,1.0);\n"
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {tube rempli\\\\du gaz\\\\à tester};\n"
    s += "\\node[leg,anchor=west] at (1.85,3.3) {bûchette\\\\incandescente};\n"
    s += "\\node[leg,anchor=north] at (3.6,-0.06) {dioxygène :\\\\la bûchette\\\\se rallume};\n" if cor else ""
    return tikz(s)
FIGURES["c_test_o2"] = test_o2()


def physchim():
    s = cadre(0, 0, 2.7) + cadre(2.85, 0, 2.7) + cadre(5.7, 0, 2.7)
    s += becher(1.35, 0.4, [(0.8, EAU)], larg=1.1, haut=1.3)
    s += "\\filldraw[fill=cyan!8,draw=cyan!50!black,line width=0.5pt,rounded corners=1pt] (1.15,1.05) rectangle (1.55,1.4);\n"
    s += becher(4.2, 0.4, [(0.8, "orange!12")], larg=1.1, haut=1.3)
    for dx in (-0.25, 0.05):
        s += f"\\filldraw[fill=white,draw=otInk!50,line width=0.4pt] ({4.2 + dx:.2f},0.45) rectangle ({4.2 + dx + 0.2:.2f},0.65);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (6.25,0.3) rectangle (7.85,0.42);\n\\fill[red!60] (6.6,0.42) rectangle (7.5,0.46);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt] (6.5,0.46) -- (6.5,1.05) -- (7.6,1.05) -- (7.6,0.46) -- cycle;\n\\fill[brown!65!orange] (6.55,0.5) rectangle (7.55,0.72);\n"
    s += "\\draw[black!75,line width=2.4pt,line cap=round] (7.6,0.95) -- (8.15,1.1);\n"
    s += "\\node[legB,anchor=north] at (1.35,-0.06) {glaçon\\\\qui fond :\\\\physique};\n"
    s += "\\node[legB,anchor=north] at (4.2,-0.06) {sucre qui\\\\se dissout :\\\\physique};\n"
    s += "\\node[legR,anchor=north] at (7.05,-0.06) {sucre qui\\\\caramélise :\\\\chimique};\n"
    return tikz(s)


FIGURES["c_physchim"] = physchim()

M_FERME_C, M_OUVERT_AV_C, M_OUVERT_AP_C = 312.4, 268.5, 267.2


def masse_cours():
    s = bouteille_ballon(0.0, 0.63, poudre=True) + balance(0.0, 0.0, f"${fr(M_FERME_C)}$ g", "avant")
    s += bouteille_ballon(3.2, 0.63, gonfle=True) + balance(3.2, 0.0, f"${fr(M_FERME_C)}$ g", "après")
    s += "\\draw[flN] (0.9,1.3) -- (2.3,1.3);\n\\node[legV,anchor=west] at (4.35,1.3) {récipient fermé :\\\\la masse se conserve};\n"
    y = -3.2
    s += becher(0.0, y + 0.63, [(0.6, "cyan!14")], larg=1.1, haut=1.2) + balance(0.0, y, f"${fr(M_OUVERT_AV_C)}$ g", "avant")
    s += becher(3.2, y + 0.63, [(0.6, "cyan!14")], larg=1.1, haut=1.2) + bulles(3.2, y + 0.7, 0.5, 5, 8, 0.7) + balance(3.2, y, f"${fr(M_OUVERT_AP_C)}$ g", "après")
    for k in range(3):
        xx = 3.0 + 0.2 * k
        s += f"\\draw[otInk!50,line width=0.6pt,-{{Stealth[length=1.5mm]}}] ({xx:.2f},{y + 1.95:.2f}) .. controls ({xx - 0.1:.2f},{y + 2.15:.2f}) and ({xx + 0.1:.2f},{y + 2.25:.2f}) .. ({xx:.2f},{y + 2.45:.2f});\n"
    s += f"\\draw[flN] (0.9,{y + 1.3:.2f}) -- (2.3,{y + 1.3:.2f});\n\\node[legR,anchor=west] at (4.35,{y + 1.3:.2f}) {{récipient ouvert :\\\\le gaz s’échappe}};\n"
    return tikz(s)


FIGURES["c_masse"] = masse_cours()


def rouille_tubes(cor=True):
    s = tube(0.0, 0.0, EAU, 0.9, h=2.0) + clou(0.0, 0.15, rouille=cor)
    s += tube(2.6, 0.0, EAU, 0.9, h=2.0) + clou(2.6, 0.15)
    s += "\\fill[yellow!50] (2.38,0.9) rectangle (2.82,1.12);\n\\draw[otOrange!70!black,line width=0.5pt] (2.38,1.12) -- (2.82,1.12);\n"
    s += tube(5.2, 0.0, None, h=2.0, bouchon=True) + clou(5.2, 0.15)
    s += "\\fill[white!80!otInk] (5.02,0.05) rectangle (5.38,0.35);\n"
    caps = ["A : eau\\\\et air", "B : eau bouillie\\\\sous l’huile\\\\(sans air)", "C : air sec\\\\(sans eau)"]
    res = ["rouille", "pas de\\\\rouille", "pas de\\\\rouille"]
    for k, (cx, c, r_) in enumerate(zip((0.0, 2.6, 5.2), caps, res)):
        s += f"\\node[leg,anchor=north] at ({cx:.2f},-0.06) {{{c}}};\n"
        if cor:
            s += f"\\node[{'legR' if k == 0 else 'legV'},anchor=south] at ({cx:.2f},2.3) {{{r_}}};\n"
    return tikz(s)
FIGURES["c_rouille"] = rouille_tubes()


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : physique ou chimique ?
SIT1 = ["1. sucre dans\\\\le thé", "2. allumette\\\\qui brûle", "3. neige\\\\qui fond", "4. clou\\\\qui rouille"]
REP1 = ["1. physique\\\\(dissolution)", "2. chimique\\\\(combustion)", "3. physique\\\\(fusion)", "4. chimique\\\\(rouille)"]


def vignette1(i, x, y, titre, st):
    s = cadre(x, y)
    cx = x + 1.35
    if i == 1:
        s += f"\\filldraw[fill=orange!25,draw=otInk!70,line width=0.7pt] ({cx - 0.5:.2f},{y + 1.4:.2f}) -- ({cx - 0.4:.2f},{y + 0.4:.2f}) -- ({cx + 0.4:.2f},{y + 0.4:.2f}) -- ({cx + 0.5:.2f},{y + 1.4:.2f});\n"
        s += f"\\draw[otInk!70,line width=0.7pt] ({cx + 0.47:.2f},{y + 1.15:.2f}) arc[start angle=90,end angle=-90,radius=0.22];\n"
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.4pt] ({cx - 0.12:.2f},{y + 1.6:.2f}) rectangle ({cx + 0.12:.2f},{y + 1.84:.2f});\n"
        s += f"\\draw[otInk!50,line width=0.6pt,-{{Stealth[length=1.5mm]}}] ({cx:.2f},{y + 1.55:.2f}) -- ({cx:.2f},{y + 1.3:.2f});\n"
    elif i == 2:
        s += f"\\draw[brown!55!orange,line width=2.4pt,line cap=round] ({cx - 0.6:.2f},{y + 0.5:.2f}) -- ({cx + 0.2:.2f},{y + 1.05:.2f});\n"
        s += f"\\fill[red!65!black] ({cx + 0.24:.2f},{y + 1.08:.2f}) circle (0.07);\n" + flamme(cx + 0.27, y + 1.1, 0.55, 0.2)
    elif i == 3:
        s += f"\\fill[white] ({cx - 0.9:.2f},{y + 0.4:.2f}) rectangle ({cx + 0.9:.2f},{y + 0.7:.2f});\n"
        s += f"\\filldraw[fill=otInk!5,draw=otInk!50,line width=0.5pt] ({cx - 0.9:.2f},{y + 0.4:.2f}) .. controls ({cx - 0.4:.2f},{y + 0.95:.2f}) and ({cx + 0.1:.2f},{y + 0.6:.2f}) .. ({cx + 0.3:.2f},{y + 0.8:.2f}) .. controls ({cx + 0.5:.2f},{y + 0.95:.2f}) and ({cx + 0.8:.2f},{y + 0.6:.2f}) .. ({cx + 0.9:.2f},{y + 0.4:.2f}) -- cycle;\n"
        s += f"\\fill[{EAU}] ({cx - 0.6:.2f},{y + 0.32:.2f}) ellipse (0.35 and 0.06);\n" + soleil(cx + 0.65, y + 1.65, 0.2)
    else:
        s += clou(cx, y + 0.4, rouille=False)
        s += f"\\fill[{ROUILLE}] ({cx - 0.05:.2f},{y + 0.6:.2f}) rectangle ({cx + 0.05:.2f},{y + 0.95:.2f});\n"
        for dy in (0.35, 0.7, 1.05):
            s += f"\\fill[cyan!45] ({cx + 0.3:.2f},{y + dy + 0.35:.2f}) circle (0.04);\n"
    s += f"\\node[{st},anchor=north] at ({cx:.2f},{y - 0.06:.2f}) {{{titre}}};\n"
    return s


def situations1(cor=False):
    t = REP1 if cor else SIT1
    st = "legV" if cor else "leg"
    return tikz(vignette1(1, 0, 3.15, t[0], st), vignette1(2, 3.2, 3.15, t[1], st), vignette1(3, 0, 0, t[2], st), vignette1(4, 3.2, 0, t[3], st))


FIGURES["en1_situations"] = situations1()
FIGURES["ex1_cor"] = situations1(cor=True)


def tableau1():
    s = "\\filldraw[fill=blue!5,draw=blue!55!black,line width=0.7pt,rounded corners=4pt] (0,0) rectangle (3.6,2.4);\n"
    s += "\\filldraw[fill=red!5,draw=red!55!black,line width=0.7pt,rounded corners=4pt] (3.9,0) rectangle (7.5,2.4);\n"
    s += "\\node[legB,anchor=north] at (1.8,2.3) {transformations\\\\physiques};\n\\node[legR,anchor=north] at (5.7,2.3) {transformations\\\\chimiques};\n"
    s += "\\node[leg] at (1.8,0.65) {sucre qui se dissout\\\\neige qui fond};\n\\node[leg] at (5.7,0.65) {allumette qui brûle\\\\clou qui rouille};\n"
    s += "\\node[legB,anchor=north] at (1.8,-0.08) {mêmes espèces\\\\chimiques};\n\\node[legR,anchor=north] at (5.7,-0.08) {nouvelles espèces\\\\chimiques};\n"
    return tikz(s)


FIGURES["ex1_cor2"] = tableau1()


# ---------------------------------------------------------------------- ex2 : trois tests
def tests2(cor=False):
    s = coupelle_poudre(0.0, 0.0, SULF_BLEU)
    s += tube(2.9, 0.0, CHAUX, 1.0, h=2.0, trouble=True) + "\\draw[otInk!75,line width=1.4pt] (2.9,2.6) -- (2.9,0.3);\n"
    s += tube(5.8, 0.0, None, h=2.2) + buchette(5.8, 0.8, "enflammee")
    caps = ["A : la poudre\\\\blanche devient\\\\bleue", "B : l’eau de\\\\chaux se\\\\trouble", "C : la bûchette\\\\incandescente\\\\se rallume"]
    if cor:
        caps = ["A : il y a\\\\de l’eau", "B : dioxyde\\\\de carbone", "C : dioxygène"]
    for cx, c in zip((0.0, 2.9, 5.8), caps):
        s += f"\\node[{'legV' if cor else 'leg'},anchor=north] at ({cx:.2f},-0.06) {{{c}}};\n"
    return tikz(s)
FIGURES["en2_tests"] = tests2()
FIGURES["ex2_cor"] = tests2(cor=True)
FIGURES["ex2_cor2"] = test_o2(cor=True)


# ---------------------------------------------------------------------- ex3 : le comprimé effervescent
M3_AV, M3_AP = 152.0, 151.2


def comprime3(apres, col="otInk", gaz=True):
    s = becher(0.0, 0.63, [(0.8, EAU)], larg=1.0, haut=1.2) + balance(0.0, 0.0, f"${fr(M3_AV)}$ g", "au départ")
    s += "\\filldraw[fill=white,draw=otInk!55,line width=0.4pt] (0.6,1.95) rectangle (0.95,2.05);\n\\draw[otInk!50,line width=0.6pt,-{Stealth[length=1.5mm]}] (0.75,1.92) -- (0.35,1.55);\n"
    s += becher(3.4, 0.63, [(0.8, EAU)], larg=1.0, haut=1.2) + bulles(3.4, 0.7, 0.65, 7, 4, 0.6) + balance(3.4, 0.0, apres, "à la fin", col)
    if gaz:
        for k in range(3):
            xx = 3.2 + 0.2 * k
            s += f"\\draw[otInk!50,line width=0.6pt,-{{Stealth[length=1.5mm]}}] ({xx:.2f},1.9) .. controls ({xx - 0.1:.2f},2.1) and ({xx + 0.1:.2f},2.2) .. ({xx:.2f},2.4);\n"
    s += "\\draw[flN] (1.2,1.2) -- (2.2,1.2);\n"
    return tikz(s)


FIGURES["en3_comprime"] = comprime3("? g")
FIGURES["ex3_cor"] = test_co2(cor=True)


def ferme3():
    s = bouteille_ballon(0.0, 0.63, poudre=True) + balance(0.0, 0.0, "$215{,}0$ g", "avant")
    s += bouteille_ballon(3.2, 0.63, gonfle=True) + balance(3.2, 0.0, "$215{,}0$ g", "après", "otGreenDark")
    s += "\\draw[flN] (0.9,1.3) -- (2.3,1.3);\n\\node[legV,anchor=north] at (1.6,-0.55) {récipient fermé : la masse ne change pas};\n"
    return tikz(s)


FIGURES["ex3_cor2"] = ferme3()

# ---------------------------------------------------------------------- ex4 : la laine de fer qui rouille
M4_AV, M4_AP = 5.00, 5.62
FIGURES["en4_tubes"] = rouille_tubes(cor=False)
FIGURES["ex4_cor"] = rouille_tubes(cor=True)


def laine4():
    s = "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] (-0.5,0.63) rectangle (0.5,0.7);\n"
    s += "".join(f"\\draw[otInk!55,line width=0.5pt] ({-0.35 + 0.1 * k:.2f},0.75) .. controls ({-0.3 + 0.1 * k:.2f},1.15) and ({-0.1 + 0.08 * k:.2f},0.9) .. ({0.0 + 0.06 * k:.2f},1.1);\n" for k in range(7))
    s += balance(0.0, 0.0, f"${fr(M4_AV, 2)}$ g", "laine de fer neuve")
    s += "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] (2.9,0.63) rectangle (3.9,0.7);\n"
    s += "".join(f"\\draw[{ROUILLE},line width=0.6pt] ({3.05 + 0.1 * k:.2f},0.75) .. controls ({3.1 + 0.1 * k:.2f},1.15) and ({3.3 + 0.08 * k:.2f},0.9) .. ({3.4 + 0.06 * k:.2f},1.1);\n" for k in range(7))
    s += balance(3.4, 0.0, f"${fr(M4_AP, 2)}$ g", "rouillée", "otGreenDark")
    s += f"\\node[legV,anchor=north] at (1.7,-0.55) {{${fr(M4_AP, 2)} - {fr(M4_AV, 2)} = {fr(M4_AP - M4_AV, 2)}$ g de dioxygène fixé}};\n"
    return tikz(s)


FIGURES["ex4_cor2"] = laine4()

# ---------------------------------------------------------------------- ex5 : le test de l'eau
LIQ5 = [("A", "huile", "yellow!45", False), ("B", "jus d’orange", "orange!50", True), ("C", "alcool\\\\à $90$°", "cyan!8", True), ("D", "white-spirit", "otInk!8", False)]


def coupelles5(cor=False):
    s = ""
    for k, (l, nom, col, bleu) in enumerate(LIQ5):
        x = 2.0 * k
        s += coupelle_poudre(x, 0.0, SULF_BLEU if (cor and bleu) else SULF_BLANC) + compte_gouttes(x, 0.75, col)
        st = ("legV" if bleu else "legR") if cor else "leg"
        txt = f"{l} :\\\\{nom}" + (("\\\\bleu" if bleu else "\\\\reste blanc") if cor else "")
        s += f"\\node[{st},anchor=north] at ({x:.2f},-0.06) {{{txt}}};\n"
    return tikz(s)
FIGURES["en5_coupelles"] = coupelles5()
FIGURES["ex5_cor"] = coupelles5(cor=True)


def eau_sucree5():
    s = coupelle_poudre(0.0, 0.0, SULF_BLEU) + compte_gouttes(0.0, 0.75, "cyan!14")
    s += coupelle_poudre(2.6, 0.0, SULF_BLEU) + compte_gouttes(2.6, 0.75, EAU)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {eau sucrée :\\\\bleu};\n\\node[leg,anchor=north] at (2.6,-0.06) {eau pure :\\\\bleu};\n"
    s += "\\node[legR,anchor=north] at (1.3,-0.9) {même résultat : le test montre qu’il y a de l’eau,\\\\pas que le liquide est de l’eau pure};\n"
    return tikz(s)


FIGURES["ex5_cor2"] = eau_sucree5()

# ---------------------------------------------------------------------- ex6 : le sucre dans tous ses états
M6_EAU, M6_SUCRE = 200.0, 10.0


def sucre6(cor=False):
    s = cadre(0, 0, 3.0, 2.3) + cadre(3.4, 0, 3.0, 2.3)
    s += becher(1.5, 0.4, [(0.85, EAU)], larg=1.2, haut=1.4)
    for dx in (-0.3, 0.0):
        s += f"\\filldraw[fill=white,draw=otInk!50,line width=0.4pt] ({1.5 + dx:.2f},1.6) rectangle ({1.5 + dx + 0.22:.2f},1.82);\n"
    s += "\\draw[otInk!50,line width=0.6pt,-{Stealth[length=1.5mm]}] (1.5,1.58) -- (1.5,1.3);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (3.95,0.3) rectangle (5.85,0.42);\n\\fill[red!60] (4.3,0.42) rectangle (5.5,0.46);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt] (4.2,0.46) -- (4.2,1.05) -- (5.6,1.05) -- (5.6,0.46) -- cycle;\n"
    s += f"\\fill[{'brown!70!orange' if cor else 'white!90!otInk'}] (4.25,0.5) rectangle (5.55,0.72);\n"
    s += "\\draw[black!75,line width=2.4pt,line cap=round] (5.6,0.95) -- (6.15,1.1);\n"
    s += "\\node[leg,anchor=north] at (1.5,-0.06) {A : sucre versé\\\\dans l’eau};\n\\node[leg,anchor=north] at (4.9,-0.06) {B : sucre chauffé\\\\dans une casserole};\n"
    if cor:
        s += "\\node[legB,anchor=south] at (1.5,2.35) {physique};\n\\node[legR,anchor=south] at (4.9,2.35) {chimique : caramel};\n"
    return tikz(s)


FIGURES["en6_sucre"] = sucre6()
FIGURES["ex6_cor"] = sucre6(cor=True)


def masses6():
    s = becher(0.0, 0.63, [(0.8, EAU)], larg=1.0, haut=1.1) + balance(0.0, 0.0, f"${fr(M6_EAU)}$ g", "eau")
    s += "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.5pt] (1.95,0.63) -- (2.05,0.75) -- (2.75,0.75) -- (2.85,0.63) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!50,line width=0.4pt] (2.2,0.75) rectangle (2.42,0.97);\n\\filldraw[fill=white,draw=otInk!50,line width=0.4pt] (2.45,0.75) rectangle (2.67,0.97);\n"
    s += balance(2.4, 0.0, f"${fr(M6_SUCRE)}$ g", "sucre")
    s += becher(4.9, 0.63, [(0.82, "cyan!14")], larg=1.0, haut=1.1) + balance(4.9, 0.0, f"${fr(M6_EAU + M6_SUCRE)}$ g", "eau sucrée", "otGreenDark")
    s += "\\node[leg] at (1.2,1.1) {$+$};\n\\node[leg] at (3.65,1.1) {$=$};\n"
    return tikz(s)


FIGURES["ex6_cor2"] = masses6()


# ---------------------------------------------------------------------- ex7 : la bougie sous le verre
def bougie7(cor=False):
    s = "\\filldraw[fill=otInk!10,draw=otInk!60,line width=0.5pt] (-1.2,0) rectangle (1.2,0.08);\n"
    s += bougie(0.0, 0.08, 0.9, allumee=not cor)
    s += "\\draw[verre,line width=1pt] (-0.75,0.08) -- (-0.75,1.95) arc[start angle=180,end angle=0,radius=0.75] -- (0.75,0.08);\n"
    if cor:
        for dx, dy in ((-0.6, 1.6), (-0.55, 2.2), (0.6, 1.75), (0.5, 2.3), (0.0, 2.6), (-0.3, 2.5)):
            s += f"\\fill[cyan!45] ({dx:.2f},{dy:.2f}) circle (0.035);\n"
        s += "\\draw[rappel] (0.62,2.1) -- (1.3,2.4);\n\\node[leg,anchor=west] at (1.32,2.4) {buée sur la paroi};\n"
        s += "\\node[leg,anchor=north] at (0,-0.06) {la bougie s’est éteinte};\n"
    else:
        s += "\\node[leg,anchor=north] at (0,-0.06) {verre retourné sur une bougie allumée};\n"
    return tikz(s)


FIGURES["en7_bougie"] = bougie7()


def tests7():
    s = tube(0.0, 0.0, CHAUX, 1.0, h=2.0, trouble=True) + "\\draw[otInk!75,line width=1.4pt] (0.0,2.6) -- (0.0,0.3);\n"
    s += coupelle_poudre(3.2, 0.0, SULF_BLEU)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {gaz du verre :\\\\l’eau de chaux\\\\se trouble};\n"
    s += "\\node[leg,anchor=north] at (3.2,-0.06) {buée sur le sulfate\\\\de cuivre anhydre :\\\\il bleuit};\n"
    return tikz(s)
FIGURES["ex7_cor"] = tests7()
FIGURES["ex7_cor2"] = tikz(bilan(["cire", "dioxygène"], ["dioxyde de carbone", "eau"]))

# ---------------------------------------------------------------------- ex8 : la bouteille et le ballon
M8_FERME, M8_OUVERT = 285.4, 284.1
RHO_CO2 = 1.8                                           # g/L à 20 °C




def ballon8(etape):
    s = bouteille_ballon(0.0, 0.63, poudre=True) + balance(0.0, 0.0, f"${fr(M8_FERME)}$ g", "1. avant")
    if etape == 0:
        s += bouteille_ballon(3.2, 0.63, gonfle=True) + balance(3.2, 0.0, f"${fr(M8_FERME)}$ g", "2. ballon gonflé")
        s += bouteille_ballon(6.4, 0.63, ballon=False) + balance(6.4, 0.0, f"${fr(M8_OUVERT)}$ g", "3. ballon retiré")
    else:
        s += bouteille_ballon(3.2, 0.63, gonfle=True) + balance(3.2, 0.0, f"${fr(M8_FERME)}$ g", "2. ballon gonflé", "otGreenDark")
        s += bouteille_ballon(6.4, 0.63, ballon=False) + balance(6.4, 0.0, f"${fr(M8_OUVERT)}$ g", "3. ballon retiré", "otGreenDark")
        s += f"\\node[legV,anchor=north] at (3.2,-0.55) {{gaz échappé : ${fr(M8_FERME)} - {fr(M8_OUVERT)} = {fr(M8_FERME - M8_OUVERT)}$ g}};\n"
        for k in range(3):
            xx = 6.2 + 0.2 * k
            s += f"\\draw[otInk!50,line width=0.6pt,-{{Stealth[length=1.5mm]}}] ({xx:.2f},2.3) .. controls ({xx - 0.1:.2f},2.5) and ({xx + 0.1:.2f},2.6) .. ({xx:.2f},2.8);\n"
    s += "\\draw[flN] (0.9,1.3) -- (2.3,1.3);\n\\draw[flN] (4.1,1.3) -- (5.5,1.3);\n"
    return tikz(s)


FIGURES["en8_ballon"] = ballon8(0)
FIGURES["ex8_cor"] = ballon8(1)
V8_GAZ = round((M8_FERME - M8_OUVERT) / RHO_CO2, 2)


def volume8():
    s = "\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] (0,1.0) ellipse (0.7 and 0.85);\n"
    s += "\\filldraw[fill=red!55,draw=red!40!black,line width=0.6pt] (-0.1,0.12) -- (0.1,0.12) -- (0.06,0.2) -- (-0.06,0.2) -- cycle;\n"
    s += f"\\node[leg,anchor=west] at (1.0,1.3) {{$1{{,}}3$ g de dioxyde de carbone}};\n"
    s += f"\\node[legV,anchor=west] at (1.0,0.7) {{$V = \\dfrac{{1{{,}}3}}{{1{{,}}8}} \\approx 0{{,}}72$ L}};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = volume8()

# ---------------------------------------------------------------------- ex9 : le pain qui lève
M9_PATE, M9_PAIN = 850, 720


def saladier(x, y, h_pate, w=1.6):
    s = f"\\fill[orange!25!yellow!30] ({x - w / 2 + 0.12:.2f},{y + 0.55:.2f}) .. controls ({x - w / 2 + 0.1:.2f},{y + 0.55 + h_pate:.2f}) and ({x + w / 2 - 0.1:.2f},{y + 0.55 + h_pate:.2f}) .. ({x + w / 2 - 0.12:.2f},{y + 0.55:.2f}) -- cycle;\n"
    s += f"\\fill[orange!25!yellow!30] ({x - w / 2 + 0.12:.2f},{y + 0.55:.2f}) arc[start angle=180,end angle=360,x radius={w / 2 - 0.12:.2f},y radius=0.45];\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - w / 2:.2f},{y + 0.6:.2f}) arc[start angle=180,end angle=360,x radius={w / 2:.2f},y radius=0.6];\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - w / 2:.2f},{y + 0.6:.2f}) -- ({x + w / 2:.2f},{y + 0.6:.2f});\n"
    return s


def pain9():
    s = saladier(0.0, 0.0, 0.25) + saladier(2.6, 0.0, 0.85)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {pâte à $9$ h};\n\\node[leg,anchor=north] at (2.6,-0.06) {pâte à $11$ h :\\\\elle a gonflé};\n"
    s += "\\filldraw[fill=brown!55!orange,draw=brown!60!black,line width=0.7pt] (4.45,0.63) .. controls (4.5,1.35) and (5.9,1.35) .. (5.95,0.63) -- cycle;\n"
    for dx in (0.35, 0.75, 1.15):
        s += f"\\draw[orange!30!yellow,line width=0.8pt] ({4.45 + dx:.2f},1.05) -- ({4.6 + dx:.2f},0.85);\n"
    s += balance(5.2, 0.0, f"${M9_PAIN}$ g", "pain cuit")
    return tikz(s)


FIGURES["en9_pain"] = pain9()


def bulles_pate():
    cx, cy, RR = 1.2, 1.1, 1.05
    s = f"\\filldraw[fill=orange!25!yellow!30,draw=otInk!80,line width=1.1pt] ({cx},{cy}) circle ({RR});\n"
    rnd = random.Random(4)
    for _ in range(14):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0, RR - 0.25)
        s += f"\\filldraw[fill=white,draw=otInk!45,line width=0.4pt] ({cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}) circle ({rnd.uniform(0.06, 0.15):.2f});\n"
    s += f"\\draw[rappel] ({cx + 0.6:.2f},{cy + 0.3:.2f}) -- ({cx + RR + 0.35:.2f},{cy + 0.7:.2f});\n"
    s += f"\\node[legV,anchor=west] at ({cx + RR + 0.37:.2f},{cy + 0.7:.2f}) {{bulles de dioxyde de carbone\\\\produit par la levure}};\n"
    s += f"\\node[leg,anchor=north] at ({cx:.2f},{cy - RR - 0.08:.2f}) {{la pâte vue de près}};\n"
    return tikz(s)


FIGURES["ex9_cor"] = bulles_pate()


def masses9():
    k = 0.005
    s = ""
    for j, (t, m, c) in enumerate((("pâte crue", M9_PATE, "orange!25!yellow!40"), ("pain cuit", M9_PAIN, "brown!55!orange"))):
        y = 0.8 - 0.7 * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({m * k:.3f},{y + 0.45:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.22:.2f}) {{{t}}};\n\\node[legP,anchor=west] at ({m * k + 0.08:.3f},{y + 0.22:.2f}) {{${m}$ g}};\n"
    s += f"\\node[legV,anchor=north] at (2.0,-0.1) {{${M9_PATE} - {M9_PAIN} = {M9_PATE - M9_PAIN}$ g partis dans l’air du four}};\n"
    return tikz(s)


FIGURES["ex9_cor2"] = masses9()

# ---------------------------------------------------------------------- ex10 : le détective des poudres
def poudres10(cor=False):
    s = ""
    for k, (l, nom) in enumerate((("A", "sucre"), ("B", "bicarbonate"), ("C", "sel"))):
        x = 2.4 * k
        s += coupelle_poudre(x, 0.0, "white")
        if cor and l == "B":
            s += bulles(x, 0.15, 0.6, 5, 9, 0.5)
        if cor and l == "A":
            s += f"\\fill[brown!70!orange] ({x:.2f},0.13) ellipse (0.2 and 0.08);\n"
        txt = f"poudre {l}" if not cor else f"{l} : {nom}"
        s += f"\\node[{'legV' if cor else 'leg'},anchor=north] at ({x:.2f},-0.06) {{{txt}}};\n"
    return tikz(s)


FIGURES["en10_poudres"] = poudres10()
FIGURES["ex10_cor"] = poudres10(cor=True)


def arbre10():
    st = "draw=otNavy,line width=0.7pt,rounded corners=3pt,fill=otNavy!5,inner sep=4pt,font=\\otRegular\\fontsize{9}{11}\\selectfont,align=center"
    s = f"\\node[{st}] (q1) at (2.6,3.0) {{avec du vinaigre :\\\\effervescence ?}};\n"
    s += f"\\node[{st}] (b) at (0.6,1.5) {{B : bicarbonate}};\n"
    s += f"\\node[{st}] (q2) at (4.4,1.5) {{chauffée :\\\\caramel ?}};\n"
    s += f"\\node[{st}] (a) at (2.8,0.0) {{A : sucre}};\n\\node[{st}] (c) at (5.8,0.0) {{C : sel}};\n"
    s += "\\draw[flN] (q1.south west) -- (b.north);\n\\draw[flN] (q1.south east) -- (q2.north);\n"
    s += "\\draw[flN] (q2.south west) -- (a.north);\n\\draw[flN] (q2.south east) -- (c.north);\n"
    s += "\\node[legV,anchor=east] at (0.8,2.3) {oui};\n\\node[legR,anchor=west] at (4.3,2.3) {non};\n"
    s += "\\node[legV,anchor=east] at (2.95,0.75) {oui};\n\\node[legR,anchor=west] at (5.75,0.75) {non};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = arbre10()
