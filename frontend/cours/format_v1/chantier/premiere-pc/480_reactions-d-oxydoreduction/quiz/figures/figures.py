# -*- coding: utf-8 -*-
r"""Figures du quiz « Réactions d'oxydoréduction » (physique-chimie Première, notion 480).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Bécher et tube à essai repris des figures du cours (../../figures/figures.py). Formules en mode mathématique
(\cm = \ensuremath{\ce{…}}) pour que les charges négatives s'affichent « − ». Transferts d'électrons en orange,
corrigés en vert (otGreenDark) ; énoncé sans vert ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
Équations et quantités relues par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig480_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
becher, tube = _cours.becher, _cours.tube

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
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
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flE/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = f"leg,text={VD}"
LO = f"leg,text={OR}"


def f(v):
    return f"{v:.3f}"


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55, st="cel"):
    return boite(x, y, t, "otGreen!20", VD, f"{st},text={VD}", w, h)


def fleche_bas(x, y0, y1, t=None, st="petit,text=otNavy"):
    s = f"\\draw[fl] ({f(x)},{f(y0)}) -- ({f(x)},{f(y1)});\n"
    if t:
        s += noeud(x + 0.12, (y0 + y1) / 2, t, st, "west")
    return s


def chaine(etapes, w=3.4, h=0.55, pas=1.2):
    """Chaîne verticale : [(texte, vert ?, texte de la flèche suivante ou None), …]."""
    s = ""
    for k, (t, v, op) in enumerate(etapes):
        y = -pas * k
        s += bvert(w / 2, y, t, w, h) if v else boite(w / 2, y, t, w=w, h=h)
        if k < len(etapes) - 1:
            s += fleche_bas(w / 2, y - h / 2 - 0.04, y - pas + h / 2 + 0.04, op)
    return s, -pas * (len(etapes) - 1) - h / 2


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
                st = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def transfert(red, ox, ne, w=5.9):
    """Réducteur oxydé (haut) → électrons (orange) → oxydant réduit (bas, vert) ; texte des boîtes en petit."""
    s = boite(w / 2, 0, red, st="petit", w=w, h=0.6)
    s += f"\\draw[flE] ({f(w / 2)},-0.34) -- ({f(w / 2)},-1.06);\n" + noeud(w / 2 + 0.15, -0.7, ne, f"petit,text={OR}", "west")
    s += bvert(w / 2, -1.4, ox, w, h=0.6, st="petit")
    return s


def addition(lignes, bilan, w=5.4, pas=0.62, st="cel"):
    """Deux demi-équations (éventuellement multipliées), puis l'équation bilan en vert."""
    s = ""
    for k, t in enumerate(lignes):
        s += noeud(0.1, -pas * k, t, "cel", "west")
    y = -pas * len(lignes) + 0.18
    s += f"\\draw[otNavy,line width=0.6pt] (0,{f(y)}) -- ({f(w)},{f(y)});\n"
    s += bvert(w / 2, y - 0.5, bilan, w, h=0.6, st=st)
    return s, y - 0.8


def etapes_demi(lignes, w=5.6, pas=0.62):
    """Construction d'une demi-équation en milieu acide : [(étiquette, équation), …] ; dernière ligne en vert."""
    s = ""
    for k, (lab, eq) in enumerate(lignes):
        y = -pas * k
        dern = k == len(lignes) - 1
        s += noeud(0.0, y, lab, f"petit,text={VD if dern else 'otMuted'}", "west")
        s += bvert(0.95 + (w - 0.95) / 2, y, eq, w - 0.95, h=0.5, st="petit") if dern else noeud(1.0, y, eq, "petit", "west")
    return s, -pas * (len(lignes) - 1) - 0.3


def lame_dans(x, sol, metal, depot=None):
    s = becher(x, sol)
    s += f"\\filldraw[fill={metal},draw=otInk!70,line width=0.6pt] ({f(x + 0.5)},0.25) rectangle ({f(x + 0.8)},2.0);\n"
    if depot:
        s += f"\\fill[{depot}] ({f(x + 0.47)},0.25) rectangle ({f(x + 0.83)},1.1);\n"
    return s


# ====================================================================== quiz 1
# a1 : Cu cède, Ag+ capte
FIGURES["a1_corrige"] = fig(transfert(r"réducteur oxydé : $\cm{Cu = Cu^2+ + 2 e-}$", r"oxydant réduit : $\cm{Ag+ + e- = Ag}$",
                                      r"$\cm{e-}$ captés par $\cm{Ag+}$") + notes(-0.1, -1.95, [
    (r"l'oxydant capte et il est réduit", LV)]))
POINTS["a1"] = {"demi": ["Ag+ + e- = Ag", "Cu = Cu^2+ + 2 e-"]}


# a2 : atome de lithium → ion Li+
def atome(x, y, nom, n_int, n_ext, perdu=False):
    s = f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y)}) circle (0.5);\n"
    if n_ext or perdu:
        s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(x)},{f(y)}) circle (0.85);\n"
    s += f"\\filldraw[fill=otNavy!15,draw=otNavy,line width=0.6pt] ({f(x)},{f(y)}) circle (0.24);\n" + noeud(x, y, nom, "petit,text=otNavy")
    for k in range(n_int):
        s += f"\\fill[otNavy] ({f(x)},{f(y)}) ++({90 + 180 * k}:0.5) circle (0.06);\n"
    for k in range(n_ext):
        s += f"\\fill[{OR}] ({f(x)},{f(y)}) ++(20:0.85) circle (0.07);\n"
    return s


_c = atome(1.0, 0, r"$\mathrm{Li}$", 2, 1) + noeud(1.0, -1.0, "atome Li", "petit", "north")
_c += f"\\draw[fl] (2.05,0) -- (2.85,0);\n"
_c += atome(3.9, 0, r"$\mathrm{Li^+}$", 2, 0, perdu=True) + noeud(3.9, -1.0, r"ion $\cm{Li+}$", f"petit,text={VD}", "north")
_c += f"\\fill[{OR}] (5.1,0.55) circle (0.07);\n" + noeud(5.22, 0.55, r"$\cm{e-}$ cédé", f"petit,text={OR}", "west")
FIGURES["a2_corrige"] = fig(_c + notes(-0.1, -1.55, [(r"$\cm{Li = Li+ + e-}$ : le lithium est un réducteur", LV)]))
POINTS["a2"] = {"demi": "Li = Li+ + e-"}

# a3 : BrO3- / Br-
_A3 = [("Br", r"$\cm{BrO3- = Br-}$"), ("O", r"$\cm{BrO3- = Br- + 3 H2O}$"), ("H", r"$\cm{BrO3- + 6 H+ = Br- + 3 H2O}$"),
       (r"$\cm{e-}$", r"$\cm{BrO3- + 6 H+ + 6 e- = Br- + 3 H2O}$")]
_s, _b = etapes_demi(_A3)
FIGURES["a3_corrige"] = fig(_s + notes(-0.1, _b - 0.1, [(r"charges : $-1 + 6 - 6 = -1$ à gauche, $-1$ à droite", "legG")]))
POINTS["a3"] = {"demi": "BrO3- + 6 H+ + 6 e- = Br- + 3 H2O", "electrons": 6}

# a4 : quatre couples
_t, _w, _b = tableau([["couple", "électrons"], [r"$\cm{Sn^2+}/\cm{Sn}$", "$2$"], [r"$\cm{Au^3+}/\cm{Au}$", "$3$"],
                      [r"$\cm{Br2}/\cm{Br-}$", r"$2$ (et $\cm{2 Br-}$)"], [r"$\cm{Co^3+}/\cm{Co^2+}$", "$1$"]],
                     [2.4, 2.6], h=0.5, verts={(i, 1) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"électrons toujours du côté de l'oxydant", "legG")]))
POINTS["a4"] = {"demi": ["Sn^2+ + 2 e- = Sn", "Au^3+ + 3 e- = Au", "Br2 + 2 e- = 2 Br-", "Co^3+ + e- = Co^2+"], "e": [2, 3, 2, 1]}

# a5 : IO3- / I2
_A5 = [("I", r"$\cm{2 IO3- = I2}$"), ("O", r"$\cm{2 IO3- = I2 + 6 H2O}$"), ("H", r"$\cm{2 IO3- + 12 H+ = I2 + 6 H2O}$"),
       (r"$\cm{e-}$", r"$\cm{2 IO3- + 12 H+ + 10 e- = I2 + 6 H2O}$")]
_s, _b = etapes_demi(_A5)
FIGURES["a5_corrige"] = fig(_s + notes(-0.1, _b - 0.1, [(r"$\cm{6 H2O}$ apporte $12$ hydrogènes", LO),
                                                       (r"charges : $-2 + 12 - 10 = 0$ à gauche, $0$ à droite", "legG")]))
POINTS["a5"] = {"demi": "2 IO3- + 12 H+ + 10 e- = I2 + 6 H2O", "electrons": 10, "H+": 12, "H2O": 6}

# ====================================================================== quiz 2
# b1 : les électrons se simplifient (Cu + Ag+)
_s, _b = addition([r"$\cm{Cu = Cu^2+ + 2 e-}$", r"$2 \times (\cm{Ag+ + e- = Ag})$"], r"$\cm{Cu + 2 Ag+ -> Cu^2+ + 2 Ag}$", w=4.8)
FIGURES["b1_corrige"] = fig(_s + notes(-0.1, _b - 0.1, [(r"$2\,\cm{e-}$ cédés $=$ $2\,\cm{e-}$ captés :", LO),
                                                     (r"ils se simplifient, aucun électron ne reste", "legG")]))
POINTS["b1"] = {"bilan": "Cu + 2 Ag+ -> Cu^2+ + 2 Ag"}

# b2 : bilan de l'ozone
_t, _w, _b = tableau([["", "gauche", "droite"], ["O", "$3$", "$2 + 1 = 3$"], ["H", "$2$", "$2$"], ["charge", "$+2 - 2 = 0$", "$0$"]],
                     [1.4, 2.0, 2.0], h=0.5, verts={(i, j) for i in range(1, 4) for j in (1, 2)})
FIGURES["b2_corrige"] = fig(noeud(2.7, 0.3, r"$\cm{O3 + 2 H+ + 2 e- = O2 + H2O}$", "cel", "south") + _t
                            + notes(-0.1, _b - 0.12, [("éléments et charge conservés", LV)]))
POINTS["b2"] = {"demi": "O3 + 2 H+ + 2 e- = O2 + H2O"}

# b3 : argent déposé
_s, _b = chaine([(r"$0{,}127$ g de cuivre", False, r"$\div\,63{,}5$"),
                 (r"$2{,}00 \times 10^{-3}$ mol de $\cm{Cu}$", False, r"$\times\,2$ (coefficients)"),
                 (r"$4{,}00 \times 10^{-3}$ mol de $\cm{Ag}$", True, r"$\times\,107{,}9$"),
                 (r"$m \approx 0{,}432$ g d'argent", True, None)], w=3.8, pas=1.05)
FIGURES["b3_corrige"] = fig(_s)
POINTS["b3"] = {"nCu": 0.127 / 63.5, "nAg": 2 * 0.127 / 63.5, "mAg": 2 * 0.127 / 63.5 * 107.9}

# b4 : aluminium et ions argent
_s, _b = addition([r"$\cm{Al = Al^3+ + 3 e-}$", r"$3 \times (\cm{Ag+ + e- = Ag})$"], r"$\cm{Al + 3 Ag+ -> Al^3+ + 3 Ag}$", w=4.8)
FIGURES["b4_corrige"] = fig(_s + notes(-0.1, _b - 0.1, [(r"$3\,\cm{e-}$ échangés ; charges : $+3$ et $+3$", LV)]))
POINTS["b4"] = {"bilan": "Al + 3 Ag+ -> Al^3+ + 3 Ag"}

# b5 : Scheele
_s, _b = addition([r"$\cm{MnO2 + 4 H+ + 2 e- = Mn^2+ + 2 H2O}$", r"$\cm{2 Cl- = Cl2 + 2 e-}$"],
                  r"$\cm{MnO2 + 4 H+ + 2 Cl- -> Mn^2+ + Cl2 + 2 H2O}$", w=6.2, st="petit")
FIGURES["b5_corrige"] = fig(_s + notes(-0.1, _b - 0.1, [(r"déjà $2\,\cm{e-}$ de chaque côté : on additionne", "legG"),
                                                     (r"$\frac{8{,}7}{87{,}0} = 0{,}10$ mol de $\cm{MnO2}$ : au plus $0{,}10$ mol de $\cm{Cl2}$", LV)], pas=0.6))
POINTS["b5"] = {"bilan": "MnO2 + 4 H+ + 2 Cl- -> Mn^2+ + Cl2 + 2 H2O", "n": 8.7 / 87.0}

# ====================================================================== quiz 3
# c1 : tests à la soude, précipité bleu
_T = [(0.0, "blue!55", r"$\cm{Cu^2+}$", "bleu", True), (1.3, "green!45!black!70", r"$\cm{Fe^2+}$", "vert", False),
      (2.6, "orange!70!brown", r"$\cm{Fe^3+}$", "rouille", False), (3.9, "white", r"$\cm{Zn^2+}$", "blanc", False)]
_c = ""
for _x, _col, _ion, _nom, _bon in _T:
    _c += tube(_x, "otNavy!6", h=1.2, ppt=_col)
    if _nom == "blanc":
        _c += f"\\draw[otInk!50,line width=0.4pt] ({f(_x)},0.38) -- ({f(_x + 0.42)},0.38);\n"
    _c += noeud(_x + 0.21, -0.08, f"{_ion}\\\\{_nom}", f"petit,text={VD}" if _bon else "petit,text=otMuted", "north")
_c += f"\\draw[{VD},line width=1.0pt,rounded corners=3pt] (-0.25,-0.95) rectangle (0.67,2.15);\n"
FIGURES["c1_corrige"] = fig(_c + notes(-0.3, -1.15, [("précipités obtenus avec la soude", "legG")]))
POINTS["c1"] = {"bleu": "Cu^2+"}

# c2 : dichlore et fer(II)
_s, _b = chaine([(r"$0{,}050$ mol de $\cm{Fe^2+}$", False, r"$\div\,2$ ($1$ $\cm{Cl2}$ pour $2$ $\cm{Fe^2+}$)"),
                 (r"$0{,}025$ mol de $\cm{Cl2}$", True, r"$\times\,24{,}0$ L/mol"),
                 (r"$V = 0{,}60$ L", True, None)], w=3.2, pas=1.1)
FIGURES["c2_corrige"] = fig(_s)
POINTS["c2"] = {"n": 0.050 / 2, "V": 0.050 / 2 * 24.0}

# c3 : zinc dans Cu2+ / cuivre dans Zn2+
_c = lame_dans(0.0, "blue!35", "otInk!30", depot="brown!70!red") + noeud(0.65, -0.08, r"zinc dans $\cm{Cu^2+}$", "petit", "north")
_c += noeud(0.65, -0.45, "dépôt de cuivre", f"petit,text={VD}", "north")
_c += lame_dans(3.4, "otNavy!5", "brown!60!orange") + noeud(4.05, -0.08, r"cuivre dans $\cm{Zn^2+}$", "petit", "north")
_c += noeud(4.05, -0.45, "aucune réaction", f"petit,text={OR}", "north")
FIGURES["c3_corrige"] = fig(_c + notes(-0.3, -0.95, [(r"le zinc, plus réducteur, cède ses électrons", LV),
                                                     (r"au cuivre(II) ; l'inverse n'a pas lieu", LV)]))
POINTS["c3"] = {"possible": "Zn + Cu^2+ -> Zn^2+ + Cu"}

# c4 : observation → espèce
_r4 = [("précipité rouille (soude)", r"$\cm{Fe^3+}$"), ("légère détonation", r"$\cm{H2}$"),
       ("amidon bleu foncé", r"$\cm{I2}$"), ("précipité blanc (soude)", r"$\cm{Zn^2+}$")]
_c = ""
for _k, (_g, _d) in enumerate(_r4):
    _y = -0.85 * _k
    _c += boite(1.85, _y, _g, "otSky", "otNavy", "petit,text=otNavy", w=3.7, h=0.55)
    _c += f"\\draw[fl] (3.75,{f(_y)}) -- (4.2,{f(_y)});\n" + noeud(4.3, _y, _d, f"cel,text={VD}", "west")
FIGURES["c4_corrige"] = fig(_c + notes(-0.1, -0.85 * 3 - 0.45, [(r"dioxygène : il rallume une bûchette", "legG")]))
POINTS["c4"] = {"lignes": len(_r4)}

# c5 : magnésium dans l'acide
_s, _b = chaine([(r"$0{,}243$ g de $\cm{Mg}$", False, r"$\div\,24{,}3$"),
                 (r"$0{,}0100$ mol de $\cm{Mg}$", False, r"$1$ $\cm{H2}$ pour $1$ $\cm{Mg}$"),
                 (r"$0{,}0100$ mol de $\cm{H2}$", True, r"$\times\,24{,}0$"),
                 (r"$V = 0{,}240$ L", True, None)], w=3.2, pas=1.0)
_tb = tube(4.3, "otNavy!10", h=1.3)
_tb += f"\\fill[otInk!45] (4.42,0.3) rectangle (4.6,0.95);\n"
for _bx, _by in ((4.45, 1.05), (4.6, 1.15), (4.5, 1.25)):
    _tb += f"\\draw[otNavy!70,line width=0.4pt] ({f(_bx)},{f(_by)}) circle (0.04);\n"
_tb += noeud(4.51, -0.08, r"$\cm{Mg}$ dans\\l'acide", "petit", "north")
FIGURES["c5_corrige"] = fig(_s + "\\begin{scope}[yshift=-2.4cm]\n" + _tb + "\\end{scope}\n"
                            + notes(-0.1, _b - 0.12, [(r"$\cm{Mg + 2 H+ -> Mg^2+ + H2}$", LV)]))
POINTS["c5"] = {"bilan": "Mg + 2 H+ -> Mg^2+ + H2", "n": 0.243 / 24.3, "V": 0.243 / 24.3 * 24.0}

# ====================================================================== épreuve : cémentation
def paille(x, y):
    s = ""
    for k in range(5):
        s += (f"\\draw[otInk!60,line width=0.7pt] ({f(x - 0.35 + 0.05 * k)},{f(y + 0.08 * k)}) "
              f".. controls ({f(x - 0.1)},{f(y + 0.35 - 0.05 * k)}) and ({f(x + 0.1)},{f(y - 0.1 + 0.06 * k)}) .. ({f(x + 0.35 - 0.04 * k)},{f(y + 0.25 - 0.03 * k)});\n")
    return s


_c = becher(0.0, "blue!35") + paille(0.65, 0.35) + noeud(0.65, -0.08, "au début", "petit", "north")
_c += noeud(0.65, -0.45, r"bleue : $\cm{Cu^2+}$", "petit,text=otNavy", "north")
_c += f"\\draw[fl] (1.6,0.8) -- (2.6,0.8);\n" + noeud(2.1, 0.92, "heures", "petit,text=otMuted", "south")
_c += becher(2.9, "green!12") + paille(3.55, 0.35)
for _k in range(6):
    _c += f"\\fill[brown!70!red] ({f(3.25 + 0.12 * _k)},{f(0.42 + 0.07 * (_k % 2))}) circle (0.055);\n"
_c += noeud(3.55, -0.08, "après", "petit", "north") + noeud(3.55, -0.45, r"vert pâle, dépôt rouge", "petit,text=otNavy", "north")
_c += noeud(0.65, 1.95, r"$2{,}0$ L ; $0{,}050$ mol/L", "petit,text=otMuted", "south") + noeud(3.55, 1.95, "paille de fer", "petit,text=otMuted", "south")
FIGURES["ex_enonce"] = fig(_c)
POINTS["epreuve"] = {"V": 2.0, "c": 0.050, "MFe": 55.8, "MCu": 63.5}

FIGURES["x1_corrige"] = fig(transfert(r"réducteur oxydé : $\cm{Fe = Fe^2+ + 2 e-}$", r"oxydant réduit : $\cm{Cu^2+ + 2 e- = Cu}$",
                                      r"$2\,\cm{e-}$ par atome de fer") + notes(-0.1, -1.95, [(r"les ions $\cm{Cu^2+}$ sont les oxydants", LV)]))
POINTS["x1"] = {"demi": ["Cu^2+ + 2 e- = Cu", "Fe = Fe^2+ + 2 e-"]}

_c = ""
for _x, _col, _ion, _nom, _bon in [(0.0, "green!45!black!70", r"$\cm{Fe^2+}$", "vert", True), (1.6, "orange!70!brown", r"$\cm{Fe^3+}$", "rouille", False),
                                   (3.2, "blue!55", r"$\cm{Cu^2+}$", "bleu", False)]:
    _c += tube(_x, "green!8" if _bon else "otNavy!6", h=1.2, ppt=_col)
    _c += noeud(_x + 0.21, -0.08, f"{_ion}\\\\{_nom}", f"petit,text={VD}" if _bon else "petit,text=otMuted", "north")
_c += f"\\draw[{VD},line width=1.0pt,rounded corners=3pt] (-0.25,-0.95) rectangle (0.67,2.15);\n"
FIGURES["x2_corrige"] = fig(_c + notes(-0.3, -1.15, [(r"solution finale : précipité vert", LV), (r"$\cm{Fe = Fe^2+ + 2 e-}$", "legG")]))
POINTS["x2"] = {"vert": "Fe^2+"}

_s, _b = addition([r"$\cm{Cu^2+ + 2 e- = Cu}$", r"$\cm{Fe = Fe^2+ + 2 e-}$"], r"$\cm{Fe + Cu^2+ -> Fe^2+ + Cu}$", w=4.4)
FIGURES["x3_corrige"] = fig(_s + notes(-0.1, _b - 0.1, [(r"$2\,\cm{e-}$ de chaque côté : rien à multiplier", "legG")]))
POINTS["x3"] = {"bilan": "Fe + Cu^2+ -> Fe^2+ + Cu"}

_s, _b = chaine([(r"$c = 0{,}050$ mol/L", False, r"$\times\,V = 2{,}0$ L"), (r"$n = 0{,}10$ mol de $\cm{Cu^2+}$", True, None)], w=3.6)
FIGURES["x4_corrige"] = fig(_s)
POINTS["x4"] = {"n": 0.050 * 2.0}

_s, _b = chaine([(r"$0{,}10$ mol de $\cm{Cu^2+}$", False, r"$1$ $\cm{Fe}$ pour $1$ $\cm{Cu^2+}$"), (r"$0{,}10$ mol de $\cm{Fe}$", False, r"$\times\,55{,}8$"),
                 (r"$m = 5{,}58$ g de fer", True, None)], w=3.4, pas=1.1)
FIGURES["x5_corrige"] = fig(_s)
POINTS["x5"] = {"m": 0.10 * 55.8}

_s, _b = chaine([(r"$0{,}10$ mol de $\cm{Cu}$ formé", False, r"$\times\,63{,}5$"), (r"$m = 6{,}35$ g de cuivre", True, None)], w=3.6)
FIGURES["x6_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"coefficients $1$ et $1$ : pas de facteur $2$", LO)]))
POINTS["x6"] = {"m": 0.10 * 63.5}

_c = becher(0.0, "blue!35") + noeud(0.65, -0.08, r"bleu : $\cm{Cu^2+}$", "petit,text=otNavy", "north")
_c += f"\\draw[fl] (1.6,0.8) -- (2.6,0.8);\n"
_c += becher(2.9, "green!14") + noeud(3.55, -0.08, r"vert pâle : $\cm{Fe^2+}$", f"petit,text={VD}", "north")
FIGURES["x7_corrige"] = fig(_c + notes(-0.2, -0.6, [(r"$\cm{Cu^2+}$ consommés, $\cm{Fe^2+}$ formés", LV),
                                                  (r"dépôt rouge : cuivre métallique formé", "legG")]))
POINTS["x7"] = {"avant": "Cu^2+", "apres": "Fe^2+"}

# x8 : pouvoir réducteur Zn > Fe > Cu
_c = f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2.4mm]}}] (0,-1.6) -- (0,0.35);\n"
_c += noeud(-0.12, -0.6, r"plus\\réducteur", "petit,text=otNavy", "east")
for _k, _m in enumerate([r"$\cm{Zn}$", r"$\cm{Fe}$", r"$\cm{Cu}$"]):
    _c += boite(0.75, -0.65 * _k, _m, "otSky", "otNavy", "cel,text=otNavy", w=0.8, h=0.45)
_c += noeud(1.35, 0.0, r"réduit $\cm{Cu^2+}$", f"petit,text={VD}", "west")
_c += noeud(1.35, -0.65, r"réduit $\cm{Cu^2+}$ (la cémentation)", f"petit,text={VD}", "west")
_c += noeud(1.35, -1.3, r"ne réduit pas $\cm{Fe^2+}$", f"petit,text={OR}", "west")
FIGURES["x8_corrige"] = fig(_c + notes(-1.4, -1.85, [(r"à l'air : $\cm{4 Fe^2+ + O2 + 4 H+ -> 4 Fe^3+ + 2 H2O}$", "legG")]))
POINTS["x8"] = {"air": "4 Fe^2+ + O2 + 4 H+ -> 4 Fe^3+ + 2 H2O", "zinc": "Zn + Cu^2+ -> Zn^2+ + Cu"}

assert "otGreen" not in FIGURES["ex_enonce"] and "legV" not in FIGURES["ex_enonce"]
