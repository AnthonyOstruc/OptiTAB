# -*- coding: utf-8 -*-
r"""Figures du quiz « Trigonométrie » (mathématiques Première, notion 157).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Cercles trigonométriques tracés en TikZ (unité = rayon), points calculés en Python, étiquettes posées
radialement à l'extérieur du cercle ; essuie-glace, échelle et éolienne à l'échelle (cm ou m × facteur).
Énoncés en bleu marine sans réponse ; corrigés en vert ; explications sous la figure. Valeurs relues par
verif_quiz.py (POINTS).
"""
import math

PI = math.pi

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,fill=white,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  lab/.style={inner sep=1.2pt,font=\otRegular\fontsize{9.5}{11.5}\selectfont},
  guideN/.style={otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  coteV/.style={otGreenDark,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteN/.style={otNavy,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteG/.style={otMuted,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  arcVert/.style={otGreenDark,line width=1.6pt},
  seuilO/.style={otOrange!85!black,line width=0.9pt},
}
"""
FIGURES = {}
POINTS = {}
V, N = "otGreenDark", "otNavy"


def f(v):
    s = f"{v:.4f}"
    return "0.0000" if s == "-0.0000" else s


def P(t, r=1.0, c=(0, 0)):
    return f"({f(c[0] + r * math.cos(t))},{f(c[1] + r * math.sin(t))})"


def deg(t):
    return f"{math.degrees(t):.3f}"


def notes(x, y, lignes, pas=0.52):
    """Lignes d'explication sous la figure (coordonnées de départ dans l'unité de la figure)."""
    return "".join(f"\\node[{st},anchor=north west,align=left,yshift={-pas * i:.2f}cm] at ({f(x)},{f(y)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def cercle(avant="", points=(), ticks=(), apres="", R=2.3, I=True, J=True, O=True, lim=1.3):
    """Cercle trigonométrique (unité = rayon R cm). points : (t, étiquette, couleur, ancre|None, écart)."""
    s = [f"\\begin{{tikzpicture}}[x={R}cm,y={R}cm,line cap=round,line join=round]"]
    s.append(f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] ({f(-lim)},0) -- ({f(lim + 0.08)},0);")
    s.append(f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] (0,{f(-lim)}) -- (0,{f(lim + 0.08)});")
    s.append(avant)
    s.append(r"\draw[otNavy,line width=1pt] (0,0) circle (1);")
    for t in ticks:
        s.append(f"\\draw[otMuted,line width=0.6pt] {P(t, 0.95)} -- {P(t, 1.05)};")
    if O == "haut":
        s.append(r"\node[lab,anchor=south east,text=otInk] at (-0.02,0.02) {$O$};")
    elif O:
        s.append(r"\node[lab,anchor=north east,text=otInk] at (-0.02,-0.02) {$O$};")
    if I:
        s.append(r"\fill[otNavy] (1,0) circle (1.9pt);")
        s.append(r"\node[lab,anchor=north west,text=otInk] at (1.02,-0.02) {$I$};")
    if J:
        s.append(r"\fill[otNavy] (0,1) circle (1.9pt);")
        s.append(r"\node[lab,anchor=south west,text=otInk] at (0.03,1.02) {$J$};")
    s.append(apres)
    for p in points:
        t, lab, col = p[0], p[1], p[2]
        anc = p[3] if len(p) > 3 and p[3] else None
        ecart = p[4] if len(p) > 4 else 0.06
        s.append(f"\\fill[{col}] {P(t)} circle (2.2pt);")
        if lab:
            a = anc or f"{(math.degrees(t) + 180) % 360:.0f}"
            s.append(f"\\node[lab,anchor={a},text={col}] at {P(t, 1 + ecart)} {{{lab}}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(x for x in s if x) + "\n"


def proj(t, col="guideV", x=True, y=True):
    """Pointillés de M(t) vers les axes, et points projetés."""
    c, s = math.cos(t), math.sin(t)
    out = ""
    if x:
        out += f"\\draw[{col}] {P(t)} -- ({f(c)},0);\n\\fill[{V if 'V' in col else N}] ({f(c)},0) circle (1.6pt);\n"
    if y:
        out += f"\\draw[{col}] {P(t)} -- (0,{f(s)});\n\\fill[{V if 'V' in col else N}] (0,{f(s)}) circle (1.6pt);\n"
    return out


def arc_sens(t1, t2, r=1.0, style="arcVert"):
    """Arc du cercle de t1 à t2 (sens direct si t2 > t1), avec flèche."""
    return f"\\draw[{style},-{{Stealth[length=2.6mm]}}] {P(t1, r)} arc ({deg(t1)}:{deg(t2)}:{r});\n"


# ====================================================================== quiz 1
def essuie_glace(cor):
    """Essuie-glace : balai de 45 cm, angle balayé 100° (échelle 1 cm ↔ 9 cm)."""
    k = 1 / 9
    R, a1, a2 = 45 * k, math.radians(40), math.radians(140)
    s = "\\begin{tikzpicture}[line cap=round,line join=round]\n"
    s += f"\\draw[otRule,line width=0.6pt] ({f(-4.3)},0) -- ({f(4.3)},0);\n"
    col = "arcVert" if cor else "otNavy,line width=0.9pt,dash pattern=on 4pt off 2pt"
    s += f"\\draw[{col}] {P(a1, R)} arc (40:140:{f(R)});\n"
    for a in (a1, a2):
        s += f"\\draw[otNavy,line width=2.4pt] (0,0) -- {P(a, R)};\n"
    s += f"\\draw[otNavy,line width=0.7pt] {P(a1, 0.9)} arc (40:140:0.9);\n"
    s += r"\node[lab,text=otNavy] at " + P(PI / 2, 1.22) + r" {$100^\circ$};" "\n"
    s += r"\fill[otNavy] (0,0) circle (2.4pt);" "\n"
    s += r"\node[lab,anchor=north,text=otInk] at (0,-0.08) {axe de rotation};" "\n"
    s += f"\\node[lab,anchor=north west,text=otNavy] at {P(a1 - 0.1, R * 0.55)} {{$45$ cm}};\n"
    if cor:
        s += f"\\node[legV,anchor=south] at {P(PI / 2, R + 0.08)} {{arc parcouru : $\\ell = 25\\pi \\approx 78{{,}}5$ cm}};\n"
        s += notes(-4.3, -0.75, [(r"$100^\circ = 100 \times \dfrac{\pi}{180} = \dfrac{5\pi}{9}$ rad", "legV"),
                                 (r"$\ell = R\alpha = 45 \times \dfrac{5\pi}{9} = 25\pi \approx 78{,}5$ cm", "legV")], pas=0.85)
    else:
        s += f"\\node[legG,anchor=south] at {P(PI / 2, R + 0.08)} {{trajet de l'extrémité du balai}};\n"
    POINTS["a2"] = {"R": 45, "angle_deg": 100, "ell": 45 * math.radians(100)}
    return s + "\\end{tikzpicture}\n"


def a3_corrige():
    t = -PI / 6
    av = arc_sens(0, t)
    pts = [(t, r"$M\left(-\dfrac{\pi}{6}\right)$", V)]
    c = cercle(av, pts, ticks=[k * PI / 6 for k in range(12)])
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$\dfrac{23\pi}{6} = 4\pi - \dfrac{\pi}{6} = 2 \times 2\pi - \dfrac{\pi}{6}$", "legV"),
        (r"deux tours complets, puis $\dfrac{\pi}{6}$ dans le sens indirect", "legV")], pas=0.85) + "\\end{tikzpicture}")
    POINTS["a3"] = {"t": t}
    return c


T4 = 2.25


def a4_corrige():
    t = T4
    av = r"\fill[otGreen!14] (0,0) -- (0,1) arc (90:180:1) -- cycle;" "\n" + proj(t)
    av += f"\\node[lab,anchor=north,text=otGreenDark] at ({f(math.cos(t))},-0.04) {{$\\cos t < 0$}};\n"
    av += f"\\node[lab,anchor=west,text=otGreenDark] at (0.04,{f(math.sin(t))}) {{$\\sin t > 0$}};\n"
    c = cercle(av, [(t, r"$M(t)$", V)])
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$\pi/2 < t < \pi$ : $M(t)$ dans le deuxième quadrant", "legV"),
        (r"abscisse négative, ordonnée positive ; $\cos^2 t + \sin^2 t = 1$", "legV")]) + "\\end{tikzpicture}")
    POINTS["a4"] = {"cos": math.cos(t), "sin": math.sin(t)}
    return c


def a5_corrige():
    t = PI - math.asin(5 / 13)
    c_, s_ = math.cos(t), math.sin(t)
    av = proj(t)
    av += f"\\node[lab,anchor=north west,text=otGreenDark] at ({f(c_ + 0.03)},-0.04) {{$-\\dfrac{{12}}{{13}}$}};\n"
    av += f"\\node[lab,anchor=west,text=otGreenDark] at (0.04,{f(s_)}) {{$\\dfrac{{5}}{{13}}$}};\n"
    c = cercle(av, [(t, r"$M(t)$", V)])
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$\cos^2 t = 1 - \left(\dfrac{5}{13}\right)^2 = \dfrac{144}{169}$", "legV"),
        (r"deuxième quadrant : $\cos t \le 0$, donc $\cos t = -\dfrac{12}{13}$", "legV")], pas=0.85) + "\\end{tikzpicture}")
    POINTS["a5"] = {"cos": c_, "sin": s_}
    return c


# ====================================================================== quiz 2
def b1_corrige():
    t = PI / 3
    av = (f"\\draw[otGreenDark,line width=0.9pt] (0,0) -- {P(t)} -- (1,0);\n"
          f"\\draw[guideV] {P(t)} -- (0.5,0);\n"
          r"\draw[otGreenDark,line width=0.6pt] (0.44,0) -- (0.44,0.06) -- (0.5,0.06);" "\n"
          r"\fill[otGreenDark] (0.5,0) circle (1.6pt);" "\n"
          r"\node[lab,anchor=north,text=otGreenDark] at (0.5,-0.04) {$H$};" "\n")
    c = cercle(av, [(t, r"$M\left(\dfrac{\pi}{3}\right)$", V)])
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$OIM$ est équilatéral ($OI = OM = 1$, angle de $60^\circ$)", "legV"),
        (r"$H$ milieu de $[OI]$ : $\cos\dfrac{\pi}{3} = OH = \dfrac{1}{2}$", "legV")], pas=0.75) + "\\end{tikzpicture}")
    POINTS["b1"] = {"cos": math.cos(t)}
    return c


B2 = [(PI / 6, r"\dfrac{\pi}{6}"), (PI / 4, r"\dfrac{\pi}{4}"), (PI / 3, r"\dfrac{\pi}{3}")]


def b2_corrige():
    R = 4.4
    s = [f"\\begin{{tikzpicture}}[x={R}cm,y={R}cm,line cap=round,line join=round]"]
    s.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (-0.06,0) -- (1.2,0);")
    s.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (0,-0.06) -- (0,1.2);")
    s.append(r"\draw[otNavy,line width=1pt] (1,0) arc (0:90:1);")
    for t, _ in B2:
        s.append(f"\\draw[guideV] ({f(math.cos(t))},0) -- {P(t)} -- (0,{f(math.sin(t))});")
    gx = [(0.5, r"\dfrac{1}{2}", "1/2"), (math.sqrt(2) / 2, r"\dfrac{\sqrt{2}}{2}", r"\sqrt{2}/2"),
          (math.sqrt(3) / 2, r"\dfrac{\sqrt{3}}{2}", r"\sqrt{3}/2"), (1, "1", "1")]
    for v, lab, lab_y in gx:
        s.append(f"\\draw[otMuted,line width=0.5pt] ({f(v)},0) -- ({f(v)},-0.014);")
        s.append(f"\\node[lab,anchor=north,text=otGreenDark] at ({f(v)},-0.016) {{${lab}$}};")
        s.append(f"\\draw[otMuted,line width=0.5pt] (0,{f(v)}) -- (-0.014,{f(v)});")
        s.append(f"\\node[lab,anchor=east,text=otGreenDark] at (-0.016,{f(v)}) {{${lab_y}$}};")
    s.append(r"\node[lab,anchor=north east,text=otInk] at (-0.01,-0.01) {$O$};")
    for t, lab in B2:
        s.append(f"\\fill[otGreenDark] {P(t)} circle (2.2pt);")
        s.append(f"\\node[lab,anchor={(math.degrees(t) + 180) % 360:.0f},text=otGreenDark] at {P(t, 1.035)} {{${lab}$}};")
    s.append(r"\fill[otGreenDark] (0,1) circle (2.2pt);")
    s.append(r"\node[lab,anchor=south west,text=otGreenDark] at (0.03,1.03) {$\dfrac{\pi}{2}$};")
    s.append(r"\end{tikzpicture}")
    POINTS["b2"] = {"pts": [(math.cos(t), math.sin(t)) for t, _ in B2]}
    return "\n".join(s) + "\n"


def b3_corrige():
    t0, t = PI / 3, 4 * PI / 3
    av = f"\\draw[guideN] {P(t0)} -- {P(t)};\n" + proj(t, x=True, y=False)
    av += f"\\draw[guideN] {P(t0)} -- (0.5,0);\n\\fill[otNavy] (0.5,0) circle (1.6pt);\n"
    av += r"\node[lab,anchor=south,text=otGreenDark] at (-0.5,0.04) {$-\dfrac{1}{2}$};" "\n"
    av += r"\node[lab,anchor=north,text=otNavy] at (0.5,-0.04) {$\dfrac{1}{2}$};" "\n"
    pts = [(t0, r"$M\left(\dfrac{\pi}{3}\right)$", N), (t, r"$M\left(\dfrac{4\pi}{3}\right)$", V)]
    c = cercle(av, pts, O="haut")
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$\dfrac{4\pi}{3} = \pi + \dfrac{\pi}{3}$ : point symétrique par rapport à $O$", "legV"),
        (r"$\cos\dfrac{4\pi}{3} = -\cos\dfrac{\pi}{3} = -\dfrac{1}{2}$", "legV")], pas=0.85) + "\\end{tikzpicture}")
    POINTS["b3"] = {"cos": math.cos(t)}
    return c


def b4_corrige():
    t = -PI / 4
    av = arc_sens(0, t, 0.3) + proj(t, x=False, y=True)
    av += f"\\node[lab,anchor=east,text=otGreenDark] at (-0.04,{f(math.sin(t))}) {{$-\\dfrac{{\\sqrt{{2}}}}{{2}}$}};\n"
    c = cercle(av, [(t, r"$M\left(-\dfrac{\pi}{4}\right)$", V)], ticks=[k * PI / 4 for k in range(8)])
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$\dfrac{31\pi}{4} = 8\pi - \dfrac{\pi}{4}$ : même point que $-\dfrac{\pi}{4}$", "legV"),
        (r"$\sin\left(-\dfrac{\pi}{4}\right) = -\sin\dfrac{\pi}{4} = -\dfrac{\sqrt{2}}{2}$", "legV")], pas=0.85) + "\\end{tikzpicture}")
    POINTS["b4"] = {"sin": math.sin(t)}
    return c


def b5_corrige():
    t1, t2 = PI / 8, 3 * PI / 8
    av = (r"\draw[otRule,line width=0.7pt,dash pattern=on 3pt off 2pt] (-0.5,-0.5) -- (1.12,1.12);" "\n"
          r"\node[lab,anchor=north west,text=otMuted] at (-0.42,-0.47) {$y = x$};" "\n"
          f"\\draw[guideN] {P(t1)} -- {P(t2)};\n"
          f"\\draw[guideN] {P(t1)} -- ({f(math.cos(t1))},0);\n"
          f"\\draw[guideN] {P(t2)} -- (0,{f(math.sin(t2))});\n"
          f"\\draw[otGreenDark,line width=2.6pt] (0,0) -- ({f(math.cos(t1))},0);\n"
          f"\\draw[otGreenDark,line width=2.6pt] (0,0) -- (0,{f(math.sin(t2))});\n")
    pts = [(t1, r"$M\left(\dfrac{\pi}{8}\right)$", N), (t2, r"$M\left(\dfrac{3\pi}{8}\right)$", V)]
    c = cercle(av, pts, J=False)
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$\dfrac{3\pi}{8} = \dfrac{\pi}{2} - \dfrac{\pi}{8}$ : symétrie par rapport à $y = x$", "legV"),
        (r"$\sin\dfrac{3\pi}{8} = \cos\dfrac{\pi}{8}$ (segments verts égaux)", "legV"),
        (r"somme $= \sin^2\dfrac{\pi}{8} + \cos^2\dfrac{\pi}{8} = 1$", "legV")], pas=0.85) + "\\end{tikzpicture}")
    POINTS["b5"] = {"sin2": math.sin(t2), "cos1": math.cos(t1)}
    return c


# ====================================================================== quiz 3
def c2_corrige():
    t1, t2 = -PI / 6, -5 * PI / 6
    av = (r"\draw[seuilO] (-0.9,-0.5) -- (0.9,-0.5);" "\n"
          r"\node[legO,anchor=south] at (0.36,-0.47) {$y = -\dfrac{1}{2}$};" "\n")
    pts = [(t1, r"$-\dfrac{\pi}{6}$", V), (t2, r"$-\dfrac{5\pi}{6}$", V)]
    c = cercle(av, pts)
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"la droite $y = -\dfrac{1}{2}$ coupe le cercle en deux points", "legV"),
        (r"dans ${]{-\pi}\,;\pi]}$ : $x = -\dfrac{\pi}{6}$ ou $x = -\dfrac{5\pi}{6}$", "legV"),
        (r"($\dfrac{7\pi}{6}$ : même point que $-\dfrac{5\pi}{6}$, hors de l'intervalle)", "legG")], pas=0.85)
        + "\\end{tikzpicture}")
    POINTS["c2"] = {"sin": (math.sin(t1), math.sin(t2))}
    return c


def echelle(cor):
    L, a = 5.0, PI / 3
    k = 0.95
    xf, ht = -L * math.cos(a) * k, L * math.sin(a) * k
    s = "\\begin{tikzpicture}[line cap=round,line join=round]\n"
    s += f"\\fill[otMuted!25] (0,0) rectangle (0.35,{f(5.2 * k)});\n\\draw[otMuted,line width=0.8pt] (0,0) -- (0,{f(5.2 * k)});\n"
    s += f"\\draw[otInk,line width=0.8pt] ({f(-3.4)},0) -- (1.0,0);\n"
    s += r"\draw[otMuted,line width=0.6pt] (-0.22,0) -- (-0.22,0.22) -- (0,0.22);" "\n"
    s += f"\\draw[otNavy,line width=2.2pt] ({f(xf)},0) -- (0,{f(ht)});\n"
    s += f"\\draw[otNavy,line width=0.7pt] ({f(xf + 0.7)},0) arc (0:60:0.7);\n"
    s += f"\\node[lab,text=otNavy] at ({f(xf + 1.05 * math.cos(a / 2))},{f(1.05 * math.sin(a / 2))}) {{$\\dfrac{{\\pi}}{{3}}$}};\n"
    mx, my = xf / 2, ht / 2
    s += f"\\node[lab,anchor=south east,text=otNavy] at ({f(mx - 0.12)},{f(my + 0.05)}) {{échelle : $5$ m}};\n"
    s += r"\node[lab,anchor=north,text=otInk] at (-1.2,-0.05) {sol};" "\n"
    s += f"\\node[lab,anchor=south,text=otInk] at (0.17,{f(5.2 * k + 0.02)}) {{mur}};\n"
    if cor:
        s += f"\\draw[coteV] (0.65,0) -- (0.65,{f(ht)});\n"
        s += f"\\node[legV,anchor=west] at (0.72,{f(ht / 2)}) {{$h$}};\n"
        s += f"\\draw[otGreenDark,line width=0.6pt] (0.35,{f(ht)}) -- (0.8,{f(ht)});\n"
        s += notes(-3.4, -0.6, [(r"triangle rectangle : $\sin\dfrac{\pi}{3} = \dfrac{h}{5}$", "legV"),
                                (r"$h = 5 \times \dfrac{\sqrt{3}}{2} = \dfrac{5\sqrt{3}}{2} \approx 4{,}33$ m", "legV")], pas=0.85)
    POINTS["c3"] = {"h": L * math.sin(a), "pied": L * math.cos(a)}
    return s + "\\end{tikzpicture}\n"


T_C4 = -2 * PI / 3


def c4_fig(cor):
    ticks = [k * PI / 6 for k in range(12)]
    if cor:
        av = arc_sens(0, T_C4, 0.32)
        c = cercle(av, [(T_C4, r"$M\left(-\dfrac{2\pi}{3}\right)$", V)], ticks=ticks)
        c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
            (r"depuis $I$, $4$ graduations de $\dfrac{\pi}{6}$ dans le sens indirect", "legV"),
            (r"$-4 \times \dfrac{\pi}{6} = -\dfrac{2\pi}{3}$ ($\dfrac{4\pi}{3}$ : même point, hors de ${]{-\pi}\,;\pi]}$)", "legV")], pas=0.85)
            + "\\end{tikzpicture}")
    else:
        c = cercle("", [(T_C4, r"$M$", N)], ticks=ticks)
    POINTS["c4"] = {"t": T_C4}
    return c


def c5_corrige():
    t1, t2 = 5 * PI / 6, 7 * PI / 6
    a = -math.sqrt(3) / 2
    av = (f"\\draw[seuilO] ({f(a)},-0.72) -- ({f(a)},0.72);\n"
          f"\\node[legO,anchor=west] at ({f(a + 0.05)},0.24) {{$x = -\\dfrac{{\\sqrt{{3}}}}{{2}}$}};\n")
    pts = [(t1, r"$\dfrac{5\pi}{6}$", V), (t2, r"$\dfrac{7\pi}{6}$", V)]
    c = cercle(av, pts)
    c = c.replace("\\end{tikzpicture}", notes(-1.3, -1.32, [
        (r"$2\cos x + \sqrt{3} = 0 \iff \cos x = -\dfrac{\sqrt{3}}{2}$", "legV"),
        (r"$\pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$ et $\pi + \dfrac{\pi}{6} = \dfrac{7\pi}{6}$ ; la plus grande : $\dfrac{7\pi}{6}$", "legV")],
        pas=0.85) + "\\end{tikzpicture}")
    POINTS["c5"] = {"cos": (math.cos(t1), math.cos(t2))}
    return c


# ====================================================================== épreuve : éolienne
K = 0.07           # cm par mètre
HM, RP = 60, 30    # hauteur du moyeu, longueur de pale (m)
T0 = math.radians(40)


def eolienne(extra="", pales=True, t=T0, cote=True, etiq_t=True, w_droite=48):
    """Éolienne vue de face : moyeu à 60 m, cercle des extrémités de rayon 30 m (unité : le mètre)."""
    s = f"\\begin{{tikzpicture}}[x={K}cm,y={K}cm,line cap=round,line join=round]\n"
    s += f"\\fill[otMuted!18] (-48,-3) rectangle ({w_droite},0);\n\\draw[otInk,line width=0.8pt] (-48,0) -- ({w_droite},0);\n"
    s += r"\fill[otMuted!45] (-2.4,0) -- (2.4,0) -- (1.2,58) -- (-1.2,58) -- cycle;" "\n"
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{HM}) circle ({RP});\n"
    if pales:
        for k in (1, 2):
            s += f"\\draw[otMuted!80,line width=2.4pt] (0,{HM}) -- {P(t + k * 2 * PI / 3, RP - 1, (0, HM))};\n"
        s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{HM}) -- ({RP + 6},{HM});\n"
        s += f"\\draw[otNavy,line width=2.6pt] (0,{HM}) -- {P(t, RP, (0, HM))};\n"
        s += f"\\fill[otNavy] {P(t, RP, (0, HM))} circle (2.2pt);\n"
        s += f"\\node[lab,anchor=south west,text=otNavy] at {P(t, RP + 1, (0, HM))} {{$P$}};\n"
        if etiq_t:
            s += f"\\draw[otNavy,line width=0.7pt] ({10},{HM}) arc (0:{math.degrees(t):.2f}:10);\n"
            s += f"\\node[lab,text=otNavy] at {P(t / 2, 14, (0, HM))} {{$t$}};\n"
            s += f"\\node[lab,anchor=south east,text=otNavy] at {P(t + 0.15, 17, (0, HM))} {{$30$ m}};\n"
    s += f"\\fill[otNavy] (0,{HM}) circle (3pt);\n\\node[lab,anchor=north east,text=otInk] at (-2.2,{HM - 1.5}) {{$H$}};\n"
    if pales:
        s += f"\\draw[otNavy,line width=0.7pt,-{{Stealth[length=2mm]}}] {P(PI * 0.62, RP + 5, (0, HM))} arc ({0.62 * 180:.1f}:{0.86 * 180:.1f}:{RP + 5});\n"
        s += f"\\node[lab,anchor=south east,text=otMuted] at {P(PI * 0.74, RP + 6, (0, HM))} {{sens de rotation}};\n"
    if cote:
        s += f"\\draw[coteN] (-42,0) -- (-42,{HM});\n\\node[lab,anchor=east,text=otNavy] at (-43,{HM / 2}) {{$60$ m}};\n"
    s += extra
    return s + "\\end{tikzpicture}\n"


def ex_enonce():
    return eolienne()


def x2_corrige():
    t2 = 5 * PI / 3
    e = f"\\draw[arcVert,-{{Stealth[length=2.6mm]}}] {P(0, RP, (0, HM))} arc (0:300:{RP});\n"
    e += f"\\fill[otGreenDark] {P(0, RP, (0, HM))} circle (2.2pt);\n\\fill[otGreenDark] {P(t2, RP, (0, HM))} circle (2.2pt);\n"
    e += f"\\node[legV,anchor=west] at {P(0, RP + 2, (0, HM))} {{départ}};\n"
    e += f"\\node[legV,anchor=north west] at {P(t2, RP + 1.5, (0, HM))} {{après $300^\\circ$}};\n"
    e += notes(-48, -4, [(r"$300^\circ = \dfrac{5\pi}{3}$ rad ; $\ell = 30 \times \dfrac{5\pi}{3} = 50\pi \approx 157{,}1$ m", "legV")])
    POINTS["x2"] = {"ell": RP * t2}
    return eolienne(e, pales=False)


def x4_corrige():
    t = 5 * PI / 3
    x, y = RP * math.cos(t), HM + RP * math.sin(t)
    e = f"\\draw[guideV] (0,{HM}) -- ({f(x)},{HM}) -- ({f(x)},{f(y)});\n\\draw[guideV] (0,{HM}) -- ({f(x)},{f(y)});\n"
    e += f"\\fill[otGreenDark] ({f(x)},{f(y)}) circle (2.4pt);\n"
    e += f"\\draw[coteV] ({f(x + 7)},0) -- ({f(x + 7)},{f(y)});\n"
    e += f"\\node[legV,anchor=west] at ({f(x + 8)},{f(y / 2)}) {{$\\approx 34$ m}};\n"
    e += f"\\node[legV,anchor=west] at ({f(x + 1)},{f((HM + y) / 2)}) {{$15\\sqrt{{3}}$}};\n"
    e += notes(-48, -4, [(r"$h\left(\dfrac{5\pi}{3}\right) = 60 + 30\sin\dfrac{5\pi}{3} = 60 - 30 \times \dfrac{\sqrt{3}}{2}$", "legV"),
                         (r"$= 60 - 15\sqrt{3} \approx 34{,}0$ m", "legV")], pas=0.85)
    POINTS["x4"] = {"h": y}
    return eolienne(e, pales=False, w_droite=56)


def x6_corrige():
    yv = HM + 15 * math.sqrt(2)
    e = f"\\draw[seuilO] (-34,{f(yv)}) -- (34,{f(yv)});\n"
    e += f"\\node[legO,anchor=west] at (35,{f(yv)}) {{$60 + 15\\sqrt{{2}}$}};\n"
    for t, lab, an in ((PI / 4, r"$t = \dfrac{\pi}{4}$", "south west"), (3 * PI / 4, r"$t = \dfrac{3\pi}{4}$", "south east")):
        e += f"\\draw[guideV] (0,{HM}) -- {P(t, RP, (0, HM))};\n\\fill[otGreenDark] {P(t, RP, (0, HM))} circle (2.4pt);\n"
        e += f"\\node[legV,anchor={an}] at {P(t, RP + 1.5, (0, HM))} {{{lab}}};\n"
    e += notes(-48, -4, [(r"$60 + 30\sin t = 60 + 15\sqrt{2} \iff \sin t = \dfrac{\sqrt{2}}{2}$", "legV"),
                         (r"dans $[0\,;2\pi[$ : $t = \dfrac{\pi}{4}$ ou $t = \pi - \dfrac{\pi}{4} = \dfrac{3\pi}{4}$", "legV")], pas=0.85)
    POINTS["x6"] = {"y": yv}
    return eolienne(e, pales=False, w_droite=62)


def x7_corrige():
    s_ = 1 / 3
    t = math.asin(s_)
    x, y = RP * math.cos(t), HM + RP * s_
    e = f"\\draw[seuilO] (-34,70) -- (34,70);\n\\node[legO,anchor=west] at (35,70) {{$70$ m}};\n"
    e += f"\\draw[guideN] (0,{HM + 3}) -- (0,{f(y + 6)});\n\\draw[coteV] (0,{f(y + 4)}) -- ({f(x)},{f(y + 4)});\n"
    e += f"\\node[legV,anchor=south] at ({f(x / 2)},{f(y + 5)}) {{$d$}};\n"
    e += f"\\draw[guideV] ({f(x)},{f(y)}) -- ({f(x)},{f(y + 5)});\n"
    e += f"\\fill[otGreenDark] ({f(x)},{f(y)}) circle (2.4pt);\n"
    e += notes(-48, -4, [(r"$60 + 30\sin t = 70$ : $\sin t = \dfrac{1}{3}$ ; à droite, $\cos t \ge 0$", "legV"),
                         (r"$\cos t = \sqrt{1 - \dfrac{1}{9}} = \dfrac{2\sqrt{2}}{3}$", "legV"),
                         (r"$d = 30\cos t = 20\sqrt{2} \approx 28{,}3$ m", "legV")], pas=0.85)
    POINTS["x7"] = {"y": y, "d": x}
    return eolienne(e, pales=False, w_droite=62)


# ====================================================================== tableau des figures
FIGURES["a2_enonce"], FIGURES["a2_corrige"] = essuie_glace(False), essuie_glace(True)
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = echelle(False), echelle(True)
FIGURES["c4_enonce"], FIGURES["c4_corrige"] = c4_fig(False), c4_fig(True)
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and "arcVert" not in FIGURES[_n], _n
