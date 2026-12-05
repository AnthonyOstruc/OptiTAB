# -*- coding: utf-8 -*-
r"""Figures du quiz « Géométrie dans l'espace » (3e, notion 247).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Conventions du cours (../../figures/figures.py) : perspective cavalière (30°, coefficient 0,6) pour les polyèdres,
vue orthogonale légèrement plongeante (sin e = 0,32) pour cônes, cylindres et sphères ; bleu marine = solide et données,
pointillés = arêtes cachées, orange = hauteurs et données ; vert foncé = résultats (corrigés).
Rigueur : arêtes cachées calculées (une face est vue si sa normale extérieure regarde l'observateur), génératrices des
cônes tangentes à l'ellipse de base, cercles des sections vus ou cachés selon la position exacte, tout à l'échelle.
La montgolfière est vue d'en dessous (sin e = 0,3) : la bouche, ouverte, se voit entièrement ; un segment intérieur
n'est vu qu'à travers la bouche.
Figures d'énoncé (sans vert, sans réponse) : a1, a2, a5, b3, b5, c4, x_ballon (contexte de l'épreuve).
Largeur ≤ 6,8 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig247_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, tikz, lab = _cours.f, _cours.tikz, _cours.lab
CX, CY = _cours.CX, _cours.CY
sp, globe = _cours.sp, _cours.globe

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left,inner sep=1pt},
  noteN/.style={text=otInk,anchor=north west,align=left,inner sep=1pt},
  noteO/.style={text=otOrange!75!black,anchor=north west,align=left,inner sep=1pt},
  cot/.style={line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  fl/.style={-{Stealth[length=2mm]}},
  guide/.style={otGreenDark,line width=.7pt,dash pattern=on 2pt off 1.5pt},
  titreP/.style={font=\otRegular\bfseries\footnotesize,text=otNavy},
}
"""

V, N, O_ = "otGreenDark", "otNavy", "otOrange!75!black"
FIGURES = {}
DONNEES = {   # relues par verif_quiz.py
    "prisme": {"pentagone": [(0, 0), (3, 0), (3, 2), (1.5, 3.6), (0, 2)], "profondeur": 5},
    "cone_a2": {"r": 3.6, "g": 8.5, "h": 7.7},
    "patron_a3": {"r": 3.5, "h": 9},
    "pave_a4": (5, 4, 2),
    "patrons": {
        1: [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (2, 0)],
        2: [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
        3: [(0, 1), (1, 1), (2, 1), (2, 0), (3, 0), (4, 0)],
        4: [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1)],
        5: [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)],
    },
    "cuve": 0.45,
    "cone_b2": {"r": 5, "h": 6},
    "abri": {"c": 4, "h_pave": 2.2, "h_pyr": 1.8},
    "pave_b5": (12, 5, 4),
    "k_c1": 4,
    "K": (0, 72),
    "cone_c3": {"V": 640, "k": (3, 4)},
    "pave_c4": (4, 2, 3),
    "points_c4": {"A": (4, 0, 0), "B": (0, 2, 3), "C": (4, 2, 3), "I": (2, 1, 3)},
    "cyl_c5": {"r": 2.5, "h": 4, "k": 3},
    "ballon": {"R": 6.5, "d": 6, "k": 1.2, "thetaM": 30},
    "vol": {"D": (47, -0.4), "A": (47, 0.3)},
}


def Q(p):
    return f"({f(p[0])},{f(p[1])})"


def notes(x, y, lignes, dy=.46):
    out = []
    for t, st in lignes:
        out.append(rf"\node[{st}] at ({f(x)},{f(y)}) {{{t}}};")
        y -= (.8 if r"\dfrac" in t else dy)
    return out


def point(p, nom="", anc="north", coul=N, r=1.5):
    out = [rf"\fill[{coul}] {Q(p)} circle ({r}pt);"]
    if nom:
        out.append(rf"\node[anchor={anc},text={coul},inner sep=2pt] at {Q(p)} {{{nom}}};")
    return out


# ================================================================ polyèdres en perspective cavalière
DIRV = (-CX, 1.0, -CY)   # direction de visée : vers le fond (y croissant), en descendant et vers la gauche


def pr(p, s=1.0, o=(0, 0)):
    x, y, z = p
    return (o[0] + s * (x + CX * y), o[1] + s * (z + CY * y))


def faces_vues(Vt, F):
    c = [sum(v[i] for v in Vt) / len(Vt) for i in range(3)]
    vis = []
    for fa in F:
        p0, p1, p2 = Vt[fa[0]], Vt[fa[1]], Vt[fa[2]]
        u = [p1[i] - p0[i] for i in range(3)]
        w = [p2[i] - p0[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        g = [sum(Vt[k][i] for k in fa) / len(fa) - c[i] for i in range(3)]
        if sum(n[i] * g[i] for i in range(3)) < 0:
            n = [-t for t in n]
        vis.append(sum(n[i] * DIRV[i] for i in range(3)) < -1e-9)
    return vis


def aretes(Vt, F):
    vis = faces_vues(Vt, F)
    E = {}
    for i, fa in enumerate(F):
        for a, b in zip(fa, fa[1:] + fa[:1]):
            E.setdefault((min(a, b), max(a, b)), []).append(i)
    vues = [e for e, fs in E.items() if any(vis[i] for i in fs)]
    cachees = [e for e, fs in E.items() if not any(vis[i] for i in fs)]
    return vis, vues, cachees


def polyedre(Vt, F, s=1.0, o=(0, 0), fills=None, style=None, fill="face"):
    vis, vues, cachees = aretes(Vt, F)
    out = []
    for i, (fa, v) in enumerate(zip(F, vis)):
        col = (fills or {}).get(i, fill if v else None)
        if col:
            out.append(rf"\fill[{col}] " + " -- ".join(Q(pr(Vt[k], s, o)) for k in fa) + " -- cycle;")
    for vu, liste in ((False, cachees), (True, vues)):
        for e in liste:
            st = (style(e, vu) if style else None) or ("solide" if vu else "cache")
            out.append(rf"\draw[{st}] {Q(pr(Vt[e[0]], s, o))} -- {Q(pr(Vt[e[1]], s, o))};")
    return out


def pave_VF(L, W, H):
    """Sommets A…H comme dans le cours : ABCD face avant, ABFE base (E caché)."""
    Vt = [(0, 0, 0), (L, 0, 0), (L, 0, H), (0, 0, H), (0, W, 0), (L, W, 0), (L, W, H), (0, W, H)]
    F = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 2, 6, 5)]
    return Vt, F


# ================================================================ solides de révolution (vue orthogonale plongeante)
SE = 0.32
CE = math.sqrt(1 - SE * SE)


def cone_geo(r, h, s):
    a, b, H = r * s, r * s * SE, h * s * CE
    ty = b * b / H
    tx = a * math.sqrt(1 - (ty / b) ** 2)
    t0 = math.degrees(math.asin(ty / b))
    return a, b, H, tx, ty, t0


def ell(cx, cy, a, b, t1, t2, st):
    x0, y0 = cx + a * math.cos(math.radians(t1)), cy + b * math.sin(math.radians(t1))
    return rf"\draw[{st}] ({f(x0)},{f(y0)}) arc[start angle={f(t1)},end angle={f(t2)},x radius={f(a)},y radius={f(b)}];"


def cone(cx, cy, r, h, s, contour="solide", fond="face"):
    a, b, H, tx, ty, t0 = cone_geo(r, h, s)
    return [rf"\fill[{fond}] ({f(cx - tx)},{f(cy + ty)}) arc[start angle={f(180 - t0)},end angle={f(360 + t0)},x radius={f(a)},y radius={f(b)}] -- ({f(cx)},{f(cy + H)}) -- cycle;",
            ell(cx, cy, a, b, t0, 180 - t0, "cache"),
            rf"\draw[{contour}] ({f(cx - tx)},{f(cy + ty)}) arc[start angle={f(180 - t0)},end angle={f(360 + t0)},x radius={f(a)},y radius={f(b)}] -- ({f(cx)},{f(cy + H)}) -- cycle;"]


def cone_section(cx, cy, r, h, s, k, vu="rep", cache="repc", fond="otGreen!22"):
    """Section parallèle à la base, à la distance k·h du sommet : petit cône (k) en vert."""
    a, b, H, tx, ty, t0 = cone_geo(r, h, s)
    ys = cy + H * (1 - k)
    return [rf"\fill[{fond}] ({f(cx)},{f(cy + H)}) -- ({f(cx - k * tx)},{f(ys + k * ty)}) arc[start angle={f(180 - t0)},end angle={f(360 + t0)},x radius={f(k * a)},y radius={f(k * b)}] -- cycle;",
            ell(cx, ys, k * a, k * b, t0, 180 - t0, cache),
            ell(cx, ys, k * a, k * b, 180 - t0, 360 + t0, vu)]


def cylindre(cx, cy, r, h, s, st="solide"):
    a, b, H = r * s, r * s * SE, h * s * CE
    return [rf"\fill[face] ({f(cx - a)},{f(cy)}) arc[start angle=180,end angle=360,x radius={f(a)},y radius={f(b)}] -- ({f(cx + a)},{f(cy + H)}) arc[start angle=0,end angle=180,x radius={f(a)},y radius={f(b)}] -- cycle;",
            rf"\fill[otSky!60!white] ({f(cx)},{f(cy + H)}) ellipse[x radius={f(a)},y radius={f(b)}];",
            ell(cx, cy, a, b, 0, 180, "cache"),
            ell(cx, cy, a, b, 180, 360, st),
            rf"\draw[{st}] ({f(cx)},{f(cy + H)}) ellipse[x radius={f(a)},y radius={f(b)}];",
            rf"\draw[{st}] ({f(cx - a)},{f(cy)}) -- ({f(cx - a)},{f(cy + H)}) ({f(cx + a)},{f(cy)}) -- ({f(cx + a)},{f(cy + H)});"]


def sphere(cx, cy, R, fond="face", st="solide", equateur=True):
    out = [rf"\fill[{fond}] ({f(cx)},{f(cy)}) circle ({f(R)});"]
    if equateur:
        out += [ell(cx, cy, R, R * SE, 0, 180, "cache"), ell(cx, cy, R, R * SE, 180, 360, st)]
    out.append(rf"\draw[{st}] ({f(cx)},{f(cy)}) circle ({f(R)});")
    return out


# ================================================================ la montgolfière, vue d'en dessous
SB = 0.3
CB = math.sqrt(1 - SB * SB)


def ballon_geo(R, d):
    r = math.sqrt(R * R - d * d)
    sth = -(d / r) * (SB / CB)                     # paramètre des deux points de contact (côté arrière)
    tha = math.degrees(math.asin(sth))
    Xa, Ya = r * math.cos(math.radians(tha)), r * math.sin(math.radians(tha)) * SB - d * CB
    phia = math.degrees(math.atan2(Ya, Xa))        # contour : de phia à 180 - phia (par le haut)
    return r, -d * CB, r * SB, phia


def dans_bouche(p, R, d, s, o):
    r, yh, b, _ = ballon_geo(R, d)
    x, y = (p[0] - o[0]) / s, (p[1] - o[1]) / s
    return (x / r) ** 2 + ((y - yh) / b) ** 2 <= 1 + 1e-9


def segment_interieur(p, q, R, d, s, o, st_vu, st_cache):
    """Segment intérieur à l'enveloppe : vu seulement là où il se projette dans la bouche ouverte."""
    n = 400
    pts = [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(n + 1)]
    out, debut, etat = [], pts[0], dans_bouche(pts[0], R, d, s, o)
    for i in range(1, n + 1):
        e = dans_bouche(pts[i], R, d, s, o)
        if e != etat or i == n:
            fin = pts[i]
            if math.dist(debut, fin) > .04:
                out.append(rf"\draw[{st_vu if etat else st_cache}] {Q(debut)} -- {Q(fin)};")
            debut, etat = pts[i], e
    return out


def ballon(R, d, s, o=(0, 0), st="solide", fond="face", bouche=N):
    r, yh, b, phia = ballon_geo(R, d)
    cx, cy = o
    return [rf"\fill[{fond}] ({f(cx + R * s * math.cos(math.radians(phia)))},{f(cy + R * s * math.sin(math.radians(phia)))}) arc[start angle={f(phia)},end angle={f(180 - phia)},radius={f(R * s)}] -- cycle;",
            rf"\fill[{fond}] ({f(cx)},{f(cy + yh * s)}) ellipse[x radius={f(r * s)},y radius={f(b * s)}];",
            rf"\fill[otNavy!14] ({f(cx)},{f(cy + yh * s)}) ellipse[x radius={f(r * s)},y radius={f(b * s)}];",
            rf"\draw[{st}] ({f(cx + R * s * math.cos(math.radians(phia)))},{f(cy + R * s * math.sin(math.radians(phia)))}) arc[start angle={f(phia)},end angle={f(180 - phia)},radius={f(R * s)}];",
            rf"\draw[{bouche},line width=.9pt] ({f(cx)},{f(cy + yh * s)}) ellipse[x radius={f(r * s)},y radius={f(b * s)}];"]


# ================================================================ quiz 1 : solides, perspective, patrons
def prisme_VF():
    D = DONNEES["prisme"]
    Vt = [(x, 0, z) for x, z in D["pentagone"]] + [(x, D["profondeur"], z) for x, z in D["pentagone"]]
    F = [tuple(range(5)), tuple(range(5, 10))] + [(i, (i + 1) % 5, (i + 1) % 5 + 5, i + 5) for i in range(5)]
    return Vt, F


def a1(corrige):
    s = .5
    Vt, F = prisme_VF()
    if not corrige:
        return tikz(polyedre(Vt, F, s))

    def style(e, vu):
        if abs(e[0] - e[1]) == 5:
            return "donnee" if vu else "donneec"
        return "rep" if vu else "repc"
    L = polyedre(Vt, F, s, fills={0: "otGreen!25"}, style=style)
    for p in Vt:
        L += point(pr(p, s), coul=V, r=1.7)
    L += notes(3.2, 2.6, [(r"$2$ bases $+ \; 5$ faces", "noteV"), (r"latérales $= 7$ faces", "noteV"),
                          (r"$5 + 5 + 5 = 15$ arêtes", "noteV"), (r"$5 + 5 = 10$ sommets", "noteV")])
    L += notes(3.2, .75, [(r"en orange : les $5$", "noteO"), (r"arêtes latérales", "noteO")])
    return tikz(L)


FIGURES["a1_enonce"] = a1(False)
FIGURES["a1_corrige"] = a1(True)


def a2(corrige):
    D = DONNEES["cone_a2"]
    s = .42
    a, b, H, tx, ty, t0 = cone_geo(D["r"], D["h"], s)
    L = cone(0, 0, D["r"], D["h"], s)
    A = (tx, ty)
    L.append(rf"\draw[cache] (0,0) -- {Q(A)};")
    if corrige:
        L.append(rf"\fill[otGreen!25] (0,0) -- {Q(A)} -- (0,{f(H)}) -- cycle;")
        L.append(rf"\draw[repc] (0,0) -- (0,{f(H)});")
        u = (math.cos(math.radians(t0)) * .2, math.sin(math.radians(t0)) * .2 * SE)
        L.append(rf"\draw[otGreenDark,line width=.5pt] ({f(u[0])},{f(u[1])}) -- ({f(u[0])},{f(u[1] + .2 * CE)}) -- (0,{f(.2 * CE)});")
        L.append(rf"\node[anchor=west,text=otGreenDark] at (.05,.74) {{$7{{,}}7$ cm}};")
        L += notes(2.05, 3.25, [(r"$SOA$ rectangle en $O$ :", "noteN"), (r"$SO^2 = 8{,}5^2 - 3{,}6^2$", "noteN"),
                                (r"$SO^2 = 72{,}25 - 12{,}96$", "noteN"), (r"$SO^2 = 59{,}29$", "noteN"),
                                (r"$SO = 7{,}7$ cm", "noteV")])
    L.append(rf"\draw[otNavy,line width=1.3pt] {Q(A)} -- (0,{f(H)});")
    L += point((0, H), "$S$", "south")
    L += point((0, 0), "$O$", "east")
    L += point(A, "$A$", "west")
    L.append(rf"\node[anchor=north,text=otInk,font=\small,inner sep=1.5pt] at ({f(tx * .38)},{f(ty * .38 - .01)}) {{$3{{,}}6$ cm}};")
    m = (tx * .5, (ty + H) * .5)
    L.append(rf"\node[anchor=west,text=otInk] at ({f(m[0] + .12)},{f(m[1] + .05)}) {{$8{{,}}5$ cm}};")
    return tikz(L)


FIGURES["a2_enonce"] = a2(False)
FIGURES["a2_corrige"] = a2(True)


def a3():
    D = DONNEES["patron_a3"]
    r, h = D["r"], D["h"]
    s = .23
    Lr = 2 * math.pi * r * s
    Hr = h * s
    rs = r * s
    cx = rs + .25
    L = [rf"\fill[face] (0,0) rectangle ({f(Lr)},{f(Hr)});",
         rf"\fill[face] ({f(cx)},{f(Hr + rs)}) circle ({f(rs)});",
         rf"\fill[face] ({f(cx)},{f(-rs)}) circle ({f(rs)});",
         rf"\draw[solide] (0,0) rectangle ({f(Lr)},{f(Hr)});",
         rf"\draw[solide] ({f(cx)},{f(-rs)}) circle ({f(rs)});",
         rf"\draw[rep] ({f(cx)},{f(Hr + rs)}) circle ({f(rs)});",
         rf"\draw[rep] (0,{f(Hr)}) -- ({f(Lr)},{f(Hr)});",
         rf"\draw[hauteur] ({f(cx)},{f(Hr + rs)}) -- ({f(cx + rs)},{f(Hr + rs)});",
         rf"\fill[otNavy] ({f(cx)},{f(Hr + rs)}) circle (1.3pt);",
         rf"\node[anchor=west,text=otInk] at ({f(cx + rs + .05)},{f(Hr + rs)}) {{$3{{,}}5$ cm}};",
         rf"\draw[cot,otGreenDark] (0,{f(Hr * .42)}) -- ({f(Lr)},{f(Hr * .42)});",
         rf"\node[anchor=south,text=otGreenDark] at ({f(Lr / 2)},{f(Hr * .42 + .02)}) {{$L = 2 \times \pi \times 3{{,}}5 = 7\pi \approx 22{{,}}0$ cm}};",
         rf"\draw[cot,otNavy] ({f(Lr + .25)},0) -- ({f(Lr + .25)},{f(Hr)});",
         rf"\node[anchor=west,text=otInk] at ({f(Lr + .3)},{f(Hr / 2)}) {{$9$ cm}};"]
    L += notes(cx + rs + .3, -.25, [(r"en vert : deux longueurs égales,", "noteV"),
                                    (r"le grand côté et le tour du disque", "noteV")])
    return tikz(L)


FIGURES["a3_corrige"] = a3()


def a4():
    Lx, W, H = DONNEES["pave_a4"]
    s = .21
    Vt, F = pave_VF(Lx, W, H)
    larg = s * (Lx + CX * W)
    L = []
    avant = [(0, 1), (1, 2), (2, 3), (3, 0)]
    fuy = [(0, 4), (1, 5), (2, 6), (3, 7)]
    arr = [(4, 5), (5, 6), (6, 7), (7, 4)]
    titres = ["face avant", "fuyantes", "face arrière", "pointillés"]
    for k in range(4):
        o = (k * (larg + .2), 0)
        seg = lambda e, st: rf"\draw[{st}] {Q(pr(Vt[e[0]], s, o))} -- {Q(pr(Vt[e[1]], s, o))};"
        if k == 3:
            L += polyedre(Vt, F, s, o, style=lambda e, vu: None if vu else "repc")
        else:
            if k >= 1:
                L.append(rf"\fill[face] " + " -- ".join(Q(pr(Vt[i], s, o)) for i in (0, 1, 2, 3)) + " -- cycle;")
            for e in avant:
                L.append(seg(e, "rep" if k == 0 else "solide"))
            if k >= 1:
                for e in fuy:
                    L.append(seg(e, "otGreenDark,line width=.9pt" if k == 1 else "solide"))
            if k == 2:
                for e in arr:
                    L.append(seg(e, "otGreenDark,line width=.9pt"))
        L.append(rf"\node[titreP,anchor=south] at ({f(o[0] + larg / 2)},{f(s * (H + CY * W) + .08)}) {{{k + 1}}};")
        L.append(rf"\node[anchor=north,text=otGreenDark,font=\small] at ({f(o[0] + larg / 2)},-.12) {{{titres[k]}}};")
    return tikz(L)


FIGURES["a4_corrige"] = a4()


# ---------------------------------------------------------------- patrons du cube : pliage simulé
def _mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))


_ROT = {(1, 0): ((0, 0, 1), (0, 1, 0), (-1, 0, 0)), (-1, 0): ((0, 0, -1), (0, 1, 0), (1, 0, 0)),
        (0, 1): ((1, 0, 0), (0, 0, 1), (0, -1, 0)), (0, -1): ((1, 0, 0), (0, 0, -1), (0, 1, 0))}


def plier(cells):
    """Face du cube (normale dans le repère du cube) sur laquelle tombe chaque carré du patron."""
    Rm = {cells[0]: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    file = [cells[0]]
    while file:
        c = file.pop(0)
        for (dx, dy), Rot in _ROT.items():
            v = (c[0] + dx, c[1] + dy)
            if v in cells and v not in Rm:
                Rm[v] = _mul(Rot, Rm[c])
                file.append(v)
    return {c: tuple(-R[2][i] for i in range(3)) for c, R in Rm.items()}   # Rᵀ (0, 0, −1)


def superposes(cells):
    fa = plier(cells)
    return [c for c in cells if sum(1 for d in cells if fa[d] == fa[c]) > 1]


CENTRES_PATRONS = {1: (.85, 2.3), 2: (3.05, 2.3), 3: (5.25, 2.3), 4: (1.95, 0), 5: (4.15, 0)}   # (centre, bas de la rangée)


def a5(corrige):
    u = .34
    L = []
    for n, cells in DONNEES["patrons"].items():
        larg = (max(i for i, _ in cells) + 1) * u
        ox, oy = CENTRES_PATRONS[n][0] - larg / 2, CENTRES_PATRONS[n][1]
        mauvais = superposes(cells)
        for (i, j) in cells:
            fond = "face"
            if corrige:
                fond = "otGreen!30" if not mauvais else ("otOrange!45" if (i, j) in mauvais else "face")
            L.append(rf"\fill[{fond}] ({f(ox + i * u)},{f(oy + j * u)}) rectangle ({f(ox + (i + 1) * u)},{f(oy + (j + 1) * u)});")
            L.append(rf"\draw[otNavy,line width=.8pt] ({f(ox + i * u)},{f(oy + j * u)}) rectangle ({f(ox + (i + 1) * u)},{f(oy + (j + 1) * u)});")
        L.append(rf"\node[titreP,anchor=north] at ({f(ox + larg / 2)},{f(oy - .06)}) {{dessin {n}}};")
        if corrige:
            txt, coul = ("patron", "otGreenDark") if not mauvais else ("non : superposés", "otOrange!75!black")
            L.append(rf"\node[anchor=north,text={coul},font=\small] at ({f(ox + larg / 2)},{f(oy - .4)}) {{{txt}}};")
    return tikz(L)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ================================================================ quiz 2 : volumes, aires, sections
def b1():
    w, h = .52, .5
    noms = [r"m³", r"dm³ $=$ L", r"cm³"]
    L = []
    for g in range(3):
        L.append(rf"\fill[{'otGreen!18' if g == 1 else 'otSky'}] ({f(3 * g * w)},{f(h)}) rectangle ({f(3 * (g + 1) * w)},{f(2 * h)});")
        L.append(rf"\node[text=otNavy] at ({f((3 * g + 1.5) * w)},{f(1.5 * h)}) {{{noms[g]}}};")
    for i in range(10):
        lw = ".9pt" if i % 3 == 0 else ".4pt"
        L.append(rf"\draw[otNavy,line width={lw}] ({f(i * w)},0) -- ({f(i * w)},{f(h if i % 3 else 2 * h)});")
    L += [rf"\draw[otNavy,line width=.9pt] (0,0) -- ({f(9 * w)},0) (0,{f(h)}) -- ({f(9 * w)},{f(h)}) (0,{f(2 * h)}) -- ({f(9 * w)},{f(2 * h)});"]
    chiffres = {2: ("0", N), 3: ("4", N), 4: ("5", N), 5: ("0", V)}
    for c, (t, coul) in chiffres.items():
        L.append(rf"\node[text={coul}] at ({f((c + .5) * w)},{f(h / 2)}) {{${t}$}};")
    L.append(rf"\node[text=otNavy] at ({f(3 * w - .06)},{f(.1)}) {{,}};")
    L.append(rf"\draw[otGreenDark,line width=1.2pt] ({f(5 * w)},{f(-.06)}) -- ({f(6 * w)},{f(-.06)});")
    L += notes(0, -.2, [(r"$1$ m³ $= 1\,000$ dm³ et $1$ dm³ $= 1$ L", "noteN"),
                        (r"$0{,}45$ m³ $= 450$ dm³ $= 450$ L", "noteV")])
    return tikz(L)


FIGURES["b1_corrige"] = b1()


def b2():
    D = DONNEES["cone_b2"]
    s = .33
    a, b, H, tx, ty, t0 = cone_geo(D["r"], D["h"], s)
    L = cone(0, 0, D["r"], D["h"], s)
    L += [rf"\draw[hauteur] (0,0) -- (0,{f(H)});", rf"\draw[hauteur] (0,0) -- ({f(a)},0);",
          rf"\fill[otOrange!85!black] (0,0) circle (1.4pt);",
          rf"\node[anchor=east,text=otOrange!75!black,font=\small] at (-.06,{f(H * .4)}) {{$6$ cm}};",
          rf"\node[anchor=north,text=otOrange!75!black,font=\small,inner sep=1pt] at ({f(a * .5)},-.01) {{$5$ cm}};"]
    L += notes(2.05, 2.0, [(r"$V = \dfrac{\pi \times 5^2 \times 6}{3}$", "noteN"),
                          (r"$V = \dfrac{150\pi}{3} = 50\pi$ cm³", "noteV"),
                          (r"$V \approx 157{,}1$ cm³", "noteV")])
    return tikz(L)


FIGURES["b2_corrige"] = b2()


def abri_VF():
    D = DONNEES["abri"]
    c, hp, hy = D["c"], D["h_pave"], D["h_pyr"]
    Vt = [(0, 0, 0), (c, 0, 0), (c, c, 0), (0, c, 0), (0, 0, hp), (c, 0, hp), (c, c, hp), (0, c, hp), (c / 2, c / 2, hp + hy)]
    F = [(0, 1, 2, 3), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8)]
    return Vt, F


def b3(corrige):
    D = DONNEES["abri"]
    s = .5
    Vt, F = abri_VF()
    fills = {1: "otGreen!20", 2: "otGreen!20", 5: "otGreen!40", 6: "otGreen!40"} if corrige else None
    L = polyedre(Vt, F, s, fills=fills)
    c, hp, hy = D["c"], D["h_pave"], D["h_pyr"]
    S, Om = pr(Vt[8], s), pr((c / 2, c / 2, hp), s)
    L += [rf"\draw[hauteur] {Q(S)} -- {Q(Om)};", rf"\fill[otOrange!85!black] {Q(Om)} circle (1.3pt);",
          rf"\node[anchor=west,text=otOrange!75!black] at ({f(S[0] + .45)},{f(S[1] + .1)}) {{hauteur : $1{{,}}8$ m}};",
          rf"\node[anchor=north,text=otInk] at {Q(pr((c / 2, 0, 0), s))} {{$4$ m}};",
          rf"\node[anchor=north west,text=otInk] at {Q(pr((c, c / 2, 0), s))} {{$4$ m}};",
          rf"\node[anchor=east,text=otInk] at {Q(pr((0, 0, hp / 2), s))} {{$2{{,}}2$ m}};"]
    if corrige:
        L += notes(-.6, -.45, [(r"pavé : $4 \times 4 \times 2{,}2 = 35{,}2$ m³", "noteN"),
                               (r"pyramide : $\dfrac{4 \times 4 \times 1{,}8}{3} = 9{,}6$ m³", "noteN"),
                               (r"abri : $35{,}2 + 9{,}6 = 44{,}8$ m³", "noteV")])
    return tikz(L)


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


def b4():
    L = []
    titres = [r"rectangle identique", r"disque de même rayon", r"disque plus petit", r"cercle"]
    pas, y0 = 1.68, 0
    # 1. pavé coupé parallèlement à la face de droite
    s, Lx, W, H, x0 = .21, 4, 3, 3.2, 2.6
    Vt, F = pave_VF(Lx, W, H)
    o = (0, 0)
    L += polyedre(Vt, F, s, o)
    sec = [(x0, 0, 0), (x0, 0, H), (x0, W, H), (x0, W, 0)]
    L.append(rf"\fill[otGreen!30] " + " -- ".join(Q(pr(p, s, o)) for p in sec) + " -- cycle;")
    for p, q, st in ((sec[0], sec[1], "rep"), (sec[1], sec[2], "rep"), (sec[2], sec[3], "repc"), (sec[3], sec[0], "repc")):
        L.append(rf"\draw[{st}] {Q(pr(p, s, o))} -- {Q(pr(q, s, o))};")
    L.append(rf"\draw[otGreenDark,line width=1.4pt] {Q(pr((Lx, 0, 0), s, o))} -- {Q(pr((Lx, 0, H), s, o))} -- {Q(pr((Lx, W, H), s, o))};")
    # 2. cylindre
    cx = pas * 1 + .55
    r, h, sc = 1.45, 2.4, .34
    L += cylindre(cx, 0, r, h, sc)
    a, b, Hh = r * sc, r * sc * SE, h * sc * CE
    L += [rf"\fill[otGreen!30] ({f(cx)},{f(Hh / 2)}) ellipse[x radius={f(a)},y radius={f(b)}];",
          ell(cx, Hh / 2, a, b, 0, 180, "repc"), ell(cx, Hh / 2, a, b, 180, 360, "rep")]
    # 3. cône
    cx = pas * 2 + .55
    L += cone(cx, 0, 1.5, 2.9, .34)
    a, b, Hc, tx, ty, t0 = cone_geo(1.5, 2.9, .34)
    k, ys = .5, Hc / 2
    L += [rf"\fill[otGreen!30] ({f(cx)},{f(ys)}) ellipse[x radius={f(k * a)},y radius={f(k * b)}];",
          ell(cx, ys, k * a, k * b, t0, 180 - t0, "repc"), ell(cx, ys, k * a, k * b, 180 - t0, 360 + t0, "rep"),
          rf"\draw[solide] ({f(cx - tx)},{f(ty)}) -- ({f(cx)},{f(Hc)}) -- ({f(cx + tx)},{f(ty)});"]
    # 4. sphère coupée à 0,45 R au-dessus du centre : partie vue jusqu'aux points de contact avec le contour
    cx, R, dd = pas * 3 + .62, .55, .45
    yc = .48
    L += sphere(cx, yc, R)
    rho = math.sqrt(1 - dd * dd) * R
    t1 = math.degrees(math.asin(dd * R / rho * SE / CE))
    ys = yc + dd * R * CE
    L += [ell(cx, ys, rho, rho * SE, t1, 180 - t1, "repc"),
          ell(cx, ys, rho, rho * SE, 180 - t1, 360 + t1, "otGreenDark,line width=1.3pt")]
    for k, t in enumerate(titres):
        xm = [.55, pas + .55, 2 * pas + .55, 3 * pas + .62][k]
        L.append(rf"\node[anchor=north,text=otGreenDark,font=\small,align=center,text width=1.6cm] at ({f(xm)},-.32) {{{t}}};")
    return tikz(L)


FIGURES["b4_corrige"] = b4()


def b5(corrige):
    Lx, W, H = DONNEES["pave_b5"]
    s = .3
    Vt, F = pave_VF(Lx, W, H)
    A, B, C, D, E, Fp, G, Hh = [pr(p, s) for p in Vt]
    L = polyedre(Vt, F, s)
    fond, vu, ca = ("otGreen!28", "rep", "repc") if corrige else ("otOrange!18", "donnee", "donneec")
    L.insert(3, rf"\fill[{fond}] {Q(A)} -- {Q(D)} -- {Q(G)} -- {Q(Fp)} -- cycle;")
    L += [rf"\draw[{vu}] {Q(D)} -- {Q(G)};", rf"\draw[{ca}] {Q(A)} -- {Q(Fp)};"]
    if corrige:
        L += [rf"\draw[{vu}] {Q(A)} -- {Q(D)} {Q(G)} -- {Q(Fp)};"]
    for nom, p, anc in (("A", A, "north east"), ("B", B, "north west"), ("C", C, "north west"), ("D", D, "east"),
                        ("E", E, "south east"), ("F", Fp, "west"), ("G", G, "south west"), ("H", Hh, "south east")):
        L.append(lab(Q(p), f"${nom}$", anc))
    L += [rf"\node[anchor=north,text=otInk] at ({f((A[0] + B[0]) / 2)},-.32) {{$12$ cm}};",
          rf"\node[anchor=north west,text=otInk] at {Q(pr((Lx, W * .45, 0), s))} [xshift=2pt] {{$5$ cm}};",
          rf"\node[anchor=east,text=otInk] at {Q(pr((0, 0, H * .45), s))} [xshift=-2pt] {{$4$ cm}};"]
    if corrige:
        L += notes(-.3, -.85, [(r"$ABF$ rectangle en $B$ :", "noteN"), (r"$AF^2 = 12^2 + 5^2 = 169$, $AF = 13$ cm", "noteV"),
                               (r"$ADGF$ : rectangle de $13$ cm sur $4$ cm", "noteV"), (r"aire : $13 \times 4 = 52$ cm²", "noteV")])
    return tikz(L)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ================================================================ quiz 3 : agrandir, réduire, se repérer
def cube_grille(n, s, o, fill="face"):
    Vt, F = pave_VF(n, n, n)
    L = polyedre(Vt, F, s, o, fill=fill)
    g = "otNavy!45,line width=.4pt"
    for i in range(1, n):
        L += [rf"\draw[{g}] {Q(pr((i, 0, 0), s, o))} -- {Q(pr((i, 0, n), s, o))} -- {Q(pr((i, n, n), s, o))};",
              rf"\draw[{g}] {Q(pr((0, 0, i), s, o))} -- {Q(pr((n, 0, i), s, o))} -- {Q(pr((n, n, i), s, o))};",
              rf"\draw[{g}] {Q(pr((0, i, n), s, o))} -- {Q(pr((n, i, n), s, o))} -- {Q(pr((n, i, 0), s, o))};"]
    L += polyedre(Vt, F, s, o, fill=None)
    return L


def c1():
    s = .36
    L = cube_grille(1, s, (0, 0), fill="otGreen!35")
    L += cube_grille(4, s, (1.75, 0))
    L += [rf"\draw[fl,otGreenDark,line width=.9pt] (.72,.28) -- (1.6,.28);",
          rf"\node[anchor=south,text=otGreenDark] at (1.16,.3) {{$\times 4$}};"]
    L += notes(4.15, 1.75, [(r"$4 \times 4 \times 4 = 64$", "noteV"), (r"petits cubes", "noteV"),
                            (r"volume $\times \, 4^3 = \times \, 64$", "noteV")])
    return tikz(L)


FIGURES["c1_corrige"] = c1()


def c2():
    R, lon0 = 1.6, 40.0
    lat, lon = DONNEES["K"]
    L = globe(R, lon0, meridiens=[lon], legendes=False)
    L += _cours.trace_parallele(0, R, "otGreenDark,line width=1.6pt", "otGreenDark,line width=.6pt,dash pattern=on 2.5pt off 2pt")
    K = sp(lat, lon, R, lon0)
    L += point(K[:2], coul=V, r=2)
    L.append(rf"\node[anchor=north west,text=otGreenDark,inner sep=2pt] at {Q(K[:2])} {{$K$}};")
    e = sp(0, -38, R, lon0)
    L += [rf"\node[anchor=north east,text=otGreenDark,font=\small] at ({f(-1.02 * R)},{f(-.55 * R)}) {{équateur}};",
          rf"\draw[otGreenDark,line width=.4pt] ({f(-1.02 * R)},{f(-.55 * R)}) -- {Q(e[:2])};"]
    g = sp(55, 0, R, lon0)
    L += [rf"\node[anchor=south east,text=otOrange!75!black,font=\small,align=right] at ({f(-.8 * R)},{f(.9 * R)}) {{méridien de\\Greenwich}};",
          rf"\draw[otOrange!75!black,line width=.4pt] ({f(-.8 * R)},{f(.9 * R)}) -- {Q(g[:2])};"]
    L += notes(1.07 * R, .45 * R, [(r"latitude $0^\circ$ :", "noteV"), (r"sur l'équateur", "noteV"),
                                   (r"longitude $72^\circ$ E :", "noteN"), (r"le méridien de $K$", "noteN")])
    return tikz(L)


FIGURES["c2_corrige"] = c2()


def c3():
    r, h, s, k = 1.6, 4.2, .62, .75
    a, b, H, tx, ty, t0 = cone_geo(r, h, s)
    L = cone(0, 0, r, h, s)
    L += cone_section(0, 0, r, h, s, k)
    L.append(rf"\draw[otNavy,line width=.9pt] ({f(-tx)},{f(ty)}) -- (0,{f(H)}) -- ({f(tx)},{f(ty)});")
    ys = H * (1 - k)
    for y in (H, ys, 0):
        x0 = .2 if y == H else ((k * a + .1) if y == ys else a + .1)
        L.append(rf"\draw[otMuted,line width=.5pt] ({f(x0)},{f(y)}) -- ({f(a + .95)},{f(y)});")
    L += [rf"\draw[cot,otGreenDark] ({f(a + .35)},{f(H)}) -- ({f(a + .35)},{f(ys)});",
          rf"\node[anchor=east,text=otGreenDark] at ({f(a + .3)},{f((H + ys) / 2)}) {{$\frac{{3}}{{4}}h$}};",
          rf"\draw[cot,otNavy] ({f(a + .85)},{f(H)}) -- ({f(a + .85)},0);",
          rf"\node[anchor=west,text=otNavy] at ({f(a + .9)},{f(H / 2)}) {{$h$}};",
          rf"\fill[otNavy] (0,{f(H)}) circle (1.5pt);"]
    L += notes(-a - .1, -b - .2, [(r"grand cône : $640$ cm³ ; $k = \dfrac{3}{4}$", "noteN"),
                                  (r"$k^3 = \left(\dfrac{3}{4}\right)^3 = \dfrac{27}{64}$", "noteN"),
                                  (r"petit cône : $640 \times \dfrac{27}{64} = 270$ cm³", "noteV")])
    return tikz(L)


FIGURES["c3_corrige"] = c3()


def c4(corrige):
    Lx, W, H = DONNEES["pave_c4"]
    s = .62
    P3 = lambda x, y, z: pr((x, y, z), s)
    L = [rf"\fill[face] {Q(P3(0, 0, 0))} -- {Q(P3(Lx, 0, 0))} -- {Q(P3(Lx, W, 0))} -- {Q(P3(Lx, W, H))} -- {Q(P3(0, W, H))} -- {Q(P3(0, 0, H))} -- cycle;"]
    Vt, F = pave_VF(Lx, W, H)
    L += polyedre(Vt, F, s, fill=None)
    L += [rf"\draw[solide,-{{Stealth[length=2mm]}}] {Q(P3(Lx, 0, 0))} -- {Q(P3(Lx + 1.3, 0, 0))};",
          rf"\draw[solide,-{{Stealth[length=2mm]}}] {Q(P3(0, 0, H))} -- {Q(P3(0, 0, H + 1.1))};",
          rf"\draw[cache] {Q(P3(0, 0, 0))} -- {Q(P3(0, W, 0))};",
          rf"\draw[solide,-{{Stealth[length=2mm]}}] {Q(P3(0, W, 0))} -- {Q(P3(0, W + 1.6, 0))};",
          lab(Q(P3(Lx + 1.3, 0, 0)), "$x$", "west"), lab(Q(P3(0, W + 1.6, 0)), "$y$", "south east"),
          lab(Q(P3(0, 0, H + 1.1)), "$z$", "east"), lab(Q(P3(0, 0, 0)), "$O$", "north east")]
    for i in range(1, Lx + 1):
        L.append(rf"\node[anchor=north,text=otMuted,font=\otRegular\footnotesize] at {Q(P3(i, 0, 0))} {{{i}}};")
    for j in range(1, W + 1):
        L.append(rf"\node[anchor=south east,text=otMuted,font=\otRegular\footnotesize,inner sep=1.5pt] at {Q(P3(0, j, 0))} {{{j}}};")
    for k in range(1, H + 1):
        L.append(rf"\node[anchor=east,text=otMuted,font=\otRegular\footnotesize] at {Q(P3(0, 0, k))} {{{k}}};")
    pts = DONNEES["points_c4"]
    if corrige:
        x, y, z = pts["I"]
        L += [rf"\draw[guide] {Q(P3(x, 0, z))} -- {Q(P3(x, y, z))} -- {Q(P3(0, y, z))};",
              rf"\draw[guide] {Q(P3(x, 0, 0))} -- {Q(P3(x, 0, z))};"]
        L.append(rf"\draw[otGreenDark,line width=1.4pt] {Q(P3(0, 0, 0))} -- {Q(P3(Lx, 0, 0))};")
    anc = {"A": "south east", "B": "south", "C": "south west", "I": "west"}
    for nom, p in pts.items():
        L += point(P3(*p), coul=N, r=1.9)
        L.append(rf"\node[anchor={anc[nom]},text=otNavy,inner sep=2.5pt] at {Q(P3(*p))} {{${nom}$}};")
    if corrige:
        L += notes(4.05, 2.35, [(r"$A(4\ ;\ 0\ ;\ 0)$", "noteV"), (r"$B(0\ ;\ 2\ ;\ 3)$", "noteV"),
                                (r"$C(4\ ;\ 2\ ;\ 3)$", "noteV"), (r"$I(2\ ;\ 1\ ;\ 3)$", "noteV")], dy=.5)
        L += notes(4.05, .3, [(r"ordre : $(x\ ;\ y\ ;\ z)$", "noteN")])
    return tikz(L)


FIGURES["c4_enonce"] = c4(False)
FIGURES["c4_corrige"] = c4(True)


def c5():
    D = DONNEES["cyl_c5"]
    r, h, k = D["r"], D["h"], D["k"]
    s = .14
    L = []
    for (cx, rr, hh, coul, lr, lh, cote) in ((.95, r, h, "otInk", r"$2{,}5$ cm", r"$4$ cm", -1),
                                             (3.2, k * r, k * h, "otGreenDark", r"$7{,}5$ cm", r"$12$ cm", 1)):
        a, b, H = rr * s, rr * s * SE, hh * s * CE
        L += cylindre(cx, 0, rr, hh, s)
        xc = cx + cote * (a + .18)
        L += [rf"\draw[hauteur] ({f(cx)},{f(H)}) -- ({f(cx + a)},{f(H)});", rf"\fill[otNavy] ({f(cx)},{f(H)}) circle (1.2pt);",
              rf"\node[anchor=south,text={coul}] at ({f(cx + a / 2)},{f(H + b + .02)}) {{{lr}}};",
              rf"\draw[cot,otMuted] ({f(xc)},0) -- ({f(xc)},{f(H)});",
              rf"\node[anchor={'east' if cote < 0 else 'west'},text={coul}] at ({f(xc + cote * .05)},{f(H / 2)}) {{{lh}}};"]
    L += [rf"\draw[fl,otGreenDark,line width=.9pt] (1.55,.3) -- (2.0,.3);",
          rf"\node[anchor=south,text=otGreenDark] at (1.77,.32) {{$\times 3$}};"]
    L += notes(0, -.42, [(r"rayon et hauteur $\times \, 3$", "noteV"), (r"aire de la base $\times \, 3^2 = \times \, 9$", "noteV"),
                         (r"volume $\times \, 3^3 = \times \, 27$ : $25\pi \times 27 = 675\pi$ cm³", "noteV")])
    return tikz(L)


FIGURES["c5_corrige"] = c5()


# ================================================================ épreuve : la montgolfière
def x_ballon(mode=""):
    D = DONNEES["ballon"]
    R, d = D["R"], D["d"]
    s = .34
    r, yh, b, phia = ballon_geo(R, d)
    o = (0, 0)
    L = ballon(R, d, s)
    Hs = (0, yh * s)
    L += segment_interieur((0, 0), Hs, R, d, s, o, "otOrange!85!black,line width=.8pt", "hauteur")
    if mode == "x5":
        th = math.radians(DONNEES["ballon"].get("thetaM", 30))
        M = (r * s * math.cos(th), (yh + r * math.sin(th) * SB) * s)
        L += segment_interieur((0, 0), M, R, d, s, o, "otNavy,line width=.8pt", "cache")
        u = (math.cos(th) * .17, math.sin(th) * SB * .17)          # angle droit en H, dessiné en perspective
        L += [rf"\draw[otGreenDark,line width=1.6pt] {Q(Hs)} -- {Q(M)};",
              rf"\draw[otGreenDark,line width=.5pt] ({f(u[0])},{f(yh * s + u[1])}) -- ({f(u[0])},{f(yh * s + u[1] + .17 * CB)}) -- (0,{f(yh * s + .17 * CB)});"]
        L += point(M, "$M$", "west", V)
        L.append(rf"\node[anchor=west,text=otInk] at ({f(M[0] / 2 + .1)},{f(M[1] / 2)}) {{$6{{,}}5$ m}};")
    else:
        Rr = (R * s * math.cos(math.radians(150)), R * s * math.sin(math.radians(150)))
        L.append(rf"\draw[cache] (0,0) -- {Q(Rr)};")
        L.append(rf"\node[anchor=south west,text=otInk] at ({f(Rr[0] / 2 + .02)},{f(Rr[1] / 2 + .04)}) {{$6{{,}}5$ m}};")
    L += point((0, 0), "$O$", "south west")
    L += point(Hs, "$H$", "east")
    L.append(rf"\node[anchor=east,text=otOrange!75!black] at (-.05,{f(yh * s * .5)}) {{$6$ m}};")
    if mode == "":
        th = math.radians(-70)
        pb = (r * s * math.cos(th), yh * s + b * s * math.sin(th))
        L += [rf"\draw[otNavy,line width=.4pt] {Q(pb)} -- ({f(R * s * .62)},{f(-R * s * 1.16)});",
              rf"\node[anchor=west,text=otNavy,font=\small] at ({f(R * s * .62)},{f(-R * s * 1.16)}) {{bouche}};"]
    if mode == "x5":
        L += notes(R * s + .08, -.25, [(r"$OHM$ rectangle", "noteN"), (r"en $H$ :", "noteN"), (r"$HM^2 = 6{,}5^2 - 6^2$", "noteN"),
                                       (r"$HM^2 = 6{,}25$", "noteN"), (r"$HM = 2{,}5$ m", "noteV")])
    return tikz(L)


FIGURES["x_ballon"] = x_ballon()
FIGURES["x5_corrige"] = x_ballon("x5")


def x1():
    L = sphere(0, 0, .9, fond="white", st="otGreenDark,line width=1.6pt")
    L += sphere(2.9, 0, .9, fond="otGreen!35")
    L += [rf"\node[anchor=south,text=otGreenDark,font=\bfseries] at (0,.98) {{la sphère}};",
          rf"\node[anchor=south,text=otNavy,font=\bfseries] at (2.9,.98) {{la boule}};"]
    L += notes(-1.15, -1.05, [(r"la surface : le tissu", "noteV"), (r"$\to$ une aire, en m²", "noteV")])
    L += notes(1.85, -1.05, [(r"la sphère et son intérieur :", "noteN"), (r"l'air $\to$ un volume, en m³", "noteN")])
    return tikz(L)


FIGURES["x1_corrige"] = x1()


def x2():
    D = DONNEES["ballon"]
    r = math.sqrt(D["R"] ** 2 - D["d"] ** 2)
    s = .42
    L = [rf"\fill[otNavy!14] (0,0) ellipse[x radius={f(r * s)},y radius={f(r * s * SB)}];",
         rf"\draw[otNavy,line width=.9pt] (0,0) ellipse[x radius={f(r * s)},y radius={f(r * s * SB)}];",
         rf"\fill[otGreen!25] (3.4,0) circle ({f(r * s)});",
         rf"\draw[otGreenDark,line width=1.3pt] (3.4,0) circle ({f(r * s)});",
         rf"\draw[fl,otGreenDark,line width=.9pt] (1.35,0) -- (2.15,0);"]
    L += point((0, 0), "$H$", "west", N, 1.3) + point((3.4, 0), "$H$", "south", V, 1.3)
    L += [rf"\node[anchor=north,text=otNavy,align=center,font=\small] at (0,-1.2) {{sur le dessin :\\vue de biais, aplatie}};",
          rf"\node[anchor=north,text=otGreenDark,align=center,font=\small] at (3.4,-1.2) {{en réalité :\\un cercle de centre $H$}};"]
    return tikz(L)


FIGURES["x2_corrige"] = x2()


def boule_R(fond, st, rayon_txt="$6{,}5$ m", s=1.0):
    L = sphere(0, 0, s, fond=fond, st=st)
    c, sn = math.cos(math.radians(55)), math.sin(math.radians(55))
    L += [rf"\draw[hauteur] (0,0) -- ({f(s * c)},{f(s * sn)});", rf"\fill[otOrange!85!black] (0,0) circle (1.4pt);",
          rf"\node[anchor=south east,text=otOrange!75!black,inner sep=1.5pt] at ({f(s * c * .5)},{f(s * sn * .62)}) {{{rayon_txt}}};",
          rf"\node[anchor=east,text=otInk,inner sep=2pt] at (0,0) {{$O$}};"]
    return L


def x3():
    L = boule_R("otGreen!30", "solide")
    L += notes(1.3, .95, [(r"$V = \dfrac{4}{3} \times \pi \times 6{,}5^3$", "noteN"),
                          (r"$6{,}5^3 = 274{,}625$", "noteN"),
                          (r"$V \approx 1\,150{,}3$ m³", "noteN"), (r"$V \approx 1\,150$ m³", "noteV")])
    return tikz(L)


FIGURES["x3_corrige"] = x3()


def x4():
    L = boule_R("face", "otGreenDark,line width=1.6pt")
    L += notes(1.3, .95, [(r"$\mathcal{A} = 4\pi r^2$", "noteN"), (r"$6{,}5^2 = 42{,}25$", "noteN"),
                          (r"$\mathcal{A} = 4 \times 42{,}25 \times \pi = 169\pi$", "noteN"),
                          (r"$\mathcal{A} \approx 531$ m²", "noteV")])
    return tikz(L)


FIGURES["x4_corrige"] = x4()


def deux_ballons(lignes):
    D = DONNEES["ballon"]
    R, d, k = D["R"], D["d"], D["k"]
    s = .16
    L = ballon(R, d, s, (0, 0)) + ballon(k * R, k * d, s, (3.0, 0), st="otGreenDark,line width=1.4pt", fond="otGreen!20")
    for (ox, RR, txt, coul) in ((0, R, r"$6{,}5$ m", "otInk"), (3.0, k * R, r"$7{,}8$ m", "otGreenDark")):
        e = (ox + RR * s * math.cos(math.radians(150)), RR * s * math.sin(math.radians(150)))
        L += [rf"\draw[cache] ({f(ox)},0) -- {Q(e)};", rf"\fill[otNavy] ({f(ox)},0) circle (1.2pt);",
              rf"\node[anchor=south west,text={coul}] at ({f((ox + e[0]) / 2)},{f(e[1] / 2 + .05)}) {{{txt}}};"]
    L += [rf"\draw[fl,otGreenDark,line width=.9pt] (1.2,.2) -- (1.62,.2);",
          rf"\node[anchor=south,text=otGreenDark] at (1.41,.22) {{$\times 1{{,}}2$}};"]
    L += notes(-1.05, -1.55, lignes)
    return tikz(L)


FIGURES["x6_corrige"] = deux_ballons([(r"longueurs $\times \, 1{,}2$ : $6{,}5 \times 1{,}2 = 7{,}8$ m", "noteV"),
                                      (r"aires $\times \, 1{,}2^2 = \times \, 1{,}44$", "noteV"),
                                      (r"volumes $\times \, 1{,}2^3 = \times \, 1{,}728$", "noteV")])
FIGURES["x7_corrige"] = deux_ballons([(r"aire $\times \, 1{,}2^2 = \times \, 1{,}44$", "noteN"),
                                      (r"$169\pi \times 1{,}44 = 243{,}36\pi \approx 765$ m²", "noteV"),
                                      (r"contrôle : $4\pi \times 7{,}8^2 = 243{,}36\pi$", "noteN")])


def x8():
    D = DONNEES["vol"]
    ech = 5.0                      # cm par degré de longitude (extrait de carte, latitude 47° N)
    y0, g, dr = 0, -.5, .48        # parallèle, bords gauche et droit (en degrés)
    L = [rf"\fill[otSky] ({f(g * ech)},-.8) rectangle ({f(dr * ech)},.8);"]
    for lo in (-0.4, -0.2, 0, 0.2, 0.4):
        st = "otOrange!85!black,line width=1.1pt" if lo == 0 else "otRule,line width=.5pt"
        L.append(rf"\draw[{st}] ({f(lo * ech)},-.8) -- ({f(lo * ech)},.8);")
        t = "0°" if lo == 0 else (f"{abs(lo):.1f}".replace(".", ",") + ("° O" if lo < 0 else "° E"))
        L.append(rf"\node[anchor=north,text=otMuted,font=\otRegular\footnotesize] at ({f(lo * ech)},-.82) {{{t}}};")
    L += [rf"\draw[otGreenDark,line width=1.2pt] ({f(g * ech)},{f(y0)}) -- ({f(dr * ech)},{f(y0)});",
          rf"\node[anchor=east,text=otGreenDark,font=\small,align=right] at ({f(g * ech - .08)},{f(y0)}) {{parallèle\\$47^\circ$ N}};",
          rf"\node[anchor=south,text=otOrange!75!black,font=\small] at (0,.82) {{méridien de Greenwich}};"]
    (la1, lo1), (la2, lo2) = D["D"], D["A"]
    pD, pA = (lo1 * ech, y0), (lo2 * ech, y0)
    L += point(pD, "$D$", "north east", N, 2) + point(pA, "$A$", "north", N, 2)
    yb = -.58
    L += [rf"\draw[cot,otGreenDark] ({f(pD[0])},{f(yb)}) -- (0,{f(yb)});",
          rf"\draw[cot,otGreenDark] (0,{f(yb)}) -- ({f(pA[0])},{f(yb)});",
          rf"\node[anchor=south,text=otGreenDark,font=\small,inner sep=1pt] at ({f((pD[0] - .2 * ech) / 2)},{f(yb + .02)}) {{$0{{,}}4^\circ$}};",
          rf"\node[anchor=south,text=otGreenDark,font=\small,inner sep=1pt] at ({f(.1 * ech)},{f(yb + .02)}) {{$0{{,}}3^\circ$}};"]
    L += notes(g * ech, -1.3, [(r"de part et d'autre de Greenwich :", "noteV"),
                               (r"on additionne, $0{,}4 + 0{,}3 = 0{,}7^\circ$", "noteV")])
    return tikz(L)


FIGURES["x8_corrige"] = x8()
