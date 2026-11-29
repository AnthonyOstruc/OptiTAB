# -*- coding: utf-8 -*-
"""Figures de la notion « Dénombrement » (MPSI / MP2I).

Style des livres OptiTAB : ensembles et objets en bleu marine, éléments de réponse
en vert (otGreenDark), pièges et éléments écartés en orange.
Toutes les valeurs dessinées sont calculées ici en Python (verif_473.py les relit).
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
"""
from itertools import combinations
from math import comb, factorial

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!14}
\colorlet{otGreenSoft}{otGreen!30}
\colorlet{otOrangeSoft}{otOrange!28}
\tikzset{
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2.2mm]},shorten <=3pt,shorten >=3pt},
  flN/.style={otNavy,line width=0.75pt,-{Stealth[length=2.2mm]},shorten <=3pt,shorten >=3pt},
  flv/.style={otGreenDark,line width=1pt,-{Stealth[length=2.4mm]},shorten <=3pt,shorten >=3pt},
  flo/.style={otOrange!85!black,line width=1pt,-{Stealth[length=2.4mm]},shorten <=3pt,shorten >=3pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  titre/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otInk},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark},
  boiteO/.style={draw=otOrange!85!black,line width=0.9pt,rounded corners=2pt,fill=otOrangeSoft,inner sep=3pt,minimum height=6mm,text=otInk},
  sommet/.style={circle,draw=otNavy,line width=0.8pt,fill=white,minimum size=7mm,inner sep=0pt},
  sommetV/.style={circle,draw=otGreenDark,line width=1pt,fill=otGreenSoft,minimum size=7mm,inner sep=0pt,text=otGreenDark},
  sommetO/.style={circle,draw=otOrange!85!black,line width=1pt,fill=otOrangeSoft,minimum size=7mm,inner sep=0pt},
  pt/.style={geoPoint,minimum size=4pt},
  ptV/.style={geoPoint,fill=otGreenDark,minimum size=4.6pt},
  ptO/.style={geoPoint,draw=otOrange!85!black,fill=white,line width=0.8pt,minimum size=4.6pt},
  grille/.style={otRule,line width=0.5pt},
}
"""

V = "otGreenDark"
O = "otOrange!85!black"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


def ens_txt(elts):
    """Écriture d'une partie : {a, b} ou ∅."""
    if not elts:
        return r"\varnothing"
    return r"\{" + ", ".join(str(e) for e in elts) + r"\}"


FIGURES = {}

# =====================================================================
# COURS
# =====================================================================

# --- 1. Diagramme de Venn : |A ∪ B| = |A| + |B| − |A ∩ B|
CA, CB, RV = (-0.55, 0.0), (0.55, 0.0), 1.15


def _venn(remplir, etiquettes, note, noms=("A", "B"), E="E", nomA_extra="", nomB_extra=""):
    l = []
    clipA = rf"\clip ({CA[0]},{CA[1]}) circle ({RV});"
    if remplir:
        l.append(rf"\fill[otNavySoft] ({CA[0]},{CA[1]}) circle ({RV});")
        l.append(rf"\fill[otNavySoft] ({CB[0]},{CB[1]}) circle ({RV});")
        l.append(rf"\begin{{scope}}{clipA}\fill[otGreenSoft] ({CB[0]},{CB[1]}) circle ({RV});\end{{scope}}")
    l.append(r"\draw[otMuted,line width=0.6pt,rounded corners=2.5mm] (-2.35,-1.55) rectangle (2.35,1.55);")
    l.append(rf"\draw[otNavy,line width=0.8pt] ({CA[0]},{CA[1]}) circle ({RV});")
    l.append(rf"\draw[otNavy,line width=0.8pt] ({CB[0]},{CB[1]}) circle ({RV});")
    l.append(rf"\node[text=otNavy] at (-1.62,1.12) {{${noms[0]}$}};")
    l.append(rf"\node[text=otNavy] at (1.62,1.12) {{${noms[1]}$}};")
    l.append(rf"\node[text=otMuted] at (-2.05,-1.27) {{${E}$}};")
    for (x, y, txt, coul) in etiquettes:
        l.append(rf"\node[text={coul}] at ({x},{y}) {{{txt}}};")
    if note:
        l.append(rf"\node[noteF,anchor=north] at (0,-1.68) {{{note}}};")
    return tikz("\n".join(l))


FIGURES["c_venn"] = _venn(
    True,
    [(-1.13, 0, r"$A \setminus B$", "otNavy"), (1.13, 0, r"$B \setminus A$", "otNavy"),
     (0, 0, r"$A \cap B$", V)],
    r"dans $|A| + |B|$, la zone verte $A \cap B$\\est comptée deux fois :\\on la retire une fois")


# --- 2. Arbre de choix : 2 entrées puis 3 plats
def _menus():
    l = []
    l.append(r"\node[pt] (r) at (0,0) {};")
    ys = [1.5, -1.5]
    feuilles = []
    for i, y in enumerate(ys, start=1):
        l.append(rf"\node[boite] (e{i}) at (1.45,{y}) {{$E_{i}$}};")
        l.append(rf"\draw[otNavy,line width=0.75pt] (r) -- (e{i}.west);")
        for j, dy in enumerate((0.62, 0, -0.62), start=1):
            yy = y + dy
            l.append(rf"\node[boite] (p{i}{j}) at (3.05,{yy:.2f}) {{$P_{j}$}};")
            l.append(rf"\draw[otNavy,line width=0.75pt] (e{i}.east) -- (p{i}{j}.west);")
            l.append(rf"\node[anchor=west,text={V}] at (3.5,{yy:.2f}) {{$(E_{i}, P_{j})$}};")
            feuilles.append((i, j))
    l.append(r"\node[titre] at (1.45,2.85) {entrée};")
    l.append(r"\node[titre] at (3.05,2.85) {plat};")
    l.append(rf"\node[titre,text={V}] at (4.3,2.85) {{menu}};")
    l.append(r"\node[noteF,anchor=north] at (2.2,-2.45) {$2$ entrées, puis $3$ plats\\pour chacune : $2 \times 3 = 6$ menus\\(une feuille par menu)};")
    return tikz("\n".join(l)), feuilles


FIGURES["c_menus"], MENUS = _menus()


# --- 3. Même cardinal : injective ⇒ surjective ; tiroirs
def _colonne(x, n, pas=0.5, styles=None):
    ys = [pas * (n - 1) / 2 - k * pas for k in range(n)]
    return [(x, y) for y in ys]


def _meme_cardinal():
    l = []
    # panneau 1 : |E| = |F| = 4, f injective → tout F est atteint
    E1 = _colonne(0.0, 4)
    F1 = _colonne(1.7, 4)
    l.append(r"\draw[otNavy,line width=0.8pt] (0,0) ellipse (0.36 and 1.2);")
    l.append(r"\draw[otNavy,line width=0.8pt] (1.7,0) ellipse (0.36 and 1.2);")
    l.append(r"\node[text=otNavy,anchor=south] at (0,1.25) {$E$};")
    l.append(r"\node[text=otNavy,anchor=south] at (1.7,1.25) {$F$};")
    image1 = [2, 0, 3, 1]
    for k, (x, y) in enumerate(E1):
        l.append(rf"\node[pt] at ({x},{y}) {{}};")
    for k, (x, y) in enumerate(F1):
        l.append(rf"\node[ptV] at ({x},{y}) {{}};")
    for k, (x, y) in enumerate(E1):
        x2, y2 = F1[image1[k]]
        l.append(rf"\draw[flv] ({x},{y}) -- ({x2},{y2});")
    l.append(r"\node[noteF,anchor=north] at (0.85,-1.42) {$|E| = |F| = 4$ :\\$f$ injective, donc\\$4$ images distinctes :\\tout $F$ est atteint};")
    # panneau 2 : |E| = 5 > |F| = 4 → deux éléments ont la même image
    dx = 3.35
    E2 = _colonne(dx, 5, pas=0.42)
    F2 = _colonne(dx + 1.7, 4)
    l.append(rf"\draw[otNavy,line width=0.8pt] ({dx},0) ellipse (0.36 and 1.2);")
    l.append(rf"\draw[otNavy,line width=0.8pt] ({dx + 1.7},0) ellipse (0.36 and 1.2);")
    l.append(rf"\node[text=otNavy,anchor=south] at ({dx},1.25) {{$E$}};")
    l.append(rf"\node[text=otNavy,anchor=south] at ({dx + 1.7},1.25) {{$F$}};")
    image2 = [0, 1, 1, 3, 2]
    for k, (x, y) in enumerate(E2):
        st = "ptO" if image2[k] == 1 else "pt"
        l.append(rf"\node[{st}] at ({x},{y:.3f}) {{}};")
    for k, (x, y) in enumerate(F2):
        st = "ptO" if k == 1 else "pt"
        l.append(rf"\node[{st}] at ({x},{y}) {{}};")
    for k, (x, y) in enumerate(E2):
        x2, y2 = F2[image2[k]]
        st = "flo" if image2[k] == 1 else "fl"
        l.append(rf"\draw[{st}] ({x},{y:.3f}) -- ({x2},{y2});")
    l.append(rf"\node[noteF,anchor=north] at ({dx + 0.85},-1.42) {{$|E| = 5 > |F| = 4$ :\\principe des tiroirs,\\deux éléments ont\\la même image}};")
    return tikz("\n".join(l))


FIGURES["c_meme_cardinal"] = _meme_cardinal()


# --- 4. Arbre des parties de {a, b, c}
def _parties_arbre():
    elts = ["a", "b", "c"]
    l = []
    xs = [0.0, 1.35, 2.7, 4.05]
    feuilles = []
    # feuilles : 8, de haut en bas ; branche du haut = je garde
    ys_f = [1.75 - 0.5 * k for k in range(8)]
    niveaux = {3: ys_f}
    for niv in (2, 1, 0):
        enf = niveaux[niv + 1]
        niveaux[niv] = [(enf[2 * i] + enf[2 * i + 1]) / 2 for i in range(len(enf) // 2)]
    for niv in range(3):
        for i, y in enumerate(niveaux[niv]):
            for c in (0, 1):
                y2 = niveaux[niv + 1][2 * i + c]
                coul = "otNavy" if c == 0 else "otMuted"
                l.append(rf"\draw[{coul},line width={0.9 if c == 0 else 0.7}pt] ({xs[niv]},{y:.3f}) -- ({xs[niv + 1]},{y2:.3f});")
    for niv in range(4):
        for y in niveaux[niv]:
            st = "ptV" if niv == 3 else "pt"
            l.append(rf"\node[{st}] at ({xs[niv]},{y:.3f}) {{}};")
    # parties obtenues
    for k in range(8):
        bits = [(k >> (2 - j)) & 1 for j in range(3)]  # 0 = garder (haut)
        partie = [elts[j] for j in range(3) if bits[j] == 0]
        feuilles.append(tuple(partie))
        l.append(rf"\node[anchor=west,text={V}] at (4.2,{ys_f[k]:.3f}) {{${ens_txt(partie)}$}};")
    for j, e in enumerate(elts):
        l.append(rf"\node[titre] at ({(xs[j] + xs[j + 1]) / 2:.3f},2.3) {{${e}$ ?}};")
    l.append(r"\node[noteF,anchor=north] at (2.45,-2.15) {trait bleu (vers le haut) :\\je garde l’élément ;\\trait gris (vers le bas) : je l’écarte};")
    return tikz("\n".join(l)), feuilles


FIGURES["c_parties"], PARTIES_ABC = _parties_arbre()


# --- 5. Listes de 2 éléments distincts regroupées par partie
def _listes_parties():
    elts = "abcd"
    paires = list(combinations(elts, 2))
    l = []
    w = 1.07
    for k, (x, y) in enumerate(paires):
        cx = k * w
        l.append(rf"\draw[otRule,line width=0.6pt,rounded corners=2pt,fill=otSky] ({cx - 0.48:.2f},-0.55) rectangle ({cx + 0.48:.2f},0.95);")
        l.append(rf"\node[text=otNavy] at ({cx:.2f},0.55) {{$({x}, {y})$}};")
        l.append(rf"\node[text=otNavy] at ({cx:.2f},-0.15) {{$({y}, {x})$}};")
        l.append(rf"\node[text={V},anchor=north] at ({cx:.2f},-0.68) {{$\{{{x}, {y}\}}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({2.5 * w:.2f},-1.25) {{dans chaque case, les $2! = 2$ listes\\formées des mêmes éléments ;\\en vert, la partie correspondante :\\$12$ listes $= 2 \times 6$ parties}};")
    return tikz("\n".join(l)), paires


FIGURES["c_listes_parties"], PAIRES_ABCD = _listes_parties()


# --- 6. Pascal combinatoire : parties à 3 éléments de {a, b, c, d, e}
def _pascal_comb():
    E = "abcde"
    parts = list(combinations(E, 3))
    avec = [p for p in parts if "a" in p]
    sans = [p for p in parts if "a" not in p]
    l = []
    # boîte gauche : contiennent a (6 parties, 2 colonnes x 3 lignes)
    l.append(r"\draw[otGreenDark,line width=0.8pt,rounded corners=3pt,fill=otGreenSoft!45] (-0.1,-0.25) rectangle (2.75,2.15);")
    l.append(r"\draw[otNavy,line width=0.8pt,rounded corners=3pt,fill=otNavySoft!60] (3.0,-0.25) rectangle (5.85,2.15);")
    for k, p in enumerate(avec):
        x = 0.68 + 1.3 * (k % 2)
        y = 1.75 - 0.62 * (k // 2)
        l.append(rf"\node[text=otInk] at ({x:.2f},{y:.2f}) {{${ens_txt(p)}$}};")
    for k, p in enumerate(sans):
        x = 3.78 + 1.3 * (k % 2)
        y = 1.44 - 0.62 * (k // 2)
        l.append(rf"\node[text=otInk] at ({x:.2f},{y:.2f}) {{${ens_txt(p)}$}};")
    l.append(r"\node[titre,text=otGreenDark] at (1.32,2.5) {contiennent $a$};")
    l.append(r"\node[titre] at (4.42,2.5) {ne contiennent pas $a$};")
    l.append(r"\node[text=otGreenDark,anchor=north] at (1.32,-0.35) {$\binom{4}{2} = 6$};")
    l.append(r"\node[text=otNavy,anchor=north] at (4.42,-0.35) {$\binom{4}{3} = 4$};")
    l.append(r"\node[noteF,anchor=north] at (2.87,-1.1) {les $\binom{5}{3} = 10$ parties à $3$ éléments\\de $\{a, b, c, d, e\}$ : $\binom{5}{3} = \binom{4}{2} + \binom{4}{3}$};")
    return tikz("\n".join(l)), avec, sans


FIGURES["c_pascal_comb"], PASCAL_AVEC, PASCAL_SANS = _pascal_comb()


# --- 7. Développement de (a + b)^3 : les 8 mots regroupés
def _binome():
    from itertools import product
    mots = ["".join(m) for m in product("ab", repeat=3)]
    groupes = {k: [m for m in mots if m.count("a") == k] for k in range(3, -1, -1)}
    entetes = {3: "a^3", 2: "a^2 b", 1: "a b^2", 0: "b^3"}
    l = []
    w = 1.3
    for i, k in enumerate((3, 2, 1, 0)):
        cx = i * w
        n = len(groupes[k])
        haut = 0.5 * 3
        l.append(rf"\draw[otRule,line width=0.6pt,rounded corners=2pt,fill=otSky] ({cx - 0.52:.2f},-0.25) rectangle ({cx + 0.52:.2f},{haut:.2f});")
        l.append(rf"\node[titre] at ({cx:.2f},{haut + 0.35:.2f}) {{${entetes[k]}$}};")
        y0 = (haut - 0.25) / 2 + 0.5 * (n - 1) / 2
        for j, m in enumerate(groupes[k]):
            l.append(rf"\node[text=otInk] at ({cx:.2f},{y0 - 0.5 * j:.2f}) {{${m}$}};")
        l.append(rf"\node[text={V},anchor=north] at ({cx:.2f},-0.35) {{$\binom{{3}}{{{k}}} = {n}$}};")
    l.append(r"\node[noteF,anchor=north] at (1.95,-1.05) {chaque mot note le choix ($a$ ou $b$)\\fait dans les facteurs $1$, $2$, $3$ :\\$(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$};")
    return tikz("\n".join(l)), groupes


FIGURES["c_binome"], BINOME_GROUPES = _binome()


# --- 8. Arbre de décision : quel modèle ?
FIGURES["c_decision"] = tikz(r"""
\node[boite,align=center,text width=3.7cm,anchor=north] (q1) at (2.6,0) {L’ordre compte-t-il ?};
\node[boite,align=center,text width=2.3cm,anchor=north] (q2) at (1.45,-1.45) {Répétitions\\possibles ?};
\node[boiteV,align=center,text width=2.15cm,anchor=north] (f3) at (4.3,-1.45) {parties : $\dbinom{n}{p}$\\{\color{otMuted}\otRegular\fontsize{8}{10}\selectfont tirage simultané}};
\node[boiteV,align=center,text width=1.55cm,anchor=north] (f1) at (0.4,-3.25) {$p$-listes\\$n^p$\\{\color{otMuted}\otRegular\fontsize{8}{10}\selectfont avec\\remise}};
\node[boiteV,align=center,text width=2.05cm,anchor=north] (f2) at (2.65,-3.25) {éléments\\distincts\\$\dfrac{n!}{(n - p)!}$\\{\color{otMuted}\otRegular\fontsize{8}{10}\selectfont sans remise}};
\draw[otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}] (1.45,0 |- q1.south) -- (q2.north);
\draw[otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}] (4.3,0 |- q1.south) -- (f3.north);
\draw[otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}] (0.4,0 |- q2.south) -- (f1.north);
\draw[otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}] (2.65,0 |- q2.south) -- (f2.north);
\node[titre,anchor=west] at (1.55,-1.0) {oui};
\node[titre,anchor=east] at (4.2,-1.0) {non};
\node[titre,anchor=west] at (0.5,-2.82) {oui};
\node[titre,anchor=east] at (2.55,-2.82) {non};
""")


# --- 9. Diagonales d'un hexagone
def _diagonales():
    import math
    n = 6
    R = 1.55
    pts = [(R * math.cos(math.pi / 2 + 2 * math.pi * k / n), R * math.sin(math.pi / 2 + 2 * math.pi * k / n)) for k in range(n)]
    l = []
    diag = [(i, j) for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1)]
    for (i, j) in diag:
        if i == 0:
            continue
        (x1, y1), (x2, y2) = pts[i], pts[j]
        l.append(rf"\draw[otMuted!70,line width=0.6pt] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
    for (i, j) in diag:
        if i != 0:
            continue
        (x1, y1), (x2, y2) = pts[i], pts[j]
        l.append(rf"\draw[otGreenDark,line width=1.3pt] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
    cyc = " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + " -- cycle"
    l.append(rf"\draw[otNavy,line width=1pt] {cyc};")
    for k, (x, y) in enumerate(pts):
        st = "ptV" if k == 0 else "pt"
        l.append(rf"\node[{st}] at ({x:.3f},{y:.3f}) {{}};")
    l.append(r"\node[noteF,anchor=north] at (0,-1.75) {en vert : les $6 - 3 = 3$ diagonales\\issues d’un sommet ; $6 \times 3 = 18$\\compte chaque diagonale deux fois :\\l’hexagone a $18 / 2 = 9$ diagonales};")
    return tikz("\n".join(l)), len(diag)


FIGURES["c_diagonales"], NB_DIAG_HEXA = _diagonales()


# --- 10. Triangle de Pascal et crosse de hockey
def _pascal_tri(n_max, cases_navy=(), case_verte=None, vides=(), note=None, dx=0.7, dy=0.62):
    l = []
    for n in range(n_max + 1):
        y = -n * dy
        l.append(rf"\node[noteF,anchor=east] at ({-n_max / 2 * dx - 0.45:.3f},{y:.3f}) {{$n = {n}$}};")
        for k in range(n + 1):
            x = (k - n / 2) * dx
            v = comb(n, k)
            if (n, k) == case_verte:
                l.append(rf"\node[boiteV,minimum height=5mm,inner sep=2pt] at ({x:.3f},{y:.3f}) {{${v}$}};")
            elif (n, k) in cases_navy:
                l.append(rf"\node[draw=otNavy,line width=0.8pt,rounded corners=2pt,fill=otNavySoft,text=otNavy,inner sep=2pt,minimum height=5mm] at ({x:.3f},{y:.3f}) {{${v}$}};")
            else:
                l.append(rf"\node[text=otInk] at ({x:.3f},{y:.3f}) {{${v}$}};")
    if note:
        l.append(rf"\node[noteF,anchor=north] at (0,{-n_max * dy - 0.4:.3f}) {{{note}}};")
    return tikz("\n".join(l))


CROSSE = {"p": 2, "n": 5}
FIGURES["c_crosse"] = _pascal_tri(
    6, cases_navy=[(k, 2) for k in range(2, 6)], case_verte=(6, 3),
    note=r"$1 + 3 + 6 + 10 = 20$ : la somme\\des cases bleues (une diagonale)\\est la case verte, $\binom{6}{3}$")

# =====================================================================
# EXERCICE 1 : multiples de 6 et de 10 dans {1, …, 1000}
# =====================================================================
N1 = 1000
A1 = {x for x in range(1, N1 + 1) if x % 6 == 0}
B1 = {x for x in range(1, N1 + 1) if x % 10 == 0}
ZONES1 = {"A-B": len(A1 - B1), "AB": len(A1 & B1), "B-A": len(B1 - A1), "hors": N1 - len(A1 | B1)}

FIGURES["n1_venn"] = _venn(
    False, [], r"$A$ : multiples de $6$ ; $B$ : multiples de $10$ ;\\$E = \{1, 2, \dots, 1000\}$")
FIGURES["n1_venn_corrige"] = _venn(
    True,
    [(-1.13, 0, rf"${ZONES1['A-B']}$", V), (0, 0, rf"${ZONES1['AB']}$", V), (1.13, 0, rf"${ZONES1['B-A']}$", V),
     (1.62, -1.15, rf"${ZONES1['hors']}$", V)],
    rf"${ZONES1['A-B']} + {ZONES1['AB']} + {ZONES1['B-A']} + {ZONES1['hors']} = {sum(ZONES1.values())}$ ;\\$A \cap B$ : multiples de $30$")


def _couples():
    a, b = len(A1), len(B1)
    l = []
    L = 4.2
    wa, hb = 1.25, 1.0
    l.append(rf"\fill[otGreen!20] (0,0) rectangle ({wa},{L});")
    l.append(rf"\fill[otGreen!20] (0,0) rectangle ({L},{hb});")
    l.append(rf"\fill[otGreen!40] (0,0) rectangle ({wa},{hb});")
    l.append(rf"\draw[otNavy,line width=0.8pt] (0,0) rectangle ({L},{L});")
    l.append(rf"\draw[otGreenDark,line width=0.6pt] ({wa},0) -- ({wa},{L});")
    l.append(rf"\draw[otGreenDark,line width=0.6pt] (0,{hb}) -- ({L},{hb});")
    l.append(rf"\node[text=otInk,align=center] at ({(wa + L) / 2:.3f},{(hb + L) / 2:.3f}) {{$x \notin A$ et $y \notin B$ :\\${N1 - a} \times {N1 - b}$}};")
    l.append(rf"\node[text=otGreenDark] at ({wa / 2:.3f},{(hb + L) / 2:.3f}) {{$x \in A$}};")
    l.append(rf"\node[text=otGreenDark] at ({(wa + L) / 2:.3f},{hb / 2:.3f}) {{$y \in B$}};")
    l.append(rf"\node[text=otGreenDark,font=\small] at ({wa / 2:.3f},{hb / 2:.3f}) {{$A \times B$}};")
    l.append(rf"\node[noteF,anchor=north] at ({wa / 2:.3f},-0.08) {{${a}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({(wa + L) / 2:.3f},-0.08) {{${N1 - a}$}};")
    l.append(rf"\node[noteF,anchor=east] at (-0.08,{hb / 2:.3f}) {{${b}$}};")
    l.append(rf"\node[noteF,anchor=east] at (-0.08,{(hb + L) / 2:.3f}) {{${N1 - b}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({L / 2:.3f},-0.55) {{le carré $E^2$, en rangeant d’abord\\les éléments de $A$ et de $B$ ;\\en vert, les couples tels que\\« $x \in A$ ou $y \in B$ »}};")
    return tikz("\n".join(l))


FIGURES["n1_couples_corrige"] = _couples()


# =====================================================================
# EXERCICE 2 : k ↦ reste de ak modulo 8
# =====================================================================
def phi(a, n=8):
    return [a * k % n for k in range(n)]


def _phi_panel(dx, a, titre):
    n = 8
    pas = 0.4
    ys = [pas * (n - 1) / 2 - k * pas for k in range(n)]
    image = phi(a)
    atteints = set(image)
    bij = len(atteints) == n
    l = []
    xg, xd = dx, dx + 1.55
    for k in range(n):
        l.append(rf"\node[pt] at ({xg},{ys[k]:.2f}) {{}};")
        l.append(rf"\node[anchor=east,text=otInk,font=\small] at ({xg - 0.1},{ys[k]:.2f}) {{${k}$}};")
        st = "ptV" if k in atteints and bij else ("pt" if k in atteints else "ptO")
        l.append(rf"\node[{st}] at ({xd},{ys[k]:.2f}) {{}};")
        coul = V if (bij or k in atteints) else O
        l.append(rf"\node[anchor=west,text={coul},font=\small] at ({xd + 0.1},{ys[k]:.2f}) {{${k}$}};")
    for k in range(n):
        st = "flv" if bij else "fl"
        l.append(rf"\draw[{st},shorten <=2.5pt,shorten >=2.5pt] ({xg},{ys[k]:.2f}) -- ({xd},{ys[image[k]]:.2f});")
    l.append(rf"\node[titre,anchor=south] at ({(xg + xd) / 2:.2f},{ys[0] + 0.3:.2f}) {{$\varphi_{a}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({(xg + xd) / 2:.2f},{ys[-1] - 0.3:.2f}) {{{titre}}};")
    return "\n".join(l)


FIGURES["n2_phi_corrige"] = tikz(_phi_panel(0, 3, r"bijective :\\chaque reste est\\atteint une fois") + "\n" +
                                 _phi_panel(3.1, 6, r"image $\{0, 2, 4, 6\}$,\\$2$ antécédents chacun ;\\en orange : non atteints"))


# =====================================================================
# EXERCICE 3 : l'équerre des couples de plus grand numéro 7
# =====================================================================
def _equerre(k=7, n=10):
    c = 0.4
    l = []
    nb = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            m = max(i, j)
            x0, y0 = (i - 1) * c, (j - 1) * c
            if m == k:
                nb += 1
                l.append(rf"\fill[otGreen!55] ({x0:.2f},{y0:.2f}) rectangle ({x0 + c:.2f},{y0 + c:.2f});")
            elif m < k:
                l.append(rf"\fill[otNavySoft] ({x0:.2f},{y0:.2f}) rectangle ({x0 + c:.2f},{y0 + c:.2f});")
    l.append(rf"\draw[otRule,line width=0.4pt] (0,0) grid[step={c}] ({n * c},{n * c});")
    l.append(rf"\draw[otNavy,line width=0.8pt] (0,0) rectangle ({n * c},{n * c});")
    for v in (1, k - 1, k, n):
        l.append(rf"\node[noteF,anchor=north] at ({(v - 0.5) * c:.2f},-0.04) {{${v}$}};")
        l.append(rf"\node[noteF,anchor=east] at (-0.04,{(v - 0.5) * c:.2f}) {{${v}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({n * c / 2:.2f},-0.42) {{premier numéro}};")
    l.append(rf"\node[noteF,anchor=south,rotate=90] at (-0.42,{n * c / 2:.2f}) {{deuxième numéro}};")
    l.append(rf"\node[noteF,anchor=north] at ({n * c / 2:.2f},-0.85) {{en bleu : les ${(k - 1) ** 2}$ couples de numéros $\le {k - 1}$ ;\\en vert : les ${k}^2 - {k - 1}^2 = {nb}$ couples\\de plus grand numéro ${k}$}};")
    return tikz("\n".join(l)), nb


FIGURES["n3_equerre_corrige"], EQUERRE_NB = _equerre()


# =====================================================================
# EXERCICE 4 : anagrammes de ENSEMBLE
# =====================================================================
MOT4 = "ENSEMBLE"


def _places():
    l = []
    w = 0.62
    for k, ch in enumerate(MOT4):
        x = k * w
        if ch == "E":
            l.append(rf"\node[boiteV,minimum width=5mm] at ({x:.2f},0) {{$\mathrm{{E}}$}};")
        else:
            l.append(rf"\node[boite,minimum width=5mm] at ({x:.2f},0) {{$\mathrm{{{ch}}}$}};")
        l.append(rf"\node[noteF] at ({x:.2f},0.6) {{${k + 1}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({3.5 * w:.2f},-0.5) {{étape 1 : les places des E (ici $1$, $4$, $8$),\\$\binom{{8}}{{3}} = 56$ choix ; étape 2 : N, S, M, B, L\\dans les $5$ places libres, $5! = 120$ choix}};")
    return tikz("\n".join(l))


FIGURES["n4_places_corrige"] = _places()


def _intervalles():
    l = []
    cons = ["N", "S", "M", "B", "L"]
    choisis = {0, 2, 5}
    x = 0.0
    k = 0
    for i in range(6):
        if i in choisis:
            l.append(rf"\node[boiteV,minimum width=4.5mm,inner sep=2pt] at ({x:.2f},0) {{$\mathrm{{E}}$}};")
        else:
            l.append(rf"\node[draw=otMuted,dash pattern=on 2pt off 1.5pt,line width=0.6pt,rounded corners=2pt,minimum width=4.5mm,minimum height=6mm] at ({x:.2f},0) {{}};")
        l.append(rf"\node[noteF] at ({x:.2f},0.62) {{${i + 1}$}};")
        x += 0.55
        if i < 5:
            l.append(rf"\node[boite,minimum width=5mm] at ({x:.2f},0) {{$\mathrm{{{cons[i]}}}$}};")
            x += 0.6
    l.append(rf"\node[noteF,anchor=north] at ({(x - 0.55) / 2:.2f},-0.5) {{les consonnes délimitent $6$ intervalles ;\\on en choisit $3$ pour les E : $\binom{{6}}{{3}} = 20$\\(ici, le mot ENSEMBLE lui-même)}};")
    return tikz("\n".join(l))


FIGURES["n4_intervalles_corrige"] = _intervalles()


# =====================================================================
# EXERCICE 5 : chemins dans une grille
# =====================================================================
P5, Q5 = 6, 4
A5 = (2, 2)
RUE5 = ((3, 2), (4, 2))
CHEMIN5 = "DHDHHDDDHD"  # passe par A, évite la rue barrée
SX, SY = 0.82, 0.78


def chemin_points(mot):
    x, y = 0, 0
    pts = [(0, 0)]
    for c in mot:
        if c == "D":
            x += 1
        else:
            y += 1
        pts.append((x, y))
    return pts


def _grille(chemin=False, nombres=False):
    l = []
    l.append(rf"\draw[grille] (0,0) grid[xstep={SX},ystep={SY}] ({P5 * SX:.2f},{Q5 * SY:.2f});")
    (x1, y1), (x2, y2) = RUE5
    if not nombres:
        l.append(rf"\draw[{O},line width=2.6pt,line cap=butt] ({x1 * SX:.2f},{y1 * SY:.2f}) -- ({x2 * SX:.2f},{y2 * SY:.2f});")
    if chemin:
        pts = chemin_points(CHEMIN5)
        c = " -- ".join(f"({x * SX:.2f},{y * SY:.2f})" for x, y in pts)
        l.append(rf"\draw[otGreenDark,line width=1.8pt] {c};")
    if nombres:
        for x in range(P5 + 1):
            for y in range(Q5 + 1):
                v = comb(x + y, x)
                coul = V if (x, y) != (P5, Q5) else V
                fond = "fill=white" if (x, y) != (P5, Q5) else "fill=otGreenSoft,draw=otGreenDark,line width=0.7pt,rounded corners=2pt"
                l.append(rf"\node[{fond},text={coul},inner sep=1.2pt] at ({x * SX:.2f},{y * SY:.2f}) {{${v}$}};")
        l.append(rf"\node[anchor=north east,text=otNavy] at (-0.05,-0.05) {{$O$}};")
        l.append(rf"\node[noteF,anchor=north] at ({P5 * SX / 2:.2f},-0.45) {{chaque nombre est la somme\\du nombre de gauche et du nombre\\du dessous (formule de Pascal)}};")
        return tikz("\n".join(l))
    for (x, y), nom, ancre in (((0, 0), "O", "north east"), (A5, "A", None), ((P5, Q5), "B", "south west")):
        st = "ptV" if (chemin and nom == "A") else "pt"
        l.append(rf"\node[{st},minimum size=5pt] at ({x * SX:.2f},{y * SY:.2f}) {{}};")
        if ancre:
            dx = -0.06 if nom == "O" else 0.06
            dy = -0.06 if nom == "O" else 0.06
            l.append(rf"\node[anchor={ancre},text=otNavy] at ({x * SX + dx:.2f},{y * SY + dy:.2f}) {{${nom}$}};")
        else:
            l.append(rf"\node[text=otNavy] at ({(x - 0.5) * SX:.2f},{(y + 0.5) * SY:.2f}) {{${nom}$}};")
    if chemin:
        lettres = r"\;".join(rf"\mathrm{{{c}}}" for c in CHEMIN5)
        l.append(rf"\node[noteF,anchor=north] at ({P5 * SX / 2:.2f},-0.45) {{un chemin par $A$ qui évite la rue barrée :\\${lettres}$ ($6$ pas D, $4$ pas H)}};")
    else:
        l.append(rf"\node[noteF,anchor=north] at ({P5 * SX / 2:.2f},-0.45) {{$O = (0, 0)$, $A = (2, 2)$, $B = (6, 4)$ ;\\en orange : la rue barrée,\\de $(3, 2)$ à $(4, 2)$}};")
    return tikz("\n".join(l))


FIGURES["n5_grille"] = _grille()
FIGURES["n5_chemin_corrige"] = _grille(chemin=True)
FIGURES["n5_pascal_corrige"] = _grille(nombres=True)


def chemins_rue_barree():
    """Nombre de chemins de O à B évitant la rue barrée, par remplissage de la grille."""
    N = {}
    for x in range(P5 + 1):
        for y in range(Q5 + 1):
            if x == 0 and y == 0:
                N[x, y] = 1
                continue
            s = 0
            if x > 0 and ((x - 1, y), (x, y)) != RUE5:
                s += N[x - 1, y]
            if y > 0:
                s += N[x, y - 1]
            N[x, y] = s
    return N[P5, Q5]


# =====================================================================
# EXERCICE 6 : le jeu de 32 cartes
# =====================================================================
VALEURS6 = ["7", "8", "9", "10", r"\mathrm{V}", r"\mathrm{D}", r"\mathrm{R}", r"\mathrm{As}"]
COULEURS6 = [r"\spadesuit", r"\varheartsuit", r"\vardiamondsuit", r"\clubsuit"]


def _jeu(corrige):
    l = []
    w, h = 0.62, 0.5
    for j, v in enumerate(VALEURS6):
        l.append(rf"\node[font=\small,text=otInk] at ({(j + 0.5) * w:.2f},{4 * h + 0.25:.2f}) {{${v}$}};")
    cats = {"AsC": 0, "As": 0, "C": 0, "autre": 0}
    for i, c in enumerate(COULEURS6):
        y = (3 - i) * h
        coul = "otRed" if i in (1, 2) else "otInk"
        l.append(rf"\node[text={coul}] at (-0.3,{y + h / 2:.2f}) {{${c}$}};")
        for j in range(8):
            x = j * w
            est_as, est_coeur = j == 7, i == 1
            if est_as and est_coeur:
                cat = "AsC"
                fond = "otGreen!70" if corrige else "white"
            elif est_as:
                cat = "As"
                fond = "otOrangeSoft" if corrige else "white"
            elif est_coeur:
                cat = "C"
                fond = "otNavy!22" if corrige else "white"
            else:
                cat = "autre"
                fond = "white"
            cats[cat] += 1
            l.append(rf"\filldraw[fill={fond},draw=otMuted!70,line width=0.5pt,rounded corners=1pt] ({x + 0.04:.2f},{y + 0.04:.2f}) rectangle ({x + w - 0.04:.2f},{y + h - 0.04:.2f});")
    if corrige:
        leg = [("otGreen!70", f"l’as de cœur : ${cats['AsC']}$ carte"), ("otOrangeSoft", f"les autres as : ${cats['As']}$"),
               ("otNavy!22", f"les autres cœurs : ${cats['C']}$"), ("white", f"ni as ni cœur : ${cats['autre']}$")]
        for k, (f, t) in enumerate(leg):
            y = -0.45 - 0.42 * k
            l.append(rf"\filldraw[fill={f},draw=otMuted!70,line width=0.5pt,rounded corners=1pt] (0.3,{y - 0.15:.2f}) rectangle (0.75,{y + 0.15:.2f});")
            l.append(rf"\node[anchor=west,font=\otRegular\fontsize{{8.5}}{{11}}\selectfont,text=otInk] at (0.9,{y:.2f}) {{{t}}};")
    else:
        l.append(rf"\node[noteF,anchor=north] at ({4 * w:.2f},-0.15) {{une ligne par couleur,\\une colonne par valeur :\\$4 \times 8 = 32$ cartes}};")
    return tikz("\n".join(l)), cats


FIGURES["n6_jeu"], _ = _jeu(False)
FIGURES["n6_jeu_corrige"], CATS6 = _jeu(True)


# =====================================================================
# EXERCICE 7 : surjections
# =====================================================================
def nb_par_taille_image(n, p):
    from itertools import product
    t = {}
    for f in product(range(p), repeat=n):
        k = len(set(f))
        t[k] = t.get(k, 0) + 1
    return t


IMAGE7 = nb_par_taille_image(4, 3)  # {1: 3, 2: 42, 3: 36}


def _barres(valeurs, etiquettes, echelle, largeur=0.8, pas=1.45, note=None, couleurs=None):
    l = []
    for k, (v, e) in enumerate(zip(valeurs, etiquettes)):
        x = k * pas
        h = v * echelle
        c = couleurs[k] if couleurs else "otNavy"
        l.append(rf"\filldraw[fill={c}!45,draw={c},line width=0.7pt] ({x - largeur / 2:.2f},0) rectangle ({x + largeur / 2:.2f},{h:.3f});")
        l.append(rf"\node[anchor=south,text={V}] at ({x:.2f},{h + 0.03:.3f}) {{${v}$}};")
        l.append(rf"\node[noteF,anchor=north] at ({x:.2f},-0.08) {{{e}}};")
    l.append(rf"\draw[otMuted,line width=0.6pt] ({-largeur / 2 - 0.25:.2f},0) -- ({(len(valeurs) - 1) * pas + largeur / 2 + 0.25:.2f},0);")
    if note:
        l.append(rf"\node[noteF,anchor=north] at ({(len(valeurs) - 1) * pas / 2:.2f},-1.05) {{{note}}};")
    return tikz("\n".join(l))


FIGURES["n7_image_corrige"] = _barres(
    [IMAGE7[1], IMAGE7[2], IMAGE7[3]],
    [r"$1$ élément", r"$2$ éléments", r"$3$ éléments\\(surjections)"],
    0.065, largeur=0.9, pas=1.85,
    note=rf"taille de l’image des $3^4 = {sum(IMAGE7.values())}$ applications\\de $\{{1, 2, 3, 4\}}$ dans $\{{a, b, c\}}$ :\\${IMAGE7[1]} + 3 \times (2^4 - 2) + s_4$, d’où $s_4 = {IMAGE7[3]}$",
    couleurs=["otNavy", "otNavy", "otGreenDark"])

SURJ7 = {1: 3, 2: 1, 3: 4, 4: 2, 5: 1}  # surjection de {1,…,5} sur {1,…,4}


def _surj():
    l = []
    E = _colonne(0.2, 5, pas=0.45)
    F = _colonne(2.2, 4, pas=0.5)
    paire = [k for k in SURJ7 if list(SURJ7.values()).count(SURJ7[k]) == 2]
    l.append(r"\draw[otNavy,line width=0.8pt] (0,0) ellipse (0.62 and 1.4);")
    l.append(r"\draw[otNavy,line width=0.8pt] (2.4,0) ellipse (0.62 and 1.4);")
    l.append(r"\node[text=otNavy,anchor=south] at (0,1.45) {$E_5$};")
    l.append(r"\node[text=otNavy,anchor=south] at (2.4,1.45) {$E_4$};")
    for k in range(1, 6):
        x, y = E[k - 1]
        coul = V if k in paire else "otInk"
        st = "ptV" if k in paire else "pt"
        l.append(rf"\node[{st}] at ({x},{y:.2f}) {{}};")
        l.append(rf"\node[anchor=east,text={coul},font=\small] at ({x - 0.1},{y:.2f}) {{${k}$}};")
    for v in range(1, 5):
        x, y = F[v - 1]
        coul = V if v == SURJ7[paire[0]] else "otInk"
        st = "ptV" if v == SURJ7[paire[0]] else "pt"
        l.append(rf"\node[{st}] at ({x},{y:.2f}) {{}};")
        l.append(rf"\node[anchor=west,text={coul},font=\small] at ({x + 0.1},{y:.2f}) {{${v}$}};")
    for k, v in SURJ7.items():
        (x1, y1), (x2, y2) = E[k - 1], F[v - 1]
        st = "flv" if k in paire else "fl"
        l.append(rf"\draw[{st}] ({x1},{y1:.2f}) -- ({x2},{y2:.2f});")
    l.append(rf"\node[noteF,anchor=north] at (1.2,-1.55) {{la paire $\{{{paire[0]}, {paire[1]}\}}$ partage\\l’image ${SURJ7[paire[0]]}$ ; les autres valeurs\\ont un seul antécédent}};")
    return tikz("\n".join(l)), paire


FIGURES["n7_surj_corrige"], PAIRE7 = _surj()

# =====================================================================
# EXERCICE 8 : comités de 4 parmi 6 femmes et 5 hommes
# =====================================================================
COMITES8 = [comb(6, k) * comb(5, 4 - k) for k in range(5)]
FIGURES["n8_comites_corrige"] = _barres(
    COMITES8, [rf"$k = {k}$" for k in range(5)], 0.02, largeur=0.7, pas=1.15,
    note=rf"nombre de comités à $k$ femmes :\\${' + '.join(str(c) for c in COMITES8)}$\\$= {sum(COMITES8)} = \binom{{11}}{{4}}$")


# =====================================================================
# EXERCICE 9 : parties pointées de {1, 2, 3}
# =====================================================================
PARTIES9 = [p for k in range(4) for p in combinations((1, 2, 3), k)]


def _tableau9(corrige):
    l = []
    h, w, w0 = 0.42, 0.62, 1.55
    nl = len(PARTIES9)
    cols = 4 if corrige else 3
    larg = w0 + cols * w
    top = 0
    # en-têtes
    l.append(rf"\node[titre] at ({w0 / 2:.2f},{top + h / 2:.2f}) {{$A$}};")
    for j in range(3):
        l.append(rf"\node[titre] at ({w0 + (j + 0.5) * w:.2f},{top + h / 2:.2f}) {{${j + 1}$}};")
    if corrige:
        l.append(rf"\node[titre,text={V}] at ({w0 + 3.5 * w:.2f},{top + h / 2:.2f}) {{$|A|$}};")
    for i, p in enumerate(PARTIES9):
        y = top - (i + 0.5) * h
        l.append(rf"\node[text=otInk,font=\small] at ({w0 / 2:.2f},{y:.2f}) {{${ens_txt(p)}$}};")
        if corrige:
            for j in range(3):
                if j + 1 in p:
                    l.append(rf"\node[ptV,minimum size=5.5pt] at ({w0 + (j + 0.5) * w:.2f},{y:.2f}) {{}};")
            l.append(rf"\node[text={V},font=\small] at ({w0 + 3.5 * w:.2f},{y:.2f}) {{${len(p)}$}};")
    bas = top - nl * h
    if corrige:
        y = bas - h / 2
        l.append(rf"\node[titre,text={V}] at ({w0 / 2:.2f},{y:.2f}) {{total}};")
        for j in range(3):
            n_j = sum(1 for p in PARTIES9 if j + 1 in p)
            l.append(rf"\node[text={V},font=\small] at ({w0 + (j + 0.5) * w:.2f},{y:.2f}) {{${n_j}$}};")
        tot = sum(len(p) for p in PARTIES9)
        l.append(rf"\node[text={V},font=\small\bfseries] at ({w0 + 3.5 * w:.2f},{y:.2f}) {{${tot}$}};")
        bas2 = bas - h
    else:
        bas2 = bas
    # filets
    l.append(rf"\draw[otNavy,line width=0.7pt] (0,{top + h:.2f}) -- ({larg:.2f},{top + h:.2f});")
    l.append(rf"\draw[otNavy,line width=0.5pt] (0,{top:.2f}) -- ({larg:.2f},{top:.2f});")
    for i in range(1, nl):
        l.append(rf"\draw[otRule,line width=0.4pt] (0,{top - i * h:.2f}) -- ({larg:.2f},{top - i * h:.2f});")
    l.append(rf"\draw[otNavy,line width=0.5pt] (0,{bas:.2f}) -- ({larg:.2f},{bas:.2f});")
    if corrige:
        l.append(rf"\draw[otNavy,line width=0.7pt] (0,{bas2:.2f}) -- ({larg:.2f},{bas2:.2f});")
    for j in range(cols + 1):
        x = w0 + j * w
        if j == 3 and corrige:
            l.append(rf"\draw[otNavy,line width=0.5pt] ({x:.2f},{top + h:.2f}) -- ({x:.2f},{bas2:.2f});")
        elif j < cols:
            l.append(rf"\draw[otRule,line width=0.4pt] ({x:.2f},{top + h:.2f}) -- ({x:.2f},{bas2:.2f});")
    note = (r"par lignes :\\$0 + 1 + 1 + 1 + 2 + 2 + 2 + 3 = 12$ ;\\par colonnes : $4 + 4 + 4 = 12$" if corrige
            else r"une ligne par partie $A$,\\une colonne par élément $x$ ;\\une marque quand $x \in A$")
    l.append(rf"\node[noteF,anchor=north] at ({larg / 2:.2f},{bas2 - 0.12:.2f}) {{{note}}};")
    return tikz("\n".join(l))


FIGURES["n9_tableau"] = _tableau9(False)
FIGURES["n9_tableau_corrige"] = _tableau9(True)

ZONES9 = {"A": [2], "B-A": [1, 4], "E-B": [3, 5]}


def _zones9():
    l = []
    l.append(r"\draw[otMuted,line width=0.6pt,rounded corners=2.5mm] (-2.6,-1.35) rectangle (2.6,1.35);")
    l.append(r"\fill[otNavySoft] (-0.45,0) ellipse (1.55 and 1.0);")
    l.append(r"\draw[otNavy,line width=0.8pt] (-0.45,0) ellipse (1.55 and 1.0);")
    l.append(r"\fill[otGreenSoft] (-0.95,0) ellipse (0.62 and 0.55);")
    l.append(r"\draw[otGreenDark,line width=0.8pt] (-0.95,0) ellipse (0.62 and 0.55);")
    l.append(r"\node[text=otGreenDark] at (-0.95,0.22) {$A$};")
    l.append(r"\node[text=otGreenDark,font=\small] at (-0.95,-0.2) {$2$};")
    l.append(r"\node[text=otNavy] at (0.42,0.42) {$B \setminus A$};")
    l.append(r"\node[text=otNavy,font=\small] at (0.42,-0.15) {$1$, $4$};")
    l.append(r"\node[text=otMuted] at (1.9,0.95) {$E \setminus B$};")
    l.append(r"\node[text=otMuted,font=\small] at (1.9,0.0) {$3$, $5$};")
    l.append(r"\node[noteF,anchor=north] at (0,-1.48) {exemple pour $n = 5$ :\\$A = \{2\}$ et $B = \{1, 2, 4\}$ ;\\chaque élément choisit l’une\\des $3$ zones : $3^n$ couples};")
    return tikz("\n".join(l))


FIGURES["n9_zones_corrige"] = _zones9()


# =====================================================================
# EXERCICE 10 : relations sur {1, 2, 3, 4}
# =====================================================================
def _grille10(corrige):
    n = 4
    c = 0.62
    l = []
    lettres = "abcdef"
    paires = list(combinations(range(1, n + 1), 2))
    for x in range(1, n + 1):
        for y in range(1, n + 1):
            X0, Y0 = (y - 1) * c, (n - x) * c   # ligne x, colonne y
            if not corrige:
                if x <= y:
                    l.append(rf"\fill[otNavy!70] ({X0 + 0.05:.2f},{Y0 + 0.05:.2f}) rectangle ({X0 + c - 0.05:.2f},{Y0 + c - 0.05:.2f});")
            else:
                if x == y:
                    l.append(rf"\fill[otGreenSoft] ({X0:.2f},{Y0:.2f}) rectangle ({X0 + c:.2f},{Y0 + c:.2f});")
                    l.append(rf"\node[text={V},font=\small] at ({X0 + c / 2:.2f},{Y0 + c / 2:.2f}) {{$\ast$}};")
                else:
                    k = paires.index((min(x, y), max(x, y)))
                    l.append(rf"\fill[otNavySoft] ({X0:.2f},{Y0:.2f}) rectangle ({X0 + c:.2f},{Y0 + c:.2f});")
                    l.append(rf"\node[text=otNavy,font=\small] at ({X0 + c / 2:.2f},{Y0 + c / 2:.2f}) {{${lettres[k]}$}};")
    l.append(rf"\draw[otMuted!80,line width=0.5pt] (0,0) grid[step={c}] ({n * c:.2f},{n * c:.2f});")
    l.append(rf"\draw[otNavy,line width=0.8pt] (0,0) rectangle ({n * c:.2f},{n * c:.2f});")
    for k in range(1, n + 1):
        l.append(rf"\node[noteF] at ({(k - 0.5) * c:.2f},{n * c + 0.22:.2f}) {{${k}$}};")
        l.append(rf"\node[noteF] at (-0.22,{(n - k + 0.5) * c:.2f}) {{${k}$}};")
    l.append(rf"\node[noteF,anchor=south] at ({n * c / 2:.2f},{n * c + 0.38:.2f}) {{$y$}};")
    l.append(rf"\node[noteF,anchor=east] at (-0.38,{n * c / 2:.2f}) {{$x$}};")
    if corrige:
        note = (r"en vert ($\ast$) : les $4$ cases de la diagonale ;\\"
                r"même lettre : les deux cases $(x, y)$ et $(y, x)$,\\soit $\binom{4}{2} = 6$ paires de cases symétriques")
    else:
        note = r"exemple : la relation $x \le y$ sur $\{1, 2, 3, 4\}$\\(case $(x, y)$ noircie quand $x \le y$)"
    l.append(rf"\node[noteF,anchor=north] at ({n * c / 2:.2f},-0.12) {{{note}}};")
    return tikz("\n".join(l))


FIGURES["n10_grille"] = _grille10(False)
FIGURES["n10_grille_corrige"] = _grille10(True)


# =====================================================================
# EXERCICE 11 : dérangements
# =====================================================================
def derangements_recurrence(nmax):
    D = [1, 0]
    for n in range(2, nmax + 1):
        D.append((n - 1) * (D[n - 1] + D[n - 2]))
    return D


D11 = derangements_recurrence(10)

FIGURES["n11_cas_corrige"] = tikz(r"""
\node[titre,anchor=west] at (-0.4,1.05) {cas a) : $\sigma(j) = n$};
\node[sommet] (n1) at (0.6,0) {$n$};
\node[sommet] (j1) at (2.4,0) {$j$};
\draw[flN] (n1) to[bend left=28] (j1);
\draw[flN] (j1) to[bend left=28] (n1);
\node[noteF,anchor=west] at (3.0,0) {les $n - 2$ autres :\\un dérangement,\\$D_{n-2}$ choix};
\node[titre,anchor=west] at (-0.4,-1.35) {cas b) : $\sigma(j) \ne n$};
\node[sommet] (i2) at (0,-2.45) {$i$};
\node[sommetO] (n2) at (1.5,-2.45) {$n$};
\node[sommet] (j2) at (3.0,-2.45) {$j$};
\draw[flN] (i2) -- (n2);
\draw[flN] (n2) -- (j2);
\draw[flv] (i2.south) to[bend right=32] (j2.south);
\node[noteV,anchor=north] at (1.5,-3.3) {$\sigma'(i) = j$ : on court-circuite $n$};
\node[noteF,anchor=north] at (1.5,-3.8) {$\sigma'$ : un dérangement\\de $\{1, \dots, n - 1\}$, $D_{n-1}$ choix};
""")


def _limite():
    import math
    l = []
    sx, sy = 0.62, 5.0
    nmax = 8
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({(nmax + 0.7) * sx:.2f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{0.62 * sy:.2f});")
    for v in (0.1, 0.2, 0.3, 0.4, 0.5):
        l.append(rf"\draw[otRule,line width=0.4pt] (0,{v * sy:.2f}) -- ({(nmax + 0.4) * sx:.2f},{v * sy:.2f});")
        l.append(rf"\node[noteF,anchor=east] at (-0.06,{v * sy:.2f}) {{${str(v).replace('.', '{,}')}$}};")
    ye = sy / math.e
    l.append(rf"\draw[{O},line width=0.9pt,dash pattern=on 4pt off 2.5pt] (0,{ye:.3f}) -- ({(nmax + 0.4) * sx:.2f},{ye:.3f});")
    l.append(rf"\node[text={O},anchor=west] at ({(nmax + 0.45) * sx:.2f},{ye:.3f}) {{$\dfrac{{1}}{{\mathrm{{e}}}}$}};")
    for n in range(1, nmax + 1):
        v = D11[n] / math.factorial(n)
        l.append(rf"\node[noteF,anchor=north] at ({n * sx:.2f},-0.05) {{${n}$}};")
        l.append(rf"\node[ptV,minimum size=5pt] at ({n * sx:.2f},{v * sy:.3f}) {{}};")
    l.append(rf"\node[noteF,anchor=west] at ({(nmax + 0.75) * sx:.2f},0) {{$n$}};")
    l.append(rf"\node[noteF,anchor=north] at ({nmax * sx / 2:.2f},-0.45) {{les quotients $\dfrac{{D_n}}{{n!}}$, pour $n$ de $1$ à ${nmax}$,\\approchent très vite $\dfrac{{1}}{{\mathrm{{e}}}} \approx 0{{,}}368$}};")
    return tikz("\n".join(l))


FIGURES["n11_limite_corrige"] = _limite()

# =====================================================================
# EXERCICE 12 : principe des tiroirs
# =====================================================================
POINTS12 = [(0.35, 0.45), (1.55, 0.3), (0.5, 1.6), (1.3, 1.25), (1.75, 1.8)]


def _carre():
    c = 1.9
    l = []
    l.append(rf"\fill[otGreenSoft!60] ({c:.2f},{c:.2f}) rectangle ({2 * c:.2f},{2 * c:.2f});")
    l.append(rf"\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] ({c:.2f},0) -- ({c:.2f},{2 * c:.2f});")
    l.append(rf"\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{c:.2f}) -- ({2 * c:.2f},{c:.2f});")
    l.append(rf"\draw[otNavy,line width=0.9pt] (0,0) rectangle ({2 * c:.2f},{2 * c:.2f});")
    tir = [(int(x >= 1), int(y >= 1)) for x, y in POINTS12]
    meme = [k for k in range(5) if tir.count(tir[k]) == 2]
    (xa, ya), (xb, yb) = POINTS12[meme[0]], POINTS12[meme[1]]
    l.append(rf"\draw[otGreenDark,line width=1pt] ({xa * c:.2f},{ya * c:.2f}) -- ({xb * c:.2f},{yb * c:.2f});")
    for k, (x, y) in enumerate(POINTS12):
        st = "ptV" if k in meme else "pt"
        l.append(rf"\node[{st},minimum size=5.5pt] at ({x * c:.2f},{y * c:.2f}) {{}};")
    l.append(rf"\node[noteF,anchor=north] at ({c:.2f},-0.12) {{le carré de côté $2$, coupé en $4$ carrés\\de côté $1$ ; $5$ points pour $4$ carrés :\\deux points (en vert) sont dans le même\\carré, à distance au plus $\sqrt{{2}}$}};")
    return tikz("\n".join(l)), meme


FIGURES["n12_carre_corrige"], MEME12 = _carre()

N12 = 5
CHAINES12 = {m: [m * 2 ** a for a in range(5) if m * 2 ** a <= 2 * N12] for m in range(1, 2 * N12, 2)}


def _chaines():
    l = []
    w, h = 1.0, 1.0
    for i, (m, ch) in enumerate(CHAINES12.items()):
        x = i * w
        for j, v in enumerate(ch):
            st = "boiteV" if j == 0 else "boite"
            l.append(rf"\node[{st},minimum width=7mm,minimum height=5.5mm,inner sep=2pt] (c{m}_{j}) at ({x:.2f},{j * h:.2f}) {{${v}$}};")
            if j:
                l.append(rf"\draw[otNavy,line width=0.7pt,-{{Stealth[length=1.8mm]}}] (c{m}_{j - 1}.north) -- (c{m}_{j}.south);")
    l.append(rf"\node[noteF,anchor=north] at ({2 * w:.2f},-0.4) {{les entiers de $1$ à $10$ rangés selon\\leur partie impaire $m$ (en vert, en bas) ;\\chaque flèche multiplie par $2$ : dans\\une colonne, chaque entier divise\\ceux qui sont au-dessus}};")
    return tikz("\n".join(l))


FIGURES["n12_chaines_corrige"] = _chaines()

SUITE12 = (6, 2, 9, 4, 1, 8, 3, 10, 5, 7)


def etiquettes_cd(x):
    n = len(x)
    c, d = [1] * n, [1] * n
    for k in range(n - 1, -1, -1):
        for m in range(k + 1, n):
            if x[m] > x[k]:
                c[k] = max(c[k], c[m] + 1)
            else:
                d[k] = max(d[k], d[m] + 1)
    return c, d


C12, D12 = etiquettes_cd(SUITE12)
SOUS_SUITE12 = [2, 4, 6, 8]  # rangs (à partir de 1) : 2, 4, 8, 10


def _suite(corrige):
    l = []
    sx, sy = 0.5, 0.3
    n = len(SUITE12)
    for v in range(1, 11):
        l.append(rf"\draw[otRule,line width=0.4pt] (0,{v * sy:.2f}) -- ({(n + 0.4) * sx:.2f},{v * sy:.2f});")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({(n + 0.8) * sx:.2f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{11.3 * sy:.2f});")
    for v in (2, 4, 6, 8, 10):
        l.append(rf"\node[noteF,anchor=east] at (-0.06,{v * sy:.2f}) {{${v}$}};")
    for k in range(1, n + 1):
        l.append(rf"\node[noteF,anchor=north] at ({k * sx:.2f},-0.05) {{${k}$}};")
    l.append(rf"\node[noteF,anchor=west] at ({(n + 0.85) * sx:.2f},0) {{$k$}};")
    l.append(rf"\node[noteF,anchor=south] at (0,{11.35 * sy:.2f}) {{$x_k$}};")
    if corrige:
        pts = " -- ".join(f"({k * sx:.2f},{SUITE12[k - 1] * sy:.2f})" for k in SOUS_SUITE12)
        l.append(rf"\draw[otGreenDark,line width=1.2pt] {pts};")
    for k in range(1, n + 1):
        st = "ptV" if (corrige and k in SOUS_SUITE12) else "pt"
        l.append(rf"\node[{st},minimum size=5pt] at ({k * sx:.2f},{SUITE12[k - 1] * sy:.2f}) {{}};")
    if corrige:
        note = r"en vert : la sous-suite croissante\\$(2, 4, 8, 10)$, de rangs $2$, $4$, $6$, $8$\\(longueur $4 = n + 1$)"
    else:
        note = r"la suite $(x_1, \dots, x_{10})$ :\\$(6, 2, 9, 4, 1, 8, 3, 10, 5, 7)$"
    l.append(rf"\node[noteF,anchor=north] at ({n * sx / 2:.2f},-0.45) {{{note}}};")
    return tikz("\n".join(l))


FIGURES["n12_suite"] = _suite(False)
FIGURES["n12_suite_corrige"] = _suite(True)
