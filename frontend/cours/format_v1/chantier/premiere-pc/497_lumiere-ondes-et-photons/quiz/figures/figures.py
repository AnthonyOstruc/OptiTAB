# -*- coding: utf-8 -*-
r"""Figures du quiz « Lumière : ondes et photons » (physique-chimie Première, notion 497).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Échelle des domaines logarithmique et calculée ; spectres dessinés raie par raie à leur longueur d'onde (couleur
calculée à partir de λ) ; diagrammes d'énergie à l'échelle (interruption d'axe signalée) ; énergies et longueurs
d'onde recalculées ici avec h = 6,63e-34, c = 3,00e8, e = 1,60e-19 (POINTS, contrôlés par verif_quiz.py).
Énoncés sans vert « réponse » ; corrigés complétés en vert foncé ; aucun texte sur un trait.
"""
from math import log10

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  niveau/.style={otInk,line width=1.1pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  photon/.style={decorate,decoration={snake,amplitude=0.9mm,segment length=2.4mm,post length=2.2mm},
    line width=0.9pt,-{Stealth[length=2.2mm,width=1.8mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
H, C, E = 6.63e-34, 3.00e8, 1.60e-19


def f(v):
    return f"{v:.3f}"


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


def energie_ev(nm):
    return H * C / (nm * 1e-9) / E


def lam_nm(de):
    return H * C / (de * E) * 1e9


# ---------------------------------------------------------------- couleurs et spectres
def lam_rgb(l):
    """Couleur approchée d'une radiation monochromatique de longueur d'onde l (nm)."""
    if l < 440:
        r, g, b = (440 - l) / 60, 0.0, 1.0
    elif l < 490:
        r, g, b = 0.0, (l - 440) / 50, 1.0
    elif l < 510:
        r, g, b = 0.0, 1.0, (510 - l) / 20
    elif l < 580:
        r, g, b = (l - 510) / 70, 1.0, 0.0
    elif l < 645:
        r, g, b = 1.0, (645 - l) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    k = 1.0
    if l > 700:
        k = 0.35 + 0.65 * (780 - l) / 80
    elif l < 420:
        k = 0.35 + 0.65 * (l - 380) / 40
    return tuple(max(0, min(255, round(255 * k * v))) for v in (r, g, b))


_N = [0]


def coul(l):
    _N[0] += 1
    nom = f"lam{_N[0]}"
    r, g, b = lam_rgb(l)
    return f"\\definecolor{{{nom}}}{{RGB}}{{{r},{g},{b}}}\n", nom


def spectre(x0, y0, l0, l1, larg, sorte, raies=(), h=0.45, grad=True, pas=50, etiq=100):
    """sorte : continu, emission, absorption. Bande de largeur larg (cm) de l0 à l1 (nm)."""
    k = larg / (l1 - l0)
    s = ""
    if sorte == "emission":
        s += f"\\fill[black] ({f(x0)},{f(y0)}) rectangle ({f(x0 + larg)},{f(y0 + h)});\n"
        for l in raies:
            d, n = coul(l)
            x = x0 + (l - l0) * k
            s += d + f"\\fill[{n}] ({f(x - 0.025)},{f(y0)}) rectangle ({f(x + 0.025)},{f(y0 + h)});\n"
    else:
        l = l0
        while l < l1:
            d, n = coul(l + 1)
            s += d + f"\\fill[{n}] ({x0 + (l - l0) * k:.4f},{f(y0)}) rectangle ({x0 + (min(l + 2, l1) - l0) * k + 0.003:.4f},{f(y0 + h)});\n"
            l += 2
        if sorte == "absorption":
            for l in raies:
                x = x0 + (l - l0) * k
                s += f"\\fill[black] ({f(x - 0.022)},{f(y0)}) rectangle ({f(x + 0.022)},{f(y0 + h)});\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({f(x0)},{f(y0)}) rectangle ({f(x0 + larg)},{f(y0 + h)});\n"
    if grad:
        l = l0 + (-l0) % pas
        while l <= l1 + 1e-9:
            x = x0 + (l - l0) * k
            grand = l % etiq == 0
            s += f"\\draw[otInk!70,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - (0.12 if grand else 0.07))});\n"
            if grand:
                s += noeud(x, y0 - 0.12, f"{l}", "leg", "north")
            l += pas
    return s


def x_lam(x0, l0, l1, larg, l):
    return x0 + (l - l0) * larg / (l1 - l0)


# ---------------------------------------------------------------- diagrammes d'énergie
def diagramme(niveaux, y, larg=3.0, x0=0.0, gauche=True):
    """niveaux : [(énergie, étiquette)] ; y : fonction énergie → ordonnée."""
    s = ""
    for en, et in niveaux:
        s += f"\\draw[niveau] ({f(x0)},{f(y(en))}) -- ({f(x0 + larg)},{f(y(en))});\n"
        if et:
            s += noeud(x0 - 0.1, y(en), et, "leg", "east") if gauche else noeud(x0 + larg + 0.1, y(en), et, "leg", "west")
    return s


def fleche(x, y1, y2, coul_="otInk", ep="1.2pt"):
    return f"\\draw[{coul_},line width={ep},-{{Stealth[length=2.4mm,width=1.9mm]}}] ({f(x)},{f(y1)}) -- ({f(x)},{f(y2)});\n"


def photon(x0, y0, x1, coul_):
    return f"\\draw[photon,{coul_}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y0)});\n"


LI = [(-5.39, "$E_1 = -5{,}39$ eV"), (-3.54, "$E_2 = -3{,}54$ eV"), (-2.02, "$E_3 = -2{,}02$ eV"), (-1.51, "$E_4 = -1{,}51$ eV")]


def y_li(en):
    return (en + 5.39) * 1.0


def lithium(haut, bas, texte):
    s = diagramme(LI, y_li, 3.0)
    s += fleche(0.9, y_li(haut), y_li(bas), VD)
    ym = (y_li(haut) + y_li(bas)) / 2 if haut != -1.51 else (y_li(-2.02) + y_li(-3.54)) / 2
    s += photon(1.0, ym, 3.6, VD)
    s += noeud(3.7, ym, texte, LV, "west")
    return s


OX = [(-13.62, "$E_1 = -13{,}62$ eV"), (-11.65, "$E_2 = -11{,}65$ eV"), (-9.43, "$E_3 = -9{,}43$ eV")]
K_OX = 0.45


def y_ox(en):
    """Échelle 0,45 cm/eV de E1 à E3 ; le niveau 0 est placé plus haut, après une interruption de l'axe."""
    if en > -9.0:
        return (-9.43 + 13.62) * K_OX + 0.95
    return (en + 13.62) * K_OX


def oxygene(x0=0.0, zero=True):
    s = diagramme(OX, y_ox, 3.0, x0)
    if zero:
        s += f"\\draw[niveau,dash pattern=on 4pt off 2pt] ({f(x0)},{f(y_ox(0))}) -- ({f(x0 + 3.0)},{f(y_ox(0))});\n"
        s += noeud(x0 - 0.1, y_ox(0), "$0$ (atome ionisé)", "leg", "east")
        xa = x0 + 4.0
        s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] ({f(xa)},{f(-0.15)}) -- ({f(xa)},{f(y_ox(0) + 0.35)});\n"
        s += noeud(xa, y_ox(0) + 0.35, "$E$ (eV)", "leg", "south")
        yc = (y_ox(-9.43) + y_ox(0)) / 2
        s += (f"\\fill[white] ({f(xa - 0.16)},{f(yc - 0.07)}) rectangle ({f(xa + 0.16)},{f(yc + 0.07)});\n"
              f"\\draw[otInk!70,line width=0.6pt] ({f(xa - 0.14)},{f(yc - 0.1)}) -- ({f(xa + 0.14)},{f(yc - 0.02)}) "
              f"({f(xa - 0.14)},{f(yc + 0.02)}) -- ({f(xa + 0.14)},{f(yc + 0.1)});\n")
    return s


AURORE = [427.8, 557.7, 630.0]


def faisceaux_photons(lab1, lab2, res1, res2, coul_, cor=True):
    """Deux sources de même longueur d'onde : même énergie par photon, deux fois plus de photons."""
    s = ""
    for k, (lab, n, res) in enumerate(((lab1, 3, res1), (lab2, 6, res2))):
        y = -1.15 * k
        s += boite(0, y, lab, 2.35, 0.85)
        pas = 3.6 / n
        for i in range(n):
            x = 1.4 + i * pas
            s += photon(x, y, x + 0.52, coul_)
        s += noeud(5.05, y, res, LV if cor else "leg", "west")
    return s


# ================================================================ quiz 1
KL, LMIN, LMAX = 0.55, -12, 2
DOM = [(-12, -11, "$\\gamma$"), (-11, -8, "X"), (-8, log10(4e-7), "UV"), (log10(8e-7), -3, "IR"), (-3, 0, "micro-\\\\ondes"),
       (0, 2, "radio")]


def xl(lg):
    return (lg - LMIN) * KL


def echelle(marque=None):
    s = ""
    for i, (a, b, nom) in enumerate(DOM):
        s += f"\\fill[otNavy!{10 if i % 2 == 0 else 22}] ({f(xl(a))},0) rectangle ({f(xl(b))},0.45);\n"
    a, b = log10(4e-7), log10(8e-7)
    for j in range(12):
        d, n = coul(400 + 400 * (j + 0.5) / 12 * 0.88)
        s += d + f"\\fill[{n}] ({xl(a) + (xl(b) - xl(a)) * j / 12:.4f},0) rectangle ({xl(a) + (xl(b) - xl(a)) * (j + 1) / 12 + 0.002:.4f},0.45);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({f(xl(LMAX))},0.45);\n"
    for a, b, nom in DOM:
        s += noeud((xl(a) + xl(b)) / 2, -0.05, nom, "leg", "north")
    xv = (xl(log10(4e-7)) + xl(log10(8e-7))) / 2
    s += f"\\draw[otInk!70,line width=0.5pt] ({f(xv)},0) -- ({f(xv)},-0.62);\n" + noeud(xv, -0.62, "visible", "leg", "north")
    for lg in range(LMIN, LMAX + 1, 3):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(xl(lg))},0.45) -- ({f(xl(lg))},0.57);\n"
        s += noeud(xl(lg), 0.57, "$1$" if lg == 0 else f"$10^{{{lg}}}$", "leg", "south")
    s += noeud(xl(LMAX) + 0.05, 0.5, "$\\lambda$ (m)", "legG", "south west")
    if marque:
        lam, t = marque
        x = xl(log10(lam))
        s += f"\\fill[{VD}] ({f(x)},0.45) circle (0.05);\n\\draw[{VD},line width=0.7pt] ({f(x)},0.45) -- ({f(x)},1.12);\n"
        s += noeud(x, 1.12, t, LV, "south")
        POINTS["a1"] = lam
    return s


def a4_corrige():
    pts = [(300, "UV"), (450, "bleu"), (700, "rouge"), (1550, "IR")]
    corps = "\\addplot[otNavy,line width=1.1pt,domain=250:1650,samples=200] {1243.125/x};\n"
    for nm, t in pts:
        e = energie_ev(nm)
        corps += f"\\addplot[only marks,mark=*,mark size=2pt,{VD}] coordinates {{({nm},{e:.4f})}};\n"
        anc, dx = ("south", 0) if nm > 1000 else ("south west", 25)
        sep = " \\\\ " if nm > 1000 else " : "
        haut = 0.2 if nm > 1000 else 0.12
        corps += f"\\node[leg,text={VD},anchor={anc}] at (axis cs:{nm + dx},{e + haut:.3f}) {{{nm} nm{sep}{str(round(e, 3 if e < 1 else 2)).replace('.', '{,}')} eV}};\n"
        POINTS.setdefault("a4", []).append((nm, round(e, 3 if e < 1 else 2)))
    axe = ("\\begin{axis}[otWeb, axis lines=left, clip=false, width=7.4cm, height=5.0cm, xmin=200, xmax=1700, ymin=0, "
           "ymax=4.8, xtick={300,700,1100,1500}, ytick={0,1,2,3,4}, grid=none, "
           "xlabel={$\\lambda$ (nm)}, ylabel={$E$ (eV)}, "
           "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n" + corps + "\\end{axis}\n")
    return fig(axe)


FIGURES["a1_corrige"] = fig(echelle((0.06, "Wi-Fi : $\\lambda = 6{,}0$ cm, micro-ondes")))
FIGURES["a2_corrige"] = fig(faisceaux_photons("laser\\\\puissance $P$", "laser\\\\puissance $2P$", "$N$ photons/s", "$2N$ photons/s",
                                              "otOrange!85!black")
                            + noeud(2.9, -1.7, "même couleur : même énergie pour chaque photon", LV, "north"))
FIGURES["a3_corrige"] = fig(pile([("$\\nu = 406$ MHz $= 4{,}06 \\times 10^{8}$ Hz", False, 0.55),
                                  ("$\\lambda = \\dfrac{c}{\\nu} = \\dfrac{3{,}00 \\times 10^{8}}{4{,}06 \\times 10^{8}} = 0{,}739$ m", False, 0.95),
                                  ("$\\lambda = 73{,}9$ cm", True, 0.55)], 6.4))
FIGURES["a4_corrige"] = a4_corrige()
E405 = H * C / 405e-9
POINTS["a5"] = {"E": E405, "N": 5.0e-3 / E405}
FIGURES["a5_corrige"] = fig(pile([("$E = \\dfrac{h \\times c}{\\lambda} = \\dfrac{1{,}989 \\times 10^{-25}}{4{,}05 \\times 10^{-7}} = 4{,}91 \\times 10^{-19}$ J", False, 0.95),
                                  ("$N = \\dfrac{P}{E} = \\dfrac{5{,}0 \\times 10^{-3}}{4{,}91 \\times 10^{-19}}$", False, 0.95),
                                  ("$N = 1{,}0 \\times 10^{16}$ photons par seconde\\\\laser rouge : $E$ plus petite, donc $N$ plus grand", True, 0.85)], 8.3))


# ================================================================ quiz 2
FIGURES["b1_corrige"] = fig(lithium(-3.54, -5.39, "photon émis\\\\$1{,}85$ eV"))
FIGURES["b3_corrige"] = fig(lithium(-1.51, -3.54, f"$2{{,}}03$ eV\\\\$\\lambda = {round(lam_nm(2.03))}$ nm"))
POINTS["b3"] = lam_nm(2.03)


def b2_corrige():
    s = noeud(-0.1, 0.225, "émission", "legG", "east")
    s += spectre(0, 0, 400, 750, 5.5, "emission", [671], grad=False)
    s += noeud(-0.1, -0.775, "absorption", "legG", "east")
    s += spectre(0, -1.0, 400, 750, 5.5, "absorption", [671])
    x = x_lam(0, 400, 750, 5.5, 671)
    s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 3pt off 2pt] ({f(x)},{f(-1.0)}) -- ({f(x)},0.75);\n"
    s += noeud(x, 0.78, "même $\\lambda$ : $671$ nm", LV, "south")
    s += noeud(5.65, -1.12, "$\\lambda$ (nm)", "legG", "north west")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b4_corrige"] = fig(pile([("décharge électrique : énergie fournie", False, 0.55),
                                  ("atomes de néon dans des états excités", False, 0.55),
                                  ("retour vers des niveaux plus bas", False, 0.55),
                                  ("photon émis : $h \\times \\nu = E_p - E_n$", False, 0.55),
                                  ("raies colorées sur fond noir", True, 0.55)], 6.9))


def b5(cor=False):
    s = spectre(0, 0, 400, 750, 6.0, "emission", [610, 671])
    s += noeud(6.15, -0.12, "$\\lambda$ (nm)", "legG", "north west")
    if not cor:
        return fig(s + noeud(3.15, 0.55, "flamme rouge du feu d'artifice", "legG", "south"))
    s += noeud(-0.1, 0.225, "flamme", "legG", "east")
    s += noeud(2.0, 0.55, "émission : raies du lithium", LV, "south")
    s += noeud(-0.1, -1.175, "vapeur\\\\froide", "legG", "east")
    s += spectre(0, -1.4, 400, 750, 6.0, "absorption", [671], grad=False)
    s += noeud(3.0, -1.5, "absorption : raie noire à $671$ nm", LV, "north")
    return fig(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ================================================================ quiz 3
NEON = [585.2, 594.5, 614.3, 640.2, 650.7, 703.2]
MERCURE = [404.7, 435.8, 546.1, 577.0, 579.1]
HELIUM = [447.1, 471.3, 492.2, 501.6, 587.6, 667.8, 706.5]


def quatre_spectres(lignes, droite=None):
    s = ""
    for i, (gauche, sorte, raies) in enumerate(lignes):
        y = -0.85 * i
        s += noeud(-0.12, y + 0.225, gauche, "leg", "east")
        s += spectre(0, y, 400, 750, 5.6, sorte, raies, grad=(i == len(lignes) - 1))
        if droite:
            s += noeud(5.75, y + 0.225, droite[i], LV, "west")
    s += noeud(5.6, -0.85 * (len(lignes) - 1) - 0.12, "$\\lambda$ (nm)", "legG", "north west") if not droite else ""
    return s


FIGURES["c1_corrige"] = fig(quatre_spectres([("filament", "continu", []), ("néon", "emission", NEON),
                                             ("mercure", "emission", MERCURE), ("lithium", "emission", [610, 671])],
                                            ["continu", "raies", "raies", "raies"]))
E131 = H * C / 1.31e-6
POINTS["c2"] = E131
FIGURES["c2_corrige"] = fig(pile([("\\texttt{h * c / lam} $= 1{,}52 \\times 10^{-19}$", False, 0.55),
                                  ("unités SI : J$\\cdot$s, m$\\cdot$s$^{-1}$ et m : résultat en joules", False, 0.55),
                                  ("en eV : diviser par $1{,}60 \\times 10^{-19}$ : $0{,}949$ eV", True, 0.55)], 7.2))
FIGURES["c3_corrige"] = fig(pile([("\\texttt{dE * e} $= 1{,}94 \\times 1{,}60 \\times 10^{-19} = 3{,}104 \\times 10^{-19}$ J", False, 0.55),
                                  ("\\texttt{lam} $= \\dfrac{1{,}989 \\times 10^{-25}}{3{,}104 \\times 10^{-19}} = 6{,}408 \\times 10^{-7}$ m", False, 0.95),
                                  ("\\texttt{lam * 1e9} $= 640{,}8$ ; arrondi : $641$ nm", True, 0.55)], 7.6))
C4 = [("1", "continu", []), ("2", "emission", HELIUM), ("3", "absorption", HELIUM), ("4", "emission", [532])]
FIGURES["c4_enonce"] = fig(quatre_spectres(C4))
FIGURES["c4_corrige"] = fig(quatre_spectres(C4, ["filament", "tube d'hélium", "vapeur froide", "laser vert"]))


def c5_corrige():
    k = 0.75
    s = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{f(5 * k)});\n"
    s += noeud(0, 5 * k, "$E$ (eV)", "leg", "south")
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) -- (5.3,0);\n"
    for v in (1, 2, 3, 4):
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.07,{f(v * k)}) -- (0,{f(v * k)});\n" + noeud(-0.1, v * k, f"${v}$", "leg", "east")
    s += noeud(-0.1, -0.35, "$\\lambda$", "legG", "east") + noeud(-0.1, -0.85, "$E$ (eV)", "legG", "east")
    s += noeud(-0.1, -1.35, "casse ?", "legG", "east")
    for i, nm in enumerate((280, 315, 400, 700)):
        e = energie_ev(nm)
        x = 0.65 + 1.25 * i
        if nm < 400:
            col, d = "violet!45!black", ""
        else:
            d, col = coul(nm)
        s += d + f"\\fill[{col}] ({f(x - 0.35)},0) rectangle ({f(x + 0.35)},{f(e * k)});\n"
        s += noeud(x, -0.35, f"${nm}$ nm", "leg") + noeud(x, -0.85, f"${str(round(e, 2)).replace('.', '{,}')}$", "leg")
        s += noeud(x, -1.35, "oui" if e > 3.6 else "non", LV)
        POINTS.setdefault("c5", []).append((nm, round(e, 2)))
    s += f"\\draw[red!65!black,line width=0.8pt,dash pattern=on 4pt off 2pt] (0,{f(3.6 * k)}) -- (5.3,{f(3.6 * k)});\n"
    s += noeud(5.35, 3.6 * k, "$3{,}6$ eV\\\\liaison C$-$C", "leg,text=red!65!black", "west")
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : les aurores polaires
def spectre_aurore(x0, y0, cor=False):
    s = spectre(x0, y0, 400, 700, 6.2, "emission", AURORE)
    s += noeud(x0 + 6.6, y0 - 0.12, "$\\lambda$ (nm)", "legG", "north west")
    if cor:
        for l, t, hh in ((557.7, "$557{,}7$ nm\\\\$2{,}23$ eV", 1.2), (630.0, "$630{,}0$ nm\\\\$1{,}97$ eV ($E_2 \\to E_1$)", 0.3)):
            x = x_lam(x0, 400, 700, 6.2, l)
            s += f"\\draw[{VD},line width=0.6pt] ({f(x)},{f(y0 + 0.45)}) -- ({f(x)},{f(y0 + 0.45 + hh)});\n"
            s += noeud(x, y0 + 0.45 + hh, t, LV, "south")
    return s


def ex_enonce():
    s = spectre_aurore(0.0, 4.3)
    s += noeud(3.1, 4.8, "spectre de l'aurore", "legG", "south")
    s += oxygene(3.3)
    s += noeud(1.4, -0.6, "niveaux de l'atome d'oxygène", "legG", "north")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()
NU = C / 557.7e-9
POINTS["x1"] = NU
FIGURES["x1_corrige"] = fig(pile([("$\\lambda = 557{,}7$ nm $= 5{,}577 \\times 10^{-7}$ m", False, 0.55),
                                  ("$\\nu = \\dfrac{c}{\\lambda} = \\dfrac{3{,}00 \\times 10^{8}}{5{,}577 \\times 10^{-7}}$", False, 0.95),
                                  ("$\\nu = 5{,}38 \\times 10^{14}$ Hz (visible)", True, 0.55)], 6.6))
d, VERT = coul(557.7)
FIGURES["x2_corrige"] = fig(d + faisceaux_photons("aurore\\\\faible", "aurore\\\\lumineuse", "moins de\\\\photons", "plus de\\\\photons", VERT)
                            + noeud(2.9, -1.7, "chaque photon vert : $2{,}23$ eV dans les deux cas", LV, "north"))


def x_oxy(fleches, texte=None, ytexte=None):
    s = oxygene(0, zero=True)
    for x, haut, bas, t, yt in fleches:
        s += fleche(x, y_ox(haut), y_ox(bas), VD)
        if t:
            s += noeud(x + 0.1, yt, t, LV, "west")
    return s


POINTS["x3"] = lam_nm(-11.65 + 13.62)
FIGURES["x3_corrige"] = fig(x_oxy([(0.7, -11.65, -13.62, f"$1{{,}}97$ eV ; ${round(lam_nm(1.97))}$ nm",
                                    (y_ox(-11.65) + y_ox(-13.62)) / 2)]))
FIGURES["x4_corrige"] = fig(x_oxy([(0.45, -9.43, -13.62, None, 0), (1.5, -9.43, -11.65, None, 0), (1.5, -11.65, -13.62, None, 0)])
                            + noeud(0.55, (y_ox(-9.43) + y_ox(-13.62)) / 2 + 0.25, "$4{,}19$", LV, "west")
                            + noeud(1.6, (y_ox(-9.43) + y_ox(-11.65)) / 2, "$2{,}22$ eV", LV, "west")
                            + noeud(1.6, (y_ox(-11.65) + y_ox(-13.62)) / 2, "$1{,}97$ eV", LV, "west")
                            + noeud(1.5, -0.45, "direct : $4{,}19$ eV ; en deux étapes : $2{,}22 + 1{,}97$ eV", LV, "north"))
FIGURES["x5_corrige"] = fig(spectre_aurore(0, 0, cor=True)
                            + noeud(3.1, -0.65, "raies brillantes sur fond noir :\\\\spectre d'émission d'un gaz", LV, "north"))
FIGURES["x6_corrige"] = fig(pile([("$E = \\dfrac{1{,}989 \\times 10^{-25}}{5{,}577 \\times 10^{-7}} = 3{,}57 \\times 10^{-19}$ J", False, 0.95),
                                  ("énergie reçue : $2{,}0 \\times 10^{-12} \\times 10 = 2{,}0 \\times 10^{-11}$ J", False, 0.55),
                                  ("$N = \\dfrac{2{,}0 \\times 10^{-11}}{3{,}57 \\times 10^{-19}} = 5{,}6 \\times 10^{7}$ photons", True, 0.95)], 7.2))
POINTS["x6"] = 2.0e-12 * 10 / (H * C / 557.7e-9)


def x7_corrige():
    l0, l1, larg = 200, 900, 7.0
    k = larg / (l1 - l0)
    s = f"\\fill[otNavy!14] (0,0) rectangle ({f((400 - l0) * k)},0.45);\n"
    s += f"\\fill[otNavy!14] ({f((800 - l0) * k)},0) rectangle ({f(larg)},0.45);\n"
    s += spectre((400 - l0) * k, 0, 400, 800, 400 * k, "continu", grad=False)
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({f(larg)},0.45);\n"
    for l in range(200, 901, 100):
        x = (l - l0) * k
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(x)},0) -- ({f(x)},-0.1);\n"
        if l in (200, 400, 600, 800):
            s += noeud(x, -0.12, f"{l}", "leg", "north")
    s += noeud((300 - l0) * k, 0.5, "UV", "legG", "south") + noeud((850 - l0) * k, 0.5, "IR", "legG", "south")
    s += noeud((600 - l0) * k, 0.5, "visible", "legG", "south")
    lam = lam_nm(4.19)
    POINTS["x7"] = lam
    x = (lam - l0) * k
    s += f"\\fill[{VD}] ({f(x)},0.225) circle (0.06);\n\\draw[{VD},line width=0.7pt] ({f(x)},0) -- ({f(x)},-0.75);\n"
    s += noeud(x, -0.78, f"$E_3 \\to E_1$ : $4{{,}}19$ eV, $\\lambda = {round(lam)}$ nm : ultraviolet", LV, "north west")
    s += noeud(larg + 0.1, -0.12, "$\\lambda$ (nm)", "legG", "north west")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()
lignes = [["raie", "photon", "écart de l'oxygène", "origine"]]
for nm, ecart, orig in ((427.8, "aucun", "autre espèce"), (557.7, "$E_3 - E_2 = 2{,}22$ eV", "oxygène"),
                        (630.0, "$E_2 - E_1 = 1{,}97$ eV", "oxygène")):
    lignes.append([f"${str(nm).replace('.', '{,}')}$ nm", f"${str(round(energie_ev(nm), 2)).replace('.', '{,}')}$ eV", ecart, orig])
    POINTS.setdefault("x8", []).append((nm, round(energie_ev(nm), 2)))
FIGURES["x8_corrige"] = fig(tableau(0, 0, [1.75, 1.45, 3.25, 2.6], 0.6, lignes, {(i, 3): CV for i in range(1, 4)}))
