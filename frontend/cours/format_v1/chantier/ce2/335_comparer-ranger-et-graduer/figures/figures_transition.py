# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(), fmt(),
axis(), stack_axes(), frames(), B, G du chapitre). Rangs décisifs, pas et encadrements recalculés ici (TRX),
recontrôlés dans verif_transition_335.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
U = .78  # largeur d'un intervalle dans axis()


def _plus(fig, extra):
    return fig.replace(r"\end{tikzpicture}", "\n".join(extra) + "\n" + r"\end{tikzpicture}")


def _premier_rang(a, b):
    sa, sb = str(a).zfill(4), str(b).zfill(4)
    return next(i for i in range(4) if sa[i] != sb[i])


def _rangs2(titre, paires, notes=()):
    """Deux nombres l'un sous l'autre, rang par rang ; le premier rang différent est en vert."""
    w, x0 = .75, 2.2
    L = [n(x0 + 2 * w, 1.0, titre)] + [n(x0 + j * w + w / 2, .3, c) for j, c in enumerate("MCDU")]
    y = -.6
    for a, b in paires:
        k = _premier_rang(a, b)
        for v in (a, b):
            L.append(n(1.0, y + .3, fmt(v)))
            for j, d in enumerate(str(v).zfill(4)):
                c = G if j == k else B
                L += [rect(x0 + j * w, y, w, .6, c), n(x0 + j * w + w / 2, y + .3, d, c)]
            y -= .75
        y -= .35
    for i, t in enumerate(notes):
        L.append(n(x0 + 2 * w, y - .1 - i * .6, t, G))
    return pic(L)


def _boites(titre, vals, vert, note, sep=""):
    L = [n((len(vals) - 1) * .85 + .6, 1.3, titre)]
    for j, v in enumerate(vals):
        x = j * 1.7
        c = G if j in vert else B
        L += [rect(x, 0, 1.2, .6, c), n(x + .6, .3, v, c)]
        if sep and j:
            L.append(n(x - .25, .3, sep))
    L.append(n((len(vals) - 1) * .85 + .6, -.6, note, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_rang():
    TRX["cours_tr_rang"] = (_premier_rang(5182, 5128), 5182 > 5128)
    return _rangs2("Le premier rang différent décide", [(5182, 5128)], ["Dizaines : 8 > 2, donc 5 182 > 5 128"])


def cours_tr_chiffres():
    TRX["cours_tr_chiffres"] = (len(str(10000)), len(str(9999)))
    return _boites("D’abord le nombre de chiffres", ["10 000", "9 999"], {0}, "5 chiffres contre 4 : 10 000 > 9 999")


def cours_tr_ordre():
    vals = sorted([4999, 5218, 5182])
    TRX["cours_tr_ordre"] = vals
    L = [n(2.3, 2.6, "Croissant ou décroissant")]
    for row, (seq, lab) in enumerate([(vals, "Croissant : du plus petit au plus grand"), (vals[::-1], "Décroissant : l’inverse")]):
        y = 1.0 - row * 1.9
        L.append(n(2.3, y + .95, lab, G))
        for j, v in enumerate(seq):
            L += [rect(j * 1.6, y, 1.2, .6), n(j * 1.6 + .6, y + .3, fmt(v))]
            if j:
                L.append(n(j * 1.6 - .2, y + .3, "<" if row == 0 else ">"))
    return pic(L)


def cours_tr_intervalles():
    TRX["cours_tr_intervalles"] = (6, 5, (2480 - 2430) // 5)
    fig = axis(2430, 10, 5, [0, 5], title="Six traits, cinq intervalles")
    return _plus(fig, [n((k + .5) * U, .45, str(k + 1), G, 14) for k in range(5)])


def cours_tr_placer():
    TRX["cours_tr_placer"] = (5300 - 5000) // 100
    return axis(5000, 100, 10, [0, 10], points=[(3, "5 300", True)], corr=True, title="Placer 5 300 : trois pas de 100")


# ================================================================== CORRIGÉS
def tr4626_q2_corrige():
    TRX["4626_q2"] = ((3500 - 3000) // 100, 3700 + 100)
    fig = axis(3000, 100, 8, [0, 5, 7], missing=[8], corr=True, title="De 3 000 à 3 500 : 5 intervalles")
    return _plus(fig, [rf"\draw[{G},line width=1.1pt,|-|] (0,.45)--({5 * U:.6f},.45);"])


def tr4626_q3_corrige():
    TRX["4626_q3"] = (3400, 3500)
    return axis(3000, 100, 8, [3, 4, 5], points=[(4.5, "3 450", True)], corr=True, title="Entre deux traits : 3 400 et 3 500")


def tr4627_q2_corrige():
    TRX["4627_q2"] = (_premier_rang(4098, 4108), _premier_rang(7060, 7006))
    return _rangs2("Le premier rang différent", [(4098, 4108), (7060, 7006)], ["Centaines : 0 < 1", "Dizaines : 6 > 0"])


def tr4627_q3_corrige():
    TRX["4627_q3"] = 4100 - 4098
    return axis(4098, 1, 10, [0, 10], points=[(2, "4 100", True)], corr=True, title="4 098 < 4 100 < 4 108")


def tr4628_q3_corrige():
    vals = sorted([6243, 6234, 6300, 5999, 6239])
    i = next(k for k, v in enumerate(vals) if v > 6240)
    TRX["4628_q3"] = (vals[i - 1], vals[i])
    seq = vals[:i] + [6240] + vals[i:]
    L = [n(1.6, 1.3, "Intercaler 6 240")]
    for j, v in enumerate(seq):
        y = -j * 1.0
        c = G if v == 6240 else B
        L += [rect(.6, y - .3, 2, .6, c), n(1.6, y, fmt(v), c)]
    return pic(L)


def tr4629_q2_corrige():
    TRX["4629_q2"] = ((3700, 3800), (3000, 4000))
    return frames(True)


def tr4629_q3_corrige():
    TRX["4629_q3"] = 3790 // 100 * 100
    return axis(3700, 10, 10, [0, 10], points=[(9, "3 790", True)], corr=True, title="3 790 reste entre 3 700 et 3 800")


def tr4630_q3_corrige():
    TRX["4630_q3"] = (4990 + 10, 5002 + 1)
    L = [n(2.0, 2.4, "Le passage du millier")]
    for row, (a, b, pas) in enumerate([("4 990", "5 000", "+10"), ("5 002", "5 003", "+1")]):
        y = .8 - row * 1.5
        L += [n(-.9, y + .3, "Bande " + "AB"[row]), rect(0, y, 1.3, .6), n(.65, y + .3, a),
              rf"\draw[->,{B},line width=.8pt] (1.45,{y + .3:.6f})--(2.55,{y + .3:.6f});", n(2.0, y + .75, pas),
              rect(2.7, y, 1.3, .6, G), n(3.35, y + .3, b, G)]
    return pic(L)


def tr4631_q1_corrige():
    TRX["4631_q1"] = (10, (7000 - 6000) // 10)
    return axis(6000, 100, 10, [0, 10], missing=[1], corr=True, title="10 intervalles pour 1 000 : pas de 100")


def tr4631_q2_corrige():
    TRX["4631_q2"] = (6500, 6400)
    return axis(6000, 100, 10, [0, 10], missing=[4, 5], points=[(5, "A", False)], corr=True, title="A : 6 500 ; à sa gauche : 6 400")


def tr4632_q3_corrige():
    TRX["4632_q3"] = ([v for v in range(2408, 2409)], [v for v in range(2409, 2409)])
    L = [n(2.3, 2.5, "Bornes exclues")]
    for row, (vals, note) in enumerate([(["2 407", "2 408", "2 409"], "Un seul numéro : 2 408"), (["2 408", "2 409"], "Aucun entier entre deux nombres qui se suivent")]):
        y = 1.0 - row * 2.0
        for j, v in enumerate(vals):
            c = G if (row == 0 and j == 1) else B
            L += [rect(j * 1.7, y, 1.2, .6, c), n(j * 1.7 + .6, y + .3, v, c)]
            if j:
                L.append(n(j * 1.7 - .25, y + .3, "<"))
        L.append(n(2.3, y - .55, note, G))
    return pic(L)


def tr4633_q1_corrige():
    TRX["4633_q1"] = 7 * 1000
    return axis(0, 1000, 10, [0, 1, 10], missing=[7], points=[(7, "A", False)], corr=True, title="A : 7 000 unités depuis 0")


def tr4633_q3_corrige():
    TRX["4633_q3"] = (7 - 3, (7 - 3) * 1000)
    fig = axis(0, 1000, 10, [0, 1, 10], missing=[3, 7], points=[(3, "B", False), (7, "A", False)], corr=True,
               title="De B à A : 4 intervalles")
    return _plus(fig, [rf"\draw[{G},line width=1.1pt,|-|] ({3 * U:.6f},.3)--({7 * U:.6f},.3);", n(5 * U, 1.15, "4 000 unités", G, 14)])


def tr4634_q1_corrige():
    TRX["4634_q1"] = (_premier_rang(4087, 4700), 700, 80)
    return _rangs2("Comparer 4 087 et 4 700", [(4087, 4700)], ["Centaines : 0 < 7, donc 4 087 < 4 700", "Le 7 vaut 700 ; le 8 vaut 80"])


def tr4634_q3_corrige():
    TRX["4634_q3"] = (4087 < 4100 < 4700, 4700 - 4087)
    return _boites("Intercaler entre 4 087 et 4 700", ["4 087", "4 100", "4 700"], {1}, "Écart des bornes : 4 700 − 4 087 = 613", sep="<")


NOUVELLES = ("cours_tr_rang", "cours_tr_chiffres", "cours_tr_ordre", "cours_tr_intervalles", "cours_tr_placer",
             "tr4626_q2_corrige", "tr4626_q3_corrige", "tr4627_q2_corrige", "tr4627_q3_corrige", "tr4628_q3_corrige",
             "tr4629_q2_corrige", "tr4629_q3_corrige", "tr4630_q3_corrige", "tr4631_q1_corrige", "tr4631_q2_corrige",
             "tr4632_q3_corrige", "tr4633_q1_corrige", "tr4633_q3_corrige", "tr4634_q1_corrige", "tr4634_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
