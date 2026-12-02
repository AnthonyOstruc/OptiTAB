# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py. Dessins TikZ directs sur
quadrillage ou papier blanc ; les coordonnées sont calculées ici, les images par symétrie sont obtenues par calcul
(et non à la main), et les grandeurs dessinées sont rangées dans TRX, recontrôlées par verif_transition_275.py.
Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
import math as _m

TRX = {}
_V = "otGreenDark"
_O = "otOrange!85!black"
_N = "otNavy"
_P = r"\otRegular\fontsize{8.5}{10}\selectfont"
_U = .42   # côté d'un carreau (cm)


def _f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, _f(x), _f(y), s)


def _tikz(L):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + L + [r"\end{tikzpicture}"])


def _q(p):
    """Point en carreaux -> cm."""
    return (p[0] * _U, p[1] * _U)


def _P2(p):
    return "(%s,%s)" % (_f(p[0]), _f(p[1]))


def _grille(x0, y0, x1, y1):
    return [r"\draw[otNavy!18,line width=.3pt,step=%s] (%s,%s) grid (%s,%s);" % (_f(_U), _f(x0 * _U), _f(y0 * _U), _f(x1 * _U), _f(y1 * _U))]


def _pt(p, nom, ang=45, c=_N, d=.22, carreaux=True):
    q = _q(p) if carreaux else p
    return [r"\fill[%s] %s circle (1.8pt);" % (c, _P2(q)),
            _T(q[0] + d * _m.cos(_m.radians(ang)), q[1] + d * _m.sin(_m.radians(ang)), "$%s$" % nom, c=c)]


def _chemin(p, dx, dy, c, carreaux=True):
    """Flèche horizontale puis verticale (en carreaux) depuis p."""
    a = _q(p)
    b = _q((p[0] + dx, p[1]))
    e = _q((p[0] + dx, p[1] + dy))
    st = r"\draw[%s,line width=1pt,-{Stealth[length=2mm]}]" % c
    L = []
    if dx:
        L.append(st + " %s -- %s;" % (_P2(a), _P2(b)))
    if dy:
        L.append(st + " %s -- %s;" % (_P2(b), _P2(e)))
    return L


def _code(p, q, n=1, c=_N):
    """Codage d'égalité (n traits) au milieu de [pq] (en cm)."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    a = _m.degrees(_m.atan2(q[1] - p[1], q[0] - p[0]))
    L = []
    for k in range(n):
        dd = (k - (n - 1) / 2) * .07
        cx, cy = mx + dd * _m.cos(_m.radians(a)), my + dd * _m.sin(_m.radians(a))
        b = _m.radians(a + 70)
        L.append(r"\draw[%s,line width=.7pt] (%s,%s) -- (%s,%s);" % (c, _f(cx - .1 * _m.cos(b)), _f(cy - .1 * _m.sin(b)), _f(cx + .1 * _m.cos(b)), _f(cy + .1 * _m.sin(b))))
    return L


def _droit(o, t1, t2, s=.18, c=_N):
    u = (o[0] + s * _m.cos(_m.radians(t1)), o[1] + s * _m.sin(_m.radians(t1)))
    v = (o[0] + s * _m.cos(_m.radians(t2)), o[1] + s * _m.sin(_m.radians(t2)))
    w = (u[0] + v[0] - o[0], u[1] + v[1] - o[1])
    return r"\draw[%s,line width=.6pt] %s -- %s -- %s;" % (c, _P2(u), _P2(w), _P2(v))


def _demi(o, p):
    return (2 * o[0] - p[0], 2 * o[1] - p[1])


def _carte(x, y, txt, etat="ok", w=3.2, h=.62):
    st = {"ok": (_V, "otGreen!22", _V), "non": (_O, "otOrange!14", _O), "b": (_N, "otSky", "otInk")}[etat]
    return [r"\draw[%s,line width=.75pt,rounded corners=2.5pt,fill=%s] (%s,%s) rectangle (%s,%s);" % (st[0], st[1], _f(x - w / 2), _f(y - h / 2), _f(x + w / 2), _f(y + h / 2)),
            _T(x, y, txt, c=st[2])]


# ============================================================== 2999 : chemins par O
_O99 = (6, 4)
_A99 = (2, 6)


def tr2999_q1():
    O, A = _O99, _A99
    A2 = _demi(O, A)
    L = _grille(0, 0, 12, 8)
    L += _chemin(A, 4, -2, _O) + _chemin(O, 4, -2, _V)
    L += _pt(A, "A", 135) + _pt(O, "O", 200, d=.28) + _pt(A2, "A'", 315, _V)
    L.append(_T(12 * _U + .2, 5 * _U, r"de $A$ à $O$ :\\$4$ à droite, $2$ en bas\\même chemin\\de $O$ à $A'$", "west", _V))
    TRX["2999_q1"] = A2
    return _tikz(L)


FIGURES["tr2999_q1"] = tr2999_q1()


def tr2999_q4():
    O = _O99
    G = (10, 5)
    H = _demi(O, G)
    L = _grille(0, 0, 12, 8)
    L += _chemin(G, -4, -1, _O) + _chemin(O, -4, -1, _V)
    L += _pt(G, "G", 45) + _pt(O, "O", 315, d=.28) + _pt(H, "H", 225, _V)
    L.append(_T(12 * _U + .2, 4 * _U, r"de $G$ à $O$ :\\$4$ à gauche, $1$ en bas\\on continue :\\on trouve $H$", "west", _V))
    TRX["2999_q4"] = H
    return _tikz(L)


FIGURES["tr2999_q4"] = tr2999_q4()


def tr2999_q5():
    O, B = (3.0, 1.2), (1.5, 2.6)
    B2 = _demi(O, B)
    L = [r"\draw[otNavy,line width=.9pt] %s -- %s;" % (_P2(B), _P2(B2))]
    L += _code(B, O, 2, _V) + _code(O, B2, 2, _V)
    L += _pt(B, "B", 135, carreaux=False) + _pt(O, "O", 45, carreaux=False) + _pt(B2, "B'", 315, _V, carreaux=False)
    L.append(_T(5.0, 1.2, r"$OB = OB'$, $B$, $O$, $B'$ alignés :\\$O$ est le milieu de $[BB']$", "west", _V))
    TRX["2999_q5"] = (round(_m.dist(O, B), 9) == round(_m.dist(O, B2), 9))
    return _tikz(L)


FIGURES["tr2999_q5"] = tr2999_q5()


# ============================================================== 3006 : le fanion, miroir ou demi-tour
def tr3006_q4():
    B, C, D = (0, 3), (2, 1.5), (0, 0)   # fanion : base [BD] verticale de 3 carreaux, pointe à 2 carreaux
    L = _grille(-1, -1, 4, 4)
    L.append(r"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(_q(B)), _P2(_q(C)), _P2(_q(D))))
    L.append(r"\draw[otGreenDark,line width=.8pt,dashed] %s -- %s;" % (_P2(_q((0, 1.5))), _P2(_q(C))))
    L += _pt(B, "B", 135) + _pt(C, "C", 0) + _pt(D, "D", 225)
    L.append(_T(4 * _U + .2, 1.5 * _U, r"base $3$, hauteur $2$ :\\$\dfrac{2 \times 3}{2} = 3$ carreaux", "west", _V))
    TRX["3006_q4"] = 2 * 3 / 2
    return _tikz(L)


FIGURES["tr3006_q4"] = tr3006_q4()


def _miroir_demi(nom, lettre):
    L = _carte(0, 0, r"{\Large %s}\\départ" % lettre, "b", w=2.3, h=1.6)
    L += _carte(2.6, 0, r"{\Large\scalebox{-1}[1]{%s}}\\miroir :\\retourné" % lettre, "non", w=2.3, h=1.6)
    L += _carte(5.2, 0, r"{\Large\rotatebox[origin=c]{180}{%s}}\\demi-tour :\\tête en bas" % lettre, "ok", w=2.3, h=1.6)
    return _tikz(L)


FIGURES["tr3006_q5"] = _miroir_demi("tr3006_q5", "F")
FIGURES["tr3012_q5"] = _miroir_demi("tr3012_q5", "P")


# ============================================================== 3003 : construire A' et B'
def tr3003_q1():
    d1, d2 = (0.0, -0.3), (2.6, 3.0)                   # axe (d)
    A = (0.2, 2.2)
    ux, uy = (d2[0] - d1[0]), (d2[1] - d1[1])
    n = _m.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    t = (A[0] - d1[0]) * ux + (A[1] - d1[1]) * uy
    H = (d1[0] + t * ux, d1[1] + t * uy)
    A2 = _demi(H, A)
    a = _m.degrees(_m.atan2(uy, ux))
    L = [r"\draw[otNavy,line width=1pt] %s -- %s;" % (_P2(d1), _P2(d2)), _T(d2[0] + .05, d2[1] + .05, "$(d)$", "south west", _N),
         r"\draw[otGreenDark,line width=.8pt,dashed] %s -- %s;" % (_P2(A), _P2(A2)), _droit(H, a, a + 90, .18, _V)]
    L += _code(A, H, 1, _V) + _code(H, A2, 1, _V)
    L += _pt(A, "A", 135, carreaux=False) + _pt(H, "H", -45 + a, _V, .3, carreaux=False) + _pt(A2, "A'", 315, _V, carreaux=False)
    L.append(_T(3.2, 1.0, r"perpendiculaire à $(d)$ par $A$,\\puis $HA' = HA$", "west", _V))
    TRX["3003_q1"] = round(_m.dist(A, H), 9) == round(_m.dist(H, A2), 9)
    return _tikz(L)


def tr3003_q2():
    d1, d2 = (0.0, 0.0), (4.2, 0.0)
    R, S = (0.9, 0.0), (3.1, 0.0)
    B = (1.7, 1.3)
    B2 = (B[0], -B[1])
    rR, rS = _m.dist(R, B), _m.dist(S, B)
    L = [r"\draw[otNavy,line width=1pt] %s -- %s;" % (_P2(d1), _P2(d2)), _T(d2[0] + .05, .05, "$(d)$", "south west", _N)]
    for C0, r in ((R, rR), (S, rS)):
        for a0, st in ((_m.degrees(_m.atan2(B2[1] - C0[1], B2[0] - C0[0])), "otGreenDark,line width=.7pt"),
                       (_m.degrees(_m.atan2(B[1] - C0[1], B[0] - C0[0])), "otMuted,line width=.5pt,dashed")):
            s0 = (C0[0] + r * _m.cos(_m.radians(a0 - 18)), C0[1] + r * _m.sin(_m.radians(a0 - 18)))
            L.append(r"\draw[%s] %s arc (%s:%s:%s);" % (st, _P2(s0), _f(a0 - 18), _f(a0 + 18), _f(r)))
    L += _pt(R, "R", 225, carreaux=False) + _pt(S, "S", 315, carreaux=False) + _pt(B, "B", 97, d=.36, carreaux=False) + _pt(B2, "B'", 262, _V, .4, carreaux=False)
    L.append(_T(5.0, -.4, r"arcs de centres $R$ et $S$\\passant par $B$ :\\ils se recoupent en $B'$", "west", _V))
    TRX["3003_q2"] = (round(_m.dist(R, B2), 9) == round(rR, 9), round(_m.dist(S, B2), 9) == round(rS, 9))
    return _tikz(L)


FIGURES["tr3003_q1"] = tr3003_q1()
FIGURES["tr3003_q2"] = tr3003_q2()


# ============================================================== 3001 : E' et le cercle
def tr3001_q1():
    O, E = (2.0, 1.0), (0.4, 2.0)
    E2 = _demi(O, E)
    L = [r"\draw[otNavy!60,line width=.6pt,dashed] %s -- %s;" % (_P2(E), _P2(E2))]
    L += _code(E, O, 1, _V) + _code(O, E2, 1, _V)
    a0 = _m.degrees(_m.atan2(E2[1] - O[1], E2[0] - O[0]))
    rr = _m.dist(O, E)
    s0 = (O[0] + rr * _m.cos(_m.radians(a0 - 15)), O[1] + rr * _m.sin(_m.radians(a0 - 15)))
    L.append(r"\draw[otGreenDark,line width=.7pt] %s arc (%s:%s:%s);" % (_P2(s0), _f(a0 - 15), _f(a0 + 15), _f(rr)))
    L += _pt(E, "E", 135, carreaux=False) + _pt(O, "O", 90, carreaux=False) + _pt(E2, "E'", a0, _V, .32, carreaux=False)
    L.append(_T(4.3, 1.0, r"droite $(EO)$, puis compas :\\$OE' = OE$", "west", _V))
    TRX["3001_q1"] = round(_m.dist(O, E), 9) == round(_m.dist(O, E2), 9)
    return _tikz(L)


def tr3001_q5():
    O, K = (2.4, 1.4), (0.9, 2.2)
    K2 = _demi(O, K)
    r = .75
    L = [r"\draw[otNavy,line width=.9pt] %s circle (%s);" % (_P2(K), _f(r)),
         r"\draw[otGreenDark,line width=.9pt] %s circle (%s);" % (_P2(K2), _f(r)),
         r"\draw[otMuted,line width=.6pt,dashed] %s -- %s;" % (_P2(K), _P2(K2))]
    L += _code(K, O, 1, _O) + _code(O, K2, 1, _O)
    L += _pt(K, "K", 90, carreaux=False) + _pt(O, "O", 90, carreaux=False) + _pt(K2, "K'", 270, _V, carreaux=False)
    L.append(_T(K2[0] + r + .25, K2[1], r"centre $K'$,\\même rayon $1{,}5$ cm", "west", _V))
    TRX["3001_q5"] = (round(_m.dist(O, K), 9) == round(_m.dist(O, K2), 9), 1.5)
    return _tikz(L)


FIGURES["tr3001_q1"] = tr3001_q1()
FIGURES["tr3001_q5"] = tr3001_q5()


# ============================================================== 3008 : le glissement
def tr3008_q4():
    forme = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
    v = (4, 2)
    image = [(x + v[0], y + v[1]) for x, y in forme]
    L = _grille(-1, -1, 8, 5)
    L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- cycle;" % " -- ".join(_P2(_q(p)) for p in forme))
    L.append(r"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.9pt] %s -- cycle;" % " -- ".join(_P2(_q(p)) for p in image))
    L += _chemin((0, 0), 4, 2, _V)
    L.append(_T(8 * _U + .2, 2 * _U, r"ni retournée,\\ni tête en bas :\\glissement de $4$\\vers la droite\\et $2$ vers le haut", "west", _V))
    TRX["3008_q4"] = v
    return _tikz(L)


FIGURES["tr3008_q4"] = tr3008_q4()


# ============================================================== 3005 : aires et M'
def tr3005_q3():
    k = .45
    A, B, C = (0, 0), (6 * k, 0), (0, 4 * k)
    O = (3.6, 1.2)
    A2, B2, C2 = _demi(O, A), _demi(O, B), _demi(O, C)
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A), _P2(B), _P2(C)),
         r"\filldraw[fill=otGreen!22,draw=otGreenDark,line width=.9pt] %s -- %s -- %s -- cycle;" % (_P2(A2), _P2(B2), _P2(C2)),
         _droit(A, 0, 90), _droit(A2, 180, 270, c=_V)]
    L += _pt(A, "A", 225, carreaux=False) + _pt(B, "B", 315, carreaux=False) + _pt(C, "C", 135, carreaux=False)
    L += _pt(A2, "A'", 45, _V, carreaux=False) + _pt(B2, "B'", 135, _V, carreaux=False) + _pt(C2, "C'", 315, _V, carreaux=False)
    L += _pt(O, "O", 90, _O, carreaux=False)
    L.append(_T(3.6, -.5, r"$\dfrac{6 \times 4}{2} = 12$ cm$^2$ pour chacun des deux triangles", "north", _V))
    TRX["3005_q3"] = (6 * 4 / 2, round(_m.dist(A2, B2) / k, 9), round(_m.dist(A2, C2) / k, 9))
    return _tikz(L)


def tr3005_q5():
    k = .6
    A2, B2 = (0, 0), (6 * k, 0)
    M2 = (2 * k, 0)
    L = [r"\draw[otNavy,line width=1pt] %s -- %s;" % (_P2(A2), _P2(B2))]
    L += _pt(A2, "A'", 90, carreaux=False) + _pt(M2, "M'", 90, _V, carreaux=False) + _pt(B2, "B'", 90, carreaux=False)
    L.append(r"\draw[otGreenDark,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-.3) -- (%s,-.3);" % _f(2 * k))
    L.append(r"\draw[otOrange!85!black,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (%s,-.3) -- (%s,-.3);" % (_f(2 * k), _f(6 * k)))
    L.append(_T(k, -.4, "$2$ cm", "north", _V))
    L.append(_T(4 * k, -.4, r"$6 - 2 = 4$ cm", "north", _O))
    TRX["3005_q5"] = 6 - 2
    return _tikz(L)


FIGURES["tr3005_q3"] = tr3005_q3()
FIGURES["tr3005_q5"] = tr3005_q5()

# ============================================================== 3015 : centre sans axe
FIGURES["tr3015_q2"] = _tikz(_carte(0, 0, r"{\Large N}\\un centre\\aucun axe", "ok", w=2.3, h=1.6)
                             + _carte(2.6, 0, r"{\Large Z}\\un centre\\aucun axe", "ok", w=2.3, h=1.6)
                             + _carte(5.2, 0, r"{\Large E}\\un axe\\pas de centre", "non", w=2.3, h=1.6))


# ============================================================== 3019 : l'aire réelle
def tr3019_q5():
    s = 1.2
    L = _grille(0, 0, 3, 3)
    L.append(r"\filldraw[fill=otGreen!25,draw=otGreenDark,line width=.9pt] (0,0) rectangle (%s,%s);" % (_f(_U), _f(_U)))
    L.append(_T(_U / 2, -.12, r"$2{,}5$ cm", "north", _V, _P))
    L.append(_T(3 * _U + .25, 1.5 * _U, r"$20 \div 8 = 2{,}5$ cm ;\\$2{,}5 \times 2{,}5 = 6{,}25$ cm$^2$ ;\\$12 \times 6{,}25 = 75$ cm$^2$", "west", _V))
    TRX["3019_q5"] = (20 / 8, 2.5 * 2.5, 12 * 6.25)
    return _tikz(L)


FIGURES["tr3019_q5"] = tr3019_q5()

FIGURES["cours_miroir"] = _miroir_demi("cours_miroir", "R")
