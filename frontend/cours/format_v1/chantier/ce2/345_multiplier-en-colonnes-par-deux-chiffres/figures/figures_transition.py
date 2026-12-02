# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(), full(),
one(), encadre_lin(), B, G du chapitre). Lignes intermédiaires et produits recalculés ici (TRX), recontrôlés dans
verif_transition_345.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
X = r"$\times$"


def _vis(t):
    return t.replace(X, "x").replace("$-$", "-").replace(r"$\rightarrow$", ">")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.15, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .24 + (.6 if kind == "b" else .25)
            if kind == "b":
                L += [rect(x, y, w, .75, c), n(x + w / 2, y + .375, t, c, 16)]
            else:
                L.append(n(x + w / 2, y + .375, t, c, 16))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.45, titre, B, 17))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.15 + .3 - k * .7, t, G, 15))
    return pic(L)


def _b(t, c=G):
    return ("b", t, c)


# ====================================================================== COURS
def cours_tr_36_14():
    TRX["cours_tr_36_14"] = (36 * 4, 36 * 10, 36 * 14)
    return full(36, 14, True)


def cours_tr_213_12():
    TRX["cours_tr_213_12"] = (213 * 2, 213 * 10, 213 * 12)
    return full(213, 12, True)


def cours_tr_x30():
    TRX["cours_tr_x30"] = (215 * 3, 215 * 30)
    return _rangees("Multiplier par 30", [[_b(f"215 {X} 3 = 645", B), ("o", f"puis {X} 10", G), ("o", r"$\rightarrow$", B), _b("6 450")]],
                    ["Pas de ligne de zéros à écrire"])


def cours_tr_encadre():
    TRX["cours_tr_encadre"] = (36 * 10, 36 * 14, 36 * 20)
    return encadre_lin(36, 14, 36, 10, 36, 20, "36 × 14 est entre 36 × 10 et 36 × 20")


# ================================================================== CORRIGÉS
def tr4716_q2_corrige():
    TRX["4716_q2"] = (23 * 2, 23 * 10)
    return _rangees("Les deux lignes", [[_b(f"23 {X} 2 = 46"), ("o", "ligne des unités", G)],
                                        [_b(f"23 {X} 10 = 230"), ("o", "ligne des dizaines", G)]])


def tr4717_q2_corrige():
    TRX["4717_q2"] = (46 * 2, 46 * 20)
    return _rangees("La ligne des dizaines", [[_b(f"46 {X} 2 = 92", B), ("o", f"puis {X} 10", G), ("o", r"$\rightarrow$", B), _b("920")]],
                    ["Le 0 des unités : ce sont des dizaines"])


def tr4719_q1_corrige():
    TRX["4719_q1"] = (308 * 5, 308 * 20)
    return _rangees("Les deux produits", [[_b(f"308 {X} 5 = 1 540")], [_b(f"308 {X} 20 = 6 160")]], ["Le zéro de 308 n'est pas sauté"])


def tr4719_q3_corrige():
    TRX["4719_q3"] = (8 * 5, 0 * 5 + 4)
    return _rangees("La colonne du zéro", [[_b(f"8 {X} 5 = 40", B), ("o", "on écrit 0, on retient 4", B)],
                                           [_b(f"0 {X} 5 + 4 = 4"), ("o", "le zéro reçoit la retenue", G)]])


def tr4721_q1_corrige():
    TRX["4721_q1"] = 217 * 0
    return _rangees("La ligne des unités de 30", [[_b(f"217 {X} 0 = 0")]], ["Une ligne de zéros : inutile de l'écrire"])


def tr4724_q1_corrige():
    TRX["4724_q1"] = (34 * 1, 34 * 10)
    return _rangees("Le 1 de 12 vaut une dizaine", [[_b(f"34 {X} 1 = 34", O), ("o", "comme Lina : faux", O)],
                                                    [_b(f"34 {X} 10 = 340"), ("o", "la bonne ligne", G)]])


NOUVELLES = ("cours_tr_36_14", "cours_tr_213_12", "cours_tr_x30", "cours_tr_encadre",
             "tr4716_q2_corrige", "tr4717_q2_corrige", "tr4719_q1_corrige", "tr4719_q3_corrige", "tr4721_q1_corrige",
             "tr4724_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
