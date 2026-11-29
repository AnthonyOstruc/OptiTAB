# -*- coding: utf-8 -*-
"""Figures de la notion « Les actions mécaniques » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : niveau 5e : on parle d'action mécanique (jamais de « force » ni de newton, pas de flèche représentant une action) ; les pointillés fléchés montrent seulement le sens du mouvement ; diagramme objet-interactions : trait plein = contact, pointillés = à distance ; aimants : pôles identiques se repoussent, pôles différents s'attirent ; l'acier (fer) est attiré, pas l'aluminium ni le bois.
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


# ###################################################################### PROPRE AU CHAPITRE (actions mécaniques, 5e : sans « force » ni newton)
PEAU_C, BOIS_C, DOIGT_C = "orange!25!yellow!30", "brown!45!orange!50", "brown!35!orange!45"


def bulle(x, y, txt, w=1.5, h=0.62, col="otNavy!8"):
    return (f"\\filldraw[fill={col},draw=otNavy,line width=0.8pt,rounded corners=8pt] ({x - w / 2:.2f},{y - h / 2:.2f}) rectangle ({x + w / 2:.2f},{y + h / 2:.2f});\n"
            f"\\node[legN] at ({x:.2f},{y:.2f}) {{{txt}}};\n")


def lien(x1, y1, x2, y2, contact=True):
    st = "solid" if contact else "dashed"
    return f"\\draw[otInk!80,line width=1.3pt,{st}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"


def larg_b(nom, w=1.5):
    return max(w, 0.19 * len(nom) + 0.45)


def doi(objets, liens, legende=True, w=1.5):
    """Diagramme objet-interactions : objets {nom: (x, y)}, le premier est l'objet étudié ; liens [(a, b, contact)]."""
    s = ""
    for k, (nom, (x, y)) in enumerate(objets.items()):
        s += bulle(x, y, nom, w=larg_b(nom, w), col="otOrange!18" if k == 0 else "otNavy!8")
    for a, b, c in liens:
        (x1, y1), (x2, y2) = objets[a], objets[b]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        wa, wb = larg_b(a, w) / 2, larg_b(b, w) / 2
        ta = min(wa / abs(ux) if abs(ux) > 1e-9 else 9, 0.31 / abs(uy) if abs(uy) > 1e-9 else 9)
        tb = min(wb / abs(ux) if abs(ux) > 1e-9 else 9, 0.31 / abs(uy) if abs(uy) > 1e-9 else 9)
        s += lien(x1 + ux * (ta + 0.06), y1 + uy * (ta + 0.06), x2 - ux * (tb + 0.06), y2 - uy * (tb + 0.06), c)
    if legende:
        xs = min(x for x, y in objets.values()) - 0.6
        ys = min(y for x, y in objets.values()) - 0.85
        s += lien(xs, ys, xs + 0.7, ys, True) + f"\\node[legP,anchor=west] at ({xs + 0.8:.2f},{ys:.2f}) {{action de contact}};\n"
        s += lien(xs + 3.6, ys, xs + 4.3, ys, False) + f"\\node[legP,anchor=west] at ({xs + 4.4:.2f},{ys:.2f}) {{action à distance}};\n"
    return tikz(s)


# ---------------------------------------------------------------- objets dessinés
def sol(x1, x2, y=0.0, col="otInk!20"):
    return (f"\\fill[{col}] ({x1:.2f},{y - 0.2:.2f}) rectangle ({x2:.2f},{y:.2f});\n"
            f"\\draw[otInk!70,line width=0.8pt] ({x1:.2f},{y:.2f}) -- ({x2:.2f},{y:.2f});\n")


def ballon(x, y, r=0.3):
    s = f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r});\n"
    s += f"\\fill[otInk!80] ({x:.3f},{y:.3f}) circle ({0.28 * r:.3f});\n"
    for a in (90, 162, 234, 306, 18):
        s += f"\\fill[otInk!80] ({x + 0.78 * r * math.cos(math.radians(a)):.3f},{y + 0.78 * r * math.sin(math.radians(a)):.3f}) circle ({0.16 * r:.3f});\n"
    return s


def chaussure(x, y, s_=1.0):
    """Chaussure, pointe vers la droite, semelle en y ; la pointe est en (x + 0,55 s, y + 0,1 s)."""
    pts = [(-0.45, 0.0), (0.45, 0.0), (0.6, 0.08), (0.55, 0.2), (0.1, 0.28), (-0.1, 0.55), (-0.45, 0.55)]
    return ("\\filldraw[fill=otNavy!70,draw=otInk!85,line width=0.6pt,rounded corners=2pt] " + " -- ".join(f"({x + a * s_:.3f},{y + b * s_:.3f})" for a, b in pts)
            + " -- cycle;\n" + f"\\draw[otInk!60,line width=2.2pt] ({x - 0.3 * s_:.3f},{y + 0.55 * s_:.3f}) -- ({x - 0.3 * s_:.3f},{y + 1.0 * s_:.3f});\n")


def main_(x, y, sens=1, s_=1.0):
    """Main ouverte, paume tournée vers la droite (sens = 1) : bout des doigts en (x, y)."""
    s = ""
    for k in range(4):
        yy = y - 0.12 * s_ + 0.08 * k * s_
        s += f"\\draw[{DOIGT_C},line width={3.2 * s_:.1f}pt,line cap=round] ({x - sens * 0.38 * s_:.3f},{yy:.3f}) -- ({x - sens * 0.05 * s_:.3f},{yy:.3f});\n"
    s += f"\\filldraw[fill={PEAU_C},draw=brown!60!black,line width=0.5pt,rounded corners=3pt] ({x - sens * 0.75 * s_:.3f},{y - 0.2 * s_:.3f}) rectangle ({x - sens * 0.36 * s_:.3f},{y + 0.22 * s_:.3f});\n"
    s += f"\\fill[otOrange!60] ({x - sens * 1.15 * s_:.3f},{y - 0.14 * s_:.3f}) rectangle ({x - sens * 0.75 * s_:.3f},{y + 0.16 * s_:.3f});\n"
    return s


def caisse(x, y, w=1.1, h=0.8):
    return f"\\filldraw[fill={BOIS_C},draw=brown!60!black,line width=0.8pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"


def aimant_barre(x, y, ordre="NS", L=1.2, h=0.32):
    """Aimant droit horizontal (gauche → droite : pôles dans l'ordre donné)."""
    col = {"N": "red!30", "S": "blue!22"}
    s = ""
    for k, p in enumerate(ordre):
        xx = x + k * L / 2
        s += f"\\filldraw[fill={col[p]},draw=otInk!75,line width=0.6pt] ({xx:.3f},{y:.3f}) rectangle ({xx + L / 2:.3f},{y + h:.3f});\n"
        s += f"\\node[font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,text=otInk] at ({xx + L / 4:.3f},{y + h / 2:.3f}) {{{p}}};\n"
    return s


def aimant_u(x, y):
    """Aimant en U, ouverture vers le bas, pôles en (x ± 0,3, y)."""
    s = f"\\draw[red!60,line width=7pt] ({x - 0.3:.2f},{y + 0.25:.2f}) -- ({x - 0.3:.2f},{y + 0.6:.2f}) arc[start angle=180,end angle=0,radius=0.3] -- ({x + 0.3:.2f},{y + 0.25:.2f});\n"
    s += f"\\draw[otInk!35,line width=7pt] ({x - 0.3:.2f},{y + 0.0:.2f}) -- ({x - 0.3:.2f},{y + 0.25:.2f});\n\\draw[otInk!35,line width=7pt] ({x + 0.3:.2f},{y + 0.0:.2f}) -- ({x + 0.3:.2f},{y + 0.25:.2f});\n"
    return s


def trombone(x, y):
    return (f"\\draw[otInk!75,line width=1pt,rounded corners=2pt] ({x:.2f},{y - 0.1:.2f}) -- ({x + 0.5:.2f},{y - 0.1:.2f}) -- ({x + 0.5:.2f},{y + 0.1:.2f}) "
            f"-- ({x + 0.05:.2f},{y + 0.1:.2f}) -- ({x + 0.05:.2f},{y - 0.04:.2f}) -- ({x + 0.42:.2f},{y - 0.04:.2f});\n")


def livre(x, y, w=1.6, h=0.35):
    s = f"\\filldraw[fill=otNavy!45,draw=otNavy,line width=0.8pt,rounded corners=1pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"
    return s + f"\\fill[white] ({x + 0.06:.2f},{y + 0.06:.2f}) rectangle ({x + w - 0.04:.2f},{y + 0.11:.2f});\n"


def table_(x, y, w=2.4, h=1.0):
    s = f"\\filldraw[fill={BOIS_C},draw=brown!60!black,line width=0.8pt] ({x:.2f},{y - 0.15:.2f}) rectangle ({x + w:.2f},{y:.2f});\n"
    for dx in (0.15, w - 0.3):
        s += f"\\filldraw[fill={BOIS_C},draw=brown!60!black,line width=0.6pt] ({x + dx:.2f},{y - h:.2f}) rectangle ({x + dx + 0.15:.2f},{y - 0.15:.2f});\n"
    return s


def raquette(x, y, ang=0):
    """Raquette : centre du tamis en (x, y), manche vers le bas-gauche (angle ang en degrés)."""
    return (f"\\begin{{scope}}[rotate around={{{ang}:({x:.2f},{y:.2f})}}]\n"
            f"\\filldraw[fill=otInk!6,draw=red!55!black,line width=1.2pt] ({x:.2f},{y:.2f}) ellipse (0.28 and 0.4);\n"
            f"\\draw[otInk!30,line width=0.3pt] ({x - 0.2:.2f},{y:.2f}) -- ({x + 0.2:.2f},{y:.2f}) ({x:.2f},{y - 0.3:.2f}) -- ({x:.2f},{y + 0.3:.2f});\n"
            f"\\draw[otInk!80,line width=2.6pt] ({x:.2f},{y - 0.4:.2f}) -- ({x:.2f},{y - 0.95:.2f});\n\\end{{scope}}\n")


def balle_t(x, y, r=0.1):
    return f"\\filldraw[fill=yellow!70!green,draw=otInk!70,line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r});\n"


def pomme(x, y, r=0.15):
    return (f"\\filldraw[fill=red!65,draw=red!40!black,line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r});\n"
            f"\\draw[brown!60!black,line width=0.8pt] ({x:.3f},{y + r:.3f}) -- ({x + 0.03:.3f},{y + r + 0.08:.3f});\n")


def arbre(x, y):
    s = f"\\fill[brown!55!black] ({x - 0.1:.2f},{y:.2f}) rectangle ({x + 0.1:.2f},{y + 1.0:.2f});\n"
    return s + f"\\filldraw[fill=green!45!black!60,draw=green!30!black,line width=0.5pt] ({x:.2f},{y + 1.45:.2f}) ellipse (0.75 and 0.6);\n"


def mvt(x1, y1, x2, y2):
    """Trait de mouvement (pointillés + flèche) : sens du déplacement, ce n'est pas une action."""
    return f"\\draw[otInk!55,line width=0.7pt,dashed,-{{Stealth[length=1.8mm]}}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});\n"


def voilier(x, y, vent=True):
    s = "\\fill[cyan!25] ({:.2f},{:.2f}) rectangle ({:.2f},{:.2f});\n".format(x - 1.4, y - 0.4, x + 1.4, y)
    s += f"\\draw[blue!55!black,line width=0.7pt] ({x - 1.4:.2f},{y:.2f}) -- ({x + 1.4:.2f},{y:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] ({x - 0.8:.2f},{y + 0.15:.2f}) -- ({x + 0.8:.2f},{y + 0.15:.2f}) -- ({x + 0.55:.2f},{y - 0.2:.2f}) -- ({x - 0.6:.2f},{y - 0.2:.2f}) -- cycle;\n"
    s += f"\\draw[otInk!80,line width=1.2pt] ({x:.2f},{y + 0.15:.2f}) -- ({x:.2f},{y + 1.7:.2f});\n"
    s += f"\\filldraw[fill=otInk!6,draw=otInk!70,line width=0.6pt] ({x + 0.06:.2f},{y + 1.65:.2f}) .. controls ({x + 0.55:.2f},{y + 1.1:.2f}) .. ({x + 0.06:.2f},{y + 0.3:.2f}) -- cycle;\n"
    if vent:
        for yy in (0.6, 1.0, 1.4):
            s += f"\\draw[otInk!45,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({x - 1.4:.2f},{y + yy:.2f}) .. controls ({x - 1.1:.2f},{y + yy + 0.1:.2f}) and ({x - 0.7:.2f},{y + yy - 0.1:.2f}) .. ({x - 0.4:.2f},{y + yy:.2f});\n"
        s += lab(x - 1.45, y + 1.0, "vent", "legG", "east")
    return s


# ###################################################################### COURS
def acteur_fig():
    s = sol(-1.2, 2.2, 0.0) + chaussure(-0.2, 0.05, 0.75) + ballon(0.6, 0.3, 0.3)
    s += rep(-0.45, 0.55, -1.1, 1.0, "acteur :\\\\le pied", "east", "legO") + rep(0.85, 0.5, 1.4, 0.95, "receveur :\\\\le ballon", "west", "legB")
    s += lab(0.5, -0.35, "le pied exerce une action mécanique sur le ballon", "legV", "north")
    return tikz(s)


FIGURES["c_acteur"] = acteur_fig()


def contact_distance():
    s = sol(-0.4, 2.6, 0.0) + caisse(1.0, 0.0) + main_(1.0, 0.45, 1, 0.9)
    s += lab(1.0, -0.3, "contact :\\\\la main touche\\\\la caisse", "leg", "north")
    s += aimant_u(4.6, 0.85) + trombone(4.35, 0.15)
    s += lab(4.6, -0.3, "à distance :\\\\l’aimant attire le\\\\trombone sans le toucher", "leg", "north")
    return tikz(s)


FIGURES["c_contact_distance"] = contact_distance()


def localisee():
    s = f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt,rounded corners=3pt] (-0.6,0) rectangle (0.6,0.5);\n\\filldraw[fill=red!60,draw=red!40!black,line width=0.5pt] (0,0.62) ellipse (0.18 and 0.12);\n"
    s += f"\\fill[{PEAU_C}] (-0.07,0.72) rectangle (0.07,1.25);\n\\filldraw[fill={PEAU_C},draw=brown!60!black,line width=0.4pt] (0,0.74) circle (0.07);\n"
    s += lab(0.0, -0.15, "localisée :\\\\le doigt agit sur\\\\une petite surface", "leg", "north")
    s += table_(3.0, 0.5, 2.2, 0.5) + livre(3.3, 0.5, 1.6, 0.35)
    s += lab(4.1, -0.15, "répartie :\\\\la table agit sur\\\\toute la face du livre", "leg", "north")
    return tikz(s)


FIGURES["c_localisee"] = localisee()


EFFETS = ["mettre en mouvement", "modifier la vitesse", "modifier la trajectoire", "déformer"]


def effets(lettres=None, noms=True):
    """Quatre effets : mise en mouvement, vitesse modifiée, trajectoire modifiée, déformation."""
    P_ = [(0.0, 2.6), (3.6, 2.6), (0.0, 0.0), (3.6, 0.0)]
    s = ""
    x, y = P_[0]                                   # ballon immobile, frappé
    s += sol(x - 1.2, x + 1.4, y) + chaussure(x - 0.7, y + 0.05, 0.6) + ballon(x + 0.05, y + 0.25, 0.25) + mvt(x + 0.35, y + 0.3, x + 1.3, y + 0.6)
    x, y = P_[1]                                   # vélo qui freine : positions de plus en plus rapprochées
    s += sol(x - 1.3, x + 1.3, y)
    for d in (0.0, 0.8, 1.35, 1.7, 1.85):
        s += f"\\fill[otNavy] ({x - 1.1 + d:.3f},{y + 0.3:.3f}) circle (0.06);\n"
    x, y = P_[2]                                   # balle renvoyée par la raquette
    s += raquette(x + 0.6, y + 0.6, -15) + mvt(x - 1.1, y + 0.35, x + 0.3, y + 0.6) + mvt(x + 0.3, y + 0.62, x - 0.9, y + 1.25) + balle_t(x + 0.3, y + 0.6)
    x, y = P_[3]                                   # pâte à modeler écrasée par la main
    s += sol(x - 1.2, x + 1.2, y) + f"\\filldraw[fill=green!45,draw=green!40!black,line width=0.6pt] ({x:.2f},{y + 0.12:.2f}) ellipse (0.55 and 0.12);\n"
    s += f"\\filldraw[fill={PEAU_C},draw=brown!60!black,line width=0.5pt,rounded corners=3pt] ({x - 0.4:.2f},{y + 0.25:.2f}) rectangle ({x + 0.4:.2f},{y + 0.5:.2f});\n"
    sous = ["le ballon immobile part", "le vélo freine", "la balle repart dans\\\\une autre direction", "la pâte s’aplatit"]
    desc = ["ballon frappé", "vélo qui freine", "balle et raquette", "pâte à modeler"]
    for k, (x, y) in enumerate(P_):
        t_ = f"{EFFETS[k]}\\\\{sous[k]}" if noms else f"{lettres[k]} : {desc[k]}"
        s += lab(x, y - 0.3, t_, "leg", "north")
    return tikz(s)


FIGURES["c_effets"] = effets()
FIGURES["c_terre"] = tikz(sol(-1.3, 2.4, 0.0), arbre(0.0, 0.0), pomme(1.2, 1.5), mvt(1.2, 1.3, 1.2, 0.35), pomme(1.2, 0.17, 0.15),
                          lab(1.35, 1.0, "la pomme\\\\tombe", "leg", "west"),
                          lab(0.55, -0.3, "la Terre agit à distance sur la pomme :\\\\elle la met en mouvement vers le sol", "legV", "north"))


def aimants_fig(cor=True):
    s = aimant_barre(0.0, 1.3, "NS") + aimant_barre(1.55, 1.3, "NS")
    s += aimant_barre(0.0, 0.0, "NS") + aimant_barre(1.55, 0.0, "SN")
    if cor:
        s += lab(3.0, 1.46, "pôles différents face à face :\\\\les aimants s’attirent", "legB", "west")
        s += lab(3.0, 0.16, "pôles identiques face à face :\\\\les aimants se repoussent", "legR", "west")
    return tikz(s)


FIGURES["c_aimants"] = aimants_fig()
FIGURES["c_doi_ballon"] = doi({"ballon": (0.0, 0.0), "pied": (-2.2, 1.0), "sol": (2.2, 1.0), "Terre": (0.0, -1.4)},
                              [("ballon", "pied", True), ("ballon", "sol", True), ("ballon", "Terre", False)])
FIGURES["c_doi_livre"] = tikz(table_(0.0, 0.5, 2.0, 0.5), livre(0.2, 0.5, 1.6, 0.35), lab(1.0, -0.15, "livre posé sur la table", "leg", "north"),
                              "\\begin{scope}[shift={(4.2,0.6)}]\n",
                              bulle(0.0, 0.0, "livre", 1.5, col="otOrange!18"), bulle(0.0, 1.3, "table", 1.5), bulle(0.0, -1.3, "Terre", 1.5),
                              lien(0.0, 0.37, 0.0, 0.93, True), lien(0.0, -0.37, 0.0, -0.93, False), "\\end{scope}\n",
                              lab(4.35, 1.25, "contact", "legG", "west"), lab(4.35, -0.05, "à distance", "legG", "west"))


# ###################################################################### EXERCICES
def situations1(cor=False):
    s = ""
    # A : pied et ballon
    s += sol(-1.0, 1.0, 2.3) + chaussure(-0.45, 2.35, 0.55) + ballon(0.25, 2.55, 0.22)
    # B : main et chariot
    x = 3.8
    s += sol(x - 1.2, x + 1.0, 2.3)
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - 0.4:.2f},{2.85:.2f}) -- ({x + 0.6:.2f},{2.85:.2f}) -- ({x + 0.5:.2f},{2.5:.2f}) -- ({x - 0.3:.2f},{2.5:.2f}) -- cycle;\n"
    s += f"\\draw[otInk!70,line width=0.8pt] ({x - 0.4:.2f},2.85) -- ({x - 0.6:.2f},3.0);\n"
    s += "".join(f"\\filldraw[fill=otInk!60,draw=otInk!80] ({x + dx:.2f},2.4) circle (0.08);\n" for dx in (-0.2, 0.4))
    s += main_(x - 0.6, 3.0, 1, 0.5)
    # C : aimant et trombone
    s += aimant_u(0.0, 0.2) + trombone(-0.25, -0.4)
    # D : raquette et balle
    s += raquette(4.0, 0.55, -15) + balle_t(3.75, 0.57)
    for x, y, t in ((0.0, 2.1, "A : pied\\\\et ballon"), (3.7, 2.1, "B : main\\\\et chariot"), (0.0, -0.7, "C : aimant\\\\et trombone"), (3.8, -0.7, "D : raquette\\\\et balle")):
        s += lab(x, y, t, "leg", "north")
    return tikz(s)


FIGURES["en1_situations"] = situations1()
FIGURES["ex1_cor"] = tikz(tableau_fig([["", "acteur", "receveur", "type"], ["A", "le pied", "le ballon", "contact"], ["B", "la main", "le chariot", "contact"],
                                       ["C", "l’aimant", "le trombone", "à distance"], ["D", "la raquette", "la balle", "contact"]], [0.8, 2.0, 2.2, 2.0]))
FIGURES["ex1_cor2"] = tikz(carte([("acteur : l’objet qui agit", "legO"), ("receveur : l’objet qui subit l’action", "legB"), ("« l’acteur exerce une action", "leg"), ("sur le receveur »", "leg")],
                                 titre="vocabulaire", larg=6.6))


def actions2():
    s = arbre(0.0, 2.3) + pomme(0.85, 3.2) + mvt(0.85, 3.0, 0.85, 2.55) + sol(-0.9, 1.3, 2.3)
    s += voilier(3.1, 2.6, True)
    s += aimant_u(5.8, 3.1) + f"\\draw[otInk!75,line width=1.4pt] (5.5,2.35) -- (5.5,2.85);\n\\draw[otInk!75,line width=2.2pt] (5.4,2.85) -- (5.6,2.85);\n"
    s += f"\\filldraw[fill={BOIS_C},draw=brown!60!black,line width=0.8pt] (0.5,-0.4) rectangle (1.3,1.0);\n\\fill[otInk!70] (1.15,0.3) circle (0.05);\n" + main_(1.32, 0.35, -1, 0.5)
    s += table_(3.4, 0.2, 1.8, 0.6) + livre(3.6, 0.2, 1.4, 0.3)
    for x, y, t in ((0.2, 2.05, "1. la pomme\\\\tombe"), (3.1, 2.05, "2. le vent pousse\\\\la voile"), (5.8, 2.05, "3. l’aimant\\\\attire le clou"),
                    (0.9, -0.6, "4. la main pousse\\\\la porte"), (4.3, -0.6, "5. la table porte\\\\le livre")):
        s += lab(x, y, t, "leg", "north")
    return tikz(s)


FIGURES["en2_actions"] = actions2()
FIGURES["ex2_cor"] = tikz(tableau_fig([["action", "acteur", "type"], ["1", "la Terre", "à distance"], ["2", "le vent (l’air)", "contact"], ["3", "l’aimant", "à distance"],
                                       ["4", "la main", "contact"], ["5", "la table", "contact"]], [1.5, 2.6, 2.2]))
FIGURES["ex2_cor2"] = tikz(carte([("contact : les deux objets se touchent", "leg"), ("à distance : ils ne se touchent pas", "leg"), ("(la Terre, un aimant)", "legG")],
                                 titre="contact ou à distance ?", larg=6.4))
FIGURES["en3_effets"] = effets(lettres=("A", "B", "C", "D"), noms=False)
FIGURES["ex3_cor"] = effets()
FIGURES["ex3_cor2"] = tikz(tableau_fig([["situation", "effet de l’action"], ["A : ballon frappé", "mise en mouvement"], ["B : vélo qui freine", "vitesse modifiée\\\\(elle diminue)"],
                                        ["C : balle et raquette", "trajectoire modifiée"], ["D : pâte à modeler", "déformation"]], [3.3, 4.4]))


def loc4():
    s = sol(-1.0, 1.6, 2.4) + caisse(0.5, 2.4, 0.9, 0.5) + f"\\draw[brown!60!black,line width=1.0pt] (0.5,2.65) -- (-0.4,2.65);\n" + main_(-0.35, 2.65, 1, 0.5)
    s += voilier(3.6, 2.8, False)
    s += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt,rounded corners=3pt] (-0.5,0.0) rectangle (0.5,0.4);\n\\filldraw[fill=red!60,draw=red!40!black,line width=0.5pt] (0,0.5) ellipse (0.15 and 0.1);\n"
    s += f"\\fill[{PEAU_C}] (-0.06,0.6) rectangle (0.06,1.05);\n"
    s += f"\\fill[cyan!25] (2.4,0.0) rectangle (4.8,0.45);\n\\draw[blue!55!black,line width=0.7pt] (2.4,0.45) -- (4.8,0.45);\n"
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] (2.8,0.65) -- (4.4,0.65) -- (4.15,0.25) -- (3.05,0.25) -- cycle;\n"
    for x, y, t in ((0.3, 2.15, "1. la main tire\\\\la corde"), (3.6, 2.15, "2. le vent\\\\sur la voile"), (0.0, -0.2, "3. le doigt\\\\sur le bouton"), (3.6, -0.2, "4. l’eau\\\\sur la coque")):
        s += lab(x, y, t, "leg", "north")
    return tikz(s)


FIGURES["en4_loc"] = loc4()
FIGURES["ex4_cor"] = tikz(tableau_fig([["action", "surface", "nature"], ["1. main / corde", "petite", "localisée"], ["2. vent / voile", "toute la voile", "répartie"],
                                       ["3. doigt / bouton", "petite", "localisée"], ["4. eau / coque", "toute la coque", "répartie"]], [2.9, 2.6, 1.9]))
FIGURES["ex4_cor2"] = tikz(carte([("localisée : sur une petite surface,", "leg"), ("presque en un point", "leg"), ("répartie : sur une grande surface", "leg")],
                                 titre="localisée ou répartie ?", larg=6.0))


def ballon5():
    return tikz(sol(-1.0, 3.6, 0.0), personnage(-0.2, 0.0, 1.5, "otOrange!75"), ballon(0.9, 0.25, 0.25), lab(0.9, -0.3, "ballon posé sur le sol", "leg", "north"))


FIGURES["en5_ballon"] = ballon5()
FIGURES["ex5_cor"] = doi({"ballon": (0.0, 0.0), "sol": (-1.9, 1.1), "Terre": (1.9, 1.1)}, [("ballon", "sol", True), ("ballon", "Terre", False)])
FIGURES["ex5_cor2"] = doi({"ballon": (0.0, 0.0), "sol": (-1.9, 1.1), "Terre": (1.9, 1.1), "pied": (0.0, -1.3)}, [("ballon", "sol", True), ("ballon", "Terre", False), ("ballon", "pied", True)])


def aimants6(cor=False):
    s = aimant_barre(0.0, 2.2, "NS") + aimant_barre(1.55, 2.2, "SN") + lab(-0.2, 2.36, "A", "legN", "east")
    s += aimant_barre(0.0, 1.3, "NS") + aimant_barre(1.55, 1.3, "NS") + lab(-0.2, 1.46, "B", "legN", "east")
    s += aimant_barre(0.0, 0.2, "NS")
    s += trombone(1.6, 0.36) + f"\\filldraw[fill=otInk!15,draw=otInk!65,line width=0.6pt,rounded corners=1pt] (3.3,0.05) rectangle (3.65,0.65);\n"
    s += f"\\filldraw[fill=yellow!55!orange!60,draw=brown!60!black,line width=0.5pt] (4.7,0.3) -- (5.6,0.3) -- (5.75,0.38) -- (5.6,0.46) -- (4.7,0.46) -- cycle;\n"
    s += lab(-0.2, 0.36, "C", "legN", "east")
    s += lab(1.85, 0.0, "trombone\\\\(acier)", "legP", "north") + lab(3.47, -0.05, "canette\\\\(aluminium)", "legP", "north") + lab(5.2, 0.2, "crayon\\\\(bois)", "legP", "north")
    if cor:
        s += lab(3.0, 2.36, "S face à S : répulsion", "legR", "west") + lab(3.0, 1.46, "S face à N : attraction", "legB", "west")
    return tikz(s)


FIGURES["en6_aimants"] = aimants6()
FIGURES["ex6_cor"] = aimants6(True)
FIGURES["ex6_cor2"] = tikz(tableau_fig([["objet", "matériau", "attiré ?"], ["trombone", "acier (du fer)", "oui"], ["canette", "aluminium", "non"], ["crayon", "bois", "non"]], [1.9, 2.6, 1.6]))


def but7(cor=False):
    s = sol(-0.8, 6.6, 0.0) + chaussure(-0.4, 0.05, 0.55) + ballon(0.3, 0.22, 0.2)
    pts = [(0.3 + 0.45 * k, 0.22 + 0.5 * k - 0.04 * k * k) for k in range(12)]
    s += f"\\draw[otInk!50,line width=0.7pt,dashed] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";\n"
    s += "\\draw[otInk!80,line width=1.6pt] (5.4,0) -- (5.4,1.4) -- (6.4,1.4);\n"
    s += "".join(f"\\draw[otInk!35,line width=0.3pt] ({5.4 + 0.2 * j:.2f},1.4) -- ({5.4 + 0.2 * j + 0.2:.2f},0);\n" for j in range(5))
    s += "\\draw[otInk!50,line width=0.6pt] (5.4,1.4) .. controls (6.0,0.9) .. (6.4,0.0);\n"
    for x, y, n in ((0.3, 0.75, "1"), (2.8, 2.15, "2"), (5.9, 1.7, "3")):
        s += f"\\node[num] at ({x:.2f},{y:.2f}) {{{n}}};\n"
    if cor:
        s += lab(0.3, -0.3, "pied : contact", "legO", "north") + lab(2.8, 2.42, "Terre : à distance", "legB", "south") + lab(5.9, -0.3, "filet : contact", "legO", "north")
    return tikz(s)


FIGURES["en7_but"] = but7()
FIGURES["ex7_cor"] = but7(True)
FIGURES["ex7_cor2"] = tikz(tableau_fig([["n°", "acteur", "type", "effet sur le ballon"], ["1", "le pied", "contact", "mise en mouvement"], ["2", "la Terre", "à distance", "trajectoire courbée"],
                                        ["3", "le filet", "contact", "ralenti, arrêté ;\\\\le filet se déforme"]], [0.8, 1.6, 1.9, 3.6]))


def parachute(x, y):
    s = f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.7pt] ({x - 0.9:.2f},{y + 1.7:.2f}) arc[start angle=180,end angle=0,radius=0.9] -- cycle;\n"
    s += "".join(f"\\draw[otInk!60,line width=0.4pt] ({x + dx:.2f},{y + 1.7:.2f}) -- ({x:.2f},{y + 0.95:.2f});\n" for dx in (-0.88, -0.45, 0.45, 0.88))
    return s + personnage(x, y, 1.0, "otNavy!60")


FIGURES["en8_parachute"] = tikz(parachute(0.0, 0.0), lab(1.1, 1.8, "toile du\\\\parachute", "leg", "west"), lab(0.0, -0.15, "parachutiste qui descend", "leg", "north"))
FIGURES["ex8_cor"] = doi({"parachutiste": (0.0, 0.0), "air": (-2.0, 1.1), "Terre": (2.0, 1.1)}, [("parachutiste", "air", True), ("parachutiste", "Terre", False)])
FIGURES["ex8_cor2"] = tikz(tableau_fig([["acteur", "type", "effet"], ["la Terre", "à distance", "entraîne vers le sol"], ["l’air", "contact, répartie\\\\(sur la toile)", "freine la descente"]],
                                       [1.7, 2.9, 3.3]))
BILLES = {"blanche": (1.0, 1.0), "rouge": (3.2, 1.0)}


def billard(cor=False):
    s = "\\filldraw[fill=green!30!white,draw=brown!55!black,line width=3pt,rounded corners=3pt] (0,0) rectangle (5.4,2.2);\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (1.0,1.0) circle (0.12);\n\\filldraw[fill=red!70,draw=otInk!70,line width=0.5pt] (3.2,1.0) circle (0.12);\n"
    s += "\\draw[brown!50!yellow!60!black,line width=2.6pt,line cap=round] (-0.9,1.0) -- (0.8,1.0);\n"
    for x, y, n in ((-0.5, 1.4, "1"), (1.0, 1.45, "2"), (3.2, 1.45, "3"), (5.8, 1.45, "4")):
        s += f"\\node[num] at ({x:.2f},{y:.2f}) {{{n}}};\n"
    if cor:
        s += mvt(1.15, 1.0, 3.05, 1.0) + mvt(3.35, 1.0, 5.1, 1.0) + mvt(5.1, 1.05, 4.2, 1.8)
    return tikz(s, lab(2.7, -0.2, "1 : queue ; 2 : bille blanche ;\\\\3 : bille rouge ; 4 : bande", "leg", "north"))


FIGURES["en9_billard"] = billard()
FIGURES["ex9_cor"] = billard(True)
FIGURES["ex9_cor2"] = doi({"bille rouge": (0.0, 0.0), "bille blanche": (-2.3, 1.1), "tapis": (2.3, 1.1), "Terre": (0.0, -1.3)},
                          [("bille rouge", "bille blanche", True), ("bille rouge", "tapis", True), ("bille rouge", "Terre", False)])
FIGURES["en10_voilier"] = tikz(voilier(0.0, 0.0, True), rep(0.3, 1.1, 1.0, 1.4, "voile", "west"), rep(0.5, -0.05, 1.55, -0.3, "coque", "west"))
FIGURES["ex10_cor"] = doi({"voilier": (0.0, 0.0), "air (vent)": (-2.2, 1.1), "eau": (2.2, 1.1), "Terre": (0.0, -1.3)},
                          [("voilier", "air (vent)", True), ("voilier", "eau", True), ("voilier", "Terre", False)])
FIGURES["ex10_cor2"] = tikz(tableau_fig([["acteur", "type", "localisée\\\\ou répartie", "effet"], ["l’air (vent)", "contact", "répartie\\\\(voile)", "fait\\\\avancer"],
                                         ["l’eau", "contact", "répartie\\\\(coque)", "porte,\\\\freine"], ["la Terre", "à distance", "—", "attire\\\\vers le bas"]], [1.8, 1.7, 1.9, 1.9]))
