# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : carre_quadrille(),
empilement(), chaine(), cote_h()). Valeurs recalculées ici ; TRX est relu par verif_transition_267.py.
Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""

TRX = {}
ORF = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def rect_quadrille(x, y, nx, ny, u, fond="otSky", bord="otNavy"):
    L = [r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + nx * u), f(y + ny * u))]
    for k in range(1, nx):
        L.append(r"\draw[otNavy!35,line width=.4pt] (%s,%s) -- (%s,%s);" % (f(x + k * u), f(y), f(x + k * u), f(y + ny * u)))
    for k in range(1, ny):
        L.append(r"\draw[otNavy!35,line width=.4pt] (%s,%s) -- (%s,%s);" % (f(x), f(y + k * u), f(x + nx * u), f(y + k * u)))
    L.append(r"\draw[%s,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (bord, f(x), f(y), f(x + nx * u), f(y + ny * u)))
    return L


def calc(nom, tokens, y, groupes, c=VERTF):
    """Ligne de calcul en morceaux, accolades sous certains morceaux (i, j, valeur)."""
    L = [r"\node[anchor=base west,inner sep=1pt] (%s0) at (0,%s) {$%s$};" % (nom, f(y), tokens[0])]
    for i, t in enumerate(tokens[1:], 1):
        L.append(r"\node[anchor=base west,inner sep=1pt] (%s%d) at (%s%d.base east) {$%s$};" % (nom, i, nom, i - 1, t))
    for i, j, txt in groupes:
        L.append(r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] ([yshift=-2pt]%s%d.south west) -- ([yshift=-2pt]%s%d.south east) node[midway,below=4pt,text=%s,inner sep=1pt] {$%s$};"
                 % (c, nom, i, nom, j, c, txt))
    return L


VS = r"{} \textcolor{otGreenDark}{= %s}"


def ligne_nb(a, b, u, ticks, labels, y=0.0):
    X = lambda v: (v - a) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,%s) -- (%s,%s);" % (f(y), f(X(b) + .4), f(y))]
    for v in ticks:
        L.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .07), f(X(v)), f(y + .07)))
    for v in labels:
        L.append(T(X(v), y - .12, "$%s$" % v, "north", "otMuted", PETIT))
    return L, X


def carte(x, y, txt, etat="neutre", w=.95, h=.55):
    st = {"neutre": ("otNavy", "otSky", "otInk"), "ok": (VERTF, "otGreen!22", VERTF), "non": (ORF, "otOrange!14", ORF)}[etat]
    return [r"\draw[%s,line width=.75pt,rounded corners=2.5pt,fill=%s] (%s,%s) rectangle (%s,%s);" % (st[0], st[1], f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2)),
            T(x, y, txt, c=st[2])]


# ============================================================== 2831
FIGURES["tr2831_q2"] = tikz(carre_quadrille(0, 0, 7, .25) + [T(.875, -.14, "$7^2 = 49$", "north", VERTF)]
                            + carre_quadrille(2.4, 0, 10, .25) + [T(3.65, -.14, "$10^2 = 100$", "north", VERTF)])
TRX["2831"] = (7 ** 2, 10 ** 2, 3 ** 3, 10 ** 3, 4 ** 2)

# ============================================================== 2833
def decimal_carre(c, n, w=3.0):
    u = w / 10
    L = [r"\fill[otGreen!45] (0,%s) rectangle (%s,%s);" % (f(w - n * u), f(n * u), f(w))]
    L += carre_quadrille(0, 0, 10, u, fond="white,opacity=0")
    L += [r"\draw[cote] (0,%s) -- (%s,%s);" % (f(w + .18), f(n * u), f(w + .18)), T(n * u / 2, w + .24, "$%s$" % c, "south"),
          T(w + .2, w - n * u / 2, r"$%s^2$" % c, "west", VERTF)]
    return L


FIGURES["tr2833_q2"] = tikz(decimal_carre("0{,}3", 3) + [T(1.5, -.14, r"le carré de côté $1$ : $100$ centièmes ;\\$0{,}3^2 = 0{,}09$ : $9$ centièmes", "north", VERTF)])
FIGURES["tr2833_q3"] = tikz(carre_quadrille(0, 0, 7, .25) + [T(.875, -.14, "carré : $7^2 = 49$", "north", VERTF)]
                            + rect_quadrille(3.1, 0, 7, 2, .25, fond="otOrange!25") + [T(3.975, -.14, r"double : $2 \times 7 = 14$", "north", ORF)])
FIGURES["tr2833_q4"] = tikz(carre_quadrille(0, 0, 3, .4) + [T(.6, -.14, r"$3^2 = 3 \times 3 = 9$", "north", VERTF)]
                            + rect_quadrille(2.8, 0, 3, 2, .4, fond="otOrange!25") + [T(3.4, -.14, r"$3 \times 2 = 6$ : faux", "north", ORF)]
                            + [T(2.1, -1.05, r"$4^3 = 4 \times 4 \times 4 = 64$", "north", VERTF)])
TRX["2833"] = (11 ** 2, 2 ** 3, 9 ** 2, 5 ** 3, 10 ** 3, 7 ** 2, 2 * 7, 3 ** 3, 3 * 3, 3 ** 2, 4 ** 3, 10 ** 3)


def cadenas():
    L = []
    for i in range(3):
        x = i * 1.0
        L += [r"\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] (%s,0) rectangle (%s,1.3);" % (f(x), f(x + .7)),
              T(x + .35, 1.0, "$0$", c="otMuted", font=PETIT), T(x + .35, .65, r"$\vdots$", c="otMuted"), T(x + .35, .25, "$9$", c="otMuted", font=PETIT)]
    L.append(T(1.35, -.12, "$3$ molettes, chiffres de $0$ à $9$", "north", "otNavy"))
    return tikz(L)


FIGURES["en2833"] = cadenas()

# ============================================================== 2835
def entre_carres():
    L, X = ligne_nb(44, 68, .3, range(44, 69, 2), [])
    for v, c, t in ((49, VERTF, r"$7^2 = 49$"), (64, VERTF, r"$8^2 = 64$")):
        L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (c, f(X(v))), T(X(v), .14, t, "south", c)]
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (ORF, f(X(50))), T(X(50), -.14, "$50$", "north", ORF),
          T(X(56), -.75, "aucun carré parfait entre $49$ et $64$", "north", "otNavy")]
    TRX["2835"] = [n * n for n in range(1, 13)]
    return tikz(L)


FIGURES["tr2835_q5"] = entre_carres()

# ============================================================== 2842
def carres_parfaits_150():
    L, X = ligne_nb(0, 150, .05, range(0, 151, 10), [0, 50, 100, 150])
    for n in range(5, 13):
        L += [r"\fill[%s] (%s,0) circle (2.3pt);" % (VERTF, f(X(n * n))), T(X(n * n), .13, "$%d$" % (n * n), "south", VERTF, PETIT)]
    for v in (30, 80):   # sous l'axe : au-dessus, elles toucheraient 25, 36 et 81
        L += [r"\fill[%s] (%s,0) circle (2.3pt);" % (ORF, f(X(v))), T(X(v), -.13, "$%d$" % v, "north", ORF, PETIT)]
    L.append(T(X(75), -.62, "en vert : $5^2, 6^2, \\ldots, 12^2$ ; $30$ et $80$ tombent entre deux", "north", "otNavy", PETIT))
    TRX["2842_q1"] = [v for v in (25, 30, 49, 80, 100, 144) if int(v ** .5) ** 2 == v]
    return tikz(L)


def cartes_carres():
    """Une carte par nombre (sur une droite, 80 et 81 se recouvraient)."""
    infos = {25: ("ok", r"$5^2$"), 30: ("non", r"entre $5^2$\\et $6^2$"), 49: ("ok", r"$7^2$"),
             80: ("non", r"entre $8^2$\\et $9^2$"), 100: ("ok", r"$10^2$"), 144: ("ok", r"$12^2$")}
    L = []
    for i, (v, (e, t)) in enumerate(infos.items()):
        x = i * 1.3
        L += carte(x, 0, "$%d$" % v, e, w=.95)
        L.append(T(x, -.38, t, "north", VERTF if e == "ok" else ORF, PETIT))
    TRX["2842_q1"] = [v for v in infos if int(round(v ** .5)) ** 2 == v]
    return tikz(L)


carres_parfaits_150()   # garde TRX ; la figure affichée est celle des cartes
FIGURES["tr2842_q1"] = cartes_carres()
FIGURES["tr2842_q3"] = tikz(carre_quadrille(0, 0, 8, .2) + [T(.8, -.14, "$8^2 = 64$", "north", VERTF)]
                            + empilement(2.4, 0, 4, 4, 4, .3) + [T(2.4 + largeur(4, .3) / 2, -.14, "$4^3 = 64$", "north", VERTF)])
TRX["2842_q3"] = [n for n in range(2, 101) if round(n ** .5) ** 2 == n and round(n ** (1 / 3)) ** 3 == n]


def ranger_puissances():
    vals = sorted([(3 ** 2, "3^2"), (2 ** 3, "2^3"), (10 ** 2, "10^2"), (5 ** 3, "5^3"), (1 ** 3, "1^3")])
    TRX["2842_q5"] = [v for v, _ in vals]
    L = []
    for i, (v, e) in enumerate(vals):
        x = i * 1.55
        L += carte(x, 0, "$%s$" % e, "ok", w=1.0)
        L.append(T(x, -.4, "$= %d$" % v, "north", VERTF, PETIT))
        if i:
            L.append(T(x - .775, 0, "$<$", c="otNavy"))
    return tikz(L)


FIGURES["tr2842_q5"] = ranger_puissances()

# ============================================================== 2838
FIGURES["tr2838_q1"] = tikz(calc("a", [r"A = 2 \times {}", r"6^2", VS % r"72 - 9 = 63"], 0, [(1, 1, "36")])
                            + calc("b", [r"B = {}", r"(2 \times 6)^2", VS % r"144 - 9 = 135"], -1.3, [(1, 1, "144")], ORF))
FIGURES["tr2838_q3"] = tikz(calc("f", [r"F = {}", r"10^3", r"{} - 4 \times {}", r"3^3", VS % r"1\,000 - 108 = 892"], 0, [(1, 1, "1\\,000"), (3, 3, "27")])
                            + calc("g", [r"G = 2 \times {}", r"3^2", r"{} + 5 \times {}", r"2^3", VS % r"18 + 40 = 58"], -1.3, [(1, 1, "9"), (3, 3, "8")]))
TRX["2838"] = (2 * 6 ** 2 - 9, (2 * 6) ** 2 - 9, 2 + 4 ** 2, (2 + 4) ** 2, 2 ** 2 + 4 ** 2, 10 ** 3 - 4 * 3 ** 3,
               2 * 3 ** 2 + 5 * 2 ** 3, (7 - 2) ** 3 - 5 ** 2)

# ============================================================== 2840
FIGURES["tr2840_q1"] = tikz(calc("a", [r"A = 5 \times {}", r"2^2", r"{} - 4", VS % r"20 - 4 = 16"], 0, [(1, 1, "4")])
                            + calc("b", [r"B = {}", r"(5 \times 2)^2", r"{} - 4", VS % r"100 - 4 = 96"], -1.3, [(1, 1, "100")], ORF))


def tableau_x():
    lignes = []
    for x in (0, 2, 3):
        lignes.append((x, x * x, 2 * x, x * x == 2 * x))
    TRX["2840_q3"] = lignes
    w = [1.1, 1.3, 1.3, 1.6]
    X = [0]
    for v in w:
        X.append(X[-1] + v)
    h = .5
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for i, (x, a, b, ok) in enumerate(lignes):
        if ok:
            L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[3]), f(-(i + 1) * h), f(X[4]), f(-(i + 2) * h)))
    for k in range(5):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-4 * h)))
    for j, e in enumerate(["$x$", "$x^2$", "$2x$", "égaux ?"]):
        L.append(T((X[j] + X[j + 1]) / 2, -h / 2, e, c="otNavy", font=FT))
    for i, (x, a, b, ok) in enumerate(lignes):
        for j, v in enumerate(["$%d$" % x, "$%d$" % a, "$%d$" % b, "oui" if ok else "non"]):
            L.append(T((X[j] + X[j + 1]) / 2, -(i + 1.5) * h, v, c=(VERTF if ok else ORF) if j == 3 else "otInk", font=FT if j == 3 else ""))
    return tikz(L)


FIGURES["tr2840_q3"] = tableau_x()


def disque_r5(corrige):
    r = 1.5
    L = [r"\fill[otSky] (0,0) circle (%s);" % f(r), r"\draw[otNavy,line width=.9pt] (0,0) circle (%s);" % f(r),
         r"\fill[otNavy] (0,0) circle (1.6pt);", r"\draw[otNavy,line width=.8pt] (0,0) -- (%s,0);" % f(r),
         T(r / 2, .1, "$r = 5$ cm", "south", "otNavy")]
    if corrige:
        L.append(T(0, -r - .15, r"$3{,}14 \times 5^2 = 3{,}14 \times 25 = 78{,}5$ cm²", "north", VERTF))
    return tikz(L)


FIGURES["tr2840_q4"] = disque_r5(True)
FIGURES["en2840"] = disque_r5(False)
TRX["2840"] = (5 * 2 ** 2 - 4, (5 * 2) ** 2 - 4, 1.5 ** 2, 1.5 ** 3, 2 * 1.5 ** 2 + 3, round(3.14 * 5 ** 2, 2))

# ============================================================== 2845
def boites():
    w = 1.25
    L = []
    for b in range(5):
        x = b * (w + .12)
        plein = 20 if b < 4 else 1
        L.append(r"\fill[otGreen!35] (%s,0) rectangle (%s,.55);" % (f(x), f(x + w * plein / 20)))
        L.append(r"\draw[otNavy,line width=.8pt] (%s,0) rectangle (%s,.55);" % (f(x), f(x + w)))
        L.append(T(x + w / 2, .7, "$20$", "south", "otMuted", PETIT))
    x5 = 4 * (w + .12)
    L += [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (0,-.1) -- (%s,-.1);" % (VERTF, f(x5 + w / 20)),
          T((x5 + w / 20) / 2, -.35, "$81$ dalles posées", "north", VERTF),
          T(x5 + w / 2 + .05, -.35, "$19$ restent", "north", ORF)]
    TRX["2845_q4"] = (-(-81 // 20), 5 * 20 - 81)
    return tikz(L)


FIGURES["tr2845_q4"] = boites()


def agrandissement():
    u = .25
    L = [r"\fill[otOrange!35] (0,0) rectangle (%s,%s);" % (f(10 * u), f(10 * u)),
         r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(9 * u), f(9 * u))]
    L += carre_quadrille(0, 0, 10, u, fond="white,opacity=0")
    L.append(r"\draw[otNavy,line width=1pt] (%s,0) -- (%s,%s) -- (0,%s);" % (f(9 * u), f(9 * u), f(9 * u), f(9 * u)))
    L += [T(10 * u + .2, 6 * u, r"$9^2 = 81$ dalles", "west", "otNavy"),
          T(10 * u + .2, 9.5 * u, r"bande : $100 - 81 = 19$", "west", ORF),
          T(5 * u, -.14, r"$10^2 = 100$ dalles", "north", VERTF)]
    TRX["2845"] = (4.5 / .5, 9 ** 2, 4.5 ** 2, .5 ** 2, 10 ** 2, 10 ** 2 - 9 ** 2, 5 ** 2 - 4.5 ** 2)
    return tikz(L)


FIGURES["tr2845_q5"] = agrandissement()

# ============================================================== 2851
FIGURES["tr2851_q5"] = tikz(empilement(0, 0, 6, 6, 5, .28)
                            + [T(largeur(6, .28) / 2, -.14, r"$5$ couches de $36$ : $5 \times 36 = 180$ petits cubes", "north", VERTF)])
TRX["2851"] = (30 // 5, 6 ** 2, 6 ** 3, 30 ** 3, 5 ** 3, 216 * 125, 5 * 36, 5 * 36 * 125)

# ============================================================== 2849
FIGURES["tr2849_q4"] = tikz(carre_quadrille(0, 0, 9, .2, blocs=(3, ["otSky", "otGreen!30"]))
                            + [T(.9, -.14, r"côté $\times 3$ :\\aire $\times 9$", "north", VERTF)]
                            + empilement(2.6, 0, 6, 6, 6, .2, bloc=2)
                            + [T(2.6 + largeur(6, .2) / 2, -.14, r"arête $\times 3$ :\\volume $\times 27$", "north", VERTF)])
TRX["2849"] = (3 ** 2, 2 ** 3, 6 ** 2, 36 // 9, 4 ** 3, 64 // 8, 3 ** 2, 3 ** 3, 12 ** 2, 10 ** 3)

# ============================================================== 2847
FIGURES["tr2847_q5"] = tikz(chaine(0, "293", [r"$+ 7$", r"$\div 3$", r"$= 10^2$"], ["300", "100", "10"], r"Programme A à l'envers")
                            + chaine(-1.9, "893", [r"$+ 7$", r"$= 30^2$", r"$\div 3$"], ["900", "30", "10"], r"Programme B à l'envers"))
TRX["2847"] = (3 * 5 ** 2 - 7, (3 * 5) ** 2 - 7, 3 * 2.5 ** 2 - 7, (3 * 2.5) ** 2 - 7, 3 * 0 - 7, 3 * 10 ** 2 - 7, (3 * 10) ** 2 - 7)


def programmes_vides():
    L = []
    for y, nom, ops in ((0, "Programme A", ["au carré", r"$\times 3$", r"$- 7$"]), (-1.6, "Programme B", [r"$\times 3$", "au carré", r"$- 7$"])):
        L.append(r"\node[anchor=west,titre] at (0,%s) {%s};" % (f(y + .7), nom))
        L.append(r"\node[boite,anchor=west] (p%s0) at (0,%s) {nombre};" % (nom[-1], f(y)))
        for k, op in enumerate(ops, 1):
            L.append(r"\node[boite,anchor=west,minimum width=8mm] (p%s%d) at ($(p%s%d.east)+(1.5,0)$) {};" % (nom[-1], k, nom[-1], k - 1))
            L.append(r"\draw[fleche] ($(p%s%d.east)+(.08,0)$) -- ($(p%s%d.west)+(-.08,0)$);" % (nom[-1], k - 1, nom[-1], k))
            L.append(r"\node[anchor=south,text=otNavy,inner sep=1pt] at ($(p%s%d.east)!.5!(p%s%d.west)+(0,.1)$) {%s};" % (nom[-1], k - 1, nom[-1], k, op))
    return tikz(L)


FIGURES["en2847"] = programmes_vides()

# ============================================================== cours
FIGURES["cours_carre_double"] = tikz(carre_quadrille(0, 0, 5, .3) + [T(.75, -.14, r"$5^2 = 25$", "north", VERTF)]
                                     + rect_quadrille(2.4, 0, 5, 2, .3, fond="otOrange!25") + [T(3.15, -.14, r"$2 \times 5 = 10$", "north", ORF)])


def carres_100():
    L, X = ligne_nb(0, 100, .072, range(0, 101, 10), [0, 50, 100])
    for n in range(1, 11):
        L.append(r"\fill[%s] (%s,0) circle (2.2pt);" % (VERTF, f(X(n * n))))
        if n >= 3:
            L.append(T(X(n * n), .13, "$%d$" % (n * n), "south", VERTF, PETIT))
    L.append(T(X(4) + .04, .13, "$1$ ; $4$", "south east", VERTF, PETIT))   # 1 et 4 sont trop proches pour deux étiquettes
    return tikz(L)


FIGURES["cours_carres_parfaits"] = carres_100()
FIGURES["cours_cubes_parfaits"] = tikz(empilement(0, 0, 1, 1, 1, .32) + [T(.25, -.14, "$1^3 = 1$", "north", VERTF)]
                                       + empilement(1.4, 0, 2, 2, 2, .32) + [T(1.4 + largeur(2, .32) / 2, -.14, "$2^3 = 8$", "north", VERTF)]
                                       + empilement(3.3, 0, 3, 3, 3, .32) + [T(3.3 + largeur(3, .32) / 2, -.14, "$3^3 = 27$", "north", VERTF)])
FIGURES["cours_decimal"] = tikz(decimal_carre("0{,}5", 5) + [T(1.5, -.14, r"$0{,}5^2 = 0{,}25$ : un quart du carré de côté $1$", "north", VERTF)])
FIGURES["cours_agrandir"] = tikz(carre_quadrille(0, 0, 2, .45) + [T(.45, -.14, "côté $2$\\\\aire $4$", "north", "otNavy")]
                                 + carre_quadrille(2.2, 0, 4, .45, blocs=(2, ["otSky", "otGreen!30"]))
                                 + [T(3.1, -.14, r"côté $4$\\aire $16 = 4 \times 4$", "north", VERTF)])
