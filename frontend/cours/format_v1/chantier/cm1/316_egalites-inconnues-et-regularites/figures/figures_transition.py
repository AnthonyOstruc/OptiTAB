# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
circle(), flow_h(), sauts316(), B, G du chapitre). Valeurs recalculées ici (TRX), recontrôlées dans
verif_transition_316.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}


def _t(x, y, t, c=B, small=True):
    return node(x, y, t, c, small)


def _deux_regles(titre, a, b, r1, r2):
    """Deux nombres donnés, deux règles simples, trois termes suivants pour chacune."""
    L = [node(2.6, 1.45, titre)]
    for r, (lab, vals) in enumerate([r1, r2]):
        y = -r * 1.55
        L.append(_t(3.45, y + .62, lab, G))
        for k, v in enumerate([a, b] + vals):
            c = B if k < 2 else G
            L += [rect(k * 1.15, y - .3, .95, .6, c), node(k * 1.15 + .475, y, str(v), c)]
    return pic(L)


def _flux2(rangees, legende):
    """Deux programmes l'un sous l'autre : (départ, [(op, valeur), (op, valeur)])."""
    L = []
    for r, (d, etapes) in enumerate(rangees):
        y = -r * 1.5
        vals = [d] + [v for _, v in etapes]
        for k, v in enumerate(vals):
            x = k * 2.0
            c = B if k == 0 else G
            L += [rect(x, y - .32, 1.0, .64, c), node(x + .5, y, str(v), c)]
            if k < 2:
                L += [line((x + 1.1, y), (x + 1.9, y), B, "->"), _t(x + 1.5, y + .45, etapes[k][0])]
    L.append(node(2.5, -2.3, legende, G))
    return pic(L)


# ====================================================================== COURS
def cours_alternance():
    v = [40]
    for k in range(7):
        v.append(v[-1] + (6 if k % 2 == 0 else -2))
    TRX["cours_alternance"] = v
    L = [node(3.5, 1.55, "Ajouter 6, puis retirer 2, et recommencer")]
    for k, x in enumerate(v[:5]):
        L += [rect(k * 1.5, -.3, 1.0, .6), node(k * 1.5 + .5, 0, str(x))]
        if k < 4:
            a, b = k * 1.5 + .65, (k + 1) * 1.5 + .35
            L.append(rf"\draw[{G},line width=.9pt,->] ({a:.3f},.36) .. controls ({a + .2:.3f},.85) and ({b - .2:.3f},.85) .. ({b:.3f},.36);")
            L.append(_t((a + b) / 2, 1.0, r"$+6$" if k % 2 == 0 else r"$-2$", G))
    L.append(node(3.5, -.85, "ensuite : " + " ; ".join(str(x) for x in v[5:]), G))
    return pic(L)


def cours_deux_regles():
    a1 = [6 + 3 * k for k in (1, 2, 3)]
    a2 = [6 * 2 ** k for k in (1, 2, 3)]
    TRX["cours_deux_regles"] = (a1, a2)
    return _deux_regles("Avec 3 puis 6, deux règles possibles", 3, 6, ("ajouter 3", a1), ("doubler", a2))


# ================================================================== CORRIGÉS
def tr4347_q2_corrige():
    u = .14
    L = []
    for r, (lab, v, c) in enumerate([(r"$8\times4$", 8 * 4, B), (r"$40-7$", 40 - 7, G)]):
        y = -r * .9
        L += [_t(-.75, y, lab, c), rect(0, y - .25, v * u, .5, c), _t(v * u + .45, y, str(v), c)]
    L.append(rf"\draw[otOrange,dashed,line width=.8pt] ({32 * u:.3f},.45)--({32 * u:.3f},-1.35);")
    L.append(node(2.3, -1.75, r"$32$ et $33$ diffèrent : pas de signe égal", G))
    TRX["4347_q2"] = (8 * 4, 40 - 7)
    return pic(L)


def tr4347_q3_corrige():
    TRX["4347_q3"] = (7 + 5, 7 + 5 + 4)
    return flow_h("Deux étapes, deux égalités", ["7", "12", "16"], [r"$+5$", r"$+4$"], r"$7+5=12$, puis $12+4=16$")


def tr4348_q2_corrige():
    w = .9
    L = []
    for k in range(6):
        L += [rect(k * w, 0, w, .6, G), node(k * w + w / 2, .3, "17", G)]
    L += [rf"\draw[otInk,line width=.8pt,<->] (0,.85)--({6 * w:.2f},.85);", _t(3 * w, 1.15, "102", "otInk")]
    p = 6 * w * 56 / 204
    L += [rect(0, -1.9, p, .6, B), node(p / 2, -1.6, "56"), rect(p, -1.9, 6 * w - p, .6, G), node((p + 6 * w) / 2, -1.6, "148", G)]
    L += [rf"\draw[otInk,line width=.8pt,<->] (0,-1.05)--({6 * w:.2f},-1.05);", _t(3 * w, -.75, "204", "otInk")]
    L.append(node(2.7, -2.5, r"$6\times17=102$ ; $204-148=56$", G))
    TRX["4348_q2"] = (102 // 6, 204 - 7 * 8)
    return pic(L)


def tr4348_q3_corrige():
    w = 1.2
    L = []
    for k in range(4):
        L += [rect(k * w, 0, w, .6, G), node(k * w + w / 2, .3, "12", G)]
    L += [rf"\draw[otInk,line width=.8pt,<->] (0,.85)--({4 * w:.2f},.85);", _t(2 * w, 1.15, "le nombre caché : 48", "otInk")]
    L.append(node(2.4, -.5, r"$30-18=12$ et $48\div4=12$", G))
    TRX["4348_q3"] = (30 - 18, 4 * (30 - 18))
    return pic(L)


def tr4350_q2_corrige():
    TRX["4350_q2"] = ((40 + 5) // 3, 15 * 3 - 5)
    return flow_h("Remonter : défaire la dernière étape d'abord", ["40", "45", "15"], [r"$+5$", r"$\div3$"],
                  r"$15\times3=45$ et $45-5=40$", colors=[B, G, G])


def tr4350_q3_corrige():
    TRX["4350_q3"] = (7 * 3 - 5, (7 - 5) * 3)
    return _flux2([(7, [(r"$\times3$", 21), (r"$-5$", 16)]), (7, [(r"$-5$", 2), (r"$\times3$", 6)])],
                  r"$16$ et $6$ : l'ordre change le résultat")


def tr4351_q1_corrige():
    v = [8 + 5 * k for k in range(7)]
    TRX["4351_q1"] = v
    return sauts316("Suite A : on ajoute 5", [str(x) for x in v[2:]], [r"$+5$"] * 4, "suivants : 28 ; 33 ; 38")


def tr4351_q3_corrige():
    a1 = [8 + 4 * k for k in (1, 2, 3)]
    a2 = [8 * 2 ** k for k in (1, 2, 3)]
    TRX["4351_q3"] = (a1, a2)
    return _deux_regles("Avec 4 puis 8 : deux règles", 4, 8, ("ajouter 4", a1), ("doubler", a2))


def tr4354_q3_corrige():
    s = [60]
    for k in range(6):
        s.append(s[-1] + (7 if k % 2 == 0 else -3))
    TRX["4354_q3"] = s[0::2]
    return sauts316("Deux places plus loin", [str(x) for x in s[0::2]], [r"$+4$"] * 3, r"ajouter $7$ puis retirer $3$ : $+4$")


def tr4355_q1_corrige():
    u = 5.5 / 22
    L = []
    for k, (v, c, t) in enumerate([(9, G, "9"), (9, G, "9"), (4, B, "4")]):
        x = sum(z for z, _, _ in [(9, 0, 0), (9, 0, 0), (4, 0, 0)][:k]) * u
        L += [rect(x, 0, v * u, .7, c), node(x + v * u / 2, .35, t, c)]
        if k < 2:
            L.append(rf"\draw[{G},line width=.8pt] ({x + v * u / 2 - .25:.3f},-.55)--({x + v * u / 2 + .25:.3f},-.55)--({x + v * u / 2:.3f},-.15)--cycle;")
    L += [r"\draw[otInk,line width=.8pt,<->] (0,.95)--(5.5,.95);", _t(2.75, 1.25, "22", "otInk")]
    L.append(node(2.75, -1.05, r"$22-4=18$ et $18\div2=9$", G))
    TRX["4355_q1"] = ((22 - 4) // 2, 9 + 9 + 4)
    return pic(L)


def tr4357_q3_corrige():
    TRX["4357_q3"] = ((86 - 5) // 9, 9 * 9 + 5)
    return flow_h("Retrouver le nombre de boîtes", ["86", "81", "9"], [r"$-5$", r"$\div9$"], r"$9\times9+5=86$",
                  colors=[B, G, G])


def tr4358_q1_corrige():
    L = []
    for r, (extra, tot) in enumerate([(True, 38), (False, 24)]):
        y = -r * 1.3
        if extra:
            L += [rect(0, y - .35, .8, .7, G), node(.4, y, "B", G)]
        L += [rect(1.0, y - .35, .8, .7), node(1.4, y, "B"), circle(2.35, y, .35), node(2.35, y, "S"),
              node(3.1, y, "="), node(3.85, y, f"{tot} g")]
    L.append(rf"\draw[{G},dashed,line width=.8pt] (.9,.55)--(.9,-1.85);")
    L.append(node(2.1, -2.3, r"$38-24=14$ : la boîte en plus pèse $14$ g", G))
    TRX["4358_q1"] = 38 - 24
    return pic(L)


def tr4359_q3_corrige():
    a = .5
    L = []
    for j in range(10):
        c = B if j == 0 else G
        L += [line((j * a, 0), ((j + 1) * a, 0), c), line((j * a, a), ((j + 1) * a, a), c)]
    for j in range(11):
        L.append(line((j * a, 0), (j * a, a), B if j <= 1 else G))
    L += [_t(a / 2, a + .35, "4"), _t(5.5 * a, a + .35, r"$9\times3=27$", G)]
    L.append(node(2.5, -.55, r"$4+9\times3=31$ allumettes", G))
    TRX["4359_q3"] = 4 + 9 * 3
    return pic(L)


for _nom in ("cours_alternance", "cours_deux_regles", "tr4347_q2_corrige", "tr4347_q3_corrige", "tr4348_q2_corrige",
             "tr4348_q3_corrige", "tr4350_q2_corrige", "tr4350_q3_corrige", "tr4351_q1_corrige", "tr4351_q3_corrige",
             "tr4354_q3_corrige", "tr4355_q1_corrige", "tr4357_q3_corrige", "tr4358_q1_corrige", "tr4359_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
