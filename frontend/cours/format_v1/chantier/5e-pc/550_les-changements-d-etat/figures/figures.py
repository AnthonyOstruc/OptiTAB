# -*- coding: utf-8 -*-
"""Figures de la notion « Les changements d'état » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : noms des six changements d'état (triangle) ; paliers de température d'un corps pur (eau : 0 °C et 100 °C) et absence de palier pour un mélange (eau salée) ; masse conservée, volume de l'eau augmenté d'environ 9 % en gelant (100 mL → 109 cm³) ; test de l'eau au sulfate de cuivre anhydre (blanc → bleu) ; évaporation (toute température, surface) ≠ ébullition (100 °C, tout le liquide) ; ébullition plus basse en altitude.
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


# ###################################################################### PROPRE AU CHAPITRE (changements d'état, 5e)
GLACE_C = "cyan!8"
BLEU_CU = "blue!55!cyan!70"


def coupelle(x, y, couleur="white", tache=None, nom=None):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt] ({x:.2f},{y:.2f}) ellipse (0.62 and 0.2);\n"
    s += f"\\filldraw[fill={couleur},draw=otInk!45,line width=0.4pt] ({x:.2f},{y + 0.03:.2f}) ellipse (0.45 and 0.12);\n"
    if tache:
        s += f"\\fill[{tache}] ({x + 0.05:.2f},{y + 0.03:.2f}) ellipse (0.2 and 0.07);\n"
    if nom:
        s += lab(x, y - 0.3, nom, "leg", "north")
    return s


def compte_gouttes(x, y):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.6pt] ({x - 0.07:.2f},{y + 0.3:.2f}) -- ({x - 0.02:.2f},{y:.2f}) -- ({x + 0.02:.2f},{y:.2f}) -- ({x + 0.07:.2f},{y + 0.3:.2f}) -- cycle;\n"
    s += f"\\filldraw[fill=red!45,draw=otInk!75,line width=0.6pt,rounded corners=2pt] ({x - 0.11:.2f},{y + 0.3:.2f}) rectangle ({x + 0.11:.2f},{y + 0.62:.2f});\n"
    return s


def glacon(x, y, a=0.45):
    return cube3d(x, y, a, GLACE_C, "cyan!4", "cyan!16")


# ###################################################################### COURS
FIGURES["c_triangle"] = triangle()


def evap_ebul(numeros=None):
    s = f"\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.7pt] (0,0) ellipse (0.9 and 0.18);\n\\fill[{EAU_C}] (0,0.03) ellipse (0.62 and 0.1);\n"
    for dx in (-0.35, 0.05, 0.45):
        s += (f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({dx:.2f},0.3) .. controls ({dx + 0.12:.2f},0.5) and ({dx - 0.12:.2f},0.65) .. ({dx:.2f},0.85);\n")
    s += lab(0.0, -0.35, "évaporation : à toute\\\\température, en surface,\\\\lentement", "leg", "north")
    s += casserole(4.4, 0.0, larg=1.6, haut=0.9, eau=0.65, bulles=True)
    s += thermometre(4.8, 0.25, 1.6, 0.85) + lab(5.0, 1.7, "$100$ °C", "legR", "west")
    s += lab(4.4, -0.55, "ébullition : à $100$ °C\\\\pour l’eau, bulles dans\\\\tout le liquide", "leg", "north")
    return tikz(s)


FIGURES["c_ebullition"] = evap_ebul()
PALIERS = (0, 100)
CHAUFF = [(0, -10), (2, 0), (8, 0), (18, 100), (25, 100)]
FIGURES["c_courbe_chauffage"] = graphe_t([(CHAUFF, "red!70!black")], 26, -20, 120, "0,5,...,25", "-20,0,20,...,100",
                                         extra="\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:0,0) -- (axis cs:8,0);\n"
                                               "\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:0,100) -- (axis cs:18,100);\n",
                                         legende="deux paliers : à $0$ °C (la glace fond)\\\\et à $100$ °C (l’eau bout)")
EAU_PURE = [(0, 20), (6, 0), (16, 0), (20, -8)]
EAU_SALEE = [(0, 20), (6, -1), (12, -4.5), (20, -9)]
NOMS5 = ("\\node[legB,anchor=west] at (axis cs:20.4,-8) {eau pure};\n\\node[legO,anchor=west] at (axis cs:20.4,-11.5) {eau salée};\n")
FIGURES["c_courbe_solid"] = graphe_t([(EAU_PURE, "blue!65!black"), (EAU_SALEE, "otOrange!85!black")], 20, -12, 24, "0,4,...,20", "-10,-5,...,20",
                                     extra=NOMS5, legende="corps pur : palier ; mélange : pas de palier")
M_GL = 150


def masse_fusion(apres=True, inconnu=False):
    s = balance2(0.0, 0.0, f"${M_GL}$ g") + bocal(0.0, 0.88, 1.0, 1.1, None)
    s += glacon(-0.35, 0.92) + glacon(0.02, 0.92, 0.38)
    s += lab(0.0, -0.15, "avant : glaçons", "leg", "north")
    s += balance2(3.2, 0.0, "?" if inconnu else f"${M_GL}$ g") + bocal(3.2, 0.88, 1.0, 1.1, None)
    if apres:
        s += f"\\fill[{EAU_C}] (2.73,0.91) rectangle (3.67,1.22);\n"
    s += lab(3.2, -0.15, "après : eau liquide", "leg", "north")
    return s


def bocal(x, y, w=1.3, h=1.7, fill=None):
    s = ""
    if fill:
        s += f"\\fill[{fill}] ({x - w / 2 + 0.03:.2f},{y + 0.03:.2f}) rectangle ({x + w / 2 - 0.03:.2f},{y + h - 0.03:.2f});\n"
    s += f"\\draw[verre] ({x - w / 2:.2f},{y:.2f}) rectangle ({x + w / 2:.2f},{y + h:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] ({x - w / 2 - 0.08:.2f},{y + h:.2f}) rectangle ({x + w / 2 + 0.08:.2f},{y + h + 0.14:.2f});\n"
    return s


FIGURES["c_masse"] = tikz(masse_fusion(), lab(1.6, -0.75, "bocal fermé : la masse ne change pas", "legV", "north"))
V_EAU, V_GLACE = 100, 109


def eprouvette_glace(x, y, v, v_max, k, pas, pas_lab):
    """Éprouvette contenant de la glace : surface plate (pas de ménisque) au niveau v."""
    s = eprouvette_g(x, y, 0, v_max, k, pas, pas_lab).replace("\\draw[blue!55!black,line width=0.7pt]", "\\draw[draw=none]")
    s = f"\\fill[{GLACE_C}] ({x - 0.35:.3f},{y:.3f}) rectangle ({x + 0.35:.3f},{y + v * k:.3f});\n" + s
    s += f"\\draw[cyan!55!blue,line width=0.8pt] ({x - 0.35:.3f},{y + v * k:.3f}) -- ({x + 0.35:.3f},{y + v * k:.3f});\n"
    return s


def volume_gel(cor=True, vg=V_GLACE):
    s = eprouvette_g(0.0, 0.0, V_EAU, 120, 0.028, 2, 20)
    s += eprouvette_glace(3.6, 0.0, vg, 120, 0.028, 2, 20)
    s += lab(0.0, -0.3, f"eau liquide :\\\\${V_EAU}$ mL", "leg", "north")
    s += lab(3.6, -0.3, f"après congélation :\\\\{'environ $' + str(vg) + '$ cm$^3$' if cor else '?'}", "leg", "north")
    s += fleche(1.15, 1.7, 2.45, 1.7, "flB") + lab(1.8, 1.8, "on la\\\\congèle", "legB", "south")
    return s


FIGURES["c_volume"] = tikz(volume_gel(), lab(1.8, -1.3, "en gelant, l’eau prend plus de place", "legV", "north"))


def test_eau(resultats=None, noms=("eau",)):
    s = ""
    for k, nom in enumerate(noms):
        x = 2.2 * k
        bleu = resultats is not None and resultats[k]
        s += coupelle(x, 0.0, "white", BLEU_CU if bleu else None)
        s += compte_gouttes(x + 0.05, 0.7)
        s += lab(x, -0.3, nom, "leg", "north")
    return s


FIGURES["c_test"] = tikz(coupelle(0.0, 0.0, "white"), lab(0.0, -0.3, "sulfate de cuivre\\\\anhydre : blanc", "leg", "north"),
                         fleche(0.9, 0.0, 1.9, 0.0, "flN"), lab(1.4, 0.12, "+ eau", "legN", "south"),
                         coupelle(2.8, 0.0, "white", BLEU_CU), lab(2.8, -0.3, "il devient\\\\bleu", "legB", "north"),
                         lab(1.4, -1.25, "test de l’eau : le sulfate de cuivre anhydre bleuit", "legV", "north"))


def glace_flotte():
    s = becher2(0.0, 0.0, 0.9, EAU_C, 1.3, 1.3)
    s += f"\\filldraw[fill={GLACE_C},draw=otInk!70,line width=0.6pt] (-0.25,0.75) rectangle (0.25,1.15);\n"
    s += f"\\draw[blue!55!black,line width=0.8pt] (-0.62,0.9) -- (-0.25,0.9) (0.25,0.9) -- (0.62,0.9);\n"
    s += lab(0.9, 0.95, "le glaçon flotte : à volume égal,\\\\la glace a une masse plus petite\\\\que l’eau liquide", "leg", "west")
    return tikz(s)


FIGURES["c_glace_flotte"] = glace_flotte()

# ###################################################################### EXERCICES
def situations1(numeros=True):
    s = becher2(0.0, 0.0, 0.5, EAU_C, 0.9, 1.0) + glacon(-0.18, 0.5, 0.36)
    s += "\\draw[otInk!70,line width=0.7pt] (1.6,1.35) -- (3.2,1.35);\n"
    s += "\\filldraw[fill=blue!25,draw=otInk!70,line width=0.6pt] (2.05,1.35) -- (2.75,1.35) -- (2.85,1.1) -- (2.7,1.1) -- (2.7,0.45) -- (2.1,0.45) -- (2.1,1.1) -- (1.95,1.1) -- cycle;\n"
    s += "\\filldraw[fill=cyan!8,draw=otInk!70,line width=0.8pt] (3.9,0.2) rectangle (4.9,1.35);\n"
    s += "".join(f"\\fill[cyan!45!blue!45] ({4.05 + 0.18 * (k % 5):.2f},{0.4 + 0.22 * (k // 5):.2f}) circle (0.035);\n" for k in range(20))
    s += "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.8pt] (5.6,0.2) rectangle (7.0,0.6);\n"
    s += "".join(f"\\filldraw[fill={EAU_C},draw=otInk!50,line width=0.4pt] ({5.7 + 0.33 * k:.2f},0.28) rectangle ({5.95 + 0.33 * k:.2f},0.52);\n" for k in range(4))
    for x, t in ((0.0, "1. glaçon dans\\\\un verre d’eau"), (2.4, "2. linge\\\\qui sèche"), (4.4, "3. miroir\\\\embué"), (6.3, "4. bac au\\\\congélateur")):
        s += lab(x, -0.15, t, "leg", "north")
    return s


FIGURES["en1_situations"] = tikz(situations1())
FIGURES["ex1_cor"] = triangle(surligne=("fusion", "vaporisation", "liquéfaction", "solidification"),
                              reperes={"fusion": "1", "vaporisation": "2", "liquéfaction": "3", "solidification": "4"}, legende=False)
FIGURES["ex1_cor2"] = tikz(tableau_fig([["situation", "changement d’état"], ["1. glaçon", "fusion (solide $\\to$ liquide)"], ["2. linge", "vaporisation (liquide $\\to$ gaz)"],
                                        ["3. miroir", "liquéfaction (gaz $\\to$ liquide)"], ["4. congélateur", "solidification (liquide $\\to$ solide)"]], [2.8, 5.6]))
LIQ2 = ("A : eau du robinet", "B : huile", "C : jus de citron")
RES2 = (True, False, True)


def coupelles2(res=None):
    s = ""
    for k, nom in enumerate(LIQ2):
        x = 2.5 * k
        bleu = res is not None and res[k]
        s += coupelle(x, 0.0, "white", BLEU_CU if bleu else None) + compte_gouttes(x + 0.05, 0.6)
        s += lab(x, -0.3, nom.replace(" : ", " :\\\\"), "leg", "north")
    return s


FIGURES["en2_coupelles"] = tikz(coupelles2())
FIGURES["ex2_cor"] = tikz(coupelles2(RES2), lab(2.5, -1.35, "A et C : bleu (ils contiennent de l’eau) ; B : reste blanc", "legV", "north"))
FIGURES["ex2_cor2"] = tikz(carte([("sulfate de cuivre anhydre blanc", "leg"), ("+ un liquide qui contient de l’eau", "leg"), ("il devient bleu", "legB")],
                                 titre="test de l’eau", larg=6.0))


def situations3():
    s = f"\\filldraw[fill={EAU_C},draw=blue!50!black,line width=0.6pt] (0,0.15) ellipse (0.8 and 0.15);\n" + soleil(0.6, 1.3, 0.25)
    s += casserole(2.6, 0.0, larg=1.3, haut=0.8, eau=0.55, bulles=True)
    s += "\\draw[otInk!70,line width=0.7pt] (4.6,1.35) -- (5.8,1.35);\n\\filldraw[fill=red!25,draw=otInk!70,line width=0.6pt] (4.9,1.35) rectangle (5.5,0.55);\n"
    s += bouilloire_mini(7.4, 0.0)
    for x, t in ((0.0, "1. flaque\\\\au soleil"), (2.6, "2. casserole\\\\sur le feu"), (5.2, "3. serviette\\\\qui sèche"), (7.6, "4. bouilloire\\\\qui siffle")):
        s += lab(x, -0.55 if x == 2.6 else -0.15, t, "leg", "north")
    return tikz(s)


def bouilloire_mini(x, y):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.8pt,rounded corners=5pt] ({x - 0.55:.2f},{y:.2f}) rectangle ({x + 0.55:.2f},{y + 0.9:.2f});\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.7pt] ({x + 0.5:.2f},{y + 0.5:.2f}) -- ({x + 0.95:.2f},{y + 1.0:.2f}) -- ({x + 1.02:.2f},{y + 0.93:.2f}) -- ({x + 0.55:.2f},{y + 0.32:.2f}) -- cycle;\n"
    return s


FIGURES["en3_situations"] = situations3()
FIGURES["ex3_cor"] = tikz(tableau_fig([["situation", "vaporisation"], ["1. flaque", "évaporation"], ["2. casserole", "ébullition"],
                                       ["3. serviette", "évaporation"], ["4. bouilloire", "ébullition"]], [2.8, 2.8]))
FIGURES["ex3_cor2"] = tikz(tableau_fig([["", "évaporation", "ébullition"], ["température", "toute température", "$100$ °C pour l’eau"],
                                        ["où ?", "en surface", "dans tout\\\\le liquide (bulles)"], ["vitesse", "lente", "rapide"]], [2.6, 3.2, 3.1]))
CH4 = [(0, -20), (4, 0), (12, 0), (18, 30)]
FIGURES["en4_graphe"] = graphe_t([(CH4, "red!70!black")], 20, -25, 35, "0,2,...,20", "-20,-10,...,30")
FIGURES["ex4_cor"] = graphe_t([(CH4, "red!70!black")], 20, -25, 35, "0,2,...,20", "-20,-10,...,30",
                              extra="\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:4,-25) -- (axis cs:4,0);\n\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:12,-25) -- (axis cs:12,0);\n",
                              legende="palier de $4$ à $12$ min à $0$ °C : la glace fond")
FIGURES["ex4_cor2"] = tikz(tableau_fig([["durée", "état de l’eau"], ["de $0$ à $4$ min", "solide (glace)"], ["de $4$ à $12$ min", "solide et liquide"],
                                        ["après $12$ min", "liquide"]], [2.8, 3.2]))
A5 = [(0, 20), (6, 0), (16, 0), (20, -8)]
B5 = [(0, 20), (6, -1), (12, -4.5), (20, -9)]
NOMS_AB = ("\\node[legB,anchor=west] at (axis cs:20.4,-8) {A};\n\\node[legO,anchor=west] at (axis cs:20.4,-11.5) {B};\n")
FIGURES["en5_courbes"] = graphe_t([(A5, "blue!65!black"), (B5, "otOrange!85!black")], 20, -12, 24, "0,4,...,20", "-10,-5,...,20", extra=NOMS_AB)
FIGURES["ex5_cor"] = graphe_t([(A5, "blue!65!black"), (B5, "otOrange!85!black")], 20, -12, 24, "0,4,...,20", "-10,-5,...,20",
                              extra=NOMS_AB + "\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:6,-12) -- (axis cs:6,0);\n\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:16,-12) -- (axis cs:16,0);\n",
                              legende="A : palier à $0$ °C, corps pur ; B : pas de palier, mélange")
FIGURES["ex5_cor2"] = tikz(tableau_fig([["liquide", "palier ?", "conclusion"], ["A", "oui, à $0$ °C", "corps pur (eau)"], ["B", "non", "mélange"]], [1.6, 2.6, 2.8]))
M6, VG6, VE6 = 162, 27, 25
FIGURES["en6_glacon"] = tikz(balance2(0.0, 0.0, f"${M6}$ g") + bocal(0.0, 0.88, 1.0, 1.1) + glacon(-0.25, 0.92, 0.5),
                             lab(0.0, -0.15, "avant : un glaçon\\\\dans un bocal fermé", "leg", "north"),
                             balance2(3.2, 0.0, "?") + bocal(3.2, 0.88, 1.0, 1.1) + f"\\fill[{EAU_C}] (2.73,0.91) rectangle (3.67,1.12);\n",
                             lab(3.2, -0.15, "après la fusion", "leg", "north"))
FIGURES["ex6_cor"] = tikz(balance2(0.0, 0.0, f"${M6}$ g") + bocal(0.0, 0.88, 1.0, 1.1) + glacon(-0.25, 0.92, 0.5),
                          balance2(3.2, 0.0, f"${M6}$ g") + bocal(3.2, 0.88, 1.0, 1.1) + f"\\fill[{EAU_C}] (2.73,0.91) rectangle (3.67,1.12);\n",
                          lab(1.6, -0.2, "la masse ne change pas : $162$ g", "legV", "north"))
FIGURES["ex6_cor2"] = tikz(tableau_fig([["", "glaçon", "eau obtenue"], ["masse", "$25$ g", "$25$ g"], ["volume", "$27$ cm$^3$", "$25$ mL"]], [1.8, 2.0, 2.4]))


def bouteille_gel(cassee=False):
    s = bouteille(0.0, 0.0, 0.92, EAU_C if not cassee else GLACE_C, h=2.0, w=0.9)
    if cassee:
        s += "\\draw[red!70!black,line width=0.9pt] (0.45,0.5) -- (0.25,0.75) -- (0.42,0.95) -- (0.2,1.2);\n"
        s += "\\draw[red!70!black,line width=0.9pt] (-0.45,0.35) -- (-0.22,0.55) -- (-0.4,0.8);\n"
    return s


FIGURES["en7_bouteille"] = tikz(bouteille_gel(), lab(0.0, -0.15, "avant : $1$ L\\\\d’eau liquide", "leg", "north"),
                                fleche(0.75, 1.0, 2.75, 1.0, "flB"), lab(1.75, 0.88, "au\\\\congélateur", "legB", "north"),
                                "\\begin{scope}[shift={(3.5,0)}]\n", bouteille_gel(True), "\\end{scope}\n",
                                lab(3.5, -0.15, "après : la bouteille\\\\a éclaté", "leg", "north"))
FIGURES["ex7_cor"] = tikz(volume_gel(True, 109).replace("$100$ mL", "$100$ mL").replace("environ $109$ cm$^3$", "environ $109$ cm$^3$"),
                          lab(1.8, -1.3, "$100$ mL d’eau donnent environ $109$ cm$^3$ de glace", "legV", "north"))
FIGURES["ex7_cor2"] = tikz(tableau_fig([["", "eau liquide", "glace"], ["masse", "$1$ kg", "$1$ kg"], ["volume", "$1$ L", "environ $1{,}09$ L"]], [1.8, 2.3, 2.9]))
EB8 = [(0, 20), (8, 100), (16, 100)]
FIGURES["en8_ebullition"] = graphe_t([(EB8, "red!70!black")], 16, 0, 115, "0,2,...,16", "0,20,...,100")
FIGURES["ex8_cor"] = graphe_t([(EB8, "red!70!black")], 16, 0, 115, "0,2,...,16", "0,20,...,100",
                              extra="\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:8,0) -- (axis cs:8,100);\n",
                              legende="à partir de $8$ min : palier à $100$ °C, l’eau bout")
FIGURES["ex8_cor2"] = tikz(tableau_fig([["lieu (altitude)", "l’eau bout à"], ["bord de mer ($0$ m)", "$100$ °C"], ["station de ski\\\\($2~000$ m)", "environ $93$ °C"],
                                        ["sommet du mont Blanc\\\\($4~800$ m)", "environ $85$ °C"]], [4.5, 2.8]))


def cycle(numeros=True, noms=False):
    s = "\\fill[cyan!30] (-0.5,0) rectangle (2.5,0.4);\n\\draw[blue!55!black,line width=0.8pt] (-0.5,0.4) -- (2.5,0.4);\n"
    s += "\\filldraw[fill=brown!25,draw=brown!60!black,line width=0.7pt,line join=round] (2.5,0) -- (4.6,2.4) -- (6.8,0) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otInk!45,line width=0.6pt,line join=round] (4.05,1.77) -- (4.6,2.4) -- (5.15,1.8) -- (4.85,1.9) -- (4.6,1.75) -- (4.3,1.9) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.9pt] (-0.5,0) -- (6.8,0);\n"
    for dx, dy, r in ((2.4, 2.9, 0.3), (2.8, 3.05, 0.4), (3.25, 2.9, 0.32)):
        s += f"\\fill[otInk!15] ({dx:.2f},{dy:.2f}) circle ({r});\n"
    s += "\\draw[flR] (0.8,0.6) -- (1.9,2.5);\n"
    s += "".join(f"\\draw[blue!55!black,line width=0.6pt] ({x:.2f},2.45) -- ({x - 0.1:.2f},2.15);\n" for x in (2.45, 2.75, 3.05))
    s += "\\draw[flB] (3.4,2.75) -- (4.2,2.6);\n"
    s += "\\draw[flR] (5.4,1.6) .. controls (5.9,1.0) and (5.6,0.5) .. (5.2,0.25);\n"
    if numeros:
        for x, y, n in ((1.05, 1.75, "1"), (2.0, 3.55, "2"), (3.8, 3.0, "3"), (6.0, 1.2, "4")):
            s += f"\\node[num] at ({x:.2f},{y:.2f}) {{{n}}};\n"
    if noms:
        s += lab(1.0, 1.4, "1 vaporisation", "legR", "east") + lab(2.8, 3.5, "2 liquéfaction", "legB", "south")
        s += lab(3.85, 3.0, "3 solidification", "legB", "west") + lab(6.1, 1.2, "4 fusion", "legR", "west")
    return s


FIGURES["en9_cycle"] = tikz(cycle(), lab(3.1, -0.15, "1 : l’eau de mer passe dans l’air ; 2 : le nuage se forme ;\\\\3 : la neige se forme en altitude ;\\\\4 : la neige fond au printemps", "leg", "north"))
FIGURES["ex9_cor"] = tikz(cycle(numeros=False, noms=True))
FIGURES["ex9_cor2"] = tikz(tableau_fig([["étape", "changement d’état"], ["1", "vaporisation (liquide $\\to$ gaz)"], ["2", "liquéfaction (gaz $\\to$ liquide)"],
                                        ["3", "solidification (liquide $\\to$ solide)"], ["4", "fusion (solide $\\to$ liquide)"]], [1.4, 5.8]))
GEL10 = [(0, 20), (30, 0), (90, 0), (120, -18)]
FIGURES["en10_graphe"] = graphe_t([(GEL10, "blue!65!black")], 120, -25, 25, "0,15,...,120", "-20,-10,...,20")
FIGURES["ex10_cor"] = graphe_t([(GEL10, "blue!65!black")], 120, -25, 25, "0,15,...,120", "-20,-10,...,20",
                               extra="\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:30,-25) -- (axis cs:30,0);\n\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:90,-25) -- (axis cs:90,0);\n",
                               legende="palier de $30$ à $90$ min à $0$ °C : l’eau se solidifie")
FIGURES["ex10_cor2"] = glace_flotte()
