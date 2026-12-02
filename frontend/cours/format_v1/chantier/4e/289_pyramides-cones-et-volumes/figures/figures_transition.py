# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées dans figures.py : mêmes outils (tikz, fill2, poly2, seg,
nd, txt, milieu, angle_droit2, patron_pyramide, cone_fig…) et mêmes styles. Les nouvelles figures sont des vues à plat
(faces en vraie grandeur, coupes, patrons, barres) : pas de nouvelle perspective, donc pas de nouvelle arête cachée
à risque. Noms : tr<id>_q<k> = corrigé de l'exercice <id>, question k."""

TRX = {}   # valeurs recalculées, relues par verif_transition_289.py


def barre(x0, y, L, h, style, texte=None, coul="otInk"):
    s = [fill2([(x0, y), (x0 + L, y), (x0 + L, y + h), (x0, y + h)], style),
         poly2([(x0, y), (x0 + L, y), (x0 + L, y + h), (x0, y + h)], "otNavy,line width=.6pt")]
    if texte:
        s.append(txt((x0 + L / 2, y + h / 2), texte, "center", coul))
    return s


def legende(x, y, texte, coul=VE):
    return txt((x, y), texte, "north", coul, ",align=center")


# ================================================================== 3692 : face latérale, base vraie, patron
def face_3692():
    # face SAB en vraie grandeur : base 5, triangle isocèle en S (arête latérale calculée avec la pyramide 5 × 5, h 5,6)
    c, h, s = 5, 5.6, .5
    al = math.sqrt(h ** 2 + 2 * (c / 2) ** 2)
    TRX["3692_arete"] = al
    hf = math.sqrt(al ** 2 - (c / 2) ** 2)
    A, B, S = (0, 0), (c * s, 0), (c * s / 2, hf * s)
    L = [fill2([A, B, S], "otOrange!20"), poly2([A, B, S], "solide"),
         seg((c * s / 2, 0), S, "otMuted,line width=.5pt,dash pattern=on 2pt off 1.5pt"),
         angle_droit2((c * s / 2, 0), (1, 0), (0, 1), 0.13, ANG),
         nd(A, "$A$", 225), nd(B, "$B$", 315), nd(S, "$S$", 90)]
    for p, q in ((A, S), (B, S)):
        m = lerp(p, q, .5)
        d = (q[1] - p[1], -(q[0] - p[0]))
        n = math.hypot(*d)
        L.append(seg((m[0] - .1 * d[0] / n, m[1] - .1 * d[1] / n), (m[0] + .1 * d[0] / n, m[1] + .1 * d[1] / n),
                     "otGreenDark,line width=.8pt"))
    L.append(legende(c * s / 2, -.35, r"$SA = SB$ : la face $SAB$ est un triangle isocèle en $S$"))
    return tikz(L)


def base_3692():
    v = Vue(.55, (0, 0))
    pts = [v(0, 0, 0), v(5, 0, 0), v(5, 5, 0), v(0, 5, 0)]
    # le carré seul, vu de biais : aucun côté n'est caché (pas de pyramide devant)
    L = [fill2(pts, "otSky"), poly2(pts, "solide")]
    for p, n, a in zip(pts, "ABCD", (225, 315, 30, 150)):
        L.append(nd(p, f"${n}$", a))
    L.append(txt((v(2.5, 0, 0)[0], -.45), r"vue en perspective :\\un parallélogramme", "north", "otMuted", ",font=\\small,align=center"))
    o = 5.0
    sq = [(o, 0), (o + 3, 0), (o + 3, 3), (o, 3)]
    L += [fill2(sq, "otGreen!14"), poly2(sq, "rep")]
    for p, n, a in zip(sq, "ABCD", (225, 315, 45, 135)):
        L.append(nd(p, f"${n}$", a))
    for i in range(4):
        p, q = sq[i], sq[(i + 1) % 4]
        L.append(angle_droit2(p, (q[0] - p[0], q[1] - p[1]), (sq[i - 1][0] - p[0], sq[i - 1][1] - p[1]), .2, ANGV))
    L.append(txt((o + 1.5, -.45), r"en vraie grandeur :\\un carré", "north", VE, ",font=\\small,align=center"))
    return tikz(L)


def patron_3692():
    L, P_ = patron_pyramide(1.6, 1.6 * TRX["3692_arete"] / 5, (0, 0))
    L += [txt((0, 0), "base", "center", "otInk", ",font=\\small")]
    L.append(legende(0, P_["E"][1] - .25, r"un carré et quatre triangles isocèles superposables"))
    return tikz(L)


FIGURES["tr3692_q2"] = face_3692()
FIGURES["tr3692_q6"] = base_3692()
FIGURES["tr3692_q7"] = patron_3692()


# ================================================================== 3693 : le triangle qui tourne, le disque de base
def rotation_3693():
    s = .62
    O, S, A = (0, 0), (0, 4 * s), (3 * s, 0)
    L = [seg((0, -.5), (0, 4 * s + .8), "otMuted,line width=.6pt,dash pattern=on 4pt off 2pt"),
         fill2([O, S, A], "otGreen!18"), poly2([O, S, A], "rep"),
         angle_droit2(O, (1, 0), (0, 1), .15, ANGV),
         nd(S, "$S$", 20), nd(O, "$O$", 225), nd(A, "$A$", 315),
         nd(lerp(O, S, .5), "$4$ cm", 180, .1, OR), nd(lerp(O, A, .5), "$3$ cm", 270, .08, OR),
         rf"\draw[otOrange!85!black,line width=.8pt,-{{Stealth[length=2mm]}}] (-.45,{f(4 * s + .5)}) arc[start angle=200,end angle=340,x radius=.48,y radius=.16];",
         txt((-.55, 4 * s + .85), r"axe $(SO)$", "south east", "otMuted", ",font=\\small"),
         legende(.9, -.55, r"$SOA$ tourne autour de $(SO)$ :\\il décrit le cône")]
    return tikz(L)


def disque_3693():
    r = 1.1
    L = [rf"\fill[otSky] (0,0) circle ({f(r)});", rf"\draw[solide] (0,0) circle ({f(r)});",
         pt((0, 0)), seg((0, 0), (r, 0), "rep"), nd((r / 2, 0), "$3$ cm", 90, .05, VE), nd((0, 0), "$O$", 225),
         legende(0, -r - .2, r"$\pi \times 3^2 = 9\pi \approx 28{,}27$ cm²")]
    TRX["3693_aire"] = 9 * math.pi
    return tikz(L)


FIGURES["tr3693_q3"] = rotation_3693()
FIGURES["tr3693_q6"] = disque_3693()


# ================================================================== 3694 Q1 : la base carrée
def base_3694():
    u = .45
    L = []
    for i in range(7):
        L.append(seg((i * u, 0), (i * u, 6 * u), "otRule,line width=.4pt"))
        L.append(seg((0, i * u), (6 * u, i * u), "otRule,line width=.4pt"))
    L += [poly2([(0, 0), (6 * u, 0), (6 * u, 6 * u), (0, 6 * u)], "solide"),
          nd((3 * u, 0), "$6$ cm", 270, .06, OR), nd((6 * u, 3 * u), "$6$ cm", 0, .06, OR),
          legende(3 * u, -.55, r"$\mathcal{B} = 6 \times 6 = 36$ cm²")]
    return tikz(L)


FIGURES["tr3694_q1"] = base_3694()


# ================================================================== 3697 : l'escalier des conversions, l'aquarium
def conversions():
    L = []
    for i, (u, c) in enumerate((("m³", "$1\\,000$ L"), ("dm³", "L"), ("cm³", "mL"))):
        x = i * 2.6
        L.append(txt((x, 0), u, "center", "otNavy", ",draw=otNavy,rounded corners=2pt,minimum width=1.2cm,inner sep=3pt"))
        L.append(txt((x, -.85), "$=$ " + c if i else r"$=$ $1\,000$ L", "center", VE))
        if i:
            L.append(rf"\draw[otOrange!85!black,line width=.8pt,-{{Stealth[length=2mm]}}] ({f(x - 1.9)},.15) -- ({f(x - .7)},.15);")
            L.append(txt((x - 1.3, .25), r"$\times 1\,000$", "south", OR))
    L.append(legende(2.6, -1.35, r"$60$ cm³ $= 60$ mL $= 6$ cL $= 0{,}06$ L"))
    return tikz(L)


def aquarium_3697():
    v = Vue(.07, (0, 0))
    pv = pave(50, 30, 40, v)
    L = pv.dessin()
    A, B, Cc, D = v(0, 0, 0), v(50, 0, 0), v(50, 30, 0), v(0, 0, 40)
    L += [milieu(A, B, "$50$ cm", -1, .1, OR), milieu(B, Cc, "$30$ cm", -1, .1, OR),
          milieu(A, D, "$40$ cm", 1, .1, OR),
          legende(v(25, 0, 0)[0], -.5, r"$50 \times 30 \times 40 = 60\,000$ cm³ $= 60$ L")]
    TRX["3697_aquarium"] = 50 * 30 * 40
    return tikz(L)


FIGURES["tr3697_q4"] = conversions()
FIGURES["tr3697_q5"] = aquarium_3697()


# ================================================================== 3700 : cornets
def cornets_3700():
    TRX["3700_V"] = 25 * math.pi
    TRX["3700_n"] = math.floor(1000 / (25 * math.pi))
    L = []
    L += barre(0, 0, 7.5, .5, "otSky", r"$1$ L $= 1\,000$ cm³")
    w = 7.5 * 25 * math.pi / 1000
    for k in range(12):
        L.append(fill2([(k * w, -.7), ((k + 1) * w, -.7), ((k + 1) * w, -.25), (k * w, -.25)], "otGreen!30"))
        L.append(poly2([(k * w, -.7), ((k + 1) * w, -.7), ((k + 1) * w, -.25), (k * w, -.25)], "otGreenDark,line width=.5pt"))
    L.append(legende(3.75, -.85, r"$12$ cornets de $25\pi \approx 78{,}54$ cm³ ; il reste moins d'un cornet"))
    return tikz(L)


def rayon_double_3700():
    L = []
    for xc, r, t in ((0, .5, r"rayon $2{,}5$ cm"), (2.6, 1.0, r"rayon $5$ cm")):
        h = 2.4
        L += [fill2([(xc - r, 0), (xc + r, 0), (xc, -h)], "otSky"), poly2([(xc - r, 0), (xc + r, 0), (xc, -h)], "solide"),
              txt((xc, .15), t, "south", OR)]
    L += [legende(1.3, -2.6, r"rayon $\times 2$ : base $\times 4$, volume $\times 4$")]
    return tikz(L)


FIGURES["tr3700_q5"] = cornets_3700()
FIGURES["tr3700_q6"] = rayon_double_3700()


# ================================================================== 3704 : les erreurs de Léa et de Malo
def lea_3704():
    L = barre(0, .8, 5.76, .5, "otOrange!25", r"pavé : $48 \times 12 = 576$ cm³ (Léa)", "otOrange!80!black")
    L += barre(0, 0, 1.92, .5, "otGreen!30", r"$192$", VE)
    L += [txt((2.1, .25), r"pyramide : $576 \div 3 = 192$ cm³", "west", VE), legende(2.9, -.25, r"Léa a oublié de diviser par $3$")]
    return tikz(L)


def malo_3704():
    L = []
    for xc, r, t, c in ((0, .6, r"rayon $3$ : $9\pi$", VE), (2.8, 1.2, r"« rayon » $6$ : $36\pi$", "otOrange!80!black")):
        L += [rf"\fill[otSky] ({f(xc)},0) circle ({f(r)});", rf"\draw[solide] ({f(xc)},0) circle ({f(r)});",
              seg((xc, 0), (xc + r, 0), "rep" if c == VE else "donnee"), pt((xc, 0)),
              txt((xc, -r - .1), t, "north", c)]
    L.append(legende(1.4, -1.85, r"diamètre au lieu du rayon : aire de base, donc volume, $\times 4$"))
    return tikz(L)


FIGURES["tr3704_q2"] = lea_3704()
FIGURES["tr3704_q6"] = malo_3704()


# ================================================================== 3707 : combles en pourcentage, hauteur du toit
def pourcentage_3707():
    TRX["3707_pc"] = 80 / 280 * 100
    L = barre(0, 0, 200 * .03, .55, "otSky", r"habitable : $200$ m³")
    L += barre(200 * .03, 0, 80 * .03, .55, "otOrange!25", r"$80$ m³")
    L += [txt((200 * .03 + 1.2, .65), "combles", "south", OR),
          legende(4.2, -.15, r"$80 \div 280 \approx 0{,}286$, soit environ $28{,}6\,\%$")]
    return tikz(L)


def hauteur_toit_3707():
    TRX["3707_h"] = 100 * 3 / 80
    s = .4
    L = [fill2([(0, 0), (10 * s, 0), (5 * s, 3.75 * s)], "otOrange!20"), poly2([(0, 0), (10 * s, 0), (5 * s, 3.75 * s)], "solide"),
         seg((5 * s, 0), (5 * s, 3.75 * s), "rep"), angle_droit2((5 * s, 0), (1, 0), (0, 1), .14, ANGV),
         nd((5 * s, 1.4 * s), r"$h$", 0, .08, VE), nd((5 * s, 0), r"aire de base : $80$ m²", 270, .08, OR),
         legende(2, -.55, r"$\dfrac{80 \times h}{3} = 100$, donc $h = \dfrac{300}{80} = 3{,}75$ m")]
    return tikz(L)


FIGURES["tr3707_q4"] = pourcentage_3707()
FIGURES["tr3707_q6"] = hauteur_toit_3707()


# ================================================================== 3710 Q6 : les camions
def camions_3710():
    m = 26 * math.pi * .75 * .9
    TRX["3710_m90"] = m
    u = .1
    L = barre(0, 0, m * u, .5, "otSky", r"$\approx 55{,}13$ t de blé")
    for k in range(3):
        L += barre(k * 25 * u, -.75, 25 * u, .45, "otGreen!30" if k < 2 else "otGreen!12", r"$25$ t" if k < 2 else "", VE)
    L.append(legende(3.75 * 1.0, -.9, r"$2$ camions ne suffisent pas ($50$ t) : il en faut $3$"))
    return tikz(L)


FIGURES["tr3710_q6"] = camions_3710()


# ================================================================== 3711 : les bougies d'un kilogramme, le nouveau rayon
def kilo_3711():
    u = .0075
    L = barre(0, 0, 1000 * u, .5, "otSky", r"$1$ kg $= 1\,000$ g de paraffine")
    for k in range(10):
        L.append(fill2([(k * 97.2 * u, -.7), ((k + 1) * 97.2 * u, -.7), ((k + 1) * 97.2 * u, -.25), (k * 97.2 * u, -.25)], "otGreen!30"))
        L.append(poly2([(k * 97.2 * u, -.7), ((k + 1) * 97.2 * u, -.7), ((k + 1) * 97.2 * u, -.25), (k * 97.2 * u, -.25)],
                       "otGreenDark,line width=.5pt"))
    L.append(legende(3.75, -.85, r"$10$ bougies de $97{,}2$ g ($972$ g) ; une onzième ne tient pas"))
    TRX["3711_n"] = math.floor(1000 / 97.2)
    return tikz(L)


def rayon_3711():
    TRX["3711_r"] = math.sqrt(108 * 3 / (math.pi * 9))
    s = .38
    L = []
    for xc, r, t, c in ((0, 3, r"$r = 3$ cm : $\approx 84{,}8$ cm³", OR), (4.0, TRX["3711_r"], r"$r \approx 3{,}39$ cm : $108$ cm³", VE)):
        R = r * s
        L += [fill2([(xc - R, 0), (xc + R, 0), (xc, 9 * s)], "otSky"), poly2([(xc - R, 0), (xc + R, 0), (xc, 9 * s)], "solide"),
              seg((xc, 0), (xc + R, 0), "rep" if c == VE else "donnee"), txt((xc, -.1), t, "north", c)]
    L.append(legende(2.0, -.65, r"même hauteur $9$ cm : on cherche $r$ tel que $\dfrac{\pi r^2 \times 9}{3} = 108$"))
    return tikz(L)


# ================================================================== cours : le triangle SOA de l'exemple (12 ; 5 ; 13)
FIGURES["c_triangle_soa"] = tikz(triangle_rect((0, 0), 12, 5, .25, ("S", "O", "A"),
                                               (r"$12$ cm", r"$5$ cm", r"$13$ cm"), "hyp",
                                               titre=r"le triangle $SOA$, rectangle en $O$,\\à l'intérieur du cône"))

FIGURES["tr3711_q3"] = kilo_3711()
FIGURES["tr3711_q5"] = rayon_3711()
