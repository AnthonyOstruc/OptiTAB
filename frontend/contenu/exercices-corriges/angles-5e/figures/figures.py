# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les angles (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/angles-5e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont exactes : chaque angle est tracé avec la mesure de l'énoncé
(les droites « presque parallèles » de l'exercice 5 font vraiment 2° d'écart,
le rectangle de l'exercice 8 est construit à partir de ses deux angles).
../verifier.py remesure les angles dessinés à partir des coordonnées.
"""
from math import atan2, cos, degrees, radians, sin, tan

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"


def f2(x):
    return f"{x:.3f}"


def P(p):
    return f"({f2(p[0])},{f2(p[1])})"


def add(p, a, d):
    return (p[0] + d * cos(radians(a)), p[1] + d * sin(radians(a)))


def direction(p, q):
    return degrees(atan2(q[1] - p[1], q[0] - p[0])) % 360


def ecart(a1, a2):
    """Angle balayé de la direction a1 à la direction a2, sens direct (0 à 360)."""
    return (a2 - a1) % 360


def secteur(O, a1, a2, r, coul, remplir=True):
    a2 = a1 + ecart(a1, a2)
    t = []
    if remplir:
        t.append(rf"\fill[{coul}!16] {P(O)} -- {P(add(O, a1, r))} arc[start angle={a1:.3f}, end angle={a2:.3f}, radius={r:.3f}] -- cycle;")
    t.append(rf"\draw[{coul}, line width=0.9pt] {P(add(O, a1, r))} arc[start angle={a1:.3f}, end angle={a2:.3f}, radius={r:.3f}];")
    return t


def etiquette(O, a1, a2, R, txt, coul, decal=0.0, font=""):
    m = a1 + ecart(a1, a2) / 2 + decal
    f = f", font={font}" if font else ""
    return rf"\node[text={coul}, inner sep=1pt{f}] at {P(add(O, m, R))} {{{txt}}};"


def deg(v):
    return rf"${v}^{{\circ}}$"


def angle_droit(O, a1, s=0.24, coul=NAVY):
    p1, p3 = add(O, a1, s), add(O, a1 + 90, s)
    p2 = add(p1, a1 + 90, s)
    return rf"\draw[{coul}, line width=0.6pt] {P(p1)} -- {P(p2)} -- {P(p3)};"


def trait(p, q, style="geoTrait"):
    return rf"\draw[{style}] {P(p)} -- {P(q)};"


def droite(p, a, l1, l2, style="geoTrait"):
    return trait(add(p, a + 180, l1), add(p, a, l2), style)


def point(p, nom, a, d=0.3, marque=True):
    t = []
    if marque:
        t.append(rf"\fill[otNavy] {P(p)} circle (1.5pt);")
    t.append(rf"\node[text=otInk, inner sep=1pt] at {P(add(p, a, d))} {{${nom}$}};")
    return t


def nom_libre(p, txt, coul="otInk", font=""):
    f = f", font={font}" if font else ""
    return rf"\node[text={coul}, inner sep=1pt{f}] at {P(p)} {{{txt}}};"


def surligne(points, coul="otGreen!35"):
    return rf"\draw[{coul}, line width=5pt, line cap=round, line join=round] " + " -- ".join(P(p) for p in points) + ";"


def codage(p, q, n=1, t=0.5, coul=NAVY):
    m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    a = direction(p, q)
    out = []
    for k in range(n):
        c = add(m, a, (k - (n - 1) / 2) * 0.09)
        out.append(trait(add(c, a + 90, 0.11), add(c, a - 90, 0.11), f"{coul}, line width=0.7pt"))
    return out


def legende(x, y, lignes, font=PETIT, ancre="north"):
    return rf"\node[anchor={ancre}, align=center, text=otInk, font={font}, inner sep=1pt] at ({f2(x)},{f2(y)}) {{{r' \\ '.join(lignes)}}};"


def assembler(*parties):
    t = [r"\begin{tikzpicture}"]
    for p in parties:
        t += p
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 1 : demi-droites [Ox), [Oy), [Oz), [Ot) ; x, O, t alignés ; [Oz) ⟂ (xt)
# ---------------------------------------------------------------------------
EX1 = {"x": 0.0, "y": 35.0, "z": 90.0, "t": 180.0}


def ex1(corrige):
    O = (0.0, 0.0)
    ang, lig, lab = [], [], []
    if corrige:
        ang += secteur(O, 35, 180, 1.7, ORANGE, remplir=False)
        lab.append(etiquette(O, 35, 180, 2.12, deg(145), ORANGE))
        ang += secteur(O, 35, 90, 0.9, VERT)
        lab.append(etiquette(O, 35, 90, 1.27, deg(55), VERT))
    ang += secteur(O, 0, 35, 0.9, NAVY)
    lab.append(etiquette(O, 0, 35, 1.33, deg(35), NAVY))
    ang.append(angle_droit(O, 90))
    lig.append(trait((-3.0, 0), (3.0, 0)))
    lig.append(trait(O, add(O, 35, 3.0)))
    lig.append(trait(O, add(O, 90, 2.75)))
    lab.append(nom_libre((3.22, 0), "$x$"))
    lab.append(nom_libre((-3.22, 0), "$t$"))
    lab.append(nom_libre(add(O, 35, 3.22), "$y$"))
    lab.append(nom_libre(add(O, 90, 2.97), "$z$"))
    lab += point(O, "O", 270, 0.3)
    return assembler(ang, lig, lab)


# ---------------------------------------------------------------------------
# Exercice 2 : (d1) // (d2), sécante (Δ) ; GEB = 63°
# ---------------------------------------------------------------------------
EX4_PHI = 63.0


def ex4_points():
    F = (0.0, 0.0)
    E = add(F, EX4_PHI, 2.4)
    return {
        "E": E, "F": F,
        "A": add(E, 180, 2.3), "B": add(E, 0, 1.6),
        "C": add(F, 180, 2.0), "D": add(F, 0, 1.8),
        "G": add(E, EX4_PHI, 1.2), "H": add(F, EX4_PHI + 180, 1.2),
    }


def ex4(corrige):
    Q = ex4_points()
    E, F = Q["E"], Q["F"]
    ang, lig, lab = [], [], []
    ang += secteur(E, 0, EX4_PHI, 0.6, NAVY)
    lab.append(etiquette(E, 0, EX4_PHI, 1.0, deg(63), NAVY))
    if corrige:
        ang += secteur(F, 0, EX4_PHI, 0.6, VERT)                       # EFD
        lab.append(etiquette(F, 0, EX4_PHI, 1.0, deg(63), VERT))
        ang += secteur(E, 180, EX4_PHI + 180, 0.6, VERT)               # AEF
        lab.append(etiquette(E, 180, EX4_PHI + 180, 1.0, deg(63), VERT))
        ang += secteur(E, EX4_PHI + 180, 360, 0.5, ORANGE)             # BEF
        lab.append(etiquette(E, EX4_PHI + 180, 360, 0.95, deg(117), ORANGE))
        ang += secteur(F, EX4_PHI, 180, 0.5, ORANGE)                   # CFE
        lab.append(etiquette(F, EX4_PHI, 180, 0.95, deg(117), ORANGE))
    lig.append(droite(E, 0, 3.0, 2.6))
    lig.append(droite(F, 0, 2.6, 3.0))
    lig.append(trait(add(F, EX4_PHI + 180, 1.75), add(E, EX4_PHI, 1.75)))
    for n in "AB":
        lab += point(Q[n], n, 90, 0.3)
    for n in "CD":
        lab += point(Q[n], n, 270, 0.3)
    lab += point(Q["G"], "G", EX4_PHI - 90, 0.3)
    lab += point(Q["H"], "H", EX4_PHI + 90, 0.3)
    lab += point(E, "E", 121.5, 0.36, marque=False)
    lab += point(F, "F", 301.5, 0.36, marque=False)
    lab.append(nom_libre((E[0] + 2.3, E[1] + 0.32), "$(d_1)$"))
    lab.append(nom_libre((F[0] + 2.6, F[1] + 0.32), "$(d_2)$"))
    lab.append(nom_libre(add(add(E, EX4_PHI, 1.55), EX4_PHI + 90, 0.4), r"$(\Delta)$"))
    return assembler(ang, lig, lab)


# ---------------------------------------------------------------------------
# Exercice 3 : quatre triangles
# ---------------------------------------------------------------------------
def tri_abc(base=3.0):
    A, B = (0.0, 0.0), (base, 0.0)
    ac = base * sin(radians(68)) / sin(radians(65))
    return {"A": A, "B": B, "C": add(A, 47, ac)}


def tri_def():
    return {"D": (0.0, 0.0), "E": (3.0, 0.0), "F": (0.0, 3.0 * tan(radians(34)))}


def tri_ghi():
    return {"H": (0.0, 0.0), "I": (2.0, 0.0), "G": (1.0, 1.0 / tan(radians(20)))}


def tri_pqr():
    return {"Q": (0.0, 0.0), "R": (1.8, 0.0), "P": (0.9, 0.9 * tan(radians(72)))}


def decale(V, ox, oy):
    return {k: (p[0] + ox, p[1] + oy) for k, p in V.items()}


def coin(V, n):
    """Directions des deux côtés issus du sommet n, dans le sens direct."""
    autres = [k for k in V if k != n]
    a1, a2 = direction(V[n], V[autres[0]]), direction(V[n], V[autres[1]])
    if ecart(a1, a2) > 180:
        a1, a2 = a2, a1
    return a1, a2


def dist_etiquette(a1, a2):
    demi = radians(ecart(a1, a2) / 2)
    return max(0.6, 0.27 / sin(demi) + 0.16)


def triangle(V, marques, droits=(), codes=(), remplir="otSky"):
    """marques : {sommet: (texte, couleur)} ; droits : sommets à angle droit."""
    ang, lig, lab = [], [], []
    pts = list(V.values())
    ang.append(rf"\fill[{remplir}] " + " -- ".join(P(p) for p in pts) + " -- cycle;")
    for n, (txt, coul) in marques.items():
        a1, a2 = coin(V, n)
        if n in droits:
            continue
        r = 0.42
        ang += secteur(V[n], a1, a2, r, coul)
        lab.append(etiquette(V[n], a1, a2, dist_etiquette(a1, a2), txt, coul, font=PETIT))
    for n in droits:
        a1, _ = coin(V, n)
        ang.append(angle_droit(V[n], a1))
    lig.append(r"\draw[geoTrait] " + " -- ".join(P(p) for p in pts) + " -- cycle;")
    for p, q in codes:
        lig += codage(V[p], V[q])
    gx = sum(p[0] for p in pts) / 3
    gy = sum(p[1] for p in pts) / 3
    for n, p in V.items():
        a = degrees(atan2(p[1] - gy, p[0] - gx))
        lab.append(nom_libre(add(p, a, 0.3), f"${n}$"))
    return ang, lig, lab


def quatre_triangles(corrige):
    q = ("$?$", ORANGE)
    g = lambda v: (deg(v), VERT)
    d = lambda v: (deg(v), NAVY)
    T = [
        (decale(tri_abc(), 0.0, 3.55), {"A": d(47), "B": d(68), "C": g(65) if corrige else q}, (), ()),
        (decale(tri_def(), 4.5, 3.55), {"D": d(90), "E": d(34), "F": g(56) if corrige else q}, ("D",), ()),
        (decale(tri_ghi(), 0.5, 0.0), {"G": d(40), "H": g(70) if corrige else q, "I": g(70) if corrige else q}, (),
         (("G", "H"), ("G", "I"))),
        (decale(tri_pqr(), 5.1, 0.0), {"Q": d(72), "R": g(72) if corrige else q, "P": g(36) if corrige else q}, (),
         (("P", "Q"), ("P", "R"))),
    ]
    ang, lig, lab = [], [], []
    for V, m, dr, co in T:
        a, l, b = triangle(V, m, dr, co)
        ang += a
        lig += l
        lab += b
    return assembler(ang, lig, lab)


def angle_plat():
    V = tri_abc(3.6)
    A, B, C = V["A"], V["B"], V["C"]
    ang, lig, lab = [], [], []
    ang.append(rf"\fill[otSky] {P(A)} -- {P(B)} -- {P(C)} -- cycle;")
    ca, cb = direction(C, A), direction(C, B)
    ang += secteur(A, 0, 47, 0.5, NAVY)
    lab.append(etiquette(A, 0, 47, 0.95, deg(47), NAVY, font=PETIT))
    ang += secteur(B, direction(B, C), 180, 0.5, VERT)
    lab.append(etiquette(B, direction(B, C), 180, 0.85, deg(68), VERT, font=PETIT))
    ang += secteur(C, ca, cb, 0.5, ORANGE)
    lab.append(etiquette(C, ca, cb, 0.92, deg(65), ORANGE, font=PETIT))
    ang += secteur(C, 180, ca, 0.5, NAVY)
    lab.append(etiquette(C, 180, ca, 0.9, deg(47), NAVY, font=PETIT))
    ang += secteur(C, cb, 360, 0.5, VERT)
    lab.append(etiquette(C, cb, 360, 0.9, deg(68), VERT, font=PETIT))
    lig.append(trait((C[0] - 2.4, C[1]), (C[0] + 3.4, C[1]), "geoAide"))
    lig.append(rf"\draw[geoTrait] {P(A)} -- {P(B)} -- {P(C)} -- cycle;")
    lab.append(nom_libre((A[0] - 0.28, A[1] - 0.12), "$A$"))
    lab.append(nom_libre((B[0] + 0.28, B[1] - 0.12), "$B$"))
    lab.append(nom_libre((C[0], C[1] + 0.32), "$C$"))
    lab.append(rf"\node[anchor=south east, text={VERT}, font={PETIT}, inner sep=1pt] at ({f2(C[0] + 3.4)},{f2(C[1] + 0.08)}) {{parallèle à $(AB)$}};")
    lab.append(legende(1.8, -0.5, [r"$\widehat{A} + \widehat{C} + \widehat{B} = 47^{\circ} + 65^{\circ} + 68^{\circ} = 180^{\circ}$"], font=TXT))
    return assembler(ang, lig, lab)


def angles_95_90():
    K, L = (0.0, 0.0), (2.6, 0.0)
    ang, lig, lab = [], [], []
    ang += secteur(K, 0, 95, 0.5, NAVY)
    lab.append(etiquette(K, 0, 95, 0.88, deg(95), NAVY))
    ang.append(angle_droit(L, 90))
    lab.append(nom_libre((L[0] - 0.62, 0.55), deg(90), NAVY))
    lig.append(trait(K, L))
    lig.append(trait(K, add(K, 95, 2.0)))
    lig.append(trait(L, add(L, 90, 2.0)))
    lig.append(trait(add(K, 95, 2.0), add(K, 95, 2.7), "geoAide"))
    lig.append(trait(add(L, 90, 2.0), add(L, 90, 2.7), "geoAide"))
    lab += point(K, "K", 225, 0.3)
    lab += point(L, "L", 315, 0.3)
    lab.append(legende(1.3, -0.45, [r"les deux côtés s’écartent :", r"ils ne se coupent jamais"], font=PETIT))
    return assembler(ang, lig, lab)


# ---------------------------------------------------------------------------
# Exercice 4 : rectangle ABCD, E sur [DC], DAE = 28°, EBC = 34°
# ---------------------------------------------------------------------------
RECT_H = 4.0


def rectangle_points():
    e = RECT_H * tan(radians(28))
    L = e + RECT_H * tan(radians(34))
    return {"A": (0.0, 0.0), "B": (L, 0.0), "C": (L, RECT_H), "D": (0.0, RECT_H), "E": (e, RECT_H)}


def rectangle(mode):
    """mode : 'enonce', 'z' (DEA et EAB) ou 'final'."""
    Q = rectangle_points()
    A, B, C, D, E = (Q[k] for k in "ABCDE")
    aAE, aBE, aEA, aEB = direction(A, E), direction(B, E), direction(E, A), direction(E, B)
    ang, lig, lab = [], [], []
    ang.append(rf"\fill[otSky] {P(A)} -- {P(B)} -- {P(C)} -- {P(D)} -- cycle;")
    if mode == "z":
        ang.append(surligne([D, E, A, B]))
    ang += secteur(A, aAE, 90, 1.1, NAVY)
    lab.append(etiquette(A, aAE, 90, 1.7, deg(28), NAVY))
    ang += secteur(B, 90, aBE, 0.95, NAVY)
    lab.append(etiquette(B, 90, aBE, 1.5, deg(34), NAVY))
    if mode == "z":
        ang += secteur(E, 180, aEA, 0.55, VERT)
        lab.append(etiquette(E, 180, aEA, 0.95, deg(62), VERT))
        ang += secteur(A, 0, aAE, 0.55, VERT)
        lab.append(etiquette(A, 0, aAE, 0.95, deg(62), VERT))
    if mode == "final":
        ang += secteur(E, 180, aEA, 0.45, VERT)
        lab.append(etiquette(E, 180, aEA, 0.8, deg(62), VERT))
        ang += secteur(E, aEA, aEB, 0.45, ORANGE)
        lab.append(etiquette(E, aEA, aEB, 0.8, deg(62), ORANGE))
        ang += secteur(E, aEB, 360, 0.45, VERT)
        lab.append(etiquette(E, aEB, 360, 0.8, deg(56), VERT))
        ang += secteur(A, 0, aAE, 0.55, ORANGE)
        lab.append(etiquette(A, 0, aAE, 0.95, deg(62), ORANGE))
        ang += secteur(B, aBE, 180, 0.55, VERT)
        lab.append(etiquette(B, aBE, 180, 0.95, deg(56), VERT))
    ang.append(angle_droit(D, 270))
    ang.append(angle_droit(C, 180))
    lig.append(rf"\draw[geoTrait] {P(A)} -- {P(B)} -- {P(C)} -- {P(D)} -- cycle;")
    lig.append(trait(A, E))
    lig.append(trait(B, E))
    if mode == "final":
        lig += codage(A, B, 2)
        lig += codage(B, E, 2)
    lab.append(nom_libre((A[0] - 0.25, A[1] - 0.25), "$A$"))
    lab.append(nom_libre((B[0] + 0.25, B[1] - 0.25), "$B$"))
    lab.append(nom_libre((C[0] + 0.25, C[1] + 0.25), "$C$"))
    lab.append(nom_libre((D[0] - 0.25, D[1] + 0.25), "$D$"))
    lab += point(E, "E", 90, 0.3)
    return assembler(ang, lig, lab)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Les angles};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Adjacents, opposés", "Alternes-internes", "Droites parallèles", "Somme des angles"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # à droite : deux parallèles coupées par une sécante, angles correspondants
    F = (6.15, 1.05)
    E = add(F, 60, 2.3)
    for p in (E, F):
        t += secteur(p, 0, 60, 0.5, "otGreenDark")
    t.append(trait((4.95, E[1]), (8.55, E[1]), "otNavy, line width=1.2pt"))
    t.append(trait((4.95, F[1]), (8.55, F[1]), "otNavy, line width=1.2pt"))
    t.append(trait(add(F, 240, 0.65), add(E, 60, 0.65), "otNavy, line width=1.2pt"))
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "demi-droites-ox-oy-oz-ot-angle-35-degres": ex1(False),
    "angles-complementaires-et-supplementaires-calcules": ex1(True),
    "droites-paralleles-secante-angle-63-degres": ex4(False),
    "droites-paralleles-angles-calcules-63-et-117": ex4(True),
    "quatre-triangles-angles-a-calculer": quatre_triangles(False),
    "somme-des-angles-triangle-parallele-angle-plat": angle_plat(),
    "quatre-triangles-angles-calcules": quatre_triangles(True),
    "angles-95-et-90-degres-cotes-qui-ne-se-coupent-pas": angles_95_90(),
    "rectangle-abcd-point-e-angles-28-et-34-degres": rectangle("enonce"),
    "rectangle-angles-alternes-internes-62-degres": rectangle("z"),
    "rectangle-triangle-abe-isocele-angles-calcules": rectangle("final"),
    "carte-exercices-angles-5e": carte(),
}
