# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : droite(),
point(), nom_dessus(), thermometre(), repere()). Valeurs recalculées ici ; TRX est relu par verif_transition_263.py.
Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""

TRX = {}
OR = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def acc(x1, x2, y, txt, c=VERT, dessous=True):
    """Accolade horizontale de x1 à x2 (sous la droite si dessous), texte au milieu."""
    if dessous:
        return [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,%s) -- (%s,%s);" % (c, f(x1), f(y), f(x2), f(y)),
                T((x1 + x2) / 2, y - .2, txt, "north", c)]
    return [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (%s,%s) -- (%s,%s);" % (c, f(x1), f(y), f(x2), f(y)),
            T((x1 + x2) / 2, y + .2, txt, "south", c)]


def tableau(entetes, lignes, larg, h=.5, couleurs=None):
    couleurs = couleurs or {}
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for (i, j), e in couleurs.items():
        if e == "ok":
            L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-n * h)))
    for j, e in enumerate(entetes):
        L.append(T((X[j] + X[j + 1]) / 2, -h / 2, e, c="otNavy", font=FT))
    for i, ligne in enumerate(lignes):
        for j, v in enumerate(ligne):
            e = couleurs.get((i, j))
            L.append(T((X[j] + X[j + 1]) / 2, -(i + 1.5) * h, v, c=VERT if e == "ok" else "otInk"))
    return L, X[-1], -n * h


def echelle_v(a, b, h, marques, x=0.0, pas_label=1, label=lambda k: nb(k), pas=1):
    """Axe vertical gradué de a à b (h cm par unité, une graduation tous les « pas »). marques : [(valeur, texte, couleur)]."""
    Y = lambda v: (v - a) * h
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (%s,-.15) -- (%s,%s);" % (f(x), f(x), f(Y(b) + .35))]
    for k in range(a, b + 1, pas):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x - .07), f(Y(k)), f(x + .07), f(Y(k))))
        if (k - a) % pas_label == 0:
            L.append(T(x - .14, Y(k), "$%s$" % label(k), "east", "otMuted", PETIT))
    for v, txt, c in marques:
        L += [point(x, Y(v), c, 2.8), T(x + .2, Y(v), txt, "west", c)]
    return L, Y


# ============================================================== 2747
def traduire():
    rows = [("$4\\,805$ m au-dessus de la mer", "$+4\\,805$ m", VERT), ("$35$ m sous la mer", "$-35$ m", OR),
            ("3e sous-sol", "étage $-3$", OR), ("$52$ avant J.-C.", "année $-52$", OR)]
    L = []
    for i, (a, b, c) in enumerate(rows):
        y = -i * .62
        L += [T(3.6, y, a, "east", "otNavy"), r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (3.75,%s) -- (4.55,%s);" % (f(y), f(y)),
              T(4.7, y, b, "west", c)]
    L.append(T(3.0, -2.25, "au-dessus : $+$ ; en dessous ou avant : $-$", "north", "otInk"))
    return pic(L)


FIGURES["tr2747_q2"] = traduire()


def tri_signes():
    nombres = [-7, 12, 0, -0.5, 3.2, -15, 8]
    c, X = droite(-16, 13, .25, pas=1, labels=[-15, -10, -5, 0, 5, 10])
    L = [c]
    for v in nombres:
        if v == 0:
            continue                      # 0 : la graduation suffit (un point toucherait celui de −0,5)
        col = OR if v < 0 else VERT
        L.append(point(X(v), 0, col, 2.7))
        L.append(nom_dessus(X(v), 0, "$%s$" % nb(v), col))
    L += [T(X(-8), -.75, "strictement négatifs", "north", OR), T(X(7), -.75, "strictement positifs", "north", VERT),
          T(X(0), -1.25, "$0$ : ni strictement positif, ni strictement négatif", "north", "otMuted")]
    TRX["2747_neg"] = sorted(v for v in nombres if v < 0)
    TRX["2747_pos"] = sorted(v for v in nombres if v > 0)
    return pic(L)


FIGURES["tr2747_q3"] = tri_signes()


def frise():
    ev = [(-753, "Rome", 0), (-52, "Alésia", 1), (476, "Empire romain", 0), (800, "Charlemagne", 1)]
    U = 6.6 / 1650
    X = lambda v: (v + 800) * U
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.1,0) -- (%s,0);" % f(X(880))]
    for v, nom, r in ev:
        c = OR if v < 0 else VERT
        L += [point(X(v), 0, c, 2.7), T(X(v), .14, "$%s$" % nb(v), "south", c),
              T(X(v), -.18 - .42 * r, nom, "north", "otInk", PETIT)]
    L.append(T(X(40), -1.15, "avant J.-C. : négatif ; après J.-C. : positif", "north", "otNavy"))
    TRX["2747_dates"] = sorted(v for v, _, _ in ev)
    return pic(L)


FIGURES["tr2747_q4"] = frise()

# ============================================================== 2752
def zoom01():
    U = 3.0
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.4,0) -- (%s,0);" % f(U + .5)]
    for v in (0, .5, 1):
        L += [r"\draw[otMuted,line width=.6pt] (%s,-.1) -- (%s,.1);" % (f(v * U), f(v * U))]
    L += [T(0, -.15, "$0$", "north", "otMuted"), T(U, -.15, "$1$", "north", "otMuted")]
    L += acc(.04, U / 2 - .04, .25, "$0{,}5$", VERT, dessous=False) + acc(U / 2 + .04, U - .04, .25, "$0{,}5$", VERT, dessous=False)
    L.append(T(U / 2, -.7, "$2$ intervalles entre $0$ et $1$ : $1 \\div 2 = 0{,}5$", "north", VERT))
    return pic(L)


FIGURES["tr2752_q1"] = zoom01()


def proches():
    c, X = droite(-4, 3, .86, pas=.5, labels=[-4, -3, -2, -1, 0, 1, 2, 3])
    L = [c]
    pts = [(-2.5, "A"), (-.5, "B"), (1.5, "C"), (-3, "E"), (2, "F"), (-1.5, "G")]
    for v, n in pts:
        col = VERT if n == "B" else (OR if n == "E" else "otNavy")
        L += [point(X(v), 0, col, 2.7), nom_dessus(X(v), 0, "$%s$" % n, col)]
    L += [r"\draw[%s,line width=1pt] (%s,-.62) -- (%s,-.62);" % (VERT, f(X(-.5)), f(X(0))),
          T(X(-.25), -.68, "$0{,}5$", "north", VERT),
          r"\draw[%s,line width=1pt] (%s,-1.25) -- (%s,-1.25);" % (OR, f(X(-3)), f(X(0))),
          T(X(-1.5), -1.31, "$3$ : le plus loin", "north", OR)]
    TRX["2752"] = (min(pts, key=lambda p: abs(p[0]))[1], max(pts, key=lambda p: abs(p[0]))[1])
    return pic(L)


FIGURES["tr2752_q4"] = proches()

# ============================================================== 2748
NB_2748 = [-6, 4.5, -0.8, 13, -2.75]
TRX["2748"] = [(v, "+" if v > 0 else "-", abs(v), -v) for v in NB_2748]
L, W, H = tableau(["nombre", "signe", "distance à zéro", "opposé"],
                  [["$%s$" % nb(v), "$+$" if v > 0 else "$-$", "$%s$" % nb(abs(v)), "$%s$" % nb(-v)] for v in NB_2748],
                  [1.7, 1.3, 2.7, 1.7], couleurs={(i, j): "ok" for i in range(5) for j in (2, 3)})
FIGURES["tr2748_q1"] = pic(L)


def distance9():
    c, X = droite(-10, 10, .35, labels=[-9, -5, 0, 5, 9])
    L = [c, point(X(-9), 0, OR, 2.7), point(X(9), 0, VERT, 2.7)]
    L += acc(X(-9) + .03, X(0) - .03, .28, "$9$", OR, dessous=False) + acc(X(0) + .03, X(9) - .03, .28, "$9$", VERT, dessous=False)
    L.append(T(X(0), -.75, "même distance à zéro, $9$ : une distance n'est jamais négative", "north", "otInk"))
    return pic(L)


FIGURES["tr2748_q3"] = distance9()

# ============================================================== 2749
def signes_repere():
    zones = (r"\fill[otOrange!45,fill opacity=.35] (axis cs:-5.5,-4.5) rectangle (axis cs:0,4.5);" "\n"
             r"\fill[otNavy!30,fill opacity=.35] (axis cs:-5.5,-4.5) rectangle (axis cs:5.5,0);")
    pts = [(3, 2, "$A$", "south west", "otNavy"), (-4, 3, "$B$", "south", OR), (-2, -3, "$C$", "north", OR),
           (4, -1, "$D$", "north", "otNavy"), (0, 3, "$E$", "south west", "otNavy"), (-3, 0, "$F$", "south", OR)]
    L = [r"\pgfplotsset{every axis/.append style={axis on top}}", repere(pts, h=5.4, extra=zones),
         T(0, -.35, "orange : abscisse négative ; bleu : ordonnée négative", "north west", "otInk")]
    TRX["2749_q3"] = ([n for x, y, n, _, _ in pts if x < 0], [n for x, y, n, _, _ in pts if y < 0])
    return pic(L)


FIGURES["tr2749_q3"] = signes_repere()


def point_m():
    extra = (r"\draw[%s,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (axis cs:-3,2.5) -- (axis cs:-.08,2.5);" % VERT + "\n"
             r"\draw[%s,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (axis cs:.08,2.5) -- (axis cs:3,2.5);" % VERT + "\n"
             r"\node[anchor=south,text=%s] at (axis cs:-1.5,2.55) {$3$};" % VERT + "\n"
             r"\node[anchor=south,text=%s] at (axis cs:1.5,2.55) {$3$};" % VERT)
    pts = [(3, 2, r"$A(3\,;\,2)$", "west", "otNavy"), (-3, 2, r"$M(-3\,;\,2)$", "east", VERT)]
    TRX["2749_M"] = (-3, 2)
    return pic([repere(pts, h=5.4, extra=extra)])


FIGURES["tr2749_q5"] = point_m()

# ============================================================== 2751
FIGURES["tr2751_q4"] = pic([thermometre(-9, 1, .36, [(-4.5, r"Oslo : $-4{,}5$ °C", "otNavy"), (-7, r"Helsinki : $-7$ °C", OR)], pas_label=1),
                            T(1.4, .36 * 2, "Helsinki est plus bas :\\\\il y fait plus froid", "west", OR)])


def encadrer():
    c1, X1 = droite(-10, -9, 4.0, pas=.1, labels=[-10, -9.5, -9])
    c2, X2 = droite(-4.7, -4.3, 10.0, y=-1.6, pas=.1, labels="tout", lab_pas=.1)
    L = [c1, point(X1(-9.5), 0, VERT, 2.8), nom_dessus(X1(-9.5), 0, "$-9{,}5$", VERT),
         T(X1(-9.5), -.62, "a) $-10 < -9{,}5 < -9$", "north", VERT),
         c2, point(X2(-4.4), -1.6, VERT, 2.8), nom_dessus(X2(-4.4), -1.6, "par exemple $-4{,}4$", VERT)]
    return pic(L)


FIGURES["tr2751_q5"] = encadrer()

# ============================================================== 2759
def distances_2759():
    pts = [("A", -4.5), ("B", 3.2), ("C", -3.2), ("D", .7)]
    L, u = [], 1.2
    for i, (n, v) in enumerate(sorted(pts, key=lambda p: -abs(p[1]))):
        y = -i * .55
        col = OR if n == "A" else (VERT if n in "BC" else "otNavy")
        L += [r"\fill[%s] (0,%s) rectangle (%s,%s);" % ("otNavy!14" if col == "otNavy" else (col + "!25" if col == VERT else "otOrange!20"), f(y - .18), f(abs(v) * u), f(y + .18)),
              r"\draw[%s,line width=.7pt] (0,%s) rectangle (%s,%s);" % (col, f(y - .18), f(abs(v) * u), f(y + .18)),
              T(-.12, y, "$%s(%s)$" % (n, nb(v)), "east", "otInk"),
              T(abs(v) * u + .12, y, "$%s$" % nb(abs(v)), "west", col)]
    L.append(T(2.6, -2.45, "distances à zéro : $B$ et $C$ à égalité", "north", VERT))
    TRX["2759_ordre"] = [n for n, v in sorted(pts, key=lambda p: (-abs(p[1]), p[0]))]
    return pic(L)


FIGURES["tr2759_q2"] = distances_2759()


def point_e():
    c, X = droite(-4, 1, 1.2, pas=.5, labels=[-4, -3, -2, -1, 0, 1])
    L = [c]
    for v, n, col in ((-3.2, "C", "otNavy"), (-.7, "E", VERT), (.7, "D", "otNavy")):
        L += [point(X(v), 0, col, 2.8), nom_dessus(X(v), 0, "$%s(%s)$" % (n, nb(v)), col)]
    L += acc(X(-.7) + .03, X(0) - .03, -.62, "$0{,}7$", VERT) + acc(X(0) + .03, X(.7) - .03, -.62, "$0{,}7$", "otNavy")
    L.append(T(X(-2), .75, "$E$ est à droite de $C$", "south", VERT))
    return pic(L)


FIGURES["tr2759_q4"] = point_e()


def decroissant():
    c, X = droite(-3.6, -2.9, 7.4, pas=.05, labels=[-3.5, -3.4, -3.3, -3.2, -3.1, -3])
    L = [c]
    for v in (-3.52, -3.25, -3.2, -3):
        if v in (-3.52, -3.25):          # −3,2 et −3 sont déjà écrits sous la droite
            L.append(nom_dessus(X(v), 0, "$%s$" % nb(v), VERT))
        L.append(point(X(v), 0, VERT, 2.6))
    L.append(T(X(-2.9) + .55, .4, "$-0{,}7$ est\\\\bien plus à droite", "south west", "otNavy", PETIT))
    L.append(T(X(-3.25), -.65, "ordre décroissant :\\\\$-0{,}7 > -3 > -3{,}2 > -3{,}25 > -3{,}52$", "north", VERT))
    TRX["2759_q5"] = sorted([-3.25, -3.2, -3.52, -0.7, -3], reverse=True)
    return pic(L)


FIGURES["tr2759_q5"] = decroissant()
FIGURES["en2759"] = pic([droite(-5, 4, .75, pas=.5, labels=[-5, -4, -3, -2, -1, 0, 1, 2, 3, 4])[0]])

# ============================================================== 2750
def monter():
    L, Y = echelle_v(-3, 8, .34, [(-2, "départ : $-2$", OR), (3, "arrivée : $3$", VERT)])
    L += [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (-.85,%s) -- (-.85,%s);" % (OR, f(Y(-2)), f(Y(0))),
          T(-1.05, (Y(-2) + Y(0)) / 2, "$2$", "east", OR),
          r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (-.85,%s) -- (-.85,%s);" % (VERT, f(Y(0)), f(Y(3))),
          T(-1.05, (Y(0) + Y(3)) / 2, "$3$", "east", VERT),
          T(1.6, Y(.5), "$2 + 3 = 5$ étages", "west", "otNavy")]
    return pic(L)


FIGURES["tr2750_q3"] = monter()


def oppose_niveau():
    L, Y = echelle_v(-3, 8, .34, [(3, "salle de sport : $3$", "otNavy"), (-3, "local à vélos : $-3$", VERT)])
    L += [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (-.85,%s) -- (-.85,%s);" % (VERT, f(Y(-3)), f(Y(3))),
          T(-1.05, Y(0), "$6$", "east", VERT), r"\draw[otNavy!50,line width=.8pt] (0,%s) -- (.35,%s);" % (f(Y(0)), f(Y(0))),
          T(1.6, Y(0), "même distance au $0$", "west", "otMuted", PETIT)]
    return pic(L)


FIGURES["tr2750_q6"] = oppose_niveau()

# ============================================================== 2753
def mouette():
    L, Y = echelle_v(-40, 50, .045, [(40, "mouette : $40$ m", "otNavy"), (-30, "plongeuse : $-30$ m", OR)], pas_label=10, pas=10)
    L += [r"\draw[otNavy!60,line width=.9pt] (0,%s) -- (.35,%s);" % (f(Y(0)), f(Y(0))),
          r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (-.85,%s) -- (-.85,%s);" % (VERT, f(Y(-30)), f(Y(0))),
          T(-1.05, Y(-15), "$30$", "east", VERT),
          r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (-.85,%s) -- (-.85,%s);" % (VERT, f(Y(0)), f(Y(40))),
          T(-1.05, Y(20), "$40$", "east", VERT),
          T(2.7, Y(5), "$40 + 30 = 70$ m", "west", VERT)]
    return pic(L)


FIGURES["tr2753_q5"] = mouette()


def poisson():
    c, X = droite(-52, -28, .3, pas=1, labels=[-50, -45, -40, -35, -30])
    L = [r"\fill[otGreen!25] (%s,-.12) rectangle (%s,.12);" % (f(X(-50)), f(X(-40))), c,
         point(X(-50), 0, "otNavy", 2.8), nom_dessus_haut(X(-50), 0, "épave", "otNavy", .55),
         point(X(-30), 0, "otNavy", 2.8), nom_dessus_haut(X(-30), 0, "plongeuse", "otNavy", .55),
         r"\draw[otMuted,line width=.7pt,dash pattern=on 2pt off 1.5pt] (%s,-.3) -- (%s,.4);" % (f(X(-40)), f(X(-40))),
         T(X(-40), .45, "milieu", "south", "otMuted", PETIT),
         point(X(-45), 0, VERT, 3), T(X(-45), -.62, "poisson : $-45$ m", "north", VERT)]
    return pic(L)


FIGURES["tr2753_q6"] = poisson()

# ============================================================== 2765
def indices12():
    c, X = droite(-2.7, -2.3, 14.0, pas=.05, labels=[-2.7, -2.6, -2.5, -2.4, -2.3])
    L = [r"\fill[otOrange!18] (%s,-.13) rectangle (%s,.13);" % (f(X(-2.6)), f(X(-2.4))),
         r"\fill[otGreen!35] (%s,-.13) rectangle (%s,.13);" % (f(X(-2.5)), f(X(-2.4))), c]
    L += acc(X(-2.6) + .03, X(-2.4) - .03, .3, "indices $1$ et $2$", OR, dessous=False)
    L.append(T(X(-2.45), -.65, "avec l'indice $3$ : entre $-2{,}5$ et $-2{,}4$", "north", VERT))
    return pic(L)


FIGURES["tr2765_q1"] = indices12()

# ============================================================== 2754
def proche_zero():
    data = [(-7, "6 h"), (-4.5, "9 h"), (1.5, "12 h"), (3, "15 h"), (-2, "18 h"), (-5.5, "21 h")]
    c, X = droite(-8, 4, .56, labels=[-8, -6, -4, -2, 0, 2, 4])
    L = [c]
    for v, h in data:
        col = VERT if v == 1.5 else "otNavy"
        L += [point(X(v), 0, col, 2.7), nom_dessus_haut(X(v), 0, h, col, .55) if h == "9 h" else nom_dessus(X(v), 0, h, col)]
    L += acc(X(0) + .03, X(1.5) - .03, -.62, "$1{,}5$", VERT) + acc(X(-2) + .03, X(0) - .03, -.62, "$2$", "otNavy")
    TRX["2754"] = min(data, key=lambda p: abs(p[0]))[1]
    return pic(L)


FIGURES["tr2754_q4"] = proche_zero()


# ============================================================== cours
def situations():
    rows = [("$4$ degrés sous zéro", "$-4$ °C", OR), ("un aigle à $1\\,200$ m d'altitude", "$+1\\,200$ m", VERT),
            ("plongeur à $20$ m sous la mer", "$-20$ m", OR), ("2e sous-sol", "étage $-2$", OR),
            ("an $300$ avant J.-C.", "année $-300$", OR), ("découvert de $45$ €", "$-45$ €", OR)]
    L = []
    for i, (a, b, c) in enumerate(rows):
        y = -i * .58
        L += [T(4.0, y, a, "east", "otNavy"), r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (4.15,%s) -- (4.9,%s);" % (f(y), f(y)),
              T(5.05, y, b, "west", c)]
    return pic(L)


FIGURES["cours_situations"] = situations()


def lire_abscisse():
    c, X = droite(-2, 1, 1.8, pas=.5, labels=[0, 1])
    L = [c, point(X(-1.5), 0, OR, 2.8), nom_dessus(X(-1.5), 0, "$F$", OR)]
    for k in range(3):
        L += acc(X(-1.5 + .5 * k) + .03, X(-1 + .5 * k) - .03, -.62, "$0{,}5$", VERT)
    L.append(T(X(-.75), -1.25, "$3$ intervalles de $0{,}5$ à gauche de $0$ : $F(-1{,}5)$", "north", VERT))
    return pic(L)


FIGURES["cours_lire_abscisse"] = lire_abscisse()


def sur_les_axes():
    pts = [(4, 0, r"$(4\,;\,0)$", "south", VERT), (0, -3, r"$(0\,;\,-3)$", "west", VERT)]
    return pic([repere(pts, h=5.4)])


FIGURES["cours_axes"] = sur_les_axes()


def deux_negatifs():
    c, X = droite(-4.8, -4.0, 8.0, pas=.05, labels=[-4.8, -4.7, -4.6, -4.5, -4.4, -4.3, -4.2, -4.1, -4])
    L = [c, point(X(-4.7), 0, OR, 2.8), nom_dessus(X(-4.7), 0, "$-4{,}7$", OR),
         point(X(-4.15), 0, VERT, 2.8), nom_dessus(X(-4.15), 0, "$-4{,}15$", VERT),
         T(X(-4.4), -.7, "$-4{,}7$ est plus à gauche : $-4{,}7 < -4{,}15$", "north", "otInk")]
    TRX["cours_neg"] = -4.7 < -4.15
    return pic(L)


FIGURES["cours_negatifs"] = deux_negatifs()


def encadrer_cours():
    c, X = droite(-4, -3, 5.0, pas=.1, labels=[-4, -3.5, -3])
    L = [c, point(X(-3.6), 0, VERT, 2.8), nom_dessus(X(-3.6), 0, "$-3{,}6$", VERT),
         T(X(-3.5), -.7, "$-4 < -3{,}6 < -3$", "north", VERT)]
    return pic(L)


FIGURES["cours_encadrer"] = encadrer_cours()
