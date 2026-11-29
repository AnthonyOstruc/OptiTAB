# -*- coding: utf-8 -*-
"""Figures de la notion « Émission et perception d’un son » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- oscillogrammes calculés : sinus (diapason) ou sommes d’harmoniques (instruments), période en divisions =
  T / base de temps ; les lectures utiles sont écrites dans les énoncés (pas de mesure à la règle sur téléphone) ;
- modèle de l’air : colonnes de particules déplacées de a·sin(2πx/L) → compressions et dilatations ;
- échelles de fréquences logarithmiques signalées comme telles ; échelle des niveaux en dB proportionnelle ;
- distances et durées des schémas (sonar, chauve-souris, orage, concert) cohérentes avec v = d / Δt ;
- les schémas d’énoncé ne portent jamais la réponse. verif_511.py relit ces données.
"""
from math import exp, log10, pi, sin

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legP/.style={leg,text=violet!75!black},
  legO/.style={leg,text=otOrange!80!black},
  grilleE/.style={otInk!14,line width=0.35pt},
  axeE/.style={otInk!35,line width=0.5pt},
  cadreE/.style={otInk!60,line width=0.7pt},
  signal/.style={otNavy,line width=1.2pt},
  signal2/.style={otOrange!85!black,line width=1.2pt},
  signal3/.style={otInk!45,line width=0.9pt,dash pattern=on 3pt off 2pt},
  cote/.style={otInk!75,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  rappel/.style={otMuted,line width=0.45pt,dash pattern=on 1.5pt off 1.5pt},
  onde/.style={otNavy!70,line width=0.8pt},
  trajet/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  trajetR/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  fleche/.style={otInk!75,line width=1.0pt,-{Stealth[length=2.4mm]}},
  boite/.style={draw=otNavy!70,line width=0.7pt,fill=otNavy!5,rounded corners=6pt,minimum width=2.0cm,minimum height=0.75cm,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=center},
}
"""

FIGURES = {}
V_AIR = 340.0        # m/s
V_EAU = 1500.0       # m/s


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def pt(x, y, col="otInk", r=0.05):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def bonhomme(x, y, col="otNavy", h=1.0):
    return (f"\\fill[{col}] ({x:.2f},{y + 0.9 * h:.2f}) circle ({0.1 * h:.2f});\n"
            f"\\draw[{col},line width=1.0pt] ({x:.2f},{y + 0.8 * h:.2f}) -- ({x:.2f},{y + 0.38 * h:.2f}) "
            f"({x - 0.14 * h:.2f},{y:.2f}) -- ({x:.2f},{y + 0.38 * h:.2f}) -- ({x + 0.14 * h:.2f},{y:.2f}) "
            f"({x - 0.2 * h:.2f},{y + 0.62 * h:.2f}) -- ({x + 0.2 * h:.2f},{y + 0.62 * h:.2f});\n")


# ====================================================================== oscillogrammes
def forme(nom):
    """Signal de période 1 (variable de phase u en périodes), amplitude crête voisine de 1."""
    if nom == "sinus":
        return lambda u: sin(2 * pi * u)
    if nom == "flute":
        return lambda u: (sin(2 * pi * u) + 0.25 * sin(4 * pi * u + 0.6)) / 1.12
    if nom == "violon":
        return lambda u: (sin(2 * pi * u) + 0.5 * sin(4 * pi * u) + 0.33 * sin(6 * pi * u) + 0.25 * sin(8 * pi * u)) / 1.6
    raise ValueError(nom)


def ecran(x0, y0, nx, ny, c, courbes, cadre=True):
    """Écran de nx × ny divisions de c cm, coin bas-gauche (x0, y0). courbes : [(f(t_div) en div, style)]."""
    s = ""
    for i in range(1, nx):
        s += f"\\draw[grilleE] ({x0 + i * c:.3f},{y0:.3f}) -- ({x0 + i * c:.3f},{y0 + ny * c:.3f});\n"
    for j in range(1, ny):
        s += f"\\draw[grilleE] ({x0:.3f},{y0 + j * c:.3f}) -- ({x0 + nx * c:.3f},{y0 + j * c:.3f});\n"
    s += f"\\draw[axeE] ({x0:.3f},{y0 + ny * c / 2:.3f}) -- ({x0 + nx * c:.3f},{y0 + ny * c / 2:.3f});\n"
    for f, st in courbes:
        n = 40 * nx
        pts = []
        for k in range(n + 1):
            t = nx * k / n
            pts.append(f"({x0 + t * c:.3f},{y0 + ny * c / 2 + f(t) * c:.3f})")
        s += f"\\draw[{st}] plot coordinates {{" + " ".join(pts) + "};\n"
    if cadre:
        s += f"\\draw[cadreE] ({x0:.3f},{y0:.3f}) rectangle ({x0 + nx * c:.3f},{y0 + ny * c:.3f});\n"
    return s


def periodique(nom, T_div, A_div, t0=0.0):
    g = forme(nom)
    return lambda t: A_div * g((t - t0) / T_div)


def cote_haut(x0, y0, nx, ny, c, t1, t2, texte, dy=0.3):
    """Double flèche au-dessus de l’écran entre les abscisses t1 et t2 (en div), rappels pointillés."""
    yh = y0 + ny * c + dy
    s = f"\\draw[rappel] ({x0 + t1 * c:.3f},{y0 + ny * c / 2:.3f}) -- ({x0 + t1 * c:.3f},{yh:.3f});\n"
    s += f"\\draw[rappel] ({x0 + t2 * c:.3f},{y0 + ny * c / 2:.3f}) -- ({x0 + t2 * c:.3f},{yh:.3f});\n"
    s += f"\\draw[cote] ({x0 + t1 * c:.3f},{yh:.3f}) -- ({x0 + t2 * c:.3f},{yh:.3f});\n"
    s += lab(x0 + (t1 + t2) / 2 * c, yh + 0.08, texte, "leg", "south")
    return s


# ====================================================================== cours : émission par un haut-parleur
L_MOTIF, A_MOTIF = 2.4, 0.11
X_COL = [0.25 * i for i in range(25)]


def emission_cours():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!75,line width=0.6pt] (-1.75,-0.3) rectangle (-1.3,0.3);\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.6pt] (-1.3,-0.3) -- (-0.75,-0.9) -- (-0.75,0.9) -- (-1.3,0.3) -- cycle;\n"
    s += "\\draw[otOrange!85!black,line width=1.6pt] (-0.72,-0.9) -- (-0.72,0.9);\n"
    s += "\\draw[otOrange!85!black,line width=0.7pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (-0.95,1.15) -- (-0.5,1.15);\n"
    s += lab(-1.0, 1.35, "membrane\\\\qui vibre", "legO", "south")
    for x in X_COL:
        xd = x + A_MOTIF * sin(2 * pi * x / L_MOTIF)
        for j in range(6):
            s += pt(xd, -0.8 + 0.32 * j, "otNavy!80", 0.035)
    for k, xc in enumerate((L_MOTIF / 2, 3 * L_MOTIF / 2)):
        s += lab(xc, 1.0, "compression", "legN", "south")
    for xd_ in (L_MOTIF, 2 * L_MOTIF):
        s += lab(xd_, -1.0, "dilatation", "legG", "north")
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}] (0.2,-1.65) -- (5.9,-1.65);\n"
    s += lab(3.05, -1.72, "sens de propagation du son", "leg", "north")
    return s + "\\end{tikzpicture}"


FIGURES["c_emission"] = emission_cours()


# ====================================================================== cours : période d’un signal
BASE_C, T_C_DIV = 0.5, 4.0                 # ms par division ; période en divisions
T_C = BASE_C * T_C_DIV                     # ms
F_C = 1000 / T_C                           # Hz


def oscillo_cours():
    c, nx, ny = 0.75, 10, 6
    s = "\\begin{tikzpicture}\n"
    s += ecran(0, 0, nx, ny, c, [(periodique("flute", T_C_DIV, 2.0, 1.0), "signal")])
    s += cote_haut(0, 0, nx, ny, c, 1.0, 5.0, "$T$")
    s += cote_haut(0, 0, nx, ny, c, 1.0, 9.0, "$2T$ : $8$ divisions", dy=0.95)
    s += lab(0, -0.12, f"horizontal : $1$ division $= {fr(BASE_C)}$ ms", "legG", "north west")
    s += lab(0, -0.6, f"$2T = 8 \\times {fr(BASE_C)} = {fr(2 * T_C)}$ ms, donc $T = {fr(T_C)}$ ms", "legN", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_oscillo"] = oscillo_cours()


# ====================================================================== cours : hauteur et timbre
BASE_HT = 0.5                               # ms par division


def hauteur_timbre():
    c, nx, ny = 0.45, 10, 4
    s = "\\begin{tikzpicture}\n"
    lignes = [("sinus", 440, "(a) diapason\\\\$440$ Hz"), ("flute", 440, "(b) flûte\\\\$440$ Hz"), ("flute", 880, "(c) flûte\\\\$880$ Hz")]
    for k, (nom, f, txt) in enumerate(lignes):
        y0 = -k * (ny * c + 0.45)
        T_div = 1000 / f / BASE_HT
        s += ecran(0, y0, nx, ny, c, [(periodique(nom, T_div, 1.5), "signal")])
        s += lab(nx * c + 0.2, y0 + ny * c / 2, txt, "legN", "west")
    s += lab(0, -2 * (ny * c + 0.45) - 0.12, f"même base de temps : $1$ division $= {fr(BASE_HT)}$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_hauteur_timbre"] = hauteur_timbre()


# ====================================================================== échelle des fréquences (logarithmique)
K_DEC = 1.0                                 # cm par facteur 10


def xf(f):
    return K_DEC * log10(f)


GRAD_F = [(1, "$1$"), (10, "$10$")] + [(10 ** k, f"$10^{k}$") for k in range(2, 8)]


def axe_frequences(sources, bandes=True):
    s = "\\begin{tikzpicture}\n"
    x20, x20k, xmax = xf(20), xf(2e4), xf(1e7)
    if bandes:
        s += f"\\fill[otSky!25] (0,0) rectangle ({x20:.3f},0.45);\n\\fill[green!18] ({x20:.3f},0) rectangle ({x20k:.3f},0.45);\n\\fill[otOrange!22] ({x20k:.3f},0) rectangle ({xmax:.3f},0.45);\n"
        s += lab(x20 - 0.1, 0.5, "infrasons", "legB", "south east")
        s += lab((x20 + x20k) / 2, 0.5, "sons audibles", "legV", "south")
        s += lab((x20k + xmax) / 2, 0.5, "ultrasons", "legO", "south")
        for xx, t in ((x20, "$20$ Hz"), (x20k, "$20$ kHz")):
            s += f"\\draw[otInk!80,line width=1.0pt] ({xx:.3f},-0.05) -- ({xx:.3f},0.5);\n"
            s += lab(xx, 1.0, t, "leg", "south")
            s += f"\\draw[rappel] ({xx:.3f},0.5) -- ({xx:.3f},1.0);\n"
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({xmax + 0.35:.3f},0);\n"
    for f, t in GRAD_F:
        s += f"\\draw[otInk!70,line width=0.6pt] ({xf(f):.3f},0) -- ({xf(f):.3f},-0.1);\n" + lab(xf(f), -0.12, t, "legG", "north")
    s += lab(xmax + 0.4, 0, "$f$ (Hz)", "leg", "west")
    for k, (f, nom, rang) in enumerate(sources):
        y = -0.95 - 0.5 * rang
        s += f"\\draw[otInk!45,line width=0.4pt] ({xf(f):.3f},-0.5) -- ({xf(f):.3f},{y + 0.1:.3f});\n" + pt(xf(f), 0, "otInk", 0.06)
        s += lab(xf(f), y + 0.08, nom, "legN", "north")
    s += lab(-0.1, -2.2, "échelle non proportionnelle :\\\\chaque graduation multiplie la fréquence par $10$", "legG", "north west")
    return s + "\\end{tikzpicture}"


SOURCES_C = [(15, "éléphant", 0), (200, "voix", 1), (3000, "sifflet", 0), (5e4, "chauve-souris", 1), (3e6, "échographie", 0)]
FIGURES["c_domaines"] = axe_frequences(SOURCES_C)


# ====================================================================== échelle des niveaux d’intensité sonore
K_DB = 0.045                                 # cm par décibel


def echelle_db(exemples, zones=True, titre="niveau (dB)"):
    s = "\\begin{tikzpicture}\n"
    H = 140 * K_DB
    if zones:
        s += f"\\fill[green!20] (0,0) rectangle (0.5,{85 * K_DB:.3f});\n\\fill[otOrange!30] (0,{85 * K_DB:.3f}) rectangle (0.5,{120 * K_DB:.3f});\n\\fill[red!25] (0,{120 * K_DB:.3f}) rectangle (0.5,{H:.3f});\n"
        s += lab(-0.75, 42 * K_DB, "sans danger", "legV", "east") + lab(-0.75, 102 * K_DB, "dangereux\\\\selon la durée", "legO", "east")
        s += lab(-0.75, 131 * K_DB, "douleur", "legR", "east")
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0) rectangle (0.5,{H:.3f});\n"
    for v in range(0, 141, 20):
        s += f"\\draw[otInk!70,line width=0.5pt] (0,{v * K_DB:.3f}) -- (-0.1,{v * K_DB:.3f});\n" + lab(-0.12, v * K_DB, f"${v}$", "legG", "east")
    s += lab(0.25, H + 0.1, titre, "leg", "south")
    yl = -1.0
    for v, nom in sorted(exemples):
        yl = max(v * K_DB, yl + 0.36)
        s += f"\\draw[otInk!60,line width=0.5pt] (0.5,{v * K_DB:.3f}) -- (0.62,{v * K_DB:.3f}) -- (0.75,{yl:.3f});\n"
        s += lab(0.8, yl, f"${v}$ : {nom}", "leg", "west")
    return s + "\\end{tikzpicture}"


NIV_C = [(0, "seuil d’audibilité"), (30, "chuchotement"), (60, "conversation"), (85, "seuil de danger"),
         (100, "concert, baladeur à fond"), (120, "seuil de douleur"), (135, "avion, à $50$ m")]
FIGURES["c_niveaux"] = echelle_db(NIV_C)


# ====================================================================== exercice 1 : réveil sous la cloche à vide
def cloche(x, air=True, ondes=False, titre=""):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - 1.3:.2f},0) rectangle ({x + 1.3:.2f},0.15);\n"
    s += f"\\filldraw[fill={'otSky!10' if air else 'white'},draw=otInk!70,line width=0.7pt] ({x - 1.0:.2f},0.15) -- ({x - 1.0:.2f},1.3) arc[start angle=180,end angle=0,radius=1.0] -- ({x + 1.0:.2f},0.15);\n"
    s += f"\\filldraw[fill=otOrange!20,draw=otInk!75,line width=0.6pt] ({x:.2f},0.75) circle (0.32);\n"
    s += f"\\draw[otInk!75,line width=0.6pt] ({x - 0.2:.2f},0.5) -- ({x - 0.3:.2f},0.2) ({x + 0.2:.2f},0.5) -- ({x + 0.3:.2f},0.2);\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75] ({x - 0.22:.2f},1.12) circle (0.1) ({x + 0.22:.2f},1.12) circle (0.1);\n"
    s += f"\\draw[otInk!75,line width=0.6pt] ({x:.2f},0.75) -- ({x + 0.12:.2f},0.95) ({x:.2f},0.75) -- ({x - 0.1:.2f},0.6);\n"
    if ondes:
        for r in (0.5, 0.65, 0.8):
            s += f"\\draw[onde] ({x + r:.2f},0.75) arc[start angle=0,end angle=50,radius={r:.2f}];\n"
            s += f"\\draw[onde] ({x - r:.2f},0.75) arc[start angle=180,end angle=130,radius={r:.2f}];\n"
    if titre:
        s += lab(x, -0.15, titre, "legN", "north")
    return s


def ex1_enonce():
    s = "\\begin{tikzpicture}\n" + cloche(0, ondes=False)
    s += "\\draw[otInk!60,line width=1.2pt] (0.9,0.07) -- (2.2,0.07) -- (2.2,-0.6);\n"
    s += "\\filldraw[fill=otNavy!10,draw=otNavy!70,line width=0.6pt,rounded corners=3pt] (1.5,-1.4) rectangle (2.9,-0.6);\n"
    s += lab(2.2, -1.0, "pompe", "legN", "center")
    s += lab(-1.4, 1.6, "cloche\\\\en verre", "legG", "east") + lab(0, 2.45, "réveil qui sonne", "leg", "south")
    return s + "\\end{tikzpicture}"


def ex1_corrige():
    s = "\\begin{tikzpicture}\n" + cloche(0, air=True, ondes=True, titre="avec de l’air :\\\\on entend la sonnerie")
    s += cloche(3.6, air=False, ondes=False, titre="sans air :\\\\on ne l’entend plus")
    s += lab(3.6, 2.45, "le marteau vibre toujours", "legG", "south")
    return s + "\\end{tikzpicture}"


def chaine_son():
    s = "\\begin{tikzpicture}\n"
    rangs = [("réveil", "air", "oreille", "le son passe", "legV"),
             ("réveil", "vide", "oreille", "le son ne passe pas", "legR"),
             ("astronaute A", "casques\\\\en contact", "astronaute B", "le son passe\\\\par les solides", "legV")]
    for k, (a, m, b, txt, st) in enumerate(rangs):
        y = -1.25 * k
        s += f"\\node[boite] (a{k}) at (0,{y:.2f}) {{{a}}};\n\\node[boite,fill=otSky!12] (m{k}) at (2.7,{y:.2f}) {{{m}}};\n\\node[boite] (b{k}) at (5.4,{y:.2f}) {{{b}}};\n"
        s += f"\\draw[fleche] (a{k}) -- (m{k});\n\\draw[fleche] (m{k}) -- (b{k});\n"
        s += lab(2.7, y - 0.45, txt, st, "north")
    s += lab(0, 0.55, "émetteur", "legG", "south") + lab(2.7, 0.55, "milieu", "legG", "south") + lab(5.4, 0.55, "récepteur", "legG", "south")
    return s + "\\end{tikzpicture}"


FIGURES["en1_cloche"] = ex1_enonce()
FIGURES["ex1_cor"] = ex1_corrige()
FIGURES["ex1_cor2"] = chaine_son()


# ====================================================================== exercice 2 : diapason et oscilloscope
F2, BASE2, SENS2, A2_DIV = 440, 0.5, 0.5, 3.0     # Hz ; ms/div ; V/div ; div
T2_DIV = 1000 / F2 / BASE2
T0_2 = 0.3


def ex2(cor=False, double=False):
    c, nx, ny = 0.7, 10, 8
    s = "\\begin{tikzpicture}\n"
    courbes = [(periodique("sinus", T2_DIV, A2_DIV, T0_2), "signal")]
    if double:
        courbes = [(periodique("sinus", T2_DIV, A2_DIV, T0_2), "signal3"), (periodique("sinus", T2_DIV / 2, A2_DIV, T0_2), "signal2")]
    s += ecran(0, 0, nx, ny, c, courbes)
    if cor:
        s += cote_haut(0, 0, nx, ny, c, T0_2, T0_2 + 2 * T2_DIV, f"$2T$ : ${fr(2 * T2_DIV)}$ divisions")
        s += f"\\draw[cote] ({nx * c + 0.3:.3f},{ny * c / 2:.3f}) -- ({nx * c + 0.3:.3f},{ny * c / 2 + A2_DIV * c:.3f});\n"
        s += lab(nx * c + 0.4, ny * c / 2 + A2_DIV * c / 2, "amplitude\\\\$3$ div", "leg", "west")
    if double:
        s += lab(0, -0.6, "pointillés : $440$ Hz ; orange : $880$ Hz,\\\\période deux fois plus courte", "legO", "north west")
    s += lab(0, -0.12, f"horizontal : $1$ div $= {fr(BASE2)}$ ms ; vertical : $1$ div $= {fr(SENS2)}$ V", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en2_diapason"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)
FIGURES["ex2_cor2"] = ex2(double=True)


# ====================================================================== exercice 3 : domaines de fréquences
SOURCES3 = [(5, "séisme", 0), (440, "diapason", 0), (2.5e4, "sifflet à chien", 1), (2e6, "échographie", 0)]
FIGURES["en3_domaines"] = axe_frequences(SOURCES3, bandes=False)
FIGURES["ex3_cor"] = axe_frequences(SOURCES3, bandes=True)


def ouie_age():
    s = "\\begin{tikzpicture}\n"
    x20, x20k, x16k = xf(20), xf(2e4), xf(1.6e4)
    for k, (fmax, txt) in enumerate([(2e4, "adolescent"), (1.2e4, "personne de $70$ ans")]):
        y = -0.7 * k
        s += f"\\fill[green!20] ({x20:.3f},{y:.3f}) rectangle ({xf(fmax):.3f},{y + 0.4:.3f});\n"
        s += f"\\draw[otInk!60,line width=0.5pt] ({x20:.3f},{y:.3f}) rectangle ({xf(fmax):.3f},{y + 0.4:.3f});\n"
        s += lab(x20 - 0.1, y + 0.2, txt, "leg", "east") + lab(xf(fmax) - 0.08, y + 0.2, f"jusqu’à ${fmax / 1000:.0f}$ kHz", "legV", "east")
    s += f"\\draw[otOrange!85!black,line width=1.2pt] ({xf(2.5e4):.3f},-0.85) -- ({xf(2.5e4):.3f},0.55);\n"
    s += lab(xf(2.5e4), 0.6, "sifflet à chien", "legO", "south")
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,-1.0) -- ({xf(1e5) + 0.3:.3f},-1.0);\n"
    for f, t in GRAD_F[:6]:
        s += f"\\draw[otInk!70,line width=0.6pt] ({xf(f):.3f},-1.0) -- ({xf(f):.3f},-1.1);\n" + lab(xf(f), -1.12, t, "legG", "north")
    s += lab(xf(1e5) + 0.4, -1.0, "$f$ (Hz)", "leg", "west")
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor2"] = ouie_age()


# ====================================================================== exercice 4 : mesurer la vitesse du son
D4, DT4 = 1.02, 3.0e-3                     # m ; s
V4 = D4 / DT4
T_A4, T_B4 = 1.0, 1.0 + DT4 * 1000          # ms


def salve(t0, A, f_khz=1.5, tau=1.2):
    return lambda t: 0.0 if t < t0 else A * exp(-(t - t0) / tau) * sin(2 * pi * f_khz * (t - t0))


def ex4(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 0.25                                 # m par cm pour le montage
    s += "\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.6pt] (-1.65,0.2) rectangle (-1.1,0.35) (-1.65,0.4) rectangle (-1.1,0.55);\n"
    s += lab(-1.37, 0.6, "claquoir", "legO", "south")
    xa, xb = 0.3, 0.3 + D4 / k
    for x, nom in ((xa, "A"), (xb, "B")):
        s += f"\\filldraw[fill=otInk!60,draw=otInk!80] ({x - 0.08:.3f},0.3) rectangle ({x + 0.08:.3f},0.5);\n"
        s += f"\\draw[otInk!80,line width=0.7pt] ({x:.3f},0.3) -- ({x:.3f},-0.2) -- ({5.6:.3f},-0.2);\n" if nom == "A" else f"\\draw[otInk!80,line width=0.7pt] ({x:.3f},0.3) -- ({x:.3f},-0.05) -- ({5.6:.3f},-0.05);\n"
        s += lab(x, 0.55, f"micro {nom}", "leg", "south")
    s += "\\filldraw[fill=otNavy!10,draw=otNavy!70,line width=0.6pt,rounded corners=3pt] (5.6,-0.45) rectangle (7.3,0.2);\n" + lab(6.45, -0.125, "interface", "legN", "center")
    s += f"\\draw[cote] ({xa:.3f},1.25) -- ({xb:.3f},1.25);\n" + lab((xa + xb) / 2, 1.33, f"$d = {fr(D4, 2)}$ m", "leg", "south")
    c, nx, ny = 0.6, 10, 3
    for j, (t0, A, nom) in enumerate(((T_A4, 1.2, "A"), (T_B4, 0.85, "B"))):
        y0 = -1.4 - j * (ny * c + 0.3) - ny * c
        s += ecran(0, y0, nx, ny, c, [(salve(t0, A), "signal")])
        s += lab(nx * c + 0.15, y0 + ny * c / 2, f"micro {nom}", "legN", "west")
    ybas = -1.4 - 2 * (ny * c) - 0.3
    if cor:
        s += f"\\draw[rappel] ({T_A4 * c:.3f},{ybas:.3f}) -- ({T_A4 * c:.3f},-1.4);\n\\draw[rappel] ({T_B4 * c:.3f},{ybas:.3f}) -- ({T_B4 * c:.3f},-1.4);\n"
        s += f"\\draw[cote] ({T_A4 * c:.3f},{ybas - 0.25:.3f}) -- ({T_B4 * c:.3f},{ybas - 0.25:.3f});\n"
        s += lab((T_A4 + T_B4) / 2 * c, ybas - 0.33, f"$\\Delta t = {fr(DT4 * 1000)}$ ms", "leg", "north")
        s += lab(0, ybas - 0.95, "horizontal : $1$ div $= 1$ ms", "legG", "north west")
    else:
        s += lab(0, ybas - 0.12, "horizontal : $1$ div $= 1$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en4_vitesse"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : l’orage
DT5 = 6.0                                    # s
D5 = V_AIR * DT5                             # m


def eclair(x, y):
    return (f"\\filldraw[fill=otInk!15,draw=otInk!55,line width=0.6pt] ({x - 0.9:.2f},{y:.2f}) .. controls ({x - 1.1:.2f},{y + 0.5:.2f}) and ({x - 0.4:.2f},{y + 0.7:.2f}) .. "
            f"({x - 0.1:.2f},{y + 0.55:.2f}) .. controls ({x + 0.2:.2f},{y + 0.9:.2f}) and ({x + 0.9:.2f},{y + 0.7:.2f}) .. ({x + 0.85:.2f},{y + 0.3:.2f}) .. controls ({x + 1.1:.2f},{y:.2f}) and ({x + 0.6:.2f},{y - 0.15:.2f}) .. ({x + 0.4:.2f},{y - 0.05:.2f}) -- cycle;\n"
            f"\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] ({x:.2f},{y - 0.05:.2f}) -- ({x - 0.25:.2f},{y - 0.8:.2f}) -- ({x - 0.05:.2f},{y - 0.75:.2f}) -- ({x - 0.3:.2f},{y - 1.5:.2f}) -- ({x + 0.2:.2f},{y - 0.6:.2f}) -- ({x:.2f},{y - 0.65:.2f}) -- ({x + 0.2:.2f},{y - 0.05:.2f}) -- cycle;\n")


def ex5_enonce():
    s = "\\begin{tikzpicture}\n" + eclair(0.2, 1.6)
    s += "\\draw[otInk!70,line width=0.8pt] (-1.0,0) -- (6.4,0);\n" + bonhomme(5.6, 0, "otNavy", 1.0)
    s += "\\draw[cote] (0.0,-0.35) -- (5.6,-0.35);\n" + lab(2.8, -0.43, "distance $d$ inconnue", "leg", "north")
    s += lab(3.2, 1.6, "éclair vu, puis tonnerre\\\\entendu $6{,}0$ s plus tard", "legN", "west") if False else lab(2.4, 2.05, "éclair vu, puis tonnerre\\\\entendu $6{,}0$ s plus tard", "legN", "west")
    return s + "\\end{tikzpicture}"


def frise5():
    s = "\\begin{tikzpicture}\n"
    k = 0.95                                  # cm par seconde
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({7 * k + 0.3:.2f},0);\n"
    for t in range(0, 8):
        s += f"\\draw[otInk!70,line width=0.5pt] ({t * k:.2f},0) -- ({t * k:.2f},-0.1);\n" + lab(t * k, -0.12, f"${t}$", "legG", "north")
    s += lab(7 * k + 0.3, -0.12, "$t$ (s)", "leg", "north west")
    s += pt(0, 0, "otOrange!85!black", 0.09) + lab(0, 0.15, "éclair vu\\\\(lumière : $7$ µs)", "legO", "south")
    s += pt(DT5 * k, 0, "otNavy", 0.09) + lab(DT5 * k, 0.15, "tonnerre\\\\entendu", "legN", "south")
    s += lab(0, -0.75, f"distance parcourue par le son : $d = {fr(V_AIR, 0)} \\times {fr(DT5)} \\approx {fr(D5 / 1000)}$ km", "legN", "north west")
    return s + "\\end{tikzpicture}"


DT5B = 3.0


def approche5():
    s = "\\begin{tikzpicture}\n"
    k = 1.2                                   # cm par km
    for j, (dt, h) in enumerate(((DT5, "$t$"), (DT5B, "$t + 10$ min"))):
        y = -0.8 * j
        d = V_AIR * dt / 1000
        s += f"\\fill[otNavy!25] (0,{y:.2f}) rectangle ({d * k:.3f},{y + 0.4:.2f});\n\\draw[otNavy!70,line width=0.5pt] (0,{y:.2f}) rectangle ({d * k:.3f},{y + 0.4:.2f});\n"
        s += lab(-0.1, y + 0.2, f"à {h}", "leg", "east") + lab(d * k + 0.1, y + 0.2, f"${fr(dt)}$ s : ${fr(d)}$ km", "leg", "west")
    s += lab(-1.3, -1.25, "le retard diminue : l’orage se rapproche", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en5_orage"] = ex5_enonce()
FIGURES["ex5_cor"] = frise5()
FIGURES["ex5_cor2"] = approche5()


# ====================================================================== exercice 6 : hauteur et timbre
BASE6 = 1.0                                   # ms par division
F6 = {"A": 392, "B": 392, "C": 784}
FORME6 = {"A": "flute", "B": "violon", "C": "flute"}


def ex6(cor=False):
    c, nx, ny = 0.45, 10, 4
    s = "\\begin{tikzpicture}\n"
    for k, nom in enumerate("ABC"):
        y0 = -k * (ny * c + (0.95 if cor else 0.45))
        T_div = 1000 / F6[nom] / BASE6
        s += ecran(0, y0, nx, ny, c, [(periodique(FORME6[nom], T_div, 1.5, 0.2), "signal")])
        s += lab(nx * c + 0.2, y0 + ny * c / 2, f"signal {nom}", "legN", "west")
        if cor:
            n = 3 if nom != "C" else 6
            s += cote_haut(0, y0, nx, ny, c, 0.2, 0.2 + n * T_div, f"${n}T$ : ${fr(n * T_div)}$ div", dy=0.12)
    yb = -2 * (ny * c + (0.95 if cor else 0.45)) - 0.12
    s += lab(0, yb, f"pour les trois signaux : $1$ division $= {fr(BASE6, 0)}$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en6_signaux"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


def timbres6():
    c, nx, ny = 0.7, 6, 4
    T_div = 1000 / F6["A"] / BASE6
    s = "\\begin{tikzpicture}\n"
    s += ecran(0, 0, nx, ny, c, [(periodique("flute", T_div, 1.5, 0.2), "signal"), (periodique("violon", T_div, 1.5, 0.2), "signal2")])
    s += cote_haut(0, 0, nx, ny, c, 0.2, 0.2 + T_div, "même période $T$")
    s += lab(0, -0.12, "bleu : A (flûte) ; orange : B (violon)\\\\même période, formes différentes", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex6_cor2"] = timbres6()


# ====================================================================== exercice 7 : niveau sonore et protection auditive
NIV7 = [(40, "bibliothèque"), (70, "rue animée"), (80, "cantine bruyante"), (91, "tondeuse à gazon"), (106, "concert"), (120, "sirène, de près")]
FIGURES["en7_niveaux"] = echelle_db(NIV7, zones=False)
FIGURES["ex7_cor"] = echelle_db(NIV7, zones=True)
DUREES7 = [(85, 8 * 60), (88, 4 * 60), (91, 2 * 60), (94, 60), (97, 30), (100, 15)]   # dB ; minutes


def durees7():
    s = "\\begin{tikzpicture}\n"
    k = 0.0105                                # cm par minute
    for j, (L, dmin) in enumerate(DUREES7):
        y = -0.55 * j
        s += f"\\fill[otOrange!35] (0,{y:.2f}) rectangle ({dmin * k:.3f},{y + 0.38:.2f});\n\\draw[otOrange!80!black,line width=0.5pt] (0,{y:.2f}) rectangle ({dmin * k:.3f},{y + 0.38:.2f});\n"
        s += lab(-0.1, y + 0.19, f"${L}$ dB", "leg", "east")
        txt = f"${dmin // 60}$ h" if dmin >= 60 else f"${dmin}$ min"
        s += lab(dmin * k + 0.1, y + 0.19, txt, "leg", "west")
    s += lab(-1.2, -3.5, "durée maximale d’exposition par jour :\\\\divisée par $2$ chaque fois que le niveau gagne $3$ dB", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor2"] = durees7()


# ====================================================================== exercice 8 : sonar
PROF8, DT_ECHO8, DT_BANC8 = 300.0, 0.40, 0.12        # m ; s ; s
K8 = 75.0                                              # m par cm (scène)


def bateau(x, y):
    return (f"\\filldraw[fill=otNavy!25,draw=otInk!75,line width=0.6pt] ({x - 1.0:.2f},{y + 0.25:.2f}) -- ({x + 1.0:.2f},{y + 0.25:.2f}) -- ({x + 0.7:.2f},{y - 0.15:.2f}) -- ({x - 0.75:.2f},{y - 0.15:.2f}) -- cycle;\n"
            f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({x - 0.4:.2f},{y + 0.25:.2f}) rectangle ({x + 0.3:.2f},{y + 0.6:.2f});\n"
            f"\\filldraw[fill=otInk!60] ({x:.2f},{y - 0.15:.2f}) rectangle ({x + 0.16:.2f},{y - 0.25:.2f});\n")


def poissons(x, y):
    s = ""
    for dx, dy in ((0, 0), (0.35, 0.12), (0.2, -0.15), (-0.3, 0.1), (0.55, -0.05)):
        s += f"\\filldraw[fill=otInk!30,draw=otInk!60,line width=0.4pt] ({x + dx:.2f},{y + dy:.2f}) ellipse (0.12 and 0.05);\n"
    return s


def scene8(trajets=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!12] (-2.6,0) rectangle (4.6,-4.0);\n\\draw[otSky!70!otNavy,line width=0.8pt] (-2.6,0) -- (4.6,0);\n"
    s += "\\fill[otOrange!25] (-2.6,-4.0) rectangle (4.6,-4.35);\n\\draw[otOrange!70!black,line width=0.8pt] (-2.6,-4.0) -- (4.6,-4.0);\n"
    s += bateau(0, 0.0) + poissons(2.6, -PROF8 * DT_BANC8 / DT_ECHO8 / K8)
    s += lab(3.4, -0.65, "banc\\\\de poissons", "legG", "north") if False else lab(2.75, -1.5, "banc de poissons", "legG", "north")
    s += lab(-2.5, -4.45, "fond marin", "legO", "north west")
    if trajets:
        yb = -PROF8 / K8
        s += f"\\draw[trajet] (-0.1,-0.25) -- (-0.1,{yb + 0.05:.3f});\n\\draw[trajetR] (0.25,{yb + 0.05:.3f}) -- (0.25,-0.3);\n"
        s += lab(-0.2, yb / 2, "aller", "legO", "east") + lab(0.35, yb / 2, "retour", "legV", "west")
        s += f"\\draw[cote] (-1.6,0) -- (-1.6,{yb:.3f});\n" + lab(-1.7, yb / 2, f"$d = {PROF8:.0f}$ m", "leg", "east")
    else:
        s += "\\draw[onde] (-0.35,-0.45) arc[start angle=200,end angle=340,radius=0.45];\n\\draw[onde] (-0.55,-0.6) arc[start angle=200,end angle=340,radius=0.7];\n"
        s += lab(-1.0, -0.8, "ultrasons", "legN", "east")
    return s + "\\end{tikzpicture}"


def impulsion(t0, A, w=0.012):
    return lambda t: A * exp(-((t - t0) / w) ** 2) * sin(2 * pi * (t - t0) / 0.006)


def graphe8(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 14.0                                   # cm par seconde
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({0.5 * k + 0.3:.2f},0);\n"
    for i in range(6):
        t = 0.1 * i
        s += f"\\draw[otInk!70,line width=0.5pt] ({t * k:.2f},0) -- ({t * k:.2f},-0.1);\n" + lab(t * k, -0.12, f"${fr(t)}$", "legG", "north")
    s += lab(0.5 * k + 0.3, -0.12, "$t$ (s)", "leg", "north west")
    pts = []
    for n in range(0, 1201):
        t = 0.5 * n / 1200
        v = impulsion(0.0, 0.9)(t) if t < 0.05 else (impulsion(DT_BANC8, 0.35)(t) + impulsion(DT_ECHO8, 0.55)(t))
        pts.append(f"({t * k:.3f},{0.65 + v:.3f})")
    s += "\\draw[signal] plot coordinates {" + " ".join(pts) + "};\n"
    s += lab(-0.1, 1.65, "émission", "legN", "south west")
    if cor:
        s += lab(DT_BANC8 * k - 0.35, 1.12, "écho des poissons", "legN", "south west") + lab(DT_ECHO8 * k, 1.65, "écho du fond", "legN", "south")
        s += f"\\draw[cote] (0,-0.75) -- ({DT_BANC8 * k:.3f},-0.75);\n" + lab(DT_BANC8 * k / 2, -0.83, f"${fr(DT_BANC8, 2)}$ s", "leg", "north")
        s += f"\\draw[cote] (0,-1.4) -- ({DT_ECHO8 * k:.3f},-1.4);\n" + lab(DT_ECHO8 * k / 2, -1.48, f"${fr(DT_ECHO8, 2)}$ s", "leg", "north")
    return s + "\\end{tikzpicture}"


FIGURES["en8_sonar"] = scene8()
FIGURES["ex8_cor"] = scene8(trajets=True)
FIGURES["ex8_cor2"] = graphe8(cor=True)


# ====================================================================== exercice 9 : notes avec Python
NOTES9 = {"do": 262, "mi": 330, "sol": 392, "la": 440}


def clavier():
    s = "\\begin{tikzpicture}\n"
    w, h = 0.85, 2.4
    noms = ["do", "ré", "mi", "fa", "sol", "la", "si"]
    for i, n in enumerate(noms):
        fond = "otOrange!25" if n in NOTES9 else "white"
        s += f"\\filldraw[fill={fond},draw=otInk!75,line width=0.6pt] ({i * w:.3f},0) rectangle ({(i + 1) * w:.3f},{h:.3f});\n"
        s += lab((i + 0.5) * w, -0.1, n, "legN" if n in NOTES9 else "legG", "north")
    for i in (1, 2, 4, 5, 6):
        s += f"\\fill[otInk!85] ({i * w - 0.25:.3f},{h * 0.38:.3f}) rectangle ({i * w + 0.25:.3f},{h:.3f});\n"
    s += lab(0, -0.6, "en orange : notes jouées par le programme", "legO", "north west")
    return s + "\\end{tikzpicture}"


def periodes9():
    s = "\\begin{tikzpicture}\n"
    k = 1.2                                    # cm par ms
    for j, (n, f) in enumerate(NOTES9.items()):
        y = -0.55 * j
        T = 1000 / f
        s += f"\\fill[otNavy!25] (0,{y:.2f}) rectangle ({T * k:.3f},{y + 0.38:.2f});\n\\draw[otNavy!70,line width=0.5pt] (0,{y:.2f}) rectangle ({T * k:.3f},{y + 0.38:.2f});\n"
        s += lab(-0.1, y + 0.19, f"{n} (${f}$ Hz)", "leg", "east") + lab(T * k + 0.1, y + 0.19, f"${fr(T, 2)}$ ms", "leg", "west")
    s += lab(-2.2, -2.35, "plus la fréquence est grande, plus la période est courte\\\\et plus le son est aigu", "legP", "north west")
    return s + "\\end{tikzpicture}"


def do_la9():
    c, nx, ny = 0.6, 12, 4
    s = "\\begin{tikzpicture}\n"
    base = 1.0
    s += ecran(0, 0, nx, ny, c, [(periodique("sinus", 1000 / 262 / base, 1.5), "signal"), (periodique("sinus", 1000 / 440 / base, 1.5), "signal2")])
    s += lab(0, -0.12, "bleu : do ($262$ Hz) ; orange : la ($440$ Hz) ; $1$ div $= 1$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en9_clavier"] = clavier()
FIGURES["ex9_cor"] = periodes9()
FIGURES["ex9_cor2"] = do_la9()


# ====================================================================== exercice 10 : chauve-souris
F10, DT10 = 50e3, 12e-3                     # Hz ; s
D10 = V_AIR * DT10 / 2                       # m
K10 = 0.5                                    # m par cm


def chauve_souris(x, y, k=1.0):
    def aile(sg):
        pts = [(x - 0.15, y), (x - 0.05, y + sg * 0.15), (x - 0.25, y + sg * 0.55), (x - 0.45, y + sg * 0.62),
               (x - 0.5, y + sg * 0.42), (x - 0.62, y + sg * 0.38), (x - 0.62, y + sg * 0.2), (x - 0.72, y + sg * 0.12), (x - 0.45, y)]
        return "\\filldraw[fill=otInk!65,draw=otInk!85,line width=0.4pt] " + " -- ".join(f"({a * 1:.3f},{b * 1:.3f})" for a, b in pts) + " -- cycle;\n"
    return (aile(1) + aile(-1)
            + f"\\filldraw[fill=otInk!80,draw=otInk!90] ({x - 0.3:.3f},{y:.3f}) ellipse (0.3 and 0.1);\n"
            + f"\\filldraw[fill=otInk!80,draw=otInk!90] ({x + 0.05:.3f},{y:.3f}) circle (0.1);\n"
            + f"\\fill[otInk!90] ({x + 0.0:.3f},{y + 0.07:.3f}) -- ({x + 0.03:.3f},{y + 0.22:.3f}) -- ({x + 0.08:.3f},{y + 0.08:.3f}) -- cycle;\n")


def insecte(x, y):
    return (f"\\filldraw[fill=otSky!30,draw=otInk!60,line width=0.4pt] ({x - 0.05:.2f},{y + 0.12:.2f}) ellipse (0.08 and 0.15);\n"
            f"\\filldraw[fill=otSky!30,draw=otInk!60,line width=0.4pt] ({x + 0.07:.2f},{y + 0.12:.2f}) ellipse (0.08 and 0.15);\n"
            f"\\fill[otInk!80] ({x:.2f},{y:.2f}) ellipse (0.16 and 0.06);\n")


def ex10(trajets=False):
    s = "\\begin{tikzpicture}\n" + chauve_souris(0, 0)
    xi = 0.3 + D10 / K10
    s += insecte(xi, 0)
    if trajets:
        s += f"\\draw[trajet] (0.25,0.12) -- ({xi - 0.2:.3f},0.12);\n\\draw[trajetR] ({xi - 0.2:.3f},-0.12) -- (0.25,-0.12);\n"
        s += lab((0.25 + xi) / 2, 0.2, "aller", "legO", "south") + lab((0.25 + xi) / 2, -0.2, "retour", "legV", "north")
        s += f"\\draw[cote] (0.15,-0.9) -- ({xi:.3f},-0.9);\n" + lab((0.15 + xi) / 2, -0.98, f"$d = {fr(D10, 2)}$ m", "leg", "north")
    else:
        for r in (0.35, 0.55, 0.75):
            s += f"\\draw[onde] ({0.15 + r:.2f},0) arc[start angle=0,end angle=35,radius={r:.2f}] ({0.15 + r:.2f},0) arc[start angle=0,end angle=-35,radius={r:.2f}];\n"
        s += lab(1.5, 0.55, f"ultrasons de ${F10 / 1000:.0f}$ kHz", "legN", "west")
        s += lab(xi, -0.25, "insecte", "legG", "north")
    return s + "\\end{tikzpicture}"


PERIODE_CRIS10 = 50e-3                      # s entre deux cris


def frise10():
    s = "\\begin{tikzpicture}\n"
    k = 0.12                                   # cm par ms
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({60 * k + 0.3:.2f},0);\n"
    for t in range(0, 61, 10):
        s += f"\\draw[otInk!70,line width=0.5pt] ({t * k:.2f},0) -- ({t * k:.2f},-0.1);\n" + lab(t * k, -0.12, f"${t}$", "legG", "north")
    s += lab(60 * k + 0.3, -0.12, "$t$ (ms)", "leg", "north west")
    for t0, txt in ((0, "cri"), (PERIODE_CRIS10 * 1000, "cri suivant")):
        s += f"\\fill[otNavy] ({t0 * k:.3f},0.1) rectangle ({(t0 + 1.5) * k:.3f},0.6);\n" + lab(t0 * k, 0.65, txt, "legN", "south")
    s += f"\\fill[otGreenDark] ({DT10 * 1000 * k:.3f},0.1) rectangle ({(DT10 * 1000 + 1.5) * k:.3f},0.4);\n" + lab(DT10 * 1000 * k + 0.2, 0.65, "écho", "legV", "south west")
    s += f"\\draw[cote] (0,-0.75) -- ({DT10 * 1000 * k:.3f},-0.75);\n" + lab(DT10 * 1000 * k + 0.1, -0.75, f"$\\Delta t = {DT10 * 1000:.0f}$ ms (aller et retour)", "leg", "west")
    return s + "\\end{tikzpicture}"


FIGURES["en10_chauvesouris"] = ex10()
FIGURES["ex10_cor"] = ex10(trajets=True)
FIGURES["ex10_cor2"] = frise10()


# ====================================================================== exercice 11 : diapason et caisse de résonance
F11, BASE11, SENS11 = 256, 1.0, 0.2          # Hz ; ms/div ; V/div
A11_SEUL, A11_CAISSE = 1.0, 2.5             # div
T11_DIV = 1000 / F11 / BASE11


def diapason(x, y, caisse):
    s = ""
    if caisse:
        s += f"\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.6pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.55:.2f});\n"
        s += f"\\fill[otInk!70] ({x + 0.85:.2f},{y + 0.12:.2f}) rectangle ({x + 1.0:.2f},{y + 0.43:.2f});\n"
        y += 0.55
    s += f"\\draw[otInk!75,line width=1.4pt] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 0.35:.2f});\n"
    s += f"\\draw[otInk!75,line width=1.4pt] ({x - 0.18:.2f},{y + 1.4:.2f}) -- ({x - 0.18:.2f},{y + 0.5:.2f}) arc[start angle=180,end angle=360,radius=0.18] -- ({x + 0.18:.2f},{y + 1.4:.2f});\n"
    return s


def ex11_doc(cor=False):
    s = "\\begin{tikzpicture}\n"
    c, nx, ny = 0.38, 10, 6
    for k, (caisse, A, titre) in enumerate(((False, A11_SEUL, "diapason seul"), (True, A11_CAISSE, "diapason sur sa caisse"))):
        x0 = k * (nx * c + 0.6)
        s += diapason(x0 + nx * c / 2, ny * c + 0.35, caisse)
        s += ecran(x0, 0, nx, ny, c, [(periodique("sinus", T11_DIV, A, 0.3), "signal")])
        s += lab(x0 + nx * c / 2, -0.12, titre, "legN", "north")
        if cor:
            s += f"\\draw[cote] ({x0 - 0.2:.3f},{ny * c / 2:.3f}) -- ({x0 - 0.2:.3f},{ny * c / 2 + A * c:.3f});\n" if k == 0 else f"\\draw[cote] ({x0 + nx * c + 0.2:.3f},{ny * c / 2:.3f}) -- ({x0 + nx * c + 0.2:.3f},{ny * c / 2 + A * c:.3f});\n"
    if cor:
        s += lab(0, -0.75, f"même période ; amplitude : ${fr(A11_SEUL)}$ div sans caisse,\\\\${fr(A11_CAISSE)}$ div avec la caisse", "legP", "north west")
    s += lab(0, -1.6 if cor else -0.75, f"pour les deux : $1$ div $= {fr(BASE11, 0)}$ ms horizontalement,\\\\${fr(SENS11)}$ V verticalement", "legG", "north west")
    return s + "\\end{tikzpicture}"


def ex11_periode():
    c, nx, ny = 0.7, 10, 6
    s = "\\begin{tikzpicture}\n"
    s += ecran(0, 0, nx, ny, c, [(periodique("sinus", T11_DIV, A11_CAISSE, 0.3), "signal")])
    s += cote_haut(0, 0, nx, ny, c, 0.3, 0.3 + 2 * T11_DIV, f"$2T$ : ${fr(2 * T11_DIV)}$ divisions")
    s += lab(0, -0.12, "horizontal : $1$ div $= 1$ ms", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en11_caisse"] = ex11_doc()
FIGURES["ex11_cor"] = ex11_doc(cor=True)
FIGURES["ex11_cor2"] = ex11_periode()


# ====================================================================== exercice 12 : concert en plein air
D12 = 170.0                                   # m
DT12 = D12 / V_AIR                            # s
NIV12_SCENE, NIV12_LOIN, BOUCHONS12 = 103, 97, 20     # dB


def ex12_scene():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.6,0) -- (7.6,0);\n"
    s += "\\filldraw[fill=otNavy!20,draw=otInk!75,line width=0.6pt] (-0.5,0) rectangle (1.0,0.35);\n"
    for x in (-0.35, 0.75):
        s += f"\\filldraw[fill=otInk!60,draw=otInk!80] ({x:.2f},0.35) rectangle ({x + 0.2:.2f},1.0);\n"
    s += bonhomme(0.3, 0.35, "otOrange!85!black", 0.7) + lab(0.25, 1.15, "scène", "legN", "south")
    for x in (2.2, 2.7, 3.2, 3.7, 4.2):
        s += bonhomme(x, 0, "otInk!45", 0.55)
    s += "\\filldraw[fill=otSky!25,draw=otInk!75,line width=0.6pt] (5.7,0.9) rectangle (7.1,1.7);\n\\draw[otInk!70,line width=0.8pt] (6.4,0.9) -- (6.4,0);\n"
    s += lab(6.4, 1.75, "écran géant", "legG", "south")
    s += bonhomme(6.0, 0, "otNavy", 0.7) + lab(6.0, -0.12, "spectateur", "legN", "north")
    s += f"\\draw[cote] (0.3,-0.75) -- (6.0,-0.75);\n" + lab(3.15, -0.83, f"${D12:.0f}$ m", "leg", "north")
    return s + "\\end{tikzpicture}"


def frise12():
    s = "\\begin{tikzpicture}\n"
    k = 10.0                                   # cm par seconde
    s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({0.6 * k + 0.3:.2f},0);\n"
    for i in range(7):
        t = 0.1 * i
        s += f"\\draw[otInk!70,line width=0.5pt] ({t * k:.2f},0) -- ({t * k:.2f},-0.1);\n" + lab(t * k, -0.12, f"${fr(t)}$", "legG", "north")
    s += lab(0.6 * k + 0.3, -0.12, "$t$ (s)", "leg", "north west")
    s += pt(0, 0, "otOrange!85!black", 0.09) + lab(0, 0.15, "coup de batterie\\\\vu sur l’écran", "legO", "south west")
    s += pt(DT12 * k, 0, "otNavy", 0.09) + lab(DT12 * k, 0.15, "entendu", "legN", "south")
    s += f"\\draw[cote] (0,-0.75) -- ({DT12 * k:.3f},-0.75);\n" + lab(DT12 * k / 2, -0.83, f"décalage : ${fr(DT12, 2)}$ s", "leg", "north")
    return s + "\\end{tikzpicture}"


def niveaux12():
    exemples = [(NIV12_LOIN - BOUCHONS12, "avec bouchons"), (85, "seuil de danger"), (NIV12_LOIN, "à $170$ m"), (NIV12_SCENE, "près de la scène")]
    return echelle_db(exemples, zones=True)


FIGURES["en12_concert"] = ex12_scene()
FIGURES["ex12_cor"] = frise12()
FIGURES["ex12_cor2"] = niveaux12()


# ====================================================================== exercice 11, question 1 : le diapason met l’air en vibration
def diapason_vibre():
    s = "\\begin{tikzpicture}\n" + diapason(0, 0, False)
    for sg in (-1, 1):
        x = sg * 0.3
        s += f"\\draw[otInk!45,line width=1.0pt,dash pattern=on 2pt off 1.5pt] ({x:.2f},0.55) -- ({x:.2f},1.4);\n"
        s += f"\\draw[otOrange!85!black,line width=0.7pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({sg * 0.1:.2f},1.6) -- ({sg * 0.42:.2f},1.6);\n"
    s += lab(0.55, 1.75, "les branches vibrent", "legO", "south east")
    for x in X_COL[:15]:
        xd = 0.9 + x + A_MOTIF * sin(2 * pi * x / L_MOTIF)
        for j in range(5):
            s += pt(xd, 0.75 + 0.27 * j, "otNavy!80", 0.035)
    s += lab(0.9 + L_MOTIF / 2, 0.55, "compression", "legN", "north") + lab(0.9 + L_MOTIF, 2.0, "dilatation", "legG", "south")
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}] (1.0,0.0) -- (4.5,0.0);\n" + lab(2.75, -0.08, "propagation vers le micro", "leg", "north")
    return s + "\\end{tikzpicture}"


FIGURES["ex11_cor3"] = diapason_vibre()


# ====================================================================== reprise du 27/11 (audit) : propagation d'un son
D_FALAISE, V_SON_C = 170, 340


def cloche_cours():
    """Cours II : avec de l'air, on entend le réveil ; sans air, plus rien : il faut un milieu matériel."""
    s = "\\begin{tikzpicture}\n" + cloche(0, air=True, ondes=True, titre="avec de l’air :\\\\le son se propage")
    s += cloche(3.6, air=False, ondes=False, titre="air retiré (vide) :\\\\plus de son")
    s += lab(3.6, 2.45, "le marteau vibre toujours", "legG", "south")
    return s + "\\end{tikzpicture}"


def echo():
    """Cours II : écho sur une falaise à 170 m : aller et retour, 340 m parcourus en 1,0 s."""
    s = "\\begin{tikzpicture}\n"
    s += bonhomme(0, 0)
    s += "\\fill[otInk!30] (5.2,0) -- (5.2,2.3) -- (5.5,2.5) -- (6.1,2.4) -- (6.1,0) -- cycle;\n\\draw[otInk!70,line width=0.7pt] (5.2,0) -- (5.2,2.3) -- (5.5,2.5) -- (6.1,2.4);\n"
    s += "\\draw[otInk!75,line width=0.8pt] (-0.6,0) -- (6.3,0);\n"
    s += "\\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2.3mm]}] (0.35,1.7) -- (5.1,1.7);\n"
    s += "\\node[legO,anchor=south] at (2.7,1.75) {aller : $170$ m};\n"
    s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}] (5.1,1.05) -- (0.35,1.05);\n"
    s += "\\node[legN,anchor=north] at (2.7,1.0) {retour (écho) : $170$ m};\n"
    s += "\\draw[otInk!60,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.3) -- (5.2,-0.3);\n"
    s += "\\node[leg,anchor=north] at (2.6,-0.35) {distance à la falaise : $170$ m};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.6,-0.85) {le son parcourt $2 \\times 170 = 340$ m :\\\\l’écho revient au bout de $1{,}0$ s};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_cloche"] = cloche_cours()
FIGURES["c_echo"] = echo()
