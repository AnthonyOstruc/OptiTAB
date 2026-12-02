# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
stack(), GREEN, BLUE du chapitre). Issues listées et comptées ici (TRX), recontrôlées dans verif_transition_310.py.
Le dictionnaire C du chapitre n'est pas modifié. Pas de \\frac : le contrôle d'origine refuse « rac{ »."""
from fractions import Fraction as _F

TRX = {}
_G = GREEN
_O = "otOrange!85!black"
_COUL = {"R": "otRed", "V": "otGreenDark", "B": BLUE, "?": "otMuted"}


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _jeton(x, y, t, anneau=None):
    c = _COUL.get(t, BLUE)
    L = [rf"\draw[{c},fill={c}!7,line width=1pt] ({x:.4f},{y:.4f}) circle (.3);", _n(x, y, t, c)]
    if anneau:
        L.append(rf"\draw[{anneau},line width=1.6pt] ({x:.4f},{y:.4f}) circle (.39);")
    return L


def _bande(n, k, y, u=.3, c=_G, moitie=True):
    L = []
    for i in range(n):
        col = c if i < k else BLUE
        L.append(rf"\draw[{col},fill={col}!{20 if i < k else 4},line width=.8pt] ({i * u:.4f},{y:.4f}) rectangle ({(i + 1) * u:.4f},{y + u:.4f});")
    if moitie:
        L.append(rf"\draw[{_O},line width=1.5pt] ({n / 2 * u:.4f},{y - .15:.4f})--({n / 2 * u:.4f},{y + u + .15:.4f});")
    return L


def _face(x, y, t, c=BLUE, fill=None):
    return [rf"\draw[{c},fill={fill or c + '!5'},line width=.9pt] ({x - .4:.4f},{y - .35:.4f}) rectangle ({x + .4:.4f},{y + .35:.4f});", _n(x, y, t, c)]


# ====================================================================== COURS
def cours_compter():
    sac = ["R", "R", "B", "B", "B"]
    L = [_n(2.1, .9, "un sac de $5$ jetons", "otInk")]
    for i, t in enumerate(sac):
        L += _jeton(i * 1.05, 0, t, _G if t == "R" else None)
    L.append(_n(2.1, -.8, "rouge : $2$ issues favorables sur $5$", _G))
    L.append(_n(2.1, -1.35, "$2$ chances sur $5$", _G))
    TRX["cours_compter"] = (sac.count("R"), len(sac))
    return pic(L)


def cours_contraire():
    L = [_n(2.0, .85, "un dé : pair ou impair ?", "otInk")]
    for i in range(6):
        v = i + 1
        c = _G if v % 2 == 0 else _O
        L += _face(i * .8, 0, f"${v}$", c, c + "!15")
    L.append(_n(2.0, -.8, "pair : $3$ sur $6$ ; impair : $3$ sur $6$", "otInk"))
    L.append(_n(2.0, -1.35, "un évènement et son contraire : $3+3=6$", _G))
    TRX["cours_contraire"] = (sum(1 for v in range(1, 7) if v % 2 == 0), sum(1 for v in range(1, 7) if v % 2))
    return pic(L)


def cours_meme_total():
    L = [_n(-.9, .15, "$3$ sur $8$", BLUE)] + _bande(8, 3, 0, u=.6, moitie=False)
    L += [_n(-.9, -.85, "$6$ sur $16$", BLUE)] + _bande(16, 6, -1.0, u=.3, moitie=False)
    L.append(_n(2.4, -1.65, "même longueur, même part : $3$ sur $8$ $=$ $6$ sur $16$", _G))
    TRX["cours_meme_total"] = _F(3, 8) == _F(6, 16)
    return pic(L)


def cours_remise():
    L = [_n(2.6, 1.0, "on tire un R : avec ou sans remise ?", "otInk")]
    for k, (sac, titre, res) in enumerate([(["R", "R", "B", "B", "B"], "remis et mélangé", "rouge : $2$ sur $5$, comme avant"),
                                           (["R", "B", "B", "B"], "pas remis", "rouge : $1$ sur $4$, le sac a changé")]):
        y = -k * 1.7
        for i, t in enumerate(sac):
            L += _jeton(i * .72, y, t)
        L.append(_n(3.45, y + .15, titre, _G if k == 0 else _O, "anchor=west"))
        L.append(_n(3.45, y - .35, res, _G if k == 0 else _O, r"anchor=west,font=\small"))
    TRX["cours_remise"] = ((2, 5), (1, 4))
    return pic(L)


def cours_moitie():
    L = []
    for k, (f, txt) in enumerate([(2, "moins d'une chance sur deux"), (3, "une chance sur deux"), (4, "plus d'une chance sur deux")]):
        y = -k * .8
        L += _bande(6, f, y, u=.4)
        L.append(_n(2.75, y + .2, f"${f}$ sur $6$ : {txt}", _G if f >= 3 else BLUE, r"anchor=west,font=\small"))
    L.append(_n(1.2, .75, "moitié de $6$ : $3$", _O, r"font=\small"))
    TRX["cours_moitie"] = tuple(_F(f, 6) > _F(1, 2) for f in (2, 3, 4))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4242_q3_corrige():
    L = []
    for i in range(6):
        L += _face(i * .9, 0, f"${i + 1}$", _G, _G + "!15")
    L.append(_n(2.25, -.8, "de $1$ à $6$ : $6$ sur $6$, certain", _G))
    L.append(rf"\draw[{_O},dashed,line width=.9pt] (6.0,-.35) rectangle (6.8,.35);")
    L.append(_n(6.4, 0, "$8$", _O))
    L.append(_n(6.4, -.8, "pas de face $8$ : $0$ sur $6$", _O))
    TRX["4242_q3"] = (sum(1 for v in range(1, 7) if 1 <= v <= 6), sum(1 for v in range(1, 7) if v == 8))
    return pic(L)


def tr4243_q3_corrige():
    sac = ["R"] * 2 + ["V"] * 3 + ["B"] * 5
    L = []
    for i, t in enumerate(sac):
        L += _jeton((i % 5) * 1.0, -(i // 5) * 1.0, t, _G if t == "B" else _O)
    L.append(_n(2.0, -1.9, "bleu : $5$ sur $10$ (vert)", _G))
    L.append(_n(2.0, -2.45, "pas bleu : $5$ sur $10$ (orange)", _O))
    L.append(_n(2.0, -3.0, "autant : une chance sur deux chacun", "otInk"))
    TRX["4243_q3"] = (sac.count("B"), len(sac) - sac.count("B"))
    return pic(L)


def tr4246_q2_corrige():
    r, start, L = 1.3, 90, []
    for k, (ang, num, taille) in enumerate([(180, 1, "la moitié"), (90, 2, "un quart"), (90, 3, "un quart")]):
        col = _O if k == 0 else BLUE
        L.append(rf"\path[draw=otNavy,fill={col}!{18 if k == 0 else 8},line width=1pt] (0,0)--({start}:{r}) arc ({start}:{start + ang}:{r})--cycle;")
        m = math.radians(start + ang / 2)
        L.append(_n(.7 * math.cos(m), .7 * math.sin(m), f"${num}$", BLUE))
        L.append(_n(3.6, .7 - k * .55, f"${num}$ : {taille}", col, r"font=\small"))
        start += ang
    L.append(_n(1.2, -1.75, "secteurs de tailles différentes :", _G))
    L.append(_n(1.2, -2.3, "pas une chance sur trois chacun", _G))
    TRX["4246_q2"] = (_F(180, 360), _F(90, 360), _F(90, 360))
    return pic(L)


def tr4249_q3_corrige():
    u = .1
    L = []
    for k, (nom, v, c) in enumerate([("piques", 13, _G), ("as", 4, BLUE), ("la moitié", 26, _O)]):
        y = -k * .7
        L.append(rf"\draw[otMuted,line width=.6pt] (0,{y:.3f}) rectangle ({52 * u:.3f},{y + .4:.3f});")
        L.append(rf"\draw[{c},fill={c}!20,line width=1pt] (0,{y:.3f}) rectangle ({v * u:.3f},{y + .4:.3f});")
        L.append(_n(-.9, y + .2, nom, c, r"font=\small"))
        L.append(_n(v * u + .5, y + .2, f"${v}$", c, r"font=\small"))
    L.append(_n(2.6, .85, "sur $52$ cartes", "otInk", r"font=\small"))
    L.append(_n(2.6, -2.05, "$13$ et $4$ : tous deux sous la moitié, $26$", _G))
    TRX["4249_q3"] = (13, 4, 52 // 2)
    return pic(L)


def tr4255_q2_corrige():
    L = [_n(-.8, .15, "A", BLUE)] + _bande(6, 3, 0, u=.5, c="otRed")
    L += [_n(-.8, -.85, "B", BLUE)] + _bande(10, 4, -1.0, u=.5, c="otRed")
    L.append(_n(4.9, .15, "$3$ sur $6$ : la moitié", _G, r"font=\small"))
    L.append(_n(6.3, -.85, "$4$ sur $10$ : moins", _O, r"font=\small"))
    L.append(_n(2.5, -1.7, "trait orange : la moitié du sac ; A est meilleur", _G))
    TRX["4255_q2"] = (_F(3, 6) == _F(1, 2), _F(4, 10) < _F(1, 2))
    return pic(L)


SUITE = "PFPPFPPFFP"


def tr4251_q3_corrige():
    L = [_n(3.6, .8, "dix lancers possibles d'une pièce équilibrée", "otInk", r"font=\small")]
    for i, t in enumerate(SUITE):
        L += _face(i * .8, 0, t, _G if t == "P" else BLUE)
    L.append(_n(3.6, -.8, f"${SUITE.count('P')}$ piles et ${SUITE.count('F')}$ faces : c'est possible", _G))
    L.append(_n(3.6, -1.35, "une chance sur deux n'impose pas $5$ piles sur $10$", _G))
    L.append(_n(3.6, -1.9, "dans un sac : remettre le jeton et mélanger", _O))
    TRX["4251_q3"] = (SUITE.count("P"), len(SUITE))
    return pic(L)


def tr4252_q2_corrige():
    couples = ["PP", "PF", "FP", "FF"]
    L = [_n(1.75, .45, "exactement un P", BLUE, r"font=\small"), _n(4.1, .45, "au moins un P", BLUE, r"font=\small")]
    for k, c in enumerate(couples):
        y = -(k + .5) * .6
        L.append(_n(0, y, f"({c[0]} ; {c[1]})", BLUE))
        for j, ok in enumerate([c.count("P") == 1, c.count("P") >= 1]):
            x = 1.75 if j == 0 else 4.1
            L.append(_n(x, y, "oui" if ok else "non", _G if ok else "otMuted"))
    L.append(line((-.7, .15), (5.0, .15), BLUE))
    L.append(_n(2.0, -2.9, "exactement un P : $2$ sur $4$ ; au moins un P : $3$ sur $4$", _G))
    TRX["4252_q2"] = (sum(c.count("P") == 1 for c in couples), sum(c.count("P") >= 1 for c in couples))
    return pic(L)


def tr4254_q2_corrige():
    w, h = .9, .6
    L = [_n(2.5 * w, .75, "sommes des deux tours", "otInk", r"font=\small")]
    for k in range(1, 5):
        L += [_n((k + .5) * w, .3, f"${k}$", BLUE), _n(.5 * w, .3 - k * h, f"${k}$", BLUE)]
    n5 = 0
    for a in range(1, 5):
        for b in range(1, 5):
            x, y = (b + .5) * w, .3 - a * h
            s = a + b
            if s == 5:
                n5 += 1
                L.append(rf"\draw[{_G},fill={_G}!18,line width=1pt] ({b * w + .06:.3f},{y - h / 2 + .06:.3f}) rectangle ({(b + 1) * w - .06:.3f},{y + h / 2 - .06:.3f});")
            L.append(_n(x, y, f"${s}$", _G if s == 5 else "otMuted"))
    L.append(line((w, .6), (w, .3 - 4.5 * h), BLUE))
    L.append(line((0, .3 - .5 * h), (5 * w, .3 - .5 * h), BLUE))
    L.append(_n(2.5 * w, -2.75, "somme $5$ : $4$ cases sur $16$", _G))
    TRX["4254_q2"] = n5
    return pic(L)


def tr4257_q3_corrige():
    avant = ["V"] * 3 + ["B"] * 5
    apres = ["V"] * 4 + ["B"] * 4
    L = [_n(-1.2, 0, "avant", BLUE, r"font=\small"), _n(-1.2, -1.2, "après", _G, r"font=\small")]
    for i, t in enumerate(avant):
        L += _jeton(i * .8, 0, t)
    for i, t in enumerate(apres):
        L += _jeton(i * .8, -1.2, t, _O if i == 3 else None)
    L.append(rf"\draw[{_O},line width=1pt,->] (2.4,-.38)--(2.4,-.8);")
    L.append(_n(2.8, -2.05, "un seul jeton recolorié : $4$ verts sur $8$", _G))
    TRX["4257_q3"] = (apres.count("V"), len(apres), sum(a != b for a, b in zip(avant, apres)))
    return pic(L)


def tr4262_q2_corrige():
    L = [_n(-1.0, .15, "jeu A", BLUE)] + _bande(16, 6, 0, u=.3, moitie=False)
    L += [_n(-1.0, -.85, "jeu B", BLUE)] + _bande(16, 4, -1.0, u=.3, moitie=False)
    L.append(_n(5.9, .15, "$6$ sur $16$", _G, r"font=\small"))
    L.append(_n(5.9, -.85, "$4$ sur $16$", BLUE, r"font=\small"))
    L.append(_n(2.4, -1.75, "$3$ sur $8$ $=$ $6$ sur $16$ : le jeu A est meilleur", _G))
    TRX["4262_q2"] = (_F(3, 8) == _F(6, 16), 6 > 4)
    return pic(L)


for _nom in ("cours_compter", "cours_contraire", "cours_meme_total", "cours_remise", "cours_moitie",
             "tr4242_q3_corrige", "tr4243_q3_corrige", "tr4246_q2_corrige", "tr4249_q3_corrige", "tr4255_q2_corrige",
             "tr4251_q3_corrige", "tr4252_q2_corrige", "tr4254_q2_corrige", "tr4257_q3_corrige", "tr4262_q2_corrige"):
    FIGURES[_nom] = globals()[_nom]()
