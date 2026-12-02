# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes outils (Vue, pave,
prisme_vertical, prisme_couche, cylindre, cyl_donnees, empilement, carres…), solides dessinés à l'échelle à partir
de leurs vraies dimensions. Les grandeurs dessinées ou calculées sont rangées dans TRX, recontrôlées par
verif_transition_277.py. Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
import math

TRX = {}
FLV = r"otGreenDark,line width=.8pt,-{Stealth[length=2mm]}"
FLN = r"otNavy,line width=.7pt,-{Stealth[length=2mm]}"


def _chaine(noms, w=1.4):
    """Unités de volume en cases, flèches « × 1 000 » au-dessus."""
    L = []
    for i, n in enumerate(noms):
        L += rect(i * w, 0, w, 0.6, "otSky", "otNavy,line width=.7pt")
        L.append(txt((i * w + w / 2, 0.3), n))
    for i in range(len(noms) - 1):
        L.append(r"\draw[%s] (%s,.68) to[bend left=35] node[midway,above=1pt,text=otGreenDark] {$\times 1\,000$} (%s,.68);"
                 % (FLV, f(i * w + w / 2 + .15), f((i + 1) * w + w / 2 - .15)))
    return L


# ============================================================== COURS
def cours_unites():
    L = _chaine(["m³", "dm³", "cm³", "mm³"])
    L.append(txt((2.8, -0.12), r"$1$ dm³ $= 1$ L \qquad $1$ cm³ $= 1$ mL\\$1$ m³ $= 1\,000$ L", "north", VE, ",align=center"))
    L.append(txt((2.8, -1.05), r"dans l'autre sens : $\div 1\,000$", "north", OR))
    TRX["cours_unites"] = (10 ** 3, 1000 * 1000)
    return tikz(L)


FIGURES["cours_unites"] = cours_unites()


def cours_deux_hauteurs():
    tri = [(0, 0), (7, 0), (2.5, 4)]
    s = 0.22
    L = base_triangle((0, 0), tri, s, r"$7$ cm", r"$4$ cm", fill=BASE_E, legende="la base")
    v = Vue(s, (2.35, 0))
    pc = prisme_couche(tri, 10, v, av=["A", "B", "C"], ar=["D", "E", "F"])
    L += pc.dessin(remplis={("A", "B", "C"): BASE_E}, speciaux={("B", "E"): "rep"})
    L.append(seg(pc.p((2.5, 0, 4)), pc.p((2.5, 0, 0)), "hauteurT"))
    L.append(milieu(pc.p("B"), pc.p("E"), r"$10$ cm", -1, 0.1, VE))
    L.append(txt((2.6, -0.45), r"orange : hauteur du triangle, pour l'aire $\mathcal{B}$", "north", OR))
    L.append(txt((2.6, -0.92), r"vert : hauteur du prisme, entre les deux bases", "north", VE))
    TRX["cours_deux_hauteurs"] = (7 * 4 / 2, 7 * 4 / 2 * 10, round(math.dist(pc.V["B"], pc.V["E"]), 9))
    return tikz(L)


FIGURES["cours_deux_hauteurs"] = cours_deux_hauteurs()


# ============================================================== 3050 : arêtes de même longueur
def tr3050_q7():
    base, h = PR3050
    v = Vue(0.8, (0, 0))
    pr = prisme_vertical(base, h, v, bas=["A", "B", "C"], haut=["D", "E", "F"])
    sp = {("A", "D"): "rep", ("B", "E"): "rep", ("C", "F"): "repc"}
    L = pr.dessin(remplis={("D", "E", "F"): BASE_V}, speciaux=sp)
    L.append(poly2([pr.p(k) for k in "DEF"], "vert"))
    for a, b in (("A", "D"), ("B", "E"), ("C", "F")):
        L += codage(pr.p(a), pr.p(b), 2, VE)
    L += [nd(pr.p("A"), "$A$", 225), nd(pr.p("B"), "$B$", 315), nd(pr.p("C"), "$C$", 15, 0.07),
          nd(pr.p("D"), "$D$", 135), nd(pr.p("E"), "$E$", 0, 0.08), nd(pr.p("F"), "$F$", 90)]
    x = pr.p("E")[0] + 0.55
    L.append(txt((x, pr.p("E")[1] + 0.2), r"$AD = BE = CF$\\(hauteur du prisme)", "west", VE, ",align=left"))
    L.append(txt((x, 0.7), r"face $DEF$ parallèle\\à la face $ABC$", "west", VE, ",align=left"))
    TRX["3050_q7"] = tuple(round(math.dist(pr.V[a], pr.V[b]), 9) for a, b in (("A", "D"), ("B", "E"), ("C", "F")))
    return tikz(L)


FIGURES["tr3050_q7"] = tr3050_q7()


# ============================================================== 3054 : un cube de plus
def tr3054_q4():
    H = dict(H3054)
    H[(0, 0)] += 1
    v = Vue(0.5, (0, 0))
    L = empilement(v, H, lambda i, j, k: "vert" if (i, j, k) == (0, 0, 1) else None)
    L.append(titre((0.95, -0.12), r"cube ajouté\\en vert"))
    face = [max(H[(i, 0)], H[(i, 1)]) for i in range(3)]
    x1 = 2.75
    L += vue_colonnes(x1, 0, face, 0.45, "otGreen!30", "otGreenDark")
    L.append(titre((x1 + 1.5 * 0.45, -0.12), r"vue de face\\inchangée"))
    L.append(txt((2.1, -0.95), r"volume : $11 + 1 = 12$ cm³", "north", VE))
    avant = [max(H3054[(i, 0)], H3054[(i, 1)]) for i in range(3)]
    TRX["3054_q4"] = (face == avant, sum(H.values()))
    return tikz(L)


FIGURES["tr3054_q4"] = tr3054_q4()


# ============================================================== 3047 : faces opposées du patron A
def tr3047_q4():
    u = 0.6
    cases = PATRONS_3047["A"]
    paires = (((1, 3), "otGreen!32"), ((4, 5), "otOrange!30"), ((0, 2), "otNavy!18"))
    coul = {}
    for (a, b), c in paires:
        coul[a] = coul[b] = c
    L = carres(cases, u, 0, 0, coul, NUMS_3047)
    x = 2.95
    for k, ((a, b), c) in enumerate(paires):
        y = 1.45 - k * 0.55
        L += rect(x, y - 0.14, 0.28, 0.28, c, "otNavy,line width=.5pt")
        L.append(txt((x + 0.38, y), r"faces $%d$ et $%d$" % (a + 1, b + 1), "west"))
    L.append(txt((2.3, -0.12), r"séparées par un seul carré : faces opposées", "north", VE))
    TRX["3047_q4"] = sorted((a + 1, b + 1) for (a, b), _ in paires)
    TRX["3047_q4_sep"] = [abs(cases[a][0] - cases[b][0]) + abs(cases[a][1] - cases[b][1]) == 2
                          and (cases[a][0] == cases[b][0] or cases[a][1] == cases[b][1]) for (a, b), _ in paires]
    return tikz(L)


FIGURES["tr3047_q4"] = tr3047_q4()


# ============================================================== 3045 : conversions
def tr3045_q1():
    L = _chaine(["m³", "dm³", "cm³", "mm³"])
    lignes = [r"a) $3 \times 1\,000 = 3\,000$ cm³", r"b) $4\,500 \div 1\,000 = 4{,}5$ dm³",
              r"c) $2{,}5 \times 1\,000 = 2\,500$ dm³", r"d) $750 \div 1\,000 = 0{,}75$ cm³"]
    L.append(txt((0.2, -0.12), r"\\".join(lignes), "north west", VE, ",align=left"))
    TRX["3045_q1"] = (3 * 1000, 4500 / 1000, 2.5 * 1000, 750 / 1000)
    return tikz(L)


def tr3045_q5():
    k = 0.008
    data = [(r"$380$ cm³", 380), (r"$0{,}4$ L", round(0.4 * 1000)), (r"$42$ cL", 42 * 10),
            (r"$0{,}000\,5$ m³", round(0.0005 * 10 ** 6))]
    L = []
    for i, (lab, val) in enumerate(data):
        y = -i * 0.55
        L += rect(0, y, val * k, 0.36, "otGreen!30", "otGreenDark,line width=.6pt")
        L.append(txt((-0.1, y + 0.18), lab, "east"))
        L.append(txt((val * k + 0.1, y + 0.18), r"$%d$ mL" % val, "west", VE))
    L.append(seg((0, 0.5), (0, -3 * 0.55 - 0.12), "otNavy,line width=.6pt"))
    L.append(txt((1.6, -3 * 0.55 - 0.25), r"tout en mL, du plus petit au plus grand", "north", VE))
    TRX["3045_q5"] = [v for _, v in data]
    return tikz(L)


FIGURES["tr3045_q1"] = tr3045_q1()
FIGURES["tr3045_q5"] = tr3045_q5()


# ============================================================== 3055 : retrouver une hauteur
def tr3055_q5():
    s = 0.3
    v = Vue(s, (0, 0))
    base = [(0, 0), (6, 0), (2, 5)]          # triangle d'aire 6 × 5 ÷ 2 = 15
    h = 105 / 15
    pr = prisme_vertical(base, h, v, bas=["a", "b", "c"], haut=["d", "e", "f"])
    L = pr.dessin(remplis={("d", "e", "f"): BASE_V}, speciaux={("b", "e"): "rep"})
    L.append(poly2([pr.p(k) for k in "def"], "vert"))
    L.append(nd(lerp(pr.p("b"), pr.p("e"), 0.5), r"$h = 7$ cm", 0, 0.1, VE))
    L.append(txt((pr.p("f")[0] + 0.45, pr.p("f")[1] + 0.05), r"$\mathcal{B} = 15$ cm²", "west", VE))
    L.append(txt((1.2, -0.15), r"$15 \times h = 105$\\$h = 105 \div 15 = 7$ cm", "north", VE, ",align=center"))
    TRX["3055_q5"] = (6 * 5 / 2, round(math.dist(pr.V["b"], pr.V["e"]), 9), 15 * 7)
    return tikz(L)


FIGURES["tr3055_q5"] = tr3055_q5()


# ============================================================== 3051 : cylindres
def tr3051_q2():
    s = 0.2
    xc, r, h = 1.3, 4 * s, 5 * s
    L = cyl_donnees(xc, 0, r, h, lab_d=r"$d = 8$ cm", lab_h=r"$h = 5$ cm", corrige=True)
    cx, cy = 3.7, 0.55
    L += [r"\fill[%s] %s circle (%s);" % (BASE_V, Q((cx, cy)), f(r)), r"\draw[vert] %s circle (%s);" % (Q((cx, cy)), f(r)),
          seg((cx, cy), (cx + r, cy), "rep"), pt((cx, cy), VE, 1.3),
          txt((cx + r + 0.1, cy), r"$r = 4$ cm", "west", VE),
          txt((cx, cy - r - 0.1), r"$\mathcal{B} = \pi \times 4^2 = 16\pi$ cm²", "north", VE)]
    L.append(txt((2.6, -0.95), r"$V = 16\pi \times 5 = 80\pi \approx 251{,}3$ cm³", "north", VE))
    TRX["3051_q2"] = (8 / 2, 4 ** 2, 16 * 5, round(80 * math.pi, 1))
    return tikz(L)


def tr3051_q4():
    k = 0.009
    data = [("3", 60, r"$60\pi$\\$\approx 188{,}5$"), ("2", 80, r"$80\pi$\\$\approx 251{,}3$"),
            ("1", 90, r"$90\pi$\\$\approx 282{,}7$")]
    L = []
    for i, (n, c, lab) in enumerate(data):
        x = i * 1.7
        hb = c * math.pi * k
        L += rect(x, 0, 0.8, hb, "otGreen!30", "otGreenDark,line width=.6pt")
        L.append(txt((x + 0.4, hb + 0.06), lab, "south", VE, ",align=center"))
        L.append(titre((x + 0.4, -0.1), "cylindre %s" % n))
    L.append(seg((-0.25, 0), (2 * 1.7 + 1.05, 0), "otNavy,line width=.6pt"))
    L.append(txt((2.1, -0.6), r"volumes en cm³ : $60\pi < 80\pi < 90\pi$", "north", VE))
    TRX["3051_q4"] = [n for n, c, _ in sorted(data, key=lambda d: d[1])]
    return tikz(L)


def tr3051_q5():
    s = 0.2
    L = []
    for xc, r, nom, calc in ((1.3, 3, r"moitié du\\cylindre 1", r"$\pi \times 3^2 \times 5 = 45\pi$"),
                             (4.6, 4, r"cylindre 2", r"$\pi \times 4^2 \times 5 = 80\pi$")):
        L += cyl_donnees(xc, 0, r * s, 5 * s, lab_r=r"$%d$ cm" % r, lab_h=r"$5$ cm")
        L.append(txt((xc, -RY * r * s - 0.1), calc, "north", VE))
        L.append(titre((xc, 5 * s + RY * r * s + 0.5), nom, "south"))
    L.append(txt((2.95, -1.0), r"même hauteur, mais rayon $4$ cm au lieu de $3$ cm :\\$80\pi$ n'est pas $45\pi$",
                 "north", VE, ",align=center"))
    TRX["3051_q5"] = (3 ** 2 * 5, 4 ** 2 * 5, 90 / 2)
    return tikz(L)


FIGURES["tr3051_q2"] = tr3051_q2()
FIGURES["tr3051_q4"] = tr3051_q4()
FIGURES["tr3051_q5"] = tr3051_q5()


# ============================================================== 3061 : la boîte de 0,6 L
def tr3061_q4():
    s = 0.2
    v = Vue(s, (0, 0))
    pc = prisme_couche(TRI_3061, 25, v, av=["A", "B", "C"], ar=["D", "E", "F"])
    L = pc.dessin(remplis={("A", "B", "C"): BASE_V}, speciaux={("B", "E"): "rep"})
    L.append(poly2([pc.p(k) for k in "ABC"], "vert"))
    L.append(txt(pc.p((1.3, 0, 4.3)), r"$\mathcal{B}$", "center", VE))   # au-dessus de l'arête cachée [AD]
    L.append(milieu(pc.p("B"), pc.p("E"), r"$h = 25$ cm", -1, 0.1, VE))
    L.append(txt((1.3, -0.55), r"$V = 0{,}6$ L $= 600$ cm³ et $\mathcal{B} = 24$ cm²\\$24 \times h = 600$, donc $h = 600 \div 24 = 25$ cm",
                 "north", VE, ",align=center"))
    TRX["3061_q4"] = (6 * 8 / 2, round(math.dist(pc.V["B"], pc.V["E"]), 9), 0.6 * 1000 / 24)
    return tikz(L)


def tr3061_q5():
    t = 0.14
    P = lambda x, y: (t * x, t * y)
    L = []
    rects = ((0, 6), (6, 8), (14, 10))
    for xa, w in rects:
        L.append(fill2([P(xa, 0), P(xa + w, 0), P(xa + w, 25), P(xa, 25)], "otSky"))
    tri = (((6, 25), (14, 25), (6, 31)), ((6, 0), (14, 0), (6, -6)))
    for tr in tri:
        L.append(fill2([P(*q) for q in tr], BASE_V))
    L.append(poly2([P(0, 0), P(6, 0), P(6, -6), P(14, 0), P(24, 0), P(24, 25), P(14, 25), P(6, 31), P(6, 25), P(0, 25)],
                   "solide"))
    L += [seg(P(6, 0), P(6, 25), "fin"), seg(P(14, 0), P(14, 25), "fin"), seg(P(6, 25), P(14, 25), "fin"),
          seg(P(6, 0), P(14, 0), "fin")]
    for (xa, w) in rects:
        L.append(txt(P(xa + w / 2, 12.5), r"$%d$" % (w * 25)))
    for c in ((8, 27), (8, -2)):          # centre du cercle inscrit (rayon 2) : le nombre tient dans le triangle
        L.append(txt(P(*c), r"$24$", "center", VE))
    L += [txt(P(2.5, 0), r"$6$ cm", "north", OR), txt(P(19, 0), r"$10$ cm", "north", OR)]
    L += cote2(P(24, 0), P(24, 25), r"$25$ cm", -1, 0.2, OR)
    L.append(txt(P(12, -6), r"aires en cm² :\\$2 \times 24 + 150 + 200 + 250 = 648$", "north", VE, ",align=center,yshift=-2pt"))
    TRX["3061_q5"] = (6 * 25, 8 * 25, 10 * 25, 6 * 8 / 2, 2 * 24 + 6 * 25 + 8 * 25 + 10 * 25)
    return tikz(L)


FIGURES["tr3061_q4"] = tr3061_q4()
FIGURES["tr3061_q5"] = tr3061_q5()


# ============================================================== 3052 : l'étiquette, la contenance
def tr3052_q2():
    s = 0.11
    xc, r, h = 0.6, 5 * s, 11 * s
    L = cylindre(xc, 0, r, h, fond="otOrange!22")
    L.append(arc_ellipse(xc, 0, r, 180, 360, "rep"))
    x0 = xc + r + 1.0
    L.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (FLN, f(xc + r + 0.15), f(h / 2), f(x0 - 0.15), f(h / 2)))
    Lr = math.pi * 10 * s
    L += rect(x0, 0, Lr, h, "otOrange!22", "solide")
    L.append(seg((x0, 0), (x0 + Lr, 0), "rep"))
    L.append(txt((x0 + Lr / 2, -0.1), r"tour de la base : $\pi \times 10 \approx 31{,}4$ cm", "north", VE))
    L += cote2((x0 + Lr, 0), (x0 + Lr, h), r"$11$ cm", -1, 0.2, OR)
    TRX["3052_q2"] = (round(Lr / s, 6), round(math.pi * 10, 6), round(math.pi * 10, 1))
    return tikz(L)


def tr3052_q5():
    k = 0.2
    X = lambda val: (val - 840) * k
    L = [r"\draw[%s] (%s,0) -- (%s,0);" % (FLN, f(X(837)), f(X(873)))]
    for val in range(840, 871, 2):
        hh = 0.12 if val % 10 == 0 else 0.06
        L.append(seg((X(val), -hh), (X(val), hh), "otNavy,line width=.5pt"))
        if val % 10 == 0:
            L.append(txt((X(val), -0.15), r"$%d$" % val, "north"))
    for val, lab, c in ((850, r"$850$ mL\\annoncés", OR), (864, r"$\approx 864$ mL\\(la boîte)", VE)):
        L.append(pt((X(val), 0), c, 2.0))
        L.append(txt((X(val), 0.2), lab, "south", c, ",align=center"))
    y = 1.2
    L.append(r"\draw[otGreenDark,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%s,%s) -- (%s,%s);"
             % (f(X(850)), f(y), f(X(864)), f(y)))
    L.append(txt(((X(850) + X(864)) / 2, y + 0.06), r"$864 - 850 = 14$ mL vides", "south", VE))
    TRX["3052_q5"] = (round(275 * math.pi), round(275 * math.pi) - 850)
    return tikz(L)


FIGURES["tr3052_q2"] = tr3052_q2()
FIGURES["tr3052_q5"] = tr3052_q5()


# ============================================================== 3059 : la nouvelle hauteur de l'eau
def tr3059_q4():
    k = 0.07
    a, b, c = AQ
    rD, hD = DECOR
    monte = rD ** 2 * math.pi * hD / (a * b)
    L = [fill2([(0, 0), (a * k, 0), (a * k, (30 + monte) * k), (0, (30 + monte) * k)], "otNavy!12"),
         fill2([(0, 30 * k), (a * k, 30 * k), (a * k, (30 + monte) * k), (0, (30 + monte) * k)], "otGreen!70")]
    x1, x2 = (44 - rD) * k, (44 + rD) * k
    L += rect(x1, 0, x2 - x1, hD * k, "otSky", "solide")
    L.append(seg((0, 30 * k), (a * k, 30 * k), "otNavy!70,line width=.5pt,dash pattern=on 2pt off 1.5pt"))
    L.append(poly2([(0, c * k), (0, 0), (a * k, 0), (a * k, c * k)], "solide", cycle=False))
    L += cote2((x1, 0), (x1, hD * k), r"$20$ cm", 1, 0.15, OR)
    L += cote2((0, 0), (0, (30 + monte) * k), r"$\approx 30{,}9$ cm", 1, 0.25, VE)
    L.append(txt((a * k / 2, -0.12), r"le décor ($20$ cm) est sous l'eau ($30$ cm)\\l'eau monte de $1\,571 \div 1\,800 \approx 0{,}87$ cm",
                 "north", VE, ",align=center"))
    TRX["3059_q4"] = (round(monte, 2), round(30 + monte, 1), hD < 30)
    return tikz(L)


FIGURES["tr3059_q4"] = tr3059_q4()


# ============================================================== 3041 : les deux patrons
def tr3041_q2():
    t = 0.12
    P = lambda x, y: (t * x, t * y)
    L = []
    for xa, w in ((0, 6), (6, 5), (11, 5)):
        L.append(fill2([P(xa, 0), P(xa + w, 0), P(xa + w, 25), P(xa, 25)], "otSky"))
    for tr in (((0, 25), (6, 25), (3, 29)), ((0, 0), (6, 0), (3, -4))):
        L.append(fill2([P(*q) for q in tr], BASE_V))
    L.append(poly2([P(0, 0), P(3, -4), P(6, 0), P(16, 0), P(16, 25), P(6, 25), P(3, 29), P(0, 25)], "solide"))
    L += [seg(P(6, 0), P(6, 25), "fin"), seg(P(11, 0), P(11, 25), "fin"), seg(P(0, 25), P(6, 25), "fin"),
          seg(P(0, 0), P(6, 0), "fin")]
    for xa, w in ((0, 6), (6, 5), (11, 5)):
        L.append(txt(P(xa + w / 2, 12.5), r"$%d$" % w, "center", OR))
    L += cote2(P(16, 0), P(16, 25), r"$25$ cm", -1, 0.18, OR)
    L.append(titre(P(8, 29), "A", "south"))
    # B : rectangle 15 × 5π et deux disques de rayon 2,5
    x0 = P(16, 0)[0] + 1.5
    Lr, h, r = 5 * math.pi * t, 15 * t, 2.5 * t
    y0 = 0.55
    L += rect(x0, y0, Lr, h, "otOrange!22", "solide")
    for cx, cy in ((x0 + 0.25 * Lr, y0 + h + r), (x0 + 0.75 * Lr, y0 - r)):
        L += [r"\fill[otSky] %s circle (%s);" % (Q((cx, cy)), f(r)), r"\draw[solide] %s circle (%s);" % (Q((cx, cy)), f(r))]
    L.append(txt((x0 + Lr / 2, y0 + h / 2), r"$\approx 15{,}7$", "center", VE))
    L += cote2((x0 + Lr, y0), (x0 + Lr, y0 + h), r"$15$ cm", -1, 0.18, OR)
    L.append(txt((x0 + 0.25 * Lr + r + 0.08, y0 + h + r), r"$r = 2{,}5$ cm", "west", OR))
    L.append(titre((x0 + Lr / 2, P(8, 29)[1]), "B", "south"))
    L.append(txt((x0 + Lr / 2, y0 - 2 * r - 0.1), r"longueur : $\pi \times 5 \approx 15{,}7$ cm", "north", VE))
    TRX["3041_q2"] = (round(5 * math.pi, 1), 6 + 5 + 5, round(Lr / t, 6))
    return tikz(L)


FIGURES["tr3041_q2"] = tr3041_q2()
