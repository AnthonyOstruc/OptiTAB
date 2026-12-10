# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de géométrie dans l’espace (Terminale) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/geometrie-espace-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images).

Rigueur des figures de l'espace :
- chaque figure est une VRAIE projection orthogonale de la scène (azimut THETA,
  élévation PHI, les mêmes pour toute la page, axe des cotes vertical) ; les
  points ont les coordonnées des énoncés, à l'échelle de la figure ;
- les parties cachées sont CALCULÉES : un point d'un trait est caché quand le
  rayon qui part de lui vers l'observateur traverse une face opaque (murs et
  versants de l'abri, voile, massif de la piste, faces du tétraèdre) ; chaque
  trait est découpé en morceaux vus (trait plein) et cachés (pointillés) ;
- une étiquette est posée dans le plus grand angle libre autour de son point,
  loin des autres traits ; deux points nommés ne sont jamais confondus sur le
  dessin et aucun point nommé ne tombe sur un trait qui ne passe pas par lui
  (contrôle de coïncidence de perspective, ici et dans ../verifier.py) ;
- les schémas des énoncés ne donnent aucune réponse.
../verifier.py relit les données ci-dessous et les compare à la page.

La page a 4 exercices : ex1_* (charpente d'un abri : vecteurs, droites, plans),
ex2_* (voile d'ombrage : produit scalaire, vecteur normal, équation de plan),
ex3_* (drone au-dessus d'une piste : droite et plan, projeté, distance) et
ex4_* (type bac : sculpture en forme de tétraèdre).
"""
from fractions import Fraction as F
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin, sqrt

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = {"O": (0, 0, 0), "A": (4, 0, 0), "B": (4, 3, 0), "C": (0, 3, 0),
       "D": (0, 0, 2), "E": (4, 0, 2), "F": (4, 3, 2), "G": (0, 3, 2),
       "K": (0, F(3, 2), 3), "L": (4, F(3, 2), 3)}          # abri de jardin (m)
EX1_M, EX1_S = (F(5, 2), F(3, 2), 3), (6, F(3, 2), 3)       # lampe M, point S
EX1_N, EX1_P = (1, F(3, 4), F(5, 2)), (2, F(3, 10), F(14, 5))     # centre du panneau solaire N, pointe P de la girouette
EX2 = {"A": (0, 0, 3), "B": (5, 0, 2), "C": (0, 4, 2)}      # points d'attache de la voile (m)
EX2_N1 = 4                                                  # vecteur normal cherché n(4 ; b ; c)
EX2_T, EX2_LAMPE = (1, 2, 0), F(21, 10)                     # pied du lampadaire, hauteur (m)
EX3_PLAN = (-1, 0, 2, -20)                                  # piste : −x + 2z − 20 = 0 (m)
EX3_D, EX3_U, EX3_W = (20, 10, 35), (-1, 0, -2), (-2, 1, -1) # drone, directions des deux passages
EX3_V = (20, 10, 20)                                        # point de la piste à la verticale de D
EX4 = {"A": (1, 0, 1), "B": (3, 2, 1), "C": (0, 1, 5), "D": (5, -3, 5)}   # sculpture (dm)
EX4_N, EX4_RHO = (2, -2, 1), F(12, 10)                      # vecteur normal, masse volumique (kg/L)

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
TITRE = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, ROUGE, MUET = "otNavy", "otGreenDark", "otOrange!85!black", "otRed", "otMuted"

DESSUS, FACE_A, FACE_B = "otSky!55", "otSky", "otSky!88!otNavy"
TRAIT = "otNavy, line width=0.9pt, line join=round"
CACHE = "otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt"
AXE = "otMuted, line width=0.6pt"
VERT_CLAIR = "otGreen, fill opacity=0.30"

# ---------------------------------------------------------------------------
# Projection : vue de trois quarts, d'un peu au-dessus, O devant
# ---------------------------------------------------------------------------
VUES = {1: (-120, 22), 2: (-120, 38), 3: (-120, 30), 4: (130, 35)}   # (azimut, élévation) en degrés, par exercice


def direction_vue(theta, phi):
    """Direction qui va vers l'observateur (vue d'azimut theta, d'élévation phi, en degrés)."""
    t, p = radians(theta), radians(phi)
    return (cos(t) * cos(p), sin(t) * cos(p), sin(p))


def ecran(P, theta, phi):
    """Point de l'espace (x, y, z ; z vers le haut) → point du dessin avant mise à l'échelle."""
    t, p = radians(theta), radians(phi)
    x, y, z = (float(v) for v in P)
    return (-x * sin(t) + y * cos(t), z * cos(p) - (x * cos(t) + y * sin(t)) * sin(p))


def fl(P):
    return tuple(float(v) for v in P)


def sub(a, b):
    return tuple(float(x) - float(y) for x, y in zip(a, b))


def add(a, b):
    return tuple(float(x) + float(y) for x, y in zip(a, b))


def mul(k, a):
    return tuple(float(k) * float(x) for x in a)


def dot(a, b):
    return sum(float(x) * float(y) for x, y in zip(a, b))


def cross(a, b):
    a, b = fl(a), fl(b)
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def norme(a):
    return sqrt(dot(a, a))


def unit(a):
    n = norme(a)
    return tuple(x / n for x in fl(a))


def interp(A, B, t):
    return tuple(float(a) + t * (float(b) - float(a)) for a, b in zip(A, B))


def moyenne(pts):
    n = len(pts)
    return tuple(sum(float(p[k]) for p in pts) / n for k in range(len(pts[0])))


def f2(x):
    return f"{float(x):.3f}"


def c2(P):
    return f"({f2(P[0])},{f2(P[1])})"


def dec(x, d=3):
    """Nombre à la française, au plus d décimales, sans zéro inutile : 1{,}5 ; −3 ; 17{,}5."""
    s = f"{float(x):.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace(".", "{,}")


def coords(P):
    return r"(" + r"\,;".join(dec(v) for v in P) + r")"


ANCRES8 = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]


def ancre_vers(nx, ny):
    """Ancre d'un texte posé dans la direction (nx, ny) : le texte s'éloigne du point."""
    a = (degrees(atan2(ny, nx)) + 360 + 22.5) % 360
    return ANCRES8[int(a // 45)]


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def dist_point_seg(P, A, B):
    ax, ay = B[0] - A[0], B[1] - A[1]
    L2 = ax * ax + ay * ay
    if L2 < 1e-12:
        return hypot(P[0] - A[0], P[1] - A[1])
    t = max(0.0, min(1.0, ((P[0] - A[0]) * ax + (P[1] - A[1]) * ay) / L2))
    return hypot(P[0] - A[0] - t * ax, P[1] - A[1] - t * ay)


class Scene:
    """Une figure de l'espace : faces opaques, traits découpés en morceaux vus ou cachés, étiquettes."""

    def __init__(self, s, o=(0.0, 0.0), vue=1):
        self.s, self.o = float(s), o
        self.theta, self.phi = VUES[vue]
        self.d = direction_vue(self.theta, self.phi)
        self.t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
        self.faces = []        # polygones convexes opaques (points de l'espace)
        self.traits = []       # (A, B, morceaux, genre) relus par verifier.py
        self.segs = []         # morceaux dessinés (points du dessin) : pour placer les étiquettes
        self.obstacles = []    # centres des textes déjà posés
        self.noms = {}         # nom → point de l'espace

    # -- projection et visibilité ------------------------------------------
    def p(self, P):
        u, v = ecran(P, self.theta, self.phi)
        return (self.o[0] + self.s * u, self.o[1] + self.s * v)

    def cache(self, X):
        X = fl(X)
        for poly in self.faces:
            P0 = poly[0]
            n = cross(sub(poly[1], P0), sub(poly[2], P0))
            nd = dot(n, self.d)
            if abs(nd) < 1e-12:
                continue
            s = dot(n, sub(P0, X)) / nd
            if s <= 1e-7:
                continue
            Y = add(X, mul(s, self.d))
            m = len(poly)
            signes = [dot(cross(sub(poly[(i + 1) % m], poly[i]), sub(Y, poly[i])), n) for i in range(m)]
            if all(c >= -1e-9 for c in signes) or all(c <= 1e-9 for c in signes):
                return True
        return False

    def morceaux(self, A, B, N=320):
        """Découpe [AB] en morceaux (t0, t1, caché) ; frontières affinées par dichotomie."""
        etats = [self.cache(interp(A, B, (i + 0.5) / N)) for i in range(N)]
        runs, t0, etat = [], 0.0, etats[0]
        for i in range(1, N):
            if etats[i] != etat:
                lo, hi = (i - 0.5) / N, (i + 0.5) / N
                for _ in range(40):
                    mid = (lo + hi) / 2
                    if self.cache(interp(A, B, mid)) == etat:
                        lo = mid
                    else:
                        hi = mid
                runs.append((t0, (lo + hi) / 2, etat))
                t0, etat = (lo + hi) / 2, etats[i]
        runs.append((t0, 1.0, etat))
        return [r for r in runs if r[1] - r[0] > 1e-4]

    # -- dessin ------------------------------------------------------------
    def remplir(self, pts, teinte):
        self.t.append(rf"\fill[{teinte}] " + " -- ".join(c2(self.p(P)) for P in pts) + " -- cycle;")

    def face(self, pts, teinte=None):
        """Face opaque (polygone convexe) ; remplie si une teinte est donnée."""
        pts = [fl(P) for P in pts]
        self.faces.append(pts)
        if teinte:
            self.remplir(pts, teinte)

    def solide(self, S, faces, teintes=None, transparentes=None):
        """Polyèdre convexe : faces nommées par leurs sommets ; seules les faces vues sont remplies."""
        teintes = teintes or {}
        transparentes = transparentes or {}
        centre = moyenne(list(S.values()))
        aretes, apres = [], []
        for noms in faces:
            pts = [fl(S[c]) for c in noms]
            n = cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))
            if dot(n, sub(pts[0], centre)) < 0:
                n = mul(-1, n)
            self.faces.append(pts)
            vue = dot(n, self.d) > 1e-9
            if vue and noms in teintes:
                self.remplir(pts, teintes[noms])
            if noms in transparentes:
                apres.append((pts, transparentes[noms]))
            for i in range(len(noms)):
                a = tuple(sorted((noms[i], noms[(i + 1) % len(noms)])))
                if a not in aretes:
                    aretes.append(a)
        for pts, teinte in apres:
            self.remplir(pts, teinte)
        return aretes

    def trait(self, A, B, style=TRAIT, cache=CACHE, fleche=False, genre="trait"):
        runs = self.morceaux(A, B)
        for (t0, t1, c) in runs:
            P0, P1 = self.p(interp(A, B, t0)), self.p(interp(A, B, t1))
            st = cache if c else style
            if fleche and t1 == 1.0:
                assert not c, "flèche cachée"
                st += r", -{Stealth[length=2mm]}"
            self.t.append(rf"\draw[{st}] {c2(P0)} -- {c2(P1)};")
            self.segs.append((P0, P1))
        self.traits.append((fl(A), fl(B), runs, genre))
        return runs

    def aretes(self, S, aretes):
        for a, b in aretes:
            self.trait(S[a], S[b], genre="arête")

    def vecteur(self, A, B, coul=ORANGE, epais="1.2pt", cache_permis=False):
        """Vecteur ; s'il passe derrière une face (cache_permis), ses morceaux cachés sont en pointillés."""
        runs = self.morceaux(A, B)
        assert cache_permis or all(not c for _, _, c in runs), "vecteur caché"
        for (t0, t1, c) in runs:
            P0, P1 = self.p(interp(A, B, t0)), self.p(interp(A, B, t1))
            st = f"{coul}, line width={epais}" + (", dash pattern=on 3pt off 2pt" if c else "")
            if t1 == 1.0:
                st += r", -{Stealth[length=2.3mm]}"
            self.t.append(rf"\draw[{st}] {c2(P0)} -- {c2(P1)};")
        self.segs.append((self.p(A), self.p(B)))
        self.traits.append((fl(A), fl(B), runs, "vecteur"))

    def ligne(self, A, B, coul, epais="1.1pt", genre="ligne"):
        """Droite (ou segment) de couleur : morceaux cachés en pointillés de la même couleur."""
        return self.trait(A, B, style=f"{coul}, line width={epais}", cache=f"{coul}, line width=0.8pt, dash pattern=on 3pt off 2pt", genre=genre)

    def angle_droit(self, P, u, v, a=0.35, coul=VERT):
        u, v = unit(u), unit(v)
        Q1 = add(P, mul(a / self.s, u))
        Q2 = add(Q1, mul(a / self.s, v))
        Q3 = add(P, mul(a / self.s, v))
        cach = any(self.cache(Q) for Q in (Q1, Q2, Q3))
        st = f"{coul}, line width=0.6pt" + (", dash pattern=on 2pt off 1.5pt" if cach else "")
        self.t.append(rf"\draw[{st}] {c2(self.p(Q1))} -- {c2(self.p(Q2))} -- {c2(self.p(Q3))};")
        self.segs += [(self.p(Q1), self.p(Q2)), (self.p(Q2), self.p(Q3))]

    def arc(self, P, u, v, r, coul=ORANGE):
        """Arc de l'angle (u, v) en P, dans le plan de u et v (rayon r dans l'espace)."""
        e1 = unit(u)
        w = sub(v, mul(dot(v, e1), e1))
        e2 = unit(w)
        ang = acos(max(-1, min(1, dot(unit(u), unit(v)))))
        pts = [add(P, add(mul(r * cos(ang * k / 30), e1), mul(r * sin(ang * k / 30), e2))) for k in range(31)]
        self.t.append(rf"\draw[{coul}, line width=0.9pt] " + " -- ".join(c2(self.p(Q)) for Q in pts) + ";")
        for k in range(30):
            self.segs.append((self.p(pts[k]), self.p(pts[k + 1])))
        return pts[15]

    def point(self, P, coul=NAVY):
        x, y = self.p(P)
        if self.cache(P):
            self.t.append(rf"\draw[{MUET}, line width=0.6pt, fill=white] {c2((x, y))} circle (0.05);")
        else:
            self.t.append(rf"\fill[{coul}] {c2((x, y))} circle (0.055);")

    def angle_libre(self, x, y, dist, larg=0.16):
        dirs, autres = [], []
        for (p1, p2) in self.segs:
            d1, d2 = hypot(p1[0] - x, p1[1] - y), hypot(p2[0] - x, p2[1] - y)
            if d1 < 0.03 and d2 > 0.03:
                dirs.append(atan2(p2[1] - y, p2[0] - x))
            elif d2 < 0.03 and d1 > 0.03:
                dirs.append(atan2(p1[1] - y, p1[0] - x))
            elif dist_point_seg((x, y), p1, p2) < 0.03:
                dirs += [atan2(p2[1] - p1[1], p2[0] - p1[0]), atan2(p1[1] - p2[1], p1[0] - p2[0])]
            else:
                autres.append((p1, p2))
        best, best_score = 90, -99.0
        for k in range(36):
            a = radians(10 * k)
            ecart = min((abs((a - d + pi) % (2 * pi) - pi) for d in dirs), default=pi)
            cx, cy = x + (dist + larg) * cos(a), y + (dist + larg) * sin(a)
            dseg = min((dist_point_seg((cx, cy), p1, p2) for p1, p2 in autres), default=9.0)
            dobs = min((hypot(cx - ox, cy - oy) for ox, oy in self.obstacles), default=9.0)
            score = min(ecart, 1.0) + 2.5 * min(dseg, 0.32) + 2.5 * min(dobs, 0.45)
            if score > best_score + 1e-9:
                best, best_score = 10 * k, score
        return best

    def nommer(self, P, texte, coul="otInk", angle=None, dist=0.15, police=TXT, nom=None):
        x, y = self.p(P)
        if angle is None:
            angle = self.angle_libre(x, y, dist)
        a = radians(angle)
        ux, uy = cos(a), sin(a)
        etiq(self.t, x + dist * ux, y + dist * uy, texte, ancre=ancre_vers(ux, uy), coul=coul, police=police)
        self.obstacles.append((x + (dist + 0.16) * ux, y + (dist + 0.16) * uy))
        if nom:
            self.noms[nom] = fl(P)

    def texte_segment(self, A, B, texte, coul="otInk", angle=None, dist=0.12, police=TXT):
        """Texte posé à côté du milieu d'un segment, du côté libre."""
        M = interp(A, B, 0.5)
        self.nommer(M, texte, coul=coul, angle=angle, dist=dist, police=police)

    def legende(self, x, y, lignes, police=LEG, pas=0.56):
        for coul, texte in lignes:
            self.t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
            y -= 1.0 if r"\dfrac" in texte else pas
        return y

    def boite(self):
        xs = [x for s_ in self.segs for x in (s_[0][0], s_[1][0])] + [x for x, _ in self.obstacles]
        ys = [y for s_ in self.segs for y in (s_[0][1], s_[1][1])] + [y for _, y in self.obstacles]
        return min(xs), min(ys), max(xs), max(ys)

    def legende_bas(self, lignes, police=LEG, ecart=0.45):
        x0, y0, _, _ = self.boite()
        return self.legende(x0, y0 - ecart, lignes, police=police)

    def axes(self, O, longueurs, noms=("x", "y", "z"), angles=(None, None, None), departs=(0, 0, 0)):
        """Axes de O ; chacun part du point de cote departs[k] sur l'axe (bout d'une arête du solide)."""
        O = fl(O)
        for k in range(3):
            e = [0.0, 0.0, 0.0]
            e[k] = float(longueurs[k])
            B = add(O, e)
            d0 = [0.0, 0.0, 0.0]
            d0[k] = float(departs[k])
            self.trait(add(O, d0), B, style=AXE, cache=AXE + ", dash pattern=on 2pt off 1.5pt", fleche=True, genre="axe")
            self.nommer(B, rf"${noms[k]}$", coul=MUET, angle=angles[k], dist=0.1)

    def code(self):
        return "\n".join(self.t + [r"\end{tikzpicture}"])


def coincidences(sc, mini=0.3, ecart=0.1):
    """Contrôle : points nommés distincts sur le dessin, et aucun sur un trait qui ne passe pas par lui."""
    noms = list(sc.noms.items())
    for i in range(len(noms)):
        for j in range(i + 1, len(noms)):
            a, b = sc.p(noms[i][1]), sc.p(noms[j][1])
            assert hypot(a[0] - b[0], a[1] - b[1]) >= mini, f"points confondus : {noms[i][0]}, {noms[j][0]}"
    for nom, P in noms:
        x, y = sc.p(P)
        for A, B, runs, genre in sc.traits:
            AP, AB = sub(P, A), sub(B, A)
            sur = norme(cross(AP, AB)) < 1e-6 * max(1.0, norme(AB)) and -1e-9 <= dot(AP, AB) <= dot(AB, AB) + 1e-9
            if sur:
                continue
            d = dist_point_seg((x, y), sc.p(A), sc.p(B))
            assert d >= ecart, f"coïncidence de perspective : {nom} sur le trait {A}–{B} ({d:.3f})"


SCENES = {}


def fin(nom, sc, controle=True):
    if controle:
        coincidences(sc)
    SCENES[nom] = sc
    return sc.code()


# ---------------------------------------------------------------------------
# Exercice 1 : la charpente d'un abri de jardin
# ---------------------------------------------------------------------------
S1 = 0.95
FACES1 = ["OABC", "OAED", "CBFG", "ODKGC", "AELFB", "DELK", "KLFG"]
TEINTES1 = {"OAED": FACE_B, "ODKGC": FACE_A, "DELK": DESSUS, "KLFG": DESSUS, "AELFB": FACE_A, "CBFG": FACE_B}


def abri(sc, teintes=None, noms="tous"):
    S = EX1
    ar = sc.solide(S, FACES1, teintes=teintes if teintes is not None else TEINTES1)
    sc.aretes(S, ar)
    return S


def nommer_sommets(sc, liste, angles=None):
    angles = angles or {}
    for c in liste:
        sc.nommer(EX1[c], rf"${c}$", angle=angles.get(c), nom=c)


def ex1_enonce():
    sc = Scene(S1, (2.2, 0.4))
    abri(sc)
    sc.axes(EX1["O"], (5.2, 4.3, 3.8), departs=(4, 3, 2))
    nommer_sommets(sc, "OABCDEFGKL")
    return fin("ex1_enonce", sc)


def ex1_corrige(q):
    sc = Scene(S1, (2.2, 0.4))
    S = EX1
    if q == 1:
        t = dict(TEINTES1)
        t["DELK"] = "otGreen!35"
        abri(sc, teintes=t)
        sc.vecteur(S["D"], S["E"], coul=ORANGE)
        sc.vecteur(S["K"], S["L"], coul=ORANGE)
        nommer_sommets(sc, "DELK")
        sc.legende_bas([(ORANGE, r"$\overrightarrow{DE}(4\,;0\,;0)$"),
                              (ORANGE, r"$\overrightarrow{KL}(4\,;0\,;0)$"),
                              (VERT, r"$\overrightarrow{DE} = \overrightarrow{KL}$"),
                              (VERT, r"$DELK$ : parallélogramme")])
    elif q == 2:
        abri(sc)
        K, L = S["K"], S["L"]
        fin_ligne = (7, F(3, 2), 3)
        sc.ligne(K, fin_ligne, ROUGE, genre="droite KL")
        for P, n_ in ((K, "K"), (EX1_M, "M"), (L, "L"), (EX1_S, "S")):
            sc.point(P, coul=ROUGE if n_ in "MS" else NAVY)
        sc.nommer(K, r"$K$", angle=110, nom="K")
        sc.nommer(EX1_M, r"$M$", angle=90, nom="M")
        sc.nommer(L, r"$L$", angle=90, nom="L")
        sc.nommer(EX1_S, r"$S$", angle=90, nom="S")
        sc.nommer(S["D"], r"$D$", nom="D")
        sc.nommer(S["E"], r"$E$", nom="E")
        sc.legende_bas([("otInk", r"$K$ : $t = 0$"), (ROUGE, r"$M$ : $t = 0{,}625$"),
                              ("otInk", r"$L$ : $t = 1$"), (ROUGE, r"$S$ : $t = 1{,}5$")])
    elif q == 3:
        t = dict(TEINTES1)
        t["DELK"] = "otGreen!30"
        abri(sc, teintes=t)
        D, E, K = S["D"], S["E"], S["K"]
        Q = add(D, mul(F(1, 4), sub(E, D)))
        sc.vecteur(D, Q, coul=ORANGE)
        sc.vecteur(Q, EX1_N, coul=VERT)
        sc.point(EX1_N, coul=NAVY)
        sc.point(EX1_P, coul=ROUGE)
        Pp = (2, F(3, 10), F(11, 5))
        sc.trait(EX1_P, Pp, style="otRed, line width=0.6pt, dash pattern=on 1pt off 1.5pt", cache=CACHE, genre="guide")
        sc.nommer(EX1_N, r"$N$", nom="N")
        sc.nommer(EX1_P, r"$P$", coul=ROUGE, nom="P", angle=180)
        nommer_sommets(sc, "DEK")
        sc.legende_bas([(ORANGE, r"$\dfrac{1}{4}\,\overrightarrow{DE}(1\,;0\,;0)$"),
                              (VERT, r"$\dfrac{1}{2}\,\overrightarrow{DK}(0\,;0{,}75\,;0{,}5)$"),
                              (NAVY, r"$N$ est dans le plan $(DEK)$"),
                              (ROUGE, r"$P$ est au-dessus du plan")])
    else:
        t = dict(TEINTES1)
        t["ODKGC"] = "otSky!35"
        abri(sc, teintes=t)
        sc.ligne(S["O"], S["G"], ORANGE, epais="1.6pt", genre="écharpe")
        sc.ligne(S["D"], S["K"], ORANGE, epais="1.6pt", genre="chevron")
        sc.ligne(add(S["K"], (-0.4, 0, 0)), (6, F(3, 2), 3), ROUGE, genre="droite KL")
        nommer_sommets(sc, "OGDKL")
        sc.legende_bas([(ORANGE, r"$\overrightarrow{OG} = 2\,\overrightarrow{DK}$"),
                              (ORANGE, r"$(OG) \parallel (DK)$"),
                              (ROUGE, r"$(OG)$ et $(KL)$ :"),
                              (ROUGE, r"non coplanaires")])
    return fin(f"ex1_q{q}", sc)


# ---------------------------------------------------------------------------
# Exercice 2 : la voile d'ombrage
# ---------------------------------------------------------------------------
S2 = 0.95
TERRASSE = [(-0.6, -0.6, 0), (6.2, -0.6, 0), (6.2, 5.2, 0), (-0.6, 5.2, 0)]
VOILE = "otOrange!30"
MAT = "otMuted!80!black, line width=2.2pt"


def terrasse(sc, voile=True, teinte=VOILE):
    A, B, C = (fl(EX2[c]) for c in "ABC")
    sc.face(TERRASSE, "otMuted!12")
    if voile:
        sc.face([A, B, C], teinte)
    for pied, haut in (((0, 0, 0), A), ((5, 0, 0), B), ((0, 4, 0), C)):
        sc.trait(pied, haut, style=MAT, cache=CACHE, genre="mât")
    if voile:
        for P, Q in ((A, B), (B, C), (C, A)):
            sc.trait(P, Q, style="otOrange!80!black, line width=1.1pt", genre="bord de la voile")
    return A, B, C


def ex2_enonce():
    sc = Scene(S2, (2.4, 0.6), vue=2)
    A, B, C = terrasse(sc)
    sc.axes((0, 0, 0), (6.6, 5.8, 4.2))
    for c in "ABC":
        sc.nommer(EX2[c], rf"${c}$", nom=c)
    sc.nommer((0, 0, 0), r"$O$", nom="O")
    return fin("ex2_enonce", sc)


def ex2_corrige(q):
    if q == 4:
        return ex2_hauteur()
    sc = Scene(S2, (2.4, 0.6), vue=2)
    A, B, C = terrasse(sc, teinte="otOrange!22")
    if q == 1:
        sc.vecteur(A, B, coul=NAVY)
        sc.vecteur(A, C, coul=NAVY)
        sc.arc(A, sub(B, A), sub(C, A), 0.9, coul=ORANGE)
        for c in "ABC":
            sc.nommer(EX2[c], rf"${c}$", nom=c)
        sc.legende_bas([(NAVY, r"$\overrightarrow{AB}(5\,;0\,;-1)$"), (NAVY, r"$\overrightarrow{AC}(0\,;4\,;-1)$"),
                              ("otInk", r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = 1$"),
                              (ORANGE, r"$\widehat{BAC} \approx 87{,}3^\circ$")])
    elif q in (2, 3):
        G = moyenne([A, B, C])
        n = (4, 5, 20)
        Gn = add(G, mul(1.5 / norme(n), n))
        sc.vecteur(G, Gn, coul=VERT)
        sc.angle_droit(G, sub(B, A), n, a=0.22)
        sc.point(G, coul=VERT)
        sc.nommer(Gn, r"$\vec{n}$", coul=VERT)
        for c in "ABC":
            sc.nommer(EX2[c], rf"${c}$", nom=c)
        if q == 2:
            sc.legende_bas([(VERT, r"$\vec{n}(4\,;5\,;20)$"),
                                  ("otInk", r"$\vec{n} \cdot \overrightarrow{AB} = 20 + 0 - 20 = 0$"),
                                  ("otInk", r"$\vec{n} \cdot \overrightarrow{AC} = 0 + 20 - 20 = 0$")])
        else:
            sc.legende_bas([(VERT, r"$4x + 5y + 20z - 60 = 0$"),
                                  ("otInk", r"$A$ : $0 + 0 + 60 - 60 = 0$"),
                                  ("otInk", r"$B$ : $20 + 0 + 40 - 60 = 0$"),
                                  ("otInk", r"$C$ : $0 + 20 + 40 - 60 = 0$")])
    return fin(f"ex2_q{q}", sc)


def ex2_hauteur():
    """Coupe verticale par le pied T du lampadaire, à l'échelle (1 m = 1,3 cm)."""
    k = 1.3
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    zR = (60 - 4 * EX2_T[0] - 5 * EX2_T[1]) / F(20)
    x0 = 1.6
    t.append(rf"\fill[otMuted!12] (0,{f2(-0.35)}) rectangle (4.2,0);")
    t.append(r"\draw[otMuted, line width=0.8pt] (0,0) -- (4.2,0);")
    t.append(rf"\draw[otOrange!85!black, line width=2.4pt] ({f2(x0)},0) -- ({f2(x0)},{f2(float(EX2_LAMPE) * k)});")
    t.append(rf"\fill[otOrange!85!black] ({f2(x0)},{f2(float(EX2_LAMPE) * k)}) circle (0.09);")
    t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] ({f2(x0)},{f2(float(EX2_LAMPE) * k)}) -- ({f2(x0)},{f2(float(zR) * k)});")
    t.append(rf"\fill[otOrange!30] ({f2(x0 - 1.3)},{f2(float(zR) * k)}) rectangle ({f2(x0 + 1.3)},{f2(float(zR) * k + 0.1)});")
    t.append(rf"\draw[otOrange!80!black, line width=1.1pt] ({f2(x0 - 1.3)},{f2(float(zR) * k)}) -- ({f2(x0 + 1.3)},{f2(float(zR) * k)});")
    t.append(rf"\fill[otNavy] ({f2(x0)},{f2(float(zR) * k)}) circle (0.06);")
    t.append(rf"\fill[otNavy] ({f2(x0)},0) circle (0.06);")
    etiq(t, x0 - 0.08, -0.08, r"$T$", ancre="north east")
    etiq(t, x0 - 0.08, float(zR) * k + 0.12, r"$R$", ancre="south east")
    etiq(t, x0 - 1.3, float(zR) * k + 0.14, r"voile", ancre="south west", coul="otOrange!85!black", police=PETIT)
    etiq(t, x0 + 0.18, float(EX2_LAMPE) * k * 0.55, r"lampadaire", ancre="west", coul="otOrange!85!black", police=PETIT)
    xc = x0 - 0.75
    t.append(rf"\draw[cote] ({f2(xc)},0) -- ({f2(xc)},{f2(float(zR) * k)});")
    etiq(t, xc - 0.08, float(zR) * k / 2, rf"${dec(zR)}$ m", ancre="east")
    xc2 = x0 + 0.55
    t.append(rf"\draw[cote] ({f2(xc2)},{f2(float(EX2_LAMPE) * k)}) -- ({f2(xc2)},{f2(float(zR) * k)});")
    t.append(rf"\draw[otMuted!70, line width=0.4pt] ({f2(x0 + 0.08)},{f2(float(EX2_LAMPE) * k)}) -- ({f2(xc2 + 0.1)},{f2(float(EX2_LAMPE) * k)});")
    etiq(t, xc2 + 0.1, (float(EX2_LAMPE) + float(zR)) / 2 * k, rf"${dec(zR - EX2_LAMPE)}$ m", ancre="west")
    y = -0.75
    for coul, txt in ((VERT, r"$4 \times 1 + 5 \times 2 + 20z - 60 = 0$"), (VERT, r"$20z = 46$, donc $z = 2{,}3$"),
                      ("otInk", r"$2{,}3 > 2{,}1$ : il reste $0{,}2$ m")):
        t.append(rf"\node[anchor=north west, text={coul}, font={LEG}, inner sep=0pt] at (0,{f2(y)}) {{{txt}}};")
        y -= 0.56
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le drone au-dessus d'une piste de ski
# ---------------------------------------------------------------------------
S3 = 0.125
EX3_W0 = (8, 4, 14)                                         # point de la piste où l'on dessine le vecteur normal
MASSIF = {"O": (0, 0, 0), "A": (40, 0, 0), "B": (40, 20, 0), "C": (0, 20, 0),
          "A2": (40, 0, 30), "B2": (40, 20, 30), "C2": (0, 20, 10), "O2": (0, 0, 10)}
FACES3 = [("O", "A", "B", "C"), ("O", "A", "A2", "O2"), ("A", "B", "B2", "A2"), ("O2", "A2", "B2", "C2"),
          ("O", "O2", "C2", "C"), ("C", "B", "B2", "C2")]


def massif(sc, piste="otSky!35"):
    S = MASSIF
    centre = moyenne(list(S.values()))
    aretes = []
    teintes = {("O2", "A2", "B2", "C2"): piste, ("O", "A", "A2", "O2"): "otMuted!22", ("O", "O2", "C2", "C"): "otMuted!32"}
    for noms in FACES3:
        pts = [fl(S[c]) for c in noms]
        n = cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))
        if dot(n, sub(pts[0], centre)) < 0:
            n = mul(-1, n)
        sc.faces.append(pts)
        if dot(n, sc.d) > 1e-9 and noms in teintes:
            sc.remplir(pts, teintes[noms])
        for i in range(len(noms)):
            a = tuple(sorted((noms[i], noms[(i + 1) % len(noms)])))
            if a not in aretes:
                aretes.append(a)
    for a, b in aretes:
        sc.trait(S[a], S[b], genre="arête")


def drone(sc, P):
    """Pictogramme du drone (petit corps et deux rotors), centré au point P du dessin."""
    x, y = sc.p(P)
    sc.t.append(rf"\draw[otNavy, line width=0.8pt] ({f2(x - 0.26)},{f2(y + 0.1)}) -- ({f2(x + 0.26)},{f2(y + 0.1)});")
    for dx in (-0.26, 0.26):
        sc.t.append(rf"\draw[otNavy, line width=0.8pt] ({f2(x + dx - 0.12)},{f2(y + 0.16)}) -- ({f2(x + dx + 0.12)},{f2(y + 0.16)});")
    sc.t.append(rf"\fill[otNavy] ({f2(x)},{f2(y)}) circle (0.065);")
    sc.segs.append(((x - 0.4, y + 0.1), (x + 0.4, y + 0.1)))


def scene3():
    sc = Scene(S3, (3.0, 0.5), vue=3)
    massif(sc)
    sc.axes((0, 0, 0), (47, 27, 17), departs=(40, 20, 10), angles=(None, None, 180))
    sc.nommer((0, 0, 0), r"$O$", nom="O", angle=225)
    return sc


def ex3_enonce():
    sc = scene3()
    drone(sc, EX3_D)
    sc.nommer(EX3_D, r"$D$", nom="D", angle=0, dist=0.42)
    sc.nommer((24, 12, 22), r"piste", coul=NAVY, police=PETIT, angle=90, dist=0.0)
    return fin("ex3_enonce", sc)


def ex3_corrige(q):
    sc = scene3()
    D, V = fl(EX3_D), fl(EX3_V)
    n = (-1, 0, 2)
    if q == 1:
        sc.ligne(D, V, VERT, genre="verticale DV")
        W0 = fl(EX3_W0)
        Vn = add(W0, mul(9 / norme(n), n))
        sc.vecteur(W0, Vn, coul=ORANGE)
        sc.angle_droit(W0, (0, 1, 0), n, a=0.2, coul=ORANGE)
        sc.point(V)
        sc.nommer(V, r"$V$", nom="V", angle=200)
        sc.nommer(Vn, r"$\vec{n}$", coul=ORANGE)
        sc.texte_segment(D, V, r"$15$ m", coul=VERT, angle=0)
        sc.legende_bas([(ORANGE, r"$\vec{n}(-1\,;0\,;2)$"), ("otInk", r"$V$ : $-20 + 40 - 20 = 0$"), (VERT, r"$DV = 35 - 20 = 15$ m")])
    elif q == 2:
        I = add(D, mul(10, EX3_U))
        sc.vecteur(D, add(D, mul(4, EX3_U)), coul=ROUGE, epais="1.3pt")
        sc.ligne(add(D, mul(4, EX3_U)), I, ROUGE)
        sc.point(I, coul=ROUGE)
        sc.nommer(I, r"$I$", nom="I", angle=0)
        sc.legende_bas([(ROUGE, r"$\vec{u}(-1\,;0\,;-2)$"), ("otInk", r"$30 - 3t = 0$ : $t = 10$"),
                        (ROUGE, r"$I(10\,;10\,;15)$")])
    elif q == 3:
        H = (26, 10, 23)
        sc.ligne(D, V, MUET, epais="0.8pt", genre="verticale DV")
        sc.ligne(D, H, VERT, epais="1.4pt", genre="DH")
        sc.angle_droit(H, (0, 1, 0), sub(D, H), a=0.2)
        sc.point(H, coul=VERT)
        sc.point(V)
        sc.nommer(H, r"$H$", nom="H", angle=180)
        sc.nommer(V, r"$V$", nom="V", angle=330)
        sc.legende_bas([(VERT, r"$H(26\,;10\,;23)$"), (VERT, r"$DH = 6\sqrt{5} \approx 13{,}4$ m"),
                              (MUET, r"$DV = 15$ m")])
    else:
        H = (26, 10, 23)
        D2 = add(D, mul(5, EX3_W))
        H2 = add(H, mul(5, EX3_W))
        sc.ligne(H, H2, MUET, epais="0.8pt", genre="trace sur la piste")
        sc.ligne(D, H, VERT, epais="1.3pt", genre="DH")
        sc.ligne(D2, H2, VERT, epais="1.3pt", genre="D2H2")
        sc.vecteur(D, D2, coul=ROUGE, epais="1.3pt")
        sc.point(H, coul=VERT)
        sc.point(H2, coul=VERT)
        sc.nommer(D2, r"$D'$", nom="D'", angle=170)
        sc.legende_bas([(ROUGE, r"$\vec{w}(-2\,;1\,;-1)$"), ("otInk", r"$\vec{n} \cdot \vec{w} = 2 + 0 - 2 = 0$"),
                              (VERT, r"distance : $6\sqrt{5} \approx 13{,}4$ m")])
    drone(sc, EX3_D)
    sc.nommer(EX3_D, r"$D$", nom="D", angle=150, dist=0.42)
    return fin(f"ex3_q{q}", sc)


# ---------------------------------------------------------------------------
# Exercice 4 (type bac) : la sculpture en forme de tétraèdre
# ---------------------------------------------------------------------------
S4 = 0.95
FACES4 = ["ABC", "ABD", "ACD", "BCD"]
TEINTES4 = {"ABD": FACE_A, "ACD": FACE_B, "BCD": DESSUS, "ABC": FACE_A}
H4 = (1, 1, 3)


def tetra(sc, teintes=None, transparentes=None):
    ar = sc.solide(EX4, FACES4, teintes=teintes if teintes is not None else TEINTES4, transparentes=transparentes)
    sc.aretes(EX4, ar)


def repere4(sc):
    O = (0, 0, 0)
    for k, nom in enumerate((r"$\vec{\imath}$", r"$\vec{\jmath}$", r"$\vec{k}$")):
        e = [0, 0, 0]
        e[k] = 1
        sc.trait(O, e, style=AXE + ", line width=0.8pt", fleche=True, genre="repère")
        sc.nommer(e, nom, coul=MUET, dist=0.08)
    sc.nommer(O, r"$O$", coul=MUET, nom="O")


def ex4_enonce():
    sc = Scene(S4, (1.2, 0.3), vue=4)
    tetra(sc)
    repere4(sc)
    for c in "ABCD":
        sc.nommer(EX4[c], rf"${c}$", nom=c)
    return fin("ex4_enonce", sc)


def ex4_corrige(q):
    sc = Scene(S4, (1.2, 0.3), vue=4)
    A, B, C, D = (fl(EX4[c]) for c in "ABCD")
    if q == 1:
        sc.face([A, B, C], "otGreen!28")
        for P, Q in ((A, B), (B, C), (C, A)):
            sc.trait(P, Q, genre="côté")
        sc.angle_droit(A, sub(B, A), sub(C, A), a=0.28)
        repere4(sc)
        for c in "ABC":
            sc.nommer(EX4[c], rf"${c}$", nom=c)
        sc.texte_segment(A, B, r"$2\sqrt{2}$", coul=VERT)
        sc.texte_segment(A, C, r"$3\sqrt{2}$", coul=VERT)
        sc.legende_bas([("otInk", r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = -2 + 2 + 0 = 0$"),
                              (VERT, r"aire $= \tfrac{1}{2} \times 2\sqrt{2} \times 3\sqrt{2} = 6$")])
    elif q == 2:
        sc.face([A, B, C], "otGreen!22")
        for P, Q in ((A, B), (B, C), (C, A)):
            sc.trait(P, Q, genre="côté")
        G = moyenne([A, B, C])
        Gn = add(G, mul(1.8 / 3, EX4_N))
        sc.vecteur(G, Gn, coul=ORANGE, cache_permis=True)
        sc.angle_droit(G, sub(B, A), EX4_N, a=0.22, coul=ORANGE)
        sc.point(G, coul=ORANGE)
        repere4(sc)
        for c in "ABC":
            sc.nommer(EX4[c], rf"${c}$", nom=c)
        sc.nommer(Gn, r"$\vec{n}$", coul=ORANGE)
        sc.legende_bas([(ORANGE, r"$\vec{n}(2\,;-2\,;1)$"),
                              ("otInk", r"$\vec{n} \cdot \overrightarrow{AB} = 4 - 4 + 0 = 0$"),
                              ("otInk", r"$\vec{n} \cdot \overrightarrow{AC} = -2 - 2 + 4 = 0$"),
                              (VERT, r"$2x - 2y + z - 3 = 0$")])
    elif q == 3:
        tetra(sc)
        sc.ligne(add(D, mul(F(6, 10), EX4_N)), add(D, mul(-3, EX4_N)), ROUGE, epais="1.2pt", genre="droite Delta")
        sc.point(D, coul=ROUGE)
        for c in "ABCD":
            sc.nommer(EX4[c], rf"${c}$", nom=c)
        sc.nommer(add(D, mul(F(6, 10), EX4_N)), r"$\Delta$", coul=ROUGE)
        sc.legende_bas([(ROUGE, r"$\Delta$ : $x = 5 + 2t$"), (ROUGE, r"$\phantom{\Delta : }\ y = -3 - 2t$"),
                              (ROUGE, r"$\phantom{\Delta : }\ z = 5 + t$")])
    else:
        transp = {"ABC": "otGreen!30"} if q == 5 else None
        tetra(sc, transparentes=transp)
        sc.ligne(D, H4, VERT, epais="1.3pt", genre="hauteur DH")
        sc.point(H4, coul=VERT)
        for c in "ABCD":
            sc.nommer(EX4[c], rf"${c}$", nom=c)
        sc.nommer(H4, r"$H$", coul=VERT, nom="H")
        if q == 4:
            sc.legende_bas([("otInk", r"$18 + 9t = 0$ : $t = -2$"), (VERT, r"$H(1\,;1\,;3)$"), (VERT, r"$DH = 6$ dm")])
        else:
            sc.legende_bas([(VERT, r"base : $6$ dm², hauteur : $6$ dm"), ("otInk", r"$V = \tfrac{1}{3} \times 6 \times 6 = 12$ dm³"),
                                  ("otInk", r"$12 \times 1{,}2 = 14{,}4$ kg")])
    return fin(f"ex4_q{q}", sc)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Géométrie dans l’espace};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Vecteurs, droites et plans", "Produit scalaire, plan", "Droite et plan, distance", "Type bac : le tétraèdre"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    essai = Scene(0.42, (0.0, 0.0), vue=4)
    xs = [essai.p(P_)[0] for P_ in EX4.values()]
    ys = [essai.p(P_)[1] for P_ in EX4.values()]
    sc = Scene(0.42, (8.45 - max(xs), 0.45 - min(ys)), vue=4)
    tetra(sc)
    sc.ligne(fl(EX4["D"]), H4, VERT, epais="1.1pt", genre="hauteur DH")
    t += sc.t[1:]
    t.append(r"\end{tikzpicture}")
    SCENES["carte"] = sc
    return "\n".join(t)


FIGURES = {
    "charpente-abri-de-jardin-prisme-dans-un-repere": ex1_enonce(),
    "vecteurs-de-et-kl-egaux-parallelogramme-delk": ex1_corrige(1),
    "representation-parametrique-du-faitage-kl": ex1_corrige(2),
    "point-n-dans-le-plan-dek-decomposition": ex1_corrige(3),
    "droites-og-et-kl-non-coplanaires": ex1_corrige(4),
    "voile-d-ombrage-triangle-abc-dans-l-espace": ex2_enonce(),
    "angle-bac-de-la-voile-produit-scalaire": ex2_corrige(1),
    "vecteur-normal-n-4-5-20-au-plan-abc": ex2_corrige(2),
    "equation-cartesienne-du-plan-4x-5y-20z-60": ex2_corrige(3),
    "hauteur-de-la-voile-au-dessus-du-lampadaire": ex2_corrige(4),
    "drone-au-dessus-d-une-piste-de-ski-plan-incline": ex3_enonce(),
    "vecteur-normal-et-hauteur-verticale-du-drone": ex3_corrige(1),
    "trajectoire-du-drone-intersection-droite-plan": ex3_corrige(2),
    "projete-orthogonal-h-distance-du-drone-a-la-piste": ex3_corrige(3),
    "trajectoire-parallele-au-plan-distance-constante": ex3_corrige(4),
    "sculpture-tetraedre-abcd-dans-un-repere": ex4_enonce(),
    "triangle-abc-rectangle-en-a-aire-6-dm2": ex4_corrige(1),
    "vecteur-normal-2-moins-2-1-plan-abc": ex4_corrige(2),
    "droite-delta-orthogonale-au-plan-abc-par-d": ex4_corrige(3),
    "projete-orthogonal-h-de-d-sur-le-plan-abc": ex4_corrige(4),
    "volume-du-tetraedre-12-dm3": ex4_corrige(5),
    "carte-exercices-geometrie-espace-terminale": carte(),
}
