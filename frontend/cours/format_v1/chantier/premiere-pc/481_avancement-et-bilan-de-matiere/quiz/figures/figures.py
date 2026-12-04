# -*- coding: utf-8 -*-
r"""Figures du quiz « Avancement et bilan de matière » (physique-chimie Première, notion 481).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Molécules, droites n = f(x) et montage de recueil de gaz repris des figures du cours (../../figures/figures.py) ;
tableaux d'avancement, chaînes de calcul et barres recalculés ici et relus par verif_quiz.py (POINTS).
Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig481_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
at, o2, h2o, legende_atomes, cadre = _cours.at, _cours.o2, _cours.h2o, _cours.legende_atomes, _cours.boite
droites, montage_gaz, GRAINS = _cours.droites, _cours.montage_gaz, _cours.GRAINS
C1, C2, C3 = _cours.C1, _cours.C2, _cours.C3

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  cadre/.style={draw=otInk!45,line width=0.6pt,rounded corners=4pt},
  cell/.style={draw=otInk!45,line width=0.5pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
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


def fleche_bas(x, y0, y1, t=None):
    s = f"\\draw[fl] ({f(x)},{f(y0)}) -- ({f(x)},{f(y1)});\n"
    if t:
        s += noeud(x + 0.12, (y0 + y1) / 2, t, "petit,text=otNavy", "west")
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


def tableau(lignes, larg, h=0.5, verts=(), st="cel"):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"{st},text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"{st},text=otNavy"
            else:
                stc = st
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def h2(x, y):
    return at(x - 0.09, y, 0.09, "H") + at(x + 0.09, y, 0.09, "H")


def barres(lignes, echelle, x0=1.55):
    """Barres horizontales comparées : [(étiquette, valeur, texte de la valeur, vert ?), …] ; valeur écrite après la barre."""
    s = ""
    for k, (lab, v, t, vert) in enumerate(lignes):
        y = -0.62 * k
        s += noeud(x0 - 0.12, y, lab, "cel", "east")
        if vert:
            s += f"\\fill[otGreen!35] ({f(x0)},{f(y - 0.18)}) rectangle ({f(x0 + v * echelle)},{f(y + 0.18)});\n"
            s += f"\\draw[{VD},line width=0.6pt] ({f(x0)},{f(y - 0.18)}) rectangle ({f(x0 + v * echelle)},{f(y + 0.18)});\n"
        else:
            s += f"\\fill[otNavy!12] ({f(x0)},{f(y - 0.18)}) rectangle ({f(x0 + v * echelle)},{f(y + 0.18)});\n"
            s += f"\\draw[otNavy,line width=0.6pt] ({f(x0)},{f(y - 0.18)}) rectangle ({f(x0 + v * echelle)},{f(y + 0.18)});\n"
        s += noeud(x0 + v * echelle + 0.1, y, t, f"cel,text={VD}" if vert else "cel,text=otNavy", "west")
    return s, -0.62 * (len(lignes) - 1) - 0.3


def becher(x, y, couleur="otNavy!9", nom=None, ppt=False):
    s = f"\\fill[{couleur}] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.75:.2f});\n"
    if ppt:
        for k in range(9):
            xx = x - 0.4 + 0.1 * k
            s += f"\\fill[yellow!85!orange] ({xx:.2f},{y + 0.06 + 0.03 * (k % 2):.2f}) circle (0.045);\n"
        for xx, yy in ((x - 0.25, 0.45), (x + 0.05, 0.6), (x + 0.3, 0.35), (x - 0.05, 0.3), (x + 0.2, 0.55)):
            s += f"\\fill[yellow!85!orange] ({xx:.2f},{y + yy:.2f}) circle (0.03);\n"
    s += f"\\draw[verre] ({x - 0.5:.2f},{y + 1.1:.2f}) -- ({x - 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y + 1.1:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


# ====================================================================== quiz 1
# a1 : 6 H2 + 2 O2 (molécules)
H2_INIT = [(0.55, 1.55), (1.35, 1.55), (2.15, 1.55), (0.55, 0.95), (1.35, 0.95), (2.15, 0.95)]
O2_INIT = [(3.25, 1.55), (3.25, 0.95)]
_s = cadre(0, 0.45, 3.85, 2.0, "état initial")
_s += "".join(h2(x, y) for x, y in H2_INIT) + "".join(o2(x, y) for x, y in O2_INIT)
for _k, (_el, _nom) in enumerate((("H", "hydrogène"), ("O", "oxygène"))):   # légende espacée (« hydrogène » est long)
    _s += at(0.35 + 2.45 * _k, 0.05, 0.11, _el)
    _s += noeud(0.51 + 2.45 * _k, 0.05, _nom, "legG", "west")
FIGURES["a1_enonce"] = fig(_s)

_s = cadre(0, 0, 2.85, 2.0, "avant")
_s += "".join(h2(x, y) for x, y in [(0.45, 1.55), (1.15, 1.55), (1.85, 1.55), (0.45, 0.95), (1.15, 0.95), (1.85, 0.95)])
_s += o2(2.45, 1.55) + o2(2.45, 0.95)
_s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (2.98,1.25) -- (3.48,1.25);\n"
_s += cadre(3.6, 0, 6.45, 2.0, "après")
_s += h2(4.0, 1.55) + h2(4.0, 0.95)
_s += "".join(h2o(x, y) for x, y in [(4.8, 1.6), (5.75, 1.6), (4.8, 0.95), (5.75, 0.95)])
_s += noeud(1.43, -0.08, r"$6\,\cm{H2} + 2\,\cm{O2}$", "leg", "north")
_s += noeud(5.03, -0.08, r"$4\,\cm{H2O}$ formées\\$2\,\cm{H2}$ restantes", LV, "north")
FIGURES["a1_corrige"] = fig(_s + notes(0.0, -1.0, [(r"$1\,\cm{O2}$ pour $2\,\cm{H2}$ : le dioxygène s'épuise", LV),
                                                   (r"atomes : H $12 \to 12$ ; O $4 \to 4$", "legG")], pas=0.5))
POINTS["a1"] = {"H2": len(H2_INIT), "O2": len(O2_INIT), "H2_reste": 2, "H2O": 4}

# a2 : ions spectateurs
_t, _w, _b = tableau([["ion", "rôle"], [r"$\cm{Ba^2+}$", "réactif"], [r"$\cm{SO4^2-}$", "réactif"],
                      [r"$\cm{Cl-}$", "spectateur"], [r"$\cm{Na+}$", "spectateur"]], [1.6, 2.6], verts={(3, 1), (4, 1)})
FIGURES["a2_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"spectateurs : même quantité avant et après", LV),
                                                       (r"absents de l'équation $\cm{Ba^2+ + SO4^2- -> BaSO4}$", "legG")]))
POINTS["a2"] = {"spectateurs": ["Cl-", "Na+"], "bilan": "Ba^2+ + SO4^2- -> BaSO4"}

# a3 : photosynthèse, 6x
_s, _b = chaine([(r"$x = 0{,}050$ mol", False, r"$\times\,6$ (nombre stœchiométrique)"),
                 (r"$0{,}30$ mol de $\cm{CO2}$ consommées", True, None)], w=5.4)
FIGURES["a3_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"réactif : il disparaît $a\,x$ mole", "legG")]))
POINTS["a3"] = {"n": 6 * 0.050}

# a4 : oxydation de l'ammoniac
_t, _w, _b = tableau([["espèce", "initial", "en cours"], [r"$\cm{NH3}$", r"$2{,}0$", r"$2{,}0 - 4x$"],
                      [r"$\cm{O2}$", r"$3{,}0$", r"$3{,}0 - 5x$"], [r"$\cm{NO}$", r"$0$", r"$4x$"],
                      [r"$\cm{H2O}$", r"$0$", r"$6x$"]], [1.5, 1.5, 2.1], verts={(i, 2) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"quantités en mol ; $\cm{4 NH3 + 5 O2 -> 4 NO + 6 H2O}$", "legG")]))
POINTS["a4"] = {"coef": [4, 5, 4, 6], "n0": [2.0, 3.0, 0, 0]}

# a5 : hydroxyde de cuivre, en mmol
_t, _w, _b = tableau([["", "initial", "en cours", r"$x = 1{,}0$", r"$x = 2{,}0$"],
                      [r"$\cm{Cu^2+}$", r"$3{,}0$", r"$3{,}0 - x$", r"$2{,}0$", r"$1{,}0$"],
                      [r"$\cm{HO-}$", r"$5{,}0$", r"$5{,}0 - 2x$", r"$3{,}0$", r"$1{,}0$"],
                      [r"$\cm{Cu(OH)2}$", r"$0$", r"$x$", r"$1{,}0$", r"$2{,}0$"]],
                     [1.35, 1.1, 1.55, 1.2, 1.2], verts={(1, 1), (2, 3), (3, 4)}, st="petit")
FIGURES["a5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"quantités en mmol : $\mathrm{mol\cdot L^{-1}} \times \mathrm{mL} = \mathrm{mmol}$", "legG")]))
POINTS["a5"] = {"Cu": 0.20 * 15.0, "HO": 0.50 * 10.0, "HO_x1": 0.50 * 10.0 - 2 * 1.0, "prod_x2": 2.0}

# ====================================================================== quiz 2
# b1 : aluminium 0,60 / 0,60
_s = boite(2.6, 0, r"Al : $0{,}60 - 4x = 0 \Rightarrow x = 0{,}15$", w=5.2, h=0.55)
_s += boite(2.6, -0.75, r"$\cm{O2}$ : $0{,}60 - 3x = 0 \Rightarrow x = 0{,}20$", w=5.2, h=0.55)
_s += fleche_bas(2.6, -1.07, -1.55, "plus petite valeur")
_s += bvert(2.6, -1.85, r"$x_{\max} = 0{,}15$ mol : Al limitant", 5.2, h=0.55)
FIGURES["b1_corrige"] = fig(_s + notes(-0.1, -2.25, [(r"reste : $0{,}60 - 3 \times 0{,}15 = 0{,}15$ mol de $\cm{O2}$", "legG")]))
POINTS["b1"] = {"hyp": [0.60 / 4, 0.60 / 3], "xmax": 0.15, "O2_reste": 0.60 - 3 * 0.15}

# b2 : cuivre chauffé, mélange stœchiométrique
_t, _w, _b = tableau([["espèce", "initial", "final"], [r"$\cm{Cu}$", r"$0{,}40$", r"$0$"], [r"$\cm{O2}$", r"$0{,}20$", r"$0$"],
                      [r"$\cm{CuO}$", r"$0$", r"$0{,}40$"]], [1.6, 1.6, 1.6], verts={(1, 2), (2, 2), (3, 2)})
FIGURES["b2_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"$\frac{0{,}40}{2} = \frac{0{,}20}{1} = 0{,}20$ mol : stœchiométrique", LV),
                                                       (r"quantités en mol", "legG")], pas=0.6))
POINTS["b2"] = {"hyp": [0.40 / 2, 0.20 / 1], "CuO": 2 * 0.20}

# b3 : sulfate de baryum
_s, _b = chaine([(r"$\cm{Ba^2+}$ : $2{,}5$ mmol ; $\cm{SO4^2-}$ : $2{,}0$ mmol", False, "plus petite valeur"),
                 (r"$x_{\max} = 2{,}0$ mmol ($\cm{SO4^2-}$ limitant)", True, r"$\times\,233{,}4\ \mathrm{g\cdot mol^{-1}}$"),
                 (r"$m \approx 0{,}467$ g de $\cm{BaSO4}$", True, None)], w=5.6, pas=1.15)
FIGURES["b3_corrige"] = fig(_s)
POINTS["b3"] = {"Ba": 0.10 * 25.0, "SO4": 0.20 * 10.0, "m": 2.0e-3 * 233.4}

# b4 : la méthode
_e = [r"$1$. équation ajustée", r"$2$. quantités initiales", r"$3$. tableau d'avancement",
      r"$4$. $x_{\max}$ : plus petite valeur de $\frac{n_0}{a}$", r"$5$. état final : $x$ remplacé par $x_{\max}$"]
_s, _b = chaine([(t, True, None) for t in _e], w=5.6, h=0.5, pas=0.82)
FIGURES["b4_corrige"] = fig(_s)
POINTS["b4"] = {"etapes": len(_e)}

# b5 : butane
_t, _w, _b = tableau([["espèce", "initial", "final"], [r"$\cm{C4H10}$", r"$0{,}10$", r"$0$"], [r"$\cm{O2}$", r"$0{,}78$", r"$0{,}13$"],
                      [r"$\cm{CO2}$", r"$0$", r"$0{,}40$"], [r"$\cm{H2O}$", r"$0$", r"$0{,}50$"]], [1.7, 1.6, 1.6],
                     verts={(i, 2) for i in range(1, 5)})
FIGURES["b5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"$\frac{0{,}10}{2} = 0{,}050 < \frac{0{,}78}{13} = 0{,}060$", LV),
                                                       (r"butane limitant : $x_{\max} = 0{,}050$ mol", LV)], pas=0.6))
POINTS["b5"] = {"n0": 5.8 / 58.0, "hyp": [0.10 / 2, 0.78 / 13], "final": [0, 0.78 - 13 * 0.050, 8 * 0.050, 10 * 0.050]}

# ====================================================================== quiz 3
# c1 : H2 + I2 -> 2 HI, non totale
_s, _b = barres([(r"$x_{\max}$", 1.0, r"$1{,}0$ mol", False), (r"$x_{\mathrm{f}}$", 0.78, r"$0{,}78$ mol", True)], 3.4, x0=0.9)
FIGURES["c1_corrige"] = fig(_s + notes(-0.1, _b - 0.15, [(r"$x_{\mathrm{f}} = \frac{1{,}56}{2} = 0{,}78$ mol $< x_{\max}$", LV),
                                                       (r"non totale : il reste $0{,}22$ mol de $\cm{H2}$ et de $\cm{I2}$", "legG")], pas=0.6))
POINTS["c1"] = {"xf": 1.56 / 2, "reste": 1.0 - 1.56 / 2}

# c2 : fer dans l'acide, 36 mL de dihydrogène
def _montage_tube_visible(*a):
    """montage_gaz du cours, mais le tube à dégagement est tracé APRÈS l'eau de la cuve : sa partie immergée,
    qui remonte sous l'éprouvette, reste visible (dans le cours, l'eau la recouvre)."""
    s = montage_gaz(*a)
    tube = next(l for l in s.splitlines(True) if l.startswith("\\draw[otInk!55,line width=1.6pt]"))
    s = s.replace(tube, "", 1)
    ancre = next(l for l in s.splitlines(True) if l.startswith("\\fill[otNavy!10] (3.75,0.55)"))   # eau de l'éprouvette
    return s.replace(ancre, ancre + tube, 1)


FIGURES["c2_enonce"] = _montage_tube_visible(GRAINS, r"fer + acide", r"$\cm{H2}$ : $36$ mL")
_s, _b = chaine([(r"$V = 36$ mL $= 0{,}036$ L", False, r"$\div\,24{,}0\ \mathrm{L\cdot mol^{-1}}$"),
                 (r"$n(\cm{H2}) = 1{,}5 \times 10^{-3}$ mol", False, r"$n_{\mathrm{f}}(\cm{H2}) = x_{\mathrm{f}}$"),
                 (r"$x_{\mathrm{f}} = 1{,}5$ mmol $= x_{\max}$", True, None)], w=4.6)
FIGURES["c2_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"le fer ($1{,}5$ mmol) est limitant : totale", LV)]))
POINTS["c2"] = {"n": 0.036 / 24.0}

# c3 : min(0.15, 0.2)
_s = boite(1.45, 0, r"Al : $\frac{0{,}60}{4} = 0{,}15$", w=2.9, h=0.7)
_s += boite(4.65, 0, r"$\cm{O2}$ : $\frac{0{,}60}{3} = 0{,}20$", w=2.9, h=0.7)
_s += "\\draw[fl] (1.45,-0.4) -- (2.6,-1.05);\n\\draw[fl] (4.65,-0.4) -- (3.5,-1.05);\n"
_s += bvert(3.05, -1.35, r"\texttt{min} garde $0{,}15$ : affiche \texttt{0.15}", 5.0, h=0.55)
FIGURES["c3_corrige"] = fig(_s + notes(0.0, -1.75, [(r"\texttt{max} donnerait $0{,}20$ : faux", LO)]))
POINTS["c3"] = {"min": min(0.60 / 4, 0.60 / 3), "max": max(0.60 / 4, 0.60 / 3)}

# c4 : rôle de chaque expression (nA = nB = 0,60 mol)
_t, _w, _b = tableau([["expression", "calcule"], [r"\texttt{min(nA / a, nB / b)}", r"$x_{\max} = 0{,}15$ mol"],
                      [r"\texttt{nA - a * xmax}", r"Al restant : $0$ mol"], [r"\texttt{2 * xmax}", r"$\cm{Al2O3}$ formé : $0{,}30$ mol"],
                      [r"\texttt{round(r, 2)}", r"arrondi à $0{,}01$"]], [3.2, 3.2], verts={(i, 1) for i in range(1, 5)}, st="petit")
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"ici $n_0(\cm{Al}) = n_0(\cm{O2}) = 0{,}60$ mol", "legG")]))
POINTS["c4"] = {"xmax": 0.15, "Al_reste": 0.60 - 4 * 0.15, "Al2O3": 2 * 0.15}

# c5 : N2O4 -> 2 NO2, non totale
_t, _w, _b = tableau([["", "initial", "final"], [r"$\cm{N2O4}$", r"$0{,}50$", r"$0{,}30$"], [r"$\cm{NO2}$", r"$0$", r"$0{,}40$"]],
                     [1.6, 1.6, 1.6], verts={(1, 2), (2, 2)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"$x_{\mathrm{f}} = \frac{0{,}40}{2} = 0{,}20 < x_{\max} = 0{,}50$", LV),
                                                       (r"non totale : $\cm{N2O4}$ et $\cm{NO2}$ coexistent", LV),
                                                       (r"quantités en mmol", "legG")], pas=0.6))
POINTS["c5"] = {"xmax": 0.50, "xf": 0.40 / 2, "reste": 0.50 - 0.40 / 2}

# ====================================================================== épreuve : la pluie d'or
_s = becher(0.0, 0.0, nom=r"$20{,}0$ mL\\$\cm{Pb^2+}$, $\cm{NO3-}$")
_s += "\\draw[fl] (0.75,0.75) -- (2.0,0.75);\n" + noeud(1.375, 0.85, r"$+\ 30{,}0$ mL", "petit,text=otNavy", "south")
_s += noeud(1.375, 0.65, r"$\cm{K+}$, $\cm{I-}$", "petit,text=otNavy", "north")
_s += becher(2.75, 0.0, nom=r"précipité\\jaune", ppt=True)
_s += noeud(4.0, 1.45, r"$c_1 = c_2 = 0{,}100\ \mathrm{mol\cdot L^{-1}}$", "petit,text=otMuted", "south")
FIGURES["ex_enonce"] = fig(_s)
POINTS["epreuve"] = {"V1": 20.0, "V2": 30.0, "c": 0.100, "M": 461.0, "m": 0.69}

FIGURES["x1_corrige"] = fig(bvert(1.45, 0, r"réagissent :\\$\cm{Pb^2+}$ et $\cm{I-}$", 2.9, h=0.95)
                            + boite(4.65, 0, r"spectateurs :\\$\cm{K+}$ et $\cm{NO3-}$", "otInk!6", "otMuted", "cel,text=otMuted", w=2.9, h=0.95)
                            + notes(-0.1, -0.65, [(r"$\cm{Pb^2+ + 2 I- -> PbI2}$", LV)]))
POINTS["x1"] = {"bilan": "Pb^2+ + 2 I- -> PbI2"}

_s, _b = chaine([(r"$n_0(\cm{I-}) = c_2 \times V_2$", False, r"$0{,}100 \times 30{,}0$"),
                 (r"$n_0(\cm{I-}) = 3{,}00$ mmol", True, None)], w=4.4)
FIGURES["x2_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"de même : $n_0(\cm{Pb^2+}) = 2{,}00$ mmol", "legG"),
                                                       (r"$\mathrm{mol\cdot L^{-1}} \times \mathrm{mL} = \mathrm{mmol}$", "legG")]))
POINTS["x2"] = {"I": 0.100 * 30.0, "Pb": 0.100 * 20.0}

_t, _w, _b = tableau([["", "initial", "en cours"], [r"$\cm{Pb^2+}$", r"$2{,}00$", r"$2{,}00 - x$"],
                      [r"$\cm{I-}$", r"$3{,}00$", r"$3{,}00 - 2x$"], [r"$\cm{PbI2}$", r"$0$", r"$x$"]], [1.5, 1.5, 2.1], verts={(2, 2)})
FIGURES["x3_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"quantités en mmol", "legG")]))
POINTS["x3"] = {"coef_I": 2}

FIGURES["x4_corrige"] = droites(
    [(r"$\mathrm{Pb^{2+}}$", C1, 2.00, -1), (r"$\mathrm{I^-}$", C2, 3.00, -2), (r"$\mathrm{PbI_2}$", C3, 0, 1)],
    1.5, 2.2, 3.4, "0,0.5,...,2", "0,0.5,...,3", "", hyp=[(C1, 2.00, -1, 2.0, r"$2{,}00$")],
    largeur=6.2, hauteur=4.6, ylabel=r"$n$ (mmol)", xlabel=r"$x$ (mmol)",
    extra=(r"\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] (axis cs:1.5,0) -- (axis cs:1.5,3.3);" "\n"
           r"\node[legV,anchor=north east,fill=white,inner sep=1pt,xshift=-3pt] at (axis cs:1.5,3.3) {$x_{\max} = 1{,}50$};" "\n"))
TOLERE["x4_corrige"] = "légende pgfplots sur fond blanc opaque : la grille passe dessous, masquée (vérifié à l'œil)"
POINTS["x4"] = {"hyp": [2.00 / 1, 3.00 / 2], "xmax": 1.5, "Pb_reste": 2.00 - 1.5}

_s, _b = chaine([(r"$1{,}50 \times 10^{-3}$ mol de $\cm{PbI2}$", False, r"$\times\,461{,}0\ \mathrm{g\cdot mol^{-1}}$"),
                 (r"$m \approx 0{,}692$ g", True, None)], w=4.4)
FIGURES["x5_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"limité par les ions iodure", "legG")]))
POINTS["x5"] = {"m": 1.50e-3 * 461.0}

_s, _b = barres([("attendue", 0.692, r"$0{,}692$ g", False), ("pesée", 0.69, r"$0{,}69$ g", True)], 4.6, x0=1.45)
FIGURES["x6_corrige"] = fig(_s + notes(-0.1, _b - 0.15, [(r"$x_{\mathrm{f}} = \frac{0{,}69}{461{,}0} \approx 1{,}50$ mmol $= x_{\max}$", LV),
                                                       (r"le réactif limitant a disparu : totale", LV)], pas=0.62))
POINTS["x6"] = {"xf": 0.69 / 461.0}

_s, _b = chaine([(r"$n_0(\cm{Pb^2+}) = 2{,}00$ mmol", False, r"$\times\,2$ (2 $\cm{I-}$ pour 1 $\cm{Pb^2+}$)"),
                 (r"$n(\cm{I-}) = 4{,}00$ mmol", False, r"$\div\,0{,}100\ \mathrm{mol\cdot L^{-1}}$"),
                 (r"$V = 40{,}0$ mL", True, None)], w=3.8, pas=1.1)
FIGURES["x7_corrige"] = fig(_s)
POINTS["x7"] = {"V": 2 * 2.00 / 0.100}

_s = "\\fill[otInk!6] (0,0) rectangle (5.4,0.7);\n\\draw[otInk!45,line width=0.6pt] (0,0) rectangle (5.4,0.7);\n"
_s += noeud(0.08, 0.92, "affichage", "petit,text=otMuted", "west")
_VALS = [(0.9, "1.5", r"$x_{\max}$"), (2.7, "0.5", r"$\cm{Pb^2+}$\\restant"), (4.5, "0.0", r"$\cm{I-}$\\restant")]
for _x, _v, _lab in _VALS:
    _s += noeud(_x, 0.35, rf"\texttt{{{_v}}}", "cel")
    _s += f"\\draw[{VD},line width=0.7pt,-{{Stealth[length=1.8mm]}}] ({f(_x)},-0.55) -- ({f(_x)},-0.06);\n"
    _s += noeud(_x, -0.6, _lab, f"petit,text={VD}", "north")
FIGURES["x8_corrige"] = fig(_s + notes(-0.1, -1.45, [(r"avec \texttt{max} : $3{,}00 - 2 \times 2{,}0 = -1{,}0$ : impossible", LO),
                                                   (r"\texttt{n2 = 4.00} : $\frac{4{,}00}{2} = \frac{2{,}00}{1}$ : stœchiométrique", LV)], pas=0.6))
POINTS["x8"] = {"affiche": [1.5, 0.5, 0.0]}

for _n, _src in FIGURES.items():
    if _n.endswith("_enonce"):
        assert "otGreen" not in _src and "legV" not in _src and "VD" not in _src, _n
