# -*- coding: utf-8 -*-
"""Figures de la notion « La résistance électrique et la loi d'Ohm » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : symboles normalisés repris du chapitre 528 de 3e ; ampèremètre en série (COM en aval), voltmètre en dérivation
(borne V du côté de la borne +) ; ohmmètre sur un dipôle retiré du circuit ; DEL dans le sens passant ; la loi d'Ohm
n'est appliquée qu'aux résistances (jamais aux lampes) ; toutes les valeurs sont relues par la vérification.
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
# ###################################################################### PROPRE AU CHAPITRE (résistance, 4e)
OM = "\\Omega"
XLAB = "xlabel style={at={(axis description cs:0.5,0)},anchor=north,yshift=-15pt}, "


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


def hauteur_tableau(lignes, h_ligne=0.42):
    return sum(0.22 + h_ligne * max(c.count("\\\\") + 1 for c in l) for l in lignes)


def multimetre(x, y, affiche, calibre="20 V", v_lab="V"):
    s = f"\\filldraw[fill=yellow!40!orange!25,draw=otInk!80,line width=0.9pt,rounded corners=5pt] ({x - 1.3:.2f},{y - 1.9:.2f}) rectangle ({x + 1.3:.2f},{y + 1.4:.2f});\n"
    s += f"\\filldraw[fill=green!6,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.85:.2f},{y + 0.65:.2f}) rectangle ({x + 0.85:.2f},{y + 1.2:.2f});\n"
    s += f"\\node[leg,font=\\otRegular\\fontsize{{12}}{{14}}\\selectfont] at ({x:.2f},{y + 0.925:.2f}) {{{affiche}}};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt] ({x:.2f},{y - 0.05:.2f}) circle (0.42);\n"
    s += f"\\draw[otInk!85,line width=1.6pt,line cap=round] ({x:.2f},{y - 0.05:.2f}) -- ({x + 0.27:.2f},{y + 0.22:.2f});\n"
    if calibre:
        s += f"\\node[legP,anchor=west] at ({x + 0.38:.2f},{y + 0.36:.2f}) {{{calibre}}};\n"
    for k, (nom, col) in enumerate((("10 A", "red!70!black"), ("mA", "red!70!black"), ("COM", "black"), (v_lab, "red!70!black"))):
        bx = x - 0.9 + 0.6 * k
        s += f"\\filldraw[fill={col},draw=otInk!80,line width=0.5pt] ({bx:.2f},{y - 1.3:.2f}) circle (0.12);\n"
        s += f"\\node[font=\\otRegular\\fontsize{{6.5}}{{8}}\\selectfont,text=otInk,anchor=south] at ({bx:.2f},{y - 1.15:.2f}) {{{nom}}};\n"
    return s


COULEURS = {"jaune": "yellow!85!orange", "violet": "violet!75!black", "brun": "brown!85!black", "rouge": "red!75!black",
            "orange": "orange!90!black", "or": "yellow!55!brown"}


def composant_R(xa, xb, y, bandes):
    """Résistance du commerce dessinée (corps beige et anneaux de couleur), pattes de xa à xb."""
    xm = (xa + xb) / 2
    s = f"\\draw[otInk!70,line width=0.9pt] ({xa:.2f},{y:.2f}) -- ({xb:.2f},{y:.2f});\n"
    s += f"\\filldraw[fill=orange!20!yellow!35,draw=otInk!70,line width=0.7pt,rounded corners=4pt] ({xm - 0.45:.2f},{y - 0.17:.2f}) rectangle ({xm + 0.45:.2f},{y + 0.17:.2f});\n"
    for k, b in enumerate(bandes):
        bx = xm - 0.27 + 0.15 * k if k < 3 else xm + 0.28
        s += f"\\fill[{COULEURS[b]}] ({bx - 0.04:.2f},{y - 0.165:.2f}) rectangle ({bx + 0.04:.2f},{y + 0.165:.2f});\n"
    s += f"\\fill[otInk!80] ({xa:.2f},{y:.2f}) circle (0.07);\n\\fill[otInk!80] ({xb:.2f},{y:.2f}) circle (0.07);\n"
    return s


def ohmmetre(affiche, bandes):
    s = multimetre(0.0, 0.0, affiche, "2 k$\\Omega$", "V$\\Omega$")
    s += composant_R(-0.6, 1.8, -2.9, bandes)
    s += "\\draw[black!85,line width=1.4pt] (0.3,-1.42) .. controls (0.3,-2.3) and (-0.6,-2.2) .. (-0.6,-2.84);\n"
    s += "\\draw[red!75!black,line width=1.4pt] (0.9,-1.42) .. controls (0.9,-2.3) and (1.8,-2.2) .. (1.8,-2.84);\n"
    return s


def com_lab(x, y, ancre):
    return com(x, y, ancre)


def amp(x1, x2, y, val=None, haut=True, sens=1):
    """Ampèremètre sur un fil horizontal ; sens = +1 si le courant va vers les x croissants (COM en aval)."""
    xc = (x1 + x2) / 2
    s = dip(x1, y, x2, y, "A")
    if haut:
        s += com(xc + 0.27 * sens, y - 0.22, "north west" if sens > 0 else "north east")
        if val:
            s += ecran(xc, y + 0.45, val, "south")
    else:
        s += com(xc + 0.27 * sens, y + 0.22, "south west" if sens > 0 else "south east")
        if val:
            s += ecran(xc, y - 0.45, val, "north")
    return s


def voltmetre_sur(x, ya, yb, dx=1.0, valeur=None, com_bas=True, col_val="otGreenDark"):
    """Voltmètre en dérivation sur un dipôle vertical situé en x, entre ya (haut) et yb (bas)."""
    xv = x + dx
    ym = (ya + yb) / 2
    s = ligne((x, ya), (xv, ya), (xv, ym + 0.32)) + dip(xv, ym + 0.32, xv, ym - 0.32, "V") + ligne((xv, ym - 0.32), (xv, yb), (x, yb))
    s += pt(x, ya) + pt(x, yb)
    s += com(xv + 0.15, ym - 0.38 if com_bas else ym + 0.55, "north west")
    if valeur is not None:
        s += ecran(xv + 0.42, ym, valeur, "west", col_val)
    return s


def lampe(x1, y1, x2, y2, eclat, cote=1):
    if eclat == 0:
        return dip(x1, y1, x2, y2, "L", cote=cote)
    s = dip(x1, y1, x2, y2, "L", allumee=True, cote=cote)
    if eclat == 1:
        s = s.replace("\\draw[otOrange,line width=0.9pt,line cap=round]", "\\draw[otOrange!45,line width=0.6pt,line cap=round]")
    return s


def gen_reglable(x, y0, y1):
    ym = (y0 + y1) / 2
    s = dip(x, y0, x, y1, "pile")
    s += f"\\draw[otInk!80,line width=0.7pt,-{{Stealth[length=2mm]}}] ({x + 0.02:.2f},{ym - 0.42:.2f}) -- ({x + 0.42:.2f},{ym + 0.42:.2f});\n"
    return s


def secteur(x, y0, y1):
    ym = (y0 + y1) / 2
    s = ligne((x, y0), (x, ym - 0.32)) + ligne((x, ym + 0.32), (x, y1))
    s += f"\\draw[fil,fill=white] ({x:.2f},{ym:.2f}) circle (0.32);\n\\node[leg,inner sep=0pt] at ({x:.2f},{ym:.2f}) {{$\\sim$}};\n"
    return s


def graphe(points, xmax, ymax, xtick, ytick, droite=None, extra="", legende=None, st_leg="legV"):
    s = (f"\\begin{{axis}}[otWeb, name=ax, axis lines=left, width=6.3cm, height=5.0cm, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, "
         f"xtick={{{xtick}}}, ytick={{{ytick}}}, grid=major, clip=false, "
         "xlabel={intensité $I$ (mA)}, ylabel={tension $U$ (V)}, " + XLAB +
         "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}]\n")
    if droite:
        s += f"\\addplot[blue!65!black,line width=1.2pt] coordinates {{(0,0) ({droite[0]:g},{droite[1]:g})}};\n"
    s += extra
    coords = " ".join(f"({a:g},{b:g})" for a, b in points)
    s += f"\\addplot[only marks,mark=*,mark size=1.9pt,otOrange!85!black] coordinates {{{coords}}};\n"
    s += "\\end{axis}\n"
    if legende:
        s += f"\\node[{st_leg},anchor=north] at ([yshift=-4pt]ax.outer south) {{{legende}}};\n"
    return tikz(s)


def carte(lignes, larg=5.6, h_l=0.62, titre=None, col="otNavy"):
    n = len(lignes) + (1 if titre else 0)
    H = 0.35 + h_l * n
    s = f"\\filldraw[fill={col}!5,draw={col},line width=0.8pt,rounded corners=4pt] ({-larg / 2:.2f},0) rectangle ({larg / 2:.2f},{H:.2f});\n"
    y = H - 0.18 - h_l / 2
    if titre:
        s += f"\\node[legN] at (0,{y:.2f}) {{{titre}}};\n"
        y -= h_l
    for txt, st in lignes:
        s += f"\\node[{st}] at (0,{y:.2f}) {{{txt}}};\n"
        y -= h_l
    return s


# ###################################################################### COURS
I_A, I_B = 0.30, 0.12


def circuit_lampe(x0, avecR, eclat, val, legende, st_leg="legG"):
    W, H = (2.8 if avecR else 2.2), 1.8
    s = dip(x0, 0, x0, H, "pile")
    s += amp(x0, x0 + 1.2, H, val)
    if avecR:
        s += dip(x0 + 1.2, H, x0 + W, H, "R") + lab(x0 + 2.0, H - 0.3, "$R$", "leg", "north")
    else:
        s += ligne((x0 + 1.2, H), (x0 + W, H))
    s += lampe(x0 + W, H, x0 + W, 0, eclat, cote=-1)
    s += ligne((x0 + W, 0), (x0, 0))
    s += lab(x0 + W / 2, -0.3, legende, st_leg, "north")
    return s


FIGURES["c_influence"] = tikz(circuit_lampe(0.0, False, 2, f"${fr(I_A, 2)}$ A", "sans résistance :\\\\éclat normal"),
                              circuit_lampe(3.7, True, 1, f"${fr(I_B, 2)}$ A", "avec une résistance :\\\\éclat faible"))
FIGURES["c_ohmmetre"] = tikz(ohmmetre("$0{,}220$", ("rouge", "rouge", "brun", "or")),
                             lab(1.6, 0.25, "ohmmètre, calibre $2$ k$\\Omega$ :\\\\$R = 0{,}220$ k$\\Omega = 220~\\Omega$", "leg", "west"),
                             lab(2.2, -2.9, "dipôle retiré\\\\du circuit", "legG", "west"))


def position(x0, avant, legende):
    W, H = 2.4, 1.8
    s = dip(x0, 0, x0, H, "pile")
    if avant:
        s += dip(x0, H, x0 + 1.4, H, "R") + ligne((x0 + 1.4, H), (x0 + W, H)) + lampe(x0 + W, H, x0 + W, 0, 1, cote=-1)
        s += lab(x0 + 0.7, H + 0.25, "$R$", "leg", "south")
    else:
        s += lampe(x0, H, x0 + 1.4, H, 1) + ligne((x0 + 1.4, H), (x0 + W, H)) + dip(x0 + W, H, x0 + W, 0, "R")
        s += lab(x0 + W - 0.3, H / 2, "$R$", "leg", "east")
    s += ligne((x0 + W, 0), (x0 + 1.8, 0)) + amp(x0 + 0.6, x0 + 1.8, 0, f"${fr(I_B, 2)}$ A", haut=False, sens=-1) + ligne((x0 + 0.6, 0), (x0, 0))
    s += lab(x0 + W / 2, -1.05, legende, "legG", "north")
    return s


FIGURES["c_position"] = tikz(position(0.0, True, "résistance\\\\avant la lampe"), position(3.9, False, "résistance\\\\après la lampe"))


def del_circuit(r_lab="$R$", apres=False, fleches=False, tensions=None, data=None, legende=None, st_leg="legG", pile="$4{,}5$ V"):
    W, H = 2.8, 2.0
    s = dip(0, 0, 0, H, "pile")
    if pile:
        s += lab(-0.55, H / 2, pile, "legB", "east")
    if not apres:
        s += dip(0, H, 1.6, H, "R") + ligne((1.6, H), (W, H))
        s += lab(0.8, H + 0.25, r_lab, "leg", "south")
    else:
        s += ligne((0, H), (W, H))
    s += dip(W, H, W, 0, "DEL", cote=1)
    s += lab(W - 0.35, H / 2, "DEL", "leg", "east")
    if apres:
        s += dip(W, 0, 1.2, 0, "R") + ligne((1.2, 0), (0, 0))
        s += lab(2.0, -0.3, r_lab, "leg", "north")
    else:
        s += ligne((W, 0), (0, 0))
    if fleches:
        s += I_fl(2.2, H, "d") + I_fl(0.6, 0, "g")
    if tensions:
        uR, uD = tensions
        s += lab(0.8, H + 0.7, uR, "legV", "south") + lab(W + 0.75, H / 2, uD, "legB", "west")
    if data:
        s += lab(W + 0.75, H / 2, data, "leg", "west")
    if legende:
        s += lab(1.4, -0.85 if apres else -0.3, legende, st_leg, "north")
    return tikz(s)


FIGURES["c_del"] = del_circuit("résistance de\\\\protection", fleches=True,
                               legende="la résistance limite\\\\l’intensité dans la DEL")


def montage(val_A=None, val_V=None, r_lab="$R$", legende=None, st_leg="legG", col_V="otGreenDark"):
    W, H = 2.6, 2.0
    s = gen_reglable(0, 0, H)
    s += lab(-0.6, H / 2, "générateur\\\\réglable", "legG", "east")
    s += amp(0, 1.6, H, val_A) + ligne((1.6, H), (W, H))
    s += dip(W, H, W, 0, "R") + ligne((W, 0), (0, 0))
    s += voltmetre_sur(W, H - 0.25, 0.25, 1.1, val_V, True, col_V)
    s += lab(W - 0.3, H / 2, r_lab, "leg", "east")
    if legende:
        s += lab(1.6, -0.3, legende, st_leg, "north")
    return tikz(s)


FIGURES["c_montage"] = montage("$I$", "$U$", legende="ampèremètre en série,\\\\voltmètre en dérivation aux bornes de $R$")
R_C = 100
PTS_C = [(i, R_C * i / 1000) for i in (0, 10, 20, 30, 40, 50, 60)]
FIGURES["c_caracteristique"] = graphe(PTS_C, 66, 6.9, "0,10,...,60", "0,1,...,6", droite=(64, 6.4),
                                      legende="droite passant par l’origine :\\\\$U$ et $I$ sont proportionnels")
FIGURES["c_loi"] = tikz(carte([("\\fontsize{16}{19}\\selectfont $U = R \\times I$", "legN"),
                               ("$U$ : tension en volts (V)", "leg"), ("$R$ : résistance en ohms ($\\Omega$)", "leg"),
                               ("$I$ : intensité en ampères (A)", "leg"), ("donc $I = U \\div R$ et $R = U \\div I$", "legV")],
                              larg=6.2, h_l=0.66))
ORDRES = [["dipôle", "résistance"], ["fil de connexion", "presque $0~\\Omega$"],
          ["résistance de\\\\protection d’une DEL", "$100$ à $470~\\Omega$"],
          ["corps humain", "$1$ à $100$ k$\\Omega$"], ["plastique, air sec", "immense :\\\\isolant"]]
FIGURES["c_ordres"] = tikz(tableau_fig(ORDRES, [4.2, 3.0]))

# ###################################################################### EXERCICES
I1_A, I1_B = 0.30, 0.18
FIGURES["en1_circuits"] = tikz(circuit_lampe(0.0, False, 0, f"${fr(I1_A, 2)}$ A", "circuit A"),
                               circuit_lampe(3.7, True, 0, f"${fr(I1_B, 2)}$ A", "circuit B"))
FIGURES["ex1_cor"] = tikz(circuit_lampe(0.0, False, 2, f"${fr(I1_A, 2)}$ A", "éclat normal"),
                          circuit_lampe(3.7, True, 1, f"${fr(I1_B, 2)}$ A", "éclat faible :\\\\intensité plus petite", "legV"))
T1 = [["résistance ajoutée", "intensité"], ["aucune", "$0{,}30$ A"], ["$10~\\Omega$", "$0{,}18$ A"], ["$47~\\Omega$", "$0{,}08$ A"]]
FIGURES["ex1_cor2"] = tikz(tableau_fig(T1, [3.8, 2.4]),
                           lab(3.1, -hauteur_tableau(T1) - 0.2, "plus $R$ est grande,\\\\plus $I$ est petite", "legV", "north"))

BANDES2 = ("jaune", "violet", "brun", "or")
FIGURES["en2_ohmmetre"] = tikz(ohmmetre("$0{,}470$", BANDES2),
                               lab(1.6, 0.25, "multimètre en ohmmètre,\\\\calibre $2$ k$\\Omega$", "leg", "west"))
FIGURES["ex2_cor"] = tikz(ohmmetre("$0{,}470$", BANDES2),
                          lab(1.6, 0.25, "$R = 0{,}470$ k$\\Omega$\\\\$R = 470~\\Omega$", "legV", "west"),
                          lab(2.2, -2.9, "dipôle retiré\\\\du circuit", "legG", "west"))
FIGURES["ex2_cor2"] = tikz(tableau_fig([["valeur", "conversion"], ["$0{,}470$ k$\\Omega$", "$470~\\Omega$"],
                                        ["$4{,}7$ k$\\Omega$", "$4~700~\\Omega$"], ["$2~200~\\Omega$", "$2{,}2$ k$\\Omega$"],
                                        ["$1$ M$\\Omega$", "$1~000~000~\\Omega$"]], [2.6, 3.0]))

FIGURES["en3_del"] = del_circuit()
FIGURES["ex3_cor"] = del_circuit(fleches=True, legende="le triangle de la DEL pointe dans le sens\\\\du courant ; $R$ limite l’intensité", st_leg="legV")
FIGURES["ex3_cor2"] = del_circuit(apres=True, fleches=True, legende="résistance après la DEL :\\\\même intensité, DEL protégée", st_leg="legV")

R4, I4 = 220, 0.020
FIGURES["en4_montage"] = montage("$20{,}0$ mA", "?", f"$R = {R4}~\\Omega$", col_V="otNavy")
FIGURES["ex4_cor"] = montage("$20{,}0$ mA", "$4{,}40$ V", f"$R = {R4}~\\Omega$",
                             legende="$U = 220 \\times 0{,}020 = 4{,}4$ V", st_leg="legV")
T4 = [["$I$ (mA)", "$I$ (A)", "$U = R \\times I$"], ["$20$", "$0{,}020$", "$4{,}4$ V"], ["$30$", "$0{,}030$", "$6{,}6$ V"],
      ["$25$", "$0{,}025$", "$5{,}5$ V"]]
FIGURES["ex4_cor2"] = tikz(tableau_fig(T4, [1.8, 1.8, 2.4]))

U5, I5, I5b = 6.0, 0.050, 0.012
FIGURES["en5_mesures"] = montage("$50{,}0$ mA", "$6{,}00$ V", "$R = ?$", col_V="otNavy")
FIGURES["ex5_cor"] = montage("$50{,}0$ mA", "$6{,}00$ V", "$R = 120~\\Omega$",
                             legende="$R = 6{,}00 \\div 0{,}050 = 120~\\Omega$", st_leg="legV", col_V="otNavy")
T5 = [["résistance", "intensité\\\\sous $6{,}0$ V"], ["$120~\\Omega$", "$50$ mA"], ["$500~\\Omega$", "$12$ mA"]]
FIGURES["ex5_cor2"] = tikz(tableau_fig(T5, [2.6, 2.6]),
                           lab(2.6, -hauteur_tableau(T5) - 0.2, "plus $R$ est grande,\\\\plus $I$ est petite", "legV", "north"))

R6 = 150
PTS6 = [(i, R6 * i / 1000) for i in (0, 10, 20, 30, 40)]
FIGURES["en6_graphe"] = graphe(PTS6, 44, 6.6, "0,10,...,40", "0,1.5,...,6", droite=(42, 6.3))
LECT6 = ("\\draw[otGreenDark,line width=0.9pt,dashed] (axis cs:20,0) -- (axis cs:20,3) -- (axis cs:0,3);\n"
         "\\draw[red!70!black,line width=0.9pt,dashed] (axis cs:0,4.5) -- (axis cs:30,4.5) -- (axis cs:30,0);\n")
FIGURES["ex6_cor"] = graphe(PTS6, 44, 6.6, "0,10,...,40", "0,1.5,...,6", droite=(42, 6.3), extra=LECT6,
                            legende="$I = 20$ mA donne $U = 3{,}0$ V ;\\\\$U = 4{,}5$ V donne $I = 30$ mA")
T6 = [["$U$ (V)", "$I$ (A)", "$U \\div I$"], ["$1{,}5$", "$0{,}010$", "$150~\\Omega$"], ["$3{,}0$", "$0{,}020$", "$150~\\Omega$"],
      ["$4{,}5$", "$0{,}030$", "$150~\\Omega$"], ["$6{,}0$", "$0{,}040$", "$150~\\Omega$"]]
FIGURES["ex6_cor2"] = tikz(tableau_fig(T6, [1.8, 1.8, 2.0]))

U7_G, U7_D, I7_D = 4.5, 2.0, 0.020
FIGURES["en7_del"] = del_circuit("$R = ?$", data="DEL :\\\\$2{,}0$ V ; $20$ mA")
FIGURES["ex7_cor"] = del_circuit("$R$", tensions=("$U_R = 2{,}5$ V", "$U_{\\mathrm{DEL}} = 2{,}0$ V"), pile="$U_G = 4{,}5$ V",
                                 legende="$U_R = 4{,}5 - 2{,}0 = 2{,}5$ V", st_leg="legV")
T7 = [["résistance", "intensité", "DEL"], ["$100~\\Omega$", "$25$ mA", "en danger"], ["$125~\\Omega$", "$20$ mA", "idéale"],
      ["$150~\\Omega$", "$17$ mA", "protégée"]]
FIGURES["ex7_cor2"] = tikz(tableau_fig(T7, [2.2, 2.0, 2.2]),
                           lab(3.2, -hauteur_tableau(T7) - 0.2, "$I = 2{,}5 \\div R$", "legV", "north"))

R8 = 100
MES8 = [(0.0, 0), (1.5, 15), (3.0, 30), (4.5, 45), (6.0, 60)]
T8 = [["$U$ (V)", "$I$ (mA)"]] + [[f"${fmt(u)}$" if u == 0 else f"${fr(u)}$", f"${i}$"] for u, i in MES8]
FIGURES["en8_tableau"] = tikz(tableau_fig(T8, [2.2, 2.2]))
FIGURES["ex8_cor"] = montage("$I$", "$U$", legende="ampèremètre en série,\\\\voltmètre en dérivation", st_leg="legV")
FIGURES["ex8_cor2"] = graphe([(i, u) for u, i in MES8], 66, 6.9, "0,15,...,60", "0,1.5,...,6", droite=(64, 6.4),
                             legende="$R = U \\div I = 6{,}0 \\div 0{,}060 = 100~\\Omega$")


def radiateur_dessin(cor=False):
    s = ""
    x, y = 0.0, 0.25
    s += f"\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.8pt,rounded corners=3pt] ({x:.2f},{y:.2f}) rectangle ({x + 2.5:.2f},{y + 1.5:.2f});\n"
    for k in range(6):
        fx = x + 0.2 + 0.38 * k
        s += f"\\draw[otInk!55,line width=0.6pt,rounded corners=2pt] ({fx:.2f},{y + 0.15:.2f}) rectangle ({fx + 0.25:.2f},{y + 1.35:.2f});\n"
    for fx in (0.25, 2.1):
        s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.5pt] ({x + fx:.2f},{y - 0.25:.2f}) rectangle ({x + fx + 0.15:.2f},{y:.2f});\n"
    for k in range(3):
        cx = x + 0.6 + 0.65 * k
        s += (f"\\draw[otOrange!85!black,line width=0.9pt,line cap=round] ({cx:.2f},{y + 1.65:.2f}) .. controls ({cx + 0.18:.2f},{y + 1.8:.2f}) and "
              f"({cx - 0.18:.2f},{y + 1.95:.2f}) .. ({cx:.2f},{y + 2.1:.2f}) .. controls ({cx + 0.18:.2f},{y + 2.25:.2f}) and ({cx - 0.18:.2f},{y + 2.4:.2f}) .. ({cx:.2f},{y + 2.55:.2f});\n")
    sx, sy = -2.2, 0.9
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=4pt] ({sx - 0.6:.2f},{sy - 0.6:.2f}) rectangle ({sx + 0.6:.2f},{sy + 0.6:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.7pt] ({sx:.2f},{sy:.2f}) circle (0.4);\n\\fill[otInk!80] ({sx - 0.15:.2f},{sy:.2f}) circle (0.07);\n\\fill[otInk!80] ({sx + 0.15:.2f},{sy:.2f}) circle (0.07);\n"
    s += f"\\draw[otInk!80,line width=1.3pt] ({sx + 0.25:.2f},{sy - 0.1:.2f}) .. controls ({sx + 1.0:.2f},{sy - 0.9:.2f}) and ({x - 0.6:.2f},{y + 0.1:.2f}) .. ({x:.2f},{y + 0.35:.2f});\n"
    s += f"\\node[leg,anchor=north] at ({sx:.2f},{sy - 0.75:.2f}) {{prise : $230$ V}};\n"
    s += f"\\node[leg,anchor=north] at ({x + 1.25:.2f},{y - 0.35:.2f}) {{radiateur\\\\$R = 46~\\Omega$}};\n"
    return tikz(s)


U9, R9, DISJ9 = 230, 46, 16
FIGURES["en9_radiateur"] = radiateur_dessin()
FIGURES["ex9_cor"] = tikz(carte([("$I = U \\div R$", "leg"), ("$I = 230 \\div 46$", "leg"), ("$I = 5$ A", "legV")],
                                titre="radiateur sous $230$ V", larg=4.6))


def deux_radiateurs():
    H = 2.4
    xs = (1.9, 3.8)
    s = secteur(0, 0, H) + ligne((0, H), (xs[-1], H)) + ligne((xs[-1], 0), (0, 0))
    for k, xx in enumerate(xs):
        s += dip(xx, H, xx, 0, "R")
        s += lab(xx + 0.32, H / 2, f"$I_{k + 1} = 5$ A", "legV", "west")
    s += pt(xs[0], H) + pt(xs[0], 0)
    s += lab(-0.5, H / 2, "prise\\\\$230$ V", "legB", "east")
    s += lab(0.95, H + 0.1, "$I = 10$ A", "legR", "south")
    s += lab(2.1, -0.3, "loi des nœuds : $5 + 5 = 10$ A", "legV", "north")
    return tikz(s)


FIGURES["ex9_cor2"] = deux_radiateurs()


def danger(cor=False):
    s = ("\\filldraw[fill=yellow!85!orange,draw=black,line width=1.6pt,line join=round,rounded corners=3pt] (0,0) -- (2.0,0) -- (1.0,1.75) -- cycle;\n"
         "\\fill[black] (1.12,1.32) -- (0.78,0.78) -- (1.0,0.78) -- (0.86,0.25) -- (1.24,0.92) -- (1.02,0.92) -- (1.2,1.32) -- cycle;\n")
    s += "\\begin{scope}[shift={(4.8,-0.2)}]\n" + carte([("prise : $230$ V", "leg"), ("peau mouillée : $2~000~\\Omega$", "legB"),
                                                        ("peau sèche : $50~000~\\Omega$", "legB"), ("danger au-delà de $30$ mA", "legR")],
                                                       larg=5.2, h_l=0.55, titre="données") + "\\end{scope}\n"
    return tikz(s)


U10, R10_M, R10_S, SEUIL10 = 230, 2000, 50000, 30
FIGURES["en10_danger"] = danger()
FIGURES["ex10_cor"] = tikz(carte([("$I = 230 \\div 2~000$", "leg"), ("$I = 0{,}115$ A $= 115$ mA", "legR"),
                                  ("$115$ mA $> 30$ mA : danger", "legR")], titre="peau mouillée", larg=4.8))


def barres10():
    k = 0.03
    s = ""
    for x, val, col, txt, nom in ((0.0, 115, "red!55", "$115$ mA", "peau\\\\mouillée"), (1.8, 4.6, "otGreenDark!55", "$4{,}6$ mA", "peau\\\\sèche")):
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.6pt] ({x:.2f},0) rectangle ({x + 0.9:.2f},{val * k:.3f});\n"
        s += lab(x + 0.45, val * k + 0.08, txt, "leg", "south")
        s += lab(x + 0.45, -0.1, nom, "leg", "north")
    s += ligne((-0.3, 0), (3.0, 0))
    s += f"\\draw[red!75!black,line width=1.0pt,dashed] (-0.3,{SEUIL10 * k:.2f}) -- (3.0,{SEUIL10 * k:.2f});\n"
    s += lab(3.1, SEUIL10 * k, "seuil de danger :\\\\$30$ mA", "legR", "west")
    return tikz(s)


FIGURES["ex10_cor2"] = barres10()
