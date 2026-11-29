# -*- coding: utf-8 -*-
"""Figures « album » de la notion 399 « Plans et déplacements » (CE1), refonte du 23/11.
Plateau quadrillé vu de dessus ; le pion est un disque ORANGE avec une flèche blanche qui montre son regard ;
le trajet est fléché en BLEU (une flèche par déplacement), le quart de tour est une flèche courbe VIOLETTE ;
départ D, arrivée en vert. Plans : zones vues de dessus avec leur nom."""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403
from album_ce1 import _f  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
V = "otGreenDark"
R_ = "red!70!black"
S = 0.75
ANG = {"haut": 90, "droite": 0, "bas": 270, "gauche": 180}


def T(corps, textes=(), y=0.0, col=V, x=0.0):
    o = corps
    for k, tx in enumerate(textes):
        o += t(x, y - 0.62 * k, tx, f"moy,text={col}", "north")
    return tikz(o)


def c(i, j):
    return ((i + 0.5) * S, (j + 0.5) * S)


def plateau(nx, ny, dep=None):
    o = f"\\filldraw[fill=otSky!50,draw=otMuted!70,line width=0.6pt] (0,0) grid[step={S}] ({nx * S:.3f},{ny * S:.3f});\n"
    o += f"\\draw[otMuted!70,line width=0.6pt] (0,0) grid[step={S}] ({nx * S:.3f},{ny * S:.3f});\n"
    o += f"\\draw[otNavy,line width=1.2pt] (0,0) rectangle ({nx * S:.3f},{ny * S:.3f});\n"
    if dep:
        x, y = c(*dep)
        o += f"\\fill[colC!25] ({x - S / 2:.3f},{y - S / 2:.3f}) rectangle ({x + S / 2:.3f},{y + S / 2:.3f});\n"
        o += t(x - S / 2 + 0.02, y - S / 2 + 0.01, "D", "petit,text=colC!80!black,inner sep=0.5pt,font=\\otRegular\\fontsize{6.5}{7}\\selectfont", "south west")
    return o


def pion(i, j, d, col="colC", regard=False):
    x, y = c(i, j)
    a = ANG[d]
    o = f"\\filldraw[fill={col},draw=otInk!70,line width=0.8pt] ({x:.3f},{y:.3f}) circle (0.2);\n"
    p1 = pol((x, y), a, 0.14)
    p2 = pol((x, y), a + 140, 0.125)
    p3 = pol((x, y), a - 140, 0.125)
    o += f"\\fill[white] {_f(p1)} -- {_f(p2)} -- {_f(p3)} -- cycle;\n"
    if regard:
        q1 = pol((x, y), a, 0.26)
        q2 = pol((x, y), a, 0.68)
        o += f"\\draw[fl,draw=colG,line width=1.6pt] {_f(q1)} -- {_f(q2)};\n"
    return o


def chemin(pts, col="colD", num=False):
    """Une flèche par déplacement (pts : cases successives où le pion s’arrête)."""
    o = ""
    for k in range(len(pts) - 1):
        a, b = c(*pts[k]), c(*pts[k + 1])
        u = vec(a, b)
        a2 = (a[0] + 0.24 * u[0], a[1] + 0.24 * u[1])
        b2 = (b[0] - 0.12 * u[0], b[1] - 0.12 * u[1])
        o += f"\\draw[fl,draw={col},line width=2.0pt] {_f(a2)} -- {_f(b2)};\n"
    return o


def pas_numeros(dep, d, n, col="colD"):
    """Numérote les cases franchies : 1, 2, … depuis dep dans la direction d."""
    o = ""
    di, dj = {"haut": (0, 1), "droite": (1, 0), "bas": (0, -1), "gauche": (-1, 0)}[d]
    for k in range(1, n + 1):
        x, y = c(dep[0] + k * di, dep[1] + k * dj)
        o += t(x - S / 2 + 0.04, y - S / 2 + 0.03, str(k), f"petit,text={col},inner sep=0.5pt,font=\\otRegular\\fontsize{{7}}{{8}}\\selectfont", "south west")
    return o


def quart(i, j, d1, d2, col="colG"):
    """Flèche courbe autour du pion : quart de tour de d1 vers d2 (sur place)."""
    x, y = c(i, j)
    a1, a2 = ANG[d1], ANG[d2]
    if a2 - a1 > 180:
        a2 -= 360
    if a1 - a2 > 180:
        a2 += 360
    r = 0.33
    p = pol((x, y), a1 + (8 if a2 > a1 else -8), r)
    e = a2 - (14 if a2 > a1 else -14)
    return f"\\draw[{col},line width=1.6pt,-{{Stealth[length=2.2mm]}}] {_f(p)} arc[start angle={a1 + (8 if a2 > a1 else -8)},end angle={e},radius={r}];\n"


def instr(x, y, txt, col="otNavy", w=4.3):
    return carte(x + w / 2, y, txt, w, 0.62, col, f"a,text={col}", 8)


def consignes(lignes, x0, y0, w=4.3):
    return "".join(instr(x0, y0 - k * 0.78, txt, w=w) for k, txt in enumerate(lignes))


# ---------------------------------------------------------------- plans vus de dessus
def zone(x, y, w, h, nom, fond="otSky", col="otNavy", st="a"):
    return (f"\\filldraw[fill={fond},draw={col},line width=1.2pt,rounded corners=2pt] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});\n"
            + t(x + w / 2, y + h / 2, nom, f"{st},text={col}"))


ECOLE = [(0, 1.6, 2.4, 1.6, "classe"), (2.6, 0, 3.0, 3.2, "cour"), (0, 0, 2.4, 1.4, "cantine")]


def plan_ecole(surl=(), legende=False):
    o = f"\\draw[otNavy,line width=1.6pt] (-0.15,-0.15) rectangle (5.75,3.35);\n"
    for k, (x, y, w, h, n) in enumerate(ECOLE):
        f = ["colD!25", "otGreenDark!18", "colC!25"][k] if (k in surl or legende) else "otSky"
        o += zone(x, y, w, h, "" if legende else n, f)
    if legende:
        for k, n in enumerate(["classe", "cour", "cantine"]):
            f = ["colD!25", "otGreenDark!18", "colC!25"][k]
            o += f"\\filldraw[fill={f},draw=otNavy,line width=0.8pt] (6.1,{2.7 - k * 0.7:.3f}) rectangle (6.5,{3.0 - k * 0.7:.3f});\n"
            o += t(6.65, 2.85 - k * 0.7, n, "a,text=otNavy", "west")
    return o


def piece(surl=None, porte_v=False):
    """Pièce vue de dessus : porte en bas à gauche, tapis, bureau, armoire au fond, plante."""
    o = f"\\draw[otNavy,line width=2.4pt] (0.9,0) -- (5.0,0) -- (5.0,3.4) -- (0,3.4) -- (0,0) -- (0.1,0);\n"
    o += f"\\draw[{'otGreenDark' if porte_v else 'colC'},line width=1.4pt] (0.1,0) arc[start angle=180,end angle=90,radius=0.8];\n"
    o += t(0.5, -0.12, "porte", f"petit,text={'otGreenDark' if porte_v else 'colC!80!black'}", "north")
    objs = {"bureau": (1.15, 0.3, 1.7, 0.75, "colD!20"), "armoire": (2.9, 2.6, 1.95, 0.65, "brown!25"), "tapis": (2.9, 0.9, 1.5, 1.1, "colG!18"),
            "plante": (0.2, 2.55, 1.35, 0.7, "otGreenDark!25")}
    for n, (x, y, w, h, f) in objs.items():
        col = "otGreenDark" if surl == n else ("red!70!black" if surl == "!" + n else "otNavy")
        ep = 2.0 if col != "otNavy" else 1.0
        o += f"\\filldraw[fill={f},draw={col},line width={ep}pt,rounded corners=2pt] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});\n"
        o += t(x + w / 2, y + h / 2, n, f"petit,text={col}")
    return o


# ====================================================================== cours (exemples : plateau 5 × 4, trajets sans rapport avec les exercices)
FIGURES["c_plan"] = T(plan_ecole(), ["un plan : les lieux", "vus de dessus"], -0.35, "otNavy", 2.8)
FIGURES["c_legende"] = T(plan_ecole(legende=True), ["une légende", "pour lire le plan"], -0.35, "otNavy", 3.6)
FIGURES["c_repere"] = T(piece(surl="bureau"), ["le bureau est près de la porte,", "l’armoire en est loin"], -0.55, "otNavy", 2.5)
FIGURES["c_pion"] = T(plateau(4, 3) + pion(1, 1, "droite", regard=True), ["la petite flèche :", "où regarde le pion"], -0.3, "colG", 1.5)
FIGURES["c_avancer"] = T(plateau(5, 3) + pion(0, 1, "droite") + chemin([(0, 1), (3, 1)]) + pas_numeros((0, 1), "droite", 3),
                         ["avance de 3 cases :", "il va tout droit"], -0.3, "colD", 1.9)
FIGURES["c_tourner"] = T(plateau(3, 3) + pion(1, 1, "droite") + quart(1, 1, "haut", "droite"), ["tourne à droite :", "un quart de tour sur place"],
                         -0.3, "colG", 1.1)
o = plateau(3, 3) + pion(1, 1, "bas", regard=True) + t(1.1, -0.3, "il regarde vers le bas :", "a,text=otNavy", "north")
o += t(1.1, -0.85, "sa droite est à gauche du plan", "a,text=colG", "north")
FIGURES["c_droite"] = tikz(o)
P_ex = [(0, 0), (0, 2), (3, 2)]
FIGURES["c_trajet"] = tikz(plateau(5, 4, dep=(0, 0)) + chemin(P_ex) + pion(3, 2, "droite", "otGreenDark") + consignes(["avance de 2", "tourne à droite", "avance de 3"], 4.1, 2.6))
FIGURES["c_programme"] = tikz(consignes(["départ : D, regard vers le haut", "avance de 2", "tourne à droite", "avance de 3"], 0, 0, w=7.9)
                              + t(3.95, -3.0, "j’écris le départ, puis les étapes", "a,text=otNavy", "north"))
FIGURES["c_verifier"] = T(plateau(5, 4, dep=(0, 0)) + chemin(P_ex, "otGreenDark") + pion(3, 2, "droite", "otGreenDark") + coche(4.2, 2.6, 1.0),
                          ["je refais le trajet", "pour vérifier"], -0.3, x=1.9)

# ====================================================================== 5218 : avancer de 2, tourner à droite, avancer de 1
D1 = (1, 0)
B1 = plateau(4, 4, dep=D1)
FIGURES["en1"] = tikz(B1 + pion(1, 0, "haut") + consignes(["avance de 2", "tourne à droite", "avance de 1"], 3.4, 2.4))
FIGURES["ex1_q1"] = T(B1 + pion(1, 0, "haut", regard=True), ["vers le haut"], -0.3, x=1.5)
FIGURES["ex1_q2"] = T(B1 + chemin([(1, 0), (1, 2)]) + pas_numeros((1, 0), "haut", 2) + pion(1, 2, "haut"), ["2 cases"], -0.3, "colD", 1.5)
FIGURES["ex1_q3"] = T(B1 + chemin([(1, 0), (1, 2)], "otMuted") + pion(1, 2, "droite") + quart(1, 2, "haut", "droite"),
                      ["il tourne sur place :", "même case"], -0.3, "colG", 1.5)
FIGURES["ex1_q4"] = T(B1 + chemin([(1, 0), (1, 2)], "otMuted") + chemin([(1, 2), (2, 2)]) + pion(2, 2, "droite"), ["vers la droite du plan"], -0.3, "colD", 1.5)
FIGURES["ex1_q5"] = T(B1 + chemin([(1, 0), (1, 2), (2, 2)]) + pion(2, 2, "droite", "otGreenDark"), ["2 au-dessus et", "1 à droite de D"], -0.3, x=1.5)

# ====================================================================== 5219 : plan de l’école
FIGURES["en2"] = T(plan_ecole(), ["exemple de plan d’école"], -0.35, "otNavy", 2.8)
o = f"\\filldraw[fill=otSky,draw=otNavy,line width=1.2pt] (0.6,0) rectangle (2.2,1.0);\n"
o += f"\\draw[otNavy,line width=1.2pt] (1.0,2.3) .. controls (1.2,2.6) and (1.6,2.6) .. (1.8,2.3) .. controls (1.6,2.0) and (1.2,2.0) .. (1.0,2.3);\n"
o += f"\\fill[otNavy] (1.4,2.3) circle (0.08);\n\\draw[fl] (1.4,1.95) -- (1.4,1.15);\n"
FIGURES["ex2_q1"] = T(o, ["vus de dessus"], -0.3, x=1.4)
FIGURES["ex2_q2"] = T(plan_ecole(surl=(0, 1, 2)), ["la classe, la cour,", "la cantine"], -0.35, x=2.8)
FIGURES["ex2_q3"] = T(plan_ecole(legende=True), ["une légende"], -0.35, x=3.6)
FIGURES["ex2_q4"] = T(plan_ecole() + f"\\draw[{V},line width=1.6pt,<->,>={{Stealth[length=2.4mm]}}] (2.0,2.4) -- (3.2,2.4);\n"
                      + f"\\draw[{V},line width=1.6pt,<->,>={{Stealth[length=2.4mm]}}] (1.2,1.9) -- (1.2,1.1);\n",
                      ["je compare les voisins", "et les directions"], -0.35, x=2.8)
o = plan_ecole() + "".join(f"\\fill[otGreenDark!50] ({3.0 + 0.5 * i:.3f},{0.4 + 0.5 * (i % 3):.3f}) circle (0.06);\n" for i in range(0))
FIGURES["ex2_q5"] = T(plan_ecole() + coche(5.3, 3.75, 1.0), ["simple et lisible :", "seulement l’essentiel"], -0.35, x=2.8)

# ====================================================================== 5220 : près ou loin de la porte
FIGURES["en3"] = T(piece(), ["une pièce vue de dessus"], -0.55, "otNavy", 2.5)
FIGURES["ex3_q1"] = T(piece(porte_v=True), ["le repère : la porte"], -0.55, x=2.5)
FIGURES["ex3_q2"] = T(piece(surl="bureau"), ["près de la porte :", "le bureau"], -0.55, x=2.5)
FIGURES["ex3_q3"] = T(piece(surl="armoire"), ["loin de la porte :", "l’armoire"], -0.55, x=2.5)
FIGURES["ex3_q4"] = T(piece(porte_v=True)
                      + f"\\draw[fl,draw=colD,line width=1.6pt,dash pattern=on 3pt off 2pt] (0.75,1.05) -- (2.8,2.5);\n",
                      ["le même repère :", "la porte"], -0.55, x=2.5)
FIGURES["ex3_q5"] = T(piece(surl="armoire"),
                      ["près du mur du fond,", "loin de la porte"], -0.55, x=2.5)

# ====================================================================== 5223 : coder un trajet lisible (exemple)
D4 = (0, 0)
B4 = plateau(5, 4, dep=D4)
P4 = [(0, 0), (0, 3), (2, 3), (2, 1), (4, 1)]
FIGURES["en4"] = T(B4 + pion(0, 0, "haut") + t(4.5 * S, 3.3, "?", "big,text=otMuted"), ["code un trajet", "jusqu’à un lieu"], -0.3, "otNavy", 1.9)
FIGURES["ex4_q1"] = T(B4 + pion(0, 0, "haut", regard=True), ["le départ D", "et le regard"], -0.3, x=1.9)
FIGURES["ex4_q2"] = tikz(plateau(3, 3) + pion(1, 1, "droite") + quart(1, 1, "haut", "droite") + instr(2.6, 1.55, "tourne à droite", "colG", 4.3)
                         + instr(2.6, 0.7, "tourne à gauche", "colG", 4.3) + t(2.0, -0.3, "tourner : sans avancer", "moy,text=colG", "north"))
FIGURES["ex4_q3"] = T(plateau(5, 2) + pion(0, 0, "droite") + chemin([(0, 0), (3, 0)]) + pas_numeros((0, 0), "droite", 3) + instr(0.4, 1.95, "avance de 3", "colD", 3.0),
                      ["avancer : changer de case"], -0.3, "colD", 1.9)
FIGURES["ex4_q4"] = tikz(consignes(["avance de 3", "tourne à droite", "avance de 2", "tourne à droite", "avance de 2", "tourne à gauche", "avance de 2"],
                                   0, 0, w=4.3)
                         + t(4.6, -1.6, "7 instructions", "moy,text=otGreenDark", "west") + t(4.6, -2.4, "3 virages", "moy,text=otGreenDark", "west"))
FIGURES["ex4_q5"] = T(B4 + chemin(P4, "otGreenDark") + pion(4, 1, "droite", "otGreenDark") + coche(4.1, 3.4, 1.0), ["un camarade suit le trajet", "depuis le même départ"],
                      -0.3, x=1.9)

# ====================================================================== 5221 : la droite du pion (regarde vers la droite, tourne à droite, avance de 1)
B5 = plateau(4, 3)
FIGURES["en5"] = T(B5 + pion(1, 1, "droite"), ["il regarde vers la droite"], -0.3, "otNavy", 1.5)
FIGURES["ex5_q1"] = T(B5 + pion(1, 1, "droite", regard=True), ["vers la droite du plan"], -0.3, x=1.5)
FIGURES["ex5_q2"] = T(B5 + pion(1, 1, "bas", regard=True) + quart(1, 1, "droite", "bas"), ["après le quart de tour :", "vers le bas"], -0.3, x=1.5)
FIGURES["ex5_q3"] = T(B5 + pion(1, 1, "bas") + f"\\draw[{V},line width=1.6pt] ({c(1, 1)[0] - S / 2:.3f},{c(1, 1)[1] - S / 2:.3f}) rectangle ({c(1, 1)[0] + S / 2:.3f},{c(1, 1)[1] + S / 2:.3f});\n",
                      ["même case"], -0.3, x=1.5)
FIGURES["ex5_q4"] = T(B5 + chemin([(1, 1), (1, 0)]) + pion(1, 0, "bas"), ["une case vers le bas"], -0.3, "colD", 1.5)
FIGURES["ex5_q5"] = T(B5 + pion(1, 1, "haut", regard=True) + quart(1, 1, "droite", "haut"), ["à gauche :", "vers le haut du plan"], -0.3, x=1.5)

# ====================================================================== 5222 : trois déplacements (haut 2, droite 3, bas 2)
D6 = (0, 0)
B6 = plateau(5, 4, dep=D6)
FIGURES["en6"] = tikz(B6 + pion(0, 0, "haut") + consignes(["avance de 2", "tourne à droite", "avance de 3", "tourne à droite", "avance de 2"], 4.1, 2.8))
FIGURES["ex6_q1"] = T(B6 + chemin([(0, 0), (0, 2)]) + pion(0, 2, "haut"), ["2 cases au-dessus de D"], -0.3, "colD", 1.9)
FIGURES["ex6_q2"] = T(B6 + chemin([(0, 0), (0, 2)], "otMuted") + chemin([(0, 2), (3, 2)]) + pion(3, 2, "droite"), ["vers la droite"], -0.3, "colD", 1.9)
FIGURES["ex6_q3"] = T(B6 + chemin([(0, 0), (0, 2), (3, 2)], "otMuted") + chemin([(3, 2), (3, 0)]) + pion(3, 0, "bas"), ["vers le bas"], -0.3, "colD", 1.9)
FIGURES["ex6_q4"] = T(B6 + chemin([(0, 0), (0, 2), (3, 2), (3, 0)], "otMuted") + pion(3, 0, "bas", "otGreenDark")
                      + f"\\draw[{V},line width=1.4pt,dash pattern=on 3pt off 2pt] ({c(0, 0)[0]:.3f},{c(0, 0)[1]:.3f}) -- ({c(3, 0)[0]:.3f},{c(3, 0)[1]:.3f});\n",
                      ["même ligne que D"], -0.3, x=1.9)
FIGURES["ex6_q5"] = T(B6 + chemin([(0, 0), (0, 2), (3, 2), (3, 0)]) + pion(3, 0, "bas", "otGreenDark"),
                      ["3 cases à droite de D,", "regard vers le bas"], -0.75, x=1.9)

# ====================================================================== 5225 : plan et photographie vue du dessus
def photo(x0, y0):
    o = f"\\filldraw[fill=otGreenDark!20,draw=otMuted,line width=0.8pt] ({x0:.3f},{y0:.3f}) rectangle ({x0 + 3.2:.3f},{y0 + 2.6:.3f});\n"
    o += f"\\fill[brown!55] ({x0 + 0.2:.3f},{y0 + 1.3:.3f}) rectangle ({x0 + 1.6:.3f},{y0 + 2.4:.3f});\n"
    o += f"\\fill[otMuted!35] ({x0 + 1.8:.3f},{y0 + 0.2:.3f}) rectangle ({x0 + 3.0:.3f},{y0 + 2.4:.3f});\n"
    o += "".join(f"\\fill[otGreenDark!70] ({x0 + 0.4 + 0.45 * k:.3f},{y0 + 0.55:.3f}) circle (0.18);\n" for k in range(3))
    return o


def plan_simple(x0, y0, surl=False):
    o = f"\\draw[otNavy,line width=1.2pt] ({x0:.3f},{y0:.3f}) rectangle ({x0 + 3.2:.3f},{y0 + 2.6:.3f});\n"
    o += zone(x0 + 0.2, y0 + 1.3, 1.4, 1.1, "école", "colD!25" if surl else "otSky", st="petit")
    o += zone(x0 + 1.8, y0 + 0.2, 1.2, 2.2, "cour", "otGreenDark!18" if surl else "otSky", st="petit")
    return o


FIGURES["en7"] = tikz(photo(0, 0) + t(1.6, -0.15, "photo vue du dessus", "a,text=otNavy", "north") + plan_simple(3.8, 0) + t(5.4, -0.15, "plan", "a,text=otNavy", "north"))
FIGURES["ex7_q1"] = tikz(photo(0, 0) + f"\\draw[{V},line width=1.8pt] (0.2,1.3) rectangle (1.6,2.4);\n" + plan_simple(3.8, 0, True)
                         + t(3.5, -0.15, "d’abord : l’école et la cour", "moy,text=otGreenDark", "north"))
FIGURES["ex7_q2"] = tikz(photo(0, 0) + f"\\draw[fl] (3.3,1.3) -- (3.7,1.3);\n" + plan_simple(3.8, 0) + t(3.5, -0.15, "le plan simplifie la photo", "moy,text=otGreenDark", "north"))
FIGURES["ex7_q3"] = tikz(photo(0, 0) + plan_simple(3.8, 0) + f"\\draw[fl,draw=colC,line width=1.6pt] (0.2,2.85) -- (0.2,3.35);\n" + t(0.45, 3.1, "haut", "petit,text=colC!80!black", "west")
                         + f"\\draw[fl,draw=colC,line width=1.6pt] (4.0,2.85) -- (4.0,3.35);\n" + t(4.25, 3.1, "haut", "petit,text=colC!80!black", "west")
                         + t(3.5, -0.15, "même sens pour les deux", "moy,text=otGreenDark", "north"))
FIGURES["ex7_q4"] = tikz(photo(0, 0) + plan_simple(3.8, 0) + f"\\draw[{V},line width=1.2pt,dash pattern=on 3pt off 2pt] (1.6,1.85) -- (4.0,1.85);\n"
                         + f"\\draw[{V},line width=1.2pt,dash pattern=on 3pt off 2pt] (3.0,1.0) -- (5.6,1.0);\n" + t(3.5, -0.15, "mêmes places, mêmes voisins", "moy,text=otGreenDark", "north"))
ETOILE = lambda x, y: (f"\\fill[colC] " + " -- ".join(_f(pol((x, y), 90 + 36 * k, 0.22 if k % 2 == 0 else 0.09)) for k in range(10)) + " -- cycle;\n")
FIGURES["ex7_q5"] = tikz(photo(0, 0) + ETOILE(2.4, 0.6) + plan_simple(3.8, 0) + ETOILE(6.2, 0.6) + t(3.5, -0.15, "un repère commun", "moy,text=otGreenDark", "north"))

# ====================================================================== 5224 : revenir au départ (haut 1, droite 2, bas 1, gauche 2)
D8 = (0, 0)
B8 = plateau(4, 3, dep=D8)
FIGURES["en8"] = tikz(B8 + pion(0, 0, "haut") + consignes(["avance de 1", "tourne à droite", "avance de 2", "tourne à droite", "avance de 1",
                                                            "tourne à droite", "avance de 2", "tourne à droite"], 3.4, 2.75))
FIGURES["ex8_q1"] = T(B8 + chemin([(0, 0), (0, 1), (2, 1)]) + pion(2, 1, "droite"), ["1 vers le haut,", "puis 2 vers la droite"], -0.3, "colD", 1.5)
FIGURES["ex8_q2"] = T(B8 + chemin([(0, 0), (0, 1), (2, 1)], "otMuted") + chemin([(2, 1), (2, 0), (0, 0)]) + pion(0, 0, "gauche"),
                      ["1 vers le bas,", "puis 2 vers la gauche"], -0.3, "colD", 1.5)
FIGURES["ex8_q3"] = T(B8 + chemin([(0, 0), (0, 1), (2, 1), (2, 0), (0, 0)], "otMuted") + pion(0, 0, "gauche", "otGreenDark"), ["retour au départ D"], -0.3, x=1.5)
FIGURES["ex8_q4"] = T(B8 + pion(0, 0, "haut", "otGreenDark", regard=True) + quart(0, 0, "gauche", "haut"), ["dernier virage :", "vers le haut"], -0.3, x=1.5)
o = B8 + chemin([(0, 0), (0, 1), (2, 1), (2, 0), (0, 0)])
# un numéro par déplacement, au milieu de la flèche, du côté extérieur du trajet
for k, (i, j, ox, oy) in enumerate([(0, 0.5, -0.62, 0), (1, 1, 0, 0.3), (2, 0.5, 0.3, 0), (1, 0, 0, -0.62)]):
    x, y = c(i, j)
    x, y = x + ox - 0.2, y + oy - 0.2
    o += f"\\filldraw[fill=colG!20,draw=colG,line width=0.8pt] ({x + 0.2:.3f},{y + 0.2:.3f}) circle (0.14);\n" + t(x + 0.2, y + 0.2, str(k + 1), "petit,text=colG")
FIGURES["ex8_q5"] = T(o, ["4 déplacements", "et 4 virages"], -0.75, x=1.5)

# ====================================================================== 5226 : tourner ou se déplacer
B9 = plateau(3, 3)
FIGURES["en9"] = tikz(B9 + pion(1, 1, "haut") + bulle(4.75, 2.2, "tourner à droite =\\\\aller à droite ?", w=4.6, h=1.35) + t(2.8, 1.25, "Noé", "aG", "north"))
FIGURES["ex9_q1"] = T(B9 + pion(1, 1, "droite") + quart(1, 1, "haut", "droite")
                      + f"\\draw[{V},line width=1.6pt] ({c(1, 1)[0] - S / 2:.3f},{c(1, 1)[1] - S / 2:.3f}) rectangle ({c(1, 1)[0] + S / 2:.3f},{c(1, 1)[1] + S / 2:.3f});\n",
                      ["il reste", "sur sa case"], -0.3, x=1.1)
FIGURES["ex9_q2"] = tikz(plateau(3, 3) + pion(1, 1, "haut", regard=True) + t(1.1, -0.3, "avant", "a,text=otNavy", "north")
                         + f"\\draw[fl] (2.5,1.1) -- (3.3,1.1);\n"
                         + "\\begin{scope}[xshift=3.6cm]\n" + plateau(3, 3) + pion(1, 1, "droite", regard=True) + "\\end{scope}\n"
                         + t(4.7, -0.3, "après", "a,text=otNavy", "north") + t(2.9, -0.95, "seul le regard change", "moy,text=otGreenDark", "north"))
FIGURES["ex9_q3"] = T(B9 + pion(1, 1, "gauche", regard=True), ["je regarde d’abord", "où il regarde"], -0.3, x=1.1)
FIGURES["ex9_q4"] = T(B9 + pion(1, 1, "haut", regard=True) + quart(1, 1, "gauche", "haut"), ["regard vers la gauche,", "à droite : vers le haut"], -0.3, x=1.1)
FIGURES["ex9_q5"] = tikz(plateau(3, 3) + pion(2, 1, "haut", R_) + f"\\draw[fl,draw={R_}] ({c(1, 1)[0] + 0.2:.3f},{c(1, 1)[1]:.3f}) -- ({c(2, 1)[0] - 0.3:.3f},{c(2, 1)[1]:.3f});\n"
                         + croix(1.1, 2.6, 0.9) + t(1.1, -0.3, "pas déplacé", "a,text=red!70!black", "north")
                         + "\\begin{scope}[xshift=3.6cm]\n" + plateau(3, 3) + pion(1, 1, "droite", "otGreenDark") + quart(1, 1, "haut", "droite") + "\\end{scope}\n"
                         + coche(4.7, 2.6, 0.9) + t(4.7, -0.3, "pivoté sur place", "a,text=otGreenDark", "north"))

# ====================================================================== 6490 : trajet de Lina (droite 2, gauche, 1, droite, 1)
D10 = (0, 0)
B10 = plateau(5, 3, dep=D10)
FIGURES["en10"] = tikz(B10 + pion(0, 0, "droite") + consignes(["avance de 2", "tourne à gauche", "avance de 1", "tourne à droite", "avance de 1"],
                                                               4.0, 2.4))
FIGURES["ex10_q1"] = T(B10 + pion(0, 0, "droite", regard=True), ["vers la droite du plan"], -0.3, x=1.9)
FIGURES["ex10_q2"] = T(B10 + chemin([(0, 0), (2, 0)]) + pas_numeros((0, 0), "droite", 2) + pion(2, 0, "droite"), ["2 cases à droite de D"], -0.3, "colD", 1.9)
FIGURES["ex10_q3"] = T(B10 + chemin([(0, 0), (2, 0)], "otMuted") + pion(2, 0, "haut", regard=True) + quart(2, 0, "droite", "haut"), ["à gauche :", "vers le haut du plan"],
                       -0.3, x=1.9)
FIGURES["ex10_q4"] = T(B10 + chemin([(0, 0), (2, 0), (2, 1)], "otMuted") + chemin([(2, 1), (3, 1)]) + pion(3, 1, "droite"), ["dernière avancée :", "vers la droite"],
                       -0.3, "colD", 1.9)
FIGURES["ex10_q5"] = T(B10 + chemin([(0, 0), (2, 0), (2, 1), (3, 1)]) + pion(3, 1, "droite", "otGreenDark", regard=True), ["3 à droite, 1 au-dessus de D,", "regard vers la droite"],
                       -0.3, x=1.9)
