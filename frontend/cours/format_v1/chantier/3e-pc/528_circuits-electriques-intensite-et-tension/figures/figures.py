# -*- coding: utf-8 -*-
"""Figures de la notion « Circuits électriques : intensité et tension » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- symboles normalisés du collège : pile (trait long et fin = borne +, trait court et épais = borne −), lampe (cercle
  et croix), moteur (cercle et M), interrupteur ouvert ou fermé, DEL (triangle dans le sens passant, deux flèches
  de lumière), résistance (rectangle), fusible, ampèremètre EN SÉRIE, voltmètre EN DÉRIVATION ;
- sens conventionnel du courant : il sort par la borne + du générateur ; borne COM des appareils vers la borne − ;
- valeurs relues par verif_528.py : loi des nœuds, unicité de l'intensité en série, additivité des tensions en série,
  égalité des tensions en dérivation ;
- les schémas d'énoncé ne portent jamais la réponse.
"""
import math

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
  ecran/.style={draw=otInk!70,line width=0.6pt,fill=green!6,rounded corners=1.5pt,inner sep=2.2pt,font=\otRegular\fontsize{9}{11}\selectfont},
}
"""

FIGURES = {}


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def pt(x, y, col="otInk", r=0.055):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def ligne(*pts, st="fil"):
    return f"\\draw[{st}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";\n"


def ecran(x, y, txt, ancre="center", col="otInk"):
    return f"\\node[ecran,anchor={ancre},text={col}] at ({x:.3f},{y:.3f}) {{{txt}}};\n"


def num(x, y, n):
    return f"\\node[num] at ({x:.3f},{y:.3f}) {{{n}}};\n"


# ====================================================================== dipôles (axe local x : de (x1, y1) vers (x2, y2))
DEMI = {"pile": (0.08, 0.08), "R": (0.45, 0.45), "F": (0.35, 0.35), "L": (0.25, 0.25), "M": (0.3, 0.3), "A": (0.3, 0.3),
        "V": (0.3, 0.3), "K": (0.3, 0.3), "Kf": (0.3, 0.3), "DEL": (0.18, 0.14), "GPS": (0.45, 0.45)}


def corps(kind, txt="", allumee=False, cote=1):
    c = cote
    if kind == "pile":
        return ("\\draw[otInk!90,line width=0.9pt] (0.08,-0.34) -- (0.08,0.34);\n"
                "\\draw[otInk!90,line width=2.6pt] (-0.08,-0.18) -- (-0.08,0.18);\n"
                f"\\node[legR,inner sep=0pt] at (0.27,{0.38 * c:.2f}) {{$+$}};\n"
                f"\\node[legB,inner sep=0pt] at (-0.27,{0.38 * c:.2f}) {{$-$}};\n")
    if kind in ("R", "GPS"):
        s = "\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
        return s
    if kind == "F":
        return "\\draw[fil,fill=white] (-0.35,-0.12) rectangle (0.35,0.12);\n\\draw[fil] (-0.35,0) -- (0.35,0);\n"
    if kind == "L":
        s = ("\\draw[fil,fill=white] (0,0) circle (0.25);\n"
             "\\draw[fil] (-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177);\n")
        if allumee:
            for a in (40, 140, 220, 320):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                s += f"\\draw[otOrange,line width=0.9pt,line cap=round] ({0.33 * ca:.3f},{0.33 * sa:.3f}) -- ({0.47 * ca:.3f},{0.47 * sa:.3f});\n"
        return s
    if kind in ("M", "A", "V"):
        return f"\\draw[fil,fill=white] (0,0) circle (0.3);\n\\node[leg,inner sep=0pt] at (0,0) {{{kind}}};\n"
    if kind == "K":
        return ("\\draw[fil,line cap=round] (-0.3,0) -- (0.22,0.3);\n"
                "\\fill[otInk] (-0.3,0) circle (0.05);\n\\draw[fil,fill=white] (0.3,0) circle (0.05);\n")
    if kind == "Kf":
        return ("\\draw[fil] (-0.3,0) -- (0.3,0);\n"
                "\\fill[otInk] (-0.3,0) circle (0.05);\n\\fill[otInk] (0.3,0) circle (0.05);\n")
    if kind == "DEL":
        s = ("\\draw[fil,fill=white,line join=round] (-0.18,-0.2) -- (-0.18,0.2) -- (0.14,0) -- cycle;\n"
             "\\draw[fil] (0.14,-0.2) -- (0.14,0.2);\n")
        for dx in (-0.06, 0.08):
            s += (f"\\draw[otOrange!85!black,line width=0.7pt,-{{Stealth[length=1.4mm]}}] ({dx:.2f},{0.25 * c:.2f}) -- "
                  f"({dx + 0.17:.2f},{0.48 * c:.2f});\n")
        return s
    raise ValueError(kind)


def dip(x1, y1, x2, y2, kind, txt="", allumee=False, cote=1, pointille=False):
    """Dipôle au milieu du segment ; pour la pile, la borne + est du côté de (x2, y2) ; cote = côté des signes et
    des flèches de lumière (+1 : à gauche du sens x1 → x2)."""
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    h1, h2 = DEMI[kind]
    ang = math.degrees(math.atan2(uy, ux))
    s = f"\\draw[fil] ({x1:.3f},{y1:.3f}) -- ({cx - ux * h1:.3f},{cy - uy * h1:.3f}) ({cx + ux * h2:.3f},{cy + uy * h2:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    c = corps(kind, txt, allumee, cote)
    if pointille:
        c = c.replace("[fil,fill=white]", "[otMuted,line width=0.8pt,dash pattern=on 2pt off 1.5pt,fill=white]").replace("[fil]", "[otMuted,line width=0.8pt]")
    s += f"\\begin{{scope}}[shift={{({cx:.3f},{cy:.3f})}},rotate={ang:.1f}]\n" + c + "\\end{scope}\n"
    return s


def I_fl(x, y, sens, txt="", ancre=None, st="legR", d=0.14):
    """Flèche de courant posée sur le fil en (x, y) ; sens parmi d, g, h, b."""
    dx, dy = {"d": (1, 0), "g": (-1, 0), "h": (0, 1), "b": (0, -1)}[sens]
    s = f"\\draw[courant] ({x - dx * 0.2:.3f},{y - dy * 0.2:.3f}) -- ({x + dx * 0.2:.3f},{y + dy * 0.2:.3f});\n"
    if txt:
        ox, oy = {"south": (0, d), "north": (0, -d), "west": (d, 0), "east": (-d, 0)}[ancre]
        s += lab(x + ox, y + oy, txt, st, ancre)
    return s


def com(x, y, ancre="north"):
    return f"\\node[leg,anchor={ancre},font=\\otRegular\\fontsize{{7.5}}{{9}}\\selectfont,text=otMuted] at ({x:.3f},{y:.3f}) {{COM}};\n"


# ====================================================================== cours 1 : les symboles normalisés
SYMBOLES = [("pile", "pile"), ("L", "lampe"), ("M", "moteur"),
            ("K", "interrupteur\\\\ouvert"), ("Kf", "interrupteur\\\\fermé"), ("DEL", "diode\\\\électroluminescente"),
            ("R", "résistance"), ("A", "ampèremètre"), ("V", "voltmètre")]


def symboles():
    s = ""
    for k, (kind, nom) in enumerate(SYMBOLES):
        x, y = 3.0 * (k % 3), -1.9 * (k // 3)
        s += dip(x - 0.75, y, x + 0.75, y, kind)
        s += lab(x, y - 0.5, nom, "leg", "north")
    return s


FIGURES["c_symboles"] = tikz(symboles())


# ====================================================================== cours 2 : série ou dérivation
def serie(x0=0.0, W=2.6, H=1.8, kinds=("L", "L"), noms=("$L_1$", "$L_2$"), allumees=False, inter=None):
    s = dip(x0, 0, x0, H, "pile")
    s += dip(x0, H, x0 + W, H, kinds[0], allumee=allumees)
    s += dip(x0 + W, H, x0 + W, 0, kinds[1], allumee=allumees, cote=-1)
    s += dip(x0 + W, 0, x0, 0, inter) if inter else ligne((x0 + W, 0), (x0, 0))
    if noms:
        s += lab(x0 + W / 2, H - 0.5, noms[0], "leg", "north") + lab(x0 + W - 0.45, H / 2, noms[1], "leg", "east")
    return s


def derivation(x0=0.0, W1=1.6, W2=1.6, H=1.8, kinds=("L", "L"), noms=("$L_1$", "$L_2$"), allumees=(False, False), noeuds=True):
    xa, xb = x0 + W1, x0 + W1 + W2
    s = dip(x0, 0, x0, H, "pile")
    s += ligne((x0, H), (xb, H))
    s += dip(xa, H, xa, 0, kinds[0], allumee=allumees[0], cote=-1)
    s += dip(xb, H, xb, 0, kinds[1], allumee=allumees[1], cote=-1)
    s += ligne((xb, 0), (x0, 0))
    s += pt(xa, H) + pt(xa, 0)
    if noeuds:
        s += lab(xa, H + 0.08, "N", "leg", "south") + lab(xa, -0.08, "M", "leg", "north")
    if noms:
        s += lab(xa - 0.42, H / 2, noms[0], "leg", "east") + lab(xb - 0.42, H / 2, noms[1], "leg", "east")
    return s


FIGURES["c_serie_derivation"] = tikz(
    serie(0.0), lab(1.3, 2.25, "en série", "legN", "south"), lab(1.3, -0.3, "une seule boucle", "legG", "north"),
    derivation(4.3), lab(5.9, 2.4, "en dérivation", "legN", "south"), lab(5.9, -0.45, "deux boucles", "legG", "north"))


# ====================================================================== cours 3 : brancher un ampèremètre et un voltmètre
def mesure_c():
    H, W = 2.0, 2.6
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, W, H, "A") + com(1.62, H - 0.22, "north west")
    s += dip(W, H, W, 0, "L", allumee=True, cote=-1)
    s += ligne((W, 0), (0, 0))
    s += I_fl(0.45, H, "d", "$I$", "south")
    s += ligne((W, 1.62), (W + 1.1, 1.62), (W + 1.1, 1.3)) + dip(W + 1.1, 1.3, W + 1.1, 0.7, "V")
    s += ligne((W + 1.1, 0.7), (W + 1.1, 0.38), (W, 0.38)) + pt(W, 1.62) + pt(W, 0.38)
    s += com(W + 1.25, 0.62, "north west")
    s += lab(1.3, H + 0.45, "ampèremètre en série", "legN", "south")
    s += lab(W + 1.5, 1.0, "voltmètre\\\\en dérivation", "legN", "west")
    s += lab(W - 0.45, 1.0, "$L$", "leg", "east")
    return s


FIGURES["c_mesure"] = tikz(mesure_c())


# ====================================================================== cours 4 : la loi des nœuds
C_NOEUDS = (0.30, 0.18, 0.12)          # I, I1, I2 (A)


def noeuds_c():
    I, I1, I2 = C_NOEUDS
    s = derivation(0.0, W1=2.0, W2=2.3, H=2.0, allumees=(True, True))
    s += I_fl(0.75, 2.0, "d", f"$I = {fr(I, 2)}$ A", "south")
    s += I_fl(2.0, 1.6, "b", f"$I_1 = {fr(I1, 2)}$ A", "west")
    s += I_fl(4.3, 1.6, "b", f"$I_2 = {fr(I2, 2)}$ A", "west")
    s += lab(2.1, -0.55, "loi des nœuds : $I = I_1 + I_2$", "legN", "north")
    return s


FIGURES["c_noeuds"] = tikz(noeuds_c())


# ====================================================================== cours 5 : les tensions en série et en dérivation
C_SERIE = (6.0, 3.5, 2.5)              # U_G, U_1, U_2 (V)
C_DERIV = 4.5


def tensions_c():
    UG, U1, U2 = C_SERIE
    s = serie(0.0, W=3.0, H=1.8, noms=None)
    s += lab(-0.55, 0.9, f"$U_G = {fr(UG)}$ V", "legB", "east")
    s += lab(1.5, 2.15, f"$U_1 = {fr(U1)}$ V", "legB", "south")
    s += lab(3.4, 0.9, f"$U_2 = {fr(U2)}$ V", "legB", "west")
    s += lab(1.5, -0.3, "en série : $U_G = U_1 + U_2$", "legN", "north")
    d = derivation(0.0, W1=1.3, W2=2.8, H=1.8, noeuds=False, noms=None)
    s += "\\begin{scope}[yshift=-3.3cm]\n" + d
    s += lab(-0.55, 0.9, f"$U_G = {fr(C_DERIV)}$ V", "legB", "east")
    s += lab(1.68, 0.9, f"$U_1 = {fr(C_DERIV)}$ V", "legB", "west")
    s += lab(4.48, 0.9, f"$U_2 = {fr(C_DERIV)}$ V", "legB", "west")
    s += lab(2.1, -0.3, "en dérivation : $U_G = U_1 = U_2$", "legN", "north") + "\\end{scope}\n"
    return s


FIGURES["c_tensions"] = tikz(tensions_c())


# ====================================================================== exercice 1 : reconnaître les dipôles
def ex1(cor=False):
    W, H = 3.4, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.8, H, "Kf" if cor else "K")
    s += dip(1.8, H, W, H, "L", allumee=cor)
    s += dip(W, H, W, 0, "M", cote=-1)
    s += ligne((W, 0), (0, 0))
    if cor:
        s += lab(-0.6, 1.0, "pile", "legV", "east") + lab(0.9, 2.15, "interrupteur\\\\fermé", "legV", "south")
        s += lab(2.6, 2.42, "lampe", "legV", "south") + lab(3.8, 1.0, "moteur", "legV", "west")
        s += I_fl(1.2, 0.0, "g") + I_fl(W, 0.55, "b") + I_fl(1.55, H, "d")
        s += lab(1.7, -0.3, "une seule boucle : circuit en série", "legG", "north")
    else:
        s += num(-0.8, 1.0, 1) + num(0.9, 2.55, 2) + num(2.6, 2.55, 3) + num(4.0, 1.0, 4)
    return tikz(s)


FIGURES["en1_dipoles"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)


# ====================================================================== exercice 2 : série ou dérivation ?
def echelle(x0=0.0, H=1.8, boucles=False):
    """Circuit C : deux branches horizontales entre deux montants (dérivation dessinée « en échelle »)."""
    xg, xd = x0 + 0.6, x0 + 2.6
    s = ""
    if boucles:
        s += (f"\\draw[green!55!black,line width=4pt,opacity=0.35,line join=round] ({x0:.2f},0) -- ({x0:.2f},{H}) -- ({xd:.2f},{H}) -- ({xd:.2f},0) -- cycle;\n"
              f"\\draw[otOrange,line width=4pt,opacity=0.4,line join=round] ({x0 + 0.08:.2f},0.08) -- ({x0 + 0.08:.2f},{H - 0.08}) -- ({xg - 0.08:.2f},{H - 0.08}) -- ({xg - 0.08:.2f},{0.9 - 0.08}) -- ({xd - 0.08:.2f},{0.9 - 0.08}) -- ({xd - 0.08:.2f},0.08) -- cycle;\n")
    s += dip(x0, 0, x0, H, "pile")
    s += ligne((x0, H), (xg, H))
    s += dip(xg, H, xd, H, "L")
    s += ligne((xg, H), (xg, 0.9)) + dip(xg, 0.9, xd, 0.9, "M")
    s += ligne((xd, H), (xd, 0), (x0, 0)) + pt(xg, H) + pt(xd, 0.9)
    s += lab((xg + xd) / 2, H + 0.32, "$L_1$", "leg", "south")
    return s


def boucles_serie(x0, W, H):
    return f"\\draw[green!55!black,line width=4pt,opacity=0.35,line join=round] ({x0:.2f},0) -- ({x0:.2f},{H}) -- ({x0 + W:.2f},{H}) -- ({x0 + W:.2f},0) -- cycle;\n"


def boucles_deriv(x0, W1, W2, H):
    xa, xb = x0 + W1, x0 + W1 + W2
    return (f"\\draw[green!55!black,line width=4pt,opacity=0.35,line join=round] ({x0:.2f},0) -- ({x0:.2f},{H}) -- ({xa:.2f},{H}) -- ({xa:.2f},0) -- cycle;\n"
            f"\\draw[otOrange,line width=4pt,opacity=0.4,line join=round] ({x0 + 0.08:.2f},0.08) -- ({x0 + 0.08:.2f},{H - 0.08}) -- ({xb - 0.08:.2f},{H - 0.08}) -- ({xb - 0.08:.2f},0.08) -- cycle;\n")


def ex2(cor=False):
    s = ""
    if cor:
        s += boucles_serie(0.0, 2.4, 1.8) + boucles_deriv(4.2, 1.5, 1.5, 1.8)
    s += serie(0.0, W=2.4, H=1.8)
    s += derivation(4.2, W1=1.5, W2=1.5, H=1.8, noeuds=False)
    s += lab(1.2, 2.3, "circuit A", "legN", "south") + lab(5.7, 2.3, "circuit B", "legN", "south")
    y0 = -3.9
    s += f"\\begin{{scope}}[xshift=1.6cm,yshift={y0}cm]\n" + echelle(0.0, boucles=cor) + lab(1.3, 2.55, "circuit C", "legN", "south") + "\\end{scope}\n"
    if cor:
        s += lab(1.2, -0.3, "1 boucle : série", "legV", "north") + lab(5.7, -0.3, "2 boucles : dérivation", "legV", "north")
        s += lab(2.9, y0 - 0.3, "2 boucles : dérivation", "legV", "north")
    return tikz(s)


FIGURES["en2_circuits"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : mesurer une intensité
I3 = 0.25


def ex3(cor=False):
    W, H = 2.8, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.8, H, "A") + com(1.22, H - 0.22, "north west")
    s += ligne((1.8, H), (W, H)) + dip(W, H, W, 0, "L", allumee=True, cote=-1)
    s += ligne((W, 0), (2.0, 0)) + dip(2.0, 0, 0.6, 0, "A", pointille=not cor) + ligne((0.6, 0), (0, 0))
    s += num(0.9, H + 0.95, 1) + num(1.45, -1.05, 2)
    s += ecran(0.9, H + 0.5, f"${fr(I3, 2)}$ A")
    s += ecran(1.45, -0.6, f"${fr(I3, 2)}$ A" if cor else "?", col="otGreenDark" if cor else "otInk")
    s += lab(W - 0.45, 1.0, "$L$", "leg", "east")
    if cor:
        s += com(0.95, -0.12, "north east") + I_fl(2.3, H, "d") + I_fl(W, 0.55, "b")
        s += lab(W + 0.6, 1.0, "même intensité\\\\partout en série", "legV", "west")
    return tikz(s)


FIGURES["en3_ampere"] = ex3()
FIGURES["ex3_cor"] = ex3(cor=True)


# ====================================================================== exercice 4 : la maquette de train (loi des nœuds)
I4, I4_L = 0.45, 0.12


def ex4(cor=False):
    H, xa, xb = 2.4, 2.0, 4.6
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, xa, H, "A") + ligne((xa, H), (xb, H))
    for x, kind, nom in ((xa, "L", "lampadaire"), (xb, "M", "locomotive")):
        s += dip(x, H, x, 1.2, "A") + dip(x, 1.2, x, 0, kind, allumee=(kind == "L"), cote=-1)
        s += lab(x, -0.12, nom, "legG", "north")
    s += ligne((xb, 0), (0, 0)) + pt(xa, H) + pt(xa, 0)
    s += ecran(1.0, H + 0.52, f"${fr(I4, 2)}$ A")
    s += ecran(xa + 0.42, 1.8, f"${fr(I4_L, 2)}$ A", "west")
    s += ecran(xb + 0.42, 1.8, f"${fr(I4 - I4_L, 2)}$ A" if cor else "?", "west", "otGreenDark" if cor else "otInk")
    s += lab(0.45, H + 0.52, "$A$", "legN", "east") + lab(xa - 0.42, 1.8, "$A_1$", "legN", "east") + lab(xb - 0.42, 1.8, "$A_2$", "legN", "east")
    if cor:
        s += lab(2.3, -0.7, "loi des nœuds : $0{,}45 = 0{,}12 + 0{,}33$", "legV", "north")
    return tikz(s)


FIGURES["en4_train"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : additivité des tensions
U5_G, U5_M = 9.0, 5.6


def ex5(cor=False):
    W, H = 3.4, 2.2
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.4, H, "Kf") + lab(0.7, H + 0.12, "$K$", "leg", "south")
    s += dip(1.4, H, W, H, "L")
    s += dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += lab(-0.55, 1.1, f"$U_G = {fr(U5_G)}$ V", "legB", "east")
    s += lab(W + 0.45, 1.1, f"$U_M = {fr(U5_M)}$ V", "legB", "west")
    s += lab(2.4, H - 0.4, "$L$", "leg", "north")
    if cor:
        s += ligne((1.9, H), (1.9, H + 0.8), (2.1, H + 0.8)) + dip(2.1, H + 0.8, 2.7, H + 0.8, "V")
        s += ligne((2.7, H + 0.8), (2.9, H + 0.8), (2.9, H)) + pt(1.9, H) + pt(2.9, H)
        s += com(2.95, H + 0.62, "north west")
        s += lab(2.4, H + 1.15, f"$U_L = {fr(U5_G - U5_M)}$ V", "legV", "south")
    else:
        s += lab(2.4, H + 0.35, "$U_L = $ ?", "legB", "south")
    return tikz(s)


FIGURES["en5_tensions"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


# ====================================================================== exercice 6 : deux lampes en dérivation
U6, I6 = 4.5, (0.20, 0.30)


def ex6(cor=False):
    s = derivation(0.0, W1=1.8, W2=2.6, H=2.0, allumees=(True, True))
    s += lab(-0.55, 1.0, f"$U_G = {fr(U6)}$ V", "legB", "east")
    s += I_fl(1.8, 1.6, "b", f"$I_1 = {fr(I6[0], 2)}$ A", "west")
    s += I_fl(4.4, 1.6, "b", f"$I_2 = {fr(I6[1], 2)}$ A", "west")
    s += I_fl(0.75, 2.0, "d", f"$I = {fr(sum(I6), 2)}$ A" if cor else "$I = $ ?", "south", "legV" if cor else "legR")
    if cor:
        s += lab(2.15, 0.35, f"$U_1 = {fr(U6)}$ V", "legV", "west") + lab(4.75, 0.35, f"$U_2 = {fr(U6)}$ V", "legV", "west")
    return tikz(s)


FIGURES["en6_derivation"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


# ====================================================================== exercice 7 : la guirlande (dessin réaliste)
U7, N7, I7, I7_B = 24.0, 10, 0.15, 0.10
COULEURS7 = ("red!70", "yellow!80!orange", "green!60!black!80", "blue!60", "otOrange", "red!70", "yellow!80!orange", "green!60!black!80", "blue!60", "otOrange")


def ampoule(x, y, col, allumee=True, grillee=False):
    s = f"\\fill[otInk!75,rounded corners=0.5pt] ({x - 0.07:.3f},{y - 0.02:.3f}) rectangle ({x + 0.07:.3f},{y - 0.16:.3f});\n"
    remp = col if allumee and not grillee else "otInk!18"
    if allumee and not grillee:
        s += f"\\fill[{col},opacity=0.25] ({x:.3f},{y - 0.36:.3f}) circle (0.26);\n"
    s += f"\\filldraw[fill={remp},draw=otInk!55,line width=0.4pt] ({x:.3f},{y - 0.36:.3f}) ellipse (0.11 and 0.2);\n"
    if grillee:
        s += f"\\draw[red!70!black,line width=0.9pt] ({x - 0.1:.3f},{y - 0.26:.3f}) -- ({x + 0.1:.3f},{y - 0.46:.3f}) ({x - 0.1:.3f},{y - 0.46:.3f}) -- ({x + 0.1:.3f},{y - 0.26:.3f});\n"
    return s


def guirlande(y0, derivation_=False, allumees=True, grillee=None, x0=0.0):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x0 - 1.2:.2f},{y0 - 0.35:.2f}) rectangle ({x0 - 0.2:.2f},{y0 + 0.35:.2f});\n"
    s += lab(x0 - 0.7, y0, "$24$ V", "leg", "center")
    xs = [x0 + 0.35 + 0.68 * k for k in range(N7)]
    if derivation_:
        for dy in (0.1, -0.1):
            s += f"\\draw[otInk!80,line width=0.8pt] ({x0 - 0.2:.2f},{y0 + dy:.2f}) -- ({xs[-1] + 0.2:.2f},{y0 + dy:.2f});\n"
        for k, x in enumerate(xs):
            s += f"\\draw[otInk!80,line width=0.6pt] ({x - 0.04:.3f},{y0 + 0.1:.2f}) -- ({x - 0.04:.3f},{y0 - 0.32:.2f});\n"
            s += f"\\draw[otInk!80,line width=0.6pt] ({x + 0.04:.3f},{y0 - 0.1:.2f}) -- ({x + 0.04:.3f},{y0 - 0.32:.2f});\n"
            s += pt(x - 0.04, y0 + 0.1, r=0.03) + pt(x + 0.04, y0 - 0.1, r=0.03)
            s += ampoule(x, y0 - 0.3, COULEURS7[k], allumees, grillee == k)
    else:
        pts = [(x0 - 0.2, y0)]
        for x in xs:
            pts += [(x - 0.2, y0 - 0.05), (x, y0 - 0.3), (x + 0.2, y0 - 0.05)]
        s += "\\draw[otInk!80,line width=0.8pt,rounded corners=3pt] " + " -- ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + f" -- ({xs[-1] + 0.3:.3f},{y0 - 0.05:.3f}) -- ({xs[-1] + 0.3:.3f},{y0 + 0.25:.3f}) -- ({x0 - 0.2:.2f},{y0 + 0.25:.3f});\n"
        for k, x in enumerate(xs):
            s += ampoule(x, y0 - 0.3, COULEURS7[k], allumees, grillee == k)
    return s


def ex7(cor=False):
    yb = -2.5
    s = guirlande(0.0, False, allumees=not cor, grillee=3 if cor else None)
    s += lab(-1.2, 0.45, "guirlande A : $10$ lampes en série", "legN", "south west")
    s += guirlande(yb, True, allumees=True, grillee=3 if cor else None)
    s += lab(-1.2, yb + 0.45, "guirlande B : $10$ lampes en dérivation", "legN", "south west")
    if cor:
        s += lab(3.1, -0.95, "une lampe grillée : tout s’éteint", "legR", "north")
        s += lab(3.1, yb - 0.95, "une lampe grillée : les autres restent allumées", "legV", "north")
    return tikz(s)


FIGURES["en7_guirlande"] = ex7()
FIGURES["ex7_cor"] = ex7(cor=True)


# ====================================================================== exercice 8 : la multiprise surchargée (dessin réaliste)
I8 = (("radiateur", 8.7), ("bouilloire", 9.6), ("ordinateur", 0.6))
IMAX8 = 16


def multiprise(cor=False):
    xs = [0.95 + 1.8 * k for k in range(4)]
    y = 2.0
    s = f"\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.7pt,rounded corners=5pt] (0.25,{y - 0.45:.2f}) rectangle ({xs[-1] + 0.7:.2f},{y + 0.45:.2f});\n"
    s += f"\\draw[otInk!80,line width=1.6pt,rounded corners=6pt] (0.25,{y:.2f}) -- (-0.3,{y:.2f}) -- (-0.3,{y - 1.2:.2f}) -- (-0.75,{y - 1.2:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (-1.25,{y - 1.55:.2f}) rectangle (-0.75,{y - 0.85:.2f});\n"
    s += lab(-1.0, y - 1.62, "prise\\\\murale", "legG", "north")
    for k, x in enumerate(xs):
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({x:.2f},{y:.2f}) circle (0.3);\n"
        if k < 3:
            nom, I = I8[k]
            s += f"\\filldraw[fill=otInk!80,draw=otInk,line width=0.5pt,rounded corners=2pt] ({x - 0.22:.2f},{y - 0.2:.2f}) rectangle ({x + 0.22:.2f},{y + 0.2:.2f});\n"
            s += f"\\draw[otInk!80,line width=1.3pt] ({x:.2f},{y - 0.2:.2f}) -- ({x:.2f},{y - 1.25:.2f});\n"
            s += lab(x, y - 1.3, f"{nom}\\\\${fr(I)}$ A", "leg", "north")
        else:
            s += f"\\fill[otInk!70] ({x - 0.1:.2f},{y:.2f}) circle (0.05);\n\\fill[otInk!70] ({x + 0.1:.2f},{y:.2f}) circle (0.05);\n"
    s += lab((0.25 + xs[-1] + 0.7) / 2, y + 0.5, "multiprise : $16$ A au maximum", "legN", "south")
    if cor:
        tot = sum(I for _, I in I8)
        s += lab(-0.45, y - 0.45, f"${fr(tot)}$ A", "legR", "east")
        s += lab(3.2, y - 2.3, f"$8{{,}}7 + 9{{,}}6 + 0{{,}}6 = {fr(tot)}$ A $> 16$ A : danger", "legR", "north")
    return tikz(s)


FIGURES["en8_multiprise"] = multiprise()
FIGURES["ex8_cor"] = multiprise(cor=True)


# ====================================================================== exercice 9 : l'éclairage du fourgon
U9, I9_L, N9, I9_P, FUS9, I9_C = 12.0, 0.40, 3, 2.5, 5.0, 2.0


def fourgon(cor=False):
    H = 2.0
    xs = (2.6, 3.9, 5.2)
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 1.0, "batterie\\\\$12$ V", "leg", "east")
    s += dip(0, H, 1.4, H, "F") + lab(0.7, H + 0.22, "fusible $5$ A", "legG", "south")
    s += dip(1.4, H, xs[0], H, "Kf") if cor else ligne((1.4, H), (xs[0], H))
    s += ligne((xs[0], H), (xs[-1], H)) + ligne((xs[-1], 0), (0, 0))
    for k, x in enumerate(xs):
        if cor and k == 2:
            s += dip(x, H, x, 1.25, "Kf") + dip(x, 1.25, x, 0, "L", allumee=True, cote=-1)
        else:
            s += dip(x, H, x, 0, "L", allumee=True, cote=-1)
        s += lab(x - 0.42, 0.62 if (cor and k == 2) else 1.0, f"$L_{k + 1}$", "leg", "east")
        if k < 2:
            s += pt(x, H) + pt(x, 0)
    if cor:
        s += lab(2.0, H + 0.12, "$K$", "legV", "south") + lab(xs[2] + 0.35, 1.62, "$K_3$", "legV", "west")
        s += lab(2.6, -0.3, "$K$ commande tout ; $K_3$ commande seulement $L_3$", "legV", "north")
    return tikz(s)


FIGURES["en9_fourgon"] = fourgon()
FIGURES["ex9_cor"] = fourgon(cor=True)


# ====================================================================== exercice 10 : le court-circuit
U10 = 6.0


def court(cor=False):
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 1.0, f"${fr(U10)}$ V", "legB", "east")
    s += dip(0, H, W, H, "L", allumee=True)
    s += dip(W, H, W, 0, "L", allumee=not cor, cote=1)
    s += ligne((W, 0), (0, 0))
    s += lab(1.5, H - 0.45, "$L_1$", "leg", "north") + lab(W - 0.45, 1.0, "$L_2$", "leg", "east")
    s += f"\\draw[otOrange!90!black,line width=1.2pt] ({W:.2f},1.62) -- ({W + 1.0:.2f},1.62) -- ({W + 1.0:.2f},0.38) -- ({W:.2f},0.38);\n"
    s += pt(W, 1.62) + pt(W, 0.38) + lab(W + 1.15, 1.0, "fil\\\\ajouté", "legO", "west")
    if cor:
        s += I_fl(W + 1.0, 1.0, "b") + I_fl(0.55, H, "d") + I_fl(1.5, 0, "g")
        s += lab(1.5, -0.3, "le courant passe par le fil : $L_2$ s’éteint", "legV", "north")
    return tikz(s)


FIGURES["en10_court"] = court()
FIGURES["ex10_cor"] = court(cor=True)


# ====================================================================== exercice 11 : l'installation du voilier
I11, I11_F, I11_G = 3.0, 1.2, 0.3


def voilier(cor=False):
    H = 2.4
    xs = (2.0, 3.6, 5.2)
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 1.2, "batterie\\\\$12$ V", "leg", "east")
    s += dip(0, H, 1.3, H, "A") + ecran(0.65, H + 0.52, f"${fr(I11)}$ A")
    s += ligne((1.3, H), (xs[-1], H)) + ligne((xs[-1], 0), (0, 0))
    vals = (fr(I11_F), fr(I11_G), fr(I11 - I11_F - I11_G) if cor else None)
    for k, (x, kind, nom) in enumerate(zip(xs, ("L", "R", "M"), ("feux", "GPS", "pompe"))):
        s += dip(x, H, x, 0, kind, allumee=(kind == "L"), cote=-1)
        s += lab(x, -0.12, nom, "legG", "north")
        coul = "legV" if (cor and k == 2) else "legR"
        s += I_fl(x, 1.95, "b", f"${vals[k]}$ A" if vals[k] else "?", "west", coul)
        if k < 2:
            s += pt(x, H) + pt(x, 0)
    return tikz(s)


FIGURES["en11_voilier"] = voilier()
FIGURES["ex11_cor"] = voilier(cor=True)


# ====================================================================== exercice 12 : la lampe frontale
U12_P, N12, U12_D, I12 = 1.5, 3, 3.2, 0.020


def frontale(cor=False):
    H, W = 2.4, 3.2
    s = ""
    for k in range(N12):
        s += dip(0, 0.8 * k, 0, 0.8 * (k + 1), "pile")
        s += lab(-0.55, 0.8 * k + 0.4, f"${fr(U12_P)}$ V", "legB", "east")
    s += dip(W, H, W, 0, "R", cote=-1) + lab(W + 0.3, 1.45, "résistance", "legG", "west")
    s += dip(W, 0, 0, 0, "DEL", cote=-1) + lab(1.6, 0.6, "DEL", "legG", "south")
    if cor:
        s += dip(0, H, 1.2, H, "Kf") + lab(0.6, H + 0.12, "$K$", "leg", "south")
        s += dip(1.2, H, 2.4, H, "A") + com(2.02, H - 0.22, "north west") + ligne((2.4, H), (W, H))
        s += ligne((2.1, 0), (2.1, -1.0), (1.9, -1.0)) + dip(1.9, -1.0, 1.3, -1.0, "V") + ligne((1.3, -1.0), (1.1, -1.0), (1.1, 0))
        s += pt(2.1, 0) + pt(1.1, 0) + com(1.25, -1.22, "north east")
        s += lab(2.25, -1.0, f"$U_{{DEL}} = {fr(U12_D)}$ V", "legV", "west")
        s += lab(W + 0.3, 0.95, f"$U_R = {fr(N12 * U12_P - U12_D)}$ V", "legV", "west")
        s += I_fl(2.8, H, "d", "$20$ mA", "south", "legV")
    else:
        s += dip(0, H, 1.6, H, "Kf") + lab(0.8, H + 0.12, "$K$", "leg", "south") + ligne((1.6, H), (W, H))
        s += I_fl(2.4, H, "d", "$I = 20$ mA", "south")
    return tikz(s)


FIGURES["en12_frontale"] = frontale()
FIGURES["ex12_cor"] = frontale(cor=True)
