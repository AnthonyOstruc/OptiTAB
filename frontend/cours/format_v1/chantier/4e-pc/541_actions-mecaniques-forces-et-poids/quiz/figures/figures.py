# -*- coding: utf-8 -*-
r"""Figures du quiz « Actions mécaniques, forces et poids » (physique-chimie 4e, notion 541).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les dessins du cours (figures/figures.py : force, point_G, echelle, doi, sol, table_, balance, dynamometre,
personnage) et les conventions du chapitre : poids en rouge, action d'un support, d'un fil ou d'un crochet en bleu,
autre force en vert foncé (corrections seulement).
Rigueur : chaque force part de son point d'application (poids depuis le centre de gravité G, action d'un fil ou d'un
crochet depuis le point d'attache, action d'un support depuis le centre de la surface de contact) ; flèches à
l'échelle indiquée (corde de la skieuse 270 N → 4,5 cm pour 1 cm / 60 N ; pot 34,3 N → 3,43 cm pour 1 cm / 10 N ;
nichoir 14,7 N → 2,1 cm pour 1 cm / 7 N ; bac 4 410 N → 4,41 cm pour 1 cm / 1 000 N) ; objet immobile = deux flèches
opposées de même longueur ; objet suspendu : G sur la verticale du point d'attache. Énoncés et contexte sans vert et
sans réponse ; aucun texte posé sur un trait ; vert foncé = réponses.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig541_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  cote/.style={otGreenDark,line width=0.8pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
COL_P, COL_S, COL_F = _c.COL_P, _c.COL_S, _c.COL_F
G_T, G_L, G_M = _c.G_T, _c.G_L, _c.G_M
DONNEES = {}                                  # figure -> longueurs de flèches et échelles (relues par la vérification)


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def trait(x0, y0, x1, y1, st):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), hs=None):
    hs = hs or [h] * len(lignes)
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    ys = [0]
    for hh in hs:
        ys.append(ys[-1] - hh)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], ys[i], ys[i + 1]
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    for y in ys:
        s += f"\\draw[tabT] (0,{f(y)}) -- ({f(xs[-1])},{f(y)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(ys[-1])});\n"
    return s, xs, ys


def vchaine(items, ops, larg=4.6, dy=1.15):
    s = ""
    for k, t in enumerate(items):
        s += boite_t(0, -dy * k, t, larg, vert=(k == len(items) - 1))
    for k, op in enumerate(ops):
        y0, y1 = -dy * k - 0.32, -dy * (k + 1) + 0.32
        s += trait(0, y0, 0, y1, f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}")
        if op:
            s += noeud(0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def leg_doi(x, y):
    """Légende d'un diagramme objet-interactions, sur une seule ligne."""
    return (_c.lien(x, y, x + 0.7, y, True) + noeud(x + 0.8, y, "contact", "legP", "west")
            + _c.lien(x + 2.3, y, x + 3.0, y, False) + noeud(x + 3.1, y, "à distance", "legP", "west"))


def G(x, y, cote="west", dx=0.08):
    """Centre de gravité marqué d'un point, avec son nom sur fond blanc (jamais sur un trait)."""
    ax = {"west": (x + dx, y), "east": (x - dx, y)}[cote]
    return (f"\\fill[white] ({f(x)},{f(y)}) circle (0.09);\n" + _c.point_G(x, y)
            + f"\\node[leg,fill=white,inner sep=0.6pt,anchor={cote}] at ({f(ax[0])},{f(ax[1])}) {{G}};\n")


# ====================================================================== objets dessinés
def bac(cx, yb, w=2.0, h=1.1, anneau=True, vide=True, briques=True):
    """Bac grillagé rempli de briques ; anneau A au milieu du bord supérieur (centre en yb + h + 0.11).
    vide : zone blanche autour du centre, pour G et son nom (jamais sur le dessin des briques)."""
    x0, x1 = cx - w / 2, cx + w / 2
    yc = yb + h / 2
    zone = (cx - 0.45, yc - 0.17, cx + 0.15, yc + 0.17)
    s = f"\\fill[otInk!10] ({f(x0)},{f(yb)}) rectangle ({f(x1)},{f(yb + h)});\n"
    bh, bw = 0.22, 0.5
    for r in range(int((h - 0.04) // bh) if briques else 0):
        y = yb + 0.04 + r * bh
        xs = x0 + 0.04 - (bw / 2 if r % 2 else 0)
        while xs < x1 - 0.04:
            a, b = max(xs, x0 + 0.04), min(xs + bw - 0.04, x1 - 0.04)
            coupe = vide and a < zone[2] and b > zone[0] and y < zone[3] and y + bh - 0.05 > zone[1]
            if b - a > 0.06 and not coupe:
                s += (f"\\filldraw[fill=red!25!orange!30,draw=red!45!black!45,line width=0.3pt] "
                      f"({f(a)},{f(y)}) rectangle ({f(b)},{f(y + bh - 0.05)});\n")
            xs += bw
    if vide and briques:
        s += f"\\fill[white,rounded corners=2pt] ({f(zone[0])},{f(zone[1])}) rectangle ({f(zone[2])},{f(zone[3])});\n"
    s += f"\\draw[otInk!75,line width=1.1pt] ({f(x0)},{f(yb)}) rectangle ({f(x1)},{f(yb + h)});\n"
    if anneau:
        s += f"\\draw[otInk!85,line width=1.2pt] ({f(cx)},{f(yb + h + 0.11)}) circle (0.11);\n"
    return s


def crochet(x, ya, haut=None, pale=False):
    """Crochet de grue qui passe dans l'anneau de centre (x, ya) ; câble jusqu'à « haut »."""
    c = "otInk!45" if pale else "otInk!85"
    s = ""
    if haut:
        s += f"\\draw[{c},line width=0.9pt] ({f(x)},{f(ya + 0.85)}) -- ({f(x)},{f(haut)});\n"
    s += (f"\\filldraw[fill={'otInk!25' if pale else 'otInk!55'},draw={c},line width=0.6pt,rounded corners=1pt] "
          f"({f(x - 0.16)},{f(ya + 0.6)}) rectangle ({f(x + 0.16)},{f(ya + 0.85)});\n")
    s += (f"\\draw[{c},line width=1.5pt] ({f(x)},{f(ya + 0.6)}) .. controls ({f(x + 0.15)},{f(ya + 0.56)}) .. ({f(x + 0.15)},{f(ya + 0.42)}) "
          f"-- ({f(x + 0.15)},{f(ya + 0.24)}) arc[start angle=0,end angle=-180,radius=0.15] -- ({f(x - 0.15)},{f(ya + 0.34)});\n")
    return s


def grue(xc, haut=4.6):
    """Mât et flèche de grue en treillis ; chariot au-dessus de x = xc."""
    s = ""
    for xa in (-1.35, -0.95):
        s += trait(xa, 0, xa, haut + 0.3, "otOrange!85!black,line width=0.9pt")
    y = 0.0
    while y < haut:
        s += trait(-1.35, y, -0.95, min(y + 0.4, haut), "otOrange!85!black,line width=0.5pt")
        y += 0.4
    for yy in (haut, haut + 0.3):
        s += trait(-1.9, yy, xc + 1.6, yy, "otOrange!85!black,line width=0.9pt")
    x = -1.9
    while x < xc + 1.6 - 1e-9:
        s += trait(x, haut, min(x + 0.3, xc + 1.6), haut + 0.3, "otOrange!85!black,line width=0.5pt")
        x += 0.3
    s += f"\\filldraw[fill=otInk!55,draw=otInk!85,line width=0.6pt] ({f(xc - 0.22)},{f(haut - 0.15)}) rectangle ({f(xc + 0.22)},{f(haut)});\n"
    return s


def personnage(x, y, h=1.3):
    return _c.personnage(x, y, h, "otOrange!75")


def reveil(x, y, r=0.38):
    """Réveil posé en (x, y) : cadran de centre (x, y + r + 0.1)."""
    cy = y + r + 0.1
    s = ""
    for sg in (-1, 1):
        s += trait(x + sg * 0.18, y + 0.12, x + sg * 0.26, y, "otInk!80,line width=1.4pt")
        s += f"\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.6pt] ({f(x + sg * 0.25)},{f(cy + r * 0.85)}) circle (0.12);\n"
    s += f"\\filldraw[fill=white,draw=otInk!80,line width=1.1pt] ({f(x)},{f(cy)}) circle ({r});\n"
    s += trait(x, cy, x, cy + 0.25, "otInk!80,line width=0.9pt") + trait(x, cy, x + 0.2, cy, "otInk!80,line width=0.9pt")
    return s, cy


def pot(x, y):
    """Pot de peinture de centre (x, y) : bande blanche au milieu, anse au-dessus."""
    s = f"\\filldraw[fill=otNavy!35,draw=otNavy,line width=0.8pt] ({f(x - 0.6)},{f(y - 0.65)}) rectangle ({f(x + 0.6)},{f(y + 0.65)});\n"
    s += f"\\fill[white] ({f(x - 0.57)},{f(y - 0.25)}) rectangle ({f(x + 0.57)},{f(y + 0.25)});\n"
    s += trait(x - 0.68, y + 0.65, x + 0.68, y + 0.65, "otNavy,line width=1.6pt")
    s += (f"\\draw[otInk!70,line width=1pt] ({f(x - 0.55)},{f(y + 0.68)}) .. controls ({f(x - 0.45)},{f(y + 1.35)}) "
          f"and ({f(x + 0.45)},{f(y + 1.35)}) .. ({f(x + 0.55)},{f(y + 0.68)});\n")
    return s


def assiettes(x, y, n=6):
    s = ""
    for k in range(n):
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt,rounded corners=1pt] ({f(x - 0.7)},{f(y + 0.08 * k)}) rectangle ({f(x + 0.7)},{f(y + 0.08 * k + 0.08)});\n"
    return s


def nichoir(x, y):
    """Nichoir posé en y (bas) ; faîte du toit (point d'attache) en (x, y + 1.55) ; G en (x, y + 0.45)."""
    s = f"\\filldraw[fill=brown!30!orange!40,draw=brown!60!black,line width=0.8pt] ({f(x - 0.6)},{f(y)}) rectangle ({f(x + 0.6)},{f(y + 1.0)});\n"
    s += (f"\\filldraw[fill=brown!60!black!70,draw=brown!50!black,line width=0.8pt] ({f(x - 0.78)},{f(y + 1.0)}) -- ({f(x + 0.78)},{f(y + 1.0)}) "
          f"-- ({f(x)},{f(y + 1.55)}) -- cycle;\n")
    s += f"\\fill[black!75] ({f(x)},{f(y + 0.76)}) circle (0.13);\n"
    return s


def branche(x0, x1, y):
    return f"\\draw[brown!55!black,line width=4pt,line cap=round] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y + 0.12)});\n"


# ###################################################################### QUIZ 1
def a1():
    s = "\\shade[ball color=otOrange!60] (0,0.6) circle (0.55);\n"
    s += trait(0, 1.7, 0, 1.22, "agit,line width=1pt") + trait(0, -0.5, 0, -0.02, "agit,line width=1pt")
    s += noeud(0, -0.62, "avant", "legG", "north")
    s += trait(1.0, 0.6, 2.0, 0.6, "flG")
    s += "\\shade[ball color=otOrange!60] (3.3,0.3) ellipse (1.0 and 0.3);\n"
    s += noeud(3.3, -0.62, "après", "legG", "north")
    s += noeud(1.65, -1.25, "la forme change : l’action des mains\\\\déforme la boule", LV, "north")
    return fig(s)


def _filet():
    pts = [(2.5, 2.3), (2.5, 1.7), (2.2, 1.3), (1.95, 0.2)]

    def bez(t):
        u = 1 - t
        return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(*pts))
    return bez


def a2():
    bez = _filet()
    s = "\\draw[otInk!55,line width=4pt,line cap=round] (1.5,3.3) -- (2.5,3.3) -- (2.5,3.05);\n"
    s += "\\draw[cyan!60!black,line width=1.6pt] (2.5,3.0) -- (2.5,2.3) .. controls (2.5,1.7) and (2.2,1.3) .. (1.95,0.2);\n"
    s += "\\filldraw[fill=otNavy!60,draw=otNavy,line width=0.6pt] (0.0,1.45) rectangle (1.5,1.65);\n"
    for k in range(15):
        s += trait(0.05 + 0.1 * k, 1.45, 0.05 + 0.1 * k, 1.25, "otNavy,line width=0.8pt")
    ym = 1.55
    t = min((abs(bez(k / 400)[1] - ym), k / 400) for k in range(401))[1]
    xs = bez(t)[0]
    DONNEES["a2_ecart"] = xs - 1.5
    s += trait(1.56, ym, xs - 0.07, ym, "cote,dashed")
    s += noeud(0.75, 1.75, "pas de contact", LV, "south")
    s += noeud(0.75, 1.15, "peigne frotté", "leg", "north")
    s += noeud(2.65, 2.65, "filet d’eau", "leg", "west")
    s += noeud(1.3, 0.0, "le filet est dévié sans contact :\\\\action à distance, électrique", LV, "north")
    return fig(s)


def a3():
    s, _, _ = tableau([["action", "nature"],
                       ["main $\\rightarrow$ chariot", "contact, localisée"],
                       ["neige $\\rightarrow$ luge", "contact, répartie"],
                       ["aimant $\\rightarrow$ bille", "à distance,\\\\magnétique"],
                       ["Terre $\\rightarrow$ goutte", "à distance,\\\\attraction de la Terre"]],
                      [2.7, 3.9], hs=[0.5, 0.5, 0.5, 0.8, 0.8], verts={(i, 1) for i in range(1, 5)})
    return fig(s)


def cerf_volant(cx, cy):
    s = (f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.8pt] ({f(cx)},{f(cy + 0.55)}) -- ({f(cx + 0.4)},{f(cy)}) "
         f"-- ({f(cx)},{f(cy - 0.8)}) -- ({f(cx - 0.4)},{f(cy)}) -- cycle;\n")
    s += trait(cx, cy + 0.55, cx, cy - 0.8, "red!40!black,line width=0.5pt") + trait(cx - 0.4, cy, cx + 0.4, cy, "red!40!black,line width=0.5pt")
    s += (f"\\draw[otInk!60,line width=0.6pt] ({f(cx)},{f(cy - 0.8)}) .. controls ({f(cx + 0.25)},{f(cy - 1.1)}) and ({f(cx + 0.05)},{f(cy - 1.3)}) "
          f".. ({f(cx + 0.35)},{f(cy - 1.6)});\n")
    for tx, ty in ((cx + 0.12, cy - 1.05), (cx + 0.2, cy - 1.38)):
        s += f"\\fill[otOrange!80] ({f(tx - 0.08)},{f(ty + 0.05)}) -- ({f(tx + 0.08)},{f(ty - 0.05)}) -- ({f(tx + 0.08)},{f(ty + 0.05)}) -- ({f(tx - 0.08)},{f(ty - 0.05)}) -- cycle;\n"
    return s


def a4_enonce():
    s = _c.sol(-0.8, 4.8, 0.0, "otInk!18") + personnage(0, 0)
    s += cerf_volant(3.9, 3.4)
    s += "\\draw[otInk!75,line width=0.6pt] (0.2,0.66) .. controls (1.8,1.3) and (3.0,2.3) .. (3.75,3.15);\n"
    s += _c.vent(0.95, 2.55)
    s += noeud(0.85, 2.95, "vent", "legG", "east")
    s += noeud(2.35, 1.7, "ficelle", "leg", "north west")
    s += noeud(3.9, 4.05, "cerf-volant", "leg", "south")
    return fig(s)


def doi_a(cor):
    obj = {"cerf-volant": (2.1, 1.4), "ficelle": (0.0, 0.0), "air": (2.1, 0.0), "Terre": (4.2, 0.0)}
    s = _c.doi(obj, [("cerf-volant", "ficelle", True), ("cerf-volant", "air", True), ("cerf-volant", "Terre", False)], legende=False)
    s += leg_doi(-0.6, -0.85)
    if cor:
        s += noeud(2.1, -1.35, "$3$ objets agissent : la ficelle, l’air, la Terre", LV, "north")
    return fig(s)


def doi_parachute(cor):
    obj = {"parachutiste": (2.1, 1.4), "parachute": (-0.2, 0.0), "air": (2.1, 0.0), "Terre": (4.4, 0.0)}
    s = _c.doi(obj, [("parachutiste", "parachute", True), ("parachutiste", "air", True), ("parachutiste", "Terre", False)], legende=False)
    if cor:
        for x, t in ((-0.2, "contact"), (2.1, "contact"), (4.4, "à distance")):
            s += noeud(x, -0.42, t, LV, "north")
        s += leg_doi(-0.6, -1.25)
        s += noeud(2.1, -1.7, "$3$ objets ; interaction : le parachutiste\\\\agit aussi sur le parachute", LV, "north")
    else:
        s += leg_doi(-0.6, -0.85)
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_enonce"] = a4_enonce()
FIGURES["a4_corrige"] = doi_a(True)
FIGURES["a5_enonce"] = doi_parachute(False)
FIGURES["a5_corrige"] = doi_parachute(True)


# ###################################################################### QUIZ 2
def b1():
    s = _c.sol(-0.4, 3.9)
    s += "\\filldraw[fill=otNavy!25,draw=otNavy,line width=0.8pt,rounded corners=3pt] (1.5,0.35) rectangle (3.3,1.3);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!85,line width=0.6pt] (2.4,0.3) circle (0.3);\n\\fill[white] (2.4,0.3) circle (0.08);\n"
    s += trait(1.5, 0.7, 0.9, 0.7, "otInk!75,line width=2pt")
    s += G(2.4, 0.85)
    s += _c.force(1.5, 0.7, -1.6, 0.0, COL_F)
    s += noeud(1.45, 0.8, "A", "leg", "south east")
    s += noeud(0.95, 0.58, "barre", "legG", "north")
    s += noeud(0.35, 1.45, "force de la barre,\\\\appliquée en A", LV, "south")
    return fig(s)


def b2():
    L = 270 / 60
    DONNEES["b2"] = (270, 60, L)
    s = trait(0, -0.25, 0, 0.25, "otInk!80,line width=2pt")
    s += _c.force(0, 0, L, 0, COL_S)
    s += noeud(-0.12, 0, "A", "leg", "east")
    s += noeud(L / 2, 0.15, "force de la corde : $270$ N", "legB", "south")
    s += trait(0, -0.5, L, -0.5, "cote") + trait(0, -0.38, 0, -0.62, f"{VD},line width=0.8pt") + trait(L, -0.38, L, -0.62, f"{VD},line width=0.8pt")
    s += noeud(L / 2, -0.66, "$270 \\div 60 = 4{,}5$ cm", LV, "north")
    s += _c.echelle(0, -1.45, 1.0, "$1$ cm pour $60$ N")
    return fig(s)


def b3():
    s = _c.table_(-0.2, 0.0, 2.0)
    r, _ = reveil(0.8, 0.0)
    s += r + noeud(0.8, -1.35, "réveil posé sur\\\\la table de nuit", "legG", "north")
    r, cy = reveil(3.9, 0.0)
    s += r + G(3.9, cy, "east", 0.12)
    s += _c.force(3.9, cy, 0, -1.25, COL_P)
    s += noeud(4.05, cy - 1.25, "poids $P$", "legR", "west")
    s += noeud(4.1, cy - 1.6, "la Terre attire le réveil,\\\\même immobile", LV, "north")
    return fig(s)


def b5(cor):
    L = 3.5 * G_T / 10
    DONNEES["b5"] = (3.5, 10, L)
    s = pot(0, 0) + G(0, 0, "east", 0.1)
    s += _c.force(0, 0, 0, -L, COL_P)
    s += noeud(0.15, -L, "poids $P$", "legR", "west")
    s += _c.echelle(-0.6, -L - 0.75, 1.0, "$1$ cm pour $10$ N")
    if cor:
        s += notes(0.9, -0.9, [("$P = 3{,}5 \\times 9{,}8 = 34{,}3$ N", LV),
                                ("longueur : $34{,}3 \\div 10 = 3{,}43$ cm", LV),
                                ("départ en G, verticale, vers le bas", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = fig(vchaine(["$m = 600$ g", "$m = 0{,}6$ kg", "$P = 0{,}6 \\times 9{,}8$", "$P = 5{,}88$ N"],
                                   ["$\\div 1~000$ : en kg", "$\\times g$", ""], larg=3.6))
FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ###################################################################### QUIZ 3
def carottes(x, y):
    s = ""
    for dx, dy in ((-0.4, 0.0), (-0.2, 0.17), (-0.45, 0.34)):
        xb, ym = x + dx, y + dy + 0.08
        for a in (150, 175, 200):
            s += trait(xb, ym, xb + 0.28 * math.cos(math.radians(a)), ym + 0.28 * math.sin(math.radians(a)), "olive!75!black,line width=0.9pt")
        s += (f"\\filldraw[fill=orange!75,draw=orange!50!black,line width=0.5pt,rounded corners=1pt] ({f(xb)},{f(ym + 0.08)}) "
              f"-- ({f(xb + 0.95)},{f(ym)}) -- ({f(xb)},{f(ym - 0.08)}) -- cycle;\n")
    return s


def c1():
    s = _c.balance(0, 0, "$2$ kg") + carottes(0, 0.66)
    s += noeud(0, -0.15, "balance : elle mesure\\\\la masse, en kg", LV, "north")
    s += _c.dynamometre(2.9, 2.7, 19.6, nmax=20, h=2.3, masse=True, txt_masse="carottes")
    s += noeud(3.0, -0.95, "dynamomètre : il mesure\\\\le poids, en N", "legG", "north")
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = fig(vchaine(["$m = 140$ kg, sur Mars aussi", "$g = 3{,}7$ N/kg sur Mars", "$P = 140 \\times 3{,}7$", "$P = 518$ N"],
                                   ["", "$P = m \\times g$", ""], larg=4.4))
C3 = [("citrouille (Terre)", 3, G_T), ("caisse (Lune)", 20, G_L), ("antenne (Mars)", 9, G_M), ("réservoir (Lune)", 25, G_L)]
DONNEES["c3"] = [(n, m, g, m * g) for n, m, g in C3]
_l3 = [["objet", "calcul", "poids"]] + [[n, f"${m} \\times {_c.fr(g, 1)}$", f"${_c.fmt(m * g)}$ N"] for n, m, g in C3]
_t3, _, _ys3 = tableau(_l3, [2.9, 1.8, 1.4], verts={(i, 2) for i in range(1, 5)})
FIGURES["c3_corrige"] = fig(_t3 + noeud(3.05, _ys3[-1] - 0.15, "du plus petit au plus grand poids", LV, "north"))


def c4():
    L = 1.2
    s = ""
    DONNEES["c4"] = (L, L)
    for j, x0 in enumerate((0.0, 3.4)):
        s += _c.table_(x0, 0.0, 2.2) + assiettes(x0 + 1.1, 0.0)
        if j == 0:
            s += f"\\fill[white] ({f(x0 + 1.1)},0.24) circle (0.07);\n" + _c.point_G(x0 + 1.1, 0.24)
            s += _c.force(x0 + 1.1, 0.24, 0, -L, COL_P)
            s += noeud(x0 + 1.1, -1.35, "poids $P$, depuis G", "legR", "north")
        else:
            s += _c.force(x0 + 1.1, 0.0, 0, L, COL_S)
            s += noeud(x0 + 1.1, -1.35, "action du buffet $R$", "legB", "north")
    s += noeud(2.8, -1.95, "même direction, sens opposés,\\\\même valeur : $R = P$", LV, "north")
    return fig(s)


def c5(cor):
    L = 1.5 * G_T / 7
    DONNEES["c5"] = (1.5, 7, L)
    yb, xa = 0.0, 0.0
    apex = yb + 1.55
    s = branche(-0.9, 2.2, apex + 2.4)
    s += trait(xa, apex, xa, apex + 2.42, "otInk!80,line width=0.9pt")
    s += nichoir(xa, yb)
    if cor:
        s += G(xa, yb + 0.42, "east", 0.12)
        s += _c.force(xa, yb + 0.42, 0, -L, COL_P)
        s += noeud(xa + 0.15, yb + 0.42 - L, "poids $P$", "legR", "west")
        s += _c.force(xa, apex, 0, L, COL_S)
        s += noeud(xa + 0.15, apex + L - 0.1, "action de la corde $T$", "legB", "west")
        s += _c.echelle(-0.9, yb + 0.42 - L - 0.6, 1.0, "$1$ cm pour $7$ N")
        s += notes(0.85, yb + 1.0, [("$P = 1{,}5 \\times 9{,}8 = 14{,}7$ N", LV),
                                   ("immobile : $T = P = 14{,}7$ N", LV),
                                   ("ces deux forces se compensent", LV)])
    else:
        s += noeud(xa + 0.15, apex + 1.2, "corde", "leg", "west")
        s += noeud(xa + 0.95, yb + 0.5, "nichoir", "leg", "west")
        s += noeud(2.2, apex + 2.65, "branche", "legG", "south")
    return fig(s)


FIGURES["c4_corrige"] = c4()
FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)


# ###################################################################### ÉPREUVE : le bac de briques
XB, YB, HB = 1.5, 1.0, 1.1                   # bac du contexte : centre en x, bas, hauteur
YA = YB + HB + 0.11                          # centre de l'anneau A


def contexte():
    s = _c.sol(-2.0, 3.8) + grue(XB) + bac(XB, YB, vide=False) + crochet(XB, YA, 4.45)
    s += noeud(XB + 0.15, 3.75, "câble", "leg", "west")
    s += noeud(XB + 0.25, YA + 0.72, "crochet", "leg", "west")
    s += f"\\draw[rappel] ({f(XB + 0.13)},{f(YA - 0.02)}) -- ({f(XB + 1.4)},{f(YA + 0.25)});\n"
    s += noeud(XB + 1.45, YA + 0.25, "anneau A", "leg", "west")
    s += noeud(XB, YB - 0.05, "bac de briques", "leg", "north")
    return fig(s)


def x1():
    s = bac(0, 0, vide=False) + crochet(0, HB + 0.11, HB + 1.6)
    s += f"\\draw[{VD},line width=1pt] (0,{f(HB + 0.15)}) circle (0.3);\n"
    s += noeud(0.45, HB + 0.4, "un seul point de contact, en A :\\\\action de contact localisée", LV, "south west")
    return fig(s)


def x2():
    obj = {"bac": (1.6, 1.4), "crochet": (0.0, 0.0), "Terre": (3.2, 0.0)}
    s = _c.doi(obj, [("bac", "crochet", True), ("bac", "Terre", False)], legende=False)
    s += noeud(0.0, -0.42, "contact :\\\\trait plein", LV, "north")
    s += noeud(3.2, -0.42, "à distance :\\\\pointillés", LV, "north")
    s += leg_doi(-0.4, -1.55)
    return fig(s)


def x3():
    ya = HB + 0.11
    s = bac(0, 0) + crochet(0, ya, ya + 2.1, pale=True) + G(0, HB / 2, "east", 0.12)
    s += _c.force(0, ya, 0, 1.6, COL_S)
    s += noeud(0.3, ya + 1.5, "force du crochet", "legB", "west")
    s += notes(-1.0, -0.2, [("point d’application : l’anneau A", LV), ("direction : la verticale", LV),
                            ("sens : vers le haut", LV), ("unité de la valeur : le newton (N)", LV)])
    return fig(s)


def x5():
    L = 450 * G_T / 1000
    DONNEES["x5"] = (450, 1000, L)
    ya = HB + 0.11
    s = bac(0, 0) + crochet(0, ya, ya + 1.4, pale=True) + G(0, HB / 2, "east", 0.12)
    s += _c.force(0, HB / 2, 0, -L, COL_P)
    s += noeud(0.15, HB / 2 - L, "poids $P$", "legR", "west")
    s += _c.echelle(-1.0, HB / 2 - L - 0.6, 1.0, "$1$ cm pour $1~000$ N")
    s += notes(1.2, -0.2, [("$P = 4~410$ N", LV), ("$4~410 \\div 1~000 = 4{,}41$ cm", LV),
                           ("départ en G, vers le bas", LV)])
    return fig(s)


_t6, _, _ys6 = tableau([["", "sur la Terre", "sur la Lune"], ["$g$", "$9{,}8$ N/kg", "$1{,}6$ N/kg"],
                        ["masse", "$450$ kg", "$450$ kg"], ["poids", "$4~410$ N", "$720$ N"]],
                       [1.4, 1.9, 1.9], verts={(2, 2), (3, 2)})


def vignette(x0, y0, sorte, L=1.0):
    """Bac suspendu (bas en y0) et ses deux forces : sorte 1 = poids depuis A, 2 = crochet trop court, 3 = juste,
    4 = poids penché."""
    w, h = 1.3, 0.8
    gy, ya = y0 + h / 2, y0 + h + 0.09
    s = bac(x0, y0, w, h, anneau=False, briques=False)
    s += f"\\draw[otInk!85,line width=1pt] ({f(x0)},{f(ya)}) circle (0.09);\n"
    s += trait(x0, ya + 0.09, x0, ya + 1.5, "otInk!60,line width=0.9pt")
    s += G(x0, gy, "east", 0.12)
    s += noeud(x0 - 0.1, ya + 0.02, "A", "leg", "south east")
    lc = 0.5 * L if sorte == 2 else L
    s += _c.force(x0, ya, 0, lc, COL_S)
    if sorte == 1:
        s += _c.force(x0, ya, 0, -L, COL_P)
    elif sorte == 4:
        a = math.radians(25)
        s += _c.force(x0, gy, L * math.sin(a), -L * math.cos(a), COL_P)
    else:
        s += _c.force(x0, gy, 0, -L, COL_P)
    DONNEES.setdefault("x8", {})[sorte] = {"crochet": lc, "poids": L, "poids_depuis": "A" if sorte == 1 else "G",
                                            "poids_vertical": sorte != 4}
    return s, y0 - 0.75


def x8(cor):
    s = ""
    pos = {1: (0.0, 0.0), 2: (3.4, 0.0), 3: (0.0, -4.3), 4: (3.4, -4.3)}
    cause = {1: "poids pas en G", 2: "crochet trop court", 3: "juste", 4: "poids penché"}
    for k, (x0, y0) in pos.items():
        v, ybas = vignette(x0, y0, k)
        s += v
        if cor:
            st = LV if k == 3 else "legG"
            s += noeud(x0, ybas, f"schéma {k} :\\\\{cause[k]}", st, "north")
            if k == 3:
                s += f"\\draw[{VD},line width=1.2pt,rounded corners=4pt] ({f(x0 - 1.25)},{f(y0 - 1.7)}) rectangle ({f(x0 + 1.25)},{f(y0 + 2.55)});\n"
        else:
            s += noeud(x0, ybas, f"schéma {k}", "leg", "north")
    return fig(s)


FIGURES["x_contexte"] = contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = fig(vchaine(["$m = 450$ kg", "$P = m \\times g = 450 \\times 9{,}8$", "$P = 4~410$ N"], ["", ""], larg=4.6))
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = fig(_t6 + noeud(2.6, _ys6[-1] - 0.15, "la masse ne change pas ;\\\\le poids change avec $g$", LV, "north"))
FIGURES["x7_corrige"] = fig(vchaine(["$m = 450 + 30 \\times 3 = 540$ kg", "$P = 540 \\times 9{,}8 = 5~292$ N", "crochet : $5~292$ N, vers le haut"],
                                   ["", "compensation"], larg=5.4))
FIGURES["x8_enonce"] = x8(False)
FIGURES["x8_corrige"] = x8(True)
