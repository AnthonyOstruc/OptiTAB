# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées dans figures.py : mêmes fonctions (emb, tri, ombre,
escabeau, cote, pt, lseg, chevron, angle_droit…) et mêmes conventions de couleurs. Noms : tr<id>_q<k> (corrigé,
question k), cours_<sujet> (cours). Les configurations emboîtées passent par emb(), qui note leurs coordonnées dans
CONTROLES (relu par verif_286.py : M sur [AB], N sur [AC], (MN) // (BC), rapport dessiné = rapport de l'énoncé)."""


def legende(x, y, txt, coul="otInk", ancre="north"):
    return [r"\node[txt,text=%s,anchor=%s,align=center] at %s {%s};" % (coul, ancre, P((x, y)), txt)]


def segment_coupe(noms, longs, U, txts, couls, total=None, coul_total="otGreenDark", x0=0.0, y=0.0, pref="s"):
    """Segment horizontal coupé en morceaux : noms des points au-dessus, longueur de chaque morceau sous une cote,
    longueur totale sous une seconde cote. longs en unités réelles, U = cm par unité."""
    xs = [x0]
    for l in longs:
        xs.append(xs[-1] + l * U)
    s = coord(**{"%s%d" % (pref, i): (x, y) for i, x in enumerate(xs)})
    for i in range(len(longs)):
        s += [r"\draw[%s,line width=2.2pt] %s -- %s;" % (couls[i], P((xs[i], y)), P((xs[i + 1], y)))]
        s += cote("%s%d" % (pref, i + 1), "%s%d" % (pref, i), "", .4, couls[i] if couls[i] != "otNavy" else None)
        s += [r"\node[lab,anchor=north] at %s {%s};" % (P(((xs[i] + xs[i + 1]) / 2, y - .52)), txts[i])]
    if total:
        s += cote("%s%d" % (pref, len(longs)), "%s0" % pref, "", 1.2, coul_total)
        s += [r"\node[lab,anchor=north] at %s {%s};" % (P(((xs[0] + xs[-1]) / 2, y - 1.32)), total)]
    for x, n in zip(xs, noms):
        s += pt((x, y), n, 90, d=.15)
    return s


# ================================================================== 3629
def figure_b():
    E, F, G = (1.35, 3.6), (0, 0), (3.2, 0)
    Pp, Q = lerp(E, F, .42), lerp(E, G, .45)
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(E), P(F), P(G)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(E), P(F), P(G)),
         r"\draw[otOrange!90!black,line width=1.2pt] %s -- %s;" % (P(Pp), P(Q))]
    s += pt(E, "E", 90) + pt(F, "F", 225) + pt(G, "G", 315) + pt(Pp, "P", 180, d=.15) + pt(Q, "Q", 0, d=.15)
    s += [r"\node[txt,text=otOrange!80!black,anchor=west] at %s {$(PQ) \parallel (FG)$ ?};" % P((Q[0] + .55, Q[1]))]
    s += legende(1.6, -.65, r"aucune flèche, aucune phrase :\\le parallélisme n'est pas donné", "otOrange!80!black")
    return figure(s)


def trois_conditions():
    A, B, C = tri(5, 6, 6.5, .62)
    r = .45
    M, N = lerp(A, B, r), lerp(A, C, r)
    ap = [r"\node[txt,text=%s,anchor=east] at %s {$M \in [AB]$};" % (PA, P(((A[0] + M[0]) / 2 - .45, (A[1] + M[1]) / 2))),
          r"\node[txt,text=%s,anchor=west] at %s {$N \in [AC]$};" % (PB, P(((A[0] + N[0]) / 2 + .45, (A[1] + N[1]) / 2))),
          r"\node[txt,text=%s,anchor=north] at %s {$(MN) \parallel (BC)$};" % (PC, P(((B[0] + C[0]) / 2, -.2)))]
    cotes = [r"\draw[%s,line width=1.8pt] %s -- %s;" % (PA, P(A), P(B)),
             r"\draw[%s,line width=1.8pt] %s -- %s;" % (PB, P(A), P(C))]
    points = [r"\fill[otNavy] %s circle (2.1pt);" % P(X) for X in (A, B, C, M, N)]
    return emb("tr3629_q5", A, B, C, r, {}, paires=True, petit=True, apres=cotes + points + ap)


FIGURES["tr3629_q3"] = figure_b()
FIGURES["tr3629_q5"] = trois_conditions()

# ================================================================== 3631 (3 ; 5 ; 10 ; 8)
_A, _B, _C = tri(5, 10, 8, .62)
FIGURES["tr3631_q3"] = emb("tr3631_q3", _A, _B, _C, .6, {"AM": "3 cm", "AB": "5 cm", "AN": "6 cm", "AC": "10 cm"},
                           paires=True, vert=("AN",), petit=True, forme=F3631,
                           apres=legende(2.5, -.45, r"$\dfrac{3}{5} = \dfrac{AN}{10}$, donc $AN = \dfrac{3 \times 10}{5} = 6$ cm",
                                         "otGreenDark"))
FIGURES["tr3631_q5"] = figure(segment_coupe("ANC", [6, 4], .6, [V % "6 cm", V % "4 cm"], ["otBleu", "otGreenDark"],
                                            total="10 cm", coul_total="otBleu")
                              + legende(3.0, -2.0, r"$NC = AC - AN = 10 - 6 = 4$ cm", "otGreenDark"))

# ================================================================== 3633 (AM 4, MB 6)
FIGURES["tr3633_q1"] = figure(segment_coupe("AMB", [4, 6], .6, ["4 cm", "6 cm"], [PA, "otNavy"],
                                            total=V % "$AB = 10$ cm")
                              + legende(3.0, -2.0, r"le côté entier : $AB = AM + MB$", "otGreenDark"))
_A, _B, _C = tri(10, 15, 12.5, .4)
FIGURES["tr3633_q6"] = emb("tr3633_q6", _A, _B, _C, .4,
                           {"AM": "4 cm", "MB": r"\textcolor{otOrange!80!black}{6 cm}", "AB": V % "10 cm", "MN": "5 cm"},
                           petit=True, forme=F3633,
                           fond=[r"\draw[otOrange!90!black,line width=2.4pt] %s -- %s;" % (P(lerp(_A, _B, .4)), P(_B))],
                           apres=legende(2.5, -.4, r"\textcolor{otOrange!80!black}{$MB$ n'est qu'un morceau}\\"
                                                   r"au dénominateur : le côté entier $AB = 10$ cm", "otGreenDark"))


# ================================================================== 3636 : SBM rectangle en B
def pythagore_sbm():
    U = 1.5
    S, B, M = (0, 0), (2 * U, 0), (2 * U, 1.5 * U)
    s = [r"\fill[otGreen!18] %s -- %s -- %s -- cycle;" % (P(S), P(B), P(M)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(S), P(B), P(M)),
         r"\draw[otGreenDark,line width=1.4pt] %s -- %s;" % (P(S), P(M))]
    s += angle_droit(B, S, M, .2)
    s += lseg(S, B, "2 m", -1, d=.14) + lseg(B, M, "1,5 m", -1, d=.14)
    s += lseg(S, M, V % r"$SM = 2{,}5$ m", 1, t=.45, d=.14)
    s += pt(S, "S", 200) + pt(B, "B", 315) + pt(M, "M", 60)
    s += legende(1.6, -.5, r"$SM^2 = 2^2 + 1{,}5^2 = 6{,}25$", "otGreenDark")
    return figure(s)


FIGURES["tr3636_q5"] = pythagore_sbm()

# ================================================================== 3640 (x = 2)
FIGURES["tr3640_q1"] = figure(segment_coupe("AMB", [2, 4], .8, [r"\textcolor{otOrange!80!black}{$x$}", "4 cm"],
                                            [PA, "otNavy"], total=V % "$AB = x + 4$")
                              + legende(2.4, -2.0, r"le côté entier contient l'inconnue $x$", "otGreenDark"))


def un_tiers():
    s = []
    L = 6.0
    for y, nom, a, b, txt in ((1.4, ("A", "M", "B"), 2, 6, r"$\dfrac{AM}{AB} = \dfrac{2}{6} = \dfrac{1}{3}$"),
                              (0, ("A", "N", "C"), 3, 9, r"$\dfrac{AN}{AC} = \dfrac{3}{9} = \dfrac{1}{3}$")):
        x1 = L * a / b
        s += [r"\draw[otGreenDark,line width=2.4pt] %s -- %s;" % (P((0, y)), P((x1, y))),
              r"\draw[otNavy!45,line width=2.4pt] %s -- %s;" % (P((x1, y)), P((L, y)))]
        for k in (2,):
            s += [r"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.5pt] %s -- %s;"
                  % (P((L * k / 3, y - .18)), P((L * k / 3, y + .18)))]
        s += pt((0, y), nom[0], 90, d=.16) + pt((x1, y), nom[1], 90, d=.16) + pt((L, y), nom[2], 90, d=.16)
        s += [r"\node[txt,anchor=west] at %s {%s};" % (P((L + .3, y)), txt)]
    s += legende(3.0, -.45, r"$x = 2$ : le premier tiers de chaque côté", "otGreenDark")
    return figure(s)


FIGURES["tr3640_q5"] = un_tiers()

# ================================================================== 3641 (AM 3, MB 2, AC 7,5, BC 8)
_A, _B, _C = tri(5, 7.5, 8, .7)
FIGURES["tr3641_q2"] = emb("tr3641_q2", _A, _B, _C, .6, {"AM": "3 cm", "AB": "5 cm", "MN": "$MN$", "BC": "8 cm"},
                           paires=True, petit=True, forme=F3641,
                           apres=legende(2.8, -1.0, r"$[MN]$ est parallèle à $[BC]$ :\\c'est avec $BC$ qu'on le compare",
                                         PC))


def sami():
    U = .62
    s = segment_coupe("ANC", [4.5, 3], U, [V % "4,5 cm", V % "3 cm"], ["otBleu", "otGreenDark"],
                      total=r"$AC = 7{,}5$ cm", coul_total="otBleu")
    y = 1.0
    s += [r"\draw[otOrange!90!black,line width=1.4pt,dash pattern=on 4pt off 2.5pt] %s -- %s;" % (P((0, y)), P((12.5 * U, y)))]
    s += [r"\node[txt,text=otOrange!80!black,anchor=south] at %s {Sami : $AN = 12{,}5$ cm, plus long que $AC$ : impossible};"
          % P((12.5 * U / 2, y + .25))]
    return figure(s)


FIGURES["tr3641_q5"] = sami()

# ================================================================== 3644 (plan au 1/1 000)
_A, _B, _C = tri(7.5, 9, 6, .62)
_ech = [r"\draw[otNavy,line width=1.6pt] (3.2,4.6) -- (3.82,4.6);",
        r"\draw[otNavy,line width=.6pt] (3.2,4.5) -- (3.2,4.7) (3.82,4.5) -- (3.82,4.7);",
        r"\node[txt,anchor=south] at (3.51,4.72) {1 cm};",
        r"\node[txt,text=otGreenDark,anchor=west] at (3.95,4.6) {$\to 10$ m};"]
FIGURES["tr3644_q1"] = emb("tr3644_q1", _A, _B, _C, .4, {"AB": "75 m", "AC": "90 m", "BC": "60 m"},
                           vert=("AB", "AC", "BC"), forme=F3644, apres=_ech)
FIGURES["tr3644_q5"] = emb("tr3644_q5", _A, _B, _C, .6, {"AM": V % "45 m", "AB": "75 m", "MN": V % "36 m", "BC": "60 m"},
                           paires=True, vert=("AM", "MN"), petit=True, forme=F3644,
                           apres=legende(2.4, -1.05, r"sur le plan : $AM = 4{,}5$ cm", "otGreenDark"))


# ================================================================== 3645 : les deux trajets
def trajets():
    U = .1
    A, B, C = tri(48, 52, 60, U)
    cx = (B[0] + C[0]) / 2
    s = [r"\fill[otBleu!22] (%s,0) ellipse (%scm and .62cm);" % (f(cx), f((C[0] - B[0]) / 2)),
         r"\draw[otBleu!70,line width=.6pt] (%s,0) ellipse (%scm and .62cm);" % (f(cx), f((C[0] - B[0]) / 2))]
    s += [r"\draw[otOrange!90!black,line width=2pt] %s -- %s -- %s;" % (P(B), P(A), P(C)),
          r"\draw[otGreenDark,line width=2pt] %s -- %s;" % (P(B), P(C))]
    s += lseg(B, A, "48 m", 1, d=.14, coul="otOrange!80!black") + lseg(A, C, "52 m", 1, d=.14, coul="otOrange!80!black")
    s += [r"\node[txt,text=otGreenDark,anchor=south] at %s {canard : $60$ m};" % P((cx, .1))]
    s += pt(A, "A", 90) + pt(B, "B", 180) + pt(C, "C", 0)
    s += legende(cx, -.75, r"promeneur : $48 + 52 = 100$ m, soit $40$ m de plus", "otOrange!80!black")
    return figure(s)


FIGURES["tr3645_q6"] = trajets()


# ================================================================== 3647 : la chaîne réglée autrement
def escabeau_chaine(r, am, mn, bc, nom, note):
    U = 1.9
    A, B, C = tri(2, 2, 1.6, U)
    N = lerp(A, C, r)
    av = [r"\draw[sol] %s -- %s;" % (P((B[0] - .6, 0)), P((C[0] + 1.0, 0)))]
    ap = [r"\draw[otNavy,line width=2.4pt] (A) -- (B) (A) -- (C);",
          r"\node[lab,anchor=west] at %s {%s};" % (P((N[0] + .3, N[1] - .12)), V % mn)]
    ap += legende((B[0] + C[0]) / 2, -1.25, note, "otGreenDark")
    return emb(nom, A, B, C, r, {"AM": am, "AB": "2 m", "BC": bc}, paires=True, petit=True, vert=("BC",) if "?" in bc else (),
               avant=av, apres=ap, forme=(2, 2, 1.6), t_chev=.3, off_bc=.5, pn={"A": 90, "B": 225, "C": 315, "N": 45})


FIGURES["tr3647_q4"] = escabeau_chaine(.4, "0,8 m", "0,64 m", "1,6 m", "tr3647_q4", r"même écartement, chaîne plus bas : plus longue")
FIGURES["tr3647_q6"] = escabeau_chaine(.25, "0,5 m", r"$\geq 0{,}375$ m", "1,5 m", "tr3647_q6",
                                       r"écartement minimal $1{,}5$ m : la chaîne en est le quart")


# ================================================================== 3648 : pente
def pente(h, L, txt_h, txt_L, txt, vert_L=False):
    ux, uy = .42, 2.4
    A, C, B = (0, 0), (L * ux, 0), (L * ux, h * uy)
    s = coord(A=A, C=C, B=B)
    s += [r"\fill[otSky] (A) -- (C) -- (B) -- cycle;",
          r"\draw[geoTrait] (A) -- (C) -- (B) -- cycle;"]
    s += angle_droit(C, A, B, .15)
    if vert_L:
        s += cote("C", "A", "", .5, "otGreenDark")
        s += [r"\node[lab,anchor=north] at %s {%s};" % (P((C[0] / 2, -.6)), V % txt_L)]
    else:
        s += cote("C", "A", txt_L, .5)
    s += [r"\node[lab,anchor=west] at %s {%s};" % (P((C[0] + .12, B[1] / 2)), txt_h)]
    s += pt(A, "A", 180) + pt(C, "C", 315) + pt(B, "B", 90)
    s += legende(C[0] / 2, -1.15, txt, "otGreenDark")
    s += [r"\node[txt,text=otMuted,anchor=south west] at %s {échelle verticale exagérée};" % P((0, B[1] + .25))]
    return figure(s)


FIGURES["tr3648_q6"] = pente(.6, 12, "0,6 m", "12 m", r"pente $= \dfrac{0{,}6}{12} = 0{,}05 = 5\,\%$")
FIGURES["tr3648_q7"] = pente(.8, 16, "0,8 m", r"$L \geq 16$ m", r"$\dfrac{0{,}8}{L} \leq 0{,}05$ donne $L \geq 16$ m",
                             vert_L=True)


# ================================================================== COURS
def cours_conditions():
    s = []
    A, B, C = (1.2, 3.0), (0, 0), (3.0, 0)
    for x0, ok in ((0, True), (4.4, False)):
        a, b, c = (A[0] + x0, A[1]), (B[0] + x0, B[1]), (C[0] + x0, C[1])
        m = lerp(a, b, .45)
        n = lerp(a, c, .45 if ok else .62)
        s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(a), P(b), P(c)),
              r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(a), P(b), P(c)),
              r"\draw[%s] %s -- %s;" % ("geoTrait" if ok else "otOrange!90!black,line width=1.1pt", P(m), P(n))]
        if ok:
            s += chevron(m, n, .35) + chevron(b, c, .35)
        s += pt(a, "A", 90) + pt(b, "B", 225) + pt(c, "C", 315) + pt(m, "M", 180, d=.15) + pt(n, "N", 0, d=.15)
        s += legende(x0 + 1.5, -.6, r"trois conditions réunies :\\Thalès s'applique" if ok else
                     r"$(MN)$ n'est pas parallèle\\à $(BC)$ : on ne peut rien dire",
                     "otGreenDark" if ok else "otOrange!80!black")
    return figure(s)


def cours_perpendiculaires():
    s = [r"\draw[sol] (-.4,0) -- (5.4,0);"]
    for x, h, nom in ((1.0, 1.6, "(d)"), (3.8, 2.6, "(d')")):
        s += [r"\draw[otNavy,line width=2pt] %s -- %s;" % (P((x, 0)), P((x, h)))]
        s += angle_droit((x, 0), (x + 1, 0), (x, h), .2)
        s += [r"\node[txt,anchor=west] at %s {$%s$};" % (P((x + .12, h * .6)), nom)]
    s += [r"\node[txt,text=otMuted,anchor=north west] at (4.4,-.08) {sol};"]
    s += legende(2.5, -.45, r"$(d) \perp$ sol et $(d') \perp$ sol, donc $(d) \parallel (d')$", "otGreenDark")
    return figure(s)


def cours_tournee():
    S, R, T = (0, 0), (1.3, 3.2), (4.4, 1.6)
    r = .45
    U, Vv = lerp(S, R, r), lerp(S, T, r)
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(S), P(R), P(T)),
         r"\fill[otGreen!18] %s -- %s -- %s -- cycle;" % (P(S), P(U), P(Vv)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle %s -- %s;" % (P(S), P(R), P(T), P(U), P(Vv))]
    s += chevron(Vv, U, .4) + chevron(T, R, .4)
    s += pt(S, "S", 225) + pt(R, "R", 90) + pt(T, "T", 0) + pt(U, "U", 150, d=.15) + pt(Vv, "V", 300, d=.15)
    s += legende(2.2, -.6, r"sommet commun en bas, côté parallèle penché :\\même théorème", "otGreenDark")
    s += legende(2.2, -1.55, r"$\dfrac{SU}{SR} = \dfrac{SV}{ST} = \dfrac{UV}{RT}$", "otNavy")
    return figure(s)


FIGURES["cours_conditions"] = cours_conditions()
FIGURES["cours_perpendiculaires"] = cours_perpendiculaires()
FIGURES["cours_morceaux"] = figure(segment_coupe("AMB", [2.5, 1.5], 1.2, ["2,5 cm", "1,5 cm"], [PA, "otNavy"],
                                                 total=V % "$AB = 4$ cm")
                                   + legende(2.4, -2.0, r"au dénominateur, le côté entier $AB$, jamais le morceau $MB$",
                                             "otGreenDark"))
FIGURES["cours_tournee"] = cours_tournee()
