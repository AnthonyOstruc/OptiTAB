# -*- coding: utf-8 -*-
r"""Figures du quiz « Théorème de Thalès (triangles emboîtés) » (4e, notion 286).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes outils et conventions que le cours (../../figures/figures.py) : figure et données en bleu marine, petite
flèche identique = droites parallèles, petit triangle teinté en vert et longueurs trouvées en vert (corrigés
seulement), pièges en orange. Configurations tracées à l'échelle ; DONNEES garde les rapports et longueurs
réels, relus par verif_quiz.py. Figures d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
import math
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig286_cours", _dir / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
f, P, lerp, pt, lab, lseg, coord, figure = _c.f, _c.P, _c.lerp, _c.pt, _c.lab, _c.lseg, _c.coord, _c.figure
cote, chevron, angle_droit, tri, emb = _c.cote, _c.chevron, _c.angle_droit, _c.tri, _c.emb
V, PA, PB, PC = _c.V, _c.PA, _c.PB, _c.PC
CONTROLES = _c.CONTROLES

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
}
"""

FIGURES = {}
DONNEES = {}   # rapports et longueurs réels, relus par verif_quiz.py
SANS = ["", "", "", "", ""]   # configuration sans noms de points


def notes(x, y, lignes, dy=.55):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def notes_v(x, y, lignes):
    """Notes de hauteurs variables : (texte, style, hauteur de la ligne)."""
    s, yy = [], y
    for t, st, h in lignes:
        s += [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(yy), t)]
        yy -= h
    return s


def legende(x, y, txt, coul="otNavy"):
    return [r"\node[lab,text=%s,anchor=north] at %s {%s};" % (coul, P((x, y)), txt)]


# ================================================================== épreuve : la grand-voile (en m)
SB_, BC_, UV = 8, 3, .5
S_, B_, C_ = (0, SB_ * UV), (0, 0), (BC_ * UV, 0)
DONNEES["voile"] = {"SB": SB_, "BC": BC_, "U": UV}


def latte(sm):
    """Extrémités de la latte horizontale fixée à sm mètres du sommet S."""
    y = (SB_ - sm) * UV
    return (0, y), (BC_ * UV * sm / SB_, y)


def voile(teinte=None, bc_coul=None, bc_txt="3 m", cote_sb=None):
    s = [r"\fill[otMuted!25] (-.55,-.55) -- (2.15,-.55) -- (1.8,-1.05) -- (-.25,-1.05) -- cycle;",
         r"\draw[otMuted,line width=.7pt] (-.55,-.55) -- (2.15,-.55) -- (1.8,-1.05) -- (-.25,-1.05) -- cycle;",
         r"\draw[otMuted!80,line width=3pt] (0,-.55) -- (0,%s);" % f(S_[1] + .3)]
    s += coord(S=S_, B=B_, C=C_)
    s += [r"\fill[otSky] (S) -- (B) -- (C) -- cycle;"]
    if teinte is not None:
        M, N = latte(teinte)
        s += [r"\fill[otGreen!18] (S) -- %s -- %s -- cycle;" % (P(M), P(N))]
    s += [r"\draw[geoTrait] (S) -- (B) -- (C) -- cycle;",
          r"\draw[%s,line width=1.8pt] (B) -- (C);" % (bc_coul or "otNavy")]
    s += angle_droit(B_, S_, C_, .2)
    if bc_txt:
        s += lseg(B_, C_, bc_txt, 1, t=.62, d=.1)
    s += pt(S_, "S", 25, d=.16) + pt(B_, "B", 315, d=.2) + pt(C_, "C", 0, d=.17)
    if cote_sb:
        s += cote("B", "S", "8 m", cote_sb)
    return s


def trace_latte(sm, noms, coul="otNavy", lw="1.3pt", chev=False):
    M, N = latte(sm)
    s = [r"\draw[%s,line width=%s] %s -- %s;" % (coul, lw, P(M), P(N))]
    if chev:
        s += chevron(M, N, .5, coul if coul != "otNavy" else "otNavy") + chevron(B_, C_, .5)
    s += pt(M, noms[0], 180, d=.2) + pt(N, noms[1], 0, d=.17)
    return s


def mat(sm_haut, sm_bas, txt, coul):
    """Morceau du mât entre les points à sm_haut et sm_bas mètres du sommet : trait de couleur, longueur à gauche."""
    h, b = latte(sm_haut)[0], latte(sm_bas)[0]
    return [r"\draw[%s,line width=3pt] %s -- %s;" % (coul, P(h), P(b)),
            r"\node[lab,text=%s,anchor=east] at %s {%s};" % (coul, P((-.17, (h[1] + b[1]) / 2)), txt)] + pt(h, "", 0) + pt(b, "", 0)


FIGURES["x_contexte"] = figure(voile(cote_sb=.75) + trace_latte(2, "MN"))
FIGURES["x1_corrige"] = figure(
    voile() + trace_latte(2, "MN") + angle_droit(latte(2)[0], S_, latte(2)[1], .17, "otGreenDark")
    + angle_droit(B_, S_, C_, .2, "otGreenDark")
    + notes(2.1, 4.1, [(r"$(MN) \perp (SB)$", "noteN"), (r"$(BC) \perp (SB)$", "noteN"),
                       (r"donc $(MN) \parallel (BC)$", "noteV"), (r"$M \in [SB]$, $N \in [SC]$", "noteN")]))
FIGURES["x2_corrige"] = figure(
    voile(teinte=2, bc_coul=PC) + trace_latte(2, "MN", PC, "1.8pt")
    + notes_v(2.1, 4.1, [(r"petit triangle $SMN$ en haut", "noteN", .55), (r"grand triangle $SBC$ en bas", "noteN", .65),
                         (r"$\dfrac{SM}{SB} = \dfrac{SN}{SC} = \dfrac{MN}{BC}$", "noteV", 1.0),
                         (r"\textcolor{otViolet}{$[MN] \parallel [BC]$}", "noteN", .5)]))
FIGURES["x3_corrige"] = figure(
    voile(teinte=2, cote_sb=1.0) + mat(0, 2, "2 m", PA) + trace_latte(2, "MN", "otGreenDark", "1.8pt")
    + notes_v(2.1, 4.1, [(r"$\dfrac{SM}{SB} = \dfrac{MN}{BC}$", "noteN", 1.0), (r"$\dfrac{2}{8} = \dfrac{MN}{3}$", "noteN", 1.0),
                         (r"$MN = \dfrac{3 \times 2}{8} = 0{,}75$ m", "noteV", 1.0)]))
DONNEES["x3"] = {"SM": 2, "MN": BC_ * 2 / SB_}

FIGURES["x4_corrige"] = figure(
    voile(teinte=6.4, cote_sb=1.05) + mat(6.4, 8, "1,6 m", PA) + trace_latte(6.4, "KL", "otGreenDark", "1.8pt")
    + notes_v(2.1, 4.1, [(r"$SK = 8 - 1{,}6 = 6{,}4$ m", "noteN", .65), (r"$\dfrac{6{,}4}{8} = \dfrac{KL}{3}$", "noteN", 1.0),
                         (r"$KL = \dfrac{3 \times 6{,}4}{8} = 2{,}4$ m", "noteV", 1.0)]))
DONNEES["x4"] = {"KB": 1.6, "SK": 6.4, "KL": BC_ * 6.4 / SB_}

FIGURES["x5_corrige"] = figure(
    voile(teinte=2, cote_sb=1.0) + mat(0, 2, "2 m", PA) + trace_latte(2, "MN", "otGreenDark", "1.8pt")
    + notes_v(2.1, 4.1, [(r"$k =\dfrac{SM}{SB} = \dfrac{2}{8} = 0{,}25$", "noteV", 1.0),
                         (r"$k < 1$ : réduction", "noteN", .55), (r"$3 \times 0{,}25 = 0{,}75$ m", "noteN", .55)]))

FIGURES["x6_corrige"] = figure(
    voile(cote_sb=1.0) + mat(0, 4, "4 m", "otGreenDark") + trace_latte(4, "EF", "otGreenDark", "1.8pt")
    + notes_v(2.1, 4.1, [(r"$(EF) \parallel (BC)$", "noteN", .6), (r"$\dfrac{SE}{8} = \dfrac{1{,}5}{3}$", "noteN", 1.0),
                         (r"$SE = \dfrac{8 \times 1{,}5}{3} = 4$ m", "noteV", 1.0)]))
DONNEES["x6"] = {"EF": 1.5, "SE": SB_ * 1.5 / BC_}

Mx7, Nx7 = latte(2)
FIGURES["x7_corrige"] = figure(
    voile(teinte=6) + trace_latte(6, "PQ") + trace_latte(2, "MN")
    + angle_droit(Mx7, S_, Nx7, .15, "otGreenDark")
    + notes_v(2.1, 4.1, [(r"plan : $300 \div 50 = 6$ cm", "noteV", .65),
                         (r"$k = \dfrac{SP}{SB} = \dfrac{6}{8} = 0{,}75$", "noteN", 1.0),
                         (r"périmètre $\times\,0{,}75$", "noteV", .55), (r"angles inchangés", "noteN", .55),
                         (r"$(MN) \perp (SB)$ : angle droit", "noteV", .55)]))
DONNEES["x7"] = {"SP": 6, "k": 6 / SB_, "plan_cm": BC_ * 100 / 50}

FIGURES["x8_corrige"] = figure(
    voile(bc_coul=PC) + mat(6.4, 8, "morceau", PA) + trace_latte(6.4, "KL", PC, "1.8pt")
    + notes_v(2.1, 4.1, [(r"$\dfrac{SK}{SB} = \dfrac{SL}{SC} = \dfrac{KL}{BC}$", "noteV", 1.0),
                         (r"côté entier $SB$, pas $KB$", "noteN", .55),
                         (r"\textcolor{otViolet}{$KL$ avec $BC$} (parallèles)", "noteN", .55),
                         (r"petit triangle en haut", "noteN", .55),
                         (r"parallélisme : démontré", "noteN", .55)]))

# ================================================================== quiz 1 : configuration et théorème
A1, B1, C1 = tri(5, 6, 6.5, .6)
FIGURES["a1"] = emb("a1", A1, B1, C1, .45, noms="EKFLG")
FIGURES["a1_corrige"] = emb("a1_corrige", A1, B1, C1, .45, noms="EKFLG", petit=True,
                            apres=notes(-.2, -.45, [(r"sommet commun : $E$", "noteN"),
                                                    (r"petit triangle $EKL$, grand triangle $EFG$", "noteV")]))
DONNEES["a1"] = .45


def mini(x0, r_m, r_n, codee):
    E, F_, G = (x0 + .9, 2.2), (x0, 0), (x0 + 2.2, 0)
    K, L = lerp(E, F_, r_m), lerp(E, G, r_n)
    coul = "otNavy" if codee else "otOrange!90!black"
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(E), P(F_), P(G)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(E), P(F_), P(G)),
         r"\draw[%s,line width=1.1pt] %s -- %s;" % (coul, P(K), P(L))]
    if codee:
        s += chevron(K, L, .4) + chevron(F_, G, .4)
    s += pt(E, "E", 90) + pt(F_, "F", 225) + pt(G, "G", 315) + pt(K, "K", 180, d=.16) + pt(L, "L", 0, d=.16)
    return s


s = mini(0, .45, .45, True) + legende(1.1, -.35, r"parallèles codées", "otGreenDark")
s += legende(1.1, -.85, r"Thalès s'applique", "otGreenDark")
s += mini(3.6, .45, .55, False) + legende(4.7, -.35, r"rien n'est codé", "otOrange!85!black")
s += legende(4.7, -.85, r"à démontrer d'abord", "otOrange!85!black")
FIGURES["a2_corrige"] = figure(s)

A3, B3, C3 = tri(5, 6, 6.5, .5)
FIGURES["a3_corrige"] = emb("a3_corrige", A3, B3, C3, .45,
                            {"AM": "$PT$", "AB": "$PQ$", "AN": "$PW$", "AC": "$PR$", "MN": "$TW$", "BC": "$QR$"},
                            noms="PTQWR", paires=True, petit=True,
                            apres=notes(-.4, -1.0, [(r"$\dfrac{PT}{PQ} = \dfrac{PW}{PR} = \dfrac{TW}{QR}$", "noteV")]))
A4, B4, C4 = tri(5.5, 5, 6, .5)
FIGURES["a4_corrige"] = emb("a4_corrige", A4, B4, C4, .4,
                            {"AM": "$XU$", "AB": "$XY$", "AN": "$XV$", "AC": "$XZ$", "MN": "$UV$", "BC": "$YZ$"},
                            noms="XUYVZ", paires=True, petit=True,
                            apres=notes(-.4, -1.0, [(r"$\dfrac{XU}{XY} = \dfrac{XV}{XZ} = \dfrac{UV}{YZ}$", "noteV")]))

# a5 : deux perpendiculaires à une même droite ; deux lampadaires
s = [r"\draw[geoTrait] (0,0) -- (2.7,0);",
     r"\draw[geoTrait] (.6,-.5) -- (.6,2.0);", r"\draw[geoTrait] (2.0,-.5) -- (2.0,2.0);"]
s += angle_droit((.6, 0), (1.6, 0), (.6, 1), .18, "otGreenDark") + angle_droit((2.0, 0), (3, 0), (2.0, 1), .18, "otGreenDark")
s += [r"\node[lab,anchor=west] at (2.75,0) {$(d)$};",
      r"\node[lab,anchor=south] at (.6,2.05) {$(d_1)$};", r"\node[lab,anchor=south] at (2.0,2.05) {$(d_2)$};"]
s += legende(1.3, -.65, r"$(d_1) \parallel (d_2)$", "otGreenDark")
x0 = 3.9
s += [r"\draw[sol] (%s,0) -- (%s,0);" % (f(x0), f(x0 + 2.9))]
for xl in (x0 + .6, x0 + 2.3):
    s += [r"\draw[otNavy,line width=2pt] (%s,0) -- (%s,1.85);" % (f(xl), f(xl)),
          r"\draw[otNavy,line width=1.4pt] (%s,1.85) -- (%s,1.85);" % (f(xl), f(xl + .32)),
          r"\fill[otOrange!80] (%s,1.78) circle (.07);" % f(xl + .32)]
    s += angle_droit((xl, 0), (xl - 1, 0), (xl, 1), .18, "otGreenDark")
s += legende(x0 + 1.45, -.15, r"sol horizontal", "otNavy")
s += legende(x0 + 1.45, -.65, r"verticaux : parallèles", "otGreenDark")
FIGURES["a5_corrige"] = figure(s)

# ================================================================== quiz 2 : calculer, agrandir, réduire
A, B, C = tri(8, 12, 10, .3)
FIGURES["b1_corrige"] = emb("b1_corrige", A, B, C, 6 / 8, {"AM": "6 cm", "AB": "8 cm", "AN": "9 cm", "AC": "12 cm"},
                            noms="DGEHF", vert=("AN",), petit=True,
                            apres=notes(-.2, -.75, [(r"$\dfrac{6}{8} = \dfrac{DH}{12}$, donc $DH = \dfrac{12 \times 6}{8} = 9$ cm", "noteV")]))
DONNEES["b1"] = {"DG": 6, "DE": 8, "DF": 12, "DH": 12 * 6 / 8}

A, B, C = tri(5, 6, 7, .5)
FIGURES["b2_corrige"] = emb("b2_corrige", A, B, C, 2 / 5,
                            {"AM": "2 cm", "MB": "3 cm", "AB": "5 cm", "MN": "2,8 cm", "BC": "7 cm"},
                            noms="JPKQL", vert=("AB", "MN"), petit=True,
                            apres=notes(-.6, -.95, [(r"$JK = 2 + 3 = 5$ cm", "noteN"),
                                                    (r"$PQ = \dfrac{7 \times 2}{5} = 2{,}8$ cm", "noteV")], dy=.6))
DONNEES["b2"] = {"JP": 2, "PK": 3, "KL": 7, "PQ": 7 * 2 / 5}

A, B, C = tri(15, 10, 12, .25)
FIGURES["b3_corrige"] = emb("b3_corrige", A, B, C, 4 / 10,
                            {"AM": "6 cm", "AB": "15 cm", "AN": "4 cm", "NC": "6 cm", "AC": "10 cm"},
                            noms="CFDGE", vert=("AB", "AC"), petit=True,
                            apres=notes(-.6, -.75, [(r"$CE = 4 + 6 = 10$ cm", "noteN"),
                                                    (r"$\dfrac{6}{CD} = \dfrac{4}{10}$, donc $CD = \dfrac{6 \times 10}{4} = 15$ cm", "noteV")], dy=.6))
DONNEES["b3"] = {"CF": 6, "CG": 4, "GE": 6, "CD": 6 * 10 / 4}

A, B, C = tri(7, 8, 9, .4)
FIGURES["b4_corrige"] = emb("b4_corrige", A, B, C, .6, {"MN": "5,4 cm", "BC": "9 cm"}, noms=SANS, vert=("MN",),
                            petit=True, mn_dessus=False,
                            apres=notes(-.2, -.95, [(r"réduction de coefficient $0{,}6$", "noteN"),
                                                    (r"$9 \times 0{,}6 = 5{,}4$ cm", "noteV")], dy=.6))
DONNEES["b4"] = {"k": .6, "grand": 9, "petit": 9 * .6}

# b5 : réduction et agrandissement, angles conservés
U5 = .5
a1_, b1_, c1_ = tri(2, 2.4, 2.8, U5)
a2_, b2_, c2_ = tri(5, 6, 7, U5, x0=2.3)
s = [r"\fill[otGreen!18] %s -- %s -- %s -- cycle;" % (P(a1_), P(b1_), P(c1_)),
     r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(a2_), P(b2_), P(c2_)),
     r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(a1_), P(b1_), P(c1_)),
     r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(a2_), P(b2_), P(c2_))]


def arc(o, p, q, r, coul):
    a1 = math.degrees(math.atan2(p[1] - o[1], p[0] - o[0]))
    a2 = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]))
    if a2 < a1:
        a2 += 360
    return [r"\draw[%s,line width=.9pt] %s arc (%s:%s:%s);"
            % (coul, P((o[0] + r * math.cos(math.radians(a1)), o[1] + r * math.sin(math.radians(a1)))), f(a1), f(a2), f(r))]


for (a_, b_, c_) in ((a1_, b1_, c1_), (a2_, b2_, c2_)):
    s += arc(b_, c_, a_, .3, PA) + arc(c_, a_, b_, .3, PB)
s += [r"\draw[otGreenDark,line width=.7pt,-{Stealth[length=2mm]}] (.75,1.75) -- (3.0,2.05);",
      r"\node[lab,text=otGreenDark,anchor=south] at (1.6,2.05) {$\times\,2{,}5$};",
      r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (4.0,-.35) -- (.9,-.35);",
      r"\node[lab,text=otMuted,anchor=north] at (2.45,-.45) {$\times\,0{,}4$};"]
s += notes(-.1, -1.05, [(r"longueurs et périmètre $\times\,k$", "noteV"), (r"angles inchangés (mêmes arcs)", "noteV")])
FIGURES["b5_corrige"] = figure(s)


# ================================================================== quiz 3 : vie courante, rédaction
def ombre_q(sb, bm, sc, cn, U, t_sb, t_sc, t_bm, t_cn, objets):
    """Perche [PE] et objet [MT] verticaux, ombres [OP] et [OM] ; O, E, T alignés (rayon de soleil)."""
    O, Pp, E, Mm, T = (0, 0), (sb * U, 0), (sb * U, bm * U), (sc * U, 0), (sc * U, cn * U)
    s = coord(O=O, Pp=Pp, E=E, Mm=Mm, T=T)
    s += [r"\fill[otSky] (O) -- (Mm) -- (T) -- cycle;", r"\fill[otGreen!18] (O) -- (Pp) -- (E) -- cycle;",
          r"\draw[sol] (-.3,0) -- %s;" % P((Mm[0] + .45, 0)), r"\draw[rayon] (O) -- (T);",
          r"\draw[%s,line width=2pt] (Pp) -- (E);" % PB, r"\draw[%s,line width=2.4pt] (Mm) -- (T);" % PB]
    s += angle_droit(Pp, (Pp[0] + 1, 0), E, .14) + angle_droit(Mm, (Mm[0] - 1, 0), T, .18)
    s += cote("Pp", "O", "", .45, PA) + [r"\node[lab,anchor=west] at %s {%s};" % (P((sb * U + .12, -.45)), t_sb)]
    s += cote("Mm", "O", t_sc, 1.15, PA)
    s += [r"\node[lab,anchor=west] at %s {%s%s};" % (P((Pp[0] + .16, max(E[1] * .5, .2))),
                                                     (objets[0] + " : ") if objets[0] else "", t_bm),
          r"\node[lab,anchor=east] at %s {%s};" % (P((Mm[0] - .12, T[1] * .28)), t_cn),
          r"\node[lab,text=otMuted,anchor=south] at %s {%s};" % (P((T[0], T[1] + .1)), objets[1])]
    s += pt(O, "O", 135, d=.15)
    return s


s = ombre_q(1.6, 2, 12, 15, .25, "1,6 m", "12 m", "2 m", V % "$h = 15$ m", ("perche", "mât"))
s += notes_v(3.55, 3.7, [(r"$\dfrac{1{,}6}{12} = \dfrac{2}{h}$", "noteV", 1.0),
                         (r"$h = \dfrac{12 \times 2}{1{,}6}$", "noteN", 1.0), (r"$h = 15$ m", "noteV", .55)])
FIGURES["c1_corrige"] = figure(s)
DONNEES["c1"] = {"perche": 2, "ombre": 1.6, "ombre_mat": 12, "h": 12 * 2 / 1.6}

s = ombre_q(1.2, 1.5, 4.8, 6, .6, "1,2 m", "4,8 m", "1,5 m", V % "$h = 6$ m", ("", "lampadaire"))
s += notes_v(3.55, 3.6, [(r"$\dfrac{1{,}2}{4{,}8} = \dfrac{1{,}5}{h}$", "noteN", 1.0),
                         (r"$h = \dfrac{4{,}8 \times 1{,}5}{1{,}2} = 6$ m", "noteV", 1.0),
                         (r"et non $3{,}84$ m", "noteO", .55)])
FIGURES["c2_corrige"] = figure(s)
DONNEES["c2"] = {"perche": 1.5, "ombre": 1.2, "ombre_l": 4.8, "h": 4.8 * 1.5 / 1.2}

# c3 : le lac ; O en haut, P et Q aux deux bouts du lac
A, B, C = tri(50, 55, 45, .075)
lac = [r"\fill[otBleu!25] %s ellipse (%s and .42);" % (P(((B[0] + C[0]) / 2, 0)), f((C[0] - B[0]) / 2))]
FIGURES["c3_corrige"] = emb("c3_corrige", A, B, C, 20 / 50,
                            {"AM": "20 m", "MB": "30 m", "AB": "50 m", "MN": "18 m", "BC": "45 m"},
                            noms="ODPEQ", vert=("AB", "BC"), petit=True, fond=lac, off_bc=.75,
                            apres=notes(-.6, -1.35, [(r"$\dfrac{20}{50} = \dfrac{18}{PQ}$, donc $PQ = 45$ m", "noteV")]))
DONNEES["c3"] = {"OD": 20, "DP": 30, "DE": 18, "PQ": 18 * 50 / 20}

A, B, C = tri(10, 9, 6.5, .4)
FIGURES["c4_corrige"] = emb("c4_corrige", A, B, C, 4 / 10,
                            {"AM": "4 cm", "AB": "10 cm", "BC": "6,5 cm"},
                            noms="HEKGM", vert=("MN",), petit=True,
                            apres=notes(-.6, -.85, [(r"données, théorème, remplacement,", "noteN"),
                                                    (r"calcul : $EG = 2{,}6$ cm", "noteV")], dy=.6))
DONNEES["c4"] = {"HE": 4, "HK": 10, "KM": 6.5, "EG": 6.5 * 4 / 10}

A, B, C = tri(7, 8, 10.5, .33)
FIGURES["c5_corrige"] = emb("c5_corrige", A, B, C, 2 / 7,
                            {"AM": "2 cm", "AB": "7 cm", "MN": "3 cm", "BC": "10,5 cm"},
                            noms="REUFV", vert=("MN",), petit=True,
                            apres=notes_v(-.6, -.85, [(r"$EF = \dfrac{10{,}5 \times 2}{7} = 3$ cm", "noteV", 1.0),
                                                      (r"à ajouter : le calcul, une phrase, l'unité", "noteO", .55)]))
DONNEES["c5"] = {"RE": 2, "RU": 7, "UV": 10.5, "EF": 10.5 * 2 / 7}
