# -*- coding: utf-8 -*-
r"""Figures du quiz « Notion de fonction » (3e, notion 240).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : courbes en bleu marine (seconde courbe en orange),
lectures graphiques en vert dans les corrigés (pointillés \lirev, \lirex, droites « niveau »), droite non atteinte
en orange (seuil) ; schéma « machine » ; tableaux de valeurs encadrés ; calculs en colonne ; patron de la boîte.
Figures d'énoncé (sans vert, sans réponse) : b1 et x4 (tableaux de valeurs), b3, b4, b5 (courbe de
f(x) = 0,2x³ − 1,8x + 1, formule non donnée à l'élève), x6 (courbe de V).
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig240_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE, machine, AX, FIN = _cours._f, _cours.PETIT, _cours.ORANGE, _cours.machine, _cours.AX, _cours.FIN

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  flM/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
}
"""

V = "otGreenDark"
FIGURES = {}
XLAB = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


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
    """Tableau sans cadre : en-têtes gris, filet, lignes sur la ligne de base ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, hh) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[anchor=base,text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - hh / 2 - .1), t))
        y -= hh
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def nb(v):
    """Nombre écrit en LaTeX : 1024 → 1\\,024, -2 → -2."""
    t = "%d" % v
    neg = t.startswith("-")
    t = t.lstrip("-")
    if len(t) > 3:
        t = t[:-3] + r"\," + t[-3:]
    return ("-" if neg else "") + t


def grille(xs, ys, vertes=(), entetes=(r"$x$", r"$f(x)$"), w0=.95, w=.78, h=.62):
    """Tableau de valeurs encadré : en-têtes à gauche (fond bleu clair) ; colonnes vertes = colonnes des réponses."""
    W = w0 + len(xs) * w
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w0), f(-2 * h))]
    for j in range(len(xs)):
        if xs[j] in vertes:
            s.append(r"\fill[otGreen!22] (%s,0) rectangle (%s,%s);" % (f(w0 + j * w), f(w0 + (j + 1) * w), f(-2 * h)))
    s += [r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(-2 * h)),
          r"\draw[otNavy,line width=.6pt] (0,%s) -- (%s,%s);" % (f(-h), f(W), f(-h))]
    for j in range(len(xs) + 1):
        s.append(r"\draw[otNavy,line width=.6pt] (%s,0) -- (%s,%s);" % (f(w0 + j * w), f(w0 + j * w), f(-2 * h)))
    s += [r"\node[text=otNavy] at (%s,%s) {%s};" % (f(w0 / 2), f(-h / 2), entetes[0]),
          r"\node[text=otNavy] at (%s,%s) {%s};" % (f(w0 / 2), f(-1.5 * h), entetes[1])]
    for j, (a, b) in enumerate(zip(xs, ys)):
        c = V if a in vertes else "otInk"
        s += [r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(w0 + (j + .5) * w), f(-h / 2), nb(a)),
              r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(w0 + (j + .5) * w), f(-1.5 * h), nb(b))]
    return s


def sous_axe(lignes, dy=.48, y=-.62):
    """Notes sous un graphique pgfplots (après \\end{axis})."""
    return "\n".join(r"\node[%s] at ([yshift=%scm]current axis.south west) {%s};" % (st, f(y - dy * i), t)
                     for i, (t, st) in enumerate(lignes))


def graphe(opts, corps, dessous=None):
    code = AX + opts + "]\n" + corps + "\n\\end{axis}\n"
    if dessous:
        code += sous_axe(dessous) + "\n"
    return code + "\\end{tikzpicture}"


def racines(g, a, b, n=4000):
    """Zéros de g sur [a ; b] (changements de signe, puis dichotomie)."""
    out, pas = [], (b - a) / n
    for k in range(n):
        x0, x1 = a + k * pas, a + (k + 1) * pas
        if g(x0) == 0:
            out.append(x0)
        elif g(x0) * g(x1) < 0:
            for _ in range(60):
                m = (x0 + x1) / 2
                x0, x1 = (m, x1) if g(x0) * g(m) > 0 else (x0, m)
            out.append((x0 + x1) / 2)
    return out


# ====================================================================== courbe de f (quiz 2)
def fc(x):
    return .2 * x ** 3 - 1.8 * x + 1


TICK = r"font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt"


def bords(xs=(), ys=(), xm=None, ym=None):
    """Graduations écrites au bord du cadre (bas et gauche) : aucune ne touche la courbe ni une lecture."""
    s = [r"\node[%s,anchor=north] at ([yshift=-2.5pt]axis cs:%s,%s) {$%s$};" % (TICK, f(x), f(ym), nb(x)) for x in xs]
    s += [r"\node[%s,anchor=east] at ([xshift=-2.5pt]axis cs:%s,%s) {$%s$};" % (TICK, f(xm), f(y), nb(y)) for y in ys]
    return "\n".join("  " + t for t in s) + "\n"


PG = (r"width=5.4cm, height=4.6cm, xmin=-4, xmax=4.1, ymin=-2, ymax=4.6, "
      r"xtick={-3,-2,-1,1,2,3}, ytick={-1,1,2,3,4}, xticklabels={}, yticklabels={}")
BG = r"""
  \addplot[courbe, domain=-3.5:3.5, samples=160] {0.2*x^3-1.8*x+1};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:3.5,3.275) {$\mathcal{C}_f$};
""" + bords(range(-3, 4), range(-1, 5), -4, -2)
for _n in ("b3_enonce", "b4_enonce", "b5_enonce"):
    FIGURES[_n] = graphe(PG, BG)
FIGURES["b3_corrige"] = graphe(PG, BG + r"""
  \lirev{-2}{3}
  \pnt[otGreenDark]{-2}{3}
""", [(r"image de $-2$ : $f(-2) = 3$", "noteV")])
FIGURES["b4_corrige"] = graphe(PG, BG + r"""
  \draw[niveau] (axis cs:-3.9,1) -- (axis cs:3.9,1);
  \lirex{-3}{1} \lirex{3}{1}
  \pnt[otGreenDark]{-3}{1} \pnt[otGreenDark]{0}{1} \pnt[otGreenDark]{3}{1}
""", [(r"droite $y = 1$ : trois points", "noteV"), (r"antécédents de $1$ : $-3$, $0$ et $3$", "noteV")])
Z0 = racines(fc, -3.5, 3.5)
FIGURES["b5_corrige"] = graphe(PG, BG + r"""
  \draw[seuil] (axis cs:-3.9,4) -- (axis cs:3.9,4);
  \lirev{2}{-1}
  \pnt[otGreenDark]{2}{-1} \pnt[otGreenDark]{0}{1} \pnt[otGreenDark]{-3}{1} \pnt[otGreenDark]{3}{1}
""" + "".join(r"  \pnt[otOrange!85!black]{%s}{0}" % f(z) + "\n" for z in Z0), [
    (r"$f(2) = -1$ ; $f(0) = 1$ ; $f(-3) = f(3) = 1$", "noteV"),
    (r"$0$ : trois antécédents ; $4$ : aucun", "noteO")])
DONNEES["courbe"] = {"zeros": Z0, "max_droite": fc(3.5), "max_local": fc(-3 ** .5)}

# ====================================================================== quiz 1
FIGURES["a1_corrige"] = machine("$6$", "$g$", "", "$-1$", r"$g(6) = -1$", haut=("antécédent", "fonction $g$", "image"))
FIGURES["a2_corrige"] = tz(pile([r"$f(-2) = 3 \times (-2)^2 - 5$", r"$f(-2) = 3 \times 4 - 5$", r"$f(-2) = 7$"],
                                [r"$(-2)^2 = 4$", r"$12 - 5$"]),
                           notes(-2.0, -3.05, [(r"et non $-17$ : $(-2)^2 = +4$", "noteG")]))
FIGURES["a3_corrige"] = tz(pile([r"$4x - 7 = 13$", r"$4x = 20$", r"$x = 5$"], [r"$+\,7$ des deux côtés", r"$\div\, 4$ des deux côtés"]),
                           notes(-1.3, -3.05, [(r"contrôle : $g(5) = 20 - 7 = 13$", "noteV")]))


def a4_tableau():
    s, y = tableau((.9, 2.85, 4.75), 5.6, ["égalité", "antécédent", "image"],
                   [[r"$h(4) = 9$", r"$4$", vert(r"$9$")], [r"$h(9) = 4$", r"$9$", vert(r"$4$")],
                    [r"$k(4) = 1$", r"$4$", vert(r"$1$")], [r"$k(1) = 4$", r"$1$", vert(r"$4$")]],
                   [.6] * 4, [["otNavy", "otInk", V]] * 4)
    s += notes(0, y - .15, [(r"entre parenthèses : le nombre de départ", "noteG")])
    return s


FIGURES["a4_corrige"] = tz(a4_tableau())

PA = (r"width=4.8cm, height=4.6cm, xmin=-5, xmax=5, ymin=0, ymax=24.5, xtick={-4,-3,-2,-1,1,2,3,4}, "
      r"ytick={2,4,8,12,16,20}, yticklabels={}")
FIGURES["a5_corrige"] = graphe(PA, bords((), (2, 4, 8, 12, 16, 20), -5, 0) + r"""
  \addplot[courbe, domain=-4.4:4.4, samples=120] {x^2+4};
  \draw[niveau] (axis cs:-4.9,20) -- (axis cs:4.9,20);
  \draw[niveau] (axis cs:-4.9,4) -- (axis cs:4.9,4);
  \draw[seuil] (axis cs:-4.9,2) -- (axis cs:4.9,2);
  \lirex{-4}{20} \lirex{4}{20}
  \pnt[otGreenDark]{-4}{20} \pnt[otGreenDark]{4}{20} \pnt[otGreenDark]{0}{4}
  \pnt[otGreenDark]{-3}{13} \pnt[otGreenDark]{3}{13}
""", [(r"$20$ : deux antécédents, $-4$ et $4$ ; $4$ : un seul, $0$", "noteV"),
      (r"$2$ : aucun, car $x^2 + 4 \geqslant 4$ ; $f(-3) = f(3) = 13$", "noteV")])

# ====================================================================== quiz 2
XS1, YS1 = [-3, -2, -1, 0, 1, 2], [-2, -5, -6, -5, -2, 3]
FIGURES["b1_enonce"] = tz(grille(XS1, YS1))
FIGURES["b1_corrige"] = tz(grille(XS1, YS1, vertes=(-3, 1)),
                           notes(0, -1.45, [(r"$f(-3) = -2$ et $f(1) = -2$ : antécédents $-3$ et $1$", "noteV"),
                                            (r"($-5$ est l'image de $-2$, pas un antécédent)", "noteG")]))
DONNEES["b1"] = {"xs": XS1, "ys": YS1}
FIGURES["b2_corrige"] = tz(pile([r"$f(-1) = 2 \times (-1)^2 - (-1) + 1$", r"$f(-1) = 2 + 1 + 1$", r"$f(-1) = 4$"]),
                           notes(-2.0, -3.05, [(r"$f(-1) = 4$ : l'ordonnée de $A$", "noteV"), (r"donc $A$ est sur la courbe", "noteV")]))

# ====================================================================== quiz 3
FIGURES["c1_corrige"] = tz(
    r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (3.6,.7);",
    r"\filldraw[fill=otOrange!30,draw=%s,line width=.8pt] (3.6,0) rectangle (5.2,.7);" % ORANGE,
    r"\node[text=otInk] at (1.8,.35) {$x$ roses à $2{,}50$ €};",
    r"\node[text=otInk] at (4.4,.35) {vase};",
    r"\draw[decorate,decoration={brace,amplitude=4pt},%s,line width=.7pt] (0,.82) -- (5.2,.82);" % V,
    r"\node[anchor=south,text=%s] at (2.6,1.05) {$P(x) = 2{,}5x + 8$};" % V,
    r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otNavy,line width=.7pt] (0,-.12) -- (3.6,-.12);",
    r"\node[anchor=north,text=otNavy] at (1.8,-.35) {$2{,}5 \times x$ €};",
    r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (3.6,-.12) -- (5.2,-.12);" % ORANGE,
    r"\node[anchor=north,text=%s] at (4.4,-.35) {$8$ € (une fois)};" % ORANGE)
FIGURES["c2_corrige"] = tz(pile([r"$P(6) = 2{,}5 \times 6 + 8$", r"$P(6) = 15 + 8$", r"$P(6) = 23$"]),
                           notes(-1.6, -3.05, [(r"$6$ est un antécédent de $23$", "noteV")]))
FIGURES["c3_corrige"] = tz(pile([r"$2{,}5x + 8 = 35{,}5$", r"$2{,}5x = 27{,}5$", r"$x = 11$"], [r"$-\,8$ des deux côtés", r"$\div\, 2{,}5$ des deux côtés"]),
                           notes(-1.6, -3.05, [(r"contrôle : $P(11) = 27{,}5 + 8 = 35{,}5$", "noteV")]))
PT = (r"width=4.8cm, height=4.2cm, xmin=0, xmax=3.5, ymin=0, ymax=410, xtick={0.5,1,1.5,2,2.5,3}, "
      r"ytick={60,120,180,240,300,360}, xlabel={$t$ (h)}, ylabel={$d$ (km)}")
FIGURES["c4_corrige"] = graphe(PT, r"""
  \addplot[courbe, domain=0:3] {120*x};
  \pnt{3}{360}
  \lirev{1.5}{180}
  \pnt[otGreenDark]{1.5}{180}
""", [(r"$d(t) = 120t$ pour $0 \leqslant t \leqslant 3$", "noteV"), (r"$d(1{,}5) = 180$ km", "noteV")])
PC = r"width=4.4cm, height=4.4cm, xmin=0, xmax=5.4, ymin=0, ymax=27, xtick={1,2,3,4,5}, ytick={4,8,12,16,20,24}"
FIGURES["c5_corrige"] = graphe(PC, r"""
  \addplot[courbe, domain=0:5] {x^2};
  \addplot[courbeB, domain=0:5] {4*x};
  \node[etiq,text=otNavy,anchor=west] at (axis cs:5.1,25) {$A(x) = x^2$};
  \node[etiq,text=otOrange!85!black,anchor=west] at (axis cs:5.1,19.2) {$p(x) = 4x$};
  \pnt{3}{9} \pnt[otOrange!85!black]{3}{12}
  \lirev{4}{16}
  \pnt[otGreenDark]{4}{16}
""", [(r"$A(4) = p(4) = 16$ ; $A(3) = 9$, $p(3) = 12$", "noteV"), (r"$A$ n'est pas une droite : pas proportionnelle", "noteV")])

# ====================================================================== épreuve : la boîte en carton
def Vf(x):
    return x * (24 - 2 * x) ** 2


def patron(xv, lab_x, lab_fond, bas):
    u = .2
    L, c = 24 * u, xv * u
    croix = [(c, 0), (L - c, 0), (L - c, c), (L, c), (L, L - c), (L - c, L - c), (L - c, L), (c, L), (c, L - c), (0, L - c), (0, c), (c, c)]
    s = [r"\fill[otSky] " + " -- ".join("(%s,%s)" % (f(a), f(b)) for a, b in croix) + " -- cycle;",
         r"\fill[otGreen!25] (%s,%s) rectangle (%s,%s);" % (f(c), f(c), f(L - c), f(L - c))]
    for a, b in ((0, 0), (L - c, 0), (0, L - c), (L - c, L - c)):
        s.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,%s) rectangle (%s,%s);" % (ORANGE, f(a), f(b), f(a + c), f(b + c)))
    s += [r"\draw[otNavy,line width=.9pt,line join=round] " + " -- ".join("(%s,%s)" % (f(a), f(b)) for a, b in croix) + " -- cycle;",
          r"\draw[otNavy,line width=.7pt,dash pattern=on 3pt off 2pt] (%s,%s) rectangle (%s,%s);" % (f(c), f(c), f(L - c), f(L - c)),
          # cotes : x (coin haut gauche), 24 cm (dessous), côté du fond (dans le fond, en vert)
          r"\draw[cote] (0,%s) -- (%s,%s);" % (f(L + .25), f(c), f(L + .25)),
          r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (ORANGE, f(c / 2), f(L + .3), lab_x),
          r"\draw[cote] (0,-.3) -- (%s,-.3);" % f(L),
          r"\node[anchor=north,text=otInk] at (%s,-.36) {$24$ cm};" % f(L / 2),
          r"\draw[otGreenDark,line width=.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%s,%s) -- (%s,%s);" % (f(c + .08), f(c + .35), f(L - c - .08), f(c + .35)),
          r"\node[anchor=south,text=otGreenDark] at (%s,%s) {%s};" % (f(L / 2), f(c + .42), lab_fond),
          r"\node[text=otGreenDark] at (%s,%s) {fond};" % (f(L / 2), f(L / 2 + .35))]
    s += notes(0, -.85, bas)
    return s


FIGURES["x1_corrige"] = tz(patron(3, r"$x$", r"$24 - 2x$",
                                  [(r"on replie les quatre bords : hauteur $x$", "noteG"),
                                   (r"boîte : $(24 - 2x) \times (24 - 2x) \times x$", "noteV")]))
FIGURES["x7_corrige"] = tz(patron(4, r"$x = 4$", r"$16$ cm",
                                  [(r"$24 - 2x = 16$, donc $x = 4$", "noteV"), (r"$V(4) = 4 \times 16^2 = 1\,024$ cm³", "noteV")]))
DONNEES["patron"] = {"cote": 24, "x1": 3, "x7": 4}

FIGURES["x2_corrige"] = tz(pile([r"$V(5) = 5 \times (24 - 2 \times 5)^2$", r"$V(5) = 5 \times 14^2 = 5 \times 196$", r"$V(5) = 980$"],
                                [r"parenthèse : $24 - 10 = 14$", ""]),
                           notes(-2.1, -3.05, [(r"et non $5 \times 19^2 = 1\,805$", "noteG")]))
FIGURES["x3_corrige"] = tz(pile([r"$V(2) = 2 \times (24 - 2 \times 2)^2$", r"$V(2) = 2 \times 20^2 = 2 \times 400$", r"$V(2) = 800$"],
                                [r"parenthèse, puis carré", ""]))
XS4 = [1, 2, 3, 4, 5, 6]
YS4 = [Vf(x) for x in XS4]
FIGURES["x4_enonce"] = tz(grille(XS4, YS4, entetes=(r"$x$", r"$V(x)$"), w=.98))
FIGURES["x4_corrige"] = tz(grille(XS4, YS4, vertes=(3,), entetes=(r"$x$", r"$V(x)$"), w=.98),
                           r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (%s,-1.36) -- (%s,-1.36);" % (ORANGE, f(.95 + 4 * .98 + .1), f(.95 + 6 * .98 - .1)),
                           notes(0, -1.75, [(r"$V(3) = 972$ : $3$ est un antécédent de $972$", "noteV"),
                                            (r"$980 > 972 > 864$ : un autre antécédent", "noteO"),
                                            (r"entre $5$ et $6$, absent du tableau", "noteO")]))
DONNEES["x4"] = {"xs": XS4, "ys": YS4}

PV = (r"width=5.2cm, height=4.4cm, xmin=0, xmax=13.2, ymin=0, ymax=1330, xtick={2,4,6,8,10,12}, "
      r"ytick={200,400,600,800,1000,1200}, xlabel={$x$}, ylabel={$V(x)$}")
BV = r"""
  \addplot[courbe, domain=0:12, samples=160] {x*(24-2*x)^2};
"""
FIGURES["x6_enonce"] = graphe(PV, BV)
FIGURES["x5_corrige"] = graphe(PV, BV + r"""
  \lirev{6}{864}
  \pnt[otGreenDark]{6}{864}
""", [(r"$V(6) = 864$ : $A(6\ ;\ 864)$ est sur la courbe", "noteV")])
Z500 = racines(lambda x: Vf(x) - 500, 0, 12)
FIGURES["x6_corrige"] = graphe(PV, BV + r"""
  \draw[seuil] (axis cs:0,1100) -- (axis cs:12.8,1100);
  \draw[niveau] (axis cs:0,500) -- (axis cs:12.8,500);
  \lirev{4}{1024}
  \pnt[otGreenDark]{4}{1024} \pnt[otGreenDark]{12}{0}
""" + "".join(r"  \lirex{%s}{500} \pnt[otGreenDark]{%s}{500}" % (f(z), f(z)) + "\n" for z in Z500), [
    (r"maximum : $V(4) = 1\,024$ ; $V(12) = 0$", "noteV"),
    (r"$500$ : deux antécédents", "noteV"), (r"$1\,100$ : aucun antécédent", "noteO")])
Z972 = racines(lambda x: Vf(x) - 972, 0, 12)
FIGURES["x8_corrige"] = graphe(PV, BV + r"""
  \draw[niveau] (axis cs:0,972) -- (axis cs:12.8,972);
""" + "".join(r"  \lirex{%s}{972} \pnt[otGreenDark]{%s}{972}" % (f(z), f(z)) + "\n" for z in Z972), [
    (r"$972$ : deux antécédents, $3$ et environ $5{,}1$", "noteV"),
    (r"$V(4) = 1\,024$ : $1\,024$ est l'image de $4$", "noteV")])
DONNEES["V"] = {"z500": Z500, "z972": Z972}
