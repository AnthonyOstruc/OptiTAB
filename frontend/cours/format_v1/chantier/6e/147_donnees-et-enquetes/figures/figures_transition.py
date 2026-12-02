# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, num(), barres(),
données REPONSES68, SPORTS68, HARICOT, TRAJETS, DECHETS, JOURS du chapitre). Les effectifs, totaux et filtres dessinés
sont recalculés depuis les données et recontrôlés dans verif_transition_147.py (TRX). Coordonnées en cm (k = 1)."""
TRX = {}
_R = "otRed!85!black"


def _t(F, x, y, txt, anc="center", coul="otInk", style="lab"):
    F.texte((x, y), txt, anc, style, coul, reel=False)


def _carte(F, x, y, w, h, txt, fond="otSky", bord="otNavy", coul="otInk"):
    F.add(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
          % (fond, bord, f(x), f(y), f(x + w), f(y + h)))
    F.texte((x + w / 2, y + h / 2), txt, "center", "txt,align=center", coul, reel=False)


def _hbar(F, x, y, L, h, fond, txt=None, coul="otInk"):
    F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + L), f(y + h)))
    if txt:
        _t(F, x + L / 2, y + h / 2, txt, "center", coul)


def _barres(F, cats, vals, ymax, pas, hcm=3.2, w=1.1, cols=None, seuil=None, seuil_txt=None, valeurs=True):
    """Diagramme en barres simple (cm) : couleur par barre, ligne de seuil éventuelle."""
    sy = hcm / ymax
    y = 0
    while y <= ymax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] (0,%s) -- (%s,%s);" % (f(y * sy), f(len(cats) * w), f(y * sy)))
        _t(F, -0.12, y * sy, r"\small " + num(y), "east")
        y += pas
    for i, (c, v) in enumerate(zip(cats, vals)):
        x0, x1 = i * w + 0.25 * w, i * w + 0.75 * w
        col = (cols or {}).get(i, "otNavy!70")
        F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (col, f(x0), f(x1), f(v * sy)))
        _t(F, (x0 + x1) / 2, -0.12, c, "north", "otInk", "txt,align=center")
        if valeurs:
            _t(F, (x0 + x1) / 2, v * sy + 0.08, r"\small " + num(v), "south", "otInk", "lab,fill=white,inner sep=1pt")
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (%s,0);" % f(len(cats) * w))
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (0,%s);" % f(ymax * sy + 0.2))
    if seuil is not None:
        F.add(r"\draw[%s,line width=1pt,dash pattern=on 4pt off 2pt] (0,%s) -- (%s,%s);" % (_R, f(seuil * sy), f(len(cats) * w + 0.2), f(seuil * sy)))
        if seuil_txt:
            _t(F, len(cats) * w + 0.3, seuil * sy, seuil_txt, "west", _R, "txt")
    return sy


def _bonhommes(F, n, par_ligne, x0, y0, pas=0.42, fond="otSky", special=None):
    for i in range(n):
        r_, c_ = divmod(i, par_ligne)
        x, y = x0 + c_ * pas, y0 - r_ * pas
        col = (special or {}).get(i, fond)
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] (%s,%s) circle (.09);" % (col, f(x), f(y + 0.1)))
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] (%s,%s) -- (%s,%s) arc (0:180:.13) -- cycle;"
              % (col, f(x - 0.13), f(y - 0.16), f(x + 0.13), f(y - 0.16)))


# ============================================================== COURS
def cours_qualitatif():
    F = Fig(1.0)
    _carte(F, 0, 1.25, 6.4, 1.05, r"qualitatif (un mot, un code)\\couleur, sport, n° de casier", "otOrange!20", "otOrange!90!black")
    _carte(F, 0, 0, 6.4, 1.05, r"quantitatif (un nombre mesuré)\\taille, durée, nombre de frères", "otGreen!20", "otGreenDark")
    TRX["cours_qualitatif"] = 2
    return F.code()

def cours_au_plus():
    F = Fig(1.0)
    prix = (8, 10, 12)
    lignes = (("au plus $10$ €", lambda v: v <= 10), ("moins de $10$ €", lambda v: v < 10))
    res = []
    for i, (titre, ok) in enumerate(lignes):
        y = -i * 1.35
        _t(F, 2.6, y + 0.3, titre, "east", "otInk", "txt")
        for j, v in enumerate(prix):
            x = 3.0 + j * 1.55
            bon = ok(v)
            res.append(bon)
            _carte(F, x, y, 1.3, 0.6, r"$%d$ €" % v, "otGreen!25" if bon else "otRed!12",
                   "otGreenDark" if bon else _R, "otInk")
            _t(F, x + 0.65, y - 0.05, "oui" if bon else "non", "north", VE if bon else _R, "lab")
    TRX["cours_au_plus"] = tuple(res)
    return F.code()

def cours_double_entree():
    F = Fig(1.0)
    lignes = [["", "fille", "garçon", "total"], ["demi-pensionnaire", "11", "10", "21"], ["externe", "3", "4", "7"],
              ["total", "14", "14", "28"]]
    xs = [0, 3.7, 4.9, 6.3, 7.5]
    for i, l in enumerate(lignes):
        y = -i * 0.55
        for j, c in enumerate(l):
            fond = "otGreen!30" if (i, j) == (2, 2) else ("otSky" if i == 0 or j == 0 else "white")
            F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (fond, f(xs[j]), f(y), f(xs[j + 1]), f(y - 0.55)))
            if c:
                _t(F, (xs[j] + xs[j + 1]) / 2, y - 0.275, c if j == 0 or i == 0 else r"$%s$" % c, "center", "otInk", "txt" if j == 0 or i == 0 else "lab")
    F.add(r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (-0.15,-1.375) -- (-0.02,-1.375);" % VE)
    F.add(r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (5.6,0.3) -- (5.6,0.04);" % VE)
    _t(F, 3.7, -2.35, r"ligne « externe », colonne « garçon » : $4$", "north", VE, "txt")
    TRX["cours_double_entree"] = (11 + 10, 3 + 4, 11 + 3, 10 + 4, 21 + 7)
    return F.code()


def cours_axe_zero():
    F = Fig(1.0)
    for x0, depart, titre, col in ((0.0, 0, "axe à partir de 0", VE), (4.2, 4, "axe à partir de 4", _R)):
        sy = 3.0 / (9 - depart)
        for v in range(depart, 10):
            if (v - depart) % (1 if depart else 2) == 0:
                F.add(r"\draw[otRule,line width=.45pt] (%s,%s) -- (%s,%s);" % (f(x0), f((v - depart) * sy), f(x0 + 2.4), f((v - depart) * sy)))
                _t(F, x0 - 0.1, (v - depart) * sy, r"\small $%d$" % v, "east")
        for i, (c, v) in enumerate((("A", 5), ("B", 8))):
            F.add(r"\fill[otNavy!70] (%s,0) rectangle (%s,%s);" % (f(x0 + 0.4 + i * 1.1), f(x0 + 1.0 + i * 1.1), f((v - depart) * sy)))
            _t(F, x0 + 0.7 + i * 1.1, -0.12, c, "north", "otInk", "txt")
        F.add(r"\draw[otInk,line width=.8pt] (%s,0) -- (%s,0) (%s,0) -- (%s,3.2);" % (f(x0), f(x0 + 2.4), f(x0), f(x0)))
        _t(F, x0 + 1.2, -0.55, titre, "north", col, "txt")
    TRX["cours_axe_zero"] = ((8 - 4) / (5 - 4), 8 / 5)
    return F.code()


for _nom in ("cours_qualitatif", "cours_au_plus", "cours_double_entree", "cours_axe_zero"):
    FIGURES[_nom] = globals()[_nom]()


# ============================================================== ÉNONCÉS
def tr3566_enonce():
    F = Fig(1.0)
    for i, q in enumerate(("Comment viens-tu au collège ?", "Combien de minutes dure ton trajet ?", "Quel est le numéro de ton casier ?")):
        _carte(F, 0, -i * 0.8, 7.4, 0.62, q)
    TRX["3566_enonce"] = 3
    return F.code()


def tr3568_enonce():
    F = Fig(1.0)
    cols = {"F": "otGreen!35", "B": "otOrange!35", "N": "otSky", "D": "violet!20", "T": "yellow!40"}
    rep = REPONSES68.split()
    for i, r in enumerate(rep):
        x, y = (i % 13) * 0.55, -(i // 13) * 0.6
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);"
              % (cols[r], f(x), f(y), f(x + 0.45), f(y + 0.45)))
        _t(F, x + 0.225, y + 0.225, r, "center", "otInk", "txt")
    TRX["3568_enonce"] = len(rep)
    return F.code()


def tr3570_enonce():
    F = Fig(1.0)
    _carte(F, 0, 0, 2.6, 0.7, r"6e : $60$ élèves")
    _carte(F, 3.0, 0, 2.6, 0.7, r"5e : $60$ élèves")
    _t(F, 2.8, -0.15, "sport, musique ou aucune activité ?", "north", "otMuted", "txt")
    TRX["3570_enonce"] = 120
    return F.code()


def tr3573_enonce():
    F = Fig(1.0)
    for c in ((0.6, 0.6), (2.6, 0.6)):
        F.add(r"\draw[otNavy,line width=1.2pt] (%s,%s) circle (.55);" % (f(c[0]), f(c[1])))
    F.add(r"\draw[otNavy,line width=1.2pt] (0.6,0.6) -- (1.3,1.4) -- (2.3,1.4) -- (2.6,0.6) (1.3,1.4) -- (1.5,0.6) -- (0.6,0.6) (2.3,1.4) -- (2.4,1.75);")
    for i, t in enumerate((r"prix $\leqslant 400$ €", r"masse $< 14$ kg", r"roues de $26$ pouces")):
        _carte(F, 3.5, 1.45 - i * 0.62, 3.9, 0.5, t, "otOrange!15", "otOrange!90!black")
    TRX["3573_enonce"] = (400, 14, 26)
    return F.code()


def tr3575_enonce():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otOrange!40,draw=otNavy,line width=.8pt] (0,0) -- (1.4,0) -- (1.6,0.9) -- (-0.2,0.9) -- cycle;")
    F.add(r"\draw[otGreenDark,line width=1.6pt] (0.7,0.9) .. controls (0.6,1.6) and (0.85,2.0) .. (0.7,2.6);")
    F.add(r"\fill[otGreen!60] (0.72,2.2) ellipse (.32 and .14) (0.62,1.7) ellipse (.3 and .12);")
    F.add(r"\filldraw[fill=yellow!25,draw=otNavy,line width=.7pt] (2.0,0.9) rectangle (2.35,3.0);")
    for i in range(8):
        F.add(r"\draw[otNavy,line width=.5pt] (2.0,%s) -- (2.15,%s);" % (f(0.9 + i * 0.3), f(0.9 + i * 0.3)))
    _t(F, 2.5, 1.9, "mesure tous les deux jours", "west", "otMuted", "txt")
    TRX["3575_enonce"] = len(HARICOT[0])
    return F.code()


def _axe_minutes(F, y=0.0, k=0.2):
    F.add(r"\draw[otInk,line width=.8pt,-{Stealth[length=1.6mm]}] (0,%s) -- (%s,%s);" % (f(y), f(37 * k), f(y)))
    for m in range(0, 36, 5):
        F.add(r"\draw[otInk,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(m * k), f(y - 0.08), f(m * k), f(y + 0.08)))
        _t(F, m * k, y - 0.15, r"\small $%d$" % m, "north")
    _t(F, 37 * k, y - 0.15, "min", "north west", "otMuted", "txt")


def _points_trajets(F, k=0.2, cols=None):
    cnt = {}
    for v in TRAJETS:
        cnt[v] = cnt.get(v, 0) + 1
        c = (cols or (lambda _: "otNavy"))(v)
        F.add(r"\fill[%s] (%s,%s) circle (.075);" % (c, f(v * k), f(0.12 + (cnt[v] - 1) * 0.18)))


def tr3577_enonce():
    F = Fig(1.0)
    _axe_minutes(F)
    _points_trajets(F)
    TRX["3577_enonce"] = len(TRAJETS)
    return F.code()


def tr3583_enonce():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt,rounded corners=6pt] (0,0) -- (3.2,0) -- (3.2,0.55) .. controls (2.4,0.75) and (1.6,1.0) .. (1.2,1.6) -- (0.2,1.6) -- (0,0.6) -- cycle;")
    _t(F, 3.5, 0.8, "pointure de $10$ élèves de 6e", "west", "otMuted", "txt")
    TRX["3583_enonce"] = 10
    return F.code()


def tr3581_enonce():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) ellipse (2.6 and 1.3);")
    F.add(r"\filldraw[fill=otOrange!35,draw=otOrange!90!black,line width=.9pt] (1.2,-0.3) circle (.55);")
    _t(F, -0.8, 0.3, r"collège : $480$ élèves", "center", "otNavy", "txt")
    _t(F, 2.8, -0.3, r"club de foot : $30$", "west", OR, "txt")
    TRX["3581_enonce"] = (480, 30)
    return F.code()


def tr3579_enonce():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (2.4,0.35);")
    F.add(r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (0.3,0.35) -- (2.1,0.35) -- (1.9,0.85) -- (0.5,0.85) -- cycle;")
    F.add(r"\fill[otOrange!50] (0.8,0.85) ellipse (.25 and .12) (1.4,0.85) ellipse (.3 and .14);")
    _t(F, 1.2, -0.15, "balance", "north", "otMuted", "txt")
    _t(F, 2.8, 0.5, r"\shortstack[l]{restes pesés chaque jour de repas,\\pendant deux semaines}", "west", "otMuted", "txt")
    TRX["3579_enonce"] = len(DECHETS["S1"]) + len(DECHETS["S2"])
    return F.code()


for _nom in ("tr3566_enonce", "tr3568_enonce", "tr3570_enonce", "tr3573_enonce", "tr3575_enonce", "tr3577_enonce",
             "tr3583_enonce", "tr3581_enonce", "tr3579_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ============================================================== CORRIGÉS
def tr3566_q1_corrige():
    F = Fig(1.0)
    _bonhommes(F, 26, 13, 0.2, 0.6, special={0: "otOrange!60"})
    _t(F, 0, 1.15, r"population : les $26$ élèves de la classe", "south west", VE, "txt")
    _t(F, 0, -0.55, "un individu : un élève", "north west", OR, "txt")
    TRX["3566_q1"] = 26
    return F.code()


def tr3566_q3_corrige():
    F = Fig(1.0)
    for i, (t, c, b) in enumerate((("transport : qualitatif", "otOrange!20", "otOrange!90!black"),
                                   ("durée : quantitatif", "otGreen!20", "otGreenDark"),
                                   ("n° de casier : qualitatif", "otOrange!20", "otOrange!90!black"))):
        _carte(F, 0, -i * 0.75, 4.6, 0.6, t, c, b)
    _t(F, 2.3, -1.65, "un numéro n'est pas une quantité", "north", _R, "txt")
    TRX["3566_q3"] = ("qualitatif", "quantitatif", "qualitatif")
    return F.code()


def tr3566_q5_corrige():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) ellipse (2.4 and 1.2);")
    F.add(r"\filldraw[fill=otGreen!30,draw=otGreenDark,line width=.9pt] (1.1,-0.2) circle (.5);")
    _t(F, -0.7, 0.3, "tout le collège", "center", "otNavy", "txt")
    _t(F, 2.6, -0.2, r"la classe ($26$)", "west", VE, "txt")
    _t(F, 0, -1.55, "on ne conclut que sur la classe interrogée", "north", _R, "txt")
    TRX["3566_q5"] = 26
    return F.code()


def tr3568_q2_corrige():
    F = Fig(1.0)
    rep = REPONSES68.split()
    noms = {"F": "football", "B": "basket", "N": "natation", "D": "danse", "T": "tennis"}
    for i, s in enumerate(SPORTS68):
        y = -i * 0.55
        v = rep.count(s)
        _t(F, 0, y, noms[s], "east", "otInk", "txt")
        for g in range(v):
            gi, j = divmod(g, 5)
            xx = 0.25 + gi * 0.75 + j * 0.12
            if j < 4:
                F.add(r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,%s);" % (f(xx), f(y - 0.17), f(xx), f(y + 0.17)))
            else:
                F.add(r"\draw[%s,line width=1pt] (%s,%s) -- (%s,%s);" % (OR, f(0.25 + gi * 0.75 - 0.05), f(y - 0.12), f(0.25 + gi * 0.75 + 0.42), f(y + 0.12)))
        _t(F, 2.0, y, r"$%d$" % v, "west", VE)
    _t(F, 0, -2.85, r"$8 + 5 + 6 + 4 + 2 = 25$", "north west", VE)
    TRX["3568_q2"] = [rep.count(s) for s in SPORTS68]
    return F.code()


def tr3568_q5_corrige():
    F = Fig(1.0)
    rep = REPONSES68.split()
    _barres(F, ["football", "natation"], [rep.count("F"), rep.count("N")], 10, 2, w=1.9, cols={0: "otGreen!60!otGreenDark"})
    F.add(r"\draw[%s,line width=.9pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (4.0,%s) -- (4.0,%s);" % (OR, f(6 * 0.32), f(8 * 0.32)))
    _t(F, 4.1, 7 * 0.32, r"$8 - 6 = 2$", "west", OR)
    TRX["3568_q5"] = rep.count("F") - rep.count("N")
    return F.code()


def tr3570_q3_corrige():
    F = Fig(1.0)
    k = 0.07
    _hbar(F, 0, 0, 62 * k, 0.8, "otGreen!35", r"\shortstack{sport\\$62$}")
    _hbar(F, 62 * k, 0, 27 * k, 0.8, "otOrange!35", r"\shortstack{musique\\$27$}")
    _hbar(F, 89 * k, 0, 31 * k, 0.8, "white", r"\shortstack{aucune\\$31$}")
    F.add(r"\draw[%s,line width=.8pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (0,-0.2) -- (%s,-0.2);" % (VE, f(89 * k)))
    _t(F, 89 * k / 2, -0.3, r"$62 + 27 = 89$ élèves ont une activité", "north", VE, "txt")
    TRX["3570_q3"] = 62 + 27
    return F.code()


def tr3570_q5_corrige():
    F = Fig(1.0)
    k = 0.09
    _hbar(F, 0, 0, 60 * k, 0.5, "white")
    _hbar(F, 0, -0.7, 34 * k, 0.5, "otGreen!35")
    _t(F, 60 * k + 0.12, 0.25, r"les $60$ élèves de 6e", "west", "otInk", "txt")
    _t(F, 60 * k + 0.12, -0.45, r"sport : $34$", "west", VE, "txt")
    F.add(r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt] (%s,-0.75) -- (%s,0.6);" % (_R, f(30 * k), f(30 * k)))
    _t(F, 30 * k, 0.65, r"moitié : $30$", "south", _R, "txt")
    _t(F, 0, -0.9, r"$34 > 30$ : plus de la moitié", "north west", VE, "txt")
    TRX["3570_q5"] = (34, 60 // 2)
    return F.code()


VELOS = {"A": (349, 13.5, 26, 21), "B": (429, 12.8, 26, 24), "C": (299, 15.2, 26, 18), "D": (389, 13.9, 27.5, 21),
         "E": (359, 14.0, 26, 21), "F": (279, 12.4, 24, 7), "G": (399, 13.2, 26, 24), "H": (450, 11.9, 27.5, 27)}


def tr3573_q1_corrige():
    F = Fig(1.0)
    k = 0.035
    x0 = 260
    F.add(r"\draw[otInk,line width=.8pt,-{Stealth[length=1.6mm]}] (0,0) -- (%s,0);" % f((470 - x0) * k))
    for v in range(275, 460, 25):
        F.add(r"\draw[otInk,line width=.5pt] (%s,-0.07) -- (%s,0.07);" % (f((v - x0) * k), f((v - x0) * k)))
    for v in (300, 400, 450):
        _t(F, (v - x0) * k, -0.15, r"\small $%d$" % v, "north")
    F.add(r"\fill[otGreen!25] (0,0.1) rectangle (%s,1.35);" % f((400 - x0) * k))
    F.add(r"\draw[%s,line width=1pt] (%s,-0.1) -- (%s,1.45);" % (_R, f((400 - x0) * k), f((400 - x0) * k)))
    ordre = sorted(VELOS, key=lambda m: VELOS[m][0])
    for i, m in enumerate(ordre):
        p = VELOS[m][0]
        y = 0.35 + (i % 2) * 0.55
        c = VE if p <= 400 else _R
        F.add(r"\fill[%s] (%s,%s) circle (.07);" % (c, f((p - x0) * k), f(y)))
        if m == "G":
            _t(F, (p - x0) * k - 0.12, y, m, "east", c, "txt")
        else:
            _t(F, (p - x0) * k, y + 0.1, m, "south", c, "txt")
    _t(F, (400 - x0) * k + 0.1, 1.45, r"$400$ €", "south west", _R, "txt")
    TRX["3573_q1"] = [m for m in VELOS if VELOS[m][0] <= 400]
    return F.code()


def tr3573_q4_corrige():
    F = Fig(1.0)
    _barres(F, ["A", "G"], [VELOS["A"][3], VELOS["G"][3]], 30, 5, cols={1: "otGreen!60!otGreenDark"})
    _t(F, 2.4, 2.8, r"G : $24 > 21$", "west", VE, "txt")
    TRX["3573_q4"] = max(("A", "G"), key=lambda m: VELOS[m][3])
    return F.code()


def tr3575_q2_corrige():
    F = Fig(1.0)
    L = 10.6 * 0.5
    F.add(r"\filldraw[fill=yellow!20,draw=otNavy,line width=.7pt] (0,0) rectangle (%s,0.55);" % f(12 * 0.5))
    for mm in range(0, 121):
        h = 0.25 if mm % 10 == 0 else (0.16 if mm % 5 == 0 else 0.09)
        F.add(r"\draw[otNavy,line width=%s] (%s,0.55) -- (%s,%s);" % (".5pt" if mm % 10 == 0 else ".3pt", f(mm * 0.05), f(mm * 0.05), f(0.55 - h)))
    for c in range(2, 11, 2):
        _t(F, c * 0.5, 0.25, r"\scriptsize $%d$" % c, "north")
    F.add(r"\draw[%s,line width=1.4pt] (0,0.7) -- (%s,0.7);" % (VE, f(L)))
    _t(F, L / 2, 0.8, r"$106$ mm $= 10{,}6$ cm", "south", VE)
    TRX["3575_q2"] = 106 / 10
    return F.code()


def tr3575_q5_corrige():
    F = Fig(1.0)
    js, hs = HARICOT
    diff = [round(hs[i + 1] - hs[i], 1) for i in range(len(hs) - 1)]
    cats = ["%d-%d" % (js[i], js[i + 1]) for i in range(len(diff))]
    imax = diff.index(max(diff))
    _barres(F, cats, diff, 5, 1, hcm=3.0, w=1.15, cols={imax: "otGreen!60!otGreenDark"})
    _t(F, len(cats) * 1.15 / 2, -0.6, "pousse (cm) entre deux mesures", "north", "otMuted", "txt")
    TRX["3575_q5"] = (cats[imax], max(diff))
    return F.code()


def _groupe(v):
    return 0 if v < 10 else (1 if v < 20 else 2)


def tr3577_q2_corrige():
    F = Fig(1.0)
    k = 0.2
    cols = ["otOrange!90!black", "otGreenDark", "otNavy"]
    F.add(r"\fill[otOrange!12] (0,0.02) rectangle (%s,1.4);" % f(10 * k - 0.1))
    F.add(r"\fill[otGreen!12] (%s,0.02) rectangle (%s,1.4);" % (f(10 * k - 0.1), f(20 * k - 0.1)))
    F.add(r"\fill[otSky] (%s,0.02) rectangle (%s,1.4);" % (f(20 * k - 0.1), f(36 * k)))
    _axe_minutes(F)
    _points_trajets(F, cols=lambda v: cols[_groupe(v)])
    eff = [sum(1 for v in TRAJETS if _groupe(v) == g) for g in range(3)]
    for g, (x, t) in enumerate(((5, r"$< 10$"), (15, r"$10$ à $19$"), (27.5, r"$\geqslant 20$"))):
        _t(F, x * k, 1.45, r"%s : $%d$" % (t, eff[g]), "south", cols[g], "lab")
    TRX["3577_q2"] = eff
    return F.code()


def tr3577_q5_corrige():
    F = Fig(1.0)
    k = 0.25
    eff = [sum(1 for v in TRAJETS if _groupe(v) == g) for g in range(3)]
    x = 0
    for e, c, t in zip(eff, ("otOrange!30", "otGreen!35", "otSky"), ("$< 10$", "$10$ à $19$", r"$\geqslant 20$")):
        _hbar(F, x, 0, e * k, 0.55, c, t)
        x += e * k
    F.add(r"\draw[%s,line width=.8pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (%s,-0.2) -- (%s,-0.2);" % (VE, f(eff[0] * k), f((eff[0] + eff[1]) * k)))
    _t(F, (eff[0] + eff[1] / 2) * k, -0.3, r"$12$ élèves sur $24$ : la moitié", "north", VE, "txt")
    TRX["3577_q5"] = (eff[1], len(TRAJETS) / 2)
    return F.code()


def tr3582_q2_corrige():
    F = Fig(1.0)
    k = 0.2
    gx, fd = 22 - 14, 31 - 14
    _t(F, 0, 0.65, r"ligne « garçons » : $22 - 14 = 8$ externes", "south west", VE, "txt")
    _hbar(F, 0, 0, 14 * k, 0.55, "otSky", r"$14$")
    _hbar(F, 14 * k, 0, gx * k, 0.55, "otGreen!35", r"$%d$" % gx)
    _t(F, 22 * k + 0.12, 0.275, r"$22$", "west", "otInk")
    _t(F, 0, -0.75, r"colonne « demi-p. » : $31 - 14 = 17$ filles", "south west", VE, "txt")
    _hbar(F, 0, -1.4, 14 * k, 0.55, "otSky", r"$14$")
    _hbar(F, 14 * k, -1.4, fd * k, 0.55, "otGreen!35", r"$%d$" % fd)
    _t(F, 31 * k + 0.12, -1.125, r"$31$", "west", "otInk")
    TRX["3582_q2"] = (gx, fd)
    return F.code()


def tr3582_q5_corrige():
    F = Fig(1.0)
    _barres(F, ["garçons", "filles"], [22 - 14, 5], 10, 2, w=1.9, cols={0: "otGreen!60!otGreenDark"})
    _t(F, 3.9, 2.6, r"$8 > 5$", "west", VE)
    TRX["3582_q5"] = (8, 5)
    return F.code()


POINTURES = [36, 38, 38, 39, 40, 38, 37, 36, 39, 41]


def tr3583_q1_corrige():
    F = Fig(1.0)
    k = 0.4
    F.add(r"\fill[otGreen!25] (%s,-0.12) rectangle (%s,0.12);" % (f((32 - 30) * k), f((44 - 30) * k)))
    F.add(r"\draw[otInk,line width=.8pt,-{Stealth[length=1.6mm]}] (0,0) -- (%s,0);" % f(17 * k))
    for v in range(30, 47, 2):
        F.add(r"\draw[otInk,line width=.5pt] (%s,-0.07) -- (%s,0.07);" % (f((v - 30) * k), f((v - 30) * k)))
        _t(F, (v - 30) * k, -0.15, r"\small $%d$" % v, "north")
    _t(F, 38 * k - 30 * k, -0.6, "pointures possibles en 6e", "north", VE, "txt")
    _t(F, 0, 0.25, r"$\leftarrow$ $3{,}9$ : trop petite", "south west", _R, "txt")
    _t(F, 17 * k, 0.25, r"$380$ : trop grande $\rightarrow$", "south east", _R, "txt")
    TRX["3583_q1"] = (3.9 < 30, 380 > 46)
    return F.code()


def tr3583_q2_corrige():
    F = Fig(1.0)
    res = []
    for i, (eleve, saisi, txt_saisi, corr, pourquoi) in enumerate(((4, 3.9, r"$3{,}9$", 39, "virgule en trop"),
                                                                  (6, 380, r"$380$", 38, "zéro en trop"))):
        y = -i * 1.0
        _t(F, -0.15, y + 0.3, r"élève $%d$" % eleve, "east", "otInk", "txt")
        _carte(F, 0, y, 1.4, 0.6, txt_saisi, "otRed!12", _R)
        F.add(r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (1.55,%s) -- (2.45,%s);" % (OR, f(y + 0.3), f(y + 0.3)))
        _carte(F, 2.6, y, 1.4, 0.6, r"$%d$" % corr, "otGreen!25", "otGreenDark")
        _t(F, 4.15, y + 0.3, pourquoi, "west", "otMuted", "txt")
        res.append(corr)
    TRX["3583_q2"] = (round(3.9 * 10), 380 // 10) if tuple(res) == (39, 38) else tuple(res)
    return F.code()


def tr3581_q2_corrige():
    F = Fig(1.0)
    for g in range(6):
        for j in range(5):
            x, y = g * 1.2 + j * 0.2, 0
            c = "otGreen!55" if j < 4 else "white"
            F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + 0.17), f(y + 0.4)))
    _t(F, 0, -0.15, r"$6$ groupes de $5$ : $4$ « football » par groupe ; $24$ sur $30$ = $4$ sur $5$", "north west", VE, "txt")
    TRX["3581_q2"] = (24 // 6, 30 // 6)
    return F.code()


def tr3581_q5_corrige():
    F = Fig(1.0)
    k = 0.05
    _hbar(F, 0, 0, 120 * k, 0.5, "white")
    _hbar(F, 0, -0.7, 42 * k, 0.5, "otGreen!35")
    _t(F, 120 * k + 0.12, 0.25, r"$120$ élèves interrogés", "west", "otInk", "txt")
    _t(F, 42 * k + 0.12, -0.45, r"football : $42$", "west", VE, "txt")
    F.add(r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt] (%s,-0.75) -- (%s,0.6);" % (_R, f(40 * k), f(40 * k)))
    _t(F, 40 * k, 0.65, r"un tiers : $120 \div 3 = 40$", "south", _R, "txt")
    _t(F, 0, -0.9, r"$42 > 40$ : un peu plus d'un tiers, moins de la moitié", "north west", VE, "txt")
    TRX["3581_q5"] = (42, 120 // 3)
    return F.code()

def tr3579_q3_corrige():
    F = Fig(1.0)
    vals = DECHETS["S1"] + DECHETS["S2"]
    cats = [j[:3] + ".\n" + s for s in ("S1", "S2") for j in JOURS]
    cats = [r"\shortstack{%s.\\%s}" % (j[:3], s) for s in ("S1", "S2") for j in JOURS]
    cols = {i: ("otOrange!70" if v > 5 else "otNavy!55") for i, v in enumerate(vals)}
    _barres(F, cats, vals, 7, 1, hcm=3.0, w=0.82, cols=cols, seuil=5, seuil_txt=r"$5$ kg", valeurs=False)
    TRX["3579_q3"] = sum(1 for v in vals if v > 5)
    return F.code()


def tr3579_q4_corrige():
    F = Fig(1.0)
    k = 0.2
    s1, s2 = round(sum(DECHETS["S1"]), 1), round(sum(DECHETS["S2"]), 1)
    _hbar(F, 0, 0, s1 * k, 0.55, "otSky", r"semaine 1 : $20{,}4$ kg")
    _hbar(F, s1 * k, 0, s2 * k, 0.55, "otGreen!30", r"semaine 2 : $21{,}5$ kg")
    F.add(r"\draw[%s,line width=.8pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (0,-0.2) -- (%s,-0.2);" % (OR, f((s1 + s2) * k)))
    _t(F, (s1 + s2) * k / 2, -0.3, r"$20{,}4 + 21{,}5 = 41{,}9$ kg", "north", OR)
    TRX["3579_q4"] = (s1, s2, round(s1 + s2, 1))
    return F.code()


for _nom in ("tr3566_q1_corrige", "tr3566_q3_corrige", "tr3566_q5_corrige", "tr3568_q2_corrige", "tr3568_q5_corrige",
             "tr3570_q3_corrige", "tr3570_q5_corrige", "tr3573_q1_corrige", "tr3573_q4_corrige", "tr3575_q2_corrige",
             "tr3575_q5_corrige", "tr3577_q2_corrige", "tr3577_q5_corrige", "tr3582_q2_corrige", "tr3582_q5_corrige",
             "tr3583_q1_corrige", "tr3583_q2_corrige", "tr3581_q2_corrige", "tr3581_q5_corrige", "tr3579_q3_corrige",
             "tr3579_q4_corrige"):
    FIGURES[_nom] = globals()[_nom]()
