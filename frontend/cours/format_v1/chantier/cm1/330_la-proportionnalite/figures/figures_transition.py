# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
fig_times(), bars(), B, G du chapitre). Montants en centimes, recalculés ici (TRX), recontrôlés dans
verif_transition_330.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _e(c):
    """Écriture d'un montant en centimes (« 10,80 euros »)."""
    e, r = divmod(c, 100)
    return f"{e} euros" if r == 0 else f"{e},{r:02d} euros"


def _bande(titre, parts, legende, w=5.6):
    tot = sum(p[0] for p in parts)
    L = [n(w / 2, 1.3, titre)]
    x = 0
    for v, t, c in parts:
        ww = w * v / tot
        L += [rect(x, 0, ww, .7, c), n(x + ww / 2, .35 if ww > .9 else -.35, _s(t), c)]
        x += ww
    L.append(n(w / 2, -.95, legende, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_tableau():
    prix = [180 * k for k in (1, 2, 3, 4)]
    TRX["cours_tr_tableau"] = prix
    L = [n(2.6, 1.7, "Un tableau de proportionnalité"), n(-.6, .9, _s("Masse")), n(-.6, .1, _s("Prix"))]
    for k, p in enumerate(prix):
        x = .7 + k * 1.3
        L += [rect(x - .55, .6, 1.1, .6), rect(x - .55, -.2, 1.1, .6, G), n(x, .9, _s(f"{k + 1} kg")), n(x, .1, _s(_e(p).replace(" euros", " €")), G)]
    L.append(n(2.6, -.8, "Masse fois 2, fois 3, fois 4 : prix aussi", G))
    return pic(L)


def cours_tr_unite():
    TRX["cours_tr_unite"] = (1000 // 4, 1000 // 4 * 6)
    L = [n(2.5, 3.2, "Passer par un seul objet")]
    for y, a, b, c in [(2.0, "4 cahiers", "10 euros", B), (1.0, "1 cahier", "2,50 euros", G), (0.0, "6 cahiers", "15 euros", G)]:
        L += [rect(-.25, y - .3, 2.5, .6, c), rect(2.75, y - .3, 2.5, .6, c), n(1, y, _s(a), c), n(4, y, _s(b), c)]
    L += [n(6.1, 1.5, _s("÷ 4"), G), n(6.1, .5, _s("× 6"), G), line(5.45, 1.75, 5.45, 1.25, G, "->"), line(5.45, .75, 5.45, .25, G, "->")]
    L.append(n(2.5, -.85, "1 000 centimes ÷ 4 = 250 centimes", G))
    return pic(L)


def cours_tr_addition():
    TRX["cours_tr_addition"] = (1500 + 1000, 3 + 2)
    L = [n(2.5, 3.2, "Additionner deux achats")]
    for y, a, b, c in [(2.0, "3 billets", "15 euros", B), (1.0, "2 billets", "10 euros", B), (0.0, "5 billets", "25 euros", G)]:
        L += [rect(-.25, y - .3, 2.5, .6, c), rect(2.75, y - .3, 2.5, .6, c), n(1, y, _s(a), c), n(4, y, _s(b), c)]
    L += [line(-.3, .45, 5.3, .45, G)]
    L.append(n(2.5, -.85, "3 + 2 = 5 billets ; 15 + 10 = 25 euros", G))
    return pic(L)


def cours_tr_triple():
    TRX["cours_tr_triple"] = 500 * 3
    return fig_times("Cahiers", "Prix", "2 cahiers", "5 euros", "6 cahiers", "15 euros", r"$\times3$", "Le même lien",
                     "Trois fois plus de cahiers, trois fois le prix")


def cours_tr_vitesse():
    TRX["cours_tr_vitesse"] = 60 * 3
    return fig_times("Durée", "Distance", "1 h", "60 km", "3 h", "180 km", r"$\times3$", "À vitesse constante",
                     "Trois fois plus de temps, trois fois la distance")


# ================================================================== CORRIGÉS
def tr4557_q1_corrige():
    TRX["4557_q1"] = 250 * 2
    return fig_times("Boîtes", "Masse", "1 boîte", "250 g", "2 boîtes", "500 g", r"$\times2$", "Exemple : boîtes de 250 g",
                     "Deux fois plus de boîtes, deux fois la masse")


def tr4557_q2_corrige():
    TRX["4557_q2"] = (110 * 2, 140)
    L = [n(2.5, 3.6, "Exemple : âge et taille"), n(1, 2.8, "Âge"), n(4, 2.8, "Taille")]
    for y, a, b, c in [(1.7, "5 ans", "1,10 m", B), (0, "10 ans", "1,40 m", B)]:
        L += [rect(-.25, y, 2.5, .75, c), rect(2.75, y, 2.5, .75, c), n(1, y + .375, a, c), n(4, y + .375, b, c)]
    L += [line(-.55, 1.65, -.55, .8, G, "->"), n(-1.2, 1.22, r"$\times2$", G)]
    L.append(n(2.5, -.8, "Âge doublé, taille pas doublée (pas 2,20 m)", G))
    return pic(L)


def tr4558_q1_corrige():
    TRX["4558_q1"] = 6 // 2
    L = [n(2.6, 1.6, "6 kg : trois groupes de 2 kg")]
    for k in range(3):
        x = k * 1.8
        L += [rect(x, 0, 1.5, .8, G), n(x + .75, .4, _s("2 kg"), G)]
    L.append(n(2.6, -.6, "2 + 2 + 2 = 6 : trois fois autant", G))
    return pic(L)


def tr4558_q3_corrige():
    TRX["4558_q3"] = (360 * 3, 360 + 400)
    L = [n(2.5, 2.3, "Multiplier, pas ajouter")]
    L += [rect(-.25, 1.0, 2.5, .6), n(1, 1.3, _s("2 kg : 3,60 euros")), rect(2.75, 1.0, 2.5, .6, G), n(4, 1.3, _s("6 kg : 10,80 euros"), G)]
    L += [rect(2.75, 0, 2.5, .6, _O), n(4, .3, _s("7,60 euros : faux"), _O)]
    L.append(n(2.5, -.75, "3,60 × 3 = 10,80 ; ajouter 4 n'a pas de sens", G))
    return pic(L)


def tr4559_q1_corrige():
    TRX["4559_q1"] = (12 // 4, 2 * 3)
    return fig_times("Personnes", "Œufs", "4 personnes", "2 œufs", "12 personnes", "6 œufs", r"$\times3$", "Le même lien pour chaque ingrédient",
                     "12 = 3 × 4 : chaque quantité triplée")


def tr4559_q3_corrige():
    TRX["4559_q3"] = 25 * 3
    return fig_times("Personnes", "Lait", "4 personnes", "25 cL", "12 personnes", "75 cL", r"$\times3$", "Le lait de Léa est à corriger",
                     "25 × 3 = 75 cL, et non 50 cL")


def tr4562_q3_corrige():
    TRX["4562_q3"] = (450 + 450, 300 + 300)
    return _bande("Deux achats de 300 g", [(450, "300 g : 4,50 €", G), (450, "300 g : 4,50 €", G)], "4,50 + 4,50 = 9 euros pour 600 g")


def tr4564_q3_corrige():
    TRX["4564_q3"] = (9 - 3, 18 * 2)
    return fig_times("Durée de marche", "Distance", "3 min", "18 m", "6 min", "36 m", r"$\times2$", "9 min, dont 3 min d'arrêt",
                     "Seules les 6 min de marche comptent")


def tr4566_q2_corrige():
    TRX["4566_q2"] = (600 + 200 * 3, 600 + 200 * 6, 2 * (600 + 600))
    L = [n(2.6, 1.9, "Le double de 12 serait 24")]
    L += [rect(0, .6, 12 * .22, .6), n(12 * .11, .9, _s("3 entrées : 12 €")), rect(0, -.4, 18 * .22, .6, G), n(18 * .11, -.1, _s("6 entrées : 18 €"), G)]
    L += [line(24 * .22, -.6, 24 * .22, 1.4, _O, "dashed"), n(24 * .22 + .3, 1.6, _s("24"), _O)]
    L.append(n(2.6, -1.0, "18 n'est pas 24 : pas proportionnel", G))
    return pic(L)


def tr4566_q3_corrige():
    TRX["4566_q3"] = (200 * 3, 200 * 6)
    return fig_times("Entrées", "Prix des entrées", "3 entrées", "6 euros", "6 entrées", "12 euros", r"$\times2$", "Sans l'inscription",
                     "Les entrées seules sont proportionnelles")


def tr4567_q3_corrige():
    TRX["4567_q3"] = (80 - 72,)
    return _bande("Réservoir de 80 L", [(72, "72 L versés", G), (8, "8 L", B)], "80 − 72 = 8 L encore disponibles")


def tr4569_q1_corrige():
    TRX["4569_q1"] = 900 * 2
    return fig_times("Pains", "Prix", "6 pains", "9 euros", "12 pains", "18 euros", r"$\times2$", "Chez Amandine",
                     "12 = 2 × 6 : prix doublé")


def tr4570_q1_corrige():
    TRX["4570_q1"] = (8 * 100, 800 // 80)
    return _bande("8 m = 800 cm", [(80, "80 cm", G)] + [(80, "", G)] * 9, "800 = 10 × 80 : dix fois la longueur connue")


NOUVELLES = ("cours_tr_tableau", "cours_tr_unite", "cours_tr_addition", "cours_tr_triple", "cours_tr_vitesse",
             "tr4557_q1_corrige", "tr4557_q2_corrige", "tr4558_q1_corrige", "tr4558_q3_corrige", "tr4559_q1_corrige",
             "tr4559_q3_corrige", "tr4562_q3_corrige", "tr4564_q3_corrige", "tr4566_q2_corrige", "tr4566_q3_corrige",
             "tr4567_q3_corrige", "tr4569_q1_corrige", "tr4570_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
