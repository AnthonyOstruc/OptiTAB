# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées dans figures.py : mêmes fonctions (TRI, tri_pts, arc,
angle_droit, lseg, pt, sol, mot…) et mêmes conventions (côtés utiles en vert, longueurs trouvées en vert). Toutes les
mesures sont recalculées ici à partir des données de l'énoncé (math.cos, math.acos) : rien n'est placé à vue."""

TR = {}   # valeurs recalculées, relues par verif_transition_287.py


def legende(x, y, txt, coul="otGreenDark", ancre="north"):
    return [r"\node[txt,text=%s,anchor=%s,align=center] at %s {%s};" % (coul, ancre, P((x, y)), txt)]


def fr(x, d):
    return ("%.*f" % (d, x)).replace(".", "{,}")


def ecran(x0, y0, lignes, titre, w=3.4):
    """Écran de calculatrice : lignes [(texte, aligné à droite ?)], titre au-dessus."""
    h = .48 * len(lignes) + .2
    s = [r"\draw[otMuted,line width=.8pt,fill=otSky,rounded corners=3pt] %s rectangle %s;" % (P((x0, y0)), P((x0 + w, y0 + h)))]
    for k, (t, droite) in enumerate(lignes):
        y = y0 + h - .34 - .48 * k
        if droite:
            s.append(r"\node[lab,anchor=east,font=\ttfamily\fontsize{9}{11}\selectfont] at %s {%s};" % (P((x0 + w - .15, y)), t))
        else:
            s.append(r"\node[lab,anchor=west,font=\ttfamily\fontsize{9}{11}\selectfont] at %s {%s};" % (P((x0 + .15, y)), t))
    s += legende(x0 + w / 2, y0 + h + .1, titre, "otNavy", "south")
    return s


# ================================================================== 3650 Q6 : entre 0 et 1
_S, _R, _T = tri_pts(4, 3, .72)
FIGURES["tr3650_q6"] = figure(TRI(_S, _R, _T, "BAC", ang="", roles=("hyp", "adj"), traits=("hyp", "adj"))
                              + legende(1.45, -.95, r"le côté adjacent est plus court que l'hypoténuse :\\"
                                                    r"$0 < \dfrac{\text{côté adjacent}}{\text{hypoténuse}} < 1$"))

# ================================================================== 3652 Q4 : AB = 10 cos 35°
TR["3652_AB"] = 10 * math.cos(35 * DEG)
_S, _R, _T = tri_pts(TR["3652_AB"], 10 * math.sin(35 * DEG), .45)
FIGURES["tr3652_q4"] = figure(TRI(_S, _R, _T, "BAC", ang=r"$35^\circ$", cotes={"hyp": "10 cm", "adj": r"$AB \approx %s$ cm" % fr(TR["3652_AB"], 1)},
                                  vert=("adj",), roles=("hyp", "adj"), traits=("hyp", "adj"))
                              + legende(2.0, -1.25, r"$AB = 10 \times \cos 35^\circ$ : on multiplie"))


# ================================================================== 3653 Q5 : l'hypoténuse est le plus long côté
def coherence_3653():
    bc = 6 / math.cos(52 * DEG)
    TR["3653_BC"] = bc
    u = .42
    s = []
    for y, L, nom, c in ((.9, 6, r"$AB = 6$ cm (côté adjacent)", "otNavy"), (0, bc, r"$BC \approx %s$ cm (hypoténuse)" % fr(bc, 1), "otGreenDark")):
        s += [r"\draw[%s,line width=3pt] %s -- %s;" % (c, P((0, y)), P((L * u, y)))]
        s += [r"\node[lab,anchor=west,text=%s] at %s {%s};" % (c, P((L * u + .2, y)), nom)]
    s += legende(2.2, -.4, r"l'hypoténuse est bien le plus long côté :\\le résultat est cohérent")
    return figure(s)


FIGURES["tr3653_q5"] = coherence_3653()

# ================================================================== 3654 Q3 : la calculatrice ; Q7 : 35° et 55°
TR["3654_B"] = math.degrees(math.acos(4 / 7))
FIGURES["tr3654_q3"] = figure(ecran(0, 0, [(r"cos\textsuperscript{-1}(4/7)", False), ("%.8f" % TR["3654_B"], True)],
                                    r"calculatrice en mode degrés (DEG)")
                              + legende(1.7, -.15, r"$\widehat{ABC} \approx 55^\circ$ au degré près"))


def deux_angles():
    U = .46
    ac = math.sqrt(49 - 16)
    TR["3654_AC"] = ac
    s = []
    # même triangle vu depuis chaque angle aigu : côté adjacent de 35° = AC, de 55° = AB
    for x0, adj, opp, angt, noms, adjt in ((0, ac, 4, 35, "CAB", r"$\approx %s$ cm" % fr(ac, 1)),
                                           (3.7, 4, ac, 55, "BAC", "4 cm")):
        S, R, T = tri_pts(adj, opp, U, O=(x0, 0))
        s += TRI(S, R, T, noms, ang=r"$%d^\circ$" % angt, cotes={"hyp": "7 cm", "adj": adjt}, vert=("adj",),
                 traits=("hyp", "adj"))
    s += legende(2.9, -.8, r"même hypoténuse : plus l'angle est grand,\\plus le côté adjacent est court,\\"
                           r"donc $\cos 35^\circ > \cos 55^\circ$")
    return figure(s)


FIGURES["tr3654_q7"] = deux_angles()


# ================================================================== 3657 : l'échelle de 5 m
def echelles(positions, U=.62, zone=None, legendes=()):
    top = max(5 * math.sin(math.acos(d / 5)) for d, _ in positions)
    xmax = max(d for d, _ in positions) * U
    s = [r"\fill[otMuted!22] %s rectangle %s;" % (P((-.45, 0)), P((0, top * U + .5))),
         r"\draw[otMuted,line width=.8pt] (0,0) -- %s;" % P((0, top * U + .5))]
    s += sol(-.45, xmax + 1.6)
    if zone:
        a, b = zone
        s += [r"\fill[otGreen!45] %s rectangle %s;" % (P((a * U, -.16)), P((b * U, 0)))]
    for d, coul in positions:
        h = 5 * math.sin(math.acos(d / 5))
        A, B = (d * U, 0), (0, h * U)
        s += [r"\draw[%s,line width=2pt] %s -- %s;" % (coul, P(A), P(B))]
        s += [r"\fill[%s] %s circle (1.8pt);" % (coul, P(A))]
    s += angle_droit((1, 0), (0, 0), (0, 1))
    for x, y, t, c, anc in legendes:
        s += [r"\node[lab,anchor=%s,text=%s,align=left] at %s {%s};" % (anc, c, P((x, y)), t)]
    return s


TR["3657_ang2"] = math.degrees(math.acos(2 / 5))
# zone sûre arrondie vers l'intérieur, comme le corrigé : 5 cos 75° ≈ 1,294 → 1,30 m ; 5 cos 65° ≈ 2,113 → 2,11 m
TR["3657_d75"] = math.ceil(5 * math.cos(75 * DEG) * 100) / 100
TR["3657_d65"] = math.floor(5 * math.cos(65 * DEG) * 100) / 100


def echelle_2m():
    U = .9
    d = 2
    h = 5 * math.sin(math.acos(d / 5))
    A, B, C = (d * U, 0), (0, h * U), (0, 0)
    s = [r"\fill[otMuted!22] %s rectangle %s;" % (P((-.45, 0)), P((0, B[1] + .5))),
         r"\draw[otMuted,line width=.8pt] (0,0) -- %s;" % P((0, B[1] + .5))]
    s += sol(-.45, A[0] + 1.6)
    s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(C), P(A), P(B)),
          r"\draw[otOrange!90!black,line width=2.4pt] %s -- %s;" % (P(A), P(B)),
          r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(C), P(A))]
    s += angle_droit(A, C, B)
    s += arc(A, C, B, V % (r"$\approx %d^\circ$" % round(TR["3657_ang2"])), "otGreenDark", r=.45, dl=1.3)
    s += lseg(A, B, r"5 m\\{\rl hypoténuse}", -1, d=.2)
    s += [r"\node[lab,anchor=north] at %s {2 m\\{\rl côté adjacent}};" % P((A[0] / 2, -.3))]
    s += pt(A, "A", 330, d=.2) + pt(B, "B", 20, d=.16) + pt(C, "C", 200, d=.2)
    s += legende(1.0, -1.25, r"$\cos \widehat{BAC} = \dfrac{2}{5}$ : entre $65^\circ$ et $75^\circ$, sûre")
    return figure(s)


FIGURES["tr3657_q4"] = echelle_2m()
FIGURES["tr3657_q6"] = figure(echelles([(TR["3657_d75"], "otOrange!90!black"), (TR["3657_d65"], "otOrange!90!black")],
                                       zone=(TR["3657_d75"], TR["3657_d65"]),
                                       legendes=[(TR["3657_d65"] * .62 + .35, .9,
                                                  r"pied à $%s$ m : environ $75^\circ$\\pied à $%s$ m : environ $65^\circ$" % (
                                                      fr(TR["3657_d75"], 2), fr(TR["3657_d65"], 2)), "otInk", "west")])
                              + legende(1.6, -.35, r"zone sûre (en vert) : entre $%s$ m et $%s$ m du mur" % (
                                  fr(TR["3657_d75"], 2), fr(TR["3657_d65"], 2))))

# ================================================================== 3662 : Noé et Inès (RST rectangle en S)
FIGURES["tr3662_q1"] = figure(TRI(R_, S_, T_, "RST", ang="", cotes={"adj": "5 cm", "opp": "12 cm", "hyp": "13 cm"},
                                  roles=("hyp", "adj"), roles_muets=("opp",), traits=("hyp", "adj"), noms_ang=(110, 225, 340))
                              + legende(3.1, -1.05, r"$\cos \widehat{SRT} = \dfrac{RS}{RT} = \dfrac{5}{13}$, et non $\dfrac{5}{12}$"))
TR["3662_deg"] = math.degrees(math.acos(5 / 13))
TR["3662_rad"] = math.acos(5 / 13)
FIGURES["tr3662_q3"] = figure(ecran(0, 0, [(r"cos\textsuperscript{-1}(5/13)", False), ("%.7f" % TR["3662_deg"], True)],
                                    r"mode degrés (DEG)")
                              + ecran(4.0, 0, [(r"cos\textsuperscript{-1}(5/13)", False), ("%.7f" % TR["3662_rad"], True)],
                                      r"mode radians (RAD)")
                              + legende(3.7, -.15, r"le même calcul : $67{,}4^\circ$ en degrés, $1{,}176$ en radians (piège)"))


# ================================================================== 3664 Q6 : deux téléphériques
def deux_cables():
    U = .0031
    a2 = math.sqrt(2000 ** 2 - 700 ** 2)
    TR["3664_ang2"] = math.degrees(math.acos(a2 / 2000))
    h1 = 1500 * math.tan(25 * DEG)
    D = (0, 0)
    A1, A2 = (1500 * U, h1 * U), (a2 * U, 700 * U)
    s = [r"\draw[otMuted,line width=.7pt] %s -- %s;" % (P(D), P((a2 * U + .5, 0)))]
    s += [r"\draw[otNavy,line width=1.6pt] %s -- %s;" % (P(D), P(A1)),
          r"\draw[otOrange!90!black,line width=1.6pt] %s -- %s;" % (P(D), P(A2))]
    s += arc(D, (1, 0), A1, None, "otNavy", r=1.2) + arc(D, (1, 0), A2, None, "otOrange!90!black", r=.85)
    s += [r"\node[lab,anchor=south east,text=otNavy] at %s {$25^\circ$};" % P((A1[0] - .05, A1[1] + .12)),
          r"\node[lab,anchor=south west,text=otOrange!80!black] at %s {$\approx %s^\circ$};" % (P((A2[0] + .05, A2[1] + .12)), fr(TR["3664_ang2"], 1))]
    s += [r"\fill[otNavy] %s circle (2pt);" % P(A1), r"\fill[otOrange!90!black] %s circle (2pt);" % P(A2)]
    s += pt(D, "D", 180, d=.16)
    s += legende(3.0, -.25, r"dénivelés presque égaux :\\le câble à $25^\circ$ est le plus pentu")
    return figure(s)


FIGURES["tr3664_q6"] = deux_cables()


# ================================================================== 3668 Q5 : monter de 30 cm
def pendule_30cm():
    U = 3.0
    TR["3668_ang"] = math.degrees(math.acos(.9 / 1.2))
    a = math.radians(TR["3668_ang"])
    O, B0 = (0, 0), (0, -1.2 * U)
    B = (1.2 * math.sin(a) * U, -1.2 * math.cos(a) * U)
    H = (0, B[1])
    s = [r"\fill[otMuted!35] %s rectangle %s;" % (P((-.9, 0)), P((.9, .2))),
         r"\draw[otMuted,line width=.8pt] %s -- %s;" % (P((-.9, 0)), P((.9, 0)))]
    s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(O), P(H), P(B)),
          r"\draw[aide] %s -- %s;" % (P(H), P(B0)), r"\draw[aide] %s -- %s;" % (P(H), P(B))]
    s += [r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(O), P(H)),
          r"\draw[otOrange!90!black,line width=1.6pt] %s -- %s;" % (P(H), P(B0)),
          r"\draw[otNavy,line width=1.1pt] %s -- %s;" % (P(O), P(B))]
    s += [r"\draw[otNavy,fill=white,line width=.8pt] %s circle (.12);" % P(B0), r"\fill[otOrange!85] %s circle (.15);" % P(B)]
    s += angle_droit(O, H, B)
    s += arc(O, H, B, V % (r"$\approx %s^\circ$" % fr(TR["3668_ang"], 1)), "otGreenDark", r=.75, dl=2.05)
    s += lseg(O, B, "1,2 m", 1, t=.55, d=.2)
    s += [r"\node[lab,anchor=east] at %s {%s};" % (P((-.18, H[1] / 2)), V % r"$OH = 1{,}2 - 0{,}3 = 0{,}9$ m"),
          r"\node[lab,anchor=east,text=otOrange!80!black] at %s {montée : $0{,}3$ m};" % P((-.2, (H[1] + B0[1]) / 2))]
    s += pt(O, "O", 160, d=.18) + pt(H, "H", 160, d=.2) + pt(B0, "B_0", 270, d=.2)
    s += [r"\node[lab,anchor=west] at %s {$B$};" % P((B[0] + .22, B[1]))]
    s += legende(.3, B0[1] - .55, r"$\cos(\text{angle}) = \dfrac{0{,}9}{1{,}2} = 0{,}75$")
    return figure(s)


FIGURES["tr3668_q5"] = pendule_30cm()


# ================================================================== 3669 Q4 : l'emplacement de 7 m
def emplacement():
    U = .95
    TR["3669_AH"] = 4.5 * math.cos(32 * DEG)
    ah = round(TR["3669_AH"], 2)
    xa, xz, xc = ah * U, (ah + 2) * U, 7 * U
    s = sol(-.3, xc + .4)
    s += [r"\draw[otMuted,line width=1pt,dash pattern=on 3pt off 2pt] %s -- %s;" % (P((xc, 0)), P((xc, 1.0)))]
    s += [r"\node[lab,anchor=south,text=otMuted] at %s {clôture};" % P((xc, 1.05))]
    s += [r"\draw[otNavy,line width=3pt] %s -- %s;" % (P((0, .25)), P((xa, .25))),
          r"\draw[otOrange!90!black,line width=3pt] %s -- %s;" % (P((xa, .25)), P((xz, .25)))]
    s += [r"\node[lab,anchor=south] at %s {$AH \approx %s$ m};" % (P((xa / 2, .38)), fr(ah, 2)),
          r"\node[lab,anchor=south,text=otOrange!80!black] at %s {zone libre $2$ m};" % P(((xa + xz) / 2, .38))]
    for y, x1, t, c in ((-.55, xz, r"$%s + 2 = %s$ m" % (fr(ah, 2), fr(ah + 2, 2)), "otGreenDark"),
                        (-1.35, xc, r"emplacement : $7$ m", "otMuted")):
        s += [r"\draw[cote,%s] %s -- %s;" % (c, P((0, y)), P((x1, y)))]
        s += [r"\node[lab,anchor=north,text=%s] at %s {%s};" % (c, P((x1 / 2, y - .12)), t)]
    s += pt((0, 0), "H", 135, d=.18)
    s += legende(xc / 2, -2.0, r"$%s$ m $< 7$ m : le toboggan tient" % fr(ah + 2, 2))
    return figure(s)


FIGURES["tr3669_q4"] = emplacement()
