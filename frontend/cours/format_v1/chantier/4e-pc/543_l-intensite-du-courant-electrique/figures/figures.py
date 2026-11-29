# -*- coding: utf-8 -*-
"""Figures de la notion « L'intensité du courant électrique » (Quatrième, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : symboles normalisés repris du chapitre de 3e (pile : trait long et fin = borne +) ; sens conventionnel du
courant, de la borne + vers la borne − à l'extérieur du générateur ; ampèremètre toujours EN SÉRIE, courant entrant par la
borne A (ou mA) et sortant par COM ; DEL dessinée dans le sens passant sauf quand l'énoncé la retourne ; valeurs relues par
la vérification (unicité en série, loi des nœuds). Les schémas d'énoncé ne portent jamais la réponse.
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


# ###################################################################### PROPRE AU CHAPITRE (intensité, 4e)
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


def multimetre(x, y, affiche, calibre="2 A", branche="A", lecture=True):
    """Multimètre vu de face : écran, sélecteur (calibre indiqué), bornes 10 A, A/mA, COM, V."""
    s = f"\\filldraw[fill=yellow!40!orange!25,draw=otInk!80,line width=0.9pt,rounded corners=5pt] ({x - 1.3:.2f},{y - 1.9:.2f}) rectangle ({x + 1.3:.2f},{y + 1.4:.2f});\n"
    s += f"\\filldraw[fill=green!6,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.85:.2f},{y + 0.65:.2f}) rectangle ({x + 0.85:.2f},{y + 1.2:.2f});\n"
    s += f"\\node[leg,font=\\otRegular\\fontsize{{12}}{{14}}\\selectfont] at ({x:.2f},{y + 0.925:.2f}) {{{affiche}}};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt] ({x:.2f},{y - 0.05:.2f}) circle (0.42);\n"
    s += f"\\draw[otInk!85,line width=1.6pt,line cap=round] ({x:.2f},{y - 0.05:.2f}) -- ({x + 0.27:.2f},{y + 0.22:.2f});\n"
    s += f"\\node[legP,anchor=west] at ({x + 0.38:.2f},{y + 0.36:.2f}) {{{calibre}}};\n" if calibre else ""
    for k, (nom, col) in enumerate((("10 A", "red!70!black"), ("mA", "red!70!black"), ("COM", "black"), ("V", "red!70!black"))):
        bx = x - 0.9 + 0.6 * k
        s += f"\\filldraw[fill={col},draw=otInk!80,line width=0.5pt] ({bx:.2f},{y - 1.3:.2f}) circle (0.12);\n"
        s += f"\\node[font=\\otRegular\\fontsize{{6.5}}{{8}}\\selectfont,text=otInk,anchor=south] at ({bx:.2f},{y - 1.15:.2f}) {{{nom}}};\n"
    return s


def boucle(x0, y0, W, H, col="green!55!black"):
    return f"\\draw[{col},line width=4pt,opacity=0.35,line join=round] ({x0:.2f},{y0:.2f}) -- ({x0:.2f},{y0 + H:.2f}) -- ({x0 + W:.2f},{y0 + H:.2f}) -- ({x0 + W:.2f},{y0:.2f}) -- cycle;\n"


# ###################################################################### COURS
FIGURES["c_symboles"] = tikz(symboles())


def sens_cours():
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, W, H, "Kf")
    s += dip(W, H, W, 0, "L", allumee=True, cote=-1)
    s += ligne((W, 0), (0, 0))
    s += I_fl(0.6, H, "d", "$I$", "south") + I_fl(W, 0.5, "b") + I_fl(1.5, 0, "g")
    s += lab(-0.6, 1.0, "générateur", "leg", "east")
    s += lab(W + 0.5, 1.0, "récepteur", "leg", "west")
    s += lab(1.5, -0.3, "le courant sort par la borne $+$ et rentre par la borne $-$", "legR", "north")
    return tikz(s)


FIGURES["c_sens"] = sens_cours()
FIGURES["c_serie_derivation"] = tikz(
    boucle(0.0, 0.0, 2.6, 1.8), serie(0.0), lab(1.3, 2.25, "en série", "legN", "south"), lab(1.3, -0.3, "une seule boucle", "legG", "north"),
    boucle(4.3, 0.0, 1.6, 1.8), boucle(4.38, 0.08, 3.04, 1.64, "otOrange"),
    derivation(4.3), lab(5.9, 2.4, "en dérivation", "legN", "south"), lab(5.9, -0.45, "deux boucles", "legG", "north"))


def ampere_cours():
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.9, H, "A") + com(1.22, H - 0.22, "north west")
    s += ligne((1.9, H), (W, H)) + dip(W, H, W, 0, "L", allumee=True, cote=-1)
    s += ligne((W, 0), (0, 0))
    s += I_fl(0.35, H, "d")
    s += lab(0.95, H + 0.45, "ampèremètre en série", "legN", "south")
    s += lab(1.5, -0.3, "le courant entre\\\\par la borne A et sort\\\\par la borne COM", "legG", "north")
    s += multimetre(4.9, 1.1, "$0{,}25$", "2 A")
    s += lab(4.9, -1.0, "multimètre\\\\en ampèremètre", "leg", "north")
    return tikz(s)


FIGURES["c_ampere"] = ampere_cours()
I_U = 0.25


def unicite_cours():
    W, H = 4.2, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.4, H, "A") + com(0.85, H - 0.22, "north west")
    s += dip(1.4, H, 2.8, H, "L", allumee=True)
    s += ligne((2.8, H), (W, H)) + dip(W, H, W, 0, "M", cote=-1)
    s += ligne((W, 0), (3.0, 0)) + dip(3.0, 0, 1.6, 0, "A") + ligne((1.6, 0), (0, 0))
    s += com(2.15, -0.12, "north east")
    s += ecran(0.7, H + 0.5, f"${fr(I_U, 2)}$ A") + ecran(2.3, -0.75, f"${fr(I_U, 2)}$ A")
    s += lab(W + 0.5, 1.0, "en série :\\\\même intensité\\\\partout", "legV", "west")
    return tikz(s)


FIGURES["c_unicite"] = unicite_cours()
C_N = (0.30, 0.18, 0.12)


def noeuds_cours():
    I, I1, I2 = C_N
    s = derivation(0.0, W1=2.0, W2=2.3, H=2.0, allumees=(True, True))
    s += I_fl(0.75, 2.0, "d", f"$I = {fr(I, 2)}$ A", "south")
    s += I_fl(2.0, 1.6, "b", f"$I_1 = {fr(I1, 2)}$ A", "west")
    s += I_fl(4.3, 1.6, "b", f"$I_2 = {fr(I2, 2)}$ A", "west")
    s += lab(2.1, -0.55, "loi des nœuds : $I = I_1 + I_2$", "legN", "north")
    return tikz(s)


FIGURES["c_noeuds"] = noeuds_cours()


def court_circuit(cor=True, fil_x=3.0, sur="L2"):
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, W, H, "L", allumee=cor)
    s += dip(W, H, W, 0, "L", allumee=False, cote=-1)
    s += ligne((W, 0), (0, 0))
    s += ligne((W, 1.6), (W + 0.9, 1.6), (W + 0.9, 0.4), (W, 0.4)) + pt(W, 1.6) + pt(W, 0.4)
    s += lab(1.5, H + 0.45, "$L_1$", "leg", "south") + lab(W - 0.45, 1.0, "$L_2$", "leg", "east")
    s += lab(W + 1.05, 1.0, "fil de\\\\connexion", "legR", "west")
    if cor:
        s += I_fl(W + 0.9, 1.2, "b", "", None)
        s += lab(1.5, -0.3, "$L_2$ est court-circuitée : elle s’éteint", "legR", "north")
    return tikz(s)


FIGURES["c_court"] = court_circuit()
FIGURES["c_ordres"] = tikz(tableau_fig([["appareil", "intensité"], ["diode\\\\électroluminescente", "environ $20$ mA"],
                                         ["ampoule de\\\\lampe de poche", "environ $0{,}3$ A"], ["démarreur de voiture", "plus de $100$ A"],
                                         ["radiateur de $2~300$ W", "environ $10$ A"]], [4.2, 3.0]))


# ###################################################################### EXERCICES
# ---------------------------------------------------------------------- ex1 : un premier circuit
def circuit1(cor=False):
    W, H = 3.4, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.8, H, "Kf" if cor else "K")
    s += dip(1.8, H, W, H, "L", allumee=cor)
    s += dip(W, H, W, 0, "DEL", cote=-1)
    s += ligne((W, 0), (0, 0))
    if cor:
        s += lab(-0.6, 1.0, "pile", "legV", "east") + lab(0.9, 2.15, "interrupteur\\\\fermé", "legV", "south")
        s += lab(2.6, 2.42, "lampe", "legV", "south") + lab(3.8, 1.0, "diode\\\\électroluminescente", "legV", "west")
        s += I_fl(1.2, 0.0, "g") + I_fl(W, 0.45, "b") + I_fl(1.45, H, "d")
    else:
        s += num(-0.8, 1.0, 1) + num(0.9, 2.55, 2) + num(2.6, 2.55, 3) + num(4.0, 1.0, 4)
    return tikz(s)


FIGURES["en1_circuit"] = circuit1()
FIGURES["ex1_cor"] = circuit1(cor=True)
FIGURES["ex1_cor2"] = tikz(symboles())


# ---------------------------------------------------------------------- ex2 : série ou dérivation
def circuits2(cor=False):
    s = ""
    if cor:
        s += boucle(0.0, 0.0, 2.4, 1.8) + boucle(4.2, 0.0, 1.5, 1.8) + boucle(4.28, 0.08, 2.84, 1.64, "otOrange")
    s += serie(0.0, W=2.4, H=1.8, kinds=("L", "M"), noms=("$L$", "$M$"))
    s += derivation(4.2, W1=1.5, W2=1.5, H=1.8, kinds=("L", "M"), noms=("$L$", "$M$"), noeuds=False)
    s += lab(1.2, 2.3, "circuit A", "legN", "south") + lab(5.7, 2.3, "circuit B", "legN", "south")
    if cor:
        s += lab(1.2, -0.3, "1 boucle : série", "legV", "north") + lab(5.7, -0.3, "2 boucles : dérivation", "legV", "north")
    return tikz(s)


FIGURES["en2_circuits"] = circuits2()
FIGURES["ex2_cor"] = circuits2(cor=True)
FIGURES["ex2_cor2"] = tikz(tableau_fig([["si la lampe grille…", "circuit A", "circuit B"], ["le moteur", "s’arrête", "tourne encore"],
                                        ["pourquoi", "boucle ouverte", "sa boucle\\\\reste fermée"]], [3.4, 2.6, 2.6]))

# ---------------------------------------------------------------------- ex3 : lire un ampèremètre
FIGURES["en3_multimetre"] = tikz(multimetre(0.0, 0.0, "$0{,}32$", "2 A"), lab(1.6, 0.3, "multimètre utilisé\\\\en ampèremètre,\\\\calibre $2$ A", "leg", "west"))


def branchement3():
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, 1.9, H, "A") + com(1.22, H - 0.22, "north west")
    s += ligne((1.9, H), (W, H)) + dip(W, H, W, 0, "M", cote=-1)
    s += ligne((W, 0), (0, 0)) + I_fl(0.35, H, "d", "$I$", "south")
    s += lab(1.5, -0.3, "ampèremètre en série ; COM du côté de la borne $-$", "legV", "north")
    return tikz(s)


FIGURES["ex3_cor"] = branchement3()
FIGURES["ex3_cor2"] = tikz(tableau_fig([["calibre", "convient pour $0{,}32$ A ?"], ["$200$ mA", "non : $320$ mA $> 200$ mA"],
                                        ["$2$ A", "oui, et c’est le plus précis"], ["$10$ A", "oui, mais moins précis"]], [2.0, 4.8]))

# ---------------------------------------------------------------------- ex4 : la guirlande en série
I4 = 0.15


def guirlande4(cor=False):
    s = dip(0, 0, 0, 2.0, "pile")
    s += dip(0, 2.0, 1.4, 2.0, "A") + com(0.85, 1.78, "north west")
    xs = [1.4, 2.4, 3.4, 4.4]
    for a, b in zip(xs, xs[1:]):
        s += dip(a, 2.0, b, 2.0, "L", allumee=True)
    s += dip(4.4, 2.0, 4.4, 0, "L", allumee=True, cote=-1) + ligne((4.4, 0), (0, 0))
    s += ecran(0.7, 2.5, f"${fr(I4, 2)}$ A")
    for k, xx in enumerate((1.9, 2.9, 3.9)):
        s += lab(xx, 1.55, f"$L_{k + 1}$", "leg", "north")
    s += lab(4.8, 1.0, "$L_4$", "leg", "west")
    if cor:
        s += I_fl(2.2, 0, "g", f"${fr(I4, 2)}$ A", "north") + I_fl(4.4, 0.45, "b")
        s += lab(5.35, 1.0, "la même\\\\intensité\\\\traverse\\\\chaque lampe", "legV", "west")
    return tikz(s)


FIGURES["en4_guirlande"] = guirlande4()
FIGURES["ex4_cor"] = guirlande4(cor=True)


def grillee4():
    s = dip(0, 0, 0, 2.0, "pile")
    xs = [0.0, 1.2, 2.4, 3.6]
    for k, (a, b) in enumerate(zip(xs, xs[1:])):
        s += dip(a, 2.0, b, 2.0, "L", allumee=False)
    s += dip(3.6, 2.0, 3.6, 0, "L", allumee=False, cote=-1) + ligne((3.6, 0), (0, 0))
    s += "\\draw[red!75!black,line width=1.4pt] (1.6,1.8) -- (2.0,2.2);\n\\draw[red!75!black,line width=1.4pt] (1.6,2.2) -- (2.0,1.8);\n"
    s += lab(1.8, 2.4, "filament coupé", "legR", "south")
    s += lab(1.8, -0.3, "le circuit est ouvert : plus aucune lampe ne brille", "legR", "north")
    return tikz(s)


FIGURES["ex4_cor2"] = grillee4()

# ---------------------------------------------------------------------- ex5 : la loi des nœuds
I5_L, I5_M = 0.20, 0.35


def noeuds5(cor=False):
    s = derivation(0.0, W1=2.0, W2=2.4, H=2.0, kinds=("L", "M"), noms=("$L$", "$M$"), allumees=(True, False))
    s += I_fl(2.0, 1.55, "b", f"$I_L = {fr(I5_L, 2)}$ A", "west") + I_fl(4.4, 1.55, "b", f"$I_M = {fr(I5_M, 2)}$ A", "west")
    s += I_fl(0.75, 2.0, "d", f"$I = {fr(I5_L + I5_M, 2)}$ A" if cor else "$I = ?$", "south")
    if cor:
        s += lab(2.2, -0.55, f"$I = {fr(I5_L, 2)} + {fr(I5_M, 2)} = {fr(I5_L + I5_M, 2)}$ A", "legV", "north")
    return tikz(s)


FIGURES["en5_noeuds"] = noeuds5()
FIGURES["ex5_cor"] = noeuds5(cor=True)
FIGURES["ex5_cor2"] = tikz(tableau_fig([["branche", "intensité"], ["lampe $L$", "$0{,}20$ A $= 200$ mA"], ["moteur $M$", "$0{,}35$ A $= 350$ mA"],
                                        ["principale", "$0{,}55$ A $= 550$ mA"]], [2.6, 3.6]))

# ---------------------------------------------------------------------- ex6 : conversions et calibres
VAL6 = [("$0{,}45$ A", "$450$ mA", "$2$ A"), ("$80$ mA", "$0{,}08$ A", "$200$ mA"), ("$3{,}2$ A", "$3~200$ mA", "$10$ A")]
FIGURES["en6_mesures"] = tikz(multimetre(0.0, 0.0, "?", "", lecture=False),
                              lab(1.6, 0.0, "calibres disponibles :\\\\$200$ mA, $2$ A et $10$ A", "leg", "west"))
FIGURES["ex6_cor"] = tikz(tableau_fig([["intensité", "conversion"]] + [[a, b] for a, b, c in VAL6], [2.6, 2.6]))
FIGURES["ex6_cor2"] = tikz(tableau_fig([["intensité", "calibre choisi"]] + [[a, c] for a, b, c in VAL6], [2.6, 2.8]))

# ---------------------------------------------------------------------- ex7 : l'éclairage d'une voiture
I7_PH, I7_RAD, I7_ANTI, FUS7 = 4.5, 1.2, 2.5, 15


def voiture7(cor=False):
    H = 2.2
    xs = [1.6, 3.2, 4.8]
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (xs[-1], H)) + ligne((xs[-1], 0), (0, 0))
    for k, (xx, kind, nom) in enumerate(zip(xs, ("L", "L", "R"), ("phare\\\\gauche", "phare\\\\droit", "autoradio"))):
        s += dip(xx, H, xx, 0, kind, allumee=True, cote=-1)
        if k < 2:
            s += pt(xx, H) + pt(xx, 0)
        val = (I7_PH, I7_PH, I7_RAD)[k]
        s += lab(xx, -0.25, f"{nom}\\\\${fr(val, 1)}$ A", "leg", "north")
    s += lab(-0.6, 1.1, "batterie", "leg", "east")
    if cor:
        tot = 2 * I7_PH + I7_RAD
        s += I_fl(0.8, H, "d", f"$I = {fr(tot, 1)}$ A", "south")
    return tikz(s)


FIGURES["en7_voiture"] = voiture7()
FIGURES["ex7_cor"] = voiture7(cor=True)
FIGURES["ex7_cor2"] = tikz(tableau_fig([["situation", "intensité totale", "fusible de $15$ A"], ["phares et autoradio", "$10{,}2$ A", "intact"],
                                        ["avec les deux\\\\antibrouillards", "$15{,}2$ A", "il fond"]], [2.9, 2.6, 2.6]))

# ---------------------------------------------------------------------- ex8 : le court-circuit
FIGURES["en8_court"] = court_circuit(cor=False)
FIGURES["ex8_cor"] = court_circuit(cor=True)


def generateur8():
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile")
    s += dip(0, H, W, H, "L", allumee=False) + ligne((W, H), (W, 0), (0, 0))
    s += ligne((0, 1.6), (-0.9, 1.6), (-0.9, 0.4), (0, 0.4)) + pt(0, 1.6) + pt(0, 0.4)
    s += I_fl(-0.9, 1.2, "b")
    s += lab(-1.05, 1.0, "fil", "legR", "east")
    s += lab(1.5, -0.3, "générateur court-circuité : intensité très grande,\\\\les fils et la pile chauffent : danger", "legR", "north")
    return tikz(s)


FIGURES["ex8_cor2"] = generateur8()

# ---------------------------------------------------------------------- ex9 : la multiprise
APP9 = [("grille-pain", 4.3), ("bouilloire", 8.7), ("lampe", 0.3)]
RAD9, MAX9 = 6.5, 16


def multiprise9(cor=False):
    pas = 2.0
    s = f"\\filldraw[fill=white,draw=otInk!80,line width=0.9pt,rounded corners=4pt] (0,0) rectangle ({0.9 * 2 + 3 * pas:.2f},0.9);\n"
    for k in range(4):
        cx = 0.9 + pas * k
        s += f"\\draw[otInk!70,line width=0.7pt] ({cx:.2f},0.45) circle (0.3);\n\\fill[otInk!80] ({cx - 0.1:.2f},0.45) circle (0.05);\n\\fill[otInk!80] ({cx + 0.1:.2f},0.45) circle (0.05);\n"
    s += "\\draw[otInk!80,line width=2pt] (0,0.45) -- (-0.4,0.45);\n"
    for k, (nom, I) in enumerate(APP9):
        cx = 0.9 + pas * k
        s += f"\\draw[otInk!70,line width=1pt] ({cx:.2f},0.9) -- ({cx:.2f},1.5);\n"
        s += f"\\node[leg,anchor=south] at ({cx:.2f},1.55) {{{nom}\\\\${fr(I, 1)}$ A}};\n"
    s += f"\\node[legG,anchor=north] at ({(0.9 * 2 + 3 * pas) / 2:.2f},-0.1) {{multiprise : $16$ A au maximum}};\n"
    if cor:
        tot = sum(I for _, I in APP9)
        s += f"\\node[legV,anchor=north] at ({(0.9 * 2 + 3 * pas) / 2:.2f},-0.55) {{en dérivation : $I = {fr(tot, 1)}$ A $< 16$ A}};\n"
    return tikz(s)


FIGURES["en9_multiprise"] = multiprise9()
FIGURES["ex9_cor"] = multiprise9(cor=True)
FIGURES["ex9_cor2"] = tikz(tableau_fig([["situation", "intensité", "risque"], ["trois appareils", "$13{,}3$ A", "aucun"],
                                        ["avec le radiateur", "$19{,}8$ A", "surchauffe"]], [2.9, 2.0, 2.2]))

# ---------------------------------------------------------------------- ex10 : l'éclairage du vélo
I10_L, I10_D = 0.30, 0.020


def velo10(cor=False, inverse=False):
    W1, W2, H = 2.0, 2.4, 2.0
    s = dip(0, 0, 0, H, "pile") + ligne((0, H), (W1 + W2, H)) + ligne((W1 + W2, 0), (0, 0))
    s += dip(W1, H, W1, 0, "L", allumee=True, cote=-1) + pt(W1, H) + pt(W1, 0)
    if inverse:
        s += dip(W1 + W2, 0, W1 + W2, H, "DEL", cote=1)
    else:
        s += dip(W1 + W2, H, W1 + W2, 0, "DEL", cote=-1)
    s += lab(W1 - 0.45, 1.0, "phare", "leg", "east") + lab(W1 + W2, -0.25, "feu arrière (DEL)", "leg", "north")
    if cor and not inverse:
        s += I_fl(W1, 1.55, "b", "$0{,}30$ A", "west") + I_fl(W1 + W2, 1.55, "b", "$20$ mA", "west")
        s += I_fl(0.7, H, "d", "$I = 0{,}32$ A", "south")
    if inverse:
        s += lab(2.2, -0.8, "DEL dans le sens bloquant :\\\\aucun courant dans sa branche ;\\\\le phare reste allumé : $I = 0{,}30$ A", "legR", "north")
    return tikz(s)


FIGURES["en10_velo"] = velo10()
FIGURES["ex10_cor"] = velo10(cor=True)
FIGURES["ex10_cor2"] = velo10(inverse=True)
