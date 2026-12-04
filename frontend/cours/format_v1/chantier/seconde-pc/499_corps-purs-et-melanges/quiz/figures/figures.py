# -*- coding: utf-8 -*-
r"""Figures du quiz « Corps purs et mélanges » (physique-chimie Seconde, notion 499).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Verrerie (bécher, éprouvette) reprise des figures du cours (../../figures/figures.py).
Valeurs calculées ici, relues par verif_quiz.py (POINTS). Énoncés sans vert ; corrigés en vert (otGreenDark) ;
largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig499_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
becher, eprouvette, axe_refroid, courbe = _cours.becher, _cours.eprouvette, _cours.axe_refroid, _cours.courbe

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  verre/.style={otInk!70,line width=0.8pt},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  flN/.style={otNavy,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"
JAUNE = "yellow!75!orange"
BLEU = "blue!65!cyan"
ROUGE = "red!70!black"


def f(v):
    return f"{v:.3f}"


def fr(v, nd=2):
    return f"{v:.{nd}f}".replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.55):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def rect(x0, y0, x1, y1, cont="otNavy", rem="white", lw=0.6):
    return f"\\draw[{cont},fill={rem},line width={lw}pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche_bas(x, y0, y1, t=None):
    s = f"\\draw[fl] ({f(x)},{f(y0)}) -- ({f(x)},{f(y1)});\n"
    if t:
        s += noeud(x + 0.12, (y0 + y1) / 2, t, "petit,text=otNavy", "west")
    return s


def rappel(x0, y0, x1, y1, t, st="petit", ancre="west"):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n" + noeud(x1 + (0.04 if ancre == "west" else -0.04), y1, t, st, ancre)


def tableau(lignes, larg, h=0.5, verts=(), oranges=(), st_corps="cel"):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = st_corps
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def tube(x, y, couches, haut=2.0, larg=0.55, bouche=True):
    """Tube à essais, fond arrondi ; couches : liste (hauteur, couleur) de bas en haut."""
    r = larg / 2
    s = f"\\begin{{scope}}\n\\clip ({f(x - r)},{f(y + haut)}) -- ({f(x - r)},{f(y + r)}) arc (180:360:{f(r)}) -- ({f(x + r)},{f(y + haut)}) -- cycle;\n"
    yy = y
    for h, c in couches:
        s += f"\\fill[{c}] ({f(x - r)},{f(yy)}) rectangle ({f(x + r)},{f(yy + h)});\n"
        yy += h
    s += "\\end{scope}\n"
    s += f"\\draw[verre] ({f(x - r)},{f(y + haut)}) -- ({f(x - r)},{f(y + r)}) arc (180:360:{f(r)}) -- ({f(x + r)},{f(y + haut)});\n"
    if bouche:
        s += (f"\\draw[verre] ({f(x - r - 0.07)},{f(y + haut + 0.04)}) -- ({f(x - r)},{f(y + haut)}) "
              f"({f(x + r)},{f(y + haut)}) -- ({f(x + r + 0.07)},{f(y + haut + 0.04)});\n")
    return s


def points(xy, couleur, r=0.045):
    return "".join(f"\\fill[{couleur}] ({f(a)},{f(b)}) circle ({r});\n" for a, b in xy)


def barre(x0, y, W, parts, h=0.45):
    """parts : liste (pourcentage, remplissage) de gauche à droite ; renvoie le code et les abscisses des milieux."""
    s, cum, mil = "", 0.0, []
    for p, c in parts:
        a, b = x0 + W * cum / 100, x0 + W * (cum + p) / 100
        s += f"\\fill[{c}] ({f(a)},{f(y)}) rectangle ({f(b)},{f(y + h)});\n"
        mil.append((a + b) / 2)
        cum += p
    s += f"\\draw[otInk!60,line width=0.4pt] ({f(x0)},{f(y)}) rectangle ({f(x0 + W)},{f(y + h)});\n"
    return s, mil


def plaque(depots, front, noms, k=0.4, pas=0.75, droite=True):
    """depots : liste de listes (hauteur en cm, couleur) ; renvoie le code, la largeur et la fonction y(h)."""
    larg = pas * (len(depots) - 1) + 1.0
    Y = lambda h: (1.0 + h) * k  # noqa: E731
    s = f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (0,0) rectangle ({f(larg)},{f(Y(front + 0.2))});\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0.12,{f(Y(0))}) -- ({f(larg - 0.12)},{f(Y(0))});\n"
    s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{f(Y(front))}) -- ({f(larg)},{f(Y(front))});\n"
    for i, (taches, nom) in enumerate(zip(depots, noms)):
        xx = 0.5 + pas * i
        s += f"\\fill[otInk!70] ({f(xx)},{f(Y(0))}) circle (0.035);\n"
        for hh, c in taches:
            s += f"\\fill[{c}] ({f(xx)},{f(Y(hh))}) ellipse (0.17 and 0.085);\n"
        s += noeud(xx, -0.05, nom, "petit", "north")
    if droite:
        s += rappel(larg, Y(front), larg + 0.25, Y(front), "front de l’éluant", "petit,text=otNavy")
        s += rappel(larg, Y(0), larg + 0.25, Y(0), "ligne de dépôt", "petit,text=otMuted")
    return s, larg, Y


# ====================================================================== quiz 1
# a1 : sable dans l'eau (hétérogène), eau salée et sirop dilué (homogènes)
_grains = [(-0.42 + 0.085 * i + 0.03 * (i % 3), 0.06 + 0.07 * ((i * 7) % 4)) for i in range(11)]
_c = becher(0.0, 0.0, [(1.0, "otNavy!10")]) + points(_grains, "brown!70!black", 0.04)
_c += becher(2.0, 0.0, [(1.0, "otNavy!14")]) + becher(4.0, 0.0, [(1.0, "red!22")])
_c += noeud(0.0, -0.08, "sable\\\\et eau", "petit", "north") + noeud(2.0, -0.08, "eau\\\\salée", "petit", "north")
_c += noeud(4.0, -0.08, "sirop\\\\dilué", "petit", "north")
_c += noeud(0.0, -0.85, "hétérogène", f"petit,text={VD}", "north") + noeud(2.0, -0.85, "homogène", "petit,text=otNavy", "north")
_c += noeud(4.0, -0.85, "homogène", "petit,text=otNavy", "north")
FIGURES["a1_corrige"] = fig(_c + notes(-0.65, -1.35, [("on distingue les grains de sable :", LV), ("mélange hétérogène", LV)]))
POINTS["a1"] = {"grains": len(_grains)}

# a2 : glace → eau liquide, mêmes molécules
_ordre = [(0.3 + 0.4 * i, 0.3 + 0.4 * j) for i in range(3) for j in range(3)]
_desordre = [(3.55, 0.25), (3.95, 0.5), (4.35, 0.2), (4.7, 0.55), (3.7, 0.75), (4.15, 0.85), (4.55, 0.9), (3.45, 0.55), (4.85, 0.25)]
_c = rect(0.0, 0.0, 1.4, 1.2, "otNavy!70", "otSky", 0.7) + points(_ordre, "otNavy", 0.07)
_c += f"\\draw[fl] (1.65,0.6) -- (2.85,0.6);\n" + noeud(2.25, 0.72, "fusion", "petit,text=otNavy", "south")
_c += becher(4.15, 0.0, [(1.05, "otNavy!10")], larg=1.6, haut=1.3) + points(_desordre, "otNavy", 0.07)
_c += noeud(0.7, -0.08, "glace (solide)", "petit", "north") + noeud(4.15, -0.08, "eau (liquide)", "petit", "north")
FIGURES["a2_corrige"] = fig(_c + notes(-0.1, -0.6, [
    (r"les mêmes molécules $\ce{H2O}$ dans les deux états :", LV),
    ("la glace d’eau distillée est un corps pur", LV)]))
POINTS["a2"] = {"molecules": (len(_ordre), len(_desordre))}

# a3 : trois corps purs, trois mélanges
_lig = [["corps purs", "mélanges"], ["eau distillée", "air"], ["diamant", "eau de mer"], [r"$\ce{CO2}$ (extincteur)", "vinaigre"]]
_t, _w, _b = tableau(_lig, [2.9, 2.9], h=0.5, verts={(i, 0) for i in range(1, 4)})
FIGURES["a3_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("une seule espèce chimique : $3$ corps purs", LV)]))
POINTS["a3"] = {"purs": 3, "melanges": 3}

# a4 : quatre échantillons
_n2 = [(0.0 + dx, 0.25 + dy) for dx, dy in ((-0.12, 0.0), (0.1, 0.12), (-0.08, 0.35), (0.12, 0.5), (-0.1, 0.7))]
_air = [(1.6 + dx, 0.45 + dy) for dx, dy in ((-0.12, 0.0), (0.1, 0.25), (-0.06, 0.55), (0.12, 0.85), (-0.1, 1.15), (0.05, 1.35))]
_c = tube(0.0, 0.0, [(1.0, "otSky")]) + points(_n2, "otNavy", 0.045)
_c += tube(1.6, 0.0, [(2.0, "white")]) + points(_air[:4], "otNavy", 0.045) + points(_air[4:], OR, 0.045)
_c += tube(3.2, 0.0, [(0.75, "otNavy!14"), (0.55, "brown!35")]) + tube(4.8, 0.0, [(1.3, "otNavy!12")])
for _x, _nom, _cat in ((0.0, "diazote\\\\liquide", "corps pur"), (1.6, "air", "mélange\\\\homogène"),
                       (3.2, "eau et\\\\pétrole", "deux\\\\couches"), (4.8, "eau et\\\\acétone", "une seule\\\\phase")):
    _c += noeud(_x, -0.08, _nom, "petit", "north") + noeud(_x, -0.95, _cat, f"petit,text={VD}", "north")
FIGURES["a4_corrige"] = fig(_c + notes(-0.4, -1.85, [("pétrole (en haut) : non miscible avec l’eau", "legG"), ("et moins dense qu’elle", "legG")]))
POINTS["a4"] = {"tubes": 4}


# a5 : ampoule à décanter, dichlorométhane en bas
def ampoule(x, y, couches):
    corps = (f"({f(x - 0.15)},{f(y + 2.6)}) .. controls ({f(x - 0.95)},{f(y + 2.2)}) and ({f(x - 0.85)},{f(y + 0.9)}) .. "
             f"({f(x - 0.07)},{f(y + 0.35)}) -- ({f(x + 0.07)},{f(y + 0.35)}) .. controls ({f(x + 0.85)},{f(y + 0.9)}) and "
             f"({f(x + 0.95)},{f(y + 2.2)}) .. ({f(x + 0.15)},{f(y + 2.6)})")
    s = f"\\begin{{scope}}\n\\clip {corps} -- cycle;\n"
    yy = y + 0.35
    for h, c in couches:
        s += f"\\fill[{c}] ({f(x - 1)},{f(yy)}) rectangle ({f(x + 1)},{f(yy + h)});\n"
        yy += h
    s += "\\end{scope}\n"
    s += f"\\draw[verre] ({f(x - 0.15)},{f(y + 3.0)}) -- {corps} -- ({f(x + 0.15)},{f(y + 3.0)});\n"
    s += f"\\draw[verre] ({f(x - 0.05)},{f(y + 0.35)}) -- ({f(x - 0.05)},{f(y - 0.3)}) ({f(x + 0.05)},{f(y + 0.35)}) -- ({f(x + 0.05)},{f(y - 0.3)});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.5pt] ({f(x - 0.18)},{f(y + 0.02)}) rectangle ({f(x + 0.18)},{f(y + 0.14)});\n"
    return s


_c = ampoule(0.0, 0.0, [(0.75, "otInk!12"), (0.85, "otNavy!16")])
_c += rappel(0.55, 1.55, 1.15, 1.55, "eau : $1{,}00$ g/mL", "petit,text=otNavy")
_c += rappel(0.45, 0.75, 1.15, 0.75, "dichlorométhane :\\\\$1{,}33$ g/mL", f"petit,text={VD}")
FIGURES["a5_corrige"] = fig(_c + notes(-0.9, -0.5, [
    ("le liquide le plus dense forme la couche du bas", LV),
    ("au repos, les deux couches se reforment", "legG")]))
POINTS["a5"] = {"rho": {"eau": 1.00, "dichloromethane": 1.33}, "bas": "dichloromethane"}

# ====================================================================== quiz 2
# b1 : bûchette rallumée dans le dioxygène
_c = tube(0.0, 0.0, [(2.0, "otSky!70")], haut=2.2, larg=0.8)
_c += f"\\draw[brown!60!black,line width=2.2pt,line cap=round] (0.55,3.6) -- (0.08,2.05);\n"
_c += f"\\fill[{OR}] (0.04,1.92) ellipse (0.09 and 0.17);\n\\fill[yellow!80!orange] (0.04,1.88) ellipse (0.05 and 0.1);\n"
_c += noeud(0.0, 0.75, r"$\ce{O2}$", "cel,text=otNavy")
_c += rappel(0.12, 1.95, 1.0, 2.35, "la bûchette\\\\se rallume", f"petit,text={VD}")
FIGURES["b1_corrige"] = fig(_c + notes(-0.8, -0.35, [
    ("dioxygène : il rallume une bûchette incandescente", LV),
    (r"$\ce{CO2}$ : eau de chaux troublée ; $\ce{H2}$ : détonation", "legG")]))
POINTS["b1"] = {"gaz": "O2"}

# b2 : refroidissement sans palier, de -1 °C à -6 °C
_MEL = [(0, 15), (3, -1), (10, -6), (13, -12)]
_c = courbe(_MEL, "otNavy")
_c += "\\draw[otGreenDark,line width=0.5pt,dash pattern=on 3pt off 2pt] (axis cs:0,-1) -- (axis cs:3,-1);\n"
_c += "\\draw[otGreenDark,line width=0.5pt,dash pattern=on 3pt off 2pt] (axis cs:0,-6) -- (axis cs:10,-6);\n"
_c += "\\draw[otGreenDark,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (axis cs:3,-12) -- (axis cs:10,-12);\n"
FIGURES["b2_corrige"] = fig(
    "\\begin{axis}[otWeb, axis lines=left, width=5.4cm, height=4.0cm, xmin=0, xmax=13.5, ymin=-14, ymax=18, "
    "xtick={0,2,...,12}, ytick={-10,-6,-1,10}, xlabel={$t$ (min)}, ylabel={$\\theta$ (°C)}, "
    "every axis x label/.style={at={(axis description cs:1,0)},anchor=west,text=otMuted}, "
    "every axis y label/.style={at={(axis description cs:0,1)},anchor=south,text=otMuted}]\n"
    + _c + "\\end{axis}\n" + notes(-0.6, -0.75, [
        ("solidification (flèche) : de $-1$ °C à $-6$ °C", LV), ("pas de palier : c’est un mélange", LV)]))
POINTS["b2"] = {"courbe": _MEL, "debut": -1, "fin": -6}

# b3 : déplacement d'eau, lest en plomb
_k = 0.05
_c = eprouvette(0.0, 0.0, 40.0, v_max=50, k=_k, graduations=10)
_c += eprouvette(3.0, 0.0, 45.0, v_max=50, k=_k, graduations=10)
_c += f"\\filldraw[fill=otInk!45,draw=otInk!80,line width=0.5pt] (2.82,0.03) rectangle (3.18,0.33);\n"
_c += rappel(-0.35, 40 * _k, -0.75, 40 * _k, "$40{,}0$ mL", "petit", "east")
_c += rappel(3.35, 45 * _k, 3.75, 45 * _k, "$45{,}0$ mL", "petit")
_c += rappel(3.18, 0.18, 3.75, 0.55, "lest", "petit,text=otMuted")
_c += f"\\draw[fl] (0.75,1.3) -- (2.25,1.3);\n"
_c += noeud(0.0, -0.22, "avant", "petit", "north") + noeud(3.0, -0.22, "après", "petit", "north")
FIGURES["b3_corrige"] = fig(_c + notes(-0.9, -0.75, [
    ("$V = 45{,}0 - 40{,}0 = 5{,}0$ mL $= 5{,}0$ cm³", LV),
    (r"$\rho = \frac{56{,}5}{5{,}0} = 11{,}3$ g/cm³ : du plomb", LV)], pas=0.62))
POINTS["b3"] = {"V": 45.0 - 40.0, "rho": 56.5 / (45.0 - 40.0)}

# b4 : cuve, plaque et étapes
_c = f"\\draw[verre] (0,3.0) -- (0,0) -- (2.4,0) -- (2.4,3.0);\n\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (-0.1,3.0) rectangle (2.5,3.12);\n"
_c += "\\fill[otSky] (0.02,0.02) rectangle (2.38,0.4);\n"
_c += "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (0.6,0.08) rectangle (1.8,2.85);\n"
_c += "\\fill[otSky!80] (0.61,0.09) rectangle (1.79,2.35);\n"
_c += "\\draw[otInk!60,line width=0.5pt] (0.7,0.75) -- (1.7,0.75);\n"
_c += points([(0.95, 0.75), (1.45, 0.75)], "otInk!80", 0.04)
_c += "\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0.6,2.35) -- (1.8,2.35);\n"
_c += rappel(1.7, 0.75, 2.8, 0.75, "$1$. ligne de dépôt (crayon)", f"petit,text={VD}")
_c += rappel(1.45, 0.8, 2.8, 1.45, "$2$. dépôts", f"petit,text={VD}")
_c += rappel(2.38, 0.2, 2.8, 0.15, "$3$. éluant sous la ligne", f"petit,text={VD}")
_c += rappel(1.8, 2.35, 2.8, 2.35, "$4$. front marqué", f"petit,text={VD}")
FIGURES["b4_corrige"] = fig(_c + notes(-0.1, -0.2, [("$5$. révélation sous lampe ultraviolette", LV)]))
POINTS["b4"] = {"etapes": 5, "eluant": 0.4, "depot": 0.75}

# b5 : encre noire N et encres J, R, B ; D = 8,0 cm
_D5 = 8.0
_dep5 = [[(2.0, JAUNE), (6.0, BLEU)], [(2.0, JAUNE)], [(4.4, ROUGE)], [(6.0, BLEU)]]
_noms5 = ["N", "J", "R", "B"]
_c, _l5, _Y5 = plaque(_dep5, _D5, _noms5)
FIGURES["b5_enonce"] = fig(_c)
_c, _l5, _Y5 = plaque(_dep5, _D5, _noms5, droite=False)
for _h, _txt in ((6.0, "$R_f = 0{,}75$"), (2.0, "$R_f = 0{,}25$")):
    _c += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.3,{f(_Y5(_h))}) -- ({f(_l5)},{f(_Y5(_h))});\n"
    _c += noeud(_l5 + 0.12, _Y5(_h), _txt, f"petit,text={VD}", "west")
_c += f"\\draw[flN] (-0.25,{f(_Y5(0))}) -- (-0.25,{f(_Y5(_D5))});\n" + noeud(-0.32, _Y5(_D5 / 2), "$D$", "petit,text=otNavy", "east")
FIGURES["b5_corrige"] = fig(_c + notes(-0.6, -0.55, [
    ("N : taches de J et de B, pas de R", LV),
    (r"$R_f = \frac{6{,}0}{8{,}0}$ et $\frac{2{,}0}{8{,}0}$", LV)]))
POINTS["b5"] = {"D": _D5, "N": [h for h, _ in _dep5[0]], "refs": {n: [h for h, _ in d] for n, d in zip(_noms5[1:], _dep5[1:])},
                "Rf": [h / _D5 for h, _ in _dep5[0]]}

# ====================================================================== quiz 3
# c1 : 350 L d'air
_W = 5.6
_c, _m = barre(0.0, 0.0, _W, [(78, "otGreen!35"), (21, "otNavy!18"), (1, "otInk!40")])
_c += rappel(_m[0], 0.45, _m[0], 0.75, "diazote : $78\\ \\%$", f"petit,text={VD}", "south")
_c += rappel(_m[1], 0.0, _m[1], -0.3, "dioxygène : $21\\ \\%$", "petit,text=otNavy", "north")
FIGURES["c1_corrige"] = fig(_c + notes(-0.1, -0.85, [(r"$V = 350 \times \frac{78}{100} = 273$ L de diazote", LV)], pas=0.6))
POINTS["c1"] = {"V": 350 * 78 / 100}

# c2 : confiture, 270 g de sucre sur 450 g
_c, _m = barre(0.0, 0.0, _W, [(60, "otGreen!35"), (40, "otNavy!12")])
_c += noeud(_m[0], 0.225, "sucre : $270$ g", f"petit,text={VD}") + noeud(_m[1], 0.225, "reste : $180$ g", "petit,text=otNavy")
_c += f"\\draw[flN] (0,0.75) -- ({f(_W)},0.75);\n" + noeud(_W / 2, 0.85, "confiture : $450$ g", "petit,text=otNavy", "south")
FIGURES["c2_corrige"] = fig(_c + notes(-0.1, -0.15, [(r"$w = \frac{270}{450} \times 100 = 60\ \%$", LV)], pas=0.6))
POINTS["c2"] = {"w": 270 / 450 * 100, "reste": 450 - 270}

# c3 : pièce de 10 centimes, 89 % de cuivre
_c = f"\\filldraw[fill=yellow!35!orange!40,draw=otInk!70,line width=0.7pt] (0.55,0.25) circle (0.45);\n"
_c += noeud(0.55, -0.25, "pièce : $4{,}10$ g", "petit", "north")
_b, _m = barre(1.6, 0.03, 4.4, [(89, "otGreen!35"), (11, "otNavy!15")])
_c += _b + noeud(_m[0], 0.255, "cuivre : $3{,}65$ g", f"petit,text={VD}")
_c += rappel(_m[1], 0.48, _m[1], 0.85, "autres : $0{,}45$ g", "petit,text=otNavy", "south")
FIGURES["c3_corrige"] = fig(_c + notes(-0.1, -0.8, [(r"$m = 4{,}10 \times \frac{89}{100} \approx 3{,}65$ g", LV)], pas=0.6))
POINTS["c3"] = {"m": 4.10 * 89 / 100, "autres": 4.10 * 11 / 100}

# c4 : quatre pourcentages
_r4 = [("sel", r"$\dfrac{24}{300}$", 24 / 300), ("dioxygène", r"$\dfrac{9}{30}$", 9 / 30),
       ("étain", r"$\dfrac{0{,}24}{2{,}0}$", 0.24 / 2.0), ("éthanol", r"$\dfrac{6{,}25}{125}$", 6.25 / 125)]
_lig = [["constituant", "calcul", "pourcentage"]] + [[n, c, f"${round(100 * v)}\\ \\%$"] for n, c, v in _r4]
_t, _w, _b = tableau(_lig, [2.2, 1.6, 2.4], h=0.95, verts={(i, 2) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("étain : kilogrammes divisés par kilogrammes", "legG")]))
POINTS["c4"] = {"w": [100 * v for _, _, v in _r4]}

# c5 : programme sur l'air
_vol = {"diazote": 390.0, "dioxygène": 105.0, "argon": 5.0}
_tot = sum(_vol.values())
_c, _m = barre(0.0, 0.0, _W, [(78, "otNavy!12"), (21, "otGreen!35"), (1, "otInk!40")])
_c += noeud(_m[0], 0.225, "$390{,}0$", "petit,text=otNavy") + noeud(_m[1], 0.225, "$105{,}0$", f"petit,text={VD}")
_c += f"\\draw[flN] (0,0.75) -- ({f(_W)},0.75);\n" + noeud(_W / 2, 0.85, "total $= 500{,}0$", "petit,text=otNavy", "south")
_aff = "\\\\".join(f"\\texttt{{{n} {round(v / _tot * 100, 1)}}}" for n, v in _vol.items())
_c += f"\\node[petit,text={VD},draw=otRule,fill=otSky!40,rounded corners=2pt,inner sep=4pt,anchor=north west] at (0,-0.35) {{{_aff}}};\n"
FIGURES["c5_corrige"] = fig(_c + noeud(2.75, -0.55, "affichage :\\\\pourcentages\\\\en volume", "petit,text=otMuted", "north west"))
POINTS["c5"] = {"total": _tot, "x": {n: round(v / _tot * 100, 1) for n, v in _vol.items()}}

# ====================================================================== épreuve : sirop de menthe
_DX = 7.5
_depx = [[(1.8, JAUNE), (4.5, BLEU)], [(1.8, JAUNE)], [(4.5, BLEU)]]
_nomsx = ["S", "E102", "E131"]
_c, _lx, _Yx = plaque(_depx, _DX, _nomsx, k=0.42, pas=0.9)
FIGURES["ex_enonce"] = fig(_c)
POINTS["epreuve"] = {"D": _DX, "S": [h for h, _ in _depx[0]], "E102": 1.8, "E131": 4.5}

# x1 : un mélange homogène de plusieurs espèces
_c = becher(0.0, 0.0, [(1.1, "otGreen!30")], larg=1.3, haut=1.5)
for _k, _t in enumerate(["eau", "sucre", "arôme de menthe", "E102 (jaune)", "E131 (bleu)"]):
    _c += rappel(0.5, 0.95 - 0.2 * _k, 1.2, 1.6 - 0.4 * _k, _t, "petit")
FIGURES["x1_corrige"] = fig(_c + notes(-0.75, -0.35, [
    ("plusieurs espèces : un mélange", LV), ("limpide, une seule phase : homogène", LV)]))
POINTS["x1"] = {"especes": 5}

# x2 : sulfate de cuivre anhydre blanc → bleu
_c = "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] (0,0) arc (180:360:0.7 and 0.3) -- cycle;\n"
_c += "\\fill[white] (0.7,0.0) ellipse (0.55 and 0.08);\n\\draw[otInk!40,line width=0.4pt] (0.7,0.0) ellipse (0.55 and 0.08);\n"
_c += "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] (3.2,0) arc (180:360:0.7 and 0.3) -- cycle;\n"
_c += "\\fill[blue!55!cyan] (3.9,0.0) ellipse (0.55 and 0.08);\n"
_c += "\\draw[fl] (1.6,0.1) -- (3.0,0.1);\n" + noeud(2.3, 0.22, "goutte de sirop", "petit,text=otNavy", "south")
_c += noeud(0.7, -0.38, "blanc", "petit", "north") + noeud(3.9, -0.38, "bleu", f"petit,text={VD}", "north")
FIGURES["x2_corrige"] = fig(_c + notes(-0.3, -0.95, [
    ("le sirop contient de l’eau", LV), ("mais cela ne prouve pas qu’il soit pur", "legO")]))
POINTS["x2"] = {"avant": "blanc", "apres": "bleu"}

# x3 : 15,0 mL pèsent 19,8 g
_c = eprouvette(0.0, 0.0, 15.0, v_max=20, k=0.11, graduations=5, couleur="otGreen!30")
_c += rappel(0.35, 15 * 0.11, 0.75, 15 * 0.11, "$15{,}0$ mL", "petit")
_c += _cours.balance(3.4, 0.0, "$19{,}8$ g", nom=None)
_c += noeud(3.4, -0.08, "balance tarée", "petit,text=otMuted", "north")
FIGURES["x3_corrige"] = fig(_c + notes(-0.6, -0.6, [(r"$\rho = \frac{19{,}8}{15{,}0} = 1{,}32$ g/mL", LV)], pas=0.6))
POINTS["x3"] = {"rho": 19.8 / 15.0}

# x4 : R_f de E131
_c, _lx, _Yx = plaque(_depx, _DX, _nomsx, k=0.42, pas=0.9, droite=False)
_xE = 0.5 + 0.9 * 2
_c += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(_xE + 0.2)},{f(_Yx(4.5))}) -- ({f(_lx + 0.3)},{f(_Yx(4.5))});\n"
_c += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(_lx)},{f(_Yx(0))}) -- ({f(_lx + 0.3)},{f(_Yx(0))});\n"
_c += f"\\draw[flV] ({f(_lx + 0.25)},{f(_Yx(0))}) -- ({f(_lx + 0.25)},{f(_Yx(4.5))});\n"
_c += noeud(_lx + 0.35, _Yx(2.25), "$d = 4{,}5$ cm", f"petit,text={VD}", "west")
_c += f"\\draw[flN] (-0.25,{f(_Yx(0))}) -- (-0.25,{f(_Yx(_DX))});\n" + noeud(-0.32, _Yx(_DX / 2), "$D = 7{,}5$ cm", "petit,text=otNavy", "east")
FIGURES["x4_corrige"] = fig(_c + notes(-1.6, -0.6, [(r"$R_f = \frac{d}{D} = \frac{4{,}5}{7{,}5} = 0{,}60$", LV)], pas=0.6))
POINTS["x4"] = {"Rf": 4.5 / _DX}

# x5 : observations → conclusions
_lig = [["observation", "conclusion"],
        ["sulfate de cuivre\\\\anhydre bleui", "le sirop contient\\\\de l’eau"],
        ["deux taches\\\\pour S", "au moins deux\\\\espèces colorées"],
        ["hauteurs de\\\\E102 et E131", "colorants :\\\\E102 et E131"],
        ["ébullition\\\\sans palier", "mélange"]]
_t, _w, _b = tableau(_lig, [3.0, 3.0], h=0.88, verts={(i, 1) for i in range(1, 5)}, st_corps="petit")
FIGURES["x5_corrige"] = fig(_t)
POINTS["x5"] = {"lignes": 4}

# x6 : 700 mL → 924 g de sirop → 573 g de sucre
_m6 = 1.32 * 700
_s6 = _m6 * 62 / 100
_c = boite(2.0, 0, "$V = 70$ cL $= 700$ mL", w=4.0)
_c += fleche_bas(2.0, -0.32, -0.88, r"$\times\,\rho = 1{,}32$ g/mL")
_c += boite(2.0, -1.2, f"sirop : $m = {round(_m6)}$ g", w=4.0)
_c += fleche_bas(2.0, -1.52, -2.08, r"$\times\,\frac{62}{100}$")
_c += bvert(2.0, -2.4, f"sucre : ${round(_s6)}$ g", 4.0)
FIGURES["x6_corrige"] = fig(_c + notes(-0.1, -2.85, [("le pourcentage en masse s’applique à la masse", "legG")]))
POINTS["x6"] = {"m_sirop": _m6, "m_sucre": _s6}

# x7 : la boisson, 32,7 g de sucre dans 332,8 g
_ms = 1.32 * 40
_su = _ms * 0.62
_tot7 = _ms + 280
_W7 = 5.8
_c, _m = barre(0.0, 0.0, _W7, [(100 * _su / _tot7, "otGreen!45"), (100 * (_ms - _su) / _tot7, "otOrange!30"), (100 * 280 / _tot7, "otNavy!14")])
_c += rappel(_m[0], 0.45, _m[0] + 0.3, 0.8, "sucre : $32{,}7$ g", f"petit,text={VD}")
_c += rappel(_m[1], 0.0, _m[1] + 0.3, -0.3, "reste du sirop : $20{,}1$ g", "petit,text=otMuted")
_c += noeud(_m[2] + 0.3, 0.225, "eau ajoutée : $280$ g", "petit,text=otNavy")
FIGURES["x7_corrige"] = fig(_c + notes(-0.1, -0.65, [
    (r"boisson : $52{,}8 + 280 = 332{,}8$ g", "legN"),
    (r"$w = \frac{32{,}7}{332{,}8} \times 100 \approx 9{,}8\ \%$", LV)], pas=0.6))
POINTS["x7"] = {"m_sirop": _ms, "sucre": _su, "total": _tot7, "w": 100 * _su / _tot7}

# x8 : verdicts
X8 = [("\\texttt{total} vaut\\\\$332{,}8$", "masse de la\\\\boisson (g)", True),
      ("affiche\\\\\\texttt{sucre 9.8}", r"$\frac{32{,}7}{332{,}8} \times 100$", True),
      ("affiche\\\\\\texttt{eau 100.0}", "$84{,}1$, pas $100$", False),
      ("la boisson est\\\\un corps pur", "plusieurs\\\\espèces", False),
      ("moins sucrée\\\\que le sirop", "$9{,}8\\ \\%$ contre\\\\$62\\ \\%$", True)]
_lig = [["affirmation", "justification", "verdict"]] + [[a, j, "vraie" if v else "fausse"] for a, j, v in X8]
_t, _w, _b = tableau(_lig, [2.4, 2.3, 1.45], h=0.88, verts={(i + 1, 2) for i, (_, _, v) in enumerate(X8) if v},
                     oranges={(i + 1, 2) for i, (_, _, v) in enumerate(X8) if not v}, st_corps="petit")
FIGURES["x8_corrige"] = fig(_t)
POINTS["x8"] = [v for _, _, v in X8]

for _nom in ("ex_enonce", "b5_enonce"):
    assert "otGreen" not in FIGURES[_nom] and "legV" not in FIGURES[_nom], _nom
