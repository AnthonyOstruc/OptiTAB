# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (outils Vue, pave, cubes,
piles, vue_colonnes, dessin_dessus, txt, titre, tikz, f, VE, NV, MU du chapitre). Les nombres de cubes, d'étages et
d'arêtes cachées sont recalculés dans TRX et recontrôlés par verif_transition_138.py."""
from fractions import Fraction as Fr

TRX = {}
_OR = "otOrange!85!black"


def _blocs(valeurs, k, x0=0.0, y=0.0, h=.5, cols=None, textes=None):
    L, x = [], x0
    for i, v_ in enumerate(valeurs):
        c = (cols or {}).get(i, "otGreen!30")
        w = float(v_) * k
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + w), f(y + h)))
        if textes and textes.get(i):
            L.append(txt((x + w / 2, y + h / 2), textes[i], "center"))
        x += w
    return L, x


def _etages(H, u, gap, coul, trait, tcol, prefixe="étage"):
    """Un plan par étage (du bas vers le haut) : cases occupées à cet étage ; renvoie (lignes, effectifs, x_fin)."""
    nI = max(i for i, _ in H) + 1
    nJ = max(j for _, j in H) + 1
    hmax = max(H.values())
    L, eff, x0 = [], [], 0.0
    for k in range(hmax):
        occ = [[H.get((i, j), 0) > k for i in range(nI)] for j in reversed(range(nJ))]
        n = sum(sum(r) for r in occ)
        eff.append(n)
        L += dessin_dessus(x0, 0, occ, u, coul, trait, vide=True)
        L.append(txt((x0 + nI * u / 2, -0.1), r"%s %d : $%d$" % (prefixe, k + 1, n), "north", tcol))
        x0 += nI * u + gap
    return L, eff, x0 - gap


def _plan(H, nI, nJ, u, coul="otGreen!25", tcol=None):
    """Vue de dessus codée : nombre de cubes de chaque pile ; case vide en pointillés."""
    tcol = tcol or VE
    L = []
    for j in range(nJ):
        for i in range(nI):
            x, y = i * u, j * u
            if (i, j) in H:
                L.append(r"\filldraw[fill=%s,draw=otNavy!80,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (coul, f(x), f(y), f(x + u), f(y + u)))
                L.append(txt((x + u / 2, y + u / 2), "$%d$" % H[(i, j)], "center", tcol))
            else:
                L.append(r"\draw[otMuted!70,line width=.5pt,dash pattern=on 2pt off 1.5pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + u), f(y + u)))
    L += [txt((nI * u + .12, (nJ - .5) * u), "arrière", "west", MU), txt((nI * u + .12, .5 * u), "avant", "west", MU)]
    return L


# ============================================================== COURS
def c_faces_aretes():
    v = Vue(0.95, (0, 0))
    S = pave(2, 2, 2, v)
    face_av = [f_ for f_ in S.F if set(f_) == {"A", "B", "F", "E"}][0]
    L = S.dessin(speciaux={("A", "B"): "otNavy,line width=2.2pt"}, remplis={face_av: "otOrange!25"})
    L.append(txt((-0.12, v(0, 0, 0.8)[1]), "une face (en orange)", "east", _OR))
    L.append(txt((v(1, 0, 0)[0], -0.12), "une arête", "north", "otNavy"))
    pE = v(0, 0, 2)
    L += [r"\fill[otNavy] (%s,%s) circle (2.6pt);" % (f(pE[0]), f(pE[1])), txt((pE[0] - .12, pE[1] + .05), "un sommet", "east", "otNavy")]
    TRX["c_faces_aretes"] = (len(S.F), len(S.aretes), len(S.V))
    return tikz(L)


def c_etages():
    L, eff, x = _etages(H_COURS, .38, .55, "otNavy!13", "otNavy!80", "otNavy")
    L.append(txt((0, -0.65), r"par étages : $6 + 3 + 1 = 10$ cubes", "north west", "otNavy"))
    TRX["c_etages"] = eff
    return tikz(L)


FIGURES["c_faces_aretes"] = c_faces_aretes()
FIGURES["c_etages"] = c_etages()


# ============================================================== CORRIGÉS
def e3545_q3_corrige():
    v = Vue(1.0, (0, 0))
    S = pave(2.4, 1.6, 1.4, v)
    L = S.dessin()
    for k in S.V:
        p = S.p(k)
        L.append(r"\fill[%s] (%s,%s) circle (2.3pt);" % (VE, f(p[0]), f(p[1])))
    L.append(txt((1.2, -0.15), r"$6$ faces, $12$ arêtes, $8$ sommets", "north", VE))
    TRX["e3545_q3"] = (len(S.F), len(S.aretes), len(S.V))
    return tikz(L)


def e3545_q5_corrige():
    v = Vue(1.0, (0, 0))
    S = pave(2.4, 1.6, 1.4, v)
    L = S.dessin(cach=_OR + ",line width=1.1pt,dash pattern=on 3pt off 2pt")
    L.append(txt((1.2, -0.15), r"$3$ arêtes cachées, en pointillés", "north", _OR))
    TRX["e3545_q5"] = len(S.cachees())
    return tikz(L)


def e3546_q3_corrige():
    L, eff, x = _etages(H3546, .38, .55, "otGreen!30", "otGreenDark", VE)
    L.append(txt((0, -0.65), r"$6 + 4 + 2 = 12$ cubes", "north west", VE))
    TRX["e3546_q3"] = eff
    return tikz(L)


def e3547_q2_corrige():
    L = []
    for i, (nom, v_) in enumerate((("A", 6), ("B", 8), ("C", 8))):
        y = -i * .6
        L.append(txt((-.15, y + .2), nom, "east", "otNavy"))
        L += _blocs([v_], .5, y=y, h=.4)[0]
        L.append(txt((v_ * .5 + .12, y + .2), r"$%d$ cm³" % v_, "west"))
    L.append(txt((-.4, -1.45), r"A $<$ B, et B et C ont le même volume", "north west", VE))
    TRX["e3547_q2"] = [6, 8, 8]
    return tikz(L)


def e3547_q5_corrige():
    v = Vue(0.62, (0, 0))
    L = cubes(v, {(i, j, k) for i in range(2) for j in range(2) for k in range(2)}, lambda i, j, k: "vert")
    xd = v(2, 2, 0)[0] + .3
    L.append(txt((xd, .9), r"arête : $2$ cm", "west", "otNavy"))
    L.append(txt((xd, .35), r"$2 \times 2 \times 2 = 8$ cubes de $1$ cm³", "west", VE))
    TRX["e3547_q5"] = 2 * 2 * 2
    return tikz(L)


def e3550_q4_corrige():
    L = _plan(H3550, 3, 2, .55)
    L.append(txt((0, -0.12), r"$3 + 1 + 2 + 2 + 1 = 9$ cubes", "north west", VE))
    TRX["e3550_q4"] = sum(H3550.values())
    return tikz(L)


def e3550_q5_corrige():
    u = .45
    vf = v_face(H3550)
    L = vue_colonnes(0, 0, vf, u, "otNavy!13", "otNavy!80")
    L.append(titre((1.5 * u, -0.1), r"vue de face : $%d$ carrés" % sum(vf)))
    L.append(txt((3 * u + .3, 1.2 * u), r"$9$ cubes : $3$ sont cachés derrière", "west", _OR))
    TRX["e3550_q5"] = (sum(vf), sum(H3550.values()))
    return tikz(L)


def e3562_q2_corrige():
    H = H3562["B"]
    L = _plan(H, 3, 2, .55)
    L.append(txt((0, -0.12), r"$%s = %d$ cubes, soit $%d$ cm³" % (" + ".join(str(H[(i, j)]) for j in (1, 0) for i in range(3) if (i, j) in H),
                                                               sum(H.values()), sum(H.values())), "north west", VE))
    TRX["e3562_q2"] = sum(H.values())
    return tikz(L)


def e3552_q5_corrige():
    s = .22
    va, vb = Vue(s, (0, 0)), Vue(s, (2.3, 0))
    A, B = pave(4, 3, 9, va), pave(6, 5, 4, vb)
    L = A.dessin() + B.dessin()
    L += [txt((2 * s, -.12), r"A : $108$ cm³", "north", "otNavy"), txt((2.3 + 3 * s, -.12), r"B : $120$ cm³", "north", VE),
          txt((0, -.7), r"A est la plus haute, B a le plus grand volume", "north west", VE)]
    TRX["e3552_q5"] = (4 * 3 * 9, 6 * 5 * 4)
    return tikz(L)


def e3559_q3_corrige():
    v = Vue(0.62, (0, 0))
    L = cubes(v, {(i, j, k) for i in range(2) for j in range(2) for k in range(2)}, lambda i, j, k: "vert")
    xd = v(2, 2, 0)[0] + .3
    L.append(txt((xd, .9), r"un cube de bois de $2$ cm", "west", "otNavy"))
    L.append(txt((xd, .35), r"$= 8$ cubes de $1$ cm³ : $8$ cm³", "west", VE))
    L.append(txt((0, -.15), r"boîte : $24 \times 8 = 192$ cm³", "north west", VE))
    TRX["e3559_q3"] = (2 * 2 * 2, 24 * 8)
    return tikz(L)


def e3559_q6_corrige():
    k = .7
    L, x = _blocs([3, 3, 2], k, cols={2: "otOrange!35"}, textes={0: r"$3$ cm", 1: r"$3$ cm", 2: r"$2$ cm"})
    L.append(txt((x / 2, .62), r"longueur de la boîte : $8$ cm", "south", "otNavy"))
    L.append(txt((0, -.12), r"il reste $2$ cm : impossible avec des cubes de $3$ cm", "north west", _OR))
    TRX["e3559_q6"] = divmod(8, 3)
    return tikz(L)


def e3560_q2_corrige():
    L, eff, x = _etages(H3560, .3, .45, "otGreen!30", "otGreenDark", VE)
    L.append(txt((0, -0.65), r"$8 + 6 + 4 + 2 = 20$ cubes", "north west", VE))
    TRX["e3560_q2"] = eff
    return tikz(L)


def e3560_q5_corrige():
    u = .32
    L = vue_colonnes(0, 0, [6, 5, 4, 3, 2, 1], u, "otGreen!30", "otGreenDark")
    L.append(txt((3 * u, -.1), r"une rangée : $6 + 5 + 4 + 3 + 2 + 1 = 21$", "north", VE))
    L.append(txt((6 * u + .25, 4.2 * u), r"$2 \times 21 = 42$ cubes", "west", VE))
    L.append(txt((6 * u + .25, 2.2 * u), r"$42 > 40$ : il en manque $2$", "west", _OR))
    TRX["e3560_q5"] = (sum(range(1, 7)), 2 * sum(range(1, 7)))
    return tikz(L)


def e3561_q3_corrige():
    u = .6
    L = []
    for j in range(3):
        for i in range(3):
            x, y = i * u, j * u
            if i == 1:
                c = "otGreen!45"
            elif j == 1:
                c = "otOrange!45"
            else:
                c = "otNavy!13"
            L.append(r"\filldraw[fill=%s,draw=otNavy!80,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + u), f(y + u)))
    L.append(titre((1.5 * u, -0.1), r"étage du milieu, vu de dessus"))
    L += [txt((3 * u + .2, 2.4 * u), r"en vert : 1\textsuperscript{er} tunnel, $3$ cubes", "west", VE),
          txt((3 * u + .2, 1.5 * u), r"en orange : $2$ cubes de plus", "west", _OR),
          txt((3 * u + .2, .6 * u), r"(le centre est déjà retiré)", "west", MU)]
    TRX["e3561_q3"] = (3, 2)
    return tikz(L)


def e3561_q5_corrige():
    u = .38
    restes = {}
    for k, nom in ((2, "haut"), (1, "milieu"), (0, "bas")):
        restes[nom] = sorted((i, j) for (i, j, kk) in PERCE if kk == k)
    L, x0 = [], 0.0
    for nom in ("haut", "milieu", "bas"):
        occ = [[(i, j) in restes[nom] for i in range(3)] for j in reversed(range(3))]
        L += dessin_dessus(x0, 0, occ, u, "otGreen!30", "otGreenDark", vide=True)
        L.append(txt((x0 + 1.5 * u, -0.1), r"%s : $%d$" % (nom, len(restes[nom])), "north", VE))
        x0 += 3 * u + .55
    L.append(txt((0, -0.65), r"$8 + 4 + 8 = 20$ cubes : $20$ cm³", "north west", VE))
    TRX["e3561_q5"] = [len(restes[n]) for n in ("haut", "milieu", "bas")]
    return tikz(L)


def e3565_q2_corrige():
    s = .06
    W, Hh = 50 * s, 30 * s
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(Hh)),
         txt((W / 2, -.12), r"$50$ cm", "north", VE), txt((W + .12, Hh / 2), r"$30$ cm", "west", VE),
         txt((W / 2, -.6), "vue de dessus : un rectangle", "north", "otNavy")]
    TRX["e3565_q2"] = (50, 30)
    return tikz(L)


def e3565_q5_corrige():
    u = .5
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(5 * u), f(3 * u))]
    for i in range(1, 5):
        L.append(r"\draw[otNavy!45,line width=.5pt] (%s,0) -- (%s,%s);" % (f(i * u), f(i * u), f(4 * u)))
    for j in range(1, 4):
        L.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(j * u), f(5 * u), f(j * u)))
    L.append(r"\draw[otNavy,line width=1.2pt] (0,%s) -- (0,0) -- (%s,0) -- (%s,%s);" % (f(4 * u), f(5 * u), f(5 * u), f(4 * u)))
    L.append(r"\draw[%s,line width=1pt] (0,%s) -- (%s,%s);" % ("otNavy!70", f(3 * u), f(5 * u), f(3 * u)))
    L += [txt((5 * u + .12, 1.5 * u), r"eau : $30$ cm", "west", "otNavy"), txt((5 * u + .12, 3.5 * u), r"$40$ cm", "west", MU),
          txt((0, -.15), r"vu de face : $15$ carrés, et $3$ cubes de profondeur", "north west", VE),
          txt((0, -.65), r"$5 \times 3 \times 3 = 45$ cubes de $1$ L : $45$ L", "north west", VE)]
    TRX["e3565_q5"] = 5 * 3 * 3
    return tikz(L)


def e3565_q6_corrige():
    k = .14
    L, x = _blocs([5] * 9, k, textes={i: r"$5$" for i in range(9)})
    L.append(txt((x / 2, .62), r"$45$ L d'eau", "south", "otNavy"))
    L.append(txt((0, -.12), r"$45 \div 5 = 9$ seaux de $5$ L", "north west", VE))
    TRX["e3565_q6"] = Fr(45, 5)
    return tikz(L)


for _nom, _fn in (("e3545_q3_corrige", e3545_q3_corrige), ("e3545_q5_corrige", e3545_q5_corrige),
                  ("e3546_q3_corrige", e3546_q3_corrige), ("e3547_q2_corrige", e3547_q2_corrige),
                  ("e3547_q5_corrige", e3547_q5_corrige), ("e3550_q4_corrige", e3550_q4_corrige),
                  ("e3550_q5_corrige", e3550_q5_corrige), ("e3562_q2_corrige", e3562_q2_corrige),
                  ("e3552_q5_corrige", e3552_q5_corrige), ("e3559_q3_corrige", e3559_q3_corrige),
                  ("e3559_q6_corrige", e3559_q6_corrige), ("e3560_q2_corrige", e3560_q2_corrige),
                  ("e3560_q5_corrige", e3560_q5_corrige), ("e3561_q3_corrige", e3561_q3_corrige),
                  ("e3561_q5_corrige", e3561_q5_corrige), ("e3565_q2_corrige", e3565_q2_corrige),
                  ("e3565_q5_corrige", e3565_q5_corrige), ("e3565_q6_corrige", e3565_q6_corrige)):
    FIGURES[_nom] = _fn()
