# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), fmt(),
addition(), soustraction(), boites(), sauts(), bloc(), OR du chapitre). Tous les nombres dessinés sont recalculés
ici (TRX) et recontrôlés dans verif_transition_297.py. Les dictionnaires ADDITIONS et SOUSTRACTIONS du chapitre ne
sont pas modifiés durablement (verif_297 les compare exactement) : clé provisoire, retirée aussitôt."""
TRX = {}
_G = "otGreenDark"


def _retenues(a, b):
    r, c, k = {}, 0, 0
    while a or b or c:
        s = a % 10 + b % 10 + c
        c = s // 10
        if c:
            r[k + 1] = c
        a //= 10
        b //= 10
        k += 1
    return r


def _addition(a, b):
    ADDITIONS["_tr"] = (a, b, a + b, _retenues(a, b))
    try:
        return addition("_tr", True)
    finally:
        del ADDITIONS["_tr"]


def _soustraction(a, b, echanges):
    SOUSTRACTIONS["_tr"] = (a, b, a - b, echanges)
    try:
        return soustraction("_tr", True)
    finally:
        del SOUSTRACTIONS["_tr"]


def _f(n):
    return fmt(n)


# ====================================================================== COURS
def cours_zeros():
    TRX["cours_zeros"] = (5000 - 1236, 4 * 1000 + 9 * 100 + 9 * 10 + 10)
    return _soustraction(5000, 1236, [4, 9, 9, 10])


def cours_parentheses():
    L = []
    for c, (titre, lignes, res) in enumerate([
            (r"$5\times(12+8)$", [r"$12+8=20$", r"$5\times20=100$"], 5 * (12 + 8)),
            (r"$5\times12+8$", [r"$5\times12=60$", r"$60+8=68$"], 5 * 12 + 8)]):
        x = c * 3.6
        L.append(node(x + 1.5, 1.0, titre, "otNavy"))
        for j, t in enumerate(lignes):
            y = -j * 1.05
            bloc(L, x, y, 3.0, t, _G if j else "otNavy")
            if j:
                L.append(rf"\draw[otMuted,line width=.7pt,-{{Stealth[length=1.8mm]}}] ({x + 1.5},-.04)--({x + 1.5},{y + .64:.2f});")
        L.append(node(x + 1.5, -1.75, rf"résultat : ${res}$", _G if c == 0 else OR))
    L.append(node(3.3, -2.4, r"les parenthèses changent l'ordre, donc le résultat", "otInk"))
    TRX["cours_parentheses"] = (5 * (12 + 8), 5 * 12 + 8)
    return tikz(L)


def cours_fois10():
    L, w = [], .62
    lignes = [34, 340, 3400, 34000]
    cols = ["dm", "m", "c", "d", "u"]
    for i, cn in enumerate(cols):
        L.append(node(f"{i * w:.2f}", .75, cn, "otMuted"))
    for r, n in enumerate(lignes):
        y = -r * .75
        s = str(n).rjust(5)
        for i, ch in enumerate(s):
            if ch != " ":
                col = _G if (ch == "0" and r) else "otInk"
                L.append(node(f"{i * w:.2f}", f"{y:.2f}", f"${ch}$", col, style=r"font=\large"))
        if r:
            L.append(node(-.55, f"{y + .37:.2f}", r"$\times10$", OR, "east"))
        L.append(node(f"{5 * w + .3:.2f}", f"{y:.2f}", rf"${_f(n)}$", _G, "west"))
    L.append(node(1.5, -3.2, r"chaque chiffre avance d'un rang vers la gauche", "otInk"))
    TRX["cours_fois10"] = [34 * 10 ** k for k in range(4)]
    return tikz(L)


def cours_fois5():
    TRX["cours_fois5"] = (48 * 10, 48 * 10 // 2, 48 * 5)
    return boites([r"$48\times5$", r"$48\times10=480$", r"$480\div2=240$"], [r"$\times5=\times10$, puis moitié", r"moitié"], True)


for _nom in ("cours_zeros", "cours_parentheses", "cours_fois10", "cours_fois5"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr3979_enonce():
    L, u = [], .2
    L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({30 * u + .4:.2f},0);")
    for k in range(31):
        h = .14 if k % 10 == 0 else .07
        L.append(rf"\draw[otNavy,line width={'.8' if k % 10 == 0 else '.5'}pt] ({k * u:.2f},{-h})--({k * u:.2f},{h});")
        if k % 10 == 0:
            L.append(node(f"{k * u:.2f}", -.3, f"${450 + k}$", "otMuted", "north"))
    L.append(rf"\fill[otNavy] ({7 * u:.2f},0) circle (2.3pt);")
    L.append(node(f"{7 * u:.2f}", .25, r"$457$", "otNavy", "south"))
    L.append(node(3.0, -1.05, r"la dizaine ronde la plus proche aide à calculer", "otNavy", "north"))
    TRX["3979_enonce"] = 457
    return tikz(L)


def tr3988_enonce():
    L = []
    for i, (nom, n, p) in enumerate([("A", 10, 18), ("B", 6, 12)]):
        x = i * 3.4
        L.append(rf"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=3pt] ({x},0) rectangle ({x + 2.8},1.5);")
        L.append(node(x + 1.4, 1.15, f"lot {nom}", "otNavy"))
        L.append(node(x + 1.4, .7, rf"${n}$ cahiers", "otInk"))
        L.append(node(x + 1.4, .3, rf"${p}$\,€", "otInk"))
    L.append(r"\filldraw[fill=otOrange!20,draw=otOrange!85!black,line width=.8pt,rounded corners=3pt] (6.9,.2) rectangle (9.1,1.3);")
    L.append(node(8.0, .75, r"objectif : $54$", OR))
    TRX["3988_enonce"] = (10, 18, 6, 12, 54)
    return tikz(L)


for _nom in ("tr3979_enonce", "tr3988_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3969_q1_corrige():
    TRX["3969_q1"] = 38500 + 7900
    return sauts([38500, 46400], [r"$+7\,900$"], r"estimation : $38\,500+7\,900=46\,400$", .0007, 38000)


def tr3970_q3_corrige():
    TRX["3970_q3"] = 67740 + 2460
    return _addition(67740, 2460)


def tr3971_q3_corrige():
    TRX["3971_q3"] = (400 * 26, 7 * 26, 400 * 26 + 7 * 26, 407 * 26)
    return boites([r"$407\times26=(400+7)\times26$", r"$400\times26=10\,400$ et $7\times26=182$", r"$10\,400+182=10\,582$"],
                  [r"décomposer $407$", r"réunir"], True)


def tr3979_q3_corrige():
    TRX["3979_q3"] = (178 + 22, 42 + 58, 178 + 42 + 22 + 58)
    return boites([r"$178+42+22+58$", r"$(178+22)+(42+58)$", r"$200+100=300$"], [r"regrouper", r"centaines rondes"], True)


def tr3978_q1_corrige():
    TRX["3978_q1"] = (4 * 25, 4 * 25 * 37, 4 * 37 * 25)
    return boites([r"$4\times37\times25$", r"$(4\times25)\times37$", r"$100\times37=3\,700$"], [r"changer l'ordre", r"produit facile"], True)


def tr3980_q1_corrige():
    TRX["3980_q1"] = (14 + 8, 6 * (14 + 8))
    return boites([r"$A=6\times(14+8)$", r"$A=6\times22$", r"$A=132$"], [r"le groupe d'abord", r"puis le produit"], True)


def tr3984_q3_corrige():
    L = [node(0, .9, "Sam", "otInk", "west"), node(0, -.75, "Léa", "otInk", "west")]
    bloc(L, 0, 0, 1.8, r"$128$")
    for k in range(3):
        bloc(L, k * 1.8, -1.65, 1.8, r"$128$", _G if k == 0 else OR)
    L.append(rf"\draw[{OR},line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] (1.8,-1.8)--(5.4,-1.8);")
    L.append(node(3.6, -2.2, r"de plus : $2\times128=256$", OR, "north"))
    L.append(node(0, -2.9, r"$384-128=256$ ; « trois fois autant » n'est pas « $3$ de plus »", _G, "north west"))
    TRX["3984_q3"] = (3 * 128 - 128, 2 * 128)
    return tikz(L)


def tr3988_q2_corrige():
    L, cw = [], [1.5, 2.2, 2.6]
    xs = [0, cw[0], cw[0] + cw[1], sum(cw)]
    heads = ["lots A", "reste", "lots B ?"]
    h = .5
    L.append(rf"\fill[otSky] (0,0) rectangle ({xs[3]},{h});")
    for j, t in enumerate(heads):
        L.append(node(f"{xs[j] + cw[j] / 2:.2f}", h / 2, t, "otNavy"))
    lignes = []
    for a in range(6):
        y = -(a + 1) * h
        reste = 54 - 10 * a
        ok = reste % 6 == 0
        lignes.append((a, reste, reste // 6 if ok else None))
        L.append(node(f"{cw[0] / 2:.2f}", f"{y + h / 2:.2f}", f"${a}$", "otInk"))
        L.append(node(f"{xs[1] + cw[1] / 2:.2f}", f"{y + h / 2:.2f}", f"${reste}$", "otInk"))
        L.append(node(f"{xs[2] + cw[2] / 2:.2f}", f"{y + h / 2:.2f}", rf"oui : ${reste // 6}$" if ok else "non", _G if ok else OR))
    for i in range(8):
        L.append(rf"\draw[otNavy,line width={'.8' if i in (0, 1, 7) else '.4'}pt] (0,{h - i * h:.2f})--({xs[3]},{h - i * h:.2f});")
    for x in xs:
        L.append(rf"\draw[otNavy,line width=.8pt] ({x},{h})--({x},{-6 * h:.2f});")
    TRX["3988_q2"] = [(a, b) for a, _, b in lignes if b is not None]
    return tikz(L)


def tr3988_q3_corrige():
    L = []
    couts = [(r"$9$ lots B", 9 * 12), (r"$3$ lots A et $4$ lots B", 3 * 18 + 4 * 12)]
    for r, (t, c) in enumerate(couts):
        y = -r * .9
        L.append(node(0, f"{y + .25:.2f}", t, "otInk", "east"))
        bloc(L, .2, y, c / 20, rf"${c}$\,€", _G if c == min(x for _, x in couts) else "otNavy", h=.5)
    L.append(node(.2, -1.45, r"la moins chère : $102$\,€", _G, "north west"))
    TRX["3988_q3"] = [c for _, c in couts]
    return tikz(L)


def tr3989_q1_corrige():
    TRX["3989_q1"] = (3 * 24, 3 * 24 + 6, 80 - (3 * 24 + 6))
    return boites([r"$3\times24=72$ élèves", r"$72+6=78$ personnes", r"$80-78=2$ places libres"], [r"$+6$ adultes", r"$80$ places"], True)


for _nom in ("tr3969_q1_corrige", "tr3970_q3_corrige", "tr3971_q3_corrige", "tr3979_q3_corrige", "tr3978_q1_corrige",
             "tr3980_q1_corrige", "tr3984_q3_corrige", "tr3988_q2_corrige", "tr3988_q3_corrige", "tr3989_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
