# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, barre(),
barres_groupe(), accolade(), balance(), allumettes(), tables(), fleches(), INC, CON, DONNEES du chapitre).
Les quantités dessinées sont recalculées depuis les données et recontrôlées dans verif_transition_151.py (TRX).
Coordonnées en cm (k = 1)."""
TRX = {}
_R = "otRed!85!black"
ROUGE_P, BLEU_P = "otRed!75", "otNavy!70"


def _t(F, x, y, txt, anc="center", coul="otInk", style="lab"):
    F.texte((x, y), txt, anc, style, coul, reel=False)


def _carte(F, x, y, w, h, txt, fond="otSky", bord="otNavy", coul="otInk"):
    F.add(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
          % (fond, bord, f(x), f(y), f(x + w), f(y + h)))
    F.texte((x + w / 2, y + h / 2), txt, "center", "txt,align=center", coul, reel=False)


def _tirets(F, x, y, w, h, coul=_R):
    F.add(r"\draw[%s,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) rectangle (%s,%s);" % (coul, f(x), f(y), f(x + w), f(y + h)))


def _fleche2(F, x0, y0, x1, y1, coul):
    F.add(r"\draw[%s,line width=.9pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (%s,%s) -- (%s,%s);"
          % (coul, f(x0), f(y0), f(x1), f(y1)))


def _pt(F, x, y, col, r=0.09):
    F.add(r"\fill[%s] (%s,%s) circle (%s);" % (col, f(x), f(y), f(r)))


def _ligne(F, y, nom, parts, k=1.0, coul_nom="otNavy"):
    _t(F, -0.15, y + 0.3, nom, "east", coul_nom, "txt")
    return barres_groupe(F, y, [(w * k, t, c) for w, t, c in parts])


def _boite(F, x, y, w=1.1, h=0.75, txt=None):
    F.add(r"\filldraw[fill=otOrange!20,draw=otOrange!90!black,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + w), f(y + h)))
    F.add(r"\draw[otOrange!90!black,line width=.9pt] (%s,%s) -- (%s,%s);" % (f(x - 0.05), f(y + h + 0.08), f(x + w + 0.05), f(y + h + 0.08)))
    if txt:
        _t(F, x + w / 2, y + h / 2, txt, "center", "otInk")


def _perles(F, couleurs, x0=0.0, y=0.0, pas=0.42, r=0.15, cercle=None):
    for i, c in enumerate(couleurs):
        x = x0 + i * pas
        if cercle is not None and i == cercle:
            F.add(r"\draw[otGreenDark,line width=1.4pt] (%s,%s) circle (%s);" % (f(x), f(y), f(r + 0.09)))
        F.add(r"\fill[%s] (%s,%s) circle (%s);" % (ROUGE_P if c == "rouge" else BLEU_P, f(x), f(y), f(r)))


# ====================================================================== COURS
def cours_fois_plus():
    F = Fig(1.0)
    u = 1.0
    fin = _ligne(F, 0, "Tom", [(u, "part", INC)] * 4)
    _ligne(F, -0.85, "Zoé", [(u, "part", INC)])
    accolade(F, 0, fin, 0.7, r"$4$ parts")
    parts = 4 + 1
    _t(F, 0, -1.05, r"$%d$ parts $= 35$ billes ; $1$ part $= 35 \div %d = %d$" % (parts, parts, 35 // parts), "north west", VE, "txt")
    TRX["cours_fois_plus"] = (parts, 35 // parts)
    return F.code()


def cours_de_ou_fois():
    F = Fig(1.0)
    u = 1.0
    _t(F, -1.2, 0.9, r"Tom a $4$ billes \textbf{de plus} que Zoé", "south west", OR, "txt")
    _ligne(F, 0, "Zoé", [(u, "Zoé", INC)])
    _ligne(F, -0.75, "Tom", [(u, "Zoé", INC), (0.45, r"\small $4$", CON)])
    _t(F, -1.2, -1.55, r"Tom a $4$ fois \textbf{plus} de billes que Zoé", "north west", VE, "txt")
    _ligne(F, -2.65, "Zoé", [(u, "Zoé", INC)])
    _ligne(F, -3.4, "Tom", [(u, "Zoé", INC)] * 4)
    TRX["cours_de_ou_fois"] = (1, 4)
    return F.code()


def _icones(F, x_droite, y, sacs, kgs, aligne="droite"):
    larg = sacs * 0.5 + kgs * 0.28
    x = x_droite - larg if aligne == "droite" else x_droite
    for _ in range(sacs):
        F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + 0.42), f(y + 0.5)))
        x += 0.5
    for _ in range(kgs):
        F.add(r"\filldraw[fill=otOrange!30,draw=otOrange!90!black,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + 0.22), f(y + 0.22)))
        x += 0.28


def cours_balance_etapes():
    F = Fig(1.0)
    etapes = [((3, 1), (1, 9), ""), ((2, 1), (0, 9), r"$-1$ sac"), ((2, 0), (0, 8), r"$-1$ kg"), ((1, 0), (0, 4), r"$\div 2$")]
    for i, ((sg, kg), (sd, kd), op) in enumerate(etapes):
        y = -i * 0.8
        _icones(F, 2.9, y, sg, kg)
        _t(F, 3.2, y + 0.25, "$=$", "center", "otInk")
        _icones(F, 3.5, y, sd, kd, aligne="gauche")
        if op:
            _t(F, -0.2, y + 0.25, op, "east", OR, "txt")
    _t(F, -1.2, -3.0, r"un sac pèse $4$ kg", "north west", VE, "txt")
    sac = (9 - 1) // (3 - 1)
    TRX["cours_balance_etapes"] = sac
    return F.code()


def _triangles(F, n, ox, u=0.55):
    h = u * 0.866
    aretes = set()
    for k in range(n):
        j = k // 2
        if k % 2 == 0:
            a, b, c = (j * u, 0), ((j + 1) * u, 0), (j * u + u / 2, h)
        else:
            a, b, c = (j * u + u / 2, h), ((j + 1) * u + u / 2, h), ((j + 1) * u, 0)
        for p, q in ((a, b), (b, c), (c, a)):
            aretes.add(tuple(sorted((tuple(round(v, 4) for v in p), tuple(round(v, 4) for v in q)))))
    for p, q in aretes:
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = (dx * dx + dy * dy) ** 0.5
        e = 0.05 / L
        F.add(r"\draw[otOrange!90!black,line width=1.6pt] (%s,%s) -- (%s,%s);" % (
            f(ox + p[0] + e * dx), f(p[1] + e * dy), f(ox + q[0] - e * dx), f(q[1] - e * dy)))
    return len(aretes)


def cours_triangles():
    F = Fig(1.0)
    res = []
    x = 0.0
    for n in (1, 2, 3):
        res.append(_triangles(F, n, x))
        larg = (n + 1) // 2 * 0.55 + (0.275 if n % 2 == 0 else 0)
        _t(F, x + larg / 2, -0.15, r"étape $%d$ : $%d$" % (n, res[-1]), "north", "otMuted", "txt")
        x += larg + 1.4
    _t(F, 0, -0.75, r"chaque triangle de plus : $2$ allumettes", "north west", VE, "txt")
    TRX["cours_triangles"] = tuple(res)
    return F.code()


def cours_croix_regle():
    F = Fig(1.0)
    n, u = 3, 0.42
    cases = [(0, 0)] + [(dx * i, dy * i) for i in range(1, n + 1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    for a, b in cases:
        c = "otOrange!55" if (a, b) == (0, 0) else "otGreen!40"
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (
            c, f((a - 0.5) * u), f((b - 0.5) * u), f((a + 0.5) * u), f((b + 0.5) * u)))
    _t(F, (n + 1) * u, 0.3, r"étape $3$ :", "west", "otInk", "txt")
    _t(F, (n + 1) * u, -0.2, r"$1$ au centre $+ 4$ bras de $3$", "west", "otInk", "txt")
    _t(F, (n + 1) * u, -0.7, r"$1 + 4 \times 3 = %d$" % len(cases), "west", VE, "txt")
    TRX["cours_croix_regle"] = len(cases)
    return F.code()


for _nom in ("cours_fois_plus", "cours_de_ou_fois", "cours_balance_etapes", "cours_triangles", "cours_croix_regle"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
def tr3335_enonce():
    F = Fig(1.0)
    nb, iso, tot = DONNEES["E35"]
    for i in range(nb):
        _boite(F, i * 1.35, 0, txt="$?$")
    for j in range(iso):
        _pt(F, nb * 1.35 + 0.3 + j * 0.32, 0.2, "otNavy!70", 0.12)
    _t(F, 0, -0.15, r"$%d$ boîtes pleines et $%d$ billes à côté : $%d$ billes" % (nb, iso, tot), "north west", "otMuted", "txt")
    TRX["3335_enonce"] = (nb, iso, tot)
    return F.code()


def tr3336_enonce():
    F = Fig(1.0)
    for j in range(3):
        F.add(r"\filldraw[fill=white,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (
            f(0.12 * j), f(0.12 * j), f(0.12 * j + 0.55), f(0.12 * j + 0.8)))
    _t(F, 0.4, -0.15, "Léo", "north", "otNavy", "txt")
    F.add(r"\filldraw[fill=white,draw=otOrange!90!black,line width=.8pt,rounded corners=2pt] (1.3,0) rectangle (1.85,0.8);")
    _t(F, 1.575, -0.15, "Nina", "north", OR, "txt")
    _carte(F, 2.4, 0.5, 4.9, 0.5, r"Léo : $3$ fois plus que Nina")
    _carte(F, 2.4, -0.2, 4.9, 0.5, r"ensemble : $48$ cartes", "white", "otNavy")
    TRX["3336_enonce"] = DONNEES["E36"]
    return F.code()


def tr3337_enonce():
    F = Fig(1.0)
    tot, ec = DONNEES["E37"]
    _carte(F, 0, 0.7, 3.1, 0.55, r"Aigles : $?$ points", "otSky", "otNavy")
    _carte(F, 0, 0, 3.1, 0.55, r"Loups : $?$ points", "otOrange!20", "otOrange!90!black")
    _carte(F, 3.5, 0.7, 4.7, 0.55, r"ensemble : $%d$ points" % tot, "white", "otNavy")
    _carte(F, 3.5, 0, 4.7, 0.55, r"Aigles : $%d$ points de plus" % ec, "white", "otNavy")
    TRX["3337_enonce"] = (tot, ec)
    return F.code()


def tr3341_enonce():
    F = Fig(1.0)
    for i, nom in enumerate(("1er", "2e", "3e")):
        x = i * 1.5
        F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,0.7);" % (f(x), f(x + 1.1)))
        F.add(r"\draw[otNavy,line width=.8pt] (%s,0.7) -- (%s,0.3) -- (%s,0.7);" % (f(x), f(x + 0.55), f(x + 1.1)))
        _t(F, x + 0.55, -0.12, nom, "north", "otNavy", "txt")
    tot, plus = DONNEES["E41"]
    _t(F, 4.6, 0.55, r"$%d$ € à partager" % tot, "west", "otInk", "txt")
    _t(F, 4.6, 0.05, r"2e : $%d$ € de plus que le 1er" % plus, "west", "otMuted", "txt")
    _t(F, 4.6, -0.45, "3e : le double du 1er", "west", "otMuted", "txt")
    TRX["3341_enonce"] = (tot, plus, 2)
    return F.code()


def _crayons(F, x, y, n, pas=0.12, h=0.45):
    for j in range(n):
        F.add(r"\draw[otGreenDark,line width=1.4pt] (%s,%s) -- (%s,%s);" % (f(x + j * pas), f(y), f(x + j * pas), f(y + h)))
    return x + n * pas


def _paquets(F, x, y, n, w=0.55, h=0.45):
    for j in range(n):
        F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (f(x + j * (w + 0.1)), f(y), f(x + j * (w + 0.1) + w), f(y + h)))
    return x + n * (w + 0.1)


def tr3349_enonce():
    F = Fig(1.0)
    (p1, c1), (p2, c2) = DONNEES["E49"]
    _t(F, -0.15, 0.22, "Inès", "east", "otNavy", "txt")
    x = _paquets(F, 0, 0, p1)
    _crayons(F, x + 0.15, 0, c1)
    _t(F, -0.15, -0.68, "son frère", "east", "otNavy", "txt")
    x = _paquets(F, 0, -0.9, p2)
    _crayons(F, x + 0.15, -0.9, c2)
    _t(F, 0, -1.1, r"paquets identiques ; autant de crayons chacun", "north west", "otMuted", "txt")
    TRX["3349_enonce"] = (p1, c1, p2, c2)
    return F.code()


for _nom in ("tr3335_enonce", "tr3336_enonce", "tr3337_enonce", "tr3341_enonce", "tr3349_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3335_q3_corrige():
    F = Fig(1.0)
    nb, iso, tot = DONNEES["E35"]
    dans = tot - iso
    for i in range(dans):
        r_, c_ = divmod(i, 8)
        _pt(F, c_ * 0.3, -r_ * 0.3, "otNavy!70", 0.11)
    for j in range(iso):
        _pt(F, 8 * 0.3 + 0.5 + j * 0.3, -0.3, "otOrange!85", 0.11)
    _t(F, 1.05, 0.25, r"dans les boîtes : $%d$" % dans, "south", "otNavy", "txt")
    _t(F, 8 * 0.3 + 0.5 + 0.6, 0.0, r"à côté : $%d$" % iso, "south", OR, "txt")
    _t(F, -0.2, -0.85, r"$%d - %d = %d$" % (tot, iso, dans), "north west", VE, "txt")
    TRX["3335_q3"] = dans
    return F.code()


def tr3335_q4_corrige():
    F = Fig(1.0)
    nb, iso, tot = DONNEES["E35"]
    par = (tot - iso) // nb
    for i in range(nb):
        x = i * 1.6
        _boite(F, x, 0, w=1.35, h=0.75)
        for k in range(par):
            r_, c_ = divmod(k, 4)
            _pt(F, x + 0.25 + c_ * 0.28, 0.52 - r_ * 0.3, "otNavy!70", 0.09)
    _t(F, 0, -0.15, r"$%d \div %d = %d$ billes par boîte" % (tot - iso, nb, par), "north west", VE, "txt")
    TRX["3335_q4"] = par
    return F.code()


def tr3335_q5_corrige():
    F = Fig(1.0)
    nb, iso, tot = DONNEES["E35"]
    par = (tot - iso) // nb
    fin = barres_groupe(F, 0, [(1.0, "$%d$" % par, INC)] * 4 + [(0.7, "$%d$" % iso, CON)])
    accolade(F, 0, fin, 0.7, r"$4 \times %d + %d = %d$" % (par, iso, 4 * par + iso))
    _t(F, 0, -0.15, r"vérification : $3 \times %d + %d = %d$" % (par, iso, nb * par + iso), "north west", VE, "txt")
    TRX["3335_q5"] = (nb * par + iso, 4 * par + iso)
    return F.code()


def tr3336_q4_corrige():
    F = Fig(1.0)
    k, tot = DONNEES["E36"]
    part = tot // (k + 1)
    for g in range(k + 1):
        x = g * 1.75
        col = "otOrange!90!black" if g == 0 else "otNavy"
        for c in range(part):
            r_, c_ = divmod(c, 6)
            F.add(r"\filldraw[fill=white,draw=%s,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (
                col, f(x + c_ * 0.24), f(-r_ * 0.36), f(x + c_ * 0.24 + 0.18), f(-r_ * 0.36 + 0.28)))
        _t(F, x + 0.66, -0.55, "Nina" if g == 0 else "Léo", "north", col, "txt")
    _t(F, 0, -1.05, r"$4$ paquets de $%d$ : Nina $%d$, Léo $3 \times %d = %d$" % (part, part, part, k * part), "north west", VE, "txt")
    TRX["3336_q4"] = (part, k * part)
    return F.code()


def tr3336_q5_corrige():
    F = Fig(1.0)
    k, tot = DONNEES["E36"]
    part = tot // (k + 1)
    leo, nina = k * part, part
    don = (leo - nina) // 2
    s = 0.12
    _t(F, 0, 0.75, "avant", "south west", "otMuted", "txt")
    barres_groupe(F, 0, [(leo * s, r"Léo $%d$" % leo, INC)])
    barres_groupe(F, -0.7, [(nina * s, r"$%d$" % nina, CON)])
    _t(F, -0.15, 0.3, "Léo", "east", "otNavy", "txt")
    _t(F, -0.15, -0.4, "Nina", "east", OR, "txt")
    _tirets(F, (leo - don) * s, 0, don * s, 0.6, VE)
    _t(F, 0, -1.0, r"après : $%d$ chacun ; Léo donne $%d - %d = %d$" % (tot // 2, leo, tot // 2, don), "north west", VE, "txt")
    TRX["3336_q5"] = (tot // 2, don)
    return F.code()


def tr3337_q2_corrige():
    F = Fig(1.0)
    tot, ec = DONNEES["E37"]
    petit = (tot - ec) // 2
    s = 0.15
    _t(F, -0.15, 0.3, "Aigles", "east", "otNavy", "txt")
    barres_groupe(F, 0, [(petit * s, "", INC)])
    _tirets(F, petit * s, 0, ec * s, 0.6)
    _t(F, (petit + ec / 2) * s, 0.3, r"$%d$" % ec, "center", _R)
    _t(F, -0.15, -0.5, "Loups", "east", OR, "txt")
    barres_groupe(F, -0.8, [(petit * s, "", CON)])
    _t(F, 0, -1.0, r"sans l'écart : deux barres égales, $%d - %d = %d$" % (tot, ec, tot - ec), "north west", VE, "txt")
    TRX["3337_q2"] = tot - ec
    return F.code()


def tr3337_q4_corrige():
    F = Fig(1.0)
    tot, ec = DONNEES["E37"]
    petit = (tot - ec) // 2
    grand = petit + ec
    s = 0.15
    _t(F, -0.15, 0.3, "Aigles", "east", "otNavy", "txt")
    barres_groupe(F, 0, [(petit * s, r"$%d$" % petit, INC), (ec * s, r"$%d$" % ec, "otGreen!30")])
    _t(F, grand * s + 0.15, 0.3, r"$= %d$" % grand, "west", "otNavy", "txt")
    _t(F, -0.15, -0.5, "Loups", "east", OR, "txt")
    barres_groupe(F, -0.8, [(petit * s, r"$%d$" % petit, CON)])
    _t(F, 0, -1.0, r"$%d + %d = %d$ ; $%d + %d = %d$" % (petit, ec, grand, petit, grand, petit + grand), "north west", VE, "txt")
    TRX["3337_q4"] = (petit, grand)
    return F.code()


def tr3338_q3_corrige():
    F = Fig(1.0)
    (a, b), (c2, d) = DONNEES["E38"]
    balance(F, [("sac", a - c2)], [("kg", d - b)])
    _t(F, 0, -1.1, r"on a aussi retiré $%d$ kg de chaque côté" % b, "north", VE, "txt")
    TRX["3338_q3"] = d - b
    return F.code()


def tr3338_q5_corrige():
    F = Fig(1.0)
    (a, b), (c2, d) = DONNEES["E38"]
    sac = (d - b) // (a - c2)
    s = 0.45
    _t(F, -0.15, 0.3, "gauche", "east", "otNavy", "txt")
    fin_g = barres_groupe(F, 0, [(sac * s, r"$%d$" % sac, INC)] * a + [(b * s, r"$%d$" % b, CON)])
    _t(F, -0.15, -0.5, "droite", "east", "otNavy", "txt")
    fin_d = barres_groupe(F, -0.8, [(sac * s, r"$%d$" % sac, INC)] * c2 + [(d * s, r"$%d$" % d, CON)])
    _t(F, fin_g + 0.15, 0.3, r"$%d$ kg" % (a * sac + b), "west", VE, "txt")
    _t(F, fin_d + 0.15, -0.5, r"$%d$ kg" % (c2 * sac + d), "west", VE, "txt")
    TRX["3338_q5"] = (a * sac + b, c2 * sac + d)
    return F.code()


def tr3339_q4_corrige():
    F = Fig(1.0)
    n = 10
    nb = allumettes(F, n, 0, 0, u=0.45)
    _t(F, 0, -0.15, r"$%d$ verticales et $%d$ horizontales : $%d$" % (n + 1, 2 * n, nb), "north west", VE, "txt")
    TRX["3339_q4"] = (nb, 3 * 50 + 1)
    return F.code()


def tr3339_q5_corrige():
    F = Fig(1.0)
    v = [61, 61 - 1, (61 - 1) // 3]
    fleches(F, [r"$%d$" % x for x in v], [r"$-\,1$", r"$\div\,3$"], coul_ops={0: "otGreenDark", 1: "otGreenDark"}, coul_cases={2: "otGreen!20"})
    _t(F, 0, -0.15, r"$61$ allumettes donnent $%d$ carrés" % v[-1], "north west", VE, "txt")
    TRX["3339_q5"] = v[-1]
    return F.code()


def tr3340_q4_corrige():
    F = Fig(1.0)
    n = 12
    nb = tables(F, n, 0.3, 0, u=0.42)
    _t(F, 0, -0.45, r"$%d$ d'un côté, $%d$ de l'autre, $2$ aux bouts : $%d$" % (n, n, nb), "north west", VE, "txt")
    TRX["3340_q4"] = nb
    return F.code()


def tr3340_q5_corrige():
    F = Fig(1.0)
    v = [40, 40 - 2, (40 - 2) // 2]
    fleches(F, [r"$%d$" % x for x in v], [r"$-\,2$", r"$\div\,2$"], coul_ops={0: "otGreenDark", 1: "otGreenDark"}, coul_cases={2: "otGreen!20"})
    _t(F, 0, -0.15, r"$40$ chaises : $%d$ tables ; $2 \times %d + 2 = 40$" % (v[-1], v[-1]), "north west", VE, "txt")
    TRX["3340_q5"] = v[-1]
    return F.code()


def _euros(v):
    return ("%.2f" % v).replace(".", "{,}")


def tr3341_q4_corrige():
    F = Fig(1.0)
    tot, plus = DONNEES["E41"]
    p1 = (tot - plus) / 4
    parts = [("1er", p1), ("2e", p1 + plus), ("3e", 2 * p1)]
    s = 0.25
    for i, (nom, v) in enumerate(parts):
        y = -i * 0.75
        _t(F, -0.15, y + 0.27, nom, "east", "otNavy", "txt")
        barres_groupe(F, y, [(v * s, r"$%s$ €" % _euros(v), INC if i != 1 else CON)], h=0.55)
    _t(F, 0, -2.2, r"$41 \div 4 = 10{,}25$ ; $10{,}25 + 5$ ; $2 \times 10{,}25$", "north west", VE, "txt")
    TRX["3341_q4"] = tuple(round(v, 2) for _, v in parts)
    return F.code()


def tr3341_q5_corrige():
    F = Fig(1.0)
    tot, plus = DONNEES["E41"]
    p1 = (tot - plus) / 4
    s = 0.22
    _t(F, -0.15, 0.27, r"1er $+$ 2e", "east", "otNavy", "txt")
    barres_groupe(F, 0, [(p1 * s, r"$%s$" % _euros(p1), INC), ((p1 + plus) * s, r"$%s$" % _euros(p1 + plus), CON)], h=0.55)
    _t(F, -0.15, -0.48, "3e", "east", "otNavy", "txt")
    barres_groupe(F, -0.75, [(2 * p1 * s, r"$%s$" % _euros(2 * p1), "otGreen!30")], h=0.55)
    _t(F, 0, -0.95, r"$25{,}50 > 20{,}50$ : le 3e reçoit moins", "north west", VE, "txt")
    TRX["3341_q5"] = (round(2 * p1 + plus, 2), round(2 * p1, 2))
    return F.code()


def tr3349_q2_corrige():
    F = Fig(1.0)
    (p1, c1), (p2, c2) = DONNEES["E49"]
    u = 0.75
    _t(F, -0.15, 0.3, "Inès", "east", "otNavy", "txt")
    fin = barres_groupe(F, 0, [(u, "", INC)] * p1 + [(0.8, r"$%d$" % c1, CON)])
    _t(F, -0.15, -0.5, "frère", "east", "otNavy", "txt")
    barres_groupe(F, -0.8, [(u, "", INC)] * p2 + [(fin - p2 * u, r"$%d$" % c2, CON)])
    for y in (0, -0.8):
        _tirets(F, 0, y, p2 * u, 0.6)
    _t(F, 0, -1.0, r"on enlève $%d$ paquets de chaque ligne : $3$ paquets $+ %d = %d$" % (p2, c1, c2), "north west", VE, "txt")
    TRX["3349_q2"] = (p1 - p2, c2 - c1)
    return F.code()


def tr3349_q5_corrige():
    F = Fig(1.0)
    (p1, c1), (p2, c2) = DONNEES["E49"]
    paquet = (c2 - c1) // (p1 - p2)
    s = 0.17
    _t(F, -0.15, 0.3, "Inès", "east", "otNavy", "txt")
    fin1 = barres_groupe(F, 0, [(paquet * s, r"\small $%d$" % paquet, INC)] * p1 + [(c1 * s, r"\small $%d$" % c1, CON)])
    _t(F, -0.15, -0.5, "frère", "east", "otNavy", "txt")
    fin2 = barres_groupe(F, -0.8, [(paquet * s, r"\small $%d$" % paquet, INC)] * p2 + [(c2 * s, r"$%d$" % c2, CON)])
    t1, t2 = p1 * paquet + c1, p2 * paquet + c2
    _t(F, fin1 + 0.15, 0.3, r"$%d$" % t1, "west", VE, "txt")
    _t(F, fin2 + 0.15, -0.5, r"$%d$" % t2, "west", VE, "txt")
    _t(F, 0, -1.0, r"un paquet $= %d$ crayons : $%d$ crayons chacun" % (paquet, t1), "north west", VE, "txt")
    TRX["3349_q5"] = (paquet, t1, t2)
    return F.code()


def tr3354_q4_corrige():
    F = Fig(1.0)
    v = [40, 40 - 6, (40 - 6) // 2]
    fleches(F, [r"$%d$" % x for x in v], [r"$-\,6$", r"$\div\,2$"], coul_ops={0: "otGreenDark", 1: "otGreenDark"}, coul_cases={2: "otGreen!20"})
    _t(F, 0, -0.15, r"$40$ blancs : $%d$ gris ; $%d + %d + 2 = 40$" % (v[-1], v[-1] + 2, v[-1] + 2), "north west", VE, "txt")
    TRX["3354_q4"] = (2 * 20 + 6, v[-1])
    return F.code()


def tr3354_q5_corrige():
    F = Fig(1.0)
    n = 3
    blancs = 2 * n + 6
    for p in range(blancs // 2):
        x = p * 0.72
        F.add(r"\draw[otNavy!50,line width=.6pt,rounded corners=2pt] (%s,-0.2) rectangle (%s,0.2);" % (f(x), f(x + 0.6)))
        _pt(F, x + 0.17, 0, "otNavy!70", 0.1)
        _pt(F, x + 0.43, 0, "otNavy!70", 0.1)
    _t(F, blancs // 2 * 0.72 + 0.1, 0, r"$%d$ : que des paires" % blancs, "west", "otNavy", "txt")
    for p in range(3):
        x = p * 0.72
        F.add(r"\draw[otNavy!50,line width=.6pt,rounded corners=2pt] (%s,-0.95) rectangle (%s,-0.55);" % (f(x), f(x + 0.6)))
        _pt(F, x + 0.17, -0.75, "otNavy!70", 0.1)
        _pt(F, x + 0.43, -0.75, "otNavy!70", 0.1)
    _t(F, 3 * 0.72 + 0.2, -0.75, r"$\ldots$", "west", "otInk")
    _pt(F, 3 * 0.72 + 0.9, -0.75, _R, 0.1)
    _t(F, 3 * 0.72 + 1.15, -0.75, r"$51$ : $25$ paires et $1$ seul", "west", _R, "txt")
    _t(F, 0, -1.2, r"$2 \times n + 6$ est toujours pair ; $51$ est impair", "north west", VE, "txt")
    TRX["3354_q5"] = (blancs % 2 == 0, 51 % 2 == 1)
    return F.code()


COL51 = ["rouge", "rouge", "bleu", "bleu", "bleu"]


def tr3351_q1_corrige():
    F = Fig(1.0)
    rang = 12
    pas, gap = 0.42, 0.3
    xs = [i * pas + (i // 5) * gap for i in range(rang)]
    for i, x in enumerate(xs):
        c = COL51[i % 5]
        if i == rang - 1:
            F.add(r"\draw[otGreenDark,line width=1.4pt] (%s,0) circle (0.24);" % f(x))
        F.add(r"\fill[%s] (%s,0) circle (0.15);" % (ROUGE_P if c == "rouge" else BLEU_P, f(x)))
    for g in range((rang + 4) // 5):
        a, b = 5 * g, min(5 * g + 4, rang - 1)
        F.add(r"\draw[otMuted,line width=.7pt,rounded corners=3pt] (%s,-0.34) rectangle (%s,0.34);" % (f(xs[a] - 0.3), f(xs[b] + 0.3)))
    _t(F, xs[-1], -0.42, r"$12$e", "north", VE, "txt")
    _t(F, -0.24, -0.95, r"$12 = 5 \times 2 + 2$ : 2e perle du groupe, rouge", "north west", VE, "txt")
    TRX["3351_q1"] = (rang % 5, COL51[(rang - 1) % 5])
    return F.code()


def tr3351_q5_corrige():
    F = Fig(1.0)
    pas = 0.42
    for g in range(3):
        x0 = g * 2.4
        _perles(F, COL51, x0=x0, pas=pas)
        F.add(r"\draw[otMuted,line width=.7pt,rounded corners=3pt] (%s,-0.3) rectangle (%s,0.3);" % (f(x0 - 0.24), f(x0 + 4 * pas + 0.24)))
        _t(F, x0 + 2 * pas, -0.42, r"$+1$ bleue", "north", VE, "txt")
    _t(F, 3 * 2.4 - 0.2, 0, r"$\ldots$", "west", "otInk")
    groupes = 18 // (3 - 2)
    _t(F, -0.24, -1.0, r"écart $18$ : $%d$ groupes, soit $%d$ perles" % (groupes, 5 * groupes), "north west", VE, "txt")
    TRX["3351_q5"] = (groupes, 5 * groupes, 3 * groupes - 2 * groupes)
    return F.code()


for _nom in ("tr3335_q3_corrige", "tr3335_q4_corrige", "tr3335_q5_corrige", "tr3336_q4_corrige", "tr3336_q5_corrige",
             "tr3337_q2_corrige", "tr3337_q4_corrige", "tr3338_q3_corrige", "tr3338_q5_corrige", "tr3339_q4_corrige",
             "tr3339_q5_corrige", "tr3340_q4_corrige", "tr3340_q5_corrige", "tr3341_q4_corrige", "tr3341_q5_corrige",
             "tr3349_q2_corrige", "tr3349_q5_corrige", "tr3354_q4_corrige", "tr3354_q5_corrige", "tr3351_q1_corrige",
             "tr3351_q5_corrige"):
    FIGURES[_nom] = globals()[_nom]()
