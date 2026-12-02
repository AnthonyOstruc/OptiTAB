# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), n(), pose(), boxes(),
chaine(), table_rangs(), sauts_dec() du chapitre). Toutes les valeurs dessinées sont recalculées ici en fractions
exactes (TRX) et recontrôlées dans verif_transition_299.py."""
from fractions import Fraction as _Q

TRX = {}


def _d(s):
    return _Q(s.replace(",", "."))


# ====================================================================== COURS
def cours_estimer():
    TRX["cours_estimer"] = (13 + 9, _d("12,75") + _d("8,6"))
    return boxes([r"$12{,}75+8{,}6$ : on estime d'abord", r"environ $13+9=22$", r"exact : $21{,}35$, proche de $22$"], True)


def cours_rangs_div():
    TRX["cours_rangs_div"] = [_Q(63, 10), _Q(63, 100), _Q(63, 1000)]
    return table_rangs(["d", "u", "dix.", "cent.", "mill."],
                       [("$63$", ["6", "3", " ", " ", " "], "otInk"),
                        (r"$\div10$", [" ", "6", "3", " ", " "], "otGreenDark"),
                        (r"$\div100$", [" ", "0", "6", "3", " "], "otGreenDark"),
                        (r"$\div1\,000$", [" ", "0", "0", "6", "3"], "otGreenDark")],
                       [r"$6{,}3$ ; $0{,}63$ ; $0{,}063$ : un rang vers la droite à chaque fois"])


def cours_fois5():
    TRX["cours_fois5"] = (_d("2,4") * 10, _d("2,4") * 10 / 2, _d("2,4") * 5)
    return chaine([r"$2{,}4$", "$24$", "$12$"], [r"$\times10$", r"$\div2$"], r"$2{,}4\times5$ : $\times10$, puis la moitié")


def cours_mul_dixiemes():
    TRX["cours_mul_dixiemes"] = (126 * 24, _Q(126 * 24, 10), _d("12,6") * 24)
    return boxes([r"$12{,}6$ cm, c'est $126$ mm", r"$126\times24=3\,024$ mm", r"$3\,024$ mm $=302{,}4$ cm"], True)


for _nom in ("cours_estimer", "cours_rangs_div", "cours_fois5", "cours_mul_dixiemes"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr4018_enonce():
    TRX["4018_enonce"] = 5
    return table_rangs(["d", "u", "dix.", "cent.", "mill."],
                       [(r"$2{,}7$", [" ", "2", "7", " ", " "], "otInk"),
                        (r"$8{,}6$", [" ", "8", "6", " ", " "], "otInk"),
                        (r"$4{,}452$", [" ", "4", "4", "5", "2"], "otInk"),
                        (r"$0{,}457$", [" ", "0", "4", "5", "7"], "otInk"),
                        (r"$13{,}625$", ["1", "3", "6", "2", "5"], "otInk")], [])


def tr4022_enonce():
    L, w = [], 2.0
    for k, t in enumerate(["$140$", "$?$", "$?$"]):
        L.append(rf"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,fill=otSky,minimum width=1.3cm,minimum height=.62cm,text=otNavy] (e{k}) at ({k * w:.2f},0) {{{t}}};")
        if k:
            L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=1.8mm]}}] (e{k - 1}.north east) to[out=40,in=140] (e{k}.north west);")
            L.append(rf"\node[anchor=south,text=otOrange!85!black] at ({(k - .5) * w:.2f},.62) {{$\div2$}};")
    L.append(r"\node[anchor=north,text=otNavy] at (2.0,-.55) {diviser par $4$ : deux moitiés successives};")
    TRX["4022_enonce"] = 140
    return tikz(L)


for _nom in ("tr4018_enonce", "tr4022_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr4012_q1_corrige():
    TRX["4012_q1"] = 25 * 12
    return boxes([r"$24$ rubans de $12{,}6$ cm", r"environ $25$ rubans de $12$ cm", r"$25\times12=300$ : environ $300$ cm"], True)


def tr4018_q1_corrige():
    TRX["4018_q1"] = (_d("2,7") + _d("3,7"), 27 + 37)
    return sauts_dec(2, 7, .1, [2.7, 5.7, 6.4], [(2.7, 5.7, "$+3$"), (5.7, 6.4, r"$+0{,}7$")],
                     r"$2{,}7+3{,}7=6{,}4$ : $27+37=64$ dixièmes")


def tr4018_q3_corrige():
    TRX["4018_q3"] = _d("0,457") + _d("0,007")
    return table_rangs(["u", "dix.", "cent.", "mill."],
                       [(r"$0{,}457$", ["0", "4", "5", "7"], "otInk"),
                        (r"$+0{,}007$", ["0", "0", "0", "7"], "otInk"),
                        ("$=$", ["0", "4", "6", "4"], "otGreenDark")],
                       [r"$7+7=14$ millièmes : $10$ millièmes font $1$ centième"])


def tr4022_q1_corrige():
    TRX["4022_q1"] = (_d("6,35") * 2, _d("13,6") / 2)
    return boxes([r"$6{,}35$ : $635$ centièmes", r"double : $1\,270$ centièmes $=12{,}7$",
                  r"moitié de $13{,}6$ : $68$ dixièmes $=6{,}8$"], True)


def tr4026_q1_corrige():
    TRX["4026_q1"] = (_d("6,8") * 10, _d("6,8") * 5)
    return chaine([r"$6{,}8$", "$68$", "$34$"], [r"$\times10$", r"$\div2$"], r"cinq bobines : $34$ m de fil")


def tr4026_q2_corrige():
    TRX["4026_q2"] = (_d("1,24") * 100, _d("1,24") * 50)
    return chaine([r"$1{,}24$", "$124$", "$62$"], [r"$\times100$", r"$\div2$"], r"cinquante attaches : $62$ €")


def tr4031_q2_corrige():
    TRX["4031_q2"] = (6 * _d("3,45"), 4 * _d("8,75"))
    return boxes([r"gourdes : $6\times3{,}45=20{,}70$ €", r"kits : $4\times8{,}75=35$ €", r"total : $20{,}70+35=55{,}70$ €"], True)


def tr4025_q1_corrige():
    TRX["4025_q1"] = _d("3,75") + _d("2,6")
    return pose("3,75", "2,60", "6,35", corr=True, carries={0: 1})


for _nom in ("tr4012_q1_corrige", "tr4018_q1_corrige", "tr4018_q3_corrige", "tr4022_q1_corrige", "tr4026_q1_corrige",
             "tr4026_q2_corrige", "tr4031_q2_corrige", "tr4025_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
