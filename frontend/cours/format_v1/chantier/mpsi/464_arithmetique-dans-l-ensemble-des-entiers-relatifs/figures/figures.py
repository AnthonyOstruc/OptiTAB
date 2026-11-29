# -*- coding: utf-8 -*-
"""Figures de la notion « Arithmétique dans l'ensemble des entiers relatifs » (MPSI / MP2I).

Style des livres OptiTAB : objets en bleu marine, éléments de réponse en vert
(otGreenDark), mises en garde ou objets secondaires en orange.
Les valeurs numériques sont calculées en Python (et recontrôlées par verif_464.py).
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
"""
from math import cos, sin, radians

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!12}
\colorlet{otNavyTint}{otNavy!6}
\colorlet{otGreenSoft}{otGreen!30}
\colorlet{otGreenTint}{otGreen!16}
\colorlet{otOrangeSoft}{otOrange!26}
\newcommand{\petit}{\otRegular\fontsize{9}{10.5}\selectfont}
\newcommand{\menu}{\otRegular\fontsize{8.5}{10}\selectfont}
\tikzset{
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2.2mm]},shorten <=2pt,shorten >=2pt},
  flN/.style={otNavy,line width=0.8pt,-{Stealth[length=2.3mm]},shorten <=2pt,shorten >=2pt},
  flV/.style={otGreenDark,line width=1pt,-{Stealth[length=2.4mm]},shorten <=2pt,shorten >=2pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenTint,inner sep=3pt,minimum height=6mm,text=otGreenDark},
  noeud/.style={circle,draw=otNavy,line width=0.8pt,fill=white,minimum size=7.4mm,inner sep=0pt},
  noeudV/.style={circle,draw=otGreenDark,line width=1pt,fill=otGreenSoft,minimum size=7.4mm,inner sep=0pt,text=otGreenDark},
  noeudO/.style={circle,draw=otOrange!85!black,line width=1pt,fill=otOrangeSoft,minimum size=7.4mm,inner sep=0pt},
}
"""


def tikz(corps, opts="line cap=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


def f(x):
    """Nombre formaté pour TikZ."""
    return f"{x:.3f}".rstrip("0").rstrip(".")


def tex_entier(n):
    """Entier en LaTeX avec espace fine des milliers et signe moins."""
    s = f"{abs(n):,}".replace(",", r"\,")
    return ("-" if n < 0 else "") + s


FIGURES = {}

# ======================================================================
# Données (reprises par verif_464.py)
# ======================================================================
def euclide_etendu_lignes(a, b):
    """Lignes (r_i, q_i, u_i, v_i) ; q_i = quotient de r_{i-1} par r_i (None si sans objet)."""
    lignes = [[a, None, 1, 0], [b, None, 0, 1]]
    while lignes[-1][0] != 0:
        r0, _, u0, v0 = lignes[-2]
        r1, _, u1, v1 = lignes[-1]
        q = r0 // r1
        lignes[-1][1] = q
        lignes.append([r0 - q * r1, None, u0 - q * u1, v0 - q * v1])
    return lignes


TABLE_COURS = euclide_etendu_lignes(1037, 799)
TABLE_EX2 = euclide_etendu_lignes(1560, 559)
PAVAGE = (26, 10)
DIOPH_COURS = {"a": 5, "b": 7, "c": 3, "x0": 2, "y0": -1}
DIOPH_EX5 = {"a": 19, "b": -23, "c": 36, "x0": 14, "y0": 10, "pas": (23, 19)}
ARBRE = (3960, ((40, ((4, (2, 2)), (10, (2, 5)))), (99, ((9, (3, 3)), 11))))


def plus_petit_facteur(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d += 1
    return n


# ======================================================================
# COURS
# ======================================================================
def _fil():
    L = []
    st = r"draw=otNavy,line width=0.7pt,rounded corners=3pt,fill=otNavyTint,align=center,text width=28mm,inner sep=2.6pt,minimum height=9mm,font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk"
    stV = st.replace("draw=otNavy", "draw=otGreenDark").replace("fill=otNavyTint", "fill=otGreenTint")
    boites = [
        ("A", 0, 0, "Division\\\\euclidienne", st),
        ("B", 0, -1.45, "Algorithme d’Euclide :\\\\le PGCD", st),
        ("C", 0, -2.9, "Relation de Bézout\\\\(Euclide étendu)", st),
        ("D", 0, -4.35, "Lemme de Gauss", stV),
        ("E", 0, -5.8, "Décomposition\\\\en facteurs premiers", stV),
        ("H", 3.5, 0, "Congruences\\\\modulo $n$", st),
        ("F", 3.5, -2.9, "Inverse\\\\modulo $n$", st),
        ("G", 3.5, -4.35, "Petit théorème\\\\de Fermat", stV),
    ]
    for nom, x, y, txt, s in boites:
        L.append(rf"\node[{s}] ({nom}) at ({x},{y}) {{{txt}}};")
    for a, b in [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("A", "H"), ("H", "F"), ("C", "F"), ("F", "G"), ("D", "G")]:
        L.append(rf"\draw[flN] ({a}) -- ({b});")
    L.append(r"\node[noteF,anchor=north] at (1.75,-6.55) {en vert : les théorèmes clés du chapitre};")
    return tikz("\n".join(L))


FIGURES["c_fil"] = _fil()


def _division():
    s = 0.2  # cm par unité
    x0, x1 = -26, 6
    L = [rf"\draw[otMuted,line width=0.7pt,-{{Stealth[length=2.3mm]}}] ({f(x0*s)},0) -- ({f(x1*s)},0);"]
    for m in range(-25, 6, 5):
        c = "otGreenDark" if m == -20 else "otNavy"
        w = "1pt" if m == -20 else "0.7pt"
        L.append(rf"\draw[{c},line width={w}] ({f(m*s)},-0.1) -- ({f(m*s)},0.1);")
        L.append(rf"\node[anchor=north,text={'otGreenDark' if m == -20 else 'otMuted'},inner sep=1.5pt] at ({f(m*s)},-0.12) {{\petit${m}$}};")
    # reste : segment vert de -20 à -17
    L.append(rf"\draw[otGreen,line width=3pt,line cap=butt,opacity=0.9] ({f(-20*s)},0) -- ({f(-17*s)},0);")
    L.append(rf"\draw[otGreenDark,line width=0.7pt] ({f(-20*s)},0.32) -- ({f(-20*s)},0.42) -- ({f(-17*s)},0.42) -- ({f(-17*s)},0.32);")
    L.append(rf"\node[anchor=south,text=otGreenDark,inner sep=1.5pt] at ({f(-18.5*s)},0.44) {{$r = 3$}};")
    L.append(rf"\fill[otGreenDark] ({f(-17*s)},0) circle (2.3pt);")
    L.append(rf"\node[anchor=south west,text=otGreenDark,inner sep=1.5pt] at ({f(-16.5*s)},0.14) {{$a = -17$}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(-10*s)},-0.62) {{les multiples de $5$ sont les graduations ;\\$a$ tombe entre $5 \times (-4)$ et $5 \times (-3)$ :}};")
    L.append(rf"\node[noteV,anchor=north] at ({f(-10*s)},-1.48) {{$-17 = 5 \times (-4) + 3$}};")
    return tikz("\n".join(L))


FIGURES["c_division"] = _division()


def _pavage():
    s = 0.222
    A, B = PAVAGE
    L = []
    # carrés successifs : (x, y, côté, couleur de fond, couleur du texte)
    carres = [(0, 0, 10, "otNavySoft", "otNavy"), (10, 0, 10, "otNavySoft", "otNavy"),
              (20, 4, 6, "otNavyTint", "otNavy"), (20, 0, 4, "otOrangeSoft", "otOrange!70!black"),
              (24, 0, 2, "otGreenSoft", "otGreenDark"), (24, 2, 2, "otGreenSoft", "otGreenDark")]
    for x, y, c, fond, txt in carres:
        L.append(rf"\fill[{fond}] ({f(x*s)},{f(y*s)}) rectangle ({f((x+c)*s)},{f((y+c)*s)});")
    for x, y, c, fond, txt in carres:
        col = "otGreenDark" if c == 2 else "otNavy"
        L.append(rf"\draw[{col},line width=0.7pt] ({f(x*s)},{f(y*s)}) rectangle ({f((x+c)*s)},{f((y+c)*s)});")
    for x, y, c, fond, txt in carres:
        police = r"\menu" if c == 2 else ""
        L.append(rf"\node[text={txt}] at ({f((x+c/2)*s)},{f((y+c/2)*s)}) {{{police}${c}$}};")
    L.append(rf"\draw[otNavy,line width=1.1pt] (0,0) rectangle ({f(A*s)},{f(B*s)});")
    # cotes
    L.append(rf"\draw[cote] (0,-0.32) -- ({f(A*s)},-0.32) node[midway,coteTexte] {{${A}$}};")
    L.append(rf"\draw[cote] (-0.32,0) -- (-0.32,{f(B*s)}) node[midway,coteTexte] {{${B}$}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(A*s/2)},-0.7) {{$26 = 2 \times 10 + 6$ ; $10 = 1 \times 6 + 4$ ;\\$6 = 1 \times 4 + 2$ ; $4 = 2 \times 2 + 0$}};")
    L.append(rf"\node[noteV,anchor=north] at ({f(A*s/2)},-1.62) {{le dernier carré a pour côté $2 = 26 \wedge 10$}};")
    return tikz("\n".join(L))


FIGURES["c_euclide_rectangle"] = _pavage()


def _table(lignes, mode, hl=None, exemple=None, rows=None):
    """Tableau d'Euclide étendu.

    mode = "cours" (tout en bleu, ligne du PGCD en vert), "enonce" (lignes 0 et 1
    seulement), "corrige" (valeurs calculées en vert).
    """
    cw = [0.7, 1.35, 0.85, 1.25, 1.25]
    xs = [sum(cw[:k]) + cw[k] / 2 for k in range(5)]
    W = sum(cw)
    h = 0.5
    n = rows or len(lignes)
    L = []
    # ligne d'en-tête
    L.append(rf"\fill[otNavySoft] (0,0) rectangle ({f(W)},{f(-h)});")
    for x, t in zip(xs, ["$i$", "$r_i$", "$q_i$", "$u_i$", "$v_i$"]):
        L.append(rf"\node[text=otNavy] at ({f(x)},{f(-h/2)}) {{{t}}};")
    k_pgcd = len(lignes) - 2
    for i in range(n):
        y0 = -h * (i + 1)
        if mode != "enonce" and i == k_pgcd:
            L.append(rf"\fill[otGreenTint] (0,{f(y0)}) rectangle ({f(W)},{f(y0-h)});")
        if exemple and i in exemple:
            L.append(rf"\fill[{exemple[i]}] (0,{f(y0)}) rectangle ({f(W)},{f(y0-h)});")
    for i in range(n + 1):
        y = -h * (i + 1)
        L.append(rf"\draw[otRule,line width=0.5pt] (0,{f(y)}) -- ({f(W)},{f(y)});")
    L.append(rf"\draw[otNavy,line width=0.8pt] (0,0) -- ({f(W)},0) (0,{f(-h)}) -- ({f(W)},{f(-h)}) (0,{f(-h*(n+1))}) -- ({f(W)},{f(-h*(n+1))});")
    L.append(rf"\draw[otRule,line width=0.5pt] ({f(cw[0])},0) -- ({f(cw[0])},{f(-h*(n+1))});")
    for i in range(n):
        y = -h * (i + 1) - h / 2
        L.append(rf"\node[text=otMuted] at ({f(xs[0])},{f(y)}) {{\petit ${i}$}};")
        if i >= len(lignes):
            continue
        r, q, u, v = lignes[i]
        vals = [r, q, u, v]
        for j, val in enumerate(vals):
            if val is None:
                continue
            if mode == "enonce" and (i >= 2 or j == 1):
                continue
            if mode == "cours":
                col = "otGreenDark" if i == k_pgcd and j != 1 else ("otMuted" if i == len(lignes) - 1 else "otInk")
            elif mode == "corrige":
                if i <= 1 and j != 1:
                    col = "otInk"
                else:
                    col = "otGreenDark"
                if i == len(lignes) - 1:
                    col = "otMuted"
            else:
                col = "otInk"
            L.append(rf"\node[text={col}] at ({f(xs[j+1])},{f(y)}) {{${tex_entier(val)}$}};")
    return L, W, -h * (n + 1)


def _euclide_etendu_cours():
    L, W, ybas = _table(TABLE_COURS, "cours", exemple={2: "otOrangeSoft!60", 3: "otOrangeSoft!60", 4: "otOrangeSoft"})
    L.append(rf"\node[noteO,anchor=north] at ({f(W/2)},{f(ybas-0.12)}) {{ligne $4$ = ligne $2$ $-\ q_3 \times$ ligne $3$, avec $q_3 = 2$ :\\$(68,\ 7,\ -9) = (238,\ 1,\ -1) - 2\,(85,\ -3,\ 4)$}};")
    L.append(rf"\node[noteV,anchor=north] at ({f(W/2)},{f(ybas-1.05)}) {{ligne $5$ : $17 = 1\,037 \times (-10) + 799 \times 13$}};")
    return tikz("\n".join(L))


FIGURES["c_euclide_etendu"] = _euclide_etendu_cours()


def _repere_dioph(xmin, xmax, ymin, ymax, unite, pts, verts, etiquettes, eq_pos, eq_txt, a, b, c, xt, yt):
    W = (xmax - xmin) * unite
    H = (ymax - ymin) * unite
    L = [r"\begin{axis}[otWeb, width=" + f"{W:.2f}cm, height={H:.2f}cm," +
         f" xmin={xmin}, xmax={xmax}, ymin={ymin}, ymax={ymax}," +
         " xtick={" + ",".join(map(str, xt)) + "}, ytick={" + ",".join(map(str, yt)) + "}," +
         r" minor xtick={" + ",".join(str(k) for k in range(int(xmin) + 1, int(xmax) + 1)) + "}," +
         r" minor ytick={" + ",".join(str(k) for k in range(int(ymin) + 1, int(ymax) + 1)) + "}," +
         r" minor grid style={otRule!75,line width=0.3pt}, grid=both, minor tick length=0pt]"]
    x1, x2 = xmin + 0.2, xmax - 0.2
    L.append(rf"\addplot[courbe,domain={x1}:{x2},samples=2] {{({c} - {a}*x)/{b}}};")
    for (x, y) in pts:
        col = "otGreenDark" if (x, y) in verts else "otNavy"
        L.append(rf"\fill[{col}] (axis cs:{x},{y}) circle (2.6pt);")
    for (x, y), (anc, dx, dy) in etiquettes.items():
        L.append(rf"\node[anchor={anc},text=otGreenDark,inner sep=1.5pt,fill=white] at ($(axis cs:{x},{y})+({dx},{dy})$) {{$({x},\,{y})$}};")
    L.append(rf"\node[anchor={eq_pos[2]},text=otNavy,inner sep=1.5pt] at (axis cs:{eq_pos[0]},{eq_pos[1]}) {{{eq_txt}}};")
    L.append(r"\end{axis}")
    return L


def _droite_cours():
    d = DIOPH_COURS
    pts = [(d["x0"] + 7 * k, d["y0"] - 5 * k) for k in (-1, 0, 1)]
    L = _repere_dioph(-6.5, 10.5, -7.5, 5.5, 0.35, pts, set(pts), {}, (3.6, 3.3, "south west"),
                      r"$5x + 7y = 3$", 5, 7, 3, [-5, 5, 10], [-5, 5])
    L.append(r"\node[noteV,anchor=north] at (3.15,-0.55) {points verts : $(-5,\,4)$, $(2,\,-1)$, $(9,\,-6)$};")
    L.append(r"\node[noteF,anchor=north] at (3.15,-1.0) {de l’un au suivant : vecteur $(7,\,-5)$};")
    return tikz("\n".join(L))


FIGURES["c_droite"] = _droite_cours()


def _crible():
    s = 0.64
    cols = {2: "otNavy!11", 3: "otMuted!24", 5: "otOrangeSoft", 7: "otRed!24"}
    L = []
    for n in range(1, 101):
        i, j = (n - 1) % 10, (n - 1) // 10
        x, y = i * s, -j * s
        if n == 1:
            fond, txt = "white", "otMuted"
        else:
            p = plus_petit_facteur(n)
            if p == n:
                fond, txt = "otGreenSoft", "otGreenDark"
            else:
                fond, txt = cols[p], "otInk"
        L.append(rf"\fill[{fond},rounded corners=1.5pt] ({f(x+0.03)},{f(y-0.03)}) rectangle ({f(x+s-0.03)},{f(y-s+0.03)});")
        gras = r"\bfseries" if txt == "otGreenDark" else ""
        L.append(rf"\node[text={txt}] at ({f(x+s/2)},{f(y-s/2)}) {{\petit{gras} {n}}};")
    # légende
    y = -10 * s - 0.3
    L.append(rf"\fill[otGreenSoft,rounded corners=1pt] (0,{f(y)}) rectangle (0.36,{f(y-0.3)});")
    L.append(rf"\node[anchor=west,text=otMuted,inner sep=1pt] at (0.44,{f(y-0.15)}) {{\menu nombre premier}};")
    y2 = y - 0.5
    L.append(rf"\node[anchor=west,text=otMuted,inner sep=1pt] at (0,{f(y2-0.15)}) {{\menu rayé comme multiple de}};")
    for k, (fond, p) in enumerate((("otNavy!11", 2), ("otMuted!24", 3), ("otOrangeSoft", 5), ("otRed!24", 7))):
        x = 4.0 + 0.58 * k
        L.append(rf"\fill[{fond},rounded corners=1pt] ({f(x)},{f(y2)}) rectangle ({f(x+0.36)},{f(y2-0.3)});")
        L.append(rf"\node[anchor=west,text=otMuted,inner sep=1pt] at ({f(x+0.4)},{f(y2-0.15)}) {{\menu {p}}};")
    return tikz("\n".join(L))


FIGURES["c_crible"] = _crible()


def _arbre():
    L = []
    pos = {"r": (2.55, 0), "40": (0.9, -1.15), "99": (4.25, -1.15), "4": (0.0, -2.3), "10": (1.8, -2.3),
           "9": (3.6, -2.3), "11": (5.0, -2.3), "2a": (-0.45, -3.45), "2b": (0.45, -3.45),
           "2c": (1.35, -3.45), "5": (2.25, -3.45), "3a": (3.15, -3.45), "3b": (4.05, -3.45)}
    lab = {"r": r"3\,960", "40": "40", "99": "99", "4": "4", "10": "10", "9": "9", "11": "11",
           "2a": "2", "2b": "2", "2c": "2", "5": "5", "3a": "3", "3b": "3"}
    premiers = {"11", "2a", "2b", "2c", "5", "3a", "3b"}
    for k, (x, y) in pos.items():
        st = "noeudV" if k in premiers else "boite"
        L.append(rf"\node[{st}] ({k}) at ({x},{y}) {{${lab[k]}$}};")
    for a, b in [("r", "40"), ("r", "99"), ("40", "4"), ("40", "10"), ("99", "9"), ("99", "11"),
                 ("4", "2a"), ("4", "2b"), ("10", "2c"), ("10", "5"), ("9", "3a"), ("9", "3b")]:
        L.append(rf"\draw[otNavy,line width=0.7pt] ({a}) -- ({b});")
    L.append(r"\node[noteF,anchor=north] at (2.4,-4.0) {chaque nœud est le produit\\de ses deux enfants ; les feuilles,\\en vert, sont premières :};")
    L.append(r"\node[noteV,anchor=north] at (2.4,-5.3) {$3\,960 = 2^3 \times 3^2 \times 5 \times 11$};")
    return tikz("\n".join(L))


FIGURES["c_arbre"] = _arbre()


def _treillis():
    sx, sy = 1.45, 1.15
    L = []
    # zone des diviseurs communs de 12 et 18 (diviseurs de 6)
    L.append(rf"\fill[otGreenTint,rounded corners=6pt] (-0.5,-0.5) rectangle ({f(sx+0.5)},{f(sy+0.5)});")
    for i in range(4):
        for j in range(3):
            if i < 3:
                L.append(rf"\draw[otNavy!45,line width=0.7pt] ({f(i*sx+0.37)},{f(j*sy)}) -- ({f((i+1)*sx-0.37)},{f(j*sy)});")
            if j < 2:
                L.append(rf"\draw[otNavy!45,line width=0.7pt] ({f(i*sx)},{f(j*sy+0.37)}) -- ({f(i*sx)},{f((j+1)*sy-0.37)});")
    for i in range(4):
        for j in range(3):
            d = 2 ** i * 3 ** j
            if d in (6, 36):
                st = "noeudV"
            elif d in (12, 18):
                st = "noeudO"
            else:
                st = "noeud"
            L.append(rf"\node[{st}] at ({f(i*sx)},{f(j*sy)}) {{${d}$}};")
    for i in range(4):
        L.append(rf"\node[text=otMuted,anchor=north] at ({f(i*sx)},-0.55) {{\petit ${i}$}};")
    for j in range(3):
        L.append(rf"\node[text=otMuted,anchor=east] at (-0.62,{f(j*sy)}) {{\petit ${j}$}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(1.5*sx)},-0.98) {{exposant de $2$ $\rightarrow$}};")
    L.append(rf"\node[noteF,anchor=south,rotate=90] at (-1.0,{f(sy)}) {{exposant de $3$ $\rightarrow$}};")
    L.append(rf"\node[noteO,anchor=north] at ({f(1.5*sx)},-1.45) {{en orange : $12 = 2^2 \times 3$ et $18 = 2 \times 3^2$}};")
    L.append(rf"\node[noteV,anchor=north] at ({f(1.5*sx)},-1.92) {{$12 \wedge 18 = 2^1 \times 3^1 = 6$ (exposants min)\\$12 \vee 18 = 2^2 \times 3^2 = 36$ (exposants max)\\zone verte : les diviseurs communs}};")
    return tikz("\n".join(L))


FIGURES["c_treillis"] = _treillis()


def _horloge(n, R, marques, verts=(), oranges=(), etiquettes=None, rlab=None):
    """Cercle découpé en n positions (0 en haut, sens horaire)."""
    rlab = rlab or R + 0.42
    L = [rf"\draw[otNavy,line width=0.8pt] (0,0) circle ({R});"]
    for k in range(n):
        t = radians(90 - 360 * k / n)
        x, y = R * cos(t), R * sin(t)
        if k in verts:
            L.append(rf"\fill[otGreenDark] ({f(x)},{f(y)}) circle (2.6pt);")
        elif k in oranges:
            L.append(rf"\fill[otOrange!85!black] ({f(x)},{f(y)}) circle (2.6pt);")
        else:
            L.append(rf"\fill[otNavy] ({f(x)},{f(y)}) circle ({'1.6pt' if k in marques else '1.1pt'});")
        if k in marques:
            col = "otGreenDark" if k in verts else ("otOrange!80!black" if k in oranges else "otNavy")
            texte = etiquettes[k] if etiquettes and k in etiquettes else str(k)
            gras = r"\bfseries" if (k in verts or k in oranges) else ""
            L.append(rf"\node[text={col}] at ({f(rlab*cos(t))},{f(rlab*sin(t))}) {{\petit{gras} {texte}}};")
    return L


def _horloge12():
    R = 1.55
    L = _horloge(12, R, set(range(12)), verts={2}, oranges={5})
    # arc de +9 heures, de 5 à 2 dans le sens horaire
    a0, a1 = 90 - 150, 90 - 150 - 270
    L.append(rf"\draw[otGreenDark,line width=1.1pt,-{{Stealth[length=2.4mm]}}] ({f(1.15*cos(radians(a0)))},{f(1.15*sin(radians(a0)))}) arc[start angle={a0},end angle={a1+6},radius=1.15];")
    L.append(r"\node[text=otGreenDark] at (0.15,0.05) {$+9$};")
    L.append(r"\node[noteF,anchor=north] at (0,-2.15) {$9$ heures après $5$ heures, il est $2$ heures :};")
    L.append(r"\node[noteV,anchor=north] at (0,-2.62) {$5 + 9 = 14 \equiv 2\ [12]$};")
    return tikz("\n".join(L))


FIGURES["c_horloge"] = _horloge12()


def _fermat_permutation():
    sx = 0.95
    L = []
    for k in range(1, 7):
        L.append(rf"\node[noeud] (h{k}) at ({f(k*sx)},1.75) {{${k}$}};")
        L.append(rf"\node[noeudV] (b{k}) at ({f(k*sx)},0) {{${k}$}};")
    for k in range(1, 7):
        L.append(rf"\draw[flV,line width=0.85pt] (h{k}) -- (b{(3*k) % 7});")
    L.append(rf"\node[noteF,anchor=south] at ({f(3.5*sx)},2.15) {{les restes $k = 1, \dots, 6$}};")
    L.append(rf"\node[noteV,anchor=north] at ({f(3.5*sx)},-0.45) {{le reste de $3k$ modulo $7$}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(3.5*sx)},-0.95) {{chaque reste est atteint une seule fois ;\\le produit des $3k$ est donc congru\\au produit des $k$ :\\$3^6 \times 6! \equiv 6!\ [7]$, puis $3^6 \equiv 1\ [7]$}};")
    return tikz("\n".join(L))


FIGURES["c_fermat"] = _fermat_permutation()


# ======================================================================
# EXERCICES
# ======================================================================
# --- nouveau-1 : division euclidienne de 2026 et -2026 par 9
def _n1():
    s = 0.6
    L = []

    def ligne(y, g, d, p, lab_g, lab_d, lab_p, r_txt, r_de, r_a):
        L.append(rf"\draw[otMuted,line width=0.7pt] ({f(-0.5)},{f(y)}) -- ({f(9*s+0.5)},{f(y)});")
        for xx, t in ((0, lab_g), (9 * s, lab_d)):
            L.append(rf"\draw[otNavy,line width=0.8pt] ({f(xx)},{f(y-0.1)}) -- ({f(xx)},{f(y+0.1)});")
            L.append(rf"\node[anchor=north,text=otMuted,inner sep=1.5pt] at ({f(xx)},{f(y-0.12)}) {{\petit ${t}$}};")
        L.append(rf"\draw[otGreen,line width=3pt,line cap=butt,opacity=0.9] ({f(r_de*s)},{f(y)}) -- ({f(r_a*s)},{f(y)});")
        L.append(rf"\fill[otGreenDark] ({f(p*s)},{f(y)}) circle (2.4pt);")
        L.append(rf"\node[anchor=south,text=otGreenDark,inner sep=1.5pt] at ({f(p*s)},{f(y+0.1)}) {{${lab_p}$}};")
        ym = y - 0.62
        L.append(rf"\draw[otGreenDark,line width=0.7pt] ({f(r_de*s)},{f(ym+0.1)}) -- ({f(r_de*s)},{f(ym)}) -- ({f(r_a*s)},{f(ym)}) -- ({f(r_a*s)},{f(ym+0.1)});")
        L.append(rf"\node[anchor=north,text=otGreenDark,inner sep=1.5pt] at ({f((r_de+r_a)/2*s)},{f(ym-0.03)}) {{{r_txt}}};")

    # 2026 = 9*225 + 1 : graduations 2025 (= 9 x 225) et 2034 (= 9 x 226)
    ligne(0, 0, 9, 1, r"2\,025", r"2\,034", r"2\,026", r"reste $1$", 0, 1)
    # -2026 = 9*(-226) + 8 : graduations -2034 et -2025
    ligne(-2.0, 0, 9, 8, r"-2\,034", r"-2\,025", r"-2\,026", r"reste $8$", 0, 8)
    L.append(rf"\node[noteF,anchor=north] at ({f(4.5*s)},-3.05) {{$9 \times 225 = 2\,025$ et $9 \times (-226) = -2\,034$}};")
    return tikz("\n".join(L))


FIGURES["n1_oppose"] = _n1()


# --- nouveau-2 : tableau d'Euclide étendu (1560, 559)
def _n2(mode):
    L, W, ybas = _table(TABLE_EX2, mode)
    if mode == "enonce":
        L.append(rf"\node[noteF,anchor=north] at ({f(W/2)},{f(ybas-0.12)}) {{ligne $i + 1$ = ligne $i - 1$ $-\ q_i \times$ ligne $i$}};")
    else:
        L.append(rf"\node[noteV,anchor=north] at ({f(W/2)},{f(ybas-0.12)}) {{ligne $6$ : $1\,560 \times 19 + 559 \times (-53) = 13$}};")
    return tikz("\n".join(L))


FIGURES["n2_tableau"] = _n2("enonce")
FIGURES["n2_tableau_corrige"] = _n2("corrige")


# --- nouveau-3 : valuations de 2700 et 3150
VAL_A = {2: 2, 3: 3, 5: 2, 7: 0}
VAL_B = {2: 1, 3: 2, 5: 2, 7: 1}


def _n3():
    u = 0.4       # côté d'un carré-unité
    L = []
    x = 0.0
    for p in (2, 3, 5, 7):
        va, vb = VAL_A[p], VAL_B[p]
        m = min(va, vb)
        for col, (v, nom, coul) in enumerate(((va, "a", "otNavySoft"), (vb, "b", "otOrangeSoft"))):
            xc = x + col * (u + 0.12)
            for k in range(v):
                fond = "otGreenSoft" if k < m else coul
                bord = "otGreenDark" if k < m else ("otNavy" if nom == "a" else "otOrange!85!black")
                L.append(rf"\fill[{fond}] ({f(xc)},{f(k*u)}) rectangle ({f(xc+u)},{f((k+1)*u)});")
                L.append(rf"\draw[{bord},line width=0.6pt] ({f(xc)},{f(k*u)}) rectangle ({f(xc+u)},{f((k+1)*u)});")
            L.append(rf"\node[anchor=south,text=otMuted,inner sep=1.5pt] at ({f(xc+u/2)},{f(v*u+0.02)}) {{\menu {v}}};")
            L.append(rf"\node[anchor=north,text={'otNavy' if nom == 'a' else 'otOrange!80!black'},inner sep=1.5pt] at ({f(xc+u/2)},-0.05) {{${nom}$}};")
        L.append(rf"\node[anchor=north,text=otInk,inner sep=1.5pt] at ({f(x+u+0.06)},-0.5) {{$p = {p}$}};")
        x += 2 * u + 0.12 + 0.55
    W = x - 0.55
    L.append(rf"\draw[otMuted,line width=0.6pt] (-0.15,0) -- ({f(W+0.15)},0);")
    L.append(rf"\node[noteV,anchor=north] at ({f(W/2)},-1.0) {{en vert : $\min\big(v_p(a), v_p(b)\big)$,\\l’exposant de $p$ dans le PGCD :\\$a \wedge b = 2 \times 3^2 \times 5^2 = 450$}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(W/2)},-2.4) {{la plus haute colonne : $\max$,\\l’exposant de $p$ dans le PPCM :\\$a \vee b = 2^2 \times 3^3 \times 5^2 \times 7 = 18\,900$}};")
    return tikz("\n".join(L))


FIGURES["n3_valuations"] = _n3()


# --- nouveau-5 : droite 19x - 23y = 36 dans le carré [0 ; 100]^2
POINTS_EX5 = [(14 + 23 * k, 10 + 19 * k) for k in range(4)]


def _n5(corrige):
    L = [r"\begin{axis}[otWeb, width=5.3cm, height=5.3cm, xmin=0, xmax=100, ymin=0, ymax=100,"
         r" xtick={20,40,60,80,100}, ytick={20,40,60,80,100}, yticklabels={$20$,$40$,$60$,$80$,},"
         r" minor xtick={10,30,50,70,90}, minor ytick={10,30,50,70,90},"
         r" minor grid style={otRule!75,line width=0.3pt}, grid=both, minor tick length=0pt]"]
    L.append(r"\addplot[courbe,domain=1.9:100,samples=2] {(19*x - 36)/23};")
    L.append(r"\node[anchor=south east,text=otNavy,inner sep=1.5pt] at (axis cs:88,78) {$D$};")
    L.append(r"\node[anchor=north east,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont,inner sep=1.2pt] at (axis cs:0,100) [xshift=-5pt,yshift=-1pt] {$100$};")
    if corrige:
        for (x, y) in POINTS_EX5:
            L.append(rf"\fill[otGreenDark] (axis cs:{x},{y}) circle (2.6pt);")
            L.append(rf"\node[anchor=north west,text=otGreenDark,inner sep=1.2pt] at ($(axis cs:{x},{y})+(0.15,-0.12)$) {{\petit $({x},\,{y})$}};")
    L.append(r"\end{axis}")
    return tikz("\n".join(L))


FIGURES["n5_droite"] = _n5(False)
FIGURES["n5_droite_corrige"] = _n5(True)


# --- nouveau-6 : d_n = (2n + 3) ∧ (n + 4) pour n = 0, ..., 19
def _n6():
    from math import gcd
    vals = [gcd(2 * n + 3, n + 4) for n in range(20)]
    L = [r"\begin{axis}[otWeb, axis lines=left, width=5.5cm, height=2.6cm, xmin=-0.8, xmax=19.8, ymin=0, ymax=5.9,"
         r" xtick={1,6,11,16}, ytick={1,5}, xlabel={$n$}, ylabel={$d_n$}, grid=none,"
         r" every axis x label/.style={at={(axis description cs:1,0)},anchor=west,font=\normalsize,text=otMuted},"
         r" every axis y label/.style={at={(axis description cs:0,1)},anchor=south,font=\normalsize,text=otMuted},"
         r" axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}}]"]
    for n, v in enumerate(vals):
        col = "otGreenDark" if v == 5 else "otNavy"
        fond = "otGreenSoft" if v == 5 else "otNavySoft"
        L.append(rf"\fill[{fond}] (axis cs:{n-0.32},0) rectangle (axis cs:{n+0.32},{v});")
        L.append(rf"\draw[{col},line width=0.6pt] (axis cs:{n-0.32},0) rectangle (axis cs:{n+0.32},{v});")
    L.append(r"\end{axis}")
    L.append(r"\node[noteV,anchor=north] at (3.0,-0.62) {$d_n = 5$ exactement quand $n \equiv 1\ [5]$};")
    return tikz("\n".join(L))


FIGURES["n6_pgcd"] = _n6()


# --- nouveau-7 : les solutions de 12x ≡ 18 [30] sur une horloge à 30 positions
SOL_EX7 = [x for x in range(30) if (12 * x - 18) % 30 == 0]


def _n7():
    R = 1.6
    marques = set(SOL_EX7) | {0}
    L = _horloge(30, R, marques, verts=set(SOL_EX7), rlab=R + 0.38)
    pts = []
    for k in SOL_EX7:
        t = radians(90 - 12 * k)
        pts.append(f"({f(R*cos(t))},{f(R*sin(t))})")
    L.append(r"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] " + " -- ".join(pts) + " -- cycle;")
    L.append(r"\node[noteF,anchor=north] at (0,-2.2) {six solutions modulo $30$, espacées de $5$ :};")
    L.append(r"\node[noteV,anchor=north] at (0,-2.67) {$12x \equiv 18\ [30] \iff x \equiv 4\ [5]$};")
    return tikz("\n".join(L))


FIGURES["n7_horloge30"] = _n7()


# --- nouveau-8 : les puissances de 3 modulo 17
PUISS_3_MOD_17 = [pow(3, k, 17) for k in range(16)]


def _n8():
    R = 1.55
    L = [rf"\draw[otNavy!50,line width=0.7pt] (0,0) circle ({R});"]
    for k, r in enumerate(PUISS_3_MOD_17):
        t = radians(90 - 22.5 * k)
        x, y = R * cos(t), R * sin(t)
        if k == 10:
            L.append(rf"\fill[otGreenDark] ({f(x)},{f(y)}) circle (2.8pt);")
            col, gras = "otGreenDark", r"\bfseries"
        elif k in (0, 8):
            L.append(rf"\fill[otOrange!85!black] ({f(x)},{f(y)}) circle (2.4pt);")
            col, gras = "otOrange!80!black", r"\bfseries"
        else:
            L.append(rf"\fill[otNavy] ({f(x)},{f(y)}) circle (1.7pt);")
            col, gras = "otNavy", ""
        L.append(rf"\node[text={col}] at ({f((R+0.4)*cos(t))},{f((R+0.4)*sin(t))}) {{\petit{gras} {r}}};")
    for k, txt in ((0, r"$3^0$"), (8, r"$3^8$"), (10, r"$3^{10}$")):
        t = radians(90 - 22.5 * k)
        col = "otGreenDark" if k == 10 else "otOrange!80!black"
        L.append(rf"\node[text={col}] at ({f((R-0.5)*cos(t))},{f((R-0.5)*sin(t))}) {{\menu {txt}}};")
    L.append(r"\draw[otMuted,line width=0.7pt,-{Stealth[length=2mm]}] (100:0.62) arc[start angle=100,end angle=20,radius=0.62];")
    L.append(r"\node[text=otMuted] at (0,-0.05) {\menu $\times 3$};")
    L.append(r"\node[noteF,anchor=north] at (0,-2.15) {de $3^0$ à $3^{15}$, les puissances de $3$ prennent\\les seize restes non nuls modulo $17$ ;};")
    L.append(r"\node[noteO,anchor=north] at (0,-3.0) {$3^8 \equiv 16 \equiv -1$ et $3^{16} \equiv 1\ [17]$ ;};")
    L.append(r"\node[noteV,anchor=north] at (0,-3.45) {$3^{2026} \equiv 3^{10} \equiv 8\ [17]$};")
    return tikz("\n".join(L))


FIGURES["n8_cycle17"] = _n8()


# --- nouveau-9 : formule de Legendre, n = 20, p = 2
def v2(k):
    v = 0
    while k % 2 == 0:
        k //= 2
        v += 1
    return v


def _n9(corrige):
    s, h = 0.262, 0.36
    L = []
    for j in range(1, 5):
        L.append(rf"\draw[otRule,line width=0.4pt] (0.05,{f(j*h)}) -- ({f(20*s+0.1)},{f(j*h)});")
        L.append(rf"\node[anchor=east,text=otMuted,inner sep=1.5pt] at (-0.02,{f(j*h)}) {{\menu $2^{j}$}};")
        if corrige:
            L.append(rf"\node[anchor=west,text=otGreenDark,inner sep=1.5pt] at ({f(20*s+0.25)},{f(j*h)}) {{\petit\bfseries {20 // 2**j}}};")
    L.append(rf"\draw[otMuted,line width=0.6pt] (0.05,0.12) -- ({f(20*s+0.1)},0.12);")
    for k in range(1, 21):
        x = k * s - 0.04
        for j in range(1, v2(k) + 1):
            L.append(rf"\fill[{'otGreenDark' if corrige else 'otNavy'}] ({f(x)},{f(j*h)}) circle (2.4pt);")
        if k % 2 == 0:
            L.append(rf"\node[anchor=north,text=otMuted,inner sep=1pt] at ({f(x)},0.08) {{\menu {k}}};")
        else:
            L.append(rf"\fill[otMuted!60] ({f(x)},0.12) circle (0.8pt);")
    L.append(rf"\node[noteF,anchor=north] at ({f(10*s)},-0.38) {{colonne $k$ : $v_2(k)$ points ;\\ligne $2^j$ : un point par multiple de $2^j$}};")
    if corrige:
        L.append(rf"\node[noteV,anchor=north] at ({f(10*s)},-1.25) {{$v_2(20!) = 10 + 5 + 2 + 1 = 18$}};")
    return tikz("\n".join(L))


FIGURES["n9_legendre"] = _n9(False)
FIGURES["n9_legendre_corrige"] = _n9(True)


# --- nouveau-10 : de 719 à 727
def _n10():
    s = 0.72
    L = []
    diviseurs = {720: (2, "otMuted"), 721: (7, "otMuted"), 722: (2, "otGreenDark"), 723: (3, "otGreenDark"),
                 724: (4, "otGreenDark"), 725: (5, "otGreenDark"), 726: (6, "otGreenDark")}
    for i, n in enumerate(range(719, 728)):
        x = i * s
        if n in (719, 727):
            L.append(rf"\node[boiteV,minimum width=6.9mm,inner xsep=0pt,inner ysep=1.5pt] at ({f(x)},0) {{\otRegular\fontsize{{8}}{{9}}\selectfont {n}}};")
        else:
            L.append(rf"\node[boite,minimum width=6.9mm,inner xsep=0pt,inner ysep=1.5pt] at ({f(x)},0) {{\otRegular\fontsize{{8}}{{9}}\selectfont {n}}};")
            d, col = diviseurs[n]
            L.append(rf"\node[anchor=north,text={col},inner sep=1pt] at ({f(x)},-0.4) {{\petit {d}}};")
    L.append(rf"\draw[otGreenDark,line width=0.7pt] ({f(3*s-0.32)},0.5) -- ({f(3*s-0.32)},0.6) -- ({f(7*s+0.32)},0.6) -- ({f(7*s+0.32)},0.5);")
    L.append(rf"\node[anchor=south,text=otGreenDark,inner sep=1.5pt] at ({f(5*s)},0.62) {{$6! + 2,\ \dots,\ 6! + 6$}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(4*s)},-0.92) {{sous chaque entier composé :\\un de ses diviseurs}};")
    L.append(rf"\node[noteV,anchor=north] at ({f(4*s)},-1.78) {{en vert : $719$ et $727$ sont premiers ;}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(4*s)},-2.23) {{entre les deux, sept entiers composés}};")
    return tikz("\n".join(L))


FIGURES["n10_trou"] = _n10()


# --- nouveau-11 : montants réalisables avec des pièces de 5 et de 8
def realisable(n, a=5, b=8):
    return any((n - a * x) >= 0 and (n - a * x) % b == 0 for x in range(n // a + 1))


def _n11(corrige):
    s = 0.74
    L = []
    for j in range(8):
        L.append(rf"\node[text=otMuted] at ({f(j*s+s/2)},0.27) {{\menu {j}}};")
    for n in range(40):
        i, j = n // 8, n % 8
        x, y = j * s, -i * s
        if corrige:
            fond = "otGreenSoft" if realisable(n) else "otOrangeSoft"
            txt = "otGreenDark" if realisable(n) else "otOrange!70!black"
        else:
            fond, txt = "white", "otInk"
        L.append(rf"\fill[{fond}] ({f(x+0.03)},{f(y-0.03)}) rectangle ({f(x+s-0.03)},{f(y-s+0.03)});")
        L.append(rf"\draw[otRule,line width=0.5pt] ({f(x+0.03)},{f(y-0.03)}) rectangle ({f(x+s-0.03)},{f(y-s+0.03)});")
        if corrige and n % 5 == 0 and n <= 35:
            L.append(rf"\draw[otGreenDark,line width=1.1pt] ({f(x+0.05)},{f(y-0.05)}) rectangle ({f(x+s-0.05)},{f(y-s+0.05)});")
        gras = r"\bfseries" if corrige and realisable(n) and n % 5 == 0 else ""
        L.append(rf"\node[text={txt}] at ({f(x+s/2)},{f(y-s/2)}) {{\petit{gras} {n}}};")
    L.append(rf"\node[noteF,anchor=north] at ({f(4*s)},{f(-5*s-0.1)}) {{colonne $j$ : les entiers de reste $j$ modulo $8$}};")
    if corrige:
        L.append(rf"\node[noteV,anchor=north] at ({f(4*s)},{f(-5*s-0.55)}) {{en vert : réalisables ; cadre épais : premier\\réalisable de la colonne (un multiple de $5$)}};")
        L.append(rf"\node[noteO,anchor=north] at ({f(4*s)},{f(-5*s-1.38)}) {{en orange : les $14$ entiers non réalisables}};")
    return tikz("\n".join(L))


FIGURES["n11_grille"] = _n11(False)
FIGURES["n11_grille_corrige"] = _n11(True)


# --- nouveau-12 : protocole RSA
def _n12():
    st = r"draw=otNavy,line width=0.7pt,rounded corners=3pt,fill=otNavyTint,align=center,text width=40mm,inner sep=3pt,font=\otRegular\fontsize{8.5}{11}\selectfont,text=otInk"
    stV = st.replace("draw=otNavy", "draw=otGreenDark").replace("fill=otNavyTint", "fill=otGreenTint")
    L = [rf"\node[{st}] (b1) at (0,0) {{\textbf{{Bob}} choisit $p$ et $q$ secrets,\\publie la clé \mbox{{$(n, e)$}}}};",
         rf"\node[{st}] (a1) at (0,-1.9) {{\textbf{{Alice}} chiffre $m$ :\\\mbox{{$c \equiv m^e\ [n]$}}}};",
         rf"\node[{stV}] (b2) at (0,-3.8) {{\textbf{{Bob}} déchiffre avec $d$ :\\\mbox{{$c^d \equiv m\ [n]$}}}};",
         r"\draw[flN] (b1) -- (a1);", r"\draw[flV] (a1) -- (b2);",
         r"\node[anchor=west,text=otMuted,inner sep=1.5pt] at (0.12,-0.95) {\menu clé publique $(n, e)$};",
         r"\node[anchor=west,text=otMuted,inner sep=1.5pt] at (0.12,-2.85) {\menu message chiffré $c$};",
         r"\node[noteO,anchor=north] at (0,-4.6) {un espion voit $n$, $e$ et $c$,\\mais ne connaît ni $p$, ni $q$, ni $d$};"]
    return tikz("\n".join(L))


FIGURES["n12_rsa"] = _n12()
