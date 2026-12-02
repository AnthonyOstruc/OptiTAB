# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : balance(),
bande(), lignes_barres(), programme(), test_membres()). Valeurs recalculées ici ; TRX est relu par
verif_transition_270.py. Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""
from fractions import Fraction as Fr

TRX = {}
VERTF = "otGreenDark"
ORF = "otOrange!85!black"
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def carte(x, y, txt, w=2.6, h=.9):
    return [r"\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] (%s,%s) rectangle (%s,%s);" % (f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2)),
            T(x, y, txt)]


def ligne_nb(a, b, u, labels):
    X = lambda v: (v - a) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(X(b) + .4)]
    for v in range(a, b + 1):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(X(v)), f(X(v))))
    for v in labels:
        L.append(T(X(v), -.12, "$%s$" % str(v).replace("-", "-"), "north", "otMuted", PETIT))
    return L, X


def saut(a, b, u, depart, arrivee, op, lab_dep, lab_arr, labels=None):
    """Droite graduée : un saut (flèche courbe, opération écrite au-dessus) du départ à l'arrivée."""
    L, X = ligne_nb(a, b, u, labels if labels is not None else range(a, b + 1))
    L.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (VERTF, f(X(depart))))
    L.append(r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(X(arrivee)))
    L.append(r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (%s,.12) to[bend left=35] node[midway,above=1pt,text=%s,inner sep=1pt] {%s} (%s,.12);"
             % ("otNavy", f(X(depart)), "otNavy", op, f(X(arrivee))))
    L.append(T(X(depart), -.55, lab_dep, "north", VERTF))
    L.append(T(X(arrivee), -.55, lab_arr, "north", "otNavy"))
    return L


def test_c(lignes, titres=(r"membre de gauche", r"membre de droite")):
    """Version compacte de test_membres (cases plus étroites) : (valeur, gauche, droite, égal ?, conclusion)."""
    s = [r"\node[anchor=base,text=otMuted] at (-1.45,.5) {%s};" % titres[0],
         r"\node[anchor=base,text=otMuted] at (1.45,.5) {%s};" % titres[1]]
    for i, (val, g, d, ok, concl) in enumerate(lignes):
        y = -i * 1.0
        bord, fond = ("otGreenDark", "otGreen!15") if ok else ("otOrange!85!black", "otOrange!15")
        s.append(r"\node[anchor=east,text=otNavy,font=\bfseries] at (-2.85,%s) {%s};" % (f(y), val))
        for cx, tx in ((-1.45, g), (1.45, d)):
            s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,minimum width=2.5cm,minimum height=.62cm,text=otInk] at (%s,%s) {%s};" % (bord, fond, f(cx), f(y), tx))
        s.append(r"\node[text=%s,font=\bfseries] at (0,%s) {%s};" % (bord, f(y), r"$=$" if ok else r"$\neq$"))
        s.append(r"\node[anchor=west,text=%s,align=left] at (2.85,%s) {%s};" % (bord, f(y), concl))
    return figure(s)


# ============================================================== cours
FIGURES["cours_inconnue"] = programme([r"$x$", r"$20$"], [r"$+ 8$"])
FIGURES["cours_moins"] = figure(bande([(11, r"reste : $11$", "v"), (6, r"retiré : $6$", "n")], .3, total=r"$x$",
                                      sous=[(0, 1, r"$x = 11 + 6 = 17$")]))
FIGURES["cours_quotient"] = figure(bande([(1, r"$x$", "x")] * 3, 1.1, total=r"$2$", sous=[(0, 0, r"$x = \frac{2}{3}$")]))
FIGURES["cours_division"] = figure(bande([(1, r"$2{,}5$", "n")] * 4, 1.0, total=r"$x$ partagé en $4$ parts égales",
                                         sous=[(0, 3, r"$x = 4 \times 2{,}5 = 10$")]))
TRX["cours"] = (11 + 6, Fr(2, 3) * 3, 4 * Fr(5, 2))

# ============================================================== énoncés
FIGURES["en2897"] = figure(balance((1, "9"), (0, "15"), eg="x + 9", ed="15"))
FIGURES["en2902"] = figure(carte(0, 0, r"car\\$540$ €") + carte(2.9, 0, r"entrées\\$165$ €")
                           + carte(5.8, 0, r"barres\\paquets de $8$"))

# ============================================================== 2897
FIGURES["tr2897_q1"] = test_c([
    (r"$x = 6$", r"$6 + 9 = 15$", r"$15$", True, r"oui"),
    (r"$x = 24$", r"$24 + 9 = 33$", r"$15$", False, r"non")])
FIGURES["tr2897_q2"] = test_c([
    (r"$x = 3$", r"$7 \times 3 = 21$", r"$28$", False, r"non"),
    (r"$x = 4$", r"$7 \times 4 = 28$", r"$28$", True, r"solution"),
    (r"$x = 5$", r"$7 \times 5 = 35$", r"$28$", False, r"non")])
FIGURES["tr2897_q5"] = test_c([
    (r"$6x = 0$", r"$6 \times 0 = 0$", r"$0$", True, r"oui"),
    (r"$x + 6 = 0$", r"$0 + 6 = 6$", r"$0$", False, r"non")], titres=(r"avec $x = 0$", r"membre de droite"))
TRX["2897"] = (6 + 9, 24 + 9, [7 * v for v in (3, 4, 5)], 6 * 0, 0 + 6, -6 + 6)

# ============================================================== 2896
FIGURES["tr2896_q3"] = figure(
    bande([(28, r"$x$", "v"), (13, r"$13$", "n")], .1, total=r"$41$", sous=[(0, 0, r"a) $x = 41 - 13 = 28$")])
    + bande([(27, r"$27$", "n"), (23, r"$x$", "v")], .1, y=-2.3, total=r"$50$", sous=[(1, 1, r"c) $x = 50 - 27 = 23$")]))
TRX["2896_q3"] = (41 - 13, 2 - Fr(7, 10), 50 - 27)
FIGURES["tr2896_q4"] = figure(saut(-8, 5, .42, -7, 4, r"$+ 11$", r"$x = -7$", r"$4$"))
TRX["2896_q4"] = (4 - 11, -7 + 11, 15 + 8)

# ============================================================== 2898
FIGURES["tr2898_q2"] = figure(bande([(1, r"$x$", "x")] * 6, .8, total=r"$42$", sous=[(0, 0, r"$x = 42 \div 6 = 7$")]))
FIGURES["tr2898_q3"] = figure(bande([(1, r"$2{,}4$", "n")] * 5, .9, total=r"$x$ partagé en $5$ parts égales",
                                    sous=[(0, 4, r"$x = 5 \times 2{,}4 = 12$")]))
TRX["2898"] = (Fr(42, 6), 5 * Fr(12, 5), Fr(13, 5), Fr(6, 8), Fr(3, 7))

# ============================================================== 2903
FIGURES["tr2903_q1"] = figure(saut(-11, 0, .42, -10, -3, r"$+ 7$", r"$x = -10$", r"$-3$", labels=[-10, -5, -3, 0]))
FIGURES["tr2903_q3"] = figure(bande([(2, r"$\frac{2}{5}$", "n"), (1, r"$\frac{1}{5}$", "v"), (1, r"$\frac{1}{5}$", "v"), (1, r"$\frac{1}{5}$", "v")],
                                    .95, total=r"$1$", sous=[(1, 3, r"$x = 1 - \frac{2}{5} = \frac{3}{5}$")]))


def tr2903_q4():
    u = 6.0
    X = lambda v: (v - 2) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.3,0) -- (%s,0);" % f(X(3) + .4)]
    for k in range(11):
        h = .1 if k in (0, 10) else .06
        L.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(X(2 + k / 10)), f(-h), f(X(2 + k / 10)), f(h)))
    L.append(T(X(2), -.14, r"$2$", "north", "otMuted"))
    L.append(T(X(3), -.14, r"$3$", "north", "otMuted"))
    L.append(T(X(2), .2, r"$3 \times 2 = 6 < 7$", "south", ORF, PETIT))
    L.append(T(X(3), .2, r"$3 \times 3 = 9 > 7$", "south", ORF, PETIT))
    v = 7 / 3
    L.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (VERTF, f(X(v))))
    L.append(T(X(v), -.14, r"$\frac{7}{3} \approx 2{,}33$", "north", VERTF))
    TRX["2903_q4"] = (3 * 2, 3 * 3, round(7 / 3, 2))
    return figure(L)


FIGURES["tr2903_q4"] = tr2903_q4()
TRX["2903"] = (5 - Fr(11, 4), Fr(1, 2) - Fr(9, 5), -3 - 7, -1 + Fr(9, 2), 10 / Fr(5, 2), 3 / Fr(2, 5), Fr(3, 5) / Fr(6, 5),
               1 - Fr(2, 5), Fr(5, 6) - Fr(1, 4), Fr(7, 3))

# ============================================================== 2901
FIGURES["tr2901_q3"] = figure(bande([(1, r"$p$", "x")] * 5, 1.0, total=r"$7{,}50$ €", sous=[(0, 0, r"$p = 7{,}50 \div 5 = 1{,}50$ €")]))
FIGURES["tr2901_q4"] = figure(saut(-6, 5, .45, -5, 4, r"$+ 9$ °C", r"matin : $t = -5$ °C", r"midi : $4$ °C",
                                   labels=[-5, 0, 4]))
TRX["2901"] = (Fr(25, 2) - Fr(39, 5), Fr(18, 8), Fr(15, 2) / 5, 4 - 9, Fr(25, 2) * 4)

# ============================================================== 2908
FIGURES["tr2908_q2"] = figure(bande([(1, r"$x$", "x")] * 6, .85, total=r"$33$", sous=[(0, 0, r"$x = 33 \div 6 = 5{,}5$")]))
FIGURES["tr2908_q5"] = figure(saut(-3, 6, .45, -2, 5, r"$+ 7$", r"$x = -2$", r"$5$"))
TRX["2908"] = (41 - 15, Fr(33, 6), Fr(3, 5), 3 * 4, 5 - 7, 4 + Fr(5, 2))

# ============================================================== 2914
FIGURES["tr2914_q4"] = figure(bande([(50, r"$50$", "n"), (450, r"savon : $450$ g", "v")], .01, total=r"flacon rempli : $500$ g")
                              + [T(.25, -.12, "flacon vide", "north", "otMuted", PETIT)])
FIGURES["tr2914_q5"] = figure(lignes_barres(
    [(r"$10$ flacons", [(4.5, r"$10 \times 0{,}45 = 4{,}5$ kg", "n")]),
     ("bidon", [(3.6, r"$3{,}6$ kg", "v"), (.9, r"$0{,}9$", "x")])], 1.0,
    bas=[r"\textcolor{otOrange!85!black}{il manque $4{,}5 - 3{,}6 = 0{,}9$ kg}"]))
TRX["2914"] = (Fr(48, 10) - Fr(12, 10), Fr(36, 10) / 8, Fr(45, 100) * 1000, 50 + 450, 10 * Fr(45, 100), Fr(45, 10) - Fr(36, 10))

# ============================================================== 2900
FIGURES["tr2900_q1"] = programme([r"$7{,}5$", r"$45$"], [r"$\times 6$"], retour=([r"$7{,}5$", r"$45$"], [r"$\div 6$"]))
FIGURES["tr2900_q3"] = test_c([
    (r"$8$", r"$4 \times 8 + 7 = 39$", r"$43$", False, r"trop petit"),
    (r"$9$", r"$4 \times 9 + 7 = 43$", r"$43$", True, r"c'est lui"),
    (r"$10$", r"$4 \times 10 + 7 = 47$", r"$43$", False, r"trop grand")], titres=(r"programme C", r"résultat de Noé"))
FIGURES["tr2900_q4"] = programme([r"$0{,}5$", r"$2$", r"$9$"], [r"$\times 4$", r"$+ 7$"],
                                 retour=([r"$0{,}5$", r"$2$", r"$9$"], [r"$\div 4$", r"$- 7$"]))
TRX["2900"] = (Fr(45, 6), 1 - Fr(5, 2), 4 * 5 + 7, [4 * v + 7 for v in (8, 9, 10)], (43 - 7) / 4, Fr(9 - 7, 4), Fr(7 - 7, 4))


# ============================================================== 2902
FIGURES["tr2902_q1"] = figure(bande([(1, r"$18$", "n")] * 4 + [(1, r"$\ldots$", "n")] + [(1, r"$18$", "n")], 1.0, total=r"$540$ €",
                                    sous=[(0, 5, r"$n$ parts de $18$ € : $n = 540 \div 18 = 30$")]))


def tr2902_q5():
    L = []
    w, h, e = .14, .45, .05
    pw = 8 * (w + e) - e
    for p in range(8):
        x0, y0 = (p % 4) * (pw + .4), -(p // 4) * .85
        L.append(r"\draw[otNavy,line width=.8pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (f(x0 - .08), f(y0 - .1), f(x0 + pw + .08), f(y0 + h + .1)))
        for b in range(8):
            k = p * 8 + b
            fond, bord = ("otGreen!35", VERTF) if k < 60 else ("otOrange!30", ORF)
            xb = x0 + b * (w + e)
            L.append(r"\filldraw[fill=%s,draw=%s,line width=.4pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(xb), f(y0), f(xb + w), f(y0 + h)))
    W = 4 * (pw + .4) - .4
    L.append(T(W / 2, -1.1, r"$8$ paquets : $8 \times 8 = 64$ barres", "north", VERTF))
    L.append(T(W / 2, -1.6, r"$60$ barres données, $64 - 60 = 4$ restent", "north", ORF))
    TRX["2902_q5"] = (Fr(60, 8), 8 * 8, 64 - 60)
    return figure(L)


FIGURES["tr2902_q5"] = tr2902_q5()
TRX["2902"] = (540 // 18, 15 * 36, Fr(165, 30), Fr(47, 2) - 20)
