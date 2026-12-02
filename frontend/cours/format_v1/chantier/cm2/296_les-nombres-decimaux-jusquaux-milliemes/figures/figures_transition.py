# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), nombre(), tableau(),
aligne(), ligne_m(), F, OR du chapitre). Toutes les valeurs sont des millièmes entiers ; elles sont recalculées
ici (TRX) et recontrôlées dans verif_transition_296.py."""
TRX = {}
_G = "otGreenDark"


def _sep(n):
    return f"{n:,}".replace(",", r"\,")


def zooms(v):
    """Trois zooms successifs autour de v (en millièmes) : unités, dixièmes, centièmes ; encadrement sous chaque ligne."""
    L, w = [], 6.0
    a, d, c = v // 1000, (v // 100) % 10, (v // 10) % 10
    niveaux = [(a * 1000, 100, None), (a * 1000 + d * 100, 10, 1), (a * 1000 + d * 100 + c * 10, 1, 2)]
    enc = []
    for r, (deb, pas, pl) in enumerate(niveaux):
        y = -r * 2.0
        fin = deb + 10 * pas
        if r < 2:  # en orange, l'intervalle agrandi sur la ligne suivante
            k0 = (niveaux[r + 1][0] - deb) // pas
            L.append(rf"\fill[otOrange!35] ({k0 * w / 10:.3f},{y - .07:.2f}) rectangle ({(k0 + 1) * w / 10:.3f},{y + .07:.2f});")
        L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.1,{y})--({w + .32},{y});")
        for k in range(11):
            L.append(rf"\draw[otNavy,line width=.65pt] ({k * w / 10:.3f},{y - .09})--({k * w / 10:.3f},{y + .09});")
        g, dr = nombre(F(deb, 1000), pl), nombre(F(fin, 1000), pl)
        L.append(rf"\node[text=otMuted,anchor=north] at (0,{y - .25}) {{${g}$}};")
        L.append(rf"\node[text=otMuted,anchor=north] at ({w},{y - .25}) {{${dr}$}};")
        x = (v - deb) * w / (10 * pas)
        L.append(rf"\fill[{_G}] ({x:.3f},{y}) circle (2.3pt);")
        L.append(rf"\node[text={_G},anchor=north] at ({w / 2},{y - .7}) {{${g}<{nombre(F(v, 1000))}<{dr}$}};")
        enc.append((deb, fin))
    return L, enc


def groupes(v):
    """Combien d'unités, de dixièmes, de centièmes, de millièmes entiers : on garde les chiffres jusqu'au rang."""
    L, w, h = [], .55, .55
    a, b = divmod(v, 1000)
    s = str(a) + f"{b:03d}"
    na = len(str(a))
    noms = ["unités", "dixièmes", "centièmes", "millièmes"]
    res = []
    for r in range(4):
        y = -r * .8
        for i, ch in enumerate(s):
            x = i * w + (.25 if i >= na else 0)
            vert = i < na + r
            fond = "otGreen!25" if vert else "white"
            L.append(rf"\filldraw[fill={fond},draw=otRule,line width=.5pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});")
            L.append(rf"\node[text={_G if vert else 'otMuted'}] at ({x + w / 2:.2f},{y + h / 2:.2f}) {{${ch}$}};")
        L.append(rf"\node[text=otInk] at ({na * w + .12:.2f},{y + .12:.2f}) {{$,$}};")
        n = v // 10 ** (3 - r)
        res.append(n)
        L.append(rf"\node[text={_G},anchor=west] at ({len(s) * w + .5:.2f},{y + h / 2:.2f}) {{${_sep(n)}$ {noms[r]}}};")
    return L, res


# ====================================================================== COURS
def cours_usuelles():
    L, p = [], .22
    for g, (n, t) in enumerate([(50, r"$\frac12=0{,}50$"), (25, r"$\frac14=0{,}25$"), (75, r"$\frac34=0{,}75$")]):
        x0 = g * 2.75
        L.append(rf"\node[text={_G},anchor=south] at ({x0 + 1.1},2.3) {{{t}}};")
        for j in range(100):
            x, y = x0 + (j % 10) * p, 2.0 - (j // 10) * p
            L.append(rf"\draw[otNavy,line width=.35pt,fill={'otGreen!35' if j < n else 'white'}] ({x:.2f},{y:.2f}) rectangle ({x + p:.2f},{y + p:.2f});")
        L.append(rf"\node[text={_G},anchor=north] at ({x0 + 1.1},-.1) {{${n}$ centièmes}};")
    TRX["cours_usuelles"] = [F(1, 2) == F(50, 100), F(1, 4) == F(25, 100), F(3, 4) == F(75, 100)]
    return tikz(L)


def cours_valeur5():
    TRX["cours_valeur5"] = [5000, 500, 50, 5]
    return aligne([(r"$5$", 5000), (r"$0{,}5$", 500), (r"$0{,}05$", 50), (r"$0{,}005$", 5)],
                  {0: [0], 1: [1], 2: [2], 3: [3]}, r"un rang vers la droite : dix fois plus petit")


def cours_237():
    L, p = [], .2
    for g, n in enumerate([100, 100, 37]):
        x0 = g * 2.35
        for j in range(100):
            x, y = x0 + (j % 10) * p, 2.0 - (j // 10) * p
            L.append(rf"\draw[otNavy,line width=.35pt,fill={'otGreen!35' if j < n else 'white'}] ({x:.2f},{y:.2f}) rectangle ({x + p:.2f},{y + p:.2f});")
        L.append(rf"\node[text=otNavy,anchor=south] at ({x0 + 1.0},2.25) {{{'une unité' if n == 100 else r'$37$ centièmes'}}};")
    L.append(rf"\node[text={_G},anchor=north] at (3.35,-.1) {{$2{{,}}37=2+\frac{{37}}{{100}}=\frac{{237}}{{100}}$}};")
    TRX["cours_237"] = 2 * 100 + 37
    return tikz(L)


def cours_encadrer():
    L, enc = zooms(4736)
    TRX["cours_encadrer"] = enc
    return tikz(L)


def cours_groupes():
    L, res = groupes(3047)
    TRX["cours_groupes"] = res
    return tikz(L)


def cours_intercaler():
    L = ligne_m(4300, 1, 10, [(5, r"$4{,}305$", "otNavy", True), (9, r"$4{,}309$", "otNavy", True),
                              (6, "", _G, True), (7, "", _G, True), (8, "", _G, True)], [0, 10],
                notes=[r"entre $4{,}305$ et $4{,}309$ : $4{,}306$ ; $4{,}307$ ; $4{,}308$"])
    TRX["cours_intercaler"] = [4306, 4307, 4308]
    return tikz(L)


for _nom in ("cours_usuelles", "cours_valeur5", "cours_237", "cours_encadrer", "cours_groupes", "cours_intercaler"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr3958_enonce():
    L = []
    for i, t in enumerate([r"$4{,}305$", r"$\frac{43}{10}$", r"$\frac{4\,309}{1\,000}$", r"$4{,}35$", r"$4{,}03$"]):
        x = i * 1.75
        L.append(rf"\filldraw[fill=white,draw=otNavy,line width=.8pt,rounded corners=3pt] ({x:.2f},0) rectangle ({x + 1.5:.2f},1.0);")
        L.append(rf"\draw[otNavy,line width=.6pt] ({x + .75:.2f},.85) circle (.06);")
        L.append(rf"\node[text=otInk] at ({x + .75:.2f},.4) {{{t}}};")
    TRX["3958_enonce"] = 5
    return tikz(L)


def tr3954_enonce():
    L, bw = [], 1.15
    suites = [(r"$+0{,}1$", [r"$2{,}8$", r"$2{,}9$"]), (r"$+0{,}01$", [r"$0{,}98$", r"$0{,}99$"]),
              (r"$+0{,}001$", [r"$0{,}998$", r"$0{,}999$"]), (r"$-0{,}001$", [r"$2{,}002$", r"$2{,}001$"])]
    for r, (pas, donnes) in enumerate(suites):
        y = -r * .9
        L.append(rf"\node[text=otOrange!85!black,anchor=east] at (-.15,{y + .28:.2f}) {{{pas}}};")
        for i in range(5):
            x = i * (bw + .2)
            st = "draw=otNavy,fill=otSky" if i < 2 else "draw=otRule,dashed,fill=white"
            L.append(rf"\filldraw[{st},line width=.7pt,rounded corners=2pt] ({x:.2f},{y:.2f}) rectangle ({x + bw:.2f},{y + .56:.2f});")
            if i < 2:
                L.append(rf"\node[text=otNavy] at ({x + bw / 2:.2f},{y + .28:.2f}) {{{donnes[i]}}};")
            else:
                L.append(rf"\node[text=otMuted] at ({x + bw / 2:.2f},{y + .28:.2f}) {{$\ldots$}};")
    TRX["3954_enonce"] = 4
    return tikz(L)


def tr3965_enonce():
    L = []
    for i, (nom, t) in enumerate([("Aya", r"$3{,}205$ m"), ("Lou", r"$3{,}25$ m"), ("Mia", r"$3{,}209$ m")]):
        x = i * 2.2
        L.append(rf"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=3pt] ({x:.2f},0) rectangle ({x + 1.9:.2f},1.1);")
        L.append(rf"\node[text=otNavy] at ({x + .95:.2f},.8) {{{nom}}};")
        L.append(rf"\node[text=otInk] at ({x + .95:.2f},.32) {{{t}}};")
    L.append(r"\filldraw[fill=otOrange!20,draw=otOrange!85!black,line width=.8pt,rounded corners=3pt] (6.7,0) rectangle (9.0,1.1);")
    L.append(r"\node[text=otOrange!85!black] at (7.85,.8) {record};")
    L.append(r"\node[text=otOrange!85!black] at (7.85,.32) {$3{,}210$ m};")
    TRX["3965_enonce"] = (3205, 3250, 3209, 3210)
    return tikz(L)


for _nom in ("tr3958_enonce", "tr3954_enonce", "tr3965_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3949_q1_corrige():
    TRX["3949_q1"] = F(237, 100) * 1000
    return tableau(F(237, 100))


def tr3950_q3_corrige():
    L, res = groupes(12305)
    TRX["3950_q3"] = res
    return tikz(L)


def tr3954_q1_corrige():
    L = ligne_m(2800, 100, 4, [(2, r"$3{,}0$", OR, True), (3, r"$3{,}1$", _G, True), (4, r"$3{,}2$", _G, True)], [0, 1],
                notes=[r"dix dixièmes font une unité : $2{,}9+0{,}1=3$"])
    TRX["3954_q1"] = [2800 + 100 * k for k in (2, 3, 4)]
    return tikz(L)


def tr3954_q3_corrige():
    L = ligne_m(998, 1, 4, [(2, r"$1{,}000$", OR, True), (3, r"$1{,}001$", _G, True), (4, r"$1{,}002$", _G, True)], [0, 1],
                notes=[r"dix millièmes font un centième, et ainsi de suite jusqu'à $1$"], places=3)
    TRX["3954_q3"] = [998 + k for k in (2, 3, 4)]
    return tikz(L)


def tr3965_q2_corrige():
    data = [("Lou", 3250), ("record", 3210), ("Mia", 3209), ("Aya", 3205)]
    TRX["3965_q2"] = [n for n, v in data if v > 3210]
    return aligne(data, {0: [2], 1: [2], 2: [2], 3: [2]}, r"seule Lou dépasse $3{,}210$ : $5>1$ aux centièmes")


def tr3966_q1_corrige():
    L, enc = zooms(1996)
    TRX["3966_q1"] = enc
    return tikz(L)


for _nom in ("tr3949_q1_corrige", "tr3950_q3_corrige", "tr3954_q1_corrige", "tr3954_q3_corrige", "tr3965_q2_corrige",
             "tr3966_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
