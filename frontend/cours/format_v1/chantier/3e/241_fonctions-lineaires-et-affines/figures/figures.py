# -*- coding: utf-8 -*-
"""Figures de la notion 241 (3e : fonctions linéaires et affines), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Droites en bleu marine, seconde droite en orange ; dans les corrigés, les
lectures (ordonnée à l'origine, « +1 » puis « +a », points, intersections)
sont en vert.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  courbeB/.style={otOrange,line width=1.35pt},
  lecture/.style={otGreenDark,line width=0.8pt,dash pattern=on 2.5pt off 1.8pt},
  niveau/.style={otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt},
  pas/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2mm]}},
}
\pgfplotsset{gm/.style={grid=both, minor grid style={otRule!75,line width=0.35pt}, minor tick length=0pt}}
\newcommand{\lirev}[2]{\draw[lecture] (axis cs:#1,0) -- (axis cs:#1,#2) -- (axis cs:0,#2);}
"""

AX = r"\begin{tikzpicture}" + "\n" + r"\begin{axis}[otWeb, gm, "
FIN = "\n\\end{axis}\n\\end{tikzpicture}"


def fig(opts, corps):
    return AX + opts + "]\n" + corps + FIN


FIGURES = {}
XLAB = {}

# ------------------------------------------------------------ cours et fiche : g(x) = 2x - 3
PC = (r"width=6.2cm, height=7.4cm, xmin=-1.6, xmax=4.4, ymin=-4.6, ymax=5.6, "
      r"xtick={-1,1,2,3,4}, xticklabels={}, ytick={-4,-3,-2,-1,1,2,3,4,5}, "
      r"yticklabels={,,$-2$,$-1$,$1$,$2$,$3$,$4$,$5$}")
FIGURES["cours_affine"] = fig(PC, r"""
  \addplot[courbe, domain=-0.75:4.25] {2*x-3};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:3.55,3.4) {$\mathcal{D}$};
  \pnt[otGreenDark]{0}{-3}
  \node[note,text=otGreenDark,anchor=south east] at (axis cs:-0.12,-2.85) {$b = -3$};
  \draw[pas] (axis cs:2,1) -- (axis cs:3,1);
  \draw[pas] (axis cs:3,1) -- (axis cs:3,3);
  \node[note,text=otGreenDark,anchor=north] at (axis cs:2.5,0.88) {$+1$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:3.08,1.9) {$+2 = a$};
  \pnt{2}{1} \pnt{3}{3}
""")
XLAB["cours_affine"] = [(-1, "c", "-1"), (1, "c", "1"), (2, "h", "2"), (3, "c", "3"), (4, "c", "4")]

# ------------------------------------------------------------ 2299 : f(x) = 1,5x (corrigé)
P99 = (r"width=6.2cm, height=7cm, xmin=-0.9, xmax=4.8, ymin=-0.9, ymax=7.2, "
       r"xtick={1,2,3,4}, ytick={1,2,3,4,5,6,7}")
FIGURES["lineaire_2299_corrige"] = fig(P99, r"""
  \addplot[courbe, domain=-0.5:4.5] {1.5*x};
  \node[etiq,text=otNavy,anchor=north west] at (axis cs:3.6,4.9) {$\mathcal{D}_f$};
  \pnt[otGreenDark]{0}{0} \pnt[otGreenDark]{2}{3} \pnt[otGreenDark]{4}{6}
  \node[note,text=otGreenDark,anchor=east] at (axis cs:1.85,3.25) {$A(2\ ;\ 3)$};
  \node[note,text=otGreenDark,anchor=east] at (axis cs:3.85,6.25) {$B(4\ ;\ 6)$};
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:0.05,-0.05) {$O$};
""")

# ------------------------------------------------------------ 2300 : g(x) = -x + 4 (corrigé)
P00 = (r"width=6.2cm, height=6.4cm, xmin=-0.9, xmax=5.4, ymin=-0.9, ymax=5.4, "
       r"xtick={1,2,3,4,5}, ytick={1,2,3,4,5}, yticklabels={$1$,$2$,$3$,,$5$}")
FIGURES["affine_2300_corrige"] = fig(P00, r"""
  \addplot[courbe, domain=-0.6:4.8] {-x+4};
  \node[etiq,text=otNavy,anchor=south west] at (axis cs:2.6,1.9) {$\mathcal{D}_g$};
  \pnt[otGreenDark]{0}{4} \pnt[otGreenDark]{4}{0} \pnt[otGreenDark]{1}{3}
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:0.3,4.45) {$(0\ ;\ 4)$};
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:4.05,0.15) {$(4\ ;\ 0)$};
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:1.12,3.1) {$(1\ ;\ 3)$};
""")

# ------------------------------------------------------------ 2301 : proportionnalité (corrigé)
P01 = (r"width=6.6cm, height=5.4cm, xmin=0, xmax=46, ymin=0, ymax=92, "
       r"xtick={10,20,30,40}, ytick={20,40,60,80}, xlabel={$x$ (L)}, ylabel={prix (\texteuro)}")
FIGURES["proportion_2301_corrige"] = fig(P01, r"""
  \addplot[courbe, domain=0:44] {1.9*x};
  \pnt[otGreenDark]{10}{19} \pnt[otGreenDark]{25}{47.5} \pnt[otGreenDark]{40}{76}
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:25.8,46.5) {$(25\ ;\ 47{,}5)$};
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:40.6,75) {$(40\ ;\ 76)$};
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:10.8,18) {$(10\ ;\ 19)$};
""")

# ------------------------------------------------------------ 2306 : lire f(x) = -2x + 3
P06 = (r"width=6.2cm, height=7.2cm, xmin=-1.6, xmax=3.4, ymin=-3.6, ymax=5.6, "
       r"xtick={-1,1,2,3}, xticklabels={}, ytick={-3,-2,-1,1,2,3,4,5}, "
       r"yticklabels={$-3$,$-2$,$-1$,$1$,$2$,,$4$,$5$}")
B06 = r"""
  \addplot[courbe, domain=-1.2:3.2] {-2*x+3};
  \node[etiq,text=otNavy,anchor=south west] at (axis cs:-0.95,5.0) {$\mathcal{D}$};
"""
FIGURES["lecture_2306_enonce"] = fig(P06, B06)
FIGURES["lecture_2306_corrige"] = fig(P06, B06 + r"""
  \pnt[otGreenDark]{0}{3}
  \node[note,text=otGreenDark,anchor=north east] at (axis cs:-0.1,2.85) {$b = 3$};
  \draw[pas] (axis cs:0,3) -- (axis cs:1,3);
  \draw[pas] (axis cs:1,3) -- (axis cs:1,1);
  \node[note,text=otGreenDark,anchor=south] at (axis cs:0.5,3.08) {$+1$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:1.08,2.1) {$-2 = a$};
  \pnt{1}{1}
  \pnt[otGreenDark]{1.5}{0}
  \node[note,text=otGreenDark,anchor=north east] at (axis cs:1.42,-0.2) {$1{,}5$};
""")
XLAB["lecture_2306_enonce"] = [(-1, "c", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "c", "3")]
XLAB["lecture_2306_corrige"] = [(-1, "c", "-1"), (2, "c", "2"), (3, "c", "3")]

# ------------------------------------------------------------ 2307 : droites parallèles (corrigé)
P07 = (r"width=6.0cm, height=7.4cm, xmin=-2.1, xmax=1.9, ymin=-8.6, ymax=11.6, "
       r"xtick={-2,-1,1}, xticklabels={}, ytick={-8,-6,-4,-2,2,4,6,8,10}, yticklabels={$-8$,$-6$,$-4$,,$2$,$4$,$6$,$8$,$10$}")
FIGURES["paralleles_2307_corrige"] = fig(P07, r"""
  \addplot[courbe, domain=-1.85:1.4] {4*x-1};
  \addplot[courbeB, domain=-2.0:1.35] {4*x+6};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:1.15,2.6) {$\mathcal{D}_f$};
  \node[etiq,text=otOrange!85!black,anchor=east] at (axis cs:0.85,10.6) {$\mathcal{D}_g$};
  \draw[otGreenDark,line width=1pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (axis cs:0.75,2.2) -- (axis cs:0.75,8.8);
  \node[note,text=otGreenDark,anchor=west] at (axis cs:0.82,6.0) {$+7$};
""")
XLAB["paralleles_2307_corrige"] = [(-2, "c", "-2"), (-1, "c", "-1"), (1, "c", "1")]

# ------------------------------------------------------------ 2308 : pourcentages
P08 = (r"width=6.6cm, height=6.2cm, xmin=0, xmax=112, ymin=0, ymax=132, "
       r"xtick={20,40,60,80,100}, ytick={20,40,60,80,100,120}, xlabel={$x$}, ylabel={}")
FIGURES["pourcentages_2308_corrige"] = fig(P08, r"""
  \addplot[courbe, domain=0:105] {1.2*x};
  \addplot[courbeB, domain=0:105] {0.85*x};
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:95,118) {$f(x) = 1{,}2x$};
  \node[etiq,text=otOrange!85!black,anchor=north west] at (axis cs:83,62) {$g(x) = 0{,}85x$};
  \lirev{50}{60}
  \pnt[otGreenDark]{50}{60}
  \lirev{80}{68}
  \pnt[otGreenDark]{80}{68}
  \node[note,text=otGreenDark,anchor=north west] at (axis cs:51,58) {$60$};
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:81,69) {$68$};
""")

# ------------------------------------------------------------ 2310 : deux abonnements (corrigé)
P10 = (r"width=6.8cm, height=6.2cm, xmin=0, xmax=11.2, ymin=0, ymax=64, "
       r"xtick={2,4,6,8,10}, ytick={10,20,30,40,50,60}, xlabel={$n$}, ylabel={prix (\texteuro)}")
FIGURES["abonnements_2310_corrige"] = fig(P10, r"""
  \addplot[courbe, domain=0:10.5] {20+3*x};
  \addplot[courbeB, domain=0:10.5] {8+5*x};
  \node[etiq,text=otNavy,anchor=north west] at (axis cs:8.6,44) {A};
  \node[etiq,text=otOrange!85!black,anchor=south east] at (axis cs:9.3,58) {B};
  \lirev{6}{38}
  \pnt[otGreenDark]{6}{38}
  \node[note,text=otGreenDark,anchor=south east] at (axis cs:5.8,39.5) {$(6\ ;\ 38)$};
""")

# ------------------------------------------------------------ 2316 : vélos, type brevet
P16 = (r"width=6.8cm, height=6.4cm, xmin=0, xmax=9.6, ymin=0, ymax=40, "
       r"xtick={1,2,3,4,5,6,7,8,9}, ytick={5,10,15,20,25,30,35}, xlabel={$h$}, ylabel={coût (\texteuro)}")
B16 = r"""
  \addplot[courbe, domain=0:9] {4*x};
  \addplot[courbeB, domain=0:9] {10+2*x};
  \node[etiq,text=otNavy,anchor=east] at (axis cs:7.6,33.5) {Libre};
  \node[etiq,text=otOrange!85!black,anchor=south] at (axis cs:1.0,13.6) {Pass};
"""
FIGURES["velos_2316_enonce"] = fig(P16, B16)
FIGURES["velos_2316_corrige"] = fig(P16, B16 + r"""
  \lirev{5}{20}
  \pnt[otGreenDark]{5}{20}
  \draw[niveau] (axis cs:0,22) -- (axis cs:9.2,22);
  \node[note,text=otGreenDark,anchor=south west] at (axis cs:0.1,22.3) {budget $22$};
  \draw[lecture] (axis cs:6,22) -- (axis cs:6,0);
  \pnt[otGreenDark]{6}{22} \pnt[otGreenDark]{5.5}{22}
""")


# ------------------------------------------------------------------ reprise des schémas (17/11)
# ------------------------------------------------------------ cours IV : droite par A(1 ; 5) et B(4 ; 11)
PDEUX = (r"width=6.4cm, height=7.6cm, xmin=-0.9, xmax=5.4, ymin=-0.9, ymax=13.2, "
         r"xtick={1,2,3,4,5}, xticklabels={}, ytick={1,3,5,7,9,11,13}, yticklabels={$1$,$3$,$5$,$7$,$9$,$11$,$13$}")
FIGURES["cours_deux_points"] = fig(PDEUX, r"""
  \addplot[courbe, domain=-0.4:4.9] {2*x+3};
  \pnt{1}{5} \pnt{4}{11}
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:0.95,5.2) {$A$};
  \node[etiq,text=otNavy,anchor=south east] at (axis cs:3.95,11.2) {$B$};
  \draw[pas] (axis cs:1,5) -- (axis cs:4,5);
  \draw[pas] (axis cs:4,5) -- (axis cs:4,11);
  \node[note,text=otGreenDark,anchor=north] at (axis cs:2.5,4.75) {$4 - 1 = 3$};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:4.1,8) {$11 - 5 = 6$};
  \pnt[otGreenDark]{0}{3}
  \node[note,text=otGreenDark,anchor=west] at (axis cs:0.15,2.4) {$b = 3$};
  \node[note,text=otGreenDark,anchor=north west,align=left] at (axis cs:2.2,3.4) {$a = \dfrac{6}{3} = 2$};
""")
XLAB["cours_deux_points"] = [(1, "c", "1"), (2, "c", "2"), (3, "c", "3"), (4, "c", "4"), (5, "c", "5")]

# ------------------------------------------------------------ cours V : deux offres
POFF = (r"width=7cm, height=6.6cm, xmin=0, xmax=10.8, ymin=0, ymax=66, "
        r"xtick={2,4,6,8,10}, ytick={10,20,30,40,50,60}, xlabel={séances $n$}, ylabel={prix (€)}")
FIGURES["cours_deux_offres"] = fig(POFF, r"""
  \addplot[courbe, domain=0:10.3] {20+3*x};
  \addplot[courbeB, domain=0:10.3] {8+5*x};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:9.2,44) {A};
  \node[etiq,text=otOrange!85!black,anchor=south east] at (axis cs:9.6,58) {B};
  \lirev{6}{38}
  \pnt[otGreenDark]{6}{38}
  \node[note,text=otGreenDark,anchor=south east] at (axis cs:5.8,39) {$(6\,;\,38)$};
  \node[note,text=otOrange!85!black,anchor=north] at (axis cs:2.6,7) {B moins chère};
  \node[note,text=otNavy,anchor=north] at (axis cs:8.6,30) {A moins chère};
""")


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


def _repere(x0, x1, y0, y1, U, V, xt=(), yt=(), nx=None, ny=None):
    s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (_f(x0 * U), _f(x1 * U)),
         r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,%s) -- (0,%s);" % (_f(y0 * V), _f(y1 * V))]
    for k in xt:
        s += [r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (_f(k * U), _f(k * U)),
              r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%s$};" % (PETIT, _f(k * U), _f(k).replace(".", "{,}"))]
    for k in yt:
        s += [r"\draw[otMuted,line width=.5pt] (-.06,%s) -- (.06,%s);" % (_f(k * V), _f(k * V)),
              r"\node[anchor=east,text=otMuted,font=%s] at (-.08,%s) {$%s$};" % (PETIT, _f(k * V), _f(k).replace(".", "{,}"))]
    if nx:
        s.append(r"\node[anchor=west,text=otMuted,font=%s] at (%s,0) {%s};" % (PETIT, _f(x1 * U + .05), nx))
    if ny:
        s.append(r"\node[anchor=south,text=otMuted,font=%s] at (0,%s) {%s};" % (PETIT, _f(y1 * V + .05), ny))
    return s


def _droite(a, b, x0, x1, U, V, coul="otNavy", ep="1.3pt"):
    return r"\draw[%s,line width=%s] (%s,%s) -- (%s,%s);" % (coul, ep, _f(x0 * U), _f((a * x0 + b) * V), _f(x1 * U), _f((a * x1 + b) * V))


def _pt(x, y, U, V, coul, txt=None, ancre="south west"):
    s = [r"\fill[%s] (%s,%s) circle (2.5pt);" % (coul, _f(x * U), _f(y * V))]
    if txt:
        s.append(r"\node[anchor=%s,text=%s,font=%s] at (%s,%s) {%s};" % (ancre, coul, PETIT, _f(x * U), _f(y * V), txt))
    return s


def _escalier(x1, y1, x2, y2, U, V, tx, ty):
    """Triangle de pente entre deux points : déplacement horizontal puis vertical (vert)."""
    return [r"\draw[otGreenDark,line width=1pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (_f(x1 * U), _f(y1 * V), _f(x2 * U), _f(y1 * V)),
            r"\draw[otGreenDark,line width=1pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (_f(x2 * U), _f(y1 * V), _f(x2 * U), _f(y2 * V)),
            r"\node[anchor=south,text=otGreenDark,font=%s] at (%s,%s) {%s};" % (PETIT, _f((x1 + x2) / 2 * U), _f(y1 * V + .03), tx),
            r"\node[anchor=west,text=otGreenDark,font=%s] at (%s,%s) {%s};" % (PETIT, _f(x2 * U + .08), _f((y1 + y2) / 2 * V), ty)]


def _tableau(lignes, w0=1.3, w=1.0, h=.55, vert=(), fleches=()):
    """lignes = [(entête, [valeurs])] ; vert = indices de colonnes colorées ; fleches = [(col1, col2, texte)] au-dessus de la ligne 2."""
    s = []
    for i, (ent, vals) in enumerate(lignes):
        y = -i * h
        s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt] (0,%s) rectangle (%s,%s);" % (_f(y), _f(w0), _f(y + h)))
        s.append(r"\node[text=otNavy,font=%s] at (%s,%s) {%s};" % (PETIT, _f(w0 / 2), _f(y + h / 2), ent))
        for j, v in enumerate(vals):
            x = w0 + j * w
            s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % ("otGreen!30" if j in vert else "white", _f(x), _f(y), _f(x + w), _f(y + h)))
            s.append(r"\node[text=otInk] at (%s,%s) {$%s$};" % (_f(x + w / 2), _f(y + h / 2), v))
    yb = -(len(lignes) - 1) * h
    for c1, c2, t in fleches:
        xa, xb = w0 + (c1 + .5) * w, w0 + (c2 + .5) * w
        s.append(r"\draw[otGreenDark,line width=.7pt,-{Stealth[length=1.6mm]}] (%s,%s) to[bend right=40] node[below,text=otGreenDark,font=%s] {%s} (%s,%s);" % (_f(xa), _f(yb - .02), PETIT, t, _f(xb), _f(yb - .02)))
    return s


def _barres_h(items, u, bas=None):
    s = []
    for k, (lab, v, t, coul) in enumerate(items):
        y = -k * .75
        s += [r"\node[anchor=east,text=otInk] at (-.15,%s) {%s};" % (_f(y + .2), lab),
              r"\fill[%s] (0,%s) rectangle (%s,%s);" % (coul, _f(y), _f(v * u), _f(y + .42)),
              r"\node[anchor=west,text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(v * u + .1), _f(y + .2), t)]
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,%s) {%s};" % (_f(max(v for _, v, _, _ in items) * u / 2), _f(-len(items) * .75 + .2), bas))
    return _tz(*s)


def _carte(x, titre, corps, coul="otNavy"):
    return r"\node[draw=%s,line width=.9pt,rounded corners=4pt,inner sep=6pt,align=center,text=otInk] at (%s,0) {\textcolor{%s}{%s}\\[2pt]%s};" % (coul, _f(x), coul, titre, corps)


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_lineaire"] = _tz(*_tableau([(r"$x$ (L)", ["10", "20", "30"]), (r"$p(x)$ (€)", ["19", "38", "57"])], w0=1.6, w=1.1) + [
    r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (5.0,.28) to[out=0,in=0,looseness=1.6] (5.0,-.28);",
    r"\node[anchor=west,text=otGreenDark] at (5.55,0) {$\times 1{,}9$};"])
FIGURES["tr_cours_pourcent"] = _tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (a) at (0,0) {prix $x$};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otGreenDark] (b) at (4.2,.55) {$1{,}2x$ (hausse de $20\,\%$)};",
    r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (c) at (4.2,-.55) {$0{,}85x$ (baisse de $15\,\%%$)};" % (ORANGE, ORANGE),
    r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (a.east) -- node[above,font=%s] {$\times 1{,}2$} (b.west);" % PETIT,
    r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (a.east) -- node[below,font=%s] {$\times 0{,}85$} (c.west);" % (ORANGE, PETIT))
_U, _V = .7, .3
_s = _repere(-.5, 4.6, -.6, 14, _U, _V, xt=(1, 2, 3, 4), yt=(5, 10), nx=r"$x$")
_s += [_droite(2, 0, 0, 4, _U, _V), _droite(2, 5, 0, 4, _U, _V, ORANGE)]
_s += [r"\node[anchor=west,text=otNavy,font=%s] at (%s,%s) {$y = 2x$ : linéaire, passe par l’origine};" % (PETIT, _f(4.1 * _U), _f(8 * _V)),
       r"\node[anchor=west,text=%s,font=%s] at (%s,%s) {$y = 2x + 5$ : affine, coupe l’axe en $5$};" % (ORANGE, PETIT, _f(4.1 * _U), _f(13 * _V))]
_s += _pt(0, 5, _U, _V, ORANGE) + _pt(0, 0, _U, _V, "otNavy")
FIGURES["tr_cours_affine"] = _tz(*_s)
_s = _barres_h([(r"$g(2)$", 9, r"$9$", "otNavy!55"), (r"$g(4)$", 13, r"$13$", ORANGE), (r"$2 \times g(2)$", 18, r"$18$", "otMuted!50")], .3,
               bas=r"$g(4) \neq 2 \times g(2)$ : $g(x) = 2x + 5$ n’est pas proportionnelle")
FIGURES["tr_cours_pas_prop"] = _s
_U, _V = .9, .28
_s = _repere(-.4, 5.2, -.6, 13.5, _U, _V, xt=(1, 2, 3, 4), yt=(3, 5, 11), nx=r"$x$")
_s.append(_droite(2, 3, 0, 4.8, _U, _V))
_s += _escalier(1, 5, 4, 11, _U, _V, r"$+3$", r"$+6$")
_s += _pt(1, 5, _U, _V, "otNavy", r"$A$", "south east") + _pt(4, 11, _U, _V, "otNavy", r"$B$", "south east")
_s += _pt(0, 3, _U, _V, ORANGE)
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,%s) {$a = \dfrac{6}{3} = 2$ ; $b = 3$ (point d’abscisse $0$)};" % (_f(2.4 * _U), _f(-1.2 * _V)))
FIGURES["tr_cours_accroissements"] = _tz(*_s)

# ---------------------------------------------------------------- énoncés
_U, _V = .65, .65
FIGURES["tr_en2299"] = _tz(*(_repere(-.5, 5.4, -.5, 7.4, _U, _V, xt=(1, 2, 3, 4, 5), yt=(1, 2, 3, 4, 5, 6, 7), nx=r"$x$", ny=r"$y$")))
FIGURES["tr_en2300"] = _tz(*(_repere(-.5, 5.4, -1.5, 5.4, _U, _V, xt=(1, 2, 3, 4, 5), yt=(-1, 1, 2, 3, 4, 5), nx=r"$x$", ny=r"$y$")))
FIGURES["tr_en2301"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt,rounded corners=3pt] (0,0) rectangle (2.0,2.4);",
                           r"\filldraw[fill=white,draw=otNavy,line width=.7pt] (.15,1.45) rectangle (1.85,2.2);",
                           r"\node[text=otNavy,font=%s] at (1.0,1.82) {$1{,}90$ €/L};" % PETIT,
                           r"\draw[otNavy,line width=1.6pt] (2.0,1.0) -- (2.5,1.0) -- (2.5,.3);",
                           r"\node[anchor=west,text=otInk,align=left] at (2.9,1.2) {prix proportionnel\\au volume};")
FIGURES["tr_en2302"] = _tz(_carte(0, r"pommes", r"$2{,}80$ € le kg"), _carte(3.0, r"livraison", r"$5$ € $+$ $2$ € par colis"),
                           r"\draw[otNavy,line width=.9pt,fill=otSky] (5.4,-.55) rectangle (6.5,.55);", r"\node[anchor=north,text=otInk,font=%s] at (5.95,-.6) {côté $x$};" % PETIT,
                           r"\node[anchor=west,text=otMuted,font=%s,align=left] at (6.7,0) {son aire,\\son périmètre};" % PETIT)
_U, _V = .65, .3
_s = _repere(-.5, 6.2, -1, 12, _U, _V, xt=(1, 2, 3, 4, 5), yt=(1, 5, 10), nx=r"$x$", ny=r"$y$")
_s += _pt(2, 1, _U, _V, "otNavy", r"$A(2\ ;\ 1)$", "south west") + _pt(5, 10, _U, _V, "otNavy", r"$B(5\ ;\ 10)$", "east")
FIGURES["tr_en2304"] = _tz(*_s)
FIGURES["tr_en2305"] = _tz(_carte(0, r"$2$ heures", r"$14$ €"), _carte(2.6, r"$5$ heures", r"$26$ €"),
                           r"\node[anchor=west,text=otMuted,font=%s,align=left] at (3.8,0) {forfait fixe\\$+$ prix par heure};" % PETIT)
FIGURES["tr_en2311"] = _tz(r"\draw[otNavy,line width=1pt] (0,2.6) -- (0,0) -- (2.2,0) -- (2.2,2.6);",
                           r"\fill[otSky] (.04,.04) rectangle (2.16,2.1);", r"\node[text=otNavy] at (1.1,1.1) {$900$ L};",
                           r"\draw[otNavy,line width=1.4pt] (2.2,.25) -- (2.8,.25);",
                           r"\draw[otSky!80!otNavy,line width=1.2pt,dash pattern=on 3pt off 2pt] (2.85,.15) -- (2.85,-.5);",
                           r"\node[anchor=west,text=%s] at (3.1,-.2) {$35$ L par minute};" % ORANGE)
FIGURES["tr_en2312"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (1.8,2.7);",
                           r"\node[anchor=north,text=otInk,font=%s] at (.9,-.05) {$12$ cm};" % PETIT, r"\node[anchor=east,text=otInk,font=%s] at (-.05,1.35) {$18$ cm};" % PETIT,
                           r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (2.1,1.35) -- (3.0,1.35);",
                           r"\draw[otNavy,line width=.9pt,dash pattern=on 4pt off 2.5pt] (3.3,0) rectangle (6.3,4.5);",
                           r"\node[anchor=north,text=otGreenDark,font=%s] at (4.8,-.05) {$20$ cm};" % PETIT, r"\node[text=otMuted,font=%s] at (4.8,2.25) {même forme};" % PETIT)
FIGURES["tr_en2315"] = _tz(r"\node[draw=%s,fill=otOrange!15,line width=1pt,rounded corners=5pt,inner sep=8pt,font=\Large\bfseries,text=%s] at (0,0) {$-30\,\%%$};" % (ORANGE, ORANGE),
                           r"\node[anchor=west,text=otInk,align=left] at (1.4,0) {soldes sur tous\\les articles};")

# ---------------------------------------------------------------- corrigés
_U, _V = .5, .32
_s = _repere(-3.4, 3.6, -9.5, 13.5, _U, _V, xt=(-2, 2), yt=(-5, 5, 10))
_s += [_droite(-3, 0, -3, 3, _U, _V), _droite(4, 1, -2.5, 3, _U, _V, "otGreenDark"), _droite(0, 7, -3, 3, _U, _V, ORANGE)]
_s.append(r"\draw[otMuted!80,line width=1.1pt,dash pattern=on 3pt off 2pt,domain=-3.1:3.1,samples=50,smooth] plot ({\x*%s},{(\x)*(\x)*%s});" % (_f(_U), _f(_V)))
_s.append(r"\node[anchor=west,text=otInk,font=%s,align=left] at (%s,%s) {\textcolor{otNavy}{$f$}, \textcolor{otGreenDark}{$g$}, \textcolor{otOrange!85!black}{$k$} : des droites\\\textcolor{otMuted}{$h$ : une courbe}};" % (PETIT, _f(3.8 * _U), _f(2 * _V)))
FIGURES["tr2296_q5"] = _tz(*_s)
FIGURES["tr2297_q2"] = _pile([r"$-2{,}5x = 15$", r"$x = \dfrac{15}{-2{,}5} = -6$"], [r"$\div (-2{,}5)$ des deux côtés"], dy=1.65)
FIGURES["tr2298_q3"] = _tz(*_tableau([(r"$x$", ["0", "1", "2"]), (r"$g(x)$", ["8", "5", "2"])], fleches=[(0, 1, r"$-3$"), (1, 2, r"$-3$")]) + [
    r"\node[anchor=west,text=otGreenDark,font=%s] at (4.6,-.3) {$+1$ sur $x$ : $-3$ sur $g(x)$, c’est $a$};" % PETIT])
FIGURES["tr2300_q2"] = _pile([r"$-x + 4 = 0$", r"$-x = -4$", r"$x = 4$"], [r"$-4$ des deux côtés", r"$\times (-1)$"])
FIGURES["tr2301_q1"] = _tz(*_tableau([(r"$x$ (L)", ["25", "30", "40"]), (r"$p(x)$ (€)", ["47{,}50", "57", "76"])], w0=1.6, w=1.3) + [
    r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (5.6,.28) to[out=0,in=0,looseness=1.6] (5.6,-.28);",
    r"\node[anchor=west,text=otGreenDark] at (6.15,0) {$\times 1{,}9$};"])
_U, _V = .9, .2
_s = _repere(-.3, 5.4, -.5, 26, _U, _V, xt=(1, 2, 3, 4, 5), yt=(4, 8, 16, 20), nx=r"$x$")
_s.append(_droite(4, 0, 0, 5, _U, _V))
_s.append(r"\draw[%s,line width=1.3pt,domain=0:5,samples=40,smooth] plot ({\x*%s},{(\x)*(\x)*%s});" % (ORANGE, _f(_U), _f(_V)))
_s += [r"\node[anchor=west,text=otNavy,font=%s] at (%s,%s) {périmètre $4x$ : droite};" % (PETIT, _f(5.05 * _U), _f(20 * _V)),
       r"\node[anchor=west,text=%s,font=%s] at (%s,%s) {aire $x^2$ : courbe};" % (ORANGE, PETIT, _f(5.05 * _U), _f(25 * _V))]
FIGURES["tr2302_q3"] = _tz(*_s)
FIGURES["tr2303_q2"] = _pile([r"$f(6) = a \times 6 = 21$", r"$a = \dfrac{21}{6} = 3{,}5$"], [r"$\div 6$ des deux côtés"], dy=1.65)
_U, _V = .65, .3
_s = _repere(-.5, 6.2, -6, 12, _U, _V, xt=(1, 2, 3, 4, 5), yt=(-5, 1, 10), nx=r"$x$")
_s.append(_droite(3, -5, 0, 5.4, _U, _V))
_s += _escalier(2, 1, 5, 10, _U, _V, r"$+3$", r"$+9$")
_s += _pt(2, 1, _U, _V, "otNavy", r"$A$", "south east") + _pt(5, 10, _U, _V, "otNavy", r"$B$", "south east") + _pt(0, -5, _U, _V, ORANGE, r"$b = -5$", "west")
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,%s) {$a = \dfrac{9}{3} = 3$};" % (_f(3 * _U), _f(-6.3 * _V)))
FIGURES["tr2304_q1"] = _tz(*_s)
_U, _V = .65, .13
_s = _repere(-.3, 6.4, -2, 32, _U, _V, xt=(1, 2, 3, 4, 5), yt=(6, 14, 26), nx=r"$h$", ny=r"prix (€)")
_s.append(_droite(4, 6, 0, 5.8, _U, _V))
_s += _escalier(2, 14, 5, 26, _U, _V, r"$+3$ h", r"$+12$ €")
_s += _pt(2, 14, _U, _V, "otNavy") + _pt(5, 26, _U, _V, "otNavy") + _pt(0, 6, _U, _V, ORANGE, r"forfait : $6$ €", "north west")
FIGURES["tr2305_q2"] = _tz(*_s)
FIGURES["tr2309_q1"] = _tz(*_tableau([(r"$x$", ["0", "2", "5"]), (r"$y$", ["3", "8", "15{,}5"])], fleches=[(0, 1, r"$+5$"), (1, 2, r"$+7{,}5$")]) + [
    # 30/11 : écarts des x au-dessus (d'où viennent les dénominateurs 2 et 3) ; lignes du texte aérées
    r"\draw[otNavy,line width=.7pt,-{Stealth[length=1.6mm]}] (1.8,.57) to[bend left=40] node[above,text=otNavy,font=%s] {$+2$} (2.8,.57);" % PETIT,
    r"\draw[otNavy,line width=.7pt,-{Stealth[length=1.6mm]}] (2.8,.57) to[bend left=40] node[above,text=otNavy,font=%s] {$+3$} (3.8,.57);" % PETIT,
    r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (4.6,0) {$\dfrac{5}{2} = 2{,}5$ et $\dfrac{7{,}5}{3} = 2{,}5$ :\\[6pt]même quotient, $a = 2{,}5$};" % PETIT])
_U, _V = .26, .0042
_s = _repere(-.6, 28.5, -40, 1000, _U, _V, xt=(10, 20, 25.7), yt=(200, 550, 900), nx=r"$t$ (min)", ny=r"$V$ (L)")
_s.append(_droite(-35, 900, 0, 900 / 35, _U, _V))
_s.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 2.5pt off 1.8pt] (0,%s) -- (%s,%s) -- (%s,0);" % (_f(200 * _V), _f(20 * _U), _f(200 * _V), _f(20 * _U)))
_s += _pt(20, 200, _U, _V, "otGreenDark", r"$t = 20$ min : $200$ L", "south west")
FIGURES["tr2311_q3"] = _tz(*_s)
FIGURES["tr2311_q4"] = _pile([r"$900 - 35t = 0$", r"$t = \dfrac{900}{35} \approx 25{,}71$ min", r"$25$ min $43$ s"],
                             [r"$t = 900 \div 35$", r"$0{,}71 \times 60 \approx 43$ s"], dy=1.65)
FIGURES["tr2312_q2"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (1.2,1.8);",
                           r"\node[anchor=north,text=otInk,font=%s] at (.6,-.05) {$12$};" % PETIT, r"\node[anchor=east,text=otInk,font=%s] at (-.05,.9) {$18$};" % PETIT,
                           r"\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.9pt] (2.2,0) rectangle (4.2,3.0);",
                           r"\node[anchor=north,text=otGreenDark,font=%s] at (3.2,-.05) {$20$};" % PETIT, r"\node[anchor=east,text=otGreenDark,font=%s] at (2.15,1.5) {$30$};" % PETIT,
                           r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (4.5,1.5) {$k = \dfrac{20}{12} = \dfrac{5}{3}$\\longueur : $18 \times \dfrac{5}{3} = 30$ cm\\aire : $20 \times 30 = 600$ cm²};" % PETIT)
FIGURES["tr2312_q4"] = _tz(*_tableau([(r"$k$", ["1", "2", "3"]), (r"$L(k)$", ["18", "36", "54"]), (r"$\mathcal{A}(k)$", ["216", "864", "1\\,944"])], w=1.2) + [
    r"\node[anchor=west,text=otGreenDark,font=%s] at (5.0,-.28) {$\times 2$, $\times 3$ : proportionnel};" % PETIT,
    r"\node[anchor=west,text=%s,font=%s] at (5.0,-.83) {$\times 4$, $\times 9$ : pas proportionnel};" % (ORANGE, PETIT)])
FIGURES["tr2315_q3"] = _pile([r"$0{,}7x = 31{,}50$", r"$x = \dfrac{31{,}50}{0{,}7} = 45$"], [r"$\div 0{,}7$ des deux côtés"], dy=1.65)
FIGURES["tr2315_q5"] = _tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (a) at (0,0) {$x$};",
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (b) at (2.8,0) {$0{,}7x$};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otGreenDark] (c) at (5.8,0) {$0{,}56x$};",
    r"\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (a) -- node[above,font=%s] {$\times 0{,}7$} (b);" % PETIT,
    r"\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (b) -- node[above,font=%s] {$\times 0{,}8$} (c);" % PETIT,
    r"\node[anchor=north,text=otGreenDark,align=center] at (2.9,-.45) {$0{,}7 \times 0{,}8 = 0{,}56$ : remise de $44\,\%$,\\pas de $50\,\%$};")
FIGURES["tr2316_q4"] = _barres_h([(r"$3$ h : Libre", 12, r"$12$ €", "otGreen!70"), (r"Pass", 16, r"$16$ €", "otNavy!55"),
                                  (r"$8$ h : Libre", 32, r"$32$ €", "otNavy!55"), (r"Pass", 26, r"$26$ €", "otGreen!70")], .17,
                                 bas=r"$3$ h : Libre ; $8$ h : Pass")
