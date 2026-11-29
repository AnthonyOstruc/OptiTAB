# -*- coding: utf-8 -*-
"""Figures de la notion « L'air qui nous entoure » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : air = mélange (sur 5 molécules, environ 4 de diazote et 1 de dioxygène) ; une bille = une molécule ;
gaz : molécules éloignées, dans tout le récipient, très agitées ; la pression vient des chocs des molécules sur les
parois ; 1 L d'air a une masse d'environ 1,2 g (20 °C, pression normale) ; pressions, volumes, masses et solubilités
définis ici UNE fois et relus par verif_534.py. Les énoncés ne portent pas la réponse.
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


def air_seringue(n, x, y, vol, vol_max, L, graine, rs):
    """Molécules d'air : tirées une fois dans la seringue pleine (vol_max), puis rapprochées vers l'embout quand le
    piston descend à vol (abscisses multipliées par vol / vol_max) : avant et après, ce sont les MÊMES molécules."""
    for g in range(graine, graine + 500):
        base = disperse(n, x + 0.02, y + 0.02, x + vol_max * L / vol_max - 0.02, y + 0.68, g, dmin=0.3, r=rs)
        k = vol / vol_max
        pts = [(x + 0.02 + rs + 0.03 + (px - x - 0.02 - rs - 0.03) * k, py) for px, py in base]
        if all(math.hypot(a[0] - b[0], a[1] - b[1]) >= 2 * rs + 0.03 for i, a in enumerate(pts) for b in pts[i + 1:]):
            return pts
    raise AssertionError("aucune répartition possible")


def seringue(x, y, vol, contenu="air", n=8, graine=1, vol_max=60, L=2.4, pousse=False, legende=None, col_leg="leg"):
    """Seringue horizontale bouchée (embout à gauche) ; piston à vol mL ; renvoie (code, nombre de molécules)."""
    k = L / vol_max
    xp = x + vol * k
    s = ""
    if contenu == "eau":
        s += f"\\fill[{EAU}] ({x + 0.03:.2f},{y + 0.04:.2f}) rectangle ({xp:.3f},{y + 0.66:.2f});\n"
    rs = 0.1                                       # molécules plus petites dans la seringue (même dessin partout)
    if contenu == "air":
        pts = air_seringue(n, x, y, vol, vol_max, L, graine, rs)
    else:
        pts = desordonne(n, x + 0.02, y + 0.02, xp - x - 0.04, graine, r=rs, ymax=y + 0.68, essais=60, ecart=1.02)
    s += billes(pts, rs)
    s += f"\\draw[otInk!75,line width=0.8pt] ({x:.2f},{y:.2f}) rectangle ({x + L + 0.15:.2f},{y + 0.7:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({x + L + 0.15:.2f},{y - 0.18:.2f}) -- ({x + L + 0.15:.2f},{y + 0.7:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({x:.2f},{y + 0.27:.2f}) -- ({x - 0.25:.2f},{y + 0.3:.2f}) -- ({x - 0.25:.2f},{y + 0.4:.2f}) -- ({x:.2f},{y + 0.43:.2f});\n"
    s += f"\\filldraw[fill=black!70,draw=black!80,line width=0.5pt,rounded corners=1pt] ({x - 0.45:.2f},{y + 0.22:.2f}) rectangle ({x - 0.25:.2f},{y + 0.48:.2f});\n"
    for v in range(10, vol_max + 1, 10):
        s += f"\\draw[otInk!70,line width=0.45pt] ({x + v * k:.3f},{y + 0.7:.2f}) -- ({x + v * k:.3f},{y + 0.58:.2f});\n"
    for v in (0, 30):
        s += f"\\node[legP,anchor=south] at ({x + v * k:.3f},{y + 0.72:.2f}) {{{v}}};\n"
    s += f"\\node[legP,anchor=south west] at ({x + vol_max * k - 0.12:.3f},{y + 0.74:.2f}) {{{vol_max} mL}};\n"
    s += f"\\filldraw[fill=black!65,draw=black!80,line width=0.5pt] ({xp:.3f},{y + 0.04:.2f}) rectangle ({xp + 0.12:.3f},{y + 0.66:.2f});\n"
    xm = xp + 0.95                                  # tige de longueur fixe : la poignée suit le piston
    s += f"\\draw[otInk!75,line width=2.2pt] ({xp + 0.12:.3f},{y + 0.35:.2f}) -- ({xm:.3f},{y + 0.35:.2f});\n"
    s += f"\\draw[otInk!75,line width=1.4pt] ({xm:.3f},{y + 0.02:.2f}) -- ({xm:.3f},{y + 0.68:.2f});\n"
    if pousse:
        s += f"\\draw[otOrange!85!black,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({xm + 0.8:.2f},{y + 0.35:.2f}) -- ({xm + 0.13:.2f},{y + 0.35:.2f});\n"
    if legende:
        s += f"\\node[{col_leg},anchor=west] at ({x + L + 1.85:.2f},{y + 0.35:.2f}) {{{legende}}};\n"
    return s, len(pts)



# ###################################################################### PROPRE AU CHAPITRE
DIAZOTE, DIOXYGENE, CO2_ = "cyan!55!blue!45", "red!70", "otInk!45"
L_AIR = 1.2                                      # g par litre d'air (20 °C, pression normale)
PCT = {"diazote": 78, "dioxygène": 21, "autres": 1}


def air_pts(n_n2, n_o2, x0, y0, x1, y1, graine, dmin=0.5, r=R):
    """Molécules d'air réparties dans un rectangle ; les n_o2 premières sont du dioxygène (choix pseudo-aléatoire)."""
    pts = disperse(n_n2 + n_o2, x0, y0, x1, y1, graine, dmin=dmin, r=r)
    rnd = random.Random(graine + 100)
    idx = set(rnd.sample(range(len(pts)), n_o2))
    o2 = [p for k, p in enumerate(pts) if k in idx]
    n2 = [p for k, p in enumerate(pts) if k not in idx]
    return n2, o2


def air_code(n2, o2, r=R, fleches=False, centre=None, graine=3):
    s = billes(n2, r, DIAZOTE) + billes(o2, r, DIOXYGENE)
    if fleches:
        s += fleches_agitation(n2 + o2, 0.22, graine=graine, r=r, centre=centre)
    return s


def legende_air(x, y, pas=0.55, co2=False):
    s = bille(x, y, R, DIAZOTE) + f"\\node[leg,anchor=west] at ({x + 0.2:.2f},{y:.2f}) {{molécule de diazote}};\n"
    s += bille(x, y - pas, R, DIOXYGENE) + f"\\node[leg,anchor=west] at ({x + 0.2:.2f},{y - pas:.2f}) {{molécule de dioxygène}};\n"
    if co2:
        s += bille(x, y - 2 * pas, R, CO2_) + f"\\node[leg,anchor=west] at ({x + 0.2:.2f},{y - 2 * pas:.2f}) {{autre molécule}};\n"
    return s


def capteur(x, y, valeur, nom="pressiomètre", col="otInk"):
    """Pressiomètre électronique : boîtier, écran blanc, valeur affichée ; raccord à droite en (x + 0.8, y + 0.45)."""
    s = f"\\filldraw[fill=otNavy!70,draw=otNavy,line width=0.6pt,rounded corners=3pt] ({x - 1.05:.2f},{y:.2f}) rectangle ({x + 1.05:.2f},{y + 0.9:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({x - 0.92:.2f},{y + 0.18:.2f}) rectangle ({x + 0.92:.2f},{y + 0.72:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont,text={col}] at ({x:.2f},{y + 0.45:.2f}) {{{valeur}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def ballon_foot(x, y, r=0.55, col="otOrange!75"):
    s = f"\\filldraw[fill={col},draw=black!70,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"
    s += f"\\draw[black!65,line width=0.6pt] ({x - r:.3f},{y:.3f}) .. controls ({x - 0.3 * r:.3f},{y + 0.25 * r:.3f}) and ({x + 0.3 * r:.3f},{y + 0.25 * r:.3f}) .. ({x + r:.3f},{y:.3f});\n"
    s += f"\\draw[black!65,line width=0.6pt] ({x:.3f},{y + r:.3f}) .. controls ({x - 0.25 * r:.3f},{y + 0.3 * r:.3f}) and ({x - 0.25 * r:.3f},{y - 0.3 * r:.3f}) .. ({x:.3f},{y - r:.3f});\n"
    return s


def pompe(x, y, h=1.3):
    """Pompe à main verticale (corps, poignée, tuyau qui part vers la gauche), pied en (x, y)."""
    s = f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] ({x - 0.35:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y + 0.08:.2f});\n"
    s += f"\\filldraw[fill=green!45!black!55,draw=otInk!75,line width=0.6pt,rounded corners=1.5pt] ({x - 0.12:.2f},{y + 0.08:.2f}) rectangle ({x + 0.12:.2f},{y + h:.2f});\n"
    s += f"\\draw[otInk!75,line width=1.4pt] ({x:.2f},{y + h:.2f}) -- ({x:.2f},{y + h + 0.3:.2f});\n"
    s += f"\\filldraw[fill=black!70,draw=black!80,line width=0.5pt,rounded corners=1.5pt] ({x - 0.35:.2f},{y + h + 0.3:.2f}) rectangle ({x + 0.35:.2f},{y + h + 0.42:.2f});\n"
    return s


# ###################################################################### COURS
def camembert(cx=0.0, cy=0.0, r=1.25):
    """Secteurs dans le sens des aiguilles d'une montre à partir du haut ; étiquettes hors du disque."""
    s = ""
    a0 = 90.0
    parts = [("diazote", 78, "cyan!35"), ("dioxygène", 21, "red!40"), ("autres", 1, "otOrange!80")]
    milieux = {}
    for nom, p, c in parts:
        a1 = a0 - 360 * p / 100
        s += f"\\filldraw[fill={c},draw=white,line width=1pt] ({cx},{cy}) -- ({cx + r * math.cos(math.radians(a0)):.3f},{cy + r * math.sin(math.radians(a0)):.3f}) arc[start angle={a0:.2f},end angle={a1:.2f},radius={r}] -- cycle;\n"
        milieux[nom] = math.radians((a0 + a1) / 2)
        a0 = a1
    a = milieux["diazote"]
    s += f"\\draw[rappel] ({cx + 0.8 * r * math.cos(a):.3f},{cy + 0.8 * r * math.sin(a):.3f}) -- ({cx + 1.35 * r:.3f},{cy - 1.05 * r:.3f});\n"
    s += f"\\node[leg,anchor=west] at ({cx + 1.37 * r:.3f},{cy - 1.05 * r:.3f}) {{diazote : $78$ \\%}};\n"
    a = milieux["dioxygène"]
    s += f"\\draw[rappel] ({cx + 0.75 * r * math.cos(a):.3f},{cy + 0.75 * r * math.sin(a):.3f}) -- ({cx - 1.3 * r:.3f},{cy + 1.0 * r:.3f});\n"
    s += f"\\node[leg,anchor=east] at ({cx - 1.32 * r:.3f},{cy + 1.0 * r:.3f}) {{dioxygène :\\\\$21$ \\%}};\n"
    a = milieux["autres"]
    s += f"\\draw[rappel] ({cx + 0.97 * r * math.cos(a):.3f},{cy + 0.97 * r * math.sin(a):.3f}) -- ({cx + 1.0 * r:.3f},{cy + 1.2 * r:.3f});\n"
    s += f"\\node[leg,anchor=west] at ({cx + 1.02 * r:.3f},{cy + 1.2 * r:.3f}) {{autres gaz : $1$ \\%\\\\(argon, dioxyde\\\\de carbone…)}};\n"
    return tikz(s)
FIGURES["c_composition"] = camembert()


def modele_air_cours():
    n2, o2 = air_pts(12, 3, 0.0, 0.0, 3.0, 2.0, 21, dmin=0.5)
    s = boite_fermee(0.0, 0.0, 3.0, 2.0) + air_code(n2, o2, fleches=True, centre=(1.5, 1.0))
    s += legende_air(3.4, 1.4)
    s += "\\node[leg,anchor=north] at (1.5,-0.08) {$12$ molécules de diazote\\\\et $3$ de dioxygène : $4$ pour $1$};\n"
    COMPTES["c_modele_air"] = (len(n2), len(o2))
    return tikz(s)


FIGURES["c_modele_air"] = modele_air_cours()

# ---------------------------------------------------------------------- masse de l'air : ballon et pompe
M2_AV, V2_AJOUT = 600.0, 3.0
M2_AP = round(M2_AV + V2_AJOUT * L_AIR, 1)


def masse_ballon(apres, col="otInk", cours=False, titre_ap="après"):
    s = ballon_foot(0, 1.19) + balance(0, 0, f"${fr(M2_AV)}$ g", "avant")
    s += ballon_foot(4.0, 1.19) + balance(4.0, 0, apres, titre_ap, col)
    s += pompe(2.0, 0.0)
    s += "\\draw[otInk!70,line width=1.2pt] (2.0,0.5) .. controls (2.6,0.5) and (3.0,1.7) .. (3.45,1.45);\n"
    s += f"\\node[legN,anchor=south] at (2.0,1.85) {{on ajoute\\\\${fr(V2_AJOUT)}$ L d’air}};\n"
    return tikz(s)


FIGURES["c_masse"] = masse_ballon(f"${fr(M2_AP)}$ g")


# ---------------------------------------------------------------------- recueillir un gaz par déplacement d'eau
def recueil(v_gaz=None, v_max=250, lecture=False, cours=True):
    """Cuve à eau, éprouvette graduée retournée (0 mL en haut), tube relié à un ballon de baudruche."""
    k = 2.0 / v_max                                   # cm par mL dans l'éprouvette
    s = f"\\fill[{EAU}] (0.05,0.05) rectangle (3.75,0.95);\n\\draw[cyan!50!black,line width=0.6pt] (0.05,0.95) -- (3.75,0.95);\n"
    s += "\\draw[verre,line width=1pt] (0,1.25) -- (0,0) -- (3.8,0) -- (3.8,1.25);\n"
    xe, yb, yh = 2.6, 0.45, 2.75                     # éprouvette : ouverture en bas (yb), fond en haut (yh)
    yg = yh - (v_gaz or 0) * k
    s += f"\\fill[{EAU}] ({xe - 0.3:.2f},{yb:.2f}) rectangle ({xe + 0.3:.2f},{yg:.3f});\n"
    if v_gaz:
        s += f"\\draw[cyan!50!black,line width=0.6pt] ({xe - 0.3:.2f},{yg:.3f}) -- ({xe + 0.3:.2f},{yg:.3f});\n"
    s += f"\\draw[verre,line width=0.9pt] ({xe - 0.3:.2f},{yb:.2f}) -- ({xe - 0.3:.2f},{yh:.2f}) -- ({xe + 0.3:.2f},{yh:.2f}) -- ({xe + 0.3:.2f},{yb:.2f});\n"
    for v in range(50, v_max + 1, 50):
        yy = yh - v * k
        s += f"\\draw[otInk!70,line width=0.45pt] ({xe - 0.3:.2f},{yy:.3f}) -- ({xe - 0.14:.2f},{yy:.3f});\n"
    for v, t in ((0, "0 mL"), (100, "100"), (200, "200")):
        s += f"\\node[legP,anchor=east] at ({xe - 0.34:.2f},{yh - v * k:.3f}) {{{t}}};\n"
    for dy in (0.62, 0.95, 1.3):
        if yb + dy < yg - 0.08:
            s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.45pt] ({xe + 0.05 * (dy * 10 % 3 - 1):.2f},{yb + dy:.2f}) circle (0.05);\n"
    s += f"\\draw[otInk!75,line width=1.6pt] (-0.75,1.8) -- (0.4,1.8) -- (0.4,0.25) -- ({xe:.2f},0.25) -- ({xe:.2f},{yb + 0.12:.2f});\n"
    s += "\\filldraw[fill=red!60,draw=red!40!black,line width=0.6pt] (-1.25,1.8) ellipse (0.5 and 0.42);\n"
    s += "\\filldraw[fill=red!60,draw=red!40!black,line width=0.6pt] (-0.78,1.73) rectangle (-0.7,1.87);\n"
    if cours:
        s += f"\\draw[rappel] ({xe + 0.3:.2f},{yh - 0.2:.2f}) -- (3.3,{yh - 0.2:.2f});\n\\node[leg,anchor=west] at (3.32,{yh - 0.2:.2f}) {{gaz recueilli}};\n"
        s += f"\\draw[rappel] ({xe + 0.3:.2f},1.75) -- (3.3,1.75);\n\\node[leg,anchor=west] at (3.32,1.75) {{éprouvette graduée\\\\retournée}};\n"
        s += "\\node[leg,anchor=north] at (1.9,-0.06) {cuve à eau};\n"
        s += "\\node[leg,anchor=south] at (-1.25,2.25) {ballon};\n"
    if lecture:
        s += f"\\draw[otGreenDark,line width=0.8pt] ({xe + 0.32:.2f},{yg:.3f}) -- ({xe + 0.75:.2f},{yg + 0.55:.3f});\n"
        s += f"\\node[legV,anchor=west] at ({xe + 0.77:.2f},{yg + 0.55:.3f}) {{${v_gaz}$ mL de gaz}};\n"
    return s, yg


FIGURES["c_deplacement"] = tikz(recueil(150, cours=True)[0])


# ---------------------------------------------------------------------- pression : seringue reliée à un pressiomètre
def seringue_capteur(y, vol, p, n=8, graine=2, legende=None, col_p="otInk", pousse=False):
    s, nb = seringue(2.0, y, vol, "air", n, graine=graine, pousse=pousse, legende=legende)
    s += f"\\draw[otInk!75,line width=1.5pt] (1.55,{y + 0.35:.2f}) -- (1.05,{y + 0.35:.2f});\n"
    s += capteur(0.0, y - 0.1, p, nom=None, col=col_p)
    return s, nb


def pression_cours():
    a, na = seringue_capteur(1.6, 60, "$1\\,000$ hPa", legende="$60$ mL")
    b, nb = seringue_capteur(0.0, 30, "$2\\,000$ hPa", pousse=True, legende="$30$ mL")
    s = a + b + "\\node[leg,anchor=north] at (0,-0.2) {pressiomètre};\n"
    COMPTES["c_pression"] = (na, nb)
    return tikz(s)


FIGURES["c_pression"] = pression_cours()


def chocs_cours():
    s = ""
    for x0, n, g, titre in ((0.0, 6, 31, "peu de molécules :\\\\peu de chocs :\\\\pression faible"),
                            (3.6, 12, 32, "plus de molécules :\\\\plus de chocs :\\\\pression plus forte")):
        pts = disperse(n, x0, 0.0, x0 + 2.0, 2.0, g, dmin=0.45)
        s += boite_fermee(x0, 0.0, 2.0, 2.0) + billes(pts, col=DIAZOTE)
        for px, py in pts:                          # flèche vers la paroi la plus proche : choc
            d = {(-1, 0): px - x0, (1, 0): x0 + 2.0 - px, (0, -1): py, (0, 1): 2.0 - py}
            (ux, uy), dist = min(d.items(), key=lambda kv: kv[1])
            if dist < 0.6:
                s += f"\\draw[agit] ({px + ux * (R + 0.03):.3f},{py + uy * (R + 0.03):.3f}) -- ({px + ux * (dist - 0.02):.3f},{py + uy * (dist - 0.02):.3f});\n"
        s += f"\\node[leg,anchor=north] at ({x0 + 1.0:.2f},-0.08) {{{titre}}};\n"
    return tikz(s)


FIGURES["c_chocs"] = chocs_cours()

# ---------------------------------------------------------------------- pression et altitude
ALT = [(0, 1013, "$0$ m"), (2000, 800, "$2\\,000$ m"), (4808, 560, "mont Blanc"), (8849, 330, "Everest")]
KALT = 0.5 / 1000


def altitude(cor_valeurs=True):
    s = "\\draw[otInk!70,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (0,4.85);\n"
    s += "\\node[leg,anchor=south] at (0,4.9) {altitude};\n"
    s += "\\fill[otInk!22] (0.3,0) -- (1.75,2.404) -- (2.35,1.6) -- (3.3,4.4245) -- (4.6,0) -- cycle;\n"
    s += "\\fill[white] (1.55,2.07) -- (1.75,2.404) -- (1.98,2.1) -- (1.85,2.0) -- cycle;\n"
    s += "\\fill[white] (3.05,3.68) -- (3.3,4.4245) -- (3.52,3.68) -- (3.3,3.85) -- cycle;\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0.3,0) -- (1.75,2.404) -- (2.35,1.6) -- (3.3,4.4245) -- (4.6,0);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-0.1,0) -- (5.0,0);\n"
    for h, p, nom in ALT:
        y = h * KALT
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.1,{y:.3f}) -- (0.1,{y:.3f});\n\\node[legP,anchor=east] at (-0.14,{y:.3f}) {{{nom}}};\n"
        if cor_valeurs:
            ptxt = f"{p:,}".replace(",", "\\,")
            s += f"\\draw[rappel,dashed] (0.1,{y:.3f}) -- (5.05,{y:.3f});\n\\node[legN,anchor=west] at (5.1,{y:.3f}) {{${ptxt}$ hPa}};\n"
    return tikz(s)


FIGURES["c_altitude"] = altitude()


# ---------------------------------------------------------------------- dissolution d'un gaz : la bouteille d'eau gazeuse
def bouteille_gaz(x, y, ouverte=False, bulles_n=0, chaude=False, h=2.4):
    s = f"\\fill[{EAU}] ({x - 0.45:.2f},{y + 0.05:.2f}) rectangle ({x + 0.45:.2f},{y + h - 0.35:.2f});\n"
    s += f"\\draw[cyan!50!black,line width=0.6pt] ({x - 0.45:.2f},{y + h - 0.35:.2f}) -- ({x + 0.45:.2f},{y + h - 0.35:.2f});\n"
    s += (f"\\draw[otInk!70,line width=0.8pt,rounded corners=3pt] ({x - 0.14:.2f},{y + h + 0.6:.2f}) -- ({x - 0.14:.2f},{y + h + 0.3:.2f}) "
          f"-- ({x - 0.5:.2f},{y + h - 0.05:.2f}) -- ({x - 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y + h - 0.05:.2f}) "
          f"-- ({x + 0.14:.2f},{y + h + 0.3:.2f}) -- ({x + 0.14:.2f},{y + h + 0.6:.2f});\n")
    if ouverte:
        s += f"\\filldraw[fill=green!50!black!60,draw=green!30!black,line width=0.5pt] ({x + 0.35:.2f},{y + h + 0.75:.2f}) rectangle ({x + 0.71:.2f},{y + h + 0.95:.2f});\n"
        for k in range(3):
            xx = x - 0.12 + 0.12 * k
            s += f"\\draw[otInk!50,line width=0.6pt,-{{Stealth[length=1.5mm]}}] ({xx:.2f},{y + h + 0.65:.2f}) .. controls ({xx - 0.1:.2f},{y + h + 0.85:.2f}) and ({xx + 0.1:.2f},{y + h + 0.95:.2f}) .. ({xx:.2f},{y + h + 1.15:.2f});\n"
    else:
        s += f"\\filldraw[fill=green!50!black!60,draw=green!30!black,line width=0.5pt] ({x - 0.2:.2f},{y + h + 0.6:.2f}) rectangle ({x + 0.2:.2f},{y + h + 0.8:.2f});\n"
    rnd = random.Random(7 + bulles_n)
    for _ in range(bulles_n):
        bx, by = x + rnd.uniform(-0.36, 0.36), y + rnd.uniform(0.15, h - 0.5)
        s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.4pt] ({bx:.2f},{by:.2f}) circle ({rnd.uniform(0.03, 0.06):.3f});\n"
    return s


def solubilite_cours():
    s = bouteille_gaz(0.0, 0.0) + bouteille_gaz(3.2, 0.0, ouverte=True, bulles_n=16)
    s += "\\node[leg,anchor=north] at (0.0,-0.06) {fermée :\\\\le gaz reste\\\\dissous};\n"
    s += "\\node[leg,anchor=north] at (3.2,-0.06) {ouverte : des\\\\bulles de dioxyde\\\\de carbone};\n"
    return tikz(s)


FIGURES["c_solubilite"] = solubilite_cours()


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : l'air de la salle de classe
SALLE = (10, 8, 2.5)                                 # m
V_SALLE = SALLE[0] * SALLE[1] * SALLE[2]
V1 = {nom: V_SALLE * p / 100 for nom, p in PCT.items()}


def salle():
    k = 0.4
    L, P, H = SALLE[0] * k, SALLE[1] * k * 0.5, SALLE[2] * k
    dx, dy = P * math.cos(math.radians(30)), P * math.sin(math.radians(30))
    s = f"\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.8pt] (0,0) rectangle ({L:.2f},{H:.2f});\n"
    s += f"\\filldraw[fill=otNavy!12,draw=otInk!70,line width=0.8pt] (0,{H:.2f}) -- ({dx:.2f},{H + dy:.2f}) -- ({L + dx:.2f},{H + dy:.2f}) -- ({L:.2f},{H:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=otNavy!18,draw=otInk!70,line width=0.8pt] ({L:.2f},0) -- ({L + dx:.2f},{dy:.2f}) -- ({L + dx:.2f},{H + dy:.2f}) -- ({L:.2f},{H:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=brown!35,draw=brown!60!black,line width=0.5pt] (0.5,0) rectangle (0.85,0.8);\n"
    s += f"\\filldraw[fill=cyan!12,draw=otInk!60,line width=0.5pt] (1.6,0.35) rectangle (2.4,0.8);\n\\filldraw[fill=cyan!12,draw=otInk!60,line width=0.5pt] (2.8,0.35) rectangle (3.6,0.8);\n"
    s += f"\\node[leg,anchor=north] at ({L / 2:.2f},-0.06) {{${SALLE[0]}$ m}};\n"
    s += f"\\node[leg,anchor=east] at (-0.06,{H / 2:.2f}) {{${fr(SALLE[2])}$ m}};\n"
    s += f"\\node[leg,anchor=north west] at ({L + dx / 2 + 0.05:.2f},{dy / 2 - 0.02:.2f}) {{${SALLE[1]}$ m}};\n"
    return tikz(s)


FIGURES["en1_salle"] = salle()


def barres_volumes():
    k = 0.024
    s = ""
    for j, (nom, c) in enumerate((("diazote", "cyan!35"), ("dioxygène", "red!40"), ("autres", "otOrange!80"))):
        y = 1.2 - 0.6 * j
        v = V1[nom]
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{y:.2f}) rectangle ({max(v * k, 0.04):.3f},{y + 0.4:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.2:.2f}) {{{'autres gaz' if nom == 'autres' else nom}}};\n"
        s += f"\\node[legV,anchor=west] at ({max(v * k, 0.04) + 0.1:.3f},{y + 0.2:.2f}) {{${v:g}$ m³}};\n"
    s += f"\\node[leg,anchor=north] at (1.9,-0.1) {{volumes dans la salle de ${V_SALLE:g}$ m³}};\n"
    return tikz(s)


FIGURES["ex1_cor"] = barres_volumes()


def modele10():
    n2, o2 = air_pts(8, 2, 0.0, 0.0, 2.4, 2.0, 41, dmin=0.55)
    s = boite_fermee(0.0, 0.0, 2.4, 2.0) + air_code(n2, o2) + legende_air(2.8, 1.3)
    s += "\\node[leg,anchor=north] at (1.2,-0.08) {$8$ de diazote, $2$ de dioxygène};\n"
    COMPTES["ex1_cor2"] = (len(n2), len(o2))
    return tikz(s)


FIGURES["ex1_cor2"] = modele10()


# ---------------------------------------------------------------------- ex2 : le ballon de volley
M2E_AV, V2E = 260.0, 2.5
M2E_AP = round(M2E_AV + V2E * L_AIR, 1)
M_SALLE = V_SALLE * 1000 * L_AIR / 1000             # kg


def masse_ballon2(apres, col="otInk", cor=False):
    s = ballon_foot(0, 1.19, col="yellow!60") + balance(0, 0, f"${fr(M2E_AV)}$ g", "avant")
    s += ballon_foot(4.0, 1.19, col="yellow!60") + balance(4.0, 0, apres, "après", col)
    s += pompe(2.0, 0.0)
    s += "\\draw[otInk!70,line width=1.2pt] (2.0,0.5) .. controls (2.6,0.5) and (3.0,1.7) .. (3.45,1.45);\n"
    s += f"\\node[legN,anchor=south] at (2.0,1.85) {{on ajoute\\\\${fr(V2E)}$ L d’air}};\n"
    if cor:
        s += f"\\node[legV,anchor=north] at (2.0,-0.55) {{${fr(M2E_AP)} - {fr(M2E_AV)} = {fr(M2E_AP - M2E_AV)}$ g pour ${fr(V2E)}$ L d’air}};\n"
    return tikz(s)


FIGURES["en2_ballon"] = masse_ballon2("? g")
FIGURES["ex2_cor"] = masse_ballon2(f"${fr(M2E_AP)}$ g", "otGreenDark", cor=True)


def adultes():
    s = ""
    for k in range(4):
        s += personnage(0.5 + 0.9 * k, 0.0, 1.5, haut=["otOrange!75", "green!45!black!70", "otNavy!60", "red!50"][k])
        s += f"\\node[legP,anchor=north] at ({0.5 + 0.9 * k:.2f},-0.06) {{$60$ kg}};\n"
    s += f"\\node[legV,anchor=west] at (3.6,0.75) {{$4 \\times 60 = {4 * 60}$ kg :\\\\autant que l’air\\\\de la salle (${M_SALLE:g}$ kg)}};\n"
    return tikz(s)


FIGURES["ex2_cor2"] = adultes()


# ---------------------------------------------------------------------- ex3 : le bon modèle de l'air
MOD3 = {"A": "une seule sorte de molécules", "B": "serrées comme dans un liquide", "C": "juste", "D": "autant de dioxygène que de diazote"}


def quatre_modeles(cor=False):
    s = ""
    pos = {"A": (0.0, 3.5), "B": (2.5, 3.5), "C": (0.0, 0.0), "D": (2.5, 0.0)}
    for lettre, (x0, y0) in pos.items():
        w = 2.0
        if lettre == "A":
            pts = disperse(10, x0, y0, x0 + w, y0 + w, 51, dmin=0.45)
            code = billes(pts, col=DIAZOTE)
        elif lettre == "B":
            pts = desordonne(10, x0, y0, w, 52)
            rnd = random.Random(5)
            idx = set(rnd.sample(range(10), 2))
            code = billes([p for k, p in enumerate(pts) if k not in idx], col=DIAZOTE) + billes([pts[k] for k in idx], col=DIOXYGENE)
        elif lettre == "C":
            n2, o2 = air_pts(8, 2, x0, y0, x0 + w, y0 + w, 53, dmin=0.45)
            code = air_code(n2, o2)
            COMPTES["en3_C"] = (len(n2), len(o2))
        else:
            n2, o2 = air_pts(5, 5, x0, y0, x0 + w, y0 + w, 54, dmin=0.45)
            code = air_code(n2, o2)
            COMPTES["en3_D"] = (len(n2), len(o2))
        cadre = "otGreenDark" if (cor and lettre == "C") else "otInk!70"
        s += f"\\draw[{cadre},line width={'1.4' if cor and lettre == 'C' else '0.8'}pt] ({x0:.2f},{y0:.2f}) rectangle ({x0 + w:.2f},{y0 + w:.2f});\n" + code
        if cor:
            st = "legV" if lettre == "C" else "legR"
            txt = {"A": "A : faux, une\\\\seule sorte\\\\de molécules", "B": "B : faux,\\\\serrées comme\\\\un liquide",
                   "C": "C : juste", "D": "D : faux,\\\\trop de\\\\dioxygène"}[lettre]
            s += f"\\node[{st},anchor=north] at ({x0 + w / 2:.2f},{y0 - 0.06:.2f}) {{{txt}}};\n"
        else:
            s += f"\\node[leg,anchor=north] at ({x0 + w / 2:.2f},{y0 - 0.06:.2f}) {{modèle {lettre}}};\n"
    s += bille(0.2, 5.95, R, DIAZOTE) + "\\node[leg,anchor=west] at (0.4,5.95) {diazote};\n"
    s += bille(2.7, 5.95, R, DIOXYGENE) + "\\node[leg,anchor=west] at (2.9,5.95) {dioxygène};\n"
    return tikz(s)


FIGURES["en3_modeles"] = quatre_modeles()
FIGURES["ex3_cor"] = quatre_modeles(cor=True)


def modele_annote():
    n2, o2 = air_pts(8, 2, 0.0, 0.0, 2.6, 2.2, 53, dmin=0.6)
    s = boite_fermee(0.0, 0.0, 2.6, 2.2) + air_code(n2, o2, fleches=True, centre=(1.3, 1.1))
    s += "\\draw[rappel] (1.5,1.2) -- (3.0,1.95);\n\\node[leg,anchor=west] at (3.02,1.95) {entre les molécules :\\\\du vide};\n"
    s += "\\node[leg,anchor=west] at (3.02,0.55) {molécules éloignées,\\\\en désordre,\\\\très agitées};\n"
    s += "\\node[leg,anchor=north] at (1.3,-0.08) {$4$ molécules de diazote\\\\pour $1$ de dioxygène};\n"
    return tikz(s)


FIGURES["ex3_cor2"] = modele_annote()


# ---------------------------------------------------------------------- ex4 : comprimer l'air d'une seringue
V4 = [60, 50, 40, 30]
P4 = [1000, 1200, 1500, 2000]
FIGURES["en4_seringue"] = tikz(seringue_capteur(0.0, 60, "$1\\,000$ hPa")[0],
                               "\\node[leg,anchor=north] at (0,-0.2) {pressiomètre};\n")


def graphe4():
    pts = [(v, p) for v, p in zip(V4, P4)]
    courbe_ = [(v, 60000 / v) for v in range(20, 61, 2)]
    extra = "\\addplot[only marks,mark=*,mark size=1.8pt,otNavy] coordinates {" + " ".join(f"({v},{p})" for v, p in pts) + "};\n"
    extra += "\\addplot[red!70!black,line width=0.6pt,dashed] coordinates {(20,3000)};\n"
    extra += "\\node[legR,anchor=west] at (axis cs:21,3000) {prévision : $3\\,000$ hPa à $20$ mL};\n"
    extra += "\\addplot[only marks,mark=o,mark size=2.2pt,red!70!black] coordinates {(20,3000)};\n"
    return courbe([(courbe_, "otNavy!60", "0.9pt")], 65, 0, 3400, "0,10,...,60", "0,500,...,3000",
                  xlabel="volume $V$ (mL)", ylabel="pression $p$ (hPa)", extra=extra)


FIGURES["ex4_cor"] = graphe4()


def modeles4():
    a, na = seringue(0.5, 1.5, 60, "air", 8, graine=12, legende="$60$ mL : $1\\,000$ hPa", col_leg="legN")
    b, nb = seringue(0.5, 0.0, 30, "air", 8, graine=12, pousse=True, legende="$30$ mL : $2\\,000$ hPa,\\\\deux fois plus de chocs", col_leg="legV")
    COMPTES["ex4_cor2"] = (na, nb)
    return tikz(a, b)


FIGURES["ex4_cor2"] = modeles4()


# ---------------------------------------------------------------------- ex5 : le pneu de vélo
P5_BAR, V5_POMPE = 3.5, 5.0


def cadran(x, y, p_bar, r=0.9):
    s = f"\\filldraw[fill=white,draw=otInk!80,line width=1.2pt] ({x},{y}) circle ({r});\n"
    for b in range(0, 7):
        a = math.radians(225 - b * 45)
        s += f"\\draw[otInk!80,line width=0.7pt] ({x + 0.8 * r * math.cos(a):.3f},{y + 0.8 * r * math.sin(a):.3f}) -- ({x + 0.95 * r * math.cos(a):.3f},{y + 0.95 * r * math.sin(a):.3f});\n"
        s += f"\\node[legP] at ({x + 0.62 * r * math.cos(a):.3f},{y + 0.62 * r * math.sin(a):.3f}) {{{b}}};\n"
        if b < 6:
            am = math.radians(225 - b * 45 - 22.5)
            s += f"\\draw[otInk!60,line width=0.4pt] ({x + 0.87 * r * math.cos(am):.3f},{y + 0.87 * r * math.sin(am):.3f}) -- ({x + 0.95 * r * math.cos(am):.3f},{y + 0.95 * r * math.sin(am):.3f});\n"
    a = math.radians(225 - p_bar * 45)
    s += f"\\draw[red!75!black,line width=1.2pt] ({x},{y}) -- ({x + 0.72 * r * math.cos(a):.3f},{y + 0.72 * r * math.sin(a):.3f});\n"
    s += f"\\fill[otInk] ({x},{y}) circle (0.05);\n\\node[legP] at ({x},{y - 0.3 * r:.3f}) {{bar}};\n"
    return s
def roue(x, y, r=1.1):
    s = f"\\draw[black!80,line width=4pt] ({x},{y}) circle ({r});\n\\draw[otInk!55,line width=1.2pt] ({x},{y}) circle ({r - 0.13:.2f});\n"
    for k in range(12):
        a = math.radians(15 + 30 * k)
        s += f"\\draw[otInk!45,line width=0.35pt] ({x},{y}) -- ({x + (r - 0.15) * math.cos(a):.3f},{y + (r - 0.15) * math.sin(a):.3f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] ({x},{y}) circle (0.1);\n"
    return s


def pneu5(cor=False):
    s = roue(0.0, 1.2) + pompe(2.2, 0.0, 1.5) + cadran(3.75, 1.15, P5_BAR)
    s += "\\draw[otInk!70,line width=1.2pt] (2.2,0.5) .. controls (1.6,0.4) and (1.1,0.0) .. (0.5,0.2);\n"
    s += "\\draw[otInk!70,line width=1.2pt] (2.55,0.04) -- (3.75,0.04) -- (3.75,0.25);\n"
    if cor:
        s += f"\\node[legV,anchor=west] at (4.75,1.15) {{${fr(P5_BAR)}$ bar\\\\$= 3\\,500$ hPa}};\n"
    else:
        s += "\\node[leg,anchor=west] at (4.75,1.15) {manomètre\\\\de la pompe};\n"
    return tikz(s)
FIGURES["en5_pneu"] = pneu5()
FIGURES["ex5_cor"] = pneu5(cor=True)


def pneu_modeles():
    s = ""
    for x0, n, g, titre in ((0.0, 6, 61, "pneu mou :\\\\peu de\\\\molécules"), (3.4, 15, 62, "pneu gonflé :\\\\beaucoup plus\\\\de molécules")):
        pts = disperse(n, x0, 0.0, x0 + 2.2, 1.6, g, dmin=0.36)
        s += boite_fermee(x0, 0.0, 2.2, 1.6) + air_code(*air_split(pts, g))
        s += f"\\node[leg,anchor=north] at ({x0 + 1.1:.2f},-0.08) {{{titre}}};\n"
    s += "\\draw[flN] (2.4,0.8) -- (3.25,0.8);\n"
    return tikz(s)


def air_split(pts, graine):
    rnd = random.Random(graine)
    n_o2 = round(len(pts) / 5)
    idx = set(rnd.sample(range(len(pts)), n_o2))
    return [p for k, p in enumerate(pts) if k not in idx], [p for k, p in enumerate(pts) if k in idx]


FIGURES["ex5_cor2"] = pneu_modeles()


# ---------------------------------------------------------------------- ex6 : mesurer la masse d'un litre d'air
M6_AV, M6_AP, V6 = 18.50, 18.28, 180
FIGURES["en6_recueil"] = tikz(recueil(V6, cours=False)[0], "\\node[leg,anchor=north] at (1.9,-0.06) {cuve à eau};\n")
FIGURES["ex6_cor"] = tikz(recueil(V6, cours=False, lecture=True)[0])


def baudruche(x, y, r=0.5):
    s = f"\\filldraw[fill=red!60,draw=red!40!black,line width=0.6pt] ({x:.2f},{y + r * 0.95:.3f}) ellipse ({r * 0.85:.3f} and {r * 0.95:.3f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] ({x - 0.14:.2f},{y:.2f}) rectangle ({x + 0.14:.2f},{y + 0.08:.2f});\n"
    return s


def balances6():
    s = baudruche(0, 0.63) + balance(0, 0, f"${fr(M6_AV, 2)}$ g", "avant")
    s += baudruche(3.8, 0.63, 0.47) + balance(3.8, 0, f"${fr(M6_AP, 2)}$ g", "après")
    s += "\\draw[flN] (1.2,1.2) -- (2.6,1.2);\n\\node[legN,anchor=south] at (1.9,1.3) {$180$ mL\\\\d’air sortis};\n"
    s += f"\\node[legV,anchor=north] at (1.9,-0.55) {{${fr(M6_AV, 2)} - {fr(M6_AP, 2)} = {fr(M6_AV - M6_AP, 2)}$ g}};\n"
    return tikz(s)
FIGURES["ex6_cor2"] = balances6()

# ---------------------------------------------------------------------- ex7 : l'eau gazeuse
CO2_SOL = [(0, 3.35), (10, 2.32), (20, 1.69), (30, 1.26), (40, 0.97)]
T7_FRIGO, T7_CHAUD = 5, 30


def interp(tab, x):
    for (a, fa), (b, fb) in zip(tab, tab[1:]):
        if a <= x <= b:
            return fa + (fb - fa) * (x - a) / (b - a)
    raise ValueError(x)


def graphe7(cor=False):
    extra = ""
    if cor:
        for t, col in ((T7_FRIGO, "otGreenDark"), (T7_CHAUD, "red!70!black")):
            v = interp(CO2_SOL, t)
            extra += f"\\draw[{col},line width=0.7pt,dashed] (axis cs:{t},0) -- (axis cs:{t},{v:.3f}) -- (axis cs:0,{v:.3f});\n"
        extra += f"\\node[legV,anchor=south west] at (axis cs:6,2.9) {{$5$ °C : environ $2{{,}}8$ g/L}};\n"
        extra += f"\\node[legR,anchor=south east] at (axis cs:40,1.7) {{$30$ °C :\\\\environ $1{{,}}3$ g/L}};\n"
    return courbe([(CO2_SOL, "otNavy", "1.2pt")], 42, 0, 3.8, "0,10,...,40", "0,0.5,...,3.5",
                  xlabel="température $\\theta$ (°C)", ylabel="gaz dissous (g/L)", extra=extra, points=True)


FIGURES["en7_courbe"] = graphe7()
FIGURES["ex7_cor"] = graphe7(cor=True)


def bouteilles7():
    s = bouteille_gaz(0.0, 0.0, ouverte=True, bulles_n=5) + bouteille_gaz(3.4, 0.0, ouverte=True, bulles_n=22)
    s += f"\\node[legB,anchor=north] at (0.0,-0.06) {{sortie du frigo\\\\($5$ °C) :\\\\peu de bulles}};\n"
    s += f"\\node[legR,anchor=north] at (3.4,-0.06) {{oubliée au soleil\\\\($30$ °C) :\\\\beaucoup de bulles}};\n"
    return tikz(s)


FIGURES["ex7_cor2"] = bouteilles7()

# ---------------------------------------------------------------------- ex8 : le dioxygène dissous et les poissons
O2_SOL = [(0, 14.6), (10, 11.3), (20, 9.1), (30, 7.6), (40, 6.4)]
SEUIL8, V8_AQUA = 7.0, 60
T8_LIMITE = 30 + 10 * (7.6 - SEUIL8) / (7.6 - 6.4)


def graphe8(cor=False):
    extra = ""
    if cor:
        extra += f"\\draw[red!70!black,line width=0.8pt,dashed] (axis cs:0,{SEUIL8}) -- (axis cs:42,{SEUIL8});\n"
        extra += f"\\node[legR,anchor=north west] at (axis cs:1,5.8) {{besoin des truites :\\\\$7$ mg/L au moins}};\n"
        extra += f"\\draw[otGreenDark,line width=0.7pt,dashed] (axis cs:{T8_LIMITE:.1f},{SEUIL8}) -- (axis cs:{T8_LIMITE:.1f},0);\n"
        extra += f"\\node[legV,anchor=south west] at (axis cs:{T8_LIMITE + 0.6:.1f},1.0) {{$35$ °C}};\n"
        extra += "\\draw[otNavy,line width=0.7pt,dashed] (axis cs:20,9.1) -- (axis cs:0,9.1);\n\\draw[otNavy,line width=0.7pt] (axis cs:20,8.7) -- (axis cs:20,9.5);\n"
        extra += "\\node[legN,anchor=south west] at (axis cs:1,9.6) {$9{,}1$ mg/L};\n"
    return courbe([(O2_SOL, "otNavy", "1.2pt")], 42, 0, 17.5, "0,10,...,40", "0,2,...,16",
                  xlabel="température $\\theta$ (°C)", ylabel="dioxygène dissous (mg/L)", extra=extra, points=True)


FIGURES["en8_courbe"] = graphe8()
FIGURES["ex8_cor"] = graphe8(cor=True)


def poisson(x, y, s_=1.0, col="otOrange!75", sens=1):
    s = f"\\filldraw[fill={col},draw=otInk!70,line width=0.5pt] ({x - sens * 0.35 * s_:.3f},{y:.3f}) .. controls ({x - sens * 0.1 * s_:.3f},{y + 0.22 * s_:.3f}) and ({x + sens * 0.25 * s_:.3f},{y + 0.18 * s_:.3f}) .. ({x + sens * 0.4 * s_:.3f},{y:.3f}) .. controls ({x + sens * 0.25 * s_:.3f},{y - 0.18 * s_:.3f}) and ({x - sens * 0.1 * s_:.3f},{y - 0.22 * s_:.3f}) .. ({x - sens * 0.35 * s_:.3f},{y:.3f}) -- cycle;\n"
    s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.5pt] ({x - sens * 0.35 * s_:.3f},{y:.3f}) -- ({x - sens * 0.55 * s_:.3f},{y + 0.15 * s_:.3f}) -- ({x - sens * 0.55 * s_:.3f},{y - 0.15 * s_:.3f}) -- cycle;\n"
    s += f"\\fill[black] ({x + sens * 0.24 * s_:.3f},{y + 0.04 * s_:.3f}) circle ({0.03 * s_:.3f});\n"
    return s


def aquarium():
    s = f"\\fill[{EAU}] (0.05,0.05) rectangle (3.95,1.9);\n\\draw[cyan!50!black,line width=0.6pt] (0.05,1.9) -- (3.95,1.9);\n"
    s += "\\draw[verre,line width=1.1pt] (0,2.2) -- (0,0) -- (4.0,0) -- (4.0,2.2);\n"
    s += poisson(1.3, 1.1) + poisson(2.7, 0.6, 0.9, "red!45", -1)
    s += "\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.5pt] (3.35,0.05) rectangle (3.55,0.18);\n"
    s += "\\draw[otInk!70,line width=1.1pt] (3.45,0.18) -- (3.45,0.45);\n\\draw[otInk!70,line width=1.1pt] (3.45,0.18) .. controls (3.5,1.2) and (3.75,2.4) .. (4.6,2.4);\n"
    for k, dy in enumerate((0.55, 0.85, 1.15, 1.45, 1.75)):
        s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.4pt] ({3.42 + 0.04 * (k % 2):.2f},{dy:.2f}) circle (0.05);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (4.6,2.15) rectangle (5.4,2.65);\n"
    s += "\\node[leg,anchor=south] at (5.0,2.7) {pompe à air};\n"
    s += "\\draw[rappel] (3.5,1.0) -- (4.4,1.0);\n\\node[leg,anchor=west] at (4.42,1.0) {bulles d’air :\\\\du dioxygène\\\\se dissout};\n"
    return tikz(s)


FIGURES["ex8_cor2"] = aquarium()

# ---------------------------------------------------------------------- ex9 : le sachet de chips en montagne
P9_BAS, P9_HAUT, H9 = 1013, 800, 2000


def sachet(x, y, gonfle=False):
    e = 0.55 if gonfle else 0.3
    s = (f"\\filldraw[fill=yellow!55,draw=otOrange!80!black,line width=0.8pt] ({x - 0.8:.2f},{y + 1.6:.2f}) -- ({x + 0.8:.2f},{y + 1.6:.2f}) "
         f".. controls ({x + 0.8 + e:.2f},{y + 1.0:.2f}) and ({x + 0.8 + e:.2f},{y + 0.6:.2f}) .. ({x + 0.8:.2f},{y:.2f}) -- ({x - 0.8:.2f},{y:.2f}) "
         f".. controls ({x - 0.8 - e:.2f},{y + 0.6:.2f}) and ({x - 0.8 - e:.2f},{y + 1.0:.2f}) .. ({x - 0.8:.2f},{y + 1.6:.2f}) -- cycle;\n")
    s += f"\\draw[otOrange!80!black,line width=0.6pt] ({x - 0.8:.2f},{y + 1.5:.2f}) -- ({x + 0.8:.2f},{y + 1.5:.2f});\n\\draw[otOrange!80!black,line width=0.6pt] ({x - 0.8:.2f},{y + 0.1:.2f}) -- ({x + 0.8:.2f},{y + 0.1:.2f});\n"
    s += f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.5pt] ({x:.2f},{y + 0.8:.2f}) circle (0.28);\n"
    return s


def chips():
    s = sachet(0.0, 0.0) + sachet(3.4, 0.0, gonfle=True)
    s += f"\\node[leg,anchor=north] at (0.0,-0.06) {{au bord de la mer\\\\(${P9_BAS:,}$ hPa)}};\n".replace(f"{P9_BAS:,}", "1\\,013")
    s += f"\\node[leg,anchor=north] at (3.4,-0.06) {{à ${H9:,}$ m d’altitude\\\\(${P9_HAUT}$ hPa)}};\n".replace(f"{H9:,}", "2\\,000")
    s += "\\draw[flN] (1.3,0.8) -- (2.3,0.8);\n"
    return tikz(s)


FIGURES["en9_chips"] = chips()


def disperse_hors(n, cadre, exclu, graine, dmin=0.42, r=R):
    """Molécules réparties dans le cadre mais en dehors du rectangle « exclu » (meilleur candidat parmi 60)."""
    x0, y0, x1, y1 = cadre
    ex0, ey0, ex1, ey1 = exclu
    rnd = random.Random(graine)
    pts = []
    while len(pts) < n:
        cands = []
        while len(cands) < 60:
            x, y = rnd.uniform(x0 + r + 0.03, x1 - r - 0.03), rnd.uniform(y0 + r + 0.03, y1 - r - 0.03)
            if not (ex0 - r < x < ex1 + r and ey0 - r < y < ey1 + r):
                cands.append((x, y))
        x, y = max(cands, key=lambda c: min((math.hypot(c[0] - a_, c[1] - b_) for a_, b_ in pts), default=9))
        assert not pts or min(math.hypot(x - a_, y - b_) for a_, b_ in pts) >= dmin, "place insuffisante"
        pts.append((x, y))
    return pts


def chips_modeles():
    s = ""
    for x0, n_ext, g, titre, (bx0, by0, bx1, by1) in (
            (0.0, 12, 71, "en bas : beaucoup\\\\de chocs dehors", (0.55, 0.5, 2.25, 1.9)),
            (3.6, 7, 72, "en altitude : moins de\\\\chocs dehors, le sachet\\\\gonfle", (0.35, 0.3, 2.45, 2.1))):
        dedans = disperse(6, x0 + bx0, by0, x0 + bx1, by1, g, dmin=0.5)
        s += f"\\draw[otOrange!80!black,line width=1.2pt] ({x0 + bx0:.2f},{by0:.2f}) rectangle ({x0 + bx1:.2f},{by1:.2f});\n"
        dehors = disperse_hors(n_ext, (x0, 0.0 if g == 71 else -0.25, x0 + 2.8, 2.4 if g == 71 else 2.65),
                               (x0 + bx0 - 0.15, by0 - 0.15, x0 + bx1 + 0.15, by1 + 0.15), g + 10, dmin=0.42)
        s += billes(dedans, col=DIAZOTE) + billes(dehors, col=DIAZOTE)
        COMPTES[f"ex9_dedans_{g}"] = len(dedans)
        COMPTES[f"ex9_dehors_{g}"] = len(dehors)
        COMPTES[f"ex9_sachet_{g}"] = round((bx1 - bx0) * (by1 - by0), 2)
        s += f"\\node[leg,anchor=north] at ({x0 + 1.4:.2f},-0.35) {{{titre}}};\n"
    s += "\\node[legN,anchor=south] at (3.2,2.75) {dans le sachet : les mêmes $6$ molécules};\n"
    return tikz(s)
FIGURES["ex9_cor"] = chips_modeles()
FIGURES["ex9_cor2"] = altitude()

# ---------------------------------------------------------------------- ex10 : respirer dans une salle fermée
V10_RESP, F10, O2_IN, O2_EX, CO2_EX, N10 = 0.5, 15, 21, 16, 4, 30


def tubes_chaux(cor=False):
    s = ""
    for x, nom, trouble in ((0.0, "A : air de la salle\\\\(pompe)", False), (3.2, "B : air expiré\\\\(on souffle)", True)):
        col = "otInk!22" if (cor and trouble) else "cyan!8"
        s += f"\\fill[{col}] ({x - 0.3:.2f},0.05) rectangle ({x + 0.3:.2f},1.0);\n"
        s += f"\\draw[verre,line width=0.9pt] ({x - 0.3:.2f},1.9) -- ({x - 0.3:.2f},0.25) arc[start angle=180,end angle=360,radius=0.3] -- ({x + 0.3:.2f},1.9);\n"
        s += f"\\draw[otInk!70,line width=1.4pt] ({x:.2f},2.3) -- ({x:.2f},0.25);\n"
        for dy in (0.45, 0.7):
            s += f"\\filldraw[fill=white,draw=cyan!45!black,line width=0.4pt] ({x + 0.08:.2f},{dy:.2f}) circle (0.05);\n"
        st = ("legR" if trouble else "legV") if cor else "leg"
        txt = nom if not cor else (nom.split(" :")[0] + (" : l’eau de chaux\\\\se trouble" if trouble else " : reste\\\\limpide"))
        s += f"\\node[{st},anchor=north] at ({x:.2f},-0.06) {{{txt}}};\n"
    s += "\\draw[rappel] (0.3,0.6) -- (0.85,0.6);\n\\node[leg,anchor=west] at (0.87,0.6) {eau de\\\\chaux};\n" if not cor else ""
    return tikz(s)


FIGURES["en10_chaux"] = tubes_chaux()
FIGURES["ex10_cor"] = tubes_chaux(cor=True)


def barres10():
    k = 0.15
    s = ""
    for j, (nom, a, b) in enumerate((("dioxygène", O2_IN, O2_EX), ("dioxyde de carbone", 0.04, CO2_EX))):
        y = 1.6 - 1.25 * j
        s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.35:.2f}) {{{nom}}};\n"
        for i, (v, c, t) in enumerate(((a, "otNavy!35", "inspiré"), (b, "red!40", "expiré"))):
            yy = y + 0.45 - 0.45 * i
            s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] (0,{yy - 0.17:.2f}) rectangle ({max(v * k, 0.03):.3f},{yy + 0.17:.2f});\n"
            s += f"\\node[legP,anchor=west] at ({max(v * k, 0.03) + 0.08:.3f},{yy:.2f}) {{{t} : ${fr(v, 2) if v < 1 else v}$ \\%}};\n"
    return tikz(s)


FIGURES["ex10_cor2"] = barres10()
