# -*- coding: utf-8 -*-
"""Figures de la notion 239 (3e : grandeurs et mesures), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Solides en perspective cavalière (arêtes cachées en pointillés), cotes en gris,
tableau de conversion, graphiques distance-temps. Éléments de réponse en vert.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  solide/.style={otNavy,line width=.9pt,line join=round},
  cache/.style={otNavy,line width=.6pt,dash pattern=on 2.5pt off 2pt},
  face/.style={fill=otSky},
  hauteur/.style={otOrange!85!black,line width=.75pt,dash pattern=on 3pt off 2pt},
  ligne/.style={otNavy,line width=1.35pt,line join=round},
}
\pgfplotsset{gm/.style={grid=both, minor grid style={otRule!75,line width=0.35pt}, minor tick length=0pt}}
"""


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------ solides
def pave(x0, w, h, d, la, lb, lc, titre=None):
    """Pavé : face avant w × h (cm), profondeur d (oblique). la = longueur (bas),
    lb = largeur (oblique, à droite), lc = hauteur (à gauche)."""
    dx, dy = 0.55 * d, 0.4 * d
    A, B, C, D = (x0, 0), (x0 + w, 0), (x0 + w, h), (x0, h)
    E, F, G, H = (x0 + dx, dy), (x0 + w + dx, dy), (x0 + w + dx, h + dy), (x0 + dx, h + dy)
    P = lambda p: f"({f(p[0])},{f(p[1])})"
    L = [rf"\fill[face] {P(A)} -- {P(B)} -- {P(F)} -- {P(G)} -- {P(H)} -- {P(D)} -- cycle;",
         rf"\draw[cache] {P(A)} -- {P(E)} -- {P(F)} {P(E)} -- {P(H)};",
         rf"\draw[solide] {P(A)} -- {P(B)} -- {P(C)} -- {P(D)} -- cycle;",
         rf"\draw[solide] {P(B)} -- {P(F)} -- {P(G)} -- {P(H)} -- {P(D)} {P(C)} -- {P(G)};",
         # cotes
         rf"\draw[cote] ({f(x0)},-0.3) -- ({f(x0+w)},-0.3);",
         rf"\node[anchor=north,text=otInk] at ({f(x0+w/2)},-0.36) {{{la}}};",
         rf"\draw[cote] ({f(x0+w+0.3)},-0.12) -- ({f(x0+w+dx+0.3)},{f(dy-0.12)});",
         rf"\node[anchor=north west,text=otInk] at ({f(x0+w+dx/2+0.38)},{f(dy/2-0.12)}) {{{lb}}};",
         rf"\draw[cote] ({f(x0-0.3)},0) -- ({f(x0-0.3)},{f(h)});",
         rf"\node[anchor=east,text=otInk] at ({f(x0-0.36)},{f(h/2)}) {{{lc}}};"]
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(x0+(w+dx)/2)},{f(h+dy+0.25)}) {{{titre}}};")
    return L


def cylindre(xc, r, h, lr, lh, titre=None):
    ry = 0.32 * r
    L = [rf"\fill[face] ({f(xc-r)},0) -- ({f(xc-r)},{f(h)}) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- ({f(xc+r)},0) arc[start angle=0,end angle=-180,x radius={f(r)},y radius={f(ry)}] -- cycle;",
         rf"\fill[otSky!60!white] ({f(xc)},{f(h)}) ellipse[x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(xc)},{f(h)}) ellipse[x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[solide] ({f(xc-r)},{f(h)}) -- ({f(xc-r)},0) arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- ({f(xc+r)},{f(h)});",
         rf"\draw[cache] ({f(xc+r)},0) arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
         # rayon (sur la base supérieure) et hauteur (cote à droite)
         rf"\draw[hauteur] ({f(xc)},{f(h)}) -- ({f(xc+r)},{f(h)});",
         rf"\fill[otNavy] ({f(xc)},{f(h)}) circle (1.6pt);",
         rf"\node[anchor=south,text=otInk] at ({f(xc+r/2)},{f(h+ry+0.05)}) {{{lr}}};",
         rf"\draw[cote] ({f(xc+r+0.32)},0) -- ({f(xc+r+0.32)},{f(h)});",
         rf"\node[anchor=west,text=otInk] at ({f(xc+r+0.4)},{f(h/2)}) {{{lh}}};"]
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(xc)},{f(h+ry+0.6)}) {{{titre}}};")
    return L


def pyramide(x0, c, h, lc, lh, titre=None, dehors=False):
    """Pyramide à base carrée de côté c (cm), hauteur h."""
    d = c
    dx, dy = 0.5 * d, 0.36 * d
    A, B, C, D = (x0, 0), (x0 + c, 0), (x0 + c + dx, dy), (x0 + dx, dy)
    O = (x0 + (c + dx) / 2, dy / 2)
    S = (O[0], O[1] + h)
    P = lambda p: f"({f(p[0])},{f(p[1])})"
    L = [rf"\fill[face] {P(A)} -- {P(B)} -- {P(C)} -- {P(S)} -- cycle;",
         rf"\draw[cache] {P(A)} -- {P(D)} -- {P(C)} {P(D)} -- {P(S)};",
         rf"\draw[hauteur] {P(S)} -- {P(O)};",
         rf"\fill[otOrange!85!black] {P(O)} circle (1.5pt);",
         rf"\draw[solide] {P(A)} -- {P(B)} -- {P(C)} -- {P(S)} -- cycle {P(B)} -- {P(S)};",
         rf"\draw[cote] ({f(x0)},-0.3) -- ({f(x0+c)},-0.3);",
         rf"\node[anchor=north,text=otInk] at ({f(x0+c/2)},-0.36) {{{lc}}};",
         (rf"\node[anchor=east,text=otOrange!75!black] at ({f(x0+(S[0]-x0)*(O[1]+h*0.55)/S[1]-0.12)},{f(O[1]+h*0.55)}) {{hauteur {lh}}};" if dehors else
          rf"\node[anchor=east,text=otOrange!75!black] at ({f(O[0]-0.08)},{f(O[1]+h*0.3)}) {{{lh}}};")]  # 30/11 : à gauche de la hauteur (à droite, trop près de [SB] et de l'arête du fond)
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at {P((S[0], S[1]+0.2))} {{{titre}}};")
    return L


def cone(xc, r, h, lr, lh, titre=None, dehors=False):
    ry = 0.32 * r
    P = lambda a, b: f"({f(a)},{f(b)})"
    L = [rf"\fill[face] {P(xc-r,0)} arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- {P(xc,h)} -- cycle;",
         rf"\draw[cache] {P(xc+r,0)} arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(ry)}];",
         rf"\draw[hauteur] {P(xc,h)} -- {P(xc,0)};",
         rf"\draw[hauteur] {P(xc,0)} -- {P(xc+r,0)};",
         rf"\fill[otOrange!85!black] {P(xc,0)} circle (1.5pt);",
         rf"\draw[solide] {P(xc-r,0)} arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(ry)}] -- {P(xc,h)} -- cycle;",
         rf"\node[anchor=north,text=otInk] at {P(xc+r/2,-ry-0.05)} {{{lr}}};",
         (rf"\node[anchor=west,text=otOrange!75!black] at {P(xc+r*0.55+0.15,h*0.5)} {{hauteur {lh}}};" if dehors else
          rf"\node[anchor=west,text=otOrange!75!black] at {P(xc+0.08,h*0.45)} {{{lh}}};")]
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at {P(xc,h+0.2)} {{{titre}}};")
    return L


def boule(xc, r, lr, titre=None):
    yc = r
    P = lambda a, b: f"({f(a)},{f(b)})"
    L = [rf"\fill[face] {P(xc,yc)} circle ({f(r)});",
         rf"\draw[cache] {P(xc+r,yc)} arc[start angle=0,end angle=180,x radius={f(r)},y radius={f(0.3*r)}];",
         rf"\draw[solide] {P(xc-r,yc)} arc[start angle=180,end angle=360,x radius={f(r)},y radius={f(0.3*r)}];",
         rf"\draw[solide] {P(xc,yc)} circle ({f(r)});",
         rf"\draw[hauteur] {P(xc,yc)} -- {P(xc+r*0.866,yc+r*0.5)};",
         rf"\fill[otOrange!85!black] {P(xc,yc)} circle (1.5pt);",
         rf"\node[anchor=south east,text=otOrange!75!black] at {P(xc+r*0.38,yc+r*0.3)} {{{lr}}};"]
    if titre:
        L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at {P(xc,2*r+0.2)} {{{titre}}};")
    return L


def tikz(L, opts=""):
    return "\\begin{tikzpicture}[" + opts + "]\n" + "\n".join(L) + "\n\\end{tikzpicture}"


FIGURES = {}

FIGURES["solides_droits"] = tikz(
    pave(0, 2.6, 1.6, 1.6, "$L$", "$\\ell$", "$h$", "Pavé droit")
    + cylindre(6.0, 0.95, 2.0, "$r$", "$h$", "Cylindre"))

FIGURES["solides_pointus"] = tikz(
    pyramide(0, 2.2, 2.4, "base $\\mathcal{B}$", "$h$", "Pyramide")
    + cone(4.9, 1.0, 2.6, "$r$", "$h$", "Cône")
    + boule(7.6, 1.0, "$r$", "Boule"))

# 2259 : pavé 6 cm × 4 cm × 2,5 cm et cylindre r = 3 cm, h = 10 cm
FIGURES["pave_cylindre_2259"] = tikz(
    pave(0, 6 * .38, 2.5 * .38, 4 * .38, "$6$ cm", "$4$ cm", "$2{,}5$ cm")       # 30/11 : même échelle pour les deux solides
    + cylindre(5.6, 3 * .38, 10 * .38, "$3$ cm", "$10$ cm"))

# 2260 : pyramide base carrée 6 cm, hauteur 10 cm ; cône r = 3 cm, h = 8 cm
FIGURES["pyramide_cone_2260"] = tikz(
    pyramide(1.9, 6 * .36, 10 * .36, "$6$ cm", "$10$ cm", dehors=True)      # 30/11 : même échelle, hauteur 10 à l'échelle
    + cone(6.9, 3 * .36, 8 * .36, "$3$ cm", "$8$ cm", dehors=True))

# 2273 : piscine 8 m × 4 m × 1,5 m
FIGURES["piscine_2273"] = tikz(pave(0, 4.8, 0.9, 2.4, "$8$ m", "$4$ m", "$1{,}5$ m"))


# ------------------------------------------------------------ verre conique (2274)
def verre(corrige):
    R, H, k = 1.6, 4.8, 0.5           # rayon 4 cm, hauteur 12 cm, niveau 6 cm (échelle 0,4 ; 30/11 : H était 4,0, pas à l'échelle)
    ry = 0.3 * R
    P = lambda a, b: f"({f(a)},{f(b)})"
    r2, h2 = R * k, H * k
    L = [
        # liquide (petit cône)
        rf"\fill[otGreen!25] {P(-r2,h2)} -- {P(0,0)} -- {P(r2,h2)} arc[start angle=0,end angle=-180,x radius={f(r2)},y radius={f(0.3*r2)}] -- cycle;",
        rf"\fill[otGreen!40] {P(0,h2)} ellipse[x radius={f(r2)},y radius={f(0.3*r2)}];",
        rf"\draw[otGreenDark,line width=.7pt] {P(0,h2)} ellipse[x radius={f(r2)},y radius={f(0.3*r2)}];",
        # verre
        rf"\draw[solide] {P(0,H)} ellipse[x radius={f(R)},y radius={f(ry)}];",
        rf"\draw[solide] {P(-R,H)} -- {P(0,0)} -- {P(R,H)};",
        rf"\draw[hauteur] {P(0,H)} -- {P(R,H)};",
        rf"\fill[otNavy] {P(0,H)} circle (1.5pt);",
        rf"\node[anchor=south,text=otInk] at {P(R/2,H+ry+0.02)} {{$4$ cm}};",
        rf"\draw[cote] {P(R+0.5,0)} -- {P(R+0.5,H)};",
        rf"\node[anchor=west,text=otInk] at {P(R+0.58,H*0.72)} {{$12$ cm}};",
        rf"\draw[cote] {P(-R-0.4,0)} -- {P(-R-0.4,h2)};",
        rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] {P(-R-0.5,h2)} -- {P(-r2-0.1,h2)};",
        rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] {P(-R-0.5,0)} -- {P(-0.1,0)};",
        rf"\node[anchor=east,text=otInk] at {P(-R-0.48,h2/2)} {{$6$ cm}};",
    ]
    if corrige:
        L.append(rf"\draw[hauteur,otGreenDark] {P(0,h2)} -- {P(r2,h2)};")
        L.append(rf"\node[anchor=south,text=otGreenDark] at {P(r2/2,h2+0.3*r2+0.04)} {{$2$ cm}};")
    return tikz(L)


FIGURES["verre_enonce"] = verre(False)
FIGURES["verre_corrige"] = verre(True)


# ------------------------------------------------------------ tableau de conversion des aires
def tableau_aires():
    unites = ["dam²", "m²", "dm²", "cm²"]
    cw, hh = 1.6, 0.7                  # largeur d'une unité (2 colonnes), hauteur des lignes
    n = len(unites)
    L = []
    W = n * cw
    L.append(rf"\fill[otSky] (0,0) rectangle ({f(W)},{f(hh)});")
    L.append(rf"\draw[otNavy,line width=.8pt] (0,{f(-hh)}) rectangle ({f(W)},{f(hh)});")
    L.append(rf"\draw[otNavy,line width=.6pt] (0,0) -- ({f(W)},0);")
    for i, u in enumerate(unites):
        x = i * cw
        if i:
            L.append(rf"\draw[otNavy,line width=.6pt] ({f(x)},{f(-hh)}) -- ({f(x)},{f(hh)});")
        L.append(rf"\draw[otRule,line width=.5pt] ({f(x+cw/2)},{f(-hh)}) -- ({f(x+cw/2)},0);")
        L.append(rf"\node[text=otNavy,font=\otMedium\small] at ({f(x+cw/2)},{f(hh/2)}) {{{u}}};")
    # 0,42 m² = 4 200 cm² : chiffres 0 | 4 2 | 0 0 (colonne des unités m² = 2e demi-colonne de m²)
    def case(k):                       # k-ième demi-colonne (0 = 1re demi-colonne de km²)
        return k * cw / 2 + cw / 4
    m2 = 1 * 2 + 1                     # demi-colonne des unités de m²
    chiffres = [(m2, "0{,}", "otInk"), (m2 + 1, "4", "otInk"), (m2 + 2, "2", "otInk"),
                (m2 + 3, "0", "otGreenDark"), (m2 + 4, "0", "otGreenDark")]
    for k, c, col in chiffres:
        L.append(rf"\node[text={col}] at ({f(case(k))},{f(-hh/2)}) {{${c}$}};")
    L.append(r"\node[anchor=north,text=otInk,align=center] at (" + f(W / 2) + "," + f(-hh - 0.12) + r") {$0{,}42$ m² $= 4\,200$ cm²\\{\small deux colonnes par unité d'aire}};")
    return tikz(L)


FIGURES["tableau_aires"] = tableau_aires()


# ------------------------------------------------------------ graphiques distance-temps
def graphe_vitesse_cours():
    return r"""\begin{tikzpicture}
\begin{axis}[otWeb, gm, width=7cm, height=5.2cm, xmin=0, xmax=2.7, ymin=0, ymax=250,
  xtick={0.5,1,1.5,2,2.5}, xticklabels={$0{,}5$,$1$,$1{,}5$,$2$,$2{,}5$}, ytick={50,100,150,200},
  xlabel={$t$ (h)}, ylabel={$d$ (km)}]
  \addplot[courbe, domain=0:2.5] {90*x};
  \draw[guide] (axis cs:2,0) -- (axis cs:2,180) -- (axis cs:0,180);
  \fill[otGreenDark] (axis cs:2,180) circle (2.1pt);
  \node[note,text=otGreenDark,anchor=north west,align=left] at (axis cs:2.05,170) {$2$ h $\to 180$ km\\$v = 90$ km/h};
\end{axis}
\end{tikzpicture}"""


FIGURES["vitesse_cours"] = graphe_vitesse_cours()

# 2266 : trajet en voiture (0;0) (1;80) (1,5;80) (3;200)
P66 = (r"width=7.4cm, height=5.4cm, xmin=0, xmax=3.3, ymin=0, ymax=268, "
       r"xtick={0.5,1,1.5,2,2.5,3}, xticklabels={$0{,}5$,$1$,$1{,}5$,$2$,$2{,}5$,$3$}, ytick={20,40,60,80,100,120,140,160,180,200,220,240}, "
       r"yticklabels={,$40$,,$80$,,$120$,,$160$,,$200$,,$240$}, xlabel={$t$ (h)}, ylabel={$d$ (km)}")
B66 = r"""
  \draw[ligne] (axis cs:0,0) -- (axis cs:1,90) -- (axis cs:1.5,90) -- (axis cs:3,240);
  \fill[otNavy] (axis cs:0,0) circle (2.1pt); \fill[otNavy] (axis cs:1,90) circle (2.1pt);
  \fill[otNavy] (axis cs:1.5,90) circle (2.1pt); \fill[otNavy] (axis cs:3,240) circle (2.1pt);
"""
FIGURES["trajet_enonce"] = r"\begin{tikzpicture}" + "\n" + r"\begin{axis}[otWeb, gm, " + P66 + "]\n" + B66 + "\\end{axis}\n\\end{tikzpicture}"
FIGURES["trajet_corrige"] = r"\begin{tikzpicture}" + "\n" + r"\begin{axis}[otWeb, gm, " + P66 + "]\n" + B66 + r"""
  \node[note,text=otGreenDark,anchor=west] at (axis cs:0.55,30) {$90$ km/h};
  \node[note,text=otGreenDark,anchor=south] at (axis cs:1.25,95) {arrêt};
  \node[note,text=otGreenDark,anchor=west] at (axis cs:2.3,140) {$100$ km/h};
\end{axis}
\end{tikzpicture}"""


# ------------------------------------------------------------------ reprise des schémas (17/11)
def _cube_unite(L, x, y, z, a, ox, fond="otSky"):
    """Petit cube d'arête a (perspective cavalière : profondeur 0,5 à 45°), coin avant-bas-gauche en (x, y, z)."""
    px, py = .5 * a * .7071, .5 * a * .7071

    def P(u, v, w):
        return "(%s,%s)" % (f(ox + u + w * .5 * .7071), f(v + w * .5 * .7071))
    X, Y, Z = x * a, y * a, z * a
    fond_h, fond_c = {"otSky": ("otSky!55", "otNavy!22"), "otGreen!35": ("otGreen!20", "otGreen!55")}[fond]
    # face avant, dessus, côté droit
    L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] %s -- %s -- %s -- %s -- cycle;" % (fond, P(X, Y, Z), P(X + a, Y, Z), P(X + a, Y + a, Z), P(X, Y + a, Z)))
    L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] %s -- %s -- %s -- %s -- cycle;" % (fond_h, P(X, Y + a, Z), P(X + a, Y + a, Z), P(X + a, Y + a, Z + a), P(X, Y + a, Z + a)))
    L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.5pt] %s -- %s -- %s -- %s -- cycle;" % (fond_c, P(X + a, Y, Z), P(X + a, Y, Z + a), P(X + a, Y + a, Z + a), P(X + a, Y + a, Z)))


def doubler_cube():
    a = .9
    L = [r"\begin{tikzpicture}"]
    _cube_unite(L, 0, 0, 0, a, 0)
    L.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.15) {arête $1$\\volume $1$};" % f(a / 2 + .15))
    ox = 2.4
    for z in (1, 0):
        for y in (0, 1):
            for x in (0, 1):
                _cube_unite(L, x, y, z, a, ox, "otGreen!35" if (x, y, z) != (0, 0, 0) else "otSky")
    L.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.15) {arête $2$ (rapport $k = 2$)\\volume $2^3 = 8$};" % f(ox + a + .3))
    L.append(r"\node[anchor=west,text=otGreenDark,align=left] at (%s,%s) {longueurs $\times 2$\\aires $\times 2^2 = 4$\\volumes $\times 2^3 = 8$};" % (f(ox + 2 * a + .9), f(a)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["cours_doubler_cube"] = doubler_cube()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def mur_2270():
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (5,2.6);",
         r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (1.7,0.75) rectangle (3.3,2);",
         r"\node[align=center,text=otInk] at (2.5,1.375) {fenêtre\\$2$ m²};",
         r"\draw[cote] (0.04,-0.3) -- (4.96,-0.3);",
         r"\node[anchor=north,text=otInk] at (2.5,-0.36) {$5$ m};",
         r"\draw[cote] (-0.3,0.04) -- (-0.3,2.56);",
         r"\node[anchor=east,text=otInk] at (-0.38,1.3) {$2{,}6$ m};"]
    return tikz(L)


FIGURES["mur_2270"] = mur_2270()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _pile(etapes, ops, coul_fin="otGreenDark", dy=1.2):
    s = []
    for i, e in enumerate(etapes):
        c = coul_fin if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};" % (c, c, i, _f(-dy * i), e))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if o:
            s.append(r"\node[anchor=west,text=%s,font=%s] at (.25,%s) {%s};" % (ORANGE, PETIT, _f(-dy * i - dy / 2), o))
    return _tz(*s)


def _barres_h(items, u, bas=None):
    s = []
    for k, (lab, v, t, coul) in enumerate(items):
        y = -k * .75
        s += [r"\node[anchor=east,text=otInk] at (-.15,%s) {%s};" % (_f(y + .2), lab),
              r"\fill[%s] (0,%s) rectangle (%s,%s);" % (coul, _f(y), _f(v * u), _f(y + .42)),
              r"\node[anchor=west,text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(v * u + .1), _f(y + .2), t)]
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,%s) {%s};" % (_f(max(v for _, v, _, _ in items) * u / 2), _f(-len(items) * .75 + .2), bas))
    return _tz(*s)


def _cases(n, w, etiquettes, couleurs, haut=None, bas=None, h=.6):
    """n cases de largeur w ; etiquettes[i] dans la case i ; accolades en haut/bas (texte)."""
    s = []
    for i in range(n):
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (couleurs[i], _f(i * w), _f((i + 1) * w), _f(h)))
        if etiquettes[i]:
            s.append(r"\node[text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(i * w + w / 2), _f(h / 2), etiquettes[i]))
    if haut:
        a, b, t, c = haut
        s += [r"\draw[decorate,decoration={brace,amplitude=4pt},%s,line width=.7pt] (%s,%s) -- (%s,%s);" % (c, _f(a * w), _f(h + .12), _f(b * w), _f(h + .12)),
              r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (c, _f((a + b) * w / 2), _f(h + .35), t)]
    for a, b, t, c in (bas or []):
        s += [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (%s,-.12) -- (%s,-.12);" % (c, _f(a * w), _f(b * w)),
              r"\node[anchor=north,text=%s,align=center] at (%s,-.42) {%s};" % (c, _f((a + b) * w / 2), t)]
    return s


def _triangle(d, v, t, note=None):
    """Triangle d / (v × t) : la distance en haut, la vitesse et la durée en bas."""
    s = [r"\draw[otNavy,line width=1pt,fill=otSky!60] (0,0) -- (3.2,0) -- (1.6,2.4) -- cycle;",
         r"\draw[otNavy,line width=.7pt] (.55,.85) -- (2.65,.85);", r"\draw[otNavy,line width=.7pt] (1.6,0) -- (1.6,.85);",
         r"\node[text=otInk] at (1.6,1.35) {%s};" % d, r"\node[text=otInk] at (.95,.4) {%s};" % v,
         r"\node[text=otInk] at (2.25,.4) {%s};" % t, r"\node[text=otMuted,font=%s] at (1.6,.95) {};" % PETIT]
    if note:
        s.append(r"\node[anchor=west,text=otGreenDark,align=left] at (3.6,1.1) {%s};" % note)
    return _tz(*s)


def _route(L, haut, bas, gauche=None, droite=None):
    s = [r"\draw[otMuted,line width=3pt] (0,0) -- (%s,0);" % _f(L), r"\draw[white,line width=.8pt,dash pattern=on 6pt off 5pt] (0,0) -- (%s,0);" % _f(L),
         r"\fill[otNavy] (0,0) circle (3pt);", r"\fill[otNavy] (%s,0) circle (3pt);" % _f(L)]
    if haut:
        s.append(r"\node[anchor=south,text=otNavy] at (%s,.2) {%s};" % (_f(L / 2), haut))
    if bas:
        s += [r"\draw[cote] (0,-.4) -- (%s,-.4);" % _f(L), r"\node[coteTexte] at (%s,-.4) {%s};" % (_f(L / 2), bas)]
    if gauche:
        s.append(r"\node[anchor=east,text=otInk] at (-.15,0) {%s};" % gauche)
    if droite:
        s.append(r"\node[anchor=west,text=otInk] at (%s,0) {%s};" % (_f(L + .15), droite))
    return s


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_heures"] = _tz(*_cases(10, .7, [""] * 10, ["otGreen!40"] * 4 + ["white"] * 6,
                                         haut=(0, 10, r"$1$ h $= 60$ min : $10$ parts de $6$ min", "otNavy"),
                                         bas=[(0, 4, r"$0{,}4$ h $= 4 \times 6 = 24$ min", "otGreenDark")]))
FIGURES["tr_cours_vdt"] = _triangle(r"$d$", r"$v$", r"$t$", note=r"on cache la grandeur cherchée :\\$d = v \times t$\\$v = \dfrac{d}{t}$ \quad $t = \dfrac{d}{v}$")
FIGURES["tr_cours_debit"] = _tz(*(_cases(8, .9, [r"$75$ L"] * 8, ["otSky"] * 8, haut=(0, 8, r"$600$ L", "otNavy"),
                                         bas=[(0, 1, r"$5$ min", ORANGE)]) + [
    r"\node[anchor=north,text=otGreenDark] at (3.6,-1.15) {à $15$ L/min : $5$ min pour $75$ L, donc $8 \times 5 = 40$ min};"]))

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2255"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (2,2);",
                           r"\filldraw[fill=otSky!60,draw=otNavy,line width=.9pt] (0,2) -- (.8,2.6) -- (2.8,2.6) -- (2,2) -- cycle;",
                           r"\filldraw[fill=otSky!80!otNavy!20,draw=otNavy,line width=.9pt] (2,0) -- (2.8,.6) -- (2.8,2.6) -- (2,2) -- cycle;",
                           r"\draw[cote] (0,-.3) -- (2,-.3);", r"\node[coteTexte] at (1,-.3) {$1$ dm};",
                           r"\node[anchor=west,text=otNavy,align=left] at (3.3,1.3) {$1$ dm³ $= 1$ L\\$1$ cm³ $= 1$ mL};")
FIGURES["tr_en2257"] = _tz(*_route(7.0, r"durée : $2$ h $30$ min", r"$150$ km", "départ", "arrivée"))
FIGURES["tr_en2258"] = _tz(r"\draw[otInk!70,line width=2.5pt] (.3,2.6) -- (.3,2.0) -- (1.0,2.0);",
                           r"\draw[otSky!80!otNavy,line width=1.5pt,dash pattern=on 3pt off 2pt] (1.0,1.9) -- (1.0,1.2);",
                           r"\draw[otNavy,line width=1pt] (.3,1.2) -- (.45,0) -- (1.55,0) -- (1.7,1.2);",
                           r"\fill[otSky] (.46,.03) -- (.37,.8) -- (1.63,.8) -- (1.54,.03) -- cycle;",
                           r"\node[anchor=west,text=otNavy,align=left] at (2.2,1.1) {$84$ L en $7$ minutes\\débit constant};")
FIGURES["tr_en2262"] = _tz(*(_route(6.5, r"$54$ km/h", None) + [
    r"\filldraw[fill=%s,draw=%s] (6.6,-.35) rectangle (6.9,.35);" % ("otOrange!40", ORANGE),
    r"\node[anchor=west,text=%s,font=%s] at (7.0,0) {obstacle};" % (ORANGE, PETIT),
    r"\draw[cote] (0,-.4) -- (3.0,-.4);", r"\node[anchor=north,text=otInk,font=%s] at (1.5,-.5) {réaction : $0{,}8$ s, distance ?};" % PETIT]))
FIGURES["tr_en2267"] = tikz(pave(0, 3.0, 2.0, 1.5, "$60$ cm", "$30$ cm", "$40$ cm"))
FIGURES["tr_en2268"] = _tz(r"\fill[otNavy] (0,0) circle (3pt);", r"\fill[otNavy] (6,0) circle (3pt);",
                           r"\node[anchor=east,text=otInk] at (-.15,0) {A};", r"\node[anchor=west,text=otInk] at (6.15,0) {B};",
                           r"\draw[otNavy,line width=.9pt,-{Stealth[length=2.2mm]}] (.1,.25) to[bend left=18] node[above,text=otNavy] {aller : $18$ km/h} (5.9,.25);",
                           r"\draw[%s,line width=.9pt,-{Stealth[length=2.2mm]}] (5.9,-.25) to[bend left=18] node[below,text=%s] {retour : $12$ km/h} (.1,-.25);" % (ORANGE, ORANGE),
                           r"\node[text=otMuted,font=%s] at (3,0) {$12$ km};" % PETIT)
FIGURES["tr_en2272"] = tikz(pave(0, 5.0, .3, 5.0 * 1.5 / 12, "$12$ m", "$1{,}5$ m", "$6$ cm")
                            + [r"\node[anchor=north,text=otMuted,font=\small] at (2.5,-.95) {(épaisseur agrandie pour être visible)};"])

# ---------------------------------------------------------------- corrigés
FIGURES["tr2254_q5"] = _tz(r"\fill[otSky] (0,0) rectangle (3,3);", r"\draw[otNavy!35,line width=.25pt] (0,0) grid[step=.3] (3,3);",
                           r"\draw[otNavy,line width=.9pt] (0,0) rectangle (3,3);", r"\fill[otGreen!60] (0,0) rectangle (.3,.3);",
                           r"\draw[cote] (0,-.3) -- (3,-.3);", r"\node[coteTexte] at (1.5,-.3) {$1$ m $= 100$ cm};",
                           r"\node[anchor=west,text=otGreenDark,align=left] at (3.4,1.5) {$100 \times 100 = 10\,000$\\petits carrés de $1$ cm²\\(dessin réduit : $10 \times 10$)};")
FIGURES["tr2255_q1"] = _pile([r"$2{,}7$ m³", r"$2\,700$ dm³", r"$2\,700$ L"], [r"$\times 1\,000$", r"$1$ dm³ $= 1$ L"])
FIGURES["tr2255_q5"] = _barres_h([(r"bouteille", 1500, r"$1{,}5$ L $= 1\,500$ cm³", "otNavy!55"), (r"jus", 1600, r"$1\,600$ cm³", "otOrange!60")], .0031,
                                 bas=r"$1\,600 > 1\,500$ : la bouteille déborde")
FIGURES["tr2256_q1"] = _tz(*_cases(4, 1.6, [r"$15$ min"] * 4, ["otGreen!40"] * 3 + ["white"], haut=(0, 4, r"$1$ h $= 60$ min", "otNavy"),
                                   bas=[(0, 3, r"$0{,}75$ h $= 45$ min", "otGreenDark")]))
_U = 6.0
_s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % _f(_U + .4)]
for _k in range(7):
    _s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (_f(_k * _U / 6), _f(_k * _U / 6)))
_s += [r"\node[anchor=north,text=otMuted,font=%s] at (0,-.12) {$1$ h};" % PETIT, r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.12) {$2$ h};" % (PETIT, _f(_U)),
       r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, _f(_U * .3)), r"\node[anchor=north,text=%s,align=center] at (%s,-.15) {$1{,}30$ h\\$= 1$ h $18$ min};" % (ORANGE, _f(_U * .3)),
       r"\fill[otGreenDark] (%s,0) circle (2.6pt);" % _f(_U * .5), r"\node[anchor=south,text=otGreenDark,align=center] at (%s,.15) {$1$ h $30$ min\\$= 1{,}5$ h};" % _f(_U * .5),
       r"\node[anchor=north,text=otMuted,font=%s] at (%s,-1.2) {graduations de $10$ min};" % (PETIT, _f(_U * .75))]
FIGURES["tr2256_q5"] = _tz(*_s)
FIGURES["tr2257_q2"] = _triangle(r"$150$ km", r"$v$", r"$2{,}5$ h", note=r"$v = \dfrac{d}{t} = \dfrac{150}{2{,}5}$\\$v = 60$ km/h")
FIGURES["tr2257_q4"] = _tz(*_cases(3, 2.0, [r"$30$ min", r"$30$ min", r"$30$ min"], ["otGreen!40"] * 3,
                                   haut=(0, 3, r"$90$ km à $60$ km/h : $30$ km toutes les $30$ min", "otNavy"),
                                   bas=[(0, 3, r"$1{,}5$ h $= 1$ h $30$ min", "otGreenDark")]))
FIGURES["tr2258_q1"] = _tz(*_cases(7, .9, [r"$12$ L"] * 7, ["otSky"] * 7, haut=(0, 7, r"$84$ L en $7$ min", "otNavy"),
                                   bas=[(0, 1, r"$1$ min :\\$12$ L", "otGreenDark")]))
FIGURES["tr2258_q3"] = _tz(*_cases(3, 1.8, [r"$12$ L", r"$12$ L", r"$6$ L"], ["otSky", "otSky", "otGreen!40"],
                                   haut=(0, 3, r"$30$ L $= 12 + 12 + 6$", "otNavy"),
                                   bas=[(0, 2, r"$2$ min", "otNavy"), (2, 3, r"$0{,}5$ min", "otGreenDark")]))
FIGURES["tr2259_q4"] = _barres_h([(r"eau du cylindre", 282.7, r"$\approx 283$ mL", "otNavy!55"), (r"contenance du pavé", 60, r"$60$ mL", "otGreen!70")], .015,
                                 bas=r"$283 > 60$ : l’eau déborde")
FIGURES["tr2260_q3"] = _barres_h([(r"pavé", 360, r"$360$ cm³", "otNavy!55"), (r"pyramide", 120, r"$120$ cm³ $= \dfrac{360}{3}$", "otGreen!70")], .017,
                                 bas=r"même base, même hauteur : la pyramide vaut le tiers du pavé")
FIGURES["tr2261_q1"] = _pile([r"$1$ m en $1$ s", r"$3\,600$ m en $1$ h", r"$3{,}6$ km en $1$ h"], [r"$1$ h $= 3\,600$ s : $\times 3\,600$", r"$3\,600$ m $= 3{,}6$ km"])
FIGURES["tr2261_q5"] = _barres_h([(r"guépard", 108, r"$30 \times 3{,}6 = 108$ km/h", "otGreen!70"), (r"voiture", 100, r"$100$ km/h", "otNavy!55")], .045,
                                 bas=r"le guépard va plus vite")
FIGURES["tr2262_q2"] = _tz(*(_route(4.8, r"$15$ m/s", r"$15 \times 0{,}8 = 12$ m") + [
    r"\node[anchor=west,text=otGreenDark,font=%s] at (5.0,0) {pendant $0{,}8$ s};" % PETIT]))
FIGURES["tr2262_q4"] = _tz(r"\node[anchor=east,text=otNavy] at (-.15,0) {$15$ m/s};", r"\fill[otNavy!55] (0,-.2) rectangle (3.6,.2);",
                           r"\node[anchor=west,text=otInk,font=%s] at (3.7,0) {$12$ m};" % PETIT,
                           r"\node[anchor=east,text=otGreenDark] at (-.15,-.8) {$25$ m/s};", r"\fill[otGreen!70] (0,-1.0) rectangle (6.0,-.6);",
                           r"\node[anchor=west,text=otInk,font=%s] at (6.1,-.8) {$20$ m};" % PETIT,
                           r"\node[anchor=north,text=otGreenDark] at (3,-1.25) {$\dfrac{12}{15} = \dfrac{20}{25} = 0{,}8$ : distance proportionnelle à la vitesse};")
FIGURES["tr2263_q1"] = _pile([r"$1$ cm³ : $2{,}5$ g", r"$360$ cm³ : $360 \times 2{,}5 = 900$ g"], [r"$\times 360$"])
FIGURES["tr2263_q4"] = _barres_h([(r"marbre", 2.5, r"$2{,}5$ g/cm³", "otNavy!55"), (r"bloc", 2.7, r"$540 \div 200 = 2{,}7$ g/cm³", "otOrange!60")], 1.8,
                                 bas=r"$2{,}7 \neq 2{,}5$ : pas du marbre")
FIGURES["tr2264_q2"] = _tz(r"\filldraw[fill=otGreen!30,draw=otNavy,line width=.9pt] (0,0) rectangle (4.5,2.4);",
                           r"\node[text=otGreenDark] at (2.25,1.2) {$E = 0{,}9$ kWh};",
                           r"\draw[cote] (0,-.3) -- (4.5,-.3);", r"\node[coteTexte] at (2.25,-.3) {$t = 0{,}75$ h};",
                           r"\draw[cote] (-.3,0) -- (-.3,2.4);", r"\node[anchor=east,text=otInk] at (-.4,1.2) {$P = 1{,}2$ kW};",
                           r"\node[anchor=west,text=otGreenDark] at (4.8,1.2) {$E = P \times t$};")
FIGURES["tr2267_q5"] = _tz(*[r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center,text=otInk,minimum width=2.6cm] at (%s,0) {\textcolor{%s}{%s}\\[2pt]%s};"
                             % (c, _f(k * 3.0), c, t, v) for k, (t, v, c) in enumerate(((r"longueurs", r"$\times 1{,}5$", "otNavy"),
                                                                                         (r"aires", r"$\times 1{,}5^2 = 2{,}25$", ORANGE),
                                                                                         (r"volumes", r"$\times 1{,}5^3 = 3{,}375$", "otGreenDark")))])
FIGURES["tr2268_q4"] = _tz(*(_cases(5, 1.3, [r"$20$ min"] * 5, ["otNavy!25", "otNavy!25", "otOrange!30", "otOrange!30", "otOrange!30"],
                                    bas=[(0, 2, r"aller : $40$ min", "otNavy"), (2, 5, r"retour : $60$ min", ORANGE)]) + [
    r"\node[anchor=north,text=otGreenDark] at (3.25,-1.2) {$24$ km en $100$ min $= \dfrac{5}{3}$ h : $v = 24 \div \dfrac{5}{3} = 14{,}4$ km/h};"]))
FIGURES["tr2269_q3"] = _tz(*(_cases(18, .45, [""] * 18, ["otGreen!50"] + ["white"] * 17, haut=(0, 18, r"la cuve", "otNavy"),
                                    bas=[(0, 1, "", "otGreenDark")]) + [
    r"\node[anchor=north west,text=otGreenDark,align=left] at (0,-.45) {en $1$ min, à deux : $\dfrac{1}{30} + \dfrac{1}{45} = \dfrac{3}{90} + \dfrac{2}{90} = \dfrac{1}{18}$ de la cuve\\[8pt]donc $18$ minutes pour la remplir};"]))
FIGURES["tr2270_q1"] = mur_2270().replace(r"\end{tikzpicture}", r"\node[anchor=north,text=otGreenDark,align=center] at (2.5,-.85) {mur : $5 \times 2{,}6 = 13$ m² ; à peindre : $13 - 2 = 11$ m²};" + "\n" + r"\end{tikzpicture}")
FIGURES["tr2270_q4"] = _barres_h([(r"il faut", 2.75, r"$2{,}75$ L", "otNavy!55"), (r"$1$ pot", 2.5, r"$2{,}5$ L : pas assez", "otOrange!60"),
                                  (r"$2$ pots", 5, r"$5$ L : assez", "otGreen!70")], 1.0, bas=r"on achète $2$ pots")
FIGURES["tr2271_q3"] = _pile([r"$0{,}1$ mL par seconde", r"$0{,}1 \times 86\,400 = 8\,640$ mL", r"$8{,}64$ L par jour"], [r"$1$ jour $= 86\,400$ s", r"$1\,000$ mL $= 1$ L"])
FIGURES["tr2272_q2"] = tikz(pave(0, 5.0, .3, 5.0 * 1.5 / 12, "$12$ m", "$1{,}5$ m", "$0{,}06$ m") + [
    r"\node[anchor=north,text=otGreenDark] at (2.5,-.9) {$V = 12 \times 1{,}5 \times 0{,}06 = 1{,}08$ m³};",
    r"\node[anchor=north,text=otMuted,font=\small] at (2.5,-1.45) {(épaisseur agrandie pour être visible)};"])
_s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (8.6,0);"]
for _k, (_t, _x) in enumerate(((r"lundi $8$ h", 0), (r"mardi $8$ h", 4.8), (r"mercredi $0$ h", 8.0))):
    _s += [r"\draw[otMuted,line width=.6pt] (%s,-.1) -- (%s,.1);" % (_f(_x), _f(_x)), r"\node[anchor=north,text=otInk,font=%s] at (%s,-.15) {%s};" % (PETIT, _f(_x), _t)]
_s += [r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.25) -- (4.8,.25);", r"\node[anchor=south,text=otNavy] at (2.4,.45) {$24$ h};",
       r"\draw[decorate,decoration={brace,amplitude=4pt},otGreenDark,line width=.7pt] (4.8,.25) -- (8.0,.25);", r"\node[anchor=south,text=otGreenDark] at (6.4,.45) {$16$ h};",
       r"\node[anchor=north,text=otGreenDark] at (4.0,-.7) {$40$ h $= 24$ h $+ 16$ h : fin dans la nuit de mardi à mercredi, à minuit};"]
FIGURES["tr2273_q3"] = _tz(*_s)
