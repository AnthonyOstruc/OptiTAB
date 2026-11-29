# -*- coding: utf-8 -*-
"""Figures de la notion « Décrire un mouvement » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chronophotographies : positions définies une fois (écarts égaux, croissants ou décroissants) et relues par verif_556.py ; v = d / t seulement pour calculer une vitesse ; conversions km/h et m/s guidées (1 km = 1 000 m, 1 h = 3 600 s) ; compteur à graduations régulières ; grande roue : trajectoire circulaire autour de l'axe.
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


# ###################################################################### PROPRE AU CHAPITRE (décrire un mouvement, 5e)
POINT_C = "otNavy"
TAU = 0.5                                   # durée entre deux images des chronophotographies du cours (s)
CHRONO = {"uniforme": [0, 1, 2, 3, 4, 5, 6], "accéléré": [0, 0.25, 0.75, 1.5, 2.5, 3.75, 5.25], "ralenti": [0, 1.5, 2.75, 3.75, 4.5, 5.0, 5.25]}


def train(x, y, L=3.6, H=1.25, voyageur=True, nom=None):
    s = f"\\filldraw[fill=otNavy!12,draw=otInk!75,line width=0.8pt,rounded corners=4pt] ({x:.2f},{y + 0.2:.2f}) rectangle ({x + L:.2f},{y + 0.2 + H:.2f});\n"
    for k in range(3):
        xx = x + 0.3 + k * (L - 0.6) / 3
        s += f"\\filldraw[fill=cyan!8,draw=otInk!60,line width=0.5pt] ({xx:.2f},{y + 0.75:.2f}) rectangle ({xx + 0.7:.2f},{y + 1.25:.2f});\n"
    for xx in (x + 0.55, x + L - 0.55):
        s += f"\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.5pt] ({xx:.2f},{y + 0.15:.2f}) circle (0.15);\n"
    if voyageur:
        s += personnage(x + L / 2, y + 0.3, 0.95, "red!55")
    return s


def quai(x0, x1, y):
    return f"\\fill[otInk!12] ({x0:.2f},{y - 0.25:.2f}) rectangle ({x1:.2f},{y:.2f});\n\\draw[otInk!70,line width=0.7pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


def referentiel(cor=False):
    s = quai(-0.4, 6.4, 0.0) + train(0.0, 0.0) + fleche(3.8, 0.85, 4.7, 0.85, "flN") + lab(4.25, 0.93, "le train\\\\avance", "legN", "south")
    s += personnage(5.6, 0.0, 1.2, "otOrange!75")
    s += lab(1.8, -0.35, "Léa, dans le train", "leg", "north") + lab(5.6, -0.35, "Tom, sur le quai", "leg", "north")
    return s


FIGURES["c_referentiel"] = tikz(referentiel(), lab(3.0, -0.95, "par rapport au train, Léa est immobile ;\\\\par rapport au quai, Léa est en mouvement", "legV", "north"))


def chemin(pts, col=POINT_C, r=0.05, trait=True):
    s = ""
    if trait:
        s += f"\\draw[{col}!45,line width=0.6pt,dashed] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";\n"
    return s + "".join(f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n" for x, y in pts)


def trajectoires():
    s = chemin([(0.0 + 0.4 * k, 0.4) for k in range(5)]) + lab(0.8, -0.1, "rectiligne :\\\\une droite", "leg", "north")
    s += f"\\draw[{POINT_C}!45,line width=0.6pt,dashed] (3.3,0.4) circle (0.6);\n" + "".join(f"\\fill[{POINT_C}] ({3.3 + 0.6 * math.cos(math.radians(a)):.3f},{0.4 + 0.6 * math.sin(math.radians(a)):.3f}) circle (0.05);\n" for a in range(0, 360, 45))
    s += lab(3.3, -0.35, "circulaire :\\\\un cercle", "leg", "north")
    pts = [(5.0 + 0.3 * k, 0.1 + 1.6 * (0.3 * k) - 0.75 * (0.3 * k) ** 2) for k in range(8)]
    s += chemin(pts) + lab(6.05, -0.35, "curviligne :\\\\une courbe", "leg", "north")
    return tikz(s)


FIGURES["c_trajectoires"] = trajectoires()


def chrono_ligne(pos, y=0.0, k=1.0, col=POINT_C, axe=True, num=False):
    s = ""
    if axe:
        s += f"\\draw[otInk!40,line width=0.5pt] (-0.2,{y:.2f}) -- ({pos[-1] * k + 0.3:.2f},{y:.2f});\n"
    for i, p in enumerate(pos):
        s += f"\\fill[{col}] ({p * k:.3f},{y:.3f}) circle (0.07);\n"
        if num:
            s += f"\\node[legP,anchor=south] at ({p * k:.3f},{y + 0.1:.3f}) {{{i}}};\n"
    return s


def chronos(noms=True, ordre=("uniforme", "accéléré", "ralenti"), lettres=None):
    s = ""
    for i, cle in enumerate(ordre):
        y = -1.25 * i
        s += chrono_ligne(CHRONO[cle], y)
        if lettres:
            s += lab(-0.35, y, lettres[i], "legN", "east")
        if noms:
            txt = {"uniforme": "écarts égaux : vitesse constante", "accéléré": "écarts de plus en plus grands :\\\\la vitesse augmente",
                   "ralenti": "écarts de plus en plus petits :\\\\la vitesse diminue"}[cle]
            s += lab(0.0, y - 0.15, txt, "leg", "north west")
    return tikz(s)


FIGURES["c_chrono"] = chronos()


def regle(pos, k=1.0, y=0.0, unite="m"):
    """Règle graduée sous une chronophotographie."""
    s = chrono_ligne(pos, y + 0.45, k, num=True)
    n = int(math.ceil(pos[-1]))
    s += f"\\draw[otInk!70,line width=0.6pt] (0,{y:.2f}) -- ({n * k:.2f},{y:.2f});\n"
    for m in range(n + 1):
        s += f"\\draw[otInk!70,line width=0.5pt] ({m * k:.2f},{y:.2f}) -- ({m * k:.2f},{y - 0.12:.2f});\n\\node[legP,anchor=north] at ({m * k:.2f},{y - 0.14:.2f}) {{{m} {unite}}};\n"
    return s


FIGURES["c_regle"] = tikz(regle(CHRONO["uniforme"], 0.9), lab(2.7, -0.75, "une image toutes les $0{,}5$ s : on lit la position\\\\de l’objet sur la règle à chaque image", "legV", "north"))
FIGURES["c_formule"] = tikz(carte([("$v = \\dfrac{d}{t}$", "legN"), ("$v$ : vitesse moyenne", "leg"), ("$d$ : distance parcourue", "leg"), ("$t$ : durée du parcours", "leg"),
                                   ("km et h $\\to$ km/h ; m et s $\\to$ m/s", "legB")], titre="calculer une vitesse", larg=6.2, h_l=0.66))
CONV = [["", "distance", "durée"], ["$36$ km/h", "$36$ km $= 36~000$ m", "$1$ h $= 3~600$ s"], ["en m/s", "\\multicolumn{2}{c}{}", ""]]
FIGURES["c_conversion"] = tikz(tableau_fig([["$36$ km/h", "$36$ km en $1$ h"], ["en mètres", "$36$ km $= 36~000$ m"], ["en secondes", "$1$ h $= 3~600$ s"],
                                            ["en m/s", "$36~000 \\div 3~600 = 10$ m/s"]], [2.4, 4.4]),
                               lab(3.4, -2.85, "$36$ km/h $= 10$ m/s : pour passer des m/s aux km/h,\\\\on multiplie par $3{,}6$", "legV", "north"))


def angle_v(v, vmax=140):
    """Angle de l'aiguille (degrés) : 0 km/h à 200°, vmax à -20° (cadran de 220°)."""
    return 200 - 220 * v / vmax


def compteur(x, y, v, vmax=140, R=1.3):
    """Compteur de vitesse rond à aiguille : graduations tous les 10 km/h, nombres tous les 20 km/h."""
    s = f"\\filldraw[fill=otInk!5,draw=otInk!75,line width=0.9pt] ({x:.3f},{y:.3f}) circle ({R});\n"
    for k in range(0, vmax + 1, 10):
        a = math.radians(angle_v(k, vmax))
        r1 = R - (0.2 if k % 20 == 0 else 0.11)
        s += f"\\draw[otInk!75,line width={0.7 if k % 20 == 0 else 0.45}pt] ({x + (R - 0.04) * math.cos(a):.3f},{y + (R - 0.04) * math.sin(a):.3f}) -- ({x + r1 * math.cos(a):.3f},{y + r1 * math.sin(a):.3f});\n"
        if k % 20 == 0:
            s += f"\\node[font=\\otRegular\\fontsize{{7}}{{8}}\\selectfont,text=otInk] at ({x + (R - 0.42) * math.cos(a):.3f},{y + (R - 0.42) * math.sin(a):.3f}) {{{k}}};\n"
    a = math.radians(angle_v(v, vmax))
    s += f"\\draw[red!70!black,line width=1.4pt,line cap=round] ({x:.3f},{y:.3f}) -- ({x + 0.55 * R * math.cos(a):.3f},{y + 0.55 * R * math.sin(a):.3f});\n"
    s += f"\\fill[otInk!80] ({x:.3f},{y:.3f}) circle (0.08);\n"
    s += f"\\node[font=\\otRegular\\fontsize{{7}}{{8}}\\selectfont,text=otInk] at ({x:.3f},{y - 0.5 * R:.3f}) {{km/h}};\n"
    return s


FIGURES["c_compteur"] = tikz(compteur(0.0, 0.0, 50), lab(0.0, -1.45, "le compteur indique la vitesse\\\\à chaque instant : ici $50$ km/h", "leg", "north"))
VIT = [("marcheur", 5), ("cycliste", 15), ("voiture (ville)", 50), ("voiture (autoroute)", 130), ("TGV", 300), ("avion de ligne", 900)]


def barres_v(donnees, k=0.0045, legende="quelques vitesses (en km/h)"):
    s = ""
    for i, (n, v) in enumerate(donnees):
        y = -0.62 * i
        s += lab(-0.12, y, n, "leg", "east")
        s += f"\\filldraw[fill=otNavy!30,draw=otNavy,line width=0.5pt] (0,{y - 0.17:.2f}) rectangle ({max(v * k, 0.03):.3f},{y + 0.17:.2f});\n"
        s += lab(max(v * k, 0.03) + 0.1, y, f"${nb(v)}$ km/h", "leg", "west")
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0.3) -- (0,{-0.62 * (len(donnees) - 1) - 0.3:.2f});\n"
    s += lab(2.2, -0.62 * (len(donnees) - 1) - 0.45, legende, "legN", "north")
    return tikz(s)


FIGURES["c_vitesses"] = barres_v(VIT)


# ###################################################################### EXERCICES
FIGURES["en1_train"] = tikz(referentiel())
FIGURES["ex1_cor"] = tikz(tableau_fig([["", "par rapport\\\\au train", "par rapport\\\\au quai"], ["Léa", "immobile", "en mouvement"], ["Tom", "en mouvement", "immobile"]], [1.4, 2.8, 2.8]))
FIGURES["ex1_cor2"] = tikz(carte([("on ne peut pas dire si un objet bouge", "leg"), ("sans préciser « par rapport à quoi » :", "leg"), ("c’est l’objet de référence", "legN")],
                                 titre="la bonne question", larg=6.4))


def scenes2(cor=False):
    s = ""
    # 1. boule de bowling sur la piste
    s += "\\fill[brown!20] (-0.9,-0.05) rectangle (0.9,0.0);\n" + astre_b(-0.55, 0.15, 0.15, "blue!45!black!60")
    s += "".join(f"\\filldraw[fill=white,draw=otInk!60,line width=0.4pt] ({0.5 + 0.12 * j:.2f},0.0) rectangle ({0.56 + 0.12 * j:.2f},0.32);\n" for j in range(3))
    if cor:
        s += f"\\draw[{POINT_C},line width=0.9pt,-{{Stealth[length=2mm]}}] (-0.38,0.15) -- (0.45,0.15);\n"
    s += lab(0.0, -0.15, "1. boule de bowling", "leg", "north")
    # 2. nacelle de grande roue
    s += f"\\draw[otInk!70,line width=0.8pt] (3.0,0.6) circle (0.55);\n\\draw[otInk!70,line width=0.8pt] (2.6,-0.05) -- (3.0,0.6) -- (3.4,-0.05);\n"
    s += "".join(f"\\filldraw[fill=red!45,draw=otInk!70,line width=0.4pt] ({3.0 + 0.55 * math.cos(math.radians(a)) - 0.07:.3f},{0.6 + 0.55 * math.sin(math.radians(a)) - 0.12:.3f}) rectangle ({3.0 + 0.55 * math.cos(math.radians(a)) + 0.07:.3f},{0.6 + 0.55 * math.sin(math.radians(a)):.3f});\n" for a in range(0, 360, 60))
    if cor:
        s += f"\\draw[{POINT_C},line width=0.9pt,dashed] (3.0,0.6) circle (0.75);\n"
    s += lab(3.0, -0.15, "2. nacelle de\\\\grande roue", "leg", "north")
    # 3. ballon de basket lancé vers le panier
    s += personnage(5.0, 0.0, 0.9, "otOrange!75") + f"\\draw[otInk!70,line width=0.8pt] (6.6,0.0) -- (6.6,1.2);\n\\draw[red!60!black,line width=0.9pt] (6.25,1.0) -- (6.55,1.0);\n"
    s += astre_b(5.15, 0.95, 0.08, "orange!75")
    if cor:
        pts = [(5.15 + 0.12 * k, 0.95 + 0.9 * (0.12 * k) - 0.92 * (0.12 * k) ** 2) for k in range(10)]
        s += f"\\draw[{POINT_C},line width=0.9pt,dashed] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";\n"
    s += lab(5.8, -0.15, "3. ballon\\\\de basket", "leg", "north")
    return tikz(s)


def astre_b(x, y, r, col):
    return f"\\filldraw[fill={col},draw=otInk!65,line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r});\n"


FIGURES["en2_scenes"] = scenes2()
FIGURES["ex2_cor"] = scenes2(True)
FIGURES["ex2_cor2"] = tikz(tableau_fig([["mouvement", "trajectoire"], ["1. boule de bowling", "rectiligne"], ["2. nacelle", "circulaire"], ["3. ballon de basket", "curviligne"],
                                        ["4. Terre autour du Soleil", "presque circulaire"]], [4.4, 3.1]))
POS3 = [0, 1, 2, 3, 4, 5]
TAU3 = 0.5
FIGURES["en3_skate"] = tikz(regle(POS3, 1.1))
FIGURES["ex3_cor"] = tikz(regle(POS3, 1.1), *[lab((i + 0.5) * 1.1, 0.85, "$1$ m", "legV", "south") for i in range(5)])
FIGURES["ex3_cor2"] = tikz(tableau_fig([["image", "0", "1", "2", "3", "4", "5"], ["durée $t$ (s)"] + [f"${fr(TAU3 * i, 1)}$" for i in range(6)],
                                        ["position (m)"] + [f"${p}$" for p in POS3]], [2.3] + [0.75] * 6))
CHR4 = ("accéléré", "uniforme", "ralenti")
FIGURES["en4_chronos"] = chronos(False, CHR4, ("A", "B", "C"))
FIGURES["ex4_cor"] = chronos(True, CHR4, ("A", "B", "C"))
FIGURES["ex4_cor2"] = tikz(tableau_fig([["", "écarts entre les points", "mouvement"], ["A", "de plus en plus grands", "accéléré"], ["B", "égaux", "uniforme"],
                                        ["C", "de plus en plus petits", "ralenti"]], [1.0, 4.0, 2.1]))
EX5 = [("cycliste", 30, 2), ("marcheur", 6, 1.5), ("TGV", 450, 1.5)]


def trajets5():
    s = ""
    for i, (n, d, t) in enumerate(EX5):
        y = -0.95 * i
        s += f"\\filldraw[fill=otNavy!6,draw=otNavy,line width=0.7pt,rounded corners=3pt] (0,{y - 0.35:.2f}) rectangle (7.3,{y + 0.35:.2f});\n"
        s += lab(0.2, y, n, "legN", "west") + lab(2.05, y, f"distance : ${d}$ km", "leg", "west") + lab(5.1, y, f"durée : ${fr(t, 1).replace('{,}0', '')}$ h", "leg", "west")
    return tikz(s)


FIGURES["en5_trajets"] = trajets5()
FIGURES["ex5_cor"] = tikz(tableau_fig([["", "calcul", "vitesse moyenne"]] + [[n, f"$v = {d} \\div {fr(t, 1).replace('{,}0', '')}$", f"${fmt(d / t)}$ km/h"] for n, d, t in EX5],
                                      [1.9, 2.7, 3.0]))
FIGURES["ex5_cor2"] = barres_v([(n, d / t) for n, d, t in EX5], k=0.017, legende="vitesses moyennes (en km/h)")
FIGURES["en6_compteur"] = tikz(compteur(0.0, 0.0, 72), lab(0.0, -1.45, "compteur d’une voiture", "leg", "north"))
FIGURES["ex6_cor"] = tikz(tableau_fig([["$72$ km/h", "$72$ km en $1$ h"], ["en mètres", "$72$ km $= 72~000$ m"], ["en secondes", "$1$ h $= 3~600$ s"],
                                       ["en m/s", "$72~000 \\div 3~600 = 20$ m/s"]], [2.4, 4.4]))
FIGURES["ex6_cor2"] = tikz(tableau_fig([["vitesse", "en km/h", "en m/s"], ["voiture", "$72$", "$72 \\div 3{,}6 = 20$"], ["sprinteur", "$10 \\times 3{,}6 = 36$", "$10$"]], [2.0, 2.5, 2.7]),
                           lab(3.6, -2.15, "km/h $\\to$ m/s : diviser par $3{,}6$ ;\\\\m/s $\\to$ km/h : multiplier par $3{,}6$", "legV", "north"))
D7, T7_MIN = 12, 30


def bus7():
    s = "\\draw[otInk!70,line width=1.5pt] (0,0) -- (6.0,0);\n"
    for x, n in ((0.0, "départ\\\\8 h 00"), (1.6, ""), (3.1, ""), (4.4, ""), (6.0, "arrivée\\\\8 h 30")):
        s += f"\\filldraw[fill={'otNavy' if n else 'white'},draw=otNavy,line width=0.7pt] ({x:.2f},0) circle (0.1);\n"
        if n:
            s += lab(x, -0.18, n, "legN", "north")
    s += lab(3.0, 0.2, f"trajet de ${D7}$ km, avec trois arrêts", "leg", "south")
    return tikz(s)


FIGURES["en7_bus"] = bus7()
FIGURES["ex7_cor"] = tikz(tableau_fig([["étape", "calcul"], ["durée", f"$30$ min $= 0{{,}}5$ h"], ["vitesse moyenne", f"$v = {D7} \\div 0{{,}}5 = {fmt(D7 / 0.5)}$ km/h"]], [3.1, 4.2]))
FIGURES["ex7_cor2"] = tikz(compteur(0.0, 0.0, 40), lab(0.0, -1.45, "à un instant : $40$ km/h ;\\\\en moyenne : $24$ km/h", "leg", "north"))
POS8 = [0, 5, 14, 25, 36, 47, 58, 69, 80, 91, 100]


def sprint8(cor=False, k=0.068):
    s = f"\\draw[otInk!40,line width=0.5pt] (0,0) -- ({100 * k:.3f},0);\n"
    for i, p in enumerate(POS8):
        s += f"\\fill[{POINT_C}] ({p * k:.3f},0.0) circle (0.06);\n"
    for m in range(0, 101, 20):
        s += f"\\draw[otInk!70,line width=0.5pt] ({m * k:.3f},-0.1) -- ({m * k:.3f},-0.2);\n\\node[legP,anchor=north] at ({m * k:.3f},-0.22) {{{m} m}};\n"
    s += tableau_fig([["$t$ (s)"] + [str(i) for i in range(0, 11, 2)], ["position (m)"] + [str(POS8[i]) for i in range(0, 11, 2)]], [2.0] + [0.75] * 6, 0.0, -0.75)
    if cor:
        s += f"\\draw[otOrange!85!black,line width=1.0pt] (0,0.25) -- ({25 * k:.3f},0.25);\n" + lab(12 * k, 0.3, "accélère", "legO", "south")
        s += f"\\draw[otGreenDark,line width=1.0pt] ({25 * k:.3f},0.25) -- ({91 * k:.3f},0.25);\n" + lab(58 * k, 0.3, "$11$ m par seconde", "legV", "south")
    return tikz(s)


FIGURES["en8_sprint"] = sprint8()
FIGURES["ex8_cor"] = sprint8(True)
FIGURES["ex8_cor2"] = tikz(tableau_fig([["", "calcul", "résultat"], ["vitesse moyenne", "$100 \\div 10$", "$10$ m/s"], ["en km/h", "$10 \\times 3{,}6$", "$36$ km/h"],
                                        ["phase constante", "$11 \\div 1$", "$11$ m/s"], ["en km/h", "$11 \\times 3{,}6$", "$39{,}6$ km/h"]], [3.0, 2.3, 2.1]))
D9, T9 = 750, 3


def tgv9():
    s = f"\\draw[otInk!70,line width=0.7pt] (0,0.05) -- (6.4,0.05);\n"
    s += train(1.9, 0.05, 2.6, 1.0, voyageur=False) + fleche(4.65, 0.75, 5.4, 0.75, "flN")
    s += "\\filldraw[fill=otNavy,draw=otNavy] (0.2,0.05) circle (0.08);\n\\filldraw[fill=otNavy,draw=otNavy] (6.2,0.05) circle (0.08);\n"
    s += lab(0.2, -0.1, "Paris", "legN", "north") + lab(6.2, -0.1, "Marseille", "legN", "north")
    s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (0.2,1.75) -- (6.2,1.75);\n" + lab(3.2, 1.82, f"${D9}$ km en ${T9}$ h", "leg", "south")
    return tikz(s)


FIGURES["en9_tgv"] = tgv9()
FIGURES["ex9_cor"] = tikz(tableau_fig([["", "calcul", "résultat"], ["vitesse moyenne", f"${D9} \\div {T9}$", f"${fmt(D9 / T9)}$ km/h"],
                                       ["en m/s", f"${fmt(D9 / T9)} \\div 3{{,}}6$", "$\\approx 69$ m/s"]], [3.0, 2.5, 2.2]))
FIGURES["ex9_cor2"] = barres_v([("marcheur", 5), ("voiture (autoroute)", 130), ("TGV (moyenne)", 250), ("avion de ligne", 900)], legende="comparaison des vitesses (en km/h)")
PER10, T10 = 150, 300


def roue10(cor=False):
    R = 1.2
    s = f"\\draw[otInk!70,line width=1.0pt] (0,{R + 0.45:.2f}) circle ({R});\n\\draw[otInk!70,line width=1.0pt] (-0.9,0) -- (0,{R + 0.45:.2f}) -- (0.9,0);\n"
    s += "".join(f"\\draw[otInk!40,line width=0.4pt] (0,{R + 0.45:.2f}) -- ({R * math.cos(math.radians(a)):.3f},{R + 0.45 + R * math.sin(math.radians(a)):.3f});\n" for a in range(0, 360, 45))
    for a in range(0, 360, 45):
        cx, cy = R * math.cos(math.radians(a)), R + 0.45 + R * math.sin(math.radians(a))
        s += f"\\filldraw[fill={'red!60' if a == 0 else 'otNavy!30'},draw=otInk!70,line width=0.4pt] ({cx - 0.1:.3f},{cy - 0.2:.3f}) rectangle ({cx + 0.1:.3f},{cy:.3f});\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-1.6,0) -- (1.6,0);\n"
    if cor:
        s += f"\\draw[{POINT_C},line width=1.0pt,-{{Stealth[length=2.3mm]}}] ({R + 0.25:.3f},{R + 0.45:.3f}) arc[start angle=0,end angle=50,radius={R + 0.25:.3f}];\n"
        s += lab(1.6, R + 1.55, "trajectoire\\\\circulaire", "legN", "west")
    return s


FIGURES["en10_roue"] = tikz(roue10(), rep(1.3, 1.5, 1.75, 1.05, "nacelle\\\\de Zoé", "west", "legR"))
FIGURES["ex10_cor"] = tikz(roue10(True))
FIGURES["ex10_cor2"] = tikz(tableau_fig([["", "calcul", "résultat"], ["durée d’un tour", "$5$ min $= 5 \\times 60$", "$300$ s"], ["vitesse", f"$v = {PER10} \\div {T10}$", f"${fr(PER10 / T10, 1)}$ m/s"],
                                         ["en km/h", f"${fr(PER10 / T10, 1)} \\times 3{{,}}6$", f"${fr(PER10 / T10 * 3.6, 1)}$ km/h"]], [2.6, 2.4, 1.9]))
