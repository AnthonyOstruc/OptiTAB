# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), xy(), line(),
rect(), stack(), end(), hand_angles(), stamp(), duration(), timeline(), barres(), GREEN, BLUE, OR du chapitre).
Heures et durées recalculées en secondes (TRX), recontrôlées dans verif_transition_308.py.
Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def sec(h=0, m=0, s=0):
    return 3600 * h + 60 * m + s


def hms(t):
    return (t // 3600, t % 3600 // 60, t % 60)


def _cadran(cx, cy, r, numeros=True):
    L = [rf"\draw[{BLUE},line width=1.1pt,fill=white] ({cx},{cy}) circle ({r});"]
    for k in range(60):
        a, b = end(k * 6, r * (.93 if k % 5 else .88)), end(k * 6, r * .98)
        L.append(line((cx + a[0], cy + a[1]), (cx + b[0], cy + b[1]), "otMuted" if k % 5 else BLUE, "line width=.5pt"))
    if numeros:
        for k in (12, 3, 6, 9):
            x, y = end(k * 30, r * .74)
            L.append(_n(cx + x, cy + y, f"${k}$", BLUE, r"font=\small"))
    return L


def _aiguille(cx, cy, angle, r, c, w):
    x, y = end(angle, r)
    return line((cx, cy), (cx + x, cy + y), c, "line width=" + w)


def _ecran(cx, cy, texte, c=BLUE, w=2.6):
    return [rf"\draw[{c},fill=otInk!5,line width=1.2pt,rounded corners=4pt] ({cx - w / 2},{cy - .38}) rectangle ({cx + w / 2},{cy + .38});",
            _n(cx, cy, rf"\texttt{{\Large {texte}}}", c)]


# ====================================================================== COURS
def cours_secondes():
    L = []
    for k, (cx, ang, col, w, t1, t2) in enumerate([(0, 0, _O, ".8pt", "un tour de trotteuse", "$60$ s $=1$ min"),
                                                   (4.0, 0, BLUE, "1.6pt", "un tour de grande aiguille", "$60$ min $=1$ h")]):
        L += _cadran(cx, 0, 1.2)
        L.append(_aiguille(cx, 0, ang, .62, col, w))
        L.append(rf"\fill[otNavy] ({cx},0) circle (1.8pt);")
        L.append(rf"\draw[{_G},line width=1.1pt,->] {xy((cx + 1.45 * math.cos(math.radians(80)), 1.45 * math.sin(math.radians(80))))} arc[start angle=80,end angle=-250,radius=1.45];")
        L += [_n(cx, -1.85, t1, col if k == 0 else BLUE), _n(cx, -2.4, t2, _G)]
    TRX["cours_secondes"] = (sec(m=1), sec(h=1))
    return pic(L)


def cours_numerique():
    L = _ecran(0, 0, "14 : 05 : 30", BLUE, 4.8)
    for x, t in [(-1.65, "heures"), (0, "minutes"), (1.65, "secondes")]:
        L.append(_n(x, -.75, t, _G, r"font=\small"))
    L.append(_n(0, -1.35, "$14$ h $05$ min $30$ s : deux heures de l'après-midi", "otInk", r"font=\small"))
    TRX["cours_numerique"] = sec(14, 5, 30)
    return pic(L)


def cours_regrouper():
    u = .05
    L = [rf"\draw[draw={BLUE},fill={BLUE}!8,line width=1pt] (0,0) rectangle ({60 * u},.8);",
         rf"\draw[draw={_G},fill={_G}!12,line width=1pt] ({60 * u},0) rectangle ({90 * u},.8);"]
    L += [_n(30 * u, .4, "$60$ min $=1$ h", BLUE), _n(75 * u, .4, "$30$ min", _G)]
    L.append(_n(45 * u, 1.3, "$90$ min", "otInk"))
    L.append(_n(45 * u, -.5, "$90$ min $=1$ h $30$ min", _G))
    L.append(_n(45 * u, -1.1, "de même : $75$ s $=1$ min $15$ s", _G))
    TRX["cours_regrouper"] = (hms(sec(m=90)), hms(75))
    return pic(L)


def cours_demi_quart():
    L = []
    for k, (m, t1) in enumerate([(15, "un quart d'heure"), (30, "une demi-heure"), (45, "trois quarts d'heure")]):
        cx = 2.9 * k
        L += _cadran(cx, 0, 1.0, False)
        L.append(rf"\fill[{_G}!25] ({cx},0) -- ({cx},.9) arc[start angle=90,end angle={90 - 6 * m},radius=.9] -- cycle;")
        L.append(_aiguille(cx, 0, 6 * m, .85, BLUE, "1.5pt"))
        L.append(_aiguille(cx, 0, 0, .85, "otMuted", ".8pt"))
        L.append(rf"\fill[otNavy] ({cx},0) circle (1.6pt);")
        L += [_n(cx, -1.4, t1, BLUE, r"font=\small"), _n(cx, -1.9, f"${m}$ min", _G)]
    TRX["cours_demi_quart"] = (60 // 4, 60 // 2, 3 * 60 // 4)
    return pic(L)


# ================================================================== CORRIGÉS
def tr4201_q3_corrige():
    L = _ecran(0, 0, "08:20:15", BLUE) + _ecran(4.4, 0, "20:20:15", _G)
    L += [_n(0, .8, "le matin", BLUE), _n(4.4, .8, "le soir", _G)]
    L.append(rf"\draw[{_O},line width=1.1pt,->] (1.45,0)--(2.95,0);")
    L.append(_n(2.2, .35, "$+12$ h", _O, r"font=\small"))
    L.append(_n(2.2, -.85, "mêmes aiguilles : on ajoute $12$ h le soir", _G))
    TRX["4201_q3"] = hms(sec(8, 20, 15) + sec(12))
    return pic(L)


def tr4200_q2_corrige():
    pic_tl = timeline(["début", "$1$ jour", "$2$ jours", "fin"], ["$24$ h", "$24$ h", "$3$ h"], True,
                      title="Deux jours et trois heures", footer="$24+24+3=51$ h")
    TRX["4200_q2"] = (2 * 24 + 3)
    return pic_tl


def tr4200_q3_corrige():
    TRX["4200_q3"] = (sec(1, 25) // 60, sec(1, 25))
    return barres([(60, "$1$ h $=60$ min", BLUE, BLUE + "!8"), (25, "$25$ min", _G, _G + "!12")], .05,
                  "$1$ h $25$ min", [("$60+25=85$ min", _G), (r"$85\times60=5\,100$ s", _G)])


def tr4208_q1_corrige():
    R = 3.0
    L = [rf"\draw[{BLUE},line width=1.1pt] {xy(end(74, R))} arc[start angle=16,end angle=-22,radius={R}];"]
    for mnt in range(13, 19):
        a, b = end(mnt * 6, R * (.86 if mnt % 5 == 0 else .91)), end(mnt * 6, R)
        L.append(line(a, b, BLUE if mnt % 5 == 0 else "otMuted", "line width=.8pt"))
    for mnt in (14, 15, 16, 17):
        x, y = end(mnt * 6, R + .3)
        L.append(_n(x, y, f"${mnt}$", BLUE, r"font=\small"))
    ang = hand_angles(13, 15, 30)["m"]
    L.append(_aiguille(0, 0, ang, R * .97, _G, "1.6pt"))
    L.append(r"\fill[otNavy] (0,0) circle (2pt);")
    L.append(_n(1.5, 1.3, "près du $3$, en minutes", "otInk", r"font=\small"))
    L.append(_n(1.6, -1.65, "$15$ min $30$ s : à mi-chemin entre $15$ et $16$", _G))
    TRX["4208_q1"] = ang
    return pic(L)


def tr4207_q3_corrige():
    u = .012
    x = lambda t: (t - 4000) * u
    L = [line((x(4000) - .2, 0), (x(4400) + .3, 0), BLUE, "->")]
    for t in range(4000, 4401, 100):
        L.append(line((x(t), -.1), (x(t), .1), BLUE))
        L.append(_n(x(t), -.4, rf"${t // 1000}\,{t % 1000:03d}$", "otMuted", r"font=\small"))
    for t, n, c in [(4200, "D", BLUE), (4320, "B", _G)]:
        L.append(rf"\fill[{c}] ({x(t):.4f},0) circle (2.2pt);")
        L.append(_n(x(t), .4, f"${n}$", c))
    L.append(rf"\draw[{_O},line width=1.1pt,<->] ({x(4200):.4f},.85)--({x(4320):.4f},.85);")
    L.append(_n((x(4200) + x(4320)) / 2, 1.2, "$120$ s", _O, r"font=\small"))
    L.append(_n(2.4, -1.0, r"$4\,320-4\,200=120$ s, soit $2$ min", _G))
    TRX["4207_q3"] = (sec(1, 12) - 4200, (sec(1, 12) - 4200) // 60)
    return pic(L)


def _tableau(lignes, titres, w=1.2, h=.55, couleurs=None):
    L = []
    for j, t in enumerate(titres):
        L.append(_n((j + .5) * w, .3, t, "otInk", r"font=\small"))
    for i, ligne in enumerate(lignes):
        y = -(i + 1) * h
        col = couleurs[i] if couleurs else BLUE
        for j, v in enumerate(ligne):
            L.append(rect(j * w, y, w, h, col, col + "!6"))
            if v != "":
                L.append(_n((j + .5) * w, y + h / 2, f"${v}$", col))
    return L


def tr4209_q3_corrige():
    parts = [(0, 0, 24), (0, 12, 0), (2, 22, 15)]
    tot = hms(sum(sec(*p) for p in parts))
    lignes = [["", "", 24], ["", 12, ""], [2, 22, 15], list(tot)]
    L = _tableau(lignes, ["h", "min", "s"], couleurs=[BLUE, BLUE, BLUE, _G])
    L.append(line((-.1, -3 * .55 - .03), (3.7, -3 * .55 - .03), _G, "line width=1.6pt"))
    L.append(_n(4.25, -1.925, "total", _G))
    L.append(_n(1.8, -2.75, "$24+15=39$ s ; $12+22=34$ min", _G))
    TRX["4209_q3"] = tot
    return pic(L)


def tr4219_q1_corrige():
    pts = [sec(15, 34, 35), sec(15, 35, 20), sec(16, 10, 20), sec(17, 10, 20)]
    sauts = ["$-45$ s", "$-35$ min", "$-1$ h"]
    L = []
    for k, t in enumerate(pts):
        h, m, s = hms(t)
        x = 2.15 * k
        L += [line((x, -.1), (x, .1), _G), _n(x, -.65, stamp(h, m, s), _G, r"font=\small")]
        if k < 3:
            L.append(line((x + 2.15, 0), (x, 0), _G, "->"))
            L.append(_n(x + 1.075, .4, sauts[k], _O, r"font=\small"))
    L.append(_n(3.2, 1.2, "reculer depuis la fin (étapes non à l'échelle)", "otInk", r"font=\small"))
    L.append(_n(3.2, -1.6, "début : $15$ h $34$ min $35$ s", _G))
    TRX["4219_q1"] = hms(sec(17, 10, 20) - sec(1, 35, 45))
    return pic(L)


def tr4217_q1_corrige():
    u = 1.4
    L = [rf"\fill[{BLUE}!8] (0,-.25) rectangle ({2 * u},.25);", rf"\fill[{_G}!10] ({2 * u},-.25) rectangle ({4 * u},.25);"]
    L.append(line((0, 0), (4 * u + .2, 0), BLUE, "->"))
    for k, t in enumerate(["$22$ h", "$23$ h", "minuit", "$1$ h", "$2$ h"]):
        L.append(line((k * u, -.3), (k * u, .3), _O if k == 2 else BLUE, "line width=1.4pt" if k == 2 else ""))
        L.append(_n(k * u, -.6, t, _O if k == 2 else BLUE, r"font=\small"))
    L += [_n(u, 1.0, "lundi", BLUE), _n(3 * u, 1.0, "mardi", _G)]
    for t, lab, c, yl in [(23 + 35 / 60, "départ $23$ h $35$", BLUE, .5), (24 + 50 / 60, "arrivée $0$ h $50$", _G, -1.1)]:
        x = (t - 22) * u
        L.append(rf"\fill[{c}] ({x:.4f},0) circle (2.4pt);")
        L.append(_n(x, yl, lab, c, r"font=\small"))
    L.append(_n(2 * u, -1.75, "à minuit, on passe de lundi à mardi", _O))
    TRX["4217_q1"] = (sec(24) - sec(23, 35) + sec(0, 50)) // 60
    return pic(L)


def tr4214_q1_corrige():
    L = _tableau([[25, 40], [18, 35], [43, 75], [44, 15]], ["min", "s"], couleurs=[BLUE, BLUE, _O, _G])
    L.append(line((-.1, -2 * .55 - .03), (2.5, -2 * .55 - .03), BLUE, "line width=1.6pt"))
    L.append(_n(4.0, -1.375, "$75$ s $=1$ min $15$ s", _O))
    L.append(_n(1.2, -2.75, "$44$ min $15$ s", _G))
    TRX["4214_q1"] = hms(sec(m=25, s=40) + sec(m=18, s=35))
    return pic(L)


def tr4214_q3_corrige():
    TRX["4214_q3"] = hms(sec(9, 12, 50) + sec(m=44, s=15))
    return timeline([stamp(9, 12, 50), stamp(9, 13, 0), stamp(9, 57, 0), stamp(9, 57, 5)],
                    ["$10$ s", "$44$ min", "$5$ s"], True, footer="Fin : $9$ h $57$ min $05$ s")


for _nom in ("cours_secondes", "cours_numerique", "cours_regrouper", "cours_demi_quart", "tr4201_q3_corrige",
             "tr4200_q2_corrige", "tr4200_q3_corrige", "tr4208_q1_corrige", "tr4207_q3_corrige", "tr4209_q3_corrige",
             "tr4219_q1_corrige", "tr4217_q1_corrige", "tr4214_q1_corrige", "tr4214_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
