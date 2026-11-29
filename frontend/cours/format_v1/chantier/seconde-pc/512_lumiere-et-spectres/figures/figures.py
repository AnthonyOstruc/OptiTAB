# -*- coding: utf-8 -*-
"""Figures de la notion « Lumière et spectres » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- couleurs des spectres calculées à partir de la longueur d’onde (approximation de Bruton), axe en nm proportionnel ;
- raies d’émission aux longueurs d’onde tabulées (H, He, Na, Hg, éléments des feux d’artifice) ;
- profils d’émission des corps chauds calculés avec la loi de Planck (forme seulement, aucune formule au programme) ;
- ombres et chambre noire : rayons rectilignes passant par les bords de l’objet ou par le trou, tailles par Thalès ;
- les schémas d’énoncé ne portent jamais la réponse. verif_512.py relit ces données.
"""
from math import exp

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
  rayon/.style={otOrange!85!black,line width=0.9pt},
  rayonF/.style={otOrange!85!black,line width=0.9pt,-{Stealth[length=2.2mm]}},
  cote/.style={otInk!75,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  rappel/.style={otMuted,line width=0.45pt,dash pattern=on 1.5pt off 1.5pt},
  fleche/.style={otInk!75,line width=1.0pt,-{Stealth[length=2.4mm]}},
  grille/.style={otInk!13,line width=0.35pt},
}
"""

FIGURES = {}
C_LUM = 3.00e8                       # m/s
AN_S = 365.25 * 24 * 3600            # s
AL_M = C_LUM * AN_S                  # m


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def pt(x, y, col="otInk", r=0.05):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


# ====================================================================== couleurs et spectres
def rgb(l):
    """Couleur approchée (R, G, B sur 255) d’une radiation de longueur d’onde l (nm)."""
    if l < 380 or l > 800:
        return (0, 0, 0)
    if l < 440:
        r, g, b = -(l - 440) / 60, 0.0, 1.0
    elif l < 490:
        r, g, b = 0.0, (l - 440) / 50, 1.0
    elif l < 510:
        r, g, b = 0.0, 1.0, -(l - 510) / 20
    elif l < 580:
        r, g, b = (l - 510) / 70, 1.0, 0.0
    elif l < 645:
        r, g, b = 1.0, -(l - 645) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if l < 420:
        f = 0.35 + 0.65 * (l - 380) / 40
    elif l <= 700:
        f = 1.0
    else:
        f = 0.35 + 0.65 * (800 - l) / 100
    return tuple(int(round(255 * (c * f) ** 0.8)) for c in (r, g, b))


def col(l):
    r, g, b = rgb(l)
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


K_NM = 0.016                         # cm par nm
L0 = 400                             # nm au bord gauche des spectres visibles


def xl(l):
    return (l - L0) * K_NM


def bande_continue(y, h, l1=400, l2=800, pas=2):
    s = ""
    l = l1
    while l < l2:
        s += f"\\fill[fill={col(l + pas / 2)}] ({xl(l):.3f},{y:.3f}) rectangle ({xl(l + pas) + 0.004:.3f},{y + h:.3f});\n"
        l += pas
    return s


def spectre_raies(y, h, raies, l1=400, l2=800):
    s = f"\\fill[black] ({xl(l1):.3f},{y:.3f}) rectangle ({xl(l2):.3f},{y + h:.3f});\n"
    for l in raies:
        s += f"\\fill[fill={col(l)}] ({xl(l) - 0.025:.3f},{y:.3f}) rectangle ({xl(l) + 0.025:.3f},{y + h:.3f});\n"
    return s


def axe_nm(y, l1=400, l2=800, pas=100, titre=True):
    s = f"\\draw[otInk!70,line width=0.6pt] ({xl(l1):.3f},{y:.3f}) -- ({xl(l2):.3f},{y:.3f});\n"
    l = l1
    while l <= l2:
        s += f"\\draw[otInk!70,line width=0.5pt] ({xl(l):.3f},{y:.3f}) -- ({xl(l):.3f},{y - 0.1:.3f});\n" + lab(xl(l), y - 0.12, f"${l}$", "legG", "north")
        l += pas
    if titre:
        s += lab(xl(l2) + 0.38, y - 0.12, "$\\lambda$ (nm)", "leg", "north west")
    return s


def visible_cours():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[violet!12] (-0.9,0) rectangle (0,0.6);\n\\fill[red!10] (6.4,0) rectangle (7.3,0.6);\n"
    s += lab(-0.45, 0.3, "UV", "legP", "center") + lab(6.85, 0.3, "IR", "legR", "center")
    s += bande_continue(0, 0.6)
    s += f"\\draw[otInk!60,line width=0.5pt] (-0.9,0) rectangle (7.3,0.6);\n"
    s += axe_nm(0, titre=False) + lab(7.3, -0.55, "$\\lambda$ (nm)", "leg", "north east")
    for k, (a, b, nom) in enumerate(((400, 450, "violet"), (450, 500, "bleu"), (500, 565, "vert"), (565, 590, "jaune"), (590, 625, "orange"), (625, 800, "rouge"))):
        s += lab(xl((a + b) / 2), 0.68 + 0.38 * (k % 2), nom, "leg", "south")
    s += lab(-0.9, -0.95, "ultraviolet : $\\lambda < 400$ nm\\\\visible : de $400$ à $800$ nm\\\\infrarouge : $\\lambda > 800$ nm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_visible"] = visible_cours()

RAIES_H = [410, 434, 486, 656]
RAIES_HE = [447, 471, 492, 501, 588, 668]
RAIES_NA = [589]
RAIES_HG = [405, 436, 546, 577, 579]


def spectres_cours():
    s = "\\begin{tikzpicture}\n"
    s += lab(0, 1.85, "(a) lampe à incandescence (lumière blanche) :\\\\spectre continu", "legN", "south west")
    s += bande_continue(1.2, 0.6)
    s += lab(0, 0.65, "(b) lampe à hydrogène : spectre de raies", "legN", "south west")
    s += spectre_raies(0, 0.6, RAIES_H)
    for l in RAIES_H:
        s += f"\\draw[otInk!50,line width=0.4pt] ({xl(l):.3f},0) -- ({xl(l):.3f},-0.15);\n"
    s += axe_nm(-0.15, titre=True)
    s += lab(0, -0.85, "raies de l’hydrogène : $410$ ; $434$ ; $486$ ; $656$ nm", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_spectres"] = spectres_cours()


# ====================================================================== profils d’émission des corps chauds (loi de Planck)
def planck(l_nm, T):
    l = l_nm * 1e-9
    return 1 / l ** 5 / (exp(1.4388e-2 / (l * T)) - 1)


KX_P, KY_P = 0.0055, 3.2              # cm par nm ; cm pour l’unité relative


def profils(temps, styles, noms, norme_commune=True, titre="intensité émise (unités arbitraires)"):
    s = "\\begin{tikzpicture}\n"
    lmin, lmax = 200, 1600
    s += f"\\fill[white] ({(lmin - lmin) * KX_P:.3f},0) rectangle (0,0);\n"
    l = 400
    while l < 800:
        s += f"\\fill[fill={col(l + 1)},opacity=0.35] ({(l - lmin) * KX_P:.3f},0) rectangle ({(l + 2 - lmin) * KX_P + 0.004:.3f},{KY_P + 0.2:.3f});\n"
        l += 2
    ref = max(planck(x, max(temps)) for x in range(lmin, lmax + 1, 5))
    for T, st in zip(temps, styles):
        m = ref if norme_commune else max(planck(x, T) for x in range(lmin, lmax + 1, 5))
        pts = " ".join(f"({(x - lmin) * KX_P:.3f},{planck(x, T) / m * KY_P:.3f})" for x in range(lmin, lmax + 1, 10))
        s += f"\\draw[{st},line width=1.3pt] plot coordinates {{{pts}}};\n"
    W = (lmax - lmin) * KX_P
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({W + 0.3:.3f},0);\n\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{KY_P + 0.4:.3f});\n"
    for l in range(200, 1601, 200):
        s += f"\\draw[otInk!70,line width=0.5pt] ({(l - lmin) * KX_P:.3f},0) -- ({(l - lmin) * KX_P:.3f},-0.1);\n" + lab((l - lmin) * KX_P, -0.12, f"${l}$", "legG", "north")
    s += lab(W + 0.3, -0.5, "$\\lambda$ (nm)", "leg", "north east") + lab(0, KY_P + 0.45, titre, "leg", "south west")
    s += lab((600 - lmin) * KX_P, KY_P + 0.12, "visible", "legG", "south") if False else ""
    for k, (st, nom) in enumerate(zip(styles, noms)):
        y = -1.0 - 0.45 * k
        s += f"\\draw[{st},line width=1.3pt] (0,{y:.2f}) -- (0.6,{y:.2f});\n" + lab(0.7, y, nom, "leg", "west")
    s += lab(0, -1.0 - 0.45 * len(noms), "bande colorée : domaine visible", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_corps_chaud"] = profils([3000, 4500, 6000], ["red!75!black", "otOrange!85!black", "otNavy"],
                                   ["$3\\,000$ K (braise)", "$4\\,500$ K", "$6\\,000$ K (surface du Soleil)"], norme_commune=False,
                                   titre="intensité relative (maximum de chaque profil $= 1$)")


# ====================================================================== ombre portée
def ombre(xs, ys, xo, h_obj, xe, etendue=False, rayons=True, h_ecran=2.2):
    """Source en (xs, ys) (ou segment vertical de 0,4 cm si étendue), objet plat centré sur ys en xo, écran en xe."""
    s = ""
    y1, y2 = ys - h_obj / 2, ys + h_obj / 2
    k = (xe - xs) / (xo - xs)
    yb, yh = ys + (y1 - ys) * k, ys + (y2 - ys) * k
    s += f"\\fill[otInk!8] ({xe:.3f},{ys - h_ecran:.3f}) rectangle ({xe + 0.15:.3f},{ys + h_ecran:.3f});\n"
    if etendue:
        a, b = ys - 0.2, ys + 0.2
        kk = k
        # ombre : zone que ne voit aucun point de la source ; pénombre : zone vue par une partie de la source
        o_b, o_h = a + (y1 - a) * kk, b + (y2 - b) * kk
        p_b, p_h = b + (y1 - b) * kk, a + (y2 - a) * kk
        s += f"\\fill[otInk!30] ({xe:.3f},{p_b:.3f}) rectangle ({xe + 0.15:.3f},{p_h:.3f});\n"
        s += f"\\fill[otInk!80] ({xe:.3f},{o_b:.3f}) rectangle ({xe + 0.15:.3f},{o_h:.3f});\n"
        s += f"\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black,line width=0.5pt] ({xs - 0.1:.3f},{a:.3f}) rectangle ({xs + 0.05:.3f},{b:.3f});\n"
        if rayons:
            for (p, q) in ((b, y1), (a, y2), (a, y1), (b, y2)):
                kq = (xe - xs) / (xo - xs)
                s += f"\\draw[rayon] ({xs:.3f},{p:.3f}) -- ({xe:.3f},{p + (q - p) * kq:.3f});\n"
        return s, (o_b, o_h, p_b, p_h)
    s += f"\\fill[otInk!80] ({xe:.3f},{yb:.3f}) rectangle ({xe + 0.15:.3f},{yh:.3f});\n"
    s += f"\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black,line width=0.5pt] ({xs:.3f},{ys:.3f}) circle (0.1);\n"
    if rayons:
        s += f"\\draw[rayon] ({xs:.3f},{ys:.3f}) -- ({xe:.3f},{yh:.3f});\n\\draw[rayon] ({xs:.3f},{ys:.3f}) -- ({xe:.3f},{yb:.3f});\n"
    return s, (yb, yh)


def objet_plat(xo, ys, h):
    return f"\\draw[otInk!85,line width=2.2pt] ({xo:.3f},{ys - h / 2:.3f}) -- ({xo:.3f},{ys + h / 2:.3f});\n"


def ombre_cours():
    s = "\\begin{tikzpicture}\n"
    o, (yb, yh) = ombre(0, 0, 2.0, 0.6, 6.0, h_ecran=1.25)
    s += o + objet_plat(2.0, 0, 0.6)
    s += lab(0, 0.2, "source\\\\ponctuelle", "legO", "south") + lab(2.0, 0.42, "objet\\\\opaque", "leg", "south")
    s += lab(6.25, yh - 0.1, "ombre\\\\portée", "leg", "north west") + lab(6.1, 1.3, "écran", "legG", "south")
    s += lab(3.4, -1.55, "rayons limites : ils passent par les bords de l’objet", "legO", "north")
    return s + "\\end{tikzpicture}"


FIGURES["c_ombre"] = ombre_cours()

# exercice 1 : disque de 10 cm à 30 cm de la lampe, écran à 120 cm ; échelle 1 cm pour 20 cm
D1_OBJ, D1_LAMPE, D1_ECRAN, K1 = 10.0, 30.0, 120.0, 20.0
D1_OMBRE = D1_OBJ * D1_ECRAN / D1_LAMPE


def ex1(cor=False, rapproche=False):
    s = "\\begin{tikzpicture}\n"
    xo = (20.0 if rapproche else D1_LAMPE) / K1
    o, (yb, yh) = ombre(0, 0, xo, D1_OBJ / K1, D1_ECRAN / K1, rayons=cor, h_ecran=1.7)
    s += o + objet_plat(xo, 0, D1_OBJ / K1)
    s += lab(0, -0.2, "lampe", "legO", "north") + lab(xo, D1_OBJ / K1 / 2 + 0.1, "disque", "leg", "south") + lab(D1_ECRAN / K1 + 0.1, 1.75, "écran", "legG", "south")
    s += f"\\draw[cote] (0,-1.0) -- ({xo:.3f},-1.0);\n" + lab(xo / 2, -1.08, f"${20 if rapproche else 30:.0f}$ cm", "leg", "north")
    s += f"\\draw[cote] (0,-1.75) -- ({D1_ECRAN / K1:.3f},-1.75);\n" + lab(D1_ECRAN / K1 / 2, -1.83, "$120$ cm", "leg", "north")
    if cor:
        s += f"\\draw[cote] ({D1_ECRAN / K1 + 0.45:.3f},{yb:.3f}) -- ({D1_ECRAN / K1 + 0.45:.3f},{yh:.3f});\n"
        d = D1_OBJ * D1_ECRAN / (20.0 if rapproche else D1_LAMPE)
        s += lab(D1_ECRAN / K1 + 0.55, 0, f"ombre :\\\\${d:.0f}$ cm", "leg", "west")
    return s + "\\end{tikzpicture}"


def ex1_penombre():
    s = "\\begin{tikzpicture}\n"
    xo, xe = D1_LAMPE / K1, D1_ECRAN / K1
    o, (ob, oh, pb, ph) = ombre(0, 0, xo, D1_OBJ / K1, xe, etendue=True, h_ecran=1.8)
    s += o + objet_plat(xo, 0, D1_OBJ / K1)
    s += lab(-0.15, 0, "lampe\\\\étendue", "legO", "east")
    s += lab(xe + 0.3, (oh + ob) / 2, "ombre", "leg", "west") + lab(xe + 0.3, (ph + oh) / 2 + 0.1, "pénombre", "legG", "west")
    s += lab(xe + 0.3, (pb + ob) / 2 - 0.1, "pénombre", "legG", "west")
    return s + "\\end{tikzpicture}"


FIGURES["en1_ombre"] = ex1()
FIGURES["ex1_cor"] = ex1(cor=True)
FIGURES["ex1_cor2"] = ex1(cor=True, rapproche=True)
FIGURES["ex1_cor3"] = ex1_penombre()


# ====================================================================== exercice 2 : visible, UV ou IR
RAD2 = [("A", 365), ("B", 450), ("C", 532), ("D", 650), ("E", 940)]
K2 = 0.0085                                  # cm par nm, axe de 200 à 1 100 nm


def ex2(cor=False):
    s = "\\begin{tikzpicture}\n"
    x = lambda l: (l - 200) * K2
    if cor:
        s += f"\\fill[violet!12] (0,0) rectangle ({x(400):.3f},0.5);\n\\fill[red!10] ({x(800):.3f},0) rectangle ({x(1100):.3f},0.5);\n"
        l = 400
        while l < 800:
            s += f"\\fill[fill={col(l + 1)}] ({x(l):.3f},0) rectangle ({x(l + 2) + 0.004:.3f},0.5);\n"
            l += 2
        s += lab(x(300), 0.55, "UV", "legP", "south") + lab(x(600), 0.55, "visible", "leg", "south") + lab(x(950), 0.55, "IR", "legR", "south")
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({x(1100) + 0.3:.3f},0);\n"
    for l in range(200, 1101, 100):
        s += f"\\draw[otInk!70,line width=0.5pt] ({x(l):.3f},0) -- ({x(l):.3f},-0.1);\n" + (lab(x(l), -0.12, f"${l}$", "legG", "north") if l % 200 == 0 else "")
    s += lab(x(1100) + 0.3, -0.12, "$\\lambda$ (nm)", "leg", "north west")
    for k, (nom, l) in enumerate(RAD2):
        y = -0.75 - 0.42 * (k % 2)
        s += f"\\draw[otInk!50,line width=0.4pt] ({x(l):.3f},-0.45) -- ({x(l):.3f},{y + 0.1:.3f});\n" + pt(x(l), 0, "otInk", 0.06)
        s += lab(x(l), y + 0.08, f"{nom} : ${l}$", "legN", "north")
    return s + "\\end{tikzpicture}"


FIGURES["en2_rayonnements"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : lumière blanche, lumière colorée
def bande_partielle(y, h, l1, l2, pas=2):
    s = f"\\fill[black] ({xl(400):.3f},{y:.3f}) rectangle ({xl(800):.3f},{y + h:.3f});\n"
    l = l1
    while l < l2:
        s += f"\\fill[fill={col(l + pas / 2)}] ({xl(l):.3f},{y:.3f}) rectangle ({xl(l + pas) + 0.004:.3f},{y + h:.3f});\n"
        l += pas
    return s


SPECTRES3 = [("(a) lampe à incandescence", "continu", (400, 800)), ("(b) diode électroluminescente rouge", "bande", (615, 645)),
             ("(c) pointeur laser rouge", "raie", 650)]


def ex3(cor=False):
    s = "\\begin{tikzpicture}\n"
    notes = {"continu": "toutes les couleurs : lumière blanche", "bande": "quelques radiations : lumière colorée",
             "raie": "une seule radiation : lumière monochromatique"}
    for k, (titre, typ, val) in enumerate(SPECTRES3):
        y = -(1.85 if cor else 1.35) * k
        s += lab(0, y + 0.65, titre, "legN", "south west")
        if typ == "continu":
            s += bande_continue(y, 0.55)
        elif typ == "bande":
            s += bande_partielle(y, 0.55, *val)
        else:
            s += spectre_raies(y, 0.55, [val])
        if cor:
            s += lab(0, y - 0.08, notes[typ], "legP", "north west")
    s += axe_nm(-2 * (1.85 if cor else 1.35) - (0.55 if cor else 0))
    return s + "\\end{tikzpicture}"


FIGURES["en3_lumieres"] = ex3()
FIGURES["ex3_cor"] = ex3(cor=True)


# ====================================================================== exercice 4 : Soleil, Terre, Lune
D_ST, D_TL = 1.50e11, 3.84e8                 # m


def astre(x, y, r, couleur, nom, dessous=True):
    return (f"\\filldraw[fill={couleur},draw=otInk!60,line width=0.5pt] ({x:.2f},{y:.2f}) circle ({r:.2f});\n"
            + lab(x, y - r - 0.1, nom, "legN", "north") if dessous else
            f"\\filldraw[fill={couleur},draw=otInk!60,line width=0.5pt] ({x:.2f},{y:.2f}) circle ({r:.2f});\n" + lab(x, y + r + 0.1, nom, "legN", "south"))


def ex4(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += astre(0, 0, 0.8, "yellow!60!orange", "Soleil") + astre(5.6, 0, 0.25, "otSky!50", "Terre") + astre(7.3, 0, 0.1, "otInk!25", "")
    s += lab(7.48, 0, "Lune", "legN", "west")
    s += "\\draw[rayonF] (0.85,0.15) -- (5.3,0.15);\n\\draw[rayonF] (5.85,0.12) -- (7.18,0.12);\n"
    s += lab(3.1, 0.2, "$1{,}50 \\times 10^{11}$ m", "leg", "south") + lab(6.55, 0.2, "$3{,}84 \\times 10^{8}$ m", "leg", "south")
    if cor:
        s += lab(3.1, -0.15, "$500$ s $= 8$ min $20$ s", "legO", "north") + lab(6.55, -0.15, "$1{,}28$ s", "legO", "north")
    s += lab(0, -1.35, "tailles et distances non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en4_soleil"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : couleur des étoiles
ETOILES5 = [("A", 12000, "Rigel", "bleu-blanc"), ("B", 3500, "Bételgeuse", "rouge-orangé"), ("C", 5800, "Soleil", "jaune-blanc")]


def ex5(cor=False):
    styles = ["otNavy", "red!75!black", "otOrange!85!black"]
    if cor:
        noms = [f"{n} : {e}, ${T:,}$ K, {c}".replace(",", "\\,") .replace("\\, K", " K") for n, T, e, c in ETOILES5]
        noms = [f"{n} : {e} ($T = {T // 1000}\\,{T % 1000:03d}$ K)" for n, T, e, c in ETOILES5]
    else:
        noms = [f"profil {n}" for n, T, e, c in ETOILES5]
    return profils([T for n, T, e, c in ETOILES5], styles, noms, norme_commune=False, titre="intensité relative (maximum de chaque profil $= 1$)")


FIGURES["en5_etoiles"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


def disques5():
    s = "\\begin{tikzpicture}\n"
    teintes = {"Rigel": "blue!25!white", "Bételgeuse": "red!55!orange", "Soleil": "yellow!45!white"}
    for k, (n, T, e, c) in enumerate(sorted(ETOILES5, key=lambda t: t[1])):
        x = 2.6 * k
        s += f"\\filldraw[fill={teintes[e]},draw=otInk!50,line width=0.5pt] ({x:.2f},0) circle (0.45);\n"
        s += lab(x, -0.55, f"{e}\\\\${T // 1000}\\,{T % 1000:03d}$ K\\\\{c}", "leg", "north")
    s += "\\draw[fleche] (-0.4,1.0) -- (5.6,1.0);\n" + lab(2.6, 1.08, "température croissante : la lumière s’enrichit en bleu", "legP", "south")
    return s + "\\end{tikzpicture}"


FIGURES["ex5_cor2"] = disques5()


# ====================================================================== exercice 6 : identifier un gaz
REF6 = [("hydrogène", RAIES_H), ("hélium", RAIES_HE), ("sodium", RAIES_NA), ("mercure", RAIES_HG)]
INCONNU6 = RAIES_HG


def ex6(cor=False):
    s = "\\begin{tikzpicture}\n"
    rangs = REF6 + [("inconnue", INCONNU6)]
    for k, (nom, raies) in enumerate(rangs):
        y = -0.75 * k - (0.35 if k == 4 else 0)
        s += spectre_raies(y, 0.45, raies) + lab(-0.1, y + 0.22, nom, "legN" if k < 4 else "legO", "east")
    yb = -0.75 * 4 - 0.35
    if cor:
        for l in INCONNU6:
            s += f"\\draw[otOrange!85!black,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({xl(l):.3f},{yb + 0.45:.3f}) -- ({xl(l):.3f},{-0.75 * 3:.3f});\n"
        s += lab(-0.1, yb - 0.05, "mêmes raies\\\\que le mercure", "legO", "north east")
    s += axe_nm(yb - 0.05)
    return s + "\\end{tikzpicture}"


FIGURES["en6_spectres"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


def melange6():
    s = "\\begin{tikzpicture}\n"
    s += spectre_raies(0.8, 0.45, RAIES_HG) + lab(-0.1, 1.02, "mercure", "legN", "east")
    s += spectre_raies(0, 0.45, RAIES_NA) + lab(-0.1, 0.22, "sodium", "legN", "east")
    s += spectre_raies(-0.95, 0.45, sorted(RAIES_HG + RAIES_NA)) + lab(-0.1, -0.73, "mélange", "legO", "east")
    s += lab(-1.6, -1.65, "le mélange émet les raies des deux éléments", "legP", "north west")
    s += axe_nm(-1.0)
    return s + "\\end{tikzpicture}"


FIGURES["ex6_cor2"] = melange6()


# ====================================================================== exercice 7 : l’année-lumière
D_PROXIMA_AL = 4.2
V_VOYAGER = 17e3                             # m/s


def ex7(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += astre(0, 0, 0.45, "yellow!60!orange", "Soleil") + astre(6.6, 0, 0.3, "red!45!orange", "Proxima")
    s += "\\draw[rayonF] (6.25,0.12) -- (0.5,0.12);\n" + lab(3.3, 0.2, f"$d = {fr(D_PROXIMA_AL)}$ années-lumière", "leg", "south")
    if cor:
        s += lab(3.3, -0.75, "$d \\approx 4{,}0 \\times 10^{16}$ m\\\\la lumière met $4{,}2$ ans", "legO", "north")
    s += lab(0, -1.75 if cor else -1.35, "tailles et distances non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en7_proxima"] = ex7()
FIGURES["ex7_cor"] = ex7(cor=True)


# ====================================================================== exercice 8 : chambre noire
H8_OBJ, D8_OBJ, D8_BOITE, K8 = 12.0, 30.0, 15.0, 7.5      # cm ; cm ; cm ; cm réels par cm
H8_IMG = H8_OBJ * D8_BOITE / D8_OBJ


def ex8(cor=False, d_obj=D8_OBJ):
    s = "\\begin{tikzpicture}\n"
    xo, xb = -d_obj / K8, D8_BOITE / K8
    hb = 1.3
    s += f"\\draw[otInk!80,line width=1.0pt] (0,0.06) -- (0,{hb:.2f}) -- ({xb:.3f},{hb:.2f}) -- ({xb:.3f},{-hb:.2f}) -- (0,{-hb:.2f}) -- (0,-0.06);\n"
    s += f"\\fill[otInk!8] ({xb - 0.06:.3f},{-hb:.2f}) rectangle ({xb:.3f},{hb:.2f});\n"
    ho = H8_OBJ / K8
    s += f"\\draw[otOrange!85!black,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({xo:.3f},{-ho / 2:.3f}) -- ({xo:.3f},{ho / 2:.3f});\n"
    s += lab(xo - 0.1, 0, "bougie\\\\(objet)", "legO", "east")
    s += lab(0.05, hb + 0.08, "trou", "leg", "south") + lab(xb, hb + 0.08, "écran\\\\translucide", "legG", "south")
    s += f"\\draw[cote] ({xo:.3f},{-hb - 0.35:.3f}) -- (0,{-hb - 0.35:.3f});\n" + lab(xo / 2, -hb - 0.43, f"${d_obj:.0f}$ cm", "leg", "north")
    s += f"\\draw[cote] (0,{-hb - 0.35:.3f}) -- ({xb:.3f},{-hb - 0.35:.3f});\n" + lab(xb / 2, -hb - 0.43, f"${D8_BOITE:.0f}$ cm", "leg", "north")
    if cor:
        hi = H8_OBJ * D8_BOITE / d_obj / K8
        s += f"\\draw[rayon] ({xo:.3f},{ho / 2:.3f}) -- ({xb:.3f},{-hi / 2:.3f});\n\\draw[rayon] ({xo:.3f},{-ho / 2:.3f}) -- ({xb:.3f},{hi / 2:.3f});\n"
        s += f"\\draw[otOrange!85!black,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({xb - 0.12:.3f},{hi / 2:.3f}) -- ({xb - 0.12:.3f},{-hi / 2:.3f});\n"
        s += lab(xb + 0.15, 0, f"image\\\\renversée\\\\${H8_OBJ * D8_BOITE / d_obj:.1f}$ cm".replace(".", "{,}"), "leg", "west")
    return s + "\\end{tikzpicture}"


FIGURES["en8_chambre"] = ex8()
FIGURES["ex8_cor"] = ex8(cor=True)
FIGURES["ex8_cor2"] = ex8(cor=True, d_obj=20.0)


def ex8_flou():
    s = "\\begin{tikzpicture}\n"
    xo, xb = -D8_OBJ / K8, D8_BOITE / K8
    hb = 1.3
    s += f"\\draw[otInk!80,line width=1.0pt] (0,0.3) -- (0,{hb:.2f}) -- ({xb:.3f},{hb:.2f}) -- ({xb:.3f},{-hb:.2f}) -- (0,{-hb:.2f}) -- (0,-0.3);\n"
    ho = H8_OBJ / K8
    s += pt(xo, ho / 2, "otOrange!85!black", 0.07) + lab(xo - 0.1, ho / 2, "un point\\\\de la flamme", "legO", "east")
    for yy in (0.3, -0.3):
        y_ecran = ho / 2 + (yy - ho / 2) * (xb - xo) / (0 - xo)
        s += f"\\draw[rayon] ({xo:.3f},{ho / 2:.3f}) -- ({xb:.3f},{y_ecran:.3f});\n"
    y1 = ho / 2 + (0.3 - ho / 2) * (xb - xo) / (-xo)
    y2 = ho / 2 + (-0.3 - ho / 2) * (xb - xo) / (-xo)
    s += f"\\fill[otOrange!45] ({xb - 0.08:.3f},{y2:.3f}) rectangle ({xb:.3f},{y1:.3f});\n"
    s += lab(xb + 0.1, (y1 + y2) / 2, "une tache\\\\au lieu\\\\d’un point", "leg", "west")
    s += lab(0.1, -hb - 0.12, "trou large", "legG", "north")
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor3"] = ex8_flou()


# ====================================================================== exercice 9 : Python
RAD9 = [365, 589, 940]


def ex9(cor=False):
    s = "\\begin{tikzpicture}\n"
    x = lambda l: (l - 200) * K2
    if cor:
        s += f"\\fill[violet!12] (0,0) rectangle ({x(400):.3f},0.5);\n\\fill[red!10] ({x(800):.3f},0) rectangle ({x(1100):.3f},0.5);\n"
        l = 400
        while l < 800:
            s += f"\\fill[fill={col(l + 1)}] ({x(l):.3f},0) rectangle ({x(l + 2) + 0.004:.3f},0.5);\n"
            l += 2
        s += lab(x(300), 0.55, "\"UV\"", "legP", "south") + lab(x(600), 0.55, "\"visible\"", "leg", "south") + lab(x(950), 0.55, "\"IR\"", "legR", "south")
    else:
        s += f"\\draw[otInk!60,line width=0.8pt] ({x(400):.3f},-0.05) -- ({x(400):.3f},0.5);\n\\draw[otInk!60,line width=0.8pt] ({x(800):.3f},-0.05) -- ({x(800):.3f},0.5);\n"
        s += lab(x(400), 0.55, "$400$ nm", "leg", "south") + lab(x(800), 0.55, "$800$ nm", "leg", "south")
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({x(1100) + 0.3:.3f},0);\n"
    for l in range(200, 1101, 200):
        s += f"\\draw[otInk!70,line width=0.5pt] ({x(l):.3f},0) -- ({x(l):.3f},-0.1);\n" + lab(x(l), -0.12, f"${l}$", "legG", "north")
    s += lab(x(1100) + 0.3, -0.12, "$\\lambda$ (nm)", "leg", "north west")
    for l in RAD9:
        s += f"\\draw[otInk!50,line width=0.4pt] ({x(l):.3f},-0.45) -- ({x(l):.3f},-0.65);\n" + pt(x(l), 0, "otInk", 0.06) + lab(x(l), -0.67, f"${l}$", "legN", "north")
    return s + "\\end{tikzpicture}"


FIGURES["en9_python"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : feux d’artifice
ELEMENTS10 = [("sodium", 589, "jaune-orangé"), ("strontium", 650, "rouge"), ("baryum", 524, "vert"), ("cuivre", 450, "bleu")]
FEUX10 = [("A", 650), ("B", 524), ("C", 589)]


def ex10(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (nom, l) in enumerate(FEUX10):
        y = -0.8 * k
        el = [e for e in ELEMENTS10 if e[1] == l][0]
        s += spectre_raies(y, 0.45, [l]) + lab(-0.1, y + 0.22, f"feu {nom} : {el[0]}" if cor else f"feu {nom}", "legN", "east")
    s += axe_nm(-0.8 * 2 - 0.05)
    return s + "\\end{tikzpicture}"


FIGURES["en10_feux"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


def feu_blanc():
    s = "\\begin{tikzpicture}\n"
    s += lab(0, 0.65, "feu blanc (magnésium très chaud) :\\\\spectre continu", "legN", "south west")
    s += bande_continue(0, 0.55) + axe_nm(-0.05)
    return s + "\\end{tikzpicture}"


FIGURES["ex10_cor2"] = feu_blanc()


# ====================================================================== exercice 11 : laser Terre-Lune
DT11, L11 = 2.56, 532                        # s ; nm
D11 = C_LUM * DT11 / 2


def ex11(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += astre(0, 0, 0.9, "otSky!50", "Terre") + astre(7.0, 0, 0.3, "otInk!25", "Lune")
    s += f"\\fill[otInk!75] (6.6,-0.08) rectangle (6.7,0.08);\n" + lab(6.65, 0.5, "réflecteur", "legG", "south")
    s += f"\\fill[green!60!black] (0.85,-0.08) rectangle (1.05,0.08);\n"
    if cor:
        s += f"\\draw[{{Stealth[length=2.2mm]}}-,green!55!black,line width=0.9pt] (6.55,0.12) -- (1.1,0.12);\n" if False else ""
        s += "\\draw[green!55!black,line width=0.9pt,-{Stealth[length=2.2mm]}] (1.1,0.1) -- (6.55,0.1);\n"
        s += "\\draw[green!40!black,line width=0.9pt,-{Stealth[length=2.2mm]}] (6.55,-0.1) -- (1.1,-0.1);\n"
        s += lab(3.8, 0.18, "aller", "legV", "south") + lab(3.8, -0.18, "retour", "legV", "north")
        s += f"\\draw[cote] (0,-1.55) -- (7.0,-1.55);\n" + lab(3.5, -1.63, "$d \\approx 3{,}84 \\times 10^{8}$ m", "leg", "north")
    else:
        s += "\\draw[green!55!black,line width=0.9pt,-{Stealth[length=2.2mm]}] (1.1,0.0) -- (6.55,0.0);\n"
        s += lab(3.8, 0.08, "faisceau laser vert, $\\lambda = 532$ nm", "legV", "south")
    s += lab(0, -2.15 if cor else -1.45, "tailles et distances non respectées", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en11_laser"] = ex11()
FIGURES["ex11_cor"] = ex11(cor=True)

# ====================================================================== exercice 12 : nébuleuse d’Orion
RAIES12 = [410, 434, 486, 501, 656]
D12_AL = 1344


def ex12(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += spectre_raies(0, 0.5, RAIES12) + lab(-0.1, 0.25, "nébuleuse", "legO", "east")
    s += spectre_raies(-0.8, 0.5, RAIES_H) + lab(-0.1, -0.55, "hydrogène", "legN", "east")
    if cor:
        for l in RAIES12:
            if l in RAIES_H:
                s += f"\\draw[otOrange!85!black,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({xl(l):.3f},0) -- ({xl(l):.3f},-0.3);\n"
        s += f"\\draw[red!70!black,line width=0.8pt] ({xl(501):.3f},0.55) -- ({xl(501):.3f},0.75);\n" + lab(xl(501), 0.78, "$501$ nm : pas de l’hydrogène (oxygène)", "legR", "south")
    s += axe_nm(-0.85)
    return s + "\\end{tikzpicture}"


FIGURES["en12_orion"] = ex12()
FIGURES["ex12_cor"] = ex12(cor=True)


def ex12_distance():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (7.3,0);\n"
    for txt, x in (("il y a $1\\,344$ ans", 0.0), ("aujourd’hui", 7.0)):
        s += f"\\draw[otInk!70,line width=0.5pt] ({x:.2f},0) -- ({x:.2f},-0.1);\n" + lab(x, -0.12, txt, "legG", "north")
    s += pt(0, 0, "otOrange!85!black", 0.09) + lab(0, 0.15, "la lumière\\\\quitte la nébuleuse", "legO", "south west")
    s += pt(7.0, 0, "otNavy", 0.09) + lab(7.0, 0.15, "elle atteint\\\\nos télescopes", "legN", "south east")
    s += lab(3.5, -0.7, "$1\\,344$ ans de voyage à $3{,}00 \\times 10^{8}$ m/s", "leg", "north")
    return s + "\\end{tikzpicture}"


FIGURES["ex12_cor2"] = ex12_distance()
