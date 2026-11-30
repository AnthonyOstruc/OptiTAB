# -*- coding: utf-8 -*-
"""Figures de la notion 240 (3e : notion de fonction), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Courbes en bleu marine, seconde courbe en orange ; dans les corrigés, les
lectures graphiques (pointillés, points, valeurs lues) sont en vert.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  courbeB/.style={otOrange,line width=1.35pt},
  ligne/.style={otNavy,line width=1.35pt,line join=round},
  lecture/.style={otGreenDark,line width=0.8pt,dash pattern=on 2.5pt off 1.8pt},
  niveau/.style={otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt},
  boite/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,
    minimum width=3.3cm,minimum height=.62cm,inner sep=3pt,text=otInk,align=center},
  fleche/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
}
\pgfplotsset{gm/.style={grid=both, minor grid style={otRule!75,line width=0.35pt}, minor tick length=0pt}}
\newcommand{\lirev}[2]{\draw[lecture] (axis cs:#1,0) -- (axis cs:#1,#2) -- (axis cs:0,#2);}
\newcommand{\lirex}[2]{\draw[lecture] (axis cs:#1,#2) -- (axis cs:#1,0);}
"""

AX = r"\begin{tikzpicture}" + "\n" + r"\begin{axis}[otWeb, gm, "
FIN = "\n\\end{axis}\n\\end{tikzpicture}"


def fig(opts, corps):
    return AX + opts + "]\n" + corps + FIN


FIGURES = {}
XLAB = {}

# ------------------------------------------------------------ schéma x -> f(x)
def machine(entree, nom, regle, sortie, legende, haut=("nombre $x$", "fonction $f$", "image $f(x)$")):
    return r"""
\begin{tikzpicture}[font=\normalsize]
  \node[draw=otNavy,fill=otSky,line width=0.9pt,rounded corners=3pt,
        minimum width=1.1cm,minimum height=0.95cm,text=otNavy] (a) at (0,0) {%s};
  \node[fill=otNavy,rounded corners=4pt,minimum width=2.4cm,minimum height=1.3cm,
        text=white,align=center] (f) at (2.6,0) {%s\\[2pt]%s};
  \node[draw=otGreenDark,fill=otGreen!15,line width=0.9pt,rounded corners=3pt,
        minimum width=1.1cm,minimum height=0.95cm,text=otGreenDark] (r) at (5.2,0) {%s};
  \draw[otMuted,line width=0.9pt,-{Stealth[length=2.6mm]}] (a.east) -- (f.west);
  \draw[otMuted,line width=0.9pt,-{Stealth[length=2.6mm]}] (f.east) -- (r.west);
  \node[note,text=otNavy,anchor=south] at ($(a.north)+(0,0.12)$) {%s};
  \node[note,text=otNavy,anchor=south] at ($(f.north)+(0,0.12)$) {%s};
  \node[note,text=otGreenDark,anchor=south] at ($(r.north)+(0,0.12)$) {%s};
  \node[anchor=north,text=otInk] at ($(f.south)+(0,-0.22)$) {%s};
\end{tikzpicture}
""" % (entree, nom, regle, sortie, haut[0], haut[1], haut[2], legende)


FIGURES["machine_cours"] = machine("$3$", "$f$", r"$\times 2$, puis $+\,1$", "$7$",
                                   r"$f : x \longmapsto 2x + 1$ \quad et \quad $f(3) = 7$")

# ------------------------------------------------------------ programmes de calcul (2282)
def programme(etapes, expressions=None):
    L = [r"\begin{tikzpicture}"]
    dy = 1.05
    for k, e in enumerate(etapes):
        L.append(rf"\node[boite] (b{k}) at (0,{-k*dy:.2f}) {{{e}}};")
        if k:
            L.append(rf"\draw[fleche] (b{k-1}.south) -- (b{k}.north);")
        if expressions and expressions[k]:
            L.append(rf"\node[anchor=west,text=otGreenDark] at ($(b{k}.east)+(.25,0)$) {{{expressions[k]}}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


ETAPES_2282 = ["Choisir un nombre", "Ajouter $3$", "Élever le résultat au carré"]
FIGURES["programme_enonce"] = programme(ETAPES_2282)
FIGURES["programme_corrige"] = programme(ETAPES_2282, ["$x$", "$x + 3$", "$(x + 3)^2$"])

# ------------------------------------------------------------ cours : lecture graphique
# f(x) = x^2 - 4x + 1 : f(5) = 6 ; antécédents de -2 : 1 et 3
FIGURES["cours_lecture"] = fig(
    r"width=7cm, height=7cm, xmin=-1.4, xmax=5.7, ymin=-3.9, ymax=7.4, "
    r"xtick={-1,1,2,3,4,5}, xticklabels={}, ytick={-3,-2,-1,1,2,3,4,5,6,7}, yticklabels={$-3$,$-2$,$-1$,,,,$4$,$5$,$6$,$7$}",
    r"""
  \addplot[courbe, domain=-0.75:5.15, samples=80] {x^2-4*x+1};
  \node[etiq,text=otNavy,anchor=east] at (axis cs:3.9,3.3) {$\mathcal{C}_f$};
  \lirev{5}{6}
  \pnt[otGreenDark]{5}{6}
  \node[note,text=otGreenDark,anchor=east,align=right] at (axis cs:3.9,6.6) {image de $5$ : $f(5) = 6$};
  \draw[niveau] (axis cs:-1.3,-2) -- (axis cs:5.6,-2);
  \lirex{1}{-2} \lirex{3}{-2}
  \pnt[otGreenDark]{1}{-2} \pnt[otGreenDark]{3}{-2}
  \node[note,text=otGreenDark,anchor=north west,align=left] at (axis cs:3.45,-2.3) {antécédents\\de $-2$ : $1$ et $3$};
""")
XLAB["cours_lecture"] = [(-1, "c", "-1"), (1, "h", "1"), (2, "c", "2"), (3, "h", "3"), (4, "c", "4"), (5, "c", "5")]

# ------------------------------------------------------------ 2280 : f(x) = -x^2 + 2x + 3 sur [-2 ; 4]
P80 = (r"width=6.8cm, height=7.2cm, xmin=-2.6, xmax=4.7, ymin=-5.8, ymax=5.2, "
       r"xtick={-2,-1,1,2,3,4}, xticklabels={}, ytick={-5,-4,-3,-2,-1,1,2,3,4,5}, yticklabels={$-5$,$-4$,$-3$,$-2$,,$1$,,,$4$,$5$}")  # 30/11 : sans le -1 vertical, collé au -1 horizontal
B80 = r"""
  \addplot[courbe, domain=-2:4, samples=80] {-x^2+2*x+3};
  \pnt{-2}{-5} \pnt{4}{-5}
  \node[etiq,text=otNavy,anchor=west] at (axis cs:2.6,3.6) {$\mathcal{C}_f$};
"""
FIGURES["lecture_2280_enonce"] = fig(P80, B80)
FIGURES["lecture_2280_corrige"] = fig(P80, B80 + r"""
  \lirev{4}{-5}
  \pnt[otGreenDark]{4}{-5}
  \draw[niveau] (axis cs:-2.5,3) -- (axis cs:2.9,3);
  \lirex{0}{3} \lirex{2}{3}
  \pnt[otGreenDark]{0}{3} \pnt[otGreenDark]{2}{3}
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:-2.5,3.15) {$y = 3$};
""")
# 30/11 : -1 et 3 du côté où la courbe ne passe pas (en bas à droite de -1, en bas à gauche de 3)
XLAB["lecture_2280_enonce"] = [(-2, "h", "-2"), (-1, "d", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "g", "3"), (4, "h", "4")]
XLAB["lecture_2280_corrige"] = XLAB["lecture_2280_enonce"]

# ------------------------------------------------------------ 2283 : ligne brisée
P83 = (r"width=7.4cm, height=5.6cm, xmin=-4.8, xmax=3.8, ymin=-1.9, ymax=4.6, "
       r"xtick={-4,-3,-2,-1,1,2,3}, xticklabels={}, ytick={-1,1,2,3,4}, yticklabels={$-1$,,$2$,$3$,$4$}")
B83 = r"""
  \draw[ligne] (axis cs:-4,0) -- (axis cs:-1,3) -- (axis cs:1,-1) -- (axis cs:3,1);
  \pnt{-4}{0} \pnt{-1}{3} \pnt{1}{-1} \pnt{3}{1}
  \node[etiq,text=otNavy,anchor=south] at (axis cs:-2.9,2.1) {$\mathcal{C}_f$};
"""
FIGURES["brisee_enonce"] = fig(P83, B83)
FIGURES["brisee_corrige"] = fig(P83, B83 + r"""
  \draw[niveau] (axis cs:-4.7,1) -- (axis cs:3.7,1);
  \lirex{-3}{1} \lirex{3}{1}
  \pnt[otGreenDark]{-3}{1} \pnt[otGreenDark]{0}{1} \pnt[otGreenDark]{3}{1}
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:1.5,1.15) {$y = 1$};
""")
XLAB["brisee_enonce"] = [(-4, "g", "-4"), (-3, "c", "-3"), (-2, "c", "-2"), (-1, "c", "-1"), (1, "h", "1"), (2, "c", "2"), (3, "c", "3")]
XLAB["brisee_corrige"] = [(-4, "g", "-4"), (-3, "c", "-3"), (-2, "c", "-2"), (-1, "c", "-1"), (1, "h", "1"), (2, "c", "2"), (3, "c", "3")]

# ------------------------------------------------------------ 2285 : deux droites f(x) = x + 2, g(x) = 2x - 1
P85 = (r"width=6.8cm, height=7.4cm, xmin=-1.6, xmax=6.4, ymin=-1.7, ymax=11.2, "
       r"xtick={-1,1,2,3,4,5,6}, xticklabels={}, ytick={-1,1,2,3,4,5,6,7,8,9,10,11}, "
       r"yticklabels={,,$2$,,$4$,,$6$,,$8$,,$10$,}")
B85 = r"""
  \addplot[courbe, domain=-1.5:6.3] {x+2};
  \addplot[courbeB, domain=-0.3:6.05] {2*x-1};
  \node[etiq,text=otNavy,anchor=north west] at (axis cs:5.2,7.0) {$\mathcal{C}_f$};
  \node[etiq,text=otOrange!85!black,anchor=east] at (axis cs:4.95,10.3) {$\mathcal{C}_g$};
"""
FIGURES["droites_enonce"] = fig(P85, B85)
FIGURES["droites_corrige"] = fig(P85, B85 + r"""
  \lirev{3}{5}
  \pnt[otGreenDark]{3}{5}
  \node[note,text=otGreenDark,anchor=west] at (axis cs:3.25,4.7) {$(3\ ;\ 5)$};
""")
XLAB["droites_enonce"] = [(-1, "c", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "c", "3"), (4, "c", "4"), (5, "c", "5"), (6, "c", "6")]
XLAB["droites_corrige"] = XLAB["droites_enonce"]

# ------------------------------------------------------------ 2286 : tableau -> courbe, f(x) = 4 - x^2
P86 = (r"width=6.4cm, height=7cm, xmin=-3.6, xmax=3.6, ymin=-5.8, ymax=5.0, "
       r"xtick={-3,-2,-1,1,2,3}, xticklabels={}, ytick={-5,-4,-3,-2,-1,1,2,3,4}, yticklabels={$-5$,$-4$,$-3$,$-2$,$-1$,$1$,$2$,$3$,}")
FIGURES["tableau_courbe_corrige"] = fig(P86, r"""
  \addplot[courbe, domain=-3:3, samples=80] {4-x^2};
  \pnt[otGreenDark]{-3}{-5} \pnt[otGreenDark]{-2}{0} \pnt[otGreenDark]{-1}{3} \pnt[otGreenDark]{0}{4}
  \pnt[otGreenDark]{1}{3} \pnt[otGreenDark]{2}{0} \pnt[otGreenDark]{3}{-5}
  \node[etiq,text=otNavy,anchor=west] at (axis cs:1.6,2.6) {$\mathcal{C}_f$};
""")
# 30/11 : -2 et 2 hors de la courbe (au-dessus, la courbe passait dessus)
XLAB["tableau_courbe_corrige"] = [(-3, "c", "-3"), (-2, "d", "-2"), (-1, "c", "-1"), (1, "c", "1"), (2, "g", "2"), (3, "c", "3")]

# ------------------------------------------------------------ 2288 : f(x) = x^2 - 2x - 3 sur [-2 ; 4]
P88 = (r"width=6.8cm, height=7.2cm, xmin=-2.7, xmax=4.7, ymin=-5.2, ymax=6.0, "
       r"xtick={-2,-1,1,2,3,4}, xticklabels={}, ytick={-5,-4,-3,-2,-1,1,2,3,4,5}, yticklabels={$-5$,$-4$,,,$-1$,$1$,$2$,$3$,$4$,$5$}")
B88 = r"""
  \addplot[courbe, domain=-2:4, samples=80] {x^2-2*x-3};
  \pnt{-2}{5} \pnt{4}{5}
  \node[etiq,text=otNavy,anchor=east] at (axis cs:3.25,3.6) {$\mathcal{C}_f$};
"""
FIGURES["courbe_2288_enonce"] = fig(P88, B88)
FIGURES["courbe_2288_corrige"] = fig(P88, B88 + r"""
  \lirev{4}{5}
  \pnt[otGreenDark]{4}{5}
  \draw[niveau] (axis cs:-2.6,-3) -- (axis cs:4.6,-3);
  \lirex{0}{-3} \lirex{2}{-3}
  \pnt[otGreenDark]{0}{-3} \pnt[otGreenDark]{2}{-3}
  \pnt[otGreenDark]{-1}{0} \pnt[otGreenDark]{3}{0}
  \node[note,text=otGreenDark,anchor=north east] at (axis cs:4.6,-3.15) {$y = -3$};
""")
XLAB["courbe_2288_enonce"] = [(-2, "c", "-2"), (-1, "g", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "d", "3"), (4, "c", "4")]
XLAB["courbe_2288_corrige"] = XLAB["courbe_2288_enonce"]

# ------------------------------------------------------------ 2292 : distance au départ en fonction du temps
P92 = (r"width=7.2cm, height=5.2cm, xmin=0, xmax=29.5, ymin=0, ymax=690, "
       r"xtick={5,10,15,20,25}, ytick={100,200,300,400,500,600}, "
       r"xlabel={$t$ (min)}, ylabel={$d$ (m)}")
B92 = r"""
  \draw[ligne] (axis cs:0,0) -- (axis cs:10,600) -- (axis cs:15,600) -- (axis cs:27,0);
  \pnt{0}{0} \pnt{10}{600} \pnt{15}{600} \pnt{27}{0}
"""
FIGURES["promenade_enonce"] = fig(P92, B92)
FIGURES["promenade_corrige"] = fig(P92, B92 + r"""
  \node[note,text=otGreenDark,anchor=west,align=left] at (axis cs:6.6,140) {aller\\$60$ m/min};
  \node[note,text=otGreenDark,anchor=north] at (axis cs:12.5,560) {pause};
  \node[note,text=otGreenDark,anchor=east,align=right] at (axis cs:19.6,140) {retour\\$50$ m/min};
  \draw[otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (axis cs:0,300) -- (axis cs:24,300);
  \draw[otGreenDark,line width=0.8pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:5,300) -- (axis cs:5,0);
  \draw[otGreenDark,line width=0.8pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:21,300) -- (axis cs:21,0);
  \fill[otGreenDark] (axis cs:5,300) circle (2.1pt);
  \fill[otGreenDark] (axis cs:21,300) circle (2.1pt);
  \node[note,text=otGreenDark,anchor=south] at (axis cs:13,305) {$d = 300$};
""")


# ------------------------------------------------------------------ reprise des schémas (17/11)
# h(x) = x^2 : 9 a deux antécédents, 0 un seul, -4 aucun
FIGURES["cours_antecedents_carre"] = fig(
    r"width=7.2cm, height=7cm, xmin=-4.4, xmax=4.4, ymin=-5.2, ymax=11.5, "
    r"xtick={-4,-3,-2,-1,1,2,3,4}, xticklabels={}, ytick={-4,-2,2,4,6,8,9,10}, yticklabels={$-4$,$-2$,$2$,$4$,$6$,,$9$,}",
    r"""
  \addplot[courbe, domain=-3.35:3.35, samples=80] {x^2};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:3.3,6.8) {$y = x^2$};
  \draw[niveau] (axis cs:-4.3,9) -- (axis cs:4.3,9);
  \lirex{-3}{9} \lirex{3}{9}
  \pnt[otGreenDark]{-3}{9} \pnt[otGreenDark]{3}{9}
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:-4.3,9.2) {deux antécédents};
  \pnt[otGreenDark]{0}{0}
  \draw[otGreenDark,line width=0.5pt] (axis cs:0.5,-1.25) -- (axis cs:0.06,-0.06);
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:0.45,-1.2) {$0$ : un seul};
  \draw[otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (axis cs:-4.3,-4) -- (axis cs:4.3,-4);
  \node[note,text=otOrange!85!black,anchor=south] at (axis cs:0,-3.85) {$-4$ : aucun point, aucun antécédent};
""")
XLAB["cours_antecedents_carre"] = [(-4, "c", "-4"), (-3, "c", "-3"), (-2, "c", "-2"), (-1, "c", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "c", "3"), (4, "c", "4")]


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _pile(etapes, ops, coul_fin="otGreenDark", dy=1.2):
    s = []
    for i, e in enumerate(etapes):
        c = coul_fin if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};" % (c, c, i, _f(-dy * i), e))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if o:
            s.append(r"\node[anchor=west,text=%s,font=%s] at (.25,%s) {%s};" % (ORANGE, PETIT, _f(-dy * i - dy / 2), o))
    return _tz(*s)


def _branches(haut, g1, g2, d1, d2):
    return _tz(r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (h) at (0,0) {%s};" % haut,
               r"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,inner sep=4pt,text=otInk] (g) at (-2.1,-1.3) {%s};" % g1,
               r"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,inner sep=4pt,text=otInk] (d) at (2.1,-1.3) {%s};" % d1,
               r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (g2) at (-2.1,-2.6) {%s};" % g2,
               r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (d2) at (2.1,-2.6) {%s};" % d2,
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (g.north);",
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (d.north);",
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (g.south) -- (g2.north);",
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (d.south) -- (d2.north);",
               r"\node[text=%s] at (0,-1.3) {ou};" % ORANGE)


def _fleches(couples, titre=None, gauche="nombres de départ", droite="images", barres=(), dy=.75):
    """Diagramme en flèches : couples = [(a, b, couleur)] ; barres = indices des flèches barrées (impossibles)."""
    gs = sorted({a for a, _, _ in couples}, key=lambda t: [a for a, _, _ in couples].index(t))
    ds = sorted({b for _, b, _ in couples}, key=lambda t: [b for _, b, _ in couples].index(t))
    s = [r"\draw[otNavy,line width=.8pt,rounded corners=8pt] (-.6,.55) rectangle (.6,%s);" % _f(-dy * len(gs) + .2),
         r"\draw[otGreenDark,line width=.8pt,rounded corners=8pt] (3.4,.55) rectangle (4.6,%s);" % _f(-dy * len(ds) + .2),
         r"\node[anchor=south,text=otNavy,font=%s] at (0,.6) {%s};" % (PETIT, gauche),
         r"\node[anchor=south,text=otGreenDark,font=%s] at (4,.6) {%s};" % (PETIT, droite)]
    for i, a in enumerate(gs):
        s.append(r"\node[text=otInk] (g%d) at (0,%s) {$%s$};" % (i, _f(-dy * i), a))
    for j, b in enumerate(ds):
        s.append(r"\node[text=otInk] (d%d) at (4,%s) {$%s$};" % (j, _f(-dy * j), b))
    for k, (a, b, coul) in enumerate(couples):
        i, j = gs.index(a), ds.index(b)
        s.append(r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (g%d.east) -- (d%d.west);" % (coul, i, j))
        if k in barres:
            ym = -dy * (i + j) / 2
            s.append(r"\draw[%s,line width=1.4pt] (1.8,%s) -- (2.2,%s) (1.8,%s) -- (2.2,%s);" % (ORANGE, _f(ym - .2), _f(ym + .2), _f(ym + .2), _f(ym - .2)))
    if titre:
        s.append(r"\node[anchor=north,text=otInk,align=center] at (2,%s) {%s};" % (_f(-dy * max(len(gs), len(ds)) + .05), titre))
    return _tz(*s)


def _repere(x0, x1, y0, y1, U, V, xt=(), yt=()):
    s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (_f(x0 * U), _f(x1 * U)),
         r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,%s) -- (0,%s);" % (_f(y0 * V), _f(y1 * V))]
    for k in xt:
        s += [r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (_f(k * U), _f(k * U)),
              r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%s$};" % (PETIT, _f(k * U), _f(k).replace(".", "{,}"))]
    for k in yt:
        s += [r"\draw[otMuted,line width=.5pt] (-.06,%s) -- (.06,%s);" % (_f(k * V), _f(k * V)),
              r"\node[anchor=east,text=otMuted,font=%s] at (-.08,%s) {$%s$};" % (PETIT, _f(k * V), _f(k).replace(".", "{,}"))]
    return s


def _trace(expr, a, b, U, V, coul="otNavy"):
    return r"\draw[%s,line width=1.3pt,domain=%s:%s,samples=80,smooth] plot ({\x*%s},{(%s)*%s});" % (coul, _f(a), _f(b), _f(U), expr, _f(V))


def _pt(x, y, U, V, coul, txt=None, ancre="south west"):
    s = [r"\fill[%s] (%s,%s) circle (2.5pt);" % (coul, _f(x * U), _f(y * V))]
    if txt:
        s.append(r"\node[anchor=%s,text=%s,font=%s] at (%s,%s) {%s};" % (ancre, coul, PETIT, _f(x * U), _f(y * V), txt))
    return s


def _horiz(y, x0, x1, U, V, coul, txt=None):
    s = [r"\draw[%s,line width=.8pt,dash pattern=on 4pt off 2.5pt] (%s,%s) -- (%s,%s);" % (coul, _f(x0 * U), _f(y * V), _f(x1 * U), _f(y * V))]
    if txt:
        s.append(r"\node[anchor=west,text=%s,font=%s] at (%s,%s) {%s};" % (coul, PETIT, _f(x1 * U + .05), _f(y * V), txt))
    return s


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_fleches"] = _fleches([("3", "7", "otNavy"), ("0", "1", "otNavy"), ("-1", "-1", "otNavy"), ("4", "9", "otNavy")],
                                       titre=r"$f : x \longmapsto 2x + 1$ : chaque nombre a une seule image")
FIGURES["tr_cours_calcul_image"] = _pile([r"$g(x) = x^2 - 3x$", r"$g(-2) = (-2)^2 - 3 \times (-2)$", r"$g(-2) = 4 + 6 = 10$"],
                                         [r"on remplace $x$ par $(-2)$", r"puissance, puis produit"])
FIGURES["tr_cours_antecedent"] = _pile([r"$2x + 1 = 9$", r"$2x = 8$", r"$x = 4$"], [r"$-1$ des deux côtés", r"$\div 2$ des deux côtés"])
_U, _V = .9, .35
_s = _repere(-.6, 5.8, -3.6, 7.2, _U, _V, xt=(1, 2, 3, 4, 5), yt=(-3, -2, 2, 4, 6))
for _x, _y in ((1, -2), (2, -3), (3, -2), (4, 1), (5, 6)):
    _s += _pt(_x, _y, _U, _V, "otGreenDark")
_s += [r"\node[anchor=east,text=otGreenDark,font=%s] at (%s,%s) {$(5\ ;\ 6)$};" % (PETIT, _f(4.9 * _U), _f(6 * _V)),
       r"\node[anchor=north,text=otGreenDark,font=%s] at (%s,%s) {$(2\ ;\ -3)$};" % (PETIT, _f(2 * _U), _f(-3.2 * _V)),
       r"\node[anchor=north,text=otMuted,font=%s] at (%s,%s) {chaque colonne du tableau donne un point $(x\ ;\ f(x))$};" % (PETIT, _f(2.6 * _U), _f(-4.4 * _V))]
FIGURES["tr_cours_tableau_points"] = _tz(*_s)
_s = _repere(-.9, 5.8, -3.6, 7.6, _U, _V, xt=(1, 2, 3, 4, 5), yt=(-3, 4, 6))
_s.append(_trace(r"(\x)*(\x)-4*(\x)+1", -.6, 5.2, _U, _V))
_s += _pt(5, 6, _U, _V, "otGreenDark", r"$A$", "south east")
_s += _pt(2, 1, _U, _V, ORANGE, r"$B$", "south")
_s += _pt(2, -3, _U, _V, "otNavy")
_s.append(r"\node[anchor=west,text=otInk,font=%s,align=left] at (%s,%s) {\textcolor{otGreenDark}{$A(5\ ;\ 6)$ : $f(5) = 6$, sur la courbe}\\\textcolor{otOrange!85!black}{$B(2\ ;\ 1)$ : $f(2) = -3 \neq 1$, hors de la courbe}};" % (PETIT, _f(-.6 * _U), _f(-5.0 * _V)))
FIGURES["tr_cours_point_courbe"] = _tz(*_s)

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2275"] = machine("$x$", "$f$", r"$\times 3$, puis $-\,4$", "?", r"$f : x \longmapsto 3x - 4$")
FIGURES["tr_en2279"] = machine("?", "$h$", r"$\times 5$, puis $+\,2$", "$17$", r"on connaît l’image : on cherche le nombre de départ", haut=("nombre $x$", "fonction $h$", "image $h(x)$"))
_U, _V = .55, .18
_s = _repere(-4.6, 4.8, -1.5, 18, _U, _V, xt=(-4, -2, 2, 4), yt=(4, 8, 12, 16))
_s.append(_trace(r"(\x)*(\x)", -4.2, 4.2, _U, _V))
_s.append(r"\node[anchor=west,text=otNavy,font=%s] at (%s,%s) {$y = x^2$};" % (PETIT, _f(4.25 * _U), _f(17 * _V)))
FIGURES["tr_en2284"] = _tz(*_s)
# 30/11 : à l'échelle (rayon √(0,8/π) ≈ 0,50 m pour 1,5 m de haut : 0,875 pour 2,6) ; moitié arrière du fond en pointillés
FIGURES["tr_en2289"] = _tz(
    r"\fill[otSky] (0,0) rectangle (1.75,1.6);", r"\fill[otSky!70] (.875,1.6) ellipse (.875 and .22);",
    r"\fill[otSky!80!otNavy!25] (.875,0) ellipse (.875 and .22);", r"\fill[otSky] (0,0) rectangle (1.75,1.6);",
    r"\draw[otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt] (1.75,0) arc[start angle=0,end angle=180,x radius=.875,y radius=.22];",
    r"\draw[otNavy,line width=.6pt] (.875,1.6) ellipse (.875 and .22);",
    r"\draw[otNavy,line width=.9pt] (.875,2.6) ellipse (.875 and .22);",
    r"\draw[otNavy,line width=.9pt] (0,2.6) -- (0,0) arc[start angle=180,end angle=360,x radius=.875,y radius=.22] -- (1.75,2.6);",
    r"\draw[cote] (2.15,0) -- (2.15,1.6);", r"\node[anchor=west,text=%s] at (2.25,.8) {$h$};" % ORANGE,
    r"\draw[cote] (-.4,0) -- (-.4,2.6);", r"\node[anchor=east,text=otInk] at (-.5,1.3) {$1{,}5$ m};",
    r"\node[anchor=north,text=otNavy,font=%s] at (.875,-.4) {base : $0{,}8$ m²};" % PETIT)
FIGURES["tr_en2290"] = _tz(r"\node[fill=otNavy,text=white,font=\Large\bfseries,minimum size=1.1cm,rounded corners=3pt] at (0,0) {P};",
                           r"\node[anchor=west,draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=6pt,align=left,text=otInk] at (.9,0) {$2$ € par heure commencée\\maximum $10$ € par jour};")
FIGURES["tr_en2294"] = _tz(r"\filldraw[fill=otMuted!25,draw=otNavy,line width=.8pt] (0,0) rectangle (1.0,4.0);",
                           r"\draw[otMuted,line width=1pt] (-1,0) -- (4.2,0);", r"\fill[%s] (1.4,4.15) circle (.15);" % ORANGE,
                           r"\draw[%s,line width=.7pt,dash pattern=on 2pt off 2pt,-{Stealth[length=2mm]}] (1.4,3.9) -- (1.4,.2);" % ORANGE,
                           r"\draw[cote] (2.0,0) -- (2.0,4.0);", r"\node[coteTexte] at (2.0,2.0) {$80$ m};",
                           r"\node[anchor=west,text=otNavy,font=%s] at (2.5,3.0) {$h(t) = 80 - 5t^2$};" % PETIT)
FIGURES["tr_en2295"] = _tz(r"\node[draw=otNavy,line width=.9pt,rounded corners=4pt,inner sep=6pt,align=center,text=otInk] at (0,0) {\textcolor{otNavy}{offre A}\\[2pt]$3$ € d’inscription\\$+\ 2$ € par jeu};",
                           r"\node[draw=%s,line width=.9pt,rounded corners=4pt,inner sep=6pt,align=center,text=otInk] at (4.2,0) {\textcolor{%s}{offre B}\\[2pt]$7$ € d’inscription\\$+\ 1$ € par jeu};" % (ORANGE, ORANGE))

# ---------------------------------------------------------------- corrigés
FIGURES["tr2275_q1"] = _fleches([("0", "-4", "otNavy"), ("2", "2", "otNavy")], titre=r"$f(0) = -4$ ; $f(2) = 2$")
FIGURES["tr2275_q4"] = _fleches([("-3", "-13", "otGreenDark")], gauche="antécédent", droite="image", titre=r"$-13$ est l’image de $-3$")
_s = []
for _j, (_x, _y) in enumerate((("x", "f(x)"), ("-2", "5"), ("0", "1"), ("1", "-1"), ("3", "1"), ("4", "5"))):
    _X = _j * 1.0
    _h = _y == "1"
    for _i, _v in enumerate((_x, _y)):
        _fond = "otGreen!35" if (_h and _j) else ("otSky" if _j == 0 else "white")
        _s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (_fond, _f(_X), _f(-_i * .6), _f(_X + 1.0), _f(-_i * .6 + .6)))
        _s.append(r"\node[text=otInk] at (%s,%s) {$%s$};" % (_f(_X + .5), _f(-_i * .6 + .3), _v))
_s.append(r"\node[anchor=north,text=otGreenDark] at (3,-.75) {$f(0) = 1$ et $f(3) = 1$ : $0$ et $3$ sont des antécédents de $1$};")
FIGURES["tr2276_q3"] = _tz(*_s)
FIGURES["tr2277_q2"] = _fleches([("4", "7", "otGreenDark")], gauche="antécédent de $7$", droite="image de $4$", titre=r"$g(4) = 7$")
FIGURES["tr2277_q3"] = _fleches([("-1", "7", "otGreenDark"), ("4", "7", "otGreenDark")], titre=r"deux nombres peuvent avoir la même image : possible")
FIGURES["tr2277_q5"] = _fleches([("2", "3", ORANGE), ("2", "6", ORANGE)], barres=(1,), titre=r"un nombre a une seule image : impossible")
_U, _V = .55, .28
_s = _repere(-3.8, 4.2, -2.6, 9.4, _U, _V, xt=(-3, -2, 2, 3), yt=(2, 4, 7))
_s.append(_trace(r"(\x)*(\x)-2", -3.3, 3.3, _U, _V))
_s += _pt(3, 7, _U, _V, "otGreenDark", r"$A$", "north west")
_s += _pt(-2, 1, _U, _V, ORANGE, r"$B$", "east")
_s += _pt(-2, 2, _U, _V, "otNavy")
_s.append(r"\node[anchor=north,text=otInk,font=%s,align=left] at (0,%s) {\textcolor{otGreenDark}{$f(3) = 7$ : $A(3\ ;\ 7)$ est sur la courbe}\\\textcolor{otOrange!85!black}{$f(-2) = 2 \neq 1$ : $B(-2\ ;\ 1)$ n’y est pas}};" % (PETIT, _f(-3.0 * _V)))
FIGURES["tr2278_q2"] = _tz(*_s)
_s = _repere(-3.8, 4.2, -2.6, 9.4, _U, _V, xt=(-3, -2, 2, 3), yt=(2, 4))
_s.append(_trace(r"(\x)*(\x)-2", -3.3, 3.3, _U, _V))
_s += _horiz(7, -3.6, 3.6, _U, _V, "otGreenDark")
_s += _pt(3, 7, _U, _V, "otGreenDark", r"$A$", "north west")
_s += _pt(-3, 7, _U, _V, "otGreenDark", r"$C$", "north east")
_s.append(r"\node[anchor=north,text=otGreenDark,font=%s,align=center] at (0,%s) {$f(-3) = f(3) = 7$ : $A(3\ ;\ 7)$ et $C(-3\ ;\ 7)$ sont sur la courbe,\\symétriques par rapport à l’axe des ordonnées};" % (PETIT, _f(-3.0 * _V)))
FIGURES["tr2278_q4"] = _tz(*_s)
FIGURES["tr2279_q2"] = _pile([r"$5x + 2 = 17$", r"$5x = 15$", r"$x = 3$"], [r"$-2$ des deux côtés", r"$\div 5$ des deux côtés"])
FIGURES["tr2279_q4"] = _pile([r"$5x + 2 = 0$", r"$5x = -2$", r"$x = -\dfrac{2}{5}$"], [r"$-2$ des deux côtés", r"$\div 5$ des deux côtés"], dy=1.45)
FIGURES["tr2282_q5"] = _branches(r"$(x + 3)^2 = 25$", r"$x + 3 = 5$", r"$x = 2$", r"$x + 3 = -5$", r"$x = -8$")
_U, _V = .55, .18
_s = _repere(-4.6, 4.8, -1.5, 18, _U, _V, xt=(-4, -2, 2, 4), yt=(4, 8, 12))
_s.append(_trace(r"(\x)*(\x)", -4.2, 4.2, _U, _V))
_s += _horiz(16, -4.6, 4.6, _U, _V, "otGreenDark", r"$y = 16$")
_s += _pt(-4, 16, _U, _V, "otGreenDark") + _pt(4, 16, _U, _V, "otGreenDark")
_s.append(r"\node[anchor=north,text=otGreenDark] at (0,%s) {antécédents de $16$ : $-4$ et $4$};" % _f(-2 * _V - .2))
FIGURES["tr2284_q1"] = _tz(*_s)
_s = _repere(-4.6, 4.8, -5, 18, _U, _V, xt=(-4, -2, 2, 4), yt=(4, 8, 12, 16))
_s.append(_trace(r"(\x)*(\x)", -4.2, 4.2, _U, _V))
_s += _horiz(9, -4.6, 4.6, _U, _V, "otGreenDark", r"$b > 0$ : deux")
_s += _pt(-3, 9, _U, _V, "otGreenDark") + _pt(3, 9, _U, _V, "otGreenDark")
_s += _pt(0, 0, _U, _V, ORANGE)
_s.append(r"\node[anchor=west,text=%s,font=%s] at (%s,0) {$b = 0$ : un seul};" % (ORANGE, PETIT, _f(4.95 * _U)))
_s += _horiz(-4, -4.6, 4.6, _U, _V, "otRed!75!black", r"$b < 0$ : aucun")
FIGURES["tr2284_q5"] = _tz(*_s)
_s = []
for _i, (_a, _b) in enumerate((("", r"\textbf{A}"), ("1", r"$x$"), ("2", r"$-3$"), ("3", r"$-2$"))):
    pass
_rows = [("", "A", "B"), ("1", "x", "f(x)"), ("2", "-3", "=4-A2^2"), ("3", "-2", "=4-A3^2")]
for _i, _r in enumerate(_rows):
    for _j, _v in enumerate(_r):
        _w = (.7, 1.3, 2.4)[_j]
        _x0 = (0, .7, 2.0)[_j]
        _fond = "otMuted!18" if (_i == 0 or _j == 0) else ("otGreen!30" if (_i == 2 and _j == 2) else "white")
        _s.append(r"\filldraw[fill=%s,draw=otMuted,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (_fond, _f(_x0), _f(-_i * .55), _f(_x0 + _w), _f(-_i * .55 + .55)))
        _txt = (r"\texttt{%s}" % _v.replace("^", r"\^{}")) if _v.startswith("=") else (r"$%s$" % _v if _v and _i > 0 and _j > 0 else _v)
        _s.append(r"\node[text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(_x0 + _w / 2), _f(-_i * .55 + .275), _txt))
_s.append(r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (4.6,-.85) {en B2 : \texttt{=4-A2\^{}2}\\puis on étire vers le bas};" % PETIT)
FIGURES["tr2286_q2"] = _tz(*_s)
FIGURES["tr2287_q2"] = _tz(r"\draw[otNavy,line width=1.2pt] (0,0) circle (1.2);",
                           r"\draw[%s,line width=.8pt,dash pattern=on 4pt off 2.5pt] (.6,-1.7) -- (.6,1.7);" % ORANGE,
                           r"\fill[%s] (.6,1.039) circle (2.5pt);" % ORANGE, r"\fill[%s] (.6,-1.039) circle (2.5pt);" % ORANGE,
                           r"\node[anchor=west,text=%s,font=%s,align=left] at (1.7,.2) {deux points de même abscisse :\\ce nombre aurait deux images,\\ce n’est pas une fonction};" % (ORANGE, PETIT))
_U, _V = .6, .6
_s = _repere(-3.5, 3.7, -.6, 3.2, _U, _V, xt=(-3, -2, -1, 1, 2, 3), yt=(1,))
_s.append(r"\node[anchor=west,text=otGreenDark,font=%s] at (%s,%s) {$y = 2$};" % (PETIT, _f(3.35 * _U), _f(2 * _V)))
_s.append(r"\draw[otGreenDark,line width=1.3pt] (%s,%s) -- (%s,%s);" % (_f(-3.3 * _U), _f(2 * _V), _f(3.3 * _U), _f(2 * _V)))
_s.append(r"\node[anchor=north,text=otGreenDark,font=%s] at (%s,%s) {$f(x) = 2$ pour tout $x$ : une fonction constante};" % (PETIT, _f(0), _f(-.75 * _V)))
FIGURES["tr2287_q4"] = _tz(*_s)
_U, _V = 3.2, 2.2
_s = _repere(0, 1.75, 0, 1.45, _U, _V, xt=(.5, 1, 1.2, 1.5), yt=(.4, .8, .96, 1.2))
_s.append(r"\draw[otNavy,line width=1.3pt] (0,0) -- (%s,%s);" % (_f(1.5 * _U), _f(1.2 * _V)))
_s.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 2.5pt off 1.8pt] (%s,0) -- (%s,%s) -- (0,%s);" % (_f(1.2 * _U), _f(1.2 * _U), _f(.96 * _V), _f(.96 * _V)))
_s += _pt(1.2, .96, _U, _V, "otGreenDark")
_s += [r"\node[anchor=west,text=otMuted,font=%s] at (%s,0) {$h$ (m)};" % (PETIT, _f(1.78 * _U)),
       r"\node[anchor=south west,text=otMuted,font=%s] at (.05,%s) {$V$ (m³)};" % (PETIT, _f(1.45 * _V)),
       r"\node[anchor=west,text=otGreenDark,font=%s] at (%s,%s) {$V(1{,}2) = 0{,}96$ m³ $= 960$ L};" % (PETIT, _f(.15 * _U), _f(1.3 * _V))]
FIGURES["tr2289_q3"] = _tz(*_s)
_s = []
for _k, (_lab, _v, _t, _c) in enumerate(((r"contenance", 1200, r"$V(1{,}5) = 1{,}2$ m³ $= 1\,200$ L", "otNavy!55"), (r"demandé", 1500, r"$1\,500$ L", "otOrange!60"))):
    _y = -_k * .75
    _s += [r"\node[anchor=east,text=otInk] at (-.15,%s) {%s};" % (_f(_y + .2), _lab), r"\fill[%s] (0,%s) rectangle (%s,%s);" % (_c, _f(_y), _f(_v * .0035), _f(_y + .42)),
           r"\node[anchor=west,text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(_v * .0035 + .1), _f(_y + .2), _t)]
_s.append(r"\node[anchor=north,text=otGreenDark] at (2.6,-1.0) {$1\,500 > 1\,200$ : impossible};")
FIGURES["tr2289_q5"] = _tz(*_s)
_s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.2,0) -- (7.6,0);", r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,-.2) -- (0,3.2);"]
for _n in range(1, 11):
    _p = min(2 * _n, 10)
    _x = _n * .68
    _s.append(r"\fill[%s] (%s,0) rectangle (%s,%s);" % ("otGreen!60" if _p == 10 else "otNavy!50", _f(_x - .22), _f(_x + .22), _f(_p * .26)))
    _s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%d$};" % (PETIT, _f(_x), _n))
for _y in (2, 4, 6, 8, 10):
    _s.append(r"\node[anchor=east,text=otMuted,font=%s] at (-.08,%s) {$%d$};" % (PETIT, _f(_y * .26), _y))
_s.append(r"\draw[%s,line width=.8pt,dash pattern=on 4pt off 2.5pt] (0,%s) -- (7.3,%s);" % (ORANGE, _f(7 * .26), _f(7 * .26)))
_s.append(r"\node[anchor=west,text=%s,font=%s] at (7.35,%s) {$7$ € : jamais};" % (ORANGE, PETIT, _f(7 * .26)))
_s.append(r"\node[anchor=north,text=otGreenDark] at (3.7,-.55) {$10$ € pour $n = 5$ à $12$ ; aucun antécédent pour $7$};")
FIGURES["tr2290_q4"] = _tz(*_s)
FIGURES["tr2291_q1"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (4.2,2.0);",
                           r"\draw[cote] (0,-.3) -- (4.2,-.3);", r"\node[coteTexte] at (2.1,-.3) {$x$};",
                           r"\draw[cote] (-.3,0) -- (-.3,2.0);", r"\node[anchor=east,text=otGreenDark] at (-.4,1.0) {$20 - x$};",
                           r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (4.6,1.0) {$x + (20 - x) = 20$ :\\le demi-périmètre};" % PETIT)
FIGURES["tr2291_q4"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (.6,3.4);",
                           r"\node[anchor=north,text=otInk,font=%s] at (.3,-.08) {$3$};" % PETIT, r"\node[anchor=east,text=otInk,font=%s] at (-.08,1.7) {$17$};" % PETIT,
                           r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (1.6,0) rectangle (5.0,.6);",
                           r"\node[anchor=north,text=otInk,font=%s] at (3.3,-.08) {$17$};" % PETIT, r"\node[anchor=east,text=otInk,font=%s] at (1.52,.3) {$3$};" % PETIT,
                           r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (1.6,2.0) {le même rectangle, tourné :\\$A(3) = A(17) = 51$ cm²};" % PETIT)
FIGURES["tr2293_q4"] = _branches(r"$(x - 2)(3x + 6) = 0$", r"$x - 2 = 0$", r"$x = 2$", r"$3x + 6 = 0$", r"$x = -2$")
_s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.2,0) -- (5.6,0);", r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,-.2) -- (0,4.4);"]
for _t, _h in ((0, 80), (1, 75), (2, 60), (3, 35), (4, 0)):
    _x = .6 + _t * 1.15
    _s.append(r"\draw[otNavy!40,line width=.5pt,dash pattern=on 2pt off 2pt] (%s,0) -- (%s,%s);" % (_f(_x), _f(_x), _f(_h * .05)))
    _s.append(r"\fill[%s] (%s,%s) circle (.11);" % (ORANGE, _f(_x), _f(_h * .05)))
    _s.append(r"\node[anchor=south west,text=otInk,font=%s] at (%s,%s) {$%d$ m};" % (PETIT, _f(_x + .05), _f(_h * .05 + .05), _h))
    _s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$t = %d$};" % (PETIT, _f(_x), _t))
_s.append(r"\node[anchor=north,text=otGreenDark] at (2.9,-.55) {la balle tombe de plus en plus vite ; elle touche le sol à $t = 4$ s};")
FIGURES["tr2294_q3"] = _tz(*_s)
