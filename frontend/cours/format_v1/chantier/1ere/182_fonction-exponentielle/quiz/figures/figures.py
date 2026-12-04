# -*- coding: utf-8 -*-
r"""Figures du quiz « Fonction exponentielle » (mathématiques Première, notion 182).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du gabarit commun (otWeb, courbe, \pnt, \sol, \borneO, guide, seuil, note) + styles du quiz.
Toutes les courbes sont tracées point par point à partir des fonctions des énoncés (calcul Python) ; valeurs relues
par verif_quiz.py (POINTS). Énoncés en bleu marine et orange, sans réponse et sans vert ; corrigés en vert ;
explications courtes sous le repère (largeur pensée pour le téléphone).
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,fill=white,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  tanV/.style={otGreenDark,line width=1.1pt},
  courbeV/.style={otGreenDark,line width=1.35pt},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  flV/.style={otGreenDark,line width=0.8pt,-{Stealth[length=2mm]}},
  tabT/.style={otMuted,line width=0.6pt},
  tabP/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  cel/.style={font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,inner sep=1pt},
  celV/.style={cel,text=otGreenDark},
}
"""
FIGURES = {}
POINTS = {}
E = math.exp


def f(x):
    s = f"{x:.4f}"
    return "0.0000" if s == "-0.0000" else s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def courbe(g, a, b, style="courbe", n=120):
    pts = " ".join(f"({f(a + (b - a) * k / n)},{f(g(a + (b - a) * k / n))})" for k in range(n + 1))
    return f"\\addplot[{style}] coordinates {{{pts}}};\n"


def droite(p, m, a, b, style):
    """Droite y = p + m x tracée de a à b."""
    return f"\\draw[{style}] (axis cs:{f(a)},{f(p + m * a)}) -- (axis cs:{f(b)},{f(p + m * b)});\n"


def axe(fen, xt, yt, corps, w=5.0, h=3.6, xl="$x$", yl="$y$", opts=""):
    xmin, xmax, ymin, ymax = fen
    xt, yt = (xt or r"\empty"), (yt or r"\empty")
    return (f"\\begin{{axis}}[otWeb, name=ax, grid=none, width={w}cm, height={h}cm, xmin={xmin}, xmax={xmax}, "
            f"ymin={ymin}, ymax={ymax}, xtick={xt if xt.startswith(chr(92)) else "{" + xt + "}"}, ytick={yt if yt.startswith(chr(92)) else "{" + yt + "}"}, xlabel={{{xl}}}, ylabel={{{yl}}}"
            f"{', ' + opts if opts else ''}]\n{corps}\\end{{axis}}\n")


def notes(lignes, pas=0.5, ref="ax.outer south west", dy=-0.05):
    s = ""
    for i, (t, st) in enumerate(lignes):
        s += f"\\node[{st},anchor=north west,align=left] at ($({ref})+(0.1,{dy - pas * i:.2f})$) {{{t}}};\n"
    return s


def lab(x, y, texte, style, ancre):
    return f"\\node[{style},anchor={ancre}] at (axis cs:{f(x)},{f(y)}) {{{texte}}};\n"


def pnt(x, y, couleur="otNavy"):
    return f"\\pnt[{couleur}]{{{f(x)}}}{{{f(y)}}}\n"


def triangle(x0, y0, dx, m, lab_dx, lab_dy, pos_dy=0.5):
    """Triangle de pente : on avance de dx (étiquette au-dessus), on descend ou monte de m·dx (étiquette à droite)."""
    x1, y1 = x0 + dx, y0 + m * dx
    s = (f"\\draw[otGreenDark,line width=0.9pt] (axis cs:{f(x0)},{f(y0)}) -- (axis cs:{f(x1)},{f(y0)}) "
         f"-- (axis cs:{f(x1)},{f(y1)});\n")
    s += lab((x0 + x1) / 2, y0, lab_dx, "legV", "south")
    s += lab(x1, y0 + (y1 - y0) * pos_dy, lab_dy, "legV", "west")
    return s


def tableau(xs, lignes, var=None, L=1.75, W=4.0, h=0.62, hv=1.4, marge=0.5, fl_g=0.62, fl_d=0.62):
    """Tableau de signes (et de variations) à trois abscisses.

    xs : les trois abscisses (TeX) ; lignes : [(libellé, [signe1, zéro, signe2], vert)] où zéro vaut '0' ou '' ;
    var : (libellé, [valeur gauche (bas), valeur centre (haut), valeur droite (bas)], vert) ou None.
    La barre pointillée du milieu est interrompue autour de chaque « 0 » (jamais de texte sur un trait).
    """
    xg, xm, xd = L + marge, L + W / 2, L + W - marge
    n = len(lignes) + 1
    bas = -h * n - (hv if var else 0)
    s = f"\\draw[tabT] (0,0) rectangle ({f(L + W)},{f(bas)});\n"
    s += f"\\draw[tabT] ({f(L)},0) -- ({f(L)},{f(bas)});\n"
    for i in range(1, n + (1 if var else 0)):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(L + W)},{f(-h * i)});\n"
    s += f"\\node[cel] at ({f(L / 2)},{f(-h / 2)}) {{$x$}};\n".replace("$x$", xs[0])
    for x, t in zip((xg, xm, xd), xs[1:]):
        s += f"\\node[cel] at ({f(x)},{f(-h / 2)}) {{{t}}};\n"
    for i, (libelle, (s1, z, s2), vert) in enumerate(lignes, start=1):
        st = "cel,text=otGreenDark" if vert else "cel"
        yc = -h * i - h / 2
        s += f"\\node[{st}] at ({f(L / 2)},{f(yc)}) {{{libelle}}};\n"
        s += f"\\node[{st}] at ({f((xg + xm) / 2)},{f(yc)}) {{${s1}$}};\n"
        s += f"\\node[{st}] at ({f((xm + xd) / 2)},{f(yc)}) {{${s2}$}};\n"
        haut, bas_l = -h * i, -h * (i + 1)
        if z:
            s += f"\\node[{st}] at ({f(xm)},{f(yc)}) {{${z}$}};\n"
            s += f"\\draw[tabP] ({f(xm)},{f(haut)}) -- ({f(xm)},{f(yc + 0.17)});\n"
            s += f"\\draw[tabP] ({f(xm)},{f(yc - 0.17)}) -- ({f(xm)},{f(bas_l)});\n"
        else:
            s += f"\\draw[tabP] ({f(xm)},{f(haut)}) -- ({f(xm)},{f(bas_l)});\n"
    if var:
        libelle, (vg, vm, vd), vert = var
        st = "cel,text=otGreenDark" if vert else "cel"
        couleur = "otGreenDark" if vert else "otNavy"
        haut = -h * (n)
        yb, yh = bas + 0.3, haut - 0.3
        s += f"\\node[{st}] at ({f(L / 2)},{f((haut + bas) / 2)}) {{{libelle}}};\n"
        s += f"\\node[{st}] at ({f(xg)},{f(yb)}) {{{vg}}};\n"
        s += f"\\node[{st}] at ({f(xm)},{f(yh)}) {{{vm}}};\n"
        s += f"\\node[{st}] at ({f(xd)},{f(yb)}) {{{vd}}};\n"
        fl = f"{couleur},line width=0.8pt,-{{Stealth[length=2mm]}}"
        s += f"\\draw[{fl}] ({f(xg + 0.25)},{f(yb + 0.22)}) -- ({f(xm - fl_g)},{f(yh - 0.2)});\n"
        s += f"\\draw[{fl}] ({f(xm + fl_g)},{f(yh - 0.2)}) -- ({f(xd - fl_d)},{f(yb + 0.22)});\n"
    return s, bas


# ====================================================================== quiz 1 : définition, Euler, calculs
def a1_corrige():
    c = courbe(E, -2.6, 1.3)
    c += courbe(lambda x: 3 * E(x), -2.6, 0.9, style="courbeV")
    c += pnt(0, 1) + pnt(0, 3, "otGreenDark")
    c += lab(1.36, E(1.3), "$e^x$", "legN", "west")
    c += lab(0.96, 3 * E(0.9), "$3e^x$", "legV", "west")
    c += lab(0.1, 2.85, "$3$", "legV", "north west")
    POINTS["a1"] = {"g0": 3 * E(0), "f0": E(0)}
    s = axe((-2.6, 2.2, -0.5, 7.6), "-2,-1,1", "1", c, w=5.0, h=3.8)
    s += notes([(r"$(3e^x)' = 3e^x$ : elle vérifie aussi $f' = f$", "legV"),
                (r"mais elle vaut $3$ en $0$ : il faut $f(0) = 1$", "legV")])
    return fig(s)


def a2_corrige():
    h = 0.4
    eu = [(h * k, (1 + h) ** k) for k in range(4)]
    c = courbe(E, -0.25, 1.2)
    c += "\\addplot[otGreenDark, line width=1.1pt] coordinates {" + " ".join(f"({f(x)},{f(y)})" for x, y in eu) + "};\n"
    c += f"\\guidev{{1.2}}{{{f(E(1.2))}}}\n"
    c += "".join(pnt(x, y, "otGreenDark") for x, y in eu) + pnt(1.2, E(1.2))
    c += lab(1.12, 3.45, r"$e^{1{,}2} \approx 3{,}32$", "legN", "east")
    c += lab(1.26, eu[-1][1], "$2{,}744$", "legV", "west")
    c += lab(0.5, 1.25, r"Euler\\$h = 0{,}4$", "legV", "north west")
    POINTS["a2"] = {"euler": eu, "e12": E(1.2)}
    s = axe((-0.3, 1.5, -0.3, 3.9), "0.4,0.8,1.2", "1,2,3", c, w=4.4, h=3.6)
    s += notes([(r"à chaque pas, on multiplie par $1{,}4$", "legV"),
                (r"$y_3 = 1{,}4^3 = 2{,}744$ (sous la courbe)", "legV")])
    return fig(s)


def a4_corrige():
    u = [(n, 3 * E(-0.4 * n)) for n in range(7)]
    c = "".join(pnt(n, v, "otGreenDark") for n, v in u)
    c += r"\draw[flV] (axis cs:0.1,2.95) to[bend left=40] (axis cs:0.92,2.1);" "\n"
    c += lab(1.15, 2.6, r"$\times\, e^{-0{,}4}$", "legV", "west")
    POINTS["a4"] = {"u": u, "q": E(-0.4)}
    s = axe((-0.6, 6.9, -0.3, 3.5), "1,2,3,4,5,6", "1,2,3", c, w=5.0, h=3.2, xl="$n$", yl="$u_n$")
    s += notes([(r"$u_{n+1} = e^{-0{,}4} \times u_n$ ; $q \approx 0{,}67$", "legV"),
                (r"$0 < q < 1$ et $u_0 = 3 > 0$ : décroissante", "legV")])
    return fig(s)


# ====================================================================== quiz 2 : courbe, équations
def b1_corrige():
    c = courbe(E, -4.1, 1.05)
    for x in (-3, -2, -1):
        c += f"\\draw[guideV] (axis cs:{x},0) -- (axis cs:{x},{f(E(x))});\n" + pnt(x, E(x), "otGreenDark")
    c += lab(1.1, E(1.05), "$y = e^x$", "legN", "west")
    POINTS["b1"] = {"v": [E(-1), E(-2), E(-3)]}
    s = axe((-4.3, 2.4, -0.4, 3.2), "-3,-2,-1", "1,2", c, w=5.2, h=3.2)
    s += notes([(r"$e^x > 0$ pour tout $x$ : jamais sur l'axe", "legV"),
                (r"$e^{-1} \approx 0{,}37$ ; $e^{-2} \approx 0{,}14$ ; $e^{-3} \approx 0{,}05$", "legV")])
    return fig(s)


def b2_corrige():
    hh = -0.6
    c = courbe(E, -1.3, math.log(2.15))
    c += droite(1, 1, -1.2, 0.95, "tanV")
    c += f"\\guidev{{{hh}}}{{{f(E(hh))}}}\n"
    c += pnt(0, 1, "otGreenDark") + pnt(hh, E(hh)) + pnt(hh, 1 + hh, "otGreenDark")
    c += lab(-0.66, 0.6, "$e^h$", "legN", "south east")
    c += lab(-0.52, 0.36, "$1 + h$", "legV", "north west")
    c += lab(0.8, 2.2, "$y = e^x$", "legN", "west")
    c += lab(0.42, 1.25, "$y = x + 1$", "legV", "north west")
    POINTS["b2"] = {"approx": 1 - 0.04, "exact": E(-0.04)}
    s = axe((-1.3, 1.05, -0.25, 2.25), str(hh), "1", c, w=4.8, h=3.6, opts="xticklabels={$h$}")
    s += notes([(r"près de $0$ : $e^h \approx 1 + h$ (tangente)", "legV"),
                (r"$h = -0{,}04$ : $1 + h = 0{,}96$", "legV"),
                (r"calculatrice : $e^{-0{,}04} \approx 0{,}9608$", "legG")])
    return fig(s)


def b4_corrige():
    c = courbe(E, -2.3, 0)
    c += courbe(E, 0, math.log(4.1), style="otGreenDark,line width=1.35pt")
    c += r"\draw[seuil] (axis cs:-2.3,1) -- (axis cs:1.7,1);" "\n"
    c += r"\sol{0}{1.5}" "\n" r"\borneO{0}" "\n"
    c += lab(-2.25, 1.05, "$y = 1$", "legO", "south west")
    c += lab(1.3, 2.4, "$e^X > 1$", "legV", "west")
    c += lab(0.85, -0.12, "$X > 0$", "legV", "north")
    POINTS["b4"] = {"seuil": E(0)}
    s = axe((-2.3, 1.7, -0.45, 4.3), "", "", c, w=4.8, h=3.4, xl="$X$")
    s += notes([(r"$e^X > 1 = e^0 \iff X > 0$", "legV"),
                (r"avec $X = -x + 5$ : $-x + 5 > 0 \iff x < 5$", "legV")], dy=-0.32)
    return fig(s)


def b5_corrige():
    t, bas = tableau([r"$x$", r"$-\infty$", "$3$", r"$+\infty$"],
                     [(r"$3 - x$", ("+", "0", "-"), False),
                      (r"$e^{2x}$", ("+", "", "+"), False),
                      (r"$f(x)$", ("+", "0", "-"), True)])
    POINTS["b5"] = {"f_moins1": 4 * E(-2)}
    t += notes([(r"$e^{2x} > 0$ : $f(x)$ a le signe de $3 - x$", "legV"),
                (r"$f(-1) = 4e^{-2} > 0$", "legV")], ref=f"0,{f(bas)}", dy=-0.12)
    return fig(t)


# ====================================================================== quiz 3 : e^{kt}, modèles
def c2_corrige():
    g = lambda t: 4 * E(-0.5 * t)  # noqa: E731
    c = courbe(g, 0, 6.3)
    c += droite(4, -2, 0, 2.15, "tanV")
    c += pnt(0, 4, "otGreenDark")
    c += triangle(0, 4, 1, -2, "$+1$", "$-2$")
    c += lab(2.7, 1.35, r"$y = 4e^{-0{,}5t}$", "legN", "south west")
    POINTS["c2"] = {"g0": g(0), "pente": -2}
    s = axe((-0.45, 6.5, -0.6, 4.8), "1,3,5", "2,4", c, w=5.0, h=3.6, xl="$t$")
    s += notes([(r"$g'(t) = -2e^{-0{,}5t}$ ; $g'(0) = -2$", "legV"),
                (r"tangente en $(0\,;4)$ : $y = -2t + 4$", "legV")])
    return fig(s)


C3 = [(-0.4, r"$\mathscr{C}_1$"), (1.5, r"$\mathscr{C}_2$"), (-1.5, r"$\mathscr{C}_3$"), (0.4, r"$\mathscr{C}_4$")]


def c3_fig(cor):
    c = ""
    st = "leg,text=otGreenDark" if cor else "legN"
    for k, nom in C3:
        g = (lambda kk: (lambda t: E(kk * t)))(k)
        if abs(k) > 1:
            borne = math.log(4.4) / abs(k)
            a, b = (-2.6, borne) if k > 0 else (-borne, 2.6)
            c += courbe(g, a, b)
            x_lab, anc = (b + 0.06, "west") if k > 0 else (a - 0.06, "east")
            c += lab(x_lab, 4.4, nom, st, anc)
        else:
            c += courbe(g, -2.6, 2.6)
            x_lab, anc = (2.65, "west") if k > 0 else (-2.65, "east")
            c += lab(x_lab, E(abs(k) * 2.6), nom, st, anc)
    c += pnt(0, 1)
    POINTS["c3"] = {nom: k for k, nom in C3}
    s = axe((-2.6, 2.6, -0.3, 4.7), "-2,-1,1,2", "2,4", c, w=5.0, h=3.6, xl="$t$")
    if cor:
        s += notes([(r"croissantes : $\mathscr{C}_2 \to e^{1{,}5t}$ ; $\mathscr{C}_4 \to e^{0{,}4t}$", "legV"),
                    (r"décroissantes : $\mathscr{C}_3 \to e^{-1{,}5t}$ ; $\mathscr{C}_1 \to e^{-0{,}4t}$", "legV"),
                    (r"plus $|k|$ est grand, plus la courbe est raide", "legG")])
    return fig(s)


def c4_corrige():
    P = lambda t: 800 * E(0.15 * t)  # noqa: E731
    c = courbe(P, 0, 4.4)
    c += "".join(pnt(t, P(t), "otGreenDark") for t in range(5))
    for t in range(1, 5):
        v = round(P(t))
        txt = f"{v // 1000}\\,{v % 1000:03d}" if v >= 1000 else str(v)
        c += lab(t - 0.06, P(t) + 40, f"${txt}$", "legV", "south east")
    POINTS["c4"] = {"P": [P(t) for t in range(5)], "q": E(0.15)}
    s = axe((-0.5, 4.7, -100, 1750), "1,2,3,4", "800", c, w=5.0, h=3.6, xl="$t$", yl="$P$")
    s += notes([(r"chaque mois : $\times\, e^{0{,}15} \approx \times\, 1{,}162$", "legV"),
                (r"$1{,}162 - 1 = 0{,}162$ : $+16{,}2\,\%$", "legV")])
    return fig(s)


def c5_corrige():
    V = lambda t: 24000 * E(-0.2 * t)  # noqa: E731
    t0 = 5 * math.log(2)
    c = courbe(V, 0, 8.3)
    c += r"\draw[seuil] (axis cs:0,12000) -- (axis cs:8.5,12000);" "\n"
    c += r"\sol{3}{4}" "\n"
    for t in (3, 4):
        c += f"\\draw[guideV] (axis cs:{t},0) -- (axis cs:{t},{f(V(t))});\n" + pnt(t, V(t), "otGreenDark")
    c += pnt(t0, 12000, "otGreenDark")
    c += lab(1.0, 21200, "$V(t)$", "legN", "south west")
    c += lab(8.5, 12300, r"seuil $12\,000$ €", "legO", "south east")
    POINTS["c5"] = {"V3": V(3), "V4": V(4), "t0": t0}
    s = axe((-0.5, 8.7, -2500, 27500), "1,2,3,4,5,6,7,8", "12000,24000", c, w=5.2, h=3.6, xl="$t$", yl="$V$",
            opts="scaled y ticks=false")
    s += notes([(r"$V(3) \approx 13\,171$ € et $V(4) \approx 10\,784$ €", "legV"),
                (r"sous $12\,000$ € entre $t = 3$ et $t = 4$ :", "legV"),
                (r"au cours de la $4^{\mathrm{e}}$ année", "legV")])
    return fig(s)


# ====================================================================== épreuve : le médicament
def C(t):
    return 5 * t * E(-0.5 * t)


def Cp(t):
    return (5 - 2.5 * t) * E(-0.5 * t)


def racine(a, b, cible=2.0):
    for _ in range(80):
        m = (a + b) / 2
        if (C(a) - cible) * (C(m) - cible) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


def base_C(corps, xt="2,4,6,8,10", yt="1,2,3"):
    return axe((-0.6, 11.2, -0.35, 4.6), xt, yt, corps, w=5.4, h=3.6, xl="$t$", yl="$C$")


SEUIL = (r"\draw[seuil] (axis cs:0,2) -- (axis cs:10.6,2);" "\n"
         + lab(10.6, 2.08, r"seuil $2$ mg/L", "legO", "south east"))


def ex_enonce():
    c = courbe(C, 0, 10, n=160) + SEUIL
    c += lab(4.3, 3.05, "$y = C(t)$", "legN", "south west")
    return fig(base_C(c))


def x1_corrige():
    g = lambda t: E(-0.5 * t)  # noqa: E731
    c = courbe(g, 0, 4.6)
    c += droite(1, -0.5, 0, 2.0, "tanV")
    c += pnt(0, 1, "otGreenDark")
    c += triangle(0, 1, 1, -0.5, "$+1$", r"$-0{,}5$", pos_dy=0.4)
    c += lab(2.5, 0.42, r"$y = e^{-0{,}5t}$", "legN", "south west")
    POINTS["x1"] = {"pente": -0.5}
    s = axe((-0.5, 4.8, -0.3, 1.5), "1,2,3,4", "0.5,1", c, w=5.0, h=3.4, xl="$t$")
    s += notes([(r"tangente en $0$ : $y = 1 - 0{,}5t$", "legV"),
                (r"pente : $-0{,}5\,e^{0} = -0{,}5$", "legV")])
    return fig(s)


def x3_corrige():
    t, bas = tableau([r"$t$", "$0$", "$2$", "$10$"],
                     [(r"$5 - 2{,}5t$", ("+", "0", "-"), False),
                      (r"$e^{-0{,}5t}$", ("+", "", "+"), False),
                      (r"$C'(t)$", ("+", "0", "-"), True)],
                     var=("$C$", ("$0$", r"$10e^{-1}$", r"$50e^{-5}$"), True),
                     W=4.2, marge=0.58, fl_g=0.55, fl_d=0.6)
    POINTS["x3"] = {"C0": C(0), "C2": C(2), "C10": C(10)}
    t += notes([(r"$e^{-0{,}5t} > 0$ : $C'(t)$ a le signe de $5 - 2{,}5t$", "legV")],
               ref=f"0,{f(bas)}", dy=-0.12)
    return fig(t)


def x4_corrige():
    cm = C(2)
    c = courbe(C, 0, 10, n=160)
    c += droite(cm, 0, 1.0, 3.0, "tanV")
    c += f"\\guidev{{2}}{{{f(cm)}}}\n" + pnt(2, cm, "otGreenDark")
    c += lab(2.35, 3.95, r"$C(2) \approx 3{,}68$", "legV", "south west")
    POINTS["x4"] = {"max": cm}
    s = base_C(c)
    s += notes([(r"maximum en $t = 2$ : $C(2) = 10e^{-1}$", "legV"),
                (r"$10e^{-1} \approx 3{,}68$ mg/L", "legV")])
    return fig(s)


def x5_corrige():
    c = courbe(C, 0, 10, n=160)
    c += pnt(0, 0, "otGreenDark")
    c += f"\\draw[guideV] (axis cs:10,0) -- (axis cs:10,{f(C(10))});\n" + pnt(10, C(10), "otGreenDark")
    c += lab(10, 0.6, r"$0{,}34$", "legV", "south")
    POINTS["x5"] = {"C10": C(10)}
    s = base_C(c)
    s += notes([(r"$5t = 0 \iff t = 0$ ; $e^{-0{,}5t}$ jamais nul", "legV"),
                (r"$C(10) \approx 0{,}34 > 0$ : aucun autre zéro", "legV")])
    return fig(s)


def x6_corrige():
    ts = [round(4.8 + 0.1 * k, 1) for k in range(5)]
    c = courbe(C, 4.785, 5.28, n=60)
    c += r"\draw[seuil] (axis cs:4.75,2) -- (axis cs:5.28,2);" "\n"
    for t in ts:
        c += pnt(t, C(t), "otGreenDark" if abs(t - 5.1) < 1e-9 else "otNavy")
    c += lab(5.02, 2.07, r"$C(5) \approx 2{,}052$", "legN", "south west")
    c += lab(5.08, 1.975, r"$C(5{,}1) \approx 1{,}991$", "legV", "north east")
    c += lab(4.77, 2.006, r"seuil $2$", "legO", "south west")
    # même boucle que le programme de l'énoncé
    t = 2
    while 5 * t * E(-0.5 * t) >= 2:
        t = t + 0.1
    POINTS["x6"] = {"affiche": round(t, 1), "C5": C(5), "C51": C(5.1)}
    s = axe((4.75, 5.3, 1.88, 2.22), "4.8,4.9,5,5.1,5.2", "1.9,2,2.1,2.2", c, w=5.0, h=3.4, xl="", yl="",
            opts="axis lines=left, xticklabel style={/pgf/number format/fixed}")
    s += notes([(r"$t = 5$ : $C(5) \geqslant 2$, on avance de $0{,}1$", "legV"),
                (r"$t = 5{,}1$ : $C(5{,}1) < 2$, arrêt ; affiche $5{,}1$", "legV")])
    return fig(s)


def x7_corrige():
    r1, r2 = racine(0, 2), racine(2, 10)
    c = courbe(C, 0, 10, n=160) + SEUIL
    c += r"\draw[tanV, dash pattern=on 4pt off 2pt] (axis cs:0,0) -- (axis cs:0.8,4);" "\n"
    c += lab(1.05, 4.05, "$y = 5t$", "legV", "west")
    c += f"\\sol{{{f(r1)}}}{{{f(r2)}}}\n"
    for r in (r1, r2):
        c += f"\\draw[guideV] (axis cs:{f(r)},0) -- (axis cs:{f(r)},2);\n" + pnt(r, 2, "otGreenDark")
    POINTS["x7"] = {"r1": r1, "r2": r2, "Cp0": Cp(0)}
    s = base_C(c)
    s += notes([(r"$C(t) \geqslant 2$ de $0{,}52$ h à $5{,}09$ h environ", "legV"),
                (r"durée d'efficacité : $\approx 4{,}6$ h, pas $5$ h", "legV"),
                (r"tangente en $0$ : $y = 5t$, car $C'(0) = 5$", "legV")])
    return fig(s)


FIGURES.update({
    "a1_corrige": a1_corrige(),
    "a2_corrige": a2_corrige(),
    "a4_corrige": a4_corrige(),
    "b1_corrige": b1_corrige(),
    "b2_corrige": b2_corrige(),
    "b4_corrige": b4_corrige(),
    "b5_corrige": b5_corrige(),
    "c2_corrige": c2_corrige(),
    "c3_enonce": c3_fig(False),
    "c3_corrige": c3_fig(True),
    "c4_corrige": c4_corrige(),
    "c5_corrige": c5_corrige(),
    "ex_enonce": ex_enonce(),
    "x1_corrige": x1_corrige(),
    "x3_corrige": x3_corrige(),
    "x4_corrige": x4_corrige(),
    "x5_corrige": x5_corrige(),
    "x6_corrige": x6_corrige(),
    "x7_corrige": x7_corrige(),
})

for _nom in ("c3_enonce", "ex_enonce"):
    assert "otGreen" not in FIGURES[_nom] and "legV" not in FIGURES[_nom], _nom
