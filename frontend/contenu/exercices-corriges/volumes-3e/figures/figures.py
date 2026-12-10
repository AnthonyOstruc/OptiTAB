# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les volumes (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/volumes-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Rigueur des solides : chaque solide est une VRAIE projection orthogonale
(vue de trois quarts, d'un peu au-dessus : azimut PHI, élévation ELEV), la
même pour toute la page. Conséquences :
- les arêtes cachées sont calculées (une arête est cachée quand les deux faces
  qui la bordent tournent le dos à l'observateur) et dessinées en pointillés ;
- un cercle horizontal devient une ellipse de demi-axes r et r·sin(ELEV), une
  hauteur h devient h·cos(ELEV) : les proportions sont celles du solide ;
- les génératrices d'un cône touchent l'ellipse de base en ses points de
  TANGENCE (et non aux extrémités du grand axe) ; l'arc de base situé entre
  ces deux points, à l'arrière, est caché ;
- la moitié arrière de la base d'un cylindre et de l'équateur d'une boule est
  cachée ;
- dans une même figure, tous les solides sont à la même échelle, sauf mention
  écrite sur la figure (pyramide réelle et maquette de l'exercice 3).
../verifier.py relit les données ci-dessous et les compare à la page.

La page a 4 exercices : ex1_* (jardinières : pavé, cylindre, prisme droit),
ex2_* (chocolats : pyramide, cône, boule), ex3_* (agrandissement et réduction :
salle de concert en pyramide et maquette) et ex4_* (type brevet : cuve à lait).
"""
from fractions import Fraction as F
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_PAVE = (80, 20, 18)            # jardinière : longueur, largeur, hauteur intérieures (cm)
EX1_POT = (30, 25)                 # pot cylindrique : diamètre, hauteur intérieurs (cm)
EX1_ANGLE = (40, 30)               # jardinière d'angle : côtés de l'angle droit, hauteur (cm)
EX1_SAC = 25                       # sac de terreau (L)
EX2_PYR = (3, F(9, 2))             # chocolat pyramide : côté de la base carrée, hauteur (cm)
EX2_CONE = (3, 4)                  # chocolat cône : diamètre, hauteur (cm)
EX2_BOULE = 3                      # truffe : diamètre (cm)
EX2_BALLOTIN = 6                   # chocolats de chaque forme dans un ballotin
EX3_PYR = (24, 15)                 # salle de concert : côté de la base carrée, hauteur (m)
EX3_ECHELLE = 200                  # maquette au 1/200
EX3_PRESSE = 45                    # presse-papier : volume (cm³)
EX4_CUVE = (F(16, 10), F(15, 10))  # cuve à lait : diamètre, hauteur intérieurs (m)
EX4_VACHES, EX4_LAIT, EX4_JOURS = 45, 26, 2   # vaches, litres par vache et par jour, jours entre deux collectes
EX4_MAX = 90                       # % de la contenance à ne pas dépasser
EX4_VACHES2, EX4_K = 55, F(11, 10) # projet : 55 vaches ; nouvelle cuve agrandie de rapport 1,1

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
TITRE = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, ROUGE, MUET = "otNavy", "otGreenDark", "otOrange!85!black", "otRed", "otMuted"

# couleurs des faces (même lumière partout)
DESSUS, FACE_A, FACE_B = "otSky!60", "otSky", "otSky!88!otNavy"
CACHE = r"otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt"
BASE_VERTE = r"fill=otGreen, fill opacity=0.32"

# ---------------------------------------------------------------------------
# Projection et outils
# ---------------------------------------------------------------------------
PHI, ELEV = radians(-24), radians(25)
SP, CP = sin(PHI), cos(PHI)
SE, CE = sin(ELEV), cos(ELEV)
DVUE = (CE * SP, -SE, CE * CP)     # direction du regard (vers le fond de la scène)


def proj(p, s, o=(0.0, 0.0)):
    """Point de l'espace (x vers la droite, y vers le haut, z vers le fond) → point du dessin (cm)."""
    x, y, z = (float(v) for v in p)
    xr = x * CP - z * SP
    zr = x * SP + z * CP
    return (o[0] + s * xr, o[1] + s * (y * CE + zr * SE))


def f2(x):
    return f"{float(x):.3f}"


def c2(P):
    return f"({f2(P[0])},{f2(P[1])})"


def dec(x, d=2):
    """Nombre à la française, au plus d décimales, sans zéro inutile : 1{,}8 ; 86{,}4 ; 12."""
    s = f"{float(x):.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    s = s.replace(".", "{,}")
    ent, _, frac = s.partition("{,}")
    neg = ent.startswith("-")
    ent = ent.lstrip("-")
    if len(ent) > 3:
        ent = ent[:-3] + r"\," + ent[-3:]
    if len(ent) > 7:
        ent = ent[:-7] + r"\," + ent[-7:]
    return ("-" if neg else "") + ent + ("{,}" + frac if frac else "")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS_LEG, PAS_FRAC = 0.56, 1.0


def legende(t, x, y, lignes, police=LEG):
    """Lignes de texte (ancre nord-ouest) ; une ligne avec \\dfrac prend plus de place. Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS_LEG
    return y


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def moyenne(pts):
    n = len(pts)
    return tuple(sum(float(p[k]) for p in pts) / n for k in range(len(pts[0])))


ANCRES8 = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]


def ancre_vers(nx, ny):
    """Ancre d'un texte posé dans la direction (nx, ny) : le texte s'éloigne du point."""
    a = (degrees(atan2(ny, nx)) + 360 + 22.5) % 360
    return ANCRES8[int(a // 45)]


def cote(t, A, B, texte, d=0.3, ref=None, sens=1, coul="otInk", police=TXT, ecart=0.06):
    """Cote parallèle à [AB] (points du dessin), décalée de d du côté opposé à ref ; texte à côté de la flèche."""
    ux, uy = B[0] - A[0], B[1] - A[1]
    n = hypot(ux, uy)
    ux, uy = ux / n, uy / n
    nx, ny = -uy * sens, ux * sens
    if ref is not None:
        mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
        if (mx - ref[0]) * nx + (my - ref[1]) * ny < 0:
            nx, ny = -nx, -ny
    A1 = (A[0] + d * nx, A[1] + d * ny)
    B1 = (B[0] + d * nx, B[1] + d * ny)
    for P in (A, B):
        t.append(rf"\draw[otMuted!70, line width=0.4pt] {c2((P[0] + 0.07 * nx, P[1] + 0.07 * ny))} -- {c2((P[0] + (d + 0.08) * nx, P[1] + (d + 0.08) * ny))};")
    t.append(rf"\draw[cote] {c2(A1)} -- {c2(B1)};")
    M = ((A1[0] + B1[0]) / 2 + ecart * nx, (A1[1] + B1[1]) / 2 + ecart * ny)
    etiq(t, M[0], M[1], texte, ancre=ancre_vers(nx, ny), coul=coul, police=police)


def cote_verticale(t, x, ya, yb, texte, cote_texte="gauche", coul="otInk", police=TXT, guides=()):
    """Cote verticale en x entre les hauteurs ya et yb ; guides = points d'où partent des pointillés horizontaux."""
    for (gx, gy) in guides:
        t.append(rf"\draw[otMuted!80, line width=0.4pt, dash pattern=on 1pt off 1.5pt] ({f2(gx)},{f2(gy)}) -- ({f2(x + (0.08 if gx > x else -0.08))},{f2(gy)});")
    t.append(rf"\draw[cote] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")
    if cote_texte == "gauche":
        etiq(t, x - 0.08, (ya + yb) / 2, texte, ancre="east", coul=coul, police=police)
    else:
        etiq(t, x + 0.08, (ya + yb) / 2, texte, ancre="west", coul=coul, police=police)


# ---------------------------------------------------------------------------
# Solides
# ---------------------------------------------------------------------------
def polyedre(t, S, faces, s, o=(0.0, 0.0), base=None, remplir=True):
    """Polyèdre convexe : faces vues remplies, arêtes cachées en pointillés, arêtes vues en trait plein.
    base = indice d'une face à teinter en vert (vue par transparence si elle est cachée). Renvoie les points du dessin."""
    P = [proj(v, s, o) for v in S]
    centre = moyenne(S)
    N, devant = [], []
    for f in faces:
        p0, p1, p2 = (tuple(float(c) for c in S[i]) for i in f[:3])
        n = cross(sub(p1, p0), sub(p2, p0))
        if dot(n, sub(moyenne([S[i] for i in f]), centre)) < 0:
            n = tuple(-c for c in n)
        N.append(n)
        devant.append(dot(n, DVUE) < -1e-9)
    if remplir:
        for f, n, d in zip(faces, N, devant):
            if not d:
                continue
            nn = hypot(*n)
            if n[1] / nn > 0.7:
                coul = DESSUS
            elif n[0] / nn > 0.3:
                coul = FACE_B
            else:
                coul = FACE_A
            t.append(rf"\fill[{coul}] " + " -- ".join(c2(P[i]) for i in f) + " -- cycle;")
    if base is not None:
        t.append(rf"\fill[{BASE_VERTE}] " + " -- ".join(c2(P[i]) for i in faces[base]) + " -- cycle;")
    aretes = {}
    for i, f in enumerate(faces):
        for k in range(len(f)):
            a, b = f[k], f[(k + 1) % len(f)]
            aretes.setdefault((min(a, b), max(a, b)), []).append(i)
    cachees = sorted(e for e, fs in aretes.items() if not any(devant[i] for i in fs))
    vues = sorted(e for e, fs in aretes.items() if any(devant[i] for i in fs))
    for a, b in cachees:
        t.append(rf"\draw[{CACHE}] {c2(P[a])} -- {c2(P[b])};")
    for a, b in vues:
        t.append(rf"\draw[geoTrait] {c2(P[a])} -- {c2(P[b])};")
    return P, cachees


def pave(t, L, l, h, s, o=(0.0, 0.0), dessus_vert=False):
    """Pavé droit centré : longueur L (x), largeur l (z, vers le fond), hauteur h (y). Sommets 0-3 en bas, 4-7 en haut."""
    a, c = float(L) / 2, float(l) / 2
    S = [(-a, 0, -c), (a, 0, -c), (a, 0, c), (-a, 0, c), (-a, h, -c), (a, h, -c), (a, h, c), (-a, h, c)]
    faces = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    P, cachees = polyedre(t, S, faces, s, o)
    if dessus_vert:
        t.append(rf"\fill[{BASE_VERTE}] " + " -- ".join(c2(P[i]) for i in (4, 5, 6, 7)) + " -- cycle;")
    return P, cachees


def prisme_angle(t, c, h, s, o=(0.0, 0.0), dessus_vert=False):
    """Prisme droit dont la base est un triangle rectangle isocèle de côtés c, l'angle droit au fond à gauche (coin K).
    Sommets : F (devant), K (coin du fond), R (fond à droite), puis les mêmes en haut."""
    m = float(c) / 2
    S = [(-m, 0, -m), (-m, 0, m), (m, 0, m), (-m, h, -m), (-m, h, m), (m, h, m)]
    faces = [[0, 1, 2], [3, 4, 5], [0, 2, 5, 3], [0, 1, 4, 3], [1, 2, 5, 4]]
    P, cachees = polyedre(t, S, faces, s, o)
    if dessus_vert:
        t.append(rf"\fill[{BASE_VERTE}] " + " -- ".join(c2(P[i]) for i in (3, 4, 5)) + " -- cycle;")
    # angle droit en K' (vu dans le plan du dessus) : petit carré projeté
    e = 0.13 * float(c)
    K = S[4]
    Q1 = proj((K[0], h, K[2] - e), s, o)
    Q2 = proj((K[0] + e, h, K[2] - e), s, o)
    Q3 = proj((K[0] + e, h, K[2]), s, o)
    t.append(rf"\draw[otNavy, line width=0.6pt] {c2(Q1)} -- {c2(Q2)} -- {c2(Q3)};")
    return P, cachees


def pyramide(t, c, h, s, o=(0.0, 0.0), base_verte=False, hauteur=True):
    """Pyramide régulière à base carrée de côté c, de hauteur h. Sommets A, B (devant), C, D (fond), S ; O centre."""
    m = float(c) / 2
    S = [(-m, 0, -m), (m, 0, -m), (m, 0, m), (-m, 0, m), (0, h, 0)]
    faces = [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
    P, cachees = polyedre(t, S, faces, s, o, base=0 if base_verte else None)
    O = proj((0, 0, 0), s, o)
    if hauteur:
        t.append(rf"\draw[geoAide] {c2(P[4])} -- {c2(O)};")
        e = 0.11 * float(c)
        Q1, Q2, Q3 = proj((0, e * 1.2, 0), s, o), proj((0, e * 1.2, -e), s, o), proj((0, 0, -e), s, o)
        t.append(rf"\draw[otGreenDark, line width=0.55pt] {c2(Q1)} -- {c2(Q2)} -- {c2(Q3)};")
    return P, O, cachees


def ellipse_base(r, s):
    return float(r) * s, float(r) * s * SE


def cylindre(t, c, r, h, s, dessus_vert=False, remplir=True):
    """Cylindre d'axe vertical : centre de la base inférieure c (point du dessin). Renvoie (a, b, H)."""
    a, b = ellipse_base(r, s)
    H = float(h) * s * CE
    cx, cy = c
    if remplir:
        t.append(rf"\fill[{FACE_A}] ({f2(cx - a)},{f2(cy)}) -- ({f2(cx - a)},{f2(cy + H)}) arc[start angle=180, end angle=360, x radius={f2(a)}, y radius={f2(b)}] -- ({f2(cx + a)},{f2(cy)}) arc[start angle=0, end angle=-180, x radius={f2(a)}, y radius={f2(b)}] -- cycle;")
        t.append(rf"\fill[{DESSUS}] ({f2(cx)},{f2(cy + H)}) ellipse[x radius={f2(a)}, y radius={f2(b)}];")
    if dessus_vert:
        t.append(rf"\fill[{BASE_VERTE}] ({f2(cx)},{f2(cy + H)}) ellipse[x radius={f2(a)}, y radius={f2(b)}];")
    t.append(rf"\draw[{CACHE}] ({f2(cx + a)},{f2(cy)}) arc[start angle=0, end angle=180, x radius={f2(a)}, y radius={f2(b)}];")
    t.append(rf"\draw[geoTrait] ({f2(cx - a)},{f2(cy)}) arc[start angle=180, end angle=360, x radius={f2(a)}, y radius={f2(b)}];")
    t.append(rf"\draw[geoTrait] ({f2(cx - a)},{f2(cy)}) -- ({f2(cx - a)},{f2(cy + H)});")
    t.append(rf"\draw[geoTrait] ({f2(cx + a)},{f2(cy)}) -- ({f2(cx + a)},{f2(cy + H)});")
    t.append(rf"\draw[geoTrait] ({f2(cx)},{f2(cy + H)}) ellipse[x radius={f2(a)}, y radius={f2(b)}];")
    return a, b, H


def tangence_cone(a, b, H):
    """Angle paramétrique t0 des points de contact des génératrices (sommet à la hauteur H au-dessus du centre)."""
    assert H > b, "le sommet doit être hors de l'ellipse"
    return degrees(asin(b / H))


def cone(t, c, r, h, s, base_verte=False, hauteur=True):
    """Cône de révolution, sommet en haut, centre de la base c. Génératrices tangentes à l'ellipse de base."""
    a, b = ellipse_base(r, s)
    H = float(h) * s * CE
    cx, cy = c
    t0 = tangence_cone(a, b, H)
    T1 = (cx + a * cos(radians(t0)), cy + b * sin(radians(t0)))
    T2 = (cx - a * cos(radians(t0)), cy + b * sin(radians(t0)))
    # contrôle : (T1 - sommet) est bien tangent à l'ellipse en T1
    gx, gy = T1[0] - cx, T1[1] - (cy + H)
    nx, ny = (T1[0] - cx) / a ** 2, (T1[1] - cy) / b ** 2
    assert abs(gx * nx + gy * ny) < 1e-9
    Sm = (cx, cy + H)
    t.append(rf"\fill[{FACE_A}] {c2(Sm)} -- {c2(T1)} arc[start angle={t0:.4f}, end angle={-180 - t0:.4f}, x radius={f2(a)}, y radius={f2(b)}] -- cycle;")
    if base_verte:
        t.append(rf"\fill[{BASE_VERTE}] ({f2(cx)},{f2(cy)}) ellipse[x radius={f2(a)}, y radius={f2(b)}];")
    t.append(rf"\draw[{CACHE}] {c2(T1)} arc[start angle={t0:.4f}, end angle={180 - t0:.4f}, x radius={f2(a)}, y radius={f2(b)}];")
    t.append(rf"\draw[geoTrait] {c2(T1)} arc[start angle={t0:.4f}, end angle={-180 - t0:.4f}, x radius={f2(a)}, y radius={f2(b)}];")
    t.append(rf"\draw[geoTrait] {c2(T2)} -- {c2(Sm)} -- {c2(T1)};")
    if hauteur:
        t.append(rf"\draw[geoAide] {c2(Sm)} -- ({f2(cx)},{f2(cy)});")
    return a, b, H, Sm


def boule(t, c, r, s, rayon=False, coul_rayon=VERT):
    """Boule de centre c : contour (cercle), équateur (avant en trait plein, arrière caché)."""
    R = float(r) * s
    b = R * SE
    cx, cy = c
    t.append(rf"\fill[{FACE_A}] ({f2(cx)},{f2(cy)}) circle ({f2(R)});")
    t.append(rf"\draw[{CACHE}] ({f2(cx + R)},{f2(cy)}) arc[start angle=0, end angle=180, x radius={f2(R)}, y radius={f2(b)}];")
    t.append(rf"\draw[geoTrait] ({f2(cx - R)},{f2(cy)}) arc[start angle=180, end angle=360, x radius={f2(R)}, y radius={f2(b)}];")
    t.append(rf"\draw[geoTrait] ({f2(cx)},{f2(cy)}) circle ({f2(R)});")
    t.append(rf"\fill[otInk] ({f2(cx)},{f2(cy)}) circle (0.045);")
    if rayon:
        t.append(rf"\draw[{coul_rayon}, line width=1.1pt, dash pattern=on 3pt off 1.6pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx + R)},{f2(cy)});")
    return R, b


def diametre_dessous(t, cx, cy, a, b, texte, d=0.32, coul="otInk"):
    """Cote du diamètre sous une ellipse de base (centre cx, cy ; demi-axes a, b)."""
    y = cy - b - d
    for x in (cx - a, cx + a):
        t.append(rf"\draw[otMuted!70, line width=0.4pt] ({f2(x)},{f2(cy - 0.07)}) -- ({f2(x)},{f2(y - 0.08)});")
    t.append(rf"\draw[cote] ({f2(cx - a)},{f2(y)}) -- ({f2(cx + a)},{f2(y)});")
    etiq(t, cx, y - 0.06, texte, ancre="north", coul=coul)


def nom(t, x, y, texte, coul=NAVY):
    etiq(t, x, y, texte, ancre="north", coul=coul, police=TITRE)


def barre_h(t, x0, y, longueurs, couleurs, h=0.42, textes=None):
    """Barre horizontale découpée en segments (longueurs en cm du dessin)."""
    x = x0
    for k, (lg, coul) in enumerate(zip(longueurs, couleurs)):
        t.append(rf"\filldraw[fill={coul}!16, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + lg)},{f2(y + h)});")
        if textes and textes[k]:
            etiq(t, x + lg / 2, y + h / 2, textes[k], police=PETIT)
        x += lg
    return x


# ---------------------------------------------------------------------------
# Exercice 1 : jardinières (pavé, cylindre, prisme droit)
# ---------------------------------------------------------------------------
V_PAVE = EX1_PAVE[0] * EX1_PAVE[1] * EX1_PAVE[2]                 # 28 800 cm³
V_POT_PI = F(EX1_POT[0], 2) ** 2 * EX1_POT[1]                    # 5 625 (× π)
V_ANGLE = F(EX1_ANGLE[0] ** 2, 2) * EX1_ANGLE[1]                 # 24 000 cm³
V_TOTAL_L = (V_PAVE + float(V_POT_PI) * pi + V_ANGLE) / 1000     # ≈ 70,47 L
NB_SACS = -(-V_TOTAL_L // EX1_SAC)
assert (V_PAVE, V_POT_PI, V_ANGLE, NB_SACS) == (28800, 5625, 24000, 3)

S1 = 0.07      # cm du dessin pour 1 cm réel (énoncé : les trois récipients à la même échelle, sur deux figures)


def ex1_pave(t, s, o, cotes=True, dessus_vert=False):
    L, l, h = EX1_PAVE
    P, _ = pave(t, L, l, h, s, o, dessus_vert=dessus_vert)
    if cotes:
        ref = moyenne(P)
        cote(t, P[0], P[1], r"$80$ cm", d=0.28, ref=ref)
        cote(t, P[1], P[2], r"$20$ cm", d=0.28, ref=ref)
        cote(t, P[0], P[4], r"$18$ cm", d=0.28, ref=ref)
    return P


def ex1_pot(t, s, c, cotes=True, dessus_vert=False, hauteur_a_gauche=True):
    d, h = EX1_POT
    a, b, H = cylindre(t, c, F(d, 2), h, s, dessus_vert=dessus_vert)
    if cotes:
        diametre_dessous(t, c[0], c[1], a, b, r"$30$ cm")
        if hauteur_a_gauche:
            cote_verticale(t, c[0] - a - 0.3, c[1], c[1] + H, r"$25$ cm")
        else:
            cote_verticale(t, c[0] + a + 0.3, c[1], c[1] + H, r"$25$ cm", cote_texte="droite")
    return a, b, H


def ex1_angle(t, s, o, cotes=True, dessus_vert=False):
    c, h = EX1_ANGLE
    P, _ = prisme_angle(t, c, h, s, o, dessus_vert=dessus_vert)
    if cotes:
        ref = moyenne(P)
        cote(t, P[0], P[3], r"$30$ cm", d=0.28, ref=ref)
        cote(t, P[4], P[5], r"$40$ cm", d=0.22, ref=ref)
        cote(t, P[3], P[4], r"$40$ cm", d=0.22, ref=ref)
    return P


def ex1_enonce(n):
    t = debut()
    if n == 1:
        P = ex1_pave(t, S1, (3.4, 0.0))
        etiq(t, P[6][0] + 0.1, P[6][1] + 0.45, "Jardinière", ancre="south east", coul=NAVY, police=TITRE)
        return fin(t)
    a, b, H = ex1_pot(t, S1, (1.5, 0.0))
    P = ex1_angle(t, S1, (6.0, 0.0))
    yn = min(-b, min(p[1] for p in P)) - 0.95
    nom(t, 1.5, yn, "Pot")
    nom(t, 6.0, yn, "Jardinière d’angle")
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        s = 0.075
        P = ex1_pave(t, s, (3.2, 0.6), dessus_vert=True)
        legende(t, 0.2, min(p[1] for p in P) - 0.75, [
            (VERT, r"aire de la base : $80 \times 20 = 1\,600$ cm²"),
            ("otInk", r"$V = 1\,600 \times 18 = 28\,800$ cm³"),
            (NAVY, r"$28\,800$ cm³ $= 28{,}8$ dm³ $= 28{,}8$ L"),
        ])
        return fin(t)
    if q == 2:
        s = 0.085
        c = (1.5, 0.0)
        a, b, H = cylindre(t, c, F(EX1_POT[0], 2), EX1_POT[1], s, dessus_vert=True)
        t.append(rf"\draw[otGreenDark, line width=1.1pt] ({f2(c[0])},{f2(H)}) -- ({f2(c[0] + a)},{f2(H)});")
        t.append(rf"\fill[otInk] ({f2(c[0])},{f2(H)}) circle (0.04);")
        etiq(t, c[0] + a / 2, H + b + 0.05, r"$r = 15$ cm", ancre="south", coul=VERT)
        cote_verticale(t, c[0] - a - 0.3, 0, H, r"$25$ cm")
        legende(t, 3.55, 2.35, [
            ("otInk", r"$r = 30 \div 2 = 15$ cm"),
            ("otInk", r"$V = \pi \times 15^2 \times 25$"),
            (NAVY, r"$V = 5\,625\pi$ cm³"),
            (NAVY, r"$V \approx 17\,671$ cm³ $\approx 17{,}7$ L"),
        ])
        return fin(t)
    if q == 3:
        s = 0.055
        P = ex1_angle(t, s, (2.0, 0.0), dessus_vert=True)
        legende(t, 3.68, 2.45, [
            (VERT, r"base : triangle rectangle"),
            (VERT, r"$\dfrac{40 \times 40}{2} = 800$ cm²"),
            ("otInk", r"$V = 800 \times 30$"),
            (NAVY, r"$V = 24\,000$ cm³ $= 24$ L"),
        ])
        return fin(t)
    # q == 4 : terreau nécessaire et sacs (barres à l'échelle : 0,1 cm pour 1 L)
    k = 0.1
    vp, vc, va = V_PAVE / 1000, float(V_POT_PI) * pi / 1000, V_ANGLE / 1000
    etiq(t, 0, 2.55, r"terreau nécessaire", ancre="west", coul="otInk", police=TXT)
    xf = barre_h(t, 0, 1.75, [vp * k, vc * k, va * k], [NAVY, "otGreen", "otOrange"],
                 textes=[r"$28{,}8$", r"$17{,}7$", r"$24$"])
    etiq(t, xf + 0.1, 1.96, r"$\approx 70{,}5$ L", ancre="west", coul=NAVY)
    etiq(t, 0, 1.15, r"trois sacs de $25$ L", ancre="west", coul="otInk", police=TXT)
    xs = barre_h(t, 0, 0.35, [EX1_SAC * k] * 3, [MUET] * 3, textes=[r"$25$", r"$25$", r"$25$"])
    etiq(t, xs + 0.1, 0.56, r"$75$ L", ancre="west", coul="otInk")
    # reste : entre la fin de la barre du haut et la fin des sacs
    t.append(rf"\draw[otGreenDark, line width=0.6pt, {{Stealth[length=1.4mm]}}-{{Stealth[length=1.4mm]}}] ({f2(xf)},{f2(1.48)}) -- ({f2(xs)},{f2(1.48)});")
    t.append(rf"\draw[otMuted!80, line width=0.4pt, dash pattern=on 1pt off 1.5pt] ({f2(xf)},{f2(1.75)}) -- ({f2(xf)},{f2(1.4)});")
    t.append(rf"\draw[otMuted!80, line width=0.4pt, dash pattern=on 1pt off 1.5pt] ({f2(xs)},{f2(0.77)}) -- ({f2(xs)},{f2(1.56)});")
    legende(t, 0, -0.1, [
        ("otInk", r"$70{,}5 \div 25 \approx 2{,}8$ : il faut $3$ sacs"),
        (VERT, r"il reste environ $75 - 70{,}5 = 4{,}5$ L"),
    ])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : chocolats (pyramide, cône, boule)
# ---------------------------------------------------------------------------
V_PYR = F(EX2_PYR[0] ** 2) * EX2_PYR[1] / 3                     # 13,5 cm³
V_CONE_PI = F(EX2_CONE[0], 2) ** 2 * EX2_CONE[1] / 3            # 3 (× π)
V_BOULE_PI = F(4, 3) * F(EX2_BOULE, 2) ** 3                     # 9/2 (× π)
V_BALLOTIN = EX2_BALLOTIN * (float(V_PYR) + float(V_CONE_PI + V_BOULE_PI) * pi)
assert (V_PYR, V_CONE_PI, V_BOULE_PI) == (F(27, 2), 3, F(9, 2))
assert int(1000 // V_BALLOTIN) == 4

S2 = 0.48


def ex2_pyr(t, s, o, cotes=True, base_verte=False):
    c, h = EX2_PYR
    P, O, _ = pyramide(t, c, h, s, o, base_verte=base_verte)
    if cotes:
        ref = moyenne(P)
        cote(t, P[0], P[1], r"$3$ cm", d=0.25, ref=ref)
        xg = min(p[0] for p in P) - 0.32
        cote_verticale(t, xg, O[1], P[4][1], r"$4{,}5$ cm", guides=[O, P[4]])
    return P, O


def ex2_cone(t, s, c, cotes=True, base_verte=False):
    d, h = EX2_CONE
    a, b, H, Sm = cone(t, c, F(d, 2), h, s, base_verte=base_verte)
    if cotes:
        diametre_dessous(t, c[0], c[1], a, b, r"$3$ cm")
        # le point le plus à gauche de l'ellipse est à la hauteur du centre : le pointillé part de là
        cote_verticale(t, c[0] - a - 0.3, c[1], Sm[1], r"$4$ cm", guides=[(c[0] - a, c[1]), Sm])
    return a, b, H, Sm


def ex2_boule(t, s, c, cotes=True, rayon=False):
    R, b = boule(t, c, F(EX2_BOULE, 2), s, rayon=rayon)
    if cotes:
        y = c[1] - R - 0.32
        for x in (c[0] - R, c[0] + R):
            t.append(rf"\draw[otMuted!70, line width=0.4pt] ({f2(x)},{f2(c[1] - 0.1)}) -- ({f2(x)},{f2(y - 0.08)});")
        t.append(rf"\draw[cote] ({f2(c[0] - R)},{f2(y)}) -- ({f2(c[0] + R)},{f2(y)});")
        etiq(t, c[0], y - 0.06, r"$3$ cm", ancre="north")
    return R, b


def ex2_enonce():
    t = debut()
    P, O = ex2_pyr(t, S2, (1.7, 0.0))
    a, b, H, Sm = ex2_cone(t, S2, (4.75, 0.0))
    R = float(EX2_BOULE) / 2 * S2
    ex2_boule(t, S2, (7.0, R))
    yn = min(-b, min(p[1] for p in P)) - 0.95
    nom(t, 1.7, yn, "Pyramide")
    nom(t, 4.75, yn, "Cône")
    nom(t, 7.0, yn, "Truffe (boule)")
    return fin(t)


def ex2_corrige(q):
    t = debut()
    s = 0.75
    if q == 1:
        P, O = ex2_pyr(t, 0.64, (1.6, 0.0), base_verte=True)
        legende(t, 3.3, 2.9, [
            (VERT, r"base : carré de côté $3$ cm"),
            (VERT, r"aire : $3 \times 3 = 9$ cm²"),
            ("otInk", r"$V = \dfrac{9 \times 4{,}5}{3}$"),
            (NAVY, r"$V = 13{,}5$ cm³"),
        ])
        return fin(t)
    if q == 2:
        a, b, H, Sm = ex2_cone(t, s, (1.9, 0.0), base_verte=True)
        t.append(rf"\draw[otGreenDark, line width=1.1pt, dash pattern=on 3pt off 1.6pt] (1.9,0) -- ({f2(1.9 + a)},0);")
        t.append(r"\fill[otInk] (1.9,0) circle (0.04);")
        legende(t, 3.55, 3.0, [
            (VERT, r"$r = 3 \div 2 = 1{,}5$ cm"),
            ("otInk", r"$V = \dfrac{\pi \times 1{,}5^2 \times 4}{3}$"),
            (NAVY, r"$V = 3\pi$ cm³"),
            (NAVY, r"$V \approx 9{,}42$ cm³"),
        ])
        return fin(t)
    if q == 3:
        c = (1.4, 1.2)
        R, b = ex2_boule(t, s, c, rayon=True)
        legende(t, 3.2, 2.45, [
            (VERT, r"$r = 3 \div 2 = 1{,}5$ cm"),
            ("otInk", r"$V = \dfrac{4}{3} \times \pi \times 1{,}5^3$"),
            (NAVY, r"$V = 4{,}5\pi$ cm³"),
            (NAVY, r"$V \approx 14{,}14$ cm³"),
        ])
        return fin(t)
    # q == 4 : comparaison (barres à l'échelle : 0,32 cm pour 1 cm³)
    k = 0.32
    vals = [("cône", float(V_CONE_PI) * pi, r"$9{,}42$", "otGreen"),
            ("pyramide", float(V_PYR), r"$13{,}5$", NAVY),
            ("truffe", float(V_BOULE_PI) * pi, r"$14{,}14$", "otOrange")]
    y = 2.6
    for nomv, v, txt, coul in vals:
        etiq(t, 1.55, y + 0.21, nomv, ancre="east", police=TXT)
        t.append(rf"\filldraw[fill={coul}!35, draw={coul}, line width=0.7pt] (1.7,{f2(y)}) rectangle ({f2(1.7 + v * k)},{f2(y + 0.42)});")
        etiq(t, 1.7 + v * k + 0.08, y + 0.21, txt + " cm³", ancre="west", police=TXT)
        y -= 0.62
    legende(t, 0.0, 0.85, [
        ("otInk", r"ballotin : $6 \times (13{,}5 + 3\pi + 4{,}5\pi) \approx 222{,}4$ cm³"),
        (NAVY, r"$1\,000 \div 222{,}4 \approx 4{,}5$ : $4$ ballotins complets"),
    ])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : salle de concert en pyramide et maquette
# ---------------------------------------------------------------------------
C3, H3 = EX3_PYR
V3 = F(C3 * C3 * H3, 3)                                          # 2 880 m³
C3M, H3M = F(C3 * 100, EX3_ECHELLE), F(H3 * 100, EX3_ECHELLE)    # 12 cm ; 7,5 cm
V3M = C3M * C3M * H3M / 3                                        # 360 cm³
K_PRESSE = F(EX3_PRESSE, V3 * 10 ** 6)                           # k³ = 1/64 000 000
assert V3 == 2880 and (C3M, H3M, V3M) == (12, F(15, 2), 360)
assert V3 * 10 ** 6 / EX3_ECHELLE ** 3 == V3M and K_PRESSE == F(1, 400 ** 3)


def ex3_grande(t, s, o, cotes=True, base_verte=False):
    P, O, _ = pyramide(t, C3, H3, s, o, base_verte=base_verte)
    if cotes:
        ref = moyenne(P)
        cote(t, P[0], P[1], r"$24$ m", d=0.25, ref=ref)
        xg = min(p[0] for p in P) - 0.32
        cote_verticale(t, xg, O[1], P[4][1], r"$15$ m", guides=[O, P[4]])
    return P, O


def ex3_enonce():
    t = debut()
    P, O = ex3_grande(t, 0.115, (2.5, 0.0))
    yn = min(p[1] for p in P) - 0.95
    nom(t, 2.5, yn, "Salle de concert")
    P2, O2, _ = pyramide(t, C3, H3, 0.055, (6.75, 0.3))
    nom(t, 6.75, yn, "Maquette au 1/200")
    etiq(t, 6.75, 2.75, r"(échelle du dessin", ancre="south", coul=MUET, police=PETIT)
    etiq(t, 6.75, 2.75, r"différente)", ancre="north", coul=MUET, police=PETIT)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        ex3_grande(t, 0.11, (2.2, 0.0), base_verte=True)
        legende(t, 4.2, 2.5, [
            (VERT, r"base : $24 \times 24 = 576$ m²"),
            ("otInk", r"$V = \dfrac{576 \times 15}{3}$"),
            (NAVY, r"$V = 2\,880$ m³"),
        ])
        return fin(t)
    if q == 2:
        s = 0.18
        P, O, _ = pyramide(t, C3M, H3M, s, (1.65, 0.0), base_verte=True)
        ref = moyenne(P)
        cote(t, P[0], P[1], r"$12$ cm", d=0.25, ref=ref)
        xg = min(p[0] for p in P) - 0.32
        cote_verticale(t, xg, O[1], P[4][1], r"$7{,}5$ cm", guides=[O, P[4]])
        legende(t, 3.55, 2.65, [
            ("otInk", r"$24$ m $= 2\,400$ cm"),
            (NAVY, r"$2\,400 \div 200 = 12$ cm"),
            ("otInk", r"$15$ m $= 1\,500$ cm"),
            (NAVY, r"$1\,500 \div 200 = 7{,}5$ cm"),
            (VERT, r"base : $12 \times 12 = 144$ cm²"),
        ])
        return fin(t)
    if q == 3:
        # tableau : grandeur, pyramide, maquette, coefficient
        lignes = [
            (r"longueur", r"$24$ m", r"$12$ cm", r"$\times \dfrac{1}{200}$"),
            (r"aire", r"$576$ m²", r"$144$ cm²", r"$\times \left(\dfrac{1}{200}\right)^{2}$"),
            (r"volume", r"$2\,880$ m³", r"$360$ cm³", r"$\times \left(\dfrac{1}{200}\right)^{3}$"),
        ]
        larg = [1.75, 2.05, 2.05, 2.45]
        xs = [0.0]
        for lg in larg:
            xs.append(xs[-1] + lg)
        ent = ["", "pyramide", "maquette", "coefficient"]
        y = 3.2
        hh = 0.55
        for k, e in enumerate(ent):
            t.append(rf"\filldraw[fill=otSky, draw=otMuted!70, line width=0.6pt] ({f2(xs[k])},{f2(y)}) rectangle ({f2(xs[k + 1])},{f2(y + hh)});")
            if e:
                etiq(t, (xs[k] + xs[k + 1]) / 2, y + hh / 2, e, police=TXT, coul=NAVY)
        h = 0.95
        coul_coef = [NAVY, VERT, ORANGE]
        for i, ligne in enumerate(lignes):
            y -= h
            for k, cel in enumerate(ligne):
                t.append(rf"\draw[otMuted!70, line width=0.6pt] ({f2(xs[k])},{f2(y)}) rectangle ({f2(xs[k + 1])},{f2(y + h)});")
                etiq(t, (xs[k] + xs[k + 1]) / 2, y + h / 2, cel, police=TXT, coul=coul_coef[i] if k == 3 else "otInk")
        legende(t, 0.0, y - 0.3, [
            ("otInk", r"$2\,880$ m³ $= 2\,880\,000\,000$ cm³"),
            (NAVY, r"$2\,880\,000\,000 \div 8\,000\,000 = 360$ cm³"),
        ])
        return fin(t)
    # q == 4 : presse-papier
    s = 0.34
    cp, hp = C3M * 2 / 4, H3M * 2 / 4      # 6 cm et 3,75 cm (k = 1/400 = la moitié de 1/200)
    assert (cp, hp) == (6, F(15, 4)) and cp * cp * hp / 3 == EX3_PRESSE
    P, O, _ = pyramide(t, cp, hp, s, (1.55, 0.0), base_verte=False)
    ref = moyenne(P)
    cote(t, P[0], P[1], r"$6$ cm", d=0.25, ref=ref)
    xg = min(p[0] for p in P) - 0.32
    cote_verticale(t, xg, O[1], P[4][1], r"$3{,}75$ cm", guides=[O, P[4]])
    legende(t, 3.35, 3.0, [
        ("otInk", r"$k^3 = \dfrac{45}{2\,880\,000\,000}$"),
        ("otInk", r"$k^3 = \dfrac{1}{64\,000\,000}$"),
        ("otInk", r"$400^3 = 64\,000\,000$"),
        (NAVY, r"donc $k = \dfrac{1}{400}$"),
    ])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : cuve à lait (type brevet)
# ---------------------------------------------------------------------------
R4, H4 = EX4_CUVE[0] / 2, EX4_CUVE[1]
V4_PI = R4 * R4 * H4                                             # 0,96 (× π) m³
V4_L = float(V4_PI) * pi * 1000                                  # ≈ 3 015,9 L
LAIT2 = EX4_VACHES * EX4_LAIT * EX4_JOURS                        # 2 340 L
MAX_L = V4_L * EX4_MAX / 100                                     # ≈ 2 714,3 L
H_LAIT = LAIT2 / 1000 / (float(R4 * R4) * pi)                    # ≈ 1,164 m
LAIT2B = EX4_VACHES2 * EX4_LAIT * EX4_JOURS                      # 2 860 L
V4B_L = V4_L * float(EX4_K) ** 3                                 # ≈ 4 014,2 L
assert V4_PI == F(24, 25) and LAIT2 == 2340 and LAIT2B == 2860
assert LAIT2 <= MAX_L < LAIT2B <= V4B_L * EX4_MAX / 100


def ex4_cuve(t, s, c, cotes=True, dessus_vert=False):
    a, b, H = cylindre(t, c, R4, H4, s, dessus_vert=dessus_vert)
    if cotes:
        diametre_dessous(t, c[0], c[1], a, b, r"$1{,}6$ m")
        cote_verticale(t, c[0] + a + 0.3, c[1], c[1] + H, r"$1{,}5$ m", cote_texte="droite")
    return a, b, H


def ex4_enonce():
    t = debut()
    a, b, H = ex4_cuve(t, 1.25, (1.6, 0.0))
    nom(t, 1.6, -b - 0.95, "Cuve à lait")
    legende(t, 4.25, 2.4, [
        ("otInk", r"$45$ vaches"),
        ("otInk", r"$26$ L par vache et par jour"),
        ("otInk", r"collecte tous les $2$ jours"),
        (ORANGE, r"remplissage : $90$ \% au plus"),
    ], police=TXT)
    return fin(t)


def coupe(t, x0, y0, k, niveau=None, ligne90=False, cotes=True):
    """Vue en coupe verticale de la cuve (k cm du dessin pour 1 m)."""
    w, h = float(EX4_CUVE[0]) * k, float(H4) * k
    if niveau is not None:
        t.append(rf"\filldraw[fill={FACE_B}, draw=none] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + w)},{f2(y0 + niveau * k)});")
        t.append(rf"\draw[otNavy!70, line width=0.8pt] ({f2(x0)},{f2(y0 + niveau * k)}) -- ({f2(x0 + w)},{f2(y0 + niveau * k)});")
    if ligne90:
        y9 = y0 + h * EX4_MAX / 100
        t.append(rf"\draw[seuil] ({f2(x0)},{f2(y9)}) -- ({f2(x0 + w)},{f2(y9)});")
    t.append(rf"\draw[geoTrait] ({f2(x0)},{f2(y0 + h)}) -- ({f2(x0)},{f2(y0)}) -- ({f2(x0 + w)},{f2(y0)}) -- ({f2(x0 + w)},{f2(y0 + h)}) -- cycle;")
    if cotes:
        y = y0 - 0.3
        t.append(rf"\draw[cote] ({f2(x0)},{f2(y)}) -- ({f2(x0 + w)},{f2(y)});")
        etiq(t, x0 + w / 2, y - 0.06, r"$1{,}6$ m", ancre="north")
    return w, h


def ex4_corrige(q):
    t = debut()
    if q == 1:
        c = (1.75, 0.0)
        a, b, H = cylindre(t, c, R4, H4, 1.45, dessus_vert=True)
        t.append(rf"\draw[otGreenDark, line width=1.1pt] ({f2(c[0])},{f2(H)}) -- ({f2(c[0] + a)},{f2(H)});")
        t.append(rf"\fill[otInk] ({f2(c[0])},{f2(H)}) circle (0.04);")
        etiq(t, c[0] + a / 2, H + b + 0.05, r"$r = 0{,}8$ m", ancre="south", coul=VERT)
        cote_verticale(t, c[0] - a - 0.3, 0, H, r"$1{,}5$ m")
        legende(t, 4.05, 2.45, [
            ("otInk", r"$r = 1{,}6 \div 2 = 0{,}8$ m"),
            ("otInk", r"$V = \pi \times 0{,}8^2 \times 1{,}5$"),
            (NAVY, r"$V = 0{,}96\pi$ m³"),
            (NAVY, r"$V \approx 3{,}016$ m³"),
            (VERT, r"soit environ $3\,016$ L"),
        ])
        return fin(t)
    if q == 2:
        k = 0.0015     # cm du dessin pour 1 L
        vals = [("lait en 2 jours", LAIT2, r"$2\,340$ L", NAVY),
                (r"90 \% de la cuve", MAX_L, r"$\approx 2\,714$ L", "otOrange"),
                ("contenance", V4_L, r"$\approx 3\,016$ L", MUET)]
        y = 2.5
        for nomv, v, txt, coul in vals:
            etiq(t, 2.6, y + 0.21, nomv, ancre="east", police=TXT)
            t.append(rf"\filldraw[fill={coul}!35, draw={coul}, line width=0.7pt] (2.75,{f2(y)}) rectangle ({f2(2.75 + v * k)},{f2(y + 0.42)});")
            etiq(t, 2.75 + v * k + 0.08, y + 0.21, txt, ancre="west", police=TXT)
            y -= 0.66
        legende(t, 0.0, 0.45, [
            ("otInk", r"$45 \times 26 \times 2 = 2\,340$ L"),
            (NAVY, r"$2\,340$ L $< 2\,714$ L : la règle est respectée"),
        ])
        return fin(t)
    if q == 3:
        k = 1.85
        w, h = coupe(t, 0.9, 0.0, k, niveau=H_LAIT, ligne90=True)
        cote_verticale(t, 0.9 + w + 0.3, 0.0, H_LAIT * k, r"$\approx 1{,}16$ m", cote_texte="droite")
        cote_verticale(t, 0.6, 0.0, h, r"$1{,}5$ m")
        etiq(t, 0.9 + w / 2, H_LAIT * k / 2, r"lait", coul=NAVY, police=TXT)
        etiq(t, 0.9 + w + 0.1, h * EX4_MAX / 100 + 0.02, r"$90$ \%", ancre="south west", coul=ORANGE, police=PETIT)
        legende(t, 5.88, 2.75, [
            ("otInk", r"$2\,340$ L $= 2{,}34$ m³"),
            ("otInk", r"$h = \dfrac{2{,}34}{\pi \times 0{,}8^2}$"),
            (NAVY, r"$h \approx 1{,}16$ m"),
        ])
        return fin(t)
    # q == 4 : cuve actuelle et cuve agrandie (même échelle)
    s = 1.1
    a1, b1, H1 = cylindre(t, (1.55, 0.0), R4, H4, s)
    diametre_dessous(t, 1.55, 0.0, a1, b1, r"$1{,}6$ m")
    cote_verticale(t, 1.55 - a1 - 0.3, 0.0, H1, r"$1{,}5$ m")
    a2, b2, H2 = cylindre(t, (5.0, 0.0), R4 * EX4_K, H4 * EX4_K, s)
    diametre_dessous(t, 5.0, 0.0, a2, b2, r"$1{,}76$ m", coul=NAVY)
    cote_verticale(t, 5.0 + a2 + 0.3, 0.0, H2, r"$1{,}65$ m", cote_texte="droite", coul=NAVY)
    yn = -b2 - 0.95
    nom(t, 1.55, yn, "cuve actuelle", coul=MUET)
    nom(t, 5.0, yn, r"cuve agrandie ($\times 1{,}1$)", coul=NAVY)
    legende(t, 0.0, yn - 0.6, [
        ("otInk", r"$55 \times 26 \times 2 = 2\,860$ L"),
        ("otInk", r"$2\,860$ L $> 2\,714$ L : cuve actuelle trop petite"),
        ("otInk", r"volume $\times\, 1{,}1^3 = 1{,}331$ : $V' \approx 4\,014$ L"),
        (NAVY, r"$90$ \% : $\approx 3\,613$ L $\geq 2\,860$ L : elle convient"),
    ], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Volumes};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Pavé, cylindre et prisme droit", "Pyramide, cône et boule", "Agrandissement et réduction", "Type brevet : la cuve à lait"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    cone(t, (7.55, 0.75), 1, F(5, 2), 0.62)
    return fin(t)


FIGURES = {
    "jardiniere-pave-droit-80-cm-20-cm-18-cm": ex1_enonce(1),
    "pot-cylindrique-et-jardiniere-d-angle-dimensions": ex1_enonce(2),
    "volume-de-la-jardiniere-pave-droit-28-8-litres": ex1_corrige(1),
    "volume-du-pot-cylindrique-5625-pi-cm3": ex1_corrige(2),
    "volume-de-la-jardiniere-d-angle-prisme-droit-24-litres": ex1_corrige(3),
    "terreau-70-5-litres-trois-sacs-de-25-litres": ex1_corrige(4),
    "chocolats-pyramide-cone-et-truffe-dimensions": ex2_enonce(),
    "volume-du-chocolat-pyramide-13-5-cm3": ex2_corrige(1),
    "volume-du-chocolat-cone-3-pi-cm3": ex2_corrige(2),
    "volume-de-la-truffe-boule-4-5-pi-cm3": ex2_corrige(3),
    "comparer-les-volumes-des-chocolats-et-ballotins": ex2_corrige(4),
    "salle-de-concert-pyramide-et-sa-maquette": ex3_enonce(),
    "volume-de-la-salle-de-concert-pyramide-2880-m3": ex3_corrige(1),
    "dimensions-de-la-maquette-12-cm-et-7-5-cm": ex3_corrige(2),
    "longueurs-aires-volumes-coefficient-1-200": ex3_corrige(3),
    "presse-papier-reduction-de-rapport-1-400": ex3_corrige(4),
    "cuve-a-lait-cylindrique-1-6-m-sur-1-5-m": ex4_enonce(),
    "volume-de-la-cuve-0-96-pi-m3-3016-litres": ex4_corrige(1),
    "lait-de-deux-jours-et-regle-des-90-pourcent": ex4_corrige(2),
    "hauteur-du-lait-dans-la-cuve-1-16-m": ex4_corrige(3),
    "cuve-agrandie-de-rapport-1-1-pour-55-vaches": ex4_corrige(4),
    "carte-exercices-volumes-3e": carte(),
}
