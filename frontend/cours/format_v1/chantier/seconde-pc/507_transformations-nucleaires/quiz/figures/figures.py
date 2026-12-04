# -*- coding: utf-8 -*-
r"""Figures du quiz « Transformations nucléaires » (physique-chimie Seconde, notion 507).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : petits noyaux dessinés nucléon par nucléon (protons rouges,
neutrons gris, nombre exact de chacun) ; gros noyaux en sphères de rayon proportionnel à A^(1/3), à l'échelle des
nucléons ; chaque équation dessinée conserve A et Z. Énoncés sans vert ; corrigés avec le vert ; largeur ≤ 6,5 cm ;
aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig507_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
nota, rayon, noyau, legende_nucleons, compter = _cours.nota, _cours.rayon, _cours.noyau, _cours.legende_nucleons, _cours.compter
PROTON, NEUTRON, R_NUC = _cours.PROTON, _cours.NEUTRON, _cours.R_NUC

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  gros/.style={leg,font=\otRegular\fontsize{11}{13}\selectfont},
  grosV/.style={gros,text=otGreenDark},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  num/.style={circle,draw=otNavy,fill=white,line width=0.6pt,inner sep=0.5pt,minimum size=4.4mm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flN/.style={otInk!70,line width=0.8pt,-{Stealth[length=2mm]}},
  flO/.style={otOrange!80!black,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"
LOURD, FORME = "otOrange!70", "otNavy!40"      # couleurs des gros noyaux : noyau de départ, noyau formé
ELECTRON, POSITON = "blue!45", "yellow!70"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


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


def vchaine(items, ops, larg=4.0, dy=1.2, x=0.0, y=0.0, hs=None):
    """Chaîne verticale : boîtes (la dernière en vert) reliées par des flèches, opération à droite de chaque flèche."""
    hs = hs or [0.55] * len(items)
    s = ""
    for k, t in enumerate(items):
        yk = y - dy * k
        s += bvert(x, yk, t, larg, hs[k]) if k == len(items) - 1 else boite(x, yk, t, w=larg, h=hs[k])
    for k, op in enumerate(ops):
        y0, y1 = y - dy * k - hs[k] / 2 - 0.05, y - dy * (k + 1) + hs[k + 1] / 2 + 0.05
        s += fleche(x, y0, x, y1, "flV")
        s += noeud(x + 0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def boule(x, y, A, couleur):
    return f"\\shade[ball color={couleur}] ({f(x)},{f(y)}) circle ({f(rayon(A))});\n"


def particule(x, y, couleur, r=0.07):
    return f"\\shade[ball color={couleur}] ({f(x)},{f(y)}) circle ({r});\n"


def vert(t):
    return "\\textcolor{otGreenDark}{" + t + "}"


# ====================================================================== quiz 1
# a1 : lithium 7, nucléon par nucléon
R1 = 0.2
LI = (7, 3)


def _a1(cor):
    s = noyau(0, 0, *LI, r=R1)
    s += noeud(0, -0.72, "lithium", "legN", "north")
    s += legende_nucleons(-0.75, -1.5, r=R1)
    if cor:
        s += noeud(0.95, 0.42, "$3$ protons : $Z = 3$", LV, "west")
        s += noeud(0.95, -0.06, "$3 + 4 = 7$ nucléons : $A = 7$", LV, "west")
        s += noeud(0.95, -0.62, nota(7, 3, "Li"), "grosV", "west")
    return fig(s)


FIGURES["a1_enonce"] = _a1(False)
FIGURES["a1_corrige"] = _a1(True)
POINTS["a1"] = {"compte": compter(FIGURES["a1_enonce"]), "noyau": LI}

# a2 : argon 40 et calcium 40
A2 = [(40, 18, "Ar"), (40, 20, "Ca")]
_lig = [["noyau", "$Z$", "$A$", "$N = A - Z$"]] + [[nota(A, Z, X), f"${Z}$", f"${A}$", f"${A - Z}$"] for A, Z, X in A2]
_t, _w, _b = tableau(_lig, [1.5, 1.0, 1.0, 1.9], h=0.65, oranges={(1, 1), (2, 1)})
FIGURES["a2_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$Z$ différents : deux éléments différents,", LV), ("ce ne sont pas des isotopes", LV)]))
POINTS["a2"] = A2

# a3 : iode 131 → xénon 131 + électron
A3 = (131, 53)
_r = rayon(131)
_c = boule(0.65, 0, 131, LOURD) + noeud(0.65, -_r - 0.08, nota(131, 53, "I"), "gros", "north")
_c += fleche(1.38, 0, 2.08, 0)
_c += boule(2.8, 0, 131, FORME) + noeud(2.8, -_r - 0.08, nota(131, 54, "Xe"), "grosV", "north")
_c += noeud(3.72, 0, "$+$", "gros") + particule(4.2, 0, ELECTRON) + noeud(4.2, -0.2, nota(0, -1, "e"), "gros", "north")
_c += notes(-0.1, -1.45, [("$A$ : $131 = 131 + 0$", LV), ("$Z$ : $53 = Z + (-1)$, donc $Z = 54$", LV), ("$Z = 54$ : le xénon", LV)])
FIGURES["a3_corrige"] = fig(_c)
POINTS["a3"] = {"A": 131, "Z": 53, "Z_forme": 54}

# a4 : composition de quatre noyaux
A4 = [(23, 11, "Na"), (24, 12, "Mg"), (63, 29, "Cu"), (65, 29, "Cu")]
_lig = [["noyau", "protons", "neutrons : $A - Z$"]]
_lig += [[nota(A, Z, X), f"${Z}$", f"${A} - {Z} = {A - Z}$"] for A, Z, X in A4]
_t, _w, _b = tableau(_lig, [1.4, 1.6, 3.2], h=0.65, verts={(i, j) for i in range(1, 5) for j in (1, 2)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("cuivre 63 et cuivre 65 : même $Z = 29$,", LV), ("deux isotopes du cuivre", LV)]))
POINTS["a4"] = A4

# a5 : sodium 22 → néon 22 + positon
A5 = (22, 11)
_c = noyau(0.62, 0, 22, 11) + noeud(0.62, -0.72, nota(22, 11, "Na"), "gros", "north")
_c += fleche(1.38, 0, 2.02, 0)
_c += noyau(2.78, 0, 22, 10) + noeud(2.78, -0.72, nota(22, 10, "Ne"), "grosV", "north")
_c += noeud(3.62, 0, "$+$", "gros") + particule(4.1, 0, POSITON, 0.06) + noeud(4.1, -0.2, nota(0, 1, "e"), "gros", "north")
_c += notes(-0.1, -1.55, [("$A$ : $22 = 22 + 0$ ; $Z$ : $11 = 10 + 1$", LV), ("Na : $11$ protons et $11$ neutrons", LV), ("Ne : $10$ protons et $12$ neutrons", LV),
                          ("un proton est devenu un neutron", LV)])
_c += legende_nucleons(0.3, -3.75)
FIGURES["a5_corrige"] = fig(_c)
POINTS["a5"] = {"compte": compter(FIGURES["a5_corrige"]), "avant": (22, 11), "apres": (22, 10)}

# ====================================================================== quiz 2
# b1 : une fusion, deutérium + hélium 3 → hélium 4 + proton
R15 = 0.15
B1 = [(0.0, 2, 1, "H"), (1.3, 3, 2, "He"), (3.35, 4, 2, "He"), (4.6, 1, 1, "p")]
_c = ""
for x, A, Z, X in B1:
    _c += noyau(x, 0, A, Z, r=R15) + noeud(x, -0.5, nota(A, Z, X), "grosV" if (A, Z) == (4, 2) else "gros", "north")
_c += noeud(0.65, 0, "$+$", "gros") + noeud(4.0, 0, "$+$", "gros")
_c += fleche(1.9, 0, 2.7, 0, "flV") + noeud(2.3, 0.12, "fusion", LV, "south")
_c += notes(-0.4, -1.3, [("deux noyaux légers s’unissent :", LV), ("il se forme un noyau plus lourd", LV), ("$A$ : $2 + 3 = 4 + 1$ ; $Z$ : $1 + 2 = 2 + 1$", LV)])
_c += legende_nucleons(0.1, -3.1, r=R15)
FIGURES["b1_corrige"] = fig(_c)
POINTS["b1"] = {"compte": compter(FIGURES["b1_corrige"]), "noyaux": [(A, Z) for _, A, Z, _ in B1]}

# b2 : américium 241 → neptunium 237 + hélium 4
B2 = ((241, 95, "Am"), (237, 93, "Np"))
_ra, _rn = rayon(241), rayon(237)
_c = boule(0.78, 0, 241, LOURD) + noeud(0.78, -_ra - 0.08, nota(241, 95, "Am"), "gros", "north")
_c += fleche(1.62, 0, 2.22, 0)
_c += boule(3.02, 0, 237, FORME) + noeud(3.02, -_rn - 0.08, nota(237, 93, "Np"), "grosV", "north")
_c += noeud(3.98, 0, "$+$", "gros") + noyau(4.55, 0, 4, 2) + noeud(4.55, -0.38, nota(4, 2, "He"), "gros", "north")
_c += notes(-0.1, -1.45, [("$Z$ passe de $95$ à $93$ :", LV), ("le nombre de protons change", LV), ("américium $\\rightarrow$ neptunium", LV)])
FIGURES["b2_corrige"] = fig(_c)
POINTS["b2"] = B2

# b3 : fission du plutonium 239
B3 = {"avant": [(239, 94), (1, 0)], "apres": [(134, 54), (103, 40), (1, 0), (1, 0), (1, 0)]}
_l1 = nota(239, 94, "Pu") + " $+$ " + nota(1, 0, "n") + " $\\rightarrow$"
_l2 = nota(134, 54, "Xe") + " $+$ " + vert(nota(103, 40, "Zr")) + " $+$ $3$\\," + nota(1, 0, "n")
_c = noeud(0, 0, _l1, "gros", "west") + noeud(0.3, -0.7, _l2, "gros", "west")
_c += notes(-0.1, -1.3, [("avant : $239 + 1 = 240$", "leg"), ("après : $134 + A + 3 \\times 1 = 137 + A$", "leg"),
                         ("$A = 240 - 137 = 103$", LV), ("$Z$ : $94 + 0 = 54 + 40 + 0$", LV)])
FIGURES["b3_corrige"] = fig(_c)
POINTS["b3"] = B3

# b4 : réaction en chaîne maîtrisée, étapes numérotées (rayons ∝ A^(1/3), nucléon de rayon 0,07)
K4 = 0.07


def _r4(A):
    return K4 * A ** (1 / 3)


_c = particule(0, 0, NEUTRON, K4) + fleche(0.1, 0, 0.5, 0, "flN")
_c += f"\\shade[ball color={LOURD}] (1.0,0) circle ({f(_r4(235))});\n" + noeud(1.0, -_r4(235) - 0.06, nota(235, 92, "U"), "leg", "north")
_c += fleche(1.5, 0, 1.85, 0, "flN")
_c += f"\\shade[ball color={FORME}] (2.25,0.42) circle ({f(_r4(141))});\n\\shade[ball color={FORME}] (2.25,-0.42) circle ({f(_r4(93))});\n"
for yy in (0.6, 0.0, -0.6):
    _c += fleche(2.62, yy * 0.5, 3.12, yy, "flN") + particule(3.22, yy, NEUTRON, K4)
_c += "\\fill[otInk!55] (3.7,0.32) rectangle (3.86,1.3);\n\\fill[otInk!55] (3.7,-0.32) rectangle (3.86,-1.3);\n"
_c += fleche(3.3, 0.62, 3.66, 0.75, "flN") + fleche(3.3, -0.62, 3.66, -0.75, "flN")
_c += fleche(3.32, 0, 4.36, 0, "flV")
_c += f"\\shade[ball color={LOURD}] (4.85,0) circle ({f(_r4(235))});\n" + noeud(4.85, -_r4(235) - 0.06, nota(235, 92, "U"), "leg", "north")
NUM4 = [(0.0, 0.45), (2.25, 1.05), (3.22, 1.05), (3.78, 1.62), (4.85, 0.78)]
for k, (x, y) in enumerate(NUM4, 1):
    _c += f"\\node[num] at ({f(x)},{f(y)}) {{{k}}};\n"
_c += noeud(3.78, -1.38, "barres de\\\\contrôle", "legG", "north")
_c += notes(-0.1, -2.35, [("une fission en provoque une seule :", LV), ("la puissance reste constante", LV)])
FIGURES["b4_corrige"] = fig(_c)
POINTS["b4"] = {"num_x": [x for x, _ in NUM4]}

# b5 : hélium 3 + hélium 3 → hélium 4 + 2 protons
B5 = {"avant": [(3, 2), (3, 2)], "apres": [(4, 2), (1, 1), (1, 1)]}
_c = noyau(0, 0, 3, 2, r=R15) + noyau(1.3, 0, 3, 2, r=R15) + noyau(3.25, 0, 4, 2, r=R15)
_c += noyau(4.5, 0.2, 1, 1, r=R15) + noyau(4.5, -0.2, 1, 1, r=R15)
_c += noeud(0.65, 0, "$+$", "gros") + noeud(3.9, 0, "$+$", "gros") + fleche(1.85, 0, 2.6, 0, "flV")
for x, t in ((0, nota(3, 2, "He")), (1.3, nota(3, 2, "He")), (3.25, nota(4, 2, "He")), (4.5, "$2$\\," + nota(1, 1, "H"))):
    _c += noeud(x, -0.55, t, "gros", "north")
_c += notes(-0.4, -1.35, [("$A$ : $3 + 3 = 4 + 2 \\times 1 = 6$", LV), ("$Z$ : $2 + 2 = 2 + 2 \\times 1 = 4$", LV),
                          ("noyau plus lourd formé : une fusion", LV), ("noyaux chargés $+$, ils se repoussent :", "legO"), ("il faut des millions de degrés", "legO")])
_c += legende_nucleons(0.1, -4.05, r=R15)
FIGURES["b5_corrige"] = fig(_c)
POINTS["b5"] = {"compte": compter(FIGURES["b5_corrige"]), **B5}

# ====================================================================== quiz 3
# c1 : la chaîne d'une centrale ; la fission chauffe d'abord l'eau
_c = boite(0, 0, "réacteur : fissions", w=4.6)
_c += bvert(0, -1.2, "eau chauffée, puis vapeur", 4.6)
_c += boite(0, -2.4, "turbine qui tourne", w=4.6) + boite(0, -3.6, "alternateur : électricité", w=4.6)
for k, (op, st) in enumerate((("chauffe", LV), ("fait tourner", "cel"), ("entraîne", "cel"))):
    y0, y1 = -1.2 * k - 0.33, -1.2 * (k + 1) + 0.33
    _c += fleche(0, y0, 0, y1, "flV" if k == 0 else "fl") + noeud(0.15, (y0 + y1) / 2, op, st, "west")
_c += notes(-2.3, -4.1, [("première étape : chauffer de l’eau", LV)])
FIGURES["c1_corrige"] = fig(_c)

# c2 : combustion du propane : mêmes éléments
C2 = "C_3H_8 + 5\\,O_2 \\rightarrow 3\\,CO_2 + 4\\,H_2O"
_c = noeud(0, 0.55, f"$\\mathrm{{{C2}}}$", "gros", "west")
_lig = [["élément", "avant", "après"], ["C", "$3$", "$3$"], ["H", "$8$", "$4 \\times 2 = 8$"], ["O", "$5 \\times 2 = 10$", "$3 \\times 2 + 4 = 10$"]]
_t, _w, _b = tableau(_lig, [1.7, 1.9, 2.6], verts={(i, 2) for i in range(1, 4)})
FIGURES["c2_corrige"] = fig(_c + _t + notes(-0.1, _b - 0.1, [("mêmes éléments, nouvelles espèces :", LV), ("une transformation chimique", LV)]))
POINTS["c2"] = C2

# c3 : fusion contre combustion
E_FUS, E_COMB = 2.9e-12, 6.5e-19
_q = E_FUS / E_COMB
FIGURES["c3_corrige"] = fig(vchaine(["fusion : $2{,}9 \\times 10^{-12}$ J", f"$\\approx {_q / 1e6:.1f} \\times 10^{{6}}$ fois plus".replace(".", "{,}")],
                                    ["$\\div\\ 6{,}5 \\times 10^{-19}$ J"], larg=4.2)
                            + notes(-2.2, -1.65, [("$6{,}5 \\times 10^{-19}$ J : combustion d’un atome C", "legG"),
                                                  ("plus de quatre millions de fois plus", LV)]))
POINTS["c3"] = {"fusion": E_FUS, "combustion": E_COMB, "q": _q}

# c4 : quatre transformations
_lig = [["transformation", "nature"], ["cire qui fond", "physique"], ["$\\mathrm{2\\,Mg + O_2 \\rightarrow 2\\,MgO}$", "chimique"],
        ["$3$\\," + nota(4, 2, "He") + " $\\rightarrow$ " + nota(12, 6, "C"), "nucléaire : fusion"],
        [nota(239, 94, "Pu") + " cassé", "nucléaire : fission"]]
_t, _w, _b = tableau(_lig, [3.1, 3.3], h=0.65, verts={(i, 1) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("mêmes espèces : physique", LV), ("nouvelles espèces : chimique", LV), ("nouveaux éléments : nucléaire", LV)]))
POINTS["c4"] = {"fusion": [(4, 2), (4, 2), (4, 2)], "produit": (12, 6)}

# c5 : le programme sur trois exemples
C5 = [("fission", {"Pu"}, {"Xe", "Zr"}), ("combustion", {"C", "O"}, {"C", "O"}), ("eau qui gèle", {"H", "O"}, {"H", "O"})]
_lig = [["exemple", "avant", "après", "affiché"]]
_lig += [[n, ", ".join(sorted(a)), ", ".join(sorted(b)), "mêmes" if a == b else "nouveaux"] for n, a, b in C5]
_t, _w, _b = tableau(_lig, [2.2, 1.1, 1.15, 1.95], verts={(1, 3)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("« nouveaux éléments » : nucléaire", LV), ("« mêmes éléments » : physique ou", "legO"),
                                                        ("chimique, sans pouvoir trancher", "legO")]))
POINTS["c5"] = [(n, a == b) for n, a, b in C5]

# ====================================================================== épreuve : le générateur du rover
EPREUVE = {"Pu": (238, 94), "He": (4, 2), "forme": (234, 92), "E": 9.0e-13, "P": 2000.0, "rendement": 0.055}
_rp, _ru = rayon(238), rayon(234)


def _alpha(cor):
    s = boule(0.78, 0, 238, LOURD) + noeud(0.78, -_rp - 0.08, nota(238, 94, "Pu"), "gros", "north")
    s += fleche(1.62, 0, 2.22, 0)
    s += boule(3.0, 0, 234, FORME)
    s += noeud(3.0, -_ru - 0.08, nota(234, 92, "U") if cor else "?", "grosV" if cor else "gros", "north")
    s += noeud(3.95, 0, "$+$", "gros") + noyau(4.5, 0, 4, 2) + noeud(4.5, -0.38, nota(4, 2, "He"), "gros", "north")
    s += noeud(2.5, _rp + 0.12, "désintégration spontanée", "legN", "south")
    if cor:
        s += notes(-0.1, -1.5, [("$A$ : $238 = A + 4$, donc $A = 234$", LV), ("$Z$ : $94 = Z + 2$, donc $Z = 92$", LV), ("$Z = 92$ : l’uranium", LV)])
    else:
        s += legende_nucleons(0.6, -1.6)
    return fig(s)


FIGURES["ex_enonce"] = _alpha(False)
FIGURES["x3_corrige"] = _alpha(True)
POINTS["epreuve"] = EPREUVE

# x1 : plutonium 238 et plutonium 239
X1 = [(238, 94), (239, 94)]
_lig = [["noyau", "$Z$", "$A$", "$N$"]] + [[nota(A, Z, "Pu"), f"${Z}$", f"${A}$", f"${A - Z}$"] for A, Z in X1]
_t, _w, _b = tableau(_lig, [1.7, 1.0, 1.1, 1.2], h=0.65, verts={(1, 1), (2, 1)}, oranges={(1, 3), (2, 3)})
FIGURES["x1_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("même $Z$ : même élément, le plutonium", LV), ("$N$ différents : deux isotopes", LV)]))
POINTS["x1"] = X1

# x2 : spontanée (radioactivité) ou provoquée (fission)
_c = boule(0.78, 0, 238, LOURD) + noeud(0.78, -_rp - 0.08, nota(238, 94, "Pu"), "gros", "north")
_c += noeud(0.78, -1.45, "radioactivité :\\\\spontanée", LV, "north")
_c += particule(2.35, 0, NEUTRON, R_NUC) + fleche(2.5, 0, 3.0, 0, "flN")
_c += boule(3.82, 0, 235, LOURD) + noeud(3.82, -rayon(235) - 0.08, nota(235, 92, "U"), "gros", "north")
_c += noeud(3.82, -1.45, "fission :\\\\provoquée\\\\par un neutron", "legG", "north")
_c += notes(-0.1, -2.95, [("le générateur n’a rien à déclencher", LV)])
FIGURES["x2_corrige"] = fig(_c)

# x4 : fission de l'uranium 235 en rubidium 93 et césium 141
X4 = {"avant": [(235, 92), (1, 0)], "apres": [(93, 37), (141, 55)], "x": 2}
_l1 = nota(235, 92, "U") + " $+$ " + nota(1, 0, "n") + " $\\rightarrow$"
_l2 = nota(93, 37, "Rb") + " $+$ " + nota(141, 55, "Cs") + " $+$ " + vert("$2$") + "\\," + nota(1, 0, "n")
_c = noeud(0, 0, _l1, "gros", "west") + noeud(0.3, -0.7, _l2, "gros", "west")
_lig = [["", "avant", "après"], ["$A$", "$235 + 1 = 236$", "$93 + 141 + x$"], ["$Z$", "$92 + 0 = 92$", "$37 + 55 = 92$"]]
_t, _w, _b = tableau(_lig, [0.8, 2.4, 2.4], verts={(2, 2)})
_c += "\\begin{scope}[yshift=-1.25cm]\n" + _t + "\\end{scope}\n"
_c += notes(-0.1, _b - 1.35, [("$236 = 234 + x$, donc $x = 2$ neutrons", LV)])
FIGURES["x4_corrige"] = fig(_c)
POINTS["x4"] = X4

# x5 : désintégrations par seconde
_n5 = EPREUVE["P"] / EPREUVE["E"]
FIGURES["x5_corrige"] = fig(vchaine(["$2\\,000$ J libérés en $1$ s", f"$\\approx {_n5 / 1e15:.1f} \\times 10^{{15}}$ désintégrations".replace(".", "{,}")],
                                    ["$\\div\\ 9{,}0 \\times 10^{-13}$ J"], larg=5.0)
                            + notes(-2.5, -1.65, [("chaque seconde : plus d’un million", LV), ("de milliards de désintégrations", LV)]))
POINTS["x5"] = _n5

# x6 : chaîne énergétique du générateur
_pe = EPREUVE["P"] * EPREUVE["rendement"]
_c = boite(0, 0, "désintégrations", w=3.4) + boite(0, -1.3, "thermocouples", w=3.4)
_c += bvert(0, -2.6, f"électrique : ${_pe:.0f}$ W", 3.4)
_c += fleche(0, -0.33, 0, -0.97, "flV") + noeud(0.15, -0.65, "thermique : $2\\,000$ W", "cel", "west")
_c += fleche(0, -1.63, 0, -2.27, "flV") + noeud(0.15, -1.95, "$\\times\\ 0{,}055$", "cel", "west")
_c += fleche(1.75, -1.3, 2.35, -1.3, "flO") + noeud(2.4, -1.3, f"pertes :\\\\${EPREUVE['P'] - _pe:.0f}$ W".replace("1890", "1\\,890"), "legO", "west")
_c += notes(-1.8, -3.1, [("ni turbine, ni alternateur,", "legO"), ("ni barres de contrôle", "legO"), ("fonctionne jour et nuit, sans Soleil", LV)])
FIGURES["x6_corrige"] = fig(_c)
POINTS["x6"] = {"P_elec": _pe, "pertes": EPREUVE["P"] - _pe}

# x7 : physique, chimique ou nucléaire
X7 = [(nota(238, 94, "Pu") + " $\\rightarrow$ " + nota(234, 92, "U") + " $+$ " + nota(4, 2, "He"), "nucléaire"),
      ("$\\mathrm{Pu + O_2 \\rightarrow PuO_2}$", "chimique"), ("$\\mathrm{CO_2(s) \\rightarrow CO_2(g)}$", "physique"),
      ("$\\mathrm{2\\,CO_2 \\rightarrow 2\\,CO + O_2}$", "chimique")]
_t, _w, _b = tableau([["transformation", "nature"]] + [list(r) for r in X7], [4.3, 1.9], h=0.65, verts={(i, 1) for i in range(1, 5)})
FIGURES["x7_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("seule la désintégration modifie", LV), ("des noyaux : un nouvel élément", LV)]))
POINTS["x7"] = {"chimiques": ["Pu + O_2 \\rightarrow PuO_2", "2\\,CO_2 \\rightarrow 2\\,CO + O_2"], "natures": [n for _, n in X7]}

# x8 : déroulé du programme
_rows8 = []
_A, _Z = EPREUVE["Pu"]
NOMS = {92: "uranium", 90: "thorium", 88: "radium"}
for k in range(3):
    _A, _Z = _A - 4, _Z - 2
    _rows8.append((k + 1, _A, _Z))
_lig = [["tour", "$A$", "$Z$", "noyau"]] + [[f"${k}$", f"\\texttt{{{a}}}", f"\\texttt{{{z}}}", f"{NOMS[z]} {a}"] for k, a, z in _rows8]
_t, _w, _b = tableau(_lig, [1.0, 1.0, 1.0, 2.4], verts={(1, j) for j in range(1, 4)})
FIGURES["x8_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("à chaque tour : $A - 4$ et $Z - 2$", LV), ("trois tours : trois lignes affichées", LV),
                                                        ("électron : $A$ inchangé, $Z + 1$", LV)]))
POINTS["x8"] = {"lignes": [f"{a} {z}" for _, a, z in _rows8], "noms": [NOMS[z] for _, _, z in _rows8]}
