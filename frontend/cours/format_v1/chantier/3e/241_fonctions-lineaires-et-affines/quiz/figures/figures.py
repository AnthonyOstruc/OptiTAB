# -*- coding: utf-8 -*-
r"""Figures du quiz « Fonctions linéaires et affines » (3e, notion 241).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : droites en bleu marine (seconde droite en orange) ;
dans les corrigés, lectures en vert (ordonnée à l'origine, déplacements « +1 » puis « +a », points d'intersection) ;
calculs en colonne ; tableaux ; schémas fléchés des coefficients multiplicateurs.
Graduations écrites au bord du cadre quand une droite traverse les axes (aucune ne touche un trait).
Figures d'énoncé (sans vert, sans réponse) : b3 (droite de 0,5x − 2), b5 (trois droites), x3 (Éclair et Volt).
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig241_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE, AX = _cours._f, _cours.PETIT, _cours.ORANGE, _cours.AX

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  flM/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
  flV/.style={otGreenDark,line width=.9pt,-{Stealth[length=2.2mm]}},
  flO/.style={otOrange!85!black,line width=.9pt,-{Stealth[length=2.2mm]}},
}
\newcommand{\lirex}[2]{\draw[lecture] (axis cs:#1,#2) -- (axis cs:#1,0);}
"""

V = "otGreenDark"
FIGURES = {}
XLAB = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py
TICK = r"font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt"


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out += [x for x in c if x]
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def vert(t):
    return r"\textcolor{otGreenDark}{%s}" % t


def pile(etapes, ops=None, dy=1.2, x=0.0):
    """Calcul en colonne : boîtes reliées par des flèches, la dernière en vert ; opérations en orange à droite."""
    s = []
    for i, e in enumerate(etapes):
        c = V if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (%s,%s) {%s};" % (c, c, i, f(x), f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[flM] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if ops and ops[i]:
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x + .25), f(-dy * i - dy / 2), ops[i]))
    return s


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, hh) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - hh / 2), t))
        y -= hh
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def grille(xs, ys, vertes=(), entetes=(r"$x$", r"$f(x)$"), w0=.95, w=.85, h=.62):
    """Tableau de valeurs encadré (textes déjà écrits) ; colonnes d'indice dans « vertes » sur fond vert."""
    W = w0 + len(xs) * w
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w0), f(-2 * h))]
    for j in vertes:
        s.append(r"\fill[otGreen!22] (%s,0) rectangle (%s,%s);" % (f(w0 + j * w), f(w0 + (j + 1) * w), f(-2 * h)))
    s += [r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(-2 * h)),
          r"\draw[otNavy,line width=.6pt] (0,%s) -- (%s,%s);" % (f(-h), f(W), f(-h))]
    for j in range(len(xs) + 1):
        s.append(r"\draw[otNavy,line width=.6pt] (%s,0) -- (%s,%s);" % (f(w0 + j * w), f(w0 + j * w), f(-2 * h)))
    s += [r"\node[text=otNavy] at (%s,%s) {%s};" % (f(w0 / 2), f(-h / 2), entetes[0]),
          r"\node[text=otNavy] at (%s,%s) {%s};" % (f(w0 / 2), f(-1.5 * h), entetes[1])]
    for j, (a, b) in enumerate(zip(xs, ys)):
        c = V if j in vertes else "otInk"
        s += [r"\node[text=%s] at (%s,%s) {%s};" % (c, f(w0 + (j + .5) * w), f(-h / 2), a),
              r"\node[text=%s] at (%s,%s) {%s};" % (c, f(w0 + (j + .5) * w), f(-1.5 * h), b)]
    return s, W


def nb(v):
    t = ("%g" % v).replace(".", "{,}")
    return t


def bords(xs=(), ys=(), xm=None, ym=None):
    """Graduations écrites au bord du cadre (bas et gauche) : aucune ne touche une droite ni une lecture."""
    s = [r"\node[%s,anchor=north] at ([yshift=-2.5pt]axis cs:%s,%s) {$%s$};" % (TICK, f(x), f(ym), nb(x)) for x in xs]
    s += [r"\node[%s,anchor=east] at ([xshift=-2.5pt]axis cs:%s,%s) {$%s$};" % (TICK, f(xm), f(y), nb(y)) for y in ys]
    return "\n".join("  " + t for t in s) + "\n"


def sous_axe(lignes, dy=.48, y=-.62):
    return "\n".join(r"\node[%s] at ([yshift=%scm]current axis.south west) {%s};" % (st, f(y - dy * i), t)
                     for i, (t, st) in enumerate(lignes))


def graphe(opts, corps, dessous=None, y0=-.62):
    code = AX + opts + "]\n" + corps + "\n\\end{axis}\n"
    if dessous:
        code += sous_axe(dessous, y=y0) + "\n"
    return code + "\\end{tikzpicture}"


def cadre(xmin, xmax, ymin, ymax, xt, yt, w=5.4, h=5.0, extra=""):
    """Repère quadrillé, graduations au bord (bas, gauche)."""
    opts = (r"width=%scm, height=%scm, xmin=%s, xmax=%s, ymin=%s, ymax=%s, xtick={%s}, ytick={%s}, xticklabels={}, yticklabels={}%s"
            % (f(w), f(h), f(xmin), f(xmax), f(ymin), f(ymax), ",".join(f(t) for t in xt), ",".join(f(t) for t in yt), extra))
    return opts, bords([t for t in xt], [t for t in yt], xmin, ymin)


def fleche_coef(gauche, droite, haut, bas, sous=None, lg=4.4):
    """Deux boîtes reliées : flèche du haut (orange, le calcul donné), flèche du bas (verte, le retour)."""
    s = [r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otNavy,minimum width=2.1cm] (g) at (0,0) {%s};" % gauche,
         r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otNavy,minimum width=2.1cm] (d) at (%s,0) {%s};" % (f(lg), droite),
         r"\draw[flO] ([yshift=4pt]g.north east) to[bend left=28] node[above,text=otOrange!85!black] {%s} ([yshift=4pt]d.north west);" % haut,
         r"\draw[flV] ([yshift=-4pt]d.south west) to[bend left=28] node[below,text=otGreenDark] {%s} ([yshift=-4pt]g.south east);" % bas]
    if sous:
        s.append(r"\node[anchor=north,text=otGreenDark] at ([yshift=-.95cm]g.south) {%s};" % sous)
    return s


# ====================================================================== quiz 1 : fonctions linéaires
def a1_tab():
    s, y = tableau((1.05, 3.55, 5.75), 6.5, ["fonction", "forme", "linéaire ?"],
                   [[r"$f(x) = 0{,}6x$", r"$ax$, avec $a = 0{,}6$", vert("oui")],
                    [r"$g(x) = 0{,}6x + 1$", r"$ax + b$, $b = 1$", "non, affine"],
                    [r"$h(x) = 6x^2$", r"$x$ au carré", "non"],
                    [r"$k(x) = \dfrac{6}{x}$", r"$x$ en dessous", "non"]],
                   [.62, .62, .62, .9], [[V, V, V], ["otNavy", "otInk", "otInk"], ["otNavy", "otInk", "otInk"], ["otNavy", "otInk", "otInk"]])
    s += notes(0, y - .15, [(r"linéaire : $x \longmapsto ax$, rien d'autre", "noteG")])
    return s


FIGURES["a1_corrige"] = tz(a1_tab())
FIGURES["a2_corrige"] = tz(pile([r"$f(5) = 5a = 12$", r"$a = \dfrac{12}{5} = 2{,}4$", r"$f(x) = 2{,}4x$"], [r"$\div\, 5$", ""], dy=1.3),
                           notes(-1.5, -3.25, [(r"contrôle : $2{,}4 \times 5 = 12$", "noteV")]))
FIGURES["a3_corrige"] = tz(fleche_coef("prix avant", r"$52$ €", r"$\times\, 0{,}65$", r"$\div\, 0{,}65$", r"$52 \div 0{,}65 = 80$ €"),
                           notes(-1.1, -2.05, [(r"baisse de $35\,\%$ : $1 - 0{,}35 = 0{,}65$", "noteG")]))


def a4_tab():
    s, y = tableau((1.05, 3.25, 5.2), 6.1, ["évolution", "calcul", "on multiplie par"],
                   [[r"$+\,8\,\%$", r"$1 + 0{,}08$", vert(r"$1{,}08$")], [r"$-\,8\,\%$", r"$1 - 0{,}08$", vert(r"$0{,}92$")],
                    [r"$+\,80\,\%$", r"$1 + 0{,}8$", vert(r"$1{,}8$")], [r"$-\,80\,\%$", r"$1 - 0{,}8$", vert(r"$0{,}2$")]],
                   [.62] * 4, [["otNavy", "otInk", V]] * 4)
    s += notes(0, y - .15, [(r"$8\,\% = 0{,}08$ et $80\,\% = 0{,}8$", "noteG")])
    return s


FIGURES["a4_corrige"] = tz(a4_tab())
XS5 = [-7, -3, 2, 3, 5]
YS5 = [-4 * v for v in XS5]


def a5_tab():
    s, W = grille([r"$%d$" % v for v in XS5], [r"$%d$" % v for v in YS5], vertes=(0, 2, 4))
    s += [r"\draw[flO] (%s,-.31) to[bend left=50] node[right,text=otOrange!85!black] {$\times\,(-4)$} (%s,-.93);" % (f(W + .08), f(W + .08))]
    s += notes(0, -1.5, [(r"$a = 12 \div (-3) = -4$ : $f(x) = -4x$", "noteV"),
                         (r"$f(2) + f(3) = -8 - 12 = -20 = f(5)$", "noteV"),
                         (r"antécédent de $28$ : $-7$ ; $f(3) = -12$", "noteO")])
    return s


FIGURES["a5_corrige"] = tz(a5_tab())
DONNEES["a5"] = {"xs": XS5, "ys": YS5}

# ====================================================================== quiz 2 : affines, droites
o, b = cadre(-1, 8.6, -1, 6.4, range(0, 9), range(0, 7), w=5.4, h=4.4)
FIGURES["b1_corrige"] = graphe(o, b + r"""
  \addplot[courbe, domain=-0.6:8.4] {5-0.5*x};
  \node[etiq,text=otNavy,anchor=south west] at (axis cs:6.4,2) {$\mathcal{D}_g$};
  \pnt[otGreenDark]{0}{5}
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:0.15,5.15) {$b = 5$};
  \draw[pas] (axis cs:2,4) -- (axis cs:4,4);
  \draw[pas] (axis cs:4,4) -- (axis cs:4,3);
  \node[note,text=otGreenDark,anchor=south] at (axis cs:3,4.1) {$+2$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:4.08,3.5) {$-1$};
  \pnt{2}{4} \pnt{4}{3}
""", [(r"$a = \dfrac{-1}{2} = -0{,}5$ ; $b = 5$", "noteV")], y0=-.75)
s, W = grille([r"$1$", r"$3$"], [r"$7$", r"$13$"], vertes=(1,), entetes=(r"$x$", r"$h(x)$"), w=1.0)
FIGURES["b2_corrige"] = tz(s, notes(0, -1.5, [(r"$h(3) = 3 \times 3 + 4 = 13$", "noteV"),
                                               (r"$3 \times h(1) = 21 \neq 13$", "noteO"),
                                               (r"$b = 4 \neq 0$ : pas de proportionnalité", "noteG")]))

o, b = cadre(-2, 6.6, -4, 2.6, range(-2, 7), range(-4, 3), w=5.4, h=4.4)
B3 = b + r"""
  \addplot[courbe, domain=-1.6:6.4] {0.5*x-2};
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:5.6,1.05) {$\mathcal{D}$};
"""
FIGURES["b3_enonce"] = graphe(o, B3)
FIGURES["b3_corrige"] = graphe(o, B3 + r"""
  \draw[pas] (axis cs:0,-2) -- (axis cs:2,-2);
  \draw[pas] (axis cs:2,-2) -- (axis cs:2,-1);
  \node[note,text=otGreenDark,anchor=north] at (axis cs:1,-2.1) {$+2$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:2.08,-1.6) {$+1$};
  \pnt[otGreenDark]{0}{-2} \pnt[otGreenDark]{2}{-1}
""", [(r"on avance de $2$, on monte de $1$ : $a = \dfrac{1}{2} = 0{,}5$", "noteV")], y0=-.75)

o, b = cadre(-1, 4.6, -6, 3.6, range(-1, 5), range(-6, 4), w=4.6, h=5.2)
FIGURES["b4_corrige"] = graphe(o, b + r"""
  \addplot[courbe, domain=-0.4:4.2] {2*x-5};
  \pnt[otGreenDark]{0}{-5} \pnt[otGreenDark]{3}{1}
  \pntv[otGreenDark]{1}{-3}
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:0.15,-5.1) {$(0\ ;\ -5)$};
  \node[note,text=otGreenDark,anchor=east] at (axis cs:2.85,1.25) {$(3\ ;\ 1)$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:1.2,-3.2) {$(1\ ;\ -3)$};
""", [(r"$b = -5$, puis $f(3) = 1$ ; contrôle : $f(1) = -3$", "noteV")])

o, b = cadre(-3, 3.6, -4.6, 6.6, range(-3, 4), range(-4, 7), w=4.8, h=5.4)
B5 = b + r"""
  \addplot[courbe, domain=-1.8:3.5] {2*x-1};
  \addplot[courbe, domain=-3:2.3] {2*x+2};
  \addplot[courbeB, domain=-2.9:3.05] {-1.5*x};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:2.45,6.3) {$(d_2)$};
  \node[etiq,text=otNavy,anchor=north west] at (axis cs:3.05,4.6) {$(d_1)$};
  \node[etiq,text=otOrange!85!black,anchor=south west] at (axis cs:-2.75,4.75) {$(d_3)$};
"""
FIGURES["b5_enonce"] = graphe(o, B5)
FIGURES["b5_corrige"] = graphe(o, B5 + r"""
  \pnt[otGreenDark]{0}{-1} \pnt[otGreenDark]{0}{2} \pnt[otGreenDark]{0}{0} \pnt[otGreenDark]{1}{4}
  \draw[pas] (axis cs:1,1) -- (axis cs:2,1);
  \draw[pas] (axis cs:2,1) -- (axis cs:2,3);
  \node[note,text=otGreenDark,anchor=west] at (axis cs:2.08,2) {$+2$};
  \node[note,text=otGreenDark,anchor=north] at (axis cs:1.5,0.9) {$+1$};
""", [(r"$(d_1)$ et $(d_2)$ : $a = 2$ ; $b = -1$ et $b = 2$", "noteV"),
      (r"$(d_3)$ passe par l'origine et descend", "noteV"), (r"$(d_2)$ passe par $(1\ ;\ 4)$", "noteV")])

# ====================================================================== quiz 3 : déterminer, comparer
PC1 = r"width=4.8cm, height=5cm, xmin=0, xmax=7.4, ymin=0, ymax=24.5, xtick={1,2,3,4,5,6,7}, ytick={2,4,...,22}"
FIGURES["c1_corrige"] = graphe(PC1, r"""
  \addplot[courbe, domain=0:7] {3*x+1};
  \draw[pas] (axis cs:2,7) -- (axis cs:6,7);
  \draw[pas] (axis cs:6,7) -- (axis cs:6,19);
  \node[note,text=otGreenDark,anchor=north] at (axis cs:4,6.8) {$+4$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:6.1,13) {$+12$};
  \pnt{2}{7} \pnt{6}{19}
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:1.9,7.4) {$A$};
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:5.9,19.4) {$B$};
  \pnt[otGreenDark]{0}{1}
""", [(r"$a = \dfrac{12}{4} = 3$ ; $3 \times 2 + b = 7$, donc $b = 1$", "noteV")], y0=-.8)


def c2_tab():
    s, y = tableau((.9, 3.1, 5.2), 6.0, ["offre", "calcul", "10 entrées"],
                   [["A", r"$21 + 2 \times 10$", vert(r"$41$ €")], ["B", r"$5 \times 10$", r"$50$ €"]],
                   [.62, .62], [["otNavy", "otInk", V], ["otNavy", "otInk", "otInk"]])
    s += notes(0, y - .15, [(r"$41 < 50$ : l'offre A est la moins chère", "noteV")])
    return s


FIGURES["c2_corrige"] = tz(c2_tab())
PC3 = (r"width=5cm, height=4.6cm, xmin=0, xmax=12.5, ymin=0, ymax=68, xtick={1,2,...,12}, ytick={10,20,...,60}, "
       r"xlabel={$n$}, ylabel={prix (\texteuro)}")
FIGURES["c3_corrige"] = graphe(PC3, r"""
  \addplot[courbe, domain=0:12] {21+2*x};
  \addplot[courbeB, domain=0:12] {5*x};
  \node[etiq,text=otNavy,anchor=north] at (axis cs:11,42) {A};
  \node[etiq,text=otOrange!85!black,anchor=east] at (axis cs:9.6,56) {B};
  \lirev{7}{35}
  \pnt[otGreenDark]{7}{35}
""", [(r"$21 + 2n = 5n$, donc $3n = 21$ et $n = 7$", "noteV"), (r"pour $7$ entrées : $35$ € chacune", "noteV")])
FIGURES["c4_corrige"] = tz(pile([r"$a = \dfrac{23 - 12{,}2}{10 - 4} = \dfrac{10{,}8}{6} = 1{,}8$", r"$1{,}8 \times 4 + b = 12{,}2$",
                                 r"$b = 5$ : $f(x) = 1{,}8x + 5$"], ["", r"$b = 12{,}2 - 7{,}2$"], dy=1.35),
                           notes(-2.3, -3.4, [(r"contrôle : $f(10) = 18 + 5 = 23$", "noteV")]))
PC5 = (r"width=4.4cm, height=4.6cm, xmin=0, xmax=16.8, ymin=0, ymax=160, xtick={2,4,...,16}, ytick={20,40,...,140}, "
       r"xlabel={$n$}, ylabel={prix (\texteuro)}")
FIGURES["c5_corrige"] = graphe(PC5, r"""
  \addplot[courbeB, domain=0:16] {9*x};
  \addplot[courbe, domain=0:16] {60+4*x};
  \node[etiq,text=otOrange!85!black,anchor=west] at (axis cs:17,144) {Liberté};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:17,124) {Club};
  \lirev{12}{108}
  \pnt[otGreenDark]{12}{108}
""", [(r"$9n = 60 + 4n$ : $n = 12$, $108$ € chacune", "noteV"), (r"avant $12$ séances : Liberté ; après : Club", "noteV")])

# ====================================================================== épreuve : la recharge
s, W = grille([r"$10$", r"$20$", r"$40$"], [r"$4{,}5$", r"$9$", r"$18$"], entetes=(r"$x$", r"$E(x)$"), w=1.0)
s += [r"\draw[flO] (%s,-.31) to[bend left=50] node[right,text=otOrange!85!black] {$\times\, 0{,}45$} (%s,-.93);" % (f(W + .08), f(W + .08))]
FIGURES["x1_corrige"] = tz(s, notes(0, -1.5, [(r"prix proportionnel : $E(x) = 0{,}45x$", "noteV")]))
PE = (r"width=5cm, height=4.4cm, xmin=0, xmax=64, ymin=0, ymax=34, xtick={10,20,...,60}, ytick={5,10,...,30}, "
      r"xlabel={$x$ (kWh)}, ylabel={prix (\texteuro)}")
FIGURES["x2_corrige"] = graphe(PE.replace("xmax=64", "xmax=44").replace("xtick={10,20,...,60}", "xtick={10,20,30,40}")
                               .replace("ymax=34", "ymax=23.5").replace("ytick={5,10,...,30}", "ytick={5,10,15,20}"), r"""
  \addplot[courbe, domain=0:40] {0.3*x+6};
  \pnt[otGreenDark]{0}{6}
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:1.5,5.4) {$V(0) = 6$};
  \pntv[otOrange!85!black]{0}{0}
""", [(r"la droite ne passe pas par l'origine :", "noteV"), (r"$V$ est affine, pas linéaire ($b = 6$)", "noteV")])
BX3 = r"""
  \addplot[courbe, domain=0:60] {0.45*x};
  \addplot[courbe, domain=0:60] {0.3*x+6};
  \node[etiq,text=otNavy,anchor=north west] at (axis cs:25,8.4) {$(d_1)$};
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:16,11.6) {$(d_2)$};
"""
FIGURES["x3_enonce"] = graphe(PE, BX3)
FIGURES["x3_corrige"] = graphe(PE, BX3 + r"""
  \pnt[otGreenDark]{0}{6} \pnt[otGreenDark]{10}{9} \pnt[otOrange!85!black]{10}{4.5}
""", [(r"$(d_2)$ passe par $(0\ ;\ 6)$ et $(10\ ;\ 9)$ : Volt", "noteV"),
                                (r"$(d_1)$ passe par $(0\ ;\ 0)$ et $(10\ ;\ 4{,}5)$ : Éclair", "noteO")])
FIGURES["x4_corrige"] = tz(pile([r"$0{,}45x = 0{,}3x + 6$", r"$0{,}15x = 6$", r"$x = 40$"], [r"$-\,0{,}3x$ des deux côtés", r"$\div\, 0{,}15$"]),
                           notes(-1.3, -3.05, [(r"$E(40) = V(40) = 18$ €", "noteV")]))
FIGURES["x5_corrige"] = graphe(PE, r"""
  \addplot[courbe, domain=0:60] {0.4*x+3};
  \draw[pas] (axis cs:20,11) -- (axis cs:50,11);
  \draw[pas] (axis cs:50,11) -- (axis cs:50,23);
  \node[note,text=otGreenDark,anchor=north] at (axis cs:35,10.6) {$+30$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:50.8,17) {$+12$};
  \pnt{20}{11} \pnt{50}{23}
  \pnt[otGreenDark]{0}{3}
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:1.5,2.6) {$b = 3$};
""", [(r"$a = \dfrac{12}{30} = 0{,}4$ ; $Z(x) = 0{,}4x + 3$", "noteV")], y0=-.8)
FIGURES["x6_corrige"] = tz(fleche_coef(r"$0{,}45$ €", r"$0{,}36$ €", r"$\times\, 0{,}8$", r"$\times\, 1{,}25$"),
                           notes(-1.1, -1.55, [(r"baisse de $20\,\%$ : $\times\, 0{,}8$", "noteV"),
                                               (r"retour : $\div\, 0{,}8 = \times\, 1{,}25$ ($+\,25\,\%$)", "noteV"),
                                               (r"et non $\times\, 1{,}2$ : $0{,}36 \times 1{,}2 = 0{,}432$", "noteO")]))
FIGURES["x7_corrige"] = tz(pile([r"$0{,}36x = 0{,}3x + 6$", r"$0{,}06x = 6$", r"$x = 100$"], [r"$-\,0{,}3x$ des deux côtés", r"$\div\, 0{,}06$"]),
                           notes(-1.3, -3.05, [(r"contrôle : $36$ € des deux côtés", "noteV")]))
FIGURES["x8_corrige"] = graphe(PE, r"""
  \addplot[courbe, domain=0:60] {0.4*x+3};
  \addplot[courbeB, domain=0:60] {0.3*x+6};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:65,27.4) {Zen};
  \node[etiq,text=otOrange!85!black,anchor=west] at (axis cs:65,23.6) {Volt};
  \lirev{30}{15}
  \pnt[otGreenDark]{30}{15}
""", [(r"intersection $(30\ ;\ 15)$ : avant, Zen ;", "noteV"), (r"après, Volt est moins cher", "noteV")])
DONNEES["tarifs"] = {"E": (0.45, 0), "V": (0.3, 6), "Z": (0.4, 3), "E2": (0.36, 0)}
