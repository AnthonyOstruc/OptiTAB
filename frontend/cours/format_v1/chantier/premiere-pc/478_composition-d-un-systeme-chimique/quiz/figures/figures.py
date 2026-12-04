# -*- coding: utf-8 -*-
r"""Figures du quiz « Composition d'un système chimique » (physique-chimie Première, notion 478).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Verrerie (fiole jaugée, bécher, pipette jaugée) reprise des figures du cours (../../figures/figures.py).
Chaînes de calcul, tableaux de masses molaires, gaz à volume égal, dissolution en quatre temps, dissociation
des solides ioniques, dilution, barres masse / quantité, mélange gazeux, verrerie précise ou approximative.
Valeurs calculées ici, relues par verif_quiz.py (POINTS). Énoncé sans vert ; corrigés en vert (otGreenDark) ;
largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig478_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fiole, becher, pipette = _cours.fiole, _cours.becher, _cours.pipette

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\colorlet{sol}{otNavy!22}
\colorlet{solpale}{otNavy!9}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  verre/.style={otInk!70,line width=0.8pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = f"leg,text={VD}"
LO = f"leg,text={OR}"
G = r"\ \mathrm{g\cdot mol^{-1}}"


def f(v):
    return f"{v:.3f}"


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def rect(x0, y0, x1, y1, cont="otNavy", rem="white", lw=0.6, extra=""):
    return f"\\draw[{cont},fill={rem},line width={lw}pt{extra}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"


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


def fleche(x0, x1, y, t=None, sous=None):
    s = f"\\draw[fl] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"
    if t:
        s += noeud((x0 + x1) / 2, y + 0.1, t, "petit,text=otNavy", "south")
    if sous:
        s += noeud((x0 + x1) / 2, y - 0.1, sous, "petit,text=otMuted", "north")
    return s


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
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def cartes(items, w=6.0, h=0.95, pas=1.07):
    s = ""
    for k, (titre, ligne, st) in enumerate(items):
        y0 = -pas * k
        s += f"\\draw[otRule,fill=otSky!60,line width=0.6pt,rounded corners=3pt] (0,{f(y0)}) rectangle ({f(w)},{f(y0 - h)});\n"
        s += noeud(0.12, y0 - 0.05, titre, "legN", "north west") + noeud(0.12, y0 - 0.47, ligne, st, "north west")
    return s


def fr(v, nd=3):
    """Écriture française à nd décimales : fr(0.15, 2) → 0{,}15."""
    return f"{v:.{nd}f}".replace(".", "{,}")


def balance(x, y, affiche=None):
    s = f"\\filldraw[fill=otRule!70,draw=otInk!70,line width=0.7pt] ({f(x - 0.7)},{f(y)}) rectangle ({f(x + 0.7)},{f(y + 0.35)});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({f(x - 0.4)},{f(y + 0.35)}) -- ({f(x - 0.3)},{f(y + 0.5)}) -- ({f(x + 0.3)},{f(y + 0.5)}) -- ({f(x + 0.4)},{f(y + 0.35)});\n"
    s += f"\\fill[violet!55] ({f(x - 0.1)},{f(y + 0.43)}) ellipse (0.13 and 0.05);\n"
    if affiche:
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({f(x - 0.55)},{f(y + 0.04)}) rectangle ({f(x + 0.55)},{f(y + 0.31)});\n"
        s += noeud(x, y + 0.175, affiche, f"petit,text={VD}")
    return s


# ====================================================================== quiz 1
# a1 : 3,01 × 10^23 atomes ÷ N_A = 0,500 mol
_c = boite(1.5, 0, r"$3{,}01 \times 10^{23}$ atomes", w=3.0) + fleche(3.05, 3.9, 0, r"$\div N_{\mathrm{A}}$")
_c += bvert(4.75, 0, r"$0{,}500\ \mathrm{mol}$", 1.6)
FIGURES["a1_corrige"] = fig(_c + notes(-0.1, -0.5, [
    (r"$n = \frac{3{,}01 \times 10^{23}}{6{,}02 \times 10^{23}} = 0{,}500\ \mathrm{mol}$", LV),
    (r"un demi-paquet d'Avogadro", "legG")], pas=0.62))
POINTS["a1"] = {"N": 3.01e23, "NA": 6.02e23, "n": 3.01e23 / 6.02e23}

# a2 : n en mol, N sans unité
FIGURES["a2_corrige"] = fig(cartes([
    (r"Quantité de matière $n$", r"en $\mathrm{mol}$ : nombre de paquets", LV),
    (r"Nombre d'entités $N$", r"sans unité : on compte un par un", LV),
    ("Lien", r"$N = n \times N_{\mathrm{A}}$, $N_{\mathrm{A}}$ en $\mathrm{mol^{-1}}$", "legN")]))
POINTS["a2"] = {"cartes": 3}

# a3 : urée CO(NH2)2
_a3 = [("C", 1, 12.0), ("O", 1, 16.0), ("N", 2, 14.0), ("H", 4, 1.0)]
_lig = [["élément", "nombre", "$M$", "produit"]]
for el, nb, m in _a3:
    _lig.append([f"\\ce{{{el}}}", f"${nb}$", f"${fr(m, 1)}$", f"${fr(nb * m, 1)}$"])
_M3 = sum(nb * m for _, nb, m in _a3)
_lig.append(["", "", "total", f"${fr(_M3, 1)}$"])
_t, _w, _b = tableau(_lig, [1.7, 1.65, 1.2, 1.55], h=0.46, verts={(5, 3)})
FIGURES["a3_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [
    (r"$\ce{(NH2)2}$ : $2$ atomes N et $4$ atomes H", "legG"),
    (rf"$M = {fr(_M3, 1)}{G}$", LV)]))
POINTS["a3"] = {"atomes": {el: nb for el, nb, _ in _a3}, "M": _M3}

# a4 : quatre échantillons
_a4 = [(r"\ce{H2O}", "27", 27, 18.0, "1{,}5"), (r"\ce{CO2}", "4{,}4", 4.4, 44.0, "0{,}10"),
       (r"\ce{CH4}", "0{,}80", 0.80, 16.0, "0{,}050"), (r"\ce{Na}", "4{,}6", 4.6, 23.0, "0{,}20")]
_lig = [["espèce", r"$m$ (g)", r"$M$", r"$n$ (mol)"]]
for e, ms, m, M, ns in _a4:
    assert abs(m / M - float(ns.replace("{,}", "."))) < 1e-12, e
    _lig.append([e, f"${ms}$", f"${fr(M, 1)}$", f"${ns}$"])
_t, _w, _b = tableau(_lig, [1.4, 1.2, 1.2, 1.5], h=0.46, verts={(i, 3) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [
    (r"$n = \frac{m}{M}$, avec $m$ en grammes", LV)], pas=0.6))
POINTS["a4"] = {"n": [m / M for _, _, m, M, _ in _a4]}

# a5 : trois rappels
FIGURES["a5_corrige"] = fig(cartes([
    ("Ion : électrons négligeables", r"$M(\ce{Na+}) = M(\ce{Na}) = 23{,}0" + G + "$", LV),
    ("Unités", r"$400\ \mathrm{mg} = 0{,}400\ \mathrm{g}$ avant $n = m/M$", LV),
    ("Indices", r"$M(\ce{H2}) = 2 \times 1{,}0 = 2{,}0" + G + "$", LV)], w=6.2))
POINTS["a5"] = {"MCaOH2": 40.1 + 2 * 17.0, "MH2": 2.0}

# ====================================================================== quiz 2
# b1 : 3,6 L ÷ 24,0 = 0,15 mol
_c = boite(0.65, 0, r"$3{,}6\ \mathrm{L}$", w=1.3) + fleche(1.35, 2.95, 0, r"$\div 24{,}0$", r"$\mathrm{L\cdot mol^{-1}}$")
_c += bvert(3.75, 0, r"$0{,}15\ \mathrm{mol}$", 1.5)
FIGURES["b1_corrige"] = fig(_c + notes(-0.1, -0.6, [
    (r"$n = \frac{V}{V_{\mathrm{m}}} = \frac{3{,}6}{24{,}0} = 0{,}15\ \mathrm{mol}$", LV),
    (r"$V_{\mathrm{m}} = 24{,}0$ à $20\ ^\circ\mathrm{C}$ ; $22{,}4$ à $0\ ^\circ\mathrm{C}$", "legG")], pas=0.62))
POINTS["b1"] = {"n": 3.6 / 24.0}

# b2 : 1,0 L de H2 et 1,0 L de CO2 : autant de molécules
_pos = [(0.4, 0.35), (1.1, 0.3), (1.8, 0.4), (0.35, 1.0), (1.05, 0.95), (1.75, 1.05), (0.45, 1.6), (1.15, 1.65), (1.8, 1.55)]
_c = ""
for _x0, _nom in ((0.0, r"$1{,}0\ \mathrm{L}$ de \ce{H2}"), (3.0, r"$1{,}0\ \mathrm{L}$ de \ce{CO2}")):
    _c += rect(_x0, 0, _x0 + 2.2, 1.95, "otNavy", "otNavy!5", 0.7)
    _c += noeud(_x0 + 1.1, -0.08, _nom, "cel,text=otNavy", "north")
    for (_px, _py) in _pos:
        if _x0 == 0.0:
            _c += f"\\fill[otNavy!70] ({f(_x0 + _px - 0.06)},{f(_py)}) circle (0.06) ({f(_x0 + _px + 0.06)},{f(_py)}) circle (0.06);\n"
        else:
            _c += (f"\\fill[otOrange!70!black] ({f(_x0 + _px - 0.14)},{f(_py)}) circle (0.075) ({f(_x0 + _px + 0.14)},{f(_py)}) circle (0.075);\n"
                   f"\\fill[otInk!80] ({f(_x0 + _px)},{f(_py)}) circle (0.08);\n")
FIGURES["b2_corrige"] = fig(_c + notes(-0.1, -0.55, [
    (r"même $V$, même $T$, même $P$ : même nombre", LV),
    (r"de molécules ($9$ de chaque sur le schéma)", LV)]))
POINTS["b2"] = {"molecules": len(_pos)}

# b3 : 3,00 g → 7,50 × 10^-2 mol → 0,300 mol/L, fiole de 250,0 mL
_c = boite(1.4, 0, r"$m = 3{,}00\ \mathrm{g}$", w=2.8)
_c += fleche_bas(1.4, -0.32, -0.88, r"$\div\,40{,}0$")
_c += boite(1.4, -1.2, r"$n = 7{,}50 \times 10^{-2}\ \mathrm{mol}$", w=2.8)
_c += fleche_bas(1.4, -1.52, -2.08, r"$\div\,0{,}2500\ \mathrm{L}$")
_c += bvert(1.4, -2.4, r"$c = 0{,}300\ \mathrm{mol\cdot L^{-1}}$", 2.8)
_c += fiole(4.6, -2.45, nom=r"$250{,}0\ \mathrm{mL}$", h_liq=1.85)
FIGURES["b3_corrige"] = fig(_c + notes(-0.1, -3.05, [(r"volume en litres : $250{,}0\ \mathrm{mL} = 0{,}2500\ \mathrm{L}$", "legG")]))
POINTS["b3"] = {"n": 3.00 / 40.0, "c": 3.00 / 40.0 / 0.2500}

# b4 : dissolution en quatre temps (2 × 2)
_c = balance(0.9, 0.3) + noeud(0.9, 0.2, r"$1$. peser", f"petit,text={VD}", "north")
_c += fiole(3.4, 0.1, h_liq=0.12) + "\\draw[verre] (3.05,2.85) -- (3.32,2.45) (3.75,2.85) -- (3.48,2.45);\n"
_c += noeud(3.4, 0.05, r"$2$. introduire\\et rincer", f"petit,text={VD}", "north")
_c += fiole(0.9, -3.2, h_liq=1.3) + noeud(0.9, -3.25, r"$3$. dissoudre\\(aux trois quarts)", f"petit,text={VD}", "north")
_c += fiole(3.4, -3.2, h_liq=1.85) + noeud(3.4, -3.25, r"$4$. compléter\\au trait", f"petit,text={VD}", "north")
_c += f"\\draw[otMuted,line width=0.4pt] (3.65,-1.35) -- (4.0,-1.35);\n" + noeud(4.05, -1.35, "trait de jauge", f"petit,text={OR}", "west")
FIGURES["b4_corrige"] = fig(_c + notes(-0.4, -4.1, [(r"avant tout : calculer $m = c \times V \times M$", "legG")]))
POINTS["b4"] = {"etapes": 4}

# b5 : Na2SO4 → 2 Na+ + SO4^2-
_c = boite(2.7, 0, r"\cm{Na2SO4} : $0{,}050\ \mathrm{mol\cdot L^{-1}}$", w=4.2)
_c += f"\\draw[fl] (2.1,-0.31) -- (1.45,-0.93);\n\\draw[fl] (3.3,-0.31) -- (3.95,-0.93);\n"
_c += bvert(1.35, -1.23, r"\cm{Na+} : $0{,}10$", 2.5)
_c += bvert(4.1, -1.23, r"\cm{SO4^{2-}} : $0{,}050$", 2.5)
FIGURES["b5_corrige"] = fig(_c + notes(-0.1, -1.7, [
    (r"\cm{Na2SO4 -> 2 Na+ + SO4^{2-}} (en $\mathrm{mol\cdot L^{-1}}$)", "legG"),
    (r"$M = 142{,}1" + G + r"$ ; $t = c \times M \approx 7{,}1\ \mathrm{g\cdot L^{-1}}$", LV)]))
POINTS["b5"] = {"Na": 2 * 0.050, "SO4": 0.050, "M": 2 * 23.0 + 32.1 + 4 * 16.0}

# ====================================================================== quiz 3
# c1 : diluer 25 fois vers 250,0 mL : V0 = 10,0 mL


def dilution(v0, v1, cor=True, nom0="solution mère", pip=None):
    s = becher(0.0, 0.0, nom=nom0) + pipette(2.0, 0.3)
    s += noeud(2.0, 2.95, pip if pip else rf"$V_0 = {v0}\ \mathrm{{mL}}$", f"petit,text={VD}" if cor else "petit,text=otNavy", "south")
    s += "\\draw[fl] (0.6,0.9) -- (1.75,1.15);\n\\draw[fl] (2.25,1.15) -- (3.35,0.95);\n"
    s += fiole(4.0, 0.0, nom=rf"$V_1 = {v1}\ \mathrm{{mL}}$")
    return s


FIGURES["c1_corrige"] = fig(dilution("10{,}0", "250{,}0") + notes(-0.6, -0.75, [
    (r"$V_0 = \frac{V_1}{F} = \frac{250{,}0}{25} = 10{,}0\ \mathrm{mL}$", LV),
    (r"pipette jaugée, puis fiole jaugée", "legG")], pas=0.62))
POINTS["c1"] = {"V0": 250.0 / 25}

# c2 : c0 V0 = c1 V1
_c = boite(2.3, 0, r"$n = c_0V_0 = 0{,}80 \times 5{,}0 \times 10^{-3}$", w=4.6)
_c += fleche_bas(2.3, -0.32, -0.88)
_c += boite(2.3, -1.2, r"$n = 4{,}0 \times 10^{-3}\ \mathrm{mol}$", w=4.6)
_c += fleche_bas(2.3, -1.52, -2.08, r"$\div\,V_1 = 0{,}2000\ \mathrm{L}$")
_c += bvert(2.3, -2.4, r"$c_1 = 0{,}020\ \mathrm{mol\cdot L^{-1}}$", 4.6)
FIGURES["c2_corrige"] = fig(_c + notes(-0.1, -2.85, [
    (r"le soluté prélevé se retrouve dans la fiole", "legG"),
    (r"facteur de dilution : $\frac{200{,}0}{5{,}0} = 40$", LV)], pas=0.55))
POINTS["c2"] = {"n": 0.80 * 5.0e-3, "c1": 0.80 * 5.0 / 200.0}

# c3 : mêmes masses, quantités différentes
_nFe, _nS = 5.0 / 55.8, 5.0 / 32.1
_c = ""
for _k, (_x, _h, _t, _vert) in enumerate([(0.15, 5.0 * 0.3, r"$5{,}0$ g", False), (1.25, 5.0 * 0.3, r"$5{,}0$ g", False),
                                         (3.2, _nFe * 10, rf"${fr(_nFe, 3)}$", True), (4.0, _nS * 10, rf"${fr(_nS, 2)}$", True)]):
    _c += rect(_x, 0, _x + 0.6, _h, VD if _vert else "otNavy", "otGreen!30" if _vert else "otNavy!16")
    _c += noeud(_x + 0.3, _h + 0.06, _t, f"petit,text={VD}" if _vert else "petit,text=otNavy", "south")
    _c += noeud(_x + 0.3, -0.08, r"\ce{Fe}" if _k % 2 == 0 else r"\ce{S}", "petit", "north")
_c += "\\draw[otInk,line width=0.6pt] (0,0) -- (2.0,0);\n\\draw[otInk,line width=0.6pt] (2.9,0) -- (4.9,0);\n"
_c += noeud(1.0, -0.5, "masse", "petit,text=otMuted", "north") + noeud(3.95, -0.5, "quantité (mol)", "petit,text=otMuted", "north")
FIGURES["c3_corrige"] = fig(_c + notes(-0.1, -0.95, [
    (r"$\frac{5{,}0}{55{,}8} \approx 0{,}090$ ; $\frac{5{,}0}{32{,}1} \approx 0{,}16\ \mathrm{mol}$", LV),
    (r"mêmes masses, pas mêmes quantités", "legG")], pas=0.62))
POINTS["c3"] = {"nFe": _nFe, "nS": _nS}

# c4 : état → relation
_r4 = [("solide pesé", r"$n = \frac{m}{M}$"), ("liquide (éprouvette)", r"$n = \frac{\rho V}{M}$"),
       ("gaz recueilli", r"$n = \frac{V}{V_{\mathrm{m}}}$"), ("soluté", r"$n = c \times V$")]
_c = ""
for _k, (_g, _d) in enumerate(_r4):
    _y = -0.82 * _k
    _c += boite(1.75, _y, _g, "otSky", "otNavy", "cel,text=otNavy", w=3.5, h=0.55)
    _c += f"\\draw[fl] (3.55,{f(_y)}) -- (4.0,{f(_y)});\n" + noeud(4.1, _y, _d, f"cel,text={VD}", "west")
FIGURES["c4_corrige"] = fig(_c + notes(-0.1, -0.82 * 3 - 0.45, [(r"$V_{\mathrm{m}}$ : seulement pour les gaz", LO)]))
POINTS["c4"] = {"lignes": len(_r4)}

# c5 : 4,8 L, 25 % CO2 / 75 % N2 ; en masse 34 % / 66 %
_ntot = 4.8 / 24.0
_nC, _nN = 0.25 * _ntot, 0.75 * _ntot
_mC, _mN = _nC * 44.0, _nN * 28.0
_W = 5.4
_c = rect(0, 0, 0.25 * _W, 0.5, "otNavy", "otNavy!25") + rect(0.25 * _W, 0, _W, 0.5, "otNavy", "otNavy!8")
_c += noeud(0.125 * _W, 0.25, r"\ce{CO2}", "petit,text=otNavy") + noeud(0.625 * _W, 0.25, r"\ce{N2} : $75\ \%$", "petit,text=otNavy")
_c += noeud(-0.08, 0.25, "volume", "petit,text=otMuted", "east")
_pm = _mC / (_mC + _mN)
_c += rect(0, -0.8, _pm * _W, -0.3, VD, "otGreen!30") + rect(_pm * _W, -0.8, _W, -0.3, VD, "otGreen!10")
_c += noeud(_pm * _W / 2, -0.55, rf"${fr(_mC, 1)}$ g", f"petit,text={VD}") + noeud((_pm + 1) * _W / 2, -0.55, rf"${fr(_mN, 1)}$ g", f"petit,text={VD}")
_c += noeud(-0.08, -0.55, "masse", "petit,text=otMuted", "east")
_c += noeud(0.125 * _W, 0.58, r"$25\ \%$", "petit,text=otNavy", "south") + noeud(_pm * _W / 2, -0.88, r"$34\ \%$", f"petit,text={VD}", "north")
FIGURES["c5_corrige"] = fig(_c + notes(-1.0, -1.35, [
    (r"$n = \frac{4{,}8}{24{,}0} = 0{,}20$ ; $n(\ce{CO2}) = 0{,}050\ \mathrm{mol}$", LV),
    (r"en masse : $\frac{2{,}2}{2{,}2 + 4{,}2} \approx 34\ \%$, pas $25\ \%$", LO)], pas=0.62))
POINTS["c5"] = {"ntot": _ntot, "nCO2": _nC, "nN2": _nN, "mCO2": _mC, "mN2": _mN}

# ====================================================================== épreuve : permanganate
_c = fiole(0.0, 0.0, couleur="violet!35", nom=r"$S_0$ : $500{,}0\ \mathrm{mL}$\\$c_0$")
_c += pipette(2.0, 0.3) + noeud(2.0, 2.95, r"$V_0$ ?", "petit,text=otNavy", "south")
_c += "\\draw[fl] (0.6,1.0) -- (1.75,1.15);\n\\draw[fl] (2.25,1.15) -- (3.35,0.95);\n"
_c += fiole(4.0, 0.0, couleur="violet!8", nom=r"$S_1$ : $100{,}0\ \mathrm{mL}$\\$c_1$")
FIGURES["ex_enonce"] = fig(_c)
POINTS["epreuve"] = {"M": {"K": 39.1, "Mn": 54.9, "O": 16.0}, "c0": 2.00e-2, "V": 0.5000, "c1": 5.00e-4, "V1": 0.1000}

# x1 : M(KMnO4)
_x1 = [("K", 1, 39.1), ("Mn", 1, 54.9), ("O", 4, 16.0)]
_lig = [["élément", "nombre", "$M$", "produit"]]
for el, nb, m in _x1:
    _lig.append([f"\\ce{{{el}}}", f"${nb}$", f"${fr(m, 1)}$", f"${fr(nb * m, 1)}$"])
_MK = sum(nb * m for _, nb, m in _x1)
_lig.append(["", "", "total", f"${fr(_MK, 1)}$"])
_t, _w, _b = tableau(_lig, [1.7, 1.65, 1.2, 1.55], h=0.46, verts={(4, 3)})
FIGURES["x1_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(rf"$M(\ce{{KMnO4}}) = {fr(_MK, 1)}{G}$", LV)]))
POINTS["x1"] = {"M": _MK}

# x2 : n = c0 × V
_c = boite(2.2, 0, r"$V = 500{,}0\ \mathrm{mL} = 0{,}5000\ \mathrm{L}$", w=4.4)
_c += fleche_bas(2.2, -0.32, -0.88, r"$\times\,c_0$")
_c += boite(2.2, -1.2, r"$n = 2{,}00 \times 10^{-2} \times 0{,}5000$", w=4.4)
_c += fleche_bas(2.2, -1.52, -2.08)
_c += bvert(2.2, -2.4, r"$n = 1{,}00 \times 10^{-2}\ \mathrm{mol}$", 4.4)
FIGURES["x2_corrige"] = fig(_c)
POINTS["x2"] = {"n": 2.00e-2 * 0.5000}

# x3 : m = n × M, balance
_c = boite(1.35, 0, r"$1{,}00 \times 10^{-2}$ mol", w=2.7) + fleche(2.75, 3.6, 0, r"$\times\,158{,}0$")
_c += bvert(4.2, 0, r"$1{,}58\ \mathrm{g}$", 1.1)
_c += balance(5.55, -0.25, r"$1{,}58$ g")
FIGURES["x3_corrige"] = fig(_c + notes(-0.1, -0.6, [(r"$m = n \times M = 1{,}00 \times 10^{-2} \times 158{,}0 = 1{,}58\ \mathrm{g}$", LV)]))
POINTS["x3"] = {"m": 1.00e-2 * 158.0}

# x4 : verrerie précise ou approximative


def eprouvette(x, y):
    s = f"\\fill[solpale] ({f(x - 0.22)},{f(y + 0.15)}) rectangle ({f(x + 0.22)},{f(y + 1.6)});\n"
    s += f"\\draw[verre] ({f(x - 0.22)},{f(y + 2.2)}) -- ({f(x - 0.22)},{f(y + 0.15)}) -- ({f(x + 0.22)},{f(y + 0.15)}) -- ({f(x + 0.22)},{f(y + 2.2)});\n"
    s += f"\\draw[verre] ({f(x - 0.45)},{f(y)}) -- ({f(x + 0.45)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.15)}) -- ({f(x - 0.3)},{f(y + 0.15)}) -- cycle;\n"
    for k in range(1, 7):
        yy = y + 0.15 + 0.28 * k
        s += f"\\draw[otInk!60,line width=0.4pt] ({f(x - 0.22)},{f(yy)}) -- ({f(x - 0.08)},{f(yy)});\n"
    return s


_c = fiole(0.75, 0.0) + noeud(0.75, -0.08, "fiole jaugée", f"petit,text={VD}", "north") + noeud(0.75, -0.45, r"précise", f"petit,text={VD}", "north")
_c += eprouvette(3.0, 0.0) + noeud(3.0, -0.08, "éprouvette", f"petit,text={OR}", "north") + noeud(3.0, -0.45, "peu précise", f"petit,text={OR}", "north")
_c += becher(5.1, 0.0) + noeud(5.1, -0.08, "bécher", f"petit,text={OR}", "north") + noeud(5.1, -0.45, "peu précis", f"petit,text={OR}", "north")
FIGURES["x4_corrige"] = fig(_c + notes(-0.1, -0.95, [(r"$500{,}0\ \mathrm{mL}$ au trait de jauge", LV)]))
POINTS["x4"] = {"recipients": 3}

# x5 : dilution d'un facteur 40
FIGURES["x5_corrige"] = fig(dilution("2{,}50", "100{,}0", nom0=r"$S_0$") + notes(-0.6, -0.75, [
    (r"$F = \frac{c_0}{c_1} = \frac{2{,}00 \times 10^{-2}}{5{,}00 \times 10^{-4}} = 40$", "legG"),
    (r"$V_0 = \frac{V_1}{F} = \frac{100{,}0}{40} = 2{,}50\ \mathrm{mL}$", LV)], pas=0.7))
POINTS["x5"] = {"F": 2.00e-2 / 5.00e-4, "V0": 100.0 / (2.00e-2 / 5.00e-4)}

# x6 : mêmes ions, plus de place
_pts = [(0.18, 0.2), (0.42, 0.35), (0.25, 0.55), (0.5, 0.7), (0.2, 0.9), (0.45, 1.05)]
_c = rect(0, 0, 0.7, 1.25, "otNavy", "violet!30", 0.7) + noeud(0.35, -0.08, r"$2{,}50\ \mathrm{mL}$", "petit,text=otNavy", "north")
for (_px, _py) in _pts:
    _c += f"\\fill[violet!80!black] ({f(_px)},{f(_py)}) circle (0.055);\n"
_c += fleche(0.85, 1.85, 0.62, r"$+$ eau")
_c += rect(2.0, 0, 5.6, 1.25, "otNavy", "violet!6", 0.7) + noeud(3.8, -0.08, r"$100{,}0\ \mathrm{mL}$ (pas à l'échelle)", "petit,text=otNavy", "north")
for _k, (_px, _py) in enumerate(_pts):
    _c += f"\\fill[violet!80!black] ({f(2.3 + 0.55 * _k)},{f(0.3 + 0.55 * (_k % 2))}) circle (0.055);\n"
FIGURES["x6_corrige"] = fig(_c + notes(-0.1, -0.5, [
    (r"même quantité : $5{,}00 \times 10^{-5}\ \mathrm{mol}$", LV),
    (r"volume $\times\,40$ : concentration $\div\,40$", "legG")]))
POINTS["x6"] = {"n0": 2.00e-2 * 2.50e-3, "n1": 5.00e-4 * 0.1000}

# x7 : N = n × N_A
_c = boite(1.35, 0, r"$5{,}00 \times 10^{-5}$ mol", w=2.7) + fleche(2.75, 3.5, 0, r"$\times N_{\mathrm{A}}$")
_c += bvert(4.9, 0, r"$3{,}01 \times 10^{19}$ ions", 2.7)
FIGURES["x7_corrige"] = fig(_c + notes(-0.1, -0.5, [
    (r"$N = 5{,}00 \times 10^{-5} \times 6{,}02 \times 10^{23}$", LV),
    (r"$N$ : gigantesque et sans unité", "legG")]))
POINTS["x7"] = {"N": 5.00e-5 * 6.02e23}

# x8 : KMnO4 → K+ + MnO4-
_c = boite(3.15, 0, r"\cm{KMnO4} : $1{,}00 \times 10^{-2}\ \mathrm{mol}$", w=4.4, h=0.6)
_c += f"\\draw[fl] (2.5,-0.32) -- (1.75,-0.93);\n\\draw[fl] (3.8,-0.32) -- (4.55,-0.93);\n"
_c += bvert(1.55, -1.23, r"\cm{K+} : $1{,}00 \times 10^{-2}$", 3.1) + bvert(4.75, -1.23, r"\cm{MnO4-} : $1{,}00 \times 10^{-2}$", 3.1)
FIGURES["x8_corrige"] = fig(_c + notes(-0.1, -1.7, [
    (r"quantités en $\mathrm{mol}$ ; ions en tout : $2{,}00 \times 10^{-2}\ \mathrm{mol}$", LO),
    (r"$t = c_0 \times M = 3{,}16\ \mathrm{g\cdot L^{-1}}$", LV),
    (r"masse volumique de $S_0$ : environ $1\,000\ \mathrm{g\cdot L^{-1}}$", "legG")]))
POINTS["x8"] = {"t": 2.00e-2 * 158.0, "ions": 2 * 1.00e-2}

assert "otGreen" not in FIGURES["ex_enonce"] and "legV" not in FIGURES["ex_enonce"]
