# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées dans figures.py : mêmes outils (Fig, triangle, tr, homo,
repere, pt_axis, fl_axis, angle_droit, codage, etiq_cote) et mêmes données (DONNEES, S71, T73, P72, F79, T84, R86,
L87, O91). Noms : tr<id>_q<k> = corrigé de l'exercice <id>, question k."""

TRX = {}   # valeurs recalculées, relues par verif_transition_288.py


def bas(F, x, y, txt, coul=V):
    F.brut(r"\node[txt,text=%s,anchor=north,align=center] at %s {%s};" % (coul, P((x, y)), txt), haut=True)


# ================================================================== 3671 Q5 : ce que la translation conserve
def conserve_3671():
    F = Fig(.5)
    F.grille(0, 0, 10, 5)
    img = tr(S71, (6, 0))
    F.poly(S71, "depart")
    F.poly(img, "image")
    F.fleche((S71[0][0], .4), (img[0][0], .4), "fl")
    for pts, c in ((S71, N), (img, V)):
        codage(F, pts[0], pts[1], 1, c)
        codage(F, pts[5], pts[0], 2, c)
        angle_droit(F, pts[0], pts[1], pts[5], .3, c)
    bas(F, 5, -.1, r"mêmes longueurs, mêmes angles, même aire :\\la figure glisse")
    return F.code()


FIGURES["tr3671_q5"] = conserve_3671()


# ================================================================== 3673 Q4 et Q6
def aires_3673():
    F = Fig(.62)
    F.grille(0, 0, 11, 7)
    img = tr(T73, V73)
    triangle(F, T73, "ABC")
    triangle(F, img, primes("ABC"), "image", V)
    for (a, b, c), coul in ((T73, N), (img, V)):
        F.seg(c, (c[0], a[1]), "otMuted,line width=.7pt,dash pattern=on 2.5pt off 2pt", memo=False)
        angle_droit(F, (c[0], a[1]), b, c, .25, coul)
        F.texte((c[0] + .15, (c[1] + a[1]) / 2), "3", "west", coul, "txt")
        F.texte(((a[0] + b[0]) / 2 + .6, a[1] - .2), "4", "north", coul, "txt")
    TRX["3673_aire"] = 4 * 3 / 2
    bas(F, 5.5, -.45, r"aire $= 4 \times 3 \div 2 = 6$ cm² pour les deux triangles")
    return F.code()


def parallelogramme_3673():
    F = Fig(.62)
    F.grille(0, 0, 11, 7)
    img = tr(T73, V73)
    A, B = T73[0], T73[1]
    A2, B2 = img[0], img[1]
    F.brut(r"\fill[otGreen!22] %s -- %s -- %s -- %s -- cycle;" % (P(A), P(B), P(B2), P(A2)))
    F.seg(A, B, "otNavy,line width=1.2pt")
    F.seg(A2, B2, "otGreenDark,line width=1.2pt")
    F.fleche(A, A2, "fl")
    F.fleche(B, B2, "fl")
    codage(F, A, B, 2, N)
    codage(F, A2, B2, 2, V)
    codage(F, A, A2, 1, V)
    codage(F, B, B2, 1, V)
    for p, n, c in ((A, "A", N), (B, "B", N), (A2, "A'", V), (B2, "B'", V)):
        F.point(p, n, c)
    bas(F, 5.5, -.45, r"$[AB]$ et $[A'B']$ parallèles et de même longueur :\\$ABB'A'$ est un parallélogramme")
    return F.code()


FIGURES["tr3673_q4"] = aires_3673()
FIGURES["tr3673_q6"] = parallelogramme_3673()


# ================================================================== 3675 Q2 et Q6
def angles_3675():
    F = Fig(.5)
    F.grille(0, 0, 13, 6)
    for pts, sty, c in (([(1, 1), (4, 1), (4, 3), (1, 3)], "depart", N), ([(6, 1), (12, 1), (12, 5), (6, 5)], "image", V)):
        F.poly(pts, sty)
        for i in range(4):
            angle_droit(F, pts[i], pts[(i + 1) % 4], pts[i - 1], .35, c)
    bas(F, 6.5, -.35, r"les quatre angles restent droits :\\l'agrandi est encore un rectangle")
    return F.code()


def coef_3675():
    k = 7.5 / 3
    TRX["3675_k"], TRX["3675_l"] = k, 2 * k
    F = Fig(.42)
    F.grille(0, 0, 14, 7)
    F.poly([(1, 1), (4, 1), (4, 3), (1, 3)], "depart")
    F.texte((2.5, .75), "3 cm", "north", N, "txt")
    F.poly([(5.5, 1), (13, 1), (13, 6), (5.5, 6)], "image")
    F.texte((9.25, .75), "7,5 cm", "north", V, "txt")
    F.texte((13.25, 3.5), "5 cm", "west", V, "txt")
    bas(F, 7, -.55, r"coefficient $7{,}5 \div 3 = 2{,}5$ ; largeur $2 \times 2{,}5 = 5$ cm")
    return F.code()


FIGURES["tr3675_q2"] = angles_3675()
FIGURES["tr3675_q6"] = coef_3675()


# ================================================================== 3672 Q1 et Q6 (repère)
def deplacement_3672():
    A, A2 = P72["A"], P72["A'"]
    K = (A2[0], A[1])
    c = [fl_axis(A, K, "fl"), fl_axis(K, A2, "fl"), fl_axis(A, A2, "vect")]
    c += [r"\node[txt,text=otGreenDark,anchor=north] at (axis cs:2.5,0.75) {$3$ vers la droite};",
          r"\node[txt,text=otGreenDark,anchor=west] at (axis cs:4.2,2) {$2$ vers le haut};"]
    c += pt_axis(A, "A", anchor="south east", dx=-.1, dy=.12) + pt_axis(A2, "A'", anchor="south east", dx=-.1, dy=.12)
    return repere(-.5, 7.5, -.5, 4.5, .6, c)


def longueur_3672():
    A, A2 = P72["A"], P72["A'"]
    K = (A2[0], A[1])
    TRX["3672_AA"] = math.hypot(A2[0] - A[0], A2[1] - A[1])
    c = [r"\fill[otGreen!16] (axis cs:%s,%s) -- (axis cs:%s,%s) -- (axis cs:%s,%s) -- cycle;" % (A + K + A2)]
    c += [fl_axis(A, K, "otNavy,line width=1pt"), fl_axis(K, A2, "otNavy,line width=1pt"),
          fl_axis(A, A2, "otGreenDark,line width=1.4pt")]
    c += [r"\draw[otNavy,line width=.6pt] (axis cs:3.75,1) -- (axis cs:3.75,1.25) -- (axis cs:4,1.25);"]
    c += [r"\node[txt,anchor=north] at (axis cs:2.5,0.8) {$3$};",
          r"\node[txt,anchor=west] at (axis cs:4.15,2) {$2$};",
          r"\node[txt,text=otGreenDark,anchor=south west] at (axis cs:0.5,3.6) {$AA' = \sqrt{3^2 + 2^2} = \sqrt{13} \approx 3{,}6$};"]
    c += pt_axis(A, "A", anchor="east", dx=-.15, dy=0) + pt_axis(A2, "A'", anchor="west", dx=.15, dy=0)
    return repere(-.5, 7.5, -.5, 5.5, .6, c)


FIGURES["tr3672_q1"] = deplacement_3672()
FIGURES["tr3672_q6"] = longueur_3672()


# ================================================================== 3679 Q3 : la translation de A vers E
def glissement_3679():
    F = Fig(.5)
    F.grille(0, 0, 13, 11)
    A, E = F79["A"], E79
    K = (A[0], E[1])
    drapeau(F, F79, "depart", N)
    drapeau(F, F79_3, "image", V)
    F.fleche(A, K, "fl")
    F.fleche(K, E, "fl")
    F.texte((A[0] - .25, (A[1] + K[1]) / 2), r"$5$ vers le bas", "east", V, "txt")
    F.texte(((K[0] + E[0]) / 2, K[1] - .25), r"$8$ vers la droite", "north", V, "txt")
    F.point(A, "A", ang=135)
    F.point(E, "E", V, ang=315)
    F.texte((2, 9), r"$F$", "center", N)
    F.texte((10.2, 4.0), r"$F_3$", "west", V)
    return F.code()


FIGURES["tr3679_q3"] = glissement_3679()


# ================================================================== 3684 Q5 et Q6
def quotients_3684():
    s = [r"\begin{tikzpicture}[line cap=round]"]
    vals = [(12, 6, "2", "otGreenDark"), (16, 8, "2", "otGreenDark"), (11, 5, "2{,}2", "otOrange!80!black")]
    for i, (a, b, q, c) in enumerate(vals):
        x = i * 2.6
        s.append(r"\node[lab,text=%s] at (%s,0) {$\dfrac{%d}{%d} = %s$};" % (c, f(x), a, b, q))
    s.append(r"\node[txt,text=otOrange!80!black,anchor=north,align=center] at (2.6,-.75) {les quotients ne sont pas égaux :\\pas d'agrandissement};")
    s.append(r"\end{tikzpicture}")
    TRX["3684_q"] = [a / b for a, b, _, _ in vals]
    return "\n".join(s)


def reduction_3684():
    F = Fig(.42)
    E, Fp, D = T84["E"], T84["F"], T84["D"]
    red = homo([E, Fp, D], .5, dest=(11.5, 0))
    triangle(F, [E, Fp, D], "EFD", angs=[225, 315, 90])
    triangle(F, red, ["K", "L", "J"], "image", V, angs=[225, 315, 90])
    etiq_cote(F, E, Fp, "8", .5, N, False)
    etiq_cote(F, D, E, "6", .5, N, False)
    etiq_cote(F, Fp, D, "5", .5, N, False)
    etiq_cote(F, red[0], red[1], "4", .5, V, False)
    etiq_cote(F, red[2], red[0], "3", .5, V, False)
    etiq_cote(F, red[1], red[2], "2,5", .5, V, False)
    bas(F, 7.5, -1.9, r"chaque côté est divisé par $2$ : réduction de coefficient $0{,}5$")
    return F.code()


FIGURES["tr3684_q5"] = quotients_3684()
FIGURES["tr3684_q6"] = reduction_3684()


# ================================================================== 3681 Q2 et Q5 : le plan de la chambre
def chambre(labels, lit=False):
    U = .7
    s = [r"\begin{tikzpicture}[x=%scm,y=%scm,line cap=butt,line join=round]" % (U, U)]
    s.append(r"\fill[otSky] (0,0) rectangle (9,7);")
    if lit:
        s.append(r"\fill[otGreen!25] (4.6,3.4) rectangle (8.6,6.6);")
        s.append(r"\draw[otGreenDark,line width=1pt] (4.6,3.4) rectangle (8.6,6.6);")
        s.append(r"\node[txt,text=otGreenDark] at (6.6,5) {lit};")
        s.append(r"\node[txt,text=otGreenDark,anchor=north] at (6.6,3.25) {4 cm};")
        s.append(r"\node[txt,text=otGreenDark,anchor=east] at (4.45,5) {3,2 cm};")
    s.append(r"\draw[otNavy,line width=2.2pt] (1,0) -- (0,0) -- (0,7) -- (9,7) -- (9,0) -- (2.8,0);")
    s.append(r"\draw[otNavy,line width=1pt] (1,0) -- (1,1.8);")
    s.append(r"\draw[otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt] (1,1.8) arc (90:0:1.8);")
    if not lit:
        s.append(r"\node[txt,text=otInk] at (4.5,4) {chambre};")
    s.append(r"\draw[cote,%s] (0,7.6) -- (9,7.6);" % labels[3])
    s.append(r"\node[txt,text=%s,anchor=south] at (4.5,7.75) {%s};" % (labels[3], labels[0]))
    s.append(r"\draw[otMuted!70,line width=.4pt] (0,7.15) -- (0,7.8) (9,7.15) -- (9,7.8);")
    s.append(r"\draw[cote,%s] (9.6,0) -- (9.6,7);" % labels[3])
    s.append(r"\node[txt,text=%s,anchor=west] at (9.75,3.5) {%s};" % (labels[3], labels[1]))
    s.append(r"\draw[otMuted!70,line width=.4pt] (9.15,0) -- (9.8,0) (9.15,7) -- (9.8,7);")
    s.append(r"\draw[cote] (1,-.6) -- (2.8,-.6);")
    s.append(r"\draw[otMuted!70,line width=.4pt] (1,-.15) -- (1,-.8) (2.8,-.15) -- (2.8,-.8);")
    s.append(r"\node[txt,text=%s,anchor=west] at (3.1,-.6) {%s};" % (labels[3], labels[2]))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


TRX["3681"] = (9 * 50 / 100, 7 * 50 / 100, 1.8 * 50, 200 / 50, 160 / 50)
FIGURES["tr3681_q2"] = chambre(("en vrai : 4,5 m", "3,5 m", "porte : 90 cm", "otGreenDark"))
FIGURES["tr3681_q5"] = chambre(("9 cm", "7 cm", "porte : 1,8 cm", "otNavy"), lit=True)


# ================================================================== 3686 Q5 et Q6 : le robot
def trajets_3686():
    R, R1, R2 = R86["R"], R86["R_1"], R86["R_2"]
    TRX["3686"] = (math.hypot(3, 2), math.hypot(2, 4), math.hypot(5, 2))
    c = [fl_axis(R, R1, "vectv"), fl_axis(R1, R2, "vectv"),
         fl_axis(R, R2, "otOrange!90!black,line width=1.1pt,-{Stealth[length=2.6mm]}")]
    c += [r"\node[txt,text=otGreenDark,anchor=south east] at (axis cs:2.6,2.3) {$\sqrt{13} \approx 3{,}61$};",
          r"\node[txt,text=otGreenDark,anchor=south west] at (axis cs:5.2,1.3) {$\sqrt{20} \approx 4{,}47$};",
          r"\node[txt,text=otOrange!80!black,anchor=north] at (axis cs:3,-1.35) {direct : $\sqrt{29} \approx 5{,}39$};"]
    c += pt_axis(R, "R", anchor="east", dx=-.15, dy=0) + pt_axis(R1, "R_1", V, anchor="south", dx=0, dy=.2)
    c += pt_axis(R2, "R_2", V, anchor="west", dx=.2, dy=0)
    return repere(-1.5, 8.5, -2.5, 4.5, .6, c).replace(
        "extra x ticks={0}", "xticklabels={$-1$,$1$,$2$,$3$,{},{},{},$7$,$8$}, extra x ticks={0}")


def retour_3686():
    R, R2 = R86["R"], R86["R_2"]
    c = [fl_axis(R2, R, "vectv")]
    c += [r"\node[txt,text=otGreenDark,anchor=north,align=center] at (axis cs:2,-3.0) "
          r"{retour : $5$ vers la gauche et $2$ vers le haut\\(le contraire de $5$ vers la droite et $2$ vers le bas)};"]
    c += pt_axis(R, "R", anchor="south", dx=0, dy=.2) + pt_axis(R2, "R_2", V, anchor="west", dx=.2, dy=0)
    return repere(-3.5, 7.5, -2.5, 2.5, .6, c).replace(
        "extra x ticks={0}", "xticklabels={$-3$,$-2$,$-1$,$1$,$2$,$3$,{},{},$6$,$7$}, extra x ticks={0}")


FIGURES["tr3686_q5"] = trajets_3686()
FIGURES["tr3686_q6"] = retour_3686()


# ================================================================== 3687 Q3 et Q4 : aires du logo découpé
def logo_aire(pts, k, coul, sty, x_ech, aires, total):
    F = Fig(.5)
    F.grille(0, 0, 14, 8)
    F.poly(pts, sty)
    o = pts[0]
    F.seg((o[0], o[1] + 2 * k), (o[0] + 2 * k, o[1] + 2 * k), "%s,line width=.8pt,dash pattern=on 3pt off 2pt" % coul, memo=False)
    F.texte((o[0] + 2 * k, o[1] + k), "$%s$" % aires[0], "center", coul, "txt")
    F.texte((o[0] + k, o[1] + 3 * k), "$%s$" % aires[1], "center", coul, "txt")
    bas(F, x_ech, -.4, total, coul)
    return F.code()


TRX["3687"] = (4 * 2 + 2 * 2, 6 * 3 + 3 * 3)
FIGURES["tr3687_q3"] = logo_aire(L87, 1, N, "depart", 7, ("8", "4"), r"aire : $8 + 4 = 12$ cm²")
FIGURES["tr3687_q4"] = logo_aire(L87g, 1.5, V, "image", 7, ("18", "9"), r"aire : $18 + 9 = 27$ cm²")


# ================================================================== 3691 Q5 et Q6 : d'autres ombres
def ombre(d_fig, d_ecran, h_fig, U, ombre_txt, cotes):
    h = h_fig * d_ecran / d_fig
    s = [r"\begin{tikzpicture}[x=%scm,y=%scm,line cap=round,line join=round]" % (U, U)]
    s.append(r"\draw[otMuted,line width=.8pt] (-.8,0) -- (%s,0);" % f(d_ecran + 1.5))
    s.append(r"\draw[otMuted!60,line width=3pt] (%s,-.1) -- (%s,%s);" % (f(d_ecran + .35), f(d_ecran + .35), f(h + 1)))
    s.append(r"\draw[otOrange!90!black,line width=.8pt,dash pattern=on 3.5pt off 2pt] (0,0) -- (%s,%s);" % (f(d_ecran), f(h)))
    s.append(r"\draw[otNavy,line width=2pt] (%s,0) -- (%s,%s);" % (f(d_fig), f(d_fig), f(h_fig)))
    s.append(r"\draw[otGreenDark,line width=2pt] (%s,0) -- (%s,%s);" % (f(d_ecran), f(d_ecran), f(h)))
    s.append(r"\fill[otOrange] (0,0) circle (4pt);")
    s.append(r"\node[txt,text=otOrange!80!black,anchor=north] at (0,-.45) {lampe};")
    s.append(r"\node[txt,text=otNavy,anchor=west] at (%s,%s) {10 cm};" % (f(d_fig + .35), f(h_fig / 2 + .1)))
    s.append(r"\node[txt,text=otGreenDark,anchor=east] at (%s,%s) {%s};" % (f(d_ecran - .4), f(h / 2), ombre_txt))
    y = -2.3
    for x1, t, c in cotes:
        s.append(r"\draw[cote,%s] (0,%s) -- (%s,%s);" % (c, f(y), f(x1), f(y)))
        s.append(r"\node[txt,text=%s,anchor=north] at (%s,%s) {%s};" % (c, f(x1 / 2), f(y - .25), t))
        y -= 1.6
    s.append(r"\end{tikzpicture}")
    return "\n".join(s), h


FIGURES["tr3691_q5"], TRX["3691_q5"] = ombre(2, 20, 1, .36, r"ombre : $1$ m", [(2, "20 cm", "otGreenDark"), (20, "200 cm", "otMuted")])
FIGURES["tr3691_q6"], TRX["3691_q6"] = ombre(5, 30, 1, .27, r"$6 \times 10 = 60$ cm",
                                             [(5, "50 cm", "otMuted"), (30, r"300 cm : coefficient $300 \div 50 = 6$", "otGreenDark")])
