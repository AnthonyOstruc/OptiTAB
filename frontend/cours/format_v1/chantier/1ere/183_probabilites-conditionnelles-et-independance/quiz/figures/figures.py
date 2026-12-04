# -*- coding: utf-8 -*-
r"""Figures du quiz « Probabilités conditionnelles et indépendance » (mathématiques Première, notion 183).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Arbres : outil commun outils/quiz_arbres.py (probabilités posées à côté des branches, jamais dessus).
Tableaux, grilles de 100 et barres : dessinés ici ; toutes les valeurs sont calculées en Python et relues par
verif_quiz.py (POINTS). Énoncés sans réponse et sans vert ; corrigés en vert (otGreenDark) ; notes courtes sous
la figure (largeur pensée pour le téléphone).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "outils"))
from quiz_arbres import arbre  # noqa: E402

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"


def f(v):
    return f"{v:.3f}"


def fr(v, nd=4):
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def arbre_n(racine, dx=1.9, dy=0.62, vert=lambda ch: False, feuille=None, lignes=(), pas=0.5):
    """Arbre de quiz_arbres + notes sous la feuille la plus basse."""
    code, feuilles = arbre(racine, dx=dx, dy=dy, vert=vert, feuille=feuille)
    y = -(len(feuilles) - 1) / 2 * dy - 0.4
    return code.replace("\\end{tikzpicture}", notes(-0.1, y, lignes, pas) + "\\end{tikzpicture}"), feuilles


def tableau(lignes, larg, h=0.62, verts=(), oranges=()):
    """Tableau : lignes = liste de lignes de textes (TeX) ; ligne 0 = en-têtes ; colonne 0 = en-têtes.
    verts / oranges : cases (i, j) surlignées. Renvoie (code, x_droite, y_bas)."""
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
                st = "cel,text=otOrange!80!black"
            elif i == 0 or j == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            s += f"\\node[{st}] at ({f((x0 + x1) / 2)},{f((y0 + y1) / 2)}) {{{t}}};\n"
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def grille(couleurs, par_ligne=10, c=0.36, g=0.07):
    """Grille d'icônes carrées : couleurs = liste de (remplissage, contour) dans l'ordre de lecture."""
    s = ""
    for k, (rem, cont) in enumerate(couleurs):
        i, j = divmod(k, par_ligne)
        x, y = j * (c + g), -i * (c + g)
        s += f"\\draw[{cont},fill={rem},line width=0.5pt] ({f(x)},{f(y)}) rectangle ({f(x + c)},{f(y - c)});\n"
    lignes = (len(couleurs) + par_ligne - 1) // par_ligne
    return s, -lignes * (c + g)


def legende(x, y, items, pas=0.46, c=0.26):
    """items = [(remplissage, contour, texte, style)] : un carré de couleur puis le texte."""
    s = ""
    for i, (rem, cont, t, st) in enumerate(items):
        yy = y - pas * i
        s += f"\\draw[{cont},fill={rem},line width=0.5pt] ({f(x)},{f(yy)}) rectangle ({f(x + c)},{f(yy - c)});\n"
        s += f"\\node[{st},anchor=west] at ({f(x + c + 0.1)},{f(yy - c / 2)}) {{{t}}};\n"
    return s


def barre(y, segments, L=5.0, h=0.45):
    """Barre empilée de 0 à 1 (longueur L) : segments = [(fraction, remplissage, contour)]."""
    s, x = "", 0.0
    for fr_, rem, cont in segments:
        s += f"\\draw[{cont},fill={rem},line width=0.6pt] ({f(x)},{f(y)}) rectangle ({f(x + fr_ * L)},{f(y + h)});\n"
        x += fr_ * L
    return s


B_, NB = "B", r"\overline{B}"
A_, NA = "A", r"\overline{A}"

# ====================================================================== quiz 1
# a1 : médiathèque (tableau de l'énoncé, ligne A en vert)
MED = [["", "$L$", r"$\overline{L}$", "Total"],
       ["$A$", "$54$", "$126$", "$180$"],
       ["$J$", "$66$", "$54$", "$120$"],
       ["Total", "$120$", "$180$", "$300$"]]
_t, _xd, _yb = tableau(MED, [1.15, 1.05, 1.05, 1.05], verts={(1, 0), (1, 1), (1, 2), (1, 3)}, oranges={(3, 1)})
FIGURES["a1_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"parmi les adultes (ligne $A$) : $P_A(L) = 54/180 = 0{,}3$", "legV"),
    (r"$54/120$ : on divise par la colonne $L$ ; c'est $P_L(A)$", "legO")]))
POINTS["a1"] = {"A": 180, "AL": 54, "L": 120, "total": 300}

# a2 : carte de fidélité : branche C -> F
C_, NC, F_, NF = "C", r"\overline{C}", "F", r"\overline{F}"
A2 = [(C_, r"\ldots", [(F_, "0{,}7", []), (NF, r"\ldots", [])]),
      (NC, r"\ldots", [(F_, r"\ldots", []), (NF, r"\ldots", [])])]
FIGURES["a2_corrige"], _ = arbre_n(A2, vert=lambda ch: ch == [C_, F_], lignes=[
    (r"« parmi les clients qui paient par carte » :", "legG"),
    (r"branche $C \to F$ : $P_C(F) = 0{,}7$", "legV")])

# a3 : arbre 0,45 / 0,2 / 0,6
A3E = [(A_, "0{,}45", [(B_, "0{,}2", []), (NB, r"\ldots", [])]),
       (NA, r"\ldots", [(B_, "0{,}6", []), (NB, r"\ldots", [])])]
A3C = [(A_, "0{,}45", [(B_, "0{,}2", []), (NB, "0{,}8", [])]),
       (NA, "0{,}55", [(B_, "0{,}6", []), (NB, "0{,}4", [])])]
FIGURES["a3_enonce"], _ = arbre(A3E)
FIGURES["a3_corrige"], _ = arbre_n(A3C, vert=lambda ch: ch == [NA, B_],
                                   feuille=lambda ch: "$0{,}33$" if ch == [NA, B_] else "",
                                   lignes=[(r"$P(\overline{A}) = 1 - 0{,}45 = 0{,}55$", "legV"),
                                           (r"$P(\overline{A} \cap B) = 0{,}55 \times 0{,}6 = 0{,}33$", "legV")])
POINTS["a3"] = {"PA": 0.45, "PAB": 0.2, "PAbB": 0.6}

# a4 : trois fournisseurs
D_, ND = "D", r"\overline{D}"
FOUR = [("F_1", 0.5, 0.01), ("F_2", 0.3, 0.02), ("F_3", 0.2, 0.05)]
A4 = [(nom, fr(p), [(D_, fr(q), []), (ND, fr(1 - q), [])]) for nom, p, q in FOUR]
_ch4 = {nom: fr(p * q) for nom, p, q in FOUR}
_a4, _ = arbre_n(A4, dx=2.0, dy=0.58, vert=lambda ch: ch[-1] == D_,
                 feuille=lambda ch: f"${_ch4[ch[0]]}$" if ch[-1] == D_ else "",
                 lignes=[(r"trois chemins vers $D$ (en vert) :", "legG"),
                         (r"$P(D) = 0{,}005 + 0{,}006 + 0{,}01 = 0{,}021$", "legV")])


def _decale(code, texte, dx):
    """Décale vers la droite l'étiquette « texte » d'une branche horizontale (sinon collée à la branche voisine)."""
    lignes = code.split("\n")
    for i, l in enumerate(lignes):
        if "{$" + texte + "$}" in l and "anchor=south east" in l:
            a, b = l.split(") {$")[0].rsplit(" at (", 1)
            x, y = (float(v) for v in b.split(","))
            lignes[i] = f"{a} at ({x + dx:.3f},{y:.3f}) {{${texte}$}};"
            return "\n".join(lignes)
    raise ValueError(texte)


FIGURES["a4_corrige"] = _decale(_a4, "0{,}3", 0.5)
POINTS["a4"] = {"chemins": [p * q for _, p, q in FOUR]}

# a5 : deux urnes
G_, NG = "G", r"\overline{G}"
URN = [("U_1", 0.4, 0.5), ("U_2", 0.6, 0.25)]
A5 = [(nom, fr(p), [(G_, fr(q), []), (NG, fr(1 - q), [])]) for nom, p, q in URN]
_ch5 = {(nom, G_): p * q for nom, p, q in URN}
_ch5.update({(nom, NG): p * (1 - q) for nom, p, q in URN})
FIGURES["a5_corrige"], _ = arbre_n(A5, vert=lambda ch: ch[-1] == G_,
                                   feuille=lambda ch: f"${fr(_ch5[tuple(ch)])}$",
                                   lignes=[(r"$P(G) = 0{,}2 + 0{,}15 = 0{,}35$", "legV"),
                                           (r"chemins : $0{,}2 + 0{,}2 + 0{,}15 + 0{,}45 = 1$", "legG")])
POINTS["a5"] = {"chemins": _ch5}

# ====================================================================== quiz 2
# b1 : P_A(B) = P(B) = 0,7 : les deux branches vers B portent 0,7
B1 = [(A_, "0{,}4", [(B_, "0{,}7", []), (NB, "0{,}3", [])]),
      (NA, "0{,}6", [(B_, "0{,}7", []), (NB, "0{,}3", [])])]
FIGURES["b1_corrige"], _ = arbre_n(B1, vert=lambda ch: ch[-1] == B_,
                                   feuille=lambda ch: {A_: "$0{,}28$", NA: "$0{,}42$"}[ch[0]] if ch[-1] == B_ else "",
                                   lignes=[(r"même poids $0{,}7$ vers $B$ : $P_A(B) = P(B)$", "legV"),
                                           (r"$P(A \cap B) = 0{,}28 = 0{,}4 \times 0{,}7$", "legV")])
POINTS["b1"] = {"PAbarB": (0.7 - 0.4 * 0.7) / 0.6}


# b2 : dé à 12 faces
def b2_corrige():
    w = 0.78
    s = ""
    for k in range(1, 13):
        i, j = divmod(k - 1, 6)
        x, y = j * w, -i * w
        pair, mult3 = k % 2 == 0, k % 3 == 0
        if pair and mult3:
            s += f"\\fill[otGreen!22] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y - w)});\n"
        elif mult3:
            s += f"\\fill[otOrange!22] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y - w)});\n"
        s += f"\\draw[tabT] ({f(x)},{f(y)}) rectangle ({f(x + w)},{f(y - w)});\n"
        if pair:
            coul = VD if mult3 else "otNavy"
            s += f"\\draw[{coul},line width=1.3pt] ({f(x + 0.08)},{f(y - 0.08)}) rectangle ({f(x + w - 0.08)},{f(y - w + 0.08)});\n"
        st = f"cel,text={VD}" if (pair and mult3) else "cel"
        s += f"\\node[{st}] at ({f(x + w / 2)},{f(y - w / 2)}) {{${k}$}};\n"
    s += legende(0, -2 * w - 0.25, [
        ("white", "otNavy,line width=1.3pt", r"$A$ : nombre pair ($6$ faces)", "legN"),
        ("otOrange!22", "otMuted", r"$B$ : multiple de $3$ ($4$ faces)", "legO"),
        ("otGreen!22", f"{VD},line width=1.3pt", r"$A \cap B = \{6\,;12\}$", "legV")])
    s += notes(-0.05, -2 * w - 1.7, [(r"$P(A \cap B) = 2/12 = 1/6$", "legV"),
                                     (r"$P(A) \times P(B) = 1/2 \times 1/3 = 1/6$", "legV")])
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()
POINTS["b2"] = {"A": [k for k in range(1, 13) if k % 2 == 0], "B": [k for k in range(1, 13) if k % 3 == 0]}

# b3 : filtre anti-spam
S_, NS, I_, NI = "S", r"\overline{S}", "I", r"\overline{I}"
SPAM = [(S_, 0.2, 0.9), (NS, 0.8, 0.05)]
B3 = [(nom, fr(p), [(I_, fr(q), []), (NI, fr(1 - q), [])]) for nom, p, q in SPAM]
_ch3 = {nom: p * q for nom, p, q in SPAM}
FIGURES["b3_corrige"], _ = arbre_n(B3, vert=lambda ch: ch[-1] == I_,
                                   feuille=lambda ch: f"${fr(_ch3[ch[0]])}$" if ch[-1] == I_ else "",
                                   lignes=[(r"$P(I) = 0{,}18 + 0{,}04 = 0{,}22$", "legV"),
                                           (r"$P_I(S) = 0{,}18/0{,}22 = 9/11 \approx 0{,}818$", "legV")])
POINTS["b3"] = {"chemins": _ch3}

# b4 : tableau de probabilités, A et B indépendants
_pa, _pb = 0.3, 0.8
B4T = [["", "$B$", r"$\overline{B}$", "Total"],
       ["$A$", f"${fr(_pa * _pb)}$", f"${fr(_pa * (1 - _pb))}$", f"${fr(_pa)}$"],
       [r"$\overline{A}$", f"${fr((1 - _pa) * _pb)}$", f"${fr((1 - _pa) * (1 - _pb))}$", f"${fr(1 - _pa)}$"],
       ["Total", f"${fr(_pb)}$", f"${fr(1 - _pb)}$", "$1$"]]
_t, _xd, _yb = tableau(B4T, [1.0, 1.1, 1.1, 1.1], verts={(1, 1), (1, 2), (2, 1)}, oranges={(2, 2)})
FIGURES["b4_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"chaque case = produit (indépendance)", "legG"),
    (r"$A \cup B$ : cases vertes, $0{,}24 + 0{,}06 + 0{,}56$", "legV"),
    (r"$P(A \cup B) = 0{,}86 = 1 - 0{,}14$", "legV")]))
POINTS["b4"] = {"cases": [_pa * _pb, _pa * (1 - _pb), (1 - _pa) * _pb, (1 - _pa) * (1 - _pb)]}


# b5 : 100 courriels
def b5_corrige():
    coul = ([("otGreen!55", VD)] * 18 + [("otNavy!25", "otNavy!60")] * 2
            + [("otOrange!45", "otOrange!80!black")] * 4 + [("white", "otMuted!70")] * 76)
    s, bas = grille(coul)
    s += legende(0, bas - 0.2, [
        ("otGreen!55", VD, r"spam classé indésirable : $18$", "legV"),
        ("otNavy!25", "otNavy!60", r"spam non classé : $2$", "legN"),
        ("otOrange!45", "otOrange!80!black", r"courriel normal classé : $4$", "legO"),
        ("white", "otMuted!70", r"courriel normal non classé : $76$", "legG")])
    s += notes(-0.05, bas - 2.1, [(r"$22$ classés, dont $4$ non-spams : $4/22 \approx 0{,}18$", "legV"),
                                  (r"$P_I(S) = 18/22 \approx 0{,}818$", "legV")])
    POINTS["b5"] = {"classes": 22, "spams_classes": 18}
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ====================================================================== quiz 3
# c1 : urne 4 V 2 J sans remise
V1, J1, V2, J2 = "V_1", "J_1", "V_2", "J_2"
C1 = [(V1, "4/6", [(V2, "3/5", []), (J2, "2/5", [])]),
      (J1, "2/6", [(V2, "4/5", []), (J2, "1/5", [])])]
FIGURES["c1_corrige"], _ = arbre_n(C1, vert=lambda ch: ch[-1] == V2, lignes=[
    (r"après $V_1$ : $3/5$ ; après $J_1$ : $4/5$", "legV"),
    (r"le $2^{\mathrm{e}}$ tirage dépend du $1^{\mathrm{er}}$", "legV")])
POINTS["c1"] = {"PV1V2": (3, 5), "PJ1V2": (4, 5)}

# c2 : QCM de deux questions (tableau des produits)
C2T = [["", r"$J_2$ : $1/4$", r"$F_2$ : $3/4$"],
       [r"$J_1$ : $1/4$", "$1/16$", "$3/16$"],
       [r"$F_1$ : $3/4$", "$3/16$", "$9/16$"]]
_t, _xd, _yb = tableau(C2T, [1.55, 1.55, 1.55], verts={(1, 2), (2, 1)})
FIGURES["c2_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"$J$ : réponse juste ; $F$ : réponse fausse", "legG"),
    (r"exactement une juste : $3/16 + 3/16 = 3/8$", "legV")]))
POINTS["c2"] = {"cases": [(1, 16), (3, 16), (3, 16), (9, 16)]}


# c3 : carré unité, rectangle 0,3 x 0,5
def c3_corrige():
    u = 3.0
    s = f"\\fill[otGreen!25] (0,0) rectangle ({f(0.3 * u)},{f(0.5 * u)});\n"
    s += f"\\draw[{VD},line width=1pt] (0,0) rectangle ({f(0.3 * u)},{f(0.5 * u)});\n"
    s += f"\\draw[otNavy,line width=0.9pt] (0,0) rectangle ({f(u)},{f(u)});\n"
    for v, t in ((0, "$0$"), (0.3, "$0{,}3$"), (1, "$1$")):
        s += f"\\draw[otMuted] ({f(v * u)},0) -- ({f(v * u)},-0.08);\n"
        s += f"\\node[cel,text=otMuted,anchor=north] at ({f(v * u)},-0.1) {{{t}}};\n"
    for v, t in ((0.5, "$0{,}5$"), (1, "$1$")):
        s += f"\\draw[otMuted] (0,{f(v * u)}) -- (-0.08,{f(v * u)});\n"
        s += f"\\node[cel,text=otMuted,anchor=east] at (-0.1,{f(v * u)}) {{{t}}};\n"
    s += f"\\node[leg,text={VD}] at ({f(0.15 * u)},{f(0.25 * u)}) {{$0{{,}}15$}};\n"
    s += f"\\node[legG,anchor=west] at ({f(0.36 * u)},{f(0.25 * u)}) {{$a$ et $b$ vrais}};\n"
    s += notes(-0.4, -0.7, [(r"axe horizontal : nombre tiré pour $a$", "legG"),
                            (r"axe vertical : nombre tiré pour $b$", "legG"),
                            (r"aire $0{,}3 \times 0{,}5 = 0{,}15$", "legV")])
    POINTS["c3"] = {"aire": 0.3 * 0.5}
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


# c4 : archer, 3 tirs, p = 0,4
def tirs(n, p="0{,}4", q="0{,}6"):
    return [] if n == 0 else [("S", p, tirs(n - 1)), ("E", q, tirs(n - 1))]


un = lambda ch: ch.count("S") == 1  # noqa: E731
_pc = lambda ch: 0.4 ** ch.count("S") * 0.6 ** ch.count("E")  # noqa: E731
FIGURES["c4_corrige"], _f4 = arbre_n(tirs(3), dx=1.45, dy=0.5, vert=un,
                                     feuille=lambda ch: f"${fr(_pc(ch))}$", lignes=[
                                         (r"exactement un succès : $3 \times 0{,}144 = 0{,}432$", "legV"),
                                         (r"au moins un : $1 - 0{,}216 = 0{,}784$", "legV")])
POINTS["c4"] = {"feuilles": {"".join(ch): _pc(ch) for ch in _f4}}


# c5 : 4 ampoules, p = 0,1
def c5_corrige():
    p0, p1 = 0.9 ** 4, 4 * 0.1 * 0.9 ** 3
    L = 5.0
    s = barre(0, [(p0, "otNavy!18", "otNavy!70"), (p1, "otGreen!55", VD), (1 - p0 - p1, "otGreen!25", VD)], L=L)
    s += f"\\node[legN,anchor=south,align=center] at ({f(p0 * L / 2)},0.55) {{aucune\\\\$0{{,}}9^4 \\approx 0{{,}}656$}};\n"
    s += f"\\node[legV,anchor=south,align=center] at ({f((p0 + 1) * L / 2)},0.55) {{au moins une\\\\$\\approx 0{{,}}344$}};\n"
    s += f"\\node[cel,text=otMuted,anchor=north] at (0,-0.08) {{$0$}};\n"
    s += f"\\node[cel,text=otMuted,anchor=north] at ({f(L)},-0.08) {{$1$}};\n"
    s += notes(-0.05, -0.55, [(r"au moins une $= 1 - 0{,}9^4 \approx 0{,}344$", "legV"),
                              (r"dont exactement une : $4 \times 0{,}1 \times 0{,}9^3 \approx 0{,}292$", "legV")])
    POINTS["c5"] = {"aucune": p0, "une": p1}
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ====================================================================== épreuve : vélos
E_, NE, R_, NR = "E", r"\overline{E}", "R", r"\overline{R}"
VEL = [(E_, 0.4, 0.15), (NE, 0.6, 0.05)]
EXV = [(nom, fr(p), [(R_, fr(q), []), (NR, fr(1 - q), [])]) for nom, p, q in VEL]
EXV0 = [(nom, r"\ldots", [(R_, r"\ldots", []), (NR, r"\ldots", [])]) for nom, _, _ in VEL]
_chv = {nom: p * q for nom, p, q in VEL}
FIGURES["ex_enonce"], _ = arbre(EXV0)
FIGURES["x1_corrige"], _ = arbre_n(EXV, vert=lambda ch: ch == [E_, R_], lignes=[
    (r"« parmi les vélos électriques » : branche $E \to R$", "legG"),
    (r"$P_E(R) = 0{,}15$", "legV")])
FIGURES["x2_corrige"], _ = arbre_n(EXV, vert=lambda ch: ch == [E_, R_],
                                   feuille=lambda ch: "$0{,}06$" if ch == [E_, R_] else "",
                                   lignes=[(r"$P(E \cap R) = 0{,}4 \times 0{,}15 = 0{,}06$", "legV")])
FIGURES["x3_corrige"], _ = arbre_n(EXV, vert=lambda ch: ch[-1] == R_,
                                   feuille=lambda ch: f"${fr(_chv[ch[0]])}$" if ch[-1] == R_ else "",
                                   lignes=[(r"$P(R) = 0{,}06 + 0{,}03 = 0{,}09$", "legV")])
POINTS["x"] = {"chemins": _chv}


def x4_corrige():
    coul = ([("otGreen!55", VD)] * 6 + [("otNavy!25", "otNavy!60")] * 34
            + [("otOrange!45", "otOrange!80!black")] * 3 + [("white", "otMuted!70")] * 57)
    s, bas = grille(coul)
    s += legende(0, bas - 0.2, [
        ("otGreen!55", VD, r"électrique revenu : $6$", "legV"),
        ("otNavy!25", "otNavy!60", r"électrique non revenu : $34$", "legN"),
        ("otOrange!45", "otOrange!80!black", r"classique revenu : $3$", "legO"),
        ("white", "otMuted!70", r"classique non revenu : $57$", "legG")])
    s += notes(-0.05, bas - 2.1, [(r"sur $100$ vélos : $9$ retours, dont $6$ électriques", "legV"),
                                  (r"$P_R(E) = 6/9 = 2/3$", "legV")])
    POINTS["x4"] = {"retours": 9, "retours_E": 6}
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    k = 50  # 1 cm pour 0,02
    s = f"\\fill[otGreen!55] (0,0) rectangle ({f(0.06 * k)},0.45);\n\\draw[{VD},line width=0.6pt] (0,0) rectangle ({f(0.06 * k)},0.45);\n"
    s += f"\\node[legV,anchor=west] at ({f(0.06 * k + 0.1)},0.225) {{$0{{,}}06$}};\n"
    s += r"\node[legV,anchor=south west] at (-0.05,0.5) {$P(E \cap R)$};" "\n"
    s += f"\\fill[otOrange!45] (0,-1.1) rectangle ({f(0.036 * k)},-0.65);\n\\draw[otOrange!80!black,line width=0.6pt] (0,-1.1) rectangle ({f(0.036 * k)},-0.65);\n"
    s += f"\\node[legO,anchor=west] at ({f(0.036 * k + 0.1)},-0.875) {{$0{{,}}036$}};\n"
    s += r"\node[legO,anchor=south west] at (-0.05,-0.6) {$P(E) \times P(R) = 0{,}4 \times 0{,}09$};" "\n"
    s += notes(-0.05, -1.35, [(r"$0{,}06 \neq 0{,}036$ : pas indépendants", "legV"),
                              (r"aussi : $P_E(R) = 0{,}15 \neq P(R) = 0{,}09$", "legV")])
    POINTS["x5"] = {"inter": 0.4 * 0.15, "produit": 0.4 * 0.09}
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x7_corrige():
    p0 = 0.85 ** 3
    L = 5.0
    s = barre(0, [(p0, "otNavy!18", "otNavy!70"), (1 - p0, "otGreen!55", VD)], L=L)
    s += f"\\node[legN,anchor=south,align=center] at ({f(p0 * L / 2)},0.55) {{aucun retour\\\\$0{{,}}85^3 \\approx 0{{,}}614$}};\n"
    s += f"\\node[legV,anchor=south,align=center] at ({f((p0 + 1) * L / 2)},0.55) {{au moins un\\\\$\\approx 0{{,}}386$}};\n"
    s += f"\\node[cel,text=otMuted,anchor=north] at (0,-0.08) {{$0$}};\n"
    s += f"\\node[cel,text=otMuted,anchor=north] at ({f(L)},-0.08) {{$1$}};\n"
    s += notes(-0.05, -0.55, [(r"au moins un $= 1 - 0{,}85^3 \approx 0{,}386$", "legV")])
    POINTS["x7"] = {"aucun": p0}
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    L = 5.0
    s = r"\node[legG,anchor=south west] at (-0.05,0.5) {parmi tous les vélos vendus};" "\n"
    s += barre(0, [(0.4, "otNavy!45", "otNavy!80"), (0.6, "white", "otMuted!70")], L=L)
    s += f"\\node[legN,anchor=north] at ({f(0.2 * L)},-0.06) {{$E$ : $40\\,\\%$}};\n"
    s += f"\\node[legG,anchor=north] at ({f(0.7 * L)},-0.06) {{$\\overline{{E}}$ : $60\\,\\%$}};\n"
    s += r"\node[legV,anchor=south west] at (-0.05,-1.08) {parmi les vélos revenus à l'atelier};" "\n"
    s += barre(-1.58, [(2 / 3, "otGreen!55", VD), (1 / 3, "otOrange!45", "otOrange!80!black")], L=L)
    s += f"\\node[legV,anchor=north] at ({f(L / 3)},-1.64) {{$E$ : $2/3$}};\n"
    s += f"\\node[legO,anchor=north] at ({f(5 * L / 6)},-1.64) {{$\\overline{{E}}$ : $1/3$}};\n"
    s += notes(-0.05, -2.2, [(r"$P_R(E) \approx 0{,}667 > P(E) = 0{,}4$", "legV"),
                             (r"$P(\overline{E} \cap R) = 0{,}6 \times 0{,}05 = 0{,}03$", "legV")])
    POINTS["x8"] = {"PRE": 0.06 / 0.09}
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()

for _nom in ("a3_enonce", "ex_enonce"):
    assert "otGreen" not in FIGURES[_nom] and "legV" not in FIGURES[_nom], _nom
