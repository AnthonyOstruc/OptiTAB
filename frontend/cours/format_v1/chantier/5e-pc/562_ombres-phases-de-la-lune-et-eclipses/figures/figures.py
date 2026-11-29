# -*- coding: utf-8 -*-
"""Figures de la notion « Ombres, phases de la Lune et éclipses » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : ombres calculées par les tangentes issues d’une source ponctuelle (taille de l’ombre selon la distance de la lampe) ; ombre du bâton : rayon rasant le sommet, longueur H / tan(hauteur du Soleil) ; Lune toujours à moitié éclairée du côté du Soleil, phases dessinées depuis l’angle Soleil-Terre-Lune (hémisphère nord) ; cônes d’ombre des éclipses calculés ; tailles et distances non respectées signalées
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


# ###################################################################### PROPRE AU CHAPITRE (ombres, phases de la Lune, éclipses, 5e)
PREAMBULE_EXTRA += r"""
\usetikzlibrary{decorations.markings}
\tikzset{rayon/.style={otOrange!90!black,line width=0.9pt,postaction={decorate},
  decoration={markings,mark=at position 0.55 with {\arrow{Stealth[length=2.2mm,width=1.9mm]}}}}}
"""
NUIT = "otInk!70"          # face non éclairée d'un astre
JOUR = "yellow!30"         # face éclairée


def rayon(p1, p2):
    return f"\\draw[rayon] ({p1[0]:.3f},{p1[1]:.3f}) -- ({p2[0]:.3f},{p2[1]:.3f});\n"


def lampe_(x, y, allumee=True, r=0.25):
    s = ""
    if allumee:
        for k in range(8):
            if k == 6:
                continue
            a = math.radians(45 * k)
            s += f"\\draw[otOrange!85!black,line width=0.7pt] ({x + (r + 0.07) * math.cos(a):.3f},{y + (r + 0.07) * math.sin(a):.3f}) -- ({x + (r + 0.2) * math.cos(a):.3f},{y + (r + 0.2) * math.sin(a):.3f});\n"
    s += f"\\filldraw[fill={'yellow!60' if allumee else 'white'},draw=otInk!75,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"
    return s + f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - 0.12:.3f},{y - r - 0.22:.3f}) rectangle ({x + 0.12:.3f},{y - r + 0.03:.3f});\n"


def astre(x, y, r, fill, draw):
    return f"\\filldraw[fill={fill},draw={draw},line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def demi_eclaire(x, y, r, vers=180.0, nuit=NUIT, jour=JOUR, draw="otInk!75"):
    """Astre dont la moitié tournée vers la direction « vers » (degrés) est éclairée."""
    s = f"\\fill[{nuit}] ({x:.3f},{y:.3f}) circle ({r});\n"
    a0 = vers - 90
    s += (f"\\fill[{jour}] ({x + r * math.cos(math.radians(a0)):.3f},{y + r * math.sin(math.radians(a0)):.3f}) "
          f"arc[start angle={a0:.1f},end angle={a0 + 180:.1f},radius={r}] -- cycle;\n")
    return s + f"\\draw[{draw},line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def phase_icone(x, y, r, theta):
    """Lune vue depuis l'hémisphère nord ; theta = 0 nouvelle lune, 90 premier quartier, 180 pleine lune, 270 dernier quartier."""
    th = theta % 360
    s = f"\\fill[{NUIT}] ({x:.3f},{y:.3f}) circle ({r});\n"
    if 1 < th < 359:
        cr = (1 if th < 180 else -1)                                    # côté éclairé : droite (croissante) ou gauche
        k = math.cos(math.radians(th)) * cr                              # renflement du terminateur
        bord = " -- ".join(f"({x + cr * r * math.cos(math.radians(p)):.3f},{y + r * math.sin(math.radians(p)):.3f})" for p in range(90, -91, -10))
        term = " -- ".join(f"({x + k * r * math.cos(math.radians(p)):.3f},{y + r * math.sin(math.radians(p)):.3f})" for p in range(-90, 91, 10))
        s += f"\\fill[{JOUR}] {bord} -- {term} -- cycle;\n"
    return s + f"\\draw[otInk!75,line width=0.6pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def fraction_eclairee(theta):
    return (1 - math.cos(math.radians(theta))) / 2


def sol(x0, x1, y=0.0):
    return f"\\draw[otInk!70,line width=0.9pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


# ---------------------------------------------------------------- ombre d'une boule éclairée par une lampe ponctuelle
def tangentes(S, C, r):
    d = math.hypot(C[0] - S[0], C[1] - S[1])
    a = math.asin(r / d)
    L = math.sqrt(d * d - r * r)
    return a, [(S[0] + L * math.cos(sg * a), S[1] + L * math.sin(sg * a)) for sg in (1, -1)]


def ombre(S=(0.0, 1.2), C=(2.8, 1.2), r=0.55, xe=6.0, rayons=True, noms=True, cone=True, legendes=True, nums=False):
    a, T = tangentes(S, C, r)
    E = [(xe, S[1] + (xe - S[0]) * math.tan(sg * a)) for sg in (1, -1)]
    s = f"\\draw[otInk!75,line width=2pt] ({xe:.2f},-0.6) -- ({xe:.2f},3.0);\n"
    if cone:
        s += f"\\fill[otInk!12] ({T[0][0]:.3f},{T[0][1]:.3f}) -- ({E[0][0]:.3f},{E[0][1]:.3f}) -- ({E[1][0]:.3f},{E[1][1]:.3f}) -- ({T[1][0]:.3f},{T[1][1]:.3f}) -- cycle;\n"
        s += f"\\draw[black!80,line width=3.2pt] ({xe + 0.06:.2f},{E[1][1]:.3f}) -- ({xe + 0.06:.2f},{E[0][1]:.3f});\n"
    s += astre(C[0], C[1], r, "otOrange!45", "otInk!75")
    if cone:
        ang = math.degrees(math.atan2(T[0][1] - C[1], T[0][0] - C[0]))
        s += f"\\fill[otInk!55] ({T[0][0]:.3f},{T[0][1]:.3f}) arc[start angle={ang:.2f},end angle={-ang:.2f},radius={r}] -- cycle;\n"
        s += f"\\draw[otInk!75,line width=0.7pt] ({C[0]:.3f},{C[1]:.3f}) circle ({r});\n"
    if rayons:
        s += rayon((S[0] + 0.3 * math.cos(a), S[1] + 0.3 * math.sin(a)), E[0]) + rayon((S[0] + 0.3 * math.cos(a), S[1] - 0.3 * math.sin(a)), E[1])
    s += lampe_(S[0], S[1], True, 0.22)
    if noms:
        s += lab(S[0], S[1] - 0.6, "lampe", "leg", "north") + lab(C[0], C[1] - r - 0.12, "balle", "leg", "north") + lab(xe, 3.05, "écran", "leg", "south")
    if legendes:
        s += rep(C[0] + 0.32, C[1] + 0.2, C[0] - 0.2, C[1] + r + 0.75, "ombre propre", "south")
        s += lab((C[0] + r + xe) / 2 + 0.1, C[1], "cône\\\\d’ombre", "leg", "center")
        s += lab(xe + 0.25, C[1], "ombre\\\\portée", "leg", "west")
    if nums:
        s += repn(C[0] + 0.32, C[1] - 0.2, C[0] + 0.95, C[1] - r - 0.55, 1) +repn((C[0] + r + xe) / 2 + 0.1, C[1], (C[0] + r + xe) / 2 + 0.1, C[1] + 1.35, 2)
        s += repn(xe + 0.06, C[1], xe + 0.55, C[1], 3) + repn(C[0] - 0.32, C[1] + 0.2, C[0] - 0.9, C[1] + r + 0.55, 4)
    return s, E


# ###################################################################### COURS
FIGURES["c_ombres"] = tikz(ombre()[0])
CARTE = (2.5, 0.7, 1.3)                 # abscisse et hauteurs (bas, haut) du carton
Y_LAMPE, X_ECRAN = 1.0, 6.0
POS2 = {"A": 0.0, "B": 0.8, "C": 1.5}


def ombre_carton(xs):
    """Bas et haut de l'ombre du carton sur l'écran, pour une lampe ponctuelle en (xs, Y_LAMPE)."""
    xc, yb, yh = CARTE
    k = (X_ECRAN - xs) / (xc - xs)
    return Y_LAMPE + (yb - Y_LAMPE) * k, Y_LAMPE + (yh - Y_LAMPE) * k


def scene_carton(xs, rayons=True, lampe=True, ombre_=True):
    xc, yb, yh = CARTE
    s = sol(-0.5, 6.4, -0.75) + f"\\draw[otInk!75,line width=2pt] ({X_ECRAN:.2f},-0.75) -- ({X_ECRAN:.2f},2.85);\n"
    s += f"\\draw[brown!60!black,line width=1pt] ({xc:.2f},-0.75) -- ({xc:.2f},{yb:.2f});\n"
    s += f"\\fill[brown!55!black!70] ({xc - 0.05:.2f},{yb:.2f}) rectangle ({xc + 0.05:.2f},{yh:.2f});\n"
    if lampe:
        s += f"\\draw[otInk!60,line width=1pt] ({xs:.2f},-0.75) -- ({xs:.2f},{Y_LAMPE - 0.42:.2f});\n"
    o1, o2 = ombre_carton(xs)
    if rayons:
        s += f"\\fill[otInk!12] ({xc + 0.05:.2f},{yh:.3f}) -- ({X_ECRAN:.2f},{o2:.3f}) -- ({X_ECRAN:.2f},{o1:.3f}) -- ({xc + 0.05:.2f},{yb:.3f}) -- cycle;\n"
        s += rayon((xs + 0.25, Y_LAMPE + 0.25 * (yh - Y_LAMPE) / (xc - xs)), (X_ECRAN, o2)) + rayon((xs + 0.25, Y_LAMPE + 0.25 * (yb - Y_LAMPE) / (xc - xs)), (X_ECRAN, o1))
    if ombre_:
        s += f"\\draw[black!80,line width=3.2pt] ({X_ECRAN + 0.06:.2f},{o1:.3f}) -- ({X_ECRAN + 0.06:.2f},{o2:.3f});\n"
    if lampe:
        s += lampe_(xs, Y_LAMPE, True, 0.2)
    return s


def taille_cours():
    s = scene_carton(POS2["A"]) + lab(3.0, -0.85, "lampe loin du carton : ombre plus petite", "legN", "north")
    s += "\\begin{scope}[shift={(0,-4.3)}]\n" + scene_carton(POS2["C"]) + lab(3.0, -0.85, "lampe près du carton : ombre plus grande", "legR", "north") + "\\end{scope}\n"
    return tikz(s)


FIGURES["c_taille"] = taille_cours()
H_BATON = 1.2
HAUTEURS4 = {"matin": 25, "midi": 60, "soir": 20}             # hauteur du Soleil au-dessus de l'horizon (degrés)


def longueur_ombre(h_deg):
    return H_BATON / math.tan(math.radians(h_deg))


def baton(x0, h_deg, cote=1, soleil_=True, cor=True, sol_fixe=None):
    """Bâton vertical en x0 ; le Soleil est du côté « -cote » à la hauteur h_deg ; l'ombre s'étend du côté « cote ».
    Le rayon tracé rase le sommet du bâton et touche le sol au bout de l'ombre. sol_fixe = (x0, x1) : même sol pour
    toutes les vignettes (l'énoncé ne trahit pas la longueur de l'ombre)."""
    L = longueur_ombre(h_deg)
    u = (cote * math.cos(math.radians(h_deg)), -math.sin(math.radians(h_deg)))          # direction de la lumière
    xs_ = x0 - u[0] * 1.78
    s = sol(*sol_fixe) if sol_fixe else sol(min(x0, x0 + cote * L, xs_) - 0.5, max(x0, x0 + cote * L, xs_) + 0.5)
    s += f"\\draw[brown!60!black,line width=2.2pt] ({x0:.2f},0) -- ({x0:.2f},{H_BATON:.2f});\n"
    if soleil_:
        s += soleil(xs_, H_BATON - u[1] * 1.78 if h_deg < 50 else H_BATON + 0.95, 0.2)
    if cor:
        s += rayon((x0 - u[0] * 1.2, H_BATON - u[1] * 1.2), (x0 + cote * L, 0.0))
        s += f"\\draw[black!80,line width=3pt] ({x0:.2f},0.02) -- ({x0 + cote * L:.3f},0.02);\n"
    return s


def soleil_cours():
    s = baton(1.5, HAUTEURS4["midi"], 1) + lab(1.85, -0.15, "Soleil haut : ombre courte", "legV", "north")
    s += "\\begin{scope}[shift={(0,-3.0)}]\n" + baton(3.6, HAUTEURS4["soir"], -1) + lab(1.95, -0.15, "Soleil bas : ombre longue", "legR", "north") + "\\end{scope}\n"
    return tikz(s)


FIGURES["c_soleil"] = soleil_cours()
POSITIONS_LUNE = [("nouvelle lune", 180), ("premier quartier", 270), ("pleine lune", 0), ("dernier quartier", 90)]


def vue_dessus(positions=(180, 225, 270, 315, 0, 45, 90, 135), icones=False, nums=None, R=1.9, rT=0.42, rL=0.2):
    s = ""
    for dy in (-1.4, -0.7, 0.0, 0.7, 1.4):
        s += f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=2mm]}}] (-3.9,{dy:.2f}) -- (-3.1,{dy:.2f});\n"
    s += lab(-3.5, 1.75, "lumière\\\\du Soleil", "legO", "south")
    s += f"\\draw[otInk!40,line width=0.5pt,dash pattern=on 2pt off 2pt] (0,0) circle ({R});\n"
    s += demi_eclaire(0, 0, rT, 180, "blue!45!black!55", "blue!25") + lab(0, -rT - 0.08, "Terre", "leg", "north")
    for k, phi in enumerate(positions):
        x, y = R * math.cos(math.radians(phi)), R * math.sin(math.radians(phi))
        s += demi_eclaire(x, y, rL, 180)
        if icones:
            th = (phi - 180) % 360
            ox, oy = 0.62 * math.cos(math.radians(phi)), 0.62 * math.sin(math.radians(phi))
            s += phase_icone(x + ox, y + oy, 0.22, th)
        if nums:
            ox, oy = 0.5 * math.cos(math.radians(phi)), 0.5 * math.sin(math.radians(phi))
            s += num_(x + ox, y + oy, nums[k]) if not icones else ""
    return s


def num_(x, y, n):
    return f"\\node[num] at ({x:.3f},{y:.3f}) {{{n}}};\n"


FIGURES["c_lune_eclairee"] = tikz(vue_dessus(icones=False), lab(0, -2.45, "vue de dessus : la moitié de la Lune tournée vers le Soleil\\\\est toujours éclairée (tailles et distances non respectées)", "legG", "north"))
PHASES = [("nouvelle\\\\lune", 0, 0), ("premier\\\\croissant", 45, 4), ("premier\\\\quartier", 90, 7), ("lune\\\\gibbeuse", 135, 11),
          ("pleine\\\\lune", 180, 15), ("lune\\\\gibbeuse", 225, 18), ("dernier\\\\quartier", 270, 22), ("dernier\\\\croissant", 315, 26)]


def phases_fig(noms=True, jours=True, lettres=None, liste=PHASES):
    s = ""
    for k, (nom, th, j) in enumerate(liste):
        x, y = 1.95 * (k % 4), -2.55 * (k // 4)
        s += phase_icone(x, y, 0.42, th)
        if jours:
            s += lab(x, y + 0.5, f"jour ${j}$", "legG", "south")
        txt = nom if noms else lettres[k]
        s += lab(x, y - 0.52, txt, "leg", "north")
    return tikz(s)


FIGURES["c_phases"] = phases_fig()


def cone(c_corps, r_corps, R_sol=0.7, x_sol=0.0, x_fin=None):
    """Cône d'ombre (ombre pure) d'un astre de rayon r_corps en (c_corps, 0) éclairé par le Soleil (x_sol, rayon R_sol)."""
    X = (R_sol * c_corps - r_corps * x_sol) / (R_sol - r_corps)                  # sommet du cône
    psi = math.acos(r_corps / (X - c_corps))
    T1 = (c_corps + r_corps * math.cos(psi), r_corps * math.sin(psi))
    T2 = (T1[0], -T1[1])
    if x_fin is None or x_fin >= X:
        return X, f"\\fill[otInk!80] ({T1[0]:.3f},{T1[1]:.3f}) -- ({X:.3f},0) -- ({T2[0]:.3f},{T2[1]:.3f}) -- cycle;\n", (T1, T2)
    w = T1[1] * (X - x_fin) / (X - T1[0])
    return X, f"\\fill[otInk!80] ({T1[0]:.3f},{T1[1]:.3f}) -- ({x_fin:.3f},{w:.3f}) -- ({x_fin:.3f},{-w:.3f}) -- ({T2[0]:.3f},{T2[1]:.3f}) -- cycle;\n", (T1, T2)


ECL_S = {"Soleil": (0.0, 0.7), "Lune": (3.2, 0.3), "Terre": (5.9, 0.5)}           # éclipse de Soleil : Soleil, Lune, Terre
ECL_L = {"Soleil": (0.0, 0.7), "Terre": (3.2, 0.5), "Lune": (5.3, 0.2)}           # éclipse de Lune : Soleil, Terre, Lune


def dans_cone(ordre):
    """Le dernier astre est-il entièrement dans le cône d'ombre de l'astre du milieu ?"""
    corps = sorted((n for n in ordre if n != "Soleil"), key=lambda n: ordre[n][0])
    m, d = corps
    X, _, (T1, _) = cone(ordre[m][0], ordre[m][1], ordre["Soleil"][1])
    xd, rd = ordre[d]
    demi = T1[1] * (X - (xd + rd)) / (X - T1[0]) if xd + rd < X else -1
    return demi >= rd, X


def eclipse(ordre, cones=True, noms=True, rayons=True):
    s = soleil(ordre["Soleil"][0], 0.0, ordre["Soleil"][1])
    corps = [n for n in ordre if n != "Soleil"]
    milieu = min(corps, key=lambda n: ordre[n][0])
    dernier = max(corps, key=lambda n: ordre[n][0])
    if rayons:
        for sg in (1, -1):
            s += rayon((0.95, sg * 0.45), (ordre[milieu][0] - ordre[milieu][1] - 0.3, sg * 0.6))
    plein, X = dans_cone(ordre)
    _, poly, _ = cone(ordre[milieu][0], ordre[milieu][1], ordre["Soleil"][1], x_fin=ordre[dernier][0] + 0.9)
    if cones and plein:
        s += poly                                    # éclipse de Lune : le cône d'abord, la Lune dedans reste visible
    for n in corps:
        x, r = ordre[n]
        if not cones:
            s += astre(x, 0, r, "otInk!22", "otInk!60") if n == "Lune" else astre(x, 0, r, "blue!30", "blue!60!black")
        elif n == dernier and plein:
            s += astre(x, 0, r, "otInk!55", "otInk!80")                 # dans l'ombre : aucune face éclairée
        else:
            s += demi_eclaire(x, 0, r, 180) if n == "Lune" else demi_eclaire(x, 0, r, 180, "blue!45!black!55", "blue!25")
    if cones and not plein:
        s += poly                                    # éclipse de Soleil : la pointe du cône touche la Terre
    if noms:
        s += lab(0.0, -1.05, "Soleil", "leg", "north")
        for n in corps:
            s += lab(ordre[n][0], -ordre[n][1] - 0.35, n, "leg", "north")
    return s


FIGURES["c_eclipse_soleil"] = tikz(eclipse(ECL_S), lab(3.0, -1.5, "éclipse de Soleil : la Lune passe entre\\\\le Soleil et la Terre ; son ombre atteint\\\\une petite région de la Terre", "legN", "north"))
FIGURES["c_eclipse_lune"] = tikz(eclipse(ECL_L), lab(3.0, -1.5, "éclipse de Lune : la Lune entre dans l’ombre de la Terre\\\\(tailles et distances non respectées)", "legN", "north"))


def inclinaison():
    s = "\\draw[otInk!50,line width=0.6pt] (-2.4,0) -- (2.4,0);\n\\draw[otInk!60,line width=0.6pt,dash pattern=on 3pt off 2pt] (-2.3,-0.4) -- (2.3,0.4);\n"
    s += demi_eclaire(0, 0, 0.42, 180, "blue!45!black!55", "blue!25") + lab(0, -0.5, "Terre", "leg", "north")
    s += lune(-2.0, -0.35, 0.16) + lune(2.0, 0.35, 0.16)
    s += lab(2.5, -0.2, "plan de l’orbite\\\\de la Terre", "legG", "west") + lab(2.5, 0.6, "orbite de la Lune", "legG", "west")
    return tikz(s, lab(1.2, -1.0,"l’orbite de la Lune est un peu inclinée : le plus souvent,\\\\la Lune passe au-dessus ou au-dessous de l’alignement", "legN", "north"))


def lune(x, y, r):
    return astre(x, y, r, "otInk!22", "otInk!60")


FIGURES["c_inclinaison"] = inclinaison()


# ###################################################################### EXERCICES
FIGURES["en1_zones"] = tikz(ombre(rayons=False, noms=True, cone=True, legendes=False, nums=True)[0])
FIGURES["ex1_cor"] = tikz(ombre()[0])
FIGURES["ex1_cor2"] = tikz(tableau_fig([["zone", "nom"], ["1", "ombre propre"], ["2", "cône d’ombre"], ["3", "ombre portée"], ["4", "partie éclairée"]], [1.6, 3.4]))


def en2():
    s = scene_carton(POS2["A"], rayons=False, lampe=True, ombre_=False)
    for n, x in POS2.items():
        s += f"\\draw[otInk!80,line width=0.8pt] ({x - 0.1:.2f},-0.85) -- ({x + 0.1:.2f},-0.65) ({x - 0.1:.2f},-0.65) -- ({x + 0.1:.2f},-0.85);\n"
        s += lab(x, -0.95, n, "leg", "north")
    s += rep(2.55, 1.2, 3.4, 2.4, "carton", "west") + lab(6.0, 2.9, "écran", "leg", "south")
    return tikz(s)


FIGURES["en2_positions"] = en2()


def ex2_cor():
    s = ""
    for k, (n, x) in enumerate(POS2.items()):
        y0 = -4.0 * k
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n" + scene_carton(x) + "\\end{scope}\n"
        o1, o2 = ombre_carton(x)
        s += lab(x, y0 - 0.85, f"lampe en {n}", "leg", "north")
    return tikz(s)


FIGURES["ex2_cor"] = ex2_cor()
FIGURES["ex2_cor2"] = tikz(tableau_fig([["position", "distance\\\\lampe-carton", "ombre"], ["A", "la plus grande", "la plus petite"], ["B", "moyenne", "moyenne"],
                                         ["C", "la plus petite", "la plus grande"]], [1.8, 3.2, 2.5]))
LETTRES3 = [("A", 180), ("B", 90), ("C", 315), ("D", 225)]                # pleine lune, premier quartier, dernier croissant, gibbeuse décroissante
FIGURES["en3_phases"] = phases_fig(noms=False, jours=False, lettres=[l for l, _ in LETTRES3], liste=[("", th, 0) for _, th in LETTRES3])
NOMS_TH = {0: "nouvelle lune", 45: "premier croissant", 90: "premier quartier", 135: "lune gibbeuse", 180: "pleine lune", 225: "lune gibbeuse",
           270: "dernier quartier", 315: "dernier croissant"}
FIGURES["ex3_cor"] = phases_fig(noms=True, jours=False, liste=[(f"{l} : " + NOMS_TH[th].replace(" ", "\\\\", 1), th, 0) for l, th in LETTRES3])
FIGURES["ex3_cor2"] = phases_fig()


def baton_jour(cor=False):
    s = ""
    for k, (moment, cote) in enumerate((("matin", 1), ("midi", 1), ("soir", -1))):
        y0 = -2.9 * k
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n" + baton(2.6, HAUTEURS4[moment], cote, True, cor, (-1.0, 6.0)) + "\\end{scope}\n"
        s += lab(-1.4, y0 + 1.6, moment, "legN", "west")
    return tikz(s)


FIGURES["en4_journee"] = baton_jour(False)
FIGURES["ex4_cor"] = baton_jour(True)
FIGURES["ex4_cor2"] = tikz(tableau_fig([["moment", "hauteur du Soleil", "ombre"], ["matin", "basse, à l’est", "longue, vers l’ouest"], ["midi", "haute, au sud", "courte, vers le nord"],
                                         ["soir", "basse, à l’ouest", "longue, vers l’est"]], [1.6, 3.0, 3.2]))
POS5 = [180, 270, 0, 90]                       # positions 1 à 4 : nouvelle lune, premier quartier, pleine lune, dernier quartier
FIGURES["en5_orbite"] = tikz(vue_dessus(positions=POS5, nums=[1, 2, 3, 4]), lab(0, -2.85, "(tailles et distances non respectées)", "legG", "north"))
FIGURES["ex5_cor"] = tikz(vue_dessus(positions=POS5, icones=True), lab(0, -3.0, "à côté de chaque position :\\\\la Lune vue depuis la Terre", "legN", "north"))
FIGURES["ex5_cor2"] = tikz(tableau_fig([["position", "phase"], ["1", "nouvelle lune"], ["2", "premier quartier"], ["3", "pleine lune"], ["4", "dernier quartier"]], [2.0, 3.4]))
FIGURES["en6_alignements"] = tikz(eclipse(ECL_S, cones=False, rayons=False), lab(3.0, -1.5, "situation A", "leg", "north"), "\\begin{scope}[shift={(0,-3.4)}]\n",
                                  eclipse(ECL_L, cones=False, rayons=False), lab(3.0, -1.5, "situation B", "leg", "north"), "\\end{scope}\n")
FIGURES["ex6_cor"] = tikz(eclipse(ECL_S), lab(3.0, -1.5, "A : éclipse de Soleil (nouvelle lune)", "legN", "north"), "\\begin{scope}[shift={(0,-3.4)}]\n",
                          eclipse(ECL_L), lab(3.0, -1.5, "B : éclipse de Lune (pleine lune)", "legN", "north"), "\\end{scope}\n")
FIGURES["ex6_cor2"] = tikz(tableau_fig([["", "éclipse de Soleil", "éclipse de Lune"], ["ordre", "Soleil, Lune, Terre", "Soleil, Terre, Lune"],
                                         ["phase", "nouvelle lune", "pleine lune"], ["ombre", "de la Lune\\\\sur la Terre", "de la Terre\\\\sur la Lune"]], [1.6, 3.0, 3.0]))
ETOILE7 = (0.6, 1.3)          # hauteur de la marionnette, hauteur de son centre
POS7 = {"loin": 2.4, "près": 1.2}
X_ECRAN7 = 5.6


def taille7(x):
    return ETOILE7[0] * X_ECRAN7 / x


def etoile(cx, cy, R, fill="otInk!85"):
    pts = []
    for k in range(10):
        a = math.radians(90 + 36 * k)
        rr = R if k % 2 == 0 else R * 0.45
        pts.append(f"({cx + rr * math.cos(a):.3f},{cy + rr * math.sin(a):.3f})")
    return f"\\fill[{fill}] " + " -- ".join(pts) + " -- cycle;\n"


def theatre(x, cor=False):
    h, yc = ETOILE7
    s = sol(-0.4, 6.0, -0.4) + f"\\draw[otInk!75,line width=2pt] ({X_ECRAN7:.2f},-0.4) -- ({X_ECRAN7:.2f},3.4);\n"
    s += f"\\draw[brown!60!black,line width=1.2pt] ({x:.2f},-0.4) -- ({x:.2f},{yc - h / 2:.2f});\n" + f"\\fill[otInk!85] ({x - 0.04:.2f},{yc - h / 2:.2f}) rectangle ({x + 0.04:.2f},{yc + h / 2:.2f});\n"
    if cor:
        H = taille7(x)
        k = X_ECRAN7 / x
        s += rayon((0.22, yc + 0.22 * (h / 2) / x), (X_ECRAN7, yc + H / 2)) + rayon((0.22, yc - 0.22 * (h / 2) / x), (X_ECRAN7, yc - H / 2))
        s += f"\\draw[black!80,line width=3pt] ({X_ECRAN7 + 0.06:.2f},{yc - H / 2:.3f}) -- ({X_ECRAN7 + 0.06:.2f},{yc + H / 2:.3f});\n"
    return s + lampe_(0.0, yc, True, 0.2)


FIGURES["en7_theatre"] = tikz(theatre(POS7["loin"]), rep(POS7["loin"], ETOILE7[1] + 0.3, 3.2, 2.7, "marionnette", "west"), lab(X_ECRAN7, 3.45, "écran", "leg", "south"))
FIGURES["ex7_cor"] = tikz(theatre(POS7["loin"], True), lab(2.8, -0.5, "marionnette loin de la lampe", "leg", "north"), "\\begin{scope}[shift={(0,-4.6)}]\n",
                          theatre(POS7["près"], True), lab(2.8, -0.5, "marionnette près de la lampe : ombre plus grande", "legR", "north"), "\\end{scope}\n")


def ecran_face():
    s = ""
    for k, (n, x) in enumerate(POS7.items()):
        x0 = 3.6 * k
        s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] ({x0:.2f},0) rectangle ({x0 + 3.0:.2f},3.0);\n"
        s += etoile(x0 + 1.5, 1.5, taille7(x) / 2 * 0.95)
        s += lab(x0 + 1.5, -0.12, f"marionnette {n}\\\\de la lampe", "leg", "north")
    return tikz(s)


FIGURES["ex7_cor2"] = ecran_face()
NL1, NL2 = (1, 20), (31, 8)                       # nouvelles lunes : 1er mars à 20 h, 31 mars à 8 h
CYCLE_H = (NL2[0] - NL1[0]) * 24 + (NL2[1] - NL1[1])
CAL8 = [("1er mars", 0), ("8 mars", 90), ("16 mars", 180), ("24 mars", 270), ("31 mars", 0)]


def calendrier(noms=False):
    s = ""
    for k, (d, th) in enumerate(CAL8):
        x = 1.6 * k
        s += phase_icone(x, 0, 0.38, th) + lab(x, 0.48, d, "leg", "south")
        if noms:
            s += lab(x, -0.48, NOMS_TH[th].replace(" ", "\\\\", 1), "legN", "north")
    return tikz(s)


FIGURES["en8_calendrier"] = calendrier()
FIGURES["ex8_cor"] = calendrier(True)
FIGURES["ex8_cor2"] = tikz(carte([("du 1er mars 20 h au 31 mars 20 h : $30$ jours", "leg"), ("moins $12$ heures : $29$ jours et $12$ heures", "leg"),
                                  ("soit $29{,}5$ jours", "legV"), ("nouvelle lune suivante : 29 avril vers 20 h", "legN")], titre="la durée du cycle", larg=7.2))
FIGURES["en9_eclipse_lune"] = tikz(eclipse(ECL_L, cones=False), lab(3.0, -1.5, "(tailles et distances non respectées)", "legG", "north"))
FIGURES["ex9_cor"] = FIGURES["c_eclipse_lune"]
FIGURES["ex9_cor2"] = tikz(inclinaison().replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""))
D_SOLEIL, D_LUNE = 1392000, 3474                      # diamètres (km)
DIST_SOLEIL, DIST_LUNE = 150000000, 384000            # distances à la Terre (km)
FIGURES["en10_eclipse_soleil"] = tikz(eclipse(ECL_S, cones=False), lab(3.0, -1.5, "(tailles et distances non respectées)", "legG", "north"))
FIGURES["ex10_cor"] = FIGURES["c_eclipse_soleil"]
FIGURES["ex10_cor2"] = tikz(tableau_fig([["", "Soleil", "Lune", "rapport"], ["diamètre", f"${nb(D_SOLEIL)}$ km", f"${nb(D_LUNE)}$ km", "environ\\\\$400$"],
                                          ["distance\\\\à la Terre", f"${nb(DIST_SOLEIL)}$ km", f"${nb(DIST_LUNE)}$ km", "environ\\\\$390$"]], [1.6, 2.6, 1.9, 1.6]))
