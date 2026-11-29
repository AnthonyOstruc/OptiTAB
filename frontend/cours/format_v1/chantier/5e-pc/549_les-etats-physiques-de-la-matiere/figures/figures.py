# -*- coding: utf-8 -*-
"""Figures de la notion « Les états physiques de la matière » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : solide (forme et volume propres), liquide (volume propre, surface libre plane et horizontale au repos, tracée horizontale quelle que soit l'inclinaison du récipient), gaz (ni forme ni volume propres, compressible) ; modèle particulaire sans atomes ; vapeur d'eau invisible, buée et nuages = gouttelettes d'eau liquide.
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




# ###################################################################### PROPRE AU CHAPITRE (états physiques, 5e)
GAZ_C = "orange!35!brown!30"
PREAMBULE_EXTRA += r"""
\tikzset{num/.style={circle,draw=otNavy,line width=0.6pt,fill=white,inner sep=0.6pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy}}
"""


def recipient_incline(x, y, ang, w=0.9, h=1.5, lvl=0.75, fill=EAU_C, contenu=True):
    """Récipient (bécher) posé par le milieu de son fond en (x, y), incliné de ang degrés ; eau au niveau
    HORIZONTAL y + lvl (la surface libre reste horizontale quelle que soit l’inclinaison)."""
    s = ""
    if contenu:
        s += (f"\\begin{{scope}}\n\\clip[rotate around={{{ang}:({x:.2f},{y:.2f})}}] ({x - w / 2:.2f},{y:.2f}) rectangle ({x + w / 2:.2f},{y + h:.2f});\n"
              f"\\fill[{fill}] ({x - 2:.2f},{y - 2:.2f}) rectangle ({x + 2:.2f},{y + lvl:.2f});\n"
              f"\\draw[blue!55!black,line width=0.8pt] ({x - 2:.2f},{y + lvl:.2f}) -- ({x + 2:.2f},{y + lvl:.2f});\n\\end{{scope}}\n")
    s += (f"\\draw[verre,rotate around={{{ang}:({x:.2f},{y:.2f})}}] ({x - w / 2:.2f},{y + h:.2f}) -- ({x - w / 2:.2f},{y:.2f}) -- "
          f"({x + w / 2:.2f},{y:.2f}) -- ({x + w / 2:.2f},{y + h:.2f});\n")
    return s


def bocal(x, y, w=1.3, h=1.7, fill=None):
    s = ""
    if fill:
        s += f"\\fill[{fill}] ({x - w / 2 + 0.03:.2f},{y + 0.03:.2f}) rectangle ({x + w / 2 - 0.03:.2f},{y + h - 0.03:.2f});\n"
    s += f"\\draw[verre] ({x - w / 2:.2f},{y:.2f}) rectangle ({x + w / 2:.2f},{y + h:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - w / 2 - 0.08:.2f},{y + h:.2f}) rectangle ({x + w / 2 + 0.08:.2f},{y + h + 0.14:.2f});\n"
    return s


def bois(x, y, a=0.6):
    return cube3d(x, y, a, "brown!35", "brown!20", "brown!50")


def trois_etats():
    s = bois(-0.85, 0.0) + becher2(0.75, 0.0, 0.0, EAU_C, 1.0, 1.1) + bois(0.45, 0.04)
    s += lab(0.25, -0.15, "solide :\\\\forme et\\\\volume propres", "leg", "north")
    s += becher2(3.05, 0.0, 1.0, EAU_C, 0.6, 1.4) + becher2(4.2, 0.0, 0.43, EAU_C, 1.4, 0.8)
    s += lab(3.65, -0.15, "liquide :\\\\prend la forme\\\\du récipient", "leg", "north")
    s += bocal(6.6, 0.0, 1.2, 1.5, GAZ_C)
    s += lab(6.6, -0.15, "gaz coloré :\\\\il occupe\\\\tout l’espace", "leg", "north")
    return tikz(s)


FIGURES["c_trois_etats"] = trois_etats()


def surfaces(contenu=True, noms=False):
    s = recipient_incline(0.0, 0.0, 0, lvl=0.8, contenu=contenu) + recipient_incline(2.6, 0.0, 25, lvl=0.7, contenu=contenu)
    s += recipient_incline(5.3, 0.0, -35, lvl=0.55, contenu=contenu)
    s += f"\\draw[otInk!70,line width=0.9pt] (-0.9,0) -- (6.4,0);\n"
    if noms:
        for x, n in ((0.0, "A"), (2.6, "B"), (5.3, "C")):
            s += lab(x, -0.15, n, "legN", "north")
    return s


FIGURES["c_surface_libre"] = tikz(surfaces(), lab(2.7, -0.3, "au repos, la surface libre d’un liquide\\\\est plane et horizontale", "legV", "north"))


def seringue(x, y, v, vmax=50, k=0.06, fill="otInk!6", points=None, nom=None):
    """Seringue horizontale bouchée à gauche ; contenu de x à x + v·k ; piston à droite."""
    L = vmax * k
    s = f"\\fill[{fill}] ({x:.2f},{y - 0.22:.2f}) rectangle ({x + v * k:.3f},{y + 0.22:.2f});\n"
    if points:
        s += "".join(f"\\fill[otNavy!55] ({px:.3f},{py:.3f}) circle (0.045);\n" for px, py in points)
    s += f"\\draw[verre] ({x:.2f},{y + 0.25:.2f}) -- ({x + L + 0.1:.2f},{y + 0.25:.2f}) ({x:.2f},{y - 0.25:.2f}) -- ({x + L + 0.1:.2f},{y - 0.25:.2f}) ({x:.2f},{y - 0.25:.2f}) -- ({x:.2f},{y + 0.25:.2f});\n"
    s += f"\\filldraw[fill=otInk!65,draw=otInk!85] ({x - 0.25:.2f},{y - 0.08:.2f}) rectangle ({x:.2f},{y + 0.08:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!80] ({x + v * k:.3f},{y - 0.22:.2f}) rectangle ({x + v * k + 0.1:.3f},{y + 0.22:.2f});\n"
    s += f"\\draw[otInk!70,line width=2pt] ({x + v * k + 0.1:.3f},{y:.2f}) -- ({x + L + 0.6:.3f},{y:.2f});\n"
    s += f"\\draw[otInk!80,line width=1.4pt] ({x + L + 0.6:.3f},{y - 0.3:.2f}) -- ({x + L + 0.6:.3f},{y + 0.3:.2f});\n"
    for g in range(10, vmax + 1, 10):
        s += f"\\draw[otInk!65,line width=0.4pt] ({x + g * k:.3f},{y + 0.25:.2f}) -- ({x + g * k:.3f},{y + 0.37:.2f});\n"
    if nom:
        s += lab(x - 0.35, y, nom, "leg", "east")
    return s


def gaz_points(x, v, y, k=0.06, n=11, graine=3):
    rnd = random.Random(graine)
    pts = []
    while len(pts) < n:
        a, b = rnd.uniform(x + 0.07, x + v * k - 0.07), rnd.uniform(y - 0.16, y + 0.16)
        if all((a - p) ** 2 + (b - q) ** 2 > 0.1 ** 2 for p, q in pts):
            pts.append((a, b))
    return pts


def seringues_cours():
    s = seringue(0.0, 1.0, 40, points=gaz_points(0.0, 40, 1.0)) + seringue(0.0, 0.0, 20, points=gaz_points(0.0, 20, 0.0, n=11, graine=5))
    s += lab(3.9, 1.0, "air : $40$ mL", "leg", "west") + lab(3.9, 0.0, "air poussé : $20$ mL", "legV", "west")
    s += lab(2.2, -0.5, "un gaz se comprime :\\\\le même air occupe moins de place", "legG", "north")
    return tikz(s)


FIGURES["c_seringue"] = seringues_cours()


def tas_sucre(x, y, cor=False):
    s = becher2(x, y, 0.0, EAU_C, 1.1, 1.2)
    s += f"\\filldraw[fill=yellow!8,draw=otInk!55,line width=0.5pt] ({x - 0.52:.2f},{y + 0.03:.2f}) -- ({x - 0.52:.2f},{y + 0.3:.2f}) -- ({x:.2f},{y + 0.72:.2f}) -- ({x + 0.52:.2f},{y + 0.3:.2f}) -- ({x + 0.52:.2f},{y + 0.03:.2f}) -- cycle;\n"
    rnd = random.Random(4)
    for _ in range(26):
        a = rnd.uniform(-0.45, 0.45)
        b = rnd.uniform(0.07, 0.3 + 0.42 * (1 - abs(a) / 0.52) - 0.06)
        s += f"\\fill[otInk!35] ({x + a:.3f},{y + b:.3f}) rectangle ({x + a + 0.04:.3f},{y + b + 0.04:.3f});\n"
    return s


def loupe_grains(cx, cy, R_=0.75):
    s = f"\\filldraw[fill=white,draw=otInk!75,line width=1.2pt] ({cx:.2f},{cy:.2f}) circle ({R_});\n"
    rnd = random.Random(8)
    pos = []
    essais = 0
    while len(pos) < 7 and essais < 5000:
        essais += 1
        a, b = rnd.uniform(cx - R_, cx + R_), rnd.uniform(cy - R_, cy + R_)
        if math.hypot(a - cx, b - cy) < R_ - 0.2 and all(math.hypot(a - p, b - q) > 0.3 for p, q in pos):
            pos.append((a, b))
    assert len(pos) >= 5, "loupe : pas assez de grains"
    for a, b in pos:
        ang = rnd.uniform(0, 90)
        s += f"\\filldraw[fill=yellow!10,draw=otInk!65,line width=0.5pt,rotate around={{{ang:.0f}:({a:.3f},{b:.3f})}}] ({a - 0.1:.3f},{b - 0.1:.3f}) rectangle ({a + 0.1:.3f},{b + 0.1:.3f});\n"
    return s


def poudre_cours():
    s = tas_sucre(0.0, 0.0) + becher2(2.7, 0.0, 0.5, EAU_C, 1.1, 1.2)
    s += lab(0.0, -0.15, "sucre :\\\\surface en tas", "leg", "north") + lab(2.7, -0.15, "eau :\\\\surface plane", "leg", "north")
    s += loupe_grains(5.8, 0.7) + lab(5.8, -0.15, "à la loupe :\\\\des grains solides", "leg", "north")
    return tikz(s)


FIGURES["c_poudre"] = poudre_cours()


def modeles(ordre=("solide", "liquide", "gaz"), noms=True, numeros=None):
    s = ""
    graines = {"solide": 1, "liquide": 4, "gaz": 2}
    for k, et in enumerate(ordre):
        x0 = 2.4 * k
        code, _ = etat_boite(x0, et, graine=graines[et], agitation=(et == "gaz"))
        s += code
        if noms:
            s += lab(x0 + 0.95, -0.15, et, "legN", "north")
        if numeros:
            s += lab(x0 + 0.95, -0.15, numeros[k], "legN", "north")
    return s


FIGURES["c_modele"] = tikz(modeles(), lab(3.35, -0.75, "solide : particules serrées et rangées ;\\\\liquide : serrées et en désordre ;\\\\gaz : très éloignées et très agitées",
                                          "legG", "north"))


def montagne(x, y, numeros=False, noms=True):
    s = f"\\filldraw[fill=brown!25,draw=brown!60!black,line width=0.7pt,line join=round] ({x - 1.6:.2f},{y:.2f}) -- ({x:.2f},{y + 2.2:.2f}) -- ({x + 1.6:.2f},{y:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=white,draw=otInk!45,line width=0.6pt,line join=round] ({x - 0.55:.2f},{y + 1.44:.2f}) -- ({x:.2f},{y + 2.2:.2f}) -- ({x + 0.55:.2f},{y + 1.44:.2f}) -- ({x + 0.25:.2f},{y + 1.55:.2f}) -- ({x:.2f},{y + 1.4:.2f}) -- ({x - 0.25:.2f},{y + 1.55:.2f}) -- cycle;\n"
    s += f"\\fill[cyan!30] ({x + 1.6:.2f},{y:.2f}) rectangle ({x + 4.6:.2f},{y + 0.35:.2f});\n\\draw[blue!55!black,line width=0.8pt] ({x + 1.6:.2f},{y + 0.35:.2f}) -- ({x + 4.6:.2f},{y + 0.35:.2f});\n"
    for dx, dy, r in ((3.0, 2.45, 0.3), (3.35, 2.6, 0.38), (3.75, 2.45, 0.3)):
        s += f"\\fill[otInk!15] ({x + dx:.2f},{y + dy:.2f}) circle ({r});\n"
    s += f"\\draw[otInk!70,line width=0.9pt] ({x - 1.8:.2f},{y:.2f}) -- ({x + 4.8:.2f},{y:.2f});\n"
    pts = [(x, y + 2.35, "south"), (x + 3.1, y + 0.18, "center"), (x + 3.35, y + 3.05, "south"), (x + 1.9, y + 1.25, "center")]
    if numeros:
        for (px, py, an), n in zip(pts, ("1", "2", "3", "4")):
            s += f"\\node[num,anchor={an}] at ({px:.2f},{py:.2f}) {{{n}}};\n" if an != "center" else f"\\node[num] at ({px:.2f},{py:.2f}) {{{n}}};\n"
    return s


def nature_cours():
    s = montagne(0.0, 0.0)
    s += lab(-1.0, 2.3, "glacier :\\\\eau solide", "leg", "south east")
    s += lab(3.1, -0.12, "lac : eau liquide", "leg", "north")
    s += lab(4.15, 2.5, "nuage :\\\\gouttelettes\\\\d’eau liquide", "leg", "west")
    s += lab(1.6, -0.75, "la vapeur d’eau, un gaz, est partout dans l’air,\\\\mais elle est invisible", "legG", "north")
    return tikz(s)


FIGURES["c_eau_nature"] = nature_cours()


def bouilloire(x, y, noms=True, lettres=False):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt,rounded corners=6pt] ({x - 0.8:.2f},{y:.2f}) rectangle ({x + 0.8:.2f},{y + 1.3:.2f});\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt] ({x + 0.75:.2f},{y + 0.7:.2f}) -- ({x + 1.45:.2f},{y + 1.45:.2f}) -- ({x + 1.55:.2f},{y + 1.35:.2f}) -- ({x + 0.8:.2f},{y + 0.45:.2f}) -- cycle;\n"
    s += f"\\draw[otInk!75,line width=2.2pt,rounded corners=4pt] ({x - 0.8:.2f},{y + 1.0:.2f}) -- ({x - 1.15:.2f},{y + 1.0:.2f}) -- ({x - 1.15:.2f},{y + 0.3:.2f}) -- ({x - 0.8:.2f},{y + 0.3:.2f});\n"
    for i, (dx, dy, r) in enumerate(((2.05, 2.0, 0.18), (2.3, 2.2, 0.24), (2.6, 2.35, 0.28), (2.95, 2.45, 0.3))):
        s += f"\\filldraw[fill=white,draw=otInk!30,line width=0.5pt] ({x + dx:.2f},{y + dy:.2f}) circle ({r});\n"
    if noms:
        s += f"\\draw[otInk!50,line width=0.5pt] ({x + 1.68:.2f},{y + 1.62:.2f}) -- ({x + 1.0:.2f},{y + 2.35:.2f});\n"
        s += lab(x + 1.0, y + 2.4, "vapeur d’eau :\\\\gaz invisible", "legB", "south east")
        s += lab(x + 3.35, y + 2.45, "« fumée » blanche :\\\\gouttelettes d’eau\\\\liquide", "leg", "west")
    if lettres:
        s += f"\\node[num] at ({x + 1.0:.2f},{y + 2.35:.2f}) {{A}};\n\\draw[otInk!50,line width=0.5pt] ({x + 1.68:.2f},{y + 1.62:.2f}) -- ({x + 1.15:.2f},{y + 2.2:.2f});\n"
        s += f"\\node[num] at ({x + 3.55:.2f},{y + 2.45:.2f}) {{B}};\n"
    return s


FIGURES["c_vapeur"] = tikz(bouilloire(0.0, 0.0))


def ballon_foot(x, y, r=0.45, gonfle=True):
    rr = r if gonfle else r * 0.8
    s = f"\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] ({x:.2f},{y + rr:.2f}) circle ({rr:.2f});\n"
    s += f"\\filldraw[fill=otInk!70,draw=otInk!80] ({x:.2f},{y + rr:.2f}) circle ({rr * 0.3:.2f});\n"
    for k in range(5):
        a = math.radians(90 + 72 * k)
        s += f"\\draw[otInk!70,line width=0.5pt] ({x + rr * 0.3 * math.cos(a):.3f},{y + rr + rr * 0.3 * math.sin(a):.3f}) -- ({x + rr * math.cos(a):.3f},{y + rr + rr * math.sin(a):.3f});\n"
    return s


M8_A, M8_B = 425, 431


def ballons(cor=False):
    s = balance2(0.0, 0.0, f"${M8_A}$ g") + ballon_foot(0.0, 0.88, gonfle=False) + lab(0.0, -0.15, "ballon dégonflé", "leg", "north")
    s += balance2(3.0, 0.0, f"${M8_B}$ g") + ballon_foot(3.0, 0.88) + lab(3.0, -0.15, "ballon gonflé", "leg", "north")
    if cor:
        s += lab(1.5, -0.75, f"masse de l’air ajouté : ${M8_B} - {M8_A} = {M8_B - M8_A}$ g", "legV", "north")
    return tikz(s)


FIGURES["c_gaz_masse"] = tikz(balance2(0.0, 0.0, f"${M8_A}$ g") + ballon_foot(0.0, 0.88, gonfle=False),
                              balance2(3.0, 0.0, f"${M8_B}$ g") + ballon_foot(3.0, 0.88),
                              lab(1.5, -0.2, "en ajoutant de l’air, la masse augmente :\\\\un gaz est de la matière", "legV", "north"))

# ###################################################################### EXERCICES
def objets1():
    s = caillou(0.0, 0.0, 1.6)
    s += becher2(2.2, 0.0, 0.7, "white!85!otInk", 0.7, 1.0)
    s += f"\\filldraw[fill=red!35,draw=otInk!75,line width=0.7pt] (4.4,0.55) circle (0.45);\n\\draw[otInk!75,line width=0.7pt] (4.4,0.1) -- (4.4,-0.05);\n"
    s += cube3d(-0.3, -2.2, 0.55, "cyan!10", "cyan!5", "cyan!20")
    s += bouteille(2.2, -2.3, 0.85, HUILE_C, h=1.3, w=0.6)
    s += "\\filldraw[fill=yellow!35!brown!30,draw=otInk!55,line width=0.5pt] (3.8,-2.3) -- (4.4,-1.75) -- (5.0,-2.3) -- cycle;\n"
    for x, y, t in ((0.0, -0.15, "1. caillou"), (2.2, -0.15, "2. lait"), (4.4, -0.15, "3. air du ballon"), (0.0, -2.45, "4. glaçon"),
                    (2.2, -2.45, "5. huile"), (4.4, -2.45, "6. sable")):
        s += lab(x, y, t, "leg", "north")
    return tikz(s)


FIGURES["en1_objets"] = objets1()
FIGURES["ex1_cor"] = tikz(tableau_fig([["état", "objets"], ["solide", "caillou, glaçon, sable"], ["liquide", "lait, huile"], ["gaz", "air du ballon"]], [1.8, 4.2]))
FIGURES["ex1_cor2"] = tikz(tableau_fig([["état", "forme propre", "volume propre"], ["solide", "oui", "oui"], ["liquide", "non", "oui"], ["gaz", "non", "non"]],
                                       [1.8, 2.8, 2.9]))
FIGURES["en2_recipients"] = tikz(surfaces(contenu=False, noms=True), lab(2.7, -0.75, "chaque récipient contient de l’eau au repos", "legG", "north"))
FIGURES["ex2_cor"] = tikz(surfaces(contenu=True, noms=True), lab(2.7, -0.75, "la surface reste horizontale", "legV", "north"))


def fil_plomb():
    s = recipient_incline(0.0, 0.0, 20, lvl=0.75)
    s += "\\draw[otInk!80,line width=0.6pt] (1.4,2.2) -- (1.4,0.5);\n\\filldraw[fill=otInk!60,draw=otInk!85] (1.4,0.42) circle (0.09);\n"
    s += "\\draw[red!70!black,line width=0.7pt,dashed] (-0.8,0.75) -- (1.6,0.75);\n"
    s += "\\draw[red!70!black,line width=0.6pt] (1.25,0.75) -- (1.25,0.9) -- (1.4,0.9);\n"
    s += lab(1.6, 1.9, "fil à plomb :\\\\vertical", "leg", "west") + lab(1.7, 0.75, "surface :\\\\horizontale", "legR", "west")
    s += "\\draw[otInk!70,line width=0.9pt] (-1.0,0) -- (1.8,0);\n"
    return tikz(s)


FIGURES["ex2_cor2"] = fil_plomb()


def seringues3(cor=False):
    s = seringue(0.0, 1.0, 40 if not cor else 20, points=gaz_points(0.0, 40 if not cor else 20, 1.0, graine=3 if not cor else 5), nom="A")
    s += seringue(0.0, 0.0, 40, fill=EAU_C, nom="B")
    if cor:
        s += lab(3.9, 1.0, "air : $40$ mL $\\to$ $20$ mL", "legV", "west") + lab(3.9, 0.0, "eau : reste à $40$ mL", "legR", "west")
    else:
        s += lab(3.9, 1.0, "air : $40$ mL", "leg", "west") + lab(3.9, 0.0, "eau : $40$ mL", "leg", "west")
        s += lab(2.1, -0.5, "on pousse fort sur chaque piston,\\\\la seringue étant bouchée", "legG", "north")
    return tikz(s)


FIGURES["en3_seringues"] = seringues3()
FIGURES["ex3_cor"] = seringues3(True)


def compression_modele():
    s = ""
    code, _ = etat_boite(0.0, "gaz", n=7, graine=2, larg=1.9, haut=1.9)
    s += code
    pts = disperse(7, 2.6, 0.0, 3.55, 1.9, 6, dmin=0.4)
    s += boite(2.6, 0.0, 0.95, 1.9) + billes(pts)
    code2, _ = etat_boite(4.7, "liquide", graine=4)
    s += code2
    s += lab(0.95, -0.15, "gaz", "legN", "north") + lab(3.08, -0.15, "gaz\\\\comprimé", "legV", "north")
    s += lab(5.65, -0.15, "liquide :\\\\particules\\\\déjà serrées", "legR", "north")
    return tikz(s)


FIGURES["ex3_cor2"] = compression_modele()
ORDRE4 = ("gaz", "solide", "liquide")
FIGURES["en4_modeles"] = tikz(modeles(ORDRE4, noms=False, numeros=("1", "2", "3")))
FIGURES["ex4_cor"] = tikz(modeles(ORDRE4, noms=False, numeros=("1 : gaz", "2 : solide", "3 : liquide")))
FIGURES["ex4_cor2"] = tikz(tableau_fig([["état", "particules"], ["solide", "serrées, rangées :\\\\elles vibrent sur place"],
                                        ["liquide", "serrées, en désordre :\\\\elles glissent"],
                                        ["gaz", "éloignées, en désordre :\\\\très agitées"]], [1.8, 4.4]))
FIGURES["en5_sucre"] = tikz(tas_sucre(0.0, 0.0) + becher2(2.9, 0.0, 0.5, EAU_C, 1.1, 1.2),
                            lab(0.0, -0.15, "sucre en poudre\\\\versé", "leg", "north"), lab(2.9, -0.15, "eau\\\\versée", "leg", "north"))
FIGURES["ex5_cor"] = tikz(loupe_grains(0.0, 0.0, 0.9), lab(1.1, 0.0, "à la loupe : chaque grain\\\\est un petit solide\\\\qui garde sa forme", "legV", "west"))
FIGURES["ex5_cor2"] = tikz(tableau_fig([["", "sucre en poudre", "eau"], ["coule", "oui", "oui"], ["surface\\\\horizontale", "non (tas)", "oui"],
                                        ["état", "solide", "liquide"]], [2.5, 2.8, 1.8]))
FIGURES["en6_paysage"] = tikz(montagne(0.0, 0.0, numeros=True))
FIGURES["ex6_cor"] = nature_cours()


def verre_buee():
    s = becher2(0.0, 0.0, 0.9, EAU_C, 1.0, 1.3)
    s += "".join(f"\\fill[cyan!45!blue!40] ({dx:.2f},{dy:.2f}) circle (0.045);\n" for dx, dy in ((0.58, 0.3), (0.6, 0.6), (0.56, 0.95), (-0.58, 0.45), (-0.6, 0.8), (0.62, 1.15)))
    s += "".join(f"\\filldraw[fill=cyan!10,draw=otInk!50,line width=0.4pt] ({dx:.2f},{dy:.2f}) rectangle ({dx + 0.22:.2f},{dy + 0.2:.2f});\n" for dx, dy in ((-0.3, 0.6), (0.05, 0.65)))
    s += lab(1.0, 0.7, "verre d’eau glacée : la vapeur d’eau\\\\de l’air devient des gouttelettes\\\\sur la paroi froide (buée)", "leg", "west")
    return tikz(s)


FIGURES["ex6_cor2"] = verre_buee()
FIGURES["en7_bouilloire"] = tikz(bouilloire(0.0, 0.0, noms=False, lettres=True))
FIGURES["ex7_cor"] = tikz(bouilloire(0.0, 0.0, noms=True))


def miroir():
    s = bouilloire(0.0, 0.0, noms=False)
    s += "\\filldraw[fill=cyan!8,draw=otInk!75,line width=0.8pt] (2.3,2.75) rectangle (3.4,2.9);\n"
    s += "".join(f"\\fill[cyan!45!blue!40] ({dx:.2f},2.69) circle (0.04);\n" for dx in (2.45, 2.65, 2.85, 3.05, 3.25))
    s += lab(3.5, 2.82, "miroir froid : buée\\\\(eau liquide)", "leg", "west")
    return tikz(s)


FIGURES["ex7_cor2"] = miroir()
FIGURES["en8_ballon"] = ballons()
FIGURES["ex8_cor"] = ballons(True)


def ballon_modele():
    def anneau(cx, cy, n, r, dec=0.0):
        return [(cx + r * math.cos(dec + 2 * math.pi * k / n), cy + r * math.sin(dec + 2 * math.pi * k / n)) for k in range(n)]
    s = f"\\draw[otInk!75,line width=0.9pt] (0.9,0.9) circle (0.85);\n"
    s += billes(anneau(0.9, 0.9, 6, 0.48, 0.3))
    s += f"\\draw[otInk!75,line width=0.9pt] (3.4,0.9) circle (0.85);\n"
    s += billes(anneau(3.4, 0.9, 8, 0.58) + anneau(3.4, 0.9, 4, 0.25, 0.4))
    s += lab(0.9, -0.1, "moins gonflé", "leg", "north") + lab(3.4, -0.1, "plus gonflé :\\\\plus de particules,\\\\plus de masse", "legV", "north")
    return tikz(s)


FIGURES["ex8_cor2"] = ballon_modele()


def plage(numeros=True):
    s = "\\fill[yellow!35!brown!25] (-0.5,0) rectangle (3.0,0.4);\n\\fill[cyan!30] (3.0,0) rectangle (7.0,0.4);\n"
    s += "\\draw[blue!55!black,line width=0.8pt] (3.0,0.4) -- (7.0,0.4);\n\\draw[otInk!70,line width=0.9pt] (-0.5,0) -- (7.0,0);\n"
    s += "\\filldraw[fill=blue!25,draw=otInk!75,line width=0.7pt] (1.2,0.4) rectangle (2.2,1.0);\n"
    s += "".join(f"\\filldraw[fill=cyan!10,draw=otInk!50,line width=0.4pt] ({x:.2f},1.0) rectangle ({x + 0.2:.2f},1.18);\n" for x in (1.35, 1.65, 1.95))
    s += "\\filldraw[fill=red!35,draw=otInk!75,line width=0.7pt] (0.2,0.75) circle (0.35);\n\\draw[otInk!60,line width=0.6pt] (-0.15,0.75) -- (0.55,0.75);\n"
    for k in range(3):
        s += f"\\draw[otInk!45,line width=0.8pt,-{{Stealth[length=1.8mm]}}] ({3.6 + 0.9 * k:.2f},{1.6 - 0.2 * k:.2f}) -- ({4.3 + 0.9 * k:.2f},{1.6 - 0.2 * k:.2f});\n"
    s += soleil(6.4, 2.3, 0.3)
    if numeros:
        for x, y, n in ((-0.2, 0.2, "1"), (5.0, 0.2, "2"), (4.5, 1.95, "3"), (1.7, 1.45, "4"), (0.2, 1.3, "5")):
            s += f"\\node[num] at ({x:.2f},{y:.2f}) {{{n}}};\n"
    return s


FIGURES["en9_plage"] = tikz(plage(), lab(3.25, -0.15, "1 sable ; 2 mer ; 3 vent ;\\\\4 glaçons de la glacière ; 5 ballon de plage", "leg", "north"))
FIGURES["ex9_cor"] = tikz(tableau_fig([["élément", "état"], ["1. sable", "solide (en grains)"], ["2. mer", "liquide"], ["3. vent (air)", "gaz"],
                                       ["4. glaçons", "solide"], ["5. air du ballon", "gaz"]], [2.8, 3.2]))
FIGURES["ex9_cor2"] = tikz(modeles(), lab(3.35, -0.75, "glaçon et sable : solide ; mer : liquide ; air : gaz", "legV", "north"))
V10 = 200


def transvasement(cor=False):
    s = becher2(0.0, 0.0, 1.0, EAU_C, 0.8, 1.4) + bocal(2.2, 0.0, 1.5, 0.75, None)
    s = becher2(0.0, 0.0, 1.0, EAU_C, 0.8, 1.4) + becher2(2.2, 0.0, 0.53, EAU_C, 1.5, 0.9) + bouteille(4.4, 0.0, 0.5, EAU_C, h=1.7, w=0.8)
    s += lab(0.0, -0.15, "bécher", "leg", "north") + lab(2.2, -0.15, "saladier", "leg", "north") + lab(4.4, -0.15, "bouteille", "leg", "north")
    s += fleche(0.6, 0.7, 1.35, 0.7, "flN") + fleche(3.05, 0.7, 3.85, 0.7, "flN")
    if cor:
        s += lab(2.2, -0.75, f"forme différente à chaque fois, volume toujours ${V10}$ mL", "legV", "north")
    return tikz(s)


FIGURES["en10_transvasement"] = transvasement()
FIGURES["ex10_cor"] = tikz(eprouvette_g(0.0, 0.0, V10, 250, 0.014, 10, 50), lab(1.5, 1.4, f"après chaque transvasement :\\\\on mesure toujours ${V10}$ mL", "legV", "west"))
FIGURES["ex10_cor2"] = tikz(tableau_fig([["", "forme", "volume", "masse"], ["eau", "change", "$200$ mL", "$200$ g"], ["glaçon", "identique", "identique", "identique"]],
                                        [1.6, 2.0, 2.0, 2.0]))
