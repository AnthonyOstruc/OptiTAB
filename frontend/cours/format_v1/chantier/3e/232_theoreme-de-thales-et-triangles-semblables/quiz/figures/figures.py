# -*- coding: utf-8 -*-
r"""Figures du quiz « Théorème de Thalès et triangles semblables » (3e, notion 232).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py, dont on reprend emboitee, papillon, pt, lseg…) : bleu marine
= données, vert foncé = éléments de réponse (corrigés seulement), orange = angles et rayons du soleil ; longueurs en
cotes. Le portique de l'épreuve est à l'échelle (1 m = 1,6 cm : triangle 3-4-5, SA = 2,5 m, AB = 3 m, hauteur 2 m) ;
les ombres aussi (rayons parallèles de même pente). Énoncés sans vert et sans réponse ; largeur ≤ 6,5 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig232_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
P, f, pt, lab, lseg, coord, figure, lerp = _cours.P, _cours.f, _cours.pt, _cours.lab, _cours.lseg, _cours.coord, _cours.figure, _cours.lerp
emboitee, papillon, marque_angles, V = _cours.emboitee, _cours.papillon, _cours.marque_angles, _cours.V

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={txt,text=otGreenDark,anchor=north west,align=left},
  noteG/.style={txt,text=otMuted,anchor=north west,align=left},
  cadre/.style={txt,draw=otInk!55,fill=otInk!5,rounded corners=2pt,inner sep=4pt,text=otInk,align=center},
  cadreV/.style={cadre,draw=otGreenDark,fill=otGreenDark!10,text=otGreenDark},
  flecheV/.style={otGreenDark,line width=.9pt,-{Stealth[length=2.2mm]}},
  sol/.style={otMuted,line width=.7pt},
  parV/.style={otGreenDark,line width=.9pt},
}
"""
FIGURES = {}


def plus(fig, lignes):
    """Ajoute des lignes TikZ à une figure du cours, avant la fin de l'environnement."""
    return fig.replace(r"\end{tikzpicture}", "\n".join(lignes) + "\n" + r"\end{tikzpicture}")


def notes(x, y, lignes, dy=.44):
    """lignes : (texte, style) l'une sous l'autre."""
    return [r"\node[%s] at %s {%s};" % (st, P((x, y - dy * i)), t) for i, (t, st) in enumerate(lignes)]


def chevron(p, q, coul="parV", t=.5, n=1):
    """Marque de parallélisme (petite flèche ouverte) au milieu de [pq]."""
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    s = []
    for k in range(n):
        m = lerp(p, q, t)
        m = (m[0] + .09 * k * math.cos(a), m[1] + .09 * k * math.sin(a))
        b1 = (m[0] - .13 * math.cos(a - .55), m[1] - .13 * math.sin(a - .55))
        b2 = (m[0] - .13 * math.cos(a + .55), m[1] - .13 * math.sin(a + .55))
        s.append(r"\draw[%s] %s -- %s -- %s;" % (coul, P(b1), P(m), P(b2)))
    return s


# ====================================================================== épreuve : le portique (1 m = 1,6 cm)
U = 1.6
A0, B0, S0 = (0, 0), (3 * U, 0), (1.5 * U, 2 * U)


def sol(x0=-.45, x1=3 * U + .45):
    s = [r"\draw[sol] %s -- %s;" % (P((x0, 0)), P((x1, 0)))]
    x = x0 + .1
    while x < x1 - .05:
        s.append(r"\draw[otMuted!70,line width=.4pt] %s -- %s;" % (P((x, 0)), P((x - .12, -.12))))
        x += .3
    return s


def portique(r_bar=.7, cotes=(), barres=(), vert_montants=False, nom_bar=("E", "F"), extra=(), fill_petit=False):
    """cotes : liste de chaînes \\cote déjà écrites ; barres : (r_gauche, r_droite, noms, style)."""
    E, F = lerp(S0, A0, r_bar), lerp(S0, B0, r_bar)
    s = coord(S=S0, A=A0, B=B0, E=E, F=F)
    s += [r"\fill[otSky] (S) -- (A) -- (B) -- cycle;"]
    if fill_petit:
        s += [r"\fill[otGreen!18] (S) -- (E) -- (F) -- cycle;"]
    s += sol()
    st_m = "geoReponse,line width=1.6pt" if vert_montants else "otNavy,line width=1.6pt"
    s += [r"\draw[%s,line cap=round] (A) -- (S) -- (B);" % st_m]
    s += [r"\draw[otNavy,line width=1.2pt] (E) -- (F);"] if nom_bar else []
    for rg, rd, noms, style in barres:
        G, H = lerp(S0, A0, rg), lerp(S0, B0, rd)
        s += [r"\draw[%s] %s -- %s;" % (style, P(G), P(H))]
        s += pt(G, noms[0], 180, d=.16) + pt(H, noms[1], 0, d=.16)
    s += list(cotes) + list(extra)
    s += pt(S0, "S", 90) + pt(A0, "A", 250, d=.3) + pt(B0, "B", 290, d=.3)
    if nom_bar:
        s += pt(E, nom_bar[0], 180, d=.16) + pt(F, nom_bar[1], 0, d=.16)
    return s


C_SA = r"\cote[1.0]{A}{S}{%s}"
C_SE = r"\cote[.42]{E}{S}{%s}"
C_AB = r"\cote[.9]{B}{A}{%s}"
C_SB = r"\cote[1.0]{S}{B}{%s}"
C_SF = r"\cote[.42]{S}{F}{%s}"
C_SB2 = r"\cote[.42]{S}{B}{%s}"


def f_ex_enonce():
    s = portique(cotes=[C_SE % "1,75 m", C_SB2 % "2,5 m", C_AB % "3 m"])
    return figure(s)


def f_x1():
    E, F = lerp(S0, A0, .7), lerp(S0, B0, .7)
    s = portique(vert_montants=True, extra=chevron(E, F) + chevron(A0, B0))
    s += notes(-.45, -.75, [(r"$S$, $E$, $A$ alignés et $S$, $F$, $B$ alignés", "noteV"), (r"$(EF) \parallel (AB)$", "noteV")])
    return figure(s)


def f_x2():
    s = portique(cotes=[C_SE % "1,75 m", C_SF % (V % "1,75 m")])
    s += notes(-.45, -.75, [(r"$SA = SB = 2{,}5$ m", "noteG"), (r"$\dfrac{SF}{SB} = \dfrac{SE}{SA}$ donc $SF = SE$", "noteV")], dy=.55)
    return figure(s)


def f_x3():
    E, F = lerp(S0, A0, .7), lerp(S0, B0, .7)
    s = portique(cotes=[C_SE % "1,75 m", C_SB2 % "2,5 m", C_AB % "3 m"],
                 extra=lseg(E, F, V % "2,1 m", cote=-1, d=.12))
    s += notes(-.45, -1.4, [(r"$EF = \dfrac{1{,}75 \times 3}{2{,}5} = 2{,}1$ m", "noteV")])
    return figure(s)


def f_x4():
    G = lerp(S0, A0, .48)
    s = portique(nom_bar=None, barres=[(.48, .52, "GH", "otNavy,line width=1.2pt")],
                 extra=[r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 2pt] %s -- %s;" % (P(G), P((3 * U - G[0], G[1])))])
    s += notes(-.45, -.75, [(r"$\dfrac{SG}{SA} = \dfrac{1{,}2}{2{,}5} = 0{,}48$", "noteG"),
                            (r"$\dfrac{SH}{SB} = \dfrac{1{,}3}{2{,}5} = 0{,}52$", "noteG"),
                            (r"$0{,}48 \neq 0{,}52$ : $(GH)$ n'est pas parallèle au sol", "noteV")], dy=.85)
    return figure(s)


def chaine(items, dernier_vert=True, larg=4.6, dy=.62):
    s = []
    for i, t in enumerate(items):
        y = -dy * i
        st = "cadreV" if (dernier_vert and i == len(items) - 1) else "cadre"
        s.append(r"\node[%s,minimum width=%scm] (b%d) at %s {%s};" % (st, f(larg), i, P((0, y)), t))
    for i in range(len(items) - 1):
        s.append(r"\draw[flecheV] (b%d.south) -- (b%d.north);" % (i, i + 1))
    return s


def f_x5():
    return figure(chaine(["1. alignements", "2. parallélisme", "3. théorème de Thalès et rapports",
                          "4. remplacer par les valeurs", r"5. calcul et conclusion : $EF = 2{,}1$ m"], dy=.98))


def f_x6():
    s = portique(fill_petit=True)
    s += notes(-.45, -.75, [(r"$SEF$ : réduction de $SAB$, $k = 1{,}75 \div 2{,}5 = 0{,}7$", "noteV"),
                            (r"longueurs et périmètre $\times\,0{,}7$", "noteV"),
                            (r"aire $\times\,0{,}7^2 = 0{,}49$ ; angles inchangés", "noteV")], dy=.55)
    return figure(s)


def ombre_scene(o1, o2, u, vert_h2=True, txt_h2="5 m", frame=True):
    """o1 = (hauteur, ombre) du premier objet, o2 = (hauteur, ombre) du second ; u : cm par mètre.
    frame : premier objet = portique en A (pieds écartés de 3 m) ; sinon jalon vertical."""
    h1, d1 = o1
    h2, d2 = o2
    s = []
    if frame:
        a, b, H = (0, 0), (3 * u, 0), (1.5 * u, 0)
        S = (1.5 * u, h1 * u)
    else:
        H = (0, 0)
        S = (0, h1 * u)
    T1 = (H[0] + d1 * u, 0)
    x2 = T1[0] + .9
    B2, S2, T2 = (x2, 0), (x2, h2 * u), (x2 + d2 * u, 0)
    s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(H), P(S), P(T1)),
          r"\fill[%s] %s -- %s -- %s -- cycle;" % ("otGreen!18" if vert_h2 else "otSky", P(B2), P(S2), P(T2))]
    s += [r"\draw[sol] %s -- %s;" % (P((-.35 if not frame else -.3, 0)), P((T2[0] + .25, 0)))]
    if frame:
        s += [r"\draw[otNavy,line width=1.4pt,line cap=round] %s -- %s -- %s;" % (P(a), P(S), P(b)),
              r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 2pt] %s -- %s;" % (P(S), P(H))]
    else:
        s += [r"\draw[otNavy,line width=1.8pt] %s -- %s;" % (P(H), P(S))]
    s += [r"\draw[rayon] %s -- %s;" % (P(S), P(T1)), r"\draw[rayon] %s -- %s;" % (P(S2), P(T2))]
    s += [r"\draw[%s,line width=2.2pt] %s -- %s;" % ("otGreenDark" if vert_h2 else "otNavy", P(B2), P(S2))]
    for q in (H, B2):
        s += [r"\draw[otNavy,line width=.5pt] %s -- ++(.16,0) -- ++(0,.16) -- ++(-.16,0);" % P(q)]
    return s, dict(H=H, S=S, T1=T1, B2=B2, S2=S2, T2=T2)


def f_x7():
    u = .42
    s, p = ombre_scene((2, 2.8), (5, 7), u, vert_h2=True)
    s += coord(h1=p["H"], t1=p["T1"], b2=p["B2"], t2=p["T2"], s2=p["S2"], s1=p["S"])
    s += [r"\cote[.4]{t1}{h1}{2,8 m}", r"\cote[.4]{t2}{b2}{7 m}"]
    s += [r"\draw[cote] %s -- %s node[midway,coteTexte] {2 m};" % (P((-.45, 0)), P((-.45, 2 * u)))]
    s += lab((p["B2"][0], p["S2"][1] / 2), V % "5 m", 180, d=.14, maths=False)
    s += [r"\node[txt,text=otMuted,anchor=south] at %s {portique};" % P((p["S"][0], p["S"][1] + .12)),
          r"\node[txt,text=otMuted,anchor=south] at %s {lampadaire};" % P((p["S2"][0], p["S2"][1] + .12))]
    s += notes(-.5, -.95, [(r"$\dfrac{h}{2} = \dfrac{7}{2{,}8}$ donc $h = 5$ m", "noteV")])
    return figure(s)


def f_x8():
    K = lerp(S0, A0, .9)
    L_ = lerp(S0, B0, .9)
    s = portique(barres=[(.9, .9, "KL", "geoReponse,line width=1.4pt")],
                 extra=lseg(K, L_, V % "2,7 m", cote=1, d=.1))
    s += notes(-.45, -.75, [(r"$SK = \dfrac{2{,}5 \times 2{,}7}{3} = 2{,}25$ m", "noteV"),
                            (r"$KA = 0{,}25$ m : $[KL]$ est plus bas que $[EF]$", "noteV")], dy=.85)
    return figure(s)


FIGURES["ex_enonce"] = f_ex_enonce()
FIGURES["x1_corrige"] = f_x1()
FIGURES["x2_corrige"] = f_x2()
FIGURES["x3_corrige"] = f_x3()
FIGURES["x4_corrige"] = f_x4()
FIGURES["x5_corrige"] = f_x5()
FIGURES["x6_corrige"] = f_x6()
FIGURES["x7_corrige"] = f_x7()
FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1 : le théorème, calculer une longueur
def note_sous(fig, y, lignes, x=-.2, dy=.5):
    return plus(fig, notes(x, y, lignes, dy=dy))


FIGURES["a1_enonce"] = papillon(.6, noms="RUSVT")
FIGURES["a1_corrige"] = note_sous(papillon(.6, noms="RUSVT", petit=True), -3.15,
                                  [(r"$\dfrac{RU}{RS} = \dfrac{RV}{RT} = \dfrac{UV}{ST}$", "noteV"),
                                   (r"petit triangle $RUV$ en haut, grand $RST$ en bas", "noteG")], x=-2.2, dy=.75)
FIGURES["a2_corrige"] = note_sous(papillon(.5, petit=True), -3.15,
                                  [(r"papillon : $\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC}$", "noteV")], x=-2.2)
FIGURES["a3_enonce"] = emboitee(.4, {"AM": "2,8 cm", "AB": "7 cm", "AC": "9,5 cm"}, noms="EKFLG", pnoms={"N": 250})
FIGURES["a3_corrige"] = note_sous(emboitee(.4, {"AM": "2,8 cm", "AB": "7 cm", "AN": V % "3,8 cm", "AC": "9,5 cm"},
                                           vert=("AN",), noms="EKFLG"), -.45,
                                  [(r"$EL = \dfrac{2{,}8 \times 9{,}5}{7} = 3{,}8$ cm", "noteV")])
FIGURES["a4_corrige"] = note_sous(emboitee(.4, noms="EKFLG", petit=True), -.45,
                                  [(r"$[EK]$ et $[EF]$ ; $[EL]$ et $[EG]$ ; $[KL]$ et $[FG]$", "noteV"),
                                   (r"$EKL$ : réduction de $EFG$", "noteV")])
FIGURES["a5_enonce"] = emboitee(2 / 3, {"AM": "6 cm", "MB": "3 cm", "BC": "12 cm"}, noms="OPQRS")
FIGURES["a5_corrige"] = note_sous(emboitee(2 / 3, {"AM": "6 cm", "MB": "3 cm", "AB": V % "9 cm", "BC": "12 cm", "MN": V % "8 cm"},
                                           vert=("AB", "MN"), noms="OPQRS"), -.9,
                                  [(r"$OQ = 6 + 3 = 9$ cm", "noteV"), (r"$PR = \dfrac{6 \times 12}{9} = 8$ cm", "noteV")], dy=.55)


# ====================================================================== quiz 2 : réciproque, triangles semblables
def f_b1():
    T, Vv, X = (1.2, 2.6), (0, 0), (2.5, 0)
    Uu, W = lerp(T, Vv, .5), lerp(T, X, .5)
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(T), P(Vv), P(X)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(T), P(Vv), P(X)),
         r"\draw[geoReponse,line width=1.3pt] %s -- %s;" % (P(Uu), P(W))]
    s += pt(T, "T", 90) + pt(Vv, "V", 200) + pt(X, "X", 340) + pt(Uu, "U", 180, d=.16) + pt(W, "W", 0, d=.16)
    T2, V2, X2 = (4.6, 1.5), (3.6, 0), (5.9, 0)
    U2 = lerp(T2, V2, .5)
    W2 = lerp(T2, X2, -.5)
    s += [r"\draw[geoTrait] %s -- %s -- %s;" % (P(V2), P(T2), P(X2)), r"\draw[geoTrait] %s -- %s;" % (P(V2), P(X2)),
          r"\draw[geoTrait] %s -- %s;" % (P(T2), P(W2)),
          r"\draw[otOrange!90!black,line width=1.1pt] %s -- %s;" % (P(U2), P(W2))]
    s += pt(T2, "T", 0, d=.18) + pt(V2, "V", 200) + pt(X2, "X", 340) + pt(U2, "U", 180, d=.16) + pt(W2, "W", 90)
    s += notes(-.2, -.4, [("même ordre :", "noteV"), ("parallèles", "noteV")], dy=.4)
    s += notes(3.4, -.4, [("ordre différent :", "noteG"), ("pas parallèles", "noteG")], dy=.4)
    return figure(s)


def tri_xy(Q0, cotes, u):
    """Triangle de côtés (PQ, QR, PR) : Q en Q0, R sur l'horizontale, P au-dessus."""
    a, b, c = cotes      # PQ, QR, PR
    x = (a * a + b * b - c * c) / (2 * b)
    y = math.sqrt(a * a - x * x)
    return (Q0[0] + x * u, Q0[1] + y * u), Q0, (Q0[0] + b * u, Q0[1])


def deux_tri(noms1, noms2, k, u, decal, l1=(), l2=(), arcs=True, vert_fill=False, angle_v=()):
    P1, Q1, R1 = tri_xy((0, 0), (5, 7, 6), u)
    P2, Q2, R2 = tri_xy((decal, 0), (5 * k, 7 * k, 6 * k), u)
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(P1), P(Q1), P(R1)),
         r"\fill[%s] %s -- %s -- %s -- cycle;" % ("otGreen!14" if vert_fill else "otSky", P(P2), P(Q2), P(R2)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(P1), P(Q1), P(R1)),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % (P(P2), P(Q2), P(R2))]
    o = "otOrange!90!black"
    if arcs:
        for (A_, B_, C_) in ((P1, Q1, R1), (P2, Q2, R2)):
            s += marque_angles(A_, B_, C_, [("B", None, 1, o), ("C", None, 2, o),
                                            ("A", None, 3, "otGreenDark" if "A" in angle_v else o)])
    for (p, q, t, c_) in l1:
        d = {"P": P1, "Q": Q1, "R": R1}
        s += lseg(d[p], d[q], t, cote=c_, d=.12)
    for (p, q, t, c_) in l2:
        d = {"P": P2, "Q": Q2, "R": R2}
        s += lseg(d[p], d[q], t, cote=c_, d=.12)
    s += pt(P1, noms1[0], 90) + pt(Q1, noms1[1], 225) + pt(R1, noms1[2], 315)
    s += pt(P2, noms2[0], 90) + pt(Q2, noms2[1], 225) + pt(R2, noms2[2], 315)
    return s


def f_b2():
    s = deux_tri("ABC", "DEF", 1.35, .3, 3.3, angle_v=("A",))
    s += notes(-.2, -.45, [("deux paires d'angles égaux :", "noteG"),
                           (r"la troisième aussi ($180^\circ$ au total)", "noteV")], dy=.45)
    return figure(s)


def f_b3(cor):
    l2 = [("Q", "P", "8 cm", 1)] + ([("Q", "R", V % "11,2 cm", -1)] if cor else [("Q", "R", "?", -1)])
    s = deux_tri("PQR", "XYZ", 1.6, .27, 3.1, l1=[("Q", "P", "5 cm", 1), ("Q", "R", "7 cm", -1)], l2=l2,
                 vert_fill=cor)
    if cor:
        s += notes(-.2, -.7, [(r"$k = \dfrac{XY}{PQ} = \dfrac{8}{5} = 1{,}6$", "noteV"),
                              (r"$YZ = 1{,}6 \times 7 = 11{,}2$ cm", "noteV")], dy=.85)
    return figure(s)


def f_b5():
    t1 = [(0, 0), (2.0, 0), (.7, 1.4)]
    k = 1.4
    t2 = [(2.6 + x * k, y * k) for x, y in t1]
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % tuple(P(q) for q in t1),
         r"\fill[otGreen!14] %s -- %s -- %s -- cycle;" % tuple(P(q) for q in t2),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % tuple(P(q) for q in t1),
         r"\draw[geoTrait] %s -- %s -- %s -- cycle;" % tuple(P(q) for q in t2)]
    s += [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (1.2,1.55) to[bend left=20] (4.2,2.15);",
          r"\node[txt,text=otMuted,anchor=south] at (2.6,2.5) {$k = 1{,}4$};"]
    s += notes(-.2, -.25, [(r"périmètre : $20 \times 1{,}4 = 28$ cm", "noteV"),
                           (r"aire : $25 \times 1{,}4^2 = 25 \times 1{,}96 = 49$ cm²", "noteV"),
                           (r"retour : rapport $\dfrac{1}{1{,}4} = \dfrac{5}{7}$", "noteV")], dy=.55)
    return figure(s)


FIGURES["b1_corrige"] = f_b1()
FIGURES["b2_corrige"] = f_b2()
FIGURES["b3_enonce"] = f_b3(False)
FIGURES["b3_corrige"] = f_b3(True)
FIGURES["b4_corrige"] = note_sous(emboitee(.65, {"AM": "2,6 cm", "AB": "4 cm", "AN": "5,2 cm", "AC": "8 cm"},
                                           vert=("MN",), noms="TUVWX"), -.45,
                                  [(r"$\dfrac{2{,}6}{4} = \dfrac{5{,}2}{8} = 0{,}65$, points dans le même ordre", "noteV"),
                                   (r"réciproque : $(UW) \parallel (VX)$", "noteV")], dy=.85)
FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3 : ombres, rédaction
def f_c1():
    u = .3
    s, p = ombre_scene((2, 1.5), (12, 9), u, vert_h2=True, frame=False)
    s += [r"\node[txt,text=otMuted,anchor=south] at %s {jalon};" % P((p["S"][0], p["S"][1] + .12)),
          r"\node[txt,text=otMuted,anchor=south] at %s {immeuble};" % P((p["S2"][0], p["S2"][1] + .12))]
    s += notes(-.35, -.3, [("rayons parallèles :", "noteV"), ("triangles semblables", "noteV")], dy=.42)
    return figure(s)


def f_c3(cor):
    u = .42
    s, p = ombre_scene((1.2, .9), (8.4, 6.3), u, vert_h2=cor, frame=False)
    s += coord(h1=p["H"], t1=p["T1"], b2=p["B2"], t2=p["T2"], s1=p["S"])
    s += lab(((p["H"][0] + p["T1"][0]) / 2, 0), "0,9 m", 270, d=.2, maths=False) + [r"\cote[.45]{t2}{b2}{6,3 m}"]
    s += lab((p["H"][0], p["S"][1] / 2), "1,2 m", 180, d=.14, maths=False)
    s += lab((p["B2"][0], p["S2"][1] / 2), (V % "8,4 m") if cor else "$h$", 180, d=.16, maths=False)
    s += [r"\node[txt,text=otMuted,anchor=south] at %s {jalon};" % P((p["S"][0], p["S"][1] + .12)),
          r"\node[txt,text=otMuted,anchor=south] at %s {mât};" % P((p["S2"][0], p["S2"][1] + .12))]
    if cor:
        s += notes(-.6, -.95, [(r"$h = \dfrac{1{,}2 \times 6{,}3}{0{,}9} = 8{,}4$ m", "noteV")])
    return figure(s)


def f_c4():
    rangs = [("calculer une longueur", "théorème de Thalès"),
             ("démontrer un parallélisme", "réciproque du théorème de Thalès"),
             ("démontrer un non-parallélisme", "deux rapports différents"),
             ("aire d'un triangle agrandi", r"multiplier par $k^2$")]
    s = []
    for i, (q, o) in enumerate(rangs):
        y = -.9 * i
        s += [r"\node[txt,text=otInk,anchor=west] at %s {%s};" % (P((0, y)), q),
              r"\node[txt,text=otGreenDark,anchor=west] at %s {$\to$ %s};" % (P((.3, y - .4)), o)]
    return figure(s)


FIGURES["c1_corrige"] = f_c1()
FIGURES["c2_corrige"] = figure(chaine(["citer les alignements", "citer le parallélisme", "nommer le théorème",
                                       "écrire les rapports et les valeurs", "calculer et conclure avec l'unité"],
                                      dernier_vert=False, larg=4.4, dy=.98)
                               + notes(-2.2, -4.3, [("les hypothèses sont obligatoires", "noteV")]))
FIGURES["c3_enonce"] = f_c3(False)
FIGURES["c3_corrige"] = f_c3(True)
FIGURES["c4_corrige"] = f_c4()
FIGURES["c5_corrige"] = note_sous(emboitee(.55, {"AM": "2,2 cm", "AB": "4 cm", "AN": "3,3 cm", "AC": "6 cm"},
                                           vert=("MN",), noms="RKSLT"), -.45,
                                  [(r"rapports égaux ($0{,}55$) et même ordre", "noteV"),
                                   (r"$\to$ réciproque du théorème de Thalès", "noteV")])
