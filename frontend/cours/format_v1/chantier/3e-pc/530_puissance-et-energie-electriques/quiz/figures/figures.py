# -*- coding: utf-8 -*-
r"""Figures du quiz « Puissance et énergie électriques » (physique-chimie 3e, notion 530).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : toutes les valeurs affichées sont recalculées ici (I = P ÷ U, E = P × t, conversions min → h → s,
Wh ↔ kWh ↔ J, coût = énergie × prix) et relues par verif_quiz.py ; barres et axes des durées à l'échelle.
Couleurs : énergie électrique en bleu, courant en rouge ; jamais de vert hors réponses ; énoncés sans vert et sans
réponse ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig530_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
fr, lab, plaque_sig, disjoncteur, radiateur, barres = _c.fr, _c.lab, _c.plaque_sig, _c.disjoncteur, _c.radiateur, _c.barres

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!80!black},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  rappel/.style={otMuted,line width=0.45pt},
  fil/.style={otInk!70,line width=1pt},
  tabT/.style={otMuted,line width=0.6pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  formule/.style={draw=otNavy,line width=0.9pt,fill=otNavy!5,rounded corners=3pt,inner sep=5pt,font=\otRegular\fontsize{12}{14}\selectfont,text=otNavy},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!4,rounded corners=3pt,inner sep=4pt,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=center},
  fleche/.style={otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB = "legV", "legO", "legN", "legG", "legR", "legB"
BLEU = "blue!50"                                            # énergie électrique
ROUGE = "red!60"                                            # courant

# ---------------------------------------------------------------- données relues par verif_quiz.py
A2 = {"P": 3.4, "durees": ((30, "$30$ min"), (60, "$1$ h"), (90, "$1$ h $30$ min"))}
A3 = {"P": 1380, "U": 230}
A4 = [("0,65 kW", 650), ("1 350 W", 1350), ("85 W", 85), ("0,07 kW", 70)]          # ordre de l'énoncé
A5 = {"cal": 16, "U": 230, "app": (("radiateur soufflant", 1750), ("fer à repasser", 2100))}
B2 = {"box_W": 11, "box_h": 24, "four_kW": 2.7, "four_min": 5}
B3 = {"P": 2.8, "h": 3, "min": 30}
B4 = [("$35 \\times 8$", 35, 8 * 3600, "Wh"), ("$2{,}1 \\times \\frac{20}{60}$", 2100, 20 * 60, "kWh"),
      ("$850 \\times 240$", 850, 240, "J"), ("$0{,}75 \\times 1{,}5$", 750, 1.5 * 3600, "kWh")]
B5 = {"r1": 18347, "r2": 18706, "prix": 0.25, "rad_kW": 1.4, "rad_h": 5, "jours": 31}
C2 = {"Ph": 42, "Pd": 7, "h": 3, "j": 30}
C3 = {"P": 2, "seuil": 10}
C5 = {"P": 2400, "min": 12}
X = {"P1": 920, "P2": 3450, "U": 230, "h": 8, "jours": 120, "prix": 0.25, "Pv": 400, "hv": 11, "h_reduit": 6, "min2": 18}
UNITE_J = {"J": 1, "Wh": 3600, "kWh": 3.6e6}


def f(v):
    return f"{v:.3f}"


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


def axe_duree(tmax, k, pas, unite, lab_unite, ombre, txt_ombre, st_ombre=LN):
    """Axe des durées à l'échelle (k cm par unité), segment [0 ; ombre] grisé en bleu (énergie électrique)."""
    L = tmax * k
    s = f"\\fill[blue!18] (0,0.06) rectangle ({f(ombre * k)},0.36);\n\\draw[blue!55!black,line width=0.6pt] (0,0.06) rectangle ({f(ombre * k)},0.36);\n"
    s += f"\\draw[axe] (0,0) -- ({f(L + 0.35)},0);\n" + noeud(L + 0.4, 0, lab_unite, "leg", "west")
    v = 0
    while v <= tmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(v * k)},0.06) -- ({f(v * k)},-0.06);\n" + noeud(v * k, -0.1, f"${v:g}$", "leg", "north")
        v += pas
    s += noeud(ombre * k / 2, 0.42, txt_ombre, st_ombre, "south")
    return s


def fer(x, y):
    """Fer à repasser, pointe à gauche ; semelle en bas (y)."""
    t = f"\\filldraw[fill=otInk!12,draw=otInk!65,line width=0.7pt] ({f(x - 0.8)},{f(y)}) -- ({f(x + 0.75)},{f(y)}) -- ({f(x + 0.75)},{f(y + 0.42)}) -- ({f(x - 0.15)},{f(y + 0.42)}) .. controls ({f(x - 0.5)},{f(y + 0.38)}) .. ({f(x - 0.8)},{f(y)}) -- cycle;\n"
    t += f"\\fill[otInk!55] ({f(x - 0.78)},{f(y)}) -- ({f(x + 0.75)},{f(y)}) -- ({f(x + 0.75)},{f(y + 0.07)}) -- ({f(x - 0.74)},{f(y + 0.07)}) -- cycle;\n"
    t += f"\\draw[otInk!65,line width=2.6pt,line cap=round,rounded corners=4pt] ({f(x + 0.5)},{f(y + 0.42)}) -- ({f(x + 0.5)},{f(y + 0.85)}) -- ({f(x - 0.25)},{f(y + 0.85)}) -- ({f(x - 0.15)},{f(y + 0.45)});\n"
    return t


def prise(x, y):
    return (f"\\filldraw[fill=white,draw=otInk!65,line width=0.6pt,rounded corners=1pt] ({f(x - 0.2)},{f(y - 0.28)}) rectangle ({f(x + 0.2)},{f(y)});\n"
            f"\\fill[otInk!70] ({f(x - 0.07)},{f(y - 0.14)}) circle (0.03) ({f(x + 0.07)},{f(y - 0.14)}) circle (0.03);\n")


def compteur_q(x, y, affichage):
    """Compteur électrique (sans vert : utilisable dans un énoncé)."""
    t = f"\\filldraw[fill=otInk!6,draw=otInk!60,line width=0.7pt,rounded corners=5pt] ({f(x - 1.05)},{f(y - 0.85)}) rectangle ({f(x + 1.05)},{f(y + 0.85)});\n"
    t += f"\\filldraw[fill=white,draw=otInk!60,line width=0.6pt,rounded corners=2pt] ({f(x - 0.92)},{f(y + 0.05)}) rectangle ({f(x + 0.92)},{f(y + 0.7)});\n"
    t += noeud(x, y + 0.375, affichage, "legP")
    t += f"\\filldraw[fill=otInk!25,draw=otInk!60] ({f(x)},{f(y - 0.3)}) circle (0.1);\n"
    t += f"\\fill[otInk!45,rounded corners=1pt] ({f(x - 0.6)},{f(y - 0.72)}) rectangle ({f(x + 0.6)},{f(y - 0.55)});\n"
    return t


def valeur_tex(t):
    r"""« 1 350 W » → « $1\,350$ W » ; « 0,65 kW » → « $0{,}65$ kW »."""
    nombre, unite = t.rsplit(" ", 1)
    return "$" + nombre.replace(",", "{,}").replace(" ", "\\,") + "$ " + unite


# ================================================================ quiz 1 : la puissance, P = U × I
def a1():
    lignes = [["grandeur", "unité"], ["tension $U$", "volt (V)"], ["intensité $I$", "ampère (A)"], ["puissance $P$", "watt (W)"], ["énergie $E$", "joule (J)"]]
    s, w, bas = tableau(lignes, [2.8, 2.6], verts={(3, 0), (3, 1)})
    s += notes_coche(-0.3, bas - 0.25, [("puissance : le watt ;", LV), ("$1$ kW $= 1\\,000$ W", LV)])
    return fig(s)


def a2():
    P = A2["P"]
    items = [(nom, P * m / 60, BLEU) for m, nom in A2["durees"]]
    s = noeud(1.5, 0.5, f"four de ${fr(P)}$ kW : énergie consommée", LN, "south")
    s += barres(items, 0.62, "kWh", nd=1)
    s += notes_coche(-2.0, -2.0, [("même puissance, énergie différente :", LV), ("$E = P \\times t$ dépend de la durée", LV)])
    return fig(s)


def a3():
    P, U = A3["P"], A3["U"]
    s = plaque_sig(1.3, 0.0, ["cafetière", "$230$ V $\\sim$ $50$ Hz", f"${fr(P, 0)}$ W"], w=2.6)
    s += notes(2.85, 0.45, [("$P$ en W, $U$ en V,", LN), ("$I$ en A", LN)])
    s += notes_coche(-0.3, -0.95, [(f"$I = \\dfrac{{P}}{{U}} = \\dfrac{{{fr(P, 0)}}}{{{U}}} = {P / U:g}$ A", LV)], pas=0.75)
    return fig(s)


def a4():
    tri = sorted(A4, key=lambda t: t[1])
    lignes = [["valeur", "en W"]] + [[valeur_tex(t), f"${fr(v, 0)}$"] for t, v in tri]
    s, w, bas = tableau(lignes, [2.6, 2.0], verts={(i, 1) for i in range(1, 5)})
    s += noeud(w + 0.15, (bas - 0.5) / 2 - 0.25, "de la plus\\\\petite\\\\à la plus\\\\grande", LG, "west")
    s += f"\\draw[otMuted,line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(w + 0.08)},-0.6) -- ({f(w + 0.08)},{f(bas + 0.1)});\n"
    s += notes_coche(-0.3, bas - 0.25, [("tout en W avant de comparer", LV)])
    return fig(s)


def a5(cor=False):
    (n1, P1), (n2, P2) = A5["app"]
    U, xr, xf, yw = A5["U"], 0.4, 3.6, 2.15
    s = disjoncteur(-1.7, yw, A5["cal"], coupe=cor) + f"\\draw[fil] (-1.45,{f(yw)}) -- ({f(xf)},{f(yw)});\n"
    s += noeud(1.0, yw + 0.12, f"secteur : ${U}$ V", LB, "south")
    for x in (xr, xf):
        s += f"\\draw[fil] ({f(x)},{f(yw)}) -- ({f(x)},1.75);\n" + prise(x, 1.75)
    s += f"\\fill[otInk] ({f(xr)},{f(yw)}) circle (0.05);\n"
    s += radiateur(xr, 0.0) + fer(xf, 0.1)
    for x, nom, P in ((xr, n1, P1), (xf, n2, P2)):
        t = f"{nom}\\\\${fr(P, 0)}$ W" + (f"\\\\\\textcolor{{{VD}}}{{$I \\approx {fr(P / U)}$ A}}" if cor else "")
        s += noeud(x, -0.2, t, "leg", "north")
    if cor:
        tot = (P1 + P2) / U
        s += notes_coche(-1.9, -1.55, [(f"$I \\approx {fr(P1 / U)} + {fr(P2 / U)} = {fr(tot)}$ A $> {A5['cal']}$ A :", LV), ("le disjoncteur coupe", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ================================================================ quiz 2 : l'énergie, le compteur et la facture
def b1():
    s = noeud(2.4, 0.0, "$E = P \\times t$", "formule")
    s += notes(-0.3, -0.6, [("$E$ : énergie reçue par l’appareil", LN), ("$P$ : sa puissance", LN), ("$t$ : sa durée de fonctionnement", LN)])
    s += notes_coche(-0.3, -2.1, [("plus de puissance ou plus de temps :", LV), ("plus d’énergie", LV)])
    return fig(s)


def b2():
    eb = B2["box_W"] * B2["box_h"]
    ef = B2["four_kW"] * 1000 * B2["four_min"] / 60
    s = barres([("box", eb, BLEU), ("four", ef, BLEU)], 0.012, "Wh")
    s += notes(-1.0, -1.15, [(f"box : ${B2['box_W']}$ W $\\times {B2['box_h']}$ h $= {fr(eb, 0)}$ Wh", LN),
                             (f"four : ${fr(B2['four_kW'] * 1000, 0)}$ W $\\times \\frac{{{B2['four_min']}}}{{60}}$ h $= {fr(ef, 0)}$ Wh", LN)])
    s += notes_coche(-1.4, -2.2, [(f"${fr(eb, 0)} > {fr(ef, 0)}$ : la box consomme plus", LV)])
    return fig(s)


def b3():
    t = B3["h"] + B3["min"] / 60
    s = axe_duree(4, 1.35, 1, "h", "$t$ (h)", t, f"${B3['h']}$ h ${B3['min']}$ min $= {fr(t)}$ h")
    s += notes(-0.3, -0.75, [(f"${B3['min']}$ min $= \\frac{{{B3['min']}}}{{60}}$ h $= {fr(B3['min'] / 60)}$ h, pas $0{{,}}{B3['min']}$ h", LR)])
    s += notes_coche(-0.3, -1.35, [(f"$E = {fr(B3['P'])} \\times {fr(t)} = {fr(B3['P'] * t)}$ kWh", LV)])
    return fig(s)


def resultat_b4(c):
    _, P, t, u = c
    return P * t / UNITE_J[u]


def ecrit_b4(c):
    v, u = resultat_b4(c), c[3]
    nd = 0 if abs(v - round(v)) < 1e-9 else (1 if abs(v * 10 - round(v * 10)) < 1e-9 else 3)
    return f"${fr(v, nd)}$ {u}"


def b4():
    lignes = [["calcul de $E = P \\times t$", "énergie"]] + [[c[0], ecrit_b4(c)] for c in B4]
    s, w, bas = tableau(lignes, [3.6, 2.4], h=0.55, verts={(i, 1) for i in range(1, 5)})
    s += notes(-0.3, bas - 0.25, [("W $\\times$ h $\\to$ Wh ; kW $\\times$ h $\\to$ kWh", LN)])
    s += notes_coche(-0.3, bas - 0.75, [("W $\\times$ s $\\to$ J", LV)])
    return fig(s)


def b5(cor=False):
    s = compteur_q(0.0, 0.0, f"${fr(B5['r1'], 0)}$ kWh") + noeud(0.0, 0.95, "$1^{\\text{er}}$ mars", "leg", "south")
    s += compteur_q(3.5, 0.0, f"${fr(B5['r2'], 0)}$ kWh") + noeud(3.5, 0.95, "$1^{\\text{er}}$ avril", "leg", "south")
    s += f"\\draw[fleche] (1.2,0.0) -- (2.3,0.0);\n" + noeud(1.75, -0.12, "mars", LG, "north")
    if cor:
        d = B5["r2"] - B5["r1"]
        rad = B5["rad_kW"] * B5["rad_h"] * B5["jours"]
        s += notes_coche(-1.2, -1.15, [(f"${fr(B5['r2'], 0)} - {fr(B5['r1'], 0)} = {d}$ kWh", LV), (f"${d} \\times {fr(B5['prix'], 2)} \\approx {round(d * B5['prix'])}$ €", LV)])
        s += notes(-0.78, -2.25, [(f"radiateur : ${fr(B5['rad_kW'])} \\times {B5['rad_h']} \\times {B5['jours']} = {fr(rad, 0)}$ kWh", LN), (f"plus que la moitié : ${d} \\div 2 \\approx {fr(d / 2)}$ kWh", LN)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_enonce"] = b5()
FIGURES["b5_corrige"] = b5(cor=True)


# ================================================================ quiz 3 : économiser, bien choisir ses unités
def c1():
    s = noeud(2.5, 0.0, "$E = P \\times t$", "formule")
    s += noeud(1.1, -0.65, "$P$ plus petite :\\\\appareil moins\\\\puissant", LN, "north")
    s += noeud(3.9, -0.65, "$t$ plus courte :\\\\éteindre, ne pas\\\\laisser en veille", LN, "north")
    s += notes_coche(-0.3, -2.25, [("moins de puissance ou de temps :", LV), ("moins d’énergie consommée", LV)])
    return fig(s)


def c2():
    eh = C2["Ph"] * C2["h"] * C2["j"]
    ed = C2["Pd"] * C2["h"] * C2["j"]
    s = noeud(1.2, 0.5, f"en ${C2['j']}$ jours, ${C2['h']}$ h par jour", LN, "south")
    s += barres([("halogène", eh / 1000, BLEU), ("DEL", ed / 1000, BLEU)], 0.95, "kWh", nd=2)
    s += notes(-1.6, -1.15, [(f"halogène : ${C2['Ph']} \\times {C2['h']} \\times {C2['j']} = {fr(eh, 0)}$ Wh", LN),
                             (f"DEL : ${C2['Pd']} \\times {C2['h']} \\times {C2['j']} = {fr(ed, 0)}$ Wh", LN)])
    s += notes_coche(-2.0, -2.2, [(f"économie : ${fr(eh, 0)} - {fr(ed, 0)} = {fr(eh - ed, 0)}$ Wh", LV), (f"soit ${fr((eh - ed) / 1000, 2)}$ kWh", LV)])
    return fig(s)


def c3():
    e = C3["P"] * 24 * 365 / 1000
    k = 0.2
    s = barres([("veille", e, BLEU)], k, "kWh", nd=1)
    xs = C3["seuil"] * k
    s += f"\\draw[red!70!black,line width=1pt,dashed] ({f(xs)},-0.45) -- ({f(xs)},0.45);\n" + noeud(xs, 0.5, f"${C3['seuil']}$ kWh", LR, "south")
    s += notes(-1.2, -0.75, [(f"${C3['P']}$ W $\\times 24$ h $\\times 365$ j $= {fr(e * 1000, 0)}$ Wh", LN)])
    s += notes_coche(-1.6, -1.3, [(f"${fr(e)}$ kWh $> {C3['seuil']}$ kWh :", LV), ("l’affirmation est fausse", LV)])
    return fig(s)


def c4():
    lignes = [["$P$ en", "$t$ en", "$E$ en"], ["W", "s", "J"], ["W", "h", "Wh"], ["kW", "h", "kWh"]]
    s, w, bas = tableau(lignes, [1.7, 1.7, 1.7], verts={(1, 0), (1, 1), (1, 2)})
    s += notes(-0.3, bas - 0.25, [("$1$ Wh $= 3\\,600$ J", LN)])
    s += notes_coche(-0.3, bas - 0.75, [("des joules : des watts et des secondes", LV)])
    return fig(s)


def c5():
    P, m = C5["P"], C5["min"]
    ts, th = m * 60, m / 60
    eJ, ekWh = P * ts, P / 1000 * th
    s = notes(-0.3, 0.0, [(f"${m}$ min $= {m} \\times 60 = {ts}$ s", LN), (f"${m}$ min $= \\frac{{{m}}}{{60}}$ h $= {fr(th)}$ h", LN)])
    s += notes_coche(-0.3, -1.1, [(f"${fr(P, 0)} \\times {ts} = {fr(eJ, 0)}$ J", LV), (f"${fr(P / 1000)} \\times {fr(th)} = {fr(ekWh, 2)}$ kWh", LV),
                                  (f"${fr(ekWh, 2)} \\times 3{{,}}6 \\times 10^{{6}} = {fr(ekWh * 3.6e6, 0)}$ J", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ================================================================ épreuve : la piscine de Mathéo
def plaques(cor=False):
    s = plaque_sig(1.65, 0.0, ["pompe de filtration", "$230$ V $\\sim$ $50$ Hz", f"${fr(X['P1'], 0)}$ W"], w=3.3)
    s += plaque_sig(5.25, 0.0, ["pompe à chaleur", "$230$ V $\\sim$ $50$ Hz", f"${fr(X['P2'], 0)}$ W"], w=3.3)
    return s


def x_contexte():
    return fig(plaques())


def x1():
    s = plaque_sig(1.65, 0.0, ["pompe de filtration", "$230$ V $\\sim$ $50$ Hz", f"${fr(X['P1'], 0)}$ W"], w=3.3)
    s += notes(-0.3, -0.85, [("$230$ V : tension nominale", LB), ("$50$ Hz : fréquence du secteur", LG)])
    s += notes_coche(-0.3, -1.85, [(f"${fr(X['P1'], 0)}$ W : puissance nominale,", LV), ("reçue en fonctionnement normal", LV)])
    return fig(s)


def x2():
    U = X["U"]
    i1, i2 = X["P1"] / U, X["P2"] / U
    s = barres([("filtration", i1, ROUGE), ("pompe à chaleur", i2, ROUGE)], 0.18, "A")
    s += notes(-2.5, -1.15, [(f"$I = P \\div U$ : ${fr(X['P1'], 0)} \\div {U} = {i1:g}$ A", LN), (f"et ${fr(X['P2'], 0)} \\div {U} = {i2:g}$ A", LN)])
    s += notes_coche(-2.75, -2.2, [("même tension : plus de puissance,", LV), ("donc plus d’intensité", LV)])
    return fig(s)


def x3():
    P = X["P1"] / 1000
    s = axe_duree(24, 0.24, 4, "h", "$t$ (h)", X["h"], f"${X['h']}$ h de filtration")
    s += notes(-0.3, -0.75, [(f"${fr(X['P1'], 0)}$ W $= {fr(P, 2)}$ kW", LN)])
    s += notes_coche(-0.3, -1.25, [(f"$E = {fr(P, 2)} \\times {X['h']} = {fr(P * X['h'], 2)}$ kWh", LV)])
    return fig(s)


def x4():
    e = X["P1"] / 1000 * X["h"]
    es = e * X["jours"]
    s = noeud(1.6, 0.0, f"par jour : ${fr(e, 2)}$ kWh", "boite")
    s += f"\\draw[fleche] (1.6,-0.35) -- (1.6,-1.0);\n" + noeud(1.75, -0.68, f"$\\times {X['jours']}$ jours", LN, "west")
    s += noeud(1.6, -1.35, f"saison : ${fr(es, 1)}$ kWh", "boite")
    s += f"\\draw[fleche] (1.6,-1.7) -- (1.6,-2.35);\n" + noeud(1.75, -2.03, f"$\\times {fr(X['prix'], 2)}$ € par kWh", LN, "west")
    s += noeud(1.6, -2.7, f"coût : ${fr(es * X['prix'], 1)}$ € $\\approx {round(es * X['prix'])}$ €", f"boite,text={VD},draw={VD}")
    return fig(s)


def x5():
    P = X["P1"] / 1000
    s = noeud(2.4, 0.0, "$E = P \\times t$", "formule")
    s += notes_coche(-0.3, -0.6, [(f"$t$ : ${X['h']}$ h $\\to {X['h_reduit']}$ h par jour", LV), (f"$E$ : ${fr(P * X['h'], 2)} \\to {fr(P * X['h_reduit'], 2)}$ kWh par jour", LV)])
    s += notes(0.12, -1.75, [("heures creuses : même énergie,", LN), ("seule la facture baisse", LN)])
    return fig(s)


def x6():
    e1 = X["P1"] / 1000 * X["h"]
    e2 = X["Pv"] / 1000 * X["hv"]
    eco = e1 - e2
    s = barres([("pompe actuelle", e1, BLEU), ("vitesse variable", e2, BLEU)], 0.3, "kWh", nd=2)
    s += notes(-2.28, -1.15, [(f"${fr(X['Pv'] / 1000)} \\times {X['hv']} = {fr(e2)}$ kWh par jour", LN)])
    s += notes_coche(-2.7, -1.7, [(f"économie : ${fr(e1, 2)} - {fr(e2)} = {fr(eco, 2)}$ kWh par jour", LV),
                                  (f"${fr(eco, 2)} \\times {X['jours']} \\times {fr(X['prix'], 2)} = {fr(eco * X['jours'] * X['prix'], 1)}$ €", LV)])
    return fig(s)


def x7():
    m = X["min2"]
    th = m / 60
    s = axe_duree(60, 0.085, 10, "min", "$t$ (min)", m, f"${m}$ min $= {fr(th)}$ h")
    s += notes(-0.3, -0.75, [(f"${m}$ min $= \\frac{{{m}}}{{60}}$ h, pas $0{{,}}{m}$ h", LR)])
    s += notes_coche(-0.3, -1.35, [(f"$E = {fr(X['P2'] / 1000, 2)} \\times {fr(th)} = {fr(X['P2'] / 1000 * th, 3)}$ kWh", LV)])
    return fig(s)


def x8():
    m = X["min2"]
    ekWh = X["P2"] / 1000 * m / 60
    s = notes(-0.3, 0.0, [("$1$ kWh $= 3{,}6 \\times 10^{6}$ J", LN)])
    s += notes_coche(-0.3, -0.55, [(f"${fr(ekWh, 3)} \\times 3{{,}}6 \\times 10^{{6}} = {fr(ekWh * 3.6, 3)} \\times 10^{{6}}$ J", LV)])
    s += notes(-0.3, -1.25, [("vérification en watts et en secondes :", LN), (f"${fr(X['P2'], 0)}$ W $\\times {fr(m * 60, 0)}$ s $= {fr(X['P2'] * m * 60, 0)}$ J", LN)])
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
