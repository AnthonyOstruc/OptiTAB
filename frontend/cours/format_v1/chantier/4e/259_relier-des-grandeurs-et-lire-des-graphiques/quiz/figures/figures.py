# -*- coding: utf-8 -*-
r"""Figures du quiz « Relier des grandeurs et lire des graphiques » (4e, notion 259).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : courbes en bleu marine, pièges en orange, lectures
des corrigés (pointillés vers les axes, points, valeurs lues) en vert. Graphiques de la sortie en kayak, du prix
de location, du panneau solaire et de la cuve ; tableur ; triangle, rectangle ; allures de courbes. Figures
d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig259_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
G, lst, poly, nuage, _segment = _cours.G, _cours.lst, _cours.poly, _cours.nuage, _cours._segment
VERT, ORANGE = "otGreenDark", "otOrange!85!black"

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt,font=\fontsize{9.5}{11}\selectfont},
  tabT/.style={otNavy,line width=.6pt},
  pt/.style={font=\otRegular\fontsize{8.5}{10}\selectfont},
  flg/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
  axeM/.style={otMuted,line width=.7pt,-{Stealth[length=2mm]}},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def ajoute(fig, *lignes):
    """Ajoute des commandes après l'axe (repères : current axis)."""
    return fig.replace(r"\end{tikzpicture}", "\n".join(lignes) + "\n" + r"\end{tikzpicture}")


def sous_axe(lignes, dy=.5, y0=.55):
    """Notes sous le graphique : lignes = [(texte, style)]."""
    return [r"\node[%s] at ([yshift=-%scm]current axis.south west) {%s};" % (st, f(y0 + dy * i), t) for i, (t, st) in enumerate(lignes)]


def notes(x, y, lignes, dy=.55):
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.6, verts=(), oranges=()):
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = "cel"
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otGreenDark"
            elif (i, j) in oranges:
                st = "cel,text=otOrange!85!black"
            elif i == 0:
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(bas)))
    return "\n".join(s), xs[-1], bas


def pile(etapes, notes_=(), dy=1.1):
    """Étapes encadrées l'une sous l'autre ; la dernière en vert ; notes orange entre deux étapes."""
    s = []
    for i, (e, c) in enumerate(etapes):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};"
                 % (c, VERT if c == VERT else "otInk", i, f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[flg] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if i < len(notes_) and notes_[i]:
            s.append(r"\node[anchor=west,text=%s,pt] at (.25,%s) {%s};" % (ORANGE, f(-dy * i - dy / 2), notes_[i]))
    return tz(*s)


# ================================================================== épreuve : la sortie en kayak
DONNEES["kayak"] = [(0, 0), (1.5, 4.5), (2, 4.5), (2.5, 6), (4, 0)]
DONNEES["prix"] = (5, 7)
P_K = (r"width=4.9cm, height=4.4cm, xmin=0, xmax=4.4, ymin=0, ymax=6.9, xtick={1,2,3,4}, minor x tick num=3, ytick="
       + lst(1, 6, 1) + r", minor y tick num=1")
B_K = poly(DONNEES["kayak"], "ligne", points=False)
XK, YK = "temps (h)", "distance (km)"
FIGURES["x_contexte"] = G(P_K, B_K, XK, YK)

_u = .25   # cm par euro
FIGURES["x1_corrige"] = tz(
    r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,.7);" % f(5 * _u),
    r"\filldraw[fill=otOrange!20,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,.7);" % (f(5 * _u), f(12 * _u)),
    r"\filldraw[fill=otOrange!20,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,.7);" % (f(12 * _u), f(19 * _u)),
    r"\node[cel] at (%s,.35) {$5$ €};" % f(2.5 * _u),
    r"\node[cel] at (%s,.35) {$7$ €};" % f(8.5 * _u),
    r"\node[cel] at (%s,.35) {$7$ €};" % f(15.5 * _u),
    r"\node[anchor=north,pt,text=otMuted] at (%s,-.08) {gilet};" % f(2.5 * _u),
    r"\node[anchor=north,pt,text=otMuted] at (%s,-.08) {1\textsuperscript{re} heure};" % f(8.5 * _u),
    r"\node[anchor=north,pt,text=otMuted] at (%s,-.08) {2\textsuperscript{e} heure};" % f(15.5 * _u),
    r"\draw[decorate,decoration={brace,amplitude=5pt},otGreenDark,line width=.7pt] (0,.82) -- (%s,.82);" % f(19 * _u),
    r"\node[anchor=south,text=otGreenDark] at (%s,1.05) {pour $2$ h : $5 + 7 \times 2 = 19$ €};" % f(9.5 * _u),
    notes(0, -.65, [(r"pour $t$ heures : $P = 5 + 7t$", "noteV"), (r"les $5$ € ne se paient qu'une fois", "noteN")]))


def _tableur(formule, lignes, note):
    s = [r"\node[draw=otNavy,fill=white,line width=.7pt,anchor=west,minimum width=4.6cm,inner sep=3pt,font=\ttfamily\small] at (0,.55) {B2 \quad %s};" % formule]
    for i, row in enumerate(lignes):
        y = -.45 * i
        for j, (txt, w, x) in enumerate(zip(row, (.5, 1.3, 1.3), (0, .5, 1.8))):
            hdr = i == 0 or j == 0
            fond = "otSky" if hdr else ("otGreen!25" if (i, j) == (2, 2) else "white")
            s.append(r"\filldraw[fill=%s,draw=otNavy!50,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y - .45)))
            s.append(r"\node[text=%s,font=\small] at (%s,%s) {%s};" % ("otGreenDark" if (i, j) == (2, 2) else "otInk", f(x + w / 2), f(y - .225), txt))
    s.append(notes(0, -.45 * len(lignes) - .2, note))
    return tz(*s)


DONNEES["tableur"] = [(0, 5), (1, 12), (2, 19)]
FIGURES["x2_corrige"] = _tableur(
    "=5+7*A2",
    [("", "A", "B"), ("1", "$t$ (h)", "$P$ (€)")] + [(str(i + 2), "$%d$" % t, "$%d$" % p) for i, (t, p) in enumerate(DONNEES["tableur"])],
    [(r"le signe {\ttfamily =}, puis {\ttfamily *} pour multiplier", "noteV"), (r"étirée en B3, la formule devient {\ttfamily =5+7*A3}", "noteN")])

P_P = (r"width=4.7cm, height=4.6cm, xmin=0, xmax=4.5, ymin=0, ymax=37, xtick={1,2,3,4}, ytick=" + lst(5, 35, 5))
B_P = r"\addplot[courbe, domain=0:4.2] {5+7*x};"
FIGURES["x3_corrige"] = ajoute(
    G(P_P, B_P + r"""\lirev{3}{26} \pv{3}{26}
  \node[vert,anchor=north west] at (axis cs:3.12,24.5) {$(3\ ;\ 26)$};""", "durée $t$ (h)", "prix $P$ (€)"),
    *sous_axe([(r"durée : axe horizontal ; prix : axe vertical", "noteN"),
               (r"$(26\ ;\ 3)$ : $26$ h pour $3$ €, faux", "noteO")]))

FIGURES["x4_corrige"] = G(P_K, B_K + r"""\lirev{3}{4} \pv{3}{4}
  \node[vert,anchor=south west] at (axis cs:3.12,4.15) {$3$ h : $4$ km};""", XK, YK)

FIGURES["x5_corrige"] = ajoute(
    G(P_K, B_K + r"""\draw[niveau] (axis cs:0,3) -- (axis cs:4.3,3);
  \lirex{1}{3} \lirex{3.25}{3} \pv{1}{3} \pv{3.25}{3} \pv{2.5}{6}""", XK, YK),
    *sous_axe([(r"$3$ km : à $1$ h et à $3$ h $15$ min", "noteV"), (r"maximum : $6$ km à $2$ h $30$ min", "noteV")]))

FIGURES["x6_corrige"] = ajoute(
    G(P_P, B_P + nuage([(1, 12), (2, 19), (3, 26)]) + r"""\fill[otOrange] (axis cs:0,5) circle (2.6pt);
  \node[orange,anchor=north west] at (axis cs:.15,4.2) {$(0\ ;\ 5)$};""", "durée $t$ (h)", "prix $P$ (€)"),
    *sous_axe([(r"alignés, mais la droite passe par $(0\ ;\ 5)$", "noteO"),
               (r"pas par l'origine : pas proportionnel", "noteV")]))

FIGURES["x7_corrige"] = ajoute(
    G(P_K, B_K + _segment(1.5, 4.5, 2, 4.5) + r"\lirex{1.5}{4.5} \lirex{2}{4.5}", XK, YK),
    *sous_axe([(r"palier : de $1$ h $30$ min à $2$ h, soit $30$ min", "noteV")]))

FIGURES["x8_corrige"] = ajoute(
    G(P_K, B_K + _segment(2.5, 6, 4, 0), XK, YK),
    *sous_axe([(r"aller : $4{,}5$ km en $1{,}5$ h, soit $3$ km/h", "noteO"),
               (r"retour, plus raide : $6$ km en $1{,}5$ h", "noteV"), (r"soit $4$ km/h", "noteV")]))

# ================================================================== quiz 1 : formules et tableur
_a = 2.6
FIGURES["a1_corrige"] = tz(
    r"\draw[otNavy,line width=1pt] (0,0) -- (%s,0) -- (%s,%s) -- cycle;" % (f(_a), f(_a / 2), f(_a * .866)),
    r"\draw[otNavy,line width=.8pt] (%s,-.1) -- (%s,.1);" % (f(_a / 2), f(_a / 2)),
    r"\draw[otNavy,line width=.8pt] ($(0,0)!.5!(%s,%s)$) ++(-.087,.05) -- ++(.174,-.1);" % (f(_a / 2), f(_a * .866)),
    r"\draw[otNavy,line width=.8pt] ($(%s,0)!.5!(%s,%s)$) ++(.087,.05) -- ++(-.174,-.1);" % (f(_a), f(_a / 2), f(_a * .866)),
    r"\node[text=otInk] at (%s,-.32) {$c$};" % f(_a / 2),
    r"\node[text=otInk] at (%s,%s) {$c$};" % (f(_a / 4 - .3), f(_a * .433 + .17)),
    r"\node[text=otInk] at (%s,%s) {$c$};" % (f(3 * _a / 4 + .3), f(_a * .433 + .17)),
    notes(_a + .5, 1.6, [(r"$P = c + c + c$", "noteV"), (r"$P = 3c$", "noteV"), (r"$c = 5$ : $P = 15$ cm", "noteN")]))

DONNEES["citerne"] = [(0, 60), (1, 56), (5, 40), (15, 0)]
_t, _w, _b = tableau([[r"$t$ (min)"] + ["$%d$" % t for t, _ in DONNEES["citerne"]],
                      [r"$V$ (L)"] + ["$%d$" % v for _, v in DONNEES["citerne"]]],
                     [1.6, 1.0, 1.0, 1.0, 1.0], verts={(1, j) for j in range(1, 5)})
FIGURES["a2_corrige"] = tz(_t, notes(0, _b - .2, [(r"chaque minute : $-4$ L", "noteO"), (r"$V = 60 - 4t$ ; vide pour $t = 15$", "noteV")]))

_t, _w, _b = tableau([["calcul", "formule", "si A2 $= 6$"],
                      ["le triple", r"{\ttfamily =3*A2}", "$18$"],
                      ["le cube", r"{\ttfamily =A2\textasciicircum{}3}", "$216$"],
                      ["augmenté de $3$", r"{\ttfamily =A2+3}", "$9$"],
                      ["le tiers", r"{\ttfamily =A2/3}", "$2$"]],
                     [2.4, 2.0, 1.8], verts={(i, j) for i in range(1, 5) for j in (1, 2)})
FIGURES["a3_corrige"] = tz(_t, notes(0, _b - .2, [(r"{\ttfamily *} multiplier, {\ttfamily /} diviser, {\ttfamily \textasciicircum} puissance", "noteN")]))

FIGURES["a4_corrige"] = pile([(r"$2 \times 4^2 - 5$", "otNavy"), (r"$2 \times 16 - 5$", "otNavy"), (r"$32 - 5 = 27$", VERT)],
                             [r"d'abord la puissance : $4^2 = 16$", r"puis le produit : $2 \times 16 = 32$"])

FIGURES["a5_corrige"] = tz(
    r"\draw[otNavy,line width=1pt,fill=otSky] (0,0) rectangle (4,1.5);",
    r"\node[anchor=north,text=otInk] at (2,-.08) {$8$ cm};",
    r"\node[anchor=south,text=otInk] at (2,1.58) {$8$ cm};",
    r"\node[anchor=east,text=otInk] at (-.08,.75) {$x$};",
    r"\node[anchor=west,text=otInk] at (4.08,.75) {$x$};",
    r"\node[text=otGreenDark] at (2,.75) {$A = 8 \times x = 8x$};",
    notes(-.3, -.6, [(r"$P = 8 + x + 8 + x = 16 + 2x$", "noteV"), (r"$x = 3$ : $P = 22$ cm ; $x = 5$ : $A = 40$ cm²", "noteN"),
                     (r"$8 + x$ : la moitié du périmètre", "noteO")]))

# ================================================================== quiz 2 : représenter et lire
DONNEES["livres"] = [(n, round(.8 * n, 1)) for n in range(1, 7)]
FIGURES["b1_corrige"] = ajoute(
    G(r"width=5.2cm, height=4.2cm, xmin=0, xmax=6.8, ymin=0, ymax=5.6, xtick=" + lst(1, 6, 1) + r", ytick=" + lst(1, 5, 1),
      nuage(DONNEES["livres"], "otGreenDark"), "livres", "masse (kg)"),
    *sous_axe([(r"$1$, $2$, $3$… livres : on ne relie pas les points", "noteV"), (r"(pas de pile de $2{,}5$ livres)", "noteN")]))


def _axe_vertical(labels, corrige=False):
    s = [r"\draw[axeM] (0,0) -- (0,4.5);", r"\draw[axeM] (0,0) -- (2.2,0);"]
    for i, t in enumerate(labels):
        s += [r"\draw[otNavy,line width=.8pt] (-.08,%s) -- (.08,%s);" % (f(i), f(i)),
              r"\node[anchor=east,text=otNavy] at (-.14,%s) {$%s$};" % (f(i), t)]
    if corrige:
        for i in range(len(labels) - 1):
            ecart = int(labels[i + 1]) - int(labels[i])
            s.append(r"\node[anchor=west,text=%s,pt] at (.2,%s) {$+%d$};" % (ORANGE, f(i + .5), ecart))
        s += [r"\draw[axeM] (3.6,0) -- (3.6,4.5);"]
        for i in range(5):
            s += [r"\draw[otGreenDark,line width=.8pt] (3.52,%s) -- (3.68,%s);" % (f(i), f(i)),
                  r"\node[anchor=west,text=otGreenDark] at (3.74,%s) {$%d$};" % (f(i), 10 * i)]
        s.append(r"\node[anchor=north,text=%s,pt,align=center] at (.9,-.15) {écarts\\inégaux};" % ORANGE)
        s.append(r"\node[anchor=north,text=otGreenDark,pt,align=center] at (3.9,-.15) {graduation\\régulière};")
    return tz(*s)


DONNEES["graduation"] = ["0", "5", "10", "20", "40"]
FIGURES["b2"] = _axe_vertical(DONNEES["graduation"])
FIGURES["b2_corrige"] = _axe_vertical(DONNEES["graduation"], corrige=True)

P_S = (r"width=4.9cm, height=4.4cm, xmin=0, xmax=25.5, ymin=0, ymax=345, xtick=" + lst(3, 24, 3)
       + r", minor x tick num=2, ytick=" + lst(50, 300, 50) + r", minor y tick num=1")
B_S = (r"\addplot[courbe, domain=6:18, samples=80] {300-25/3*(x-12)^2};" + "\n"
       r"\draw[ligne] (axis cs:0,0) -- (axis cs:6,0); \draw[ligne] (axis cs:18,0) -- (axis cs:24,0);")
XS, YS = "heure (h)", "puissance (W)"
DONNEES["solaire"] = {"max": (12, 300), "225": (9, 15), "zero": (6, 18)}
FIGURES["b3"] = G(P_S, B_S, XS, YS)
FIGURES["b3_corrige"] = ajoute(
    G(P_S, B_S + r"\lirev{12}{300} \pv{12}{300}", XS, YS),
    *sous_axe([(r"point le plus haut : $300$ W, à $12$ h", "noteV")]))
FIGURES["b4_corrige"] = ajoute(
    G(P_S, B_S + r"""\draw[niveau] (axis cs:0,225) -- (axis cs:24,225);
  \lirex{9}{225} \lirex{15}{225} \pv{9}{225} \pv{15}{225}""", XS, YS),
    *sous_axe([(r"$225$ W : à $9$ h et à $15$ h (deux points)", "noteV")]))
FIGURES["b5_corrige"] = ajoute(
    G(P_S, r"""\addplot[otGreenDark, line width=2.6pt, domain=6:12, samples=40] {300-25/3*(x-12)^2};
  \addplot[otOrange, line width=2.6pt, domain=12:18, samples=40] {300-25/3*(x-12)^2};
  \draw[ligne] (axis cs:0,0) -- (axis cs:6,0); \draw[ligne] (axis cs:18,0) -- (axis cs:24,0);
  \draw[lecture] (axis cs:10,266.67) -- (axis cs:14,266.67); \pv{10}{266.67} \pv{14}{266.67}""", XS, YS),
    *sous_axe([(r"monte de $6$ h à $12$ h, descend de $12$ h à $18$ h", "noteV"),
               (r"même hauteur à $10$ h et à $14$ h", "noteV"),
               (r"avant $6$ h et après $18$ h : constante, $0$ W", "noteN")]))

# ================================================================== quiz 3 : proportionnalité, allure
P_C1 = (r"width=5.2cm, height=4.6cm, xmin=0, xmax=4.6, ymin=0, ymax=9.6, xtick={1,2,3,4}, ytick=" + lst(1, 9, 1))
FIGURES["c1_corrige"] = ajoute(
    G(P_C1, r"""\addplot[otGreenDark, line width=1.35pt, domain=0:4.4] {1.5*x};
  \addplot[courbeB, domain=0:4.4] {1.5*x+2};
  \fill[otGreenDark] (axis cs:0,0) circle (2.4pt); \fill[otOrange] (axis cs:0,2) circle (2.4pt);
  \node[vert,anchor=north west] at (axis cs:2.7,2.9) {$y = 1{,}5x$};
  \node[orange,anchor=south east] at (axis cs:2.1,6.3) {$y = 1{,}5x + 2$};""", "$x$", "$y$"),
    *sous_axe([(r"$y = 1{,}5x$ : droite qui passe par l'origine", "noteV"), (r"$1{,}5x + 2$ vaut $2$ pour $x = 0$", "noteO")]))

DONNEES["c2"] = [(2, 5), (4, 10), (6, 15)]
FIGURES["c2_corrige"] = ajoute(
    G(r"width=5.2cm, height=4.6cm, xmin=0, xmax=7.2, ymin=0, ymax=18.5, xtick=" + lst(1, 7, 1) + r", ytick=" + lst(2, 18, 2),
      r"\draw[lecture] (axis cs:0,0) -- (axis cs:6.9,17.25);" + "\n" + nuage(DONNEES["c2"]) + r"""\pv{0}{0}
  \node[vert,anchor=north west] at (axis cs:4.3,7.6) {$y = 2{,}5x$};""", "$x$", "$y$"),
    *sous_axe([(r"$5 \div 2 = 10 \div 4 = 15 \div 6 = 2{,}5$", "noteV"), (r"alignés avec l'origine : proportionnalité", "noteV")]))


def _mini(x0, y0, chemin, titre, allure):
    return "\n".join([
        r"\draw[axeM] (%s,%s) -- (%s,%s);" % (f(x0), f(y0), f(x0 + 2.0), f(y0)),
        r"\draw[axeM] (%s,%s) -- (%s,%s);" % (f(x0), f(y0), f(x0), f(y0 + 1.35)),
        r"\draw[otGreenDark,line width=1.3pt] %s;" % chemin.replace("X", f(x0)).replace("Y", f(y0)),
        r"\node[anchor=north,text=otInk,pt] at (%s,%s) {%s};" % (f(x0 + 1.0), f(y0 - .1), titre),
        r"\node[anchor=north,text=otGreenDark,pt] at (%s,%s) {%s};" % (f(x0 + 1.0), f(y0 - .48), allure)])


FIGURES["c3_corrige"] = tz(
    _mini(0, 0, "([shift={(X,Y)}].1,.7) -- ([shift={(X,Y)}]1.8,.7)", "ascenseur arrêté", "palier"),
    _mini(3.6, 0, "([shift={(X,Y)}].1,.1) -- ([shift={(X,Y)}]1.8,1.15)", "arrosoir", "droite qui monte"),
    _mini(0, -2.5, "([shift={(X,Y)}].1,1.15) .. controls ([shift={(X,Y)}].9,.35) .. ([shift={(X,Y)}]1.8,.15)", "glaçon", "courbe qui descend"),
    _mini(3.6, -2.5, "([shift={(X,Y)}].1,.1) .. controls ([shift={(X,Y)}].95,2.0) .. ([shift={(X,Y)}]1.8,.1)", "balle", "monte puis redescend"))

DONNEES["cuve"] = [(0, 0), (4, 20), (10, 32)]
P_C4 = (r"width=4.4cm, height=4.4cm, xmin=0, xmax=11, ymin=0, ymax=37, xtick=" + lst(1, 10, 1) + r", ytick=" + lst(4, 36, 4))
B_C4 = poly(DONNEES["cuve"], "ligne", points=False)
FIGURES["c4"] = G(P_C4, B_C4, "temps (min)", "volume (L)")
FIGURES["c4_corrige"] = ajoute(
    G(P_C4, B_C4 + _segment(0, 0, 4, 20) + r"\lirev{4}{20} \pv{4}{20} \liry{10}{32} \pv{10}{32}", "temps (min)", "volume (L)"),
    *sous_axe([(r"partie la plus raide : $20$ L en $4$ min", "noteV"), (r"$20 \div 4 = 5$ L par minute", "noteV"),
               (r"ensuite : $12$ L en $6$ min, $2$ L par minute", "noteO")]))

_t, _w, _b = tableau([["situation", "formule", "proportionnel ?"],
                      ["pommes", r"$P = 2{,}4 \times m$", "oui"],
                      ["disque", r"$A = \pi r^2$", "non"],
                      ["cercle", r"$P = 2\pi \times r$", "oui"],
                      ["carte", r"$P = 15 + 3n$", "non"],
                      [r"$y = 0{,}5x$", r"$0{,}5 \times 8 = 4$", "oui"]],
                     [1.9, 2.5, 2.5], verts={(1, 2), (3, 2), (5, 2)}, oranges={(2, 2), (4, 2)})
FIGURES["c5_corrige"] = tz(_t, notes(0, _b - .2, [(r"proportionnel : $y = k \times x$, droite par l'origine", "noteN")]))
