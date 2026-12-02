# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), box(),
poly(), grid(), angle(), arc(), pt(), rows_fig(), B, G du chapitre). Aires en demi-carreaux et ouvertures recalculées
ici (TRX), recontrôlées dans verif_transition_324.py. Aucune mesure en degrés n'est écrite."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _equerre(x, y, phi, long=1.7):
    """Coin d'équerre posé sur le côté de direction phi : trait pointillé orange à angle droit et marque du coin."""
    a = pt(x, y, phi + 90, long)
    m1, m2, m3 = pt(x, y, phi, .3), pt(*pt(x, y, phi, .3), phi + 90, .3), pt(x, y, phi + 90, .3)
    return [line(x, y, *a, _O, "dashed"), line(*m1, *m2, _O), line(*m2, *m3, _O)]


# ====================================================================== COURS
def cours_tr_demi():
    TRX["cours_tr_demi"] = (1, 2)
    s = 1.6
    L = [node(s / 2, s + .75, "Couper un carreau en deux"), box(0, 0, s, s), poly([(0, 0), (s, 0), (0, s)], G)]
    L += [node(s * .3, s * .3, _s("moitié"), G), node(s * .72, s * .7, _s("moitié"))]
    L.append(node(s / 2, -.55, r"Chaque moitié : $0{,}5$ cm$^2$", G))
    return pic(L)


def cours_tr_equerre():
    TRX["cours_tr_equerre"] = "obtus"
    L = [node(1.2, 3.1, "Comparer au coin de l'équerre")] + angle(0, 0, 0, 125, 2.6, 2.4, "", c=G)
    L += _equerre(0, 0, 0)
    L += [node(0.85, 1.45, _s("coin droit"), _O), node(1.0, -.65, "Plus ouvert que l'angle droit : obtus", G)]
    return pic(L)


def cours_tr_doubler():
    TRX["cours_tr_doubler"] = (1 * 1, 2 * 2)
    s = .8
    L = [node(1.8, 2 * s + .8, "Doubler le côté"), box(0, 0, s, s)] + grid(0, 0, 1, 1, s)
    L += [node(s / 2, -.5, _s("1 carreau")), box(1.6, 0, 2 * s, 2 * s, G)] + grid(1.6, 0, 2, 2, s)
    L += [node(1.6 + s, -.5, _s("4 carreaux"), G), node(1.8, -1.2, "Côté multiplié par 2, aire par 4", G)]
    return pic(L)


# ================================================================== CORRIGÉS
def tr4467_q3_corrige():
    TRX["4467_q3"] = ("trou", "chevauchement", "juste")
    s = .7
    L = [node(2.9, 1.5, "Recomposer sans tricher")]
    L += [box(0, 0, s, s), box(s + .3, 0, s, s), node(s + .15, -.45, _s("trou"), _O)]
    L += [box(2.4, 0, s, s), rf"\draw[{_O},fill={_O}!15,line width=.8pt] ({2.4 + s - .25:.3f},0) rectangle ({2.4 + 2 * s - .25:.3f},{s:.3f});",
          node(2.4 + s - .1, -.45, _s("chevauchement"), _O)]
    L += [box(4.6, 0, s, s, G), box(4.6 + s, 0, s, s, G), node(4.6 + s, -.45, _s("juste"), G)]
    L.append(node(2.9, -1.15, "Tous les morceaux, une fois, sans trou ni chevauchement", G))
    return pic(L)


def tr4468_q2_corrige():
    TRX["4468_q2"] = 5 + 5 + 3
    s = 1.5
    L = [node(2.4, s + .8, "Une aire n'est pas une longueur"), box(0, 0, s, s, G), node(s / 2, s / 2, _s("1 cm$^2$"), G),
         node(s / 2, -.4, _s("1 cm"))]
    L += [line(2.8, .75, 4.3, .75), line(2.8, .63, 2.8, .87), line(4.3, .63, 4.3, .87), node(3.55, .35, _s("1 cm : une longueur"))]
    L.append(node(2.4, -1.05, r"$13$ carreaux : $13$ cm$^2$", G))
    return pic(L)


def tr4468_q3_corrige():
    TRX["4468_q3"] = 13 * 2
    s = 1.5
    L = [node(s / 2 + .9, s + .75, "Un carreau, deux triangles"), box(0, 0, s, s), poly([(0, 0), (s, 0), (0, s)], G)]
    L += [node(3.5, .75, _s("$1$ carreau $=2$ demi-carreaux"), G)]
    L.append(node(s / 2 + .9, -.55, r"$13\times2=26$ petits triangles", G))
    return pic(L)


def tr4470_q1_corrige():
    TRX["4470_q1"] = ("B", "[BA)", "[BC)")
    L = [node(1.6, 3.5, "Sommet et côtés")] + angle(0, 0, 0, 55, 3, 2.5, "", ("A", "B", "C"), c=G)
    L += [rf"\fill[{G}] (0,0) circle (2.6pt);", node(1.6, -.35, _s("[BA)"), G), node(*pt(0, 0, 55, 1.4), "")]
    xc, yc = pt(0, 0, 55, 1.55)
    L += [node(xc - .55, yc + .2, _s("[BC)"), G), node(1.6, -1.05, "Sommet B ; côtés [BA) et [BC)", G)]
    return pic(L)


def tr4470_q3_corrige():
    TRX["4470_q3"] = "même ouverture"
    L = [node(1.9, 3.4, "Prolonger le côté [BA)")] + angle(0, 0, 0, 55, 2.3, 2.5, "", ("A", "B", "C"))
    L += [line(*pt(0, 0, 0, 2.3), *pt(0, 0, 0, 3.7), G, "dashed"), arc(0, 0, 0, 55, .85, G)]
    L.append(node(1.9, -1.05, "Même sommet, mêmes directions : même angle", G))
    return pic(L)


def tr4472_q3_corrige():
    TRX["4472_q3"] = (2 * 6 + 3, 16 - (2 * 6 + 3))
    s = .8
    L = [node(1.5 * s, 3 * s + .8, "Compléter une pointe")]
    for j in range(3):
        for r in range(2):
            L.append(box(j * s, r * s, s, s))
        L.append(poly([(j * s, 2 * s), ((j + 1) * s, 2 * s), (j * s, 3 * s)], G))
    L.append(rf"\draw[{_O},fill={_O}!20,line width=.8pt] ({s:.3f},{2 * s:.3f})--({s:.3f},{3 * s:.3f})--(0,{3 * s:.3f})--cycle;")
    L += grid(0, 0, 3, 3, s)
    L += [node(3.6, 2.6, _s("+ un demi-carreau"), _O)]
    L.append(node(1.5 * s, -.55, r"$7{,}5+0{,}5=8$ cm$^2$", G))
    return pic(L)


def tr4473_q3_corrige():
    TRX["4473_q3"] = (12, 32)
    u = 5.6 / 36
    L = [node(2.8, 1.5, "Encadrer l'aire du disque"), line(0, 0, 5.85, 0, B, "->")]
    for v in range(0, 37, 4):
        L.append(line(v * u, -.08, v * u, .08))
    for v in (0, 12, 32, 36):
        L.append(node(v * u, -.42, f"${v}$"))
    L += [rf"\draw[{G},line width=3pt,opacity=.6] ({12 * u:.4f},0)--({32 * u:.4f},0);",
          node(22 * u, .5, _s("l'aire est ici"), G)]
    L.append(node(2.8, -1.05, r"entre $12$ et $32$ cm$^2$", G))
    return pic(L)


def tr4475_q1_corrige():
    TRX["4475_q1"] = 36 < 70
    L = [node(1.6, 3.3, "Superposer : même sommet, un côté commun")]
    L += angle(0, 0, 0, 70, 2.8, 2.5, "", c=G) + angle(0, 0, 0, 36, 2.8, 2.6, "", c=B)
    L += [node(*pt(0, 0, 55, 1.3), r"$\widehat{z}$", G), node(*pt(0, 0, 18, 1.6), r"$\widehat{x}$", B),
          node(1.6, -.7, r"On compare l'ouverture : $\widehat{x}<\widehat{z}$", G)]
    return pic(L)


def tr4475_q3_corrige():
    TRX["4475_q3"] = ["aigu", "obtus", "aigu"]
    L = [node(4.7, 3.0, "Le coin de l'équerre comme repère")]
    for j, (op, nom, cl) in enumerate([(36, "x", "aigu"), (70, "z", "aigu"), (100, "y", "obtus")]):
        x0 = j * 3.15
        L += angle(x0, 0, 0, op, 2.3, 2.1, "", c=G) + _equerre(x0, 0, 0, 1.6)
        L += [node(x0 + 1.1, -.5, rf"$\widehat{{{nom}}}$ : {cl}", G)]
    L.append(node(4.7, -1.2, "Tourner le dessin ne change pas l'ouverture", G))
    return pic(L)


def tr4480_q2_corrige():
    TRX["4480_q2"] = ("aigu", "obtus")
    L = [node(3.2, 3.0, "B et C contre le coin de l'équerre")]
    L += angle(0, 0, 0, 59, 2.4, 2.4, "", c=G) + _equerre(0, 0, 0, 1.6) + [node(1.0, -.5, "en B : aigu", G)]
    L += angle(4.0, 0, 0, 121, 2.4, 2.2, "", c=G) + _equerre(4.0, 0, 0, 1.6) + [node(4.6, -.5, "en C : obtus", G)]
    return pic(L)


def tr4479_q1_corrige():
    TRX["4479_q1"] = 2 + 2
    return rows_fig([2, 2], "Le petit carré", "2 + 2 = 4 carreaux")


def tr4479_q3_corrige():
    TRX["4479_q3"] = [(c, c * c) for c in (1, 2, 4)]
    L = [node(1.9, 1.15, "Côté et aire"), node(.6, .5, _s("côté")), node(3.2, .5, _s("aire")), line(-.3, .2, 4.1, .2)]
    for i, (c, a) in enumerate([(1, 1), (2, 4), (4, 16)]):
        y = -.3 - i * .62
        L += [node(.6, y, f"${c}$"), node(3.2, y, f"${a}$", G)]
    L.append(node(1.9, -2.3, "Côté × 2 : aire × 4, pas × 2", G))
    return pic(L)


def tr4481_q1_corrige():
    TRX["4481_q1"] = (3 * 2, 3 + 3 * 0.5)
    s = .9
    L = [node(1.35, 3 * s + .8, "Pièce Q : compter")]
    for x, y in [(0, 0), (1, 0), (0, 1)]:
        L.append(box(x * s, y * s, s, s))
    for x, y in [(2, 0), (1, 1), (0, 2)]:
        L.append(poly([(x * s, y * s), ((x + 1) * s, y * s), (x * s, (y + 1) * s)], G))
    L += grid(0, 0, 3, 3, s) + [rf"\draw[{B},line width=1pt] (0,0)--({3 * s:.3f},0)--(0,{3 * s:.3f})--cycle;"]
    L.append(node(1.35, -.55, r"$3$ entiers et $3$ moitiés : $4{,}5$ cm$^2$", G))
    return pic(L)


NOUVELLES = ("cours_tr_demi", "cours_tr_equerre", "cours_tr_doubler", "tr4467_q3_corrige", "tr4468_q2_corrige",
             "tr4468_q3_corrige", "tr4470_q1_corrige", "tr4470_q3_corrige", "tr4472_q3_corrige", "tr4473_q3_corrige",
             "tr4475_q1_corrige", "tr4475_q3_corrige", "tr4480_q2_corrige", "tr4479_q1_corrige", "tr4479_q3_corrige",
             "tr4481_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
