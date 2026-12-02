# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(), fmt(),
shift(), chaine_diz(), paquets_mot(), reste_lot(), B, G du chapitre). Produits et rangs recalculés ici (TRX),
recontrôlés dans verif_transition_341.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
X = r"$\times$"


def _vis(t):
    return t.replace(X, "x").replace("$-$", "-").replace(r"$\rightarrow$", ">")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.1, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .2 + (.5 if kind == "b" else .25)
            if kind == "b":
                L += [rect(x, y, w, .65, c), n(x + w / 2, y + .325, t, c, 14)]
            else:
                L.append(n(x + w / 2, y + .325, t, c, 14))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.3, titre, B, 13))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.1 + .3 - k * .6, t, G, 13))
    return pic(L)


def _b(t, c=G):
    return ("b", t, c)


# ====================================================================== COURS
def cours_tr_x10():
    TRX["cours_tr_x10"] = 63 * 10
    return shift(63, 10, True)


def cours_tr_boites():
    TRX["cours_tr_boites"] = 5 * 100
    return paquets_mot(5, 100, "boîtes")


def cours_tr_chaine():
    TRX["cours_tr_chaine"] = (6 * 4, 6 * 40)
    return chaine_diz(6, 4)


# ================================================================== CORRIGÉS
def tr4680_q1_corrige():
    TRX["4680_q1"] = (400, 20, 7, 400 + 20 + 7)
    return _rangees("Les chiffres de 427", [[_b("4 centaines = 400")], [_b("2 dizaines = 20")], [_b("7 unités = 7")]])


def tr4681_q2_corrige():
    TRX["4681_q2"] = 406 * 10
    return _rangees("Le zéro de 406 garde son rang", [[_b("406", B), ("o", "4 C, 0 D, 6 U", B)],
                                                      [_b("4 060"), ("o", "4 M, 0 C, 6 D, 0 U", G)]],
                    ["Sans ce zéro, on écrirait 460 : faux"])


def tr4683_q1_corrige():
    TRX["4683_q1"] = (30 // 10, 70 // 10, 40 // 10)
    return _rangees("Combien de dizaines ?", [[_b("30 = 3 dizaines")], [_b("70 = 7 dizaines")], [_b("40 = 4 dizaines")]])


def tr4684_q2_corrige():
    TRX["4684_q2"] = 47 * 100
    return shift(47, 100, True)


def tr4685_q2_corrige():
    TRX["4685_q2"] = (8 * 7, 70 * 8)
    return chaine_diz(8, 7)


def tr4686_q3_corrige():
    TRX["4686_q3"] = 2400 - 100
    return _rangees("Une boîte de moins", [[_b(f"24 {X} 100 = 2 400", B), ("o", "$-$ 100", O), ("o", r"$\rightarrow$", B), _b("2 300")]],
                    [f"23 {X} 100 = 2 300 trombones reçus"])


def tr4688_q1_corrige():
    TRX["4688_q1"] = (5, 5, 50)
    return _rangees("Que vaut le 5 ?", [[_b("305", B), ("o", "5 unités", B)],
                                        [_b("3 005", O), ("o", "5 unités : faux", O)],
                                        [_b("3 050"), ("o", "5 dizaines : juste", G)]])


NOUVELLES = ("cours_tr_x10", "cours_tr_boites", "cours_tr_chaine",
             "tr4680_q1_corrige", "tr4681_q2_corrige", "tr4683_q1_corrige", "tr4684_q2_corrige",
             "tr4685_q2_corrige", "tr4686_q3_corrige", "tr4688_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
