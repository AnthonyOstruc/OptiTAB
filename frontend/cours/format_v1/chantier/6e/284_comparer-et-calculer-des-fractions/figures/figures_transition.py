# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), barre(), bandes(),
droite(), part_quantite(), disque(), accolades, fr(), couleurs du chapitre). Toutes les fractions dessinées sont
calculées en fractions exactes (Fr) et recontrôlées dans verif_transition_284.py (TRX)."""
from math import cos, sin, radians
TRX = {}
NAVY = "otNavy"


def _n(x, y, txt, anc="center", coul="otInk", style=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, coul, ("," + style) if style else "", f(x), f(y), txt)


def _carte(x, y, w, h, txt, fond="otSky", bord="otNavy"):
    return [r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, txt)]


def _reservoir(x, y, w, h, txt, niveau=1.0):
    s = [r"\filldraw[fill=otSky!60,draw=none] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + w), f(y + h * niveau)),
         r"\draw[otNavy,line width=1.1pt,rounded corners=4pt] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s);" % (f(x), f(y + h + .1), f(x), f(y), f(x + w), f(y), f(x + w), f(y + h + .1)),
         r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,%s) -- (%s,%s);" % (f(x + w), f(y + .25), f(x + w + .3), f(y + .25), f(x + w + .3), f(y + .1))]
    s.append(_n(x + w / 2, y + h * niveau / 2, txt, "center", NAVY))
    return s


# ====================================================================== COURS
def cours_simplifier():
    TRX["cours_simplifier"] = Fr(6, 9) == Fr(2, 3)
    return bandes([(6, 9, fr(6, 9), BLEU), (2, 3, fr(2, 3), VERT)],
                  r"on divise par $3$ en haut et en bas : même longueur")


def cours_meme_num():
    TRX["cours_meme_num"] = Fr(2, 3) > Fr(2, 5)
    return bandes([(2, 3, fr(2, 3), VERT), (2, 5, fr(2, 5), BLEU)],
                  r"les tiers sont plus grands : $\dfrac{2}{3} > \dfrac{2}{5}$")


def cours_mixte():
    TRX["cours_mixte"] = (Fr(7, 4) == 1 + Fr(3, 4))
    return bandes([(7, 4, fr(7, 4), BLEU)], r"$\dfrac{7}{4} = \dfrac{4}{4} + \dfrac{3}{4} = 1 + \dfrac{3}{4}$ ; la ligne orange marque $1$",
                  w=3.6, unites=2)


def cours_soustraire_entier():
    s = [barre(0, 0, W, H, 8, [ORL] * 3 + [VERT] * 5)]
    s.append(accolade_dessus(0, 3 * W / 8, H, r"$\dfrac{3}{8}$ enlevés", coul=ORF))
    s.append(accolade_dessous(3 * W / 8, W, 0, r"il reste $\dfrac{5}{8}$", coul=VERTF, style="accolV"))
    s.append(etiquette(-.15, H / 2, r"$1 = \dfrac{8}{8}$"))
    TRX["cours_soustraire_entier"] = 1 - Fr(3, 8)
    return tikz(s)


def cours_duree():
    s = [disque(0, 0, 1.3, [BLEU, BLEU, BLEU, None])]
    for i in range(3):
        a = 90 - 90 * i - 45
        s.append(_n(0.7 * cos(radians(a)), 0.7 * sin(radians(a)), r"\small $15$", "center", NAVY))
    s.append(_n(1.7, 0.35, r"$\dfrac{3}{4}$ h", "west", NAVY))
    s.append(_n(1.7, -0.45, r"$3 \times 15 = 45$ min", "west", VERTF))
    TRX["cours_duree"] = Fr(3, 4) * 60
    return tikz(s)


for _nom in ("cours_simplifier", "cours_meme_num", "cours_mixte", "cours_soustraire_entier", "cours_duree"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
def _bandes_vides(lignes, note=None):
    s = []
    for i, (n, et) in enumerate(lignes):
        y = -i * (H + .3)
        s.append(barre(0, y, W, H, n, []))
        s.append(etiquette(-.15, y + H / 2, et))
    if note:
        s.append(_n(0, -(len(lignes) - 1) * (H + .3) - .2, note, "north west", "otMuted"))
    return tikz(s)


def tr3294_enonce():
    TRX["3294_enonce"] = (3, 12)
    return _bandes_vides([(3, "en $3$"), (12, "en $12$")], "deux bandes de même longueur, pour vérifier")


def tr3296_enonce():
    TRX["3296_enonce"] = (6, 3, 4, 12)
    return _bandes_vides([(6, "sixièmes"), (3, "tiers"), (4, "quarts"), (12, "douzièmes")])


def tr3293_enonce():
    s = _reservoir(0, 0, 2.2, 2.0, r"$60$ L")
    s.append(_n(3.0, 1.2, "le réservoir plein", "west", "otMuted"))
    s.append(_n(3.0, 0.7, r"contient $60$ L", "west", "otMuted"))
    TRX["3293_enonce"] = 60
    return tikz(s)


def tr3299_enonce():
    TRX["3299_enonce"] = (1, 2, 4, 8, 3, 6)
    return _bandes_vides([(1, "$1$"), (2, "demis"), (4, "quarts"), (8, "huitièmes"), (3, "tiers"), (6, "sixièmes")],
                         "le mur des fractions : chaque ligne vaut $1$")


def tr3301_enonce():
    TRX["3301_enonce"] = 4
    return tikz([droite(4, 12, 2.0, [], [0, 1, 2, 3])])


def tr3306_enonce():
    s = []
    for i in range(6):
        x = i * 0.9
        s.append(r"\filldraw[fill=otOrange!30,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,0) rectangle (%s,1.1);" % (f(x), f(x + 0.55)))
        s.append(r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (%s,1.1) rectangle (%s,1.4);" % (f(x + 0.18), f(x + 0.37)))
    s.append(_n(0, -0.15, r"$6$ bouteilles de $\dfrac{3}{4}$ L de jus", "north west", "otMuted"))
    TRX["3306_enonce"] = (6, Fr(3, 4))
    return tikz(s)


def tr3295_enonce():
    s = _reservoir(0, 0, 2.0, 2.0, r"$80$ L")
    for i, (j, a, b) in enumerate((("lundi", 3, 8), ("mardi", 1, 4), ("mercredi", 1, 8))):
        s += _carte(2.9, 1.5 - i * 0.75, 3.0, 0.6, r"%s : $\frac{%d}{%d}$" % (j, a, b), "white", NAVY)
    TRX["3295_enonce"] = (80, Fr(3, 8), Fr(1, 4), Fr(1, 8))
    return tikz(s)


def tr3297_enonce():
    s = []
    for i, (nom, part) in enumerate((("A", fr(2, 5)), ("B", fr(3, 10)), ("C", "$?$"))):
        x = i * 2.0
        s.append(r"\filldraw[fill=otGreen!15,draw=otGreenDark,line width=.8pt] (%s,0) rectangle (%s,0.8);" % (f(x), f(x + 1.4)))
        s.append(r"\filldraw[fill=otGreen!30,draw=otGreenDark,line width=.8pt] (%s,0.8) -- (%s,1.35) -- (%s,0.8) -- cycle;" % (f(x), f(x + 0.7), f(x + 1.4)))
        s.append(_n(x + 0.7, 0.4, "serre %s" % nom, "center", VERTF))
        s.append(_n(x + 0.7, -0.15, part, "north", NAVY))
    s.append(_n(6.2, 0.6, r"$500$ L par jour", "west", "otMuted"))
    TRX["3297_enonce"] = (500, Fr(2, 5), Fr(3, 10))
    return tikz(s)


def tr3300_enonce():
    TRX["3300_enonce"] = (Fr(1, 2), Fr(3, 4))
    return tikz([droite(4, 4, 6.0, [(2, fr(1, 2), None, NAVY), (3, fr(3, 4), None, NAVY)], [0, 1])])


def tr3312_enonce():
    pts = [(0, 0), (1.2, 0.6), (2.4, 0.1), (3.6, 0.8), (4.8, 0.2), (6.0, 0.7)]
    s = [r"\draw[otGreenDark,line width=1.6pt,dash pattern=on 5pt off 2pt] %s;" % " -- ".join("(%s,%s)" % (f(a), f(b)) for a, b in pts)]
    s.append(r"\fill[otNavy] (0,0) circle (3pt);")
    s.append(r"\draw[otNavy,line width=1pt] (6.0,0.7) -- (6.0,1.4);")
    s.append(r"\fill[otOrange!85] (6.0,1.4) -- (6.45,1.25) -- (6.0,1.1) -- cycle;")
    s.append(_n(0, -0.15, "départ", "north", "otMuted"))
    s.append(_n(6.55, 1.25, "arrivée", "west", "otMuted"))
    s.append(_n(3.0, -0.45, r"randonnée de $18$ km", "north", NAVY))
    TRX["3312_enonce"] = 18
    return tikz(s)


for _nom in ("tr3294_enonce", "tr3296_enonce", "tr3293_enonce", "tr3299_enonce", "tr3301_enonce", "tr3306_enonce",
             "tr3295_enonce", "tr3297_enonce", "tr3300_enonce", "tr3312_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3294_q3_corrige():
    etapes = [(24, 36), (12, 18), (6, 9), (2, 3)]
    divs = [2, 2, 3]
    s = []
    for i, (a, b) in enumerate(etapes):
        s.append(_n(i * 2.2, 0, fr(a, b), "center", VERTF if i == 3 else NAVY))
    for i, d in enumerate(divs):
        s.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (ORF, f(i * 2.2 + 0.45), f(i * 2.2 + 1.75)))
        s.append(_n(i * 2.2 + 1.1, 0.12, r"$\div %d$" % d, "south", ORF))
    s.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] (0,-0.55) to[bend right=12] (6.6,-0.55);" % VERTF)
    s.append(_n(3.3, -0.95, r"en une étape : $\div 12$", "north", VERTF))
    ok = all(Fr(a, b) == Fr(2, 3) for a, b in etapes)
    TRX["3294_q3"] = (ok, 24 // 12, 36 // 12)
    return tikz(s)


def tr3296_q4_corrige():
    TRX["3296_q4"] = (Fr(2, 3) == Fr(8, 12), Fr(8, 12) > Fr(7, 12))
    return bandes([(8, 12, fr(2, 3) + r"$=$" + fr(8, 12), VERT), (7, 12, fr(7, 12), BLEU)],
                  r"en douzièmes : $8 > 7$, donc $\dfrac{2}{3} > \dfrac{7}{12}$")


def tr3293_q4_corrige():
    lun, mar = Fr(2, 3) * 60, Fr(3, 4) * 60
    s = [barre(0, 0, W, H, 3, [VERT] * 2), barre(0, -0.9, W, H, 4, [BLEU] * 3)]
    s.append(etiquette(-.15, H / 2, r"lundi $\dfrac{2}{3}$"))
    s.append(etiquette(-.15, -0.9 + H / 2, r"mardi $\dfrac{3}{4}$"))
    s.append(_n(W + .15, H / 2, r"$%d$ L" % lun, "west", VERTF))
    s.append(_n(W + .15, -0.9 + H / 2, r"$%d$ L" % mar, "west", NAVY))
    s.append(_n(0, -1.1, r"$40 < 45$ ; en douzièmes : $\dfrac{8}{12} < \dfrac{9}{12}$ : mardi", "north west", VERTF))
    TRX["3293_q4"] = (int(lun), int(mar))
    return tikz(s)


def tr3299_q5_corrige():
    s = [barre(0, 0, W, H, 4, [BLEU] * 2 + [ORL]), barre(0, -0.9, W, H, 6, [VERT] * 2)]
    s.append(etiquette(-.15, H / 2, r"$\dfrac{1}{2} + \dfrac{1}{4}$"))
    s.append(etiquette(-.15, -0.9 + H / 2, r"$\dfrac{2}{6}$"))
    s.append(_n(0, -1.1, r"$\dfrac{2}{6}$ est plus petit que $\dfrac{1}{2}$ seul : c'est faux", "north west", ORF))
    TRX["3299_q5"] = (Fr(1, 2) + Fr(1, 4), Fr(2, 6) < Fr(1, 2))
    return tikz(s)


def tr3301_q1_corrige():
    TRX["3301_q1"] = (1 + Fr(1, 2) == Fr(6, 4), 2 + Fr(1, 4) == Fr(9, 4))
    return bandes([(6, 4, r"$1 + \dfrac{1}{2} = \dfrac{6}{4}$", BLEU), (9, 4, r"$2 + \dfrac{1}{4} = \dfrac{9}{4}$", VERT)],
                  r"chaque unité vaut $\dfrac{4}{4}$", w=2.2, unites=3)


def tr3301_q5_corrige():
    TRX["3301_q5"] = (Fr(7, 4) < Fr(8, 4) < 2 + Fr(1, 4), Fr(8, 4) == 2)
    return tikz([droite(4, 12, 2.0, [(7, fr(7, 4), None, NAVY), (8, None, fr(8, 4) + r"$\,= 2$", VERTF), (9, fr(9, 4), None, NAVY)],
                        [0, 1, 3])])


def tr3306_q4_corrige():
    total = 6 * Fr(3, 4)
    s = []
    reste = total * 4
    for u in range(5):
        x = u * 1.55
        pleins = int(max(0, min(4, reste - 4 * u)))
        s.append(barre(x, 0, 1.4, H, 4, [ORL] * pleins))
    s.append(_n(0, -0.15, r"$6 \times \dfrac{3}{4} = \dfrac{18}{4} = 4{,}5$ L", "north west", VERTF))
    TRX["3306_q4"] = (total, float(total))
    return tikz(s)


def tr3295_q5_corrige():
    reste = 1 - (Fr(3, 8) + Fr(1, 4) + Fr(1, 8))
    s = [barre(0, 0, W, H, 8, [VERT] * int(reste * 8)), barre(0, -0.9, W, H, 8, [ORL] * 3)]
    s.append(etiquette(-.15, H / 2, r"il reste $\dfrac{2}{8}$"))
    s.append(etiquette(-.15, -0.9 + H / 2, r"jeudi $\dfrac{3}{8}$"))
    s.append(_n(0, -1.1, r"$\dfrac{2}{8} < \dfrac{3}{8}$ : impossible sans remplir", "north west", ORF))
    TRX["3295_q5"] = (reste, reste < Fr(3, 8))
    return tikz(s)


def tr3297_q5_corrige():
    a, b = Fr(3, 4), Fr(3, 10)
    U = 5.0
    s = []
    lignes = [(a, r"A : $\dfrac{3}{4} = 0{,}75$", BLEU), (b, r"B : $\dfrac{3}{10} = 0{,}3$", ORL), (a + b, r"ensemble : $1{,}05$", VERT)]
    for i, (v, et, c) in enumerate(lignes):
        y = -i * (H + .35)
        s.append(r"\filldraw[fill=%s,part] (0,%s) rectangle (%s,%s);" % (c, f(y), f(U * v), f(y + H)))
        s.append(etiquette(-.15, y + H / 2, et))
    s.append(r"\draw[otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (f(U), f(H + .2), f(U), f(-2 * (H + .35) - .15)))
    s.append(_n(U, H + .25, r"$1$ : toute l'eau", "south", ORF))
    s.append(_n(0, -2 * (H + .35) - .3, r"$1{,}05 > 1$ : partage impossible", "north west", VERTF))
    TRX["3297_q5"] = (a + b, a + b > 1)
    return tikz(s)


def tr3312_q4_corrige():
    parcouru = Fr(1, 2) + Fr(1, 6)
    TRX["3312_q4"] = (parcouru, parcouru == Fr(2, 3), Fr(2, 3) * 18)
    return bandes([(4, 6, r"parcouru $\dfrac{4}{6}$", VERT), (2, 3, r"$\dfrac{2}{3}$", BLEU)],
                  r"même longueur : exactement les deux tiers, $12$ km")


for _nom in ("tr3294_q3_corrige", "tr3296_q4_corrige", "tr3293_q4_corrige", "tr3299_q5_corrige", "tr3301_q1_corrige",
             "tr3301_q5_corrige", "tr3306_q4_corrige", "tr3295_q5_corrige", "tr3297_q5_corrige", "tr3312_q4_corrige"):
    FIGURES[_nom] = globals()[_nom]()
