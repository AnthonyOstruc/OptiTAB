# -*- coding: utf-8 -*-
"""Figures de la notion « Raisonnement et vocabulaire ensembliste » (MPSI / MP2I).

Style des livres OptiTAB (repris du livre MPSI, chapitre 1) : ensembles en bleu
marine, éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
"""

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!14}
\colorlet{otGreenSoft}{otGreen!30}
\colorlet{otOrangeSoft}{otOrange!28}
\tikzset{
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2.2mm]},shorten <=3pt,shorten >=3pt},
  flv/.style={otGreenDark,line width=1pt,-{Stealth[length=2.4mm]},shorten <=3pt,shorten >=3pt},
  ens/.style={otNavy,line width=0.8pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  sommet/.style={circle,draw=otNavy,line width=0.8pt,fill=white,minimum size=7mm,inner sep=0pt},
  sommetV/.style={circle,draw=otGreenDark,line width=1pt,fill=otGreenSoft,minimum size=7mm,inner sep=0pt,text=otGreenDark},
  sommetO/.style={circle,draw=otOrange!85!black,line width=1pt,fill=otOrangeSoft,minimum size=7mm,inner sep=0pt},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark},
}
"""


# --------------------------------------------------------------- outils
def ensemble(cx, elems, cote, nom, rx=0.9, pas=0.72, marge=0.45, verts=(), couleur="otNavy",
             dx_point=0.32, titre=True):
    """Patate verticale centrée en (cx, 0) ; renvoie (code TikZ, positions des points).

    cote = "g" : ensemble de départ (points du côté droit, étiquettes à gauche) ;
    cote = "d" : ensemble d'arrivée (points du côté gauche, étiquettes à droite).
    """
    n = len(elems)
    ry = pas * n / 2 + marge
    ys = [pas * (n - 1) / 2 - k * pas for k in range(n)]
    px = cx + (dx_point if cote == "g" else -dx_point)
    lignes = [rf"\draw[{couleur},line width=0.8pt] ({cx},0) ellipse ({rx} and {ry:.3f});"]
    if titre:
        lignes.append(rf"\node[text={couleur},anchor=south] at ({cx},{ry + 0.08:.3f}) {{${nom}$}};")
    pts = {}
    for e, y in zip(elems, ys):
        c = "otGreenDark" if e in verts else "otNavy"
        lignes.append(rf"\fill[{c}] ({px:.3f},{y:.3f}) circle (2pt);")
        if cote == "g":
            lignes.append(rf"\node[anchor=east,text={c},inner sep=1pt] at ({px - 0.1:.3f},{y:.3f}) {{${e}$}};")
        else:
            lignes.append(rf"\node[anchor=west,text={c},inner sep=1pt] at ({px + 0.1:.3f},{y:.3f}) {{${e}$}};")
        pts[e] = (px, y)
    return "\n".join(lignes), pts, ry


def fleches(ptsE, ptsF, couples, verts=()):
    out = []
    for a, b in couples:
        (x1, y1), (x2, y2) = ptsE[a], ptsF[b]
        st = "flv" if (a, b) in verts else "fl"
        out.append(rf"\draw[{st}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
    return "\n".join(out)


def tikz(corps, opts="line cap=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


# --------------------------------------------------------------- Venn
CA, CB, R = "(-0.38,0)", "(0.38,0)", 0.68
RECT = "(-1.5,-1.0) rectangle (1.5,1.0)"


def venn(fond, legende, x=0.0, y=0.0, couleur="otNavySoft", noms=("A", "B"), e=True):
    """Diagramme de Venn à deux ensembles ; `fond` : code de remplissage (coordonnées locales)."""
    corps = [rf"\begin{{scope}}[shift={{({x},{y})}}]"]
    corps.append(fond.replace("COUL", couleur))
    corps.append(rf"\draw[otMuted,line width=0.6pt,rounded corners=2mm] {RECT};")
    corps.append(rf"\draw[otNavy,line width=0.8pt] {CA} circle ({R});")
    corps.append(rf"\draw[otNavy,line width=0.8pt] {CB} circle ({R});")
    corps.append(rf"\node[text=otNavy] at (-1.2,0.72) {{${noms[0]}$}};")
    corps.append(rf"\node[text=otNavy] at (1.2,0.72) {{${noms[1]}$}};")
    if e:
        corps.append(r"\node[text=otMuted] at (-1.28,-0.74) {$E$};")
    if legende:
        corps.append(rf"\node[anchor=north,text=otInk] at (0,-1.08) {{{legende}}};")
    corps.append(r"\end{scope}")
    return "\n".join(corps)


F_UNION = rf"\fill[COUL] {CA} circle ({R}); \fill[COUL] {CB} circle ({R});"
F_INTER = rf"\begin{{scope}}\clip {CA} circle ({R}); \fill[COUL] {CB} circle ({R});\end{{scope}}"
F_DIFF = rf"\fill[COUL] {CA} circle ({R}); \begin{{scope}}\clip {CA} circle ({R}); \fill[white] {CB} circle ({R});\end{{scope}}"
F_COMPL = rf"\fill[COUL,rounded corners=2mm] {RECT}; \fill[white] {CA} circle ({R});"
F_DELTA = rf"\fill[COUL] {CA} circle ({R}); \fill[COUL] {CB} circle ({R}); \begin{{scope}}\clip {CA} circle ({R}); \fill[white] {CB} circle ({R});\end{{scope}}"


FIGURES = {}

# =============================================================== COURS
# --- schéma des trois récurrences
def _recurrence():
    lignes = []
    xs = [1.15 * k for k in range(5)]
    rangs = [("récurrence simple", 0.0, [0], [3]), ("récurrence double", -2.25, [0, 1], [2, 3]),
             ("récurrence forte", -4.5, [0], [0, 1, 2, 3])]
    for titre, y, init, utiles in rangs:
        nom = titre.split()[-1]
        lignes.append(rf"\node[anchor=south west,text=otNavy,font=\otMedium\fontsize{{9}}{{11}}\selectfont] at (-0.45,{y + 0.32:.2f}) {{{titre}}};")
        for k, x in enumerate(xs):
            st = "boiteV" if k in init else "boite"
            lignes.append(rf"\node[{st}] (r{nom}{k}) at ({x:.2f},{y}) {{$P({k})$}};")
        lignes.append(rf"\node[text=otMuted] at ({xs[-1] + 0.75:.2f},{y}) {{$\cdots$}};")
        for k in utiles:
            courbure = 20 + 8 * (3 - k)
            lignes.append(rf"\draw[otNavy,line width=0.75pt,-{{Stealth[length=2mm]}}] (r{nom}{k}.south) to[bend right={courbure}] (r{nom}4.south);")
    lignes.append(r"\node[noteF,anchor=north] at (2.45,-6.25) {en vert : l’initialisation ;\\flèches : ce qu’utilise l’hérédité\\pour obtenir $P(4)$};")
    return tikz("\n".join(lignes))


FIGURES["c_recurrence"] = _recurrence()

FIGURES["c_venn_ops"] = tikz("\n".join([
    venn(F_UNION, r"$A \cup B$", 0, 0),
    venn(F_INTER, r"$A \cap B$", 3.35, 0),
    venn(F_DIFF, r"$A \setminus B$", 0, -2.8),
    venn(F_COMPL, r"$\overline{A} = E \setminus A$", 3.35, -2.8),
]))

FIGURES["c_partition"] = tikz(r"""
\draw[otMuted,line width=0.7pt,rounded corners=2.5mm] (0,0) rectangle (6.2,3.2);
\draw[otNavy,line width=0.8pt] (2.1,0) .. controls (1.7,1.1) and (2.5,2.1) .. (1.95,3.2);
\draw[otNavy,line width=0.8pt] (4.2,0) .. controls (4.6,1.0) and (3.8,2.3) .. (4.35,3.2);
\draw[otNavy,line width=0.8pt] (1.98,1.62) .. controls (2.9,1.25) and (3.5,2.0) .. (4.13,1.55);
\node[text=otInk] at (1.0,1.6) {$A_1$};
\node[text=otInk] at (3.1,2.5) {$A_2$};
\node[text=otInk] at (3.1,0.7) {$A_3$};
\node[text=otInk] at (5.25,1.6) {$A_4$};
\node[text=otMuted,anchor=south west] at (0,3.25) {$E$};
""")

def _images_cours():
    l = []
    for dy, haut in ((0, True), (-4.9, False)):
        l.append(rf"\begin{{scope}}[shift={{(0,{dy})}}]")
        l.append(r"\draw[otNavy,line width=0.8pt] (0,0) ellipse (1.15 and 1.5);")
        l.append(r"\draw[otNavy,line width=0.8pt] (4.2,0) ellipse (1.15 and 1.5);")
        l.append(r"\node[text=otNavy,anchor=south] at (0,1.55) {$E$};")
        l.append(r"\node[text=otNavy,anchor=south] at (4.2,1.55) {$F$};")
        l.append(r"\draw[otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}] (1.2,1.25) .. controls (2.1,1.85) .. (3.0,1.25);")
        l.append(r"\node[text=otInk,anchor=south] at (2.1,1.72) {$f$};")
        if haut:
            l.append(r"\fill[otNavySoft] (0,-0.2) ellipse (0.68 and 0.8); \draw[otNavy,line width=0.7pt] (0,-0.2) ellipse (0.68 and 0.8);")
            l.append(r"\node[text=otNavy] at (0,-0.2) {$A$};")
            l.append(r"\fill[otGreenSoft] (4.2,-0.2) ellipse (0.68 and 0.8); \draw[otGreenDark,line width=0.7pt] (4.2,-0.2) ellipse (0.68 and 0.8);")
            l.append(r"\node[text=otGreenDark] at (4.2,-0.2) {$f(A)$};")
            l.append(r"\draw[flv] (0.68,-0.2) -- (3.52,-0.2);")
            l.append(r"\node[noteF,anchor=north] at (2.1,-1.6) {image directe : $f(A)$ regroupe\\les images des éléments de $A$};")
        else:
            l.append(r"\fill[otGreenSoft] (0,-0.2) ellipse (0.78 and 0.85); \draw[otGreenDark,line width=0.7pt] (0,-0.2) ellipse (0.78 and 0.85);")
            l.append(r"\node[text=otGreenDark] at (0,-0.2) {$f^{-1}(B)$};")
            l.append(r"\fill[otNavySoft] (4.2,-0.2) ellipse (0.68 and 0.8); \draw[otNavy,line width=0.7pt] (4.2,-0.2) ellipse (0.68 and 0.8);")
            l.append(r"\node[text=otNavy] at (4.2,-0.2) {$B$};")
            l.append(r"\draw[otGreenDark,line width=1pt,{Stealth[length=2.4mm]}-,shorten <=3pt,shorten >=3pt] (0.78,-0.2) -- (3.52,-0.2);")
            l.append(r"\node[noteF,anchor=north] at (2.1,-1.6) {image réciproque : $f^{-1}(B)$\\regroupe les antécédents\\des éléments de $B$};")
        l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["c_images"] = _images_cours()


def _composee():
    e, pE, _ = ensemble(0, ["x"], "g", "E", rx=0.6, marge=0.75, dx_point=0.22)
    f_, pF, _ = ensemble(2.55, ["f(x)"], "d", "F", rx=0.85, marge=0.75, dx_point=0.45)
    g_, pG, _ = ensemble(5.4, [r"g(f(x))"], "d", "G", rx=1.0, marge=0.75, dx_point=0.6, verts=("g(f(x))",))
    l = [e, f_, g_]
    (x1, y1), (x2, y2), (x3, y3) = pE["x"], pF["f(x)"], pG["g(f(x))"]
    l.append(rf"\draw[fl] ({x1},{y1}) -- ({x2},{y2}) node[midway,above,text=otInk] {{$f$}};")
    l.append(rf"\draw[fl] ({x2 + 0.9:.2f},{y2}) -- ({x3},{y3}) node[midway,above,text=otInk] {{$g$}};")
    l.append(rf"\draw[flv] ({x1},{y1 - 0.12}) .. controls (1.5,-1.75) and (3.8,-1.75) .. ({x3},{y3 - 0.12});")
    l.append(r"\node[text=otGreenDark,anchor=north] at (2.7,-1.42) {$g \circ f$};")
    return tikz("\n".join(l))


FIGURES["c_composee"] = _composee()


def _inj_surj():
    l = []
    for dx, (m, n), couples, t1, t2 in (
        (0.0, (3, 4), [(0, 0), (1, 1), (2, 3)], "injective,", "non surjective"),
        (2.45, (4, 3), [(0, 0), (1, 0), (2, 1), (3, 2)], "surjective,", "non injective"),
        (4.9, (3, 3), [(0, 1), (1, 0), (2, 2)], "bijective", r"\phantom{x}"),
    ):
        l.append(rf"\draw[otNavy,line width=0.8pt] ({dx + 0.05:.2f},0) ellipse (0.36 and 1.25);")
        l.append(rf"\draw[otNavy,line width=0.8pt] ({dx + 1.55:.2f},0) ellipse (0.36 and 1.25);")
        ya = [0.78 * (m - 1) / 2 - 0.78 * k for k in range(m)] if m == 3 else [0.9, 0.3, -0.3, -0.9]
        yb = [0.78 * (n - 1) / 2 - 0.78 * k for k in range(n)] if n == 3 else [0.9, 0.3, -0.3, -0.9]
        for y in ya:
            l.append(rf"\fill[otNavy] ({dx + 0.1:.2f},{y:.2f}) circle (2pt);")
        for y in yb:
            l.append(rf"\fill[otNavy] ({dx + 1.5:.2f},{y:.2f}) circle (2pt);")
        for a, b in couples:
            l.append(rf"\draw[fl] ({dx + 0.1:.2f},{ya[a]:.2f}) -- ({dx + 1.5:.2f},{yb[b]:.2f});")
        l.append(rf"\node[anchor=north,text=otInk,align=center,font=\small] at ({dx + 0.8:.2f},-1.38) {{{t1}\\{t2}}};")
    return tikz("\n".join(l))


FIGURES["c_inj_surj"] = _inj_surj()

FIGURES["c_graphe_relation"] = tikz(r"""
\node[sommet] (1) at (0,0) {$1$};
\node[sommet] (2) at (2.8,0) {$2$};
\node[sommet] (3) at (0,2.1) {$3$};
\node[sommet] (4) at (2.8,2.1) {$4$};
\draw[otNavy,line width=0.75pt,-{Stealth[length=2.2mm]}] (1) -- (2);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2.2mm]}] (1) -- (3);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2.2mm]}] (1) -- (4);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2.2mm]}] (2) -- (4);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2mm]}] (1) to[out=200,in=250,looseness=7] (1);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2mm]}] (2) to[out=290,in=340,looseness=7] (2);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2mm]}] (3) to[out=110,in=160,looseness=7] (3);
\draw[otNavy,line width=0.75pt,-{Stealth[length=2mm]}] (4) to[out=20,in=70,looseness=7] (4);
\node[noteF,anchor=north] at (1.4,-0.95) {flèche de $x$ vers $y$ : $x$ divise $y$};
""")

def _classes_mod3():
    l = []
    for k, (cx, elems) in enumerate(((0, [0, 3, 6]), (2.0, [1, 4, 7]), (4.0, [2, 5, 8]))):
        coul = ["otNavySoft", "otGreenSoft", "otOrangeSoft"][k]
        bord = ["otNavy", "otGreenDark", "otOrange!85!black"][k]
        l.append(rf"\fill[{coul}] ({cx},0) ellipse (0.75 and 1.3); \draw[{bord},line width=0.8pt] ({cx},0) ellipse (0.75 and 1.3);")
        for j, v in enumerate(elems):
            l.append(rf"\node[text=otInk] at ({cx},{0.72 - 0.72 * j:.2f}) {{${v}$}};")
        l.append(rf"\node[text={bord},anchor=south] at ({cx},1.35) {{$\mathrm{{cl}}({k})$}};")
    l.append(r"\draw[otMuted,line width=0.6pt,rounded corners=2.5mm] (-1.0,-1.55) rectangle (5.0,2.0);")
    l.append(r"\node[noteF,anchor=north] at (2.0,-1.65) {les entiers de $0$ à $8$, répartis\\dans les trois classes modulo $3$};")
    return tikz("\n".join(l))


FIGURES["c_classes_mod3"] = _classes_mod3()

FIGURES["c_hasse_parties"] = tikz(r"""
\node[boite] (v) at (0,0) {$\varnothing$};
\node[boite] (a) at (-1.85,1.5) {$\{1\}$};
\node[boite] (b) at (0,1.5) {$\{2\}$};
\node[boite] (c) at (1.85,1.5) {$\{3\}$};
\node[boite] (ab) at (-1.85,3.0) {$\{1,2\}$};
\node[boite] (ac) at (0,3.0) {$\{1,3\}$};
\node[boite] (bc) at (1.85,3.0) {$\{2,3\}$};
\node[boite] (abc) at (0,4.5) {$\{1,2,3\}$};
\foreach \u/\w in {v/a,v/b,v/c,a/ab,a/ac,b/ab,b/bc,c/ac,c/bc,ab/abc,ac/abc,bc/abc}{\draw[otNavy,line width=0.7pt] (\u) -- (\w);}
\node[noteF,anchor=north] at (0,-0.55) {un trait montant de $X$ à $Y$ :\\$X \subset Y$, sans intermédiaire};
""")

# =============================================================== EXERCICES
# --- nouveau-3 : produit cartésien
def _carres(corrige):
    u = 1.45
    l = [rf"\begin{{scope}}[x={u}cm,y={u}cm]"]
    l.append(r"\fill[otNavySoft] (0,0) rectangle (2,2);")
    l.append(r"\fill[otOrangeSoft,opacity=0.75] (1,1) rectangle (3,3);")
    if corrige:
        l.append(r"\fill[otGreenSoft] (1,1) rectangle (2,2);")
        l.append(r"\draw[otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (0,0) rectangle (3,3);")
    l.append(r"\draw[otNavy,line width=0.9pt] (0,0) rectangle (2,2);")
    l.append(r"\draw[otOrange!85!black,line width=0.9pt] (1,1) rectangle (3,3);")
    if corrige:
        l.append(r"\draw[otGreenDark,line width=1pt] (1,1) rectangle (2,2);")
    l.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (-0.25,0) -- (3.6,0);")
    l.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,-0.25) -- (0,3.6);")
    for t in (1, 2, 3):
        l.append(rf"\draw[otMuted,line width=0.5pt] ({t},-0.05) -- ({t},0.05); \node[anchor=north,text=otMuted,font=\otRegular\fontsize{{9}}{{10}}\selectfont] at ({t},-0.07) {{{t}}};")
        l.append(rf"\draw[otMuted,line width=0.5pt] (-0.05,{t}) -- (0.05,{t}); \node[anchor=east,text=otMuted,font=\otRegular\fontsize{{9}}{{10}}\selectfont] at (-0.07,{t}) {{{t}}};")
    l.append(r"\node[anchor=north east,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont] at (-0.05,-0.05) {0};")
    l.append(r"\node[text=otNavy] at (0.55,0.5) {$A \times B$};")
    l.append(r"\node[text=otOrange!80!black] at (2.45,2.5) {$C \times D$};")
    if corrige:
        l.append(r"\fill[otGreenDark] (0,3) circle (2.4pt);")
        l.append(r"\node[text=otGreenDark,anchor=south west] at (0.06,3.06) {$(0, 3)$};")
    l.append(r"\end{scope}")
    if corrige:
        l.append(rf"\node[noteV,anchor=north] at ({1.5 * u},{-0.45 * u}) {{en vert : $(A \times B) \cap (C \times D) = [1\,;2]^2$\\en pointillés : $[0\,;3]^2$}};")
    return tikz("\n".join(l))


FIGURES["n3_carres"] = _carres(False)
FIGURES["n3_carres_corrige"] = _carres(True)


# --- nouveau-4 : patates et sinus
def _patates4(corrige):
    E = ["1", "2", "3", "4", "5"]
    F = ["a", "b", "c", "d"]
    vE = ("1", "3") if corrige else ()
    vF = ("a", "d") if corrige else ()
    cE, pE, _ = ensemble(0, E, "g", "E", rx=0.85, pas=0.75, verts=vE)
    cF, pF, ryF = ensemble(3.6, F, "d", "F", rx=0.85, pas=0.85, marge=0.55, verts=vF)
    couples = [("1", "a"), ("2", "b"), ("3", "a"), ("4", "c"), ("5", "b")]
    l = [cE, cF, fleches(pE, pF, couples, verts=[("1", "a"), ("3", "a")] if corrige else [])]
    l.append(r"\node[text=otInk,anchor=south] at (1.8,2.15) {$f$};")
    if corrige:
        l.append(r"\node[noteV,anchor=north] at (1.8,-2.55) {en vert : $f^{-1}(\{a\}) = \{1, 3\}$ ;\\$d$ n’a aucun antécédent};")
    return tikz("\n".join(l))


FIGURES["n4_patates"] = _patates4(False)
FIGURES["n4_patates_corrige"] = _patates4(True)

FIGURES["n4_sinus"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=6.2cm, height=4.2cm, xmin=-0.7, xmax=4.3, ymin=-1.35, ymax=1.45,
  xtick={1.5708,3.14159,3.66519}, xticklabels={}, ytick={-1,1}, yticklabels={$-1$,$1$}, grid=none]
  \addplot[courbe, domain=-0.2:4.15] {sin(x)};
  \sol{0}{3.66519}
  \draw[otGreen,line width=3pt,line cap=butt,opacity=0.9] (axis cs:0,-0.5) -- (axis cs:0,1);
  \guides{1.5708}{1}
  \draw[guide] (axis cs:3.66519,0) -- (axis cs:3.66519,-0.5) -- (axis cs:0,-0.5);
  \pnt[otGreenDark]{1.5708}{1} \pnt[otGreenDark]{3.66519}{-0.5}
  \node[anchor=east,text=otGreenDark,fill=white,inner sep=1pt] at (axis cs:-0.12,-0.5) {$-\frac{1}{2}$};
  \node[anchor=south west,text=otNavy] at (axis cs:2.1,0.82) {$y = \sin x$};
\end{axis}
\end{tikzpicture}"""

# --- nouveau-6 : racine carrée
FIGURES["n6_racine"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=4.9cm, height=4.8cm, xmin=-2.5, xmax=4.4, ymin=-2.7, ymax=3.3,
  xtick={-1,1,2,3,4}, ytick={-2,-1,1,2,3}, yticklabels={$-2$,$-1$,,$2$,$3$}, grid=major]
  % graduation 1 sous le trait : la courbe de sqrt(x+2) passe juste au-dessus
  \node[anchor=north east,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont,inner sep=1.2pt] at (axis cs:0,1) [xshift=-1pt,yshift=-1pt] {$1$};
  \addplot[otMuted, line width=1pt, domain=-2.5:3.2] {x};
  \addplot[courbe, domain=-2:4.3, samples=200] {sqrt(x+2)};
  \addplot[otOrange, line width=1.1pt, dash pattern=on 4pt off 2.5pt, domain=-2:4.3, samples=200] {-sqrt(x+2)};
  \pnt[otGreenDark]{2}{2}
  \pnt[otOrange]{-1}{-1}
  \node[anchor=west,text=otMuted] at (axis cs:3.25,3.2) {$y = x$};
  \node[anchor=west,text=otNavy] at (axis cs:4.35,2.49) {$y = \sqrt{x + 2}$};
  \node[anchor=west,text=otOrange!80!black] at (axis cs:4.35,-2.49) {$y = -\sqrt{x + 2}$};
\end{axis}
\node[noteV,anchor=north] at (2.9,-0.3) {en vert : la solution $2$ ;};
\node[noteO,anchor=north] at (2.9,-0.7) {en orange : $-1$, solution\\de $-\sqrt{x + 2} = x$};
\end{tikzpicture}"""


# --- nouveau-7 : chevaux et décomposition binaire
def _chevaux(corrige):
    l = []
    if not corrige:
        for k in range(5):
            l.append(rf"\node[sommet] (h{k}) at ({1.3 * k:.2f},0) {{${k + 1}$}};")
        l.append(r"\draw[otNavy,line width=0.9pt,rounded corners=3mm] (-0.55,-0.45) rectangle (4.45,0.95);")
        l.append(r"\draw[otOrange!85!black,line width=0.9pt,rounded corners=3mm,dash pattern=on 4pt off 2pt] (0.75,-0.95) rectangle (5.75,0.45);")
        l.append(r"\node[anchor=south,text=otNavy] at (1.95,1.0) {les $n$ premiers};")
        l.append(r"\node[anchor=north,text=otOrange!80!black] at (3.25,-1.0) {les $n$ derniers};")
    else:
        l.append(r"\node[sommet] (h0) at (0,0) {$1$};")
        l.append(r"\node[sommetO] (h1) at (2.6,0) {$2$};")
        l.append(r"\draw[otNavy,line width=0.9pt,rounded corners=3mm] (-0.6,-0.6) rectangle (0.6,0.6);")
        l.append(r"\draw[otOrange!85!black,line width=0.9pt,rounded corners=3mm,dash pattern=on 4pt off 2pt] (2.0,-0.6) rectangle (3.2,0.6);")
        l.append(r"\node[anchor=south,text=otNavy] at (0,0.65) {le premier};")
        l.append(r"\node[anchor=south,text=otOrange!80!black] at (2.6,0.65) {le dernier};")
        l.append(r"\node[noteV,anchor=north] at (1.3,-0.75) {pour $n + 1 = 2$ : aucun cheval commun,\\les deux couleurs peuvent différer};")
    return tikz("\n".join(l))


FIGURES["n7_chevaux"] = _chevaux(False)
FIGURES["n7_chevaux_corrige"] = _chevaux(True)


def _chaine100():
    vals = [100, 50, 25, 12, 6, 3, 1]
    listes = ["[2, 5, 6]", "[1, 4, 5]", "[0, 3, 4]", "[2, 3]", "[1, 2]", "[0, 1]", "[0]"]
    l = []
    for k, (v, li) in enumerate(zip(vals, listes)):
        y = -0.95 * k
        l.append(rf"\node[boite,minimum width=11mm] (c{k}) at (0,{y:.2f}) {{${v}$}};")
        l.append(rf"\node[anchor=east,text=otGreenDark,font=\ttfamily\small] at (-0.95,{y:.2f}) {{{li}}};")
    for k in range(6):
        y = -0.95 * k - 0.475
        regle = r"$n / 2$" if vals[k] % 2 == 0 else r"$(n - 1) / 2$"
        l.append(rf"\draw[otNavy,line width=0.75pt,-{{Stealth[length=2mm]}}] (c{k}) -- (c{k + 1});")
        l.append(rf"\node[anchor=west,text=otMuted,font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at (0.25,{y:.2f}) {{{regle}}};")
    l.append(r"\node[noteV,anchor=south east] at (-0.75,0.45) {exposants renvoyés};")
    l.append(r"\node[noteF,anchor=south west] at (-0.4,0.45) {appels successifs};")
    return tikz("\n".join(l))


FIGURES["n7_chaine100"] = _chaine100()

# --- nouveau-8 : différence symétrique
FIGURES["n8_venn"] = tikz(venn("", "", 0, 0))
FIGURES["n8_venn_delta"] = tikz(venn(F_DELTA, r"$A \,\Delta\, B$ (en vert)", 0, 0, couleur="otGreenSoft"))
FIGURES["n8_venn3"] = tikz(r"""
\fill[otGreenSoft,even odd rule] (-0.5,0.3) circle (0.85) (0.5,0.3) circle (0.85) (0,-0.55) circle (0.85);
\draw[otMuted,line width=0.6pt,rounded corners=2mm] (-1.95,-1.65) rectangle (1.95,1.5);
\draw[otNavy,line width=0.8pt] (-0.5,0.3) circle (0.85);
\draw[otNavy,line width=0.8pt] (0.5,0.3) circle (0.85);
\draw[otNavy,line width=0.8pt] (0,-0.55) circle (0.85);
\node[text=otNavy] at (-1.55,1.08) {$A$};
\node[text=otNavy] at (1.55,1.08) {$B$};
\node[text=otNavy] at (1.25,-1.25) {$C$};
\node[text=otMuted] at (-1.65,-1.35) {$E$};
\node[noteV,anchor=north] at (0,-1.75) {en vert : $(A \,\Delta\, B) \,\Delta\, C$, éléments\\d’un nombre impair des trois ensembles};
""")


# --- nouveau-9 : contre-exemple et inclusion
def _n9_contre():
    cE, pE, _ = ensemble(0, ["1", "2"], "g", "E", rx=0.8, pas=0.9, marge=0.55)
    cF, pF, _ = ensemble(3.4, ["a"], "d", "F", rx=0.7, marge=0.75, verts=("a",))
    l = [cE, cF, fleches(pE, pF, [("1", "a"), ("2", "a")])]
    l.append(r"\node[text=otMuted,anchor=east] at (-0.95,0.45) {$A = \{1\}$};")
    l.append(r"\node[text=otMuted,anchor=east] at (-0.95,-0.45) {$A' = \{2\}$};")
    l.append(r"\node[noteV,anchor=north] at (1.4,-1.45) {$f(A \cap A') = f(\varnothing) = \varnothing$\\mais $f(A) \cap f(A') = \{a\}$};")
    return tikz("\n".join(l))


FIGURES["n9_contre_exemple"] = _n9_contre()

FIGURES["n9_inclusion"] = tikz(r"""
\draw[otNavy,line width=0.8pt] (0,0) ellipse (1.45 and 1.7);
\draw[otNavy,line width=0.8pt] (4.0,0) ellipse (1.0 and 1.7);
\node[text=otNavy,anchor=south] at (0,1.75) {$E$};
\node[text=otNavy,anchor=south] at (4.0,1.75) {$F$};
\fill[otNavySoft] (-0.35,0.45) ellipse (0.7 and 0.62);
\draw[otNavy,line width=0.7pt] (-0.35,0.45) ellipse (0.7 and 0.62);
\node[text=otNavy] at (-0.68,0.68) {$A$};
\fill[otNavy] (-0.05,0.3) circle (2pt);
\node[anchor=east,text=otNavy] at (-0.13,0.3) {$x$};
\draw[otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2pt] (-0.12,0.0) ellipse (1.12 and 1.25);
\fill[otGreenDark] (0.15,-0.8) circle (2pt);
\node[anchor=east,text=otGreenDark] at (0.05,-0.8) {$x'$};
\fill[otGreenSoft] (4.0,0.2) ellipse (0.6 and 0.7);
\draw[otGreenDark,line width=0.7pt] (4.0,0.2) ellipse (0.6 and 0.7);
\fill[otNavy] (3.8,0.2) circle (2pt);
\node[anchor=west,text=otNavy] at (3.88,0.2) {$y$};
\node[text=otGreenDark,anchor=north] at (4.0,-0.55) {$f(A)$};
\draw[fl] (-0.05,0.3) -- (3.8,0.2);
\draw[flv] (0.15,-0.8) -- (3.8,0.2);
\node[noteV,anchor=north] at (1.9,-1.8) {en pointillés verts : $f^{-1}\big(f(A)\big)$,\\qui contient $x' \notin A$};
""")


# --- nouveau-10 : composée et bijection h
def _n10_compo():
    cE, pE, _ = ensemble(0, ["a"], "g", "E", rx=0.65, marge=0.7)
    cF, pF, _ = ensemble(2.9, ["b", "c"], "d", "F", rx=0.75, pas=1.0, marge=0.5, verts=("c",))
    cG, pG, _ = ensemble(5.8, ["d"], "d", "G", rx=0.65, marge=0.7)
    l = [cE, cF, cG]
    (xa, ya), (xb, yb), (xc, yc), (xd, yd) = pE["a"], pF["b"], pF["c"], pG["d"]
    l.append(rf"\draw[fl] ({xa},{ya}) -- ({xb},{yb});")
    l.append(rf"\draw[fl] ({xb + 0.45:.2f},{yb}) -- ({xd},{yd});")
    l.append(rf"\draw[fl] ({xc + 0.45:.2f},{yc}) -- ({xd},{yd});")
    l.append(r"\node[text=otInk,anchor=south] at (1.25,1.35) {$f$};")
    l.append(r"\node[text=otInk,anchor=south] at (4.35,1.35) {$g$};")
    l.append(r"\node[noteV,anchor=north] at (2.9,-1.45) {$c$ : non atteint par $f$, et $g(b) = g(c)$ ;\\pourtant $g \circ f : a \mapsto d$ est bijective};")
    return tikz("\n".join(l))


FIGURES["n10_composee"] = _n10_compo()

FIGURES["n10_h"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=6.2cm, height=4.0cm, xmin=-6.5, xmax=6.5, ymin=-1.5, ymax=1.5,
  xtick={-6,-3,3,6}, ytick={-1,1}, grid=major]
  \draw[asymptote] (axis cs:-6.5,1) -- (axis cs:6.5,1);
  \draw[asymptote] (axis cs:-6.5,-1) -- (axis cs:6.5,-1);
  \addplot[courbe, domain=-6.4:6.4, samples=200] {x/(1+abs(x))};
  \node[anchor=south west,text=otNavy] at (axis cs:-6.2,0.25) {$y = \frac{x}{1 + |x|}$};
  \node[note,anchor=south east] at (axis cs:6.4,1.06) {asymptote $y = 1$};
  \node[note,anchor=north west] at (axis cs:-6.4,-1.06) {asymptote $y = -1$};
\end{axis}
\end{tikzpicture}"""


# --- nouveau-11 : relations
def _graphe11(corrige):
    import math
    pos = {}
    for k in range(5):
        a = math.radians(90 - 72 * k)
        pos[k + 1] = (1.75 * math.cos(a), 1.75 * math.sin(a))
    l = []
    for v, (x, y) in pos.items():
        st = "sommet"
        if corrige:
            st = "sommetV" if v % 2 == 1 else "sommetO"
        l.append(rf"\node[{st}] (s{v}) at ({x:.3f},{y:.3f}) {{${v}$}};")
    for a, b in ((1, 3), (3, 5), (5, 1), (2, 4)):
        coul = "otNavy"
        if corrige:
            coul = "otGreenDark" if a % 2 == 1 else "otOrange!85!black"
        l.append(rf"\draw[{coul},line width=0.8pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] (s{a}) -- (s{b});")
    for v, (x, y) in pos.items():
        ang = math.degrees(math.atan2(y, x))
        l.append(rf"\draw[otNavy,line width=0.75pt,-{{Stealth[length=2mm]}}] (s{v}) to[out={ang + 28:.0f},in={ang - 28:.0f},looseness=7] (s{v});")
    if corrige:
        l.append(r"\node[noteV,anchor=north] at (0,-2.65) {en vert : $\mathrm{cl}(1) = \{1, 3, 5\}$};")
        l.append(r"\node[noteO,anchor=north] at (0,-3.05) {en orange : $\mathrm{cl}(2) = \{2, 4\}$};")
    return tikz("\n".join(l))


FIGURES["n11_graphe"] = _graphe11(False)
FIGURES["n11_graphe_classes"] = _graphe11(True)

FIGURES["n11_cercles"] = tikz(r"""
\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (-2.6,0) -- (2.8,0);
\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,-2.6) -- (0,2.8);
\node[anchor=west,text=otMuted] at (2.85,0) {$x$};
\node[anchor=south,text=otMuted] at (0,2.85) {$y$};
\foreach \r in {0.6,1.2,1.8,2.4}{\draw[otGreenDark,line width=0.9pt] (0,0) circle (\r);}
\fill[otGreenDark] (0,0) circle (2.4pt);
\node[anchor=north east,text=otGreenDark,inner sep=1pt] at (-0.06,-0.06) {$O$};
\fill[otNavy] ({1.8*cos(40)},{1.8*sin(40)}) circle (2.3pt);
\node[anchor=south west,text=otNavy,inner sep=1pt] at ({1.8*cos(40)+0.05},{1.8*sin(40)+0.05}) {$M$};
\node[noteV,anchor=north] at (0,-2.75) {chaque cercle de centre $O$ est une classe ;\\le singleton $\{O\}$ aussi};
""")

FIGURES["n11_congruence"] = tikz(r"""
\begin{scope}[x=1.2cm]
\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (-2.4,0) -- (2.9,0);
\draw[otGreen,line width=3pt,line cap=butt] (0,0) -- (1,0);
\fill[otGreenDark] (0,0) circle (2.5pt);
\draw[otGreenDark,fill=white,line width=1pt] (1,0) circle (2.5pt);
\foreach \k/\t in {-2/{-2c},-1/{-c},2/{2c}}{\draw[otMuted,line width=0.5pt] (\k,-0.07) -- (\k,0.07); \node[anchor=north,text=otMuted] at (\k,-0.1) {$\t$};}
\node[anchor=north,text=otGreenDark] at (0,-0.12) {$0$};
\node[anchor=north,text=otGreenDark] at (1,-0.12) {$c$};
\foreach \x in {-1.6,-0.6,1.4,2.4}{\fill[otNavy] (\x,0) circle (2.3pt);}
\fill[otGreenDark] (0.4,0) circle (2.6pt);
\node[anchor=south,text=otNavy] at (-1.6,0.12) {$x - 3c$};
\node[anchor=south,text=otNavy] at (-0.6,0.12) {$x - 2c$};
\node[anchor=south,text=otGreenDark] at (0.4,0.12) {$r$};
\node[anchor=south,text=otNavy] at (1.4,0.12) {$x$};
\node[anchor=south,text=otNavy] at (2.4,0.12) {$x + c$};
\node[noteV,anchor=north] at (0.25,-0.75) {la classe de $x$ ne rencontre $[0\,;c[$ qu’en un point :\\$r = x - c\lfloor x/c \rfloor$};
\end{scope}
""")

FIGURES["n11_hasse12"] = tikz(r"""
\node[sommetV] (1) at (0,0) {$1$};
\node[sommetV] (2) at (-1.2,1.3) {$2$};
\node[sommetV] (3) at (1.2,1.3) {$3$};
\node[sommetV] (4) at (-1.2,2.6) {$4$};
\node[sommetV] (6) at (1.2,2.6) {$6$};
\node[sommetV,minimum size=8mm] (12) at (0,3.9) {$12$};
\foreach \u/\w in {1/2,1/3,2/4,2/6,3/6,4/12,6/12}{\draw[otGreenDark,line width=0.9pt] (\u) -- (\w);}
\node[noteF,anchor=north] at (0,-0.55) {$4$ et $6$ ne sont pas comparables};
""")

FIGURES["n11_ordre_produit"] = tikz(r"""
\fill[otGreenSoft] (0,0) rectangle (2.4,1.7);
\fill[otGreenSoft] (0,0) rectangle (-2.4,-1.7);
\fill[otOrangeSoft] (0,0) rectangle (-2.4,1.7);
\fill[otOrangeSoft] (0,0) rectangle (2.4,-1.7);
\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (-2.4,0) -- (2.4,0);
\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,-1.7) -- (0,1.7);
\fill[otNavy] (0,0) circle (2.5pt);
\node[anchor=north west,text=otNavy,inner sep=1.5pt] at (0.05,-0.05) {$P(a, b)$};
\node[text=otGreenDark,align=center] at (1.3,0.95) {points\\$\succcurlyeq P$};
\node[text=otGreenDark,align=center] at (-1.3,-0.95) {points\\$\preccurlyeq P$};
\node[text=otOrange!80!black,align=center] at (-1.3,0.95) {non\\comparables};
\node[text=otOrange!80!black,align=center] at (1.3,-1.0) {non\\comparables};
""")


# --- nouveau-12 : Cantor et zigzag
def _cantor(corrige):
    E = ["1", "2", "3"]
    PE = [r"\varnothing", r"\{1\}", r"\{2\}", r"\{3\}", r"\{1,2\}", r"\{1,3\}", r"\{2,3\}", r"\{1,2,3\}"]
    cE, pE, _ = ensemble(0, E, "g", "E", rx=0.8, pas=0.9, marge=0.55, verts=("2",) if corrige else ())
    cF, pF, ryF = ensemble(3.9, PE, "d", r"\mathcal{P}(E)", rx=1.45, pas=0.56, marge=0.95, dx_point=0.62,
                           verts=(r"\{2\}",) if corrige else ())
    l = [cE, cF, fleches(pE, pF, [("1", r"\{1,2\}"), ("2", r"\varnothing"), ("3", r"\{1,3\}")])]
    l.append(r"\node[text=otInk,anchor=south] at (1.65,1.75) {$\varphi$};")
    if corrige:
        x, y = pF[r"\{2\}"]
        l.append(rf"\node[noteV,anchor=north] at (2.2,{-ryF - 0.15:.2f}) {{en vert : $D = \{{2\}}$, où n’arrive aucune flèche}};")
    return tikz("\n".join(l))


FIGURES["n12_cantor"] = _cantor(False)
FIGURES["n12_cantor_corrige"] = _cantor(True)

FIGURES["n12_zigzag"] = tikz(r"""
\begin{scope}[x=0.95cm]
\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (-3.6,0) -- (3.7,0);
\foreach \x in {-3,-2,-1,0,1,2,3}{\fill[otNavy] (\x,0) circle (2.2pt); \node[anchor=north,text=otMuted] at (\x,-0.1) {$\x$};}
\foreach \x/\n in {0/0,-1/1,1/2,-2/3,2/4,-3/5,3/6}{\node[circle,fill=otGreen,inner sep=0pt,minimum size=5.4mm,text=white,font=\otMedium\fontsize{9}{10}\selectfont] at (\x,0.62) {\n};}
\node[noteV,anchor=south] at (0,1.0) {dans chaque pastille : le rang $n$ tel que $f(n)$\\soit l’entier relatif placé dessous};
\end{scope}
""")

XLAB = {
    "n4_sinus": [(1.5708, "c", r"\frac{\pi}{2}"), (3.14159, "g", r"\pi"), (3.66519, "h", r"\frac{7\pi}{6}")],
}


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cn_cs_droite():
    s = [r"\begin{tikzpicture}[x=.62cm,y=1cm,line cap=round]"]
    lignes = [(0, r"$x > 2$", [(2, 5.6)], "otGreenDark"),
              (-1.25, r"$x^2 > 4$", [(-5.6, -2), (2, 5.6)], "otNavy")]
    for oy, nom, rayons, c in lignes:
        s.append(r"\draw[-{Stealth[length=2mm]},otMuted,line width=.6pt] (-5.8,%.2f) -- (6,%.2f);" % (oy, oy))
        for t in (-2, 0, 2):
            s.append(r"\draw[otMuted,line width=.5pt] (%d,%.2f) -- (%d,%.2f);" % (t, oy - .08, t, oy + .08))
            s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%d,%.2f) {$%d$};" % (t, oy - .1, t))
        for a, b in rayons:
            s.append(r"\draw[%s,line width=2.6pt,opacity=.85] (%.2f,%.2f) -- (%.2f,%.2f);" % (c, a, oy + .22, b, oy + .22))
            for e in (a, b):
                if abs(e) == 2:
                    s.append(r"\draw[%s,fill=white,line width=1pt] (%.2f,%.2f) circle (2.6pt);" % (c, e, oy + .22))
        s.append(r"\node[anchor=east,text=%s] at (-6.1,%.2f) {%s};" % (c, oy + .1, nom))
    s.append(r"\fill[otOrange!85!black] (-3,-1.03) circle (2.2pt);")
    s.append(r"\node[anchor=south,text=otOrange!85!black,font=\small] at (-3,-.9) {$x = -3$};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (0,-1.8) {la zone verte est contenue dans la zone bleue :\\$x > 2$ est \textbf{suffisante} pour $x^2 > 4$ ; $x^2 > 4$ est \textbf{nécessaire} pour $x > 2$\\$x = -3$ est dans la zone bleue, pas dans la verte : la réciproque est fausse};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def disjonction_cas():
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=4.6cm, xmin=-3.1, xmax=3.3, ymin=-0.3, ymax=5.4,
  xtick={-1,1}, ytick={2,4}, xlabel={$x$}, ylabel={$y$}]
  \draw[seuil] (axis cs:-3.1,2) -- (axis cs:3.2,2);
  \addplot[courbe, domain=-2.6:-1, samples=2] {-2*x};
  \addplot[otGreenDark, line width=1.6pt, domain=-1:1, samples=2] {2};
  \addplot[courbe, domain=1:2.6, samples=2] {2*x};
  \node[text=otNavy,anchor=north] at (axis cs:-2.05,-0.75) {$S(x) = -2x$};
  \node[text=otGreenDark,anchor=north] at (axis cs:0,-0.75) {$S(x) = 2$};
  \node[text=otNavy,anchor=north] at (axis cs:2.15,-0.75) {$S(x) = 2x$};
  \node[note,text=otOrange!85!black,anchor=north] at (axis cs:-2.15,1.75) {$y = 2$};
\end{axis}
\end{tikzpicture}"""


FIGURES["cours_cn_cs"] = cn_cs_droite()
FIGURES["cours_disjonction_cas"] = disjonction_cas()
