# -*- coding: utf-8 -*-
"""Figures de la notion « Masse et volume » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : masses et volumes définis une fois et relus par verif_548.py ; lecture au bas du ménisque (le bas du ménisque est tracé exactement au niveau lu) ; volume d'un solide par déplacement d'eau (V2 − V1) ; 1 mL = 1 cm³, 1 L = 1 dm³ ; masses de 1 L : eau 1 000 g, huile 920 g, miel 1 420 g ; graduations détaillées (un trait tous les 2 mL).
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


# ###################################################################### PROPRE AU CHAPITRE (masse et volume, 5e)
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


# ###################################################################### COURS
FIGURES["c_balance"] = tikz(balance2(0.0, 0.0, "$125$ g") + becher2(0.0, 0.88, 0.62),
                            lab(1.3, 0.54, "écran : la masse\\\\s’affiche en grammes", "leg", "west"),
                            lab(-0.3, -0.15, "touche TARE : remet l’écran à zéro", "leg", "north"))
FIGURES["c_unites_masse"] = tikz(chaine(["t", "kg", "g", "mg"]))


def cubes_cours():
    s = cube3d(0.0, 0.0, 2.4) + cube3d(3.6, 0.0, 0.3, "otOrange!35", "otOrange!20", "otOrange!50")
    s += lab(1.6, -0.15, "$1$ dm$^3$ $= 1$ L\\\\$= 1~000$ mL", "legN", "north")
    s += lab(3.85, -0.15, "$1$ cm$^3$\\\\$= 1$ mL", "legN", "north")
    s += lab(2.0, -1.65, "il faut $1~000$ petits cubes de $1$ cm$^3$\\\\pour remplir le grand cube de $1$ dm$^3$", "legG", "north")
    return tikz(s)


FIGURES["c_unites_volume"] = cubes_cours()


def lecture_cours():
    s = eprouvette_g(0.0, 0.0, 64, 100, 0.035, 2, 10)
    yv = 64 * 0.035
    s += oeil(-2.0, yv, 1) + f"\\draw[otGreenDark,line width=0.7pt,dashed] (-1.68,{yv:.3f}) -- (-0.4,{yv:.3f});\n"
    s += oeil(-2.0, yv + 0.85, 1) + oeil(-2.0, yv - 0.85, 1)
    s += lab(-2.4, yv, "juste", "legV", "east") + lab(-2.4, yv + 0.85, "trop haut", "legR", "east") + lab(-2.4, yv - 0.85, "trop bas", "legR", "east")
    s += lab(0.0, -0.3, "œil à la hauteur du bas\\\\du ménisque : $V = 64$ mL", "legG", "north")
    return tikz(s)


FIGURES["c_eprouvette"] = lecture_cours()
V1_C, V2_C = 40, 55


def deplacement(v1, v2, noms=True, legende=None, st="legG", k=0.035, vmax=100):
    pierre = caillou(4.0, 0.05, 1.0)
    s = eprouvette_g(0.0, 0.0, v1, vmax, k, 2, 10) + eprouvette_g(4.0, 0.0, v2, vmax, k, 2, 10, objet=pierre)
    if noms:
        s += lab(0.0, -0.3, f"avant : $V_1 = {v1}$ mL", "leg", "north") + lab(4.0, -0.3, f"après : $V_2 = {v2}$ mL", "leg", "north")
    s += fleche(1.25, 1.6, 2.75, 1.6, "flN") + lab(2.0, 1.7, "on plonge\\\\l’objet", "legN", "south")
    if legende:
        s += lab(2.0, -1.0, legende, st, "north")
    return tikz(s)


FIGURES["c_deplacement"] = deplacement(V1_C, V2_C, legende=f"volume de l’objet :\\\\$V = {V2_C} - {V1_C} = {V2_C - V1_C}$ mL $= {V2_C - V1_C}$ cm$^3$")


def trois_bouteilles(masses=True, liste=(("eau", EAU_C), ("huile", HUILE_C), ("miel", MIEL_C))):
    s = ""
    for k, (nom, c) in enumerate(liste):
        x = 2.5 * k
        m = round(1000 * M_PAR_ML[nom])
        s += balance2(x, 0.0, f"${nb(m)}$ g" if masses else "?") + bouteille(x, 0.88, 0.85, c)
        s += lab(x, -0.15, f"$1$ L {de_(nom)}", "leg", "north")
    return tikz(s)


FIGURES["c_meme_volume"] = trois_bouteilles()
PTS_EAU = [(v, v * 1.0) for v in (20, 40, 60, 80, 100)]
PTS_HUILE = [(v, round(v * 0.92, 1)) for v in (20, 40, 60, 80, 100)]
NOMS_GR = ("\\node[legB,anchor=west] at (axis cs:101,100) {eau};\n\\node[legO,anchor=west] at (axis cs:101,90) {huile};\n")
FIGURES["c_graphe"] = graphe_mv([(PTS_EAU, "blue!65!black", (100, 100)), (PTS_HUILE, "otOrange!85!black", (100, 92))], 100, 110,
                                "0,20,...,100", "0,20,...,100", extra=NOMS_GR,
                                legende="droites qui passent par l’origine :\\\\la masse est proportionnelle au volume")


def pate():
    s = ""
    formes = [("boule", "\\filldraw[fill=green!45!black!35,draw=otInk!70,line width=0.6pt] (0,1.18) circle (0.3);\n"),
              ("boudin", "\\filldraw[fill=green!45!black!35,draw=otInk!70,line width=0.6pt,rounded corners=4pt] (1.85,0.92) rectangle (3.15,1.12);\n"),
              ("trois morceaux", "".join(f"\\filldraw[fill=green!45!black!35,draw=otInk!70,line width=0.6pt] ({4.6 + 0.4 * i:.2f},1.05) circle (0.15);\n" for i in range(3)))]
    for k, (nom, dessin) in enumerate(formes):
        x = 2.5 * k
        s += balance2(x, 0.0, "$85$ g") + dessin
        s += lab(x, -0.15, nom, "leg", "north")
    s += lab(2.5, -0.8, "la masse ne dépend pas de la forme", "legV", "north")
    return tikz(s)


FIGURES["c_pate"] = pate()

# ###################################################################### EXERCICES
M1_VIDE, M1_PLEIN = 52, 177
FIGURES["en1_balance"] = tikz(balance2(0.0, 0.0, f"${M1_VIDE}$ g") + becher2(0.0, 0.88, 0.0),
                              balance2(3.0, 0.0, f"${M1_PLEIN}$ g") + becher2(3.0, 0.88, 0.62),
                              lab(0.0, -0.15, "bécher vide", "leg", "north"), lab(3.0, -0.15, "bécher et eau", "leg", "north"))
FIGURES["ex1_cor"] = tikz(balance2(0.0, 0.0, f"${M1_VIDE}$ g") + becher2(0.0, 0.88, 0.0),
                          balance2(3.0, 0.0, f"${M1_PLEIN}$ g") + becher2(3.0, 0.88, 0.62),
                          lab(1.5, -0.2, f"masse de l’eau : ${M1_PLEIN} - {M1_VIDE} = {M1_PLEIN - M1_VIDE}$ g", "legV", "north"))
FIGURES["ex1_cor2"] = tikz(chaine(["kg", "g", "mg"]),
                           lab(2.7, -0.55, "$125$ g $= 0{,}125$ kg $= 125~000$ mg", "legV", "north"))


def zoom_epr(v, cor=False, vmin=50, vmax=80, k=0.12):
    demi = 0.5
    y0 = 0.0
    H = (vmax - vmin) * k
    s = menisque(0.0, y0 + (v - vmin) * k, demi, EAU_C, bas=y0)
    s += f"\\draw[verre] ({-demi:.2f},{y0:.2f}) -- ({-demi:.2f},{H:.2f}) ({demi:.2f},{y0:.2f}) -- ({demi:.2f},{H:.2f});\n"
    for yy in (y0, H):
        s += f"\\draw[otInk!55,line width=0.6pt,dashed] ({-demi - 0.15:.2f},{yy:.2f}) -- ({demi + 0.15:.2f},{yy:.2f});\n"
    vv = vmin
    while vv <= vmax:
        long_ = vv % 10 == 0
        s += f"\\draw[otInk!80,line width={0.6 if long_ else 0.4}pt] ({demi:.3f},{(vv - vmin) * k:.3f}) -- ({demi - (0.3 if long_ else 0.15):.3f},{(vv - vmin) * k:.3f});\n"
        if long_:
            s += f"\\node[leg,anchor=west] at ({demi + 0.08:.3f},{(vv - vmin) * k:.3f}) {{{vv}}};\n"
        vv += 2
    s += lab(0.0, -0.2, "graduations : un trait tous les $2$ mL", "legG", "north")
    if cor:
        yv = (v - vmin) * k
        s += oeil(-2.2, yv, 1) + f"\\draw[otGreenDark,line width=0.8pt,dashed] (-1.88,{yv:.3f}) -- ({-demi - 0.05:.3f},{yv:.3f});\n"
        s += lab(1.4, yv, f"$V = {v}$ mL", "legV", "west")
    return tikz(s)


V2_ = 64
FIGURES["en2_zoom"] = zoom_epr(V2_)
FIGURES["ex2_cor"] = zoom_epr(V2_, True)


def yeux2():
    s = eprouvette_g(0.0, 0.0, 64, 100, 0.035, 2, 10, labels=True)
    yv = 64 * 0.035
    for dy, txt, st in ((0.85, "trop haut :\\\\erreur", "legR"), (0.0, "à la hauteur\\\\du ménisque", "legV"),
                        (-0.85, "trop bas :\\\\erreur", "legR")):
        s += oeil(-1.9, yv + dy, 1) + lab(-2.3, yv + dy, txt, st, "east")
    s += f"\\draw[otGreenDark,line width=0.7pt,dashed] (-1.58,{yv:.3f}) -- (-0.4,{yv:.3f});\n"
    return tikz(s)


FIGURES["ex2_cor2"] = yeux2()


def canette(x, y):
    return (f"\\filldraw[fill=red!45,draw=otInk!75,line width=0.7pt,rounded corners=3pt] ({x - 0.32:.2f},{y:.2f}) rectangle ({x + 0.32:.2f},{y + 1.15:.2f});\n"
            f"\\draw[otInk!60,line width=0.6pt] ({x - 0.28:.2f},{y + 1.05:.2f}) -- ({x + 0.28:.2f},{y + 1.05:.2f});\n")


def cuillere(x, y):
    return (f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt] ({x - 0.55:.2f},{y + 0.35:.2f}) ellipse (0.32 and 0.2);\n"
            f"\\draw[otInk!75,line width=2.2pt,line cap=round] ({x - 0.25:.2f},{y + 0.38:.2f}) -- ({x + 0.6:.2f},{y + 0.55:.2f});\n")


def aquarium(x, y):
    return (f"\\fill[cyan!18] ({x - 0.8:.2f},{y:.2f}) rectangle ({x + 0.8:.2f},{y + 0.85:.2f});\n"
            f"\\draw[otInk!70,line width=0.9pt] ({x - 0.8:.2f},{y + 1.05:.2f}) -- ({x - 0.8:.2f},{y:.2f}) -- ({x + 0.8:.2f},{y:.2f}) -- ({x + 0.8:.2f},{y + 1.05:.2f});\n")


def objets3():
    s = bouteille(0.0, 0.0, 0.85, EAU_C, h=1.5, w=0.7) + canette(2.0, 0.0) + cuillere(4.0, 0.0) + aquarium(6.3, 0.0)
    for x, t in ((0.0, "bouteille :\\\\$1{,}5$ L"), (2.0, "canette :\\\\$33$ cL"), (4.0, "cuillère :\\\\$5$ mL"), (6.3, "aquarium :\\\\$60$ dm$^3$")):
        s += lab(x, -0.15, t, "leg", "north")
    return tikz(s)


FIGURES["en3_objets"] = objets3()
FIGURES["ex3_cor"] = tikz(tableau_fig([["objet", "conversion"], ["bouteille", "$1{,}5$ L $= 1~500$ mL"], ["canette", "$33$ cL $= 330$ mL"],
                                       ["cuillère", "$5$ mL $= 5$ cm$^3$"], ["aquarium", "$60$ dm$^3$ $= 60$ L"]], [2.2, 4.0]))
FIGURES["ex3_cor2"] = cubes_cours()

V1_4, V2_4 = 50, 68
FIGURES["en4_caillou"] = deplacement(V1_4, V2_4)
FIGURES["ex4_cor"] = deplacement(V1_4, V2_4, legende=f"$V = {V2_4} - {V1_4} = {V2_4 - V1_4}$ mL", st="legV")
FIGURES["ex4_cor2"] = tikz(carte([(f"$V = V_2 - V_1$", "leg"), (f"$V = {V2_4} - {V1_4} = {V2_4 - V1_4}$ mL", "leg"),
                                  (f"$1$ mL $= 1$ cm$^3$, donc $V = {V2_4 - V1_4}$ cm$^3$", "legV")], titre="volume du caillou", larg=6.0))

FIGURES["en5_bouteilles"] = trois_bouteilles()


def barres5():
    k = 0.0028
    s = ""
    for i, (nom, c) in enumerate((("eau", EAU_C), ("huile", HUILE_C), ("miel", MIEL_C))):
        m = 1000 * M_PAR_ML[nom]
        y = -0.75 * i
        s += f"\\filldraw[fill={c},draw=otInk!70,line width=0.6pt] (0,{y:.2f}) rectangle ({m * k:.3f},{y + 0.45:.2f});\n"
        s += lab(-0.15, y + 0.225, f"$1$ L {de_(nom)}", "leg", "east")
        s += lab(m * k + 0.12, y + 0.225, f"${nb(m)}$ g", "leg", "west")
    s += "\\draw[otInk!70,line width=0.8pt] (0,0.6) -- (0,-1.65);\n"
    s += lab(2.0, -1.8, "même volume, masses différentes", "legV", "north")
    return tikz(s)


FIGURES["ex5_cor"] = barres5()


def meme_masse():
    s = bouteille(0.0, 0.0, 0.8, EAU_C, h=2.2, w=0.95) + bouteille(3.0, 0.0, 0.87, HUILE_C, h=2.2, w=0.95)
    hc = 2.2 * 0.68
    y1 = hc * 0.8
    s += f"\\draw[red!70!black,line width=0.7pt,dashed] (-0.7,{y1:.3f}) -- (3.7,{y1:.3f});\n"
    s += lab(3.8, y1, "repère $1$ L", "legR", "west")
    s += lab(0.0, -0.15, "$1$ kg d’eau", "leg", "north") + lab(3.0, -0.15, "$1$ kg d’huile", "leg", "north")
    s += lab(1.5, -0.8, "même masse : l’huile occupe\\\\un peu plus de place", "legV", "north")
    return tikz(s)


FIGURES["ex5_cor2"] = meme_masse()
T6 = [(20, 20), (40, 40), (60, 60), (100, None), (250, None)]
FIGURES["en6_tableau"] = tikz(tableau_fig([["volume d’eau", "masse"]] + [[f"${v}$ mL", f"${m}$ g" if m else "?"] for v, m in T6], [2.6, 2.2]))
FIGURES["ex6_cor"] = graphe_mv([([(20, 20), (40, 40), (60, 60)], "blue!65!black", (110, 110))], 110, 115, "0,20,...,100", "0,20,...,100",
                               legende="les points sont alignés avec l’origine :\\\\$1$ mL d’eau a une masse de $1$ g")
FIGURES["ex6_cor2"] = tikz(tableau_fig([["volume d’eau", "masse"]] + [[f"${v}$ mL", f"${v}$ g"] for v, _ in T6], [2.6, 2.2]),
                           lab(2.4, -hauteur_tableau([["a"]] * 6) - 0.2, "masse en g $=$ volume en mL", "legV", "north"))

H7 = [(100, 92), (50, 46), (250, 230), (300, 276)]


def huile7():
    s = bouteille(0.0, 0.0, 0.0, HUILE_C, h=1.6, w=0.75) + lab(0.0, -0.15, "flacon vide\\\\de $250$ mL", "leg", "north")
    s += becher2(2.4, 0.0, 0.85, HUILE_C, 1.1, 1.1) + lab(2.4, -0.15, "$300$ g d’huile", "leg", "north")
    s += f"\\begin{{scope}}[shift={{(6.0,0.15)}}]\n" + carte([("$100$ mL d’huile", "leg"), ("ont une masse de $92$ g", "leg")], larg=4.6, h_l=0.55) + "\\end{scope}\n"
    return tikz(s)


FIGURES["en7_huile"] = huile7()
FIGURES["ex7_cor"] = tikz(tableau_fig([["volume d’huile", "masse"]] + [[f"${v}$ mL", f"${m}$ g"] for v, m in H7], [2.8, 2.2]))


def barres7():
    k = 0.012
    s = ""
    for i, (nom, m, c) in enumerate((("flacon de $250$ mL", 230, HUILE_C), ("huile de Lou", 300, "orange!55"))):
        y = -0.75 * i
        s += f"\\filldraw[fill={c},draw=otInk!70,line width=0.6pt] (0,{y:.2f}) rectangle ({m * k:.3f},{y + 0.45:.2f});\n"
        s += lab(-0.15, y + 0.225, nom, "leg", "east") + lab(m * k + 0.12, y + 0.225, f"${m}$ g", "leg", "west")
    s += "\\draw[otInk!70,line width=0.8pt] (0,0.6) -- (0,-0.9);\n"
    s += lab(1.5, -1.05, "$300$ g $> 230$ g : le flacon est trop petit", "legR", "north")
    return tikz(s)


FIGURES["ex7_cor2"] = barres7()
N8, V8, M8 = 100, 5, 5.0


def gouttes():
    s = eprouvette_g(0.0, 0.0, 5, 10, 0.3, 0.5, 2, labels=True)
    s += "\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.6pt] (-0.12,3.75) -- (-0.04,3.45) -- (0.04,3.45) -- (0.12,3.75) -- cycle;\n"
    s += "\\filldraw[fill=red!45,draw=otInk!75,line width=0.6pt,rounded corners=3pt] (-0.17,3.75) rectangle (0.17,4.25);\n"
    for yy in (3.1, 2.6):
        s += f"\\fill[cyan!45] (0,{yy:.2f}) circle (0.05);\n"
    s += lab(0.9, 3.9, "compte-gouttes", "leg", "west")
    s += lab(0.0, -0.3, f"${N8}$ gouttes versées :\\\\l’eau atteint ${V8}$ mL", "leg", "north")
    return tikz(s)


FIGURES["en8_gouttes"] = gouttes()
FIGURES["ex8_cor"] = tikz(tableau_fig([["nombre\\\\de gouttes", "volume", "masse"], ["$100$", "$5$ mL", "$5$ g"], ["$20$", "$1$ mL", "$1$ g"],
                                       ["$1$", "$0{,}05$ mL", "$0{,}05$ g"]], [2.8, 2.0, 1.8]))
FIGURES["ex8_cor2"] = tikz(carte([("$1$ L $= 1~000$ mL", "leg"), ("$1~000 \\times 20 = 20~000$ gouttes", "legV")], titre="gouttes dans $1$ L d’eau", larg=5.4))


def liquides9():
    s = balance2(0.0, 0.0, "$50{,}0$ g") + becher2(0.0, 0.88, 0.45, "cyan!12") + lab(0.0, -0.15, "$50$ mL de A", "leg", "north")
    s += balance2(2.8, 0.0, "$39{,}5$ g") + becher2(2.8, 0.88, 0.45, "cyan!6") + lab(2.8, -0.15, "$50$ mL de B", "leg", "north")
    s += f"\\begin{{scope}}[shift={{(-0.8,-0.85)}}]\n" + tableau_fig([["liquide", "masse de $100$ mL"], ["eau", "$100$ g"], ["huile", "$92$ g"],
                                                                      ["éthanol", "$79$ g"]], [1.8, 3.4]) + "\\end{scope}\n"
    return tikz(s)


FIGURES["en9_liquides"] = liquides9()
FIGURES["ex9_cor"] = tikz(tableau_fig([["liquide", "$50$ mL", "$100$ mL"], ["A", "$50{,}0$ g", "$100$ g"], ["B", "$39{,}5$ g", "$79$ g"]],
                                      [1.6, 2.0, 2.0]),
                          lab(2.8, -hauteur_tableau([["a"]] * 3) - 0.2, "volume doublé : masse doublée", "legV", "north"))
FIGURES["ex9_cor2"] = tikz(carte([("A : $100$ g pour $100$ mL : c’est de l’eau", "legV"), ("B : $79$ g pour $100$ mL : c’est de l’éthanol", "legV")],
                                 titre="identification", larg=6.6))

V1_10, V2_10, N10, M10 = 200, 260, 10, 150


def billes(cor=False, x2=3.8, xb=6.9):
    bille = "\\filldraw[fill=blue!35,draw=otInk!70,line width=0.4pt] ({:.2f},{:.2f}) circle (0.1);\n"
    bl = "".join(bille.format(x2 + dx, 0.12 + dy)
                 for dx, dy in ((-0.2, 0), (0.0, 0), (0.2, 0), (-0.1, 0.17), (0.1, 0.17), (-0.2, 0.34), (0.0, 0.34), (0.2, 0.34), (-0.1, 0.51), (0.1, 0.51)))
    s = eprouvette_g(0.0, 0.0, V1_10, 500, 0.008, 20, 100) + eprouvette_g(x2, 0.0, V2_10, 500, 0.008, 20, 100, objet=bl)
    s += lab(0.0, -0.3, f"avant : ${V1_10}$ mL", "leg", "north") + lab(x2, -0.3, f"avec les ${N10}$ billes :\\\\${V2_10}$ mL", "leg", "north")
    s += fleche(1.25, 2.6, x2 - 0.75, 2.6, "flN") + lab((x2 + 0.5) / 2, 2.7, f"${N10}$ billes\\\\identiques", "legN", "south")
    s += balance2(xb, 0.0, f"${M10}$ g")
    s += "".join(bille.format(xb + 0.22 * (i - 2), 0.99) for i in range(5))
    s += "".join(bille.format(xb + 0.22 * (i - 2) + 0.11, 1.16) for i in range(4))
    s += bille.format(xb, 1.33)
    s += lab(xb, -0.15, f"les ${N10}$ billes", "leg", "north")
    if cor:
        s += lab(x2 / 2, -1.3, f"$10$ billes : ${V2_10} - {V1_10} = {V2_10 - V1_10}$ mL", "legV", "north")
    return tikz(s)


FIGURES["en10_billes"] = billes()
FIGURES["ex10_cor"] = billes(True)
FIGURES["ex10_cor2"] = tikz(tableau_fig([["billes", "volume", "masse"], ["$10$", "$60$ mL", "$150$ g"], ["$1$", "$6$ mL", "$15$ g"],
                                         ["$25$", "$150$ mL", "$375$ g"]], [1.6, 2.0, 2.0]))
