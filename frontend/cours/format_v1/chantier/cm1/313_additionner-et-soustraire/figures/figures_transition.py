# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
num(), column(), bars(), comparison(), sauts_gen(), GREEN, BLUE du chapitre). Sommes, différences et écarts
recalculés ici (TRX), recontrôlés dans verif_transition_313.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _droite(y, a, b, pas, points, L_=5.6, lab=None):
    u = L_ / (b - a)
    L = [line((-.1, y), (L_ + .3, y), BLUE, "->")]
    for v in range(a, b + 1, pas):
        x = (v - a) * u
        L.append(line((x, y - .1), (x, y + .1), BLUE))
        if lab is None or v in lab:
            L.append(_n(x, y - .42, num(v), "otMuted", r"font=\small"))
    for v, t, c, dy in points:
        x = (v - a) * u
        L.append(rf"\fill[{c}] ({x:.4f},{y:.4f}) circle (2.4pt);")
        L.append(_n(x, y + dy, t, c, r"font=\small"))
    return L


def _boite(x, y, t, c=BLUE, w=1.2):
    return [rect(x - w / 2, y - .3, w, .6, c), _n(x, y, t, c)]


def _fleche(x1, x2, y, t, c=BLUE):
    return [line((x1, y), (x2, y), c, "->"), _n((x1 + x2) / 2, y + .38, t, c, r"font=\small")]


# ====================================================================== COURS
def cours_verifier():
    L = _boite(0, 0, "$742$") + _fleche(.65, 2.35, 0, r"$-358$") + _boite(3, 0, "$384$", _G)
    L += _boite(0, -1.3, "$384$", _G) + _fleche(.65, 2.35, -1.3, r"$+358$", _G) + _boite(3, -1.3, "$742$", _G)
    L.append(_n(5.2, 0, "soustraction", BLUE, r"font=\small"))
    L.append(_n(5.2, -1.3, "vérification", _G, r"font=\small"))
    L.append(_n(2.2, -2.15, "on retrouve le premier nombre : c'est juste", _G))
    TRX["cours_verifier"] = (742 - 358, 384 + 358)
    return pic(L)


def cours_completer():
    TRX["cours_completer"] = (2 + 30 + 500, 468 + 532)
    return sauts_gen("Compléter $468$ jusqu'à $1\\,000$", [468, 470, 500, 1000], ["+ 2", "+ 30", "+ 500"],
                     r"$2+30+500=532$, donc $468+532=1\,000$")


def cours_zeros():
    rangs = ["M", "C", "D", "U"]
    avant, apres = [4, 0, 0, 0], [3, 9, 9, 10]
    L = []
    for k, r in enumerate(rangs):
        x = k * .9
        L.append(_n(x, .75, r, BLUE, r"font=\small"))
        L += [rect(x - .35, -.3, .7, .6, BLUE), _n(x, 0, f"${avant[k]}$")]
        L += [rect(x - .35, -1.6, .7, .6, _G), _n(x, -1.3, f"${apres[k]}$", _G)]
    L.append(line((1.35, -.4), (1.35, -.9), _O, "->"))
    L.append(_n(5.0, 0, r"$4\,000$", BLUE))
    L.append(_n(5.0, -1.3, "même nombre, échangé", _G, r"font=\small"))
    L.append(_n(1.4, -2.3, "un millier devient $9$ centaines, $9$ dizaines, $10$ unités", "otInk", r"font=\small"))
    TRX["cours_zeros"] = (4000, 3 * 1000 + 9 * 100 + 9 * 10 + 10)
    return pic(L)


# ================================================================== CORRIGÉS
def tr4302_q3_corrige():
    L = _droite(0, 70000, 72000, 500, [(71000, "estimation", _O, .45), (71411, num(71411), _G, .9)], lab=[70000, 71000, 72000])
    L.append(_n(2.8, -1.05, r"$62\,000+9\,000=71\,000$ ; exact : $71\,411$", _G, r"font=\small"))
    L.append(_n(2.8, -1.55, r"contrôle : $71\,411-8\,976=62\,435$", _G, r"font=\small"))
    TRX["4302_q3"] = (62000 + 9000, 62435 + 8976, 71411 - 8976)
    return pic(L)


def tr4303_q3_corrige():
    TRX["4303_q3"] = (3235 + 1768, 55343 + 24657)
    return column(3235, 1768, "+", True)


def tr4305_q3_corrige():
    u = .0085
    L = []
    for k, (a, b, c, t) in enumerate([(198, 643, BLUE, "$643-198$"), (200, 645, _G, "$645-200$")]):
        y = -k * .9
        L.append(rect(a * u, y, (b - a) * u, .45, c))
        L.append(_n((a + b) / 2 * u, y + .225, f"{t} $=445$", c, r"font=\small"))
        L += [_n(a * u, y - .25, f"${a}$", c, r"font=\scriptsize"), _n(b * u, y - .25, f"${b}$", c, r"font=\scriptsize")]
    L.append(_n(3.6, -1.65, "les deux nombres augmentent de $2$ : même écart", _G, r"font=\small"))
    TRX["4305_q3"] = (643 - 198, 645 - 200)
    return pic(L)


def tr4307_q1_corrige():
    L = _boite(0, 0, "$125$", _G) + [_n(.9, 0, "$+$", "otInk")] + _boite(1.8, 0, "$368$") + [_n(2.7, 0, "$+$", "otInk")] + _boite(3.6, 0, "$75$", _G, 1.0)
    L.append(rf"\draw[{_G},line width=1.1pt] (0,.35) .. controls (0,1.2) and (3.6,1.2) .. (3.6,.35);")
    L.append(_n(1.8, 1.25, "$125+75=200$", _G, r"font=\small"))
    L.append(_n(1.8, -.85, "puis $200+368=568$", _G))
    TRX["4307_q1"] = (125 + 75, 125 + 368 + 75)
    return pic(L)


def tr4306_q1_corrige():
    L = _droite(0, 0, 10000, 1000, [(804, num(804), BLUE, .45), (8000, "environ", _O, .9), (8049, num(8049), _G, .45)],
                lab=[0, 5000, 10000])
    L.append(rf"\draw[{_O},line width=1pt,->] (5.95,.0)--(6.5,0);")
    L.append(_n(6.5, .45, r"$80\,490$ : bien plus loin", _O, r"font=\scriptsize"))
    L.append(_n(2.8, -1.05, r"$6\,000+2\,000=8\,000$ : seul $8\,049$ est plausible", _G, r"font=\small"))
    TRX["4306_q1"] = (6000 + 2000, 5982 + 2067)
    return pic(L)


def tr4306_q3_corrige():
    L = _droite(0, 7950, 8100, 50, [(8000, "estimation", _O, .45), (8049, "exact", _G, .9)], lab=[7950, 8000, 8050, 8100])
    L.append(_n(2.8, -1.05, r"$8\,049-8\,000=49$ : on écrit $\approx$, pas $=$", _G, r"font=\small"))
    TRX["4306_q3"] = 8049 - 8000
    return pic(L)


def tr4311_q1_corrige():
    L = _droite(0, 6100, 6500, 100, [(6223, "Sami", _O, .45), (6323, "exact", _G, .45)])
    L.append(rf"\fill[{_G},opacity=.15] ({100 * 5.6 / 400:.3f},-.15) rectangle ({300 * 5.6 / 400:.3f},.15);")
    L.append(_n(2.8, -1.05, r"$6\,200<6\,223<6\,400$ : les bornes ne suffisent pas", _G, r"font=\small"))
    L.append(_n(2.8, -1.55, r"$3\,856+2\,467=6\,323$", _G, r"font=\small"))
    TRX["4311_q1"] = (3800 + 2400, 3900 + 2500, 3856 + 2467)
    return pic(L)


def _ecart(total, partie, lab_total, lab_partie, lab_reste, legende):
    u = 5.6 / total
    L = [rect(0, 0, partie * u, .7, BLUE), _n(partie * u / 2, .35, lab_partie, BLUE, r"font=\small")]
    L.append(rf"\draw[{_G},fill={_G}!25,line width=1pt] ({partie * u:.4f},0) rectangle ({total * u:.4f},.7);")
    L.append(rf"\draw[{_G},line width=.8pt,->] ({total * u + .55:.4f},1.05)--({(partie + total) / 2 * u + .02:.4f},.72);")
    L.append(_n(total * u + .75, 1.25, lab_reste, _G, r"font=\small"))
    L.append(_n(2.8, 1.25, lab_total, "otInk", r"font=\small"))
    L.append(_n(2.8, -.5, legende, _G, r"font=\small"))
    return L


def tr4310_q3_corrige():
    TRX["4310_q3"] = (366, 366 - 350)
    return pic(_ecart(366, 350, "$366$ places libres", "groupe : $350$", "$16$", r"$366-350=16$ places restent libres"))


def tr4313_q3_corrige():
    TRX["4313_q3"] = (486 + 407, 486 - 407)
    return bars(893, [486, 407], ["Mila", "Noé"], True, [r"$486+407=893$ ; $486-407=79$"], "", [True, True])


def tr4312_q3_corrige():
    L = _boite(1.25, 0, r"$11\,185$", _G, 1.6)
    L += [line((1.25, -.4), (1.25, -1.6), BLUE, "->"), _n(2.6, -1.0, r"$-1\,380$", BLUE, r"font=\small")]
    L += _boite(1.25, -2.0, r"$9\,805$", _G, 1.6)
    L += [line((1.25, -2.4), (1.25, -3.6), BLUE, "->"), _n(2.6, -3.0, r"$+2\,675$", BLUE, r"font=\small")]
    L += _boite(1.25, -4.0, r"$12\,480$", _G, 1.6)
    L.append(_n(1.25, .75, "stock final", BLUE, r"font=\small"))
    L.append(_n(1.25, -4.75, "stock initial retrouvé", _G, r"font=\small"))
    TRX["4312_q3"] = (11185 - 1380, 11185 - 1380 + 2675)
    return pic(L)


def tr4315_q3_corrige():
    TRX["4315_q3"] = (625 + 540 + 635, 635 - 625)
    u = 5.6 / 635
    L = [rect(0, 0, 625 * u, .6, BLUE), _n(625 * u / 2, .3, "étape 1 : $625$ km", BLUE, r"font=\small")]
    L += [rect(0, -1.0, 625 * u, .6, _G), _n(625 * u / 2, -.7, "étape 3 : $635$ km", _G, r"font=\small")]
    L.append(rf"\draw[{_O},fill={_O}!35,line width=1pt] ({625 * u:.4f},-1.0) rectangle ({635 * u:.4f},-.4);")
    L.append(rf"\draw[{_O},line width=.8pt,->] ({635 * u + .6:.4f},-1.45)--({630 * u:.4f},-1.02);")
    L.append(_n(635 * u + .85, -1.6, "$10$", _O, r"font=\small"))
    L.append(_n(2.8, -2.2, r"$625+540+635=1\,800$ ; $635-625=10$ km de plus", _G, r"font=\small"))
    return pic(L)


for _nom in ("cours_verifier", "cours_completer", "cours_zeros", "tr4302_q3_corrige", "tr4303_q3_corrige",
             "tr4305_q3_corrige", "tr4307_q1_corrige", "tr4306_q1_corrige", "tr4306_q3_corrige", "tr4311_q1_corrige",
             "tr4310_q3_corrige", "tr4313_q3_corrige", "tr4312_q3_corrige", "tr4315_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
