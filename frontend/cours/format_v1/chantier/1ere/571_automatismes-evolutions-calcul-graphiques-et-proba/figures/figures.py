# -*- coding: utf-8 -*-
"""Figures de la notion 571 « Automatismes : évolutions, calcul, graphiques et probabilités » (Première, 27/11).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]
Moteur d’arbres pondérés repris de la notion 183 (probabilités en Fraction, chemins calculés ici).
Toutes les courbes, droites et valeurs sont calculées à partir des données des exercices.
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


# ================================================================ chapitre 571 (Automatismes, Première, 27/11)
PREAMBULE_EXTRA += r"""
\tikzset{
  boite/.style={draw=otNavy, line width=0.8pt, rounded corners=3pt, fill=otNavy!6, inner sep=6pt, font=\normalsize, text=otNavy},
  fl/.style={otMuted, line width=0.9pt, -{Stealth[length=2.4mm]}},
  flV/.style={otGreenDark, line width=1.1pt, -{Stealth[length=2.4mm]}},
  flO/.style={otOrange!85!black, line width=1.1pt, -{Stealth[length=2.4mm]}},
  leg/.style={font=\otRegular\fontsize{9}{11}\selectfont, text=otInk, inner sep=2pt},
  aide/.style={otMuted, line width=0.6pt, dash pattern=on 2.5pt off 1.8pt},
  pente/.style={otGreenDark, line width=1pt, dash pattern=on 3pt off 2pt},
}
"""

LEG = r"\node[anchor=north west, text=otInk, font=\otRegular\fontsize{8.5}{10}\selectfont, align=left] at ($(current axis.outer south west)+(0.1,-0.05)$) {%s};"


def aller_retour(gauche, droite, haut, bas, d=4.2):
    """Deux valeurs reliées par deux flèches : coefficient de l’aller (en haut) et du retour (en bas)."""
    return "\n".join([
        r"\begin{tikzpicture}",
        rf"\node[boite] (a) at (0,0) {{{gauche}}};",
        rf"\node[boite] (b) at ({d},0) {{{droite}}};",
        r"\draw[flV] (a.north east) to[bend left=28] coordinate[pos=0.5] (h) (b.north west);",
        r"\draw[flO] (b.south west) to[bend left=28] coordinate[pos=0.5] (k) (a.south east);",
        rf"\node[leg, anchor=south, text=otGreenDark] at ([yshift=3pt]h) {{{haut}}};",
        rf"\node[leg, anchor=north, text=otOrange!85!black] at ([yshift=-3pt]k) {{{bas}}};",
        r"\end{tikzpicture}"])


# ---------------- cours
FIGURES["c571_coefficients"] = aller_retour(r"$100$ €", r"$125$ €", r"$\times 1{,}25$ : hausse de $25\,\%$",
                                            r"$\times 0{,}8$ : baisse de $20\,\%$")

FIGURES["c571_graphique"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=7.0cm, height=6.4cm, xmin=-2.6, xmax=4.6, ymin=-5, ymax=6,
  xtick={-2,-1,1,2,3,4}, xticklabels={$-2$,,$1$,$2$,,$4$}, ytick={-4,2,4}]
  \addplot[courbe, domain=-2:4] {x^2-2*x-3};
  \pnt[otMuted]{-1}{0} \pnt[otMuted]{3}{0}
  \node[etiq, fill=none, text=otMuted, anchor=north east] at (axis cs:-1.08,-0.15) {$-1$};
  \node[etiq, fill=none, text=otMuted, anchor=north west] at (axis cs:3.08,-0.15) {$3$};
  \addplot[otOrange, line width=2.2pt, domain=0:2] {x^2-2*x-3};
  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:-2.4,-3) -- (axis cs:4.4,-3);
  \pnt[otGreenDark]{0}{-3} \pnt[otGreenDark]{2}{-3}
  \node[etiq, fill=none, text=otGreenDark, anchor=south east] at (axis cs:4.4,-2.95) {$y = -3$};
  \node[etiq, fill=none, text=otNavy, anchor=east] at (axis cs:3.4,4.5) {$\mathcal{C}_f$};
\end{axis}
""" + LEG % r"$f(x) = -3$ pour $x = 0$ et $x = 2$ ;\\en orange : $f(x) < -3$ pour $x \in {]0\,;2[}$" + "\n" + r"\end{tikzpicture}"

FIGURES["c571_droite_lire"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=4.6cm, xmin=-1.5, xmax=5, ymin=-1.5, ymax=3.6,
  xtick={1,2}, ytick={1,3}]
  \addplot[courbe, domain=-1.2:4.6] {-2/3*x+2};
  \draw[pente] (axis cs:0,2) -- (axis cs:3,2) -- (axis cs:3,0);
  \pnt{0}{2} \pnt{3}{0}
  \node[etiq, fill=none, text=otGreenDark, anchor=south] at (axis cs:1.5,2.05) {$+3$};
  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:3.08,1) {$-2$};
  \node[etiq, fill=none, text=otNavy, anchor=south west] at (axis cs:-1,2.85) {$d$};
\end{axis}
""" + LEG % r"$p = 2$ ; on avance de $3$, on descend de $2$ : $m = -\frac{2}{3}$" + "\n" + r"\end{tikzpicture}"

FIGURES["c571_droite_deux_points"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.0cm, height=6.0cm, xmin=-0.8, xmax=5.2, ymin=-3.6, ymax=6.2,
  xtick={1,2,3,4}, ytick={2,4}]
  \addplot[courbe, domain=-0.25:4.5] {2*x-3};
  \draw[pente] (axis cs:2,1) -- (axis cs:4,1) -- (axis cs:4,5);
  \pnt{2}{1} \pnt{4}{5} \pnt[otMuted]{0}{-3}
  \node[etiq, fill=none, anchor=south east] at (axis cs:1.95,1.05) {$A$};
  \node[etiq, fill=none, anchor=south east] at (axis cs:3.9,5.2) {$B$};
  \node[etiq, fill=none, text=otGreenDark, anchor=north] at (axis cs:3,0.95) {$+2$};
  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:4.08,3) {$+4$};
  \node[etiq, fill=none, text=otMuted, anchor=west] at (axis cs:0.12,-3.1) {$(0\,;-3)$};
\end{axis}
""" + LEG % r"$m = \frac{4}{2} = 2$ et $p = -3$ : $y = 2x - 3$" + "\n" + r"\end{tikzpicture}"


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


FIGURES["c571_boite"] = boite(4, 8, 11, 14, 19, 0, 20, 2, 0.3, r"notes d’une classe sur $20$ :\\min $4$, $Q_1 = 8$, médiane $11$, $Q_3 = 14$, max $19$", "")
FIGURES["c571_arbre"] = arbre(binaire("A", Fr(2, 5), bar("A"), Fr(3, 5), "B", Fr(3, 10), bar("B"), Fr(7, 10),
                                      "B", Fr(1, 2), bar("B"), Fr(1, 2), verts=(0, 2),
                                      droites=[r"$0{,}12$", r"$0{,}28$", r"$0{,}3$", r"$0{,}3$"]), mode="cours")

# ---------------- exercice 1 (évolutions), question 6
FIGURES["n571_c1_reciproque"] = aller_retour(r"$V_0$", r"$1{,}6\,V_0$", r"$\times 1{,}6$ : hausse de $60\,\%$",
                                             r"$\times 0{,}625$ : baisse de $37{,}5\,\%$")

# ---------------- exercice 2 (signes), question 4 : y = (x - 2)(x + 1)
FIGURES["n571_c2_signe"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=5.4cm, xmin=-2.4, xmax=3.6, ymin=-3, ymax=4.6,
  xtick=\empty, ytick=\empty]
  \addplot[courbe, domain=-2:3] {(x-2)*(x+1)};
  \addplot[otOrange, line width=2.2pt, domain=-1:2] {(x-2)*(x+1)};
  \draw[otOrange, line width=2.6pt] (axis cs:-1,0) -- (axis cs:2,0);
  \pnt[otGreenDark]{-1}{0} \pnt[otGreenDark]{2}{0}
  \node[etiq, fill=none, text=otGreenDark, anchor=north east] at (axis cs:-1.08,-0.12) {$-1$};
  \node[etiq, fill=none, text=otGreenDark, anchor=north west] at (axis cs:2.08,-0.12) {$2$};
\end{axis}
""" + LEG % r"$y = (x - 2)(x + 1)$ : au-dessous de l’axe\\des abscisses entre $-1$ et $2$ (en orange)" + "\n" + r"\end{tikzpicture}"


# ---------------- exercice 3 (lecture de courbe) : courbe h, spline d’Hermite par morceaux
NOEUDS_H = [(-4, 3, -2), (-2, -1, 0), (1, 3, 0), (3, -1, -1.5), (4, -2, -1)]


def h_e3(x):
    for (x0, y0, d0), (x1, y1, d1) in zip(NOEUDS_H, NOEUDS_H[1:]):
        if x0 <= x <= x1:
            L = x1 - x0
            t = (x - x0) / L
            return ((2 * t ** 3 - 3 * t ** 2 + 1) * y0 + (t ** 3 - 2 * t ** 2 + t) * L * d0
                    + (-2 * t ** 3 + 3 * t ** 2) * y1 + (t ** 3 - t ** 2) * L * d1)
    raise ValueError(x)


def zeros_h():
    zs = []
    xs = [-4 + k / 1000 for k in range(8001)]
    for a, b in zip(xs, xs[1:]):
        if h_e3(a) == 0 or h_e3(a) * h_e3(b) < 0:
            lo, hi = a, b
            for _ in range(60):
                mi = (lo + hi) / 2
                if h_e3(lo) * h_e3(mi) <= 0:
                    hi = mi
                else:
                    lo = mi
            zs.append((lo + hi) / 2)
    return zs


def coords_h(a=-4, b=4, n=400):
    return " ".join(f"({a + (b - a) * k / n:.4f},{h_e3(a + (b - a) * k / n):.4f})" for k in range(n + 1))


TETE_H = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=7.2cm, height=5.4cm, xmin=-4.6, xmax=4.7, ymin=-2.8, ymax=3.8,
  xtick={-4,-3,-2,-1,1,2,3,4}, xticklabels={$-4$,,$-2$,,$1$,$2$,$3$,$4$},
  ytick={-2,-1,1,2,3}, yticklabels={$-2$,$-1$,,$2$,$3$}]
"""


def courbe_h(extra="", legende=""):
    s = TETE_H + r"  \addplot[courbe] coordinates {" + coords_h() + "};\n" + extra
    s += r"  \node[etiq, fill=none, text=otNavy, anchor=south west] at (axis cs:-3.75,3.15) {$\mathcal{C}_h$};" + "\n"
    s += r"\end{axis}" + "\n"
    if legende:
        s += LEG % legende + "\n"
    return s + r"\end{tikzpicture}"


FIGURES["n571_e3_courbe"] = courbe_h()
_haut = " ".join(f"({-4 + 7 * k / 300:.4f},{h_e3(-4 + 7 * k / 300):.4f})" for k in range(301))
FIGURES["n571_c3_moins1"] = courbe_h(
    r"  \addplot[otOrange, line width=2.2pt] coordinates {" + _haut + "};\n"
    r"  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:-4.4,-1) -- (axis cs:4.5,-1);" + "\n"
    r"  \pnt[otGreenDark]{-2}{-1} \pnt[otGreenDark]{3}{-1}" + "\n",
    r"droite $y = -1$ : solutions de $h(x) = -1$ en $-2$ et $3$ ;\\en orange : $h(x) > -1$ (sauf en $-2$)")
_z = zeros_h()
FIGURES["n571_c3_zeros"] = courbe_h(
    "".join(rf"  \pnt[otOrange]{{{z:.4f}}}{{0}}" + "\n" for z in _z)
    + rf"  \pnt[otGreenDark]{{0}}{{{h_e3(0):.4f}}}" + "\n",
    r"trois points sur l’axe des abscisses (en orange) ;\\le point d’abscisse $0$ (en vert) est au-dessus : $h(0) > 0$")

# ---------------- exercice 4 (droites)
TETE_D = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=6.6cm, xmin=-3.2, xmax=4.6, ymin=-3.6, ymax=6.4,
  xtick={-3,-2,-1,1,2,3,4}, xticklabels={$-3$,$-2$,$-1$,$1$,,$3$,$4$},
  ytick={-3,-2,-1,1,2,4,5,6}, yticklabels={$-3$,,$-1$,$1$,$2$,$4$,$5$,$6$}]
"""
D12 = (r"  \addplot[courbe, domain=-1.2:3.5] {2*x-1};" + "\n"
       r"  \addplot[otOrange!85!black, line width=1.35pt, domain=-2:4.4] {-1.5*x+3};" + "\n"
       r"  \node[etiq, fill=none, text=otNavy, anchor=east] at (axis cs:3.15,6.0) {$d_1$};" + "\n"
       r"  \node[etiq, fill=none, text=otOrange!85!black, anchor=south west] at (axis cs:-1.9,6.0) {$d_2$};" + "\n")
FIGURES["n571_e4_droites"] = TETE_D + D12 + r"\end{axis}" + "\n" + r"\end{tikzpicture}"
FIGURES["n571_c4_lecture"] = (TETE_D + D12
                              + r"  \draw[pente] (axis cs:0,-1) -- (axis cs:1,-1) -- (axis cs:1,1);" + "\n"
                              + r"  \draw[pente] (axis cs:0,3) -- (axis cs:2,3) -- (axis cs:2,0);" + "\n"
                              + r"  \pnt{0}{-1} \pnt[otOrange!85!black]{0}{3}" + "\n"
                              + r"  \node[etiq, fill=none, text=otGreenDark, anchor=north] at (axis cs:0.5,-1.08) {$+1$};" + "\n"
                              + r"  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:1.08,-0.5) {$+2$};" + "\n"
                              + r"  \node[etiq, fill=none, text=otGreenDark, anchor=south] at (axis cs:1,3.08) {$+2$};" + "\n"
                              + r"  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:2.08,1.5) {$-3$};" + "\n"
                              + r"\end{axis}" + "\n"
                              + LEG % r"$d_1$ : $p = -1$, $m = \frac{2}{1} = 2$ ; $d_2$ : $p = 3$, $m = -\frac{3}{2}$" + "\n"
                              + r"\end{tikzpicture}")
FIGURES["n571_c4_d3"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=4.6cm, xmin=-3.4, xmax=3.4, ymin=-0.6, ymax=4.2,
  xtick={-3,-2,-1,1,2,3}, ytick={1,3}]
  \addplot[otGreenDark!80!otNavy, line width=1.35pt, domain=-3.2:3.2] {0.5*x+2};
  \draw[pente] (axis cs:-2,1) -- (axis cs:0,1) -- (axis cs:0,2);
  \pnt{-2}{1} \pnt{0}{2}
  \node[etiq, fill=none, anchor=south east] at (axis cs:-2.08,1.1) {$E$};
  \node[etiq, fill=none, text=otGreenDark, anchor=north] at (axis cs:-1,0.92) {$+2$};
  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:0.1,1.45) {$+1$};
  \node[etiq, fill=none, text=otGreenDark!80!otNavy, anchor=north west] at (axis cs:2.2,2.95) {$d_3$};
\end{axis}
""" + LEG % r"de $E$, on avance de $2$ et l’on monte de $1$ : point $(0\,;2)$\\$d_3 : y = \frac{1}{2}x + 2$" + "\n" + r"\end{tikzpicture}"

# ---------------- exercice 5 (statistiques)
LIVRES = [3, 6, 9, 6, 3, 3]
FIGURES["n571_e5_barres"] = r"""\begin{tikzpicture}
\begin{axis}[otBarres, width=6.2cm, height=4.4cm, bar width=16pt, ymax=10.5, enlarge x limits=0.12,
  xtick={0,1,2,3,4,5}, ytick={3,6,9}, xlabel={nombre de livres lus}, ylabel={effectif},
  every axis y label/.style={at={(current axis.north west)},anchor=south,yshift=4pt,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  every axis x label/.style={at={(current axis.south)},anchor=north,yshift=-16pt,font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted}]
  \addplot[fill=otNavy!55,draw=otNavy] coordinates {""" + " ".join(f"({k},{e})" for k, e in enumerate(LIVRES)) + r"""};
\end{axis}
\end{tikzpicture}"""
FIGURES["n571_c5_boite"] = boite(0, 1, 2, 3, 5, 0, 5, 1, 1.15, r"$30$ élèves : min $0$, $Q_1 = 1$, médiane $2$, $Q_3 = 3$, max $5$", "livres")


def secteurs(effectifs, choisi, R=1.9):
    tot = sum(effectifs)
    o = [r"\begin{tikzpicture}[font=\otRegular\fontsize{9}{10}\selectfont]"]
    a = 90.0
    for k, e in enumerate(effectifs):
        b = a - 360 * e / tot
        coul = "otOrange!55" if k == choisi else "otNavy!14"
        o.append(rf"\draw[otNavy, line width=0.6pt, fill={coul}] (0,0) -- ({a:.2f}:{R}) arc[start angle={a:.2f}, end angle={b:.2f}, radius={R}] -- cycle;")
        m = (a + b) / 2
        txt = rf"${k}$" if k != choisi else rf"${k}$ : $108°$"
        o.append(rf"\node[text=otInk] at ({m:.2f}:{0.62 * R if k != choisi else 0.55 * R:.2f}) {{{txt}}};")
        a = b
    o.append(rf"\node[anchor=north west, text=otInk, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont, align=left] at ({-R - 0.3},{-R - 0.25}) "
             r"{nombre de livres dans chaque secteur ;\\« $2$ livres » : $\frac{9}{30} \times 360° = 108°$};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["n571_c5_secteur"] = secteurs(LIVRES, 2)

# ---------------- exercice 6 (probabilités) : machine A 25 %, P_A(C) = 0,6, P_Ā(C) = 0,2
_e6 = lambda: binaire("A", Fr(1, 4), bar("A"), Fr(3, 4), "C", Fr(3, 5), bar("C"), Fr(2, 5),  # noqa: E731
                      "C", Fr(1, 5), bar("C"), Fr(4, 5), donnes=(0, 2, 4))
FIGURES["n571_e6_arbre"] = arbre(_e6(), "enonce")
FIGURES["n571_c6_arbre"] = arbre(_e6(), "corrige")


# ---------------- exercice 7 (Pythagore) : triangle rectangle en A, AB = 5, AC = 12 (0,45 cm par unité)
def triangle(corrige):
    k = 0.45
    A, B, C = (0, 0), (0, 5 * k), (12 * k, 0)
    o = [r"\begin{tikzpicture}[font=\normalsize]",
         rf"\draw[otNavy, line width=1.1pt, line join=round] {A} -- {B} -- {C} -- cycle;".replace(" ", " "),
         rf"\draw[otNavy, line width=0.6pt] (0.25,0) -- (0.25,0.25) -- (0,0.25);",
         r"\node[text=otNavy, anchor=north east] at (-0.05,-0.05) {$A$};",
         rf"\node[text=otNavy, anchor=south east] at (-0.05,{B[1] + 0.05:.2f}) {{$B$}};",
         rf"\node[text=otNavy, anchor=north west] at ({C[0] + 0.05:.2f},-0.05) {{$C$}};",
         rf"\node[text=otInk, anchor=east] at (-0.1,{B[1] / 2:.2f}) {{$5$ cm}};",
         rf"\node[text=otInk, anchor=north] at ({C[0] / 2:.2f},-0.1) {{$12$ cm}};"]
    mx, my = C[0] / 2, B[1] / 2
    lx, ly = B[1], C[0]                      # normale extérieure à [BC] : (5, 12) normalisé
    n = (lx ** 2 + ly ** 2) ** 0.5
    o.append(rf"\node[text={'otGreenDark' if corrige else 'otOrange!85!black'}, anchor=south west] at ({mx + 0.12 * lx / n:.2f},{my + 0.12 * ly / n:.2f}) "
             + ("{$13$ cm}" if corrige else "{$?$}") + ";")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["n571_e7_triangle"] = triangle(False)
FIGURES["n571_c7_triangle"] = triangle(True)

# ---------------- exercice 8 (formules de streaming) : A(x) = 12, B(x) = 1,4x + 5
TETE_F = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=7.0cm, height=5.6cm, xmin=-0.6, xmax=10.8, ymin=-1.5, ymax=21,
  xtick={1,2,...,10}, ytick={2,4,...,20}, xlabel={films}, ylabel={coût (€)}]
"""
AB = (r"  \addplot[otNavy, line width=1.35pt, domain=0:10.2] {12};" + "\n"
      r"  \addplot[otOrange!85!black, line width=1.35pt, domain=0:10.2] {1.4*x+5};" + "\n"
      r"  \node[etiq, fill=none, text=otNavy, anchor=north west] at (axis cs:7.3,11.7) {formule A};" + "\n"
      r"  \node[etiq, fill=none, text=otOrange!85!black, anchor=south east] at (axis cs:9.2,18.4) {formule B};" + "\n")
FIGURES["n571_e8_formules"] = TETE_F + AB + r"\end{axis}" + "\n" + r"\end{tikzpicture}"
FIGURES["n571_c8_seuil"] = (TETE_F + AB
                            + r"  \draw[aide] (axis cs:5,12) -- (axis cs:5,0);" + "\n"
                            + r"  \draw[otGreenDark, line width=2.6pt] (axis cs:0,0) -- (axis cs:5,0);" + "\n"
                            + r"  \pnt[otGreenDark]{5}{12}" + "\n"
                            + r"\end{axis}" + "\n"
                            + LEG % r"les droites se coupent en $(5\,;12)$ ; à gauche de $5$ (en vert),\\la droite de B est au-dessous : B est moins chère" + "\n"
                            + r"\end{tikzpicture}")
FIGURES["n571_c8_hausse"] = (TETE_F
                             + r"  \addplot[otNavy, line width=1.35pt, domain=0:10.2] {15};" + "\n"
                             + r"  \addplot[otNavy!35, line width=1pt, dash pattern=on 4pt off 2pt, domain=0:10.2] {12};" + "\n"
                             + r"  \addplot[otOrange!85!black, line width=1.35pt, domain=0:10.2] {1.4*x+5};" + "\n"
                             + r"  \draw[aide] (axis cs:7.142857,15) -- (axis cs:7.142857,0);" + "\n"
                             + r"  \pnt[otGreenDark]{7.142857}{15}" + "\n"
                             + r"  \node[etiq, fill=none, text=otNavy, anchor=south east] at (axis cs:6.6,15.3) {A : $15$ €};" + "\n"
                             + r"\end{axis}" + "\n"
                             + LEG % r"intersection pour $x = \frac{50}{7} \approx 7{,}14$ : B est moins chère\\jusqu’à $7$ films (en pointillés : l’ancien prix de A)" + "\n"
                             + r"\end{tikzpicture}")

# ---------------- exercice 9 (enquête) : P(T) = 0,6, P_T(D) = 0,75, P_T̄(D) = 0,25
FIGURES["n571_c9_arbre"] = arbre(binaire("T", Fr(3, 5), bar("T"), Fr(2, 5), "D", Fr(3, 4), bar("D"), Fr(1, 4),
                                         "D", Fr(1, 4), bar("D"), Fr(3, 4)), "corrige")

# ---------------- DS
TETE_K = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=6.0cm, xmin=-2.6, xmax=4.6, ymin=-5.6, ymax=5,
  xtick={-2,-1,1,2,3,4}, xticklabels={$-2$,,$1$,$2$,,$4$}, ytick={-4,-2,1,3}]
  \addplot[courbe, domain=-2:4] {-x^2+2*x+3};
  \node[etiq, fill=none, text=otNavy, anchor=west] at (axis cs:2.9,1.5) {$\mathcal{C}_k$};
"""
FIGURES["n571_e10_courbe"] = TETE_K + r"\end{axis}" + "\n" + r"\end{tikzpicture}"
FIGURES["n571_c10_courbe"] = (TETE_K
                              + r"  \addplot[otOrange, line width=2.2pt, domain=0:2] {-x^2+2*x+3};" + "\n"
                              + r"  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:-2.4,3) -- (axis cs:4.4,3);" + "\n"
                              + r"  \pnt[otGreenDark]{0}{3} \pnt[otGreenDark]{2}{3}" + "\n"
                              + r"\end{axis}" + "\n"
                              + LEG % r"en orange : $k(x) \ge 3$ pour $x \in [0\,;2]$" + "\n"
                              + r"\end{tikzpicture}")
TETE_DR = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.2cm, height=4.8cm, xmin=-1.2, xmax=5.4, ymin=-3.2, ymax=2.6,
  xtick={1,2,3,4,5}, xticklabels={$1$,,$3$,$4$,$5$}, ytick={-2,-1,1,2}]
  \addplot[courbe, domain=-1:5.2] {0.75*x-2};
  \node[etiq, fill=none, text=otNavy, anchor=south east] at (axis cs:4.9,1.75) {$d$};
"""
FIGURES["n571_e10_droite"] = TETE_DR + r"\end{axis}" + "\n" + r"\end{tikzpicture}"
FIGURES["n571_c10_droite"] = (TETE_DR.replace("xtick={1,2,3,4,5}, xticklabels={$1$,,$3$,$4$,$5$}", "xtick={1,2,3,5}, xticklabels={$1$,,$3$,$5$}")
                              + r"  \draw[pente] (axis cs:0,-2) -- (axis cs:4,-2) -- (axis cs:4,1);" + "\n"
                              + r"  \pnt{0}{-2} \pnt{4}{1}" + "\n"
                              + r"  \node[etiq, fill=none, text=otGreenDark, anchor=north] at (axis cs:2,-2.08) {$+4$};" + "\n"
                              + r"  \node[etiq, fill=none, text=otGreenDark, anchor=west] at (axis cs:4.08,-0.6) {$+3$};" + "\n"
                              + r"\end{axis}" + "\n"
                              + LEG % r"$p = -2$ ; $m = \frac{3}{4}$ : $y = \frac{3}{4}x - 2$" + "\n"
                              + r"\end{tikzpicture}")
FIGURES["n571_c10_signe"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=5.6cm, xmin=-2.0, xmax=4.2, ymin=-4.2, ymax=9.2,
  xtick=\empty, ytick=\empty]
  \addplot[courbe, domain=-1.6:3.6] {-2*(x-3)*(x+1)};
  \addplot[otOrange, line width=2.2pt, domain=-1:3] {-2*(x-3)*(x+1)};
  \draw[otOrange, line width=2.6pt] (axis cs:-1,0) -- (axis cs:3,0);
  \pnt[otGreenDark]{-1}{0} \pnt[otGreenDark]{3}{0}
  \node[etiq, fill=none, text=otGreenDark, anchor=south east] at (axis cs:-1.08,0.15) {$-1$};
  \node[etiq, fill=none, text=otGreenDark, anchor=south west] at (axis cs:3.08,0.15) {$3$};
\end{axis}
""" + LEG % r"$y = -2(x - 3)(x + 1)$ : au-dessus de l’axe\\des abscisses entre $-1$ et $3$ (en orange)" + "\n" + r"\end{tikzpicture}"
_ds = lambda: binaire("A", Fr(3, 10), bar("A"), Fr(7, 10), "B", Fr(1, 2), bar("B"), Fr(1, 2),  # noqa: E731
                      "B", Fr(1, 5), bar("B"), Fr(4, 5), donnes=(0, 1, 2, 3, 4, 5))
FIGURES["n571_e10_arbre"] = arbre(_ds(), "enonce")
FIGURES["n571_c10_arbre"] = arbre(binaire("A", Fr(3, 10), bar("A"), Fr(7, 10), "B", Fr(1, 2), bar("B"), Fr(1, 2),
                                          "B", Fr(1, 5), bar("B"), Fr(4, 5), verts=(0, 2),
                                          droites=[r"$0{,}15$", r"$0{,}15$", r"$0{,}14$", r"$0{,}56$"]), mode="cours")
