# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, pr(), polyedre(),
pave(), prisme_tri(), pyramide_carree(), cylindre(), cone(), boule(), rect(), patron_cases(), opposees(),
coins_plies(), NETS86, CROIX, NET87, LETTRES87, C45, legende(), vert() du chapitre). Nombres de faces, aires et volumes
recontrôlés dans verif_transition_146.py (TRX)."""
import math as _m

TRX = {}
_R = "otRed!85!black"
_C1, _C2, _C3 = "otOrange!35", "otGreen!30", "otSky"


def _prisme_n(n, r, h):
    """Prisme droit à base polygonale régulière à n côtés (bases horizontales)."""
    # rotation de la base choisie pour qu'aucun sommet avant ne se projette sur un sommet arrière (pas de coïncidence
    # de perspective) : en cavalière x' = x + C45·z, les paires symétriques par rapport à 19,5° sont évitées au mieux
    phi = _m.radians({5: 37.5, 6: 34.5}.get(n, 20.0))
    bas = [(r + r * _m.cos(2 * _m.pi * i / n + phi), 0.0, r + r * _m.sin(2 * _m.pi * i / n + phi)) for i in range(n)]
    haut = [(x, h, z) for x, _, z in bas]
    V = bas + haut
    faces = [list(range(n)), list(range(n, 2 * n))]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    return V, faces


def _net_aires(F, L, h, p, o=(0.0, 0.0), unite=""):
    """Patron en croix, faces colorées par paires, aire écrite dans chaque face."""
    x0, y0 = o
    xs = [x0, x0 + p, x0 + p + L, x0 + 2 * p + L]
    larg = [p, L, p, L]
    cols = [_C2, _C1, _C2, _C1]
    for x, w, c in zip(xs, larg, cols):
        rect(F, x, y0, w, h, c)
        F.texte((x + w / 2, y0 + h / 2), r"$%s$" % _nb(w * h), "center", "lab")
    for y in (y0 + h, y0 - p):
        rect(F, x0 + p, y, L, p, _C3)
        F.texte((x0 + p + L / 2, y + p / 2), r"$%s$" % _nb(L * p), "center", "lab")
    return 2 * (L * h + p * h + L * p)


def _nb(v):
    v = int(round(v)) if abs(v - round(v)) < 1e-9 else v
    s = str(v).replace(".", "{,}")
    return s if len(s) < 5 else s[:-3] + r"\," + s[-3:]


# ============================================================== COURS
def cours_compter():
    k = 0.9
    F = Fig(k)
    V, fa = pave(4.0, 2.0, 3.0)
    vues, aretes = polyedre(F, V, fa)
    groupes = {"bas": ([(0, 1), (1, 5), (4, 5), (0, 4)], "otNavy"), "haut": ([(2, 3), (2, 6), (6, 7), (3, 7)], "otOrange!90!black"),
               "côtés": ([(0, 3), (1, 2), (5, 6), (4, 7)], "otGreenDark")}
    for nom, (es, c) in groupes.items():
        for e in es:
            vu = any(vues[f_] for f_ in aretes[tuple(sorted(e))])
            F.seg(pr(V[e[0]]), pr(V[e[1]]), "%s,line width=%s%s" % (c, "1.6pt" if vu else "1pt", "" if vu else ",dash pattern=on 3pt off 2pt"))
    for v in V:
        F.pt(pr(v), None, coul="otInk")
    legende(F, ((4 + C45 * 3) * k / 2, -0.2), r"arêtes : $4$ en haut $+ 4$ en bas $+ 4$ verticales $= 12$ ; sommets : $4 + 4 = 8$")
    TRX["cours_compter"] = (len(fa), len(aretes), len(V))
    return F.code()


def cours_aire_patron():
    k = 0.42
    F = Fig(k)
    A = _net_aires(F, 5, 2, 3)
    legende(F, (5.5 * k, -3.4 * k), r"$2 \times 10 + 2 \times 6 + 2 \times 15 = 62$ cm²", "otInk")
    TRX["cours_aire_patron"] = A
    return F.code()


def cours_prisme_hexa():
    k = 0.75
    F = Fig(k)
    V, fa = _prisme_n(6, 1.4, 3.0)
    vues, aretes = polyedre(F, V, fa)
    legende(F, (1.6 * k, -0.25), r"$2 + 6 = 8$ faces ; $6 + 6 = 12$ sommets ; $6 + 6 + 6 = 18$ arêtes")
    TRX["cours_prisme_hexa"] = (len(fa), len(V), len(aretes))
    return F.code()


def cours_boite_ouverte():
    k = 0.38
    F = Fig(k)
    L, l, h = 8, 5, 3
    rect(F, 0, 0, L, l, _C3)
    F.texte((L / 2, l / 2), r"fond : $40$", "center", "lab")
    for y in (l, -h):
        rect(F, 0, y, L, h, _C1)
        F.texte((L / 2, y + h / 2), r"$24$", "center", "lab")
    for x in (-h, L):
        rect(F, x, 0, h, l, _C2)
        F.texte((x + h / 2, l / 2), r"$15$", "center", "lab")
    legende(F, (L / 2 * k, -h * k - 0.15), r"$40 + 2 \times 24 + 2 \times 15 = 118$ cm²", "otInk")
    TRX["cours_boite_ouverte"] = L * l + 2 * L * h + 2 * l * h
    return F.code()


for _nom in ("cours_compter", "cours_aire_patron", "cours_prisme_hexa", "cours_boite_ouverte"):
    FIGURES[_nom] = globals()[_nom]()


# ============================================================== ÉNONCÉ
def tr3788_enonce():
    k = 0.7
    F = Fig(k)
    V, fa = pave(4.0, 3.0, 2.0)
    polyedre(F, V, fa)
    F.lcote(pr(V[0]), pr(V[1]), "4 cm", pr(V[3]))
    F.lcote(pr(V[0]), pr(V[3]), "3 cm", pr(V[1]))
    F.lcote(pr(V[1]), pr(V[5]), "2 cm", pr(V[0]))
    TRX["3788_enonce"] = (4, 3, 2)
    return F.code()


FIGURES["tr3788_enonce"] = tr3788_enonce()


# ============================================================== CORRIGÉS
def tr3780_q2_corrige():
    k = 0.55
    F = Fig(k)
    V, fa = pave(1.8, 1.8, 1.8)
    polyedre(F, V, fa, (0, 0))
    V, fa = pyramide_carree(2.0, 2.2)
    polyedre(F, V, fa, (3.2, 0))
    V, fa = prisme_tri(2.0, 1.6, 1.6)
    polyedre(F, V, fa, (6.6, 0))
    cylindre(F, (11.8, 0.3), 0.8, 2.0)
    cone(F, (14.2, 0.3), 0.8, 2.2)
    boule(F, (16.6, 1.2), 0.9)
    F.add(r"\draw[otMuted,line width=.6pt] %s -- %s;" % (F.P((10.3, -0.3)), F.P((10.3, 3.0))))
    legende(F, (4.6 * k, -0.25), vert("polyèdres : faces planes"))
    legende(F, (14.2 * k, -0.25), r"\textcolor{otOrange!90!black}{surface courbe : ils roulent}")
    TRX["3780_q2"] = (3, 3)
    return F.code()


def tr3780_q5_corrige():
    k = 0.9
    F = Fig(k)
    V, fa = prisme_tri(3.0, 2.2, 2.4)
    coul = {tuple(fa[0]): _C1, tuple(fa[1]): _C1, tuple(fa[2]): _C2, tuple(fa[3]): _C2, tuple(fa[4]): _C2}
    polyedre(F, V, fa, coul_face=coul)
    legende(F, (2.2 * k, -0.2), r"$2$ triangles (orange) $+ 3$ rectangles (vert) $= 5$ faces")
    TRX["3780_q5"] = (sum(1 for x in fa if len(x) == 3), sum(1 for x in fa if len(x) == 4))
    return F.code()


def tr3781_q3_corrige():
    k = 0.9
    F = Fig(k)
    V, fa = pyramide_carree(3.0, 3.0)
    vues, aretes = polyedre(F, V, fa)
    for e in aretes:
        vu = any(vues[f_] for f_ in aretes[e])
        c = "otOrange!90!black" if 4 not in e else "otGreenDark"
        F.seg(pr(V[e[0]]), pr(V[e[1]]), "%s,line width=%s%s" % (c, "1.5pt" if vu else "1pt", "" if vu else ",dash pattern=on 3pt off 2pt"))
    F.pt(pr(V[4]), None, coul=_R)
    legende(F, (2.0 * k, -0.2), r"$1 + 4 = 5$ faces ; $4 + 4 = 8$ arêtes ; $4 + 1 = 5$ sommets")
    TRX["3781_q3"] = (len(fa), len(aretes), len(V))
    return F.code()


def tr3781_q5_corrige():
    k = 0.75
    F = Fig(k)
    V, fa = _prisme_n(5, 1.4, 3.0)
    vues, aretes = polyedre(F, V, fa)
    legende(F, (1.6 * k, -0.25), r"$2 + 5 = 7$ faces ; $5 + 5 = 10$ sommets ; $5 + 5 + 5 = 15$ arêtes")
    TRX["3781_q5"] = (len(fa), len(V), len(aretes))
    return F.code()


def tr3786_q1_corrige():
    k = 0.5
    F = Fig(k)
    f3, f5 = NETS86[2], NETS86[4]
    bloc = {(0, 0), (1, 0), (0, 1), (1, 1)}
    patron_cases(F, f3, (0, 0), couleurs={c: "otRed!25" for c in f3 if c in bloc})
    patron_cases(F, f5, (5.5, 0.5), couleurs={c: "otRed!25" for c in f5 if c[1] == 0})
    legende(F, (1.5 * k, -0.2), r"\textcolor{otRed!85!black}{bloc $2 \times 2$}")
    legende(F, (8.0 * k, -0.2), r"\textcolor{otRed!85!black}{$5$ carrés alignés}")
    TRX["3786_q1"] = (bloc <= set(f3), sum(1 for c in f5 if c[1] == 0))
    return F.code()


def tr3786_q4_corrige():
    k = 0.7
    F = Fig(k)
    f6 = NETS86[5]
    patron_cases(F, f6, couleurs={(0, 1): "otRed!20", (3, 1): "otRed!20"})
    for x in (0.5, 3.5):
        F.texte((x, 2.12), "dessus", "south", "txt", _R)
    legende(F, (2 * k, -0.2), r"\textcolor{otRed!85!black}{deux carrés pour le dessus, aucun pour le dessous}")
    TRX["3786_q4"] = est_patron_cube(f6)
    return F.code()


def tr3797_q1_corrige():
    k = 0.75
    F = Fig(k)
    textes = {c: r"\Large %s" % v for c, v in DE_DONNES.items()}
    textes[(1, 0)] = r"\Large\textcolor{otGreenDark}{6}"
    patron_cases(F, CROIX, textes=textes, couleurs={(1, 1): "otOrange!25", (1, 0): "otGreen!15"})
    F.add(r"\draw[otOrange!90!black,line width=1pt,-{Stealth[length=2mm]}] %s -- %s;"
          % (F.P((1.82, 2.2)), F.P((1.82, 0.8))))
    F.texte((2.15, 1.5), "on saute un carré", "west", "txt", OR)
    TRX["3797_q1"] = opposees(CROIX)[(1, 2)]
    return F.code()


def tr3797_q5_corrige():
    k = 1.0
    F = Fig(k)
    F.add(r"\fill[otMuted!30] %s rectangle %s;" % (F.P((-0.8, -0.25)), F.P((3.4, 0.0))))
    V, fa = pave(2.0, 2.0, 2.0)
    polyedre(F, V, fa)
    F.texte(pr((1.0, 2.0, 1.0)), r"\Large\textcolor{otGreenDark}{1}", "center")
    F.texte((1.3, -0.35), r"face $6$ contre la table : $7 - 6 = 1$ dessus", "north", "txt", VE)
    TRX["3797_q5"] = 7 - 6
    return F.code()


def tr3788_q1_corrige():
    k = 0.55
    F = Fig(k)
    for y0 in (0.0, -4.6):
        x = 0.0
        for (w, h, c) in ((4, 3, _C1), (2, 3, _C2), (4, 2, _C3)):
            rect(F, x, y0, w, h, c)
            F.texte((x + w / 2, y0 - 0.15), r"$%d \times %d$" % (w, h), "north", "lab")
            x += w + 0.8
    TRX["3788_q1"] = 6
    return F.code()


def tr3788_q5_corrige():
    k = 0.5
    F = Fig(k)
    A = _net_aires(F, 4, 3, 2)
    legende(F, (5.0 * k, -2.4 * k), r"$2 \times 12 + 2 \times 6 + 2 \times 8 = 52$ cm²", "otInk")
    TRX["3788_q5"] = A
    return F.code()


def tr3790_q3_corrige():
    k = 0.8
    F = Fig(k)
    F.seg((0, 1.0), (4, 1.0), VE + ",line width=2pt")
    F.seg((0, 0.0), (3.5, 0.0), _R + ",line width=2pt")
    F.texte((4.15, 1.0), r"haut de la face de droite : $4$ cm", "west", "lab", VE)
    F.texte((4.15, 0.0), r"côté du dessus : $3{,}5$ cm", "west", "lab", _R)
    F.seg((3.5, -0.2), (4.0, -0.2), _R + ",line width=.8pt,{Stealth[length=1.4mm]}-{Stealth[length=1.4mm]}")
    F.texte((3.75, -0.3), r"il manque $0{,}5$ cm", "north", "txt", _R)
    TRX["3790_q3"] = 4 - 3.5
    return F.code()


def tr3790_q5_corrige():
    k = 0.42
    F = Fig(k)
    A = _net_aires(F, 6, 2, 4)
    legende(F, (7.0 * k, -4.4 * k), r"$2 \times 12 + 2 \times 8 + 2 \times 24 = 88$ cm²", "otInk")
    TRX["3790_q5"] = A
    return F.code()


def _net87(F, mises):
    patron_cases(F, NET87)
    angs = {"A": 135, "B": 135, "C": 45, "D": 45, "E": 315, "F": 315, "G": 315, "H": 225, "K": 225, "L": 225}
    for n, p in LETTRES87.items():
        F.pt(p, n, angs[n], coul=mises.get(n, NA), tc=mises.get(n, "otInk"), d=0.16)


def tr3787_q2_corrige():
    k = 0.75
    F = Fig(k)
    _net87(F, {"K": VE, "L": VE, "E": OR, "F": OR})
    P = LETTRES87
    F.add(r"\draw[otGreenDark,line width=.9pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] %s to[bend left=35] %s;"
          % (F.P((P["L"][0] + 0.1, P["L"][1] - 0.15)), F.P((P["K"][0] - 0.15, P["K"][1] + 0.1))))
    F.add(r"\draw[otOrange!90!black,line width=.9pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] %s to[bend right=35] %s;"
          % (F.P((P["E"][0] - 0.1, P["E"][1] - 0.15)), F.P((P["F"][0] + 0.15, P["F"][1] + 0.1))))
    co = coins_plies(NET87)
    TRX["3787_q2"] = (co[P["K"]] == co[P["L"]], co[P["E"]] == co[P["F"]])
    return F.code()


def tr3787_q5_corrige():
    k = 0.75
    F = Fig(k)
    _net87(F, {"H": OR, "G": OR, "B": OR, "C": OR})
    P = LETTRES87
    F.seg(P["H"], P["G"], OR + ",line width=2.2pt")
    F.seg(P["B"], P["C"], OR + ",line width=2.2pt")
    legende(F, (1.5 * k, -0.45), r"$[HG]$ se colle sur $[BC]$", OR)
    co = coins_plies(NET87)
    TRX["3787_q5"] = {co[P["H"]], co[P["G"]]} == {co[P["B"]], co[P["C"]]}
    return F.code()


def tr3794_q3_corrige():
    k = 0.3
    F = Fig(k)
    rect(F, 0, 0, 18, 14, "otSky")
    for (x, y) in ((0, 0), (14, 0), (0, 10), (14, 10)):
        F.add(r"\fill[pattern=north east lines,pattern color=otRed!70] %s rectangle %s;" % (F.P((x, y)), F.P((x + 4, y + 4))))
        F.poly([(x, y), (x + 4, y), (x + 4, y + 4), (x, y + 4)], _R + ",line width=.8pt")
    F.texte((9, 7), r"fond $10 \times 6 = 60$", "center", "lab")
    F.texte((9, 2), r"$10 \times 4 = 40$", "center", "lab")
    F.texte((9, 12), r"$40$", "center", "lab")
    F.texte((2, 7), r"$24$", "center", "lab")
    F.texte((16, 7), r"$24$", "center", "lab")
    legende(F, (9 * k, -0.2), r"$18 \times 14 - 4 \times 16 = 252 - 64 = 188$ cm²", "otInk")
    TRX["3794_q3"] = (18 * 14 - 4 * 16, 60 + 2 * 40 + 2 * 24)
    return F.code()


def tr3794_q5_corrige():
    k = 0.75
    F = Fig(k)
    V, fa = pave(12 * 0.25, 3 * 0.25, 8 * 0.25)
    polyedre(F, V, fa)
    V2, fa2 = pave(10 * 0.25, 4 * 0.25, 6 * 0.25)
    polyedre(F, V2, fa2, (5.0, 0))
    legende(F, (2.2 * k, -0.25), r"$12 \times 8 \times 3 = 288$ cm³", VE)
    legende(F, (6.6 * k, -0.25), r"$10 \times 6 \times 4 = 240$ cm³", "otInk")
    TRX["3794_q5"] = (12 * 8 * 3, 10 * 6 * 4)
    return F.code()


def _cube27(F, m, coul):
    n = 3

    def nb(i, j, l):
        return sum(1 for v in (i, j, l) if v in (0, n - 1))

    for i in range(n):
        for j in range(n):
            for quad, ijl in (([(i, j, 0), (i + 1, j, 0), (i + 1, j + 1, 0), (i, j + 1, 0)], (i, j, 0)),
                              ([(i, n, j), (i + 1, n, j), (i + 1, n, j + 1), (i, n, j + 1)], (i, n - 1, j)),
                              ([(n, i, j), (n, i + 1, j), (n, i + 1, j + 1), (n, i, j + 1)], (n - 1, i, j))):
                F.fill([pr(p) for p in quad], coul if nb(*ijl) == m else "otSky")
    for t in range(n + 1):
        for P, Q in (((t, 0, 0), (t, n, 0)), ((0, t, 0), (n, t, 0)), ((t, n, 0), (t, n, n)), ((0, n, t), (n, n, t)),
                     ((n, t, 0), (n, t, n)), ((n, 0, t), (n, n, t))):
            F.seg(pr(P), pr(Q), "otNavy,line width=.7pt")
    cubes = [(i, j, l) for i in range(n) for j in range(n) for l in range(n)]
    return sum(1 for c in cubes if nb(*c) == m)


def tr3799_q2_corrige():
    F = Fig(0.75)
    nb = _cube27(F, 3, "otRed!50")
    legende(F, (1.6 * 0.75, -0.2), r"$3$ faces peintes : les $8$ coins", _R)
    TRX["3799_q2"] = nb
    return F.code()


def tr3799_q3_corrige():
    F = Fig(0.75)
    nb = _cube27(F, 2, "otOrange!55")
    legende(F, (1.6 * 0.75, -0.2), r"$2$ faces peintes : $1$ par arête, $12$ en tout", OR)
    TRX["3799_q3"] = nb
    return F.code()


def tr3799_q4_corrige():
    F = Fig(0.75)
    nb = _cube27(F, 1, "otGreen!45")
    legende(F, (1.6 * 0.75, -0.2), r"$1$ face peinte : $1$ par face, $6$ en tout", VE)
    TRX["3799_q4"] = nb
    return F.code()


def tr3800_q2_corrige():
    k = 0.12
    F = Fig(k)
    A = _net_aires(F, 20, 10, 15)
    legende(F, (35 * k, -15 * k - 0.15), r"$2 \times 200 + 2 \times 150 + 2 \times 300 = 1\,300$ cm²", "otInk")
    TRX["3800_q2"] = A
    return F.code()


def tr3800_q4_corrige():
    k = 0.1
    F = Fig(k)
    F.add(r"\fill[pattern=north east lines,pattern color=otOrange!80] %s rectangle %s;" % (F.P((0, -15)), F.P((70, 35))))
    F.poly([(0, -15), (70, -15), (70, 35), (0, 35)], "otOrange!90!black,line width=.9pt")
    xs = [0, 15, 35, 50]
    for x, w in zip(xs, [15, 20, 15, 20]):
        rect(F, x, 0, w, 10, "white")
    rect(F, 15, 10, 20, 15, "white")
    rect(F, 15, -15, 20, 15, "white")
    F.texte((52, 22), r"reste", "center", "txt", OR)
    legende(F, (35 * k, -15 * k - 0.15), r"$70 \times 50 - 1\,300 = 3\,500 - 1\,300 = 2\,200$ cm²", OR)
    TRX["3800_q4"] = 70 * 50 - 1300
    return F.code()


for _nom in ("tr3780_q2_corrige", "tr3780_q5_corrige", "tr3781_q3_corrige", "tr3781_q5_corrige", "tr3786_q1_corrige",
             "tr3786_q4_corrige", "tr3797_q1_corrige", "tr3797_q5_corrige", "tr3788_q1_corrige", "tr3788_q5_corrige",
             "tr3790_q3_corrige", "tr3790_q5_corrige", "tr3787_q2_corrige", "tr3787_q5_corrige", "tr3794_q3_corrige",
             "tr3794_q5_corrige", "tr3799_q2_corrige", "tr3799_q3_corrige", "tr3799_q4_corrige", "tr3800_q2_corrige",
             "tr3800_q4_corrige"):
    FIGURES[_nom] = globals()[_nom]()
