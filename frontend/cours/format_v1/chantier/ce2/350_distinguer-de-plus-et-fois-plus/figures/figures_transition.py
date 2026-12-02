# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), B, G du
chapitre). Toute égalité dessinée est seule dans sa case, sous la forme exacte « a × b = c » exigée par
verif_350_origine ; les valeurs sont recalculées ici (TRX) et recontrôlées dans verif_transition_350.py."""

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">").replace(r"\,", " ")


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


def _o(t, c=B):
    return ("o", t, c)


def _eq(a, op, b):
    r = {"×": a * b, "+": a + b, "−": a - b, "÷": a // b}[op]
    assert op != "÷" or a % b == 0
    return f"{a} {op} {b} = {r}", r


def _calc(titre, liste, notes=()):
    """Une égalité par ligne dans une case verte, suivie éventuellement de ce qu'elle compte."""
    rows, vals = [], []
    for item in liste:
        a, op, b = item[:3]
        t, r = _eq(a, op, b)
        row = [_b(t, G)]
        if len(item) > 3:
            row.append(_o(item[3], G))
        rows.append(row)
        vals.append(r)
    return _rangees(titre, rows, notes), vals


def _plan(titre, etapes, notes=()):
    row = []
    for k, e in enumerate(etapes):
        if k:
            row.append(_o(FL))
        row.append(_b(e, G if k == len(etapes) - 1 else B))
    return _rangees(titre, [row], notes)


# ====================================================================== COURS
def cours_tr_choix():
    TRX["cours_tr_choix"] = ("+", "×", "−", "÷")
    return _rangees("Quelle opération ?", [
        [_b("de plus"), _o(FL), _b("on ajoute", G)], [_b("fois plus"), _o(FL), _b("on multiplie", G)],
        [_b("de moins"), _o(FL), _b("on retire", G)], [_b("fois moins"), _o(FL), _b("on partage", G)]])


def cours_tr_ruban():
    fig, v = _calc("Retrouver le plus court", [(20, "−", 4, "cm pour le ruban court")], ["Le long mesure 4 cm de plus"])
    TRX["cours_tr_ruban"] = v
    return fig


def cours_tr_verif():
    fig, v = _calc("Vérifier dans l'autre sens", [(5, "×", 4, "jetons de Max"), (20, "÷", 5, "jetons de Lou")])
    TRX["cours_tr_verif"] = v
    return fig


# ================================================================== CORRIGÉS
def tr4761_q1_corrige():
    TRX["4761_q1"] = ("7 + 3", "3 groupes de 7")
    return _rangees("Le même nombre 3, deux sens", [
        [_b("Noé : 3 de plus"), _o(FL), _b("7 + 3", G)],
        [_b("Sami : 3 fois autant"), _o(FL), _b("3 groupes de 7", G)]])


def tr4761_q3_corrige():
    fig, v = _calc("Vérifier les comparaisons", [(10, "−", 7, "le supplément"), (21, "÷", 3, "un groupe")])
    TRX["4761_q3"] = v
    return fig


def tr4762_q1_corrige():
    TRX["4762_q1"] = 4
    return _rangees("Le coffret : 4 prix égaux", [[_b("12 €", G), _b("12 €", G), _b("12 €", G), _b("12 €", G)]],
                    ["La référence : l'album"])


def tr4763_q1_corrige():
    TRX["4763_q1"] = 7
    return _plan("Sept pochettes dans la boîte", ["56 cartes", "7 parts", "1 pochette"], ["On partage en 7"])


def tr4763_q3_corrige():
    fig, v = _calc("Reconstituer la boîte", [(7, "×", 8, "cartes")])
    TRX["4763_q3"] = v
    return fig


def tr4764_q1_corrige():
    TRX["4764_q1"] = ("rouge", 6)
    return _rangees("Qui est le plus long ?", [[_b("rouge : 18 cm"), _o("le plus long")], [_b("6 cm", G), _o("l'écart", G)]])


def tr4764_q3_corrige():
    fig, v = _calc("Retrouver le ruban rouge", [(12, "+", 6, "cm")], ["6 de plus : on ajoute 6"])
    TRX["4764_q3"] = v
    return fig


def tr4765_q1_corrige():
    TRX["4765_q1"] = ("36 − 3", 3)
    return _rangees("Ce que fait chaque calcul", [[_b("36 − 3"), _o("retire 3 images")], [_b("3 parts égales", G), _o("3 fois moins", G)]])


def tr4765_q3_corrige():
    fig, v = _calc("Vérifier, puis comparer", [(3, "×", 12, "images de Mila"), (36, "−", 3, "3 images de moins")])
    TRX["4765_q3"] = v
    return fig


def tr4766_q1_corrige():
    TRX["4766_q1"] = 4
    return _rangees("Quatre fois 250 g", [[_b("250 g", G), _b("250 g", G), _b("250 g", G), _b("250 g", G)]],
                    ["On multiplie 250 par 4"])


def tr4767_q1_corrige():
    TRX["4767_q1"] = ("A", "B")
    return _rangees("Deux phrases justes", [[_b("A"), _o("4 fois plus long que B")], [_b("B", G), _o("4 fois moins long que A", G)]])


def tr4767_q3_corrige():
    fig, v = _calc("Répéter le trajet B", [(4, "×", 8, "km")], ["On retrouve le trajet A"])
    TRX["4767_q3"] = v
    return fig


def tr4768_q1_corrige():
    fig, v = _calc("Tester la phrase de Noé", [(15, "+", 2, "cartes")], ["Lina en a 30 : la phrase est fausse"])
    TRX["4768_q1"] = v
    return fig


def tr4768_q3_corrige():
    fig, v = _calc("L'écart et le rapport", [(30, "−", 15, "cartes de plus"), (2, "×", 15, "2 fois autant")])
    TRX["4768_q3"] = v
    return fig


def tr4769_q1_corrige():
    TRX["4769_q1"] = ("Léo", 8)
    return _rangees("Deux histoires", [[_b("Léo : 8 jetons")], [_b("Ana : 4 de plus", G), _b("Max : 4 fois autant", G)]])


NOUVELLES = ("cours_tr_choix", "cours_tr_ruban", "cours_tr_verif",
             "tr4761_q1_corrige", "tr4761_q3_corrige", "tr4762_q1_corrige", "tr4763_q1_corrige", "tr4763_q3_corrige",
             "tr4764_q1_corrige", "tr4764_q3_corrige", "tr4765_q1_corrige", "tr4765_q3_corrige", "tr4766_q1_corrige",
             "tr4767_q1_corrige", "tr4767_q3_corrige", "tr4768_q1_corrige", "tr4768_q3_corrige", "tr4769_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
