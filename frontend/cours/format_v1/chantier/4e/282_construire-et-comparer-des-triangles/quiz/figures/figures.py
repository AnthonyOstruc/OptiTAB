# -*- coding: utf-8 -*-
r"""Figures du quiz « Construire et comparer des triangles » (4e, notion 282).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes outils et conventions que le cours (../../figures/figures.py) : bleu marine = données, vert foncé =
construction et réponse (corrigés seulement), orange = angles donnés. Toutes les constructions sont calculées en
vraie grandeur puis réduites (facteur k) ; DONNEES garde les coordonnées réelles, relues par verif_quiz.py.
Figure du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
import math
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig282_cours", _dir / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
Fig, f, pol, direc, dist, lerp = _c.Fig, _c.f, _c.pol, _c.direc, _c.dist, _c.lerp
tri_ccc, tri_aca, pied, centre_circ, centre = _c.tri_ccc, _c.tri_aca, _c.pied, _c.centre_circ, _c.centre
deg, vert, legende = _c.deg, _c.vert, _c.legende
construction_ccc, construction_aca, cercle_circonscrit, inegalite = (_c.construction_ccc, _c.construction_aca,
                                                                     _c.cercle_circonscrit, _c.inegalite)
OR, VE, NA, RG = _c.OR, _c.VE, _c.NA, _c.RG

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt,text height=1.6ex,text depth=.3ex,font=\fontsize{9.5}{11}\selectfont},
  tabT/.style={otNavy,line width=.6pt},
  boite/.style={draw=otNavy,line width=.8pt,rounded corners=2pt,fill=otSky!60,minimum height=.62cm,inner sep=3pt},
}
"""

FIGURES = {}
DONNEES = {}   # coordonnées réelles et nombres dessinés, relus par verif_quiz.py


def notes(x, y, lignes, dy=.55):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def tableau(F, lignes, larg, h=.6, verts=(), x0=0.0, y0=0.0):
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            xa, xb, ya, yb = xs[j], xs[j + 1], y0 - h * i, y0 - h * (i + 1)
            st = "cel"
            if (i, j) in verts:
                F.add(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(xa), f(ya), f(xb), f(yb)))
                st = "cel,text=otGreenDark"
            elif i == 0:
                F.add(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(xa), f(ya), f(xb), f(yb)))
                st = "cel,text=otNavy"
            if t:
                F.add(r"\node[%s] at (%s,%s) {%s};" % (st, f((xa + xb) / 2), f((ya + yb) / 2), t))
    for i in range(len(lignes) + 1):
        F.add(r"\draw[tabT] (%s,%s) -- (%s,%s);" % (f(x0), f(y0 - h * i), f(xs[-1]), f(y0 - h * i)))
    for x in xs:
        F.add(r"\draw[tabT] (%s,%s) -- (%s,%s);" % (f(x), f(y0), f(x), f(y0 - h * len(lignes))))
    return xs[-1], y0 - h * len(lignes)


# ================================================================== épreuve : le jardin partagé (en m)
K, L, J = (0.0, 0.0), (12.0, 0.0), (6.0, 8.0)
M = (6.0, 0.0)
DONNEES["jkl"] = {"J": J, "K": K, "L": L, "M": M}
KJ = .4


def terrain(F, fond="otSky", ticks=True):
    F.fill([J, K, L], fond)
    F.poly([J, K, L])
    if ticks:
        F.tick(K, J, 2, t=.72)
        F.tick(L, J, 2, t=.72)


def noms_jkl(F, cj=NA):
    F.pt(K, "K", 200)
    F.pt(L, "L", 340)
    F.pt(J, "J", 90, coul=cj, tc="otInk")


F = Fig(KJ)
terrain(F)
F.lcote(K, J, "10 m", L, t=.4)
F.lcote(L, J, "10 m", K, t=.4)
F.lcote(K, L, "12 m", J)
noms_jkl(F)
FIGURES["x_contexte"] = F.code()

# x1 : le terrain existe (deux arcs de 10 m qui se coupent)
F = Fig(KJ)
F.fill([J, K, L], "otGreen!12")
F.compas_vers(K, J, 10)
F.compas_vers(L, J, 10)
F.seg(K, L, "geoTrait,line width=1.1pt")
F.seg(K, J, "rep")
F.seg(L, J, "rep")
F.lcote(K, L, "12 m", J)
F.lcote(K, J, vert("10 m"), L, t=.4)
F.lcote(L, J, vert("10 m"), K, t=.4)
F.pt(K, "K", 200)
F.pt(L, "L", 340)
F.pt(J, "J", 90, coul=VE, d=.26)
F.add(*notes(-.3, -.6, [(r"plus grande longueur : $KL = 12$ m", "noteN"),
                        (r"$12 < 10 + 10 = 20$ : le terrain existe", "noteV")]))
FIGURES["x1_corrige"] = F.code()

# x2 : angles à la base égaux
F = Fig(KJ)
terrain(F)
F.angle(K, L, J, .5, coul=VE, plein=True)
F.angle(L, J, K, .5, coul=VE, plein=True)
noms_jkl(F)
F.add(*notes(-.3, -.55, [(r"$JK = JL$ : $JKL$ est isocèle en $J$", "noteN"),
                         (r"angles à la base : $\widehat{JKL} = \widehat{JLK}$", "noteV")]))
FIGURES["x2_corrige"] = F.code()

# x3 : angle au sommet
F = Fig(KJ)
terrain(F)
F.angle(K, L, J, .5, deg(53), coul=OR)
F.angle(L, J, K, .5, deg(53), coul=OR)
F.angle(J, K, L, .5, vert(deg(74)), coul=VE)
noms_jkl(F)
F.add(*notes(-.3, -.55, [(r"$\widehat{KJL} = 180° - 53° - 53° = 74°$", "noteV")]))
FIGURES["x3_corrige"] = F.code()

# x4 : le plan à l'échelle 1 cm pour 2 m (6 cm, 5 cm, 5 cm), en vraie grandeur réduite
F, (Kp, Lp, Jp) = construction_ccc(6, 5, 5, .85, noms="KLJ", txt=("6 cm", "5 cm", "5 cm"))
DONNEES["plan"] = {"K": Kp, "L": Lp, "J": Jp}
F.add(*notes(-.3, -.75, [(r"$12$ m $\to 6$ cm ; $10$ m $\to 5$ cm", "noteN"),
                         (r"$J$ : à $5$ cm de $K$ et à $5$ cm de $L$", "noteV")]))
FIGURES["x4_corrige"] = F.code()

# x5 : hauteur [JM] et aire
F = Fig(KJ)
terrain(F, ticks=False)
F.seg(J, M, "rep")
F.droit(M, L, J, .2, VE)
F.tick(K, M, 1)
F.tick(M, L, 1)
F.cote(L, K, "12 m", .8)
F.lcote(J, M, vert("8 m"), L, t=.45, d=.12)
F.pt(K, "K", 180)
F.pt(L, "L", 0)
F.pt(J, "J", 90)
F.pt(M, "M", 225, coul=VE, tc="otInk", d=.16)
F.add(*notes(-.3, -1.35, [(r"$\mathcal{A} = \dfrac{12 \times 8}{2} = 48$ m²", "noteV")]))
FIGURES["x5_corrige"] = F.code()

# x6 : PQR égal à JKL (trois côtés égaux deux à deux), J ↔ R
P_, Q_, R_ = (15.5, 0.0), (27.5, 0.0), (21.5, 8.0)
DONNEES["pqr"] = {"P": P_, "Q": Q_, "R": R_}
F = Fig(.23)
for (a, b, c) in ((J, K, L), (R_, P_, Q_)):
    F.fill([a, b, c], "otGreen!12" if a == R_ else "otSky")
    F.poly([a, b, c])
    F.tick(b, a, 2)
    F.tick(c, a, 2)
    F.tick(b, c, 1)
    F.angle(a, b, c, .3, coul=VE)
F.pts({"K": K, "L": L, "J": J}, {"K": 200, "L": 300, "J": 90})
F.pts({"P": P_, "Q": Q_}, {"P": 240, "Q": 340})
F.pt(R_, "R", 90, coul=VE, tc="otGreenDark")
F.add(*notes(-.3, -.5, [(r"$10$ m, $10$ m, $12$ m dans les deux : égaux", "noteV"),
                        (r"$J \to R$ : entre les deux côtés de $10$ m", "noteV"),
                        (r"$\widehat{PRQ} = \widehat{KJL} \approx 74°$ ; aire $48$ m²", "noteN")]))
FIGURES["x6_corrige"] = F.code()

# x7 : l'affiche, triangle semblable (coefficient 15/12 = 1,25)
F = Fig(.2)
Ka, La, Ja = (17.0, 0.0), (32.0, 0.0), (24.5, 10.0)
DONNEES["affiche"] = {"K'": Ka, "L'": La, "J'": Ja}
for (a, b, c), fond in (((J, K, L), "otSky"), ((Ja, Ka, La), "otGreen!12")):
    F.fill([a, b, c], fond)
    F.poly([a, b, c])
    F.angle(b, c, a, .3, coul=OR)
    F.angle(c, a, b, .3, coul=OR)
    F.angle(a, b, c, .3, n=2, coul=NA)
F.lcote(K, L, "12 m", J)
F.lcote(K, J, "10 m", L, t=.45)
F.lcote(Ka, La, "15 cm", Ja)
F.lcote(Ka, Ja, vert("12,5 cm"), La, t=.45)
F.pts({"K": K, "L": L, "J": J}, {"K": 200, "L": 300, "J": 90})
F.pts({"K'": Ka, "L'": La}, {"K'": 240, "L'": 340})
F.pt(Ja, "J'", 90, coul=VE, tc="otInk")
F.add(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] %s to[bend left=25] %s;" % (F.P((9.0, 9.4)), F.P((18.0, 9.4))))
F.texte((13.5, 10.8), r"$\times\,1{,}25$", "south", "lab", "otMuted")
F.add(*notes(-.3, -.6, [(r"coefficient : $\dfrac{15}{12} = 1{,}25$", "noteN"),
                        (r"$J'K' = 10 \times 1{,}25 = 12{,}5$ cm", "noteV")], dy=.75))
FIGURES["x7_corrige"] = F.code()

# x8 : J sur la médiatrice de [KL]
F = Fig(KJ)
terrain(F)
F.seg((6.0, -1.6), (6.0, 10.2), "rep")
F.droit(M, L, J, .2, VE)
F.tick(K, M, 1, t=.5)
F.tick(M, L, 1, t=.5)
F.pt(K, "K", 180)
F.pt(L, "L", 0)
F.pt(J, "J", 0, coul=VE, tc="otInk", d=.18)
F.nom((6.0, 10.2), r"\text{médiatrice de } [KL]", 0, .12, VE)
F.add(*notes(-.3, -.9, [(r"On sait que $JK = JL$.", "noteN"),
                        (r"Or : équidistant de $K$ et $L$ $\Rightarrow$ sur la médiatrice.", "noteV"),
                        (r"Donc $J$ est sur la médiatrice de $[KL]$.", "noteN")]))
FIGURES["x8_corrige"] = F.code()

# ================================================================== quiz 1 : existence et angles
# a1 : test de la plus grande longueur
DONNEES["triplets"] = [(5, 7, 10), (3, 5, 9), (2, 4, 6), (4, 6, 11)]
F = Fig(1.0)
tableau(F, [["longueurs (cm)", "test", "bilan"],
            [r"$5$ ; $7$ ; $10$", r"$10 < 5 + 7 = 12$", "triangle"],
            [r"$3$ ; $5$ ; $9$", r"$9 > 3 + 5 = 8$", "impossible"],
            [r"$2$ ; $4$ ; $6$", r"$6 = 2 + 4$", "aplati"],
            [r"$4$ ; $6$ ; $11$", r"$11 > 4 + 6 = 10$", "impossible"]],
        [2.4, 2.5, 1.9], verts=((1, 0), (1, 1), (1, 2)))
F.add(*notes(0, -3.2, [(r"on teste la plus grande longueur", "noteN")]))
FIGURES["a1_corrige"] = F.code()

# a2 : deux angles obtus, les côtés s'écartent
A2, B2 = (0.0, 0.0), (3.0, 0.0)
U2, V2 = pol(A2, 1.7, 100), pol(B2, 1.7, 80)
F = Fig(1.0)
F.seg(A2, B2, "geoTrait,line width=1.1pt")
F.seg(A2, U2, "rayon")
F.seg(B2, V2, "rayon")
F.angle(A2, B2, U2, .42, deg(100), coul=OR)
F.angle(B2, V2, A2, .42, deg(100), coul=OR)
F.pt(A2, "A", 200)
F.pt(B2, "B", 340)
F.add(*notes(-.6, -.55, [(r"les deux côtés s'écartent : pas de sommet", "noteO"),
                         (r"$100° + 100° = 200° > 180°$ : impossible", "noteV")]))
FIGURES["a2_corrige"] = F.code()


# a3 : les quatre triangles particuliers
def isocele_sommet(F, base, apex, ox, oy, txt_base, txt_apex):
    h = base / 2 / math.tan(math.radians(apex / 2))
    B, C, A = (ox, oy), (ox + base, oy), (ox + base / 2, oy + h)
    F.fill([A, B, C])
    F.poly([A, B, C])
    F.tick(B, A, 1)
    F.tick(C, A, 1)
    F.angle(A, B, C, .4, txt_apex, coul=OR, lr=1.35)
    F.angle(B, C, A, .38, txt_base, coul=VE)
    return A, B, C


F = Fig(1.0)
A, B, C = isocele_sommet(F, 1.6, 36, 0.0, 0.0, vert(deg(72)), deg(36))
F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 340})
legende(F, (.8, -.4), "isocèle en $A$")
# rectangle en A, B = 28°
A3, B3 = (3.4, 0.0), (6.0, 0.0)
C3 = (3.4, 2.6 * math.tan(math.radians(28)))
F.fill([A3, B3, C3])
F.poly([A3, B3, C3])
F.droit(A3, B3, C3)
F.angle(B3, C3, A3, .5, deg(28), coul=OR)
F.angle(C3, A3, B3, .36, vert(deg(62)), coul=VE)
F.pts({"A": A3, "B": B3, "C": C3}, {"A": 225, "B": 340, "C": 90})
legende(F, (4.7, -.4), "rectangle en $A$")
# équilatéral
dy = -3.6
A4, B4, C4 = (1.0, dy + 1.9 * math.sqrt(3) / 2), (.05, dy), (1.95, dy)
F.fill([A4, B4, C4])
F.poly([A4, B4, C4])
for p, q in ((A4, B4), (B4, C4), (C4, A4)):
    F.tick(p, q, 1)
F.angle(A4, B4, C4, .38, vert(deg(60)), coul=VE, lr=.78)
F.pts({"A": A4, "B": B4, "C": C4}, {"A": 90, "B": 200, "C": 340})
legende(F, (1.0, dy - .4), "équilatéral")
# rectangle isocèle en A
A5, B5, C5 = (3.6, dy), (5.5, dy), (3.6, dy + 1.9)
F.fill([A5, B5, C5])
F.poly([A5, B5, C5])
F.droit(A5, B5, C5)
F.tick(A5, B5, 1)
F.tick(A5, C5, 1)
F.angle(B5, C5, A5, .45, vert(deg(45)), coul=VE, lr=1.0)
F.pts({"A": A5, "B": B5, "C": C5}, {"A": 225, "B": 340, "C": 90})
legende(F, (4.55, dy - .4), "rectangle isocèle en $A$")
FIGURES["a3_corrige"] = F.code()

# a4 : XYZ isocèle en Y, angle au sommet 34°
F = Fig(1.0)
_h4 = 1.0 / math.tan(math.radians(17))
X4, Z4, Y4 = (0.0, 0.0), (2.0, 0.0), (1.0, _h4)
DONNEES["xyz"] = {"X": X4, "Y": Y4, "Z": Z4}
F.fill([X4, Y4, Z4])
F.poly([X4, Y4, Z4])
F.tick(X4, Y4, 1)
F.tick(Z4, Y4, 1)
F.angle(Y4, X4, Z4, .55, deg(34), coul=OR, lr=1.15)
F.angle(X4, Z4, Y4, .45, vert(deg(73)), coul=VE)
F.angle(Z4, Y4, X4, .45, vert(deg(73)), coul=VE)
F.pts({"X": X4, "Y": Y4, "Z": Z4}, {"X": 200, "Y": 90, "Z": 340})
F.add(*notes(2.8, 3.2, [(r"$180° - 34° = 146°$", "noteN"),
                        (r"$146° \div 2 = 73°$", "noteV"),
                        (r"angles à la base", "noteV"),
                        (r"égaux : $73°$ chacun", "noteV")]))
FIGURES["a4_corrige"] = F.code()

# a5 : 6, 8, 14 (aplati) et 3, 4, 9 (impossible)
F = inegalite([(14, 6, 8, r"$6 + 8 = 14$", "triangle aplati", "plat"),
               (9, 3, 4, r"$3 + 4 < 9$", "aucun triangle", "non")], .27, haut_ligne=6.6)
F.add(*notes(-.3, -2.75, [(r"$90° + 60° + 40° = 190° \neq 180°$", "noteO"),
                          (r"deux angles de $50°$ : isocèle", "noteV"),
                          (r"rectangle : angles aigus, $90°$ à eux deux", "noteV")]))
FIGURES["a5_corrige"] = F.code()

# ================================================================== quiz 2 : constructions, médiatrices, hauteurs
# b1 : règle graduée puis compas (5,5 cm ; 4,5 cm ; 3 cm)
F, (A, B, C) = construction_ccc(5.5, 4.5, 3, .9, txt=("5,5 cm", "4,5 cm", "3 cm"))
DONNEES["b1"] = {"A": A, "B": B, "C": C}
F.add(*notes(-.3, -.75, [(r"règle graduée : le côté $[AB]$", "noteN"),
                         (r"compas : deux arcs, $C$ à leur intersection", "noteV")]))
FIGURES["b1_corrige"] = F.code()

# b2 : triangle obtus, centre du cercle circonscrit à l'extérieur
A, B, C = (0.0, 0.0), (5.0, 0.0), (1.3, 1.0)
DONNEES["b2"] = {"A": A, "B": B, "C": C, "O": centre_circ(A, B, C)}
F, O, R = cercle_circonscrit(A, B, C, .75, ret=True)
F.add(*notes(-.5, (O[1] - R) * .75 - .95, [(r"angle obtus en $C$ :", "noteN"),
                                           (r"$O$ est hors du triangle", "noteV")]))
FIGURES["b2_corrige"] = F.code()

# b3 : LMN obtus en M, hauteur extérieure
Lb, Mb, Nb = (0.0, 0.0), (9.0, 0.0), (11.0, 6.0)
Hb = (11.0, 0.0)
DONNEES["lmn"] = {"L": Lb, "M": Mb, "N": Nb, "H": Hb}
F = Fig(.5)
F.fill([Lb, Mb, Nb])
F.seg(Mb, (11.6, 0.0), "pointille")
F.seg(Nb, Hb, "rep")
F.droit(Hb, Mb, Nb, .2, VE)
F.poly([Lb, Mb, Nb])
F.lcote(Lb, Mb, "9 cm", Nb)
F.lcote(Hb, Nb, vert("6 cm"), Mb, t=.5)
F.pts({"L": Lb, "M": Mb, "N": Nb}, {"L": 200, "M": 270, "N": 90})
F.pt(Hb, "H", 270, coul=VE, tc="otInk", d=.16)
F.add(*notes(-.3, -.8, [(r"$\mathcal{A} = \dfrac{9 \times 6}{2} = 27$ cm²", "noteV")]))
FIGURES["b3_corrige"] = F.code()

# b4 : UVW, un côté et deux angles
F, (W, U, Vb) = construction_aca(7, 48, 62, .75, noms="WUV", txt="7 cm", angle_sommet=70)
DONNEES["uvw"] = {"U": U, "V": Vb, "W": W}
F.add(*notes(-.3, -.6, [(r"$48° + 62° = 110° < 180°$", "noteN"),
                        (r"$\widehat{UWV} = 180° - 110° = 70°$", "noteV")]))
FIGURES["b4_corrige"] = F.code()

# b5 : hauteur issue de A (par A) et médiatrice de [BC] (par le milieu)
A, B, C = (1.7, 2.6), (0.0, 0.0), (4.6, 0.0)
Hh, Im = pied(A, B, C), (2.3, 0.0)
DONNEES["b5"] = {"A": A, "B": B, "C": C, "H": Hh, "I": Im}
F = Fig(1.0)
F.fill([A, B, C])
F.seg((2.3, -.55), (2.3, 3.1), "rayon")
F.seg(A, Hh, "rep")
F.droit(Hh, C, A, .2, VE)
F.droit(Im, C, (2.3, 1.0), .2, OR)
F.poly([A, B, C])
F.tick(B, Im, 1)
F.tick(Im, C, 1)
F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 340})
F.pt(Hh, "H", 250, coul=VE, tc="otInk", d=.16)
F.pt(Im, "I", 300, coul=OR, tc="otInk", d=.22)
F.add(*notes(-.3, -.8, [(r"hauteur $[AH]$ : passe par $A$, $\perp (BC)$", "noteV"),
                        (r"médiatrice : passe par le milieu $I$", "noteO"),
                        (r"$H \neq I$ car $AB \neq AC$", "noteN")]))
FIGURES["b5_corrige"] = F.code()

# ================================================================== quiz 3 : égaux, semblables, démonstration
# c1 : EFH et STU égaux (image par une isométrie)
T1 = [(0.0, 0.0), (2.6, 0.0), (1.9, 1.5)]          # E, F, H
T2 = [(6.4, 1.5), (3.8, 1.5), (4.5, 0.0)]           # S, T, U : retourné (symétrie de centre (3,2 ; 0,75))
DONNEES["c1"] = {"EFH": T1, "STU": T2}
F = Fig(1.0)
for t, fond in ((T1, "otSky"), (T2, "otSky")):
    F.fill(t, fond)
    F.poly(t)
    F.tick(t[0], t[1], 1)
    F.tick(t[0], t[2], 3)
    F.seg(t[1], t[2], "rep")
    F.tick(t[1], t[2], 2, VE)
F.pts({"E": T1[0], "F": T1[1], "H": T1[2]}, {"E": 200, "F": 340, "H": 90})
F.pts({"S": T2[0], "T": T2[1], "U": T2[2]}, {"S": 20, "T": 160, "U": 270})
F.add(*notes(-.3, -.6, [(r"$E \to S$, $F \to T$, $H \to U$", "noteN"),
                        (r"$[FH] \to [TU]$ : $FH = TU$", "noteV")]))
FIGURES["c1_corrige"] = F.code()

# c2 : triangles semblables, côtés × 2
F = Fig(.5)
_, _, A = tri_ccc(3.5, 2.0, 2.5)                    # AB = 3,5 ; AC = 2 ; BC = 2,5
B, C = (0.0, 0.0), (3.5, 0.0)
_, _, D = tri_ccc(7.0, 4.0, 5.0, (5.0, 0.0))
E, Fp = (5.0, 0.0), (12.0, 0.0)
DONNEES["c2"] = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": Fp}
for (s, p, q), fond in (((A, B, C), "otSky"), ((D, E, Fp), "otGreen!12")):
    F.fill([s, p, q], fond)
    F.poly([s, p, q])
for (s, p, q) in ((A, B, C), (D, E, Fp)):
    F.angle(p, q, s, .3, coul=OR)
    F.angle(q, s, p, .3, n=2, coul=NA)
    F.angle(s, p, q, .3, n=3, coul=VE)
F.lcote(B, C, "3,5", A)
F.lcote(B, A, "2", C)
F.lcote(C, A, "2,5", B)
F.lcote(E, Fp, "7", D)
F.lcote(E, D, "4", Fp)
F.lcote(Fp, D, "5", E)
F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 300})
F.pts({"D": D, "E": E, "F": Fp}, {"D": 90, "E": 240, "F": 340})
F.add(*notes(-.3, -.6, [(r"mêmes angles : côtés proportionnels", "noteV"),
                        (r"$\dfrac{4}{2} = \dfrac{5}{2{,}5} = \dfrac{7}{3{,}5} = 2$", "noteV")], dy=.6))
FIGURES["c2_corrige"] = F.code()


# c3 : quatre séries de données, quatre conclusions
def tri_code(F, ox, oy, codes, titre, coul_titre="otGreenDark"):
    G, H, I = (ox, oy), (ox + 2.3, oy), (ox + .7, oy + 1.4)
    F.fill([G, H, I])
    F.poly([G, H, I])
    for c in codes:
        if c[0] == "c":
            F.tick(*c[1], n=c[2])
        else:
            F.angle(*c[1], .32, n=c[2], coul=c[3])
    F.add(r"\node[txt,text=%s,anchor=north,align=center] at (%s,%s) {%s};" % (coul_titre, f(ox + 1.15), f(oy - .25), titre))
    return G, H, I


F = Fig(1.0)
G, H, I = (0, 0), (2.3, 0), (.7, 1.4)


def T(ox, oy):
    return (ox, oy), (ox + 2.3, oy), (ox + .7, oy + 1.4)


g, h, i = T(0, 0)
tri_code(F, 0, 0, [("c", (g, h), 1), ("c", (h, i), 2), ("c", (g, i), 3)], r"égaux :\\3 côtés")
g, h, i = T(3.6, 0)
tri_code(F, 3.6, 0, [("c", (g, h), 1), ("c", (g, i), 2), ("a", (g, h, i), 1, OR)], r"égaux : 2 côtés,\\angle compris")
g, h, i = T(0, -2.9)
tri_code(F, 0, -2.9, [("c", (h, i), 2), ("a", (h, i, g), 1, OR), ("a", (i, g, h), 2, NA)], r"égaux : 1 côté,\\2 angles adjacents")
g, h, i = T(3.6, -2.9)
tri_code(F, 3.6, -2.9, [("a", (g, h, i), 1, OR), ("a", (h, i, g), 2, NA), ("a", (i, g, h), 3, VE)],
         r"3 angles égaux :\\semblables", "otOrange!85!black")
FIGURES["c3_corrige"] = F.code()

# c4 : tableau de proportionnalité, coefficient 2,5
F = Fig(1.0)
xr, yb = tableau(F, [["côtés (cm)", r"$6$", r"$8$", r"$9$"],
                     ["semblable", r"$15$", r"$20$", r"$22{,}5$"]],
                 [2.0, 1.1, 1.1, 1.1], h=.62, verts=((1, 2),))
F.add(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (%s,-.31) to[bend left=55] (%s,-.93);" % (f(xr + .08), f(xr + .08)))
F.texte((xr + .5, -.62), r"$\times\,2{,}5$", "west", "lab", "otMuted", reel=False)
F.add(*notes(-.1, -1.55, [(r"$\dfrac{22{,}5}{9} = 2{,}5$", "noteN"),
                          (r"$8 \times 2{,}5 = 20$ cm", "noteV")], dy=1.05))
FIGURES["c4_corrige"] = F.code()

# c5 : les trois temps d'une démonstration
F = Fig(1.0)
lignes = [("On sait que", r"$MA = MB$ (donnée)", "otInk"),
          ("Or", r"équidistant de $A$ et de $B$ $\Rightarrow$ sur la médiatrice de $[AB]$", "otGreenDark"),
          ("Donc", r"$M$ est sur la médiatrice de $[AB]$", "otInk")]
for k, (mot, txt, coul) in enumerate(lignes):
    y = -k * 1.1
    F.add(r"\node[boite,text width=1.95cm,align=center,font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy] at (1.1,%s) {%s};" % (f(y), mot))
    F.add(r"\node[anchor=west,text=%s,text width=4.5cm,align=left,font=\fontsize{9.5}{11.5}\selectfont] at (2.35,%s) {\raggedright %s};"
          % (coul, f(y), txt))
    if k < 2:
        F.add(r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (1.1,%s) -- (1.1,%s);" % (f(y - .33), f(y - .77)))
F.add(*notes(-.1, -2.85, [(r"une mesure sur la figure ne prouve rien", "noteO")]))
FIGURES["c5_corrige"] = F.code()
