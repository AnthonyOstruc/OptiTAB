# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes moteurs (rangee_faces,
urne, boule, paquet, echelle, PIPS) et mêmes DONNEES. Les probabilités dessinées sont rangées dans TRX (fractions
exactes), recontrôlées par verif_transition_279.py. Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
from fractions import Fraction as _F

TRX = {}
_G = "otGreenDark"


def _t(x, y, s, anc="center", col="otInk", extra=""):
    return r"\node[legende,anchor=%s,text=%s%s] at (%.3f,%.3f) {%s};" % (anc, col, extra, x, y, s)


def _face(x, y, k, c=.7, fond="white", bord="otNavy"):
    L = [r"\draw[fill=%s,draw=%s,line width=.9pt,rounded corners=2pt] (%.3f,%.3f) rectangle (%.3f,%.3f);"
         % (fond, bord, x, y, x + c, y + c)]
    for a, b in PIPS[k]:
        L.append(r"\fill[%s] (%.3f,%.3f) circle (%.3f);" % (bord, x + c / 2 + a * c * .27, y + c / 2 + b * c * .27, c * .09))
    return L


def _bande(n, k, coul, x0=0.0, y=0.0, w=.45, h=.42):
    L = []
    for i in range(n):
        f = coul if i < k else "white"
        L.append(r"\filldraw[fill=%s,draw=otNavy!55,line width=.4pt] (%.3f,%.3f) rectangle (%.3f,%.3f);"
                 % (f, x0 + i * w, y, x0 + (i + 1) * w, y + h))
    L.append(r"\draw[otNavy,line width=.8pt] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (x0, y, x0 + n * w, y + h))
    return L


# ============================================================== COURS
def cours_de_pair():
    L = rangee_faces(verts=(2, 4, 6))
    L.append(_t(3.64, -.6, r"« obtenir un nombre pair » : $3$ issues favorables sur $6$", "north", _G))
    TRX["cours_de_pair"] = _F(len([k for k in range(1, 7) if k % 2 == 0]), 6)
    return fig(*L)


def cours_quadrillage():
    u = .27
    L = []
    for i in range(10):
        for j in range(10):
            f = "otGreen!45" if (i < 5 and j < 5) else "white"
            L.append(r"\filldraw[fill=%s,draw=otNavy!35,line width=.3pt] (%.3f,%.3f) rectangle (%.3f,%.3f);"
                     % (f, j * u, -i * u, (j + 1) * u, -(i - 1) * u))
    L.append(r"\draw[otNavy,line width=.8pt] (0,%.3f) rectangle (%.3f,%.3f);" % (-9 * u, 10 * u, u))
    for k, s in enumerate((r"$25$ cases sur $100$ :", r"$\dfrac{1}{4} = \dfrac{25}{100}$", r"$= 0{,}25 = 25\ \%$")):
        L.append(_t(10 * u + .3, -.35 - .62 * k, s, "west", _G))
    TRX["cours_quadrillage"] = _F(25, 100)
    return fig(*L)


def cours_sac_proba():
    L = []
    seq = [c for c, n in DONNEES["sac_cours"] for _ in range(n)]
    for i, c in enumerate(seq):
        L += boule(i * .62, 0, c, r=.22, etat="favorable" if c == "rouge" else "pale")
    L.append(r"\draw[%s,line width=.8pt] (-.25,-.42) -- (-.25,-.5) -- (%.3f,-.5) -- (%.3f,-.42);" % (_G, 4 * .62 + .25, 4 * .62 + .25))
    L.append(_t(2 * .62, -.58, r"$5$ jetons rouges sur $8$ : $P(\text{rouge}) = \dfrac{5}{8}$", "north", _G))
    TRX["cours_sac_proba"] = _F(seq.count("rouge"), len(seq))
    return fig(*L)


def cours_sans_memoire():
    L = []
    for i, k in enumerate((2, 5, 1, 3)):
        L += _face(i * .95, 0, k)
    L.append(_t(1.78, -.12, r"quatre lancers sans $6$", "north", "otMuted"))
    L.append(r"\draw[otNavy,line width=.8pt,-{Stealth[length=2.2mm]}] (3.85,.35) -- (4.6,.35);")
    L.append(r"\draw[fill=otGreen!20,draw=%s,line width=1.2pt,rounded corners=2pt] (4.75,0) rectangle (5.45,.7);" % _G)
    L.append(_t(5.1, .35, r"?", "center", _G, r",font=\large"))
    L.append(_t(5.1, -.12, r"$P(6) = \dfrac{1}{6}$", "north", _G))
    TRX["cours_sans_memoire"] = _F(1, 6)
    return fig(*L)


FIGURES["cours_de_pair"] = cours_de_pair()
FIGURES["cours_quadrillage"] = cours_quadrillage()
FIGURES["cours_sac_proba"] = cours_sac_proba()
FIGURES["cours_sans_memoire"] = cours_sans_memoire()


# ============================================================== 3084
def tr3084_q4():
    L = rangee_faces(verts=(1, 2, 3, 4, 5, 6))
    L.append(_t(3.64, -.62, r"$D$ : les $6$ issues sont favorables, il est certain\\$E$ : aucune face ne porte $7$, il est impossible",
                "north", _G, ",align=center"))
    TRX["3084_q4"] = (_F(sum(1 for k in range(1, 7) if k <= 6), 6), _F(sum(1 for k in range(1, 7) if k == 7), 6))
    return fig(*L)


def tr3084_q6():
    ev = DONNEES["evenements_3084"]
    L = []
    for i, nom in enumerate(("A", "C")):
        y = -i * 1.55
        L.append(r"\node[text=otNavy,font=\large,anchor=east] at (-0.2,%.3f) {$%s$};" % (y + .475, nom))
        L += rangee_faces(y=y, verts=ev[nom])
    L.append(_t(3.64, -2.2, r"$A$ : $3$ issues favorables ; $C$ : $2$ ; $A$ a plus de chances", "north", _G))
    TRX["3084_q6"] = (len(ev["A"]), len(ev["C"]))
    return fig(*L)


FIGURES["tr3084_q4"] = tr3084_q4()
FIGURES["tr3084_q6"] = tr3084_q6()


# ============================================================== 3087
def tr3087_q2():
    L = [urne(DONNEES["urne_3087"], cols=2, favorables=("rouge",))]
    for k, s in enumerate((r"pièce : $P(A) = \dfrac{1}{2}$", r"dé : $P(B) = \dfrac{1}{6}$", r"urne : $P(C) = \dfrac{3}{4}$")):
        L.append(_t(1.15, 2.1 - .72 * k, s, "west", _G))
    u = dict(DONNEES["urne_3087"])
    TRX["3087_q2"] = (_F(1, 2), _F(1, 6), _F(u["rouge"], sum(u.values())))
    return fig(*L)


def tr3087_q6():
    T = echelle(pas=Fr(1, 10), points=[(Fr(1, 50), "$G$", 2, V, "south"), (Fr(49, 50), "$F$", 2, V, "south")])
    T.append(_t(3.3, -.75, r"$G$ : presque $0$, mais pas impossible\\$F$ : presque $1$, mais pas certain", "north", _G,
                ",align=center"))
    TRX["3087_q6"] = (Fr(1, 50) > 0, Fr(49, 50) < 1)
    return fig(*T)


FIGURES["tr3087_q2"] = tr3087_q2()
FIGURES["tr3087_q6"] = tr3087_q6()


# ============================================================== 3083
def tr3083_q2():
    L = []
    x = 0.0
    centres = []
    for c, n in DONNEES["urne_3083"]:
        x0 = x
        for _ in range(n):
            L += boule(x, 0, c, r=.22)
            x += .55
        centres.append(((x0 + x - .55) / 2, n))
        x += .25
    for cx, n in centres:
        L.append(_t(cx, -.32, r"$%d$" % n, "north", "otNavy"))
    L.append(_t(2.8, -.85, r"on compte les $10$ boules, pas les $3$ couleurs : $P(\text{rouge}) = \dfrac{6}{10}$", "north", _G))
    TRX["3083_q2"] = _F(6, 10)
    return fig(*L)


def tr3083_q4():
    L = [urne(DONNEES["urne_3083"], cols=4, favorables=("rouge", "bleue"))]
    L.append(_t(1.7, 1.3, r"pas jaune : $9$ boules sur $10$\\verte : aucune boule, $P = 0$", "west", _G, ",align=left"))
    u = dict(DONNEES["urne_3083"])
    TRX["3083_q4"] = (_F(u["rouge"] + u["bleue"], sum(u.values())), _F(0))
    return fig(*L)


FIGURES["tr3083_q2"] = tr3083_q2()
FIGURES["tr3083_q4"] = tr3083_q4()


# ============================================================== 3096
_PC = dict(w=.6, h=.8, g=.1)


def tr3096_q2():
    ev = {"B": (3, 6, 9, 12), "D": (10, 11, 12)}
    L = []
    for i, nom in enumerate(("B", "D")):
        y = -i * 2.2
        L.append(r"\node[text=otNavy,font=\large,anchor=east] at (-0.2,%.3f) {$%s$};" % (y - .05, nom))
        L += paquet(12, 6, verts=ev[nom], y0=y, **_PC)
        p = _F(len(ev[nom]), 12)
        L.append(_t(4.35, y - .05, r"$\dfrac{%d}{12} = \dfrac{%d}{%d}$" % (len(ev[nom]), p.numerator, p.denominator), "west", _G))
    TRX["3096_q2"] = {k: _F(len(v), 12) for k, v in ev.items()}
    TRX["3096_q2_listes"] = (tuple(k for k in range(1, 13) if k % 3 == 0), tuple(k for k in range(1, 13) if k >= 10))
    return fig(*L)


def tr3096_q6():
    pairs = tuple(k for k in range(1, 12) if k % 2 == 0)
    L = paquet(11, 6, verts=pairs, **_PC)
    L.append(_t(4.35, .35, r"$5$ cartes paires sur $11$", "west", _G))
    L.append(_t(4.35, -.4, r"$\dfrac{5}{11}$, un peu moins que $\dfrac{1}{2}$", "west", _G))
    TRX["3096_q6"] = _F(len(pairs), 11)
    return fig(*L)


FIGURES["tr3096_q2"] = tr3096_q2()
FIGURES["tr3096_q6"] = tr3096_q6()


# ============================================================== 3103
def _deux_roues(c1, k1, c2, k2, texte):
    L = []
    for i, (nom, k, c) in enumerate((("roue 1", k1, c1), ("roue 2", k2, c2))):
        y = -i * 1.0
        L.append(_t(-.15, y + .21, nom, "east", "otNavy"))
        L += _bande(8, k, c, y=y)
        L.append(_t(3.75, y + .21, r"$\dfrac{%d}{8}$" % k, "west", _G))
    L.append(_t(1.8, -1.2, texte, "north", _G))
    return fig(*L)


_R1 = DONNEES["roue1_3103"]
_R2 = dict(DONNEES["roue2_3103"])
FIGURES["tr3103_q5"] = _deux_roues(FOND["rouge"], _R1.count("rouge"), FOND["rouge"], _R2["rouge"] // 45,
                                   r"en huitièmes : $\dfrac{4}{8} > \dfrac{3}{8}$, la roue 2")
FIGURES["tr3103_q6"] = _deux_roues(FOND["bleu"], _R1.count("bleu"), FOND["bleu"], _R2["bleu"] // 45,
                                   r"$\dfrac{2}{8} = \dfrac{1}{4}$ avec les deux roues")
TRX["3103_q5"] = (_F(_R1.count("rouge"), 8), _F(_R2["rouge"], 360))
TRX["3103_q6"] = (_F(_R1.count("bleu"), 8), _F(_R2["bleu"], 360))


# ============================================================== 3089
_SERIE_3089 = "P F F P F P P F F F P F P F F P F P F F".split()


def tr3089_q2():
    L = []
    w, h, g = .45, .55, .1
    for k, r in enumerate(_SERIE_3089):
        i, j = divmod(k, 10)
        x, y = j * (w + g), -i * (h + g)
        v = r == "P"
        L.append(r"\draw[fill=%s,draw=%s,line width=%s,rounded corners=1.5pt] (%.3f,%.3f) rectangle (%.3f,%.3f);"
                 % ("otGreen!30" if v else "white", _G if v else "otNavy!50", "1.2pt" if v else ".6pt", x, y - h, x + w, y))
        L.append(_t(x + w / 2, y - h / 2, r, "center", _G if v else "otMuted"))
    L.append(_t(2.7, -1.45, r"pile (en vert) : $8$ ; face : $12$ ; total : $20$", "north", _G))
    TRX["3089_q2"] = (_SERIE_3089.count("P"), _SERIE_3089.count("F"))
    return fig(*L)


def tr3089_q6():
    L = []
    for i, c in enumerate("FF"):
        L.append(r"\draw[fill=otMuted!15,draw=otNavy!70,line width=.8pt] (%.3f,0) circle (.32);" % (i * .85))
        L.append(_t(i * .85, 0, c, "center", "otNavy"))
    L.append(r"\draw[fill=otGreen!15,draw=%s,line width=1.2pt] (1.85,0) circle (.32);" % _G)
    L.append(_t(1.85, 0, "?", "center", _G, r",font=\large"))
    L.append(r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (2.22,.12) -- (2.95,.45);" % _G)
    L.append(r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (2.22,-.12) -- (2.95,-.45);" % _G)
    L.append(_t(3.0, .5, r"pile : $\dfrac{1}{2}$", "west", _G))
    L.append(_t(3.0, -.5, r"face : $\dfrac{1}{2}$", "west", _G))
    L.append(_t(1.9, -1.0, r"la pièce n'a pas de mémoire", "north", "otNavy"))
    TRX["3089_q6"] = _F(1, 2)
    return fig(*L)


FIGURES["tr3089_q2"] = tr3089_q2()
FIGURES["tr3089_q6"] = tr3089_q6()


# ============================================================== 3101
def tr3101_q2():
    L = []
    w = .3
    for i, (nom, (j, b)) in enumerate(DONNEES["sacs_3101"].items()):
        f = _F(j, j + b)
        k = f.numerator * (16 // f.denominator)
        y = -i * .95
        L.append(_t(-.15, y + .19, "sac %s" % nom, "east", "otNavy"))
        L += _bande(16, k, "otYellow", y=y, w=w, h=.38)
        L.append(_t(16 * w + .12, y + .19, r"$\dfrac{%d}{16}$" % k, "west", _G))
    L.append(r"\draw[otNavy,line width=1pt,dash pattern=on 3pt off 2pt] (%.3f,%.3f) -- (%.3f,.55);" % (8 * w, -1.9, 8 * w))
    L.append(_t(8 * w, .58, "moitié", "south", "otNavy"))
    L.append(_t(2.4, -2.05, r"$\dfrac{6}{16} < \dfrac{7}{16} < \dfrac{8}{16}$ : A, puis B, puis C", "north", _G))
    TRX["3101_q2"] = [_F(j, j + b) for j, b in DONNEES["sacs_3101"].values()]
    return fig(*L)


FIGURES["tr3101_q2"] = tr3101_q2()


def _sac_modifie(j, b, titre, texte):
    L = [urne([("jaune", j), ("bleu", b)], cols=4, favorables=("jaune",), legende=False, titre=titre, s=.5)]
    for k, s in enumerate(texte):
        L.append(_t(1.55, 1.7 - .7 * k, s, "west", _G))
    return fig(*L)


_SA, _SB = DONNEES["sacs_3101"]["A"], DONNEES["sacs_3101"]["B"]
FIGURES["tr3101_q5"] = _sac_modifie(_SA[0] + 2, _SA[1], r"sac A avec $2$ jaunes de plus",
                                    (r"$5$ jaunes sur $10$ jetons", r"$\dfrac{5}{10} = \dfrac{1}{2}$"))
FIGURES["tr3101_q6"] = _sac_modifie(_SB[0], _SB[1] - 2, r"sac B avec $2$ bleus de moins",
                                    (r"$7$ jaunes sur $14$ jetons", r"$\dfrac{7}{14} = \dfrac{1}{2}$"))
TRX["3101_q5"] = _F(_SA[0] + 2, sum(_SA) + 2)
TRX["3101_q6"] = _F(_SB[0], sum(_SB) - 2)
TRX["3101_ajouts"] = ([n for n in range(10) if _F(_SA[0] + n, sum(_SA) + n) == _F(1, 2)],
                      [n for n in range(10) if _F(_SB[0], sum(_SB) - n) == _F(1, 2)])


# ============================================================== 3094
def tr3094_q2():
    k = 8.0
    L = []
    for v in (.1, .2, .3):
        L.append(r"\draw[otMuted,line width=.5pt] (-.08,%.3f) -- (0,%.3f);" % (v * k, v * k))
        L.append(r"\node[grad,anchor=east] at (-.1,%.3f) {$%s$};" % (v * k, dec(v)))
    L.append(r"\node[grad,anchor=east] at (-.1,0) {$0$};")
    L.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,0) -- (0,%.3f);" % (.36 * k))
    L.append(r"\draw[otMuted,line width=.6pt] (0,0) -- (4.2,0);")
    for x, nom, n, col in ((.8, "Malik", 101, "otNavy!55"), (2.6, "Nora", 181, "otOrange!70")):
        h = n / 600 * k
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%.3f,0) rectangle (%.3f,%.3f);" % (col, x, x + .8, h))
        L.append(_t(x + .4, -.1, nom, "north", "otNavy"))
        L.append(_t(x + .4, -.55, r"$\approx %s$" % dec(round(n / 600, 2), 2), "north", _G))
    y6 = k / 6
    L.append(r"\draw[%s,line width=1pt,dash pattern=on 4pt off 2.5pt] (0,%.3f) -- (4.3,%.3f);" % (_G, y6, y6))
    L.append(_t(4.35, y6, r"$\dfrac{1}{6} \approx 0{,}17$", "west", _G))
    TRX["3094_q2"] = (round(101 / 600, 2), round(181 / 600, 2))
    return fig(*L)


FIGURES["tr3094_q2"] = tr3094_q2()


# ============================================================== 3092
def tr3092_q2():
    L = [urne([("jaune", 3), ("blanche", 17)], cols=5, favorables=("jaune",), legende=False)]
    L.append(_t(1.95, 1.75, r"$3$ boules dorées sur $20$", "west", _G))
    L.append(_t(1.95, 1.05, r"$\dfrac{3}{20} = 15\ \%$", "west", _G))
    TRX["3092_q2"] = _F(3, 20)
    return fig(*L)


def tr3092_q3():
    L = rangee_faces(verts=(5, 6))
    L.append(_t(3.64, -.6, r"$2$ issues favorables sur $6$ : $\dfrac{2}{6} = \dfrac{1}{3}$, une chance sur trois", "north", _G))
    TRX["3092_q3"] = _F(len([k for k in range(1, 7) if k >= 5]), 6)
    return fig(*L)


FIGURES["tr3092_q2"] = tr3092_q2()
FIGURES["tr3092_q3"] = tr3092_q3()


# ============================================================== 3102
def _regle(z, y, lignes, pas=.45):
    L = rangee_faces(verts=z, oranges=y)
    for i, (txt, col, fond, bord) in enumerate(lignes):
        yy = -.8 - i * pas - (pas - .45)
        L.append(r"\fill[%s,draw=%s,line width=0.8pt] (0.3,%.2f) rectangle (0.6,%.2f);" % (fond, bord, yy - .15, yy + .15))
        L.append(_t(.7, yy, txt, "west", col))
    return fig(*L)


FIGURES["tr3102_q1"] = _regle((1, 2), (3, 4, 5, 6), [
    (r"Zoé : $1$, $2$ ; $2$ issues sur $6$", _G, "otGreen!30", _G),
    (r"Yanis : $3$, $4$, $5$, $6$ ; $4$ issues sur $6$", "otOrange!80!black", "otOrange!35", "otOrange!80!black")])
FIGURES["tr3102_q6"] = _regle((3, 6), (1, 2), [
    (r"Zoé : $3$, $6$ ; $\dfrac{2}{6} = \dfrac{1}{3}$", _G, "otGreen!30", _G),
    (r"Yanis : $1$, $2$ ; $\dfrac{2}{6} = \dfrac{1}{3}$", "otOrange!80!black", "otOrange!35", "otOrange!80!black"),
    (r"$4$, $5$ : personne ne gagne", "otMuted", "white", "otNavy!45")], pas=.78)
TRX["3102_q1"] = (_F(2, 6), _F(4, 6))
TRX["3102_q6"] = (_F(len([k for k in range(1, 7) if k % 3 == 0]), 6), _F(len([k for k in range(1, 7) if k <= 2]), 6))
