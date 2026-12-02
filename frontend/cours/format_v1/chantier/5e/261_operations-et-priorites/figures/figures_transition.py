# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : arbre(), aire(),
division(), ecran(), barre()). Toutes les valeurs sont recalculées ici (fractions exactes) ; TRX est relu par
verif_transition_261.py. Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""

TRX = {}
ORANGE = "otOrange!85!black"
FT = r"\otMedium\fontsize{9}{11}\selectfont"
PREAMBULE_EXTRA += r"""
\tikzset{resFaux/.style={draw=otOrange!85!black,line width=.9pt,rounded corners=2pt,fill=otOrange!12,
    minimum width=1.05cm,minimum height=.6cm,inner sep=2pt,text=otOrange!85!black}}
"""


def pic(L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c="otInk"):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def un(expr, legende=None, faux=False, nom=None, sep=1.4, dy=1.75):
    """Un arbre de calcul corrigé (cases vertes, ou orange si faux) et une légende dessous."""
    code, r, fe = arbre(expr, "corrige", sep=sep, dy=dy)
    if faux:
        code = code.replace("resVert", "resFaux")
    TRX[nom] = evalue(expr)
    L = [code]
    if legende:
        L.append(T((fe[0]["x"] + fe[-1]["x"]) / 2, -.85, legende, "base", ORANGE if faux else VERT))
    return pic(L)


def deux(e1, e2, t1, t2, l1, l2, faux2=False, nom=None, sep=1.15, gap=2.2):
    """Deux arbres côte à côte : titre (l'expression) au-dessus, légende (nature ou verdict) dessous."""
    c1, r1, f1 = arbre(e1, "corrige", sep=sep, pref="a")
    x0 = f1[-1]["x"] + gap
    c2, r2, f2 = arbre(e2, "corrige", x0=x0, sep=sep, pref="b")
    if faux2:
        c2 = c2.replace("resVert", "resFaux")
    TRX[nom] = (evalue(e1), evalue(e2))
    haut = max(r1["niv"], r2["niv"]) * 1.75 + .5
    L = [c1, c2]
    for fe, t, l, c in ((f1, t1, l1, VERT), (f2, t2, l2, ORANGE if faux2 else VERT)):
        xm = (fe[0]["x"] + fe[-1]["x"]) / 2
        L += [T(xm, haut + .12, t, "base", "otNavy") if t else "", T(xm, -.85, l, "base", c)]
    return pic(L)


def tableau(entetes, lignes, larg, h=.52, verts=(), gauche=False):
    """Tableau dessiné ; verts = cellules (ligne, colonne) mises en valeur (ligne 0 = 1re ligne de valeurs)."""
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for (i, j) in verts:
        L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-n * h)))
    for j, e in enumerate(entetes):
        L.append(r"\node[text=otNavy,font=%s] at (%s,%s) {%s};" % (FT, f((X[j] + X[j + 1]) / 2), f(-h / 2), e))
    for i, ligne in enumerate(lignes):
        for j, v in enumerate(ligne):
            c = VERT if (i, j) in verts else "otInk"
            if gauche and j == 0:
                L.append(r"\node[anchor=west,text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f(X[0] + .12), f(-(i + 1.5) * h), v))
            else:
                L.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f((X[j] + X[j + 1]) / 2), f(-(i + 1.5) * h), v))
    return L, X[-1], -n * h


def ecran_large(nom, y, saisie, resultat, titre, coul, w=7.4):
    """Écran de calculatrice plus large que ecran() (saisies longues)."""
    return [r"\draw[otNavy,line width=.9pt,rounded corners=4pt,fill=otSky] (0,%s) rectangle (%s,%s);" % (f(y), f(w), f(y + 1.45)),
            r"\node[anchor=north west,text=otInk,inner sep=0pt,font=\otMedium\fontsize{11}{13}\selectfont] at (.25,%s) {%s};" % (f(y + 1.23), saisie),
            r"\node[anchor=south east,text=%s,inner sep=0pt,font=\otMedium\bfseries\fontsize{13}{15}\selectfont] at (%s,%s) {%s};" % (coul, f(w - .25), f(y + .18), resultat),
            r"\node[anchor=south west,text=%s,inner sep=0pt] at (0,%s) {%s};" % (coul, f(y + 1.57), titre)]


Fr = Fraction

# ============================================================== 2709 : calculer dans le bon ordre
FIGURES["tr2709_q1"] = un(("+", "15", ("*", "5", "4")), r"$5 \times 4$ d'abord", nom="2709_A")
FIGURES["tr2709_q2"] = un(("-", "40", ("*", ("/", "12", "4"), "2")), r"$\div$ puis $\times$, puis $-$", nom="2709_B")
FIGURES["tr2709_q3"] = un(("*", ("/", "30", "5"), "3"), "de gauche à droite", nom="2709_C")
FIGURES["tr2709_q4"] = un(("+", ("-", ("-", "50", "20"), "8"), "3"), "de gauche à droite", nom="2709_D")
FIGURES["tr2709_q6"] = deux(("*", ("/", "30", "5"), "3"), ("/", "30", ("*", "5", "3")),
                            r"$30 \div 5 \times 3$", r"calcul de Léa", "juste : $18$", r"faux : $\times$ avant $\div$",
                            faux2=True, nom="2709_lea")

# ============================================================== 2710 : parenthèses et crochets
FIGURES["tr2710_q1"] = deux(("*", "3", ("+", "8", "2")), ("+", ("*", "3", "8"), "2"),
                            r"$A = 3 \times (8 + 2)$", r"$B = 3 \times 8 + 2$", "un produit", "une somme", nom="2710_AB")
FIGURES["tr2710_q2"] = un(("/", ("-", "25", "5"), ("-", "6", "2")), "les deux parenthèses, puis la division", nom="2710_C")
FIGURES["tr2710_q3"] = un(("*", "2", ("-", "15", ("+", "4", "3"))), "de l'intérieur vers l'extérieur", nom="2710_D")
FIGURES["tr2710_q4"] = un(("/", ("+", ("*", ("-", "9", "3"), "4"), "6"), "5"), r"le crochet, puis $\div 5$", nom="2710_E", sep=1.25)
FIGURES["tr2710_q6a"] = un(("-", ("*", ("+", "4", "6"), "5"), "2"), r"a) $(4 + 6) \times 5 - 2 = 48$", nom="2710_a", sep=1.25)
FIGURES["tr2710_q6b"] = un(("*", ("+", "4", "6"), ("-", "5", "2")), r"b) $(4 + 6) \times (5 - 2) = 30$", nom="2710_b", sep=1.25)

# ============================================================== 2716 : vocabulaire
FIGURES["tr2716_q2a"] = deux(("+", "5", ("*", "3", "6")), ("*", ("+", "5", "3"), "6"),
                             r"$F = 5 + 3 \times 6$", r"$G = (5 + 3) \times 6$", "une somme", "un produit", nom="2716_FG")
FIGURES["tr2716_q2b"] = deux(("-", "40", ("/", "20", "4")), ("/", ("-", "40", "20"), "4"),
                             r"$H = 40 - 20 \div 4$", r"$K = (40 - 20) \div 4$", "une différence", "un quotient", nom="2716_HK")
FIGURES["tr2716_q3"] = deux(("*", "6", ("+", "4", "5")), ("+", "6", ("*", "4", "5")),
                            r"a) $6 \times (4 + 5)$", r"b) $6 + 4 \times 5$", "un produit", "une somme", nom="2716_ab")
FIGURES["tr2716_q4"] = deux(("*", "3", ("-", "12", "7")), ("+", ("/", "20", "4"), "6"),
                            r"$L = 3 \times (12 - 7)$", r"$M = 20 \div 4 + 6$", "un produit", "une somme", nom="2716_LM")

# ============================================================== 2717 : calcul mental (modèles d'aire)
def aire_ne(k, a, b, w1, w2):
    """Modèle d'aire du chapitre, avec la mention « longueurs pas à l'échelle » (les parts ne sont pas proportionnelles)."""
    note = r"\node[anchor=north,text=otMuted,font=\otRegular\fontsize{8.5}{10}\selectfont] at (%s,-.8) {longueurs pas à l'échelle};" % f((w1 + w2) / 2)
    return aire(k, a, b, True, w1=w1, w2=w2).replace(r"\end{tikzpicture}", note + "\n" + r"\end{tikzpicture}")


FIGURES["tr2717_q3"] = aire_ne("23", "100", "1", 3.6, 1.6)
FIGURES["tr2717_q4"] = aire_ne("37", "8", "2", 3.2, 1.6)
TRX["2717"] = (23 * 100 + 23 * 1, 37 * 8 + 37 * 2)

# ============================================================== 2706 : diviser par un décimal
FIGURES["tr2706_q4"] = division("235,0", 4, "25", "9,4",
                                [("225", 2, True), ("100", 3, False), ("100", 3, True), ("0", 3, False)])
TRX["2706"] = (Fr(235, 25), Fr(235, 100) / Fr(25, 100))


def jus():
    L = [r"\fill[otNavy!22] (0,0) rectangle (1.3,1.55);",
         r"\draw[otNavy,line width=.9pt,line join=round] (0,1.9) -- (0,0) -- (1.3,0) -- (1.3,1.9);",
         r"\draw[otNavy,line width=.9pt] (1.3,1.55) .. controls (1.85,1.5) and (1.85,.55) .. (1.3,.5);",
         T(.65, .78, "$2{,}35$ L")]
    x, H, Lb = 4.0, 1.0, .5
    pts = [(x, 0), (x, H), (x + .16, H + .2), (x + .16, H + .45), (x + Lb - .16, H + .45), (x + Lb - .16, H + .2), (x + Lb, H), (x + Lb, 0)]
    L.append(r"\fill[otNavy!22] (%s,0) rectangle (%s,%s);" % (f(x), f(x + Lb), f(H)))
    L.append(r"\draw[otNavy,line width=.8pt,line join=round] %s -- cycle;" % " -- ".join("(%s,%s)" % (f(a), f(b)) for a, b in pts))
    L.append(T(x + Lb / 2, -.12, "$0{,}25$ L", "north"))
    L.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (2.1,.8) -- (3.75,.8);")
    L.append(T(2.92, .95, "on verse", "south", "otMuted"))
    return pic(L)


FIGURES["en2706"] = jus()

# ============================================================== 2714 : calculatrice et ordre de grandeur
FIGURES["tr2714_q4"] = pic([ecran("e1", 0, 0, r"(12,6+5,4)÷(3×1,5)", "4", coul_res=VERT, titre="Bonne saisie", coul_titre=VERT),
                            ecran("e2", 0, -2.35, r"(12,6+5,4)÷3×1,5", "9", coul_res=ORANGE,
                                  titre=r"Sans parenthèses en bas : $18 \div 3 \times 1{,}5$", coul_titre=ORANGE)])
TRX["2714"] = ((Fr(126, 10) + Fr(54, 10)) / (3 * Fr(15, 10)), (Fr(126, 10) + Fr(54, 10)) / 3 * Fr(15, 10))


def grandeur():
    u = 6.6 / 400
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(420 * u)]
    for v in (0, 100, 200, 300, 400):
        L += [r"\draw[otMuted,line width=.7pt] (%s,-.07) -- (%s,.07);" % (f(v * u), f(v * u)), T(v * u, -.12, "$%d$" % v, "north", "otMuted")]
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(39.52 * u)), T(39.52 * u, .14, r"$39{,}52$ : juste", "south", VERT),
          r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(395.2 * u)), T(395.2 * u, .14, r"$395{,}2$ : faux", "south", ORANGE),
          T(39.52 * u, -.7, r"estimation : $8 \times 5 = 40$", "north west", "otNavy")]
    return pic(L)


FIGURES["tr2714_q5"] = grandeur()
TRX["2714_q5"] = Fr(76, 10) * Fr(52, 10)

# ============================================================== 2705 : un cinquième atelier ?
def cinquieme():
    k = 6.4 / Fr(915, 10)
    seg = [(float(Fr(171, 10) * k), r"$17{,}10$", "otSky", "otInk")] * 4 + [(float(6 * k), "$6$", "otOrange!30", "otInk"),
                                                                           (float(Fr(171, 10) * k), r"$17{,}10$", "otOrange!14", ORANGE)]
    code1, x1 = barre(seg, y=1.6, h=.75)
    code2, x2 = barre([(float(80 * k), r"budget : $80$ €", "otGreen!14", VERT)], y=0, h=.75)
    TRX["2705"] = (4 * Fr(171, 10) + 6 + Fr(171, 10), 4 * Fr(171, 10) + 6 + Fr(171, 10) - 80)
    xb = float(80 * k)
    return pic([code1, code2,
                T(0, 2.5, "$5$ ateliers et la livraison", "south west", "otNavy"),
                r"\draw[accolV] (%s,2.47) -- (%s,2.47) node[midway,above=6pt,text=%s] {$11{,}50$ € de trop};" % (f(xb), f(x1), ORANGE),
                r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 1.5pt] (%s,.75) -- (%s,1.6);" % (f(xb), f(xb)),
                T(x1 / 2, -.15, r"$4 \times 17{,}10 + 6 + 17{,}10 = 91{,}50$ €", "north", "otInk")])


FIGURES["tr2705_q6"] = cinquieme()

# ============================================================== 2723 : deux tarifs
def tarifs():
    L = []
    for y, nom, fo, pp in ((1.3, "tarif A", "28", "3{,}50"), (0, "tarif B", "15", "4{,}20")):
        code, x = barre([(2.0, r"forfait $%s$ €" % fo, "otOrange!30", "otInk")]
                        + [(.95, "$%s$" % pp, "otSky", "otInk")] * 3, y=y, h=.7, x0=1.5)
        L += [code, T(1.35, y + .35, nom, "east", "otNavy"), T(x + .15, y + .35, r"$\ldots$", "west")]
    L += [T(1.5 + 2.0 + 1.425, -.12, "une case par personne", "north", "otMuted")]
    return pic(L)


FIGURES["en2723"] = tarifs()
prixA = {n: 28 + n * Fr(35, 10) for n in range(17, 21)}
prixB = {n: 15 + n * Fr(42, 10) for n in range(17, 21)}
TRX["2723"] = (prixA, prixB)
lignes, verts = [], []
for i, n in enumerate(range(17, 21)):
    lignes.append(["$%d$" % n, "$%s$" % fr(prixA[n]), "$%s$" % fr(prixB[n])])
    verts.append((i, 1) if prixA[n] < prixB[n] else (i, 2))
L, W, H = tableau(["personnes", "tarif A (€)", "tarif B (€)"], lignes, [1.9, 2.0, 2.0], verts=verts)
FIGURES["tr2723_q3"] = pic(L + [T(W / 2, H - .15, "en vert : le tarif le moins cher", "north", VERT)])


def ecarts():
    u = .36
    L = [r"\draw[%s,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,-.35) -- (%s,1.95);" % ("otNavy", f(13 * u), f(13 * u)),
         T(13 * u, 1.95, "écart des forfaits : $13$ €", "south", "otNavy")]
    for y, n, c, rem in ((1.0, 18, ORANGE, "otOrange!25"), (0, 19, VERT, "otGreen!30")):
        v = n * Fr(7, 10)
        L += [r"\fill[%s] (0,%s) rectangle (%s,%s);" % (rem, f(y), f(float(v) * u), f(y + .6)),
              r"\draw[%s,line width=.8pt] (0,%s) rectangle (%s,%s);" % (c, f(y), f(float(v) * u), f(y + .6)),
              T(-.12, y + .3, "$%d$ pers." % n, "east", "otInk"),
              T(float(v) * u / 2 - .4, y + .3, r"$%d \times 0{,}70 = %s$" % (n, fr(v)), "center", c)]
    L += [T(13 * u + .45, .3, "A moins cher", "west", VERT), T(13 * u + .45, 1.3, "B moins cher", "west", ORANGE)]
    TRX["2723_q4"] = (18 * Fr(7, 10), 19 * Fr(7, 10))
    return pic(L)


FIGURES["tr2723_q4"] = ecarts()

# ============================================================== 2724 : la facture du vendeur
FIGURES["tr2724_q4"] = un(("+", ("*", "4", ("-", ("*", "6", "1,75"), "3")), "5"),
                          r"la remise de $3$ € est retirée $4$ fois", faux=True, nom="2724_V", sep=1.3, dy=1.6)


# ============================================================== 2707 : la sortie
def classes():
    code, x = barre([(1.7, r"$26$ élèves", "otSky", "otInk"), (1.7, r"$26$ élèves", "otSky", "otInk"),
                     (1.7, r"$24$ élèves", "otSky", "otInk"), (1.85, r"$6$ adultes", "otOrange!30", "otInk")], h=.75)
    return pic([code, r"\draw[accol] (0,.87) -- (5.1,.87) node[midway,above=6pt,text=otInk] {trois classes de 5e};"])


FIGURES["en2707"] = classes()
FIGURES["tr2707_q6"] = pic(ecran_large("z1", 2.35, r"420+76×12,5+82×6,5−725÷76", r"1893,46…", r"Saisie de Zoé : seul $725$ est divisé", ORANGE)
                           + ecran_large("z2", 0, r"(420+76×12,5+82×6,5−725)÷76", "15,5", "Bonne saisie", VERT))
TRX["2707"] = (420 + 76 * Fr(125, 10) + 82 * Fr(65, 10) - Fr(725, 76), (420 + 76 * Fr(125, 10) + 82 * Fr(65, 10) - 725) / 76)

# ============================================================== cours
L, W, H = tableau(["calcul", "résultat", "nombres"],
                  [[r"$14 + 6 = 20$", "somme", "termes"], [r"$14 - 6 = 8$", "différence", "termes"],
                   [r"$14 \times 6 = 84$", "produit", "facteurs"], [r"$84 \div 6 = 14$", "quotient", "dividende, diviseur"]],
                  [2.5, 1.9, 3.5], verts=[(i, 1) for i in range(4)])
FIGURES["cours_vocabulaire"] = pic(L)
FIGURES["cours_nature"] = deux(("+", "9", ("*", "5", "3")), ("*", ("+", "9", "5"), "3"),
                               r"$9 + 5 \times 3$", r"$(9 + 5) \times 3$", "une somme", "un produit", nom="cours_nature")
FIGURES["cours_gauche_droite"] = deux(("*", ("/", "24", "3"), "2"), ("/", "24", ("*", "3", "2")),
                                      r"$24 \div 3 \times 2$", r"$24 \div (3 \times 2)$", "juste : de gauche à droite",
                                      "autre calcul", faux2=True, nom="cours_gd")
FIGURES["cours_crochets"] = un(("-", "50", ("+", ("*", "4", ("-", "7", "2")), "3")), "du plus intérieur au sommet", nom="cours_C")
FIGURES["cours_calculatrice"] = pic([ecran("c1", 0, 0, r"(45+27)÷(3,5+2,5)", "12", coul_res=VERT,
                                           titre=r"Calculer $\dfrac{45 + 27}{3{,}5 + 2{,}5}$")])
TRX["cours_calc"] = (45 + 27) / (Fr(35, 10) + Fr(25, 10))
