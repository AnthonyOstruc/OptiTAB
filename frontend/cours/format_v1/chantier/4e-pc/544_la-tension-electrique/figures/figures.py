# -*- coding: utf-8 -*-
"""Figures de la notion « La tension électrique » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : symboles normalisés repris du chapitre 528 de 3e ; voltmètre toujours EN DÉRIVATION aux bornes du dipôle,
borne V du côté de la borne + du générateur et borne COM du côté de la borne − ; valeurs relues par la vérification
(additivité en série, égalité en dérivation, tension nulle aux bornes d'un fil ou d'un interrupteur fermé).
Les schémas d'énoncé ne portent jamais la réponse.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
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


# ###################################################################### PROPRE AU CHAPITRE (tension, 4e)
def fmt(m):
    return str(int(round(m))) if abs(m - round(m)) < 1e-9 else fr(m, 1 if abs(m * 10 - round(m * 10)) < 1e-9 else 2)


def tableau_fig(lignes, largeurs, x0=0.0, y0=0.0, entete=True, h_ligne=0.42):
    s = ""
    y = y0
    for i, ligne_ in enumerate(lignes):
        n = max(c.count("\\\\") + 1 for c in ligne_)
        h = 0.22 + h_ligne * n
        x = x0
        for j, (c, w) in enumerate(zip(ligne_, largeurs)):
            fill = "otNavy!10" if (entete and i == 0) or j == 0 else "white"
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({x:.2f},{y - h:.2f}) rectangle ({x + w:.2f},{y:.2f});\n"
            s += f"\\node[{'legN' if (entete and i == 0) else 'leg'}] at ({x + w / 2:.2f},{y - h / 2:.2f}) {{{c}}};\n"
            x += w
        y -= h
    return s


def multimetre(x, y, affiche, calibre="20 V"):
    s = f"\\filldraw[fill=yellow!40!orange!25,draw=otInk!80,line width=0.9pt,rounded corners=5pt] ({x - 1.3:.2f},{y - 1.9:.2f}) rectangle ({x + 1.3:.2f},{y + 1.4:.2f});\n"
    s += f"\\filldraw[fill=green!6,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.85:.2f},{y + 0.65:.2f}) rectangle ({x + 0.85:.2f},{y + 1.2:.2f});\n"
    s += f"\\node[leg,font=\\otRegular\\fontsize{{12}}{{14}}\\selectfont] at ({x:.2f},{y + 0.925:.2f}) {{{affiche}}};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt] ({x:.2f},{y - 0.05:.2f}) circle (0.42);\n"
    s += f"\\draw[otInk!85,line width=1.6pt,line cap=round] ({x:.2f},{y - 0.05:.2f}) -- ({x - 0.27:.2f},{y + 0.22:.2f});\n"
    if calibre:
        s += f"\\node[legP,anchor=east] at ({x - 0.38:.2f},{y + 0.36:.2f}) {{{calibre}}};\n"
    for k, (nom, col) in enumerate((("10 A", "red!70!black"), ("mA", "red!70!black"), ("COM", "black"), ("V", "red!70!black"))):
        bx = x - 0.9 + 0.6 * k
        s += f"\\filldraw[fill={col},draw=otInk!80,line width=0.5pt] ({bx:.2f},{y - 1.3:.2f}) circle (0.12);\n"
        s += f"\\node[font=\\otRegular\\fontsize{{6.5}}{{8}}\\selectfont,text=otInk,anchor=south] at ({bx:.2f},{y - 1.15:.2f}) {{{nom}}};\n"
    return s


def voltmetre_sur(x, ya, yb, dx=1.0, valeur=None, nom=None, com_bas=True, col_val="otGreenDark"):
    """Voltmètre branché en dérivation sur un dipôle vertical situé en x, entre ya (haut) et yb (bas)."""
    xv = x + dx
    ym = (ya + yb) / 2
    s = ligne((x, ya), (xv, ya), (xv, ym + 0.32)) + dip(xv, ym + 0.32, xv, ym - 0.32, "V") + ligne((xv, ym - 0.32), (xv, yb), (x, yb))
    s += pt(x, ya) + pt(x, yb)
    s += com(xv + 0.15, ym - 0.38 if com_bas else ym + 0.55, "north west")
    if valeur is not None:
        s += ecran(xv + 0.42, ym, valeur, "west", col_val)
    if nom:
        s += lab(xv + 0.42, ym + 0.55, nom, "legB", "west")
    return s


def voltmetre_h(xa, xb, y, dy=0.9, valeur=None, col_val="otGreenDark", com_droite=True):
    """Voltmètre en dérivation sur un dipôle horizontal entre xa et xb (au-dessus du fil)."""
    xm = (xa + xb) / 2
    s = ligne((xa, y), (xa, y + dy), (xm - 0.32, y + dy)) + dip(xm - 0.32, y + dy, xm + 0.32, y + dy, "V") + ligne((xm + 0.32, y + dy), (xb, y + dy), (xb, y))
    s += pt(xa, y) + pt(xb, y)
    s += com(xm + 0.7 if com_droite else xm - 0.7, y + dy + 0.06, "south")
    if valeur is not None:
        s += ecran(xm, y + dy + 0.48, valeur, "south", col_val)
    return s


def lampe_eclat(x, y, eclat, r=0.32, grillee=False):
    """Lampe vue de face : eclat 0 (éteinte) à 2 (très vive)."""
    s = ""
    if eclat > 0 and not grillee:
        n = 4 + 4 * (eclat >= 1.5)
        L = 0.15 + 0.15 * eclat
        for k in range(n):
            a = math.radians(90 + 360 * k / n)
            s += f"\\draw[otOrange!85!black,line width=0.8pt] ({x + (r + 0.1) * math.cos(a):.3f},{y + (r + 0.1) * math.sin(a):.3f}) -- ({x + (r + 0.1 + L) * math.cos(a):.3f},{y + (r + 0.1 + L) * math.sin(a):.3f});\n"
    fill = "white" if eclat == 0 or grillee else ("yellow!35" if eclat < 1 else ("yellow!65" if eclat < 1.5 else "yellow!90"))
    s += f"\\filldraw[fill={fill},draw=otInk!70,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r:.2f});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] ({x - 0.13:.3f},{y - r - 0.25:.3f}) rectangle ({x + 0.13:.3f},{y - r + 0.03:.3f});\n"
    if grillee:
        s += f"\\draw[red!75!black,line width=1.3pt] ({x - 0.2:.3f},{y - 0.2:.3f}) -- ({x + 0.2:.3f},{y + 0.2:.3f});\n\\draw[red!75!black,line width=1.3pt] ({x - 0.2:.3f},{y + 0.2:.3f}) -- ({x + 0.2:.3f},{y - 0.2:.3f});\n"
    return s


def pile_dessin(x, y, txt, h=1.2):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({x - 0.35:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y + h:.2f});\n"
    s += f"\\fill[otOrange!70] ({x - 0.35:.2f},{y + h * 0.55:.2f}) rectangle ({x + 0.35:.2f},{y + h:.2f});\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({x - 0.1:.2f},{y + h:.2f}) rectangle ({x + 0.1:.2f},{y + h + 0.12:.2f});\n"
    s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.08:.2f}) {{{txt}}};\n"
    return s


# ###################################################################### COURS
U_P, U_L1 = 4.5, 4.5


def voltmetre_cours():
    W, H = 2.6, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "Kf") + dip(W, H, W, 0, "L", allumee=True, cote=-1) + ligne((W, 0), (0, 0))
    s += voltmetre_sur(W, 1.7, 0.3, 1.1)
    s += lab(W - 0.4, 1.0, "$L$", "leg", "east")
    s += lab(W + 1.1, H + 0.2, "voltmètre en dérivation\\\\aux bornes de la lampe", "legN", "south")
    s += lab(1.6, -0.3, "borne V du côté de la borne $+$,\\\\borne COM du côté de la borne $-$", "legG", "north")
    return tikz(s)


FIGURES["c_voltmetre"] = voltmetre_cours()
FIGURES["c_multimetre"] = tikz(multimetre(0.0, 0.0, "$4{,}52$", "20 V"),
                               lab(1.6, 0.1, "multimètre en voltmètre :\\\\calibre $20$ V,\\\\tension mesurée $4{,}52$ V", "leg", "west"))


def interrupteur_cours():
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "K") + dip(W, H, W, 0, "L", cote=-1) + ligne((W, 0), (0, 0))
    s += voltmetre_h(0.75, 2.25, H, 0.9, f"${fr(U_P)}$ V", "otNavy")
    s += lab(-0.6, 1.0, f"${fr(U_P)}$ V", "legB", "east")
    s += lab(W - 0.4, 1.0, "$L$", "leg", "east")
    s += lab(1.5, -0.3, "interrupteur ouvert : la tension à ses bornes\\\\est celle de la pile ; la lampe est éteinte", "legG", "north")
    return tikz(s)


FIGURES["c_interrupteur"] = interrupteur_cours()
C_SERIE = (6.0, 3.5, 2.5)
C_DERIV = 4.5


def serie_cours():
    UG, U1, U2 = C_SERIE
    s = serie(0.0, W=3.0, H=1.8, noms=None, allumees=True)
    s += lab(-0.55, 0.9, f"$U_G = {fr(UG)}$ V", "legB", "east")
    s += lab(1.5, 2.25, f"$U_1 = {fr(U1)}$ V", "legB", "south")
    s += lab(3.45, 0.9, f"$U_2 = {fr(U2)}$ V", "legB", "west")
    s += lab(1.5, -0.3, "en série : $U_G = U_1 + U_2$", "legN", "north")
    return tikz(s)


FIGURES["c_serie"] = serie_cours()


def derivation_cours():
    s = derivation(0.0, W1=1.5, W2=2.8, H=1.8, noeuds=False, noms=None, allumees=(True, True))
    s += lab(-0.55, 0.9, f"$U_G = {fr(C_DERIV)}$ V", "legB", "east")
    s += lab(1.9, 0.9, f"$U_1 = {fr(C_DERIV)}$ V", "legB", "west")
    s += lab(4.7, 0.9, f"$U_2 = {fr(C_DERIV)}$ V", "legB", "west")
    s += lab(2.1, -0.3, "en dérivation : $U_G = U_1 = U_2$", "legN", "north")
    return tikz(s)


FIGURES["c_derivation"] = derivation_cours()
FIGURES["c_valeurs"] = tikz(tableau_fig([["source", "tension"], ["pile ronde", "$1{,}5$ V"], ["pile plate", "$4{,}5$ V"],
                                          ["batterie de voiture", "$12$ V"], ["prise de courant", "$230$ V"],
                                          ["ligne à très haute tension", "$400~000$ V"]], [4.4, 2.8]))


def adaptation_cours():
    s = ""
    for k, (u, ecl, txt, st) in enumerate(((3, 0.6, "sous-tension :\\\\éclat faible", "leg"), (6, 1.0, "tension nominale :\\\\éclat normal", "legV"),
                                           (9, 2.0, "surtension :\\\\très vive, puis grille", "legR"))):
        x = 3.05 * k
        s += lampe_eclat(x, 1.0, ecl)
        s += lab(x, 2.0, f"${u}$ V", "legB", "south")
        s += lab(x, 0.1, txt, st, "north")
    s += lab(3.05, -1.15, "lampe marquée $6$ V", "legG", "north")
    return tikz(s)


FIGURES["c_adaptation"] = adaptation_cours()


def fil_cours():
    W, H = 3.4, 2.0
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (0.6, H)) + dip(0.6, H, 2.0, H, "L", allumee=True) + ligne((2.0, H), (W, H))
    s += ligne((W, H), (W, 0), (0, 0))
    s += voltmetre_sur(W, 1.6, 0.4, 0.9, "$0{,}00$ V", None, True, "otNavy")
    s += lab(W + 0.95, 2.05, "aux bornes d’un fil :\\\\tension nulle", "legN", "south")
    return tikz(s)


FIGURES["c_fil"] = fil_cours()


# ###################################################################### EXERCICES
U1_G, U1_L, U1_M = 4.5, 2.7, 1.8


def circuit1(cor=False):
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (0.6, H)) + dip(0.6, H, 2.0, H, "L", allumee=True) + ligne((2.0, H), (W, H))
    s += dip(W, H, W, 0, "M", cote=-1) + ligne((W, 0), (0, 0))
    s += lab(0.6, H - 0.12, "A", "leg", "north") + lab(2.0, H - 0.12, "B", "leg", "north") + pt(0.6, H) + pt(2.0, H)
    s += lab(-0.6, 1.0, f"${fr(U1_G)}$ V", "legB", "east")
    if cor:
        s += voltmetre_h(0.6, 2.0, H, 0.9, None)
        s += lab(1.3, -0.3, "voltmètre en dérivation entre A et B :\\\\borne V en A (côté $+$), COM en B", "legV", "north")
    return tikz(s)


FIGURES["en1_circuit"] = circuit1()
FIGURES["ex1_cor"] = circuit1(cor=True)
FIGURES["ex1_cor2"] = tikz(multimetre(0.0, 0.0, "$2{,}70$", "20 V"), lab(1.6, 0.1, "$U_{AB} = 2{,}7$ V", "legV", "west"))


def objets2():
    s = pile_dessin(0.0, 0.0, "pile : $4{,}5$ V")
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=4pt] (2.2,0.1) rectangle (3.4,1.3);\n"
    s += "\\draw[otInk!75,line width=0.7pt] (2.8,0.7) circle (0.4);\n\\fill[otInk!80] (2.65,0.7) circle (0.07);\n\\fill[otInk!80] (2.95,0.7) circle (0.07);\n"
    s += "\\node[leg,anchor=north] at (2.8,0.02) {prise : $230$ V};\n"
    s += "\\draw[otInk!75,line width=0.9pt] (5.0,0) -- (5.4,2.0) -- (5.8,0);\n\\draw[otInk!75,line width=0.9pt] (5.1,0.5) -- (5.7,0.5);\n\\draw[otInk!75,line width=0.9pt] (5.2,1.0) -- (5.6,1.0);\n"
    s += "\\draw[otInk!75,line width=0.9pt] (4.8,1.6) -- (6.0,1.6);\n\\draw[otInk!75,line width=0.9pt] (4.95,1.3) -- (5.85,1.3);\n"
    s += "\\node[leg,anchor=north] at (5.4,-0.08) {ligne : $400$ kV};\n"
    return tikz(s)


FIGURES["en2_objets"] = objets2()
FIGURES["ex2_cor"] = tikz(tableau_fig([["tension", "conversion"], ["$4{,}5$ V", "$4~500$ mV"], ["$230$ V", "$0{,}23$ kV"],
                                       ["$400$ kV", "$400~000$ V"], ["$1~500$ mV", "$1{,}5$ V"]], [2.6, 2.8]))
FIGURES["ex2_cor2"] = tikz(tableau_fig([["source", "danger"], ["pile de $4{,}5$ V", "aucun"], ["prise de $230$ V", "électrocution\\\\possible"],
                                        ["ligne de $400$ kV", "mortel, même\\\\sans la toucher"]], [3.2, 3.2]))


def inter3(ferme=False, valeur="?"):
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + dip(0, H, W, H, "Kf" if ferme else "K") + dip(W, H, W, 0, "L", allumee=ferme, cote=-1) + ligne((W, 0), (0, 0))
    s += voltmetre_h(0.75, 2.25, H, 0.9, valeur, "otNavy" if valeur == "?" else "otGreenDark")
    s += lab(-0.6, 1.0, "$4{,}5$ V", "legB", "east") + lab(W - 0.4, 1.0, "$L$", "leg", "east")
    s += lab(1.5, -0.3, "interrupteur fermé" if ferme else "interrupteur ouvert", "legG", "north")
    return tikz(s)


FIGURES["en3_inter"] = inter3()
FIGURES["ex3_cor"] = inter3(False, "$4{,}50$ V")
FIGURES["ex3_cor2"] = inter3(True, "$0{,}00$ V")
U4 = (6.0, 3.8)


def serie4(cor=False):
    UG, U1 = U4
    s = serie(0.0, W=3.0, H=1.8, noms=("$L_1$", "$L_2$"), allumees=True)
    s += lab(-0.55, 0.9, f"$U_G = {fr(UG)}$ V", "legB", "east")
    s += lab(1.5, 2.25, f"$U_1 = {fr(U1)}$ V", "legB", "south")
    s += lab(3.45, 0.9, f"$U_2 = {fr(UG - U1)}$ V" if cor else "$U_2 = ?$", "legV" if cor else "legB", "west")
    if cor:
        s += lab(1.5, -0.3, f"$U_2 = {fr(UG)} - {fr(U1)} = {fr(UG - U1)}$ V", "legV", "north")
    return tikz(s)


FIGURES["en4_serie"] = serie4()
FIGURES["ex4_cor"] = serie4(cor=True)
FIGURES["ex4_cor2"] = tikz(tableau_fig([["", "$L_1$", "$L_2$", "total"], ["tension", "$3{,}8$ V", "$2{,}2$ V", "$6{,}0$ V"]], [1.7, 1.6, 1.6, 1.6]))


def deriv5(cor=False, trois=False):
    if trois:
        H = 1.8
        xs = [1.4, 3.1, 4.8]
        s = dip(0, 0, 0, H, "pile") + ligne((0, H), (xs[-1], H)) + ligne((xs[-1], 0), (0, 0))
        for k, xx in enumerate(xs):
            s += dip(xx, H, xx, 0, "L", allumee=True, cote=-1)
            if k < 2:
                s += pt(xx, H) + pt(xx, 0)
            s += lab(xx + 0.42, 0.9, f"${fr(C_DERIV)}$ V", "legV", "west")
        s += lab(-0.55, 0.9, f"$U_G = {fr(C_DERIV)}$ V", "legB", "east")
        s += lab(3.1, -0.3, "trois lampes en dérivation : même tension", "legV", "north")
        return tikz(s)
    s = derivation(0.0, W1=1.6, W2=3.2, H=1.8, kinds=("L", "M"), noms=("$L$", "$M$"), allumees=(True, False), noeuds=False)
    s += lab(-0.55, 0.9, f"$U_G = {fr(C_DERIV)}$ V", "legB", "east")
    if cor:
        s += lab(2.0, 0.9, f"$U_L = {fr(C_DERIV)}$ V", "legV", "west") + lab(5.2, 0.9, f"$U_M = {fr(C_DERIV)}$ V", "legV", "west")
    return tikz(s)


FIGURES["en5_deriv"] = deriv5()
FIGURES["ex5_cor"] = deriv5(cor=True)
FIGURES["ex5_cor2"] = deriv5(trois=True)
FIGURES["en6_calibres"] = tikz(multimetre(0.0, 0.0, "?", ""), lab(1.6, 0.1, "calibres disponibles :\\\\$2$ V, $20$ V et $200$ V", "leg", "west"))
FIGURES["ex6_cor"] = tikz(tableau_fig([["tension", "calibre"], ["$4{,}5$ V", "$20$ V"], ["$0{,}8$ V", "$2$ V"], ["$12$ V", "$20$ V"],
                                       ["$48$ V", "$200$ V"]], [2.4, 2.4]))
FIGURES["ex6_cor2"] = FIGURES["c_multimetre"]
U7, N7 = 12.0, 4


def guirlande7(n=4, cor=False, court=False):
    H = 2.0
    s = dip(0, 0, 0, H, "pile")
    xs = [0.0 + 1.2 * k for k in range(4)]
    for k, (a, b) in enumerate(zip(xs, xs[1:])):
        if court and k == 1:
            s += dip(a, H, b, H, "L") + ligne((a, H), (a, H + 0.7), (b, H + 0.7), (b, H)) + pt(a, H) + pt(b, H)
            s += lab((a + b) / 2, H + 0.78, "fil", "legR", "south")
        else:
            s += dip(a, H, b, H, "L", allumee=cor or court)
    s += dip(xs[-1], H, xs[-1], 0, "L", allumee=cor or court, cote=-1) + ligne((xs[-1], 0), (0, 0))
    s += lab(-0.55, 1.0, f"${fmt(U7)}$ V", "legB", "east")
    if cor:
        s += lab(1.8, -0.3, f"chaque lampe : ${fmt(U7)} \\div {N7} = {fmt(U7 / N7)}$ V", "legV", "north")
    if court:
        s += lab(1.8, -0.3, f"trois lampes allumées : ${fmt(U7)} \\div 3 = {fmt(U7 / 3)}$ V chacune", "legR", "north")
    return tikz(s)


FIGURES["en7_guirlande"] = guirlande7()
FIGURES["ex7_cor"] = guirlande7(cor=True)
FIGURES["ex7_cor2"] = guirlande7(court=True)


def lampe8():
    s = lampe_eclat(0.0, 1.0, 0)
    s += "\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.6pt,rounded corners=3pt] (-0.9,-0.75) rectangle (0.9,-0.05);\n"
    s += "\\node[leg] at (0,-0.4) {$6$ V ; $0{,}3$ A};\n"
    for k, u in enumerate(("$4{,}5$ V", "$6$ V", "$9$ V")):
        s += pile_dessin(2.2 + 1.5 * k, 0.0, u)
    s += "\\node[legG,anchor=north] at (3.7,-0.6) {trois générateurs disponibles};\n"
    return tikz(s)


FIGURES["en8_lampe"] = lampe8()
FIGURES["ex8_cor"] = tikz(tableau_fig([["générateur", "lampe"], ["$4{,}5$ V", "sous-tension :\\\\éclat faible"], ["$6$ V", "fonctionnement\\\\normal"],
                                       ["$9$ V", "surtension :\\\\risque de griller"]], [2.4, 3.4]))


def deux_piles8():
    H = 2.0
    s = dip(0, 0, 0, 0.9, "pile") + dip(0, 1.1, 0, H, "pile") + ligne((0, 0.9), (0, 1.1))
    s += dip(0, H, 2.6, H, "L", allumee=True) + ligne((2.6, H), (2.6, 0), (0, 0))
    s += lab(-0.5, 0.45, "$4{,}5$ V", "legB", "east") + lab(-0.5, 1.55, "$4{,}5$ V", "legB", "east")
    s += lab(1.3, -0.3, "deux piles en série : $4{,}5 + 4{,}5 = 9$ V", "legR", "north")
    return tikz(s)


FIGURES["ex8_cor2"] = deux_piles8()
U9 = 12.0


def voiture9(serie_=False):
    H = 2.0
    if serie_:
        s = serie(0.0, W=3.0, H=H, noms=None, allumees=False)
        s += lab(1.5, H + 0.4, "phare 1", "leg", "south") + lab(3.45, 1.0, "phare 2", "leg", "west")
        s += lab(-0.55, 1.0, "$12$ V", "legB", "east")
        s += lab(1.5, -0.3, "en série : $6$ V chacun, éclat faible", "legR", "north")
        return tikz(s)
    s = derivation(0.0, W1=2.4, W2=2.6, H=H, noms=None, allumees=(True, True), noeuds=False)
    s += lab(-0.55, 1.0, "batterie\\\\$12$ V", "legB", "east")
    s += lab(1.95, 1.0, "phare 1", "leg", "east") + lab(4.55, 1.0, "phare 2", "leg", "east")
    return tikz(s)


FIGURES["en9_voiture"] = voiture9()
FIGURES["ex9_cor"] = tikz(tableau_fig([["dipôle", "tension"], ["batterie", "$12$ V"], ["phare 1", "$12$ V"], ["phare 2", "$12$ V"]], [2.4, 2.0]),
                          lab(2.2, -2.75, "en dérivation : $U_G = U_1 = U_2$", "legV", "north"))
FIGURES["ex9_cor2"] = voiture9(serie_=True)


def piles10(inverse=False, cor=False):
    s = ""
    for k in range(3):
        x = 1.0 * k
        retournee = inverse and k == 1
        s += f"\\filldraw[fill=otInk!20,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({x:.2f},0) rectangle ({x + 0.8:.2f},0.6);\n"
        bx = x + 0.8 if not retournee else x
        s += f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.6pt] ({bx - 0.06 if not retournee else bx - 0.06:.2f},0.18) rectangle ({bx + 0.06:.2f},0.42);\n"
        s += f"\\node[legR,anchor=south] at ({(x + 0.68) if not retournee else (x + 0.12):.2f},0.66) {{$+$}};\n"
        s += f"\\node[legP,anchor=north] at ({x + 0.4:.2f},-0.06) {{$1{{,}}5$ V}};\n"
    if cor and not inverse:
        s += "\\node[legV,anchor=north] at (1.4,-0.6) {en série : $1{,}5 + 1{,}5 + 1{,}5 = 4{,}5$ V};\n"
    if inverse:
        s += "\\node[legR,anchor=north] at (1.4,-0.6) {pile du milieu retournée :\\\\$1{,}5 - 1{,}5 + 1{,}5 = 1{,}5$ V};\n"
    return tikz(s)


FIGURES["en10_piles"] = tikz(lampe_eclat(4.2, 0.6, 0), piles10().replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""),
                             lab(4.2, -0.2, "lampe marquée\\\\$4{,}5$ V", "leg", "north"))
FIGURES["ex10_cor"] = piles10(cor=True)
FIGURES["ex10_cor2"] = piles10(inverse=True)
