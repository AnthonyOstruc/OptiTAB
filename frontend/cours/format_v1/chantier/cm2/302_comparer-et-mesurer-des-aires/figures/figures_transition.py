# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), poly(), grid(),
rectangle(), cases(), L_SHAPE, OR du chapitre). Les carreaux et les aires dessinés sont recomptés ici (TRX) et
recontrôlés dans verif_transition_302.py. Le dictionnaire C du chapitre n'est pas modifié."""
from fractions import Fraction as _Q

TRX = {}
_G = "otGreenDark"


def _bord(L, w, h, s, c, x0=0, y0=0, lw="1pt"):
    L.append(rf"\draw[{c},line width={lw}] ({x0},{y0}) rectangle ({x0 + w * s:.3f},{y0 + h * s:.3f});")


# ====================================================================== COURS
def cours_superposer():
    L, s = [], .6
    cases(L, 2, 2, s, colore=lambda i, j: "otGreen!30")
    _bord(L, 2, 2, s, _G)
    L.append(node(.6, -.35, "A", _G))
    cases(L, 3, 2, s, x0=2.0, colore=lambda i, j: "otSky")
    _bord(L, 3, 2, s, "otNavy", 2.0)
    L.append(node(2.9, -.35, "B", "otNavy"))
    cases(L, 3, 2, s, x0=4.6, colore=lambda i, j: "otGreen!30" if i < 2 else "otOrange!30")
    _bord(L, 3, 2, s, "otNavy", 4.6)
    L.append(node(5.5, -.35, "A posé sur B", "otInk"))
    L.append(node(3.5, -1.0, r"une bande de B reste libre : B a la plus grande aire", _G))
    TRX["cours_superposer"] = (4, 6)
    return tikz(L)


def cours_decouper():
    L, s = [], .7
    par = [(0, 0), (4 * s, 0), (5 * s, 2 * s), (1 * s, 2 * s)]
    L.append(poly(par, "otNavy", "otSky"))
    L.append(poly([(0, 0), (1 * s, 0), (1 * s, 2 * s)], OR, "otOrange!30"))
    L.append(rf"\draw[{OR},dashed,line width=.8pt] ({1 * s},0)--({1 * s},{2 * s});")
    L.append(rf"\draw[otMuted,line width=.8pt,-{{Stealth[length=2mm]}}] ({5 * s + .2},{s})--({5 * s + 1.0},{s});")
    x0 = 5 * s + 1.3
    # le reste du parallélogramme garde son bord oblique ; le triangle vient le compléter
    L.append(poly([(x0, 0), (x0 + 3 * s, 0), (x0 + 4 * s, 2 * s), (x0, 2 * s)], "otNavy", "otSky"))
    L.append(poly([(x0 + 3 * s, 0), (x0 + 4 * s, 0), (x0 + 4 * s, 2 * s)], OR, "otOrange!30"))
    L.append(rf"\draw[{_G},line width=1pt] ({x0},0) rectangle ({x0 + 4 * s:.3f},{2 * s:.3f});")
    L.append(node(3.4, -.5, r"on déplace le triangle : un rectangle de même aire", _G))
    TRX["cours_decouper"] = 4 * 2
    return tikz(L)


def cours_demi():
    L, s, n = [], .7, 3
    L.append(poly([(0, 0), (n * s, 0), (0, n * s)], _G, "otGreen!25"))
    L += grid(n, n, s)
    L.append(poly([(0, 0), (n * s, 0), (0, n * s)], _G, "none"))
    entiers = [(i, j) for i in range(n) for j in range(n) if i + j + 1 <= n - 0 and i + j + 2 <= n]
    demis = [(i, j) for i in range(n) for j in range(n) if i + j == n - 1]
    L.append(node(n * s + .3, 1.3, rf"${len(entiers)}$ carreaux entiers", _G, "anchor=west"))
    L.append(node(n * s + .3, .8, rf"${len(demis)}$ demi-carreaux", OR, "anchor=west"))
    L.append(node(n * s + .3, .2, rf"aire : ${len(entiers)}+{len(demis)}\div2=4{{,}}5$ u", _G, "anchor=west"))
    TRX["cours_demi"] = (len(entiers), len(demis), len(entiers) + _Q(len(demis), 2))
    return tikz(L)


def cours_L():
    L, s = [], .32
    # méthode 1 : rectangle moins le coin
    L.append(rectangle(0, 0, 8 * s, 6 * s, "otNavy", "otSky"))
    L.append(rf"\draw[{OR},dashed,line width=1pt,fill=otOrange!25] ({5 * s:.2f},{4 * s:.2f}) rectangle ({8 * s:.2f},{6 * s:.2f});")
    L.append(node(4 * s, -.35, r"$8\times6-3\times2=42$", _G))
    # méthode 2 : deux rectangles
    x0 = 3.4
    L.append(rectangle(x0, 0, 8 * s, 4 * s, _G, "otGreen!25"))
    L.append(rectangle(x0, 4 * s, 5 * s, 2 * s, "otNavy", "otSky"))
    L.append(node(x0 + 4 * s, -.35, r"$8\times4+5\times2=42$", _G))
    L.append(node(3.0, -.95, r"deux chemins, la même aire : $42$ m$^2$", _G))
    TRX["cours_L"] = (8 * 6 - 3 * 2, 8 * 4 + 5 * 2)
    return tikz(L)


def cours_conversion():
    L, c = [], 1.5
    for k in range(3):
        L.append(rectangle(k * (c + .15), 0, c, c, "otNavy", "otSky"))
        L.append(node(k * (c + .15) + c / 2, c / 2, r"$1$ dm$^2$", "otNavy"))
    x0 = 3 * (c + .15)
    cases(L, 10, 2, c / 10, x0=x0, colore=lambda i, j: "otGreen!30")
    L.append(node(x0 + c / 2, c / 5 + .35, r"$20$ cm$^2$", _G))
    L.append(node(3.3, -.45, r"$3{,}2$ dm$^2$ $=300$ cm$^2+20$ cm$^2=320$ cm$^2$", _G))
    TRX["cours_conversion"] = 3 * 100 + 20
    return tikz(L)


def cours_unite4():
    L, s = [], .55
    cellules = [(0, 0), (1, 0), (2, 0), (0, 1), (0, 2)]
    for (i, j) in cellules:
        x, y = i * 2 * s, j * 2 * s
        L.append(rectangle(x, y, 2 * s, 2 * s, "otNavy", "otSky"))
        L.append(rf"\draw[otMuted,dashed,line width=.4pt] ({x + s:.2f},{y:.2f})--({x + s:.2f},{y + 2 * s:.2f});")
        L.append(rf"\draw[otMuted,dashed,line width=.4pt] ({x:.2f},{y + s:.2f})--({x + 2 * s:.2f},{y + s:.2f});")
    L.append(node(3.6, 2.2, r"un carreau $=4$ cm$^2$", "otNavy", "anchor=west"))
    L.append(node(3.6, 1.6, r"$5$ carreaux : $5\times4=20$ cm$^2$", _G, "anchor=west"))
    TRX["cours_unite4"] = len(cellules) * 4
    return tikz(L)


def cours_m2():
    L, s = [], .3
    cases(L, 10, 10, s, colore=lambda i, j: "otGreen!40" if (i, j) == (0, 9) else None)
    _bord(L, 10, 10, s, "otNavy")
    L.append(node(10 * s + .3, 2.4, r"$1$ m$^2$ : $10$ rangées de $10$ dm$^2$", "otNavy", "anchor=west"))
    L.append(node(10 * s + .3, 1.8, r"$1$ m$^2=100$ dm$^2$", _G, "anchor=west"))
    L.append(node(10 * s + .3, 1.2, r"en vert : $1$ dm$^2$", _G, "anchor=west"))
    TRX["cours_m2"] = 10 * 10
    return tikz(L)


for _nom in ("cours_superposer", "cours_decouper", "cours_demi", "cours_L", "cours_conversion", "cours_unite4", "cours_m2"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉ (aucune réponse, pas de vert)
def tr4076_enonce():
    L = [r"\draw[otNavy,line width=.7pt,dash pattern=on 1.5pt off 1pt,fill=otOrange!20] (0,0) rectangle (.7,.9);",
         node(.35, -.35, "timbre", "otNavy"),
         rectangle(1.8, 0, 1.4, 1.4, "otNavy", "otSky"),
         node(2.5, -.35, "dalle", "otNavy"),
         rectangle(4.3, 0, 3.0, 2.0, "otNavy", "white"),
         r"\draw[otNavy,line width=1.6pt] (5.3,0)--(5.9,0);",
         r"\draw[white,line width=1.2pt] (5.35,0)--(5.85,0);",
         node(5.8, -.35, "sol d'une salle", "otNavy"),
         node(3.6, 2.5, r"cm$^2$, dm$^2$ ou m$^2$ ?", "otNavy")]
    TRX["4076_enonce"] = 3
    return tikz(L)


FIGURES["tr4076_enonce"] = tr4076_enonce()


# ====================================================================== CORRIGÉS
def tr4078_q3_corrige():
    L, s = [], .6
    cases(L, 3, 2, s, colore=lambda i, j: "otGreen!30" if i < 2 else "otOrange!30")
    _bord(L, 3, 2, s, "otNavy")
    L.append(node(.9, -.35, "A", "otNavy"))
    x0 = 3.0
    cases(L, 2, 2, s, x0=x0, colore=lambda i, j: "otGreen!30")
    cases(L, 2, 1, s, x0=x0, y0=2 * s, colore=lambda i, j: "otOrange!30")
    _bord(L, 2, 3, s, "otNavy", x0)
    L.append(node(x0 + .6, -.35, "A découpée", "otNavy"))
    L.append(node(2.3, -1.0, r"$6$ carreaux avant et après : la même aire", _G))
    TRX["4078_q3"] = (3 * 2, 2 * 2 + 2 * 1)
    return tikz(L)


def tr4085_q3_corrige():
    L, s = [], .7
    cases(L, 4, 1, s, colore=lambda i, j: "otGreen!30")
    cases(L, 2, 1, s, y0=s, colore=lambda i, j: "otOrange!30")
    L.append(poly([(0, 0), (4 * s, 0), (4 * s, s), (2 * s, s), (2 * s, 2 * s), (0, 2 * s)], "otNavy", "none"))
    L.append(node(4 * s + .3, .35, r"bande : $4\times1=4$ cm$^2$", _G, "anchor=west"))
    L.append(node(4 * s + .3, 1.05, r"pièce : $2\times1=2$ cm$^2$", OR, "anchor=west"))
    L.append(node(2.4, -.45, r"aire de A : $4+2=6$ cm$^2$", _G))
    TRX["4085_q3"] = 4 + 2
    return tikz(L)


def tr4074_q3_corrige():
    L, s = [], .9
    L.append(rectangle(0, 0, 2 * s, 2 * s, "otNavy", "otSky"))
    L.append(rf"\draw[otMuted,dashed,line width=.5pt] ({s},0)--({s},{2 * s});")
    L.append(rf"\draw[otMuted,dashed,line width=.5pt] (0,{s})--({2 * s},{s});")
    L.append(node(2 * s + .3, 1.35, r"un carreau $=4$ cm$^2$", "otNavy", "anchor=west"))
    L.append(node(2 * s + .3, .75, r"$8$ carreaux : $8\times4=32$ cm$^2$", _G, "anchor=west"))
    TRX["4074_q3"] = 8 * 4
    return tikz(L)


def tr4083_q3_corrige():
    L, u = [], .28
    L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({24 * u + .4:.2f},0);")
    for v in range(0, 25, 2):
        L.append(rf"\draw[otNavy,line width=.5pt] ({v * u:.2f},-.08)--({v * u:.2f},.08);")
        if v % 4 == 0:
            L.append(node(round(v * u, 3), -.35, f"${v}$", "otMuted", r"font=\small"))
    L.append(rf"\draw[{_G},line width=3pt,opacity=.6] ({8 * u:.2f},0)--({21 * u:.2f},0);")
    for v, t in [(8, "$8$"), (21, "$21$")]:
        L.append(node(round(v * u, 3), .4, t, _G))
    L.append(rf"\fill[{OR}] ({14 * u:.2f},0) circle (2.4pt);")
    L.append(node(round(14 * u, 3), .85, r"$14$ ?", OR))
    L.append(node(3.4, -.95, r"l'aire est entre $8$ u et $21$ u : $14$ u n'est pas prouvé", _G))
    TRX["4083_q3"] = (8, 21, 8 < 14 < 21)
    return tikz(L)


def tr4077_q1_corrige():
    L, s = [], .35
    cases(L, 8, 6, s, colore=lambda i, j: "otOrange!30" if (i >= 5 and j >= 4) else "otGreen!25")
    L.append(poly([(x * s, y * s) for x, y in L_SHAPE], _G, "none"))
    L.append(rf"\draw[{OR},dashed,line width=.9pt] ({5 * s:.2f},{4 * s:.2f}) rectangle ({8 * s:.2f},{6 * s:.2f});")
    L.append(node(8 * s + .3, 1.5, r"$8\times6=48$ m$^2$", "otNavy", "anchor=west"))
    L.append(node(8 * s + .3, .9, r"coin : $3\times2=6$ m$^2$", OR, "anchor=west"))
    L.append(node(8 * s + .3, .3, r"$48-6=42$ m$^2$", _G, "anchor=west"))
    TRX["4077_q1"] = 8 * 6 - 3 * 2
    return tikz(L)


def tr4078_q2_corrige():
    L, s = [], .6
    cases(L, 3, 2, s, colore=lambda i, j: "otGreen!30")
    _bord(L, 3, 2, s, _G)
    L.append(node(.9, -.35, "A", _G))
    L.append(rf"\draw[otMuted,line width=.8pt,-{{Stealth[length=2mm]}}] (2.1,.6) to[out=30,in=150] (3.1,.6);")
    L.append(node(2.6, 1.05, "on tourne", "otMuted", r"font=\small"))
    cases(L, 2, 3, s, x0=3.4, colore=lambda i, j: "otGreen!30")
    _bord(L, 2, 3, s, _G, 3.4)
    L.append(node(4.0, -.35, "A tournée", _G))
    L.append(node(2.4, -1.0, r"toujours $6$ carreaux : tourner conserve l'aire", _G))
    TRX["4078_q2"] = (3 * 2, 2 * 3)
    return tikz(L)


def tr4076_q3_corrige():
    L, c = [], 1.4
    for k in range(2):
        L.append(rectangle(k * (c + .15), 0, c, c, "otNavy", "otSky"))
        L.append(node(k * (c + .15) + c / 2, c / 2, r"$1$ dm$^2$", "otNavy"))
    x0 = 2 * (c + .15)
    cases(L, 10, 7, c / 10, x0=x0, colore=lambda i, j: "otGreen!30")
    L.append(node(x0 + c / 2, .7 * c + .35, r"$70$ cm$^2$", _G))
    L.append(node(2.3, -.45, r"$2{,}7$ dm$^2$ $=200$ cm$^2+70$ cm$^2=270$ cm$^2$", _G))
    TRX["4076_q3"] = 2 * 100 + 70
    return tikz(L)


def tr4093_q1_corrige():
    L, s = [], 1.0
    cases(L, 2, 2, s, colore=lambda i, j: "otGreen!25")
    _bord(L, 2, 2, s, "otNavy", lw="1.4pt")
    L.append(node(1.0, 2.3, r"$1$ m$^2$", "otNavy"))
    L.append(node(.5, .5, r"$50$ cm", _G, r"font=\small"))
    L.append(node(2.3, 1.5, r"une dalle : $50\times50=2\,500$ cm$^2$", _G, "anchor=west"))
    L.append(node(2.3, .9, r"$4$ dalles dans $1$ m$^2$ : $0{,}25$ m$^2$ chacune", _G, "anchor=west"))
    L.append(node(2.3, .3, r"terrasse : $4\times3=12$ m$^2$", "otNavy", "anchor=west"))
    TRX["4093_q1"] = (50 * 50, _Q(10000, 2500), 4 * 3)
    return tikz(L)


def tr4093_q3_corrige():
    L = []
    for k in range(10):
        x, y = (k % 5) * 1.05, -(k // 5) * .8
        L.append(rectangle(x, y, .9, .6, _G if k < 9 else OR, "otGreen!20" if k < 9 else "otOrange!25"))
        L.append(node(x + .45, y + .3, "$5$", _G if k < 9 else OR, r"font=\small"))
    L.append(node(2.6, -1.3, r"$10$ boîtes : $50$ dalles ; $50-48=2$ dalles restent", _G))
    L.append(node(2.6, -1.85, r"$9$ boîtes, $45$ dalles : pas assez", OR))
    TRX["4093_q3"] = (-(-48 // 5), 10 * 5 - 48)
    return tikz(L)


for _nom in ("tr4078_q3_corrige", "tr4085_q3_corrige", "tr4074_q3_corrige", "tr4083_q3_corrige", "tr4077_q1_corrige",
             "tr4078_q2_corrige", "tr4076_q3_corrige", "tr4093_q1_corrige", "tr4093_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
