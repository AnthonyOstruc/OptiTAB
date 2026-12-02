# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
dot(), array(), B, G du chapitre). Produits, facteurs et multiples recalculés ici (TRX), recontrôlés dans
verif_transition_339.py. La correspondance du chapitre n'est pas modifiée."""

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


def _eg(a, b, c=G):
    """Une égalité de produit dans une case : « a × b = a·b »."""
    return ("b", f"{a} {X} {b} = {a * b}", c)


def _ligne(pas, nb, titre, notes, impairs_orange=False):
    L = [n(nb * .5, 1.9, titre, B, 13), line(-.2, 0, nb + .4, 0, B, "->")]
    for j in range(nb + 1):
        v = j * pas
        c = O if (impairs_orange and v % 2) else G
        L += [line(j, -.12, j, .12), n(j, -.55, str(v), c, 14)]
        if j < nb:
            L += [line(j, .6, j + 1, .6, G, "->"), n(j + .5, 1.05, f"+{pas}", G, 11)]
    for k, t in enumerate(notes):
        L.append(n(nb * .5, -1.3 - k * .6, t, G, 12))
    return pic(L)


def _retirer(r, c):
    """r rangées de c+1 jetons ; la dernière colonne est barrée : r × c = r × (c+1) − r."""
    L = [n(c * .25, 1.1, f"De {c + 1} à {c} colonnes de {r}", B, 13)]
    for row in range(r):
        for col in range(c + 1):
            x, y = col * .5, -row * .5
            L.append(dot(x, y, G if col < c else B))
            if col == c:
                L += [line(x - .12, y - .12, x + .12, y + .12), line(x - .12, y + .12, x + .12, y - .12)]
    L.append(n(c * .25, -r * .5 - .6, f"{r * (c + 1)} $-$ {r} = {r * c}", G, 14))
    return pic(L)


# ====================================================================== COURS
def cours_tr_ordre():
    TRX["cours_tr_ordre"] = (4 * 3, 3 * 4)
    return array(4, 3, True, title="4 rangées de 3, ou 3 colonnes de 4", footer=f"4 {X} 3 = 3 {X} 4 = 12")


def cours_tr_addition():
    TRX["cours_tr_addition"] = (6 + 6 + 6, 3 * 6)
    return array(3, 6, True, title="6 + 6 + 6", footer=f"3 {X} 6 = 18")


def cours_tr_facteur():
    TRX["cours_tr_facteur"] = 35 // 5
    L = [n(4.0, 1.2, f"5 {X} ? = 35 : 5 paquets égaux", B, 13)]
    for k in range(5):
        L += [rect(k * 1.7, -.45, 1.3, .9, G), n(k * 1.7 + .65, 0, "7", G, 18)]
    L.append(n(4.0, -1.2, f"5 {X} 7 = 35", G, 14))
    return pic(L)


def cours_tr_moinsun():
    TRX["cours_tr_moinsun"] = 4 * 10 - 4
    return _retirer(4, 9)


def cours_tr_multiples5():
    TRX["cours_tr_multiples5"] = [5 * k for k in range(7)]
    return _ligne(5, 6, "Les multiples de 5", ["Ils finissent par 0 ou par 5"])


def cours_tr_zero():
    TRX["cours_tr_zero"] = (0 * 6, 1 * 6, 10 * 6)
    return _rangees("Zéro, un et dix paquets de 6", [[_eg(0, 6)], [_eg(1, 6)], [_eg(10, 6)]], ["Aucun paquet : rien"])


def cours_tr_unites():
    TRX["cours_tr_unites"] = ([0, 2, 4, 6, 8], [1, 3, 5, 7, 9])
    return _rangees("Le chiffre des unités", [[("o", "pair :", G)] + [("b", str(d), G) for d in (0, 2, 4, 6, 8)],
                                              [("o", "impair :", O)] + [("b", str(d), O) for d in (1, 3, 5, 7, 9)]])


# ================================================================== CORRIGÉS
def tr4662_q2_corrige():
    TRX["4662_q2"] = 7 * 4
    return array(7, 4, True, title="Lu par colonnes : 7 groupes de 4", footer=f"7 {X} 4 = 28")


def tr4662_q3_corrige():
    TRX["4662_q3"] = (4, 7, 28)
    L = [n(2.2, 1.3, "Nommer les rôles", B, 14)]
    for x, v in [(0, "4"), (1.1, X), (2.2, "7"), (3.3, "="), (4.4, "28")]:
        L.append(n(x, 0, v, B, 18))
    for j, lab in enumerate(["facteur", "facteur", "produit"]):
        L += [line(j * 2.2, -.4, j * 2.2, -.9, G), n(j * 2.2, -1.5, lab, G, 13)]
    L.append(n(2.2, -2.3, "28 : multiple de 4 et de 7", G, 13))
    return pic(L)


def tr4663_q1_corrige():
    TRX["4663_q1"] = (7 * 8, 6 * 9, 8 * 8, 9 * 7)
    return _rangees("Les quatre produits", [[_eg(7, 8), _eg(6, 9)], [_eg(8, 8), _eg(9, 7)]])


def tr4664_q2_corrige():
    TRX["4664_q2"] = (72 // 8, 56 // 7)
    return _rangees("Les facteurs manquants", [[_eg(9, 8)], [("b", f"56 = 7 {X} 8", G)]])


def tr4664_q3_corrige():
    TRX["4664_q3"] = (56 - 7, 56 // 7)
    return _rangees("Soustraire ou chercher le facteur ?", [[("b", "56 $-$ 7 = 49", O), ("o", "ne répond pas", O)],
                                                            [_eg(7, 8), ("o", "bon facteur : 8", G)]])


def tr4665_q2_corrige():
    vals = [25, 30, 42, 49, 66]
    TRX["4665_q2"] = [v for v in vals if v % 6 == 0]
    row = [("b", str(v), G if v % 6 == 0 else O) for v in vals]
    return _rangees("Multiples de 6 ?", [row], [f"30 = 6 {X} 5 ; 42 = 6 {X} 7 ; 66 = 6 {X} 11", "25 et 49 : pas de paquets complets"])


def tr4665_q3_corrige():
    TRX["4665_q3"] = 6 * 0
    return _rangees("Zéro paquet de 6", [[("b", f"0 = 6 {X} 0", G)]], ["0 est un multiple de 6"])


def tr4666_q1_corrige():
    TRX["4666_q1"] = (1 * 47, 0 * 83)
    return _rangees("Un groupe ou aucun groupe", [[_eg(1, 47), ("o", "un groupe", G)], [_eg(0, 83), ("o", "aucun groupe", G)]])


def tr4666_q3_corrige():
    TRX["4666_q3"] = (83 + 0, 83 * 0)
    return _rangees("Ajouter zéro ou multiplier par zéro", [[("b", "83 + 0 = 83", B)], [_eg(83, 0)]],
                    ["Multiplier par zéro donne 0"])


def tr4667_q2_corrige():
    TRX["4667_q2"] = (36 % 9, 36 % 4)
    return array(4, 9, True, title="4 rangées de 9", footer="36 : multiple de 9 et de 4")


def tr4668_q3_corrige():
    TRX["4668_q3"] = (7 * 9, 8 * 9, 8 * 9 - 7 * 9)
    return _rangees("Un sac de plus", [[_eg(7, 9, B), ("o", "+ 9", G), ("o", r"$\rightarrow$", B), _eg(8, 9)]],
                    ["Un sac de 9 pommes en plus : 72"])


def tr4669_q3_corrige():
    TRX["4669_q3"] = [3 * k for k in range(1, 6) if (3 * k) % 2]
    return _ligne(3, 5, "Multiples de 3 : pairs ou impairs ?", [f"9 = 3 {X} 3 est impair"], impairs_orange=True)


def tr4670_q1_corrige():
    TRX["4670_q1"] = (49 + 1, 49 + 7)
    return _rangees("Ajouter un jeton ou un groupe ?", [[("b", "49 + 1 = 50", O), ("o", "un seul jeton", O)],
                                                         [("b", "49 + 7 = 56", G), ("o", "un groupe de 7", G)]])


def tr4670_q3_corrige():
    TRX["4670_q3"] = (7 * 8 + 7, 7 * 9)
    return _rangees("Encore un groupe de 7", [[_eg(7, 8, B), ("o", "+ 7", G), ("o", r"$\rightarrow$", B), _eg(7, 9)]])


NOUVELLES = ("cours_tr_ordre", "cours_tr_addition", "cours_tr_facteur", "cours_tr_moinsun", "cours_tr_multiples5",
             "cours_tr_zero", "cours_tr_unites",
             "tr4662_q2_corrige", "tr4662_q3_corrige", "tr4663_q1_corrige", "tr4664_q2_corrige", "tr4664_q3_corrige",
             "tr4665_q2_corrige", "tr4665_q3_corrige", "tr4666_q1_corrige", "tr4666_q3_corrige", "tr4667_q2_corrige",
             "tr4668_q3_corrige", "tr4669_q3_corrige", "tr4670_q1_corrige", "tr4670_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
