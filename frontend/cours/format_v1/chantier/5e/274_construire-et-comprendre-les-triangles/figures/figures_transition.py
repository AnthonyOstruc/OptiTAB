# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py. Dessins TikZ directs ;
les coordonnées sont calculées ici et les grandeurs dessinées (longueurs, angles) sont rangées dans TRX,
recalculées par verif_transition_274.py. Noms : tr<id>_q<k> (corrigés)."""
import math as _m

TRX = {}
_V = "otGreenDark"
_O = "otOrange!85!black"
_P = r"\otRegular\fontsize{8.5}{10}\selectfont"


def _f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, _f(x), _f(y), s)


def _tikz(L):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + L + [r"\end{tikzpicture}"])


def _P2(p):
    return "(%s,%s)" % (_f(p[0]), _f(p[1]))


def _dir(p, q):
    return _m.degrees(_m.atan2(q[1] - p[1], q[0] - p[0]))


def _arc(o, p, q, r, coul, txt=None, lr=None):
    """Arc de [op) à [oq) dans le sens direct ; texte sur la bissectrice."""
    a1, a2 = _dir(o, p), _dir(o, q)
    sw = (a2 - a1) % 360
    L = [r"\fill[%s,opacity=.16] %s -- ++(%s:%s) arc (%s:%s:%s) -- cycle;" % (coul, _P2(o), _f(a1), _f(r), _f(a1), _f(a1 + sw), _f(r)),
         r"\draw[%s,line width=.8pt] ($%s+(%s:%s)$) arc (%s:%s:%s);" % (coul, _P2(o), _f(a1), _f(r), _f(a1), _f(a1 + sw), _f(r))]
    if txt:
        lr = lr or r + .35
        b = _m.radians(a1 + sw / 2)
        L.append(_T(o[0] + lr * _m.cos(b), o[1] + lr * _m.sin(b), txt, c=coul))
    return L, sw


def _droit(o, t1, t2, s=.2, c="otNavy"):
    u = (o[0] + s * _m.cos(_m.radians(t1)), o[1] + s * _m.sin(_m.radians(t1)))
    v = (o[0] + s * _m.cos(_m.radians(t2)), o[1] + s * _m.sin(_m.radians(t2)))
    w = (u[0] + v[0] - o[0], u[1] + v[1] - o[1])
    return r"\draw[%s,line width=.6pt] %s -- %s -- %s;" % (c, _P2(u), _P2(w), _P2(v))


def _carte(x, y, txt, etat, w=3.2, h=.62):
    st = {"ok": (_V, "otGreen!22", _V), "non": (_O, "otOrange!14", _O)}[etat]
    return [r"\draw[%s,line width=.75pt,rounded corners=2.5pt,fill=%s] (%s,%s) rectangle (%s,%s);" % (st[0], st[1], _f(x - w / 2), _f(y - h / 2), _f(x + w / 2), _f(y + h / 2)),
            _T(x, y, txt, c=st[2])]


def _grille(lignes, largeurs, h=.55, couleurs=None):
    couleurs = couleurs or {}
    xs = [0.0]
    for w in largeurs:
        xs.append(xs[-1] + w)
    R = len(lignes)
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (_f(xs[-1]), _f(-h))]
    for r, ligne in enumerate(lignes):
        for c, v in enumerate(ligne):
            L.append(_T((xs[c] + xs[c + 1]) / 2, -r * h - h / 2, v, c=couleurs.get((r, c), "otInk")))
    for r in range(R + 1):
        L.append(r"\draw[otNavy!60,line width=.6pt] (0,%s) -- (%s,%s);" % (_f(-r * h), _f(xs[-1]), _f(-r * h)))
    for x in xs:
        L.append(r"\draw[otNavy!60,line width=.6pt] (%s,0) -- (%s,%s);" % (_f(x), _f(x), _f(-R * h)))
    return L


def _pt(p, nom, ang, d=.2):
    return [r"\fill[otNavy] %s circle (1.7pt);" % _P2(p),
            _T(p[0] + d * _m.cos(_m.radians(ang)), p[1] + d * _m.sin(_m.radians(ang)), "$%s$" % nom)]


# ============================================================== 2980
_trip = [("a", (4, 5, 7)), ("b", (3, 4, 8)), ("c", (2.5, 3.5, 6)), ("d", (6, 6, 6))]


def _verdict(t):
    g, a, b = max(t), *sorted(t)[:2]
    return "oui" if g < a + b else ("aplati" if g == a + b else "non")


TRX["2980_q1"] = [_verdict(t) for _, t in _trip]
FIGURES["tr2980_q1"] = _tikz(_grille([
    ["", "longueurs (cm)", "plus grande et somme", "triangle ?"],
    ["a)", "$4$ ; $5$ ; $7$", r"$7 < 4 + 5 = 9$", "oui"],
    ["b)", "$3$ ; $4$ ; $8$", r"$8 > 3 + 4 = 7$", "non"],
    ["c)", r"$2{,}5$ ; $3{,}5$ ; $6$", r"$6 = 2{,}5 + 3{,}5$", "aplati"],
    ["d)", "$6$ ; $6$ ; $6$", r"$6 < 6 + 6 = 12$", "oui"]], [.7, 2.3, 3.2, 1.6],
    couleurs={(1, 3): _V, (2, 3): _O, (3, 3): _O, (4, 3): _V}))


def tr2980_q5():
    u = .55
    X = lambda v: (v - 3) * u
    L = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % _f(X(12) + .4)]
    L.append(r"\fill[otGreen!30] (%s,-.09) rectangle (%s,.09);" % (_f(X(4)), _f(X(10))))
    for v in range(3, 13):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (_f(X(v)), _f(X(v))))
        L.append(_T(X(v), -.14, "$%d$" % v, "north", "otMuted", _P))
    for v, c, t in ((4, _O, "aplati"), (9, _V, "oui"), (11, _O, "non")):
        L.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (c, _f(X(v))))
        L.append(_T(X(v), .2, t, "south", c, _P))
    L.append(_T(X(7), -.65, r"le troisième côté doit être entre $7 - 3 = 4$ et $7 + 3 = 10$ (exclus)", "north", _V))
    TRX["2980_q5"] = [v for v in (4, 9, 11) if 7 - 3 < v < 7 + 3]
    return _tikz(L)


FIGURES["tr2980_q5"] = tr2980_q5()


# ============================================================== 2984
def tr2984_q5():
    s = 2.6
    A, B, C = (0, 0), (s, 0), (s / 2, s * _m.sqrt(3) / 2)
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(C))]
    sws = []
    for o, p, q in ((A, B, C), (B, C, A), (C, A, B)):
        La, sw = _arc(o, p, q, .4, _V, r"$60°$", .72)
        L += La
        sws.append(round(sw, 6))
    for p, q in ((A, B), (B, C), (C, A)):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        a = _dir(p, q) + 90
        L.append(r"\draw[otNavy,line width=.7pt] (%s,%s) -- (%s,%s);" % (_f(mx - .1 * _m.cos(_m.radians(a))), _f(my - .1 * _m.sin(_m.radians(a))),
                                                                       _f(mx + .1 * _m.cos(_m.radians(a))), _f(my + .1 * _m.sin(_m.radians(a)))))
    L.append(_T(s / 2, -.2, r"trois angles égaux : $180° \div 3 = 60°$", "north", _V))
    TRX["2984_q5"] = sws
    return _tikz(L)


FIGURES["tr2984_q5"] = tr2984_q5()
FIGURES["tr2984_q6"] = _tikz(_carte(0, 0, r"a) $90° + 90° = 180°$ : pas de 3e angle", "non", w=5.4)
                             + _carte(0, -.8, r"b) $100° + 85° = 185° > 180°$", "non", w=5.4)
                             + _carte(0, -1.6, r"c) $3 \times 50° = 150° \neq 180°$", "non", w=5.4))
TRX["2984_q6"] = (90 + 90, 100 + 85, 3 * 50)


# ============================================================== 2981 : l'erreur de Lina
def tr2981_q6():
    k = .5
    L = []
    for x0, ok, titre in ((0, True, "juste : $50°$ en $D$"), (4.4, False, "Lina : $50°$ en $E$")):
        D, E = (x0, 0), (x0 + 5.5 * k, 0)
        L.append(r"\draw[otNavy,line width=.9pt] %s -- %s;" % (_P2(D), _P2(E)))
        if ok:
            F = (D[0] + 4 * k * _m.cos(_m.radians(50)), 4 * k * _m.sin(_m.radians(50)))
            L.append(r"\draw[otNavy,line width=.9pt] %s -- %s -- %s;" % (_P2(D), _P2(F), _P2(E)))
            La, _ = _arc(D, E, F, .45, _V, r"$50°$", .85)
            L += La + _pt(F, "F", 90)
        else:
            G = (E[0] + 2.3 * _m.cos(_m.radians(130)), 2.3 * _m.sin(_m.radians(130)))
            L.append(r"\draw[otOrange!85!black,line width=.9pt] %s -- %s;" % (_P2(E), _P2(G)))
            La, _ = _arc(E, G, D, .45, _O, r"$50°$", .85)
            L += La
        L += _pt(D, "D", 225) + _pt(E, "E", 315)
        L.append(_T(x0 + 5.5 * k / 2, -.45, titre, "north", _V if ok else _O))
    return _tikz(L)


FIGURES["tr2981_q6"] = tr2981_q6()


# ============================================================== 2978 : 100° et 85°
def tr2978_q6():
    I, J = (0, 0), (3.2, 0)
    a, b = 100, 85
    P = (I[0] + 2.0 * _m.cos(_m.radians(a)), 2.0 * _m.sin(_m.radians(a)))
    Q = (J[0] + 2.0 * _m.cos(_m.radians(180 - b)), 2.0 * _m.sin(_m.radians(180 - b)))
    L = [r"\draw[otNavy,line width=.9pt] %s -- %s;" % (_P2(I), _P2(J)),
         r"\draw[otOrange!85!black,line width=.9pt,-{Stealth[length=2mm]}] %s -- %s;" % (_P2(I), _P2(P)),
         r"\draw[otOrange!85!black,line width=.9pt,-{Stealth[length=2mm]}] %s -- %s;" % (_P2(J), _P2(Q))]
    La, s1 = _arc(I, J, P, .4, _O, r"$100°$", .8)
    Lb, s2 = _arc(J, Q, I, .4, _O, r"$85°$", .78)
    L += La + Lb + [_T(1.6, -.15, r"$4$ cm", "north", "otNavy"),
                    _T(1.6, -.6, r"$100° + 85° = 185° > 180°$ :\\les demi-droites s'écartent, elles ne se coupent pas", "north", _O)]
    TRX["2978_q6"] = (round(s1, 6), round(s2, 6), a + b)
    return _tikz(L)


FIGURES["tr2978_q6"] = tr2978_q6()


# ============================================================== 2991 : BK par l'aire
def tr2991_q3():
    k = .55
    B, C, A = (0, 0), (7 * k, 0), (4 * k, 4 * k)
    H = (4 * k, 0)
    u = ((C[0] - A[0]) / (5 * k), (C[1] - A[1]) / (5 * k))
    t = (B[0] - A[0]) * u[0] + (B[1] - A[1]) * u[1]
    K = (A[0] + t * u[0], A[1] + t * u[1])
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(C)),
         r"\draw[otOrange!85!black,line width=.8pt,dashed] %s -- %s;" % (_P2(A), _P2(H)),
         r"\draw[otGreenDark,line width=.9pt] %s -- %s;" % (_P2(B), _P2(K)),
         _droit(H, 0, 90, .17, _O), _droit(K, _dir(K, C), _dir(K, B), .17, _V)]
    L += _pt(A, "A", 90) + _pt(B, "B", 225) + _pt(C, "C", 315) + _pt(H, "H", 270) + _pt(K, "K", 15, .3)
    L.append(_T(3.5 * k, -.55, r"aire $= \dfrac{7 \times 4}{2} = 14$ ; $\dfrac{5 \times BK}{2} = 14$, donc $BK = 28 \div 5 = 5{,}6$ cm", "north", _V))
    TRX["2991_q3"] = (round(_m.dist(A, C) / k, 9), round(_m.dist(B, K) / k, 9), 7 * 4 / 2)
    return _tikz(L)


FIGURES["tr2991_q3"] = tr2991_q3()


# ============================================================== 2987 : isocèle et médiatrice
def tr2987_q6():
    F, G = (0, 0), (3.0, 0)
    E = (1.5, 2.4)
    I = (1.5, 0)
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(E), _P2(F), _P2(G)),
         r"\draw[otGreenDark,line width=.8pt,dashed] (1.5,-.6) -- (1.5,3.0);", _droit(I, 0, 90, .17, _V)]
    for p, q in ((E, F), (E, G)):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        a = _dir(p, q) + 90
        L.append(r"\draw[otNavy,line width=.7pt] (%s,%s) -- (%s,%s);" % (_f(mx - .1 * _m.cos(_m.radians(a))), _f(my - .1 * _m.sin(_m.radians(a))),
                                                                       _f(mx + .1 * _m.cos(_m.radians(a))), _f(my + .1 * _m.sin(_m.radians(a)))))
    L += _pt(E, "E", 145, .25) + _pt(F, "F", 225) + _pt(G, "G", 315)
    L.append(_T(3.4, 1.4, r"$EF = EG$ :\\$E$ est à égale distance\\de $F$ et de $G$,\\donc sur la médiatrice", "west", _V))
    TRX["2987_q6"] = (round(_m.dist(E, F), 9) == round(_m.dist(E, G), 9))
    return _tikz(L)


FIGURES["tr2987_q6"] = tr2987_q6()


# ============================================================== 2994 : le point N
def tr2994_q6():
    k = .3
    A, B, C, D = (0, 0), (12 * k, 0), (12 * k, 8 * k), (0, 8 * k)
    N = (12 * k, 3 * k)
    L = [r"\draw[otNavy,line width=.9pt] %s -- %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(C), _P2(D)),
         r"\filldraw[fill=otGreen!25,draw=otGreenDark,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(N)),
         _droit(B, 90, 180, .2, _V)]
    L += _pt(A, "A", 225) + _pt(B, "B", 315) + _pt(C, "C", 45) + _pt(D, "D", 135) + _pt(N, "N", 0, .25)
    L.append(_T(12 * k + .55, 1.5 * k, r"$BN = 3$ m", "west", _V))
    L.append(_T(6 * k, -.55, r"$\dfrac{12 \times BN}{2} = 18$, donc $BN = 36 \div 12 = 3$ m", "north", _V))
    TRX["2994_q6"] = (12 * 3 / 2, 36 / 12)
    return _tikz(L)


# tr2994_q6 non utilisée : le corrigé d'origine (ex2994_corrige2) montre déjà le triangle ABN.
FIGURES["tr2998_q6"] = _tikz(_carte(0, 0, r"équilatéral : $\widehat{ACB} = 60°$\\$\widehat{ACD} = 180° - 60° = 120°$", "ok", w=4.7, h=1.0)
                             + _carte(0, -1.15, r"rectangle en $A$ : $\widehat{ACB} = 45°$\\$\widehat{ACD} = 180° - 45° = 135°$", "ok", w=4.7, h=1.0))
TRX["2998_q56"] = (180 - 60, (180 - 90) / 2, 180 - 45)


# ============================================================== 2998 : angle extérieur
def tr2998_q4():
    B, C, D = (0, 0), (3.0, 0), (4.6, 0)
    A = (1.5, 1.5 * _m.tan(_m.radians(56)))
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(C)),
         r"\draw[otNavy,line width=.9pt] %s -- %s;" % (_P2(C), _P2(D))]
    La, s1 = _arc(A, B, C, .45, _O, r"$68°$", .82)
    Lb, s2 = _arc(B, C, A, .45, _O, r"$56°$", .8)
    Lc, s3 = _arc(C, D, A, .4, _V, r"$124°$", .78)
    L += La + Lb + Lc + _pt(A, "A", 90) + _pt(B, "B", 225) + _pt(C, "C", 270) + _pt(D, "D", 270)
    L.append(_T(2.3, -.55, r"$68° + 56° = 124° = \widehat{ACD}$", "north", _V))
    TRX["2998_q4"] = (round(s1, 6), round(s2, 6), round(s3, 6))
    return _tikz(L)


FIGURES["tr2998_q4"] = tr2998_q4()


# ============================================================== 2996 : la médiane [AO]
def tr2996_q6():
    k = .55
    A, B, C = (0, 0), (0, 4.5 * k), (6 * k, 0)
    O = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(O)),
         r"\filldraw[fill=otGreen!22,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(O), _P2(C)),
         r"\draw[otGreenDark,line width=1.1pt] %s -- %s;" % (_P2(A), _P2(O)), _droit(A, 0, 90, .2)]
    for p, q in ((B, O), (O, C)):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        a = _dir(p, q) + 90
        for d in (-.05, .05):
            L.append(r"\draw[otNavy,line width=.7pt] (%s,%s) -- (%s,%s);" % (
                _f(mx + d * _m.cos(_m.radians(a - 90)) - .1 * _m.cos(_m.radians(a))), _f(my + d * _m.sin(_m.radians(a - 90)) - .1 * _m.sin(_m.radians(a))),
                _f(mx + d * _m.cos(_m.radians(a - 90)) + .1 * _m.cos(_m.radians(a))), _f(my + d * _m.sin(_m.radians(a - 90)) + .1 * _m.sin(_m.radians(a)))))
    L += _pt(A, "A", 225) + _pt(B, "B", 135) + _pt(C, "C", 315) + _pt(O, "O", 45, .25)
    L.append(_T(3.6, 1.6, r"$BO = OC$ et même hauteur :\\$13{,}5 \div 2 = 6{,}75$ cm$^2$ chacun", "west", _V))
    TRX["2996_q6"] = (round(_m.dist(B, O), 9) == round(_m.dist(O, C), 9), 4.5 * 6 / 2 / 2)
    return _tikz(L)


FIGURES["tr2996_q6"] = tr2996_q6()
