# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : aires(),
programme(), DEUX, TROIS). Valeurs recalculées ici ; TRX est relu par verif_transition_269.py.
Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""
import math

TRX = {}
VERTF = "otGreenDark"
ORF = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
BLEU = ("otSky", "otNavy")
ORG = ("otOrange!22", ORF)
VRT = ("otGreen!22", VERTF)


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def carte(x, y, txt, etat="neutre", w=.95, h=.55):
    st = {"neutre": ("otNavy", "otSky", "otInk"), "ok": (VERTF, "otGreen!22", VERTF), "non": (ORF, "otOrange!14", ORF)}[etat]
    return [r"\draw[%s,line width=.75pt,rounded corners=2.5pt,fill=%s] (%s,%s) rectangle (%s,%s);" % (st[0], st[1], f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2)),
            T(x, y, txt, c=st[2])]


def bande(x0, y, morceaux, H=.45, tirets=()):
    """Morceaux (étiquette, largeur, (fond, bord)) ; renvoie (lignes, x_fin). tirets : rangs dessinés en pointillés."""
    L, x = [], x0
    for k, (e, w, (fond, bord)) in enumerate(morceaux):
        st = ",dashed" if k in tirets else ""
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt%s] (%s,%s) rectangle (%s,%s);" % (fond, bord, st, f(x), f(y), f(x + w), f(y + H)))
        if e:
            L.append(T(x + w / 2, y + H / 2, e))
        x += w
    return L, x


def accolade(x1, x2, y, txt, c=VERTF, dessous=True):
    if dessous:
        return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,%s) -- (%s,%s) node[midway,below=5pt,text=%s,inner sep=1pt] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)
    return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (%s,%s) -- (%s,%s) node[midway,above=5pt,text=%s,inner sep=1pt] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)


def chaine(nom, x0, y, items, ops, dx=1.7, verts=(), w=.85):
    """Boîtes reliées par des flèches ; l'opération est écrite AU-DESSUS de chaque flèche (jamais sur le trait)."""
    L = []
    for k, it in enumerate(items):
        st = "boite,draw=otGreenDark,fill=otGreen!15,text=otGreenDark" if k in verts else "boite"
        L.append(r"\node[%s,minimum width=%scm] (%s%d) at (%s,%s) {%s};" % (st, f(w), nom, k, f(x0 + k * dx), f(y), it))
    for k, op in enumerate(ops):
        L.append(r"\draw[fleche] (%s%d.east) -- node[above=2pt,text=otNavy,inner sep=1pt,font=%s] {%s} (%s%d.west);" % (nom, k, PETIT, op, nom, k + 1))
    return L


def grille(x0, y0, largeurs, lignes, h=.5, couleurs=None, gauche=True):
    couleurs = couleurs or {}
    xs = [x0]
    for w in largeurs:
        xs.append(xs[-1] + w)
    R = len(lignes)
    L = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(xs[0]), f(y0), f(xs[-1]), f(y0 - h))]
    if gauche:
        L.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(xs[0]), f(y0), f(xs[1]), f(y0 - R * h)))
    for r, ligne in enumerate(lignes):
        for c, v in enumerate(ligne):
            if v:
                L.append(T((xs[c] + xs[c + 1]) / 2, y0 - r * h - h / 2, v, c=couleurs.get((r, c), "otInk")))
    for r in range(R + 1):
        L.append(r"\draw[otNavy!60,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(xs[0]), f(y0 - r * h), f(xs[-1]), f(y0 - r * h)))
    for x in xs:
        L.append(r"\draw[otNavy!60,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(x), f(y0), f(x), f(y0 - R * h)))
    return L


def ligne_nb(a, b, u, ticks, labels, y=0.0):
    X = lambda v: (v - a) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,%s) -- (%s,%s);" % (f(y), f(X(b) + .4), f(y))]
    for v in ticks:
        L.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .07), f(X(v)), f(y + .07)))
    for v in labels:
        L.append(T(X(v), y - .12, "$%s$" % v, "north", "otMuted", PETIT))
    return L, X


def point(X, v, c=VERTF):
    return r"\fill[%s] (%s,0) circle (2.3pt);" % (c, f(X(v)))


def balance(cx, gauche, droite, cg, cd, penche, titre, verdict, coul):
    """Balance : penche = 0 (équilibre), 1 (plateau droit plus bas), -1 (plateau gauche plus bas)."""
    d = 1.4
    t = -.22 * penche
    L = [r"\fill[otMuted!45] (%s,0) -- (%s,0) -- (%s,1.75) -- cycle;" % (f(cx - .3), f(cx + .3), f(cx)),
         r"\draw[otMuted,line width=1pt] (%s,0) -- (%s,0);" % (f(cx - .6), f(cx + .6)),
         r"\draw[otNavy,line width=1.3pt] (%s,%s) -- (%s,%s);" % (f(cx - d), f(1.75 - t), f(cx + d), f(1.75 + t))]
    for sx, val, dy in ((-1, gauche, -t), (1, droite, t)):
        px, py = cx + sx * d, 1.75 + dy
        L.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);" % (f(px), f(py), f(px - .6), f(py - .95), f(px), f(py), f(px + .6), f(py - .95)))
        L.append(r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,%s);" % (f(px - .68), f(py - .95), f(px + .68), f(py - .95)))
        L.append(r"\node[anchor=south,draw=otNavy,fill=otSky,rounded corners=2pt,inner sep=2.5pt,text=otInk] at (%s,%s) {%s};" % (f(px), f(py - .93), val))
    L.append(r"\node[anchor=south,text=otNavy,font=\bfseries] at (%s,%s) {%s};" % (f(cx), f(2.2), titre))
    L.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.12) {%s\\%s};" % (f(cx), cg, cd))
    L.append(r"\node[anchor=north,text=%s,align=center] at (%s,-.95) {%s};" % (coul, f(cx), verdict))
    return L


def sous(W, y, txt, c=VERTF, x0=0.0):
    """Texte centré sous un modèle d'aire."""
    return T(x0 + W / 2, y, txt, "north", c)


def chaine_v(boites, notes, dy=1.2, w=2.9):
    """Chaîne verticale : boîtes reliées par des flèches, chaque note à droite de sa flèche."""
    L = []
    for k, b in enumerate(boites):
        st = "boite,draw=otGreenDark,fill=otGreen!15,text=otGreenDark" if k == len(boites) - 1 else "boite"
        L.append(r"\node[%s,minimum width=%scm] (v%d) at (0,%s) {%s};" % (st, f(w), k, f(-k * dy), b))
    for k, n in enumerate(notes):
        L.append(r"\draw[fleche] (v%d.south) -- (v%d.north);" % (k, k + 1))
        L.append(T(.25, -k * dy - dy / 2, n, "west", "otNavy"))
    return L


# ============================================================== cours
FIGURES["cours_6x13"] = tikz(aires([(3.6, "$10$"), (1.08, "$3$")], [(1.3, "$6$")], [["$60$", "$18$"]], DEUX, cell_col=VERTF)
                             + [sous(4.68, -.15, r"$6 \times 13 = 60 + 18 = 78$")])
TRX["cours_6x13"] = (6 * 10, 6 * 3, 6 * 13)
FIGURES["cours_5x20"] = tikz(aires([(3.2, "$x$"), (1.6, "$4$")], [(1.3, "$5$")], [["$5x$", "$20$"]], DEUX,
                                   col_txt=[VERTF, VERTF], row_txt=[VERTF])
                             + [sous(4.8, -.15, r"$5x + 20 = 5(x + 4)$")])
FIGURES["cours_8x103"] = tikz(aires([(4.4, "$100$"), (.9, "$3$")], [(1.2, "$8$")], [["$800$", "$24$"]], DEUX, cell_col=VERTF)
                              + [sous(5.3, -.15, r"$8 \times 103 = 800 + 24 = 824$")])
TRX["cours_8x103"] = (8 * 100, 8 * 3, 8 * 103)


def cours_reduire():
    a, t = .55, .8
    L = []
    haut = [("$a$", a, BLEU)] * 2 + [("$3$", t, ORG)] + [("$a$", a, BLEU)] * 4
    Lb, _ = bande(0, 0, haut)
    L += Lb + [T(-.2, .225, r"$2a + 3 + 4a$", "east")]
    bas = [("$a$", a, BLEU)] * 6 + [("$3$", t, ORG)]
    Lb, xf = bande(0, -1.0, bas)
    L += Lb + [T(-.2, -.775, "regroupé", "east", VERTF)]
    L.append(accolade(0, 6 * a, -1.05, "$6a$"))
    L.append(accolade(6 * a, xf, -1.05, "$3$", ORF))
    L.append(T(xf + .15, -.775, r"$= 6a + 3$", "west", VERTF))
    TRX["cours_reduire"] = (2 + 4, 3)
    return tikz(L)


FIGURES["cours_reduire"] = cours_reduire()
FIGURES["cours_balance"] = tikz(
    balance(0, "$5$", "$5$", r"$2 \times 1 + 3 = 5$", r"$5 \times 1 = 5$", 0, r"Pour $x = 1$", r"$5 = 5$ : vraie", VERTF)
    + balance(4.75, "$7$", "$10$", r"$2 \times 2 + 3 = 7$", r"$5 \times 2 = 10$", 1, r"Pour $x = 2$", r"$7 \neq 10$ : fausse", ORF))
TRX["cours_balance"] = ((2 * 1 + 3, 5 * 1), (2 * 2 + 3, 5 * 2))


def cours_pairs():
    e, r = .36, .11
    L = []

    def pts(x0, n, c):
        return [r"\fill[%s] (%s,%s) circle (%spt);" % (c, f(x0 + i * e), f(j * e), f(r * 28.35)) for i in range(n) for j in (0, 1)]
    L += pts(0, 3, "otNavy") + pts(1.55, 2, ORF)
    L.append(T(1.18, e / 2, "$+$"))
    L.append(r"\draw[fleche] (2.25,%s) -- (2.95,%s);" % (f(e / 2), f(e / 2)))
    L += pts(3.2, 3, "otNavy") + pts(3.2 + 3 * e, 2, ORF)
    L.append(T(e, -.2, "$2p$", "north", "otNavy"))
    L.append(T(1.55 + e / 2, -.2, "$2q$", "north", ORF))
    L.append(T(3.2 + 2 * e, -.2, "$2(p + q)$", "north", VERTF))
    L.append(T(1.9, -.8, r"deux rangées égales : la somme est paire ($p = 3$, $q = 2$)", "north", "otMuted", PETIT))
    TRX["cours_pairs"] = (2 * 3 + 2 * 2, 2 * (3 + 2))
    return tikz(L)


FIGURES["cours_pairs"] = cours_pairs()

# ============================================================== 2875
FIGURES["tr2875_q5"] = tikz(
    aires([(3.0, "$10$"), (.6, "$2$")], [(1.05, "$7$")], [["$70$", "$14$"]], DEUX, cell_col=VERTF)
    + [sous(3.6, -.15, r"a) $7 \times 12 = 70 + 14 = 84$")]
    + aires([(2.5, "$5$"), (1.5, "$3$")], [(1.05, "$5$")], [["$25$", "$15$"]], [["otGreen!16", "otOrange!16"]], cell_col=VERTF, y0=-2.75)
    + [sous(4.0, -2.9, r"b) $5 \times 8 - 5 \times 3 = 40 - 15 = 25$"),
       T(4.15, -2.225, r"on enlève\\$5 \times 3$", "west", ORF)])
TRX["2875_q5"] = (7 * 10 + 7 * 2, 7 * 12, 5 * 8 - 5 * 3, 5 * (8 - 3))


def tr2875_q6():
    L = []
    rangs = [("produits", "ok", [r"$A = 4 \times (6 + 3)$", r"$E = 3(x + 2)$"]),
             ("sommes", "neutre", [r"$B = 4 \times 6 + 4 \times 3$", r"$D = 3x + 2$"]),
             ("différence", "non", [r"$C = 5 \times 8 - 5 \times 3$"])]
    for r, (lab, etat, cartes) in enumerate(rangs):
        y = -r * .8
        L.append(T(-.05, y, lab, "east", {"ok": VERTF, "neutre": "otNavy", "non": ORF}[etat]))
        for c, txt in enumerate(cartes):
            L += carte(1.75 + c * 3.45, y, txt, etat, w=3.3, h=.56)
    return tikz(L)


FIGURES["tr2875_q6"] = tr2875_q6()

# ============================================================== 2873
FIGURES["tr2873_q4"] = tikz(aires([(2.5, "$5$"), (1.5, "$3$")], [(1.3, "$4$")], [["$20$", "$12$"]], DEUX, cell_col=VERTF)
                            + [sous(4.0, -.15, r"$4 \times 8 = 32$ et $4 \times 5 + 12 = 32$")])
TRX["2873_q4"] = (4 * (5 + 3), 4 * 5 + 12)
FIGURES["tr2873_q5"] = tikz(aires([(3.0, "$x$"), (1.8, "$3$")], [(1.3, "$4$")], [["$4x$", "$12$"]], [["otSky", "otOrange!22"]])
                            + [sous(4.8, -.15, r"Tom a oublié le morceau $4 \times 3 = 12$", ORF),
                               sous(4.8, -.65, r"pour $x = 5$ : $32 \neq 23$")])
TRX["2873_q5"] = (4 * (5 + 3), 4 * 5 + 3)


# ============================================================== 2877
def tr2877_q1():
    w = .48
    L = []
    rangs = [(r"$3x + 5x$", [("$x$", w, BLEU)] * 3 + [("$x$", w, VRT)] * 5, (), r"$= 8x$"),
             (r"$6a + a$", [("$a$", w, BLEU)] * 6 + [("$a$", w, VRT)], (), r"$= 7a$"),
             (r"$9y - 4y$", [("$y$", w, BLEU)] * 5 + [("$y$", w, ORG)] * 4, (5, 6, 7, 8), r"$= 5y$")]
    for r, (lab, m, tir, res) in enumerate(rangs):
        y = -r * .85
        Lb, xf = bande(0, y, m, tirets=tir)
        L += Lb + [T(-.2, y + .225, lab, "east"), T(xf + .15, y + .225, res, "west", VERTF)]
    L.append(T(0, -2.3, "en pointillés : les $4y$ que l'on enlève", "north west", ORF, PETIT))
    TRX["2877_q1"] = (3 + 5, 6 + 1, 9 - 4)
    return tikz(L)


FIGURES["tr2877_q1"] = tr2877_q1()


def tr2877_q2():
    L = []
    haut = [("$5x$", 1.0, BLEU), ("$1$", .6, ORG), ("$2x$", 1.0, BLEU), ("$6$", .6, ORG)]
    Lb, _ = bande(0, 0, haut)
    L += Lb + [T(-.2, .225, r"$5x + 1 + 2x + 6$", "east")]
    bas = [("$5x$", 1.0, BLEU), ("$2x$", 1.0, BLEU), ("$1$", .6, ORG), ("$6$", .6, ORG)]
    Lb, xf = bande(0, -1.0, bas)
    L += Lb + [T(-.2, -.775, "regroupé", "east", VERTF)]
    L.append(accolade(0, 2.0, -1.05, "$7x$"))
    L.append(accolade(2.0, xf, -1.05, "$7$", ORF))
    L.append(T(xf + .15, -.775, r"$= 7x + 7$", "west", VERTF))
    TRX["2877_q2"] = (5 + 2, 1 + 6)
    return tikz(L)


FIGURES["tr2877_q2"] = tr2877_q2()


def tr2877_q5():
    u = .45
    a, b, c = 4, 8, 7                       # côtés x, 2x et x + 3 pour x = 4
    cx = (b * b + a * a - c * c) / (2 * b)
    cy = math.sqrt(a * a - cx * cx)
    A, B, C = (0, 0), (b * u, 0), (cx * u, cy * u)
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) -- (%s,0) -- (%s,%s) -- cycle;" % (f(B[0]), f(C[0]), f(C[1]))]
    L.append(T(B[0] / 2, -.1, r"$2x = 8$ cm", "north", VERTF))
    L.append(T(C[0] / 2 - .12, C[1] / 2 + .05, r"$x = 4$ cm", "east", VERTF))
    L.append(T((B[0] + C[0]) / 2 + .1, (B[1] + C[1]) / 2 + .1, r"$x + 3 = 7$ cm", "south west", VERTF))
    L.append(T(B[0] / 2, -.62, r"$P = 4 + 8 + 7 = 19$ cm", "north", VERTF))
    TRX["2877_q5"] = (a, b, c, a + b + c, round(math.dist(A, C) / u, 6), round(math.dist(B, C) / u, 6))
    return tikz(L)


FIGURES["tr2877_q5"] = tr2877_q5()
FIGURES["tr2877_q6"] = tikz(
    balance(0, "$7$", "$7$", r"$4 \times 1 + 3 = 7$", r"$7 \times 1 = 7$", 0, r"Pour $x = 1$", r"$7 = 7$ : vraie", VERTF)
    + balance(4.75, "$11$", "$14$", r"$4 \times 2 + 3 = 11$", r"$7 \times 2 = 14$", 1, r"Pour $x = 2$", r"$11 \neq 14$ : fausse", ORF))
TRX["2877_q6"] = ((4 + 3, 7), (4 * 2 + 3, 7 * 2))


# ============================================================== 2880
def distrib(nom, y, k, a, op, b, res):
    toks = [k, "(", a, r"{} %s {}" % op, b, ")", r"{} = " + res]
    L = [r"\node[anchor=base west,inner sep=.4pt,font=\large] (%s0) at (0,%s) {$%s$};" % (nom, f(y), toks[0])]
    for i, t in enumerate(toks[1:], 1):
        L.append(r"\node[anchor=base west,inner sep=.4pt,font=\large%s] (%s%d) at (%s%d.base east) {$%s$};"
                 % (",text=otGreenDark" if i == 6 else "", nom, i, nom, i - 1, t))
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.5mm]}] ([yshift=1pt]%s0.north) to[bend left=55] ([yshift=1pt]%s2.north);" % (VERTF, nom, nom))
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.5mm]}] ([yshift=1pt]%s0.north) to[bend left=45] ([yshift=1pt]%s4.north);" % (VERTF, nom, nom))
    return L


FIGURES["tr2880_q1"] = tikz(distrib("a", 0, "5", "x", "+", "4", "5x + 20")
                            + distrib("b", -1.15, "3", "2x", "-", "1", "6x - 3")
                            + distrib("c", -2.3, "6", "7", "-", "y", "42 - 6y"))
FIGURES["tr2880_q4"] = tikz(balance(0, "$73$", "$73$", r"$3 \times 21 + 10 = 73$", r"$7 \times 10 + 3 = 73$", 0,
                                    r"Pour $x = 10$", r"$73 = 73$ : le résultat est contrôlé", VERTF))
TRX["2880_q4"] = (3 * (2 * 10 + 1) + 10, 7 * 10 + 3)

# ============================================================== 2882
FIGURES["tr2882_q2"] = tikz(
    aires([(2.6, "$x$"), (1.5, "$3$")], [(1.0, "$5$")], [["$5x$", "$15$"]], DEUX, col_txt=[VERTF, VERTF], row_txt=[VERTF])
    + [sous(4.1, -.15, r"a) $5x + 15 = 5(x + 3)$")]
    + aires([(2.6, "$x$"), (.5, "$1$")], [(1.0, "$8$")], [["$8x$", "$8$"]], DEUX, col_txt=[VERTF, VERTF], row_txt=[VERTF], y0=-2.6)
    + [sous(3.1, -2.75, r"d) $8x + 8 = 8(x + 1)$")])
FIGURES["tr2882_q3"] = tikz(chaine_v([r"$4x + 12 + 2x + 6$", r"$6x + 18$", r"$6(x + 3)$"],
                                     [r"on réduit : $4x + 2x = 6x$ et $12 + 6 = 18$", r"on factorise par $6$"]))
TRX["2882_q3"] = (4 + 2, 12 + 6, 18 // 6)
FIGURES["tr2882_q4"] = tikz(aires([(2.6, "$2x$"), (.8, "$1$")], [(1.1, "$5$")], [["$10x$", "$5$"]], DEUX,
                                  col_txt=[VERTF, VERTF], row_txt=[VERTF])
                            + [sous(3.4, -.15, r"Hugo a oublié le morceau $5 \times 1 = 5$", ORF),
                               sous(3.4, -.65, r"$10x + 5 = 5(2x + 1)$")])


# ============================================================== 2881
def en2881():
    L = []
    for x0, quoi, prix in ((0, "un maillot", "$19$ €"), (3.3, "un short", "$11$ €")):
        L.append(r"\draw[otNavy,line width=.9pt,rounded corners=4pt,fill=otSky] (%s,0) -- (%s,0) -- (%s,-1.2) -- (%s,-1.2) -- (%s,-.6) -- cycle;"
                 % (f(x0 + .45), f(x0 + 2.7), f(x0 + 2.7), f(x0 + .45), f(x0)))
        L.append(r"\draw[otNavy,line width=.8pt,fill=white] (%s,-.6) circle (.09);" % f(x0 + .35))
        L.append(T(x0 + 1.6, -.38, quoi, c="otNavy"))
        L.append(T(x0 + 1.6, -.84, prix, c="otInk"))
    L.append(T(2.95, -1.4, r"le club en achète $12$ de chaque", "north", "otMuted"))
    return tikz(L)


FIGURES["en2881"] = en2881()
FIGURES["tr2881_q3"] = tikz(aires([(3.4, "$19$"), (1.97, "$11$")], [(1.2, "$12$")], [[r"$12 \times 19$", r"$12 \times 11$"]], DEUX)
                            + [r"\draw[cote] (.04,-.3) -- (5.33,-.3);", sous(5.37, -.36, r"$19 + 11 = 30$"),
                               sous(5.37, -.86, r"$12 \times 30 = 360$ €")])
TRX["2881_q3"] = (12 * (19 + 11), 12 * 19 + 12 * 11)
FIGURES["tr2881_q4"] = tikz(aires([(3.4, "$10$"), (1.36, "$4$")], [(1.2, "$6$")], [["$60$", "$24$"]], DEUX, cell_col=VERTF)
                            + [sous(4.76, -.15, r"Léo a écrit $4$ au lieu de $6 \times 4 = 24$", ORF),
                               sous(4.76, -.65, r"$6 \times 14 = 60 + 24 = 84$")])
TRX["2881_q4"] = (6 * 10 + 6 * 4, 6 * 14)

# ============================================================== 2874
_ega = {1: (lambda v: 2 * (v + 3), lambda v: 2 * v + 6), 2: (lambda v: 3 * (v + 4), lambda v: 3 * v + 4),
        3: (lambda v: v + v + v, lambda v: 3 * v), 4: (lambda v: 2 * v + 4, lambda v: v + 6), 5: (lambda v: 5 * v - v, lambda v: 5)}


def tableau_test(v, nums):
    lignes = [["égalité", "gauche", "droite", "pour $x = %d$" % v]]
    coul = {}
    for r, k in enumerate(nums, 1):
        g, d = _ega[k][0](v), _ega[k][1](v)
        lignes.append(["(%d)" % k, "$%d$" % g, "$%d$" % d, "vraie" if g == d else "fausse"])
        coul[(r, 3)] = VERTF if g == d else ORF
    TRX["2874_x%d" % v] = [(k, _ega[k][0](v), _ega[k][1](v)) for k in nums]
    return tikz(grille(0, 0, [1.3, 1.3, 1.3, 1.9], lignes, couleurs=coul))


FIGURES["tr2874_q1"] = tableau_test(2, [1, 2, 3, 4, 5])
FIGURES["tr2874_q2"] = tableau_test(5, [1, 3, 4])

# ============================================================== 2893
_A = lambda v: 2 * (3 * v + 4)
_B = lambda v: 6 * (v + 1) + 2
TRX["2893_q1"] = [(v, _A(v), _B(v)) for v in (2, 5)]
FIGURES["tr2893_q1"] = tikz(grille(0, 0, [1.6, 2.2, 2.2], [["nombre", "programme A", "programme B"]]
                                   + [["$%d$" % v, "$%d$" % a, "$%d$" % b] for v, a, b in TRX["2893_q1"]],
                                   couleurs={(r, c): VERTF for r in (1, 2) for c in (1, 2)}))
FIGURES["tr2893_q5"] = tikz(
    [T(-.6, 0, "A", "east", "otNavy", r"\bfseries")] + chaine("a", 0, 0, ["$0$", "$0$", "$4$", "$8$"], [r"$\times 3$", r"$+ 4$", r"$\times 2$"], verts=(3,))
    + [T(-.6, -1.0, "C", "east", "otNavy", r"\bfseries")] + chaine("c", 0, -1.0, ["$0$", "$4$", "$24$"], [r"$+ 4$", r"$\times 6$"], verts=(2,)))
TRX["2893_q5"] = (_A(0), (0 + 4) * 6)
FIGURES["tr2893_q6"] = tikz(
    [T(-.6, 0, "on remonte", "east", VERTF)] + chaine("a", 0, 0, ["$50$", "$25$", "$21$", "$7$"], [r"$\div 2$", r"$- 4$", r"$\div 3$"], verts=(3,))
    + [T(-.6, -1.0, "contrôle", "east", "otNavy")] + chaine("b", 0, -1.0, ["$7$", "$21$", "$25$", "$50$"], [r"$\times 3$", r"$+ 4$", r"$\times 2$"], verts=(3,)))
TRX["2893_q6"] = (50 // 2, 50 // 2 - 4, (50 // 2 - 4) // 3, _A(7))


# ============================================================== 2887
def en2887():
    L, X = ligne_nb(4, 12, .55, range(4, 13), range(4, 13))
    for v in (7, 8, 9):
        L.append(point(X, v, "otNavy"))
    L.append(accolade(X(7), X(9), .2, "trois entiers qui se suivent", "otNavy", dessous=False))
    return tikz(L)


FIGURES["en2887"] = en2887()
TRX["2887_q1"] = [(a, a + (a + 1) + (a + 2), 3 * (a + 1)) for a in (7, 12, 30)]
FIGURES["tr2887_q1"] = tikz(grille(0, 0, [2.7, 1.3, 2.7], [["entiers", "somme", r"$3 \times$ milieu"]]
                                   + [[r"$%d + %d + %d$" % (a, a + 1, a + 2), "$%d$" % s, r"$3 \times %d = %d$" % (a + 1, m)]
                                      for a, s, m in TRX["2887_q1"]],
                                   couleurs={(r, c): VERTF for r in (1, 2, 3) for c in (1, 2)}))


def tr2887_q4():
    L, X = ligne_nb(44, 50, .6, range(44, 51), range(44, 51))
    for v in (46, 47, 48):
        L.append(point(X, v))
    L.append(accolade(X(46), X(48), .2, r"$46 + 47 + 48 = 141$", VERTF, dessous=False))
    L.append(T(X(47), -.65, r"le milieu : $141 \div 3 = 47$", "north", VERTF))
    TRX["2887_q4"] = (141 // 3, 46 + 47 + 48)
    return tikz(L)


def tr2887_q5():
    L, X = ligne_nb(96, 104, .5, range(96, 105), [96, 99, 100, 102])
    for v in (96, 99, 102):
        L.append(point(X, v))
        L.append(T(X(v), .14, r"$3 \times %d$" % (v // 3), "south", VERTF, PETIT))
    L.append(point(X, 100, ORF))
    L.append(T(X(100), -.6, r"$100$ tombe entre $99$ et $102$ : pas un multiple de $3$", "north", ORF))
    TRX["2887_q5"] = ([v for v in range(96, 105) if v % 3 == 0], 100 % 3)
    return tikz(L)


FIGURES["tr2887_q4"] = tr2887_q4()
FIGURES["tr2887_q5"] = tr2887_q5()


# ============================================================== 2888
def tr2888_q1():
    Lb, xf = bande(0, 0, [("$x$", 2.0, BLEU), ("$x$", 2.0, BLEU), ("$3$", 1.38, ORG)])
    return tikz(Lb + [accolade(0, xf, -.05, r"$x + x + 3 = 2x + 3$")])


def tr2888_q3():
    W, H = 5.0, 1.3
    L = [r"\filldraw[fill=otGreen!10,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         T(W / 2, H + .06, "$2x + 3$", "south", "otNavy"), T(W / 2, -.06, "$2x + 3$", "north", "otNavy"),
         T(-.08, H / 2, "$5$", "east", "otNavy"), T(W + .08, H / 2, "$5$", "west", "otNavy"),
         T(W / 2, -.6, r"$P = 2 \times 5 + 2(2x + 3) = 10 + 4x + 6 = 4x + 16$", "north", VERTF)]
    return tikz(L)


FIGURES["tr2888_q1"] = tr2888_q1()
FIGURES["tr2888_q3"] = tr2888_q3()
FIGURES["tr2888_q4"] = tikz(aires([(1.6, "$4$"), (1.6, "$4$"), (1.2, "$3$")], [(1.5, "$5$")], [["$20$", "$20$", "$15$"]], TROIS, cell_col=VERTF)
                            + [sous(4.4, -.15, r"aire : $20 + 20 + 15 = 55$ m$^2$"),
                               sous(4.4, -.65, r"périmètre : $4 \times 4 + 16 = 32$ m")])
TRX["2888_q4"] = (5 * (2 * 4 + 3), 4 * 4 + 16, 2 * 5 + 2 * (2 * 4 + 3))
FIGURES["tr2888_q5"] = tikz(aires([(2.4, "$8$"), (2.4, "$8$"), (.9, "$3$")], [(1.2, "$5$")], [["$40$", "$40$", "$15$"]],
                                  [["otSky", "otSky", "otOrange!22"]], cell_col=VERTF)
                            + [sous(5.7, -.15, r"pour $x = 8$ : $40 + 40 + 15 = 95$ m$^2$, et non $2 \times 55 = 110$"),
                               sous(5.7, -.65, r"le compost ($15$ m$^2$) ne double pas", ORF)])
TRX["2888_q5"] = (5 * (2 * 8 + 3), 2 * 5 * (2 * 4 + 3))
