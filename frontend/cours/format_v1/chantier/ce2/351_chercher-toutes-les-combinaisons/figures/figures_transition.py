# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), B, G du
chapitre). Toute égalité dessinée est seule dans sa case, sous la forme « a × b = c » exigée par verif_351_origine ;
les listes de codes sont produites par itertools.product et recontrôlées dans verif_transition_351.py."""
import itertools as _it

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.15, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .22 + .6 if kind == "b" else len(_vis(t)) * .235 + .55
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


def _o(t, c=B):
    return ("o", t, c)


def _eq(a, op, b):
    r = {"×": a * b, "+": a + b, "−": a - b}[op]
    return f"{a} {op} {b} = {r}", r


def _calc(titre, liste, notes=()):
    rows, vals = [], []
    for a, op, b, mot in liste:
        t, r = _eq(a, op, b)
        rows.append([_b(t, G), _o(mot, G)])
        vals.append(r)
    return _rangees(titre, rows, notes), vals


def _codes(*cats, sep="-"):
    return [sep.join(p) for p in _it.product(*cats)]


def _fixer(titre, tete, codes, notes=()):
    return _rangees(titre, [[_b(tete), _o(FL)] + [_b(c, G) for c in codes]], notes)


# ====================================================================== COURS
def cours_tr_fixer():
    rows = []
    for m in "MN":
        cs = _codes(m, "456", sep="")
        rows.append([_b(m), _o(FL)] + [_b(c, G) for c in cs])
    TRX["cours_tr_fixer"] = _codes("MN", "456", sep="")
    return _rangees("Fixer la lettre, puis parcourir les nombres", rows)


def cours_tr_addition():
    t1, r1 = _eq(2, "+", 3)
    t2, r2 = _eq(2, "×", 3)
    TRX["cours_tr_addition"] = (r1, r2)
    return _rangees("Options ou couples ?", [[_b(t1), _o("compte les options")], [_b(t2, G), _o("compte les couples", G)]])


def cours_tr_ajout():
    fig, v = _calc("Une écharpe de plus", [(4, "+", 2, "les 2 nouveaux couples"), (2, "×", 3, "2 chapeaux, 3 écharpes")])
    TRX["cours_tr_ajout"] = v
    return fig


def cours_tr_doublon():
    TRX["cours_tr_doublon"] = _codes("M", "456", sep="")
    return _rangees("Un doublon cache un oubli", [[_b("M4"), _b("M5"), _b("M4"), _o("M4 deux fois")],
                                                 [_b("M4", G), _b("M5", G), _b("M6", G), _o("chaque code une fois", G)]])


def cours_tr_ordre():
    TRX["cours_tr_ordre"] = "M4"
    return _rangees("Garder le même codage", [[_b("M4", G), _o("la lettre, puis le nombre", G)], [_b("4M"), _o("autre écriture des mêmes choix")]])


# ================================================================== CORRIGÉS
def tr4770_q1_corrige():
    TRX["4770_q1"] = _codes("A", "12", sep="")
    return _fixer("Fixer la lettre A", "A", TRX["4770_q1"])


def tr4770_q3_corrige():
    fig, v = _calc("Compter les codes", [(3, "×", 2, "codes")], ["3 lettres, 2 nombres pour chacune"])
    TRX["4770_q3"] = v
    return fig


def tr4771_q1_corrige():
    TRX["4771_q1"] = _codes("V", "PB")
    return _fixer("Fixer la vanille", "V", TRX["4771_q1"], ["Même parcours pour F, C et N"])


def tr4771_q3_corrige():
    nv = _codes("VFCN", "K")
    t1, r1 = _eq(8, "+", 4)
    t2, r2 = _eq(4, "×", 3)
    TRX["4771_q3"] = (nv, r1, r2)
    return _rangees("Les desserts au kiwi", [[_b(c, G) for c in nv], [_b(t1, G), _b(t2, G)]])


def tr4772_q1_corrige():
    TRX["4772_q1"] = "R-N"
    return _rangees("Le doublon", [[_b("R-N"), _o("écrit deux fois")], [_b("R-N", G), _o("une seule tenue", G)]])


def tr4772_q3_corrige():
    t, r = _eq(3, "×", 4)
    TRX["4772_q3"] = (r, 12, 11)
    return _rangees("Compter sans se tromper", [[_b(t, G), _o("tenues différentes", G)], [_b("12 écritures"), _o("dont 11 différentes")]])


def tr4773_q1_corrige():
    TRX["4773_q1"] = ("bleu", "lune")
    return _rangees("Lire le code B-L", [[_b("B-L"), _o(FL), _b("fond bleu", G), _b("lune", G)],
                                       [_o("lignes : couleurs"), _o("colonnes : symboles")]])


def tr4773_q3_corrige():
    fig, v = _calc("Deux façons de compter", [(2, "×", 5, "par lignes"), (5, "×", 2, "par colonnes")])
    TRX["4773_q3"] = v
    return fig


def tr4774_q1_corrige():
    TRX["4774_q1"] = ("S-P-Y", 3)
    return _rangees("Un menu complet", [[_b("S-P-Y", G), _o("soupe, pâtes, yaourt", G)], [_b("S-P"), _o("il manque le dessert")]])


def tr4774_q3_corrige():
    fig, v = _calc("Compter les menus", [(3, "×", 2, "menus pour une entrée"), (2, "×", 6, "menus en tout")])
    TRX["4774_q3"] = v
    return fig


def tr4775_q1_corrige():
    TRX["4775_q1"] = "R-C-G"
    return _rangees("Trois choix, ni plus ni moins", [[_b("R-C-G", G), _o("complet", G)], [_b("R-C"), _o("pantalon manquant")],
                                                     [_b("R-C-G-N"), _o("un pantalon en trop")]])


def tr4775_q3_corrige():
    nv = _codes("J", "CV", "GN")
    t1, r1 = _eq(8, "+", 4)
    t2, r2 = _eq(3, "×", 4)
    TRX["4775_q3"] = (nv, r1, r2)
    return _rangees("Les costumes au chapeau jaune", [[_b(c, G) for c in nv], [_b(t1, G), _b(t2, G)]])


def tr4776_q1_corrige():
    t1, r1 = _eq(3, "+", 4)
    t2, r2 = _eq(3, "×", 4)
    TRX["4776_q1"] = (r1, r2)
    return _rangees("Ce que compte chaque calcul", [[_b(t1), _o("les options")], [_b(t2, G), _o("les sandwichs", G)]])


def tr4776_q3_corrige():
    fig, v = _calc("Fixer la garniture", [(4, "×", 3, "sandwichs")], ["4 garnitures, 3 pains pour chacune"])
    TRX["4776_q3"] = v
    return fig


def tr4777_q1_corrige():
    TRX["4777_q1"] = [a + "2" for a in "ABC"]
    return _fixer("Fixer le nombre 2", "2", TRX["4777_q1"], ["La lettre reste en premier"])


def tr4777_q3_corrige():
    TRX["4777_q3"] = "A1"
    return _rangees("Un seul codage", [[_b("A1", G), _o("la lettre, puis le nombre", G)], [_b("1A"), _o("mêmes choix, même résultat")]])


def tr4778_q1_corrige():
    TRX["4778_q1"] = (3 * 4, 2 * 6)
    return _rangees("Deux organisations", [[_b("3 couleurs"), _o("avec"), _b("4 formes", G)], [_b("2 chapeaux"), _o("avec"), _b("6 foulards", G)]])


def tr4778_q3_corrige():
    fig, v = _calc("Vérifier les deux", [(3, "×", 4, "couples"), (2, "×", 6, "couples")])
    TRX["4778_q3"] = v
    return fig


NOUVELLES = ("cours_tr_fixer", "cours_tr_addition", "cours_tr_ajout", "cours_tr_doublon", "cours_tr_ordre",
             "tr4770_q1_corrige", "tr4770_q3_corrige", "tr4771_q1_corrige", "tr4771_q3_corrige", "tr4772_q1_corrige",
             "tr4772_q3_corrige", "tr4773_q1_corrige", "tr4773_q3_corrige", "tr4774_q1_corrige", "tr4774_q3_corrige",
             "tr4775_q1_corrige", "tr4775_q3_corrige", "tr4776_q1_corrige", "tr4776_q3_corrige", "tr4777_q1_corrige",
             "tr4777_q3_corrige", "tr4778_q1_corrige", "tr4778_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
