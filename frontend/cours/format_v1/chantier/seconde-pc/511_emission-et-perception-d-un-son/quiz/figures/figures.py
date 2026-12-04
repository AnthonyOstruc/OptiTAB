# -*- coding: utf-8 -*-
r"""Figures du quiz « Émission et perception d’un son » (physique-chimie Seconde, notion 511).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : oscillogrammes calculés (période en divisions =
T / base de temps, lectures utiles écrites dans les énoncés) ; modèle de l’air en colonnes de particules déplacées de
a·sin(2πx/L) ; échelle des fréquences logarithmique signalée par ses graduations ; échelle des niveaux en dB
proportionnelle ; barres de durées proportionnelles aux durées (v = d / Δt). Énoncés sans vert et sans réponse ;
corrigés complétés en vert ; largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from math import log10, pi, sin, cos, radians
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig511_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, lab, pt, bonhomme, ecran, cote_haut, bateau = (_cours.fr, _cours.lab, _cours.pt, _cours.bonhomme, _cours.ecran,
                                                     _cours.cote_haut, _cours.bateau)

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  celV/.style={cel,text=otGreenDark},
  tabT/.style={otMuted,line width=0.6pt},
  coteV/.style={otGreenDark,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  signalV/.style={otGreenDark,line width=1.9pt},
}
"""
FIGURES = {}
POINTS = {}
V_AIR, V_EAU = 340.0, 1500.0


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def f3(v):
    return f"{v:.3f}"


def notes(x, y, lignes, pas=0.5):
    """Lignes de texte empilées (ancre nord-ouest) ; pas en cm entre deux débuts de ligne."""
    s, yy = "", y
    for t, st, h in lignes:
        s += lab(x, yy, t, st, "north west")
        yy -= h if h else pas
    return s


def arc(cx, cy, r, a1, a2, st="onde"):
    return f"\\draw[{st}] ({f3(cx + r * cos(radians(a1)))},{f3(cy + r * sin(radians(a1)))}) arc[start angle={a1},end angle={a2},radius={r}];\n"


# ====================================================================== formes de signaux (période 1, crête 1)
def normer(g):
    m = max(abs(g(k / 800)) for k in range(800))
    return lambda u: g(u) / m


SINUS = lambda u: sin(2 * pi * u)  # noqa: E731
HARMO = normer(lambda u: sin(2 * pi * u) + 0.6 * sin(4 * pi * u + 0.8) + 0.3 * sin(6 * pi * u + 0.3))
TUBA = normer(lambda u: sin(2 * pi * u) + 0.5 * sin(4 * pi * u + 1.2) + 0.3 * sin(6 * pi * u + 0.5))
CORNE = normer(lambda u: sin(2 * pi * u) + 0.7 * sin(4 * pi * u + 1.1) + 0.45 * sin(6 * pi * u + 0.4) + 0.25 * sin(8 * pi * u))
CLAR = normer(lambda u: sin(2 * pi * u) + 0.45 * sin(6 * pi * u) + 0.2 * sin(10 * pi * u))


def sig(g, T_div, A, t0=0.0):
    return lambda t: A * g((t - t0) / T_div)


def troncon(x0, y0, ny, c, f, t1, t2, st="signalV"):
    """Trace f entre t1 et t2 (en divisions) sur l'écran de coin (x0, y0)."""
    n = 120
    pts = " ".join(f"({f3(x0 + (t1 + (t2 - t1) * k / n) * c)},{f3(y0 + ny * c / 2 + f(t1 + (t2 - t1) * k / n) * c)})" for k in range(n + 1))
    return f"\\draw[{st}] plot coordinates {{{pts}}};\n"


def cote_hautV(x0, y0, nx, ny, c, t1, t2, texte, dy=0.3):
    """Comme cote_haut du cours, avec une flèche et un texte verts (corrigés)."""
    yh = y0 + ny * c + dy
    s = f"\\draw[rappel] ({f3(x0 + t1 * c)},{f3(y0 + ny * c / 2)}) -- ({f3(x0 + t1 * c)},{f3(yh)});\n"
    s += f"\\draw[rappel] ({f3(x0 + t2 * c)},{f3(y0 + ny * c / 2)}) -- ({f3(x0 + t2 * c)},{f3(yh)});\n"
    s += f"\\draw[coteV] ({f3(x0 + t1 * c)},{f3(yh)}) -- ({f3(x0 + t2 * c)},{f3(yh)});\n"
    return s + lab(x0 + (t1 + t2) / 2 * c, yh + 0.08, texte, "legV", "south")


def tableau(x0, y0, larg, lignes, h=0.55, verts=()):
    """Tableau : première ligne = en-tête grisé ; colonnes d'indice dans verts écrites en vert."""
    W, n = sum(larg), len(lignes)
    s = f"\\fill[otInk!6] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + W)},{f3(y0 - h)});\n"
    s += f"\\draw[tabT] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + W)},{f3(y0 - n * h)});\n"
    for i in range(1, n):
        s += f"\\draw[tabT] ({f3(x0)},{f3(y0 - i * h)}) -- ({f3(x0 + W)},{f3(y0 - i * h)});\n"
    xx = x0
    for w in larg[:-1]:
        xx += w
        s += f"\\draw[tabT] ({f3(xx)},{f3(y0)}) -- ({f3(xx)},{f3(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        xx = x0
        for j, t in enumerate(ligne):
            st = "celV" if (i > 0 and j in verts) else "cel"
            s += f"\\node[{st}] at ({f3(xx + larg[j] / 2)},{f3(y0 - (i + 0.5) * h)}) {{{t}}};\n"
            xx += larg[j]
    return s


def boite(x, y, t, w=1.7, h=0.62):
    return (f"\\filldraw[fill=otNavy!5,draw=otNavy!70,line width=0.7pt,rounded corners=4pt] ({f3(x - w / 2)},{f3(y - h / 2)}) "
            f"rectangle ({f3(x + w / 2)},{f3(y + h / 2)});\n" + lab(x, y, t, "leg", "center"))


# ====================================================================== axe des fréquences (logarithmique, compact)
K_F = 0.8                                   # cm par facteur 10


def xf(f):
    return K_F * log10(f)


def axe_f(sources):
    """Axe de 1 Hz à 10⁶ Hz, domaines colorés ; sources : [(f, texte, rang)] (rang 0 ou 1 sous l'axe)."""
    x20, x20k, xm, h = xf(20), xf(2e4), xf(1e6), 0.9
    s = f"\\fill[otSky!25] (0,0) rectangle ({f3(x20)},{h});\n\\fill[green!18] ({f3(x20)},0) rectangle ({f3(x20k)},{h});\n"
    s += f"\\fill[otOrange!22] ({f3(x20k)},0) rectangle ({f3(xm)},{h});\n"
    s += lab(x20 / 2, h / 2, "infra-\\\\sons", "legB", "center") + lab((x20 + x20k) / 2, h / 2, "sons\\\\audibles", "legV", "center")
    s += lab((x20k + xm) / 2, h / 2, "ultra-\\\\sons", "legO", "center")
    for xx, t in ((x20, "$20$ Hz"), (x20k, "$20$ kHz")):
        s += f"\\draw[otInk!80,line width=1.0pt] ({f3(xx)},-0.05) -- ({f3(xx)},{h + 0.05});\n" + lab(xx, h + 0.1, t, "leg", "south")
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f3(xm + 0.3)},0);\n"
    for k in range(7):
        t = "$1$" if k == 0 else ("$10$" if k == 1 else f"$10^{k}$")
        s += f"\\draw[otInk!70,line width=0.6pt] ({f3(K_F * k)},0) -- ({f3(K_F * k)},-0.1);\n" + lab(K_F * k, -0.12, t, "legG", "north")
    s += lab(xm + 0.35, 0, "$f$ (Hz)", "leg", "west")
    for f, texte, rang in sources:
        y = -0.95 - 0.6 * rang
        s += f"\\draw[otInk!45,line width=0.4pt] ({f3(xf(f))},-0.5) -- ({f3(xf(f))},{f3(y + 0.03)});\n" + pt(xf(f), 0, "otInk", 0.06)
        s += lab(xf(f), y, texte, "legN", "north")
    return s


# ====================================================================== échelle des niveaux (dB, proportionnelle)
K_DB = 0.032                                # cm par décibel


def echelle_db(exemples):
    H = 140 * K_DB
    s = f"\\fill[green!20] (0,0) rectangle (0.5,{f3(85 * K_DB)});\n\\fill[otOrange!30] (0,{f3(85 * K_DB)}) rectangle (0.5,{f3(120 * K_DB)});\n"
    s += f"\\fill[red!25] (0,{f3(120 * K_DB)}) rectangle (0.5,{f3(H)});\n\\draw[otInk!70,line width=0.7pt] (0,0) rectangle (0.5,{f3(H)});\n"
    for v in range(0, 141, 20):
        s += f"\\draw[otInk!70,line width=0.5pt] (0,{f3(v * K_DB)}) -- (-0.1,{f3(v * K_DB)});\n" + lab(-0.12, v * K_DB, f"${v}$", "legG", "east")
    s += lab(0.25, H + 0.1, "niveau (dB)", "leg", "south")
    yl = -1.0
    for v, nom, st in sorted(exemples):
        yl = max(v * K_DB, yl + 0.36)
        s += f"\\draw[otInk!60,line width=0.5pt] (0.5,{f3(v * K_DB)}) -- (0.62,{f3(v * K_DB)}) -- (0.75,{f3(yl)});\n"
        s += lab(0.8, yl, f"${v}$ : {nom}", st, "west")
    return s


# ====================================================================== barres de durées comparées
def duel(nom1, t1, val1, nom2, t2, val2, k, ecart):
    """Deux durées (t1 < t2) en barres proportionnelles (k cm par seconde) et leur écart en vert."""
    y1, y2, h, yc = 1.6, 0.4, 0.35, 1.05
    a, b = t1 * k, t2 * k
    s = f"\\filldraw[fill=otNavy!25,draw=otNavy!70,line width=0.5pt] (0,{y1}) rectangle ({f3(a)},{y1 + h});\n"
    s += f"\\filldraw[fill=otOrange!30,draw=otOrange!80!black,line width=0.5pt] (0,{y2}) rectangle ({f3(b)},{y2 + h});\n"
    s += lab(-0.1, y1 + h / 2, nom1, "leg", "east") + lab(-0.1, y2 + h / 2, nom2, "leg", "east")
    s += lab(a + 0.1, y1 + h / 2, val1, "legN", "west") + lab(b + 0.1, y2 + h / 2, val2, "legO", "west")
    s += f"\\draw[rappel] ({f3(a)},{y1}) -- ({f3(a)},{yc - 0.1});\n\\draw[rappel] ({f3(b)},{y2 + h}) -- ({f3(b)},{yc + 0.1});\n"
    s += f"\\draw[coteV] ({f3(a)},{yc}) -- ({f3(b)},{yc});\n" + lab((a + b) / 2, yc + 0.08, ecart, "legV", "south")
    return s, (a, b)


# ====================================================================== épreuve : le phare et le bateau
def phare():
    s = "\\fill[otSky!15] (-0.2,0) rectangle (6.1,-0.5);\n\\draw[otSky!70!otNavy,line width=0.8pt] (-0.2,0) -- (6.1,0);\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!60,line width=0.5pt] (-0.15,-0.3) -- (-0.05,0.1) -- (0.85,0.1) -- (0.95,-0.3) -- cycle;\n"

    def xl(y):
        return 0.08 + 0.12 * (y - 0.1) / 1.4

    def xr(y):
        return 0.72 - 0.12 * (y - 0.1) / 1.4
    s += "\\fill[white] (0.08,0.1) -- (0.72,0.1) -- (0.6,1.5) -- (0.2,1.5) -- cycle;\n"
    for ya, yb in ((0.45, 0.75), (1.0, 1.25)):
        s += f"\\fill[red!55] ({f3(xl(ya))},{ya}) -- ({f3(xr(ya))},{ya}) -- ({f3(xr(yb))},{yb}) -- ({f3(xl(yb))},{yb}) -- cycle;\n"
    s += "\\draw[otInk!75,line width=0.6pt] (0.08,0.1) -- (0.72,0.1) -- (0.6,1.5) -- (0.2,1.5) -- cycle;\n"
    s += "\\filldraw[fill=otInk!50,draw=otInk!75,line width=0.5pt] (0.12,1.5) rectangle (0.68,1.58);\n"
    s += "\\filldraw[fill=yellow!45,draw=otInk!75,line width=0.5pt] (0.24,1.58) rectangle (0.56,1.88);\n"
    s += "\\filldraw[fill=otInk!60,draw=otInk!75,line width=0.5pt] (0.18,1.88) -- (0.62,1.88) -- (0.4,2.08) -- cycle;\n"
    s += "\\draw[otInk!75,line width=0.8pt] (0.4,2.08) -- (0.4,2.45);\n"
    for r in (0.15, 0.27):
        s += arc(0.4, 2.45, r, -40, 40) + arc(0.4, 2.45, r, 140, 220)
    s += "\\filldraw[fill=otOrange!35,draw=otInk!75,line width=0.6pt] (0.62,1.28) -- (0.95,1.16) -- (0.95,1.5) -- (0.62,1.4) -- cycle;\n"
    return s


def ex_enonce():
    s = phare()
    for r in (0.25, 0.42, 0.59):
        s += arc(0.95, 1.33, r, -35, 35)
    s += lab(0.75, 2.45, "antenne radio", "legN", "west") + lab(1.68, 1.33, "corne de brume", "legO", "west")
    s += bateau(5.0, 0.0) + lab(5.0, 0.68, "bateau", "legN", "south")
    s += "\\draw[cote] (0.4,-0.8) -- (5.0,-0.8);\n" + lab(2.7, -0.88, "distance $d$", "leg", "north")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()


# x1 : la membrane de la corne met l'air en vibration
L1, A1 = 2.0, 0.1
X1 = [0.2 * i for i in range(21)]


def x1_corrige():
    s = "\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.6pt] (-1.55,-0.25) rectangle (-1.15,0.25);\n"
    s += "\\filldraw[fill=otInk!10,draw=otInk!75,line width=0.6pt] (-1.15,-0.25) -- (-0.5,-0.85) -- (-0.5,0.85) -- (-1.15,0.25) -- cycle;\n"
    s += "\\draw[otOrange!85!black,line width=1.6pt] (-1.12,-0.25) -- (-1.12,0.25);\n"
    s += "\\draw[otOrange!85!black,line width=0.7pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (-1.32,-0.62) -- (-0.92,-0.62);\n"
    s += "\\draw[rappel] (-1.12,0.36) -- (-1.12,1.12);\n" + lab(-1.12, 1.15, "membrane\\\\qui vibre", "legO", "south")
    for x in X1:
        xd = x + A1 * sin(2 * pi * x / L1)
        for j in range(6):
            s += pt(xd, -0.75 + 0.3 * j, "otNavy!80", 0.035)
    s += lab(L1 / 2, 0.95, "compression", "legN", "south") + lab(L1, -0.95, "dilatation", "legG", "north")
    s += "\\draw[fleche] (0.0,-1.6) -- (4.2,-1.6);\n" + lab(2.1, -1.68, "propagation", "leg", "north")
    s += lab(-1.55, -2.15, "chaque tranche d’air oscille sur place :\\\\seule la perturbation se propage", "legV", "north west")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


# x2 : radio et son face au vide
def x2_corrige():
    s = ""
    lignes = [("signal radio", ("antenne", "vide", "bateau"), (True, True), "il se propage dans le vide", "legV"),
              ("son de la corne", ("corne", "vide", "oreille"), (True, False), "il ne se propage pas : pas de matière", "legR"),
              ("son de la corne", ("corne", "air", "oreille"), (True, True), "il se propage dans l’air", "legV")]
    for k, (titre, noms, passe, verdict, st) in enumerate(lignes):
        y = -1.9 * k
        s += lab(0, y + 0.45, titre, "legN", "south west")
        for x, n in zip((0.85, 3.1, 5.35), noms):
            s += boite(x, y, n)
        for (xa, xb), ok in zip(((1.75, 2.2), (4.0, 4.45)), passe):
            if ok:
                s += f"\\draw[{'trajetR' if st == 'legV' else 'fleche'}] ({xa},{y}) -- ({xb},{y});\n"
            else:
                s += f"\\draw[red!75!black,line width=1.2pt] (4.08,{f3(y - 0.14)}) -- (4.36,{f3(y + 0.14)}) (4.08,{f3(y + 0.14)}) -- (4.36,{f3(y - 0.14)});\n"
        s += lab(3.1, y - 0.4, verdict, st, "north")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


# x3 : frise du temps, radio à t = 0, corne à 4,5 s
DT_X3, K_X3 = 4.5, 1.1


def x3_corrige():
    s = f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- (5.8,0);\n"
    for t in range(6):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(t * K_X3)},0) -- ({f3(t * K_X3)},-0.1);\n" + lab(t * K_X3, -0.12, f"${t}$", "legG", "north")
    s += lab(5.8, -0.12, "$t$ (s)", "leg", "north west")
    s += pt(0, 0, "otNavy", 0.09) + lab(0, 0.15, "radio\\\\reçue", "legN", "south west")
    s += pt(DT_X3 * K_X3, 0, "otOrange!85!black", 0.09) + lab(DT_X3 * K_X3, 0.15, "corne\\\\entendue", "legO", "south")
    s += f"\\draw[cote] (0,-0.75) -- ({f3(DT_X3 * K_X3)},-0.75);\n" + lab(DT_X3 * K_X3 / 2, -0.83, "$\\Delta t = 4{,}5$ s", "leg", "north")
    s += notes(0, -1.3, [("$d = v \\times \\Delta t = 340 \\times 4{,}5 = 1\\,530$ m", "legV", 0.55),
                         ("un seul trajet, du phare au bateau :\\\\on ne divise pas par $2$", "legG", 0)])
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()
POINTS["x3"] = DT_X3


# x4 : 5 périodes en 31,0 ms (1 division = 4 ms)
BASE_X4, T_X4 = 4.0, 6.2                    # ms/div ; ms
TD_X4, T0_X4 = T_X4 / BASE_X4, 0.6


def x4_corrige():
    c, nx, ny = 0.6, 10, 6
    f = sig(CORNE, TD_X4, 2.0, T0_X4)
    s = ecran(0, 0, nx, ny, c, [(f, "signal")])
    s += troncon(0, 0, ny, c, f, T0_X4, T0_X4 + TD_X4)
    s += cote_hautV(0, 0, nx, ny, c, T0_X4, T0_X4 + TD_X4, "$T$")
    s += cote_haut(0, 0, nx, ny, c, T0_X4, T0_X4 + 5 * TD_X4, "$5T = 31{,}0$ ms", dy=0.95)
    s += notes(0, -0.12, [("horizontal : $1$ division $= 4$ ms", "legG", 0.5),
                          ("$T = 31{,}0 \\div 5 = 6{,}2$ ms", "legV", 0.5),
                          ("$f = 1 \\div (6{,}2 \\times 10^{-3}) \\approx 161$ Hz", "legV", 0)])
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()
POINTS["x4"] = {"T_div": TD_X4, "base": BASE_X4, "cinq": 5 * TD_X4 * BASE_X4}


# x5 : 161 Hz sur l'axe des fréquences
FIGURES["x5_corrige"] = fig(axe_f([(161, "corne\\\\($161$ Hz)", 0)])
                            + notes(-0.1, -1.95, [("$20 < 161 < 20\\,000$ : son audible ;\\\\fréquence basse : son grave", "legV", 0)]))
POINTS["x5"] = xf(161)


# x6 : durées dans l'eau et dans l'air
def x6_corrige():
    s, (a, b) = duel("eau", 1530 / V_EAU, "$\\approx 1{,}0$ s", "air", 1530 / V_AIR, "$4{,}5$ s", 1.0, "écart : $\\approx 3{,}5$ s")
    POINTS["x6"] = {"eau": a, "air": b}
    s += notes(-0.7, 0.2, [("dans l’eau : $1\\,530 \\div 1\\,500 \\approx 1{,}0$ s", "legV", 0.5),
                           ("le son y va $1\\,500 \\div 340 \\approx 4{,}4$ fois plus vite", "legV", 0.5),
                           ("longueurs proportionnelles aux durées", "legG", 0)])
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


# x7 : niveaux sonores
NIV_X7 = [(79, "sur le pont", "legN"), (85, "seuil de danger", "legO"), (120, "seuil de douleur", "legR"), (121, "près de la corne", "legN")]


def x7_corrige():
    s = echelle_db(NIV_X7)
    s += notes(-0.6, -0.45, [("$4$ cornes : intensité $\\times 4$, soit $+6$ dB :\\\\$79 + 6 = 85$ dB", "legV", 0.9),
                             ("casque : $121 - 36 = 85$ dB :\\\\$8$ h par jour au plus", "legV", 0)])
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()
POINTS["x7"] = [v for v, _, _ in NIV_X7]


# x8 : tableau des trois mesures
MES_X8 = [(5, 31.0), (4, 24.8), (8, 49.6)]


def x8_corrige():
    lignes = [["$n$", "durée (ms)", "$T$ (ms)", "$f$ (Hz)"]]
    for n, d in MES_X8:
        lignes.append([f"${n}$", f"${fr(d)}$", f"${fr(d / n)}$", f"${round(1000 / (d / n))}$"])
    s = tableau(0, 0, [0.9, 2.0, 1.4, 1.4], lignes, verts=(2, 3))
    s += notes(0, -2.35, [("trois fois la même fréquence : $161$ Hz", "legV", 0.5),
                          ("plus de périodes mesurées : l’erreur de\\\\lecture est répartie, la mesure plus précise", "legG", 0)])
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
POINTS["x8"] = [round(1000 / (d / n)) for n, d in MES_X8]


# ====================================================================== quiz 1
def djembe():
    s = ("\\filldraw[fill=otOrange!30,draw=otInk!75,line width=0.6pt] (-0.75,1.95) .. controls (-0.7,1.4) and (-0.3,1.3) .. (-0.25,0.9) "
         ".. controls (-0.3,0.5) and (-0.55,0.2) .. (-0.55,0) -- (0.55,0) .. controls (0.55,0.2) and (0.3,0.5) .. (0.25,0.9) "
         ".. controls (0.3,1.3) and (0.7,1.4) .. (0.75,1.95) -- cycle;\n")
    s += "\\filldraw[fill=otInk!8,draw=otInk!75,line width=0.6pt] (0,1.95) ellipse (0.75 and 0.14);\n"
    return s


GRAINS = [(-0.45, 2.3), (-0.15, 2.48), (0.2, 2.28), (0.45, 2.44), (0.02, 2.66), (-0.32, 2.66)]


def a1_enonce():
    s = djembe()
    for x, y in GRAINS:
        s += f"\\fill[otOrange!70!black] ({f3(x)},{f3(y)}) circle (0.045);\n"
    s += lab(0.85, 2.47, "grains de sable", "legG", "west") + lab(0.9, 1.95, "peau tendue", "legG", "west")
    s += lab(0, -0.12, "djembé", "legN", "north")
    return fig(s)


def a1_corrige():
    s = djembe()
    s += "\\draw[otOrange!85!black,line width=0.7pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (0.95,1.75) -- (0.95,2.15);\n"
    s += lab(1.12, 1.95, "la peau vibre", "legO", "west")
    for r in (0.35, 0.55, 0.75):
        s += arc(0, 2.1, r, 55, 125)
    s += lab(-0.75, 2.95, "l’air est comprimé puis dilaté :\\\\le son se propage", "legN", "south west")
    s += lab(-0.75, -0.15, "la peau qui vibre émet le son ; le sable\\\\ne fait que révéler sa vibration", "legV", "north west")
    return fig(s)


FIGURES["a1_enonce"] = a1_enonce()
FIGURES["a1_corrige"] = a1_corrige()


# a2 : 1 km en 2,9 s
K_A2 = 1.6                                  # cm par seconde


def a2_corrige():
    tA = 1000 / V_AIR
    s = f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- (5.2,0);\n"
    for t in range(3):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(t * K_A2)},0) -- ({f3(t * K_A2)},-0.1);\n" + lab(t * K_A2, -0.12, f"${t}$", "legG", "north")
    s += lab(5.2, -0.12, "$t$ (s)", "leg", "north west")
    for t in (1, 2):
        s += pt(t * K_A2, 0, "otNavy", 0.06) + lab(t * K_A2, 0.15, f"${340 * t}$ m", "legN", "south")
    s += f"\\draw[otGreenDark,line width=0.6pt] ({f3(tA * K_A2)},0) -- ({f3(tA * K_A2)},-0.1);\n"
    s += pt(tA * K_A2, 0, "otGreenDark", 0.08) + lab(tA * K_A2, 0.15, "$1\\,000$ m", "legV", "south")
    s += lab(tA * K_A2, -0.12, "$2{,}9$", "legV", "north")
    s += lab(0, 0.65, "distance parcourue par le son", "legG", "south west")
    s += notes(0, -0.7, [("$\\Delta t = 1\\,000 \\div 340 \\approx 2{,}9$ s, soit environ $3$ s", "legV", 0)])
    POINTS["a2"] = tA
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


# a3 : écho dans une grotte
D_A3, DT_A3 = V_AIR * 0.30 / 2, 0.30
XP_A3 = 4.8


def grotte():
    s = "\\fill[otInk!12] (-0.6,0) rectangle (4.8,-0.3);\n\\draw[otInk!70,line width=0.8pt] (-0.6,0) -- (4.8,0);\n"
    s += "\\fill[otInk!22] (-0.6,2.3) rectangle (5.6,2.6);\n\\draw[otInk!60,line width=0.6pt] (-0.6,2.3) -- (4.78,2.3);\n"
    s += "\\fill[otInk!30] (4.8,-0.3) -- (4.8,0) -- (4.75,0.8) -- (4.85,1.6) -- (4.78,2.3) -- (5.6,2.3) -- (5.6,-0.3) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.7pt] (4.8,0) -- (4.75,0.8) -- (4.85,1.6) -- (4.78,2.3);\n"
    return s + bonhomme(0, 0, "otNavy", 1.0)


def a3_enonce():
    s = grotte()
    for r in (0.3, 0.45, 0.6):
        s += arc(0.15, 0.9, r, -30, 30)
    s += lab(1.0, 0.9, "écho entendu\\\\$0{,}30$ s après le cri", "legN", "west") + lab(4.62, 1.75, "paroi", "legG", "east")
    s += "\\draw[cote] (0,-0.55) -- (4.8,-0.55);\n" + lab(2.4, -0.63, "distance $d$", "leg", "north")
    return fig(s)


def a3_corrige():
    s = grotte()
    s += "\\draw[trajet] (0.35,1.45) -- (4.68,1.45);\n" + lab(2.5, 1.53, "aller : $d$", "legO", "south")
    s += "\\draw[trajetR] (4.68,0.8) -- (0.35,0.8);\n" + lab(2.5, 0.72, "retour : $d$", "legV", "north")
    s += "\\draw[coteV] (0,-0.55) -- (4.8,-0.55);\n" + lab(2.4, -0.63, "$d = 51$ m", "legV", "north")
    s += notes(-0.6, -1.15, [("$2d = 340 \\times 0{,}30 = 102$ m", "legV", 0.5),
                             ("$d = 102 \\div 2 = 51$ m", "legV", 0)])
    return fig(s)


FIGURES["a3_enonce"] = a3_enonce()
FIGURES["a3_corrige"] = a3_corrige()
POINTS["a3"] = D_A3


# a4 : ce qui vibre
FIGURES["a4_corrige"] = fig(tableau(0, 0, [2.4, 3.7], [["source", "ce qui vibre"], ["harpe", "cordes pincées"], ["flûte de Pan", "air des tubes"],
                                                        ["xylophone", "lames frappées"], ["moustique", "ailes qui battent"]], verts=(1,))
                            + notes(0, -2.95, [("chaque vibration met l’air en mouvement :\\\\le son se propage jusqu’à l’oreille", "legG", 0)]))


# a5 : le rail et l'air
D_A5, V_RAIL = 850.0, 5100.0


def rail():
    s = "\\fill[otOrange!15] (-0.3,-0.14) rectangle (6.1,0);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (-0.3,0) rectangle (6.1,0.12);\n"
    s += bonhomme(0, 0.12, "otNavy", 1.0)
    s += "\\draw[otInk!70,line width=1.0pt] (0.2,0.74) -- (0.55,0.32);\n\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.4pt] (0.45,0.15) rectangle (0.67,0.32);\n"
    s += "\\fill[otNavy] (5.0,0.25) circle (0.11);\n\\draw[otNavy,line width=1.0pt] (5.11,0.27) -- (5.7,0.3) -- (6.05,0.2) (5.7,0.3) -- (6.0,0.38) (5.3,0.28) -- (5.18,0.45);\n"
    return s


def a5_enonce():
    s = rail()
    s += lab(0, 1.2, "ouvrier", "legN", "south") + lab(5.45, 0.55, "promeneuse", "legN", "south")
    s += "\\draw[cote] (0.56,-0.45) -- (5.0,-0.45);\n" + lab(2.78, -0.53, "$850$ m", "leg", "north")
    return fig(s)


def a5_corrige():
    s, (a, b) = duel("rail", D_A5 / V_RAIL, "$\\approx 0{,}17$ s", "air", D_A5 / V_AIR, "$2{,}5$ s", 1.8, "écart : $\\approx 2{,}3$ s")
    POINTS["a5"] = {"rail": a, "air": b}
    s += notes(-0.6, 0.2, [("le son arrive d’abord par le rail :\\\\deux coups, séparés de $2{,}3$ s environ", "legV", 0.9),
                           ("longueurs proportionnelles aux durées", "legG", 0)])
    return fig(s)


FIGURES["a5_enonce"] = a5_enonce()
FIGURES["a5_corrige"] = a5_corrige()


# ====================================================================== quiz 2
# b1 : note d'harmonica (signal périodique non sinusoïdal)
TD_B1, T0_B1 = 2.5, 0.5


def b1(cor=False):
    c, nx, ny = 0.6, 10, 6
    f = sig(HARMO, TD_B1, 2.2, T0_B1)
    s = ecran(0, 0, nx, ny, c, [(f, "signal")])
    if cor:
        s += troncon(0, 0, ny, c, f, T0_B1, T0_B1 + TD_B1)
        s += cote_hautV(0, 0, nx, ny, c, T0_B1, T0_B1 + TD_B1, "$T$")
        s += notes(0, -0.12, [("le même motif revient toutes les $T$ :\\\\le signal est périodique", "legV", 0.9),
                              ("ce motif n’est pas une sinusoïde", "legG", 0)])
    else:
        s += lab(0, -0.12, "note tenue d’un harmonica", "legG", "north west")
    return fig(s)


FIGURES["b1_enonce"] = b1()
FIGURES["b1_corrige"] = b1(cor=True)


# b2 : 125 Hz, T = 8,0 ms (1 division = 4 ms)
BASE_B2, TD_B2 = 4.0, 2.0


def b2_corrige():
    c, nx, ny = 0.55, 10, 4
    s = ecran(0, 0, nx, ny, c, [(sig(SINUS, TD_B2, 1.5, 1.0), "signal")])
    s += cote_hautV(0, 0, nx, ny, c, 1.0, 1.0 + TD_B2, "$T = 8{,}0$ ms")
    s += notes(0, -0.12, [("horizontal : $1$ division $= 4$ ms", "legG", 0.5),
                          ("$T = 1 \\div 125 = 0{,}008$ s $= 8{,}0$ ms", "legV", 0.5),
                          ("en $1$ s : $125$ périodes", "legG", 0)])
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()
POINTS["b2"] = TD_B2 * BASE_B2


# b3 : 0,2 ms par division ; 4 périodes sur 8,0 divisions
BASE_B3, TD_B3, T0_B3 = 0.2, 2.0, 1.0


def b3(cor=False):
    c, nx, ny = 0.6, 10, 6
    s = ecran(0, 0, nx, ny, c, [(sig(SINUS, TD_B3, 2.2, T0_B3), "signal")])
    if cor:
        s += cote_haut(0, 0, nx, ny, c, T0_B3, T0_B3 + 4 * TD_B3, "$4T$ : $8{,}0$ divisions")
        s += notes(0, -0.12, [("horizontal : $1$ division $= 0{,}2$ ms", "legG", 0.5),
                              ("$4T = 8{,}0 \\times 0{,}2 = 1{,}6$ ms ; $T = 0{,}40$ ms", "legV", 0.5),
                              ("$f = 1 \\div (4{,}0 \\times 10^{-4}) = 2\\,500$ Hz", "legV", 0)])
    else:
        s += lab(0, -0.12, "horizontal : $1$ division $= 0{,}2$ ms", "legG", "north west")
    return fig(s)


FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(cor=True)
POINTS["b3"] = {"T_div": TD_B3, "quatre": 4 * TD_B3}


# b4 : note de tuba, 5 ms par division, 3 périodes sur 7,2 divisions
BASE_B4, TD_B4, T0_B4 = 5.0, 2.4, 0.4


def b4(cor=False):
    c, nx, ny = 0.6, 10, 6
    f = sig(TUBA, TD_B4, 2.0, T0_B4)
    s = ecran(0, 0, nx, ny, c, [(f, "signal")])
    if cor:
        s += cote_haut(0, 0, nx, ny, c, T0_B4, T0_B4 + 3 * TD_B4, "$3T$ : $7{,}2$ divisions")
        s += notes(0, -0.12, [("horizontal : $1$ division $= 5$ ms", "legG", 0.5),
                              ("durée : $7{,}2 \\times 5 = 36$ ms", "legV", 0.5),
                              ("$T = 36 \\div 3 = 12$ ms $= 0{,}012$ s", "legV", 0.5),
                              ("$f = 1 \\div 0{,}012 \\approx 83$ Hz", "legV", 0)])
    else:
        s += lab(0, -0.12, "horizontal : $1$ division $= 5$ ms", "legG", "north west")
    return fig(s)


FIGURES["b4_enonce"] = b4()
FIGURES["b4_corrige"] = b4(cor=True)
POINTS["b4"] = {"T_div": TD_B4, "trois": 3 * TD_B4}


# b5 : sons A et B, 0,25 ms par division
BASE_B5 = 0.25
B5 = {"A": (3.2, 1.0), "B": (5.0, 1.6)}    # période (div), amplitude (div)


def b5(cor=False):
    c, nx, ny = 0.5, 10, 4
    gap = 0.95 if cor else 0.45
    s = ""
    for k, nom in enumerate("AB"):
        y0 = -k * (ny * c + gap)
        Td, A = B5[nom]
        s += ecran(0, y0, nx, ny, c, [(sig(SINUS, Td, A, 0.2), "signal")])
        s += lab(nx * c + 0.15, y0 + ny * c / 2, nom, "legN", "west")
        if cor:
            n = 2 if nom == "A" else 1
            txt = "$2T$ : $6{,}4$ div" if nom == "A" else "$T$ : $5{,}0$ div"
            s += cote_hautV(0, y0, nx, ny, c, 0.2, 0.2 + n * Td, txt, dy=0.12)
    yb = -(ny * c + gap) - 0.12
    if cor:
        s += notes(0, yb, [("pour A et B : $1$ division $= 0{,}25$ ms", "legG", 0.5),
                           ("A : $T = 1{,}6 \\div 2 = 0{,}80$ ms ; $f = 1\\,250$ Hz", "legV", 0.5),
                           ("B : $T = 1{,}25$ ms ; $f = 800$ Hz", "legV", 0)])
    else:
        s += lab(0, yb, "pour A et B : $1$ division $= 0{,}25$ ms", "legG", "north west")
    return fig(s)


FIGURES["b5_enonce"] = b5()
FIGURES["b5_corrige"] = b5(cor=True)
POINTS["b5"] = {k: v[0] for k, v in B5.items()}


# ====================================================================== quiz 3
# c1 : grave et fort, aigu et faible
def c1_corrige():
    c, nx, ny = 0.45, 10, 4
    s = ""
    for k, (Td, A, txt, st) in enumerate(((5.0, 1.6, "grave,\\\\fort", "legN"), (1.25, 0.7, "aigu,\\\\faible", "legV"))):
        y0 = -k * (ny * c + 0.45)
        s += ecran(0, y0, nx, ny, c, [(sig(SINUS, Td, A), "signal")])
        s += lab(nx * c + 0.15, y0 + ny * c / 2, txt, st, "west")
    s += notes(0, -(ny * c + 0.45) - 0.12, [("même base de temps pour les deux", "legG", 0.5),
                                            ("fréquence plus grande (période plus\\\\courte) : son plus aigu", "legV", 0.9),
                                            ("l’amplitude indique la force du son", "legG", 0)])
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

# c2 : l'éolienne, 12 Hz
FIGURES["c2_corrige"] = fig(axe_f([(12, "éolienne\\\\($12$ Hz)", 0)])
                            + notes(-0.1, -1.95, [("$12$ Hz $< 20$ Hz : infrason,\\\\inaudible pour l’être humain", "legV", 0)]))
POINTS["c2"] = xf(12)


# c3 : deux aspirateurs
def c3_corrige():
    s = lab(0, 1.15, "intensité sonore", "legG", "south west")
    for y, n, L, val, st in ((0.7, "$1$ aspirateur", 1.5, "$72$ dB", "legN"), (0.0, "$2$ aspirateurs", 3.0, "$75$ dB", "legV")):
        s += f"\\filldraw[fill=otNavy!25,draw=otNavy!70,line width=0.5pt] (0,{y}) rectangle ({L},{y + 0.35});\n"
        s += lab(-0.1, y + 0.175, n, "leg", "east") + lab(L + 0.1, y + 0.175, val, st, "west")
    s += notes(-2.1, -0.25, [("intensité $\\times 2$ : niveau $+3$ dB environ", "legV", 0.5),
                             ("et non $72 \\times 2 = 144$ dB", "legG", 0)])
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

# c4 : quatre sons sur l'axe des fréquences
SOURCES_C4 = [(3, "volcan", 0), (27.5, "piano,\\\\grave", 1), (4186, "piano,\\\\aigu", 1), (1.2e5, "dauphin", 0)]
FIGURES["c4_corrige"] = fig(axe_f(SOURCES_C4)
                            + notes(-0.1, -2.45, [("$3$ Hz : infrason ; $120$ kHz : ultrason", "legV", 0.5),
                                                  ("$27{,}5$ Hz et $4\\,186$ Hz : audibles", "legV", 0)]))
POINTS["c4"] = [xf(f) for f, _, _ in SOURCES_C4]


# c5 : clarinette A, diapason B (même note), clarinette C ; 2 ms par division
BASE_C5 = 2.0
C5 = {"A": (CLAR, 1000 / 196 / BASE_C5, 1.5, "clarinette"), "B": (SINUS, 1000 / 196 / BASE_C5, 0.8, "diapason"),
      "C": (CLAR, 1000 / 294 / BASE_C5, 1.5, "clarinette")}


def c5(cor=False):
    c, nx, ny = 0.45, 10, 4
    gap = 0.95 if cor else 0.45
    s = ""
    for k, nom in enumerate("ABC"):
        y0 = -k * (ny * c + gap)
        g, Td, A, _ = C5[nom]
        s += ecran(0, y0, nx, ny, c, [(sig(g, Td, A, 0.2), "signal")])
        s += lab(nx * c + 0.15, y0 + ny * c / 2, nom, "legN", "west")
        if cor:
            n = 3 if nom == "C" else 2
            s += cote_hautV(0, y0, nx, ny, c, 0.2, 0.2 + n * Td, f"${n}T$ : $5{{,}}1$ div", dy=0.12)
    yb = -2 * (ny * c + gap) - 0.12
    if cor:
        s += notes(0, yb, [("pour les trois : $1$ division $= 2$ ms", "legG", 0.5),
                           ("A et B : $T = 5{,}1$ ms, $f \\approx 196$ Hz :\\\\même hauteur, formes différentes", "legV", 0.9),
                           ("C : $T = 3{,}4$ ms, $f \\approx 294$ Hz : plus aigu", "legV", 0)])
    else:
        s += lab(0, yb, "pour les trois : $1$ division $= 2$ ms", "legG", "north west")
    return fig(s)


FIGURES["c5_enonce"] = c5()
FIGURES["c5_corrige"] = c5(cor=True)
POINTS["c5"] = {k: v[1] for k, v in C5.items()}
