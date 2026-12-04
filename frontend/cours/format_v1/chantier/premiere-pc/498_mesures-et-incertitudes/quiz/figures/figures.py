# -*- coding: utf-8 -*-
r"""Figures du quiz « Mesures et incertitudes » (physique-chimie Première, notion 498).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Toutes les positions sont calculées à partir des valeurs (axes gradués, histogrammes, nuages de points,
intervalles « valeur ± 2u » qui contiennent ou non la référence, z = |x − réf|/u) ; les valeurs utiles sont
exportées dans POINTS et contrôlées par verif_quiz.py. Énoncés sans vert « réponse » ; corrigés complétés en vert
foncé ; aucun texte sur un trait.
"""
from math import sqrt
from statistics import mean, stdev

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathreplacing}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
OR = "otOrange!85!black"
FLECHE = "-{Stealth[length=1.6mm]}"
DFLECHE = "{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def fr(v, d):
    """Nombre à d décimales, virgule française."""
    return f"{v:.{d}f}".replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(x, y, t, w, h=0.55, verte=False):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", CV
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, ecart=0.32):
    s, y = "", 0.0
    for i, (t, v, h) in enumerate(items):
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    return s


def tableau(x0, y0, larg, h, lignes, styles=None):
    styles = styles or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            t = "\\strut " + t.replace("\\\\", "\\\\\\strut ")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, t, st)
    return s


def axe(vmin, vmax, k, graduations, d, y=0.0, mineures=None, nom=None):
    """Axe horizontal : x = (v − vmin) × k ; graduations étiquetées avec d décimales."""
    X = lambda v: (v - vmin) * k
    s = f"\\draw[otInk!80,line width=0.7pt] ({f(X(vmin))},{f(y)}) -- ({f(X(vmax))},{f(y)});\n"
    for v in mineures or []:
        s += f"\\draw[otInk!60,line width=0.4pt] ({f(X(v))},{f(y)}) -- ({f(X(v))},{f(y - 0.07)});\n"
    for v in graduations:
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(X(v))},{f(y)}) -- ({f(X(v))},{f(y - 0.12)});\n"
        s += noeud(X(v), y - 0.14, f"${fr(v, d)}$", "leg", "north")
    if nom:
        s += noeud((X(vmin) + X(vmax)) / 2, y - 0.62, nom, "legG", "north")
    return s, X


def point(x, y, coul="otNavy", r=0.07):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def nuage(valeurs, X, y0, coul="otNavy", pas=0.16):
    """Points empilés : une valeur répétée monte d'un cran."""
    s, vus = "", {}
    for v in valeurs:
        k = vus.get(round(v, 4), 0)
        vus[round(v, 4)] = k + 1
        s += point(X(v), y0 + k * pas, coul)
    return s


def intervalle(x1, x2, y, coul, lw=1.6):
    return (f"\\draw[{coul},line width={lw}pt] ({f(x1)},{f(y)}) -- ({f(x2)},{f(y)});\n"
            f"\\draw[{coul},line width=1pt] ({f(x1)},{f(y - 0.12)}) -- ({f(x1)},{f(y + 0.12)});\n"
            f"\\draw[{coul},line width=1pt] ({f(x2)},{f(y - 0.12)}) -- ({f(x2)},{f(y + 0.12)});\n")


def vline(x, y1, y2, coul="otInk!70", tirets=True, lw=0.8):
    st = ",dash pattern=on 3pt off 2pt" if tirets else ""
    return f"\\draw[{coul},line width={lw}pt{st}] ({f(x)},{f(y1)}) -- ({f(x)},{f(y2)});\n"


# ================================================================ quiz 1 : erreurs et séries
def a1_corrige():
    k = 0.12                         # cm par millimètre
    X = lambda mm: (mm - 3) * k
    s = (f"\\filldraw[fill=yellow!18,draw=otInk!70,line width=0.6pt] (0,0) -- ({f(X(66))},0) -- ({f(X(66))},-0.9) -- "
         "(0,-0.9) -- (-0.07,-0.72) -- (0.06,-0.54) -- (-0.07,-0.36) -- (0.06,-0.18) -- cycle;\n")
    for mm in range(3, 67):
        long_ = 0.36 if mm % 10 == 0 else (0.26 if mm % 5 == 0 else 0.16)
        s += f"\\draw[otInk!80,line width=0.4pt] ({f(X(mm))},0) -- ({f(X(mm))},{f(-long_)});\n"
        if mm % 10 == 0:
            s += noeud(X(mm), -0.42, f"${mm // 10}$", "leg", "north")
    s += noeud(X(66) - 0.06, -0.88, "cm", "legG", "south east")
    s += f"\\filldraw[fill=otNavy!18,draw=otNavy,line width=0.6pt] (0,0.04) rectangle ({f(X(48))},0.5);\n"
    s += noeud(X(48) / 2, 0.27, "objet", "cel")
    s += noeud(-0.1, 0.62, "bout cassé :\\\\graduation $3$ mm", "leg", "south west")
    s += noeud(X(48), 0.62, "lecture : $48$ mm", LV, "south")
    s += noeud(X(31), -1.12, "longueur réelle : $48 - 3 = 45$ mm\\\\chaque lecture est trop grande de $3$ mm", LV, "north")
    POINTS["a1"] = (48, 3, 45)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    s = "\\filldraw[fill=otSky!5,draw=otMuted,line width=0.5pt,rounded corners=2pt] (0,0) rectangle (6.4,4.0);\n"
    vrai = (1.6, 0.9)
    pts = [(1.45, 2.95), (1.72, 3.08), (1.6, 2.78), (1.82, 2.9), (1.52, 3.15)]
    s += (f"\\draw[red!70!black,line width=1.2pt] ({f(vrai[0] - 0.13)},{f(vrai[1] - 0.13)}) -- ({f(vrai[0] + 0.13)},{f(vrai[1] + 0.13)}) "
          f"({f(vrai[0] - 0.13)},{f(vrai[1] + 0.13)}) -- ({f(vrai[0] + 0.13)},{f(vrai[1] - 0.13)});\n")
    s += noeud(vrai[0], vrai[1] - 0.22, "position exacte", "leg", "north")
    for x, y in pts:
        s += point(x, y, "otNavy", 0.08)
    s += f"\\draw[{VD},line width=0.9pt,{FLECHE}] ({f(vrai[0])},{f(vrai[1] + 0.2)}) -- ({f(vrai[0])},{f(2.62)});\n"
    s += noeud(vrai[0] + 0.15, 1.75, "décalage d'environ $40$ m :\\\\pas juste", LV, "west")
    s += noeud(2.05, 2.97, "positions groupées :\\\\fidèle", LV, "west")
    # nord et échelle (1 cm = 20 m)
    s += f"\\draw[otInk,line width=0.8pt,{FLECHE}] (5.85,2.9) -- (5.85,3.65);\n" + noeud(5.85, 2.86, "N", "leg", "north")
    s += f"\\draw[otInk,line width=1.2pt] (4.6,0.35) -- (5.6,0.35);\n"
    s += f"\\draw[otInk,line width=0.8pt] (4.6,0.27) -- (4.6,0.43) (5.6,0.27) -- (5.6,0.43);\n"
    s += noeud(5.1, 0.45, "$20$ m", "leg", "south")
    POINTS["a2"] = (pts, vrai, 20.0)  # 1 cm pour 20 m
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

TENSIONS = [1.52, 1.55, 1.53, 1.56, 1.54]


def a3_corrige():
    m = mean(TENSIONS)
    lignes = [["$U_i$ (V)", "$U_i - \\bar{U}$ (V)", "$(U_i - \\bar{U})^{2}$ (V$^{2}$)"]]
    for u in TENSIONS:
        e = round(u - m, 2)
        if abs(e) < 1e-9:
            lignes.append([f"${fr(u, 2)}$", "$0$", "$0$"])
        else:
            lignes.append([f"${fr(u, 2)}$", f"${'+' if e > 0 else ''}{fr(e, 2)}$", f"${fr(e * e, 4)}$"])
    som = sum((u - m) ** 2 for u in TENSIONS)
    lignes.append(["", "somme", f"${fr(som, 4)}$"])
    s = tableau(0, 0, [1.9, 2.4, 2.9], 0.52, lignes, {(6, 1): CV, (6, 2): CV})
    s += noeud(3.6, -3.85, f"$\\bar{{U}} = {fr(m, 2)}$ V ; $\\sigma = \\sqrt{{\\dfrac{{{fr(som, 4)}}}{{4}}}} = {fr(stdev(TENSIONS), 3)}$ V", LV, "north")
    POINTS["a3"] = (m, som, stdev(TENSIONS))
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

CLASSES = [46.8, 46.9, 47.0, 47.1, 47.2, 47.3, 47.4]
EFFECTIFS = [2, 5, 11, 13, 7, 2]


def histogramme(cor=False):
    kx, ky = 0.9, 0.2
    s = ""
    for e in (range(1, 15) if not cor else []):
        s += f"\\draw[otMuted!35,line width=0.3pt] (0,{f(e * ky)}) -- ({f(6 * kx)},{f(e * ky)});\n"
    for i, e in enumerate(EFFECTIFS):
        if cor and i in (0, 1):
            coul = "otOrange!40"
        elif cor and i in (4, 5):
            coul = "violet!25"
        else:
            coul = "otNavy!25"
        s += f"\\filldraw[fill={coul},draw=otNavy,line width=0.6pt] ({f(i * kx)},0) rectangle ({f((i + 1) * kx)},{f(e * ky)});\n"
        if cor:
            s += noeud((i + 0.5) * kx, e * ky + 0.04, f"${e}$", LV, "south")
    s += f"\\draw[otInk!80,line width=0.7pt,{FLECHE}] (0,0) -- (0,{f(15 * ky)});\n"
    s += f"\\draw[otInk!80,line width=0.7pt] (0,0) -- ({f(6 * kx)},0);\n"
    for e in range(0, 15, 2):
        s += f"\\draw[otInk!80,line width=0.5pt] (-0.08,{f(e * ky)}) -- (0,{f(e * ky)});\n" + noeud(-0.1, e * ky, f"${e}$", "leg", "east")
    for i, c in enumerate(CLASSES):
        s += f"\\draw[otInk!80,line width=0.5pt] ({f(i * kx)},0) -- ({f(i * kx)},-0.08);\n" + noeud(i * kx, -0.1, f"${fr(c, 1)}$", "leg", "north")
    s += noeud(0.1, 15 * ky, "effectif", "legG", "west")
    s += noeud(3 * kx, -0.55, "résistance $R$ ($\\Omega$)", "legG", "north")
    if cor:
        s += (f"\\draw[decorate,decoration={{brace,amplitude=4pt,mirror}},{VD},line width=0.7pt] "
              f"(0.05,-1.05) -- ({f(2 * kx - 0.05)},-1.05);\n")
        s += noeud(kx, -1.22, "$2 + 5 = 7$", LV, "north")
        s += (f"\\draw[decorate,decoration={{brace,amplitude=4pt,mirror}},{VD},line width=0.7pt] "
              f"({f(4 * kx + 0.05)},-1.05) -- ({f(6 * kx - 0.05)},-1.05);\n")
        s += noeud(5 * kx, -1.22, "$7 + 2 = 9$", LV, "north")
        s += noeud(3 * kx, -1.85, "total : $2 + 5 + 11 + 13 + 7 + 2 = 40$", LV, "north")
    return fig(s)


FIGURES["a4_enonce"] = histogramme()
FIGURES["a4_corrige"] = histogramme(True)
POINTS["a4"] = (CLASSES, EFFECTIFS)

METHODE1 = [1.40, 1.41, 1.41, 1.41, 1.42, 1.42, 1.42, 1.42, 1.42, 1.43, 1.43, 1.44]
METHODE2 = [1.39, 1.43, 1.45, 1.47, 1.48, 1.49, 1.52, 1.53, 1.55, 1.56, 1.58, 1.61]


def deux_methodes(cor=False):
    s, X = axe(1.30, 1.70, 14, [1.30, 1.40, 1.50, 1.60, 1.70], 2,
               mineures=[round(1.30 + 0.02 * i, 2) for i in range(21)], nom="vitesse $v$ (m$\\cdot$s$^{-1}$)")
    s += vline(X(1.50), -0.02, 2.45, "red!65!black")
    s += noeud(X(1.50), 2.5, "référence", "leg,text=red!65!black", "south")
    s += nuage(METHODE1, X, 1.3)
    s += nuage(METHODE2, X, 0.45)
    s += noeud(-0.2, 1.3, "méthode 1", "leg", "east")
    s += noeud(-0.2, 0.45, "méthode 2", "leg", "east")
    if cor:
        m1 = mean(METHODE1)
        s += f"\\draw[{VD},line width=0.9pt,{DFLECHE}] ({f(X(m1))},2.32) -- ({f(X(1.50) - 0.04)},2.32);\n"
        s += noeud(X(1.50) + 0.1, 2.25, "décalage", LV, "west")
        s += noeud(2.8, -1.25, "méthode 1 : fidèle, pas juste\\\\"
                   "méthode 2 : peu fidèle, juste en moyenne", LV, "north")
    return fig(s)


FIGURES["a5_enonce"] = deux_methodes()
FIGURES["a5_corrige"] = deux_methodes(True)
POINTS["a5"] = (METHODE1, METHODE2)


# ================================================================ quiz 2 : incertitude-type et écriture
def b1_corrige():
    k = 0.2
    X = lambda g: (g - 990) * k
    s = f"\\draw[otInk!80,line width=0.8pt] (0,0) -- ({f(X(1020))},0);\n"
    for g in range(990, 1021, 5):
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(X(g))},0) -- ({f(X(g))},0.3);\n"
        if g % 10 == 0:
            s += noeud(X(g), -0.04, f"${g // 1000}\\,{g % 1000:03d}$" if g >= 1000 else f"${g}$", "leg", "north")
    aig = 1003.5
    s += f"\\draw[red!70!black,line width=1.2pt] ({f(X(aig))},-0.02) -- ({f(X(aig))},0.62);\n"
    s += noeud(X(aig), 0.66, "lecture : $1\\,005$ g", LV, "south")
    s += f"\\draw[{VD},line width=0.8pt,{DFLECHE}] ({f(X(990))},0.45) -- ({f(X(995))},0.45);\n"
    s += noeud(X(992.5), 0.5, "$5$ g", LV, "south")
    s += noeud(X(1020) + 0.15, 0.15, "g", "legG", "south west")
    s += boite(X(1005), -1.25, "$u = \\dfrac{5}{\\sqrt{12}} = 1{,}4$ g", 3.6, 0.95, True)
    POINTS["b1"] = (aig, 5 / sqrt(12))
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    k = 7.0
    a = 0.3 * k
    s = f"\\draw[otNavy,line width=1.1pt] (0,0) -- ({f(a)},0) -- (0,{f(a)}) -- cycle;\n"
    s += f"\\draw[{VD},line width=1.6pt] ({f(a)},0) -- (0,{f(a)});\n"
    s += f"\\draw[otInk!70,line width=0.5pt] (0.22,0) -- (0.22,0.22) -- (0,0.22);\n"
    s += noeud(a / 2, -0.08, "$u(\\theta_1) = 0{,}3$ °C", "leg", "north")
    s += noeud(-0.1, a / 2, "$u(\\theta_2)$\\\\$= 0{,}3$ °C", "leg", "east")
    s += noeud(a / 2 + 0.2, a / 2 + 0.2, "$\\sqrt{0{,}3^{2} + 0{,}3^{2}}$\\\\$= 0{,}42$ °C", LV, "south west")
    y1, y2 = -1.05, -1.6
    h = sqrt(2) * a
    s += f"\\draw[{VD},line width=2pt] (0,{f(y1)}) -- ({f(h)},{f(y1)});\n" + noeud(h + 0.12, y1, "$0{,}42$ °C $\\approx 0{,}4$ °C", LV, "west")
    s += f"\\draw[otMuted,line width=2pt] (0,{f(y2)}) -- ({f(2 * a)},{f(y2)});\n" + noeud(2 * a + 0.12, y2, "$0{,}6$ °C : faux", "legG", "west")
    POINTS["b2"] = (sqrt(0.3 ** 2 + 0.3 ** 2), h / k)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()

VIDANGE = [round(38.2 + 0.1 * i, 1) for i in range(9)]


def b3_corrige():
    s, X = axe(38.0, 39.2, 5.0, [38.0, 38.4, 38.8, 39.2], 1, y=1.0,
               mineures=[round(38.0 + 0.1 * i, 1) for i in range(13)])
    s += nuage(VIDANGE, X, 1.35)
    m, sg = mean(VIDANGE), stdev(VIDANGE)
    u = sg / 3
    s += noeud(X(39.2) + 0.1, 1.05, "$t$ (s)", "legG", "south west")
    s += intervalle(X(m - sg), X(m + sg), 0.0, "otMuted")
    s += noeud(X(m + sg) + 0.15, 0.0, "$\\pm\\,\\sigma$ : une mesure isolée", "legG", "west")
    s += intervalle(X(m - u), X(m + u), -0.55, VD)
    s += noeud(X(m + sg) + 0.15, -0.55, "$\\pm\\,u$ : la moyenne", LV, "west")
    s += boite(3.0, -1.5, "$u = \\dfrac{\\sigma}{\\sqrt{9}} = \\dfrac{0{,}27}{3} = 0{,}09$ s", 4.4, 0.95, True)
    POINTS["b3"] = (m, sg, u)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

FIGURES["b4_corrige"] = fig(pile([
    ("$\\bar{\\rho} = 0{,}9137$ g/mL ; $\\sigma = 0{,}0119$ g/mL", False, 0.55),
    ("$u = \\dfrac{0{,}0119}{\\sqrt{8}} = 0{,}00421$ g/mL", False, 0.95),
    ("un chiffre significatif : $u = 0{,}004$ g/mL", False, 0.55),
    ("valeur arrondie au millième : $0{,}9137 \\to 0{,}914$", False, 0.55),
    ("$\\rho = 0{,}914 \\pm 0{,}004$ g/mL", True, 0.55)], 7.8))
POINTS["b4"] = 0.0119 / sqrt(8)

B5 = [("$v = 12{,}4 \\pm 0{,}3$ m$\\cdot$s$^{-1}$", "aucun", "correcte"),
      ("$m = 250{,}0 \\pm 0{,}2$ g", "aucun", "correcte"),
      ("$v = 12{,}43 \\pm 0{,}3$ m$\\cdot$s$^{-1}$", "chiffre en trop", "incorrecte"),
      ("$d = (1{,}52 \\pm 0{,}04) \\times 10^{3}$ m", "aucun", "correcte"),
      ("$U = 4{,}51 \\pm 0{,}12$ V", "$u$ à 2 chiffres", "incorrecte")]
FIGURES["b5_corrige"] = fig(tableau(0, 0, [3.6, 2.7, 1.9], 0.62,
                                    [["écriture", "défaut", "verdict"]] + [list(r) for r in B5],
                                    {(i, j): CV for i in range(1, 6) for j in (1, 2)}))
POINTS["b5"] = B5


# ================================================================ quiz 3 : comparer et programmer
def c1_corrige():
    s, X = axe(0.990, 1.030, 150, [0.990, 1.000, 1.010, 1.020, 1.030], 3, nom="$\\rho$ (g/mL)")
    x, u, ref = 1.012, 0.006, 0.998
    s += intervalle(X(x - 2 * u), X(x + 2 * u), 0.6, VD)
    s += point(X(x), 0.6, VD, 0.08)
    s += noeud(X(x), 0.78, "mesure $\\pm\\,2u$ :\\\\de $1{,}000$ à $1{,}024$", LV, "south")
    s += f"\\fill[red!70!black] ({f(X(ref))},0.6) circle (0.08);\n"
    s += noeud(X(ref) - 0.15, 0.6, "référence\\\\$0{,}998$", "leg,text=red!65!black", "east")
    s += noeud(X(1.010), -1.15, "$z = \\dfrac{0{,}014}{0{,}006} = 2{,}3 > 2$ : la référence est\\\\hors de l'intervalle : non compatible", LV, "north")
    POINTS["c1"] = (x - 2 * u, x + 2 * u, abs(x - ref) / u)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    s, X = axe(3.85, 4.25, 13, [3.9, 4.0, 4.1, 4.2], 1, mineures=[round(3.85 + 0.05 * i, 2) for i in range(9)],
               nom="$c$ (kJ$\\cdot$kg$^{-1}\\cdot$°C$^{-1}$)")
    ref = 4.18
    s += vline(X(ref), -0.02, 1.75, "red!65!black")
    s += noeud(X(ref), 1.8, "référence $4{,}18$", "leg,text=red!65!black", "south")
    res = {}
    for nom, x, u, y in (("A", 4.05, 0.08, 1.2), ("B", 4.12, 0.02, 0.55)):
        s += intervalle(X(x - 2 * u), X(x + 2 * u), y, VD)
        s += point(X(x), y, VD, 0.08)
        s += noeud(-0.2, y, f"groupe {nom}", "leg", "east")
        res[nom] = (x - 2 * u, x + 2 * u, abs(x - ref) / u)
    s += noeud(X(4.05), -1.2, "A : $z = 1{,}6 \\leq 2$ : compatible\\\\"
               "B : $z = 3{,}0 > 2$ : non compatible", LV, "north")
    POINTS["c2"] = res
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

FOCALES = [25.3, 25.1, 25.6, 25.2, 25.4, 25.5, 25.2, 25.3]
_m = mean(FOCALES)
_som = sum((v - _m) ** 2 for v in FOCALES)
FIGURES["c3_corrige"] = fig(pile([
    (f"\\texttt{{m}} $= \\dfrac{{202{{,}}6}}{{8}} = {fr(_m, 3)}$ cm", False, 0.95),
    (f"\\texttt{{s}} $= {fr(_som, 3)}$ ; \\texttt{{sigma}} $= \\sqrt{{\\dfrac{{{fr(_som, 3)}}}{{7}}}} = {fr(stdev(FOCALES), 3)}$ cm", False, 1.1),
    (f"\\texttt{{sigma / sqrt(n)}} $= {fr(stdev(FOCALES) / sqrt(8), 3)}$ ; affiché : $0{{,}}06$", True, 0.55)], 7.0))
POINTS["c3"] = (_m, _som, stdev(FOCALES), stdev(FOCALES) / sqrt(8))

FIGURES["c4_corrige"] = fig(tableau(0, 0, [3.5, 3.1, 1.6], 0.62, [
    ["expression", "grandeur", "formule"],
    ["\\texttt{sum(L) / len(L)}", "moyenne", "$\\bar{x}$"],
    ["\\texttt{sqrt(s / (n - 1))}", "écart-type", "$\\sigma$"],
    ["\\texttt{sigma / sqrt(n)}", "incertitude-type", "$\\sigma / \\sqrt{n}$"],
    ["\\texttt{abs(m - ref) / u}", "écart normalisé", "$z$"]], {(i, j): CV for i in range(1, 5) for j in (1, 2)}))

CUIVRE = [(8.90, 0.04), (9.12, 0.05), (8.95, 0.01), (8.70, 0.20)]


def c5_corrige():
    k = 0.6
    s = ""
    zs = []
    for i, (m, u) in enumerate(CUIVRE):
        z = abs(m - 8.96) / u
        zs.append(round(z, 1))
        x = 0.7 + 1.25 * i
        coul = "otGreen!45" if z <= 2 else "otOrange!55"
        s += f"\\filldraw[fill={coul},draw=otInk!70,line width=0.5pt] ({f(x - 0.35)},0) rectangle ({f(x + 0.35)},{f(z * k)});\n"
        s += noeud(x, -0.12, f"${i + 1}$", "leg", "north")
        s += noeud(x, -0.62, f"${fr(z, 1)}$", "leg", "north")
        s += noeud(x, -1.05, "oui" if z <= 2 else "non", LV, "north")
    s += noeud(-0.15, -0.12, "groupe", "legG", "north east")
    s += noeud(-0.15, -0.62, "$z$", "legG", "north east")
    s += noeud(-0.15, -1.05, "compatible ?", "legG", "north east")
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) -- (5.2,0);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{FLECHE}] (0,0) -- (0,{f(3.7 * k)});\n"
    for z in (1, 2, 3):
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.08,{f(z * k)}) -- (0,{f(z * k)});\n" + noeud(-0.1, z * k, f"${z}$", "leg", "east")
    s += f"\\draw[red!65!black,line width=0.8pt,dash pattern=on 4pt off 2pt] (0,{f(2 * k)}) -- (5.2,{f(2 * k)});\n"
    s += noeud(5.25, 2 * k, "$z = 2$", "leg,text=red!65!black", "west")
    POINTS["c5"] = zs
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : la statuette
def statuette(xc, yb, coul="otInk!55"):
    """Petite statuette : socle, corps, tête (silhouette simple)."""
    return (f"\\filldraw[fill={coul},draw=otInk!80,line width=0.5pt] ({f(xc - 0.32)},{f(yb)}) rectangle ({f(xc + 0.32)},{f(yb + 0.18)});\n"
            f"\\filldraw[fill={coul},draw=otInk!80,line width=0.5pt] ({f(xc - 0.2)},{f(yb + 0.18)}) -- ({f(xc + 0.2)},{f(yb + 0.18)}) -- "
            f"({f(xc + 0.12)},{f(yb + 0.95)}) -- ({f(xc - 0.12)},{f(yb + 0.95)}) -- cycle;\n"
            f"\\filldraw[fill={coul},draw=otInk!80,line width=0.5pt] ({f(xc)},{f(yb + 1.13)}) circle (0.18);\n")


def eprouvette(x0, niveau, avec=False, bulle=False, etiquette=None, cor=False):
    """Éprouvette graduée de 0,5 mL en 0,5 mL entre 44 et 66 mL ; y = (V − 44) × 0,2 ; fond à y = −1,7."""
    Y = lambda v: (v - 44) * 0.2
    w, fond, haut = 1.1, -1.7, Y(67)
    s = f"\\fill[blue!12] ({f(x0)},{f(fond)}) rectangle ({f(x0 + w)},{f(Y(niveau))});\n"
    s += f"\\draw[blue!55!black,line width=0.9pt] ({f(x0)},{f(Y(niveau))}) -- ({f(x0 + w)},{f(Y(niveau))});\n"
    if avec:
        s += statuette(x0 + w / 2, fond + (0.24 if bulle else 0.0))
    if bulle:
        s += f"\\filldraw[fill=white,draw=blue!55!black,line width=0.7pt] ({f(x0 + w / 2 - 0.12)},{f(fond + 0.12)}) circle (0.11);\n"
    yc1, yc2 = -0.42, -0.6
    for xm in (x0, x0 + w):
        s += f"\\draw[otInk!80,line width=0.8pt] ({f(xm)},{f(haut)}) -- ({f(xm)},{f(yc1)});\n"
        s += f"\\draw[otInk!80,line width=0.8pt] ({f(xm)},{f(yc2)}) -- ({f(xm)},{f(fond)});\n"
        s += f"\\fill[white] ({f(xm - 0.14)},{f(yc2 + 0.02)}) rectangle ({f(xm + 0.14)},{f(yc1 - 0.02)});\n"
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(xm - 0.13)},{f(yc1 - 0.06)}) -- ({f(xm + 0.13)},{f(yc1 + 0.02)});\n"
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(xm - 0.13)},{f(yc2 - 0.02)}) -- ({f(xm + 0.13)},{f(yc2 + 0.06)});\n"
    s += f"\\draw[otInk!80,line width=0.8pt] ({f(x0)},{f(fond)}) -- ({f(x0 + w)},{f(fond)});\n"
    s += f"\\draw[otInk!80,line width=0.8pt] ({f(x0 - 0.3)},{f(fond - 0.12)}) rectangle ({f(x0 + w + 0.3)},{f(fond)});\n"
    v = 44.0
    while v <= 66.0 + 1e-9:
        L = 0.3 if abs(v % 5) < 1e-9 else (0.2 if abs(v % 1) < 1e-9 else 0.12)
        s += f"\\draw[otInk!80,line width=0.35pt] ({f(x0)},{f(Y(v))}) -- ({f(x0 + L)},{f(Y(v))});\n"
        if abs(v % 5) < 1e-9:
            s += noeud(x0 - 0.06, Y(v), f"${int(v)}$", "leg", "east")
        v += 0.5
    if etiquette:
        s += noeud(x0 + w / 2, fond - 0.2, etiquette, LV if cor else "leg", "north")
    return s, Y


def ex_enonce():
    s1, Y = eprouvette(0.6, 50.0, etiquette="avant :\\\\$V_1 = 50{,}0$ mL")
    s2, _ = eprouvette(3.9, 62.0, avec=True, etiquette="statuette immergée :\\\\$V_2 = 62{,}0$ mL")
    s = s1 + s2
    s += noeud(1.15, Y(67) + 0.05, "mL", "legG", "south")
    s += noeud(4.45, Y(67) + 0.05, "mL", "legG", "south")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1_corrige():
    s, Y = eprouvette(0.6, 62.4, avec=True, bulle=True)
    s += f"\\draw[{VD},line width=0.8pt,{FLECHE}] (2.9,-1.2) -- ({f(1.1)},{f(-1.52)});\n"
    s += noeud(2.95, -1.2, "bulle d'air : elle déplace\\\\aussi de l'eau", LV, "west")
    s += f"\\draw[{VD},line width=0.8pt,{FLECHE}] (2.9,{f(Y(62.4) + 0.5)}) -- ({f(1.75)},{f(Y(62.4) + 0.05)});\n"
    s += noeud(2.95, Y(62.4) + 0.5, "niveau plus haut :\\\\$V$ lu trop grand", LV, "west")
    s += noeud(2.6, -2.15, "$\\rho = \\dfrac{m}{V}$ trop petite, à chaque mesure :\\\\erreur systématique", LV, "north")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()

MASSES = [125.3, 125.6, 125.4, 125.8, 125.5, 125.4]


def x2_corrige():
    s, X = axe(125.2, 125.9, 8, [125.2, 125.4, 125.6, 125.8], 1, mineures=[round(125.2 + 0.1 * i, 1) for i in range(8)],
               nom="masse $m$ (g)")
    s += nuage(MASSES, X, 0.25)
    m = mean(MASSES)
    s += f"\\draw[{VD},line width=0.9pt,{FLECHE}] ({f(X(m))},1.15) -- ({f(X(m))},0.42);\n"
    s += noeud(X(m), 1.2, "$\\bar{m} = \\dfrac{753{,}0}{6} = 125{,}5$ g", LV, "south")
    POINTS["x2"] = m
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()

FIGURES["x3_corrige"] = fig(pile([
    ("$\\sigma = 0{,}18$ g : dispersion d'une pesée isolée", False, 0.55),
    ("$n = 6$ pesées : $u(m) = \\dfrac{\\sigma}{\\sqrt{6}} = \\dfrac{0{,}18}{2{,}45}$", False, 0.95),
    ("$u(m) = 0{,}073$ g, soit $0{,}07$ g", True, 0.55)], 7.4))
POINTS["x3"] = 0.18 / sqrt(6)

_u1 = 0.5 / sqrt(12)
FIGURES["x4_corrige"] = fig(pile([
    ("chaque lecture : $u = \\dfrac{0{,}5}{\\sqrt{12}} = 0{,}144$ mL", False, 0.95),
    ("deux lectures : $u(V) = \\sqrt{0{,}144^{2} + 0{,}144^{2}}$", False, 0.6),
    ("$u(V) = 0{,}204$ mL, soit $0{,}2$ mL", True, 0.55)], 6.6))
POINTS["x4"] = (_u1, sqrt(2) * _u1)


def x5_corrige():
    k = 3.0
    rm, rv = 0.07 / 125.5 * 100, 0.2 / 12.0 * 100
    s = ""
    for nom, r, y in (("masse", rm, 0.0), ("volume", rv, -0.7)):
        s += noeud(-0.15, y, nom, "leg", "east")
        s += f"\\filldraw[fill=otNavy!25,draw=otNavy,line width=0.5pt] (0,{f(y - 0.2)}) rectangle ({f(r * k)},{f(y + 0.2)});\n"
        s += noeud(r * k + 0.12, y, f"${fr(r, 3 if r < 0.1 else 1)}\\ \\%$", LV, "west")
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0.35) -- (0,-1.05);\n"
    s += noeud(2.6, -1.25, "$\\dfrac{u(\\rho)}{\\rho} = \\sqrt{0{,}056^{2} + 1{,}7^{2}}\\ \\% = 1{,}7\\ \\%$\\\\"
               "le volume impose presque seul la précision\\\\"
               "$u(\\rho) = 0{,}017 \\times 10{,}46 \\approx 0{,}18$ g/cm³ $\\approx 0{,}2$ g/cm³", LV, "north")
    POINTS["x5"] = (rm, rv)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()

FIGURES["x6_corrige"] = fig(pile([
    ("$u(\\rho) = 0{,}1780 \\to 0{,}2$ g/cm³ (dixièmes)", False, 0.55),
    ("$\\rho = 10{,}458333 \\to 10{,}5$ g/cm³ (dixièmes)", False, 0.55),
    ("$\\rho = 10{,}5 \\pm 0{,}2$ g/cm³", True, 0.55)], 7.6))


def x7_corrige():
    s, X = axe(8.4, 11.0, 2.5, [8.5, 9.0, 9.5, 10.0, 10.5, 11.0], 1, nom="$\\rho$ (g/cm³)")
    rho, u = 125.5 / 12.0, 0.178
    for v, nom in ((8.7, "maillechort\\\\$8{,}7$"), (10.5, "argent\\\\$10{,}5$")):
        s += vline(X(v), -0.02, 1.15, "red!65!black")
        s += noeud(X(v), 1.2, nom, "leg,text=red!65!black", "south")
    s += intervalle(X(rho - 2 * u), X(rho + 2 * u), 0.55, VD)
    s += point(X(rho), 0.55, VD, 0.08)
    s += noeud(X(rho - 2 * u) - 0.15, 0.55, "mesure $\\pm\\,2u$", LV, "east")
    s += noeud(3.2, -1.2, "argent : $z = \\dfrac{0{,}04}{0{,}18} = 0{,}2$ : compatible", LV, "north")
    s += noeud(3.2, -2.15, "maillechort : $z = \\dfrac{1{,}76}{0{,}18} = 9{,}8$ : non compatible", LV, "north")
    POINTS["x7"] = (rho - 2 * u, rho + 2 * u, abs(rho - 10.5) / u, abs(rho - 8.7) / u)
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    s, X = axe(125.0, 127.8, 2.3, [125.0, 125.5, 126.0, 126.5, 127.0, 127.5], 1,
               mineures=[round(125.0 + 0.1 * i, 1) for i in range(29)], nom="masse $m$ (g)")
    s += nuage(MASSES, X, 0.25)
    s += point(X(127.5), 0.25, OR, 0.08)
    s += noeud(X(127.5), 0.42, "$127{,}5$ g", f"leg,text={OR}", "south")
    res = []
    for L, y, nom in ((MASSES, 0.85, "sans"), (MASSES + [127.5], 1.35, "avec")):
        m = mean(L)
        u = stdev(L) / sqrt(len(L))
        res.append((round(m, 2), round(u, 2)))
        s += intervalle(X(m - u), X(m + u), y, VD, 1.4)
        s += point(X(m), y, VD, 0.06)
        s += noeud(X(m + u) + 0.15, y, f"{nom} : $u = {fr(u, 2)}$ g", LV, "west")
    s += noeud(3.2, -1.2, "une seule valeur aberrante multiplie $u$ par $4$ environ", LV, "north")
    POINTS["x8"] = res
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
