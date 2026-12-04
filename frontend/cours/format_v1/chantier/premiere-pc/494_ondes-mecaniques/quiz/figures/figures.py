# -*- coding: utf-8 -*-
r"""Figures du quiz « Ondes mécaniques » (physique-chimie Première, notion 494).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Distances, durées et longueurs d'onde à l'échelle annoncée (POINTS, vérifiés par verif_quiz.py) ; courbes
sinusoïdales tracées point par point à partir de la période ou de la longueur d'onde du sujet. Énoncés sans vert et
sans réponse ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
"""
from math import cos, exp, pi, radians, sin

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vit/.style={line width=1.0pt,otInk!85,-{Stealth[length=2.2mm,width=1.7mm]}},
  dep/.style={otMuted,line width=0.9pt,dash pattern=on 4pt off 2pt,-{Stealth[length=2.2mm]}},
  sol/.style={otInk!60,line width=0.8pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
ONDE = "otNavy,line width=1.0pt,line join=round"
ONDE_O = "otOrange!85!black,line width=1.0pt,line join=round,dash pattern=on 4pt off 2pt"
AIR = "otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2pt,-{Stealth[length=2.2mm]}"
SON = "otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}"
V_AIR = 340


def f(v):
    return f"{v:.3f}"


def nb(v, d=0):
    """Nombre à la française : 1\\,250 ; 0{,}40."""
    s = f"{abs(v):,.{d}f}".replace(",", "X").replace(".", "{,}").replace("X", "\\,")
    return ("-" if v < 0 else "") + s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, lignes=None, pas=0.5):
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes, pas)
    return s


def fl(x0, y0, x1, y1, style):
    return f"\\draw[{style}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, coul="otInk", r=0.05):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def tiret(x0, y0, x1, y1, coul="otMuted", ep=0.5):
    return f"\\draw[{coul},line width={ep}pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def cote_h(x0, x1, y, coul="otMuted"):
    return (f"\\draw[{coul},line width=0.6pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({f(x0)},{f(y)}) -- "
            f"({f(x1)},{f(y)});\n")


def double_h(x0, x1, y, coul="otOrange!85!black"):
    return (f"\\draw[{coul},line width=1.0pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f(x0)},{f(y)}) -- "
            f"({f(x1)},{f(y)});\n")


def double_v(x, y0, y1, coul="otOrange!85!black"):
    return (f"\\draw[{coul},line width=1.0pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f(x)},{f(y0)}) -- "
            f"({f(x)},{f(y1)});\n")


def arc(cx, cy, r, a0, a1, coul="otNavy!70", ep=0.8):
    return (f"\\draw[{coul},line width={ep}pt] ({f(cx + r * cos(radians(a0)))},{f(cy + r * sin(radians(a0)))}) "
            f"arc[start angle={a0},end angle={a1},radius={r}];\n")


def trace(fx, x0, x1, style, pas=0.025):
    n = max(2, round((x1 - x0) / pas))
    pts = [f"({f(x0 + (x1 - x0) * i / n)},{f(fx(x0 + (x1 - x0) * i / n))})" for i in range(n + 1)]
    return f"\\draw[{style}] " + " -- ".join(pts) + ";\n"


def tableau(x0, y0, larg, h, lignes, styles=None, entete=True):
    """Grille de cellules ; styles = {(i, j): style} (par défaut : en-tête bleu, reste encre)."""
    styles = styles or {}
    s = ""
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    if entete:
        s += f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if entete and i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, t, st)
    return s


def bonhomme(x, ysol, coul="otInk!75"):
    s = f"\\draw[{coul},line width=0.9pt] ({f(x)},{f(ysol + 1.0)}) circle (0.13);\n"
    s += f"\\draw[{coul},line width=0.9pt,line cap=round] ({f(x)},{f(ysol + 0.87)}) -- ({f(x)},{f(ysol + 0.42)});\n"
    s += (f"\\draw[{coul},line width=0.9pt,line cap=round,line join=round] ({f(x - 0.16)},{f(ysol)}) -- "
          f"({f(x)},{f(ysol + 0.42)}) -- ({f(x + 0.16)},{f(ysol)});\n")
    s += (f"\\draw[{coul},line width=0.9pt,line cap=round,line join=round] ({f(x - 0.2)},{f(ysol + 0.5)}) -- "
          f"({f(x)},{f(ysol + 0.74)}) -- ({f(x + 0.2)},{f(ysol + 0.5)});\n")
    return s


AILE = [(0.0, -0.02), (-0.16, 0.12), (-0.52, 0.2), (-0.78, 0.1), (-0.62, 0.0), (-0.5, -0.12), (-0.36, -0.03),
        (-0.22, -0.14)]


def chauve(cx, cy, coul="otInk!80"):
    s = ""
    for sg in (1, -1):
        s += f"\\fill[{coul}] " + " -- ".join(f"({f(cx + sg * dx)},{f(cy + dy)})" for dx, dy in AILE) + " -- cycle;\n"
        s += (f"\\fill[{coul}] ({f(cx + sg * 0.03)},{f(cy + 0.14)}) -- ({f(cx + sg * 0.11)},{f(cy + 0.3)}) -- "
              f"({f(cx + sg * 0.1)},{f(cy + 0.12)}) -- cycle;\n")
    s += f"\\fill[{coul}] ({f(cx)},{f(cy)}) ellipse (0.1 and 0.19);\n"
    return s


def papillon(cx, cy):
    s = ""
    for sg in (1, -1):
        s += f"\\fill[otOrange!65] ({f(cx + sg * 0.14)},{f(cy + 0.08)}) ellipse (0.15 and 0.11);\n"
        s += f"\\fill[otOrange!45] ({f(cx + sg * 0.11)},{f(cy - 0.1)}) ellipse (0.1 and 0.08);\n"
    s += f"\\draw[otInk!80,line width=1.4pt,line cap=round] ({f(cx)},{f(cy - 0.17)}) -- ({f(cx)},{f(cy + 0.15)});\n"
    return s


def axes(xmax, ymin, ymax, nomx, nomy, grille, etiquettes, ybas=None):
    """Repère : axe horizontal en y = 0, axe vertical en x = 0, quadrillage vertical léger, graduations sous la
    courbe (en ybas) pour ne jamais écrire sur le tracé."""
    ybas = ymin - 0.05 if ybas is None else ybas
    s = ""
    for x in grille:
        s += f"\\draw[otInk!15,line width=0.4pt] ({f(x)},{f(ymin + 0.05)}) -- ({f(x)},{f(ymax - 0.1)});\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f(xmax)},0);\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,{f(ymin)}) -- (0,{f(ymax)});\n"
    s += noeud(xmax + 0.05, 0, nomx, "leg", "west")
    s += noeud(-0.08, ymax - 0.05, nomy, "leg", "east")
    for x, t in etiquettes:
        s += noeud(x, ybas, t, "legG", "north")
    return s


# ====================================================================== quiz 1 : onde progressive, célérité, retard
def a1():
    yr = 2.6
    s = f"\\draw[otInk!60,line width=1.2pt] (-0.2,{f(yr)}) -- (6.6,{f(yr)});\n"
    xs = [0.0, 1.6, 3.2, 4.8]
    for i, x0 in enumerate(xs):
        s += (f"\\filldraw[fill=otNavy!18,draw=otNavy!70,line width=0.6pt,rounded corners=1.5pt] ({f(x0)},{f(yr + 0.16)}) "
              f"rectangle ({f(x0 + 1.25)},{f(yr + 0.66)});\n")
        for xw in (x0 + 0.27, x0 + 0.98):
            s += f"\\filldraw[fill=otInk!60,draw=otInk!80,line width=0.4pt] ({f(xw)},{f(yr + 0.08)}) circle (0.075);\n"
        if i < 3:
            s += f"\\draw[otInk!70,line width=0.9pt] ({f(x0 + 1.25)},{f(yr + 0.32)}) -- ({f(xs[i + 1])},{f(yr + 0.32)});\n"
    s += double_h(1.75, 2.7, yr + 0.95)
    s += noeud(2.82, yr + 0.95, "déplacement", "legO", "west")
    s += fl(0, yr + 1.55, 4.6, yr + 1.55, "dep")
    s += noeud(4.7, yr + 1.55, "propagation", "legG", "west")
    s += noeud(-0.2, yr - 0.18, r"longitudinale : déplacement $\parallel$ propagation", LV, "north west")
    # corde à sauter : bosse transversale
    s += trace(lambda x: 0.6 * exp(-((x - 3.0) / 0.45) ** 2), 0, 6.4, ONDE)
    s += double_v(4.3, 0.25, 0.95)
    s += noeud(4.42, 0.6, "déplacement", "legO", "west")
    s += fl(0, 1.3, 4.6, 1.3, "dep")
    s += noeud(4.7, 1.3, "propagation", "legG", "west")
    s += noeud(-0.2, -0.22, r"corde : transversale, déplacement $\perp$ propagation", "legG", "north west")
    return fig(s)


FIGURES["a1_corrige"] = a1()

A2 = {"lam": 2.4, "A": 0.3, "xb": 3.0}
POINTS["a2"] = A2


def mouette(x, y):
    s = f"\\filldraw[fill=white,draw=otInk!80,line width=0.6pt] ({f(x)},{f(y + 0.1)}) ellipse (0.22 and 0.1);\n"
    s += f"\\filldraw[fill=white,draw=otInk!80,line width=0.6pt] ({f(x + 0.2)},{f(y + 0.22)}) circle (0.075);\n"
    s += (f"\\fill[otOrange!85!black] ({f(x + 0.27)},{f(y + 0.24)}) -- ({f(x + 0.38)},{f(y + 0.21)}) -- "
          f"({f(x + 0.27)},{f(y + 0.19)}) -- cycle;\n")
    s += f"\\draw[otInk!70,line width=0.6pt] ({f(x - 0.12)},{f(y + 0.12)}) -- ({f(x + 0.06)},{f(y + 0.15)});\n"
    return s


def a2():
    lam, A, xb = A2["lam"], A2["A"], A2["xb"]
    s = ""
    rangs = [(1.9, 1, "$t_1$"), (0.0, -1, r"$t_2$")]
    for base, sg, _ in rangs:
        fx = (lambda b, g: (lambda x: b + g * A * cos(2 * pi * (x - xb) / lam)))(base, sg)
        n = 248
        pts = " -- ".join(f"({f(6.2 * i / n)},{f(fx(6.2 * i / n))})" for i in range(n + 1))
        s += f"\\fill[otSky!25] (0,{f(base - 0.45)}) -- {pts} -- (6.2,{f(base - 0.45)}) -- cycle;\n"
        s += trace(fx, 0, 6.2, "otNavy!80,line width=0.9pt,line join=round")
    s += tiret(xb, -0.6, xb, 2.55, "otMuted", 0.6)
    for base, sg, t in rangs:
        s += mouette(xb - 0.05, base + sg * A - 0.02)
        s += noeud(-0.12, base, t, "leg", "east")
    s += fl(0.3, 2.85, 4.6, 2.85, "dep")
    s += noeud(4.7, 2.85, "vers la plage", "legG", "west")
    s += notes(-0.4, -0.75, [("la mouette monte puis descend sur place", LV),
                             ("l'eau ne voyage pas : seule l'énergie se propage", "legG")])
    return fig(s)


FIGURES["a2_corrige"] = a2()

A3 = {"dt": 2.4, "d": V_AIR * 2.4}
POINTS["a3"] = A3


def a3():
    bx, by = 0.7, 2.4
    s = "\\draw[sol] (-0.2,0) -- (6.9,0);\n"
    for a in range(0, 360, 45):
        s += fl(bx + 0.12 * cos(radians(a)), by + 0.12 * sin(radians(a)), bx + 0.38 * cos(radians(a)),
                by + 0.38 * sin(radians(a)), "otOrange!85!black,line width=1.0pt,line cap=round")
    s += point(bx, by, "otOrange!85!black", 0.06)
    s += bonhomme(6.2, 0)
    s += fl(1.0, 2.45, 5.95, 1.32, AIR)
    s += fl(1.0, 2.05, 5.95, 0.92, SON)
    s += notes(-0.2, -0.3, [("lumière : reçue presque aussitôt", "legO"),
                            (r"son : un seul trajet, en $\Delta t = 2{,}4$ s", "legN"),
                            (r"$d = v \Delta t = 340 \times 2{,}4$", "leg"),
                            (r"$d = 816$ m $\approx 0{,}8$ km", LV)])
    return fig(s)


FIGURES["a3_corrige"] = a3()

A4 = {"v": 6.0, "d": [0.90, 1.5, 2.4, 4.5], "k": 1.3}
A4["tau"] = [d / A4["v"] for d in A4["d"]]
POINTS["a4"] = A4


def a4_enonce():
    k = A4["k"]
    s = trace(lambda x: 0.32 * exp(-((x - 0.55) / 0.22) ** 2), 0, 6.3,
              "otNavy!55,line width=2.2pt,line cap=round,line join=round", 0.02)
    s += point(0, 0, "otInk", 0.06) + noeud(-0.12, 0, "$S$", "leg", "east")
    for i, d in enumerate(A4["d"]):
        s += point(k * d, 0, "otInk", 0.06)
        s += noeud(k * d, 0.18, f"$M_{i + 1}$", "leg", "south")
    s += fl(0.9, 0.85, 2.0, 0.85, "vit")
    s += noeud(2.1, 0.85, r"$v = 6{,}0\ \mathrm{m \cdot s^{-1}}$", "leg", "west")
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,-0.5) -- (6.3,-0.5);\n"
    for x, t in [(0, "$0$")] + [(k * d, f"${nb(d, 2 if d < 1 else 1)}$") for d in A4["d"]]:
        s += f"\\draw[otInk!60,line width=0.6pt] ({f(x)},-0.44) -- ({f(x)},-0.56);\n"
        s += noeud(x, -0.6, t, "legG", "north")
    s += noeud(3.0, -1.05, r"distance à $S$ (m)", "legG", "north")
    return fig(s)


FIGURES["a4_enonce"] = a4_enonce()


def a4_corrige():
    lignes = [["point", r"$d$ (m)", r"$\tau = \frac{d}{v}$ (s)"]]
    for i, (d, t) in enumerate(zip(A4["d"], A4["tau"])):
        lignes.append([f"$M_{i + 1}$", f"${nb(d, 2 if d < 1 else 1)}$", f"${nb(t, 2)}$"])
    s = tableau(0, 0, [1.6, 1.6, 2.6], 0.7, lignes, {(i, 2): f"cel,text={VD}" for i in range(1, 5)})
    s += notes(0, -3.75, [(r"$v = 6{,}0\ \mathrm{m \cdot s^{-1}}$ partout", "legN"),
                          (r"$\tau$ proportionnel à $d$", LV),
                          (r"$v \times d$ n'est pas une durée", "legR")])
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = {"d": 850, "v_acier": 5000, "v_air": V_AIR, "k": 2.4}
A5["t1"], A5["t2"] = A5["d"] / A5["v_acier"], A5["d"] / A5["v_air"]
POINTS["a5"] = A5


def a5_enonce():
    s = "\\draw[sol] (-1.3,-0.12) -- (7.2,-0.12);\n"
    s += "\\fill[otInk!45] (0,-0.12) rectangle (6.2,0.06);\n"
    s += bonhomme(-0.75, -0.12)
    s += "\\draw[otInk!70,line width=1.2pt,line cap=round] (-0.55,0.38) -- (-0.12,0.1);\n"
    s += "\\fill[otNavy!80] (-0.24,-0.05) rectangle (-0.02,0.16);\n"
    s += bonhomme(6.65, -0.12)
    s += fl(0.15, 0.3, 6.45, 0.86, AIR)
    s += noeud(3.3, 0.95, "par l'air", "legO", "south")
    s += noeud(4.9, 0.12, "rail en acier", "legG", "south")
    s += fl(0.1, -0.38, 6.1, -0.38, SON)
    s += noeud(3.1, -0.48, "par le rail", "legN", "north")
    s += tiret(0, -0.12, 0, -1.08) + tiret(6.65, -0.12, 6.65, -1.08)
    s += cote_h(0, 6.65, -1.0)
    s += noeud(3.3, -1.1, "$850$ m", "leg", "north")
    return fig(s)


FIGURES["a5_enonce"] = a5_enonce()


def a5_corrige():
    k = A5["k"]
    x1, x2 = k * A5["t1"], k * A5["t2"]
    s = f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (-0.2,0) -- (6.9,0);\n"
    s += noeud(6.95, 0, "$t$ (s)", "leg", "west")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.06) -- (0,-0.06);\n" + noeud(0, -0.1, "$0$", "legG", "north")
    s += f"\\draw[otNavy,line width=1.6pt] ({f(x1)},0) -- ({f(x1)},1.2);\n"
    s += noeud(x1 + 0.1, 1.2, r"par le rail : $\frac{850}{5\,000} = 0{,}17$ s", "legN", "west")
    s += f"\\draw[otOrange!85!black,line width=1.6pt] ({f(x2)},0) -- ({f(x2)},0.6);\n"
    s += noeud(x2 - 0.1, 0.6, r"par l'air : $\frac{850}{340} = 2{,}5$ s", "legO", "east")
    s += tiret(x1, 0, x1, -0.62) + tiret(x2, 0, x2, -0.62)
    s += cote_h(x1, x2, -0.55, VD)
    s += noeud((x1 + x2) / 2, -0.65, r"écart : $2{,}5 - 0{,}17 \approx 2{,}3$ s", LV, "north")
    s += notes(-0.2, -1.25, [("coup de marteau à $t = 0$", "legG"), ("le son du rail arrive le premier", "legN")])
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ====================================================================== quiz 2 : célérité et ondes périodiques
B1 = {"d": 15, "dt": 0.25, "k": 0.3, "x0": 0.8}
B1["v"] = B1["d"] / B1["dt"]
POINTS["b1"] = B1


def b1():
    k, x0 = B1["k"], B1["x0"]
    x1 = x0 + k * B1["d"]
    s = ""
    for base, xc, t in [(1.5, x0, "$t$"), (0.0, x1, r"$t + 0{,}25$ s")]:
        s += trace((lambda b, c: (lambda x: b + 0.4 * exp(-((x - c) / 0.3) ** 2)))(base, xc), 0, 6.4, ONDE)
        s += noeud(-0.12, base, t, "leg", "east")
    s += fl(1.45, 1.95, 2.45, 1.95, "vit")
    s += tiret(x0, 1.95, x0, -0.72) + tiret(x1, 0.45, x1, -0.72)
    s += cote_h(x0, x1, -0.65)
    s += noeud((x0 + x1) / 2, -0.75, "$15$ m", "leg", "north")
    s += notes(-1.6, -1.35, [(r"$v = \frac{d}{\Delta t} = \frac{15}{0{,}25}$", "leg"),
                             (r"$v = 60\ \mathrm{m \cdot s^{-1}}$", LV)], 0.62)
    return fig(s)


FIGURES["b1_corrige"] = b1()

B2 = {"v_air": V_AIR, "v_eau": 1500, "lam_eau": 3.0}
B2["rapport"] = B2["v_eau"] / B2["v_air"]
B2["lam_air"] = B2["lam_eau"] / B2["rapport"]
POINTS["b2"] = B2


def b2():
    la, le = B2["lam_air"], B2["lam_eau"]
    s = ""
    for base, lam in [(2.7, la), (0.5, le)]:
        s += trace((lambda b, l: (lambda x: b + 0.3 * sin(2 * pi * x / l)))(base, lam), 0, 6.3, ONDE, 0.012)
    s += noeud(-0.15, 2.7, "air", "legN", "east") + noeud(-0.15, 0.5, "eau", "legN", "east")
    s += cote_h(la / 4, 5 * la / 4, 3.2)
    s += noeud(3 * la / 4, 3.3, r"$\lambda_{\text{air}}$", "leg", "south")
    s += cote_h(le / 4, 5 * le / 4, 1.0)
    s += noeud(3 * le / 4, 1.1, r"$\lambda_{\text{eau}} \approx 4{,}4 \times \lambda_{\text{air}}$", LV, "south")
    s += notes(-0.6, -0.1, [("même fréquence $f$, imposée par la source", "legN"),
                            (r"$v$ : $340 \rightarrow 1\,500\ \mathrm{m \cdot s^{-1}}$", "leg"),
                            (r"$\lambda = \frac{v}{f}$ : $4{,}4$ fois plus grande dans l'eau", LV)], 0.58)
    return fig(s)


FIGURES["b2_corrige"] = b2()

B3 = {"f": 850, "v": V_AIR}
B3["lam"] = B3["v"] / B3["f"]
POINTS["b3"] = B3
FIGURES["b3_corrige"] = fig(pile([(r"$f = 850$ Hz ; $v = 340\ \mathrm{m \cdot s^{-1}}$", False),
                                  (r"$\lambda = \frac{v}{f} = \frac{340}{850}$", False, 0.8),
                                  (r"$\lambda = 0{,}40$ m $= 40$ cm", True)], 5.6,
                                 lignes=[(r"unité : $\frac{\mathrm{m \cdot s^{-1}}}{\mathrm{s^{-1}}} = \mathrm{m}$", "legG"),
                                         (r"$\frac{f}{v} = 2{,}5$ : pas une longueur", "legR")], pas=0.68))


def b4():
    s = boite(0.35, 0.6, "E", 0.6, 1.2)
    for r in (0.55, 0.8):
        s += arc(0.35, 0.6, r, -35, 35)
    s += boite(1.8, 0.95, "$R_1$", 0.5, 0.45)
    s += "\\draw[otNavy!50,line width=0.6pt,dash pattern=on 2pt off 1.5pt,rounded corners=2pt] (1.55,0.025) rectangle (2.05,0.475);\n"
    s += noeud(1.8, 0.25, "$R_2$", "legG")
    s += fl(2.15, 0.25, 5.45, 0.25, "dep")
    s += boite(5.8, 0.25, "$R_2$", 0.5, 0.45)
    s += tiret(1.8, 0.0, 1.8, -0.48) + tiret(5.8, 0.0, 5.8, -0.48)
    s += cote_h(1.8, 5.8, -0.4, VD)
    s += noeud(3.8, -0.5, r"distance $= 10\,\lambda$", LV, "north")
    s += notes(-0.2, -1.1, [("1. côte à côte : signaux en phase", "leg"),
                            ("2. éloigner $R_2$ : les signaux se décalent", "leg"),
                            ("3. compter dix retours en phase", "leg"),
                            (r"4. $\lambda$ = distance / 10, puis $v = \lambda f$", LV)])
    return fig(s)


FIGURES["b4_corrige"] = b4()

B5 = {"f": 20, "lam": 0.60, "k": 4.0, "A": 0.7, "L": 1.5}
B5["T"] = 1 / B5["f"]
B5["v"] = B5["lam"] * B5["f"]
B5["cretes"] = [0.0, 0.6, 1.2]
POINTS["b5"] = B5


def fil(cor):
    k, A, lam = B5["k"], B5["A"], B5["lam"]
    s = axes(6.5, -0.85, 0.95, "$x$ (m)", "$y$", [k * 0.3 * i for i in range(1, 6)],
             [(k * 0.3 * i, "$0$" if i == 0 else f"${nb(0.3 * i, 1)}$") for i in range(6)], -0.9)
    s += trace(lambda x: A * cos(2 * pi * (x / k) / lam), 0, k * B5["L"], ONDE, 0.015)
    if cor:
        x6, x12, x15 = k * 0.6, k * 1.2, k * 1.5
        s += tiret(x6, A, x6, 1.22) + tiret(x12, A, x12, 1.22) + tiret(x15, -A, x15, 1.22)
        s += cote_h(0, x6, 1.15, VD)
        s += noeud(x6 / 2, 1.25, r"$\lambda = 0{,}60$ m", LV, "south")
        s += cote_h(x12, x15, 1.15, "red!70!black")
        s += noeud((x12 + x15) / 2, 1.25, r"$\lambda / 2$ : opposition", "legR", "south")
        s += point(x12, A, "red!70!black", 0.07) + point(x15, -A, "red!70!black", 0.07)
        s += notes(-0.4, -1.5, [(r"$T = \frac{1}{f} = \frac{1}{20} = 0{,}050$ s $= 50$ ms", LV),
                                (r"$v = \lambda f = 0{,}60 \times 20 = 12\ \mathrm{m \cdot s^{-1}}$", LV),
                                (r"l'amplitude ne change pas $\lambda$", "legG")], 0.62)
    return fig(s)


FIGURES["b5_enonce"] = fil(False)
FIGURES["b5_corrige"] = fil(True)

# ====================================================================== quiz 3 : ondes périodiques et programmes
C1 = {"n": 5, "duree": 4.0, "k": 1.25, "A": 0.7, "tmax": 5.0}
C1["T"] = C1["duree"] / C1["n"]
C1["f"] = 1000 / C1["T"]
POINTS["c1"] = C1


def c1(cor):
    k, A, T = C1["k"], C1["A"], C1["T"]
    s = axes(6.7, -0.85, 0.95, "$t$ (ms)", "$u$", [k * 0.5 * i for i in range(1, 11)],
             [(k * i, f"${i}$") for i in range(6)], -0.9)
    s += trace(lambda x: A * sin(2 * pi * (x / k) / T), 0, k * C1["tmax"], ONDE, 0.012)
    if cor:
        xe = k * C1["duree"]
        for i in range(C1["n"] + 1):
            s += point(k * T * i, 0, VD, 0.06)
        s += tiret(xe, 0, xe, 1.22)
        s += cote_h(0, xe, 1.15, VD)
        s += noeud(xe / 2, 1.25, r"$5\,T = 4{,}0$ ms", LV, "south")
        s += notes(-0.4, -1.5, [(r"$T = \frac{4{,}0}{5} = 0{,}80$ ms $= 8{,}0 \times 10^{-4}$ s", "leg"),
                                (r"$f = \frac{1}{T} = 1\,250$ Hz", LV)], 0.62)
    return fig(s)


FIGURES["c1_enonce"] = c1(False)
FIGURES["c1_corrige"] = c1(True)

C2 = {"lam": 1.8, "A": 0.45, "fronts": [3.6, 5.4], "xm": 1.35}
POINTS["c2"] = C2


def c2():
    lam, A = C2["lam"], C2["A"]
    s = ""
    rangs = [(1.6, C2["fronts"][0], "$t$"), (0.0, C2["fronts"][1], "$t + T$")]
    for base, xf, t in rangs:
        s += trace((lambda b: (lambda x: b - A * sin(2 * pi * x / lam)))(base), 0, xf, ONDE, 0.015)
        s += f"\\draw[{ONDE}] ({f(xf)},{f(base)}) -- (6.4,{f(base)});\n"
        s += noeud(-0.12, base, t, "leg", "east")
    s += tiret(C2["fronts"][0], 1.6 + 0.3, C2["fronts"][0], -0.88) + tiret(C2["fronts"][1], 0.3, C2["fronts"][1], -0.88)
    xm = C2["xm"]
    s += tiret(xm, A, xm, 1.6 + A, "otOrange!85!black", 0.6)
    s += point(xm, 1.6 + A, "otOrange!85!black", 0.07) + point(xm, A, "otOrange!85!black", 0.07)
    s += cote_h(C2["fronts"][0], C2["fronts"][1], -0.8, VD)
    s += noeud(sum(C2["fronts"]) / 2, -0.9, r"$\lambda$", LV, "north")
    s += notes(-0.8, -1.45, [(r"en une période, l'onde avance de $\lambda$", LV),
                             ("chaque point retrouve son mouvement", "legO"),
                             (r"$\lambda = v \times T$", "legN")])
    return fig(s)


FIGURES["c2_corrige"] = c2()

C3 = {"f": 35000, "v": 1500}
C3["lam_cm"] = 100 * C3["v"] / C3["f"]
C3["lam_air_cm"] = 100 * V_AIR / C3["f"]
POINTS["c3"] = C3
FIGURES["c3_corrige"] = fig(pile([(r"$f = 35$ kHz $= 35\,000$ Hz", False),
                                  (r"$\lambda = \frac{v}{f} = \frac{1\,500}{35\,000} \approx 0{,}043$ m", False, 0.8),
                                  (r"$\lambda \approx 4{,}3$ cm", True)], 6.0,
                                 lignes=[(r"dans l'eau : $v = 1\,500\ \mathrm{m \cdot s^{-1}}$", "legN"),
                                         (r"avec $340\ \mathrm{m \cdot s^{-1}}$ (air) : $\approx 1$ cm, faux", "legR")]))

C4 = {"mesures": [(4, 5.0), (8, 16.0), (3, 1.2)]}
C4["T"] = [d / n for n, d in C4["mesures"]]
C4["f"] = [round(1000 / t) for t in C4["T"]]
POINTS["c4"] = C4


def c4():
    lignes = [["$n$", "durée (ms)", "$T$ (ms)", "$f$ (Hz)"]]
    for (n, d), t, fr in zip(C4["mesures"], C4["T"], C4["f"]):
        lignes.append([f"${n}$", f"${nb(d, 1)}$", f"${nb(t, 2)}$", f"${nb(fr)}$"])
    s = tableau(0, 0, [0.9, 2.3, 1.7, 1.9], 0.62, lignes, {(i, 3): f"cel,text={VD}" for i in range(1, 4)})
    s += notes(0, -2.7, [(r"\texttt{duree / n} : la période $T$, en ms", "leg"),
                         (r"\texttt{1000 / T} : $f$ en Hz, car $T$ est en ms", LV),
                         (r"\texttt{1 / T} donnerait $0{,}8$ au lieu de $800$", "legR")])
    return fig(s)


FIGURES["c4_corrige"] = c4()

C5 = {"lam": 0.50, "k": 4.0, "A": 0.55, "d": [0.25, 0.50, 0.75, 1.1], "L": 1.2}
C5["kd"] = [round(d / C5["lam"], 2) for d in C5["d"]]
POINTS["c5"] = C5


def c5():
    k, A, lam = C5["k"], C5["A"], C5["lam"]
    s = trace(lambda x: A * cos(2 * pi * (x / k) / lam), 0, k * C5["L"], ONDE, 0.015)
    s += point(0, A, "otNavy", 0.07) + noeud(-0.1, A, "$O$", "legN", "east")
    coul = {0.25: "red!70!black", 0.50: VD, 0.75: "red!70!black", 1.1: "otMuted"}
    for d in C5["d"]:
        y = A * cos(2 * pi * d / lam)
        s += tiret(k * d, y, k * d, -0.72)
        s += point(k * d, y, coul[d], 0.07)
        s += noeud(k * d, -0.78, f"${nb(d, 2 if d < 1 else 1)}$", "legG", "north")
    s += noeud(k * C5["L"] + 0.12, -0.78, "$d$ (m)", "legG", "north west")
    lignes = [["$d$ (m)", "$k$", "les deux points"]]
    etats = ["opposition de phase", "en phase", "opposition de phase", "ni l'un ni l'autre"]
    st = {}
    for i, (d, kd, e) in enumerate(zip(C5["d"], C5["kd"], etats)):
        lignes.append([f"${nb(d, 2 if d < 1 else 1)}$", f"${nb(kd, 1)}$", e])
        st[(i + 1, 2)] = {"en phase": f"cel,text={VD}", "ni l'un ni l'autre": "cel,text=otMuted"}.get(e, "cel,text=red!70!black")
    s += tableau(-0.3, -1.5, [1.4, 1.1, 4.0], 0.58, lignes, st)
    s += notes(-0.3, -4.55, [("$k$ entier : en phase ; demi-entier : opposition", "legN")])
    return fig(s)


FIGURES["c5_corrige"] = c5()

# ====================================================================== épreuve : la chasse d'une chauve-souris
EX = {"n": 9, "duree": 0.20, "v": V_AIR, "k": 24.0, "A": 0.55, "tmax": 0.24}
EX["T"] = EX["duree"] / EX["n"]
EX["f"] = 1 / (EX["T"] * 1e-3)
EX["lam_mm"] = 1000 * EX["v"] / EX["f"]
POINTS["ex"] = EX


def chrono(cor):
    k, A, T = EX["k"], EX["A"], EX["T"]
    s = axes(6.4, -0.7, 0.85, "$t$ (ms)", "$u$", [k * 0.05 * i for i in range(1, 6)],
             [(k * 0.05 * i, "$0$" if i == 0 else f"${nb(0.05 * i, 2)}$") for i in range(6)], -0.75)
    s += trace(lambda x: A * sin(2 * pi * (x / k) / T), 0, k * EX["tmax"], ONDE, 0.008)
    if cor:
        xe = k * EX["duree"]
        for i in range(EX["n"]):
            s += noeud(k * T * (i + 0.5), A + 0.25, f"${i + 1}$", "legG", "south")
        s += tiret(xe, 0, xe, 1.32)
        s += cote_h(0, xe, 1.25, VD)
        s += noeud(xe / 2, 1.35, r"$9\,T = 0{,}20$ ms", LV, "south")
    return s


def ex_enonce():
    dy = 3.0
    s = chauve(0.8, dy)
    s += papillon(6.0, dy)
    for r in (1.35, 1.65, 1.95):
        s += arc(0.8, dy, r, -12, 12, "otNavy!75")
    for r in (0.9, 1.25):
        s += arc(6.0, dy, r, 165, 195, "otOrange!85!black")
    s += fl(1.8, dy + 0.6, 5.4, dy + 0.6, "dep")
    s += noeud(3.6, dy + 0.7, "cri", "legN", "south")
    s += fl(5.2, dy - 0.75, 2.1, dy - 0.75, "dep")
    s += noeud(3.6, dy - 0.85, "écho", "legO", "north")
    s += noeud(0.8, dy - 0.3, "chauve-souris", "legG", "north")
    s += noeud(6.0, dy - 0.25, "papillon", "legG", "north")
    s += noeud(0, 1.05, "cri enregistré par le microphone", "legN", "south west")
    s += chrono(False)
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


def x1():
    lam, sv = 2.0, 0.13
    s = ""
    us = [0.2 * i for i in range(31)]
    for u in us:
        x = u + sv * sin(2 * pi * u / lam)
        c, ep = ("otOrange!85!black", 1.4) if abs(u - 4.6) < 1e-9 else ("otNavy!70", 0.8)
        s += f"\\draw[{c},line width={ep}pt] ({f(x)},0) -- ({f(x)},1.2);\n"
    s += noeud(1.0, 1.35, "compression", "legN", "south")
    s += noeud(2.0, -0.15, "dilatation", "legN", "north")
    xo = 4.6 + sv * sin(2 * pi * 4.6 / lam)
    s += double_h(xo - 0.3, xo + 0.3, 1.5)
    s += noeud(xo + 0.42, 1.5, "oscillation", "legO", "west")
    s += fl(0, -0.75, 4.4, -0.75, "dep")
    s += noeud(4.5, -0.75, "propagation", "legG", "west")
    s += notes(-0.2, -1.2, [(r"déplacement $\parallel$ propagation : onde longitudinale", LV),
                            ("l'air oscille sur place, il ne voyage pas", "legG")])
    return fig(s)


FIGURES["x1_corrige"] = x1()

FIGURES["x2_corrige"] = fig(pile([("ultrasons : onde mécanique", False),
                                  ("transmise de proche en proche par l'air", False),
                                  ("vide : aucune matière pour la transmettre", False),
                                  ("aucune propagation dans le vide", True)], 7.6,
                                 lignes=[("la lumière, elle, traverse le vide", "legG")]))

X3 = {"dt": 12e-3, "v": V_AIR, "k": 2.5}
X3["d"] = X3["v"] * X3["dt"] / 2
POINTS["x3"] = X3


def x3():
    xb = 0.8
    xp = xb + X3["k"] * X3["d"]
    s = chauve(xb, 1.2) + papillon(xp, 1.2)
    s += fl(1.75, 1.75, xp - 0.45, 1.75, SON)
    s += noeud((1.75 + xp - 0.45) / 2, 1.85, "aller : $d$", "legN", "south")
    s += fl(xp - 0.45, 0.65, 1.75, 0.65, "otOrange!85!black,line width=1.0pt,-{Stealth[length=2.2mm]}")
    s += noeud((1.75 + xp - 0.45) / 2, 0.55, "retour : $d$", "legO", "north")
    s += tiret(xb, 0.95, xb, -0.32) + tiret(xp, 0.95, xp, -0.32)
    s += cote_h(xb, xp, -0.25, VD)
    s += noeud((xb + xp) / 2, -0.35, r"$d \approx 2{,}0$ m", LV, "north")
    s += notes(-0.2, -0.95, [(r"$\Delta t = 12$ ms $= 0{,}012$ s : aller et retour", "leg"),
                             (r"$2d = v \Delta t = 340 \times 0{,}012 \approx 4{,}1$ m", "legN"),
                             (r"$d = \frac{4{,}08}{2} \approx 2{,}0$ m", LV)], 0.58)
    return fig(s)


FIGURES["x3_corrige"] = x3()


def x4():
    s = chrono(True)
    s += notes(-0.4, -1.35, [(r"$T = \frac{0{,}20}{9} \approx 0{,}022$ ms", "leg"),
                             (r"$f = \frac{1}{T} = \frac{9}{0{,}20 \times 10^{-3}}$", "leg"),
                             (r"$f = 45\,000$ Hz $= 45$ kHz", LV)], 0.65)
    return fig(s)


FIGURES["x4_corrige"] = x4()

FIGURES["x5_corrige"] = fig(pile([(r"$f = 45$ kHz $= 45\,000$ Hz", False),
                                  (r"$\lambda = \frac{v}{f} = \frac{340}{45\,000}$", False, 0.8),
                                  (r"$\lambda \approx 7{,}6 \times 10^{-3}$ m $= 7{,}6$ mm", True)], 5.8,
                                 lignes=[(r"$\frac{f}{v} \approx 132$ : pas une longueur", "legR")], pas=0.68))

X6 = {"dt": [12e-3, 10e-3], "v": V_AIR}
X6["d"] = [X6["v"] * t / 2 for t in X6["dt"]]
POINTS["x6"] = X6


def x6():
    lignes = [["écho", r"$\Delta t$ (ms)", r"$v\,\Delta t$ (m)", r"$d = \frac{v\,\Delta t}{2}$ (m)"]]
    for nom, t, d in zip(["1er", "2e"], X6["dt"], X6["d"]):
        lignes.append([nom, f"${nb(t * 1000)}$", f"${nb(2 * d, 2)}$", f"${nb(d, 2)}$"])
    s = tableau(0, 0, [1.0, 1.6, 1.7, 2.5], 0.75, lignes, {(1, 3): f"cel,text={VD}", (2, 3): f"cel,text={VD}"})
    s += notes(0, -2.45, [(r"rapprochement : $2{,}04 - 1{,}70 = 0{,}34$ m", LV),
                          (r"$\Delta t = \frac{2d}{v}$ : proportionnelle à $d$", "legN"),
                          (r"$v$ fixée par l'air, à l'aller comme au retour", "legG")], 0.6)
    return fig(s)


FIGURES["x6_corrige"] = x6()

X7 = {"v": V_AIR, "k": 0.27, "moustique": 3.0}
X7["barres"] = [(r"$\lambda$ à $20$ kHz", 1000 * V_AIR / 20000, "red!45", "$17$ mm", "legR"),
                (r"$\lambda$ à $45$ kHz", EX["lam_mm"], "otNavy!45", r"$7{,}6$ mm", "legN"),
                ("moustique", X7["moustique"], "otInk!35", "$3$ mm", "leg"),
                (r"$\lambda$ à $110$ kHz", 1000 * V_AIR / 110000, "otGreenDark!55", r"$3{,}1$ mm", LV)]
POINTS["x7"] = X7


def x7():
    k = X7["k"]
    s = ""
    for i, (nom, mm, c, val, st) in enumerate(X7["barres"]):
        y = -0.62 * i
        s += f"\\fill[{c}] (0,{f(y - 0.16)}) rectangle ({f(k * mm)},{f(y + 0.16)});\n"
        s += noeud(-0.15, y, nom, "leg", "east")
        s += noeud(k * mm + 0.12, y, val, st, "west")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.3) -- (0,{f(-0.62 * 3 - 0.3)});\n"
    s += notes(-2.3, -2.55, [(r"$\lambda \approx 7{,}6$ mm $>$ $3$ mm : moustique mal repéré", "legN"),
                             (r"il faut $f = \frac{340}{3 \times 10^{-3}} \approx 110$ kHz", LV),
                             (r"fréquence plus basse : $\lambda$ encore plus grande", "legR")], 0.62)
    return fig(s)


FIGURES["x7_corrige"] = x7()

X8 = {"v": V_AIR, "t": [12.0, 10.0, 8.2]}
X8["d"] = [round(X8["v"] * t * 1e-3 / 2, 2) for t in X8["t"]]
POINTS["x8"] = X8


def x8():
    lignes = [[r"\texttt{t} (ms)", r"\texttt{t * 1e-3} (s)", r"\texttt{d} (m)"]]
    for t, d in zip(X8["t"], X8["d"]):
        lignes.append([f"${nb(t, 1)}$", f"${nb(t * 1e-3, 4)}$", f"${nb(d, 2 if d * 100 % 10 else 1)}$"])
    s = tableau(0, 0, [1.7, 2.6, 1.6], 0.62, lignes, {(i, 2): f"cel,text={VD}" for i in range(1, 4)})
    s += notes(0, -2.7, [(r"\texttt{* 1e-3} : millisecondes $\rightarrow$ secondes", "leg"),
                         (r"\texttt{/ 2} : l'aller-retour", LV),
                         ("$d$ diminue : la chauve-souris se rapproche", "legN")])
    return fig(s)


FIGURES["x8_corrige"] = x8()
