# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
piece(), material(), B, G du chapitre). Chiffres et valeurs recalculés ici depuis les nombres (TRX), recontrôlés
dans verif_transition_333.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"


def _ecrit(k):
    """4205 → « 4 205 » (espace des milliers)."""
    s = str(k)
    return s if len(s) < 4 else s[:-3] + " " + s[-3:]


def _valeurs(k):
    c = str(k).zfill(4)
    return [_ecrit(int(d) * 10 ** (3 - j)) for j, d in enumerate(c)]


def _rangs(titre, lignes, notes=(), valeurs=None, cols="MCDU"):
    """Tableau de numération : lignes = (étiquette, nombre, rangs mis en vert, rangs en orange)."""
    w, x0 = 1.15, 2.9
    rows = [(lab, list(str(k).zfill(len(cols))), vert, orange) for lab, k, vert, orange in lignes]
    if valeurs is not None:
        rows.append(("Valeur", _valeurs(valeurs), set(range(len(cols))), set()))
    top = len(rows) * .8
    mil = x0 + len(cols) * w / 2
    L = [n(mil, top + 1.25, titre)]
    for j, c in enumerate(cols):
        L += [rect(x0 + j * w, top, w, .6, B, B + "!10"), n(x0 + j * w + w / 2, top + .3, c)]
    for i, (lab, chiffres, vert, orange) in enumerate(rows):
        y = top - (i + 1) * .8
        L.append(n(1.3, y + .3, lab))
        for j, d in enumerate(chiffres):
            c = G if j in vert else (O if j in orange else B)
            L += [rect(x0 + j * w, y, w, .6, c), n(x0 + j * w + w / 2, y + .3, d, c)]
    for k, t in enumerate(notes):
        L.append(n(mil, -.6 - k * .65, t, G))
    return pic(L)


def _mots(titre, lignes, notes=()):
    """Un nombre lu en morceaux : lignes = (nombre, [(morceau, couleur), …])."""
    L = [n(3.4, len(lignes) * .9 + .5, titre)]
    for i, (nb, parts) in enumerate(lignes):
        y = (len(lignes) - 1 - i) * .9
        L.append(n(.5, y + .3, nb))
        x = 1.5
        for p, c in parts:
            w = len(p) * .17 + .45
            L += [rect(x, y, w, .6, c), n(x + w / 2, y + .3, p, c)]
            x += w + .25
    for k, t in enumerate(notes):
        L.append(n(3.4, -.6 - k * .65, t, G))
    return pic(L)


def _chaine(titre, vals, pas, note):
    L = [n(3.3, 1.9, titre)]
    for k, v in enumerate(vals):
        x = k * 2.0
        c = G if k == len(vals) - 1 else B
        L += [rect(x, 0, 1.3, .6, c), n(x + .65, .3, _ecrit(v), c)]
        if k:
            L += [line(x - .65, .3, x - .05, .3, B, "->"), n(x - .35, 1.05, pas)]
    L.append(n(3.3, -.6, note, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_tableau():
    TRX["cours_tr_tableau"] = (6248, [6000, 200, 40, 8])
    return _rangs("Un chiffre par rang", [("Nombre", 6248, set(), set())], ["6 248 = 6 000 + 200 + 40 + 8"], valeurs=6248)


def cours_tr_echange():
    TRX["cours_tr_echange"] = 10 * 100
    L = [n(3.6, 1.2, "10 centaines = 1 millier")]
    for k in range(10):
        L += piece(k * .55, 0, 1)
    L += [line(5.55, 0, 6.35, 0, B, "->")] + piece(6.9, 0, 0, G)
    L.append(n(3.6, -.95, "Dix plaques de cent font un gros cube de mille", G))
    return pic(L)


def cours_tr_dizaines():
    TRX["cours_tr_dizaines"] = (70, 80, 90)
    return _mots("De 70 à 99", [("70", [("soixante-dix", B)]), ("71", [("soixante-et-onze", B)]),
                                ("80", [("quatre-vingts", G)]), ("90", [("quatre-vingt-dix", B)])],
                 ["80 : quatre-vingts prend un s"])


def cours_tr_saut():
    TRX["cours_tr_saut"] = [5700 + 100 * k for k in range(4)]
    return _chaine("De cent en cent", TRX["cours_tr_saut"], "+100", "10 centaines font 1 millier : 6 000")


# ================================================================== CORRIGÉS
def tr4608_q2_corrige():
    TRX["4608_q2"] = (4205, "0" == str(4205)[2])
    return _mots("Lire 4 205 en deux morceaux", [("4 205", [("quatre-mille", G), ("deux-cent-cinq", G)])],
                 ["Rang des dizaines : aucun groupe, d’où le 0"])


def tr4608_q3_corrige():
    TRX["4608_q3"] = _valeurs(4205)
    return _rangs("Décomposer 4 205", [("Nombre", 4205, {0}, set())], ["4 205 = 4 000 + 200 + 5", "Le 4 des milliers vaut 4 000"], valeurs=4205)


def tr4609_q1_corrige():
    TRX["4609_q1"] = (1060, 7008, 9120)
    return _rangs("Trois nombres dans le tableau", [("1 060", 1060, {1, 3}, set()), ("7 008", 7008, {1, 2}, set()),
                                                   ("9 120", 9120, {3}, set())], ["Un 0 garde chaque rang vide"])


def tr4609_q3_corrige():
    TRX["4609_q3"] = (7080, 7008)
    return _rangs("Où est le chiffre 8 ?", [("7 080", 7080, {2}, set()), ("7 008", 7008, {3}, set())],
                  ["8 dizaines ou 8 unités : deux nombres différents"])


def tr4610_q1_corrige():
    TRX["4610_q1"] = (2480, 6003)
    return _mots("Écrire en lettres", [("2 480", [("deux-mille", G)]), ("", [("quatre-cent-quatre-vingts", G)]),
                                       ("6 003", [("six-mille", G), ("trois", G)])],
                 ["cent suivi d’un nombre : pas de s", "quatre-vingts en fin de nombre : s"])


def tr4610_q2_corrige():
    TRX["4610_q2"] = (6003, 6030)
    return _rangs("Les zéros gardent les rangs", [("6 003", 6003, {1, 2}, set()), ("6 030", 6030, {2}, set())],
                  ["6 003 : ni centaine ni dizaine", "6 030 : 3 dizaines"])


def tr4611_q1_corrige():
    TRX["4611_q1"] = _valeurs(5726)
    return _rangs("La valeur de chaque chiffre", [("Nombre", 5726, set(), set())], ["5 726 = 5 000 + 700 + 20 + 6"], valeurs=5726)


def tr4611_q3_corrige():
    TRX["4611_q3"] = 5726 + 100
    return _rangs("Une centaine de plus", [("Avant", 5726, set(), {1}), ("Après", 5826, {1}, set())],
                  ["Seul le chiffre des centaines change : 7 devient 8"])


def tr4612_q2_corrige():
    TRX["4612_q2"] = 8000 + 40 + 9
    return _rangs("Écrire 8 049", [("Nombre", 8049, {1}, set())], ["huit-mille-quarante-neuf", "0 : aucune centaine"])


def tr4612_q3_corrige():
    TRX["4612_q3"] = 8000 + 400 + 9
    return material([8, 4, 0, 9], True, "8 409 : le 0 passe aux dizaines", title="Quatre plaques au lieu des barres")


def tr4613_q2_corrige():
    TRX["4613_q2"] = (3999 + 1, 4002)
    L = [n(3.0, 3.2, "De 3 999 à 4 000 : trois échanges")]
    for i, t in enumerate(["10 unités font 1 dizaine", "10 dizaines font 1 centaine", "10 centaines font 1 millier"]):
        y = 1.9 - i * .85
        L += [rect(.5, y, 5, .6, G, G + "!10"), n(3.0, y + .3, t, G)]
    L.append(n(3.0, -.7, "4 002 : quatre-mille-deux", G))
    return pic(L)


def tr4614_q1_corrige():
    TRX["4614_q1"] = _valeurs(1208)
    return _rangs("Inventaire : 1 208 livres", [("Nombre", 1208, set(), set())], ["1 208 = 1 000 + 200 + 8", "mille-deux-cent-huit"], valeurs=1208)


def tr4615_q3_corrige():
    autre = "2508"
    TRX["4615_q3"] = (sorted(autre) == sorted("0258"), int(autre))
    L = [n(2.3, 2.0, "Un autre nombre qui commence par 2")]
    for j, k in enumerate(autre):
        L += [rect(j * 1.2, 0, .9, .8, G), n(j * 1.2 + .45, .4, k, G)]
    L += [n(2.3, -.65, "2 508 : chaque carte une seule fois", G), n(2.3, -1.3, "2 058 : deux-mille-cinquante-huit", G)]
    return pic(L)


def tr4616_q2_corrige():
    TRX["4616_q2"] = (300, 30)
    return _rangs("La valeur du chiffre 3", [("Lina", 6304, set(), {1}), ("Corrigé", 6034, {2}, set())],
                  ["6 304 : le 3 vaut 300", "6 034 : le 3 vaut 30"])


def tr4616_q3_corrige():
    TRX["4616_q3"] = 6000 + 300 + 40
    return _rangs("Six-mille-trois-cent-quarante", [("Nombre", 6340, {3}, set())], ["6 340 : le 0 garde le rang des unités"])


NOUVELLES = ("cours_tr_tableau", "cours_tr_echange", "cours_tr_dizaines", "cours_tr_saut",
             "tr4608_q2_corrige", "tr4608_q3_corrige", "tr4609_q1_corrige", "tr4609_q3_corrige", "tr4610_q1_corrige",
             "tr4610_q2_corrige", "tr4611_q1_corrige", "tr4611_q3_corrige", "tr4612_q2_corrige", "tr4612_q3_corrige",
             "tr4613_q2_corrige", "tr4614_q1_corrige", "tr4615_q3_corrige", "tr4616_q2_corrige", "tr4616_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
