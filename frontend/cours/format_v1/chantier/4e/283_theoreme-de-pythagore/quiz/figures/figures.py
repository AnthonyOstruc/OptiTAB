# -*- coding: utf-8 -*-
r"""Figures du quiz « Théorème de Pythagore » (4e, notion 283).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes outils et conventions que le cours (../../figures/figures.py) : données en bleu marine, hypoténuse et
longueur trouvée en vert (corrigés seulement), pièges en orange. Triangles tracés à l'échelle (facteur U) ;
DONNEES garde les longueurs réelles, relues par verif_quiz.py. Figures d'énoncé et du contexte sans vert ;
largeur ≤ 7 cm.
"""
import importlib.util
import math
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig283_cours", _dir / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
f, P, pt, lab, lseg, figure = _c.f, _c.P, _c.pt, _c.lab, _c.lseg, _c.figure
angle_droit, triangle, rect_tri, rect_pts, tri_cotes, legende = (_c.angle_droit, _c.triangle, _c.rect_tri, _c.rect_pts,
                                                                 _c.tri_cotes, _c.legende)
V = _c.V   # texte vert

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt,text height=1.6ex,text depth=.3ex,font=\fontsize{9.5}{11}\selectfont},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # longueurs réelles des triangles dessinés, relues par verif_quiz.py


def legende(x, y, txt, coul="otNavy", anc="north"):
    """Légende dans la police des notes (et non la police sans empattement du cours)."""
    return [r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, anc, P((x, y)), txt)]


def notes(x, y, lignes, dy=.55):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def sol(x0, x1, y=0.0):
    return [r"\draw[otMuted,line width=.8pt] (%s,%s) -- (%s,%s);" % (f(x0), f(y), f(x1), f(y))]


def tour(h, x=0.0):
    return [r"\fill[otMuted!25] (%s,0) rectangle (%s,%s);" % (f(x - .22), f(x), f(h))]


# ================================================================== épreuve : la tyrolienne (en m)
DONNEES["TPA"] = {"TP": 9, "PA": 40, "TA": 41}
UT = .15


def tyro(vert=False, cotes=None, vtxt=()):
    s = sol(-.5, 40 * UT + .35) + tour(9 * UT)
    s += rect_tri(40, 9, UT, "PAT", cotes or {(0, 1): "40 m", (0, 2): "9 m"}, vert=vtxt,
                  droit_vert=vert, traits_verts=[(1, 2)] if vert else (), noms_ang=[250, 300, 90])
    return s


FIGURES["x_contexte"] = figure(tyro() + lseg((40 * UT, 0), (0, 9 * UT), "câble", -1, t=.45))
FIGURES["x1_corrige"] = figure(tyro(True) + lseg((40 * UT, 0), (0, 9 * UT), V % "câble", -1, t=.45)
                               + notes(-.5, -.55, [(r"angle droit en $P$ (tour verticale, sol horizontal)", "noteN"),
                                                   (r"hypoténuse : côté opposé à $P$, le câble $[TA]$", "noteV")]))
FIGURES["x2_corrige"] = figure(tyro(True, {}) + notes(-.5, -.55, [(r"hypoténuse $[TA]$, en face de l'angle droit", "noteN"),
                                                                    (r"$TA^2 = TP^2 + PA^2$", "noteV")]))
FIGURES["x3_corrige"] = figure(tyro(True, {(0, 1): "40 m", (0, 2): "9 m", (1, 2): "41 m"}, [(1, 2)])
                               + notes(-.5, -.55, [(r"$TA^2 = 81 + 1\,600 = 1\,681$", "noteN"),
                                                   (r"$TA = \sqrt{1\,681} = 41$ m", "noteV")]))

# x4 : câble de retenue TB = 12 m, PB = √63 (B de l'autre côté de la tour)
PB = math.sqrt(12 ** 2 - 9 ** 2)
DONNEES["TPB"] = {"TP": 9, "TB": 12, "PB": PB}
U4 = .27
s = sol(-PB * U4 - .4, .9) + [r"\fill[otMuted!25] (0,0) rectangle (.22,%s);" % f(9 * U4)]
s += rect_tri(-PB, 9, U4, "PBT", {(0, 2): "9 m", (1, 2): "12 m", (0, 1): r"$\sqrt{63} \approx 7{,}9$ m"}, vert=[(0, 1)],
              droit_vert=True, traits_verts=[(0, 1)], noms_ang=[300, 250, 90])
s += notes(-PB * U4 - .4, -.75, [(r"hypoténuse $[TB]$ : on soustrait", "noteN"),
                                 (r"$PB^2 = 144 - 81 = 63$", "noteV")])
FIGURES["x4_corrige"] = figure(s)

# x5 : contrôle de la verticalité (2,8 ; 4,5 ; 5,3 : rectangle en P)
DONNEES["MPN"] = {"PM": 2.8, "PN": 4.5, "MN": 5.3}
U5 = .62
s = sol(-.5, 4.5 * U5 + .5) + tour(3.3 * U5)
s += rect_tri(4.5, 2.8, U5, "PNM", {(0, 1): "4,5 m", (0, 2): "2,8 m", (1, 2): "5,3 m"}, droit_vert=True,
              noms_ang=[250, 300, 120])
s += notes(-.5, -.55, [(r"$MN^2 = 5{,}3^2 = 28{,}09$", "noteN"),
                       (r"$PM^2 + PN^2 = 7{,}84 + 20{,}25 = 28{,}09$", "noteN"),
                       (r"égalité : rectangle en $P$ (réciproque)", "noteV")])
FIGURES["x5_corrige"] = figure(s)

# x6 : second poteau (3,9 ; 8 ; 8,8 : pas rectangle, il faudrait 8,9)
DONNEES["CDE"] = {"CD": 3.9, "DE": 8, "CE": 8.8}
U6 = .55
C6, D6, E6 = tri_cotes(3.9, 8.8, 8, U6)
angD = math.degrees(math.acos((3.9 ** 2 + 8 ** 2 - 8.8 ** 2) / (2 * 3.9 * 8)))
DONNEES["angle_D"] = angD
s = sol(-.5, 8 * U6 + .5)
s += triangle([C6, D6, E6], "CDE", cotes={(0, 1): "3,9 m", (1, 2): "8 m", (0, 2): "8,8 m"}, noms_ang=[100, 225, 315])
s += [r"\draw[otOrange!85!black,line width=.75pt] (%s,0) arc (0:%s:.45);" % (f(.45), f(angD))]
s += lab((.32, .3), r"\textcolor{otOrange!85!black}{$\approx %d^{\circ}$}" % round(angD), 30, .25)
s += notes(-.5, -.55, [(r"$8{,}8^2 = 77{,}44$ et $3{,}9^2 + 8^2 = 79{,}21$", "noteN"),
                       (r"$77{,}44 \neq 79{,}21$ : pas rectangle (contraposée)", "noteO"),
                       (r"pour un angle droit : $CE = \sqrt{79{,}21} = 8{,}9$ m", "noteV")])
FIGURES["x6_corrige"] = figure(s)

# x7 : zone d'arrivée 35 m × 12 m, diagonale 37 m
DONNEES["zone"] = {"L": 35, "l": 12, "d": 37}
U7 = .16
W7, H7 = 35 * U7, 12 * U7
s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W7), f(H7)),
     r"\fill[otGreen!14] (0,0) -- (%s,0) -- (%s,%s) -- cycle;" % (f(W7), f(W7), f(H7)),
     r"\draw[geoTrait] (0,0) rectangle (%s,%s);" % (f(W7), f(H7)),
     r"\draw[geoReponse,line width=1.6pt] (0,0) -- (%s,%s);" % (f(W7), f(H7))]
s += angle_droit((0, 0), (W7, 0), (W7, H7), "otGreenDark")
s += lseg((0, 0), (W7, 0), "35 m", -1) + lseg((W7, 0), (W7, H7), "12 m", -1)
s += lseg((0, 0), (W7, H7), V % "37 m", 1, t=.42)
s += notes(-.1, -.6, [(r"$d^2 = 35^2 + 12^2 = 1\,225 + 144 = 1\,369$", "noteN"),
                      (r"$d = \sqrt{1\,369} = 37$ m", "noteV")])
FIGURES["x7_corrige"] = figure(s)

# x8 : seconde tyrolienne PC = 60 m
DONNEES["TPC"] = {"TP": 9, "PC": 60, "TC": math.sqrt(9 ** 2 + 60 ** 2)}
U8 = .1
s = sol(-.5, 60 * U8 + .35) + tour(9 * U8)
s += rect_tri(60, 9, U8, "PCT", {(0, 1): "60 m", (0, 2): "9 m", (1, 2): r"$\approx 60{,}7$ m"}, vert=[(1, 2)],
              droit_vert=True, traits_verts=[(1, 2)], noms_ang=[250, 300, 90])
s += notes(-.5, -.55, [(r"$TC^2 = 81 + 3\,600 = 3\,681$", "noteN"),
                       (r"$TC = \sqrt{3\,681} \approx 60{,}7$ m", "noteV"),
                       (r"un peu plus que $PC = 60$ m", "noteN")])
FIGURES["x8_corrige"] = figure(s)

# ================================================================== quiz 1 : triangle rectangle et théorème
# a1 : PQR rectangle en Q, angle droit en haut, côté [PQ] horizontal
A1 = dict(a=3.2, b=2.1, U=1.0, rot=180, origine=(3.2, 2.1))


def pqr(corr):
    return rect_tri(A1["a"], A1["b"], A1["U"], "QPR", droit_vert=corr, traits_verts=[(1, 2)] if corr else (),
                    rot=A1["rot"], origine=A1["origine"], noms_ang=[45, 180, 270])


FIGURES["a1"] = figure(pqr(False))
Q1, P1, R1 = rect_pts(A1["a"], A1["b"], A1["U"], A1["rot"], A1["origine"])
FIGURES["a1_corrige"] = figure(pqr(True) + lseg(P1, R1, V % "hypoténuse", -1, t=.5)
                               + notes(-.3, -.5, [(r"angle droit en $Q$", "noteN"),
                                                  (r"côté opposé à $Q$ : $[PR]$", "noteV")]))

# a2 : l'hypoténuse est le plus long côté
s = rect_tri(3.6, 1.6, 1.0, "ABC", traits_verts=[(1, 2)], droit_vert=True, noms_ang=[225, 315, 90])
s += lseg((3.6, 0), (0, 1.6), V % "hypoténuse : le plus long", -1, t=.5)
s += legende(1.8, -.3, "côté de l'angle droit")
s += notes(-.3, -.85, [(r"$BC^2 = AB^2 + AC^2$ : plus grand que $AB^2$", "noteN"),
                       (r"et que $AC^2$ ; donc $BC$ dépasse $AB$ et $AC$", "noteV")])
FIGURES["a2_corrige"] = figure(s)


# a3 : quatre triangles rectangles, hypoténuse en vert
def mini(noms, ox, oy, egal):
    s = rect_tri(2.0, 1.2, 1.0, noms, traits_verts=[(1, 2)], droit_vert=True, origine=(ox, oy), noms_ang=[225, 315, 90])
    s += [r"\node[lab,text=otGreenDark,anchor=north] at (%s,%s) {%s};" % (f(ox + 1.0), f(oy - .55), egal)]
    return s


s = mini("UVT", 0, 0, r"$TV^2 = TU^2 + UV^2$") + mini("TUV", 3.5, 0, r"$UV^2 = TU^2 + TV^2$")
s += mini("VTU", 0, -2.85, r"$TU^2 = TV^2 + UV^2$") + mini("ZXY", 3.5, -2.85, r"$XY^2 = XZ^2 + YZ^2$")
FIGURES["a3_corrige"] = figure(s)

# a4 : carrés de 25 et 144 cm² sur les côtés de l'angle droit (côtés 5 et 12)
DONNEES["carres"] = (25, 144, 169)
U4c = .17
A, B, C = (0, 0), (12 * U4c, 0), (0, 5 * U4c)
dx, dy = C[0] - B[0], C[1] - B[1]
D, E = (C[0] + dy, C[1] - dx), (B[0] + dy, B[1] - dx)
s = [r"\fill[otSky] (0,0) rectangle %s;" % P((B[0], -B[0])),
     r"\fill[otSky] (0,0) rectangle %s;" % P((-C[1], C[1])),
     r"\fill[otGreen!16] %s -- %s -- %s -- %s -- cycle;" % (P(B), P(C), P(D), P(E)),
     r"\draw[geoTrait] (0,0) rectangle %s;" % P((B[0], -B[0])),
     r"\draw[geoTrait] (0,0) rectangle %s;" % P((-C[1], C[1])),
     r"\draw[otGreenDark,line width=.9pt] %s -- %s -- %s -- %s -- cycle;" % (P(B), P(C), P(D), P(E)),
     r"\draw[geoTrait,line width=1.3pt] (0,0) -- %s -- %s -- cycle;" % (P(B), P(C))]
s += angle_droit(B, A, C, r=.16)
s += [r"\node[lab] at %s {$144$};" % P((B[0] / 2, -B[0] / 2)),
      r"\node[lab,font=\small] at %s {$25$};" % P((-C[1] / 2, C[1] / 2)),
      r"\node[lab,text=otGreenDark] at %s {$169$};" % P(((B[0] + D[0]) / 2, (B[1] + D[1]) / 2))]
s += notes(3.15, 1.9, [(r"aires en cm²", "noteN"), (r"$25 + 144 = 169$", "noteV"),
                      (r"côté : $\sqrt{169} = 13$ cm", "noteN")])
FIGURES["a4_corrige"] = figure(s)

# a5 : ABC rectangle en C
s = rect_tri(3.4, 2.0, 1.0, "CBA", traits_verts=[(1, 2)], droit_vert=True, noms_ang=[225, 315, 90])
s += lseg((3.4, 0), (0, 2.0), V % "hypoténuse", -1, t=.5)
s += notes(-.3, -.5, [(r"rectangle en $C$ : $AB^2 = AC^2 + BC^2$", "noteV"),
                      (r"rectangle en $A$ : l'hypoténuse serait $[BC]$", "noteO"),
                      (r"$6^2 + 8^2 = 36 + 64 = 100$ cm²", "noteV")])
FIGURES["a5_corrige"] = figure(s)

# ================================================================== quiz 2 : calculer une longueur
DONNEES["JKL"] = {"JK": 10, "KL": 24, "JL": 26}
s = rect_tri(24, 10, .2, "KLJ", {(0, 1): "24 cm", (0, 2): "10 cm", (1, 2): "26 cm"}, vert=[(1, 2)], droit_vert=True,
             traits_verts=[(1, 2)], noms_ang=[225, 315, 90])
s += notes(-.3, -.55, [(r"$JL^2 = 10^2 + 24^2 = 100 + 576 = 676$", "noteN"),
                       (r"$JL = \sqrt{676} = 26$ cm", "noteV")])
FIGURES["b1_corrige"] = figure(s)

DONNEES["NPQ"] = {"NP": 6, "PQ": 10, "NQ": 8}
s = rect_tri(8, 6, .3, "NQP", {(0, 1): "8 cm", (0, 2): "6 cm", (1, 2): "10 cm"}, vert=[(0, 1)], droit_vert=True,
             traits_verts=[(0, 1)], noms_ang=[225, 315, 90])
s += notes(-.3, -.55, [(r"hypoténuse $[PQ]$ : on soustrait", "noteN"),
                       (r"$NQ^2 = 100 - 36 = 64$, donc $NQ = 8$ cm", "noteV"),
                       (r"$\sqrt{136} \approx 11{,}7 > 10$ : impossible", "noteO")])
FIGURES["b2_corrige"] = figure(s)

DONNEES["ABD"] = {"AB": 33, "AD": 65, "BD": 56}
s = rect_tri(56, 33, .065, "BDA", {(0, 1): "56 mm", (0, 2): "33 mm", (1, 2): "65 mm"}, vert=[(0, 1)], droit_vert=True,
             traits_verts=[(0, 1)], noms_ang=[225, 315, 90])
s += notes(-.3, -.55, [(r"$BD^2 = 65^2 - 33^2 = 4\,225 - 1\,089$", "noteN"),
                       (r"$BD^2 = 3\,136$, donc $BD = 56$ mm", "noteV")])
FIGURES["b3_corrige"] = figure(s)

DONNEES["HUV"] = {"HU": 4, "HV": 6, "UV": math.sqrt(52)}
s = rect_tri(6, 4, .45, "HVU", {(0, 1): "6 cm", (0, 2): "4 cm", (1, 2): r"$\sqrt{52} \approx 7{,}2$ cm"}, vert=[(1, 2)],
             droit_vert=True, traits_verts=[(1, 2)], noms_ang=[225, 315, 90])
s += notes(-.3, -.55, [(r"$UV^2 = 16 + 36 = 52$", "noteN"),
                       (r"$UV = \sqrt{52} \approx 7{,}21$, soit $7{,}2$ cm", "noteV")])
FIGURES["b4_corrige"] = figure(s)

# b5 : côtés 2 et 7, hypoténuse √53, entre 7 et 8
s = rect_tri(7, 2, .45, "ABC", {(0, 1): "7 cm", (0, 2): "2 cm"}, droit_vert=True, traits_verts=[(1, 2)],
             noms_ang=[225, 315, 90])
s += lseg((7 * .45, 0), (0, 2 * .45), V % r"$\sqrt{53}$ cm", -1, t=.45, d=.24)
x0, k = .2, 3.0     # droite graduée : 7 en x0, 8 en x0 + k
y0 = -1.0
s += [r"\draw[otMuted,line width=.7pt] (%s,%s) -- (%s,%s);" % (f(x0 - .4), f(y0), f(x0 + k + .4), f(y0))]
for v, t in ((0, "7"), (.5, "7{,}5"), (1, "8")):
    s += [r"\draw[otNavy,line width=.7pt] (%s,%s) -- (%s,%s);" % (f(x0 + v * k), f(y0 - .1), f(x0 + v * k), f(y0 + .1)),
          r"\node[grad,anchor=north] at (%s,%s) {$%s$};" % (f(x0 + v * k), f(y0 - .14), t)]
xr = x0 + (math.sqrt(53) - 7) * k
s += [r"\fill[otGreenDark] (%s,%s) circle (2.2pt);" % (f(xr), f(y0)),
      r"\node[lab,text=otGreenDark,anchor=south] at (%s,%s) {$\sqrt{53} \approx 7{,}28$};" % (f(xr), f(y0 + .15))]
s += notes(-.3, -1.75, [(r"$2^2 + 7^2 = 53$ ; $49 < 53 < 64$", "noteN"),
                        (r"arrondi au dixième : $7{,}3$ cm", "noteV")])
DONNEES["b5"] = math.sqrt(53)
FIGURES["b5_corrige"] = figure(s)

# ================================================================== quiz 3 : rectangle ou non, situations
# c1 : quel énoncé citer
lignes = [("chercher un côté", "théorème de Pythagore", "otInk"),
          ("égalité vraie", "réciproque : rectangle", "otGreenDark"),
          ("égalité fausse", "contraposée : pas rectangle", "otOrange!85!black")]
s = []
for i, (g, d_, coul) in enumerate(lignes):
    y = -i * .62
    s += [r"\node[cel,anchor=west] at (.12,%s) {%s};" % (f(y - .31), g),
          r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (2.65,%s) -- (3.0,%s);" % (f(y - .31), f(y - .31)),
          r"\node[cel,anchor=west,text=%s] at (3.1,%s) {%s};" % (coul, f(y - .31), d_)]
s += [r"\draw[tabT,rounded corners=2pt] (0,0) rectangle (6.95,%s);" % f(-3 * .62)]
for i in (1, 2):
    s += [r"\draw[otRule,line width=.4pt] (0,%s) -- (6.95,%s);" % (f(-i * .62), f(-i * .62))]
s += notes(-.1, -2.15, [(r"une mesure sur le dessin n'est pas une preuve", "noteO")])
FIGURES["c1_corrige"] = figure(s)

# c2 : 1,1 ; 6 ; 6,1 — rectangle
DONNEES["c2"] = (1.1, 6, 6.1)
s = rect_tri(6, 1.1, .7, "ABC", {(0, 1): "6 cm", (0, 2): "1,1 cm", (1, 2): "6,1 cm"}, droit_vert=True,
             noms_ang=[225, 315, 90])
s += notes(-.3, -.55, [(r"$6{,}1^2 = 37{,}21$", "noteN"),
                       (r"$1{,}1^2 + 6^2 = 1{,}21 + 36 = 37{,}21$", "noteN"),
                       (r"égalité : rectangle en $A$ (réciproque)", "noteV")])
FIGURES["c2_corrige"] = figure(s)

# c3 : quatre triangles RSU
DONNEES["c3"] = [{"RS": 1.2, "SU": 3.5, "RU": 3.7}, {"RS": 4.8, "RU": 5.5, "SU": 7.3},
                 {"RU": 1.3, "SU": 8.4, "RS": 8.5}, {"RS": 6, "SU": 9, "RU": 11}]
s = rect_tri(3.5, 1.2, .6, "SUR", droit_vert=True, noms_ang=[225, 315, 90], origine=(0, 0))
s += legende(1.05, -.55, "rectangle en $S$", "otGreenDark")
s += rect_tri(5.5, 4.8, .3, "RUS", droit_vert=True, noms_ang=[225, 315, 90], origine=(3.9, 0))
s += legende(3.9 + .82, -.55, "rectangle en $R$", "otGreenDark")
s += rect_tri(8.4, 1.3, .33, "USR", droit_vert=True, noms_ang=[225, 315, 90], origine=(0, -3.4))
s += legende(1.39, -3.95, "rectangle en $U$", "otGreenDark")
R4, S4, U4p = tri_cotes(6, 11, 9, .28, origine=(3.9, -3.4))
s += triangle([R4, S4, U4p], "RSU", noms_ang=[90, 225, 315])
s += legende(3.9 + 1.26, -3.95, "pas rectangle", "otOrange!85!black")
FIGURES["c3_corrige"] = figure(s)

# c4 : cerf-volant, fil 85 m, 36 m au sol, hauteur 77 m
DONNEES["cerf"] = {"fil": 85, "sol": 36, "h": 77}
U9 = .042
Ee, Hh, Kk = (0, 0), (36 * U9, 0), (36 * U9, 77 * U9)
s = sol(-.4, 36 * U9 + .5)
s += [r"\fill[otGreen!12] %s -- %s -- %s -- cycle;" % (P(Ee), P(Hh), P(Kk)),
      r"\draw[geoTrait] %s -- %s;" % (P(Ee), P(Kk)),
      r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(Hh), P(Kk))]
s += angle_droit(Ee, Hh, Kk, "otGreenDark", r=.18)
kx, ky = Kk
s += [r"\filldraw[fill=otOrange!60,draw=otOrange!80!black,line width=.6pt] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;"
      % (f(kx), f(ky + .32), f(kx + .17), f(ky + .06), f(kx), f(ky - .02), f(kx - .17), f(ky + .06))]
s += pt(Ee, "E", 225) + pt(Hh, "H", 315) + pt(Kk, "K", 180, d=.25)
s += lseg(Ee, Hh, "36 m", -1) + lseg(Ee, Kk, "85 m", 1, t=.5) + lseg(Hh, Kk, V % "77 m", -1, t=.45)
s += notes(2.6, 3.0, [(r"le fil $[EK]$ est l'hypoténuse", "noteN"),
                      (r"$h^2 = 85^2 - 36^2$", "noteN"),
                      (r"$h^2 = 7\,225 - 1\,296 = 5\,929$", "noteN"),
                      (r"$h = \sqrt{5\,929} = 77$ m", "noteV")], dy=.6)
FIGURES["c4_corrige"] = figure(s)

# c5 : où trouver un angle droit
q = .22
s = [r"\draw[grille] (0,0) grid[step=%s] (%s,%s);" % (f(q), f(6 * q), f(8 * q)),
     r"\draw[geoTrait] (0,0) -- (%s,0) -- (%s,%s);" % (f(6 * q), f(6 * q), f(8 * q)),
     r"\draw[geoReponse,line width=1.4pt] (0,0) -- (%s,%s);" % (f(6 * q), f(8 * q))]
s += angle_droit((0, 0), (6 * q, 0), (6 * q, 8 * q), "otGreenDark", r=.16)
s += [r"\node[lab,font=\small,anchor=north] at (%s,-.08) {$6$};" % f(3 * q),
      r"\node[lab,font=\small,anchor=west] at (%s,%s) {$8$};" % (f(6 * q + .08), f(4 * q))]
s += legende(3 * q, -.45, r"diagonale $10$", "otGreenDark")
# losange
o = (3.3, .85)
Al, Bl, Cl, Dl = (o[0] - .9, o[1]), (o[0], o[1] - .7), (o[0] + .9, o[1]), (o[0], o[1] + .7)
s += [r"\fill[otSky] %s -- %s -- %s -- %s -- cycle;" % (P(Al), P(Bl), P(Cl), P(Dl)),
      r"\draw[geoTrait] %s -- %s -- %s -- %s -- cycle;" % (P(Al), P(Bl), P(Cl), P(Dl)),
      r"\draw[otNavy,line width=.6pt] %s -- %s %s -- %s;" % (P(Al), P(Cl), P(Bl), P(Dl))]
s += angle_droit(Cl, o, Dl, "otGreenDark", r=.15)
s += legende(o[0], -.45, "losange")
# triangle isocèle
ox = 5.0
Ai, Bi, Ci, Hi = (ox, 0), (ox + 1.8, 0), (ox + .9, 1.5), (ox + .9, 0)
s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(Ai), P(Bi), P(Ci)),
      r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(Ai), P(Bi), P(Ci)),
      r"\draw[geoReponse,line width=1.1pt] %s -- %s;" % (P(Ci), P(Hi))]
s += [r"\coordinate (i1) at %s; \coordinate (i2) at %s; \coordinate (i3) at %s; \coordinate (i4) at %s;"
      % (P(Ai), P(Hi), P(Hi), P(Bi)), r"\codage{i1}{i2}", r"\codage{i3}{i4}"]
s += angle_droit(Bi, Hi, Ci, "otGreenDark", r=.15)
s += legende(ox + .9, -.45, "triangle isocèle")
# échelle contre un mur
oy = -3.0
s += [r"\fill[otMuted!25] (0,%s) rectangle (.25,%s);" % (f(oy), f(oy + 1.9)),
      r"\draw[otMuted,line width=.8pt] (.25,%s) -- (.25,%s);" % (f(oy), f(oy + 1.9))] + sol(0, 2.4, oy)
s += [r"\draw[geoReponse,line width=2pt] (1.45,%s) -- (.25,%s);" % (f(oy), f(oy + 1.65))]
s += angle_droit((1.45, oy), (.25, oy), (.25, oy + 1.65), "otGreenDark", r=.16)
s += [r"\node[lab,text=otGreenDark,anchor=west] at (1.0,%s) {échelle = hypoténuse};" % f(oy + 1.15)]
s += notes(-.1, oy - .45, [(r"terrain $30$ m $\times$ $40$ m : diagonale", "noteN"),
                           (r"$\sqrt{900 + 1\,600} = \sqrt{2\,500} = 50$ m, pas $70$ m", "noteV")])
FIGURES["c5_corrige"] = figure(s)
