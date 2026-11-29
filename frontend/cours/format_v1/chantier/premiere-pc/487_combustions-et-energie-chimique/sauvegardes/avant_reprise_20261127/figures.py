# -*- coding: utf-8 -*-
"""Figures de la notion « Combustions et énergie chimique » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Modèles moléculaires (boules), formules développées, diagrammes d'énergie par les énergies de liaison,
pouvoirs calorifiques, montages (canette, réchaud, bec Bunsen), bilans d'énergie en bandes.
"""
from math import hypot

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
  grp/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otInk,inner sep=1pt},
  sym/.style={font=\otRegular\fontsize{14}{16}\selectfont,text=otInk},
}
"""

FIGURES = {}
TRAIT = "otInk,line width=0.9pt"
FLECHE = "otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def leader(xa, ya, xt, yt, txt, anc="west", style="leg"):
    al = "left" if anc == "west" else "right" if anc == "east" else "center"
    dx = 0.03 if anc == "west" else -0.03 if anc == "east" else 0
    return (f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt:.2f},{yt:.2f});\n"
            f"\\node[{style},anchor={anc},align={al}] at ({xt + dx:.2f},{yt:.2f}) {{{txt}}};\n")


# ====================================================================== modèles moléculaires (boules)
RAY = {"H": 0.15, "C": 0.26, "O": 0.24}
BOULE = {"C": "otInk!55", "O": "otRed!90"}
MOLS = {
    "CH4": ([("C", 0, 0), ("H", 0.55, 0), ("H", -0.55, 0), ("H", 0, 0.55), ("H", 0, -0.55)],
            [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)]),
    "O2": ([("O", -0.27, 0), ("O", 0.27, 0)], [(0, 1, 2)]),
    "CO2": ([("O", -0.58, 0), ("C", 0, 0), ("O", 0.58, 0)], [(0, 1, 2), (1, 2, 2)]),
    "H2O": ([("O", 0, 0.08), ("H", -0.42, -0.2), ("H", 0.42, -0.2)], [(0, 1, 1), (0, 2, 1)]),
    "H2": ([("H", -0.2, 0), ("H", 0.2, 0)], [(0, 1, 1)]),
    "C3H8": ([("C", -0.75, 0), ("C", 0, 0), ("C", 0.75, 0), ("H", -1.28, 0), ("H", -0.75, 0.53), ("H", -0.75, -0.53),
              ("H", 0, 0.53), ("H", 0, -0.53), ("H", 1.28, 0), ("H", 0.75, 0.53), ("H", 0.75, -0.53)],
             [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1), (2, 9, 1), (2, 10, 1)]),
    "C2H6O": ([("C", -0.6, 0), ("C", 0.15, 0), ("O", 0.88, 0), ("H", -1.13, 0), ("H", -0.6, 0.53), ("H", -0.6, -0.53),
               ("H", 0.15, 0.53), ("H", 0.15, -0.53), ("H", 1.3, 0.3)],
              [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1)]),
}


def demi_larg(nom):
    at = MOLS[nom][0]
    return max(abs(x) + RAY[e] for e, x, y in at), max(abs(y) + RAY[e] for e, x, y in at)


def boules(nom, cx, cy):
    at, li = MOLS[nom]
    s = ""
    for a, b, n in li:
        (_, xa, ya), (_, xb, yb) = at[a], at[b]
        L = hypot(xb - xa, yb - ya)
        nx, ny = -(yb - ya) / L, (xb - xa) / L
        for o in {1: [0], 2: [-0.055, 0.055], 3: [-0.08, 0, 0.08]}[n]:
            s += (f"\\draw[otInk!55,line width=1.3pt] ({cx + xa + nx * o:.3f},{cy + ya + ny * o:.3f}) -- "
                  f"({cx + xb + nx * o:.3f},{cy + yb + ny * o:.3f});\n")
    for e, x, y in at:
        if e == "H":
            s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({cx + x:.3f},{cy + y:.3f}) circle ({RAY[e]});\n"
        else:
            s += f"\\shade[ball color={BOULE[e]}] ({cx + x:.3f},{cy + y:.3f}) circle ({RAY[e]});\n"
            s += f"\\draw[otInk!70,line width=0.4pt] ({cx + x:.3f},{cy + y:.3f}) circle ({RAY[e]});\n"
    return s


FORM = {"CH4": "\\mathrm{CH_4}", "O2": "\\mathrm{O_2}", "CO2": "\\mathrm{CO_2}", "H2O": "\\mathrm{H_2O}", "H2": "\\mathrm{H_2}",
        "C3H8": "\\mathrm{C_3H_8}", "C2H6O": "\\mathrm{C_2H_6O}"}


def reaction(gauche, droite, coef=True, pas=0.95, ylab=None):
    """gauche, droite : listes de (nombre de molécules dessinées, nom, coefficient affiché)."""
    s = "\\begin{tikzpicture}\n"
    x = 0.0
    hmax = max(max(demi_larg(n)[1] * 2 + pas * (k - 1) for k, n, c in cote) for cote in (gauche, droite)) / 2
    ylab = ylab if ylab is not None else -hmax - 0.25
    for i, cote in enumerate((gauche, droite)):
        for j, (k, nom, c) in enumerate(cote):
            w, h = demi_larg(nom)
            cx = x + w
            for m in range(k):
                s += boules(nom, cx, (k - 1) * pas / 2 - m * pas)
            lab = (f"{c}\\,{FORM[nom]}" if c not in ("", "1") else FORM[nom])
            s += f"\\node[legN,anchor=north] at ({cx:.2f},{ylab:.2f}) {{${lab}$}};\n"
            x = cx + w
            if j < len(cote) - 1:
                s += f"\\node[sym] at ({x + 0.35:.2f},0) {{$+$}};\n"
                x += 0.7
        if i == 0:
            s += f"\\draw[{FLECHE}] ({x + 0.25:.2f},0) -- ({x + 1.05:.2f},0);\n"
            x += 1.3
    return s + "\\end{tikzpicture}"


FIGURES["c_boules"] = reaction([(1, "CH4", ""), (2, "O2", "2")], [(1, "CO2", ""), (2, "H2O", "2")])
FIGURES["en2_boules"] = reaction([(1, "CH4", ""), (1, "O2", "\\ldots")], [(1, "CO2", "\\ldots"), (1, "H2O", "\\ldots")])
FIGURES["ex2_cor"] = reaction([(1, "CH4", ""), (2, "O2", "2")], [(1, "CO2", ""), (2, "H2O", "2")])
FIGURES["ex4_cor"] = reaction([(1, "C2H6O", ""), (3, "O2", "3")], [(2, "CO2", "2"), (3, "H2O", "3")], pas=0.75)
FIGURES["en6_boules"] = reaction([(2, "H2", "2"), (1, "O2", "")], [(2, "H2O", "2")])


def deux_molecules():
    s = "\\begin{tikzpicture}\n"
    s += boules("CH4", 0, 0)
    s += "\\node[legN,anchor=north] at (0,-0.85) {méthane};\n"
    s += boules("C3H8", 3.0, 0)
    s += "\\node[legN,anchor=north] at (3.0,-0.85) {propane};\n"
    s += "\\node[legG,anchor=west,align=left] at (4.7,0.3) {boule noire : C};\n"
    s += "\\node[legG,anchor=west,align=left] at (4.7,-0.3) {boule blanche : H};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_molecules"] = deux_molecules()


# ====================================================================== formules développées
def demi(txt):
    n = len(txt.replace("_", "").replace("$", "").replace("\\mathrm", "").replace("{", "").replace("}", ""))
    return 0.07 + 0.12 * n, 0.19


def formule(at, li, dx=0.0, dy=0.0):
    s = ""
    P = {k: (x + dx, y + dy) for k, (t, x, y) in at.items()}
    for k, (t, x, y) in at.items():
        s += f"\\node[grp] at ({P[k][0]:.3f},{P[k][1]:.3f}) {{{t}}};\n"
    for a, b, n in li:
        (xa, ya), (xb, yb) = P[a], P[b]
        L = hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L

        def sortie(t, u):
            w, h = demi(t)
            tx = w / abs(u[0]) if abs(u[0]) > 1e-9 else 1e9
            ty = h / abs(u[1]) if abs(u[1]) > 1e-9 else 1e9
            return min(tx, ty) + 0.05

        ra, rb = sortie(at[a][0], (ux, uy)), sortie(at[b][0], (ux, uy))
        x0, y0, x1, y1 = xa + ux * ra, ya + uy * ra, xb - ux * rb, yb - uy * rb
        nx, ny = -uy, ux
        for o in ({1: [0], 2: [-0.05, 0.05], 3: [-0.075, 0, 0.075]}[n]):
            s += f"\\draw[{TRAIT}] ({x0 + nx * o:.3f},{y0 + ny * o:.3f}) -- ({x1 + nx * o:.3f},{y1 + ny * o:.3f});\n"
    return s


H, Cc, Oo = r"$\mathrm{H}$", r"$\mathrm{C}$", r"$\mathrm{O}$"
DEV = {
    "CH4": ({"c": (Cc, 0, 0), "h1": (H, -0.75, 0), "h2": (H, 0.75, 0), "h3": (H, 0, 0.75), "h4": (H, 0, -0.75)},
            [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "h4", 1)], 0.9),
    "O2": ({"a": (Oo, -0.4, 0), "b": (Oo, 0.4, 0)}, [("a", "b", 2)], 0.6),
    "CO2": ({"a": (Oo, -0.8, 0), "c": (Cc, 0, 0), "b": (Oo, 0.8, 0)}, [("a", "c", 2), ("c", "b", 2)], 1.0),
    "H2O": ({"o": (Oo, 0, 0), "a": (H, -0.75, 0), "b": (H, 0.75, 0)}, [("o", "a", 1), ("o", "b", 1)], 0.9),
    "H2": ({"a": (H, -0.38, 0), "b": (H, 0.38, 0)}, [("a", "b", 1)], 0.55),
    "C2H6O": ({"c1": (Cc, -0.8, 0), "c2": (Cc, 0.0, 0), "o": (Oo, 0.8, 0), "h": (H, 1.55, 0), "a1": (H, -1.55, 0),
               "a2": (H, -0.8, 0.75), "a3": (H, -0.8, -0.75), "b2": (H, 0, 0.75), "b3": (H, 0, -0.75)},
              [("c1", "c2", 1), ("c2", "o", 1), ("o", "h", 1), ("c1", "a1", 1), ("c1", "a2", 1), ("c1", "a3", 1),
               ("c2", "b2", 1), ("c2", "b3", 1)], 1.7),
}


def equation_dev(gauche, droite, ylab=-1.15, echelle=1.0):
    s = f"\\begin{{tikzpicture}}[scale={echelle},every node/.append style={{transform shape}}]\n"
    x = 0.0
    for i, cote in enumerate((gauche, droite)):
        for j, (k, nom) in enumerate(cote):
            at, li, w = DEV[nom]
            if k > 1:
                s += f"\\node[sym] at ({x + 0.2:.2f},0) {{${k}$}};\n"
                x += 0.45
            cx = x + w
            s += formule(at, li, cx, 0)
            s += f"\\node[legN,anchor=north] at ({cx:.2f},{ylab:.2f}) {{${(str(k) + chr(92) + ',') if k > 1 else ''}{FORM[nom]}$}};\n"
            x = cx + w
            if j < len(cote) - 1:
                s += f"\\node[sym] at ({x + 0.3:.2f},0) {{$+$}};\n"
                x += 0.6
        if i == 0:
            s += f"\\draw[{FLECHE}] ({x + 0.2:.2f},0) -- ({x + 1.0:.2f},0);\n"
            x += 1.2
    return s + "\\end{tikzpicture}"


FIGURES["en5_formules"] = equation_dev([(1, "CH4"), (2, "O2")], [(1, "CO2"), (2, "H2O")], echelle=0.88)
FIGURES["en10_ethanol"] = equation_dev([(1, "C2H6O"), (3, "O2")], [(2, "CO2"), (3, "H2O")], echelle=0.74)


# ====================================================================== diagrammes d'énergie
def nombre(v):
    t = f"{abs(v):,}".replace(",", "\\,")
    return ("-" if v < 0 else "+") + t


def diagramme(rompues, formees, lab_r, lab_a, lab_p, k, er_txt=None):
    er = rompues - formees
    yt, yp = rompues * k, er * k
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otNavy,line width=1.4pt] (0.8,0) -- (2.7,0);\n"
    s += f"\\draw[otMuted,line width=1.4pt] (1.9,{yt:.3f}) -- (5.0,{yt:.3f});\n"
    s += f"\\draw[otGreenDark,line width=1.4pt] (4.1,{yp:.3f}) -- (6.2,{yp:.3f});\n"
    s += f"\\node[legN,anchor=south east] at (2.3,0.04) {{{lab_r}}};\n"
    s += f"\\node[legG,anchor=south] at (3.45,{yt + 0.04:.3f}) {{{lab_a}}};\n"
    s += f"\\node[legV,anchor=north] at (5.15,{yp - 0.04:.3f}) {{{lab_p}}};\n"
    s += f"\\draw[otOrange!85!black,line width=1.1pt,-{{Stealth[length=2.4mm]}}] (2.5,0.03) -- (2.5,{yt - 0.03:.3f});\n"
    s += (f"\\node[legO,anchor=east,align=right] at (2.4,{yt / 2:.3f}) "
          f"{{liaisons rompues :\\\\${nombre(rompues)}$ kJ}};\n")
    s += f"\\draw[otGreenDark,line width=1.1pt,-{{Stealth[length=2.4mm]}}] (4.5,{yt - 0.03:.3f}) -- (4.5,{yp + 0.03:.3f});\n"
    s += (f"\\node[legV,anchor=west,align=left] at (4.6,{(yt + yp) / 2:.3f}) "
          f"{{liaisons formées :\\\\${nombre(-formees)}$ kJ}};\n")
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt] (0.2,{yp:.3f}) -- (4.1,{yp:.3f});\n"
    s += f"\\draw[otNavy,line width=1.1pt,-{{Stealth[length=2.4mm]}}] (0.5,-0.03) -- (0.5,{yp + 0.03:.3f});\n"
    s += (f"\\node[legN,anchor=east,align=right] at (0.4,{yp / 2:.3f}) "
          f"{{{er_txt or ('$E_r \\approx ' + nombre(er) + '$' + chr(92) * 2 + 'kJ/mol')}}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["c_diagramme"] = diagramme(2656, 3460, "$\\mathrm{CH_4 + 2\\,O_2}$", "C, 4 H, 4 O séparés",
                                   "$\\mathrm{CO_2 + 2\\,H_2O}$", 0.0012)
FIGURES["ex5_cor"] = FIGURES["c_diagramme"]
FIGURES["ex6_cor"] = diagramme(1370, 1852, "$\\mathrm{2\\,H_2 + O_2}$", "4 H, 2 O séparés", "$\\mathrm{2\\,H_2O}$", 0.0022,
                               er_txt="$-482$ kJ pour\\\\2 mol de $\\mathrm{H_2}$")
FIGURES["ex10_cor"] = diagramme(4736, 5994, "$\\mathrm{C_2H_6O + 3\\,O_2}$", "2 C, 6 H, 7 O séparés",
                                "$\\mathrm{2\\,CO_2 + 3\\,H_2O}$", 0.00072)


# ====================================================================== pouvoirs calorifiques
PC = [("dihydrogène", 120), ("méthane", 50), ("propane", 46), ("butane", 46), ("essence", 44), ("charbon", 30),
      ("éthanol", 27), ("bois sec", 17)]


def barres_pc(surligne=None, note=None):
    k = 4.3 / 120
    s = "\\begin{tikzpicture}\n"
    for i, (nom, v) in enumerate(PC):
        y = -0.55 * i
        c = "otOrange!80" if nom == surligne else "otNavy!55"
        s += f"\\fill[{c}] (0,{y - 0.19:.2f}) rectangle ({v * k:.3f},{y + 0.19:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y:.2f}) {{{nom}}};\n"
        s += f"\\node[leg,anchor=west] at ({v * k + 0.06:.3f},{y:.2f}) {{${v}$}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.3) -- (0,{-0.55 * (len(PC) - 1) - 0.3:.2f});\n"
    s += f"\\node[legG,anchor=north] at (2.15,{-0.55 * (len(PC) - 1) - 0.4:.2f}) {{pouvoir calorifique (MJ/kg)}};\n"
    if note:
        s += f"\\node[legO,anchor=west,align=left] at (2.6,-1.4) {{{note}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_pc"] = barres_pc()
FIGURES["en3_pc"] = barres_pc()
FIGURES["ex3_cor"] = barres_pc("propane", "calcul :\\\\[8pt]$\\dfrac{2\\,043}{44{,}0} = 46{,}4$ kJ/g")


def barres2(titre, lignes, unite, k, d=0):
    """lignes : (étiquette, valeur, couleur)."""
    s = "\\begin{tikzpicture}\n"
    for i, (nom, v, c) in enumerate(lignes):
        y = -0.6 * i
        s += f"\\fill[{c}] (0,{y - 0.2:.2f}) rectangle ({v * k:.3f},{y + 0.2:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y:.2f}) {{{nom}}};\n"
        val = f"{v:.{d}f}".replace(".", "{,}")
        s += f"\\node[leg,anchor=west] at ({v * k + 0.06:.3f},{y:.2f}) {{${val}$ {unite}}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.32) -- (0,{-0.6 * (len(lignes) - 1) - 0.32:.2f});\n"
    s += f"\\node[legN,anchor=south west] at (-0.08,0.4) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = barres2("dioxyde de carbone émis par MJ libéré",
                             [("méthane", 54.9, "otNavy!55"), ("propane", 64.6, "otOrange!80")], "g/MJ", 0.055, 1)


def ex11_cor():
    a = barres2("énergie libérée par litre", [("éthanol", 21.2, "otGreenDark!65"), ("essence", 31.1, "otNavy!55")],
                "MJ/L", 0.13, 1)
    b = barres2("$\\mathrm{CO_2}$ émis par MJ", [("éthanol", 71.3, "otGreenDark!65"), ("essence", 69.4, "otNavy!55")],
                "g/MJ", 0.055, 1)
    a = a.replace("\\end{tikzpicture}", "").replace("\\begin{tikzpicture}\n", "")
    b = b.replace("\\end{tikzpicture}", "").replace("\\begin{tikzpicture}\n", "")
    return "\\begin{tikzpicture}\n" + a + "\\begin{scope}[yshift=-2.2cm]\n" + b + "\\end{scope}\n\\end{tikzpicture}"


FIGURES["ex11_cor"] = ex11_cor()


# ====================================================================== triangle du feu
def triangle():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otOrange!12,draw=otOrange!80!black,line width=1.2pt] (0,0) -- (4,0) -- (2,3.2) -- cycle;\n"
    s += "\\node[leg,anchor=north] at (2,-0.1) {comburant : le dioxygène de l’air};\n"
    s += "\\node[leg,anchor=east,align=right] at (0.55,1.6) {combustible :\\\\méthane, butane,\\\\essence, bois…};\n"
    s += "\\node[leg,anchor=west,align=left] at (3.45,1.6) {énergie d’activation :\\\\flamme, étincelle};\n"
    s += "\\fill[otOrange!80] (2,0.55) .. controls (1.45,1.0) and (1.65,1.6) .. (2,2.05) .. controls (2.35,1.6) and (2.55,1.0) .. (2,0.55);\n"
    s += "\\fill[yellow!70] (2,0.75) .. controls (1.75,1.05) and (1.85,1.45) .. (2,1.65) .. controls (2.15,1.45) and (2.25,1.05) .. (2,0.75);\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_triangle"] = triangle()


# ====================================================================== flamme (réutilisée)
def flamme(x, y, h=0.7, jaune=False):
    c1, c2 = ("yellow!80!orange", "yellow!40") if jaune else ("otNavy!45", "cyan!25")
    w = h * 0.32
    s = (f"\\fill[{c1}] ({x:.2f},{y:.2f}) .. controls ({x - w:.2f},{y + 0.3 * h:.2f}) and ({x - 0.6 * w:.2f},{y + 0.75 * h:.2f}) .. "
         f"({x:.2f},{y + h:.2f}) .. controls ({x + 0.6 * w:.2f},{y + 0.75 * h:.2f}) and ({x + w:.2f},{y + 0.3 * h:.2f}) .. ({x:.2f},{y:.2f});\n")
    s += (f"\\fill[{c2}] ({x:.2f},{y + 0.05:.2f}) .. controls ({x - 0.5 * w:.2f},{y + 0.25 * h:.2f}) and ({x - 0.3 * w:.2f},{y + 0.45 * h:.2f}) .. "
          f"({x:.2f},{y + 0.55 * h:.2f}) .. controls ({x + 0.3 * w:.2f},{y + 0.45 * h:.2f}) and ({x + 0.5 * w:.2f},{y + 0.25 * h:.2f}) .. ({x:.2f},{y + 0.05:.2f});\n")
    return s


# ====================================================================== canette chauffée par une lampe à alcool
def canette(m_eau="200"):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-2.4,0) -- (1.6,0);\n"
    # potence
    s += "\\fill[otInk!50] (-2.2,0) rectangle (-1.2,0.12);\n\\draw[otInk!70,line width=1.6pt] (-1.9,0.12) -- (-1.9,4.4);\n"
    s += "\\draw[otInk!70,line width=1.2pt] (-1.9,3.0) -- (-0.62,3.0);\n"
    # lampe à alcool
    s += "\\filldraw[fill=cyan!8,draw=otInk!70,line width=0.8pt] (-0.55,0) -- (-0.55,0.55) .. controls (-0.55,0.8) and (-0.2,0.85) .. (-0.12,0.9) -- (0.12,0.9) .. controls (0.2,0.85) and (0.55,0.8) .. (0.55,0.55) -- (0.55,0) -- cycle;\n"
    s += "\\fill[yellow!25] (-0.53,0.02) rectangle (0.53,0.4);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.12,0.9) -- (-0.12,1.0) -- (0.12,1.0) -- (0.12,0.9);\n"
    s += flamme(0, 1.02, 0.75, jaune=True)
    # canette et eau
    s += "\\fill[cyan!15] (-0.55,1.95) rectangle (0.55,3.05);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (-0.55,3.4) -- (-0.55,1.95) -- (0.55,1.95) -- (0.55,3.4);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.55,3.4) -- (-0.45,3.55) (0.55,3.4) -- (0.45,3.55);\n"
    # thermomètre
    s += "\\draw[otInk!70,line width=1.2pt] (0.2,4.3) -- (0.2,2.25);\n\\fill[red!65] (0.2,2.22) circle (0.07);\n"
    s += leader(0.2, 4.1, 0.9, 4.2, "thermomètre")
    s += leader(0.55, 3.3, 0.95, 3.5, "canette en aluminium")
    s += leader(0.45, 2.4, 0.95, 2.55, f"eau : ${m_eau}$ g")
    s += leader(0.15, 1.45, 0.95, 1.5, "flamme")
    s += leader(0.5, 0.3, 0.95, 0.45, "lampe à éthanol,\\\\pesée avant et après")
    s += leader(-1.9, 3.6, -2.4, 3.9, "potence", "east")
    return s + "\\end{tikzpicture}"


FIGURES["c_canette"] = canette()
FIGURES["en7_canette"] = canette("250")


# ====================================================================== bilan d'énergie en bandes
def bandes(total, utile, lab_t, lab_u, lab_p, k=0.05):
    H, Hu = total * k, utile * k
    L, r = H - Hu, 0.3
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otOrange!75] (0,0) rectangle (2,{H:.3f});\n"
    s += (f"\\fill[otGreenDark!65] (2,{L:.3f}) -- (4.6,{L:.3f}) -- (4.6,{L - 0.15:.3f}) -- (5.2,{L + Hu / 2:.3f}) -- "
          f"(4.6,{H + 0.15:.3f}) -- (4.6,{H:.3f}) -- (2,{H:.3f}) -- cycle;\n")
    s += (f"\\fill[otMuted!45] (2,0) -- (2,{L:.3f}) arc[start angle=90,end angle=0,radius={L + r:.3f}] -- ++(0,-0.7) -- "
          f"++(0.15,0) -- ({2 + r + L / 2:.3f},{-r - 0.7 - 0.55:.3f}) -- ({2 + r - 0.15:.3f},{-r - 0.7:.3f}) -- ({2 + r:.3f},{-r - 0.7:.3f}) -- "
          f"({2 + r:.3f},{-r:.3f}) arc[start angle=0,end angle=90,radius={r:.3f}] -- cycle;\n")
    s += f"\\node[legO,anchor=south] at (1,{H + 0.08:.3f}) {{{lab_t}}};\n"
    s += f"\\node[legV,anchor=west,align=left] at (5.3,{L + Hu / 2:.3f}) {{{lab_u}}};\n"
    s += f"\\node[legG,anchor=north] at ({2 + r + L / 2:.3f},{-r - 1.3:.3f}) {{{lab_p}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor"] = bandes(37.8, 19.9, "libérée par la combustion : $37{,}8$ kJ", "reçue par l’eau :\\\\$19{,}9$ kJ",
                            "perdue (air, canette) : $17{,}9$ kJ", k=0.042)
FIGURES["ex12_cor"] = bandes(779, 355, "libérée par $17{,}0$ g de butane : $779$ kJ", "reçue par l’eau :\\\\$355$ kJ",
                             "perdue : $424$ kJ", k=0.0021)


# ====================================================================== tests de reconnaissance des produits
def tests():
    s = "\\begin{tikzpicture}\n"
    # A : bécher retourné au-dessus de la flamme
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (-0.7,0) rectangle (0.7,0.35);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!70] (-0.12,0.35) rectangle (0.12,0.6);\n"
    s += flamme(0, 0.62, 0.7)
    s += "\\draw[verre] (-0.75,1.55) -- (-0.75,2.9) -- (0.75,2.9) -- (0.75,1.55);\n"
    for x, y in ((-0.6, 2.3), (-0.62, 2.0), (0.6, 2.2), (0.62, 1.9), (-0.3, 2.75), (0.25, 2.75), (0.0, 2.72)):
        s += f"\\fill[cyan!55!blue!60] ({x:.2f},{y:.2f}) circle (0.04);\n"
    s += leader(0.6, 2.2, 1.2, 2.5, "buée sur la paroi froide")
    s += "\\node[legN,anchor=north] at (0,-0.15) {A : bécher froid retourné};\n"
    # B : eau de chaux
    s += "\\fill[otInk!12] (4.3,0.02) rectangle (5.7,0.8);\n"
    for x, y in ((4.5, 0.3), (4.8, 0.55), (5.1, 0.25), (5.4, 0.6), (4.7, 0.15), (5.25, 0.45), (4.95, 0.7)):
        s += f"\\fill[white] ({x:.2f},{y:.2f}) circle (0.05);\n"
    s += "\\draw[verre] (4.3,1.6) -- (4.3,0) -- (5.7,0) -- (5.7,1.6);\n"
    s += leader(5.6, 0.5, 6.0, 0.95, "eau de chaux\\\\troublée")
    s += "\\node[legN,anchor=north] at (5,-0.15) {B : eau de chaux agitée};\n"
    s += "\\node[legN,anchor=north] at (5,-0.6) {dans le bécher};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_tests"] = tests()


def comptage():
    s = "\\begin{tikzpicture}\n"
    s += "\\node[boite,text width=4.0cm] (g) at (0,0) {réactifs :\\\\$\\mathrm{2\\,C_4H_{10} + 13\\,O_2}$\\\\[3pt]C : $2 \\times 4 = 8$\\\\H : $2 \\times 10 = 20$\\\\O : $13 \\times 2 = 26$};\n"
    s += "\\node[boite,text width=4.0cm,draw=otGreenDark,fill=otGreenDark!8] (d) at (5.2,0) {produits :\\\\$\\mathrm{8\\,CO_2 + 10\\,H_2O}$\\\\[3pt]C : $8$\\\\H : $10 \\times 2 = 20$\\\\O : $16 + 10 = 26$};\n"
    s += f"\\draw[{FLECHE}] (g.east) -- (d.west);\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex1_cor"] = comptage()


# ====================================================================== bec Bunsen
def bunsen(x0, ouvert, cor=False):
    s = f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.7pt] ({x0 - 0.6:.2f},0) rectangle ({x0 + 0.6:.2f},0.2);\n"
    s += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.7pt] ({x0 - 0.13:.2f},0.2) rectangle ({x0 + 0.13:.2f},1.6);\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] ({x0 - 0.18:.2f},0.45) rectangle ({x0 + 0.18:.2f},0.75);\n"
    if ouvert:
        s += f"\\fill[white] ({x0 - 0.05:.2f},0.52) rectangle ({x0 + 0.05:.2f},0.68);\n"
        s += flamme(x0, 1.62, 1.0)
    else:
        s += flamme(x0, 1.62, 1.7, jaune=True)
        for k, (dx, dy) in enumerate(((0.05, 3.5), (-0.1, 3.75), (0.12, 3.95))):
            s += f"\\fill[otInk!60] ({x0 + dx:.2f},{dy:.2f}) circle ({0.07 + 0.02 * k:.2f});\n"
    lab = ("virole ouverte" if ouvert else "virole fermée")
    s += f"\\node[legN,anchor=north] at ({x0:.2f},-0.12) {{{lab}}};\n"
    if cor:
        if ouvert:
            s += f"\\node[legV,anchor=north,align=center] at ({x0:.2f},-0.6) {{flamme bleue :\\\\combustion complète,\\\\$\\mathrm{{CO_2 + H_2O}}$}};\n"
        else:
            s += f"\\node[legR,anchor=north,align=center] at ({x0:.2f},-0.6) {{flamme jaune :\\\\combustion incomplète,\\\\$\\mathrm{{CO}}$ et suie}};\n"
    return s


def flammes(cor=False):
    s = "\\begin{tikzpicture}\n" + bunsen(0, True, cor) + bunsen(4.6, False, cor)
    s += leader(0.18, 0.6, 0.85, 0.95, "arrivée\\\\d’air")
    s += leader(4.8, 4.0, 5.3, 4.1, "fumée noire")
    return s + "\\end{tikzpicture}"


FIGURES["en9_flammes"] = flammes()
FIGURES["ex9_cor"] = flammes(cor=True)


# ====================================================================== réchaud de randonnée
def rechaud():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-2.0,0) -- (2.4,0);\n"
    # cartouche
    s += "\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.8pt] (-0.75,0) -- (-0.75,0.75) .. controls (-0.75,1.05) and (-0.3,1.1) .. (-0.2,1.12) -- (0.2,1.12) .. controls (0.3,1.1) and (0.75,1.05) .. (0.75,0.75) -- (0.75,0) -- cycle;\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70] (-0.15,1.12) rectangle (0.15,1.45);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70] (-0.45,1.45) rectangle (0.45,1.6);\n"
    s += "\\draw[otInk!70,line width=1.0pt] (-0.45,1.6) -- (-0.75,1.95) (0.45,1.6) -- (0.75,1.95);\n"
    for x in (-0.3, -0.1, 0.1, 0.3):
        s += flamme(x, 1.62, 0.32)
    # casserole
    s += "\\fill[cyan!15] (-1.05,2.0) rectangle (1.05,2.75);\n"
    s += "\\draw[otInk!75,line width=1.1pt] (-1.05,3.1) -- (-1.05,1.97) -- (1.05,1.97) -- (1.05,3.1);\n"
    s += "\\draw[otInk!75,line width=1.4pt] (1.05,2.95) -- (2.0,3.1);\n"
    s += leader(-1.0, 2.4, -1.4, 2.8, "eau : $1{,}00$ L", "east")
    s += leader(0.75, 0.6, 1.2, 0.8, "cartouche de butane")
    s += leader(0.3, 1.85, 1.3, 1.55, "brûleur")
    return s + "\\end{tikzpicture}"


FIGURES["en12_rechaud"] = rechaud()


# ====================================================================== lampe à alcool seule
def lampe():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-1.2,0) -- (1.6,0);\n"
    s += "\\filldraw[fill=cyan!8,draw=otInk!70,line width=0.8pt] (-0.7,0) -- (-0.7,0.7) .. controls (-0.7,1.0) and (-0.25,1.08) .. (-0.14,1.12) -- (0.14,1.12) .. controls (0.25,1.08) and (0.7,1.0) .. (0.7,0.7) -- (0.7,0) -- cycle;\n"
    s += "\\fill[yellow!25] (-0.68,0.02) rectangle (0.68,0.5);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.14,1.12) -- (-0.14,1.24) -- (0.14,1.24) -- (0.14,1.12);\n"
    s += "\\draw[otInk!80,line width=1.2pt] (0,0.3) -- (0,1.3);\n"
    s += flamme(0, 1.3, 1.0, jaune=True)
    s += leader(0.6, 0.3, 1.0, 0.55, "éthanol : $10{,}0$ g")
    s += leader(0.05, 0.9, 1.0, 1.2, "mèche")
    s += leader(0.12, 1.8, 1.0, 2.0, "flamme")
    return s + "\\end{tikzpicture}"


FIGURES["en4_lampe"] = lampe()


# ====================================================================== cycle du carbone (bioéthanol)
def cycle():
    s = "\\begin{tikzpicture}\n"
    s += "\\node[boite,text width=2.9cm] (p) at (0,2.2) {plantes : la\\\\photosynthèse\\\\absorbe du $\\mathrm{CO_2}$};\n"
    s += "\\node[boite,text width=2.6cm] (f) at (4.6,2.2) {fermentation :\\\\bioéthanol};\n"
    s += "\\node[boite,text width=2.6cm] (m) at (4.6,0) {moteur :\\\\combustion};\n"
    s += "\\node[boite,text width=2.6cm,draw=otMuted,fill=otMuted!10] (a) at (0,0) {$\\mathrm{CO_2}$ rejeté\\\\dans l’air};\n"
    s += f"\\draw[{FLECHE}] (p.east) -- (f.west);\n\\draw[{FLECHE}] (f.south) -- (m.north);\n"
    s += f"\\draw[{FLECHE}] (m.west) -- (a.east);\n\\draw[{FLECHE}] (a.north) -- (p.south);\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_cycle"] = cycle()
