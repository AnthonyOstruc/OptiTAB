# -*- coding: utf-8 -*-
r"""Figures de la notion 136 (6e : Périmètres), style des livres.

Compilées par outils/figures_livre.py.
- Bleu marine : la figure et ses données (côtés, rayon, diamètre).
- Vert foncé : le contour mesuré et les longueurs trouvées (corrigés, exemples du cours).
- Gris pointillé : traits intérieurs (frontières qui ne comptent pas dans le périmètre).
Les longueurs réelles (cm ou m) sont multipliées par un facteur k propre à chaque
figure ; toutes les valeurs écrites sont recalculées dans verif_136.py (sympy).
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  labV/.style={text=otGreenDark,inner sep=0pt},
  legende/.style={font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otMuted,inner sep=0pt,align=center},
  titre/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,inner sep=0pt,align=center},
  contour/.style={otNavy,line width=.95pt,line join=round,line cap=round},
  rep/.style={otGreenDark,line width=1.5pt,line join=round,line cap=round},
  interieur/.style={otMuted,line width=.6pt,dash pattern=on 2.5pt off 2pt},
  rayon/.style={otNavy,line width=.8pt},
  fond/.style={fill=otSky},
  coteF/.style={otMuted,line width=.55pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  rappel/.style={otMuted!70,line width=.4pt},
  accol/.style={otGreenDark,line width=.7pt,decorate,decoration={brace,amplitude=4.5pt}},
  roule/.style={otMuted,line width=.6pt,-{Stealth[length=2mm]}},
  ombre/.style={otMuted!80,line width=.7pt,dash pattern=on 2.5pt off 2pt},
}
"""

VERT = "otGreenDark"
NAVY = "otNavy"
INK = "otInk"

FIGURES = {}
TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait
PI314 = 3.14


# ====================================================================== outils
def f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def P(p):
    return "(%s,%s)" % (f(p[0]), f(p[1]))


ANCRES = ["east", "north east", "north", "north west", "west", "south west", "south", "south east"]


def ancre(direction_deg):
    """Ancre du nœud pour que le texte soit dans la direction donnée depuis le point."""
    return ANCRES[int(round(((direction_deg + 180) % 360) / 45)) % 8]


def texte(p, txt, direction=None, d=0.12, style="lab", anchor=None):
    """Texte posé près du point p, décalé de d dans la direction donnée (degrés)."""
    if direction is None:
        return r"\node[%s,anchor=%s] at %s {%s};" % (style, anchor or "center", P(p), txt)
    a = math.radians(direction)
    q = (p[0] + d * math.cos(a), p[1] + d * math.sin(a))
    return r"\node[%s,anchor=%s] at %s {%s};" % (style, anchor or ancre(direction), P(q), txt)


def lcote(p, q, txt, dehors, d=0.13, style="lab", t=0.5):
    """Texte le long de [pq], du côté opposé au point « dehors » (un point intérieur)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n, dx / n
    m = (p[0] + t * dx, p[1] + t * dy)
    if (dehors[0] - m[0]) * nx + (dehors[1] - m[1]) * ny > 0:
        nx, ny = -nx, -ny
    ang = math.degrees(math.atan2(ny, nx))
    return texte(m, txt, ang, d, style)


def poly(pts, style="contour", ferme=True):
    return r"\draw[%s] %s%s;" % (style, " -- ".join(P(p) for p in pts), " -- cycle" if ferme else "")


def remplir(pts, style="fond"):
    return r"\fill[%s] %s -- cycle;" % (style, " -- ".join(P(p) for p in pts))


def seg(p, q, style="contour"):
    return r"\draw[%s] %s -- %s;" % (style, P(p), P(q))


def arc(c, r, a1, a2, style="contour"):
    dep = (c[0] + r * math.cos(math.radians(a1)), c[1] + r * math.sin(math.radians(a1)))
    return r"\draw[%s] %s arc (%s:%s:%s);" % (style, P(dep), f(a1), f(a2), f(r))


def pol(c, r, deg):
    a = math.radians(deg)
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


def point(p, coul="otNavy"):
    return r"\fill[%s] %s circle (1.6pt);" % (coul, P(p))


def droit(o, p, q, s=0.2, coul="otNavy"):
    """Codage d'angle droit en o (côtés vers p et q)."""
    def u(a, b):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        return ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    a, b = u(o, p), u(o, q)
    p1 = (o[0] + s * a[0], o[1] + s * a[1])
    p3 = (o[0] + s * b[0], o[1] + s * b[1])
    p2 = (p1[0] + s * b[0], p1[1] + s * b[1])
    return r"\draw[%s,line width=.55pt] %s -- %s -- %s;" % (coul, P(p1), P(p2), P(p3))


def ticks(p, q, n=1, coul="otNavy", t=0.5):
    """n petits traits au milieu de [pq] (longueurs égales)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    vx, vy = -uy, ux
    m = (p[0] + t * dx, p[1] + t * dy)
    out = []
    for i in range(n):
        o = (i - (n - 1) / 2) * 0.075
        c = (m[0] + o * ux, m[1] + o * uy)
        out.append(r"\draw[%s,line width=.7pt] %s -- %s;" % (coul, P((c[0] - .1 * vx, c[1] - .1 * vy)),
                                                            P((c[0] + .1 * vx, c[1] + .1 * vy))))
    return "\n".join(out)


def rect_droits(x0, y0, w, h, s=0.2, coul="otNavy"):
    A, B, C, D = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)
    return "\n".join([droit(A, B, D, s, coul), droit(B, C, A, s, coul), droit(C, D, B, s, coul), droit(D, A, C, s, coul)])


def tikz(lignes):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + lignes + [r"\end{tikzpicture}"])


def v(t):
    return r"\textcolor{otGreenDark}{%s}" % t


def decale(x, y, lignes):
    """Panneau déplacé de (x, y) : sert à empiler deux figures (lisibilité sur téléphone)."""
    return [r"\begin{scope}[shift={(%s,%s)}]" % (f(x), f(y))] + lignes + [r"\end{scope}"]


# ====================================================================== COURS
def cours_carre_rectangle():
    """Carré de côté c et rectangle L × ℓ : contour en vert, côtés nommés."""
    s = []
    c = 1.7
    s += [remplir([(0, 0), (c, 0), (c, c), (0, c)]), poly([(0, 0), (c, 0), (c, c), (0, c)], "rep")]
    s.append(rect_droits(0, 0, c, c))
    for p, q in [((0, 0), (c, 0)), ((c, 0), (c, c)), ((c, c), (0, c)), ((0, c), (0, 0))]:
        s.append(ticks(p, q, 1, VERT))
        s.append(lcote(p, q, r"$c$", (c / 2, c / 2), 0.24))
    s.append(texte((c / 2, -0.62), r"$P = 4 \times c$", anchor="north"))
    x0, L, l = c + 1.45, 2.8, 1.55
    R = [(x0, 0), (x0 + L, 0), (x0 + L, l), (x0, l)]
    s += [remplir(R), poly(R, "rep"), rect_droits(x0, 0, L, l)]
    g = (x0 + L / 2, l / 2)
    s.append(lcote(R[0], R[1], r"$L$", g, 0.16))
    s.append(lcote(R[2], R[3], r"$L$", g, 0.16))
    s.append(lcote(R[1], R[2], r"$\ell$", g, 0.16))
    s.append(lcote(R[3], R[0], r"$\ell$", g, 0.16))
    s.append(texte((x0 + L / 2, -0.62), r"$P = 2 \times (L + \ell)$", anchor="north"))
    return tikz(s)


FIGURES["cours_carre_rectangle"] = cours_carre_rectangle()


def cours_cercle():
    """Cercle de centre O : rayon [OM], diamètre [AB], le cercle (périmètre) en vert."""
    r = 1.5
    O = (0, 0)
    A, B = (-r, 0), (r, 0)
    M = pol(O, r, 50)
    s = [r"\fill[otSky] (0,0) circle (%s);" % f(r), r"\draw[rep] (0,0) circle (%s);" % f(r)]
    s.append(seg(A, B, "rayon"))
    s.append(seg(O, M, "rayon"))
    s += [point(O), point(A), point(B), point(M)]
    s.append(texte(O, r"$O$", -90, 0.12))
    s.append(texte(A, r"$A$", 180, 0.12))
    s.append(texte(B, r"$B$", 0, 0.12))
    s.append(texte(M, r"$M$", 50, 0.13))
    s.append(lcote(O, M, r"$R$", (r, -0.3), 0.12))
    # cote du diamètre sous le cercle
    y = -r - 0.4
    s.append(r"\draw[rappel] %s -- %s %s -- %s;" % (P((-r, -0.1)), P((-r, y - 0.08)), P((r, -0.1)), P((r, y - 0.08))))
    s.append(r"\draw[coteF] %s -- %s;" % (P((-r, y)), P((r, y))))
    s.append(texte((0, y - 0.1), r"diamètre $D = 2 \times R$", anchor="north"))
    s.append(texte(pol(O, r, 145), v(r"cercle : périmètre $P$"), 145, 0.14))
    return tikz(s)


FIGURES["cours_cercle"] = cours_cercle()


def deroule(D, k, lab_piece, lab_reste, lab_total, nom_cercle=None):
    """Cercle de diamètre D (réel) posé sur le sol, et son contour « déroulé » sur le sol (vert)."""
    d = D * k
    r = d / 2
    Lp = math.pi * d
    s = [r"\fill[otSky] (0,%s) circle (%s);" % (f(r), f(r)), r"\draw[contour] (0,%s) circle (%s);" % (f(r), f(r))]
    s.append(seg((-r, r), (r, r), "rayon"))
    s.append(texte((-r - 0.12, r), lab_piece, anchor="east"))
    if nom_cercle:
        s.append(texte(pol((0, r), r, 135), nom_cercle, 135, 0.12))
    s.append(r"\draw[roule] %s arc (60:-20:%s);" % (P(pol((0, r), r + 0.22, 60)), f(r + 0.22)))
    s.append(seg((-r - 0.35, 0), (Lp + 0.45, 0), "rappel"))
    s.append(seg((0, 0), (Lp, 0), "rep"))
    for i in range(0, 4):
        x = i * d
        s.append(r"\draw[otGreenDark,line width=.8pt] %s -- %s;" % (P((x, -0.09)), P((x, 0.09))))
        if i < 3:
            s.append(texte((x + d / 2, -0.1), lab_piece, anchor="north"))
    s.append(r"\draw[otGreenDark,line width=.8pt] %s -- %s;" % (P((Lp, -0.09)), P((Lp, 0.09))))
    s.append(texte(((3 * d + Lp) / 2, 0.12), v(lab_reste), anchor="south"))
    s.append(r"\draw[accol] %s -- %s;" % (P((Lp, -0.62)), P((0, -0.62))))
    lignes = lab_total if isinstance(lab_total, list) else [lab_total]
    s.append(texte((Lp / 2, -0.85), r"\\".join(v(x) for x in lignes), anchor="north", style="lab,align=center"))
    s.append(point((0, 0)))
    return tikz(s)


FIGURES["cours_deroule"] = deroule(1, 1.45, r"$D$", r"un peu plus",
                                   r"un tour : $P = \pi \times D \approx 3{,}14 \times D$")


def cours_arcs():
    """Demi-disque de diamètre 6 cm et quart de disque de rayon 3 cm (contours en vert)."""
    k = 0.55
    s = []
    r = 3 * k
    c = (r, 0)
    s.append(r"\fill[otSky] (0,0) arc (180:0:%s) -- cycle;" % f(r))
    s.append(r"\draw[rep] (0,0) arc (180:0:%s) -- cycle;" % f(r))
    s.append(texte((r, -0.1), r"$6$ cm", anchor="north"))
    s.append(texte((r, r + 0.1), v(r"arc : $\approx 9{,}42$ cm"), anchor="south"))
    s.append(texte((r, -0.62), r"demi-disque\\$P \approx 15{,}42$ cm", anchor="north", style="lab,align=center"))
    R = 3 * k
    s = decale(0, R + 1.95, s)       # demi-disque au-dessus, quart de disque dessous
    x0 = r - R / 2
    O = (x0, 0)
    s.append(r"\fill[otSky] %s -- %s arc (0:90:%s) -- cycle;" % (P(O), P((x0 + R, 0)), f(R)))
    s.append(r"\draw[rep] %s -- %s arc (0:90:%s) -- cycle;" % (P(O), P((x0 + R, 0)), f(R)))
    s.append(droit(O, (x0 + 1, 0), (x0, 1), 0.2))
    s.append(point(O))
    s.append(texte(O, r"$O$", 225, 0.1))
    s.append(texte((x0 + R / 2, -0.1), r"$3$ cm", anchor="north"))
    s.append(texte((x0 - 0.12, R / 2), r"$3$ cm", anchor="east"))
    s.append(texte(pol(O, R, 45), v(r"$\approx 4{,}71$ cm"), 45, 0.12))
    s.append(texte((x0 + R / 2, -0.62), r"quart de disque\\$P \approx 10{,}71$ cm", anchor="north", style="lab,align=center"))
    return tikz(s)


FIGURES["cours_arcs"] = cours_arcs()


def fenetre():
    """Fenêtre : rectangle 1,2 m × 1,5 m surmonté d'un demi-disque de diamètre 1,2 m."""
    k = 1.6
    w, h = 1.2 * k, 1.5 * k
    r = w / 2
    s = [r"\fill[otSky] (0,0) -- (%s,0) -- (%s,%s) arc (0:180:%s) -- cycle;" % (f(w), f(w), f(h), f(r))]
    s.append(r"\draw[rep] (0,%s) -- (0,0) -- (%s,0) -- (%s,%s) arc (0:180:%s);" % (f(h), f(w), f(w), f(h), f(r)))
    s.append(seg((0, h), (w, h), "interieur"))
    s.append(droit((0, 0), (1, 0), (0, 1)))
    s.append(droit((w, 0), (0, 0), (w, 1)))
    s.append(texte((w / 2, -0.1), r"$1{,}2$ m", anchor="north"))
    s.append(texte((-0.12, h / 2), r"$1{,}5$ m", anchor="east"))
    s.append(texte((w + 0.12, h / 2), r"$1{,}5$ m", anchor="west"))
    s.append(texte((w / 2, h + r + 0.1), v(r"demi-cercle $\approx 1{,}884$ m"), anchor="south"))
    # légende du trait intérieur
    y = -0.8
    s.append(seg((-0.6, y), (0.0, y), "interieur"))
    s.append(texte((0.12, y), r"trait intérieur : ne compte pas", anchor="west", style="legende"))
    return tikz(s)


FIGURES["cours_fenetre"] = fenetre()


# ====================================================================== EXERCICES
# 3761 : carré de 7 cm et rectangle 9 cm × 4 cm
def ex3761(corrige):
    k = 0.34
    c = 7 * k
    s = []
    C = [(0, 0), (c, 0), (c, c), (0, c)]
    s += [remplir(C), poly(C, "rep" if corrige else "contour"), rect_droits(0, 0, c, c)]
    for p, q in zip(C, C[1:] + C[:1]):
        s.append(ticks(p, q, 1, VERT if corrige else NAVY))
    g = (c / 2, c / 2)
    if corrige:
        for p, q in zip(C, C[1:] + C[:1]):
            s.append(lcote(p, q, v(r"$7$ cm"), g, 0.22))
        s.append(texte((c / 2, -0.6), v(r"$P = 4 \times 7 = 28$ cm"), anchor="north"))
    else:
        s.append(lcote(C[0], C[1], r"$7$ cm", g, 0.22))
        s.append(texte(g, r"carré", style="legende"))
    x0, L, l = 0, 9 * k, 4 * k
    s = decale((L - c) / 2, l + 1.75, s)     # carré au-dessus du rectangle
    R = [(x0, 0), (x0 + L, 0), (x0 + L, l), (x0, l)]
    s += [remplir(R), poly(R, "rep" if corrige else "contour"), rect_droits(x0, 0, L, l)]
    g = (x0 + L / 2, l / 2)
    if corrige:
        s.append(lcote(R[0], R[1], v(r"$9$ cm"), g, 0.13))
        s.append(lcote(R[2], R[3], v(r"$9$ cm"), g, 0.13))
        s.append(lcote(R[1], R[2], v(r"$4$ cm"), g, 0.13))
        s.append(lcote(R[3], R[0], v(r"$4$ cm"), g, 0.13))
        s.append(texte((x0 + L / 2, -0.6), v(r"$P = 2 \times (9 + 4) = 26$ cm"), anchor="north"))
    else:
        s.append(lcote(R[0], R[1], r"$9$ cm", g, 0.13))
        s.append(lcote(R[1], R[2], r"$4$ cm", g, 0.13))
        s.append(texte(g, r"rectangle", style="legende"))
    return tikz(s)


FIGURES["ex3761_enonce"] = ex3761(False)
FIGURES["ex3761_corrige"] = ex3761(True)

# 3762 : le tour de l'assiette (D = 24 cm) déroulé
FIGURES["ex3762_corrige"] = deroule(24, 0.062, r"$24$ cm", r"$3{,}4$ cm",
                                    [r"tour de l'assiette : $75{,}4$ cm", r"$=$ $3 \times 24$ cm $+$ $3{,}4$ cm"])


# 3765 : cercles C1 (rayon 3 cm) et C2 (diamètre 7 cm)
def ex3765(corrige):
    k = 0.4
    r1, r2 = 3 * k, 3.5 * k
    O = (0, 0)
    I = (r1 + 1.25 + r2, 0)
    st = "rep" if corrige else "contour"
    s = [r"\fill[otSky] %s circle (%s);" % (P(O), f(r1)), r"\draw[%s] %s circle (%s);" % (st, P(O), f(r1))]
    M = (r1, 0)
    s.append(seg(O, M, "rayon"))
    s += [point(O), point(M)]
    s.append(texte(O, r"$O$", -90, 0.12))
    s.append(texte((r1 / 2 + 0.05, 0.1), r"$3$ cm", anchor="south"))
    s.append(texte(pol(O, r1, 135), r"$\mathcal{C}_1$", 135, 0.1))
    s += [r"\fill[otSky] %s circle (%s);" % (P(I), f(r2)), r"\draw[%s] %s circle (%s);" % (st, P(I), f(r2))]
    A, B = (I[0] - r2, 0), (I[0] + r2, 0)
    s.append(seg(A, B, "rayon"))
    s += [point(I), point(A), point(B)]
    s.append(texte(I, r"$I$", -90, 0.12))
    s.append(texte((I[0] - r2 / 2, 0.1), r"$7$ cm", anchor="south"))
    s.append(texte(pol(I, r2, 135), r"$\mathcal{C}_2$", 135, 0.1))
    if corrige:
        y = -r2 - 0.25
        s.append(texte((0, y), v(r"$D = 6$ cm") + r"\\" + v(r"$P \approx 18{,}84$ cm"), anchor="north", style="lab,align=center"))
        s.append(texte((I[0], y), v(r"$R = 3{,}5$ cm") + r"\\" + v(r"$P \approx 22{,}0$ cm"), anchor="north", style="lab,align=center"))
    return tikz(s)


FIGURES["ex3765_enonce"] = ex3765(False)
FIGURES["ex3765_corrige"] = ex3765(True)


# 3763 : carré de périmètre 34 cm, rectangle de périmètre 46 m et de longueur 14 m
def ex3763(corrige):
    s = []
    c = 8.5 * 0.28
    C = [(0, 0), (c, 0), (c, c), (0, c)]
    s += [remplir(C), poly(C, "contour")]
    if corrige:
        s.append(poly(C, "rep"))
    s.append(rect_droits(0, 0, c, c))
    for p, q in zip(C, C[1:] + C[:1]):
        s.append(ticks(p, q, 1, VERT if corrige else NAVY))
    g = (c / 2, c / 2)
    s.append(lcote(C[0], C[1], v(r"$8{,}5$ cm") if corrige else r"$?$", g, 0.22))
    s.append(texte(g, r"$P = 34$ cm"))
    s.append(texte((c / 2, c + 0.2), r"question 1", anchor="south", style="titre"))
    x0, L, l = 0, 14 * 0.24, 9 * 0.24
    s = decale((L - c) / 2, l + 1.45, s)     # question 1 au-dessus de la question 2
    R = [(x0, 0), (x0 + L, 0), (x0 + L, l), (x0, l)]
    s += [remplir(R), poly(R, "contour")]
    if corrige:
        s.append(seg(R[1], R[2], "rep"))
        s.append(seg(R[3], R[0], "rep"))
    s.append(rect_droits(x0, 0, L, l))
    g = (x0 + L / 2, l / 2)
    s.append(lcote(R[0], R[1], r"$14$ m", g, 0.13))
    s.append(lcote(R[1], R[2], v(r"$9$ m") if corrige else r"$?$", g, 0.13))
    if corrige:
        s.append(lcote(R[3], R[0], v(r"$9$ m"), g, 0.13))
    s.append(texte(g, r"$P = 46$ m"))
    s.append(texte((x0 + L / 2, l + 0.2), r"question 2", anchor="south", style="titre"))
    return tikz(s)


FIGURES["ex3763_enonce"] = ex3763(False)
FIGURES["ex3763_corrige"] = ex3763(True)


# nouveau-1 : demi-disque de diamètre 10 cm, quart de disque de rayon 4 cm
def exn1(corrige):
    k = 0.4
    r = 5 * k
    st = "rep" if corrige else "contour"
    s = [r"\fill[otSky] (0,0) arc (180:0:%s) -- cycle;" % f(r), r"\draw[%s] (0,0) arc (180:0:%s) -- cycle;" % (st, f(r))]
    A, B = (0, 0), (2 * r, 0)
    s += [point(A), point(B)]
    s.append(texte(A, r"$A$", 180, 0.12))
    s.append(texte(B, r"$B$", 0, 0.12))
    s.append(texte((r, -0.1), v(r"$10$ cm") if corrige else r"$10$ cm", anchor="north"))
    if corrige:
        s.append(texte((r, r + 0.1), v(r"$\approx 15{,}7$ cm"), anchor="south"))
        s.append(texte((r, -0.62), r"figure 1\\" + v(r"$P \approx 25{,}7$ cm"), anchor="north", style="lab,align=center"))
    else:
        s.append(texte((r, -0.62), r"figure 1", anchor="north", style="titre"))
    R = 4 * k
    s = decale(0, R + 1.95, s)               # figure 1 au-dessus de la figure 2
    x0 = r - R / 2
    O = (x0, 0)
    s.append(r"\fill[otSky] %s -- %s arc (0:90:%s) -- cycle;" % (P(O), P((x0 + R, 0)), f(R)))
    s.append(r"\draw[%s] %s -- %s arc (0:90:%s) -- cycle;" % (st, P(O), P((x0 + R, 0)), f(R)))
    s.append(droit(O, (x0 + 1, 0), (x0, 1), 0.2))
    s.append(point(O))
    s.append(texte(O, r"$O$", 225, 0.1))
    lab = v(r"$4$ cm") if corrige else r"$4$ cm"
    s.append(texte((x0 + R / 2, -0.1), lab, anchor="north"))
    s.append(texte((x0 - 0.12, R / 2), lab, anchor="east"))
    if corrige:
        s.append(texte(pol(O, R, 45), v(r"$\approx 6{,}28$ cm"), 45, 0.12))
        s.append(texte((x0 + R / 2, -0.62), r"figure 2\\" + v(r"$P \approx 14{,}28$ cm"), anchor="north", style="lab,align=center"))
    else:
        s.append(texte((x0 + R / 2, -0.62), r"figure 2", anchor="north", style="titre"))
    return tikz(s)


FIGURES["exn1_enonce"] = exn1(False)
FIGURES["exn1_corrige"] = exn1(True)


# 3764 : trois figures composées
def fig_carre_demi(x0, y0, k, corrige):
    c = 4 * k
    r = c / 2
    st = "rep" if corrige else "contour"
    s = [r"\fill[otSky] %s -- %s -- %s arc (0:180:%s) -- cycle;" % (P((x0, y0)), P((x0 + c, y0)), P((x0 + c, y0 + c)), f(r))]
    s.append(r"\draw[%s] %s -- %s -- %s -- %s arc (0:180:%s);" % (st, P((x0, y0 + c)), P((x0, y0)), P((x0 + c, y0)), P((x0 + c, y0 + c)), f(r)))
    s.append(seg((x0, y0 + c), (x0 + c, y0 + c), "interieur"))
    s.append(droit((x0, y0), (x0 + 1, y0), (x0, y0 + 1)))
    s.append(droit((x0 + c, y0), (x0, y0), (x0 + c, y0 + 1)))
    q = [(x0, y0), (x0 + c, y0), (x0 + c, y0 + c), (x0, y0 + c)]
    g = (x0 + c / 2, y0 + c / 2)
    for p1, p2 in [(q[0], q[1]), (q[1], q[2]), (q[3], q[0])]:
        s.append(ticks(p1, p2, 1, VERT if corrige else NAVY))
    if corrige:
        for p1, p2 in [(q[0], q[1]), (q[1], q[2]), (q[3], q[0])]:
            s.append(lcote(p1, p2, v(r"$4$ cm"), g, 0.22))
        s.append(texte((x0 + r, y0 + c + r + 0.1), v(r"$\approx 6{,}28$ cm"), anchor="south"))
    else:
        s.append(lcote(q[0], q[1], r"$4$ cm", g, 0.22))
    return s


def fig_stade(x0, y0, k, corrige):
    L, l = 10 * k, 6 * k
    r = l / 2
    st = "rep" if corrige else "contour"
    cont = r"%s -- %s arc (-90:90:%s) -- %s arc (90:270:%s) -- cycle" % (P((x0, y0)), P((x0 + L, y0)), f(r), P((x0, y0 + l)), f(r))
    s = [r"\fill[otSky] %s;" % cont, r"\draw[%s] %s;" % (st, cont)]
    s.append(seg((x0, y0), (x0, y0 + l), "interieur"))
    s.append(seg((x0 + L, y0), (x0 + L, y0 + l), "interieur"))
    if corrige:
        s.append(texte((x0 + L / 2, y0 - 0.1), v(r"$10$ cm"), anchor="north"))
        s.append(texte((x0 + L / 2, y0 + l + 0.1), v(r"$10$ cm"), anchor="south"))
    else:
        s.append(texte((x0 + L / 2, y0 - 0.1), r"$10$ cm", anchor="north"))
        s.append(texte((x0 + 0.12, y0 + r), r"$6$ cm", anchor="west"))
    return s


def fig_creux(x0, y0, k, corrige):
    L, H, d = 8 * k, 5 * k, 4 * k
    r = d / 2
    a, b = x0 + (L - d) / 2, x0 + (L + d) / 2
    st = "rep" if corrige else "contour"
    cont = r"%s -- %s -- %s -- %s arc (0:-180:%s) -- %s -- cycle" % (
        P((x0, y0)), P((x0 + L, y0)), P((x0 + L, y0 + H)), P((b, y0 + H)), f(r), P((x0, y0 + H)))
    s = [r"\fill[otSky] %s;" % cont, r"\draw[%s] %s;" % (st, cont)]
    s.append(rect_droits(x0, y0, L, H))
    g = (x0 + L / 2, y0 + H / 2 - 0.4)
    s.append(ticks((x0, y0 + H), (a, y0 + H), 1, VERT if corrige else NAVY))
    s.append(ticks((b, y0 + H), (x0 + L, y0 + H), 1, VERT if corrige else NAVY))
    if corrige:
        s.append(texte((x0 + L / 2, y0 - 0.1), v(r"$8$ cm"), anchor="north"))
        s.append(texte((x0 - 0.12, y0 + H / 2), v(r"$5$ cm"), anchor="east"))
        s.append(texte((x0 + L + 0.12, y0 + H / 2), v(r"$5$ cm"), anchor="west"))
        s.append(texte(((x0 + a) / 2, y0 + H + 0.1), v(r"$2$ cm"), anchor="south"))
        s.append(texte(((b + x0 + L) / 2, y0 + H + 0.1), v(r"$2$ cm"), anchor="south"))
        s.append(texte((x0 + L / 2, y0 + H - r - 0.1), v(r"$\approx 6{,}28$ cm"), anchor="north"))
    else:
        s.append(seg((a, y0 + H), (b, y0 + H), "interieur"))
        s.append(texte((x0 + L / 2, y0 + H + 0.1), r"$4$ cm", anchor="south"))
        s.append(texte((x0 + L / 2, y0 - 0.1), r"$8$ cm", anchor="north"))
        s.append(texte((x0 + L + 0.12, y0 + H / 2), r"$5$ cm", anchor="west"))
    return s


def ex3764_enonce():
    k = 0.4
    s = []
    # ligne du haut : figures 1 et 3 ; ligne du bas : figure 2
    y_haut = 3.6
    s += fig_carre_demi(0.3, y_haut, k, False)
    s.append(texte((0.3 + 2 * k, y_haut - 0.62), r"figure 1", anchor="north", style="titre"))
    s += fig_creux(3.0, y_haut, k, False)
    s.append(texte((3.0 + 4 * k, y_haut - 0.62), r"figure 3", anchor="north", style="titre"))
    s += fig_stade(1.4, 0, k, False)
    s.append(texte((1.4 + 5 * k, -0.62), r"figure 2", anchor="north", style="titre"))
    return tikz(s)


FIGURES["ex3764_enonce"] = ex3764_enonce()


def ex3764_corrige(n):
    k = 0.5
    if n == 1:
        s = fig_carre_demi(0, 0, k, True)
        s.append(texte((2 * k, -0.62), r"figure 1 : " + v(r"$P \approx 12 + 6{,}28 = 18{,}28$ cm"), anchor="north"))
    elif n == 2:
        k = 0.42
        s = fig_stade(0, 0, k, True)
        s.append(texte((5 * k, -0.62), r"deux demi-cercles : " + v(r"$3{,}14 \times 6 = 18{,}84$ cm"), anchor="north"))
        s.append(texte((5 * k, -1.2), r"figure 2 : " + v(r"$P \approx 20 + 18{,}84 = 38{,}84$ cm"), anchor="north"))
    else:
        s = fig_creux(0, 0, k, True)
        s.append(texte((4 * k, -0.62), r"figure 3 : " + v(r"$P \approx 18 + 4 + 6{,}28 = 28{,}28$ cm"), anchor="north"))
    return tikz(s)


FIGURES["ex3764_corrige1"] = ex3764_corrige(1)
FIGURES["ex3764_corrige2"] = ex3764_corrige(2)
FIGURES["ex3764_corrige3"] = ex3764_corrige(3)


# 3766 : enclos rectangle 30 m × 20 m + demi-disque de diamètre 20 m, entrée de 4 m
def ex3766(corrige):
    k = 0.115
    L, l = 30 * k, 20 * k
    r = l / 2
    e1, e2 = 10 * k, 14 * k
    st = "rep" if corrige else "contour"
    s = [r"\fill[otSky] (0,0) -- (%s,0) arc (-90:90:%s) -- (0,%s) -- cycle;" % (f(L), f(r), f(l))]
    s.append(r"\draw[%s] %s -- (0,0) -- (0,%s) -- (%s,%s) arc (90:-90:%s) -- %s;" % (
        st, P((e1, 0)), f(l), f(L), f(l), f(r), P((e2, 0))))
    s.append(seg((L, 0), (L, l), "interieur"))
    s.append(seg((e1, 0), (e2, 0), "ombre"))
    s.append(r"\fill[otNavy] %s circle (1.7pt) %s circle (1.7pt);" % (P((e1, 0)), P((e2, 0))))
    s.append(rect_droits(0, 0, L, l))
    s.append(texte(((e1 + e2) / 2, -0.1), r"entrée $4$ m", anchor="north"))
    if corrige:
        s.append(texte((L / 2, l + 0.1), v(r"$30$ m"), anchor="south"))
        s.append(texte((-0.12, l / 2), v(r"$20$ m"), anchor="east"))
        s.append(texte((L + r + 0.12, r), v(r"$\approx 31{,}4$ m"), anchor="west"))
        s.append(texte((L / 2 + 0.6, -0.65), v(r"grillage :") + r"\\" + v(r"$30 + 30 + 20 + 31{,}4 - 4 \approx 107{,}4$ m"),
                       anchor="north", style="lab,align=center"))
    else:
        s.append(texte((L / 2, l + 0.1), r"$30$ m", anchor="south"))
        s.append(texte((-0.12, l / 2), r"$20$ m", anchor="east"))
        s.append(texte((L / 2, l / 2 + 0.2), r"enclos", style="legende"))
        s.append(texte((L + 0.12, l / 2), r"$20$ m", anchor="west"))
    return tikz(s)


FIGURES["ex3766_enonce"] = ex3766(False)
FIGURES["ex3766_corrige"] = ex3766(True)


# 3767 : les cinq rectangles de périmètre 20 cm, quadrillés en carrés de 1 cm
def ex3767():
    k = 0.3
    s = []
    y = 0.0
    s.append(texte((0, 5 * k + 4 * k + 3 * k + 2 * k + 1 * k + 4 * 0.45 + 0.15),
                   r"chaque rectangle :\\" + v(r"$P = 2 \times (L + \ell) = 2 \times 10 = 20$ cm"),
                   anchor="south west", style="lab,align=left"))
    for l_, L_ in [(5, 5), (4, 6), (3, 7), (2, 8), (1, 9)]:
        w, h = L_ * k, l_ * k
        s.append(r"\fill[otSky] %s rectangle %s;" % (P((0, y)), P((w, y + h))))
        for i in range(1, L_):
            s.append(seg((i * k, y), (i * k, y + h), "rappel"))
        for j in range(1, l_):
            s.append(seg((0, y + j * k), (w, y + j * k), "rappel"))
        s.append(r"\draw[rep] %s rectangle %s;" % (P((0, y)), P((w, y + h))))
        s.append(texte((9 * k + 0.35, y + h / 2),
                       r"$%d \times %d$ : aire $%d$ cm²" % (l_, L_, L_ * l_), anchor="west"))
        y += h + 0.45
    return tikz(s)


FIGURES["ex3767_corrige"] = ex3767()


# nouveau-2 : roue de vélo de diamètre 70 cm
def roue(c, r, style="contour", rayons=True):
    s = [r"\fill[otSky] %s circle (%s);" % (P(c), f(r)), r"\draw[%s] %s circle (%s);" % (style, P(c), f(r))]
    s.append(r"\draw[%s] %s circle (%s);" % ("otNavy,line width=.5pt" if style == "contour" else "otMuted,line width=.5pt", P(c), f(r * 0.86)))
    if rayons:
        for a in range(0, 360, 45):
            s.append(seg(pol(c, 0.1, a), pol(c, r * 0.86, a), "otNavy!55,line width=.45pt"))
    s.append(r"\fill[otNavy] %s circle (1.8pt);" % P(c))
    return s


def exn2(corrige):
    k = 0.021
    d = 70 * k
    r = d / 2
    s = []
    if not corrige:
        s += roue((0, r), r)
        s.append(seg((-r - 0.6, 0), (r + 1.4, 0), "rappel"))
        x = r + 0.45
        s.append(r"\draw[rappel] %s -- %s %s -- %s;" % (P((0.1, d)), P((x + 0.08, d)), P((0.1, 0.0)), P((x + 0.08, 0))))
        s.append(r"\draw[coteF] %s -- %s;" % (P((x, 0)), P((x, d))))
        s.append(texte((x + 0.12, r), r"$70$ cm", anchor="west"))
        s.append(texte((0, -0.1), r"sol", anchor="north", style="legende"))
        return tikz(s)
    Lp = math.pi * d
    s += roue((0, r), r)
    s += roue((Lp, r), r, "ombre", rayons=False)
    s.append(seg((-r - 0.3, 0), (Lp + r + 0.3, 0), "rappel"))
    s.append(seg((0, 0), (Lp, 0), "rep"))
    s.append(r"\fill[otGreenDark] %s circle (1.8pt) %s circle (1.8pt);" % (P((0, 0)), P((Lp, 0))))
    s.append(r"\draw[roule] %s to[bend left=25] %s;" % (P((0.35, d + 0.2)), P((Lp - 0.35, d + 0.2))))
    s.append(texte((Lp / 2, d + 0.92), r"un tour de roue", anchor="south", style="legende"))
    s.append(texte((Lp / 2, -0.1), v(r"$\pi \times 70 \approx 3{,}14 \times 70 = 219{,}8$ cm"), anchor="north"))
    return tikz(s)


FIGURES["exn2_enonce"] = exn2(False)
FIGURES["exn2_corrige"] = exn2(True)


# 3760 : piste d'athlétisme (lignes droites de 85 m, demi-cercles de diamètre D)
def ex3760(corrige):
    k = 0.038
    L = 85 * k
    D = 73.6 * k
    r = D / 2
    b = 0.32   # largeur de la bande orange (piste)

    def stade(rr):
        return r"(0,%s) -- (%s,%s) arc (-90:90:%s) -- (0,%s) arc (90:270:%s) -- cycle" % (
            f(r - rr), f(L), f(r - rr), f(rr), f(r + rr), f(rr))
    s = [r"\fill[otOrange!45] %s;" % stade(r + b), r"\fill[otGreen!16] %s;" % stade(r)]
    s.append(r"\draw[otOrange!80!black,line width=.6pt] %s;" % stade(r + b))
    s.append(r"\draw[%s] %s;" % ("rep" if corrige else "contour", stade(r)))
    s.append(seg((0, 0), (0, D), "interieur"))
    s.append(seg((L, 0), (L, D), "interieur"))
    lab85 = v(r"$85$ m") if corrige else r"$85$ m"
    s.append(texte((L / 2, D + b + 0.1), lab85, anchor="south"))
    s.append(texte((L / 2, -b - 0.1), lab85, anchor="north"))
    s.append(texte((0.12, r), r"$D$", anchor="west"))
    s.append(texte((L / 2, r + 0.05), r"pelouse", style="legende"))
    if corrige:
        s.append(texte((L / 2, -b - 0.62), v(r"projet B : $85 + 85 + 3{,}14 \times 73{,}6 \approx 401{,}1$ m"), anchor="north"))
    else:
        s.append(texte((L / 2, -b - 0.62), r"bande orange : la piste\\on mesure le tour au bord intérieur", anchor="north", style="legende"))
    return tikz(s)


FIGURES["ex3760_enonce"] = ex3760(False)
FIGURES["ex3760_corrige"] = ex3760(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3763_q4():
    k = 0.25
    L, l = 11 * k, 5 * k
    R = [(0, 0), (L, 0), (L, l), (0, l)]
    s = [remplir(R), poly(R, "contour"), rect_droits(0, 0, L, l)]
    g = (L / 2, l / 2)
    s.append(lcote(R[0], R[1], r"$11$ cm", g, 0.13))
    s.append(lcote(R[1], R[2], r"$5$ cm", g, 0.13))
    s.append(texte(g, r"$P = 32$ cm"))
    s.append(texte((L / 2, l + 0.25), r"rectangle", anchor="south", style="titre"))
    c = 8 * k
    x0 = L + 1.6
    C = [(x0, 0), (x0 + c, 0), (x0 + c, c), (x0, c)]
    s += [remplir(C), poly(C, "rep"), rect_droits(x0, 0, c, c)]
    for p, q in zip(C, C[1:] + C[:1]):
        s.append(ticks(p, q, 1, VERT))
    gc = (x0 + c / 2, c / 2)
    s.append(lcote(C[0], C[1], v(r"$8$ cm"), gc, 0.22))
    s.append(texte((gc[0], c * 0.3), v(r"$P = 32$ cm")))
    s.append(texte((x0 + c / 2, c + 0.25), r"carré", anchor="south", style="titre"))
    s.append(texte((0, -0.75), v(r"même périmètre : $32 \div 4 = 8$ cm de côté"), anchor="north west"))
    return tikz(s)


def ex3760_q4():
    k = 0.038
    L = 85 * k
    D = 73.6 * k
    r = D / 2
    s = [r"\fill[otGreen!16] (0,0) rectangle (%s,%s);" % (f(L), f(D))]
    s.append(r"\draw[contour] (0,0) arc (270:90:%s);" % f(r))
    s.append(r"\draw[contour] (%s,0) arc (-90:90:%s);" % (f(L), f(r)))
    s.append(r"\draw[rep] (0,0) rectangle (%s,%s);" % (f(L), f(D)))
    s.append(rect_droits(0, 0, L, D))
    s.append(texte((L / 2, D + 0.1), v(r"$85$ m"), anchor="south"))
    s.append(texte((L / 2, -0.1), v(r"$85$ m"), anchor="north"))
    s.append(texte((L - 0.12, r), v(r"$73{,}6$ m"), anchor="east"))
    s.append(texte((L / 2 - 0.4, r), r"pelouse", style="legende"))
    s.append(texte((-r - 0.1, r), r"demi-cercle", anchor="east", style="legende"))
    s.append(texte((L / 2, -0.7), v(r"pelouse : $2 \times 85 + 2 \times 73{,}6 = 317{,}2$ m") + r"\\"
                   + r"piste : $2 \times 85 + 3{,}14 \times 73{,}6 \approx 401{,}1$ m\\"
                   + r"deux largeurs ($147{,}2$ m) $<$ deux demi-cercles ($\approx 231{,}1$ m)", anchor="north", style="lab,align=center"))
    return tikz(s)


FIGURES["ex3763_q4_corrige"] = ex3763_q4()
FIGURES["ex3760_q4_corrige"] = ex3760_q4()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
