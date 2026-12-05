# -*- coding: utf-8 -*-
r"""Figures du quiz « Pyramides, cônes et volumes » (4e, notion 289).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes outils et conventions que le cours (../../figures/figures.py) : perspective cavalière (40°, 0,6), faces
visibles calculées, toute arête cachée en pointillés (hauteur et rayon d'un cône compris, puisqu'ils sont à
l'intérieur) ; données en orange, réponses et traits de corrigé en vert (corrigés seulement). Chaque solide est
dessiné à l'échelle de ses vraies dimensions ; les triangles rectangles « cachés » sont redessinés à part, sans
perspective. Figures d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
import math
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig289_cours", _dir / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
f, Q, tikz, lerp, moy = _c.f, _c.Q, _c.tikz, _c.lerp, _c.moy
nd, txt, milieu, pt, seg, poly2, fill2, lien = _c.nd, _c.txt, _c.milieu, _c.pt, _c.seg, _c.poly2, _c.fill2, _c.lien
angle_droit2, Vue, Solide, pyramide, pave = _c.angle_droit2, _c.Vue, _c.Solide, _c.pyramide, _c.pave
cone, sous_ellipse, triangle_rect, patron_pyramide = _c.cone, _c.sous_ellipse, _c.triangle_rect, _c.patron_pyramide
CX, CY, RY = _c.CX, _c.CY, _c.RY
OR, VE, ORT, ANG, ANGO, ANGV = _c.OR, _c.VE, _c.ORT, _c.ANG, _c.ANGO, _c.ANGV

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  boite/.style={otNavy,line width=.8pt,rounded corners=3pt,fill=otSky},
  boiteV/.style={otGreenDark,line width=.9pt,rounded corners=3pt,fill=otGreen!14},
}
"""

FIGURES = {}
TOLERE = {}
DONNEES = {}   # dimensions réelles, relues par verif_quiz.py

PETIT = ",font=\\small,align=center"


def legende(p, texte, coul="otNavy", anchor="north", extra=PETIT):
    return txt(p, texte, anchor, coul, extra)


def traits_egaux(p, q, n=2, col="otGreenDark", e=0.07):
    """n petits traits de codage au milieu de [pq] (2D)."""
    m = lerp(p, q, 0.5)
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    out = []
    for k in range(n):
        o = (k - (n - 1) / 2) * 0.06
        c = (m[0] + o * ux, m[1] + o * uy)
        out.append(rf"\draw[{col},line width=.7pt] ({f(c[0] - e * uy)},{f(c[1] + e * ux)}) -- ({f(c[0] + e * uy)},{f(c[1] - e * ux)});")
    return out


def hauteur_gauche(m, x_gauche, texte, coul=OR):
    """Repère de la hauteur : trait fin depuis le point m de la hauteur jusqu'au texte, à gauche du solide."""
    p = (x_gauche, m[1])
    return [lien((m[0] - 0.03, m[1]), p), txt(p, texte, "east", coul)]


def cone_kh(xc, r, h, kh="cache", hr="cache", kr="solide", noms=True, fond="face"):
    """Cône pointe en haut, sommet K, centre H, R extrémité droite du diamètre horizontal (sur l'arc visible).
    Hauteur [KH] et rayon [HR] sont à l'intérieur du cône : traits cachés."""
    L, K, H, g, R = cone(xc, 0, r, h, fond=fond)
    L += [seg(K, H, kh), seg(H, R, hr), seg(K, R, kr),
          angle_droit2(H, (1, 0), (0, 1), 0.12, ANGV if "rep" in kh else ANG), pt(H), pt(R), pt(K)]
    if noms:
        L += [nd(K, "$K$", 90), nd(H, "$H$", 180, 0.05), nd(R, "$R$", 0, 0.08)]
    return L, K, H, R


def tri_khr(o, a, b, s, labs, cible):
    """Triangle KHR rectangle en H, sans perspective : [KH] vertical (a), [HR] horizontal (b)."""
    H, K, R = o, (o[0], o[1] + a * s), (o[0] + b * s, o[1])
    st = {"v": "solide", "h": "solide", "hyp": "solide"}
    col = {"v": OR, "h": OR, "hyp": OR}
    st[cible], col[cible] = "rep", VE
    L = [fill2([H, K, R], "otGreen!14"), seg(H, K, st["v"]), seg(H, R, st["h"]), seg(K, R, st["hyp"]),
         angle_droit2(H, (1, 0), (0, 1), 0.14, ANG), nd(K, "$K$", 90, 0.05), nd(H, "$H$", 180, 0.06), nd(R, "$R$", 0, 0.06),
         nd(lerp(H, K, 0.5), labs[0], 180, 0.08, col["v"]), nd(lerp(H, R, 0.5), labs[1], 270, 0.07, col["h"]),
         milieu(K, R, labs[2], 1, 0.08, col["hyp"])]
    return L


def pyr_carree(c, h, s, o=(0, 0), fond="face", aretes=None):
    v = Vue(s, o)
    py = pyramide(c, c, h, v)
    O = v(c / 2, c / 2, 0)
    L = []
    if fond is None:
        L.append(fill2([py.p(k) for k in "ABCD"], "otGreen!18"))
    L += py.dessin(fond=fond, speciaux=aretes)
    L += [seg(py.p("S"), O, "hauteur"), angle_droit2(O, (1, 0), (0, 1), 0.12, ANGO), pt(O, ORT)]
    return L, py, v, O


# ================================================================== épreuve : les chocolats de Noé
S0 = 0.75
PY0 = (2, 3.6)                       # côté de la base, hauteur
CO0 = (1.2, 3.7, 3.5)                # rayon HR, génératrice KR, hauteur KH
DONNEES["chocolats"] = {"pyramide": PY0, "cone": CO0, "boite": (12, 8, 4)}
XP0 = 0.0                            # abscisse du coin avant gauche de la pyramide
XC0 = XP0 + (2 + 2 * CX) * S0 + 1.45  # axe du cône


def chocolat_pyramide(fond="face", aretes=None):
    L, py, v, O = pyr_carree(2, 3.6, S0, (XP0, 0), fond, aretes)
    L.append(milieu(py.p("A"), py.p("B"), r"$2$ cm", -1, 0.1, OR))
    return L, py, v, O


def chocolat_cone(kh="cache", kr="donnee", lab_g=True):
    r, g, h = (x * S0 for x in CO0)
    L, K, H, R = cone_kh(XC0, r, h, kh=kh, hr="hauteur", kr=kr)
    L.append(txt(sous_ellipse(XC0, 0, r, 0.5), r"$1{,}2$ cm", "north", OR))
    if lab_g:
        L.append(milieu(K, R, r"$3{,}7$ cm", 1, 0.1, OR))
    return L, K, H, R


def contexte():
    L, py, v, O = chocolat_pyramide()
    Lc, K, H, R = chocolat_cone()
    L += Lc
    L += [legende((v(1, 0, 0)[0], -0.62), r"chocolat-pyramide\\\textcolor{otOrange!80!black}{hauteur : $3{,}6$ cm}"),
          legende((XC0, -0.62), "chocolat-cône")]
    return tikz(L)


FIGURES["x_contexte"] = contexte()


# x1 : la boîte
def boite_volume():
    s = 0.38
    v = Vue(s)
    pv = pave(12, 8, 4, v)
    L = pv.dessin()
    L += [milieu(pv.p("A"), pv.p("B"), r"$12$ cm", -1, 0.1, OR), milieu(pv.p("B"), pv.p("C"), r"$8$ cm", -1, 0.1, OR),
          milieu(pv.p("A"), pv.p("E"), r"$4$ cm", 1, 0.1, OR),
          txt((v(6, 0, 0)[0], -0.6), r"$V = 12 \times 8 \times 4 = 384$ cm³", "north", VE)]
    return tikz(L)


FIGURES["x1_corrige"] = boite_volume()


# x2 : quatre arêtes latérales égales
def x2():
    v = Vue(S0, (XP0, 0))
    py = pyramide(2, 2, 3.6, v)
    lat = {}
    for k in "ABCD":
        lat[("S", k)] = "vert" if py.visible("S", k) else "vertc"
    L, py, v, O = pyr_carree(2, 3.6, S0, (XP0, 0), aretes=lat)
    for k in "ABCD":
        L += traits_egaux(py.p("S"), py.p(k), 2)
    L.append(milieu(py.p("A"), py.p("B"), r"$2$ cm", -1, 0.1, OR))
    L.append(legende((v(1, 0, 0)[0], -0.55), r"$4$ arêtes latérales de même longueur :\\$4$ triangles isocèles superposables", VE))
    return tikz(L)


FIGURES["x2_corrige"] = x2()


# x3 : la hauteur KH (Pythagore)
def x3():
    r, g, h = (x * S0 for x in CO0)
    L, K, H, R = cone_kh(XC0, r, h, kh="repc", hr="hauteur", kr="donnee")
    xt = XC0 + r + 1.35
    L += tri_khr((xt, 0), 3.5, 1.2, S0, (r"$3{,}5$ cm", r"$1{,}2$ cm", r"$3{,}7$ cm"), "v")
    return tikz(L)


FIGURES["x3_corrige"] = x3()


# x4 : les deux patrons
def secteur(cx, cy, g, r, style_arc="rep"):
    th = 360 * r / g
    a0, a1 = 270 - th / 2, 270 + th / 2
    p0 = (cx + g * math.cos(math.radians(a0)), cy + g * math.sin(math.radians(a0)))
    p1 = (cx + g * math.cos(math.radians(a1)), cy + g * math.sin(math.radians(a1)))
    sect = rf"({f(cx)},{f(cy)}) -- {Q(p0)} arc[start angle={f(a0)},end angle={f(a1)},radius={f(g)}] -- cycle;"
    dc = (cx, cy - g - r)
    L = [r"\fill[otOrange!20] " + sect, r"\draw[solide] " + sect,
         rf"\draw[{style_arc}] {Q(p0)} arc[start angle={f(a0)},end angle={f(a1)},radius={f(g)}];",
         rf"\fill[otSky] {Q(dc)} circle ({f(r)});", rf"\draw[solide] {Q(dc)} circle ({f(r)});", pt(dc, "otNavy", 1.2)]
    return L, p0, p1, dc, th


def x4():
    sn = 0.3
    a_lat = math.sqrt(1 + 1 + 3.6 ** 2)                    # arête latérale de la pyramide (cm)
    L, P_ = patron_pyramide(2 * sn, a_lat * sn, (1.3, 0.3))
    ext = 1 * sn + P_["hc"]
    L.append(legende((1.3, 0.3 - ext - 0.12), r"d'un seul morceau :\\$1$ carré et $4$ triangles", VE))
    g, r = 3.7 * sn, 1.2 * sn
    cx, cy = 4.45, 1.2
    Ls, p0, p1, dc, th = secteur(cx, cy, g, r)
    L += Ls
    L += [seg(dc, (dc[0] + r, dc[1]), "otOrange!85!black,line width=.8pt"), nd((dc[0] + r, dc[1]), r"$1{,}2$ cm", 0, 0.08, OR),
          seg((cx, cy), p1, "rep"), milieu((cx, cy), p1, r"$3{,}7$ cm", 1, 0.08, VE),
          legende((cx, dc[1] - r - 0.12), r"arc $=$ périmètre\\de la base", VE)]
    DONNEES["x4"] = {"arete": a_lat, "angle": th, "hc": P_["hc"] / sn}
    return tikz(L)


FIGURES["x4_corrige"] = x4()


# x5 : volume de la pyramide
def x5():
    L, py, v, O = chocolat_pyramide(fond=None)
    x = v(1, 0, 0)[0]
    L += [txt((x, -0.55), r"hauteur : $3{,}6$ cm", "north", OR),
          txt((x, -1.05), r"$\mathcal{B} = 2 \times 2 = 4$ cm²", "north", VE),
          txt((x, -1.6), r"$V = \dfrac{4 \times 3{,}6}{3} = 4{,}8$ cm³", "north", VE)]
    return tikz(L)


FIGURES["x5_corrige"] = x5()


# x6 : volume du cône
def x6():
    r, g, h = (x * S0 for x in CO0)
    L, K, H, R = cone_kh(XC0, r, h, kh="hauteur", hr="hauteur", kr="solide")
    L.append(txt(sous_ellipse(XC0, 0, r, 0.5), r"$1{,}2$ cm", "north", OR))
    L += hauteur_gauche(lerp(H, K, 0.55), XC0 - r - 0.25, r"$3{,}5$ cm")
    x = XC0 + r + 0.45
    L += [txt((x, h * 0.62), r"$V = \dfrac{\pi \times 1{,}2^2 \times 3{,}5}{3}$", "west", VE),
          txt((x, h * 0.62 - 0.85), r"$V = 1{,}68\pi \approx 5{,}28$ cm³", "west", VE)]
    return tikz(L)


FIGURES["x6_corrige"] = x6()


# x7 : les quatre étapes
def etapes(textes, larg=4.6):
    L = []
    for k, t in enumerate(textes):
        y = -1.15 * k
        st, col = ("boiteV", VE) if k == len(textes) - 1 else ("boite", "otInk")
        L += [rf"\draw[{st}] (0,{f(y - 0.4)}) rectangle ({f(larg)},{f(y + 0.4)});",
              txt((larg / 2, y), t, "center", col), txt((-0.15, y), rf"\otRegular {k + 1}", "east", "otNavy")]
        if k < len(textes) - 1:
            L.append(rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] ({f(larg / 2)},{f(y - 0.43)}) -- ({f(larg / 2)},{f(y - 0.72)});")
    return L


FIGURES["x7_corrige"] = tikz(etapes([r"$0{,}6$ L $= 600$ cm³", r"$1$ chocolat : $4{,}8$ cm³", r"$600 \div 4{,}8 = 125$",
                                     r"$125$ chocolats-pyramides"]))


# x8 : la boîte repérée, chocolat posé au fond
SB = 0.4


def boite_reperee(corrige):
    v = Vue(SB)
    pv = pave(12, 8, 4, v)
    L = [fill2([pv.p(k) for k in fa], "otSky!45") for fa in pv.faces_visibles()]
    L += pv.dessin(fond=None)
    fl = r"solide,-{Stealth[length=2mm]}"
    L += [seg(v(12, 0, 0), v(13.6, 0, 0), fl), nd(v(13.6, 0, 0), "$x$", 0, 0.04),
          seg(v(0, 0, 4), v(0, 0, 5.4), fl), nd(v(0, 0, 5.4), "$z$", 90, 0.04),
          nd(v(0, 8, 0), "$y$", 150, 0.07), nd(v(0, 0, 0), "$Q$", 225, 0.05)]
    base = [v(4, 2, 0), v(6, 2, 0), v(6, 4, 0), v(4, 4, 0)]
    gd = "otOrange!85!black,line width=.45pt,dash pattern=on 1.5pt off 1.5pt"
    L += [seg(v(4, 2, 0), v(4, 0, 0), gd), seg(v(6, 2, 0), v(6, 0, 0), gd),
          seg(v(4, 2, 0), v(0, 2, 0), gd), seg(v(4, 4, 0), v(0, 4, 0), gd)]
    L += [fill2(base, "otOrange!25"), poly2(base, "donnee")]
    tk = "otNavy,line width=.6pt"
    for x in (4, 6):
        L += [seg(v(x, 0, 0), (v(x, 0, 0)[0], v(x, 0, 0)[1] - 0.07), tk), nd(v(x, 0, 0), rf"\otRegular\footnotesize {x}", 270, 0.1, OR)]
    for y in (2, 4):
        L += [pt(v(0, y, 0), "otNavy", 1.2), nd(v(0, y, 0), rf"\otRegular\footnotesize {y}", 135, 0.06, OR)]
    L.append(seg(v(0, 0, 0), v(0, 8, 0), r"cache,-{Stealth[length=2mm]}"))
    if corrige:
        V = {"a": (4, 2, 0), "b": (6, 2, 0), "c": (6, 4, 0), "d": (4, 4, 0), "s": (5, 3, 3.6)}
        F = [("a", "b", "c", "d"), ("s", "a", "b"), ("s", "b", "c"), ("s", "c", "d"), ("s", "d", "a")]
        so = Solide(V, F, v)
        L += so.dessin()
        flv = r"otGreenDark,line width=1pt,-{Stealth[length=1.6mm]}"
        L += [seg(v(0, 0, 0), v(5, 0, 0), flv), seg(v(5, 0, 0), v(5, 2, 0), flv),
              seg(v(5, 2, 0), v(5, 3, 0), "repc"), seg(v(5, 3, 0), v(5, 3, 3.6), "repc"),
              pt(v(5, 3, 0), VE, 1.5), pt(v(5, 3, 3.6), VE, 2.0),
              nd(v(5, 3, 3.6), r"$(5\ ;\ 3\ ;\ 3{,}6)$", 0, 0.1, VE)]
    return tikz(L)


FIGURES["x8"] = boite_reperee(False)
FIGURES["x8_corrige"] = boite_reperee(True)

# ================================================================== quiz 1 : solides droits et pyramides
PRISME = {"a": (0, 0, 0), "b": (8, 0, 0), "c": (2, 6, 0), "d": (0, 0, 7), "e": (8, 0, 7), "f": (2, 6, 7)}
DONNEES["a1"] = {"pts": PRISME}


def a1(corrige):
    s = 0.3
    v = Vue(s)
    F = [("a", "b", "c"), ("d", "e", "f"), ("a", "b", "e", "d"), ("b", "c", "f", "e"), ("c", "a", "d", "f")]
    pr = Solide(PRISME, F, v)
    top = [pr.p(k) for k in "def"]
    L = [fill2([pr.p(k) for k in fa], "face") for fa in pr.faces_visibles()]
    L.append(fill2(top, "otOrange!25"))
    L += pr.dessin(fond=None)
    m = moy(top)
    p = (pr.p("e")[0] + 0.35, pr.p("f")[1] + 0.25)
    L += [lien(m, p), txt(p, r"base : $24$ cm²", "west", OR),
          milieu(pr.p("b"), pr.p("e"), r"$7$ cm", -1, 0.1, OR)]
    if corrige:
        L.append(txt((pr.p("b")[0] / 2, -0.15), r"$V = 24 \times 7 = 168$ cm³", "north", VE))
    return tikz(L)


FIGURES["a1"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


# a2 : le tétraèdre
def a2():
    v = Vue(0.55)
    V = {"p": (0, 0, 0), "q": (4.4, 0, 0), "r": (3.4, 3.2, 0), "t": (2.4, 1.0, 3.8)}
    F = [("p", "q", "r"), ("t", "p", "q"), ("t", "q", "r"), ("t", "r", "p")]
    so = Solide(V, F, v)
    L = so.dessin()
    L.append(legende((so.p("q")[0] / 2, -0.15), r"$4$ faces triangulaires :\\$1$ base et $3$ faces latérales", VE))
    return tikz(L)


FIGURES["a2_corrige"] = a2()


# a3 : quatre solides droits, à la même échelle
def a3():
    s = 0.17
    L = []
    pv = pave(7, 3, 2, Vue(s, (0, 0)))
    L += pv.dessin()
    v2 = Vue(s, (1.95, 0))
    PR = {"a": (0, 0, 0), "b": (6, 0, 0), "c": (2, 5, 0), "d": (0, 0, 3), "e": (6, 0, 3), "f": (2, 5, 3)}
    pr = Solide(PR, [("a", "b", "c"), ("d", "e", "f"), ("a", "b", "e", "d"), ("b", "c", "f", "e"), ("c", "a", "d", "f")], v2)
    L += pr.dessin()
    xc, r = 4.35, 3 * s
    L += _c.cylindre(xc, 0, r, 2 * s)
    cu = pave(4, 4, 4, Vue(s, (5.45, 0)))
    L += cu.dessin()
    for x, nom, vol in ((7 * s / 2 + 0.1, "pavé", r"$42$ cm³"), (1.95 + 3 * s + 0.15, "prisme", r"$45$ cm³"),
                        (xc, "cylindre", r"$56{,}5$ cm³"), (5.45 + 2 * s + 0.1, "cube", r"$64$ cm³")):
        L += [legende((x, -0.28), nom), legende((x, -0.72), vol, VE)]
    DONNEES["a3"] = {"prisme_base": PR}
    return tikz(L)


FIGURES["a3_corrige"] = a3()


# a4 : pyramide à base heptagonale
def pyr_n(n, R, h, v, rot):
    V = {f"p{k}": (R * math.cos(math.radians(rot + 360 * k / n)), R * math.sin(math.radians(rot + 360 * k / n)), 0)
         for k in range(n)}
    V["k"] = (0, 0, h)
    F = [tuple(f"p{k}" for k in range(n))] + [("k", f"p{k}", f"p{(k + 1) % n}") for k in range(n)]
    return Solide(V, F, v)


def a4():
    v = Vue(0.6, (0, 0))
    so = pyr_n(7, 2.2, 2.2, v, 30)       # rotation choisie : aucune arête latérale ne se superpose à une autre
    sp = {("k", f"p{k}"): ("vert" if so.visible("k", f"p{k}") else "vertc") for k in range(7)}
    L = so.dessin(speciaux=sp)
    L.append(legende((0, -1.0), r"$7$ arêtes latérales (en vert) et $7$ arêtes de base : $14$\\$1$ base et $7$ faces latérales : $8$ faces", VE))
    return tikz(L)


FIGURES["a4_corrige"] = a4()

# a5 : pyramide KHIJN, [KH] perpendiculaire à la base
PKH = {"H": (0, 0, 0), "I": (5, 0, 0), "J": (5, 3, 0), "N": (0, 3, 0), "K": (0, 0, 4)}
DONNEES["a5"] = PKH


def a5(corrige):
    v = Vue(0.55)
    F = [("H", "I", "J", "N"), ("K", "H", "I"), ("K", "I", "J"), ("K", "J", "N"), ("K", "N", "H")]
    so = Solide(PKH, F, v)
    L = [fill2([so.p(k) for k in fa], "face") for fa in so.faces_visibles()]
    if corrige:
        L.append(fill2([so.p(k) for k in "KHI"], "otGreen!22"))
        L += so.dessin(fond=None, speciaux={("K", "H"): "rep"})
        L.append(angle_droit2(so.p("H"), (1, 0), (0, 1), 0.16, ANGV))
        m = lerp(so.p("H"), so.p("K"), 0.55)
        L += hauteur_gauche(m, -0.2, "hauteur", VE)
    else:
        L += so.dessin(fond=None)
    L += [nd(so.p("K"), "$K$", 90), nd(so.p("H"), "$H$", 225), nd(so.p("I"), "$I$", 315),
          nd(so.p("J"), "$J$", 10), nd(so.p("N"), "$N$", 165, 0.08)]
    return tikz(L)


FIGURES["a5"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ================================================================== quiz 2 : cône, perspective, patrons
def b1(corrige):
    r, h = 1.1, 2.5
    if not corrige:
        L, K, H, R = cone_kh(0, r, h, kr="donnee")
        return tikz(L)
    L, K, H, R = cone_kh(0, r, h, kr="rep")
    L += [milieu(K, R, "génératrice", 1, 0.1, VE)]
    L += hauteur_gauche(lerp(H, K, 0.6), -r - 0.25, "hauteur", "otNavy")
    L.append(legende(sous_ellipse(0, 0, r, 0.5, 0.08), r"rayon $[HR]$"))
    return tikz(L)


FIGURES["b1"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


def cone_et_triangle(r, h, s, labs, cible, kh, kr, gap, noms=True):
    L, K, H, R = cone_kh(0, r * s, h * s, kh=kh, kr=kr, noms=noms)
    L += tri_khr((r * s + gap, 0), h, r, s, labs, cible)
    return L


FIGURES["b2_corrige"] = tikz(cone_et_triangle(8, 15, 0.14, (r"$15$ cm", r"$8$ cm", r"$KR = 17$ cm"), "hyp", "cache", "rep", 1.25))


# b3 : le carré de base, en vraie grandeur puis en perspective
def b3():
    c = 1.6
    L = [fill2([(0, 0), (c, 0), (c, c), (0, c)], "otSky"), poly2([(0, 0), (c, 0), (c, c), (0, c)], "solide")]
    for p, u, w in (((0, 0), (1, 0), (0, 1)), ((c, 0), (0, 1), (-1, 0)), ((c, c), (-1, 0), (0, -1)), ((0, c), (0, -1), (1, 0))):
        L.append(angle_droit2(p, u, w, 0.15, ANG))
    L.append(legende((c / 2, -0.12), r"en vraie grandeur :\\un carré"))
    v = Vue(0.8, (2.75, 0))
    py = pyramide(2, 2, 2.2, v)
    sp = {}
    for a, b in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")):
        sp[(a, b)] = "rep" if py.visible(a, b) else "repc"
    L += py.dessin(speciaux=sp)
    L.append(legende((v(1, 0, 0)[0] + 0.3, -0.12), r"en perspective :\\un parallélogramme", VE))
    return tikz(L)


FIGURES["b3_corrige"] = b3()

# b4 : quatre figures, un seul patron
CN, AN = 0.75, 0.95          # côté de la base, côtés latéraux des triangles
CELL = {"W": (1.35, 3.25), "X": (4.35, 3.25), "Y": (1.35, 0), "Z": (4.35, 0)}


def tri_ext(p, q, a, centre):
    """Triangle isocèle de côtés a accolé à [pq], du côté opposé au centre."""
    m = lerp(p, q, 0.5)
    hc = math.sqrt(a * a - (math.dist(p, q) / 2) ** 2)
    nx, ny = m[0] - centre[0], m[1] - centre[1]
    n = math.hypot(nx, ny)
    return [p, q, (m[0] + hc * nx / n, m[1] + hc * ny / n)]


def filet(o, base, lat, fond="otSky", ftri="otOrange!20", trait="solide"):
    """base : sommets du polygone de base ; lat[k] : côté latéral du triangle sur le côté k (None : pas de triangle)."""
    L, polys = [], [base]
    for k, a in enumerate(lat):
        if a:
            polys.append(tri_ext(base[k], base[(k + 1) % len(base)], a, o))
    L.append(fill2(base, fond))
    L += [fill2(t, ftri) for t in polys[1:]]
    L += [poly2(t, trait) for t in polys]
    return L


def carre(o, c=CN):
    return [(o[0] - c / 2, o[1] - c / 2), (o[0] + c / 2, o[1] - c / 2), (o[0] + c / 2, o[1] + c / 2), (o[0] - c / 2, o[1] + c / 2)]


def triangle_eq(o, c=0.95):
    R = c / math.sqrt(3)
    return [(o[0] + R * math.cos(math.radians(a)), o[1] + R * math.sin(math.radians(a))) for a in (210, 330, 90)]


FILETS = {
    "W": (lambda o: carre(o), [AN, AN, None, AN]),
    "X": (lambda o: carre(o), [AN, 0.62, AN, AN]),
    "Y": (lambda o: carre(o), [AN, AN, AN, AN]),
    "Z": (lambda o: triangle_eq(o), [AN, AN, AN]),
}
NOTES = {"W": (r"il manque\\une face", OR), "X": (r"côtés de longueurs\\différentes", OR),
         "Y": (r"$1$ carré et\\$4$ triangles", VE), "Z": (r"base\\triangulaire", OR)}
DONNEES["b4"] = {k: lat for k, (_, lat) in FILETS.items()}


def b4(corrige):
    L = []
    for nom, (fb, lat) in FILETS.items():
        o = CELL[nom]
        if corrige and o[1] == 0:
            o = (o[0], -0.8)          # place pour les notes sur deux lignes de la rangée du haut
        if corrige and nom == "Y":
            L += filet(o, fb(o), lat, "otGreen!18", "otGreen!30", "vert")
        else:
            L += filet(o, fb(o), lat)
        y = o[1] - CN / 2 - math.sqrt(AN ** 2 - (CN / 2) ** 2) - 0.12
        if corrige:
            t, col = NOTES[nom]
            L.append(legende((o[0], y), rf"${nom}$ : " + t, col))
        else:
            L.append(legende((o[0], y), rf"${nom}$", "otNavy", extra=""))
    return tikz(L)


FIGURES["b4"] = b4(False)
FIGURES["b4_corrige"] = b4(True)


# b5 : génératrice 29 cm, rayon 20 cm
def b5(corrige):
    s = 0.055
    r, h = 20 * s, 21 * s
    if not corrige:
        L, K, H, R = cone_kh(0, r, h, hr="hauteur", kr="donnee")
        L += [milieu(K, R, r"$29$ cm", 1, 0.1, OR), txt(sous_ellipse(0, 0, r, 0.5), r"$20$ cm", "north", OR)]
        return tikz(L)
    return tikz(cone_et_triangle(20, 21, s, (r"$KH = 21$ cm", r"$20$ cm", r"$29$ cm"), "v", "repc", "donnee", 1.85))


FIGURES["b5"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ================================================================== quiz 3 : volumes, unités, repérage
def c1():
    s = 0.25
    L, py, v, O = pyr_carree(9, 10, s, (0, 0), fond=None)
    x = v(4.5, 0, 0)[0]
    L += [milieu(py.p("A"), py.p("B"), r"$9$ cm", -1, 0.1, OR),
          txt((x, -0.55), r"hauteur : $10$ cm", "north", OR),
          txt((x, -1.05), r"$\mathcal{B} = 9 \times 9 = 81$ cm²", "north", VE),
          txt((x, -1.6), r"$V = \dfrac{81 \times 10}{3} = 270$ cm³", "north", VE)]
    return tikz(L)


FIGURES["c1_corrige"] = c1()


def c2():
    s = 0.3
    r, h = 4 * s, 7.5 * s
    L, K, H, R = cone_kh(0, r, h, kh="hauteur", hr="hauteur", noms=False)
    L.append(txt(sous_ellipse(0, 0, r, 0.5), r"$4$ cm", "north", OR))
    L += hauteur_gauche(lerp(H, K, 0.55), -r - 0.25, r"$7{,}5$ cm")
    x = r + 0.45
    L += [txt((x, h * 0.62), r"$V = \dfrac{\pi \times 4^2 \times 7{,}5}{3}$", "west", VE),
          txt((x, h * 0.62 - 0.85), r"$V = 40\pi \approx 125{,}7$ cm³", "west", VE)]
    return tikz(L)


FIGURES["c2_corrige"] = c2()


def c3():
    L = []
    textes = [r"$4{,}5$ m³", r"$4\,500$ dm³", r"$4\,500$ L"]
    notes = [r"$\times 1\,000$", r"$1$ dm³ $= 1$ L"]
    for k, t in enumerate(textes):
        y = -1.25 * k
        st, col = ("boiteV", VE) if k == 2 else ("boite", "otInk")
        L += [rf"\draw[{st}] (0,{f(y - 0.38)}) rectangle (2.6,{f(y + 0.38)});", txt((1.3, y), t, "center", col)]
        if k < 2:
            L += [rf"\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (1.3,{f(y - 0.42)}) -- (1.3,{f(y - 0.83)});",
                  txt((1.5, y - 0.625), notes[k], "west", "otNavy")]
    return tikz(L)


FIGURES["c3_corrige"] = c3()


# c4 : pavé droit 4 × 2 × 3 d'origine R
SP = 0.75


def c4(corrige):
    v = Vue(SP)
    pv = pave(4, 2, 3, v, noms="RTUWXYZK")
    L = [fill2([pv.p(k) for k in fa], "otSky") for fa in pv.faces_visibles()]
    L += pv.dessin(fond=None)
    fl = r"solide,-{Stealth[length=2mm]}"
    L += [seg(v(4, 0, 0), v(5.1, 0, 0), fl), nd(v(5.1, 0, 0), "$x$", 0, 0.04),
          seg(v(0, 0, 3), v(0, 0, 4), fl), nd(v(0, 0, 4), "$z$", 90, 0.04),
          seg(v(0, 2, 0), v(0, 3.2, 0), r"cache,-{Stealth[length=2mm]}"), nd(v(0, 3.2, 0), "$y$", 90, 0.05)]
    tk = "otNavy,line width=.6pt"
    for i in range(1, 5):
        L += [seg(v(i, 0, 0), (v(i, 0, 0)[0], v(i, 0, 0)[1] - 0.07), tk), nd(v(i, 0, 0), rf"\otRegular\footnotesize {i}", 270, 0.1, "otMuted")]
    for k in range(1, 4):
        L += [seg(v(0, 0, k), (v(0, 0, k)[0] - 0.08, v(0, 0, k)[1]), tk), nd(v(0, 0, k), rf"\otRegular\footnotesize {k}", 180, 0.1, "otMuted")]
    for j in (1, 2):
        L += [pt(v(0, j, 0), "otNavy", 1.2), nd(v(0, j, 0), rf"\otRegular\footnotesize {j}", 135, 0.06, "otMuted")]
    L += [nd(v(0, 0, 0), "$R$", 225, 0.05), pt(v(4, 2, 3), VE if corrige else "otNavy", 2.0)]
    if corrige:
        flv = r"otGreenDark,line width=1.2pt,-{Stealth[length=1.8mm]}"
        L += [seg(v(0, 0, 0), v(4, 0, 0), flv), seg(v(4, 0, 0), v(4, 2, 0), flv), seg(v(4, 2, 0), v(4, 2, 3), flv),
              nd(v(4, 2, 3), r"$Z(4\ ;\ 2\ ;\ 3)$", 45, 0.06, VE)]
    else:
        L.append(nd(v(4, 2, 3), "$Z$", 45, 0.06))
    return tikz(L)


FIGURES["c4"] = c4(False)
FIGURES["c4_corrige"] = c4(True)


# c5 : le chapeau pointu (rayon 9, génératrice 41, hauteur 40)
def c5():
    s = 0.055
    L = cone_et_triangle(9, 40, s, (r"$KH = 40$ cm", r"$9$ cm", r"$41$ cm"), "v", "repc", "donnee", 2.15, noms=False)
    L.append(txt((1.6, -0.55), r"$V = \dfrac{\pi \times 9^2 \times 40}{3} = 1\,080\pi \approx 3\,392{,}9$ cm³", "north", VE))
    return tikz(L)


FIGURES["c5_corrige"] = c5()
