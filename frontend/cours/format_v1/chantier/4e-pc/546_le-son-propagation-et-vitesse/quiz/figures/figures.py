# -*- coding: utf-8 -*-
r"""Figures du quiz « Le son : propagation et vitesse » (physique-chimie 4e, notion 546).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les dessins du cours (figures/figures.py : haut_parleur, air_couches, personnage, tambour, orage, falaise,
echelle_db, carte) : une source qui vibre, l'air qui vibre sur place, l'aller-retour de l'écho, l'échelle des fréquences
(20 Hz et 20 000 Hz) et des niveaux sonores (85 dB). Réponses en vert foncé ; énoncés et contexte sans vert et sans
réponse ; aucun texte posé sur un trait ; largeur ≤ 730 px. Valeurs relues par verif_quiz.py (FREQ, DUREES).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig546_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
ROUGE = "red!70!black"
lab, sol, personnage, fleche, cote_h, ondes = _c.lab, _c.sol, _c.personnage, _c.fleche, _c.cote_h, _c.ondes
haut_parleur, air_couches, tambour, falaise, carte, tikz = _c.haut_parleur, _c.air_couches, _c.tambour, _c.falaise, _c.carte, _c.tikz
V_AIR, V_EAU = _c.V_AIR, _c.V_EAU

# fréquences marquées et durées (relues par la vérification)
FREQ = {"c1": (50, 5000), "c2": (30000,), "x6": (12, 4000, 25000)}
NIVEAUX = {"c5": 103, "x8": 106}


def f(v):
    return f"{v:.3f}"


def fig(*corps):
    return "\\begin{tikzpicture}\n" + "".join(corps) + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(xc, yc, w, h, t, ton="navy"):
    rem, cont, st = {"navy": ("otSky", "otNavy", "cel"), "vert": ("otGreen!18", VD, f"cel,text={VD}")}[ton]
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(xc - w / 2)},{f(yc - h / 2)}) "
            f"rectangle ({f(xc + w / 2)},{f(yc + h / 2)});\n" + noeud(xc, yc, t, st))


def pile_boites(lignes, w=5.0, pas=0.4):
    s, y = "", 0.0
    for i, (t, ton, h) in enumerate(lignes):
        s += boite(w / 2, y - h / 2, w, h, t, ton)
        if i < len(lignes) - 1:
            col = VD if lignes[i + 1][1] == "vert" else "otNavy"
            s += f"\\draw[fl,{col}] ({f(w / 2)},{f(y - h - 0.04)}) -- ({f(w / 2)},{f(y - h - pas + 0.04)});\n"
        y -= h + pas
    return s


def tableau(lignes, larg, h=0.56, styles=None):
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne_ in enumerate(lignes):
        for j, t in enumerate(ligne_):
            s += noeud((xs[j] + xs[j + 1]) / 2, -i * h - h / 2, t, styles[i][j] if styles else "cel")
    H = len(lignes) * h
    s += f"\\draw[tabT] (0,0) rectangle ({f(xs[-1])},{f(-H)});\n"
    for x in xs[1:-1]:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(-H)});\n"
    for i in range(1, len(lignes)):
        s += f"\\draw[tabT] (0,{f(-i * h)}) -- ({f(xs[-1])},{f(-i * h)});\n"
    return s


# ====================================================================== échelle des fréquences (réduite à 6,3 cm)
X20, X20K, XFIN = 0.9, 4.1, 5.0


def x_freq(fr_):
    if fr_ < 20:
        return X20 * fr_ / 20
    if fr_ <= 20000:
        return X20 + (X20K - X20) * (math.log10(fr_) - math.log10(20)) / 3
    return X20K + (XFIN - X20K) * min(1.0, math.log10(fr_) - math.log10(20000))


def echelle_freq(marques, legende):
    """marques : (fréquence, texte, rang) ; rang 1 = étiquette plus haut (évite un chevauchement)."""
    s = ""
    for x0, x1, col, nom in ((0.0, X20, "blue!12", "infrasons"), (X20, X20K, "green!14", "sons audibles"), (X20K, XFIN, "orange!18", "ultrasons")):
        s += f"\\filldraw[fill={col},draw=otInk!55,line width=0.6pt] ({f(x0)},0) rectangle ({f(x1)},0.5);\n"
        s += lab((x0 + x1) / 2, 0.25 if x0 == X20 else -0.7, nom, "legN", "center" if x0 == X20 else "north")
    s += f"\\draw[otInk!75,line width=0.8pt,-{{Stealth[length=2.2mm]}}] ({f(XFIN)},0.25) -- ({f(XFIN + 0.4)},0.25);\n"
    s += lab(XFIN + 0.45, 0.25, "$f$ (Hz)", "leg", "west")
    for x, t in ((X20, "$20$ Hz"), (X20K, "$20~000$ Hz")):
        s += f"\\draw[otInk!80,line width=0.9pt] ({f(x)},0) -- ({f(x)},-0.18);\n" + lab(x, -0.2, t, "legP", "north")
    for fr_, t, rang in marques:
        x = x_freq(fr_)
        yl = 0.74 + 0.5 * rang
        s += f"\\fill[red!70!black] ({f(x)},0.5) -- ({f(x - 0.1)},0.72) -- ({f(x + 0.1)},0.72) -- cycle;\n"
        if rang:
            s += f"\\draw[red!70!black,line width=0.5pt] ({f(x)},0.72) -- ({f(x)},{f(yl)});\n"
        s += lab(x, yl, t, "legR", "south")
    s += lab(XFIN / 2, -1.25, legende, LV, "north")
    return fig(s)


# ====================================================================== quiz 1
def regle(cor=True):
    s = "\\filldraw[fill=brown!30,draw=brown!60!black,line width=0.7pt] (0,-0.5) rectangle (3.0,0);\n"
    s += "\\filldraw[fill=otNavy!35,draw=otInk!75,line width=0.6pt] (1.6,0) rectangle (4.7,0.08);\n"
    s += "\\filldraw[fill=orange!30!white,draw=otInk!60,line width=0.5pt] (2.2,0.2) ellipse (0.32 and 0.12);\n"
    for dy in (0.5, -0.42):
        s += f"\\draw[otOrange!85!black,line width=0.8pt,dashed] (3.0,0.04) .. controls (3.8,0.04) and (4.3,{f(dy * 0.6)}) .. (4.7,{f(dy)});\n"
    s += "\\draw[otOrange!85!black,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (4.95,-0.38) -- (4.95,0.46);\n"
    s += lab(2.2, 0.35, "main qui maintient la règle", "legG", "south")
    s += lab(1.5, -0.62, "table", "leg", "north")
    if cor:
        s += lab(3.9, -0.62, "l’extrémité vibre :\\\\la règle produit un son", LV, "north")
    return fig(s)


FIGURES["a1_corrige"] = regle()


def hp_bille():
    s = "\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.7pt] (-0.32,0) rectangle (0.32,0.45);\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!80,line width=0.7pt] (-0.32,0.45) -- (-0.75,0.95) -- (0.75,0.95) -- (0.32,0.45) -- cycle;\n"
    for dy in (0.08, -0.08):
        s += f"\\draw[otOrange!85!black,line width=0.8pt,dashed] (-0.75,{f(0.95 + dy)}) .. controls (-0.25,{f(0.95 + 2.2 * dy)}) and (0.25,{f(0.95 + 2.2 * dy)}) .. (0.75,{f(0.95 + dy)});\n"
    s += "\\filldraw[fill=red!55,draw=otInk!80,line width=0.6pt] (0,1.5) circle (0.13);\n"
    s += "\\draw[otMuted,line width=0.6pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (0.32,1.2) -- (0.32,1.72);\n"
    s += lab(0.45, 1.5, "bille qui sautille", "leg", "west")
    s += lab(0.9, 0.95, "membrane", "leg", "west")
    s += lab(0.6, -0.15, "la membrane vibre :\\\\elle fait sautiller la bille", LV, "north")
    return fig(s)


FIGURES["a2_corrige"] = hp_bille()
FIGURES["a3_corrige"] = fig(pile_boites([(r"1. l’archet fait vibrer\\la corde", "vert", 0.85),
                                         (r"2. la caisse et l’air\\voisin vibrent", "vert", 0.85),
                                         (r"3. la vibration se propage\\dans l’air", "vert", 0.85),
                                         (r"4. le tympan de\\l’auditeur vibre", "vert", 0.85)], w=4.8))


def table_bois():
    s = "\\filldraw[fill=brown!30,draw=brown!60!black,line width=0.7pt] (0,0) rectangle (5.4,0.46);\n"
    s += "\\draw[brown!60!black,line width=1.2pt] (0.3,0) -- (0.3,-0.6) (5.1,0) -- (5.1,-0.6);\n"
    s += lab(0.35, 0.58, "oreille collée", "leg", "south") + lab(5.05, 0.58, "ongle qui gratte", "leg", "south")
    s += ondes(4.85, 0.23, -1, 3, "otOrange!85!black", 0.1, 0.1)
    s += fleche(4.45, 0.23, 0.5, 0.23, "flV")
    s += lab(2.7, -0.75, "le son se propage dans le bois (solide),\\\\souvent mieux que dans l’air", LV, "north")
    return fig(s)


FIGURES["a4_corrige"] = table_bois()


def enceinte(cor=False):
    s = sol(-0.6, 5.4, 0.0)
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (-0.55,0) rectangle (0.5,0.4);\n"
    s += haut_parleur(0.0, 1.1)
    s += personnage(5.0, 0.0, 1.6, "otOrange!75", -1)
    s += lab(0.0, -0.12, "enceinte", "leg", "north") + lab(5.0, -0.12, "auditeur", "leg", "north")
    if cor:
        s += air_couches(0.65, 4.4, 0.5, 1.75, graine=5, n=120)
        s += fleche(1.4, 2.15, 3.6, 2.15, "flN") + lab(2.5, 2.25, "propagation de la vibration", "legN", "south")
        s += lab(2.4, -0.6, "zones serrées et espacées : les molécules\\\\vibrent sur place, seule la vibration voyage", LV, "north")
    else:
        s += ondes(0.6, 1.1, 1, 3, "otOrange!85!black")
    return fig(s)


FIGURES["a5_enonce"] = enceinte()
FIGURES["a5_corrige"] = enceinte(True)

# ====================================================================== quiz 2
VIT = [["milieu", "vitesse du son"], ["air", "environ $340$ m/s"], ["eau", "environ $1~500$ m/s"], ["acier", "environ $5~000$ m/s"],
       ["vide", "pas de son"]]
ST_VIT = [["cel,text=otMuted"] * 2] + [["cel", f"cel,text={VD}"]] * 4
FIGURES["b1_corrige"] = fig(tableau(VIT, [1.8, 3.4], h=0.56, styles=ST_VIT),
                            lab(2.6, -3.0, "plus rapide dans les liquides et les solides", LV, "north"))


def baleine(cor=False):
    s = "\\fill[cyan!12] (-0.4,-1.9) rectangle (5.2,0);\n\\draw[blue!55!black,line width=0.9pt] (-0.4,0) -- (5.2,0);\n"
    s += "\\filldraw[fill=otNavy!45,draw=otInk!75,line width=0.6pt] (0.6,-0.9) ellipse (0.6 and 0.26);\n"
    s += "\\filldraw[fill=otNavy!45,draw=otInk!75,line width=0.6pt] (0.02,-0.9) -- (-0.3,-0.65) -- (-0.3,-1.15) -- cycle;\n"
    s += ondes(1.25, -0.9, 1, 3, "otOrange!85!black", 0.15, 0.14)
    s += "\\filldraw[fill=otOrange!70,draw=otInk!75,line width=0.6pt] (4.4,0) circle (0.12);\n"
    s += "\\draw[otInk!70,line width=0.7pt] (4.4,-0.12) -- (4.4,-0.75);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.6pt] (4.3,-1.05) rectangle (4.5,-0.75);\n"
    s += lab(4.25, -0.4, "hydrophone", "leg", "east") + lab(0.5, -0.58, "baleine", "leg", "south")
    if cor:
        s += cote_h(1.25, 4.3, -1.6, "$d = 1~500 \\times 4 = 6~000$ m", LV, dessous=False)
    else:
        s += cote_h(1.25, 4.3, -1.6, "$d = ?$", "leg", dessous=False)
    return fig(s)


FIGURES["b2_enonce"] = baleine()
FIGURES["b2_corrige"] = baleine(True)
FIGURES["b3_enonce"] = _c.orage("$d = ?$", "durée entre l’éclair\\\\et le tonnerre : $t = 7$ s", legende=False, x_obs=4.6)
FIGURES["b3_corrige"] = fig(carte([("$d = v \\times t = 340 \\times 7$", "leg"), ("$d = 2~380$ m, environ $2{,}4$ km", LV),
                                   ("contrôle : $7 \\div 3 \\approx 2{,}3$ km", "leg")], titre="distance de l’orage", larg=5.2))


def immeuble(x0, h=2.8):
    s = f"\\filldraw[fill=otInk!18,draw=otInk!75,line width=0.7pt] ({f(x0)},0) rectangle ({f(x0 + 1.1)},{f(h)});\n"
    for i in range(5):
        for j in range(2):
            x, y = x0 + 0.2 + 0.45 * j, 0.35 + 0.5 * i
            s += f"\\filldraw[fill=cyan!20,draw=otInk!60,line width=0.4pt] ({f(x)},{f(y)}) rectangle ({f(x + 0.25)},{f(y + 0.28)});\n"
    return s


def echo(obstacle, xo, d_txt, d_st, legende, st_leg, fleches=True):
    s = sol(-0.6, xo + 1.5) + personnage(0.0, 0.0, 1.5, "otOrange!75", 1)
    s += immeuble(xo) if obstacle == "immeuble" else falaise(xo, 0.0, 2.6)
    if fleches:
        s += fleche(0.45, 1.35, xo - 0.1, 1.35, "flN") + lab((xo + 0.35) / 2, 1.45, "aller", "legN", "south")
        s += fleche(xo - 0.1, 0.85, 0.45, 0.85, "flB") + lab((xo + 0.35) / 2, 0.75, "retour", "legB", "north")
    s += cote_h(0.0, xo, -0.35, d_txt, d_st)
    if legende:
        s += lab(xo / 2, -0.95, legende, st_leg, "north")
    return fig(s)


FIGURES["b4_enonce"] = echo("immeuble", 4.2, "$d$", "leg", "écho entendu $0{,}7$ s après", "legG", fleches=False)
FIGURES["b4_corrige"] = echo("immeuble", 4.2, "$d = 119$ m", LV,
                             "aller-retour : $340 \\times 0{,}7 = 238$ m ;\\\\$d = 238 \\div 2 = 119$ m", LV)


def chauve_souris(x, y):
    s = f"\\filldraw[fill=black!75,draw=black!85,line width=0.5pt] ({f(x)},{f(y)}) ellipse (0.2 and 0.11);\n"
    for sg in (-1, 1):
        s += (f"\\filldraw[fill=black!65,draw=black!85,line width=0.5pt,line join=round] ({f(x + sg * 0.12)},{f(y + 0.03)}) -- "
              f"({f(x + sg * 0.6)},{f(y + 0.32)}) -- ({f(x + sg * 0.5)},{f(y + 0.05)}) -- ({f(x + sg * 0.62)},{f(y - 0.08)}) -- "
              f"({f(x + sg * 0.12)},{f(y - 0.05)}) -- cycle;\n")
    return s


def insecte(x, y):
    s = f"\\fill[otInk!80] ({f(x)},{f(y)}) ellipse (0.1 and 0.05);\n"
    s += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.4pt] ({f(x - 0.04)},{f(y + 0.1)}) ellipse (0.07 and 0.11);\n"
    s += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.4pt] ({f(x + 0.06)},{f(y + 0.1)}) ellipse (0.07 and 0.11);\n"
    return s


def chasse(cor=False):
    s = chauve_souris(0.0, 1.0) + insecte(4.8, 1.0)
    s += lab(0.1, 1.42, "chauve-souris", "leg", "south") + lab(4.8, 1.55, "insecte", "leg", "south")
    s += fleche(0.75, 1.3, 4.5, 1.3, "flN") + lab(2.65, 1.4, "ultrason", "legN", "south")
    s += fleche(4.55, 0.95, 0.75, 0.95, "flB") + lab(2.65, 0.85, "écho, $0{,}06$ s après", "legB", "north")
    if cor:
        s += cote_h(0.0, 4.8, 0.0, "$d = 340 \\times 0{,}06 \\div 2 = 10{,}2$ m", LV)
    else:
        s += cote_h(0.0, 4.8, 0.0, "$d$", "leg")
    return fig(s)


FIGURES["b5_enonce"] = chasse()
FIGURES["b5_corrige"] = chasse(True)

# ====================================================================== quiz 3
FIGURES["c1_corrige"] = echelle_freq([(50, "$50$ Hz", 0), (5000, "$5~000$ Hz", 0)],
                                     "plus la fréquence est grande,\\\\plus le son est aigu :\\\\$5~000$ Hz est le plus aigu")
FIGURES["c2_corrige"] = echelle_freq([(30000, "$30~000$ Hz", 0)], "au-delà de $20~000$ Hz : ultrason,\\\\inaudible pour l’oreille humaine")
FIGURES["c3_corrige"] = fig(pile_boites([(r"$2~640$ vibrations en $3$ s", "navy", 0.6),
                                         (r"$2~640 \div 3 = 880$\\vibrations par seconde", "vert", 0.85),
                                         (r"$f = 880$ Hz", "vert", 0.6)], w=4.4))


def sonometre(affiche):
    s = "\\filldraw[fill=otInk!15,draw=otInk!75,line width=0.8pt,rounded corners=4pt] (0,0) rectangle (1.9,2.0);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt] (0.85,2.0) rectangle (1.05,2.4);\n"
    s += "\\filldraw[fill=otInk!65,draw=otInk!80,line width=0.6pt] (0.95,2.55) circle (0.17);\n"
    s += "\\filldraw[fill=cyan!6,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (0.12,1.15) rectangle (1.78,1.75);\n"
    s += noeud(0.95, 1.45, affiche, "leg,font=\\otRegular\\fontsize{12}{14}\\selectfont")
    s += lab(0.95, -0.12, "sonomètre", "leg", "north")
    return s


FIGURES["c4_enonce"] = fig(sonometre("$96$ dB"))
DB4 = [(60, "conversation"), (85, "début du danger"), (96, "le spectacle"), (120, "seuil de douleur")]
FIGURES["c4_corrige"] = _c.echelle_db(DB4, danger=True, kdb=0.042).replace(
    "\\end{tikzpicture}", lab(1.6, -0.25, "$96$ dB $> 85$ dB : risque pour l’oreille,\\\\il faut se protéger", LV, "north") + "\\end{tikzpicture}")


def paliers(n_max, cible):
    """Durée maximale par jour : 480 min à 85 dB, divisée par 2 tous les 3 dB, jusqu'au niveau cible."""
    lignes, st = [["niveau", "durée maximale"]], [["cel,text=otMuted"] * 2]
    for k in range(n_max + 1):
        db, mn = 85 + 3 * k, 480 / 2 ** k
        t = f"${int(mn // 60)}$ h" if mn >= 60 else (f"${int(mn)}$ min" if mn == int(mn) else f"${str(mn).replace('.', '{,}')}$ min")
        lignes.append([f"${db}$ dB", t])
        st.append([f"cel,text={VD}"] * 2 if db == cible else ["cel"] * 2)
    s = tableau(lignes, [2.0, 3.2], h=0.46, styles=st)
    s += lab(2.6, -0.46 * len(lignes) - 0.15, "$+3$ dB : durée divisée par $2$", LV, "north")
    return fig(s)


FIGURES["c5_corrige"] = paliers(6, 103)

# ====================================================================== épreuve : le feu d'artifice de Zoé


def explosion(x, y, r=0.55):
    s = ""
    for k in range(10):
        a = math.radians(36 * k + 8)
        col = "otOrange!90!black" if k % 2 else "red!70!black"
        s += f"\\draw[{col},line width=0.9pt,line cap=round] ({f(x + 0.18 * math.cos(a))},{f(y + 0.18 * math.sin(a))}) -- ({f(x + r * math.cos(a))},{f(y + r * math.sin(a))});\n"
    return s


def lac():
    s = sol(-0.4, 0.9, 0.0) + sol(4.9, 6.3, 0.0)
    s += "\\fill[cyan!15] (0.9,-0.4) rectangle (4.9,0);\n\\draw[blue!55!black,line width=0.9pt] (0.9,0) -- (4.9,0);\n"
    s += "\\filldraw[fill=brown!40,draw=brown!60!black,line width=0.6pt] (0.9,0.05) rectangle (1.9,0.18);\n"
    s += "\\draw[brown!60!black,line width=1.0pt] (1.2,0.05) -- (1.2,-0.4) (1.7,0.05) -- (1.7,-0.4);\n"
    s += "\\draw[otOrange!85!black,line width=0.7pt,dash pattern=on 2pt off 2pt] (1.4,0.3) -- (1.4,2.0);\n"
    s += explosion(1.4, 2.6)
    s += personnage(5.6, 0.0, 1.4, "otOrange!75", -1)
    s += lab(1.4, -0.5, "ponton", "leg", "north") + lab(3.3, -0.5, "lac", "leg", "north") + lab(5.6, -0.12, "Zoé", "leg", "north")
    return s


FIGURES["x_contexte"] = fig(lac())


def grosse_caisse():
    s = tambour(0.0, 0.0, False)
    s += "\\filldraw[fill=orange!30!white,draw=otInk!60,line width=0.5pt] (-0.25,0.68) ellipse (0.3 and 0.1);\n"
    s += lab(-0.75, 0.75, "main posée\\\\sur la peau", "leg", "east")
    s += lab(0.0, -0.15, "la main bloque la peau : elle ne vibre plus,\\\\le son s’arrête", LV, "north")
    return fig(s)


FIGURES["x1_corrige"] = grosse_caisse()
FIGURES["x2_corrige"] = fig(explosion(0.0, 1.0, 0.45), air_couches(0.7, 4.6, 0.4, 1.6, graine=8, n=110), personnage(5.3, 0.2, 1.4, "otOrange!75", -1),
                            fleche(1.5, 2.0, 3.8, 2.0, "flN"), lab(2.65, 2.1, "la vibration se propage", "legN", "south"),
                            lab(2.6, 0.1, "les molécules d’air vibrent sur place :\\\\elles ne traversent pas le lac", LV, "north"))


def barres(vals, k=1.5):
    s = ""
    for i, (nom, t, txt, col) in enumerate(vals):
        y = -0.75 * i
        s += f"\\filldraw[fill={col},draw=otInk!70,line width=0.6pt] (0,{f(y)}) rectangle ({f(t * k)},{f(y + 0.45)});\n"
        s += lab(-0.15, y + 0.225, nom, "leg", "east") + lab(t * k + 0.12, y + 0.225, txt, "leg", "west")
    s += f"\\draw[otInk!70,line width=0.8pt] (0,0.6) -- (0,{f(-0.75 * (len(vals) - 1) - 0.15)});\n"
    return s


FIGURES["x3_corrige"] = fig(barres([("dans l’eau", 900 / V_EAU, "$0{,}6$ s", "cyan!40"), ("dans l’air", 900 / V_AIR, "$\\approx 2{,}6$ s", "otNavy!35")], k=1.2),
                            lab(1.9, -1.15, "même distance, $900$ m :\\\\$t = 900 \\div 1~500 = 0{,}6$ s dans l’eau", LV, "north"))
FIGURES["x4_corrige"] = fig(carte([("$d = v \\times t = 340 \\times 2{,}5$", "leg"), ("$d = 850$ m", LV),
                                   ("contrôle : $2{,}5 \\div 3 \\approx 0{,}8$ km", "leg")], titre="distance de l’explosion", larg=5.2))
FIGURES["x5_corrige"] = echo("colline", 4.2, "$d = 374$ m", LV, "aller-retour : $340 \\times 2{,}2 = 748$ m ;\\\\$d = 748 \\div 2 = 374$ m", LV)
FIGURES["x6_corrige"] = echelle_freq([(12, "$12$ Hz", 0), (4000, "$4~000$ Hz", 0), (25000, "$25~000$ Hz", 1)],
                                     "$12$ Hz : infrason ; $4~000$ Hz : audible ;\\\\$25~000$ Hz : ultrason")
FIGURES["x7_corrige"] = fig(carte([("son trop fort : oreille abîmée", LV), ("sifflements : les acouphènes,", "legR"),
                                   ("souvent définitifs", "legR"), ("se protéger : s’éloigner,", LV), ("porter des bouchons d’oreille", LV)],
                                  titre="près des fusées", larg=5.4))
FIGURES["x8_corrige"] = paliers(7, 106)
