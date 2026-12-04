# -*- coding: utf-8 -*-
r"""Figures du quiz « Variables aléatoires réelles » (mathématiques Première, notion 161).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Diagrammes en bâtons en pgfplots (même style que le cours), arbre pondéré à coordonnées calculées, roue de
kermesse à 10 secteurs identiques (angles calculés), simulation à graine fixe. Énoncés en bleu marine sans
réponse ; corrigés en vert ; explications sous la figure. Valeurs relues par verif_quiz.py (POINTS).
"""
import math
import random

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  lab/.style={inner sep=2pt,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  courbe/.style={otNavy,line width=0.9pt},
  branche/.style={otNavy!65,line width=0.8pt,line cap=round},
  evt/.style={font=\normalsize,text=otNavy,inner sep=2.4pt},
}
\pgfplotsset{otLoi/.style={
  axis lines=left,
  axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, major tick length=3pt, tick align=outside,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  xticklabel style={yshift=-1pt},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted,xshift=2pt},
  every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted,yshift=4pt},
  scale only axis, clip=false, ymin=0,
  /pgf/number format/use comma, /pgf/number format/1000 sep={\,},
}}
"""
FIGURES = {}
POINTS = {}


def f(v):
    s = f"{v:.4f}"
    return "0.0000" if s == "-0.0000" else s


def tex(v):
    """Nombre décimal à la française pour LaTeX : 0.35 → 0{,}35 ; -4 → -4."""
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def notes(x, y, lignes, pas=0.55):
    """Lignes d'explication (départ en coordonnées de la figure, décalage vertical en cm)."""
    return "".join(f"\\node[{st},anchor=north west,align=left,yshift={-pas * i:.2f}cm] at ({f(x)},{f(y)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def notes_ax(lignes, pas=0.55, dy=0.18):
    """Lignes d'explication sous un axe pgfplots nommé ax."""
    return "".join(f"\\node[{st},anchor=north west,align=left] at ([yshift={-dy - pas * i:.2f}cm]ax.outer south west) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


# ====================================================================== diagrammes en bâtons
def dollars(t):
    return f"${t}$" if t else ""


def loi(barres, xmin, xmax, ymax, xticks, yticks, extra="", largeur=6.6, hauteur=3.6, xlabel="x_i", ylabel="P(X = x_i)",
        etiq=True, grille=False, nom="ax", decal=None, epaisseur="8pt"):
    """barres : [(x, p, couleur, couleur du texte ou None)] ; yticks : [(valeur, texte)]."""
    yt = ",".join(f"{v:.6f}" for v, _ in yticks)
    ytl = ",".join("{$" + t + "$}" for _, t in yticks)
    xt = ",".join(str(x) for x in xticks)
    opt = f"name={nom}, " + (f"at={{({decal})}}, " if decal else "")
    g = ", ymajorgrids, grid style={otMuted!30, line width=0.4pt}" if grille else ""
    yy = f"ytick={{{yt}}}, yticklabels={{{ytl}}}" if yticks else "ytick=\\empty"
    s = (f"\\begin{{axis}}[otLoi, {opt}width={largeur}cm, height={hauteur}cm, xmin={xmin}, xmax={xmax}, ymax={ymax},\n"
         f"  xtick={{{xt}}}, {yy}{g},\n"
         f"  xlabel={{{dollars(xlabel)}}}, ylabel={{{dollars(ylabel)}}}]\n")
    for x, p, col, tcol in barres:
        s += f"\\addplot[ycomb, line width={epaisseur}, {col}] coordinates {{({x},{p:.6f})}};\n"
        if etiq and tcol:
            s += (f"\\node[anchor=south, font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont, text={tcol}, inner sep=1.5pt, yshift=1pt]"
                  f" at (axis cs:{x},{p:.6f}) {{${tex(p)}$}};\n")
    s += extra + "\\end{axis}\n"
    return s


def ligneE(x, h, txt, anc="south", st="legV", y0=0):
    """Trait pointillé vertical d'une espérance (de y0 à h), avec son étiquette au sommet."""
    return (f"\\draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:{x},{y0}) -- (axis cs:{x},{h});\n"
            f"\\node[{st}, anchor={anc}, inner sep=1.5pt] at (axis cs:{x},{h}) {{{txt}}};\n")


def fleche_sigma(a, b, h, txt, col="otGreenDark", st="legV", droite=False):
    """Double flèche horizontale de a à b à la hauteur h (espérance ± écart type) ; étiquette au-dessus du milieu,
    ou à droite de la flèche (droite=True) quand le trait de l'espérance passe par le milieu."""
    s = f"\\draw[{col}, line width=0.9pt, {{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (axis cs:{a},{h}) -- (axis cs:{b},{h});\n"
    if droite:
        return s + f"\\node[{st}, anchor=west, xshift=2pt] at (axis cs:{b},{h}) {{{txt}}};\n"
    return s + f"\\node[{st}, anchor=south, yshift=1pt] at (axis cs:{(a + b) / 2},{h}) {{{txt}}};\n"


def tikz(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


Y05 = [(0.1, "0{,}1"), (0.2, "0{,}2"), (0.3, "0{,}3"), (0.4, "0{,}4"), (0.5, "0{,}5")]
NAV, VER, ORA = "otNavy!60", "otGreenDark!80", "otOrange!75"


# ====================================================================== quiz 1 : variable aléatoire et loi
def a1_corrige():
    s = r"\begin{tikzpicture}[x=0.8cm,y=1cm]" + "\n"
    s += r"\draw[axe] (-1.6,0) -- (7.4,0);" + "\n"
    for k in range(-1, 8):
        s += f"\\draw[otMuted,line width=0.5pt] ({k},0.08) -- ({k},-0.08);\n\\node[legG,anchor=north] at ({k},-0.12) {{${k}$}};\n"
    s += r"\node[legG,anchor=west] at (7.45,0) {gain (€)};" + "\n"
    s += r"\draw[otGreenDark,line width=2.4pt] (-1.5,0.5) -- (3,0.5);" + "\n" + r"\fill[otGreenDark] (3,0.5) circle (3pt);" + "\n"
    s += r"\node[legV,anchor=south] at (0.75,0.62) {$\{X \leqslant 3\}$};" + "\n"
    s += r"\draw[otOrange!85!black,line width=2.4pt,dash pattern=on 6pt off 3pt] (3,1.25) -- (7.3,1.25);" + "\n"
    s += r"\fill[otOrange!85!black] (3,1.25) circle (3pt);" + "\n"
    s += r"\node[legO,anchor=south] at (5.15,1.37) {$\{X \geqslant 3\}$};" + "\n"
    s += notes(-1.6, -0.75, [(r"« au plus $3$ € » : $3$ € ou moins, soit $\{X \leqslant 3\}$", "legV"),
                             (r"« au moins $3$ € » : $3$ € ou plus, soit $\{X \geqslant 3\}$", "legO")])
    return s + r"\end{tikzpicture}"


def a2_corrige():
    b = [(-3, 0.15, NAV, "otInk"), (0, 0.4, NAV, "otInk"), (2, 0.35, VER, "otGreenDark"), (6, 0.1, NAV, "otInk")]
    s = loi(b, -4, 7, 0.52, list(range(-3, 7)), Y05[:4])
    s += notes_ax([(r"$0{,}15 + 0{,}4 + p + 0{,}1 = 1$", "legV"), (r"$p = 1 - 0{,}65 = 0{,}35$", "legV")])
    POINTS["a2"] = {"somme": sum(p for _, p, _, _ in b)}
    return tikz(s)


def arbre_pieces(cor):
    """Deux lancers d'une pièce truquée : P(pile) = 0,6. Coordonnées fixées, probabilités hors des branches."""
    L, y1, y2 = 2.2, 1.15, (1.75, 0.6, -0.6, -1.75)
    s = r"\begin{tikzpicture}[x=1cm,y=1cm]" + "\n\\coordinate (r) at (0,0);\n"
    feuilles = []
    for i, (e1, p1) in enumerate((("P", 0.6), ("F", 0.4))):
        Y1 = y1 if i == 0 else -y1
        s += f"\\node[evt] (n{i}) at ({L},{Y1}) {{${e1}$}};\n\\draw[branche] (r) -- (n{i}.west);\n"
        anc = "south east" if Y1 > 0 else "north east"
        s += f"\\path (r) -- (n{i}.west) node[lab,pos=0.5,anchor={anc}] {{${tex(p1)}$}};\n"
        for j, (e2, p2) in enumerate((("P", 0.6), ("F", 0.4))):
            Y2 = y2[2 * i + j]
            nm = f"m{i}{j}"
            s += f"\\node[evt] ({nm}) at ({2 * L},{Y2}) {{${e2}$}};\n\\draw[branche] (n{i}.east) -- ({nm}.west);\n"
            anc = "south east" if Y2 > Y1 else "north east"
            s += f"\\path (n{i}.east) -- ({nm}.west) node[lab,pos=0.5,anchor={anc}] {{${tex(p2)}$}};\n"
            feuilles.append((nm, e1 + e2, p1 * p2))
    s += r"\fill[otNavy] (r) circle (1.9pt);" + "\n"
    if cor:
        for nm, iss, pr in feuilles:
            X = iss.count("P")
            st = "legV" if X == 1 else "leg"
            s += f"\\node[{st},anchor=west] at ([xshift=4pt]{nm}.east) {{${iss}$ \\quad $X = {X}$ \\quad ${tex(pr)}$}};\n"
        s += notes(0, -2.35, [(r"$P(X = 1) = P(PF) + P(FP)$", "legV"),
                              (r"$= 0{,}6 \times 0{,}4 + 0{,}4 \times 0{,}6 = 0{,}48$", "legV")])
        POINTS["a3"] = {"X1": sum(pr for _, iss, pr in feuilles if iss.count("P") == 1)}
    return s + r"\end{tikzpicture}"


A5 = [(1, 0.1), (2, 0.3), (3, 0.25), (4, 0.2), (5, 0.15)]
Y005 = [(0.05 * k, tex(0.05 * k)) for k in range(1, 8)]


def a5_fig(cor):
    b = [(x, p, VER if cor else NAV, "otGreenDark" if cor else None) for x, p in A5]
    s = loi(b, 0, 6, 0.37, [1, 2, 3, 4, 5], Y005, grille=True, etiq=cor, hauteur=3.9)
    if cor:
        s += notes_ax([(r"$P(X \leqslant 2) = 0{,}1 + 0{,}3 = 0{,}4$", "legV"),
                       (r"$P(X > 3) = P(X \geqslant 4) = 0{,}2 + 0{,}15 = 0{,}35$", "legV"),
                       (r"valeur la plus probable : $2$", "legV")])
    POINTS["a5"] = {"somme": sum(p for _, p in A5)}
    return tikz(s)


# ====================================================================== quiz 2 : espérance, variance
def b1_corrige():
    b = [(-10, 0.75, NAV, "otInk"), (30, 0.25, NAV, "otInk")]
    ex = ligneE(0, 0.98, r"$E(X) = 0$")
    ex += (r"\draw[otOrange!85!black, line width=0.9pt, dash pattern=on 2pt off 2pt] (axis cs:10,0) -- (axis cs:10,0.45);" + "\n"
           r"\node[legO, anchor=south west, inner sep=1.5pt] at (axis cs:10,0.45) {$10$ : moyenne des deux valeurs};" + "\n")
    s = loi(b, -14, 34, 1.12, [-10, 0, 10, 20, 30], [(0.25, "0{,}25"), (0.5, "0{,}5"), (0.75, "0{,}75"), (1, "1")], ex,
            largeur=6.0)
    s += notes_ax([(r"$E(X) = 0{,}75 \times (-10) + 0{,}25 \times 30 = -7{,}5 + 7{,}5 = 0$", "legV"),
                   (r"la valeur la plus probable, $-10$, « pèse » trois fois plus", "legV")])
    return tikz(s)


def b2_corrige():
    b = [(-2, 0.5, NAV, "otInk"), (3, 0.3, NAV, "otInk"), (8, 0.2, NAV, "otInk")]
    s = loi(b, -3, 9, 0.7, list(range(-2, 9)), Y05[:5], ligneE(1.5, 0.6, r"$E(X) = 1{,}5$"))
    s += notes_ax([(r"$E(X) = 0{,}5 \times (-2) + 0{,}3 \times 3 + 0{,}2 \times 8$", "legV"),
                   (r"$= -1 + 0{,}9 + 1{,}6 = 1{,}5$", "legV")])
    return tikz(s)


def b3_corrige():
    sg = math.sqrt(2)
    b = [(0, 0.25, NAV, "otInk"), (2, 0.5, NAV, "otInk"), (4, 0.25, NAV, "otInk")]
    ex = ligneE(2, 0.95, r"$E(X) = 2$", y0=0.66) + fleche_sigma(2 - sg, 2 + sg, 0.72, r"$\sigma(X) = \sqrt{2}$", droite=True)
    s = loi(b, -1, 5, 1.1, [0, 1, 2, 3, 4], Y05[:5], ex, largeur=5.2)
    s += notes_ax([(r"$E(X^2) = 0{,}25 \times 0 + 0{,}5 \times 4 + 0{,}25 \times 16 = 6$", "legV"),
                   (r"$V(X) = 6 - 2^2 = 2$ et $\sigma(X) = \sqrt{2} \approx 1{,}41$", "legV")])
    POINTS["b3"] = {"E": 2, "E2": 0.25 * 0 + 0.5 * 4 + 0.25 * 16}
    return tikz(s)


def b5_fig(cor):
    """Deux jeux de même espérance 0 : R = 3S (valeurs -3 ou 9, -1 ou 3, probabilités 3/4 et 1/4), sur la même échelle."""
    s = ""
    for k, (nom, a, c) in enumerate((("R", -3, 9), ("S", -1, 3))):
        ex = ""
        for xv, (num, pv) in ((a, ("3", 0.75)), (c, ("1", 0.25))):
            ex += (f"\\node[anchor=south, font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont, text=otInk, inner sep=1.5pt, yshift=1pt]"
                   f" at (axis cs:{xv},{pv}) {{$\\tfrac{{{num}}}{{4}}$}};\n")
        ex += f"\\node[legN, anchor=north east] at (axis cs:10.4,{1.72 if cor else 1.0}) {{Jeu ${nom}$}};\n"
        if cor:
            sg = 3 * math.sqrt(3) if nom == "R" else math.sqrt(3)
            ex += ligneE(0, 1.52, r"$E = 0$")
            ex += fleche_sigma(-sg, sg, 1.25, r"$\sigma = 3\sqrt{3}$" if nom == "R" else r"$\sigma = \sqrt{3}$", droite=True)
        b = [(a, 0.75, NAV, None), (c, 0.25, NAV, None)]
        s += loi(b, -6, 10.5, 1.8 if cor else 1.06, [a, c], [], ex, largeur=6.4, hauteur=3.2 if cor else 2.3,
                 xlabel="x_i", ylabel=f"P({nom} = x_i)", etiq=False, nom="axR" if nom == "R" else "ax",
                 decal=f"0cm,{-(4.5 if cor else 3.6) * k}cm", epaisseur="7pt")
    if cor:
        s += notes_ax([(r"$E(R) = E(S) = 0$ : les deux jeux sont équitables", "legV"),
                       (r"$R = 3S$ : $\sigma(R) = 3\,\sigma(S)$ mais $V(R) = 9\,V(S) = 27$", "legV")])
    return tikz(s)


# ====================================================================== quiz 3 : transformation affine, simulation
def c1_corrige():
    s = ""
    for k, (nom, a, c, col) in enumerate((("X", 0, 6, NAV), ("X + 5", 5, 11, VER))):
        ex = fleche_sigma(a, c, 0.68, r"$\sigma = 3$")
        ex += f"\\node[{'legN' if k == 0 else 'legV'}, anchor=west] at (axis cs:12.3,0.3) {{${nom}$}};\n"
        b = [(a, 0.5, col, None), (c, 0.5, col, None)]
        s += loi(b, -1, 12, 0.92, list(range(0, 12)), [(0.5, "0{,}5")], ex, largeur=5.8, hauteur=2.2,
                 xlabel="", ylabel="", nom=f"ax{k}", decal=f"0cm,{-3.2 * k}cm")
    s += notes(-0.4, -4.0, [(r"exemple : $X$ vaut $0$ ou $6$, chacun avec la probabilité $\tfrac{1}{2}$", "legG"),
                            (r"$V(X + 5) = V(X) = 9$ :", "legV"),
                            (r"décaler les valeurs ne change pas leur dispersion", "legV")])
    return tikz(s)


def c3_corrige():
    s = r"\begin{tikzpicture}[x=1cm,y=1cm]" + "\n"
    boite = r"draw=otGreenDark,line width=0.8pt,rounded corners=2pt,minimum width=1.25cm,minimum height=0.62cm,inner sep=2pt"
    lignes = [("E", (r"$-0{,}5$", r"$-1{,}5$", r"$-0{,}5$"), (r"$\times 3$", r"$+ 1$")),
              (r"\sigma", (r"$2$", r"$6$", r"$6$"), (r"$\times |3|$", r"$+ 1$"))]
    for i, (nom, vals, ops) in enumerate(lignes):
        y = -1.25 * i
        s += f"\\node[legV,anchor=east] at (-0.1,{y}) {{${nom}$ :}};\n"
        xs = (0.75, 3.65, 6.55)
        for j, v in enumerate(vals):
            s += f"\\node[leg,text=otGreenDark,{boite}] (b{i}{j}) at ({xs[j]},{y}) {{{v}}};\n"
        for j, o in enumerate(ops):
            s += f"\\draw[otGreenDark,line width=0.9pt,-{{Stealth[length=2.2mm]}}] (b{i}{j}.east) -- (b{i}{j + 1}.west) node[legV,midway,anchor=south,yshift=2pt] {{{o}}};\n"
    s += notes(-0.9, -2.0, [(r"$E(3X + 1) = 3 \times (-0{,}5) + 1 = -0{,}5$", "legV"),
                            (r"$\sigma(3X + 1) = 3 \times 2 = 6$ : le bonus $+ 1$ ne change pas $\sigma$", "legV")])
    return s + r"\end{tikzpicture}"


def simulation_c4():
    """Moyenne observée après n parties du jeu « 7 € si randint(1, 5) == 1, sinon −1 € » (graine choisie
    pour que la courbe reste lisible entre −1 et 2,2 dès n = 10)."""
    for graine in range(1, 500):
        r = random.Random(graine)
        s, moy = 0, []
        for n in range(1, 2001):
            s += 7 if r.randint(1, 5) == 1 else -1
            moy.append(s / n)
        if all(-0.95 < m < 2.15 for m in moy[9:]) and abs(moy[-1] - 0.6) < 0.06:
            return graine, moy
    raise RuntimeError("aucune graine")


def c4_corrige():
    graine, moy = simulation_c4()
    pts = [(n, moy[n - 1]) for n in list(range(10, 200)) + list(range(200, 2001, 5))]
    coords = " ".join(f"({n},{m:.4f})" for n, m in pts)
    s = (r"\begin{axis}[otLoi, name=ax, axis x line=bottom, axis y line=left, width=5.4cm, height=3.9cm, xmin=0, xmax=2100, ymin=-1, ymax=2.2,"
         r" xtick={500,1000,1500,2000}, xticklabels={{$500$},{$1\,000$},{$1\,500$},{$2\,000$}},"
         r" ytick={-1,0,1,2}, yticklabels={{$-1$},{$0$},{$1$},{$2$}}, xlabel={$n$}, ylabel={moyenne observée (€)},"
         r" every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted,xshift=2pt}]" + "\n")
    s += r"\draw[otMuted!60, line width=0.5pt] (axis cs:0,0) -- (axis cs:2100,0);" + "\n"
    s += r"\draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,0.6) -- (axis cs:2100,0.6);" + "\n"
    s += f"\\addplot[courbe] coordinates {{{coords}}};\n"
    s += r"\node[legV, anchor=west] at (axis cs:2130,0.6) {$E = 0{,}6$};" + "\n\\end{axis}\n"
    s += notes_ax([(r"$E = \tfrac{1}{5} \times 7 + \tfrac{4}{5} \times (-1) = 1{,}4 - 0{,}8 = 0{,}6$", "legV"),
                   (r"$2\,000$ parties simulées : la moyenne se rapproche de $0{,}6$", "legG")])
    POINTS["c4"] = {"graine": graine, "finale": moy[-1]}
    return tikz(s)


def c5_corrige():
    s = r"\begin{tikzpicture}[x=2.5cm,y=1cm]" + "\n"
    s += r"\draw[axe] (0.35,0) -- (3.6,0);" + "\n"
    for v, t in ((0.5, "0{,}5"), (1, "1"), (1.5, "1{,}5"), (2, "2"), (2.5, "2{,}5"), (3, "3"), (3.5, "3{,}5")):
        s += f"\\draw[otMuted,line width=0.5pt] ({v},0.08) -- ({v},-0.08);\n\\node[legG,anchor=north] at ({v},-0.12) {{${t}$}};\n"
    s += r"\draw[otNavy,line width=2.4pt] (1,0.55) -- (3,0.55);" + "\n"
    s += r"\draw[otNavy,line width=1pt] (1,0.4) -- (1,0.7) (3,0.4) -- (3,0.7);" + "\n"
    s += r"\node[legN,anchor=south] at (2,0.72) {$n = 100$ : $[1\,;3]$};" + "\n"
    s += r"\draw[otGreenDark,line width=2.4pt] (1.5,1.55) -- (2.5,1.55);" + "\n"
    s += r"\draw[otGreenDark,line width=1pt] (1.5,1.4) -- (1.5,1.7) (2.5,1.4) -- (2.5,1.7);" + "\n"
    s += r"\node[legV,anchor=south] at (2,1.72) {$n = 400$ : $[1{,}5\,;2{,}5]$};" + "\n"
    s += r"\fill[otNavy] (2,0.55) circle (2.6pt);" + "\n" + r"\fill[otGreenDark] (2,1.55) circle (2.6pt);" + "\n"
    s += r"\node[legV,anchor=north] at (2,-0.5) {$\mu = 2$ : centre des deux intervalles};" + "\n"
    s += notes(0.35, -1.0, [(r"$n = 100$ : $\dfrac{2\sigma}{\sqrt{n}} = \dfrac{10}{10} = 1$ ; $n = 400$ : $\dfrac{10}{20} = 0{,}5$", "legV"),
                            (r"$n$ multiplié par $4$ : écart divisé par $2$", "legV")], pas=0.75)
    return s + r"\end{tikzpicture}"


# ====================================================================== épreuve : la roue de la kermesse
SECTEURS = [20, 0, 0, 5, 0, 0, 0, 5, 0, 0]
MISE = 4
R_ROUE = 2.3


def roue(texte, remplissage, notes_txt=None, legende=True):
    """Roue à 10 secteurs identiques de 36° ; le secteur 0 est centré sous le repère (en haut)."""
    s = r"\begin{tikzpicture}[x=1cm,y=1cm]" + "\n"
    for k, v in enumerate(SECTEURS):
        a0, a1 = 108 - 36 * k, 72 - 36 * k
        s += (f"\\fill[{remplissage(v)}] (0,0) -- ({f(R_ROUE * math.cos(math.radians(a0)))},{f(R_ROUE * math.sin(math.radians(a0)))})"
              f" arc[start angle={a0}, end angle={a1}, radius={R_ROUE}] -- cycle;\n")
    for k in range(10):
        a = math.radians(108 - 36 * k)
        s += f"\\draw[otNavy,line width=0.7pt] (0,0) -- ({f(R_ROUE * math.cos(a))},{f(R_ROUE * math.sin(a))});\n"
    s += f"\\draw[otNavy,line width=1.1pt] (0,0) circle ({R_ROUE});\n"
    for k, v in enumerate(SECTEURS):
        a = math.radians(90 - 36 * k)
        s += f"\\node[{texte(v)[1]}] at ({f(1.58 * math.cos(a))},{f(1.58 * math.sin(a))}) {{{texte(v)[0]}}};\n"
    s += r"\fill[otNavy] (0,0) circle (3pt);" + "\n"
    s += f"\\fill[otInk] (-0.2,{R_ROUE + 0.5}) -- (0.2,{R_ROUE + 0.5}) -- (0,{R_ROUE + 0.06}) -- cycle;\n"
    if legende:
        s += f"\\node[legG,anchor=west] at (0.32,{R_ROUE + 0.32}) {{repère}};\n"
    if notes_txt:
        s += notes(-R_ROUE - 0.4, -R_ROUE - 0.3, notes_txt)
    return s + r"\end{tikzpicture}"


def _fond(v):
    return {20: "otOrange!55", 5: "otOrange!22", 0: "otNavy!6"}[v]


def ex_enonce():
    return roue(lambda v: (f"${v}$~€", "legN" if v == 0 else "leg"), _fond,
                [(r"$10$ secteurs identiques ; mise : $4$ €", "legN")])


def x1_corrige():
    return roue(lambda v: (f"${v - MISE}$", "legV"), _fond,
                [(r"$20$ € : $N = 20 - 4 = 16$ ; $5$ € : $N = 1$ ; $0$ € : $N = -4$", "legV")])


def x2_corrige():
    return roue(lambda v: (f"${v}$~€", "leg"), lambda v: "otGreenDark!28" if v > MISE else "white",
                [(r"$N \geqslant 1$ pour $3$ secteurs sur $10$ : $P(N \geqslant 1) = 0{,}3$", "legV")])


LOI_N = [(-4, 0.7), (1, 0.2), (16, 0.1)]
YN = [(0.2, "0{,}2"), (0.4, "0{,}4"), (0.6, "0{,}6"), (0.8, "0{,}8")]


def x3_corrige():
    b = [(x, p, NAV, "otInk") for x, p in LOI_N]
    s = loi(b, -6, 18, 1.1, [-4, -1, 1, 4, 8, 12, 16], YN, ligneE(-1, 0.96, r"$E(N) = -1$", anc="south"),
            xlabel="n_i", ylabel="P(N = n_i)")
    s += notes_ax([(r"$E(N) = 0{,}7 \times (-4) + 0{,}2 \times 1 + 0{,}1 \times 16$", "legV"),
                   (r"$= -2{,}8 + 0{,}2 + 1{,}6 = -1$", "legV")])
    return tikz(s)


def x5_corrige():
    b = [(x, p, NAV, "otInk") for x, p in LOI_N]
    ex = ligneE(-1, 1.2, r"$E(N) = -1$") + fleche_sigma(-7, 5, 0.98, r"$\sigma(N) = 6$", droite=True)
    s = loi(b, -8, 18, 1.35,[-7, -4, -1, 1, 5, 8, 12, 16], YN, ex, xlabel="n_i", ylabel="P(N = n_i)")
    s += notes_ax([(r"$E(N^2) = 0{,}7 \times 16 + 0{,}2 \times 1 + 0{,}1 \times 256 = 37$", "legV"),
                   (r"$V(N) = 37 - (-1)^2 = 36$ et $\sigma(N) = 6$", "legV")])
    POINTS["x5"] = {"E2": sum(p * x * x for x, p in LOI_N), "E": sum(p * x for x, p in LOI_N)}
    return tikz(s)


def x6_corrige():
    s = r"\begin{tikzpicture}[x=0.9cm,y=0.75cm]" + "\n"
    for k in range(-3, 4):
        s += f"\\draw[otMuted!30,line width=0.4pt] (0,{k}) -- (6.3,{k});\n"
    s += r"\draw[axe] (0,0) -- (6.6,0);" + "\n" + r"\draw[axe] (0,-3.3) -- (0,3.6);" + "\n"
    for k in range(1, 7):
        s += f"\\draw[otMuted,line width=0.5pt] ({k},0.08) -- ({k},-0.08);\n\\node[legG,anchor=north] at ({k},-0.1) {{${k}$}};\n"
    for k in (-3, -2, -1, 1, 2, 3):
        s += f"\\node[legG,anchor=east] at (-0.08,{k}) {{${k}$}};\n"
    s += r"\node[legG,anchor=north east] at (-0.05,-0.05) {$0$};" + "\n"
    s += r"\node[legG,anchor=west] at (6.65,0) {$m$ (€)};" + "\n" + r"\node[legG,anchor=south] at (0,3.65) {$E(N)$ (€)};" + "\n"
    s += r"\draw[otGreenDark,line width=1.2pt] (0,3) -- (6,-3);" + "\n"
    s += r"\fill[otGreenDark] (3,0) circle (2.6pt);" + "\n" + r"\node[legV,anchor=south west] at (3.08,0.12) {équitable : $m = 3$};" + "\n"
    s += r"\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] (4,-1) -- (0,-1);" + "\n"
    s += r"\fill[otOrange!85!black] (4,-1) circle (2.6pt);" + "\n" + r"\node[legO,anchor=north east] at (3.9,-1.12) {mise de $4$ € : $-1$};" + "\n"
    s += notes(-0.9, -4.0, [(r"$N = G - m$, donc $E(N) = E(G) - m = 3 - m$", "legV"),
                            (r"$E(N) = 0 \iff m = 3$ €", "legV")], pas=0.55)
    return s + r"\end{tikzpicture}"


def x7_corrige():
    b = [(-6, 0.7, VER, "otGreenDark"), (4, 0.2, VER, "otGreenDark"), (34, 0.1, VER, "otGreenDark")]
    ex = ligneE(0, 1.2, r"$E(N') = 0$") + fleche_sigma(-12, 12, 0.98, r"$\sigma(N') = 12$", droite=True)
    s = loi(b, -15, 37, 1.35,[-12, -6, 0, 4, 12, 24, 34], YN, ex, xlabel="", ylabel="P(N' = n_i)")
    s += notes_ax([(r"$N' = 2G - 6$ : valeurs $-6$, $4$ et $34$", "legV"),
                   (r"$E(N') = 2 \times 3 - 6 = 0$ ; $V(N') = 2^2 \times 36 = 144$", "legV")])
    POINTS["x7"] = {"E": sum(p * (2 * g - 6) for g, p in ((0, 0.7), (5, 0.2), (20, 0.1)))}
    return tikz(s)


def x8_corrige():
    s = r"\begin{tikzpicture}[x=3.1cm,y=1cm]" + "\n"
    s += r"\draw[axe] (-2.2,0) -- (0.45,0);" + "\n"
    for v, t in ((-2, "-2"), (-1.6, "-1{,}6"), (-1, "-1"), (-0.4, "-0{,}4"), (0, "0")):
        s += f"\\draw[otMuted,line width=0.5pt] ({v},0.08) -- ({v},-0.08);\n\\node[legG,anchor=north] at ({v},-0.12) {{${t}$}};\n"
    s += r"\draw[otGreenDark,line width=2.4pt] (-1.6,0.55) -- (-0.4,0.55);" + "\n"
    s += r"\draw[otGreenDark,line width=1pt] (-1.6,0.4) -- (-1.6,0.7) (-0.4,0.4) -- (-0.4,0.7);" + "\n"
    s += r"\fill[otGreenDark] (-1,0.55) circle (2.6pt);" + "\n"
    s += r"\node[legV,anchor=south] at (-1,0.75) {$\mu = -1$, demi-largeur $0{,}6$};" + "\n"
    s += notes(-2.2, -0.75, [(r"$\dfrac{2\sigma}{\sqrt{n}} = \dfrac{2 \times 6}{\sqrt{400}} = \dfrac{12}{20} = 0{,}6$", "legV"),
                             (r"$[-1 - 0{,}6\,;-1 + 0{,}6] = [-1{,}6\,;-0{,}4]$", "legV")], pas=0.8)
    return s + r"\end{tikzpicture}"


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_enonce"], FIGURES["a3_corrige"] = arbre_pieces(False), arbre_pieces(True)
FIGURES["a5_enonce"], FIGURES["a5_corrige"] = a5_fig(False), a5_fig(True)
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b5_enonce"], FIGURES["b5_corrige"] = b5_fig(False), b5_fig(True)
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
for _n in ("x1", "x2", "x3", "x5", "x6", "x7", "x8"):
    FIGURES[f"{_n}_corrige"] = globals()[f"{_n}_corrige"]()
POINTS["roue"] = {v: SECTEURS.count(v) for v in set(SECTEURS)}

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert not any(m in FIGURES[_n] for m in ("otGreen", "legV", VER)), _n
