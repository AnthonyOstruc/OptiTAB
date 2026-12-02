# -*- coding: utf-8 -*-
"""Figures de la notion 138 (6e : solides, assemblages et volumes), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion> [--planche]

Outils repris de la notion 5e 277 (perspective cavalière : angle 40°, coefficient 0,6).
Les faces visibles d'un solide convexe sont calculées (normale extérieure tournée
vers l'observateur) : toute arête qui ne borde aucune face visible est tracée en
pointillés. Assemblages de cubes : ensemble de cubes (i, j, k) dessinés du fond vers
l'avant, du bas vers le haut, de gauche à droite (peintre), seules les faces avant,
dessus et droite étant visibles. Un solide transparent (boîte, aquarium) a ses arêtes
visibles tracées DEVANT ce qu'il contient.
Énoncés : données en orange. Corrigés : éléments comptés ou cherchés en vert.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  solide/.style={otNavy,line width=.9pt,line join=round},
  cache/.style={otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt},
  fin/.style={otNavy!60,line width=.45pt},
  face/.style={fill=otSky},
  rep/.style={otGreenDark,line width=1.5pt,line join=round,line cap=round},
  repc/.style={otGreenDark,line width=1.1pt,dash pattern=on 3pt off 2pt},
  vert/.style={otGreenDark,line width=.95pt,line join=round},
  vertc/.style={otGreenDark,line width=.7pt,dash pattern=on 2.5pt off 2pt},
  donnee/.style={otOrange!85!black,line width=1.1pt},
  hauteurT/.style={otOrange!85!black,line width=.8pt,dash pattern=on 3pt off 2pt},
  lien/.style={otMuted,line width=.4pt},
  cube/.style={draw=otNavy!80,line width=.45pt,line join=round},
}
"""

K, ALPHA = 0.6, math.radians(40)
CX, CY = K * math.cos(ALPHA), K * math.sin(ALPHA)
VUE = (CX, -1.0, CY)          # direction de l'observateur (devant, à droite, au-dessus)
OR = "otOrange!80!black"      # texte des données
VE = "otGreenDark"            # texte des réponses
NV = "otNavy"
ANG = "otNavy,line width=.5pt"
ANGO = "otOrange!85!black,line width=.5pt"
ANGV = "otGreenDark,line width=.5pt"
BASE_E = "otOrange!22"        # base colorée (cours)
BASE_V = "otGreen!30"         # base colorée (corrigé)

FIGURES = {}
TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait


def f(x):
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def Q(p):
    return f"({f(p[0])},{f(p[1])})"


def tikz(L, opts=""):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(x for x in L if x) + "\n\\end{tikzpicture}"


# ---------------------------------------------------------------- vecteurs
def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def unit(a):
    n = math.sqrt(dot(a, a))
    return tuple(x / n for x in a)


def moy(pts):
    return tuple(sum(c) / len(pts) for c in zip(*pts))


def lerp(p, q, t):
    return tuple(a + t * (b - a) for a, b in zip(p, q))


# ---------------------------------------------------------------- étiquettes
ANCRES = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]


def ancre(theta):
    return ANCRES[round((theta % 360) / 45) % 8]


def nd(p, texte, theta, d=0.06, color="otInk", extra=""):
    """Texte posé dans la direction theta (degrés) du point 2D p, à la distance d."""
    t = math.radians(theta)
    x, y = p[0] + d * math.cos(t), p[1] + d * math.sin(t)
    return rf"\node[anchor={ancre(theta)},text={color},inner sep=1.6pt{extra}] at ({f(x)},{f(y)}) {{{texte}}};"


def txt(p, texte, anchor="center", color="otInk", extra=""):
    return rf"\node[anchor={anchor},text={color},inner sep=1.6pt{extra}] at {Q(p)} {{{texte}}};"


def titre(p, texte, anchor="north", color=NV):
    return txt(p, texte, anchor, color, r",align=center,font=\bfseries")


def milieu(p, q, texte, side=1, d=0.08, color="otInk", extra="", t=0.5):
    """Texte à côté du segment [pq] (2D) : à gauche (side=1) ou à droite (side=-1) du sens p→q."""
    m = lerp(p, q, t)
    ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) + (90 if side > 0 else -90)
    return nd(m, texte, ang, d, color, extra)


def pt(p, color=NV, r=1.4):
    return rf"\fill[{color}] {Q(p)} circle ({r}pt);"


def seg(p, q, style):
    return rf"\draw[{style}] {Q(p)} -- {Q(q)};"


def poly2(pts, style, cycle=True):
    return rf"\draw[{style}] " + " -- ".join(Q(p) for p in pts) + (" -- cycle;" if cycle else ";")


def fill2(pts, style):
    return rf"\fill[{style}] " + " -- ".join(Q(p) for p in pts) + " -- cycle;"


def lien(p, q):
    return seg(p, q, "lien")


def cote2(p, q, texte, side=1, d=0.3, color="otInk", ext=True):
    """Flèche de cote parallèle à [pq], décalée de d du côté side, texte à l'extérieur."""
    vx, vy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(vx, vy)
    nx, ny = (-vy / n, vx / n) if side > 0 else (vy / n, -vx / n)
    a = (p[0] + d * nx, p[1] + d * ny)
    b = (q[0] + d * nx, q[1] + d * ny)
    L = [rf"\draw[cote] {Q(a)} -- {Q(b)};"]
    if ext:
        L.append(rf"\draw[otMuted!70,line width=.4pt] {Q(p)} -- ({f(p[0]+(d+0.06)*nx)},{f(p[1]+(d+0.06)*ny)}) "
                 rf"{Q(q)} -- ({f(q[0]+(d+0.06)*nx)},{f(q[1]+(d+0.06)*ny)});")
    L.append(milieu(a, b, texte, side, 0.05, color))
    return L


def angle_droit2(o, u, v, e=0.16, style=ANG):
    """Angle droit en o (2D) entre les directions u et v."""
    u, v = unit(u), unit(v)
    a = (o[0] + e * u[0], o[1] + e * u[1])
    b = (a[0] + e * v[0], a[1] + e * v[1])
    c = (o[0] + e * v[0], o[1] + e * v[1])
    return rf"\draw[{style}] {Q(a)} -- {Q(b)} -- {Q(c)};"


def codage(p, q, n=1, color=NV):
    """n petits traits perpendiculaires au milieu de [pq] (longueurs égales)."""
    m = lerp(p, q, 0.5)
    u = unit(sub(q, p))
    nrm = (-u[1], u[0])
    L = []
    for k in range(n):
        dk = (k - (n - 1) / 2) * 0.07
        c = add(m, mul(dk, u))
        L.append(seg(add(c, mul(0.09, nrm)), add(c, mul(-0.09, nrm)), f"{color},line width=.7pt"))
    return L


# ---------------------------------------------------------------- projection et solides convexes
class Vue:
    def __init__(self, s=1.0, o=(0.0, 0.0)):
        self.s, self.o = s, o

    def __call__(self, x, y=None, z=None):
        if y is None:
            x, y, z = x
        return (self.o[0] + self.s * (x + CX * y), self.o[1] + self.s * (z + CY * y))


class Solide:
    """Polyèdre convexe : V = {nom: (x, y, z)}, F = [(noms des sommets d'une face)]."""

    def __init__(self, V, F, vue):
        self.V, self.F, self.vue = V, F, vue
        c = moy(list(V.values()))
        self.vis = {}
        for face in F:
            p0, p1, p2 = (V[k] for k in face[:3])
            n = cross(sub(p1, p0), sub(p2, p0))
            if dot(n, sub(moy([V[k] for k in face]), c)) < 0:
                n = mul(-1, n)
            self.vis[face] = dot(n, VUE) > 1e-9
        self.aretes = {}
        for face in F:
            for i in range(len(face)):
                e = tuple(sorted((face[i], face[(i + 1) % len(face)])))
                self.aretes[e] = self.aretes.get(e, False) or self.vis[face]

    def p(self, k):
        return self.vue(self.V[k]) if isinstance(k, str) else self.vue(k)

    def faces_visibles(self):
        return [fa for fa in self.F if self.vis[fa]]

    def cachees(self):
        return sorted(e for e, v in self.aretes.items() if not v)

    def dessin(self, fond="face", vis="solide", cach="cache", speciaux=None, sans=(), remplis=None):
        """speciaux = {("A","B"): style} remplace le style d'une arête ; sans = arêtes non tracées ;
        remplis = {face: couleur} colore une face VISIBLE (une face cachée n'est jamais remplie)."""
        speciaux = {tuple(sorted(k)): v for k, v in (speciaux or {}).items()}
        sans = [tuple(sorted(k)) for k in sans]
        remplis = remplis or {}
        L = []
        if fond:
            for fa in self.faces_visibles():
                L.append(fill2([self.p(k) for k in fa], remplis.get(fa, fond)))
        for e, v in self.aretes.items():
            if not v and e not in speciaux and e not in sans:
                L.append(seg(self.p(e[0]), self.p(e[1]), cach))
        for e, v in self.aretes.items():
            if v and e not in speciaux and e not in sans:
                L.append(seg(self.p(e[0]), self.p(e[1]), vis))
        for e, st in speciaux.items():
            L.append(seg(self.p(e[0]), self.p(e[1]), st))
        return L

    def visible(self, a, b):
        return self.aretes[tuple(sorted((a, b)))]


def pave(a, b, c, vue, noms="ABCDEFGH"):
    """(0,0,0) (a,0,0) (a,b,0) (0,b,0) puis les mêmes à l'altitude c."""
    A, B, C, D, E, F_, G, H = noms
    V = {A: (0, 0, 0), B: (a, 0, 0), C: (a, b, 0), D: (0, b, 0),
         E: (0, 0, c), F_: (a, 0, c), G: (a, b, c), H: (0, b, c)}
    F = [(A, B, C, D), (E, F_, G, H), (A, B, F_, E), (B, C, G, F_), (C, D, H, G), (D, A, E, H)]
    return Solide(V, F, vue)


def prisme_vertical(base, h, vue, bas=None, haut=None):
    """Prisme droit debout : base = [(x, y)] dans le plan z = 0, hauteur h (axe z)."""
    n = len(base)
    bas = bas or [f"a{i}" for i in range(n)]
    haut = haut or [f"b{i}" for i in range(n)]
    V = {bas[i]: (base[i][0], base[i][1], 0) for i in range(n)}
    V.update({haut[i]: (base[i][0], base[i][1], h) for i in range(n)})
    F = [tuple(bas), tuple(haut)] + [(bas[i], bas[(i + 1) % n], haut[(i + 1) % n], haut[i]) for i in range(n)]
    return Solide(V, F, vue)


def prisme_couche(base, L, vue, av=None, ar=None):
    """Prisme droit couché : base = [(x, z)] dans le plan de face y = 0, longueur L vers l'arrière."""
    n = len(base)
    av = av or [f"a{i}" for i in range(n)]
    ar = ar or [f"b{i}" for i in range(n)]
    V = {av[i]: (base[i][0], 0, base[i][1]) for i in range(n)}
    V.update({ar[i]: (base[i][0], L, base[i][1]) for i in range(n)})
    F = [tuple(av), tuple(ar)] + [(av[i], av[(i + 1) % n], ar[(i + 1) % n], ar[i]) for i in range(n)]
    return Solide(V, F, vue)


# ---------------------------------------------------------------- cylindres (axe vertical)
RY = 0.3  # aplatissement des ellipses


def arc_ellipse(xc, yb, r, a0, a1, style):
    return (rf"\draw[{style}] ({f(xc + r*math.cos(math.radians(a0)))},{f(yb + RY*r*math.sin(math.radians(a0)))}) "
            rf"arc[start angle={f(a0)},end angle={f(a1)},x radius={f(r)},y radius={f(RY*r)}];")


def ellipse(c, r, style, fill=False):
    op = "fill" if fill else "draw"
    return rf"\{op}[{style}] {Q(c)} ellipse[x radius={f(r)},y radius={f(RY*r)}];"


def cylindre(xc, yb, r, h, fond="face", vis="solide", cach="cache", dessus=None, dessus_trait=None):
    """Cylindre d'axe vertical, base inférieure centrée en (xc, yb). dessus = couleur du disque du haut."""
    yt = yb + h
    L = []
    if fond:
        L.append(rf"\fill[{fond}] ({f(xc-r)},{f(yb)}) -- ({f(xc-r)},{f(yt)}) -- ({f(xc+r)},{f(yt)}) -- ({f(xc+r)},{f(yb)}) "
                 rf"arc[start angle=0,end angle=-180,x radius={f(r)},y radius={f(RY*r)}] -- cycle;")
        L.append(ellipse((xc, yt), r, fond, fill=True))
    if dessus:
        L.append(ellipse((xc, yt), r, dessus, fill=True))
    L += [arc_ellipse(xc, yb, r, 0, 180, cach), arc_ellipse(xc, yb, r, 180, 360, vis),
          ellipse((xc, yt), r, dessus_trait or vis),
          rf"\draw[{vis}] ({f(xc-r)},{f(yb)}) -- ({f(xc-r)},{f(yt)}) ({f(xc+r)},{f(yb)}) -- ({f(xc+r)},{f(yt)});"]
    return L


def haut_ellipse(xc, yt, r, t=0.5, marge=0.03):
    """Point juste au-dessus de l'arc arrière de l'ellipse du haut, à l'abscisse xc + t r."""
    return (xc + t * r, yt + RY * r * math.sqrt(1 - t * t) + marge)


def sous_ellipse(xc, yb, r, t=0.5, marge=0.05):
    """Point juste sous l'arc avant de l'ellipse du bas, à l'abscisse xc + t r."""
    return (xc + t * r, yb - RY * r * math.sqrt(1 - t * t) - marge)


def cyl_donnees(xc, yb, r, h, lab_r=None, lab_d=None, lab_h=None, corrige=False, h_gauche=True,
                lab_b=None, fond="face"):
    """Cylindre avec ses données (orange). Corrigé : disque du haut (base) et hauteur en vert."""
    yt = yb + h
    L = cylindre(xc, yb, r, h, fond=fond, dessus=BASE_V if corrige else None,
                 dessus_trait="vert" if corrige else None)
    if lab_r:
        L += [seg((xc, yt), (xc + r, yt), "donnee"), pt((xc, yt), OR, 1.2),
              txt(haut_ellipse(xc, yt, r, 0.5), lab_r, "south", OR)]
    if lab_d:
        L += [seg((xc - r, yt), (xc + r, yt), "donnee"), pt((xc, yt), OR, 1.2),
              txt(haut_ellipse(xc, yt, r, 0.0), lab_d, "south", OR)]
    xg = xc - r if h_gauche else xc + r
    if corrige:
        L.append(seg((xg, yb), (xg, yt), "rep"))
        if lab_h:
            L.append(nd((xg, yb + h / 2), lab_h, 180 if h_gauche else 0, 0.1, VE))
    elif lab_h:
        L += cote2((xg, yb), (xg, yt), lab_h, 1 if h_gauche else -1, 0.22, OR)
    if lab_b:
        L.append(txt(sous_ellipse(xc, yb, r, 0.0, 0.08), lab_b, "north", VE))
    return L


# ---------------------------------------------------------------- empilements de cubes
COUL_CUBE = {  # (avant, dessus, droite)
    "bleu": ("otNavy!13", "otNavy!5", "otNavy!24"),
    "vert": ("otGreen!38", "otGreen!20", "otGreen!55"),
}


def empilement(vue, H, couleur=None):
    """H = {(i, j): hauteur} (i : colonne vers la droite, j : rangée vers l'arrière).
    couleur(i, j, k) -> "bleu" | "vert". Dessin du fond vers l'avant, du bas vers le haut, de gauche à droite."""
    L = []
    cells = sorted(H, key=lambda c: (-c[1], c[0]))
    hmax = max(H.values()) if H else 0
    for j in sorted({c[1] for c in H}, reverse=True):
        for k in range(hmax):
            for i in sorted({c[0] for c in H}):
                if (i, j) not in H or k >= H[(i, j)]:
                    continue
                c = (couleur(i, j, k) if couleur else None) or "bleu"
                av, de, dr = COUL_CUBE[c]
                P = lambda x, y, z: vue(i + x, j + y, k + z)
                L.append(rf"\filldraw[cube,fill={av}] " + " -- ".join(Q(P(*p)) for p in ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))) + " -- cycle;")
                L.append(rf"\filldraw[cube,fill={de}] " + " -- ".join(Q(P(*p)) for p in ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))) + " -- cycle;")
                L.append(rf"\filldraw[cube,fill={dr}] " + " -- ".join(Q(P(*p)) for p in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))) + " -- cycle;")
    return L


def vue_colonnes(x0, y0, hauteurs, u, couleur="otNavy!13", trait="otNavy!80"):
    """Vue de face / de côté : colonnes de carrés posées sur la ligne y0."""
    L = []
    for i, n in enumerate(hauteurs):
        for k in range(n):
            L.append(rf"\filldraw[fill={couleur},draw={trait},line width=.5pt] ({f(x0+i*u)},{f(y0+k*u)}) rectangle ({f(x0+(i+1)*u)},{f(y0+(k+1)*u)});")
    return L


def plan_cote(x0, y0, grille, u, color="otInk", fond="otNavy!5"):
    """Vue de dessus codée : grille[r][c] (r = 0 : rangée du fond, en haut du dessin)."""
    L = []
    nr = len(grille)
    for r, ligne in enumerate(grille):
        for c, n in enumerate(ligne):
            x, y = x0 + c * u, y0 + (nr - 1 - r) * u
            L.append(rf"\filldraw[fill={fond},draw=otNavy!80,line width=.5pt] ({f(x)},{f(y)}) rectangle ({f(x+u)},{f(y+u)});")
            if n is not None:
                L.append(txt((x + u / 2, y + u / 2), f"${n}$", "center", color))
    return L


# ---------------------------------------------------------------- patrons (2D)
def rect(x0, y0, w, h, fill="otSky", draw="solide"):
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    return [fill2(pts, fill), poly2(pts, draw)]


def carres(cases, u, x0=0.0, y0=0.0, couleurs=None, nums=None, fond="otSky", num_color="otInk"):
    """Assemblage de carrés : cases = [(colonne, ligne)] (ligne vers le haut)."""
    L = []
    for idx, (c, r) in enumerate(cases):
        fc = (couleurs or {}).get(idx, fond)
        L += rect(x0 + c * u, y0 + r * u, u, u, fc, "otNavy,line width=.8pt")
    if nums:
        for idx, (c, r) in enumerate(cases):
            if idx in nums:
                L.append(txt((x0 + (c + .5) * u, y0 + (r + .5) * u), nums[idx], "center", num_color))
    return L


# ======================================================================== OUTILS PROPRES À LA NOTION 138
FL = r"otMuted,line width=.8pt,-{Stealth[length=2.2mm]}"   # flèches de direction de regard
COUL_CUBE["vertfort"] = ("otGreen!60", "otGreen!50", "otGreen!75")   # un cube à repérer (corrigé)
MU = "otMuted"


def bbox(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)


def cubes(vue, cells, couleur=None):
    """Assemblage de cubes unités : cells = ensemble de (i, j, k) (i vers la droite, j vers l'arrière,
    k vers le haut). Ordre du peintre : du fond vers l'avant, du bas vers le haut, de gauche à droite.
    Seules les faces avant, dessus et droite sont visibles ; une face collée à un cube voisin
    (dessiné après elle) n'est pas tracée."""
    S = set(cells)
    L = []
    for (i, j, k) in sorted(S, key=lambda c: (-c[1], c[2], c[0])):
        c = (couleur(i, j, k) if couleur else None) or "bleu"
        av, de, dr = COUL_CUBE[c]

        def P(x, y, z, i=i, j=j, k=k):
            return vue(i + x, j + y, k + z)
        if (i, j - 1, k) not in S:
            L.append(rf"\filldraw[cube,fill={av}] " + " -- ".join(Q(P(*p)) for p in ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))) + " -- cycle;")
        if (i, j, k + 1) not in S:
            L.append(rf"\filldraw[cube,fill={de}] " + " -- ".join(Q(P(*p)) for p in ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))) + " -- cycle;")
        if (i + 1, j, k) not in S:
            L.append(rf"\filldraw[cube,fill={dr}] " + " -- ".join(Q(P(*p)) for p in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))) + " -- cycle;")
    return L


def piles(H):
    """Plan de hauteurs {(i, j): h} -> ensemble des cubes."""
    return {(i, j, k) for (i, j), h in H.items() for k in range(h)}


def dims(H):
    return max(i for i, _ in H) + 1, max(j for _, j in H) + 1


def v_face(H):
    nI, nJ = dims(H)
    return [max(H.get((i, j), 0) for j in range(nJ)) for i in range(nI)]


def v_droite(H):
    """Vue de droite : l'avant à gauche du dessin."""
    nI, nJ = dims(H)
    return [max(H.get((i, j), 0) for i in range(nI)) for j in range(nJ)]


def v_gauche(H):
    """Vue de gauche : l'arrière à gauche du dessin."""
    return list(reversed(v_droite(H)))


def v_dessus(H):
    """Lignes du haut (arrière) vers le bas (avant) ; True = case occupée."""
    nI, nJ = dims(H)
    return [[H.get((i, j), 0) > 0 for i in range(nI)] for j in reversed(range(nJ))]


def dessin_dessus(x0, y0, occ, u, fill="otNavy!13", draw="otNavy!80", vide=False):
    L = []
    nr = len(occ)
    for r, ligne in enumerate(occ):
        for c, o in enumerate(ligne):
            x, y = x0 + c * u, y0 + (nr - 1 - r) * u
            if o:
                L.append(rf"\filldraw[fill={fill},draw={draw},line width=.5pt] ({f(x)},{f(y)}) rectangle ({f(x+u)},{f(y+u)});")
            elif vide:
                L.append(rf"\draw[otMuted!70,line width=.4pt,dash pattern=on 2pt off 1.5pt] ({f(x)},{f(y)}) rectangle ({f(x+u)},{f(y+u)});")
    return L


def quatre_vues(H, x0, y0, u, fill="otNavy!13", draw="otNavy!80", dx=2.55, dy=2.15, tcol=NV, noms=None):
    """Les quatre vues en carré : dessus | face (en haut), gauche | droite (en bas)."""
    noms = noms or (r"Vue de dessus\\(avant en bas)", "Vue de face", "Vue de gauche", "Vue de droite")
    L = []
    nI, nJ = dims(H)
    L += dessin_dessus(x0, y0 + dy, v_dessus(H), u, fill, draw)
    L.append(titre((x0 + nI * u / 2, y0 + dy - 0.1), noms[0], color=tcol))
    L += vue_colonnes(x0 + dx, y0 + dy, v_face(H), u, fill, draw)
    L.append(titre((x0 + dx + nI * u / 2, y0 + dy - 0.1), noms[1], color=tcol))
    L += vue_colonnes(x0, y0, v_gauche(H), u, fill, draw)
    L.append(titre((x0 + nJ * u / 2, y0 - 0.1), noms[2], color=tcol))
    L += vue_colonnes(x0 + dx, y0, v_droite(H), u, fill, draw)
    L.append(titre((x0 + dx + nJ * u / 2, y0 - 0.1), noms[3], color=tcol))
    return L


def fleches_vues(vue, H, gauche=True, dessus=True):
    """Flèches de regard autour d'un assemblage dessiné avec vue (face : oblique, dans le sens des fuyantes)."""
    nI, nJ = dims(H)
    hm = max(H.values())
    pts = [vue(x, y, z) for x in (0, nI) for y in (0, nJ) for z in (0, hm)]
    xmin, xmax, ymin, ymax = bbox(pts)
    L = []
    t0, t1 = vue(nI * 0.3, -2.6, 0), vue(nI * 0.3, -0.45, 0)
    L += [rf"\draw[{FL}] {Q(t0)} -- {Q(t1)};", txt(t0, "face", "north east", MU)]
    ym = vue(0, nJ / 2, hm * 0.45)[1]
    L += [rf"\draw[{FL}] ({f(xmax+0.95)},{f(ym)}) -- ({f(xmax+0.18)},{f(ym)});",
          txt((xmax + 0.97, ym), "droite", "west", MU)]
    if gauche:
        L += [rf"\draw[{FL}] ({f(xmin-0.95)},{f(ym)}) -- ({f(xmin-0.18)},{f(ym)});",
              txt((xmin - 0.97, ym), "gauche", "east", MU)]
    if dessus:
        xt = vue(nI / 2, nJ / 2, hm)[0]
        L += [rf"\draw[{FL}] ({f(xt)},{f(ymax+0.85)}) -- ({f(xt)},{f(ymax+0.15)});",
              txt((xt, ymax + 0.87), "dessus", "south", MU)]
    return L


def pyramide(a, h, vue):
    V = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0), "S": (a / 2, a / 2, h)}
    F = [("A", "B", "C", "D"), ("A", "B", "S"), ("B", "C", "S"), ("C", "D", "S"), ("D", "A", "S")]
    return Solide(V, F, vue)


def cone(xc, yb, r, h, fond="face", vis="solide", cach="cache", base=None):
    b = RY * r
    t0 = math.degrees(math.asin(b / h))
    xr, yr = xc + r * math.cos(math.radians(t0)), yb + b * math.sin(math.radians(t0))
    xl = xc - r * math.cos(math.radians(t0))
    L = []
    if fond:
        L.append(rf"\fill[{fond}] ({f(xc)},{f(yb+h)}) -- ({f(xl)},{f(yr)}) "
                 rf"arc[start angle={f(180-t0)},end angle={f(360+t0)},x radius={f(r)},y radius={f(b)}] -- cycle;")
    if base:
        L.append(ellipse((xc, yb), r, base, fill=True))
    L += [rf"\draw[{cach}] ({f(xr)},{f(yr)}) arc[start angle={f(t0)},end angle={f(180-t0)},x radius={f(r)},y radius={f(b)}];",
          rf"\draw[{vis}] ({f(xl)},{f(yr)}) arc[start angle={f(180-t0)},end angle={f(360+t0)},x radius={f(r)},y radius={f(b)}];",
          rf"\draw[{vis}] ({f(xl)},{f(yr)}) -- ({f(xc)},{f(yb+h)}) -- ({f(xr)},{f(yr)});"]
    return L


def boule(xc, yc, r, fond="face", vis="solide"):
    b = RY * r
    return [rf"\fill[{fond}] ({f(xc)},{f(yc)}) circle ({f(r)});",
            rf"\draw[cache] ({f(xc+r)},{f(yc)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(b)}];",
            rf"\draw[fin] ({f(xc-r)},{f(yc)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(b)}];",
            rf"\draw[{vis}] ({f(xc)},{f(yc)}) circle ({f(r)});"]


def tente(x, y, w, ht, L_, vue=None):
    """Prisme droit couché à base triangulaire (isocèle), base avant dans le plan y = 0."""
    return prisme_couche([(0, 0), (w, 0), (w / 2, ht)], L_, vue or Vue(1, (x, y)))


def boite_transparente(S, contenu=(), fond="otSky!55", sans_dessus=True):
    """Boîte (pavé S) transparente : faces visibles teintées, arêtes cachées en pointillés,
    contenu, puis arêtes visibles DEVANT le contenu."""
    L = []
    for fa in S.faces_visibles():
        if sans_dessus and fa == ("E", "F", "G", "H"):
            continue
        L.append(fill2([S.p(k) for k in fa], fond))
    for e in S.cachees():
        L.append(seg(S.p(e[0]), S.p(e[1]), "cache"))
    L += list(contenu)
    for e, vis in S.aretes.items():
        if vis:
            L.append(seg(S.p(e[0]), S.p(e[1]), "solide"))
    return L


# ======================================================================== COURS
def solides_sept(etiquettes, corrige=False, cache_vert=False):
    """Sept solides. etiquettes = dict nom_du_solide -> texte sous le solide.
    Ligne 1 : uniquement des faces planes ; ligne 2 : une surface courbe (cours)."""
    L = []
    col = VE if corrige else NV
    y1 = 2.55
    # cube
    v = Vue(1, (0.0, y1))
    S = pave(1.0, 1.0, 1.0, v)
    L += S.dessin()
    L.append(titre((0.5, y1 - 0.1), etiquettes["cube"], color=col))
    # pavé droit
    v = Vue(1, (1.95, y1))
    S = pave(1.55, 0.8, 0.75, v)
    L += S.dessin(cach="vertc" if cache_vert else "cache")
    L.append(titre((1.95 + 0.78, y1 - 0.1), etiquettes["pave"], color=col))
    # prisme droit (couché, base triangulaire à l'avant)
    v = Vue(1, (4.25, y1))
    S = tente(0, 0, 1.15, 0.95, 1.15, v)
    L += S.dessin(remplis={("a0", "a1", "a2"): BASE_E} if not corrige else None)
    L.append(titre((4.25 + 0.58, y1 - 0.1), etiquettes["prisme"], color=col))
    # pyramide à base carrée
    v = Vue(1, (6.35, y1))
    S = pyramide(1.05, 1.25, v)
    L += S.dessin()
    L.append(titre((6.35 + 0.53, y1 - 0.1), etiquettes["pyramide"], color=col))
    # ligne 2 : cylindre, cône, boule
    L += cylindre(1.25, 0.25, 0.5, 1.1, dessus=BASE_E if not corrige else None)
    L.append(titre((1.25, 0.25 - RY * 0.5 - 0.1), etiquettes["cylindre"], color=col))
    L += cone(3.75, 0.25, 0.55, 1.25)
    L.append(titre((3.75, 0.25 - RY * 0.55 - 0.1), etiquettes["cone"], color=col))
    L += boule(6.2, 0.82, 0.62)
    L.append(titre((6.2, 0.82 - 0.62 - 0.1), etiquettes["boule"], color=col))
    return tikz(L, "scale=0.8")   # coordonnées réduites, texte inchangé (lisible sur téléphone)


FIGURES["c_solides"] = solides_sept({"cube": "Cube", "pave": r"Pavé\\droit", "prisme": r"Prisme\\droit",
                                     "pyramide": "Pyramide", "cylindre": "Cylindre", "cone": "Cône",
                                     "boule": "Boule"})


def c_perspective():
    s = 0.72
    v = Vue(s, (0, 0))
    a, b, c = 3.0, 2.2, 1.8
    S = pave(a, b, c, v)
    L = S.dessin(remplis={("A", "B", "F", "E"): "otOrange!22"})
    # sous l'arête cachée [DC] et à droite de [AD] : aucun trait sous le texte
    L.append(txt(v(a * 0.62, 0, c * 0.24), r"une face", "center", OR))
    # sommet G et arête [CG] : étiquettes à droite, hors du solide
    G, C = S.p("G"), S.p("C")
    L += [pt(G, NV, 1.6), lien((G[0] + 0.08, G[1]), (G[0] + 0.45, G[1])),
          txt((G[0] + 0.47, G[1]), "un sommet", "west", NV)]
    mcg = lerp(C, G, 0.5)
    L += [lien((mcg[0] + 0.05, mcg[1]), (mcg[0] + 0.45, mcg[1])), txt((mcg[0] + 0.47, mcg[1]), "une arête", "west", NV)]
    # fuyante [EH] : texte au-dessus
    m = lerp(S.p("E"), S.p("H"), 0.45)
    ytop = S.p("H")[1] + 0.42
    L += [lien(m, (m[0], ytop)), txt((m[0], ytop), r"fuyante : oblique\\et raccourcie", "south west", NV, ",align=left,xshift=-6pt")]
    L.append(txt((s * a / 2, -0.1), r"face avant :\\en vraie grandeur", "north", OR, ",align=center"))
    y = -1.25
    L += [rf"\draw[cache] (0.1,{f(y)}) -- (0.8,{f(y)});",
          txt((0.9, y), r"arête cachée : en pointillés", "west", NV)]
    return tikz(L)


FIGURES["c_perspective"] = c_perspective()

H_COURS = {(0, 1): 2, (1, 1): 3, (2, 1): 1, (0, 0): 1, (1, 0): 2, (2, 0): 1}


def c_empilement():
    u = 0.56
    v = Vue(u, (0, 0))
    L = cubes(v, piles(H_COURS))
    L += fleches_vues(v, H_COURS)
    return tikz(L)


FIGURES["c_empilement"] = c_empilement()


def c_vues():
    return tikz(quatre_vues(H_COURS, 0, 0, 0.42))


FIGURES["c_vues"] = c_vues()


def c_plan():
    """Vue de dessus codée de l'assemblage du cours."""
    u = 0.55
    L = plan_cote(0, 0, [[2, 3, 1], [1, 2, 1]], u)
    L += [txt((-0.1, 1.5 * u), "arrière", "east", MU), txt((-0.1, 0.5 * u), "avant", "east", MU)]
    L.append(txt((1.5 * u, -0.1), r"$2 + 3 + 1 + 1 + 2 + 1 = 10$ cubes", "north", NV))
    return tikz(L)


FIGURES["c_plan"] = c_plan()


def c_cm3():
    a = 1.35
    v = Vue(1, (0, 0))
    S = pave(a, a, a, v)
    L = S.dessin(fond="otGreen!25")
    L += cote2(S.p("A"), S.p("B"), r"$1$ cm", -1, 0.25)
    L += cote2(S.p("A"), S.p("E"), r"$1$ cm", 1, 0.25)
    L += cote2(S.p("B"), S.p("C"), r"$1$ cm", -1, 0.25)
    x = S.p("G")[0] + 0.4
    L.append(txt((x, S.p("F")[1]), r"volume :\\$1$ cm³", "west", VE, r",font=\bfseries,align=left"))
    L.append(txt((x, S.p("F")[1] - 0.85), r"(dessiné\\agrandi)", "west", MU, ",align=left"))
    return tikz(L)


FIGURES["c_cm3"] = c_cm3()


def c_pave():
    u = 0.55
    v = Vue(u, (0, 0))
    cells = {(i, j, k) for i in range(5) for j in range(2) for k in range(3)}
    L = cubes(v, cells, lambda i, j, k: "vert" if k == 2 else "bleu")
    xm = v(2.5, 1, 0)[0]
    L += [txt((xm, -0.1), r"chaque petit cube : $1$ cm³", "north", MU),
          txt((xm, -0.6), r"une couche : $5 \times 2 = 10$ cubes", "north", VE),
          txt((xm, -1.1), r"$3$ couches : $10 \times 3 = 30$ cubes", "north"),
          txt((xm, -1.6), r"volume : $30$ cm³", "north", NV, r",font=\bfseries")]
    return tikz(L)


FIGURES["c_pave"] = c_pave()


def c_comparer():
    u = 0.55
    L = []
    v = Vue(u, (0, 0))
    L += cubes(v, {(i, j, 0) for i in range(3) for j in range(2)})
    L.append(titre((v(1.5, 1, 0)[0], -0.1), r"assemblage P\\$6$ cubes : $6$ cm³"))
    v = Vue(u, (3.3, 0))
    Lc = {(0, 0, 0), (0, 0, 1), (0, 0, 2), (1, 0, 0), (2, 0, 0), (2, 0, 1)}
    L += cubes(v, Lc)
    L.append(titre((v(1.5, 0.5, 0)[0], -0.1), r"assemblage Q\\$6$ cubes : $6$ cm³"))
    return tikz(L)


FIGURES["c_comparer"] = c_comparer()


def c_dm3():
    v = Vue(0.25, (0, 0))
    n = 10
    pv = pave(n, n, n, v)
    L = [fill2([pv.p(k) for k in fa], "otSky") for fa in pv.faces_visibles()]
    for quad in (((9, 0, 9), (10, 0, 9), (10, 0, 10), (9, 0, 10)),
                 ((9, 0, 10), (10, 0, 10), (10, 1, 10), (9, 1, 10)),
                 ((10, 0, 9), (10, 1, 9), (10, 1, 10), (10, 0, 10))):
        L.append(fill2([v(p) for p in quad], "otGreen!60"))
    gr = "otNavy!30,line width=.3pt"
    for i in range(1, n):
        L += [seg(v(i, 0, 0), v(i, 0, n), gr), seg(v(0, 0, i), v(n, 0, i), gr),
              seg(v(i, 0, n), v(i, n, n), gr), seg(v(0, i, n), v(n, i, n), gr),
              seg(v(n, i, 0), v(n, i, n), gr), seg(v(n, 0, i), v(n, n, i), gr)]
    L += pv.dessin(fond=None)
    L += cote2(v(0, 0, 0), v(n, 0, 0), r"$10$ cm", -1, 0.25)
    L += cote2(v(0, 0, 0), v(0, 0, n), r"$10$ cm", 1, 0.25)
    L += cote2(v(n, 0, 0), v(n, n, 0), r"$10$ cm", -1, 0.25)
    x = v(n, n, n)[0] + 0.3
    c1 = v(10, 0.5, 9.5)
    L += [lien((c1[0] + 0.05, c1[1]), (x, c1[1])), txt((x, c1[1]), r"$1$ cm³\\$= 1$ mL", "west", VE, ",align=left")]
    L.append(txt((v(5, 0, 0)[0] + 0.3, -0.9), r"$1$ dm³ $= 1\,000$ cm³ $= 1$ L", "north", "otInk"))
    return tikz(L)


FIGURES["c_dm3"] = c_dm3()


def f_vues():
    """Fiche : l'assemblage du cours et ses quatre vues, en petit."""
    L = []
    v = Vue(0.5, (1.45, 1.75))
    L += cubes(v, piles(H_COURS))
    u = 0.3
    x = 0.0
    for nom, hs, larg in (("dessus", None, 3), ("face", v_face(H_COURS), 3),
                          ("gauche", v_gauche(H_COURS), 2), ("droite", v_droite(H_COURS), 2)):
        if hs is None:
            L += dessin_dessus(x, 0, v_dessus(H_COURS), u)
        else:
            L += vue_colonnes(x, 0, hs, u)
        L.append(titre((x + larg * u / 2, -0.1), nom))
        x += larg * u + 0.75
    return tikz(L)


FIGURES["f_vues"] = f_vues()


# ======================================================================== EXERCICES
# ---------------------------------------------------------------- 3545 : reconnaître des solides
def e3545(corrige):
    L = []
    col = VE if corrige else NV
    noms = {1: "pyramide", 2: r"pavé\\droit", 3: "cylindre", 4: r"prisme\\droit", 5: "cône", 6: "cube", 7: "boule"}

    def lab(p, k):
        t = rf"{k}\\{noms[k]}" if corrige else str(k)
        return titre(p, t, color=col)
    y1 = 3.6 if corrige else 2.6
    v = Vue(1, (0.0, y1))
    L += pyramide(1.05, 1.25, v).dessin()
    L.append(lab((0.53, y1 - 0.1), 1))
    v = Vue(1, (1.85, y1))
    S = pave(1.7, 0.7, 0.6, v)
    L += S.dessin(cach="vertc" if corrige else "cache")
    L.append(lab((1.85 + 0.85, y1 - 0.1), 2))
    L += cylindre(4.75, y1 + 0.15, 0.42, 1.15)
    L.append(lab((4.75, y1 + 0.15 - RY * 0.42 - 0.1), 3))
    xp = 6.05 if corrige else 5.75
    v = Vue(1, (xp, y1))
    L += tente(0, 0, 1.2, 0.85, 1.2, v).dessin()
    L.append(lab((xp + 0.6, y1 - 0.1), 4))
    L += cone(0.95, 0.3, 0.55, 1.3)
    L.append(lab((0.95, 0.3 - RY * 0.55 - 0.1), 5))
    v = Vue(1, (3.1, 0.15))
    L += pave(1.05, 1.05, 1.05, v).dessin()
    L.append(lab((3.1 + 0.53, 0.05), 6))
    L += boule(6.15, 0.85, 0.65)
    L.append(lab((6.15, 0.85 - 0.65 - 0.1), 7))
    return tikz(L, "scale=0.8")


FIGURES["e3545_enonce"] = e3545(False)
FIGURES["e3545_corrige"] = e3545(True)

# ---------------------------------------------------------------- 3546 : compter les cubes
H3546 = {(0, 0): 1, (1, 0): 1, (2, 0): 2, (0, 1): 2, (1, 1): 3, (2, 1): 3}


def e3546_enonce():
    u = 0.58
    v = Vue(u, (0, 0))
    L = cubes(v, piles(H3546))
    x0 = 3.3
    up = 0.55
    L += plan_cote(x0, 0.25, [[None] * 3, [None] * 3], up, fond="white")
    L += [txt((x0 + 3 * up + 0.1, 0.25 + 1.5 * up), "arrière", "west", MU),
          txt((x0 + 3 * up + 0.1, 0.25 + 0.5 * up), "avant", "west", MU)]
    L.append(titre((x0 + 1.5 * up, 0.15), r"Vue de dessus\\à compléter"))
    return tikz(L)


FIGURES["e3546_enonce"] = e3546_enonce()


def e3546_plan():
    up = 0.6
    L = plan_cote(0, 0, [[2, 3, 3], [1, 1, 2]], up, VE, fond="otGreen!18")
    L += [txt((3 * up + 0.1, 1.5 * up), "arrière", "west", MU), txt((3 * up + 0.1, 0.5 * up), "avant", "west", MU)]
    L.append(txt((1.5 * up, -0.1), r"$1 + 1 + 2 + 2 + 3 + 3 = 12$ cubes", "north", VE))
    return tikz(L)


FIGURES["e3546_plan"] = e3546_plan()


def e3546_pave():
    u = 0.62
    v = Vue(u, (0, 0))
    plein = {(i, j, k) for i in range(3) for j in range(2) for k in range(3)}
    deja = piles(H3546)
    L = cubes(v, plein, lambda i, j, k: "bleu" if (i, j, k) in deja else "vert")
    xm = v(1.5, 1, 0)[0]
    L += [txt((xm, -0.1), r"pavé : $3 \times 2 \times 3 = 18$ cubes", "north"),
          txt((xm, -0.6), r"à ajouter (en vert) : $18 - 12 = 6$", "north", VE)]
    return tikz(L)


FIGURES["e3546_pave"] = e3546_pave()

# ---------------------------------------------------------------- 3547 : comparer des volumes
A3547 = {(0, 0, k) for k in range(6)}
B3547 = {(i, j, k) for i in range(2) for j in range(2) for k in range(2)}
C3547 = {(i, j, 0) for i in range(4) for j in range(2)}


def e3547(corrige):
    u = 0.45
    L = []
    v = Vue(u, (0, 0))
    L += cubes(v, A3547)
    L.append(titre((v(0.5, 0.5, 0)[0], -0.1), r"A\\$6$ cm³" if corrige else "A", color=VE if corrige else NV))
    xb = 1.45
    if corrige:
        # B éclaté : couche du haut soulevée, le cube caché (arrière gauche, en bas) en vert
        v = Vue(u, (xb, 0))
        L += cubes(v, {c for c in B3547 if c[2] == 0}, lambda i, j, k: "vertfort" if (i, j) == (0, 1) else "bleu")
        v2 = Vue(u, (xb, 1.05))
        L += cubes(v2, {c for c in B3547 if c[2] == 1})
        L.append(titre((v(1, 1, 0)[0], -0.1), r"B\\$8$ cm³", color=VE))
        L.append(txt((v(1, 1, 0)[0] + 0.9, -1.0), r"en vert : le cube caché de B", "north", VE))
    else:
        v = Vue(u, (xb, 0))
        L += cubes(v, B3547)
        L.append(titre((v(1, 1, 0)[0], -0.1), "B"))
    v = Vue(u, (3.25, 0))
    L += cubes(v, C3547)
    L.append(titre((v(2, 1, 0)[0], -0.1), r"C\\$8$ cm³" if corrige else "C", color=VE if corrige else NV))
    return tikz(L)


FIGURES["e3547_enonce"] = e3547(False)
FIGURES["e3547_corrige"] = e3547(True)

# ---------------------------------------------------------------- 3550 : dessiner les vues
H3550 = {(0, 1): 3, (1, 1): 1, (2, 1): 2, (0, 0): 2, (2, 0): 1}


def e3550_enonce():
    u = 0.56
    v = Vue(u, (0, 0))
    L = cubes(v, piles(H3550))
    L += fleches_vues(v, H3550)
    return tikz(L)


FIGURES["e3550_enonce"] = e3550_enonce()


def e3550_corrige():
    return tikz(quatre_vues(H3550, 0, 0, 0.42, "otGreen!30", "otGreenDark", tcol=VE))


FIGURES["e3550_corrige"] = e3550_corrige()

# ---------------------------------------------------------------- 3562 : retrouver l'assemblage
H3562 = {"A": {(0, 1): 1, (1, 1): 3, (2, 1): 2, (0, 0): 1, (1, 0): 1},
         "B": {(0, 1): 1, (1, 1): 3, (2, 1): 2, (0, 0): 1, (1, 0): 1, (2, 0): 1},
         "C": {(0, 1): 1, (1, 1): 3, (2, 1): 2, (0, 0): 1, (1, 0): 2, (2, 0): 1}}


def e3562_vues():
    u = 0.42
    H = H3562["B"]
    L = vue_colonnes(0, 0, v_face(H), u)
    L.append(titre((1.5 * u, -0.1), r"Vue\\de face"))
    L += dessin_dessus(2.0, 0, v_dessus(H), u)
    L.append(titre((2.0 + 1.5 * u, -0.1), r"Vue de dessus\\(avant\\en bas)"))
    L += vue_colonnes(4.15, 0, v_droite(H), u)
    L.append(titre((4.15 + u, -0.1), r"Vue\\de droite"))
    return tikz(L)


FIGURES["e3562_vues"] = e3562_vues()


def e3562_candidats(corrige):
    u = 0.4
    L = []
    notes = {"A": r"vue de\\dessus\\différente", "C": r"vue de\\droite\\différente"}
    for n, (nom, H) in enumerate(H3562.items()):
        v = Vue(u, (n * 2.05, 0))
        coul = (lambda i, j, k: "vert") if (corrige and nom == "B") else None
        L += cubes(v, piles(H), coul)
        xm = v(1.5, 1, 0)[0]
        if corrige:
            t = r"B\\convient" if nom == "B" else nom + r"\\" + notes[nom]
            L.append(titre((xm, -0.1), t, color=VE if nom == "B" else OR))
        else:
            L.append(titre((xm, -0.1), nom))
    return tikz(L)


FIGURES["e3562_candidats"] = e3562_candidats(False)
FIGURES["e3562_candidats_corrige"] = e3562_candidats(True)


def e3562_minmax():
    up = 0.55
    L = plan_cote(0, 0, [[1, 3, 2], [1, 1, 1]], up, VE, fond="otGreen!18")
    L.append(titre((1.5 * up, -0.1), r"le moins : $9$ cubes", color=VE))
    x0 = 2.9
    L += plan_cote(x0, 0, [[1, 3, 2], [1, 3, 2]], up, VE, fond="otGreen!18")
    L.append(titre((x0 + 1.5 * up, -0.1), r"le plus : $12$ cubes", color=VE))
    return tikz(L)


FIGURES["e3562_minmax"] = e3562_minmax()

# ---------------------------------------------------------------- 3552 : pavé et cube de cubes


def e3552(corrige):
    u = 0.5
    v = Vue(u, (0, 0))
    cells = {(i, j, k) for i in range(5) for j in range(3) for k in range(4)}
    L = cubes(v, cells, (lambda i, j, k: "vert" if k == 3 else "bleu") if corrige else None)
    A, B, C, E = v(0, 0, 0), v(5, 0, 0), v(5, 3, 0), v(0, 0, 4)
    if not corrige:
        L += cote2(A, B, r"$5$ cm", -1, 0.25, OR)
        L += cote2(B, C, r"$3$ cm", -1, 0.25, OR)
        L += cote2(A, E, r"$4$ cm", 1, 0.25, OR)
    else:
        xm = v(2.5, 1.5, 0)[0]
        L += [txt((xm, -0.1), r"une couche : $5 \times 3 = 15$ cubes", "north", VE),
              txt((xm, -0.6), r"$4$ couches : $15 \times 4 = 60$ cubes", "north"),
              txt((xm, -1.1), r"volume : $60$ cm³", "north", NV, r",font=\bfseries")]
    return tikz(L)


FIGURES["e3552_enonce"] = e3552(False)
FIGURES["e3552_corrige"] = e3552(True)


def e3552_cube():
    u = 0.5
    v = Vue(u, (0, 0))
    cells = {(i, j, k) for i in range(3) for j in range(3) for k in range(3)}
    L = cubes(v, cells, lambda i, j, k: "vert" if k == 2 else "bleu")
    xm = v(1.5, 1.5, 0)[0]
    L += [txt((xm, -0.1), r"une couche : $3 \times 3 = 9$ cubes", "north", VE),
          txt((xm, -0.6), r"$3$ couches : $9 \times 3 = 27$ cubes", "north")]
    return tikz(L)


FIGURES["e3552_cube"] = e3552_cube()

# ---------------------------------------------------------------- 3559 : ranger des cubes dans une boîte


def e3559(corrige):
    s = 0.31
    v = Vue(s, (0, 0))
    S = pave(8, 6, 4, v)
    contenu = []
    if corrige:
        vc = Vue(2 * s, (0, 0))
        contenu = cubes(vc, {(i, j, 0) for i in range(4) for j in range(3)}, lambda i, j, k: "vert")
    L = boite_transparente(S, contenu)
    L += cote2(S.p("A"), S.p("B"), r"$8$ cm", -1, 0.25, OR)
    L += cote2(S.p("B"), S.p("C"), r"$6$ cm", -1, 0.25, OR)
    L += cote2(S.p("A"), S.p("E"), r"$4$ cm", 1, 0.25, OR)
    if corrige:
        xm = v(4, 3, 0)[0]
        L += [txt((xm, -0.62), r"une couche : $4 \times 3 = 12$ cubes", "north", VE),
              txt((xm, -1.12), r"$2$ couches : $12 \times 2 = 24$ cubes", "north")]
    else:
        # un cube de 2 cm d'arête, à droite
        x0 = S.p("C")[0] + 0.85
        vc = Vue(s, (x0, 0))
        K = pave(2, 2, 2, vc, noms="abcdefgh")
        L += K.dessin()
        L += cote2(K.p("a"), K.p("b"), r"$2$ cm", -1, 0.25, OR)
        L.append(titre((vc(1, 1, 0)[0], -0.62), r"un cube\\de bois"))
    return tikz(L)


FIGURES["e3559_enonce"] = e3559(False)
FIGURES["e3559_corrige"] = e3559(True)

# ---------------------------------------------------------------- 3560 : escalier de cubes
H3560 = {(i, j): 4 - i for i in range(4) for j in range(2)}


def e3560_enonce():
    u = 0.62
    v = Vue(u, (0, 0))
    return tikz(cubes(v, piles(H3560)))


FIGURES["e3560_enonce"] = e3560_enonce()


def e3560_corrige():
    u = 0.62
    v = Vue(u, (0, 0))
    plein = {(i, j, k) for i in range(4) for j in range(2) for k in range(4)}
    deja = piles(H3560)
    L = cubes(v, plein, lambda i, j, k: "bleu" if (i, j, k) in deja else "vert")
    xm = v(2, 1, 0)[0]
    L += [txt((xm, -0.1), r"pavé : $4 \times 2 \times 4 = 32$ cubes", "north"),
          txt((xm, -0.6), r"à ajouter (en vert) : $32 - 20 = 12$", "north", VE)]
    return tikz(L)


FIGURES["e3560_corrige"] = e3560_corrige()

# ---------------------------------------------------------------- 3561 : cube percé de tunnels
TUNNELS = ({(1, j, 1) for j in range(3)} | {(i, 1, 1) for i in range(3)} | {(1, 1, k) for k in range(3)})
PERCE = {(i, j, k) for i in range(3) for j in range(3) for k in range(3)} - TUNNELS


def e3561_enonce():
    u = 0.8
    v = Vue(u, (0, 0))
    return tikz(cubes(v, PERCE))


FIGURES["e3561_enonce"] = e3561_enonce()


def e3561_corrige():
    up = 0.45
    L = []
    for n, (k, nom) in enumerate(((2, r"étage\\du haut"), (1, r"étage\\du milieu"), (0, r"étage\\du bas"))):
        x0 = n * 1.95
        occ = [[(i, j, k) in PERCE for i in range(3)] for j in reversed(range(3))]
        L += dessin_dessus(x0, 0, occ, up, "otGreen!30", "otGreenDark", vide=True)
        nb = sum(1 for c in PERCE if c[2] == k)
        L.append(titre((x0 + 1.5 * up, -0.1), rf"{nom}\\${nb}$ cubes", color=VE))
    return tikz(L)


FIGURES["e3561_corrige"] = e3561_corrige()

# ---------------------------------------------------------------- 3565 : l'aquarium
AQ = (50, 30, 40)


def e3565(corrige):
    s = 0.068
    v = Vue(s, (0, 0))
    a, b, c = AQ
    S = pave(a, b, c, v)
    contenu = []
    if corrige:
        he = 30
        W = pave(a, b, he, v, noms="abcdefgh")
        for fa in W.faces_visibles():
            contenu.append(fill2([W.p(k) for k in fa], "otGreen!22"))
        g = "otGreenDark!70,line width=.4pt"
        for x in range(10, a, 10):
            contenu += [seg(v(x, 0, 0), v(x, 0, he), g), seg(v(x, 0, he), v(x, b, he), g)]
        for z in range(10, he, 10):
            contenu += [seg(v(0, 0, z), v(a, 0, z), g), seg(v(a, 0, z), v(a, b, z), g)]
        for y in range(10, b, 10):
            contenu += [seg(v(0, y, he), v(a, y, he), g), seg(v(a, y, 0), v(a, y, he), g)]
        contenu += [poly2([W.p(k) for k in "efgh"], "vert"), seg(W.p("b"), W.p("f"), "vert"),
                    seg(W.p("a"), W.p("e"), "vert"), seg(W.p("f"), W.p("g"), "vert"), seg(W.p("c"), W.p("g"), "vert")]
    L = boite_transparente(S, contenu, fond="otSky!45")
    L += [txt(lerp(S.p("A"), S.p("B"), 0.5), r"$50$ cm", "north", OR, ",yshift=-1pt"),
          milieu(S.p("B"), S.p("C"), r"$30$ cm", -1, 0.07, OR)]
    if corrige:
        L += cote2(S.p("A"), v(0, 0, 30), r"$30$ cm", 1, 0.25, VE)
        xm = v(25, 15, 0)[0]
        L += [txt((xm, -0.5), r"$5 \times 3 \times 3 = 45$ cubes de $1$ L", "north", VE)]
    else:
        L += cote2(S.p("A"), S.p("E"), r"$40$ cm", 1, 0.25, OR)
        x0 = S.p("B")[0] - 0.95
        vc = Vue(s, (x0, -1.75))
        K = pave(10, 10, 10, vc, noms="abcdefgh")
        L += K.dessin(fond="otOrange!18")
        L += cote2(K.p("a"), K.p("b"), r"$10$ cm", -1, 0.25, OR)
        L.append(titre((vc(5, 5, 0)[0], -1.75 - 0.62), r"cube de $1$ L"))
    return tikz(L)


FIGURES["e3565_enonce"] = e3565(False)
FIGURES["e3565_corrige"] = e3565(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def e3559_q5():
    u = 0.62
    L = []
    v = Vue(2 * u, (0, 0))
    L += cubes(v, {(0, 0, 0)})
    L.append(titre((v(0.5, 0.5, 0)[0], -0.12), r"un cube de bois\\$2$ cm d'arête"))
    L.append(r"\draw[otGreenDark,line width=.95pt,-{Stealth[length=2.6mm]}] (2.45,.75) -- (3.45,.75);")
    g = 0.8
    x0 = 3.85
    for (i, j, k) in sorted({(i, j, k) for i in range(2) for j in range(2) for k in range(2)}, key=lambda c: (-c[1], c[2], c[0])):
        vv = Vue(u, (x0 + u * (i * (1 + g) + CX * j * (1 + g)), u * (k * (1 + g) + CY * j * (1 + g))))
        L += cubes(vv, {(0, 0, 0)}, lambda a, b, c: "vert")
    L.append(titre((x0 + u * 1.6, -0.12), r"$2 \times 2 \times 2 = 8$ petits cubes\\de $1$ cm d'arête", color=VE))
    L.append(txt((0, -1.25), r"$24$ cubes de bois : $24 \times 8 = 192$ petits cubes\\$8$ fois plus, et non $2$ fois plus", "north west", VE, ",align=left"))
    return tikz(L)


FIGURES["e3559_q5_corrige"] = e3559_q5()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
