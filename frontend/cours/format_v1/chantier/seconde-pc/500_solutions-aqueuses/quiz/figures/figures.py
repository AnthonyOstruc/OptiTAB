# -*- coding: utf-8 -*-
r"""Figures du quiz « Solutions aqueuses » (physique-chimie Seconde, notion 500).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Verrerie (bécher, fiole jaugée, pipette jaugée, balance, tube) reprise des figures du cours (../../figures/figures.py).
Valeurs calculées ici, relues par verif_quiz.py (POINTS). Énoncés sans vert ; corrigés en vert (otGreenDark) ;
largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait. Une solution plus concentrée est plus foncée.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig500_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
becher, fiole, pipette, balance, tube_c = _cours.becher, _cours.fiole, _cours.pipette, _cours.balance, _cours.tube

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
  flV/.style={otGreenDark,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"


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


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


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


def flacon(x, y, couleur, w=1.0, h=1.4, niveau=1.1):
    """Flacon à col étroit et bouchon ; liquide jusqu'à y + niveau."""
    s = f"\\fill[{couleur}] ({f(x - w / 2)},{f(y)}) rectangle ({f(x + w / 2)},{f(y + niveau)});\n"
    s += (f"\\draw[verre] ({f(x - 0.16)},{f(y + h + 0.25)}) -- ({f(x - 0.16)},{f(y + h + 0.05)}) -- ({f(x - w / 2)},{f(y + h - 0.15)}) "
          f"-- ({f(x - w / 2)},{f(y)}) -- ({f(x + w / 2)},{f(y)}) -- ({f(x + w / 2)},{f(y + h - 0.15)}) "
          f"-- ({f(x + 0.16)},{f(y + h + 0.05)}) -- ({f(x + 0.16)},{f(y + h + 0.25)});\n")
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] ({f(x - 0.21)},{f(y + h + 0.25)}) rectangle ({f(x + 0.21)},{f(y + h + 0.5)});\n"
    return s


def bouchon(x, y_haut):
    return f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] ({f(x - 0.12)},{f(y_haut)}) rectangle ({f(x + 0.12)},{f(y_haut + 0.17)});\n"


def cuivre(c):
    """Teinte d'une solution de sulfate de cuivre de c g/L (plus foncée si plus concentrée)."""
    return f"cyan!75!blue!{min(round(K_CU * c), 95)}"


def bleu_m(c):
    """Teinte d'une solution de bleu de méthylène de c mg/L."""
    return f"blue!75!cyan!{min(round(K_BM * c), 95)}"


K_CU, K_BM = 3.2, 6


def echelle(gamme, inconnu, teinte, nom_inc, pas=0.85, cor=None):
    """Tubes étalons puis tube inconnu ; cor = texte vert au-dessus de l'accolade des deux étalons qui encadrent."""
    s = ""
    for i, c in enumerate(gamme):
        s += tube_c(pas * i, 0, teinte(c), nom=f"${c}$")
    x_inc = pas * len(gamme) + 0.45
    s += tube_c(x_inc, 0, teinte(inconnu), nom=nom_inc)
    if cor:
        k = sorted(gamme + [inconnu]).index(inconnu)
        xa, xb = pas * (k - 1), pas * k
        s += f"\\draw[otGreenDark,line width=0.8pt] ({f(xa - 0.3)},1.75) -- ({f(xa - 0.3)},1.9) -- ({f(xb + 0.3)},1.9) -- ({f(xb + 0.3)},1.75);\n"
        s += noeud((xa + xb) / 2, 2.0, cor, LV, "south")
    return s, x_inc


# ====================================================================== quiz 1
# a1 : eau iodée, un solvant et deux solutés
_c = becher(0.0, 0.0, 0.95, "orange!50!brown!35", larg=1.3, haut=1.4)
_c += rappel(0.3, 0.75, 0.95, 1.2, "solvant : eau (majoritaire)", "petit,text=otNavy")
_c += rappel(0.25, 0.35, 0.95, 0.42, "solutés : diiode et\\\\iodure de potassium", f"petit,text={VD}")
FIGURES["a1_corrige"] = fig(_c + notes(-0.65, -0.25, [("l’eau iodée est la solution :", LV), ("deux solutés dissous dans l’eau", LV)]))
POINTS["a1"] = {"solutes": 2}

# a2 : V est le volume de la solution, au trait de jauge
_c = becher(0.0, 0.0, 0.75, "otNavy!10", larg=1.0, haut=1.2)
_c += noeud(0.0, -0.08, "eau versée", "petit", "north")
_c += fleche(0.65, 0.6, 1.75, 0.6) + noeud(1.2, 0.68, "$+$ soluté", "petit,text=otNavy", "south")
_c += fiole(2.5, 0.0, "otNavy!16")
_c += rappel(2.68, 1.6, 3.15, 1.75, "trait de jauge", f"petit,text={OR}")
_c += noeud(2.5, -0.08, "$V$ : volume\\\\de la solution", f"petit,text={VD}", "north")
FIGURES["a2_corrige"] = fig(_c + notes(-0.55, -1.0, [("on complète au trait après dissolution :", LV),
                                                     ("$V$ n’est pas le volume d’eau versé", "legO")]))
POINTS["a2"] = {"jauge": 1.6}

# a3 : 3,6 g dans 150,0 mL
_c = balance(0.0, 0.0, "$3{,}6$ g") + noeud(0.0, -0.08, "sulfate de\\\\magnésium", "petit", "north")
_c += fleche(1.0, 0.45, 1.85, 0.45)
_c += fiole(2.6, 0.0, "otNavy!14") + noeud(2.6, -0.08, "$150{,}0$ mL\\\\de solution", "petit", "north")
FIGURES["a3_corrige"] = fig(_c + notes(-0.9, -1.0, [("$V = 150{,}0$ mL $= 0{,}1500$ L", "legN"),
                                                    (r"$C_m = \dfrac{3{,}6}{0{,}1500} = 24$ g/L", LV)], pas=0.62))
POINTS["a3"] = {"m": 3.6, "V": 0.1500, "C": 3.6 / 0.1500}

# a4 : conversions et calculs
_lig = [["donnée", "calcul", "résultat"],
        ["$45$ mg/L", "$45 \\div 1\\,000$", "$0{,}045$ g/L"],
        ["$0{,}25$ g/mL", "$0{,}25 \\times 1\\,000$", "$250$ g/L"],
        ["$1{,}2$ g dans\\\\$200$ mL", r"$\dfrac{1{,}2}{0{,}200}$", "$6{,}0$ g/L"],
        ["$40$ mL à\\\\$15$ g/L", "$15 \\times 0{,}040$", "$0{,}60$ g"]]
_t, _w, _b = tableau(_lig, [2.0, 2.3, 1.7], h=0.85, verts={(i, 2) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("$1$ L $= 1\\,000$ mL ; $1$ g $= 1\\,000$ mg", "legG")]))
POINTS["a4"] = {"res": [45 / 1000, 0.25 * 1000, 1.2 / 0.200, 15 * 0.040]}

# a5 : nitrate de potassium, solution saturée
_c = becher(0.0, 0.0, 1.0, "otNavy!8", larg=1.4, haut=1.45, depot=True)
_c += rappel(0.3, 0.7, 0.95, 1.15, "dissous : $63{,}2$ g", f"petit,text={VD}")
_c += rappel(0.2, 0.1, 0.95, 0.32, "au fond : $16{,}8$ g", f"petit,text={VD}")
FIGURES["a5_corrige"] = fig(_c + notes(-0.75, -0.25, [
    (r"au plus $316 \times 0{,}200 = 63{,}2$ g dissous", LV),
    (r"$80 - 63{,}2 = 16{,}8$ g restent : saturée", LV),
    (r"avec $250$ mL : au plus $79{,}0$ g $< 80$ g", "legO")]))
POINTS["a5"] = {"max": 316 * 0.200, "reste": 80 - 316 * 0.200, "max250": 316 * 0.250}

# ====================================================================== quiz 2
# b1 : quatre récipients
_X = [0.0, 1.8, 3.6, 5.4]
_c = becher(_X[0], 0.0, 0.6, "otNavy!10", larg=0.9, haut=1.1)
_e = _X[1]
_c += f"\\fill[otNavy!10] ({f(_e - 0.18)},0.15) rectangle ({f(_e + 0.18)},1.2);\n"
_c += f"\\draw[verre] ({f(_e - 0.18)},1.75) -- ({f(_e - 0.18)},0.15) -- ({f(_e + 0.18)},0.15) -- ({f(_e + 0.18)},1.75);\n"
_c += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] ({f(_e - 0.36)},0) rectangle ({f(_e + 0.36)},0.15);\n"
for _k in range(6):
    _c += f"\\draw[otInk!60,line width=0.4pt] ({f(_e - 0.18)},{f(0.4 + 0.22 * _k)}) -- ({f(_e - 0.06)},{f(0.4 + 0.22 * _k)});\n"
_r = _X[2]
_c += f"\\fill[otNavy!10] ({f(_r - 0.55)},0) -- ({f(_r + 0.55)},0) -- ({f(_r + 0.346)},0.45) -- ({f(_r - 0.346)},0.45) -- cycle;\n"
_c += (f"\\draw[verre] ({f(_r - 0.12)},1.45) -- ({f(_r - 0.12)},0.95) -- ({f(_r - 0.55)},0) -- ({f(_r + 0.55)},0) "
       f"-- ({f(_r + 0.12)},0.95) -- ({f(_r + 0.12)},1.45);\n")
_c += fiole(_X[3], 0.0, "otNavy!14", r=0.45)
for _x, _n, _p, _st in zip(_X, ["bécher", "éprouvette", "erlenmeyer", "fiole jaugée"], ["imprécis", "approché", "imprécis", "précis"],
                           ["petit", "petit", "petit", f"petit,text={VD}"]):
    _c += noeud(_x, -0.08, _n, _st, "north") + noeud(_x, -0.5, _p, _st if _x == _X[3] else "petit,text=otMuted", "north")
FIGURES["b1_corrige"] = fig(_c + notes(-0.45, -1.0, [("seule la fiole jaugée donne", LV), ("un volume final précis", LV)]))
POINTS["b1"] = {"recipients": 4}

# b2 : compléter au trait (F = 5) ou ajouter 100,0 mL (F = 6)
_k = 0.045
_c = noeud(0.0, 2.3, "bon geste : $V_1 = 100{,}0$ mL, $F = 5$", LV, "south west")
_c += f"\\fill[otNavy!16] (0,1.7) rectangle ({f(20 * _k)},2.2);\n\\fill[otSky] ({f(20 * _k)},1.7) rectangle ({f(100 * _k)},2.2);\n"
_c += f"\\draw[otInk!60,line width=0.4pt] (0,1.7) rectangle ({f(100 * _k)},2.2);\n\\draw[otInk!60,line width=0.4pt] ({f(20 * _k)},1.7) -- ({f(20 * _k)},2.2);\n"
_c += noeud(10 * _k, 1.95, "$20{,}0$", "petit") + noeud(60 * _k, 1.95, "eau jusqu’au trait", "petit")
_c += noeud(0.0, 1.0, "ajouter $100{,}0$ mL : $120{,}0$ mL, $F = 6$", "legO", "south west")
_c += f"\\fill[otNavy!16] (0,0.4) rectangle ({f(20 * _k)},0.9);\n\\fill[otOrange!10] ({f(20 * _k)},0.4) rectangle ({f(120 * _k)},0.9);\n"
_c += f"\\draw[otInk!60,line width=0.4pt] (0,0.4) rectangle ({f(120 * _k)},0.9);\n\\draw[otInk!60,line width=0.4pt] ({f(20 * _k)},0.4) -- ({f(20 * _k)},0.9);\n"
_c += noeud(10 * _k, 0.65, "$20{,}0$", "petit") + noeud(70 * _k, 0.65, "eau : $100{,}0$ mL", "petit")
FIGURES["b2_corrige"] = fig(_c + notes(0.0, 0.15, [(r"$F = \dfrac{V_1}{V_0}$ : $V_1$ est le volume final", LV)]))
POINTS["b2"] = {"F": 100.0 / 20.0, "F_faux": (20.0 + 100.0) / 20.0}

# b3 : 3,0 g de chlorure de potassium pour 250,0 mL
_c = balance(0.0, 0.0, "$3{,}0$ g") + noeud(0.0, -0.08, "chlorure de\\\\potassium", "petit", "north")
_c += fleche(1.0, 0.45, 1.85, 0.45)
_c += fiole(2.6, 0.0, "otNavy!14") + noeud(2.6, -0.08, "fiole jaugée\\\\$250{,}0$ mL", "petit", "north")
FIGURES["b3_corrige"] = fig(_c + notes(-0.9, -1.0, [(r"$m = C_m \times V = 12 \times 0{,}2500$", LV), ("$m = 3{,}0$ g", LV)]))
POINTS["b3"] = {"m": 12 * 0.2500}

# b4 : les cinq étapes d'une dilution
_X = [0.0, 1.7, 3.4, 5.1]
_c = becher(_X[0], 0.0, 0.55, "otNavy!40", larg=0.9, haut=1.1)
_c += pipette(_X[1], 0.3, "otNavy!40")
_c += fiole(_X[2], 0.0, "otNavy!14", r=0.45) + fiole(_X[3], 0.0, "otNavy!14", r=0.45) + bouchon(_X[3], 1.85)
_c += fleche(0.5, 0.75, 1.5, 1.15) + fleche(1.9, 1.15, 3.05, 1.0) + fleche(3.75, 0.85, 4.75, 0.85)
for _x, _t in zip(_X, ["1. bécher", "2. pipette", "3. verser\\\\4. compléter", "5. boucher,\\\\agiter"]):
    _c += noeud(_x, -0.08, _t, f"petit,text={VD}", "north")
FIGURES["b4_corrige"] = fig(_c + notes(-0.45, -1.0, [("pipette rincée avec la solution mère ;", LV),
                                                     ("eau distillée jusqu’au trait, puis agiter", LV)]))
POINTS["b4"] = {"etapes": 5}

# b5 : pipette de 20,0 mL, fiole de 500,0 mL
_c = becher(0.0, 0.0, 0.55, "otNavy!40", larg=0.9, haut=1.1) + noeud(0.0, -0.08, "mère\\\\$7{,}5$ g/L", "petit", "north")
_c += pipette(1.5, 0.3, "otNavy!40") + noeud(1.5, 2.75, "$V_0 = 20{,}0$ mL", "petit", "south")
_c += fiole(3.1, 0.0, "otNavy!12", r=0.45) + noeud(3.1, -0.08, "fiole $500{,}0$ mL\\\\$C_1 = 0{,}30$ g/L", f"petit,text={VD}", "north")
_c += fleche(0.5, 0.75, 1.3, 1.15) + fleche(1.7, 1.15, 2.75, 1.0)
FIGURES["b5_corrige"] = fig(_c + notes(-0.55, -1.0, [
    (r"$F = \dfrac{500{,}0}{20{,}0} = 25$ ; $C_1 = \dfrac{7{,}5}{25} = 0{,}30$ g/L", LV),
    (r"$m = 7{,}5 \times 0{,}0200 = 0{,}15$ g dans la fiole", LV)], pas=0.85))
POINTS["b5"] = {"F": 500.0 / 20.0, "C1": 7.5 / 25, "m": 7.5 * 0.0200}

# ====================================================================== quiz 3
# c1 : échelle de teintes de sulfate de cuivre
_G1, _S1 = [5, 10, 15, 20, 25], 17.5
_c, _xi = echelle(_G1, _S1, cuivre, "S")
FIGURES["c1_enonce"] = fig(_c + notes(-0.3, -0.55, [("étalons en g/L ; S : solution étudiée", "legG")]))
_c, _xi = echelle(_G1, _S1, cuivre, "S", cor="teinte de S entre ces deux tubes")
FIGURES["c1_corrige"] = fig(_c + notes(-0.3, -0.55, [("étalons en g/L", "legG"), ("$15$ g/L $< C_m < 20$ g/L", LV)]))
POINTS["c1"] = {"gamme": _G1, "S": _S1, "teintes": [round(K_CU * c) for c in _G1 + [_S1]]}

# c2 : solution hors de la gamme, diluée deux fois
_S2 = 36
_c, _xi = echelle(_G1, _S2, cuivre, "S")
_c += tube_c(_xi + 1.0, 0.0, cuivre(_S2 / 2), nom="S diluée\\\\$2$ fois")
_c += f"\\draw[flV] ({f(_xi + 0.15)},1.7) to[bend left=40] ({f(_xi + 0.85)},1.7);\n" + noeud(_xi + 0.5, 1.95, "$\\div 2$", f"petit,text={VD}", "south")
FIGURES["c2_corrige"] = fig(_c + notes(-0.3, -0.95, [("S est hors de la gamme : $C_m > 25$ g/L", "legO"),
                                                     ("S diluée $2$ fois : entre $15$ et $20$ g/L,", LV),
                                                     ("donc S : entre $30$ et $40$ g/L", LV)]))
POINTS["c2"] = {"S": _S2, "dilue": _S2 / 2, "max": max(_G1)}

# c3 : courbe d'étalonnage du glucose
PENTE_GLU = 0.0004
GAMME_GLU = [(0, 1.000), (50, 1.020), (100, 1.040), (150, 1.060), (200, 1.080)]
RHO_C3, C_C3 = 1.030, 75


def courbe_glucose(lecture=False):
    corps = f"\\addplot[otNavy,line width=1.0pt,domain=0:212,samples=2] {{1+{PENTE_GLU}*x}};\n"
    for c, r_ in GAMME_GLU:
        corps += f"\\fill[otNavy] (axis cs:{c},{r_}) circle (2.1pt);\n"
    if lecture:
        corps += (f"\\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] (axis cs:0,{RHO_C3}) -- (axis cs:{C_C3},{RHO_C3}) "
                  f"-- (axis cs:{C_C3},1);\n\\fill[otGreenDark] (axis cs:{C_C3},{RHO_C3}) circle (2.3pt);\n")
    return ("\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,/pgf/number format/.cd,fixed,"
            "fixed zerofill,precision=2,use comma}, width=5.6cm, height=4.4cm, xmin=0, xmax=222, ymin=1, ymax=1.09, "
            "xtick={0,50,100,150,200}, ytick={1,1.02,1.04,1.06,1.08}, minor x tick num=1, minor y tick num=1, grid=both, "
            "minor grid style={otRule!45,line width=0.25pt}, scaled y ticks=false, "
            "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}, "
            "xlabel={$C_m$ (g/L)}, ylabel={$\\rho$ (g/mL)}]\n" + corps + "\\end{axis}\n")


FIGURES["c3_enonce"] = fig(courbe_glucose())
FIGURES["c3_corrige"] = fig(courbe_glucose(True) + notes(-0.6, -1.1, [(r"$\rho = 1{,}030$ g/mL $\rightarrow$ $C_m = 75$ g/L", LV)]))
POINTS["c3"] = {"pente": PENTE_GLU, "gamme": GAMME_GLU, "rho": RHO_C3, "C": C_C3}

# c4 : choisir la méthode
_lig = [["situation", "méthode"],
        ["colorée : bleu\\\\de méthylène", "échelle de teintes"],
        ["incolore :\\\\eau sucrée", "masse volumique,\\\\courbe d’étalonnage"],
        ["plus concentrée\\\\que les étalons", "diluer de $F$, lire,\\\\multiplier par $F$"],
        ["teinte entre\\\\deux étalons", "encadrer $C_m$"]]
_t, _w, _b = tableau(_lig, [2.8, 3.4], h=0.9, verts={(i, 1) for i in range(1, 5)}, st_corps="petit")
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("une teinte n’existe que pour une solution colorée", "legG")]))
POINTS["c4"] = {"lignes": 4}

# c5 : trois dilutions au cinquième
_V5 = [25.0]
for _ in range(3):
    _V5.append(_V5[-1] / 5)
_c = ""
for _i, (_v, _p) in enumerate(zip(_V5, [70, 34, 15, 5])):
    _x = 1.45 * _i
    _c += tube_c(_x, 0.0, f"red!65!orange!{_p}", nom=f"${fr(_v, 1)}$")
    _c += noeud(_x, -0.5, "départ" if _i == 0 else f"étape {_i}", "petit,text=otMuted", "north")
    if _i:
        _c += fleche(_x - 1.15, 0.9, _x - 0.3, 0.9) + noeud(_x - 0.725, 1.0, "$\\div 5$", "petit,text=otNavy", "south")
FIGURES["c5_corrige"] = fig(_c + notes(-0.3, -1.0, [("concentrations en g/L", "legG"),
                                                    (r"trois dilutions : $5 \times 5 \times 5 = 125$", LV),
                                                    ("$0{,}2$ g/L $= 200$ mg/L", LV)]))
POINTS["c5"] = {"valeurs": _V5}

# ====================================================================== épreuve : le bleu de méthylène de l'aquarium
_GX, _DX = [3, 6, 9, 12, 15], 10.5
_c, _xi = echelle(_GX, _DX, bleu_m, "D")
FIGURES["ex_enonce"] = fig(_c + notes(-0.3, -0.55, [("étalons en mg/L", "legG"), ("D : flacon dilué $1\\,000$ fois", "legG")]))
POINTS["epreuve"] = {"gamme": _GX, "D": _DX, "teintes": [round(K_BM * c) for c in _GX + [_DX]]}

# x1 : soluté et solvant
_c = flacon(0.0, 0.0, bleu_m(14), w=1.1, h=1.5, niveau=1.15)
_c += rappel(0.25, 0.85, 0.95, 1.3, "solvant : eau", "petit,text=otNavy")
_c += rappel(0.2, 0.4, 0.95, 0.5, "soluté : bleu de méthylène", f"petit,text={VD}")
FIGURES["x1_corrige"] = fig(_c + notes(-0.6, -0.25, [("solution aqueuse : le solvant est l’eau ;", LV),
                                                     ("le bleu de méthylène est dissous", LV)]))
POINTS["x1"] = {"solute": "bleu de méthylène"}

# x2 : 1 mL de flacon pour 10 L d'aquarium
_c = flacon(0.0, 0.0, bleu_m(14), w=0.8, h=1.1, niveau=0.85) + noeud(0.0, -0.08, "flacon : $12$ g/L", "petit", "north")
_c += fleche(0.55, 0.9, 1.75, 0.9) + noeud(1.15, 0.98, "$1$ mL", "petit,text=otNavy", "south")
_c += "\\fill[cyan!10] (1.95,0) rectangle (5.0,1.1);\n\\draw[verre] (1.95,1.35) -- (1.95,0) -- (5.0,0) -- (5.0,1.35);\n"
_c += "\\fill[otOrange!70] (3.5,0.55) ellipse (0.24 and 0.12);\n\\fill[otOrange!70] (3.72,0.55) -- (3.92,0.68) -- (3.92,0.42) -- cycle;\n"
_c += "\\fill[otInk] (3.36,0.58) circle (0.025);\n"
_c += noeud(3.475, -0.08, "aquarium : $10$ L d’eau", "petit", "north")
FIGURES["x2_corrige"] = fig(_c + notes(-0.5, -0.65, [(r"$m = 12 \times 0{,}001 = 0{,}012$ g $= 12$ mg", LV),
                                                    ("soit $1{,}2$ mg par litre d’eau d’aquarium", "legG")]))
POINTS["x2"] = {"m_mg": 12 * 0.001 * 1000, "C_aquarium": 12 / 10}

# x3 : 6,0 mg pour 200,0 mL à 30 mg/L
_c = balance(0.0, 0.0, "$6{,}0$ mg") + noeud(0.0, -0.08, "bleu de\\\\méthylène", "petit", "north")
_c += fleche(1.0, 0.45, 1.85, 0.45)
_c += fiole(2.6, 0.0, bleu_m(30)) + noeud(2.6, -0.08, "fiole jaugée\\\\$200{,}0$ mL", "petit", "north")
_c += rappel(2.78, 1.6, 3.2, 1.75, "trait de jauge", f"petit,text={OR}")
FIGURES["x3_corrige"] = fig(_c + notes(-0.9, -1.0, [(r"$m = C_m \times V = 30 \times 0{,}2000$", LV), ("$m = 6{,}0$ mg", LV)]))
POINTS["x3"] = {"m_mg": 30 * 0.2000}

# x4 : volumes à prélever pour les étalons
_E4 = [3, 6, 12, 15]
_lig = [["étalon", "facteur $F$", "$V_0$ prélevé"]]
for _e in _E4:
    _F = 30 / _e
    _lig.append([f"${_e}$ mg/L", f"${fr(_F, 1).replace('{,}0', '')}$", f"${fr(50.0 / _F, 1)}$ mL"])
_t, _w, _b = tableau(_lig, [1.9, 1.8, 2.0], h=0.62, verts={(i, 2) for i in range(1, 5)})
FIGURES["x4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [(r"$F = \dfrac{30}{C_1}$ et $V_0 = \dfrac{50{,}0}{F}$", LV)]))
POINTS["x4"] = {"V0": {e: 50.0 * e / 30 for e in _E4}}

# x5 : lecture de l'échelle
_c, _xi = echelle(_GX, _DX, bleu_m, "D", cor="teinte de D entre ces deux tubes")
FIGURES["x5_corrige"] = fig(_c + notes(-0.3, -0.55, [("étalons en mg/L", "legG"), ("$9$ mg/L $< C_D < 12$ mg/L", LV)]))
POINTS["x5"] = {"encadrement": (9, 12)}

# x6 : remonter la dilution
_c = boite(2.7, 1.65, "D : $C_D \\approx 10{,}5$ mg/L", w=3.4)
_c += f"\\draw[fl] (2.7,1.35) -- (2.7,0.6);\n" + noeud(2.82, 0.975, "$\\times 1\\,000$", "petit,text=otNavy", "west")
_c += bvert(2.7, 0.25, "flacon : $10\\,500$ mg/L $= 10{,}5$ g/L", w=5.4, h=0.6)
FIGURES["x6_corrige"] = fig(_c + notes(0.0, -0.25, [("le flacon est $1\\,000$ fois plus concentré que D", LV)]))
POINTS["x6"] = {"flacon_gL": _DX * 1000 / 1000}

# x7 : l'étiquette hors de l'encadrement
_k7, _o7 = 1.2, 8.5


def _x7(c):
    return (c - _o7) * _k7


_c = f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=1.8mm]}}] (0,0) -- ({f(_x7(13.3))},0);\n"
for _v in range(9, 14):
    _c += f"\\draw[otInk!70,line width=0.5pt] ({f(_x7(_v))},-0.07) -- ({f(_x7(_v))},0.07);\n" + noeud(_x7(_v), -0.12, f"${_v}$", "petit", "north")
_c += noeud(_x7(13.3) + 0.05, -0.12, "g/L", "petit,text=otMuted", "north west")
_c += f"\\draw[otGreenDark,line width=2.2pt] ({f(_x7(9))},0) -- ({f(_x7(12))},0);\n"
for _v in (9, 12):
    _c += f"\\filldraw[fill=white,draw=otGreenDark,line width=0.8pt] ({f(_x7(_v))},0) circle (0.075);\n"
_c += f"\\fill[otGreenDark] ({f(_x7(10.5))},0) circle (0.07);\n" + noeud(_x7(10.5), 0.2, "estimation\\\\$10{,}5$ g/L", f"petit,text={VD}", "south")
_c += f"\\fill[{OR}] ({f(_x7(12))},0.14) -- ({f(_x7(12) - 0.1)},0.32) -- ({f(_x7(12) + 0.1)},0.32) -- cycle;\n"
_c += noeud(_x7(12), 0.36, "étiquette\\\\$12$ g/L", f"petit,text={OR}", "south")
FIGURES["x7_corrige"] = fig(_c + notes(-0.2, -0.6, [("encadrement : $9$ g/L $< C < 12$ g/L", LV),
                                                    ("$12$ g/L n’y est pas : non conforme", LV)]))
POINTS["x7"] = {"intervalle": (9, 12), "etiquette": 12, "estimation": 10.5}

# x8 : verdicts du programme
_lig = [["affirmation", "justification", "verdict"],
        ["départ\\\\\\texttt{12000.0}", "$12$ g/L\\\\$= 12\\,000$ mg/L", "vraie"],
        ["quatre lignes", "trois passages", "fausse"],
        ["dernière ligne\\\\\\texttt{3 12.0}", "D si l’étiquette\\\\est juste", "vraie"],
        ["divisée par $30$", "$10 \\times 10 \\times 10$\\\\$= 1\\,000$", "fausse"],
        ["départ\\\\\\texttt{10500.0}", "affiche\\\\\\texttt{3 10.5}", "vraie"]]
_t, _w, _b = tableau(_lig, [2.4, 2.6, 1.5], h=0.88, verts={(1, 2), (3, 2), (5, 2)}, oranges={(2, 2), (4, 2)}, st_corps="petit")
FIGURES["x8_corrige"] = fig(_t)
POINTS["x8"] = [True, False, True, False, True]

for _n in ("ex_enonce", "c1_enonce", "c3_enonce"):
    assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and "flV" not in FIGURES[_n], _n
