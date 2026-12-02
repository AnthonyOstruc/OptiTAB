# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), polygon(),
barre(), COUL, OR du chapitre). Toutes les mesures dessinées sont recalculées ici en fractions exactes (TRX) et
recontrôlées dans verif_transition_301.py. Le dictionnaire C du chapitre n'est pas modifié."""
import math as _m
from fractions import Fraction as _Q

TRX = {}
_G = "otGreenDark"


def table_conv(unites, lignes, notes=(), cw=.82):
    """Tableau de conversion : lignes = (étiquette, {unité: chiffre}, couleur)."""
    L, h = [], .58
    for j, u in enumerate(unites):
        L.append(rf"\fill[otSky] ({j * cw:.2f},0) rectangle ({(j + 1) * cw:.2f},{h});")
        L.append(rf"\node[text=otNavy] at ({(j + .5) * cw:.2f},{h / 2}) {{{u}}};")
    for i, (et, ch, c) in enumerate(lignes):
        y = -(i + 1) * h
        for j, u in enumerate(unites):
            L.append(rf"\draw[otRule,line width=.5pt] ({j * cw:.2f},{y:.2f}) rectangle ({(j + 1) * cw:.2f},{y + h:.2f});")
            if u in ch:
                L.append(rf"\node[text={c},font=\large] at ({(j + .5) * cw:.2f},{y + h / 2:.2f}) {{${ch[u]}$}};")
        L.append(rf"\node[anchor=east,text={c}] at (-.12,{y + h / 2:.2f}) {{{et}}};")
    L.append(rf"\draw[otNavy,line width=.8pt] (0,{h}) rectangle ({len(unites) * cw:.2f},{-len(lignes) * h:.2f});")
    for k, (s, c) in enumerate(notes):
        L.append(rf"\node[anchor=north west,text={c}] at (0,{-len(lignes) * h - .15 - .55 * k:.2f}) {{{s}}};")
    return tikz(L)


def deux_barres(items, u, notes=(), h=.5):
    """items : (valeur, texte à gauche, code couleur v/b/o) ; barres alignées à gauche, longueurs proportionnelles."""
    L = []
    for i, (v, t, c) in enumerate(items):
        f, d = COUL[c]
        y = -i * .8
        L.append(rf"\filldraw[fill={f},draw={d},line width=.7pt] (0,{y:.2f}) rectangle ({v * u:.3f},{y + h:.2f});")
        L.append(rf"\node[anchor=east,text={d}] at (-.12,{y + h / 2:.2f}) {{{t}}};")
    yb = -(len(items) - 1) * .8
    for k, (s, c) in enumerate(notes):
        L.append(rf"\node[anchor=north west,text={c}] at (0,{yb - .2 - .55 * k:.2f}) {{{s}}};")
    return tikz(L)


# ====================================================================== COURS
LONG = ["km", "hm", "dam", "m", "dm", "cm", "mm"]
MASSE = ["kg", "hg", "dag", "g", "dg", "cg", "mg"]
CONT = ["L", "dL", "cL", "mL"]


def cours_conv_long():
    TRX["cours_conv_long"] = _Q(12, 10) * 1000
    return table_conv(LONG, [(r"$1{,}2$ km", {"km": "1", "hm": "2", "dam": "0", "m": "0"}, _G)],
                      [(r"$1{,}2$ km $=1\,200$ m : chaque unité vaut dix fois la suivante", _G)])


def cours_conv_masse():
    TRX["cours_conv_masse"] = _Q(25, 10) * 1000
    return table_conv(MASSE, [(r"$2{,}5$ kg", {"kg": "2", "hg": "5", "dag": "0", "g": "0"}, _G)],
                      [(r"$2{,}5$ kg $=2\,500$ g", _G)])


def cours_conv_cont():
    TRX["cours_conv_cont"] = (_Q(15, 10) * 100, _Q(15, 10) * 1000)
    return table_conv(CONT, [(r"$1{,}5$ L", {"L": "1", "dL": "5", "cL": "0", "mL": "0"}, _G)],
                      [(r"$1{,}5$ L $=150$ cL $=1\,500$ mL", _G)], cw=.95)


def cours_carre():
    TRX["cours_carre"] = 4 * 5
    return tikz(polygon([(0, 0), (5, 0), (5, 5), (0, 5)], [5, 5, 5, 5], .5, True, result=r"carré : $4\times5=20$ cm"))


def cours_couper():
    TRX["cours_couper"] = (200 - 50, (200 - 50) // 3)
    return barre([(50, r"$50$", "o"), (50, r"$50$", "v"), (50, r"$50$", "v"), (50, r"$50$", "v")], .028,
                 r"ruban : $2$ m $=200$ cm", [(r"on coupe $50$ cm (orange), puis $150\div3=50$ cm", _G)])


def cours_comparer():
    TRX["cours_comparer"] = sorted([800, 750, 820])
    return deux_barres([(800, r"$0{,}8$ m", "b"), (750, r"$75$ cm", "b"), (820, r"$820$ mm", "b")], .006,
                       [(r"en mm : $750<800<820$", _G)])


for _nom in ("cours_conv_long", "cours_conv_masse", "cours_conv_cont", "cours_carre", "cours_couper", "cours_comparer"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr4053_enonce():
    L = [r"\filldraw[fill=otOrange!30,draw=otNavy,line width=.7pt] (0,0) rectangle (2.2,.25);",
         r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (2.2,0)--(2.55,.125)--(2.2,.25)--cycle;",
         node(1.27, -.45, "crayon", "otNavy"),
         r"\filldraw[fill=otOrange!40,draw=otNavy,line width=.7pt] (4.1,.15) circle (.45);",
         r"\draw[otNavy,line width=.8pt] (4.1,.6)--(4.15,.85);",
         node(4.1, -.6, "pomme", "otNavy"),
         r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (5.9,-.3)--(5.9,.55)--(6.05,.75)--(6.05,.95)--(6.35,.95)--(6.35,.75)--(6.5,.55)--(6.5,-.3)--cycle;",
         node(6.2, -.6, "gourde", "otNavy"),
         node(3.3, 1.45, r"quelle mesure est plausible ?", "otNavy")]
    TRX["4053_enonce"] = 3
    return tikz(L)


def tr4060_enonce():
    L, u = [], 6.0 / 1580
    xs = [0, 1200, 1500, 1580]
    noms = [r"$1{,}2$ km", r"$3$ hm", r"$8$ dam"]
    cols = ["otSky", "otGreen!20", "otOrange!25"]
    for k in range(3):
        a, b = xs[k] * u, xs[k + 1] * u
        L.append(rf"\filldraw[fill={cols[k]},draw=otNavy,line width=.7pt] ({a:.3f},0) rectangle ({b:.3f},.55);")
        L.append(rf"\node[anchor=south,text=otNavy] at ({(a + b) / 2:.3f},{.65 + (.45 if k == 2 else 0):.2f}) {{{noms[k]}}};")
    L.append(node(3.0, -.45, r"trois tronçons bout à bout", "otMuted"))
    TRX["4060_enonce"] = (1200, 300, 80)
    return tikz(L)


def tr4063_enonce():
    L = []
    for i, t in enumerate([r"$450$ mg", r"$6$ dg", r"$55$ cg"]):
        x = i * 2.2
        L.append(rf"\filldraw[fill=otOrange!20,draw=otNavy,line width=.7pt,rounded corners=4pt] ({x},0) rectangle ({x + 1.6},1.4);")
        L.append(rf"\draw[otNavy,line width=.7pt] ({x},1.15)--({x + 1.6},1.15);")
        L.append(node(x + .8, .55, t, "otInk"))
    L.append(node(3.0, -.45, r"trois sachets de graines", "otMuted"))
    TRX["4063_enonce"] = (450, 6, 55)
    return tikz(L)


for _nom in ("tr4053_enonce", "tr4060_enonce", "tr4063_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr4053_q3_corrige():
    L, u = [], .085
    L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({80 * u + .4:.2f},0);")
    for v in range(0, 81, 10):
        L.append(rf"\draw[otNavy,line width=.6pt] ({v * u:.2f},-.1)--({v * u:.2f},.1);")
        L.append(node(round(v * u, 3), -.4, f"${v}$", "otMuted", r"font=\small"))
    for v, t, c, dy in [(8, r"estimation $8$ m", "otNavy", .9), (7.8, r"$7{,}8$ m : proche", _G, .35), (78, r"$78$ m : dix fois trop", OR, .35)]:
        L.append(rf"\fill[{c}] ({v * u:.3f},0) circle (2.3pt);")
        L.append(rf"\node[anchor=south,text={c}] at ({v * u:.3f},{dy}) {{{t}}};")
    L.append(node(3.4, -1.0, r"longueurs en mètres", "otMuted"))
    TRX["4053_q3"] = (abs(_Q(78, 10) - 8) < 1, 78 > 8 * 5)
    return tikz(L)


def tr4054_q2_corrige():
    TRX["4054_q2"] = _Q(52, 10)
    return barre([(10, r"$1$ cm", "v")] * 5 + [(2, "", "o")], .11, r"$52$ mm", [(r"$5$ cm et $2$ mm, soit $5{,}2$ cm", _G)])


def tr4054_q3_corrige():
    TRX["4054_q3"] = 56 - 52
    return deux_barres([(52, r"$52$ mm", "b"), (56, r"$5{,}6$ cm $=56$ mm", "v")], .09,
                       [(r"$56-52=4$ mm de plus", _G)])


def tr4058_q1_corrige():
    p = [(0, 0), (6, 0), (2.25, _m.sqrt(16 - 2.25 ** 2))]
    TRX["4058_q1"] = 4 + 5 + 6
    return tikz(polygon(p, [6, 5, 4], .68, True, title="Triangle", result=r"$4+5+6=15$ cm"))


def tr4060_q2_corrige():
    TRX["4060_q2"] = (_Q(24, 10), 240)
    return table_conv(LONG, [(r"$24$ dm", {"m": "2", "dm": "4", "cm": "0"}, _G)],
                      [(r"$24$ dm $=2{,}4$ m $=240$ cm", _G)])


def tr4060_q3_corrige():
    TRX["4060_q3"] = (_Q(35, 10), 35 < 40)
    return deux_barres([(35, r"vis : $35$ mm", "v"), (40, r"$0{,}04$ m $=40$ mm", "b")], .1,
                       [(r"$35$ mm $=3{,}5$ cm, plus court que $4$ cm", _G)])


def tr4063_q1_corrige():
    TRX["4063_q1"] = sorted([450, 600, 550])
    return table_conv(["g", "dg", "cg", "mg"],
                      [(r"$450$ mg", {"dg": "4", "cg": "5", "mg": "0"}, "otInk"),
                       (r"$6$ dg", {"dg": "6", "cg": "0", "mg": "0"}, _G),
                       (r"$55$ cg", {"dg": "5", "cg": "5", "mg": "0"}, _G)],
                      [(r"$450$ mg $<550$ mg $<600$ mg", _G)], cw=.95)


def tr4063_q2_corrige():
    TRX["4063_q2"] = (800 + 250, _Q(1050, 1000))
    return barre([(800, r"pommes : $800$ g", "b"), (250, r"$250$ g", "o")], .007, r"$8$ hg de pommes et $25$ dag de poires",
                 [(r"$800+250=1\,050$ g $=1{,}05$ kg", _G)])


def tr4063_q3_corrige():
    TRX["4063_q3"] = 1250 - 1180
    return deux_barres([(1250, r"$1{,}25$ t $=1\,250$ kg", "v"), (1180, r"$1\,180$ kg", "b")], .0045,
                       [(r"$1\,250-1\,180=70$ kg de plus", _G)])


def tr4064_q3_corrige():
    TRX["4064_q3"] = (200 + 30, 250 - 230)
    return barre([(200, r"$2$ hL $=200$ L", "b"), (30, r"$30$", "b"), (20, r"$20$", "o")], .024, r"cuve : $250$ L",
                 [(r"réserve $230$ L : il manque $20$ L (en orange)", _G)])


def tr4069_q1_corrige():
    TRX["4069_q1"] = 360 - 75
    return barre([(75, r"$75$", "o"), (285, r"reste : $285$ cm", "v")], .018, r"ruban : $3{,}6$ m $=360$ cm",
                 [(r"$360-75=285$ cm, moins de $3$ m", _G)])


def tr4070_q1_corrige():
    TRX["4070_q1"] = (4800 - 650, _Q(4150, 1000))
    return barre([(650, r"$650$", "o"), (4150, r"fruits : $4\,150$ g", "v")], .0013, r"caisse pleine : $4{,}8$ kg $=4\,800$ g",
                 [(r"caisse vide (orange) : $650$ g", OR), (r"$4\,800-650=4\,150$ g $=4{,}15$ kg", _G)])


def tr4071_q1_corrige():
    TRX["4071_q1"] = (4 * _Q(15, 10), 4 * 150)
    return barre([(150, r"$150$ cL", "v")] * 4, .009, r"quatre bouteilles de $1{,}5$ L", [(r"$4\times1{,}5=6$ L $=600$ cL", _G)])


def tr4073_q1_corrige():
    TRX["4073_q1"] = (2 * 13 + 2 * 8, 2 * _Q(125, 10) + 2 * 8)
    code = tikz(polygon([(0, 0), (12.5, 0), (12.5, 8), (0, 8)], ["12{,}5", 8, "12{,}5", 8], .38, True,
                        result=r"estimation $42$ m ; exact : $12{,}5+8+12{,}5+8=41$ m"))
    return code.replace("$ cm}", "$ m}")  # le jardin se mesure en mètres


for _nom in ("tr4053_q3_corrige", "tr4054_q2_corrige", "tr4054_q3_corrige", "tr4058_q1_corrige", "tr4060_q2_corrige",
             "tr4060_q3_corrige", "tr4063_q1_corrige", "tr4063_q2_corrige", "tr4063_q3_corrige", "tr4064_q3_corrige",
             "tr4069_q1_corrige", "tr4070_q1_corrige", "tr4071_q1_corrige", "tr4073_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
