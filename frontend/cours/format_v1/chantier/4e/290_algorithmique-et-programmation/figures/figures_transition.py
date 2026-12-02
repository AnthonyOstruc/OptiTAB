# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées dans figures.py. Dessins TikZ simples et autonomes :
tableaux d'exécution (ils remplacent les tableaux en texte des corrigés), droites graduées, barres, polygone.
Toutes les valeurs sont recalculées ici (TRX, relu par verif_transition_290.py). Noms : tr<id>_q<k>."""

TRX = {}
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(L):
    return "\n".join([r"\begin{tikzpicture}[line cap=round]"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,font=%s%s] at (%.3f,%.3f) {%s};" % (anc, c, FT, extra, x, y, s)


def tableau(entetes, lignes, larg, h=.52, vert_ligne=None, vert_col=None):
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%.3f,%.3f);" % (X[-1], -h)]
    if vert_ligne is not None:
        y0 = -(vert_ligne + 1) * h
        L.append(r"\fill[otGreen!20] (0,%.3f) rectangle (%.3f,%.3f);" % (y0, X[-1], y0 - h))
    if vert_col is not None:
        L.append(r"\fill[otGreen!20] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (X[vert_col], -h, X[vert_col + 1], -n * h))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%.3f) -- (%.3f,%.3f);" % (-k * h, X[-1], -k * h))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%.3f,0) -- (%.3f,%.3f);" % (x, x, -n * h))
    for j, e in enumerate(entetes):
        L.append(T((X[j] + X[j + 1]) / 2, -h / 2, e, c="otNavy"))
    for i, ligne in enumerate(lignes, 1):
        for j, v in enumerate(ligne):
            c = "otGreenDark" if (i - 1 == vert_ligne or j == vert_col) else "otInk"
            if j == 0 and larg[0] > 3:
                L.append(T(X[0] + .12, -(i + .5) * h, v, "west", c))
            else:
                L.append(T((X[j] + X[j + 1]) / 2, -(i + .5) * h, v, c=c))
    return L


# ================================================================== 3714 Q1 : x = 4
x = 4
TRX["3714"] = (x * 3, x * 3 - 5)
FIGURES["tr3714_q1"] = pic(tableau(["bloc exécuté", "x", "y"],
                                   [["mettre x à réponse", "$4$", "—"],
                                    [r"mettre y à x $\ast$ 3", "$4$", "$%d$" % (x * 3)],
                                    [r"mettre y à y $-$ 5", "$4$", "$%d$" % (x * 3 - 5)]],
                                   [3.9, 1.0, 1.1], vert_ligne=2)
                           + [T(3.0, -2.3, r"le lutin dit $7$", "north", "otGreenDark")])

# ================================================================== 3718 Q2 : n double jusqu'à dépasser 100
ns, et = [1], [0]
while not ns[-1] > 100:
    ns.append(ns[-1] * 2)
    et.append(et[-1] + 1)
TRX["3718"] = (ns[-1], et[-1])
FIGURES["tr3718_q2"] = pic(tableau(["tour", "n", "étapes"],
                                   [["départ" if k == 0 else "%d" % k, "$%d$" % n_, "$%d$" % e_] for k, (n_, e_) in enumerate(zip(ns, et))],
                                   [1.3, 1.0, 1.2], h=.42, vert_ligne=len(ns) - 1)
                           + [T(1.75, -len(ns) * .42 - .55, r"$128 > 100$ : la boucle s'arrête après $7$ tours", "north", "otGreenDark")])

# ================================================================== 3729 Q1 : 7 €
reste, p2, lignes = 7, 0, [["départ", "$7$", "$0$"]]
while not reste < 2:
    reste -= 2
    p2 += 1
    lignes.append(["%d" % p2, "$%d$" % reste, "$%d$" % p2])
TRX["3729"] = (p2, reste)
FIGURES["tr3729_q1"] = pic(tableau(["tour", "reste", "pièces2"], lignes, [1.3, 1.1, 1.4], vert_ligne=len(lignes) - 1)
                           + [T(1.9, -len(lignes) * .52 - .65, r"$1 < 2$ : arrêt ; $3$ pièces de $2$ € et $1$ pièce de $1$ €",
                                "north", "otGreenDark")])

# ================================================================== 3733 Q1 : deux lutins, x = 3
x = 3
r1 = x + 4
r2 = r1 * x
r3 = r2 - x * x
TRX["3733"] = r3
FIGURES["tr3733_q1"] = pic(tableau(["lutin et bloc", "x", "r"],
                                   [["Chat : mettre x à réponse", "$3$", "—"],
                                    [r"Chat : mettre r à x $+$ 4", "$3$", "$%d$" % r1],
                                    [r"Chien : mettre r à r $\ast$ x", "$3$", "$%d$" % r2],
                                    [r"Chien : mettre r à r $-$ x $\ast$ x", "$3$", "$%d$" % r3]],
                                   [5.0, .9, 1.0], vert_ligne=3)
                           + [T(3.45, -2.85, r"le Chat attend la fin du Chien, puis dit $12$", "north", "otGreenDark")])


# ================================================================== 3716 Q2 : la valeur frontière
def frontiere():
    u = .75
    X = lambda v: (v - 14) * u
    L = [r"\fill[otOrange!22] (%.3f,.12) rectangle (%.3f,.42);" % (X(14) - .2, X(17) + .25),
         r"\fill[otGreen!28] (%.3f,.12) rectangle (%.3f,.42);" % (X(18) - .25, X(20) + .2),
         T((X(14) + X(17)) / 2, .27, "« mineur »", c="otOrange!80!black"),
         T((X(18) + X(20)) / 2, .27, "« majeur »", c="otGreenDark"),
         r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (%.3f,0) -- (%.3f,0);" % (X(14) - .4, X(20) + .5)]
    for v in range(14, 21):
        L += [r"\draw[otMuted,line width=.7pt] (%.3f,-.06) -- (%.3f,.06);" % (X(v), X(v)), T(X(v), -.12, "$%d$" % v, "north")]
    L += [r"\fill[otOrange!85!black] (%.3f,0) circle (2.6pt);" % X(17),
          T(X(17), -.6, r"$17 > 17$ est faux : « mineur »", "north", "otOrange!80!black")]
    return pic(L)


FIGURES["tr3716_q2"] = frontiere()


# ================================================================== 3720 Q4 : les angles extérieurs du pentagone
def pentagone():
    c = 1.7
    P = [(0.0, 0.0)]
    a = 0.0
    for k in range(5):
        P.append((P[-1][0] + c * math.cos(math.radians(a)), P[-1][1] + c * math.sin(math.radians(a))))
        a -= 72
    TRX["3720"] = 5 * 72
    L = [r"\fill[otSky] %s -- cycle;" % " -- ".join("(%.3f,%.3f)" % p for p in P[:5]),
         r"\draw[otNavy,line width=1pt] %s -- cycle;" % " -- ".join("(%.3f,%.3f)" % p for p in P[:5])]
    a_in = 0.0
    for k in range(1, 6):
        p = P[k % 5] if k < 5 else P[0]
        a_out = a_in - 72
        e = (p[0] + .6 * math.cos(math.radians(a_in)), p[1] + .6 * math.sin(math.radians(a_in)))
        L.append(r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 1.5pt] (%.3f,%.3f) -- (%.3f,%.3f);" % (p + e))
        L.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=1.6mm]}] (%.3f,%.3f) arc[start angle=%.2f,end angle=%.2f,radius=.38];"
                 % (p[0] + .38 * math.cos(math.radians(a_in)), p[1] + .38 * math.sin(math.radians(a_in)), a_in, a_out))
        m = math.radians((a_in + a_out) / 2)
        L.append(T(p[0] + .72 * math.cos(m), p[1] + .72 * math.sin(m), r"$72^\circ$", c="otGreenDark"))
        a_in = a_out
    L.append(r"\fill[otNavy] (0,0) circle (2pt);")
    L.append(T(c / 2, -2.95, r"$5 \times 72^\circ = 360^\circ$ : un tour complet", "north", "otGreenDark"))
    return pic(L)


FIGURES["tr3720_q4"] = pentagone()


# ================================================================== 3727 Q3 et Q5 : nombre mystère
def dichotomie(mystere=81):
    bas_, haut_, props = 1, 100, []
    while True:
        p = (bas_ + haut_) // 2
        props.append((bas_, haut_, p))
        if p == mystere:
            break
        if p < mystere:
            bas_ = p + 1
        else:
            haut_ = p - 1
    TRX["3727_props"] = [p for _, _, p in props]
    u = .068
    L = []
    for i, (a, b, p) in enumerate(props):
        y = -i * .55
        L += [r"\fill[otNavy!14] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (a * u, y - .14, b * u, y + .14),
              r"\fill[%s] (%.3f,%.3f) circle (2.4pt);" % ("otGreenDark" if p == mystere else "otOrange!85!black", p * u, y),
              T(p * u, y + .17, "$%d$" % p, "south", "otGreenDark" if p == mystere else "otOrange!80!black")]
        L.append(T(-.15, y, "essai %d" % (i + 1), "east", "otMuted"))
    yb = -len(props) * .55 - .05
    L.append(r"\draw[otMuted,line width=.7pt] (0,%.3f) -- (%.3f,%.3f);" % (yb, 100 * u, yb))
    for v in range(0, 101, 20):
        L += [r"\draw[otMuted,line width=.7pt] (%.3f,%.3f) -- (%.3f,%.3f);" % (v * u, yb - .06, v * u, yb + .06),
              T(v * u, yb - .12, "$%d$" % v, "north", "otMuted")]
    L.append(T(50 * u, yb - .6, r"à chaque essai, on garde la moitié des nombres", "north", "otGreenDark"))
    return pic(L)


def puissances():
    u = .022
    L = []
    for k in range(1, 8):
        v = 2 ** k
        x = (k - 1) * .75
        st = "fill=otGreen!40,draw=otGreenDark" if k == 7 else ("fill=otOrange!30,draw=otOrange!85!black" if k == 6 else "fill=otNavy!18,draw=otNavy")
        L += [r"\draw[%s,line width=.6pt] (%.3f,0) rectangle (%.3f,%.3f);" % (st, x, x + .45, v * u),
              T(x + .225, v * u + .05, "$%d$" % v, "south"), T(x + .225, -.08, "$2^%d$" % k, "north", "otMuted")]
    L.append(r"\draw[otOrange!85!black,line width=.8pt,dash pattern=on 3pt off 2pt] (-.2,%.3f) -- (5.2,%.3f);" % (100 * u, 100 * u))
    L.append(T(5.3, 100 * u, "$100$", "west", "otOrange!80!black"))
    L.append(T(2.5, -.6, r"$2^6 = 64 < 100 \leq 128 = 2^7$ : au plus $7$ essais", "north", "otGreenDark"))
    TRX["3727_k"] = next(k for k in range(1, 20) if 2 ** k >= 100)
    return pic(L)


FIGURES["tr3727_q3"] = dichotomie()
FIGURES["tr3727_q5"] = puissances()


# ================================================================== 3729 Q5 : 18 € en billets et pièces
def monnaie():
    s, b5 = 18, 0
    while not s < 5:
        s -= 5
        b5 += 1
    p2 = s // 2
    p1 = s - 2 * p2
    TRX["3729_q5"] = (b5, p2, p1)
    L = []
    x = 0
    for k in range(b5):
        L += [r"\fill[otGreen!25] (%.3f,0) rectangle (%.3f,.75);" % (x, x + 1.3),
              r"\draw[otGreenDark,line width=.8pt,rounded corners=2pt] (%.3f,0) rectangle (%.3f,.75);" % (x, x + 1.3),
              T(x + .65, .375, "5 €", c="otGreenDark")]
        x += 1.5
    for k in range(p2):
        L += [r"\fill[otOrange!25] (%.3f,.375) circle (.38);" % (x + .4),
              r"\draw[otOrange!85!black,line width=.8pt] (%.3f,.375) circle (.38);" % (x + .4), T(x + .4, .375, "2 €")]
        x += 1.0
    for k in range(p1):
        L += [r"\fill[otOrange!15] (%.3f,.375) circle (.3);" % (x + .32),
              r"\draw[otOrange!85!black,line width=.8pt] (%.3f,.375) circle (.3);" % (x + .32), T(x + .32, .375, "1 €")]
        x += .8
    L.append(T(x / 2, -.15, r"$3 \times 5 + 2 + 1 = 18$ €", "north", "otGreenDark"))
    return pic(L)


FIGURES["tr3729_q5"] = monnaie()


# ================================================================== 3727 Q2 : la partie avec 37
mystere, lignes, ess = 37, [], 0
for p in (50, 25, 37):
    ess += 1
    msg = "« Trop petit ! »" if p < mystere else ("« Trop grand ! »" if p > mystere else "« Gagné ! »")
    lignes.append(["$%d$" % p, "$%d$" % ess, msg])
TRX["3727_q2"] = [l[2] for l in lignes] + [ess]
FIGURES["tr3727_q2"] = pic(tableau(["proposition", "essais", "message"], lignes, [2.1, 1.3, 3.0], vert_ligne=2)
                           + [T(3.2, -2.3, r"$37 = 37$ : la boucle s'arrête, le lutin dit « Gagné ! »", "north", "otGreenDark")])

# ================================================================== 3732 Q1 : les côtés des carrés
lg, lignes = 20, []
for k in range(1, 5):
    cote = lg
    lg += 30
    lignes.append(["%d" % k, "$%d$" % cote, "$%d$" % lg])
TRX["3732_q1"] = ([int(l[1].strip("$")) for l in lignes], lg)
FIGURES["tr3732_q1"] = pic(tableau(["appel", "côté tracé", "longueur après"], lignes, [1.3, 2.1, 2.7], vert_col=1)
                           + [T(3.05, -2.85, r"côté reçoit la valeur actuelle de longueur", "north", "otGreenDark")])

# ================================================================== 3733 Q2 : avec −5
x = -5
r1 = x + 4
r2 = r1 * x
r3 = r2 - x * x
TRX["3733_q2"] = (r1, r2, r3)
FIGURES["tr3733_q2"] = pic(tableau(["lutin et bloc", "x", "r"],
                                   [["Chat : mettre x à réponse", "$-5$", "—"],
                                    [r"Chat : mettre r à x $+$ 4", "$-5$", "$%d$" % r1],
                                    [r"Chien : mettre r à r $\ast$ x", "$-5$", "$%d$" % r2],
                                    [r"Chien : mettre r à r $-$ x $\ast$ x", "$-5$", "$%d$" % r3]],
                                   [5.0, 1.0, 1.0], vert_ligne=3)
                           + [T(3.5, -2.85, r"$-1 \times (-5) = 5$ puis $5 - 25 = -20$", "north", "otGreenDark")])
