# -*- coding: utf-8 -*-
r"""Figures du quiz « Circuits électriques : intensité et tension » (physique-chimie 3e, notion 528).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : symboles normalisés du cours (pile : trait long et fin = borne +, trait court et épais = borne −) ;
sens conventionnel du courant (il sort par la borne +) ; ampèremètre en série, borne COM vers la borne − ;
voltmètre en dérivation ; DEL dessinée dans son sens passant, sauf quand l'énoncé la dit retournée ; valeurs
relues par verif_quiz.py (loi des nœuds, unicité de l'intensité, additivité et égalité des tensions).
Courant en rouge, tensions en bleu, jamais de vert hors réponses ; énoncés sans vert et sans réponse (les nœuds
ne sont pas pointés quand la question les fait compter) ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig528_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
dip, ligne, pt, I_fl, com, ecran, num, lab = _c.dip, _c.ligne, _c.pt, _c.I_fl, _c.com, _c.ecran, _c.num, _c.lab

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!80!black},
  fil/.style={otInk!85,line width=0.9pt},
  courant/.style={red!75!black,line width=1.1pt,-{Stealth[length=2.5mm,width=2.1mm]}},
  num/.style={circle,draw=otNavy,line width=0.6pt,inner sep=0.6pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy},
  ecran/.style={draw=otInk!70,line width=0.6pt,fill=black!4,rounded corners=1.5pt,inner sep=2.2pt,font=\otRegular\fontsize{9}{11}\selectfont},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  axe/.style={otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB = "legV", "legO", "legN", "legG", "legR", "legB"

# ---------------------------------------------------------------- données relues par verif_quiz.py
A3 = [("DEL", "une diode électroluminescente (DEL)"), ("K", "un interrupteur ouvert"), ("R", "une résistance"), ("L", "une lampe")]
B2 = [("$0{,}4$ A", 0.4), ("$95$ mA", 0.095), ("$0{,}07$ A", 0.07), ("$210$ mA", 0.21)]     # ordre de l'énoncé
B3 = {"I": 0.52, "I1": 0.21, "I2": 0.17}
B4 = {"I": 0.35, "I1": 0.2, "I2_mA": 150}
B5 = [("pompe", 0.09), ("chauffage", 0.65), ("éclairage", 0.04)]
C2 = {"UG": 7.5, "UM": 3.9, "U1": 2.2}
C3 = {"U": 5}
C5 = {"U": 30, "sec": 50, "humide": 25}
X = {"U": 7.2, "IM": 0.37, "Itemoin_mA": 14, "Udel": 1.9, "fusibles": (0.63, 1.25, 4, 10), "calibres": ("10 A", "200 mA", "20 mA")}
XK, X1, X2, X3, H, YR = 1.4, 2.0, 3.5, 5.0, 2.4, 1.2       # robot : interrupteur, branches M1, M2, témoin ; jonction R/DEL
KF = 3.6                                                    # x8 : 3,6 cm par ampère


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def nb(x):
    """Nombre en écriture française : entier si possible, sinon décimales utiles."""
    if abs(x - round(x)) < 1e-9:
        return str(round(x))
    e = int(x)
    dec = f"{x:.3f}".split(".")[1].rstrip("0")
    return str(e) + "{,}" + dec


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="leg", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def coche(x, y):
    return f"\\draw[{VD},line width=1.3pt,line cap=round,line join=round] ({f(x)},{f(y + 0.12)}) -- ({f(x + 0.1)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.28)});\n"


def notes_coche(x, y, lignes, pas=0.48):
    n = len(lignes)
    return notes(x + 0.42, y, lignes, pas) + coche(x, y - pas * (n - 1) - 0.36)


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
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


def eteinte(s):
    """DEL éteinte : on retire les deux flèches de lumière."""
    return "\n".join(l for l in s.split("\n") if "otOrange!85!black" not in l) + "\n"


def boucle(W=2.6, Hb=1.8, droite="L", allumee=True):
    """Pile à gauche (borne + en haut), fil du haut, dipôle à droite, fil du bas."""
    return dip(0, 0, 0, Hb, "pile") + ligne((0, Hb), (W, Hb)) + dip(W, Hb, W, 0, droite, allumee=allumee, cote=-1) + ligne((W, 0), (0, 0))


# ================================================================ quiz 1 : le circuit, série et dérivation
def a1():
    W, Hb = 2.6, 1.8
    s = boucle(W, Hb)
    s += I_fl(1.3, Hb, "d") + I_fl(W, 0.3, "b") + I_fl(1.3, 0, "g")
    s += noeud(1.3, Hb + 0.2, "courant", LR, "south")
    s += notes_coche(-0.3, -0.45, [("hors de la pile, le courant va", LV), ("de la borne $+$ à la borne $-$", LV)])
    return fig(s)


def a2():
    W, Hb = 2.6, 1.8
    s = dip(0, 0, 0, Hb, "pile") + dip(0, Hb, W, Hb, "L") + dip(W, Hb, W, 0, "L", cote=-1, pointille=True) + dip(W, 0, 0, 0, "L")
    s += noeud(1.3, Hb + 0.32, "$L_1$", "leg", "south") + noeud(1.3, -0.32, "$L_3$", "leg", "north")
    s += noeud(W + 0.4, 0.9, "$L_2$\\\\grillée", LG, "west")
    s += notes_coche(-0.3, -0.95, [("une seule boucle, ouverte en $L_2$ :", LV), ("$L_1$ et $L_3$ s’éteignent aussi", LV)])
    return fig(s)


def a3(cor=False):
    s = ""
    for k, (kind, nom) in enumerate(A3):
        x, y = 3.2 * (k % 2), -1.7 * (k // 2)
        s += dip(x - 0.75, y, x + 0.75, y, kind)
        s += num(x - 1.2, y, k + 1)
        if cor:
            court = {"DEL": "DEL", "K": "interrupteur\\\\ouvert", "R": "résistance", "L": "lampe"}[kind]
            s += noeud(x, y - 0.42, court, f"leg,text={VD}", "north")
    return fig(s)


def echelle3(cor=False):
    """Trois lampes en dérivation ; nœuds pointés seulement dans la correction."""
    Hb, xs = 1.8, (1.5, 3.0, 4.5)
    s = dip(0, 0, 0, Hb, "pile") + ligne((0, Hb), (xs[-1], Hb)) + ligne((xs[-1], 0), (0, 0))
    for i, x in enumerate(xs):
        s += dip(x, Hb, x, 0, "L", cote=-1) + noeud(x - 0.38, Hb / 2, f"$L_{i + 1}$", "leg", "east")
    if cor:
        for x in xs[:2]:
            s += pt(x, Hb, VD, 0.08) + pt(x, 0, VD, 0.08)
        s += notes_coche(-0.3, -0.45, [("$4$ nœuds : points où se rejoignent", LV), ("au moins trois fils", LV)])
        s += notes(0.12, -1.55, [("les $4$ coins ne relient que $2$ fils", LG)])
    return fig(s)


def a5(cor=False):
    Hb, xL1, xn, xm = 2.0, 1.8, 2.6, 4.4
    s = dip(0, 0, 0, Hb, "pile") + dip(0, Hb, xL1, Hb, "L") + ligne((xL1, Hb), (xm, Hb))
    s += dip(xn, Hb, xn, 0, "L", cote=-1) + dip(xm, Hb, xm, 0, "M") + ligne((xm, 0), (0, 0))
    s += noeud(xL1 / 2, Hb + 0.32, "$L_1$", "leg", "south") + noeud(xn - 0.38, Hb / 2, "$L_2$", "leg", "east")
    if cor:
        s += pt(xn, Hb, VD, 0.08) + pt(xn, 0, VD, 0.08)
        s += noeud(xn, Hb + 0.14, "nœud", LV, "south") + noeud(xn, -0.14, "nœud", LV, "north")
        s += notes_coche(-0.3, -0.75, [("$2$ nœuds ; $L_1$ est dans la branche", LV), ("principale : dévissée, tout s’arrête", LV)])
        s += notes(0.12, -1.85, [("$L_2$ et $M$ sont reliés aux mêmes nœuds :", LN), ("un fil sur $L_2$ court-circuite aussi $M$", LN)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_enonce"] = a3()
FIGURES["a3_corrige"] = a3(cor=True)
FIGURES["a4_enonce"] = echelle3()
FIGURES["a4_corrige"] = echelle3(cor=True)
FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ================================================================ quiz 2 : intensité, loi des nœuds
def b1():
    W, Hb = 2.6, 1.8
    s = dip(0, 0, 0, Hb, "pile") + dip(0, Hb, W, Hb, "A") + com(1.62, Hb - 0.22, "north west")
    s += dip(W, Hb, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += I_fl(0.55, Hb, "d") + noeud(W + 0.42, 0.9, "moteur", LG, "west")
    s += notes_coche(-0.3, -0.45, [("ampèremètre en série : le courant", LV), ("du moteur le traverse", LV)])
    s += notes(0.12, -1.55, [("borne COM du côté de la borne $-$", LN)])
    return fig(s)


def b2():
    tri = sorted(B2, key=lambda t: t[1])
    lignes = [["valeur affichée", "en mA"]] + [[t, f"${nb(v * 1000)}$"] for t, v in tri]
    s, w, bas = tableau(lignes, [3.0, 2.0], verts={(i, 1) for i in range(1, 5)})
    s += noeud(w + 0.15, (bas - 0.5) / 2 - 0.25, "de la plus\\\\petite\\\\à la plus\\\\grande", LG, "west")
    s += f"\\draw[otMuted,line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(w + 0.08)},-0.6) -- ({f(w + 0.08)},{f(bas + 0.1)});\n"
    s += notes_coche(-0.3, bas - 0.25, [("tout en mA avant de comparer", LV)])
    return fig(s)


def b3(cor=False):
    Hb, xs = 2.0, (1.6, 3.1, 4.6)
    s = dip(0, 0, 0, Hb, "pile") + ligne((0, Hb), (xs[-1], Hb)) + ligne((xs[-1], 0), (0, 0))
    for x, kind, nom in zip(xs, ("L", "L", "M"), ("$L_1$", "$L_2$", "")):
        s += dip(x, Hb, x, 0, kind, cote=-1)
        if nom:
            s += noeud(x - 0.38, Hb / 2, nom, "leg", "east")
    for x in xs[:2]:
        s += pt(x, Hb) + pt(x, 0)
    s += I_fl(0.8, Hb, "d", f"${fr(B3['I'], 2)}$ A", "south")
    s += I_fl(xs[0], 1.62, "b", f"${fr(B3['I1'], 2)}$ A", "west") + I_fl(xs[1], 1.62, "b", f"${fr(B3['I2'], 2)}$ A", "west")
    I3 = B3["I"] - B3["I1"] - B3["I2"]
    if cor:
        s += I_fl(xs[2], 1.62, "b", f"${fr(I3, 2)}$ A", "west", LV)
        s += notes_coche(-0.3, -0.45, [(f"$I_3 = {fr(B3['I'], 2)} - {fr(B3['I1'], 2)} - {fr(B3['I2'], 2)} = {fr(I3, 2)}$ A", LV)])
    else:
        s += I_fl(xs[2], 1.62, "b", "$I_3 = $ ?", "west")
    return fig(s)


def b4():
    xn = 2.2
    s = ligne((0, 0), (xn, 0)) + ligne((xn, 0), (xn, 0.8), (4.2, 0.8)) + ligne((xn, 0), (xn, -0.8), (4.2, -0.8))
    s += pt(xn, 0, "otInk", 0.08) + noeud(xn - 0.12, 0.16, "N", "leg", "south east")
    s += I_fl(1.0, 0, "d", f"${fr(B4['I'], 2)}$ A", "south")
    s += I_fl(3.3, 0.8, "d", f"${fr(B4['I1'])}$ A", "south")
    s += I_fl(3.3, -0.8, "d", f"${B4['I2_mA']}$ mA $= {fr(B4['I2_mA'] / 1000, 2)}$ A", "north")
    s += notes_coche(-0.3, -1.55, [(f"${fr(B4['I1'])} + {fr(B4['I2_mA'] / 1000, 2)} = {fr(B4['I'], 2)}$ A :", LV), ("la loi des nœuds est respectée", LV)])
    return fig(s)


def b5():
    tot = sum(v for _, v in B5)
    lignes = [["appareil", "intensité"]] + [[n, f"${fr(v, 2)}$ A" if n != "éclairage" else f"$40$ mA $= {fr(v, 2)}$ A"] for n, v in B5]
    lignes.append(["câble", f"${fr(tot, 2)}$ A"])
    s, w, bas = tableau(lignes, [2.2, 3.4], verts={(4, 0), (4, 1)})
    sans = tot - B5[1][1]
    s += notes_coche(-0.3, bas - 0.25, [(f"sans chauffage : ${fr(B5[0][1], 2)} + {fr(B5[2][1], 2)} = {fr(sans, 2)}$ A", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(cor=True)
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ================================================================ quiz 3 : tension, dangers
def c1():
    W, Hb = 2.6, 1.8
    s = boucle(W, Hb)
    s += pt(0.7, 0) + pt(1.9, 0) + ligne((0.7, 0), (0.7, -0.75), (1.0, -0.75)) + dip(1.0, -0.75, 1.6, -0.75, "V")
    s += ligne((1.6, -0.75), (1.9, -0.75), (1.9, 0))
    s += ecran(2.3, -0.75, "$0$ V", "west", VD)
    s += notes_coche(-0.3, -1.4, [("aux bornes d’un fil de connexion,", LV), ("la tension est nulle", LV)])
    return fig(s)


def c2(cor=False):
    W, Hb = 3.6, 2.2
    UG, UM, U1 = C2["UG"], C2["UM"], C2["U1"]
    s = dip(0, 0, 0, Hb, "pile") + dip(0, Hb, 1.8, Hb, "M") + dip(1.8, Hb, W, Hb, "L") + dip(W, Hb, W, 0, "L", cote=-1)
    s += ligne((W, 0), (0, 0))
    s += noeud(0.55, Hb / 2, f"$U_G = {fr(UG)}$ V", LB, "west")
    s += noeud(0.9, Hb + 0.4, f"$U_M = {fr(UM)}$ V", LB, "south") + noeud(2.7, Hb + 0.4, f"$U_1 = {fr(U1)}$ V", LB, "south")
    s += noeud(2.7, Hb - 0.32, "$L_1$", "leg", "north") + noeud(W - 0.38, 0.75, "$L_2$", "leg", "east")
    if cor:
        U2 = UG - UM - U1
        s += noeud(W + 0.42, Hb / 2, f"$U_2 = {fr(U2)}$ V", LV, "west")
        s += notes_coche(-0.3, -0.45, [(f"${fr(UG)} = {fr(UM)} + {fr(U1)} + U_2$", LV), (f"$U_2 = {fr(UG)} - {fr(UM)} - {fr(U1)} = {fr(U2)}$ V", LV)])
    else:
        s += noeud(W + 0.42, Hb / 2, "$U_2 = $ ?", LB, "west")
    return fig(s)


def c3():
    Hb, xa, xb = 1.8, 1.8, 3.6
    s = dip(0, 0, 0, Hb, "pile") + ligne((0, Hb), (xb, Hb)) + dip(xa, Hb, xa, 0, "L", cote=-1) + dip(xb, Hb, xb, 0, "M", cote=-1)
    s += ligne((xb, 0), (0, 0)) + pt(xa, Hb) + pt(xa, 0)
    s += noeud(0.5, Hb / 2 - 0.35, f"${C3['U']}$ V", LB, "west")
    s += noeud(xa + 0.4, Hb / 2, f"${C3['U']}$ V", LV, "west") + noeud(xb + 0.4, Hb / 2, f"${C3['U']}$ V", LV, "west")
    s += noeud(xa, -0.15, "lampe", LG, "north") + noeud(xb, -0.15, "ventilateur", LG, "north")
    s += notes_coche(-0.3, -0.75, [("en dérivation : la même tension", LV), ("aux bornes de chaque appareil", LV)])
    return fig(s)


def c4():
    s = f"\\filldraw[fill=black!6,draw=otInk!70,line width=1pt,rounded corners=2pt] (0,0) rectangle (2.4,1.4);\n"
    s += noeud(1.2, 0.7, "carcasse\\\\métallique", "leg")
    s += ligne((2.4, 0.3), (3.2, 0.3), (3.2, -0.5))
    for i, w in enumerate((0.25, 0.17, 0.09)):
        s += f"\\draw[otInk!85,line width=0.9pt] ({f(3.2 - w)},{f(-0.5 - 0.1 * i)}) -- ({f(3.2 + w)},{f(-0.5 - 0.1 * i)});\n"
    s += I_fl(3.2, -0.05, "b") + noeud(3.5, -0.6, "prise de terre", LN, "west")
    s += noeud(2.7, 1.0, "défaut : la carcasse\\\\est sous tension", LR, "west")
    s += notes_coche(-0.3, -1.05, [("la prise de terre évacue le courant", LV), ("vers le sol", LV)])
    return fig(s)


def c5():
    k = 0.09
    s = f"\\draw[axe] (0,0) -- ({f(60 * k + 0.3)},0);\n"
    for u in (0, 25, 50):
        s += f"\\draw[otInk!70,line width=0.8pt] ({f(u * k)},-0.08) -- ({f(u * k)},0.08);\n" + noeud(u * k, -0.12, f"${u}$ V", "leg", "north")
    s += f"\\fill[red!25] ({f(25 * k)},0.14) rectangle ({f(60 * k)},0.32);\n"
    s += noeud((25 + 60) * k / 2, 0.38, "lieu humide : danger dès $25$ V", LR, "south")
    s += f"\\fill[red!70!black] ({f(C5['U'] * k)},0) circle (0.08);\n"
    s += noeud(C5["U"] * k, -0.55, f"${C5['U']}$ V", LV, "north")
    s += notes_coche(-0.3, -1.15, [(f"${C5['U']}$ V, plus de $25$ V : dangereux", LV), ("dans un lieu humide", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_enonce"] = c2()
FIGURES["c2_corrige"] = c2(cor=True)
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ================================================================ épreuve : le robot de Lina
def robot(coupe=False, batterie=True, nds=True):
    s = dip(0, 0, 0, H, "pile") + dip(0, H, XK, H, "Kf") + ligne((XK, H), (X3, H)) + ligne((X3, 0), (0, 0))
    s += noeud(XK / 2, H + 0.12, "$K$", "leg", "south")
    if coupe:
        s += ligne((X1, H), (X1, H - 0.3)) + dip(X1, H - 0.6, X1, 0, "M")
        s += f"\\draw[fil,fill=white] ({f(X1)},{f(H - 0.3)}) circle (0.05);\n\\draw[fil,fill=white] ({f(X1)},{f(H - 0.6)}) circle (0.05);\n"
        s += noeud(X1 - 0.38, (H - 0.6) / 2, "$M_1$", "leg", "east")
        s += noeud(X1 + 0.15, H - 0.45, "fil\\\\coupé", LG, "west")
    else:
        s += dip(X1, H, X1, 0, "M") + noeud(X1 - 0.38, H / 2, "$M_1$", "leg", "east")
    s += dip(X2, H, X2, 0, "M") + noeud(X2 - 0.38, H / 2, "$M_2$", "leg", "east")
    s += dip(X3, H, X3, YR, "R") + dip(X3, YR, X3, 0, "DEL", cote=-1)
    s += noeud(X3 + 0.22, (H + YR) / 2, "$R$", "leg", "west") + noeud(X3 + 0.27, YR / 2, "DEL", "leg", "west")
    if nds:
        s += pt(X1, H) + pt(X2, H) + pt(X1, 0) + pt(X2, 0)
    if batterie:
        s += noeud(-0.3, -0.25, f"batterie ${fr(X['U'])}$ V", LB, "north west")
    return s


def x_contexte():
    return fig(robot())


def x1():
    W, Hb = 2.4, 1.6
    s = dip(0, 0, 0, Hb, "pile") + ligne((0, Hb), (W, Hb)) + eteinte(dip(W, 0, W, Hb, "DEL")) + ligne((W, 0), (0, 0))
    s += I_fl(1.2, Hb, "d") + noeud(1.2, Hb + 0.2, "courant", LR, "south")
    s += noeud(W + 0.35, Hb / 2, "DEL\\\\retournée", LG, "west")
    s += notes_coche(-0.3, -0.45, [("la pointe du triangle est contre le", LV), ("courant : la DEL le bloque, éteinte", LV)])
    return fig(s)


def x2():
    s = robot(coupe=True, batterie=False)
    s += notes_coche(-0.3, -0.45, [("$M_2$ forme toujours une boucle", LV), ("avec la batterie : il tourne", LV)])
    return fig(s)


def x3():
    lignes = [["calibre", f"pour ${X['Itemoin_mA']}$ mA"], ["$10$ A", "peu de chiffres"], ["$200$ mA", "possible, moins précis"], ["$20$ mA", "le plus précis"]]
    s, w, bas = tableau(lignes, [1.8, 3.8], verts={(3, 0), (3, 1)})
    s += notes_coche(-0.3, bas - 0.25, [("le plus petit calibre supérieur", LV), (f"à ${X['Itemoin_mA']}$ mA", LV)])
    return fig(s)


def x4():
    s = robot(batterie=False)
    I = 2 * X["IM"] + X["Itemoin_mA"] / 1000
    s += I_fl(X1, 1.95, "b", f"${fr(X['IM'], 2)}$ A", "west") + I_fl(X2, 1.95, "b", f"${fr(X['IM'], 2)}$ A", "west")
    s += I_fl((X2 + X3) / 2, 0, "g", f"${X['Itemoin_mA']}$ mA", "north")
    s += I_fl(1.0, 0, "g", f"$I = {fr(I, 3)}$ A", "north", LV)
    s += notes_coche(-0.3, -0.75, [(f"${fr(X['IM'], 2)} + {fr(X['IM'], 2)} + {fr(X['Itemoin_mA'] / 1000, 3)} = {fr(I, 3)}$ A", LV)])
    return fig(s)


def x5():
    s = robot(batterie=False)
    s += noeud(-0.3, -0.25, f"batterie : ${fr(X['U'])}$ V", LB, "north west")
    s += notes_coche(-0.3, -0.8, [("en dérivation : même tension", LV), (f"$U_{{M_2}} = {fr(X['U'])}$ V", LV)])
    return fig(s)


def x6():
    xb, h = 1.6, H
    s = ligne((0.6, h), (xb, h)) + ligne((0.6, 0), (xb, 0)) + pt(0.6, h) + pt(0.6, 0)
    s += dip(xb, h, xb, YR, "R") + dip(xb, YR, xb, 0, "DEL")
    s += f"\\draw[cote] (0.25,0) -- (0.25,{f(h)});\n" + noeud(0.1, h / 2, f"${fr(X['U'])}$ V", LB, "east")
    UR = X["U"] - X["Udel"]
    s += noeud(xb + 0.35, (h + YR) / 2, f"$U_R = {fr(UR)}$ V", LV, "west")
    s += noeud(xb + 0.6, YR / 2, f"$U_{{\\mathrm{{DEL}}}} = {fr(X['Udel'])}$ V", LB, "west")
    s += noeud(xb - 0.22, (h + YR) / 2, "$R$", "leg", "east") + noeud(xb - 0.25, YR / 2, "DEL", "leg", "east")
    s += notes_coche(-0.9, -0.45, [(f"${fr(X['U'])} = U_R + {fr(X['Udel'])}$", LV), (f"$U_R = {fr(X['U'])} - {fr(X['Udel'])} = {fr(UR)}$ V", LV)])
    return fig(s)


def x7():
    lignes = [["situation", "risque"], [f"${fr(X['U'])}$ V, mains sèches", "aucun"],
              ["$230$ V, mains mouillées", "électrocution"], ["bornes en court-circuit", "incendie"]]
    s, w, bas = tableau(lignes, [4.1, 2.4], verts={(1, 1)})
    s += notes_coche(-0.3, bas - 0.25, [("câble abîmé : le remplacer ;", LV), ("chargeur : débrancher avant d’ouvrir", LV)])
    return fig(s)


def x8():
    I = 2 * X["IM"] + X["Itemoin_mA"] / 1000
    s = f"\\draw[axe] (0,0) -- ({f(1.5 * KF + 0.35)},0);\n" + noeud(1.5 * KF + 0.4, 0, "$I$ (A)", "leg", "west")
    for v, t in ((0, "$0$"), (0.5, "$0{,}5$"), (1, "$1$"), (1.5, "$1{,}5$")):
        s += f"\\draw[otInk!70,line width=0.8pt] ({f(v * KF)},-0.08) -- ({f(v * KF)},0.08);\n" + noeud(v * KF, -0.12, t, "leg", "north")
    s += f"\\draw[otNavy,line width=1.2pt] ({f(I * KF)},0) -- ({f(I * KF)},0.55);\n"
    s += noeud(I * KF, 0.58, f"normal : ${fr(I, 3)}$ A", LN, "south")
    f1, f2 = X["fusibles"][0], X["fusibles"][1]
    s += f"\\draw[red!70!black,line width=1.2pt] ({f(f1 * KF)},0) -- ({f(f1 * KF)},-0.62);\n"
    s += noeud(f1 * KF, -0.65, f"${fr(f1, 2)}$ A :\\\\fond", LR, "north")
    s += f"\\draw[{VD},line width=1.2pt] ({f(f2 * KF)},0) -- ({f(f2 * KF)},-0.62);\n"
    s += noeud(f2 * KF, -0.65, f"${fr(f2, 2)}$ A :\\\\convient", LV, "north")
    s += notes_coche(-0.3, -1.6, [("le plus petit fusible au-dessus", LV), ("de l’intensité normale", LV)])
    s += notes(0.12, -2.6, [("$4$ A et $10$ A : hors de l’axe, trop grands", LG)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
