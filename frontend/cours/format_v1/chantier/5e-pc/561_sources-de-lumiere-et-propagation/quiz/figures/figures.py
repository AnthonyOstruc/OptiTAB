# -*- coding: utf-8 -*-
r"""Figures du quiz « Sources de lumière et propagation » (physique-chimie 5e, notion 561).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : lampe, œil, Soleil, Lune, Terre, laser, silhouette, rayons fléchés.
Rigueur : rayons rectilignes tracés à la règle avec leur flèche, toujours de la source vers l'objet puis vers l'œil ;
tache de lumière et visibilité calculées par alignement (droites, intersections avec les obstacles) ; faisceau du
vidéoprojecteur divergent (rayons issus de l'objectif jusqu'aux bords de l'image) ; rayons du Soleil presque
parallèles à l'arrivée sur la Terre ; translucide = lumière diffusée, opaque = lumière arrêtée.
Énoncés et contexte sans vert et sans la réponse ; vert foncé = réponses ; orange = rayons de lumière.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig561_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + "\n\\usetikzlibrary{decorations.pathmorphing}\n"
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LW = "leg,text=white"
LG, LN, L = "legG", "legN", "leg"
tikz, lab, soleil, lampe_, oeil, rayon = _c.tikz, _c.lab, _c.soleil, _c.lampe_, _c.oeil, _c.rayon
lune, terre, astre, personnage, laser, livre = _c.lune, _c.terre, _c.astre, _c.personnage, _c.laser, _c.livre


def rep(xa, ya, xt, yt, txt, st="leg", anc="west"):
    return _c.rep(xa, ya, xt, yt, txt, anc, st)


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def notes(x, y, lignes, dy=0.48, ancre="north west"):
    return "".join(lab(x, y - k * dy, t, st, ancre) for k, (t, st) in enumerate(lignes))


def pastille(x, y, n):
    return f"\\node[num] at {P(x, y)} {{{n}}};\n"


def cadre_vert(x0, y0, x1, y1):
    return f"\\draw[{VD},line width=1.1pt,rounded corners=4pt] {P(x0, y0)} rectangle {P(x1, y1)};\n"


def vers(p, q, d):
    """Point à la distance d de p, en direction de q."""
    n = math.dist(p, q)
    return (p[0] + (q[0] - p[0]) * d / n, p[1] + (q[1] - p[1]) * d / n)


def ray(p, q, d0=0.0, d1=0.0):
    """Rayon de p vers q, raccourci de d0 au départ et de d1 à l'arrivée."""
    return rayon(vers(p, q, d0), vers(q, p, d1))


# Données relues par verif_quiz.py
D = {
    "a4": {"lampe": (0, 7), "trou": (4, 5), "mur": 10, "l": 10, "h": 8},          # en carreaux
    "x": {"feu": (3.0, 4.0), "r_feu": 0.3, "car": (5.6, 8.8, 2.6, 5.0), "tente": (0.6, 2.6, 0.8, 2.0),
          "campeurs": {"Nina": (10.5, 4.8), "Bilal": (9.0, 7.4), "Côme": (1.2, 6.8), "Lisa": (10.8, 2.0)}, "l": 13, "h": 8},
}


# ====================================================================== petits dessins
def guirlande(x0, x1, y, allumee=True, n=5):
    xm, demi = (x0 + x1) / 2, (x1 - x0) / 2
    f = lambda x: y - 0.35 * (1 - ((x - xm) / demi) ** 2)     # noqa: E731
    s = f"\\draw[otInk!70,line width=0.7pt] {P(x0, y)} .. controls {P(x0 + demi * 0.6, y - 0.47)} and {P(x1 - demi * 0.6, y - 0.47)} .. {P(x1, y)};\n"
    for k in range(n):
        x = x0 + (k + 0.5) * (x1 - x0) / n
        yy = f(x) - 0.04
        if allumee:
            for a in (-90, -30, -150):
                r_ = math.radians(a)
                s += f"\\draw[otOrange!85!black,line width=0.5pt] {P(x + 0.13 * math.cos(r_), yy - 0.08 + 0.13 * math.sin(r_))} -- {P(x + 0.21 * math.cos(r_), yy - 0.08 + 0.21 * math.sin(r_))};\n"
        s += f"\\filldraw[fill={'yellow!75' if allumee else 'white'},draw=otInk!70,line width=0.5pt] {P(x, yy - 0.08)} circle (0.08);\n"
    return s


def miroir(x0, y0, x1, y1):
    return (f"\\filldraw[fill=cyan!8,draw=brown!55!black,line width=1.6pt] {P(x0, y0)} rectangle {P(x1, y1)};\n"
            f"\\draw[white,line width=1.2pt] {P(x0 + 0.15, y1 - 0.45)} -- {P(x0 + 0.45, y1 - 0.15)} {P(x0 + 0.15, y1 - 0.8)} -- {P(x0 + 0.62, y1 - 0.33)};\n")


def vase(x, y):
    return (f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] {P(x - 0.2, y)} -- {P(x - 0.28, y + 0.3)} .. controls {P(x - 0.36, y + 0.7)} and "
            f"{P(x - 0.14, y + 0.82)} .. {P(x - 0.12, y + 1.05)} -- {P(x + 0.12, y + 1.05)} .. controls {P(x + 0.14, y + 0.82)} and {P(x + 0.36, y + 0.7)} .. "
            f"{P(x + 0.28, y + 0.3)} -- {P(x + 0.2, y)} -- cycle;\n")


def horloge(x, y, r=0.42):
    s = f"\\filldraw[fill=white,draw=otInk!80,line width=1.1pt] {P(x, y)} circle ({r});\n"
    for k in range(12):
        a = math.radians(30 * k)
        s += f"\\draw[otInk!70,line width=0.5pt] {P(x + 0.78 * r * math.cos(a), y + 0.78 * r * math.sin(a))} -- {P(x + 0.92 * r * math.cos(a), y + 0.92 * r * math.sin(a))};\n"
    return s + (f"\\draw[otInk!85,line width=0.9pt] {P(x, y)} -- {P(x, y + 0.62 * r)};\n"
                f"\\draw[otInk!85,line width=0.9pt] {P(x, y)} -- {P(x + 0.45 * r, y - 0.2 * r)};\n")


def feu(x, y, k=1.0):
    s = (f"\\draw[brown!60!black,line width={3.2 * k:.1f}pt,line cap=round] {P(x - 0.38 * k, y)} -- {P(x + 0.38 * k, y + 0.14 * k)};\n"
         f"\\draw[brown!50!black,line width={3.2 * k:.1f}pt,line cap=round] {P(x - 0.38 * k, y + 0.14 * k)} -- {P(x + 0.38 * k, y)};\n")
    for sc, col, dr in ((1.0, "orange!75", "otOrange!80!black"), (0.55, "yellow!70", "orange!80")):
        b = y + 0.1 * k
        s += (f"\\filldraw[fill={col},draw={dr},line width=0.5pt] {P(x - 0.26 * k * sc, b)} .. controls {P(x - 0.32 * k * sc, b + 0.38 * k * sc)} and "
              f"{P(x - 0.06 * k * sc, b + 0.5 * k * sc)} .. {P(x, b + 0.82 * k * sc)} .. controls {P(x + 0.06 * k * sc, b + 0.5 * k * sc)} and "
              f"{P(x + 0.32 * k * sc, b + 0.38 * k * sc)} .. {P(x + 0.26 * k * sc, b)} -- cycle;\n")
    return s


def tente(x, y, w=1.7, h=1.2, fill="orange!30!otInk!12", lampe=False):
    s = f"\\filldraw[fill={fill},draw=otInk!70,line width=0.8pt] {P(x - w / 2, y)} -- {P(x, y + h)} -- {P(x + w / 2, y)} -- cycle;\n"
    if lampe:
        s += lampe_(x, y + 0.45, True, 0.13)
    return s


PAN_W = 0.75     # demi-largeur du panneau


def pancarte(x, y, txt="Accueil"):
    return (f"\\draw[brown!60!black,line width=2pt] {P(x, y)} -- {P(x, y + 0.95)};\n"
            f"\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] {P(x - PAN_W, y + 0.95)} rectangle {P(x + PAN_W, y + 1.55)};\n"
            + lab(x, y + 1.25, txt, "legP", "center"))


def etoile(x, y, r=0.16, rayons=False):
    pts = " -- ".join(P(x + (r if k % 2 == 0 else 0.42 * r) * math.cos(math.radians(90 + 36 * k)),
                        y + (r if k % 2 == 0 else 0.42 * r) * math.sin(math.radians(90 + 36 * k))) for k in range(10))
    s = f"\\filldraw[fill=yellow!70,draw=otOrange!85!black,line width=0.5pt] {pts} -- cycle;\n"
    if rayons:
        for k in range(8):
            a = math.radians(22.5 + 45 * k)
            s += f"\\draw[otOrange!85!black,line width=0.6pt] {P(x + 1.35 * r * math.cos(a), y + 1.35 * r * math.sin(a))} -- {P(x + 2.0 * r * math.cos(a), y + 2.0 * r * math.sin(a))};\n"
    return s


def frontale(x, y, h=1.6, sens=1, allumee=True):
    """Campeur (pieds en (x, y)) portant une lampe frontale ; renvoie (code, position de la lampe)."""
    s = personnage(x, y, h, "otNavy!60", sens)
    lx, ly = x + sens * 0.1 * h, y + 0.93 * h
    s += f"\\filldraw[fill={'yellow!75' if allumee else 'white'},draw=otInk!75,line width=0.5pt] {P(lx, ly)} circle (0.055);\n"
    return s, (lx + sens * 0.05, ly)


def tete(x, y, h):
    return (x, y + 0.905 * h)


# ====================================================================== quiz 1 : sources, voir, ligne droite
def salon(corr):
    s = guirlande(-0.3, 2.1, 2.3) + lab(0.9, 1.45, "guirlande\\\\allumée", L, "north")
    s += miroir(2.75, 0.85, 3.55, 2.35) + lab(3.15, 0.72, "miroir", L, "north")
    s += f"\\draw[otInk!70,line width=0.9pt] (4.2,0) -- (7.1,0);\n" + vase(4.95, 0.0) + lampe_(6.4, 0.5, False, 0.24)
    s += lab(4.95, -0.12, "vase\\\\blanc", L, "north") + lab(6.4, -0.12, "lampe\\\\éteinte", L, "north")
    if corr:
        s += cadre_vert(-0.5, 0.42, 2.3, 2.55) + lab(0.9, 2.65, "source primaire :\\\\elle produit sa lumière", LV, "south")
        s += notes(2.6, -1.0, [("miroir, vase, lampe éteinte :", LN), ("ils renvoient seulement", LN), ("la lumière qu’ils reçoivent", LN)], dy=0.44)
    return tikz(s)


FIGURES["a1_enonce"] = salon(False)
FIGURES["a1_corrige"] = salon(True)

ETOILES = [(0.4, 2.6), (1.5, 3.1), (2.3, 2.3), (3.9, 3.2), (5.6, 2.7), (6.2, 3.3), (0.9, 1.7), (4.6, 2.2)]


def ciel_jupiter():
    s = "\\fill[otNavy!85!black] (-0.3,0.6) rectangle (6.7,3.6);\n\\fill[green!25!otInk!35] (-0.3,0) rectangle (6.7,0.6);\n"
    for x, y in ETOILES:
        s += f"\\fill[yellow!35] {P(x, y)} circle (0.035);\n"
    s += f"\\fill[yellow!60] (3.3,2.75) circle (0.085);\n" + "\\draw[yellow!55,line width=0.5pt] (3.3,2.86) -- (3.3,3.75);\n" + lab(3.3, 3.82, "Jupiter", L, "south")
    s += personnage(1.2, 0.3, 1.3, "otOrange!75", 1) + lab(1.2, -0.05, "Ilan", L, "north")
    return tikz(s)


FIGURES["a2_enonce"] = ciel_jupiter()


def chaine_astres(nom, fill, draw, r_o, legende):
    """Soleil → astre diffusant → Terre (tailles et distances non respectées)."""
    S, O, T = (0.0, 0.0), (4.6, 1.35), (4.8, -1.15)
    s = soleil(S[0], S[1], 0.45) + astre(O[0], O[1], r_o, fill, draw) + terre(T[0], T[1], 0.32)
    s += ray(S, O, 0.78, r_o + 0.05) + ray(O, T, r_o + 0.05, 0.4)
    s += lab(S[0], -0.85, "Soleil", L, "north") + lab(O[0] + r_o + 0.12, O[1], nom, L, "west") + lab(T[0] + 0.45, T[1], "Terre", L, "west")
    s += lab(2.2, -1.75, "(tailles et distances non respectées)", LG, "north")
    s += notes(-0.75, 2.55, legende, dy=0.44)
    return tikz(s)


FIGURES["a2_corrige"] = chaine_astres("Jupiter", "orange!30", "brown!60!black", 0.28,
                                      [("Jupiter ne produit pas de lumière :", LV), ("elle renvoie celle du Soleil", LV)])


def cuisine(corr):
    s = "\\draw[otInk!75,line width=0.9pt] (0,0) rectangle (6.2,3.2);\n" + _c.lampe_suspendue(1.2, 3.2, True)
    s += horloge(3.4, 1.55)
    s += personnage(5.4, 0.0, 2.0, "otNavy!60", -1)
    s += lab(1.2, 1.75, "plafonnier", L, "north") + lab(3.4, 0.98, "horloge", L, "north") + lab(5.4, -0.12, "Zoé", L, "north")
    if corr:
        L1, H1 = (1.2, 2.4), (3.4, 1.55)
        Z = tete(5.4, 0.0, 2.0)
        s += ray(L1, H1, 0.3, 0.48) + ray(H1, Z, 0.48, 0.22)
        s += pastille(0.55, 2.4, 1) + pastille(2.3, 2.35, 2) + pastille(3.4, 2.25, 3) + pastille(4.85, 2.3, 4)
        s += lab(3.1, -0.65, "plafonnier $\\to$ horloge $\\to$ œil de Zoé", LV, "north")
    return tikz(s)


FIGURES["a3_enonce"] = cuisine(False)
FIGURES["a3_corrige"] = cuisine(True)


def grille_trou(corr):
    c = 0.5
    a = D["a4"]
    (lx, ly), (tx, ty), xm = a["lampe"], a["trou"], a["mur"]
    yt = ly + (ty - ly) * (xm - lx) / (tx - lx)           # tache sur le mur (alignement lampe-trou)
    s = f"\\draw[otRule,line width=0.35pt] (0,0) grid[step={c}] ({a['l'] * c},{a['h'] * c});\n"
    s += f"\\draw[brown!55!black,line width=2.6pt] ({tx * c},0) -- ({tx * c},{(ty - 0.2) * c}) ({tx * c},{(ty + 0.2) * c}) -- ({tx * c},{a['h'] * c});\n"
    s += f"\\draw[otInk!75,line width=2.2pt] ({xm * c},0) -- ({xm * c},{a['h'] * c});\n"
    if corr:
        s += rayon((lx * c + 0.1, (ly - 0.1 * (ly - ty) / (tx - lx) / c) * c), (xm * c, yt * c))
        for y_ in (ly + 0.5, ly - 4.0):
            yy = ly + (y_ - ly)
            s += f"\\draw[otOrange!90!black,line width=0.8pt] {P(lx * c + 0.1, (ly + (yy - ly) * 0.1 / (tx * c)) * c)} -- {P(tx * c - 0.05, yy * c)};\n"
        s += f"\\fill[yellow!80!orange] {P(xm * c - 0.06, yt * c)} circle (0.08);\n"
        s += _c_cote(xm * c + 0.3, 0, yt * c, f"${yt:g}$ carreaux")
    s += f"\\filldraw[fill=yellow!70,draw=otOrange!85!black,line width=0.6pt] {P(lx * c, ly * c)} circle (0.1);\n"
    s += lab(-0.15, ly * c, "lampe", L, "east")
    s += f"\\draw[rappel] {P(tx * c, 1.0)} -- {P(1.6, -0.3)};\n" + lab(1.6, -0.32, "carton percé\\\\d’un petit trou", L, "north")
    s += lab(xm * c, -0.12, "mur", L, "north")
    return tikz(s), yt


def _c_cote(x, y0, y1, txt):
    return (f"\\draw[{VD},line width=0.7pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {P(x, y0)} -- {P(x, y1)};\n"
            + lab(x + 0.08, (y0 + y1) / 2, txt, LV, "west"))


FIGURES["a4_enonce"] = grille_trou(False)[0]
FIGURES["a4_corrige"], A4_TACHE = grille_trou(True)


def aquarium_scene(corr):
    y = 1.0
    s = laser(0.9, y) + lab(0.45, y - 0.3, "laser", L, "north")
    s += f"\\fill[cyan!14] (2.3,0.25) rectangle (4.1,1.7);\n\\draw[cyan!55!black,line width=1.0pt] (2.3,1.95) -- (2.3,0.25) -- (4.1,0.25) -- (4.1,1.95);\n"
    s += f"\\draw[cyan!55!black,line width=0.5pt] (2.3,1.7) -- (4.1,1.7);\n" + lab(3.2, 0.13, "aquarium rempli\\\\d’eau claire", L, "north")
    s += f"\\fill[otInk!15] (6.2,-0.2) rectangle (6.4,2.3);\n\\fill[red!80] (6.2,{y}) circle (0.07);\n" + lab(6.3, 2.35, "mur", L, "south")
    if corr:
        s += rayon((1.0, y), (6.15, y))
        s += lab(3.2, 2.35, "ligne droite dans l’air,\\\\le verre et l’eau", LV, "south")
        s += rep(6.15, y - 0.05, 5.75, -0.75, "point rouge dans le\\\\prolongement du laser", LV, "north")
    return tikz(s)


FIGURES["a5_enonce"] = aquarium_scene(False)
FIGURES["a5_corrige"] = aquarium_scene(True)


# ====================================================================== quiz 2 : rayons, faisceaux, matériaux, pièges
def projecteur(corr):
    s = "\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.7pt,rounded corners=2pt] (-0.7,0.75) rectangle (0.35,1.3);\n"
    s += "\\filldraw[fill=cyan!20,draw=otInk!75,line width=0.6pt] (0.42,1.02) circle (0.08);\n"
    s += "\\draw[otInk!75,line width=2.2pt] (6.0,-0.6) -- (6.0,2.8);\n\\fill[yellow!45] (5.9,-0.25) rectangle (5.98,2.3);\n"
    s += lab(-0.17, 0.62, "vidéoprojecteur", L, "north") + lab(6.0, 2.85, "tableau", L, "south")
    s += rep(5.92, 0.3, 4.9, -0.55, "image projetée", L, "north")
    if corr:
        O = (0.5, 1.02)
        for y_ in (2.3, 1.02, -0.25):
            s += rayon(O, (5.9, y_))
        s += lab(2.6, 2.4, "faisceau divergent :\\\\les rayons s’écartent", LV, "south")
    return tikz(s)


FIGURES["b1_enonce"] = projecteur(False)
FIGURES["b1_corrige"] = projecteur(True)


def soleil_terre(corr):
    S, T, rT = (0.0, 0.0), (6.3, 0.0), 0.2
    s = soleil(S[0], S[1], 0.45) + terre(T[0], T[1], rT)
    s += lab(0.0, -0.85, "Soleil", L, "north") + lab(T[0], -0.3, "Terre\\\\(la cour du collège)", L, "north")
    s += lab(3.4, -1.3, "(tailles et distances non respectées)", LG, "north")
    if corr:
        for a in (45, 90, 135, 225, 315):
            r_ = math.radians(a)
            s += rayon((0.78 * math.cos(r_), 0.78 * math.sin(r_)), (1.4 * math.cos(r_), 1.4 * math.sin(r_)))
        s += ray(S, (T[0] - rT - 0.02, 0.0), 0.78, 0.0)
        s += "\\draw[cadre] (3.9,1.0) rectangle (6.7,2.75);\n" + "\\draw[otInk!60,line width=0.8pt] (4.1,1.25) -- (6.5,1.25);\n"
        for x_ in (4.5, 5.25, 6.0):
            s += rayon((x_ - 0.45, 2.45), (x_, 1.28))
        s += lab(5.3, 2.8, "sur la cour : rayons\\\\presque parallèles", LV, "south")
    return tikz(s)


FIGURES["b2_enonce"] = soleil_terre(False)
FIGURES["b2_corrige"] = soleil_terre(True)


def abat_jour(corr):
    s = "\\draw[otInk!70,line width=1.6pt] (0,0) -- (0,1.15);\n\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (-0.55,-0.12) rectangle (0.55,0.0);\n"
    s += lampe_(0, 1.5, True, 0.2)
    if corr:
        s += "\\filldraw[fill=otInk!10,fill opacity=0.85,draw=otInk!70,line width=0.8pt] (-0.55,2.3) -- (0.55,2.3) -- (0.95,0.95) -- (-0.95,0.95) -- cycle;\n"
        for (x0, y0), a in (((-0.85, 1.4), 180), ((-0.85, 1.4), 215), ((-0.85, 1.4), 145), ((0.85, 1.4), 0), ((0.85, 1.4), 35), ((0.85, 1.4), -35)):
            r_ = math.radians(a)
            s += f"\\draw[diffus] {P(x0, y0)} -- {P(x0 + 0.6 * math.cos(r_), y0 + 0.6 * math.sin(r_))};\n"
        s += lab(0, 2.45, "papier sulfurisé, translucide : la lumière passe,\\\\mais on ne voit pas l’ampoule nettement", LV, "south")
    else:
        s += "\\draw[otInk!70,line width=0.8pt,dash pattern=on 3pt off 2pt] (-0.55,2.3) -- (0.55,2.3) -- (0.95,0.95) -- (-0.95,0.95) -- cycle;\n"
        s += rep(0.75, 1.7, 1.5, 2.1, "abat-jour :\\\\quel matériau ?", L, "west")
    return tikz(s)


FIGURES["b3_enonce"] = abat_jour(False)
FIGURES["b3_corrige"] = abat_jour(True)


def feuilles(corr):
    s = ""
    for k, (nom, ep) in enumerate((("une feuille", 0.05), ("une pile épaisse de feuilles", 0.55))):
        y0 = -2.6 * k
        s += lampe_(0.3, y0 + 1.0, True, 0.22) + f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] ({2.0:.2f},{y0 + 0.2:.2f}) rectangle ({2.0 + ep:.2f},{y0 + 1.8:.2f});\n"
        s += oeil(4.2, y0 + 1.0) + lab(2.0 + ep / 2, y0 + 0.08, nom, L, "north")
        if corr:
            for dy in (-0.4, 0.0, 0.4):
                s += rayon((0.6, y0 + 1.0 + dy * 0.3), (1.98, y0 + 1.0 + dy * 1.5))
            if ep < 0.1:
                for a in (-35, 0, 35):
                    r_ = math.radians(a)
                    s += f"\\draw[diffus] {P(2.1, y0 + 1.0)} -- {P(2.1 + 0.6 * math.cos(r_), y0 + 1.0 + 0.6 * math.sin(r_))};\n"
                s += lab(4.65, y0 + 1.0, "lueur floue :\\\\translucide", LV, "west")
            else:
                s += lab(4.65, y0 + 1.0, "plus rien :\\\\opaque, même blanche", LV, "west")
    return tikz(s)


FIGURES["b4_enonce"] = feuilles(False)
FIGURES["b4_corrige"] = feuilles(True)


def malo():
    s = lune(0.3, 1.0, 0.36)
    for k in range(8):
        a = math.radians(45 * k)
        s += f"\\draw[otOrange!85!black,line width=0.7pt] {P(0.3 + 0.46 * math.cos(a), 1.0 + 0.46 * math.sin(a))} -- {P(0.3 + 0.64 * math.cos(a), 1.0 + 0.64 * math.sin(a))};\n"
    s += ("\\draw[otInk!85,line width=0.9pt,decorate,decoration={snake,amplitude=0.7mm,segment length=3.2mm,post length=2.5mm},"
          "-{Stealth[length=2.4mm]}] (4.35,1.0) -- (1.1,1.0);\n")
    s += oeil(4.75, 1.0) + lab(0.3, 0.2, "Lune", L, "north") + lab(4.75, 0.7, "œil", L, "north")
    s += "\\draw[cadre] (-0.1,-1.8) rectangle (4.9,-0.5);\n" + lab(2.4, -1.15, "« dans l’espace, sans air,\\\\la lumière ne passe pas »", L, "center")
    s += lab(2.4, 1.75, "le schéma de Malo", LG, "south")
    return tikz(s)


FIGURES["b5_enonce"] = malo()


def malo_corrige():
    S, Lu, O = (0.0, 2.1), (2.4, 0.6), (5.4, 0.6)
    s = soleil(S[0], S[1], 0.32) + lune(Lu[0], Lu[1], 0.32) + oeil(O[0], O[1])
    s += ray(S, Lu, 0.62, 0.38) + ray(Lu, O, 0.38, 0.35)
    s += lab(S[0] + 0.7, S[1] + 0.1, "Soleil : source primaire", L, "west") + lab(Lu[0], Lu[1] - 0.42, "Lune", L, "north")
    s += lab(O[0], O[1] - 0.3, "œil", L, "north")
    s += notes(-0.6, -0.4, [("la Lune diffuse la lumière du Soleil ;", LV), ("rayons à la règle, flèches vers l’œil ;", LV),
                            ("la lumière traverse le vide de l’espace", LV)], dy=0.46)
    return tikz(s)


FIGURES["b5_corrige"] = malo_corrige()


# ====================================================================== épreuve : la veillée au camping
def plan(corr=False):
    x = D["x"]
    c = 0.55
    s = f"\\fill[otInk!5,rounded corners=8pt] (0,0) rectangle {P(x['l'] * c, x['h'] * c)};\n"
    x0, x1, y0, y1 = x["car"]
    s += f"\\filldraw[fill=white,draw=otInk!75,line width=1.0pt,rounded corners=2pt] {P(x0 * c, y0 * c)} rectangle {P(x1 * c, y1 * c)};\n"
    s += lab((x0 + x1) / 2 * c, (y0 + y1) / 2 * c, "camping-\\\\car", "legP", "center")
    t0, t1, u0, u1 = x["tente"]
    s += f"\\filldraw[fill=orange!30!otInk!12,draw=otInk!70,line width=0.8pt] {P(t0 * c, u0 * c)} rectangle {P(t1 * c, u1 * c)};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] {P(t0 * c, (u0 + u1) / 2 * c)} -- {P(t1 * c, (u0 + u1) / 2 * c)};\n" + lab((t0 + t1) / 2 * c, u0 * c - 0.05, "tente", L, "north")
    fx, fy = x["feu"]
    vus = {}
    if corr:
        for nom, (px, py) in x["campeurs"].items():
            es = traverse(x["feu"], (px, py), x["car"])
            vus[nom] = es is None
            if es is None:
                s += ray((fx * c, fy * c), (px * c, py * c), 0.22, 0.14)
            else:
                (ex, ey), (sx, sy) = es
                s += ray((fx * c, fy * c), (ex * c, ey * c), 0.22, 0.0)
                bout = vers((px * c, py * c), (sx * c, sy * c), 0.14)
                s += f"\\draw[otInk!50,line width=0.7pt,dash pattern=on 2pt off 2pt] {P(sx * c, sy * c)} -- {P(*bout)};\n"
    s += f"\\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] {P(fx * c, fy * c)} circle (0.17);\n"
    s += f"\\fill[orange!80] {P(fx * c, fy * c)} circle (0.1);\n\\fill[yellow!75] {P(fx * c, fy * c)} circle (0.05);\n"
    s += lab(fx * c - 0.1, fy * c - 0.1, "feu", L, "north east")
    for nom, (px, py) in x["campeurs"].items():
        s += f"\\fill[otNavy] {P(px * c, py * c)} circle (0.09);\n"
        s += lab(px * c, py * c + 0.13, nom, L, "south") if nom == "Côme" else lab(px * c + 0.13, py * c, nom, L, "west")
    s += lab(x["l"] * c / 2, -0.1, "plan du camping, vu de dessus", LG, "north")
    return s, vus


def traverse(p, q, rect):
    """Points d'entrée et de sortie du segment pq dans le rectangle (x0, x1, y0, y1), sinon None."""
    x0, x1, y0, y1 = rect
    pts = [(p[0] + (q[0] - p[0]) * t_, p[1] + (q[1] - p[1]) * t_) for t_ in (k / 4000 for k in range(4001))]
    dedans = [pt for pt in pts if x0 <= pt[0] <= x1 and y0 <= pt[1] <= y1]
    return (dedans[0], dedans[-1]) if dedans else None


FIGURES["x_contexte"] = tikz(plan()[0])


def icones_camping(corr=True):
    s = feu(0.0, 0.0, 1.0) + lune(2.3, 0.55, 0.32) + tente(4.2, 0.0, 1.5, 1.05, lampe=True) + pancarte(6.15, 0.0)
    s += lab(0.0, -0.15, "feu de camp", L, "north") + lab(2.3, -0.15, "Lune", L, "north") + lab(4.2, -0.15, "toile de\\\\la tente", L, "north")
    s += lab(6.15, -0.15, "pancarte", L, "north")
    s += cadre_vert(-1.12, -0.75, 1.12, 1.2) + lab(0.0, 1.3, "source primaire :\\\\ses flammes produisent\\\\leur lumière", LV, "south")
    s += notes(1.7, -1.2, [("Lune, toile, pancarte :", LN), ("elles renvoient ou laissent", LN), ("passer une lumière reçue", LN)], dy=0.44)
    return tikz(s)


FIGURES["x1_corrige"] = icones_camping()
FIGURES["x2_corrige"] = chaine_astres("Lune", "otInk!22", "otInk!60", 0.3,
                                      [("Soleil $\\to$ Lune $\\to$ œil de Bilal :", LV), ("la Lune renvoie la lumière du Soleil", LV)])


def pancarte_scene():
    sb, lamp = frontale(0.0, 0.0, 1.7, 1)
    s = sb + pancarte(3.0, 0.0) + personnage(5.6, 0.0, 1.6, "otOrange!75", -1)
    tn = tete(5.6, 0.0, 1.6)
    s += ray(lamp, (3.0 - PAN_W, 1.3), 0.06, 0.0) + ray((3.0 + PAN_W, 1.3), tn, 0.0, 0.17)
    s += lab(0.0, -0.12, "Bilal", L, "north") + lab(5.6, -0.12, "Nina", L, "north")
    s += lab(2.8, -0.75, "lampe frontale $\\to$ pancarte $\\to$ œil de Nina", LV, "north")
    return tikz(s)


FIGURES["x3_corrige"] = pancarte_scene()
_s4, X4_VUS = plan(True)
FIGURES["x4_corrige"] = tikz(_s4, notes(0.0, -0.65, [("voient les flammes : Bilal et Côme ;", LV),
                                                   ("vers Nina et Lisa, le camping-car opaque", LN),
                                                   ("arrête la lumière (pointillés gris)", LN)], dy=0.44))


def faisceau_frontale():
    sb, (lx, ly) = frontale(0.0, 0.0, 1.8, 1)
    s = sb
    for a in (-24, -13, -2, 9):
        r_ = math.radians(a)
        s += rayon((lx + 0.05, ly), (lx + 3.4 * math.cos(r_), ly + 3.4 * math.sin(r_)))
    s += f"\\draw[otInk!70,line width=0.9pt] (-0.5,0) -- (3.9,0);\n" + lab(0.0, -0.12, "Bilal", L, "north")
    s += lab(2.1, 2.3, "faisceau divergent : plusieurs\\\\rayons qui s’écartent", LV, "south")
    return tikz(s)


FIGURES["x5_corrige"] = faisceau_frontale()


def coupe_camping_car():
    s = "\\fill[white] (0,0) rectangle (3.0,2.2);\n"
    s += "\\draw[otInk!75,line width=2.4pt] (0,0.9) -- (0,0) -- (3.0,0) -- (3.0,2.2) -- (0,2.2) -- (0,1.7);\n"
    s += "\\draw[cyan!50!black,line width=2.4pt] (0,0.9) -- (0,1.7);\n"
    Lp = (1.5, 1.3)
    s += lampe_(Lp[0], Lp[1], True, 0.2)
    for q in ((-1.3, 1.6), (-1.3, 0.98)):
        s += ray(Lp, q, 0.42, 0.0)
    for q in ((2.96, 1.75), (2.96, 0.85)):
        s += ray(Lp, q, 0.42, 0.0)
    s += lab(-0.1, 2.35, "vitre : transparente,\\\\on voit net à travers", LV, "south")
    s += lab(3.15, 1.3, "carrosserie :\\\\opaque, même\\\\blanche", LV, "west")
    s += lab(1.5, -0.12, "camping-car, vu en coupe", LG, "north")
    return tikz(s)


FIGURES["x6_corrige"] = coupe_camping_car()


def tente_lueur():
    s = tente(0.0, 0.0, 2.6, 1.7, "otInk!8", lampe=True)
    for (x0, y0), a in (((-0.75, 0.55), 160), ((-0.75, 0.55), 200), ((-0.4, 1.05), 135), ((0.75, 0.55), 20), ((0.75, 0.55), -20), ((0.4, 1.05), 45)):
        r_ = math.radians(a)
        s += f"\\draw[diffus] {P(x0, y0)} -- {P(x0 + 0.55 * math.cos(r_), y0 + 0.55 * math.sin(r_))};\n"
    s += f"\\draw[otInk!70,line width=0.9pt] (-2.0,0) -- (2.0,0);\n"
    s += lab(0.0, 1.85, "toile translucide : la lumière passe,\\\\mais on ne voit pas net à travers", LV, "south")
    return tikz(s)


FIGURES["x7_corrige"] = tente_lueur()


def etoile_lune():
    s = etoile(0.0, 1.6, 0.2, True) + oeil(3.6, 1.6)
    s += rayon((0.48, 1.6), (3.25, 1.6)) + lab(0.0, 1.05, "étoile", L, "north")
    s += lab(4.05, 1.6, "source primaire :\\\\elle produit sa lumière", LV, "west")
    S, Lu, O = (0.0, 0.0), (2.0, -0.9), (3.6, -0.9)
    s += soleil(S[0], S[1], 0.22) + lune(Lu[0], Lu[1], 0.25) + oeil(O[0], O[1])
    s += ray(S, Lu, 0.5, 0.3) + ray(Lu, O, 0.3, 0.33)
    s += lab(S[0], -0.5, "Soleil", L, "north") + lab(Lu[0], Lu[1] - 0.32, "Lune", L, "north")
    s += lab(4.05, -0.9, "objet diffusant :\\\\elle renvoie la lumière\\\\du Soleil", LV, "west")
    return tikz(s)


FIGURES["x8_corrige"] = etoile_lune()
