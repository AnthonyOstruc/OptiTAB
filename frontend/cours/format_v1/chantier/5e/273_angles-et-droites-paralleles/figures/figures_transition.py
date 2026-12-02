# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (mêmes outils : Fig, pol,
secteur, config, legende, ex2958_corrige…). Même géométrie que les figures des exercices, mais seuls les angles
utiles à la question sont dessinés. Chaque arc mesuré est enregistré dans DONNEES et recalculé par verif_273.
Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""


def _bas(F, y, txt, coul=VE):
    legende(F, (F_cx.get(F.ident, 0), y), txt, coul)


F_cx = {}


# ============================================================== 2959
def tr2959(nom, montre):
    F = Fig(nom)
    O = (0.0, 0.0)
    L = 2.5
    A, B, C, D = pol(O, L, 0), pol(O, L, 34), pol(O, L, 90), pol(O, L, 180)
    F.seg(D, A)
    F.seg(O, B)
    F.seg(O, C)
    F.droit(O, 90, 180)
    F.arc(O, A, B, 0.62, deg(34), 1, OR, lr=1.32, val=34)
    if montre == "BOC":
        F.arc(O, B, C, 0.62, vert(deg(56)), 1, VE, lr=1.3, val=56)
        legende(F, (0, -0.7), vert(r"$34^{\circ} + 56^{\circ} = 90^{\circ}$ : complémentaires"))
    else:
        F.arc(O, B, D, 1.0, vert(deg(146)), 2, VE, plein=False, lr=1.55, am=148, val=146)
        legende(F, (0, -0.7), vert(r"$34^{\circ} + 146^{\circ} = 180^{\circ}$ : supplémentaires"))
    F.pt(O, "O", 270, 0.18)
    for P, n, t in ((A, "A", 0), (B, "B", 34), (C, "C", 90), (D, "D", 180)):
        F.nom(P, "$%s$" % n, t, 0.1)
    return F.code()


tr2959("tr2959_q2", "BOC")
tr2959("tr2959_q3", "BOD")


def tr2959_q4():
    F = Fig("tr2959_q4")
    O1, L = (0.0, 0.0), 2.0
    F.seg(O1, pol(O1, L, 0))
    F.seg(O1, pol(O1, L, 90))
    F.seg(O1, pol(O1, L, 72))
    F.arc(O1, pol(O1, 1, 0), pol(O1, 1, 72), 0.45, deg(72), 1, OR, val=72)
    F.arc(O1, pol(O1, 1, 72), pol(O1, 1, 90), 0.8, vert(deg(18)), 1, VE, lr=2.3, am=81, val=18)
    legende(F, (1.0, -0.2), vert(r"complément : $90^{\circ} - 72^{\circ} = 18^{\circ}$"))
    O2 = (5.8, 0.0)
    F.seg(pol(O2, L, 180), pol(O2, L, 0))
    F.seg(O2, pol(O2, L, 72))
    F.arc(O2, pol(O2, 1, 0), pol(O2, 1, 72), 0.45, deg(72), 1, OR, val=72)
    F.arc(O2, pol(O2, 1, 72), pol(O2, 1, 180), 0.55, vert(deg(108)), 2, VE, lr=1.05, val=108)
    legende(F, (5.8, -0.2), vert(r"supplément : $180^{\circ} - 72^{\circ} = 108^{\circ}$"))
    F.pt(O1)
    F.pt(O2)
    return F.code()


tr2959_q4()


# ============================================================== 2957
def tr2957(nom, montre):
    F = Fig(nom)
    O = (0.0, 0.0)
    L = 2.4
    B, C, A, D = pol(O, L, 0), pol(O, L, 142), pol(O, L, 180), pol(O, L, 322)
    F.seg(A, B)
    F.seg(C, D)
    F.arc(O, C, A, 0.55, deg(38), 1, OR, val=38)
    if montre == "BOD":
        F.arc(O, D, B, 0.55, vert(deg(38)), 1, VE, val=38)
        legende(F, (0, -2.15), vert("opposés par le sommet : même mesure"))
    else:
        F.arc(O, A, D, 0.42, vert(deg(142)), 2, VE, lr=0.95, val=142)
        legende(F, (0, -2.15), vert(r"$180^{\circ} - 38^{\circ} = 142^{\circ}$"))
    F.pt(O)
    F.nom(O, "$O$", 40, 0.6)
    for P, n, t in ((A, "A", 180), (B, "B", 0), (C, "C", 142), (D, "D", 322)):
        F.nom(P, "$%s$" % n, t, 0.1)
    F.secantes(0, 142, "(AB)", "(CD)")
    return F.code()


tr2957("tr2957_q1", "BOD")
tr2957("tr2957_q2", "AOD")


def tr2957_q5():
    F = Fig("tr2957_q5")
    O = (0.0, 0.0)
    F.droite(O, 0, 2.0, 2.0)
    F.droite(O, 90, 1.6, 1.6)
    for t in (0, 90, 180, 270):
        F.droit(O, t, t + 90, coul=VE)
    F.pt(O, "O", 225, 0.5)
    legende(F, (0, -1.75), vert(r"quatre angles droits : droites perpendiculaires"))
    F.secantes(0, 90, "(AB)", "(CD)")
    return F.code()


tr2957_q5()

# ============================================================== 2958
ex2958_corrige([(VE, [("A", "bg", 3), ("A", "bd", 4), ("B", "hd", 5), ("B", "hg", 6)])], "tr2958_q1", interieur=True)
ex2958_corrige([(VE, [("A", "hd", 1), ("A", "bg", 3)]), (OR, [("A", "hg", 2), ("A", "bd", 4)]),
                (NA, [("B", "hd", 5), ("B", "bg", 7)]), (RG, [("B", "hg", 6), ("B", "bd", 8)])], "tr2958_q4")


# ============================================================== 2962
def tr2962(nom, arcs, texte):
    F = Fig(nom)
    ts = 62
    B = (0.0, 0.0)
    A = (2.5 / math.tan(math.radians(ts)), 2.5)
    M, N = (A[0] - 1.7, A[1]), (A[0] + 1.8, A[1])
    P, Q = (-1.8, 0.0), (1.7, 0.0)
    S, T = pol(A, 1.25, ts), pol(B, 1.25, ts + 180)
    config(F, A, B, 0, 0, ext_d=(2.25, 2.35), ext_e=(2.35, 2.25), ext_s=(1.75, 1.75))
    for (X, pos, v, coul) in arcs:
        X = A if X == "A" else B
        p, q = secteur(X, 0, ts, pos)
        txt = deg(v) if coul == OR else vert(deg(v))
        if v == 62:
            F.arc(X, p, q, 0.42, txt, 1, coul, val=62)
        else:
            F.arc(X, p, q, 0.36, txt, 2, coul, lr=0.85, val=118)
    F.paralleles(0, 0, "(d)", "(e)")
    for X, n, t in ((M, "M", 90), (N, "N", 90), (P, "P", 270), (Q, "Q", 270)):
        F.pt(X, n, t, 0.17)
    F.pt(S, "S", ts - 90, 0.17)
    F.pt(T, "T", ts - 90, 0.17)
    F.pt(A)
    F.nom(A, "$A$", 158, 0.75)
    F.pt(B)
    F.nom(B, "$B$", -22, 0.75)
    legende(F, (A[0] / 2, -1.75), texte)
    return F.code()


tr2962("tr2962_q1", [("A", "hg", 118, OR), ("A", "hd", 62, VE)], vert(r"$180^{\circ} - 118^{\circ} = 62^{\circ}$ (supplémentaires)"))
tr2962("tr2962_q3", [("A", "bg", 62, OR), ("B", "hd", 62, VE)], vert(r"alternes-internes, $(d) \parallel (e)$ : même mesure"))
tr2962("tr2962_q4", [("A", "hg", 118, OR), ("B", "hg", 118, VE)], vert(r"correspondants, $(d) \parallel (e)$ : même mesure"))


# ============================================================== 2974
def tr2974_q2():
    F = Fig("tr2974_q2")
    ts = 68
    B = (0.0, 0.0)
    A = (2.4 / math.tan(math.radians(ts)), 2.4)
    config(F, A, B, 0, 0, ext_d=(2.3, 2.5), ext_e=(2.3, A[0] + 2.5), ext_s=(1.2, 1.2))
    p, q = secteur(A, 0, ts, "bd")
    F.arc(A, p, q, 0.36, deg(112), 2, OR, lr=0.85, val=112)
    p, q = secteur(A, 0, ts, "bg")
    F.arc(A, p, q, 0.45, vert(deg(68)), 1, VE, val=68)
    F.pt(A, "A", 120, 0.2)
    F.pt(B, "B", 300, 0.2)
    legende(F, (A[0] / 2, -1.35), vert(r"$180^{\circ} - 112^{\circ} = 68^{\circ}$"))
    F.secantes(0, ts, "(d)", "(s)")
    return F.code()


tr2974_q2()


# ============================================================== 2965
def tr2965(nom, q4):
    F = Fig(nom)
    t = 34
    P, Q = (0.0, 0.0), (3.6, 0.0)
    A = (0.0, 1.0)
    B = (3.6, 1.0 + 3.6 * math.tan(math.radians(t)))
    D, E = (0.0, 2.5), (3.6, B[1] + 1.1)
    R = pol(B, 1.15, t)
    F.add(r"\fill[pattern=north east lines,pattern color=otMuted!70] (-0.9,-0.28) rectangle (5.0,0);")
    F.seg((-0.9, 0), (5.0, 0))
    F.bout((5.0, 0), 0, "$(s)$")
    F.seg(P, (0.0, 2.95))
    F.bout((0.0, 2.95), 90, "$(d)$")
    F.seg(Q, (3.6, E[1] + 0.45))
    F.bout((3.6, E[1] + 0.45), 90, "$(e)$")
    F.seg(pol(A, 0.8, t + 180), R, "geoTrait,line width=1.6pt")
    F.bout(R, t, "$(r)$")
    F.droit(P, 0, 90)
    F.droit(Q, 0, 90)
    if q4:
        F.arc(A, B, D, 0.5, deg(56), 1, OR, val=56)
        H = (2.3, 1.0)
        F.seg((-0.7, 1.0), H, "aide")
        F.bout((-0.7, 1.0), 180, vert("$(h)$"))
        F.droit(A, 0, 90, coul=VE)
        F.arc(A, H, B, 1.15, vert(deg(34)), 1, VE, lr=1.6, am=12, val=34)
        legende(F, (2.0, -0.4), vert(r"$90^{\circ} - 56^{\circ} = 34^{\circ}$"))
    else:
        F.arc(B, R, E, 0.5, deg(56), 1, OR, val=56)
        F.arc(B, E, A, 0.4, vert(deg(124)), 2, VE, lr=0.9, val=124)
        legende(F, (2.0, -0.4), vert(r"$180^{\circ} - 56^{\circ} = 124^{\circ}$"))
    F.paralleles(90, 90, "(d)", "(e)")
    for X, n, a in ((P, "P", 135), (Q, "Q", 135), (A, "A", 135), (B, "B", 340), (D, "D", 180), (E, "E", 0), (R, "R", t - 90)):
        F.pt(X, n, a, 0.2 if n == "B" else 0.18)
    return F.code()


tr2965("tr2965_q3", False)
tr2965("tr2965_q4", True)


# ============================================================== 2971
def tr2971(nom, montre):
    F = Fig(nom)
    angB, angC = 48, 67
    L = 5.0
    B, C = (0.0, 0.0), (L, 0.0)
    BA = L * math.sin(math.radians(angC)) / math.sin(math.radians(180 - angB - angC))
    A = pol(B, BA, angB)
    D, E = (A[0] - 2.0, A[1]), (A[0] + 1.7, A[1])
    F.fill([A, B, C], "otSky")
    F.seg((A[0] - 2.55, A[1]), (A[0] + 2.25, A[1]))
    F.bout((A[0] + 2.25, A[1]), 0, "$(d)$")
    F.add(r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (F.P(A), F.P(B), F.P(C)))
    if montre == "B":
        F.arc(B, C, A, 0.55, deg(48), 1, OR, val=48)
        F.arc(A, D, B, 0.5, vert(deg(48)), 1, VE, val=48)
        legende(F, (L / 2, -0.4), vert(r"alternes-internes, sécante $(AB)$ : $48^{\circ}$"))
    else:
        F.arc(C, A, B, 0.5, deg(67), 2, OR, lr=1.05, val=67)
        F.arc(A, C, E, 0.42, vert(deg(67)), 2, VE, lr=1.0, val=67)
        legende(F, (L / 2, -0.4), vert(r"alternes-internes, sécante $(AC)$ : $67^{\circ}$"))
    F.paralleles(0, 0, "(d)", "(BC)")
    for X, n, a in ((A, "A", 90), (B, "B", 225), (C, "C", 315), (D, "D", 90), (E, "E", 90)):
        F.pt(X, n, a, 0.18)
    return F.code()


tr2971("tr2971_q1", "B")
tr2971("tr2971_q2", "C")


# ============================================================== 2972
def tr2972(nom, montre):
    F = Fig(nom)
    h = 3.6
    A = (0.0, h)
    M = (2.4, h - 2.4 * math.tan(math.radians(42)))
    B = (M[0] - M[1] / math.tan(math.radians(31)), 0.0)
    Dp, Ep = (A[0] + 3.3, h), (B[0] + 3.3, 0.0)
    F.droite(A, 0, 1.3, 4.3)
    F.bout(pol(A, 4.3, 0), 0, "$(d)$")
    F.droite(B, 0, 1.3, 4.3)
    F.bout(pol(B, 4.3, 0), 0, "$(e)$")
    F.seg(A, M)
    F.seg(B, M)
    if montre == "AMB":
        F.arc(M, A, B, 0.55, vert(deg(73)), 1, VE, lr=1.05, val=73)
        legende(F, (1.5, -0.45), vert(r"$42^{\circ} + 31^{\circ} = 73^{\circ}$"))
    else:
        K = pol(M, 1.4, direc(A, M))
        F.seg(M, K)
        F.arc(M, A, B, 0.5, deg(73), 1, OR, lr=0.95, val=73)
        F.arc(M, B, K, 0.42, vert(deg(107)), 2, VE, lr=0.95, val=107)
        F.pt(K, "K", direc(A, M) - 90, 0.18)
        legende(F, (1.5, -0.45), vert(r"$180^{\circ} - 73^{\circ} = 107^{\circ}$"))
    F.paralleles(0, 0, "(d)", "(e)")
    F.pt(A, "A", 120, 0.18)
    F.pt(B, "B", 240, 0.18)
    F.pt(M, "M", 20, 0.22)
    F.pt(Dp, "D", 90, 0.17)
    F.pt(Ep, "E", 270, 0.17)
    return F.code()


tr2972("tr2972_q4", "AMB")
tr2972("tr2972_q5", "BMK")


# ============================================================== cours
def cours_types():
    F = Fig("cours_types")
    L = 1.0
    for x, nom, a, val in ((0.0, "aigu", 50, r"$< 90^{\circ}$"), (2.0, "droit", 90, r"$90^{\circ}$"),
                           (4.3, "obtus", 130, r"entre $90^{\circ}$ et $180^{\circ}$"), (6.8, "plat", 180, r"$180^{\circ}$")):
        O = (x, 0.0)
        F.seg(O, pol(O, L, 0))
        F.seg(O, pol(O, L, a))
        if a == 90:
            F.droit(O, 0, 90, coul=VE)
        else:
            F.arc(O, pol(O, 1, 0), pol(O, 1, a), 0.4, None, 1, VE, val=a)
        F.pt(O)
        F.add(r"\node[petit,text=otNavy,anchor=north,align=center] at %s {%s\\%s};" % (F.P((x + (0.5 if a < 180 else 0), -0.15)), nom, val))
    return F.code()


def cours_compl_suppl():
    F = Fig("cours_compl_suppl")
    O1, L = (0.0, 0.0), 2.0
    F.seg(O1, pol(O1, L, 0))
    F.seg(O1, pol(O1, L, 90))
    F.seg(O1, pol(O1, L, 28))
    F.droit(O1, 0, 90, s=0.2, coul=NA)
    F.arc(O1, pol(O1, 1, 0), pol(O1, 1, 28), 0.7, deg(28), 1, OR, lr=1.25, val=28)
    F.arc(O1, pol(O1, 1, 28), pol(O1, 1, 90), 0.5, vert(deg(62)), 1, VE, lr=0.95, val=62)
    F.add(r"\node[petit,text=otGreenDark,anchor=north,align=center] at (1,-0.15) {complémentaires :\\$28^{\circ} + 62^{\circ} = 90^{\circ}$};")
    O2 = (5.2, 0.0)
    F.seg(pol(O2, L, 180), pol(O2, L, 0))
    F.seg(O2, pol(O2, L, 28))
    F.arc(O2, pol(O2, 1, 0), pol(O2, 1, 28), 0.7, deg(28), 1, OR, lr=1.25, val=28)
    F.arc(O2, pol(O2, 1, 28), pol(O2, 1, 180), 0.45, vert(deg(152)), 2, VE, lr=0.95, val=152)
    F.add(r"\node[petit,text=otGreenDark,anchor=north,align=center] at (5.2,-0.15) {supplémentaires :\\$28^{\circ} + 152^{\circ} = 180^{\circ}$};")
    F.pt(O1)
    F.pt(O2)
    return F.code()


def cours_redaction():
    F = Fig("cours_redaction")
    for k, (t1, t2, c) in enumerate((("On sait que", "les données", NA), ("Or", "la propriété citée", OR),
                                     ("Donc", "la conclusion", VE))):
        x = k * 3.1
        F.add(r"\draw[%s,line width=.9pt,rounded corners=3pt,fill=white] (%s,-0.45) rectangle (%s,0.45);" % (c, f(x - 1.3), f(x + 1.3)))
        F.texte((x, 0.13), r"\textbf{%s}" % t1, "center", "lab", c)
        F.texte((x, -0.18), t2, "center", "petit", "otInk")
        if k < 2:
            F.add(r"\draw[otMuted,line width=.9pt,-{Stealth[length=2.2mm]}] (%s,0) -- (%s,0);" % (f(x + 1.35), f(x + 1.75)))
    return F.code()


def cours_pas_paralleles():
    F = Fig("cours_pas_paralleles")
    ts = 75
    B = (0.0, 0.0)
    A = pol(B, 2.3, ts)
    config(F, A, B, 0, -3, ext_d=(2.0, 2.3), ext_e=(2.0, 2.6), ext_s=(1.0, 1.0))
    p, q = secteur(A, 0, ts, "hd")
    F.arc(A, p, q, 0.45, deg(75), 1, OR, val=75)
    p, q = secteur(B, -3, ts, "hd")
    F.arc(B, p, q, 0.45, deg(78), 1, OR, val=78)
    F.secantes(0, -3, "(d)", "(e)")
    F.pt(A, "A", 135, 0.32)
    F.pt(B, "B", 225, 0.32)
    legende(F, (0.6, -1.35), r"correspondants : $75^{\circ} \neq 78^{\circ}$, donc $(d)$ et $(e)$ ne sont pas parallèles", OR)
    return F.code()


cours_types()
cours_compl_suppl()
cours_redaction()
cours_pas_paralleles()
