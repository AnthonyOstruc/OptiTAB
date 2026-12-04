# -*- coding: utf-8 -*-
r"""Figures du quiz « Logique et raisonnement » (mathématiques Première, notion 570).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Diagrammes d'ensembles (cercles, ellipses emboîtées), droites graduées avec crochets, tableaux, grille des 36 cartes,
paraboles calculées en Python. Toutes les valeurs sont calculées ici et relues par verif_quiz.py (POINTS).
Énoncé (grille des cartes) sans réponse et sans vert ; corrigés en vert (otGreenDark) ; notes courtes sous la figure
(largeur ≤ 6,5 cm, pensée pour le téléphone) ; aucun texte posé sur un trait.
"""
PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt},
  tabT/.style={otMuted,line width=0.6pt},
  axe/.style={otInk,line width=0.7pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"


def f(v):
    return f"{v:.3f}"


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def tableau(lignes, larg, h=0.62, verts=(), oranges=(), gris=()):
    """Tableau : ligne 0 et colonne 0 = en-têtes. verts / oranges / gris : cases (i, j) surlignées.
    Renvoie (code, x_droite, y_bas)."""
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
            elif (i, j) in gris:
                s += f"\\fill[otRule!60] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otMuted"
            elif i == 0 or j == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def legende(x, y, items, pas=0.46, c=0.26):
    """items = [(remplissage, contour, texte, style)] : un carré de couleur puis le texte."""
    s = ""
    for i, (rem, cont, t, st) in enumerate(items):
        yy = y - pas * i
        s += f"\\draw[{cont},fill={rem},line width=0.5pt] ({f(x)},{f(yy)}) rectangle ({f(x + c)},{f(yy - c)});\n"
        s += f"\\node[{st},anchor=west] at ({f(x + c + 0.1)},{f(yy - c / 2)}) {{{t}}};\n"
    return s


def legende_traits(x, y, items, pas=0.46, L=0.55):
    """items = [(style du trait, texte, style du texte)] : un petit trait puis le texte."""
    s = ""
    for i, (tr, t, st) in enumerate(items):
        yy = y - pas * i
        s += f"\\draw[{tr}] ({f(x)},{f(yy)}) -- ({f(x + L)},{f(yy)});\n"
        s += f"\\node[{st},anchor=west] at ({f(x + L + 0.1)},{f(yy)}) {{{t}}};\n"
    return s


def venn(cA=(0.0, 0.0), cB=(1.6, 0.0), r=1.3, commun=True):
    """Deux cercles ; la partie commune est remplie de vert pâle si commun."""
    s = ""
    if commun:
        s += (f"\\begin{{scope}}\\clip ({f(cA[0])},{f(cA[1])}) circle ({f(r)});\n"
              f"\\fill[otGreen!18] ({f(cB[0])},{f(cB[1])}) circle ({f(r)});\\end{{scope}}\n")
    s += f"\\draw[otNavy,line width=0.8pt] ({f(cA[0])},{f(cA[1])}) circle ({f(r)});\n"
    s += f"\\draw[otOrange!85!black,line width=0.8pt] ({f(cB[0])},{f(cB[1])}) circle ({f(r)});\n"
    return s


def colonne(x, y0, valeurs, st, pas=0.42):
    """Nombres empilés, centrés verticalement autour de y0."""
    n = len(valeurs)
    return "".join(noeud(x, y0 + pas * ((n - 1) / 2 - k), f"${v}$", st) for k, v in enumerate(valeurs))


def crochet(x, y, sens, coul, h=0.17, w=0.09):
    """Crochet de borne d'intervalle dessiné à l'abscisse x : sens '[' ou ']' (comme dans l'écriture)."""
    d = w if sens == "[" else -w
    return (f"\\draw[{coul},line width=1.1pt] ({f(x + d)},{f(y + h)}) -- ({f(x)},{f(y + h)}) -- "
            f"({f(x)},{f(y - h)}) -- ({f(x + d)},{f(y - h)});\n")


def barre_int(xa, xb, y, coul, ga, gb, fleche=False):
    """Segment épais de l'intervalle, crochets ga (en xa) et gb (en xb, ignoré si fleche)."""
    s = f"\\draw[{coul},line width=2.2pt] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"
    if fleche:
        s = f"\\draw[{coul},line width=2.2pt,-{{Stealth[length=2.4mm]}}] ({f(xa)},{f(y)}) -- ({f(xb)},{f(y)});\n"
    s += crochet(xa, y, ga, coul)
    if not fleche:
        s += crochet(xb, y, gb, coul)
    return s


def ellipse(cx, cy, rx, ry, contour, rem):
    return f"\\draw[{contour},fill={rem},line width=0.8pt] ({f(cx)},{f(cy)}) ellipse ({f(rx)} and {f(ry)});\n"


def dans_ellipse(x, y, cx, cy, rx, ry):
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2


def carte(x, y, t, rem="white", cont="otMuted", st="cel", w=0.74, h=0.5):
    return (f"\\draw[{cont},fill={rem},line width=0.5pt,rounded corners=1.5pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def courbe(points, style):
    return f"\\draw[{style}] plot coordinates {{" + " ".join(f"({f(x)},{f(y)})" for x, y in points) + "};\n"


# ====================================================================== quiz 1 : ensembles
# a1 : diviseurs de 18 et de 24
D18 = sorted(d for d in range(1, 19) if 18 % d == 0)
D24 = sorted(d for d in range(1, 25) if 24 % d == 0)
_seulA = [d for d in D18 if d not in D24]
_com = [d for d in D18 if d in D24]
_seulB = [d for d in D24 if d not in D18]
FIGURES["a1_corrige"] = fig(
    venn()
    + noeud(-0.55, 1.62, r"$A$ : diviseurs de $18$", "legN") + noeud(2.25, 1.62, r"$B$ : de $24$", "legO")
    + colonne(-0.55, 0.0, _seulA, "cel") + colonne(0.8, 0.0, _com, f"cel,text={VD}") + colonne(2.2, 0.0, _seulB, "cel")
    + notes(-1.3, -1.5, [(r"$A \cap B = \{1\,;2\,;3\,;6\}$ : zone verte", "legV"),
                         (r"dans $A$ et dans $B$ à la fois", "legG")]))
POINTS["a1"] = {"A": D18, "B": D24, "seulA": _seulA, "commun": _com, "seulB": _seulB}

# a2 : ensembles de nombres emboîtés
_rects = [  # (nom, x0, y0, x1, y1, exemple, x_ex, y_ex, style de l'exemple)
    (r"\mathbb{R}", 0.00, 0.00, 6.40, -3.80, r"$\sqrt{3}$", 5.90, -1.90, "cel"),
    (r"\mathbb{Q}", 0.12, -0.50, 5.40, -3.68, r"$\frac{7}{12}$", 4.90, -2.10, f"cel,text={VD}"),
    (r"\mathbb{D}", 0.24, -1.00, 4.40, -3.56, r"$-1{,}5$", 3.90, -2.30, "cel"),
    (r"\mathbb{Z}", 0.36, -1.50, 3.40, -3.44, r"$-3$", 2.90, -2.50, "cel"),
    (r"\mathbb{N}", 0.48, -2.00, 2.40, -3.32, r"$4$", 1.45, -2.75, "cel"),
]
_c = ""
for nom, x0, y0, x1, y1, ex, xe, ye, st in _rects:
    rem = "otGreen!14" if nom == r"\mathbb{Q}" else "white"
    _c += f"\\draw[otNavy,line width=0.7pt,fill={rem},rounded corners=3pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
for nom, x0, y0, x1, y1, ex, xe, ye, st in _rects:
    _c += noeud(x0 + 0.08, y0 - 0.06, f"${nom}$", "legN", "north west") + noeud(xe, ye, ex, st)
FIGURES["a2_corrige"] = fig(_c + notes(-0.05, -3.95, [
    (r"$\frac{7}{12} = 0{,}58333\ldots$ : écriture infinie", "legV"),
    (r"$\frac{7}{12} \in \mathbb{Q}$, mais $\frac{7}{12} \notin \mathbb{D}$ (zone verte)", "legV")]))
POINTS["a2"] = {"ordre": ["N", "Z", "D", "Q", "R"], "place_7_12": "Q"}

# a3 : immeuble (balcon B, cave C) dans l'ensemble des 48 appartements
_nB, _nC, _nBC, _nE = 27, 19, 11, 48
_z = {"B": _nB - _nBC, "BC": _nBC, "C": _nC - _nBC, "aucun": _nE - (_nB + _nC - _nBC)}
FIGURES["a3_corrige"] = fig(
    "\\draw[otMuted,line width=0.7pt,rounded corners=3pt] (-1.7,1.95) rectangle (3.45,-1.85);\n"
    + noeud(-1.6, 1.88, r"$48$ appartements", "legG", "north west")
    + venn()
    + noeud(-0.95, 1.08, r"$B$", "legN") + noeud(2.55, 1.08, r"$C$", "legO")
    + noeud(-0.5, 0.0, f"${_z['B']}$") + noeud(0.8, 0.0, f"${_z['BC']}$", f"cel,text={VD}")
    + noeud(2.15, 0.0, f"${_z['C']}$") + noeud(3.0, -1.5, f"${_z['aucun']}$", f"cel,text={VD}")
    + notes(-1.75, -2.0, [(r"$27 + 19 - 11 = 35$ ont $B$ ou $C$", "legV"),
                          (r"ni l'un ni l'autre : $48 - 35 = 13$", "legV")]))
POINTS["a3"] = _z

# a4 : intervalles I = [-2 ; 6[ et J = ]1 ; 9]
_s4 = 0.45


def X4(v):
    return (v + 3.4) * _s4


_c = f"\\draw[axe] ({f(X4(-3.4))},0) -- ({f(X4(10.2))},0);\n"
for v in (-2, 0, 1, 6, 9):
    _c += f"\\draw[otInk,line width=0.6pt] ({f(X4(v))},0.08) -- ({f(X4(v))},-0.08);\n" + noeud(X4(v), -0.32, f"${v}$")
_c += barre_int(X4(-2), X4(6), 1.05, "otNavy", "[", "[") + noeud(X4(-2) - 0.32, 1.05, "$I$", "legN")
_c += barre_int(X4(1), X4(9), 0.55, "otOrange!85!black", "]", "]") + noeud(X4(1) - 0.32, 0.55, "$J$", "legO")
_c += f"\\draw[otGreen,line width=2.6pt] ({f(X4(1))},0) -- ({f(X4(6))},0);\n"
_c += crochet(X4(1), 0, "]", VD) + crochet(X4(6), 0, "[", VD)
FIGURES["a4_corrige"] = fig(_c + notes(-0.05, -0.65, [
    (r"en vert : $I \cap J = {]}1\,;6{[}$", "legV"),
    (r"$I \cup J = [-2\,;9]$", "legV"),
    (r"$\overline{I} = {]}{-\infty}\,;-2{[} \cup [6\,;+\infty{[}$", "legV"),
    (r"$\overline{J} = {]}{-\infty}\,;1] \cup {]}9\,;+\infty{[}$", "legV")]))
POINTS["a4"] = {"I": (-2, 6, "[", "["), "J": (1, 9, "]", "]"), "inter": (1, 6), "union": (-2, 9)}

# a5 : produit cartésien {P ; F} × {1 ; 2 ; 3 ; 4}
_om = [[f"$({p}\\,;{k})$" for k in range(1, 5)] for p in ("P", "F")]
T5 = [["", "$1$", "$2$", "$3$", "$4$"], ["$P$"] + _om[0], ["$F$"] + _om[1]]
_t, _xd, _yb = tableau(T5, [0.6, 1.15, 1.15, 1.15, 1.15], verts={(1, 1), (1, 2), (1, 3), (1, 4), (2, 3)})
FIGURES["a5_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"$2 \times 4 = 8$ couples (pièce, dé)", "legV"),
    (r"ligne $P$ et $(F\,;3)$ : dans $\Omega$", "legV"),
    (r"$(3\,;F)$ : ordre inversé, pas dans $\Omega$", "legO")]))
POINTS["a5"] = {"couples": [(p, k) for p in ("P", "F") for k in range(1, 5)]}

# ====================================================================== quiz 2
# b1 : table de vérité du « ou »
_vf = [(True, True), (True, False), (False, True), (False, False)]
V_ = lambda b: "V" if b else "F"  # noqa: E731
T1 = [["", "$P$", "$Q$", r"$P$ ou $Q$"]] + [[f"${i}$", V_(p), V_(q), V_(p or q)] for i, (p, q) in enumerate(_vf, 1)]
_t, _xd, _yb = tableau(T1, [0.6, 0.9, 0.9, 1.6], h=0.55, verts={(1, 1), (1, 2), (1, 3)}, oranges={(4, 3)})
FIGURES["b1_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"$P$ : multiple de $3$ ; $Q$ : multiple de $5$", "legG"),
    (r"$n = 15$ : ligne $1$, « $P$ ou $Q$ » vraie", "legV"),
    (r"« ou » n'est faux qu'en ligne $4$", "legO")]))
POINTS["b1"] = {"table": [(p, q, p or q) for p, q in _vf]}

# b2 : négation de « ouvert le lundi et gratuit »
T2 = [["", "gratuit", "payant"],
      ["ouvert lundi", r"$P$ et $Q$", "négation"],
      ["fermé lundi", "négation", "négation"]]
_t, _xd, _yb = tableau(T2, [2.35, 1.95, 1.95], h=0.6, verts={(1, 2), (2, 1), (2, 2)})
FIGURES["b2_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"vert : au moins une condition manque", "legV"),
    (r"fermé le lundi ou payant", "legV")]))
POINTS["b2"] = {"cases_negation": [(o, g) for o in (True, False) for g in (True, False) if not (o and g)]}

# b3 : une courbe qui ne dépasse jamais y = 3
_f3 = lambda x: 3 - 0.5 * (x - 1) ** 2  # noqa: E731
_pts = [(-1.2 + 4.4 * k / 80, _f3(-1.2 + 4.4 * k / 80)) for k in range(81)]
_c = ("\\draw[axe] (-1.6,0) -- (3.9,0);\n\\draw[axe] (0,-0.35) -- (0,3.85);\n"
      + noeud(3.85, -0.28, "$x$", "legG") + noeud(-0.25, 3.75, "$y$", "legG")
      + "\\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt] (-1.5,3) -- (3.7,3);\n"
      + noeud(3.7, 3.08, "$y = 3$", "legO", "south east")
      + courbe(_pts, f"{VD},line width=1.3pt")
      + f"\\fill[{VD}] (1,3) circle (2.2pt);\n"
      + "\\draw[otInk,line width=0.6pt] (1,0.08) -- (1,-0.08);\n" + noeud(1, -0.3, "$1$")
      + noeud(-0.2, -0.3, "$0$")
      + noeud(3.3, 1.95, r"$\mathcal{C}_f$", f"cel,text={VD}"))
FIGURES["b3_corrige"] = fig(_c + notes(-1.6, -0.65, [
    (r"exemple où la négation est vraie :", "legG"),
    (r"pour tout $x$, $f(x) \le 3$", "legV"),
    (r"égalité permise : $f(1) = 3$", "legV")]))
POINTS["b3"] = {"max": max(y for _, y in _pts), "fmin": min(y for _, y in _pts)}

# b4 : « se termine par 5 » inclus dans « multiple de 5 »
_O4 = (3.3, -2.0, 2.6, 1.4)
_I4 = (2.5, -2.0, 1.15, 0.85)
_in4 = {5: (2.0, -2.0), 15: (2.6, -1.6), 35: (2.8, -2.35)}
_out4 = {10: (4.3, -1.5), 20: (4.6, -2.2), 40: (4.2, -2.8)}
_ext4 = {7: (0.45, -3.25), 12: (5.75, -3.35)}
_c = ("\\draw[otMuted,line width=0.7pt,rounded corners=3pt] (0,0) rectangle (6.2,-3.6);\n"
      + noeud(0.1, -0.05, "entiers naturels", "legG", "north west")
      + ellipse(*_O4, "otNavy", "otSky") + ellipse(*_I4, VD, "otGreen!18"))
_c += "".join(noeud(x, y, f"${v}$", f"cel,text={VD}") for v, (x, y) in _in4.items())
_c += "".join(noeud(x, y, f"${v}$", f"cel,text={OR}" if v == 20 else "cel") for v, (x, y) in _out4.items())
_c += "".join(noeud(x, y, f"${v}$", "cel,text=otMuted") for v, (x, y) in _ext4.items())
FIGURES["b4_corrige"] = fig(_c + legende(0.0, -3.8, [
    ("otGreen!18", VD, r"se terminent par $5$", "legV"),
    ("otSky", "otNavy", r"multiples de $5$", "legN")]) + notes(-0.05, -4.7, [
    (r"vert inclus dans bleu : l'implication", "legV"),
    (r"$20$ : multiple de $5$, ne finit pas par $5$", "legO")]))
POINTS["b4"] = {"in": _in4, "out": _out4, "ext": _ext4, "O": _O4, "I": _I4}

# b5 : ]5 ; +∞[ inclus dans [2 ; +∞[
_s5 = 0.7


def X5(v):
    return (v + 0.4) * _s5


_c = f"\\draw[axe] ({f(X5(-0.4))},0) -- ({f(X5(8.6))},0);\n"
for v in (0, 2, 3, 5):
    _c += f"\\draw[otInk,line width=0.6pt] ({f(X5(v))},0.08) -- ({f(X5(v))},-0.08);\n"
    _c += noeud(X5(v), -0.32, f"${v}$", f"cel,text={OR}" if v == 3 else "cel")
_c += barre_int(X5(2), X5(8.5), 0.5, "otOrange!85!black", "[", None, fleche=True) + noeud(X5(2) - 0.12, 0.5, r"$x \ge 2$", "legO", "east")
_c += barre_int(X5(5), X5(8.5), 1.0, VD, "]", None, fleche=True) + noeud(X5(5) - 0.12, 1.0, r"$x > 5$", "legV", "east")
_c += f"\\fill[otOrange!85!black] ({f(X5(3))},0) circle (2.3pt);\n"
FIGURES["b5_corrige"] = fig(_c + notes(-0.05, -0.65, [
    (r"vert inclus dans orange : suffisante", "legV"),
    (r"$x = 3$ : $x \ge 2$ sans $x > 5$", "legO"),
    (r"donc pas nécessaire", "legO")]))
POINTS["b5"] = {"P": (5, "ouvert"), "Q": (2, "fermé"), "contre": 3}

# ====================================================================== quiz 3
# c1 : tableau de valeurs (identité ou équation)
_xs1 = [-2, 0, 1, 3]
_e1 = [lambda x: (x - 3) * (x + 3), lambda x: x ** 2 - 9, lambda x: (x - 3) ** 2]
_n1 = [r"$(x - 3)(x + 3)$", r"$x^2 - 9$", r"$(x - 3)^2$"]
T1c = [["$x$"] + [f"${v}$" for v in _xs1]] + [[n] + [f"${g(v)}$" for v in _xs1] for n, g in zip(_n1, _e1)]
_vc1 = {(i, j) for i in (1, 2) for j in range(1, 5)}
_oc1 = {(3, j) for j, v in enumerate(_xs1, 1) if _e1[2](v) != _e1[1](v)}
_t, _xd, _yb = tableau(T1c, [2.25, 0.85, 0.85, 0.85, 0.85], h=0.58, verts=_vc1, oranges=_oc1)
FIGURES["c1_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"lignes $1$ et $2$ toujours égales : identité", "legV"),
    (r"ligne $3$ : égale seulement en $x = 3$", "legO")]))
POINTS["c1"] = {"valeurs": {v: [g(v) for g in _e1] for v in _xs1}}

# c2 : x² − 6x + m pour m = 9 (une solution) et m = 5 (deux solutions)
_sx, _sy = 0.85, 0.42


def P2(x, m):
    return x * x - 6 * x + m


_g9 = [(x, P2(x, 9)) for x in [0.72 + 4.56 * k / 60 for k in range(61)]]
_g5 = [(x, P2(x, 5)) for x in [0.0 + 6.0 * k / 60 for k in range(61)]]
_c = (f"\\draw[axe] (-0.3,0) -- ({f(6.5 * _sx)},0);\n\\draw[axe] (0,{f(-4.5 * _sy)}) -- (0,{f(5.7 * _sy)});\n"
      + noeud(6.45 * _sx, -0.28, "$x$", "legG") + noeud(-0.25, 5.55 * _sy, "$y$", "legG")
      + courbe([(x * _sx, y * _sy) for x, y in _g5], "otOrange!85!black,line width=1.0pt,dash pattern=on 4pt off 2pt")
      + courbe([(x * _sx, y * _sy) for x, y in _g9], f"{VD},line width=1.3pt")
      + f"\\fill[{VD}] ({f(3 * _sx)},0) circle (2.3pt);\n" + noeud(3 * _sx, 0.3, "$3$", f"cel,text={VD}"))
FIGURES["c2_corrige"] = fig(_c + legende_traits(0.0, -2.25, [
    (f"{VD},line width=1.3pt", r"$m = 9$ : $\Delta = 0$, un seul point", "legV"),
    ("otOrange!85!black,line width=1.0pt,dash pattern=on 4pt off 2pt", r"$m = 5$ : $\Delta = 16$, deux solutions", "legO")]))
POINTS["c2"] = {"delta": {m: 36 - 4 * m for m in (5, 9)}, "sommet9": min(y for _, y in _g9)}

# c3 : contre-exemples de « (x + 2)² > x² » : x ≤ −1
_s3 = 1.0


def X3(v):
    return (v + 3.6) * _s3


_c = f"\\draw[axe] ({f(X3(-3.6))},0) -- ({f(X3(1.9))},0);\n"
_c += f"\\draw[otGreen,line width=2.6pt] ({f(X3(-3.55))},0) -- ({f(X3(-1))},0);\n" + crochet(X3(-1), 0, "]", VD)
_pts3 = {-3: True, -2: True, -1: True, -0.5: False, 0: False}
_lab3 = {-3: "$-3$", -2: "$-2$", -1: "$-1$", -0.5: r"$-\frac{1}{2}$", 0: "$0$"}
for v, ce in _pts3.items():
    col = VD if ce else "otNavy"
    _c += f"\\fill[{col}] ({f(X3(v))},0) circle (2.4pt);\n" + noeud(X3(v), 0.27 if v == -0.5 else -0.27, _lab3[v], f"cel,text={col}", "south" if v == -0.5 else "north")
_c += noeud(X3(-2.4), 0.36, "contre-exemples", "legV") + noeud(X3(0.75), 0.36, "vraie", "legN")
FIGURES["c3_corrige"] = fig(_c + notes(-0.05, -0.95, [
    (r"$(x + 2)^2 - x^2 = 4x + 4$", "legG"),
    (r"contre-exemple : $4x + 4 \le 0$, soit $x \le -1$", "legV"),
    (r"$-\frac{1}{2}$ : négatif, mais pas contre-exemple", "legN")]))
POINTS["c3"] = {v: (v + 2) ** 2 > v ** 2 for v in _pts3}

# c4 : n et 3n + 1 pour n de 0 à 7
T4 = [["$n$"] + [f"${n}$" for n in range(8)], ["$3n + 1$"] + [f"${3 * n + 1}$" for n in range(8)]]
_t, _xd, _yb = tableau(T4, [1.2] + [0.62] * 8, h=0.6, verts={(1, n + 1) for n in range(0, 8, 2)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"$n$ pair : $3n + 1$ impair (cases vertes)", "legV"),
    (r"le tableau illustre, la preuve démontre", "legG")]))
POINTS["c4"] = {n: 3 * n + 1 for n in range(8)}

# c5 : les quatre raisonnements et leur phrase d'annonce
_R5 = [("Contre-exemple", r"« Pour $x = \ldots$, c'est faux. »"),
       ("Disjonction des cas", r"« Si $n$ pair… ; si $n$ impair… »"),
       ("Contraposée", r"« Montrons non $Q \Rightarrow$ non $P$. »"),
       ("Absurde", r"« Supposons le contraire… »")]
_c = ""
for k, (nom, ph) in enumerate(_R5):
    y0 = -1.05 * k
    _c += f"\\draw[otRule,fill=otSky!60,line width=0.6pt,rounded corners=3pt] (0,{f(y0)}) rectangle (6.2,{f(y0 - 0.92)});\n"
    _c += noeud(0.12, y0 - 0.06, nom, "legN", "north west") + noeud(0.12, y0 - 0.48, ph, f"leg,text={VD}", "north west")
FIGURES["c5_corrige"] = fig(_c)
POINTS["c5"] = [n for n, _ in _R5]

# ====================================================================== épreuve : cartes de 1 à 36
CARTES = list(range(1, 37))
A_ = [n for n in CARTES if n % 4 == 0]
B_ = [n for n in CARTES if n % 6 == 0]
AB = [n for n in A_ if n in B_]
UNION = sorted(set(A_) | set(B_))
_cw, _ch = 0.88, 0.6


def grille36(style):
    """Grille 6 × 6 des cartes ; style(n) → (remplissage, contour, style du texte)."""
    s = ""
    for n in CARTES:
        i, j = divmod(n - 1, 6)
        x, y = j * (_cw + 0.08) + _cw / 2, -i * (_ch + 0.08) - _ch / 2
        rem, cont, st = style(n)
        s += carte(x, y, f"${n}$", rem, cont, st, _cw, _ch)
    return s, -6 * (_ch + 0.08)


_g, _gb = grille36(lambda n: ("white", "otMuted", "cel"))
FIGURES["ex_enonce"] = fig(_g)


def _st_x1(n):
    if n in AB:
        return "otGreen!30", VD, f"cel,text={VD}"
    if n in A_:
        return "otNavy!14", "otNavy", "cel,text=otNavy"
    if n in B_:
        return "otOrange!22", "otOrange!85!black", f"cel,text={OR}"
    return "white", "otRule", "cel,text=otMuted"


_g, _gb = grille36(_st_x1)
FIGURES["x1_corrige"] = fig(_g + legende(0.0, _gb - 0.15, [
    ("otGreen!30", VD, r"$A \cap B = \{12\,;24\,;36\}$", "legV"),
    ("otNavy!14", "otNavy", r"seulement $A$ (multiples de $4$)", "legN"),
    ("otOrange!22", "otOrange!85!black", r"seulement $B$ (multiples de $6$)", "legO")]))
POINTS["x1"] = {"A": A_, "B": B_, "AB": AB}

_sA = [n for n in A_ if n not in B_]
_sB = [n for n in B_ if n not in A_]
FIGURES["x2_corrige"] = fig(
    venn()
    + noeud(-0.55, 1.62, r"$A$ : $9$ cartes", "legN") + noeud(2.25, 1.62, r"$B$ : $6$ cartes", "legO")
    + colonne(-0.78, 0.0, _sA[:3], "cel", 0.45) + colonne(-0.25, 0.0, _sA[3:], "cel", 0.45)
    + colonne(0.8, 0.0, AB, f"cel,text={VD}", 0.45) + colonne(2.2, 0.0, _sB, "cel", 0.45)
    + notes(-1.3, -1.5, [(r"$6 + 3 + 3 = 12$ cartes", "legV"),
                         (r"formule : $9 + 6 - 3 = 12$", "legV")]))
POINTS["x2"] = {"seulA": _sA, "commun": AB, "seulB": _sB}

_g, _gb = grille36(lambda n: ("otRule!60", "otMuted", "cel,text=otMuted") if n in UNION
                   else ("otGreen!22", VD, f"cel,text={VD}"))
FIGURES["x3_corrige"] = fig(_g + legende(0.0, _gb - 0.15, [
    ("otGreen!22", VD, r"ni multiple de $4$, ni de $6$ : $24$ cartes", "legV"),
    ("otRule!60", "otMuted", r"$A \cup B$ : $12$ cartes", "legG")]) + notes(-0.05, _gb - 1.15, [
    (r"$P = \frac{24}{36} = \frac{2}{3}$", "legV")]))
POINTS["x3"] = {"complementaire": [n for n in CARTES if n not in UNION]}

# x4 : A et B rangées sur une même échelle
def X8(v):
    return 0.55 + v * 0.155


_c = noeud(0.12, 0.0, "$A$", "legN") + noeud(0.12, -0.8, "$B$", "legO")
for v in A_:
    if v in AB:
        _c += carte(X8(v), 0.0, f"${v}$", "otGreen!30", VD, f"petit,text={VD}", 0.48, 0.44)
    elif v == 4:
        _c += carte(X8(v), 0.0, f"${v}$", "otOrange!22", "otOrange!85!black", f"petit,text={OR}", 0.48, 0.44)
    else:
        _c += carte(X8(v), 0.0, f"${v}$", "otNavy!10", "otNavy", "petit,text=otNavy", 0.48, 0.44)
for v in B_:
    if v in AB:
        _c += carte(X8(v), -0.8, f"${v}$", "otGreen!30", VD, f"petit,text={VD}", 0.48, 0.44)
    else:
        _c += carte(X8(v), -0.8, f"${v}$", "white", "otOrange!85!black", "petit", 0.48, 0.44)
FIGURES["x4_corrige"] = fig(_c + notes(-0.05, -1.25, [
    (r"$4 \in A$, mais $4 \notin B$ : $A \not\subset B$", "legO"),
    (r"seuls $12$, $24$, $36$ sont dans les deux", "legV")]))
POINTS["x4"] = {"contre": 4, "A": A_, "B": B_}

# x5 : A × B, tableau de 9 lignes et 6 colonnes
T5x = [[""] + [f"${b}$" for b in B_]] + [[f"${a}$"] + ["" for _ in B_] for a in A_]
_v5 = {(i, j) for i in range(1, 10) for j in range(1, 7)}
T5x[A_.index(8) + 1][B_.index(30) + 1] = r"$\bullet$"
_t, _xd, _yb = tableau(T5x, [0.62] + [0.62] * 6, h=0.38, verts=_v5)
FIGURES["x5_corrige"] = fig(_t + notes(-0.05, _yb - 0.12, [
    (r"$9$ lignes $\times$ $6$ colonnes $= 54$ couples", "legV"),
    (r"$\bullet$ : le couple $(8\,;30)$", "legV")]))
POINTS["x5"] = {"lignes": len(A_), "colonnes": len(B_)}

# x6 : les six cartes de B sont paires
_c = ""
for k, v in enumerate(B_):
    _c += carte(0.45 + 0.98 * k, 0.0, f"${v}$", "otGreen!22", VD, f"cel,text={VD}", 0.8, 0.56)
    _c += noeud(0.45 + 0.98 * k, -0.52, "pair", f"petit,text={VD}")
FIGURES["x6_corrige"] = fig(_c + notes(-0.05, -0.85, [
    (r"$6k = 2 \times 3k$ : les six cartes sont paires", "legV"),
    (r"« toutes paires » vraie, négation fausse", "legG")]))
POINTS["x6"] = {"B": B_, "pairs": all(v % 2 == 0 for v in B_)}

# x7 : multiples de 12 inclus dans A
_O7 = (3.0, -1.5, 2.9, 1.4)
_I7 = (2.2, -1.5, 1.1, 0.85)
_in7 = {12: (1.8, -1.5), 24: (2.45, -1.15), 36: (2.45, -1.85)}
_out7 = {4: (4.1, -1.0), 8: (4.9, -1.0), 16: (4.1, -1.5), 20: (4.9, -1.5), 28: (4.1, -2.0), 32: (4.9, -2.0)}
_c = ellipse(*_O7, "otNavy", "otSky") + ellipse(*_I7, VD, "otGreen!18")
_c += "".join(noeud(x, y, f"${v}$", f"cel,text={VD}") for v, (x, y) in _in7.items())
_c += "".join(noeud(x, y, f"${v}$", f"cel,text={OR}" if v == 8 else "cel") for v, (x, y) in _out7.items())
FIGURES["x7_corrige"] = fig(_c + legende(0.1, -3.1, [
    ("otGreen!18", VD, r"multiples de $12$ : $A \cap B$", "legV"),
    ("otSky", "otNavy", r"multiples de $4$ : $A$", "legN")]) + notes(0.05, -4.0, [
    (r"$8$ : multiple de $4$, pas de $12$", "legO")]))
POINTS["x7"] = {"in": _in7, "out": _out7, "O": _O7, "I": _I7}

# x8 : multiples de 4 sur une droite, écart de 4
_s8 = 0.25


def X9(v):
    return (v + 0.6) * _s8


_c = f"\\draw[axe] ({f(X9(-0.6))},0) -- ({f(X9(25.4))},0);\n"
for v in range(0, 25, 4):
    _c += f"\\fill[{VD}] ({f(X9(v))},0) circle (2.2pt);\n" + noeud(X9(v), -0.32, f"${v}$", f"cel,text={VD}")
_c += (f"\\draw[{VD},line width=0.8pt] ({f(X9(8))},0.12) .. controls ({f(X9(9.3))},0.75) and ({f(X9(10.7))},0.75) .. ({f(X9(12))},0.12);\n"
       + noeud(X9(10), 0.95, r"écart $4$", "legV"))
_c += (f"\\draw[otOrange!85!black,line width=1.0pt] ({f(X9(10) - 0.07)},-0.07) -- ({f(X9(10) + 0.07)},0.07);\n"
       f"\\draw[otOrange!85!black,line width=1.0pt] ({f(X9(10) - 0.07)},0.07) -- ({f(X9(10) + 0.07)},-0.07);\n"
       + noeud(X9(10), -0.32, "$10$", f"cel,text={OR}"))
FIGURES["x8_corrige"] = fig(_c + notes(-0.05, -0.7, [
    (r"deux multiples de $4$ voisins : écart $4$", "legV"),
    (r"$8$ et $10$ : $10$ n'est pas dans $A$", "legO")]))
POINTS["x8"] = {"multiples": list(range(0, 25, 4)), "ecart": 4}

assert not any(m in FIGURES["ex_enonce"] for m in ("otGreen", "legV"))
