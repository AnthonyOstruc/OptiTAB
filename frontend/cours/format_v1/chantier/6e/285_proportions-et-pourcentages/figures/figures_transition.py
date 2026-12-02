# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), barre(), barre_pc(),
grille100(), accolades, etiquette(), couleurs du chapitre). Tous les pourcentages et toutes les quantités dessinés
sont calculés en fractions exactes (Fr) et recontrôlés dans verif_transition_285.py (TRX)."""
TRX = {}
NAVY = "otNavy"


def _n(x, y, txt, anc="center", coul="otInk", style=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, coul, ("," + style) if style else "", f(x), f(y), txt)


def _carte(x, y, w, h, txt, fond="otSky", bord="otNavy"):
    return [r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, txt, "center", "otInk", "align=center")]


def _pc(v):
    """Écriture française d'un pourcentage (Fraction ou nombre)."""
    v = Fr(v)
    s = str(v.numerator) if v.denominator == 1 else ("%.1f" % float(v)).replace(".", "{,}")
    return r"$%s\,\%%$" % s


def _nb(v):
    v = Fr(v)
    if v.denominator == 1:
        s = str(v.numerator)
    else:
        s = ("%.2f" % float(v)).rstrip("0").rstrip(".")
    return "$%s$" % s.replace(".", "{,}")


def _gens(x0, y0, n, par_ligne, col_n=0, pas=0.32, coul="otOrange!75"):
    s = []
    for i in range(n):
        r_, c_ = divmod(i, par_ligne)
        x, y = x0 + c_ * pas, y0 - r_ * pas * 1.15
        c = coul if i < col_n else "otSky"
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.45pt] (%s,%s) circle (.075);" % (c, f(x), f(y + .09)))
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.45pt] (%s,%s) -- (%s,%s) arc (0:180:.11) -- cycle;" % (c, f(x - .11), f(y - .13), f(x + .11), f(y - .13)))
    return s


def _parts(W, n, couleurs, y=0.0):
    return barre(0, y, W, H, n, couleurs)


# ====================================================================== COURS
def cours_ligne_case():
    s = [grille100(0, 0, 0)]
    c = 0.3
    s.append(r"\fill[%s] (0,%s) rectangle (%s,%s);" % (VERT, f(9 * c), f(10 * c), f(10 * c)))
    s.append(r"\fill[otOrange!70] (0,%s) rectangle (%s,%s);" % (f(5 * c), f(c), f(6 * c)))
    s.append(grille100(0, 0, 0).replace("fill=white", "fill=none"))
    s.append(_n(3.2, 9.5 * c, r"une ligne : $10$ cases, $10\,\%$", "west", VERTF))
    s.append(_n(3.2, 5.5 * c, r"une case : $1\,\%$", "west", ORF))
    TRX["cours_ligne_case"] = (Fr(10, 100), Fr(1, 100))
    return tikz(s)


def cours_remise():
    prix, t = 60, 30
    part = Fr(prix, 10)
    W = 7.0
    s = [_parts(W, 10, [ORL] * (t // 10) + [VL] * (10 - t // 10))]
    s.append(accolade_dessus(0, W, H, r"$%d$ € $= 100\,\%%$ : $10$ parts de $%s$ €" % (prix, _nb(part)[1:-1])))
    rem = part * (t // 10)
    s.append(accolade_dessous(0, 3 * W / 10, 0, r"remise $30\,\%%$ : $%s$ €" % _nb(rem)[1:-1], coul=ORF))
    s.append(accolade_dessous(3 * W / 10, W, 0, r"on paie $70\,\%%$ : $%s$ €" % _nb(prix - rem)[1:-1], coul=VERTF, style="accolV"))
    TRX["cours_remise"] = (rem, prix - rem)
    return tikz(s)


def cours_decomposer():
    tot = 240
    W = 7.0
    d = W / 10
    s = [_parts(W, 10, [VERT] * 3)]
    s.append(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (VL, f(3 * d), f(3.5 * d), f(H)))
    s.append(r"\draw[part] (%s,0) rectangle (%s,%s);" % (f(3 * d), f(4 * d), f(H)))
    s.append(accolade_dessus(0, W, H, r"$240$ : $10$ parts de $24$ ($10\,\%$ chacune)"))
    s.append(accolade_dessous(0, 3.5 * d, 0, r"$35\,\% = 3 \times 10\,\% + 5\,\%$ : $72 + 12 = 84$", coul=VERTF, style="accolV"))
    TRX["cours_decomposer"] = Fr(35, 100) * tot
    return tikz(s)


def cours_piege_moyenne():
    k = 0.13
    s = []
    clubs = [("club de $40$", 40, 20), ("club de $10$", 10, 9)]
    x = 0
    for i, (nom, n, filles) in enumerate(clubs):
        y = -i * 0.8
        s.append(r"\fill[%s] (0,%s) rectangle (%s,%s);" % (VERT, f(y), f(filles * k), f(y + H)))
        s.append(r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y), f(n * k), f(y + H)))
        s.append(etiquette(-.15, y + H / 2, nom))
        s.append(_n(n * k + .15, y + H / 2, r"%s filles" % _pc(Fr(filles * 100, n)), "west", VERTF))
    y = -1.6
    tot, fil = 50, 29
    s.append(r"\fill[%s] (0,%s) rectangle (%s,%s);" % (VERT, f(y), f(fil * k), f(y + H)))
    s.append(r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y), f(tot * k), f(y + H)))
    s.append(etiquette(-.15, y + H / 2, "ensemble"))
    s.append(_n(tot * k + .15, y + H / 2, r"$\dfrac{29}{50} = 58\,\%$", "west", VERTF))
    s.append(_n(0, -1.75, r"et non $70\,\%$ : le grand club compte davantage", "north west", ORF))
    TRX["cours_piege_moyenne"] = (Fr(fil * 100, tot), Fr(50 + 90, 2))
    return tikz(s)


def cours_bande_10cm():
    s = [r"\draw[otNavy,line width=.8pt] (0,0) rectangle (10,%s);" % f(H)]
    s.append(r"\fill[%s] (0,0) rectangle (3.5,%s);" % (VERT, f(H)))
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (10,%s);" % f(H))
    for c in range(11):
        s.append(r"\draw[otMuted,line width=.6pt] (%s,-0.12) -- (%s,0);" % (f(c), f(c)))
        s.append(_n(c, -0.15, r"\small $%d$" % (10 * c), "north", "otMuted"))
    s.append(_n(10.15, -0.27, r"\small $\%$", "west", "otMuted"))
    s.append(accolade_dessus(0, 3.5, H, r"$35\,\%$ : $3{,}5$ cm", coul=VERTF, style="accolV"))
    s.append(_n(0, -0.65, r"$10$ cm pour $100\,\%$ : $1$ cm pour $10\,\%$", "north west", NAVY))
    TRX["cours_bande_10cm"] = Fr(35, 10)
    return tikz(s)


for _nom in ("cours_ligne_case", "cours_remise", "cours_decomposer", "cours_piege_moyenne", "cours_bande_10cm"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
def tr3315_enonce():
    s = [grille100(0, 0, 0)]
    s.append(_n(3.3, 1.8, r"une grille de $100$ cases", "west", "otMuted"))
    s.append(_n(3.3, 1.2, r"$1$ case $= 1\,\%$ de la grille", "west", "otMuted"))
    TRX["3315_enonce"] = 100
    return tikz(s)


def tr3320_enonce():
    s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (2.6,1.4);",
         r"\filldraw[fill=otOrange!30,draw=otNavy,line width=.9pt] (-0.2,1.4) -- (1.3,2.1) -- (2.8,1.4) -- cycle;",
         r"\filldraw[fill=white,draw=otNavy,line width=.7pt] (1.05,0) rectangle (1.55,0.75);"]
    for x in (0.25, 1.85):
        s.append(r"\filldraw[fill=white,draw=otNavy,line width=.6pt] (%s,0.75) rectangle (%s,1.15);" % (f(x), f(x + 0.5)))
    s += _carte(3.3, 0.85, 3.4, 0.55, r"$600$ élèves")
    s += _carte(3.3, 0.1, 3.4, 0.55, r"$15\,\%$ viennent à pied", "white")
    TRX["3320_enonce"] = (600, 15)
    return tikz(s)


def tr3317_enonce():
    s = _gens(0, 0, 25, 5)
    s.append(_n(1.9, -0.1, r"une classe de $25$ élèves", "west", "otMuted"))
    s.append(_n(1.9, -0.6, r"$12$ font partie du club de sport", "west", "otMuted"))
    TRX["3317_enonce"] = (25, 12)
    return tikz(s)


EFF14 = [("voiture", 90), ("bus", 50), ("vélo", 30), ("à pied", 30)]


def tr3314_enonce():
    k = 0.06
    s = []
    for i, (m, v) in enumerate(EFF14):
        y = -i * 0.62
        s.append(r"\filldraw[fill=otNavy!35,draw=otNavy,line width=.6pt] (0,%s) rectangle (%s,%s);" % (f(y), f(v * k), f(y + 0.42)))
        s.append(etiquette(-.15, y + 0.21, m))
        s.append(_n(v * k + .12, y + 0.21, r"$%d$" % v, "west", NAVY))
    s.append(_n(0, -2.55, r"$200$ habitants interrogés", "north west", "otMuted"))
    TRX["3314_enonce"] = sum(v for _, v in EFF14)
    return tikz(s)


CLUBS22 = [("A", 18, 40), ("B", 14, 28), ("C", 33, 60)]


def tr3322_enonce():
    s = []
    for i, (c, r_, n) in enumerate(CLUBS22):
        s += _carte(i * 2.5, 0, 2.2, 1.4, r"club %s\\$%d$ réussites\\sur $%d$" % (c, r_, n), "otSky")
    TRX["3322_enonce"] = tuple((r_, n) for _, r_, n in CLUBS22)
    return tikz(s)


ETIQ27 = [r"veste $80$ €\\remise $30\,\%$", r"article $60$ €\\remise $15$ €", r"ballon $45$ €\\remise $20\,\%$",
          r"casque $120$ €\\vendu $90$ €"]


def tr3327_enonce():
    s = []
    for i, t in enumerate(ETIQ27):
        x, y = (i % 2) * 3.4, -(i // 2) * 1.25
        s.append(r"\filldraw[fill=otOrange!20,draw=otOrange!90!black,line width=.9pt] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;" % (
            f(x), f(y + 0.5), f(x + 0.35), f(y + 1.0), f(x + 3.0), f(y + 1.0), f(x + 3.0), f(y), f(x + 0.35), f(y)))
        s.append(r"\filldraw[fill=white,draw=otOrange!90!black,line width=.7pt] (%s,%s) circle (.07);" % (f(x + 0.3), f(y + 0.5)))
        s.append(_n(x + 1.7, y + 0.5, t, "center", "otInk", "align=center"))
    TRX["3327_enonce"] = 4
    return tikz(s)


SIT21 = [(r"terrain $600$ m²", r"jardin $35\,\%$"), (r"classe de $30$", r"demi-pension $40\,\%$"),
         (r"jus de $250$ g", r"sucre $12\,\%$"), (r"randonnée $18$ km", r"montée raide $5\,\%$")]


def tr3321_enonce():
    s = []
    for i, (a, b) in enumerate(SIT21):
        x, y = (i % 2) * 3.6, -(i // 2) * 1.2
        s += _carte(x, y, 3.3, 0.95, r"%s\\%s" % (a, b), "otSky" if i % 2 == 0 else "white")
    TRX["3321_enonce"] = 4
    return tikz(s)


BUDGET = [("logement", 35, "otNavy!25"), ("alimentation", 20, "otOrange!35"), ("transport", 15, "otGreen!30"), ("loisirs", 10, "otRed!20")]


def tr3333_enonce():
    s = []
    a = 90
    r = 1.3
    for nom, p, c in BUDGET:
        b = a - 3.6 * p
        s.append(r"\filldraw[fill=%s,draw=white,line width=1pt] (0,0) -- ++(%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;" % (c, f(a), f(r), f(a), f(b), f(r)))
        a = b
    s.append(r"\filldraw[fill=white,draw=otNavy,line width=.6pt,dash pattern=on 2pt off 1.5pt] (0,0) -- ++(%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;" % (f(a), f(r), f(a), f(90 - 360), f(r)))
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) circle (%s);" % f(r))
    for i, (nom, p, c) in enumerate(BUDGET + [("épargne", None, "white")]):
        y = 1.1 - i * 0.5
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] (1.8,%s) rectangle (2.08,%s);" % (c, f(y - 0.14), f(y + 0.14)))
        s.append(_n(2.2, y, "%s : %s" % (nom, _pc(p) if p else "$?$"), "west", "otInk"))
    s.append(_n(0, -1.5, r"budget de $2\,000$ € par mois", "north", "otMuted"))
    TRX["3333_enonce"] = (2000, sum(p for _, p, _ in BUDGET))
    return tikz(s)


def tr3323_enonce():
    s = _gens(0, 0, 20, 10, col_n=15)
    s += _gens(0, -1.0, 30, 10, col_n=18)
    s.append(etiquette(-.2, 0.0, "6e A"))
    s.append(etiquette(-.2, -1.35, "6e B"))
    s.append(_n(0, -2.15, r"en orange : les élèves qui ont lu le livre", "north west", "otMuted"))
    TRX["3323_enonce"] = ((15, 20), (18, 30))
    return tikz(s)


def tr3324_enonce():
    s = []
    for i, (nom, p, c) in enumerate((("papier", 35, "otNavy!40"), ("plastique", 20, "otOrange!55"), ("verre", 15, "otGreen!50"), ("ordures", None, "otMuted!40"))):
        x = i * 1.7
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,0) -- (%s,1.1) -- (%s,1.1) -- (%s,0) -- cycle;" % (c, f(x + 0.1), f(x), f(x + 1.2), f(x + 1.1)))
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,1.1) rectangle (%s,1.28);" % (c, f(x - 0.05), f(x + 1.25)))
        s.append(_n(x + 0.6, -0.12, nom, "north", "otInk"))
        s.append(_n(x + 0.6, -0.55, _pc(p) if p else "$?$", "north", NAVY))
    s.append(_n(7.0, 0.6, r"$400$ kg en octobre", "west", "otMuted"))
    TRX["3324_enonce"] = (400, 35 + 20 + 15)
    return tikz(s)


for _nom in ("tr3315_enonce", "tr3320_enonce", "tr3317_enonce", "tr3314_enonce", "tr3322_enonce", "tr3327_enonce",
             "tr3321_enonce", "tr3333_enonce", "tr3323_enonce", "tr3324_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3315_q3_corrige():
    a, b = Fr(2, 5), Fr(3, 20)
    s = [grille100(0, 0, int(a * 100)), grille100(3.6, 0, int(b * 100), coul=VERT)]
    s.append(_n(1.5, -0.15, r"$\dfrac{2}{5} = \dfrac{40}{100} = 40\,\%$", "north", NAVY))
    s.append(_n(5.1, -0.15, r"$\dfrac{3}{20} = \dfrac{15}{100} = 15\,\%$", "north", VERTF))
    TRX["3315_q3"] = (a * 100, b * 100)
    return tikz(s)


def tr3315_q4_corrige():
    a, b = Fr(8, 100), Fr(6, 10)
    s = [grille100(0, 0, int(a * 100)), grille100(3.6, 0, int(b * 100), coul=VERT)]
    s.append(_n(1.5, -0.15, r"$0{,}08 = \dfrac{8}{100} = 8\,\%$", "north", NAVY))
    s.append(_n(5.1, -0.15, r"$0{,}6 = \dfrac{60}{100} = 60\,\%$", "north", VERTF))
    TRX["3315_q4"] = (a * 100, b * 100)
    return tikz(s)


def tr3320_q1_corrige():
    W = 6.0
    s = [_parts(W, 10, [VERT])]
    s.append(etiquette(-.15, H / 2, r"$90$"))
    s.append(accolade_dessous(0, W / 10, 0, r"$10\,\%$ : $90 \div 10 = 9$", coul=VERTF, style="accolV"))
    s.append(_parts(W, 2, [ORL], y=-1.5))
    s.append(etiquette(-.15, -1.5 + H / 2, r"$46$"))
    s.append(accolade_dessous(0, W / 2, -1.5, r"$50\,\%$ : la moitié, $23$", coul=ORF))
    TRX["3320_q1"] = (Fr(10, 100) * 90, Fr(50, 100) * 46)
    return tikz(s)


def tr3317_q2_corrige():
    W = 7.0
    s = [_parts(W, 20, [VERT] * 9)]
    s.append(accolade_dessus(0, W, H, r"$20$ questions : chacune vaut $5\,\%$"))
    s.append(accolade_dessous(0, 9 * W / 20, 0, r"$9 \times 5 = 45\,\%$", coul=VERTF, style="accolV"))
    TRX["3317_q2"] = Fr(9, 20) * 100
    return tikz(s)


def tr3314_q2_corrige():
    W = 7.0
    s = [barre_pc(0, 45, "voiture", r"$\dfrac{90}{200} = \dfrac{45}{100}$", W=W)]
    s.append(_n(0, -0.15, r"$45\,\%$ des habitants", "north west", VERTF))
    TRX["3314_q2"] = Fr(90, 200) * 100
    return tikz(s)


def tr3314_q5_corrige():
    W = 7.0
    autres = 100 - Fr(90, 200) * 100
    s = [r"\fill[%s] (0,0) rectangle (%s,%s);" % (BLEU, f(W * 45 / 100), f(H)),
         r"\fill[%s] (%s,0) rectangle (%s,%s);" % (VL, f(W * 45 / 100), f(W), f(H)),
         r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt] (%s,-0.2) -- (%s,%s);" % (ORF, f(W / 2), f(W / 2), f(H + 0.25))]
    s.append(_n(W / 2, H + 0.3, r"moitié : $50\,\%$", "south", ORF))
    s.append(_n(W * 0.225, H / 2, r"voiture $45\,\%$", "center", NAVY))
    s.append(_n(W * 0.8, H / 2, r"autres %s" % _pc(autres), "center", VERTF))
    s.append(_n(0, -0.3, r"$55\,\% > 50\,\%$ : c'est exact", "north west", VERTF))
    TRX["3314_q5"] = autres
    return tikz(s)


def tr3322_q1_corrige():
    k = 0.1
    s = []
    for i, (c, r_, n) in enumerate(CLUBS22):
        y = -i * 0.7
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (0,%s) rectangle (%s,%s);" % (VERT if c == "C" else BLEU, f(y), f(r_ * k), f(y + 0.45)))
        s.append(etiquette(-.15, y + 0.22, "club %s" % c))
        s.append(_n(r_ * k + .12, y + 0.22, r"$%d$ réussites" % r_, "west", VERTF if c == "C" else NAVY))
    s.append(_n(0, -2.0, r"le plus de réussites : le club C (mais aussi le plus de nageurs)", "north west", "otMuted"))
    TRX["3322_q1"] = max(CLUBS22, key=lambda t: t[1])[0]
    return tikz(s)


def tr3322_q3_corrige():
    W = 6.0
    s = []
    res = []
    for i, (c, r_, n) in enumerate(CLUBS22[1:]):
        p = Fr(r_, n) * 100
        res.append(p)
        s.append(barre_pc(-i * 0.8, float(p), "club %s" % c, r"$\dfrac{%d}{%d} = %s$" % (r_, n, _pc(p)[1:-1]), W=W))
    TRX["3322_q3"] = tuple(res)
    return tikz(s)


def tr3327_q1_corrige():
    prix = 80
    W = 7.0
    part = Fr(prix, 10)
    s = [_parts(W, 10, [ORL] * 3 + [VL] * 7)]
    s.append(accolade_dessus(0, W, H, r"$80$ € : $10$ parts de $8$ €"))
    s.append(accolade_dessous(0, 3 * W / 10, 0, r"remise : $24$ €", coul=ORF))
    s.append(accolade_dessous(3 * W / 10, W, 0, r"on paie $56$ €", coul=VERTF, style="accolV"))
    TRX["3327_q1"] = (part * 3, prix - part * 3)
    return tikz(s)


def tr3327_q2_corrige():
    W = 7.0
    s = [_parts(W, 4, [ORL] + [VL] * 3)]
    s.append(accolade_dessus(0, W, H, r"$60$ € : $4$ quarts de $15$ €"))
    s.append(accolade_dessous(0, W / 4, 0, r"$15$ € : un quart, $25\,\%$", coul=ORF))
    TRX["3327_q2"] = Fr(15, 60) * 100
    return tikz(s)


def tr3321_q1_corrige():
    W = 7.0
    d = W / 10
    s = [_parts(W, 10, [VERT] * 3)]
    s.append(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (VL, f(3 * d), f(3.5 * d), f(H)))
    s.append(r"\draw[part] (%s,0) rectangle (%s,%s);" % (f(3 * d), f(4 * d), f(H)))
    s.append(accolade_dessus(0, W, H, r"$600$ m² : $10$ parts de $60$ m²"))
    s.append(accolade_dessous(0, 3.5 * d, 0, r"$35\,\%$ : $180 + 30 = 210$ m²", coul=VERTF, style="accolV"))
    TRX["3321_q1"] = Fr(35, 100) * 600
    return tikz(s)


def tr3321_q2_corrige():
    n = int(Fr(40, 100) * 30)
    s = _gens(0, 0, 30, 10, col_n=n)
    s.append(_n(0, -1.5, r"$10\,\%%$ de $30$ : $3$ élèves ; $40\,\%%$ : $4 \times 3 = %d$" % n, "north west", VERTF))
    TRX["3321_q2"] = n
    return tikz(s)


def tr3333_q1_corrige():
    W = 8.0
    s = []
    x = 0
    for nom, p, c in BUDGET:
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (c, f(x), f(x + W * p / 100), f(H)))
        s.append(_n(x + W * p / 200, H / 2, r"\small $%d$" % p, "center", "otInk"))
        x += W * p / 100
    ep = 100 - sum(p for _, p, _ in BUDGET)
    s.append(r"\filldraw[fill=white,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (f(x), f(W), f(H)))
    s.append(_n(x + (W - x) / 2, H / 2, r"\small $%d$" % ep, "center", VERTF))
    s.append(accolade_dessus(x, W, H, "épargne", coul=VERTF, style="accolV"))
    s.append(_n(0, -0.15, r"$35 + 20 + 15 + 10 = 80$ ; $100 - 80 = %d\,\%%$" % ep, "north west", VERTF))
    TRX["3333_q1"] = ep
    return tikz(s)


def tr3333_q5_corrige():
    k = 0.012
    loisirs = Fr(10, 100) * 2000
    tele = 400 - Fr(15, 100) * 400
    s = []
    for i, (nom, v, c) in enumerate(((r"loisirs, $1$ mois", loisirs, BLEU), (r"loisirs, $2$ mois", 2 * loisirs, VERT))):
        y = -i * 0.75
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (0,%s) rectangle (%s,%s);" % (c, f(y), f(float(v) * k), f(y + 0.45)))
        s.append(etiquette(-.15, y + 0.22, nom))
        s.append(_n(float(v) * k + .12, y + 0.22, r"$%d$ €" % v, "west", NAVY))
    s.append(r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt] (%s,-0.95) -- (%s,0.75);" % (ORF, f(float(tele) * k), f(float(tele) * k)))
    s.append(_n(float(tele) * k, 0.8, r"téléviseur : $%d$ €" % tele, "south", ORF))
    s.append(_n(0, -1.1, r"$200 < 340 < 400$ : deux mois suffisent", "north west", VERTF))
    TRX["3333_q5"] = (loisirs, tele, loisirs < tele <= 2 * loisirs)
    return tikz(s)


def tr3323_q1_corrige():
    W = 6.0
    s = []
    res = []
    for i, (c, a, n) in enumerate((("6e A", 15, 20), ("6e B", 18, 30))):
        p = Fr(a, n) * 100
        res.append(p)
        s.append(barre_pc(-i * 0.8, float(p), c, r"$\dfrac{%d}{%d} = %s$" % (a, n, _pc(p)[1:-1]), W=W))
    TRX["3323_q1"] = tuple(res)
    return tikz(s)


def tr3323_q4_corrige():
    W = 6.0
    reel = Fr(15 + 18, 20 + 30) * 100
    hugo = (Fr(75) + Fr(60)) / 2
    s = [barre_pc(0, float(reel), "réunies", r"$\dfrac{33}{50} = 66\,\%$", W=W),
         barre_pc(-0.8, float(hugo), "Hugo", r"$67{,}5\,\%$", W=W, coul=ORL)]
    s.append(_n(0, -1.0, r"les deux classes n'ont pas le même effectif", "north west", ORF))
    TRX["3323_q4"] = (reel, hugo)
    return tikz(s)


def tr3324_q2_corrige():
    W = 8.0
    tot = 400
    parts = [("papier", 35, "otNavy!22"), ("plastique", 20, "otOrange!35"), ("verre", 15, "otGreen!30"), ("ordures", 30, "otMuted!25")]
    s = []
    x = 0
    masses = []
    for nom, p, c in parts:
        m = Fr(p, 100) * tot
        masses.append(m)
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (c, f(x), f(x + W * p / 100), f(H)))
        s.append(_n(x + W * p / 200, H / 2, r"\small $%d$" % m, "center", "otInk"))
        s.append(_n(x + W * p / 200, -0.12, r"\small %s" % nom, "north", "otMuted"))
        x += W * p / 100
    s.append(accolade_dessus(0, W, H, r"$400$ kg ; $1\,\% = 4$ kg"))
    s.append(_n(0, -0.6, r"masses en kg : $140 + 80 + 60 + 120 = 400$", "north west", VERTF))
    TRX["3324_q2"] = tuple(masses)
    return tikz(s)


def tr3324_q5_corrige():
    ordures = Fr(30, 100) * 400
    W = 6.0
    s = [_parts(W, 4, [ORL] + [VL] * 3)]
    s.append(accolade_dessus(0, W, H, r"ordures d'octobre : $%d$ kg, $4$ quarts de $30$ kg" % ordures))
    s.append(accolade_dessous(0, W / 4, 0, r"$-25\,\%$ : $30$ kg", coul=ORF))
    s.append(accolade_dessous(W / 4, W, 0, r"objectif : $90$ kg", coul=VERTF, style="accolV"))
    TRX["3324_q5"] = ordures - Fr(25, 100) * ordures
    return tikz(s)


for _nom in ("tr3315_q3_corrige", "tr3315_q4_corrige", "tr3320_q1_corrige", "tr3317_q2_corrige", "tr3314_q2_corrige",
             "tr3314_q5_corrige", "tr3322_q1_corrige", "tr3322_q3_corrige", "tr3327_q1_corrige", "tr3327_q2_corrige",
             "tr3321_q1_corrige", "tr3321_q2_corrige", "tr3333_q1_corrige", "tr3333_q5_corrige", "tr3323_q1_corrige",
             "tr3323_q4_corrige", "tr3324_q2_corrige", "tr3324_q5_corrige"):
    FIGURES[_nom] = globals()[_nom]()
