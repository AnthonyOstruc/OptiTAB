# -*- coding: utf-8 -*-
"""Figures de la notion « Le système solaire » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : distances (ua), diamètres (km) et périodes (jours) des huit planètes définis une fois et relus par verif_555.py ; figures « à l'échelle » vraiment à l'échelle (tailles : 1 cm pour 65 000 km ; distances : 1 ua pour 0,24 cm) ; les autres portent « tailles et distances non respectées » ; Terre vue du pôle Nord, rotation et révolution dans le sens inverse des aiguilles d'une montre ; Soleil au foyer de l'orbite de la comète, queue à l'opposé du Soleil.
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


# ###################################################################### PROPRE AU CHAPITRE (le système solaire, 5e)
# Données (valeurs moyennes) : distance au Soleil (ua), diamètre (km), révolution (jours terrestres), type
PLANETES = [("Mercure", 0.39, 4879, 88, "rocheuse", "otInk!40"), ("Vénus", 0.72, 12104, 225, "rocheuse", "yellow!45!orange!60"),
            ("Terre", 1.0, 12742, 365, "rocheuse", "blue!45!cyan!60"), ("Mars", 1.52, 6779, 687, "rocheuse", "red!55!orange!70"),
            ("Jupiter", 5.2, 139820, 4333, "gazeuse", "orange!40!brown!50"), ("Saturne", 9.5, 116460, 10759, "gazeuse", "yellow!45!brown!35"),
            ("Uranus", 19.2, 50724, 30687, "gazeuse", "cyan!35"), ("Neptune", 30.1, 49244, 60190, "gazeuse", "blue!50")]
P = {n: dict(ua=d, diam=D, rev=r, type=t, col=c) for n, d, D, r, t, c in PLANETES}
UA_KM = 150                     # 1 ua ≈ 150 millions de km
SOLEIL_D, LUNE_D, TERRE_LUNE = 1392000, 3474, 384400
SOLEIL_C = "yellow!75!orange"


def astre(x, y, r, col, anneau=False):
    """Astre ; avec anneau (Saturne), la moitié arrière de l'anneau est tracée avant le disque, qui la cache, et la
    moitié avant après, devant le disque (correction du 07/12 : l'anneau passait tout entier devant la planète)."""
    disque = f"\\filldraw[fill={col},draw=otInk!60,line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    if not anneau:
        return disque
    a, b, st = r * 1.7, r * 0.4, "brown!50!black,line width=0.7pt"
    s = f"\\draw[{st}] ({x + a:.3f},{y:.3f}) arc[start angle=0,end angle=180,x radius={a:.3f},y radius={b:.3f}];\n"
    s += disque
    s += f"\\draw[{st}] ({x - a:.3f},{y:.3f}) arc[start angle=180,end angle=360,x radius={a:.3f},y radius={b:.3f}];\n"
    return s


def soleil_bord(x_bord, R=1.2, h=1.0):
    """Bord gauche du Soleil (portion de grand disque), son bord droit en x_bord."""
    cx = x_bord - R
    return (f"\\begin{{scope}}\n\\clip ({x_bord - 0.5:.3f},{-h:.3f}) rectangle ({x_bord + 0.1:.3f},{h:.3f});\n"
            f"\\filldraw[fill={SOLEIL_C},draw=orange!80!black,line width=0.7pt] ({cx:.3f},0) circle ({R:.3f});\n\\end{{scope}}\n")


def rayon(x1, y1, x2, y2):
    """Rayon de lumière du Soleil (flèche orange)."""
    return f"\\draw[orange!85!black,line width=1.0pt,-{{Stealth[length=2.3mm]}}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"


# ---------------------------------------------------------------- schéma d'ensemble (tailles et distances non respectées)
SCH = [(0.8, 0.07), (1.55, 0.11), (2.3, 0.12), (3.05, 0.09), (4.3, 0.4), (5.4, 0.33), (6.4, 0.2), (7.15, 0.19)]


def systeme(numeros=False, noms=True, groupes=True, legende=True):
    s = soleil_bord(0.3, 1.2, 0.42) + lab(0.0, -0.5, "Soleil", "legO", "north")
    for k, ((x, r), (n, *_)) in enumerate(zip(SCH, PLANETES)):
        s += astre(x, 0.0, r, P[n]["col"], anneau=(n == "Saturne"))
        haut = k % 2 == 0
        if numeros:
            s += f"\\node[num] at ({x:.3f},{(0.62 if haut else -0.62):.3f}) {{{k + 1}}};\n"
        elif noms:
            s += lab(x, 0.5 if haut else -0.5, n, "leg", "south" if haut else "north")
    s += points(3.4, -0.12, 3.7, 0.12, 14, 5, "otInk!55", 0.025)
    if noms and not numeros:
        s += "\\draw[rappel] (3.55,0.16) -- (3.55,1.03);\n" + lab(3.55, 1.05, "ceinture d’astéroïdes", "leg", "south")
    if groupes:
        s += "\\draw[otInk!60,line width=0.8pt] (0.6,-1.15) -- (3.25,-1.15);\n\\draw[otInk!60,line width=0.8pt] (3.85,-1.15) -- (7.35,-1.15);\n"
        s += lab(1.9, -1.22, "rocheuses", "legN", "north") + lab(5.6, -1.22, "gazeuses", "legN", "north")
    if legende:
        s += lab(3.3, -1.75, "tailles et distances non respectées", "legG", "north")
    return tikz(s)


FIGURES["c_systeme"] = systeme()
# ---------------------------------------------------------------- tailles à l'échelle : 1 cm pour 60 000 km
KM_CM_T = 65000
TAILLES_X = {"Mercure": 0.9, "Vénus": 1.2, "Terre": 1.5, "Mars": 1.8, "Jupiter": 3.1, "Saturne": 5.2, "Uranus": 6.6, "Neptune": 7.45}


def r_ech(diam, km_cm=KM_CM_T):
    return diam / km_cm / 2


def tailles():
    s = soleil_bord(0.25, r_ech(SOLEIL_D), 1.3) + lab(0.0, 1.35, "Soleil", "legO", "south")
    for k, (n, *_) in enumerate(PLANETES):
        x = TAILLES_X[n]
        r = r_ech(P[n]["diam"])
        s += astre(x, 0.0, r, P[n]["col"])
        if n in ("Mercure", "Terre"):
            yl = 0.95 if n == "Mercure" else 0.52
            xl = x + 0.1 if n == "Mercure" else x
            s += f"\\draw[rappel] ({x:.3f},0.12) -- ({xl:.3f},{yl - 0.02:.3f});\n" + lab(xl, yl, n, "leg", "south")
        elif n in ("Vénus", "Mars"):
            yl = -0.95 if n == "Vénus" else -0.52
            s += f"\\draw[rappel] ({x:.3f},-0.12) -- ({x:.3f},{yl + 0.02:.3f});\n" + lab(x, yl, n, "leg", "north")
        elif n == "Neptune":
            s += lab(x, r + 0.08, n, "leg", "south")
        else:
            s += lab(x, -r - 0.08, n, "leg", "north")
    s += lab(4.0, -1.75, "tailles à l’échelle : $1$ cm pour $65~000$ km\\\\(distances non respectées)", "legG", "north")
    return tikz(s)


FIGURES["c_tailles"] = tailles()
# ---------------------------------------------------------------- distances à l'échelle : 1 ua = 0,24 cm
CM_UA = 0.24


def distances():
    s = f"\\fill[{SOLEIL_C}] (0,0) circle (0.12);\n\\draw[otInk!50,line width=0.5pt] (0,0) -- ({30.5 * CM_UA:.3f},0);\n"
    for n, *_ in PLANETES:
        x = P[n]["ua"] * CM_UA
        s += f"\\fill[{P[n]['col']}] ({x:.3f},0) circle (0.05);\n"
        if P[n]["type"] == "gazeuse":
            haut = n == "Saturne"
            yl = 0.45 if haut else -0.47
            s += f"\\draw[rappel] ({x:.3f},{0.08 if haut else -0.08}) -- ({x:.3f},{yl - 0.02 if haut else yl + 0.02:.3f});\n"
            s += lab(x, yl, f"{n}\\\\${fr(P[n]['ua'], 1)}$ ua", "leg", "south" if haut else "north")
    s += f"\\draw[rappel] (0.24,0.08) -- (0.35,1.7);\n" + lab(0.38, 1.75, "Mercure, Vénus, Terre, Mars :\\\\entre $0{,}4$ et $1{,}5$ ua", "leg", "west")
    s += lab(0.0, -0.2, "Soleil", "legO", "north")
    s += lab(3.7, -1.45, "distances à l’échelle : $1$ ua pour $0{,}24$ cm\\\\(tailles non respectées)", "legG", "north")
    return tikz(s)


FIGURES["c_distances"] = distances()


def ua_fig():
    s = astre(0.0, 0.0, 0.5, SOLEIL_C) + astre(5.0, 0.0, 0.13, P["Terre"]["col"])
    s += "\\draw[otNavy,line width=0.9pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}] (0.55,0) -- (4.82,0);\n"
    s += lab(2.7, 0.08, "$1$ ua $\\approx 150$ millions de km", "legN", "south")
    s += lab(0.0, -0.6, "Soleil", "legO", "north") + lab(5.0, -0.25, "Terre", "legB", "north")
    s += lab(2.6, -1.1, "unité astronomique : distance moyenne Terre – Soleil", "legV", "north")
    return tikz(s)


FIGURES["c_ua"] = ua_fig()


def rotation(points_=None, tourne=False, noms=True):
    """Terre vue de dessus le pôle Nord : éclairée par le Soleil à gauche ; points (angle en degrés, nom)."""
    R = 1.0
    s = f"\\filldraw[fill=blue!30!black!40,draw=otInk!70,line width=0.7pt] (0,0) circle ({R});\n"
    s += f"\\fill[yellow!35] (0,{R:.2f}) arc[start angle=90,end angle=270,radius={R}] -- cycle;\n\\draw[otInk!70,line width=0.7pt] (0,0) circle ({R});\n"
    s += f"\\draw[otInk!50,line width=0.5pt,dashed] (0,{R:.2f}) -- (0,{-R:.2f});\n"
    for yy in (-0.7, -0.25, 0.25, 0.7):
        s += rayon(-2.6, yy, -1.25, yy)
    s += lab(-2.65, 0.0, "lumière\\\\du Soleil", "legO", "east")
    s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.3mm]}}] (0.55,{R + 0.2:.2f}) arc[start angle=60,end angle=120,radius={R + 0.35:.2f}];\n"
    s += lab(0.0, R + 0.42, "sens de rotation", "legN", "south")
    if noms:
        s += lab(-0.5, -R - 0.08, "jour", "legO", "north") + lab(0.5, -R - 0.08, "nuit", "legN", "north")
    for ang, nom in (points_ or []):
        a = math.radians(ang)
        px, py = 0.6 * math.cos(a), 0.6 * math.sin(a)
        s += f"\\filldraw[fill=red!75!black,draw=white,line width=0.5pt] ({px:.3f},{py:.3f}) circle (0.07);\n"
        if math.cos(a) < 0:          # côté jour (clair) : étiquette dans la Terre
            s += lab(px + 0.11, py, nom, "legR", "west")
        else:                        # côté nuit (sombre) : étiquette à l'extérieur, avec un trait de rappel
            s += f"\\draw[rappel] ({px + 0.06:.3f},{py - 0.04:.3f}) -- (1.25,{py - 0.45:.3f});\n" + lab(1.29, py - 0.45, nom, "legB", "west")
    return s


FIGURES["c_rotation"] = tikz(rotation(), lab(0.0, -1.55, "la Terre tourne sur elle-même en $24$ h :\\\\la moitié éclairée vit le jour, l’autre la nuit", "legV", "north"))


def orbite(R=1.5, cor_lune=False):
    s = astre(0.0, 0.0, 0.32, SOLEIL_C) + f"\\draw[otInk!50,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    s += astre(R * math.cos(math.radians(-30)), R * math.sin(math.radians(-30)), 0.12, P["Terre"]["col"])
    s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.3mm]}}] ({R + 0.2:.3f},0) arc[start angle=0,end angle=40,radius={R + 0.2:.3f}];\n"
    s += lab(0.0, -0.4, "Soleil", "legO", "north") + lab(R * math.cos(math.radians(-30)) + 0.15, R * math.sin(math.radians(-30)) - 0.05, "Terre", "legB", "west")
    return s


FIGURES["c_revolution"] = tikz(orbite(), lab(0.0, -1.85, "la Terre tourne autour du Soleil en $365$ jours\\\\et $6$ heures environ : c’est une année", "legV", "north"))


def lune_orbite(distance=True, angle=35):
    R = 1.4
    s = astre(0.0, 0.0, 0.32, P["Terre"]["col"]) + f"\\draw[otInk!50,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    a = math.radians(angle)
    s += astre(R * math.cos(a), R * math.sin(a), 0.11, "otInk!25")
    s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.3mm]}}] ({R + 0.2:.3f},{-0.1:.3f}) arc[start angle=-4,end angle=25,radius={R + 0.2:.3f}];\n"
    s += lab(0.0, -0.42, "Terre", "legB", "north") + lab(R * math.cos(a) + 0.15, R * math.sin(a) + 0.08, "Lune", "leg", "west")
    if distance:
        s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (0.3,0.21) -- ({R * math.cos(a) - 0.1:.3f},{R * math.sin(a) - 0.07:.3f});\n"
    return s


FIGURES["c_lune"] = tikz(lune_orbite(), lab(0.0, -1.95, "la Lune tourne autour de la Terre en $27$ jours environ ;\\\\distance Terre – Lune : environ $384~000$ km\\\\(tailles et distances non respectées)", "legV", "north"))


def comete(x, y, queue=True, ang_soleil=180.0, L=1.0):
    """Comète en (x, y) ; la queue est orientée à l'opposé du Soleil (direction ang_soleil vue depuis la comète)."""
    s = ""
    if queue:
        a = math.radians(ang_soleil + 180)
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux
        s += (f"\\fill[cyan!12] ({x + 0.06 * vx:.3f},{y + 0.06 * vy:.3f}) -- ({x + L * ux + 0.22 * vx:.3f},{y + L * uy + 0.22 * vy:.3f}) -- "
              f"({x + L * ux - 0.22 * vx:.3f},{y + L * uy - 0.22 * vy:.3f}) -- ({x - 0.06 * vx:.3f},{y - 0.06 * vy:.3f}) -- cycle;\n")
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.5pt] ({x:.3f},{y:.3f}) circle (0.07);\n"
    return s


def autres():
    s = caillou(0.0, -0.15, 1.3, "otInk!40") + lab(0.0, -0.4, "astéroïde :\\\\petit corps\\\\rocheux", "leg", "north")
    s += astre(2.2, 0.0, 0.25, SOLEIL_C) + comete(2.95, 0.0, True, 180.0, 1.0) + lab(3.2, -0.4, "comète : glace\\\\et poussières ;\\\\queue à l’opposé\\\\du Soleil", "leg", "north")
    s += astre(6.4, 0.0, 0.25, P["Terre"]["col"]) + astre(6.95, 0.25, 0.08, "otInk!25") + f"\\draw[otInk!50,line width=0.5pt,dashed] (6.4,0) circle (0.6);\n"
    s += lab(6.4, -0.7, "satellite\\\\naturel : la Lune", "leg", "north")
    return tikz(s)


FIGURES["c_autres"] = autres()
FIGURES["c_tableau"] = tikz(tableau_fig([["planète", "distance au\\\\Soleil (ua)", "type"]] + [[n, f"${fr(d, 2) if d < 1 else (fr(d, 1) if d != int(d) else int(d))}$", t]
                                                                                       for n, d, _, _, t, _ in PLANETES], [1.9, 2.2, 1.9]))


# ###################################################################### EXERCICES
FIGURES["en1_ordre"] = systeme(numeros=True, groupes=False)
FIGURES["ex1_cor"] = systeme(groupes=True)
FIGURES["ex1_cor2"] = tikz(tableau_fig([["rocheuses", "gazeuses"], ["Mercure", "Jupiter"], ["Vénus", "Saturne"], ["Terre", "Uranus"], ["Mars", "Neptune"]], [2.4, 2.4]))


def objets2():
    s = soleil(0.0, 2.7, 0.35) + lab(0.0, 2.15, "Soleil", "leg", "north")
    s += astre(2.2, 2.7, 0.3, "otInk!25") + "".join(f"\\fill[otInk!45] ({2.2 + dx:.2f},{2.7 + dy:.2f}) circle ({r_});\n" for dx, dy, r_ in ((-0.1, 0.08, 0.05), (0.12, -0.05, 0.04), (0.02, -0.15, 0.03)))
    s += lab(2.2, 2.25, "Lune", "leg", "north")
    s += astre(4.4, 2.7, 0.26, P["Mars"]["col"]) + lab(4.4, 2.3, "Mars", "leg", "north")
    s += astre(0.0, 0.3, 0.42, P["Jupiter"]["col"]) + "".join(f"\\draw[brown!60!black,line width=0.5pt] ({-0.36:.2f},{0.3 + dy:.2f}) -- ({0.36:.2f},{0.3 + dy:.2f});\n" for dy in (-0.15, 0.12))
    s += lab(0.0, -0.2, "Jupiter", "leg", "north")
    s += astre(2.2, 0.3, 0.16, "orange!45") + lab(2.2, -0.0, "Titan", "leg", "north")
    s += comete(4.1, 0.3, True, 180.0, 0.9) + lab(4.4, -0.0, "comète de Halley", "leg", "north")
    return tikz(s)


FIGURES["en2_objets"] = objets2()
FIGURES["ex2_cor"] = tikz(tableau_fig([["objet", "nature"], ["Soleil", "étoile"], ["Lune", "satellite de la Terre"], ["Mars, Jupiter", "planètes"],
                                       ["Titan", "satellite de Saturne"], ["Halley", "comète"]], [2.6, 3.8]))


def reflet():
    s = astre(0.0, 0.0, 0.4, SOLEIL_C) + astre(4.0, 1.0, 0.15, "otInk!25") + astre(4.6, -0.6, 0.22, P["Terre"]["col"])
    s += rayon(0.45, 0.12, 3.8, 0.95)
    s += rayon(4.07, 0.85, 4.5, -0.38)
    s += lab(0.0, -0.5, "Soleil", "legO", "north") + lab(4.2, 1.05, "Lune", "leg", "west") + lab(4.85, -0.6, "Terre", "legB", "west")
    s += lab(2.3, -1.1, "la Lune renvoie la lumière du Soleil", "legV", "north")
    return tikz(s)


FIGURES["ex2_cor2"] = reflet()
FIGURES["en3_jour"] = tikz(rotation([(160, "A"), (-20, "B")], noms=False))
FIGURES["ex3_cor"] = tikz(rotation([(160, "A"), (-20, "B")]))
FIGURES["ex3_cor2"] = tikz(rotation([(-20, "A"), (160, "B")]), lab(0.0, -1.55, "$12$ h plus tard, la Terre a fait un demi-tour :\\\\A est passé du côté de la nuit", "legV", "north"))
UA4 = [("Mars", 1.5), ("Jupiter", 5.2), ("Saturne", 9.5), ("Neptune", 30)]


def ligne_ua(k=0.23):
    """Distances au Soleil à l'échelle (1 ua pour 0,23 cm) ; étiquettes au-dessus et au-dessous sans croiser les rappels."""
    s = f"\\fill[{SOLEIL_C}] (0,0) circle (0.12);\n\\draw[otInk!50,line width=0.5pt] (0,0) -- ({30.5 * k:.3f},0);\n" + lab(0.0, 0.2, "Soleil", "legO", "south")
    x = k
    s += f"\\fill[{P['Terre']['col']}] ({x:.3f},0) circle (0.05);\n\\draw[rappel] ({x:.3f},0.08) -- (0.75,0.48);\n" + lab(0.78, 0.5, "Terre\\\\$1$ ua", "legB", "west")
    pos = {"Mars": (0.1, -0.45, "north"), "Jupiter": (1.2, -0.45, "north"), "Saturne": (9.5 * k, 0.45, "south"), "Neptune": (30 * k, -0.45, "north")}
    for n, d in UA4:
        x = d * k
        xl, yl, anc = pos[n]
        if n == "Jupiter":
            xl = x
        s += f"\\fill[{P[n]['col']}] ({x:.3f},0) circle (0.05);\n"
        s += f"\\draw[rappel] ({x:.3f},{0.08 if yl > 0 else -0.08:.3f}) -- ({xl:.3f},{yl:.3f});\n"
        s += lab(xl, yl + (0.02 if yl > 0 else -0.02), f"{n}\\\\${fr(d, 1) if d != int(d) else int(d)}$ ua", "leg", anc)
    return tikz(s)


FIGURES["en4_ua"] = ligne_ua()
FIGURES["ex4_cor"] = tikz(tableau_fig([["planète", "distance\\\\(ua)", "distance\\\\(millions de km)"]] +
                                      [[n, f"${fr(d, 1) if d != int(d) else int(d)}$", f"${fr(d, 1) if d != int(d) else int(d)} \\times 150 = {nb(d * UA_KM)}$"] for n, d in UA4],
                                      [1.7, 1.6, 3.6]))
FIGURES["ex4_cor2"] = tikz(tableau_fig([["", "distance au Soleil"], ["Terre", "$1$ ua"], ["Neptune", "$30$ ua"], ["Neptune / Terre", "$30 \\div 1 = 30$ fois plus loin"]], [3.0, 4.3]))
REV5 = [("Mercure", 88), ("Vénus", 225), ("Terre", 365), ("Mars", 687)]


def barres_rev(k=0.0075):
    s = ""
    for i, (n, j) in enumerate(REV5):
        y = -0.7 * i
        s += lab(-0.12, y, n, "leg", "east")
        s += f"\\filldraw[fill={P[n]['col']},draw=otInk!60,line width=0.5pt] (0,{y - 0.18:.2f}) rectangle ({j * k:.3f},{y + 0.18:.2f});\n"
        s += lab(j * k + 0.1, y, f"${j}$ jours", "leg", "west")
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0.35) -- (0,{-0.7 * 3 - 0.35:.2f});\n"
    s += lab(2.5, -0.7 * 3 - 0.5, "durée d’un tour autour du Soleil (une « année »)", "legN", "north")
    return tikz(s)


FIGURES["en5_annees"] = barres_rev()
FIGURES["ex5_cor"] = tikz(tableau_fig([["planète", "distance\\\\(ua)", "année\\\\(jours)"]] + [[n, f"${fr(P[n]['ua'], 2) if P[n]['ua'] < 1 else fr(P[n]['ua'], 1).replace('{,}0', '') if P[n]['ua'] != 1 else '1'}$", f"${j}$"] for n, j in REV5],
                                      [1.9, 2.1, 2.1]), lab(3.05, -3.8, "plus la planète est loin du Soleil,\\\\plus son année est longue", "legV", "north"))
FIGURES["ex5_cor2"] = tikz(tableau_fig([["calcul", "résultat"], ["$365 \\div 88$", "$\\approx 4{,}1$ : environ\\\\$4$ années de Mercure"],
                                         ["$687 \\div 365$", "$\\approx 1{,}9$ année\\\\terrestre pour Mars"]], [2.2, 3.6]))
D6 = {"Terre": 12700, "Lune": 3500, "Jupiter": 140000, "Soleil": 1400000}


def tailles6(km_cm=60000):
    s = soleil_bord(0.25, r_ech(D6["Soleil"], km_cm), 1.4) + lab(0.0, 1.45, "Soleil", "legO", "south")
    s += astre(1.0, 0.0, r_ech(D6["Terre"], km_cm), P["Terre"]["col"]) + f"\\draw[rappel] (1.0,0.13) -- (1.0,0.55);\n" + lab(1.0, 0.57, "Terre", "legB", "south")
    s += astre(1.55, 0.0, r_ech(D6["Lune"], km_cm), "otInk!30") + f"\\draw[rappel] (1.55,-0.06) -- (1.55,-0.55);\n" + lab(1.55, -0.57, "Lune", "leg", "north")
    s += astre(3.2, 0.0, r_ech(D6["Jupiter"], km_cm), P["Jupiter"]["col"]) + lab(3.2, -1.3, "Jupiter", "leg", "north")
    s += lab(2.1, -1.85, "à l’échelle : $1$ cm pour $60~000$ km", "legG", "north")
    return tikz(s)


FIGURES["en6_tailles"] = tailles6()
FIGURES["ex6_cor"] = tikz(tableau_fig([["comparaison", "calcul", "résultat"], ["Jupiter / Terre", "$140~000 \\div 12~700$", "$\\approx 11$"],
                                       ["Soleil / Terre", "$1~400~000 \\div 12~700$", "$\\approx 110$"], ["Terre / Lune", "$12~700 \\div 3~500$", "$\\approx 3{,}6$"]],
                                      [2.4, 3.7, 1.7]))
FIGURES["ex6_cor2"] = tikz(tableau_fig([["dans la maquette", "diamètre"], ["Terre", "$1$ cm"], ["Lune", "$1 \\div 3{,}6 \\approx 0{,}3$ cm"], ["Jupiter", "$11$ cm"],
                                         ["Soleil", "$110$ cm $= 1{,}1$ m"]], [3.1, 3.6]))
COULOIR = 25
MAQ7 = [(n, P[n]["ua"]) for n, *_ in PLANETES]


def couloir(cor=False, k=0.22):
    """Couloir de 25 m (1 m de maquette pour 1 ua) ; échelle du dessin : 1 m = 0,22 cm."""
    s = f"\\fill[otInk!6] (0,-0.25) rectangle ({COULOIR * k:.3f},0.25);\n\\draw[otInk!70,line width=0.8pt] (0,-0.25) rectangle ({COULOIR * k:.3f},0.25);\n"
    for m in range(0, COULOIR + 1, 5):
        s += f"\\draw[otInk!70,line width=0.5pt] ({m * k:.3f},-0.25) -- ({m * k:.3f},-0.35);\n\\node[legP,anchor=north] at ({m * k:.3f},-0.37) {{{m} m}};\n"
    s += f"\\fill[{SOLEIL_C}] (0.05,0) circle (0.1);\n" + lab(0.0, 0.3, "Soleil", "legO", "south west")
    if cor:
        haut = {"Jupiter": 0.57, "Saturne": 1.27, "Uranus": 0.57}
        for n, d in MAQ7:
            x = d * k
            if d <= COULOIR:
                s += f"\\fill[{P[n]['col']}] ({x:.3f},0) circle (0.05);\n"
                if n in haut:
                    s += f"\\draw[rappel] ({x:.3f},0.07) -- ({x:.3f},{haut[n] - 0.02:.3f});\n" + lab(x, haut[n], f"{n}\\\\${fr(d, 1)}$ m", "leg", "south")
            else:
                s += f"\\draw[red!70!black,line width=0.8pt,-{{Stealth[length=2mm]}}] ({COULOIR * k + 0.05:.3f},0) -- ({COULOIR * k + 0.55:.3f},0);\n"
                s += lab(COULOIR * k + 0.6, 0.0, f"{n} :\\\\${fr(d, 1)}$ m", "legR", "west")
        s += lab(2.75, -0.85, "Mercure, Vénus, Terre et Mars : entre $0{,}4$ et $1{,}5$ m", "leg", "north")
    return tikz(s)


FIGURES["en7_maquette"] = couloir()
FIGURES["ex7_cor"] = couloir(True)
FIGURES["ex7_cor2"] = tikz(tableau_fig([["", "maquette", "réalité"], ["Terre – Soleil", "$1$ m", "$150$\\\\millions de km"], ["Jupiter – Soleil", "$5{,}2$ m", "$5{,}2 \\times 150 = 780$\\\\millions de km"],
                                         ["Mars – Jupiter", "$5{,}2 - 1{,}5$\\\\$= 3{,}7$ m", "$3{,}7 \\times 150 = 555$\\\\millions de km"]], [2.5, 2.0, 3.1]))
FIGURES["en8_lune"] = tikz(lune_orbite(True, 35), lab(0.0, -1.95, "tailles et distances non respectées", "legG", "north"))
FIGURES["ex8_cor"] = tikz(tableau_fig([["calcul", "résultat"], ["$365 \\div 27$", "$\\approx 13{,}5$ : environ\\\\$13$ tours par an"],
                                        ["$150~000~000 \\div 384~000$", "$\\approx 390$ fois\\\\plus loin"]], [4.1, 2.9]))
FIGURES["ex8_cor2"] = reflet()
MARS9 = {"ua": 1.5, "diam": 6800, "rev": 687, "jour": "$24$ h $37$ min", "sat": 2}


def fiche_mars():
    s = astre(0.0, 0.0, 0.5, P["Mars"]["col"]) + "".join(f"\\fill[red!40!black!50] ({dx:.2f},{dy:.2f}) circle ({r_});\n" for dx, dy, r_ in ((-0.15, 0.15, 0.06), (0.18, -0.12, 0.07), (0.04, 0.27, 0.04)))
    s += lab(0.0, -0.6, "Mars", "legR", "north")
    s += tableau_fig([["distance au Soleil", "$1{,}5$ ua"], ["diamètre", "$6~800$ km"], ["tour du Soleil", "$687$ jours"],
                      ["tour sur elle-même", MARS9["jour"]], ["satellites", "$2$ (Phobos\\\\et Déimos)"], ["sol", "rocheux"]], [3.5, 2.5], 0.8, 1.6, entete=False)
    return tikz(s)


FIGURES["en9_mars"] = fiche_mars()
FIGURES["ex9_cor"] = tikz(tableau_fig([["question", "calcul", "résultat"], ["distance en km", "$1{,}5 \\times 150$", "$225$ millions\\\\de km"],
                                        ["diamètre / Terre", "$6~800 \\div 12~700$", "$\\approx 0{,}54$ : environ\\\\la moitié"],
                                        ["année de Mars", "$687 \\div 365$", "$\\approx 1{,}9$ année\\\\terrestre"]], [2.8, 2.7, 2.7]))
FIGURES["ex9_cor2"] = tikz(astre(0.0, 0.0, r_ech(12700, 12000), P["Terre"]["col"]), lab(0.0, -0.65, "Terre", "legB", "north"),
                           astre(2.0, 0.0, r_ech(6800, 12000), P["Mars"]["col"]), lab(2.0, -0.65, "Mars", "legR", "north"),
                           lab(1.0, -1.15, "à l’échelle : Mars a un diamètre\\\\environ deux fois plus petit", "legV", "north"))


A10, B10 = 2.9, 1.4
C10 = (A10 ** 2 - B10 ** 2) ** 0.5          # le Soleil est à un foyer de l'ellipse
T10 = (20, -90, 150)                         # positions 1, 2, 3 (angle sur l'ellipse, en degrés)


def comete10(cor=False):
    s = astre(0.0, 0.0, 0.25, SOLEIL_C) + f"\\draw[otInk!50,line width=0.6pt,dashed] ({C10:.3f},0) ellipse ({A10} and {B10});\n"
    for i, tdeg in enumerate(T10):
        x, y = C10 + A10 * math.cos(math.radians(tdeg)), B10 * math.sin(math.radians(tdeg))
        d = (x * x + y * y) ** 0.5
        L = 0.9 if d < 1.0 else (0.45 if d < 3.0 else 0)
        ang = math.degrees(math.atan2(-y, -x))
        s += comete(x, y, cor and L > 0, ang, L if L else 0.5)
        s += f"\\node[num] at ({x + (0.32 if x > 1 else -0.32):.2f},{y + (0.3 if y >= 0 else -0.3):.2f}) {{{i + 1}}};\n"
    s += lab(0.32, 0.22, "Soleil", "legO", "west")
    if cor:
        s += lab(2.5, -1.9, "près du Soleil, la glace se transforme en gaz :\\\\une queue apparaît, à l’opposé du Soleil", "legV", "north")
    return tikz(s)


FIGURES["en10_comete"] = comete10()
FIGURES["ex10_cor"] = comete10(True)
FIGURES["ex10_cor2"] = tikz(tableau_fig([["passages\\\\de Halley", "calcul"], ["$1910$ et $1986$", "$1986 - 1910 = 76$ ans"],
                                         ["prochain passage", "$1986 + 76 = 2062$\\\\(annoncé pour $2061$)"]], [3.0, 3.7]))
