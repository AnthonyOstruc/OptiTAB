# -*- coding: utf-8 -*-
r"""Figures du quiz « Trigonométrie du triangle rectangle » (3e, notion 245).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : données en bleu marine ; côtés utilisés, longueurs et
angles trouvés en vert (corrigés) ; pièges en orange. Triangles à l'échelle (DONNEES), côté adjacent horizontal,
côté opposé vertical, arc de l'angle marqué avec sa mesure dans l'angle, étiquettes à l'extérieur.
La rampe de l'épreuve est un schéma (pas à l'échelle, comme l'annonce l'énoncé).
Figures d'énoncé (sans vert, sans réponse) : c4 (la tour), x_rampe (contexte de l'épreuve).
Largeur ≤ 6,5 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig245_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, P, pt, lab, lseg, ext, angle_droit, arc, tri, sol = (_cours.f, _cours.P, _cours.pt, _cours.lab, _cours.lseg, _cours.ext,
                                                       _cours.angle_droit, _cours.arc, _cours.tri, _cours.sol)
VERT = _cours.V
ORANGE = "otOrange!85!black"

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
}
"""

FIGURES = {}
DONNEES = {   # longueurs et angles, relus par verif_quiz.py
    "a2": (5, 9), "a3": (7, 24, 25), "b1": (33, 12), "b2": (41, 6), "b3": (54, 5), "b4": (64, 3.8), "b5": (27, 9),
    "c1": (4, 9), "c2": 28.6, "c3": (7, 3), "c4": (24, 42, 1.7), "c5": 15, "rampe": 0.54,
}
d2r = math.radians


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
        yy -= (.8 if r"\dfrac" in t else dy)
    return s


def rl(t):
    return r"{\rl %s}" % t


# ================================================================ quiz 1 : vocabulaire et rapports
FIGURES["a1_corrige"] = tz(
    tri(("P", "N", "M"), 4.4, 2.6, .72, ang="", roles=False, traits=("adj",), noms_ang=[200, 315, 90]),
    r"\node[lab,anchor=north,align=center] at (%.3f,-.36) {%s\\%s};" % (4.4 * .72 / 2, rl("côté adjacent"), rl("à l'angle en $P$")),
    lseg((4.4 * .72, 0), (4.4 * .72, 2.6 * .72), r"{\color{otMuted}côté}\\{\color{otMuted}opposé}", -1),
    lseg((0, 0), (4.4 * .72, 2.6 * .72), r"{\color{otMuted}hypoténuse}", 1),
)

FIGURES["a2_corrige"] = tz(
    tri(("", "", ""), 5, 9, .3, ang="", cotes={"adj": r"$5$ cm\\{\rl côté adjacent}", "opp": r"$9$ cm\\{\rl côté opposé}"}, traits=("opp", "adj")),
    notes(3.75, 2.5, [(r"$\tan = \dfrac{9}{5} = 1{,}8$", "noteN"), (r"$1{,}8 > 1$", "noteV"),
                     (r"opposé plus long", "noteG"), (r"que l'adjacent", "noteG")], dy=.46),
)

FIGURES["a3_corrige"] = tz(
    tri(("G", "H", "K"), 7, 24, .11, ang="", cotes={"adj": "$7$ cm", "opp": "$24$ cm", "hyp": "$25$ cm"},
        vert=("opp", "hyp"), traits=("opp", "hyp"), noms_ang=[200, 315, 90]),
    notes(2.6, 2.3, [(r"pour l'angle en $G$ :", "noteG"), (r"$\sin = \dfrac{\text{opposé}}{\text{hypoténuse}}$", "noteN"),
                     (r"$\sin \widehat{HGK} = \dfrac{24}{25} = 0{,}96$", "noteV")]),
)

FIGURES["a4_corrige"] = tz(
    tri(("X", "Y", "Z"), 5, 3.2, .62, ang="", roles=True, noms_ang=[200, 315, 90]),
    arc((5 * .62, 3.2 * .62), (5 * .62, 0), (0, 0), None, ORANGE, r=.45),
    notes(0, -1.05, [(r"pour $\widehat{X}$ : adjacent $[XY]$, opposé $[YZ]$", "noteV"),
                     (r"pour $\widehat{Z}$ : adjacent $[YZ]$, opposé $[XY]$", "noteO")]),
)

FIGURES["a5_corrige"] = tz(
    tri(("P", "Q", "R"), 4.6, 2.6, .7, ang="", traits=("adj",), noms_ang=[200, 315, 90]),
    arc((4.6 * .7, 2.6 * .7), (4.6 * .7, 0), (0, 0), None, ORANGE, r=.45),
    lseg((0, 0), (4.6 * .7, 0), rl("adjacent à $\\widehat{P}$"), -1),
    notes(0, -.85, [(r"$[PR]$ : hypoténuse", "noteV"),
                    (r"pour $\widehat{R}$ : adjacent $[QR]$, opposé $[PQ]$", "noteO"),
                    (r"$\widehat{P} + \widehat{R} = 90^\circ$", "noteV")]),
)

# ================================================================ quiz 2 : calculer une longueur


def longueur(noms, deg, adj, opp, U, cotes, vert, traits, lignes, noms_ang=(200, 315, 90), x_notes=0, y_notes=-.85, extra=()):
    s = tri(noms, adj, opp, U, ang=r"$%s^\circ$" % deg, cotes=cotes, vert=vert, traits=traits, noms_ang=list(noms_ang))
    s += list(extra)
    s += notes(x_notes, y_notes, lignes)
    return tz(s)


a, h = DONNEES["b1"]
FIGURES["b1_corrige"] = longueur(("U", "V", "W"), a, h * math.cos(d2r(a)), h * math.sin(d2r(a)), .32,
                                 {"hyp": "$12$ cm", "opp": r"$\approx 6{,}5$ cm"}, ("opp",), ("opp",),
                                 [(r"$\sin 33^\circ = \dfrac{VW}{12}$", "noteN"),
                                  (r"$VW = 12 \times \sin 33^\circ \approx 6{,}5$ cm", "noteV")])
a, c = DONNEES["b2"]
FIGURES["b2_corrige"] = longueur(("R", "S", "U"), a, c, c * math.tan(d2r(a)), .4,
                                 {"adj": "$6$ cm", "hyp": r"$\approx 8{,}0$ cm"}, ("hyp",), ("hyp",),
                                 [(r"$\cos 41^\circ = \dfrac{6}{RU}$", "noteN"),
                                  (r"$RU = \dfrac{6}{\cos 41^\circ} \approx 8{,}0$ cm", "noteV"),
                                  (r"$6 \times \cos 41^\circ \approx 4{,}5 < 6$ : impossible", "noteO")])
a, c = DONNEES["b3"]
FIGURES["b3_corrige"] = longueur(("T", "U", "V"), a, c, c * math.tan(d2r(a)), .32,
                                 {"adj": "$5$ cm", "opp": r"$\approx 6{,}9$ cm"}, ("opp",), ("opp",),
                                 [(r"$\tan 54^\circ = \dfrac{UV}{5}$", "noteN"),
                                  (r"$UV = 5 \times \tan 54^\circ \approx 6{,}9$ cm", "noteV")])
a, c = DONNEES["b4"]
FIGURES["b4_corrige"] = longueur(("N", "P", "Q"), a, c, c * math.tan(d2r(a)), .3,
                                 {"adj": "$3{,}8$ cm", "hyp": r"$\approx 8{,}7$ cm"}, ("hyp",), ("hyp",),
                                 [(r"$\cos 64^\circ = \dfrac{3{,}8}{NQ}$", "noteN"),
                                  (r"$NQ = \dfrac{3{,}8}{\cos 64^\circ}$", "noteN"),
                                  (r"$NQ \approx 8{,}7$ cm", "noteV"),
                                  (r"contrôle : $8{,}7 > 3{,}8$", "noteG")], x_notes=2.2, y_notes=2.4)
a, h = DONNEES["b5"]
_adj, _opp, _U = h * math.cos(d2r(a)), h * math.sin(d2r(a)), .4
FIGURES["b5_corrige"] = longueur(("H", "J", "K"), a, _adj, _opp, _U,
                                 {"hyp": "$9$ cm", "adj": r"$\approx 8{,}0$ cm", "opp": r"$\approx 4{,}1$ cm"},
                                 ("adj", "opp"), ("adj", "opp"),
                                 [(r"$JK = 9 \times \sin 27^\circ \approx 4{,}1$ cm", "noteV"),
                                  (r"$HJ = 9 \times \cos 27^\circ \approx 8{,}0$ cm", "noteV")],
                                 extra=arc((_adj * _U, _opp * _U), (_adj * _U, 0), (0, 0), VERT % r"$63^\circ$", "otGreenDark", r=.4))

# ================================================================ quiz 3 : angle et problèmes
c_, h_ = DONNEES["c1"]
FIGURES["c1_corrige"] = tz(
    tri(("D", "F", "G"), c_, math.sqrt(h_ * h_ - c_ * c_), .42, ang=r"$\approx 64^\circ$", ang_vert=True,
        cotes={"adj": "$4$ cm", "hyp": "$9$ cm"}, noms_ang=[200, 315, 90]),
    notes(2.45, 3.2, [(r"$\cos \widehat{FDG} = \dfrac{4}{9}$", "noteN"),
                     (r"$\widehat{FDG} = \cos^{-1}\left(\dfrac{4}{9}\right)$", "noteN"),
                     (r"$\widehat{FDG} \approx 63{,}6^\circ$", "noteV")]),
)

a = DONNEES["c2"]
_U = .62
FIGURES["c2_corrige"] = tz(
    tri(("", "", ""), 5, 5 * math.tan(d2r(a)), _U, ang=r"$28{,}6^\circ$"),
    arc((5 * _U, 5 * math.tan(d2r(a)) * _U), (5 * _U, 0), (0, 0), VERT % r"$61{,}4^\circ$", "otGreenDark", r=.45),
    notes(0, -.5, [(r"$90^\circ - 28{,}6^\circ = 61{,}4^\circ$", "noteV"),
                   (r"les deux angles aigus sont complémentaires", "noteG")]),
)

c_, o_ = DONNEES["c3"]
FIGURES["c3_corrige"] = tz(
    tri(("W", "X", "Z"), c_, o_, .6, ang=r"$\approx 23{,}2^\circ$", ang_vert=True, dl=2.7,
        cotes={"adj": "$7$ cm", "opp": "$3$ cm"}, noms_ang=[200, 315, 90]),
    notes(0, -.85, [(r"$\tan \widehat{XWZ} = \dfrac{3}{7}$", "noteN"),
                    (r"$\widehat{XWZ} = \tan^{-1}\left(\dfrac{3}{7}\right) \approx 23{,}2^\circ$", "noteV")]),
)


def tour(corrige):
    d, deg, yeux = DONNEES["c4"]
    U = .175
    E, Hh = (0, yeux * U), (d * U, yeux * U)
    h = d * math.tan(d2r(deg))
    S = (d * U, (yeux + h) * U)
    s = sol(-.5, d * U + .55)
    s += [r"\fill[otMuted!22] %s rectangle %s;" % (P((d * U, 0)), P((d * U + .38, S[1]))),
          r"\draw[otMuted,line width=.8pt] %s -- %s -- %s -- %s;" % (P((d * U, 0)), P(S), P((d * U + .38, S[1])), P((d * U + .38, 0)))]
    if corrige:
        s += [r"\fill[otGreen!14] %s -- %s -- %s -- cycle;" % (P(E), P(Hh), P(S))]
    s += [r"\draw[otNavy,line width=1.4pt] (0,0) -- %s;" % P(E),
          r"\draw[aide] %s -- %s;" % (P(E), P(Hh)),
          r"\draw[geoTrait] %s -- %s;" % (P(E), P(S))]
    s += arc(E, Hh, S, r"$%d^\circ$" % deg, r=.7)
    s += lab((-.08, yeux * U / 2), "$1{,}7$ m", 180, d=.1)
    s += [r"\node[lab,anchor=north] at %s {$24$ m};" % P((d * U / 2, -.24))]
    s += pt(E, "", 0)
    if corrige:
        s += angle_droit(E, Hh, S, "otGreenDark", r=.18)
        s += [r"\draw[geoReponse,line width=1.5pt] %s -- %s;" % (P(Hh), P(S))]
        s += [r"\node[lab,anchor=west] at %s {%s};" % (P((d * U + .44, (Hh[1] + S[1]) / 2)), VERT % r"$h \approx 21{,}6$ m")]
        s += notes(0, -.75, [(r"$h = 24 \times \tan 42^\circ \approx 21{,}6$ m", "noteN"),
                             (r"tour : $21{,}6 + 1{,}7 \approx 23{,}3$ m", "noteV")])
    return tz(s)


FIGURES["c4_enonce"] = tour(False)
FIGURES["c4_corrige"] = tour(True)


def pente():
    p = DONNEES["c5"]
    U = .045
    s = tri(("", "", ""), 100, p, U, ang=r"$\alpha$", dl=2.6, cotes={"adj": "$100$ m", "opp": "$15$ m"}, traits=("opp",))
    s += notes(0, -.85, [(r"$\tan \alpha = \dfrac{15}{100} = 0{,}15$", "noteN"),
                         (r"$\alpha = \tan^{-1}(0{,}15) \approx 8{,}5^\circ$", "noteV"),
                         (r"$200$ m à l'horizontale : $200 \times 0{,}15 = 30$ m", "noteG"),
                         (r"pente de $100\ \%$ : $\tan \alpha = 1$, $\alpha = 45^\circ$", "noteO")])
    return tz(s)


FIGURES["c5_corrige"] = pente()

# ================================================================ épreuve : la rampe (schéma)
RR, HH, SS = (0, 0), (5.0, 0), (5.0, 1.25)


def rampe(adj=None, opp=None, hyp=None, alpha=r"$\alpha$", alpha_vert=False, traits=(), droit_vert=False, lignes=(),
          extra=(), fond="otSky"):
    """adj / opp / hyp = (texte, couleur) ou None ; traits = côtés en vert parmi 'adj', 'opp', 'hyp'."""
    s = [r"\draw[otMuted,line width=.8pt] (-.4,0) -- (6.2,0);"]
    s += [r"\fill[otMuted!22] %s rectangle %s;" % (P(HH), P((6.15, 1.25))),
          r"\draw[otMuted,line width=.8pt] %s -- %s;" % (P((5.0, 1.25)), P((6.15, 1.25))),
          r"\node[lab,text=otMuted,anchor=south west] at %s {entrée};" % P((5.16, 1.3))]
    s += [r"\fill[%s] %s -- %s -- %s -- cycle;" % (fond, P(RR), P(HH), P(SS)),
          r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(RR), P(HH), P(SS))]
    seg = {"adj": (RR, HH), "opp": (HH, SS), "hyp": (RR, SS)}
    for k in traits:
        p, q = seg[k]
        s.append(r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(p), P(q)))
    s += angle_droit(RR, HH, SS, "otGreenDark" if droit_vert else "otNavy")
    if alpha is not None:
        s += arc(RR, HH, SS, (VERT % alpha) if alpha_vert else alpha, "otGreenDark" if alpha_vert else "otNavy", r=1.1)
    if adj:
        s += [r"\node[lab,text=%s,anchor=north] at %s {%s};" % (adj[1], P((2.5, -.24)), adj[0])]
    if opp:
        s += [r"\node[lab,text=%s,anchor=east] at %s {%s};" % (opp[1], P((4.86, .74)), opp[0])]
    if hyp:
        s += lseg(RR, SS, r"\textcolor{%s}{%s}" % (hyp[1], hyp[0]), 1, d=.42)
    s += list(extra)
    s += pt(RR, "R", 140) + pt(HH, "H", 300) + pt(SS, "S", 120)
    if lignes:
        s += notes(0, -.8, lignes)
    return tz(s)


N, G, Vd, O = "otInk", "otMuted", "otGreenDark", "otOrange!85!black"
FIGURES["x_rampe"] = rampe(opp=("$0{,}54$ m", N))
FIGURES["x1_corrige"] = rampe(adj=("côté adjacent à $\\alpha$", Vd), opp=("opposé", G), hyp=("hypoténuse", G), traits=("adj",))
FIGURES["x2_corrige"] = rampe(adj=("adjacent", G), opp=("opposé", Vd), hyp=("hypoténuse", Vd), traits=("opp", "hyp"),
                              lignes=[(r"$\sin \alpha = \dfrac{SH}{RS}$", "noteV"),
                                      (r"$\dfrac{RH}{RS} = \cos \alpha$", "noteO")])
FIGURES["x3_corrige"] = rampe(opp=("$0{,}54$ m", N), hyp=(r"$RS \approx 7{,}74$ m", Vd), alpha=r"$4^\circ$", traits=("hyp",),
                              lignes=[(r"$\sin 4^\circ = \dfrac{0{,}54}{RS}$", "noteN"),
                                      (r"$RS = \dfrac{0{,}54}{\sin 4^\circ} \approx 7{,}74$ m", "noteV"),
                                      (r"avec la tangente : $RH \approx 7{,}72$ m", "noteO")])
FIGURES["x4_corrige"] = rampe(opp=("$0{,}54$ m", N), hyp=("$9$ m", N), alpha=r"$\approx 3{,}4^\circ$", alpha_vert=True,
                              lignes=[(r"$\sin \alpha = \dfrac{0{,}54}{9} = 0{,}06$", "noteN"),
                                      (r"$\alpha = \sin^{-1}(0{,}06) \approx 3{,}4^\circ$", "noteV")])
FIGURES["x5_corrige"] = rampe(adj=(r"$RH \approx 8{,}98$ m", N), opp=("$0{,}54$ m", N), hyp=("$9$ m", N),
                              alpha=r"$\approx 3{,}4^\circ$",
                              lignes=[(r"$\tan \alpha \approx \dfrac{0{,}54}{8{,}98} \approx 0{,}06$", "noteN"),
                                      (r"pente : $100 \times 0{,}06 \approx 6\ \%$", "noteV")])
FIGURES["x6_corrige"] = rampe(adj=(r"$RH = 10{,}8$ m", Vd), opp=("$0{,}54$ m", N), alpha=r"$\approx 2{,}9^\circ$", alpha_vert=True,
                              traits=("adj",),
                              lignes=[(r"pente $5\ \%$ : $\tan \alpha = 0{,}05$, $\alpha \approx 2{,}9^\circ$", "noteV"),
                                      (r"$RH = \dfrac{0{,}54}{0{,}05} = 10{,}8$ m", "noteV"),
                                      (r"second projet : $6\ \% > 5\ \%$, non conforme", "noteO")])
FIGURES["x7_corrige"] = rampe(adj=(r"$10{,}8$ m", N), opp=("$0{,}54$ m", N), hyp=(r"$RS \approx 10{,}81$ m", Vd), traits=("hyp",),
                              lignes=[(r"$RS = \dfrac{10{,}8}{\cos \alpha} \approx 10{,}81$ m", "noteV"),
                                      (r"contrôle : $\sqrt{10{,}8^2 + 0{,}54^2} \approx 10{,}81$", "noteG")])
FIGURES["x8_corrige"] = rampe(adj=(r"$10{,}8$ m", N),
                              extra=arc(SS, RR, HH, None, "otGreenDark", r=.5)
                              + [r"\node[lab,anchor=east] at %s {%s};" % (P((4.86, .5)), VERT % r"$\approx 87{,}1^\circ$")],
                              lignes=[(r"$\tan \alpha = \dfrac{0{,}54}{10{,}8} = 0{,}05$, $\alpha \approx 2{,}86^\circ$", "noteV"),
                                      (r"$\sin \alpha = \dfrac{0{,}54}{RS} < \tan \alpha$ car $RS > RH$", "noteG"),
                                      (r"$\widehat{RSH} = 90^\circ - \alpha \approx 87{,}1^\circ$", "noteV")])
