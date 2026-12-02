# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : programme(),
tableur(), segments(), quadrillage(), balance(), tables()). Valeurs recalculées ici ; TRX est relu par
verif_transition_268.py. Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""
from fractions import Fraction as Fr

TRX = {}
VERTF = "otGreenDark"
ORF = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TT = r"\otRegular\fontsize{9.5}{11}\selectfont"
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


def bande(x0, y, morceaux, H=.45):
    """Morceaux (étiquette, largeur, (fond, bord)) ; renvoie (lignes, x_fin)."""
    return segments(x0, y, [(e, w, c[0], c[1]) for e, w, c in morceaux], H)


def accolade(x1, x2, y, txt, c=VERTF, dessous=True):
    if dessous:
        return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,%s) -- (%s,%s) node[midway,below=5pt,text=%s,inner sep=1pt] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)
    return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (%s,%s) -- (%s,%s) node[midway,above=5pt,text=%s,inner sep=1pt] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)


def chaine(nom, x0, y, items, ops, dx=1.9, verts=(), w=.95):
    """Boîtes reliées par des flèches ; l'opération est écrite AU-DESSUS de chaque flèche (jamais sur le trait)."""
    L = []
    for k, it in enumerate(items):
        st = "boite,draw=otGreenDark,fill=otGreen!15,text=otGreenDark" if k in verts else "boite"
        L.append(r"\node[%s,minimum width=%scm] (%s%d) at (%s,%s) {%s};" % (st, f(w), nom, k, f(x0 + k * dx), f(y), it))
    for k, op in enumerate(ops):
        L.append(r"\draw[fleche] (%s%d.east) -- node[above=2pt,text=otNavy,inner sep=1pt,font=%s] {%s} (%s%d.west);" % (nom, k, PETIT, op, nom, k + 1))
    return L


def grille(x0, y0, largeurs, lignes, h=.5, couleurs=None, gauche=True):
    """Tableau : 1re ligne = en-têtes (fond bleu clair) ; gauche=True : 1re colonne aussi en bleu clair."""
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
    return L, xs


def calc(nom, tokens, y, groupes, c=VERTF):
    """Ligne de calcul en morceaux, accolades sous certains morceaux (i, j, valeur)."""
    L = [r"\node[anchor=base west,inner sep=1pt] (%s0) at (0,%s) {$%s$};" % (nom, f(y), tokens[0])]
    for i, t in enumerate(tokens[1:], 1):
        L.append(r"\node[anchor=base west,inner sep=1pt] (%s%d) at (%s%d.base east) {$%s$};" % (nom, i, nom, i - 1, t))
    for i, j, txt in groupes:
        L.append(r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] ([yshift=-2pt]%s%d.south west) -- ([yshift=-2pt]%s%d.south east) node[midway,below=4pt,text=%s,inner sep=1pt] {$%s$};"
                 % (c, nom, i, nom, j, c, txt))
    return L


def rect_mesure(x0, y0, W, H, bas, gauche, fond="otGreen!15"):
    """Rectangle et ses deux mesures, écrites à l'extérieur des côtés."""
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x0), f(y0), f(x0 + W), f(y0 + H)),
            T(x0 + W / 2, y0 + H + .06, bas, "south", "otNavy"),
            T(x0 - .08, y0 + H / 2, gauche, "east", "otNavy")]


# ============================================================== cours
def cours_barres():
    L = []
    a = 1.2
    rangs = [(r"$a + 9$", [("$a$", a, BLEU), ("$9$", .8, ORG)]),
             (r"$5 \times a = 5a$", [("$a$", a, BLEU)] * 5)]
    y = 0
    for lab, m in rangs:
        Lb, _ = bande(0, y, m)
        L += Lb + [T(-.2, y + .225, lab, "east", VERTF)]
        y -= .85
    y -= .4
    # a ÷ 3 : une bande a partagée en 3
    W = 3 * a
    L.append(r"\fill[otGreen!22] (0,%s) rectangle (%s,%s);" % (f(y), f(a), f(y + .45)))
    L.append(r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y), f(W), f(y + .45)))
    for k in (1, 2):
        L.append(r"\draw[otNavy,line width=.6pt,dashed] (%s,%s) -- (%s,%s);" % (f(k * a), f(y), f(k * a), f(y + .45)))
    L.append(accolade(0, W, y + .5, "$a$", "otNavy", dessous=False))
    L.append(accolade(0, a, y - .05, r"$a \div 3$"))
    L.append(T(-.2, y + .225, r"$a \div 3$", "east", VERTF))
    return tikz(L)


FIGURES["cours_barres"] = cours_barres()


def cartes_signe(lignes):
    L = []
    for r, ligne in enumerate(lignes):
        for c, (txt, etat) in enumerate(ligne):
            L += carte(c * 3.7, -r * .8, txt, etat, w=3.45, h=.56)
    return L


FIGURES["cours_signe_x"] = tikz(cartes_signe([
    [(r"$5 \times a = 5a$", "ok"), (r"$a \times b = ab$", "ok")],
    [(r"$2 \times (a + 1) = 2(a + 1)$", "ok"), (r"$4 \times 7 = 28$, pas $47$", "non")]]))


def cours_escalade():
    k = .08
    m = [("$15$", 15 * k, ORG)] + [("$4$", 4 * k, VRT)] * 10
    L, xf = bande(0, 0, m)
    L.append(accolade(0, 15 * k, .5, "adhésion", ORF, dessous=False))
    L.append(accolade(15 * k, xf, -.05, r"$10$ séances : $4 \times 10 = 40$"))
    L.append(T(xf + .12, .225, r"$15 + 40 = 55$ €", "west", VERTF))
    TRX["cours_escalade"] = 15 + 4 * 10
    return tikz(L)


FIGURES["cours_escalade"] = cours_escalade()

FIGURES["cours_calcul_E"] = tikz(
    calc("e", ["E = ", r"5 \times 3^2", r"{} - {}", r"2 \times 3", r"{} + 1"], 0, [(1, 1, "45"), (3, 3, "6")])
    + [T(0, -1.05, r"$E = 45 - 6 + 1 = 40$", "west", VERTF)])
TRX["cours_calcul_E"] = (5 * 3 ** 2, 2 * 3, 5 * 3 ** 2 - 2 * 3 + 1)


# ============================================================== 2854
def tr2854_q1():
    x = 1.0
    L = []
    rangs = [(r"a) $2x$", [("$x$", x, BLEU)] * 2),
             (r"c) $3x + 1$", [("$x$", x, BLEU)] * 3 + [("$1$", .4, ORG)])]
    y = 0
    for lab, m in rangs:
        Lb, _ = bande(0, y, m)
        L += Lb + [T(-.2, y + .225, lab, "east", VERTF)]
        y -= .85
    y -= .4
    W = 2.4
    L.append(r"\fill[otGreen!22] (0,%s) rectangle (%s,%s);" % (f(y), f(W / 4), f(y + .45)))
    L.append(r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y), f(W), f(y + .45)))
    for k in (1, 2, 3):
        L.append(r"\draw[otNavy,line width=.6pt,dashed] (%s,%s) -- (%s,%s);" % (f(k * W / 4), f(y), f(k * W / 4), f(y + .45)))
    L.append(accolade(0, W, y + .5, "$x$", "otNavy", dessous=False))
    L.append(accolade(0, W / 4, y - .05, r"$x \div 4$"))
    L.append(T(-.2, y + .225, r"e) $x \div 4$", "east", VERTF))
    return tikz(L)


FIGURES["tr2854_q1"] = tr2854_q1()
FIGURES["tr2854_q2"] = tikz(cartes_signe([
    [(r"$6 \times x = 6x$", "ok"), (r"$x \times 9 = 9x$", "ok")],
    [(r"$a \times b = ab$", "ok"), (r"$5 \times (x + 2) = 5(x + 2)$", "ok")],
    [(r"$1 \times y = y$", "ok"), (r"$4 \times 7 = 28$, pas $47$", "non")]]))
TRX["2854_q2"] = 4 * 7

# ============================================================== 2861
_v2861 = [(r"$A = 3x + 5$", r"$3 \times 4 + 5$", 3 * 4 + 5), (r"$B = x^2 + 2$", r"$4^2 + 2$", 4 ** 2 + 2),
          (r"$C = 2(x - 1)$", r"$2 \times (4 - 1)$", 2 * (4 - 1)), (r"$D = 5x^2$", r"$5 \times 4^2$", 5 * 4 ** 2)]
TRX["2861_q1"] = tuple(v for _, _, v in _v2861)
_l = [["expression", r"$x$ remplacé par $4$", "résultat"]] + [[a, b, "$%d$" % v] for a, b, v in _v2861]
FIGURES["tr2861_q1"] = tikz(grille(0, 0, [2.5, 3.1, 1.6], _l, couleurs={(r, 2): VERTF for r in range(1, 5)})[0])

TRX["2861_q4"] = ((3 * 4 + 5, 4 ** 2 + 1), (3 * 2 + 5, 2 ** 2 + 1))
FIGURES["tr2861_q4"] = tikz(
    balance(0, r"$17$", r"$17$", r"gauche : $3 \times 4 + 5 = 17$", r"droite : $4^2 + 1 = 17$", 0,
            r"Pour $x = 4$", r"$17 = 17$ : vraie", VERTF)
    + balance(4.75, r"$11$", r"$5$", r"gauche : $3 \times 2 + 5 = 11$", r"droite : $2^2 + 1 = 5$", -1,
              r"Pour $x = 2$", r"$11 \neq 5$ : fausse", ORF))

# ============================================================== 2852
TRX["2852_q2"] = [2 * n + 1 for n in range(1, 6)]
_l = [["Étape"] + ["$%d$" % n for n in range(1, 6)], ["Allumettes"] + ["$%d$" % v for v in TRX["2852_q2"]]]


def tr2852_q2():
    L, xs = grille(0, 0, [2.0] + [.9] * 5, _l, couleurs={(1, c): VERTF for c in range(1, 6)})
    for c in range(1, 5):
        a, b = (xs[c] + xs[c + 1]) / 2, (xs[c + 1] + xs[c + 2]) / 2
        L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (%s,-1.05) to[bend right=55] node[midway,below=1pt,text=%s,font=%s,inner sep=1pt] {$+2$} (%s,-1.05);" % (VERTF, f(a + .08), VERTF, PETIT, f(b - .08)))
    return tikz(L)


FIGURES["tr2852_q2"] = tr2852_q2()


def tr2852_q5():
    k = .1
    L = []
    rangs = [("étape $10$", [("", k, ORG), ("$20$", 20 * k, VRT)], r"$= 21$", VERTF),
             ("étape $20$", [("", k, ORG), ("$40$", 40 * k, VRT)], r"$= 41$", VERTF),
             (r"$2 \times 21$", [("", k, ORG), ("$20$", 20 * k, VRT), ("", k, ORG), ("$20$", 20 * k, VRT)], r"$= 42$", ORF)]
    y = 0
    for lab, m, res, c in rangs:
        Lb, xf = bande(0, y, m)
        L += Lb + [T(-.2, y + .225, lab, "east", "otInk"), T(xf + .12, y + .225, res, "west", c)]
        x = 0
        for e, w, col in m:
            if col is ORG:
                L.append(T(x + w / 2, y + .47, "$1$", "south", ORF, PETIT))
            x += w
        y -= 1.0
    L.append(T(2.15, y + .78, "la 1re allumette serait comptée deux fois", "north", ORF))
    TRX["2852_q5"] = (2 * 10 + 1, 2 * 20 + 1, 2 * (2 * 10 + 1))
    return tikz(L)


FIGURES["tr2852_q5"] = tr2852_q5()

# ============================================================== 2856
_c, _L, _l2, _a, _b = 6, Fr(17, 2), 4, 7, Fr(7, 2)
TRX["2856_q3"] = (4 * _c, _c ** 2, 2 * _L + 2 * _l2, _L * _l2, 3 * _a, 6 * _b)
_l = [["figure", "périmètre", "aire"],
      [r"carré", r"$4 \times 6 = 24$ cm", r"$6^2 = 36$ cm$^2$"],
      [r"rectangle", r"$2 \times 8{,}5 + 2 \times 4 = 25$ cm", r"$8{,}5 \times 4 = 34$ cm$^2$"],
      [r"triangle", r"$3 \times 7 = 21$ cm", ""],
      [r"hexagone", r"$6 \times 3{,}5 = 21$ cm", ""]]
FIGURES["tr2856_q3"] = tikz(grille(0, 0, [1.8, 4.5, 2.6], _l, couleurs={(r, c): VERTF for r in range(1, 5) for c in (1, 2)})[0])


def tr2856_q4():
    u = .3
    L = quadrillage(0, 0, 4, 4, u, "otGreen!15")
    L.append(T(2 * u, -.12, r"$c = 4$ : $4c = 16$\\$c^2 = 16$ : vraie", "north", VERTF))
    x0 = 4 * u + 2.0
    L += quadrillage(x0, 0, 6, 6, u, "otOrange!14")
    L.append(T(x0 + 3 * u, -.12, r"$c = 6$ : $4c = 24$\\$c^2 = 36$ : fausse", "north", ORF))
    TRX["2856_q4"] = ((4 * 4, 4 ** 2), (4 * 6, 6 ** 2))
    return tikz(L)


FIGURES["tr2856_q4"] = tr2856_q4()

# ============================================================== 2853
FIGURES["tr2853_q1"] = tikz(
    [T(-.75, 0, "A", "east", "otNavy", r"\bfseries")] + chaine("a", 0, 0, ["$5$", "$20$", "$23$"], [r"$\times 4$", r"$+ 3$"], verts=(2,))
    + [T(-.75, -1.0, "B", "east", "otNavy", r"\bfseries")] + chaine("b", 0, -1.0, ["$5$", "$8$", "$32$"], [r"$+ 3$", r"$\times 4$"], verts=(2,)))
FIGURES["tr2853_q2"] = tikz(
    [T(-.75, 0, "A", "east", "otNavy", r"\bfseries")] + chaine("a", 0, 0, ["$2{,}5$", "$10$", "$13$"], [r"$\times 4$", r"$+ 3$"], verts=(2,))
    + [T(-.75, -1.0, "B", "east", "otNavy", r"\bfseries")] + chaine("b", 0, -1.0, ["$2{,}5$", "$5{,}5$", "$22$"], [r"$+ 3$", r"$\times 4$"], verts=(2,)))
TRX["2853_q12"] = (5 * 4 + 3, (5 + 3) * 4, Fr(5, 2) * 4 + 3, (Fr(5, 2) + 3) * 4)
FIGURES["tr2853_q4"] = tikz(
    chaine("a", 0, 0, ["$x$", "$5x$", "$5x - 2$"], [r"$\times 5$", r"$- 2$"], dx=2.0, verts=(2,), w=1.3)
    + chaine("b", 0, -1.0, ["$x$", "$x - 2$", "$5(x - 2)$"], [r"$- 2$", r"$\times 5$"], dx=2.0, verts=(2,), w=1.3))
FIGURES["tr2853_q5"] = tikz(
    chaine("a", 0, 0, ["$x$", "$x^2$", "$x^2 + 6$"], [r"$\times x$", r"$+ 6$"], dx=2.0, verts=(2,), w=1.3)
    + chaine("b", 0, -1.0, ["$1{,}5$", "$2{,}25$", "$8{,}25$"], [r"$\times 1{,}5$", r"$+ 6$"], dx=2.0, verts=(2,), w=1.3))
TRX["2853_q5"] = (Fr(3, 2) ** 2, Fr(3, 2) ** 2 + 6)


# ============================================================== 2859
def tr2859_q1():
    haut = ["$3$", r"$\times$", "$x$", "$+$", "$4$"]
    bas = ["3", "*", "A2", "+", "4"]
    xs = [0, .6, 1.25, 1.9, 2.5]
    L = [T(x, 0, s) for x, s in zip(xs, haut)]
    L.append(r"\draw[otNavy,line width=.7pt,rounded corners=2pt,fill=white] (-.75,-1.45) rectangle (2.85,-.95);")
    L.append(T(-.45, -1.2, "=", c="otNavy", font=TT))
    for x, s, i in zip(xs, bas, range(5)):
        L.append(T(x, -1.2, s, c=(ORF if i == 1 else VERTF if i == 2 else "otInk"), font=TT))
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (.6,-.25) -- (.6,-.92);" % ORF)
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (1.25,-.25) -- (1.25,-.92);" % VERTF)
    L.append(T(3.15, -.15, r"$x$ est dans la cellule A2", "west", VERTF))
    L.append(T(3.15, -.65, r"le signe $\times$ s'écrit *", "west", ORF))
    L.append(T(3.15, -1.2, "une formule commence par =", "west", "otNavy"))
    return tikz(L)


FIGURES["tr2859_q1"] = tr2859_q1()


def tr2859_q3():
    L = []
    h = .5
    for k in range(4):
        y = -k * h
        fond = "otGreen!22" if k == 3 else "white"
        L.append(r"\filldraw[fill=%s,draw=otMuted!80,line width=.6pt] (0,%s) rectangle (2.3,%s);" % (fond, f(y), f(y - h)))
        L.append(T(-.12, y - h / 2, "B%d" % (k + 2), "east", "otNavy", TT))
        L.append(T(1.15, y - h / 2, r"=3*A\textcolor{%s}{%d}+4" % (VERTF if k == 3 else "otInk", k + 2), c="otInk", font=TT))
    L.append(r"\draw[otNavy,line width=1.4pt] (0,%s) rectangle (2.3,%s);" % (f(-3 * h), f(-4 * h)))
    L.append(r"\draw[fleche] (2.65,-.1) -- (2.65,-1.9);")
    L.append(T(2.85, -1.0, r"on recopie vers le bas :\\le numéro de ligne\\augmente de $1$", "west", "otNavy"))
    return tikz(L)


FIGURES["tr2859_q3"] = tr2859_q3()
TRX["2859_q3"] = "=3*A%d+4" % (2 + 3)
FIGURES["tr2859_q6"] = tikz(
    carte(0, 0, "=3A2+4", "non", w=2.2) + [T(0, -.38, r"le * manque :\\le tableur refuse", "north", ORF)]
    + carte(3.2, 0, "=3*A2+4", "ok", w=2.2) + [T(3.2, -.38, r"formule correcte :\\elle calcule $3x + 4$", "north", VERTF)])


# ============================================================== 2872
def en2872():
    L = []
    for x0, titre, lignes in ((0, "Tarif Libre", [r"$5$ € l'entrée"]),
                              (3.6, "Tarif Carte", [r"carte : $12$ € par an", r"puis $3$ € l'entrée"])):
        L.append(r"\draw[otNavy,line width=.9pt,rounded corners=4pt,fill=otSky] (%s,0) rectangle (%s,-1.75);" % (f(x0), f(x0 + 3.1)))
        L.append(r"\draw[otNavy,line width=.6pt] (%s,-.55) -- (%s,-.55);" % (f(x0), f(x0 + 3.1)))
        L.append(T(x0 + 1.55, -.275, titre, c="otNavy", font=r"\bfseries"))
        for i, s in enumerate(lignes):
            L.append(T(x0 + 1.55, -.95 - i * .45, s))
    return tikz(L)


FIGURES["en2872"] = en2872()


def tr2872_q1():
    k = .2
    L = []
    for y, lab, m, res in ((0, "Libre", [("$5$", 5 * k, VRT)] * 4, r"$= 20$ €"),
                           (-.85, "Carte", [("$12$", 12 * k, ORG)] + [("$3$", 3 * k, VRT)] * 4, r"$= 24$ €")):
        Lb, xf = bande(0, y, m)
        L += Lb + [T(-.2, y + .225, lab, "east", "otNavy"), T(xf + .12, y + .225, res, "west", VERTF)]
    L.append(T(0, -1.2, r"pour $4$ entrées ($1$ case verte = $1$ entrée)", "north west", "otMuted", PETIT))
    TRX["2872_q1"] = (5 * 4, 12 + 3 * 4)
    return tikz(L)


FIGURES["tr2872_q1"] = tr2872_q1()
FIGURES["tr2872_q4"] = tikz(balance(0, r"$30$", r"$30$", r"Libre : $5 \times 6 = 30$", r"Carte : $3 \times 6 + 12 = 30$", 0,
                                    r"Pour $n = 6$", r"$30 = 30$ : même prix", VERTF))
TRX["2872_q4"] = (5 * 6, 3 * 6 + 12)


def tr2872_q6():
    k = .06
    L = []
    Lb, x1 = bande(0, 0, [(r"$15 \times 5 = 75$", 75 * k, ORG)])
    L += Lb + [T(-.2, .225, "Libre", "east", "otNavy")]
    Lb, x2 = bande(0, -.85, [("$12$", 12 * k, ORG), (r"$15 \times 3 = 45$", 45 * k, VRT)])
    L += Lb + [T(-.2, -.625, "Carte", "east", "otNavy"), T(x1 + .12, -.625, r"$12 + 45 = 57$", "west", VERTF)]
    L.append(r"\draw[%s,line width=.8pt,dashed] (%s,-.85) rectangle (%s,-.4);" % (ORF, f(x2), f(x1)))
    L.append(accolade(x2, x1, -.9, r"économie : $75 - 57 = 18$ €"))
    TRX["2872_q6"] = (15 * 5, 12 + 15 * 3, 15 * 5 - (12 + 15 * 3))
    return tikz(L)


FIGURES["tr2872_q6"] = tr2872_q6()

# ============================================================== 2866
FIGURES["tr2866_q5"] = tikz(
    [T(-.6, 0, "étape", "east", "otNavy")] + chaine("a", 0, 0, ["$n$", "$4n$", "$4n + 4$"], [r"$\times 4$", r"$+ 4$"], dx=2.0, w=1.2)
    + [T(-.6, -1.0, "on remonte", "east", VERTF)] + chaine("b", 0, -1.0, ["$64$", "$60$", "$15$"], [r"$- 4$", r"$\div 4$"], dx=2.0, verts=(2,), w=1.2))
TRX["2866_q5"] = (64 - 4, (64 - 4) // 4, 4 * 15 + 4)


def tr2866_q6():
    L, X = ligne_nb(42, 58, .36, range(42, 59), [44, 48, 52, 56])
    for v, n in ((44, 10), (48, 11), (52, 12), (56, 13)):
        L.append(r"\fill[%s] (%s,0) circle (2.2pt);" % (VERTF, f(X(v))))
        L.append(T(X(v), .14, r"étape $%d$" % n, "south", VERTF, PETIT))
    L.append(r"\fill[%s] (%s,0) circle (2.2pt);" % (ORF, f(X(50))))
    L.append(T(X(50), -.12, "$50$", "north", ORF, PETIT))
    L.append(T(X(50), -.6, "aucune étape", "north", ORF))
    TRX["2866_q6"] = [4 * n + 4 for n in range(10, 14)]
    return tikz(L)


# ============================================================== 2867
def tr2867_q4():
    L = tables(3, .7, 0, "corrige")
    L.append(T(1.05, -.45, r"en comptant : $8$ chaises", "north", VERTF))
    L += carte(4.85, .6, r"programme du cuisinier :\\$(3 + 2) \times 2 = 10$", "non", w=4.3, h=.95)
    L.append(T(4.85, .0, r"$10 \neq 8$ : il est faux", "north", ORF))
    TRX["2867_q4"] = ((3 + 2) * 2, 2 * 3 + 2)
    return tikz(L)


FIGURES["tr2867_q4"] = tr2867_q4()
FIGURES["tr2867_q5"] = tikz(tableur(["A", "B"], [["Tables", "Chaises"], ["$30$", "$62$"]], [1.7, 1.9], active=(2, 1),
                                    barre=("B2", "=2*A2+2"), vert={(2, 1), "barre"}))
TRX["2867_q5"] = 2 * 30 + 2
FIGURES["tr2867_q7"] = tikz(
    [T(-.6, 0, "tables", "east", "otNavy")] + chaine("a", 0, 0, ["$n$", "$2n$", "$2n + 2$"], [r"$\times 2$", r"$+ 2$"], dx=2.0, w=1.2)
    + [T(-.6, -1.0, "on remonte", "east", VERTF)] + chaine("b", 0, -1.0, ["$50$", "$48$", "$24$"], [r"$- 2$", r"$\div 2$"], dx=2.0, verts=(2,), w=1.2))
TRX["2867_q7"] = (50 - 2, (50 - 2) // 2, 2 * 24 + 2)


# ============================================================== 2868
def tr2868_q5():
    u = .3
    L = rect_mesure(0, 0, 11 * u, 6 * u, r"$x + 5 = 11$ m", r"$x = 6$ m")
    L.append(T(11 * u / 2, -.12, r"$P = 2 \times 6 + 2 \times 11 = 34$ m", "north", VERTF))
    TRX["2868_q5"] = 2 * 6 + 2 * 11
    return tikz(L)


def tr2868_q6():
    u = .3
    L = quadrillage(0, 0, 10, 5, u, "otGreen!15")
    L.append(T(10 * u / 2, 5 * u + .06, r"$10$ m", "south", "otNavy"))
    L.append(T(-.08, 5 * u / 2, r"$5$ m", "east", "otNavy"))
    L.append(T(10 * u + .25, 1.4, r"aire : $5 \times 10 = 50$ m$^2$\\($50$ carreaux)", "west", VERTF))
    L.append(T(10 * u + .25, .05, r"périmètre :\\$2 \times 5 + 2 \times 10 = 30$ m", "west", ORF))
    TRX["2868_q6"] = (5 * 10, 2 * 5 + 2 * 10)
    return tikz(L)


FIGURES["tr2868_q5"] = tr2868_q5()
FIGURES["tr2868_q6"] = tr2868_q6()


# ---------------------------------------------------------------- droite graduée (en dernier : utilise T)
def ligne_nb(a, b, u, ticks, labels, y=0.0):
    X = lambda v: (v - a) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,%s) -- (%s,%s);" % (f(y), f(X(b) + .4), f(y))]
    for v in ticks:
        L.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .07), f(X(v)), f(y + .07)))
    for v in labels:
        L.append(T(X(v), y - .12, "$%s$" % v, "north", "otMuted", PETIT))
    return L, X


FIGURES["tr2866_q6"] = tr2866_q6()
