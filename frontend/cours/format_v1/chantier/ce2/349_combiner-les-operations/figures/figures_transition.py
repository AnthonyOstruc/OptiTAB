# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), B, G du
chapitre). Toute égalité dessinée suit la forme « a × b = c » (signes ×, +, −, ÷ et nombres simples), comme
l'exige verif_349_origine ; les valeurs sont recalculées ici (TRX) et recontrôlées dans verif_transition_349.py."""

TRX = {}
O = "otOrange"
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">")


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


def _eq(a, op, b):
    r = {"×": a * b, "+": a + b, "−": a - b, "÷": a // b}[op]
    return f"{a} {op} {b} = {r}", r


def _calc(titre, liste, notes=()):
    """Une égalité par ligne, chacune dans une case verte."""
    rows, vals = [], []
    for a, op, b in liste:
        t, r = _eq(a, op, b)
        rows.append([_b(t, G)])
        vals.append(r)
    return _rangees(titre, rows, notes), vals


def _plan(titre, etapes, notes=()):
    row = []
    for k, e in enumerate(etapes):
        if k:
            row.append(("o", FL, B))
        row.append(_b(e, G if k == len(etapes) - 1 else B))
    return _rangees(titre, [row], notes)


# ====================================================================== COURS
def cours_tr_tables():
    fig, v = _calc("Deux groupes, puis le total", [(3, "×", 8), (2, "×", 5), (24, "+", 10)])
    TRX["cours_tr_tables"] = v
    return fig


def cours_tr_partage():
    fig, v = _calc("Réunir, puis partager", [(2, "×", 9), (18, "÷", 3)])
    TRX["cours_tr_partage"] = v
    return fig


def cours_tr_monnaie():
    fig, v = _calc("Le prix, puis la monnaie", [(2, "×", 8), (20, "−", 16)])
    TRX["cours_tr_monnaie"] = v
    return fig


def cours_tr_kit():
    fig, v = _calc("Un kit, puis plusieurs kits", [(4, "+", 3), (5, "×", 7)])
    TRX["cours_tr_kit"] = v
    return fig


def cours_tr_ordre():
    TRX["cours_tr_ordre"] = ("réunir", "retirer", "partager")
    return _plan("Trois étapes dans l'ordre", ["réunir", "retirer", "partager"], ["On ne partage qu'à la fin"])


# ================================================================== CORRIGÉS
def tr4752_q1_corrige():
    TRX["4752_q1"] = 3
    return _plan("Prévoir les calculs", ["tables de 6", "tables de 4", "addition"], ["Deux produits, puis une addition"])


def tr4752_q2_corrige():
    fig, v = _calc("Les places de chaque sorte", [(5, "×", 6), (4, "×", 4)])
    TRX["4752_q2"] = v
    return fig


def tr4753_q1_corrige():
    TRX["4753_q1"] = 2
    return _plan("Avant la monnaie", ["prix des albums", "monnaie"], ["Multiplier, puis soustraire"])


def tr4753_q2_corrige():
    fig, v = _calc("Le prix des albums", [(6, "×", 8)], ["48 euros d'achats"])
    TRX["4753_q2"] = v
    return fig


def tr4754_q1_corrige():
    TRX["4754_q1"] = 2
    return _plan("Tout réunir d'abord", ["les 3 boîtes", "4 parts égales"], ["On partage tous les feutres"])


def tr4754_q2_corrige():
    fig, v = _calc("Les feutres disponibles", [(3, "×", 12)])
    TRX["4754_q2"] = v
    return fig


def tr4755_q1_corrige():
    TRX["4755_q1"] = 2
    return _rangees("Ce que compte le produit", [[_b("7 paquets de 25"), ("o", "les cartes des paquets", B)], [_b("+ 18", G), ("o", "les cartes à côté", G)]])


def tr4755_q2_corrige():
    fig, v = _calc("Les cartes des paquets", [(7, "×", 25)])
    TRX["4755_q2"] = v
    return fig


def tr4756_q1_corrige():
    TRX["4756_q1"] = 3
    return _plan("Trois étapes", ["sacs", "toutes les pommes", "un panier"], ["Ajouter les 12 pommes avant de partager"])


def tr4756_q2_corrige():
    fig, v = _calc("Les pommes à répartir", [(4, "×", 9), (36, "+", 12)])
    TRX["4756_q2"] = v
    return fig


def tr4757_q1_corrige():
    fig, v = _calc("Un seul kit", [(6, "+", 3)], ["Puis on répète le kit 5 fois"])
    TRX["4757_q1"] = v
    return fig


def tr4758_q1_corrige():
    TRX["4758_q1"] = 3
    return _plan("Trois étapes", ["carnets", "tous les achats", "monnaie"], ["Le stylo est compté une seule fois"])


def tr4758_q2_corrige():
    fig, v = _calc("Les achats", [(4, "×", 6), (24, "+", 3)])
    TRX["4758_q2"] = v
    return fig


def tr4759_q2_corrige():
    fig, v = _calc("Une pochette avant l'ajout", [(72, "÷", 8)])
    TRX["4759_q2"] = v
    return fig


def tr4760_q2_corrige():
    fig, v = _calc("Les crayons à distribuer", [(24, "+", 18), (42, "−", 6)])
    TRX["4760_q2"] = v
    return fig


NOUVELLES = ("cours_tr_tables", "cours_tr_partage", "cours_tr_monnaie", "cours_tr_kit", "cours_tr_ordre",
             "tr4752_q1_corrige", "tr4752_q2_corrige", "tr4753_q1_corrige", "tr4753_q2_corrige", "tr4754_q1_corrige",
             "tr4754_q2_corrige", "tr4755_q1_corrige", "tr4755_q2_corrige", "tr4756_q1_corrige", "tr4756_q2_corrige",
             "tr4757_q1_corrige", "tr4758_q1_corrige", "tr4758_q2_corrige", "tr4759_q2_corrige", "tr4760_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
