# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : division(),
oeuf(), tikz()). Toutes les valeurs sont recalculées ici ; TRX est relu par verif_transition_262.py.
Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""
from sympy import divisors as _divs

TRX = {}
ORANGE = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def carte(x, y, txt, etat="neutre", w=.62, h=.55):
    """Petite carte centrée en (x, y) : neutre (bleu), ok (vert), non (orange), gris."""
    st = {"neutre": ("otNavy", "otSky", "otInk"), "ok": (VERT, "otGreen!22", VERT),
          "non": (ORANGE, "otOrange!14", ORANGE), "gris": ("otMuted!60", "white", "otMuted")}[etat]
    return [r"\draw[%s,line width=.75pt,rounded corners=2.5pt,fill=%s] (%s,%s) rectangle (%s,%s);"
            % (st[0], st[1], f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2)),
            T(x, y, txt, c=st[2])]


def tableau(entetes, lignes, larg, h=.5, couleurs=None):
    """couleurs[(i, j)] = 'ok' / 'non' pour colorer une cellule de valeur."""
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
            c = VERT if e == "ok" else (ORANGE if e == "non" else ("otMuted" if e == "gris" else "otInk"))
            L.append(T((X[j] + X[j + 1]) / 2, -(i + 1.5) * h, v, c=c, font=FT))
    return L, X[-1], -n * h


def chiffres(nombre, d=.62, w=.52, h=.62):
    """Les chiffres d'un nombre dans des cases (comme cours_criteres)."""
    L = []
    for i, c in enumerate(str(nombre)):
        x = i * d
        L += [r"\draw[otNavy!60,line width=.6pt,fill=otSky] (%s,0) rectangle (%s,%s);" % (f(x), f(x + w), f(h)),
              r"\node[text=otInk,font=\large] at (%s,%s) {$%s$};" % (f(x + w / 2), f(h / 2), c)]
    return L


def diviseurs_communs(a, b, nom, pas=.62):
    """Deux rangées de diviseurs ; les diviseurs communs sur fond vert."""
    da, db = list(_divs(a)), list(_divs(b))
    com = sorted(set(da) & set(db))
    TRX[nom] = (da, db, com)
    L = []
    for r, (n, ds) in enumerate(((a, da), (b, db))):
        y = -r * 1.25
        L.append(T(0, y + .42, "diviseurs de $%d$" % n, "south west", "otNavy"))
        for k, dv in enumerate(ds):
            L += carte(.3 + k * pas, y, "$%d$" % dv, "ok" if dv in com else "neutre", w=pas - .08)
    L.append(T(0, -1.25 - .45, "en vert : les diviseurs communs", "north west", VERT))
    return tikz(L)


# ============================================================== 2731 : division euclidienne
def paquet_de_plus():
    L = []
    for i in range(8):
        L.append(r"\fill[%s] (%s,0) circle (3.8pt);" % ("otNavy" if i < 6 else "otOrange", f(i * .4)))
    L.append(r"\draw[%s,line width=.8pt,rounded corners=4pt] (-.22,-.25) rectangle (%s,.25);" % (VERT, f(5 * .4 + .22)))
    L += [T(1.0, .3, "encore un paquet de $6$", "south", VERT), T(3.05, 0, "reste $2$", "west", ORANGE),
          T(1.4, -.42, r"$254 = 6 \times 41 + 8$ : le reste $8$ dépasse $6$", "north", ORANGE),
          T(1.4, -.95, r"$254 = 6 \times 42 + 2$, avec $2 < 6$", "north", VERT)]
    return tikz(L)


FIGURES["tr2731_q4"] = paquet_de_plus()
TRX["2731"] = (divmod(254, 6), divmod(260, 6), divmod(347, 9))


def meme_reste():
    u, a0 = .55, 250
    X = lambda v: (v - a0) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(X(263))]
    for v in range(250, 263):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (f(X(v)), f(X(v))))
    for v, k in ((252, 42), (258, 43)):
        L += [r"\draw[%s,line width=1.2pt] (%s,-.14) -- (%s,.14);" % (VERT, f(X(v)), f(X(v))),
              T(X(v), -.2, "$%d$" % v, "north", VERT), T(X(v), -.62, r"$6 \times %d$" % k, "north", VERT)]
    for v in (254, 260):
        L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(X(v))), T(X(v), -.2, "$%d$" % v, "north", ORANGE)]
    L += [r"\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (%s,.15) to[out=60,in=120] (%s,.15);" % (f(X(254)), f(X(260))),
          T((X(254) + X(260)) / 2, .95, "$+ 6$ : un paquet de plus", "south", "otNavy"),
          T(X(256), -1.15, r"$260 = 6 \times 43 + 2$ : même reste $2$", "north", "otInk")]
    return tikz(L)


FIGURES["tr2731_q5"] = meme_reste()

# ============================================================== 2726 : multiples et diviseurs
def rect42():
    u = .3
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(7 * u), f(6 * u)),
         r"\draw[otNavy!40,line width=.3pt] (0,0) grid[step=%s] (%s,%s);" % (f(u), f(7 * u), f(6 * u)),
         r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(7 * u), f(6 * u)),
         r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (0,%s) -- (%s,%s) node[midway,above=5pt,text=otInk] {$7$};" % (f(6 * u + .1), f(7 * u), f(6 * u + .1)),
         r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (-.1,0) -- (-.1,%s) node[midway,left=5pt,text=otInk] {$6$};" % f(6 * u),
         T(7 * u + .35, 6 * u - .1, r"$42 = 6 \times 7$", "north west"),
         T(7 * u + .35, 6 * u - .7, "$42$ est un multiple de $6$ et de $7$", "north west", VERT),
         T(7 * u + .35, 6 * u - 1.2, "$6$ et $7$ sont des diviseurs de $42$", "north west", VERT)]
    return tikz(L)


FIGURES["tr2726_q1"] = rect42()


def multiples8():
    u = .13
    X = lambda v: (v - 46) * u
    m8 = [v for v in range(50, 101) if v % 8 == 0]
    TRX["2726_m8"] = m8
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(X(106))]
    for v in (50, 100):
        L += [r"\draw[otNavy,line width=1pt] (%s,-.16) -- (%s,.16);" % (f(X(v)), f(X(v))), T(X(v), -.22, "$%d$" % v, "north", "otNavy")]
    for v in (48, 104):
        L += [r"\fill[otMuted] (%s,0) circle (2pt);" % f(X(v)), T(X(v), .14, "$%d$" % v, "south", "otMuted", PETIT)]
    for v in m8:
        L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(X(v))), T(X(v), .14, "$%d$" % v, "south", VERT)]
    L.append(T(X(75), -.75, r"de $8$ en $8$ : $8 \times 7 = 56$ jusqu'à $8 \times 12 = 96$", "north", "otInk"))
    return tikz(L)


FIGURES["tr2726_q2"] = multiples8()
FIGURES["tr2726_q3"] = division(100, 7, "corrige")
TRX["2726"] = (divmod(91, 7), divmod(100, 7))

# ============================================================== 2730 : critères de divisibilité
NOMBRES_2730 = [360, 1245, 2718, 5116]
DIV_2730 = [2, 3, 4, 5, 9, 10]
TRX["2730"] = {n: [n % d == 0 for d in DIV_2730] for n in NOMBRES_2730}
lignes, coul = [], {}
for i, n in enumerate(NOMBRES_2730):
    ligne = [r"$%s$" % ("{:,}".format(n).replace(",", r"\,"))]
    for j, d_ in enumerate(DIV_2730, 1):
        ok = n % d_ == 0
        ligne.append("oui" if ok else "non")
        coul[(i, j)] = "ok" if ok else "gris"
    lignes.append(ligne)
L, W, H = tableau(["divisible par", "$2$", "$3$", "$4$", "$5$", "$9$", "$10$"], lignes, [2.2] + [.95] * 6, couleurs=coul)
FIGURES["tr2730_q1"] = tikz(L)


def crit2718():
    L = chiffres(2718)
    d, w = .62, .52
    L += [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=5pt,mirror}] (%s,-.15) -- (%s,-.15);" % (ORANGE, f(2 * d), f(3 * d + w)),
          T(2 * d - .3, -.45, r"$18 = 4 \times 4 + 2$ : pas divisible par $4$", "north west", ORANGE),
          r"\draw[%s,line width=1.3pt] (%s,-.05) rectangle (%s,.67);" % (VERT, f(3 * d - .05), f(3 * d + w + .05)),
          T(3 * d + w + .25, .31, "se termine par $8$ :\\\\pair", "west", VERT)]
    return tikz(L)


FIGURES["tr2730_q2"] = crit2718()


def crit180():
    L = chiffres(180)
    d, w = .62, .52
    L += [r"\draw[otNavy,line width=.7pt,decorate,decoration={brace,amplitude=5pt}] (0,.78) -- (%s,.78);" % f(2 * d + w),
          T(-.1, 1.05, "$1 + 8 + 0 = 9$ : divisible par $9$", "south west", "otNavy"),
          r"\draw[%s,line width=1.3pt] (%s,-.05) rectangle (%s,.67);" % (VERT, f(2 * d - .05), f(2 * d + w + .05)),
          T(2 * d + w + .25, .31, "se termine par $0$ :\\\\divisible par $2$ et par $5$", "west", VERT)]
    TRX["2730_min"] = min(n for n in range(100, 1000) if n % 2 == 0 and n % 5 == 0 and n % 9 == 0)
    return tikz(L)


FIGURES["tr2730_q3"] = crit180()

# ============================================================== 2738 : rectangles d'aire 36
def perimetres():
    dims = [(l, 36 // l) for l in range(1, 7) if 36 % l == 0]
    per = [2 * (a + b) for a, b in dims]
    TRX["2738"] = (dims, per)
    L, k = [], .035
    for i, ((a, b), p) in enumerate(zip(dims, per)):
        x = i * 1.15
        bon = p == min(per)
        L += [r"\fill[%s] (%s,0) rectangle (%s,%s);" % ("otGreen!30" if bon else "otNavy!18", f(x), f(x + .7), f(p * k)),
              r"\draw[%s,line width=.7pt] (%s,0) rectangle (%s,%s);" % (VERT if bon else "otNavy", f(x), f(x + .7), f(p * k)),
              T(x + .35, p * k + .05, "$%d$" % p, "south", VERT if bon else "otInk"),
              T(x + .35, -.1, r"$%d \times %d$" % (a, b), "north", "otInk")]
    L.append(T(2.65, -.7, "périmètres en cm : le carré $6 \\times 6$ a le plus petit", "north", VERT))
    return tikz(L)


FIGURES["tr2738_q3"] = perimetres()


def bande37():
    u = .2
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(37 * u), f(u)),
         r"\draw[otNavy!40,line width=.3pt] (0,0) grid[step=%s] (%s,%s);" % (f(u), f(37 * u), f(u)),
         r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(37 * u), f(u)),
         r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (0,%s) -- (%s,%s) node[midway,above=5pt,text=otInk] {$37$ cm};" % (f(u + .1), f(37 * u), f(u + .1)),
         T(37 * u / 2, -.15, r"un seul rectangle : $1 \times 37$ ; $37$ est premier", "north", VERT)]
    TRX["2738_37"] = [d_ for d_ in range(1, 38) if 37 % d_ == 0]
    return tikz(L)


FIGURES["tr2738_q4"] = bande37()


def rect36():
    u = .3
    L = []
    for x0, (l, h) in ((0, (9, 4)), (3.75, (4, 9))):
        L += [r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + l * u), f(h * u)),
              r"\draw[otNavy!40,line width=.3pt] (%s,0) grid[step=%s] (%s,%s);" % (f(x0), f(u), f(x0 + l * u), f(h * u)),
              r"\draw[otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + l * u), f(h * u)),
              T(x0 + l * u / 2, -.1, r"$%d$ cm" % l, "north"),
              T(x0 - .08, h * u / 2, r"$%d$ cm" % h, "east") if x0 == 0 else T(x0 + l * u + .08, h * u / 2, r"$%d$ cm" % h, "west")]
    L += [T(3.25, .6, "$=$", c="otNavy"), T(2.6, -.75, "le même rectangle, tourné : $36$ carreaux de $1$ cm²", "north", "otNavy")]
    return tikz(L)


FIGURES["en2738"] = rect36()

# ============================================================== 2737 : chiffre manquant
CASE = r"\,\framebox[.62em]{\rule{0pt}{.82em}}\,"   # la case du chiffre manquant (\square n'existe pas ici)
FIGURES["en2737"] = tikz(carte(0, 0, r"$4$" + CASE + "$2$", w=1.3, h=.7) + carte(1.8, 0, r"$57$" + CASE, w=1.3, h=.7)
                         + carte(3.6, 0, r"$2$" + CASE + "$5$", w=1.3, h=.7))


def cartes_4x2():
    L, res = [], []
    for i, c in enumerate(range(10)):
        n = 400 + 10 * c + 2
        if (4 + c + 2) % 3 == 0:
            res.append(n)
    TRX["2737_q1"] = res
    for i, n in enumerate(res):
        s = sum(map(int, str(n)))
        x = i * 1.75
        L += carte(x, 0, "$%d$" % n, "ok", w=1.25, h=.62)
        L.append(T(x, -.45, "somme $%d$" % s, "north", VERT))
        if s % 9 == 0:
            L.append(T(x, .4, "et par $9$", "south", VERT))
    L.append(T(2.6, -1.05, "somme des chiffres multiple de $3$ : divisible par $3$", "north", "otInk"))
    return tikz(L)


FIGURES["tr2737_q1"] = cartes_4x2()


def cartes_57():
    L = []
    bons = [70 + c for c in range(10) if (70 + c) % 4 == 0]
    TRX["2737_q2"] = (bons, [570 + c for c in range(10) if (570 + c) % 12 == 0])
    for c in range(10):
        L += carte(c * .72, 0, "$7%d$" % c, "ok" if (70 + c) in bons else "gris", w=.6)
    L.append(T(3.25, .4, "les deux derniers chiffres divisibles par $4$ : $72$ et $76$", "south", VERT))
    for x, n in ((1.2, 572), (4.6, 576)):
        s = sum(map(int, str(n)))
        e = "ok" if s % 3 == 0 else "non"
        L += carte(x, -1.05, "$%d$" % n, e, w=1.1, h=.6)
        L.append(T(x, -1.45, "somme $%d$%s" % (s, " : divisible par $3$" if e == "ok" else " : non"), "north", VERT if e == "ok" else ORANGE))
    return tikz(L)


FIGURES["tr2737_q2"] = cartes_57()

# ============================================================== 2728 : nombres premiers
L, W, H = tableau(["nombre", "décomposition", "premier ?"],
                  [["$51$", r"$51 = 3 \times 17$", "non"], ["$57$", r"$57 = 3 \times 19$", "non"],
                   ["$91$", r"$91 = 7 \times 13$", "non"], ["$97$", r"ni $2$, ni $3$, ni $5$, ni $7$", "oui"]],
                  [1.7, 3.6, 2.0], couleurs={(0, 2): "non", (1, 2): "non", (2, 2): "non", (3, 2): "ok"})
FIGURES["tr2728_q3"] = tikz(L + [T(W / 2, H - .15, r"pour $97$, on s'arrête à $7$ : $11 \times 11 = 121 > 97$", "north", "otInk")])
TRX["2728"] = ([n for n in (51, 57, 91, 97) if all(n % k for k in range(2, n))], 51 // 3, 57 // 3, 91 // 7)


def impairs():
    from sympy import isprime as _p
    L = []
    for i, n in enumerate(range(1, 22, 2)):
        x = i * .74
        e = "gris" if n == 1 else ("ok" if _p(n) else "non")
        L += carte(x, 0, "$%d$" % n, e, w=.6)
        if e == "non":
            k = min(d_ for d_ in range(2, n) if n % d_ == 0)
            L.append(T(x, -.38, r"$%d \times %d$" % (k, n // k), "north", ORANGE, PETIT))
    L.append(T(3.7, .42, "les nombres impairs de $1$ à $21$ : en vert, les premiers", "south", "otInk"))
    TRX["2728_impairs"] = [n for n in range(1, 22, 2) if not _p(n) and n > 1]
    return tikz(L)


FIGURES["tr2728_q4"] = impairs()

# ============================================================== 2729 : œufs
def sept_boites():
    e = .26
    lb, hb = 3 * e + .14, 2 * e + .14
    L = []
    for s in range(7):
        x0 = s * (lb + .16)
        plein = s < 6
        L.append(r"\draw[%s,line width=.7pt,rounded corners=2pt,fill=%s] (%s,0) rectangle (%s,%s);"
                 % (VERT if plein else ORANGE, "otGreen!12" if plein else "otOrange!8", f(x0), f(x0 + lb), f(hb)))
        for i in range(6):
            r, k = divmod(i, 3)
            x, y = x0 + .07 + e / 2 + k * e, .07 + e / 2 + r * e
            if plein or i < 2:
                L.append(r"\draw[otOrange!80!black,line width=.5pt,fill=otOrange!18] (%s,%s) ellipse (0.085 and 0.105);" % (f(x), f(y)))
            else:
                L.append(r"\draw[otMuted,line width=.5pt,fill=white] (%s,%s) circle (0.09);" % (f(x), f(y)))
    x7 = 6 * (lb + .16)
    L += [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (0,-.1) -- (%s,-.1);" % (VERT, f(6 * (lb + .16) - .16)),
          T(3 * (lb + .16) - .08, -.4, "$6$ boîtes pleines", "north", VERT),
          T(x7 + lb, -.55, "$7$e boîte :\\\\$4$ places vides", "north east", ORANGE)]
    return tikz(L)


FIGURES["tr2729_q3"] = sept_boites()
FIGURES["tr2729_q4"] = division(245, 12, "corrige")


def epiceries():
    q, r = divmod(20, 3)
    TRX["2729"] = (divmod(38, 6), divmod(245, 12), (q, r), 20 * 4)
    L, b = [], .34
    for j in range(3):
        x0 = j * 1.9
        for i in range(q):
            rr, k = divmod(i, 2)
            L.append(r"\draw[%s,line width=.6pt,fill=otGreen!14] (%s,%s) rectangle (%s,%s);"
                     % (VERT, f(x0 + k * (b + .08)), f(rr * (b - .06)), f(x0 + k * (b + .08) + b), f(rr * (b - .06) + b - .12)))
        L.append(T(x0 + b + .04, -.12, "épicerie %d\\\\$%d$ boîtes" % (j + 1, q), "north", VERT))
    for i in range(r):
        L.append(r"\draw[%s,line width=.6pt,fill=otOrange!14] (%s,0) rectangle (%s,%s);" % (ORANGE, f(5.75 + i * (b + .08)), f(5.75 + i * (b + .08) + b), f(b - .12)))
    L.append(T(5.75 + b + .04, -.12, "ferme\\\\$%d$ boîtes" % r, "north", ORANGE))
    return tikz(L)


FIGURES["tr2729_q5"] = epiceries()

# ============================================================== 2727 : sachets
def quatre_sachets():
    L, e = [], .3
    for g in range(4):
        x0 = g * 1.45
        L.append(r"\draw[otNavy,line width=.7pt,rounded corners=3pt,fill=otSky] (%s,-.25) rectangle (%s,.25);" % (f(x0), f(x0 + 4 * e + .1)))
        for i in range(4):
            L.append(r"\fill[otOrange] (%s,0) circle (3.4pt);" % f(x0 + .2 + i * e))
    for i in range(2):
        L.append(r"\fill[otOrange] (%s,0) circle (3.4pt);" % f(5.95 + i * e))
    L += [T(6.1, .3, "reste $2$", "south", ORANGE),
          T(2.85, -.4, r"$18 = 4 \times 4 + 2$ : $4$ sachets identiques, impossible", "north", ORANGE)]
    TRX["2727_4"] = divmod(18, 4)
    return tikz(L)


FIGURES["tr2727_q1"] = quatre_sachets()
FIGURES["tr2727_q3"] = diviseurs_communs(18, 30, "2727")
FIGURES["tr2744_q4"] = diviseurs_communs(84, 126, "2744", pas=.69)

# ============================================================== 2745 : navettes
def horaires():
    k = .15
    L = []
    hA = [8 * i for i in range(6)]
    hB = [4 + 12 * i for i in range(4)]
    com = sorted(set(hA) & set(hB))
    TRX["2745"] = (hA, hB, com)

    def h(t):
        m = 10 + t
        return "9 h %02d" % m if m < 60 else "10 h %02d" % (m - 60)
    for t in com:
        L.append(r"\draw[%s,line width=.8pt,dash pattern=on 2pt off 1.5pt] (%s,-.27) -- (%s,-.73);" % (VERT, f(t * k), f(t * k)))
    for y, nom, hs, c in ((0, "A", hA, "otNavy"), (-1, "B", hB, ORANGE)):
        L.append(T(-.65, y, nom, "east", c))
        for t in hs:
            L += carte(t * k, y, h(t), "ok" if t in com else "neutre", w=1.05, h=.48)
    L.append(T(3.0, -1.45, "premier départ commun : 9 h 26", "north", VERT))
    return tikz(L)


FIGURES["tr2745_q2"] = horaires()


def piquets():
    u = .8
    n = 64 // 8 + 1
    TRX["2745_n"] = n
    L = [r"\draw[otMuted,line width=.7pt] (0,0) -- (%s,0);" % f(8 * u)]
    for i in range(n):
        L += [r"\fill[otNavy] (%s,0) circle (2.8pt);" % f(i * u), T(i * u, .14, "$%d$" % (i + 1), "south", "otNavy")]
    L += [T(0, -.15, "9 h 10", "north", "otMuted", PETIT), T(8 * u, -.15, "10 h 14", "north", "otMuted", PETIT),
          r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=5pt,mirror}] (.1,-.62) -- (%s,-.62);" % (VERT, f(8 * u - .1)),
          T(4 * u, -.9, r"$64$ min $= 8 \times 8$ min : $8$ intervalles, donc $9$ départs", "north", VERT)]
    return tikz(L)


FIGURES["tr2745_q4"] = piquets()


def en_navettes():
    L = []
    for y, nom, dep, pas, c in ((0, "navette A", "9 h 10", 8, "otNavy"), (-.9, "navette B", "9 h 14", 12, ORANGE)):
        L.append(T(0, y, nom, "west", c))
        L += carte(2.6, y, dep, w=1.05, h=.48)
        L += [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (3.2,%s) -- (4.6,%s);" % (f(y), f(y)),
              T(3.9, y + .08, "$+ %d$ min" % pas, "south", "otMuted", PETIT)]
        L += carte(5.2, y, "?", w=1.05, h=.48)
        L.append(T(5.85, y, r"$\ldots$", "west"))
    return tikz(L)


FIGURES["en2745"] = en_navettes()

# ============================================================== 2744 : kermesse
def minibus(corrige):
    L, w, h = [], .52, .34
    q, r = divmod(213, 9)
    TRX["2744"] = (q, r, q + 1, 9 - r)
    n = q + 1 if corrige else 1
    for i in range(n):
        rr, k = divmod(i, 12)
        x, y = k * (w + .08), -rr * (h + .14)
        dernier = corrige and i == n - 1
        st = (ORANGE, "otOrange!14") if dernier else ("otNavy", "otSky")
        L.append(r"\draw[%s,line width=.6pt,rounded corners=2pt,fill=%s] (%s,%s) rectangle (%s,%s);" % (st[0], st[1], f(x), f(y), f(x + w), f(y + h)))
        L.append(r"\fill[%s] (%s,%s) circle (1.3pt) (%s,%s) circle (1.3pt);" % (st[0], f(x + .12), f(y), f(x + w - .12), f(y)))
    if corrige:
        L += [T(0, -2 * (h + .14) - .05, r"$23$ minibus pleins : $23 \times 9 = 207$ personnes", "north west", "otNavy"),
              T(0, -2 * (h + .14) - .5, r"le $24$e : $6$ personnes, $3$ places libres", "north west", ORANGE)]
    return tikz(L)


FIGURES["tr2744_q2"] = minibus(True)


def en_kermesse():
    L = []
    L += carte(.5, 0, "", w=1.0, h=.55)
    L += [r"\fill[otNavy] (.22,-.28) circle (1.6pt) (.78,-.28) circle (1.6pt);",
          T(1.15, 0, "minibus de $9$ places", "west"), T(1.15, -.55, "$213$ personnes à transporter", "west", "otNavy")]
    L += carte(.8, -1.45, r"$84$ stylos", w=1.8, h=.5) + carte(2.9, -1.45, r"$126$ cahiers", w=2.1, h=.5)
    L.append(T(4.1, -1.45, ": des lots identiques", "west", "otNavy"))
    return tikz(L)


FIGURES["en2744"] = en_kermesse()


def tickets():
    from sympy import isprime as _p
    L = []
    raisons = {}
    for i, n in enumerate(range(91, 100)):
        x = i * .86
        if _p(n):
            raisons[n] = "premier"
            L += carte(x, 0, "$%d$" % n, "ok", w=.7)
            L.append(T(x, .36, "premier", "south", VERT, PETIT))
        else:
            k = min(d_ for d_ in range(2, n) if n % d_ == 0)
            raisons[n] = (k, n // k)
            L += carte(x, 0, "$%d$" % n, "non", w=.7)
            L.append(T(x, -.38, r"$%d \times %d$" % (k, n // k), "north", ORANGE, PETIT))
    TRX["2744_q7"] = raisons
    return tikz(L)


FIGURES["tr2744_q7"] = tickets()
TRX["2744_q6"] = [n for n in range(100, 201) if n % 36 == 0 and (n // 10) % 10 == 4]
TRX["2744_q5"] = max(d_ for d_ in range(1, 21) if 84 % d_ == 0 and 126 % d_ == 0)


# ============================================================== cours
def encadrer():
    u, a0 = .4, 152
    X = lambda v: (v - a0) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(X(164))]
    for v in range(152, 164):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (f(X(v)), f(X(v))))
    for v, k in ((154, 22), (161, 23)):
        L += [r"\draw[%s,line width=1.2pt] (%s,-.14) -- (%s,.14);" % (VERT, f(X(v)), f(X(v))),
              T(X(v), -.2, "$%d$" % v, "north", VERT), T(X(v), -.6, r"$7 \times %d$" % k, "north", VERT)]
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(X(158))), T(X(158), -.2, "$158$", "north", ORANGE),
          r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (%s,.2) -- (%s,.2);" % (ORANGE, f(X(154)), f(X(158))),
          T((X(154) + X(158)) / 2, .42, "reste $4$", "south", ORANGE)]
    TRX["cours_158"] = divmod(158, 7)
    return tikz(L)


FIGURES["cours_encadrer"] = encadrer()


def multiples9():
    u = .16
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(49 * u)]
    for v in range(0, 46, 9):
        L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(v * u)), T(v * u, .14, "$%d$" % v, "south", VERT),
              T(v * u, -.14, r"$9 \times %d$" % (v // 9), "north", "otMuted", PETIT)]
    L.append(T(49 * u + .1, 0, r"$\ldots$", "west"))
    return tikz(L)


FIGURES["cours_multiples9"] = multiples9()
L, W, H = tableau(["divisible par", "on regarde"],
                  [["$2$ ; $5$ ; $10$", "le chiffre des unités"],
                   ["$4$", "les deux derniers chiffres"],
                   ["$3$ ; $9$", "la somme des chiffres"]],
                  [2.6, 4.9], couleurs={(0, 1): "ok", (1, 1): "ok", (2, 1): "ok"})
FIGURES["cours_criteres_tableau"] = tikz(L)


def premiers30():
    from sympy import isprime as _p
    L = []
    for n in range(1, 31):
        r, k = divmod(n - 1, 10)
        L += carte(k * .74, -r * .7, "$%d$" % n, "ok" if _p(n) else "gris", w=.62)
    L.append(T(3.33, -1.85, "en vert : les $10$ nombres premiers inférieurs à $30$", "north", VERT))
    TRX["cours_p30"] = [n for n in range(1, 31) if _p(n)]
    return tikz(L)


FIGURES["cours_premiers30"] = premiers30()


def guirlandes():
    k = .2
    L = []
    for y, nom, p in ((0, "toutes les $4$ s", 4), (-.85, "toutes les $6$ s", 6)):
        L.append(T(-.2, y, nom, "east", "otNavy"))
        for t in range(p, 25, p):
            L += carte(t * k, y, "$%d$" % t, "ok" if t % 12 == 0 else "neutre", w=.5, h=.46)
    for t in (12, 24):
        L.append(r"\draw[%s,line width=.8pt,dash pattern=on 2pt off 1.5pt] (%s,-.23) -- (%s,-.62);" % (VERT, f(t * k), f(t * k)))
    L.append(T(2.4, -1.35, "ensemble à $12$ s, puis à $24$ s", "north", VERT))
    return tikz(L)


FIGURES["cours_guirlandes"] = guirlandes()
