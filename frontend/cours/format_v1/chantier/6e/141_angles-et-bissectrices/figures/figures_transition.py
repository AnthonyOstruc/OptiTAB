# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, pol(), direc(),
deg(), vert(), legende(), horloge() et données D3483 du chapitre). Chaque arc qui porte une mesure est enregistré
par Fig.arc(val=…) et recalculé par verif_141_origine.py ; les autres valeurs sont dans TRX (verif_transition_141)."""
TRX = {}


# ============================================================== COURS
def cours_reperes():
    F = Fig("cours_reperes")
    O = (0.0, 0.0)
    L = 2.6
    X = pol(O, L, 0)
    F.seg(pol(O, L, 180), X)
    for t in (45, 135):
        F.seg(O, pol(O, L, t), "otMuted,line width=.7pt,dash pattern=on 3pt off 2pt")
        F.nom(pol(O, L, t), deg(t), t, 0.1, "otMuted")
    F.seg(O, pol(O, L, 90), "otMuted,line width=.7pt,dash pattern=on 3pt off 2pt")
    F.droit(O, 0, 90, 0.24, GR)
    F.nom(pol(O, L, 90), deg(90), 90, 0.1, "otMuted")
    F.nom(X, deg(0), 0, 0.1, "otMuted")
    F.nom(pol(O, L, 180), deg(180), 180, 0.1, "otMuted")
    Y = pol(O, L + 0.3, 50)
    F.seg(O, Y, "otOrange!90!black,line width=1.2pt")
    F.arc(O, X, Y, 0.8, deg(50), 1, OR, val=50, lr=1.25, am=20)
    F.pt(O, "O", 270, 0.16)
    legende(F, (0, -0.45), r"un peu plus que $45^{\circ}$ : environ $50^{\circ}$")
    TRX["cours_reperes"] = (45 < 50 < 90)
    return F.code()


cours_reperes()


# ============================================================== CORRIGÉS
def tr3482_q1_corrige():
    F = Fig("tr3482_q1_corrige")
    O = (0.0, 0.0)
    A, B = pol(O, 2.9, 0), pol(O, 2.9, 35)
    F.seg(O, pol(O, 3.3, 0), "rep")
    F.seg(O, pol(O, 3.3, 35), "rep")
    F.arc(O, A, B, 0.7, None, 1, VE, op=.22)
    F.pt(O, "O", 200, 0.16, coul=OR, tc=OR)
    F.pt(A, "A", 270, 0.14)
    F.pt(B, "B", 125, 0.14)
    F.texte((-0.3, -0.35), "sommet", "north east", "txt", OR)
    F.texte(pol(O, 3.5, 0), r"côté $[OA)$", "west", "txt", VE)
    F.texte(pol(O, 3.5, 35), r"côté $[OB)$", "west", "txt", VE)
    TRX["3482_q1"] = ("O", "[OA)", "[OB)")
    return F.code()


def tr3482_q4_corrige():
    F = Fig("tr3482_q4_corrige")
    L = 1.3
    # quart de tour
    O1 = (0.0, 0.0)
    F.seg(O1, pol(O1, L, 0))
    F.seg(O1, pol(O1, L, 90))
    F.arc(O1, pol(O1, L, 0), pol(O1, L, 90), 0.55, None, 1, VE, val=90, op=.2)
    F.droit(O1, 0, 90, 0.2, VE)
    legende(F, (0.5, -0.35), r"quart de tour : $90^{\circ}$", VE)
    # demi-tour
    O2 = (4.0, 0.0)
    F.seg(pol(O2, L, 180), pol(O2, L, 0))
    F.arc(O2, pol(O2, L, 0), pol(O2, L, 180), 0.55, None, 1, VE, val=180, op=.2)
    legende(F, (4.0, -0.35), r"demi-tour : $180^{\circ}$", VE)
    # tour complet
    O3 = (7.6, 0.0)
    F.seg(O3, pol(O3, L, 0))
    F.add(r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] %s arc (5:355:.55);" % (VE, F.P(pol(O3, 0.55, 5))))
    F.add(r"\fill[%s,opacity=.2] %s circle (.55);" % (VE, F.P(O3)))
    legende(F, (7.6, -0.75), r"tour complet : $360^{\circ}$", VE)
    for o in (O1, O2, O3):
        F.pt(o)
    TRX["3482_q4"] = (360 / 4, 360 / 2, 360)
    return F.code()


def tr3483_q3_corrige():
    F = Fig("tr3483_q3_corrige")
    O = (0.0, 0.0)
    oA, oB = D3483["A"][2], D3483["B"][2]
    X = pol(O, 3.0, 0)
    YB = pol(O, 3.0, oB)
    YA = pol(O, 3.0, oA)
    F.seg(O, X)
    F.seg(O, YB)
    F.seg(O, YA, "otOrange!90!black,line width=1pt,dash pattern=on 4pt off 2.5pt")
    F.arc(O, X, YA, 0.8, None, 1, OR, val=oA, op=.18)
    F.arc(O, X, YB, 1.25, None, 1, VE, val=oB, op=.0, plein=False)
    F.pt(O, "B", 225, 0.16)
    F.texte(pol(O, 3.15, oA), r"calque de $\widehat{A}$", "west", "txt", OR)
    F.texte(pol(O, 3.15, oB), r"côté de $\widehat{B}$", "south west", "txt", NA)
    legende(F, (1.5, -0.3), r"le côté du calque tombe à l'intérieur : $\widehat{A} < \widehat{B}$", VE)
    TRX["3483_q3"] = oA < oB
    return F.code()


def tr3483_q5_corrige():
    F = Fig("tr3483_q5_corrige")
    O = (0.0, 0.0)
    X = pol(O, 3.0, 0)
    F.seg(O, X)
    mes = {"A": D3483["A"][2], "B": D3483["B"][2], "C": D3483["C"][2], "D": D3483["D"][2]}
    rangs = [(mes["A"], r"$\widehat{A} = \widehat{C}$", OR, 0.7), (mes["B"], r"$\widehat{B}$", VE, 1.15),
             (mes["D"], r"$\widehat{D}$", NA, 1.6)]
    for t, lab, c, r in rangs:
        Y = pol(O, 3.0, t)
        F.seg(O, Y, "%s,line width=1pt" % c)
        F.arc(O, X, Y, r, None, 1, c, val=t, plein=False)
        F.texte(pol(O, 3.15, t), lab, "south west" if t < 90 else "south east", "lab", c)
    F.pt(O)
    legende(F, (0.2, -0.3), r"$\widehat{A} = \widehat{C} < \widehat{B} < \widehat{D}$", VE)
    TRX["3483_q5"] = mes["A"] == mes["C"] < mes["B"] < mes["D"]
    return F.code()


def tr3485_q5_corrige():
    F = Fig("tr3485_q5_corrige")
    S = (0.0, 0.0)
    U = pol(S, 3.0, 0)
    V = pol(S, 3.0, 110)
    F.seg(S, U)
    F.seg(S, V)
    F.seg(S, pol(S, 2.4, 90), "otMuted,line width=.7pt,dash pattern=on 3pt off 2pt")
    F.droit(S, 0, 90, 0.24, GR)
    F.arc(S, U, V, 0.75, vert(deg(110)), 1, VE, val=110, lr=1.25, am=45, op=.2)
    F.pt(S, "S", 270, 0.16)
    F.bout(U, 0, "$u$")
    F.bout(V, 110, "$v$")
    F.texte(pol(S, 2.5, 90), "angle droit", "south west", "txt", "otMuted")
    legende(F, (1.3, -0.4), r"plus ouvert qu'un angle droit : obtus, donc pas $70^{\circ}$", RG)
    TRX["3485_q5"] = 110 > 90 > 70
    return F.code()


def tr3488_q4_corrige():
    F = Fig("tr3488_q4_corrige")
    O = (0.0, 0.0)
    X = pol(O, 3.1, 0)
    F.seg(O, X)
    lst = [(32, "RST"), (72, "KLM"), (132, "EFG"), (166, "UVW")]
    for i, (t, n) in enumerate(lst):
        Y = pol(O, 3.1, t)
        F.seg(O, Y, "%s,line width=1pt" % (VE if i % 2 == 0 else NA))
        F.arc(O, X, Y, 0.55 + 0.42 * i, None, 1, VE if i % 2 == 0 else NA, val=t, plein=False)
        F.texte(pol(O, 3.25, t), r"$\widehat{%s} = %d^{\circ}$" % (n, t),
                "south west" if t < 90 else ("south east" if t < 150 else "east"), "lab", VE if i % 2 == 0 else NA)
    F.pt(O)
    legende(F, (0.4, -0.3), r"$32 < 72 < 132 < 166$", VE)
    TRX["3488_q4"] = [t for t, _ in lst] == sorted(t for t, _ in lst)
    return F.code()


def tr3491_q4_corrige():
    F = Fig("tr3491_q4_corrige")
    O = (0.0, 0.0)
    X, Y = pol(O, 3.0, 0), pol(O, 3.0, 134)
    Z = pol(O, 3.2, 67)
    F.seg(O, X)
    F.seg(O, Y)
    F.seg(O, Z, "aide")
    F.arc(O, X, Z, 0.7, None, 1, VE, val=67, marques=1, op=.2)
    F.arc(O, Z, Y, 0.7, None, 1, VE, val=67, marques=1, op=.2)
    F.egaux((O, X, Z), (O, Z, Y))
    F.add(r"\draw[%s,line width=1pt,-{Stealth[length=2.2mm]}] %s arc (5:129:2.4);" % (OR, F.P(pol(O, 2.4, 5))))
    F.texte(pol(O, 2.55, 30), r"on plie : $[Ox)$ vient sur $[Oy)$", "south west", "txt", OR)
    F.bout(X, 0, "$x$")
    F.bout(Y, 134, "$y$")
    F.bout(Z, 67, "$z$", VE)
    F.texte(pol(O, 1.6, 80), "pli", "east", "txt", VE)
    F.pt(O, "O", 270, 0.35)
    TRX["3491_q4"] = (134 / 2, 67 + 67)
    return F.code()


def tr3494_q4_corrige():
    F = Fig("tr3494_q4_corrige")
    O = (0.0, 0.0)
    L = 2.9
    P = {k: pol(O, L, t) for k, t in (("A", 0), ("B", 42), ("C", 105), ("E", 180))}
    F.seg(P["E"], P["A"])
    F.seg(O, P["B"])
    F.seg(O, P["C"])
    F.arc(O, P["A"], P["B"], 0.6, deg(42), 1, OR, val=42, lr=1.0)
    F.arc(O, P["B"], P["E"], 1.35, vert(deg(138)), 1, VE, val=138, lr=1.75, am=125, plein=False)
    F.aligne(P["E"], O, P["A"])
    for k, t in (("A", 0), ("B", 42), ("C", 105), ("E", 180)):
        F.pt(P[k])
        F.nom(P[k], "$%s$" % k, t + (90 if k in ("A", "E") else 0), 0.16 if k in ("A", "E") else 0.12)
    F.pt(O, "O", 270, 0.16)
    legende(F, (0, -0.45), r"$180 - 42 = 138$ et $63 + 75 = 138$", VE)
    TRX["3494_q4"] = (180 - 42, 63 + 75)
    return F.code()


def tr3497_q5_corrige():
    F = Fig("tr3497_q5_corrige")
    O = (0.0, 0.0)
    for t in (30, 120):
        F.seg(pol(O, 2.2, t + 180), pol(O, 2.2, t))
    for t in (30, 120, 210, 300):
        F.droit(O, t, t + 90, 0.26, VE)
    F.pt(O, "O", 255, 0.6)
    legende(F, (0, -2.25), r"$360 \div 4 = 90$ : quatre angles droits", VE)
    TRX["3497_q5"] = 360 / 4
    return F.code()


def _cadran(F, c, R):
    F.add(r"\fill[otSky] %s circle (%s);" % (F.P(c), f(R)))
    F.add(r"\draw[geoTrait] %s circle (%s);" % (F.P(c), f(R)))
    for m in range(60):
        t = 90 - 6 * m
        L = 0.2 if m % 5 == 0 else 0.09
        F.seg(pol(c, R, t), pol(c, R - L, t), "geoTrait,line width=%s" % (".9pt" if m % 5 == 0 else ".4pt"))
    for k in range(1, 13):
        F.texte(pol(c, R - 0.47, 90 - 30 * k), str(k), "center", "heure")


def tr3500_q1_corrige():
    F = Fig("tr3500_q1_corrige")
    c = (0.0, 0.0)
    R = 1.9
    _cadran(F, c, R)
    M12 = pol(c, R - 0.72, 90)
    F.seg(c, M12, "otNavy,line width=1.6pt")
    cas = [(1, 30, VE, 0.42), (3, 90, OR, 0.62), (6, 180, NA, 0.82)]
    for k, w, col, r in cas:
        P = pol(c, R - 0.72, 90 - 30 * k)
        F.seg(c, P, "%s,line width=1pt,dash pattern=on 3pt off 2pt" % col)
        F.arc(c, P, M12, r, None, 1, col, val=w, plein=False)
    F.add(r"\fill[otNavy] %s circle (2.4pt);" % F.P(c))
    for i, (txt, col) in enumerate(((r"$5$ min : $30^{\circ}$", VE), (r"$15$ min : $90^{\circ}$ (droit)", OR),
                                    (r"$30$ min : $180^{\circ}$ (plat)", NA), (r"$1$ h : $360^{\circ}$ (plein)", "otInk"))):
        F.texte((R + 0.35, 0.9 - 0.55 * i), txt, "west", "lab", col)
    TRX["3500_q1"] = [360 // 12 * m // 5 for m in (5, 15, 30, 60)]
    return F.code()


def tr3500_q2_corrige():
    F = Fig("tr3500_q2_corrige")
    R = 1.45
    for x, h, txt, lab in ((0.0, 3, "", r"$3$ h : $90^{\circ}$, droit"),
                           (3.45, 6, "", r"$6$ h : $180^{\circ}$, plat"),
                           (6.9, 12, None, r"midi : $0^{\circ}$, nul")):
        horloge(F, (x, 0), h, R=R, arc_txt=txt, corr=True)
        legende(F, (x, -R - 0.15), lab, VE)
    TRX["3500_q2"] = [min(30 * h % 360, 360 - 30 * h % 360) for h in (3, 6, 12)]
    return F.code()


def tr3502_q5_corrige():
    F = Fig("tr3502_q5_corrige")
    O = (0.0, 0.0)
    L = 2.8
    X, Yp, Z, Z2 = pol(O, L, 0), pol(O, L, 180), pol(O, L, 64), pol(O, L, 244)
    F.seg(Yp, X)
    F.seg(O, Z)
    F.seg(O, Z2, "aide")
    F.arc(O, X, Z, 0.7, deg(64), 1, OR, val=64, marques=1, lr=1.15)
    F.arc(O, Yp, Z2, 0.7, vert(deg(64)), 1, VE, val=64, marques=1, lr=1.15)
    F.egaux((O, X, Z), (O, Yp, Z2))
    F.aligne(Yp, O, X)
    F.aligne(Z, O, Z2)
    F.bout(X, 0, "$x$")
    F.bout(Yp, 180, "$y$")
    F.bout(Z, 64, "$z$")
    F.bout(Z2, 244, "$z'$", VE)
    F.pt(O, "O", 330, 0.22)
    legende(F, (0, -3.1), r"opposés par le sommet : même mesure", VE)
    TRX["3502_q5"] = (64, (244 - 180) % 360)
    return F.code()


for _fn in (tr3482_q1_corrige, tr3482_q4_corrige, tr3483_q3_corrige, tr3483_q5_corrige, tr3485_q5_corrige,
            tr3488_q4_corrige, tr3491_q4_corrige, tr3494_q4_corrige, tr3497_q5_corrige, tr3500_q1_corrige,
            tr3500_q2_corrige, tr3502_q5_corrige):
    _fn()
