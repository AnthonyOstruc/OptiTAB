# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de circuits RC, RL et RLC en régime transitoire » (supérieur).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-superieur/circuits-rc-rl-rlc-regime-transitoire --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
courbes sont calculées à partir des valeurs des composants ci-dessous, que
../verifier.py recalcule et compare au texte de la page.

Conventions françaises : générateur idéal de tension = cercle traversé par le
fil ; flèches de tension en vert, en convention récepteur (opposées au
courant) pour R, L et C, en convention générateur pour le générateur ;
courant en orange. Courbes : la grandeur étudiée en bleu, sa limite ou son
enveloppe en rouge pointillé, une tangente en orange.

La page a 4 exercices : ex1_* (charge d'un condensateur, RC), ex2_* (bobine,
RL), ex3_* (oscillations libres amorties, RLC) et ex4_* (type concours :
réponse d'un RLC série à un échelon de tension, énergie).
"""
from math import cos, exp, log, pi, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
BLEU = "otNavy"
ORANGE = "otOrange!85!black"
VERT = "otGreenDark"
ROUGE = "otRed"
FIL = "otInk, line width=0.9pt"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
# exercice 1 : charge d'un condensateur
EX1_E, EX1_R, EX1_C = 12.0, 10e3, 100e-6          # V, Ω, F
EX1_TAU = EX1_R * EX1_C                            # s
# exercice 2 : bobine idéale en série avec un conducteur ohmique
EX2_E, EX2_R, EX2_L = 10.0, 100.0, 0.50            # V, Ω, H
EX2_TAU = EX2_L / EX2_R                            # s
EX2_I = EX2_E / EX2_R                              # A
EX2_T0 = 50e-3                                     # s : basculement de K en position 2
# exercice 3 : oscillations libres, condensateur chargé sous U0
EX3_L, EX3_C, EX3_U0 = 0.10, 10e-6, 10.0           # H, F, V
EX3_R = (20.0, 200.0, 400.0)                       # Ω : pseudo-périodique, critique, apériodique
EX3_W0 = 1 / sqrt(EX3_L * EX3_C)                   # rad/s
# exercice 4 : échelon de tension sur un RLC série
EX4_E, EX4_R, EX4_L, EX4_C = 5.0, 40.0, 10e-3, 1.0e-6
EX4_W0 = 1 / sqrt(EX4_L * EX4_C)
EX4_Q = sqrt(EX4_L / EX4_C) / EX4_R
EX4_LAMBDA = EX4_R / (2 * EX4_L)
EX4_W = sqrt(EX4_W0 ** 2 - EX4_LAMBDA ** 2)
EX4_T1 = pi / EX4_W                                # instant du premier maximum


def ex1_u(t):
    return EX1_E * (1 - exp(-t / EX1_TAU)) if t >= 0 else 0.0


def ex1_i(t):
    return EX1_E / EX1_R * exp(-t / EX1_TAU) if t >= 0 else 0.0


def ex2_i(t):
    """Courant de l'exercice 2 : établissement (K en 1 à t = 0), puis K en 2 à t = T0."""
    if t < 0:
        return 0.0
    if t < EX2_T0:
        return EX2_I * (1 - exp(-t / EX2_TAU))
    return ex2_i(EX2_T0 - 1e-15) * exp(-(t - EX2_T0) / EX2_TAU)


def ex2_ul(t):
    return EX2_E * exp(-t / EX2_TAU)


def ex3_u(t, r):
    """u_C(t) en régime libre : u(0) = U0, i(0) = 0, pour la résistance r."""
    lam = r / (2 * EX3_L)
    w0 = EX3_W0
    if abs(lam - w0) < 1e-9:
        return EX3_U0 * (1 + w0 * t) * exp(-w0 * t)
    if lam < w0:
        w = sqrt(w0 ** 2 - lam ** 2)
        return EX3_U0 * exp(-lam * t) * (cos(w * t) + lam / w * sin(w * t))
    d = sqrt(lam ** 2 - w0 ** 2)
    r1, r2 = -lam + d, -lam - d
    return EX3_U0 * (r2 * exp(r1 * t) - r1 * exp(r2 * t)) / (r2 - r1)


def ex4_u(t):
    return EX4_E * (1 - exp(-EX4_LAMBDA * t) * (cos(EX4_W * t) + EX4_LAMBDA / EX4_W * sin(EX4_W * t)))


def ex4_i(t):
    return EX4_C * EX4_E * EX4_W0 ** 2 / EX4_W * exp(-EX4_LAMBDA * t) * sin(EX4_W * t)


def ex4_energies(t):
    """(W_générateur, W_C, W_L, W_Joule) en J à l'instant t ; W_Joule par différence (vérifié par intégration)."""
    u, i = ex4_u(t), ex4_i(t)
    wg = EX4_E * EX4_C * u
    wc, wl = EX4_C * u * u / 2, EX4_L * i * i / 2
    return wg, wc, wl, wg - wc - wl


# ---------------------------------------------------------------------------
# Composants des circuits (coordonnées en cm)
# ---------------------------------------------------------------------------
def fil(*p):
    return rf"  \draw[{FIL}] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in p) + ";"


def nom(x, y, texte, ancre, coul="otInk"):
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=1.5pt, font=\large] at ({x:.3f},{y:.3f}) {{{texte}}};"


def note(x, y, texte, ancre, coul="otMuted"):
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=1.5pt, font={PETIT}, align=center] at ({x:.3f},{y:.3f}) {{{texte}}};"


def resistance(x, y, sens="h"):
    if sens == "h":
        return rf"  \draw[{FIL}, fill=white] ({x - 0.42:.3f},{y - 0.15:.3f}) rectangle ({x + 0.42:.3f},{y + 0.15:.3f});"
    return rf"  \draw[{FIL}, fill=white] ({x - 0.15:.3f},{y - 0.42:.3f}) rectangle ({x + 0.15:.3f},{y + 0.42:.3f});"


def condensateur(x, y, sens="v"):
    """Deux armatures perpendiculaires au fil, écartées de 0,18 cm ; le fil s'arrête aux armatures."""
    a = "otInk, line width=1.8pt"
    if sens == "v":
        return "\n".join([rf"  \fill[white] ({x - 0.34:.3f},{y - 0.09:.3f}) rectangle ({x + 0.34:.3f},{y + 0.09:.3f});",
                          rf"  \draw[{a}] ({x - 0.32:.3f},{y + 0.09:.3f}) -- ({x + 0.32:.3f},{y + 0.09:.3f});",
                          rf"  \draw[{a}] ({x - 0.32:.3f},{y - 0.09:.3f}) -- ({x + 0.32:.3f},{y - 0.09:.3f});"])
    return "\n".join([rf"  \fill[white] ({x - 0.09:.3f},{y - 0.34:.3f}) rectangle ({x + 0.09:.3f},{y + 0.34:.3f});",
                      rf"  \draw[{a}] ({x + 0.09:.3f},{y - 0.32:.3f}) -- ({x + 0.09:.3f},{y + 0.32:.3f});",
                      rf"  \draw[{a}] ({x - 0.09:.3f},{y - 0.32:.3f}) -- ({x - 0.09:.3f},{y + 0.32:.3f});"])


def bobine(x, y, sens="v"):
    """Quatre spires (demi-cercles de rayon 0,1 cm) sur 0,8 cm, bombées vers la droite (verticale) ou le haut."""
    if sens == "v":
        arcs = " ".join(["arc[start angle=90, end angle=-90, radius=0.1]"] * 4)
        return "\n".join([rf"  \fill[white] ({x - 0.12:.3f},{y - 0.42:.3f}) rectangle ({x + 0.14:.3f},{y + 0.42:.3f});",
                          rf"  \draw[{FIL}] ({x:.3f},{y + 0.4:.3f}) {arcs};"])
    arcs = " ".join(["arc[start angle=180, end angle=0, radius=0.1]"] * 4)
    return "\n".join([rf"  \fill[white] ({x - 0.42:.3f},{y - 0.12:.3f}) rectangle ({x + 0.42:.3f},{y + 0.14:.3f});",
                      rf"  \draw[{FIL}] ({x - 0.4:.3f},{y:.3f}) {arcs};"])


def generateur(x, y):
    """Générateur idéal de tension sur un fil vertical."""
    return "\n".join([rf"  \draw[{FIL}, fill=white] ({x:.3f},{y:.3f}) circle (0.3);",
                      rf"  \draw[{FIL}] ({x:.3f},{y - 0.3:.3f}) -- ({x:.3f},{y + 0.3:.3f});"])


def interrupteur(x, y, ferme=False):
    """Interrupteur K sur un fil horizontal, de x − 0,3 à x + 0,3."""
    bout = (x + 0.3, y) if ferme else (x + 0.24, y + 0.26)
    return "\n".join([rf"  \draw[{FIL}] ({x - 0.3:.3f},{y:.3f}) -- ({bout[0]:.3f},{bout[1]:.3f});",
                      rf"  \fill[otInk] ({x - 0.3:.3f},{y:.3f}) circle (1.6pt);",
                      rf"  \draw[{FIL}, fill=white] ({x + 0.3:.3f},{y:.3f}) circle (1.6pt);"])


def tension_v(x, y1, y2, texte, ancre):
    """Flèche de tension verticale de y1 vers y2 (la pointe du côté de la borne nommée en premier)."""
    return "\n".join([rf"  \draw[{VERT}, line width=1pt, -{{Stealth[length=2.4mm]}}] ({x:.3f},{y1:.3f}) -- ({x:.3f},{y2:.3f});",
                      rf"  \node[anchor={ancre}, text={VERT}, inner sep=2pt, font=\large] at ({x:.3f},{(y1 + y2) / 2:.3f}) {{{texte}}};"])


def tension_h(x1, x2, y, texte, ancre):
    return "\n".join([rf"  \draw[{VERT}, line width=1pt, -{{Stealth[length=2.4mm]}}] ({x1:.3f},{y:.3f}) -- ({x2:.3f},{y:.3f});",
                      rf"  \node[anchor={ancre}, text={VERT}, inner sep=2pt, font=\large] at ({(x1 + x2) / 2:.3f},{y:.3f}) {{{texte}}};"])


def courant(x, y, sens, texte, ancre):
    dx, dy = {"droite": (0.2, 0), "gauche": (-0.2, 0), "bas": (0, -0.2), "haut": (0, 0.2)}[sens]
    return "\n".join([rf"  \draw[{ORANGE}, line width=1.1pt, -{{Stealth[length=2.6mm]}}] ({x - dx:.3f},{y - dy:.3f}) -- ({x + dx:.3f},{y + dy:.3f});",
                      rf"  \node[anchor={ancre}, text={ORANGE}, inner sep=2pt, font=\large] at ({x + dx:.3f},{y + dy:.3f}) {{{texte}}};"])


def legende_tikz(x, y, lignes):
    return [rf"  \node[anchor=north, text={c}, font={TXT}, inner sep=1pt] at ({x:.3f},{y - 0.48 * k:.3f}) {{{t}}};" for k, (t, c) in enumerate(lignes)]


def tikz(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{tikzpicture}"])


# ---------------------------------------------------------------------------
# Courbes (pgfplots)
# ---------------------------------------------------------------------------
def r4(v):
    return f"{float(v):.4f}"


def liste(v):
    return ",".join(str(t) for t in v) if v else r"\empty"


def axe(x0, x1, y0, y1, xt, yt, xl, yl, w=6.2, h=3.9, autres=""):
    return (rf"\begin{{axis}}[otWeb, axis lines=left, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1},"
            rf" xtick={{{liste(xt)}}}, ytick={{{liste(yt)}}}, xlabel={{{xl}}}, ylabel={{{yl}}},"
            rf" x label style={{at={{(rel axis cs:1,0)}}, anchor=west}}, y label style={{at={{(rel axis cs:0,1)}}, anchor=south}}{autres}]")


def points(fn, a, b, n=200):
    return [(a + (b - a) * k / n, fn(a + (b - a) * k / n)) for k in range(n + 1)]


def trace(pts, style):
    return rf"  \addplot[{style}] coordinates {{{' '.join(f'({x:.5f},{y:.5f})' for x, y in pts)}}};"


def courbe(fn, a, b, style, n=200):
    return trace(points(fn, a, b, n), style)


def pnt(x, y, coul=ROUGE):
    return rf"  \fill[{coul}] (axis cs:{r4(x)},{r4(y)}) circle (2.1pt);"


def ligne(x0, y0, x1, y1, style="asymptote"):
    return rf"  \draw[{style}] (axis cs:{r4(x0)},{r4(y0)}) -- (axis cs:{r4(x1)},{r4(y1)});"


def etiq(x, y, texte, ancre, coul="otInk"):
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=1.5pt, font={TXT}] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def legende(lignes, decale=24, pas=16):
    return [rf"  \node[anchor=north, text={c}, inner sep=1pt, font={TXT}, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{t}}};"
            for k, (t, c) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


FONC = f"{BLEU}, line width=1.4pt"
TANG = f"{ORANGE}, line width=1.1pt"


# ---------------------------------------------------------------------------
# Exercice 1 : charge d'un condensateur (RC série)
# ---------------------------------------------------------------------------
def circuit_rc(annote=False):
    c = [fil((0, 0.3 + 1.0), (0, 2.4), (0.6, 2.4)), fil((1.2, 2.4), (1.75, 2.4)), fil((2.65, 2.4), (3.4, 2.4), (3.4, 1.29)),
         fil((3.4, 1.11), (3.4, 0), (0, 0), (0, 0.7))]
    c += [generateur(0, 1.0), interrupteur(0.9, 2.4, ferme=annote), resistance(2.2, 2.4), condensateur(3.4, 1.2, "v")]
    c.append(nom(0.9, 2.66, r"$K$", "south"))
    c.append(nom(2.2, 2.58, r"$R$", "south"))
    c.append(nom(3.78, 1.2, r"$C$", "west"))
    c.append(tension_v(-0.55, 0.65, 1.35, r"$E$", "east"))
    c.append(tension_h(2.6, 1.8, 2.0, r"$u_R$", "north"))
    c.append(tension_v(2.85, 0.75, 1.65, r"$u_C$", "east"))
    c.append(courant(1.55, 2.4, "droite", r"$i$", "south"))
    if annote:
        c.append(note(1.7, -0.25, r"loi des mailles : $E = u_R + u_C$\\avec $u_R = Ri$ et $i = C\,\frac{\mathrm{d}u_C}{\mathrm{d}t}$", "north", "otInk"))
    else:
        c.append(note(1.7, -0.25, r"$K$ est fermé à $t = 0$ ;\\le condensateur est d’abord déchargé", "north"))
    return tikz(c)


def ex1_enonce():
    return circuit_rc(False)


def ex1_equation():
    return circuit_rc(True)


def ex1_charge():
    tau, E = EX1_TAU, EX1_E
    c = [axe(0, 5.4, 0, 13.6, [1, 2, 3, 4, 5], [4, 8, 12], r"$t$ (s)", r"$u_C$ (V)")]
    c.append(ligne(0, E, 5.3, E))
    c.append(courbe(lambda t: E * t / tau, 0, 1.0, TANG, n=2))
    c.append(ligne(tau, 0, tau, ex1_u(tau), "guide"))
    c.append(ligne(3.0, 0, 3.0, ex1_u(3.0), "guide"))
    c.append(courbe(ex1_u, 0, 5.3, FONC))
    c.append(pnt(tau, ex1_u(tau)))
    c.append(pnt(3.0, ex1_u(3.0)))
    c.append(etiq(5.3, E, r"$E$", "west", ROUGE))
    c += legende([(r"$u_C(t) = E\left(1 - e^{-t/\tau}\right)$, $\tau = RC = 1{,}0$ s", "otInk"),
                  (r"la tangente à l’origine (orange) atteint $E$ en $\tau$", ORANGE),
                  (r"points rouges : $63\,\%$ de $E$ à $\tau$, $95\,\%$ à $3\tau$", ROUGE)])
    return figure(c)


def ex1_courant():
    tau, i0 = EX1_TAU, EX1_E / EX1_R * 1e3
    c = [axe(-1.2, 5.4, -0.15, 1.45, [-1, 1, 2, 3, 4, 5], [0, 0.4, 0.8, 1.2], r"$t$ (s)", r"$i$ (mA)")]
    c.append(trace([(-1.15, 0), (0, 0)], FONC))
    c.append(ligne(0, 0, 0, i0, "guide"))
    c.append(courbe(lambda t: i0 * (1 - t / tau), 0, 1.0, TANG, n=2))
    c.append(courbe(lambda t: ex1_i(t) * 1e3, 0, 5.3, FONC))
    c.append(pnt(0, 0, BLEU))
    c.append(pnt(0, i0))
    c.append(etiq(0.1, i0 + 0.03, r"$\frac{E}{R}$", "south west", ROUGE))
    c += legende([(r"$i(t) = \frac{E}{R}\,e^{-t/\tau}$ avec $\frac{E}{R} = 1{,}2$ mA", "otInk"),
                  (r"à la fermeture, $i$ saute de $0$ à $\frac{E}{R}$", BLEU),
                  (r"la tangente à l’origine coupe l’axe en $\tau$", ORANGE)], pas=17)
    return figure(c)


def mj(w):
    return str(round(w, 1)).replace(".", "{,}")


def ex1_energie():
    wg, wc = EX1_C * EX1_E ** 2 * 1e3, EX1_C * EX1_E ** 2 / 2 * 1e3   # mJ
    k = 0.2                                                          # cm par mJ
    t = [r"\begin{tikzpicture}[x=1cm, y=1cm]"]
    t.append(r"  \draw[otMuted, line width=0.6pt] (-0.2,0) -- (7.6,0);")
    barres = [(0.4, wg, ORANGE, r"fournie par\\le générateur", r"$CE^2$"),
              (3.1, wc, BLEU, r"stockée dans\\le condensateur", r"$\frac{1}{2}CE^2$"),
              (5.8, wg - wc, ROUGE, r"dissipée dans\\la résistance", r"$\frac{1}{2}CE^2$")]
    for x, w, coul, texte, formule in barres:
        t.append(rf"  \fill[{coul}!80] ({x:.2f},0) rectangle ({x + 1.2:.2f},{w * k:.3f});")
        t.append(rf"  \node[anchor=south, text={coul}, font={TXT}, inner sep=2pt] at ({x + 0.6:.2f},{w * k:.3f}) {{{formule} $= {mj(w)}$ mJ}};")
        t.append(rf"  \node[anchor=north, text=otInk, font={PETIT}, align=center, inner sep=2pt] at ({x + 0.6:.2f},-0.08) {{{texte}}};")
    t.append(rf"  \node[anchor=north, text=otInk, font={TXT}] at (3.7,-1.0) {{la moitié de l’énergie fournie est perdue}};")
    t.append(rf"  \node[anchor=north, text=otInk, font={TXT}] at (3.7,-1.5) {{par effet Joule, quelle que soit la valeur de $R$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : établissement et rupture du courant dans une bobine (RL)
# ---------------------------------------------------------------------------
def circuit_rl(annote=False, position=1):
    c = [fil((0, 1.3), (0, 2.4), (1.0, 2.4)), fil((0, 0.7), (0, 0), (3.6, 0), (3.6, 0.8)), fil((3.6, 1.6), (3.6, 2.4), (2.82, 2.4)),
         fil((1.98, 2.4), (1.6, 2.4)), fil((1.3, 1.95), (1.3, 0))]
    c += [generateur(0, 1.0), resistance(2.4, 2.4), bobine(3.6, 1.2, "v")]
    # commutateur K : pivot en (1.6 ; 2.4), plot 1 en (1.0 ; 2.4), plot 2 en (1.3 ; 1.95)
    bout = (1.0, 2.4) if position == 1 else (1.3, 1.95)
    c.append(rf"  \draw[{FIL}] (1.6,2.4) -- ({bout[0]},{bout[1]});")
    c.append(r"  \fill[otInk] (1.6,2.4) circle (1.6pt);")
    c.append(rf"  \draw[{FIL}, fill=white] (1.0,2.4) circle (1.6pt);")
    c.append(rf"  \draw[{FIL}, fill=white] (1.3,1.95) circle (1.6pt);")
    c.append(r"  \fill[otInk] (1.3,0) circle (1.6pt);")
    c.append(nom(1.0, 2.5, r"$1$", "south east", "otMuted"))
    c.append(nom(1.18, 1.95, r"$2$", "east", "otMuted"))
    c.append(nom(1.6, 2.5, r"$K$", "south west"))
    c.append(nom(2.4, 2.58, r"$R$", "south"))
    c.append(nom(3.82, 1.2, r"$L$", "west"))
    c.append(tension_v(-0.55, 0.65, 1.35, r"$E$", "east"))
    c.append(tension_h(2.8, 2.0, 2.0, r"$u_R$", "north"))
    c.append(tension_v(3.05, 0.75, 1.65, r"$u_L$", "east"))
    c.append(courant(3.6, 2.05, "bas", r"$i$", "west"))
    if annote:
        c.append(note(1.8, -0.25, r"en position 1 : $E = u_R + u_L$\\avec $u_R = Ri$ et $u_L = L\,\frac{\mathrm{d}i}{\mathrm{d}t}$", "north", "otInk"))
    else:
        c.append(note(1.8, -0.25, r"$K$ passe en position 1 à $t = 0$,\\puis en position 2 à $t_0 = 50$ ms", "north"))
    return tikz(c)


def ex2_enonce():
    return circuit_rl(False)


def ex2_equation():
    return circuit_rl(True)


def ex2_courant():
    tau, I = EX2_TAU * 1e3, EX2_I * 1e3          # ms, mA
    c = [axe(0, 31, 0, 116, [5, 10, 15, 20, 25, 30], [25, 50, 75, 100], r"$t$ (ms)", r"$i$ (mA)")]
    c.append(ligne(0, I, 30.5, I))
    c.append(courbe(lambda t: I * t / tau, 0, tau, TANG, n=2))
    c.append(ligne(tau, 0, tau, I * (1 - exp(-1)), "guide"))
    c.append(courbe(lambda t: ex2_i(t / 1e3) * 1e3, 0, 30.5, FONC))
    c.append(pnt(tau, I * (1 - exp(-1))))
    c.append(etiq(30.5, I, r"$\frac{E}{R}$", "west", ROUGE))
    c += legende([(r"$i(t) = \frac{E}{R}\left(1 - e^{-t/\tau}\right)$, $\tau = \frac{L}{R} = 5{,}0$ ms", "otInk"),
                  (r"$\frac{E}{R} = 100$ mA ; point rouge : $63\,\%$ à $t = \tau$", ROUGE),
                  (r"$i$ part de $0$ : il est continu dans une bobine", BLEU)], pas=17)
    return figure(c)


def ex2_tensions():
    tau = EX2_TAU * 1e3
    c = [axe(0, 31, 0, 11.5, [5, 10, 15, 20, 25, 30], [2, 4, 6, 8, 10], r"$t$ (ms)", r"tension (V)")]
    c.append(ligne(0, EX2_E, 30.5, EX2_E))
    c.append(courbe(lambda t: ex2_ul(t / 1e3), 0, 30.5, FONC))
    c.append(courbe(lambda t: EX2_E - ex2_ul(t / 1e3), 0, 30.5, f"{VERT}, line width=1.4pt"))
    tc = tau * log(2)
    c.append(pnt(tc, EX2_E / 2, "otInk"))
    c.append(etiq(30.5, EX2_E, r"$E$", "west", ROUGE))
    c += legende([(r"bleu : $u_L = E\,e^{-t/\tau}$ ; vert : $u_R = E - u_L$", "otInk"),
                  (r"à $t = 0^+$, toute la tension $E$ est sur $L$", BLEU),
                  (r"elles se croisent à $\tau \ln 2$, où chacune vaut $\frac{E}{2}$", "otInk")], pas=17)
    return figure(c)


def ex2_rupture():
    t0, tau, I = EX2_T0 * 1e3, EX2_TAU * 1e3, EX2_I * 1e3
    c = [axe(0, 86, 0, 116, [10, 20, 30, 40, 50, 60, 70, 80], [25, 50, 75, 100], r"$t$ (ms)", r"$i$ (mA)")]
    c.append(ligne(t0, 0, t0, 112, "guide"))
    c.append(courbe(lambda t: ex2_i(t / 1e3) * 1e3, 0, t0, FONC, n=200))
    c.append(courbe(lambda t: ex2_i(t / 1e3) * 1e3, t0, 85, FONC, n=200))
    c.append(courbe(lambda t: I * (1 - (t - t0) / tau), t0, t0 + tau, TANG, n=2))
    c += legende([(r"à $t_0 = 50$ ms (pointillés), $K$ passe en position 2 :", "otInk"),
                  (r"$i(t) = \frac{E}{R}\,e^{-(t - t_0)/\tau}$, sans saut", BLEU),
                  (r"l’énergie $\frac{1}{2}LI^2 = 2{,}5$ mJ est dissipée dans $R$", "otInk")], pas=17)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 3 : oscillations libres amorties (RLC série)
# ---------------------------------------------------------------------------
def circuit_rlc_libre(annote=False):
    c = [fil((0, 0.8), (0, 0), (3.6, 0), (3.6, 1.11)), fil((3.6, 1.29), (3.6, 2.4), (2.82, 2.4)), fil((1.98, 2.4), (1.5, 2.4)),
         fil((0.9, 2.4), (0, 2.4), (0, 1.6))]
    c += [bobine(0, 1.2, "v"), resistance(2.4, 2.4), condensateur(3.6, 1.2, "v"), interrupteur(1.2, 2.4, ferme=annote)]
    c.append(nom(1.2, 2.66, r"$K$", "south"))
    c.append(nom(2.4, 2.58, r"$R$", "south"))
    c.append(nom(-0.25, 1.2, r"$L$", "east"))
    c.append(nom(3.95, 1.2, r"$C$", "west"))
    c.append(nom(3.95, 1.55, r"$+q$", "west", "otMuted"))
    c.append(tension_v(0.5, 1.65, 0.75, r"$u_L$", "west"))
    c.append(tension_h(2.8, 2.0, 2.0, r"$u_R$", "north"))
    c.append(tension_v(3.05, 0.75, 1.65, r"$u_C$", "east"))
    c.append(courant(1.75, 2.4, "droite", r"$i$", "south"))
    if annote:
        c.append(note(1.8, -0.25, r"$u_R + u_C + u_L = 0$, avec $u_R = Ri$,\\$u_L = L\,\frac{\mathrm{d}i}{\mathrm{d}t}$ et $i = \frac{\mathrm{d}q}{\mathrm{d}t} = C\,\frac{\mathrm{d}u_C}{\mathrm{d}t}$", "north", "otInk"))
    else:
        c.append(note(1.8, -0.25, r"le condensateur est chargé sous $U_0 = 10$ V ;\\$K$ est fermé à $t = 0$", "north"))
    return tikz(c)


def ex3_enonce():
    return circuit_rlc_libre(False)


def ex3_equation():
    return circuit_rlc_libre(True)


def ex3_regimes():
    c = [axe(0, 31, -9, 11.5, [5, 10, 15, 20, 25, 30], [-5, 0, 5, 10], r"$t$ (ms)", r"$u_C$ (V)", h=4.2)]
    styles = [(EX3_R[0], FONC), (EX3_R[1], f"{VERT}, line width=1.4pt"), (EX3_R[2], f"{ORANGE}, line width=1.4pt")]
    for r, st in styles:
        c.append(courbe(lambda t, r=r: ex3_u(t / 1e3, r), 0, 30.5, st, n=300))
    c += legende([(r"bleu : $R = 20\ \Omega$, pseudo-périodique ($Q = 5$)", BLEU),
                  (r"vert : $R = 200\ \Omega$, critique ($Q = \frac{1}{2}$)", VERT),
                  (r"orange : $R = 400\ \Omega$, apériodique ($Q = \frac{1}{4}$)", ORANGE)])
    return figure(c)


def ex3_pseudo():
    r = EX3_R[0]
    lam = r / (2 * EX3_L)
    w = sqrt(EX3_W0 ** 2 - lam ** 2)
    T = 2 * pi / w * 1e3                                   # ms
    c = [axe(0, 41, -11, 12.5, [5, 10, 15, 20, 25, 30, 35, 40], [-10, -5, 0, 5, 10], r"$t$ (ms)", r"$u_C$ (V)", h=4.2)]
    c.append(courbe(lambda t: EX3_U0 * exp(-lam * t / 1e3), 0, 40.5, "asymptote"))
    c.append(courbe(lambda t: -EX3_U0 * exp(-lam * t / 1e3), 0, 40.5, "asymptote"))
    c.append(courbe(lambda t: ex3_u(t / 1e3, r), 0, 40.5, FONC, n=400))
    for k in range(3):
        c.append(pnt(k * T, ex3_u(k * T / 1e3, r)))
    c.append(rf"  \draw[otInk, line width=0.8pt, {{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (axis cs:0,11.3) -- (axis cs:{r4(T)},11.3);")
    c.append(etiq(T / 2, 11.3, r"$T$", "south"))
    c += legende([(r"$R = 20\ \Omega$ : pseudo-période $T \approx 6{,}3$ ms", "otInk"),
                  (r"enveloppe $\pm U_0\,e^{-t/\tau}$ en rouge, avec $\tau = \frac{2L}{R}$", ROUGE),
                  (r"d’un maximum au suivant : $\times\, e^{-T/\tau} \approx 0{,}53$", "otInk")], pas=17)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : réponse d'un RLC série à un échelon de tension (type concours)
# ---------------------------------------------------------------------------
def circuit_rlc_force(t0plus=False):
    c = [fil((0, 1.5), (0, 2.6), (0.6, 2.6)), fil((1.2, 2.6), (1.8, 2.6)), fil((2.64, 2.6), (3.6, 2.6), (3.6, 2.2)),
         fil((0, 0.9), (0, 0), (3.6, 0), (3.6, 0.51))]
    c += [generateur(0, 1.2), interrupteur(0.9, 2.6, ferme=t0plus), resistance(2.22, 2.6)]
    if t0plus:
        # à t = 0⁺ : le condensateur se comporte comme un fil (u_C = 0), la bobine comme un interrupteur ouvert (i = 0)
        c.append(fil((3.6, 0.51), (3.6, 1.38)))
        c.append(rf"  \draw[{FIL}, fill=white] (3.6,1.38) circle (1.6pt);")
        c.append(rf"  \draw[{FIL}, fill=white] (3.6,2.2) circle (1.6pt);")
        c.append(tension_v(4.05, 1.45, 2.15, r"$u_L = E$", "west"))
        c.append(note(1.8, -0.25, r"bobine : $i(0^+) = 0$, comme un interrupteur ouvert ;\\condensateur : $u_C(0^+) = 0$, comme un fil ;\\"
                                  r"donc $u_R = Ri = 0$ et toute la tension $E$ est sur $L$", "north", "otInk"))
    else:
        c += [bobine(3.6, 1.8, "v"), condensateur(3.6, 0.6, "v")]
        c.append(nom(3.82, 1.8, r"$L$", "west"))
        c.append(nom(3.95, 0.6, r"$C$", "west"))
        c.append(tension_v(3.05, 1.42, 2.18, r"$u_L$", "east"))
        c.append(tension_v(3.05, 0.22, 0.98, r"$u_C$", "east"))
        c.append(note(1.8, -0.25, r"$K$ est fermé à $t = 0$ ; le condensateur est\\déchargé et aucun courant ne circule avant", "north"))
    c.append(nom(0.9, 2.86, r"$K$", "south"))
    c.append(nom(2.22, 2.78, r"$R$", "south"))
    c.append(tension_v(-0.55, 0.85, 1.55, r"$E$", "east"))
    c.append(tension_h(2.62, 1.82, 2.2, r"$u_R$", "north"))
    c.append(courant(1.5, 2.6, "droite", r"$i$", "south"))
    return tikz(c)


def ex4_enonce():
    return circuit_rlc_force(False)


def ex4_initial():
    return circuit_rlc_force(True)


RAYON_W0 = 2.2      # cm : rayon du cercle |r| = ω0 dans le plan complexe


def ex4_racines():
    """Plan complexe à l'échelle : 1 cm pour ω0 / 2,2 ; racines r± = −λ ± jω sur le cercle |r| = ω0."""
    k = RAYON_W0 / EX4_W0
    lam, w = EX4_LAMBDA * k, EX4_W * k
    a = rf"otMuted, line width=0.6pt, -{{Stealth[length=2.3mm]}}"
    t = [r"\begin{tikzpicture}[x=1cm, y=1cm]"]
    t.append(rf"  \draw[{a}] (-2.9,0) -- (2.9,0);")
    t.append(rf"  \draw[{a}] (0,-2.75) -- (0,2.75);")
    t.append(rf"  \node[anchor=west, text=otMuted, inner sep=2pt, font={PETIT}] at (2.9,0) {{Re}};")
    t.append(rf"  \node[anchor=south, text=otMuted, inner sep=2pt, font={PETIT}] at (0,2.75) {{Im}};")
    t.append(rf"  \draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] (0,0) circle ({RAYON_W0});")
    t.append(rf"  \draw[otMuted, line width=0.6pt] ({RAYON_W0},-0.07) -- ({RAYON_W0},0.07);")
    t.append(rf"  \node[anchor=north west, text=otMuted, inner sep=1.5pt, font={TXT}] at ({RAYON_W0 + 0.05},-0.04) {{$\omega_0$}};")
    t.append(rf"  \node[anchor=north east, text=otMuted, inner sep=1.5pt, font={TXT}] at ({-RAYON_W0 - 0.05},-0.04) {{$-\omega_0$}};")
    t.append(rf"  \draw[otInk!70, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({-lam:.3f},{-w:.3f}) -- ({-lam:.3f},{w:.3f});")
    for s in (1, -1):
        t.append(rf"  \fill[{ROUGE}] ({-lam:.3f},{s * w:.3f}) circle (2.3pt);")
    t.append(rf"  \node[anchor=south east, text={ROUGE}, inner sep=2pt, font={TXT}] at ({-lam - 0.06:.3f},{w + 0.04:.3f}) {{$r_+$}};")
    t.append(rf"  \node[anchor=north east, text={ROUGE}, inner sep=2pt, font={TXT}] at ({-lam - 0.06:.3f},{-w - 0.04:.3f}) {{$r_-$}};")
    t.append(rf"  \node[anchor=east, text=otInk, inner sep=2pt, font={TXT}] at ({-lam - 0.06:.3f},{w / 2:.3f}) {{$\omega$}};")
    t.append(rf"  \node[anchor=north east, text=otInk, inner sep=2pt, font={TXT}] at ({-lam - 0.05:.3f},-0.06) {{$-\lambda$}};")
    lignes = [(r"$r_\pm = -\lambda \pm j\omega$ : deux racines conjuguées", "otInk"),
              (r"sur le cercle de rayon $\omega_0$, car $\lambda^2 + \omega^2 = \omega_0^2$", "otInk"),
              (r"$\lambda = 2{,}0 \times 10^3\ \mathrm{s^{-1}}$ et $\omega \approx 9{,}8 \times 10^3\ \mathrm{rad\,s^{-1}}$", ROUGE)]
    t += legende_tikz(0, -3.2, lignes)
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_reponse():
    t1 = EX4_T1 * 1e3
    c = [axe(0, 3.15, 0, 8.6, [0.5, 1, 1.5, 2, 2.5, 3], [2, 4, 6, 8], r"$t$ (ms)", r"$u_C$ (V)",
             autres=r", xticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1}")]
    c.append(ligne(0, EX4_E, 3.1, EX4_E))
    c.append(ligne(t1, 0, t1, ex4_u(EX4_T1), "guide"))
    c.append(courbe(lambda t: ex4_u(t / 1e3), 0, 3.1, FONC, n=400))
    c.append(pnt(t1, ex4_u(EX4_T1)))
    c.append(etiq(3.1, EX4_E, r"$E$", "west", ROUGE))
    c += legende([(r"$u_C$ part de $0$ avec une tangente horizontale,", "otInk"),
                  (r"dépasse $E$, puis oscille autour de $E$", "otInk"),
                  (r"1\textsuperscript{er} maximum : $7{,}6$ V à $t_1 = \frac{\pi}{\omega} \approx 0{,}32$ ms", ROUGE)], pas=17)
    return figure(c)


def ex4_energie():
    c = [axe(0, 3.15, 0, 42, [0.5, 1, 1.5, 2, 2.5, 3], [12.5, 25, 37.5], r"$t$ (ms)", r"énergie ($\mu$J)",
             autres=r", xticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1},"
                    r" yticklabels={$12{,}5$,$25$,$37{,}5$}", h=4.2)]
    c.append(courbe(lambda t: ex4_energies(t / 1e3)[0] * 1e6, 0, 3.1, f"{ORANGE}, line width=1.4pt", n=400))
    c.append(courbe(lambda t: (ex4_energies(t / 1e3)[1] + ex4_energies(t / 1e3)[2]) * 1e6, 0, 3.1, FONC, n=400))
    c.append(courbe(lambda t: ex4_energies(t / 1e3)[3] * 1e6, 0, 3.1, f"{ROUGE}, line width=1.4pt", n=400))
    c += legende([(r"orange : fournie par le générateur, vers $CE^2$", ORANGE),
                  (r"bleu : stockée dans $L$ et $C$, vers $\frac{1}{2}CE^2$", BLEU),
                  (r"rouge : dissipée par effet Joule, vers $\frac{1}{2}CE^2$", ROUGE),
                  (r"$CE^2 = 25\ \mu$J et $\frac{1}{2}CE^2 = 12{,}5\ \mu$J", "otInk")], pas=17)
    return figure(c)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Circuits RC, RL et RLC};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Supérieur};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Charge d’un condensateur", "Bobine et circuit RL", "Oscillations amorties", "Sujet type concours"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy, lx = 5.85, 1.9, 2.55
    t.append(rf"\draw[otMuted, line width=0.6pt] ({ox},{oy}) -- ({ox + lx + 0.1:.2f},{oy});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({ox},{oy - 1.3}) -- ({ox},{oy + 1.5});")
    lam, w = 1.1, 8.5
    pts = " -- ".join(f"({ox + lx * k / 120:.3f},{oy + 1.2 * exp(-lam * lx * k / 120) * cos(w * lx * k / 120):.3f})" for k in range(121))
    env = " -- ".join(f"({ox + lx * k / 60:.3f},{oy + 1.2 * exp(-lam * lx * k / 60):.3f})" for k in range(61))
    t.append(rf"\draw[otRed!85, line width=0.9pt, dash pattern=on 3pt off 2pt] {env};")
    t.append(rf"\draw[otNavy, line width=1.5pt] {pts};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "circuit-rc-serie-charge-d-un-condensateur": ex1_enonce(),
    "loi-des-mailles-circuit-rc-equation-differentielle": ex1_equation(),
    "charge-du-condensateur-u-c-de-t-constante-de-temps-tau": ex1_charge(),
    "courant-de-charge-i-de-t-discontinu-a-la-fermeture": ex1_courant(),
    "bilan-energetique-charge-condensateur-moitie-perdue": ex1_energie(),
    "circuit-rl-bobine-commutateur-deux-positions": ex2_enonce(),
    "loi-des-mailles-circuit-rl-equation-du-courant": ex2_equation(),
    "etablissement-du-courant-dans-une-bobine-tau-l-sur-r": ex2_courant(),
    "tensions-aux-bornes-de-la-bobine-et-de-la-resistance": ex2_tensions(),
    "rupture-du-courant-decroissance-exponentielle": ex2_rupture(),
    "circuit-rlc-serie-libre-condensateur-charge": ex3_enonce(),
    "loi-des-mailles-rlc-equation-du-second-ordre": ex3_equation(),
    "regimes-pseudo-periodique-critique-aperiodique": ex3_regimes(),
    "pseudo-periode-et-enveloppe-exponentielle": ex3_pseudo(),
    "circuit-rlc-serie-echelon-de-tension": ex4_enonce(),
    "conditions-initiales-bobine-et-condensateur-a-t-0-plus": ex4_initial(),
    "racines-de-l-equation-caracteristique-plan-complexe": ex4_racines(),
    "reponse-indicielle-rlc-depassement-premier-maximum": ex4_reponse(),
    "energies-generateur-stockee-et-dissipee-rlc": ex4_energie(),
    "carte-exercices-circuits-rc-rl-rlc-regime-transitoire": carte(),
}
