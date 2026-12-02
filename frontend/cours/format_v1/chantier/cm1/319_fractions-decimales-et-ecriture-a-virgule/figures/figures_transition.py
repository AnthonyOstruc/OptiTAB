# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), cells(),
grid(), axis(), hundred_pair(), B, G du chapitre). Valeurs recalculées ici (TRX, Fraction), recontrôlées dans
verif_transition_319.py. La correspondance du chapitre n'est pas modifiée."""
from fractions import Fraction as _F

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _v(f):
    """Écriture à virgule d'une fraction décimale (au plus deux décimales)."""
    e, r = divmod(int(f * 100), 100)
    return f"{e}" if r == 0 else (f"{e}{{,}}{r // 10}" if r % 10 == 0 else f"{e}{{,}}{r:02d}")


def _tableau(titre, lignes, couleurs=None, valeurs=None, legende=None):
    """Tableau D U , d c ; lignes = listes de 4 chiffres ('' si vide)."""
    xs = [0, 1.0, 2.2, 3.2]
    L = [node(1.6, 1.45, titre)]
    for x, h in zip(xs, ["D", "U", "d", "c"]):
        L.append(node(x, .75, _s(h)))
    L += [line(-.5, .45, 3.7, .45), line(1.6, .95, 1.6, -.05 - (len(lignes) - 1) * .65 - .3, "otMuted", "dashed")]
    for i, ch in enumerate(lignes):
        y = -.05 - i * .65
        for j, (x, c) in enumerate(zip(xs, ch)):
            col = (couleurs[i][j] if couleurs else G)
            if c != "":
                L.append(node(x, y, f"${c}$", col))
    yb = -.15 - len(lignes) * .65
    if valeurs:
        for x, t in zip(xs, valeurs):
            if t:
                L.append(node(x, yb, t, G))
        yb -= .75
    if legende:
        L.append(node(1.6, yb - .15, legende, G))
    return pic(L)


def _cases(titre, valeurs, couleurs):
    L = [node(1.85 * (len(valeurs) - 1) / 2 + .65, 1.0, titre)]
    for j, (v, c) in enumerate(zip(valeurs, couleurs)):
        x = j * 1.85
        L.append(rf"\draw[{c},line width=.8pt] ({x:.4f},-.35) rectangle ({x + 1.3:.4f},.35);")
        L.append(node(x + .65, 0, f"${v}$", c))
        if j < len(valeurs) - 1:
            L.append(line(x + 1.4, 0, x + 1.75, 0, B, "->"))
    return L


# ====================================================================== COURS
def cours_tr_bande():
    TRX["cours_tr_bande"] = _v(_F(7, 10))
    L = [node(2.6, 1.3, "Une bande entière = une unité")] + cells(10, 7, c=G)
    L.append(node(2.6, -.55, r"$\frac{7}{10}=0{,}7$ : sept dixièmes", G))
    return pic(L)


def cours_tr_tableau():
    TRX["cours_tr_tableau"] = 20 + 3 + _F(4, 10) + _F(7, 100)
    return _tableau("Le tableau des rangs", [["2", "3", "4", "7"]], valeurs=["20", "3", r"$\frac{4}{10}$", r"$\frac{7}{100}$"],
                    legende=r"$23{,}47=23+\frac{4}{10}+\frac{7}{100}$")


def cours_tr_echanges():
    TRX["cours_tr_echanges"] = (_F(10, 10), _F(100, 100))
    L = [node(3.6, 1.0, "Chaque rang vaut dix fois le suivant")]
    for j, t in enumerate(["1 unité", "10 dixièmes", "100 centièmes"]):
        x = j * 2.75
        c = B if j == 0 else G
        L.append(rf"\draw[{c},line width=.8pt] ({x:.2f},-.35) rectangle ({x + 2.25:.2f},.35);")
        L.append(node(x + 1.125, 0, _s(t), c))
        if j < 2:
            L.append(node(x + 2.5, 0, "$=$", B))
    L.append(node(3.6, -1.0, r"$1=\frac{10}{10}=\frac{100}{100}$", G))
    return pic(L)


def cours_tr_compteur():
    TRX["cours_tr_compteur"] = [_v(_F(98 + k, 100)) for k in range(4)]
    L = _cases("Avancer d'un centième", ["0{,}98", "0{,}99", "1{,}00", "1{,}01"], [B, G, G, G])
    L.append(node(2.95, -.9, r"$\frac{99}{100}+\frac{1}{100}=1$", G))
    return pic(L)


def cours_tr_monnaie():
    TRX["cours_tr_monnaie"] = 2 * 100 + 75
    L = [node(2.3, 3.0, "Une grille entière = un euro")]
    for y in (.6, 1.8):
        L += [rf"\draw[{B},fill={B}!5,line width=.8pt] (.5,{y}) circle (.44);", node(.5, y, _s("1 €"))]
    L += grid(75, x=1.7, y=0, s=.22, c=G)
    L.append(node(2.3, -.6, r"$2{,}75$ euros : $2$ euros et $75$ centimes", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4392_q1_corrige():
    TRX["4392_q1"] = (_F(7, 10), _F(38, 100))
    L = [node(2.6, 1.3, "Dixièmes et centièmes")] + cells(10, 7, c=G)
    L.append(node(2.6, -.45, r"$\frac{7}{10}$ : sept dixièmes", G))
    L += grid(38, x=0, y=-3.4, s=.22, c=G)
    L += [node(4.0, -2.0, r"$\frac{38}{100}$", G), node(4.0, -2.7, _s("trente-huit centièmes"), G)]
    return pic(L)


def tr4394_q3_corrige():
    TRX["4394_q3"] = (2 * 100 + 10, _F(50, 100) == _F(5, 10))
    L = [node(3.3, 2.5, "Deux unités et un dixième")]
    for j, k in enumerate((100, 100, 10)):
        L += grid(k, x=j * 2.4, y=0, s=.2, c=G)
        L.append(node(j * 2.4 + 1.0, -.4, _s(str(k)), G))
    L.append(node(3.3, -1.05, r"$100+100+10=210$ centièmes ; $\frac{50}{100}=\frac{5}{10}$", G))
    return pic(L)


def tr4395_q2_corrige():
    TRX["4395_q2"] = (6 + _F(9, 100), 14 + _F(3, 10))
    return _tableau("Ranger les chiffres", [["", "6", "0", "9"], ["1", "4", "3", ""]], couleurs=[[G, G, _O, G], [G] * 4],
                    legende=r"$6{,}09=6+\frac{9}{100}$ ; $14{,}3=14+\frac{3}{10}$")


def tr4398_q2_corrige():
    TRX["4398_q2"] = 58 + _F(3, 10) + _F(6, 100)
    return _tableau("Décomposer 58,36", [["5", "8", "3", "6"]], valeurs=["50", "8", r"$\frac{3}{10}$", r"$\frac{6}{100}$"],
                    legende=r"$58{,}36=58+\frac{3}{10}+\frac{6}{100}$")


def tr4398_q3_corrige():
    TRX["4398_q3"] = (583, 6, _F(583, 10) + _F(6, 100))
    L = [node(2.0, 1.3, "Regrouper en dixièmes")]
    xs = [0, .8, 1.9, 2.7]
    for x, ch, c in zip(xs, "5836", [G, G, G, B]):
        L += [rf"\draw[{c},line width=.8pt] ({x - .3:.2f},-.3) rectangle ({x + .3:.2f},.3);", node(x, 0, f"${ch}$", c)]
    L.append(node(1.35, -.05, "$,$"))
    L += [line(-.3, -.5, 2.2, -.5, G), line(-.3, -.58, -.3, -.42, G), line(2.2, -.58, 2.2, -.42, G)]
    L += [node(.95, -.9, _s("583 dixièmes"), G), node(2.85, -.9, _s("6 centièmes"), B)]
    L.append(node(1.4, -1.6, r"$58{,}36=\frac{583}{10}+\frac{6}{100}$", G))
    return pic(L)


def tr4397_q2_corrige():
    TRX["4397_q2"] = (_F(12, 10) == _F(120, 100), 6 + _F(4, 100))
    L = [node(2.6, 1.3, "Douze dixièmes")] + cells(10, 10, c=G) + cells(10, 2, y=-.85, c=G)
    L.append(node(2.6, -1.5, r"$1{,}2=\frac{12}{10}=\frac{120}{100}$", G))
    L.append(node(2.6, -2.25, r"$6+\frac{4}{100}=\frac{604}{100}$", G))
    return pic(L)


def tr4397_q3_corrige():
    TRX["4397_q3"] = (_F(417, 100), 4 + _F(17, 100), 4 + _F(1, 10) + _F(7, 100))
    L = [rf"\draw[{B},line width=.9pt] (-.6,-.35) rectangle (.6,.35);", node(0, 0, r"$4{,}17$")]
    for i, t in enumerate([r"$\frac{417}{100}$", r"$4+\frac{17}{100}$", r"$4+\frac{1}{10}+\frac{7}{100}$"]):
        y = 1.15 - i * 1.15
        L += [line(.7, 0, 1.6, y * .85, B, "->"), node(3.0, y, t, G)]
    return pic(L)


def tr4401_q2_corrige():
    TRX["4401_q2"] = (_F(30, 100) == _F(3, 10), _F(9, 100) == _F(9, 10))
    L = [node(2.5, 2.35, "Après la virgule")]
    for r, (k, d, t1, t2, sgn, c) in enumerate([(30, 3, "0{,}30", "0{,}3", "=", G), (9, 9, "0{,}09", "0{,}9", r"\neq", _O)]):
        y = -r * 2.6
        L += grid(k, x=0, y=y, s=.18, c=G)
        L += cells(10, d, x=2.9, y=y + .6, w=2.4, h=.5, c=G)
        L += [node(.9, y - .4, f"${t1}$"), node(4.1, y + .25, f"${t2}$"), node(2.35, y + .85, f"${sgn}$", c)]
    L.append(node(2.5, -3.75, "Sara a raison ; Milo a tort", G))
    return pic(L)


def tr4401_q3_corrige():
    TRX["4401_q3"] = (_F(230, 100) == _F(23, 10), _F(203, 100) != _F(23, 10))
    return _tableau("Quel zéro peut partir ?", [["", "2", "3", "0"], ["", "2", "0", "3"]],
                    couleurs=[[G, G, G, "otMuted"], [G, G, _O, G]],
                    legende=r"$2{,}30=2{,}3$ ; le zéro de $2{,}03$ reste")


def tr4400_q3_corrige():
    TRX["4400_q3"] = (305, 350, 50 - 5)
    L = [node(2.6, 2.8, "Après 3 euros")]
    L += grid(5, x=0, y=0, s=.22, c=G) + grid(50, x=3.0, y=0, s=.22, c=_O)
    L += [node(1.1, -.45, r"$3{,}05$ € : $5$ centimes", G), node(4.1, -.45, r"$3{,}5$ € : $50$ centimes", _O)]
    L.append(node(2.6, -1.15, r"$50-5=45$ centimes d'écart", G))
    return pic(L)


def tr4402_q1_corrige():
    TRX["4402_q1"] = _F(143, 100)
    return hundred_pair(143, True, True)


def tr4403_q3_corrige():
    TRX["4403_q3"] = [_v(_F(301 - k, 100)) for k in range(4)]
    L = _cases("Reculer d'un centième", ["3{,}01", "3{,}00", "2{,}99", "2{,}98"], [B, G, G, G])
    L.append(node(2.95, -.9, r"$3-\frac{1}{100}=2{,}99$", G))
    return pic(L)


def tr4393_q1_corrige():
    TRX["4393_q1"] = (_F(24, 10), _F(28, 10))
    L = [node(2.8, 1.4, "Compter les dixièmes depuis 2")] + axis(200, 300, [("A", 240, True), ("B", 280, True)], corr=True)
    L.append(node(2.8, -1.9, r"$\frac{24}{10}=2{,}4$ ; $\frac{28}{10}=2{,}8$", G))
    return pic(L)


NOUVELLES = ("cours_tr_bande", "cours_tr_tableau", "cours_tr_echanges", "cours_tr_compteur", "cours_tr_monnaie",
             "tr4392_q1_corrige", "tr4394_q3_corrige", "tr4395_q2_corrige", "tr4398_q2_corrige", "tr4398_q3_corrige",
             "tr4397_q2_corrige", "tr4397_q3_corrige", "tr4401_q2_corrige", "tr4401_q3_corrige", "tr4400_q3_corrige",
             "tr4402_q1_corrige", "tr4403_q3_corrige", "tr4393_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
