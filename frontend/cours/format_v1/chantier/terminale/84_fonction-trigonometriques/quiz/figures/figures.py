# -*- coding: utf-8 -*-
"""Figures du quiz « Fonctions sinus et cosinus » (Terminale, notion 84).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark).
Cercles trigonométriques : même construction que les figures du cours (rayon = unité,
étiquettes posées à l'extérieur du cercle). COURBES : expressions tracées, recontrôlées
dans verif_quiz.py ; POINTS : points calculés.
"""
import math

PI = math.pi
V = "otGreenDark"
N = "otNavy"
S3, S2 = math.sqrt(3) / 2, math.sqrt(2) / 2

COURBES = {}
POINTS = {}
FIGURES = {}


def _n(v):
    return f"{v:.4f}"


def _pt(t, r=1.0):
    return "(" + _n(r * math.cos(t)) + "," + _n(r * math.sin(t)) + ")"


def cercle(R=2.4, points=(), avant="", apres="", O=True, xmin=-1.3, xmax=1.38, ymin=-1.3, ymax=1.38):
    """Cercle trigonométrique. points : (t, étiquette, couleur, ancre|None, écart) ; ancre None = radiale."""
    s = [r"\begin{tikzpicture}[x=" + str(R) + "cm,y=" + str(R) + "cm,line cap=round,line join=round]"]
    s.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (" + _n(xmin) + ",0) -- (" + _n(xmax) + ",0);")
    s.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (0," + _n(ymin) + ") -- (0," + _n(ymax) + ");")
    s.append(avant)
    s.append(r"\draw[otNavy,line width=1pt] (0,0) circle (1);")
    if O:
        s.append(r"\node[anchor=north east,inner sep=1.5pt,text=otInk] at (-0.02,-0.02) {$O$};")
    s.append(apres)
    for p in points:
        t, lab_, col = p[0], p[1], p[2]
        anc = p[3] if len(p) > 3 else None
        ecart = p[4] if len(p) > 4 else 0.06
        s.append(r"\fill[" + col + "] " + _pt(t) + " circle (2.2pt);")
        if lab_:
            if anc is None:
                anc = f"{(math.degrees(t) + 180) % 360:.0f}"
            s.append(r"\node[anchor=" + anc + ",inner sep=1.2pt,text=" + col + "] at " + _pt(t, 1 + ecart) + " {" + lab_ + "};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(x for x in s if x)


def F(num, den, signe=""):
    return "$" + signe + r"\dfrac{" + num + "}{" + den + "}$"


def arc_vert(t1, t2):
    return (r"\draw[otGreen,line width=3pt,line cap=butt] " + _pt(t1) + " arc (" +
            f"{math.degrees(t1):.3f}:{math.degrees(t2):.3f}" + ":1);")


def seuil_h(y, x1=-1.22, x2=1.22):
    return r"\draw[seuil] (" + _n(x1) + "," + _n(y) + ") -- (" + _n(x2) + "," + _n(y) + ");"


def seuil_v(x, y1=-1.2, y2=1.2):
    return r"\draw[seuil] (" + _n(x) + "," + _n(y1) + ") -- (" + _n(x) + "," + _n(y2) + ");"


def lab(x, y, texte, ancre, couleur="otMuted"):
    return r"\node[anchor=" + ancre + ",inner sep=1.5pt,text=" + couleur + "] at (" + _n(x) + "," + _n(y) + ") {" + texte + "};"


def guides(t):
    c, s = math.cos(t), math.sin(t)
    return (r"\draw[guide] " + _pt(t) + " -- (" + _n(c) + ",0);" "\n"
            r"\draw[guide] " + _pt(t) + " -- (0," + _n(s) + ");")


def courbe(nom, expr, domaine, style="courbe", samples=300, extra=""):
    COURBES.setdefault(nom, []).append((expr, domaine))
    return rf"  \addplot[{style}, domain={domaine}, samples={samples}{extra}] {{{expr}}};"


def xlab_bas(valeurs, y):
    """Graduations de l'axe des abscisses posées sous le graphique (les courbes passent des deux côtés de l'axe)."""
    return "\n".join(r"  \node[anchor=north,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.3pt] at (axis cs:%.4f,%s) {$%s$};"
                     % (v, y, t) for v, t in valeurs)


def repere(cadre, corps, axe="otTrig"):
    return "\n\\begin{tikzpicture}\n\\begin{axis}[" + axe + ", " + cadre + "]\n" + corps + "\n\\end{axis}\n\\end{tikzpicture}"


P2, P3, P4, P6 = r"\frac{\pi}{2}", r"\frac{\pi}{3}", r"\frac{\pi}{4}", r"\frac{\pi}{6}"

# --------------------------------------------------------------- a1 : M(pi/6)
_ANGLE = (r"\draw[otNavy,line width=0.9pt] (0,0) -- " + _pt(PI / 6) + ";" "\n"
          r"\draw[otMuted,line width=0.7pt,-{Stealth[length=1.6mm]}] (0.26,0) arc (0:30:0.26);" "\n"
          r"\node[text=otMuted,inner sep=1pt,font=\small] at " + _pt(PI / 12 - 0.03, 0.5) + r" {$\frac{\pi}{6}$};")
FIGURES["a1_enonce"] = cercle(R=2.3, avant=_ANGLE, points=[(PI / 6, r"$M$", N)])
FIGURES["a1_corrige"] = cercle(
    R=2.3,
    avant=_ANGLE + "\n" + guides(PI / 6) + "\n"
    + r"\fill[otGreenDark] (" + _n(S3) + r",0) circle (1.6pt);" "\n"
    + r"\fill[otGreenDark] (0,0.5) circle (1.6pt);" "\n"
    + lab(S3 - 0.03, -0.03, F(r"\sqrt{3}", "2"), "north east", V) + "\n"
    + lab(-0.03, 0.5, F("1", "2"), "east", V),
    points=[(PI / 6, r"$M$", V)],
)
POINTS["a1"] = (S3, 0.5)

# --------------------------------------------------------------- a2 : sinus impaire (symétrie par rapport à O)
_X2 = 2.2
POINTS["a2"] = [(_X2, math.sin(_X2)), (-_X2, -math.sin(_X2))]
FIGURES["a2_corrige"] = repere(
    r"width=7.2cm, height=4cm, xmin=-3.9, xmax=3.9, ymin=-1.45, ymax=1.3, xtick={-3.1416,-1.5708,1.5708,3.1416}, xticklabels={}, ytick={-1,1}",
    xlab_bas([(-PI, r"-\pi"), (-PI / 2, r"-\frac{\pi}{2}"), (PI / 2, r"\frac{\pi}{2}"), (PI, r"\pi")], -1.45) + "\n"
    + courbe("a2_corrige", "sin(x)", "-3.6:3.6") + "\n"
    + r"  \draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:" + _n(-_X2) + "," + _n(-math.sin(_X2)) + ") -- (axis cs:" + _n(_X2) + "," + _n(math.sin(_X2)) + ");" "\n"
    + r"  \pnt[otGreenDark]{" + _n(_X2) + "}{" + _n(math.sin(_X2)) + r"} \pnt[otGreenDark]{" + _n(-_X2) + "}{" + _n(-math.sin(_X2)) + "}" "\n"
    + r"  \pnt[otGreenDark]{0}{0}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south west] at (axis cs:0.35,1.34) {symétrie de centre $O$};"
)

# --------------------------------------------------------------- a3 : cos x = 3/5, x dans [-pi/2 ; 0]
_T3 = math.atan2(-0.8, 0.6)
POINTS["a3"] = (math.cos(_T3), math.sin(_T3))
FIGURES["a3_corrige"] = cercle(
    R=2.3,
    avant=(r"\draw[otOrange!70,line width=2.4pt,line cap=butt] (0,-1) arc (-90:0:1);" "\n"
           + guides(_T3) + "\n"
           + r"\fill[otGreenDark] (0.6,0) circle (1.6pt);" "\n"
           + r"\fill[otGreenDark] (0,-0.8) circle (1.6pt);" "\n"
           + lab(0.6, 0.03, F("3", "5"), "south", N) + "\n"
           + lab(-0.03, -0.8, F("4", "5", "-"), "east", V)),
    points=[(_T3, r"$M(x)$", V, "north west", 0.06)],
)

# --------------------------------------------------------------- a5 : sin(3x)/x tend vers 3 en 0
FIGURES["a5_corrige"] = repere(
    r"width=6.6cm, height=4.4cm, xmin=-3.3, xmax=3.3, ymin=-1.3, ymax=3.6, xtick={-3,-2,-1,1,2,3}, xticklabels={}, ytick={1,2,3}",
    xlab_bas([(v, str(v)) for v in (-3, -2, -1, 1, 2, 3)], -1.3) + "\n"
    + courbe("a5_corrige", "sin(3*x)/x", "-3.1:-0.02", samples=301) + "\n"
    + courbe("a5_corrige", "sin(3*x)/x", "0.02:3.1", samples=301) + "\n"
    + r"  \pntv[otGreenDark]{0}{3}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south west] at (axis cs:0.3,3.65) {limite $3$ en $0$};"
)

# --------------------------------------------------------------- b1 : cos x = 1/2 sur [-pi ; pi]
FIGURES["b1_corrige"] = cercle(
    R=2.3,
    avant=seuil_v(0.5) + "\n" + lab(0.47, -0.03, F("1", "2"), "north east"),
    points=[(PI / 3, F(r"\pi", "3"), V, "south west", 0.08), (-PI / 3, F(r"\pi", "3", "-"), V, "north west", 0.08)],
)

# --------------------------------------------------------------- b3 : sin x >= sqrt(3)/2 sur [0 ; 2pi]
_B3 = seuil_h(S3) + "\n" + lab(1.24, S3, F(r"\sqrt{3}", "2"), "west")
FIGURES["b3_enonce"] = cercle(R=2.3, avant=_B3, xmax=1.38)
FIGURES["b3_corrige"] = cercle(
    R=2.3,
    avant=_B3 + "\n" + arc_vert(PI / 3, 2 * PI / 3),
    points=[(PI / 3, F(r"\pi", "3"), V, "south west", 0.08), (2 * PI / 3, F(r"2\pi", "3"), V, "south east", 0.08)],
)

# --------------------------------------------------------------- b5 : sin(x^2) n'est pas périodique
_Z = [math.sqrt(k * PI) for k in range(6)]
POINTS["b5"] = _Z
FIGURES["b5_corrige"] = repere(
    r"width=7cm, height=4.2cm, xmin=-0.3, xmax=4.4, ymin=-1.35, ymax=1.5, xtick={1,2,3,4}, xticklabels={}, ytick={-1,1}",
    xlab_bas([(v, str(v)) for v in (1, 2, 3, 4)], -1.35) + "\n"
    + courbe("b5_corrige", "sin(x^2)", "0:4.15", samples=700) + "\n"
    + r"  \draw[otGreenDark,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (axis cs:0,1.28) -- (axis cs:" + _n(_Z[1]) + ",1.28);" "\n"
    + r"  \draw[otGreenDark,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (axis cs:" + _n(_Z[4]) + ",1.28) -- (axis cs:" + _n(_Z[5]) + ",1.28);" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.2,1.55) {des arches de plus en plus étroites};"
)

# --------------------------------------------------------------- c1 : M(x) et M(pi - x)
_T1 = 0.9
FIGURES["c1_corrige"] = cercle(
    R=2.3,
    avant=(r"\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] " + _pt(_T1) + " -- " + _pt(PI - _T1) + ";" "\n"
           + r"\draw[guide] " + _pt(_T1) + " -- (" + _n(math.cos(_T1)) + ",0);" "\n"
           + r"\draw[guide] " + _pt(PI - _T1) + " -- (" + _n(-math.cos(_T1)) + ",0);" "\n"
           + lab(math.cos(_T1), -0.03, r"$\cos x$", "north", N) + "\n"
           + lab(-math.cos(_T1), -0.03, r"$-\cos x$", "north", V)),
    points=[(_T1, r"$M(x)$", N, "south west", 0.06), (PI - _T1, r"$M(\pi - x)$", V, "south east", 0.06)],
)
POINTS["c1"] = [(math.cos(_T1), math.sin(_T1)), (math.cos(PI - _T1), math.sin(PI - _T1))]

# --------------------------------------------------------------- c2 : cos(2x) sur [0 ; pi]
FIGURES["c2_corrige"] = repere(
    r"width=6.6cm, height=4.2cm, xmin=-0.25, xmax=3.6, ymin=-1.4, ymax=1.35, xtick={0.7854,1.5708,2.3562,3.1416}, xticklabels={}, ytick={-1,1}",
    xlab_bas([(PI / 4, P4), (PI / 2, P2), (3 * PI / 4, r"\frac{3\pi}{4}"), (PI, r"\pi")], -1.4) + "\n"
    + courbe("c2_corrige", "cos(2*x)", "0:1.5708") + "\n"
    + courbe("c2_corrige", "cos(2*x)", "1.5708:3.1416", style="otGreenDark, line width=1.6pt") + "\n"
    + r"  \pnt[otGreenDark]{1.5708}{-1}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=south] at (axis cs:2.36,1.4) {croissante sur $\left[\frac{\pi}{2}\,;\pi\right]$};"
)

# --------------------------------------------------------------- c4 : cos x >= 1 - x sur [0 ; +oo[
FIGURES["c4_corrige"] = repere(
    r"width=6.4cm, height=4.6cm, xmin=-0.25, xmax=3.4, ymin=-2.3, ymax=1.6, xtick={1,2,3}, ytick={-2,-1,1}",
    courbe("c4_corrige", "cos(x)", "0:3.1", extra=", name path=c") + "\n"
    + r"  \addplot[otOrange, line width=1.1pt, domain=0:3.1, samples=2, name path=d] {1-x};" "\n"
    + r"  \addplot[otGreen!30] fill between[of=c and d];" "\n"
    + r"  \pnt[otGreenDark]{0}{1}" "\n"
    + r"  \node[etiq,text=otNavy,anchor=south west] at (axis cs:1.06,1.02) {$y=\cos x$};" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:3.16,-1.78) {$y=1-x$};" "\n"
    + r"  \node[note,text=otGreenDark,anchor=west] at (axis cs:2.1,0.5) {$d(x) \ge 0$};"
)

# --------------------------------------------------------------- épreuve : le port (contexte, sans réponse)
FIGURES["ex_contexte"] = r"""
\begin{tikzpicture}[line cap=round,line join=round]
  \fill[pattern=north east lines, pattern color=otMuted] (0,-0.28) rectangle (6.2,0);
  \fill[otSky] (0,0) rectangle (6.2,2.0);
  \draw[otMuted,line width=0.9pt] (0,0) -- (6.2,0);
  \fill[otMuted!30] (-0.8,-0.28) rectangle (0,3.2);
  \draw[otMuted,line width=0.9pt] (0,-0.28) -- (0,3.2);
  \draw[otNavy,line width=1pt] (0,2.0) -- (6.2,2.0);
  \fill[otNavy!12,draw=otNavy,line width=0.9pt] (3.4,2.45) -- (5.7,2.45) -- (5.3,1.6) -- (3.8,1.6) -- cycle;
  \draw[otNavy,line width=0.9pt] (4.5,2.45) -- (4.5,4.0);
  \fill[otNavy!22,draw=otNavy,line width=0.8pt] (4.56,3.9) -- (4.56,2.6) -- (5.45,2.6) -- cycle;
  \draw[otNavy,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (1.3,0) -- (1.3,2.0);
  \node[anchor=west,text=otNavy,inner sep=1.5pt] at (1.42,1.0) {$h(t)$};
  \node[note,anchor=north] at (3.1,-0.32) {fond du port};
  \node[note,anchor=south] at (-0.4,3.24) {quai};
  \node[note,anchor=south west] at (0.12,2.06) {niveau de l'eau};
\end{tikzpicture}"""

# --------------------------------------------------------------- épreuve : courbes de h sur [0 ; 12]
H = "4+2*cos(pi*x/6)"
CH = (r"width=6.8cm, height=4.4cm, xmin=-0.5, xmax=13.2, ymin=-0.4, ymax=7.6, xtick={2,4,6,8,10,12}, ytick={2,4,6},"
      r" xlabel={$t$}, ylabel={$h$}")
FIGURES["x5_corrige"] = repere(
    CH,
    courbe("x5_corrige", H, "0:12") + "\n"
    + r"  \guides{6}{2}" "\n"
    + r"  \pnt{0}{6} \pnt{12}{6}" "\n"
    + r"  \pnt[otGreenDark]{6}{2}" "\n"
    + r"  \node[note,text=otGreenDark,anchor=north west] at (axis cs:6.35,1.6) {$2$ m};"
)
FIGURES["x6_corrige"] = repere(
    CH,
    r"  \draw[seuil] (axis cs:0,5) -- (axis cs:12.4,5);" "\n"
    + courbe("x6_corrige", H, "0:12") + "\n"
    + r"  \sol{0}{2} \sol{10}{12}" "\n"
    + r"  \guidev{2}{5} \guidev{10}{5}" "\n"
    + r"  \pnt[otGreenDark]{2}{5} \pnt[otGreenDark]{10}{5}" "\n"
    + r"  \node[etiq,text=otOrange!80!black,anchor=west] at (axis cs:12.5,5) {$5$ m};" "\n"
)
POINTS["x6"] = [(2, 5), (10, 5)]
