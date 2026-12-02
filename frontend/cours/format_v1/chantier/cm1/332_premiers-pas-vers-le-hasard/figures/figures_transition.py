# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
axis(), bag_draw(), combo(), B, G, O du chapitre). Effectifs et positions sur le segment recalculés ici (TRX),
recontrôlés dans verif_transition_332.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}


def _rond(x, y, t, c=B):
    return [rf'\draw[{c},fill={c}!8,line width=.85pt] ({x:.6f},{y:.6f}) circle (.6);', n(x, y, t, c)]


def _barres(titre, lignes, note, s=.8):
    """Barres horizontales : (étiquette, longueur en unités, remplissage, texte à droite)."""
    L = [n(2.6, len(lignes) * .9 + .5, titre)]
    for j, (lab, v, fill, txt) in enumerate(lignes):
        y = (len(lignes) - 1 - j) * .9
        L += [n(.0, y + .3, lab), rect(1.2, y, v * s, .6, B, fill),
              rf'\node[text={G},anchor=west] at ({1.2 + v * s + .2:.6f},{y + .3:.6f}) {{{txt}}};']
    L.append(n(2.6, -.6, note, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_aleatoire():
    TRX["cours_tr_aleatoire"] = 6
    L = [n(2.6, 2.1, "Lancer un dé : on ne sait pas à l’avance"), rect(0, 0, 1.2, 1.2), n(.6, .6, "?"),
         line((1.5, .6), (2.5, .6), B, "->"), n(4.3, .6, "1, 2, 3, 4, 5 ou 6", G), n(2.6, -.7, "Six issues possibles", G)]
    return pic(L)


def cours_tr_issues():
    TRX["cours_tr_issues"] = (2 + 1 + 1, 3)
    L = bag_draw([2, 1, 1], ["red!25", "blue!20", "green!35"], ["R", "B", "V"], (.8, 0), title="Quatre jetons, trois couleurs")
    L += [n(2.0, -.85, "R : rouge ; B : bleu ; V : vert"), n(2.0, -1.6, "Issues : rouge, bleu, vert", G)]
    return pic(L)


def cours_tr_trois():
    TRX["cours_tr_trois"] = (0, 1, 6)
    L = [n(3.6, 2.0, "Avec un dé à six faces")]
    for k, (titre, txt) in enumerate([("Impossible", "Obtenir 7"), ("Possible", "Obtenir 4"), ("Certain", "De 1 à 6")]):
        x = k * 2.6
        L += [n(x + 1.1, 1.15, titre, G), rect(x, 0, 2.2, .7), n(x + 1.1, .35, txt)]
    return pic(L)


def cours_tr_comparer():
    TRX["cours_tr_comparer"] = (1, 4)
    return combo([("V", .2)], ["1 vert contre 4 jaunes : peu probable"], "Comparer les deux groupes",
                 ([1, 4], ["green!35", "yellow!45"], ["V", "J"], "V : vert ; J : jaune"))


def cours_tr_memoire():
    TRX["cours_tr_memoire"] = 3
    L = [n(2.9, 1.7, "Pièce équilibrée : trois piles de suite")]
    for k in range(3):
        L += [rect(k * 1.0, 0, .75, .75), n(k * 1.0 + .375, .375, "P")]
    L += [line((3.0, .375), (3.9, .375), B, "->"), rect(4.1, 0, 1.6, .75, G, G + "!10"), n(4.9, .375, "P ou F", G)]
    L.append(n(2.9, -.7, "Le suivant : encore une chance sur deux", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4587_q1_corrige():
    TRX["4587_q1"] = ("lancer", "poser")
    L = [n(2.6, 2.4, "Lancer ou poser le dé"), n(1.0, 1.6, "Lancer"), n(4.2, 1.6, "Poser"),
         rect(.4, 0, 1.2, 1.2), n(1.0, .6, "?"), rect(3.6, 0, 1.2, 1.2), n(4.2, .6, "4"),
         n(1.0, -.6, "Aléatoire", G), n(4.2, -.6, "Choisi", O), n(2.6, -1.4, "Seul le lancer est aléatoire", G)]
    return pic(L)


def tr4587_q2_corrige():
    tom = [1, 2, 3, 3, 4, 5, 6, 7]
    vues, faux = set(), []
    for i, v in enumerate(tom):
        faux.append(v in vues or v not in range(1, 7))
        vues.add(v)
    TRX["4587_q2"] = sorted(set(v for v in tom if 1 <= v <= 6))
    L = [n(3.0, 1.4, "La liste de Tom")]
    for i, (v, f) in enumerate(zip(tom, faux)):
        x = i * .75
        L += [rect(x, 0, .6, .6, O if f else G, (O if f else G) + "!12"), n(x + .3, .3, str(v), O if f else G)]
    L += [n(3 * .75 + .3, -.45, "doublon", O), n(7 * .75 + .3, -.45, "impossible", O)]
    L.append(n(3.0, -1.3, "Issues : 1, 2, 3, 4, 5, 6", G))
    return pic(L)


def tr4589_q1_corrige():
    TRX["4589_q1"] = (1, 1)
    L = [n(1.9, 1.5, "Pièce équilibrée : deux issues")] + _rond(.6, 0, "Pile") + _rond(3.2, 0, "Face")
    L.append(n(1.9, -1.2, "1 issue contre 1 : une chance sur deux", G))
    return pic(L)


def tr4589_q3_corrige():
    TRX["4589_q3"] = (8, 32 - 8, 16, 32 - 16)
    s = .17
    L = [n(2.7, 2.9, "32 cartes"), n(2.7, 2.25, "Tirer un cœur")]
    L += [rect(0, 1.3, 8 * s, .6, G, G + "!15"), n(4 * s, 1.6, "8", G), rect(8 * s, 1.3, 24 * s, .6, B, B + "!8"), n(20 * s, 1.6, "24 autres")]
    L += [n(2.7, .95, "Tirer rouge"), rect(0, 0, 16 * s, .6, G, G + "!15"), n(8 * s, .3, "16 rouges", G),
          rect(16 * s, 0, 16 * s, .6, B, B + "!8"), n(24 * s, .3, "16 noires")]
    L.append(n(2.7, -.65, "8 contre 16 : rouge plus probable que cœur", G))
    return pic(L)


def tr4588_q2_corrige():
    TRX["4588_q2"] = (1, 3)
    return combo([("R", .25)], ["1 rouge contre 3 bleus", "Moins d’une chance sur deux : peu probable"], "Tirer rouge",
                 ([1, 3], ["red!25", "blue!20"], ["R", "B"], "R : rouge ; B : bleu"))


def tr4590_q1_corrige():
    TRX["4590_q1"] = (4, 3, 1)
    return _barres("Secteurs de chaque résultat", [("Perdu", 4, "gray!10", "4"), ("Bonbon", 3, O + "!20", "3"), ("Peluche", 1, B + "!12", "1")],
                   "4, 3 et 1 secteurs : chances différentes")


def tr4591_q3_corrige():
    TRX["4591_q3"] = (10, 490)
    return combo([("G", .02), ("P", .98)], ["Gagner : peu probable, pas impossible", "Perdre : probable", "Gagnant ou perdant : certain"],
                 "Classer les évènements")


def tr4592_q1_corrige():
    ev = {"A : obtenir 7": [v for v in range(1, 7) if v == 7], "B : obtenir 6": [6], "C : nombre pair": [v for v in range(1, 7) if v % 2 == 0],
          "D : de 1 à 6": list(range(1, 7))}
    TRX["4592_q1"] = [len(v) for v in ev.values()]
    L = [n(3.2, 4.0, "Numéros qui réalisent chaque évènement")]
    for j, (lab, vs) in enumerate(ev.items()):
        y = 2.7 - j * .9
        L += [n(1.2, y + .3, lab), rect(3.0, y, 3.4, .6, G, G + "!10"), n(4.7, y + .3, ", ".join(map(str, vs)) if vs else "aucun", G)]
    return pic(L)


def tr4593_q3_corrige():
    TRX["4593_q3"] = (3 - 1, 3 + 1)
    return combo([("V", 1 / 3)], ["2 verts contre 4 rouges", "Moins d’une chance sur deux"], "Après l’échange",
                 ([2, 4], ["green!35", "red!25"], ["V", "R"], "V : vert ; R : rouge"))


def tr4595_q3_corrige():
    TRX["4595_q3"] = (270, 90)
    return _barres("Comparer la taille des zones", [("Bleue", 4.5, B + "!12", "grande"), ("Orange", 1.5, O + "!25", "petite")],
                   "Deux couleurs, zones inégales : bleu plus probable")


def tr4594_q2_corrige():
    TRX["4594_q2"] = ("face", "pile possible")
    return _barres("Pièce truquée, face favorisée", [("Face", 4, B + "!12", "plus probable"), ("Pile", 1.5, O + "!25", "possible")],
                   "Face plus probable, mais pas certain", s=.7)


def tr4601_q1_corrige():
    sac = {"A : rouge": 2, "B : vert": 3, "C : noir": 5}
    TRX["4601_q1"] = (2, 3, 5, sum(sac.values()))
    L = [n(2.8, 4.0, "10 jetons dans le sac")]
    for j, (lab, k) in enumerate(list(sac.items()) + [("D : une des trois", 10)]):
        y = 2.7 - j * .9
        L += [n(1.2, y + .3, lab), rect(3.0, y, 2.2, .6, G, G + "!10"), n(4.1, y + .3, f"{k} jetons", G)]
    L.append(n(2.8, -.6, "2 + 3 + 5 = 10", G))
    return pic(L)


def tr4601_q3_corrige():
    TRX["4601_q3"] = (5, 2 + 3)
    L = [n(2.9, 3.0, "Noir contre pas noir")]
    L += bag_draw([5], [B + "!12"], ["N"], (.8, 1.6)) + [n(6.0, 1.6, "Noirs : 5", G)]
    L += bag_draw([2, 3], ["red!25", "green!35"], ["R", "V"], (.8, .4)) + [n(6.0, .4, "Pas noirs : 5", G)]
    L.append(n(2.9, -.6, "5 contre 5 : même chance, noir pas obligatoire", G))
    return pic(L)


NOUVELLES = ("cours_tr_aleatoire", "cours_tr_issues", "cours_tr_trois", "cours_tr_comparer", "cours_tr_memoire",
             "tr4587_q1_corrige", "tr4587_q2_corrige", "tr4589_q1_corrige", "tr4589_q3_corrige", "tr4588_q2_corrige",
             "tr4590_q1_corrige", "tr4591_q3_corrige", "tr4592_q1_corrige", "tr4593_q3_corrige", "tr4595_q3_corrige",
             "tr4594_q2_corrige", "tr4601_q1_corrige", "tr4601_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
