# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, quad(),
angles_droits(), ticks_cotes(), noms_quad(), rect_pts(), pol(), lerp(), dist(), direc(), mesure_angle(), cm(), vert(),
legende() et DONNEES des exercices). Les longueurs, angles et symétries sont recontrôlés dans
verif_transition_143.py (TRX)."""
TRX = {}


def _sens(F, p, q, coul, style=None):
    """Côté [pq] avec une petite flèche au milieu (sens du parcours)."""
    F.seg(p, q, style or "%s,line width=1.1pt" % coul)
    F.add(r"\draw[%s,line width=1.1pt,-{Stealth[length=2.2mm]}] %s -- %s;"
          % (coul, F.P(lerp(p, q, 0.42)), F.P(lerp(p, q, 0.58))))


def _carte(F, x, y, w, lignes, titre):
    """Fiche de données (énoncé) : un titre et des lignes, sans réponse."""
    h = 0.55 * (len(lignes) + 1) + 0.25
    F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=4pt] %s rectangle %s;"
          % (F.Q((x, y)), F.Q((x + w, y + h))))
    F.texte((x + w / 2, y + h - 0.4), titre, "center", "txt", NA, reel=False)
    for i, t in enumerate(lignes):
        F.texte((x + w / 2, y + h - 0.95 - 0.55 * i), t, "center", "lab", "otInk", reel=False)


def _axe(F, p, q, t=0.25):
    F.seg(lerp(p, q, -t), lerp(p, q, 1 + t), "repTir")


# ============================================================== COURS
def cours_nommer():
    k = 0.62
    F = Fig(k)
    A, B, C, D = (0.0, 0.0), (4.4, -0.3), (5.2, 2.5), (1.0, 2.9)
    F.fill([A, B, C, D])
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        _sens(F, p, q, VE)
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (2.6 * k, -0.75), vert(r"$ABCD$ : on suit le contour"))
    dx = 7.0
    A2, B2, C2, D2 = [(p[0] + dx, p[1]) for p in (A, B, C, D)]
    F.poly([A2, B2, C2, D2], "pointille")
    for p, q in ((A2, B2), (B2, D2), (D2, C2), (C2, A2)):
        _sens(F, p, q, RG)
    noms_quad(F, [A2, B2, C2, D2], "ABCD")
    legende(F, ((2.6 + dx) * k, -0.75), r"\textcolor{otRed!85!black}{$ABDC$ : le tracé se croise}")
    TRX["cours_nommer"] = ("ABCD", "ABDC")
    return F.code()


def cours_paralleles_rect():
    F = Fig(0.75)
    A, B, C, D = rect_pts(0, 0, 5, 3)
    quad(F, [A, B, C, D])
    for p, q in ((A, D), (B, C)):
        F.seg(lerp(p, q, -0.35), lerp(p, q, 1.35), "rep")
    F.droit(A, B, D, 0.22, OR)
    F.droit(B, A, C, 0.22, OR)
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (2.5 * 0.75, -1.35 * 0.75), r"$(AD) \perp (AB)$ et $(BC) \perp (AB)$, donc $(AD) \mathbin{//} (BC)$", VE)
    TRX["cours_paralleles_rect"] = (D[0] - A[0], C[0] - B[0])
    return F.code()


def cours_perimetre_rect():
    F = Fig(0.6)
    P, Q, R, S = rect_pts(0, 0, 7, 4)
    quad(F, [P, Q, R, S])
    angles_droits(F, [P, Q, R, S])
    g = (3.5, 2)
    F.lcote(P, Q, cm(7), g, coul=OR)
    F.lcote(S, R, cm(7), g, coul=OR)
    F.lcote(Q, R, cm(4), g, coul=VE)
    F.lcote(P, S, cm(4), g, coul=VE)
    noms_quad(F, [P, Q, R, S], "PQRS")
    legende(F, (3.5 * 0.6, -0.8), r"$7 + 4 + 7 + 4 = 2 \times (7 + 4) = 22$ cm", VE)
    TRX["cours_perimetre_rect"] = 2 * (7 + 4)
    return F.code()


def cours_quadrillage():
    k = 0.55
    F = Fig(k)
    F.add(r"\draw[grille,step=%s] %s grid %s;" % (f(k), F.P((-1, -1)), F.P((6, 5))))
    A, B, C, D = (0, 0), (3, 1), (4, 4), (1, 3)
    F.fill([A, B, C, D], "otGreen!18")
    F.poly([A, B, C, D], "rep")
    F.seg((0, -0.25), (3, -0.25), OR + ",line width=.9pt,-{Stealth[length=1.6mm]}")
    F.seg((3.25, 0), (3.25, 1), OR + ",line width=.9pt,-{Stealth[length=1.6mm]}")
    F.texte((1.5, -0.35), r"$3$", "north", "lab", OR)
    F.texte((3.35, 0.5), r"$1$", "west", "lab", OR)
    for p in (A, B, C, D):
        F.pt(p, None, coul=VE)
    legende(F, (2.5 * k, -1.2 * k), r"chaque côté : $3$ carreaux et $1$ carreau", VE)
    TRX["cours_quadrillage"] = sorted({round(dist(p, q), 9) for p, q in ((A, B), (B, C), (C, D), (D, A))})
    return F.code()


FIGURES["cours_nommer"] = cours_nommer()
FIGURES["cours_paralleles_rect"] = cours_paralleles_rect()
FIGURES["cours_perimetre_rect"] = cours_perimetre_rect()
FIGURES["cours_quadrillage"] = cours_quadrillage()


# ============================================================== ÉNONCÉS (données seules)
def tr3769_enonce():
    F = Fig(1.0)
    _carte(F, 0, 0, 3.6, [r"$AB = 6$ cm", r"$BC = 4$ cm"], r"rectangle $ABCD$")
    TRX["3769_enonce"] = (6, 4)
    return F.code()


def tr3770_enonce():
    F = Fig(1.0)
    _carte(F, 0, 0, 3.6, [r"côté : $4{,}5$ cm"], r"carré $ABCD$")
    TRX["3770_enonce"] = 4.5
    return F.code()


FIGURES["tr3769_enonce"] = tr3769_enonce()
FIGURES["tr3770_enonce"] = tr3770_enonce()


# ============================================================== CORRIGÉS
def tr3776_q1_corrige():
    k = 0.85
    F = Fig(k)
    pts = [E6, F6, G6, H6]
    quad(F, pts, "rep")
    noms_quad(F, pts, "EFGH")
    legende(F, (2.6 * k, -0.45), vert(r"les côtés $[EF]$, $[FG]$, $[GH]$, $[HE]$"))
    TRX["3776_q1"] = 4
    return F.code()


def tr3776_q4_corrige():
    k = 0.85
    F = Fig(k)
    F.fill([E6, F6, G6, H6])
    for p, q in ((F6, G6), (G6, H6), (H6, E6), (E6, F6)):
        _sens(F, p, q, VE)
    noms_quad(F, [E6, F6, G6, H6], "EFGH")
    F.pt(F6, None, coul=OR)
    legende(F, (2.6 * k, -0.45), vert(r"départ en $F$ : $F$, $G$, $H$, $E$, on referme sur $F$"))
    TRX["3776_q4"] = "FGHE"
    return F.code()


def tr3768_q4_corrige():
    F = Fig(1.0)
    pts = DONNEES["ex3768"]["f6"]
    quad(F, pts)
    angles_droits(F, pts, OR)
    F.tick(pts[0], pts[1], 1, NA)
    F.tick(pts[1], pts[2], 1, NA)
    F.tick(pts[2], pts[3], 1, VE)
    F.tick(pts[3], pts[0], 1, VE)
    g = centre(*pts)
    legende(F, (g[0], min(p[1] for p in pts) - 0.3), vert(r"côtés opposés égaux : les quatre côtés sont égaux"))
    TRX["3768_q4"] = (round(dist(pts[0], pts[1]), 9), round(dist(pts[2], pts[3]), 9), round(dist(pts[1], pts[2]), 9))
    return F.code()


def tr3768_q5_corrige():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otSky,fill opacity=.5,draw=otNavy,line width=.9pt] (0,0) ellipse (2.4 and 1.35);")
    F.add(r"\filldraw[fill=otOrange!20,fill opacity=.5,draw=otOrange!90!black,line width=.9pt] (2.6,0) ellipse (2.4 and 1.35);")
    F.texte((-1.1, 0.0), "rectangles", "center", "txt", NA, reel=False)
    F.texte((3.7, 0.0), "losanges", "center", "txt", OR, reel=False)
    F.add(r"\filldraw[fill=otGreen!35,draw=otGreenDark,line width=.8pt] (1.05,-.25) rectangle (1.55,.25);")
    F.texte((1.3, -0.45), "carrés", "north", "txt", VE, reel=False)
    TRX["3768_q5"] = "carré = rectangle et losange"
    return F.code()


def tr3778_q2_corrige():
    F = Fig(0.6)
    pts = rect_pts(0, 0, 5, 3)
    quad(F, pts)
    angles_droits(F, pts)
    F.lcote(pts[0], pts[1], cm(5), (2.5, 1.5), coul=RG)
    F.lcote(pts[1], pts[2], cm(3), (2.5, 1.5), coul=RG)
    legende(F, (2.5 * 0.6, -0.75), r"\textcolor{otRed!85!black}{rectangle, mais pas carré : $5 \neq 3$}")
    TRX["3778_q2"] = (5, 3)
    return F.code()


def tr3778_q5_corrige():
    k = 0.6
    F = Fig(k)
    R = rect_pts(0, 0, 5, 3)
    quad(F, R)
    _axe(F, lerp(R[0], R[1], 0.5), lerp(R[3], R[2], 0.5), 0.2)
    _axe(F, lerp(R[0], R[3], 0.5), lerp(R[1], R[2], 0.5), 0.12)
    legende(F, (2.5 * k, -0.6 * k - 0.25), vert(r"rectangle : $2$ axes"))
    C = rect_pts(7.2, 0, 3, 3)
    quad(F, C)
    _axe(F, lerp(C[0], C[1], 0.5), lerp(C[3], C[2], 0.5), 0.2)
    _axe(F, lerp(C[0], C[3], 0.5), lerp(C[1], C[2], 0.5), 0.2)
    _axe(F, C[0], C[2], 0.15)
    _axe(F, C[1], C[3], 0.15)
    legende(F, (8.7 * k, -0.6 * k - 0.25), vert(r"carré : $4$ axes"))
    TRX["3778_q5"] = (2, 4)
    return F.code()


def tr3769_q4_corrige():
    k = 0.6
    F = Fig(k)
    d = DONNEES["ex3769"]
    A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    quad(F, [A, B, C, D])
    for p, q in ((A, D), (B, C)):
        F.seg(lerp(p, q, -0.3), lerp(p, q, 1.3), "rep")
    F.droit(A, B, D, 0.22, OR)
    F.droit(B, A, C, 0.22, OR)
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (3 * k, -1.2 * k - 0.15), vert(r"deux perpendiculaires à $(AB)$ : parallèles"))
    TRX["3769_q4"] = (abs(D[0] - A[0]) < 1e-12, abs(C[0] - B[0]) < 1e-12)
    return F.code()


def tr3769_q5_corrige():
    k = 0.55
    F = Fig(k)
    d = DONNEES["ex3769"]
    A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    quad(F, [A, B, C, D])
    angles_droits(F, [A, B, C, D])
    g = (3, 2)
    F.lcote(A, B, cm(6), g, coul=OR)
    F.lcote(D, C, cm(6), g, coul=OR)
    F.lcote(B, C, cm(4), g, coul=VE)
    F.lcote(A, D, cm(4), g, coul=VE)
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (3 * k, -0.8), r"$6 + 4 + 6 + 4 = 20$ cm", VE)
    TRX["3769_q5"] = dist(A, B) + dist(B, C) + dist(C, D) + dist(D, A)
    return F.code()


def tr3771_q1_corrige():
    k = 0.5
    F = Fig(k)
    d = DONNEES["ex3771"]
    R, S, T, U = d["R"], d["S"], d["T"], d["U"]
    F.cercle(R, 4, "rayon")
    F.cercle(T, 4, "repTir")
    F.seg(R, T)
    F.pt(R, "R", 180, d=0.2)
    F.pt(T, "T", 0, d=0.2)
    F.pt(U, "U", 90, coul=VE, d=0.3)
    F.pt(S, "S", 270, coul=VE, d=0.3)
    legende(F, (3 * k, -4.3 * k), r"$U$ et $S$ sont à $4$ cm de $R$ et à $4$ cm de $T$", VE)
    TRX["3771_q1"] = (round(dist(R, U), 9), round(dist(T, U), 9), round(dist(R, S), 9), round(dist(T, S), 9))
    return F.code()


def tr3771_q5_corrige():
    k = 0.6
    F = Fig(k)
    d = DONNEES["ex3771"]
    R, S, T, U = d["R"], d["S"], d["T"], d["U"]
    quad(F, [R, S, T, U])
    ticks_cotes(F, [R, S, T, U])
    _axe(F, R, T, 0.12)
    _axe(F, S, U, 0.15)
    F.pt(R, "R", 145, d=0.2)
    F.pt(T, "T", 35, d=0.2)
    F.pt(U, "U", 25, d=0.22)
    F.pt(S, "S", 335, d=0.22)
    legende(F, (3 * k, -3.4 * k - 0.2), vert(r"les axes : $(RT)$ et $(SU)$"))
    TRX["3771_q5"] = abs((T[0] - R[0]) * (U[0] - S[0]) + (T[1] - R[1]) * (U[1] - S[1])) < 1e-9
    return F.code()


def tr3770_q5_corrige():
    k = 0.6
    F = Fig(k)
    R = rect_pts(0, 0, 6, 3)
    quad(F, R)
    angles_droits(F, R)
    _axe(F, lerp(R[0], R[1], 0.5), lerp(R[3], R[2], 0.5), 0.2)
    _axe(F, lerp(R[0], R[3], 0.5), lerp(R[1], R[2], 0.5), 0.1)
    g = (3, 1.5)
    F.lcote(R[3], R[2], cm(6), g, coul=OR, t=0.25)
    F.lcote(R[1], R[2], cm(3), g, coul=OR, t=0.22)
    legende(F, (3 * k, -0.6 * k - 0.2), r"$18 \div 2 = 9$ ; $9 - 6 = 3$ : rectangle de $6$ cm sur $3$ cm, $2$ axes", VE)
    TRX["3770_q5"] = (18 / 2 - 6, 2 * (6 + 3))
    return F.code()


def tr3773_q3_corrige():
    k = 0.75
    F = Fig(k)
    d = DONNEES["ex3773"]
    A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    quad(F, [A, B, C, D])
    F.seg(lerp(A, B, -0.1), B, "geoTrait,line width=1.1pt")
    F.seg(lerp(D, C, -0.15), lerp(D, C, 1.4), "geoTrait,line width=1.1pt")
    F.seg(lerp(A, D, -0.1), lerp(A, D, 1.25), "rep")
    F.droit(A, B, D, 0.22, OR)
    F.droit(D, A, C, 0.22, VE)
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (3 * k, -0.75), vert(r"$(AD) \perp (AB)$ et $(AB) \mathbin{//} (DC)$, donc $(AD) \perp (DC)$"))
    TRX["3773_q3"] = round(mesure_angle(D, A, C), 9)
    return F.code()


def tr3773_q5_corrige():
    k = 0.75
    F = Fig(k)
    d = DONNEES["ex3773"]
    A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    quad(F, [A, B, C, D])
    F.droit(A, B, D, 0.22)
    F.droit(D, A, C, 0.22)
    F.angle(B, A, C, 0.6, r"$\approx 56^{\circ}$", coul=RG, plein=True, lr=1.15)
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (3 * k, -0.45), r"\textcolor{otRed!85!black}{l'angle en $B$ n'est pas droit : pas un rectangle}")
    TRX["3773_q5"] = round(mesure_angle(B, A, C))
    return F.code()


def tr3779_q1_corrige():
    k = 0.7
    F = Fig(k)
    A, B = (0.0, 0.0), (5.0, 0.0)
    D = (0.0, 3.0)
    F.seg(A, B)
    F.seg((0.0, -0.8), (0.0, 4.0), RG + ",line width=1.1pt")
    F.droit(A, B, D, 0.22)
    F.pt(A, "A", 225, d=0.17)
    F.pt(B, "B", 315, d=0.17)
    F.pt(D, "D", 180, d=0.2)
    F.texte((0.25, 3.9), r"perpendiculaire à $(AB)$ par $D$ : c'est $(AD)$", "north west", "txt", RG)
    legende(F, (2.5 * k, -0.9 * k - 0.1), r"étape 4 : on retombe sur la même droite, $C$ ne peut pas être placé", RG)
    TRX["3779_q1"] = (D[0] - A[0] == 0)
    return F.code()


def tr3779_q4_corrige():
    k = 0.7
    F = Fig(k)
    d = DONNEES["ex3779"]
    E, Fp, G, H, K = d["E"], d["F"], d["G"], d["H"], d["K"]
    F.cercle(K, d["r"], "compas")
    quad(F, [E, Fp, G, H])
    angles_droits(F, [E, Fp, G, H])
    F.seg(E, G, "repTir")
    F.seg(Fp, H, "repTir")
    noms_quad(F, [E, Fp, G, H], "EFGH")
    F.pt(K, "K", 0, coul=VE, d=0.25)
    for (p, txt) in (((2.0, -0.25), "1"), ((4.4, 2.0), "2"), ((2.0, 4.25), "3"), ((3.3, 1.55), "4"), ((-1.25, 2.0), "5")):
        F.add(r"\node[circle,draw=otOrange!90!black,fill=white,inner sep=1pt,text=otOrange!90!black,font=\footnotesize] at %s {%s};"
              % (F.P(p), txt))
    legende(F, (2.0 * k, -1.45), r"1 $[EF]$ ; 2 perpendiculaires ; 3 $[HG]$ ; 4 diagonales et $K$ ; 5 cercle", OR)
    TRX["3779_q4"] = all(abs(dist(K, p) - d["r"]) < 1e-12 for p in (E, Fp, G, H))
    return F.code()


def tr3775_q1_corrige():
    k = 0.7
    F = Fig(k)
    for i, (m, c) in enumerate(((40, OR), (20, VE))):
        y = -i * 0.8
        L = m / 5
        F.seg((0, y), (L, y), c + ",line width=1.4pt")
        for t in range(int(L) + 1):
            F.seg((t, y - 0.1), (t, y + 0.1), c + ",line width=.6pt")
        F.texte((-0.15, y), r"$%d$ m" % m, "east", "lab", NA)
        F.texte((L + 0.15, y), r"$%d \div 5 = %d$ cm" % (m, m // 5), "west", "lab", c)
    F.texte((0, 0.35), r"$1$ cm sur le plan $= 5$ m", "south west", "txt", "otMuted")
    TRX["3775_q1"] = (40 // 5, 20 // 5)
    return F.code()


def tr3775_q4_corrige():
    k = 0.7
    F = Fig(k)
    d = DONNEES["ex3775"]
    A, B, C, D, P, H = d["A"], d["B"], d["C"], d["D"], d["P"], d["H"]
    quad(F, [A, B, C, D])
    F.seg(P, H, "rep")
    F.droit(H, B, P, 0.2, VE)
    noms_quad(F, [A, B, C, D], "ABCD")
    F.pt(P, "P", 90, coul=OR, d=0.2)
    F.pt(H, "H", 270, coul=VE, d=0.2)
    F.texte((P[0] + 0.15, P[1] / 2), r"$\approx 2{,}9$ cm", "west", "lab", VE)
    legende(F, (4 * k, -0.75), r"$2{,}9 \times 5 = 14{,}5$ : environ $14{,}5$ m", VE)
    TRX["3775_q4"] = round(P[1], 1)
    return F.code()


def _jardin(F, d):
    A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    quad(F, [A, B, C, D], fill="otGreen!10")
    F.poly([d["I"], d["J"], d["K"], d["L"]], "geoTrait")
    noms_quad(F, [A, B, C, D], "ABCD")


def tr3774_q3_corrige():
    k = 0.5
    F = Fig(k)
    d = DONNEES["ex3774"]
    _jardin(F, d)
    _axe(F, d["I"], d["K"], 0.12)
    F.seg(d["I"], d["J"], OR + ",line width=1.2pt")
    F.seg(d["I"], d["L"], OR + ",line width=1.2pt")
    F.tick(d["I"], d["J"], 1, OR)
    F.tick(d["I"], d["L"], 1, OR)
    for n, a in (("I", 300), ("K", 60), ("J", 0), ("L", 180)):
        F.pt(d[n], n, a, coul=VE if n in "IK" else OR, d=0.2)
    legende(F, (4 * k, -0.6), vert(r"axe $(IK)$ : $J$ va en $L$, donc $IJ = IL$"))
    TRX["3774_q3"] = (2 * d["I"][0] - d["J"][0], d["J"][1]) == d["L"]
    return F.code()


def tr3774_q4_corrige():
    k = 0.5
    F = Fig(k)
    d = DONNEES["ex3774"]
    _jardin(F, d)
    _axe(F, d["L"], d["J"], 0.1)
    F.seg(d["J"], d["I"], OR + ",line width=1.2pt")
    F.seg(d["J"], d["K"], OR + ",line width=1.2pt")
    F.tick(d["J"], d["I"], 2, OR)
    F.tick(d["J"], d["K"], 2, OR)
    for n, a in (("I", 270), ("K", 90), ("J", 30), ("L", 150)):
        F.pt(d[n], n, a, coul=VE if n in "LJ" else OR, d=0.22)
    legende(F, (4 * k, -0.6), vert(r"axe $(LJ)$ : $I$ va en $K$, donc $JI = JK$"))
    TRX["3774_q4"] = (d["I"][0], 2 * d["J"][1] - d["I"][1]) == d["K"]
    return F.code()


for _nom, _fn in (("tr3776_q1_corrige", tr3776_q1_corrige), ("tr3776_q4_corrige", tr3776_q4_corrige),
                  ("tr3768_q4_corrige", tr3768_q4_corrige), ("tr3768_q5_corrige", tr3768_q5_corrige),
                  ("tr3778_q2_corrige", tr3778_q2_corrige), ("tr3778_q5_corrige", tr3778_q5_corrige),
                  ("tr3769_q4_corrige", tr3769_q4_corrige), ("tr3769_q5_corrige", tr3769_q5_corrige),
                  ("tr3771_q1_corrige", tr3771_q1_corrige), ("tr3771_q5_corrige", tr3771_q5_corrige),
                  ("tr3770_q5_corrige", tr3770_q5_corrige), ("tr3773_q3_corrige", tr3773_q3_corrige),
                  ("tr3773_q5_corrige", tr3773_q5_corrige), ("tr3779_q1_corrige", tr3779_q1_corrige),
                  ("tr3779_q4_corrige", tr3779_q4_corrige), ("tr3775_q1_corrige", tr3775_q1_corrige),
                  ("tr3775_q4_corrige", tr3775_q4_corrige), ("tr3774_q3_corrige", tr3774_q3_corrige),
                  ("tr3774_q4_corrige", tr3774_q4_corrige)):
    FIGURES[_nom] = _fn()
