# -*- coding: utf-8 -*-
r"""Figures du quiz « Solides, disques et volumes » (5e, notion 277).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : perspective cavalière à 40° et coefficient 0,6, faces visibles
calculées, arêtes cachées en pointillés, empilements dessinés du fond vers l'avant, cylindres, patrons).
DONNEES garde les dimensions réelles que verif_quiz.py recalcule (faces, arêtes, sommets, cubes, vues,
périmètres, aires, volumes, conversions).
Énoncés et contexte : données en orange, sans vert et sans réponse ; corrigés : réponses en vert foncé,
erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : l'abri à hérissons de Rania, prisme droit couché de 50 cm de long ; face avant en « maison » :
rectangle de 72 cm sur 30 cm surmonté d'un triangle de même base et de hauteur 15 cm (pans du toit : 39 cm).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig277_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
f, Q, tikz, lerp, moy = _c.f, _c.Q, _c.tikz, _c.lerp, _c.moy
nd, txt, titre, milieu, pt, seg, poly2, fill2 = _c.nd, _c.txt, _c.titre, _c.milieu, _c.pt, _c.seg, _c.poly2, _c.fill2
cote2, angle_droit2, codage = _c.cote2, _c.angle_droit2, _c.codage
Vue, pave, prisme_vertical, prisme_couche = _c.Vue, _c.pave, _c.prisme_vertical, _c.prisme_couche
cylindre, cyl_donnees, haut_ellipse, RY = _c.cylindre, _c.cyl_donnees, _c.haut_ellipse, _c.RY
empilement, vue_colonnes, plan_cote, rect, carres, base_triangle = (_c.empilement, _c.vue_colonnes, _c.plan_cote,
                                                                    _c.rect, _c.carres, _c.base_triangle)
OR, VE, NV, BASE_E, BASE_V = _c.OR, _c.VE, _c.NV, _c.BASE_E, _c.BASE_V
ANGO = _c.ANGO
FIGURES = {}
DONNEES = {}


def suf(corr):
    return "corrige" if corr else "enonce"


def fin(nom, lignes, **donnees):
    FIGURES[nom] = tikz(lignes)
    DONNEES[nom] = donnees
    return FIGURES[nom]


def notes(x, y, *lignes, pas=0.44):
    """Lignes de texte ancrées en haut à gauche, de haut en bas."""
    return [txt((x, y - pas * i), t_, "north west", c_) for i, (t_, c_) in enumerate(lignes)]


# ================================================================ quiz 1
# a1 : prisme droit couché, bases en trapèze isocèle (avant et arrière)
A1 = {"base": [(0, 0), (3.0, 0), (2.3, 1.5), (0.7, 1.5)], "L": 3.4}


def a1(corr):
    v = Vue(1.0, (0, 0))
    pc = prisme_couche(A1["base"], A1["L"], v, av=["a0", "a1", "a2", "a3"], ar=["b0", "b1", "b2", "b3"])
    if corr:
        L = pc.dessin(remplis={("a0", "a1", "a2", "a3"): BASE_V})
        L.append(poly2([pc.p(k) for k in ("a0", "a1", "a2", "a3")], "vert"))
        L += [seg(pc.p("b0"), pc.p("b1"), "vertc"), seg(pc.p("b1"), pc.p("b2"), "vert"), seg(pc.p("b2"), pc.p("b3"), "vert"),
              seg(pc.p("b3"), pc.p("b0"), "vertc")]
        L += notes(-0.1, -0.25, (r"bases : les deux trapèzes,", VE), (r"à l'avant et à l'arrière", VE),
                   (r"le dessous est une face latérale", OR))
    else:
        L = pc.dessin()
        L.append(txt((1.5, -0.12), r"prisme droit couché", "north", "otMuted"))
    return fin("a1_" + suf(corr), L, n=4, faces=len(pc.F))


# a2 : prisme droit à base octogonale (8 côtés)
A2 = {"n": 8, "r": 1.15, "h": 1.9}
A2["base"] = [(A2["r"] * math.cos(math.radians(22.5 + 45 * i)), A2["r"] * math.sin(math.radians(22.5 + 45 * i)) + A2["r"])
              for i in range(8)]


def a2(corr):
    v = Vue(1.0, (1.3, 0))
    pr = prisme_vertical(A2["base"], A2["h"], v)
    haut = tuple(f"b{i}" for i in range(8))
    if corr:
        L = pr.dessin(remplis={haut: BASE_V})
        L.append(poly2([pr.p(k) for k in haut], "vert"))
        L += notes(-0.15, -0.2, (r"base à $8$ côtés :", VE), (r"$8 + 2 = 10$ faces", VE),
                   (r"$3 \times 8 = 24$ arêtes", VE), (r"$2 \times 8 = 16$ sommets", VE))
    else:
        L = pr.dessin(remplis={haut: BASE_E})
        L.append(txt((v(0, 1.15, 0)[0], -0.15), r"base : un octogone ($8$ côtés)", "north", OR))
    return fin("a2_" + suf(corr), L, n=8, faces=len(pr.F), aretes=len(pr.aretes), sommets=len(pr.V))


# a3 : empilement (colonne i vers la droite, rangée j vers l'arrière) : devant 2, 1, 1 ; fond 3, 3, 2
A3 = {(0, 0): 2, (1, 0): 1, (2, 0): 1, (0, 1): 3, (1, 1): 3, (2, 1): 2}


def a3(corr):
    u = 0.62
    v = Vue(u, (0, 0))
    L = empilement(v, A3)
    if corr:
        x0 = 3.0
        L += plan_cote(x0, 0.25, [[A3[(i, 1)] for i in range(3)], [A3[(i, 0)] for i in range(3)]], u, VE)
        L.append(txt((x0 + 1.5 * u, 0.13), r"vue de dessus", "north", "otMuted"))
        L += notes(-0.1, -0.55, (r"$3 + 3 + 2 + 2 + 1 + 1 = 12$ cubes", VE), (r"sans oublier les cubes cachés", VE))
    return fin("a3_" + suf(corr), L, piles=dict(A3))


# a4 : pavé droit 6 cm × 4 cm × 3 cm en perspective cavalière
A4 = {"L": 6, "l": 4, "h": 3}


def a4(corr):
    s = 0.55
    v = Vue(s, (0, 0))
    pv = pave(A4["L"], A4["l"], A4["h"], v)
    if corr:
        L = pv.dessin(remplis={("A", "B", "F", "E"): BASE_V})
        L.append(poly2([pv.p(k) for k in "ABFE"], "vert"))
        L += [seg(pv.p("E"), pv.p("H"), "rep"), seg(pv.p("F"), pv.p("G"), "rep"), seg(pv.p("B"), pv.p("C"), "rep")]
        L += notes(-0.1, -0.5, (r"face avant : vraie grandeur ($6$ cm sur $3$ cm)", VE),
                   (r"fuyantes parallèles, raccourcies", VE), (r"côtés : des parallélogrammes", OR))
    else:
        L = pv.dessin()
    L += [txt(lerp(pv.p("A"), pv.p("B"), 0.5), r"$6$ cm", "north", OR, ",yshift=-1pt"),
          nd(lerp(pv.p("A"), pv.p("E"), 0.5), r"$3$ cm", 180, 0.08, OR),
          milieu(pv.p("B"), pv.p("C"), r"$4$ cm", -1, 0.08, OR)]
    return fin("a4_" + suf(corr), L, dims=dict(A4))


# a5 : vue de dessus codée ; fond 1, 2, 3 ; devant 2, 1, 1
A5 = [[1, 2, 3], [2, 1, 1]]


def a5(corr):
    u = 0.62
    L = plan_cote(0, 0, A5, u)
    L += [txt((1.5 * u, -0.1), r"vue de dessus codée", "north", "otMuted"),
          txt((1.5 * u, 2 * u + 0.08), r"fond", "south", "otMuted"), nd((3 * u, 0.5 * u), r"devant", 0, 0.12, "otMuted")]
    face = [max(A5[0][i], A5[1][i]) for i in range(3)]
    droite = [max(A5[1]), max(A5[0])]
    if corr:
        x1 = 3.15
        L += vue_colonnes(x1, 0, face, u * 0.8, "otGreen!30", VE)
        L.append(txt((x1 + 1.5 * u * 0.8, -0.1), r"de face", "north", VE))
        x2 = x1 + 3.4 * u * 0.8
        L += vue_colonnes(x2, 0, droite, u * 0.8, "otGreen!30", VE)
        L.append(txt((x2 + u * 0.8, -0.1), r"de droite", "north", VE))
        L += notes(-0.1, -0.62, (r"total : $1 + 2 + 3 + 2 + 1 + 1 = 10$ cubes", VE),
                   (r"plus haute pile : $3$ cubes", VE))
    return fin("a5_" + suf(corr), L, grille=[list(r_) for r_ in A5], face=face, droite=droite)


# ================================================================ quiz 2
# b1 : cylindre de rayon 2,8 cm et de hauteur 13 cm ; patron : rectangle de 13 cm sur 2 × π × 2,8
B1 = {"r": 2.8, "h": 13}


def b1(corr):
    s = 0.15
    r, h = B1["r"] * s, B1["h"] * s
    if not corr:
        L = cyl_donnees(1.0, 0.3, r, h, lab_r=r"$2{,}8$ cm", lab_h=r"$13$ cm")
        return fin("b1_enonce", L, **B1)
    L = cyl_donnees(0.75, 0.3 + r, r, h, lab_r=r"$2{,}8$ cm", lab_h=r"$h = 13$ cm", corrige=True)
    x0, y0 = 2.0, 0.3 + r
    Lr = 2 * math.pi * r
    L += rect(x0, y0, Lr, h, "otGreen!22", "vert")
    for cy in (y0 + h + r, y0 - r):
        cx = x0 + Lr / 2
        L += [rf"\fill[{BASE_E}] {Q((cx, cy))} circle ({f(r)});", rf"\draw[solide] {Q((cx, cy))} circle ({f(r)});"]
    ya = y0 + h * 0.55
    L += [rf"\draw[cote] ({f(x0 + 0.06)},{f(ya)}) -- ({f(x0 + Lr - 0.06)},{f(ya)});",
          txt((x0 + Lr / 2, ya + 0.05), r"$\approx 17{,}6$ cm", "south", VE)]
    L += cote2((x0 + Lr, y0), (x0 + Lr, y0 + h), r"$13$ cm", -1, 0.2, VE)
    L += notes(x0, -0.3, (r"longueur du rectangle :", VE), (r"$2 \times \pi \times 2{,}8 \approx 17{,}6$ cm", VE))
    return fin("b1_corrige", L, **B1)


# b2 : assemblage de six carrés contenant un bloc de 2 × 2 (pas un patron de cube)
B2 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)]
B2_OK = [(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (2, 0)]


def bloc22(cases):
    s_ = set(cases)
    return any({(c, r), (c + 1, r), (c, r + 1), (c + 1, r + 1)} <= s_ for c, r in s_)


def b2(corr):
    u = 0.62
    if not corr:
        L = carres(B2, u, 0, 0)
        return fin("b2_enonce", L, cases=list(B2))
    coul = {0: "otOrange!35", 1: "otOrange!35", 2: "otOrange!35", 3: "otOrange!35"}
    L = carres(B2, u, 0, 0, coul)
    L += [txt((2 * u, -0.1), r"bloc de $2 \times 2$ :", "north", OR), txt((2 * u, -0.52), r"pas un patron", "north", OR)]
    x0 = 3.4
    L += carres(B2_OK, u * 0.8, x0, 0.0, fond="otGreen!25")
    L += [txt((x0 + 2 * u * 0.8, -0.1), r"un patron", "north", VE), txt((x0 + 2 * u * 0.8, -0.52), r"du cube", "north", VE)]
    return fin("b2_corrige", L, cases=list(B2), cases_ok=list(B2_OK))


# b3 : prisme droit debout ; base : triangle de côté 9 cm et de hauteur 5 cm ; hauteur du prisme 12 cm
TRI_B3 = [(0, 0), (9, 0), (3, 5)]
B3 = {"tri": TRI_B3, "c": 9, "ht": 5, "h": 12}


def b3(corr):
    s = 0.2
    v = Vue(s, (0, 0))
    pr = prisme_vertical(TRI_B3, B3["h"], v, bas=["a0", "a1", "a2"], haut=["b0", "b1", "b2"])
    if corr:
        L = pr.dessin(remplis={("b0", "b1", "b2"): BASE_V}, speciaux={("a0", "b0"): "rep"})
        L.append(poly2([pr.p(k) for k in ("b0", "b1", "b2")], "vert"))
        L.append(nd(lerp(pr.p("a0"), pr.p("b0"), 0.5), r"$h = 12$ cm", 180, 0.08, VE))
    else:
        L = pr.dessin()
        L += cote2(pr.p("a0"), pr.p("b0"), r"$12$ cm", 1, 0.22, OR)
    L += base_triangle((3.2, 0.9), TRI_B3, 0.26, r"$9$ cm", r"$5$ cm", fill=BASE_V if corr else "otSky",
                       trait="vert" if corr else "solide", legende="une base" if corr else "la base du prisme")
    if corr:
        L += notes(-0.2, -0.3, (r"$\mathcal{B} = \dfrac{9 \times 5}{2} = 22{,}5$ cm$^2$", VE))
        L += notes(-0.2, -1.05, (r"$V = 22{,}5 \times 12 = 270$ cm$^3$", VE))
    return fin("b3_" + suf(corr), L, **B3)


# b4 : citerne cylindrique de rayon 0,6 m et de hauteur 1,5 m
B4 = {"r": 0.6, "h": 1.5}


def b4(corr):
    s = 1.3
    r, h = B4["r"] * s, B4["h"] * s
    L = cyl_donnees(1.0, 0.3, r, h, lab_r=r"$0{,}6$ m", lab_h=(r"$h = 1{,}5$ m" if corr else r"$1{,}5$ m"), corrige=corr)
    if corr:
        L += notes(-0.6, -0.25, (r"$\mathcal{B} = \pi \times 0{,}6^2 = 0{,}36\pi$ m$^2$", VE),
                   (r"$V = 0{,}36\pi \times 1{,}5 = 0{,}54\pi$ m$^3$", VE),
                   (r"$V \approx 1{,}696$ m$^3 \approx 1\,696$ dm$^3$", VE),
                   (r"soit environ $1\,696$ L", VE))
    return fin("b4_" + suf(corr), L, **B4)


# b5 : boîte à chaussures 32 cm × 18 cm × 12,5 cm
B5 = {"L": 32, "l": 18, "h": 12.5}


def b5(corr):
    s = 0.12
    v = Vue(s, (0, 0))
    pv = pave(B5["L"], B5["l"], B5["h"], v)
    L = pv.dessin(remplis={("E", "F", "G", "H"): BASE_V}) if corr else pv.dessin()
    if corr:
        L.append(poly2([pv.p(k) for k in "EFGH"], "vert"))
    L += [txt(lerp(pv.p("A"), pv.p("B"), 0.5), r"$32$ cm", "north", OR, ",yshift=-1pt"),
          nd(lerp(pv.p("A"), pv.p("E"), 0.5), r"$12{,}5$ cm", 180, 0.08, OR),
          milieu(pv.p("B"), pv.p("C"), r"$18$ cm", -1, 0.08, OR)]
    if corr:
        L += notes(-0.6, -0.5, (r"$V = 32 \times 18 \times 12{,}5 = 7\,200$ cm$^3$", VE),
                   (r"$7\,200$ cm$^3 = 7{,}2$ dm$^3 = 7{,}2$ L", VE),
                   (r"$7{,}2$ L $= 720$ cL ; et non $72$ dm$^3$", VE))
    return fin("b5_" + suf(corr), L, **B5)


# ================================================================ épreuve : l'abri à hérissons
# toit peu pentu (pente 15/36) : ses arêtes ne s'alignent pas avec les fuyantes à 40° ; l'arête cachée du fond (décalée de 23 cm) reste loin de la hauteur du toit (à 36 cm)
MAISON = [(0, 0), (72, 0), (72, 30), (36, 45), (0, 30)]
X = {"base": MAISON, "L": 50, "l": 72, "mur": 30, "toit_h": 15, "pan": 39}
SX = 0.057


def abri(vue, remplis=None, speciaux=None):
    pc = prisme_couche(MAISON, X["L"], vue, av=["A", "B", "C", "D", "E"], ar=["F", "G", "H", "I", "J"])
    return pc, pc.dessin(remplis=remplis, speciaux=speciaux)


def donnees_abri(pc, coul=OR, longueur=True):
    L = [txt(lerp(pc.p("A"), pc.p("B"), 0.5), r"$72$ cm", "north", coul, ",yshift=-1pt"),
         nd(lerp(pc.p("A"), pc.p("E"), 0.5), r"$30$ cm", 180, 0.08, coul),
         milieu(pc.p("D"), pc.p("C"), r"$39$ cm", 1, 0.1, coul)]
    if longueur:
        L.append(milieu(pc.p("B"), pc.p("G"), r"$50$ cm", -1, 0.08, coul))
    return L


def hauteur_toit(pc, coul_txt=OR):
    E, C, D = pc.p("E"), pc.p("C"), pc.p("D")
    Hm = lerp(E, C, 0.5)
    return [seg(D, Hm, "hauteurT"), angle_droit2(Hm, (-1, 0), (0, 1), 0.11, ANGO),
            nd(lerp(D, Hm, 0.75), r"$15$ cm", 0, 0.06, coul_txt)]


def x_contexte():
    v = Vue(SX, (0, 0))
    pc, L = abri(v)
    L += donnees_abri(pc) + hauteur_toit(pc)
    return fin("x_contexte", L, **{k: X[k] for k in ("L", "l", "mur", "toit_h", "pan")})


def x1():
    v = Vue(SX, (0, 0))
    pc, L = abri(v, remplis={("A", "B", "C", "D", "E"): BASE_V})
    L.append(poly2([pc.p(k) for k in "ABCDE"], "vert"))
    L += notes(-0.1, -0.3, (r"base à $5$ côtés : $5 + 2 = 7$ faces", VE),
               (r"$2$ bases et $5$ faces latérales", VE))
    return fin("x1_corrige", L, n=5, faces=len(pc.F))


def x2():
    v = Vue(SX, (0, 0))
    pc, L = abri(v, remplis={("A", "B", "C", "D", "E"): BASE_V})
    L.append(poly2([pc.p(k) for k in "ABCDE"], "vert"))
    L += [seg(pc.p("F"), pc.p("G"), "vertc"), seg(pc.p("G"), pc.p("H"), "vert"), seg(pc.p("H"), pc.p("I"), "vert"),
          seg(pc.p("I"), pc.p("J"), "vert"), seg(pc.p("J"), pc.p("F"), "vertc")]
    L += notes(-0.1, -0.3, (r"bases : les deux « maisons »,", VE), (r"à l'avant et à l'arrière", VE),
               (r"dessous et toit : faces latérales", OR))
    return fin("x2_corrige", L)


def x3():
    v = Vue(SX, (0, 0))
    pc, L = abri(v, speciaux={("B", "G"): "rep"})
    L += donnees_abri(pc, longueur=False)
    L.append(milieu(pc.p("B"), pc.p("G"), r"$50$ cm", -1, 0.08, VE))
    L += [seg(pc.p("A"), pc.p("E"), "rep")]
    lg = math.dist(pc.p("B"), pc.p("G"))
    L += notes(-0.1, -0.45, (r"fuyante de $50$ cm : oblique et raccourcie ;", VE),
               (r"sur le dessin, aussi longue", VE), (r"que le mur de $30$ cm", VE))
    return fin("x3_corrige", L, fuyante=lg, mur=math.dist(pc.p("A"), pc.p("E")), avant=math.dist(pc.p("A"), pc.p("B")))


def x4():
    t = 0.027
    largeurs = [72, 30, 39, 39, 30]
    noms = ["dessous", "mur", "toit", "toit", "mur"]
    L = []
    xa = 0
    for w, n_ in zip(largeurs, noms):
        L += rect(xa * t, 0, w * t, X["L"] * t, "otGreen!18", "vert")
        L.append(txt(((xa + w / 2) * t, X["L"] * t / 2), r"$%d$" % w, "center", VE))
        L.append(txt(((xa + w / 2) * t, X["L"] * t + 0.05), n_, "south", "otMuted"))
        xa += w
    L += cote2((xa * t, 0), (xa * t, X["L"] * t), r"$50$ cm", -1, 0.2)
    L += [rf"\draw[cote] (0,-0.25) -- ({f(xa * t)},-0.25);",
          txt((xa * t / 2, -0.32), r"$72 + 30 + 39 + 39 + 30 = 210$ cm", "north", VE)]
    return fin("x4_corrige", L, largeurs=largeurs)


def x5():
    s = 0.046
    P = lambda q: (s * q[0], s * q[1])
    R = [P(q) for q in ((0, 0), (72, 0), (72, 30), (0, 30))]
    T = [P(q) for q in ((0, 30), (72, 30), (36, 45))]
    L = [fill2(R, "otGreen!22"), fill2(T, "otOrange!25"), poly2([P(q) for q in MAISON], "vert"), seg(R[3], R[2], "fin"),
         seg(P((36, 45)), P((36, 30)), "hauteurT"), angle_droit2(P((36, 30)), (-1, 0), (0, 1), 0.11, ANGO),
         txt(P((36, 15)), r"$72 \times 30$", "center", VE), txt(P((36, 0)), r"$72$ cm", "north", OR, ",yshift=-1pt"),
         nd(P((0, 15)), r"$30$ cm", 180, 0.08, OR), nd(P((36, 36.5)), r"$15$", 0, 0.06, OR)]
    L += notes(-0.1, -0.45, (r"rectangle : $72 \times 30 = 2\,160$ cm$^2$", VE))
    L += notes(-0.1, -0.92, (r"triangle : $\dfrac{72 \times 15}{2} = 540$ cm$^2$", VE))
    L += notes(-0.1, -1.67, (r"$\mathcal{B} = 2\,160 + 540 = 2\,700$ cm$^2$", VE))
    return fin("x5_corrige", L)


def x6():
    v = Vue(SX, (0, 0))
    pc, L = abri(v, remplis={("A", "B", "C", "D", "E"): BASE_V}, speciaux={("B", "G"): "rep"})
    L.append(poly2([pc.p(k) for k in "ABCDE"], "vert"))
    L.append(txt((pc.p("A")[0] + 0.85, pc.p("A")[1] + 1.6), r"$\mathcal{B}$", "center", VE))  # hors des arêtes cachées
    L.append(milieu(pc.p("B"), pc.p("G"), r"$h = 50$ cm", -1, 0.08, VE))
    L += notes(-0.1, -0.3, (r"$V = \mathcal{B} \times h = 2\,700 \times 50 = 135\,000$ cm$^3$", VE))
    return fin("x6_corrige", L)


def x7():
    L = []
    marches = [("m$^3$", r"$0{,}135$"), ("dm$^3$", r"$135$"), ("cm$^3$", r"$135\,000$")]
    w = 1.85
    for i, (u_, val) in enumerate(marches):
        x = i * w
        L += rect(x, 0, w - 0.25, 0.7, "otGreen!18" if i == 1 else "otSky", "vert" if i == 1 else "solide")
        L.append(txt((x + (w - 0.25) / 2, 0.35), val, "center", VE if i == 1 else "otInk"))
        L.append(txt((x + (w - 0.25) / 2, 0.75), u_, "south", "otMuted"))
    for i in range(2):
        x = i * w + w - 0.25
        L.append(rf"\draw[otMuted,line width=.6pt,{{Stealth[length=1.6mm]}}-] ({f(x + 0.03)},0.35) -- ({f(x + 0.22)},0.35);")
        L.append(txt((x + 0.125, -0.05), r"$\div 1\,000$", "north", "otMuted"))
    L += notes(0, -0.6, (r"$135\,000$ cm$^3 = 135$ dm$^3$", VE), (r"$1$ dm$^3 = 1$ L : l'abri contient $135$ L", VE))
    return fin("x7_corrige", L)


def x8():
    v = Vue(SX, (0, 0))
    pc, L = abri(v, remplis={("A", "B", "C", "D", "E"): "otGreen!18"})
    L += notes(-0.1, -0.3, (r"$135$ L $= 135$ dm$^3 = 0{,}135$ m$^3$", VE),
               (r"$6$ sacs : $120$ L, trop peu", OR), (r"$7$ sacs : $140$ L, assez", VE))
    return fin("x8_corrige", L)


for _corr in (False, True):
    a1(_corr)
    a2(_corr)
    a3(_corr)
    a4(_corr)
    a5(_corr)
    b1(_corr)
    b2(_corr)
    b3(_corr)
    b4(_corr)
    b5(_corr)
x_contexte()
x1()
x2()
x3()
x4()
x5()
x6()
x7()
x8()
