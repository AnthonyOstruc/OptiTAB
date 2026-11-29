# -*- coding: utf-8 -*-
"""Figures de la notion « Décroissance radioactive » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Courbes calculées ici (mêmes valeurs que les énoncés, contrôlées par verif_437.py).
Corrigés : ce que l'élève lit ou trace est en vert (otGreenDark).
"""
import math
import random

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!85!black},
  titre/.style={font=\otMedium\fontsize{9.5}{11.5}\selectfont,text=otNavy,inner sep=1.4pt},
  noyau/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=0pt},
}
"""

FIGURES = {}
LN2 = math.log(2)


def coords(points, fx="{:.3f}", fy="{:.4f}"):
    return " ".join("(" + fx.format(x) + "," + fy.format(y) + ")" for x, y in points)


def axe(options, corps):
    return (r"\begin{axis}[otWeb, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            + r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def serie(f, t0, t1, n=160):
    return [(t0 + (t1 - t0) * i / n, f(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def courbe(points, style=r"otNavy,line width=1.3pt"):
    return f"\\addplot[{style}, smooth] coordinates {{{coords(points)}}};\n"


def points(pts, style=r"only marks, mark=*, mark size=1.5pt, otNavy"):
    return f"\\addplot[{style}] coordinates {{{coords(pts)}}};\n"


def segment(x0, y0, x1, y1, style):
    return f"\\draw[{style}] (axis cs:{x0:.4f},{y0:.4f}) -- (axis cs:{x1:.4f},{y1:.4f});\n"


def point(x, y, couleur="otGreenDark", r="2.2pt"):
    return f"\\fill[{couleur}] (axis cs:{x:.4f},{y:.4f}) circle ({r});\n"


def texte(x, y, contenu, style="leg", ancre="west"):
    return f"\\node[{style},anchor={ancre}] at (axis cs:{x},{y}) {{{contenu}}};\n"


GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt"

# ====================================================================== cours : diagramme (N,Z) schématique
def n_stable(z):
    return z + 0.0064 * z * z


bande_bas = [(n_stable(z) - 4, z) for z in range(2, 84, 2)]
bande_haut = [(n_stable(z) + 4, z) for z in range(82, 1, -2)]
FIGURES["c_nz"] = tikz(axe(
    r"width=6.6cm, height=6.0cm, xmin=0, xmax=150, ymin=0, ymax=100, xtick={0,20,...,140}, ytick={0,20,...,100}, "
    r"xlabel={$N$}, ylabel={$Z$}",
    r"\addplot[draw=none, fill=otNavy!35] coordinates {" + coords(bande_bas + bande_haut) + "} -- cycle;\n"
    + segment(0, 0, 100, 100, GUIDE_G)
    + texte(64, 92, r"$N = Z$", "legG")
    + texte(70, 20, r"trop de neutrons :\\émetteurs $\beta^-$", "legO")
    + texte(3, 66, r"trop de protons :\\émetteurs $\beta^+$", "legV")
    + texte(108, 92, r"lourds : $\alpha$", "legN")
    + texte(78, 50, r"vallée de\\stabilité", "legN")))

# ====================================================================== cours : déplacements dans le diagramme (N,Z)
def case(x, y, lab, style):
    return (f"\\filldraw[{style},line width=0.6pt] ({x - 0.42},{y - 0.42}) rectangle ({x + 0.42},{y + 0.42});\n"
            f"\\node[noyau] at ({x},{y}) {{{lab}}};\n")


c = []
for i in range(-2, 2):
    for j in range(-2, 2):
        c.append(f"\\draw[otRule,line width=0.4pt] ({i * 1.0 - 0.5},{j * 1.0 - 0.5}) rectangle ({i * 1.0 + 0.5},{j * 1.0 + 0.5});")
FIGURES["c_deplacements"] = ("\\begin{tikzpicture}\n" + "\n".join(c) + "\n"
    + case(0, 0, r"père", "draw=otNavy,fill=otNavy!15")
    + case(-2, -2, r"$\alpha$", "draw=otNavy,fill=white")
    + case(-1, 1, r"$\beta^-$", "draw=otOrange!85!black,fill=white")
    + case(1, -1, r"$\beta^+$", "draw=otGreenDark,fill=white")
    + r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}] (-0.45,-0.45) -- (-1.55,-1.55);" "\n"
    + r"\draw[otOrange!85!black,line width=0.9pt,-{Stealth[length=2.2mm]}] (-0.45,0.45) -- (-0.6,0.6);" "\n"
    + r"\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}] (0.45,-0.45) -- (0.6,-0.6);" "\n"
    + r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (-2.6,-2.6) -- (2.0,-2.6) node[legG,anchor=west] {$N$};" "\n"
    + r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (-2.6,-2.6) -- (-2.6,2.0) node[legG,anchor=south] {$Z$};" "\n"
    + r"\node[leg,anchor=west] at (2.3,1.3) {$\beta^-$ : $N - 1$, $Z + 1$};" "\n"
    + r"\node[leg,anchor=west] at (2.3,0.4) {$\beta^+$ : $N + 1$, $Z - 1$};" "\n"
    + r"\node[leg,anchor=west] at (2.3,-0.5) {$\alpha$ : $N - 2$, $Z - 2$};" "\n"
    + "\\end{tikzpicture}")

# ====================================================================== cours : loi de décroissance
f = lambda x: 2 ** (-x)  # noqa: E731
corps = courbe(serie(f, 0, 4.2))
for i, lab in [(1, r"$\dfrac{N_0}{2}$"), (2, r"$\dfrac{N_0}{4}$"), (3, r"$\dfrac{N_0}{8}$")]:
    corps += segment(0, f(i), i, f(i), GUIDE_G) + segment(i, f(i), i, 0, GUIDE_G) + point(i, f(i), "otInk", "1.8pt")
corps += (texte(1.08, 0.56, r"$\dfrac{N_0}{2}$", "legG") + texte(2.08, 0.31, r"$\dfrac{N_0}{4}$", "legG")
          + texte(3.08, 0.19, r"$\dfrac{N_0}{8}$", "legG")
          + texte(2.0, 0.78, r"$N(t) = N_0\,\mathrm{e}^{-\lambda t}$", "legN"))
FIGURES["c_decroissance"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=4.4, ymin=0, ymax=1.12, xtick={1,2,3,4}, "
    r"xticklabels={$t_{1/2}$,$2\,t_{1/2}$,$3\,t_{1/2}$,$4\,t_{1/2}$}, ytick={1}, yticklabels={$N_0$}, "
    r"xlabel={$t$}, ylabel={$N$}", corps))


# ====================================================================== cours : tracé de ln A (manganèse 56)
LN_A0, LAM_MN = math.log(4.0e6), 1.61 / 6.0
_bruit = [0.0, 0.03, -0.02, 0.02, -0.03, 0.01, 0.0, -0.02, 0.03]
_mes = [(k, LN_A0 - LAM_MN * k + _bruit[k]) for k in range(9)]
FIGURES["c_lnA"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=8.6, ymin=12.8, ymax=15.65, xtick={0,1,...,8}, "
    r"ytick={13,13.5,...,15.5}, minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    r"xlabel={$t$ (h)}, ylabel={$\ln A$}",
    courbe([(0, LN_A0), (8.4, LN_A0 - LAM_MN * 8.4)], r"otNavy!70,line width=1.1pt")
    + points(_mes)
    + segment(0, 13.59, 6.0, 13.59, GUIDE_V) + segment(6.0, 13.59, 6.0, 12.8, GUIDE_V)
    + point(0, 15.20) + point(6.0, 13.59)
    + texte(0.4, 15.40, r"$15{,}20$ à $t = 0$", "legV")
    + texte(0.3, 13.30, r"$13{,}59$ à $t = 6{,}0$ h", "legV")
    + texte(3.4, 15.0, r"pente $a = -\lambda$", "legN")))


# ====================================================================== simulations (cours, exercice 8)
def simulation(graine, n0=1000, p=0.10, k_max=40):
    random.seed(graine)
    n, out = n0, [(0, n0)]
    for k in range(1, k_max + 1):
        d = sum(1 for _ in range(n) if random.random() < p)
        n -= d
        out.append((k, n))
    return out


OPT_SIM = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=41, ymin=0, ymax=1100, xtick={0,10,...,40}, "
           r"ytick={0,200,...,1000}, minor x tick num=1, "
           r"yticklabel style={/pgf/number format/1000 sep={}}, "
           r"xlabel={$k$ (h)}, ylabel={$N$}")
modele = serie(lambda k: 1000 * 0.9 ** k, 0, 40)
FIGURES["c_simulation"] = tikz(axe(OPT_SIM,
    courbe(modele, r"otGreenDark,line width=1.1pt") + points(simulation(7))
    + texte(13, 700, r"points : une simulation\\courbe : $N_0\,(1 - p)^k$", "leg")))
t12_sim = LN2 / -math.log(0.9)
FIGURES["ex8_simulation"] = tikz(axe(OPT_SIM,
    courbe(modele, r"otNavy!60,line width=1.1pt") + points(simulation(2024))
    + segment(0, 500, t12_sim, 500, GUIDE_V) + segment(t12_sim, 500, t12_sim, 0, GUIDE_V) + point(t12_sim, 500)
    + texte(8, 580, r"$\dfrac{N_0}{2} = 500$ vers $k \approx 6{,}6$ h", "legV")))

# ====================================================================== cours : pouvoir de pénétration
FIGURES["c_penetration"] = r"""\begin{tikzpicture}
\filldraw[draw=otInk!70,fill=otOrange!25,line width=0.7pt] (0,0) circle (0.42);
\node[leg,anchor=south,align=center] at (0,0.45) {source};
% écrans
\fill[otRule!60] (2.0,-1.5) rectangle (2.12,1.5);
\fill[otMuted!45] (3.6,-1.5) rectangle (3.95,1.5);
\fill[otInk!55] (5.4,-1.5) rectangle (6.2,1.5);
\node[legG,anchor=south] at (2.06,1.55) {papier};
\node[legG,anchor=south] at (3.78,1.55) {aluminium};
\node[legG,anchor=south] at (5.8,1.55) {plomb};
% rayonnements
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (0.5,0.9) -- (1.95,0.9);
\node[legO,anchor=east] at (-0.55,0.9) {$\alpha$};
\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}] (0.55,0.0) -- (3.55,0.0);
\node[legV,anchor=east] at (-0.55,0.0) {$\beta$};
\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (0.5,-0.9) -- (5.35,-0.9);
\draw[otNavy,line width=1.1pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.4mm]}] (6.25,-0.9) -- (6.9,-0.9);
\node[legN,anchor=east] at (-0.55,-0.9) {$\gamma$};
\node[legG,anchor=north,align=center] at (6.55,-1.1) {très\\atténué};
\end{tikzpicture}"""

# ====================================================================== exercice 1 : extrait du diagramme (N,Z)
NOYAUX = {  # (N, Z): (A, symbole, type)
    (3, 5): (8, "B", "p"), (5, 5): (10, "B", "s"), (6, 5): (11, "B", "s"), (7, 5): (12, "B", "m"),
    (4, 6): (10, "C", "p"), (5, 6): (11, "C", "p"), (6, 6): (12, "C", "s"), (7, 6): (13, "C", "s"),
    (8, 6): (14, "C", "m"), (9, 6): (15, "C", "m"), (10, 6): (16, "C", "m"),
    (5, 7): (12, "N", "p"), (6, 7): (13, "N", "p"), (7, 7): (14, "N", "s"), (8, 7): (15, "N", "s"),
    (9, 7): (16, "N", "m"), (10, 7): (17, "N", "m"),
}
STYLE = {"s": "draw=otNavy,fill=otNavy!22", "m": "draw=otOrange!85!black,fill=otOrange!30",
         "p": "draw=otGreenDark,fill=otGreen!25"}
c = []
for (n, z), (a, sym, t) in NOYAUX.items():
    x, y = (n - 3) * 0.95, (z - 5) * 0.95
    c.append(f"\\filldraw[{STYLE[t]},line width=0.6pt] ({x - 0.44},{y - 0.44}) rectangle ({x + 0.44},{y + 0.44});")
    col = "otNavy" if t == "s" else "otInk"
    c.append(f"\\node[noyau,text={col}] at ({x},{y}) {{$^{{{a}}}\\mathrm{{{sym}}}$}};")
for n in range(3, 11):
    c.append(f"\\node[legG,anchor=north] at ({(n - 3) * 0.95},-0.55) {{{n}}};")
for z in range(5, 8):
    c.append(f"\\node[legG,anchor=east] at (-0.55,{(z - 5) * 0.95}) {{{z}}};")
c.append(r"\node[legG,anchor=north] at (3.3,-1.0) {$N$ (neutrons)};")
c.append(r"\node[legG,anchor=south,rotate=90] at (-1.0,0.95) {$Z$ (protons)};")
c.append(r"\filldraw[draw=otNavy,fill=otNavy!22] (0,-1.85) rectangle (0.3,-1.6); \node[leg,anchor=west] at (0.35,-1.72) {stable};")
c.append(r"\filldraw[draw=otOrange!85!black,fill=otOrange!30] (2.0,-1.85) rectangle (2.3,-1.6); \node[leg,anchor=west] at (2.35,-1.72) {$\beta^-$};")
c.append(r"\filldraw[draw=otGreenDark,fill=otGreen!25] (3.6,-1.85) rectangle (3.9,-1.6); \node[leg,anchor=west] at (3.95,-1.72) {$\beta^+$};")
FIGURES["ex1_nz"] = "\\begin{tikzpicture}\n" + "\n".join(c) + "\n\\end{tikzpicture}"
# corrigé : carbone 14 -> azote 14 (bêta moins), carbone 11 -> bore 11 (bêta plus)
FL = r"-{Stealth[length=2.6mm]},line width=1.6pt"
c_cor = c + [
    rf"\draw[{FL},otOrange!85!black] (4.47,1.23) -- (4.08,1.62);",
    rf"\draw[{FL},otGreenDark] (2.18,0.67) -- (2.57,0.28);",
]
FIGURES["ex1_nz_cor"] = "\\begin{tikzpicture}\n" + "\n".join(c_cor) + "\n\\end{tikzpicture}"

# ====================================================================== cours : datation par un couple père-fils
fP = lambda u: 2 ** (-u)  # noqa: E731   u = t / t_1/2
FIGURES["c_pere_fils"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=4.3, ymin=0, ymax=1.22, xtick={1,2,3,4}, "
    r"xticklabels={$t_{1/2}$,$2\,t_{1/2}$,$3\,t_{1/2}$,$4\,t_{1/2}$}, ytick={0.5,1}, "
    r"yticklabels={$\frac{N_0}{2}$,$N_0$}, xlabel={$t$}, ylabel={nombre de noyaux}",
    segment(0, 1, 4.3, 1, GUIDE_G)
    + courbe(serie(fP, 0, 4.2))
    + courbe(serie(lambda u: 1 - fP(u), 0, 4.2), r"otGreenDark,line width=1.3pt")
    + segment(1, 0.5, 1, 0, GUIDE_V) + point(1, 0.5, "otInk", "2.2pt")
    + texte(2.3, 1.1, r"pères $+$ fils $= N_0$", "legG")
    + texte(2.55, 0.33, r"noyaux pères", "legN")
    + texte(2.55, 0.71, r"noyaux fils", "legV")))

# ====================================================================== cours : origine du carbone 14
FIGURES["c_cycle_c14"] = r"""\begin{tikzpicture}[x=1cm,y=1cm,
  bt/.style={draw=otNavy,line width=0.7pt,fill=otNavy!6,rounded corners=1.5mm,text width=6.3cm,align=center,
    font=\otRegular\fontsize{9.5}{12}\selectfont,text=otInk,inner sep=2.2mm,execute at begin node={\hyphenpenalty=10000}},
  fl/.style={otMuted,line width=0.9pt,-{Stealth[length=2.4mm]}}]
\node[bt] (a) at (0,0) {{\otMedium haute atmosphère}\\les neutrons du rayonnement cosmique transforment l’azote en carbone 14~:\\[2pt]
$^{14}_{7}\mathrm{N} + {}^{1}_{0}\mathrm{n} \longrightarrow {}^{14}_{6}\mathrm{C} + {}^{1}_{1}\mathrm{p}$};
\node[bt,draw=otGreenDark,fill=otGreen!10] (b) at (0,-3.7) {{\otMedium être vivant}\\il échange sans cesse du carbone avec l’atmosphère (respiration, photosynthèse, alimentation).\\Activité constante~: $0{,}23$ Bq par gramme de carbone};
\node[bt,draw=otOrange!85!black,fill=otOrange!10] (c) at (0,-7.4) {{\otMedium après la mort}\\plus d’échanges~: le carbone 14 n’est plus renouvelé~; l’activité est divisée par $2$ tous les $5\,700$ ans};
\draw[fl] (a.south) -- (b.north) node[midway,right=1mm,leg] {dioxyde de carbone};
\draw[fl] (b.south) -- (c.north) node[midway,right=1mm,leg] {mort};
\end{tikzpicture}"""

# ====================================================================== cours : début de la famille de l'uranium 238
def _boite_noyau(x, y, nom, A, Z, duree, stable=False):
    st = "draw=otGreenDark,fill=otGreen!12" if stable else "draw=otNavy,fill=otNavy!6"
    return (rf"\node[{st},line width=0.7pt,rounded corners=1.2mm,minimum width=2.0cm,minimum height=1.15cm,"
            rf"align=center,inner sep=1mm] ({nom}) at ({x},{y}) "
            rf"{{{{\fontsize{{11}}{{12}}\selectfont $^{{{A}}}_{{{Z}}}\mathrm{{{nom.rstrip('0123456789')}}}$}}\\"
            rf"{{\otRegular\fontsize{{8}}{{9.5}}\selectfont\color{{otMuted}}{duree}}}}};")


def _fleche(a, b, lab, ancre="above"):
    return rf"\draw[otMuted,line width=0.9pt,-{{Stealth[length=2.2mm]}}] ({a}) -- ({b}) node[midway,{ancre},legO] {{{lab}}};"


FIGURES["c_chaine"] = "\n".join([
    r"\begin{tikzpicture}[x=1cm,y=1cm]",
    _boite_noyau(0, 0, "U238", 238, 92, r"$4{,}5 \times 10^{9}$ ans"),
    _boite_noyau(2.8, 0, "Th234", 234, 90, r"$24$ jours"),
    _boite_noyau(5.6, 0, "Pa234", 234, 91, r"$1{,}2$ min"),
    _boite_noyau(5.6, -2.0, "U234", 234, 92, r"$2{,}5 \times 10^{5}$ ans"),
    _boite_noyau(2.8, -2.0, "Th230", 230, 90, r"$7{,}5 \times 10^{4}$ ans"),
    _boite_noyau(0, -2.0, "Ra226", 226, 88, r"$1\,600$ ans"),
    _boite_noyau(0, -4.0, "Rn222", 222, 86, r"$3{,}8$ jours"),
    _boite_noyau(5.6, -4.0, "Pb206", 206, 82, r"stable", stable=True),
    _fleche("U238.east", "Th234.west", r"$\alpha$"),
    _fleche("Th234.east", "Pa234.west", r"$\beta^-$"),
    _fleche("Pa234.south", "U234.north", r"$\beta^-$", "right"),
    _fleche("U234.west", "Th230.east", r"$\alpha$"),
    _fleche("Th230.west", "Ra226.east", r"$\alpha$"),
    _fleche("Ra226.south", "Rn222.north", r"$\alpha$", "right"),
    r"\draw[otMuted,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.2mm]}] (Rn222.east) -- (Pb206.west) "
    r"node[midway,above,legO] {$4\ \alpha$ et $4\ \beta^-$};",
    r"\node[legG,anchor=north] at (2.8,-5.0) {sous chaque noyau : son temps de demi-vie};",
    r"\end{tikzpicture}"])

# ====================================================================== exercice 4 : phosphore 32 (corrigé)
f4 = lambda t: 3.7 * 2 ** (-t / 14.3)  # noqa: E731   activité en 10^6 Bq, t en jours
FIGURES["ex4_p32_cor"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=62, ymin=0, ymax=4.1, xtick={0,10,...,60}, "
    r"ytick={0,0.5,...,4}, minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    r"xlabel={$t$ (jours)}, ylabel={$A$ ($10^{6}$ Bq)}",
    courbe(serie(f4, 0, 60))
    + segment(14.3, f4(14.3), 14.3, 0, GUIDE_G) + point(14.3, f4(14.3), "otInk", "1.8pt")
    + segment(30, f4(30), 30, 0, GUIDE_V) + segment(0, f4(30), 30, f4(30), GUIDE_V) + point(30, f4(30))
    + texte(15.5, 2.15, r"$\frac{A_0}{2}$ à $t_{1/2} = 14{,}3$ jours", "legG")
    + texte(31.5, 1.15, r"$0{,}86 \times 10^{6}$ Bq à $30$ jours", "legV")))

# ====================================================================== exercice 5 : iode 131 (corrigé)
f5 = lambda t: 4.0 * 2 ** (-t / 8.0)  # noqa: E731   activité en 10^8 Bq, t en jours
FIGURES["ex5_iode_cor"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=34, ymin=0, ymax=4.5, xtick={0,8,16,24,32}, "
    r"ytick={0,1,...,4}, minor y tick num=1, "
    r"xlabel={$t$ (jours)}, ylabel={$A$ ($10^{8}$ Bq)}",
    courbe(serie(f5, 0, 33))
    + "".join(segment(8 * k, f5(8 * k), 8 * k, 0, GUIDE_G) + point(8 * k, f5(8 * k), "otInk", "1.8pt") for k in (1, 2))
    + segment(24, f5(24), 24, 0, GUIDE_V) + point(24, f5(24))
    + texte(9.0, 2.25, r"$2{,}0$ ($8$ j)", "legG")
    + texte(17.0, 1.25, r"$1{,}0$ ($16$ j)", "legG")
    + texte(25.0, 0.95, r"$0{,}50$ à $24$ jours", "legV")))

# ====================================================================== exercice 7 : radon (corrigé)
f7 = lambda t: 400 * 2 ** (-t / 3.8)  # noqa: E731
t7 = 3.8 / LN2 * math.log(4 / 3)
FIGURES["ex7_radon_cor"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=8.4, ymin=0, ymax=440, xtick={0,1,...,8}, "
    r"ytick={0,100,...,400}, xlabel={$t$ (jours)}, ylabel={Bq$\cdot$m$^{-3}$}",
    courbe(serie(f7, 0, 8.2))
    + segment(0, 300, 8.4, 300, r"otOrange!85!black,line width=0.9pt")
    + segment(t7, 300, t7, 0, GUIDE_V) + point(t7, 300)
    + texte(5.3, 330, r"seuil : $300$", "legO")
    + texte(1.75, 120, r"$t \approx 1{,}6$ jour", "legV")))

# ====================================================================== exercice 3 : sodium 24
f3 = lambda t: 8.0 * 2 ** (-t / 15)  # noqa: E731
OPT3 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=78, ymin=0, ymax=9, xtick={0,15,...,75}, ytick={0,1,...,8}, "
        r"minor x tick num=2, xlabel={$t$ (h)}, ylabel={$A$ ($10^{5}$ Bq)}")
FIGURES["ex3_activite"] = tikz(axe(OPT3, courbe(serie(f3, 0, 75))))
FIGURES["ex3_activite_cor"] = tikz(axe(OPT3, courbe(serie(f3, 0, 75))
    + segment(0, 4, 15, 4, GUIDE_V) + segment(15, 4, 15, 0, GUIDE_V) + point(15, 4)
    + segment(45, 1, 45, 0, GUIDE_V) + segment(0, 1, 45, 1, GUIDE_V) + point(45, 1)
    + texte(16.5, 4.6, r"$\dfrac{A_0}{2}$ à $t_{1/2} = 15$ h", "legV")
    + texte(46.5, 1.7, r"$\dfrac{A_0}{8}$ à $45$ h", "legV")))

# ====================================================================== exercice 6 : carbone 14 (corrigé)
f6 = lambda t: 0.23 * 2 ** (-t / 5700)  # noqa: E731
t6 = 5700 / LN2 * math.log(0.23 / 0.085)
FIGURES["ex6_c14"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=24000, ymin=0, ymax=0.26, xtick={0,5000,...,20000}, "
    r"ytick={0,0.05,...,0.25}, minor x tick num=1, "
    r"xticklabel style={/pgf/number format/1000 sep={\,}}, scaled x ticks=false, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2,/pgf/number format/fixed zerofill}, "
    r"xlabel={$t$ (ans)}, ylabel={$A$ (Bq par g de carbone)}",
    courbe(serie(f6, 0, 24000))
    + segment(5700, 0.115, 5700, 0, GUIDE_G) + segment(11400, 0.0575, 11400, 0, GUIDE_G)
    + point(5700, 0.115, "otInk", "1.8pt") + point(11400, 0.0575, "otInk", "1.8pt")
    + segment(0, 0.085, t6, 0.085, GUIDE_V) + segment(t6, 0.085, t6, 0, GUIDE_V) + point(t6, 0.085)
    + texte(9000, 0.13, r"$0{,}085$ Bq/g vers $8\,200$ ans", "legV")))

# ====================================================================== exercice 9 : TEP (corrigé)
# Annihilation en P, photons émis à 30° et 210° : ils touchent les détecteurs situés à 30° et 210°.
_px, _py, _a = 0.45, 0.25, math.radians(30)
_dx, _dy = math.cos(_a), math.sin(_a)
_b = _px * _dx + _py * _dy
_s1 = -_b + math.sqrt(_b * _b - (_px * _px + _py * _py - 2.1 ** 2))
_s2 = -_b - math.sqrt(_b * _b - (_px * _px + _py * _py - 2.1 ** 2))
_h1 = math.degrees(math.atan2(_py + _s1 * _dy, _px + _s1 * _dx))
_h2 = math.degrees(math.atan2(_py + _s2 * _dy, _px + _s2 * _dx)) % 360
assert abs(_h1 - 30) < 1 and abs(_h2 - 210) < 1, (_h1, _h2)


def _pt(s):
    return f"({_px + s * _dx:.3f},{_py + s * _dy:.3f})"


FIGURES["ex9_tep_cor"] = "\n".join([
    r"\begin{tikzpicture}",
    r"\filldraw[draw=otMuted,fill=otRule!35,line width=0.6pt] (0,0) ellipse (1.45 and 1.0);",
    r"\foreach \a in {0,15,...,345} {\filldraw[rotate=\a,draw=otNavy,fill=otNavy!12,line width=0.5pt]"
    r" (2.1,-0.12) rectangle (2.45,0.12);}",
    r"\foreach \a in {30,210} {\filldraw[rotate=\a,draw=otGreenDark,fill=otGreen!55,line width=0.8pt]"
    r" (2.1,-0.12) rectangle (2.45,0.12);}",
    rf"\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.6pt] {_pt(_s2)} -- {_pt(_s1)};",
    rf"\draw[-{{Stealth[length=2.4mm]}},otOrange!85!black,line width=1.1pt] ({_px},{_py}) -- {_pt(1.35)};",
    rf"\draw[-{{Stealth[length=2.4mm]}},otOrange!85!black,line width=1.1pt] ({_px},{_py}) -- {_pt(-2.35)};",
    rf"\filldraw[draw=otOrange!85!black,fill=otOrange!60] ({_px},{_py}) circle (0.09);",
    rf"\node[legO,anchor=center] at ({_px + 1.0 * _dx - 0.30 * _dy:.3f},{_py + 1.0 * _dy + 0.30 * _dx:.3f}) {{$\gamma$}};",
    rf"\node[legO,anchor=center] at ({_px - 1.85 * _dx + 0.30 * _dy:.3f},{_py - 1.85 * _dy - 0.30 * _dx:.3f}) {{$\gamma$}};",
    r"\node[leg,anchor=south east] at (0.30,0.40) {tumeur};",
    r"\node[legG,anchor=center] at (0.45,-0.50) {patient};",
    r"\node[legN,anchor=south] at (0,2.62) {couronne de détecteurs};",
    r"\node[legV,anchor=north,align=center] at (0,-2.62) {deux détecteurs opposés\\touchés au même instant};",
    r"\end{tikzpicture}",
])

# ====================================================================== exercice 11 : zircon (corrigé)
f11 = lambda t: 2 ** (t / 4.47) - 1  # noqa: E731   rapport N_Pb / N_U, t en milliards d'années
t11 = 4.47 / LN2 * math.log(1.98)
FIGURES["ex11_cor"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=8.4, ymin=0, ymax=2.6, xtick={0,1,...,8}, "
    r"ytick={0,0.5,...,2.5}, minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    r"xlabel={$t$ ($10^{9}$ ans)}, ylabel={$N_{\mathrm{Pb}} / N_{\mathrm{U}}$}",
    courbe(serie(f11, 0, 8.2))
    + segment(0, 0.98, t11, 0.98, GUIDE_V) + segment(t11, 0.98, t11, 0, GUIDE_V) + point(t11, 0.98)
    + texte(0.3, 1.16, r"mesure : $0{,}98$", "legV")
    + texte(4.65, 0.42, r"$t \approx 4{,}4 \times 10^{9}$ ans", "legV")))

# ====================================================================== exercice 12 : Curiosity (corrigé)
f12 = lambda t: 110 * 2 ** (-t / 87.7)  # noqa: E731
FIGURES["ex12_cor"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=105, ymin=0, ymax=125, xtick={0,20,...,100}, "
    r"ytick={0,20,...,120}, minor x tick num=1, "
    r"xlabel={$t$ (ans)}, ylabel={$P$ (W)}",
    courbe(serie(f12, 0, 100))
    + segment(14, f12(14), 14, 0, GUIDE_V) + segment(0, f12(14), 14, f12(14), GUIDE_V) + point(14, f12(14))
    + segment(87.7, 55, 87.7, 0, GUIDE_G) + segment(0, 55, 87.7, 55, GUIDE_G) + point(87.7, 55, "otInk", "1.8pt")
    + texte(17, 108, r"$98$ W au bout de $14$ ans", "legV")
    + texte(85, 44, r"$55$ W à $t_{1/2} = 87{,}7$ ans", "legG", "east")))


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
# Énoncé ex. 9 : la caméra TEP (couronne de détecteurs autour du patient), sans les photons
FIGURES["en9_tep"] = "\n".join([
    r"\begin{tikzpicture}",
    r"\filldraw[draw=otMuted,fill=otRule!35,line width=0.6pt] (0,0) ellipse (1.45 and 1.0);",
    r"\foreach \a in {0,15,...,345} {\filldraw[rotate=\a,draw=otNavy,fill=otNavy!12,line width=0.5pt]"
    r" (2.1,-0.12) rectangle (2.45,0.12);}",
    r"\node[legG,anchor=center] at (0,0) {patient (coupe)};",
    r"\node[legN,anchor=south] at (0,2.62) {couronne de détecteurs};",
    r"\end{tikzpicture}",
])
