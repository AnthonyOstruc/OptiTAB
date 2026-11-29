# -*- coding: utf-8 -*-
"""Figures de la notion « Sources de lumière et propagation » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : rayons tracés à la règle, flèche dans le sens de propagation (de la source vers l’objet, puis vers l’œil ; jamais de l’œil vers l’objet) ; visibilité derrière un obstacle calculée par intersection de segments ; sténopé : rayons passant par le trou, image renversée calculée ; ni vitesse de la lumière ni année-lumière (4e) ; énoncés sans réponse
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


# ###################################################################### PROPRE AU CHAPITRE (sources de lumière et propagation, 5e)
PREAMBULE_EXTRA += r"""
\usetikzlibrary{decorations.markings}
\tikzset{rayon/.style={otOrange!90!black,line width=1.0pt,postaction={decorate},
  decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.4mm,width=2mm]}}}},
  rayonR/.style={red!80!black,line width=1.0pt,postaction={decorate},
  decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.4mm,width=2mm]}}}},
  diffus/.style={otOrange!70!black,line width=0.6pt,-{Stealth[length=1.6mm]}}}
"""
RAYON = "\\draw[rayon]"


def rayon(p1, p2, st="rayon"):
    return f"\\draw[{st}] ({p1[0]:.3f},{p1[1]:.3f}) -- ({p2[0]:.3f},{p2[1]:.3f});\n"


def lampe_(x, y, allumee=True, r=0.3):
    s = ""
    if allumee:
        for k in range(8):
            if k == 6:
                continue
            a = math.radians(45 * k)
            s += f"\\draw[otOrange!85!black,line width=0.7pt] ({x + (r + 0.07) * math.cos(a):.3f},{y + (r + 0.07) * math.sin(a):.3f}) -- ({x + (r + 0.2) * math.cos(a):.3f},{y + (r + 0.2) * math.sin(a):.3f});\n"
    s += f"\\filldraw[fill={'yellow!60' if allumee else 'white'},draw=otInk!75,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"
    return s + f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - 0.13:.3f},{y - r - 0.24:.3f}) rectangle ({x + 0.13:.3f},{y - r + 0.03:.3f});\n"


def livre(x, y):
    return (f"\\filldraw[fill=red!35,draw=otInk!75,line width=0.7pt] ({x - 0.45:.2f},{y:.2f}) rectangle ({x + 0.45:.2f},{y + 0.55:.2f});\n"
            f"\\draw[otInk!60,line width=0.6pt] ({x - 0.33:.2f},{y:.2f}) -- ({x - 0.33:.2f},{y + 0.55:.2f});\n")


def astre(x, y, r, fill, draw):
    return f"\\filldraw[fill={fill},draw={draw},line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def lune(x, y, r=0.32):
    return astre(x, y, r, "otInk!22", "otInk!60")


def terre(x, y, r=0.5):
    return astre(x, y, r, "blue!30", "blue!60!black") + f"\\fill[green!45!black!45] ({x - 0.12 * r / 0.5:.3f},{y + 0.1 * r / 0.5:.3f}) ellipse ({0.16 * r / 0.5:.3f} and {0.11 * r / 0.5:.3f});\n"


def bougie(x, y, allumee=True):
    s = f"\\filldraw[fill=otInk!6,draw=otInk!75,line width=0.6pt] ({x - 0.13:.2f},{y:.2f}) rectangle ({x + 0.13:.2f},{y + 0.6:.2f});\n"
    if allumee:
        s += (f"\\filldraw[fill=orange!75,draw=otOrange!80!black,line width=0.5pt] ({x:.2f},{y + 0.66:.2f}) .. controls ({x + 0.17:.2f},{y + 0.8:.2f}) and ({x + 0.06:.2f},{y + 1.0:.2f}) .. "
              f"({x:.2f},{y + 1.08:.2f}) .. controls ({x - 0.06:.2f},{y + 1.0:.2f}) and ({x - 0.17:.2f},{y + 0.8:.2f}) .. ({x:.2f},{y + 0.66:.2f});\n")
    return s


def telephone(x, y):
    return (f"\\filldraw[fill=otInk!70,draw=otInk!85,line width=0.6pt,rounded corners=2pt] ({x - 0.3:.2f},{y:.2f}) rectangle ({x + 0.3:.2f},{y + 1.0:.2f});\n"
            f"\\fill[cyan!25] ({x - 0.23:.2f},{y + 0.1:.2f}) rectangle ({x + 0.23:.2f},{y + 0.88:.2f});\n")


def pomme(x, y):
    return (f"\\filldraw[fill=red!55,draw=red!60!black,line width=0.7pt] ({x:.2f},{y:.2f}) circle (0.33);\n"
            f"\\draw[brown!60!black,line width=1pt] ({x:.2f},{y + 0.3:.2f}) -- ({x + 0.05:.2f},{y + 0.5:.2f});\n"
            f"\\filldraw[fill=green!50!black!60,draw=green!40!black,line width=0.4pt] ({x + 0.06:.2f},{y + 0.42:.2f}) ellipse (0.13 and 0.06);\n")


def table_(x0, x1, y):
    return f"\\draw[otInk!70,line width=0.9pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


def coupe(p1, p2, q1, q2):
    """Le segment p1p2 coupe-t-il le segment q1q2 ?"""
    def cr(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d1, d2, d3, d4 = cr(q1, q2, p1), cr(q1, q2, p2), cr(p1, p2, q1), cr(p1, p2, q2)
    return d1 * d2 < 0 and d3 * d4 < 0


def point_sur(p1, p2, x):
    """Point de la droite p1p2 d'abscisse x."""
    return (x, p1[1] + (p2[1] - p1[1]) * (x - p1[0]) / (p2[0] - p1[0]))


# ###################################################################### COURS
SOURCES = [("Soleil", "s"), ("lampe\\\\allumée", "s"), ("bougie\\\\allumée", "s"), ("écran\\\\allumé", "s")]
DIFFUS = [("Lune", "d"), ("livre", "d"), ("pomme", "d"), ("lampe\\\\éteinte", "d")]


def dessin_objet(nom, x, y):
    n = nom.replace("\\\\", " ")
    if n == "Soleil":
        return soleil(x, y + 0.55, 0.3)
    if n == "Lune":
        return lune(x, y + 0.55, 0.36)
    if n == "lampe allumée":
        return lampe_(x, y + 0.75, True, 0.26)
    if n == "lampe éteinte":
        return lampe_(x, y + 0.75, False, 0.26)
    if n == "bougie allumée":
        return bougie(x, y + 0.0)
    if n == "écran allumé":
        return telephone(x, y + 0.05)
    if n == "livre":
        return livre(x, y + 0.25)
    if n == "pomme":
        return pomme(x, y + 0.45)
    raise ValueError(n)


def sources_cours():
    s = lab(3.0, 1.75, "sources primaires", "legO", "south")
    for k, (n, _) in enumerate(SOURCES):
        x = 1.95 * k + 0.1
        s += dessin_objet(n, x, 0.0) + lab(x, -0.12, n, "leg", "north")
    s += lab(3.0, -1.6, "objets diffusants", "legN", "south")
    for k, (n, _) in enumerate(DIFFUS):
        x = 1.95 * k + 0.1
        s += dessin_objet(n, x, -3.2) + lab(x, -3.32, n, "leg", "north")
    return tikz(s)


FIGURES["c_sources"] = sources_cours()


def voir(rayons=True, legende=True, noms=True, allumee=True):
    s = lampe_(0.0, 2.0, allumee) + livre(2.6, 0.0) + table_(1.7, 3.5, 0.0) + oeil(5.3, 1.4)
    if noms:
        s += lab(0.0, 2.55, "lampe", "leg", "south") + lab(2.6, -0.12, "livre", "leg", "north") + lab(5.3, 1.05, "œil", "leg", "north")
    if rayons:
        s += rayon((0.22, 1.78), (2.42, 0.6)) + rayon((2.8, 0.6), (4.95, 1.34))
    if legende:
        s += lab(2.6, -0.75, "la lumière va de la source à l’objet,\\\\puis de l’objet jusqu’à l’œil", "legV", "north")
    return tikz(s)


FIGURES["c_voir"] = voir()


def noir(legende=True):
    s = "\\filldraw[fill=otInk!80,draw=otInk!90,line width=0.8pt] (0,0) rectangle (5.0,2.4);\n"
    s += livre(1.3, 0.35) + table_(0.6, 2.0, 0.35) + oeil(3.9, 1.3) + lampe_(2.5, 1.9, False, 0.2)
    if legende:
        s += lab(2.5, -0.15, "pièce sans aucune lumière : le livre\\\\ne renvoie rien vers l’œil, on ne le voit pas", "legR", "north")
    return tikz(s)


FIGURES["c_noir"] = noir()


def cartons(x0, decale=False, rayon_=True, oeil_=True):
    s = lampe_(x0, 1.0)
    for k, x in enumerate((x0 + 1.5, x0 + 2.9, x0 + 4.3)):
        h = 1.0 + (0.5 if (decale and k == 1) else 0.0)
        s += f"\\fill[otInk!45] ({x - 0.06:.2f},-0.2) rectangle ({x + 0.06:.2f},{h - 0.12:.2f});\n"
        s += f"\\fill[otInk!45] ({x - 0.06:.2f},{h + 0.12:.2f}) rectangle ({x + 0.06:.2f},2.2);\n"
    if oeil_:
        s += oeil(x0 + 5.7, 1.0)
    if rayon_:
        s += rayon((x0 + 0.33, 1.0), (x0 + 2.84 if decale else x0 + 5.36, 1.0))
    return s


def deux_cartons(rayons=True, legendes=("A : trous alignés", "B : trou du milieu décalé"), st=("leg", "leg")):
    return tikz(cartons(0.0, False, rayons, True), lab(2.9, -0.4, legendes[0], st[0], "north"), "\\begin{scope}[shift={(0,-3.4)}]\n",
                cartons(0.0, True, rayons, True), lab(2.9, -0.4, legendes[1], st[1], "north"), "\\end{scope}\n")


FIGURES["c_cartons"] = deux_cartons(True, ("A : trous alignés, l’œil voit la lampe", "B : trou décalé, le carton arrête la lumière"), ("legV", "legR"))


def laser(x, y):
    return (f"\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.6pt,rounded corners=1.5pt] ({x - 0.9:.2f},{y - 0.12:.2f}) rectangle ({x:.2f},{y + 0.12:.2f});\n"
            f"\\fill[red!70] ({x - 0.55:.2f},{y + 0.12:.2f}) rectangle ({x - 0.4:.2f},{y + 0.16:.2f});\n")


def fumee_(x0, x1, y0, y1, graine=4, n=70):
    return points(x0, y0, x1, y1, n, graine, "otInk!35", 0.025)


def laser_cours(fumee=True, faisceau=True):
    s = laser(0.9, 1.0) + f"\\fill[otInk!15] (6.2,-0.2) rectangle (6.4,2.2);\n"
    if fumee:
        s += f"\\draw[otInk!25,line width=0.5pt,dashed,rounded corners=8pt] (2.2,0.1) rectangle (4.9,1.9);\n" + fumee_(2.3, 4.8, 0.2, 1.8)
    if faisceau:
        s += f"\\draw[red!75,line width=1.4pt] (2.2,1.0) -- (4.9,1.0);\n"
    s += f"\\fill[red!80] (6.2,1.0) circle (0.07);\n"
    return s


FIGURES["c_laser"] = tikz(laser_cours(), lab(3.55, 2.0, "fumée", "legG", "south"), lab(6.3, 2.25, "mur", "leg", "south"),
                          lab(3.2, -0.3, "dans la fumée, le faisceau laser apparaît :\\\\il est parfaitement rectiligne", "legN", "north"))


def vide_cours():
    s = "\\fill[otNavy!8] (-0.5,-0.3) rectangle (6.6,2.2);\n" + soleil(0.3, 1.0, 0.45) + terre(5.7, 1.0, 0.4)
    for dy in (-0.4, 0.0, 0.4):
        s += rayon((0.85, 1.0 + dy * 0.6), (5.25, 1.0 + dy))
    s += lab(3.0, 2.25, "espace : le vide, sans air", "legN", "south") + lab(0.3, -0.35, "Soleil", "leg", "north") + lab(5.7, -0.35, "Terre", "leg", "north")
    s += lab(3.0, -0.85, "(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["c_vide"] = vide_cours()


def modele_cours():
    s = rayon((0, 3.6), (3.0, 3.6)) + lab(3.3, 3.6, "un rayon :\\\\une droite fléchée", "leg", "west")
    s += lampe_(0.3, 1.9, True, 0.25)
    for dy in (-0.55, 0.0, 0.55):
        s += rayon((0.6, 1.9 + dy * 0.3), (3.0, 1.9 + dy * 1.6))
    s += lab(3.3, 1.9, "faisceau divergent :\\\\les rayons s’écartent", "leg", "west")
    for dy in (-0.35, 0.0, 0.35):
        s += rayon((0.0, 0.0 + dy), (3.0, 0.0 + dy))
    s += lab(3.3, 0.0, "faisceau parallèle :\\\\les rayons ne s’écartent pas", "leg", "west")
    return tikz(s)


FIGURES["c_modele"] = modele_cours()
MILIEUX = [("transparent", "on voit\\\\nettement\\\\à travers"), ("translucide", "la lumière\\\\passe, on\\\\voit flou"), ("opaque", "la lumière\\\\ne passe\\\\pas")]


def panneau_milieu(x0, type_, rayons=True, nom=True):
    s = lampe_(x0 + 0.25, 1.1, True, 0.22)
    col = {"transparent": "cyan!12", "translucide": "otInk!12", "opaque": "brown!55!black!70"}[type_]
    s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.7pt] ({x0 + 1.15:.2f},0.25) rectangle ({x0 + 1.35:.2f},1.95);\n"
    if rayons:
        for dy in (-0.35, 0.35):
            y1 = 1.1 + dy * 0.9
            s += rayon((x0 + 0.5, 1.1 + dy * 0.25), (x0 + 1.15, y1))
            if type_ == "transparent":
                s += rayon((x0 + 1.35, y1 + dy * 0.2), (x0 + 2.25, y1 + dy * 1.1))     # même direction qu'avant la vitre
            elif type_ == "translucide":
                for a in (-35, 0, 35):
                    r = math.radians(a)
                    s += f"\\draw[diffus] ({x0 + 1.4:.2f},{y1:.2f}) -- ({x0 + 1.4 + 0.55 * math.cos(r):.2f},{y1 + 0.55 * math.sin(r):.2f});\n"
    if nom:
        s += lab(x0 + 1.25, -0.05, type_, "legN", "north")
    return s


def milieux_cours(legendes=True):
    s = ""
    for k, (t_, txt) in enumerate(MILIEUX):
        x0 = 2.65 * k
        s += panneau_milieu(x0, t_)
        if legendes:
            s += lab(x0 + 1.25, -0.55, txt, "leg", "north")
    return tikz(s)


FIGURES["c_milieux"] = milieux_cours()
EXEMPLES = [["transparent", "translucide", "opaque"], ["air, eau", "verre dépoli", "bois, carton"], ["verre, vitre", "papier calque", "métal"],
            ["plastique\\\\transparent", "rideau fin", "corps humain"]]
FIGURES["c_exemples"] = tikz(tableau_fig(EXEMPLES, [2.5, 2.5, 2.5]))


# ###################################################################### EXERCICES
OBJ1 = [("Soleil", True), ("Lune", False), ("bougie\\\\allumée", True), ("livre", False), ("écran\\\\allumé", True), ("pomme", False)]


def objets1():
    s = ""
    for k, (nom, _) in enumerate(OBJ1):
        x, y = 2.6 * (k % 3), -2.6 * (k // 3)
        s += dessin_objet(nom, x, y) + lab(x, y - 0.15, f"{k + 1}. {nom}", "leg", "north")
    return tikz(s)


FIGURES["en1_objets"] = objets1()
FIGURES["ex1_cor"] = tikz(tableau_fig([["sources primaires", "objets diffusants"], ["1. Soleil", "2. Lune"], ["3. bougie allumée", "4. livre"],
                                       ["5. écran allumé", "6. pomme"]], [3.4, 3.4]))
FIGURES["ex1_cor2"] = voir(legende=True)


def lune_vue(rayons=True):
    s = soleil(0.0, 1.5, 0.45) + lune(3.5, 1.5) + oeil(6.3, 0.6)
    s += lab(0.0, 0.75, "Soleil", "leg", "north") + lab(3.5, 1.05, "Lune", "leg", "north") + lab(6.3, 0.25, "observateur\\\\sur Terre", "leg", "north")
    if rayons:
        s += rayon((0.78, 1.5), (3.16, 1.5)) + rayon((3.8, 1.35), (5.95, 0.72))
    s += lab(3.2, -0.6, "(tailles et distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["en2_lune"] = lune_vue(False)
FIGURES["ex2_cor"] = lune_vue(True)
FIGURES["ex2_cor2"] = tikz(carte([("Soleil : source primaire", "legO"), ("$\\downarrow$ lumière", "leg"), ("Lune : objet diffusant", "legN"), ("$\\downarrow$ lumière diffusée", "leg"),
                                  ("œil de l’observateur", "leg")], titre="la chaîne pour voir la Lune", larg=5.6))
MAT3 = [("une vitre", "transparent"), ("du papier calque", "translucide"), ("une planche de bois", "opaque"), ("de l’eau", "transparent"),
        ("du verre dépoli", "translucide"), ("une feuille d’aluminium", "opaque")]


def montage3():
    s = lampe_(0.0, 1.1, True, 0.25) + f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,dash pattern=on 2pt off 1.5pt] (1.6,0.25) rectangle (1.85,1.95);\n" + oeil(3.6, 1.1)
    s += rep(1.85, 1.6, 2.4, 2.25, "objet testé", "west") + lab(0.0, 0.45, "lampe", "leg", "north") + lab(3.6, 0.7, "œil", "leg", "north")
    return tikz(s)


FIGURES["en3_montage"] = montage3()
FIGURES["ex3_cor"] = tikz(tableau_fig([["transparent", "translucide", "opaque"], ["une vitre", "du papier\\\\calque", "une planche\\\\de bois"],
                                        ["de l’eau", "du verre\\\\dépoli", "une feuille\\\\d’aluminium"]], [2.5, 2.5, 2.5]))
FIGURES["ex3_cor2"] = milieux_cours()
FIGURES["en4_cartons"] = deux_cartons(False)
FIGURES["ex4_cor"] = deux_cartons(True, ("A : la lumière arrive à l’œil", "B : la lumière est arrêtée"), ("legV", "legR"))


def modele_rayon():
    s = rayon((0, 1.6), (3.0, 1.6)) + lab(1.5, 1.85, "rayon lumineux :\\\\droite fléchée", "leg", "south")
    s += lampe_(4.2, 1.0, True, 0.25)
    for dy in (-0.55, 0.0, 0.55):
        s += rayon((4.5, 1.0 + dy * 0.3), (6.7, 1.0 + dy * 2.0))
    s += lab(5.5, -0.4, "faisceau :\\\\ensemble de rayons", "leg", "north")
    return tikz(s)


FIGURES["ex4_cor2"] = modele_rayon()
L5 = (0.0, 1.5)
CARTON5 = ((2.5, 1.0), (2.5, 2.0))
YEUX5 = {"1": (5.2, 2.9), "2": (5.2, 1.5), "3": (5.2, 0.2)}


def voit5(n):
    return not coupe(L5, YEUX5[n], *CARTON5)


def obstacle5(cor=False, ombre=False):
    s = lampe_(L5[0], L5[1], True, 0.25)
    s += f"\\fill[brown!55!black!70] ({CARTON5[0][0] - 0.07:.2f},{CARTON5[0][1]:.2f}) rectangle ({CARTON5[0][0] + 0.07:.2f},{CARTON5[1][1]:.2f});\n"
    s += rep(2.43, 1.9, 1.6, 2.6, "carton", "east")
    if ombre:
        a1 = point_sur(L5, CARTON5[1], 5.6)
        a2 = point_sur(L5, CARTON5[0], 5.6)
        s += f"\\fill[otInk!12] ({CARTON5[1][0] + 0.07:.2f},{CARTON5[1][1]:.2f}) -- (5.6,{a1[1]:.2f}) -- (5.6,{a2[1]:.2f}) -- ({CARTON5[0][0] + 0.07:.2f},{CARTON5[0][1]:.2f}) -- cycle;\n"
    for n, (x, y) in YEUX5.items():
        s += oeil(x, y) + lab(x + 0.38, y, f"œil {n}", "leg", "west")
    if cor:
        for n, (x, y) in YEUX5.items():
            d = math.hypot(x - L5[0], y - L5[1])
            ux, uy = (x - L5[0]) / d, (y - L5[1]) / d
            dep = (L5[0] + 0.3 * ux, L5[1] + 0.3 * uy)
            fin = (x - 0.32 * ux, y - 0.32 * uy) if voit5(n) else point_sur(L5, (x, y), CARTON5[0][0] - 0.08)
            s += rayon(dep, fin)
    return s


FIGURES["en5_obstacle"] = tikz(obstacle5())
FIGURES["ex5_cor"] = tikz(obstacle5(True), lab(2.6, -0.3, "œil 1 et œil 3 : la lumière arrive ;\\\\œil 2 : le carton arrête la lumière", "legN", "north"))
FIGURES["ex5_cor2"] = tikz(obstacle5(False, True), lab(2.6, -0.3, "derrière le carton, une zone ne reçoit\\\\aucune lumière de la lampe : c’est l’ombre", "legN", "north"))


def tuile_laser(x0, y0):
    return laser(x0 + 0.95, y0 + 1.0) + f"\\draw[red!75,line width=1.1pt] ({x0 + 0.95:.2f},{y0 + 1.0:.2f}) -- ({x0 + 2.45:.2f},{y0 + 1.0:.2f});\n"


def tuile_torche(x0, y0):
    s = f"\\fill[yellow!40,opacity=0.85] ({x0 + 0.95:.2f},{y0 + 0.88:.2f}) -- ({x0 + 2.45:.2f},{y0 + 0.2:.2f}) -- ({x0 + 2.45:.2f},{y0 + 1.8:.2f}) -- ({x0 + 0.95:.2f},{y0 + 1.12:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=otNavy!50,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({x0 + 0.2:.2f},{y0 + 0.85:.2f}) rectangle ({x0 + 0.8:.2f},{y0 + 1.15:.2f});\n"
    return s + f"\\filldraw[fill=otNavy!50,draw=otInk!75,line width=0.7pt] ({x0 + 0.8:.2f},{y0 + 0.85:.2f}) -- ({x0 + 0.95:.2f},{y0 + 0.78:.2f}) -- ({x0 + 0.95:.2f},{y0 + 1.22:.2f}) -- ({x0 + 0.8:.2f},{y0 + 1.15:.2f}) -- cycle;\n"


def tuile_soleil(x0, y0):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!45,line width=0.6pt] ({x0 + 0.5:.2f},{y0 + 1.65:.2f}) ellipse (0.45 and 0.22);\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!45,line width=0.6pt] ({x0 + 1.6:.2f},{y0 + 1.7:.2f}) ellipse (0.55 and 0.24);\n"
    for k in range(4):
        x = x0 + 0.85 + 0.3 * k
        s += f"\\fill[yellow!45,opacity=0.9] ({x:.2f},{y0 + 1.55:.2f}) -- ({x + 0.12:.2f},{y0 + 1.55:.2f}) -- ({x - 0.38:.2f},{y0 + 0.2:.2f}) -- ({x - 0.5:.2f},{y0 + 0.2:.2f}) -- cycle;\n"
    return s


TUILES6 = [(tuile_laser, "A : pointeur\\\\laser"), (tuile_torche, "B : lampe\\\\torche"), (tuile_soleil, "C : Soleil entre\\\\les nuages")]


def faisceaux6():
    s = ""
    for k, (f, txt) in enumerate(TUILES6):
        x0, y0 = 2.75 * k, 0.0
        s += f(x0, y0) + f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.0:.2f});\n" + lab(x0 + 1.3, y0 - 0.08, txt, "leg", "north")
    return tikz(s)


FIGURES["en6_faisceaux"] = faisceaux6()


def modeles6():
    s = rayon((0.2, 1.0), (2.4, 1.0), "rayonR")
    for dy in (-0.5, 0.0, 0.5):
        s += rayon((3.0, 1.0), (5.2, 1.0 + dy * 1.4))
    s += "\\fill[otNavy!70] (3.0,1.0) circle (0.06);\n"
    for dx in (-0.35, 0.0, 0.35):
        s += rayon((6.1 + dx, 1.9), (5.7 + dx, 0.1))
    s += lab(1.3, -0.1, "A : un seul\\\\rayon", "leg", "north") + lab(4.1, -0.1, "B : faisceau\\\\divergent", "leg", "north") + lab(6.25, -0.1, "C : faisceau\\\\parallèle", "leg", "north")
    return tikz(s)


FIGURES["ex6_cor"] = modeles6()
FIGURES["ex6_cor2"] = tikz(tableau_fig([["situation", "modèle"], ["A : laser", "un rayon (faisceau très fin)"], ["B : lampe torche", "faisceau divergent"],
                                         ["C : Soleil", "faisceau parallèle"]], [2.9, 4.4]))


def lampe_suspendue(x, yp, allumee=True, r=0.24):
    """Lampe accrochée au plafond (y = yp) : culot en haut, fil jusqu'au plafond ; centre de l'ampoule en yp − 0,8."""
    yc = yp - 0.8
    return (f"\\draw[otInk!60,line width=0.7pt] ({x:.2f},{yp:.2f}) -- ({x:.2f},{yc + r + 0.24:.2f});\n"
            f"\\begin{{scope}}[shift={{({x:.2f},{yc:.2f})}},yscale=-1]\n" + lampe_(0, 0, allumee, r) + "\\end{scope}\n")


def chambre7(lampe_on=False, rayons=False):
    s = "\\draw[otInk!75,line width=0.9pt] (0,0) rectangle (6.0,3.0);\n"
    s += lampe_suspendue(1.0, 3.0, lampe_on)
    s += table_(2.2, 3.8, 0.75) + "\\draw[otInk!70,line width=0.9pt] (2.4,0.75) -- (2.4,0.0) (3.6,0.75) -- (3.6,0.0);\n" + livre(3.0, 0.75)
    s += personnage(5.2, 0.0, 2.2, "otNavy!60", -1)
    if rayons:
        s += rayon((1.2, 2.15), (2.85, 1.32)) + rayon((3.3, 1.3), (5.05, 1.95))
    return s


FIGURES["en7_chambre"] = tikz(chambre7(), lab(3.0, -0.12, "la lampe est éteinte, les volets sont fermés", "leg", "north"))
FIGURES["ex7_cor"] = tikz(chambre7(True, True), lab(3.0, -0.12, "lampe allumée : lampe $\\to$ livre $\\to$ œil de Tom", "legV", "north"))
FIGURES["ex7_cor2"] = tikz(carte([("pour voir un objet, il faut :", "legN"), ("une source de lumière qui l’éclaire", "leg"), ("et que la lumière qu’il diffuse", "leg"),
                                  ("entre dans l’œil", "leg")], larg=5.8))


def laser8(fumee, cor=False):
    s = laser_cours(fumee, fumee)
    if cor and fumee:
        s += oeil(3.5, -0.9)
        for x in (2.9, 3.5, 4.1):
            s += f"\\draw[diffus] ({x:.2f},0.95) -- ({3.5 + (x - 3.5) * 0.2:.2f},-0.6);\n"
    if cor:
        s += rayon((6.15, 1.0), (5.0, 2.35))
        s += oeil(4.75, 2.45)
    return s


FIGURES["en8_laser"] = tikz(laser8(False), lab(3.5, -0.3, "1 : air propre", "leg", "north"), "\\begin{scope}[shift={(0,-3.6)}]\n", laser8(True),
                            lab(3.55, 2.0, "fumée", "legG", "south"), lab(3.5, -0.3, "2 : air enfumé", "leg", "north"), "\\end{scope}\n")
FIGURES["ex8_cor"] = tikz(laser8(True, True), lab(3.55, 2.0, "fumée", "legG", "south"),
                          lab(3.3, -1.45, "les grains de fumée diffusent une partie de la lumière\\\\vers l’œil ; le mur diffuse le point rouge", "legN", "north"))
FIGURES["ex8_cor2"] = tikz(carte([("ne jamais diriger un laser", "legR"), ("vers les yeux de quelqu’un :", "legR"), ("la lumière concentrée", "leg"),
                                  ("peut abîmer la rétine", "leg")], titre="attention danger", larg=5.4))
ASTRES9 = [("Soleil", True), ("Terre", False), ("Lune", False), ("Vénus", False)]


def espace9(rayons=False):
    s = "\\fill[otNavy!8] (-0.6,-0.4) rectangle (6.8,2.8);\n" + soleil(0.0, 1.2, 0.45) + terre(5.6, 1.2, 0.4) + lune(5.6, 2.25, 0.16)
    s += astre(2.6, 2.2, 0.2, "yellow!30!white", "otOrange!70!black")
    s += lab(0.0, 0.45, "Soleil", "leg", "north") + lab(5.6, 0.65, "Terre", "leg", "north") + lab(6.05, 2.25, "Lune", "leg", "west") + lab(2.6, 1.92, "Vénus", "leg", "north")
    if rayons:
        s += rayon((0.6, 1.4), (2.42, 2.12)) + rayon((2.8, 2.15), (5.25, 1.45))
    return s


FIGURES["en9_espace"] = tikz(espace9(), lab(3.1, -0.45, "(tailles et distances non respectées)", "legG", "north"))
FIGURES["ex9_cor"] = tikz(espace9(True), lab(3.1, -0.45, "Vénus diffuse vers la Terre la lumière du Soleil", "legV", "north"))
FIGURES["ex9_cor2"] = tikz(tableau_fig([["astre", "sa lumière"], ["Soleil", "source primaire"], ["Vénus", "objet diffusant"], ["Lune", "objet diffusant"],
                                         ["Terre", "objet diffusant"]], [2.4, 3.6]))
BOUGIE10 = ((0.0, 0.25), (0.0, 1.33))          # pied de la bougie, sommet de la flamme
TROU10 = (2.5, 0.8)
X_ECRAN10 = 4.3


def image10():
    """Points de l'écran atteints par les rayons issus du bas et du haut de la bougie, passant par le trou."""
    return {n: point_sur(p, TROU10, X_ECRAN10) for n, p in (("bas", BOUGIE10[0]), ("haut", BOUGIE10[1]))}


def stenope(cor=False):
    s = bougie(0.0, 0.25)
    s += f"\\draw[otInk!80,line width=1.1pt] (2.5,-0.3) -- (2.5,{TROU10[1] - 0.06:.2f}) (2.5,{TROU10[1] + 0.06:.2f}) -- (2.5,2.0) -- (4.3,2.0);\n"
    s += f"\\draw[otInk!80,line width=1.1pt] (2.5,-0.3) -- (4.3,-0.3);\n\\draw[otInk!50,line width=1.6pt,dash pattern=on 3pt off 1.5pt] (4.3,-0.3) -- (4.3,2.0);\n"
    s += rep(2.5, TROU10[1], 2.0, 2.45, "petit trou", "south") + rep(4.3, 1.7, 4.8, 2.45, "papier calque", "south")
    s += lab(0.0, -0.05, "bougie", "leg", "north") + oeil(5.4, 0.8, -1)
    if cor:
        im = image10()
        for p, q in ((BOUGIE10[1], im["haut"]), (BOUGIE10[0], im["bas"])):
            s += rayon(p, q)
        s += f"\\draw[otOrange!85!black,line width=2pt] ({X_ECRAN10 - 0.05:.2f},{im['haut'][1]:.3f}) -- ({X_ECRAN10 - 0.05:.2f},{im['bas'][1]:.3f});\n"
        s += lab(3.4, -0.35, "image renversée", "legV", "north")
    return s


FIGURES["en10_stenope"] = tikz(stenope())
FIGURES["ex10_cor"] = tikz(stenope(True))
FIGURES["ex10_cor2"] = tikz(carte([("les rayons se croisent dans le trou :", "leg"), ("le haut de la flamme donne", "legN"), ("le bas de l’image", "legN"),
                                   ("trou agrandi : image plus lumineuse,", "leg"), ("mais plus floue", "leg")], larg=6.8))
