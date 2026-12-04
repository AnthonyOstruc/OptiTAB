# -*- coding: utf-8 -*-
r"""Figures du quiz « Interactions fondamentales et champs » (physique-chimie Première, notion 488).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Fonctions du cours (../../figures/figures.py) : charges, vecteurs, lignes de champ calculées. Dessins à la largeur
du téléphone (≤ 6,5 cm). Les forces partent de leur point d'application (centre de la charge ou de l'astre) ;
les vecteurs champ sont à l'échelle indiquée par POINTS (vérifiée par verif_quiz.py) ; lignes de champ du dipôle
intégrées numériquement. Énoncés sans vert ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
"""
import importlib.util
from math import cos, sin, radians, hypot
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig488_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
charge, champ, lignes_dip, CP, CN = _cours.charge, _cours.champ, _cours.lignes, _cours.CP, _cours.CN

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.3pt,-{Stealth[length=2.6mm,width=2mm]}},
  vecf/.style={line width=1.0pt,-{Stealth[length=1.7mm,width=1.5mm]}},
  ligne/.style={otNavy!70,line width=0.7pt},
  plaque/.style={fill=otInk!25,draw=otInk!70,line width=0.6pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
OR = "otOrange!85!black"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = "cel,text=otNavy"
            else:
                stc = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, etiquettes=None, lignes=None):
    """Boîtes empilées reliées par des flèches ; items = [(texte, verte)] ou [(texte, verte, hauteur)] ;
    etiquettes : {i: texte ou (texte, style)} à droite de la flèche qui part de la boîte i ; lignes : notes sous la pile."""
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            e = ecart + (0.18 if etiquettes and i in etiquettes else 0)
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - e)});\n"
            if etiquettes and i in etiquettes:
                et = etiquettes[i]
                t_, st_ = et if isinstance(et, tuple) else (et, "legG")
                s += noeud(0.12, y - e / 2, t_, st_, "west")
            y -= e
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes)
    return s


def fl(x0, y0, x1, y1, coul, style="vec"):
    return f"\\draw[{style},{coul}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def boule(x, y, signe, r=0.18, couleur=None):
    """Petite sphère chargée, sans signe dessiné dessus (les flèches partent de son centre)."""
    c = couleur or (CP if signe > 0 else CN)
    return f"\\shade[ball color={c}] ({f(x)},{f(y)}) circle ({r});\n"


def cote(x0, x1, y, texte, st="legG", dessous=True, rep=(0.0, 0.0)):
    """Cote horizontale entre x0 et x1 à la hauteur y, traits de rappel en pointillés depuis rep."""
    s = (f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(rep[0])}) -- ({f(x0)},{f(y)}) "
         f"({f(x1)},{f(rep[1])}) -- ({f(x1)},{f(y)});\n")
    s += (f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(x0)},{f(y)}) -- "
          f"({f(x1)},{f(y)});\n")
    return s + noeud((x0 + x1) / 2, y - 0.06 if dessous else y + 0.06, texte, st, "north" if dessous else "south")


def signe_txt(x, y, sg, taille=10):
    c = "otRed!85" if sg > 0 else "otNavy!80"
    return (f"\\node[text={c},font=\\otRegular\\fontsize{{{taille}}}{{{taille}}}\\selectfont,inner sep=0pt] "
            f"at ({f(x)},{f(y)}) {{${'+' if sg > 0 else '-'}$}};\n")


# ====================================================================== quiz 1 : charges et loi de Coulomb
def frottement():
    s = "\\filldraw[fill=otOrange!14,draw=otOrange!70!black,line width=0.7pt,rounded corners=4pt] (0,0) rectangle (1.4,1.2);\n"
    for x, y in ((0.35, 0.35), (0.7, 0.85), (1.05, 0.4), (0.35, 0.9), (1.05, 0.9)):
        s += signe_txt(x, y, 1)
    s += "\\filldraw[fill=otNavy!8,draw=otInk!60,line width=0.7pt] (3.3,0.4) rectangle (5.8,0.8);\n"
    for x in (3.6, 4.1, 4.55, 5.0, 5.45):
        s += signe_txt(x, 0.6, -1)
    s += fl(1.55, 0.6, 3.15, 0.6, VD, "vecf")
    s += noeud(2.35, 0.68, "électrons", LV, "south")
    s += noeud(0.7, -0.1, "chiffon :\\\\chargé $+$", "leg", "north")
    s += noeud(4.55, 0.25, "règle : chargée $-$", "leg", "north")
    return s


FIGURES["a1_corrige"] = fig(frottement())


def influence():
    s = "\\filldraw[fill=cyan!8,draw=otInk!60,line width=0.7pt] (0,0.7) rectangle (1.9,1.0);\n"
    for x in (0.3, 0.75, 1.2, 1.65):
        s += signe_txt(x, 0.85, 1, 9)
    s += "\\draw[otInk!80,line width=1.4pt] (2.5,2.5) -- (4.2,2.5);\n"
    s += "\\draw[otInk!55,line width=0.5pt] (3.4,2.5) -- (3.25,1.4);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!60,line width=0.6pt] (2.85,0.3) rectangle (3.65,1.4);\n"
    for y in (0.5, 1.2):
        s += signe_txt(2.98, y, -1, 9) + signe_txt(3.52, y, 1, 9)
    s += fl(3.25, 0.85, 2.35, 0.85, VD)
    s += noeud(0.95, 0.6, "tige de verre", "leg", "north")
    s += noeud(3.25, 0.22, "feuille\\\\d'aluminium", "leg", "north")
    s += notes(0, -0.75, [("influence : $-$ près, $+$ loin", "legG"), ("la feuille est attirée", LV)])
    return s


FIGURES["a2_corrige"] = fig(influence())

FIGURES["a3_corrige"] = fig(pile([("perd des électrons : $q > 0$", False),
                                  (r"$q = N e = 5{,}0 \times 10^{9} \times 1{,}60 \times 10^{-19}$", False),
                                  (r"$q = 8{,}0 \times 10^{-10}$ C $= +0{,}80$ nC", True)], 6.0,
                                 etiquettes={1: r"$1$ nC $= 10^{-9}$ C"}))

_t, _w, _b = tableau([["", r"$|q_A q_B|$", r"$d^2$", "force"],
                      [r"$d \times 2$", r"$\times 1$", r"$\times 4$", r"$F/4$"],
                      [r"$q_A \times 3$", r"$\times 3$", r"$\times 1$", r"$3F$"],
                      [r"$d \div 3$", r"$\times 1$", r"$\div 9$", r"$9F$"],
                      [r"tout $\times 2$", r"$\times 4$", r"$\times 4$", r"$F$"]],
                     [1.9, 1.4, 1.2, 1.3], verts=[(i, 3) for i in range(1, 5)])
FIGURES["a4_corrige"] = fig(_t + noeud(-0.05, _b - 0.12, r"$F = k\,\dfrac{|q_A q_B|}{d^2}$", "legG", "north west"))

A5 = {"xA": 0.0, "xB": 3.0, "echelle_cm": 1.0, "F": 1.0}   # 1 cm dessiné = 1 cm réel ; forces de même longueur
POINTS["a5"] = A5


def a5(cor=False):
    xa, xb = A5["xA"], A5["xB"]
    s = boule(xa, 0, 1) + boule(xb, 0, -1)
    s += signe_txt(xa, 0.36, 1) + signe_txt(xb, 0.36, -1)
    s += noeud(xa - 0.2, -0.2, "$A$", "leg", "north east") + noeud(xb + 0.2, -0.2, "$B$", "leg", "north west")
    s += fl(xa, 0.85, xa + 0.8, 0.85, "otNavy", "vecf") + noeud(xa + 0.4, 0.9, r"$\vec u_{AB}$", "legN", "south")
    s += cote(xa, xb, -0.85, "$d = 3{,}0$ cm", rep=(-0.2, -0.2))
    if cor:
        L = A5["F"]
        s += fl(xa, 0, xa + L, 0, VD) + noeud(xa + L / 2, -0.1, r"$\vec F_{B/A}$", LV, "north")
        s += fl(xb, 0, xb - L, 0, VD) + noeud(xb - L / 2, -0.1, r"$\vec F_{A/B}$", LV, "north")
    return s


FIGURES["a5_enonce"] = fig(a5())
FIGURES["a5_corrige"] = fig(a5(cor=True) + notes(-0.4, -1.45, [("attraction, même valeur :", LV),
                                                                (r"$F = 1{,}2 \times 10^{-4}$ N", LV)]))


# ====================================================================== quiz 2 : gravitation (Mars, Phobos)
def astre(cx, cy, R, mars=False, nom=None, pos=None):
    if mars:
        s = f"\\shade[inner color=otOrange!30,outer color=otOrange!75!black] ({f(cx)},{f(cy)}) circle ({R});\n"
    else:
        s = f"\\shade[inner color=otSky,outer color=otNavy!45] ({f(cx)},{f(cy)}) circle ({R});\n"
    s += f"\\draw[otInk!50,line width=0.5pt] ({f(cx)},{f(cy)}) circle ({R});\n"
    if nom:
        s += noeud(*(pos or (cx, cy - R - 0.08)), nom, "leg", "north")
    return s


def b1():
    s = astre(0, 0, 0.9, nom="Terre")
    s += "\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.5pt] (4.45,-0.12) rectangle (4.69,0.12);\n"
    s += "\\draw[otInk!60,line width=1.0pt] (4.3,0) -- (4.45,0) (4.69,0) -- (4.84,0);\n"
    s += noeud(4.57, -0.22, "satellite", "leg", "north")
    s += fl(4.57, 0, 3.57, 0, VD) + noeud(4.07, 0.1, r"$\vec F_{T/S}$", LV, "south")
    s += fl(0, 0, 1.0, 0, VD) + noeud(1.02, 0.1, r"$\vec F_{S/T}$", LV, "south west")
    s += "\\fill[otInk] (0,0) circle (0.035);\n"
    s += notes(-0.9, -1.45, [(r"même valeur : $7{,}3 \times 10^{3}$ N ;", LV), ("sens opposés (actions réciproques)", "legG"),
                             ("tailles et distance non à l'échelle", "legG")])
    return s


FIGURES["b1_corrige"] = fig(b1())

B2 = {"R": 1.0, "d": 9.38 / 3.39}
POINTS["b2"] = B2


def b2():
    R, d = B2["R"], B2["d"]
    s = astre(0, 0, R, mars=True)
    s += "\\fill[otInk] (0,0) circle (0.035);\n" + noeud(-0.74, 0.74, "Mars", "leg", "south east")
    s += f"\\shade[ball color=otInk!40] ({f(d)},0) circle (0.09);\n"
    s += noeud(d, 0.13, "Phobos", "leg", "south")
    s += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({f(R)},0) -- ({f(d - 0.09)},0);\n"
    s += noeud((R + d) / 2, 0.06, "$h$", "legG", "south")
    s += cote(0, d, -1.3, "$d$ : entre les centres", LV, rep=(0.0, -0.1))
    s += noeud(-1.0, -1.95, "à l'échelle ; $h$ : altitude ; $d = R + h$", "legG", "north west")
    return s


FIGURES["b2_corrige"] = fig(b2())

FIGURES["b3_corrige"] = fig(pile([(r"$F = G\,\dfrac{M m}{d^2}$, $d$ en m", False, 0.95),
                                  (r"$M m = 6{,}87 \times 10^{39}\ \mathrm{kg^2}$", False),
                                  (r"$F = \dfrac{6{,}67 \times 10^{-11} \times 6{,}87 \times 10^{39}}{(9{,}38 \times 10^{6})^2}$", False, 1.05),
                                  (r"$F \approx 5{,}2 \times 10^{15}$ N", True)], 5.8))

FIGURES["b4_corrige"] = fig(pile([(r"1. distance au centre : $d = R + h$", False),
                                  (r"2. champ : $g = G M / d^2$", False),
                                  (r"3. force : $F = m g$", False),
                                  ("4. sens : vers le centre de Mars", True)], 5.6))

FIGURES["b5_corrige"] = fig(pile([(r"$g_0 = \dfrac{G M}{R^2} = 3{,}73\ \mathrm{N\cdot kg^{-1}}$", False, 0.95),
                                  (r"$F = 1\,025 \times 3{,}73 \approx 3{,}8 \times 10^{3}$ N", False),
                                  (r"à $300$ km : $\left(\dfrac{3\,390}{3\,690}\right)^2 = 0{,}84$", True, 0.95)], 5.8,
                                 lignes=[("masse inchangée : $1\\,025$ kg ;", "legG"),
                                         ("champ dirigé vers le centre de Mars", "legG")]))


# ====================================================================== quiz 3 : champ électrostatique, cartes
def c1():
    s = boule(0, 0, -1, 0.15)
    s += fl(0, 0, 0, 1.1, "otNavy") + noeud(0.12, 0.75, r"$\vec E$", "legN", "west")
    s += fl(0, 0, 0, -1.1, VD) + noeud(0.12, -0.75, r"$\vec F = -e\,\vec E$", LV, "west")
    s += noeud(-0.22, 0, "électron", "leg", "east")
    s += notes(-1.6, -1.4, [("charge négative :", LV), (r"$\vec F$ de sens opposé à $\vec E$", LV)])
    return s


FIGURES["c1_corrige"] = fig(c1())

DIP = [(1, -1.0, 0.0), (-1, 1.0, 0.0)]
C2 = {"M": (0.0, 1.0), "k": 1.4}


def ligne_par(x0, y0, charges, boite_=(-2.2, 2.2, -1.5, 2.2), pas=0.01):
    """Ligne de champ passant par (x0, y0) : intégration (point milieu) vers l'avant et vers l'arrière."""
    def suivre(sens):
        x, y, pts = x0, y0, []
        for _ in range(4000):
            ex, ey = champ(x, y, charges)
            n = hypot(ex, ey)
            xm, ym = x + sens * pas * ex / n / 2, y + sens * pas * ey / n / 2
            ex, ey = champ(xm, ym, charges)
            n = hypot(ex, ey)
            x, y = x + sens * pas * ex / n, y + sens * pas * ey / n
            pts.append((x, y))
            if not (boite_[0] < x < boite_[1] and boite_[2] < y < boite_[3]):
                break
            if any(hypot(x - cx, y - cy) < 0.24 for _, cx, cy in charges):
                break
        return pts
    return suivre(-1)[::-1] + [(x0, y0)] + suivre(1)


def c2():
    mx, my = C2["M"]
    k = C2["k"]
    brut = ligne_par(mx, my, DIP)
    im = brut.index((mx, my))
    pts = [brut[0]] + brut[im::-6][::-1] + brut[im + 6::6] + [brut[-1]]
    s = "\\draw[ligne] " + " -- ".join(f"({f(x)},{f(y)})" for x, y in pts) + ";\n"
    s += charge(-1.0, 0, 1) + charge(1.0, 0, -1)
    s += noeud(-1.0, -0.3, "$+q$", "leg", "north") + noeud(1.0, -0.3, "$-q$", "leg", "north")
    e1 = champ(mx, my, [DIP[0]])
    e2 = champ(mx, my, [DIP[1]])
    et = (e1[0] + e2[0], e1[1] + e2[1])
    POINTS["c2"] = {"E1": e1, "E2": e2, "E": et, "ligne": pts}
    s += f"\\draw[vecf,otMuted,dash pattern=on 3pt off 1.5pt] ({f(mx)},{f(my)}) -- ({f(mx + k * e1[0])},{f(my + k * e1[1])});\n"
    s += f"\\draw[vecf,otMuted,dash pattern=on 3pt off 1.5pt] ({f(mx)},{f(my)}) -- ({f(mx + k * e2[0])},{f(my + k * e2[1])});\n"
    s += fl(mx, my, mx + k * et[0], my + k * et[1], VD)
    s += noeud(mx + k * e1[0], my + k * e1[1], r"$\vec E_1$", "legG", "south west")
    s += noeud(mx + k * e2[0] - 0.03, my + k * e2[1], r"$\vec E_2$", "legG", "north east")
    s += noeud(mx + k * et[0] + 0.05, my + k * et[1], r"$\vec E$", LV, "west")
    s += f"\\fill[otInk] ({f(mx)},{f(my)}) circle (0.045);\n" + noeud(mx - 0.08, my + 0.08, "$M$", "leg", "south east")
    s += notes(-2.2, -1.05, [(r"en $M$ : un seul champ $\vec E = \vec E_1 + \vec E_2$", LV),
                             ("donc une seule ligne de champ", LV)])
    return s


FIGURES["c2_corrige"] = fig(c2())

FIGURES["c3_corrige"] = fig(pile([(r"$d = 5{,}0$ mm $= 5{,}0 \times 10^{-3}$ m", False),
                                  (r"$E = \dfrac{U}{d} = \dfrac{1\,500}{5{,}0 \times 10^{-3}}$", False, 1.0),
                                  (r"$E = 3{,}0 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$", True)], 5.4,
                                 lignes=[("champ uniforme entre les plaques", "legG")]))


def mini_condensateur(x0, y0):
    s = f"\\filldraw[plaque] ({f(x0)},{f(y0 + 1.2)}) rectangle ({f(x0 + 2.4)},{f(y0 + 1.3)});\n"
    s += f"\\filldraw[plaque] ({f(x0)},{f(y0)}) rectangle ({f(x0 + 2.4)},{f(y0 - 0.1)});\n"
    for x in (0.3, 0.9, 1.5, 2.1):
        s += signe_txt(x0 + x, y0 + 1.45, 1, 9) + signe_txt(x0 + x, y0 - 0.25, -1, 9)
        s += f"\\draw[ligne,-{{Stealth[length=1.6mm]}}] ({f(x0 + x)},{f(y0 + 1.16)}) -- ({f(x0 + x)},{f(y0 + 0.04)});\n"
    return s


def mini_radiale(cx, cy, R=0.85):
    s = charge(cx, cy, 1, r=0.16)
    for kk in range(8):
        a = radians(45 * kk + 22.5)
        s += (f"\\draw[ligne,-{{Stealth[length=1.6mm]}}] ({f(cx + 0.22 * cos(a))},{f(cy + 0.22 * sin(a))}) -- "
              f"({f(cx + R * cos(a))},{f(cy + R * sin(a))});\n")
    return s


def mini_dipole(cx, cy, e=0.5):
    s = f"\\begin{{scope}}[shift={{({f(cx)},{f(cy)})}},scale={e}]\n\\clip (-3.0,-1.7) rectangle (3.0,1.7);\n"
    s += lignes_dip(DIP, DIP[0], n=10, boite=(-3.0, 3.0, -1.7, 1.7))
    s += "\\end{scope}\n"
    s += charge(cx - e, cy, 1, r=0.14) + charge(cx + e, cy, -1, r=0.14)
    return s


def mini_sol(x0, y0):
    s = f"\\draw[otInk!70,line width=1.0pt] ({f(x0)},{f(y0)}) -- ({f(x0 + 2.4)},{f(y0)});\n"
    for i in range(12):
        x = x0 + 0.1 + 0.2 * i
        s += f"\\draw[otInk!50,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x - 0.12)},{f(y0 - 0.14)});\n"
    for x in (0.3, 0.9, 1.5, 2.1):
        s += f"\\draw[ligne,-{{Stealth[length=1.6mm]}}] ({f(x0 + x)},{f(y0 + 1.3)}) -- ({f(x0 + x)},{f(y0 + 0.06)});\n"
    return s


def c4():
    s = mini_condensateur(0, 2.5) + noeud(1.2, 2.1, "condensateur plan", LV, "north")
    s += mini_radiale(4.6, 3.1) + noeud(4.6, 2.1, "charge positive", LV, "north")
    s += mini_dipole(1.2, 0.55) + noeud(1.2, -0.3, "charges opposées", LV, "north")
    s += mini_sol(3.4, -0.05) + noeud(4.6, -0.3, "Terre, près du sol", LV, "north")
    return s


FIGURES["c4_corrige"] = fig(c4())

C5 = {"L": 4.0, "H": 1.8, "xs": (0.5, 1.1, 1.7, 2.3, 2.9, 3.5), "M": (1.4, 0.9), "N": (2.6, 1.15), "P": (4.27, 0.9),
      "bord": 0.9, "U": 600, "d_cm": 3.0}
POINTS["c5"] = C5


def c5(cor=False):
    L, H = C5["L"], C5["H"]
    s = f"\\filldraw[plaque] (0,{f(H)}) rectangle ({f(L)},{f(H + 0.15)});\n\\filldraw[plaque] (0,0) rectangle ({f(L)},-0.15);\n"
    for x in (0.3, 0.9, 1.5, 2.1, 2.7, 3.3, 3.9):
        s += signe_txt(x, H + 0.32, 1) + signe_txt(x, -0.32, -1)
    tete = ",-{Stealth[length=1.8mm]}" if cor else ""
    for x in C5["xs"]:
        s += f"\\draw[ligne{tete}] ({f(x)},{f(H - 0.03)}) -- ({f(x)},{f(0.03)});\n"
    b = C5["bord"]
    for sg, x in ((1, L), (-1, 0.0)):
        s += (f"\\draw[ligne{tete}] ({f(x)},{f(H - 0.03)}) .. controls ({f(x + sg * b)},{f(H - 0.25)}) and "
              f"({f(x + sg * b)},{f(0.25)}) .. ({f(x)},{f(0.03)});\n")
    s += f"\\draw[otMuted,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (-0.95,{f(H)}) -- (-0.95,0);\n"
    s += noeud(-1.0, H / 2, "$d$", "legG", "east")
    for nom, anc in (("M", "south"), ("N", "south"), ("P", "east")):
        x, y = C5[nom]
        s += f"\\fill[otInk] ({f(x)},{f(y)}) circle (0.045);\n"
        if anc == "east":
            s += noeud(x - 0.07, y, f"${nom}$", "leg", "east")
        else:
            s += noeud(x, y + 0.05, f"${nom}$", "leg", "south")
    if cor:
        for nom in ("M", "N"):
            x, y = C5[nom]
            s += fl(x, y, x, y - 0.6, VD, "vecf")
        x, y = C5["P"]
        s += fl(x, y, x, y - 0.25, VD, "vecf")
    return s


FIGURES["c5_enonce"] = fig(c5())
FIGURES["c5_corrige"] = fig(c5(cor=True) + notes(-1.2, -0.6, [(r"$E = U/d = 600/0{,}030 = 2{,}0 \times 10^{4}$ V/m", LV),
                                                             (r"même $\vec E$ en $M$ et $N$ ; plus faible en $P$", LV),
                                                             ("électron : force vers la plaque $+$", LV)], pas=0.6))


# ====================================================================== épreuve : la sphère du générateur
EX = {"R": 0.6, "d": 1.8, "echelle": 0.03}   # 1 cm réel = 0,03 cm dessiné : R = 20 cm, d = 60 cm
POINTS["ex"] = EX


def sphere(x=0.0, y=0.0, R=0.6, plus=True):
    s = f"\\shade[ball color=otInk!18] ({f(x)},{f(y)}) circle ({R});\n"
    s += f"\\draw[otInk!55,line width=0.5pt] ({f(x)},{f(y)}) circle ({R});\n"
    if plus:
        for kk in range(6):
            a = radians(60 * kk)
            s += signe_txt(x + 0.62 * R * cos(a), y + 0.62 * R * sin(a), 1, 9)
    return s


def ex_enonce():
    R, d = EX["R"], EX["d"]
    s = "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] (-0.7,-2.4) rectangle (0.7,-2.25);\n"
    s += "\\filldraw[fill=otInk!10,draw=otInk!60,line width=0.5pt] (-0.15,-2.25) rectangle (0.15,-0.57);\n"
    s += sphere(0, 0, R)
    s += f"\\draw[otInk!45,line width=0.8pt] ({f(d)},-0.1) -- ({f(d)},-2.25);\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] ({f(d - 0.35)},-2.4) rectangle ({f(d + 0.35)},-2.25);\n"
    s += f"\\shade[ball color=otInk!30] ({f(d)},0) circle (0.1);\n"
    s += cote(0, d, 1.0, "$d = 60$ cm", dessous=False, rep=(EX["R"] + 0.04, 0.15))
    s += _cours.leader(-0.45, 0.4, -0.95, 0.75, "sphère :\\\\$Q$, $R$, $M_s$", "east")
    s += _cours.leader(-0.15, -1.5, -0.95, -1.5, "colonne\\\\isolante", "east")
    s += _cours.leader(d + 0.08, -0.06, d + 0.45, -0.45, "boule :\\\\$q$, $m$", "west")
    return s


FIGURES["ex_enonce"] = fig(ex_enonce())


def x1():
    s = sphere(0, 0, 0.7)
    s += "\\filldraw[fill=otInk!10,draw=otInk!60,line width=0.5pt] (-1.0,-2.3) rectangle (1.0,-1.75);\n"
    s += noeud(0, -2.025, "générateur", "cel")
    s += fl(0, -0.75, 0, -1.7, VD, "vecf")
    s += noeud(0.12, -1.22, "électrons retirés", LV, "west")
    s += notes(-1.0, -2.5, [("moins d'électrons que de protons :", LV), ("$Q > 0$", LV)])
    return s


FIGURES["x1_corrige"] = fig(x1())

FIGURES["x2_corrige"] = fig(pile([(r"$Q = 6{,}0$ µC $= 6{,}0 \times 10^{-6}$ C", False),
                                  (r"$N = \dfrac{|Q|}{e} = \dfrac{6{,}0 \times 10^{-6}}{1{,}60 \times 10^{-19}}$", False, 1.05),
                                  (r"$N = 3{,}75 \times 10^{13}$ électrons", True)], 5.4))


def x3():
    R, d = EX["R"], EX["d"]
    s = sphere(0, 0, R, plus=False)
    s += f"\\shade[ball color=otInk!30] ({f(d)},0) circle (0.1);\n"
    s += fl(d, 0, d + 0.9, 0, VD) + noeud(d + 0.45, 0.1, r"$\vec F_{S/b}$", LV, "south")
    s += fl(0, 0, -0.9, 0, VD) + noeud(-0.92, 0.1, r"$\vec F_{b/S}$", LV, "south east")
    s += "\\fill[otInk] (0,0) circle (0.035);\n"
    s += noeud(0, -R - 0.08, "sphère ($Q > 0$)", "leg", "north") + noeud(d, -0.18, "boule ($q > 0$)", "leg", "north")
    s += notes(-1.0, -1.2, [(r"répulsion : $F = 3{,}0 \times 10^{-4}$ N", LV), ("même valeur, sens opposés", "legG")])
    return s


FIGURES["x3_corrige"] = fig(x3())

_t, _w, _b = tableau([["force sur la boule", "valeur (N)"],
                      ["poids (Terre)", r"$3{,}9 \times 10^{-3}$"],
                      ["électrique (sphère)", r"$3{,}0 \times 10^{-4}$"],
                      ["gravitation (sphère)", r"$1{,}1 \times 10^{-13}$"]],
                     [3.5, 2.4], verts=[(3, 1)])
FIGURES["x4_corrige"] = fig(_t + notes(-0.05, _b - 0.12, [(r"$F_e / F_g \approx 3 \times 10^{9}$ : la gravitation", LV),
                                                         ("entre sphère et boule est négligeable", LV),
                                                         (r"$F_e$ est $13$ fois plus faible que $P$", "legG")]))

FIGURES["x5_corrige"] = fig(pile([(r"$E = k\,\dfrac{|Q|}{d^2}$ (charge au centre)", False, 0.95),
                                  (r"$E = \dfrac{9{,}0 \times 10^{9} \times 6{,}0 \times 10^{-6}}{0{,}60^2}$", False, 1.05),
                                  (r"$E = 1{,}5 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$", True)], 5.6,
                                 lignes=[(r"contrôle : $F = q E = 3{,}0 \times 10^{-4}$ N", "legG")]))


def x6():
    R, d = EX["R"], EX["d"]
    s = sphere(0, 0, R)
    s += boule(d, 0, -1, 0.1)
    s += fl(d, 0, d + 0.85, 0, "otNavy") + noeud(d + 0.45, 0.1, r"$\vec E$", "legN", "south")
    s += fl(d, 0, d - 0.85, 0, VD) + noeud(d - 0.45, 0.1, r"$\vec F$", LV, "south")
    s += noeud(d, -0.16, "électron", "leg", "north")
    s += notes(-0.6, -0.95, [(r"$\vec F = -e\,\vec E$ : vers la sphère", LV),
                             (r"$F = e E = 2{,}4 \times 10^{-14}$ N", "legG")])
    return s


FIGURES["x6_corrige"] = fig(x6())

X7 = {"R": 0.5, "Rl": 2.7, "n": 8, "A": 1.2, "B": 2.4, "EA": 1.0}
POINTS["x7"] = X7


def x7(cor=False):
    s = sphere(0, 0, X7["R"], plus=False)
    for kk in range(X7["n"]):
        a = radians(360 / X7["n"] * kk + 180 / X7["n"])
        s += (f"\\draw[ligne,-{{Stealth[length=1.8mm]}}] ({f(0.56 * cos(a))},{f(0.56 * sin(a))}) -- "
              f"({f(X7['Rl'] * cos(a))},{f(X7['Rl'] * sin(a))});\n")
    for nom in ("A", "B"):
        x = X7[nom]
        s += f"\\fill[otInk] ({f(x)},0) circle (0.045);\n" + noeud(x, -0.07, f"${nom}$", "leg", "north")
    if cor:
        ea = X7["EA"]
        eb = ea * (X7["A"] / X7["B"]) ** 2
        s += fl(X7["A"], 0, X7["A"] + ea, 0, VD, "vecf") + noeud(X7["A"] + ea / 2, 0.06, r"$\vec E_A$", LV, "south")
        s += fl(X7["B"], 0, X7["B"] + eb, 0, VD, "vecf") + noeud(X7["B"] + 0.05, 0.06, r"$\vec E_B$", LV, "south west")
    return s


FIGURES["x7_enonce"] = fig(x7())
FIGURES["x7_corrige"] = fig(x7(cor=True) + notes(-2.7, -2.85, [(r"$B$ deux fois plus loin : $E_B = E_A/4$", LV),
                                                              ("lignes plus écartées en $B$", "legG")], pas=0.6))

FIGURES["x8_corrige"] = fig(pile([(r"$F$ proportionnelle à $\dfrac{1}{d^2}$", False, 0.95),
                                  (r"$F$ divisée par $4 = 2^2$ : $d$ doublée", False),
                                  (r"$d' = 2 \times 0{,}60 = 1{,}20$ m", True)], 5.4,
                                 lignes=[(r"contrôle : $F' = 7{,}5 \times 10^{-5}$ N $= F/4$", "legG")]))
