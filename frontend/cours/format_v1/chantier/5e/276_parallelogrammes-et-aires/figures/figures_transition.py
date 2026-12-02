# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py. Dessins TikZ directs ;
le quatrième sommet d'un parallélogramme est calculé (C = B + D − A), et les grandeurs dessinées sont rangées dans
TRX, recontrôlées par verif_transition_276.py. Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
import math as _m

TRX = {}
_V = "otGreenDark"
_O = "otOrange!85!black"
_N = "otNavy"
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


def _pt(p, nom, ang=45, c=_N, d=.22):
    return [r"\fill[%s] %s circle (1.7pt);" % (c, _P2(p)),
            _T(p[0] + d * _m.cos(_m.radians(ang)), p[1] + d * _m.sin(_m.radians(ang)), "$%s$" % nom, c=c)]


def _para(A, B, D):
    return (B[0] + D[0] - A[0], B[1] + D[1] - A[1])


def _poly(pts, fond="otSky", bord=_N, lw=.9):
    return r"\filldraw[fill=%s,draw=%s,line width=%spt] %s -- cycle;" % (fond, bord, lw, " -- ".join(_P2(p) for p in pts))


def _milieu_label(p, q, txt, c=_N, d=.25, cote=1):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    a = _m.radians(_dir(p, q) + 90 * cote)
    return _T(mx + d * _m.cos(a), my + d * _m.sin(a), txt, c=c)


def _arc(o, p, q, r, c, txt=None, lr=None):
    a1, a2 = _dir(o, p), _dir(o, q)
    sw = (a2 - a1) % 360
    s0 = (o[0] + r * _m.cos(_m.radians(a1)), o[1] + r * _m.sin(_m.radians(a1)))
    L = [r"\fill[%s,opacity=.16] %s -- %s arc (%s:%s:%s) -- cycle;" % (c, _P2(o), _P2(s0), _f(a1), _f(a1 + sw), _f(r)),
         r"\draw[%s,line width=.8pt] %s arc (%s:%s:%s);" % (c, _P2(s0), _f(a1), _f(a1 + sw), _f(r))]
    if txt:
        lr = lr or r + .32
        b = _m.radians(a1 + sw / 2)
        L.append(_T(o[0] + lr * _m.cos(b), o[1] + lr * _m.sin(b), txt, c=c))
    return L, sw


def _droit(o, t1, t2, s=.18, c=_N):
    u = (o[0] + s * _m.cos(_m.radians(t1)), o[1] + s * _m.sin(_m.radians(t1)))
    v = (o[0] + s * _m.cos(_m.radians(t2)), o[1] + s * _m.sin(_m.radians(t2)))
    w = (u[0] + v[0] - o[0], u[1] + v[1] - o[1])
    return r"\draw[%s,line width=.6pt] %s -- %s -- %s;" % (c, _P2(u), _P2(w), _P2(v))


def _code(p, q, n=1, c=_N):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    a = _dir(p, q)
    L = []
    for k in range(n):
        dd = (k - (n - 1) / 2) * .07
        cx, cy = mx + dd * _m.cos(_m.radians(a)), my + dd * _m.sin(_m.radians(a))
        b = _m.radians(a + 70)
        L.append(r"\draw[%s,line width=.7pt] (%s,%s) -- (%s,%s);" % (c, _f(cx - .1 * _m.cos(b)), _f(cy - .1 * _m.sin(b)), _f(cx + .1 * _m.cos(b)), _f(cy + .1 * _m.sin(b))))
    return L


def _seg(x0, y, morceaux, H=.55, font=""):
    L, x, bords = [], x0, [x0]
    sty = {"b": ("otSky", _N), "o": ("otOrange!22", _O), "v": ("otGreen!25", _V)}
    for e, w, st in morceaux:
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (sty[st][0], sty[st][1], _f(x), _f(y), _f(x + w), _f(y + H)))
        if e:
            L.append(_T(x + w / 2, y + H / 2, e, font=font))
        x += w
        bords.append(x)
    return L, bords


# parallélogramme de référence 3020 : AB = 8, AD = 5, angle A = 60° (échelle 0,45)
_k = .45
_A = (0.0, 0.0)
_B = (8 * _k, 0.0)
_D = (5 * _k * _m.cos(_m.radians(60)), 5 * _k * _m.sin(_m.radians(60)))
_C = _para(_A, _B, _D)


def tr3020_q2():
    L = [_poly([_A, _B, _C, _D])]
    L += _code(_A, _B, 2) + _code(_D, _C, 2) + _code(_A, _D, 1) + _code(_B, _C, 1)
    mAD = ((_A[0] + _D[0]) / 2, (_A[1] + _D[1]) / 2)
    mBC = ((_B[0] + _C[0]) / 2, (_B[1] + _C[1]) / 2)
    L += [_milieu_label(_A, _B, "$8$ cm", _N, .28, -1), _milieu_label(_D, _C, "$CD = 8$ cm", _V, .3),
          _T(mAD[0] - .2, mAD[1], "$5$ cm", "east", _N), _T(mBC[0] + .2, mBC[1], "$BC = 5$ cm", "west", _V)]
    L += _pt(_A, "A", 225) + _pt(_B, "B", 315) + _pt(_C, "C", 45) + _pt(_D, "D", 135)
    TRX["3020_q2"] = (round(_m.dist(_D, _C) / _k, 9), round(_m.dist(_B, _C) / _k, 9), 2 * (8 + 5))
    return _tikz(L)


def tr3020_q5():
    L = [_poly([_A, _B, _C, _D])]
    sws = []
    for o, p, q, c, v in ((_A, _B, _D, _O, 60), (_C, _D, _B, _V, 60), (_B, _C, _A, _V, 120), (_D, _A, _C, _V, 120)):
        La, sw = _arc(o, p, q, .4, c, r"$%d^\circ$" % v, .74)
        L += La
        sws.append(round(sw, 6))
    L += _pt(_A, "A", 225) + _pt(_B, "B", 315) + _pt(_C, "C", 45) + _pt(_D, "D", 135)
    L.append(_T(_B[0] / 2 + .6, -.35, r"angles opposés égaux ; $60^\circ + 120^\circ = 180^\circ$", "north", _V))
    TRX["3020_q5"] = sws
    return _tikz(L)


FIGURES["tr3020_q2"] = tr3020_q2()
FIGURES["tr3020_q5"] = tr3020_q5()


# ============================================================== 3026 : AD, CD et l'angle en D
def tr3026_q4():
    k = .55
    A, B = (0.0, 0.0), (5 * k, 0.0)
    C = (B[0] + 3.5 * k * _m.cos(_m.radians(110)), 3.5 * k * _m.sin(_m.radians(110)))
    D = _para(B, A, C)
    L = [_poly([A, B, C, D])]
    La, s1 = _arc(B, C, A, .38, _O, r"$70^\circ$", .72)
    Lb, s2 = _arc(D, A, C, .38, _V, r"$70^\circ$", .72)
    L += La + Lb
    mAD = ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2)
    L += [_T(mAD[0] - .25, mAD[1], r"$AD = 3{,}5$ cm", "east", _V), _milieu_label(D, C, r"$CD = 5$ cm", _V, .28)]
    L += _pt(A, "A", 225) + _pt(B, "B", 315) + _pt(C, "C", 45) + _pt(D, "D", 135)
    TRX["3026_q4"] = (round(_m.dist(A, D) / k, 9), round(_m.dist(D, C) / k, 9), round(s1, 6), round(s2, 6))
    return _tikz(L)


FIGURES["tr3026_q4"] = tr3026_q4()


# ============================================================== 3024 : même milieu
def tr3024_q1():
    O = (0.0, 0.0)
    A, B = (-1.6, -0.7), (0.5, -1.1)
    C, D = (1.6, 0.7), (-0.5, 1.1)
    L = [r"\draw[otNavy!45,line width=.6pt,dashed] %s -- %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(C), _P2(D)),
         r"\draw[otGreenDark,line width=.9pt] %s -- %s;" % (_P2(A), _P2(C)), r"\draw[otGreenDark,line width=.9pt] %s -- %s;" % (_P2(B), _P2(D))]
    L += _code(A, O, 1, _V) + _code(O, C, 1, _V) + _code(B, O, 2, _V) + _code(O, D, 2, _V)
    L += _pt(A, "A", 225) + _pt(B, "B", 315) + _pt(C, "C", 45) + _pt(D, "D", 135) + _pt(O, "O", 68, _O, .32)
    L.append(_T(2.3, 0, r"diagonales\\de même milieu $O$ :\\parallélogramme", "west", _V))
    TRX["3024_q1"] = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2) == ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2) == O
    return _tikz(L)


FIGURES["tr3024_q1"] = tr3024_q1()


# ============================================================== 3031 : EFGH
def tr3031_q1():
    k = .5
    E, F = (0.0, 0.0), (5 * k, 0.0)
    H = (3 * k * _m.cos(_m.radians(65)), 3 * k * _m.sin(_m.radians(65)))
    G = _para(E, F, H)
    L = [_poly([E, F, G, H])]
    L += _code(E, F, 2) + _code(H, G, 2) + _code(E, H, 1) + _code(F, G, 1)
    mEH = ((E[0] + H[0]) / 2, (E[1] + H[1]) / 2)
    mFG = ((F[0] + G[0]) / 2, (F[1] + G[1]) / 2)
    L += [_milieu_label(E, F, "$5$ cm", _N, .28, -1), _milieu_label(H, G, "$5$ cm", _N, .28),
          _T(mEH[0] - .2, mEH[1], "$3$ cm", "east", _N), _T(mFG[0] + .2, mFG[1], "$3$ cm", "west", _N)]
    L += _pt(E, "E", 225) + _pt(F, "F", 315) + _pt(G, "G", 45) + _pt(H, "H", 135)
    L.append(_T(5 * k + 1.75, 0.65, r"côtés opposés\\de même longueur\\deux à deux", "west", _V))
    TRX["3031_q1"] = (round(_m.dist(H, G) / k, 9), round(_m.dist(F, G) / k, 9))
    return _tikz(L)


FIGURES["tr3031_q1"] = tr3031_q1()


# ============================================================== 3021 : l'erreur de Lina, conversions
def tr3021_q2():
    k = .5
    A, B = (0.0, 0.0), (6 * k, 0.0)
    hx = _m.sqrt(5 ** 2 - 4 ** 2)
    D = (hx * k, 4 * k)
    C = _para(A, B, D)
    Hh = (D[0], 0.0)
    L = [_poly([A, B, C, D]),
         r"\draw[otGreenDark,line width=1pt,dashed] %s -- %s;" % (_P2(D), _P2(Hh)), _droit(Hh, 0, 90, .16, _V),
         r"\draw[otOrange!85!black,line width=1.6pt] %s -- %s;" % (_P2(A), _P2(D))]
    mAD = ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2)
    L += [_T(mAD[0] - .25, mAD[1], r"$5$ cm : oblique", "east", _O), _T(D[0] + .08, 0.75, r"$4$ cm", "west", _V),
          _T(B[0] / 2 + .4, -.45, r"hauteur $4$ cm, pas le côté oblique : $6 \times 4 = 24$ cm$^2$", "north", _V),
          _T(2.3, -.1, "$6$ cm", "north", _N)]
    L += _pt(A, "A", 225) + _pt(B, "B", 315) + _pt(C, "C", 45) + _pt(D, "D", 135) + _pt(Hh, "H", 250, _V, .28)
    TRX["3021_q2"] = (round(_m.dist(A, D) / k, 9), round(_m.dist(D, Hh) / k, 9), 6 * 4)
    return _tikz(L)


def tr3021_q5():
    L, b = _seg(0, 0, [(r"dm$^2$", 1.6, "b"), (r"cm$^2$", 1.6, "v"), (r"mm$^2$", 1.6, "b")])
    for x0, x1, t in ((b[1], b[2], r"$\times 100$"), (b[2], b[3], r"$\times 100$")):
        pass
    L.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (%s,.7) to[bend left=35] node[midway,above=1pt,text=otGreenDark,font=%s] {$\times 100$} (%s,.7);" % (_f(2.4), _P, _f(4.0)))
    L.append(r"\draw[otOrange!85!black,line width=.8pt,-{Stealth[length=2mm]}] (%s,.7) to[bend right=35] node[midway,above=1pt,text=otOrange!85!black,font=%s] {$\div 100$} (%s,.7);" % (_f(2.4), _P, _f(0.8)))
    L.append(_T(2.4, -.15, r"$24$ cm$^2$ $= 2\,400$ mm$^2$ $= 0{,}24$ dm$^2$", "north", _V))
    TRX["3021_q5"] = (24 * 100, 24 / 100, 12 * 100, 12 / 100)
    return _tikz(L)


FIGURES["tr3021_q2"] = tr3021_q2()
FIGURES["tr3021_q5"] = tr3021_q5()


# ============================================================== 3040 : dalle et marge
def tr3040_q2():
    s = 1.5
    L = [r"\filldraw[fill=otGreen!25,draw=otGreenDark,line width=.9pt] (0,0) rectangle (%s,%s);" % (_f(s), _f(s)),
         _T(s / 2, -.1, "$50$ cm", "north", _V), _T(-.1, s / 2, "$50$ cm", "east", _V),
         _T(s + .3, s / 2, r"$50 \times 50 = 2\,500$ cm$^2$\\$= 0{,}25$ m$^2$", "west", _V)]
    TRX["3040_q2"] = (50 * 50, 2500 / 10000)
    return _tikz(L)


def tr3040_q4():
    k = .06
    L, b = _seg(0, 0, [(r"$72$ dalles", 72 * k, "b"), (r"$7{,}2$", 7.2 * k, "o")])
    L.append(r"\draw[otGreenDark,line width=1pt,dashed] (%s,-.15) -- (%s,.75);" % (_f(80 * k), _f(80 * k)))
    L.append(_T(80 * k, .78, "$80$", "south", _V))
    L.append(_T(b[-1] / 2 + .2, -.15, r"$72 \times 1{,}1 = 79{,}2$ : on achète $80$ dalles", "north", _V))
    TRX["3040_q4"] = (72 * 1.1, 80, 80 * 2.5)
    return _tikz(L)


FIGURES["tr3040_q2"] = tr3040_q2()
FIGURES["tr3040_q4"] = tr3040_q4()


# ============================================================== 3038 : le tour du stade
def tr3038_q2():
    k = .035
    L_, r = 90 * k, 30 * k
    L = [r"\filldraw[fill=otGreen!15,draw=otGreenDark,line width=1pt] (0,%s) -- (%s,%s) arc (90:-90:%s) -- (0,%s) arc (270:90:%s) -- cycle;" % (_f(r), _f(L_), _f(r), _f(r), _f(-r), _f(r)),
         r"\draw[otNavy!60,line width=.6pt,dashed] (0,%s) -- (0,%s);" % (_f(r), _f(-r)),
         r"\draw[otNavy!60,line width=.6pt,dashed] (%s,%s) -- (%s,%s);" % (_f(L_), _f(r), _f(L_), _f(-r)),
         _T(L_ / 2, r + .08, "$90$ m", "south", _N), _T(L_ / 2, -r - .08, "$90$ m", "north", _N),
         _T(L_ / 2, -r - .6, r"deux demi-cercles $=$ un cercle de diamètre $60$ m\\tour $= 180 + 60\pi \approx 368{,}5$ m", "north", _V)]
    TRX["3038_q2"] = round(180 + 60 * _m.pi, 1)
    return _tikz(L)


FIGURES["tr3038_q2"] = tr3038_q2()


# ============================================================== 3022 : aire et quatre parcelles
_k2 = .3
_A2, _B2 = (0.0, 0.0), (12 * _k2, 0.0)
_D2 = (3 * _k2, 7 * _k2)
_C2 = _para(_A2, _B2, _D2)
_O2 = ((_A2[0] + _C2[0]) / 2, (_A2[1] + _C2[1]) / 2)


def tr3022_q2():
    H = (_D2[0], 0.0)
    L = [_poly([_A2, _B2, _C2, _D2]), r"\draw[otGreenDark,line width=1pt,dashed] %s -- %s;" % (_P2(_D2), _P2(H)), _droit(H, 0, 90, .16, _V)]
    L += [_milieu_label(_A2, _B2, "$12$ m", _N, .28, -1), _T(_D2[0] + .1, _D2[1] / 2, "$7$ m", "west", _V)]
    L += _pt(_A2, "A", 225) + _pt(_B2, "B", 315) + _pt(_C2, "C", 45) + _pt(_D2, "D", 135) + _pt(H, "H", 270, _V)
    L.append(_T(_C2[0] + .3, _D2[1] / 2, r"$12 \times 7 = 84$ m$^2$", "west", _V))
    TRX["3022_q2"] = 12 * 7
    return _tikz(L)


def tr3022_q5():
    cols = ("otGreen!25", "otSky", "otGreen!25", "otSky")
    L = []
    for (p, q), c in zip(((_A2, _B2), (_B2, _C2), (_C2, _D2), (_D2, _A2)), cols):
        L.append(_poly([p, q, _O2], c, _N, .8))
    L += _pt(_A2, "A", 225) + _pt(_B2, "B", 315) + _pt(_C2, "C", 45) + _pt(_D2, "D", 135) + _pt(_O2, "O", 90, _O, .25)
    L.append(_T(_C2[0] + .3, _D2[1] / 2, r"$84 \div 4 = 21$ m$^2$\\pour chaque parcelle", "west", _V))
    TRX["3022_q5"] = 84 / 4
    return _tikz(L)


FIGURES["tr3022_q2"] = tr3022_q2()
FIGURES["tr3022_q5"] = tr3022_q5()


# ============================================================== 3023 : partie plantée
def tr3023_q4():
    k = .5
    O = (0.0, 0.0)
    A, C = (-3 * k, 0.0), (3 * k, 0.0)
    B, D = (0.0, -2 * k), (0.0, 2 * k)
    L = [r"\filldraw[fill=otGreen!25,draw=otGreenDark,line width=.9pt,even odd rule] %s -- %s -- %s -- %s -- cycle %s circle (%s);"
         % (_P2(A), _P2(B), _P2(C), _P2(D), _P2(O), _f(1 * k)),
         r"\draw[otNavy,line width=.8pt] %s circle (%s);" % (_P2(O), _f(1 * k))]
    L += _pt(A, "A", 180) + _pt(B, "B", 270) + _pt(C, "C", 0) + _pt(D, "D", 90)
    L.append(_T(3 * k + .55, .2, r"$12 - \pi \approx 8{,}86$ m$^2$\\soit environ $886$ dm$^2$", "west", _V))
    TRX["3023_q4"] = (6 * 4 / 2, round(12 - _m.pi, 2))
    return _tikz(L)


FIGURES["tr3023_q4"] = tr3023_q4()


def cours_conversions():
    L, b = _seg(0, 0, [(r"m$^2$", 1.5, "b"), (r"dm$^2$", 1.5, "b"), (r"cm$^2$", 1.5, "b"), (r"mm$^2$", 1.5, "b")])
    for i in range(3):
        L.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (%s,.7) to[bend left=35] node[midway,above=1pt,text=otGreenDark,font=%s] {$\times 100$} (%s,.7);" % (_f(b[i] + .75), _P, _f(b[i + 1] + .75)))
    L.append(_T(3.0, -.15, r"$1$ ha $= 10\,000$ m$^2$ ; $1$ a $= 100$ m$^2$", "north", _V))
    return _tikz(L)


FIGURES["cours_conversions"] = cours_conversions()
