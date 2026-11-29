# -*- coding: utf-8 -*-
"""Figures de la notion « Résistance et loi d'Ohm » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- symboles normalisés du collège (mêmes conventions qu'en 528) : pile (trait long = +), résistance (rectangle),
  résistance variable (rectangle traversé d'une flèche), thermistance (rectangle barré), photorésistance (rectangle et
  deux flèches de lumière), DEL dans le sens passant ; ampèremètre en série, voltmètre en dérivation, COM vers le − ;
- anneaux de couleur exacts : 47 Ω = jaune, violet, noir, or ; 2,2 kΩ = rouge, rouge, rouge, or ;
- toutes les droites U(I) sont tracées à partir de U = R × I ; la thermistance suit
  R = R25 × exp(B (1/T − 1/298,15)) avec R25 = 10 kΩ et B = 3 950 K ; valeurs relues par verif_529.py ;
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
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  courbe/.style={otNavy,line width=1.2pt},
  rappel/.style={otMuted,line width=0.45pt},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.85cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  reserv/.style={draw=otOrange!80!black,line width=0.9pt,fill=otOrange!8,rounded corners=8pt,minimum height=0.85cm,minimum width=1.4cm,leg},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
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


# ====================================================================== dipôles (axe local x : de (x1, y1) vers (x2, y2))
DEMI = {"pile": (0.08, 0.08), "pileV": (0.08, 0.08), "R": (0.45, 0.45), "Rv": (0.45, 0.45), "CTN": (0.45, 0.45),
        "LDR": (0.45, 0.45), "L": (0.25, 0.25), "M": (0.3, 0.3), "A": (0.3, 0.3), "V": (0.3, 0.3), "DEL": (0.18, 0.14)}


def corps(kind, eclat=0.0, cote=1, col="otInk"):
    c = cote
    if kind in ("pile", "pileV"):
        s = ("\\draw[otInk!90,line width=0.9pt] (0.08,-0.34) -- (0.08,0.34);\n"
             "\\draw[otInk!90,line width=2.6pt] (-0.08,-0.18) -- (-0.08,0.18);\n"
             f"\\node[legR,inner sep=0pt] at (0.27,{0.38 * c:.2f}) {{$+$}};\n"
             f"\\node[legB,inner sep=0pt] at (-0.27,{0.38 * c:.2f}) {{$-$}};\n")
        if kind == "pileV":
            s += "\\draw[otInk!80,line width=0.7pt,-{Stealth[length=1.6mm]}] (-0.36,-0.5) -- (0.1,0.18);\n"
        return s
    if kind == "R":
        return f"\\draw[fil,draw={col},fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
    if kind == "Rv":
        return ("\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
                "\\draw[otInk!85,line width=0.7pt,-{Stealth[length=1.7mm]}] (-0.4,-0.4) -- (0.42,0.4);\n")
    if kind == "CTN":
        return ("\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
                "\\draw[otInk!85,line width=0.7pt] (-0.4,-0.38) -- (0.3,0.38) -- (0.55,0.38);\n")
    if kind == "LDR":
        return ("\\draw[fil,fill=white] (-0.45,-0.15) rectangle (0.45,0.15);\n"
                f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=1.7mm]}}] (-0.5,{0.75 * c:.2f}) -- (-0.22,{0.24 * c:.2f});\n"
                f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=1.7mm]}}] (-0.08,{0.75 * c:.2f}) -- (0.2,{0.24 * c:.2f});\n")
    if kind == "L":
        s = ("\\draw[fil,fill=white] (0,0) circle (0.25);\n"
             "\\draw[fil] (-0.177,-0.177) -- (0.177,0.177) (-0.177,0.177) -- (0.177,-0.177);\n")
        if eclat > 0:
            for a in (40, 140, 220, 320):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                s += f"\\draw[otOrange,line width=0.9pt,line cap=round] ({0.33 * ca:.3f},{0.33 * sa:.3f}) -- ({(0.33 + 0.16 * eclat) * ca:.3f},{(0.33 + 0.16 * eclat) * sa:.3f});\n"
        return s
    if kind in ("M", "A", "V"):
        return f"\\draw[fil,fill=white] (0,0) circle (0.3);\n\\node[leg,inner sep=0pt] at (0,0) {{{kind}}};\n"
    if kind == "DEL":
        s = ("\\draw[fil,fill=white,line join=round] (-0.18,-0.2) -- (-0.18,0.2) -- (0.14,0) -- cycle;\n"
             "\\draw[fil] (0.14,-0.2) -- (0.14,0.2);\n")
        for dx in (-0.06, 0.08):
            s += (f"\\draw[otOrange!85!black,line width=0.7pt,-{{Stealth[length=1.4mm]}}] ({dx:.2f},{0.25 * c:.2f}) -- "
                  f"({dx + 0.17:.2f},{0.48 * c:.2f});\n")
        return s
    raise ValueError(kind)


def dip(x1, y1, x2, y2, kind, eclat=0.0, cote=1, col="otInk"):
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    h1, h2 = DEMI[kind]
    ang = math.degrees(math.atan2(uy, ux))
    s = f"\\draw[fil] ({x1:.3f},{y1:.3f}) -- ({cx - ux * h1:.3f},{cy - uy * h1:.3f}) ({cx + ux * h2:.3f},{cy + uy * h2:.3f}) -- ({x2:.3f},{y2:.3f});\n"
    s += f"\\begin{{scope}}[shift={{({cx:.3f},{cy:.3f})}},rotate={ang:.1f}]\n" + corps(kind, eclat, cote, col) + "\\end{scope}\n"
    return s


def I_fl(x, y, sens, txt="", ancre=None, st="legR", d=0.14):
    dx, dy = {"d": (1, 0), "g": (-1, 0), "h": (0, 1), "b": (0, -1)}[sens]
    s = f"\\draw[courant] ({x - dx * 0.2:.3f},{y - dy * 0.2:.3f}) -- ({x + dx * 0.2:.3f},{y + dy * 0.2:.3f});\n"
    if txt:
        ox, oy = {"south": (0, d), "north": (0, -d), "west": (d, 0), "east": (-d, 0)}[ancre]
        s += lab(x + ox, y + oy, txt, st, ancre)
    return s


def com(x, y, ancre="north"):
    return f"\\node[leg,anchor={ancre},font=\\otRegular\\fontsize{{7.5}}{{9}}\\selectfont,text=otMuted] at ({x:.3f},{y:.3f}) {{COM}};\n"


def graphe(xmax, ymax, kx, ky, xpas, ypas, xlab, ylab, fx=None, fy=None):
    L, H = xmax * kx, ymax * ky
    s = f"\\draw[axe] (0,0) -- ({L + 0.35:.2f},0);\n\\draw[axe] (0,0) -- (0,{H + 0.35:.2f});\n"
    n = 0
    while n * xpas <= xmax + 1e-9:
        v = n * xpas
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * kx:.3f},0.06) -- ({v * kx:.3f},-0.06);\n\\node[leg,anchor=north] at ({v * kx:.3f},-0.08) {{${(fx or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    n = 1
    while n * ypas <= ymax + 1e-9:
        v = n * ypas
        s += f"\\draw[otInk!70,line width=0.5pt] (0.06,{v * ky:.3f}) -- (-0.06,{v * ky:.3f});\n\\node[leg,anchor=east] at (-0.08,{v * ky:.3f}) {{${(fy or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    s += f"\\node[leg,anchor=west] at ({L + 0.4:.2f},0) {{{xlab}}};\n\\node[leg,anchor=south] at (0,{H + 0.4:.2f}) {{{ylab}}};\n"
    return s


def virg(nd):
    return lambda z: "0" if abs(z) < 1e-12 else f"{z:.{nd}f}".replace(".", "{,}")


def diagramme(conv, entree, sorties, x0=0.0, y0=0.0, reservoir=None, nom="C"):
    COUL = {"électrique": "blue!65!black", "thermique": "red!70!black", "lumineuse": "yellow!70!orange", "chimique": "violet!70!black"}
    COULT = dict(COUL, lumineuse="orange!85!black")
    s = ""
    xc = x0 + (4.7 if reservoir else 2.9)
    s += f"\\node[conv] ({nom}) at ({xc:.2f},{y0:.2f}) {{{conv}}};\n"
    if reservoir:
        s += f"\\node[reserv] ({nom}R) at ({x0 + 0.7:.2f},{y0:.2f}) {{{reservoir}}};\n"
        depart = f"({nom}R.east)"
        milieu = f"({nom}R.east)!0.5!({nom}.west)"
    else:
        depart = f"($({nom}.west)+(-2.0,0)$)"
        milieu = f"({nom}.west)+(-1.0,0)"
    s += f"\\draw[flE,{COUL[entree]}] {depart} -- ({nom}.west);\n"
    s += f"\\node[leg,anchor=south,text={COULT[entree]}] at ($ {milieu}+(0,0.12) $) {{énergie\\\\{entree}}};\n"
    n = len(sorties)
    for i, (forme, utile) in enumerate(sorties):
        dy = (0.65 - 1.3 * i) if n == 2 else 0.0
        s += f"\\draw[flE,{COUL[forme]}] ($({nom}.east)+(0,{dy * 0.35:.3f})$) -- ($({nom}.east)+(0.55,{dy:.3f})$) -- ($({nom}.east)+(1.45,{dy:.3f})$);\n"
        suffixe = ("\\\\(utile)" if utile else "\\\\(perdue)") if n > 1 else ""
        s += f"\\node[leg,anchor=west,text={COULT[forme]}] at ($({nom}.east)+(1.5,{dy:.3f})$) {{énergie\\\\{forme}{suffixe}}};\n"
    return s


# ====================================================================== dessins réalistes : résistance à anneaux et multimètre
ANNEAUX = {"47": ("yellow!85!orange", "violet!80!black", "black", "yellow!60!brown"),
           "2k2": ("red!80!black", "red!80!black", "red!80!black", "yellow!60!brown")}


def composant(x, y, code="47", L=1.3):
    """Résistance réelle vue de côté : corps beige arrondi, quatre anneaux de couleur, pattes métalliques."""
    s = f"\\draw[otInk!55,line width=1.2pt] ({x - L / 2 - 0.55:.3f},{y:.3f}) -- ({x + L / 2 + 0.55:.3f},{y:.3f});\n"
    s += f"\\filldraw[fill=orange!22!white,draw=otInk!60,line width=0.6pt,rounded corners=4pt] ({x - L / 2:.3f},{y - 0.2:.3f}) rectangle ({x + L / 2:.3f},{y + 0.2:.3f});\n"
    for k, coul in enumerate(ANNEAUX[code]):
        xa = x - L / 2 + 0.25 + 0.22 * k + (0.18 if k == 3 else 0)
        s += f"\\fill[{coul}] ({xa - 0.05:.3f},{y - 0.2:.3f}) rectangle ({xa + 0.05:.3f},{y + 0.2:.3f});\n"
    return s


def multimetre(x, y, affichage, calibre="Ω"):
    """Multimètre (boîtier, écran, sélecteur, bornes COM et VΩ) ; (x, y) = centre du boîtier."""
    s = f"\\filldraw[fill=yellow!55!orange!70,draw=otInk!70,line width=0.7pt,rounded corners=5pt] ({x - 0.85:.3f},{y - 1.3:.3f}) rectangle ({x + 0.85:.3f},{y + 1.3:.3f});\n"
    s += f"\\filldraw[fill=otInk!80,draw=otInk,line width=0.5pt,rounded corners=3pt] ({x - 0.7:.3f},{y - 1.15:.3f}) rectangle ({x + 0.7:.3f},{y + 0.3:.3f});\n"
    s += f"\\filldraw[fill=green!10,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.7:.3f},{y + 0.42:.3f}) rectangle ({x + 0.7:.3f},{y + 1.15:.3f});\n"
    s += f"\\node[leg,font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont] at ({x:.3f},{y + 0.785:.3f}) {{{affichage}}};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!90,line width=0.5pt] ({x:.3f},{y - 0.15:.3f}) circle (0.32);\n"
    s += f"\\draw[white,line width=1.6pt,line cap=round] ({x:.3f},{y - 0.15:.3f}) -- ({x + 0.2:.3f},{y + 0.06:.3f});\n"
    for dx, coul in ((-0.35, "black"), (0.35, "red!75!black")):
        s += f"\\filldraw[fill={coul},draw=otInk!40,line width=0.4pt] ({x + dx:.3f},{y - 0.85:.3f}) circle (0.1);\n"
    return s


# ====================================================================== cours 1 : la résistance et sa mesure
def resistance_c():
    s = composant(0.0, 0.0, "47")
    s += lab(0.0, 0.3, "résistance de $47$ Ω", "leg", "south")
    s += multimetre(3.4, 0.2, "$47{,}0$ Ω")
    s += f"\\draw[black,line width=1.1pt,rounded corners=8pt] (3.05,-0.65) -- (3.05,-1.45) -- (1.2,-1.45) -- (1.2,0.0);\n"
    s += f"\\draw[red!75!black,line width=1.1pt,rounded corners=8pt] (3.75,-0.65) -- (3.75,-1.85) -- (-1.2,-1.85) -- (-1.2,0.0);\n"
    s += pt(-1.2, 0.0, "otInk!70", 0.07) + pt(1.2, 0.0, "otInk!70", 0.07)
    s += lab(4.35, 0.92, "ohmmètre", "legN", "west")
    s += lab(4.35, -0.65, "bornes\\\\COM et VΩ", "legG", "west")
    s += dip(-0.8, 1.45, 0.8, 1.45, "R") + lab(1.0, 1.45, "symbole", "legG", "west")
    return s


FIGURES["c_resistance"] = tikz(resistance_c())


# ====================================================================== cours 2 : ajouter une résistance fait diminuer l'intensité
C_EFFET = (0.30, 0.18)


def boucle(x0, W, H, avec_R, I, aff=None, col_aff="otInk", eclat=1.0):
    s = dip(x0, 0, x0, H, "pile")
    s += dip(x0, H, x0 + W / 2, H, "A") + ecran(x0 + W / 4, H + 0.52, aff if aff else f"${fr(I, 2)}$ A", col=col_aff)
    if avec_R:
        s += dip(x0 + W / 2, H, x0 + W, H, "R") + lab(x0 + 3 * W / 4, H - 0.25, "$R$", "leg", "north")
    else:
        s += ligne((x0 + W / 2, H), (x0 + W, H))
    s += dip(x0 + W, H, x0 + W, 0, "L", eclat=eclat, cote=-1) + ligne((x0 + W, 0), (x0, 0))
    return s


def effet_c():
    I0, I1 = C_EFFET
    s = boucle(0.0, 2.6, 1.8, False, I0, eclat=1.0) + lab(1.3, -0.3, "sans résistance", "legG", "north")
    s += boucle(4.4, 2.6, 1.8, True, I1, eclat=0.45) + lab(5.7, -0.3, "avec une résistance", "legG", "north")
    return s


FIGURES["c_effet"] = tikz(effet_c())


# ====================================================================== cours 3 : le montage pour tracer la caractéristique
def montage_c():
    H, W = 2.0, 3.0
    s = dip(0, 0, 0, H, "pileV") + lab(-0.6, 1.0, "générateur\\\\réglable", "legG", "east")
    s += ligne((0, H), (0.8, H)) + dip(0.8, H, 2.2, H, "R") + ligne((2.2, H), (W, H))
    s += lab(1.5, H - 0.25, "$R$", "leg", "north")
    s += dip(W, H, W, 0, "A", cote=-1) + com(W + 0.15, 0.68, "north west") + ligne((W, 0), (0, 0))
    s += ligne((0.8, H), (0.8, H + 0.75), (1.2, H + 0.75)) + dip(1.2, H + 0.75, 1.8, H + 0.75, "V")
    s += ligne((1.8, H + 0.75), (2.2, H + 0.75), (2.2, H)) + pt(0.8, H) + pt(2.2, H) + com(1.85, H + 0.95, "south west")
    s += I_fl(W, 1.62, "b")
    return s


FIGURES["c_montage"] = tikz(montage_c())


# ====================================================================== cours 4 : la caractéristique U(I) d'une résistance de 100 Ω
R_C = 100
MESURES_C = ((0.010, 1.0), (0.020, 2.1), (0.030, 2.9), (0.040, 4.0), (0.050, 5.0))


def caract(R, imax, umax, kx, ky, ipas, upas, mesures=(), lecture=None, lecture_u=None, droite=True, ndx=2):
    s = graphe(imax, umax, kx, ky, ipas, upas, "$I$ (A)", "$U$ (V)", fx=virg(ndx), fy=lambda z: f"{z:g}")
    if droite:
        i_fin = min(imax, umax / R)
        s += f"\\draw[courbe] (0,0) -- ({i_fin * kx:.3f},{R * i_fin * ky:.3f});\n"
    for i, u in mesures:
        s += f"\\draw[otOrange!85!black,line width=0.9pt] ({i * kx - 0.07:.3f},{u * ky - 0.07:.3f}) -- ({i * kx + 0.07:.3f},{u * ky + 0.07:.3f}) ({i * kx - 0.07:.3f},{u * ky + 0.07:.3f}) -- ({i * kx + 0.07:.3f},{u * ky - 0.07:.3f});\n"
    if lecture is not None:
        i, u = lecture, R * lecture
        s += f"\\draw[rappel,dashed] ({i * kx:.3f},0) -- ({i * kx:.3f},{u * ky:.3f}) -- (0,{u * ky:.3f});\n\\fill[red!70!black] ({i * kx:.3f},{u * ky:.3f}) circle (0.055);\n"
    if lecture_u is not None:
        u, i = lecture_u, lecture_u / R
        s += f"\\draw[rappel,dashed] (0,{u * ky:.3f}) -- ({i * kx:.3f},{u * ky:.3f}) -- ({i * kx:.3f},0);\n\\fill[red!70!black] ({i * kx:.3f},{u * ky:.3f}) circle (0.055);\n"
    return s


def caract_c():
    kx, ky = 100.0, 0.55
    s = caract(R_C, 0.06, 6, kx, ky, 0.01, 1, MESURES_C, lecture=0.035)
    s += lab(0.035 * kx + 0.1, R_C * 0.035 * ky - 0.05, f"$I = 0{{,}}035$ A : $U = {fr(R_C * 0.035)}$ V", "legR", "north west")
    s += lab(0.3, 6 * ky + 0.05, "droite par l’origine : $U = R \\times I$", "legN", "south west")
    return s


FIGURES["c_caracteristique"] = tikz(caract_c())


# ====================================================================== cours 5 : l'effet Joule
FIGURES["c_joule"] = tikz(diagramme("résistance", "électrique", [("thermique", True)]),
                          "\\node[legG,anchor=north] at (3.6,-0.75) {effet Joule : un conducteur parcouru\\\\par un courant chauffe};\n")


# ====================================================================== exercice 1 : mesurer une résistance
R1_KOHM = 2.20


def ex1(cor=False):
    s = composant(0.0, 0.0, "2k2")
    s += multimetre(3.4, 0.2, f"${fr(R1_KOHM, 2)}$ kΩ")
    s += f"\\draw[black,line width=1.1pt,rounded corners=8pt] (3.05,-0.65) -- (3.05,-1.45) -- (1.2,-1.45) -- (1.2,0.0);\n"
    s += f"\\draw[red!75!black,line width=1.1pt,rounded corners=8pt] (3.75,-0.65) -- (3.75,-1.85) -- (-1.2,-1.85) -- (-1.2,0.0);\n"
    s += pt(-1.2, 0.0, "otInk!70", 0.07) + pt(1.2, 0.0, "otInk!70", 0.07)
    if cor:
        s += dip(-1.4, 1.0, 0.2, 1.0, "R") + lab(0.4, 1.0, "$R = 2\\,200$ Ω", "legV", "west")
        s += lab(4.35, 0.92, "ohmmètre", "legV", "west")
    return tikz(s)


FIGURES["en1_ohmmetre"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)


# ====================================================================== exercice 2 : trois calculs avec U = R × I
CAS2 = (("A", 100, 0.050, None), ("B", 220, None, 4.4), ("C", None, 0.030, 6.0))


def ex2(cor=False):
    s = ""
    for k, (nom, R, I, U) in enumerate(CAS2):
        x = 3.0 * k
        s += dip(x - 0.9, 0, x + 0.9, 0, "R") + lab(x, 0.45, f"cas {nom}", "legN", "south")
        Rv, Iv, Uv = R if R else U / I, I if I else U / R, U if U else R * I
        lignes = []
        for sym, val, connu, unite, nd in (("R", Rv, R is not None, "Ω", 0), ("I", Iv, I is not None, "A", 3), ("U", Uv, U is not None, "V", 1)):
            if connu:
                lignes.append(f"${sym} = {fr(val, nd) if nd else f'{val:g}'}$ {unite}")
            elif cor:
                lignes.append(f"\\textcolor{{otGreenDark}}{{${sym} = {fr(val, nd) if nd else f'{val:g}'}$ {unite}}}")
            else:
                lignes.append(f"${sym} = $ ?")
        s += lab(x, -0.3, "\\\\".join(lignes), "leg", "north")
    return tikz(s)


FIGURES["en2_calculs"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : ajouter une résistance
I3 = (0.25, 0.16)


def ex3(cor=False):
    s = boucle(0.0, 2.6, 1.8, False, I3[0], eclat=1.0) + lab(1.3, -0.3, "circuit 1", "legG", "north")
    s += boucle(4.4, 2.6, 1.8, True, I3[1], aff=None if cor else "?", col_aff="otGreenDark" if cor else "otInk", eclat=0.45 if cor else 0.0)
    s += lab(5.7, -0.3, "circuit 2", "legG", "north")
    return tikz(s)


FIGURES["en3_ajout"] = ex3()
FIGURES["ex3_cor"] = ex3(cor=True)


# ====================================================================== exercice 4 : tracer une caractéristique (R = 220 Ω)
R4 = 220
MESURES4 = ((0.009, 2.0), (0.018, 4.1), (0.027, 5.9), (0.037, 8.1), (0.045, 10.0))


def ex4(cor=False):
    kx, ky = 120.0, 0.3
    s = caract(R4, 0.05, 11, kx, ky, 0.01, 2, MESURES4, lecture=0.030 if cor else None, droite=cor)
    if cor:
        s += lab(0.030 * kx + 0.1, R4 * 0.030 * ky - 0.05, f"$U = {fr(R4 * 0.030)}$ V", "legR", "north west")
        s += lab(0.3, 11 * ky + 0.05, f"droite par l’origine : $R = {R4}$ Ω", "legV", "south west")
    return tikz(s)


FIGURES["en4_mesures"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : protéger une DEL
U5_G, U5_D, I5_MAX = 9.0, 2.0, 0.020
R5_CHOIX = (100, 330, 470)


def ex5(cor=False):
    W, H = 3.2, 2.0
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 1.0, f"${fr(U5_G)}$ V", "legB", "east")
    s += dip(0, H, W, H, "R") + lab(1.6, H - 0.25, "$R$", "leg", "north")
    s += dip(W, H, W, 0, "A", cote=-1) + ligne((W, 0), (2.2, 0))
    s += dip(2.2, 0, 1.0, 0, "DEL", cote=-1) + ligne((1.0, 0), (0, 0)) + lab(1.6, 0.6, "DEL", "legG", "south")
    s += lab(1.6, -0.3, f"$U_{{DEL}} = {fr(U5_D)}$ V", "legB", "north")
    if cor:
        R = 470
        s += lab(1.6, H + 0.3, f"$U_R = {fr(U5_G - U5_D)}$ V ; $R = {R}$ Ω", "legV", "south")
        s += lab(W + 0.45, 1.0, f"${fr((U5_G - U5_D) / R * 1000, 1)}$ mA", "legV", "west")
    else:
        s += lab(1.6, H + 0.3, "$R = $ ?", "legB", "south")
    return tikz(s)


FIGURES["en5_del"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


# ====================================================================== exercice 6 : la caractéristique d'une résistance de 47 Ω
R6 = 47


def ex6(cor=False):
    kx, ky = 25.0, 0.3
    s = caract(R6, 0.25, 12, kx, ky, 0.05, 2, lecture=0.19 if cor else None, lecture_u=4.7 if cor else None)
    if cor:
        s += lab(0.19 * kx + 0.1, R6 * 0.19 * ky - 0.05, f"$U \\approx {fr(R6 * 0.19)}$ V", "legR", "north west")
        s += lab(0.10 * kx + 0.1, 4.7 * ky - 0.05, "$I = 0{,}10$ A", "legR", "north west")
    s += lab(0.3, 12 * ky + 0.05, f"résistance de ${R6}$ Ω", "legN", "south west")
    return tikz(s)


FIGURES["en6_caract47"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


# ====================================================================== exercice 7 : le variateur de lumière d'un jouet
U7 = 6.0
MESURES7 = ((0, 0.30), (10, 0.22), (20, 0.17), (40, 0.11))


def ex7_circuit():
    W, H = 3.0, 1.8
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 0.9, f"${fr(U7)}$ V", "legB", "east")
    s += dip(0, H, 1.5, H, "A") + dip(1.5, H, W, H, "Rv") + lab(2.25, H + 0.45, "résistance\\\\variable", "legG", "south")
    s += dip(W, H, W, 0, "L", eclat=0.7, cote=-1) + ligne((W, 0), (0, 0)) + lab(W - 0.45, 0.9, "$L$", "leg", "east")
    return s


def ex7_graphe():
    kx, ky = 0.12, 12.0
    s = graphe(45, 0.35, kx, ky, 10, 0.05, "$R$ (Ω)", "$I$ (A)", fy=virg(2))
    pts = [(r * kx, i * ky) for r, i in MESURES7]
    s += "\\draw[courbe] plot[smooth] coordinates {" + " ".join(f"({a:.3f},{b:.3f})" for a, b in pts) + "};\n"
    for a, b in pts:
        s += f"\\fill[otOrange!85!black] ({a:.3f},{b:.3f}) circle (0.06);\n"
    return s


FIGURES["en7_variateur"] = tikz(ex7_circuit())
FIGURES["ex7_cor"] = tikz(ex7_graphe(), "\\node[legV,anchor=south west] at (1.4,3.2) {plus $R$ est grande,\\\\plus $I$ est petite};\n")


# ====================================================================== exercice 8 : le câble trop long de la pompe
U8, I8, R8_FIL, R8_GROS = 12.0, 4.0, 0.4, 0.1        # V, A, Ω par fil (aller ou retour)


def ex8(cor=False):
    W, H = 5.0, 1.8
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 0.9, "batterie\\\\$12$ V", "leg", "east")
    s += dip(0, H, W, H, "R", col="otOrange!85!black") + dip(W, 0, 0, 0, "R", col="otOrange!85!black")
    s += dip(W, H, W, 0, "M", cote=-1) + lab(W + 0.45, 0.9, "pompe", "legG", "west")
    s += lab(2.5, H + 0.3, "fil aller : $0{,}4$ Ω", "legO", "south") + lab(2.5, -0.3, "fil retour : $0{,}4$ Ω", "legO", "north")
    s += I_fl(0.8, H, "d", "$4{,}0$ A", "south")
    if cor:
        s += lab(2.5, H - 0.3, f"${fr(R8_FIL * I8)}$ V", "legV", "north") + lab(2.5, 0.3, f"${fr(R8_FIL * I8)}$ V", "legV", "south")
        s += lab(W - 0.45, 0.9, f"${fr(U8 - 2 * R8_FIL * I8)}$ V", "legV", "east")
    return tikz(s)


FIGURES["en8_cable"] = ex8()
FIGURES["ex8_cor"] = ex8(cor=True)


# ====================================================================== exercice 9 : la thermistance de la couveuse
R25, B9 = 10.0, 3950.0


def ctn(theta):
    return R25 * math.exp(B9 * (1 / (theta + 273.15) - 1 / 298.15))


def ex9(cor=False):
    kx, ky = 0.13, 0.3
    s = graphe(45, 14, kx, ky, 5, 2, "$\\theta$ (°C)", "$R$ (kΩ)")
    pts = [(t / 2, ctn(t / 2)) for t in range(36, 91)]
    s += "\\draw[courbe] " + " -- ".join(f"({t * kx:.3f},{r * ky:.3f})" for t, r in pts) + ";\n"
    if cor:
        for t in (37, 40):
            r = ctn(t)
            s += f"\\draw[rappel,dashed] ({t * kx:.3f},0) -- ({t * kx:.3f},{r * ky:.3f}) -- (0,{r * ky:.3f});\n\\fill[red!70!black] ({t * kx:.3f},{r * ky:.3f}) circle (0.055);\n"
        s += lab(3.0, -0.75, f"$37$ °C : $R = {fr(ctn(37))}$ kΩ ; $R = {fr(ctn(40))}$ kΩ : $40$ °C", "legR", "north")
    s += lab(6.2, 4.4, "thermistance\\\\de la couveuse", "legN", "north east")
    return tikz(s)


FIGURES["en9_thermistance"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : la lunette arrière dégivrante
U10, R10, N10 = 12.0, 1.2, 8


def lunette(cor=False):
    s = "\\filldraw[fill=cyan!8,draw=otInk!70,line width=0.9pt,rounded corners=6pt] (0,0) -- (5.0,0) -- (4.5,2.0) -- (0.5,2.0) -- cycle;\n"
    s += "\\fill[otInk!45] (0.25,0.25) rectangle (0.45,1.75);\n\\fill[otInk!45] (4.55,0.25) rectangle (4.75,1.75);\n"
    for k in range(N10):
        y = 0.35 + 0.185 * k
        s += f"\\draw[{'red!70!orange' if cor else 'brown!70!black'},line width={1.0 if cor else 0.7}pt] (0.45,{y:.3f}) -- (4.55,{y:.3f});\n"
    s += "\\draw[fil] (0.35,0.25) -- (0.35,-0.5) -- (-0.6,-0.5);\n\\draw[fil] (4.65,0.25) -- (4.65,-0.8) -- (-0.6,-0.8);\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (-1.7,-1.05) rectangle (-0.6,-0.25);\n"
    s += lab(-1.15, -0.65, "$12$ V", "leg", "center")
    s += lab(2.5, -0.95, "lunette arrière : $8$ fils chauffants", "legG", "north")
    if cor:
        s += lab(2.5, 2.1, "les fils chauffent : le givre fond", "legV", "south")
    return s


FIGURES["en10_lunette"] = tikz(lunette())
FIGURES["ex10_cor"] = tikz(lunette(cor=True), "\\begin{scope}[yshift=-2.6cm,xshift=-0.6cm]\n",
                           diagramme("fils", "électrique", [("thermique", True)]), "\\end{scope}\n")


# ====================================================================== exercice 11 : la connexion oxydée
U11, I11_0, I11, U11_C = 12.0, 1.75, 1.5, 3.0


def cosse(cor=False):
    W, H = 4.2, 2.0
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 1.0, "batterie\\\\$12$ V", "leg", "east")
    s += dip(0, H, 1.6, H, "A") + ecran(0.8, H + 0.52, f"${fr(I11, 2)}$ A")
    s += dip(1.6, H, W, H, "R", col="brown!70!black") + lab(2.9, H + 0.3, "connexion oxydée", "legO", "south")
    s += lab(2.9, H - 0.3, f"${fr(U11_C)}$ V", "legB", "north")
    s += dip(W, H, W, 0, "L", eclat=0.45, cote=-1) + ligne((W, 0), (0, 0)) + lab(W - 0.45, 1.0, "feu", "leg", "east")
    s += lab(W + 0.45, 1.0, f"$U_L = {fr(U11 - U11_C)}$ V" if cor else "$U_L = $ ?", "legV" if cor else "legB", "west")
    if cor:
        s += lab(2.1, -0.3, f"$R = {fr(U11_C)} \\div {fr(I11)} = {fr(U11_C / I11)}$ Ω", "legV", "north")
    return tikz(s)


FIGURES["en11_cosse"] = cosse()
FIGURES["ex11_cor"] = cosse(cor=True)


# ====================================================================== exercice 12 : l'éclairage automatique (photorésistance)
U12 = 5.0
LDR12 = (("nuit", 100.0), ("pénombre", 10.0), ("plein jour", 1.0))      # kΩ
SEUIL12 = 0.10                                                         # mA


def lampadaire(cor=False):
    W, H = 3.0, 2.0
    s = dip(0, 0, 0, H, "pile") + lab(-0.55, 1.0, f"${fr(U12)}$ V", "legB", "east")
    s += dip(0, H, W, H, "LDR") + lab(1.5, H - 0.3, "photorésistance", "legG", "north")
    s += dip(W, H, W, 0, "A", cote=-1) + com(W + 0.15, 0.68, "north west") + ligne((W, 0), (0, 0))
    if cor:
        y = -0.35
        for nom, R in LDR12:
            I = U12 / R
            s += lab(1.5, y, f"{nom} : $R = {R:g}$ kΩ, $I = {fr(I, 1 if I >= 1 else 2)}$ mA", "legV", "north")
            y -= 0.45
    return tikz(s)


FIGURES["en12_ldr"] = lampadaire()
FIGURES["ex12_cor"] = lampadaire(cor=True)
