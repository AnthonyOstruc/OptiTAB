# -*- coding: utf-8 -*-
r"""Figures du quiz « Résistance et loi d'Ohm » (physique-chimie 3e, notion 529).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : symboles normalisés du cours (pile : trait long et fin = borne + ; résistance = rectangle ;
photorésistance = rectangle et flèches de lumière ; thermistance = rectangle barré ; DEL dans le sens passant) ;
ampèremètre en série ; toutes les valeurs sont recalculées avec U = R × I (U en V, R en Ω, I en A) et relues par
verif_quiz.py ; droite U(I) tracée à partir de U = R × I ; courbe d'une lampe : U = 30 I + 20 000 I³ (résistance
croissante) ; thermistance du réfrigérateur : modèle du cours R = 10 kΩ × exp(3 950 (1/T − 1/298,15)).
Courant en rouge, tensions en bleu, énergie électrique bleue, thermique rouge ; jamais de vert hors réponses ;
énoncés sans vert et sans réponse ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig529_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
dip, ligne, pt, I_fl, com, ecran, lab = _c.dip, _c.ligne, _c.pt, _c.I_fl, _c.com, _c.ecran, _c.lab
graphe, virg, diagramme, multimetre = _c.graphe, _c.virg, _c.diagramme, _c.multimetre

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
  ecran/.style={draw=otInk!70,line width=0.6pt,fill=black!4,rounded corners=1.5pt,inner sep=2.2pt,font=\otRegular\fontsize{9}{11}\selectfont},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  courbe/.style={otNavy,line width=1.2pt},
  courbe2/.style={otOrange!85!black,line width=1.2pt},
  rappel/.style={otMuted,line width=0.45pt},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.85cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  reserv/.style={draw=otOrange!80!black,line width=0.9pt,fill=otOrange!8,rounded corners=8pt,minimum height=0.85cm,minimum width=1.4cm,leg},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  formule/.style={draw=otNavy,line width=0.9pt,fill=otNavy!5,rounded corners=3pt,inner sep=5pt,font=\otRegular\fontsize{12}{14}\selectfont,text=otNavy},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB = "legV", "legO", "legN", "legG", "legR", "legB"

# ---------------------------------------------------------------- données relues par verif_quiz.py
A3 = {"kohm": 6.8}
A4 = [("0,82 kΩ", 820), ("1 500 Ω", 1500), ("680 Ω", 680), ("1,1 kΩ", 1100)]          # ordre de l'énoncé
A5 = {"I0": 0.42, "I1": 0.27}
B2 = {"R": 68, "I_mA": 25}
B3 = {"R": 150, "U": 6.3}
B4 = [("R", 120, "I", 0.065, "U"), ("U", 9.9, "R", 550, "I"), ("U", 4.2, "I", 0.014, "R"), ("R", 2500, "I", 0.004, "U")]
B5 = {"R1": 125, "a": 30, "b": 20000, "imax": 0.05, "umax": 7, "kx": 100.0, "ky": 0.42, "lect": 0.04}
C4 = {"U": 4.5, "R_k": 15}
C5 = {"U": 3.3, "temps": (0, 4, 8, 12), "seuil": 4}
X = {"U": 7.4, "Re": 4.0, "I_doux": 0.9, "Uc": 3.3, "Rc_k": 7.5, "theta": 32, "seuil_mA": 0.48, "I_apres_mA": 0.52}
KM = 30.0                                                   # x8 : 30 cm par milliampère, à partir de 0,40 mA


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def nb(x):
    """Nombre en écriture française : entier si possible, sinon décimales utiles (espace fine des milliers)."""
    if abs(x - round(x)) < 1e-9:
        s, out = str(abs(round(x))), ""
        while len(s) > 3:
            out = "\\," + s[-3:] + out
            s = s[:-3]
        return s + out
    e = int(x)
    dec = f"{x:.6f}".split(".")[1].rstrip("0")
    return nb(e) + "{,}" + dec


def r_ctn(theta):
    """Thermistance du cours : R25 = 10 kΩ, B = 3 950 K (en kΩ)."""
    return 10.0 * math.exp(3950 * (1 / (theta + 273.15) - 1 / 298.15))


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


def resistance_seule(R_txt, U_txt=None, I_txt=None, I_st=LR):
    """Résistance horizontale de (0, 0) à (2.4, 0) ; valeur au-dessus, tension à droite, courant sous le fil."""
    s = dip(0, 0, 2.4, 0, "R") + noeud(1.2, 0.3, R_txt, "leg", "south")
    if U_txt:
        s += noeud(2.6, 0, U_txt, LB, "west")
    s += I_fl(0.35, 0, "d", I_txt or "", "north" if I_txt else None, I_st)
    return s


# ================================================================ quiz 1 : la résistance, son effet dans un circuit
def a1():
    s = resistance_seule("$R$")
    s += notes_coche(-0.3, -0.75, [("unité : l’ohm, de symbole $\\Omega$", LV)])
    s += notes(0.12, -1.35, [("$1$ k$\\Omega$ $= 1\\,000$ $\\Omega$", LN), ("$1$ M$\\Omega$ $= 1\\,000\\,000$ $\\Omega$", LN)])
    return fig(s)


def a2():
    W, H = 3.0, 1.6
    s = dip(0, 0, 0, H, "pile") + dip(0, H, 2.0, H, "R") + ligne((2.0, H), (W, H)) + dip(W, H, W, 0, "DEL") + ligne((W, 0), (0, 0))
    s += I_fl(0.45, H, "d") + noeud(1.3, H + 0.25, "résistance de\\\\protection", "leg", "south")
    s += noeud(W + 0.65, H / 2, "DEL", "leg", "west")
    s += notes_coche(-0.3, -0.45, [("en série, $R$ limite l’intensité :", LV), ("la DEL ne grille pas", LV)])
    return fig(s)


def a3():
    k = A3["kohm"]
    s = noeud(0.8, 0, f"${fr(k)}$ k$\\Omega$", "leg")
    s += f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2.2mm]}}] (1.65,0) -- (3.05,0);\n" + noeud(2.35, 0.1, "$\\times 1\\,000$", LN, "south")
    s += noeud(3.95, 0, f"${nb(k * 1000)}$ $\\Omega$", LV)
    s += notes_coche(-0.3, -0.55, [(f"${fr(k)} \\times 1\\,000 = {nb(k * 1000)}$ $\\Omega$", LV)])
    return fig(s)


def a4():
    tri = sorted(A4, key=lambda t: t[1])
    lignes = [["valeur", "en $\\Omega$"]] + [[t.replace("kΩ", "k$\\Omega$").replace("Ω", "$\\Omega$").replace("k$$", "k$"), f"${nb(v)}$"] for t, v in tri]
    s, w, bas = tableau(lignes, [2.6, 2.0], verts={(i, 1) for i in range(1, 5)})
    s += noeud(w + 0.15, (bas - 0.5) / 2 - 0.25, "de la plus\\\\petite\\\\à la plus\\\\grande", LG, "west")
    s += f"\\draw[otMuted,line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(w + 0.08)},-0.6) -- ({f(w + 0.08)},{f(bas + 0.1)});\n"
    s += notes_coche(-0.3, bas - 0.25, [("tout en $\\Omega$ avant de comparer", LV)])
    return fig(s)


def a5(cor=False):
    W, H = 3.0, 1.8
    s = dip(0, 0, 0, H, "pile") + dip(0, H, 1.4, H, "A") + com(1.02, H - 0.22, "north west")
    s += dip(1.4, H, W, H, "R") + noeud(2.2, H - 0.28, "$R$", "leg", "north")
    s += dip(W, H, W, 0, "M") + ligne((W, 0), (0, 0))
    s += ecran(0.7, H + 0.55, f"${fr(A5['I1'], 2)}$ A") + noeud(W + 0.42, 0.9, "ventilateur", LG, "west")
    if cor:
        s += I_fl(W, 1.52, "b", f"${fr(A5['I1'], 2)}$ A", "west", LV)
        s += notes_coche(-0.3, -0.45, [(f"${fr(A5['I1'], 2)}$ A partout dans la boucle :", LV), ("le moteur tourne moins vite", LV)])
        s += notes(0.12, -1.55, [("$R$ plus grande : $I$ encore plus faible", LN)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ================================================================ quiz 2 : la loi d'Ohm
def b1():
    s = resistance_seule("$R$", "$U$", "$I$")
    s += noeud(5.2, 0.05, "$U = R \\times I$", "formule")
    s += notes(-0.3, -0.7, [("$U$ en volts (V), $R$ en ohms ($\\Omega$),", LN), ("$I$ en ampères (A)", LN)])
    s += notes_coche(-0.3, -1.75, [("$I = U \\div R$ et $R = U \\div I$", LV)])
    return fig(s)


def b2():
    R, i = B2["R"], B2["I_mA"]
    s = resistance_seule(f"${R}$ $\\Omega$", None, f"${i}$ mA $= {fr(i / 1000, 3)}$ A")
    s += notes(-0.3, -0.85, [(f"${R} \\times {i} = {nb(R * i)}$ : mA non convertis", LR)])
    s += notes_coche(-0.3, -1.4, [(f"$U = {R} \\times {fr(i / 1000, 3)} = {fr(R * i / 1000)}$ V", LV)])
    return fig(s)


def b3():
    R, U = B3["R"], B3["U"]
    I = U / R
    s = resistance_seule(f"${R}$ $\\Omega$", f"$U = {fr(U)}$ V", f"$I = {nb(I * 1000)}$ mA", LV)
    s += notes_coche(-0.3, -0.85, [(f"$I = \\dfrac{{U}}{{R}} = \\dfrac{{{fr(U)}}}{{{R}}} = {fr(I, 3)}$ A", LV), (f"soit ${nb(I * 1000)}$ mA", LV)], pas=0.75)
    return fig(s)


def cas_b4(c):
    g1, v1, g2, v2, cherche = c
    unite = {"R": "$\\Omega$", "U": "V", "I": "A"}

    def ecrit(g, v):
        if g == "R" and v >= 1000:
            return f"$R = {fr(v / 1000)}$ k$\\Omega$"
        if g == "I" and v < 0.02:
            return f"$I = {nb(v * 1000)}$ mA"
        return f"${g} = {nb(v)}$ {unite[g]}"
    d = {g1: v1, g2: v2}
    if cherche == "U":
        res = d["R"] * d["I"]
    elif cherche == "I":
        res = d["U"] / d["R"]
    else:
        res = d["U"] / d["I"]
    return ecrit(g1, v1) + ", " + ecrit(g2, v2), f"${cherche} = {nb(round(res, 4))}$ {unite[cherche]}", res


def b4():
    lignes = [["données", "résultat"]] + [list(cas_b4(c)[:2]) for c in B4]
    s, w, bas = tableau(lignes, [4.3, 2.3], verts={(i, 1) for i in range(1, 5)})
    s += notes_coche(-0.3, bas - 0.25, [("k$\\Omega$ en $\\Omega$, mA en A avant de calculer", LV)])
    return fig(s)


def u_lampe(i):
    return B5["a"] * i + B5["b"] * i ** 3


def b5(cor=False):
    kx, ky, imax = B5["kx"], B5["ky"], B5["imax"]
    s = graphe(imax, B5["umax"], kx, ky, 0.01, 1, "$I$ (A)", "$U$ (V)", fx=virg(2), fy=lambda z: f"{z:g}")
    s += f"\\draw[courbe] (0,0) -- ({f(imax * kx)},{f(B5['R1'] * imax * ky)});\n"
    pts = " ".join(f"({f(i * kx)},{f(u_lampe(i) * ky)})" for i in [k * imax / 20 for k in range(21)])
    s += f"\\draw[courbe2] plot coordinates {{{pts}}};\n"
    s += noeud(imax * kx + 0.1, B5["R1"] * imax * ky, "dipôle 1", LN, "west") + noeud(imax * kx + 0.1, u_lampe(imax) * ky, "dipôle 2", LO, "west")
    if cor:
        i, u = B5["lect"], B5["R1"] * B5["lect"]
        s += f"\\draw[rappel,dashed] ({f(i * kx)},0) -- ({f(i * kx)},{f(u * ky)}) -- (0,{f(u * ky)});\n\\fill[{VD}] ({f(i * kx)},{f(u * ky)}) circle (0.06);\n"
        s += notes_coche(-0.3, -0.75, [("dipôle 1 : droite par l’origine,", LV), (f"$R = {nb(u)} \\div {fr(i, 2)} = {B5['R1']}$ $\\Omega$", LV)])
        s += notes(0.12, -1.8, [("dipôle 2 : courbe, pas ohmique", LO)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_enonce"] = b5()
FIGURES["b5_corrige"] = b5(cor=True)


# ================================================================ quiz 3 : effet Joule, capteurs
def c1():
    s = diagramme("résistance", "électrique", [("thermique", True)]).replace("(-2.0,0)", "(-1.85,0)")
    s += notes_coche(0.0, -0.8, [("effet Joule : un conducteur parcouru", LV), ("par un courant chauffe", LV)])
    return fig(s)


def c2():
    lignes = [["appareil", "effet Joule"], ["grille-pain", "effet recherché"], ["bouilloire", "effet recherché"],
              ["radiateur", "effet recherché"], ["chargeur", "perte d’énergie"]]
    s, w, bas = tableau(lignes, [2.6, 3.0], verts={(4, 0), (4, 1)})
    s += notes_coche(-0.3, bas - 0.25, [("le chargeur chauffe sans le vouloir", LV)])
    return fig(s)


def c3():
    s = "\\draw[axe] (0,0) -- (2.7,0);\n\\draw[axe] (0,0) -- (0,1.95);\n"
    s += noeud(2.75, 0, "$\\theta$", "leg", "west") + noeud(0, 2.0, "$R$", "leg", "south")
    pts = " ".join(f"({f(x)},{f(0.25 + 1.45 * math.exp(-1.1 * x))})" for x in [0.15 + 0.1125 * k for k in range(21)])
    s += f"\\draw[courbe] plot coordinates {{{pts}}};\n"
    s += notes(3.3, 1.75, [("la température monte", LN), ("$R$ diminue", LN)])
    s += notes_coche(2.88, 0.75, [("$I = U \\div R$ augmente", LV)])
    return fig(s)


def c4():
    W, H = 3.0, 1.8
    s = dip(0, 0, 0, H, "pile") + dip(0, H, 1.6, H, "A") + com(1.22, H - 0.22, "north west") + ligne((1.6, H), (W, H))
    s += dip(W, H, W, 0, "LDR", cote=-1) + ligne((W, 0), (0, 0))
    s += noeud(0.55, H / 2, f"${fr(C4['U'])}$ V", LB, "west") + noeud(W + 0.3, H / 2, f"${C4['R_k']}$ k$\\Omega$", "leg", "west")
    I = C4["U"] / (C4["R_k"] * 1000)
    s += ecran(0.8, H + 0.55, f"${fr(I * 1000)}$ mA", col=VD)
    s += notes(-0.3, -0.4, [(f"${C4['R_k']}$ k$\\Omega$ $= {nb(C4['R_k'] * 1000)}$ $\\Omega$", LN)])
    s += notes_coche(-0.3, -0.9, [(f"$I = {fr(C4['U'])} \\div {nb(C4['R_k'] * 1000)} = {nb(I)}$ A", LV), (f"soit ${fr(I * 1000)}$ mA", LV)])
    return fig(s)


def c5(cor=False):
    U = C5["U"]
    lignes = [["température", "résistance"] + (["$I$ (mA)"] if cor else [])]
    for t in C5["temps"]:
        r = r_ctn(t)
        lignes.append([f"${t}$ °C", f"${fr(r)}$ k$\\Omega$"] + ([f"${fr(U / r, 2)}$"] if cor else []))
    s, w, bas = tableau(lignes, [2.3, 2.3] + ([1.6] if cor else []), verts={(i, 2) for i in range(1, 5)} if cor else ())
    if cor:
        r4 = r_ctn(4)
        s += notes_coche(-0.3, bas - 0.25, [(f"à $4$ °C : $I = {fr(U)} \\div {nb(round(r4, 1) * 1000)}$", LV), (f"$I \\approx 0{{,}}000\\,12$ A $= {fr(U / r4, 2)}$ mA", LV)])
        s += notes(0.12, bas - 1.3, [("plus chaud : $R$ plus petite, $I$ plus grande", LN)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_enonce"] = c5()
FIGURES["c5_corrige"] = c5(cor=True)


# ================================================================ épreuve : le gilet chauffant de Yanis
def chauffage(x0=0.0, y0=0.0, doux=False, I=None, cor=False, W=2.6, H=1.6, legende=True):
    s = f"\\begin{{scope}}[shift={{({f(x0)},{f(y0)})}}]\n"
    s += dip(0, 0, 0, H, "pile") + dip(0, H, 1.1, H, "A") + com(0.72, H - 0.22, "north west")
    if doux:
        s += dip(1.1, H, W, H, "R") + noeud((1.1 + W) / 2, H - 0.28, "$R'$", "leg", "north")
    else:
        s += ligne((1.1, H), (W, H))
    s += dip(W, H, W, 0, "R") + ligne((W, 0), (0, 0))
    if I is not None:
        s += ecran(0.55, H + 0.55, f"${fr(I, 2) if I > 1 else fr(I)}$ A", col=VD if cor else "otInk")
    if legende:
        s += noeud(W + 0.3, H / 2, "élément\\\\chauffant", "leg", "west")
    return s + "\\end{scope}\n"


def thermistance(x0=0.0, y0=0.0, cor=False, W=2.6, H=1.6):
    s = f"\\begin{{scope}}[shift={{({f(x0)},{f(y0)})}}]\n"
    s += dip(0, 0, 0, H, "pile") + dip(0, H, 1.1, H, "A") + com(0.72, H - 0.22, "north west") + ligne((1.1, H), (W, H))
    s += dip(W, H, W, 0, "CTN") + ligne((W, 0), (0, 0))
    s += noeud(W + 0.58, H / 2, "thermistance", "leg", "west")
    if cor:
        I = X["Uc"] / (X["Rc_k"] * 1000)
        s += ecran(0.55, H + 0.55, f"${fr(I * 1000, 2)}$ mA", col=VD)
    return s + "\\end{scope}\n"


def x_contexte():
    s = chauffage()
    s += noeud(0.55, 0.8, f"${fr(X['U'])}$ V", LB, "west")
    s += thermistance(0.0, -2.6)
    s += noeud(0.55, -1.8, f"${fr(X['Uc'])}$ V", LB, "west")
    return fig(s)


def x1():
    s = dip(-1.2, 0, 1.2, 0, "R") + noeud(0, 0.3, "élément\\\\chauffant", "leg", "south")
    s += multimetre(2.4, 0.2, f"${fr(X['Re'])}$ $\\Omega$")
    s += "\\draw[black,line width=1.1pt,rounded corners=8pt] (2.05,-0.65) -- (2.05,-1.45) -- (1.2,-1.45) -- (1.2,0.0);\n"
    s += "\\draw[red!75!black,line width=1.1pt,rounded corners=8pt] (2.75,-0.65) -- (2.75,-1.85) -- (-1.2,-1.85) -- (-1.2,0.0);\n"
    s += noeud(3.35, 0.92, "ohmmètre", LN, "west")
    s += notes_coche(-1.5, -2.2, [("élément débranché de la batterie,", LV), ("ohmmètre branché à ses bornes", LV)])
    return fig(s)


def x2():
    s = chauffage(0.0, 0.0, False, None, legende=False) + noeud(1.3, -0.15, "« fort »", LG, "north")
    s += chauffage(3.7, 0.0, True, X["I_doux"], cor=True, legende=False) + noeud(5.0, -0.15, "« doux »", LG, "north")
    s += notes_coche(-0.3, -0.75, [("une résistance en plus, en série :", LV), (f"$I$ diminue : ${fr(X['I_doux'])}$ A en « doux »", LV)])
    return fig(s)


def x3():
    I = X["U"] / X["Re"]
    s = resistance_seule(f"${fr(X['Re'])}$ $\\Omega$", f"$U = {fr(X['U'])}$ V", f"$I = {fr(I, 2)}$ A", LV)
    s += notes_coche(-0.3, -0.85, [(f"$I = \\dfrac{{U}}{{R}} = \\dfrac{{{fr(X['U'])}}}{{{fr(X['Re'])}}} = {fr(I, 2)}$ A", LV)], pas=0.75)
    return fig(s)


def x4():
    Ue = X["Re"] * X["I_doux"]
    s = resistance_seule(f"${fr(X['Re'])}$ $\\Omega$", f"$U = {fr(Ue)}$ V", f"$I = {fr(X['I_doux'])}$ A")
    s = s.replace(f"legB,anchor=west] at (2.600,0.000) {{$U = {fr(Ue)}$ V}}", f"legV,anchor=west] at (2.600,0.000) {{$U = {fr(Ue)}$ V}}")
    s += notes_coche(-0.3, -0.85, [(f"$U = R \\times I = {fr(X['Re'])} \\times {fr(X['I_doux'])} = {fr(Ue)}$ V", LV)])
    s += notes(0.12, -1.45, [(f"résistance ajoutée : ${fr(X['U'])} - {fr(Ue)} = {fr(X['U'] - Ue)}$ V", LN)])
    return fig(s)


def x5():
    s = diagramme("élément\\\\chauffant", "électrique", [("thermique", True)]).replace("(-2.0,0)", "(-1.85,0)")
    s += notes_coche(0.0, -0.85, [("électrique → thermique :", LV), ("c’est l’effet Joule", LV)])
    return fig(s)


def x6():
    lignes = [["conducteur", "effet Joule"], ["élément chauffant", "chauffe : voulu"], ["résistance $R'$", "chauffe aussi"], ["fils de connexion", "chauffent un peu"]]
    s, w, bas = tableau(lignes, [3.2, 3.0], verts={(i, 1) for i in range(1, 4)})
    s += notes_coche(-0.3, bas - 0.25, [("le courant ne s’use pas : même", LV), ("intensité à l’entrée et à la sortie", LV)])
    return fig(s)


def x7():
    s = thermistance(0.0, 0.0, cor=True)
    s += noeud(0.55, 0.8, f"${fr(X['Uc'])}$ V", LB, "west")
    I = X["Uc"] / (X["Rc_k"] * 1000)
    s += notes(-0.3, -0.4, [(f"${fr(X['Rc_k'])}$ k$\\Omega$ $= {nb(X['Rc_k'] * 1000)}$ $\\Omega$", LN)])
    s += notes_coche(-0.3, -0.9, [(f"$I = {fr(X['Uc'])} \\div {nb(X['Rc_k'] * 1000)} = {nb(round(I, 5))}$ A", LV), (f"soit ${fr(I * 1000, 2)}$ mA", LV)])
    return fig(s)


def x8():
    def xm(v):
        return (v - 0.40) * KM
    s = f"\\draw[axe] (0,0) -- ({f(xm(0.56) + 0.35)},0);\n" + noeud(xm(0.56) + 0.4, 0, "$I$ (mA)", "leg", "west")
    for v in (0.40, 0.44, 0.48, 0.52, 0.56):
        s += f"\\draw[otInk!70,line width=0.6pt] ({f(xm(v))},-0.07) -- ({f(xm(v))},0.07);\n" + noeud(xm(v), -0.1, f"${fr(v, 2)}$", "leg", "north")
    I0 = X["Uc"] / (X["Rc_k"] * 1000) * 1000
    s += f"\\draw[otNavy,line width=1.2pt] ({f(xm(I0))},0) -- ({f(xm(I0))},0.45);\n" + noeud(xm(I0), 0.5, "avant", LN, "south")
    s += f"\\draw[red!70!black,line width=1.2pt,dashed] ({f(xm(X['seuil_mA']))},0) -- ({f(xm(X['seuil_mA']))},0.95);\n"
    s += noeud(xm(X["seuil_mA"]), 1.0, "seuil de coupure", LR, "south")
    s += f"\\draw[{VD},line width=1.2pt] ({f(xm(X['I_apres_mA']))},0) -- ({f(xm(X['I_apres_mA']))},0.45);\n" + noeud(xm(X["I_apres_mA"]), 0.5, "après", LV, "south")
    s += notes_coche(-0.3, -0.7, [("$I$ augmente : $R = U \\div I$ diminue,", LV), ("donc la température a monté", LV)])
    s += notes(0.12, -1.75, [(f"au-delà de ${fr(X['seuil_mA'], 2)}$ mA : chauffage coupé", LR)])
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
