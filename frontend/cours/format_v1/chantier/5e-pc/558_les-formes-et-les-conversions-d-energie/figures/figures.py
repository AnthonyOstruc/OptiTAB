# -*- coding: utf-8 -*-
"""Figures de la notion « Les formes et les conversions d’énergie » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : formes d’énergie de 5e (thermique, électrique, lumineuse, de mouvement), sans énergie chimique ni E = P × t ; flèches colorées par forme ; énoncés sans réponse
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


# ###################################################################### PROPRE AU CHAPITRE (formes et conversions d'énergie, 5e)
COUL = {"électrique": "blue!65!black", "lumineuse": "orange!85!black", "thermique": "red!75!black", "de mouvement": "otGreenDark"}


# ---------------------------------------------------------------- petits dessins (repris du chapitre de 4e)
def eclair(x, y, k=1.0):
    pts = [(0.1, 0.5), (-0.15, 0.0), (0.02, 0.0), (-0.1, -0.5), (0.2, 0.08), (0.03, 0.08), (0.18, 0.5)]
    return "\\filldraw[fill=yellow!70,draw=blue!65!black,line width=0.7pt] " + " -- ".join(f"({x + a * k:.2f},{y + b * k:.2f})" for a, b in pts) + " -- cycle;\n"


def ampoule(x, y, allumee=True, k=1.0, rayons=True):
    s = ""
    if allumee and rayons:
        for a in range(0, 360, 45):
            if 200 < a < 340:
                continue
            r = math.radians(a)
            s += f"\\draw[orange!80!black,line width=0.8pt] ({x + 0.5 * k * math.cos(r):.2f},{y + 0.5 * k * math.sin(r):.2f}) -- ({x + 0.72 * k * math.cos(r):.2f},{y + 0.72 * k * math.sin(r):.2f});\n"
    s += f"\\filldraw[fill={'yellow!55' if allumee else 'white'},draw=otInk!70,line width=0.7pt] ({x:.2f},{y:.2f}) circle ({0.38 * k:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] ({x - 0.15 * k:.2f},{y - 0.6 * k:.2f}) rectangle ({x + 0.15 * k:.2f},{y - 0.34 * k:.2f});\n"
    return s


def flamme_(x, y, h=0.8, w=0.3):
    s = (f"\\filldraw[fill=orange!70!yellow,draw=orange!80!red,line width=0.5pt] ({x:.3f},{y:.3f}) .. controls ({x - w:.3f},{y + 0.3 * h:.3f}) and "
         f"({x - 0.4 * w:.3f},{y + 0.75 * h:.3f}) .. ({x:.3f},{y + h:.3f}) .. controls ({x + 0.4 * w:.3f},{y + 0.75 * h:.3f}) and ({x + w:.3f},{y + 0.3 * h:.3f}) .. ({x:.3f},{y:.3f});\n")
    return s + f"\\fill[yellow!60] ({x:.3f},{y + 0.3 * h:.3f}) ellipse ({0.35 * w:.3f} and {0.25 * h:.3f});\n"


def radiateur(x, y):
    s = ""
    for i in range(6):
        s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,rounded corners=3pt] ({x - 0.75 + 0.25 * i:.2f},{y:.2f}) rectangle ({x - 0.55 + 0.25 * i:.2f},{y + 1.1:.2f});\n"
    s += f"\\draw[otInk!70,line width=1pt] ({x - 0.8:.2f},{y + 0.15:.2f}) -- ({x + 0.75:.2f},{y + 0.15:.2f});\n"
    for i in range(3):
        xx = x - 0.4 + 0.4 * i
        s += f"\\draw[red!60,line width=0.8pt] ({xx:.2f},{y + 1.25:.2f}) .. controls ({xx + 0.12:.2f},{y + 1.4:.2f}) and ({xx - 0.12:.2f},{y + 1.55:.2f}) .. ({xx:.2f},{y + 1.7:.2f});\n"
    return s


def eolienne(x, y, h=2.0, k=0.8):
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] ({x - 0.08:.2f},{y:.2f}) -- ({x + 0.08:.2f},{y:.2f}) -- ({x + 0.04:.2f},{y + h:.2f}) -- ({x - 0.04:.2f},{y + h:.2f}) -- cycle;\n"
    for a in (90, 210, 330):
        r = math.radians(a)
        px, py = x + 1.0 * k * math.cos(r), y + h + 1.0 * k * math.sin(r)
        nx, ny = -math.sin(r) * 0.09, math.cos(r) * 0.09
        s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({x:.2f},{y + h:.2f}) -- ({px + nx:.2f},{py + ny:.2f}) -- ({px:.2f},{py:.2f}) -- cycle;\n"
    return s + f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x:.2f},{y + h:.2f}) circle (0.1);\n"


def panneau_solaire(x, y):
    s = f"\\draw[otInk!70,line width=1pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 0.6:.2f});\n"
    s += f"\\filldraw[fill=blue!50!black!70,draw=otInk!80,line width=0.7pt] ({x - 0.9:.2f},{y + 0.5:.2f}) -- ({x + 0.7:.2f},{y + 0.5:.2f}) -- ({x + 0.95:.2f},{y + 1.3:.2f}) -- ({x - 0.65:.2f},{y + 1.3:.2f}) -- cycle;\n"
    for t_ in (0.25, 0.5, 0.75):
        s += f"\\draw[white,line width=0.4pt] ({x - 0.9 + 1.6 * t_:.2f},{y + 0.5:.2f}) -- ({x - 0.65 + 1.6 * t_:.2f},{y + 1.3:.2f});\n"
    return s + f"\\draw[white,line width=0.4pt] ({x - 0.78:.2f},{y + 0.9:.2f}) -- ({x + 0.82:.2f},{y + 0.9:.2f});\n"


def soleil_(x, y, r=0.32):
    s = ""
    for kk in range(8):
        a = kk * math.pi / 4
        s += f"\\draw[otOrange!85!black,line width=0.8pt] ({x + (r + 0.08) * math.cos(a):.3f},{y + (r + 0.08) * math.sin(a):.3f}) -- ({x + (r + 0.24) * math.cos(a):.3f},{y + (r + 0.24) * math.sin(a):.3f});\n"
    return s + f"\\filldraw[fill=yellow!70,draw=otOrange!85!black,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def voiture(x, y, mvt=True):
    s = f"\\filldraw[fill=red!55,draw=otInk!75,line width=0.7pt,rounded corners=3pt] ({x - 0.8:.2f},{y + 0.2:.2f}) rectangle ({x + 0.8:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=red!55,draw=otInk!75,line width=0.7pt,rounded corners=3pt] ({x - 0.45:.2f},{y + 0.55:.2f}) -- ({x - 0.3:.2f},{y + 0.85:.2f}) -- ({x + 0.35:.2f},{y + 0.85:.2f}) -- ({x + 0.5:.2f},{y + 0.55:.2f});\n"
    s += "".join(f"\\filldraw[fill=otInk!70,draw=otInk!85] ({x + dx:.2f},{y + 0.18:.2f}) circle (0.17);\n" for dx in (-0.45, 0.45))
    if mvt:
        s += "".join(f"\\draw[otGreenDark,line width=0.7pt] ({x - 1.45:.2f},{y + dy:.2f}) -- ({x - 0.95:.2f},{y + dy:.2f});\n" for dy in (0.3, 0.5, 0.7))
    return s


def prise(x, y):
    s = f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=4pt] ({x - 0.45:.2f},{y - 0.45:.2f}) rectangle ({x + 0.45:.2f},{y + 0.45:.2f});\n"
    s += f"\\draw[otInk!60,line width=0.6pt] ({x:.2f},{y:.2f}) circle (0.3);\n"
    return s + "".join(f"\\fill[otInk!80] ({x + dx:.2f},{y:.2f}) circle (0.05);\n" for dx in (-0.12, 0.12))


def bouilloire(x, y):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt,rounded corners=5pt] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.85:.2f});\n"
    s += f"\\draw[otInk!75,line width=2pt,rounded corners=3pt] ({x + 0.5:.2f},{y + 0.7:.2f}) -- ({x + 0.75:.2f},{y + 0.7:.2f}) -- ({x + 0.75:.2f},{y + 0.2:.2f}) -- ({x + 0.5:.2f},{y + 0.2:.2f});\n"
    return s + "".join(f"\\draw[otInk!40,line width=0.7pt] ({x + dx:.2f},{y + 0.95:.2f}) .. controls ({x + dx + 0.1:.2f},{y + 1.1:.2f}) and ({x + dx - 0.1:.2f},{y + 1.25:.2f}) .. ({x + dx:.2f},{y + 1.4:.2f});\n" for dx in (-0.2, 0.1))


def lampe_torche(x, y):
    s = f"\\filldraw[fill=otNavy!50,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({x - 0.7:.2f},{y - 0.15:.2f}) rectangle ({x + 0.1:.2f},{y + 0.15:.2f});\n"
    s += f"\\filldraw[fill=otNavy!50,draw=otInk!75,line width=0.7pt] ({x + 0.1:.2f},{y - 0.15:.2f}) -- ({x + 0.35:.2f},{y - 0.28:.2f}) -- ({x + 0.35:.2f},{y + 0.28:.2f}) -- ({x + 0.1:.2f},{y + 0.15:.2f}) -- cycle;\n"
    return s + f"\\fill[yellow!45,opacity=0.8] ({x + 0.37:.2f},{y - 0.28:.2f}) -- ({x + 1.2:.2f},{y - 0.6:.2f}) -- ({x + 1.2:.2f},{y + 0.6:.2f}) -- ({x + 0.37:.2f},{y + 0.28:.2f}) -- cycle;\n"


def ventilateur(x, y):
    s = f"\\draw[otInk!70,line width=1.4pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 0.9:.2f});\n\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x - 0.4:.2f},{y - 0.08:.2f}) rectangle ({x + 0.4:.2f},{y + 0.05:.2f});\n"
    s += f"\\draw[otInk!70,line width=0.7pt] ({x:.2f},{y + 1.4:.2f}) circle (0.55);\n"
    for a in (90, 210, 330):
        r = math.radians(a)
        s += f"\\filldraw[fill=cyan!25,draw=otInk!65,line width=0.5pt] ({x:.2f},{y + 1.4:.2f}) -- ({x + 0.45 * math.cos(r - 0.4):.2f},{y + 1.4 + 0.45 * math.sin(r - 0.4):.2f}) -- ({x + 0.45 * math.cos(r + 0.3):.2f},{y + 1.4 + 0.45 * math.sin(r + 0.3):.2f}) -- cycle;\n"
    return s + f"\\fill[otInk!60] ({x:.2f},{y + 1.4:.2f}) circle (0.07);\n"


def tuile(x, y, dessin, txt, st="leg", w=2.6, h=2.1):
    return (f"\\draw[cadre] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n" + dessin
            + f"\\node[{st},anchor=north] at ({x + w / 2:.2f},{y - 0.08:.2f}) {{{txt}}};\n")


# ---------------------------------------------------------------- diagramme énergétique (convertisseur, flèches d'énergie)
def diag(conv, entrees, sorties, inconnues=False, w=2.6):
    """Convertisseur dans un cadre ; flèches d'entrée au-dessus, de sortie au-dessous (forme, statut)."""
    s = (f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.9pt,rounded corners=3pt] ({-w / 2:.2f},-0.4) rectangle ({w / 2:.2f},0.4);\n"
         f"\\node[legN] at (0,0) {{{conv}}};\n")
    n = len(entrees)
    for i, f in enumerate(entrees):
        x = (i - (n - 1) / 2) * 1.6
        col = "otInk!70" if inconnues else COUL[f]
        s += f"\\draw[{col},line width=1.6pt,-{{Stealth[length=2.8mm]}}] ({x:.2f},1.35) -- ({x:.2f},0.45);\n"
        s += lab(x, 1.4, "énergie A" if inconnues else f"énergie\\\\{f}", "leg", "south").replace("[leg,", f"[leg,text={'otInk' if inconnues else COUL[f]},")
    n = len(sorties)
    for i, (f, st) in enumerate(sorties):
        dx = i - (n - 1) / 2
        x0, x1 = dx * 0.9, dx * 3.0
        col = "otInk!70" if inconnues else COUL[f]
        s += f"\\draw[{col},line width=1.6pt,-{{Stealth[length=2.8mm]}}] ({x0:.2f},-0.45) -- ({x1:.2f},-1.35);\n"
        txt = f"énergie {chr(66 + i)}" if inconnues else f"énergie\\\\{f}\\\\({st})"
        s += lab(x1, -1.4, txt, "leg", "north").replace("[leg,", f"[leg,text={'otInk' if inconnues else COUL[f]},")
    return tikz(s)


def chaine_v(etapes, transferts, sorties, w=2.8, pas=1.9):
    """Chaîne verticale de convertisseurs : étapes [nom], transferts [forme] entre étapes, sorties [(forme, statut)] du dernier."""
    s = ""
    for k, nom in enumerate(etapes):
        y = -pas * k
        s += f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.9pt,rounded corners=3pt] ({-w / 2:.2f},{y - 0.4:.2f}) rectangle ({w / 2:.2f},{y + 0.4:.2f});\n"
        s += lab(0, y, nom, "legN", "center")
        if k < len(etapes) - 1:
            f = transferts[k]
            s += f"\\draw[{COUL[f]},line width=1.6pt,-{{Stealth[length=2.8mm]}}] (0,{y - 0.45:.2f}) -- (0,{y - pas + 0.45:.2f});\n"
            s += lab(0.15, y - pas / 2, f"énergie {f}", "leg", "west").replace("[leg,", f"[leg,text={COUL[f]},")
    y = -pas * (len(etapes) - 1)
    n = len(sorties)
    for i, (f, st) in enumerate(sorties):
        dx = i - (n - 1) / 2
        s += f"\\draw[{COUL[f]},line width=1.6pt,-{{Stealth[length=2.8mm]}}] ({dx * 0.9:.2f},{y - 0.45:.2f}) -- ({dx * 3.0:.2f},{y - 1.35:.2f});\n"
        s += lab(dx * 3.0, y - 1.4, f"énergie\\\\{f}\\\\({st})", "leg", "north").replace("[leg,", f"[leg,text={COUL[f]},")
    return tikz(s)


def barres_p(donnees, k, legende, unite="W"):
    s = ""
    for i, (n, v) in enumerate(donnees):
        y = -0.62 * i
        s += lab(-0.12, y, n, "leg", "east")
        s += f"\\filldraw[fill=otNavy!30,draw=otNavy,line width=0.5pt] (0,{y - 0.17:.2f}) rectangle ({max(v * k, 0.04):.3f},{y + 0.17:.2f});\n"
        s += lab(max(v * k, 0.04) + 0.1, y, f"${nb(v)}$ {unite}", "leg", "west")
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0.3) -- (0,{-0.62 * (len(donnees) - 1) - 0.3:.2f});\n"
    return tikz(s + lab(2.0, -0.62 * (len(donnees) - 1) - 0.45, legende, "legN", "north"))


# ###################################################################### COURS
def formes(noms=True, lettres=None):
    items = [(ampoule(1.3, 1.2), "lumineuse"), (flamme_(1.3, 0.35, 1.2, 0.42), "thermique"), (eclair(1.3, 1.05, 1.5), "électrique"),
             (voiture(1.55, 0.6), "de mouvement")]
    s = ""
    for k, (d, nom) in enumerate(items):
        x0, y0 = 2.9 * (k % 2), -3.25 * (k // 2)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + d + "\\end{scope}\n"
        txt = f"énergie\\\\{nom}" if noms else lettres[k]
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.1:.2f});\n"
        s += lab(x0 + 1.3, y0 - 0.08, txt, "leg", "north").replace("[leg,", f"[leg,text={COUL[nom] if noms else 'otInk'},")
    return tikz(s)


FIGURES["c_formes"] = formes()
FIGURES["c_sources"] = tikz(tableau_fig([["renouvelables", "non renouvelables"], ["le Soleil", "le pétrole"], ["le vent", "le charbon"], ["l’eau des rivières", "le gaz naturel"],
                                         ["le bois", "l’uranium"]], [3.7, 3.7]),
                            lab(3.7, -3.35,"renouvelable : se renouvelle rapidement ;\\\\non renouvelable : réserve limitée", "legV", "north"))
FIGURES["c_diag_lampe"] = diag("lampe", ["électrique"], [("lumineuse", "utile"), ("thermique", "perdue")])
FIGURES["c_diag_moteur"] = diag("moteur", ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")])


def convertisseurs(noms=True):
    items = [(panneau_solaire(1.3, 0.35), "panneau solaire", "lumineuse\\\\$\\to$ électrique"), (eolienne(1.3, 0.1, 1.2, 0.55), "éolienne", "de mouvement\\\\$\\to$ électrique"),
             (radiateur(1.3, 0.2), "radiateur", "électrique\\\\$\\to$ thermique"), (ventilateur(1.3, 0.15), "ventilateur", "électrique\\\\$\\to$ de mouvement")]
    s = ""
    for k, (d, nom, conv) in enumerate(items):
        x0, y0 = 3.0 * (k % 2), (-3.9 if noms else -3.0) * (k // 2)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + d + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.2:.2f});\n"
        if noms:
            s += lab(x0 + 1.3, y0 - 0.08, f"{nom}\\\\{conv}", "leg", "north")
        else:
            s += lab(x0 + 1.3, y0 - 0.08, f"{chr(65 + k)} : {nom}", "leg", "north")
    return tikz(s)


FIGURES["c_convertisseurs"] = convertisseurs()
FIGURES["c_chaine"] = chaine_v(["cycliste", "dynamo", "lampe du vélo"], ["de mouvement", "électrique"], [("lumineuse", "utile"), ("thermique", "perdue")])
NOIRE = [(0, 20), (5, 26), (10, 31), (15, 35), (20, 38)]
BLANCHE = [(0, 20), (5, 22), (10, 24), (15, 25.5), (20, 27)]


def boites(x=0.0, y=0.0, fracs=(0.8, 0.45)):
    """Lampe suspendue (culot en haut) qui éclaire une boîte noire et une boîte blanche munies d'un thermomètre."""
    s = f"\\draw[otInk!60,line width=0.7pt] ({x + 1.6:.2f},{y + 3.55:.2f}) -- ({x + 1.6:.2f},{y + 3.2:.2f});\n"
    s += f"\\begin{{scope}}[shift={{({x + 1.6:.2f},{y + 2.65:.2f})}},yscale=-1]\n" + ampoule(0, 0, True, 0.9, rayons=False) + "\\end{scope}\n"
    for dx in (0.7, 2.5):
        s += f"\\draw[orange!85!black,line width=0.9pt,-{{Stealth[length=2.2mm]}}] ({x + 1.6 + (dx - 1.6) * 0.35:.2f},{y + 2.3:.2f}) -- ({x + dx:.2f},{y + 1.05:.2f});\n"
    for (dx, col, nom), fr_ in zip(((0.35, "otInk!85", "boîte noire"), (2.85, "white", "boîte blanche")), fracs):
        s += f"\\filldraw[fill={col},draw=otInk!75,line width=0.8pt] ({x + dx - 0.4:.2f},{y:.2f}) rectangle ({x + dx + 0.4:.2f},{y + 0.9:.2f});\n"
        s += thermometre(x + dx, y + 0.3, 1.25, fr_)
        s += lab(x + dx, y - 0.12, nom, "leg", "north")
    return s


FIGURES["c_rayonnement"] = tikz(boites(), lab(1.6, -0.7,"sous la même lampe, la boîte noire\\\\chauffe plus que la boîte blanche", "legV", "north"))
PUISS = [("lampe LED", 8), ("ordinateur", 60), ("télévision", 100), ("aspirateur", 800), ("four", 2500)]
FIGURES["c_puissance"] = barres_p(PUISS, 0.0016,"puissance de quelques appareils (en watts)")
FIGURES["c_plaque"] = tikz(carte([("SÈCHE-CHEVEUX", "legN"), ("$230$ V $\\sim$ $50$ Hz", "leg"),("$1~800$ W", "legR")], titre=None, larg=4.2),
                           lab(0.0, -0.2, "plaque signalétique : la puissance\\\\est indiquée en watts (W)", "legV", "north"))


# ###################################################################### EXERCICES
def situations1():
    items = [(bouilloire(1.2, 0.3), "A : bouilloire\\\\qui chauffe l’eau"), (lampe_torche(1.0, 1.0), "B : lampe torche\\\\allumée"),
             (voiture(1.55, 0.6), "C : voiture\\\\qui roule"), (prise(1.3, 1.0), "D : courant\\\\de la prise")]
    s = ""
    for k, (d, txt) in enumerate(items):
        x0, y0 = 2.9 * (k % 2), -3.25 * (k // 2)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + d + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.1:.2f});\n" + lab(x0 + 1.3, y0 - 0.08, txt, "leg", "north")
    return tikz(s)


FIGURES["en1_situations"] = situations1()
FIGURES["ex1_cor"] = tikz(tableau_fig([["situation", "forme d’énergie"], ["A : bouilloire", "thermique"], ["B : lampe torche", "lumineuse"], ["C : voiture qui roule", "de mouvement"],
                                       ["D : prise", "électrique"]], [4.0, 3.0]))
FIGURES["ex1_cor2"] = formes()
SRC2 = [("le Soleil", True), ("le pétrole", False), ("le vent", True), ("le charbon", False), ("l’eau d’un barrage", True), ("le gaz naturel", False)]


def baril(x, y):
    s = f"\\filldraw[fill=otInk!70,draw=otInk!90,line width=0.7pt,rounded corners=2pt] ({x - 0.35:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y + 0.95:.2f});\n"
    return s + "".join(f"\\draw[otInk!40,line width=0.8pt] ({x - 0.35:.2f},{y + dy:.2f}) -- ({x + 0.35:.2f},{y + dy:.2f});\n" for dy in (0.3, 0.65))


def charbon_(x, y):
    return "".join(f"\\filldraw[fill=black!80,draw=black,line width=0.4pt] ({x + dx:.2f},{y + dy:.2f}) circle ({r_});\n" for dx, dy, r_ in ((-0.25, 0.15, 0.17), (0.1, 0.15, 0.2), (-0.05, 0.42, 0.15), (0.3, 0.38, 0.13)))


def barrage_mini(x, y):
    s = f"\\fill[cyan!25] ({x - 0.9:.2f},{y + 0.05:.2f}) rectangle ({x:.2f},{y + 1.0:.2f});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.7pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 1.15:.2f}) -- ({x + 0.25:.2f},{y + 1.15:.2f}) -- ({x + 0.55:.2f},{y:.2f}) -- cycle;\n"
    return s + f"\\fill[cyan!25] ({x + 0.55:.2f},{y + 0.03:.2f}) rectangle ({x + 1.0:.2f},{y + 0.2:.2f});\n"


def gaz_(x, y):
    s = f"\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.7pt] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.2:.2f});\n"
    return s + "".join(flamme_(x + dx, y + 0.2, 0.35, 0.1).replace("orange!70!yellow", "blue!40!cyan").replace("yellow!60", "cyan!20") for dx in (-0.25, 0.0, 0.25))


def sources2(cor=False):
    dessins = [soleil_(1.3, 1.1), baril(1.3, 0.55), eolienne(1.3, 0.2, 1.0, 0.5), charbon_(1.3, 0.75), barrage_mini(1.5, 0.45), gaz_(1.3, 0.8)]
    s = ""
    for k, (d, (nom, ren)) in enumerate(zip(dessins, SRC2)):
        x0, y0 = 3.4 * (k % 2), -3.2 * (k // 2)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + d + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.0:.2f});\n"
        txt = f"{k + 1}. {nom}" + (("\\\\renouvelable" if ren else "\\\\non renouvelable") if cor else "")
        s += lab(x0 + 1.3, y0 - 0.08, txt, ("legV" if ren else "legR") if cor else "leg", "north")
    return tikz(s)


FIGURES["en2_sources"] = sources2()
FIGURES["ex2_cor"] = sources2(True)
FIGURES["ex2_cor2"] = tikz(carte([("renouvelable : elle se reconstitue", "legV"), ("à l’échelle d’une vie humaine", "legV"), ("non renouvelable : stock limité,", "legR"),
                                  ("formé en millions d’années", "legR")], titre="renouvelable ou non ?", larg=6.6))
FIGURES["en3_lampe"] = diag("lampe", ["électrique"], [("lumineuse", "utile"), ("thermique", "perdue")], inconnues=True)
FIGURES["ex3_cor"] = diag("lampe", ["électrique"], [("lumineuse", "utile"), ("thermique", "perdue")])
FIGURES["ex3_cor2"] = tikz(tableau_fig([["", "lampe à\\\\incandescence", "lampe LED"], ["puissance", "$60$ W", "$8$ W"], ["lumière", "la même", "la même"],
                                         ["chauffe ?", "beaucoup", "très peu"]], [1.9, 2.6, 2.2]))
FIGURES["en4_convertisseurs"] = convertisseurs(False)
FIGURES["ex4_cor"] = tikz(tableau_fig([["convertisseur", "énergie\\\\reçue", "énergie utile\\\\fournie"], ["A : panneau\\\\solaire", "lumineuse", "électrique"],
                                       ["B : éolienne", "de mouvement", "électrique"], ["C : radiateur", "électrique", "thermique"], ["D : ventilateur", "électrique", "de mouvement"]],
                                      [2.6, 2.6, 2.6]))
FIGURES["ex4_cor2"] = diag("éolienne", ["de mouvement"], [("électrique", "utile"), ("thermique", "perdue")])


def velo_dynamo():
    s = ""
    for dx in (-0.8, 0.8):
        s += f"\\draw[otInk!80,line width=1.2pt] ({dx:.2f},0.5) circle (0.5);\n"
    s += "\\draw[blue!60!black,line width=1.4pt,line join=round] (-0.8,0.5) -- (-0.2,1.25) -- (0.1,0.5) -- cycle;\n\\draw[blue!60!black,line width=1.4pt] (-0.2,1.25) -- (0.6,1.25) -- (0.8,0.5);\n"
    s += "\\draw[blue!60!black,line width=1.4pt] (0.1,0.5) -- (0.6,1.25);\n\\draw[black!80,line width=2pt,line cap=round] (-0.35,1.4) -- (-0.05,1.4);\n"
    s += "\\draw[otInk!80,line width=1.2pt,line cap=round] (0.6,1.25) -- (0.55,1.55) -- (0.38,1.6);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] (0.98,0.82) rectangle (1.12,1.05);\n"
    s += "\\filldraw[fill=yellow!55,draw=otInk!70,line width=0.6pt] (0.7,1.4) -- (0.95,1.3) -- (0.95,1.5) -- cycle;\n"
    s += "\\draw[otInk!60,line width=0.5pt] (1.05,1.05) .. controls (1.15,1.25) .. (0.95,1.38);\n"
    s += rep(1.12, 0.93, 1.7, 0.93, "dynamo", "west") + rep(0.95, 1.45, 1.7, 1.65, "lampe", "west")
    return tikz(s)


FIGURES["en5_dynamo"] = velo_dynamo()
FIGURES["ex5_cor"] = chaine_v(["cycliste", "dynamo", "lampe du vélo"], ["de mouvement", "électrique"], [("lumineuse", "utile"), ("thermique", "perdue")])
FIGURES["ex5_cor2"] = tikz(carte([("le cycliste s’arrête de pédaler :", "leg"), ("la roue ne tourne plus, la dynamo", "leg"), ("ne reçoit plus d’énergie de mouvement :", "leg"),
                                  ("la lampe s’éteint", "legR")], titre="à l’arrêt", larg=7.2))
APP6 = [("bouilloire", 2000), ("lampe", 10), ("télévision", 100), ("aspirateur", 800)]


def plaques6():
    s = ""
    for k, (n, p) in enumerate(APP6):
        x, y = 3.2 * (k % 2), -1.7 * (k // 2)
        s += f"\\filldraw[fill=otInk!4,draw=otInk!70,line width=0.7pt,rounded corners=3pt] ({x - 1.4:.2f},{y - 0.55:.2f}) rectangle ({x + 1.4:.2f},{y + 0.55:.2f});\n"
        s += lab(x, y + 0.22, n.upper(), "legN", "center") + lab(x, y - 0.22, f"$230$ V $\\sim$ ${nb(p)}$ W", "leg", "center")
    return tikz(s)


FIGURES["en6_plaques"] = plaques6()
FIGURES["ex6_cor"] = barres_p(sorted(APP6, key=lambda r: r[1]), 0.0024, "puissances rangées (en watts)")
FIGURES["ex6_cor2"] = tikz(carte([("pendant la même durée,", "leg"), ("l’appareil le plus puissant", "leg"), ("convertit le plus d’énergie", "legR")], titre="la puissance", larg=5.8))


def graphe_boites(extra="", legende=None):
    noms = ("\\node[leg,text=otInk,anchor=west] at (axis cs:20.4,38) {noire};\n\\node[leg,text=otInk!60,anchor=west] at (axis cs:20.4,27) {blanche};\n")
    return graphe_t([(NOIRE, "otInk!90"), (BLANCHE, "otInk!45")], 20, 15, 44, "0,5,...,20", "15,20,...,40", extra=noms + extra, legende=legende)


FIGURES["en7_boites"] = tikz(boites(fracs=(0.15, 0.15)), lab(1.6, -0.7,"début de l’expérience :\\\\les deux thermomètres indiquent $20$ °C", "leg", "north"))
FIGURES["ex7_cor"] = graphe_boites("\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:20,15) -- (axis cs:20,38);\n", "à $20$ min : $38$ °C (noire) et $27$ °C (blanche)")
FIGURES["ex7_cor2"] = diag("boîte noire", ["lumineuse"], [("thermique", "la boîte chauffe")])


def maison8():
    s = "\\filldraw[fill=yellow!15,draw=otInk!75,line width=0.8pt] (0,0) rectangle (3.0,1.8);\n"
    s += "\\filldraw[fill=red!35!brown!50,draw=otInk!75,line width=0.8pt] (-0.25,1.8) -- (1.5,2.9) -- (3.25,1.8) -- cycle;\n"
    s += "\\filldraw[fill=blue!50!black!70,draw=otInk!80,line width=0.6pt] (1.75,2.3) -- (2.75,1.85) -- (3.0,2.05) -- (2.0,2.5) -- cycle;\n"
    s += soleil_(4.3, 3.0, 0.3)
    s += "\\begin{scope}[shift={(0.75,0.25)},scale=0.6]\n" + radiateur(0.0, 0.0) + "\\end{scope}\n"
    s += ampoule(2.2, 1.25, True, 0.6)
    s += rep(2.4, 2.15, 3.6, 2.2, "panneau solaire", "west") + rep(0.75, 0.3, 0.75, -0.35, "radiateur", "north") + rep(2.2, 0.9, 2.2, -0.35, "lampe", "north")
    return tikz(s)


FIGURES["en8_maison"] = maison8()
FIGURES["ex8_cor"] = chaine_v(["panneau solaire", "radiateur"], ["électrique"], [("thermique", "utile")], w=3.2)
FIGURES["ex8_cor2"] = diag("panneau solaire", ["lumineuse"], [("électrique", "utile"), ("thermique", "perdue")], w=3.2)


def barrage9(cor=False):
    s = "\\fill[cyan!25] (0,0.2) rectangle (1.8,1.7);\n\\draw[blue!55!black,line width=0.7pt] (0,1.7) -- (1.8,1.7);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.8pt] (1.8,0) -- (1.8,2.0) -- (2.2,2.0) -- (2.7,0) -- cycle;\n"
    s += "\\draw[otInk!70,line width=2pt] (1.6,0.5) -- (3.1,0.25);\n"
    s += "\\filldraw[fill=otNavy!10,draw=otNavy,line width=0.8pt,rounded corners=2pt] (3.0,0.0) rectangle (4.5,0.8);\n" + lab(3.75, 0.45, "centrale", "legP", "center")
    s += "\\fill[cyan!25] (4.5,0.0) rectangle (5.1,0.15);\n\\draw[otInk!70,line width=0.8pt] (-0.2,0) -- (6.6,0);\n"
    s += "\\draw[otInk!75,line width=0.8pt] (4.85,0.15) -- (4.85,2.1);\n\\draw[otInk!75,line width=0.8pt] (4.6,1.9) -- (5.1,1.9);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (4.3,0.8) .. controls (4.4,1.4) .. (4.6,1.9);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (5.1,1.9) .. controls (5.35,1.5) .. (5.6,1.07);\n"
    s += "\\filldraw[fill=yellow!15,draw=otInk!75,line width=0.7pt] (5.4,0) rectangle (6.3,0.8);\n\\filldraw[fill=red!35!brown!50,draw=otInk!75,line width=0.7pt] (5.3,0.8) -- (5.85,1.3) -- (6.4,0.8) -- cycle;\n"
    s += lab(0.9, 0.95, "lac", "legB", "center") + lab(5.85, -0.12, "maison", "leg", "north") + lab(2.0, 2.08, "barrage", "leg", "south")
    s += rep(2.95, 0.27, 2.95, -0.35, "conduite", "north")
    return tikz(s)


FIGURES["en9_barrage"] = barrage9()
FIGURES["ex9_cor"] = chaine_v(["eau qui descend", "turbine et alternateur", "lampe de la maison"], ["de mouvement", "électrique"], [("lumineuse", "utile"), ("thermique", "perdue")],
                              w=4.0)
FIGURES["ex9_cor2"] = tikz(tableau_fig([["", "centrale\\\\hydraulique", "centrale\\\\au charbon"], ["source", "l’eau d’un lac", "le charbon"], ["renouvelable ?", "oui", "non"]],
                                       [2.7, 2.7, 2.6]))
P10_MOTEUR, P10_CYCLISTE = 250, 100


def velo10():
    s = ""
    for dx in (-0.8, 0.8):
        s += f"\\draw[otInk!80,line width=1.2pt] ({dx:.2f},0.5) circle (0.5);\n"
    s += "\\draw[blue!60!black,line width=1.4pt,line join=round] (-0.8,0.5) -- (-0.2,1.25) -- (0.1,0.5) -- cycle;\n\\draw[blue!60!black,line width=1.4pt] (-0.2,1.25) -- (0.6,1.25) -- (0.8,0.5);\n"
    s += "\\draw[blue!60!black,line width=1.4pt] (0.1,0.5) -- (0.6,1.25);\n\\draw[black!80,line width=2pt,line cap=round] (-0.35,1.4) -- (-0.05,1.4);\n"
    s += "\\draw[otInk!80,line width=1.2pt,line cap=round] (0.6,1.25) -- (0.55,1.55) -- (0.38,1.6);\n"
    s += "\\filldraw[fill=green!45!black!60,draw=otInk!80,line width=0.6pt,rounded corners=1pt] (0.02,1.27) rectangle (0.42,1.42);\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt] (0.8,0.5) circle (0.15);\n"
    s += rep(0.22, 1.42, 0.0, 2.0, "batterie", "south") + rep(0.92, 0.42, 1.7, 0.0, "moteur", "west")
    return tikz(s)


FIGURES["en10_velo"] = velo10()
FIGURES["ex10_cor"] = diag("moteur", ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")])
FIGURES["ex10_cor2"] = barres_p([("cycliste", P10_CYCLISTE), ("moteur", P10_MOTEUR)], 0.016, "puissances comparées (en watts)")
