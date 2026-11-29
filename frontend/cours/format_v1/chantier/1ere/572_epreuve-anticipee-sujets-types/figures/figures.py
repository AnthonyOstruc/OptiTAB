# -*- coding: utf-8 -*-
"""Figures de la notion 572 « Épreuve anticipée : sujets types » (Première, 27/11).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]
Moteur d’arbres pondérés repris de la notion 183, diagramme en boîte repris de la notion 571 ;
toutes les courbes, points et valeurs sont calculés à partir des données des trois sujets.
"""
import random
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 40

PREAMBULE_EXTRA = r"""
\tikzset{
  evt/.style={font=\normalsize, text=otNavy, inner sep=2.4pt},
  branche/.style={otNavy!65, line width=0.8pt, line cap=round},
  brancheV/.style={otGreenDark, line width=1.6pt, line cap=round},
  poids/.style={font=\small, text=otInk, inner sep=1.7pt},
  poidsV/.style={poids, text=otGreenDark},
  issue/.style={font=\small, text=otMuted, anchor=west, inner sep=1.5pt},
  issueV/.style={issue, text=otGreenDark},
  racine/.style={fill=otNavy},
  legende/.style={font=\otRegular\fontsize{9}{10}\selectfont, text=otMuted, inner sep=1.5pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont, text=otGreenDark, inner sep=1.5pt},
  tete/.style={font=\normalsize, text=otNavy, inner sep=1pt},
  case/.style={font=\normalsize, text=otInk, inner sep=1pt},
  caseV/.style={case, text=otGreenDark},
}
\pgfplotsset{otLoi/.style={
  axis lines=left,
  axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, major tick length=3pt, tick align=outside,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  xticklabel style={yshift=-1pt},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted,xshift=2pt},
  every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted,yshift=4pt},
  scale only axis, clip=false,
  /pgf/number format/use comma, /pgf/number format/1000 sep={\,},
}}
"""

FIGURES = {}


# ================================================================ nombres
def dec(x):
    """Écriture décimale exacte (virgule LaTeX) d'une fraction décimale."""
    x = Fr(x)
    q = x.denominator
    for f in (2, 5):
        while q % f == 0:
            q //= f
    if q != 1:
        raise ValueError(f"{x} n'est pas un nombre décimal")
    s = format((Decimal(x.numerator) / Decimal(x.denominator)).normalize(), "f")
    ent, _, frac = s.partition(".")
    neg = ent.startswith("-")
    ent = ent.lstrip("-")
    if len(ent) > 4:  # espace fine des milliers
        g = []
        while ent:
            g.insert(0, ent[-3:])
            ent = ent[:-3]
        ent = r"\,".join(g)
    return ("-" if neg else "") + ent + ("{,}" + frac if frac else "")


def frac(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else rf"\dfrac{{{x.numerator}}}{{{x.denominator}}}"


def fmt(x, mode):
    return dec(x) if mode == "d" else frac(x)


def bar(e):
    return rf"\overline{{{e}}}"


# ================================================================ arbres
def N(nom, p, *enfants, donne=True, vert=False, droite=None, pos=0.5):
    """Nœud : nom (LaTeX sans $), p = probabilité de la branche qui y mène
    (Fraction, ou chaîne LaTeX pour un arbre « littéral » du cours) ;
    donne=False : valeur à trouver (« … » dans l'énoncé, verte dans le corrigé)."""
    return {"nom": nom, "p": p, "enfants": list(enfants), "donne": donne,
            "vert": vert, "droite": droite, "pos": pos}


def _vert(n):
    if not n["enfants"]:
        return n["vert"]
    n["vert"] = n["vert"] or any([_vert(c) for c in n["enfants"]])
    return n["vert"]


def _placer(n, prof, y, dy, ecarts, L):
    n["x"] = prof * L
    if not n["enfants"]:
        n["y"] = y
        return y - dy
    ys = []
    for k, c in enumerate(n["enfants"]):
        if k and c["enfants"]:
            y -= ecarts.get(prof + 1, 0)
        y = _placer(c, prof + 1, y, dy, ecarts, L)
        ys.append(c["y"])
    n["y"] = (ys[0] + ys[-1]) / 2
    return y


def arbre(enfants, mode="corrige", nombres="d", L=2.2, dy=1.0, ecarts=None, ecart_droite="4pt"):
    """Arbre pondéré horizontal. mode : "cours" | "enonce" | "corrige" ;
    nombres : "d" (décimaux) ou "f" (fractions)."""
    racine = {"nom": None, "p": None, "enfants": enfants, "droite": None, "vert": False,
              "donne": True, "pos": 0.5}
    if mode == "cours":
        _vert(racine)
    _placer(racine, 0, 0.0, dy, ecarts or {}, L)
    noeuds, aretes, poids, droites = [], [], [], []
    k = [0]

    def texte_p(c):
        if isinstance(c["p"], str):
            return c["p"]
        if mode == "enonce" and not c["donne"]:
            return r"\ldots"
        return fmt(c["p"], nombres)

    def visiter(n, parent_ref, parent_y, chemin, prod):
        for c in n["enfants"]:
            k[0] += 1
            nom = f"n{k[0]}"
            noeuds.append(rf"\node[evt] ({nom}) at ({c['x']:.3f},{c['y']:.3f}) {{${c['nom']}$}};")
            st = "brancheV" if (mode == "cours" and c["vert"]) else "branche"
            aretes.append((st, rf"\draw[{st}] {parent_ref} -- ({nom}.west);"))
            ecart = c["y"] - parent_y
            anc = "south east" if ecart > 1e-6 else ("north east" if ecart < -1e-6 else "south")
            if mode == "cours":
                sp = "poidsV" if c["vert"] else "poids"
            elif mode == "corrige" and not c["donne"]:
                sp = "poidsV"
            else:
                sp = "poids"
            poids.append(rf"\path {parent_ref} -- ({nom}.west) node[{sp},pos={c['pos']},anchor={anc}] {{${texte_p(c)}$}};")
            ch = chemin + [c["nom"]]
            pr = None if (prod is None or isinstance(c["p"], str)) else prod * c["p"]
            if not c["enfants"]:
                txt = c["droite"]
                if txt is None and mode == "corrige" and pr is not None:
                    # corrigé : seule la probabilité du chemin (figure étroite, lisible sur téléphone)
                    txt = "$" + fmt(pr, nombres) + "$"
                if txt and mode != "enonce":
                    si = "issueV" if (mode == "corrige" or c["vert"]) else "issue"
                    if mode == "corrige":
                        si += r", font=\normalsize"
                    droites.append(rf"\node[{si}] at ([xshift={ecart_droite}]{nom}.east) {{{txt}}};")
            visiter(c, f"({nom}.east)", c["y"], ch, pr)

    lignes = [r"\begin{tikzpicture}[x=1cm,y=1cm]", rf"\coordinate (r) at (0,{racine['y']:.3f});"]
    visiter(racine, "(r)", racine["y"], [], Fr(1))
    lignes += noeuds
    lignes += [a for s, a in aretes if s == "branche"] + [a for s, a in aretes if s == "brancheV"]
    lignes.append(r"\fill[racine] (r) circle (1.9pt);")
    lignes += poids + droites
    lignes.append(r"\end{tikzpicture}")
    return "\n".join(lignes)


def binaire(a, pa, b, pb, a1, pa1, a2, pa2, b1, pb1, b2, pb2, donnes=(), droites=None, verts=()):
    """Arbre 2 × 2. Les poids sont des Fraction (ou du LaTeX) ; donnes : indices
    0..5 des poids donnés par l'énoncé (0 : pa, 1 : pb, 2 : pa1, 3 : pa2, 4 : pb1, 5 : pb2)."""
    d = droites or [None] * 4
    return [
        N(a, pa, N(a1, pa1, donne=2 in donnes, droite=d[0], vert=0 in verts),
          N(a2, pa2, donne=3 in donnes, droite=d[1], vert=1 in verts), donne=0 in donnes),
        N(b, pb, N(b1, pb1, donne=4 in donnes, droite=d[2], vert=2 in verts),
          N(b2, pb2, donne=5 in donnes, droite=d[3], vert=3 in verts), donne=1 in donnes),
    ]


def paire(nom, ex, construire, nombres="d", **kw):
    """Version énoncé (…) et version corrigé (vert) d'un même arbre."""
    FIGURES[f"{nom}_enonce"] = arbre(construire(), "enonce", nombres, **kw)
    FIGURES[nom] = arbre(construire(), "corrige", nombres, **kw)


def boite(mini, q1, me, q3, maxi, a, b, pas, u, titre, unite):
    """Diagramme en boîte sur un axe gradué de a à b (pas), u cm par unité."""
    X = lambda v: (v - a) * u  # noqa: E731
    o = [r"\begin{tikzpicture}[font=\otRegular\fontsize{9}{10}\selectfont]",
         rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2.3mm]}}] (0,0) -- ({X(b) + 0.5:.2f},0);"]
    v = a
    while v <= b + 1e-9:
        o.append(rf"\draw[otMuted, line width=0.5pt] ({X(v):.2f},0.08) -- ({X(v):.2f},-0.08);")
        o.append(rf"\node[text=otMuted, anchor=north] at ({X(v):.2f},-0.1) {{${v:g}$}};")
        v += pas
    o.append(rf"\node[text=otMuted, anchor=west] at ({X(b) + 0.55:.2f},0) {{{unite}}};")
    y0, y1 = 0.75, 1.55
    ym = (y0 + y1) / 2
    o += [rf"\draw[otNavy, line width=1pt] ({X(mini):.2f},{ym}) -- ({X(q1):.2f},{ym});",
          rf"\draw[otNavy, line width=1pt] ({X(q3):.2f},{ym}) -- ({X(maxi):.2f},{ym});",
          rf"\draw[otNavy, line width=1pt] ({X(mini):.2f},{y0 + 0.15}) -- ({X(mini):.2f},{y1 - 0.15});",
          rf"\draw[otNavy, line width=1pt] ({X(maxi):.2f},{y0 + 0.15}) -- ({X(maxi):.2f},{y1 - 0.15});",
          rf"\draw[otNavy, line width=1pt, fill=otNavy!10] ({X(q1):.2f},{y0}) rectangle ({X(q3):.2f},{y1});",
          rf"\draw[otOrange!85!black, line width=1.6pt] ({X(me):.2f},{y0}) -- ({X(me):.2f},{y1});"]
    for val, nom in ((mini, "min"), (q1, "$Q_1$"), (me, "Me"), (q3, "$Q_3$"), (maxi, "max")):
        o.append(rf"\node[text=otInk, anchor=south] at ({X(val):.2f},{y1 + 0.05}) {{{nom}}};")
        o.append(rf"\draw[aide] ({X(val):.2f},{y0}) -- ({X(val):.2f},0.1);")
    if titre:
        o.append(rf"\node[anchor=north west, text=otInk, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont, align=left] at (0,-0.6) {{{titre}}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)



# ================================================================ chapitre 572 (Épreuve anticipée : sujets types, 27/11)
import math as _m

PREAMBULE_EXTRA += r"""
\tikzset{
  pente/.style={otGreenDark, line width=1pt, dash pattern=on 3pt off 2pt},
  aide/.style={otMuted, line width=0.6pt, dash pattern=on 2.5pt off 1.8pt},
  leg/.style={font=\otRegular\fontsize{8.5}{10}\selectfont, text=otInk, align=left, inner sep=1pt},
  bloc/.style={draw=white, line width=1pt, font=\otRegular\fontsize{8.5}{10}\selectfont, align=center},
}
"""
LEG = r"\node[anchor=north west, text=otInk, font=\otRegular\fontsize{8.5}{10}\selectfont, align=left] at ($(current axis.outer south west)+(0.1,-0.05)$) {%s};"


def F_(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


# ---------------- cours : barème et durée
def bareme(u=0.36):
    """Barre des 20 points ; les textes sont écrits hors des blocs colorés (jamais sur un aplat)."""
    parts = [(6, "otNavy!70"), (12, "otGreen!75!black"), (2, "otOrange!80")]
    o = [r"\begin{tikzpicture}"]
    x = 0.0
    bornes = []
    for n, c in parts:
        o.append(rf"\fill[{c}] ({F_(x)},0) rectangle ({F_(x + n * u)},0.55);")
        bornes.append((x, x + n * u))
        x += n * u
    o.append(rf"\draw[otMuted, line width=0.5pt] (0,0) rectangle ({F_(x)},0.55);")
    (a1, b1), (a2, b2), (a3, b3) = bornes
    o.append(rf"\node[leg, text=otNavy, anchor=north] at ({F_((a1 + b1) / 2)},-0.08) {{partie 1 : $6$ points}};")
    o.append(rf"\node[leg, text=otGreenDark, anchor=north] at ({F_((a2 + b2) / 2)},-0.08) {{exercices : $12$ points}};")
    o.append(rf"\node[leg, text=otOrange!85!black, anchor=north east] at ({F_(b3)},-0.5) {{langue : $2$ points}};")
    o.append(rf"\draw[otMuted, line width=0.7pt] ({F_(a2)},0.7) -- ({F_(a2)},0.85) -- ({F_(b3)},0.85) -- ({F_(b3)},0.7);")
    o.append(rf"\node[leg, anchor=south] at ({F_((a2 + b3) / 2)},0.88) {{seconde partie : $14$ points}};")
    o.append(r"\node[leg, anchor=north west] at (0,-0.95) {$20$ points, $2$ heures, sans calculatrice};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


def duree(u=0.062):
    """Frise des 120 minutes ; textes au-dessus ou au-dessous des blocs, jamais dessus."""
    blocs = [(0, 25, "otNavy!70", r"partie 1 : $25$ min", "haut", "otNavy"),
             (25, 30, "otMuted!60", r"lecture : $5$ min", "bas", "otMuted"),
             (30, 110, "otGreen!75!black", r"exercices : $80$ min", "haut", "otGreenDark"),
             (110, 120, "otOrange!80", r"relecture : $10$ min", "bas", "otOrange!85!black")]
    o = [r"\begin{tikzpicture}"]
    for a, b, c, t, pos, ct in blocs:
        o.append(rf"\fill[{c}] ({F_(a * u)},0) rectangle ({F_(b * u)},0.5);")
        xm = (a + b) * u / 2
        if pos == "haut":
            o.append(rf"\node[leg, text={ct}, anchor=south] at ({F_(xm)},0.55) {{{t}}};")
        else:
            anc = "north east" if b == 120 else "north"
            xx = F_(b * u) if b == 120 else F_(xm)
            o.append(rf"\node[leg, text={ct}, anchor={anc}] at ({xx},-0.5) {{{t}}};")
    o.append(rf"\draw[otMuted, line width=0.5pt] (0,0) rectangle ({F_(120 * u)},0.5);")
    for t in (0, 60, 120):
        o.append(rf"\node[text=otMuted, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont, anchor=north] at ({F_(t * u)},-0.05) {{${t}$ min}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["c574_bareme"] = bareme()
FIGURES["c574_duree"] = duree()

# cours, exemple de suite : u0 = 20, u(n+1) = 0,5 u(n) + 30, vers 60 ; premier terme au-dessus de 59 : u6
_c = [20.0]
for _ in range(9):
    _c.append(0.5 * _c[-1] + 30)
FIGURES["c574_suite"] = (r"""\begin{tikzpicture}
\begin{axis}[axis lines=left, axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  width=6.2cm, height=4.6cm, scale only axis, xmin=-0.5, xmax=9.8, ymin=0, ymax=68, clip=false,
  xtick={0,1,...,9}, ytick={20,40,60}, grid=major, grid style={otRule!75,line width=0.35pt},
  xlabel={$n$}, every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted}]
  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:0,60) -- (axis cs:9.5,60);
  \addplot[only marks, mark=*, mark size=1.8pt, otNavy] coordinates {""" + " ".join(f"({k},{v:.4f})" for k, v in enumerate(_c)) + r"""};
  \addplot[only marks, mark=*, mark size=2.8pt, otOrange!85!black] coordinates {(6,""" + f"{_c[6]:.4f}" + r""")};
\end{axis}
""" + LEG % r"$u_n = 60 - 40 \times 0{,}5^n$ se rapproche de $60$ (en vert) ;\\premier terme au-dessus de $59$ : $u_6 = 59{,}375$ (en orange)" + "\n" + r"\end{tikzpicture}")

# ---------------- sujet 01
TETE_G = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.0cm, height=5.6cm, xmin=-0.8, xmax=4.8, ymin=-1.6, ymax=5.6,
  xtick={1,2,3,4}, ytick={1,2,3,4,5}]
  \addplot[courbe, domain=-0.3:4.02] {-x^2+4*x};
  \addplot[otGreenDark!80!otNavy, line width=1.1pt, domain=-0.5:2.3] {2*x+1};
  \pnt{1}{3}
  \node[etiq, fill=none, anchor=south east] at (axis cs:0.95,3.1) {$A$};
  \node[etiq, fill=none, text=otGreenDark!80!otNavy, anchor=west] at (axis cs:2.32,5.5) {$T$};
  \node[etiq, fill=none, text=otNavy, anchor=west] at (axis cs:3.55,2.6) {$\mathcal{C}_g$};
"""
FIGURES["n572_s1_tangente_e"] = TETE_G + r"\end{axis}" + "\n" + r"\end{tikzpicture}"
FIGURES["n572_s1_tangente_c"] = (TETE_G
                                 + r"  \draw[pente] (axis cs:0,1) -- (axis cs:1,1) -- (axis cs:1,3);" + "\n"
                                 + r"  \pnt[otGreenDark]{0}{1}" + "\n"
                                 + r"  \node[etiq, fill=none, text=otGreenDark, anchor=north] at (axis cs:0.5,0.95) {$+1$};" + "\n"
                                 + r"  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:1.08,1.9) {$+2$};" + "\n"
                                 + r"\end{axis}" + "\n" + LEG % r"$T$ passe par $(0\,;1)$ et $A(1\,;3)$ :\\pente $\frac{2}{1} = 2$, donc $g'(1) = 2$" + "\n"
                                 + r"\end{tikzpicture}")

A1, B1, C1 = (1, 2), (5, 4), (3, -2)
TETE_R = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=6.4cm, xmin=-1.2, xmax=7.6, ymin=-3.2, ymax=5.6,
  xtick={1,2,3,4,5,6,7}, ytick={-2,-1,1,2,3,4,5}]
"""


def tri1(extra="", leg=None, triangle=True):
    s = TETE_R
    if triangle:
        s += rf"  \draw[otNavy!60, line width=0.9pt, line join=round] (axis cs:{A1[0]},{A1[1]}) -- (axis cs:{B1[0]},{B1[1]}) -- (axis cs:{C1[0]},{C1[1]}) -- cycle;" + "\n"
    s += extra
    s += (rf"  \pnt{{{A1[0]}}}{{{A1[1]}}} \pnt{{{B1[0]}}}{{{B1[1]}}} \pnt{{{C1[0]}}}{{{C1[1]}}}" + "\n"
          r"  \node[etiq, fill=none, anchor=south east] at (axis cs:0.9,2.1) {$A$};" + "\n"
          r"  \node[etiq, fill=none, anchor=south west] at (axis cs:5.1,4.1) {$B$};" + "\n"
          r"  \node[etiq, fill=none, anchor=north east] at (axis cs:2.9,-2.1) {$C$};" + "\n"
          r"\end{axis}" + "\n")
    if leg:
        s += LEG % leg + "\n"
    return s + r"\end{tikzpicture}"


FIGURES["n572_s1_repere_e"] = tri1()
FIGURES["n572_s1_triangle_c"] = tri1(
    r"  \draw[otGreenDark, line width=1.2pt, -{Stealth[length=2.6mm]}] (axis cs:1,2) -- (axis cs:5,4);" + "\n"
    r"  \draw[otGreenDark, line width=1.2pt, -{Stealth[length=2.6mm]}] (axis cs:1,2) -- (axis cs:3,-2);" + "\n"
    r"  \draw[otGreenDark, line width=0.7pt] (axis cs:1.358,2.179) -- (axis cs:1.537,1.821) -- (axis cs:1.179,1.642);" + "\n",
    r"$\overrightarrow{AB}\,(4\,;2)$ et $\overrightarrow{AC}\,(2\,;-4)$ : produit scalaire nul,\\angle droit en $A$", triangle=False)
_r = _m.sqrt(10)
FIGURES["n572_s1_cercle_c"] = tri1(
    rf"  \draw[otOrange!85!black, line width=1.1pt] (axis cs:4,1) circle[radius={F_(_r)}];" + "\n"
    r"  \draw[aide] (axis cs:1,2) -- (axis cs:4,1);" + "\n"
    r"  \pnt[otOrange!85!black]{4}{1}" + "\n"
    r"  \node[etiq, fill=none, text=otOrange!85!black, anchor=north west] at (axis cs:4.1,0.9) {$I = H$};" + "\n",
    r"cercle de centre $I(4\,;1)$ et de rayon $\sqrt{10}$ : il passe par $A$ ;\\le pied $H$ de la hauteur issue de $A$ est le point $I$")

TETE_B = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.0cm, height=6.0cm, xmin=-0.6, xmax=8.8, ymin=-13, ymax=6.5,
  xtick={1,3,4,5,7,8}, ytick={-12,-8,-4,4}, xlabel={$x$}, ylabel={$y$}]
"""
FIGURES["n572_s1_benefice_c"] = (TETE_B
                                 + r"  \addplot[courbe, domain=0:8] {-x^2+8*x-12};" + "\n"
                                 + r"  \addplot[otGreenDark, line width=1.1pt, domain=1.2:3.1] {4*x-8};" + "\n"
                                 + r"  \draw[aide] (axis cs:4,4) -- (axis cs:4,0);" + "\n"
                                 + r"  \pnt{4}{4} \pnt[otMuted]{2}{0} \pnt[otMuted]{6}{0}" + "\n"
                                 + r"  \node[etiq, fill=none, text=otMuted, anchor=south east] at (axis cs:1.92,0.3) {$2$};" + "\n"
                                 + r"  \node[etiq, fill=none, text=otMuted, anchor=south west] at (axis cs:6.08,0.3) {$6$};" + "\n"
                                 + r"  \node[etiq, fill=none, anchor=south] at (axis cs:4,4.3) {$(4\,;4)$};" + "\n"
                                 + r"\end{axis}" + "\n" + LEG % r"maximum $B(4) = 4$ ;\\en vert : la tangente $y = 4x - 8$ au point $(2\,;0)$" + "\n"
                                 + r"\end{tikzpicture}")
_x0 = 2 * _m.sqrt(3)
FIGURES["n572_s1_moyen_c"] = (r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=5.0cm, xmin=-0.4, xmax=8.8, ymin=-5.8, ymax=2.6,
  xtick={1,3,4,5,7,8}, ytick={-4,-2,1}]
  \addplot[courbe, domain=1:8, samples=200] {-x+8-12/x};
"""
                              + rf"  \draw[aide] (axis cs:{F_(_x0)},{F_(8 - 4 * _m.sqrt(3))}) -- (axis cs:{F_(_x0)},0);" + "\n"
                              + rf"  \pnt{{{F_(_x0)}}}{{{F_(8 - 4 * _m.sqrt(3))}}} \pnt[otMuted]{{2}}{{0}} \pnt[otMuted]{{6}}{{0}}" + "\n"
                              + r"  \node[etiq, fill=none, text=otMuted, anchor=south east] at (axis cs:1.92,0.2) {$2$};" + "\n"
                              + r"  \node[etiq, fill=none, text=otMuted, anchor=south west] at (axis cs:6.08,0.2) {$6$};" + "\n"
                              + r"\end{axis}" + "\n"
                              + LEG % r"$M$ est maximal pour $x = 2\sqrt{3} \approx 3{,}46$ ;\\$M(2\sqrt{3}) = 8 - 4\sqrt{3} \approx 1{,}07$" + "\n"
                              + r"\end{tikzpicture}")

# ---------------- sujet 02
FIGURES["n572_s2_boite_e"] = boite(6, 9, 12, 15, 18, 4, 20, 2, 0.36, "", "notes")
FIGURES["n572_s2_boite_c"] = boite(6, 9, 12, 15, 18, 4, 20, 2, 0.36, r"écart interquartile : $Q_3 - Q_1 = 15 - 9 = 6$\\(l’étendue, $18 - 6 = 12$, est une autre mesure)", "notes")
FIGURES["n572_s2_arbre_c"] = arbre(binaire("B", Fr(3, 5), bar("B"), Fr(2, 5), "R", Fr(1, 10), bar("R"), Fr(9, 10),
                                           "R", Fr(1, 20), bar("R"), Fr(19, 20)), "corrige")
FIGURES["n572_s2_deux_c"] = arbre(binaire("R", Fr(2, 25), bar("R"), Fr(23, 25), "R", Fr(2, 25), bar("R"), Fr(23, 25),
                                          "R", Fr(2, 25), bar("R"), Fr(23, 25),
                                          droites=[r"$X = 2$ : $0{,}0064$", r"$X = 1$ : $0{,}0736$", r"$X = 1$ : $0{,}0736$", r"$X = 0$ : $0{,}8464$"]),
                                  "corrige")
_u = [400.0]
for _ in range(14):
    _u.append(0.8 * _u[-1] + 100)
FIGURES["n572_s2_suite_c"] = (r"""\begin{tikzpicture}
\begin{axis}[axis lines=left, axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  width=6.6cm, height=5.0cm, scale only axis, xmin=-0.5, xmax=15, ymin=380, ymax=520, clip=false,
  xtick={0,2,4,6,8,10,12,14}, ytick={400,440,480,500}, grid=major, grid style={otRule!75,line width=0.35pt},
  xlabel={$n$}, every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted}]
  \draw[otOrange!85!black, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:0,480) -- (axis cs:14.5,480);
  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:0,500) -- (axis cs:14.5,500);
  \addplot[only marks, mark=*, mark size=1.8pt, otNavy] coordinates {""" + " ".join(f"({k},{v:.3f})" for k, v in enumerate(_u)) + r"""};
  \addplot[only marks, mark=*, mark size=2.8pt, otOrange!85!black] coordinates {(8,""" + f"{_u[8]:.3f}" + r""")};
\end{axis}
""" + LEG % r"$u_n$ augmente et se rapproche de $500$ (en vert) ;\\premier terme au-dessus de $480$ : $u_8 \approx 483{,}2$ (en orange)" + "\n" + r"\end{tikzpicture}")

# ---------------- sujet 03
TETE_FP = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=5.6cm, height=5.6cm, xmin=-3.6, xmax=2.8, ymin=-4.6, ymax=6.8,
  xtick={-3,-2,-1,1,2}, xticklabels={$-3$,$-2$,,$1$,$2$}, ytick={-4,-2,2,4,6}]
"""
FIGURES["n572_s3_derivee_e"] = (TETE_FP + r"  \addplot[courbe, domain=-3:2] {2*x+2};" + "\n"
                                + r"  \node[etiq, fill=none, text=otNavy, anchor=south east] at (axis cs:1.75,6.1) {$\mathcal{C}_{f'}$};" + "\n"
                                + r"\end{axis}" + "\n" + r"\end{tikzpicture}")
FIGURES["n572_s3_derivee_c"] = (TETE_FP
                                + r"  \addplot[otOrange!85!black, line width=1.6pt, domain=-3:-1] {2*x+2};" + "\n"
                                + r"  \addplot[otGreenDark, line width=1.6pt, domain=-1:2] {2*x+2};" + "\n"
                                + r"  \pnt[otMuted]{-1}{0}" + "\n"
                                + r"  \node[etiq, fill=none, text=otMuted, anchor=north west] at (axis cs:-0.92,-0.2) {$-1$};" + "\n"
                                + r"\end{axis}" + "\n"
                                + LEG % r"en orange, $f'(x) < 0$ : $f$ décroissante sur $[-3\,;-1]$ ;\\en vert, $f'(x) > 0$ : $f$ croissante sur $[-1\,;2]$" + "\n"
                                + r"\end{tikzpicture}")
FIGURES["n572_s3_expo_c"] = (r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=6.0cm, xmin=-2.6, xmax=4.7, ymin=-8.2, ymax=2.4,
  xtick={-2,-1,1,2,3,4}, xticklabels={$-2$,,$1$,$2$,$3$,$4$}, ytick={-6,-4,-2,1}]
  \addplot[courbe, domain=-2:4, samples=200] {(x+1)*exp(-x)};
  \addplot[otGreenDark, line width=1.1pt, domain=-1.55:-0.45] {exp(1)*(x+1)};
  \draw[aide] (axis cs:0,1) -- (axis cs:2.2,1);
  \pnt{0}{1} \pnt[otMuted]{-1}{0} \pnt{-2}{-7.389}
  \node[etiq, fill=none, text=otMuted, anchor=south east] at (axis cs:-1.08,0.15) {$-1$};
  \node[etiq, fill=none, anchor=west] at (axis cs:-1.9,-7.3) {$(-2\,;-e^2)$};
\end{axis}
""" + LEG % r"maximum $f(0) = 1$ ; $f(x) < 0$ avant $-1$, $f(x) > 0$ après ;\\en vert : la tangente $y = e(x + 1)$ au point $(-1\,;0)$" + "\n" + r"\end{tikzpicture}")


def carre(extra="", leg=None, k=0.9):
    P = lambda x, y: f"({F_(x * k)},{F_(y * k)})"  # noqa: E731
    o = [r"\begin{tikzpicture}[font=\normalsize]",
         rf"\draw[otNavy, line width=1.1pt, line join=round] {P(0, 0)} -- {P(4, 0)} -- {P(4, 4)} -- {P(0, 4)} -- cycle;"]
    o.append(extra.replace("<k>", str(k)))
    for (x, y), nom, anc in (((0, 0), "A", "north east"), ((4, 0), "B", "north west"), ((4, 4), "C", "south west"),
                             ((0, 4), "D", "south east"), ((2, 4), "I", "south"), ((4, 2), "J", "west")):
        o.append(rf"\fill[otNavy] {P(x, y)} circle (1.8pt);")
        o.append(rf"\node[text=otNavy, anchor={anc}, inner sep=2pt] at {P(x, y)} {{${nom}$}};")
    if leg:
        o.append(rf"\node[leg, anchor=north west] at (-0.5,-0.45) {{{leg}}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


k3 = 0.9
FIGURES["n572_s3_carre_e"] = carre(leg=r"carré de côté $4$ ; $I$ milieu de $[CD]$, $J$ milieu de $[BC]$")
FIGURES["n572_s3_projection_c"] = carre(
    rf"\draw[otGreenDark, line width=1.2pt, -{{Stealth[length=2.6mm]}}] (0,0) -- ({F_(2 * k3)},{F_(4 * k3)});" + "\n"
    rf"\draw[aide] ({F_(2 * k3)},{F_(4 * k3)}) -- ({F_(2 * k3)},0);" + "\n"
    rf"\fill[otOrange!85!black] ({F_(2 * k3)},0) circle (1.8pt);" + "\n"
    rf"\node[text=otOrange!85!black, anchor=north] at ({F_(2 * k3)},-0.05) {{$K$}};" + "\n"
    rf"\draw[otOrange!85!black, line width=0.6pt] ({F_(2 * k3 - 0.2)},0) -- ({F_(2 * k3 - 0.2)},0.2) -- ({F_(2 * k3)},0.2);",
    r"$K$, projeté orthogonal de $I$ sur $(AB)$, est le milieu de $[AB]$ :\\$\overrightarrow{AB} \cdot \overrightarrow{AI} = AB \times AK = 4 \times 2 = 8$")
_P = (1.6 * k3, 3.2 * k3)
_ua = (2 / _m.sqrt(20), 4 / _m.sqrt(20))
_ud = (4 / _m.sqrt(20), -2 / _m.sqrt(20))
_t = 0.22
FIGURES["n572_s3_angle_c"] = carre(
    rf"\draw[otGreenDark, line width=1.1pt] (0,0) -- ({F_(2 * k3)},{F_(4 * k3)});" + "\n"
    rf"\draw[otGreenDark, line width=1.1pt] (0,0) -- ({F_(4 * k3)},{F_(2 * k3)});" + "\n"
    rf"\draw[otOrange!85!black, line width=1.1pt] ({F_(2 * k3)},{F_(4 * k3)}) -- ({F_(4 * k3)},{F_(2 * k3)});" + "\n"
    rf"\draw[otNavy!60, line width=1.0pt, dash pattern=on 4pt off 2pt] (0,{F_(4 * k3)}) -- ({F_(4 * k3)},{F_(2 * k3)});" + "\n"
    rf"\draw[otGreenDark, line width=0.8pt] ({F_(0.6 * _m.cos(_m.atan2(1, 2)))},{F_(0.6 * _m.sin(_m.atan2(1, 2)))}) arc[start angle={F_(_m.degrees(_m.atan2(1, 2)))}, end angle={F_(_m.degrees(_m.atan2(2, 1)))}, radius=0.6];" + "\n"
    rf"\draw[otNavy, line width=0.6pt] ({F_(_P[0] - _t * _ua[0])},{F_(_P[1] - _t * _ua[1])}) -- ({F_(_P[0] - _t * _ua[0] + _t * _ud[0])},{F_(_P[1] - _t * _ua[1] + _t * _ud[1])}) -- ({F_(_P[0] + _t * _ud[0])},{F_(_P[1] + _t * _ud[1])});",
    r"$\cos\widehat{IAJ} = \frac{16}{20} = \frac{4}{5}$ ; $IJ = 2\sqrt{2}$ (en orange) ;\\$(DJ)$, en pointillés, est perpendiculaire à $(AI)$")
