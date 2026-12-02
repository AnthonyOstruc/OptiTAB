# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), flow(),
compare_total(), B, G du chapitre). Résultats intermédiaires et finaux recalculés ici (TRX), recontrôlés dans
verif_transition_348.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">").replace("$-$", "-")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.15, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .22 + (.6 if kind == "b" else .25)
            if kind == "b":
                L += [rect(x, y, w, .75, c), n(x + w / 2, y + .375, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + .375, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.45, titre, B, 16))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.15 + .3 - k * .7, t, G, 14))
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _pas(titre, a, op, res, note):
    return _rangees(titre, [[_b(a), ("o", op, B), ("o", FL, B), _b(res, G)]], [note])


# ====================================================================== COURS
def cours_tr_jardin():
    TRX["cours_tr_jardin"] = (500 + 120, 500 + 120 - 240)
    return flow(500, 120, 240, 1, -1, True, "Graines du jardin", ("Départ", "Après l’achat", "Après les semis"), ("achetées", "semées"), "graines")


def cours_tr_billes():
    TRX["cours_tr_billes"] = (64 + 18, 64 + 64 + 18)
    return compare_total(64, 82, True, "Billes de Paul et Jade", ("Paul", "Jade"))


def cours_tr_plan():
    TRX["cours_tr_plan"] = ("intermédiaire", "final")
    return _rangees("Un plan en deux étapes", [[_b("Étape 1"), ("o", "résultat intermédiaire", G)],
                                               [_b("Étape 2"), ("o", "réponse finale", G)]], ["Nommer ce que compte chaque résultat"])


def cours_tr_milieu():
    TRX["cours_tr_milieu"] = (64 + 18, 64 + 82)
    return _rangees("Le milieu n'est pas la fin", [[_b("82", O), ("o", "billes de Jade seulement", O)],
                                                    [_b("146", G), ("o", "billes des deux enfants", G)]])


# ================================================================== CORRIGÉS
def tr4743_q1_corrige():
    TRX["4743_q1"] = 146 + 28
    return _rangees("Deux inconnus différents", [[_b("Lina : 146")], [_b("Noé : 146 + 28", G)], [_b("Ensemble : ?")]],
                    ["D'abord Noé, puis le total"])


def tr4743_q2_corrige():
    TRX["4743_q2"] = 146 + 28
    return _pas("Les images de Noé", "146", "+ 28", "174", "174 images de Noé")


def tr4744_q1_corrige():
    TRX["4744_q1"] = 215 - 47
    return _rangees("Qui a le moins ?", [[_b("Mila : 215"), ("o", "la plus grande", B)], [_b("Sami : 215 $-$ 47", G), ("o", "la plus petite", G)]],
                    ["Puis le total des deux"])


def tr4744_q2_corrige():
    TRX["4744_q2"] = 215 - 47
    return _pas("Les cartes de Sami", "215", "$-$ 47", "168", "168 cartes de Sami")


def tr4745_q1_corrige():
    TRX["4745_q1"] = ("livraison", "utilisation")
    return _rangees("L'ordre des actions", [[_b("2 450"), ("o", "+ 875", B), ("o", FL, B), _b("stock ?", G), ("o", "$-$ 1 268", B), ("o", FL, B), _b("?")]])


def tr4745_q2_corrige():
    TRX["4745_q2"] = 2450 + 875
    return _pas("Après la livraison", "2 450", "+ 875", "3 325 feuilles", "Le stock intermédiaire")


def tr4746_q1_corrige():
    TRX["4746_q1"] = (438 - 125, 87)
    return _rangees("Ce qu'il reste à faire", [[_b("438 $-$ 125"), ("o", "les descentes seulement", B)], [_b("+ 87", G), ("o", "les montées à ajouter", G)]])


def tr4746_q2_corrige():
    TRX["4746_q2"] = 438 - 125
    return _pas("Après les descentes", "438", "$-$ 125", "313", "313 passagers")


def tr4747_q1_corrige():
    TRX["4747_q1"] = ("coupé", "reste")
    return _rangees("Un plan", [[_b("175 + 248"), ("o", "longueur coupée", G)], [_b("850 $-$ coupé"), ("o", "longueur restante", G)]])


def tr4747_q2_corrige():
    TRX["4747_q2"] = 175 + 248
    return _pas("La longueur coupée", "175 cm", "+ 248 cm", "423 cm", "Les deux morceaux réunis")


def tr4748_q1_corrige():
    TRX["4748_q1"] = (178, 35)
    return _rangees("Que compte 178 ?", [[_b("178 livres"), ("o", "romans", G), ("o", "+", B), ("o", "35 documentaires", B)]],
                    ["D'abord tous les romans"])


def tr4748_q2_corrige():
    TRX["4748_q2"] = 178 - 35
    return _pas("Les romans reçus", "178", "$-$ 35", "143 romans", "On retire les documentaires")


def tr4749_q1_corrige():
    TRX["4749_q1"] = ("B", "C")
    return _rangees("Pourquoi B d'abord ?", [[_b("A : 40 g")], [_b("B : 40 g + 15 g", G)], [_b("C : 90 g")]], ["On compare C à B, il faut connaître B"])


def tr4749_q2_corrige():
    TRX["4749_q2"] = 40 + 15
    return _pas("La masse de B", "40 g", "+ 15 g", "55 g", "B pèse 55 g")


def tr4750_q1_corrige():
    TRX["4750_q1"] = (1250, 325)
    return _rangees("La plus petite somme", [[_b("Lina : 12,50 euros"), ("o", "la plus grande", B)], [_b("Sami : 3,25 euros de moins", G)]],
                    ["D'abord Sami, puis les deux ensemble"])


NOUVELLES = ("cours_tr_jardin", "cours_tr_billes", "cours_tr_plan", "cours_tr_milieu",
             "tr4743_q1_corrige", "tr4743_q2_corrige", "tr4744_q1_corrige", "tr4744_q2_corrige", "tr4745_q1_corrige",
             "tr4745_q2_corrige", "tr4746_q1_corrige", "tr4746_q2_corrige", "tr4747_q1_corrige", "tr4747_q2_corrige",
             "tr4748_q1_corrige", "tr4748_q2_corrige", "tr4749_q1_corrige", "tr4749_q2_corrige", "tr4750_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
