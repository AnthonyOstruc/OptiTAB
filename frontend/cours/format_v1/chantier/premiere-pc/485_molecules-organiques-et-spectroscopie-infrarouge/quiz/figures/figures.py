# -*- coding: utf-8 -*-
r"""Figures du quiz « Molécules organiques et spectroscopie infrarouge » (physique-chimie Première, notion 485).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Formules semi-développées dessinées à partir d'une liste de groupes et de liaisons (POINTS["graphes"] : verif_quiz.py
y recherche la chaîne la plus longue et reconstruit le nom). Spectres infrarouges calculés comme une somme de bandes
(centre, largeur, profondeur) : nombre d'onde décroissant de gauche à droite, de 4 000 à 500 cm⁻¹, comme dans le cours.
Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
from math import exp

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  grp/.style={font=\otRegular\fontsize{11}{13}\selectfont,text=otInk,inner sep=1.5pt},
  num/.style={font=\otRegular\fontsize{8}{9}\selectfont,text=otGreenDark,inner sep=0.5pt},
  tick/.style={font=\otRegular\fontsize{8}{9}\selectfont,text=otMuted,inner sep=1pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {"graphes": {}}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = "cel,text=otNavy"
            else:
                stc = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def boite(x, y, t, w, h=0.55, verte=False):
    cadre, stc = (f"fill=otGreen!16,draw={VD}", f"cel,text={VD}") if verte else ("fill=white,draw=otNavy!60", "cel")
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, h=0.55, pas=0.85, x=0.0, y=0.0):
    s = ""
    for i, (t, v) in enumerate(items):
        yc = y - pas * i
        s += boite(x, yc, t, w, h, v)
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(x)},{f(yc - h / 2)}) -- ({f(x)},{f(yc - pas + h / 2)});\n"
    return s


# ====================================================================== formules semi-développées
G3, G2, G1 = "CH$_3$", "CH$_2$", "CH"


def formule(nom, groupes, liens, verts=(), liens_verts=(), cadres=(), nums=None, dx=0.0, dy=0.0):
    """groupes : {id: (x, y, texte, carbone ?)} ; liens : [(a, b, ordre)] ; verts : groupes écrits en vert ;
    cadres : groupes encadrés en vert ; nums : {id: (numéro, décalage x, décalage y)}. Le graphe est rangé dans POINTS."""
    s = ""
    for k, (x, y, t, _c) in groupes.items():
        st = "grp"
        if k in verts:
            st += f",text={VD}"
        if k in cadres:
            st += f",draw={VD},fill=otGreen!12,rounded corners=2pt,line width=0.6pt"
        s += f"\\node[{st}] ({nom}{k}) at ({f(x + dx)},{f(y + dy)}) {{{t}}};\n"
    for a, b, n in liens:
        coul = VD if (a, b) in liens_verts or (b, a) in liens_verts else "otInk"
        lw = "1.1pt" if coul == VD else "0.8pt"
        if n == 2:
            s += f"\\draw[{coul},line width=0.6pt,double,double distance=1.8pt] ({nom}{a}) -- ({nom}{b});\n"
        else:
            s += f"\\draw[{coul},line width={lw}] ({nom}{a}) -- ({nom}{b});\n"
    for k, (n, ox, oy) in (nums or {}).items():
        x, y = groupes[k][0] + dx, groupes[k][1] + dy
        s += noeud(x + ox, y + oy, str(n), "num")
    POINTS["graphes"][nom] = {"groupes": {k: (t, c) for k, (_x, _y, t, c) in groupes.items()}, "liens": list(liens)}
    return s


def ligne(textes, pas=1.1, y=0.0, x0=0.0):
    """Chaîne écrite en ligne : groupes g0, g1, … reliés par des liaisons simples."""
    gr = {f"g{i}": (x0 + pas * i, y, t, t not in ("OH",)) for i, t in enumerate(textes)}
    li = [(f"g{i}", f"g{i + 1}", 1) for i in range(len(textes) - 1)]
    return gr, li


# ====================================================================== spectres infrarouges
S0, S1 = 4000, 500
OH_ALC = [(3320, 140, 0.62)]
OH_ACI = [(2950, 330, 0.48)]
CH = [(2960, 28, 0.42), (2875, 25, 0.32)]
EMPR = [(1460, 22, 0.32), (1380, 15, 0.22)]


def transmittance(bandes, sigma):
    t = 92.0
    for c, w, d in bandes:
        t -= 100 * d * exp(-((sigma - c) / w) ** 2)
    return max(t, 4.0)


W = 5.4


def spectre(bandes, x0=0.0, y0=0.0, w=W, h=1.9, etiquettes=True, ombres=(), titre=None):
    X = lambda s: x0 + (S0 - s) / (S0 - S1) * w
    Y = lambda t: y0 + t / 100 * h
    s = ""
    for a, b in ombres:
        s += f"\\fill[otGreen!20] ({f(X(b))},{f(y0)}) rectangle ({f(X(a))},{f(y0 + h)});\n"
    s += f"\\draw[otInk!45,line width=0.5pt] ({f(x0)},{f(y0)}) rectangle ({f(x0 + w)},{f(y0 + h)});\n"
    for sg in (4000, 3000, 2000, 1500, 1000, 500):
        s += f"\\draw[otInk!45,line width=0.5pt] ({f(X(sg))},{f(y0)}) -- ({f(X(sg))},{f(y0 - 0.07)});\n"
        if etiquettes and sg in (4000, 3000, 2000, 1000):
            s += noeud(X(sg), y0 - 0.09, str(sg), "tick", "north")
    pts = " -- ".join(f"({f(X(sg))},{f(Y(transmittance(bandes, sg)))})" for sg in range(S0, S1 - 1, -10))
    s += f"\\draw[otNavy,line width=0.8pt,line join=round] {pts};\n"
    if titre:
        s += noeud(x0 + 0.1, y0 + 0.1, titre, "legN", "south west")
    return s, X, Y


def axes_textes(x0, y0, h, sigma=True):
    s = noeud(x0 - 0.08, y0 + h / 2, "$T$ (\\%)", "legG", "east")
    if sigma:
        s += noeud(x0 + W, y0 - 0.42, r"$\sigma$ (cm$^{-1}$)", "legG", "north east")
    return s


def bande_large(X, a, b, y, texte):
    """Barre verte au-dessus d'un cadre, de a à b (cm⁻¹), avec son étiquette."""
    return (f"\\draw[{VD},line width=1.6pt] ({f(X(a))},{f(y)}) -- ({f(X(b))},{f(y)});\n"
            + noeud((X(a) + X(b)) / 2, y + 0.06, texte, LV, "south"))


def repere(X, Y, bandes, sigma, texte, rang=0, y_haut=1.9, coul=VD):
    """Étiquette au-dessus du cadre, reliée par un tiret vertical au creux de la bande."""
    yt = y_haut + 0.12 + 0.42 * rang
    ymin = Y(transmittance(bandes, sigma))
    s = f"\\draw[{coul},line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({f(X(sigma))},{f(yt)}) -- ({f(X(sigma))},{f(ymin + 0.06)});\n"
    return s + noeud(X(sigma), yt, texte, f"leg,text={coul}", "south")


ALCOOL = OH_ALC + CH + EMPR + [(1055, 22, 0.6)]
ACIDE_P = OH_ACI + CH + [(1705, 20, 0.78)] + EMPR + [(1285, 25, 0.45), (940, 40, 0.25)]
ACIDE_B = OH_ACI + [(2970, 30, 0.35)] + [(1720, 18, 0.8)] + [(1415, 25, 0.3), (1240, 28, 0.5), (930, 45, 0.25)]
CETONE = CH + [(1716, 17, 0.8)] + EMPR + [(1170, 25, 0.4)]
POINTS["spectres"] = {"c4": ALCOOL, "c5A": ALCOOL, "c5B": ACIDE_B, "P": ACIDE_P, "c1": CETONE}

# ====================================================================== quiz 1
# a1 : acide 2-méthylpropanoïque
_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G1, True), "m": (1.15, -0.9, G3, True), "c": (2.2, 0, "C", True),
      "o": (2.2, 0.9, "O", False), "h": (3.15, 0, "OH", False)}
_l = [("a", "b", 1), ("b", "m", 1), ("b", "c", 1), ("c", "o", 2), ("c", "h", 1)]
FIGURES["a1_corrige"] = fig(formule("a1", _g, _l, verts=("h",))
                            + notes(-0.4, -1.4, [("C : 4 ; O : 2", "legG"), ("H : 3 + 1 + 3 + 1 = 8", LV),
                                                 (r"formule brute : $\cm{C4H8O2}$", LV)]))

# a2 : le pentane écrit en équerre
_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G2, True), "c": (2.3, 0, G2, True), "d": (2.3, -0.9, G2, True),
      "e": (2.3, -1.8, G3, True)}
_l = [("a", "b", 1), ("b", "c", 1), ("c", "d", 1), ("d", "e", 1)]
FIGURES["a2_enonce"] = fig(formule("a2", _g, _l))
FIGURES["a2_corrige"] = fig(formule("a2c", _g, _l, liens_verts=_l,
                                    nums={"a": (1, 0, 0.42), "b": (2, 0, 0.42), "c": (3, 0, 0.42), "d": (4, 0.55, 0),
                                          "e": (5, 0.55, 0)})
                            + notes(-0.4, -2.3, [("chaque C est lié à 1 ou 2 C", "legG"), ("chaîne linéaire : pentane", LV)]))

FIGURES["a3_corrige"] = fig(pile([(r"$\cm{CH3-(CH2)7-CH3}$ : $9$ carbones", False),
                                  (r"H : $2 \times 3 + 7 \times 2 = 20$", False),
                                  (r"$\cm{C9H20}$ : $2 \times 9 + 2 = 20$", True)], 5.0))
POINTS["a3"] = {"n": 9, "H": 20}

# a4 : trois alcanes ramifiés, chaîne principale en vert et numérotée
_s = ""
_g = {"a": (0, 0, G3, True), "b": (1.15, 0, "C", True), "u": (1.15, 0.85, G3, True), "v": (1.15, -0.85, G3, True),
      "c": (2.3, 0, G2, True), "d": (3.45, 0, G3, True)}
_l = [("a", "b", 1), ("b", "u", 1), ("b", "v", 1), ("b", "c", 1), ("c", "d", 1)]
_s += formule("a4a", _g, _l, verts=("a", "b", "c", "d"), liens_verts=[("a", "b"), ("b", "c"), ("c", "d")],
              nums={"a": (1, 0.3, 0.38), "b": (2, 0.3, 0.38), "c": (3, 0.3, 0.38), "d": (4, 0.3, 0.38)}, dx=0.4)
_s += noeud(2.1, -1.35, "2,2-diméthylbutane", LV, "north")
_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G1, True), "u": (1.15, -0.85, G3, True), "c": (2.3, 0, G1, True),
      "v": (2.3, -0.85, G3, True), "d": (3.45, 0, G3, True)}
_l = [("a", "b", 1), ("b", "u", 1), ("b", "c", 1), ("c", "v", 1), ("c", "d", 1)]
_s += formule("a4b", _g, _l, verts=("a", "b", "c", "d"), liens_verts=[("a", "b"), ("b", "c"), ("c", "d")],
              nums={"a": (1, 0.3, 0.38), "b": (2, 0.3, 0.38), "c": (3, 0.3, 0.38), "d": (4, 0.3, 0.38)}, dx=0.4, dy=-2.4)
_s += noeud(2.1, -3.85, "2,3-diméthylbutane", LV, "north")
_g = {"a": (0, 0, G3, True), "b": (1.1, 0, G1, True), "u": (1.1, -0.85, G3, True), "c": (2.2, 0, G2, True),
      "d": (3.3, 0, G2, True), "e": (4.4, 0, G2, True), "f": (5.5, 0, G3, True)}
_l = [("a", "b", 1), ("b", "u", 1), ("b", "c", 1), ("c", "d", 1), ("d", "e", 1), ("e", "f", 1)]
_s += formule("a4c", _g, _l, verts=("a", "b", "c", "d", "e", "f"),
              liens_verts=[("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f")],
              nums={k: (i + 1, 0.3, 0.38) for i, k in enumerate("abcdef")}, dy=-5.0)
_s += noeud(2.75, -6.35, "2-méthylhexane", LV, "north")
FIGURES["a4_corrige"] = fig(_s + notes(-0.4, -7.0, [("hexane : les 6 carbones en ligne", "legG")]))

# a5 : 3-méthylpentane, chaîne principale coudée
_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G1, True), "c": (2.3, 0, G2, True), "d": (3.45, 0, G3, True),
      "e": (1.15, -0.9, G2, True), "f": (1.15, -1.8, G3, True)}
_l = [("a", "b", 1), ("b", "c", 1), ("c", "d", 1), ("b", "e", 1), ("e", "f", 1)]
FIGURES["a5_enonce"] = fig(formule("a5", _g, _l))
FIGURES["a5_corrige"] = fig(formule("a5c", _g, _l, verts=("b", "c", "d", "e", "f"),
                                    liens_verts=[("b", "c"), ("c", "d"), ("b", "e"), ("e", "f")],
                                    nums={"d": (1, 0, 0.42), "c": (2, 0, 0.42), "b": (3, 0, 0.42), "e": (4, 0.55, 0),
                                          "f": (5, 0.55, 0)})
                            + noeud(0, 0.38, "méthyl", "legO", "south")
                            + notes(-0.4, -2.3, [("chaîne la plus longue : 5 C (vert)", LV), ("méthyl sur le carbone 3", LV),
                                                 ("3-méthylpentane, $\\cm{C6H14}$", LV)]))

# ====================================================================== quiz 2
_gr, _li = ligne([G3, G2, "C", G2, G2, G3])
_gr["o"] = (2.2, 0.9, "O", False)
_li.append(("g2", "o", 2))
FIGURES["b1_corrige"] = fig(formule("b1", _gr, _li, cadres=("g2", "o"))
                            + notes(-0.4, -0.55, [("C=O à l'intérieur de la chaîne :", LV), ("le carbone est lié à 2 carbones", LV),
                                                  ("famille des cétones", LV)]))

_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G1, True), "u": (1.15, -0.85, G3, True), "c": (2.3, 0, G1, True),
      "v": (2.3, -0.85, G3, True), "d": (3.45, 0, G3, True)}
_l = [("a", "b", 1), ("b", "u", 1), ("b", "c", 1), ("c", "v", 1), ("c", "d", 1)]
FIGURES["b2_corrige"] = fig(formule("b2", _g, _l)
                            + notes(-0.4, -1.35, [("2,3-diméthylbutane : 6 C, 14 H", "legG"), ("hexane : 6 C, 14 H", "legG"),
                                                  (r"même formule brute $\cm{C6H14}$", LV), ("enchaînements différents : isomères", LV)]))

_g = {"a": (0, 0, G3, True), "b": (1.4, 0, "(CH$_2$)$_4$", True), "c": (2.75, 0, "C", True), "o": (2.75, 0.9, "O", False),
      "h": (3.7, 0, "OH", False)}
_l = [("a", "b", 1), ("b", "c", 1), ("c", "o", 2), ("c", "h", 1)]
FIGURES["b3_corrige"] = fig(formule("b3", _g, _l, cadres=("c",))
                            + notes(-0.4, -0.55, [("6 carbones, celui du $-\\cm{COOH}$ compris", "legG"),
                                                  ("H : $3 + 4 \\times 2 + 1 = 12$", LV), (r"$\cm{C6H12O2}$", LV)]))
POINTS["b3"] = {"H": 12}

_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G1, True), "u": (1.15, -0.85, G3, True), "c": (2.3, 0, G2, True),
      "d": (3.6, 0, "CHO", True)}
_l = [("a", "b", 1), ("b", "u", 1), ("b", "c", 1), ("c", "d", 1)]
FIGURES["b4_corrige"] = fig(formule("b4", _g, _l, cadres=("d",), nums={"d": (1, 0, 0.45), "c": (2, 0, 0.42), "b": (3, 0, 0.42),
                                                                         "a": (4, 0, 0.42)})
                            + notes(-0.4, -1.35, [("carbone 1 : celui du groupe $-\\cm{CHO}$", "legG"),
                                                  ("méthyl sur le carbone 3", LV), ("3-méthylbutanal", LV)]))

_gr, _li = ligne([G3, G1, G2, G2, G3])
_gr["o"] = (1.1, 0.85, "OH", False)
_li.append(("g1", "o", 1))
FIGURES["b5_corrige"] = fig(formule("b5", _gr, _li, cadres=("o",), nums={f"g{i}": (i + 1, 0, -0.42) for i in range(5)})
                            + notes(-0.4, -0.8, [(r"pentan-2-ol : $\cm{C5H12O}$", "legG"),
                                                 (r"pentan-1-ol : $\cm{C5H12O}$ : isomère", LV),
                                                 (r"pentan-2-one : $\cm{C5H10O}$ : non", "legG")]))

# ====================================================================== quiz 3
_s, _X, _Y = spectre(CETONE, ombres=[(1650, 1750)])
FIGURES["c1_corrige"] = fig(_s + axes_textes(0, 0, 1.9) + repere(_X, _Y, CETONE, 1716, "C=O : fine, très intense")
                            + notes(-0.4, -0.95, [("domaine de C=O : 1 650 à 1 750 cm$^{-1}$", LV)]))

_gr, _li = ligne([G3, "C", G2, G2, G2, G3])
_gr["o"] = (1.1, 0.9, "O", False)
_li.append(("g1", "o", 2))
FIGURES["c2_corrige"] = fig(formule("c2", _gr, _li, cadres=("g1", "o"))
                            + notes(-0.4, -0.55, [("le carbone du C=O est lié à 2 carbones", LV), ("c'est une cétone", LV)]))

FIGURES["c3_corrige"] = fig(pile([(r"$\lambda = 3{,}45\ \mu$m $= 3{,}45 \times 10^{-4}$ cm", False),
                                  (r"$\sigma = 1 / \lambda = 1 / (3{,}45 \times 10^{-4})$", False),
                                  (r"$\sigma \approx 2\,899$ cm$^{-1}$ : zone C–H", True)], 5.6))
POINTS["c3"] = {"sigma": 1 / 3.45e-4}

_s, _X, _Y = spectre(ALCOOL)
FIGURES["c4_enonce"] = fig(_s + axes_textes(0, 0, 1.9))
_s2 = f"\\draw[{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt] ({f(_X(1750))},0) rectangle ({f(_X(1650))},1.9);\n"
_s2, _X, _Y = spectre(ALCOOL, ombres=[(1650, 1750)])
FIGURES["c4_corrige"] = fig(_s2 + axes_textes(0, 0, 1.9) + repere(_X, _Y, ALCOOL, 3320, "O–H d'alcool")
                            + repere(_X, _Y, ALCOOL, 1700, "pas de C=O", rang=1)
                            + repere(_X, _Y, ALCOOL, 1055, "C–O")
                            + notes(-0.4, -0.95, [("bande large vers 3 320 cm$^{-1}$, rien vers 1 700", "legG"),
                                                  ("famille des alcools", LV)]))

_sa, _X, _Y = spectre(ALCOOL, y0=2.5, h=1.6, etiquettes=False, titre="A")
_sb, _X, _Yb = spectre(ACIDE_B, h=1.6, titre="B")
FIGURES["c5_enonce"] = fig(_sa + _sb + axes_textes(0, 0, 1.6) + axes_textes(0, 2.5, 1.6, sigma=False))
_Ya = lambda t: 2.5 + t / 100 * 1.6
_ann = repere(_X, _Ya, ALCOOL, 3320, "O–H d'alcool", y_haut=4.1)
_ann += bande_large(_X, 3200, 2500, 1.7, "O–H d'acide")
FIGURES["c5_corrige"] = fig(_sa + _sb + _ann + axes_textes(0, 0, 1.6) + axes_textes(0, 2.5, 1.6, sigma=False)
                            + repere(_X, _Yb, ACIDE_B, 1720, "C=O", y_haut=1.6)
                            + notes(-0.4, -0.95, [("$\\sigma$ de 4 000 (gauche) à 500 cm$^{-1}$", "legG"),
                                                  ("B : O–H d'acide + C=O : acide carboxylique", LV)]))

# ====================================================================== épreuve
_s, _X, _Y = spectre(ACIDE_P)
FIGURES["ex_enonce"] = fig(_s + axes_textes(0, 0, 1.9) + noeud(2.7, 2.05, "spectre infrarouge du produit P", "legN", "south"))

FIGURES["x1_corrige"] = fig(pile([("C : 5 (« pent- »)", False), (r"H : $3 + 4 \times 2 + 1 = 12$", False),
                                  (r"O : 1, d'où $\cm{C5H12O}$", True)], 4.6))

_gr, _li = ligne([G3, G2, G2, G2, G2, "OH"])
_gr["g5"] = (5.6, 0, "OH", False)
FIGURES["x2_corrige"] = fig(formule("x2", _gr, _li, cadres=("g5",),
                                    nums={f"g{i}": (5 - i, 0, 0.42) for i in range(5)})
                            + notes(-0.4, -0.55, [("$-\\cm{OH}$ sur le carbone 1 :", LV), ("pentan-1-ol", LV)]))

_gr, _li = ligne([G3, G2, G2, G2, "CHO"])
_gr["g4"] = (4.55, 0, "CHO", True)
FIGURES["x3_corrige"] = fig(formule("x3", _gr, _li, cadres=("g4",), nums={f"g{i}": (5 - i, 0, 0.45) for i in range(5)})
                            + notes(-0.4, -0.55, [("5 carbones, celui du $-\\cm{CHO}$ compris", "legG"),
                                                  ("aldéhyde : $-\\cm{CHO}$ en bout de chaîne", LV)]))

_t, _w, _b = tableau([["espèce", "groupe", "famille"], ["pentan-1-ol", "$-\\cm{OH}$", "alcool"],
                      ["pentanal", "$-\\cm{CHO}$", "aldéhyde"], ["pentan-3-one", "C=O", "cétone"],
                      ["acide pentanoïque", "$-\\cm{COOH}$", "acide"]], [3.35, 1.45, 1.7],
                     verts={(i, 2) for i in range(1, 5)})
FIGURES["x4_corrige"] = fig(_t)

_s, _X, _Y = spectre(ACIDE_P)
_ann = bande_large(_X, 3200, 2500, 2.02, "O–H d'acide")
FIGURES["x5_corrige"] = fig(_s + _ann + axes_textes(0, 0, 1.9) + repere(_X, _Y, ACIDE_P, 1705, "C=O : fine, intense", rang=1)
                            + notes(-0.4, -0.95, [("O–H d'acide + C=O : groupe carboxyle", LV), ("P : acide pentanoïque", LV)]))

FIGURES["x6_corrige"] = fig(pile([(r"$\lambda = 1 / \sigma = 1 / 1\,705$ cm", False),
                                  (r"$\lambda = 5{,}87 \times 10^{-4}$ cm", False),
                                  (r"$\lambda = 5{,}87\ \mu$m $> 0{,}8\ \mu$m : infrarouge", True)], 5.8))
POINTS["x6"] = {"lambda_um": 1e4 / 1705}

_t, _w, _b = tableau([["espèce", "O–H", "C=O"], ["pentan-1-ol", "alcool", "non"], ["pentanal", "non", "oui"],
                      ["P", "acide", "oui"]], [2.6, 1.6, 1.4], verts={(3, 0), (3, 1), (3, 2)})
FIGURES["x7_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [("C–H : présent dans les trois", "legG"),
                                                         ("seul l'acide a les deux bandes de P", LV)]))

_g = {"a": (0, 0, G3, True), "b": (1.15, 0, G1, True), "u": (1.15, -0.85, G3, True), "c": (2.3, 0, G2, True),
      "d": (3.75, 0, "COOH", True)}
_l = [("a", "b", 1), ("b", "u", 1), ("b", "c", 1), ("c", "d", 1)]
FIGURES["x8_corrige"] = fig(formule("x8", _g, _l, verts=("u",))
                            + notes(-0.4, -1.35, [("C : 4 + 1 (méthyl) = 5 ; O : 2", "legG"), ("H : 3 + 1 + 3 + 2 + 1 = 10", "legG"),
                                                  (r"$\cm{C5H10O2}$, comme l'acide pentanoïque", LV),
                                                  ("chaîne ramifiée : isomère", LV)]))
