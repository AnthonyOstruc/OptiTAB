# -*- coding: utf-8 -*-
r"""Figures du quiz « Lumière et spectres » (physique-chimie Seconde, notion 512).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : couleurs des radiations calculées à partir de la longueur
d'onde ; axes en nm proportionnels ; raies aux longueurs d'onde données dans les énoncés ; profils des corps chauds
calculés avec la loi de Planck (forme seulement) ; ombres : rayons rectilignes issus de la source ponctuelle, tailles
par Thalès, scène à l'échelle écrite sur le schéma. Énoncés sans vert et sans réponse ; corrigés complétés en vert ;
largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig512_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, lab, pt, col, planck, ombre, objet_plat = (_cours.fr, _cours.lab, _cours.pt, _cours.col, _cours.planck, _cours.ombre,
                                               _cours.objet_plat)

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  celV/.style={cel,text=otGreenDark},
  tabT/.style={otMuted,line width=0.6pt},
  coteV/.style={otGreenDark,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  rayonV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.2mm]}},
  flecheV/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.4mm]}},
}
"""
FIGURES = {}
POINTS = {}
C = 3.00e8


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def f3(v):
    return f"{v:.3f}"


def notes(x, y, lignes):
    s, yy = "", y
    for t, st, h in lignes:
        s += lab(x, yy, t, st, "north west")
        yy -= h
    return s


def tableau(x0, y0, larg, lignes, h=0.55, verts=()):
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


# ====================================================================== spectres à échelle réglable
def sp_raies(y, h, raies, l1, l2, K):
    s = f"\\fill[black] (0,{f3(y)}) rectangle ({f3((l2 - l1) * K)},{f3(y + h)});\n"
    for l in raies:
        x = (l - l1) * K
        s += f"\\fill[fill={col(l)}] ({f3(x - 0.025)},{f3(y)}) rectangle ({f3(x + 0.025)},{f3(y + h)});\n"
    return s


def sp_continu(y, h, l1, l2, K, a=400, b=800):
    """Fond noir de l1 à l2 et bande colorée continue de a à b (nm)."""
    s = f"\\fill[black] (0,{f3(y)}) rectangle ({f3((l2 - l1) * K)},{f3(y + h)});\n"
    l = max(a, l1)
    while l < min(b, l2):
        s += f"\\fill[fill={col(l + 1)}] ({f3((l - l1) * K)},{f3(y)}) rectangle ({f3((l + 2 - l1) * K + 0.004)},{f3(y + h)});\n"
        l += 2
    return s


def sp_axe(y, l1, l2, K, pas, titre=True):
    s = f"\\draw[otInk!70,line width=0.6pt] (0,{f3(y)}) -- ({f3((l2 - l1) * K)},{f3(y)});\n"
    l = l1
    while l <= l2:
        x = (l - l1) * K
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(x)},{f3(y)}) -- ({f3(x)},{f3(y - 0.1)});\n" + lab(x, y - 0.12, f"${l}$", "legG", "north")
        l += pas
    if titre:
        s += lab((l2 - l1) * K, y - 0.55, "$\\lambda$ (nm)", "leg", "north east")
    return s


# axe large : de 200 à 1 100 nm (UV, visible, IR)
K_L, L_L1, L_L2 = 0.006, 200, 1100


def xL(l):
    return (l - L_L1) * K_L


def axe_large(zones=True, graduations=True, h=0.5):
    s = f"\\fill[violet!12] (0,0) rectangle ({f3(xL(400))},{h});\n\\fill[red!10] ({f3(xL(800))},0) rectangle ({f3(xL(L_L2))},{h});\n"
    l = 400
    while l < 800:
        s += f"\\fill[fill={col(l + 1)}] ({f3(xL(l))},0) rectangle ({f3(xL(l + 2) + 0.004)},{h});\n"
        l += 2
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) rectangle ({f3(xL(L_L2))},{h});\n"
    if zones:
        s += lab(xL(300), h + 0.05, "UV", "legP", "south") + lab(xL(600), h + 0.05, "visible", "leg", "south") + lab(xL(950), h + 0.05, "IR", "legR", "south")
    if graduations:
        for l in range(200, 1101, 200):
            s += f"\\draw[otInk!70,line width=0.5pt] ({f3(xL(l))},0) -- ({f3(xL(l))},-0.1);\n" + lab(xL(l), -0.12, f"${l}$", "legG", "north")
        s += lab(xL(L_L2), -0.55, "$\\lambda$ (nm)", "leg", "north east")
    return s


# profils de Planck compacts : de 200 à 2 400 nm
KX_P, L_P1, L_P2, KY_P = 0.0025, 200, 2400, 2.4


def profils(temps, styles, commune=True):
    s = ""
    l = 400
    while l < 800:
        s += f"\\fill[fill={col(l + 1)},opacity=0.35] ({f3((l - L_P1) * KX_P)},0) rectangle ({f3((l + 2 - L_P1) * KX_P + 0.004)},{f3(KY_P + 0.15)});\n"
        l += 2
    ref = max(planck(x, max(temps)) for x in range(L_P1, L_P2 + 1, 5))
    pics = []
    for T, st in zip(temps, styles):
        m = ref if commune else max(planck(x, T) for x in range(L_P1, L_P2 + 1, 5))
        pts = " ".join(f"({f3((x - L_P1) * KX_P)},{f3(planck(x, T) / m * KY_P)})" for x in range(L_P1, L_P2 + 1, 10))
        s += f"\\draw[{st},line width=1.3pt] plot coordinates {{{pts}}};\n"
        pics.append(max(range(L_P1, L_P2 + 1, 2), key=lambda x: planck(x, T)))
    W = (L_P2 - L_P1) * KX_P
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f3(W + 0.3)},0);\n"
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{f3(KY_P + 0.35)});\n"
    for l in range(400, 2401, 400):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3((l - L_P1) * KX_P)},0) -- ({f3((l - L_P1) * KX_P)},-0.1);\n" + lab((l - L_P1) * KX_P, -0.12, f"${l}$", "legG", "north")
    s += lab(W + 0.3, -0.55, "$\\lambda$ (nm)", "leg", "north east") + lab(0.1, KY_P + 0.4, "intensité émise", "leg", "south west")
    return s, pics


# ====================================================================== épreuve : la cathédrale (1 cm pour 5 m)
K_EX = 5.0                                   # m par cm
D_EX, d_EX, h_EX = 24.0, 8.0, 2.5            # m
XF, XS, HS = D_EX / K_EX, d_EX / K_EX, h_EX / K_EX
H_OMBRE = h_EX * D_EX / d_EX


def scene(cotes=True):
    s = "\\fill[otInk!10] (-0.4,0) rectangle (5.15,-0.12);\n\\draw[otInk!70,line width=0.8pt] (-0.4,0) -- (5.15,0);\n"
    s += "\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] (-0.4,0) -- (-0.4,0.18) -- (-0.07,0.12) -- (-0.07,0) -- cycle;\n"
    s += "\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black,line width=0.5pt] (-0.07,0) -- (-0.07,0.08) arc[start angle=90,end angle=0,radius=0.08] -- cycle;\n"
    s += f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt] ({f3(XF)},0) rectangle ({f3(XF + 0.35)},3.0);\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({f3(XF + 0.175)},2.45) circle (0.11);\n"
    s += f"\\fill[otInk!60] ({f3(XS - 0.06)},0) rectangle ({f3(XS + 0.06)},{f3(HS - 0.11)});\n\\fill[otInk!60] ({f3(XS)},{f3(HS - 0.055)}) circle (0.055);\n"
    s += lab(XF + 0.175, 3.05, "façade", "legG", "south")
    if cotes:
        s += lab(-0.4, 0.75, "projecteur", "legO", "south west") + lab(XS, 1.25, "statue", "leg", "south")
        s += f"\\draw[otInk!45,line width=0.4pt] ({f3(XS)},1.22) -- ({f3(XS)},{f3(HS + 0.1)});\n"
        s += f"\\draw[cote] ({f3(XS + 0.22)},0) -- ({f3(XS + 0.22)},{f3(HS)});\n" + lab(XS + 0.3, HS / 2, "$2{,}5$ m", "leg", "west")
        s += f"\\draw[cote] (0,-0.4) -- ({f3(XS)},-0.4);\n" + lab(XS / 2, -0.48, "$8{,}0$ m", "leg", "north")
        s += f"\\draw[cote] (0,-1.05) -- ({f3(XF)},-1.05);\n" + lab(XF / 2, -1.13, "$24$ m", "leg", "north")
    return s


def ex_enonce():
    s = scene()
    s += lab(-0.4, -1.65, "projecteur assimilé à une source ponctuelle ;\\\\échelle : $1$ cm pour $5$ m", "legG", "north west")
    return fig(s)


def rayons_scene():
    yF = HS * XF / XS
    s = f"\\fill[otInk!12] ({f3(XS)},0) -- ({f3(XS)},{f3(HS)}) -- ({f3(XF)},{f3(yF)}) -- ({f3(XF)},0) -- cycle;\n"
    s += f"\\fill[otInk!80] ({f3(XF)},0) rectangle ({f3(XF + 0.07)},{f3(yF)});\n"
    s += f"\\draw[rayon] (0,0) -- ({f3(XF)},{f3(yF)});\n"
    return s, yF


def x1_corrige():
    r, yF = rayons_scene()
    s = r + scene(cotes=False)
    s += lab(XF - 0.1, 0.55, "ombre\\\\portée", "legV", "east")
    s += lab(-0.4, -0.3, "la statue opaque arrête les rayons ;\\\\la lumière se propage en ligne droite", "legV", "north west")
    return fig(s)


def x3_corrige():
    r, yF = rayons_scene()
    s = r + scene()
    s += f"\\draw[coteV] ({f3(XF - 0.2)},0) -- ({f3(XF - 0.2)},{f3(yF)});\n" + lab(XF - 0.28, yF / 2, "$7{,}5$ m", "legV", "east")
    s += notes(-0.4, -1.65, [("Thalès : $h = 2{,}5 \\times 24 \\div 8{,}0 = 7{,}5$ m", "legV", 0)])
    POINTS["x3"] = yF * K_EX
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x3_corrige"] = x3_corrige()


# x2 : le laser de 638 nm dans le visible
K_V = 0.016                                  # cm par nm (de 400 à 800 nm : 6,4 cm)


def x2_corrige():
    s = sp_continu(0, 0.5, 400, 800, K_V) + sp_axe(0, 400, 800, K_V, 100)
    x = (638 - 400) * K_V
    s += f"\\draw[otGreenDark,line width=1.4pt] ({f3(x)},-0.02) -- ({f3(x)},0.75);\n" + lab(x, 0.8, "laser : $638$ nm", "legV", "south")
    s += notes(0, -1.05, [("$400 < 638 < 800$ : visible, dans le rouge", "legV", 0.5),
                          ("une seule radiation : lumière monochromatique", "legV", 0)])
    POINTS["x2"] = x
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


# x4 : spectre continu du filament
def x4_corrige():
    s = lab(0, 0.6, "projecteur halogène ($3\\,200$ K) : spectre continu", "legV", "south west")
    s += sp_continu(0, 0.5, 400, 800, K_V) + sp_axe(0, 400, 800, K_V, 100)
    s += notes(0, -1.05, [("corps chaud et dense : bande colorée\\\\sans interruption", "legV", 0.9),
                          ("plus intense côté rouge ; une grande\\\\partie du rayonnement est infrarouge", "legG", 0)])
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


# x5, x6 : les tubes à gaz (de 440 à 760 nm)
K_T, LT1, LT2 = 0.018, 440, 760
TUBES = {"A": [557, 587], "B": [585, 640, 703], "C": [462, 467, 473], "D": [697, 707, 750]}
GAZ = {"A": "krypton", "B": "néon", "C": "xénon", "D": "argon"}


def x5_corrige():
    s = ""
    for k, t in enumerate("ABCD"):
        y = -0.95 * k
        s += lab(0, y + 0.42, f"tube {t} : {GAZ[t]}", "legV", "south west") + sp_raies(y, 0.38, TUBES[t], LT1, LT2, K_T)
    s += sp_axe(-0.95 * 3, LT1, LT2, K_T, 80)
    s += notes(0, -3.85, [("toutes les raies de référence retrouvées,\\\\aux mêmes longueurs d’onde", "legV", 0)])
    return fig(s)


def x6_corrige():
    s = ""
    rangs = [("néon : orange et rouge, rouge-orangé", TUBES["B"], "legN"), ("xénon : raies bleues, bleuté", TUBES["C"], "legN"),
             ("krypton", TUBES["A"], "legN"), ("mélange néon et krypton : $5$ raies", sorted(TUBES["A"] + TUBES["B"]), "legV")]
    for k, (txt, raies, st) in enumerate(rangs):
        y = -0.95 * k
        s += lab(0, y + 0.42, txt, st, "south west") + sp_raies(y, 0.38, raies, LT1, LT2, K_T)
    s += sp_axe(-0.95 * 3, LT1, LT2, K_T, 80)
    s += notes(0, -3.85, [("raies fines sur fond noir : spectre de raies ;\\\\$750$ nm : visible (rouge)", "legV", 0)])
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()


# x7 : filament à 3 200 K puis 3 400 K (même échelle verticale)
def x7_corrige():
    s, pics = profils([3200, 3400], ["otOrange!85!black", "otGreenDark"])
    POINTS["x7"] = pics
    s += f"\\draw[otOrange!85!black,line width=1.3pt] (0,-1.15) -- (0.6,-1.15);\n" + lab(0.7, -1.15, "$3\\,200$ K", "leg", "west")
    s += f"\\draw[otGreenDark,line width=1.3pt] (2.6,-1.15) -- (3.2,-1.15);\n" + lab(3.3, -1.15, "$3\\,400$ K", "legV", "west")
    s += notes(0, -1.5, [("plus chaud : plus d’émission partout,\\\\maximum déplacé vers le bleu", "legV", 0.9),
                          ("bande colorée : domaine visible", "legG", 0)])
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


# x8 : tableau des hauteurs d'ombre
def x8_corrige():
    lignes = [["$d$ (m)", "ombre (m)"]]
    vals = []
    for d in (4, 6, 8, 12, 24):
        v = h_EX * D_EX / d
        vals.append(v)
        lignes.append([f"${d}$", f"${fr(v)}$"])
    POINTS["x8"] = vals
    s = tableau(0, 0, [1.6, 2.0], lignes, verts=(1,))
    s += notes(0, -3.45, [("ombre $= 2{,}5 \\times 24 \\div d$ (Thalès)", "legV", 0.5),
                          ("$d$ augmente : l’ombre rapetisse", "legV", 0)])
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()


# ====================================================================== quiz 1
XC_A1 = (1.4, 2.6, 3.8)


def lampe(x, y):
    return (f"\\filldraw[fill=otInk!45,draw=otInk!75,line width=0.5pt] ({f3(x - 0.08)},{f3(y - 0.32)}) rectangle ({f3(x + 0.08)},{f3(y - 0.14)});\n"
            f"\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black,line width=0.5pt] ({f3(x)},{f3(y)}) circle (0.15);\n")


def carte(x, y, dy=0.0):
    return (f"\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.5pt] ({f3(x - 0.04)},{f3(y + dy - 0.7)}) rectangle ({f3(x + 0.04)},{f3(y + dy - 0.06)});\n"
            f"\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.5pt] ({f3(x - 0.04)},{f3(y + dy + 0.06)}) rectangle ({f3(x + 0.04)},{f3(y + dy + 0.7)});\n")


def oeil(x, y):
    return (f"\\draw[otInk!75,line width=0.7pt] ({f3(x)},{f3(y)}) ellipse (0.28 and 0.15);\n"
            f"\\fill[otNavy] ({f3(x - 0.12)},{f3(y)}) circle (0.08);\n")


def rangee_a1(y, decale=False):
    s = lampe(0, y)
    for k, x in enumerate(XC_A1):
        s += carte(x, y, 0.35 if (decale and k == 1) else 0.0)
    return s + oeil(5.2, y)


def a1_enonce():
    s = rangee_a1(0) + lab(0, -0.4, "lampe", "legO", "north") + lab(2.6, 0.8, "cartes percées", "leg", "south") + lab(5.2, -0.25, "œil", "legN", "north")
    return fig(s)


def a1_corrige():
    s = rangee_a1(0) + "\\draw[rayonV] (0.17,0) -- (4.9,0);\n"
    s += lab(2.6, 0.8, "trous alignés : la lumière atteint l’œil", "legV", "south")
    y = -2.4
    s += rangee_a1(y, decale=True) + f"\\draw[rayon] (0.17,{y}) -- (2.55,{y});\n"
    s += f"\\draw[red!75!black,line width=1.1pt] (2.75,{f3(y - 0.11)}) -- (2.97,{f3(y + 0.11)}) (2.75,{f3(y + 0.11)}) -- (2.97,{f3(y - 0.11)});\n"
    s += lab(2.6, y + 1.15, "carte décalée : la lumière est arrêtée", "legR", "south")
    s += notes(0, y - 0.85, [("la lumière se propage en ligne droite", "legV", 0)])
    return fig(s)


FIGURES["a1_enonce"] = a1_enonce()
FIGURES["a1_corrige"] = a1_corrige()


# a2 : 25 années-lumière, 25 ans de voyage
def etoile(x, y, r=0.3):
    from math import cos, sin, pi
    pts = []
    for k in range(10):
        a = pi / 2 + k * pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"({f3(x + rr * cos(a))},{f3(y + rr * sin(a))})")
    return "\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] " + " -- ".join(pts) + " -- cycle;\n"


def a2_corrige():
    s = etoile(0, 0) + "\\filldraw[fill=otSky!60,draw=otNavy!70,line width=0.5pt] (5.2,0) circle (0.25);\n"
    s += lab(0, -0.35, "étoile", "legO", "north") + lab(5.2, -0.35, "Terre", "legN", "north")
    s += "\\draw[rayonV] (0.4,0) -- (4.85,0);\n" + lab(2.6, 0.08, "lumière : $25$ ans de voyage", "legV", "south")
    s += "\\draw[cote] (0,-0.95) -- (5.2,-0.95);\n" + lab(2.6, -1.03, "distance : $25$ années-lumière", "leg", "north")
    s += notes(0, -1.55, [("on voit l’étoile telle qu’elle était\\\\il y a $25$ ans", "legV", 0.9),
                          ("distances non à l’échelle", "legG", 0)])
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


# a3 : carte de 6,5 cm à 35 cm, écran à 1,05 m (1 cm pour 20 cm)
K_A3 = 20.0
XO_A3, H_A3, XE_A3 = 35 / K_A3, 6.5 / K_A3, 105 / K_A3


def a3_enonce():
    s = "\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black,line width=0.5pt] (0,0) circle (0.1);\n" + objet_plat(XO_A3, 0, H_A3)
    s += f"\\fill[otInk!8] ({f3(XE_A3)},-0.75) rectangle ({f3(XE_A3 + 0.15)},0.75);\n\\draw[otInk!50,line width=0.4pt] ({f3(XE_A3)},-0.75) rectangle ({f3(XE_A3 + 0.15)},0.75);\n"
    s += lab(0, 0.2, "lampe", "legO", "south") + lab(XO_A3, 0.3, "carte\\\\($6{,}5$ cm)", "leg", "south") + lab(XE_A3 + 0.075, 0.8, "écran", "legG", "south")
    s += f"\\draw[cote] (0,-1.05) -- ({f3(XO_A3)},-1.05);\n" + lab(XO_A3 / 2, -1.13, "$35$ cm", "leg", "north")
    s += f"\\draw[cote] (0,-1.7) -- ({f3(XE_A3)},-1.7);\n" + lab(XE_A3 / 2, -1.78, "$1{,}05$ m", "leg", "north")
    s += lab(0, -2.3, "échelle : $1$ cm pour $20$ cm", "legG", "north west")
    return fig(s)


def a3_corrige():
    o, (yb, yh) = ombre(0, 0, XO_A3, H_A3, XE_A3, rayons=True, h_ecran=0.75)
    s = o + objet_plat(XO_A3, 0, H_A3)
    s += lab(0, 0.2, "lampe", "legO", "south") + lab(XO_A3, 0.3, "carte", "leg", "south")
    s += f"\\draw[coteV] ({f3(XE_A3 + 0.3)},{f3(yb)}) -- ({f3(XE_A3 + 0.3)},{f3(yh)});\n" + lab(XE_A3 + 0.2, 0.85, "$19{,}5$ cm", "legV", "south")
    s += notes(0, -1.0, [("$h = 6{,}5 \\times 105 \\div 35 = 19{,}5$ cm", "legV", 0.5),
                         ("distances mesurées depuis la lampe", "legG", 0)])
    POINTS["a3"] = (yh - yb) * K_A3
    return fig(s)


FIGURES["a3_enonce"] = a3_enonce()
FIGURES["a3_corrige"] = a3_corrige()

# a4 : durées de propagation
D_A4 = [("station spatiale - sol", 4.0e5), ("Paris - New York", 6.0e6), ("Soleil - Jupiter", 7.8e11)]
POINTS["a4"] = [d / C for _, d in D_A4]
FIGURES["a4_corrige"] = fig(tableau(0, 0, [3.4, 1.8], [["trajet", "durée"], ["station spatiale - sol", "$1{,}3$ ms"], ["Paris - New York", "$0{,}020$ s"],
                                                     ["Soleil - Jupiter", "$43$ min"], ["$1$ année-lumière", "$1$ an"]], verts=(1,))
                            + notes(0, -2.95, [("$\\Delta t = d \\div c$, avec $d$ en mètres", "legV", 0)]))


# a5 : la sonde près de Saturne
D_A5 = 1.35e12


def saturne(x, y):
    s = f"\\draw[otOrange!70!black,line width=1.2pt] ({f3(x + 0.65)},{f3(y)}) arc[start angle=0,end angle=180,x radius=0.65,y radius=0.15];\n"
    s += f"\\filldraw[fill=otOrange!30,draw=otOrange!70!black,line width=0.5pt] ({f3(x)},{f3(y)}) circle (0.35);\n"
    s += f"\\draw[otOrange!70!black,line width=1.2pt] ({f3(x - 0.65)},{f3(y)}) arc[start angle=180,end angle=360,x radius=0.65,y radius=0.15];\n"
    return s


def sonde(x, y):
    return (f"\\filldraw[fill=otInk!50,draw=otInk!80,line width=0.4pt] ({f3(x - 0.08)},{f3(y - 0.06)}) rectangle ({f3(x + 0.08)},{f3(y + 0.06)});\n"
            f"\\filldraw[fill=otNavy!40,draw=otNavy!80,line width=0.4pt] ({f3(x - 0.3)},{f3(y - 0.04)}) rectangle ({f3(x - 0.1)},{f3(y + 0.04)}) "
            f"({f3(x + 0.1)},{f3(y - 0.04)}) rectangle ({f3(x + 0.3)},{f3(y + 0.04)});\n")


def a5_enonce():
    s = "\\filldraw[fill=otSky!60,draw=otNavy!70,line width=0.5pt] (0,0) circle (0.25);\n" + lab(0, -0.35, "Terre", "legN", "north")
    s += saturne(4.5, 0) + lab(4.5, -0.45, "Saturne", "legO", "north") + sonde(5.45, 0.6) + lab(5.45, 0.72, "sonde", "leg", "south")
    s += "\\draw[cote] (0,-1.05) -- (4.5,-1.05);\n" + lab(2.25, -1.13, "$1{,}35 \\times 10^{12}$ m", "leg", "north")
    s += lab(0, -1.75, "distances et tailles non à l’échelle", "legG", "north west")
    return fig(s)


K_A5 = 0.035                                 # cm par minute


def a5_corrige():
    t1 = D_A5 / C / 60
    s = f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f3(160 * K_A5 + 0.25)},0);\n"
    for t in range(0, 161, 40):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(t * K_A5)},0) -- ({f3(t * K_A5)},-0.1);\n" + lab(t * K_A5, -0.12, f"${t}$", "legG", "north")
    s += lab(160 * K_A5 + 0.25, -0.5, "$t$ (min)", "leg", "north east")
    s += pt(0, 0, "otNavy", 0.08) + lab(-0.1, 0.15, "envoi", "legN", "south west")
    s += pt(t1 * K_A5, 0, "otOrange!85!black", 0.08) + lab(t1 * K_A5, 0.15, "la sonde\\\\la reçoit", "legO", "south")
    s += pt(2 * t1 * K_A5, 0, "otGreenDark", 0.08) + lab(2 * t1 * K_A5, 0.15, "réponse\\\\reçue", "legV", "south")
    s += notes(0, -0.95, [("$\\Delta t = 1{,}35 \\times 10^{12} \\div (3{,}00 \\times 10^{8})$\\\\$= 4\\,500$ s $= 75$ min", "legV", 0.9),
                          ("aller et retour : $150$ min $= 2{,}5$ h", "legV", 0)])
    POINTS["a5"] = t1
    return fig(s)


FIGURES["a5_enonce"] = a5_enonce()
FIGURES["a5_corrige"] = a5_corrige()


# ====================================================================== quiz 2
def marque_large(l, texte, dessus=False):
    x = xL(l)
    s = f"\\draw[otGreenDark,line width=1.4pt] ({f3(x)},-0.02) -- ({f3(x)},0.5);\n"
    return s + (lab(x, 0.55, texte, "legV", "south") if dessus else lab(x, -0.12, texte, "legV", "north"))


def b1_corrige():
    s = axe_large(graduations=False)
    for l in (200, 400, 800, 1100):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(xL(l))},0) -- ({f3(xL(l))},-0.1);\n"
    s += lab(xL(400), -0.12, "$400$", "legG", "north") + lab(xL(800), -0.12, "$800$", "legG", "north")
    s += marque_large(300, "$300$") + lab(xL(L_L2), -0.55, "$\\lambda$ (nm)", "leg", "north east")
    s += notes(0, -1.05, [("$300 < 400$ : ultraviolet, invisible", "legV", 0)])
    POINTS["b1"] = xL(300)
    return fig(s)


def b2_corrige():
    s = lab(0, 0.6, "lumière blanche : toutes les radiations,\\\\du violet au rouge", "legV", "south west")
    s += sp_continu(0, 0.5, 400, 800, K_V) + sp_axe(0, 400, 800, K_V, 100)
    s += notes(0, -1.05, [("bande colorée sans interruption", "legV", 0)])
    return fig(s)


def b3_corrige():
    s = axe_large(graduations=False)
    for l in (200, 400, 800, 1100):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(xL(l))},0) -- ({f3(xL(l))},-0.1);\n"
    s += lab(xL(400), -0.12, "$400$", "legG", "north") + lab(xL(800), -0.12, "$800$", "legG", "north")
    s += marque_large(850, "$850$", dessus=True) + lab(xL(L_L2), -0.55, "$\\lambda$ (nm)", "leg", "north east")
    s += notes(0, -1.05, [("$8{,}5 \\times 10^{-7}$ m $= 850 \\times 10^{-9}$ m $= 850$ nm", "legV", 0.5),
                          ("$850 > 800$ : infrarouge, invisible", "legV", 0)])
    POINTS["b3"] = xL(850)
    return fig(s)


ORDRE_B4 = [("ultraviolet", 250, 0), ("violet", 420, 1), ("vert", 530, 0), ("orange", 605, 2), ("rouge", 720, 0), ("infrarouge", 950, 1)]


def b4_corrige():
    s = axe_large(zones=False, graduations=False)
    s += f"\\draw[flecheV] (0,0.85) -- ({f3(xL(L_L2))},0.85);\n" + lab(xL(L_L2) / 2, 0.93, "longueur d’onde croissante", "legV", "south")
    for nom, l, rang in ORDRE_B4:
        y = -0.35 - 0.55 * rang
        s += f"\\draw[otInk!45,line width=0.4pt] ({f3(xL(l))},0) -- ({f3(xL(l))},{f3(y)});\n" + lab(xL(l), y - 0.02, nom, "legN", "north")
    POINTS["b4"] = [xL(l) for _, l, _ in ORDRE_B4]
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()


# b5 : le prisme
P_A, P_B, P_C = (2.0, -0.6), (3.0, -0.6), (2.5, 0.5)
X_ENTREE = 2.0 + 0.5 * 0.6 / 1.1             # point de la face gauche à y = 0
E_SORTIE = (2.72, 0.0)


def prisme(y):
    return (f"\\filldraw[fill=otSky!15,draw=otInk!70,line width=0.6pt] ({P_A[0]},{f3(P_A[1] + y)}) -- ({P_B[0]},{f3(P_B[1] + y)}) "
            f"-- ({P_C[0]},{f3(P_C[1] + y)}) -- cycle;\n")


Y_SRC = -0.6                                 # source plus basse : rayon montant, trajet parallèle à la base dans le prisme


def incident(y, couleur):
    return (f"\\draw[{couleur},line width=1.4pt] (0.45,{f3(y + Y_SRC)}) -- ({f3(X_ENTREE)},{f3(y)}) "
            f"-- ({f3(E_SORTIE[0])},{f3(y + E_SORTIE[1])});\n")


def montage(y, source):
    s = (f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.5pt] (0,{f3(y + Y_SRC - 0.18)}) rectangle (0.45,{f3(y + Y_SRC + 0.18)});\n"
         + lab(0.22, y + Y_SRC - 0.25, source, "leg", "north") + prisme(y)
         + f"\\fill[otInk!8] (5.2,{f3(y - 1.4)}) rectangle (5.35,{f3(y + 0.5)});\n\\draw[otInk!50,line width=0.4pt] (5.2,{f3(y - 1.4)}) rectangle (5.35,{f3(y + 0.5)});\n")
    return s


def b5_enonce():
    s = montage(0, "lampe\\\\ou laser") + f"\\draw[otInk!70,line width=1.0pt] (0.45,{f3(Y_SRC)}) -- ({f3(X_ENTREE)},0);\n"
    s += lab(2.5, -0.68, "prisme", "leg", "north") + lab(5.27, 0.55, "écran", "legG", "south")
    return fig(s)


def faisceau(y, l, y_ecran):
    return f"\\draw[fill=none,draw={col(l)},line width=1.0pt] ({f3(E_SORTIE[0])},{f3(y + E_SORTIE[1])}) -- (5.2,{f3(y + y_ecran)});\n"


def b5_corrige():
    s = montage(0, "lampe") + incident(0, "otInk!55")
    for k in range(0, 41):
        l = 400 + 10 * k
        yv = -0.45 - 0.6 * (800 - l) / 400       # le rouge le moins dévié, le violet le plus dévié
        s += f"\\fill[fill={col(l)}] (5.2,{f3(yv - 0.008)}) rectangle (5.35,{f3(yv + 0.008)});\n"
    for l in (420, 480, 540, 600, 660, 720):
        s += faisceau(0, l, -0.45 - 0.6 * (800 - l) / 400)
    s += lab(0, -1.55, "lampe : bande du violet au rouge", "legV", "north west")
    y = -2.75
    s += montage(y, "laser") + incident(y, f"draw={col(520)}")
    yl = -0.45 - 0.6 * (800 - 520) / 400
    s += faisceau(y, 520, yl) + f"\\fill[fill={col(520)}] (5.2,{f3(y + yl - 0.06)}) rectangle (5.35,{f3(y + yl + 0.06)});\n"
    s += lab(0, y - 1.55, "laser de $520$ nm : une seule tache verte", "legV", "north west")
    return fig(s)


FIGURES["b5_enonce"] = b5_enonce()
FIGURES["b5_corrige"] = b5_corrige()


# ====================================================================== quiz 3
RAIES_CD = [468, 480, 509, 644]
RAIES_LI = [460, 610, 671]
RAIES_ZN = [468, 472, 636]


def c1_corrige():
    s = lab(0, 1.85, "lampe à incandescence : spectre continu", "legN", "south west") + sp_continu(1.4, 0.4, 400, 800, K_V)
    s += lab(0, 0.45, "gaz à basse pression : spectre de raies", "legV", "south west") + sp_raies(0, 0.4, RAIES_CD, 400, 800, K_V)
    s += sp_axe(0, 400, 800, K_V, 100)
    s += notes(0, -1.05, [("quelques raies fines sur fond noir", "legV", 0)])
    return fig(s)


def c2_corrige():
    s, pics = profils([2500, 7000], ["red!75!black", "otNavy"], commune=False)
    POINTS["c2"] = pics
    xa, xb = (pics[0] - L_P1) * KX_P, (pics[1] - L_P1) * KX_P
    s += f"\\draw[flecheV] ({f3(xa)},{f3(KY_P + 0.25)}) -- ({f3(xb + 0.05)},{f3(KY_P + 0.25)});\n"
    s += f"\\draw[red!75!black,line width=1.3pt] (0,-1.15) -- (0.6,-1.15);\n" + lab(0.7, -1.15, "$2\\,500$ K", "leg", "west")
    s += f"\\draw[otNavy,line width=1.3pt] (2.6,-1.15) -- (3.2,-1.15);\n" + lab(3.3, -1.15, "$7\\,000$ K", "leg", "west")
    s += notes(0, -1.5, [("plus chaud : maximum déplacé vers les\\\\courtes longueurs d’onde (le bleu)", "legV", 0.9),
                          ("maximum de chaque profil ramené à $1$", "legG", 0)])
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()


# c3 : axe de 5,0 cm pour 400 nm (80 nm par cm)
K_C3 = 5.0 / 400
RAIES_C3 = [455, 616, 690]


def c3(cor=False):
    s = sp_raies(0, 0.5, RAIES_C3, 400, 800, K_C3)
    x = (616 - 400) * K_C3
    s += f"\\draw[fleche] ({f3(x)},1.15) -- ({f3(x)},0.6);\n" + lab(x, 1.2, "raie étudiée", "legN", "south")
    for l, xx in ((400, 0), (800, 5.0)):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3(xx)},0) -- ({f3(xx)},-0.1);\n" + lab(xx, -0.12, f"${l}$ nm", "legG", "north")
    s += f"\\draw[cote] (0,-0.75) -- ({f3(x)},-0.75);\n" + lab(x / 2, -0.83, "$2{,}7$ cm", "leg", "north")
    s += "\\draw[cote] (0,-1.4) -- (5.0,-1.4);\n" + lab(2.5, -1.48, "$5{,}0$ cm", "leg", "north")
    if cor:
        s += notes(0, -2.0, [("$400$ nm sur $5{,}0$ cm : $80$ nm par cm", "legV", 0.5),
                             ("$\\lambda = 400 + 2{,}7 \\times 80 = 616$ nm", "legV", 0)])
    POINTS["c3"] = x
    return fig(s)


FIGURES["c3_enonce"] = c3()
FIGURES["c3_corrige"] = c3(cor=True)

# c4 : couleur et température des étoiles
ETOILES = [("Aldébaran", "otOrange!70", 3900), ("Capella", "yellow!60", 4900), ("Procyon", "white", 6500), ("Spica", "blue!25", 22000)]


def c4_corrige():
    s = "\\draw[flecheV] (0.3,0.75) -- (6.1,0.75);\n" + lab(3.2, 0.83, "température croissante", "legV", "south")
    for k, (nom, c, T) in enumerate(ETOILES):
        x = 0.8 + 1.65 * k
        s += f"\\filldraw[fill={c},draw=otInk!60,line width=0.5pt] ({f3(x)},0) circle (0.35);\n"
        s += lab(x, -0.45, nom, "legN", "north") + lab(x, -0.9, f"${T // 1000}\\,{T % 1000:03d}$ K", "legV", "north")
    s += notes(0, -1.55, [("orangée → jaune → blanche → bleutée :\\\\de plus en plus chaude", "legV", 0)])
    POINTS["c4"] = [T for _, _, T in ETOILES]
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


# c5 : lampe, lithium, cadmium, zinc (de 440 à 700 nm)
K_C5, L51, L52 = 0.021, 440, 700
LAMPE_C5 = sorted(RAIES_LI + RAIES_CD)


def c5(cor=False):
    pas = 1.4 if cor else 0.95
    rangs = [("lampe étudiée", LAMPE_C5), ("lithium", RAIES_LI), ("cadmium", RAIES_CD), ("zinc", RAIES_ZN)]
    s = ""
    for k, (nom, raies) in enumerate(rangs):
        y = -pas * k
        s += lab(0, y + 0.42, nom, "legN", "south west") + sp_raies(y, 0.38, raies, L51, L52, K_C5)
    if cor:
        for raies, yt, c, nom, st in ((RAIES_LI, -0.06, "otOrange!85!black", "Li", "legO"), (RAIES_CD, -0.4, "otNavy", "Cd", "legN")):
            s += lab(-0.06, yt - 0.07, nom, st, "east")
            for l in raies:
                x = (l - L51) * K_C5
                s += f"\\fill[{c}] ({f3(x)},{f3(yt)}) -- ({f3(x - 0.06)},{f3(yt - 0.13)}) -- ({f3(x + 0.06)},{f3(yt - 0.13)}) -- cycle;\n"
    s += sp_axe(-pas * 3, L51, L52, K_C5, 60)
    if cor:
        s += notes(0, -pas * 3 - 0.95, [("Li : lithium ; Cd : cadmium", "legG", 0.5),
                                        ("toutes les raies de Li et de Cd :\\\\lithium et cadmium présents", "legV", 0.9),
                                        ("zinc : $472$ et $636$ nm absentes", "legV", 0)])
    return fig(s)


FIGURES["c5_enonce"] = c5()
FIGURES["c5_corrige"] = c5(cor=True)
