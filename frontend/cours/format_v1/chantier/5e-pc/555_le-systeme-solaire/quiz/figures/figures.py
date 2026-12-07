# -*- coding: utf-8 -*-
r"""Figures du quiz « Le système solaire » (physique-chimie 5e, notion 555).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : astres, bord du Soleil, rayons de lumière, schéma d'ensemble,
Terre vue du pôle Nord, orbite de la Terre, comète, caillou (astéroïde), personnage.
Rigueur : les figures « à la même échelle » le sont vraiment (rayons calculés à partir des diamètres) ; les axes de
distances sont proportionnels aux ua ; les autres figures portent « tailles et distances non respectées » ; Terre
vue du pôle Nord, rotation et révolution dans le sens inverse des aiguilles d'une montre ; Soleil à un foyer de
l'orbite de la comète, queue à l'opposé du Soleil ; face au sud, l'est est à gauche et l'ouest à droite.
Énoncés et contexte sans vert de réponse ; vert foncé = réponses ; orange = pièges.
"""
import importlib.util
import math
import random
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig555_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
_astre0 = _c.astre


def _astre_anneau(x, y, r, col, anneau=False):
    """Astre ; avec anneau : moitié arrière de l'anneau dessinée avant la planète (cachée), moitié avant après."""
    if not anneau:
        return _astre0(x, y, r, col)
    a, b, st = r * 1.7, r * 0.4, "brown!50!black,line width=0.7pt"
    s = f"\\draw[{st}] ({x + a:.3f},{y:.3f}) arc[start angle=0,end angle=180,x radius={a:.3f},y radius={b:.3f}];\n"
    s += _astre0(x, y, r, col)
    s += f"\\draw[{st}] ({x - a:.3f},{y:.3f}) arc[start angle=180,end angle=360,x radius={a:.3f},y radius={b:.3f}];\n"
    return s


_c.astre = _astre_anneau          # aussi pour le schéma d'ensemble du cours (systeme)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
# Ciel nocturne : le fond sombre n'est pas un trait ; étiquettes blanches voulues (contrôlées à l'œil sur la planche)
TOLERE = {"a1_enonce": "texte blanc sur le ciel de nuit", "b5_enonce": "texte blanc sur le ciel du soir"}
LV, LO, LN, LB, LR, LG, L = "leg,text=otGreenDark", "legO", "legN", "legB", "legR", "legG", "leg"
LW = "leg,text=white"
tikz, lab, rep, points, caillou, personnage = _c.tikz, _c.lab, _c.rep, _c.points, _c.caillou, _c.personnage
astre, soleil_bord, rayon, comete, soleil = _c.astre, _c.soleil_bord, _c.rayon, _c.comete, _c.soleil
PL, SOLEIL_C, UA_KM = _c.P, _c.SOLEIL_C, _c.UA_KM
LUNE_C = "otInk!25"
CIEL = "otNavy!75!black"
SOL_NUIT = "black!75!green!55"

# Données relues par verif_quiz.py
D = {
    "a3": {"Neptune": 49200, "Mercure": 4900},
    "a4": [("Vénus", 108, "km"), ("La ceinture d’astéroïdes", 2.7, "ua"), ("Uranus", 19, "ua"), ("Pluton", 5900, "km")],
    "a5": {"Mercure": 0.4, "Terre": 1, "Jupiter": 5.2, "Saturne": 9.5},
    "b3": {"decouverte": 1781, "periode": 84, "annee": 2000},
    "b5": 2,
    "x": {"saturne_km": 1430, "saturne_d": 116000, "terre_d": 12700, "mercure_d": 4900, "ganymede_d": 5270, "ans": 7},
}
GEOM = {}


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def fr(v):
    return f"{v:g}".replace(".", "{,}")


def nb(n):
    return _c.nb(n)


def corps(t):
    """Contenu d'une figure tikz du cours, sans l'environnement."""
    return t.replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")


def tab(lignes, larg, h=0.56, verts=(), oranges=(), x0=0.0, y0=0.0):
    """Tableau : en-tête et première colonne bleutés ; cases vertes (réponses) ou orange (pièges)."""
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            xa, xb, ya, yb = xs[j], xs[j + 1], y0 - h * i, y0 - h * (i + 1)
            if (i, j) in verts:
                fill, st = "otGreen!16", LV
            elif (i, j) in oranges:
                fill, st = "otOrange!14", LO
            elif i == 0:
                fill, st = "otNavy!8", LN
            elif j == 0:
                fill, st = "otNavy!8", L
            else:
                fill, st = "white", L
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] {P(xa, yb)} rectangle {P(xb, ya)};\n"
            if t:
                s += f"\\node[{st}] at {P((xa + xb) / 2, (ya + yb) / 2)} {{{t}}};\n"
    return s, xs, y0 - h * len(lignes)


def num_v(x, y, n):
    """Numéro vert dans un rond (corrigés)."""
    return (f"\\node[circle,draw=otGreenDark,line width=0.7pt,fill=white,inner sep=0.6pt,minimum size=0.42cm,"
            f"font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont,text=otGreenDark] at {P(x, y)} {{{n}}};\n")


def etoiles(x0, y0, x1, y1, n, graine, exclus=()):
    """Petites étoiles blanches tirées dans un rectangle, hors des zones exclues (xa, ya, xb, yb)."""
    g = random.Random(graine)
    s, k = "", 0
    while k < n:
        x, y = g.uniform(x0, x1), g.uniform(y0, y1)
        if any(xa <= x <= xb and ya <= y <= yb for xa, ya, xb, yb in exclus):
            continue
        s += f"\\fill[white] {P(x, y)} circle ({g.uniform(0.012, 0.028):.3f});\n"
        k += 1
    return s


def sonde(x, y, k=1.0):
    """Sonde spatiale : corps, deux panneaux solaires, antenne parabolique."""
    s = f"\\filldraw[fill=blue!35,draw=otInk!70,line width=0.4pt] {P(x - 0.42 * k, y - 0.05 * k)} rectangle {P(x - 0.11 * k, y + 0.05 * k)};\n"
    s += f"\\filldraw[fill=blue!35,draw=otInk!70,line width=0.4pt] {P(x + 0.11 * k, y - 0.05 * k)} rectangle {P(x + 0.42 * k, y + 0.05 * k)};\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.5pt] {P(x - 0.11 * k, y - 0.08 * k)} rectangle {P(x + 0.11 * k, y + 0.08 * k)};\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] {P(x, y + 0.15 * k)} ellipse ({0.13 * k:.3f} and {0.05 * k:.3f});\n"
    return s


def jupiter(x, y, r):
    s = astre(x, y, r, PL["Jupiter"]["col"])
    for dy in (-0.32, 0.28):
        w = r * math.sqrt(1 - dy * dy)
        s += f"\\draw[brown!60!black,line width=0.5pt] {P(x - 0.9 * w, y + dy * r)} -- {P(x + 0.9 * w, y + dy * r)};\n"
    return s


def lune(x, y, r):
    s = astre(x, y, r, LUNE_C)
    for dx, dy, rr in ((-0.3, 0.25, 0.16), (0.35, -0.15, 0.12), (0.05, -0.45, 0.09)):
        s += f"\\fill[otInk!45] {P(x + dx * r, y + dy * r)} circle ({rr * r:.3f});\n"
    return s


# ====================================================================== quiz 1
# ---- a1 : Jupiter dans le ciel du soir
def ciel_jules(corrige=False):
    s = f"\\fill[{CIEL}] {P(0, 0)} rectangle {P(6.0, 3.2)};\n"
    s += etoiles(0.15, 0.95, 5.85, 3.05, 26, 4, exclus=((3.9, 1.9, 5.6, 2.7), (0.8, 0.6, 2.0, 2.1)))
    s += f"\\fill[{SOL_NUIT}] {P(0, 0)} -- {P(0, 0.72)} .. controls {P(2.0, 0.95)} and {P(4.0, 0.55)} .. {P(6.0, 0.8)} -- {P(6.0, 0)} -- cycle;\n"
    s += f"\\fill[yellow!30,opacity=0.45] {P(4.3, 2.3)} circle (0.17);\n\\fill[yellow!12] {P(4.3, 2.3)} circle (0.08);\n"
    s += lab(4.48, 2.3, "Jupiter", LW, "west")
    s += personnage(1.4, 0.72, 1.0, "otOrange!75") + lab(1.4, 0.36, "Jules", LW, "center")
    s += f"\\draw[yellow!55,dashed,line width=0.5pt] {P(1.5, 1.66)} -- {P(4.12, 2.27)};\n"
    return tikz(s)


FIGURES["a1_enonce"] = ciel_jules()


def renvoi_jupiter():
    s = astre(0.0, 0.0, 0.45, SOLEIL_C) + jupiter(4.6, 1.1, 0.3) + astre(5.0, -0.9, 0.15, PL["Terre"]["col"])
    s += rayon(0.45, 0.1, 4.28, 1.02) + rayon(4.65, 0.78, 4.97, -0.72)
    s += lab(0.0, -0.55, "Soleil : une étoile,\\\\il produit sa lumière", LO, "north")
    s += lab(4.98, 1.1, "Jupiter", L, "west") + lab(5.22, -0.9, "Terre\\\\(Jules)", LB, "west")
    s += lab(2.8, -1.55, "Jupiter renvoie la lumière du Soleil :\\\\elle n’en produit pas", LV, "north")
    return tikz(s)


FIGURES["a1_corrige"] = renvoi_jupiter()

# ---- a2 : le Soleil, une étoile
FIGURES["a2_enonce"] = _c.systeme(groupes=False)


def soleil_jupiter():
    rs, rj, rt = _c.r_ech(_c.SOLEIL_D), _c.r_ech(PL["Jupiter"]["diam"]), _c.r_ech(PL["Terre"]["diam"])
    xj, xt = 0.25 + 0.4 + rj, 0.25 + 0.4 + 2 * rj + 0.9
    GEOM["a2"] = {"rs": rs, "rj": rj, "rt": rt}
    s = soleil_bord(0.25, rs, 1.3) + jupiter(xj, 0.0, rj) + astre(xt, 0.0, rt, PL["Terre"]["col"])
    s += lab(0.0, 1.38, "Soleil :\\\\une étoile", LV, "south")
    s += lab(xj, -rj - 0.1, "Jupiter : la plus\\\\grosse planète", LV, "north")
    s += lab(xt, -0.2, "Terre", LB, "north")
    s += lab(1.9, -2.05, "Soleil, Jupiter et Terre à la même échelle", LG, "north")
    return tikz(s)


FIGURES["a2_corrige"] = soleil_jupiter()

# ---- a3 : Neptune et Mercure à la même échelle (1 cm pour 20 000 km)
KM_CM3 = 20000
RN3, RM3 = D["a3"]["Neptune"] / KM_CM3 / 2, D["a3"]["Mercure"] / KM_CM3 / 2


def neptune_mercure(corrige=False):
    s = astre(0.0, 0.0, RN3, PL["Neptune"]["col"])
    if not corrige:
        s += astre(2.4, 0.0, RM3, PL["Mercure"]["col"])
        s += lab(0.0, -RN3 - 0.1, f"Neptune\\\\${nb(D['a3']['Neptune'])}$ km", L, "north")
        s += lab(2.4, -0.25, f"Mercure\\\\${nb(D['a3']['Mercure'])}$ km", L, "north")
        s += lab(1.0, -2.35, "les deux planètes à la même échelle", LG, "north")
        return tikz(s)
    n = 0
    x = -RN3 + RM3
    while x + RM3 <= RN3 + 0.02:
        s += astre(x, 0.0, RM3, PL["Mercure"]["col"])
        n += 1
        x += 2 * RM3
    GEOM["a3"] = n
    s += lab(0.0, RN3 + 0.1, "Neptune", L, "south")
    s += lab(0.0, -RN3 - 0.1, f"${nb(D['a3']['Neptune'])} \\div {nb(D['a3']['Mercure'])} \\approx {n}$ :\\\\environ ${n}$ Mercure le long du diamètre", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = neptune_mercure()
FIGURES["a3_corrige"] = neptune_mercure(True)

# ---- a4 : rappel de l'unité astronomique, puis conversions
def rappel_ua():
    s = astre(0.0, 0.0, 0.45, SOLEIL_C) + astre(5.0, 0.0, 0.13, PL["Terre"]["col"])
    s += f"\\draw[otNavy,line width=0.9pt,{{Stealth[length=2.2mm]}}-{{Stealth[length=2.2mm]}}] {P(0.5, 0)} -- {P(4.82, 0)};\n"
    s += lab(2.66, 0.08, f"$1$ ua $\\approx {UA_KM}$ millions de km", LN, "south")
    s += lab(0.0, -0.55, "Soleil", LO, "north") + lab(5.0, -0.25, "Terre", LB, "north")
    s += lab(2.5, -1.05, "distance moyenne Terre – Soleil (distances non respectées)", LG, "north")
    return tikz(s)


A4_AFFICHE = ["Uranus", "Vénus", "Pluton", "La ceinture d’astéroïdes"]   # ordre du carnet (pas celui de la réponse)


def releves_inaya():
    rel = {n: (v, u) for n, v, u in D["a4"]}
    lignes = [["élément", "distance relevée"]]
    for n in A4_AFFICHE:
        v, u = rel[n]
        lignes.append([{"La ceinture d’astéroïdes": "ceinture\\\\d’astéroïdes"}.get(n, n),
                       f"${fr(v)}$ ua" if u == "ua" else f"${nb(v)}$ millions de km"])
    s, xs, yb = tab(lignes, [2.5, 3.7], h=0.92)
    s += lab(3.1, yb - 0.15, f"rappel : $1$ ua $\\approx {UA_KM}$ millions de km", LN, "north")
    return tikz(s)


FIGURES["a4_enonce"] = releves_inaya()


def conv(v, u):
    """Distance en millions de km."""
    return v * UA_KM if u == "ua" else v


def conversions():
    ordre = sorted(D["a4"], key=lambda t: conv(t[1], t[2]))
    lignes = [["", "distance\\\\relevée", "en millions\\\\de km"]]
    for nom, v, u in ordre:
        nom_c = {"La ceinture d’astéroïdes": "ceinture\\\\d’astéroïdes"}.get(nom, nom)
        if u == "ua":
            lignes.append([nom_c, f"${fr(v)}$ ua", f"${fr(v)} \\times {UA_KM} = {nb(v * UA_KM)}$"])
        else:
            lignes.append([nom_c, f"${nb(v)}$ millions\\\\de km", f"${nb(v)}$"])
    s, xs, yb = tab(lignes, [2.2, 2.6, 3.0], h=0.9, x0=0.55, verts={(i, 2) for i in range(1, 5)})
    for i in range(1, 5):
        s += num_v(0.2, -0.9 * i - 0.45, i)
    vals = " < ".join(nb(conv(v, u)) for _, v, u in ordre)
    s += lab(4.45, yb - 0.15, f"${vals}$", LV, "north")
    GEOM["a4"] = [t[0] for t in ordre]
    return tikz(s)


FIGURES["a4_corrige"] = conversions()

# ---- a5 : l'affiche de Margot
def affiche():
    s = f"\\filldraw[fill=otOrange!4,draw=otInk!45,line width=0.7pt,rounded corners=3pt] {P(-0.5, -1.0)} rectangle {P(8.1, 1.7)};\n"
    s += corps(_c.systeme(groupes=False, legende=False))
    A = D["a5"]
    lignes = [["planète"] + list(A), ["distance au\\\\Soleil (ua)"] + [f"${fr(v)}$" for v in A.values()]]
    t, xs, yb = tab(lignes, [2.3, 1.55, 1.25, 1.5, 1.5], h=0.75, x0=-0.18, y0=-1.3)
    return tikz(s + t)


FIGURES["a5_enonce"] = affiche()

K5 = 0.7          # 1 ua pour 0,7 cm


def distances_margot():
    A = D["a5"]
    s = f"\\draw[otInk!50,line width=0.5pt] {P(0, 0)} -- {P(9.8 * K5, 0)};\n\\fill[{SOLEIL_C}] {P(0, 0)} circle (0.12);\n"
    s += lab(-0.17, 0.0, "Soleil", LO, "east")
    for n, v in A.items():
        s += f"\\fill[{PL[n]['col']}] {P(v * K5, 0)} circle (0.07);\n"
    s += lab(A["Mercure"] * K5, -0.17, f"Mercure\\\\${fr(A['Mercure'])}$ ua", L, "north")
    for n in ("Terre", "Jupiter", "Saturne"):
        s += lab(A[n] * K5, 0.17, f"{n}\\\\${fr(A[n])}$ ua", L, "south")
    s += lab(3.4, -1.0, "à l’échelle (en haut) ; sur l’affiche,\\\\les distances ne sont pas respectées", LV, "north")
    j, sa, me = A["Jupiter"], A["Saturne"], A["Mercure"]
    s += lab(3.4, -1.95, f"${fr(j)} \\div 1 = {fr(j)}$ : Jupiter, environ $5$ fois plus loin", LV, "north")
    s += lab(3.4, -2.45, f"${fr(sa)} \\times {UA_KM} = {nb(sa * UA_KM)}$ millions de km $> 1$ milliard", LV, "north")
    s += lab(3.4, -2.95, f"${fr(me)} \\times {UA_KM} = {nb(me * UA_KM)}$ millions de km, pas ${nb(me * UA_KM)}$ km", LO, "north")
    return tikz(s)


FIGURES["a5_corrige"] = distances_margot()


# ====================================================================== quiz 2
# ---- b1 : le Soleil se lève à l'est
def bez(t, p0, p1, p2, p3):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


B1 = ((0.6, 0.1), (1.2, 2.9), (4.8, 2.9), (5.4, 0.1))


def lever():
    s = f"\\fill[green!18!otInk!8] {P(-0.3, -0.75)} rectangle {P(6.3, 0.0)};\n"
    pts = " ".join(P(*bez(k / 40, *B1)) for k in range(5, 36))
    s += f"\\draw[otOrange!70!black,dashed,line width=0.7pt,-{{Stealth[length=2.2mm]}}] plot[smooth] coordinates {{{pts}}};\n"
    (xm, ym), (xd, yd), (xs, ys) = bez(0.06, *B1), bez(0.5, *B1), bez(0.94, *B1)
    s += soleil(xm, ym, 0.17) + soleil(xd, yd, 0.17) + soleil(xs, ys, 0.17)
    s += lab(xm - 0.5, ym + 0.05, "matin", L, "east") + lab(xd, yd + 0.45, "midi", L, "south") + lab(xs + 0.5, ys + 0.05, "soir", L, "west")
    s += personnage(3.0, 0.0, 0.85, "otOrange!75") + lab(3.25, 0.4, "Noémie", L, "west")
    s += lab(0.6, -0.12, "est", LN, "north") + lab(3.0, -0.12, "sud", LN, "north") + lab(5.4, -0.12, "ouest", LN, "north")
    return tikz(s)


FIGURES["b1_enonce"] = lever()
FIGURES["b1_corrige"] = tikz(_c.rotation(), lab(0.0, -1.55, "la Terre tourne sur elle-même en $24$ h :\\\\le Soleil semble se lever à l’est\\\\et se coucher à l’ouest", LV, "north"))

# ---- b2 : Soleil, Terre, Lune
def trio():
    s = astre(0.0, 0.0, 0.45, SOLEIL_C) + astre(3.2, 0.0, 0.17, PL["Terre"]["col"]) + lune(3.9, 0.45, 0.08)
    s += lab(0.0, -0.55, "Soleil", LO, "north") + lab(3.2, -0.25, "Terre", LB, "north") + lab(4.02, 0.45, "Lune", L, "west")
    s += lab(2.0, -1.05, "tailles et distances non respectées", LG, "north")
    return tikz(s)


FIGURES["b2_enonce"] = trio()


def orbites_b2():
    R, r = 1.7, 0.42
    s = astre(0.0, 0.0, 0.32, SOLEIL_C) + f"\\draw[otInk!50,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    s += astre(R, 0.0, 0.14, PL["Terre"]["col"]) + f"\\draw[otInk!45,line width=0.5pt,dashed] {P(R, 0)} circle ({r});\n"
    a = math.radians(60)
    s += lune(R + r * math.cos(a), r * math.sin(a), 0.06)
    s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.3mm]}}] {P(1.95 * math.cos(math.radians(15)), 1.95 * math.sin(math.radians(15)))} arc[start angle=15,end angle=50,radius=1.95];\n"
    s += (f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2mm]}}] {P(R + 0.56 * math.cos(math.radians(200)), 0.56 * math.sin(math.radians(200)))} "
          f"arc[start angle=200,end angle=250,radius=0.56];\n")
    s += lab(0.0, -0.42, "Soleil", LO, "north") + lab(2.2, 0.0, "Terre", LB, "west") + lab(2.0, 0.42, "Lune", L, "west")
    s += lab(2.05, 1.45, "la Terre tourne autour\\\\du Soleil : $365$ jours\\\\et $6$ heures environ", LV, "west")
    s += lab(2.3, -1.0, "la Lune tourne autour\\\\de la Terre :\\\\$27$ jours environ", LV, "west")
    s += lab(0.8, -2.0, "tailles et distances non respectées", LG, "north")
    return tikz(s)


FIGURES["b2_corrige"] = orbites_b2()

# ---- b3 : les tours d'Uranus
def orbite_uranus():
    R = 1.5
    a = math.radians(40)
    s = astre(0.0, 0.0, 0.3, SOLEIL_C) + f"\\draw[otInk!50,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    s += astre(R * math.cos(a), R * math.sin(a), 0.13, PL["Uranus"]["col"])
    s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.3mm]}}] {P(1.75 * math.cos(math.radians(50)), 1.75 * math.sin(math.radians(50)))} arc[start angle=50,end angle=85,radius=1.75];\n"
    s += lab(-0.3, 2.0, f"un tour en ${D['b3']['periode']}$ ans", LN, "south")
    s += lab(R * math.cos(a) + 0.22, R * math.sin(a) - 0.02, "Uranus", L, "west") + lab(0.0, -0.4, "Soleil", LO, "north")
    s += lab(0.0, -1.75, "tailles et distances non respectées", LG, "north")
    return tikz(s)


FIGURES["b3_enonce"] = orbite_uranus()

K3 = 1 / 36       # cm par année


def frise_uranus():
    d0, T, an = D["b3"]["decouverte"], D["b3"]["periode"], D["b3"]["annee"]
    ans = [d0 + k * T for k in range(4)]
    X = lambda a_: (a_ - d0) * K3
    s = f"\\draw[otInk!60,line width=0.7pt,-{{Stealth[length=2mm]}}] {P(-0.2, 0)} -- {P(X(ans[-1]) + 0.5, 0)};\n"
    for a_ in ans:
        s += f"\\draw[otNavy,line width=0.8pt] {P(X(a_), -0.1)} -- {P(X(a_), 0.1)};\n" + lab(X(a_), -0.14, f"${a_}$", LN, "north")
    s += f"\\draw[red!70!black,line width=1.0pt] {P(X(an), -0.12)} -- {P(X(an), 0.3)};\n" + lab(X(an), -0.14, f"${an}$", LR, "north")
    for k in range(3):
        xa, xb = X(ans[k]), X(ans[k + 1]) if k < 2 else X(an)
        d = xb - xa
        st = "otGreenDark,line width=0.9pt" if k < 2 else "otOrange!85!black,line width=0.9pt,dashed"
        s += f"\\draw[{st}] {P(xa + 0.04, 0.08)} .. controls {P(xa + 0.3 * d, 0.46)} and {P(xb - 0.3 * d, 0.46)} .. {P(xb - 0.04, 0.08)};\n"
    s += lab((X(ans[0]) + X(ans[1])) / 2, 0.45, "tour n°1", LV, "south") + lab((X(ans[1]) + X(ans[2])) / 2, 0.45, "tour n°2", LV, "south")
    s += lab((X(ans[2]) + X(an)) / 2, 0.45, "tour n°3 :\\\\pas fini", LO, "south")
    s += lab(3.5, -0.75, f"${an} - {d0} = {an - d0}$ ans ; ${an - d0} \\div {T} \\approx {fr(round((an - d0) / T, 1))}$\\\\deux tours complets en ${an}$", LV, "north")
    GEOM["b3"] = ans
    return tikz(s)


FIGURES["b3_corrige"] = frise_uranus()

# ---- b4 : la Lune, une comète, un astéroïde, une étoile filante
def petits_corps():
    s = lune(0.0, 0.45, 0.38) + lab(0.0, -0.15, "la Lune", L, "north")
    s += astre(1.85, 0.45, 0.2, SOLEIL_C) + comete(2.65, 0.45, True, 180.0, 1.0) + lab(2.75, -0.15, "une comète", L, "north")
    s += caillou(5.05, 0.25, 1.3, "otInk!40") + lab(5.05, -0.15, "un astéroïde", L, "north")
    s += f"\\fill[{CIEL}] {P(6.55, 0.0)} rectangle {P(8.15, 1.0)};\n" + etoiles(6.6, 0.05, 8.1, 0.95, 7, 2, exclus=((6.8, 0.2, 8.0, 0.9),))
    s += f"\\draw[white,line width=0.9pt,line cap=round] {P(7.85, 0.82)} -- {P(6.95, 0.3)};\n\\fill[white] {P(6.95, 0.3)} circle (0.035);\n"
    s += lab(7.35, -0.15, "une étoile\\\\filante", L, "north")
    return tikz(s)


FIGURES["b4_enonce"] = petits_corps()
FIGURES["b4_corrige"] = tikz(tab([["objet", "description"], ["la Lune", "satellite naturel de la Terre,\\\\un tour en $27$ jours environ"],
                                  ["une comète", "glace et poussières ;\\\\queue près du Soleil"],
                                  ["un astéroïde", "petit corps rocheux,\\\\entre Mars et Jupiter"],
                                  ["une étoile\\\\filante", "poussière qui brûle\\\\en traversant l’air"]], [2.3, 4.7], h=0.95,
                                 verts={(i, 1) for i in range(1, 5)})[0])

# ---- b5 : Vénus dans le ciel du soir
def ciel_venus():
    s = f"\\shade[top color={CIEL},bottom color=orange!45!otNavy!40] {P(0, 0)} rectangle {P(6.0, 3.0)};\n"
    s += etoiles(2.6, 1.9, 5.9, 2.95, 9, 7)
    s += f"\\fill[{SOL_NUIT}] {P(0, 0)} -- {P(0, 0.55)} .. controls {P(2.0, 0.7)} and {P(4.0, 0.45)} .. {P(6.0, 0.62)} -- {P(6.0, 0)} -- cycle;\n"
    s += f"\\fill[white,opacity=0.4] {P(1.5, 1.25)} circle (0.15);\n\\fill[white] {P(1.5, 1.25)} circle (0.07);\n"
    s += lab(1.7, 1.25, "Vénus", LW, "west")
    s += personnage(4.3, 0.52, 0.95, "otNavy!60") + lab(4.3, 0.27, "Romane", LW, "center")
    return tikz(s)


FIGURES["b5_enonce"] = ciel_venus()
FIGURES["b5_corrige"] = tikz(tab([["phrase du cahier", "juste ou fausse ?"],
                                  ["« le Soleil tourne\\\\autour de la Terre »", "fausse : c’est la Terre\\\\qui tourne"],
                                  ["« $24$ h sur elle-même,\\\\$365$ jours autour du Soleil »", "juste"],
                                  ["« Vénus produit\\\\sa lumière »", "fausse : elle renvoie\\\\celle du Soleil"],
                                  [f"« ${D['b5']}$ ua $\\approx {D['b5'] * UA_KM}$\\\\millions de km »", f"juste : ${D['b5']} \\times {UA_KM} = {D['b5'] * UA_KM}$"],
                                  ["« un schéma montre\\\\les vraies distances »", "fausse : distances\\\\non respectées"]],
                                 [4.7, 4.3], h=0.95, verts={(2, 1), (4, 1)}, oranges={(1, 1), (3, 1), (5, 1)})[0])


# ====================================================================== épreuve
XD = D["x"]


def voyage():
    s = soleil_bord(0.2, 1.4, 0.9) + astre(1.3, 0.0, 0.12, PL["Terre"]["col"]) + jupiter(3.6, 0.0, 0.42)
    s += astre(4.15, -0.4, 0.06, LUNE_C) + astre(6.95, 0.0, 0.36, PL["Saturne"]["col"], anneau=True)
    s += (f"\\draw[otNavy!70,dashed,line width=0.8pt,-{{Stealth[length=2.2mm]}}] {P(1.4, 0.13)} .. controls {P(2.3, 0.95)} and {P(3.0, 0.98)} .. "
          f"{P(3.6, 0.85)} .. controls {P(4.5, 0.62)} and {P(5.9, 0.85)} .. {P(6.6, 0.42)};\n")
    s += sonde(5.15, 1.05, 0.8) + lab(5.15, 1.3, "sonde Hirondelle", LN, "south")
    s += lab(0.0, -1.0, "Soleil", LO, "north") + lab(1.3, -0.2, "Terre", LB, "north") + lab(3.6, -0.5, "Jupiter", L, "north")
    s += lab(4.27, -0.4, "Ganymède", L, "west") + lab(6.95, -0.45, "Saturne", L, "north")
    s += lab(3.85, -1.15, "tailles et distances non respectées", LG, "north")
    return tikz(s)


FIGURES["x_contexte"] = voyage()


def gazeuse():
    s = astre(0.0, 0.0, 0.45, PL["Mars"]["col"]) + astre(3.6, 0.0, 0.8, PL["Saturne"]["col"], anneau=True)
    s += lab(0.0, -0.6, "Mars : rocheuse,\\\\un sol solide", L, "north")
    s += lab(3.6, -0.95, "Saturne : gazeuse,\\\\pas de sol où se poser", LV, "north")
    s += sonde(2.0, 0.95, 0.8)
    return tikz(s)


FIGURES["x1_corrige"] = gazeuse()

KM_CM_X2 = 35000


def terres_alignees():
    rs, rt = XD["saturne_d"] / KM_CM_X2 / 2, XD["terre_d"] / KM_CM_X2 / 2
    s = astre(0.0, 0.0, rs, PL["Saturne"]["col"])
    n, x = 0, -rs + rt
    while x + rt <= rs + 0.05:
        s += astre(x, 0.0, rt, PL["Terre"]["col"])
        n += 1
        x += 2 * rt
    GEOM["x2"] = n
    s += lab(0.0, rs + 0.1, "Saturne (sans ses anneaux)", L, "south")
    s += lab(0.0, -rs - 0.1, f"${nb(XD['saturne_d'])} \\div {nb(XD['terre_d'])} \\approx {n}$ :\\\\environ ${n}$ Terres le long du diamètre", LV, "north")
    s += lab(0.0, -rs - 1.0, "Saturne et Terres à la même échelle", LG, "north")
    return tikz(s)


FIGURES["x2_corrige"] = terres_alignees()

K_X3 = 0.65       # 1 ua pour 0,65 cm


def axe_ua():
    ua = round(XD["saturne_km"] / UA_KM, 1)
    GEOM["x3"] = ua
    s = f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] {P(0, 0)} -- {P(10.3 * K_X3, 0)};\n"
    for k in range(10):
        s += f"\\draw[otInk!60,line width=0.5pt] {P(k * K_X3, -0.08)} -- {P(k * K_X3, 0.08)};\n" + lab(k * K_X3, -0.12, f"${k}$", L, "north")
    s += lab(10.3 * K_X3 + 0.05, 0.0, "ua", L, "west")
    s += astre(0.0, 0.0, 0.14, SOLEIL_C) + astre(K_X3, 0.0, 0.08, PL["Terre"]["col"]) + astre(ua * K_X3, 0.0, 0.13, PL["Saturne"]["col"], anneau=True)
    s += lab(-0.2, 0.0, "Soleil", LO, "east") + lab(K_X3, 0.2, "Terre", LB, "south") + lab(ua * K_X3, 0.25, "Saturne", L, "south")
    s += lab(3.3, -0.65, f"${nb(XD['saturne_km'])} \\div {UA_KM} \\approx {fr(ua)}$ : Saturne est à environ ${fr(ua)}$ ua", LV, "north")
    s += lab(3.3, -1.15, f"multiplier donnerait ${nb(XD['saturne_km'])} \\times {UA_KM} = {nb(XD['saturne_km'] * UA_KM)}$ : absurde", LO, "north")
    return tikz(s)


FIGURES["x3_corrige"] = axe_ua()

K_X4 = 0.6
POS4 = {"Vénus": PL["Vénus"]["ua"], "Terre": 1.0, "Mars": PL["Mars"]["ua"], "Jupiter": PL["Jupiter"]["ua"], "Saturne": PL["Saturne"]["ua"]}
CEINTURE = (2.2, 3.3)


def trajet():
    X = lambda u: u * K_X4
    s = f"\\draw[otInk!50,line width=0.5pt] {P(0, 0)} -- {P(X(10.0), 0)};\n\\fill[{SOLEIL_C}] {P(0, 0)} circle (0.12);\n"
    s += points(X(CEINTURE[0]), -0.1, X(CEINTURE[1]), 0.1, 16, 5, "otInk!55", 0.025)
    for n, u in POS4.items():
        s += f"\\fill[{PL[n]['col']}] {P(X(u), 0)} circle ({0.09 if n in ('Jupiter', 'Saturne') else 0.06});\n"
    s += lab(-0.17, 0.0, "Soleil", LO, "east")
    s += rep(X(POS4["Vénus"]), -0.07, 0.8, -0.85, "Vénus", "north", LO)
    s += lab(X(1.0), 0.17, "Terre", LB, "south")
    s += rep(X(POS4["Mars"]), -0.07, 1.45, -0.38, "Mars", "north")
    s += rep(X(sum(CEINTURE) / 2), 0.1, 2.0, 0.6, "ceinture d’astéroïdes", "south west")
    s += lab(X(POS4["Jupiter"]), -0.17, f"Jupiter\\\\${fr(POS4['Jupiter'])}$ ua", L, "north")
    s += lab(X(POS4["Saturne"]), -0.17, f"Saturne\\\\${fr(POS4['Saturne'])}$ ua", L, "north")
    s += f"\\draw[otInk!45,dotted,line width=0.6pt] {P(X(1.0), 0.55)} -- {P(X(1.0), 1.25)};\n\\draw[otInk!45,dotted,line width=0.6pt] {P(X(POS4['Saturne']), 0.15)} -- {P(X(POS4['Saturne']), 1.25)};\n"
    s += f"\\draw[otGreenDark,line width=1.0pt,-{{Stealth[length=2.3mm]}}] {P(X(1.0), 1.25)} -- {P(X(POS4['Saturne']), 1.25)};\n"
    s += lab(X(5.25), 1.32, "trajet d’Hirondelle", LV, "south")
    km = XD["saturne_km"] - UA_KM
    s += lab(2.9, -1.35, f"au moins ${nb(XD['saturne_km'])} - {UA_KM} = {nb(km)}$ millions de km :\\\\plus d’un milliard de km", LV, "north")
    s += lab(2.9, -2.25, "Vénus reste derrière ; Uranus et\\\\Neptune sont plus loin que Saturne", LO, "north")
    GEOM["x4"] = km
    return tikz(s)


FIGURES["x4_corrige"] = trajet()


def annees():
    s = corps(tikz(_c.orbite(1.3)))
    s += lab(2.3, 0.75, f"révolution : $1$ tour par an\\\\${XD['ans']}$ ans : ${XD['ans']}$ tours autour du Soleil", LV, "west")
    s += lab(2.3, -0.65, f"rotation : $1$ tour par jour\\\\${XD['ans']} \\times 365 = {nb(XD['ans'] * 365)}$ tours sur elle-même", LV, "west")
    return tikz(s)


FIGURES["x5_corrige"] = annees()

EA, EB = 3.0, 1.4
EC = math.sqrt(EA ** 2 - EB ** 2)


def comete_orbite():
    xs_ = -EC
    s = f"\\draw[otInk!45,line width=0.6pt,dashed] (0,0) ellipse ({EA} and {EB});\n" + astre(xs_, 0.0, 0.18, SOLEIL_C)
    s += lab(xs_ + 0.26, 0.0, "Soleil", LO, "west")
    s += comete(EA, 0.0, False) + lab(EA + 0.2, 0.0, "loin du Soleil :\\\\pas de queue", L, "west")
    angs = []
    for t in (150, 210):
        x, y = EA * math.cos(math.radians(t)), EB * math.sin(math.radians(t))
        ang = math.degrees(math.atan2(0 - y, xs_ - x))
        angs.append(ang)
        s += comete(x, y, True, ang, 1.0)
    s += lab(-1.9, 2.0, "près du Soleil, la glace devient gaz :\\\\la queue se forme, à l’opposé du Soleil", LV, "west")
    s += lab(-1.9, -2.0, "la queue est toujours à l’opposé du Soleil", LV, "west")
    GEOM["x6"] = angs
    return tikz(s)


FIGURES["x6_corrige"] = comete_orbite()
FIGURES["x7_corrige"] = tikz(tab([["phrase fausse", "correction"], ["« Saturne produit\\\\sa propre lumière »", "elle renvoie la lumière\\\\du Soleil"],
                                  [f"« ${nb(XD['saturne_km'])}$ km\\\\du Soleil »", f"${nb(XD['saturne_km'])}$ millions de km"],
                                  ["« jour et nuit : la\\\\révolution de la Terre »", "sa rotation, en $24$ h"],
                                  ["« les vraies distances\\\\sur notre dessin »", "tailles et distances\\\\non respectées"]], [3.9, 4.2], h=0.95,
                                 verts={(i, 1) for i in range(1, 5)})[0])


def ganymede():
    R = 1.2
    s = jupiter(0.0, 0.0, 0.55) + f"\\draw[otInk!50,line width=0.6pt,dashed] (0,0) circle ({R});\n"
    a = math.radians(30)
    s += astre(R * math.cos(a), R * math.sin(a), 0.07, LUNE_C)
    s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.3mm]}}] {P(1.4 * math.cos(math.radians(60)), 1.4 * math.sin(math.radians(60)))} arc[start angle=60,end angle=100,radius=1.4];\n"
    s += lab(0.0, -0.65, "Jupiter", L, "north") + lab(1.17, 0.72, "Ganymède", L, "west")
    k = 5000
    rg, rm = XD["ganymede_d"] / k / 2, XD["mercure_d"] / k / 2
    GEOM["x8"] = (rg, rm)
    s += astre(3.9, -0.1, rg, LUNE_C) + astre(5.65, -0.1, rm, PL["Mercure"]["col"])
    s += lab(4.78, 0.55, "même échelle", LG, "south")
    s += lab(3.9, -0.1 - rg - 0.1, f"Ganymède\\\\${nb(XD['ganymede_d'])}$ km", L, "north")
    s += lab(5.65, -0.1 - rg - 0.1, f"Mercure\\\\${nb(XD['mercure_d'])}$ km", L, "north")
    s += lab(2.8, -1.75, "plus gros que Mercure, mais il tourne\\\\autour de Jupiter : c’est un satellite,\\\\pas une planète", LV, "north")
    return tikz(s)


FIGURES["x8_corrige"] = ganymede()
