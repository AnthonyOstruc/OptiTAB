# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes outils (barres,
secteurs, styles barre / barreV / barreO / moy) et mêmes DONNEES. Les grandeurs dessinées sont rangées dans TRX,
recontrôlées par verif_transition_278.py. Noms : tr<id>_enonce, tr<id>_q<k> (corrigés), cours_… (cours)."""

TRX = {}
_V = "otGreen!60"


def _rect(x1, y1, x2, y2, fill, draw="otNavy!45", lw=".35pt"):
    return r"\filldraw[fill=%s,draw=%s,line width=%s] (%s,%s) rectangle (%s,%s);" % (fill, draw, lw, f(x1), f(y1), f(x2), f(y2))


def _n(x, y, t, anc="center", coul="otInk", extra=""):
    return r"\node[txt,anchor=%s,text=%s%s] at (%s,%s) {%s};" % (anc, coul, extra, f(x), f(y), t)


def _cartes(lignes, couleurs, w=.5, h=.55, gap=.1):
    s = []
    for r, ligne in enumerate(lignes):
        for c, lettre in enumerate(ligne.split()):
            x, y = c * (w + gap), -r * (h + gap)
            s.append(r"\filldraw[fill=%s,draw=otNavy!70,line width=.5pt,rounded corners=1.5pt] (%s,%s) rectangle (%s,%s);"
                     % (couleurs[lettre], f(x), f(y - h), f(x + w), f(y)))
            s.append(_n(x + w / 2, y - h / 2, lettre))
    return s


def _legende(x, y, items, dy=.45):
    s = []
    for i, (coul, lab) in enumerate(items):
        yy = y - i * dy
        s.append(_rect(x, yy - .11, x + .22, yy + .11, coul, "otNavy!70", ".4pt"))
        s.append(_n(x + .32, yy, lab, "west"))
    return s


def _points(groupes, par_ligne=10, pas=.32, r=.11):
    s, k = [], 0
    for nb, coul in groupes:
        for _ in range(nb):
            x, y = (k % par_ligne) * pas, -(k // par_ligne) * pas
            s.append(r"\filldraw[fill=%s,draw=otNavy!70,line width=.4pt] (%s,%s) circle (%s);" % (coul, f(x), f(y), f(r)))
            k += 1
    return s


def _cases(n, groupes, w=.2, h=.4, x0=0, y0=0):
    seq = []
    for nb, c in groupes:
        seq += [c] * nb
    seq += ["white"] * (n - len(seq))
    s = [_rect(x0 + i * w, y0, x0 + (i + 1) * w, y0 + h, c) for i, c in enumerate(seq)]
    s.append(r"\draw[otNavy,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x0 + n * w), f(y0 + h)))
    return s


def _bande(parts, total, L=6.0, h=.5, y0=0):
    s, x, xs = [], 0.0, []
    for v, c in parts:
        w = L * v / total
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y0), f(x + w), f(y0 + h)))
        xs.append((x, x + w))
        x += w
    for a, b in xs[:-1]:
        s.append(r"\draw[white,line width=1.2pt] (%s,%s) -- (%s,%s);" % (f(b), f(y0), f(b), f(y0 + h)))
    s.append(r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y0), f(L), f(y0 + h)))
    return s, xs


def _surligne(dx, i, h, unite, style="barreV", larg=.3):
    x = (i + .7) * dx
    return r"\draw[%s] (%s,0) rectangle (%s,%s);" % (style, f(x - larg), f(x + larg), f(h * unite))


def _baton_vert(dx, i, h, unite):
    x = (i + .7) * dx
    return r"\draw[baton,otGreenDark,line width=2.6pt,line cap=butt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(h * unite))


def _milieu(x, h, texte):
    return [r"\draw[otNavy,line width=1pt,dash pattern=on 3pt off 2pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(h + .15)),
            _n(x, h + .18, texte, "south", "otNavy")]


# ============================================================== COURS
def cours_trompeur():
    s = barres(["A", "B"], [48, 52], 52, 1, unite=.3, dx=1.1, larg=.3, y0=46, lab_pas=2, style="barreO",
               valeurs=True, couleur_val="otInk")
    s.append(_n(1.2, -.55, r"axe à partir de $46$ :\\B paraît $3$ fois plus haut", "north", "otOrange!85!black",
                ",align=center"))
    d = barres(["A", "B"], [48, 52], 60, 10, unite=.03, dx=1.1, larg=.3, lab_pas=20, style="barreV",
               valeurs=True, couleur_val="otInk")
    s += [r"\begin{scope}[xshift=4.7cm]"] + d + [_n(1.2, -.55, r"axe à partir de $0$ :\\hauteurs presque égales",
                                                    "north", "otGreenDark", ",align=center"), r"\end{scope}"]
    TRX["cours_trompeur"] = ((52 - 46) / (48 - 46), 52 / 48)
    return figure(s)


FIGURES["cours_trompeur"] = cours_trompeur()

# ============================================================== ÉNONCÉS
_C3062 = {"F": "otRed!25", "P": "otGreen!35", "B": "otNavy!18", "O": "otOrange!45"}


def tr3062_enonce():
    s = _cartes(DONNEES["3062_brut"], _C3062)
    s += _legende(4.0, -.3, [(_C3062[k], n) for k, n in (("F", "F : fraise"), ("P", "P : pomme"), ("B", "B : banane"),
                                                          ("O", "O : orange"))])
    TRX["3062_enonce"] = sum(len(l.split()) for l in DONNEES["3062_brut"])
    return figure(s)


def tr3071_enonce():
    AC_ = DONNEES["3071"]
    s = _points([(e, COULEURS[i]) for i, (_, e) in enumerate(AC_)])
    s += _legende(3.35, 0, [(COULEURS[i], n) for i, (n, _) in enumerate(AC_)], dy=.32)
    s.append(_n(1.44, -1.2, r"$1$ point $=$ $1$ élève", "north", "otMuted"))
    TRX["3071_enonce"] = sum(e for _, e in AC_)
    return figure(s)


def tr3073_enonce():
    TR_ = DONNEES["3073"]
    s = _points([(e, COULEURS[i]) for i, (_, e) in enumerate(TR_)])
    s += _legende(3.35, -.1, [(COULEURS[i], n) for i, (n, _) in enumerate(TR_)], dy=.4)
    s.append(_n(1.44, -1.2, r"$1$ point $=$ $1$ élève", "north", "otMuted"))
    TRX["3073_enonce"] = sum(e for _, e in TR_)
    return figure(s)


def tr3072_enonce():
    NY_ = DONNEES["3072"][0]
    s = barres(["C%d" % (i + 1) for i in range(5)], NY_, 20, 1, unite=.11, dx=.78, larg=.24, valeurs=True,
               couleur_val="otInk", lab_pas=5, titre_y="notes de Yanis (sur 20)")
    TRX["3072_enonce"] = list(NY_)
    return figure(s)


_C3064 = {"P": "otNavy!20", "Z": "otGreen!35", "M": "otOrange!45", "C": "otRed!25"}


def tr3064_enonce():
    s = _cartes(DONNEES["3064_brut"], _C3064)
    s += _legende(4.0, -.4, [(_C3064[k], n) for k, n in (("P", "P : parc"), ("Z", "Z : zoo"), ("M", "M : musée"),
                                                          ("C", "C : cinéma"))])
    TRX["3064_enonce"] = sum(len(l.split()) for l in DONNEES["3064_brut"])
    return figure(s)


FIGURES["tr3062_enonce"] = tr3062_enonce()
FIGURES["tr3071_enonce"] = tr3071_enonce()
FIGURES["tr3073_enonce"] = tr3073_enonce()
FIGURES["tr3072_enonce"] = tr3072_enonce()
FIGURES["tr3064_enonce"] = tr3064_enonce()


# ============================================================== 3062
def tr3062_q3():
    noms = [n for n, _ in DONNEES["3062"]]
    eff = [e for _, e in DONNEES["3062"]]
    s = barres(noms, eff, 10, 1, unite=.22, dx=1.55, larg=.3, valeurs=True, couleur_val="otInk", lab_pas=2,
               titre_y="effectif")
    s.append(_surligne(1.55, 0, eff[0], .22))
    s.append(_n(3.2, -.62, r"$24 - 9 = 15$ élèves n'ont pas choisi la fraise", "north", "otGreenDark"))
    TRX["3062_q3"] = (max(eff), sum(eff) - max(eff))
    return figure(s)


def tr3062_q4():
    w, h = .26, .45
    s = _cases(24, [(9, _V)], w, h)
    for k in (8, 16):
        s.append(r"\draw[otNavy,line width=1.3pt] (%s,-.12) -- (%s,%s);" % (f(k * w), f(k * w), f(h + .12)))
    for t in range(3):
        s.append(_n((t * 8 + 4) * w, h + .16, r"un tiers : $8$", "south", "otNavy"))
    s.append(_n(4.5 * w, -.1, r"fraise : $9$", "north", "otGreenDark"))
    s.append(_n(12 * w, -.62, r"$24 \div 3 = 8$ et $9 > 8$ : plus d'un tiers", "north", "otGreenDark"))
    TRX["3062_q4"] = (24 / 3, 9 > 24 / 3)
    return figure(s)


FIGURES["tr3062_q3"] = tr3062_q3()
FIGURES["tr3062_q4"] = tr3062_q4()


# ============================================================== 3071
def tr3071_q4():
    AC_ = dict(DONNEES["3071"])
    w, h = .15, .4
    s = _cases(40, [(AC_["Sport"], COULEURS[0])], w, h, y0=1.0)
    s.append(_n(0, 1.0 + h + .06, r"sport : $14$", "south west", "otNavy"))
    s += _cases(40, [(AC_["Musique"], COULEURS[1]), (AC_["Lecture"], COULEURS[2])], w, h, y0=0)
    s.append(_n(0, h + .06, r"musique $+$ lecture : $6 + 8 = 14$", "south west", "otNavy"))
    s.append(_n(3.0, -.12, r"même effectif, même fréquence : $\dfrac{14}{40} = 35\,\%$", "north", "otGreenDark"))
    TRX["3071_q4"] = (AC_["Musique"] + AC_["Lecture"], AC_["Sport"], 14 * 100 / 40)
    return figure(s)


def tr3071_q5():
    L, h = 5.0, .45
    s, _ = _bande([(35, COULEURS[0]), (65, "otSky")], 100, L, h, y0=1.15)
    s.append(_n(0, 1.15 + h + .06, r"groupe de $40$ élèves : $14$ sportifs", "south west", "otNavy"))
    s.append(_n(L + .1, 1.15 + h / 2, r"$35\,\%$", "west", "otNavy"))
    b, _ = _bande([(40, _V), (60, "otSky")], 100, L, h, y0=0)
    s += b
    s.append(_n(0, h + .06, r"5e C, $25$ élèves : $10$ sportifs", "south west", "otGreenDark"))
    s.append(_n(L + .1, h / 2, r"$40\,\%$", "west", "otGreenDark"))
    s.append(_n(L / 2, -.12, r"$25 \times 40 \div 100 = 10$ ; on compare $40\,\% > 35\,\%$", "north", "otGreenDark"))
    TRX["3071_q5"] = (25 * 40 / 100, 14 * 100 / 40, 40 > 35)
    return figure(s)


FIGURES["tr3071_q4"] = tr3071_q4()
FIGURES["tr3071_q5"] = tr3071_q5()


# ============================================================== 3066
def tr3066_q2():
    J, E = DONNEES["3066"]
    s = barres(J, E, 21, 3, unite=.17, dx=1.3, larg=.34, valeurs=True, couleur_val="otInk",
               titre_y="nombre de livres empruntés")
    s.append(_surligne(1.3, E.index(max(E)), max(E), .17, "barreV", .34))
    s.append(_surligne(1.3, E.index(min(E)), min(E), .17, "barreO", .34))
    s.append(_n(3.4, -.6, r"le plus : mardi ; le moins : vendredi\\$18 - 6 = 12$ livres", "north", "otGreenDark",
                ",align=center"))
    TRX["3066_q2"] = (J[E.index(max(E))], J[E.index(min(E))], max(E) - min(E))
    return figure(s)


def tr3066_q5():
    J, E = DONNEES["3066"]
    w, h = .1, .45
    s = _cases(sum(E), [(E[0], COULEURS[0]), (E[1], _V)], w, h)
    s += _milieu(sum(E) / 2 * w, h, r"moitié : $30$")
    s.append(_n(E[0] / 2 * w, h + .06, r"lundi : $12$", "south", "otNavy"))
    s.append(_n((E[0] + E[1] / 2) * w, -.1, r"mardi : $18$", "north", "otGreenDark"))
    s.append(_n(3.0, -.62, r"$12 + 18 = 30$ : exactement la moitié, pas plus", "north", "otGreenDark"))
    TRX["3066_q5"] = (E[0] + E[1], sum(E) / 2)
    return figure(s)


FIGURES["tr3066_q2"] = tr3066_q2()
FIGURES["tr3066_q5"] = tr3066_q5()


# ============================================================== 3063
def _batons3063(sel, texte):
    V, E = DONNEES["3063"]
    s = barres([str(v) for v in V], E, 11, 1, unite=.25, dx=1.1, valeurs=True, couleur_val="otInk", lab_pas=2,
               batons=True, titre_x="nombre d'animaux", titre_y="nombre d'élèves")
    s += [_baton_vert(1.1, i, E[i], .25) for i in sel]
    s.append(_n(2.86, -1.0, texte, "north", "otGreenDark"))
    return figure(s), sum(E[i] for i in sel)


FIGURES["tr3063_q3"], _n3 = _batons3063([2, 3, 4], r"$5 + 2 + 1 = 8$ élèves : $\dfrac{8}{25} = 32\,\%$")
FIGURES["tr3063_q5"], _n5 = _batons3063([0, 1], r"$7 + 10 = 17$ élèves : $\dfrac{17}{25} = 68\,\%$, plus de la moitié")
TRX["3063_q3"] = (_n3, _n3 * 100 / 25)
TRX["3063_q5"] = (_n5, _n5 * 100 / 25)


# ============================================================== 3073
def tr3073_q4():
    TR_ = DONNEES["3073"]
    tot = sum(e for _, e in TR_)
    s = secteurs([(n, e * 360 / tot, r"%d°" % (e * 360 // tot)) for n, e in TR_], vert=True)
    s.append(r"\draw[white,line width=1.2pt] (.32,0) -- (.32,.32) -- (0,.32);")
    s.append(_n(0, -2.7, r"à pied : $10$ élèves sur $40$\\$360^\circ \div 4 = 90^\circ$ : un quart du disque", "north",
                "otGreenDark", ",align=center"))
    TRX["3073_q4"] = (TR_[0][1] * 360 / tot, 360 / 4)
    return figure(s)


FIGURES["tr3073_q4"] = tr3073_q4()


# ============================================================== 3072
def tr3072_q3():
    NY_, NI_ = DONNEES["3072"]
    u = .55
    X = lambda v: (v - 8) * u
    s = [r"\draw[axeS] (%s,0) -- (%s,0);" % (f(X(7.6)), f(X(16.4)))]
    for v in range(8, 17):
        s.append(r"\draw[axeS] (%s,-.06) -- (%s,.06);" % (f(X(v)), f(X(v))))
        s.append(r"\node[petit,anchor=north] at (%s,-.1) {%d};" % (f(X(v)), v))
    vus = {}
    for v in NI_:
        k = vus.get(v, 0)
        vus[v] = k + 1
        s.append(r"\filldraw[fill=otOrange!70,draw=otOrange!80!black,line width=.4pt] (%s,%s) circle (.09);"
                 % (f(X(v)), f(.45 + .2 * k)))
    for v in NY_:
        s.append(r"\filldraw[fill=otNavy!55,draw=otNavy,line width=.4pt] (%s,1.95) circle (.09);" % f(X(v)))
    s.append(r"\draw[moy] (%s,0) -- (%s,2.3);" % (f(X(12)), f(X(12))))
    s.append(_n(X(12), 2.35, r"moyenne : $12$ pour les deux", "south", "otGreenDark"))
    fl = r"\draw[otGreenDark,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (%s,%s) -- (%s,%s);"
    s.append(fl % (f(X(min(NY_))), "1.6", f(X(max(NY_))), "1.6"))
    s.append(_n(X(max(NY_)) + .12, 1.6, r"écart : $15 - 9 = 6$", "west", "otGreenDark"))
    s.append(fl % (f(X(min(NI_))), "1.1", f(X(max(NI_))), "1.1"))
    s.append(_n(X(max(NI_)) + .12, 1.1, r"écart : $13 - 11 = 2$", "west", "otGreenDark"))
    s.append(_n(-.15, 1.95, "Yanis", "east", "otNavy"))
    s.append(_n(-.15, .55, "Inès", "east", "otOrange!85!black"))
    TRX["3072_q3"] = (sum(NY_) / 5, sum(NI_) / 5, max(NY_) - min(NY_), max(NI_) - min(NI_))
    return figure(s)


def tr3072_q4():
    s, xs = _bande([(60, COULEURS[0]), (18, _V)], 78, 6.0, .5)
    s.append(_n(sum(xs[0]) / 2, .56, r"$5$ notes : $60$ points", "south", "otNavy"))
    s.append(_n(sum(xs[1]) / 2, .56, r"6e note : $18$", "south", "otGreenDark"))
    s.append(r"\draw[otGreenDark,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-.22) -- (6,-.22);")
    s.append(_n(3.0, -.3, r"$13 \times 6 = 78$ points ; $78 - 60 = 18$", "north", "otGreenDark"))
    TRX["3072_q4"] = (13 * 6, 13 * 6 - sum(DONNEES["3072"][0]))
    return figure(s)


FIGURES["tr3072_q3"] = tr3072_q3()
FIGURES["tr3072_q4"] = tr3072_q4()


# ============================================================== 3075
def tr3075_q2():
    M, E = DONNEES["3075"]
    hausses = [E[i + 1] - E[i] for i in range(5)]
    s = barres(M[1:], hausses, 1000, 200, unite=.0022, dx=1.0, larg=.28, valeurs=True, couleur_val="otInk",
               lab_pas=200, titre_y="hausse par rapport au mois d'avant")
    s.append(_surligne(1.0, hausses.index(max(hausses)), max(hausses), .0022, "barreV", .28))
    s.append(_n(2.6, -.6, r"plus forte hausse, de mai à juin : $2\,800 - 2\,000 = 800$", "north", "otGreenDark"))
    TRX["3075_q2"] = (hausses, M[1 + hausses.index(max(hausses))])
    return figure(s)


def tr3075_q5():
    M, E = DONNEES["3075"]
    s = barres(["janvier", r"$3 \times$ janvier", "juin"], [E[0], 3 * E[0], E[5]], 3000, 500, unite=.0007, dx=1.6,
               larg=.36, valeurs=True, couleur_val="otInk", lab_pas=1000, titre_y="entrées")
    s.append(_surligne(1.6, 2, E[5], .0007, "barreV", .36))
    s.append(_n(2.7, -.62, r"$2\,800 > 2\,400$ : oui, $2\,800 \div 800 = 3{,}5$ fois plus", "north", "otGreenDark"))
    TRX["3075_q5"] = (3 * E[0], E[5] / E[0])
    return figure(s)


FIGURES["tr3075_q2"] = tr3075_q2()
FIGURES["tr3075_q5"] = tr3075_q5()


# ============================================================== 3065
def tr3065_q4():
    J, V = DONNEES["3065"]
    u, dx = .07, 1.0
    s = barres(J, V, 40, 5, unite=u, dx=dx, larg=.3, lab_pas=10, titre_y="ventes")
    m = sum(V) / len(V)
    sel = [i for i, v in enumerate(V) if v > m]
    s += [_surligne(dx, i, V[i], u) for i in sel]
    W = (len(J) + .2) * dx
    s.append(r"\draw[moy] (0,%s) -- (%s,%s);" % (f(m * u), f(W), f(m * u)))
    s.append(_n(W + .1, m * u, r"moyenne : $24$", "west", "otGreenDark"))
    s.append(_n(2.6, -.6, r"$120 \div 5 = 24$ : jeudi et vendredi dépassent", "north", "otGreenDark"))
    TRX["3065_q4"] = (m, [J[i] for i in sel])
    return figure(s)


FIGURES["tr3065_q4"] = tr3065_q4()


# ============================================================== 3064
def tr3064_q2():
    P = dict(DONNEES["3064"])["Parc"]
    tot = sum(e for _, e in DONNEES["3064"])
    w, h = .2, .45
    s = _cases(tot, [(P, _V)], w, h)
    s += _milieu(tot / 2 * w, h, r"moitié : $15$")
    s.append(_n(P / 2 * w, -.1, r"parc : $12$", "north", "otGreenDark"))
    s.append(_n(3.0, -.62, r"$12 < 15$ : pas de majorité", "north", "otGreenDark"))
    TRX["3064_q2"] = (P, tot / 2, P > tot / 2)
    return figure(s)


FIGURES["tr3064_q2"] = tr3064_q2()


# ============================================================== 3082
def tr3082_q4():
    J, R_ = DONNEES["3082"]
    tot = sum(R_)
    coul = ["otNavy!25", "otNavy!40", "otNavy!25", _V]
    s, xs = _bande([(v, c) for v, c in zip(R_, coul)], tot, 6.0, .5)
    for (a, b), j, v in zip(xs, J, R_):
        c = "otGreenDark" if j == "Vendredi" else "otNavy"
        s.append(_n((a + b) / 2, .56, r"%s\\$%d$" % (j.lower(), v), "south", c, ",align=center"))
    s.append(_n(3.0, -.12, r"$\dfrac{330}{1\,200} = 0{,}275 = 27{,}5\,\%$", "north", "otGreenDark"))
    TRX["3082_q4"] = (tot, R_[-1] * 100 / tot)
    return figure(s)


FIGURES["tr3082_q4"] = tr3082_q4()
