# -*- coding: utf-8 -*-
"""Figures de la notion 247 (3e : géométrie dans l'espace), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Perspective cavalière (angle 30°, coefficient 0,6), arêtes cachées en pointillés,
hauteurs en orange, éléments de réponse (sections, longueurs cherchées) en vert.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  solide/.style={otNavy,line width=.9pt,line join=round},
  cache/.style={otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt},
  face/.style={fill=otSky},
  hauteur/.style={otOrange!85!black,line width=.75pt,dash pattern=on 3pt off 2pt},
  rep/.style={otGreenDark,line width=1.2pt,line join=round},
  repc/.style={otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt},
  donnee/.style={otOrange!85!black,line width=1.1pt},
  donneec/.style={otOrange!85!black,line width=1pt,dash pattern=on 3pt off 2pt},
}
"""

# 30/11 : 40° -> 30° (à 40°, l'arête du fond tombait sur la section du 2429 et la diagonale [AG] du cube frôlait C)
K, ALPHA = 0.6, math.radians(30)
CX, CY = K * math.cos(ALPHA), K * math.sin(ALPHA)


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def P(x, y, z, s=1.0):
    """Projection cavalière d'un point (x : largeur, y : profondeur, z : hauteur)."""
    return f"({f(s * (x + CX * y))},{f(s * (z + CY * y))})"


def Q(p):
    return f"({f(p[0])},{f(p[1])})"


def tikz(L, opts=""):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(L) + "\n\\end{tikzpicture}"


def lab(pt, txt, anchor, color="otInk"):
    return rf"\node[anchor={anchor},text={color},inner sep=2pt] at {pt} {{{txt}}};"


# ------------------------------------------------------------ pavé nommé ABCDEFGH
# A(0,0,0) B(L,0,0) C(L,0,H) D(0,0,H) E(0,W,0) F(L,W,0) G(L,W,H) H(0,W,H) ; E caché.
def pave_nomme(L, W, H, s=1.0, noms=True, cotes=None, eau=None, ancres=None):
    S = {"A": (0, 0, 0), "B": (L, 0, 0), "C": (L, 0, H), "D": (0, 0, H),
         "E": (0, W, 0), "F": (L, W, 0), "G": (L, W, H), "H": (0, W, H)}
    p = {k: P(*v, s=s) for k, v in S.items()}
    out = [rf"\fill[face] {p['A']} -- {p['B']} -- {p['F']} -- {p['G']} -- {p['H']} -- {p['D']} -- cycle;"]
    if eau is not None:
        e = eau
        out.append(rf"\fill[otSky!40!otGreen!30] {P(0,0,0,s)} -- {P(L,0,0,s)} -- {P(L,W,0,s)} -- {P(L,W,e,s)} -- {P(0,W,e,s)} -- {P(0,0,e,s)} -- cycle;")
        out.append(rf"\draw[otGreenDark,line width=.6pt] {P(0,0,e,s)} -- {P(L,0,e,s)} -- {P(L,W,e,s)};")
        out.append(rf"\draw[otGreenDark,line width=.5pt,dash pattern=on 2pt off 1.5pt] {P(L,W,e,s)} -- {P(0,W,e,s)} -- {P(0,0,e,s)};")
    out += [rf"\draw[cache] {p['A']} -- {p['E']} -- {p['F']} {p['E']} -- {p['H']};",
            rf"\draw[solide] {p['A']} -- {p['B']} -- {p['C']} -- {p['D']} -- cycle;",
            rf"\draw[solide] {p['B']} -- {p['F']} -- {p['G']} -- {p['H']} -- {p['D']} {p['C']} -- {p['G']};"]
    if noms:
        anc = {"A": "north east", "B": "north west", "C": "north west", "D": "east",
               "E": "north west", "F": "west", "G": "south west", "H": "south east"}
        if cotes and "BF" in cotes:
            anc["F"] = "south west"
        anc.update(ancres or {})
        for k, a in anc.items():
            out.append(lab(p[k], f"${k}$", a))
    if cotes:
        if "AB" in cotes:
            out.append(rf"\node[anchor=north,text=otInk] at {P(L/2,0,0,s)} [yshift=-{'11' if noms else '2'}pt] {{{cotes['AB']}}};")
        if "BF" in cotes:
            out.append(rf"\node[anchor=north west,text=otInk] at {P(L,W/2,0,s)} [xshift=1pt] {{{cotes['BF']}}};")
        if "FG" in cotes:
            out.append(rf"\node[anchor=west,text=otInk] at {P(L,W,H/2,s)} [xshift=2pt] {{{cotes['FG']}}};")
        if "AD" in cotes:
            out.append(rf"\node[anchor=east,text=otInk] at {P(0,0,H/2,s)} [xshift=-2pt] {{{cotes['AD']}}};")
    return out


# ------------------------------------------------------------ solides du cours (repris de la notion 239)
def pave(x0, w, h, d, la, lb, lc, titre=None):
    dx, dy = 0.55 * d, 0.4 * d
    A, B, C, D = (x0, 0), (x0 + w, 0), (x0 + w, h), (x0, h)
    E, F, G, H = (x0 + dx, dy), (x0 + w + dx, dy), (x0 + w + dx, h + dy), (x0 + dx, h + dy)
    L = [rf"\fill[face] {Q(A)} -- {Q(B)} -- {Q(F)} -- {Q(G)} -- {Q(H)} -- {Q(D)} -- cycle;",
         rf"\draw[cache] {Q(A)} -- {Q(E)} -- {Q(F)} {Q(E)} -- {Q(H)};",
         rf"\draw[solide] {Q(A)} -- {Q(B)} -- {Q(C)} -- {Q(D)} -- cycle;",
         rf"\draw[solide] {Q(B)} -- {Q(F)} -- {Q(G)} -- {Q(H)} -- {Q(D)} {Q(C)} -- {Q(G)};",
         rf"\node[anchor=north,text=otInk] at ({f(x0+w/2)},-0.05) {{{la}}};",
         rf"\node[anchor=north west,text=otInk] at ({f(x0+w+dx/2)},{f(dy/2)}) {{{lb}}};",
         rf"\node[anchor=east,text=otInk] at ({f(x0-0.05)},{f(h/2)}) {{{lc}}};"]
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(x0+(w+dx)/2)},{f(h+dy+0.25)}) {{{titre}}};")
    return L


def cylindre(xc, r, h, lr, lh, titre=None, y0=0.0, cote=True):
    ry = 0.32 * r
    a, b = y0, y0 + h
    L = [rf"\fill[face] ({f(xc-r)},{f(a)}) -- ({f(xc-r)},{f(b)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- ({f(xc+r)},{f(a)}) arc[start angle=0,end angle=-180,x radius={f(r)},y radius={f(ry)}] -- cycle;",
         rf"\fill[otSky!60!white] ({f(xc)},{f(b)}) ellipse[x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(xc)},{f(b)}) ellipse[x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(xc-r)},{f(b)}) -- ({f(xc-r)},{f(a)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- ({f(xc+r)},{f(b)});",
         rf"\draw[cache] ({f(xc+r)},{f(a)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];"]
    if lr:
        L += [rf"\draw[hauteur] ({f(xc)},{f(b)}) -- ({f(xc+r)},{f(b)});",
              rf"\fill[otNavy] ({f(xc)},{f(b)}) circle (1.6pt);",
              rf"\node[anchor=south,text=otInk] at ({f(xc+r/2)},{f(b+ry+0.05)}) {{{lr}}};"]
    if lh and cote:
        L += [rf"\draw[cote] ({f(xc+r+0.32)},{f(a)}) -- ({f(xc+r+0.32)},{f(b)});",
              rf"\node[anchor=west,text=otInk] at ({f(xc+r+0.4)},{f((a+b)/2)}) {{{lh}}};"]
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(xc)},{f(b+ry+0.6)}) {{{titre}}};")
    return L


def cone(xc, r, h, lr, lh, titre=None, diametre=False, yh=0.42):
    ry = 0.32 * r
    L = [rf"\fill[face] ({f(xc-r)},0) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- ({f(xc)},{f(h)}) -- cycle;",
         rf"\draw[cache] ({f(xc+r)},0) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[hauteur] ({f(xc)},{f(h)}) -- ({f(xc)},0);"]
    if diametre:
        L.append(rf"\draw[hauteur] ({f(xc-r)},0) -- ({f(xc+r)},0);")
    else:
        L.append(rf"\draw[hauteur] ({f(xc)},0) -- ({f(xc+r)},0);")
    L += [rf"\fill[otOrange!85!black] ({f(xc)},0) circle (1.5pt);",
          rf"\draw[solide] ({f(xc-r)},0) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- ({f(xc)},{f(h)}) -- cycle;"]
    if lr:
        L.append(rf"\node[anchor=north,text=otInk] at ({f(xc + (0 if diametre else r/2))},{f(-ry-0.05)}) {{{lr}}};")
    if lh:
        L.append(rf"\node[anchor=west,text=otOrange!75!black] at ({f(xc+0.06)},{f(h*yh)}) {{{lh}}};")
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(xc)},{f(h+0.2)}) {{{titre}}};")
    return L


def boule(xc, r, lr, titre=None, yc=None, centre=None):
    yc = r if yc is None else yc
    L = [rf"\fill[face] ({f(xc)},{f(yc)}) circle ({f(r)});",
         rf"\draw[cache] ({f(xc+r)},{f(yc)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(0.3*r)}];",
         rf"\draw[solide] ({f(xc-r)},{f(yc)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(0.3*r)}];",
         rf"\draw[solide] ({f(xc)},{f(yc)}) circle ({f(r)});",
         rf"\draw[hauteur] ({f(xc)},{f(yc)}) -- ({f(xc+r*0.866)},{f(yc+r*0.5)});",
         rf"\fill[otOrange!85!black] ({f(xc)},{f(yc)}) circle (1.5pt);",
         # plus haut que l'équateur dessiné en pointillés (l'étiquette le touchait)
         rf"\node[anchor=south east,text=otOrange!75!black] at ({f(xc+r*0.5)},{f(yc+r*0.42)}) {{{lr}}};"]
    if centre:
        # à gauche du centre : sous le centre, l'étiquette touchait l'équateur
        L.append(rf"\node[anchor=east,text=otInk] at ({f(xc-0.08)},{f(yc)}) {{{centre}}};")
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(xc)},{f(yc+r+0.2)}) {{{titre}}};")
    return L


FIGURES = {}

FIGURES["solides_droits"] = tikz(
    pave(0, 2.6, 1.6, 1.6, "$L$", "$\\ell$", "$h$", "Pavé droit")
    + cylindre(6.0, 0.95, 2.0, "$r$", "$h$", "Cylindre"))

FIGURES["solides_pointus"] = tikz(
    [r"\fill[face] (0,0) -- (2.2,0) -- (3.3,0.79) -- (1.65,3.2) -- cycle;",
       r"\draw[cache] (0,0) -- (1.1,0.79) -- (3.3,0.79) (1.1,0.79) -- (1.65,3.2);",
       r"\draw[hauteur] (1.65,3.2) -- (1.65,0.395);",
       r"\fill[otOrange!85!black] (1.65,0.395) circle (1.5pt);",
       r"\draw[solide] (0,0) -- (2.2,0) -- (3.3,0.79) -- (1.65,3.2) -- cycle (2.2,0) -- (1.65,3.2);",
       r"\node[anchor=north,text=otInk] at (1.1,-0.05) {base $\mathcal{B}$};",
       r"\node[anchor=east,text=otOrange!75!black] at (1.6,1.1) {$h$};",  # plus bas : « h » touchait l'arête cachée
       r"\node[anchor=south,text=otNavy,font=\bfseries] at (1.65,3.4) {Pyramide};"]
    + cone(4.9, 1.0, 2.6, "$r$", "$h$", "Cône")
    + boule(7.6, 1.0, "$r$", "Boule"))


# ------------------------------------------------------------ 2422 : pavé 8 × 5 × 3
FIGURES["pave_2422"] = tikz(pave_nomme(8, 5, 3, s=0.55, cotes={"AB": "$8$ cm", "BF": "$5$ cm", "FG": "$3$ cm"}))

# ------------------------------------------------------------ 2423 : cylindre r = 3, h = 10
FIGURES["cylindre_2423"] = tikz(cylindre(0, 1.2, 4.0, "$3$ cm", "$10$ cm"))

# ------------------------------------------------------------ 2425 : cône de diamètre 8, hauteur 9
FIGURES["cone_2425"] = tikz(cone(0, 1.6, 3.6, "$8$ cm", "$9$ cm", diametre=True, yh=0.25))  # « 9 cm » plus bas : il touchait le bord du cône

# ------------------------------------------------------------ 2426 : boule de rayon 3
FIGURES["boule_2426"] = tikz(boule(0, 1.6, "$3$ cm", centre="$O$"))


# ------------------------------------------------------------ pyramide SABCD
def pyramide_nommee(c, h, s, cotes=True, corrige=False, louvre=False):
    A, B, C, D = (0, 0, 0), (c, 0, 0), (c, c, 0), (0, c, 0)
    O, S, I = (c / 2, c / 2, 0), (c / 2, c / 2, h), (c / 2, 0, 0)
    p = {k: P(*v, s=s) for k, v in dict(A=A, B=B, C=C, D=D, O=O, S=S, I=I).items()}
    L = [rf"\fill[face] {p['A']} -- {p['B']} -- {p['C']} -- {p['S']} -- cycle;",
         rf"\draw[cache] {p['A']} -- {p['D']} -- {p['C']} {p['D']} -- {p['S']};",
         rf"\draw[hauteur] {p['S']} -- {p['O']};"]
    if louvre:
        L.append(rf"\draw[cache] {p['O']} -- {p['I']};")
        if corrige:
            L += [rf"\draw[repc] {p['O']} -- {p['I']};",
                  rf"\draw[repc] {p['S']} -- {p['O']};"]
    L += [rf"\fill[otOrange!85!black] {p['O']} circle (1.5pt);",
          rf"\draw[solide] {p['A']} -- {p['B']} -- {p['C']} -- {p['S']} -- cycle {p['B']} -- {p['S']};"]
    if louvre:
        L.append(rf"\draw[{'rep' if corrige else 'solide'}] {p['S']} -- {p['I']};")
        L.append(rf"\fill[otNavy] {p['I']} circle (1.4pt);")
    L += [lab(p["A"], "$A$", "north east"), lab(p["B"], "$B$", "north west"),
          # 30/11 : D au-dessus à gauche (à gauche, il touchait l'arête cachée [DA]) ; O à droite du point
          # (dessous, il touchait [AB] depuis la perspective à 30°)
          lab(p["C"], "$C$", "west"), lab(p["D"], "$D$", "south east"),
          lab(p["S"], "$S$", "south"), rf"\node[anchor=west,text=otInk,inner sep=2pt] at {p['O']} [xshift=2pt] {{$O$}};"]
    if louvre:
        L.append(lab(p["I"], "$I$", "north"))
    sx, sy = s * (c / 2 + CX * c / 2), s * (h + CY * c / 2)
    if cotes:
        L.append(rf"\node[anchor=north,text=otInk] at {P(c*0.78,0,0,s)} [yshift=-1pt] {{{cotes[0]}}};")
        L.append(rf"\node[anchor=south west,text=otOrange!75!black] at ({f(sx+0.45)},{f(sy-0.15)}) {{{cotes[1]}}};")
    if corrige and louvre:
        ox, oy = s * (c / 2 + CX * c / 2), s * (CY * c / 2)
        ix, iy = s * (c / 2), 0.0
        n = math.hypot(ix - ox, iy - oy)
        ux, uy = 0.2 * (ix - ox) / n, 0.2 * (iy - oy) / n
        L.append(rf"\draw[otGreenDark,line width=.6pt] ({f(ox)},{f(oy+0.2)}) -- ({f(ox+ux)},{f(oy+0.2+uy)}) -- ({f(ox+ux)},{f(oy+uy)});")
        L.append(rf"\node[anchor=south east,text=otGreenDark] at ({f(sx-0.45)},{f(sy-0.15)}) {{$SI \approx 27{{,}}8$ m}};")
    return L


FIGURES["pyramide_2424"] = tikz(pyramide_nommee(6, 9, 0.42, cotes=("$6$ cm", "$SO = 9$ cm")))
FIGURES["louvre_enonce"] = tikz(pyramide_nommee(35, 21.6, 0.12, cotes=("$35$ m", "$SO = 21{,}6$ m"), louvre=True))
FIGURES["louvre_corrige"] = tikz(pyramide_nommee(35, 21.6, 0.12, cotes=("$35$ m", "$SO = 21{,}6$ m"), louvre=True, corrige=True))


# ------------------------------------------------------------ nouveau-1 : pyramide 9 × 9, hauteur 12, coupée à SO' = 4
def pyramide_coupee(corrige):
    c, h, s, k = 9, 12, 0.36, 1 / 3
    A, B, C, D = (0, 0, 0), (c, 0, 0), (c, c, 0), (0, c, 0)
    O, S = (c / 2, c / 2, 0), (c / 2, c / 2, h)
    m = lambda X: tuple(S[i] + k * (X[i] - S[i]) for i in range(3))
    p = {n: P(*X, s=s) for n, X in dict(A=A, B=B, C=C, D=D, O=O, S=S).items()}
    q = {n: P(*m(X), s=s) for n, X in dict(A=A, B=B, C=C, D=D, O=O).items()}
    st, stc = ("rep", "repc") if corrige else ("donnee", "donneec")
    L = [rf"\fill[face] {p['A']} -- {p['B']} -- {p['C']} -- {p['S']} -- cycle;"]
    if corrige:
        L.append(rf"\fill[otGreen!30] {q['A']} -- {q['B']} -- {q['C']} -- {q['D']} -- cycle;")
    L += [rf"\draw[cache] {p['A']} -- {p['D']} -- {p['C']} {p['D']} -- {p['S']};",
          rf"\draw[hauteur] {p['S']} -- {p['O']};",
          rf"\fill[otOrange!85!black] {p['O']} circle (1.5pt);",
          rf"\fill[otOrange!85!black] {q['O']} circle (1.3pt);",
          rf"\draw[solide] {p['A']} -- {p['B']} -- {p['C']} -- {p['S']} -- cycle {p['B']} -- {p['S']};",
          rf"\draw[{st}] {q['A']} -- {q['B']} -- {q['C']};", rf"\draw[{stc}] {q['C']} -- {q['D']} -- {q['A']};",  # [C'D'] et [D'A'] cachés (30/11)
          lab(p["A"], "$A$", "north east"), lab(p["B"], "$B$", "north west"),
          lab(p["C"], "$C$", "west"), lab(p["D"], "$D$", "south east"),
          lab(p["S"], "$S$", "south"), lab(p["O"], "$O$", "north"),
          lab(q["A"], "$A'$", "east"),
          rf"\node[anchor=west,text=otInk,inner sep=2pt] at {q['B']} [xshift=2pt,yshift=-5pt] {{$B'$}};",
          rf"\node[anchor=north,text=otInk] at {P(c*0.5,0,0,s)} [yshift=-1pt] {{$9$ cm}};"]
    sx, sy = s * (c / 2 + CX * c / 2), s * (h + CY * c / 2)
    L.append(rf"\node[anchor=south west,text=otOrange!75!black,align=left] at ({f(sx+0.45)},{f(sy-0.55)}) {{$SO = 12$ cm\\$SO' = 4$ cm}};")
    if corrige:
        L.append(rf"\node[anchor=south east,text=otGreenDark,align=right] at ({f(sx-0.45)},{f(sy-0.55)}) {{$k = \frac{{1}}{{3}}$\\$A'B' = 3$ cm}};")
    return tikz(L)


FIGURES["pyramide_coupee_enonce"] = pyramide_coupee(False)
FIGURES["pyramide_coupee_corrige"] = pyramide_coupee(True)


# ------------------------------------------------------------ 2427 : patron du cube
def patron_cube(corrige):
    a = 1.1
    cases = {"B": (1, 3), "C": (1, 2), "D": (1, 1), "E": (1, 0), "A": (0, 2), "F": (2, 2)}
    coul = {"B": "otGreen!35", "D": "otGreen!35", "C": "otOrange!30", "E": "otOrange!30",
            "A": "otSky", "F": "otSky"}
    L = []
    for k, (i, j) in cases.items():
        fill = coul[k] if corrige else "otSky"
        L.append(rf"\fill[{fill}] ({f(i*a)},{f(j*a)}) rectangle ({f((i+1)*a)},{f((j+1)*a)});")
    for k, (i, j) in cases.items():
        L.append(rf"\draw[solide] ({f(i*a)},{f(j*a)}) rectangle ({f((i+1)*a)},{f((j+1)*a)});")
        L.append(rf"\node[text=otNavy,font=\bfseries\large] at ({f((i+.5)*a)},{f((j+.5)*a)}) {{{k}}};")
    L.append(rf"\node[anchor=west,text=otInk] at ({f(2*a)},{f(3.5*a)}) [xshift=2pt] {{côté $2$ cm}};")
    return tikz(L)


FIGURES["patron_cube_enonce"] = patron_cube(False)
FIGURES["patron_cube_corrige"] = patron_cube(True)


# ------------------------------------------------------------ 2428 : patron du cylindre r = 2, h = 5
def patron_cylindre(corrige):
    s = 0.42
    r, h = 2 * s, 5 * s
    Lr = 2 * math.pi * 2 * s
    L = [rf"\fill[face] (0,0) rectangle ({f(Lr)},{f(h)});",
         rf"\draw[solide] (0,0) rectangle ({f(Lr)},{f(h)});",
         rf"\fill[face] ({f(Lr/2)},{f(h+r)}) circle ({f(r)});",
         rf"\draw[solide] ({f(Lr/2)},{f(h+r)}) circle ({f(r)});",
         rf"\fill[face] ({f(Lr/2)},{f(-r)}) circle ({f(r)});",
         rf"\draw[solide] ({f(Lr/2)},{f(-r)}) circle ({f(r)});",
         rf"\draw[hauteur] ({f(Lr/2)},{f(h+r)}) -- ({f(Lr/2+r)},{f(h+r)});",
         rf"\fill[otNavy] ({f(Lr/2)},{f(h+r)}) circle (1.4pt);",
         rf"\node[anchor=south,text=otInk] at ({f(Lr/2+r/2)},{f(h+r)}) {{$2$ cm}};",
         rf"\draw[cote] ({f(Lr+0.3)},0) -- ({f(Lr+0.3)},{f(h)});",
         rf"\node[anchor=west,text=otInk] at ({f(Lr+0.38)},{f(h/2)}) {{$5$ cm}};",
         rf"\draw[otMuted!70,line width=.4pt] (0,-0.08) -- (0,{f(-2*r-0.4)}) ({f(Lr)},-0.08) -- ({f(Lr)},{f(-2*r-0.4)});",
         rf"\draw[cote] (0,{f(-2*r-0.3)}) -- ({f(Lr)},{f(-2*r-0.3)});"]
    if corrige:
        L.append(rf"\draw[rep] (0,0) -- ({f(Lr)},0);")
        L.append(rf"\node[anchor=north,text=otGreenDark] at ({f(Lr/2)},{f(-2*r-0.38)}) {{$L = 4\pi \approx 12{{,}}6$ cm}};")
    else:
        L.append(rf"\node[anchor=north,text=otInk] at ({f(Lr/2)},{f(-2*r-0.38)}) {{$L$}};")
    return tikz(L)


FIGURES["patron_cylindre_enonce"] = patron_cylindre(False)
FIGURES["patron_cylindre_corrige"] = patron_cylindre(True)


# ------------------------------------------------------------ 2429 : section d'un pavé 8 × 5 × 6 à 2 cm de la base
def section_pave(corrige):
    s, L_, W, H, z = 0.5, 8, 5, 6, 2
    out = pave_nomme(L_, W, H, s=s, cotes={"AB": "$8$ cm", "BF": "$5$ cm", "FG": "$6$ cm"})
    I, J, K_, Lp = P(0, 0, z, s), P(L_, 0, z, s), P(L_, W, z, s), P(0, W, z, s)
    st, stc = ("rep", "repc") if corrige else ("donnee", "donneec")
    if corrige:
        out.insert(1, rf"\fill[otGreen!30] {I} -- {J} -- {K_} -- {Lp} -- cycle;")
    # [KL] (face du fond) et [LI] (face de gauche) sont sur des faces cachées : pointillés (30/11)
    out += [rf"\draw[{st}] {I} -- {J} -- {K_};", rf"\draw[{stc}] {K_} -- {Lp} -- {I};",
            lab(I, "$I$", "east"), lab(J, "$J$", "south east"), lab(K_, "$K$", "west"), lab(Lp, "$L$", "south east"),
            rf"\draw[cote] {P(-1.4,0,0,s)} -- {P(-1.4,0,z,s)};",
            rf"\draw[otMuted!70,line width=.4pt] {P(-0.8,0,0,s)} -- {P(-1.6,0,0,s)} {P(-0.8,0,z,s)} -- {P(-1.6,0,z,s)};",
            rf"\node[anchor=east,text=otInk] at {P(-1.5,0,z/2,s)} {{$2$ cm}};"]
    if corrige:
        out.append(rf"\node[text=otGreenDark,font=\small] at {P(L_*0.42,W/2,z,s)} {{$40$ cm²}};")  # loin de « J » (30/11)
    return tikz(out)


FIGURES["section_pave_enonce"] = section_pave(False)
FIGURES["section_pave_corrige"] = section_pave(True)


# ------------------------------------------------------------ repère dans un pavé
def repere_pave(L_, W, H, pt, nom, s=0.62, axes=("x", "y", "z")):
    out = [rf"\fill[face] {P(0,0,0,s)} -- {P(L_,0,0,s)} -- {P(L_,W,0,s)} -- {P(L_,W,H,s)} -- {P(0,W,H,s)} -- {P(0,0,H,s)} -- cycle;"]
    # quadrillage léger de la base
    for i in range(1, L_):
        out.append(rf"\draw[otRule,line width=.4pt] {P(i,0,0,s)} -- {P(i,W,0,s)};")
    for j in range(1, W):
        out.append(rf"\draw[otRule,line width=.4pt] {P(0,j,0,s)} -- {P(L_,j,0,s)};")
    out += [rf"\draw[solide] {P(L_,0,0,s)} -- {P(L_,0,H,s)} -- {P(0,0,H,s)} (0,0) -- {P(L_,0,0,s)} -- {P(L_,W,0,s)} -- {P(L_,W,H,s)} -- {P(0,W,H,s)} -- {P(0,0,H,s)} {P(L_,0,H,s)} -- {P(L_,W,H,s)};",
            rf"\draw[cache] {P(0,W,0,s)} -- {P(L_,W,0,s)} {P(0,W,0,s)} -- {P(0,W,H,s)};",
            rf"\draw[solide,-{{Stealth[length=2mm]}}] (0,0) -- {P(L_+1.4,0,0,s)};",
            rf"\draw[solide,-{{Stealth[length=2mm]}}] (0,0) -- {P(0,W+1.6,0,s)};",
            rf"\draw[solide,-{{Stealth[length=2mm]}}] (0,0) -- {P(0,0,H+1.3,s)};",
            lab(P(L_ + 1.4, 0, 0, s), f"${axes[0]}$", "west"),
            lab(P(0, W + 1.6, 0, s), f"${axes[1]}$", "south east"),
            lab(P(0, 0, H + 1.3, s), f"${axes[2]}$", "east"),
            lab("(0,0)", "$O$", "north east")]
    for i in range(1, L_ + 1):
        out.append(rf"\node[anchor=north,text=otMuted,font=\otRegular\footnotesize] at {P(i,0,0,s)} {{{i}}};")
    for j in range(1, W + 1):
        out.append(rf"\node[anchor=south east,text=otMuted,font=\otRegular\footnotesize,inner sep=1.5pt] at {P(0,j,0,s)} {{{j}}};")
    for k in range(1, H + 1):
        out.append(rf"\node[anchor=east,text=otMuted,font=\otRegular\footnotesize] at {P(0,0,k,s)} {{{k}}};")
    x, y, z = pt
    out += [rf"\draw[otGreenDark,line width=.6pt,dash pattern=on 2pt off 1.5pt] {P(x,0,0,s)} -- {P(x,y,0,s)} -- {P(0,y,0,s)};",
            rf"\draw[otGreenDark,line width=.7pt,dash pattern=on 2pt off 1.5pt] {P(x,y,0,s)} -- {P(x,y,z,s)};",
            rf"\fill[otGreenDark] {P(x,y,0,s)} circle (1.3pt);",
            rf"\fill[otNavy] {P(x,y,z,s)} circle (1.8pt);",
            lab(P(x, y, z, s), nom, "south west", "otNavy")]
    return tikz(out)


FIGURES["repere_cours"] = repere_pave(5, 3, 4, (3, 2, 2), "$M$")
FIGURES["repere_2430"] = repere_pave(6, 4, 3, (2, 3, 1), "$P$")


# ------------------------------------------------------------ sphère et globe (projection orthogonale)
def proj_sphere(lat, lon, R, lon0=-25.0, el=18.0):
    """Point (lat, lon en degrés) → (x, y, profondeur). lon0 = longitude face à l'observateur."""
    la, lo = math.radians(lat), math.radians(lon - lon0)
    x = math.cos(la) * math.sin(lo)
    y = math.sin(la)
    z = math.cos(la) * math.cos(lo)
    e = math.radians(el)
    y2 = y * math.cos(e) - z * math.sin(e)
    z2 = y * math.sin(e) + z * math.cos(e)
    return R * x, R * y2, z2


def courbe(points, R, epais="solide", cache="cache"):
    """Trace une courbe sur la sphère : partie visible en trait plein, cachée en pointillés."""
    out, seg, vis = [], [], None
    for (x, y, d) in points:
        v = d >= 0
        if vis is None or v == vis:
            seg.append((x, y))
        else:
            seg.append((x, y))
            out.append((vis, seg))
            seg = [(x, y)]
        vis = v
    out.append((vis, seg))
    L = []
    for v, sg in out:
        if len(sg) > 1:
            L.append(rf"\draw[{epais if v else cache}] " + " -- ".join(Q(p) for p in sg) + ";")
    return L


K_GL = 0.32  # aplatissement de l'équateur


def meridien_a(lon, R, lon0):
    """Demi-axe horizontal du méridien : demi-ellipse centrée en O, de demi-axe vertical R,
    passant par les deux pôles et par son point de l'équateur (R sin φ ; −kR cos φ)."""
    k, ph = K_GL, math.radians(lon - lon0)
    return R * abs(math.sin(ph)) / math.sqrt(1 - (k * math.cos(ph)) ** 2)


def parallele(lat, R):
    """Parallèle : ellipse (centre (0 ; h), demi-axes ρ et kρ), tangente intérieurement au contour."""
    k, la = K_GL, math.radians(lat)
    return R * math.sqrt(1 - k * k) * math.sin(la), R * math.cos(la), K_GL * R * math.cos(la)


def sp(lat, lon, R, lon0):
    """Globe « façon manuel » : pôles en haut et en bas du contour, équateur et parallèles en
    ellipses (moitié avant en trait plein), méridiens de face en demi-ellipses d'un pôle à l'autre.
    Le point (lat, lon) est l'intersection exacte de son méridien et de son parallèle.
    Renvoie (x, y, visibilité)."""
    k, ph = K_GL, math.radians(lon - lon0)
    c, s = math.cos(ph), math.sin(ph)
    if lat >= 90:
        return 0.0, R, 1.0
    if lat <= -90:
        return 0.0, -R, 1.0
    if lat == 0:
        return R * s, -k * R * c, c
    h, rho, b = parallele(lat, R)
    sg = 1.0 if s >= 0 else -1.0
    t0 = -90.0 if c >= 0 else 90.0          # avant : on part du bas du parallèle ; arrière : du haut
    a = meridien_a(lon, R, lon0)
    pt = lambda t: (rho * math.cos(math.radians(t)), h + b * math.sin(math.radians(t)))
    if a < 1e-9:
        x, y = pt(t0)
        return 0.0, y, c
    F = lambda t: (pt(t)[0] / a) ** 2 + (pt(t)[1] / R) ** 2 - 1
    lo_, hi_ = t0, 0.0
    if F(hi_) < 0:                            # pas d'intersection sur ce quart (cas extrême, non utilisé)
        return R * math.cos(math.radians(lat)) * s, h - b * c, c
    for _ in range(60):
        m = (lo_ + hi_) / 2
        if F(m) < 0:
            lo_ = m
        else:
            hi_ = m
    x, y = pt((lo_ + hi_) / 2)
    return sg * x, y, c


def demi_ellipse(cx, cy, rx, ry, t0, t1, style):
    if rx < 1e-6:
        return rf"\draw[{style}] ({f(cx)},{f(cy + ry * math.sin(math.radians(t0)))}) -- ({f(cx)},{f(cy + ry * math.sin(math.radians(t1)))});"
    x0, y0 = cx + rx * math.cos(math.radians(t0)), cy + ry * math.sin(math.radians(t0))
    return rf"\draw[{style}] ({f(x0)},{f(y0)}) arc[start angle={t0},end angle={t1},x radius={f(rx)},y radius={f(ry)}];"


def trace_parallele(lat, R, plein, cache):
    h, rho, b = parallele(lat, R)
    return [demi_ellipse(0, h, rho, b, 0, 180, cache), demi_ellipse(0, h, rho, b, 180, 360, plein)]


def trace_meridien(lon, R, lon0, plein, cache):
    ph = math.radians(lon - lon0)
    a = meridien_a(lon, R, lon0)
    sty = plein if math.cos(ph) >= 0 else cache
    return [demi_ellipse(0, 0, a, R, -90, 90, sty) if math.sin(ph) >= 0 else demi_ellipse(0, 0, a, R, 270, 90, sty)]


def pt_label(lat, lon, R, lon0, nom, sp_, sm, color="otGreenDark", d=0.36, ang=None):
    """Étiquette d'un point de la sphère placée dans le quadrant (sp_ : +1 est / -1 ouest,
    sm : +1 nord / -1 sud) entre son parallèle et son méridien."""
    x, y, _ = sp(lat, lon, R, lon0)
    a, b = sp(lat, lon + 4, R, lon0), sp(lat, lon - 4, R, lon0)
    c, e = sp(min(lat + 4, 90), lon, R, lon0), sp(max(lat - 4, -90), lon, R, lon0)
    dp = (a[0] - b[0], a[1] - b[1]); n = math.hypot(*dp); dp = (dp[0] / n, dp[1] / n)
    dm = (c[0] - e[0], c[1] - e[1]); n = math.hypot(*dm); dm = (dm[0] / n, dm[1] / n)
    v = (sp_ * dp[0] + sm * dm[0], sp_ * dp[1] + sm * dm[1]); n = math.hypot(*v); v = (v[0] / n, v[1] / n)
    if ang is not None:  # direction imposée (étiquette loin des traits)
        v = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
    return [rf"\fill[{color}] {Q((x, y))} circle (1.8pt);",
            rf"\node[text={color},inner sep=1pt] at {Q((x + d * v[0], y + d * v[1]))} {{{nom}}};"]


def globe(R, lon0, points=(), meridiens=(), paralleles=(), arc=None, legendes=True):
    L = [rf"\fill[face] (0,0) circle ({f(R)});"]
    leger, legerc = "otNavy!55,line width=.6pt", "otNavy!55,line width=.5pt,dash pattern=on 2pt off 2pt"
    for lo in meridiens:
        L += trace_meridien(lo, R, lon0, leger, legerc)
    for la in paralleles:
        L += trace_parallele(la, R, leger, legerc)
    L += trace_parallele(0, R, "otNavy,line width=1pt", "otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt")
    L += trace_meridien(0, R, lon0, "otOrange!85!black,line width=1pt",
                        "otOrange!85!black,line width=.6pt,dash pattern=on 2.5pt off 2pt")
    if arc:
        la, a, b = arc
        L += courbe([sp(la, lo, R, lon0) for lo in range(a, b + 1)], R, "otGreenDark,line width=2.2pt", "otGreenDark,line width=1.2pt")
    L.append(rf"\draw[solide] (0,0) circle ({f(R)});")
    L += [rf"\fill[otNavy] (0,{f(R)}) circle (1.7pt);",
          rf"\node[anchor=south,text=otNavy,font=\small] at (0,{f(R)}) [yshift=2pt] {{pôle Nord}};",
          rf"\fill[otNavy] (0,{f(-R)}) circle (1.7pt);",
          rf"\node[anchor=north,text=otNavy,font=\small] at (0,{f(-R)}) [yshift=-2pt] {{pôle Sud}};",
          rf"\fill[otNavy] (0,0) circle (1.3pt);"]
    if legendes:
        e = sp(0, lon0 - 62, R, lon0)
        L += [rf"\node[anchor=north east,text=otNavy,font=\small] at ({f(-0.72*R)},{f(-0.8*R)}) {{équateur}};",
              rf"\draw[otNavy,line width=.4pt] ({f(-0.74*R)},{f(-0.82*R)}) -- {Q(e[:2])};"]
        g = sp(58, 0, R, lon0)
        L += [rf"\node[anchor=south west,text=otOrange!75!black,font=\small,align=left] at ({f(0.62*R)},{f(0.86*R)}) {{méridien de\\Greenwich}};",
              rf"\draw[otOrange!75!black,line width=.4pt] ({f(0.64*R)},{f(0.88*R)}) -- {Q(g[:2])};"]
    for p in points:
        L += pt_label(*p[:2], R, lon0, *p[2:])
    return L


def globe_cours():
    R, lon0, la, lo = 2.3, -10.0, 40, 40
    L = globe(R, lon0, meridiens=[lo])
    M, Mq, G0 = sp(la, lo, R, lon0), sp(0, lo, R, lon0), sp(0, 0, R, lon0)
    L.append(rf"\draw[otMuted,line width=.5pt] (0,0) -- {Q(G0[:2])} (0,0) -- {Q(Mq[:2])} (0,0) -- {Q(M[:2])};")
    r1, r2 = 1.45, 1.6
    arc_lo = [sp(0, t, r1, lon0) for t in range(0, lo + 1, 2)]
    arc_la = [sp(t, lo, r2, lon0) for t in range(0, la + 1, 2)]
    L.append(rf"\draw[otGreenDark,line width=1.1pt] " + " -- ".join(Q(p[:2]) for p in arc_lo) + ";")
    L.append(rf"\draw[otGreenDark,line width=1.1pt] " + " -- ".join(Q(p[:2]) for p in arc_la) + ";")
    mlo, mla = arc_lo[len(arc_lo) // 2], arc_la[len(arc_la) // 2]
    L += [rf"\node[anchor=west,text=otGreenDark,font=\small] at ({f(1.1*R)},{f(0.2*R)}) {{latitude}};",
          rf"\draw[otGreenDark,line width=.4pt] ({f(1.1*R)},{f(0.2*R)}) -- {Q(mla[:2])};",
          rf"\node[anchor=west,text=otGreenDark,font=\small] at ({f(0.92*R)},{f(-0.62*R)}) {{longitude}};",
          rf"\draw[otGreenDark,line width=.4pt] ({f(0.92*R)},{f(-0.6*R)}) -- {Q(mlo[:2])};",
          rf"\node[anchor=north east,text=otInk,inner sep=1.5pt] at (0,0) {{$O$}};"]
    L += pt_label(la, lo, R, lon0, "$M$", 1, 1, color="otNavy", d=0.3, ang=170)
    return tikz(L)


FIGURES["globe_cours"] = globe_cours()
FIGURES["globe_2431"] = tikz(globe(2.3, -15.0, points=[(35, 20, "$A$", 1, 1), (35, -50, "$B$", -1, 1), (-35, 20, "$C$", 1, 1)],
                                   meridiens=[20, -50], paralleles=[35, -35]))
FIGURES["globe_2440_enonce"] = tikz(globe(2.3, -5.0, points=[(0, 10, "$V_1$", 1, 1), (0, -20, "$V_2$", -1, 1)]))
FIGURES["globe_2440_corrige"] = tikz(globe(2.3, -5.0, points=[(0, 10, "$V_1$", 1, 1), (0, -20, "$V_2$", -1, 1)], arc=(0, -20, 10)))


# ------------------------------------------------------------ section d'une sphère (cours, 2432)
def section_sphere(R, d, labels, corrige, s=0.42):
    Rs = R * s
    r = math.sqrt(R * R - d * d) * s
    ds = d * s * math.sqrt(1 - 0.3 ** 2)  # vraie projection (sin e = 0,3) : la section reste DANS la boule
    ry = 0.3 * r
    sty = "otGreenDark,line width=1.1pt" if corrige else "otNavy,line width=.9pt"
    styc = "otGreenDark,line width=.8pt,dash pattern=on 2.5pt off 2pt" if corrige else "cache"
    L = [rf"\fill[face] (0,0) circle ({f(Rs)});"]
    if corrige:
        L.append(rf"\fill[otGreen!30] (0,{f(ds)}) ellipse[x radius={f(r)},y radius={f(ry)}];")
    L += [rf"\draw[{styc}] ({f(r)},{f(ds)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
          rf"\draw[{sty}] ({f(-r)},{f(ds)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}];",
          rf"\draw[solide] (0,0) circle ({f(Rs)});",
          rf"\draw[hauteur] (0,0) -- (0,{f(ds)});",
          rf"\draw[otNavy,line width=.75pt] (0,0) -- ({f(r)},{f(ds)});",
          rf"\draw[{'rep' if corrige else 'otNavy,line width=.75pt'}] (0,{f(ds)}) -- ({f(r)},{f(ds)});",
          rf"\draw[otNavy,line width=.5pt] (0.17,{f(ds)}) -- (0.17,{f(ds-0.17)}) -- (0,{f(ds-0.17)});",
          rf"\fill[otNavy] (0,0) circle (1.4pt);", rf"\fill[otNavy] (0,{f(ds)}) circle (1.4pt);",
          rf"\fill[otNavy] ({f(r)},{f(ds)}) circle (1.4pt);",
          lab("(0,0)", labels["O"], "north"),
          lab(f"(0,{f(ds)})", labels["H"], "south east"),
          lab(f"({f(r)},{f(ds)})", labels["M"], "west"),
          # 30/11 : plus bas (à mi-hauteur, « 3 cm » touchait le bas de l'ellipse)
          rf"\node[anchor=east,text=otOrange!75!black] at (0,{f(ds*0.34)}) [xshift=-1pt] {{{labels['d']}}};",
          rf"\node[anchor=north west,text=otInk] at ({f(r*0.55)},{f(ds*0.55)}) [xshift=1pt] {{{labels['R']}}};"]
    if corrige and labels.get("r"):
        L.append(rf"\node[anchor=north,text=otGreenDark] at ({f(r*0.42)},{f(ds)}) [yshift=-1pt] {{{labels['r']}}};")
    return tikz(L)


FIGURES["section_sphere_cours"] = section_sphere(5, 3, {"O": "$O$", "H": "$H$", "M": "$M$", "d": "$d$", "R": "$R$", "r": "$r$"}, True, s=0.42)
FIGURES["section_sphere_enonce"] = section_sphere(5, 3, {"O": "$O$", "H": "$H$", "M": "$M$", "d": "$3$ cm", "R": "$5$ cm"}, False, s=0.48)
FIGURES["section_sphere_corrige"] = section_sphere(5, 3, {"O": "$O$", "H": "$H$", "M": "$M$", "d": "$3$ cm", "R": "$5$ cm", "r": "$4$ cm"}, True, s=0.48)


# ------------------------------------------------------------ sections du cours : pavé, cylindre ; pyramide, cône
def sections_cours_1():
    L = []
    # pavé (petit, sans noms) coupé parallèlement à la base
    s, a, b, c, z = 0.42, 6, 4, 5, 2.2
    pts = [P(0, 0, z, s), P(a, 0, z, s), P(a, b, z, s), P(0, b, z, s)]
    L += [rf"\fill[face] {P(0,0,0,s)} -- {P(a,0,0,s)} -- {P(a,b,0,s)} -- {P(a,b,c,s)} -- {P(0,b,c,s)} -- {P(0,0,c,s)} -- cycle;",
          rf"\fill[otGreen!30] {pts[0]} -- {pts[1]} -- {pts[2]} -- {pts[3]} -- cycle;",
          rf"\draw[cache] {P(0,0,0,s)} -- {P(0,b,0,s)} -- {P(a,b,0,s)} {P(0,b,0,s)} -- {P(0,b,c,s)};",
          rf"\draw[solide] {P(0,0,0,s)} -- {P(a,0,0,s)} -- {P(a,0,c,s)} -- {P(0,0,c,s)} -- cycle {P(a,0,0,s)} -- {P(a,b,0,s)} -- {P(a,b,c,s)} -- {P(0,b,c,s)} -- {P(0,0,c,s)} {P(a,0,c,s)} -- {P(a,b,c,s)};",
          # face de gauche cachée : le côté de la section posé dessus est en pointillés (30/11)
          rf"\draw[rep] {pts[0]} -- {pts[1]} -- {pts[2]};",
          rf"\draw[repc] {pts[2]} -- {pts[3]} -- {pts[0]};",
          rf"\node[anchor=north,text=otNavy,font=\small,align=center] at {P(a/2,0,0,s)} [yshift=-2pt] {{rectangle identique\\à la base}};"]
    # cylindre coupé parallèlement à la base
    xc, r, h, z = 5.3, 0.95, 2.2, 1.2
    L += cylindre(xc, r, h, None, None)
    ry = 0.32 * r
    L += [rf"\fill[otGreen!30] ({f(xc)},{f(z)}) ellipse[x radius={f(r)},y radius={f(ry)}];",
          rf"\draw[rep] ({f(xc-r)},{f(z)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}];",
          rf"\draw[repc] ({f(xc+r)},{f(z)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
          rf"\node[anchor=north,text=otNavy,font=\small,align=center] at ({f(xc)},{f(-ry)}) [yshift=-2pt] {{disque de même\\rayon que la base}};"]
    return tikz(L)


def sections_cours_2():
    L = []
    # pyramide à base carrée coupée parallèlement à la base
    c, h, s, k = 6, 7, 0.42, 0.5
    A, B, C, D = (0, 0, 0), (c, 0, 0), (c, c, 0), (0, c, 0)
    S = (c / 2, c / 2, h)
    m = lambda X: tuple(S[i] + k * (X[i] - S[i]) for i in range(3))
    pA, pB, pC, pD, pS = (P(*X, s=s) for X in (A, B, C, D, S))
    qA, qB, qC, qD = (P(*m(X), s=s) for X in (A, B, C, D))
    L += [rf"\fill[face] {pA} -- {pB} -- {pC} -- {pS} -- cycle;",
          rf"\fill[otGreen!30] {qA} -- {qB} -- {qC} -- {qD} -- cycle;",
          rf"\draw[cache] {pA} -- {pD} -- {pC} {pD} -- {pS};",
          rf"\draw[solide] {pA} -- {pB} -- {pC} -- {pS} -- cycle {pB} -- {pS};",
          rf"\draw[rep] {qA} -- {qB} -- {qC};", rf"\draw[repc] {qC} -- {qD} -- {qA};",  # faces SCD et SDA cachées (30/11)
          rf"\node[anchor=north,text=otNavy,font=\small,align=center] at {P(c/2,0,0,s)} [yshift=-2pt] {{réduction\\de la base}};"]
    # cône coupé parallèlement à la base
    xc, r, h2 = 5.6, 1.15, 2.9
    L += cone(xc, r, h2, None, None)
    z = h2 * 0.5
    r2 = r * 0.5
    ry = 0.32 * r2
    L += [rf"\fill[otGreen!30] ({f(xc)},{f(z)}) ellipse[x radius={f(r2)},y radius={f(ry)}];",
          rf"\draw[rep] ({f(xc-r2)},{f(z)}) arc[start angle=180,end angle=360,x radius={f(r2)},y radius={f(ry)}];",
          rf"\draw[repc] ({f(xc+r2)},{f(z)}) arc[start angle=0,end angle=180,x radius={f(r2)},y radius={f(ry)}];",
          rf"\node[anchor=north,text=otNavy,font=\small,align=center] at ({f(xc)},{f(-0.32*r)}) [yshift=-2pt] {{disque, réduction\\de la base}};"]
    return tikz(L)


FIGURES["sections_pave_cylindre"] = sections_cours_1()
FIGURES["sections_pyramide_cone"] = sections_cours_2()


# ------------------------------------------------------------ 2433 : réservoir (cylindre + demi-boule)
def reservoir():
    r, h = 1.3, 2.6
    ry = 0.32 * r
    L = [rf"\fill[face] ({f(-r)},0) -- ({f(-r)},{f(h)}) arc[start angle=180,end angle=0,radius={f(r)}] -- ({f(r)},0) arc[start angle=0,end angle=-180,x radius={f(r)},y radius={f(ry)}] -- cycle;",
         rf"\draw[cache] ({f(r)},0) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[cache] ({f(r)},{f(h)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide,line width=.6pt] ({f(-r)},{f(h)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(-r)},0) -- ({f(-r)},{f(h)}) arc[start angle=180,end angle=0,radius={f(r)}] -- ({f(r)},0);",
         rf"\draw[solide] ({f(-r)},0) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[hauteur] (0,0) -- ({f(r)},0);", rf"\fill[otNavy] (0,0) circle (1.4pt);",
         rf"\node[anchor=north,text=otInk] at ({f(r/2)},{f(-ry)}) {{$1$ m}};",
         rf"\draw[cote] ({f(r+0.32)},0) -- ({f(r+0.32)},{f(h)});",
         rf"\node[anchor=west,text=otInk] at ({f(r+0.4)},{f(h/2)}) {{$2$ m}};",
         rf"\node[text=otNavy,font=\small] at (0,{f(h+0.78)}) {{demi-boule}};",
         rf"\node[text=otNavy,font=\small] at (0,{f(h/2)}) {{cylindre}};"]
    return tikz(L)


FIGURES["reservoir_2433"] = reservoir()


# ------------------------------------------------------------ 2434 : boule creusée
FIGURES["cavite_2434"] = tikz([
    r"\fill[face] (0,0) circle (2.4);",
    r"\draw[cache] (2.4,0) arc[start angle=0,end angle=180,x radius=2.4,y radius=0.72];",
    r"\draw[solide,line width=.6pt] (-2.4,0) arc[start angle=180,end angle=360,x radius=2.4,y radius=0.72];",
    r"\draw[solide] (0,0) circle (2.4);",
    r"\fill[white] (-0.95,0.6) circle (0.96);",
    r"\draw[cache] (-0.95,0.6) circle (0.96);",
    r"\draw[hauteur] (0,0) -- (2.078,-1.2);", r"\fill[otNavy] (0,0) circle (1.4pt);",
    r"\node[anchor=north east,text=otInk] at (1.75,-1.12) {$5$ cm};",
    r"\draw[hauteur] (-0.95,0.6) -- (-1.91,0.6);", r"\fill[otNavy] (-0.95,0.6) circle (1.3pt);",
    r"\node[anchor=south,text=otInk] at (-1.43,0.63) {$2$ cm};",
    r"\node[anchor=north,text=otMuted,font=\small] at (-0.95,0.4) {cavité};",
    r"\node[anchor=south west,text=otInk,inner sep=1.5pt] at (0.06,0.06) {$O$};",  # au-dessus à droite : il touchait la cavité
])


# ------------------------------------------------------------ 2435 : cône coupé à mi-hauteur
def cone_coupe(corrige):
    r, h = 1.5, 3.6
    # la hauteur 12 cm a sa propre cote (S → base) : posée sur l'axe, elle semblait mesurer la moitié basse
    L = cone(0, r, h, "$6$ cm", None)
    z, r2 = h / 2, r / 2
    ry = 0.32 * r2
    if corrige:
        L += [rf"\fill[otGreen!30] (0,{f(z)}) ellipse[x radius={f(r2)},y radius={f(ry)}];",
              rf"\draw[rep] ({f(-r2)},{f(z)}) arc[start angle=180,end angle=360,x radius={f(r2)},y radius={f(ry)}];",
              rf"\draw[repc] ({f(r2)},{f(z)}) arc[start angle=0,end angle=180,x radius={f(r2)},y radius={f(ry)}];",
              rf"\draw[rep] ({f(-r2)},{f(z)}) -- (0,{f(z)});",
              rf"\node[anchor=east,text=otGreenDark] at ({f(-r2)},{f(z)}) [xshift=-3pt] {{$3$ cm}};"]
    else:
        L += [rf"\draw[donnee] ({f(-r2)},{f(z)}) arc[start angle=180,end angle=360,x radius={f(r2)},y radius={f(ry)}];",
              rf"\draw[donneec] ({f(r2)},{f(z)}) arc[start angle=0,end angle=180,x radius={f(r2)},y radius={f(ry)}];"]
    L += [rf"\node[anchor=south west,text=otInk] at (0,{f(h)}) [xshift=1pt] {{$S$}};",
          rf"\draw[cote] ({f(r+0.35)},{f(z)}) -- ({f(r+0.35)},{f(h)});",
          rf"\node[anchor=west,text=otInk] at ({f(r+0.43)},{f(z+h/4)}) {{$6$ cm}};",
          rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(r2+0.1)},{f(z)}) -- ({f(r+0.45)},{f(z)});",
          rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] (0.12,{f(h)}) -- ({f(r+1.45)},{f(h)});",
          rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(r+0.1)},0) -- ({f(r+1.45)},0);",
          rf"\draw[cote] ({f(r+1.35)},0) -- ({f(r+1.35)},{f(h)});",
          rf"\node[anchor=west,text=otOrange!75!black] at ({f(r+1.43)},{f(h/2)}) {{$12$ cm}};"]
    return tikz(L)


FIGURES["cone_coupe_enonce"] = cone_coupe(False)
FIGURES["cone_coupe_corrige"] = cone_coupe(True)


# ------------------------------------------------------------ 2436 : silo (cylindre sur cône, pointe en bas)
def silo():
    r, hc, hk = 1.2, 3.2, 0.8
    ry = 0.32 * r
    top = hk + hc
    # 30/11 : les génératrices du cône (pointe en bas, vue d'au-dessus) sont TANGENTES à l'ellipse du bas ;
    # tracées depuis ses extrémités, elles laissaient l'ellipse déborder du cône des deux côtés.
    # Contact en (± r cos t ; hk + ry sin t) avec sin t = -ry / hk.
    st = -ry / hk
    tR = math.degrees(math.asin(st))          # point de contact à droite (≈ -29°)
    tL = 180 - tR                             # à gauche (≈ 209°)
    xt, yt = r * math.cos(math.radians(tR)), hk + ry * st
    E = lambda: f"x radius={f(r)},y radius={f(ry)}"
    L = [rf"\fill[face] (0,0) -- ({f(-xt)},{f(yt)}) arc[start angle={f(tL)},end angle=180,{E()}] -- ({f(-r)},{f(top)}) "
         rf"arc[start angle=180,end angle=360,{E()}] -- ({f(r)},{f(hk)}) arc[start angle=0,end angle={f(tR)},{E()}] -- cycle;",
         rf"\fill[otSky!60!white] (0,{f(top)}) ellipse[{E()}];",
         rf"\draw[solide] (0,{f(top)}) ellipse[{E()}];",
         rf"\draw[cache] ({f(r)},{f(hk)}) arc[start angle=0,end angle=180,{E()}];",
         rf"\draw[solide,line width=.6pt] ({f(-r)},{f(hk)}) arc[start angle=180,end angle=360,{E()}];",
         rf"\draw[solide] ({f(-r)},{f(top)}) -- ({f(-r)},{f(hk)}) arc[start angle=180,end angle={f(tL)},{E()}] -- (0,0) -- "
         rf"({f(xt)},{f(yt)}) arc[start angle={f(tR)},end angle=0,{E()}] -- ({f(r)},{f(top)});",
         rf"\draw[hauteur] (0,{f(top)}) -- ({f(r)},{f(top)});", rf"\fill[otNavy] (0,{f(top)}) circle (1.4pt);",
         rf"\node[anchor=south,text=otInk] at ({f(r/2)},{f(top+ry)}) {{$3$ m}};",
         rf"\draw[cote] ({f(r+0.32)},{f(hk)}) -- ({f(r+0.32)},{f(top)});",
         rf"\node[anchor=west,text=otInk] at ({f(r+0.4)},{f(hk+hc/2)}) {{$8$ m}};",
         rf"\draw[cote] ({f(r+0.32)},0) -- ({f(r+0.32)},{f(hk)});",
         rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] (0.1,0) -- ({f(r+0.42)},0);",
         rf"\node[anchor=west,text=otInk] at ({f(r+0.4)},{f(hk/2)}) {{$2$ m}};"]
    return tikz(L)


FIGURES["silo_2436"] = silo()


# ------------------------------------------------------------ 2437 : cube, diagonales [AF] et [AG]
def cube(corrige):
    a, s = 6, 0.5
    # « C » au-dessus à gauche du sommet : en dessous, la diagonale [AG] le touchait
    out = pave_nomme(a, a, a, s=s, cotes={"AB": "$6$ cm"}, ancres={"C": "south east"})
    A, F, G = P(0, 0, 0, s), P(a, a, 0, s), P(a, a, a, s)
    if corrige:
        out.insert(1, rf"\fill[otGreen!25] {A} -- {F} -- {G} -- cycle;")
        out += [rf"\draw[repc] {A} -- {F};", rf"\draw[repc] {A} -- {G};", rf"\draw[rep] {F} -- {G};",
                rf"\draw[otGreenDark,line width=.6pt] {P(a,a,0.55,s)} -- {P(a-0.55*0.7071,a-0.55*0.7071,0.55,s)} -- {P(a-0.55*0.7071,a-0.55*0.7071,0,s)};",
                rf"\node[text=otGreenDark,inner sep=.5pt] at ({f(0.82*s*a)},{f(0.08*s*a)}) {{$6\sqrt{{2}}$}};"]
    else:
        out += [rf"\draw[donneec] {A} -- {F};", rf"\draw[donneec] {A} -- {G};"]
    return tikz(out)


FIGURES["cube_enonce"] = cube(False)
FIGURES["cube_corrige"] = cube(True)


# ------------------------------------------------------------ 2438 : cornet (cône pointe en bas + demi-boule)
def cornet():
    r, h = 1.2, 4.0
    ry = 0.32 * r
    L = [rf"\fill[otOrange!25] (0,0) -- ({f(-r)},{f(h)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- cycle;",
         rf"\fill[face] ({f(-r)},{f(h)}) arc[start angle=180,end angle=0,radius={f(r)}] arc[start angle=0,end angle=-180,x radius={f(r)},y radius={f(ry)}] -- cycle;",
         rf"\draw[cache] ({f(r)},{f(h)}) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(-r)},{f(h)}) arc[start angle=180,end angle=0,radius={f(r)}];",
         rf"\draw[solide] ({f(-r)},{f(h)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(-r)},{f(h)}) -- (0,0) -- ({f(r)},{f(h)});",
         rf"\draw[hauteur] (0,{f(h)}) -- ({f(r)},{f(h)});", rf"\fill[otNavy] (0,{f(h)}) circle (1.4pt);",
         rf"\node[anchor=west,text=otInk] at ({f(r)},{f(h)}) [xshift=2pt] {{$3$ cm}};",
         rf"\draw[cote] ({f(-r-0.32)},0) -- ({f(-r-0.32)},{f(h)});",
         rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] (-0.1,0) -- ({f(-r-0.42)},0);",
         rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(-r-0.1)},{f(h)}) -- ({f(-r-0.42)},{f(h)});",
         rf"\node[anchor=east,text=otInk] at ({f(-r-0.4)},{f(h/2)}) {{$10$ cm}};"]
    return tikz(L)


FIGURES["cornet_2438"] = cornet()


# ------------------------------------------------------------ 2441 : verre conique r = 4, h = 12, liquide 10 cm
def verre(corrige):
    s = 0.33
    R, H, hl = 4 * s, 12 * s, 10 * s
    rl = R * hl / H
    ry = 0.3 * R
    L = [rf"\fill[otGreen!25] ({f(-rl)},{f(hl)}) -- (0,0) -- ({f(rl)},{f(hl)}) arc[start angle=0,end angle=-180,x radius={f(rl)},y radius={f(0.3*rl)}] -- cycle;",
         rf"\fill[otGreen!40] (0,{f(hl)}) ellipse[x radius={f(rl)},y radius={f(0.3*rl)}];",
         rf"\draw[otGreenDark,line width=.7pt] (0,{f(hl)}) ellipse[x radius={f(rl)},y radius={f(0.3*rl)}];",
         rf"\draw[solide] (0,{f(H)}) ellipse[x radius={f(R)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(-R)},{f(H)}) -- (0,0) -- ({f(R)},{f(H)});",
         rf"\draw[hauteur] (0,{f(H)}) -- ({f(R)},{f(H)});",
         rf"\fill[otNavy] (0,{f(H)}) circle (1.5pt);",
         rf"\node[anchor=south,text=otInk] at ({f(R/2)},{f(H+ry+0.02)}) {{$4$ cm}};",
         rf"\draw[cote] ({f(R+0.5)},0) -- ({f(R+0.5)},{f(H)});",
         rf"\node[anchor=west,text=otInk] at ({f(R+0.58)},{f(H*0.6)}) {{$12$ cm}};",
         rf"\draw[cote] ({f(-R-0.4)},0) -- ({f(-R-0.4)},{f(hl)});",
         rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(-R-0.5)},{f(hl)}) -- ({f(-rl-0.1)},{f(hl)});",
         rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(-R-0.5)},0) -- (-0.1,0);",
         rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(R+0.6)},0) -- (0.1,0);",
         rf"\node[anchor=east,text=otInk] at ({f(-R-0.48)},{f(hl/2)}) {{$10$ cm}};"]
    if corrige:
        L.append(rf"\draw[rep] (0,{f(hl)}) -- ({f(rl)},{f(hl)});")
        L.append(rf"\node[anchor=north,text=otGreenDark] at (0,{f(hl-0.3*rl)}) [yshift=-2pt] {{$\frac{{10}}{{3}}$ cm}};")
    return tikz(L)


FIGURES["verre_enonce"] = verre(False)
FIGURES["verre_corrige"] = verre(True)


# ------------------------------------------------------------ 2442 : aquarium 80 × 40 × 50, eau sur 45 cm
FIGURES["aquarium_2442"] = tikz(pave_nomme(80, 40, 50, s=0.065, noms=False, eau=45,
                                           cotes={"AB": "$80$ cm", "BF": "$40$ cm", "FG": "$50$ cm"})
                                + [rf"\draw[cote] {P(-6,0,0,0.065)} -- {P(-6,0,45,0.065)};",
                                   rf"\node[anchor=east,text=otGreenDark] at {P(-6.5,0,22.5,0.065)} {{$45$ cm}};"])


# ------------------------------------------------------------------ reprise des schémas (17/11)
# cours III : le cône de l'exemple (r = 4 cm, h = 9 cm)
FIGURES["cours_cone_volume"] = tikz(cone(0, 1.6, 3.6, "$4$ cm", "$9$ cm")
                                    + [r"\node[anchor=west,text=otGreenDark,align=left] at (2.0,1.7) {$V = \dfrac{\pi \times 4^2 \times 9}{3}$\\[4pt]$= 48\pi \approx 150{,}8$ cm³};"])


def cone_mi_hauteur():
    r, h = 1.5, 3.4
    L = cone(0, r, h, None, None)
    rs, ys = r / 2, h / 2
    L += [r"\fill[otGreen!35] (%s,%s) arc[start angle=180,end angle=360,x radius=%s,y radius=%s] -- (0,%s) -- cycle;" % (f(-rs), f(ys), f(rs), f(.32 * rs), f(h)),
          # moitié avant en trait plein, moitié arrière (cachée par le petit cône) en pointillés (30/11)
          r"\draw[otGreenDark,line width=1pt] (%s,%s) arc[start angle=180,end angle=360,x radius=%s,y radius=%s];" % (f(-rs), f(ys), f(rs), f(.32 * rs)),
          r"\draw[repc] (%s,%s) arc[start angle=0,end angle=180,x radius=%s,y radius=%s];" % (f(rs), f(ys), f(rs), f(.32 * rs)),
          r"\draw[otGreenDark,line width=1.1pt] (%s,%s) -- (0,%s) -- (%s,%s);" % (f(-rs), f(ys), f(h), f(rs), f(ys)),
          r"\node[anchor=west,text=otGreenDark,align=left] at (%s,%s) {petit cône : rapport $k = \dfrac{1}{2}$};" % (f(rs + .2), f(ys + .55)),
          r"\node[anchor=west,text=otInk,align=left] at (%s,%s) {rayon $\div 2$, aire de base $\div 4$,\\volume $\div 8$};" % (f(r + .25), f(.35)),
          r"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 2pt] (%s,%s) -- (%s,%s);" % (f(-r - .3), f(ys), f(-rs - .05), f(ys)),
          r"\node[anchor=east,text=otMuted,font=\small] at (%s,%s) {mi-hauteur};" % (f(-r - .35), f(ys))]
    return tikz(L)


FIGURES["cours_cone_mi_hauteur"] = cone_mi_hauteur()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
ORANGE = "otOrange!85!black"


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *corps, r"\end{tikzpicture}"])


def _chaine(lignes, fleches=True, dy=1.45, larg=6.6):
    """Cadres empilés (étapes d'un calcul) reliés ou non par des flèches."""
    s = []
    for k, (txt, c) in enumerate(lignes):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk,align=center,minimum width=%scm] (b%d) at (0,%s) {%s};"
                 % (c, f(larg), k, f(-k * dy), txt))
        if fleches and k:
            s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (b%d.south) -- (b%d.north);" % (k - 1, k))
    return _tz(*s)


def _barres(n, reste, txt_plein, txt_reste, legende, w=.9, h=.55, gap=.12, coul="otGreenDark"):
    """n cases ; la dernière remplie à « reste » (fraction)."""
    s = []
    for i in range(n):
        x = i * (w + gap)
        fr = 1 if i < n - 1 else reste
        s.append(r"\fill[%s!25] (%s,0) rectangle (%s,%s);" % (coul, f(x), f(x + w * fr), f(h)))
        s.append(r"\draw[%s,line width=.7pt] (%s,0) rectangle (%s,%s);" % (coul, f(x), f(x + w), f(h)))
        t = txt_plein if i < n - 1 else txt_reste
        if t:
            s.append(r"\node[text=otInk,font=\otRegular\fontsize{8.5}{10}\selectfont] at (%s,%s) {%s};" % (f(x + w / 2), f(h / 2), t))
    s.append(r"\node[anchor=north,text=otInk] at (%s,-.15) {%s};" % (f((n * (w + gap) - gap) / 2), legende))
    return _tz(*s)


# --- 2422 Q2 : trois couches de 40 cm³
def _tr2422_q2():
    s, L_, W, H = .55, 8, 5, 3
    out = pave_nomme(L_, W, H, s=s, noms=False, cotes={"AB": "$8$ cm", "BF": "$5$ cm", "FG": "$3$ cm"})
    for z in (1, 2):
        out.append(r"\draw[otNavy!45,line width=.5pt] %s -- %s -- %s;" % (P(0, 0, z, s), P(L_, 0, z, s), P(L_, W, z, s)))
    out.append(r"\node[anchor=north,text=otInk,align=center] at %s [yshift=-20pt] {$3$ couches de $8 \times 5 = 40$ cm$^3$\\$V = 3 \times 40 = 120$ cm$^3$};"
               % P(L_ / 2, 0, 0, s))
    return tikz(out)


FIGURES["tr2422_q2"] = _tr2422_q2()


# --- 2422 Q4 : les trois faces différentes, chacune en double
def _tr2422_q4():
    u = .32
    faces = [("$ABCD$", 8, 3, 24, "otNavy"), ("$ABFE$", 8, 5, 40, "otGreenDark"), ("$BFGC$", 5, 3, 15, ORANGE)]
    s, x = [], 0
    for nom, a, b, aire, c in faces:
        s.append(r"\draw[%s,line width=.9pt,fill=%s!12] (%s,0) rectangle (%s,%s);" % (c, c, f(x), f(x + a * u), f(b * u)))
        s.append(r"\node[text=%s] at (%s,%s) {$%d$ cm²};" % (c, f(x + a * u / 2), f(b * u / 2), aire))
        s.append(r"\node[anchor=north,text=otInk] at (%s,-.1) {%s : $%d \times %d$};" % (f(x + a * u / 2), nom, a, b))
        x += a * u + .5
    s.append(r"\node[anchor=north,text=otInk] at (%s,-.7) {chaque face a sa face opposée : $2 \times (24 + 40 + 15) = 158$ cm²};" % f((x - .5) / 2))
    return _tz(*s)


FIGURES["tr2422_q4"] = _tr2422_q4()


# --- 2423 Q2 : aire de la base × hauteur
FIGURES["tr2423_q2"] = tikz(cylindre(0, 1.2, 4.0, "$3$ cm", "$10$ cm") + [
    r"\node[anchor=north,text=otInk] at (0,-.6) {$V = \mathcal{B} \times h = 9\pi \times 10 = 90\pi$ cm$^3$};"])


# --- 2423 Q5 : doubler la hauteur, doubler le rayon
FIGURES["tr2423_q5"] = tikz(cylindre(0, .55, 1.1, None, None) + cylindre(2.2, .55, 2.2, None, None) + cylindre(4.8, 1.1, 1.1, None, None) + [
    r"\node[anchor=north,text=otInk,align=center] at (0,-.55) {départ\\$V$};",
    r"\node[anchor=north,text=otInk,align=center] at (2.2,-.55) {hauteur $\times 2$\\$V \times 2$};",
    r"\node[anchor=north,text=otInk,align=center] at (4.8,-.55) {rayon $\times 2$\\$V \times 2^2 = V \times 4$};"])


# --- 2424 Q4 : la pyramide, tiers du pavé
def _tr2424_q4():
    w, h, d = 2.4, 3.6, 2.4  # 30/11 : 9 / 6 = 1,5 (la hauteur valait 3,0 : pas à l'échelle)
    L = pave(0, w, h, d, "$6$ cm", "$6$ cm", "$9$ cm")
    dx, dy = .55 * d, .4 * d
    S = ((w + dx) / 2, h + dy / 2)
    L.insert(1, r"\fill[otGreen!22] %s -- %s -- %s -- %s -- cycle;" % (Q((0, 0)), Q((w, 0)), Q((w + dx, dy)), Q(S)))
    L.append(r"\draw[rep] %s -- %s -- %s %s -- %s;" % (Q((0, 0)), Q(S), Q((w, 0)), Q(S), Q((w + dx, dy))))
    L.append(r"\draw[repc] %s -- %s;" % (Q((dx, dy)), Q(S)))
    L.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.6) {pavé : $36 \times 9 = 324$ cm$^3$\\pyramide : $324 \div 3 = 108$ cm$^3$, le tiers};" % f((w + dx) / 2))
    return tikz(L)


FIGURES["tr2424_q4"] = _tr2424_q4()


# --- 2425 Q5 : le cône dans le cylindre de même base et de même hauteur
FIGURES["tr2425_q5"] = tikz(cylindre(0, 1.4, 3.2, "$4$ cm", "$9$ cm") + [
    r"\draw[rep] (-1.4,0) -- (0,3.2) -- (1.4,0);",
    r"\node[anchor=north,text=otInk,align=center] at (0,-.65) {cylindre : $\pi \times 4^2 \times 9 = 144\pi$ cm$^3$\\cône : $144\pi \div 3 = 48\pi$ cm$^3$};"])


# --- 2426 Q4 : rayon × 2
FIGURES["tr2426_q4"] = tikz(boule(0, 1.0, "$3$ cm") + boule(3.6, 2.0, "$6$ cm") + [
    r"\node[anchor=north,text=otInk,align=center] at (0,-.15) {volume $V$\\aire $\mathcal{A}$};",
    r"\node[anchor=north,text=otGreenDark,align=center] at (3.6,-.15) {volume $V \times 2^3 = V \times 8$\\aire $\mathcal{A} \times 2^2 = \mathcal{A} \times 4$};"])


# --- 2427 Q4 : six faces de 4 cm²
def _tr2427_q4():
    L = pave(0, 2.0, 2.0, 2.0, "$2$ cm", "$2$ cm", "$2$ cm")
    L.insert(1, r"\fill[otGreen!28] (0,0) rectangle (2.0,2.0);")
    L.append(r"\node[text=otGreenDark,font=\otRegular\fontsize{9}{10}\selectfont] at (.53,1.45) {$4$ cm²};")
    L.append(r"\node[anchor=north,text=otInk] at (1.3,-.55) {$6$ faces de $2 \times 2 = 4$ cm² : $6 \times 4 = 24$ cm²};")
    return tikz(L)


FIGURES["tr2427_q4"] = _tr2427_q4()


# --- 2428 Q4 : le patron et ses aires
def _tr2428_q4():
    u = .4
    Lr, hr, r = 4 * math.pi * u, 5 * u, 2 * u
    xm = Lr / 2
    s = [r"\draw[otNavy,line width=.9pt,fill=otSky] (0,0) rectangle (%s,%s);" % (f(Lr), f(hr)),
         r"\node[text=otNavy] at (%s,%s) {$4\pi \times 5 = 20\pi$ cm²};" % (f(xm), f(hr / 2))]
    for yc in (hr + r, -r):
        s.append(r"\draw[otGreenDark,line width=.9pt,fill=otGreen!16] (%s,%s) circle (%s);" % (f(xm), f(yc), f(r)))
        s.append(r"\node[text=otGreenDark] at (%s,%s) {$4\pi$};" % (f(xm), f(yc)))
    s.append(r"\node[anchor=north,text=otInk] at (%s,%s) {aire totale $= 20\pi + 2 \times 4\pi = 28\pi \approx 88{,}0$ cm²};" % (f(xm), f(-2 * r - .15)))
    return _tz(*s)


FIGURES["tr2428_q4"] = _tr2428_q4()


# --- 2429 Q4 : les deux morceaux
def _tr2429_q4():
    w, d = 3.2, 2.0
    dx = .55 * d
    L = pave(0, w, .8, d, "$8$ cm", "$5$ cm", "$2$ cm")
    L += [r"\begin{scope}[yshift=1.95cm]"] + pave(0, w, 1.6, d, "", "", "$4$ cm") + [r"\end{scope}"]
    L.append(r"\node[anchor=west,text=otGreenDark] at (%s,.95) {$8 \times 5 \times 2 = 80$ cm$^3$};" % f(w + dx + .35))
    L.append(r"\node[anchor=west,text=otGreenDark] at (%s,3.1) {$8 \times 5 \times 4 = 160$ cm$^3$};" % f(w + dx + .35))
    return tikz(L)


FIGURES["tr2429_q4"] = _tr2429_q4()


# --- 2431 Q2 : écart de longitude, de part et d'autre de Greenwich
def _tr2431_q2():
    u = .06
    xB, x0, xA = -50 * u, 0, 20 * u
    s = [r"\draw[otMuted,line width=.7pt] (%s,0) -- (%s,0);" % (f(xB - .6), f(xA + .6)),
         r"\draw[otNavy,line width=1.1pt] (0,-.18) -- (0,.18);"]
    for x, t in ((xB, r"$50^\circ$ O"), (x0, r"$0^\circ$"), (xA, r"$20^\circ$ E")):
        s.append(r"\node[anchor=north,text=otInk] at (%s,-.22) {%s};" % (f(x), t))
    s.append(r"\node[anchor=north,text=otMuted,font=\otRegular\fontsize{8.5}{10}\selectfont] at (0,-.72) {Greenwich};")
    for x, n in ((xB, "B"), (xA, "A")):
        s.append(r"\fill[otGreenDark] (%s,0) circle (2.2pt);" % f(x))
        s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.12) {$%s$};" % (f(x), n))
    s.append(r"\draw[cote] (%s,.95) -- (0,.95) node[midway,coteTexte]{$50^\circ$};" % f(xB))
    s.append(r"\draw[cote] (0,.95) -- (%s,.95) node[midway,coteTexte]{$20^\circ$};" % f(xA))
    s.append(r"\draw[otMuted!70,line width=.4pt] (%s,.5) -- (%s,1.1) (0,.25) -- (0,1.1) (%s,.5) -- (%s,1.1);" % (f(xB), f(xB), f(xA), f(xA)))
    s.append(r"\node[anchor=north,text=otInk] at (%s,-1.2) {écart de longitude : $50 + 20 = 70^\circ$};" % f((xB + xA) / 2))
    return _tz(*s)


FIGURES["tr2431_q2"] = _tr2431_q2()


# --- 2431 Q4 : écart de latitude, de part et d'autre de l'équateur
def _tr2431_q4():
    R = 1.6
    s = [r"\draw[otNavy,line width=.9pt,fill=otSky] (0,0) circle (%s);" % f(R),
         r"\draw[otNavy,line width=.7pt,dash pattern=on 3pt off 2pt] (%s,0) -- (%s,0);" % (f(-R), f(R)),
         r"\node[anchor=west,text=otNavy] at (%s,0) {équateur};" % f(R + .55),
         r"\draw[otGreenDark,line width=1.8pt] (0:%s) arc (0:35:%s);" % (f(R), f(R)),
         r"\draw[otGreenDark,line width=1.8pt] (-35:%s) arc (-35:0:%s);" % (f(R), f(R)),
         r"\draw[otNavy,line width=.6pt] (0,0) -- (35:%s) (0,0) -- (-35:%s);" % (f(R), f(R)),
         r"\fill[otNavy] (0,0) circle (1.6pt);",
         r"\node[anchor=west,text=otGreenDark] at (17.5:%s) {$35^\circ$};" % f(R + .12),
         r"\node[anchor=west,text=otGreenDark] at (-17.5:%s) {$35^\circ$};" % f(R + .12),
         r"\fill[otGreenDark] (35:%s) circle (2.2pt);" % f(R),
         r"\fill[otGreenDark] (-35:%s) circle (2.2pt);" % f(R),
         r"\node[anchor=south west,text=otGreenDark] at (35:%s) {$A$ ($35^\circ$ N)};" % f(R + .05),
         r"\node[anchor=north west,text=otGreenDark] at (-35:%s) {$C$ ($35^\circ$ S)};" % f(R + .05),
         r"\node[anchor=south,text=otMuted] at (0,%s) {pôle Nord};" % f(R + .08),
         r"\node[anchor=north,text=otMuted] at (0,%s) {pôle Sud};" % f(-R - .08),
         r"\node[anchor=north,text=otInk] at (.6,%s) {écart de latitude : $35 + 35 = 70^\circ$};" % f(-R - .6)]
    return _tz(*s)


FIGURES["tr2431_q4"] = _tr2431_q4()


# --- 2432 Q5 : couper à 4 cm du centre
def _tr2432_q5():
    s = .6
    Rs, r, ds = 5 * s, 3 * s, 4 * s * math.sqrt(1 - .3 ** 2)
    ry = .3 * r
    u = (r / math.hypot(r, ds), ds / math.hypot(r, ds))
    L = [r"\fill[face] (0,0) circle (%s);" % f(Rs),
         r"\fill[otGreen!30] (0,%s) ellipse[x radius=%s,y radius=%s];" % (f(ds), f(r), f(ry)),
         r"\draw[otGreenDark,line width=.8pt,dash pattern=on 2.5pt off 2pt] (%s,%s) arc[start angle=0,end angle=180,x radius=%s,y radius=%s];" % (f(r), f(ds), f(r), f(ry)),
         r"\draw[otGreenDark,line width=1.1pt] (%s,%s) arc[start angle=180,end angle=360,x radius=%s,y radius=%s];" % (f(-r), f(ds), f(r), f(ry)),
         r"\draw[solide] (0,0) circle (%s);" % f(Rs),
         r"\draw[hauteur] (0,0) -- (0,%s);" % f(ds),
         r"\draw[otNavy,line width=.75pt] (0,0) -- (%s,%s);" % (f(r), f(ds)),
         r"\draw[rep] (0,%s) -- (%s,%s);" % (f(ds), f(r), f(ds)),
         r"\draw[otNavy,line width=.5pt] (0.17,%s) -- (0.17,%s) -- (0,%s);" % (f(ds), f(ds - .17), f(ds - .17)),
         r"\fill[otNavy] (0,0) circle (1.4pt);", r"\fill[otNavy] (0,%s) circle (1.4pt);" % f(ds),
         r"\fill[otNavy] (%s,%s) circle (1.4pt);" % (f(r), f(ds)),
         lab("(0,0)", "$O$", "north"),
         lab("(-.06,%s)" % f(ds), "$H$", "south east"),
         lab("(%s,%s)" % (f(r + .12 * u[0]), f(ds + .12 * u[1])), "$M$", "south west"),
         r"\node[anchor=east,text=otOrange!75!black] at (-.05,%s) {$4$ cm};" % f(ds * .45),
         r"\node[anchor=north west,text=otInk] at (%s,%s) {$5$ cm};" % (f(r * .62), f(ds * .5)),
         r"\node[anchor=north,text=otGreenDark] at (%s,%s) {$3$ cm};" % (f(r * .42), f(ds - .04))]
    return tikz(L)


FIGURES["tr2432_q5"] = _tr2432_q5()


# --- 2434 Q3 : métal = boule pleine - cavité
FIGURES["tr2434_q3"] = _tz(
    r"\draw[otNavy,line width=.9pt,fill=otSky] (0,0) circle (1.6);",
    r"\draw[otNavy,line width=.8pt,fill=white,dash pattern=on 3pt off 2pt] (0,.25) circle (.64);",
    r"\node[text=otMuted] at (0,.25) {vide};",
    r"\node[text=otNavy] at (0,-1.0) {métal};",
    r"\node[anchor=north,text=otInk] at (0,-1.75) {$\dfrac{500\pi}{3} - \dfrac{32\pi}{3} = \dfrac{468\pi}{3} = 156\pi$ cm$^3$};")


# --- 2436 Q3 : volume du silo
FIGURES["tr2436_q3"] = _chaine([
    (r"cylindre : $\pi \times 3^2 \times 8 = 72\pi$ m$^3$", "otNavy"),
    (r"cône : $\dfrac{1}{3} \times \pi \times 3^2 \times 2 = 6\pi$ m$^3$", ORANGE),
    (r"silo : $72\pi + 6\pi = 78\pi \approx 245$ m$^3$", "otGreenDark")], dy=1.45, larg=6.4)


# --- 2436 Q5 : six camions
FIGURES["tr2436_q5"] = _barres(6, 22 / 25, r"$25$ t", r"$22$ t", r"$147 \div 25 = 5{,}88$ : il faut $6$ camions", w=1.0)


# --- 2437 Q4 : comparer les crayons à la grande diagonale
def _tr2437_q4():
    u = 3.0
    X = lambda v: (v - 9.6) * u
    s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(X(11.5)),
         r"\draw[otGreenDark,line width=2.4pt] (0,0) -- (%s,0);" % f(X(6 * math.sqrt(3)))]
    for v, t, c, anc in ((10, r"$10$ : il tient", "otGreenDark", "north"), (11, r"$11$ : trop long", ORANGE, "north")):
        s.append(r"\draw[%s,line width=1pt] (%s,-.15) -- (%s,.15);" % (c, f(X(v)), f(X(v))))
        s.append(r"\node[anchor=%s,text=%s] at (%s,-.22) {%s};" % (anc, c, f(X(v)), t))
    s.append(r"\fill[otNavy] (%s,0) circle (2.2pt);" % f(X(6 * math.sqrt(3))))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,.15) {$AG = 6\sqrt{3} \approx 10{,}39$};" % f(X(6 * math.sqrt(3))))
    s.append(r"\node[anchor=north,text=otMuted] at (%s,-.85) {(longueurs en cm)};" % f(X(10.55)))
    return _tz(*s)


FIGURES["tr2437_q4"] = _tr2437_q4()


# --- 2438 Q4 : treize cornets complets
FIGURES["tr2438_q4"] = _barres(14, .26, "", "", r"$2\,000 \div 150{,}8 \approx 13{,}3$ : $13$ cornets complets", w=.5, h=.7, gap=.08)


# --- 2439 Q4 : l'aire du triangle SAB
def _tr2439_q4():
    a, hS = 4.0, 27.8 / 35 * 4
    A, B, S, I = (0, 0), (a, 0), (a / 2, hS), (a / 2, 0)
    s = [r"\draw[otNavy,line width=.9pt,fill=otSky] %s -- %s -- %s -- cycle;" % (Q(A), Q(B), Q(S)),
         r"\draw[otGreenDark,line width=1pt] %s -- %s;" % (Q(S), Q(I)),
         r"\draw[otGreenDark,line width=.6pt] (%s,0) -- (%s,.25) -- (%s,.25);" % (f(a / 2 + .25), f(a / 2 + .25), f(a / 2)),
         r"\node[anchor=north east,text=otInk] at (-.05,-.05) {$A$};",
         r"\node[anchor=north west,text=otInk] at (%s,-.05) {$B$};" % f(a + .05),
         r"\node[anchor=south,text=otInk] at (%s,%s) {$S$};" % (f(a / 2), f(hS + .08)),
         r"\node[anchor=north east,text=otInk] at (%s,-.05) {$I$};" % f(a / 2 - .03),
         r"\node[anchor=west,text=otGreenDark] at (%s,.6) {$27{,}8$ m};" % f(a / 2 + .1),
         r"\draw[cote] (0,-.75) -- (%s,-.75) node[midway,coteTexte]{$35$ m};" % f(a),
         r"\draw[otMuted!70,line width=.4pt] (0,-.45) -- (0,-.9) (%s,-.1) -- (%s,-.9);" % (f(a), f(a)),
         r"\node[anchor=north,text=otInk] at (%s,-1.15) {$\mathcal{A}_{SAB} = \dfrac{35 \times 27{,}8}{2} \approx 486{,}5$ m²};" % f(a / 2)]
    return _tz(*s)


FIGURES["tr2439_q4"] = _tr2439_q4()


# --- 2440 Q2 : proportionnalité entre angle et longueur d'arc
def _tr2440_q2():
    w0, w, h = 1.9, 2.1, .62
    s = []
    for j, (t1, t2) in enumerate((("angle", "arc d'équateur"),)):
        pass
    s.append(r"\draw[otNavy!60,line width=.6pt] (0,%s) rectangle (%s,%s);" % (f(-h), f(w0 + 3 * w), f(h)))
    s.append(r"\draw[otNavy!60,line width=.6pt] (0,0) -- (%s,0);" % f(w0 + 3 * w))
    for k in range(4):
        x = w0 + k * w
        s.append(r"\draw[otNavy!60,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(x), f(-h), f(x), f(h)))
    s.append(r"\node[text=otInk] at (%s,%s) {angle};" % (f(w0 / 2), f(h / 2)))
    s.append(r"\node[text=otInk] at (%s,%s) {longueur};" % (f(w0 / 2), f(-h / 2)))
    cols = [(r"$360^\circ$", r"$40\,030$ km", "otNavy"), (r"$1^\circ$", r"$111{,}2$ km", "otGreenDark"), (r"$30^\circ$", r"$3\,336$ km", ORANGE)]
    for k, (a_, l_, c) in enumerate(cols):
        x = w0 + (k + .5) * w
        s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f(x), f(h / 2), a_))
        s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f(x), f(-h / 2), l_))
    for k, t in ((0, r"$\div 360$"), (1, r"$\times 30$")):
        x1, x2 = w0 + (k + .5) * w, w0 + (k + 1.5) * w
        s.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (%s,%s) to[bend left=40] (%s,%s);" % (f(x1 + .15), f(h + .08), f(x2 - .15), f(h + .08)))
        s.append(r"\node[anchor=south,text=otGreenDark] at (%s,%s) {%s};" % (f((x1 + x2) / 2), f(h + .48), t))
    return _tz(*s)


FIGURES["tr2440_q2"] = _tr2440_q2()


# --- 2441 Q5 : volume × k³
FIGURES["tr2441_q5"] = _chaine([
    (r"$k = \dfrac{10}{12} = \dfrac{5}{6}$", "otNavy"),
    (r"volume $\times\, k^3 = \left(\dfrac{5}{6}\right)^3 = \dfrac{125}{216} \approx 0{,}579$", "otGreenDark"),
    (r"rempli à environ $58$ \% : plus de la moitié", ORANGE)], dy=1.5, larg=6.6)


# --- 2442 Q1 : de cm³ en litres
FIGURES["tr2442_q1"] = _chaine([
    (r"$80 \times 40 \times 50 = 160\,000$ cm$^3$", "otNavy"),
    (r"$1$ L $= 1$ dm$^3 = 1\,000$ cm$^3$ : $160\,000 \div 1\,000 = 160$ L", "otGreenDark")], dy=1.2, larg=6.8)


# --- 2442 Q5 : la boule fait monter l'eau
def _tr2442_q5():
    u = .06
    W, H, e = 80 * u, 50 * u, 45 * u
    s = [r"\fill[otSky!40!otGreen!30] (0,0) rectangle (%s,%s);" % (f(W), f(e + .14)),
         r"\draw[otGreenDark,line width=1pt] (0,%s) -- (%s,%s);" % (f(e + .14), f(W), f(e + .14)),
         r"\draw[otNavy,line width=.6pt,dash pattern=on 3pt off 2pt] (0,%s) -- (%s,%s);" % (f(e), f(W), f(e)),
         r"\draw[otNavy,line width=1pt] (0,%s) -- (0,0) -- (%s,0) -- (%s,%s);" % (f(H), f(W), f(W), f(H)),
         r"\draw[otOrange!85!black,line width=.8pt,fill=otOrange!30] (%s,%s) circle (%s);" % (f(W / 2), f(6 * u + .02), f(6 * u)),
         r"\node[anchor=west,text=otGreenDark] at (%s,%s) {nouveau niveau : $45{,}28$ cm};" % (f(W + .15), f(e + .24)),
         r"\node[anchor=west,text=otNavy] at (%s,%s) {ancien niveau : $45$ cm};" % (f(W + .15), f(e - .2)),
         r"\node[anchor=west,text=otMuted,font=\small] at (%s,%s) {(écart agrandi pour être visible)};" % (f(W + .15), f(e - .7)),
         r"\node[anchor=north,text=otInk,align=center] at (%s,-.15) {l’eau monte de $\dfrac{905}{80 \times 40} \approx 0{,}28$ cm $\approx 2{,}8$ mm\\$45{,}28$ cm $< 50$ cm : pas de débordement};" % f(W / 2 + .6)]
    return _tz(*s)


FIGURES["tr2442_q5"] = _tr2442_q5()


# --- 5567 Q4 : volume de la petite pyramide, de deux façons
FIGURES["tr5567_q4"] = _chaine([
    (r"1\textsuperscript{re} façon : $324 \times \left(\dfrac{1}{3}\right)^3 = \dfrac{324}{27} = 12$ cm$^3$", "otNavy"),
    (r"2\textsuperscript{e} façon : $\dfrac{3^2 \times 4}{3} = \dfrac{9 \times 4}{3} = 12$ cm$^3$", "otGreenDark")], fleches=False, dy=1.45, larg=7.4)
