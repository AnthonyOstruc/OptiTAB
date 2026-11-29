# -*- coding: utf-8 -*-
"""Figures de la notion « La masse volumique » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : rho = m / V ; masses, volumes et masses volumiques définis ici UNE fois et relus par verif_535.py ;
niveaux d'éprouvette à l'échelle des graduations ; un objet qui flotte est immergé de la fraction
rho_objet / rho_liquide de sa hauteur (objets prismatiques) ; dans une colonne de liquides non miscibles, les couches
sont rangées par masse volumique décroissante de bas en haut. Les énoncés ne portent pas la réponse.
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



# ###################################################################### PROPRE AU CHAPITRE
RHO = {"liège": 0.24, "bois de pin": 0.5, "éthanol": 0.79, "huile": 0.92, "glace": 0.92, "eau": 1.0, "eau de mer": 1.03,
       "miel": 1.4, "aluminium": 2.7, "fer": 7.9, "cuivre": 8.9, "plomb": 11.3, "or": 19.3}
HUILE, MIEL, ETHANOL = "yellow!45", "orange!45", "cyan!10"


def cube(x, y, a, fill, haut_, cote_):
    d = 0.35 * a
    return (f"\\filldraw[fill={fill},draw=otInk!70,line width=0.6pt] ({x:.3f},{y:.3f}) rectangle ({x + a:.3f},{y + a:.3f});\n"
            f"\\filldraw[fill={haut_},draw=otInk!70,line width=0.6pt] ({x:.3f},{y + a:.3f}) -- ({x + d:.3f},{y + a + d:.3f}) -- ({x + a + d:.3f},{y + a + d:.3f}) -- ({x + a:.3f},{y + a:.3f}) -- cycle;\n"
            f"\\filldraw[fill={cote_},draw=otInk!70,line width=0.6pt] ({x + a:.3f},{y:.3f}) -- ({x + a + d:.3f},{y + d:.3f}) -- ({x + a + d:.3f},{y + a + d:.3f}) -- ({x + a:.3f},{y + a:.3f}) -- cycle;\n")


COUL = {"bois de pin": ("brown!35", "brown!20", "brown!50"), "aluminium": ("otInk!20", "otInk!8", "otInk!35"),
        "fer": ("otInk!50", "otInk!35", "otInk!65"), "cuivre": ("orange!55!brown", "orange!35", "orange!60!black!70"),
        "liège": ("brown!25!orange!35", "brown!12!orange!20", "brown!35!orange!45"), "or": ("yellow!70!orange", "yellow!50", "yellow!60!orange!90!black")}


def cube_balance(x, matiere, masse, a=0.7, nom=None, col="otInk"):
    f, h, c = COUL[matiere]
    return cube(x - 0.45, 0.63, a, f, h, c) + balance(x, 0, masse, nom or matiere, col)


# ###################################################################### COURS
V_CUBE_C = 8.0                                         # cm³ (cubes de 2 cm de côté)


def cubes_cours():
    s = ""
    for x, m in ((0.0, "bois de pin"), (2.6, "aluminium"), (5.2, "fer")):
        s += cube_balance(x, m, f"${fr(RHO[m] * V_CUBE_C)}$ g")
    s += "\\node[legN,anchor=south] at (2.6,1.75) {trois cubes de même volume : $8$ cm³};\n"
    return tikz(s)


FIGURES["c_cubes"] = cubes_cours()


def conversion():
    s = cube(0.1, 0.0, 0.35, "cyan!25", "cyan!12", "cyan!40") + cube(2.0, 0.0, 1.0, "cyan!25", "cyan!12", "cyan!40")
    s += cube(4.3, 0.0, 1.9, "cyan!25", "cyan!12", "cyan!40")
    s += "\\node[leg,anchor=north] at (0.3,-0.08) {$1$ cm³ $= 1$ mL :\\\\$1$ g d’eau};\n"
    s += "\\node[leg,anchor=north] at (2.65,-0.08) {$1$ dm³ $= 1$ L :\\\\$1$ kg d’eau};\n"
    s += "\\node[leg,anchor=north] at (5.6,-0.08) {$1$ m³ $= 1\\,000$ L :\\\\$1\\,000$ kg d’eau};\n"
    s += "\\node[legG,anchor=south] at (3.1,2.65) {(cubes dessinés sans respecter l’échelle)};\n"
    return tikz(s)
FIGURES["c_conversion"] = conversion()

V_ETH_C = 50
M_ETH_C = round(V_ETH_C * RHO["éthanol"], 1)


def mesure_liquide(v, rho, nom_liq, couleur, cor=True, num=True):
    m = round(v * rho, 1)
    k = 0.03
    s = eprouvette(0.0, 0.0, v, 100, None, couleur, k)
    s += f"\\draw[rappel] (0.4,{v * k:.3f}) -- (0.75,{v * k:.3f});\n\\node[leg,anchor=west] at (0.77,{v * k:.3f}) {{${v}$ mL}};\n"
    s += becher(3.2, 0.63, [], larg=1.0, haut=1.0) + balance(3.2, 0, "$0{,}0$ g")
    s += becher(6.0, 0.63, [(v * 0.009, couleur)], larg=1.0, haut=1.0) + balance(6.0, 0, f"${fr(m)}$ g" if cor else "? g", None, "otGreenDark" if cor else "otInk")
    if num:
        for x, t in ((0.0, "1. mesurer\\\\le volume"), (3.2, "2. tarer avec\\\\le bécher vide"), (6.0, "3. verser et\\\\peser le liquide")):
            s += f"\\node[leg,anchor=north] at ({x:.2f},{-0.25 if x == 0 else -0.08:.2f}) {{{t}}};\n"
    return tikz(s), m


FIGURES["c_mesure_liquide"] = mesure_liquide(V_ETH_C, RHO["éthanol"], "éthanol", ETHANOL)[0]

V1_C, V2_C, M_CAILLOU = 60, 75, 40.5


def caillou(x, y, s_=1.0):
    return (f"\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.5pt] ({x - 0.2 * s_:.3f},{y:.3f}) -- ({x + 0.17 * s_:.3f},{y + 0.02:.3f}) "
            f"-- ({x + 0.22 * s_:.3f},{y + 0.2 * s_:.3f}) -- ({x + 0.05 * s_:.3f},{y + 0.33 * s_:.3f}) -- ({x - 0.18 * s_:.3f},{y + 0.25 * s_:.3f}) -- cycle;\n")


def mesure_solide(v1, v2, m, cor=True, objet="caillou"):
    k = 0.03
    s = eprouvette(0.0, 0.0, v1, 100, None, EAU, k)
    s += f"\\draw[rappel] (0.4,{v1 * k:.3f}) -- (0.75,{v1 * k:.3f});\n\\node[leg,anchor=west] at (0.77,{v1 * k:.3f}) {{${v1}$ mL}};\n"
    s += eprouvette(2.7, 0.0, v2, 100, None, EAU, k)
    s += caillou(2.7, 0.05) if objet == "caillou" else f"\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.5pt] (2.52,0.05) rectangle (2.88,0.36);\n"
    s += f"\\draw[rappel] (3.1,{v2 * k:.3f}) -- (3.45,{v2 * k:.3f});\n\\node[leg,anchor=west] at (3.47,{v2 * k:.3f}) {{${v2}$ mL}};\n"
    s += "\\draw[flN] (1.4,1.2) -- (2.1,1.2);\n"
    if objet == "caillou":
        s += caillou(5.9, 0.64, 1.6)
    else:
        s += "\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.5pt] (5.6,0.64) rectangle (6.2,1.12);\n"
    s += balance(5.9, 0, f"${fr(m)}$ g" if cor else "? g")
    s += "\\node[leg,anchor=north] at (0.0,-0.25) {avant};\n\\node[leg,anchor=north] at (2.7,-0.25) {après};\n"
    return tikz(s)


FIGURES["c_mesure_solide"] = mesure_solide(V1_C, V2_C, M_CAILLOU)


def graphe_cours():
    extra = ("\\node[legB,anchor=west] at (axis cs:41,41) {eau};\n"
             "\\node[legO,anchor=south east] at (axis cs:38,104) {aluminium};\n"
             "\\draw[otGreenDark,line width=0.7pt,dashed] (axis cs:20,0) -- (axis cs:20,54) -- (axis cs:0,54);\n"
             "\\node[legV,anchor=south west] at (axis cs:1,60) {$20$ cm³ d’aluminium :\\\\$54$ g};\n")
    return courbe([([(0, 0), (40, 40)], "blue!65!black", "1.2pt"), ([(0, 0), (40, 108)], "otOrange!85!black", "1.2pt")],
                  45, 0, 127, "0,10,...,40", "0,20,...,120", xlabel="volume $V$ (cm³)", ylabel="masse $m$ (g)", extra=extra)


FIGURES["c_graphe"] = graphe_cours()


def bloc_flottant(x, y_eau, w, h, rho_obj, rho_liq, fill):
    """Bloc flottant : la partie immergée vaut rho_obj / rho_liq de la hauteur (objet de section constante)."""
    f = rho_obj / rho_liq
    yb = y_eau - f * h
    return f"\\filldraw[fill={fill},draw=otInk!75,line width=0.6pt] ({x - w / 2:.3f},{yb:.3f}) rectangle ({x + w / 2:.3f},{yb + h:.3f});\n", yb + h


def flotte_cours():
    ye = 1.7
    s = f"\\fill[{EAU}] (0.04,0.04) rectangle (5.36,{ye:.2f});\n\\draw[cyan!50!black,line width=0.6pt] (0.04,{ye:.2f}) -- (5.36,{ye:.2f});\n"
    tops = {}
    for x, m, fill in ((0.8, "liège", "brown!25!orange!35"), (2.2, "bois de pin", "brown!35"), (3.6, "glace", "cyan!8")):
        code, top = bloc_flottant(x, ye, 0.7, 0.6, RHO[m], RHO["eau"], fill)
        s += code
        tops[m] = top
    s += "\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.6pt] (4.55,0.04) -- (4.95,0.04) -- (5.05,0.22) -- (4.95,0.4) -- (4.55,0.4) -- (4.45,0.22) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!80,line width=0.5pt] (4.75,0.22) circle (0.08);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] (1.5,0.04) rectangle (2.0,0.5);\n"
    s += "\\draw[verre,line width=1pt] (0,2.6) -- (0,0) -- (5.4,0) -- (5.4,2.6);\n"
    for x, m, txt in ((0.8, "liège", "liège"), (2.2, "bois de pin", "pin"), (3.6, "glace", "glaçon")):
        s += f"\\node[leg,anchor=south] at ({x},{tops[m] + 0.05:.2f}) {{{txt}}};\n"
    s += "\\node[leg,anchor=north] at (1.75,-0.06) {aluminium};\n\\node[leg,anchor=north] at (4.75,-0.06) {écrou en fer};\n"
    return tikz(s)


FIGURES["c_flotte"] = flotte_cours()


def colonne(cor=True, x=0.0, objets=True, legende=True):
    s = ""
    couches = [(0.0, 1.0, MIEL, "miel"), (1.0, 2.0, EAU, "eau"), (2.0, 3.0, HUILE, "huile")]
    for y0, y1, c, _ in couches:
        s += f"\\fill[{c}] ({x - 0.62:.2f},{y0 + 0.03:.2f}) rectangle ({x + 0.62:.2f},{y1:.2f});\n"
    for y in (1.0, 2.0, 3.0):
        s += f"\\draw[otInk!45,line width=0.5pt] ({x - 0.62:.2f},{y:.2f}) -- ({x + 0.62:.2f},{y:.2f});\n"
    if objets:
        code, _ = bloc_flottant(x - 0.25, 3.0, 0.4, 0.4, RHO["liège"], RHO["huile"], "brown!25!orange!35")
        s += code
        f_eau = (0.95 - RHO["huile"]) / (RHO["eau"] - RHO["huile"])
        s += f"\\filldraw[fill=red!45,draw=otInk!75,line width=0.6pt] ({x + 0.05:.2f},{2.0 - f_eau * 0.4:.3f}) rectangle ({x + 0.45:.2f},{2.0 + (1 - f_eau) * 0.4:.3f});\n"
        s += f"\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.6pt] ({x - 0.2:.2f},0.04) -- ({x + 0.2:.2f},0.04) -- ({x + 0.28:.2f},0.2) -- ({x + 0.2:.2f},0.36) -- ({x - 0.2:.2f},0.36) -- ({x - 0.28:.2f},0.2) -- cycle;\n"
    s += f"\\draw[verre,line width=1pt] ({x - 0.65:.2f},3.6) -- ({x - 0.65:.2f},0) -- ({x + 0.65:.2f},0) -- ({x + 0.65:.2f},3.6);\n"
    if legende:
        for y, t in ((0.5, "miel : $1{,}4$ g/cm³"), (1.5, "eau : $1{,}0$ g/cm³"), (2.5, "huile : $0{,}92$ g/cm³")):
            s += f"\\draw[rappel] ({x + 0.67:.2f},{y:.2f}) -- ({x + 1.0:.2f},{y:.2f});\n\\node[leg,anchor=west] at ({x + 1.02:.2f},{y:.2f}) {{{t}}};\n"
    if objets and legende:
        s += f"\\draw[rappel] ({x - 0.45:.2f},3.25) -- ({x - 1.0:.2f},3.45);\n\\node[leg,anchor=east] at ({x - 1.02:.2f},3.45) {{liège}};\n"
        s += f"\\draw[rappel] ({x + 0.25:.2f},1.85) -- ({x + 0.25:.2f},1.6) -- ({x - 1.0:.2f},1.6);\n\\node[leg,anchor=east] at ({x - 1.02:.2f},1.6) {{plastique :\\\\$0{{,}}95$ g/cm³}};\n"
        s += f"\\draw[rappel] ({x - 0.28:.2f},0.2) -- ({x - 1.0:.2f},0.2);\n\\node[leg,anchor=east] at ({x - 1.02:.2f},0.2) {{écrou en fer}};\n"
    return s


FIGURES["c_colonne"] = tikz(colonne())


def echelle_rho():
    """Axe des masses volumiques (g/cm³, échelle logarithmique pour tout faire tenir) ; ligne de l'eau."""
    vals = [("liège", 0.24), ("bois de pin", 0.5), ("aluminium", 2.7), ("fer", 7.9), ("or", 19.3)]
    k = 1.55
    y = lambda r: k * math.log10(r / 0.2)
    s = f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{y(25):.2f});\n"
    s += f"\\node[leg,anchor=south] at (0,{y(25) + 0.05:.2f}) {{masse volumique (g/cm³)}};\n"
    s += "\\node[legG,anchor=north] at (2.3,-0.08) {(échelle non proportionnelle)};\n"
    ye = y(1.0)
    s += f"\\fill[cyan!10] (-0.6,0) rectangle (5.2,{ye:.3f});\n\\fill[red!6] (-0.6,{ye:.3f}) rectangle (5.2,{y(25):.3f});\n"
    s += f"\\draw[blue!65!black,line width=1.2pt] (-0.6,{ye:.3f}) -- (5.2,{ye:.3f});\n\\node[legB,anchor=west] at (2.7,{ye + 0.18:.3f}) {{eau : $1{{,}}0$ g/cm³}};\n"
    for nom, r in vals:
        yy = y(r)
        s += f"\\fill[otInk] (0,{yy:.3f}) circle (0.05);\n\\node[legP,anchor=west] at (0.12,{yy:.3f}) {{{nom} : ${fr(r, 2) if r < 1 else fr(r, 1)}$}};\n"
    s += f"\\node[legR,anchor=west] at (2.7,{(ye + y(25)) / 2 + 0.5:.3f}) {{plus dense que l’eau :\\\\coule dans l’eau}};\n"
    s += f"\\node[legB,anchor=west] at (2.7,{ye / 2:.3f}) {{moins dense que l’eau :\\\\flotte sur l’eau}};\n"
    return tikz(s)


FIGURES["c_regle"] = echelle_rho()


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : trois cubes de 3 cm de côté
A1 = 3
V1 = A1 ** 3
M1 = {"A": round(RHO["aluminium"] * V1, 1), "B": round(RHO["cuivre"] * V1, 1), "C": round(RHO["liège"] * V1, 1)}
MAT1 = {"A": "aluminium", "B": "cuivre", "C": "liège"}


def cubes1(cor=False):
    s = ""
    for x, l in ((0.0, "A"), (2.6, "B"), (5.2, "C")):
        nom = f"{l} : {MAT1[l]}" if cor else f"cube {l}"
        s += cube_balance(x, MAT1[l], f"${fr(M1[l])}$ g", nom=nom, col="otGreenDark" if cor else "otInk")
        if cor:
            r_ = M1[l] / V1
            s += f"\\node[legV,anchor=north] at ({x},-0.5) {{${fr(r_, 2) if r_ < 1 else fr(r_, 1)}$ g/cm³}};\n"
    return tikz(s)


FIGURES["en1_cubes"] = cubes1()
FIGURES["ex1_cor"] = cubes1(cor=True)


def cubes_eau1():
    ye = 1.5
    s = f"\\fill[{EAU}] (0.04,0.04) rectangle (4.16,{ye:.2f});\n\\draw[cyan!50!black,line width=0.6pt] (0.04,{ye:.2f}) -- (4.16,{ye:.2f});\n"
    code, top = bloc_flottant(3.3, ye, 0.6, 0.6, RHO["liège"], 1.0, COUL["liège"][0])
    s += code
    s += f"\\filldraw[fill={COUL['aluminium'][0]},draw=otInk!75,line width=0.6pt] (0.4,0.04) rectangle (1.0,0.64);\n"
    s += f"\\filldraw[fill={COUL['cuivre'][0]},draw=otInk!75,line width=0.6pt] (1.6,0.04) rectangle (2.2,0.64);\n"
    s += "\\draw[verre,line width=1pt] (0,2.3) -- (0,0) -- (4.2,0) -- (4.2,2.3);\n"
    s += "\\node[leg,anchor=north] at (0.7,-0.06) {A :\\\\coule};\n\\node[leg,anchor=north] at (1.9,-0.06) {B :\\\\coule};\n"
    s += f"\\node[legV,anchor=south] at (3.3,{top + 0.05:.2f}) {{C flotte}};\n"
    return tikz(s)


FIGURES["ex1_cor2"] = cubes_eau1()

# ---------------------------------------------------------------------- ex2 : la masse volumique de l'huile
V2_H = 40
M2_H = round(V2_H * RHO["huile"], 1)


def etapes2(cor=False):
    code, _ = mesure_liquide(V2_H, RHO["huile"], "huile", HUILE, cor=True, num=False)
    lettres = ("C", "A", "B") if not cor else ("1", "2", "3")
    textes = ("mesurer\\\\$40$ mL", "tarer", "verser,\\\\peser")
    for x, l, t in zip((0.0, 3.2, 6.0), lettres, textes):
        st = "legV" if cor else "leg"
        code = code.replace("\\end{tikzpicture}", f"\\node[{st},anchor=north] at ({x:.2f},{-0.25 if x == 0 else -0.08:.2f}) {{{'étape ' if cor else ''}{l}{' :\\\\' + t if cor else ''}}};\n\\end{{tikzpicture}}")
    return code


FIGURES["en2_huile"] = etapes2()
FIGURES["ex2_cor"] = etapes2(cor=True)


def huile_eau():
    s = becher(0.0, 0.0, [(0.8, EAU), (0.5, HUILE)], larg=1.4, haut=1.8)
    s += "\\draw[rappel] (0.72,1.05) -- (1.1,1.15);\n\\node[leg,anchor=west] at (1.12,1.15) {huile au-dessus :\\\\$0{,}92$ g/cm³};\n"
    s += "\\draw[rappel] (0.72,0.4) -- (1.1,0.3);\n\\node[leg,anchor=west] at (1.12,0.3) {eau au fond :\\\\$1{,}0$ g/cm³};\n"
    return tikz(s)


FIGURES["ex2_cor2"] = huile_eau()


# ---------------------------------------------------------------------- ex3 : l'œuf qui flotte
RHO_OEUF, RHO_SALEE, RHO_MORTE = 1.03, 1.15, 1.24


def oeuf(x, y):
    return f"\\filldraw[fill=orange!12,draw=otInk!70,line width=0.6pt] ({x:.2f},{y:.2f}) ellipse (0.22 and 0.29);\n"


def verres3(cor=False):
    s = becher(0.0, 0.0, [(1.4, EAU)], larg=1.3, haut=1.8) + oeuf(0.0, 0.33)
    s += becher(3.2, 0.0, [(1.4, "cyan!14")], larg=1.3, haut=1.8)
    f = RHO_OEUF / RHO_SALEE
    s += oeuf(3.2, 1.4 - f * 0.58 + 0.29)
    if cor:
        s += "\\node[legB,anchor=north] at (0.0,-0.06) {verre 1 :\\\\eau douce,\\\\l’œuf coule};\n"
        s += "\\node[legV,anchor=north] at (3.2,-0.06) {verre 2 :\\\\eau salée,\\\\l’œuf flotte};\n"
    else:
        s += "\\node[leg,anchor=north] at (0.0,-0.06) {verre 1};\n\\node[leg,anchor=north] at (3.2,-0.06) {verre 2};\n"
    return tikz(s)


FIGURES["en3_oeufs"] = verres3()
FIGURES["ex3_cor"] = verres3(cor=True)


def mer_morte():
    s = "\\fill[cyan!22] (0,0) rectangle (5.0,1.0);\n\\draw[cyan!50!black,line width=0.7pt] (0,1.0) -- (5.0,1.0);\n"
    s += "\\fill[orange!30!white] (1.2,0.92) ellipse (0.95 and 0.2);\n"
    s += "\\fill[orange!30!white] (2.35,1.02) circle (0.2);\n\\fill[brown!65!black] (2.5,1.07) arc[start angle=20,end angle=200,radius=0.2] -- cycle;\n"
    s += "\\fill[blue!45!black] (0.75,0.88) rectangle (1.45,1.08);\n"
    s += "\\fill[otOrange!75] (1.45,0.86) rectangle (2.05,1.12);\n"
    s += soleil(4.3, 1.85, 0.25)
    s += "\\node[leg,anchor=north] at (2.5,-0.06) {mer Morte : eau très salée ($1{,}24$ g/cm³) :\\\\le corps flotte très haut};\n"
    return tikz(s)


FIGURES["ex3_cor2"] = mer_morte()

# ---------------------------------------------------------------------- ex4 : identifier un métal
M4, V4_1, V4_2 = 79.0, 50, 60
FIGURES["en4_metal"] = mesure_solide(V4_1, V4_2, M4, objet="metal")


def lecture4():
    k = 0.03
    s = eprouvette(0.0, 0.0, V4_1, 100, None, EAU, k) + eprouvette(2.7, 0.0, V4_2, 100, None, EAU, k)
    s += "\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.5pt] (2.52,0.05) rectangle (2.88,0.36);\n"
    s += f"\\draw[rappel] (0.4,{V4_1 * k:.3f}) -- (0.75,{V4_1 * k:.3f});\n\\node[legV,anchor=west] at (0.77,{V4_1 * k:.3f}) {{${V4_1}$ mL}};\n"
    s += f"\\draw[rappel] (3.1,{V4_2 * k:.3f}) -- (3.45,{V4_2 * k:.3f});\n\\node[legV,anchor=west] at (3.47,{V4_2 * k:.3f}) {{${V4_2}$ mL}};\n"
    s += f"\\node[legV,anchor=north] at (1.35,-0.3) {{$V = {V4_2} - {V4_1} = {V4_2 - V4_1}$ mL $= {V4_2 - V4_1}$ cm³}};\n"
    return tikz(s)


FIGURES["ex4_cor"] = lecture4()


def barres_metaux(marque, nom_marque):
    k = 0.35
    s = ""
    for j, m in enumerate(("aluminium", "fer", "cuivre", "plomb")):
        y = 2.1 - 0.6 * j
        r = RHO[m]
        s += f"\\filldraw[fill={COUL.get(m, ('otInk!30',))[0]},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({r * k:.3f},{y + 0.4:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.2:.2f}) {{{m}}};\n\\node[legP,anchor=west] at ({r * k + 0.08:.3f},{y + 0.2:.2f}) {{${fr(r, 1)}$}};\n"
    s += f"\\draw[red!70!black,line width=1pt,dashed] ({marque * k:.3f},-0.15) -- ({marque * k:.3f},2.7);\n"
    s += f"\\node[legR,anchor=south] at ({marque * k:.3f},2.7) {{{nom_marque}}};\n"
    s += "\\node[leg,anchor=north] at (2.0,-0.2) {masses volumiques en g/cm³};\n"
    return tikz(s)


FIGURES["ex4_cor2"] = barres_metaux(M4 / (V4_2 - V4_1), "mesure : $7{,}9$ g/cm³")

# ---------------------------------------------------------------------- ex5 : la droite de la masse volumique
RHO5 = 1.26
V5 = [10, 20, 30, 40, 50]
M5 = [round(v * RHO5, 1) for v in V5]


def graphe5(cor=False):
    extra = "\\addplot[only marks,mark=*,mark size=1.8pt,otNavy] coordinates {" + " ".join(f"({v},{m})" for v, m in zip(V5, M5)) + "};\n"
    series = []
    if cor:
        series = [([(0, 0), (55, 55 * RHO5)], "otNavy!60", "0.9pt")]
        extra += ("\\draw[otGreenDark,line width=0.7pt,dashed] (axis cs:40,0) -- (axis cs:40,50.4) -- (axis cs:0,50.4);\n"
                  "\\node[legV,anchor=north west] at (axis cs:41,48) {$40$ cm³ :\\\\$50{,}4$ g};\n")
    return courbe(series or [([(0, 0)], "white", "0pt")], 55, 0, 75, "0,10,...,50", "0,10,...,70",
                  xlabel="volume $V$ (cm³)", ylabel="masse $m$ (g)", extra=extra)


FIGURES["en5_graphe"] = graphe5()
FIGURES["ex5_cor"] = graphe5(cor=True)


def flacon5():
    k = 0.0019                                          # cm de hauteur par mL
    s = becher(0.0, 0.0, [(250 * k, "yellow!20")], larg=1.2, haut=1.8) + "\\node[leg,anchor=north] at (0.0,-0.06) {$250$ mL :\\\\$315$ g};\n"
    s += becher(3.2, 0.0, [(794 * k, "yellow!20")], larg=1.2, haut=1.8) + "\\node[leg,anchor=north] at (3.2,-0.06) {$1$ kg :\\\\environ $794$ mL};\n"
    return tikz(s)
FIGURES["ex5_cor2"] = flacon5()

# ---------------------------------------------------------------------- ex6 : le lingot
L6 = (8, 4, 1.5)
V6 = L6[0] * L6[1] * L6[2]
M6_VRAI, M6_FAUX = round(V6 * RHO["or"]), 545


def lingot(x, y, col, cor_txt=None, cotes=True, s_=0.42):
    a, b, h = L6[0] * s_, L6[1] * s_ * 0.5, L6[2] * s_
    s = f"\\filldraw[fill={col[0]},draw=otInk!75,line width=0.6pt] ({x:.2f},{y:.2f}) rectangle ({x + a:.3f},{y + h:.3f});\n"
    s += f"\\filldraw[fill={col[1]},draw=otInk!75,line width=0.6pt] ({x:.2f},{y + h:.3f}) -- ({x + b:.3f},{y + h + b * 0.6:.3f}) -- ({x + a + b:.3f},{y + h + b * 0.6:.3f}) -- ({x + a:.3f},{y + h:.3f}) -- cycle;\n"
    s += f"\\filldraw[fill={col[2]},draw=otInk!75,line width=0.6pt] ({x + a:.3f},{y:.2f}) -- ({x + a + b:.3f},{y + b * 0.6:.3f}) -- ({x + a + b:.3f},{y + h + b * 0.6:.3f}) -- ({x + a:.3f},{y + h:.3f}) -- cycle;\n"
    if cotes:
        s += f"\\node[leg,anchor=north] at ({x + a / 2:.2f},{y - 0.05:.2f}) {{${L6[0]}$ cm}};\n"
        s += f"\\node[leg,anchor=east] at ({x - 0.05:.2f},{y + h / 2:.2f}) {{${fr(L6[2])}$ cm}};\n"
        s += f"\\node[leg,anchor=north west] at ({x + a + b / 2:.2f},{y + b * 0.3:.2f}) {{${L6[1]}$ cm}};\n"
    return s


def lingot6():
    s = lingot(0.6, 0.0, COUL["or"]) + "\\node[legN,anchor=south] at (2.4,1.55) {masse mesurée : $545$ g};\n"
    return tikz(s)


FIGURES["en6_lingot"] = lingot6()


def barres6():
    k = 0.032
    s = ""
    for j, (t, m, c) in enumerate((("si c’était de l’or", M6_VRAI, "yellow!70!orange"), ("lingot mesuré", M6_FAUX, "otInk!35"))):
        y = 1.0 - 0.7 * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({m * k / 10:.3f},{y + 0.45:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.22:.2f}) {{{t}}};\n\\node[legP,anchor=west] at ({m * k / 10 + 0.08:.3f},{y + 0.22:.2f}) {{${m}$ g}};\n"
    s += f"\\node[legV,anchor=north] at (1.4,-0.1) {{même volume : $48$ cm³}};\n"
    return tikz(s)


FIGURES["ex6_cor"] = barres6()


def barres_metaux6():
    k = 0.2
    s = ""
    for j, m in enumerate(("fer", "cuivre", "plomb", "or")):
        y = 2.1 - 0.6 * j
        r = RHO[m]
        s += f"\\filldraw[fill={COUL.get(m, ('otInk!35',))[0] if m != 'plomb' else 'otInk!35'},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({r * k:.3f},{y + 0.4:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.2:.2f}) {{{m}}};\n\\node[legP,anchor=west] at ({r * k + 0.08:.3f},{y + 0.2:.2f}) {{${fr(r, 1)}$}};\n"
    r6 = M6_FAUX / V6
    s += f"\\draw[red!70!black,line width=1pt,dashed] ({r6 * k:.3f},-0.15) -- ({r6 * k:.3f},2.7);\n"
    s += f"\\node[legR,anchor=south] at ({r6 * k:.3f},2.7) {{lingot : $11{{,}}4$ g/cm³}};\n"
    s += "\\node[leg,anchor=north] at (2.0,-0.2) {masses volumiques en g/cm³};\n"
    return tikz(s)


FIGURES["ex6_cor2"] = barres_metaux6()

# ---------------------------------------------------------------------- ex7 : la colonne de liquides
V7 = 100


def colonne7(cor=False):
    s = colonne(cor=True, objets=cor, legende=cor)
    if not cor:
        s = s.replace("\\fill[orange!45]", "\\fill[white]").replace("\\fill[cyan!22]", "\\fill[white]").replace("\\fill[yellow!45]", "\\fill[white]")
        s = "".join(l + "\n" for l in s.splitlines() if "otInk!45,line width=0.5pt" not in l)
        s += "\\node[leg,anchor=north] at (0,-0.06) {éprouvette vide};\n"
        s += "\\filldraw[fill=brown!25!orange!35,draw=otInk!75,line width=0.6pt] (1.4,2.6) rectangle (1.8,3.0);\n\\node[leg,anchor=west] at (1.9,2.8) {liège : $0{,}24$ g/cm³};\n"
        s += "\\filldraw[fill=red!45,draw=otInk!75,line width=0.6pt] (1.4,1.6) rectangle (1.8,2.0);\n\\node[leg,anchor=west] at (1.9,1.8) {plastique : $0{,}95$ g/cm³};\n"
        s += "\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.6pt] (1.4,0.6) -- (1.8,0.6) -- (1.88,0.76) -- (1.8,0.92) -- (1.4,0.92) -- (1.32,0.76) -- cycle;\n\\node[leg,anchor=west] at (1.95,0.76) {écrou en fer : $7{,}9$ g/cm³};\n"
    return tikz(s)


FIGURES["en7_colonne"] = colonne7()
FIGURES["ex7_cor"] = colonne7(cor=True)


def masses7():
    k = 0.018
    s = ""
    for j, (n, c) in enumerate((("miel", MIEL), ("eau", EAU), ("huile", HUILE))):
        m = V7 * RHO[n]
        y = 1.2 - 0.6 * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({m * k:.3f},{y + 0.4:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.2:.2f}) {{{n}}};\n\\node[legP,anchor=west] at ({m * k + 0.08:.3f},{y + 0.2:.2f}) {{${m:g}$ g}};\n"
    s += f"\\node[legV,anchor=north] at (1.3,-0.1) {{total : $140 + 100 + 92 = 332$ g}};\n"
    return tikz(s)


FIGURES["ex7_cor2"] = masses7()

# ---------------------------------------------------------------------- ex8 : glaçon, eau et alcool ; l'iceberg
RHO_GLACE8, RHO_MER8 = 0.92, 1.03


def verres8(cor=False):
    s = becher(0.0, 0.0, [(1.4, EAU)], larg=1.3, haut=1.8)
    code, top = bloc_flottant(0.0, 1.4, 0.45, 0.45, RHO_GLACE8, 1.0, "cyan!8")
    s += code
    s += becher(3.2, 0.0, [(1.4, ETHANOL)], larg=1.3, haut=1.8)
    s += "\\filldraw[fill=cyan!8,draw=otInk!75,line width=0.6pt] (2.975,0.04) rectangle (3.425,0.49);\n"
    if cor:
        s += "\\node[legB,anchor=north] at (0.0,-0.06) {eau ($1{,}0$ g/cm³) :\\\\le glaçon flotte};\n"
        s += "\\node[legR,anchor=north] at (3.2,-0.06) {alcool ($0{,}79$ g/cm³) :\\\\le glaçon coule};\n"
    else:
        s += "\\node[leg,anchor=north] at (0.0,-0.06) {verre A : eau};\n\\node[leg,anchor=north] at (3.2,-0.06) {verre B : alcool};\n"
    return tikz(s)


FIGURES["en8_verres"] = verres8()
FIGURES["ex8_cor"] = verres8(cor=True)


def aire_sous(pts, ye):
    """Aire de la partie du polygone située sous la droite y = ye (découpage de Sutherland-Hodgman)."""
    out = []
    n = len(pts)
    for k in range(n):
        (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % n]
        in1, in2 = y1 <= ye, y2 <= ye
        if in1:
            out.append((x1, y1))
        if in1 != in2:
            t = (ye - y1) / (y2 - y1)
            out.append((x1 + t * (x2 - x1), ye))
    return abs(sum(out[k][0] * out[(k + 1) % len(out)][1] - out[(k + 1) % len(out)][0] * out[k][1] for k in range(len(out)))) / 2


ICE_PTS = [(1.2, 0.0), (0.4, 0.9), (0.6, 2.0), (1.0, 2.55), (1.45, 3.1), (2.15, 3.0), (2.65, 2.55), (3.3, 1.6), (3.0, 0.5), (2.2, 0.05)]


def ligne_eau(pts, f):
    lo, hi = 0.0, max(y for _, y in pts)
    total = aire_sous(pts, hi + 1)
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if aire_sous(pts, mid) < f * total else (lo, mid)
    return (lo + hi) / 2


def iceberg():
    f = RHO_GLACE8 / RHO_MER8
    ye = ligne_eau(ICE_PTS, f)
    H = max(y for _, y in ICE_PTS)
    COMPTES["iceberg"] = round(aire_sous(ICE_PTS, ye) / aire_sous(ICE_PTS, H + 1), 3)
    s = f"\\fill[cyan!25] (-0.3,0) rectangle (4.0,{ye:.3f});\n"
    s += "\\filldraw[fill=cyan!6,draw=cyan!45!black,line width=0.7pt] " + " -- ".join(f"({x},{y:.3f})" for x, y in ICE_PTS) + " -- cycle;\n"
    s += f"\\draw[blue!55!black,line width=0.8pt] (-0.3,{ye:.3f}) -- (4.0,{ye:.3f});\n"
    s += f"\\node[legN,anchor=west] at (4.15,{ye / 2:.3f}) {{sous l’eau :\\\\environ $90$ \\%\\\\du volume}};\n"
    s += f"\\node[legN,anchor=west] at (4.15,{ye + 0.35:.3f}) {{hors de l’eau :\\\\environ $10$ \\%}};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = iceberg()

# ---------------------------------------------------------------------- ex9 : le camion-citerne
V9, M9_MAX = 30, 25000
RHO9 = {"lait": 1.03, "essence": 0.75}


def camion(x=0.0, y=0.0, niveau=None, col="white"):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.8pt,rounded corners=10pt] ({x + 1.5:.2f},{y + 0.55:.2f}) rectangle ({x + 5.8:.2f},{y + 1.85:.2f});\n"
    if niveau:
        s += f"\\begin{{scope}}\\clip[rounded corners=10pt] ({x + 1.5:.2f},{y + 0.55:.2f}) rectangle ({x + 5.8:.2f},{y + 1.85:.2f});\n\\fill[{col}] ({x + 1.5:.2f},{y + 0.55:.2f}) rectangle ({x + 5.8:.2f},{y + 0.55 + 1.3 * niveau:.3f});\n\\end{{scope}}\n"
        s += f"\\draw[otInk!75,line width=0.8pt,rounded corners=10pt] ({x + 1.5:.2f},{y + 0.55:.2f}) rectangle ({x + 5.8:.2f},{y + 1.85:.2f});\n"
    s += f"\\filldraw[fill=red!55,draw=otInk!75,line width=0.8pt,rounded corners=3pt] ({x:.2f},{y + 0.4:.2f}) -- ({x:.2f},{y + 1.35:.2f}) -- ({x + 0.35:.2f},{y + 1.75:.2f}) -- ({x + 1.35:.2f},{y + 1.75:.2f}) -- ({x + 1.35:.2f},{y + 0.4:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=cyan!15,draw=otInk!70,line width=0.5pt] ({x + 0.45:.2f},{y + 1.1:.2f}) -- ({x + 0.45:.2f},{y + 1.6:.2f}) -- ({x + 1.15:.2f},{y + 1.6:.2f}) -- ({x + 1.15:.2f},{y + 1.1:.2f}) -- cycle;\n"
    s += f"\\fill[otInk!70] ({x:.2f},{y + 0.38:.2f}) rectangle ({x + 5.9:.2f},{y + 0.55:.2f});\n"
    for xr in (0.65, 3.4, 4.25, 5.1):
        s += f"\\filldraw[fill=black!80,draw=black,line width=0.5pt] ({x + xr:.2f},{y + 0.3:.2f}) circle (0.3);\n\\fill[otInk!40] ({x + xr:.2f},{y + 0.3:.2f}) circle (0.12);\n"
    return s


def camion9():
    s = camion() + "\\node[leg,anchor=north] at (3.0,-0.08) {citerne de $30$ m³ ; chargement maximal : $25$ t};\n"
    return tikz(s)


FIGURES["en9_camion"] = camion9()


def barres9():
    k = 0.11
    s = ""
    for j, (t, m) in enumerate((("lait (plein)", V9 * 1000 * RHO9["lait"] / 1000), ("essence (plein)", V9 * 1000 * RHO9["essence"] / 1000))):
        y = 1.0 - 0.7 * j
        c = "red!40" if m > 25 else "green!35"
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({m * k:.3f},{y + 0.45:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.22:.2f}) {{{t}}};\n\\node[legP,anchor=west] at ({max(m, 25) * k + 0.12:.3f},{y + 0.22:.2f}) {{${fr(m, 1)}$ t}};\n"
    s += f"\\draw[red!70!black,line width=1pt,dashed] ({25 * k:.3f},-0.15) -- ({25 * k:.3f},1.75);\n\\node[legR,anchor=south] at ({25 * k:.3f},1.75) {{limite : $25$ t}};\n"
    return tikz(s)


FIGURES["ex9_cor"] = barres9()
V9_LAIT_MAX = math.floor(M9_MAX / (RHO9["lait"] * 1000) * 10) / 10


def camion9_lait():
    s = camion(niveau=V9_LAIT_MAX / V9, col="white!92!yellow") + "\\node[legV,anchor=north] at (3.0,-0.1) {au plus $24{,}2$ m³ de lait};\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (2.45,1.22) rectangle (4.85,1.72);\n\\node[legP] at (3.65,1.47) {lait : $1{,}03$ kg/L};\n"
    return tikz(s)


FIGURES["ex9_cor2"] = camion9_lait()

# ---------------------------------------------------------------------- ex10 : pourquoi un bateau en acier flotte
M10, V10_COQUE, RHO_ACIER = 2000, 5.0, 7900
V10_BLOC = M10 / RHO_ACIER
RHO10_BATEAU = M10 / V10_COQUE


def bateau(x, y, ye, f=0.4, coque=True):
    """Coque en forme de boîte (péniche) de 1,0 cm de haut : la hauteur immergée vaut f fois la hauteur."""
    yb = ye - f * 1.0
    return (f"\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.8pt] ({x - 1.2:.2f},{yb + 1.0:.3f}) -- ({x - 1.2:.2f},{yb:.3f}) -- ({x + 1.2:.2f},{yb:.3f}) "
            f"-- ({x + 1.2:.2f},{yb + 1.0:.3f}) -- ({x + 1.1:.2f},{yb + 1.0:.3f}) -- ({x + 1.1:.2f},{yb + 0.1:.3f}) -- ({x - 1.1:.2f},{yb + 0.1:.3f}) "
            f"-- ({x - 1.1:.2f},{yb + 1.0:.3f}) -- cycle;\n")


def bateau10():
    ye = 1.3
    s = f"\\fill[{EAU}] (-0.2,0) rectangle (6.4,{ye:.2f});\n\\draw[cyan!50!black,line width=0.7pt] (-0.2,{ye:.2f}) -- (6.4,{ye:.2f});\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!85,line width=0.7pt] (0.6,0.02) rectangle (1.2,0.62);\n"
    s += "\\node[leg,anchor=south] at (0.9,1.45) {bloc d’acier :\\\\$2\\,000$ kg};\n\\draw[rappel] (0.9,1.45) -- (0.9,0.66);\n"
    s += bateau(4.2, 0, ye, f=0.4)
    s += "\\node[leg,anchor=south] at (4.2,2.05) {coque d’acier : $2\\,000$ kg,\\\\volume extérieur : $5$ m³};\n"
    return tikz(s)


FIGURES["en10_bateaux"] = bateau10()


def fr_milliers(n):
    return f"{round(n):,}".replace(",", "\\,")


def barres10():
    k = 0.00045
    s = ""
    for j, (t, r, c) in enumerate((("bloc d’acier", RHO_ACIER, "otInk!60"), ("eau", 1000, "cyan!35"), ("bateau (coque + air)", RHO10_BATEAU, "green!35"))):
        y = 1.3 - 0.6 * j
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({r * k:.3f},{y + 0.4:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.2:.2f}) {{{t}}};\n"
        s += f"\\node[legP,anchor=west] at ({r * k + 0.08:.3f},{y + 0.2:.2f}) {{${fr_milliers(r)}$ kg/m³}};\n"
    return tikz(s)


FIGURES["ex10_cor"] = barres10()


def bateau10_cor():
    ye = 1.3
    s = f"\\fill[{EAU}] (-1.6,0) rectangle (1.6,{ye:.2f});\n\\draw[cyan!50!black,line width=0.7pt] (-1.6,{ye:.2f}) -- (1.6,{ye:.2f});\n"
    s += bateau(0.0, 0, ye, f=RHO10_BATEAU / 1000)
    yb = ye - RHO10_BATEAU / 1000
    s += f"\\draw[otNavy,line width=0.6pt,decorate,decoration={{brace,amplitude=3pt,mirror}}] (1.75,{yb:.3f}) -- (1.75,{ye:.3f});\n"
    s += f"\\node[legN,anchor=west] at (1.9,{(yb + ye) / 2:.3f}) {{$40$ \\% de la hauteur\\\\de la coque immergés}};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = bateau10_cor()
