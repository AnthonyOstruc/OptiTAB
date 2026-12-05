# -*- coding: utf-8 -*-
r"""Figures du quiz « Les signaux sonores » (physique-chimie 3e, notion 531).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : toutes les valeurs affichées sont recalculées ici (d = v × t avec 340 m/s dans l'air, 5 000 m/s dans
l'acier, 1 540 m/s dans le corps ; f = 1 / T ; écho d = v × t / 2) et relues par verif_quiz.py ; oscillogrammes
tracés à partir de leur période, frise des fréquences à l'échelle logarithmique, durées et niveaux à l'échelle.
Couleurs : aller du son en rouge, retour (écho) en bleu ; jamais de vert hors réponses ; énoncés sans vert et sans
réponse ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig531_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
fr, personnage, arcs, haut_parleur, cloche, maison = _c.fr, _c.personnage, _c.arcs, _c.haut_parleur, _c.cloche, _c.maison
SEUIL_DANGER, SEUIL_DOULEUR = _c.SEUIL_DANGER, _c.SEUIL_DOULEUR

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legO/.style={leg,text=otOrange!80!black},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  rappel/.style={otMuted,line width=0.45pt},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  onde/.style={blue!60!black,line width=0.8pt},
  allerQ/.style={red!70!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  retourQ/.style={blue!65!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  formule/.style={draw=otNavy,line width=0.9pt,fill=otNavy!5,rounded corners=3pt,inner sep=5pt,font=\otRegular\fontsize{12}{14}\selectfont,text=otNavy},
  fleche/.style={otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR, LB = "legV", "legO", "legN", "legG", "legR", "legB"
ALLER, RETOUR = "allerQ", "retourQ"                         # son émis en rouge, écho en bleu

# ---------------------------------------------------------------- données relues par verif_quiz.py
V_AIR, V_ACIER, V_CORPS = 340, 5000, 1540
A3 = {"t": 2.2}
A4 = ["La corde vibre.", "L’air vibre de proche en proche.", "Le tympan vibre.", "Le cerveau interprète le signal."]
A5 = {"d": 680}
B2 = {"f_kHz": 2, "f_Hz": 800}
B3 = {"T_ms": 0.8}
B4 = ((12, "$12$ Hz", "infrason"), (65, "$65$ Hz", "audible, grave"), (9500, "$9\\,500$ Hz", "audible, aigu"), (48000, "$48$ kHz", "ultrason"))
B5 = {"A": (2.0, 1.0), "B": (5.0, 0.6), "tmax": 10}
C1 = {"affichage": 57}
C2 = (("tronçonneuse", 98), ("conversation", 62), ("lave-vaisselle", 47), ("bibliothèque", 35))
C3 = {"aigu": (0.5, 0.3), "grave": (2.0, 1.0), "tmax": 6}
C4 = {"t": 0.25}
C5 = {"t_ms": 0.13}
X = {"T": 1.6, "n": 6, "d": 1700, "L_agent": 118, "L_maelle": 72, "t7": 0.8}


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="leg", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def coche(x, y):
    return f"\\draw[{VD},line width=1.3pt,line cap=round,line join=round] ({f(x)},{f(y + 0.12)}) -- ({f(x + 0.1)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.28)});\n"


def notes_coche(x, y, lignes, pas=0.48):
    n = len(lignes)
    return notes(x + 0.42, y, lignes, pas) + coche(x, y - pas * (n - 1) - 0.36)


def nb(v):
    """Graduation : entier sans virgule, sinon une décimale."""
    return f"{round(v, 3):g}".replace(".", "{,}")


# ---------------------------------------------------------------- oscillogrammes
def repere(tmax, kx, ky, pas=1.0, ym=1.2):
    """Repère d'un oscillogramme : graduations du temps sous le tracé (la courbe descend sous l'axe)."""
    L = tmax * kx
    yb = -ym * ky - 0.12
    s = f"\\draw[axe] (0,0) -- ({f(L + 0.3)},0);\n\\draw[axe] (0,{f(yb)}) -- (0,{f(ym * ky + 0.3)});\n"
    s += f"\\draw[otInk!50,line width=0.4pt] (0,{f(yb)}) -- ({f(L)},{f(yb)});\n"
    n = 0
    while n * pas <= tmax + 1e-9:
        v = n * pas
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(v * kx)},0.06) -- ({f(v * kx)},-0.06);\n"
        s += f"\\draw[otInk!50,line width=0.4pt] ({f(v * kx)},{f(yb)}) -- ({f(v * kx)},{f(yb - 0.08)});\n"
        s += noeud(v * kx, yb - 0.1, f"${nb(v)}$", "legP", "north")
        n += 1
    s += noeud(L + 0.35, 0, "$t$ (ms)", "leg", "west")
    s += noeud(0, ym * ky + 0.32, "$u$ (V)", "leg", "south")
    return s


def signal(T, amp, tmax, kx, ky, col="otNavy"):
    """Signal sinusoïdal de période T (ms) et d'amplitude amp, tracé de 0 à tmax."""
    N = max(200, int(tmax / T * 40))
    pts = [(tmax * k / N, amp * math.sin(2 * math.pi * (tmax * k / N) / T)) for k in range(N + 1)]
    return f"\\draw[{col},line width=1.1pt,line join=round] " + " -- ".join(f"({f(t * kx)},{f(u * ky)})" for t, u in pts) + ";\n"


def cote_T(t1, t2, amp, kx, ky, txt, h=0.28):
    """Cote entre deux maximums (t1 et t2 en ms) ; texte au-dessus."""
    yc = amp * ky + h
    s = f"\\draw[rappel,dashed] ({f(t1 * kx)},{f(amp * ky)}) -- ({f(t1 * kx)},{f(yc + 0.1)}) ({f(t2 * kx)},{f(amp * ky)}) -- ({f(t2 * kx)},{f(yc + 0.1)});\n"
    s += f"\\draw[cote,red!70!black] ({f(t1 * kx)},{f(yc)}) -- ({f(t2 * kx)},{f(yc)});\n"
    return s + noeud((t1 + t2) / 2 * kx, yc + 0.06, txt, LR, "south")


# ---------------------------------------------------------------- frise des fréquences (logarithmique)
KL = 1.05
F_MIN, F_MAX = 0.5, 5e5


def xl(fq):
    return math.log10(fq / F_MIN) * KL


def frise_q(points=(), etiquettes=()):
    """Frise de 0,5 Hz à 500 kHz ; points = fréquences repérées par des numéros ; etiquettes = (fréquence, texte) au-dessus."""
    h = 0.9
    s = ""
    for f0, f1, col, nom in ((F_MIN, 20, "violet!12", "infrasons"), (20, 20000, "green!10", "sons audibles"), (20000, F_MAX, "blue!10", "ultrasons")):
        s += f"\\fill[{col}] ({f(xl(f0))},0) rectangle ({f(xl(f1))},{f(h)});\n"
        s += noeud((xl(f0) + xl(f1)) / 2, 0.32, nom, "legP")
    s += f"\\draw[axe] (0,0) -- ({f(xl(F_MAX) + 0.3)},0);\n"
    for fq, txt in ((20, "$20$ Hz"), (20000, "$20$ kHz")):
        s += f"\\draw[red!70!black,line width=0.8pt,dashed] ({f(xl(fq))},0) -- ({f(xl(fq))},{f(h + 0.1)});\n"
        s += f"\\draw[red!70!black,line width=0.6pt] ({f(xl(fq))},0.06) -- ({f(xl(fq))},-0.08);\n"
        s += noeud(xl(fq), -0.1, txt, "legP,text=red!70!black", "north")
    for j, fq in enumerate(points):
        x = xl(fq)
        s += f"\\fill[otNavy] ({f(x - 0.08)},0.14) -- ({f(x + 0.08)},0.14) -- ({f(x)},0.01) -- cycle;\n"
        s += f"\\filldraw[fill=white,draw=otNavy,line width=0.6pt] ({f(x)},{f(h - 0.2)}) circle (0.14);\n"
        s += noeud(x, h - 0.2, f"{j + 1}", "legP,text=otNavy")
    for fq, txt in etiquettes:
        x = xl(fq)
        s += f"\\fill[otNavy] ({f(x - 0.08)},0.14) -- ({f(x + 0.08)},0.14) -- ({f(x)},0.01) -- cycle;\n"
        s += f"\\fill[otNavy] ({f(x - 0.08)},{f(h + 0.13)}) -- ({f(x + 0.08)},{f(h + 0.13)}) -- ({f(x)},{f(h)}) -- cycle;\n"
        s += noeud(x, h + 0.16, txt, LN, "south")
    return s


# ---------------------------------------------------------------- barres
def barres_h(items, k, h=0.36, pas=0.7):
    """Barres horizontales à l'échelle : (nom à gauche, valeur, texte à droite, couleur)."""
    s = ""
    for j, (nom, v, txt, col) in enumerate(items):
        y = -pas * j
        s += noeud(-0.12, y, nom, "leg", "east")
        s += f"\\fill[{col}] (0,{f(y - h / 2)}) rectangle ({f(v * k)},{f(y + h / 2)});\n"
        s += noeud(v * k + 0.1, y, txt, "leg", "west")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.4) -- (0,{f(-pas * (len(items) - 1) - 0.4)});\n"
    return s


def niveaux(items, k, douleur=True, pas=0.62, h=0.34):
    """Niveaux sonores à l'échelle (nom et valeur à gauche), seuil de danger (85 dB) et, au besoin, de douleur (120 dB)."""
    s = ""
    for j, (nom, v, col) in enumerate(items):
        y = -pas * j
        s += noeud(-0.12, y, f"{nom} (${v}$ dB)", "leg", "east")
        s += f"\\fill[{col}] (0,{f(y - h / 2)}) rectangle ({f(v * k)},{f(y + h / 2)});\n"
    yb = -pas * (len(items) - 1) - 0.4
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.4) -- (0,{f(yb)});\n"
    s += f"\\draw[otOrange!85!black,line width=0.9pt,dashed] ({f(SEUIL_DANGER * k)},0.45) -- ({f(SEUIL_DANGER * k)},{f(yb)});\n"
    s += noeud(SEUIL_DANGER * k, 0.5, f"danger : ${SEUIL_DANGER}$ dB", "legP,text=otOrange!85!black", "south")
    if douleur:
        s += f"\\draw[red!70!black,line width=0.9pt,dashed] ({f(SEUIL_DOULEUR * k)},0.45) -- ({f(SEUIL_DOULEUR * k)},{f(yb)});\n"
        s += noeud(SEUIL_DOULEUR * k, yb - 0.05, f"douleur : ${SEUIL_DOULEUR}$ dB", "legP,text=red!70!black", "north")
    return s


# ---------------------------------------------------------------- dessins
def triangle_instr(x, y):
    """Triangle (instrument de percussion), ouvert à un coin, suspendu à un fil ; baguette sur le côté droit."""
    s = f"\\draw[otInk!60,line width=2.4pt,line cap=round,line join=round] ({f(x + 0.2)},{f(y)}) -- ({f(x + 2.0)},{f(y)}) -- ({f(x + 1.0)},{f(y + 1.73)}) -- ({f(x + 0.1)},{f(y + 0.17)});\n"
    s += f"\\draw[otInk!45,line width=0.6pt] ({f(x + 1.0)},{f(y + 1.78)}) -- ({f(x + 1.0)},{f(y + 2.3)});\n"
    s += f"\\draw[brown!55!black,line width=1.8pt,line cap=round] ({f(x + 1.57)},{f(y + 0.91)}) -- ({f(x + 2.55)},{f(y + 1.48)});\n"
    return s


def feu(x, y):
    s = ""
    for k in range(12):
        a = math.radians(30 * k + 15)
        col = "otOrange" if k % 2 == 0 else "red!60"
        s += f"\\draw[{col},line width=1pt,line cap=round] ({f(x + 0.18 * math.cos(a))},{f(y + 0.18 * math.sin(a))}) -- ({f(x + 0.55 * math.cos(a))},{f(y + 0.55 * math.sin(a))});\n"
        s += f"\\fill[{col}] ({f(x + 0.65 * math.cos(a))},{f(y + 0.65 * math.sin(a))}) circle (0.045);\n"
    return s


def sirene(x, y):
    """Sirène sur un mât (pavillon tourné vers la droite), pied en (x, y)."""
    s = f"\\draw[otInk!65,line width=1.2pt] ({f(x)},{f(y)}) -- ({f(x)},{f(y + 0.3)});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.5pt] ({f(x - 0.12)},{f(y + 0.3)}) rectangle ({f(x + 0.08)},{f(y + 0.5)});\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.5pt] ({f(x + 0.08)},{f(y + 0.36)}) -- ({f(x + 0.38)},{f(y + 0.24)}) -- ({f(x + 0.38)},{f(y + 0.62)}) -- ({f(x + 0.08)},{f(y + 0.44)}) -- cycle;\n"
    return s


def mairie(x, s=0.8):
    """Mairie (maison) surmontée de sa sirène ; renvoie le dessin."""
    return maison(x, 0, s) + sirene(x, 1.15 * s)


def sonometre(x, y, txt):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!65,line width=0.7pt,rounded corners=4pt] ({f(x - 0.55)},{f(y)}) rectangle ({f(x + 0.55)},{f(y + 2.2)});\n"
    s += f"\\fill[otInk!55] ({f(x - 0.1)},{f(y + 2.2)}) rectangle ({f(x + 0.1)},{f(y + 2.52)});\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] ({f(x)},{f(y + 2.76)}) circle (0.25);\n"
    s += f"\\filldraw[fill=cyan!8,draw=otInk!70,line width=0.6pt] ({f(x - 0.44)},{f(y + 1.35)}) rectangle ({f(x + 0.44)},{f(y + 1.95)});\n"
    s += noeud(x, y + 1.65, txt, "legP")
    for dx in (-0.2, 0.2):
        s += f"\\fill[otInk!55] ({f(x + dx)},{f(y + 0.8)}) circle (0.1);\n"
    return s


def mur(x, y, w=0.4, h=2.4, rocher=False):
    if rocher:
        return (f"\\filldraw[fill=brown!30!otInk!25,draw=otInk!60,line width=0.6pt] ({f(x + 0.1)},{f(y)}) -- ({f(x)},{f(y + 0.9)}) -- ({f(x + 0.2)},{f(y + 1.6)}) "
                f"-- ({f(x + 0.05)},{f(y + h)}) -- ({f(x + w + 0.3)},{f(y + h)}) -- ({f(x + w + 0.3)},{f(y)}) -- cycle;\n")
    s = f"\\filldraw[fill=otInk!22,draw=otInk!60,line width=0.6pt] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y + h)});\n"
    for k in range(1, int(h / 0.4)):
        s += f"\\draw[otInk!40,line width=0.4pt] ({f(x)},{f(y + 0.4 * k)}) -- ({f(x + w)},{f(y + 0.4 * k)});\n"
    return s


def sol(x0, x1):
    return f"\\draw[otInk!40,line width=0.8pt] ({f(x0)},0) -- ({f(x1)},0);\n"


def echo_mur(xm, rocher, nom_mur, calcul, autres=()):
    """Une personne en x = 0 face à un mur en x = xm : aller (rouge), retour (bleu), cote d et calcul en vert."""
    s = sol(-0.4, xm + 0.4) + personnage(0, 0, 1.5, haut="otNavy!50", bras=[(0.32, 1.2), (0.34, 1.06)], sens=1)
    s += mur(xm, 0, rocher=rocher)
    s += f"\\draw[{ALLER}] (0.6,1.45) -- ({f(xm - 0.08)},1.45);\n" + noeud((xm + 0.6) / 2, 1.52, "aller", LR, "south")
    s += f"\\draw[{RETOUR}] ({f(xm - 0.08)},0.95) -- (0.6,0.95);\n" + noeud((xm + 0.6) / 2, 0.88, "retour : l’écho", LB, "north")
    s += noeud(xm - 0.1, 2.15, nom_mur, LG, "south east")
    s += f"\\draw[cote] (0,-0.35) -- ({f(xm)},-0.35);\n" + noeud(xm / 2, -0.43, "$d$", "leg", "north")
    return s + notes(0, -0.95, list(autres)) + notes_coche(0, -0.95 - 0.48 * len(autres), [(calcul, LV)])


def deux_oscillos(sons, tmax, kx, ky, marques=None, dy=3.0):
    """Oscillogrammes superposés (même échelle) ; sons = (nom, T, amplitude) ; marques = (t1, t2) par son, ou None."""
    s = ""
    for j, (nom, T, a) in enumerate(sons):
        s += f"\\begin{{scope}}[yshift={f(-dy * j)}cm]\n" + repere(tmax, kx, ky) + signal(T, a, tmax, kx, ky)
        s += noeud(tmax * kx, 1.2 * ky + 0.32, nom, LN, "south east")
        if marques:
            t1, t2 = marques[j]
            s += cote_T(t1, t2, a, kx, ky, f"$T = {nb(T)}$ ms")
        s += "\\end{scope}\n"
    return s


def echographie(cor):
    s = "\\fill[orange!15] (0,-2.7) rectangle (5.0,0);\n\\draw[orange!50!brown,line width=0.8pt] (0,0) -- (5.0,0);\n"
    s += noeud(0.1, -0.1, "peau", LG, "north west")
    s += "\\filldraw[fill=red!25,draw=red!50!black,line width=0.7pt] (2.4,-2.05) ellipse (1.5 and 0.42);\n" + noeud(2.4, -2.12, "organe", LG)
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt,rounded corners=2pt] (2.1,0) rectangle (2.7,1.0);\n"
    s += "\\draw[otInk!60,line width=1.2pt] (2.4,1.0) .. controls (2.4,1.4) and (3.0,1.5) .. (3.5,1.4);\n" + noeud(2.85, 0.55, "sonde", LG, "west")
    s += f"\\draw[{ALLER}] (2.25,-0.12) -- (2.25,-1.58);\n\\draw[{RETOUR}] (2.55,-1.58) -- (2.55,-0.12);\n"
    s += noeud(2.1, -0.85, "émission", LR, "east") + noeud(2.7, -0.85, "écho", LB, "west")
    donnees = [(r"vitesse dans le corps : $v = 1\,540$ m/s", LN), (r"écho reçu $0{,}13$ ms après l’émission", LN)]
    if not cor:
        return s + notes(0, -2.9, donnees)
    s += "\\draw[rappel,dashed] (2.5,-1.63) -- (4.6,-1.63);\n\\draw[cote] (4.5,0) -- (4.5,-1.63);\n" + noeud(4.6, -0.8, "$d$", "leg", "west")
    d = V_CORPS * C5["t_ms"] / 1000 / 2
    return s + notes(0, -2.9, [(r"$t = 0{,}13$ ms $= 0{,}000\,13$ s", LN)]) + notes_coche(0, -3.4, [
        (r"$d = \dfrac{1\,540 \times 0{,}000\,13}{2} \approx " + fr(d, 2) + "$ m", LV), (r"soit environ $10$ cm", LV)], pas=0.95)


# ====================================================================== quiz 1 : production et propagation
def a1():
    s = triangle_instr(0, 0) + noeud(2.6, 1.5, "baguette", LG, "west")
    s += arcs(0.3, 0.75, 3, 0.3, 0.25, 30, sens=-1) + arcs(1.75, 0.35, 3, 0.3, 0.25, 30, sens=1)
    return s + notes_coche(-0.5, -0.3, [("le triangle vibre : il fait vibrer", LV), ("l’air autour de lui", LV)])


def a2():
    s = cloche(0, 0, vide=True) + noeud(-1.3, -0.5, "vide : rien à faire vibrer", LR, "north west") + noeud(2.1, 0.3, "pompe", LG, "south")
    s += notes(-1.3, -1.05, [("la lumière traverse le vide, le son non", LG)])
    return s + notes_coche(-1.3, -1.55, [("le son a besoin d’un milieu matériel :", LV), ("l’affirmation est fausse", LV)])


def a3():
    t = A3["t"]
    s = sol(-0.2, 6.7) + feu(0.6, 2.1) + "\\draw[otInk!35,line width=0.8pt,dotted] (0.6,1.35) -- (0.6,0.05);\n"
    s += personnage(6.3, 0, 1.4, haut="otNavy!50", sens=-1) + noeud(6.3, 1.45, "Noah", LG, "south")
    s += "\\draw[otOrange!85!black,line width=0.9pt,dashed,-{Stealth[length=2.2mm]}] (1.45,2.4) -- (5.5,2.4);\n"
    s += noeud(3.85, 2.47, "lumière : presque instantanée", LO, "south")
    s += "\\draw[onde,-{Stealth[length=2.2mm]}] (1.45,1.75) -- (5.5,1.75);\n"
    s += noeud(3.45, 1.68, f"son : ${V_AIR}$ m/s pendant ${fr(t)}$ s", LB, "north")
    s += "\\draw[cote] (0.6,-0.35) -- (6.3,-0.35);\n"
    return s + notes_coche(0.9, -0.5, [(f"$d = {V_AIR} \\times {fr(t)} = {fr(V_AIR * t, 0)}$ m", LV)])


def chaine(etapes, w=6.0, pas=0.95):
    s = ""
    for i, t in enumerate(etapes):
        y = -pas * i
        s += f"\\filldraw[fill=otNavy!4,draw=otNavy,line width=0.7pt,rounded corners=3pt] (0,{f(y - 0.27)}) rectangle ({f(w)},{f(y + 0.27)});\n"
        s += f"\\filldraw[fill=otGreen!16,draw={VD},line width=0.7pt] (0.32,{f(y)}) circle (0.19);\n"
        s += noeud(0.32, y, f"{i + 1}", f"legP,text={VD}") + noeud(0.62, y, t, "leg", "west")
        if i < len(etapes) - 1:
            s += f"\\draw[fleche] ({f(w / 2)},{f(y - 0.27)}) -- ({f(w / 2)},{f(y - pas + 0.27)});\n"
    return s


def a4():
    return chaine([e[0].lower() + e[1:-1] for e in A4])


def a5():
    d = A5["d"]
    tr, ta = d / V_ACIER, d / V_AIR
    s = barres_h([("par le rail", tr, f"$\\approx {fr(tr, 2)}$ s", "otInk!45"), ("par l’air", ta, f"${fr(ta, 0)}$ s", "cyan!40")], 2.0)
    s += notes(-1.9, -1.25, [(f"rail (acier) : $t = {d} \\div 5\\,000 \\approx {fr(tr, 2)}$ s", LN), (f"air : $t = {d} \\div {V_AIR} = {fr(ta, 0)}$ s", LN)])
    return s + notes_coche(-1.9, -2.25, [("le son du rail arrive le premier", LV)])


FIGURES["a1_corrige"] = fig(a1())
FIGURES["a2_corrige"] = fig(a2())
FIGURES["a3_corrige"] = fig(a3())
FIGURES["a4_corrige"] = fig(a4())
FIGURES["a5_corrige"] = fig(a5())


# ====================================================================== quiz 2 : fréquence et hauteur
def b1():
    s = noeud(0, 0, r"$f = \dfrac{1}{T}$", "formule")
    s += notes_coche(1.2, 0.45, [(r"$f$ en hertz (Hz)", LV)]) + notes(1.62, -0.1, [(r"$T$ en secondes (s)", LN)])
    return s + notes(-0.9, -0.95, [(r"$1$ Hz : une vibration par seconde", LG)])


def b2():
    k = 0.0022
    s = "\\draw[axe] (0,0) -- (" + f(2500 * k + 0.3) + ",0);\n" + noeud(2500 * k + 0.35, 0, "$f$ (Hz)", "leg", "west")
    for v in range(0, 2501, 500):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(v * k)},0.06) -- ({f(v * k)},-0.06);\n" + noeud(v * k, -0.1, f"${fr(v, 0)}$", "legP", "north")
    f1, f2 = B2["f_kHz"] * 1000, B2["f_Hz"]
    for v in (f2, f1):
        s += f"\\fill[otNavy] ({f(v * k - 0.08)},0.16) -- ({f(v * k + 0.08)},0.16) -- ({f(v * k)},0.02) -- cycle;\n"
    s += noeud(f2 * k, 0.22, f"${f2}$ Hz", LN, "south") + noeud(f1 * k, 0.22, f"${B2['f_kHz']}$ kHz $= {fr(f1, 0)}$ Hz", LN, "south")
    s += "\\draw[otMuted,line width=0.7pt,-{Stealth[length=2mm]}] (0.3,-0.95) -- (5.2,-0.95);\n"
    s += noeud(0.3, -0.88, "plus grave", LG, "south west") + noeud(5.2, -0.88, "plus aigu", LG, "south east")
    return s + notes_coche(0, -1.25, [(f"${fr(f1, 0)}$ Hz $> {f2}$ Hz : le son de ${B2['f_kHz']}$ kHz", LV), ("est le plus aigu : l’affirmation est vraie", LV)])


def b3():
    T = B3["T_ms"]
    kx, ky = 1.25, 0.65
    s = repere(4, kx, ky, pas=0.8) + signal(T, 1, 4, kx, ky) + cote_T(T / 4 + T, T / 4 + 2 * T, 1, kx, ky, f"$T = {nb(T)}$ ms")
    s += notes(0, -1.45, [(r"$T = 0{,}8$ ms $= 0{,}000\,8$ s", LN)])
    return s + notes_coche(0, -1.95, [(r"$f = \dfrac{1}{0{,}000\,8} = " + fr(1000 / T, 0) + "$ Hz", LV)])


def b4():
    s = frise_q(points=[fq for fq, _, _ in B4])
    lignes = [(f"{j + 1} : {txt} : {nom}", LV) for j, (_, txt, nom) in enumerate(B4)]
    return s + notes_coche(0, -0.55, lignes)


def b5(cor):
    (TA, aA), (TB, aB) = B5["A"], B5["B"]
    marques = [(TA / 4 + TA, TA / 4 + 2 * TA), (TB / 4, TB / 4 + TB)] if cor else None
    s = deux_oscillos([("son A", TA, aA), ("son B", TB, aB)], B5["tmax"], 0.5, 0.55, marques)
    if not cor:
        return s
    fa, fb = 1000 / TA, 1000 / TB
    return s + notes_coche(0, -4.4, [(f"son A : $f = 1 \\div 0{{,}}002 = {fr(fa, 0)}$ Hz (aigu)", LV),
                                     (f"son B : $f = 1 \\div 0{{,}}005 = {fr(fb, 0)}$ Hz", LV),
                                     (r"deux sons audibles (de $20$ Hz à $20$ kHz)", LV)])


FIGURES["b1_corrige"] = fig(b1())
FIGURES["b2_corrige"] = fig(b2())
FIGURES["b3_corrige"] = fig(b3())
FIGURES["b4_corrige"] = fig(b4())
FIGURES["b5_enonce"] = fig(b5(False))
FIGURES["b5_corrige"] = fig(b5(True))


# ====================================================================== quiz 3 : niveau sonore, écho
def c1():
    s = sonometre(0, 0, f"${C1['affichage']}$ dB") + noeud(0.35, 2.76, "micro", LG, "west")
    s += notes_coche(1.0, 2.0, [("le sonomètre mesure", LV), ("le niveau sonore,", LV), ("en décibels (dB)", LV)])
    return s + notes(1.42, 0.45, [("l’oscilloscope, lui,", LG), ("montre le signal", LG)])


def c2():
    cols = {98: "red!60"}
    s = niveaux([(nom, v, cols.get(v, "green!55")) for nom, v in C2], 0.025, douleur=False)
    return s + notes_coche(-3.3, -2.45, [(f"seule la tronçonneuse dépasse ${SEUIL_DANGER}$ dB :", LV), ("danger si l’exposition dure", LV)])


def c3():
    (Ta, aa), (Tg, ag) = C3["aigu"], C3["grave"]
    s = deux_oscillos([("son aigu, mais faible", Ta, aa), ("son grave, mais fort", Tg, ag)], C3["tmax"], 0.8, 0.55)
    s += notes(0, -4.4, [("hauteur (grave ou aigu) : la fréquence", LN), ("niveau (faible ou fort) : l’amplitude", LN)])
    return s + notes_coche(0, -5.4, [("deux grandeurs indépendantes : vrai", LV)])


def c4():
    t = C4["t"]
    return echo_mur(5.6, False, "mur du gymnase", r"$d = \dfrac{340 \times 0{,}25}{2} = " + fr(V_AIR * t / 2) + "$ m",
                    [(r"durée de l’aller-retour : $0{,}25$ s", LN)])


FIGURES["c1_corrige"] = fig(c1())
FIGURES["c2_corrige"] = fig(c2())
FIGURES["c3_corrige"] = fig(c3())
FIGURES["c4_corrige"] = fig(c4())
FIGURES["c5_enonce"] = fig(echographie(False))
FIGURES["c5_corrige"] = fig(echographie(True))


# ====================================================================== épreuve : la sirène de la mairie
def contexte():
    T, n = X["T"], X["n"]
    kx, ky = 0.5, 0.6
    t1 = T / 4
    return repere(10, kx, ky) + signal(T, 1, 10, kx, ky) + cote_T(t1, t1 + n * T, 1, kx, ky, f"${n}$ motifs : ${fr(n * T)}$ ms")


def x1():
    s = haut_parleur(0, 0) + arcs(0.45, 0, 3, 0.35, 0.33, 36) + noeud(0.0, -0.85, "la membrane", LG, "north")
    return s + notes_coche(1.65, 0.6, [("la membrane vibre", LV), ("et fait vibrer l’air", LV), ("de proche en proche", LV)])


def x2():
    d = X["d"]
    s = sol(-0.6, 6.1) + mairie(0) + arcs(0.45, 1.35, 3, 0.2, 0.18, 30) + personnage(5.6, 0, 1.3, haut="otOrange!75", sens=-1)
    s += noeud(0, -0.08, "mairie", LG, "north") + noeud(5.6, -0.08, "Maëlle", LG, "north")
    s += "\\draw[cote] (0,-0.65) -- (5.6,-0.65);\n" + noeud(2.8, -0.73, f"${fr(d, 0)}$ m", LN, "north")
    s += notes(0, -1.25, [(f"$t = \\dfrac{{d}}{{v}} = \\dfrac{{{fr(d, 0)}}}{{{V_AIR}}} = {fr(d / V_AIR, 0)}$ s", LN)], pas=0.8)
    return s + notes_coche(0, -2.05, [(f"${fr(d / V_AIR, 0)}$ s $> 1$ s : l’affirmation est fausse", LV)])


def x3():
    T = X["T"]
    kx, ky = 1.0, 0.6
    s = repere(5, kx, ky) + signal(T, 1, 5, kx, ky) + cote_T(T / 4 + T, T / 4 + 2 * T, 1, kx, ky, f"$T = {fr(T)}$ ms")
    s += notes(0, -1.45, [(r"$T = 9{,}6 \div 6 = 1{,}6$ ms $= 0{,}001\,6$ s", LN)])
    return s + notes_coche(0, -1.95, [(r"$f = \dfrac{1}{0{,}001\,6} = " + fr(1000 / T, 0) + "$ Hz", LV)])


def x4():
    fq = 1000 / X["T"]
    s = frise_q(etiquettes=[(fq, f"${fr(fq, 0)}$ Hz")])
    return s + notes_coche(0, -0.55, [(f"$20$ Hz $< {fr(fq, 0)}$ Hz $< 20$ kHz :", LV), ("le son de la sirène est audible", LV)])


def x5():
    s = niveaux([("agent", X["L_agent"], "red!60"), ("Maëlle", X["L_maelle"], "otInk!35")], 0.025)
    return s + notes_coche(-2.4, -1.7, [(f"${X['L_agent']}$ dB : au-delà du seuil de danger", LV), ("et proche du seuil de douleur :", LV),
                                         ("s’éloigner ou protéger ses oreilles", LV)])


def x6():
    s = sol(-0.6, 6.0) + mairie(0) + arcs(0.45, 1.35, 3, 0.2, 0.18, 30) + personnage(5.4, 0, 1.3, haut="otOrange!75", sens=-1)
    s += noeud(0.2, 1.62, f"${X['L_agent']}$ dB", LR, "south") + noeud(5.4, 1.45, f"${X['L_maelle']}$ dB", LN, "south")
    s += "\\draw[otMuted,line width=0.8pt,-{Stealth[length=2mm]}] (1.0,0.75) -- (4.8,0.75);\n"
    s += noeud(2.9, 0.82, "le son s’affaiblit\\\\en se propageant", LG, "south")
    s += notes_coche(-0.6, -0.3, [(f"chez Maëlle : ${X['L_maelle']}$ dB $< {SEUIL_DANGER}$ dB, sans danger", LV),
                                  (r"bouchons : de $20$ à $30$ dB en moins", LV)])
    return s + notes(-0.18, -1.35, [(f"deux sirènes : environ $3$ dB de plus", LG), ("même fréquence : même hauteur", LG)])


def x7():
    t = X["t7"]
    return echo_mur(5.4, True, "mur de la carrière", r"$d = \dfrac{340 \times 0{,}8}{2} = " + fr(V_AIR * t / 2, 0) + "$ m",
                    [(r"durée de l’aller-retour : $0{,}8$ s", LN)])


def x8():
    dm = V_AIR * X["t7"] / 2
    s = sol(-0.5, 6.15) + mairie(0) + personnage(4.1, 0, 1.2, haut="otOrange!75", sens=1) + mur(5.7, 0, w=0.35, h=2.2)
    s += f"\\draw[{ALLER}] (0.55,1.75) -- (3.95,1.75);\n" + noeud(2.25, 1.82, "son direct", LR, "south")
    s += f"\\draw[{ALLER}] (0.55,1.42) -- (5.62,1.42);\n\\draw[{RETOUR}] (5.62,0.75) -- (4.3,0.75);\n" + noeud(4.96, 0.68, "écho", LB, "north")
    s += noeud(0, -0.08, "mairie", LG, "north") + noeud(4.1, -0.08, "Maëlle", LG, "north") + noeud(5.88, -0.08, "mur", LG, "north")
    s += "\\draw[cote] (0,-0.6) -- (4.1,-0.6);\n\\draw[cote] (4.1,-0.6) -- (5.7,-0.6);\n"
    s += noeud(2.05, -0.68, f"${fr(X['d'], 0)}$ m (pas à l’échelle)", LN, "north") + noeud(4.9, -0.68, f"${fr(dm, 0)}$ m", LN, "north")
    return s + notes_coche(0, -1.2, [(f"détour de l’écho : $2 \\times {fr(dm, 0)} = {fr(2 * dm, 0)}$ m", LV),
                                     (f"retard : ${fr(2 * dm, 0)} \\div {V_AIR} = {fr(2 * dm / V_AIR)}$ s", LV)])


FIGURES["x_contexte"] = fig(contexte())
FIGURES["x1_corrige"] = fig(x1())
FIGURES["x2_corrige"] = fig(x2())
FIGURES["x3_corrige"] = fig(x3())
FIGURES["x4_corrige"] = fig(x4())
FIGURES["x5_corrige"] = fig(x5())
FIGURES["x6_corrige"] = fig(x6())
FIGURES["x7_corrige"] = fig(x7())
FIGURES["x8_corrige"] = fig(x8())
