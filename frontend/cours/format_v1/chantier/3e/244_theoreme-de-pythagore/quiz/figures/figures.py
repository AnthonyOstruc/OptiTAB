# -*- coding: utf-8 -*-
r"""Figures du quiz « Théorème de Pythagore » (3e, notion 244).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : données en bleu marine, longueurs trouvées, hypoténuses
et conclusions en vert (corrigés), constructions d'aide et pièges en orange. Triangles dessinés à l'échelle
(DONNEES), étiquettes des côtés placées à l'extérieur, jamais sur un trait ; arêtes cachées des pavés en pointillés.
Petit texte sans empattement réservé aux graduations des repères.
Figures d'énoncé (sans vert, sans réponse) : a3 (carrés de 11 et 25 cm²), c3 (repère), c4 (pavé droit),
x_terrain (contexte de l'épreuve).
Largeur ≤ 6,5 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig244_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, P, pt, lab, lseg, angle_droit, triangle, rect_tri = (_cours.f, _cours.P, _cours.pt, _cours.lab, _cours.lseg,
                                                        _cours.angle_droit, _cours.triangle, _cours.rect_tri)
PETIT, ORANGE = _cours.PETIT, _cours.ORANGE

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cacheV/.style={otGreenDark,line width=1.3pt,dash pattern=on 4pt off 2.5pt},
}
"""

VERT = r"\textcolor{otGreenDark}{%s}"
FIGURES = {}
DONNEES = {   # longueurs dessinées, relues par verif_quiz.py
    "a3": (11, 25), "a4": (5, 2), "a5": (8.8, 6.6, 11), "b1": (20, 21), "b2": (12, 37), "b3": (7, 12),
    "b4": (3.9, 8), "b5": (13, 84), "c1": (11, 60, 61), "c2": (7, 8, 11), "c3": ((-2, 1), (1, 7)), "c4": (3, 2, 6),
    "c5": (1.6, 6.3), "terrain": {"AB": 28, "BC": 45, "CD": 35, "DA": 39}, "fontaine": (40, 19),
    "coffre": (0.9, 0.8, 1.2),
}


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out += [x for x in c if x]
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    s, yy = [], y
    for t, st in lignes:
        s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(yy), t))
        yy -= (.8 if r"\dfrac" in t or r"\sqrt" in t else dy)
    return s


def tri(a, b, U, noms, cotes, vert=(), traits=(), droit_vert=False, remplir="otSky", noms_ang=None):
    """Triangle rectangle en noms[0] : côté a horizontal (vers noms[1]), côté b vertical (vers noms[2]).
    cotes : {(0, 1): texte, (0, 2): texte, (1, 2): texte}."""
    return rect_tri(a, b, U, noms, cotes=cotes, vert=vert, droit_vert=droit_vert, traits_verts=traits,
                    remplir=remplir, noms_ang=noms_ang)


# ================================================================ quiz 1 : le théorème
FIGURES["a1_corrige"] = tz(
    tri(2.6, 1.8, 1, "LKM", {}, traits=[(1, 2)], noms_ang=[225, 315, 90]),
    r"\node[lab,text=otGreenDark,anchor=south west] at (1.42,1.02) {hypoténuse};",
    notes(0, -.62, [(r"angle droit en $L$ ; $[KM]$ ne passe pas par $L$", "noteG"),
                    (r"$KM^2 = KL^2 + LM^2$", "noteV")]),
)

FIGURES["a2_corrige"] = tz(
    tri(3.0, 1.6, 1, "ABC", {(0, 1): "$a$", (0, 2): "$b$", (1, 2): "$c$"}, vert={(1, 2)}, traits=[(1, 2)],
        noms_ang=[225, 315, 90]),
    notes(0, -.65, [(r"$c^2 = a^2 + b^2$ : $c^2$ dépasse $a^2$ et $b^2$", "noteG"),
                   (r"l'hypoténuse $c$ est le plus long côté", "noteV")]),
)


def carres(corrige):
    """Carrés construits sur les côtés d'un triangle rectangle : aires 25 (horizontal) et 11 (vertical)."""
    U = .47
    a, b = 5 * U, math.sqrt(11) * U
    A, B, C = (0, 0), (a, 0), (0, b)
    dx, dy = C[0] - B[0], C[1] - B[1]
    D, E = (C[0] + dy, C[1] - dx), (B[0] + dy, B[1] - dx)
    fond_h = "otGreen!14" if corrige else "otSky!55"
    s = [r"\fill[otSky!55] (0,0) rectangle %s;" % P((a, -a)),
         r"\fill[otSky!55] (0,0) rectangle %s;" % P((-b, b)),
         r"\fill[%s] %s -- %s -- %s -- %s -- cycle;" % (fond_h, P(B), P(C), P(D), P(E)),
         r"\draw[geoTrait] (0,0) rectangle %s;" % P((a, -a)),
         r"\draw[geoTrait] (0,0) rectangle %s;" % P((-b, b)),
         r"\draw[%s] %s -- %s -- %s -- %s -- cycle;" % ("otGreenDark,line width=.9pt" if corrige else "geoTrait",
                                                        P(B), P(C), P(D), P(E)),
         r"\fill[white] (0,0) -- %s -- %s -- cycle;" % (P(B), P(C)),
         r"\draw[geoTrait,line width=1.3pt] (0,0) -- %s -- %s -- cycle;" % (P(B), P(C))]
    s += angle_droit(B, A, C)
    s += [r"\node[lab] at %s {$25$ cm²};" % P((a / 2, -a / 2)),
          r"\node[lab] at %s {$11$ cm²};" % P((-b / 2, b / 2))]
    centre = ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    if corrige:
        s += [r"\node[lab,text=otGreenDark] at %s {$36$ cm²};" % P(centre)]
        s += lseg(B, C, VERT % "$6$ cm", -1, d=.12)
        s += notes(-b, -a - .25, [(r"$11 + 25 = 36$ cm²", "noteG"), (r"hypoténuse : $\sqrt{36} = 6$ cm", "noteV")])
    else:
        s += [r"\node[lab] at %s {aire ?};" % P(centre)]
    return tz(s)


FIGURES["a3_enonce"] = carres(False)
FIGURES["a3_corrige"] = carres(True)


def preuve():
    """Carré de côté 7 = 5 + 2, quatre triangles rectangles de côtés 5 et 2, carré central de côté c."""
    U = .5
    a, b = 5 * U, 2 * U
    L = a + b
    P1, P2, P3, P4 = (a, 0), (L, a), (b, L), (0, b)
    s = [r"\fill[otGreen!14] %s -- %s -- %s -- %s -- cycle;" % (P(P1), P(P2), P(P3), P(P4))]
    for o, p, q in [((0, 0), P1, P4), ((L, 0), P2, P1), ((L, L), P3, P2), ((0, L), P4, P3)]:
        s.append(r"\fill[otSky!70] %s -- %s -- %s -- cycle;" % (P(o), P(p), P(q)))
    s += [r"\draw[geoTrait] (0,0) rectangle %s;" % P((L, L)),
          r"\draw[otGreenDark,line width=1pt] %s -- %s -- %s -- %s -- cycle;" % (P(P1), P(P2), P(P3), P(P4))]
    s += [r"\node[lab,anchor=north] at %s {$5$};" % P((a / 2, -.1)),
          r"\node[lab,anchor=north] at %s {$2$};" % P((a + b / 2, -.1)),
          r"\node[lab,anchor=west] at %s {$5$};" % P((L + .1, a / 2)),
          r"\node[lab,anchor=west] at %s {$2$};" % P((L + .1, a + b / 2)),
          r"\node[lab,anchor=south] at %s {$5$};" % P((L - a / 2, L + .1)),
          r"\node[lab,anchor=south] at %s {$2$};" % P((b / 2, L + .1)),
          r"\node[lab,anchor=east] at %s {$5$};" % P((-.1, L - a / 2)),
          r"\node[lab,anchor=east] at %s {$2$};" % P((-.1, b / 2))]
    s += [r"\node[lab,text=otGreenDark] at %s {$c^2 = 29$};" % P((L / 2, L / 2))]
    s += notes(L + .55, L - .05, [(r"grand carré :", "noteG"), (r"$7^2 = 49$ cm²", "noteN"),
                                  (r"4 triangles :", "noteG"), (r"$4 \times 5 = 20$ cm²", "noteN"),
                                  (r"carré central :", "noteG"), (r"$49 - 20 = 29$", "noteV")], dy=.46)
    return tz(s)


FIGURES["a4_corrige"] = preuve()

FIGURES["a5_corrige"] = tz(
    tri(8.8, 6.6, .3, "VWU", {(1, 2): "$11$ cm"}, vert={(1, 2)}, traits=[(1, 2)], noms_ang=[225, 315, 90]),
    notes(3.2, 2.05, [(r"en face de $V$ :", "noteG"), (r"l'hypoténuse $[UW]$", "noteV"),
                      (r"$UV^2 + VW^2 = 121$", "noteV"), (r"$UV + VW > 11$", "noteO"), (r"$VW < 11$", "noteO")], dy=.42),
)

# ================================================================ quiz 2 : calculer une longueur


def calc(a, b, U, noms, cotes, vert, lignes, x_notes=None, y_notes=None, traits=(), noms_ang=(225, 315, 90)):
    s = tri(a, b, U, noms, cotes, vert=vert, traits=traits, noms_ang=list(noms_ang))
    if x_notes is None:
        s += notes(0, -.78, lignes)
    else:
        s += notes(x_notes, y_notes, lignes)
    return tz(s)


FIGURES["b1_corrige"] = calc(21, 20, .11, "HIG", {(0, 1): "$21$ cm", (0, 2): "$20$ cm", (1, 2): "$29$ cm"}, {(1, 2)},
                             [(r"$GI^2 = 20^2 + 21^2 = 400 + 441 = 841$", "noteN"),
                              (r"$GI = \sqrt{841} = 29$ cm", "noteV")], traits=[(1, 2)])
FIGURES["b2_corrige"] = calc(35, 12, .1, "OPN", {(0, 1): "$35$ cm", (0, 2): "$12$ cm", (1, 2): "$37$ cm"}, {(0, 1)},
                             [(r"$OP^2 = 37^2 - 12^2 = 1\,369 - 144 = 1\,225$", "noteN"),
                              (r"$OP = \sqrt{1\,225} = 35$ cm", "noteV")], traits=[(0, 1)])
FIGURES["b3_corrige"] = calc(math.sqrt(95), 7, .3, "KLJ",
                             {(0, 1): r"$\sqrt{95} \approx 9{,}7$ cm", (0, 2): "$7$ cm", (1, 2): "$12$ cm"}, {(0, 1)},
                             [(r"$KL^2 = 12^2 - 7^2 = 144 - 49 = 95$", "noteN"),
                              (r"$KL = \sqrt{95} \approx 9{,}7$ cm", "noteV")], traits=[(0, 1)])
FIGURES["b4_corrige"] = calc(8, 3.9, .36, "SUT", {(0, 1): "$8$ cm", (0, 2): "$3{,}9$ cm", (1, 2): "$8{,}9$ cm"}, {(1, 2)},
                             [(r"$TU^2 = 15{,}21 + 64 = 79{,}21$", "noteN"),
                              (r"$TU = \sqrt{79{,}21} = 8{,}9$ cm", "noteV"),
                              (r"contrôle : $8{,}9 > 8$", "noteG")], traits=[(1, 2)])
FIGURES["b5_corrige"] = calc(84, 13, .058, "YZX", {(0, 1): "$84$ cm", (0, 2): "$13$ cm", (1, 2): "$85$ cm"}, {(1, 2)},
                             [(r"$XZ^2 = 169 + 7\,056 = 7\,225$", "noteN"),
                              (r"$XZ = \sqrt{7\,225} = 85$ cm", "noteV"),
                              (r"et non $13 + 84 = 97$", "noteO")], traits=[(1, 2)])

# ================================================================ quiz 3 : réciproque et situations
FIGURES["c1_corrige"] = calc(60, 11, .08, "QRP", {(0, 1): "$60$ cm", (0, 2): "$11$ cm", (1, 2): "$61$ cm"}, (),
                             [(r"plus grand côté $[PR]$ : $PR^2 = 61^2 = 3\,721$", "noteN"),
                              (r"$PQ^2 + QR^2 = 121 + 3\,600 = 3\,721$", "noteN"),
                              (r"égalité : rectangle en $Q$, en face de $[PR]$", "noteV")])
FIGURES["c1_corrige"] = FIGURES["c1_corrige"].replace(r"\draw[otNavy,line width=.6pt]", r"\draw[otGreenDark,line width=.8pt]", 1)


def presque():
    """Triangle de côtés 7, 8, 11 à l'échelle : base 11, angle du haut d'environ 94°."""
    U = .42
    x = (49 - 64 + 121) / 22
    y = math.sqrt(49 - x * x)
    A, B, C = (0, 0), (11 * U, 0), (x * U, y * U)
    s = triangle([A, B, C], ["", "", ""], None, cotes={(0, 1): "$11$ cm", (0, 2): "$7$ cm", (1, 2): "$8$ cm"},
                 noms_ang=[225, 315, 90])
    a1 = math.degrees(math.atan2(A[1] - C[1], A[0] - C[0])) % 360
    a2 = math.degrees(math.atan2(B[1] - C[1], B[0] - C[0])) % 360
    s += [r"\draw[otOrange!85!black,line width=.7pt] %s arc[start angle=%s,end angle=%s,radius=.35];"
          % (P((C[0] + .35 * math.cos(math.radians(a1)), C[1] + .35 * math.sin(math.radians(a1)))), f(a1), f(a2))]
    s += notes(0, -.75, [(r"$11^2 = 121$ ; $7^2 + 8^2 = 49 + 64 = 113$", "noteN"),
                        (r"$121 \neq 113$ : pas rectangle", "noteV"),
                        (r"l'angle du haut mesure environ $94^\circ$", "noteO")])
    return tz(s)


FIGURES["c2_corrige"] = presque()


def repere(corrige):
    U = .56
    s = [r"\begin{scope}[x=%scm,y=%scm]" % (f(U), f(U)),
         r"\draw[grille,step=1] (-2.5,-.5) grid (2.5,8.5);",
         r"\draw[axe] (-2.7,0) -- (2.8,0);", r"\draw[axe] (0,-.6) -- (0,8.8);"]
    for k in (-2, -1, 1, 2):
        s.append(r"\draw[otMuted,line width=.5pt] (%d,-.12) -- (%d,.12);" % (k, k))
    for k in range(1, 9):
        s.append(r"\draw[otMuted,line width=.5pt] (-.12,%d) -- (.12,%d);" % (k, k))
    s += [r"\node[font=%s,text=otMuted,anchor=north] at (-2,-.15) {$-2$};" % PETIT,
          r"\node[font=%s,text=otMuted,anchor=north] at (1,-.15) {$1$};" % PETIT,
          r"\node[font=%s,text=otMuted,anchor=north east] at (-.1,-.1) {$0$};" % PETIT,
          r"\node[font=%s,text=otMuted,anchor=east,fill=white,inner sep=1pt] at (-.18,7) {$7$};" % PETIT]
    if corrige:
        s += [r"\fill[otGreen!14] (-2,1) -- (1,1) -- (1,7) -- cycle;",
              r"\draw[aide] (-2,1) -- (1,1) -- (1,7);",
              r"\draw[otOrange!90!black,line width=.6pt] (.55,1) -- (.55,1.45) -- (1,1.45);",
              r"\draw[geoReponse,line width=1.4pt] (-2,1) -- (1,7);",
              r"\node[lab,text=otOrange!80!black,anchor=north] at (-.5,.85) {$3$};",
              r"\node[lab,text=otOrange!80!black,anchor=west] at (1.2,4) {$6$};"]
    s.append(r"\end{scope}")
    s += pt((-2 * U, U), "A", 180) + pt((U, 7 * U), "B", 0)
    if corrige:
        s += pt((U, U), "C", 315, coul=ORANGE)
        s += notes(2.0, 3.6, [(r"$AC = 1 - (-2) = 3$", "noteN"), (r"$CB = 7 - 1 = 6$", "noteN"),
                              (r"$AB^2 = 9 + 36 = 45$", "noteN"), (r"$AB = \sqrt{45} \approx 6{,}7$", "noteV")])
    return tz(s)


FIGURES["c3_enonce"] = repere(False)
FIGURES["c3_corrige"] = repere(True)


def pave(lx, ly, lz, U, noms, etiq, corrige, lignes=(), x_notes=None, diag_nom=False):
    """Pavé droit en perspective cavalière (fuyantes à 35°, coefficient 0,5).
    noms = (bas avant gauche, bas avant droit, bas arrière droit, bas arrière gauche, puis les quatre du haut)."""
    k = .5
    dx, dy = ly * U * k * math.cos(math.radians(35)), ly * U * k * math.sin(math.radians(35))
    a, b, c, d = (0, 0), (lx * U, 0), (lx * U + dx, dy), (dx, dy)
    h = lz * U
    e, f_, g, hh = [(x, y + h) for x, y in (a, b, c, d)]
    s = [r"\fill[otSky!60] %s -- %s -- %s -- %s -- cycle;" % (P(a), P(b), P(f_), P(e)),
         r"\fill[otSky!35] %s -- %s -- %s -- %s -- cycle;" % (P(b), P(c), P(g), P(f_))]
    s += [r"\draw[cache] %s -- %s -- %s %s -- %s;" % (P(a), P(d), P(c), P(d), P(hh))]
    if corrige:
        s += [r"\fill[otGreen!20] %s -- %s -- %s -- cycle;" % (P(a), P(c), P(g)),
              r"\draw[cacheV,line width=1pt] %s -- %s;" % (P(a), P(c)),
              r"\draw[cacheV] %s -- %s;" % (P(a), P(g))]
        s += angle_droit(a, c, g, "otGreenDark", r=.16)
    elif diag_nom:
        s += [r"\draw[otNavy,line width=1pt,dash pattern=on 4pt off 2.5pt] %s -- %s;" % (P(a), P(g))]
    s += [r"\draw[geoTrait] %s -- %s -- %s -- %s -- cycle %s -- %s -- %s -- %s -- %s %s -- %s;"
          % (P(a), P(b), P(f_), P(e), P(b), P(c), P(g), P(f_), P(e), P(e), P(hh)),
          r"\draw[geoTrait] %s -- %s;" % (P(hh), P(g))]
    s += lab(((a[0] + b[0]) / 2, 0), etiq[0], 270, d=.16)
    s += lab(((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), etiq[1], 330, d=.22)
    s += lab((c[0], (c[1] + g[1]) / 2), etiq[2], 0, d=.16)
    if noms:
        for p_, n, ang in zip((a, b, c, d, e, f_, g, hh), noms, (225, 250, 0, 45, 180, 225, 30, 107)):
            s += pt(p_, n, ang, d=.15)
    if lignes:
        s += notes(x_notes, h + dy, lignes)
    return tz(s)


FIGURES["c4_enonce"] = pave(3, 2, 6, .55, "ABCDEFGH", ("$3$ cm", "$2$ cm", "$6$ cm"), False, diag_nom=True)
FIGURES["c4_corrige"] = pave(3, 2, 6, .55, "ABCDEFGH", ("$3$ cm", "$2$ cm", "$6$ cm"), True,
                             [(r"fond : $AC^2 = 13$", "noteN"), (r"$ACG$ rectangle en $C$", "noteG"),
                              (r"$AG^2 = 13 + 36 = 49$", "noteN"), (r"$AG = 7$ cm", "noteV")], x_notes=3.05)


def randonnee():
    U = .48
    O, T, N = (0, 0), (1.6 * U, 0), (1.6 * U, 6.3 * U)
    s = [r"\fill[otGreen!12] %s -- %s -- %s -- cycle;" % (P(O), P(T), P(N)),
         r"\draw[geoTrait,-{Stealth[length=2.2mm]}] %s -- %s;" % (P(O), P(T)),
         r"\draw[geoTrait,-{Stealth[length=2.2mm]}] %s -- %s;" % (P(T), P(N)),
         r"\draw[geoReponse,line width=1.4pt] %s -- %s;" % (P(O), P(N))]
    s += angle_droit(O, T, N, r=.2)
    s += lab(((O[0] + T[0]) / 2, 0), "$1{,}6$ km", 270, d=.16)
    s += lab((T[0], N[1] / 2), "$6{,}3$ km", 0, d=.16)
    s += lseg(O, N, VERT % "$6{,}5$ km", 1, d=.14)
    s += pt(O, "", 0) + [r"\node[lab,anchor=east] at %s {départ};" % P((-.14, .02))]
    s += pt(N, "", 0) + [r"\node[lab,anchor=south] at %s {arrivée};" % P((N[0], N[1] + .12))]
    s += [r"\draw[otMuted,line width=.7pt,-{Stealth[length=1.8mm]}] (-.9,2.2) -- (-.9,2.8);",
          r"\node[lab,text=otMuted,anchor=south] at (-.9,2.85) {N};"]
    s += notes(2.2, 2.75, [(r"est et nord : angle droit", "noteG"), (r"$d^2 = 2{,}56 + 39{,}69$", "noteN"),
                            (r"$d^2 = 42{,}25$", "noteN"), (r"$d = 6{,}5$ km", "noteV"),
                            (r"parcouru : $7{,}9$ km", "noteO")], dy=.48)
    return tz(s)


FIGURES["c5_corrige"] = randonnee()

# ================================================================ épreuve : le terrain
UT = .12


def _terrain_points():
    A, B, C = (0, 28), (0, 0), (45, 0)
    d = math.dist(A, C)
    a = (39 ** 2 - 35 ** 2 + d * d) / (2 * d)
    h = math.sqrt(39 ** 2 - a * a)
    ux, uy = (C[0] - A[0]) / d, (C[1] - A[1]) / d
    D = (A[0] + a * ux - h * uy, A[1] + a * uy + h * ux)
    return {k: (v[0] * UT, v[1] * UT) for k, v in zip("ABCD", (A, B, C, D))}


TP = _terrain_points()


def terrain(remplir="otSky!60", cotes=True, allee="geoTrait,dash pattern=on 4pt off 2.5pt", noms=True, extra=(),
            abc=None, acd=None):
    A, B, C, D = (TP[k] for k in "ABCD")
    s = [r"\fill[%s] %s -- %s -- %s -- %s -- cycle;" % (remplir, P(A), P(B), P(C), P(D))]
    if abc:
        s.append(r"\fill[%s] %s -- %s -- %s -- cycle;" % (abc, P(A), P(B), P(C)))
    if acd:
        s.append(r"\fill[%s] %s -- %s -- %s -- cycle;" % (acd, P(A), P(C), P(D)))
    s += [r"\draw[geoTrait] %s -- %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C), P(D))]
    if allee:
        s.append(r"\draw[%s] %s -- %s;" % (allee, P(A), P(C)))
    s += angle_droit(A, B, C)
    if cotes:
        s += lab((0, A[1] / 2), "$28$ m", 180, d=.14)
        s += lab((C[0] / 2, 0), "$45$ m", 270, d=.14)
        s += lseg(C, D, "$35$ m", -1)
        s += lseg(D, A, "$39$ m", -1)
    s += list(extra)
    if noms:
        s += pt(A, "A", 180) + pt(B, "B", 225) + pt(C, "C", 315) + pt(D, "D", 60)
    return s


FIGURES["x_terrain"] = tz(terrain())

FIGURES["x1_corrige"] = tz(
    terrain(cotes=False, allee="geoReponse,line width=1.6pt", abc="otGreen!14"),
    r"\node[lab,text=otGreenDark,anchor=north east] at %s {hypoténuse};" % P((2.55, 1.6)),
    notes(0, -.65, [(r"angle droit en $B$ : en face, $[AC]$", "noteV")]),
)

FIGURES["x2_corrige"] = tz(
    terrain(cotes=False, abc="otGreen!14", acd="otOrange!10"),
    r"\node[lab,text=otOrange!85!black] at %s {?};" % P((TP["D"][0] - .32, TP["D"][1] - .42)),
    notes(0, -.65, [(r"$ABC$ rectangle en $B$ : le théorème s'applique", "noteV"),
                    (r"$ACD$ : aucun angle droit donné", "noteO")]),
)

FIGURES["x3_corrige"] = tz(
    terrain(remplir="white", cotes=False, allee="geoReponse,line width=1.6pt", abc="otGreen!14"),
    lab((0, TP["A"][1] / 2), "$28$ m", 180, d=.14), lab((TP["C"][0] / 2, 0), "$45$ m", 270, d=.14),
    lseg(TP["A"], TP["C"], VERT % "$53$ m", -1),
    notes(0, -.7, [(r"$AC^2 = 28^2 + 45^2 = 784 + 2\,025 = 2\,809$", "noteN"),
                   (r"$AC = \sqrt{2\,809} = 53$ m", "noteV")]),
)

FIGURES["x4_corrige"] = tz(
    terrain(remplir="white", cotes=False, allee="geoTrait", acd="otSky!60"),
    lseg(TP["A"], TP["C"], "$53$ m", -1), lseg(TP["C"], TP["D"], "$35$ m", -1), lseg(TP["D"], TP["A"], "$39$ m", -1),
    notes(0, -.65, [(r"plus grand côté : $[AC]$ ; $AC^2 = 2\,809$", "noteN"),
                    (r"$AD^2 + CD^2 = 1\,521 + 1\,225 = 2\,746$", "noteN"),
                    (r"$2\,809 \neq 2\,746$ : $ACD$ pas rectangle", "noteV")]),
)


def fontaine():
    """Repère d'origine B : A(0 ; 28), F(40 ; 19) ; K(0 ; 19) sur [AB] donne le triangle AKF rectangle en K."""
    A, F, K = TP["A"], (40 * UT, 19 * UT), (0, 19 * UT)
    s = terrain(remplir="otSky!35", cotes=False, allee=None, noms=False)
    s += [r"\draw[axe] (0,0) -- (5.85,0);", r"\draw[axe] (0,0) -- (0,4.7);",
          r"\fill[otGreen!16] %s -- %s -- %s -- cycle;" % (P(A), P(K), P(F)),
          r"\draw[otOrange!90!black,line width=1.3pt] %s -- %s;" % (P(A), P(K)),
          r"\draw[aide] %s -- %s;" % (P(K), P(F)),
          r"\draw[geoReponse,line width=1.4pt] %s -- %s;" % (P(A), P(F))]
    s += angle_droit(A, K, F, ORANGE, r=.16)
    s += [r"\node[lab,text=otOrange!80!black,anchor=east] at %s {$9$};" % P((-.12, (A[1] + K[1]) / 2)),
          r"\node[lab,text=otOrange!80!black,anchor=north] at %s {$40$};" % P((F[0] / 2, K[1] - .1))]
    s += pt((0, 0), "B", 225) + pt(A, "A", 180) + pt(K, "K", 180, coul=ORANGE) + pt(F, "", 0)
    s += [r"\node[lab,anchor=north east] at %s {$F(40\ ;\ 19)$};" % P((F[0] - .08, F[1] - .1))]
    s += notes(0, -.45, [(r"$K(0\ ;\ 19)$ : $AK = 28 - 19 = 9$ et $KF = 40$", "noteG"),
                         (r"$AF^2 = 9^2 + 40^2 = 81 + 1\,600 = 1\,681$", "noteN"),
                         (r"$AF = \sqrt{1\,681} = 41$ m", "noteV")])
    return tz(s)


FIGURES["x5_corrige"] = fontaine()


def angle_d():
    A, C, D = TP["A"], TP["C"], TP["D"]
    a1 = math.degrees(math.atan2(C[1] - D[1], C[0] - D[0]))
    a2 = math.degrees(math.atan2(A[1] - D[1], A[0] - D[0]))
    s = terrain(remplir="white", cotes=False, allee="geoTrait", acd="otSky!60")
    s += [r"\draw[otOrange!85!black,line width=.8pt] %s arc[start angle=%s,end angle=%s,radius=.42];"
          % (P((D[0] + .42 * math.cos(math.radians(a2)), D[1] + .42 * math.sin(math.radians(a2)))), f(a2), f(a1))]
    s += [r"\node[lab,text=otOrange!85!black,anchor=north east] at %s {environ $91^\circ$};" % P((D[0] - .12, D[1] - .62))]
    s += notes(0, -.65, [(r"$1\,521 + 1\,225 = 2\,746 \neq 2\,809$ : pas rectangle", "noteV"),
                         (r"$45^2 + 28^2 = 2\,809 = 53^2$ : il le serait", "noteV"),
                         (r"$CD^2 = 2\,809 - 1\,521 = 1\,288$, $CD \approx 35{,}9$", "noteG")])
    return tz(s)


FIGURES["x6_corrige"] = angle_d()


def coffre():
    lx, ly, lz = DONNEES["coffre"]
    U = 2.0
    k = .5
    dx, dy = ly * U * k * math.cos(math.radians(35)), ly * U * k * math.sin(math.radians(35))
    a, b, c, d = (0, 0), (lx * U, 0), (lx * U + dx, dy), (dx, dy)
    h = lz * U
    e, f_, g, hh = [(x, y + h) for x, y in (a, b, c, d)]
    s = [r"\fill[otSky!60] %s -- %s -- %s -- %s -- cycle;" % (P(a), P(b), P(f_), P(e)),
         r"\fill[otSky!35] %s -- %s -- %s -- %s -- cycle;" % (P(b), P(c), P(g), P(f_)),
         r"\draw[cache] %s -- %s -- %s %s -- %s;" % (P(a), P(d), P(c), P(d), P(hh)),
         r"\fill[otGreen!20] %s -- %s -- %s -- cycle;" % (P(a), P(c), P(g)),
         r"\draw[cacheV,line width=1pt] %s -- %s;" % (P(a), P(c)),
         r"\draw[cacheV] %s -- %s;" % (P(a), P(g))]
    s += angle_droit(a, c, g, "otGreenDark", r=.16)
    s += [r"\draw[geoTrait] %s -- %s -- %s -- %s -- cycle %s -- %s -- %s -- %s -- %s %s -- %s;"
          % (P(a), P(b), P(f_), P(e), P(b), P(c), P(g), P(f_), P(e), P(e), P(hh)),
          r"\draw[geoTrait] %s -- %s;" % (P(hh), P(g))]
    s += lab(((a[0] + b[0]) / 2, 0), "$0{,}9$ m", 270, d=.16)
    s += lab(((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), "$0{,}8$ m", 315, d=.16)
    s += lab((c[0], (c[1] + g[1]) / 2), "$1{,}2$ m", 0, d=.16)
    s += notes(c[0] + 1.4, g[1], [(r"fond :", "noteG"), (r"$d^2 = 0{,}81 + 0{,}64$", "noteN"),
                                  (r"$d^2 = 1{,}45$", "noteN"), (r"diagonale :", "noteG"),
                                  (r"$D^2 = 1{,}45 + 1{,}44$", "noteN"), (r"$D^2 = 2{,}89$", "noteN"),
                                  (r"$D = 1{,}7$ m", "noteV")], dy=.44)
    return tz(s)


FIGURES["x7_corrige"] = coffre()


def trajets():
    A, B, C, D = (TP[k] for k in "ABCD")
    s = terrain(remplir="otSky!35", cotes=False, allee=None)
    s += [r"\draw[otMuted,line width=1.6pt] %s -- %s -- %s;" % (P(A), P(B), P(C)),
          r"\draw[otOrange!85!black,line width=1.6pt] %s -- %s -- %s;" % (P(A), P(D), P(C)),
          r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(A), P(C))]
    s += lseg(A, C, VERT % "$53$ m", -1)
    s += notes(0, -.65, [(r"$A \to B \to C$ : $28 + 45 = 73$ m", "noteG"),
                         (r"allée : $53$ m, soit $20$ m de moins", "noteV"),
                         (r"$A \to D \to C$ : $39 + 35 = 74$ m", "noteO"),
                         (r"aire de $ABC$ : $28 \times 45 \div 2 = 630$ m²", "noteV"),
                         (r"périmètre : $28 + 45 + 35 + 39 = 147$ m", "noteV")])
    return tz(s)


FIGURES["x8_corrige"] = trajets()
