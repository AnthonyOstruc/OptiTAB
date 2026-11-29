# -*- coding: utf-8 -*-
"""Figures de la notion « Les formes et les conversions d'énergie » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : dans chaque diagramme de conversion, l'énergie reçue est égale à la somme des énergies cédées
(valeurs dans les constantes *_J), la sortie thermique « perdue » figure toujours ; les barres d'énergie sont
à l'échelle ; Epp = m g h et Ec = ½ m v² sont recalculées par verif_526.py.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.85cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  reserv/.style={draw=otOrange!80!black,line width=0.9pt,fill=otOrange!8,rounded corners=8pt,minimum height=0.85cm,minimum width=1.4cm,leg},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}
G = 9.8
COUL_E = {"électrique": "blue!65!black", "lumineuse": "yellow!70!orange", "thermique": "red!70!black",
          "cinétique": "green!50!black", "chimique": "violet!70!black", "de position": "brown!70!black",
          "nucléaire": "otInk!80", "musculaire": "violet!70!black"}
COUL_T = dict(COUL_E, lumineuse="orange!85!black")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== diagramme de conversion générique
def diagramme(conv, entree, sorties, x0=0.0, y0=0.0, numeros=None, valeurs=None, reservoir=None, nom="C"):
    """Diagramme de conversion : [réservoir] → énergie reçue → (convertisseur) → énergies cédées.
    Les flèches s'accrochent aux bords du convertisseur ; étiquettes au-dessus des flèches ou au bout.
    numeros : énoncé à compléter (numéros à la place des noms) ; valeurs : textes chiffrés (J, %)."""
    s = ""
    xc = x0 + (4.7 if reservoir else 2.9)
    s += f"\\node[conv] ({nom}) at ({xc:.2f},{y0:.2f}) {{{conv}}};\n"
    if reservoir:
        s += f"\\node[reserv] ({nom}R) at ({x0 + 0.7:.2f},{y0:.2f}) {{{reservoir}}};\n"
        depart = f"({nom}R.east)"
    else:
        depart = f"($({nom}.west)+(-2.0,0)$)"
    col = COUL_E.get(entree, "otInk")
    s += f"\\draw[flE,{col}] {depart} -- ({nom}.west);\n"
    milieu = f"({nom}.west)+(-1.0,0)" if not reservoir else f"({nom}R.east)!0.5!({nom}.west)"
    if numeros:
        s += f"\\node[legN,num,anchor=south] at ($ {milieu}+(0,0.14) $) {{{numeros[0]}}};\n"
    else:
        s += f"\\node[leg,anchor=south,text={COUL_T.get(entree, 'otInk')}] at ($ {milieu}+(0,0.12) $) {{énergie\\\\{entree}}};\n"
    if valeurs:
        s += f"\\node[leg,anchor=north] at ($ {milieu}+(0,-0.14) $) {{{valeurs[0]}}};\n"
    n = len(sorties)
    for i, (forme, utile) in enumerate(sorties):
        dy = (0.8 - 1.6 * i if valeurs else 0.65 - 1.3 * i) if n == 2 else 0.0
        col = COUL_E.get(forme, "otInk")
        s += f"\\draw[flE,{col}] ($({nom}.east)+(0,{dy * 0.35:.3f})$) -- ($({nom}.east)+(0.55,{dy:.3f})$) -- ($({nom}.east)+(1.45,{dy:.3f})$);\n"
        bout = f"($({nom}.east)+(1.5,{dy:.3f})$)"
        if numeros:
            s += f"\\node[legN,num,anchor=west] at {bout} {{{numeros[i + 1]}}};\n"
        else:
            suffixe = ("\\\\(utile)" if utile else "\\\\(perdue)") if n > 1 else ""
            val = f"\\\\{valeurs[i + 1]}" if valeurs else ""
            s += f"\\node[leg,anchor=west,text={COUL_T.get(forme, 'otInk')}] at {bout} {{énergie\\\\{forme}{suffixe}{val}}};\n"
    return s


# ====================================================================== cours 1 : les formes d'énergie (pictogrammes)
def icone(nom, x, y):
    if nom == "cinétique":
        s = f"\\filldraw[fill=red!55,draw=red!60!black,rounded corners=3pt] ({x - 0.45:.2f},{y - 0.1:.2f}) rectangle ({x + 0.35:.2f},{y + 0.12:.2f});\n"
        s += f"\\filldraw[fill=red!55,draw=red!60!black,rounded corners=2pt] ({x - 0.25:.2f},{y + 0.12:.2f}) rectangle ({x + 0.12:.2f},{y + 0.3:.2f});\n"
        s += f"\\fill[otInk!80] ({x - 0.25:.2f},{y - 0.12:.2f}) circle (0.09);\n\\fill[otInk!80] ({x + 0.18:.2f},{y - 0.12:.2f}) circle (0.09);\n"
        for k in range(3):
            s += f"\\draw[otInk!50,line width=0.8pt] ({x - 0.95:.2f},{y + 0.17 - 0.12 * k:.2f}) -- ({x - 0.55:.2f},{y + 0.17 - 0.12 * k:.2f});\n"
        return s
    if nom == "de position":
        s = f"\\fill[otInk!30] ({x - 0.6:.2f},{y - 0.3:.2f}) rectangle ({x + 0.6:.2f},{y - 0.25:.2f});\n"
        s += f"\\fill[brown!50] ({x - 0.05:.2f},{y - 0.25:.2f}) rectangle ({x + 0.55:.2f},{y + 0.12:.2f});\n"
        s += f"\\shade[ball color=red!70] ({x + 0.25:.2f},{y + 0.27:.2f}) circle (0.14);\n"
        s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({x - 0.35:.2f},{y - 0.25:.2f}) -- ({x - 0.35:.2f},{y + 0.12:.2f});\n\\node[leg,anchor=east] at ({x - 0.38:.2f},{y - 0.07:.2f}) {{$h$}};\n"
        return s
    if nom == "chimique":
        s = f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.45:.2f},{y - 0.22:.2f}) rectangle ({x + 0.35:.2f},{y + 0.22:.2f});\n"
        s += f"\\fill[otInk!60] ({x + 0.35:.2f},{y - 0.08:.2f}) rectangle ({x + 0.44:.2f},{y + 0.08:.2f});\n\\fill[green!50!black!60] ({x - 0.43:.2f},{y - 0.2:.2f}) rectangle ({x + 0.05:.2f},{y + 0.2:.2f});\n"
        s += f"\\node[font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont] at ({x - 0.19:.2f},{y:.2f}) {{$+$}};\n"
        return s
    if nom == "électrique":
        return (f"\\fill[yellow!80!orange] ({x + 0.1:.2f},{y + 0.38:.2f}) -- ({x - 0.22:.2f},{y - 0.02:.2f}) -- ({x - 0.02:.2f},{y - 0.02:.2f}) -- "
                f"({x - 0.12:.2f},{y - 0.38:.2f}) -- ({x + 0.22:.2f},{y + 0.06:.2f}) -- ({x + 0.02:.2f},{y + 0.06:.2f}) -- cycle;\n"
                f"\\draw[otInk!70,line width=0.5pt] ({x + 0.1:.2f},{y + 0.38:.2f}) -- ({x - 0.22:.2f},{y - 0.02:.2f}) -- ({x - 0.02:.2f},{y - 0.02:.2f}) -- "
                f"({x - 0.12:.2f},{y - 0.38:.2f}) -- ({x + 0.22:.2f},{y + 0.06:.2f}) -- ({x + 0.02:.2f},{y + 0.06:.2f}) -- cycle;\n")
    if nom == "thermique":
        s = f"\\fill[otOrange!80] ({x:.2f},{y - 0.32:.2f}) .. controls ({x - 0.3:.2f},{y - 0.2:.2f}) and ({x - 0.2:.2f},{y + 0.1:.2f}) .. ({x:.2f},{y + 0.38:.2f}) .. controls ({x + 0.08:.2f},{y + 0.12:.2f}) and ({x + 0.3:.2f},{y + 0.05:.2f}) .. ({x + 0.22:.2f},{y - 0.18:.2f}) .. controls ({x + 0.15:.2f},{y - 0.3:.2f}) .. ({x:.2f},{y - 0.32:.2f});\n"
        s += f"\\fill[yellow!80] ({x + 0.02:.2f},{y - 0.28:.2f}) .. controls ({x - 0.12:.2f},{y - 0.15:.2f}) and ({x - 0.05:.2f},{y:.2f}) .. ({x + 0.03:.2f},{y + 0.08:.2f}) .. controls ({x + 0.12:.2f},{y - 0.05:.2f}) and ({x + 0.14:.2f},{y - 0.18:.2f}) .. ({x + 0.02:.2f},{y - 0.28:.2f});\n"
        return s
    if nom == "lumineuse":
        s = f"\\fill[yellow!75!orange] ({x:.2f},{y:.2f}) circle (0.17);\n"
        for a in range(0, 360, 45):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            s += f"\\draw[yellow!65!orange,line width=1.0pt] ({x + 0.23 * ca:.3f},{y + 0.23 * sa:.3f}) -- ({x + 0.36 * ca:.3f},{y + 0.36 * sa:.3f});\n"
        return s
    # nucléaire : noyau
    s = ""
    for dx, dy, c in ((-0.07, 0.05, "red!70!black"), (0.07, 0.06, "otInk!45"), (0.0, -0.06, "red!70!black"), (0.1, -0.06, "otInk!45"), (-0.1, -0.05, "otInk!45"), (0.02, 0.12, "red!70!black")):
        s += f"\\shade[ball color={c}] ({x + dx:.2f},{y + dy:.2f}) circle (0.08);\n"
    return s


FORMES_C = [("cinétique", "objet en\\\\mouvement"), ("de position", "objet en\\\\hauteur"), ("chimique", "pile, carburant,\\\\aliments"),
            ("électrique", "courant\\\\électrique"), ("thermique", "corps chaud"), ("lumineuse", "lumière"),
            ("nucléaire", "noyaux\\\\d’atomes")]


def formes():
    s = ""
    for i, (nom, ex) in enumerate(FORMES_C):
        col, lig = i % 4, i // 4
        x, y = 2.45 * col, -2.6 * lig
        s += icone(nom, x, y)
        s += f"\\node[leg,anchor=north,text={COUL_T[nom]}] at ({x:.2f},{y - 0.45:.2f}) {{énergie\\\\{nom}}};\n"
        s += f"\\node[legG,anchor=north] at ({x:.2f},{y - 1.3:.2f}) {{{ex}}};\n"
    return tikz(s)


FIGURES["c_formes"] = formes()


# ====================================================================== cours 2 : diagramme de la lampe ; exercice 2
LAMPE_J = (100, 30, 70)      # J reçus, utile, perdu (lampe LED)
FIGURES["c_diagramme"] = tikz(diagramme("lampe", "électrique", [("lumineuse", True), ("thermique", False)]))
FIGURES["en2_lampe"] = tikz(diagramme("lampe à LED", "électrique", [("lumineuse", True), ("thermique", False)], numeros=("1", "2", "3")))
FIGURES["ex2_cor"] = tikz(diagramme("lampe à LED", "électrique", [("lumineuse", True), ("thermique", False)],
                                    valeurs=(f"${LAMPE_J[0]}$ J", f"${LAMPE_J[1]}$ J", f"${LAMPE_J[2]}$ J")))


# ====================================================================== cours 3 : la centrale hydraulique (chaîne) ; exercice 8
def barrage(cor=False, chaine=False):
    s = "\\fill[green!35!brown!30] (-0.3,-0.2) -- (1.9,2.9) -- (1.9,-0.2) -- cycle;\n"
    s += "\\fill[blue!25] (0.35,2.3) -- (1.85,2.3) -- (1.85,1.2) -- (1.15,1.2) -- cycle;\n"
    s += "\\fill[otInk!35] (1.85,0.0) -- (1.85,2.9) -- (2.2,2.9) -- (2.55,0.0) -- cycle;\n"
    s += "\\draw[blue!55!black,line width=2.4pt] (1.8,1.3) -- (2.45,1.3) -- (3.55,0.3) -- (3.9,0.3);\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt] (3.9,-0.1) rectangle (4.9,0.7);\n\\fill[otInk!55] (4.0,0.7) -- (4.4,1.0) -- (4.8,0.7) -- cycle;\n"
    s += "\\fill[blue!25] (4.9,-0.2) rectangle (5.9,0.0);\n\\fill[green!35!brown!30] (-0.3,-0.35) rectangle (5.9,-0.2);\n"
    s += "\\draw[rappel] (0.7,2.15) -- (0.1,2.75);\n\\node[legB,anchor=south] at (0.1,2.77) {lac de retenue};\n"
    s += "\\node[leg,anchor=north] at (4.4,-0.4) {centrale};\n"
    s += "\\draw[rappel] (3.0,0.82) -- (3.32,1.12);\n\\node[leg,anchor=south west,align=left] at (3.3,1.05) {conduite\\\\forcée};\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (5.5,0.3) -- (5.5,2.3);\n\\draw[rappel,dashed] (1.85,2.3) -- (5.62,2.3);\n\\draw[rappel,dashed] (4.9,0.3) -- (5.62,0.3);\n"
    s += f"\\node[leg,anchor=west] at (5.72,1.3) {{chute :\\\\${H8}$ m}};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.3,-0.85) {énergie de position (lac) $\\to$ cinétique (eau, turbine)\\\\$\\to$ électrique (alternateur),\\\\avec des pertes thermiques};\n"
    return tikz(s)


H8, V8, RHO8, REND8 = 400, 1.0, 1000, 0.90          # m, m³, kg/m³, rendement de la centrale
FIGURES["c_barrage"] = barrage(cor=True)
FIGURES["en8_barrage"] = barrage()
FIGURES["ex8_cor"] = tikz(diagramme("turbine et\\\\alternateur", "de position", [("électrique", True), ("thermique", False)], reservoir="lac",
                                    valeurs=(f"$3{{,}}92 \\times 10^{{6}}$ J", f"$3{{,}}53 \\times 10^{{6}}$ J", f"$0{{,}}39 \\times 10^{{6}}$ J")))


# ====================================================================== cours 4 : rendement (barres à l'échelle) ; exercice 6 (deux lampes)
def barres_rendement(lignes, ech=0.06, titre=None):
    """lignes = [(nom, reçue, utile, forme utile)] : barre reçue au-dessus, barre utile + perdue en dessous."""
    s = ""
    for i, (nom, recu, utile, f_utile) in enumerate(lignes):
        y = -1.5 * i
        s += f"\\node[leg,anchor=east] at (-0.15,{y:.2f}) {{{nom}}};\n"
        s += f"\\fill[blue!45] (0,{y + 0.05:.2f}) rectangle ({recu * ech:.3f},{y + 0.35:.2f});\n"
        s += f"\\node[leg,anchor=west] at ({recu * ech + 0.1:.3f},{y + 0.2:.2f}) {{reçue : ${recu}$ J}};\n"
        s += f"\\fill[{COUL_E[f_utile]}] (0,{y - 0.35:.2f}) rectangle ({utile * ech:.3f},{y - 0.05:.2f});\n"
        s += f"\\fill[red!70!black!45] ({utile * ech:.3f},{y - 0.35:.2f}) rectangle ({recu * ech:.3f},{y - 0.05:.2f});\n"
        s += f"\\node[leg,anchor=west] at ({recu * ech + 0.1:.3f},{y - 0.2:.2f}) {{utile : ${utile}$ J ; perdue : ${recu - utile}$ J}};\n"
    return tikz(s)


MOTEUR_C = (1000, 800)
FIGURES["c_rendement"] = barres_rendement([("moteur", MOTEUR_C[0], MOTEUR_C[1], "cinétique")], ech=0.0042)
LAMPES6 = [("lampe A", 100, 5), ("lampe B", 100, 40)]
FIGURES["en6_lampes"] = tikz("".join(
    f"\\node[conv] at (0,{-1.4 * i:.2f}) {{{n}}};\n\\draw[flE,blue!65!black] (-2.6,{-1.4 * i:.2f}) -- (-1.0,{-1.4 * i:.2f});\n"
    f"\\node[leg,anchor=south,text=blue!65!black] at (-1.8,{-1.4 * i + 0.12:.2f}) {{${r}$ J}};\n"
    f"\\draw[flE,yellow!70!orange] (1.0,{-1.4 * i + 0.15:.2f}) -- (2.6,{-1.4 * i + 0.15:.2f});\n\\node[leg,anchor=west] at (2.7,{-1.4 * i + 0.15:.2f}) {{lumière : ${u}$ J}};\n"
    f"\\draw[flE,red!70!black] (1.0,{-1.4 * i - 0.2:.2f}) -- (2.6,{-1.4 * i - 0.2:.2f});\n\\node[leg,anchor=west] at (2.7,{-1.4 * i - 0.2:.2f}) {{chaleur : ?}};\n"
    for i, (n, r, u) in enumerate(LAMPES6)))
FIGURES["ex6_cor"] = barres_rendement([(n, r, u, "lumineuse") for n, r, u in LAMPES6], ech=0.045)


# ====================================================================== cours 5 et exercice 7 : la chute d'une balle (de position → cinétique)
M7, H7 = 0.057, 2.0       # kg, m (balle de tennis lâchée de 2,0 m)


def chute(cor=False, cours=False):
    E = M7 * G * H7
    s = "\\fill[otInk!20] (-0.6,-0.15) rectangle (5.6,0);\n\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (-0.35,0) -- (-0.35,3.0);\n"
    s += "\\node[leg,anchor=east] at (-0.4,1.5) {$2{,}0$ m};\n"
    hs = (2.0, 1.0, 0.0)
    for k, h in enumerate(hs):
        y = h * 1.5 + 0.12
        s += f"\\shade[ball color=yellow!70!green] (0.4,{y:.2f}) circle (0.12);\n"
        if cours or cor:
            ep, ec = M7 * G * h, E - M7 * G * h
            xb = 1.6 + 1.75 * k
            kk = 1.1 / E
            s += f"\\fill[brown!60] ({xb:.2f},0.6) rectangle ({xb + 0.35:.2f},{0.6 + ep * kk:.3f});\n\\fill[green!50!black!70] ({xb + 0.4:.2f},0.6) rectangle ({xb + 0.75:.2f},{0.6 + ec * kk:.3f});\n"
            s += f"\\draw[otInk!60,line width=0.5pt] ({xb - 0.05:.2f},0.6) -- ({xb + 0.8:.2f},0.6);\n"
            s += f"\\node[leg,anchor=north] at ({xb + 0.37:.2f},0.55) {{$h = {fr(h)}$ m}};\n"
            s += f"\\draw[rappel,dashed] (0.55,{y:.2f}) -- ({xb - 0.1:.2f},{y:.2f});\n" if k == 0 else ""
    if cours or cor:
        s += "\\fill[brown!60] (1.6,2.55) rectangle (1.85,2.75);\n\\node[leg,anchor=west] at (1.9,2.65) {énergie de position};\n"
        s += "\\fill[green!50!black!70] (1.6,2.15) rectangle (1.85,2.35);\n\\node[leg,anchor=west] at (1.9,2.25) {énergie cinétique};\n"
    if cor:
        s += f"\\node[legV,anchor=north west,align=left] at (-0.6,-0.6) {{$E_{{pp}} = 0{{,}}057 \\times 9{{,}}8 \\times 2{{,}}0 \\approx {fr(E, 2)}$ J,\\\\entièrement convertie en énergie cinétique au sol}};\n"
    return tikz(s)


FIGURES["c_chute"] = chute(cours=True)
FIGURES["en7_balle"] = chute()
FIGURES["ex7_cor"] = chute(cor=True)


# ====================================================================== exercice 1 : reconnaître des formes d'énergie
SITU1 = ["cinétique", "de position", "chimique", "lumineuse", "thermique", "électrique"]


def situations1(cor=False):
    s = ""
    for i, f in enumerate(SITU1):
        col, lig = i % 3, i // 3
        x, y = 2.6 * col, -1.8 * lig
        s += icone(f, x, y) + f"\\node[legN,num] at ({x - 0.8:.2f},{y + 0.45:.2f}) {{{'ABCDEF'[i]}}};\n"
        if cor:
            s += f"\\node[leg,anchor=north,text={COUL_T[f]}] at ({x:.2f},{y - 0.45:.2f}) {{énergie {f}}};\n"
    return tikz(s)


FIGURES["en1_formes"] = situations1()
FIGURES["ex1_cor"] = situations1(cor=True)


# ====================================================================== exercice 3 : renouvelable ou non
SOURCES3 = [("Soleil", True), ("vent", True), ("pétrole", False), ("uranium", False), ("charbon", False), ("eau des barrages", True), ("bois", True)]


def sources3(cor=False):
    s = ""
    for i, (n, ren) in enumerate(SOURCES3):
        y = -0.5 * i
        s += f"\\node[legN,num] at (0,{y:.2f}) {{{i + 1}}};\n\\node[leg,anchor=west] at (0.3,{y:.2f}) {{{n}}};\n"
        if cor:
            s += f"\\node[{'legV' if ren else 'legR'},anchor=west] at (3.0,{y:.2f}) {{{'renouvelable' if ren else 'non renouvelable'}}};\n"
    return tikz(s)


FIGURES["en3_sources"] = sources3()
FIGURES["ex3_cor"] = sources3(cor=True)


# ====================================================================== exercice 4 : la trottinette électrique
REND4, E4 = 0.90, 500       # rendement du moteur, J reçus
FIGURES["en4_trottinette"] = tikz(diagramme("moteur", "électrique", [("cinétique", True), ("thermique", False)], numeros=("1", "2", "3"),
                                            reservoir="batterie"))
FIGURES["ex4_cor"] = tikz(diagramme("moteur", "électrique", [("cinétique", True), ("thermique", False)], reservoir="batterie",
                                    valeurs=(f"${E4}$ J", f"${round(E4 * REND4)}$ J", f"${round(E4 * (1 - REND4))}$ J")))


# ====================================================================== exercice 5 : la lampe torche à dynamo (chaîne à deux convertisseurs)
def chaine5(cor=False):
    s = "\\node[conv] (D) at (2.9,0) {dynamo};\n\\node[conv] (L) at (6.5,0) {lampe};\n"
    cols = {"1": "green!50!black", "2": "blue!65!black", "3": "yellow!70!orange", "4": "red!70!black"}
    noms = {"1": "énergie\\\\cinétique", "2": "énergie\\\\électrique", "3": "énergie\\\\lumineuse\\\\(utile)", "4": "énergie\\\\thermique\\\\(perdue)"}
    s += f"\\draw[flE,{cols['1']}] ($(D.west)+(-2.2,0)$) -- (D.west);\n\\draw[flE,{cols['2']}] (D.east) -- (L.west);\n"
    s += f"\\draw[flE,{cols['3']}] ($(L.east)+(0,0.22)$) -- ($(L.east)+(0.5,0.65)$) -- ($(L.east)+(1.3,0.65)$);\n"
    s += f"\\draw[flE,{cols['4']}] ($(L.east)+(0,-0.22)$) -- ($(L.east)+(0.5,-0.65)$) -- ($(L.east)+(1.3,-0.65)$);\n"
    pos = {"1": ("($(D.west)+(-1.1,0.14)$)", "south"), "2": ("($(D.east)!0.5!(L.west)+(0,0.14)$)", "south"),
           "3": ("($(L.east)+(1.35,0.65)$)", "west"), "4": ("($(L.east)+(1.35,-0.65)$)", "west")}
    for n, (pt, anc) in pos.items():
        if cor:
            s += f"\\node[leg,anchor={anc},text={cols[n] if n != '3' else 'orange!85!black'}] at {pt} {{{noms[n]}}};\n"
        else:
            s += f"\\node[legN,num,anchor={anc}] at {pt} {{{n}}};\n"
    s += "\\node[legG,anchor=north] at ($(D.west)+(-1.1,-0.5)$) {la main tourne\\\\la manivelle};\n"
    return tikz(s)


FIGURES["en5_dynamo"] = chaine5()
FIGURES["ex5_cor"] = chaine5(cor=True)


# ====================================================================== exercice 9 : le panneau solaire et la batterie
REND9, E9 = 0.20, 1000
FIGURES["en9_panneau"] = tikz(diagramme("panneau\\\\solaire", "lumineuse", [("électrique", True), ("thermique", False)], numeros=("1", "2", "3")))
FIGURES["ex9_cor"] = tikz(diagramme("panneau\\\\solaire", "lumineuse", [("électrique", True), ("thermique", False)],
                                    valeurs=(f"$1\\,000$ J", f"${round(E9 * REND9)}$ J", f"${round(E9 * (1 - REND9))}$ J")))


# ====================================================================== exercice 10 : le saut à la perche
M10, V10, H10_0, H10_1 = 70, 9.5, 1.0, 5.5     # kg, m/s, hauteur du centre de gravité au départ et au sommet (m)


def perche(cor=False):
    s = "\\fill[otOrange!30] (-0.4,-0.15) rectangle (6.6,0);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (5.2,0) -- (5.2,3.2);\n\\draw[otInk!70,line width=1.0pt] (6.2,0) -- (6.2,3.2);\n\\draw[otInk!80,line width=1.5pt] (5.2,3.05) -- (6.2,3.05);\n"
    s += "\\fill[otNavy!25] (5.0,0) rectangle (6.5,0.4);\n"
    for k, (x, y) in enumerate(((0.6, 0.62), (3.4, 1.6), (5.7, 3.4))):
        s += f"\\fill[otNavy!70] ({x:.2f},{y:.2f}) circle (0.12);\n\\node[legN,num] at ({x:.2f},{y + 0.42:.2f}) {{{k + 1}}};\n"
    s += "\\draw[brown!60!black,line width=1.2pt] (0.75,0.95) -- (1.9,0.3);\n\\draw[brown!60!black,line width=1.2pt] (3.3,1.48) .. controls (3.7,0.9) and (4.0,0.5) .. (4.2,0.05);\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (6.9,0.62) -- (6.9,3.4);\n"
    s += "\\draw[rappel,dashed] (0.75,0.62) -- (7.0,0.62);\n\\draw[rappel,dashed] (5.85,3.4) -- (7.0,3.4);\n\\node[leg,anchor=west] at (6.95,2.0) {$4{,}5$ m};\n"
    s += "\\node[leg,anchor=north] at (0.6,-0.2) {course d’élan};\n\\node[leg,anchor=north] at (3.4,-0.2) {perche pliée};\n\\node[leg,anchor=north] at (5.7,-0.2) {passage de la barre};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.4,-0.75) {1 : cinétique ; 2 : stockée dans la perche (élastique) ;\\\\3 : de position (le centre de gravité est monté de $4{,}5$ m)};\n"
    return tikz(s)


FIGURES["en10_perche"] = perche()
FIGURES["ex10_cor"] = perche(cor=True)


# ====================================================================== exercice 11 : la voiture électrique (choisir le bon diagramme)
def choix11(cor=False):
    s = ""
    props = [("A", "électrique", [("cinétique", True), ("thermique", False)]),
             ("B", "électrique", [("cinétique", True)]),
             ("C", "cinétique", [("électrique", True), ("thermique", False)])]
    for i, (l, ent, sor) in enumerate(props):
        y = -2.9 * i
        s += f"\\node[legN,num] at (-0.5,{y:.2f}) {{{l}}};\n" + diagramme("moteur", ent, sor, x0=0.4, y0=y, nom=f"C{i}")
    if cor:
        s += "\\draw[green!45!black,line width=1.2pt,rounded corners=4pt] (-0.85,1.45) rectangle (8.6,-1.45);\n"
    return tikz(s)


FIGURES["en11_choix"] = choix11()
FIGURES["ex11_cor"] = choix11(cor=True)


# ====================================================================== exercice 12 : la chaudière à bois
PCI12, REND12, BESOIN12 = 4.0, 0.85, 12000          # kWh par kg de bois, rendement, kWh de chaleur utile par an
FIGURES["en12_chaudiere"] = tikz(diagramme("chaudière\\\\à bois", "chimique", [("thermique", True), ("thermique", False)], numeros=("1", "2", "3"), reservoir="bois"))
FIGURES["ex12_cor"] = tikz(
    diagramme("chaudière\\\\à bois", "chimique", [("thermique", True), ("thermique", False)], reservoir="bois",
              valeurs=("$100\\ \\%$", "$85\\ \\%$", "$15\\ \\%$")))
