# -*- coding: utf-8 -*-
r"""Figures du quiz « Ombres, phases de la Lune et éclipses » (physique-chimie 5e, notion 562).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dessins repris du cours (../../figures/figures.py) : lampe, Soleil, astres à moitié éclairés, aspects de la Lune
(hémisphère nord), cônes d'ombre, rayons.
Rigueur : source ponctuelle ; chaque ombre est construite par les rayons qui frôlent les bords de l'objet (calculés) ;
rayons du Soleil parallèles (ombres du mât et du bâton proportionnelles à leurs hauteurs) ; la moitié de la Lune
tournée vers le Soleil est toujours éclairée ; phase = angle Soleil-Terre-Lune ; cônes d'ombre des éclipses calculés
(sommet, Lune entièrement dans l'ombre de la Terre) ; tailles et distances des astres non respectées (signalé).
Énoncés et contexte sans vert et sans la réponse ; vert foncé = réponses ; orange = rayons de lumière et pièges.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig562_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VD = "otGreenDark"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!85!black"
LG, LN, L = "legG", "legN", "leg"
tikz, lab, soleil, lampe_, astre = _c.tikz, _c.lab, _c.soleil, _c.lampe_, _c.astre


def rep(xa, ya, xt, yt, txt, st="leg", anc="west"):
    return _c.rep(xa, ya, xt, yt, txt, anc, st)


demi_eclaire, phase_icone, fraction_eclairee, sol, rayon, cone = (_c.demi_eclaire, _c.phase_icone, _c.fraction_eclairee,
                                                                  _c.sol, _c.rayon, _c.cone)
TERRE_NUIT, TERRE_JOUR = "blue!45!black!55", "blue!25"


def P(x, y):
    return f"({x:.3f},{y:.3f})"


def notes(x, y, lignes, dy=0.5, ancre="north west"):
    """Lignes de texte empilées : [(texte, style)]."""
    return "".join(lab(x, y - k * dy, t, st, ancre) for k, (t, st) in enumerate(lignes))


def pastille(xa, ya, xt, yt, n):
    return f"\\draw[rappel] {P(xa, ya)} -- {P(xt, yt)};\n\\node[num] at {P(xt, yt)} {{{n}}};\n"


def cote_v(x, y0, y1, txt, st=LV, col=VD, ancre="west"):
    return (f"\\draw[{col},line width=0.7pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {P(x, y0)} -- {P(x, y1)};\n"
            + lab(x + (0.08 if ancre == "west" else -0.08), (y0 + y1) / 2, txt, st, ancre))


def cote_h(x0, x1, y, txt, st=LV, col=VD, ancre="north"):
    return (f"\\draw[{col},line width=0.7pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {P(x0, y)} -- {P(x1, y)};\n"
            + lab((x0 + x1) / 2, y + (-0.06 if ancre == "north" else 0.06), txt, st, ancre))


# Données relues par verif_quiz.py
D = {
    "a1": {"lampe": (0.6, 3.2), "borne": (2.7, 3.1, 1.2)},              # lampe ponctuelle ; borne : x gauche, x droite, hauteur
    "a3": {"soleil": 135, "noms": {0: "nord", 45: "nord-est", 90: "est", 135: "sud-est", 180: "sud", 225: "sud-ouest",
                                     270: "ouest", 315: "nord-ouest"}},   # azimut du Soleil (degrés, depuis le nord)
    "a4": {"lampe": (0, 4), "carton": (2, 3, 5), "ecran": 6},           # en carreaux
    "a5": {"lampe": (0.0, 1.4), "carton": (1.8, 0.9, 1.9), "ecran": 5.2, "rapproche": 1.2, "recule": 6.0, "eloigne": -0.6,
           "monte": 2.0},
    "b2": 135, "b3": [45, 90, 135, 180, 270], "b3_desordre": [180, 45, 270, 135, 90],
    "b4": {"Soleil": (0.0, 0.7), "Lune": (3.0, 0.28), "Terre": (5.4, 0.5), "obs": {1: 180, 2: 125, 3: 0, 4: 235}},
    "b5": {"Soleil": (0.0, 0.7), "Terre": (3.4, 0.55), "Lune": (5.6, 0.22)},
    "x": {"mat": 6, "baton": 1, "ombre_baton": 1.5, "jour": 12, "phase": 90},
    "x2": {"13 h": 55, "16 h": 30},
    "x6": {"Soleil": (0.0, 0.7), "Terre": (3.3, 0.5), "Lune": (5.6, 0.2)},
    "x7": {"Soleil": (0.0, 0.6), "Lune": (2.9, 0.24), "Terre": (5.3, 0.55)},
}


# ====================================================================== quiz 1 : ombres
def borne_scene(corr):
    (lx, ly), (xg, xd, h) = D["a1"]["lampe"], D["a1"]["borne"]
    xe = lx + (xd - lx) * ly / (ly - h)                       # le rayon qui frôle le coin haut arrière touche le sol en xe
    s = sol(-0.4, 6.1, 0.0)
    s += f"\\draw[otInk!70,line width=1.6pt] (0,0) -- (0,3.55) -- ({lx:.2f},3.55);\n"
    s += f"\\filldraw[fill=otInk!55,draw=otInk!75,line width=0.6pt] ({lx - 0.22:.2f},3.38) -- ({lx + 0.22:.2f},3.38) -- ({lx + 0.12:.2f},3.55) -- ({lx - 0.12:.2f},3.55) -- cycle;\n"
    s += f"\\filldraw[fill=yellow!60,draw=otInk!75,line width=0.6pt] {P(lx, ly)} circle (0.13);\n"
    for a in (-150, -120, -90, -60, -30):
        r = math.radians(a)
        s += f"\\draw[otOrange!85!black,line width=0.7pt] {P(lx + 0.2 * math.cos(r), ly + 0.2 * math.sin(r))} -- {P(lx + 0.33 * math.cos(r), ly + 0.33 * math.sin(r))};\n"
    s += f"\\fill[otInk!12] {P(xd, h)} -- {P(xe, 0)} -- {P(xd, 0)} -- cycle;\n"
    s += f"\\fill[yellow!30] ({xg:.2f},0) rectangle ({(xg + xd) / 2:.2f},{h:.2f});\n\\fill[otInk!55] ({(xg + xd) / 2:.2f},0) rectangle ({xd:.2f},{h:.2f});\n"
    s += f"\\draw[otInk!75,line width=0.7pt] ({xg:.2f},0) rectangle ({xd:.2f},{h:.2f});\n"
    s += f"\\draw[black!80,line width=3pt] ({xd:.2f},0.02) -- ({xe:.3f},0.02);\n"
    s += lab(0.0, -0.12, "lampadaire", L, "north") + lab((xg + xd) / 2, -0.12, "borne", L, "north")
    if corr:
        s += rayon((lx + 0.15 * (xd - lx) / 3.2, ly - 0.15 * (ly - h) / 3.2), (xe, 0.0))
        s += rep(xg + 0.1, 0.6, 1.95, 0.45, "partie\\\\éclairée", LV, "east")
        s += rep(xd - 0.05, 1.0, 3.55, 1.62, "ombre propre", LV, "west")
        s += rep(xd + 0.4, 0.42, 4.75, 1.0, "cône\\\\d’ombre", LV, "west")
        s += rep((xd + xe) / 2 + 0.2, 0.0, (xd + xe) / 2 + 0.5, -0.5, "ombre portée", LV, "north")
    return tikz(s), xe


FIGURES["a1_enonce"] = borne_scene(False)[0]
FIGURES["a1_corrige"], A1_XE = borne_scene(True)


def ecran_scene(xs, ys, xo, yb, yh, xe, ye=(-0.3, 2.9), objet="carton", rayons=False, ombre_=True, noms=True):
    """Lampe ponctuelle (xs, ys), objet vertical en xo de yb à yh, écran en xe. Renvoie (code, (bas, haut) de l'ombre)."""
    o1 = ys + (yb - ys) * (xe - xs) / (xo - xs)
    o2 = ys + (yh - ys) * (xe - xs) / (xo - xs)
    s = f"\\draw[otInk!75,line width=2pt] ({xe:.2f},{ye[0]:.2f}) -- ({xe:.2f},{ye[1]:.2f});\n"
    if objet == "carton":
        if ombre_:
            s += f"\\fill[otInk!12] {P(xo + 0.05, yh)} -- {P(xe, o2)} -- {P(xe, o1)} -- {P(xo + 0.05, yb)} -- cycle;\n"
            s += f"\\draw[black!80,line width=3.2pt] {P(xe + 0.06, o1)} -- {P(xe + 0.06, o2)};\n"
        s += f"\\fill[brown!55!black!70] ({xo - 0.05:.2f},{yb:.3f}) rectangle ({xo + 0.05:.2f},{yh:.3f});\n"
    else:
        s += f"\\fill[yellow!35] ({xe - 0.1:.2f},{o1:.3f}) rectangle ({xe - 0.02:.2f},{o2:.3f});\n"
        s += f"\\filldraw[fill=cyan!12,draw=cyan!55!black,line width=0.5pt] ({xo - 0.05:.2f},{yb:.3f}) rectangle ({xo + 0.05:.2f},{yh:.3f});\n"
    if rayons:
        for y_ in (yh, yb):
            d0 = 0.3 / math.hypot(xo - xs, y_ - ys)
            s += rayon((xs + (xo - xs) * d0, ys + (y_ - ys) * d0), (xe - 0.03, ys + (y_ - ys) * (xe - 0.03 - xs) / (xo - xs)))
    s += lampe_(xs, ys, True, 0.2)
    if noms:
        s += lab(xs, ys - 0.5, "lampe", L, "north") + lab(xo, yb - 0.1, objet, L, "north") + lab(xe, ye[1] + 0.05, "écran", L, "south")
    return s, (o1, o2)


A2 = dict(xs=0.0, ys=1.3, xo=2.2, yb=0.9, yh=1.7, xe=5.0)
FIGURES["a2_enonce"] = tikz(ecran_scene(**A2)[0])
_s1 = ecran_scene(**A2, rayons=True)[0] + lab(2.5, -0.75, "carton opaque : ombre portée sombre", LV, "north")
_s2 = ecran_scene(**A2, objet="plaque", rayons=True)[0] + lab(2.5, -0.75, "plaque transparente : la lumière passe,\\\\presque pas d’ombre", LV, "north")
FIGURES["a2_corrige"] = tikz(_s1, "\\begin{scope}[shift={(0,-4.6)}]\n", _s2, "\\end{scope}\n")


def boussole(corr):
    s = f"\\draw[otInk!35,line width=0.5pt,dash pattern=on 2pt off 2pt] (-1.6,0) -- (1.6,0) (0,-1.6) -- (0,1.6);\n"
    for t, (x, y), anc in (("N", (0, 1.68), "south"), ("S", (0, -1.68), "north"), ("E", (1.68, 0), "west"), ("O", (-1.68, 0), "east")):
        s += lab(x, y, t, LN, anc)
    az = math.radians(D["a3"]["soleil"])
    u = (math.sin(az), math.cos(az))                       # direction du Soleil vue depuis le mât
    s += soleil(2.25 * u[0], 2.25 * u[1], 0.22)
    for k in (-0.35, 0.0, 0.35):
        px, py = -u[1] * k, u[0] * k
        s += (f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=2mm]}}] {P(1.75 * u[0] + px, 1.75 * u[1] + py)} -- "
              f"{P(1.05 * u[0] + px, 1.05 * u[1] + py)};\n")
    if corr:
        s += f"\\draw[black!80,line width=3pt] {P(-0.12 * u[0], -0.12 * u[1])} -- {P(-1.35 * u[0], -1.35 * u[1])};\n"
        s += rep(-0.95 * u[0], -0.95 * u[1], -2.2, 2.3, "ombre vers le nord-ouest,\\\\à l’opposé du Soleil", LV, "south west")
    s += f"\\filldraw[fill=brown!55!black,draw=otInk!80,line width=0.5pt] (0,0) circle (0.1);\n"
    s += lab(0, -2.55, "vue de dessus de la cour", LG, "north")
    return tikz(s)


FIGURES["a3_enonce"] = boussole(False)
FIGURES["a3_corrige"] = boussole(True)


def grille_scene(corr):
    c = 0.5
    (lx, ly), (xo, yb, yh), xe = D["a4"]["lampe"], D["a4"]["carton"], D["a4"]["ecran"]
    s = f"\\draw[otRule,line width=0.35pt] (0,0) grid[step={c}] ({7 * c},{8 * c});\n"
    o1 = ly + (yb - ly) * (xe - lx) / (xo - lx)
    o2 = ly + (yh - ly) * (xe - lx) / (xo - lx)
    if corr:
        s += f"\\fill[otInk!12] {P(xo * c, yh * c)} -- {P(xe * c, o2 * c)} -- {P(xe * c, o1 * c)} -- {P(xo * c, yb * c)} -- cycle;\n"
    s += f"\\draw[otInk!75,line width=2pt] ({xe * c},0) -- ({xe * c},{8 * c});\n"
    s += f"\\draw[brown!55!black,line width=2.6pt] ({xo * c},{yb * c}) -- ({xo * c},{yh * c});\n"
    if corr:
        s += rayon((lx * c + 0.12, (ly + 0.12 / c * (yh - ly) / (xo - lx)) * c), (xe * c, o2 * c))
        s += rayon((lx * c + 0.12, (ly + 0.12 / c * (yb - ly) / (xo - lx)) * c), (xe * c, o1 * c))
        s += f"\\draw[{VD},line width=3.2pt] {P(xe * c + 0.06, o1 * c)} -- {P(xe * c + 0.06, o2 * c)};\n"
        s += cote_v(7 * c + 0.25, o1 * c, o2 * c, f"${o2 - o1:g}$ carreaux")
    s += f"\\filldraw[fill=yellow!70,draw=otOrange!85!black,line width=0.6pt] {P(lx * c, ly * c)} circle (0.1);\n"
    s += lab(-0.15, ly * c, "lampe", L, "east")
    s += f"\\draw[rappel] {P(xo * c, yb * c)} -- {P(1.4, -0.3)};\n" + lab(1.4, -0.32, "carton", L, "north")
    s += lab(xe * c, -0.12, "écran", L, "north")
    return tikz(s), (o1, o2)


FIGURES["a4_enonce"] = grille_scene(False)[0]
FIGURES["a4_corrige"], A4_OMBRE = grille_scene(True)


def a5_base(**kw):
    a = D["a5"]
    p = dict(xs=a["lampe"][0], ys=a["lampe"][1], xo=a["carton"][0], yb=a["carton"][1], yh=a["carton"][2], xe=a["ecran"],
             ye=(-0.2, 3.4))
    p.update(kw)
    return ecran_scene(**p)


def a5_corr():
    a = D["a5"]
    base, (b1, b2) = a5_base(rayons=True, noms=False)
    s = base + lab(-0.5, 3.75, "au départ", LN, "west")
    s1, (r1, r2) = a5_base(xo=a["rapproche"], ye=(-0.95, 3.75), rayons=True, noms=False)
    s2, (e1, e2) = a5_base(xe=a["recule"], ye=(-0.6, 4.0), rayons=True, noms=False)
    s += "\\begin{scope}[shift={(0,-4.9)}]\n" + s1 + lab(-0.5, 4.15, "carton rapproché de la lampe", LV, "west")
    s += lab(2.6, -1.05, "ombre plus grande", LV, "north") + "\\end{scope}\n"
    s += "\\begin{scope}[shift={(0,-11.3)}]\n" + s2 + lab(-0.5, 4.35, "écran reculé", LV, "west")
    s += lab(2.6, -0.9, "ombre plus grande", LV, "north") + "\\end{scope}\n"
    return tikz(s), {"depart": b2 - b1, "rapproche": r2 - r1, "recule": e2 - e1}


FIGURES["a5_enonce"] = tikz(a5_base()[0])
FIGURES["a5_corrige"], A5_TAILLES = a5_corr()


# ====================================================================== quiz 2 : phases, éclipses, pièges
def rangee(thetas, noms=None, st=L, r=0.38, pas=1.45, verts=(), cadre=None):
    s = ""
    for k, th in enumerate(thetas):
        x = pas * k
        s += phase_icone(x, 0, r, th)
        if th in verts:
            s += f"\\draw[{VD},line width=1.2pt] ({x:.3f},0) circle ({r + 0.1:.2f});\n"
        if noms:
            s += lab(x, -r - 0.15, noms[k], LV if th in verts else st, "north")
    return s


NOMS = {0: "nouvelle\\\\lune", 45: "premier\\\\croissant", 90: "premier\\\\quartier", 135: "Lune\\\\gibbeuse", 180: "pleine\\\\lune",
        225: "Lune\\\\gibbeuse", 270: "dernier\\\\quartier", 315: "dernier\\\\croissant"}
FIGURES["b1_enonce"] = tikz(rangee([45, 90, 135, 180], r=0.42, pas=1.6),
                            lab(2.4, -0.75, "la Lune, à quatre dates d’un même mois", LG, "north"))
FIGURES["b1_corrige"] = tikz(_c.vue_dessus(positions=(225, 270, 315, 0), icones=True),
                             notes(-3.9, -3.0, [("la moitié tournée vers le Soleil est toujours éclairée ;", LV),
                                                 ("depuis la Terre, on en voit une partie plus", LV),
                                                 ("ou moins grande selon la position de la Lune", LV),
                                                 ("(tailles et distances non respectées)", LG)], dy=0.46))
FIGURES["b2_enonce"] = tikz(phase_icone(0, 0, 0.7, D["b2"]), lab(0, -0.85, "la Lune observée par Adam", LG, "north"))
FIGURES["b2_corrige"] = tikz(rangee([90, D["b2"], 180], [NOMS[90], "Lune gibbeuse\\\\(ce soir)", NOMS[180]], r=0.45, pas=2.1,
                                    verts=(D["b2"],)),
                             f"\\draw[{VD},line width=0.9pt,-{{Stealth[length=2mm]}}] (-0.3,0.75) -- (4.5,0.75);\n",
                             lab(2.1, 0.82, "la partie éclairée grandit : Lune croissante", LV, "south"))
FIGURES["b3_enonce"] = tikz(rangee(D["b3_desordre"], r=0.4, pas=1.5), lab(3.0, -0.7, "cinq aspects de la Lune, dans le désordre", LG, "north"))
FIGURES["b3_corrige"] = tikz(rangee(D["b3"], [NOMS[t] for t in D["b3"]], r=0.4, pas=1.7, verts=tuple(D["b3"])),
                             f"\\draw[{VD},line width=0.9pt,-{{Stealth[length=2mm]}}] (-0.3,0.7) -- (7.1,0.7);\n",
                             lab(3.4, 0.77, "la partie éclairée grandit, puis diminue", LV, "south"))


def eclipse_soleil(corr):
    o = D["b4"]
    (xs, rs), (xl, rl), (xt, rt) = o["Soleil"], o["Lune"], o["Terre"]
    s = soleil(xs, 0, rs) + lab(xs, -rs - 0.35, "Soleil", L, "north")
    if corr:
        _, poly, _ = cone(xl, rl, rs, xs, x_fin=xt - rt + 0.06)
        s += demi_eclaire(xt, 0, rt, 180, TERRE_NUIT, TERRE_JOUR) + poly
    else:
        s += demi_eclaire(xt, 0, rt, 180, TERRE_NUIT, TERRE_JOUR)
    s += demi_eclaire(xl, 0, rl, 180) + lab(xl, -rl - 0.12, "Lune", L, "north") + lab(xt, -rt - 0.12, "Terre", L, "north")
    pos = {1: (-0.45, 0.5), 2: (-0.26, 0.64), 3: (0.45, 0.0), 4: (-0.7, -0.45)}
    for n, a in o["obs"].items():
        px, py = xt + rt * math.cos(math.radians(a)), rt * math.sin(math.radians(a))
        s += f"\\fill[otInk] {P(px, py)} circle (0.045);\n"
        dx, dy = pos[n]
        s += pastille(px, py, px + dx, py + dy, n)
    if corr:
        s += notes(-0.9, -1.55, [("1 : dans le cône d’ombre de la Lune,", LV),
                                 ("le Soleil est entièrement caché", LV),
                                 ("2 et 4 : hors de ce cône ; 3 : côté nuit", LN),
                                 ("(tailles et distances non respectées)", LG)], dy=0.46)
    else:
        s += lab(2.7, -1.55, "(tailles et distances non respectées)", LG, "north")
    return tikz(s)


FIGURES["b4_enonce"] = eclipse_soleil(False)
FIGURES["b4_corrige"] = eclipse_soleil(True)
FIGURES["b5_enonce"] = tikz(_c.eclipse(D["b5"], cones=False, rayons=False), lab(2.8, -1.5, "(tailles et distances non respectées)", LG, "north"))
FIGURES["b5_corrige"] = tikz(_c.eclipse(D["b5"], rayons=False),
                             notes(-1.0, -1.5, [("Terre au milieu : éclipse de Lune,", LV),
                                                ("à la pleine lune ; la Lune est dans", LV),
                                                ("le cône d’ombre de la Terre ; visible", LV),
                                                ("sans danger de tout le côté nuit", LV)], dy=0.46))


# ====================================================================== épreuve : la soirée du club d'astronomie
K = 0.36                                             # cm par mètre
H_SOL = math.degrees(math.atan(D["x"]["baton"] / D["x"]["ombre_baton"]))   # hauteur du Soleil (rayons parallèles)


def cour(corr=False, lune=True, ombre_mat=True):
    x = D["x"]
    xm, xb = 0.4, 4.3
    hm, hb = x["mat"] * K, x["baton"] * K
    lm, lb = hm / math.tan(math.radians(H_SOL)), hb / math.tan(math.radians(H_SOL))
    u = (math.cos(math.radians(H_SOL)), -math.sin(math.radians(H_SOL)))   # direction de la lumière
    s = sol(-0.6, 5.35, 0.0)
    if ombre_mat:
        s += f"\\draw[black!80,line width=3pt] ({xm:.2f},0.02) -- ({xm + lm:.3f},0.02);\n"
    s += f"\\draw[black!80,line width=3pt] ({xb:.2f},0.02) -- ({xb + lb:.3f},0.02);\n"
    s += f"\\draw[otInk!75,line width=1.8pt] ({xm:.2f},0) -- ({xm:.2f},{hm:.3f});\n"
    s += f"\\fill[otNavy!70] ({xm:.2f},{hm - 0.05:.3f}) -- ({xm + 0.42:.2f},{hm - 0.17:.3f}) -- ({xm:.2f},{hm - 0.3:.3f}) -- cycle;\n"
    s += f"\\draw[brown!60!black,line width=1.8pt] ({xb:.2f},0) -- ({xb:.2f},{hb:.3f});\n"
    S = (xm - 0.95 * u[0], hm - 0.95 * u[1])
    s += soleil(S[0], S[1], 0.2) + lab(S[0] - 0.05, S[1] + 0.47, "Soleil", L, "south")
    s += rayon((xm - 0.55 * u[0], hm - 0.55 * u[1]), (xm + lm, 0.0))
    s += rayon((xb - 1.3 * u[0], hb - 1.3 * u[1]), (xb + lb, 0.0))
    s += cote_v(xm - 0.25, 0.0, hm, "$6$ m", L, "otInk!70", "east")
    s += rep(xb, hb, 4.6, 0.72, "bâton : $1$ m", L, "west")
    s += lab(xb + lb / 2, -0.12, "$1{,}5$ m", L, "north")
    if not corr:
        s += lab(xm + lm / 2, -0.12, "ombre du mât : ?" if ombre_mat else "", L, "north")
    if lune:
        s += f"\\draw[cadre] (4.45,1.0) rectangle (6.75,2.85);\n" + phase_icone(5.6, 2.37, 0.36, x["phase"])
        s += lab(5.6, 1.93, f"la Lune,\\\\le {x['jour']} au soir", L, "north")
    return s, (xm, hm, lm, xb, hb, lb)


FIGURES["x_contexte"] = tikz(cour()[0])
_s, (_xm, _hm, _lm, _xb, _hb, _lb) = cour(corr=True, lune=False)
FIGURES["x1_corrige"] = tikz(_s, rep(_xm + _lm * 0.6, 0.02, _xm + _lm * 0.6, -0.55, "ombre portée du mât", LV, "north"),
                             notes(-0.6, -1.15, [("la tache sombre sur le sol,", LV), ("du côté opposé au Soleil", LV)], dy=0.46))


def mat_heure(h_deg, titre, st):
    hm = D["x"]["mat"] * 0.3
    lm = hm / math.tan(math.radians(h_deg))
    u = (math.cos(math.radians(h_deg)), -math.sin(math.radians(h_deg)))
    s = sol(-0.9, 4.4, 0.0) + f"\\draw[black!80,line width=3pt] (0,0.02) -- ({lm:.3f},0.02);\n"
    s += f"\\draw[otInk!75,line width=1.8pt] (0,0) -- (0,{hm:.3f});\n"
    s += soleil(-1.25 * u[0], hm - 1.25 * u[1], 0.17) + rayon((-0.85 * u[0], hm - 0.85 * u[1]), (lm, 0.0))
    s += lab(4.4, hm + 0.55, titre, st, "east") + lab(lm / 2, -0.12, f"ombre : ${_c.fr(D['x']['mat'] / math.tan(math.radians(h_deg)), 1)}$ m", st, "north")
    return s, lm


_a, L13 = mat_heure(D["x2"]["13 h"], f"13 h : Soleil haut ($ {D['x2']['13 h']}^\\circ$)", LN)
_b, L16 = mat_heure(D["x2"]["16 h"], f"16 h : Soleil plus bas ($ {D['x2']['16 h']}^\\circ$)", LV)
FIGURES["x2_corrige"] = tikz(_a, "\\begin{scope}[shift={(0,-3.6)}]\n", _b, "\\end{scope}\n",
                             lab(1.7, -4.3, "plus le Soleil est bas, plus l’ombre est longue", LV, "north"))


def x3_corr():
    x = D["x"]
    k = 0.3
    s = ""
    for x0, h, nom in ((0.0, x["baton"], "bâton"), (2.0, x["mat"], "mât")):
        hh, ll = h * k, h * x["ombre_baton"] / x["baton"] * k
        s += sol(x0 - 0.2, x0 + ll + 0.3, 0.0)
        s += f"\\draw[{'brown!60!black' if nom == 'bâton' else 'otInk!75'},line width=1.8pt] ({x0:.2f},0) -- ({x0:.2f},{hh:.3f});\n"
        s += f"\\draw[black!80,line width=3pt] ({x0:.2f},0.02) -- ({x0 + ll:.3f},0.02);\n"
        s += rayon((x0 - 0.6 * 1.5 / math.hypot(1.5, 1), hh + 0.6 / math.hypot(1.5, 1)), (x0 + ll, 0.0))
        lo = h * x["ombre_baton"] / x["baton"]
        st = LV if nom == "mât" else L
        s += lab(x0 + ll / 2, -0.12, f"${_c.fr(lo, 1) if lo != int(lo) else int(lo)}$ m", st, "north")
        if nom == "mât":
            s += lab(x0 - 0.12, hh / 2, f"{nom} : ${h}$ m", L, "east")
        else:
            s += rep(x0 - 0.04, hh / 2, x0 - 0.5, hh / 2, f"{nom} : ${h}$ m", L, "east")
    s += notes(-1.6, -0.85, [("mêmes rayons du Soleil : le mât est", LV),
                             ("$6$ fois plus haut que le bâton, son ombre", LV),
                             ("est $6$ fois plus longue : $6 \\times 1{,}5 = 9$ m", LV)], dy=0.48)
    return tikz(s)


FIGURES["x3_corrige"] = x3_corr()
J_PLEINE = D["x"]["jour"] + 29.5 / 4
FIGURES["x4_corrige"] = tikz(phase_icone(0, 0, 0.45, 90), phase_icone(3.6, 0, 0.45, 180),
                             lab(0, -0.6, f"le {D['x']['jour']} :\\\\premier quartier", L, "north"),
                             lab(3.6, -0.6, "vers le 19 :\\\\pleine lune", LV, "north"),
                             f"\\draw[{VD},line width=0.9pt,-{{Stealth[length=2mm]}}] (0.7,0) -- (2.9,0);\n",
                             lab(1.8, 0.08, "$+\\,7$ jours", LV, "south"),
                             notes(-0.6, -1.65, [("un quart de cycle : $29{,}5 \\div 4 \\approx 7{,}4$ jours", LV)]))


def vue_dessus_ombre(lunes, notes_=()):
    """Vue de dessus : lumière venant de la gauche, Terre au centre et son ombre (vers la droite), Lunes [(phi, style)]."""
    R, rT, rL = 1.75, 0.42, 0.2
    s = ""
    for dy in (-1.2, -0.6, 0.0, 0.6, 1.2):
        s += f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=2mm]}}] (-3.7,{dy:.2f}) -- (-2.9,{dy:.2f});\n"
    s += lab(-3.3, 1.55, "lumière\\\\du Soleil", LO, "south")
    s += f"\\draw[otInk!40,line width=0.5pt,dash pattern=on 2pt off 2pt] (0,0) circle ({R});\n"
    s += f"\\fill[otInk!30] (0,{rT:.2f}) -- (2.6,{rT * 0.8:.2f}) -- (2.6,{-rT * 0.8:.2f}) -- (0,{-rT:.2f}) -- cycle;\n"
    s += demi_eclaire(0, 0, rT, 180, TERRE_NUIT, TERRE_JOUR) + lab(0, -rT - 0.08, "Terre", L, "north")
    for phi, style in lunes:
        x, y = R * math.cos(math.radians(phi)), R * math.sin(math.radians(phi))
        if style == "pointille":
            s += f"\\draw[otInk!70,line width=0.6pt,dash pattern=on 1.5pt off 1.5pt] {P(x, y)} circle ({rL});\n"
        else:
            s += demi_eclaire(x, y, rL, 180)
    return s + "".join(notes_)


FIGURES["x5_corrige"] = tikz(vue_dessus_ombre([(270, "plein"), (0, "pointille")]),
                             rep(0.1, -1.95, 0.3, -2.3, "le 12 : premier quartier,\\\\hors de l’ombre de la Terre", LN, "north"),
                             rep(1.75, 0.22, 1.5, 1.95, "pleine lune : la Lune\\\\peut entrer dans l’ombre", LV, "south"),
                             lab(-3.8, -3.2, "(vue de dessus, tailles et distances non respectées)", LG, "north west"))


def x6_corr():
    o = D["x6"]
    s = _c.eclipse(o, rayons=False)
    xt, rt = o["Terre"]
    s += f"\\draw[{VD},line width=2pt] ({xt:.2f},{rt + 0.12:.2f}) arc[start angle=90,end angle=-90,radius={rt + 0.12:.2f}];\n"
    s += rep(xt + 0.5, 0.45, xt + 0.9, 1.15, "côté nuit : la Lune est visible", LV, "south")
    s += notes(-0.9, -1.55, [("tous ceux pour qui il fait nuit voient l’éclipse ;", LV),
                             ("côté jour, la Lune est sous l’horizon", LN)], dy=0.46)
    return tikz(s)


FIGURES["x6_corrige"] = x6_corr()


X7_HAUT = 0.7                                        # second cas : Lune au-dessus de l'alignement


def x7_corr():
    o = D["x7"]
    (xs, rs), (xl, rl), (xt, rt) = o["Soleil"], o["Lune"], o["Terre"]
    _, poly, _ = cone(xl, rl, rs, xs, x_fin=xt - rt + 0.06)
    s = soleil(xs, 0, rs) + demi_eclaire(xt, 0, rt, 180, TERRE_NUIT, TERRE_JOUR) + poly + demi_eclaire(xl, 0, rl, 180)
    s += lab(xs, -rs - 0.35, "Soleil", L, "north") + lab(xl, -rl - 0.12, "Lune", L, "north") + lab(xt, rt + 0.1, "Terre", L, "south")
    s += rep(xt - rt + 0.03, 0.0, xt - rt - 0.35, -0.75, "petite région\\\\dans l’ombre", LV, "north")
    s += lab(-0.9, 1.45, "nouvelle lune alignée : éclipse de Soleil", LV, "west")
    s += "\\begin{scope}[shift={(0,-4.1)}]\n"
    s += f"\\draw[otInk!50,line width=0.6pt,dash pattern=on 3pt off 2pt] (-0.9,0) -- (5.6,0);\n"
    s += soleil(xs, 0, rs) + demi_eclaire(xt, 0, rt, 180, TERRE_NUIT, TERRE_JOUR)
    a = math.degrees(math.atan2(X7_HAUT, xl))
    _, poly2, _ = cone(math.hypot(xl, X7_HAUT), rl, rs, 0.0)
    s += f"\\begin{{scope}}[rotate={a:.3f}]\n" + poly2 + demi_eclaire(math.hypot(xl, X7_HAUT), 0, rl, 180) + "\\end{scope}\n"
    s += lab(xl, X7_HAUT + rl + 0.08, "Lune", L, "south") + lab(xt, -rt - 0.12, "Terre", L, "north")
    s += lab(xs, -rs - 0.35, "Soleil", L, "north")
    s += notes(-0.9, -1.4, [("nouvelle lune au-dessus de l’alignement :", LV),
                            ("son ombre passe au-dessus de la Terre,", LV),
                            ("pas d’éclipse", LV)], dy=0.46)
    s += "\\end{scope}\n" + lab(-0.9, -7.1, "(tailles et distances non respectées)", LG, "west")
    return tikz(s)


FIGURES["x7_corrige"] = x7_corr()
FIGURES["x8_corrige"] = tikz(vue_dessus_ombre([(270, "plein")]),
                             rep(0.12, -1.92, 0.4, -2.3, "premier quartier : on voit de côté sa moitié\\\\éclairée, celle tournée vers le Soleil", LV, "north"),
                             rep(2.2, 0.15, 1.6, 1.95, "l’ombre de la Terre est derrière\\\\elle, loin de la Lune", LV, "south"),
                             lab(-3.8, -3.2, "(vue de dessus, tailles et distances non respectées)", LG, "north west"))
