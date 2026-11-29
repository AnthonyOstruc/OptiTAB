# -*- coding: utf-8 -*-
"""Figures de la notion « Dissolution, solubilité et miscibilité » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : solubilités à 20 °C (sucre 2 000 g/L, sel 360 g/L, bicarbonate de soude 96 g/L) définies une fois et relues par verif_552.py ; ce qui dépasse la solubilité reste au fond (épaisseur du dépôt proportionnelle à la masse non dissoute) ; la masse se conserve lors d'une dissolution ; liquides non miscibles rangés du moins « lourd » (en haut) au plus « lourd » ; dans un bain-marie, le bol trempe dans l'eau chaude.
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


# ###################################################################### PROPRE AU CHAPITRE (dissolution, solubilité, miscibilité, 5e)
SIROP_C, VINAIGRE_C, CAFE_C, CHOCO_C, SOUPE_C = "green!35", "orange!14", "brown!60", "brown!65!black", "orange!35"
WHITE_C, PETROLE_C, MER_C, SABLE_C = "otInk!5", "brown!40!black!85", "cyan!30", "brown!45!yellow!55"
SOLU = {"sucre": 2000, "sel": 360, "bicarbonate": 96}          # g/L dans l'eau à 20 °C
SOL_SEL = SOLU["sel"]
M_ML = {"eau": 1.0, "huile": 0.92, "white-spirit": 0.8, "pétrole": 0.85, "eau de mer": 1.03}


def depot_h(m):
    """Épaisseur dessinée d'un dépôt de m grammes de sel (0,012 cm par gramme)."""
    return 0.012 * m


def bech_sel(x, y, m, v_ml=100, w=0.8, h=1.0, niv=0.75, graine=1):
    """Bécher de v_ml d'eau où l'on a mis m g de sel : ce qui dépasse la solubilité reste au fond."""
    reste = max(0.0, m - SOL_SEL * v_ml / 1000)
    xl, xr = x - w / 2 + 0.03, x + w / 2 - 0.03
    s = f"\\fill[{EAU_C}] ({xl:.3f},{y + 0.03:.3f}) rectangle ({xr:.3f},{y + niv:.3f});\n" + surface(xl, xr, y + niv)
    if reste > 0:
        d = depot_h(reste)
        s += f"\\fill[otInk!8] ({xl:.3f},{y + 0.03:.3f}) rectangle ({xr:.3f},{y + 0.03 + d:.3f});\n"
        s += cristaux(xl + 0.04, y + 0.06, xr - 0.04, y + 0.03 + d, int(8 + 3 * reste), graine)
    return s + becher2(x, y, 0, EAU_C, w, h)


def pesee(x, aff, dissous=False, graine=5):
    """Balance : bécher d'eau et coupelle de sucre (avant) ou eau sucrée et coupelle vide (après)."""
    s = balance2(x, 0.0, aff)
    s += becher2(x - 0.4, 0.88, 0.5 + (0.04 if dissous else 0.0), EAU_C, 0.7, 0.8)
    s += f"\\begin{{scope}}[shift={{({x + 0.45:.2f},1.0)}},scale=0.55]\n" + coupelle2(0, 0, residu=not dissous, graine=graine, n=18) + "\\end{scope}\n"
    return s


def bol(x, y, fill, larg=1.2, prof=0.55, niv=0.4, dessous=None):
    """Bol vu de face (fond arrondi), rempli jusqu'à niv ; dessous = (hauteur, couleur) d'une couche inférieure."""
    a = larg / 2
    s = f"\\begin{{scope}}\n\\clip ({x - a:.3f},{y + prof:.3f}) arc[start angle=180,end angle=360,x radius={a:.3f},y radius={prof:.3f}] -- cycle;\n"
    s += f"\\fill[{fill}] ({x - a:.3f},{y - 0.1:.3f}) rectangle ({x + a:.3f},{y + niv:.3f});\n"
    if dessous:
        s += f"\\fill[{dessous[1]}] ({x - a:.3f},{y - 0.1:.3f}) rectangle ({x + a:.3f},{y + dessous[0]:.3f});\n"
        s += f"\\draw[otInk!45,line width=0.5pt] ({x - a:.3f},{y + dessous[0]:.3f}) -- ({x + a:.3f},{y + dessous[0]:.3f});\n"
    s += f"\\draw[otInk!45,line width=0.5pt] ({x - a:.3f},{y + niv:.3f}) -- ({x + a:.3f},{y + niv:.3f});\n\\end{{scope}}\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - a:.3f},{y + prof:.3f}) arc[start angle=180,end angle=360,x radius={a:.3f},y radius={prof:.3f}];\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - a - 0.05:.3f},{y + prof:.3f}) -- ({x + a + 0.05:.3f},{y + prof:.3f});\n"
    return s


# ###################################################################### COURS
def vocabulaire():
    s = becher2(0.0, 0.0, 0.7, EAU_C, 1.0, 1.15) + lab(0.0, -0.12, "eau :\\\\le solvant", "leg", "north")
    s += lab(0.95, 0.55, "$+$", "legN", "center")
    s += cuillere(1.55, 0.55) + lab(1.85, -0.12, "sucre :\\\\le soluté", "leg", "north")
    s += fleche(2.75, 0.55, 3.6, 0.55, "flN") + lab(3.18, 0.47, "on agite", "legN", "north")
    s += becher2(4.4, 0.0, 0.72, EAU_C, 1.0, 1.15) + lab(4.4, -0.12, "eau sucrée :\\\\la solution", "leg", "north")
    s += lab(2.2, -1.0, "le soluté se dissout dans le solvant :\\\\on obtient une solution", "legV", "north")
    return tikz(s)


FIGURES["c_vocabulaire"] = vocabulaire()
M_AVANT = 215
FIGURES["c_masse"] = tikz(pesee(0.0, f"${M_AVANT}$ g"), lab(0.0, -0.12, "avant : eau et sucre\\\\à côté", "leg", "north"),
                          pesee(3.3, f"${M_AVANT}$ g", True), lab(3.3, -0.12, "après : le sucre\\\\est dissous", "leg", "north"),
                          lab(1.65, -1.0, "la masse se conserve lors d’une dissolution", "legV", "north"))
SAT_C = [(40, "$40$ g : tout\\\\se dissout"), (72, "$72$ g : la solution\\\\est saturée"), (90, "$90$ g : $18$ g\\\\restent au fond")]


def saturation_c():
    s = ""
    for k, (m, t) in enumerate(SAT_C):
        x = 2.8 * k
        s += bech_sel(x, 0.0, m, 200, 1.0, 1.2, 0.9, graine=k + 3) + lab(x, -0.12, t, "leg", "north")
    s += lab(2.8, -1.05, "dans $200$ mL d’eau à $20$ °C, on peut\\\\dissoudre au plus $72$ g de sel", "legV", "north")
    return tikz(s)


FIGURES["c_saturation"] = saturation_c()


def barres(donnees, k=0.002, legende=True):
    s = ""
    n = len(donnees)
    for i, (nom, v, txt) in enumerate(donnees):
        y = -0.85 * i
        s += lab(-0.12, y, nom, "leg", "east")
        if v > 0:
            s += f"\\filldraw[fill=otNavy!30,draw=otNavy,line width=0.5pt] (0,{y - 0.2:.2f}) rectangle ({v * k:.3f},{y + 0.2:.2f});\n"
        s += lab(v * k + 0.1, y, txt, "leg", "west")
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0.4) -- (0,{-0.85 * (n - 1) - 0.4:.2f});\n"
    if legende:
        s += lab(1.6, -0.85 * (n - 1) - 0.55, "masse maximale que l’on peut dissoudre\\\\dans $1$ L d’eau à $20$ °C", "legV", "north")
    return tikz(s)


FIGURES["c_solubilite"] = barres([("sucre", 2000, "$2~000$ g/L"), ("sel", 360, "$360$ g/L"), ("bicarbonate\\\\de soude", 96, "$96$ g/L"),
                                   ("sable", 0, "insoluble")])


def vitesse_c():
    s = becher2(0.0, 0.0, 0.75, EAU_C, 1.0, 1.15) + morceau(-0.15, 0.04, 0.26)
    s += becher2(3.0, 0.0, 0.75, EAU_C, 1.0, 1.15) + morceau(2.95, 0.04, 0.14) + cristaux(2.7, 0.08, 3.3, 0.3, 8, 7, 0.022)
    s += "\\draw[agit] (2.79,0.62) arc[start angle=160,end angle=20,x radius=0.22,y radius=0.1];\n"
    s += thermometre(3.32, 0.12, 1.25, 0.55)
    s += lab(0.0, -0.12, "eau froide,\\\\sans agiter :\\\\lent", "leg", "north") + lab(3.0, -0.12, "eau chaude,\\\\en agitant :\\\\plus rapide", "leg", "north")
    s += lab(1.5, -1.45, "chauffer, agiter, écraser en poudre :\\\\le sucre se dissout plus vite", "legV", "north")
    return tikz(s)


FIGURES["c_vitesse"] = vitesse_c()


def poele(x, y, fond="yellow!55", morceaux=True, coul_m="yellow!70!orange"):
    s = plaque(x, y, 1.5)
    s += f"\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.7pt] ({x - 0.65:.2f},{y:.2f}) rectangle ({x + 0.65:.2f},{y + 0.14:.2f});\n"
    s += f"\\draw[black!75,line width=3pt,line cap=round] ({x + 0.67:.2f},{y + 0.1:.2f}) -- ({x + 1.3:.2f},{y + 0.22:.2f});\n"
    s += f"\\fill[{fond}] ({x:.2f},{y + 0.17:.2f}) ellipse (0.45 and 0.05);\n"
    if morceaux:
        s += f"\\filldraw[fill={coul_m},draw=otInk!60,line width=0.4pt,rounded corners=1pt] ({x - 0.15:.2f},{y + 0.17:.2f}) rectangle ({x + 0.15:.2f},{y + 0.34:.2f});\n"
    return s


FIGURES["c_dissolution_fusion"] = tikz(becher2(0.0, 0.0, 0.75, EAU_C, 1.0, 1.15), morceau(-0.1, 0.04, 0.2), cristaux(-0.38, 0.08, 0.38, 0.45, 10, 9, 0.022),
                                       lab(0.0, -0.12, "dissolution : le sucre\\\\se mélange à l’eau,\\\\sans chauffer", "leg", "north"),
                                       poele(3.5, 0.3, CHOCO_C, coul_m="brown!80!black"), lab(3.5, -0.12, "fusion : le chocolat\\\\devient liquide quand\\\\on le chauffe", "leg", "north"))


def miscible_c():
    s = tube_v(0.0, 0.0, [(1.3, "cyan!14")]) + lab(0.0, -0.12, "eau + alcool :\\\\une seule phase", "leg", "north")
    s += tube_v(2.6, 0.0, [(0.65, EAU_C), (0.65, HUILE_C)]) + lab(2.6, -0.12, "eau + huile :\\\\deux phases", "leg", "north")
    s += rep(2.75, 1.0, 3.3, 1.2, "huile", "west") + rep(2.75, 0.4, 3.3, 0.4, "eau", "west")
    s += lab(0.0, 2.15, "miscibles", "legB", "south") + lab(2.6, 2.15, "non miscibles", "legO", "south")
    return tikz(s)


FIGURES["c_miscible"] = miscible_c()
FIGURES["c_couches"] = tikz(tube_v(0.0, 0.0, [(0.7, EAU_C), (0.6, HUILE_C)]), rep(0.15, 1.0, 0.7, 1.15, "huile", "west"), rep(0.15, 0.4, 0.7, 0.4, "eau", "west"),
                            tableau_fig([["$1$ mL de…", "masse"], ["huile", f"${fr(M_ML['huile'], 2)}$ g"], ["eau", "$1$ g"]], [1.9, 1.3], 2.0, 1.75),
                            lab(1.6, -0.35, "le liquide le moins « lourd »\\\\(pour un même volume) est au-dessus", "legV", "north"))


# ###################################################################### EXERCICES
def scene_sel(labels=True):
    s = casserole(0.0, 0.0, larg=1.6, haut=0.9, eau=0.65) + cuillere(2.3, 1.2, sens=1)
    if labels:
        s += lab(0.0, -0.45, "$1$ L d’eau", "leg", "north") + lab(2.65, 0.9, "$10$ g de sel", "leg", "north")
    return tikz(s)


FIGURES["en1_sel"] = scene_sel()


def boites(noms, larg=1.75, gap=0.55, signes=("$+$", "$\\to$")):
    s = ""
    for k, (n, c) in enumerate(noms):
        x = k * (larg + gap)
        s += f"\\filldraw[fill={c}!6,draw={c},line width=0.8pt,rounded corners=4pt] ({x:.2f},0) rectangle ({x + larg:.2f},1.0);\n"
        s += lab(x + larg / 2, 0.5, n, "leg", "center")
        if k < len(noms) - 1:
            s += lab(x + larg + gap / 2, 0.5, signes[k], "legN", "center")
    return tikz(s)


FIGURES["ex1_cor"] = boites([("sel\\\\(soluté)", "otOrange!85!black"), ("eau\\\\(solvant)", "blue!65!black"), ("eau salée\\\\(solution)", "otNavy")])
FIGURES["ex1_cor2"] = tikz(plaque(0.0, 0.0, 1.8) + coupelle2(0.0, 0.2, True, graine=12), lab(0.0, -0.4, "après évaporation de l’eau :\\\\le sel est toujours là", "leg", "north"))
TUBES2 = [("A", [(1.3, SIROP_C)], "eau +\\\\sirop"), ("B", [(0.65, EAU_C), (0.65, HUILE_C)], "eau +\\\\huile"), ("C", [(1.3, "orange!10")], "eau +\\\\vinaigre"),
          ("D", [(0.65, EAU_C), (0.65, WHITE_C)], "eau +\\\\white-spirit")]
MISC2 = {"A": True, "B": False, "C": True, "D": False}


def tubes2(cor=False):
    s = ""
    for k, (l, couches, nom) in enumerate(TUBES2):
        x = 1.75 * k
        s += tube_v(x, 0.0, couches) + lab(x, -0.12, f"{l} : {nom}", "leg", "north")
        if cor:
            s += lab(x, 2.15, "miscibles" if MISC2[l] else "non\\\\miscibles", "legB" if MISC2[l] else "legO", "south")
    return tikz(s)


FIGURES["en2_tubes"] = tubes2()
FIGURES["ex2_cor"] = tubes2(True)
FIGURES["ex2_cor2"] = tikz(tableau_fig([["$1$ mL de…", "masse"], ["eau", "$1$ g"], ["huile", f"${fr(M_ML['huile'], 2)}$ g"], ["white-spirit", "environ $0{,}8$ g"]], [2.4, 2.4]),
                           lab(2.4, -2.75, "le moins « lourd » se place au-dessus", "legV", "north"))
M3_AVANT, M3_EAU = 250, 230
M3_SUCRE = M3_AVANT - M3_EAU
FIGURES["en3_balance"] = tikz(pesee(0.0, f"${M3_AVANT}$ g"), lab(0.0, -0.12, "avant", "leg", "north"), pesee(3.3, "?", True), lab(3.3, -0.12, "après", "leg", "north"))
FIGURES["ex3_cor"] = tikz(pesee(0.0, f"${M3_AVANT}$ g"), lab(0.0, -0.12, "avant", "leg", "north"), pesee(3.3, f"${M3_AVANT}$ g", True), lab(3.3, -0.12, "après", "leg", "north"),
                          lab(1.65, -0.65, "rien n’entre, rien ne sort : même masse", "legV", "north"))
FIGURES["ex3_cor2"] = tikz(tableau_fig([["", "masse"], ["bécher + eau", f"${M3_EAU}$ g"], ["sucre", f"${M3_AVANT} - {M3_EAU} = {M3_SUCRE}$ g"],
                                         ["total après", f"${M3_AVANT}$ g"]], [2.6, 3.4]))
M4 = [10, 20, 30, 40, 50]
MAX4 = SOL_SEL * 100 / 1000


def saturation4(cor=False):
    s = ""
    for k, m in enumerate(M4):
        x = 1.35 * k
        s += bech_sel(x, 0.0, m, 100, 0.85, 1.05, 0.78, graine=40 + k) + lab(x, -0.12, f"${m}$ g", "leg", "north")
    if cor:
        s += f"\\draw[blue!65!black,line width=0.8pt] (-0.45,1.25) -- (3.15,1.25);\n\\draw[otOrange!85!black,line width=0.8pt] (3.6,1.25) -- (5.85,1.25);\n"
        s += lab(1.35, 1.32, "tout est dissous", "legB", "south") + lab(4.72, 1.32, "saturées", "legO", "south")
    return tikz(s)


FIGURES["en4_saturation"] = saturation4()
FIGURES["ex4_cor"] = saturation4(True)
FIGURES["ex4_cor2"] = tikz(tableau_fig([["sel ajouté", "dissous", "au fond"], ["$40$ g", f"${fmt(MAX4)}$ g", f"$40 - {fmt(MAX4)} = {fmt(40 - MAX4)}$ g"],
                                         ["$50$ g", f"${fmt(MAX4)}$ g", f"$50 - {fmt(MAX4)} = {fmt(50 - MAX4)}$ g"]], [1.9, 1.6, 3.1]))
DON5 = [("sucre", 2000, "$2~000$ g/L"), ("sel", 360, "$360$ g/L"), ("bicarbonate\\\\de soude", 96, "$96$ g/L"), ("calcaire", 0, "presque $0$")]
FIGURES["en5_barres"] = barres(DON5)
V5_SEL, V5_SUCRE, M5_BIC = 0.5, 0.25, 100
FIGURES["ex5_cor"] = tikz(tableau_fig([["", "volume d’eau", "masse maximale"], ["sel", "$0{,}5$ L", f"$360 \\times 0{{,}}5 = {fmt(360 * V5_SEL)}$ g"],
                                        ["sucre", "$0{,}25$ L", f"$2~000 \\times 0{{,}}25 = {fmt(2000 * V5_SUCRE)}$ g"]], [1.4, 2.6, 3.7]))


def bech_bic():
    xl, xr = -0.47, 0.47
    reste = M5_BIC - SOLU["bicarbonate"]
    s = f"\\fill[{EAU_C}] ({xl:.2f},0.03) rectangle ({xr:.2f},0.9);\n" + surface(xl, xr, 0.9)
    s += f"\\fill[otInk!8] ({xl:.2f},0.03) rectangle ({xr:.2f},{0.03 + depot_h(reste) + 0.02:.3f});\n" + cristaux(xl + 0.04, 0.05, xr - 0.04, 0.03 + depot_h(reste) + 0.02, 16, 55, 0.022)
    s += becher2(0.0, 0.0, 0, EAU_C, 1.0, 1.2)
    s += rep(0.3, 0.06, 0.9, 0.06, f"${fmt(reste)}$ g restent au fond", "west") + lab(0.0, -0.12, f"$1$ L d’eau + ${M5_BIC}$ g\\\\de bicarbonate", "leg", "north")
    return tikz(s)


FIGURES["ex5_cor2"] = bech_bic()


def scenes6():
    s = ""
    P = [(0.0, 2.5), (3.0, 2.5), (0.0, 0.0), (3.0, 0.0)]
    # 1 : sucre dans le café
    x, y = P[0]
    s += becher2(x, y, 0.55, CAFE_C, 0.75, 0.75) + morceau(x - 0.12, y + 0.04, 0.18)
    s += f"\\draw[otInk!70,line width=0.8pt] ({x + 0.375:.2f},{y + 0.55:.2f}) arc[start angle=90,end angle=-90,radius=0.17];\n"
    # 2 : beurre dans la poêle
    x, y = P[1]
    s += poele(x - 0.3, y + 0.3, "yellow!60")
    # 3 : sel dans la soupe
    x, y = P[2]
    s += bol(x, y, SOUPE_C) + cuillere(x - 0.05, y + 1.0, 6)
    # 4 : chocolat au bain-marie
    x, y = P[3]
    s += casserole(x, y, larg=1.4, haut=0.75, eau=0.45, manche=0.6) + bol(x, y + 0.35, CHOCO_C, 1.0, 0.45, 0.32)
    for (x, y), t in zip(P, ("1. sucre\\\\dans le café", "2. beurre\\\\dans la poêle", "3. sel\\\\dans la soupe", "4. chocolat\\\\au bain-marie")):
        s += lab(x, y - 0.45 if x == 3.0 else y - 0.15, t, "leg", "north")
    return tikz(s)


FIGURES["en6_situations"] = scenes6()
FIGURES["ex6_cor"] = tikz(tableau_fig([["situation", "phénomène"], ["1. sucre (café)", "dissolution"], ["2. beurre (poêle)", "fusion"], ["3. sel (soupe)", "dissolution"],
                                        ["4. chocolat (bain-marie)", "fusion"]], [4.2, 2.4]))
FIGURES["ex6_cor2"] = tikz(tableau_fig([["", "dissolution", "fusion"], ["substances", "deux (soluté\\\\et solvant)", "une seule"], ["chauffer ?", "non", "oui"],
                                         ["on obtient", "une solution", "un liquide"]], [2.0, 2.4, 2.0]))
M7_PETROLE, V7 = 0.85, 2000


def maree(cor=False):
    s = f"\\fill[{MER_C}] (0,0) rectangle (6.4,1.2);\n\\draw[blue!55!black,line width=0.8pt] (0,1.2) -- (1.35,1.2) (4.65,1.2) -- (6.4,1.2);\n"
    s += f"\\fill[{PETROLE_C}] (1.35,1.15) -- (4.65,1.15) -- (4.65,1.25) -- (1.35,1.25) -- cycle;\n"
    for xb in (1.25, 4.75):
        s += f"\\draw[yellow!50!black,line width=0.8pt] ({xb:.2f},1.2) -- ({xb:.2f},0.85);\n"
        s += f"\\filldraw[fill=yellow!70,draw=yellow!50!black,line width=0.5pt] ({xb:.2f},1.22) ellipse (0.12 and 0.08);\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.7pt] (5.0,1.25) -- (6.1,1.25) -- (5.95,1.0) -- (5.15,1.0) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] (5.35,1.25) rectangle (5.75,1.55);\n"
    s += rep(3.2, 1.25, 3.2, 1.65, "nappe de pétrole", "south") + rep(1.25, 1.3, 0.5, 2.05, "barrage flottant", "south")
    s += lab(3.2, -0.12, "eau de mer", "leg", "north")
    return tikz(s)


FIGURES["en7_maree"] = maree()
FIGURES["ex7_cor"] = tikz(becher2(0.0, 0.0, 0.0, EAU_C, 1.1, 1.3), f"\\fill[{MER_C}] (-0.52,0.03) rectangle (0.52,0.75);\n\\fill[{PETROLE_C}] (-0.52,0.75) rectangle (0.52,0.95);\n",
                          surface(-0.52, 0.52, 0.75), rep(0.3, 0.85, 0.9, 1.05, "pétrole : au-dessus", "west"), rep(0.3, 0.4, 0.9, 0.4, "eau de mer : au-dessous", "west"),
                          lab(0.9, -0.15, "$1$ L de pétrole : $0{,}85$ kg ;\\\\$1$ L d’eau de mer : $1{,}03$ kg", "legV", "north"))
FIGURES["ex7_cor2"] = tikz(tableau_fig([["pétrole", "$1$ L", f"${nb(V7)}$ L"], ["masse", "$0{,}85$ kg", f"${nb(M7_PETROLE * V7)}$ kg"]], [1.8, 1.6, 1.9]),
                           fleche(2.7, 0.3, 4.3, 0.3, "flV"), lab(3.5, 0.35, "$\\times 2~000$", "legV", "south"))
SOL_T = [(0, 1790), (20, 2000), (40, 2380), (60, 2870), (80, 3620), (100, 4870)]


def graphe_sol(extra="", legende=None):
    s = ("\\begin{axis}[otWeb, name=ax, axis lines=left, width=6.6cm, height=5.2cm, xmin=0, xmax=105, ymin=0, ymax=5600, "
         "xtick={0,20,...,100}, ytick={0,1000,...,5000}, yticklabels={$0$,$1~000$,$2~000$,$3~000$,$4~000$,$5~000$}, grid=major, clip=false, "
         "xlabel={température (°C)}, ylabel={solubilité du sucre (g/L)}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    s += f"\\addplot[otNavy,line width=1.2pt,mark=*,mark size=1.8pt] coordinates {{{' '.join(f'({a},{b})' for a, b in SOL_T)}}};\n"
    s += extra + "\\end{axis}\n"
    if legende:
        s += f"\\node[legV,anchor=north] at ([yshift=-4pt]ax.outer south) {{{legende}}};\n"
    return tikz(s)


FIGURES["en8_graphe"] = graphe_sol()
S20, S80 = dict(SOL_T)[20], dict(SOL_T)[80]
FIGURES["ex8_cor"] = graphe_sol("\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:20,0) -- (axis cs:20,2000) -- (axis cs:0,2000);\n"
                                "\\draw[otOrange!85!black,line width=0.8pt,dashed] (axis cs:80,0) -- (axis cs:80,3620) -- (axis cs:0,3620);\n",
                                "à $20$ °C : $2~000$ g/L ; à $80$ °C : $3~620$ g/L")
V8, M8, M8B = 0.25, 500, 800
FIGURES["ex8_cor2"] = tikz(tableau_fig([["", "à $20$ °C", "à $80$ °C"], ["sucre maximal\\\\dans $250$ mL", f"${nb(S20 * V8)}$ g", f"${nb(S80 * V8)}$ g"],
                                         ["$800$ g possibles ?", "non", "oui"]], [2.8, 1.7, 1.7]))


def vinaigrette9():
    s = bol(0.0, 0.0, VINAIGRE_C, 1.3, 0.6, 0.42) + lab(0.0, -0.15, f"$30$ g de vinaigre", "leg", "north")
    s += cuillere(2.2, 0.6, 5) + lab(2.5, -0.15, "$2$ g de sel", "leg", "north")
    s += bouteille(4.7, 0.0, 0.8, HUILE_C, h=1.5, w=0.7) + lab(4.7, -0.15, "$60$ g d’huile", "leg", "north")
    return tikz(s)


FIGURES["en9_vinaigrette"] = vinaigrette9()
FIGURES["ex9_cor"] = tikz(tube_v(0.0, 0.0, [(1.2, "orange!10")]), lab(0.0, -0.12, "sel + vinaigre :\\\\dissous", "leg", "north"),
                          tube_v(2.6, 0.0, [(1.2, HUILE_C)], depot=0.12, graine=91), lab(2.6, -0.12, "sel + huile :\\\\reste au fond", "leg", "north"),
                          rep(2.75, 0.1, 3.3, 0.35, "sel non\\\\dissous", "west"))
FIGURES["ex9_cor2"] = tikz(bol(0.0, 0.0, HUILE_C, 1.5, 0.7, 0.55, (0.3, VINAIGRE_C)),
                           rep(0.45, 0.42, 1.2, 0.75, "huile", "west"), rep(0.25, 0.12, 1.2, 0.2, "vinaigre salé", "west"),
                           lab(0.4, -0.15, "au repos, l’huile remonte", "legV", "north"))
V10, C10 = 60, 35


def aquarium(niv=1.45, cor=False):
    s = f"\\fill[{SABLE_C}] (0.05,0.05) rectangle (2.95,0.2);\n"
    s += f"\\fill[cyan!22] (0.05,0.2) rectangle (2.95,{niv:.2f});\n" + surface(0.05, 2.95, niv, "blue!55!black")
    s += "\\filldraw[fill=orange!70,draw=orange!50!black,line width=0.5pt] (1.2,0.8) ellipse (0.28 and 0.14);\n"
    s += "\\filldraw[fill=orange!70,draw=orange!50!black,line width=0.5pt] (0.95,0.8) -- (0.75,0.95) -- (0.75,0.65) -- cycle;\n\\fill[black] (1.37,0.83) circle (0.025);\n"
    s += "\\draw[green!45!black,line width=1.2pt] (2.4,0.2) .. controls (2.3,0.5) and (2.5,0.7) .. (2.4,1.0);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (0,1.8) -- (0,0) -- (3.0,0) -- (3.0,1.8);\n"
    if cor:
        s += "\\draw[otInk!55,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (0.05,1.45) -- (2.95,1.45);\n"
        for xx in (0.6, 1.5, 2.4):
            s += f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({xx:.2f},{niv + 0.1:.2f}) .. controls ({xx + 0.1:.2f},{niv + 0.25:.2f}) and ({xx - 0.1:.2f},{niv + 0.35:.2f}) .. ({xx:.2f},{niv + 0.5:.2f});\n"
        s += rep(2.95, 1.45, 3.4, 1.6, "niveau de départ", "west") + lab(3.15, 0.9, "l’eau s’évapore,\\\\le sel reste", "legR", "west")
    return s


FIGURES["en10_aquarium"] = tikz(aquarium(), lab(1.5, -0.12, f"aquarium de ${V10}$ L", "leg", "north"))
FIGURES["ex10_cor"] = tikz(tableau_fig([["eau douce", "$1$ L", f"${V10}$ L"], ["sel", f"${C10}$ g", f"${nb(C10 * V10)}$ g"]], [2.0, 1.4, 1.8]),
                           fleche(2.8, 0.3, 4.2, 0.3, "flV"), lab(3.5, 0.35, f"$\\times {V10}$", "legV", "south"),
                           lab(2.6, -1.45, f"${nb(C10 * V10)}$ g $= 2{{,}}1$ kg", "legV", "north"))
FIGURES["ex10_cor2"] = tikz(aquarium(1.2, True), lab(1.5, -0.12, "on complète avec de l’eau douce", "legB", "north"))
