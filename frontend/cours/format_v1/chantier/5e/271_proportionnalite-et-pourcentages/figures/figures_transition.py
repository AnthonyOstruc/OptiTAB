# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : tableau(),
figure(), f()). Valeurs recalculées ici ; TRX est relu par verif_transition_271.py.
Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""
from fractions import Fraction as Fr

TRX = {}
VERTF = "otGreenDark"
ORF = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
STY = {"b": ("otSky", "otNavy", "otInk"), "o": ("otOrange!22", ORF, "otInk"), "v": ("otGreen!25", VERTF, "otInk")}


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def carte(x, y, txt, w=2.6, h=.9):
    return [r"\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] (%s,%s) rectangle (%s,%s);" % (f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2)),
            T(x, y, txt)]


def seg(x0, y, morceaux, H=.55, tirets=(), font=""):
    """Barre faite de morceaux (étiquette, largeur, style b/o/v) ; renvoie (lignes, bords)."""
    L, x, bords = [], x0, [x0]
    for k, (e, w, st) in enumerate(morceaux):
        fond, bord, coul = STY[st]
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt%s] (%s,%s) rectangle (%s,%s);"
                 % (fond, bord, ",dashed" if k in tirets else "", f(x), f(y), f(x + w), f(y + H)))
        if e:
            L.append(T(x + w / 2, y + H / 2, e, c=coul, font=font))
        x += w
        bords.append(x)
    return L, bords


def acc(x1, x2, y, txt, c=VERTF, dessous=True):
    if dessous:
        return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,%s) -- (%s,%s) node[midway,below=5pt,text=%s,inner sep=1pt,align=center] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)
    return r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (%s,%s) -- (%s,%s) node[midway,above=5pt,text=%s,inner sep=1pt,align=center] {%s};" % (c, f(x1), f(y), f(x2), f(y), c, txt)


def grille(x0, y0, largeurs, lignes, h=.55, couleurs=None, gauche=True):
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


def pourcent_barre(L, p, nom, texte, y=0.0, h=.55):
    """Barre de 100 % : p % en vert, le reste en bleu clair ; nom à gauche, texte à droite."""
    return [r"\fill[otGreen!40] (0,%s) rectangle (%s,%s);" % (f(y), f(L * p / 100), f(y + h)),
            r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(L * p / 100), f(y), f(L), f(y + h)),
            r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y), f(L), f(y + h)),
            r"\draw[otGreenDark,line width=1.1pt] (%s,%s) -- (%s,%s);" % (f(L * p / 100), f(y), f(L * p / 100), f(y + h)),
            T(-.15, y + h / 2, nom, "east", "otNavy"), T(L + .15, y + h / 2, texte, "west", VERTF)]


# ============================================================== cours
def cours_cent():
    u = .27
    L = []
    for k in range(100):
        i, j = k % 10, 9 - k // 10
        fond = "otGreen!40" if k < 36 else "otSky"
        L.append(r"\filldraw[fill=%s,draw=otNavy!45,line width=.3pt] (%s,%s) rectangle (%s,%s);" % (fond, f(i * u), f(j * u), f((i + 1) * u), f((j + 1) * u)))
    L.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(10 * u), f(10 * u)))
    L.append(T(10 * u + .3, 5 * u, r"$\dfrac{9}{25} = \dfrac{36}{100} = 36\,\%$\\[2pt]$36$ cases sur $100$", "west", VERTF))
    TRX["cours_cent"] = Fr(9, 25) * 100
    return figure(L)


FIGURES["cours_cent"] = cours_cent()
FIGURES["cours_comparer"] = figure(pourcent_barre(5.0, 60, r"club A : $12$ sur $20$", r"$60\,\%$")
                                   + pourcent_barre(5.0, 56, r"club B : $14$ sur $25$", r"$56\,\%$", y=-.9))
TRX["cours_comparer"] = (Fr(12, 20) * 100, Fr(14, 25) * 100)


def cours_remise():
    k = .065
    L, b = seg(0, 0, [(r"prix payé : $68$ €", 68 * k, "b"), (r"$12$ €", 12 * k, "o")])
    L.append(acc(0, b[-1], .6, r"$80$ €", "otNavy", dessous=False))
    L.append(acc(b[1], b[2], -.05, r"remise : $15\,\%$ de $80$ €", ORF))
    TRX["cours_remise"] = (80 * Fr(15, 100), 80 - 12)
    return figure(L)


FIGURES["cours_remise"] = cours_remise()
FIGURES["cours_echelle_tab"] = tableau(("plan (cm)", "réel (cm)"), ("1", "4", "2"), (r"1\,000", r"4\,000", r"2\,000"),
                                       coef=r"1\,000", w0=2.1, w=1.2, note=r"$4\,000$ cm $= 40$ m ; $2\,000$ cm $= 20$ m",
                                       note_vert=False)

# ============================================================== énoncés


def en2917():
    e, r = .36, .12
    L = []
    for k in range(40):
        i, j = k % 10, 3 - k // 10
        c = "otOrange!85!black" if k < 14 else "otNavy!55"
        L.append(r"\fill[%s] (%s,%s) circle (%spt);" % (c, f(i * e), f(j * e), f(r * 28.35)))
    L.append(T(-.25, 1.5 * e, r"$40$\\adhérents", "east", "otNavy"))
    L.append(r"\fill[%s] (%s,%s) circle (%spt);" % (ORF, f(10 * e + .1), f(2.5 * e), f(r * 28.35)))
    L.append(T(10 * e + .25, 2.5 * e, "basket", "west", ORF))
    return figure(L)


FIGURES["en2917"] = en2917()
FIGURES["en2915"] = figure(carte(0, 0, r"gazole\\$10$ L : $18$ €", w=2.8))
FIGURES["en2927"] = figure(carte(0, 0, r"blouson : $80$ €\\soldes : $-30\,\%$", w=3.0)
                           + carte(3.4, 0, r"abonnement : $50$ €\\hausse : $+12\,\%$", w=3.4))

# ============================================================== 2920
_q = {"A": [Fr(25, 10) * m / m for m in (1, 2, 4, 5)], "B": [Fr(5, 1), Fr(8, 2), Fr(11, 3), Fr(17, 5)],
      "C": [Fr(86, 2), Fr(102, 4), Fr(128, 8)]}
TRX["2920_q1"] = _q
FIGURES["tr2920_q1"] = figure(grille(0, 0, [1.4, 4.1, 2.4], [
    ["tableau", r"quotients bas $\div$ haut", "conclusion"],
    ["A", r"$2{,}5$ ; $2{,}5$ ; $2{,}5$ ; $2{,}5$", "proportionnel"],
    ["B", r"$5$ ; $4$ ; $3{,}67$ ; $3{,}4$", "non"],
    ["C", r"$43$ ; $25{,}5$ ; $16$", "non"]], couleurs={(1, 2): VERTF, (2, 2): ORF, (3, 2): ORF}))


def tr2920_q3():
    k = .16
    L = []
    for y, n, res in ((0, 5, r"$= 17$ €"), (-.9, 10, r"$= 32$ €")):
        Lb, b = seg(0, y, [("$2$", 2 * k, "o")] + [("$3$", 3 * k, "v")] * n, font=PETIT)
        L += Lb + [T(-.15, y + .275, r"$%d$ kg" % n, "east", "otNavy"), T(b[-1] + .12, y + .275, res, "west", VERTF)]
    L.append(T(0, -1.15, r"$2 \times 17 = 34$, et non $32$ :\\le montant fixe ($2$ €) n'est payé qu'une fois", "north west", ORF))
    TRX["2920_q3"] = (2 + 3 * 5, 2 + 3 * 10, 2 * 17)
    return figure(L)


FIGURES["tr2920_q3"] = tr2920_q3()

# ============================================================== 2921
FIGURES["tr2921_q3"] = tableau(("personnes", "farine (g)"), ("4", "8", "12"), ("250", "500", "750"), w0=2.0, w=1.0,
                               vertes={(1, 2)}, note=r"$12 = 4 + 8$ : $250 + 500 = 750$ g de farine")
FIGURES["tr2921_q5"] = tableau(("personnes", "farine (g)"), ("1", "16"), ("62{,}5", r"1\,000"), w0=2.0, w=1.2,
                               vertes={(0, 1)}, haut=[(0, 1, r"\times 16", True)], bas=[(0, 1, r"\times 16", True)],
                               note=r"$1\,000 \div 62{,}5 = 16$ personnes")
TRX["2921"] = (250 + 500, 50 + 100, Fr(1000) / Fr(125, 2), Fr(250, 4))


# ============================================================== 2917
def tr2917_q2():
    n, u, H = 20, .29, .55
    L = []
    for i in range(n):
        fond, bord = ("otGreen!40", VERTF) if i < 7 else ("otSky", "otNavy!55")
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.4pt] (%s,0) rectangle (%s,%s);" % (fond, bord, f(i * u), f((i + 1) * u), f(H)))
        L.append(T((i + .5) * u, H / 2, "$2$", c=VERTF if i < 7 else "otNavy", font=PETIT))
    L.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(n * u), f(H)))
    L.append(acc(0, n * u, H + .08, r"$40$ adhérents $= 100\,\%$ ($20$ cases de $2$ adhérents, soit $5\,\%$)", "otNavy", dessous=False))
    L.append(acc(0, 7 * u, -.08, r"$14$ basketteurs : $7 \times 5\,\% = 35\,\%$"))
    TRX["2917_q2"] = (Fr(14, 40), Fr(7, 20), Fr(14, 40) * 100)
    return figure(L)


FIGURES["tr2917_q2"] = tr2917_q2()

# ============================================================== 2915
FIGURES["tr2915_q3"] = tableau(("volume (L)", "prix (€)"), ("10", "1"), ("18", "1{,}80"), w0=2.05, w=1.2, vertes={(1, 1)},
                               haut=[(0, 1, r"\div 10")], bas=[(0, 1, r"\div 10", True)],
                               note=r"$1{,}80$ € par litre : c'est le coefficient")
FIGURES["tr2915_q5"] = tableau(("volume (L)", "prix (€)"), ("10", "30"), ("18", "54"), w0=2.05, w=1.2, vertes={(0, 1)},
                               haut=[(0, 1, r"\times 3", True)], bas=[(0, 1, r"\times 3")],
                               note=r"$54 = 3 \times 18$, donc $3 \times 10 = 30$ L")
TRX["2915"] = (Fr(18, 10), 42 * Fr(18, 10), Fr(54) / Fr(18, 10), 18 + 9)

# ============================================================== 2927
FIGURES["tr2927_q1"] = figure(grille(0, 0, [1.45, 1.35, 1.2, 1.2, 1.2, 1.2], [
    ["", r"$10\,\%$", r"$5\,\%$", r"$50\,\%$", r"$25\,\%$", r"$75\,\%$"],
    ["calcul", r"$80 \div 10$", r"$8 \div 2$", r"$80 \div 2$", r"$80 \div 4$", r"$3 \times 20$"],
    ["résultat", "$8$ €", "$4$ €", "$40$ €", "$20$ €", "$60$ €"]], couleurs={(2, c): VERTF for c in range(1, 6)}))
TRX["2927_q1"] = [80 * Fr(p, 100) for p in (10, 5, 50, 25, 75)]


# ============================================================== 2924
FIGURES["tr2924_q3"] = tableau(("plan (cm)", "réel (cm)"), ("1", "4", "1{,}8"), ("50", "200", "90"), coef="50", coef_vert=True,
                               w0=2.1, w=1.1, vertes={(1, 1), (1, 2)}, note=r"lit : $200$ cm $= 2$ m sur $90$ cm")
FIGURES["tr2924_q5"] = tableau(("plan (cm)", "réel (cm)"), ("5", "1"), ("400", "80"), w0=2.1, w=1.2, vertes={(1, 1)},
                               haut=[(0, 1, r"\div 5")], bas=[(0, 1, r"\div 5", True)],
                               note=r"$4$ m $= 400$ cm ; $1$ cm représente $80$ cm : échelle $\frac{1}{80}$")
TRX["2924"] = (4 * 50, Fr(18, 10) * 50, Fr(120, 50), Fr(400, 5))


# ============================================================== 2934
def tr2934_q4():
    k = .25
    L = []
    La, ba = seg(0, 0, [(r"$4{,}50$", 4.5 * k, "b")] * 4, font=PETIT)
    Lb, bb = seg(0, -.9, [(r"$7$", 7 * k, "o")] * 2 + [(r"$7$", 7 * k, "o")], tirets=(2,), font=PETIT)
    L += La + Lb
    L.append(T(-.15, .275, "A", "east", "otNavy", r"\bfseries"))
    L.append(T(-.15, -.625, "B", "east", ORF, r"\bfseries"))
    x20 = 20 * k
    L.append(r"\draw[%s,line width=1pt,dashed] (%s,-1.05) -- (%s,.75);" % (VERTF, f(x20), f(x20)))
    L.append(T(x20, .78, r"$20$ €", "south", VERTF))
    L.append(T(x20 + .7, .275, r"$4$ lots : $12$ cahiers", "west", VERTF))
    L.append(T(x20 + .7, -.625, r"$2$ lots : $10$ cahiers", "west", ORF))
    L.append(T(0, -1.15, r"A : $4 \times 4{,}50 = 18$ € ; B : $3 \times 7 = 21$ €, trop cher", "north west", "otInk"))
    TRX["2934_q4"] = (4 * Fr(9, 2), 3 * 7, 4 * 3, 2 * 5)
    return figure(L)


FIGURES["tr2934_q4"] = tr2934_q4()

# ============================================================== 2918
FIGURES["tr2918_q3"] = tableau(("distance (km)", "durée (min)"), ("3", "1", "4"), ("60", "20", "80"), w0=2.35, w=1.0,
                               vertes={(1, 1), (1, 2)}, haut=[(0, 1, r"\div 3"), (1, 2, r"\times 4")],
                               note=r"$80$ min $= 1$ h $20$ min")


def tr2918_q4():
    k = .07
    L, b = seg(0, 0, [(r"$52$ min", 52 * k, "v"), (r"$30$ min", 30 * k, "o"), (r"$28$ min", 28 * k, "v")])
    L.append(T(b[1] + 15 * k, .62, "pause", "south", ORF, PETIT))
    for x, t in zip(b, ("9 h 45", "10 h 37", "11 h 07", "11 h 35")):
        L.append(r"\draw[otNavy,line width=.6pt] (%s,-.08) -- (%s,-.22);" % (f(x), f(x)))
        L.append(T(x, -.25, t, "north", "otNavy" if t != "11 h 35" else VERTF))
    L.append(T(b[0] + 26 * k, .62, "parking → lac", "south", "otMuted", PETIT))
    L.append(T(b[3], .62, "lac → parking", "south east", "otMuted", PETIT))
    TRX["2918_q4"] = ((1 + Fr(16, 10)) * 20, (Fr(14, 10)) * 20, 9 * 60 + 45 + 52 + 30 + 28)
    return figure(L)


FIGURES["tr2918_q4"] = tr2918_q4()


# ============================================================== 2935
def tr2935_q2():
    L, b = seg(0, 0, [(r"$500$ g", 1.7, "v")] * 3)
    L.append(acc(0, b[-1], .6, r"$1\,500$ g : $3$ sachets", VERTF, dessous=False))
    L.append(T(b[-1] / 2, -.12, r"$1{,}5 \times 4{,}80 = 7{,}20$ €", "north", VERTF))
    TRX["2935_q2"] = (Fr(1500, 500), Fr(3, 2) * Fr(48, 10))
    return figure(L)


def tr2935_q3():
    L, b = seg(0, 0, [(r"$1{,}80$", 1.6, "o")] + [(r"$1{,}80$", 1.6, "v")] * 3)
    L.append(T(-.15, .275, "foyer", "east", ORF))
    L.append(acc(0, b[-1], .6, r"$7{,}20$ € $= 100\,\%$ ($4$ parts de $25\,\%$)", "otNavy", dessous=False))
    L.append(acc(b[1], b[-1], -.05, r"$7{,}20 - 1{,}80 = 5{,}40$ € ; $5{,}40 \div 20 = 0{,}27$ € par élève"))
    TRX["2935_q3"] = (Fr(72, 10) * Fr(25, 100), Fr(72, 10) - Fr(18, 10), (Fr(72, 10) - Fr(18, 10)) / 20)
    return figure(L)


FIGURES["tr2935_q2"] = tr2935_q2()
FIGURES["tr2935_q3"] = tr2935_q3()

# ============================================================== 2931
FIGURES["tr2931_q4"] = figure(pourcent_barre(5.0, 72, r"$150$ élèves", "")
                              + [T(5.0 * .36, -.15, r"$72\,\%$ : $108$ élèves", "north", VERTF),
                                 T(5.0 * .86, -.15, r"$28\,\%$ : $42$", "north", "otNavy"),
                                 T(0, -.75, r"$150 \times \frac{72}{100} = 108$ ; $150 - 108 = 42$", "north west", VERTF)])
TRX["2931_q4"] = (150 * Fr(72, 100), 150 - 108)


def tr2931_q5():
    L, b = seg(0, 0, [(r"$12{,}60$", 1.25, "o")] + [(r"$12{,}60$", 1.25, "v")] * 4)
    L.append(acc(0, b[-1], .6, r"$42 \times 1{,}50 = 63$ € ($5$ parts de $20\,\%$)", "otNavy", dessous=False))
    L.append(acc(0, b[1], -.05, r"remise", ORF))
    L.append(acc(b[1], b[-1], -.05, r"prix payé : $63 - 12{,}60 = 50{,}40$ €"))
    TRX["2931_q5"] = (42 * Fr(3, 2), 63 * Fr(20, 100), 63 - Fr(126, 10))
    return figure(L)


FIGURES["tr2931_q5"] = tr2931_q5()
