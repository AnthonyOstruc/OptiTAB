# -*- coding: utf-8 -*-
"""Figures de la notion « Avancement et bilan de matière » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Molécules en boules (C noir, O rouge, H blanc, N bleu) ; courbes n = f(x) calculées ;
lectures des corrigés en vert ; hypothèses rejetées en tirets.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  cadre/.style={draw=otInk!45,line width=0.6pt,rounded corners=4pt},
  cell/.style={draw=otInk!45,line width=0.5pt},
}
"""

FIGURES = {}
LECT = r"otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt"
GRILLE = r"grid=both, minor grid style={otRule!45,line width=0.25pt}, "


def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


# ====================================================================== molécules
COUL = {"C": ("otInk!80", "otInk"), "O": ("red!65", "red!45!black"), "H": ("white", "otInk!60"),
        "N": ("blue!45", "blue!45!black")}


def at(x, y, r, el):
    f, d = COUL[el]
    return f"\\filldraw[fill={f},draw={d},line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"


def ch4(x, y):
    s = "".join(at(x + dx, y + dy, 0.085, "H") for dx, dy in ((-0.15, 0.15), (0.15, 0.15), (-0.15, -0.15), (0.15, -0.15)))
    return s + at(x, y, 0.15, "C")


def o2(x, y):
    return at(x - 0.11, y, 0.13, "O") + at(x + 0.11, y, 0.13, "O")


def co2(x, y):
    return at(x - 0.24, y, 0.13, "O") + at(x + 0.24, y, 0.13, "O") + at(x, y, 0.14, "C")


def h2o(x, y):
    return at(x - 0.15, y - 0.11, 0.085, "H") + at(x + 0.15, y - 0.11, 0.085, "H") + at(x, y, 0.14, "O")


def co(x, y):
    return at(x + 0.13, y, 0.13, "O") + at(x - 0.12, y, 0.14, "C")


def legende_atomes(x, y, els):
    s = ""
    noms = {"C": "carbone", "O": "oxygène", "H": "hydrogène", "N": "azote"}
    for k, el in enumerate(els):
        xx = x + 2.0 * k
        s += at(xx, y, 0.11, el)
        s += f"\\node[legG,anchor=west] at ({xx + 0.16:.2f},{y:.2f}) {{{noms[el]}}};\n"
    return s


def boite(x0, y0, x1, y1, titre):
    return (f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x1:.2f},{y1:.2f});\n"
            f"\\node[leg,anchor=south] at ({(x0 + x1) / 2:.2f},{y1 + 0.05:.2f}) {{{titre}}};\n")


def c_particules():
    s = "\\begin{tikzpicture}\n"
    s += boite(0, 0, 3.0, 2.2, "état initial")
    s += ch4(0.55, 1.6) + ch4(0.55, 0.6)
    for x, y in ((1.45, 1.7), (2.4, 1.7), (1.45, 1.1), (2.4, 1.1), (1.95, 0.45)):
        s += o2(x, y)
    s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (3.2,1.1) -- (4.0,1.1);\n"
    s += boite(4.2, 0, 7.4, 2.2, "état final")
    s += co2(4.75, 1.7) + co2(4.75, 1.05)
    for x, y in ((5.85, 1.75), (6.75, 1.75), (5.85, 1.1), (6.75, 1.1)):
        s += h2o(x, y)
    s += o2(6.3, 0.42)
    s += "\\node[leg,anchor=north] at (1.5,-0.08) {$2\\,\\mathrm{CH_4} + 5\\,\\mathrm{O_2}$};\n"
    s += "\\node[leg,anchor=north,align=center] at (5.8,-0.08) {$2\\,\\mathrm{CO_2} + 4\\,\\mathrm{H_2O}$\\\\$+\\ 1\\,\\mathrm{O_2}$ en excès};\n"
    s += legende_atomes(0.8, -1.25, ["C", "O", "H"])
    return s + "\\end{tikzpicture}"


FIGURES["c_particules"] = c_particules()


def en1_molecules():
    s = "\\begin{tikzpicture}\n"
    s += boite(0, 0, 4.4, 2.0, "système initial")
    for x, y in ((0.55, 1.55), (1.55, 1.55), (2.55, 1.55), (0.55, 0.95), (1.55, 0.95), (2.55, 0.95)):
        s += co(x, y)
    for x, y in ((3.55, 1.55), (3.55, 0.95), (1.05, 0.38), (2.55, 0.38)):
        s += o2(x, y)
    s += legende_atomes(0.6, -0.45, ["C", "O"])
    return s + "\\end{tikzpicture}"


FIGURES["en1_molecules"] = en1_molecules()


def ex1_cor():
    s = "\\begin{tikzpicture}\n"
    s += boite(0, 0, 4.4, 2.0, "état final")
    for x, y in ((0.6, 1.55), (1.75, 1.55), (2.9, 1.55), (0.6, 0.95), (1.75, 0.95), (2.9, 0.95)):
        s += co2(x, y)
    s += o2(3.85, 1.25)
    s += "\\node[leg,anchor=north,align=center] at (2.2,-0.08) {$6$ molécules de $\\mathrm{CO_2}$ formées, $1$ de $\\mathrm{O_2}$ en excès ;\\\\plus aucune molécule de $\\mathrm{CO}$};\n"
    s += legende_atomes(0.6, -1.25, ["C", "O"])
    return s + "\\end{tikzpicture}"


FIGURES["ex1_cor"] = ex1_cor()


# ====================================================================== droites n = f(x)
def droites(series, xm, xlim, ylim, xticks, yticks, lab_xm, hyp=(), legende="north east", largeur=7.0,
            hauteur=4.8, ylabel=r"$n$ (mol)", xlabel=r"$x$ (mol)", extra="", minor="minor x tick num=1, minor y tick num=1, "):
    corps = ""
    for nom, coul, n0, p in series:
        corps += f"\\addplot[{coul},line width=1.3pt,domain=0:{xm},samples=2] {{{n0} + ({p})*x}};\n"
        corps += f"\\addlegendentry{{{nom}}}\n"
    for coul, n0, p, xe, txt in hyp:
        corps += f"\\addplot[{coul},line width=1.0pt,dash pattern=on 4pt off 2.5pt,domain={xm}:{xe},samples=2,forget plot] {{{n0} + ({p})*x}};\n"
        if txt:
            corps += f"\\node[legO,anchor=south west,fill=white,inner sep=1pt] at (axis cs:{xe},0) {{{txt}}};\n"
    if lab_xm:
        corps += f"\\draw[{LECT}] (axis cs:{xm},0) -- (axis cs:{xm},{ylim * 0.97:.3f});\n"
        corps += f"\\node[legV,anchor=north east,fill=white,inner sep=1pt] at (axis cs:{xm},{ylim * 0.97:.3f}) {{{lab_xm}}};\n"
    corps += extra
    return tikz(axe(
        f"width={largeur}cm, height={hauteur}cm, xmin=0, xmax={xlim}, ymin=0, ymax={ylim}, xtick={{{xticks}}}, "
        f"ytick={{{yticks}}}, " + minor + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, xticklabel style={/pgf/number format/fixed}, "
        r"legend style={font=\otRegular\fontsize{9}{10.5}\selectfont, draw=otRule, fill=white, cells={anchor=west}, "
        f"at={{(0.99,0.99)}}, anchor={legende}}}, "
        f"xlabel={{{xlabel}}}, ylabel={{{ylabel}}}", corps))


C1, C2, C3, C4 = "otNavy", "otOrange!85!black", "otGreenDark", "cyan!60!blue"

FIGURES["c_droites"] = droites(
    [(r"$\mathrm{CH_4}$", C1, 0.50, -1), (r"$\mathrm{O_2}$", C2, 1.6, -2), (r"$\mathrm{CO_2}$", C3, 0, 1),
     (r"$\mathrm{H_2O}$", C4, 0, 2)],
    0.50, 0.9, 1.8, "0,0.1,...,0.9", "0,0.2,...,1.6", r"$x_{\max} = 0{,}50$ mol",
    hyp=[(C2, 1.6, -2, 0.80, r"$0{,}80$")])

FIGURES["ex2_droites"] = droites(
    [(r"$\mathrm{C_3H_8}$", C1, 0.20, -1), (r"$\mathrm{O_2}$", C2, 1.5, -5), (r"$\mathrm{CO_2}$", C3, 0, 3),
     (r"$\mathrm{H_2O}$", C4, 0, 4)],
    0.20, 0.36, 1.6, "0,0.05,...,0.35", "0,0.2,...,1.4", r"$x_{\max} = 0{,}20$ mol",
    hyp=[(C2, 1.5, -5, 0.30, r"$0{,}30$")])

FIGURES["en7_courbes"] = droites(
    [(r"$\mathrm{N_2}$", C1, 2.0, -1), (r"$\mathrm{H_2}$", C2, 4.5, -3), (r"$\mathrm{NH_3}$", C3, 0, 2)],
    1.5, 2.0, 5.0, "0,0.5,...,2", "0,1,...,4", "", largeur=6.6)

FIGURES["ex7_cor"] = droites(
    [(r"$\mathrm{N_2}$", C1, 2.0, -1), (r"$\mathrm{H_2}$", C2, 4.5, -3), (r"$\mathrm{NH_3}$", C3, 0, 2)],
    1.5, 2.0, 5.0, "0,0.5,...,2", "0,1,...,4", r"$x_{\max} = 1{,}5$ mol", largeur=6.6,
    extra=(r"\fill[otGreenDark] (axis cs:1.5,0.5) circle (2.2pt);" "\n"
           r"\fill[otGreenDark] (axis cs:1.5,3.0) circle (2.2pt);" "\n"
           r"\node[legV,anchor=west,fill=white,inner sep=1pt] at (axis cs:1.56,0.5) {$0{,}5$};" "\n"
           r"\node[legV,anchor=west,fill=white,inner sep=1pt] at (axis cs:1.56,3.0) {$3{,}0$};" "\n"))


# ====================================================================== tableau d'avancement « en grille »
def c_tableau():
    w = [1.8, 1.85, 1.3, 1.3, 1.3, 1.3]
    xs = [0]
    for v in w:
        xs.append(xs[-1] + v)
    h = 0.62
    lignes = [
        ["équation", None, r"$\mathrm{CH_4}$", r"$+\ 2\,\mathrm{O_2}$", r"$\longrightarrow\ \mathrm{CO_2}$", r"$+\ 2\,\mathrm{H_2O}$"],
        ["état initial", r"$x = 0$", r"$0{,}50$", r"$1{,}6$", r"$0$", r"$0$"],
        ["en cours", r"$x$", r"$0{,}50 - x$", r"$1{,}6 - 2x$", r"$x$", r"$2x$"],
        ["état final", r"$x_{\max} = 0{,}50$", r"$0$", r"$0{,}60$", r"$0{,}50$", r"$1{,}0$"],
    ]
    s = "\\begin{tikzpicture}\n"
    W = xs[-1]
    s += f"\\fill[otNavy!8] (0,0) rectangle ({W:.2f},{-h:.2f});\n"
    s += f"\\fill[otGreen!12] (0,{-3 * h:.2f}) rectangle ({W:.2f},{-4 * h:.2f});\n"
    for i, ligne in enumerate(lignes):
        y = -i * h - h / 2
        for j, txt in enumerate(ligne):
            if txt is None:
                continue
            if i == 0 and j == 0:
                xc = (xs[0] + xs[2]) / 2
            else:
                xc = (xs[j] + xs[j + 1]) / 2
            st = "legN" if i == 0 else ("legV" if i == 3 and j >= 1 else "leg")
            s += f"\\node[{st}] at ({xc:.3f},{y:.3f}) {{{txt}}};\n"
    for i in range(5):
        s += f"\\draw[otInk!45,line width=0.5pt] (0,{-i * h:.3f}) -- ({W:.2f},{-i * h:.3f});\n"
    for j, x in enumerate(xs):
        y0 = -h if j == 1 else 0
        s += f"\\draw[otInk!45,line width=0.5pt] ({x:.3f},{y0:.3f}) -- ({x:.3f},{-4 * h:.3f});\n"
    s += f"\\node[legG,anchor=north] at ({W / 2:.2f},{-4 * h - 0.06:.2f}) {{avancement et quantités de matière en mol}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_tableau"] = c_tableau()


# ====================================================================== montage : gaz recueilli sur l'eau
def montage_gaz(solide, leg_erlen, leg_gaz, gaz_haut=2.25):
    s = "\\begin{tikzpicture}\n"
    # erlenmeyer et liquide
    s += "\\fill[otNavy!10] (0.254,0.6) -- (0,0) -- (1.6,0) -- (1.346,0.6) -- cycle;\n"
    s += "\\draw[verre] (0.55,1.85) -- (0.55,1.3) -- (0,0) -- (1.6,0) -- (1.05,1.3) -- (1.05,1.85);\n"
    s += solide
    for x, y in ((0.7, 0.45), (0.9, 0.52), (0.8, 0.3)):
        s += f"\\draw[otNavy!70,line width=0.4pt] ({x},{y}) circle (0.035);\n"
    s += "\\fill[otInk!65] (0.5,1.75) rectangle (1.1,2.0);\n"
    # tube à dégagement
    s += "\\draw[otInk!55,line width=1.6pt] (0.8,1.9) -- (0.8,2.55) -- (3.35,2.55) -- (3.35,0.32) -- (3.95,0.32) -- (3.95,0.62);\n"
    # cuve à eau
    s += "\\fill[otNavy!10] (2.9,0) rectangle (5.0,1.1);\n"
    s += "\\draw[verre] (2.9,1.35) -- (2.9,0) -- (5.0,0) -- (5.0,1.35);\n"
    # éprouvette retournée
    s += f"\\fill[otNavy!10] (3.75,0.55) rectangle (4.15,{gaz_haut:.2f});\n"
    s += "\\draw[verre] (3.75,0.55) -- (3.75,3.0) arc[start angle=180,end angle=0,radius=0.2] -- (4.15,0.55);\n"
    for k in range(1, 9):
        y = 0.75 + 0.27 * k
        s += f"\\draw[otInk!55,line width=0.4pt] (3.75,{y:.2f}) -- (3.88,{y:.2f});\n"
    for x, y in ((3.95, 0.8), (3.92, 1.05), (3.98, 1.3)):
        s += f"\\draw[otNavy!70,line width=0.4pt] ({x},{y}) circle (0.035);\n"
    s += f"\\draw[otMuted,line width=0.4pt] (4.15,{(gaz_haut + 3.0) / 2:.2f}) -- (4.6,{(gaz_haut + 3.0) / 2 + 0.3:.2f});\n"
    s += f"\\node[leg,anchor=west] at (4.62,{(gaz_haut + 3.0) / 2 + 0.3:.2f}) {{{leg_gaz}}};\n"
    s += "\\node[legG,anchor=west,align=left] at (4.62,1.95) {éprouvette\\\\graduée};\n"
    s += "\\draw[otMuted,line width=0.4pt] (4.15,1.8) -- (4.58,1.95);\n"
    s += "\\node[legN,anchor=north] at (3.95,-0.08) {cuve à eau};\n"
    s += f"\\node[leg,anchor=north] at (0.8,-0.08) {{{leg_erlen}}};\n"
    return s + "\\end{tikzpicture}"


RUBAN = "\\fill[otInk!45] (0.45,0.06) rectangle (1.15,0.12);\n"
GRAINS = "".join(f"\\fill[otInk!45] ({x:.2f},0.04) rectangle ({x + 0.12:.2f},0.13);\n" for x in (0.4, 0.62, 0.84, 1.06))
FIGURES["c_gaz"] = montage_gaz(RUBAN, "magnésium dans\\\\l’acide chlorhydrique", "dihydrogène\\\\recueilli")
FIGURES["en4_gaz"] = montage_gaz(GRAINS, "zinc dans\\\\l’acide chlorhydrique", "gaz\\\\recueilli")


# ====================================================================== barres de masse (bilan)
def barres_masse(avant, apres, echelle, total, titre_avant="avant", titre_apres="après", x2=3.7, unite="g"):
    s = "\\begin{tikzpicture}\n"
    for x0, seg, titre in ((0, avant, titre_avant), (x2, apres, titre_apres)):
        y = 0
        for val, coul, txt in seg:
            hh = val * echelle
            s += f"\\filldraw[fill={coul},draw=white,line width=0.8pt] ({x0:.2f},{y:.3f}) rectangle ({x0 + 0.9:.2f},{y + hh:.3f});\n"
            s += f"\\node[leg,anchor=west,align=left] at ({x0 + 1.0:.2f},{y + hh / 2:.3f}) {{{txt}}};\n"
            y += hh
        s += f"\\node[legV,anchor=south] at ({x0 + 0.45:.2f},{y + 0.04:.3f}) {{{total}}};\n"
        s += f"\\node[legN,anchor=north] at ({x0 + 0.45:.2f},-0.06) {{{titre}}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (-0.15,0) -- ({x2 + 1.05:.2f},0);\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor"] = barres_masse(
    [(2.8, "otInk!45", r"fer : $2{,}8$ g"), (2.0, "yellow!70!orange", r"soufre : $2{,}0$ g")],
    [(4.41, "otInk!80", r"sulfure de fer : $4{,}41$ g"), (0.39, "yellow!70!orange", r"soufre restant : $0{,}39$ g")],
    0.55, r"$4{,}8$ g")

FIGURES["ex11_cor"] = barres_masse(
    [(54.0, "otInk!30", r"aluminium : $54{,}0$ g"), (200, "red!55!brown", r"oxyde de fer(III) :\\$200$ g")],
    [(111.6, "otInk!70", r"fer : $111{,}6$ g"), (102.0, "otInk!22", r"alumine : $102{,}0$ g"),
     (40.4, "red!55!brown", r"oxyde de fer(III)\\restant : $40{,}4$ g")],
    0.012, r"$254$ g", x2=4.5)


# ====================================================================== barres groupées (exercice 6)
def ex6_cor():
    esp = [(r"$\mathrm{C_2H_6O}$", 5.0, 2.2), (r"$\mathrm{O_2}$", 8.3, 0), (r"$\mathrm{CO_2}$", 0, 5.6), (r"$\mathrm{H_2O}$", 0, 8.3)]
    k = 0.3
    s = "\\begin{tikzpicture}\n"
    for i, (nom, vi, vf) in enumerate(esp):
        x = 1.9 * i
        for dx, v, coul in ((0, vi, "otNavy!30"), (0.62, vf, "otNavy")):
            if v > 0:
                s += f"\\fill[{coul}] ({x + dx:.2f},0) rectangle ({x + dx + 0.55:.2f},{v * k:.3f});\n"
            txt = f"${str(v).replace('.', '{,}')}$" if v > 0 else "$0$"
            s += f"\\node[leg,anchor=south] at ({x + dx + 0.275:.3f},{v * k + 0.02:.3f}) {{{txt}}};\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.585:.3f},-0.08) {{{nom}}};\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-0.2,0) -- (6.95,0);\n"
    s += "\\fill[otNavy!30] (0.0,3.35) rectangle (0.3,3.55);\n\\node[legG,anchor=west] at (0.35,3.45) {état initial};\n"
    s += "\\fill[otNavy] (2.6,3.35) rectangle (2.9,3.55);\n\\node[legG,anchor=west] at (2.95,3.45) {état final};\n"
    s += "\\node[legG,anchor=west] at (4.7,3.45) {(en $10^{-2}$ mol)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex6_cor"] = ex6_cor()


# ====================================================================== exercice 8 : pas de 1 mmol
def ex8_cor():
    corps = ""
    corps += r"\addplot[otNavy,line width=0.9pt,mark=*,mark size=1.8pt] coordinates {(0,12) (1,10) (2,8) (3,6) (4,4) (5,2) (6,0)};" "\n"
    corps += r"\addlegendentry{$\mathrm{Al}$ : $12 - 2x$}" "\n"
    corps += r"\addplot[otOrange!85!black,line width=0.9pt,mark=square*,mark size=1.7pt] coordinates {(0,17) (1,14) (2,11) (3,8) (4,5) (5,2)};" "\n"
    corps += r"\addlegendentry{$\mathrm{Cu^{2+}}$ : $17 - 3x$}" "\n"
    corps += r"\addplot[red!75!black,line width=0.9pt,dash pattern=on 3pt off 2pt,mark=square*,mark size=1.9pt] coordinates {(5,2) (6,-1)};" "\n"
    corps += r"\addlegendentry{$x = 6$ : $-1$, impossible}" "\n"
    corps += r"\draw[otInk,line width=1.0pt] (axis cs:0,0) -- (axis cs:7,0);" "\n"
    corps += f"\\draw[{LECT}] (axis cs:5.667,-3) -- (axis cs:5.667,9);\n"
    corps += r"\node[legV,anchor=south,fill=white,inner sep=1pt] at (axis cs:5.667,9) {$x_{\max} \approx 5{,}67$};" "\n"
    return tikz(axe(
        "width=6.6cm, height=4.8cm, xmin=0, xmax=7, ymin=-3, ymax=18, xtick={0,1,...,7}, ytick={-2,0,2,...,16}, axis x line*=bottom, "
        "minor y tick num=1, " + GRILLE +
        r"legend style={font=\otRegular\fontsize{9}{10.5}\selectfont, draw=otRule, fill=white, cells={anchor=west}, "
        r"at={(0.99,0.99)}, anchor=north east}, xlabel={$x$ (mmol)}, ylabel={$n$ (mmol)}", corps))


FIGURES["ex8_cor"] = ex8_cor()


# ====================================================================== exercice 10 : estérification
def ester(cor):
    corps = r"\addplot[otNavy,line width=1.3pt,domain=0:60,samples=80] {0.3333*(1-exp(-x/9))};" "\n"
    if cor:
        corps += r"\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 4pt off 2.5pt] (axis cs:0,0.5) -- (axis cs:60,0.5);" "\n"
        corps += r"\node[legO,anchor=south east,fill=white,inner sep=1pt] at (axis cs:59,0.505) {$x_{\max} = 0{,}50$ mol (si totale)};" "\n"
        corps += f"\\draw[{LECT}] (axis cs:0,0.3333) -- (axis cs:60,0.3333);\n"
        corps += r"\node[legV,anchor=north east,fill=white,inner sep=1pt] at (axis cs:59,0.32) {palier : $x_{\mathrm{f}} \approx 0{,}33$ mol};" "\n"
    return tikz(axe(
        "width=7.0cm, height=4.6cm, xmin=0, xmax=60, ymin=0, ymax=0.56, xtick={0,10,...,60}, ytick={0,0.1,...,0.5}, "
        "minor x tick num=1, minor y tick num=4, " + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, xlabel={$t$ (min)}, ylabel={$n$(ester) (mol)}", corps))


FIGURES["en10_courbe"] = ester(False)
FIGURES["ex10_cor"] = ester(True)


# ====================================================================== exercice 3 : chauffage fer + soufre
FIGURES["en3_chauffage"] = r"""\begin{tikzpicture}
\fill[otInk!40] (0.0,1.25) -- (0.0,1.0) arc[start angle=180,end angle=360,radius=0.22] -- (0.44,1.25) -- cycle;
\foreach \x/\y in {0.08/1.05,0.2/1.15,0.32/1.08,0.14/0.92,0.28/0.95,0.36/1.18} {\fill[yellow!80!orange] (\x,\y) circle (0.035);}
\draw[verre] (0,3.1) -- (0,1.0) arc[start angle=180,end angle=360,radius=0.22] -- (0.44,3.1);
\fill[brown!55] (-0.12,2.35) rectangle (0.56,2.6);
\fill[brown!55] (0.56,2.4) rectangle (2.2,2.55);
\fill[orange!85!yellow] (0.22,0.62) .. controls (0.0,0.35) and (0.05,0.05) .. (0.22,-0.15) .. controls (0.39,0.05) and (0.44,0.35) .. (0.22,0.62);
\fill[yellow!70] (0.22,0.35) .. controls (0.12,0.2) and (0.14,0.0) .. (0.22,-0.1) .. controls (0.3,0.0) and (0.32,0.2) .. (0.22,0.35);
\fill[otInk!55] (0.02,-0.15) rectangle (0.42,-1.0);
\fill[otInk!70] (-0.35,-1.0) rectangle (0.79,-1.15);
\draw[otMuted,line width=0.4pt] (0.44,1.1) -- (1.1,1.35);
\node[leg,anchor=west,align=left] at (1.12,1.35) {mélange de poudre de fer\\et de fleur de soufre};
\node[legG,anchor=west] at (2.25,2.47) {pince en bois};
\draw[otMuted,line width=0.4pt] (0.42,-0.55) -- (1.1,-0.55);
\node[legG,anchor=west] at (1.12,-0.55) {bec Bunsen};
\end{tikzpicture}"""


# ====================================================================== exercice 5 : mélange
def en5():
    def bech(x, l, H, h, coul):
        return (f"\\fill[{coul}] ({x:.2f},0) rectangle ({x + l:.2f},{h:.2f});\n"
                f"\\draw[verre] ({x:.2f},{H:.2f}) -- ({x:.2f},0) -- ({x + l:.2f},0) -- ({x + l:.2f},{H:.2f});\n")
    s = "\\begin{tikzpicture}\n"
    s += bech(0, 1.1, 1.4, 0.9, "otNavy!6")
    s += "\\node[leg,anchor=north] at (0.55,-0.08) {$V_1 = 20{,}0$ mL\\\\de nitrate\\\\d’argent};\n"
    s += "\\node[leg] at (1.85,0.6) {$+$};\n"
    s += bech(2.6, 1.1, 1.4, 0.5, "otNavy!6")
    s += "\\node[leg,anchor=north] at (3.15,-0.08) {$V_2 = 10{,}0$ mL\\\\de chlorure\\\\de sodium};\n"
    s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (4.1,0.6) -- (4.9,0.6);\n"
    s += bech(5.3, 1.3, 1.6, 1.25, "otNavy!6")
    s += "\\fill[otInk!12] (5.3,0) rectangle (6.6,0.22);\n"
    s += "".join(f"\\fill[white] ({x:.2f},{y:.2f}) circle (0.04);\n\\draw[otInk!35,line width=0.3pt] ({x:.2f},{y:.2f}) circle (0.04);\n"
                 for x, y in ((5.5, 0.5), (5.8, 0.75), (6.15, 0.45), (6.4, 0.8), (5.7, 1.0), (6.25, 1.05), (5.95, 0.32)))
    s += "\\node[leg,anchor=north] at (5.95,-0.08) {précipité blanc\\\\de chlorure\\\\d’argent};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_melange"] = en5()


# ====================================================================== exercice 9 : airbag
FIGURES["en9_airbag"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (2.6,1.3) ellipse (1.9 and 1.15);
\draw[otNavy,line width=0.9pt] (2.6,1.3) ellipse (1.9 and 1.15);
\node[legN] at (2.75,1.55) {coussin gonflé};
\node[legN] at (2.75,1.1) {de diazote $\mathrm{N_2}$};
\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (0,0.75) rectangle (0.75,1.85);
\draw[otOrange!85!black,line width=1.0pt] (0.2,1.45) -- (0.38,1.25) -- (0.3,1.2) -- (0.5,0.98);
\draw[otMuted,line width=0.4pt] (0,1.85) -- (-0.3,2.35);
\node[leg,anchor=south,align=center] at (-0.3,2.37) {boîtier : $\mathrm{NaN_3}$ et $\mathrm{KNO_3}$};
\draw[otMuted,line width=0.4pt] (0.48,1.0) -- (-0.1,0.25);
\node[legO,anchor=north] at (-0.1,0.23) {étincelle};
\end{tikzpicture}"""


# ====================================================================== exercice 11 : soudure des rails
FIGURES["en11_rails"] = r"""\begin{tikzpicture}
\filldraw[fill=otInk!35,draw=otInk!75,line width=0.6pt] (-0.2,0) rectangle (2.2,0.9);
\filldraw[fill=otInk!35,draw=otInk!75,line width=0.6pt] (2.8,0) rectangle (5.2,0.9);
\filldraw[fill=otInk!12,draw=otInk!60,line width=0.6pt] (2.05,-0.25) rectangle (2.95,1.15);
\fill[orange!90!yellow] (2.2,0) rectangle (2.8,0.75);
\fill[orange!90!yellow] (2.42,0.75) rectangle (2.58,1.98);
\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt] (1.6,3.2) -- (3.4,3.2) -- (2.62,1.95) -- (2.38,1.95) -- cycle;
\fill[red!55!brown] (1.85,3.05) -- (3.15,3.05) -- (2.7,2.35) -- (2.3,2.35) -- cycle;
\draw[otMuted,line width=0.4pt] (3.25,2.9) -- (3.75,3.05);
\node[leg,anchor=west,align=left] at (3.77,3.05) {creuset : aluminium\\+ oxyde de fer(III)};
\draw[otMuted,line width=0.4pt] (2.58,1.4) -- (3.75,1.65);
\node[legO,anchor=west] at (3.77,1.65) {fer liquide};
\node[legG,anchor=north] at (0.9,-0.06) {rail};
\node[legG,anchor=north] at (4.1,-0.06) {rail};
\node[legG,anchor=north] at (2.5,-0.3) {moule};
\end{tikzpicture}"""


# ====================================================================== exercice 12 : balance
FIGURES["en12_balance"] = r"""\begin{tikzpicture}
\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt] (-0.4,-0.6) rectangle (2.6,0);
\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (0.1,0) rectangle (2.1,0.1);
\filldraw[fill=otGreen!15,draw=otInk!70,line width=0.6pt] (0.1,-0.52) rectangle (2.1,-0.12);
\node[leg] at (1.1,-0.33) {\texttt{m = ... g}};
\fill[otNavy!10] (0.45,0.1) rectangle (1.75,0.95);
\draw[verre] (0.45,1.6) -- (0.45,0.1) -- (1.75,0.1) -- (1.75,1.6);
\fill[white] (0.85,0.12) rectangle (1.35,0.3);
\draw[otInk!60,line width=0.5pt] (0.85,0.12) rectangle (1.35,0.3);
\foreach \x/\y in {0.9/0.45,1.1/0.6,1.3/0.42,1.0/0.8,1.22/0.85} {\draw[otNavy!70,line width=0.4pt] (\x,\y) circle (0.04);}
\draw[otMuted,line width=0.4pt] (1.35,0.22) -- (2.25,0.55);
\node[leg,anchor=west] at (2.27,0.55) {comprimé de $\mathrm{CaCO_3}$};
\draw[otMuted,line width=0.4pt] (1.75,1.1) -- (2.25,1.3);
\node[leg,anchor=west,align=left] at (2.27,1.3) {$20{,}0$ mL d’acide\\chlorhydrique};
\node[legG,anchor=north] at (1.1,-0.66) {balance};
\end{tikzpicture}"""
