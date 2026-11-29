# -*- coding: utf-8 -*-
"""Figures de la notion « Mélanges et corps purs » (Cinquième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : un mélange homogène ne montre qu'une partie à l'œil nu ; décantation : dépôt au fond, liquide plus clair au-dessus ; filtre sous le bord de l'entonnoir, mélange sous le bord du filtre, tige dans le récipient ; huile au-dessus de l'eau ; distillation : vaporisation dans le ballon, liquéfaction dans le tube refroidi (glaçons immergés aux 9/10) ; corps pur = palier ; résidu sec cohérent avec la composition de l'étiquette.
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


# ###################################################################### PROPRE AU CHAPITRE (mélanges et corps purs, 5e)
import random as rd_

BOUE_C, SIROP_C, JUS_C, VINAIGRE_C, THE_C = "brown!22", "green!35", "orange!40", "orange!14", "brown!40!orange!35"
SABLE_C, DEPOT_C = "brown!45!yellow!55", "brown!60"


def rep(xa, ya, xt, yt, txt, anc="west", st="leg"):
    """Trait de rappel de (xa, ya) jusqu'au texte posé en (xt, yt)."""
    d = {"west": 0.04, "east": -0.04}.get(anc, 0.0)
    return f"\\draw[rappel] ({xa:.3f},{ya:.3f}) -- ({xt:.3f},{yt:.3f});\n" + lab(xt + d, yt, txt, st, anc)


def repn(xa, ya, xt, yt, n):
    """Trait de rappel terminé par une pastille numérotée."""
    return f"\\draw[rappel] ({xa:.3f},{ya:.3f}) -- ({xt:.3f},{yt:.3f});\n\\node[num] at ({xt:.3f},{yt:.3f}) {{{n}}};\n"


def points(x0, y0, x1, y1, n, graine, col="brown!65!black", r=0.03):
    g = rd_.Random(graine)
    return "".join(f"\\fill[{col}] ({g.uniform(x0, x1):.3f},{g.uniform(y0, y1):.3f}) circle ({r});\n" for _ in range(n))


def surface(xl, xr, y, col="otInk!45"):
    return f"\\draw[{col},line width=0.5pt] ({xl:.3f},{y:.3f}) -- ({xr:.3f},{y:.3f});\n"


def recipient(x, y, sorte, w=0.9, h=1.15, niv=0.85, graine=1):
    """Bécher (milieu du fond en (x, y)) contenant un liquide ou un mélange ; niv = hauteur du liquide."""
    xl, xr, yb, yt = x - w / 2 + 0.03, x + w / 2 - 0.03, y + 0.03, y + niv

    def fond(c, haut=yt, bas=yb):
        return f"\\fill[{c}] ({xl:.3f},{bas:.3f}) rectangle ({xr:.3f},{haut:.3f});\n"

    g = rd_.Random(graine)
    s = ""
    if sorte == "eau":
        s += fond(EAU_C)
    elif sorte == "sirop":
        s += fond(SIROP_C)
    elif sorte == "huile":
        s += fond(HUILE_C)
    elif sorte == "boue":
        s += fond(BOUE_C) + points(xl + 0.05, yb + 0.05, xr - 0.05, yt - 0.06, 30, graine)
    elif sorte == "sable":
        s += fond(EAU_C) + fond(SABLE_C, y + 0.22) + points(xl + 0.04, yb + 0.03, xr - 0.04, y + 0.19, 22, graine, "brown!70!black", 0.025)
        s += surface(xl, xr, y + 0.22, "brown!60!black")
    elif sorte == "eau_huile":
        yi = y + niv * 0.5
        s += fond(EAU_C, yi) + fond(HUILE_C, yt, yi) + surface(xl, xr, yi)
    elif sorte == "vinaigrette":
        s += fond(VINAIGRE_C)
        for _ in range(9):
            r = g.uniform(0.045, 0.075)
            s += (f"\\filldraw[fill={HUILE_C},draw=yellow!55!black,line width=0.4pt] ({g.uniform(xl + 0.1, xr - 0.1):.3f},"
                  f"{g.uniform(yb + 0.1, yt - 0.1):.3f}) circle ({r:.3f});\n")
    elif sorte == "jus":
        s += fond(JUS_C) + points(xl + 0.05, yb + 0.05, xr - 0.05, yt - 0.06, 26, graine, "orange!80!black", 0.035)
    elif sorte == "the":
        s += fond(THE_C)
        for k in range(6):
            cx, cy, a = xl + 0.12 + 0.12 * k, yb + 0.07 + 0.05 * (k % 2), g.uniform(-30, 30)
            s += f"\\fill[green!45!black,rotate around={{{a:.0f}:({cx:.3f},{cy:.3f})}}] ({cx:.3f},{cy:.3f}) ellipse (0.08 and 0.03);\n"
        for cx in (xl + 0.2, xr - 0.25):
            s += f"\\fill[green!45!black] ({cx:.3f},{yt - 0.04:.3f}) ellipse (0.08 and 0.03);\n"
    else:
        raise ValueError(sorte)
    s += surface(xl, xr, yt)
    return s + becher2(x, y, 0, EAU_C, w, h)


def decant(x, y, etape, w=1.0, h=1.35, niv=1.05, graine=5):
    """Eau boueuse qui repose : étape 0 (début), 1 (quelques minutes), 2 (une heure)."""
    xl, xr, yb, yt = x - w / 2 + 0.03, x + w / 2 - 0.03, y + 0.03, y + niv
    s = ""
    if etape == 0:
        s += f"\\fill[{BOUE_C}] ({xl:.3f},{yb:.3f}) rectangle ({xr:.3f},{yt:.3f});\n" + points(xl + 0.05, yb + 0.05, xr - 0.05, yt - 0.06, 40, graine)
    elif etape == 1:
        s += f"\\fill[brown!12] ({xl:.3f},{yb:.3f}) rectangle ({xr:.3f},{yt:.3f});\n"
        s += f"\\fill[brown!24] ({xl:.3f},{yb:.3f}) rectangle ({xr:.3f},{y + 0.45:.3f});\n"
        s += f"\\fill[{DEPOT_C}] ({xl:.3f},{yb:.3f}) rectangle ({xr:.3f},{y + 0.08:.3f});\n"
        s += points(xl + 0.05, y + 0.12, xr - 0.05, y + 0.5, 20, graine)
    else:
        s += f"\\fill[brown!5] ({xl:.3f},{yb:.3f}) rectangle ({xr:.3f},{yt:.3f});\n"
        s += f"\\fill[{DEPOT_C}] ({xl:.3f},{yb:.3f}) rectangle ({xr:.3f},{y + 0.16:.3f});\n"
        s += points(xl + 0.05, y + 0.04, xr - 0.05, y + 0.14, 16, graine, "brown!85!black", 0.025)
    return s + surface(xl, xr, yt) + becher2(x, y, 0, EAU_C, w, h)


def coupelle2(x, y, residu=False, graine=4, n=26):
    """Coupelle vue de trois quarts ; résidu = petits grains blancs cernés de gris."""
    s = f"\\filldraw[fill=otInk!14,draw=otInk!70,line width=0.7pt] ({x:.3f},{y:.3f}) ellipse (0.62 and 0.2);\n"
    s += f"\\filldraw[fill=otInk!5,draw=otInk!45,line width=0.4pt] ({x:.3f},{y + 0.03:.3f}) ellipse (0.45 and 0.12);\n"
    if residu:
        g = rd_.Random(graine)
        for _ in range(n):
            a, r = g.uniform(0, 2 * math.pi), math.sqrt(g.uniform(0, 1))
            s += (f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({x + 0.34 * r * math.cos(a):.3f},"
                  f"{y + 0.03 + 0.08 * r * math.sin(a):.3f}) circle (0.028);\n")
    return s


# ---------------------------------------------------------------- filtration (erlenmeyer + entonnoir)
def erlen(x, y, niv=0.35, fill=EAU_C):
    """Erlenmeyer : fond demi-largeur 0,7 en y, col de demi-largeur 0,2 de y + 1,0 à y + 1,4."""
    s = ""
    if niv > 0:
        hw = 0.7 - 0.5 * niv
        s += (f"\\fill[{fill}] ({x - 0.66:.3f},{y + 0.03:.3f}) -- ({x + 0.66:.3f},{y + 0.03:.3f}) -- ({x + hw - 0.04:.3f},{y + niv:.3f}) -- "
              f"({x - hw + 0.04:.3f},{y + niv:.3f}) -- cycle;\n")
        s += surface(x - hw + 0.04, x + hw - 0.04, y + niv)
    s += (f"\\draw[verre,line join=round] ({x - 0.2:.3f},{y + 1.4:.3f}) -- ({x - 0.2:.3f},{y + 1.0:.3f}) -- ({x - 0.7:.3f},{y:.3f}) -- "
          f"({x + 0.7:.3f},{y:.3f}) -- ({x + 0.2:.3f},{y + 1.0:.3f}) -- ({x + 0.2:.3f},{y + 1.4:.3f});\n")
    return s


def xp_(yy, cb):
    """Demi-largeur du papier filtre à la hauteur yy (pointe en cb + 0,06, bord en cb + 0,78 à 0,62)."""
    return 0.62 * (yy - (cb + 0.06)) / 0.72


def entonnoir2(x, cb, melange=BOUE_C, residu=DEPOT_C, tb=None, goutte=True, niv=0.55):
    """Entonnoir (bas du cône en cb, bord en cb + 0,9) garni d'un papier filtre ; le mélange reste sous le bord du filtre."""
    top = cb + 0.9
    L = cb + niv
    s = ""
    if melange:
        s += f"\\fill[{melange}] ({x - xp_(L, cb):.3f},{L:.3f}) -- ({x:.3f},{cb + 0.06:.3f}) -- ({x + xp_(L, cb):.3f},{L:.3f}) -- cycle;\n"
        s += surface(x - xp_(L, cb), x + xp_(L, cb), L)
    if residu:
        yr = cb + 0.22
        s += f"\\fill[{residu}] ({x - xp_(yr, cb):.3f},{yr:.3f}) -- ({x:.3f},{cb + 0.06:.3f}) -- ({x + xp_(yr, cb):.3f},{yr:.3f}) -- cycle;\n"
    s += (f"\\draw[otInk!55,line width=0.6pt,dash pattern=on 2pt off 1.2pt] ({x - 0.62:.3f},{cb + 0.78:.3f}) -- ({x:.3f},{cb + 0.06:.3f}) -- "
          f"({x + 0.62:.3f},{cb + 0.78:.3f});\n")
    tb = cb - 0.5 if tb is None else tb
    for sg in (-1, 1):
        s += (f"\\draw[verre,line join=round] ({x + sg * 0.75:.3f},{top:.3f}) -- ({x + sg * 0.09:.3f},{cb:.3f}) -- ({x + sg * 0.06:.3f},{cb - 0.08:.3f}) -- "
              f"({x + sg * 0.06:.3f},{tb:.3f});\n")
    if goutte:
        s += f"\\fill[cyan!60!blue] ({x:.3f},{tb - 0.17:.3f}) circle (0.035);\n"
    return s


def filtration(x=0.0, y=0.0, melange=BOUE_C, filtrat=EAU_C, residu=DEPOT_C, niv=0.35):
    """Montage : l'entonnoir repose sur le col de l'erlenmeyer (demi-largeur du cône = 0,2 au niveau du col)."""
    cb = y + 1.25
    return erlen(x, y, niv, filtrat) + entonnoir2(x, cb, melange, residu, tb=y + 0.75)


CB_F = 1.25        # bas du cône pour filtration(0, 0)
PTS_F = {"entonnoir": (-0.09 - 0.66 * 0.7 / 0.9, CB_F + 0.7), "papier": (xp_(CB_F + 0.68, CB_F), CB_F + 0.68),
         "melange": (-0.2, CB_F + 0.42), "residu": (0.04, CB_F + 0.14), "filtrat": (0.3, 0.18)}


def filtration_noms(numeros=False):
    s = filtration()
    L = [("entonnoir", -1.15, CB_F + 0.95, "entonnoir", "east"), ("melange", -1.15, CB_F + 0.35, "eau boueuse", "east"),
         ("papier", 1.15, CB_F + 0.95, "papier filtre", "west"), ("residu", 1.15, CB_F + 0.3, "résidu", "west"),
         ("filtrat", 1.15, 0.3, "filtrat", "west")]
    if numeros:
        for k, cle in enumerate(("entonnoir", "papier", "residu", "filtrat")):
            xa, ya = PTS_F[cle]
            xt, yt = {"entonnoir": (-1.0, CB_F + 0.95), "papier": (1.0, CB_F + 0.95), "residu": (1.0, CB_F + 0.3), "filtrat": (1.0, 0.3)}[cle]
            s += repn(xa, ya, xt, yt, k + 1)
        return s
    for cle, xt, yt, txt, anc in L:
        xa, ya = PTS_F[cle]
        s += rep(xa, ya, xt, yt, txt, anc)
    return s


# ---------------------------------------------------------------- distillation (montage simplifié de collège)
XC_D = 2.6         # axe du tube à essai


def distillation(x=0.0, y=0.0, bulles=True):
    xc = x + XC_D
    s = ""
    # bécher d'eau glacée, tube à essai et distillat
    s += f"\\fill[cyan!10] ({xc - 0.62:.3f},{y - 0.07:.3f}) rectangle ({xc + 0.62:.3f},{y + 0.8:.3f});\n" + surface(xc - 0.62, xc + 0.62, y + 0.8)
    tube_ = f"({xc - 0.17:.3f},{y + 1.6:.3f}) -- ({xc - 0.17:.3f},{y + 0.17:.3f}) arc[start angle=180,end angle=360,radius=0.17] -- ({xc + 0.17:.3f},{y + 1.6:.3f})"
    s += f"\\fill[white] {tube_} -- cycle;\n"
    s += (f"\\fill[{EAU_C}] ({xc - 0.15:.3f},{y + 0.3:.3f}) -- ({xc - 0.15:.3f},{y + 0.17:.3f}) arc[start angle=180,end angle=360,radius=0.15] -- "
          f"({xc + 0.15:.3f},{y + 0.3:.3f}) -- cycle;\n") + surface(xc - 0.15, xc + 0.15, y + 0.3)
    s += f"\\draw[verre] {tube_};\n"
    for cx in (xc - 0.45, xc + 0.4):          # glaçons : environ 9/10 sous la surface
        s += f"\\filldraw[fill=cyan!4,draw=cyan!50!black,line width=0.5pt] ({cx - 0.11:.3f},{y + 0.602:.3f}) rectangle ({cx + 0.11:.3f},{y + 0.822:.3f});\n"
    s += becher2(xc, y - 0.1, 0, EAU_C, 1.3, 1.15)
    # chauffe-ballon
    s += (f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.7pt] ({x - 0.85:.3f},{y + 0.8:.3f}) -- ({x - 0.85:.3f},{y - 0.1:.3f}) -- "
          f"({x + 0.85:.3f},{y - 0.1:.3f}) -- ({x + 0.85:.3f},{y + 0.8:.3f}) -- ({x + 0.66:.3f},{y + 0.8:.3f}) arc[start angle=0,end angle=-180,radius=0.66] -- cycle;\n")
    s += (f"\\fill[red!55] ({x + 0.66:.3f},{y + 0.8:.3f}) arc[start angle=0,end angle=-180,radius=0.66] -- ({x - 0.62:.3f},{y + 0.8:.3f}) "
          f"arc[start angle=180,end angle=360,radius=0.62] -- cycle;\n")
    # liquide du ballon (niveau y + 0,95), pierre ponce, bulles
    s += (f"\\begin{{scope}}\n\\clip ({x:.3f},{y + 0.8:.3f}) circle (0.58);\n\\fill[{EAU_C}] ({x - 0.7:.3f},{y:.3f}) rectangle ({x + 0.7:.3f},{y + 0.95:.3f});\n"
          "\\end{scope}\n") + surface(x - 0.56, x + 0.56, y + 0.95)
    for px, py in ((-0.1, 0.3), (0.08, 0.28), (0.2, 0.33)):
        s += f"\\fill[otInk!55] ({x + px:.3f},{y + py:.3f}) circle (0.035);\n"
    if bulles:
        for px, py, r in ((-0.22, 0.55, 0.05), (0.12, 0.68, 0.04), (0.28, 0.48, 0.045), (-0.05, 0.82, 0.035)):
            s += f"\\draw[blue!50!black,line width=0.4pt,fill=white] ({x + px:.3f},{y + py:.3f}) circle ({r});\n"
    a0 = math.degrees(math.asin(0.15 / 0.6))
    s += (f"\\draw[verre] ({x - 0.15:.3f},{y + 1.95:.3f}) -- ({x - 0.15:.3f},{y + 0.8 + 0.6 * math.cos(math.radians(a0)):.3f}) "
          f"arc[start angle={90 + a0:.2f},end angle={450 - a0:.2f},radius=0.6] -- ({x + 0.15:.3f},{y + 1.95:.3f});\n")
    # tube coudé (verre : deux bords), bouchon par-dessus
    chemin = f"({x:.3f},{y + 1.75:.3f}) -- ({x:.3f},{y + 2.45:.3f}) -- ({xc:.3f},{y + 2.05:.3f}) -- ({xc:.3f},{y + 0.75:.3f})"
    s += f"\\draw[otInk!70,line width=2.4pt,rounded corners=4pt] {chemin};\n\\draw[white,line width=1.1pt,rounded corners=4pt] {chemin};\n"
    s += (f"\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.5pt] ({x - 0.14:.3f},{y + 1.78:.3f}) -- ({x + 0.14:.3f},{y + 1.78:.3f}) -- "
          f"({x + 0.19:.3f},{y + 2.05:.3f}) -- ({x - 0.19:.3f},{y + 2.05:.3f}) -- cycle;\n")
    s += f"\\fill[cyan!60!blue] ({xc:.3f},{y + 0.58:.3f}) circle (0.035);\n"
    return s


PTS_D = {"ballon": (-0.46, 1.186), "eau_salee": (-0.25, 0.62), "chauffe": (-0.75, 0.2), "tube": (1.3, 2.25),
         "tube_essai": (XC_D + 0.17, 1.3), "eau_glacee": (XC_D + 0.52, 0.35), "distillat": (XC_D + 0.05, 0.16)}


def distillation_noms(numeros=False, etats=False):
    s = distillation()
    if numeros:
        for k, (cle, xt, yt) in enumerate((("ballon", -1.0, 1.5), ("tube", 1.3, 2.75), ("tube_essai", XC_D + 0.9, 1.45),
                                           ("eau_glacee", XC_D + 0.9, 0.45))):
            s += repn(*PTS_D[cle], xt, yt, k + 1)
        return s
    s += rep(*PTS_D["ballon"], -1.1, 1.55, "ballon", "east") + rep(*PTS_D["eau_salee"], -1.1, 0.95, "eau salée", "east")
    s += lab(0.0, -0.2, "chauffe-ballon", "leg", "north")
    s += rep(*PTS_D["tube_essai"], XC_D + 0.95, 1.45, "tube à essai", "west")
    s += rep(*PTS_D["eau_glacee"], XC_D + 0.95, 0.6, "eau glacée", "west")
    s += rep(*PTS_D["distillat"], XC_D + 0.95, 0.05, "distillat", "west")
    if etats:
        s += lab(-0.3, 2.35, "vaporisation", "legR", "east") + lab(XC_D + 0.25, 1.95, "liquéfaction", "legB", "west")
    else:
        s += rep(*PTS_D["tube"], 1.3, 2.75, "tube coudé", "south")
    return s


# ---------------------------------------------------------------- ampoule à décanter
def ampoule(x, y, k=0.7, noms=True):
    def P(a, b):
        return f"({x + a * k:.3f},{y + b * k:.3f})"
    contour = (f"{P(-0.14, 3.25)} .. controls {P(-0.95, 2.95)} and {P(-1.05, 1.9)} .. {P(-0.08, 0.78)} -- {P(-0.08, 0.05)} -- "
               f"{P(0.08, 0.05)} -- {P(0.08, 0.78)} .. controls {P(1.05, 1.9)} and {P(0.95, 2.95)} .. {P(0.14, 3.25)} -- cycle")
    s = becher2(x, y - 0.75, 0.25, EAU_C, 0.9, 0.85)
    s += f"\\begin{{scope}}\n\\clip {contour};\n"
    s += f"\\fill[{EAU_C}] {P(-1.2, 0.52)} rectangle {P(1.2, 1.9)};\n\\fill[{HUILE_C}] {P(-1.2, 1.9)} rectangle {P(1.2, 2.75)};\n"
    s += f"\\draw[otInk!45,line width=0.5pt] {P(-1.2, 1.9)} -- {P(1.2, 1.9)};\n\\draw[otInk!45,line width=0.5pt] {P(-1.2, 2.75)} -- {P(1.2, 2.75)};\n\\end{{scope}}\n"
    s += f"\\draw[otInk!70,line width=0.8pt] {contour};\n"
    s += f"\\filldraw[fill=otInk!55,draw=otInk!75] {P(-0.2, 3.25)} rectangle {P(0.2, 3.55)};\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75] {P(-0.28, 0.38)} rectangle {P(0.28, 0.52)};\n"
    if noms:
        s += rep(x + 0.45 * k, y + 2.35 * k, x + 1.0, y + 2.35 * k + 0.2, "huile (au-dessus)", "west")
        s += rep(x + 0.45 * k, y + 1.35 * k, x + 1.0, y + 1.35 * k, "eau (au-dessous)", "west")
        s += rep(x + 0.28 * k, y + 0.45 * k, x + 1.0, y + 0.3 * k - 0.1, "robinet", "west")
    return s


# ---------------------------------------------------------------- étiquette d'eau minérale (valeurs en mg/L)
COMPO_C = [("calcium", 12), ("magnésium", 8), ("sodium", 9), ("potassium", 6), ("bicarbonates", 71), ("sulfates", 8), ("chlorures", 14), ("nitrates", 6)]
COMPO_3 = [("calcium", 80), ("magnésium", 26), ("sodium", 6), ("potassium", 2), ("bicarbonates", 290), ("sulfates", 40), ("chlorures", 10), ("nitrates", 4)]


def residu_sec(compo):
    """Résidu sec à 180 °C : somme des masses, moins la part des bicarbonates perdue au séchage (environ 0,51 de leur masse)."""
    return round(sum(v for _, v in compo) - 0.508 * dict(compo)["bicarbonates"])


RES_C, RES_3 = residu_sec(COMPO_C), residu_sec(COMPO_3)


def etiquette(compo):
    lignes = [[f"{compo[k][0]}", f"${compo[k][1]}$", f"{compo[k + 4][0]}", f"${compo[k + 4][1]}$"] for k in range(4)]
    H = hauteur_tableau(lignes)
    s = f"\\filldraw[fill=otNavy!4,draw=otNavy,line width=0.8pt,rounded corners=4pt] (-0.3,0.55) rectangle (6.9,{-H - 1.05:.2f});\n"
    s += lab(3.3, 0.25, "EAU MINÉRALE NATURELLE", "legN", "center") + lab(3.3, -0.12, "composition moyenne (en mg/L)", "leg", "center")
    s += tableau_fig(lignes, [2.3, 0.9, 2.5, 0.9], 0.0, -0.4, entete=False)
    s += lab(3.3, -H - 0.7, f"résidu sec à $180$ °C : ${residu_sec(compo)}$ mg/L", "leg", "center")
    return tikz(s)


# ###################################################################### COURS
def homo_hetero():
    s = ""
    for k, (sorte, nom) in enumerate((("eau", "eau\\\\sucrée"), ("sirop", "sirop de\\\\menthe"), ("boue", "eau\\\\boueuse"), ("eau_huile", "eau et\\\\huile"))):
        x = 1.9 * k + (0.4 if k >= 2 else 0.0)
        s += recipient(x, 0.0, sorte, graine=k + 2) + lab(x, -0.12, nom, "leg", "north")
    s += "\\draw[blue!65!black,line width=0.8pt] (-0.5,1.35) -- (2.4,1.35);\n\\draw[otOrange!85!black,line width=0.8pt] (3.3,1.35) -- (6.6,1.35);\n"
    s += lab(0.95, 1.45, "homogènes", "legB", "south") + lab(4.95, 1.45, "hétérogènes", "legO", "south")
    s += lab(3.05, -1.0, "homogène : une seule partie visible ;\\\\hétérogène : au moins deux parties visibles", "legV", "north")
    return tikz(s)


FIGURES["c_homo_hetero"] = homo_hetero()
FIGURES["c_etiquette"] = etiquette(COMPO_C)
FIGURES["c_evaporation"] = tikz(plaque(0.0, 0.0, 1.8) + coupelle2(0.0, 0.2), lab(0.0, -0.4, "eau distillée :\\\\aucun résidu", "leg", "north"),
                                plaque(3.4, 0.0, 1.8) + coupelle2(3.4, 0.2, True), lab(3.4, -0.4, "eau minérale :\\\\un résidu blanc", "leg", "north"),
                                lab(1.7, -1.35, "après évaporation complète de l’eau", "legV", "north"))


def decant_trois(noms=True, cor=False):
    s = ""
    for k, t in enumerate(("au début", "après $10$ min", "après $1$ h")):
        x = 2.2 * k
        s += decant(x, 0.0, k, graine=11 + k) + lab(x, -0.12, t, "leg", "north")
        if k < 2:
            s += fleche(x + 0.65, 0.7, x + 1.55, 0.7, "flN")
    if cor:
        s += rep(4.4 + 0.3, 0.1, 5.55, 0.1, "dépôt", "west") + rep(4.4 + 0.3, 0.8, 5.55, 0.8, "liquide\\\\plus clair", "west")
    return tikz(s)


FIGURES["c_decantation"] = tikz(decant_trois(cor=True).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""),
                                lab(2.2, -0.75, "les grains tombent peu à peu au fond :\\\\c’est la décantation", "legV", "north"))
FIGURES["c_filtration"] = tikz(filtration_noms())
FIGURES["c_ampoule"] = tikz(ampoule(0.0, 0.0))
FIGURES["c_distillation"] = tikz(distillation_noms())
PUR_C = [(0, 80), (4, 100), (12, 100)]
SALE_C = [(0, 80), (4.4, 102), (12, 105)]
NOMS_C = ("\\node[legB,anchor=west] at (axis cs:12.3,98.6) {eau pure};\n\\node[legO,anchor=west] at (axis cs:12.3,106.2) {eau salée};\n")
FIGURES["c_paliers"] = graphe_t([(PUR_C, "blue!65!black"), (SALE_C, "otOrange!85!black")], 12, 75, 110, "0,2,...,12", "75,80,...,105",
                                extra=NOMS_C, legende="eau pure : palier à $100$ °C ;\\\\eau salée : la température continue de monter")
CHOISIR = [["mélange", "technique", "on récupère"],
           ["solide non dissous\\\\dans un liquide", "décantation,\\\\puis filtration", "le liquide\\\\limpide"],
           ["deux liquides\\\\qui ne se\\\\mélangent pas", "ampoule\\\\à décanter", "chaque\\\\liquide"],
           ["solide dissous\\\\(eau salée)", "évaporation", "le solide\\\\(le sel)"],
           ["solide dissous\\\\(eau salée)", "distillation", "l’eau pure\\\\(le distillat)"]]
FIGURES["c_choisir"] = tikz(tableau_fig(CHOISIR, [3.2, 2.4, 2.3]))


# ###################################################################### EXERCICES
EX1 = [("A", "eau", "eau\\\\sucrée"), ("B", "boue", "eau\\\\boueuse"), ("C", "vinaigrette", "\\\\vinaigrette"),
       ("D", "sirop", "sirop\\\\de menthe"), ("E", "jus", "jus\\\\d’orange"), ("F", "eau", "eau du\\\\robinet")]
HOMO1 = ("A", "D", "F")


def six_recipients():
    s = ""
    for k, (l, sorte, nom) in enumerate(EX1):
        x, y = 2.4 * (k % 3), (2.3 if k < 3 else 0.0)
        s += recipient(x, y, sorte, graine=20 + k) + lab(x, y - 0.12, f"{l} : {nom}" if not nom.startswith("\\\\") else f"{l} :{nom}", "leg", "north")
    return tikz(s)


FIGURES["en1_recipients"] = six_recipients()
FIGURES["ex1_cor"] = tikz(tableau_fig([["homogènes", "hétérogènes"], ["A : eau sucrée", "B : eau boueuse"], ["D : sirop de menthe", "C : vinaigrette"],
                                       ["F : eau du robinet", "E : jus d’orange"]], [3.7, 3.4]))
FIGURES["ex1_cor2"] = tikz(carte([("homogène : on ne distingue", "legB"), ("qu’une seule partie (A, D, F)", "legB"),
                                  ("hétérogène : on distingue au moins", "legO"), ("deux parties (B, C, E)", "legO")], titre="à l’œil nu", larg=6.4))
FIGURES["en2_filtration"] = tikz(filtration_noms(numeros=True))
FIGURES["ex2_cor"] = tikz(filtration_noms())
FIGURES["ex2_cor2"] = tikz(carte([("le filtre retient les grains", "leg"), ("non dissous (le résidu) ;", "leg"),
                                  ("il laisse passer l’eau et ce", "leg"), ("qui y est dissous (le filtrat)", "leg")], titre="ce que fait le filtre", larg=6.0))
FIGURES["en3_etiquette"] = etiquette(COMPO_3)
CA3, V3 = dict(COMPO_3)["calcium"], 1.5
FIGURES["ex3_cor"] = tikz(tableau_fig([["volume d’eau", "$1$ L", "$1{,}5$ L"], ["masse de calcium", f"${CA3}$ mg", f"${fmt(CA3 * V3)}$ mg"]], [3.2, 1.6, 1.8]),
                          fleche(4.2, 0.3, 5.5, 0.3, "flV"), lab(4.85, 0.35, "$\\times 1{,}5$", "legV", "south"))
FIGURES["ex3_cor2"] = tikz(plaque(0.0, 0.0, 1.8) + coupelle2(0.0, 0.2, True, graine=8),
                           lab(0.0, -0.4, f"$1$ L évaporé : ${RES_3}$ mg\\\\de résidu sec", "leg", "north"))
FIGURES["en4_decant"] = decant_trois()
FIGURES["ex4_cor"] = decant_trois(cor=True)


def etapes_h(noms, larg=1.55, gap=0.5, cols=None):
    s = ""
    for k, n in enumerate(noms):
        x = k * (larg + gap)
        c = (cols or ["otNavy"] * len(noms))[k]
        s += f"\\filldraw[fill={c}!6,draw={c},line width=0.8pt,rounded corners=4pt] ({x:.2f},0) rectangle ({x + larg:.2f},1.0);\n"
        s += lab(x + larg / 2, 0.5, n, "leg", "center")
        if k < len(noms) - 1:
            s += fleche(x + larg + 0.06, 0.5, x + larg + gap - 0.06, 0.5, "flN")
    return s


def etapes_v(noms, larg=2.8, h=0.62, gap=0.4):
    s = ""
    for k, (n, c) in enumerate(noms):
        y = -k * (h + gap)
        s += f"\\filldraw[fill={c}!6,draw={c},line width=0.8pt,rounded corners=4pt] ({-larg / 2:.2f},{y:.2f}) rectangle ({larg / 2:.2f},{y + h:.2f});\n"
        s += lab(0.0, y + h / 2, n, "leg", "center")
        if k < len(noms) - 1:
            s += fleche(0.0, y - 0.04, 0.0, y - gap + 0.04, "flN")
    return s


FIGURES["ex4_cor2"] = tikz(etapes_v([("eau boueuse", "brown!60!black"), ("décantation : dépôt au fond", "otNavy"),
                                     ("filtration : résidu sur le filtre", "otNavy"), ("filtrat : eau limpide", "blue!65!black")], larg=5.0))
EX5 = [("1", "sable", "eau + sable\\\\on garde l’eau"), ("2", "eau", "eau salée\\\\on garde le sel"), ("3", "eau", "eau salée\\\\on garde l’eau"),
       ("4", "eau_huile", "eau + huile\\\\on les sépare"), ("5", "the", "thé + feuilles\\\\on enlève\\\\les feuilles")]
TECH5 = ["décantation,\\\\puis filtration", "évaporation", "distillation", "ampoule à décanter", "filtration (passoire)"]


def cinq_melanges():
    s = ""
    for k, (n, sorte, nom) in enumerate(EX5):
        x, y = (2.7 * k, 2.35) if k < 3 else (1.35 + 2.7 * (k - 3), 0.0)
        s += recipient(x, y, sorte, graine=30 + k) + lab(x, y - 0.12, f"{n}. {nom}", "leg", "north")
    return tikz(s)


FIGURES["en5_melanges"] = cinq_melanges()
FIGURES["ex5_cor"] = tikz(tableau_fig([["mélange", "technique"]] + [[f"{n}. {nom.split(chr(92))[0]}", t] for (n, _, nom), t in zip(EX5, TECH5)], [3.0, 3.8]))
FIGURES["ex5_cor2"] = tikz(ampoule(0.0, 0.0))
A6 = [(0, 70), (6, 100), (16, 100)]
B6 = [(0, 70), (6.4, 102), (16, 105)]
NOMS6 = ("\\node[legB,anchor=west] at (axis cs:16.3,98.8) {A};\n\\node[legO,anchor=west] at (axis cs:16.3,106.2) {B};\n")
FIGURES["en6_graphe"] = graphe_t([(A6, "blue!65!black"), (B6, "otOrange!85!black")], 16, 65, 110, "0,2,...,16", "65,70,...,105", extra=NOMS6)
FIGURES["ex6_cor"] = graphe_t([(A6, "blue!65!black"), (B6, "otOrange!85!black")], 16, 65, 110, "0,2,...,16", "65,70,...,105",
                              extra=NOMS6 + "\\draw[otGreenDark,line width=0.8pt,dashed] (axis cs:6,65) -- (axis cs:6,100);\n",
                              legende="A : palier à $100$ °C de $6$ à $16$ min ;\\\\B : pas de palier, la température monte")
FIGURES["ex6_cor2"] = tikz(tableau_fig([["liquide", "palier ?", "conclusion"], ["A", "oui, à $100$ °C", "corps pur\\\\(eau distillée)"],
                                        ["B", "non", "mélange\\\\(eau salée)"]], [1.6, 2.6, 2.6]))
SEL7, V7 = 35, 1000


def marais(vapeur=False):
    s = "\\fill[cyan!35] (0,-0.6) rectangle (1.4,-0.05);\n\\draw[blue!55!black,line width=0.8pt] (0,-0.05) -- (1.4,-0.05);\n"
    s += "\\fill[brown!22] (1.4,-0.6) rectangle (7.3,0);\n\\draw[brown!55!black,line width=0.7pt] (1.4,0) -- (7.3,0);\n"
    for k, (x0, niv) in enumerate(((1.8, -0.05), (3.4, -0.17), (5.0, -0.3))):
        s += f"\\fill[white] ({x0:.2f},-0.42) rectangle ({x0 + 1.2:.2f},0);\n"
        s += f"\\fill[cyan!{30 - 8 * k}] ({x0 + 0.02:.2f},-0.4) rectangle ({x0 + 1.18:.2f},{niv:.2f});\n"
        if k == 2:
            s += coupelle_sel(x0 + 0.6, -0.36)
        if k == 1:
            s += "".join(f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({x0 + 0.2 + 0.2 * j:.2f},-0.36) circle (0.028);\n" for j in range(5))
        s += f"\\draw[brown!55!black,line width=0.7pt] ({x0:.2f},0) -- ({x0:.2f},-0.42) -- ({x0 + 1.2:.2f},-0.42) -- ({x0 + 1.2:.2f},0);\n"
    s += "\\draw[flB] (1.0,0.2) -- (2.0,0.2);\n\\draw[flB] (2.9,0.2) -- (3.6,0.2);\n\\draw[flB] (4.5,0.2) -- (5.2,0.2);\n"
    s += "\\filldraw[fill=white,draw=otInk!55,line width=0.6pt] (6.5,0) -- (6.9,0.55) -- (7.3,0) -- cycle;\n"
    s += soleil(0.7, 1.45, 0.25)
    s += "\\draw[flG] (2.6,1.25) .. controls (3.1,1.4) and (3.5,1.1) .. (4.0,1.25);\n\\draw[flG] (2.8,0.95) .. controls (3.3,1.1) and (3.7,0.8) .. (4.2,0.95);\n"
    s += lab(3.4, 1.45, "vent", "legG", "south")
    if vapeur:
        for xx in (2.4, 4.0, 5.6):
            s += f"\\draw[otInk!40,line width=0.7pt,-{{Stealth[length=1.6mm]}}] ({xx:.2f},0.35) .. controls ({xx + 0.12:.2f},0.5) and ({xx - 0.12:.2f},0.62) .. ({xx:.2f},0.78);\n"
        s += lab(5.6, 0.85, "l’eau s’évapore", "legR", "south")
    s += lab(0.7, -0.7, "mer", "leg", "north") + lab(4.0, -0.7, "bassins peu profonds", "leg", "north") + lab(6.9, -0.7, "sel\\\\récolté", "leg", "north")
    return s


def coupelle_sel(x, y):
    """Couche de sel au fond du dernier bassin."""
    return "".join(f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({x - 0.5 + 0.11 * j:.2f},{y:.2f}) circle (0.03);\n" for j in range(10))


FIGURES["en7_marais"] = tikz(marais())
FIGURES["ex7_cor"] = tikz(tableau_fig([["eau de mer", "$1$ L", f"${nb(V7)}$ L"], ["sel", f"${SEL7}$ g", f"${nb(SEL7 * V7)}$ g"]], [2.2, 1.4, 2.2]),
                          fleche(3.0, 0.3, 4.6, 0.3, "flV"), lab(3.8, 0.35, "$\\times 1~000$", "legV", "south"),
                          lab(2.9, -1.45, f"${nb(SEL7 * V7)}$ g $= {SEL7}$ kg", "legV", "north"))
FIGURES["ex7_cor2"] = tikz(marais(vapeur=True))
ETAPES8 = ["grille", "bassin de\\\\décantation", "filtre\\\\à sable", "désinfection"]
ROLES8 = ["retient les gros déchets\\\\(branches, feuilles)", "les particules tombent\\\\au fond du bassin", "retient les petites\\\\particules",
          "détruit les microbes"]


def station():
    s = ""
    for k in range(4):
        x0 = k * 2.05
        cx = x0 + 0.8
        s += f"\\filldraw[fill=otNavy!4,draw=otNavy!60,line width=0.6pt,rounded corners=3pt] ({x0:.2f},0) rectangle ({x0 + 1.6:.2f},1.3);\n"
        if k == 0:
            s += f"\\fill[{BOUE_C}] ({x0 + 0.15:.2f},0.15) rectangle ({x0 + 1.45:.2f},0.85);\n"
            s += "".join(f"\\draw[otInk!75,line width=1.0pt] ({cx + 0.1 * j:.2f},0.1) -- ({cx + 0.1 * j:.2f},1.1);\n" for j in range(-1, 4))
            s += f"\\fill[green!45!black] ({x0 + 0.4:.2f},0.6) ellipse (0.13 and 0.05);\n\\fill[green!45!black] ({x0 + 0.5:.2f},0.35) ellipse (0.12 and 0.05);\n"
            s += f"\\draw[brown!60!black,line width=1.2pt] ({x0 + 0.25:.2f},0.75) -- ({x0 + 0.62:.2f},0.68);\n"
        elif k == 1:
            s += f"\\fill[brown!8] ({x0 + 0.15:.2f},0.15) rectangle ({x0 + 1.45:.2f},0.85);\n\\fill[{DEPOT_C}] ({x0 + 0.15:.2f},0.15) rectangle ({x0 + 1.45:.2f},0.3);\n"
            s += points(x0 + 0.2, 0.33, x0 + 1.4, 0.6, 8, 40 + k)
        elif k == 2:
            s += "".join(f"\\filldraw[fill=otInk!25,draw=otInk!55,line width=0.3pt] ({x0 + 0.25 + 0.16 * j:.2f},0.24) circle (0.07);\n" for j in range(8))
            s += f"\\fill[{SABLE_C}] ({x0 + 0.15:.2f},0.33) rectangle ({x0 + 1.45:.2f},0.62);\n\\fill[{EAU_C}] ({x0 + 0.15:.2f},0.62) rectangle ({x0 + 1.45:.2f},0.95);\n"
            s += points(x0 + 0.2, 0.36, x0 + 1.4, 0.59, 20, 50, "brown!70!black", 0.022)
        else:
            s += f"\\fill[{EAU_C}] ({x0 + 0.15:.2f},0.15) rectangle ({x0 + 1.45:.2f},0.75);\n"
            s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({cx - 0.04:.2f},0.88) rectangle ({cx + 0.04:.2f},1.08);\n"
            s += f"\\filldraw[fill=red!45,draw=otInk!70,line width=0.5pt,rounded corners=1.5pt] ({cx - 0.08:.2f},1.08) rectangle ({cx + 0.08:.2f},1.24);\n"
            s += f"\\fill[green!45!black] ({cx:.2f},0.81) circle (0.03);\n"
        if k < 3:
            s += fleche(x0 + 1.65, 0.65, x0 + 2.0, 0.65, "flB")
        s += lab(cx, -0.1, f"{k + 1}. {ETAPES8[k]}", "leg", "north")
    return s


FIGURES["en8_station"] = tikz(station())
FIGURES["ex8_cor"] = tikz(tableau_fig([["étape", "rôle"]] + [[f"{k + 1}. {e}", r] for k, (e, r) in enumerate(zip(ETAPES8, ROLES8))], [2.6, 4.4]))
FIGURES["ex8_cor2"] = tikz(carte([("une eau limpide peut contenir", "leg"), ("des substances dissoutes", "leg"), ("et des microbes invisibles", "leg")],
                                 titre="limpide ne veut pas dire potable", larg=6.0, col="red!70!black"))
FIGURES["en9_distillation"] = tikz(distillation_noms(numeros=True))
FIGURES["ex9_cor"] = tikz(distillation_noms(etats=True))
FIGURES["ex9_cor2"] = tikz(plaque(0.0, 0.0, 1.8) + coupelle2(0.0, 0.2), lab(0.0, -0.4, "distillat :\\\\aucun résidu", "leg", "north"),
                           plaque(3.4, 0.0, 1.8) + coupelle2(3.4, 0.2, True, graine=9), lab(3.4, -0.4, "eau du ballon :\\\\du sel", "leg", "north"))
M10, SABLE10, V10 = 50, 32, 200
SEL10 = M10 - SABLE10


def melange10():
    s = balance2(0.0, 0.0, f"${M10}$ g") + coupelle2(0.0, 1.06)
    s += points(-0.3, 1.04, 0.3, 1.13, 14, 61, "brown!70!black", 0.03)
    s += "".join(f"\\filldraw[fill=white,draw=otInk!50,line width=0.3pt] ({-0.25 + 0.1 * j:.2f},{1.06 + 0.03 * (j % 2):.2f}) circle (0.028);\n" for j in range(6))
    s += lab(0.0, -0.12, "sable et sel\\\\mélangés", "leg", "north")
    s += fleche(1.3, 0.8, 2.6, 0.8, "flN") + lab(1.95, 0.88, "+ eau,\\\\on agite", "legN", "south")
    s += recipient(3.6, 0.0, "sable", w=1.1, h=1.35, niv=1.05, graine=62) + lab(3.6, -0.12, f"${V10}$ mL d’eau\\\\+ le mélange", "leg", "north")
    return tikz(s)


FIGURES["en10_melange"] = melange10()


def separation10():
    s = "\\begin{scope}[scale=0.8]\n" + filtration(0.0, 0.0, melange=EAU_C, filtrat=EAU_C, residu=SABLE_C) + "\\end{scope}\n"
    s += lab(0.0, -0.15, "1. filtration :\\\\le sable reste\\\\sur le filtre", "leg", "north")
    s += fleche(1.0, 0.6, 2.4, 0.6, "flN") + lab(1.7, 0.68, "filtrat", "legN", "south")
    s += plaque(3.6, 0.25, 1.8) + coupelle2(3.6, 0.45, True, graine=63)
    s += lab(3.6, -0.15, "2. évaporation :\\\\le sel reste\\\\dans la coupelle", "leg", "north")
    return tikz(s)


FIGURES["ex10_cor"] = separation10()
FIGURES["ex10_cor2"] = tikz(tableau_fig([["", "masse"], ["mélange de départ", f"${M10}$ g"], ["sable récupéré (sec)", f"${SABLE10}$ g"],
                                         ["sel (par différence)", f"${M10} - {SABLE10} = {SEL10}$ g"]], [3.4, 3.2]))
