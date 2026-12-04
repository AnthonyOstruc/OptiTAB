# -*- coding: utf-8 -*-
r"""Figures du quiz « Signaux et capteurs » (physique-chimie Seconde, notion 515).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : symboles normalisés, ampèremètre en série, voltmètre en
dérivation, sens conventionnel du courant (sortie par la borne + du générateur), flèches de tension en convention
récepteur pour les récepteurs et générateur pour le générateur ; caractéristiques calculées (U = R I, pile U = E − k I,
lampe U = a I + b I³) ; thermistance CTN R = R25 exp(B (1/T − 1/298,15)) avec R25 = 22 kΩ et B = 3 800 K ;
photorésistance R = 28 (E/8)^(−0,7) kΩ. Énoncés sans vert et sans réponse ; corrigés complétés en vert ;
largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig515_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, lab, pt, ligne, dip = _cours.fr, _cours.lab, _cours.pt, _cours.ligne, _cours.dip
I_fl, U_fl, noeud, ctn = _cours.I_fl, _cours.U_fl, _cours.noeud, _cours.ctn

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  courbeO/.style={otOrange!85!black,line width=1.1pt},
  courbeG/.style={otMuted,line width=1.0pt},
  courbeV/.style={otGreenDark,line width=1.3pt},
  lectV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  triV/.style={otGreenDark,line width=0.9pt},
  anneauV/.style={otGreenDark,line width=1.0pt},
  boucleV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.3mm]}},
  flecheV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.4mm]}},
  fl/.style={otInk!70,line width=0.9pt,-{Stealth[length=2.3mm]}},
  boiteV/.style={boite,draw=otGreenDark,fill=otGreenDark!10},
  boiteG/.style={boite,draw=otMuted,fill=otInk!5,text=otMuted},
  affich/.style={boite,draw=otInk!70,fill=otInk!6},
  zoneV/.style={fill=otGreenDark!14},
}
"""
FIGURES = {}
POINTS = {}


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def notes(x, y, lignes):
    s, yy = "", y
    for t, st, h in lignes:
        s += lab(x, yy, t, st, "north west")
        yy -= h
    return s


# ====================================================================== modèles
CTN_Q = (22.0, 3800)                 # kΩ, K : thermistance du quiz 3


def theta_de(R):
    """Température (°C) pour une résistance R (kΩ) de la CTN du quiz."""
    return 1 / (1 / 298.15 + math.log(R / CTN_Q[0]) / CTN_Q[1]) - 273.15


def ldr(E):
    """Photorésistance de l'épreuve : R (kΩ) en fonction de l'éclairement E (lux)."""
    return 28.0 * (E / 8) ** -0.7


# ====================================================================== repère à origine quelconque
class Rep:
    def __init__(self, x0, x1, y0, y1, kx, ky):
        self.x0, self.x1, self.y0, self.y1, self.kx, self.ky = x0, x1, y0, y1, kx, ky
        self.W, self.H = (x1 - x0) * kx, (y1 - y0) * ky

    def X(self, v):
        return (v - self.x0) * self.kx

    def Y(self, v):
        return (v - self.y0) * self.ky

    def p(self, x, y):
        return f"({self.X(x):.3f},{self.Y(y):.3f})"

    def fond(self, gx, gy, lx, ly, fx, fy, tx, ty):
        def mult(v, pas):
            return abs(v / pas - round(v / pas)) < 1e-6
        s = ""
        for i in range(1, round((self.x1 - self.x0) / gx) + 1):
            v = self.x0 + i * gx
            s += f"\\draw[grille] ({self.X(v):.3f},0) -- ({self.X(v):.3f},{self.H:.3f});\n"
            if mult(v, lx):
                s += lab(self.X(v), -0.1, fx(v), "legG", "north")
        for i in range(1, round((self.y1 - self.y0) / gy) + 1):
            v = self.y0 + i * gy
            s += f"\\draw[grille] (0,{self.Y(v):.3f}) -- ({self.W:.3f},{self.Y(v):.3f});\n"
            if mult(v, ly):
                s += lab(-0.1, self.Y(v), fy(v), "legG", "east")
        s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({self.W + 0.35:.3f},0);\n"
        s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{self.H + 0.35:.3f});\n"
        if self.x0 == 0 and self.y0 == 0:
            s += lab(-0.08, -0.08, "$0$", "legG", "north east")
        else:
            s += lab(0.1, -0.1, fx(self.x0), "legG", "north") + lab(-0.1, 0.06, fy(self.y0), "legG", "east")
        s += lab(self.W + 0.35, -0.45, tx, "leg", "north east")
        s += lab(0, self.H + 0.42, ty, "leg", "south")
        return s

    def courbe(self, pts, st="courbe"):
        return f"\\draw[{st}] plot[smooth] coordinates {{" + " ".join(self.p(a, b) for a, b in pts) + "};\n"

    def droite(self, pts, st="courbe"):
        return f"\\draw[{st}] " + " -- ".join(self.p(a, b) for a, b in pts) + ";\n"

    def lecture(self, x, y, st="lecture", col="violet!75!black"):
        return (f"\\draw[{st}] ({self.X(x):.3f},0) -- {self.p(x, y)} -- (0,{self.Y(y):.3f});\n"
                + f"\\fill[{col}] {self.p(x, y)} circle (0.07);\n")


def ent(v):
    return f"${v:.0f}$"


def dec(nd):
    return lambda v: f"${fr(v, nd)}$"


# ====================================================================== ÉPREUVE : la veilleuse automatique
U_G, R_FIXE, I_MA, U_LDR = 5.0, 22.0, 0.10, 2.8        # V, kΩ, mA, V
U_R = U_G - U_LDR
R_LDR = U_LDR / I_MA                                      # kΩ
SEUIL = 24.0                                              # kΩ
POINTS["veilleuse"] = (U_R, R_FIXE * I_MA, R_LDR)


def veilleuse(valeurs=True, tensions=True, ur=("$U_R$", "legB"), extra=""):
    s = dip(0, -1.4, 0, 1.4, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    s += dip(0, 1.4, 1.4, 1.4, "A", "A", "otNavy") + dip(1.4, 1.4, 3.2, 1.4, "R") + lab(2.3, 1.22, "$R$", "leg", "north")
    s += dip(3.2, -1.4, 3.2, 1.4, "LDR") + lab(2.95, -0.62, "LDR", "leg", "north east")
    s += ligne((3.2, -1.4), (0, -1.4))
    s += ligne((3.2, 0.85), (5.0, 0.85)) + dip(5.0, 0.85, 5.0, -0.85, "V", "V", "otNavy") + ligne((5.0, -0.85), (3.2, -0.85))
    s += noeud(3.2, 0.85) + noeud(3.2, -0.85)
    s += I_fl(1.6, -1.4, "g", "$I$", "north")
    if valeurs:
        s += lab(0.7, 1.78, "$0{,}10$ mA", "legO", "south") + lab(5.0, -0.95, "$2{,}8$ V", "legO", "north")
    if tensions:
        s += U_fl(0.5, -0.45, 0.5, 0.45, "$U_G$", 0.62, 0, "west")
        s += U_fl(2.75, 1.85, 1.85, 1.85, ur[0], 2.3, 1.93, "south", ur[1])
        s += U_fl(3.62, -0.45, 3.62, 0.45, "$U_{\\text{LDR}}$", 3.72, 0, "west")
    return fig(s + extra)


FIGURES["ex_enonce"] = veilleuse()
FIGURES["x1_corrige"] = veilleuse(tensions=False, extra=(
    "\\draw[anneauV] (0.7,1.4) circle (0.44);\n\\draw[anneauV] (5.0,0) circle (0.44);\n"
    + notes(-0.75, -2.0, [("ampèremètre : en série", "legV", 0.45), ("voltmètre : en dérivation,", "legV", 0.45),
                          ("aux bornes de la LDR", "legV", 0.45)])))
FIGURES["x3_corrige"] = veilleuse(ur=("$U_R = 2{,}2$ V", "legV"), extra=(
    "\\draw[boucleV] (1.24,0.0) arc (180:-150:0.36);\n"
    + notes(-0.75, -2.0, [("parcours (vert) : $U_G - U_R - U_{\\text{LDR}} = 0$", "legV", 0.5),
                          ("$U_R = 5{,}0 - 2{,}8 = 2{,}2$ V", "legV", 0.45)])))
FIGURES["x4_corrige"] = veilleuse(tensions=False, extra=(
    I_fl(1.62, 1.4, "d") + I_fl(3.2, 1.12, "b")
    + lab(4.1, 0.97, "$I_V \\approx 0$", "legV", "south")
    + notes(-0.75, -2.0, [("même intensité partout : $0{,}10$ mA", "legV", 0.45),
                          ("voltmètre : courant presque nul", "legV", 0.45)])))


def x2_corrige():
    s = "\\node[affich] (a) at (0,0) {$0{,}10$ mA};\n"
    s += "\\node[boiteV] (b) at (4.0,0) {$1{,}0 \\times 10^{-4}$ A};\n"
    s += "\\draw[flecheV] (a.east) -- (b.west) node[midway,above,legV] {$\\times 10^{-3}$};\n"
    s += notes(-0.9, -0.65, [("$1$ mA $= 10^{-3}$ A $= 0{,}001$ A", "legV", 0.45),
                             ("$0{,}10$ mA $= 0{,}000\\,10$ A", "legV", 0.45)])
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def chaine_v(textes, notes_d, larg=3.0, st_notes="legV"):
    s = ""
    for j, t in enumerate(textes):
        if j == 0:
            s += f"\\node[boite,text width={larg}cm] (b0) at (0,0) {{{t}}};\n"
        else:
            s += f"\\node[boite,text width={larg}cm,below=0.42cm of b{j - 1}] (b{j}) {{{t}}};\n"
            s += f"\\draw[flecheV] (b{j - 1}.south) -- (b{j}.north);\n"
        if notes_d and notes_d[j]:
            s += f"\\node[{st_notes},anchor=west] at ([xshift=0.3cm]b{j}.east) {{{notes_d[j]}}};\n"
    return s


FIGURES["x5_corrige"] = fig(chaine_v(
    ["l'éclairement diminue", "$R_{\\text{LDR}}$ augmente", "$U_{\\text{LDR}}$ augmente", "le programme compare\\\\$R$ au seuil",
     "la veilleuse s'allume"],
    ["grandeur physique", "capteur", "signal électrique", "microcontrôleur", "action"]))


def x6_corrige():
    r = Rep(0, 0.12, 0, 3.0, 45.0, 1.1)
    s = r.fond(0.02, 0.5, 0.02, 0.5, dec(2), dec(1), "$I$ (mA)", "$U$ (V)")
    s += r.droite([(0, 0), (0.12, R_FIXE * 0.12)])
    s += lab(r.X(0.12) + 0.1, r.Y(R_FIXE * 0.12), "$R$", "legN", "west")
    s += f"\\draw[lectV] ({r.X(0.10):.3f},0) -- {r.p(0.10, U_LDR)};\n"
    s += f"\\draw[lectV] {r.p(0.10, U_R)} -- (0,{r.Y(U_R):.3f});\n\\draw[lectV] {r.p(0.10, U_LDR)} -- (0,{r.Y(U_LDR):.3f});\n"
    s += f"\\draw[lectV] ({r.X(0.08):.3f},0) -- {r.p(0.08, R_FIXE * 0.08)} -- (0,{r.Y(R_FIXE * 0.08):.3f});\n"
    s += pt(r.X(0.10), r.Y(U_R), "otGreenDark", 0.07) + pt(r.X(0.08), r.Y(R_FIXE * 0.08), "otGreenDark", 0.07)
    s += pt(r.X(0.10), r.Y(U_LDR), "otOrange!85!black", 0.08) + lab(r.X(0.10), r.H + 0.06, "LDR", "legO", "south")
    s += notes(-0.6, -0.95, [("$U_R = 22\\,000 \\times 1{,}0 \\times 10^{-4} = 2{,}2$ V", "legV", 0.45),
                             ("$0{,}08$ mA : $U_R = 1{,}76$ V", "legV", 0.45),
                             ("LDR : $\\dfrac{2{,}8}{1{,}0 \\times 10^{-4}} = 28\\,000\\ \\Omega$", "legV", 0.5)])
    POINTS["x6"] = (R_FIXE * 0.08, R_FIXE * I_MA)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()

E_X7 = [4, 4.5, 5, 6, 7, 8, 9, 10, 12, 14, 17, 20, 25, 30, 35, 40, 45, 50]


def x7(cor=False):
    r = Rep(0, 50, 0, 48, 0.11, 0.075)
    s = r.fond(2, 4, 10, 8, ent, ent, "$E$ (lux)", "$R$ (k$\\Omega$)")
    s += r.courbe([(e, ldr(e)) for e in E_X7])
    if cor:
        s += r.lecture(8, ldr(8)) + r.lecture(10, ldr(10))
        s += notes(-0.5, -0.95, [("$28$ k$\\Omega$ $\\rightarrow$ $E \\approx 8$ lux", "legV", 0.45),
                                 ("$10$ lux $\\rightarrow$ $R \\approx 24$ k$\\Omega$ (le seuil)", "legV", 0.45),
                                 ("de $4$ à $8$ lux : $R$ perd $17$ k$\\Omega$ ;", "legV", 0.45),
                                 ("de $40$ à $50$ lux : à peine $1{,}3$ k$\\Omega$", "legV", 0.45)])
    POINTS["x7"] = (ldr(8), ldr(10), ldr(4) - ldr(8), ldr(40) - ldr(50))
    return fig(s)


FIGURES["x7_enonce"] = x7()
FIGURES["x7_corrige"] = x7(cor=True)


def x8_corrige():
    s = "\\node[boite,text width=3.4cm] (b0) at (0,0) {$R = \\dfrac{2{,}8}{0{,}10} = 28$ k$\\Omega$};\n"
    s += "\\node[boite,text width=2.0cm,below=0.6cm of b0] (b1) {$28 > 24$ ?};\n"
    s += "\\node[boiteV,text width=3.4cm,below=0.7cm of b1] (b2) {« veilleuse allumée »};\n"
    s += "\\node[boiteG,text width=2.2cm,right=0.9cm of b1] (b3) {« veilleuse éteinte »};\n"
    s += "\\draw[fl] (b0.south) -- (b1.north);\n"
    s += "\\draw[flecheV] (b1.south) -- (b2.north) node[midway,anchor=west,legV,xshift=0.1cm] {oui};\n"
    s += "\\draw[fl,otMuted] (b1.east) -- (b3.west) node[midway,above,legG] {non};\n"
    s += notes(-1.9, -3.75, [("lumière allumée : $R < 24$ k$\\Omega$,", "legV", 0.45),
                             ("donc « veilleuse éteinte »", "legV", 0.45),
                             ("$U = 2{,}0$ et $I = 0{,}12$ : $R \\approx 16{,}7 < 24$", "legV", 0.45)])
    POINTS["x8"] = 2.0 / 0.12
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()


# ====================================================================== QUIZ 1 : mesures et lois des circuits
def a1_corrige():
    s = dip(0, -1.1, 0, 1.1, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    s += dip(0, 1.1, 3.0, 1.1, "A", "A", "otNavy") + dip(3.0, 1.1, 3.0, -1.1, "A", "M") + ligne((3.0, -1.1), (0, -1.1))
    s += lab(3.35, 0, "moteur", "leg", "west")
    s += I_fl(0.55, 1.1, "d", "$I$", "north") + I_fl(1.5, -1.1, "g")
    s += "\\draw[anneauV] (1.5,1.1) circle (0.44);\n"
    s += lab(1.08, 1.36, "A (ou mA)", "legV", "south east") + lab(1.92, 1.36, "COM", "legV", "south west")
    s += notes(-0.75, -1.5, [("en série : le courant traverse l'appareil", "legV", 0.45),
                             ("il entre par A (ou mA), sort par COM", "legV", 0.45)])
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    s = "\\node[affich] (a) at (0,0) {$0{,}085$ A};\n"
    s += "\\node[boiteV] (b) at (3.6,0) {$85$ mA};\n"
    s += "\\draw[flecheV] (a.east) -- (b.west) node[midway,above,legV] {$\\times 1\\,000$};\n"
    s += notes(-1.0, -0.65, [("$1$ A $= 1\\,000$ mA :", "legV", 0.45),
                             ("virgule décalée de trois rangs", "legV", 0.45),
                             ("$8{,}5$ mA $= 0{,}0085$ A : dix fois moins", "legR", 0.45)])
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3(cor=False):
    s = ligne((0.1, 0), (1.8, 0)) + I_fl(0.7, 0, "d") + lab(0.7, 0.14, "$0{,}84$ A", "legO", "south")
    s += noeud(1.8, 0, "N", "south east")
    s += ligne((1.8, -1.0), (1.8, 1.0))
    for y, kind, txt in ((1.0, "L", ""), (0.0, "R", ""), (-1.0, "A", "M")):
        s += ligne((1.8, y), (3.5, y)) + dip(3.5, y, 4.7, y, kind, txt)
    s += I_fl(2.75, 1.0, "d") + lab(2.75, 1.14, "$0{,}26$ A", "legO", "south")
    s += I_fl(2.75, 0.0, "d") + lab(2.75, 0.14, "$0{,}35$ A", "legO", "south")
    s += I_fl(2.75, -1.0, "d")
    if cor:
        s += lab(2.75, -0.86, "$I_3 = 0{,}23$ A", "legV", "south")
        s += notes(-0.1, -1.45, [("loi des nœuds en N :", "legV", 0.45),
                                 ("$0{,}84 = 0{,}26 + 0{,}35 + I_3$", "legV", 0.45),
                                 ("$I_3 = 0{,}84 - 0{,}26 - 0{,}35 = 0{,}23$ A", "legV", 0.45)])
    else:
        s += lab(2.75, -0.86, "$I_3$ ?", "legO", "south")
    return fig(s)


FIGURES["a3_enonce"] = a3()
FIGURES["a3_corrige"] = a3(cor=True)


def a4_corrige():
    s = dip(0, -1.3, 0, 1.3, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    s += dip(0, 1.3, 2.0, 1.3, "L") + lab(1.0, 1.0, "L$_1$", "leg", "north")
    s += ligne((2.0, 1.3), (3.6, 1.3)) + dip(2.0, 1.3, 2.0, -1.3, "L") + lab(2.3, 0, "L$_2$", "leg", "west")
    s += dip(3.6, 1.3, 3.6, -1.3, "R") + lab(3.85, 0, "$R$", "leg", "west") + ligne((3.6, -1.3), (0, -1.3))
    s += noeud(2.0, 1.3) + noeud(2.0, -1.3)
    s += lab(2.0, 1.42, "nœud N", "legV", "south") + lab(2.0, -1.42, "nœud M", "legV", "north")
    s += "\\draw[boucleV] (0.62,0.05) arc (180:-150:0.38);\n" + lab(1.0, -0.5, "maille", "legV", "north")
    s += notes(-0.75, -1.95, [("nœud : point relié à trois fils", "legV", 0.45),
                              ("maille : chemin fermé (G, L$_1$, L$_2$)", "legV", 0.45),
                              ("G et L$_1$ en série : même courant", "legV", 0.45),
                              ("L$_2$ et $R$ en dérivation : même tension", "legV", 0.45)])
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5(cor=False):
    s = dip(0, -1.4, 0, 1.4, "G", plus=True) + lab(-0.45, 0, "$G$", "leg", "east")
    s += dip(0, 1.4, 1.8, 1.4, "A", "M") + dip(1.8, 1.4, 3.6, 1.4, "L") + dip(3.6, 1.4, 3.6, -1.4, "R")
    s += ligne((3.6, -1.4), (0, -1.4))
    s += lab(0.9, 1.05, "moteur", "leg", "north") + lab(2.7, 1.1, "lampe", "leg", "north") + lab(3.35, 0, "$R$", "leg", "east")
    s += I_fl(1.8, -1.4, "g", "$I$", "north")
    s += U_fl(0.5, -0.45, 0.5, 0.45, "$U_G$", 0.62, 0, "west")
    s += U_fl(1.35, 1.85, 0.45, 1.85, "$U_M$", 0.9, 1.93, "south")
    s += U_fl(3.15, 1.85, 2.25, 1.85, "$U_L$", 2.7, 1.93, "south")
    s += U_fl(4.05, -0.45, 4.05, 0.45, "$U_R$" if not cor else "$U_R = 1{,}3$ V", 4.17, 0, "west", "legB" if not cor else "legV")
    if cor:
        s += "\\draw[boucleV] (1.44,-0.2) arc (180:-150:0.36);\n"
        s += notes(-0.75, -1.95, [("parcours (vert) : $U_G - U_M - U_L - U_R = 0$", "legV", 0.5),
                                  ("$U_R = 7{,}5 - 4{,}1 - 2{,}1 = 1{,}3$ V", "legV", 0.45)])
    return fig(s)


FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ====================================================================== QUIZ 2 : caractéristique et loi d'Ohm
def pile_b1(i):
    return 7.0 - 4 * i


def lampe_b1(i):
    return 3 * i + 50 * i ** 3


def b1(cor=False):
    r = Rep(0, 0.5, 0, 8, 10.0, 0.42)
    s = r.fond(0.1, 1, 0.1, 2, dec(1), ent, "$I$ (A)", "$U$ (V)")
    s += r.droite([(0, pile_b1(0)), (0.5, pile_b1(0.5))], "courbe")
    s += r.droite([(0, 0), (0.5, 7.0)], "courbeV" if cor else "courbe")
    s += r.courbe([(i / 100, lampe_b1(i / 100)) for i in range(0, 41, 2)], "courbe")
    s += lab(r.X(0.5) + 0.1, r.Y(pile_b1(0.5)), "(a)", "legN", "west")
    s += lab(r.X(0.5) + 0.1, r.Y(7.0), "(b)", "legV" if cor else "legN", "west")
    s += lab(r.X(0.40) + 0.1, r.Y(lampe_b1(0.40)), "(c)", "legN", "west")
    if cor:
        s += notes(-0.5, -0.95, [("(b) : droite par l'origine, $U = R \\times I$", "legV", 0.45),
                                 ("c'est le conducteur ohmique", "legV", 0.45),
                                 ("(a) : une pile ; (c) : une lampe", "legG", 0.45)])
    return fig(s)


FIGURES["b1_enonce"] = b1()
FIGURES["b1_corrige"] = b1(cor=True)


def b2_corrige():
    r = Rep(0, 25, 0, 9, 0.22, 0.38)
    s = r.fond(5, 1, 5, 3, ent, ent, "$I$ (mA)", "$U$ (V)")
    s += r.droite([(0, 0), (25, 0.33 * 25)])
    s += r.lecture(21, 0.33 * 21, "lectV", "otGreenDark")
    s += notes(-0.4, -0.95, [("droite : $R = 330\\ \\Omega$", "legN", 0.45),
                             ("$21$ mA $= 0{,}021$ A", "legV", 0.45),
                             ("$U = 330 \\times 0{,}021 = 6{,}93$ V", "legV", 0.45)])
    POINTS["b2"] = 330 * 0.021
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3(cor=False):
    r = Rep(0, 8, 0, 12, 0.68, 0.3)
    s = r.fond(1, 1, 2, 3, ent, ent, "$I$ (mA)", "$U$ (V)")
    s += r.droite([(0, 0), (8, 12)])
    if cor:
        s += r.lecture(6, 9, "lectV", "otGreenDark")
        s += notes(-0.4, -0.95, [("$I = 6$ mA $= 0{,}006$ A ; $U = 9$ V", "legV", 0.45),
                                 ("$R = \\dfrac{9}{0{,}006} = 1\\,500\\ \\Omega$", "legV", 0.5)])
    POINTS["b3"] = 9 / 0.006
    return fig(s)


FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(cor=True)

B4_PTS = [(4, 1.5), (8, 3.2), (12, 4.6), (16, 6.3), (20, 7.8)]


def b4_corrige():
    r = Rep(0, 24, 0, 9, 0.23, 0.38)
    s = r.fond(4, 1, 4, 3, ent, ent, "$I$ (mA)", "$U$ (V)")
    s += r.droite([(0, 0), (23, 0.39 * 23)], "courbeV")
    s += "".join(f"\\fill[otOrange!85!black] {r.p(i, u)} circle (0.07);\n" for i, u in B4_PTS)
    a, b = (8, 0.39 * 8), (20, 0.39 * 20)
    s += f"\\draw[triV] {r.p(*a)} -- {r.p(b[0], a[1])} -- {r.p(*b)};\n"
    s += lab(r.X(14), r.Y(a[1]) - 0.06, "$\\Delta I$", "legV", "north")
    s += lab(r.X(20) + 0.1, r.Y((a[1] + b[1]) / 2), "$\\Delta U$", "legV", "west")
    s += notes(-0.4, -0.95, [("points : les couples $(I ; U)$ mesurés", "legO", 0.45),
                             ("droite moyenne, par l'origine", "legV", 0.45),
                             ("pente : $R = \\dfrac{\\Delta U}{\\Delta I}$", "legV", 0.5)])
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

E_B5, K_B5, R_B5 = 8.0, 2.0, 18.0
I_P = E_B5 / (R_B5 + K_B5)
POINTS["b5"] = (I_P, R_B5 * I_P)


def b5(cor=False):
    r = Rep(0, 0.5, 0, 9, 10.0, 0.36)
    s = r.fond(0.1, 1, 0.1, 3, dec(1), ent, "$I$ (A)", "$U$ (V)")
    s += r.droite([(0, E_B5), (0.5, E_B5 - K_B5 * 0.5)], "courbeO")
    s += r.droite([(0, 0), (0.5, R_B5 * 0.5)])
    s += lab(r.X(0.5) + 0.1, r.Y(E_B5 - K_B5 * 0.5), "pile", "legO", "west")
    s += lab(r.X(0.5) + 0.3, r.H + 0.08, "conducteur ohmique", "legN", "south east")
    if cor:
        s += r.lecture(I_P, R_B5 * I_P, "lectV", "otGreenDark")
        s += notes(-0.4, -0.95, [("intersection : $I \\approx 0{,}40$ A ; $U \\approx 7{,}2$ V", "legV", 0.5),
                                 ("$R = \\dfrac{7{,}2}{0{,}40} = 18\\ \\Omega$", "legV", 0.75),
                                 ("$8{,}0$ V : tension de la pile à courant nul", "legO", 0.45)])
    return fig(s)


FIGURES["b5_enonce"] = b5()
FIGURES["b5_corrige"] = b5(cor=True)


# ====================================================================== QUIZ 3 : les capteurs
def c1_corrige():
    def y(x):
        return 0.9 * (x / 1.5) ** -0.9
    s = "\\draw[otInk!70,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (5.3,0);\n"
    s += "\\draw[otInk!70,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (0,3.3);\n"
    s += lab(5.3, -0.12, "éclairement $E$", "leg", "north east") + lab(0, 3.38, "résistance $R$", "leg", "south")
    s += "\\draw[courbe] plot[smooth] coordinates {" + " ".join(f"({x:.3f},{y(x):.3f})" for x in
                                                                (0.5, 0.6, 0.75, 0.9, 1.1, 1.4, 1.8, 2.3, 2.9, 3.6, 4.3, 5.0)) + "};\n"
    s += pt(0.6, y(0.6), "otGreenDark", 0.08) + pt(4.0, y(4.0), "otGreenDark", 0.08)
    s += lab(0.8, 2.35, "lampe éteinte :\\\\$R$ grande", "legV", "west")
    s += lab(4.0, y(4.0) + 0.2, "lampe allumée :\\\\$R$ petite", "legV", "south")
    s += notes(-0.3, -0.6, [("plus de lumière : résistance plus faible", "legV", 0.45)])
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    r = Rep(-20, 30, 0, 240, 0.11, 0.015)
    s = r.fond(5, 20, 10, 40, ent, ent, "$\\theta$ (°C)", "$R$ (k$\\Omega$)")
    s += r.courbe([(t, ctn(*CTN_Q, t)) for t in range(-20, 31, 2)])
    r1, r2 = ctn(*CTN_Q, -18), ctn(*CTN_Q, 23)
    s += r.lecture(-18, r1, "lectV", "otGreenDark") + r.lecture(23, r2, "lectV", "otGreenDark")
    s += notes(-0.5, -0.95, [("congélateur ($-18$ °C) : $\\approx 190$ k$\\Omega$", "legV", 0.45),
                             ("cuisine ($23$ °C) : $\\approx 24$ k$\\Omega$", "legV", 0.45),
                             ("plus froid : résistance plus grande", "legV", 0.45)])
    POINTS["c2"] = (r1, r2)
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def bain(cor=False, prog=False):
    r = Rep(30, 45, 8, 20, 0.27 if prog else 0.37, 0.3)
    s = ""
    if prog:
        s += f"\\fill[zoneV] (0,{r.Y(12.9):.3f}) rectangle ({r.W:.3f},{r.Y(14.5):.3f});\n"
    s += r.fond(1, 1, 5, 2, ent, ent, "$\\theta$ (°C)", "$R$ (k$\\Omega$)")
    s += r.courbe([(t, ctn(*CTN_Q, t)) for t in range(30, 46)])
    if cor:
        t = theta_de(13.4)
        s += r.lecture(t, 13.4)
        s += notes(-0.5, -0.95, [("$13{,}4$ k$\\Omega$ $\\rightarrow$ $\\theta \\approx 37$ °C", "legV", 0.45)])
        POINTS["c3"] = t
    if prog:
        s += f"\\draw[lectV] (0,{r.Y(12.9):.3f}) -- ({r.W:.3f},{r.Y(12.9):.3f});\n"
        s += f"\\draw[lectV] (0,{r.Y(14.5):.3f}) -- ({r.W:.3f},{r.Y(14.5):.3f});\n"
        s += lab(r.W + 0.12, r.Y(13.7), "bain prêt", "legV", "west")
        s += lab(r.W + 0.12, r.Y(17.2), "trop froid", "legV", "west")
        s += lab(r.W + 0.12, r.Y(10.4), "trop chaud", "legV", "west")
        t = theta_de(15.0)
        s += r.lecture(t, 15.0)
        s += notes(-0.5, -0.95, [("bande verte : $12{,}9$ à $14{,}5$ k$\\Omega$,", "legV", 0.45),
                                 ("soit $38$ à $35$ °C : « bain prêt »", "legV", 0.45),
                                 ("$R = 15{,}0$ k$\\Omega$ : $\\theta \\approx 34$ °C, « trop froid »", "legV", 0.45)])
        POINTS["c5"] = (theta_de(12.9), theta_de(14.5), t)
    return fig(s)


FIGURES["c3_enonce"] = bain()
FIGURES["c3_corrige"] = bain(cor=True)
FIGURES["c5_corrige"] = bain(prog=True)


def c4_corrige():
    s = chaine_v(["échantillons de terre\\\\d'humidité connue", "résistance de la sonde\\\\dans chaque échantillon",
                  "courbe d'étalonnage", "sonde dans le pot :\\\\résistance mesurée", "humidité lue\\\\sur la courbe"],
                 None, larg=4.3)
    s += "\\draw[triV] ([xshift=0.25cm]b0.north east) -- ([xshift=0.25cm]b2.south east) node[midway,rotate=-90,anchor=south,legV,yshift=0.08cm] {étalonnage};\n"
    s += "\\draw[triV] ([xshift=0.25cm]b3.north east) -- ([xshift=0.25cm]b4.south east) node[midway,rotate=-90,anchor=south,legV,yshift=0.08cm] {utilisation};\n"
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()
