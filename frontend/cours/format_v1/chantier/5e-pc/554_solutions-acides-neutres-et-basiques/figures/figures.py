# -*- coding: utf-8 -*-
"""Figures de la notion « Solutions acides, neutres et basiques » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : échelle de pH de 0 à 14 (acide < 7, neutre = 7, basique > 7) aux couleurs du papier pH ; valeurs de pH placées à l'échelle ; la dilution rapproche le pH de 7 sans le dépasser ; sonde du pH-mètre plongée dans la solution ; pictogrammes du SGH simplifiés (corrosif, irritant) ; aucune notion d'ion.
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


# ###################################################################### PROPRE AU CHAPITRE (solutions acides, neutres et basiques, 5e)
PH_COL = ["red!75!black", "red!85!white", "red!60!orange", "orange!90!white", "orange!60!yellow", "yellow!90!orange", "yellow!70!green", "green!65!white",
          "green!60!cyan", "cyan!60!green", "cyan!70!blue", "blue!60!white", "blue!60!violet", "violet!70!white", "violet!70!black"]
CHOU = {"acide": "red!70", "neutre": "violet!55", "basique": "green!60!black!80"}
U = 0.5                     # largeur d'une unité de pH sur les échelles (cm)


def nature(ph):
    return "acide" if ph < 7 else ("neutre" if ph == 7 else "basique")


def bande(x0=0.0, y0=0.0, u=U, h=0.35, nombres=True):
    """Échelle de pH de 0 à 14, colorée comme le papier pH."""
    s = ""
    for k in range(14):
        s += f"\\fill[{PH_COL[k]}!55] ({x0 + k * u:.3f},{y0:.3f}) rectangle ({x0 + (k + 1) * u:.3f},{y0 + h:.3f});\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({x0:.3f},{y0:.3f}) rectangle ({x0 + 14 * u:.3f},{y0 + h:.3f});\n"
    if nombres:
        for k in range(0, 15, 1):
            s += f"\\draw[otInk!70,line width=0.5pt] ({x0 + k * u:.3f},{y0:.3f}) -- ({x0 + k * u:.3f},{y0 - 0.08:.3f});\n"
            s += f"\\node[legP,anchor=north] at ({x0 + k * u:.3f},{y0 - 0.1:.3f}) {{{k}}};\n"
    return s


def marque(ph, texte, haut=True, x0=0.0, y0=0.0, u=U, h=0.35, st="leg", dy=0.45):
    """Repère sur l'échelle : trait de rappel vertical et étiquette au-dessus (haut) ou au-dessous."""
    x = x0 + ph * u
    if haut:
        return f"\\draw[rappel] ({x:.3f},{y0 + h:.3f}) -- ({x:.3f},{y0 + h + dy:.3f});\n" + lab(x, y0 + h + dy + 0.02, texte, st, "south")
    return f"\\draw[rappel] ({x:.3f},{y0 - 0.45:.3f}) -- ({x:.3f},{y0 - 0.45 - dy:.3f});\n" + lab(x, y0 - 0.47 - dy, texte, st, "north")


def phmetre(x, y, aff, fill=EAU_C, w=1.0, h=1.15, niv=0.8):
    """Bécher (fond en (x, y)) avec la sonde d'un pH-mètre reliée à un afficheur placé à droite."""
    s = becher2(x, y, niv, fill, w, h) + surface(x - w / 2 + 0.03, x + w / 2 - 0.03, y + niv)
    s += f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.6pt] ({x - 0.07:.3f},{y + 0.25:.3f}) rectangle ({x + 0.07:.3f},{y + h + 0.35:.3f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({x:.3f},{y + 0.25:.3f}) circle (0.09);\n"
    s += f"\\draw[otInk!70,line width=0.9pt] ({x:.3f},{y + h + 0.35:.3f}) .. controls ({x:.3f},{y + h + 0.7:.3f}) and ({x + 0.9:.3f},{y + h + 0.7:.3f}) .. ({x + 0.9:.3f},{y + h + 0.3:.3f});\n"
    s += f"\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({x + 0.6:.3f},{y + h - 0.3:.3f}) rectangle ({x + 1.6:.3f},{y + h + 0.3:.3f});\n"
    s += f"\\filldraw[fill=green!6,draw=otInk!70,line width=0.5pt] ({x + 0.7:.3f},{y + h - 0.2:.3f}) rectangle ({x + 1.5:.3f},{y + h + 0.2:.3f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{10}}{{12}}\\selectfont,text=otInk] at ({x + 1.1:.3f},{y + h:.3f}) {{{aff}}};\n"
    return s


def papier(x, y, ph, larg=2.2):
    """Bandelette de papier pH avec une tache de la couleur du pH."""
    s = f"\\filldraw[fill=yellow!12,draw=otInk!60,line width=0.5pt] ({x:.3f},{y:.3f}) rectangle ({x + larg:.3f},{y + 0.32:.3f});\n"
    return s + f"\\fill[{PH_COL[ph]}!55] ({x + 0.55:.3f},{y + 0.16:.3f}) ellipse (0.2 and 0.12);\n"


def nuancier(x, y, u=0.42):
    """Nuancier de la boîte de papier pH (1 à 14)."""
    s = ""
    for k in range(1, 15):
        xx = x + (k - 1) * u
        s += f"\\filldraw[fill={PH_COL[k]}!55,draw=otInk!55,line width=0.4pt] ({xx:.3f},{y:.3f}) rectangle ({xx + u - 0.04:.3f},{y + 0.32:.3f});\n"
        s += f"\\node[legP,anchor=north] at ({xx + (u - 0.04) / 2:.3f},{y - 0.03:.3f}) {{{k}}};\n"
    return s


def picto(x, y, sorte, d=0.55):
    """Pictogramme de danger : losange à bord rouge ; « corrosif » simplifié ou point d'exclamation."""
    s = (f"\\filldraw[fill=white,draw=red!80!black,line width=1.6pt,line join=miter] ({x:.3f},{y + d:.3f}) -- ({x + d:.3f},{y:.3f}) -- ({x:.3f},{y - d:.3f}) -- "
         f"({x - d:.3f},{y:.3f}) -- cycle;\n")
    if sorte == "!":
        s += f"\\fill[black] ({x - 0.045:.3f},{y - 0.02:.3f}) rectangle ({x + 0.045:.3f},{y + 0.3:.3f});\n\\fill[black] ({x:.3f},{y - 0.14:.3f}) circle (0.05);\n"
    else:
        # tube penché qui laisse tomber des gouttes sur une surface entamée
        s += f"\\draw[black,line width=0.9pt,rotate around={{-35:({x - 0.12:.3f},{y + 0.18:.3f})}}] ({x - 0.2:.3f},{y + 0.38:.3f}) -- ({x - 0.2:.3f},{y + 0.08:.3f}) -- ({x - 0.04:.3f},{y + 0.08:.3f}) -- ({x - 0.04:.3f},{y + 0.38:.3f});\n"
        s += f"\\fill[black] ({x - 0.02:.3f},{y - 0.02:.3f}) circle (0.03);\n\\fill[black] ({x + 0.02:.3f},{y - 0.12:.3f}) circle (0.03);\n"
        s += f"\\fill[black] ({x - 0.3:.3f},{y - 0.32:.3f}) rectangle ({x - 0.06:.3f},{y - 0.24:.3f});\n\\fill[black] ({x + 0.06:.3f},{y - 0.32:.3f}) rectangle ({x + 0.3:.3f},{y - 0.24:.3f});\n"
    return s


def lunettes_p(x, y):
    s = f"\\draw[otInk!60,line width=1.4pt] ({x - 0.75:.2f},{y + 0.05:.2f}) -- ({x + 0.75:.2f},{y + 0.05:.2f});\n"
    for dx in (-0.36, 0.36):
        s += f"\\filldraw[fill=cyan!12,draw=otInk!75,line width=0.8pt,rounded corners=4pt] ({x + dx - 0.3:.2f},{y - 0.17:.2f}) rectangle ({x + dx + 0.3:.2f},{y + 0.25:.2f});\n"
    return s


def gant(x, y):
    s = f"\\filldraw[fill=blue!25,draw=otInk!75,line width=0.7pt,rounded corners=3pt] ({x - 0.28:.2f},{y:.2f}) rectangle ({x + 0.28:.2f},{y + 0.5:.2f});\n"
    for k in range(4):
        xx = x - 0.24 + 0.16 * k
        s += f"\\filldraw[fill=blue!25,draw=otInk!75,line width=0.6pt,rounded corners=2pt] ({xx - 0.06:.2f},{y + 0.45:.2f}) rectangle ({xx + 0.06:.2f},{y + 0.85 - 0.04 * abs(k - 1.5):.2f});\n"
    s += f"\\filldraw[fill=blue!25,draw=otInk!75,line width=0.6pt,rounded corners=2pt,rotate around={{40:({x - 0.28:.2f},{y + 0.25:.2f})}}] ({x - 0.34:.2f},{y + 0.2:.2f}) rectangle ({x - 0.22:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=blue!15,draw=otInk!75,line width=0.6pt] ({x - 0.3:.2f},{y - 0.25:.2f}) rectangle ({x + 0.3:.2f},{y:.2f});\n"
    return s


def flacon_p(x, y, fill, pict=None, h=1.5, w=0.7):
    s = bouteille(x, y, 0.75, fill, h=h, w=w)
    if pict:
        s += f"\\begin{{scope}}[shift={{({x:.3f},{y + 0.4:.3f})}},scale=0.42]\n" + picto(0, 0, pict) + "\\end{scope}\n"
    return s


# ###################################################################### COURS
def echelle_c():
    s = bande()
    s += lab(1.75, 0.85, "acide", "legR", "south") + lab(3.5, 0.85, "neutre", "legV", "south") + lab(5.25, 0.85, "basique", "legB", "south")
    s += "\\draw[otGreenDark,line width=0.8pt] (3.5,0.35) -- (3.5,0.85);\n"
    s += fleche(3.2, -0.65, 0.2, -0.65, "flR") + lab(1.7, -0.72, "de plus en plus\\\\acide", "legR", "north")
    s += fleche(3.8, -0.65, 6.8, -0.65, "flB") + lab(5.3, -0.72, "de plus en plus\\\\basique", "legB", "north")
    return tikz(s)


FIGURES["c_echelle"] = echelle_c()
PROD_C = [(2, "citron", True), (3, "vinaigre", False), (7, "eau pure", True), (10, "savon", False), (12, "eau de Javel", True), (14, "déboucheur", False)]
FIGURES["c_produits"] = tikz(bande(), *[marque(p, n, h_) for p, n, h_ in PROD_C])


def papier_c():
    s = papier(0.0, 1.2, 3) + "\\draw[otInk!55,line width=2.2pt,line cap=round] (0.55,1.36) -- (1.0,2.2);\n"
    s += lab(1.1, 2.0, "agitateur", "leg", "west") + lab(-0.1, 1.36, "papier pH", "leg", "east")
    s += nuancier(0.0, 0.0) + lab(2.94, -0.45, "nuancier de la boîte", "legN", "north")
    s += "\\draw[flN] (0.6,1.15) to[bend right=15] (1.03,0.4);\n" + lab(1.6, 0.8, "on compare : pH $= 3$", "legN", "west")
    return tikz(s)


FIGURES["c_papier"] = papier_c()
FIGURES["c_phmetre"] = tikz(phmetre(0.0, 0.0, "$3{,}0$", "orange!10"),
                            rep(-0.07, 0.9, -0.9, 1.1, "sonde", "east"), rep(1.6, 1.15, 2.0, 1.15, "afficheur", "west"),
                            lab(0.5, -0.15, "le pH-mètre donne une valeur précise", "legV", "north"))


def tubes_chou(couleurs, noms, cor=None, dx=1.6):
    s = ""
    for k, (c, n) in enumerate(zip(couleurs, noms)):
        x = dx * k
        s += tube_v(x, 0.0, [(1.0, c)]) + lab(x, -0.12, n, "leg", "north")
        if cor:
            st = {"acide": "legR", "neutre": "legV", "basique": "legB"}[cor[k]]
            s += lab(x, 2.15, cor[k], st, "south")
    return tikz(s)


FIGURES["c_chou"] = tubes_chou([CHOU["acide"], CHOU["neutre"], CHOU["basique"]], ["rouge", "violet", "vert"], ["acide", "neutre", "basique"])
DIL_C = [("$3{,}0$", 0.45, "vinaigre"), ("$3{,}5$", 0.75, "+ eau"), ("$4{,}0$", 1.0, "+ encore\\\\de l’eau")]


def dilution_c(valeurs=DIL_C, fill="orange!10", legende=True):
    s = ""
    for k, (aff, niv, nom) in enumerate(valeurs):
        x = 3.0 * k
        s += phmetre(x, 0.0, aff, fill, 1.0, 1.25, niv) + lab(x, -0.12, nom, "leg", "north")
    if legende:
        s += lab(3.5, -1.15, "en ajoutant de l’eau, le pH se rapproche de $7$", "legV", "north")
    return tikz(s)


FIGURES["c_dilution"] = dilution_c()
FIGURES["c_pictos"] = tikz(picto(0.0, 0.0, "corrosif"), lab(0.0, -0.7, "corrosif : ronge la peau,\\\\les yeux, les matériaux", "leg", "north"),
                           picto(4.2, 0.0, "!"), lab(4.2, -0.7, "irritant, nocif :\\\\irrite la peau, les yeux", "leg", "north"))
FIGURES["c_securite"] = tikz(lunettes_p(0.0, 0.5), lab(0.0, -0.1, "lunettes\\\\de protection", "leg", "north"), gant(2.4, 0.15), gant(3.3, 0.15),
                             lab(2.85, -0.2, "gants", "leg", "north"), lab(1.6, -1.0, "obligatoires pour manipuler\\\\un produit très acide ou très basique", "legR", "north"))


# ###################################################################### EXERCICES
EX1 = [("jus de\\\\citron", 2, "yellow!40"), ("eau\\\\minérale", 7, EAU_C), ("lait", 6.6, "yellow!6"), ("eau\\\\savonneuse", 10, "cyan!8"), ("soda", 3, "brown!45"),
       ("eau de\\\\Javel", 12, "yellow!12")]


def produits1():
    s = ""
    for k, (n, ph, c) in enumerate(EX1):
        x, y = 1.9 * (k % 3), (3.3 if k < 3 else 0.0)
        s += bouteille(x, y, 0.75, c, h=1.5, w=0.7) + lab(x, y - 0.12, f"{n}\\\\pH $= {fr(ph, 1) if ph != int(ph) else int(ph)}$", "leg", "north")
    return tikz(s)


FIGURES["en1_produits"] = produits1()
FIGURES["ex1_cor"] = tikz(bande(), marque(2, "citron", True), marque(3, "soda", False), marque(6.6, "lait", True, dy=0.95), marque(7, "eau\\\\minérale", False),
                          marque(10, "eau\\\\savonneuse", True), marque(12, "Javel", False))
FIGURES["ex1_cor2"] = tikz(tableau_fig([["acides", "neutre", "basiques"], ["citron (2)", "eau minérale\\\\(7)", "eau savonneuse\\\\(10)"], ["soda (3)", "", "eau de Javel (12)"],
                                        ["lait (6,6)", "", ""]], [2.3, 2.4, 2.9]))
PH2 = 3
FIGURES["en2_papier"] = tikz(papier(0.0, 0.0, PH2), nuancier(0.0, -1.1), lab(0.0, 0.62, "papier pH après le dépôt d’une goutte", "leg", "west"),
                             lab(0.0, -1.55, "nuancier de la boîte", "legN", "north west"))
FIGURES["ex2_cor"] = tikz(papier(0.0, 0.0, PH2), nuancier(0.0, -1.1), fleche(0.55, -0.05, 0.42 * (PH2 - 1) + 0.19, -0.72, "flN"),
                          lab(1.6, -0.35, f"même couleur que la case {PH2} : pH $= {PH2}$", "legN", "west"))
FIGURES["ex2_cor2"] = tikz(phmetre(0.0, 0.0, "$3{,}2$", "orange!10"), lab(0.5, -0.15, "pH-mètre : $3{,}2$, valeur plus précise", "legV", "north"))
FIGURES["en3_etiquettes"] = tikz(flacon_p(0.0, 0.0, "yellow!20", "corrosif", 1.8, 0.9), lab(0.0, -0.12, "déboucheur\\\\pH $= 14$", "leg", "north"),
                                 flacon_p(2.6, 0.0, "cyan!15", "corrosif", 1.8, 0.9), lab(2.6, -0.12, "détartrant\\\\pH $= 1$", "leg", "north"))
FIGURES["ex3_cor"] = tikz(lunettes_p(0.0, 0.5), lab(0.0, -0.1, "lunettes", "leg", "north"), gant(1.9, 0.15), gant(2.8, 0.15), lab(2.35, -0.2, "gants", "leg", "north"))
FIGURES["ex3_cor2"] = tikz(bande(), marque(1, "détartrant", True), marque(14, "déboucheur", True),
                           lab(3.5, -0.9, "les deux extrémités de l’échelle :\\\\les produits les plus dangereux", "legR", "north"))
CHOU4 = [("A : vinaigre", "acide"), ("B : eau", "neutre"), ("C : eau\\\\savonneuse", "basique"), ("D : liquide\\\\inconnu", "acide")]
FIGURES["en4_chou"] = tubes_chou([CHOU[c] for _, c in CHOU4], [n for n, _ in CHOU4], dx=2.1)
FIGURES["ex4_cor"] = tubes_chou([CHOU[c] for _, c in CHOU4], [n for n, _ in CHOU4], [c for _, c in CHOU4], dx=2.1)
FIGURES["ex4_cor2"] = tikz(tableau_fig([["couleur du chou rouge", "la solution est…"], ["rouge", "acide"], ["violet", "neutre"], ["vert", "basique"]], [4.1, 2.8]))
DIL5 = [("$3{,}0$", 0.45, "vinaigre\\\\seul"), ("$3{,}5$", 0.75, "un peu\\\\d’eau ajoutée"), ("$4{,}0$", 1.0, "beaucoup\\\\d’eau ajoutée")]
FIGURES["en5_dilution"] = dilution_c(DIL5, legende=False)
FIGURES["ex5_cor"] = tikz(bande(), marque(3, "$3$", True, st="legR"), marque(4, "$4$", True, st="legR"), fleche(1.6, 1.3, 2.1, 1.3, "flR"),
                          "\\draw[otGreenDark,line width=1.0pt,dashed] (3.5,-0.05) -- (3.5,1.5);\n", lab(3.6, 1.35, "le pH se rapproche\\\\de $7$ sans le dépasser", "legV", "west"))
FIGURES["ex5_cor2"] = tikz(bande(), marque(12, "Javel : $12$", True, st="legB"), marque(11, "diluée : $11$", False, st="legB"),
                           "\\draw[otGreenDark,line width=1.0pt,dashed] (3.5,-0.05) -- (3.5,1.0);\n", lab(3.5, -1.6, "une base diluée reste basique", "legV", "north"))
PH6, MIN6, MAX6 = 8.1, 7.2, 7.6


def piscine():
    s = "\\fill[brown!20] (-0.3,-0.3) rectangle (4.3,0.0);\n\\fill[cyan!35] (0,0) rectangle (4,1.0);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (-0.3,1.2) -- (0,1.2) -- (0,0) -- (4,0) -- (4,1.2) -- (4.3,1.2);\n\\draw[blue!55!black,line width=0.8pt] (0,1.0) -- (4,1.0);\n"
    s += "\\draw[otInk!60,line width=1.2pt] (3.6,1.5) -- (3.6,0.4) (3.85,1.5) -- (3.85,0.4);\n"
    s += "".join(f"\\draw[otInk!60,line width=1.0pt] (3.6,{y_:.2f}) -- (3.85,{y_:.2f});\n" for y_ in (0.6, 0.9, 1.2))
    s += f"\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.7pt,rounded corners=2pt] (4.8,0.3) rectangle (6.6,1.1);\n"
    s += f"\\filldraw[fill=green!6,draw=otInk!70,line width=0.5pt] (4.9,0.45) rectangle (6.5,0.95);\n\\node[font=\\otRegular\\fontsize{{10}}{{12}}\\selectfont] at (5.7,0.7) {{pH $= {fr(PH6, 1)}$}};\n"
    s += lab(5.7, 0.15, "testeur", "leg", "north")
    return tikz(s)


FIGURES["en6_piscine"] = piscine()


def zone6():
    u, x0 = 1.2, -7.0                # échelle dilatée : 1 unité de pH = 1,2 cm, de 6 à 9
    s = ""
    for k in range(6, 9):
        s += f"\\fill[{PH_COL[k]}!45] ({x0 + k * u:.3f},0) rectangle ({x0 + (k + 1) * u:.3f},0.35);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({x0 + 6 * u:.3f},0) rectangle ({x0 + 9 * u:.3f},0.35);\n"
    for k10 in range(60, 91, 2):
        k = k10 / 10
        s += f"\\draw[otInk!70,line width={0.5 if k10 % 10 == 0 else 0.35}pt] ({x0 + k * u:.3f},0) -- ({x0 + k * u:.3f},{-0.12 if k10 % 10 == 0 else -0.06:.2f});\n"
        if k10 % 10 == 0:
            s += f"\\node[legP,anchor=north] at ({x0 + k * u:.3f},-0.14) {{{int(k)}}};\n"
    s += f"\\draw[otGreenDark,line width=2.2pt] ({x0 + MIN6 * u:.3f},0.45) -- ({x0 + MAX6 * u:.3f},0.45);\n"
    s += lab(x0 + (MIN6 + MAX6) / 2 * u, 0.55, "idéal : $7{,}2$ à $7{,}6$", "legV", "south")
    s += marque(PH6, f"mesure : ${fr(PH6, 1)}$", False, x0, 0.0, u, 0.35, "legR", 0.2)
    return tikz(s)


FIGURES["ex6_cor"] = zone6()
FIGURES["ex6_cor2"] = tikz(tableau_fig([["pH mesuré", f"${fr(PH6, 1)}$ (basique)"], ["pH idéal", "$7{,}2$ à $7{,}6$"], ["il faut", "faire baisser le pH :\\\\ajouter un produit acide"]],
                                       [2.4, 4.4]))
EX7 = [("soda", 2.5, "brown!45"), ("jus\\\\d’orange", 3.8, "orange!55"), ("lait", 6.6, "yellow!6"), ("eau\\\\minérale", 7.2, EAU_C)]
SEUIL7 = 5.5


def verres7():
    s = ""
    for k, (n, ph, c) in enumerate(EX7):
        x = 1.8 * k
        s += f"\\fill[{c}] ({x - 0.37:.2f},0.03) rectangle ({x + 0.37:.2f},0.7);\n" + surface(x - 0.37, x + 0.37, 0.7) + becher2(x, 0.0, 0, c, 0.8, 1.0)
        s += lab(x, -0.12, f"{n}\\\\pH $= {fr(ph, 1)}$", "leg", "north")
    return tikz(s)


FIGURES["en7_boissons"] = verres7()
FIGURES["ex7_cor"] = tikz(bande(), marque(2.5, "soda", True), marque(3.8, "jus d’orange", False), marque(6.6, "lait", True), marque(7.2, "eau", False, dy=0.9),
                          f"\\draw[red!70!black,line width=1.0pt,dashed] ({SEUIL7 * U:.3f},-0.05) -- ({SEUIL7 * U:.3f},1.3);\n",
                          lab(SEUIL7 * U, 1.32, "$5{,}5$", "legR", "south"), lab(-0.2, 1.95, "à gauche du trait : l’émail est attaqué", "legR", "west"))
FIGURES["ex7_cor2"] = tikz(tableau_fig([["boisson", "pH", "émail attaqué ?"], ["soda", "$2{,}5$", "oui"], ["jus d’orange", "$3{,}8$", "oui"], ["lait", "$6{,}6$", "non"],
                                        ["eau minérale", "$7{,}2$", "non"]], [2.4, 1.2, 2.6]))
PLANTES8 = [("hortensia bleu", 5.0, 5.5), ("rhododendron", 4.5, 6.0), ("tomate", 6.0, 7.0), ("lavande", 6.5, 8.5)]
SOL8 = 5.2


def plantes8(cor=False):
    u, x0 = 0.9, 0.0                 # 1 unité de pH = 0,9 cm, de 4 à 9
    s = ""
    for i, (n, a, b) in enumerate(PLANTES8):
        y = -0.6 * i
        s += lab(-0.1, y, n, "leg", "east")
        s += f"\\filldraw[fill=green!35,draw=green!45!black,line width=0.5pt,rounded corners=2pt] ({x0 + (a - 4) * u:.3f},{y - 0.16:.3f}) rectangle ({x0 + (b - 4) * u:.3f},{y + 0.16:.3f});\n"
    yb = -0.6 * (len(PLANTES8) - 1) - 0.45
    s += f"\\draw[otInk!70,line width=0.7pt] ({x0:.3f},{yb:.3f}) -- ({x0 + 5 * u:.3f},{yb:.3f});\n"
    for k in range(4, 10):
        s += f"\\draw[otInk!70,line width=0.5pt] ({x0 + (k - 4) * u:.3f},{yb:.3f}) -- ({x0 + (k - 4) * u:.3f},{yb - 0.1:.3f});\n"
        s += f"\\node[legP,anchor=north] at ({x0 + (k - 4) * u:.3f},{yb - 0.12:.3f}) {{{k}}};\n"
    s += lab(x0 + 2.5 * u, yb - 0.5, "pH du sol préféré", "legN", "north")
    if cor:
        xs = x0 + (SOL8 - 4) * u
        s += f"\\draw[red!70!black,line width=1.0pt,dashed] ({xs:.3f},{yb:.3f}) -- ({xs:.3f},0.45);\n" + lab(xs, 0.47, f"sol : ${fr(SOL8, 1)}$", "legR", "south")
    return tikz(s)


FIGURES["en8_jardin"] = plantes8()
FIGURES["ex8_cor"] = plantes8(True)


def protocole8():
    s = becher2(0.0, 0.0, 0.7, "brown!25", 1.0, 1.15) + points(-0.42, 0.04, 0.42, 0.2, 24, 81, "brown!70!black", 0.03)
    s += lab(0.0, -0.12, "1. terre +\\\\eau distillée", "leg", "north") + fleche(0.65, 0.6, 1.55, 0.6, "flN")
    s += "\\begin{scope}[shift={(2.3,0)},scale=0.7]\n" + erlen_s() + "\\end{scope}\n" + lab(2.3, -0.12, "2. filtration", "leg", "north")
    s += fleche(3.05, 0.6, 3.75, 0.6, "flN") + papier(3.9, 0.45, 5, 1.4) + lab(4.6, -0.12, "3. papier pH", "leg", "north")
    return tikz(s)


def erlen_s():
    """Petit montage de filtration (entonnoir sur erlenmeyer), terre retenue sur le filtre."""
    s = "\\fill[cyan!12] (-0.66,0.03) -- (0.66,0.03) -- (0.565,0.3) -- (-0.565,0.3) -- cycle;\n"
    s += "\\draw[verre,line join=round] (-0.2,1.4) -- (-0.2,1.0) -- (-0.7,0) -- (0.7,0) -- (0.2,1.0) -- (0.2,1.4);\n"
    s += "\\fill[brown!50] (-0.12,1.47) -- (0,1.31) -- (0.12,1.47) -- cycle;\n"
    s += "\\draw[otInk!55,line width=0.6pt,dash pattern=on 2pt off 1.2pt] (-0.62,2.03) -- (0,1.31) -- (0.62,2.03);\n"
    s += "\\draw[verre,line join=round] (-0.75,2.15) -- (-0.09,1.25) -- (-0.06,1.17) -- (-0.06,0.75);\n\\draw[verre,line join=round] (0.75,2.15) -- (0.09,1.25) -- (0.06,1.17) -- (0.06,0.75);\n"
    return s


FIGURES["ex8_cor2"] = protocole8()
FL9 = [("A", 2), ("B", 7), ("C", 12)]


def flacons9(cor=False):
    s = ""
    for k, (l, ph) in enumerate(FL9):
        x = 2.4 * k
        s += bouteille(x, 0.0, 0.75, "white", h=1.5, w=0.7) + papier(x - 0.85, -0.75, ph, 1.7)
        s += lab(x, 1.75, f"flacon {l}", "legN", "south")
        if cor:
            s += lab(x, -0.88, {"A": "vinaigre", "B": "eau salée", "C": "eau de Javel"}[l], "leg", "north")
    if not cor:
        s += nuancier(-0.5, -1.7) + lab(-0.5, -2.15, "nuancier", "legN", "north west")
    return tikz(s)


FIGURES["en9_flacons"] = flacons9()
FIGURES["ex9_cor"] = tikz(tableau_fig([["flacon", "pH", "nature", "contenu"], ["A", "$2$", "acide", "vinaigre"], ["B", "$7$", "neutre", "eau salée"],
                                       ["C", "$12$", "basique", "eau de Javel"]], [1.4, 1.0, 1.7, 2.4]))
FIGURES["ex9_cor2"] = tikz(plaque(0.0, 0.0, 1.8) + coupelle2(0.0, 0.2, True, graine=91), lab(0.0, -0.4, "évaporation de B :\\\\il reste du sel", "leg", "north"))
EX10 = [("détartrant", 1, "cyan!15", "corrosif"), ("liquide\\\\vaisselle", 7, "green!25", None), ("lessive", 10, "white", "!"), ("eau de\\\\Javel", 12, "yellow!12", "corrosif"),
        ("déboucheur", 14, "yellow!20", "corrosif")]


def menager10():
    s = ""
    for k, (n, ph, c, p) in enumerate(EX10):
        x, y = 2.0 * (k % 3), (3.4 if k < 3 else 0.0)
        s += flacon_p(x, y, c, p, 1.6, 0.8) + lab(x, y - 0.12, f"{n}\\\\pH $= {ph}$", "leg", "north")
    return tikz(s)


FIGURES["en10_menager"] = menager10()
FIGURES["ex10_cor"] = tikz(bande(), marque(1, "détartrant", True), marque(7, "vaisselle", False), marque(10, "lessive", True), marque(12, "Javel", False),
                           marque(14, "déboucheur", True))
FIGURES["ex10_cor2"] = tikz(carte([("ne jamais mélanger deux produits", "legR"), ("ménagers : un gaz toxique", "legR"), ("peut se dégager", "legR"),
                                   ("porter gants et lunettes ; aérer", "leg")], titre="sécurité", larg=6.0, col="red!70!black"))
