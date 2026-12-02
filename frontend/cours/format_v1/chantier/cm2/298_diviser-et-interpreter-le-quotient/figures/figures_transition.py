# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), potence(),
algorithme(), jetons(), boite(), OR, PETIT du chapitre). Chaque quotient, reste et produit dessiné est recalculé ici
(TRX) et recontrôlé dans verif_transition_298.py."""
TRX = {}
_G = "otGreenDark"
_P = PETIT


def _sep(n):
    return f"{n:,}".replace(",", r"\,")


def _cartes(L, items, w=2.6, h=.75, dy=1.0, col=_G):
    for j, (t, c) in enumerate(items):
        boite(L, 0, -j * dy, w, h, t, c or col)


# ====================================================================== COURS
def cours_paquets():
    TRX["cours_paquets"] = divmod(37, 5)
    return tikz(jetons(37, 5, False, True))


def cours_vocabulaire():
    L = []
    for x, t in [(1, "$=$"), (3, r"$\times$"), (5, "$+$")]:
        L.append(node(x, .3, t, "otInk"))
    for x, n, mot, c in [(0, 37, "dividende", "otNavy"), (2, 5, "diviseur", OR), (4, 7, "quotient", _G), (6, 2, "reste", _G)]:
        L.append(node(x, .3, f"${n}$", c))
        L.append(rf"\draw[{c},line width=.6pt,-{{Stealth[length=1.5mm]}}] ({x},-.4)--({x},-.02);")
        L.append(node(x, -.65, mot, c, _P))
    L.append(node(3, -1.4, r"le reste est plus petit que le diviseur : $2<5$", _G, _P))
    TRX["cours_vocabulaire"] = (5 * 7 + 2, 2 < 5)
    return tikz(L)


def cours_grandeur():
    L = []
    _cartes(L, [(r"$1\,258\div6$ : combien de chiffres au quotient ?", "otNavy"),
                (r"$1\,200\div6=200$ : environ $200$", _G),
                (r"le quotient a trois chiffres", _G)], w=6.4)
    TRX["cours_grandeur"] = (1200 // 6, len(str(1258 // 6)))
    return tikz(L)


def cours_potence75():
    TRX["cours_potence75"] = algorithme(75, 4, 2)[1]
    L = potence(75, 4, 2)
    y = -(len(algorithme(75, 4, 2)[2]) - 1) * 1.55 - 2.1  # sous le dernier reste
    L.append(node(1.6, y, r"$75$ € $=4\times18{,}75$ € : on continue après la virgule", _G, _P))
    return tikz(L)


def cours_zero():
    TRX["cours_zero"] = divmod(816, 4)
    L = potence(816, 4)
    y = -(len(algorithme(816, 4)[2]) - 1) * 1.55 - 2.1
    L.append(node(1.4, y, r"$1<4$ : zéro aux dizaines du quotient", OR, _P))
    return tikz(L)


def cours_verifier():
    q, r = divmod(1258, 6)
    L = []
    _cartes(L, [(rf"$6\times{q}=1\,254$", _G), (r"$1\,254+4=1\,258$", _G), (r"$4<6$ : le reste convient", _G)], w=4.6)
    TRX["cours_verifier"] = (q, r, 6 * q + r)
    return tikz(L)


def cours_interpreter():
    q, r = divmod(83, 6)
    L = [node(3.0, 1.0, r"$83=6\times13+5$", "otNavy", _P)]
    _cartes(L, [(rf"équipes complètes de $6$ : ${q}$", _G), (rf"tables de $6$ pour tous : ${q + 1}$", OR),
                (rf"personnes sans équipe : ${r}$", _G)], w=6.0)
    TRX["cours_interpreter"] = (q, q + 1, r)
    return tikz(L)


for _nom in ("cours_paquets", "cours_vocabulaire", "cours_grandeur", "cours_potence75", "cours_zero", "cours_verifier",
             "cours_interpreter"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr4002_enonce():
    L = []
    for j, t in enumerate([r"A : $507=8\times62+11$", r"B : $507=8\times64-5$", r"C : $507=8\times63+2$"]):
        boite(L, 0, -j * 1.0, 4.4, .75, t, "otNavy")
    L.append(node(2.2, -2.55, r"trois propositions pour $507\div8$", "otMuted", _P))
    TRX["4002_enonce"] = 3
    return tikz(L)


FIGURES["tr4002_enonce"] = tr4002_enonce()


# ====================================================================== CORRIGÉS
def tr3990_q1_corrige():
    TRX["3990_q1"] = divmod(23, 4)
    return tikz(jetons(23, 4, True, True))


def tr3991_q2_corrige():
    L, w = [], .62
    for i, c in enumerate(["c", "d", "u"]):
        L.append(node(1.6 + i * w, .7, c, "otMuted", _P))
    for r, (t, chiffres, col) in enumerate([("juste", "402", _G), ("Léa", " 42", OR)]):
        y = -r * .7
        L.append(node(.6, y, t, col, _P))
        for i, ch in enumerate(chiffres):
            if ch != " ":
                L.append(node(1.6 + i * w, y, f"${ch}$", col))
    L.append(node(2.2, -1.5, r"$9\times42=378$ : bien trop petit", OR, _P))
    L.append(node(2.2, -2.05, r"$9\times402=3\,618$", _G, _P))
    TRX["3991_q2"] = (9 * 42, 9 * 402)
    return tikz(L)


def tr3993_q1_corrige():
    L, u = [], .22
    q, r = divmod(27, 4)
    for k in range(4):
        boite(L, k * q * u, 0, q * u, .6, rf"${q}$ m", _G)
    boite(L, 4 * q * u, 0, r * u, .6, rf"${r}$", OR)
    L.append(node(27 * u / 2, -.45, r"$27=4\times6+3$ : il reste $3$ m à partager", _G, _P))
    TRX["3993_q1"] = (q, r)
    return tikz(L)


def tr3997_q1_corrige():
    L = []
    _cartes(L, [(r"$59\,437$ est proche de $60\,000$", "otNavy"), (r"$60\,000\div6=10\,000$", _G),
                (r"environ $10\,000$ objets par rayon", _G)], w=5.6)
    TRX["3997_q1"] = 60000 // 6
    return tikz(L)


def tr4002_q1_corrige():
    L, cw, h = [], [2.6, 3.0, 2.9], .6
    xs = [0, cw[0], cw[0] + cw[1], sum(cw)]
    for j, t in enumerate(["proposition", "égalité vraie ?", "reste $<8$ ?"]):
        L.append(node(xs[j] + cw[j] / 2, h / 2, t, "otNavy", _P))
    lignes = [("A", 8 * 62 + 11 == 507, 0 <= 11 < 8), ("B", 8 * 64 - 5 == 507, False), ("C", 8 * 63 + 2 == 507, 0 <= 2 < 8)]
    for r, (n, vrai, reste) in enumerate(lignes):
        y = -(r + 1) * h + h / 2
        L.append(node(cw[0] / 2, y, n, "otInk", _P))
        L.append(node(xs[1] + cw[1] / 2, y, "oui" if vrai else "non", _G if vrai else OR, _P))
        t = "oui" if reste else ("non" if n != "B" else "non : $-5$")
        L.append(node(xs[2] + cw[2] / 2, y, t, _G if reste else OR, _P))
    for i in range(5):
        L.append(rf"\draw[otNavy,line width={'.8' if i in (0, 1, 4) else '.4'}pt] (0,{h - i * h:.2f})--({xs[3]},{h - i * h:.2f});")
    for x in xs:
        L.append(rf"\draw[otNavy,line width=.8pt] ({x},{h})--({x},{-3 * h:.2f});")
    L.append(node(xs[3] / 2, -2.2, r"juste : $507=8\times63+3$", _G, _P))
    TRX["4002_q1"] = [(n, v) for n, v, _ in lignes]
    return tikz(L)


def tr4000_q1_corrige():
    L, w = [], 6.0
    L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({w + .4},0);")
    for v, x in [(12000, 0), (16000, w)]:
        L.append(rf"\draw[otNavy,line width=.8pt] ({x},-.12)--({x},.12);")
        L.append(node(x, -.45, rf"${_sep(v)}$", "otInk", _P))
        L.append(node(x, -.95, rf"$4\times{_sep(v // 4)}$", "otMuted", r",font=\small"))
    x = (12345 - 12000) * w / 4000
    L.append(rf"\fill[{OR}] ({x:.2f},0) circle (2.4pt);")
    L.append(node(x, .45, r"$12\,345$", OR, _P))
    L.append(node(w / 2, -1.6, r"quotient entre $3\,000$ et $4\,000$", _G, _P))
    TRX["4000_q1"] = (4 * 3000 <= 12345 < 4 * 4000)
    return tikz(L)


def tr4006_q3_corrige():
    L = []
    boite(L, 0, 0, 2.2, 1.0, None, _G)
    for k in range(8):
        x, y = .35 + (k % 4) * .5, .7 - (k // 4) * .42
        if k < 6:
            L.append(rf"\fill[{_G}] ({x:.2f},{y:.2f}) circle (.12);")
        else:
            L.append(rf"\draw[{OR},line width=.8pt,dashed] ({x:.2f},{y:.2f}) circle (.12);")
    L.append(node(3.0, .7, r"$6$ bouteilles", _G, _P + ",anchor=west"))
    L.append(node(3.0, .25, r"il en manque $8-6=2$", OR, _P + ",anchor=west"))
    TRX["4006_q3"] = 8 - 1350 % 8
    return tikz(L)


def tr4007_q3_corrige():
    L, u = [], .12
    boite(L, 0, .7, 47 * u, .5, r"ruban : $47$ m", "otNavy")
    for k in range(5):
        boite(L, k * 10 * u, -.1, 10 * u, .5, r"$10$", _G if (k + 1) * 10 <= 47 else OR)
    L.append(node(5.5, -.6, r"$5\times10=50$ ; il manque $50-47=3$ m", OR, _P))
    TRX["4007_q3"] = 5 * 10 - 47
    return tikz(L)


def tr4010_q3_corrige():
    L = []
    _cartes(L, [(r"$18{,}3\times4=73{,}2$", OR), (r"$73{,}2<75$ : il manque $1{,}8$ €", OR),
                (r"$18{,}75\times4=75$ : le partage exact", _G)], w=5.4)
    TRX["4010_q3"] = (round(18.3 * 4, 2), round(75 - 18.3 * 4, 2), 18.75 * 4)
    return tikz(L)


def tr4004_q2_corrige():
    L = []
    q, r = divmod(83, 8)
    for k in range(q + 1):
        x = (k % 6) * 1.05
        y = -(k // 6) * .85
        boite(L, x, y, .9, .6, rf"${8 if k < q else r}$", _G if k < q else OR)
    L.append(node(3.0, -1.6, rf"$83=8\times{q}+{r}$ : ${q}$ tables pleines et une de plus", _G, _P))
    TRX["4004_q2"] = (q, r, q + 1)
    return tikz(L)


for _nom in ("tr3990_q1_corrige", "tr3991_q2_corrige", "tr3993_q1_corrige", "tr3997_q1_corrige", "tr4002_q1_corrige",
             "tr4000_q1_corrige", "tr4006_q3_corrige", "tr4007_q3_corrige", "tr4010_q3_corrige", "tr4004_q2_corrige"):
    FIGURES[_nom] = globals()[_nom]()
