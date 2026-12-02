# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), box(),
band_fig(), tags2(), jug2(), vessel(), B, G du chapitre). Masses et contenances recalculées en nombres entiers (TRX),
recontrôlées dans verif_transition_323.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _conv(titre, cols, lignes, legende):
    """Tableau de conversion ; lignes = (dict colonne -> chiffre, colonne suivie de la virgule ou None)."""
    pas = .85
    L = [node(pas * (len(cols) - 1) / 2, 1.45, titre)]
    for j, c in enumerate(cols):
        L.append(node(j * pas, .8, _s(c)))
    L.append(line(-.4, .5, pas * (len(cols) - 1) + .4, .5))
    for i, (chiffres, virgule) in enumerate(lignes):
        y = -.05 - i * .7
        for c, d in chiffres.items():
            L.append(node(cols.index(c) * pas, y, f"${d}$", G))
        if virgule:
            L.append(node(cols.index(virgule) * pas + .32, y - .12, "$,$", G))
    L.append(node(pas * (len(cols) - 1) / 2, -.2 - len(lignes) * .7, legende, G))
    return pic(L)


def _tableau2(titre, entetes, lignes):
    L = [node(2.3, 1.15, titre), node(.9, .5, _s(entetes[0])), node(3.9, .5, _s(entetes[1])), line(-.6, .2, 5.0, .2)]
    for i, (a, b) in enumerate(lignes):
        y = -.3 - i * .62
        L += [node(.9, y, _s(a)), node(3.9, y, b, G)]
    return pic(L)


def _balance(gauche, droite, legende, titre="Plateaux en équilibre"):
    """Balance en équilibre ; gauche/droite = listes de (texte, couleur)."""
    L = [node(3.5, 3.2, titre), line(0, 1.9, 7.0, 1.9), line(3.5, 1.9, 3.5, -.45), line(2.8, -.45, 4.2, -.45)]
    for a, b in [(0, 2.8), (4.2, 7.0)]:
        L += [line(a, 1.9, a, .7), line(b, 1.9, b, .7), line(a, .7, b, .7)]
    for x0, objets in [(.1, gauche), (4.3, droite)]:
        w = 2.6 / len(objets)
        for j, (t, c) in enumerate(objets):
            lab = rf"\shortstack{{{t.split()[0]}\\{t.split()[1]}}}" if " " in t else t
            L += [box(x0 + j * w + .06, .75, w - .12, .95, c), node(x0 + j * w + w / 2, 1.22, r"\footnotesize " + lab, c)]
    L.append(node(3.5, -1.2, legende, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_masse():
    TRX["cours_tr_masse"] = 2 * 1000 + 400
    return _conv("Convertir une masse", ["kg", "hg", "dag", "g"], [({"kg": "2", "hg": "4", "dag": "0", "g": "0"}, "kg")],
                 r"$2{,}4$ kg $=2\,400$ g")


def cours_tr_contenance():
    TRX["cours_tr_contenance"] = 150
    return _conv("Convertir une contenance", ["hL", "daL", "L", "dL", "cL", "mL"], [({"L": "1", "dL": "5", "cL": "0"}, "L")],
                 r"$1{,}5$ L $=150$ cL")


# ================================================================== CORRIGÉS
def tr4452_q1_corrige():
    TRX["4452_q1"] = ["mg", "g", "kg", "t"]
    return _tableau2("Une unité pour chaque masse", ["objet", "unité"],
                     [("grain de riz", "mg"), ("livre", "g"), ("enfant", "kg"), ("camion chargé", "t")])


def tr4452_q3_corrige():
    TRX["4452_q3"] = (150, 10, 20)
    return tags2(["Orange : environ 150 g", "Arrosoir : environ 10 L", "Valise remplie : environ 20 kg"],
                 "Des estimations : on vérifie en mesurant", "Estimer, puis mesurer")


def tr4454_q2_corrige():
    TRX["4454_q2"] = 720
    return _conv("720 g en kilogrammes", ["kg", "hg", "dag", "g"], [({"kg": "0", "hg": "7", "dag": "2", "g": "0"}, "kg")],
                 r"$1$ kg $=1\,000$ g, donc $720$ g $=0{,}72$ kg")


def tr4454_q3_corrige():
    TRX["4454_q3"] = (720 + 50, 500 + 200 + 20 + 50)
    return _balance([("sac", B), ("50 g", G)], [("500 g", B), ("200 g", B), ("20 g", B), ("50 g", G)],
                    r"$720+50=770$ g de chaque côté : toujours l'équilibre")


def tr4453_q1_corrige():
    TRX["4453_q1"] = 200 + 50
    return band_fig([(200, "versé dans B : 200 mL"), (50, "reste : 50 mL")], "Tout le contenu de A",
                    r"$200+50=250$ mL", [B, G], True)


def tr4457_q1_corrige():
    TRX["4457_q1"] = (305, 1230, 41, 21)
    return _conv("Grammes, décigrammes, centigrammes", ["dag", "g", "dg", "cg"],
                 [({"g": "3", "dg": "0", "cg": "5"}, "g"), ({"dag": "1", "g": "2", "dg": "3"}, "g")],
                 r"$3{,}05$ g $=305$ cg ; $12{,}3$ dag $=123$ g")


def tr4457_q3_corrige():
    TRX["4457_q3"] = sorted([330, 350, 400])
    return tags2(["0,33 t = 330 kg", "350 kg", "0,4 t = 400 kg"], "Ordre : 330 kg, 350 kg, 400 kg",
                 "Comparer en kilogrammes")


def tr4458_q3_corrige():
    TRX["4458_q3"] = (60 + 35, 100 - 95)
    return band_fig([(60, "60 cL"), (35, "35 cL"), (5, "")], "Carafe de 1 L = 100 cL",
                    r"$60+35=95$ cL ; il reste $100-95=5$ cL", [B, G, _O], True)


def tr4460_q3_corrige():
    TRX["4460_q3"] = 250
    return jug2(250, "250 mL = 25 cL, lu à hauteur des yeux")


def tr4466_q1_corrige():
    TRX["4466_q1"] = (4 * 72, 4 * 72 + 65)
    L = [node(3.0, 2.0, "Quatre caisses et un colis")]
    for j in range(4):
        L += [box(j * 1.2, .5, 1.05, .8, B), node(j * 1.2 + .525, .9, _s("72 kg"))]
    L += [box(4.8, .5, 1.05, .8, G), node(5.325, .9, _s("65 kg"), G)]
    L += [node(2.35, -.05, _s("$4\\times72=288$ kg"), B)]
    L.append(node(3.0, -.75, r"$288+65=353$ kg", G))
    return pic(L)


def tr4464_q1_corrige():
    TRX["4464_q1"] = 1050 - 180
    return band_fig([(180, "bol : 180 g"), (870, "préparation : 870 g")], "Bol plein : 1,05 kg = 1 050 g",
                    r"$1\,050-180=870$ g", [B, G], True)


def tr4465_q3_corrige():
    TRX["4465_q3"] = (40 - 30, 200 + 30)
    h = 2.8
    L = [node(1.0, h + .75, "La sixième bouteille")]
    L += [box(.04, .04, 1.12, h * 30 / 40 - .04, G), line(0, h, 0, 0), line(0, 0, 1.2, 0), line(1.2, 0, 1.2, h),
          line(-.1, h, 1.3, h, B, "dashed")]
    L += [node(-.85, h, _s("40 cL"), B), node(2.0, h * 30 / 80, _s("30 cL"), G), node(2.45, h * 35 / 40, _s("manque 10 cL"), _O)]
    L.append(node(1.0, -.6, r"$40-30=10$ cL ; $200+30=230$ cL", G))
    return pic(L)


def tr4463_q3_corrige():
    TRX["4463_q3"] = (4 * 75 // 10, 35 - 30)
    return band_fig([(30, "4 arrosoirs : 30 L"), (5, "5 L")], "Reste dans la citerne : 35 L",
                    r"$4\times7{,}5=30$ ; $35-30=5$ L $=50$ dL", [B, G], True)


NOUVELLES = ("cours_tr_masse", "cours_tr_contenance", "tr4452_q1_corrige", "tr4452_q3_corrige", "tr4454_q2_corrige",
             "tr4454_q3_corrige", "tr4453_q1_corrige", "tr4457_q1_corrige", "tr4457_q3_corrige", "tr4458_q3_corrige",
             "tr4460_q3_corrige", "tr4466_q1_corrige", "tr4464_q1_corrige", "tr4465_q3_corrige", "tr4463_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
