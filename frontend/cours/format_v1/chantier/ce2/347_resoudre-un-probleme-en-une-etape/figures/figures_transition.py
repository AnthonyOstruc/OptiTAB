# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), parts(),
compare(), B, G du chapitre). Données, inconnues et calculs recalculés ici (TRX), recontrôlés dans
verif_transition_347.py. La correspondance du chapitre n'est pas modifiée."""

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


# ====================================================================== COURS
def cours_tr_partie():
    TRX["cours_tr_partie"] = 1500 - 620
    return parts(1500, 620, "seconde", True, title="1 500 billes : 620 rouges, combien de bleues ?", labels=("rouges", "bleues"))


def cours_tr_tout():
    TRX["cours_tr_tout"] = 450 + 750
    return parts(1200, 450, "tout", True, title="450 garçons et 750 filles", labels=("garçons", "filles"))


def cours_tr_ecart():
    TRX["cours_tr_ecart"] = 600 - 430
    return compare(430, 600, "ecart", True, title="Combien de plus ?", names=("Léo", "Mia"))


def cours_tr_petite():
    TRX["cours_tr_petite"] = 400 - 150
    return compare(250, 400, "petite", True, title="400, soit 150 de plus que Tom", names=("Tom", "Ana"))


# ================================================================== CORRIGÉS
def tr4734_q1_corrige():
    TRX["4734_q1"] = (1245, 876)
    return _rangees("Ce que comptent les nombres", [[_b("1 245 cahiers bleus")], [_b("876 cahiers rouges")], [_b("Total : ?", G)]])


def tr4734_q2_corrige():
    TRX["4734_q2"] = 1245 + 876
    return _rangees("Le « ? » est sur le tout", [[_b("partie"), ("o", "+", B), _b("partie"), ("o", FL, B), _b("addition", G)]])


def tr4735_q1_corrige():
    TRX["4735_q1"] = (2500, 675)
    return _rangees("Départ, retrait, reste", [[_b("départ : 2 500")], [_b("retrait : 675")], [_b("reste : ?", G)]])


def tr4735_q2_corrige():
    TRX["4735_q2"] = (2500 + 675, 2500 - 675)
    return _rangees("Additionner ou soustraire ?", [[_b("2 500 + 675", O), ("o", "plus que le départ : faux", O)],
                                                    [_b("2 500 $-$ 675", G), ("o", "ce qui reste", G)]])


def tr4736_q1_corrige():
    TRX["4736_q1"] = 3480 - 2756
    return _rangees("Toutes les places", [[_b("3 480 places"), ("o", "=", B), _b("2 756 occupées"), ("o", "+", B), _b("libres ?", G)]],
                    ["Calcul : 3 480 $-$ 2 756"])


def tr4736_q3_corrige():
    TRX["4736_q3"] = (3524, 3480)
    return _rangees("3 524 places libres ?", [[_b("3 524", O), ("o", "plus que les 3 480 places de la salle", O)]],
                    ["Une partie ne dépasse pas le tout"])


def tr4737_q1_corrige():
    TRX["4737_q1"] = (475, 2130)
    return _rangees("Avant, livraison, après", [[_b("avant : ?", G), ("o", "+ 475", B), ("o", FL, B), _b("après : 2 130")]])


def tr4737_q2_corrige():
    TRX["4737_q2"] = 2130 - 475
    return _rangees("Revenir en arrière", [[_b("après : 2 130"), ("o", "$-$ 475", B), ("o", FL, B), _b("avant", G)]],
                    ["On retire ce qui a été ajouté"])


def tr4738_q1_corrige():
    TRX["4738_q1"] = (457, 268)
    return _rangees("Avant le don", [[_b("départ : ?", G), ("o", "$-$ 268", B), ("o", FL, B), _b("reste : 457")]],
                    ["Le départ est plus grand que 457"])


def tr4738_q3_corrige():
    TRX["4738_q3"] = 725 - 268
    return _rangees("Rejouer le don", [[_b("725"), ("o", "$-$ 268", B), ("o", FL, B), _b("457", G)]], ["On retrouve le reste de l'énoncé"])


def tr4739_q1_corrige():
    TRX["4739_q1"] = (1435, 1680)
    return _rangees("L'écart", [[_b("B : 1 680")], [_b("A : 1 435"), ("o", "+ écart ?", G)]], ["L'écart : ce qui dépasse la petite collection"])


def tr4739_q3_corrige():
    TRX["4739_q3"] = 1435 + 245
    return _rangees("Compléter jusqu'à la grande", [[_b("1 435"), ("o", "+ 245", B), ("o", FL, B), _b("1 680", G)]])


def tr4740_q1_corrige():
    TRX["4740_q1"] = (1250, 375)
    return _rangees("Qui en a le plus ?", [[_b("Lina : 1 250"), ("o", "la plus grande", G)], [_b("Noé : ?"), ("o", "375 de moins", G)]])


def tr4740_q3_corrige():
    TRX["4740_q3"] = 875 + 375
    return _rangees("Contrôler la comparaison", [[_b("875"), ("o", "+ 375", B), ("o", FL, B), _b("1 250", G)]], ["Lina a bien 375 images de plus"])


def tr4741_q1_corrige():
    TRX["4741_q1"] = (840, 125)
    return _rangees("La plus chère", [[_b("A : 8,40 euros"), ("o", "1,25 euro de moins", B)], [_b("B : ?", G), ("o", "1,25 euro de plus", G)]])


NOUVELLES = ("cours_tr_partie", "cours_tr_tout", "cours_tr_ecart", "cours_tr_petite",
             "tr4734_q1_corrige", "tr4734_q2_corrige", "tr4735_q1_corrige", "tr4735_q2_corrige", "tr4736_q1_corrige",
             "tr4736_q3_corrige", "tr4737_q1_corrige", "tr4737_q2_corrige", "tr4738_q1_corrige", "tr4738_q3_corrige",
             "tr4739_q1_corrige", "tr4739_q3_corrige", "tr4740_q1_corrige", "tr4740_q3_corrige", "tr4741_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
