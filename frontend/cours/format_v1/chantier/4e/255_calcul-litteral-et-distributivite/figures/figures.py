# -*- coding: utf-8 -*-
"""Figures de la notion 255 (4e : calcul littéral et distributivité), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Modèles d'aire (rectangles découpés), programmes de calcul, allumettes,
piscine, carré magique, boîte, rectangle et carré. Éléments de réponse des
corrigés en vert foncé (otGreenDark).
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  boite/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,
    minimum height=.66cm,inner sep=3.5pt,text=otInk,align=center},
  fleche/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
  titreP/.style={text=otNavy,font=\bfseries},
  allum/.style={otOrange!65!black,line width=2.6pt,line cap=round},
  allumO/.style={otOrange,line width=2.6pt,line cap=round},
  allumV/.style={otGreenDark,line width=2.6pt,line cap=round},
  allumV2/.style={otGreen,line width=2.6pt,line cap=round},
  tete/.style={fill=otRed},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},
  pli/.style={otMuted,line width=.6pt,dash pattern=on 3pt off 2pt},
}
"""

VERT = "otGreenDark"
FILL = {"bleu": "otSky", "orange": "otOrange!16", "vert": "otGreen!16", "mix": "otSky!40!otOrange!14"}


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


# ===================================================================== modèle d'aire
def aires(cols, rows, cellules=None, couleurs=None, cell_col="otInk", col_txt=None, row_txt=None,
          x0=0.0, y0=0.0, cotes_haut=True, cotes_gauche=True, total=None):
    """Grand rectangle découpé.
    cols = [(largeur_cm, étiquette)] de gauche à droite ; rows = [(hauteur_cm, étiquette)] de haut en bas.
    cellules[i][j] : texte de la case (ligne i, colonne j) ou None.
    total = (étiquette_haut, étiquette_gauche) : une seule cote par côté (énoncé non découpé)."""
    W = sum(w for w, _ in cols)
    H = sum(h for h, _ in rows)
    L = []
    y = y0 + H
    for i, (h, _) in enumerate(rows):
        x = x0
        for j, (w, _) in enumerate(cols):
            c = couleurs[i][j] if couleurs else "otSky"
            L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);"
                     % (c, f(x), f(y - h), f(x + w), f(y)))
            if cellules and cellules[i][j]:
                L.append(r"\node[text=%s] at (%s,%s) {%s};" % (cell_col, f(x + w / 2), f(y - h / 2), cellules[i][j]))
            x += w
        y -= h
    if total:
        th, tg = total
        if th:
            L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 + .04), f(y0 + H + .3), f(x0 + W - .04), f(y0 + H + .3)))
            L.append(r"\node[anchor=south,text=otInk] at (%s,%s) {%s};" % (f(x0 + W / 2), f(y0 + H + .36), th))
        if tg:
            L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 - .3), f(y0 + H - .04), f(x0 - .3), f(y0 + .04)))
            L.append(r"\node[anchor=east,text=otInk] at (%s,%s) {%s};" % (f(x0 - .38), f(y0 + H / 2), tg))
        return L
    if cotes_haut:
        x = x0
        for j, (w, lab) in enumerate(cols):
            col = col_txt[j] if col_txt else "otInk"
            L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x + .04), f(y0 + H + .3), f(x + w - .04), f(y0 + H + .3)))
            L.append(r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (col, f(x + w / 2), f(y0 + H + .36), lab))
            x += w
    if cotes_gauche:
        y = y0 + H
        for i, (h, lab) in enumerate(rows):
            col = row_txt[i] if row_txt else "otInk"
            L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 - .3), f(y - .04), f(x0 - .3), f(y - h + .04)))
            L.append(r"\node[anchor=east,text=%s] at (%s,%s) {%s};" % (col, f(x0 - .38), f(y - h / 2), lab))
            y -= h
    return L


def tikz(lignes):
    return "\n".join([r"\begin{tikzpicture}"] + lignes + [r"\end{tikzpicture}"])


def rect_cote(x0, y0, W, H, fond, haut, cote_v, nom=None):
    """Rectangle non découpé, avec une cote en haut et une cote verticale à gauche."""
    L = [r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x0), f(y0), f(x0 + W), f(y0 + H)),
         r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 + .04), f(y0 + H + .3), f(x0 + W - .04), f(y0 + H + .3)),
         r"\node[anchor=south,text=otInk] at (%s,%s) {%s};" % (f(x0 + W / 2), f(y0 + H + .36), haut),
         r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 - .3), f(y0 + H - .04), f(x0 - .3), f(y0 + .04)),
         r"\node[anchor=east,text=otInk] at (%s,%s) {%s};" % (f(x0 - .38), f(y0 + H / 2), cote_v)]
    if nom:
        L.append(r"\node[text=otNavy,font=\bfseries] at (%s,%s) {%s};" % (f(x0 + W / 2), f(y0 + H / 2), nom))
    return L


QUATRE = [[FILL["bleu"], FILL["orange"]], [FILL["vert"], FILL["mix"]]]
DEUX = [[FILL["bleu"], FILL["orange"]]]
UNI4 = [[FILL["bleu"], FILL["bleu"]], [FILL["bleu"], FILL["bleu"]]]
UNI2 = [[FILL["bleu"], FILL["bleu"]]]

FIGURES = {}

# ---------------------------------------------------------------- cours et fiche
FIGURES["c_simple"] = tikz(aires([(3.4, "$a$"), (2.0, "$b$")], [(1.6, "$k$")],
                                 [["$ka$", "$kb$"]], DEUX))
FIGURES["c_double"] = tikz(aires([(3.2, "$c$"), (1.9, "$d$")], [(2.2, "$a$"), (1.3, "$b$")],
                                 [["$ac$", "$ad$"], ["$bc$", "$bd$"]], QUATRE))


# ===================================================================== programmes de calcul
def programme(etapes, expressions=None, titre=None, x0=0.0, largeur=4.2, nom="p", ecart=.42):
    """Programme vertical : boîtes reliées par des flèches de longueur constante ;
    expressions (en vert) à droite de chaque boîte."""
    L = []
    for k, e in enumerate(etapes):
        if k == 0:
            L.append(r"\node[boite,minimum width=%scm] (%s0) at (%s,0) {%s};" % (f(largeur), nom, f(x0), e))
        else:
            L.append(r"\node[boite,minimum width=%scm,below=%scm of %s%d] (%s%d) {%s};"
                     % (f(largeur), f(ecart), nom, k - 1, nom, k, e))
            L.append(r"\draw[fleche] (%s%d.south) -- (%s%d.north);" % (nom, k - 1, nom, k))
        if expressions and expressions[k]:
            L.append(r"\node[anchor=west,text=%s] at ($(%s%d.east)+(.3,0)$) {%s};" % (VERT, nom, k, expressions[k]))
    if titre:
        L.append(r"\node[titreP,anchor=south] at ($(%s0.north)+(0,.12)$) {%s};" % (nom, titre))
    return L


FIGURES["c_programme"] = tikz(programme(
    ["Choisir un nombre", "Ajouter $7$", "Multiplier par $2$", r"Soustraire le double\\du nombre de départ"],
    ["$x$", "$x + 7$", "$2(x + 7)$", "$2(x + 7) - 2x$"], largeur=3.6))

# ---------------------------------------------------------------- 2588 : programmes A et B
ETAPES_A = ["Choisir un nombre", "Ajouter $3$", "Multiplier par $2$", "Soustraire $6$"]
ETAPES_B = ["Choisir un nombre", "Multiplier par $4$", r"Soustraire le nombre\\de départ",
            r"Soustraire encore\\le nombre de départ"]
FIGURES["ex2588_enonce"] = tikz(programme(ETAPES_A, titre="Programme A", nom="a", largeur=3.6, ecart=.62)
                                + programme(ETAPES_B, titre="Programme B", nom="b", x0=4.1, largeur=3.6, ecart=.42))
FIGURES["ex2588_A"] = tikz(programme(ETAPES_A, ["$x$", "$x + 3$", "$2(x + 3)$", "$2(x + 3) - 6$"],
                                     titre="Programme A", nom="a", largeur=3.4))
FIGURES["ex2588_B"] = tikz(programme(ETAPES_B, ["$x$", "$4x$", "$4x - x$", "$4x - x - x$"],
                                     titre="Programme B", nom="b", largeur=3.4))

# ---------------------------------------------------------------- 2595 : tour de magie
ETAPES_M = ["Choisir un nombre entier", "Calculer son carré", r"Retirer le carré\\du nombre qui le précède",
            "Annoncer le résultat"]
FIGURES["ex2595_enonce"] = tikz(programme(ETAPES_M, largeur=4.4))
FIGURES["ex2595_corrige"] = tikz(programme(ETAPES_M, ["$n$", "$n^2$", "$n^2 - (n - 1)^2$", "$2n - 1$"], largeur=4.2))

# ---------------------------------------------------------------- 2599 : affirmation 5
ETAPES_V = ["Choisir un nombre", "Multiplier par $4$", "Ajouter $10$", "Diviser par $2$",
            r"Soustraire le nombre\\de départ"]
FIGURES["ex2599_enonce"] = tikz(programme(ETAPES_V, largeur=4.0))
FIGURES["ex2599_corrige"] = tikz(programme(ETAPES_V, ["$x$", "$4x$", "$4x + 10$", "$2x + 5$", "$x + 5$"],
                                           largeur=3.6))


# ===================================================================== 2582 : allumettes
def allumette(x1, y1, x2, y2, style="allum"):
    """Allumette de (x1,y1) à (x2,y2) ; tête rouge à l'arrivée."""
    return [r"\draw[%s] (%s,%s) -- (%s,%s);" % (style, f(x1), f(y1), f(x2), f(y2)),
            r"\fill[tete] (%s,%s) circle (2.3pt);" % (f(x2), f(y2))]


def rangee(nb, s, x0=0.0, styles=None):
    """nb carrés de côté s ; styles = (première verticale, style du carré k).
    Les allumettes s'arrêtent avant les coins (écart g) : les têtes ne se touchent pas."""
    L = []
    g = .13
    st0 = styles[0] if styles else "allum"
    L += allumette(x0, g, x0, s - g, st0)
    for k in range(nb):
        st = styles[1](k) if styles else "allum"
        a, b = x0 + k * s, x0 + (k + 1) * s
        L += allumette(a + g, s, b - g, s, st)
        L += allumette(a + g, 0, b - g, 0, st)
        L += allumette(b, g, b, s - g, st)
    return L


def allumettes_enonce():
    s = .9
    L = []
    x = 0.0
    for nb, lab in ((1, "1 carré"), (2, "2 carrés"), (3, "3 carrés")):
        L += rangee(nb, s, x)
        L.append(r"\node[petit,anchor=north] at (%s,-.25) {%s};" % (f(x + nb * s / 2), lab))
        x += nb * s + 1.0
    return tikz(L)


def allumettes_corrige():
    s = 1.25
    L = rangee(3, s, 0.0, ("allumO", lambda k: "allumV" if k % 2 == 0 else "allumV2"))
    L.append(r"\node[text=otOrange!85!black,anchor=east] at (-.22,%s) {$1$};" % f(s / 2))
    for k in range(3):
        L.append(r"\node[text=%s,anchor=north] at (%s,-.22) {$3$};" % (VERT, f((k + .5) * s)))
    L.append(r"\node[text=%s,anchor=north] at (%s,-.95) {$1 + 3 \times 3 = 10$ allumettes};" % (VERT, f(1.5 * s)))
    return tikz(L)


FIGURES["ex2582_enonce"] = allumettes_enonce()
FIGURES["ex2582_corrige"] = allumettes_corrige()

# ===================================================================== modèles d'aire des exercices
# 2583 : 3(x + 4)
FIGURES["ex2583_enonce"] = tikz(aires([(3.4, "$x$"), (2.0, "$4$")], [(1.6, "$3$")], couleurs=UNI2))
FIGURES["ex2583_corrige"] = tikz(aires([(3.4, "$x$"), (2.0, "$4$")], [(1.6, "$3$")],
                                       [["$3x$", "$12$"]], DEUX, cell_col=VERT))
# 2584 : 5x + 15 = 5(x + 3)
FIGURES["ex2584_enonce"] = tikz(aires([(3.4, "?"), (1.7, "?")], [(1.6, "$5$")],
                                      [["$5x$", "$15$"]], DEUX))
FIGURES["ex2584_corrige"] = tikz(aires([(3.4, "$x$"), (1.7, "$3$")], [(1.6, "$5$")],
                                       [["$5x$", "$15$"]], DEUX, col_txt=[VERT, VERT]))
# 2586 : (x + 3)(x + 2)
FIGURES["ex2586_enonce"] = tikz(aires([(3.0, "$x$"), (1.6, "$3$")], [(3.0, "$x$"), (1.1, "$2$")], couleurs=UNI4))
FIGURES["ex2586_corrige"] = tikz(aires([(3.0, "$x$"), (1.6, "$3$")], [(3.0, "$x$"), (1.1, "$2$")],
                                       [["$x^2$", "$3x$"], ["$2x$", "$6$"]], QUATRE, cell_col=VERT))
# 2587 : rectangle 2x + 3 sur x
FIGURES["ex2587_enonce"] = tikz(rect_cote(0, 0, 5.0, 1.8, "otSky", "$2x + 3$", "$x$"))
FIGURES["ex2587_corrige"] = tikz(aires([(3.6, "$2x$"), (1.4, "$3$")], [(1.8, "$x$")],
                                       [["$2x^2$", "$3x$"]], DEUX, cell_col=VERT))
# 2589 : (x + 4)(x + 1)
FIGURES["ex2589_corrige"] = tikz(aires([(3.0, "$x$"), (1.9, "$4$")], [(3.0, "$x$"), (0.8, "$1$")],
                                       [["$x^2$", "$4x$"], ["$x$", "$4$"]], QUATRE, cell_col=VERT))
# 2596 : 21 × 32 = (20 + 1)(30 + 2)
FIGURES["ex2596_corrige"] = tikz(aires([(3.6, "$30$"), (1.1, "$2$")], [(2.3, "$20$"), (0.8, "$1$")],
                                       [["$600$", "$40$"], ["$30$", "$2$"]], QUATRE, cell_col=VERT))


# ---------------------------------------------------------------- 2598 : rectangle A et carré B
def deux_figures():
    """Énoncé : rectangle A (x + 5 sur x + 1) et carré B (côté x + 3), à la même échelle."""
    X, u = 1.15, .4                     # x en cm, une unité en cm
    xB = X + 5 * u + 1.45
    S = X + 3 * u
    L = rect_cote(0, 0, X + 5 * u, X + u, "otSky", "$x + 5$", "$x + 1$", "$A$")
    L += rect_cote(xB, 0, S, S, "otOrange!16", "$x + 3$", "$x + 3$", "$B$")
    return tikz(L)


FIGURES["ex2598_enonce"] = deux_figures()


def une_figure(nom, cols, rows, cellules):
    """Corrigé de 2598 : une figure découpée par question (plus lisible sur téléphone)."""
    L = aires(cols, rows, cellules, QUATRE, cell_col=VERT)
    W = sum(w for w, _ in cols)
    L.append(r"\node[titreP,anchor=north] at (%s,-.18) {%s};" % (f(W / 2), nom))
    return tikz(L)


XC, UC = 2.0, .6
FIGURES["ex2598_A"] = une_figure("Rectangle $A$", [(XC, "$x$"), (5 * UC, "$5$")], [(XC, "$x$"), (UC, "$1$")],
                                 [["$x^2$", "$5x$"], ["$x$", "$5$"]])
FIGURES["ex2598_B"] = une_figure("Carré $B$", [(XC, "$x$"), (3 * UC, "$3$")], [(XC, "$x$"), (3 * UC, "$3$")],
                                 [["$x^2$", "$3x$"], ["$3x$", "$9$"]])


# ===================================================================== 2593 : piscine
def piscine(corrige):
    m, Lb, lb = .7, 3.9, 1.95           # margelle, longueur 2x, largeur x (cm)
    W, H = Lb + 2 * m, lb + 2 * m
    L = []
    if corrige:
        for (x, y) in ((0, 0), (m + Lb, 0), (0, m + lb), (m + Lb, m + lb)):
            L.append(r"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.7pt] (%s,%s) rectangle (%s,%s);"
                     % (f(x), f(y), f(x + m), f(y + m)))
            L.append(r"\node[text=otOrange!75!black] at (%s,%s) {$1$};" % (f(x + m / 2), f(y + m / 2)))
        for (x, y, w, h, lab) in ((m, 0, Lb, m, "$2x$"), (m, m + lb, Lb, m, "$2x$"),
                                  (0, m, m, lb, "$x$"), (m + Lb, m, m, lb, "$x$")):
            L.append(r"\filldraw[fill=otGreen!18,draw=otGreenDark,line width=.7pt] (%s,%s) rectangle (%s,%s);"
                     % (f(x), f(y), f(x + w), f(y + h)))
            L.append(r"\node[text=%s] at (%s,%s) {%s};" % (VERT, f(x + w / 2), f(y + h / 2), lab))
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(m), f(m), f(m + Lb), f(m + lb)))
        L.append(r"\node[text=otNavy,align=center] at (%s,%s) {bassin};" % (f(W / 2), f(H / 2 + .3)))
        L.append(r"\node[text=%s,align=center] at (%s,%s) {$6x + 4$};" % (VERT, f(W / 2), f(H / 2 - .3)))
    else:
        L.append(r"\filldraw[fill=otOrange!16,draw=otOrange!85!black,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(m), f(m), f(m + Lb), f(m + lb)))
        L.append(r"\node[text=otNavy] at (%s,%s) {bassin};" % (f(W / 2), f(H / 2)))
        L.append(r"\node[text=otOrange!75!black] at (%s,%s) {margelle};" % (f(W / 2), f(m / 2)))
    # cotes extérieures : 2x (en haut, sur la longueur du bassin), x (à gauche), 1 m (à droite)
    L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(m), f(H + .3), f(m + Lb), f(H + .3)))
    L.append(r"\draw[guide] (%s,%s) -- (%s,%s);" % (f(m), f(m + lb), f(m), f(H + .42)))
    L.append(r"\draw[guide] (%s,%s) -- (%s,%s);" % (f(m + Lb), f(m + lb), f(m + Lb), f(H + .42)))
    L.append(r"\node[anchor=south,text=otInk] at (%s,%s) {$2x$};" % (f(m + Lb / 2), f(H + .36)))
    L.append(r"\draw[cote] (-.3,%s) -- (-.3,%s);" % (f(m), f(m + lb)))
    L.append(r"\draw[guide] (%s,%s) -- (-.42,%s);" % (f(m), f(m), f(m)))
    L.append(r"\draw[guide] (%s,%s) -- (-.42,%s);" % (f(m), f(m + lb), f(m + lb)))
    L.append(r"\node[anchor=east,text=otInk] at (-.38,%s) {$x$};" % f(m + lb / 2))
    L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(W + .3), f(0), f(W + .3), f(m)))
    L.append(r"\node[anchor=west,text=otInk] at (%s,%s) {$1$ m};" % (f(W + .38), f(m / 2)))
    return tikz(L)


FIGURES["ex2593_enonce"] = piscine(False)
FIGURES["ex2593_corrige"] = piscine(True)


# ===================================================================== 2594 : carré magique
def carre_magique(cases, couleur):
    w, h = 1.65, .95
    L = []
    for i, ligne in enumerate(cases):
        for j, t in enumerate(ligne):
            L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);"
                     % ("otSky" if (i + j) % 2 == 0 else "white", f(j * w), f(-i * h), f((j + 1) * w), f(-(i + 1) * h)))
            L.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleur, f((j + .5) * w), f(-(i + .5) * h), t))
    L.append(r"\draw[otNavy,line width=1.3pt] (0,0) rectangle (%s,%s);" % (f(3 * w), f(-3 * h)))
    return tikz(L)


FIGURES["ex2594_enonce"] = carre_magique([["$x - 3$", "$x + 2$", "$x + 1$"],
                                          ["$x + 4$", "$x$", "$x - 4$"],
                                          ["$x - 1$", "$x - 2$", "$x + 3$"]], "otInk")
FIGURES["ex2594_corrige"] = carre_magique([["$2$", "$7$", "$6$"], ["$9$", "$5$", "$1$"], ["$4$", "$3$", "$8$"]], VERT)


# ===================================================================== 2597 : boîte sans couvercle
def boite(corrige):
    u = .2                               # 1 cm réel = 0,2 cm
    W, H, c = 30 * u, 20 * u, 3 * u
    L = [r"\filldraw[fill=otSky!60,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(W), f(H))]
    for (x, y) in ((0, 0), (W - c, 0), (0, H - c), (W - c, H - c)):
        L.append(r"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.7pt] (%s,%s) rectangle (%s,%s);"
                 % (f(x), f(y), f(x + c), f(y + c)))
    # plis (contour du fond)
    L.append(r"\draw[pli] (%s,%s) rectangle (%s,%s);" % (f(c), f(c), f(W - c), f(H - c)))
    L.append(r"\node[text=otNavy] at (%s,%s) {fond};" % (f(W / 2), f(H / 2)))
    # côté x d'un carré découpé (en haut à gauche)
    L.append(r"\draw[cote] (.03,%s) -- (%s,%s);" % (f(H + .3), f(c - .03), f(H + .3)))
    L.append(r"\node[anchor=south,text=otOrange!75!black] at (%s,%s) {$x$};" % (f(c / 2), f(H + .36)))
    if corrige:
        L.append(r"\draw[cote] (%s,-.32) -- (%s,-.32);" % (f(c + .03), f(W - c - .03)))
        L.append(r"\draw[guide] (%s,%s) -- (%s,-.44);" % (f(c), f(c), f(c)))
        L.append(r"\draw[guide] (%s,%s) -- (%s,-.44);" % (f(W - c), f(c), f(W - c)))
        L.append(r"\node[anchor=north,text=%s] at (%s,-.38) {$30 - 2x$};" % (VERT, f(W / 2)))
        L.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(W + .32), f(c + .03), f(W + .32), f(H - c - .03)))
        L.append(r"\draw[guide] (%s,%s) -- (%s,%s);" % (f(W - c), f(c), f(W + .44), f(c)))
        L.append(r"\draw[guide] (%s,%s) -- (%s,%s);" % (f(W - c), f(H - c), f(W + .44), f(H - c)))
        L.append(r"\node[anchor=west,text=%s] at (%s,%s) {$20 - 2x$};" % (VERT, f(W + .4), f(H / 2)))
    else:
        L.append(r"\draw[cote] (.03,-.32) -- (%s,-.32);" % f(W - .03))
        L.append(r"\node[anchor=north,text=otInk] at (%s,-.38) {$30$ cm};" % f(W / 2))
        L.append(r"\draw[cote] (%s,.03) -- (%s,%s);" % (f(W + .32), f(W + .32), f(H - .03)))
        L.append(r"\node[anchor=west,text=otInk] at (%s,%s) {$20$ cm};" % (f(W + .4), f(H / 2)))
    return tikz(L)


FIGURES["ex2597_enonce"] = boite(False)
FIGURES["ex2597_corrige"] = boite(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
# ---------------------------------------------------------------- reprise des schémas (17/11)
def factoriser_cours():
    L = aires([(3.4, "$2x$"), (1.9, "$7$")], [(1.5, "$3$")], [["$6x$", "$21$"]], DEUX,
              col_txt=[VERT, VERT], row_txt=[VERT])
    L.append(r"\node[anchor=north west,text=otInk,align=left] at (-.6,-.2) {on connaît les aires $6x$ et $21$ ;\\on cherche la hauteur commune $3$ et les largeurs :\\\textcolor{otGreenDark}{$6x + 21 = 3(2x + 7)$}};")
    return tikz(L)


def carre_somme_x():
    L = aires([(2.6, "$x$"), (1.3, "$3$")], [(2.6, "$x$"), (1.3, "$3$")],
              [["$x^2$", "$3x$"], ["$3x$", "$9$"]], QUATRE, cell_col="otInk")
    L.append(r"\node[anchor=west,text=otInk,align=left] at (4.3,1.95) {$(x + 3)^2$ : carré de côté $x + 3$\\[3pt]$= x^2 + 3x + 3x + 9$\\$= x^2 + 6x + 9$\\[3pt]\textcolor{otOrange!85!black}{$x^2 + 9$ oublie les deux rectangles $3x$}};")
    return tikz(L)


def consecutifs():
    u = .55
    L = []
    rows = [("$n$", 0), ("$n + 1$", 1), ("$n + 2$", 2)]
    for i, (lab, k) in enumerate(rows):
        y = -i * .8
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y), f(4 * u), f(y + .5)))
        L.append(r"\node[text=otInk] at (%s,%s) {$n$};" % (f(2 * u), f(y + .25)))
        for j in range(k):
            x = 4 * u + j * u
            fond = "otOrange!35" if (i == 2 and j == 1) else "otGreen!30"
            bord = "otOrange!85!black" if (i == 2 and j == 1) else "otGreenDark"
            L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(x), f(y), f(x + u), f(y + .5)))
            L.append(r"\node[text=otInk] at (%s,%s) {$1$};" % (f(x + u / 2), f(y + .25)))
        L.append(r"\node[anchor=east,text=otNavy] at (-.15,%s) {%s};" % (f(y + .25), lab))
    L.append(r"\draw[otOrange!85!black,dashed,line width=.8pt] (%s,.05) rectangle (%s,.45);" % (f(4 * u + .03), f(5 * u - .03)))
    L.append(r"\draw[otOrange!85!black,line width=.8pt,-{Stealth[length=2mm]}] (%s,-1.35) to[out=20,in=-20] (%s,.0);" % (f(6 * u + .1), f(5 * u + .05)))
    L.append(r"\node[anchor=west,text=otOrange!85!black] at (%s,-.65) {on déplace ce $1$};" % f(6 * u + .45))
    L.append(r"\node[anchor=north west,text=otGreenDark,align=left] at (-1.2,-1.85) {chaque ligne devient $n + 1$ : la somme vaut $3(n + 1)$,\\un multiple de $3$};")
    return tikz(L)


def carre_n1():
    L = aires([(2.8, "$n$"), (.9, "$1$")], [(2.8, "$n$"), (.9, "$1$")],
              [["$n^2$", "$n$"], ["$n$", "$1$"]],
              [[FILL["bleu"], FILL["bleu"]], [FILL["orange"], FILL["orange"]]], cell_col="otInk")
    L.append(r"\node[anchor=north west,text=otInk,align=left] at (-.7,-.25) {\textcolor{otNavy}{en bleu : $n$ lignes de $n + 1$, soit $n(n + 1)$}\\[3pt]\textcolor{otOrange!85!black}{en orange : une ligne de $n + 1$}\\[3pt]\textcolor{otGreenDark}{ensemble : le carré de côté $n + 1$}\\\textcolor{otGreenDark}{$n(n + 1) + (n + 1) = (n + 1)^2$}};")
    return tikz(L)


FIGURES["cours_factoriser"] = factoriser_cours()
FIGURES["ex2585_q1_corrige"] = carre_somme_x()
FIGURES["ex2592_q2_corrige"] = consecutifs()
FIGURES["ex2592_q6_corrige"] = carre_n1()


# ================================================================== TRANSITION TEXTE -> IMAGES (30/11)
PREAMBULE_EXTRA += r"""
\tikzset{pt/.style={font=\otRegular\fontsize{8.5}{10}\selectfont}}
"""
ORANGE = "otOrange!85!black"


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *corps, r"\end{tikzpicture}"])


def _pile(etapes, notes=(), dy=1.15):
    s = []
    for i, (e, c) in enumerate(etapes):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};"
                 % (c, VERT if c == VERT else "otInk", i, f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[fleche] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if i < len(notes) and notes[i]:
            s.append(r"\node[anchor=west,text=%s,pt] at (.25,%s) {%s};" % (ORANGE, f(-dy * i - dy / 2), notes[i]))
    return _tz(*s)


def _boite(nom, x, y, t, c="otNavy", fond="otSky"):
    return r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (%s) at (%s,%s) {%s};" % (
        c, fond, VERT if c == VERT else "otInk", nom, f(x), f(y), t)


def _chaine(lignes, dx=2.55):
    """lignes : [(valeurs, libellés des flèches, note)] ; la dernière valeur de chaque ligne en vert."""
    s = []
    for k, (vals, lib, note) in enumerate(lignes):
        y = -1.25 * k
        for i, v in enumerate(vals):
            der = i == len(vals) - 1
            s.append(_boite("c%d%d" % (k, i), i * dx, y, "$%s$" % v, VERT if der else "otNavy", "white" if der else "otSky"))
        for i in range(len(vals) - 1):
            s.append(r"\draw[fleche] (c%d%d.east) -- node[above,pt,text=otMuted,inner sep=3pt] {%s} (c%d%d.west);" % (k, i, lib[i], k, i + 1))
        if note:
            s.append(r"\node[anchor=west,text=%s] at ([xshift=8pt]c%d%d.east) {%s};" % (VERT, k, len(vals) - 1, note))
    return _tz(*s)


def _arcs(fac, termes, resultat, note=None):
    """Distributivité : des flèches du facteur vers chaque terme de la parenthèse."""
    s = [r"\node[inner sep=1pt,font=\large] (F) at (0,0) {$%s$};" % fac,
         r"\node[inner sep=1pt,font=\large,right=1pt of F] (o) {$($};"]
    prev = "o"
    for i, t in enumerate(termes):
        s.append(r"\node[inner sep=1pt,font=\large,right=%s of %s] (t%d) {$%s$};" % ("1pt" if i == 0 else "3pt", prev, i, t))
        prev = "t%d" % i
    s.append(r"\node[inner sep=1pt,font=\large,right=1pt of %s] (c) {$)$};" % prev)
    for i in range(len(termes)):
        s.append(r"\draw[%s,line width=.8pt,-{Stealth[length=1.8mm]}] ([yshift=3pt]F.north) to[bend left=%d] ([yshift=3pt]t%d.north);"
                 % (ORANGE, 50 + 8 * i, i))
    s.append(r"\node[anchor=west,text=%s,font=\large,inner sep=1pt] at ([xshift=8pt]c.east) {$= %s$};" % (VERT, resultat))
    if note:
        s.append(r"\node[anchor=north west,text=%s,pt] at ([yshift=-8pt]F.south west) {%s};" % (ORANGE, note))
    return _tz(*s)


def _facteur(termes, resultat, note=None):
    """Factorisation : chaque terme écrit comme un produit, le facteur commun encadré en vert."""
    s, prev = [], None
    for i, (sg, k, r) in enumerate(termes):
        if sg:
            s.append(r"\node[inner sep=1pt,font=\large,right=5pt of %s] (s%d) {$%s$};" % (prev, i, sg))
            prev = "s%d" % i
        if prev is None:
            s.append(r"\node[draw=%s,line width=.8pt,rounded corners=2pt,inner sep=2.5pt,font=\large,text=%s,anchor=west] (k%d) at (0,0) {$%s$};"
                     % (VERT, VERT, i, k))
        else:
            s.append(r"\node[draw=%s,line width=.8pt,rounded corners=2pt,inner sep=2.5pt,font=\large,text=%s,right=5pt of %s] (k%d) {$%s$};"
                     % (VERT, VERT, prev, i, k))
        s.append(r"\node[inner sep=1pt,font=\large,right=1pt of k%d] (r%d) {${}\times %s$};" % (i, i, r))
        prev = "r%d" % i
    s.append(r"\node[anchor=west,text=%s,font=\large,inner sep=1pt] at ([xshift=8pt]%s.east) {$= %s$};" % (VERT, prev, resultat))
    if note:
        s.append(r"\node[anchor=north west,text=%s,pt] at (0,-.55) {%s};" % (ORANGE, note))
    return _tz(*s)


def _grille(lignes, colonnes, cellules, resultat, note=None, w=1.45, w0=1.0, h=.62):
    """Tableau des produits (double distributivité) : chaque terme de gauche multiplie chaque terme du haut."""
    nl, nc = len(lignes), len(colonnes)
    W, H = w0 + nc * w, (nl + 1) * h
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(-h)),
         r"\fill[otSky] (0,%s) rectangle (%s,%s);" % (f(-h), f(w0), f(-H)),
         r"\node[text=otMuted] at (%s,%s) {$\times$};" % (f(w0 / 2), f(-h / 2))]
    for j, c in enumerate(colonnes):
        s.append(r"\node[text=otNavy] at (%s,%s) {$%s$};" % (f(w0 + (j + .5) * w), f(-h / 2), c))
    for i, l in enumerate(lignes):
        s.append(r"\node[text=otNavy] at (%s,%s) {$%s$};" % (f(w0 / 2), f(-(i + 1.5) * h), l))
        for j in range(nc):
            s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (VERT, f(w0 + (j + .5) * w), f(-(i + 1.5) * h), cellules[i][j]))
    for i in range(1, nl + 1):
        s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(W), f(-i * h)))
    for j in range(nc):
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,0) -- (%s,%s);" % (f(w0 + j * w), f(w0 + j * w), f(-H)))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(-H)))
    s.append(r"\node[anchor=north west,text=%s] at (0,%s) {%s};" % (VERT, f(-H - .2), resultat))
    if note:
        s.append(r"\node[anchor=north west,text=%s,pt] at (0,%s) {%s};" % (ORANGE, f(-H - .75), note))
    return _tz(*s)


def _tri(familles, resultat):
    """Réduire : on range les termes par nature, puis on additionne chaque colonne."""
    s = []
    nmax = max(len(t) for _, t, _, _ in familles)
    y = -.6 - .62 * nmax - .02
    for j, (titre, termes, somme, fond) in enumerate(familles):
        x = j * 2.4
        s.append(r"\node[text=otMuted,pt] at (%s,0) {%s};" % (f(x), titre))
        for i, t in enumerate(termes):
            s.append(r"\node[draw=otNavy,fill=%s,line width=.7pt,rounded corners=2pt,minimum width=1.3cm,inner sep=3pt] at (%s,%s) {$%s$};"
                     % (fond, f(x), f(-.6 - .62 * i), t))
        s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(x - .75), f(y), f(x + .75), f(y)))
        s.append(r"\node[anchor=north,text=%s] at (%s,%s) {$%s$};" % (VERT, f(x), f(y - .08), somme))
    s.append(r"\node[anchor=north west,text=%s] at (-.75,%s) {%s};" % (VERT, f(y - .75), resultat))
    return _tz(*s)


def _barres_x(groupes, labels):
    """Barres de longueur x : 3 barres + 5 barres = 8 barres."""
    bw, bh, gap = .24, 1.0, .08
    x, s = 0.0, []
    for g, (n, lab) in enumerate(zip(groupes, labels)):
        der = g == len(groupes) - 1
        x0 = x
        for k in range(n):
            s.append(r"\filldraw[fill=%s,draw=%s,line width=.6pt] (%s,0) rectangle (%s,%s);"
                     % ("otGreen!25" if der else "otSky", VERT if der else "otNavy", f(x), f(x + bw), f(bh)))
            x += bw + gap
        x -= gap
        s.append(r"\node[anchor=north,text=%s] at (%s,-.1) {%s};" % (VERT if der else "otInk", f((x0 + x) / 2), lab))
        if not der:
            s.append(r"\node[text=otInk,font=\large] at (%s,%s) {$%s$};" % (f(x + .35), f(bh / 2), "=" if g == len(groupes) - 2 else "+"))
            x += .7
    s.append(r"\node[anchor=north west,text=otMuted,pt] at (0,-.62) {une barre représente $x$};")
    return _tz(*s)


def _deux_valeurs(g, d, xval, vg, vd, egal, conclusion):
    s = [_boite("g", 0, 0, "$%s$" % g), _boite("d", 3.9, 0, "$%s$" % d),
         _boite("vg", 0, -1.4, "$%s$" % vg, "otNavy", "white"), _boite("vd", 3.9, -1.4, "$%s$" % vd, "otNavy", "white"),
         r"\draw[fleche] (g.south) -- (vg.north);", r"\draw[fleche] (d.south) -- (vd.north);",
         r"\node[text=otMuted,pt] at ($(vg.east)!.5!(vd.west)+(0,.72)$) {pour $%s$};" % xval,
         r"\node[text=%s,font=\Large] at ($(vg.east)!.5!(vd.west)$) {$%s$};" % ((VERT, "=") if egal else (ORANGE, r"\neq")),
         r"\node[anchor=north,text=%s] at ($(vg.south)!.5!(vd.south)+(0,-.22)$) {%s};" % (VERT, conclusion)]
    return _tz(*s)


# ---------------------------------------------------------------- 2579
FIGURES["tr2579_q3"] = _chaine([(["x", "2x", "2x + 3"], [r"$\times 2$", "$+3$"], "dernière : $+3$")])
FIGURES["tr2579_q4"] = _barres_x([1, 3, 4], ["$x$", "$3x$", "$4x$"])
FIGURES["tr2579_q6"] = _tz(_chaine([(["x", "x - 2", "4(x - 2)"], ["$-2$", r"$\times 4$"], "un produit"),
                                    (["x", "4x", "4x - 2"], [r"$\times 4$", "$-2$"], "une différence")]).replace(
                               r"\begin{tikzpicture}[line cap=round,line join=round]", "").replace(r"\end{tikzpicture}", ""),
                           r"\node[anchor=north west,text=%s] at (-.4,-1.95) {pour $x = 0$ : $-8 \neq -2$, elles ne sont pas égales};" % ORANGE)

# ---------------------------------------------------------------- 2580
FIGURES["tr2580_q2"] = _pile([(r"$A = 3 \times (-1)^2 - 2 \times (-1) + 5$", "otNavy"), (r"$A = 3 \times 1 + 2 + 5$", "otNavy"), (r"$A = 10$", VERT)],
                             [r"$(-1)^2 = 1$ et $-2 \times (-1) = +2$", r"on additionne"])
FIGURES["tr2580_q5"] = _tz(_boite("a", 0, 0, r"$2x - 1 = -7$"), r"\node[font=\large] at (1.55,0) {$\times$};",
                           _boite("b", 3.0, 0, r"$x + 3 = 0$", VERT, "white"),
                           r"\node[anchor=west,text=%s,font=\large] at ([xshift=8pt]b.east) {$= 0$};" % VERT,
                           r"\node[anchor=north west,text=%s,pt] at (-.95,-.55) {pour $x = -3$, un facteur est nul : le produit est nul};" % ORANGE)
FIGURES["tr2580_q6"] = _pile([(r"Léo : $3 \times 4 - 4 + 5 = 13$", ORANGE), (r"$3 \times 4 - 2 \times (-2) + 5 = 21$", VERT)],
                             [r"$-2 \times (-2) = +4$, et non $-4$"])

# ---------------------------------------------------------------- 2581
FIGURES["tr2581_q1"] = _barres_x([3, 5, 8], ["$3x$", "$5x$", "$8x$"])
FIGURES["tr2581_q2"] = _tri([("termes en $a$", ["7a", "+3a"], "10a", "otSky"), ("nombres", ["-2", "+9"], "+7", "otOrange!16")],
                            r"$7a - 2 + 3a + 9 = 10a + 7$")
FIGURES["tr2581_q3"] = _tri([("termes en $x^2$", ["4x^2", "-x^2"], "3x^2", "otGreen!16"), ("termes en $x$", ["+3x", "+x"], "+4x", "otSky")],
                            r"$4x^2 + 3x - x^2 + x = 3x^2 + 4x$")


def _somme_produit():
    s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (0,0) rectangle (1.6,.32);",
         r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (1.6,0) rectangle (3.2,.32);",
         r"\node[anchor=south,text=otInk] at (.8,.38) {$x$};", r"\node[anchor=south,text=otInk] at (2.4,.38) {$x$};",
         r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otMuted,line width=.6pt] (0,-.12) -- (3.2,-.12);",
         r"\node[anchor=north,text=otInk] at (1.6,-.3) {$x + x = 2x$};",
         r"\filldraw[fill=otGreen!25,draw=%s,line width=.8pt] (4.2,-.7) rectangle (5.8,.9);" % VERT,
         r"\node[anchor=south,text=otInk] at (5.0,.95) {$x$};", r"\node[anchor=east,text=otInk] at (4.12,.1) {$x$};",
         r"\node[anchor=north,text=%s] at (5.0,-.78) {$x \times x = x^2$};" % VERT,
         r"\node[anchor=north west,text=%s,pt] at (0,-1.35) {pour $x = 5$ : $5 + 5 = 10$, mais $5 \times 5 = 25$};" % ORANGE]
    return _tz(*s)


FIGURES["tr2581_q6"] = _somme_produit()

# ---------------------------------------------------------------- 2582 à 2584
FIGURES["tr2582_q5"] = _pile([(r"$3n + 1 = 61$", "otNavy"), (r"$3n = 60$", "otNavy"), (r"$n = 20$ carrés", VERT)],
                             [r"on retire $1$", r"on divise par $3$"])
FIGURES["tr2583_q3"] = _arcs("-2", ["x", r"-6"], "-2x + 12", r"$(-2) \times (-6) = +12$")
FIGURES["tr2583_q5"] = _arcs("-", ["3x", r"-7"], "-3x + 7", r"le « $-$ » change le signe de chaque terme")
FIGURES["tr2584_q2"] = _facteur([("", "6", "2a"), ("-", "6", "3")], "6(2a - 3)", r"$6$ : le plus grand facteur commun de $12$ et $18$")
FIGURES["tr2584_q4"] = _facteur([("", "3x", "x"), ("-", "3x", "2")], "3x(x - 2)", r"facteur commun : $3x$ (un nombre et une lettre)")

# ---------------------------------------------------------------- 2586, 2588
FIGURES["tr2586_q3"] = _grille(["x", "-3"], ["x", "+5"], [["x^2", "5x"], ["-3x", "-15"]],
                               r"$(x - 3)(x + 5) = x^2 + 2x - 15$", r"$-3 \times 5 = -15$ : un seul signe moins")
FIGURES["tr2586_q6"] = _deux_valeurs("(x + 3)(x + 2)", "x^2 + 5x + 6", "x = 10", r"13 \times 12 = 156", "100 + 50 + 6 = 156", True,
                                     r"même valeur : le développement est cohérent")
FIGURES["tr2588_q6"] = tikz(programme(["Choisir un nombre", r"Multiplier par la somme\\de ce nombre et de $2$",
                                       r"Soustraire le carré\\du nombre de départ"],
                                      ["$x$", "$x(x + 2)$", "$x^2 + 2x - x^2 = 2x$"], largeur=4.2))

# ---------------------------------------------------------------- 2589, 2590, 2591
FIGURES["tr2589_q2"] = _arcs("4", ["x", r"+6"], "4x + 24", r"le $4$ multiplie aussi $6$")
FIGURES["tr2589_q3"] = _arcs("-", ["2x", r"-9"], "-2x + 9", r"le « $-$ » change aussi le signe de $-9$")
FIGURES["tr2589_q6"] = _facteur([("", "5", "2x"), ("-", "5", "3")], "5(2x - 3)", r"$5(2x + 3)$ donnerait $10x + 15$")
FIGURES["tr2590_q4"] = _arcs("-3", ["2", r"-x"], "-6 + 3x", r"$(-3) \times (-x) = +3x$")
FIGURES["tr2590_q6"] = _grille(["x", "+1"], ["x", "-1"], [["x^2", "-x"], ["x", "-1"]],
                               r"$(x + 1)(x - 1) = x^2 - 1$, donc $F = x^2 - 1 - x^2 = -1$")
FIGURES["tr2591_q4"] = _grille(["2x", "-1"], ["x", "+4"], [["2x^2", "8x"], ["-x", "-4"]], r"$E = 2x^2 + 7x - 4$")


def _associe():
    gauche = [r"$A = 2(3x + 4)$", r"$B = (x + 2)(x + 5)$", r"$C = 3x(x + 2)$", r"$D = 5 - 2(x - 1)$", r"$E = (2x - 1)(x + 4)$"]
    droite = [r"$6x + 8$", r"$3x^2 + 6x$", r"$7 - 2x$", r"$2x^2 + 7x - 4$", r"$x^2 + 7x + 10$", r"$6x + 4$"]
    liens = {0: 0, 1: 4, 2: 1, 3: 2, 4: 3}
    s = []
    for i, t in enumerate(gauche):
        s.append(r"\node[draw=otNavy,fill=otSky,line width=.7pt,rounded corners=2pt,inner sep=3pt,anchor=east] (g%d) at (3.0,%s) {%s};" % (i, f(-.7 * i), t))
    for j, t in enumerate(droite):
        reste = j == 5
        s.append(r"\node[draw=%s,line width=.7pt,rounded corners=2pt,inner sep=3pt,anchor=west,text=%s] (d%d) at (4.7,%s) {%s};"
                 % (ORANGE if reste else VERT, ORANGE if reste else VERT, j, f(-.7 * j), t))
    for i, j in liens.items():
        s.append(r"\draw[%s,line width=.8pt] (g%d.east) -- (d%d.west);" % (VERT, i, j))
    s.append(r"\node[anchor=west,text=%s,pt] at ([xshift=6pt]d5.east) {en trop};" % ORANGE)
    return _tz(*s)


FIGURES["tr2591_q5"] = _associe()

# ---------------------------------------------------------------- 2593, 2595, 2596, 2597, 2598, 2599
FIGURES["tr2593_q2"] = _grille(["2x", "+2"], ["x", "+2"], [["2x^2", "4x"], ["2x", "4"]], r"$(2x + 2)(x + 2) = 2x^2 + 6x + 4$")
FIGURES["tr2595_q2"] = _grille(["n", "-1"], ["n", "-1"], [["n^2", "-n"], ["-n", "+1"]], r"$(n - 1)^2 = n^2 - 2n + 1$",
                               r"$(-1) \times (-1) = +1$")
FIGURES["tr2595_q4"] = _chaine([(["25", "26", "13"], ["$+1$", "$: 2$"], "nombre choisi : $13$")])
FIGURES["tr2596_q1"] = tikz(aires([(3.6, "$100$"), (.9, "$1$")], [(1.3, "$37$")], [[r"$3\,700$", "$37$"]], DEUX, cell_col=VERT)
                            + [r"\node[anchor=west,text=%s] at (4.9,.65) {$3\,700 + 37 = 3\,737$};" % VERT])
FIGURES["tr2596_q3"] = tikz(aires([(1.5, "$23$"), (3.8, "$77$")], [(1.2, "$17$")], [[r"$17 \times 23$", r"$17 \times 77$"]], DEUX)
                            + [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otMuted,line width=.6pt] (0,-.12) -- (5.3,-.12);",
                               r"\node[anchor=north,text=%s] at (2.65,-.3) {$17 \times (23 + 77) = 17 \times 100 = 1\,700$};" % VERT])
FIGURES["tr2597_q5"] = _grille(["30", "-2x"], ["20", "-2x"], [["600", "-60x"], ["-40x", "4x^2"]], r"$F = 4x^2 - 100x + 600$",
                               r"$(-2x) \times (-2x) = +4x^2$", w=1.5)
FIGURES["tr2598_q6"] = _pile([(r"$(x^2 + 6x + 9) - (x^2 + 6x + 5)$", "otNavy"), (r"$x^2 + 6x + 9 - x^2 - 6x - 5$", "otNavy"),
                              (r"$= 4$ cm² de plus pour $B$", VERT)],
                             [r"le « $-$ » change chaque signe", r"on réduit"])
FIGURES["tr2599_q1"] = _pile([(r"$2 \times (-3)^2 - 5 \times (-3)$", "otNavy"), (r"$2 \times 9 + 15$", "otNavy"), (r"$33 \neq 3$ : affirmation fausse", VERT)],
                             [r"$(-3)^2 = 9$", r"$-5 \times (-3) = +15$"])


def _neuf():
    s = [r"\node[anchor=west,text=otInk] at (-.2,.75) {$2 + 3 + 4 = 9$};"]
    for k in range(9):
        c = "otNavy" if k < 6 else ORANGE
        s.append(r"\fill[%s] (%s,0) circle (.11);" % (c, f(k * .36)))
    s += [r"\draw[%s,line width=.8pt,rounded corners=4pt] (-.22,-.24) rectangle (%s,.24);" % (VERT, f(5 * .36 + .22)),
          r"\node[anchor=north,text=%s,pt] at (%s,-.3) {un groupe de $6$};" % (VERT, f(2.5 * .36)),
          r"\node[anchor=west,text=%s,pt] at (%s,0) {reste $3$};" % (ORANGE, f(8 * .36 + .25)),
          r"\node[anchor=north west,text=%s] at (-.2,-.95) {$9$ n'est pas un multiple de $6$ : affirmation fausse};" % VERT]
    return _tz(*s)


FIGURES["tr2599_q6"] = _neuf()


# ---------------------------------------------------------------- énoncés
def _machine():
    return _tz(_boite("a", 0, 0, "$x$"), _boite("b", 3.85, 0, r"$A = 3x^2 - 2x + 5$"), _boite("c", 6.75, 0, "?", "otNavy", "white"),
               r"\draw[fleche] (a.east) -- node[above,pt,text=otMuted,inner sep=3pt] {on remplace} (b.west);",
               r"\draw[fleche] (b.east) -- (c.west);",
               r"\node[anchor=north,text=otMuted,pt] at (0,-.45) {$2$ ; $-1$ ; $0$ ; $0{,}5$};")


def _tuiles():
    s = [r"\filldraw[fill=otGreen!25,draw=otNavy,line width=.7pt] (0,0) rectangle (1,1);",
         r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (1.8,0) rectangle (2.06,1);",
         r"\filldraw[fill=otOrange!22,draw=otNavy,line width=.7pt] (2.86,0) rectangle (3.12,.26);",
         r"\node[anchor=north,text=otInk] at (.5,-.1) {$x^2$};", r"\node[anchor=north,text=otInk] at (1.93,-.1) {$x$};",
         r"\node[anchor=north,text=otInk] at (2.99,-.1) {$1$};",
         r"\node[anchor=north west,text=otMuted,pt] at (-.1,-.6) {on ne regroupe que des termes de même nature};"]
    return _tz(*s)


def _copie():
    eqs = [r"5x + 3 = 8x", r"4(x + 6) = 4x + 6", r"-(2x - 9) = -2x - 9", r"2x \times 4x = 8x", r"(x + 4)(x + 1) = x^2 + 4", r"10x - 15 = 5(2x + 3)"]
    s = [r"\filldraw[fill=otSky!40,draw=otNavy!60,line width=.6pt,rounded corners=3pt] (-.3,.45) rectangle (5.4,-3.95);",
         r"\node[anchor=west,text=otNavy,pt] at (-.1,.15) {copie de Tom};"]
    for k, e in enumerate(eqs):
        y = -.42 - .6 * k
        s.append(r"\node[anchor=west,text=otInk] at (0,%s) {%d. $%s$};" % (f(y), k + 1, e))
        s.append(r"\node[text=%s,font=\bfseries] at (5.0,%s) {$\times$};" % (ORANGE, f(y)))
    return _tz(*s)


def _points_consecutifs():
    s = []
    for i, n in enumerate((7, 8, 9)):
        y = -.45 * i
        s.append(r"\node[anchor=east,text=otNavy] at (-.25,%s) {$%d$};" % (f(y), n))
        for k in range(n):
            s.append(r"\fill[otNavy] (%s,%s) circle (.09);" % (f(k * .3), f(y)))
    s.append(r"\node[anchor=north west,text=otMuted,pt] at (-.5,-1.2) {trois entiers consécutifs : $7$, $8$ et $9$};")
    return _tz(*s)


FIGURES["tr_en2580"] = _machine()
FIGURES["tr_en2581"] = _tuiles()
FIGURES["tr_en2589"] = _copie()
FIGURES["tr_en2592"] = _points_consecutifs()

# ---------------------------------------------------------------- cours
FIGURES["tr_cours_traduire"] = _chaine([(["x", "3x", "3x - 5"], [r"$\times 3$", "$-5$"], "une différence"),
                                        (["x", "x - 5", "3(x - 5)"], ["$-5$", r"$\times 3$"], "un produit")])
FIGURES["tr_cours_reduire"] = _tri([("termes en $x^2$", ["2x^2"], "2x^2", "otGreen!16"), ("termes en $x$", ["6x", "-9x"], "-3x", "otSky"),
                                    ("nombres", ["-4", "+7"], "+3", "otOrange!16")], r"$A = 2x^2 - 3x + 3$")
FIGURES["tr_cours_arcs"] = _arcs("-3", ["2x", r"-5"], "-6x + 15", r"$(-3) \times (-5) = +15$")
FIGURES["tr_cours_quatre"] = _grille(["3x", "+2"], ["x", "-4"], [["3x^2", "-12x"], ["2x", "-8"]], r"$C = 3x^2 - 12x + 2x - 8 = 3x^2 - 10x - 8$")
FIGURES["tr_cours_contre"] = _deux_valeurs("(x + 2)^2", "x^2 + 4", "x = 1", "9", "5", False, r"un contre-exemple : l'égalité est fausse")
