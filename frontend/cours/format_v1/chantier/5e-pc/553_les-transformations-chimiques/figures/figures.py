# -*- coding: utf-8 -*-
"""Figures de la notion « Les transformations chimiques » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : une transformation chimique fait apparaître de nouvelles substances (effervescence, couleur, solide, chaleur et lumière) ; l'eau de chaux limpide se trouble au contact du dioxyde de carbone (simple constat en 5e) ; tube à dégagement plongeant sous le niveau de l'eau de chaux ; glaçon immergé aux 9/10 ; rouille seulement avec eau ET air ; aucune formule, aucun atome.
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


# ###################################################################### PROPRE AU CHAPITRE (transformations chimiques, 5e)
VINAIGRE_C, CHAUX_C, TROUBLE_C, CRAIE_C = "orange!10", "cyan!8", "otInk!16", "otInk!6"
ROUILLE, BLEU_CU, PATE_C, GATEAU_C = "orange!70!brown", "blue!55!cyan!70", "yellow!35!orange!30", "brown!45!orange!60"


def flamme(x, y, h=0.45, w=0.18):
    s = (f"\\filldraw[fill=orange!70!yellow,draw=orange!80!red,line width=0.5pt] ({x:.3f},{y:.3f}) .. controls ({x - w:.3f},{y + 0.3 * h:.3f}) and "
         f"({x - 0.4 * w:.3f},{y + 0.75 * h:.3f}) .. ({x:.3f},{y + h:.3f}) .. controls ({x + 0.4 * w:.3f},{y + 0.75 * h:.3f}) and ({x + w:.3f},{y + 0.3 * h:.3f}) .. ({x:.3f},{y:.3f});\n")
    return s + f"\\fill[yellow!60] ({x:.3f},{y + 0.3 * h:.3f}) ellipse ({0.35 * w:.3f} and {0.25 * h:.3f});\n"


def bougie(x, y, h=0.9, allumee=True):
    s = f"\\filldraw[fill=yellow!25,draw=otInk!70,line width=0.6pt] ({x - 0.15:.2f},{y:.2f}) rectangle ({x + 0.15:.2f},{y + h:.2f});\n"
    s += f"\\draw[black!80,line width=0.8pt] ({x:.2f},{y + h:.2f}) -- ({x:.2f},{y + h + 0.1:.2f});\n"
    return s + (flamme(x, y + h + 0.06, 0.4, 0.13) if allumee else "")


def clou(x, y, rouille=False, l=1.1):
    col = ROUILLE if rouille else "otInk!45"
    s = f"\\fill[{col}] ({x - 0.05:.2f},{y + 0.12:.2f}) rectangle ({x + 0.05:.2f},{y + l:.2f});\n"
    s += f"\\fill[{col}] ({x - 0.05:.2f},{y + 0.12:.2f}) -- ({x:.2f},{y:.2f}) -- ({x + 0.05:.2f},{y + 0.12:.2f}) -- cycle;\n"
    s += f"\\fill[{col}] ({x - 0.14:.2f},{y + l:.2f}) rectangle ({x + 0.14:.2f},{y + l + 0.07:.2f});\n"
    if rouille:
        for dy in (0.3, 0.55, 0.8):
            s += f"\\fill[brown!75!black] ({x + 0.02:.2f},{y + dy:.2f}) circle (0.03);\n"
    return s


def bulles(x, y, h, n=6, graine=1, w=0.5):
    g = random.Random(graine)
    return "".join(f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.4pt] ({x + g.uniform(-w / 2, w / 2):.3f},{y + 0.1 + k * h / n:.3f}) "
                   f"circle ({g.uniform(0.035, 0.06):.3f});\n" for k in range(n))


def charbon(x, y, etat="vive", r=0.16):
    pts = [(math.cos(a) * r * f, math.sin(a) * r * f * 0.8) for a, f in zip([i * math.pi / 4 for i in range(8)], (1.0, 0.85, 1.05, 0.9, 1.0, 0.88, 1.05, 0.92))]
    s = "\\filldraw[fill=black!80,draw=black,line width=0.4pt] " + " -- ".join(f"({x + px:.3f},{y + py:.3f})" for px, py in pts) + " -- cycle;\n"
    if etat == "vive":
        s += f"\\fill[yellow!85!orange] ({x:.3f},{y:.3f}) circle ({0.7 * r:.3f});\n\\fill[yellow!35] ({x:.3f},{y:.3f}) circle ({0.35 * r:.3f});\n"
        for k in range(8):
            a = k * math.pi / 4 + math.pi / 8
            s += (f"\\draw[orange!90!yellow,line width=0.8pt] ({x + math.cos(a) * (r + 0.09):.3f},{y + math.sin(a) * (r + 0.09):.3f}) -- "
                  f"({x + math.cos(a) * (r + 0.24):.3f},{y + math.sin(a) * (r + 0.24):.3f});\n")
    return s


def cuillere_comb(x, y_haut, y_bas, etat="vive", r=0.16):
    """Cuillère à combustion : tige de y_haut à y_bas, coupelle et morceau de charbon de bois."""
    s = f"\\draw[otInk!70,line width=1.1pt] ({x:.2f},{y_haut:.2f}) -- ({x:.2f},{y_bas + 0.05:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - 0.24:.2f},{y_bas + 0.08:.2f}) arc[start angle=180,end angle=360,radius=0.24] -- cycle;\n"
    return s + (charbon(x, y_bas + 0.12, etat, r) if etat else "")


def chaux(x, y, trouble=False, h=1.8, niv=0.9, graine=2, bulles_=0):
    """Tube d'eau de chaux : limpide, ou troublée (solide blanc en suspension)."""
    s = tube_v(x, y, [(niv, TROUBLE_C if trouble else CHAUX_C)], h=h)
    if trouble:
        s += points(x - 0.17, y + 0.1, x + 0.17, y + niv - 0.06, 18, graine, "white", 0.028)
    if bulles_:
        s += bulles(x, y, niv - 0.25, bulles_, graine + 5, 0.3)
    return s


def degagement(chemin):
    """Tube de verre coudé (deux bords) suivant le chemin donné."""
    return f"\\draw[otInk!70,line width=2.4pt,rounded corners=4pt] {chemin};\n\\draw[white,line width=1.1pt,rounded corners=4pt] {chemin};\n"


def bouchon(x, y, w=0.5):
    return (f"\\filldraw[fill=brown!45,draw=brown!60!black,line width=0.5pt] ({x - w / 2 + 0.02:.3f},{y - 0.12:.3f}) -- ({x + w / 2 - 0.02:.3f},{y - 0.12:.3f}) -- "
            f"({x + w / 2 + 0.05:.3f},{y + 0.12:.3f}) -- ({x - w / 2 - 0.05:.3f},{y + 0.12:.3f}) -- cycle;\n")


def craie(x, y, s_=1.0):
    return caillou(x, y, s_, "otInk!8")


def verre(x, y, fill=EAU_C, niv=0.65, w=0.8, h=0.95):
    """Verre (gobelet légèrement évasé) posé en (x, y)."""
    s = ""
    if fill:
        s += (f"\\fill[{fill}] ({x - w / 2 + 0.06:.3f},{y + 0.03:.3f}) -- ({x + w / 2 - 0.06:.3f},{y + 0.03:.3f}) -- ({x + w / 2 - 0.06 + 0.08 * niv / h:.3f},{y + niv:.3f}) -- "
              f"({x - w / 2 + 0.06 - 0.08 * niv / h:.3f},{y + niv:.3f}) -- cycle;\n")
        s += surface(x - w / 2 + 0.06 - 0.08 * niv / h, x + w / 2 - 0.06 + 0.08 * niv / h, y + niv)
    s += f"\\draw[verre,line join=round] ({x - w / 2 - 0.02:.3f},{y + h:.3f}) -- ({x - w / 2 + 0.06:.3f},{y:.3f}) -- ({x + w / 2 - 0.06:.3f},{y:.3f}) -- ({x + w / 2 + 0.02:.3f},{y + h:.3f});\n"
    return s


def boites(noms, larg=3.8, gap=0.8, titres=None):
    """Cadres « réactifs → produits »."""
    s = ""
    for k, (n, c) in enumerate(noms):
        x = k * (larg + gap)
        s += f"\\filldraw[fill={c}!6,draw={c},line width=0.8pt,rounded corners=4pt] ({x:.2f},0) rectangle ({x + larg:.2f},1.1);\n"
        s += lab(x + larg / 2, 0.55, n, "leg", "center")
        if titres:
            s += lab(x + larg / 2, 1.2, titres[k], "legN", "south")
        if k < len(noms) - 1:
            s += fleche(x + larg + 0.1, 0.55, x + larg + gap - 0.1, 0.55, "flN")
    return tikz(s)


# ###################################################################### COURS
def pomme(x, y, brune=False):
    s = f"\\filldraw[fill={'brown!45!orange!60' if brune else 'yellow!25'},draw=red!60!black,line width=0.8pt] ({x:.2f},{y:.2f}) circle (0.36);\n"
    s += f"\\fill[{'brown!60!black' if brune else 'brown!70!black'}] ({x - 0.06:.2f},{y + 0.05:.2f}) ellipse (0.03 and 0.05);\n\\fill[brown!70!black] ({x + 0.06:.2f},{y + 0.05:.2f}) ellipse (0.03 and 0.05);\n"
    return s


def signes():
    s = tube_v(0.0, 2.95, [(1.0, VINAIGRE_C)]) + craie(0.0, 3.01, 0.55) + bulles(0.0, 3.1, 0.75, 6, 3, 0.3)
    s += lab(0.0, 2.83, "des bulles de gaz\\\\(effervescence)", "leg", "north")
    s += clou(2.95, 3.0) + clou(3.75, 3.0, True) + fleche(3.15, 3.55, 3.55, 3.55, "flG")
    s += lab(3.35, 2.83, "un changement\\\\de couleur", "leg", "north")
    s += chaux(0.0, 0.0, True) + lab(0.0, -0.12, "un solide apparaît\\\\(trouble)", "leg", "north")
    s += bougie(3.35, 0.2, 0.9) + lab(3.35, -0.12, "de la chaleur,\\\\de la lumière", "leg", "north")
    return tikz(s)


FIGURES["c_signes"] = signes()


def calcaire_bech(x, y, apres=False, w=1.1, h=1.3, niv=0.95, graine=4):
    xl, xr = x - w / 2 + 0.03, x + w / 2 - 0.03
    s = f"\\fill[{VINAIGRE_C}] ({xl:.3f},{y + 0.03:.3f}) rectangle ({xr:.3f},{y + niv:.3f});\n" + surface(xl, xr, y + niv)
    s += craie(x, y + 0.04, 0.75 if apres else 1.3)
    if apres:
        s += bulles(x, y + 0.2, niv - 0.4, 9, graine, 0.8)
    return s + becher2(x, y, 0, EAU_C, w, h)


FIGURES["c_calcaire"] = tikz(calcaire_bech(0.0, 0.0), lab(0.0, -0.12, "au début :\\\\vinaigre et craie\\\\(calcaire)", "leg", "north"),
                             fleche(0.8, 0.65, 2.2, 0.65, "flN"), calcaire_bech(3.0, 0.0, True), lab(3.0, -0.12, "après :\\\\des bulles, la\\\\craie diminue", "leg", "north"))
FIGURES["c_eau_chaux"] = tikz(chaux(0.0, 0.0), lab(0.0, -0.12, "eau de chaux\\\\limpide", "leg", "north"),
                              fleche(0.45, 0.7, 2.15, 0.7, "flN"), lab(1.3, 0.78, "dioxyde\\\\de carbone", "legN", "south"),
                              chaux(2.6, 0.0, True, graine=5), lab(2.6, -0.12, "elle se trouble\\\\(blanchit)", "leg", "north"))


def montage(trouble=True, noms=True):
    s = tube_v(0.0, 0.0, [(0.8, VINAIGRE_C)]) + craie(0.0, 0.06, 0.55) + bulles(0.0, 0.15, 0.55, 5, 6, 0.3) + bouchon(0.0, 2.0)
    s += chaux(2.4, 0.0, trouble, bulles_=4, graine=7)
    s += degagement("(0.0,1.9) -- (0.0,2.55) -- (2.4,2.55) -- (2.4,0.45)")
    if noms:
        s += lab(0.0, -0.12, "vinaigre\\\\et craie", "leg", "north")
        s += lab(2.4, -0.12, "eau de chaux :\\\\" + ("elle se trouble" if trouble else "?"), "leg", "north")
        s += rep(1.2, 2.55, 1.2, 2.95, "tube à dégagement", "south")
    return s


FIGURES["c_montage"] = tikz(montage())
FIGURES["c_bilan"] = boites([("vinaigre\\\\+ calcaire", "otOrange!85!black"), ("dioxyde de carbone\\\\+ autres substances", "otNavy")], titres=("réactifs", "produits"))


def flacon_o2(x, y, w=1.3, h=1.8, chaux_=False, trouble=False):
    s = ""
    if chaux_:
        s += f"\\fill[{TROUBLE_C if trouble else CHAUX_C}] ({x - w / 2 + 0.03:.3f},{y + 0.03:.3f}) rectangle ({x + w / 2 - 0.03:.3f},{y + 0.35:.3f});\n"
        s += surface(x - w / 2 + 0.03, x + w / 2 - 0.03, y + 0.35)
        if trouble:
            s += points(x - w / 2 + 0.08, y + 0.06, x + w / 2 - 0.08, y + 0.3, 16, 8, "white", 0.028)
    s += f"\\draw[verre] ({x - 0.25:.3f},{y + h + 0.25:.3f}) -- ({x - 0.25:.3f},{y + h:.3f}) -- ({x - w / 2:.3f},{y + h - 0.25:.3f}) -- ({x - w / 2:.3f},{y:.3f}) -- "
    s += f"({x + w / 2:.3f},{y:.3f}) -- ({x + w / 2:.3f},{y + h - 0.25:.3f}) -- ({x + 0.25:.3f},{y + h:.3f}) -- ({x + 0.25:.3f},{y + h + 0.25:.3f});\n"
    return s


def combustion(apres=False):
    s = flacon_o2(0.0, 0.0)
    if not apres:
        s += cuillere_comb(0.0, 2.45, 0.85, "vive") + f"\\draw[otInk!70,line width=1.6pt] (-0.3,2.05) -- (0.3,2.05);\n"
        s += lab(0.0, -0.12, "le charbon brûle\\\\vivement", "leg", "north")
    else:
        s = flacon_o2(0.0, 0.0, chaux_=True, trouble=True) + f"\\draw[otInk!70,line width=1.6pt] (-0.3,2.05) -- (0.3,2.05);\n"
        s += lab(0.0, -0.12, "eau de chaux\\\\agitée : trouble", "leg", "north")
    return s


FIGURES["c_combustion"] = tikz(combustion(), rep(0.5, 1.4, 1.0, 1.6, "dioxygène", "west"),
                               "\\begin{scope}[shift={(3.9,0)}]\n", combustion(True), "\\end{scope}\n")
FIGURES["c_comparaison"] = tikz(tableau_fig([["phénomène", "exemple", "nouvelle\\\\substance ?"], ["changement d’état", "la glace fond", "non"],
                                              ["mélange, dissolution", "le sucre se\\\\dissout", "non"], ["transformation\\\\chimique", "le bois brûle", "oui"]],
                                             [3.5, 2.4, 2.2]))


def buche(x, y):
    s = f"\\filldraw[fill=brown!55!black!70,draw=brown!40!black,line width=0.6pt,rounded corners=2pt] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.25:.2f});\n"
    return s + flamme(x - 0.2, y + 0.22, 0.6, 0.2) + flamme(x + 0.18, y + 0.22, 0.48, 0.17)


def tartine(x, y, grille=False):
    c = "brown!55!orange!70" if grille else "yellow!20"
    return (f"\\filldraw[fill={c},draw=brown!60!black,line width=0.8pt,rounded corners=5pt] ({x - 0.38:.2f},{y:.2f}) -- ({x + 0.38:.2f},{y:.2f}) -- "
            f"({x + 0.38:.2f},{y + 0.55:.2f}) .. controls ({x + 0.4:.2f},{y + 0.85:.2f}) and ({x - 0.4:.2f},{y + 0.85:.2f}) .. ({x - 0.38:.2f},{y + 0.55:.2f}) -- cycle;\n")


def oeuf(x, y):
    return (f"\\filldraw[fill=white,draw=otInk!50,line width=0.6pt] ({x:.2f},{y + 0.3:.2f}) ellipse (0.45 and 0.28);\n"
            f"\\filldraw[fill=yellow!70!orange,draw=orange!60!black,line width=0.5pt] ({x + 0.05:.2f},{y + 0.32:.2f}) circle (0.14);\n")


FIGURES["c_quotidien"] = tikz(clou(0.0, 0.05, True), lab(0.0, -0.12, "le fer\\\\rouille", "leg", "north"), tartine(1.9, 0.05, True), lab(1.9, -0.12, "le pain\\\\grille", "leg", "north"),
                              oeuf(3.8, 0.05), lab(3.8, -0.12, "l’œuf\\\\cuit", "leg", "north"), buche(5.7, 0.05), lab(5.7, -0.12, "le bois\\\\brûle", "leg", "north"))


# ###################################################################### EXERCICES
def situations1():
    s = verre(0.0, 0.0) + bulles(0.0, 0.0, 0.5, 6, 11, 0.45) + f"\\filldraw[fill=white,draw=otInk!50,line width=0.5pt] (-0.12,0.05) rectangle (0.12,0.11);\n"
    s += verre(2.2, 0.0) + cube3d(2.05, 0.65 - 0.198, 0.22, "cyan!8", "cyan!4", "cyan!16")
    s += clou(4.4, 0.05, True)
    s += verre(6.6, 0.0) + morceau(6.52, 0.04, 0.16) + cristaux(6.35, 0.08, 6.85, 0.35, 6, 13, 0.022)
    for x, t in ((0.0, "A : cachet\\\\dans l’eau"), (2.2, "B : glaçon\\\\dans l’eau"), (4.4, "C : clou laissé\\\\dehors"), (6.6, "D : sucre\\\\dans l’eau")):
        s += lab(x, -0.12, t, "leg", "north")
    return tikz(s)


FIGURES["en1_situations"] = situations1()
FIGURES["ex1_cor"] = tikz(tableau_fig([["", "chimique ?", "pourquoi"], ["A", "oui", "un gaz se forme\\\\(effervescence)"], ["B", "non", "changement d’état"],
                                       ["C", "oui", "nouvelle substance :\\\\la rouille"], ["D", "non", "dissolution"]], [1.0, 2.0, 3.6]))
FIGURES["ex1_cor2"] = tikz(carte([("des bulles de gaz (effervescence)", "leg"), ("un changement de couleur", "leg"), ("un solide qui apparaît", "leg"),
                                  ("de la chaleur, de la lumière", "leg")], titre="signes d’une transformation chimique", larg=7.0))


def pompe(x, y):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt,rounded corners=2pt] ({x - 0.22:.2f},{y:.2f}) rectangle ({x + 0.22:.2f},{y + 1.0:.2f});\n"
    s += f"\\draw[otInk!70,line width=1.4pt] ({x:.2f},{y + 1.0:.2f}) -- ({x:.2f},{y + 1.35:.2f});\n\\draw[otInk!70,line width=1.8pt] ({x - 0.2:.2f},{y + 1.35:.2f}) -- ({x + 0.2:.2f},{y + 1.35:.2f});\n"
    return s


def souffle(apres=False):
    s = chaux(0.0, 0.0, apres, graine=21, bulles_=0 if apres else 4)
    s += "\\draw[red!55,line width=2.2pt] (0.05,0.3) -- (0.05,2.3) -- (-0.35,2.6);\n"
    s += chaux(3.8, 0.0, False, graine=22, bulles_=0 if apres else 4)
    s += degagement("(2.22,0.7) -- (2.55,0.7) -- (2.55,2.3) -- (3.8,2.3) -- (3.8,0.3)") + pompe(2.0, -0.05)
    if apres:
        s += lab(0.0, -0.12, "A : elle\\\\se trouble", "leg", "north") + lab(3.8, -0.12, "B : elle reste\\\\limpide", "leg", "north")
    else:
        s += lab(0.0, -0.12, "A : Léa souffle\\\\dans la paille", "leg", "north") + lab(3.8, -0.12, "B : air de\\\\la pièce", "leg", "north")
        s += lab(2.0, -0.12, "pompe", "leg", "north")
    return tikz(s)


FIGURES["en2_souffle"] = souffle()
FIGURES["ex2_cor"] = souffle(True)
FIGURES["ex2_cor2"] = tikz(carte([("l’eau de chaux limpide se trouble", "leg"), ("(elle blanchit) au contact", "leg"), ("du dioxyde de carbone", "leg")],
                                 titre="test du dioxyde de carbone", larg=5.6))
FIGURES["en3_vinaigre"] = tikz(calcaire_bech(0.0, 0.0, True, graine=31), rep(0.15, 0.25, 1.0, 0.25, "craie (calcaire)", "west"), rep(0.3, 0.8, 1.0, 0.8, "vinaigre", "west"))
FIGURES["ex3_cor"] = boites([("vinaigre\\\\+ calcaire", "otOrange!85!black"), ("dioxyde de carbone\\\\+ autres substances", "otNavy")], titres=("réactifs", "produits"))
FIGURES["ex3_cor2"] = tikz(montage())


def situations4():
    s = casserole(0.0, 2.6, larg=1.3, haut=0.75, eau=0.5, bulles=True, manche=0.5)
    s += verre(2.6, 2.6, "brown!35!orange!30", 0.6) + morceau(2.5, 2.64, 0.16)
    s += buche(5.0, 2.65)
    s += plaque(0.0, 0.3, 1.5) + f"\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.7pt] (-0.65,0.3) rectangle (0.65,0.44);\n"
    s += "\\filldraw[fill=yellow!70!orange,draw=otInk!60,line width=0.4pt,rounded corners=1pt] (-0.15,0.44) rectangle (0.15,0.6);\n\\fill[yellow!60] (0,0.47) ellipse (0.4 and 0.04);\n"
    s += tartine(2.6, 0.05, True)
    for x, y, t in ((0.0, 2.15, "1. eau\\\\qui bout"), (2.6, 2.48, "2. sucre\\\\dans le thé"), (5.0, 2.48, "3. bois\\\\qui brûle"), (0.0, -0.12, "4. beurre\\\\qui fond"),
                    (2.6, -0.12, "5. pain\\\\qui grille")):
        s += lab(x, y, t, "leg", "north")
    return tikz(s)


FIGURES["en4_situations"] = situations4()
FIGURES["ex4_cor"] = tikz(tableau_fig([["situation", "phénomène"], ["1. eau qui bout", "changement d’état"], ["2. sucre dans le thé", "dissolution (mélange)"],
                                       ["3. bois qui brûle", "transformation chimique"], ["4. beurre qui fond", "changement d’état"], ["5. pain qui grille", "transformation chimique"]],
                                      [3.6, 4.3]))
FIGURES["ex4_cor2"] = tikz(carte([("une nouvelle substance apparaît ?", "legN"), ("oui : transformation chimique", "legR"), ("non : changement d’état ou mélange", "legB")],
                                 titre="la bonne question", larg=6.4))
FIGURES["en5_combustion"] = tikz(combustion(), rep(0.5, 1.4, 1.0, 1.6, "dioxygène", "west"), rep(0.12, 1.0, 1.0, 0.85, "charbon de bois", "west"))
FIGURES["ex5_cor"] = tikz(combustion(True), rep(0.4, 0.2, 1.0, 0.35, "dioxyde de carbone\\\\détecté", "west"))
FIGURES["ex5_cor2"] = boites([("carbone\\\\+ dioxygène", "otOrange!85!black"), ("dioxyde\\\\de carbone", "otNavy")], larg=2.4, titres=("réactifs", "produit"))
M6A, M6B = 215.0, 213.8
M6GAZ = round(M6A - M6B, 1)


def cachet6(x, aff, apres=False):
    s = balance2(x, 0.0, aff) + verre(x - 0.3, 0.88, EAU_C, 0.55, 0.75, 0.85)
    if apres:
        s += bulles(x - 0.3, 0.9, 0.35, 5, 41, 0.45)
    else:
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.5pt] ({x + 0.5:.2f},0.88) rectangle ({x + 0.78:.2f},0.96);\n"
    return s


FIGURES["en6_cachet"] = tikz(cachet6(0.0, f"${fr(M6A, 1)}$ g"), lab(0.0, -0.12, "avant : le cachet\\\\à côté du verre", "leg", "north"),
                             cachet6(3.4, f"${fr(M6B, 1)}$ g", True), lab(3.4, -0.12, "après : le cachet a\\\\disparu dans l’eau", "leg", "north"))
FIGURES["ex6_cor"] = tikz(cachet6(0.0, f"${fr(M6A, 1)}$ g"), cachet6(3.4, f"${fr(M6B, 1)}$ g", True),
                          f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] (3.1,1.9) .. controls (3.2,2.1) and (3.0,2.25) .. (3.1,2.45);\n",
                          lab(3.3, 2.2, "le gaz s’échappe", "legR", "west"),
                          lab(1.7, -0.15, f"masse de gaz parti : ${fr(M6A, 1)} - {fr(M6B, 1)} = {fr(M6GAZ, 1)}$ g", "legV", "north"))
FIGURES["ex6_cor2"] = tikz(chaux(0.0, 0.0, True, graine=43), lab(0.0, -0.12, "le gaz trouble l’eau de chaux :\\\\c’est du dioxyde de carbone", "leg", "north"))


def bouilloire(x, y, vinaigre=True):
    s = ""
    if vinaigre:
        s += (f"\\fill[{VINAIGRE_C}] ({x - 0.686:.3f},{y + 0.05:.3f}) -- ({x + 0.686:.3f},{y + 0.05:.3f}) -- ({x + 0.63:.3f},{y + 0.9:.3f}) -- "
              f"({x - 0.63:.3f},{y + 0.9:.3f}) -- cycle;\n") + surface(x - 0.63, x + 0.63, y + 0.9)
    s += f"\\fill[otInk!12] ({x - 0.68:.2f},{y + 0.05:.2f}) rectangle ({x + 0.68:.2f},{y + 0.16:.2f});\n"
    s += cristaux(x - 0.62, y + 0.07, x + 0.62, y + 0.15, 26, 51, 0.024)
    if vinaigre:
        s += bulles(x, y + 0.1, 0.6, 8, 52, 1.1)
    s += f"\\draw[otInk!75,line width=1.0pt,line join=round] ({x - 0.62:.2f},{y + 1.5:.2f}) -- ({x - 0.72:.2f},{y:.2f}) -- ({x + 0.72:.2f},{y:.2f}) -- ({x + 0.62:.2f},{y + 1.5:.2f});\n"
    s += (f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,line join=round] ({x - 0.695:.3f},{y + 1.0:.3f}) -- ({x - 1.08:.3f},{y + 1.5:.3f}) -- "
          f"({x - 1.0:.3f},{y + 1.56:.3f}) -- ({x - 0.665:.3f},{y + 1.3:.3f});\n")
    s += f"\\draw[otInk!75,line width=2.2pt,rounded corners=4pt] ({x + 0.68:.2f},{y + 1.3:.2f}) -- ({x + 1.0:.2f},{y + 1.3:.2f}) -- ({x + 1.0:.2f},{y + 0.4:.2f}) -- ({x + 0.7:.2f},{y + 0.4:.2f});\n"
    return s


FIGURES["en7_bouilloire"] = tikz(bouilloire(0.0, 0.0), rep(0.3, 0.1, 1.5, 0.1, "dépôt de calcaire", "west"), rep(0.45, 0.65, 1.5, 0.75, "vinaigre blanc", "west"))
FIGURES["ex7_cor"] = boites([("calcaire\\\\+ vinaigre", "otOrange!85!black"), ("dioxyde de carbone\\\\+ autres substances", "otNavy")], titres=("réactifs", "produits"))
CALC7, VIN7, M7 = 5, 100, 12
FIGURES["ex7_cor2"] = tikz(tableau_fig([["calcaire", f"${CALC7}$ g", f"${M7}$ g"], ["vinaigre", f"${VIN7}$ mL", f"${VIN7 * M7 // CALC7}$ mL"]], [1.9, 1.6, 1.8]),
                           lab(3.55, 0.35, f"$\\times {fr(M7 / CALC7, 1)}$", "legV", "south"), fleche(2.85, 0.3, 4.25, 0.3, "flV"))


def clous8(apres=False):
    s = ""
    # A : eau, air au-dessus, tube ouvert
    s += tube_v(0.0, 0.0, [(1.0, EAU_C)]) + clou(0.0, 0.08, apres, 1.25)
    # B : eau bouillie sous une couche d'huile, bouché
    s += tube_v(2.4, 0.0, [(1.0, EAU_C), (0.25, HUILE_C)]) + clou(2.4, 0.08, False, 0.8) + bouchon(2.4, 2.0)
    # C : air sec (produit qui absorbe l'eau au fond), bouché
    s += tube_v(4.8, 0.0, [], depot=0.25, graine=81) + clou(4.8, 0.28, False, 1.0) + bouchon(4.8, 2.0)
    for x, t in ((0.0, "A : eau\\\\et air"), (2.4, "B : eau bouillie\\\\sous l’huile"), (4.8, "C : air sec")):
        s += lab(x, -0.12, t, "leg", "north")
    if apres:
        s += lab(0.0, 2.15, "rouillé", "legR", "south") + lab(2.4, 2.3, "intact", "legB", "south") + lab(4.8, 2.3, "intact", "legB", "south")
    return tikz(s)


FIGURES["en8_clous"] = clous8()
FIGURES["ex8_cor"] = clous8(True)
FIGURES["ex8_cor2"] = tikz(tableau_fig([["tube", "eau ?", "air ?", "rouille ?"], ["A", "oui", "oui", "oui"], ["B", "oui", "non", "non"], ["C", "non", "oui", "non"]],
                                       [1.2, 1.3, 1.3, 1.7]))


def verre_retourne(x, y, w=1.1, h=1.3, buee=False):
    """Verre retourné (ouverture en bas, en y) ; buée : gouttelettes contre les parois et le fond."""
    s = f"\\draw[verre,line join=round] ({x - w / 2:.3f},{y:.3f}) -- ({x - w / 2 + 0.08:.3f},{y + h:.3f}) -- ({x + w / 2 - 0.08:.3f},{y + h:.3f}) -- ({x + w / 2:.3f},{y:.3f});\n"
    if buee:
        for k in range(6):
            yy = y + 0.35 + 0.15 * k
            dx = w / 2 - 0.08 * (yy - y) / h - 0.07
            s += f"\\fill[cyan!55!blue] ({x - dx:.3f},{yy:.3f}) circle (0.03);\n\\fill[cyan!55!blue] ({x + dx:.3f},{yy + 0.07:.3f}) circle (0.03);\n"
        for k in range(6):
            s += f"\\fill[cyan!55!blue] ({x - 0.32 + 0.13 * k:.3f},{y + h - 0.07:.3f}) circle (0.03);\n"
    return s


FIGURES["en9_bougie"] = tikz(bougie(0.0, 0.0, 0.8), verre_retourne(0.0, 1.55), rep(0.5, 2.4, 1.0, 2.6, "verre froid,\\\\retourné", "west"), rep(0.15, 0.4, 1.0, 0.4, "bougie", "west"))
FIGURES["ex9_cor"] = tikz(bougie(0.0, 0.0, 0.8), verre_retourne(0.0, 1.55, buee=True), rep(0.42, 2.2, 1.0, 2.5, "buée : de l’eau", "west"),
                          rep(0.15, 0.4, 1.0, 0.4, "bougie", "west"))


def coupelle_cu(x, y, bleu):
    s = f"\\filldraw[fill=otInk!14,draw=otInk!70,line width=0.7pt] ({x:.3f},{y:.3f}) ellipse (0.62 and 0.2);\n"
    return s + f"\\filldraw[fill={BLEU_CU if bleu else 'white'},draw=otInk!45,line width=0.4pt] ({x:.3f},{y + 0.03:.3f}) ellipse (0.45 and 0.12);\n"


FIGURES["ex9_cor2"] = tikz(coupelle_cu(0.0, 0.4, True), lab(0.0, -0.12, "sulfate de cuivre\\\\anhydre : bleu\\\\(eau)", "leg", "north"),
                           chaux(2.8, 0.0, True, graine=93), lab(2.8, -0.12, "eau de chaux :\\\\trouble (dioxyde\\\\de carbone)", "leg", "north"))


def moule(x, y, haut, fill, bulles_=False):
    s = f"\\fill[{fill}] ({x - 0.85:.2f},{y + 0.04:.2f}) rectangle ({x + 0.85:.2f},{y + haut:.2f});\n"
    if haut > 0.6:
        s += (f"\\fill[{fill}] ({x - 0.85:.2f},{y + haut:.2f}) .. controls ({x - 0.5:.2f},{y + haut + 0.3:.2f}) and ({x + 0.5:.2f},{y + haut + 0.3:.2f}) .. "
              f"({x + 0.85:.2f},{y + haut:.2f}) -- cycle;\n")
    if bulles_:
        g = random.Random(101)
        for _ in range(16):
            s += f"\\filldraw[fill=white,draw=brown!50!black,line width=0.3pt] ({g.uniform(x - 0.7, x + 0.7):.3f},{g.uniform(y + 0.12, y + haut - 0.05):.3f}) circle ({g.uniform(0.03, 0.06):.3f});\n"
    s += f"\\draw[otInk!75,line width=1.0pt] ({x - 0.9:.2f},{y + 0.65:.2f}) -- ({x - 0.9:.2f},{y:.2f}) -- ({x + 0.9:.2f},{y:.2f}) -- ({x + 0.9:.2f},{y + 0.65:.2f});\n"
    return s


FIGURES["en10_gateau"] = tikz(moule(0.0, 0.0, 0.3, PATE_C), lab(0.0, -0.12, "pâte crue\\\\avec levure chimique", "leg", "north"),
                              fleche(1.1, 0.45, 2.3, 0.45, "flN"), lab(1.7, 0.53, "four", "legN", "south"),
                              moule(3.4, 0.0, 0.85, GATEAU_C), lab(3.4, -0.12, "après $30$ min\\\\de cuisson", "leg", "north"))
FIGURES["ex10_cor"] = tikz(moule(0.0, 0.0, 0.85, GATEAU_C, True), rep(0.5, 0.5, 1.3, 0.6, "bulles de\\\\dioxyde de carbone", "west"),
                           lab(0.0, -0.12, "gâteau coupé", "leg", "north"))
FAR10, LEV10, FAR10B = 250, 11, 500
FIGURES["ex10_cor2"] = tikz(tableau_fig([["farine", f"${FAR10}$ g", f"${FAR10B}$ g"], ["levure", f"${LEV10}$ g", f"${LEV10 * FAR10B // FAR10}$ g"]], [1.7, 1.4, 1.5]),
                            fleche(2.5, 0.3, 3.75, 0.3, "flV"), lab(3.12, 0.35, "$\\times 2$", "legV", "south"))
