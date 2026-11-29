# -*- coding: utf-8 -*-
"""Figures de la notion 236 (3e : calcul littéral), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  boite/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,
    minimum width=3.3cm,minimum height=.62cm,inner sep=3pt,text=otInk,align=center},
  fleche/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
}
"""

COULEURS = ["otSky", "otGreen!16", "otOrange!16", "otSky!60!otGreen!20"]


def f(x):
    """Nombre décimal pour TikZ (point décimal, 3 chiffres)."""
    return f"{x:.3f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------ rectangles d'aires
def aires(cols, rows, cellules=None, couleurs=None, cell_col="otInk"):
    """Grand rectangle découpé : cols = [(largeur_cm, étiquette)], rows = [(hauteur_cm, étiquette)]
    (de haut en bas). cellules[i][j] = texte de la case (ligne i, colonne j) ou None."""
    W = sum(w for w, _ in cols)
    H = sum(h for h, _ in rows)
    L = [r"\begin{tikzpicture}"]
    y = H
    for i, (h, _) in enumerate(rows):
        x = 0.0
        for j, (w, _) in enumerate(cols):
            c = couleurs[i][j] if couleurs else COULEURS[(i + j) % 2]
            L.append(rf"\filldraw[fill={c},draw=otNavy,line width=.8pt] ({f(x)},{f(y-h)}) rectangle ({f(x+w)},{f(y)});")
            if cellules and cellules[i][j]:
                L.append(rf"\node[text={cell_col}] at ({f(x+w/2)},{f(y-h/2)}) {{{cellules[i][j]}}};")
            x += w
        y -= h
    # cotes horizontales (au-dessus)
    x = 0.0
    for (w, lab) in cols:
        L.append(rf"\draw[cote] ({f(x+0.04)},{f(H+0.3)}) -- ({f(x+w-0.04)},{f(H+0.3)});")
        L.append(rf"\node[anchor=south,text=otInk] at ({f(x+w/2)},{f(H+0.36)}) {{{lab}}};")
        x += w
    # cotes verticales (à gauche)
    y = H
    for (h, lab) in rows:
        L.append(rf"\draw[cote] (-0.3,{f(y-0.04)}) -- (-0.3,{f(y-h+0.04)});")
        L.append(rf"\node[anchor=east,text=otInk] at (-0.38,{f(y-h/2)}) {{{lab}}};")
        y -= h
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ programmes de calcul
def programme(titre, etapes, expressions=None, x0=0.0):
    """Programme vertical : boîtes reliées par des flèches ; expressions (en vert) à droite."""
    L = []
    L.append(rf"\node[anchor=south,text=otNavy,font=\bfseries] at ({f(x0)},0.15) {{{titre}}};")
    dy = 1.05
    for k, e in enumerate(etapes):
        L.append(rf"\node[boite] (b{titre[-1]}{k}) at ({f(x0)},{f(-k*dy)}) {{{e}}};")
        if k:
            L.append(rf"\draw[fleche] (b{titre[-1]}{k-1}.south) -- (b{titre[-1]}{k}.north);")
        if expressions and expressions[k]:
            L.append(rf"\node[anchor=west,text=otGreenDark] at ($(b{titre[-1]}{k}.east)+(.25,0)$) {{{expressions[k]}}};")
    return L


def programmes_AB():
    L = [r"\begin{tikzpicture}"]
    L += programme("Programme A", ["Choisir un nombre", "Ajouter $5$", "Multiplier par $4$", "Soustraire $8$"], x0=0)
    L += programme("Programme B", ["Choisir un nombre", "Multiplier par $4$", "Ajouter $12$"], x0=4.1)
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


def programme_cours():
    L = [r"\begin{tikzpicture}"]
    L += programme("Programme de calcul",["Choisir un nombre", "Ajouter $4$", "Multiplier par $3$",
                                   "Retirer le triple\\\\du nombre de départ"],
                   ["$x$", "$x + 4$", "$3(x + 4)$", "$3(x + 4) - 3x$"])
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------ bordure (exercice 2175)
def bordure(corrige):
    b, c = 0.8, 2.8               # largeur de la bordure, côté du petit carré (cm)
    T = c + 2 * b
    L = [r"\begin{tikzpicture}"]
    if corrige:
        # coins (orange) et bandes (vert)
        for (x, y) in ((0, 0), (b + c, 0), (0, b + c), (b + c, b + c)):
            L.append(rf"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.7pt] ({f(x)},{f(y)}) rectangle ({f(x+b)},{f(y+b)});")
        for (x, y, w, h) in ((b, 0, c, b), (b, b + c, c, b), (0, b, b, c), (b + c, b, b, c)):
            L.append(rf"\filldraw[fill=otGreen!18,draw=otGreenDark,line width=.7pt] ({f(x)},{f(y)}) rectangle ({f(x+w)},{f(y+h)});")
        L.append(rf"\node[text=otGreenDark] at ({f(b+c/2)},{f(b/2)}) {{$2x$}};")
        L.append(rf"\node[text=otGreenDark] at ({f(b+c/2)},{f(T-b/2)}) {{$2x$}};")
        L.append(rf"\node[text=otGreenDark] at ({f(b/2)},{f(b+c/2)}) {{$2x$}};")
        L.append(rf"\node[text=otGreenDark] at ({f(T-b/2)},{f(b+c/2)}) {{$2x$}};")
        for (x, y) in ((0, 0), (b + c, 0), (0, b + c), (b + c, b + c)):
            L.append(rf"\node[text=otOrange!75!black] at ({f(x+b/2)},{f(y+b/2)}) {{$4$}};")
        L.append(rf"\fill[white] ({f(b)},{f(b)}) rectangle ({f(b+c)},{f(b+c)});")
        L.append(rf"\draw[otNavy,line width=.9pt] ({f(b)},{f(b)}) rectangle ({f(b+c)},{f(b+c)});")
        L.append(rf"\node[text=otGreenDark,align=center] at ({f(T/2)},{f(T/2)}) {{$4 \times 2x + 4 \times 4$\\$= 8x + 16$}};")
    else:
        L.append(rf"\filldraw[fill=otOrange!16,draw=otOrange!85!black,line width=.9pt] (0,0) rectangle ({f(T)},{f(T)});")
        L.append(rf"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] ({f(b)},{f(b)}) rectangle ({f(b+c)},{f(b+c)});")
        L.append(rf"\node[text=otOrange!75!black] at ({f(T/2)},{f(b/2)}) {{bordure}};")
    # cotes : x (sous le petit carré, dans la bordure ? non : à l'extérieur, en bas) et 2 cm (à droite)
    L.append(rf"\draw[cote] ({f(b)},-0.3) -- ({f(b+c)},-0.3);")
    L.append(rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(b)},-0.4) -- ({f(b)},{f(b)});")
    L.append(rf"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(b+c)},-0.4) -- ({f(b+c)},{f(b)});")
    L.append(rf"\node[anchor=north,text=otInk] at ({f(b+c/2)},-0.36) {{$x$}};")
    L.append(rf"\draw[cote] ({f(T+0.3)},{f(b+c)}) -- ({f(T+0.3)},{f(T)});")
    L.append(rf"\node[anchor=west,text=otInk] at ({f(T+0.38)},{f(b+c+b/2)}) {{$2$ cm}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES = {
    # cours : k(a + b) = ka + kb
    "distributivite_simple": aires([(3.4, "$a$"), (2.0, "$b$")], [(1.6, "$k$")],
                                   [["$k \\times a$", "$k \\times b$"]],
                                   couleurs=[["otSky", "otOrange!16"]]),
    # cours et fiche : (a + b)(c + d)
    "double_distributivite": aires([(3.2, "$a$"), (1.9, "$b$")], [(2.2, "$c$"), (1.3, "$d$")],
                                   [["$ac$", "$bc$"], ["$ad$", "$bd$"]],
                                   couleurs=[["otSky", "otOrange!16"], ["otGreen!16", "otSky!40!otOrange!14"]]),
    # cours : (a + b)^2
    "carre_somme": aires([(3.0, "$a$"), (1.5, "$b$")], [(3.0, "$a$"), (1.5, "$b$")],
                         [["$a^2$", "$ab$"], ["$ab$", "$b^2$"]],
                         couleurs=[["otSky", "otOrange!16"], ["otOrange!16", "otGreen!16"]]),
    "programme_cours": programme_cours(),
    # exercice 2198 : (x + 6)^2
    "carre_x6": aires([(3.0, "$x$"), (1.8, "$6$")], [(3.0, "$x$"), (1.8, "$6$")],
                      [["$x^2$", "$6x$"], ["$6x$", "$36$"]],
                      couleurs=[["otSky", "otGreen!16"], ["otGreen!16", "otOrange!16"]],
                      cell_col="otGreenDark"),
    # exercice 2199 : (2x + 3)(x + 5)
    "rectangle_enonce": aires([(3.6, "$2x$"), (1.5, "$3$")], [(1.8, "$x$"), (2.3, "$5$")],
                              couleurs=[["otSky", "otSky"], ["otSky", "otSky"]]),
    "rectangle_corrige": aires([(3.6, "$2x$"), (1.5, "$3$")], [(1.8, "$x$"), (2.3, "$5$")],
                               [["$2x^2$", "$3x$"], ["$10x$", "$15$"]],
                               couleurs=[["otSky", "otOrange!16"], ["otGreen!16", "otSky!40!otOrange!14"]],
                               cell_col="otGreenDark"),
    "programmes_AB": programmes_AB(),
    "bordure_enonce": bordure(False),
    "bordure_corrige": bordure(True),
}


# ------------------------------------------------------------------ reprise des schémas (17/11)
def factoriser_aires():
    """6x² − 9x = 3x(2x − 3) : rectangle 3x sur 2x dont on enlève une bande 3x sur 3 (soustraction)."""
    W, b, H = 5.0, 1.8, 1.6
    L = [r"\begin{tikzpicture}"]
    L.append(rf"\fill[otSky] (0,0) rectangle ({f(W-b)},{f(H)});")
    L.append(rf"\fill[otOrange!16] ({f(W-b)},0) rectangle ({f(W)},{f(H)});")
    L.append(rf"\draw[otNavy,line width=.8pt,dashed] ({f(W-b)},0) -- ({f(W-b)},{f(H)});")
    L.append(rf"\draw[otNavy,line width=.8pt] (0,0) rectangle ({f(W)},{f(H)});")
    L.append(rf"\node[text=otGreenDark] at ({f((W-b)/2)},{f(H/2)}) {{$6x^2 - 9x$}};")
    L.append(rf"\node[text=otOrange!80!black,align=center] at ({f(W-b/2)},{f(H/2)}) {{on enlève\\$9x$}};")
    # cotes : 2x au-dessus, 2x − 3 et 3 au-dessous, 3x à gauche
    L.append(rf"\draw[cote] (0.04,{f(H+0.3)}) -- ({f(W-0.04)},{f(H+0.3)});")
    L.append(rf"\node[anchor=south,text=otInk] at ({f(W/2)},{f(H+0.36)}) {{$2x$}};")
    L.append(rf"\draw[cote] (0.04,-0.3) -- ({f(W-b-0.04)},-0.3);")
    L.append(rf"\node[anchor=north,text=otGreenDark] at ({f((W-b)/2)},-0.36) {{$2x - 3$}};")
    L.append(rf"\draw[cote] ({f(W-b+0.04)},-0.3) -- ({f(W-0.04)},-0.3);")
    L.append(rf"\node[anchor=north,text=otInk] at ({f(W-b/2)},-0.36) {{$3$}};")
    L.append(rf"\draw[cote] (-0.3,{f(H-0.04)}) -- (-0.3,0.04);")
    L.append(rf"\node[anchor=east,text=otInk] at (-0.38,{f(H/2)}) {{$3x$}};")
    L.append(r"\node[anchor=north west,text=otInk,align=left] at (-0.9,-1.0) {grand rectangle : $3x \times 2x = 6x^2$ ;"
             r"\\bande enlevée : $3x \times 3 = 9x$ ;"
             r"\\il reste \textcolor{otGreenDark}{$6x^2 - 9x = 3x(2x - 3)$}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["cours_factoriser"] = factoriser_aires()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def diff_carres():
    """(x + 3)² − x² = 3x + 3x + 9 : grand carré x + 3, petit carré x dans le coin."""
    t = aires([(3.0, "$x$"), (1.3, "$3$")], [(1.3, "$3$"), (3.0, "$x$")],
              [["$3x$", "$9$"], [r"\textcolor{otInk}{$x^2$}", "$3x$"]],
              couleurs=[["otGreen!16", "otOrange!16"], ["white", "otGreen!16"]],
              cell_col="otGreenDark")
    note = (r"\node[anchor=north west,text=otInk,align=left] at (-0.9,-0.25) {partie en couleur :"
            r"\\\textcolor{otGreenDark}{$(x + 3)^2 - x^2 = 3x + 3x + 9 = 6x + 9$}};")
    return t.replace(r"\end{tikzpicture}", note + "\n" + r"\end{tikzpicture}")


FIGURES["diff_carres"] = diff_carres()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"
TYPES = {"x2": ("otSky", "otNavy"), "x": ("otOrange!18", ORANGE), "n": ("otGreen!18", "otGreenDark"), "0": ("otMuted!15", "otMuted")}


def _quad(x0, y0, cols, rows, cells=None, couleurs=None, cell_col="otInk", cotes=True):
    """Rectangle découpé (comme aires) placé en (x0, y0) = coin bas-gauche ; renvoie une liste de commandes."""
    W = sum(w for w, _ in cols)
    H = sum(h for h, _ in rows)
    s = []
    y = y0 + H
    for i, (h, _) in enumerate(rows):
        x = x0
        for j, (w, _) in enumerate(cols):
            c = couleurs[i][j] if couleurs else "otSky"
            s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y - h), f(x + w), f(y)))
            if cells and cells[i][j]:
                s.append(r"\node[text=%s] at (%s,%s) {%s};" % (cell_col, f(x + w / 2), f(y - h / 2), cells[i][j]))
            x += w
        y -= h
    if cotes:
        x = x0
        for w, lab in cols:
            if lab:
                s.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x + .04), f(y0 + H + .3), f(x + w - .04), f(y0 + H + .3)))
                s.append(r"\node[anchor=south,text=otInk] at (%s,%s) {%s};" % (f(x + w / 2), f(y0 + H + .36), lab))
            x += w
        y = y0 + H
        for h, lab in rows:
            if lab:
                s.append(r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 - .3), f(y - .04), f(x0 - .3), f(y - h + .04)))
                s.append(r"\node[anchor=east,text=otInk] at (%s,%s) {%s};" % (f(x0 - .38), f(y - h / 2), lab))
            y -= h
    return s


def _jetons(termes, x0=0.0, y=0.0, g=.15, w=1.0):
    """termes = [(texte, type)] ; type parmi x2, x, n, 0 (barré/annulé)."""
    s = []
    for k, (t, ty) in enumerate(termes):
        fond, bord = TYPES[ty]
        s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,minimum width=%scm,minimum height=.62cm,text=%s] at (%s,%s) {%s};"
                 % (bord, fond, f(w), bord if ty != "x2" else "otInk", f(x0 + k * (w + g) + w / 2), f(y), t))
    return s


def _reduire(termes, groupes, resultat, w=1.0):
    """Jetons colorés par type, puis un regroupement par type, puis le résultat."""
    s = _jetons(termes, w=w)
    L = len(termes) * (w + .15) - .15
    for k, (t, ty) in enumerate(groupes):
        fond, bord = TYPES[ty]
        pos = "(0,-1.15)" if k == 0 else "($(g%d.east)+(.3,0)$)" % (k - 1)
        s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,text=%s,inner sep=4pt,anchor=west] (g%d) at %s {%s};" % (bord, fond, bord, k, pos, t))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-1.7) {%s};" % (f(L / 2), resultat))
    return _tz(*s)


def _diff_geo(la, lb, gauche, droite, a=2.6, b=1.0):
    """a² − b² = (a − b)(a + b) : carré privé d'un coin, découpé puis recollé en rectangle."""
    c = a - b
    s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(c), f(a)),
         r"\filldraw[fill=otOrange!20,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(c), f(a), f(c)),
         r"\draw[otMuted,line width=.7pt,dash pattern=on 3pt off 2pt] (%s,%s) rectangle (%s,%s);" % (f(c), f(c), f(a), f(a)),
         r"\draw[cote] (.04,-.3) -- (%s,-.3);" % f(a - .04), r"\node[anchor=north,text=otInk] at (%s,-.36) {%s};" % (f(a / 2), la),
         r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(a + .3), f(c + .04), f(a + .3), f(a - .04)),
         r"\node[anchor=west,text=otMuted] at (%s,%s) {%s};" % (f(a + .38), f(c + b / 2), lb),
         r"\node[anchor=north,text=otNavy] at (%s,-.95) {%s};" % (f(a / 2), gauche)]
    X = a + 1.9
    s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (%s,%s) -- (%s,%s);" % (f(a + .9), f(c / 2), f(X - .5), f(c / 2)))
    s += [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(X), f(X + a), f(c)),
          r"\filldraw[fill=otOrange!20,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(X + a), f(X + a + b), f(c)),
          r"\draw[cote] (%s,-.3) -- (%s,-.3);" % (f(X + .04), f(X + a + b - .04)),
          r"\node[anchor=north,text=otInk] at (%s,-.36) {%s $+$ %s};" % (f(X + (a + b) / 2), la, lb),
          r"\draw[cote] (%s,.04) -- (%s,%s);" % (f(X + a + b + .3), f(X + a + b + .3), f(c - .04)),
          r"\node[anchor=west,text=otInk] at (%s,%s) {%s $-$ %s};" % (f(X + a + b + .38), f(c / 2), la, lb),
          r"\node[anchor=north,text=otGreenDark] at (%s,-.95) {%s};" % (f(X + (a + b) / 2), droite)]
    return _tz(*s)


def _pile(etapes, ops, coul_fin="otGreenDark"):
    """Calcul en colonne : boîtes reliées par des flèches, opérations à droite des flèches."""
    s = []
    for i, e in enumerate(etapes):
        c = coul_fin if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};" % (c, c, i, f(-1.25 * i), e))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        s.append(r"\node[anchor=west,text=%s,font=%s] at (.2,%s) {%s};" % (ORANGE, PETIT, f(-1.25 * i - .62), o))
    return _tz(*s)


def _arcs(t1, t2, t3, t4, produits, resultat):
    """Double distributivité : (t1 t2)(t3 t4), quatre flèches et les quatre produits."""
    xs = [.55, 1.45, 2.95, 3.85]
    s = [r"\node[text=otInk] at (0,0) {$($};", r"\node[text=otInk] at (2.0,0) {$)$};",
         r"\node[text=otInk] at (2.4,0) {$($};", r"\node[text=otInk] at (4.4,0) {$)$};"]
    for k, t in enumerate((t1, t2, t3, t4)):
        s.append(r"\node[text=otInk] (t%d) at (%s,0) {%s};" % (k, f(xs[k]), t))
    for a, b, h, coul, cote in ((0, 2, 1.05, "otNavy", "north"), (0, 3, 1.5, "otNavy", "north"), (1, 2, 1.05, ORANGE, "south"), (1, 3, 1.5, ORANGE, "south")):
        sg = 1 if cote == "north" else -1
        s.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (t%d.%s) .. controls (%s,%s) and (%s,%s) .. (t%d.%s);"
                 % (coul, a, cote, f(xs[a]), f(sg * h), f(xs[b]), f(sg * h), b, cote))
    s.append(r"\node[anchor=west,text=otInk,align=left,font=%s] at (5.0,0) {%s};" % (PETIT, produits))
    s.append(r"\node[anchor=north,text=otGreenDark] at (3.6,-1.45) {%s};" % resultat)
    return _tz(*s)


def _arbre(x0, racine, gauche, droite, sous=None):
    """Arbre de calcul : la racine (dernière opération) en vert ; sous = (indice de l'enfant, op, a, b)."""
    s = [r"\node[circle,draw=otGreenDark,fill=otGreen!20,line width=.9pt,inner sep=2pt,text=otGreenDark] (r%s) at (%s,0) {$%s$};" % (f(x0).replace(".", "_"), f(x0), racine)]
    nid = "r" + f(x0).replace(".", "_")
    for k, (t, dx) in enumerate(((gauche, -.75), (droite, .75))):
        nom = nid + "c%d" % k
        if sous and sous[0] == k:
            s.append(r"\node[circle,draw=otNavy,line width=.7pt,inner sep=2pt,text=otNavy] (%s) at (%s,-1.0) {$%s$};" % (nom, f(x0 + dx), sous[1]))
            for j, (tt, ddx) in enumerate(((sous[2], -.45), (sous[3], .45))):
                s.append(r"\node[text=otInk] (%s%d) at (%s,-1.95) {$%s$};" % (nom, j, f(x0 + dx + ddx), tt))
                s.append(r"\draw[otMuted,line width=.6pt] (%s) -- (%s%d);" % (nom, nom, j))
        else:
            s.append(r"\node[text=otInk] (%s) at (%s,-1.0) {$%s$};" % (nom, f(x0 + dx), t))
        s.append(r"\draw[otMuted,line width=.6pt] (%s) -- (%s);" % (nid, nom))
    return s


def _tours(hauteurs, cube=.38, gap=.55, couleurs=None, x0=0.0):
    s = []
    for k, h in enumerate(hauteurs):
        x = x0 + k * (cube + gap)
        for j in range(h):
            c = couleurs[k][j] if couleurs else "otSky"
            s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(j * cube), f(x + cube), f((j + 1) * cube)))
    return s


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_reduire"] = _reduire([(r"$7x$", "x"), (r"$-4$", "n"), (r"$+3x^2$", "x2"), (r"$+9$", "n"), (r"$-2x$", "x")],
                                       [(r"$3x^2$", "x2"), (r"$7x - 2x = 5x$", "x"), (r"$-4 + 9 = 5$", "n")],
                                       r"$3x^2 + 5x + 5$ : on ne regroupe que des termes de même type", w=1.05)
FIGURES["tr_cours_diff"] = _diff_geo(r"$a$", r"$b$", r"$a^2 - b^2$", r"$(a + b)(a - b)$")
FIGURES["tr_cours_dev_fact"] = _tz(
    r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otInk] (p) at (0,0) {$3(x + 2)$};",
    r"\node[anchor=north,text=otNavy,font=%s] at (0,-.45) {un produit};" % PETIT,
    r"\node[draw=otGreenDark,fill=otGreen!15,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otInk] (s) at (5,0) {$3x + 6$};",
    r"\node[anchor=north,text=otGreenDark,font=%s] at (5,-.45) {une somme};" % PETIT,
    r"\draw[otNavy,line width=.8pt,-{Stealth[length=2.2mm]}] (p.north east) to[bend left=25] node[above,text=otNavy] {développer} (s.north west);",
    r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2.2mm]}] (s.south west) to[bend left=25] node[below,text=otGreenDark] {factoriser} (p.south east);")

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2160"] = _tz(
    r"\node[draw=otOrange!85!black,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otOrange!85!black] (e) at (0,0) {$x$};",
    r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=4pt,inner sep=7pt,text=otInk] (m) at (3.2,0) {$A = 2x^2 - 3x + 1$};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otGreenDark] (r) at (6.4,0) {?};",
    r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (e) -- (m);", r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (m) -- (r);",
    r"\node[anchor=north,text=otMuted,font=%s] at (3.2,-.6) {on remplace $x$ par un nombre, puis on calcule};" % PETIT)
FIGURES["tr_en2197"] = _tz(*(_jetons([(r"$7x$", "x"), (r"$-4$", "n"), (r"$+3x$", "x"), (r"$+9$", "n"), (r"$-2x$", "x")]) + [
    r"\node[anchor=north,text=otMuted,font=%s] at (2.6,-.55) {en orange : les termes en $x$ ; en vert : les nombres};" % PETIT]))
FIGURES["tr_en2163"] = _tz(*_quad(0, 0, [(2.6, r"$x$"), (1.6, r"$4$")], [(2.4, r"$x$"), (1.2, r"$2$")]))
FIGURES["tr_en2164"] = _tz(*(_quad(0, 0, [(2.8, ""), (1.5, "")], [(1.4, r"?")], [[r"$14x$", r"$21$"]], [["otSky", "otOrange!20"]]) + [
    r"\node[anchor=north,text=otMuted,font=%s] at (2.15,-.15) {deux rectangles de même hauteur};" % PETIT]))
FIGURES["tr_en2166"] = _tz(*_quad(0, 0, [(3.6, r"$3x$"), (2.0, r"$7$")], [(1.3, r"$4$")], couleurs=[["otSky", "otOrange!20"]]))
FIGURES["tr_en2167"] = FIGURES["tr_cours_diff"]
_s = _quad(0, 0, [(2.4, r"$x$"), (.8, r"$1$")], [(.8, r"$1$"), (2.4, r"$x$")])
_s += _quad(4.6, 0, [(2.4, r"$x$"), (1.6, r"$2$")], [(2.4, r"$x$")])
_s += [r"\node[anchor=north,text=otNavy] at (1.6,-.15) {$A = (x + 1)^2$};", r"\node[anchor=north,text=otNavy] at (6.6,-.15) {$B = x(x + 2)$};"]
FIGURES["tr_en2178"] = _tz(*_s)
FIGURES["tr_en2198"] = _tz(*_quad(0, 0, [(3.0, r"$x$"), (1.8, r"$6$")], [(3.0, r"$x$"), (1.8, r"$6$")]))
_s = _tours([4, 5, 6])
_s += [r"\node[anchor=north,text=otNavy] at (%s,-.1) {$%d$};" % (f(k * .93 + .19), v) for k, v in enumerate((4, 5, 6))]
_s.append(r"\node[anchor=west,text=otMuted,font=%s,align=left] at (3.0,1.1) {trois entiers\\consécutifs};" % PETIT)
FIGURES["tr_en2200"] = _tz(*_s)

# ---------------------------------------------------------------- corrigés
FIGURES["tr2160_q1"] = _pile([r"$A = 2x^2 - 3x + 1$", r"$A = 2 \times (-2)^2 - 3 \times (-2) + 1$", r"$A = 8 + 6 + 1 = 15$"],
                             [r"on remplace $x$ par $(-2)$", r"$(-2)^2 = 4$, puis les produits"])
FIGURES["tr2197_q1"] = _reduire([(r"$7x$", "x"), (r"$-4$", "n"), (r"$+3x$", "x"), (r"$+9$", "n"), (r"$-2x$", "x")],
                                [(r"$7x + 3x - 2x = 8x$", "x"), (r"$-4 + 9 = 5$", "n")], r"$8x + 5$")
_s = []
for _k in range(8):
    _s.append(r"\filldraw[fill=otOrange!20,draw=%s,line width=.6pt] (%s,0) rectangle (%s,1.4);" % (ORANGE, f(_k * .34), f(_k * .34 + .26)))
for _k in range(5):
    _s.append(r"\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.6pt] (%s,0) rectangle (%s,.26);" % (f(2.9 + _k * .34), f(2.9 + _k * .34 + .26)))
_s.append(r"\node[anchor=north,text=otInk] at (2.1,-.15) {$8x + 5$ : $8$ barres « $x$ » et $5$ unités};")
_s.append(r"\node[anchor=north,text=%s,align=center] at (2.1,-.75) {on ne peut pas les réunir en $13$ barres :\\pour $x = 2$, $8x + 5 = 21$ mais $13x = 26$};" % ORANGE)
FIGURES["tr2197_q5"] = _tz(*_s)
FIGURES["tr2162_q1"] = _tz(*(_jetons([(r"$4x$", "x"), (r"$-7$", "n")], x0=.6, y=0) + _jetons([(r"$-4x$", "x"), (r"$+7$", "n")], x0=.6, y=-1.5) + [
    r"\node[anchor=east,text=otInk] at (.5,0) {$-\big($};", r"\node[anchor=west,text=otInk] at (2.85,0) {$\big)$};",
    r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (1.1,-.35) -- (1.1,-1.15);",
    r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (2.25,-.35) -- (2.25,-1.15);",
    r"\node[anchor=west,text=%s,font=%s] at (3.3,-.75) {chaque terme change de signe};" % (ORANGE, PETIT)]))
FIGURES["tr2163_q1"] = _arcs(r"$3x$", r"$+2$", r"$x$", r"$-5$",
                             r"$3x \times x = 3x^2$\\$3x \times (-5) = -15x$\\$2 \times x = 2x$\\$2 \times (-5) = -10$",
                             r"$3x^2 - 15x + 2x - 10 = 3x^2 - 13x - 10$")
FIGURES["tr2163_q2"] = _tz(*(_quad(0, 0, [(2.6, r"$x$"), (1.6, r"$4$")], [(2.4, r"$x$"), (1.2, r"$2$")],
                                   [[r"$x^2$", r"$4x$"], [r"$2x$", r"$8$"]], [["otSky", "otOrange!20"], ["otOrange!20", "otGreen!20"]], "otGreenDark") + [
    r"\node[anchor=north,text=otGreenDark] at (2.1,-.15) {$x^2 + 4x + 2x + 8 = x^2 + 6x + 8$};"]))
FIGURES["tr2164_q1"] = _tz(*(_quad(0, 0, [(2.8, r"$2x$"), (1.5, r"$3$")], [(1.4, r"$7$")], [[r"$14x$", r"$21$"]], [["otSky", "otOrange!20"]], "otGreenDark") + [
    r"\node[anchor=north,text=otGreenDark] at (2.15,-.15) {$14x + 21 = 7 \times 2x + 7 \times 3 = 7(2x + 3)$};"]))
_s = _arbre(0, r"\times", "3", "", sous=(1, "+", "x", "2")) + _arbre(4.4, "+", "", "2", sous=(0, r"\times", "3", "x"))
_s += [r"\node[anchor=north,text=otGreenDark] at (0,-2.35) {$3(x + 2)$ : un produit};", r"\node[anchor=north,text=otGreenDark] at (4.4,-2.35) {$3x + 2$ : une somme};",
       r"\node[anchor=south,text=otMuted,font=%s] at (2.2,.4) {en vert : la dernière opération};" % PETIT]
FIGURES["tr2165_q1"] = _tz(*_s)
FIGURES["tr2166_q1"] = _tz(*(_quad(0, 0, [(3.6, r"$3x$"), (2.0, r"$7$")], [(1.3, r"$4$")], [[r"$12x$", r"$28$"]], [["otSky", "otOrange!20"]], "otGreenDark") + [
    r"\node[anchor=north,text=otGreenDark] at (2.8,-.15) {$4(3x + 7) = 12x + 28$};"]))
FIGURES["tr2166_q3"] = _tz(*(_quad(0, 0, [(2.6, r"$x$"), (2.0, r"$6$")], [(2.6, r"$x$")], [[r"$x^2$", r"$6x$"]], [["otSky", "otOrange!20"]], "otGreenDark") + [
    r"\node[anchor=north,text=otGreenDark] at (2.3,-.15) {$x(x + 6) = x^2 + 6x$};"]))
FIGURES["tr2167_q1"] = _diff_geo(r"$x$", r"$9$", r"$x^2 - 81 = x^2 - 9^2$", r"$(x + 9)(x - 9)$")
_s = _quad(0, 0, [(3.0, r"$x$"), (1.8, r"$6$")], [(3.0, r"$x$"), (1.8, r"$6$")],
           [[r"$x^2$", r"$6x$"], [r"$6x$", r"$36$"]], [["otSky", "otOrange!30"], ["otOrange!30", "otGreen!20"]], "otInk")
_s.append(r"\node[anchor=west,text=%s,align=left] at (5.2,2.4) {les deux rectangles $6x$\\sont oubliés dans\\$x^2 + 36$};" % ORANGE)
_s.append(r"\node[anchor=west,text=otGreenDark,align=left] at (5.2,.9) {$(x + 6)^2$\\$= x^2 + 12x + 36$};")
FIGURES["tr2198_q4"] = _tz(*_s)
FIGURES["tr2169_q1"] = _pile([r"$103 \times 97$", r"$(100 + 3)(100 - 3)$", r"$100^2 - 3^2 = 10\,000 - 9$", r"$9\,991$"],
                             [r"on écrit autour de $100$", r"$(a + b)(a - b) = a^2 - b^2$", r"on soustrait"])
FIGURES["tr2169_q5"] = _diff_geo(r"$55$", r"$45$", r"$55^2 - 45^2$", r"$(55 + 45)(55 - 45) = 100 \times 10 = 1\,000$", a=2.2, b=1.8)
_s = [r"\node[text=otInk] at (0,0) {$3x \times$};",
      r"\node[draw=%s,fill=otOrange!18,line width=.8pt,rounded corners=3pt,text=otInk] at (1.35,0) {$(x - 2)$};" % ORANGE,
      r"\node[text=otInk] at (2.55,0) {$+\ 5 \times$};",
      r"\node[draw=%s,fill=otOrange!18,line width=.8pt,rounded corners=3pt,text=otInk] at (3.85,0) {$(x - 2)$};" % ORANGE,
      r"\node[anchor=north,text=%s,font=%s] at (2.6,-.45) {le même facteur $(x - 2)$ dans les deux termes};" % (ORANGE, PETIT),
      r"\node[anchor=north,text=otGreenDark] at (2.6,-1.0) {$=$ \fcolorbox{otOrange!85!black}{otOrange!18}{$(x - 2)$}$\,(3x + 5)$};"]
FIGURES["tr2170_q1"] = _tz(*_s)
FIGURES["tr2172_q1"] = _arcs(r"$2x$", r"$+1$", r"$3x$", r"$-4$",
                             r"$2x \times 3x = 6x^2$\\$2x \times (-4) = -8x$\\$1 \times 3x = 3x$\\$1 \times (-4) = -4$",
                             r"$6x^2 - 8x + 3x - 4 = 6x^2 - 5x - 4$")
FIGURES["tr2172_q2"] = _tz(*(_jetons([(r"$6x^2$", "0"), (r"$-5x$", "x"), (r"$-4$", "n"), (r"$-6x^2$", "0")], w=1.1) + [
    r"\node[anchor=north,text=otMuted,font=%s] at (2.45,-.5) {$6x^2$ et $-6x^2$ s’annulent};" % PETIT,
    r"\node[anchor=north,text=otGreenDark] at (2.45,-1.0) {$E = -5x - 4$};"]))
FIGURES["tr2174_q3"] = _tz(*(programme("Programme A", ["Choisir un nombre", "Ajouter $5$", "Multiplier par $4$", "Soustraire $8$"],
                                       ["$x$", "$x + 5$", "$4(x + 5)$", "$4(x + 5) - 8$"]) + [
    r"\node[anchor=north west,text=otGreenDark] at (-1.65,-3.55) {programme B : $x \rightarrow 4x \rightarrow 4x + 12$};"]))
_s = []
for _k in range(4):
    _s.append(r"\fill[otNavy] (%s,.4) circle (3.5pt);" % f(_k * .45))
    _s.append(r"\fill[otNavy] (%s,0) circle (3.5pt);" % f(_k * .45))
    _s.append(r"\fill[otNavy] (%s,.4) circle (3.5pt);" % f(3.2 + _k * .45))
    _s.append(r"\fill[otNavy] (%s,0) circle (3.5pt);" % f(3.2 + _k * .45))
_s.append(r"\fill[%s] (%s,.2) circle (3.5pt);" % (ORANGE, f(3.2 + 4 * .45)))
_s += [r"\node[anchor=north,text=otNavy,align=center] at (.68,-.25) {pair : $2 \times 4$\\$2n$};",
       r"\node[anchor=north,text=%s,align=center] at (4.1,-.25) {impair : $2 \times 4 + 1$\\$2n + 1$};" % ORANGE]
FIGURES["tr2176_q2"] = _tz(*_s)
_s = _quad(0, 0, [(2.4, r"$x$"), (.8, r"$1$")], [(.8, r"$1$"), (2.4, r"$x$")], [[r"$x$", r"$1$"], [r"$x^2$", r"$x$"]],
           [["otOrange!20", "otGreen!35"], ["otSky", "otOrange!20"]], "otInk")
_s += _quad(4.6, 0, [(2.4, r"$x$"), (.8, r"$1$"), (.8, r"$1$")], [(2.4, r"$x$")], [[r"$x^2$", r"$x$", r"$x$"]], [["otSky", "otOrange!20", "otOrange!20"]], "otInk")
_s += [r"\node[anchor=north,text=otNavy] at (1.6,-.15) {$A = x^2 + 2x + 1$};", r"\node[anchor=north,text=otNavy] at (6.6,-.15) {$B = x^2 + 2x$};",
       r"\node[anchor=north,text=otGreenDark] at (4.1,-.75) {$A - B = 1$ : le petit carré vert};"]
FIGURES["tr2178_q3"] = _tz(*_s)
FIGURES["tr2179_q3"] = _tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,align=center,inner sep=6pt,text=otInk] at (0,0) {forme développée\\$x^2 + 6x - 16$\\[3pt]\textcolor{otGreenDark}{$x = 0$ : $F = -16$}};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,align=center,inner sep=6pt,text=otInk] at (4.6,0) {forme factorisée\\$(x - 2)(x + 8)$\\[3pt]\textcolor{otGreenDark}{$x = 2$ : $F = 0 \times 10 = 0$}};")
_s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.2mm]}] (-.2,0) -- (%s,0);" % f(12 * .55 + .4)]
for _v in range(-10, 3):
    _x = (_v + 10) * .55
    _s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(_x), f(_x)))
    if _v % 2 == 0:
        _s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.12) {$%d$};" % (PETIT, f(_x), _v))
for _v in (-8, 2):
    _s.append(r"\fill[otGreenDark] (%s,0) circle (2.6pt);" % f((_v + 10) * .55))
_s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.15) {$x + 8 = 0$};" % f(2 * .55))
_s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.15) {$x - 2 = 0$};" % f(12 * .55))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.6) {un produit est nul si l’un de ses facteurs est nul};" % f(6 * .55))
FIGURES["tr2179_q4"] = _tz(*_s)
_c = [["otSky"] * 4, ["otSky"] * 5, ["otSky"] * 5 + ["otOrange!45"]]
_s = _tours([4, 5, 6], couleurs=_c)
_s += _tours([5, 5, 5], couleurs=[["otSky"] * 4 + ["otOrange!45"], ["otSky"] * 5, ["otSky"] * 5], x0=4.4)
_s += [r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (2.05,2.38) .. controls (1.6,3.0) and (.5,2.8) .. (.19,1.62);" % ORANGE,
       r"\node[anchor=south,text=%s,font=%s] at (1.15,2.95) {on déplace un cube};" % (ORANGE, PETIT),
       r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (2.6,.9) -- (4.1,.9);",
       r"\node[anchor=north,text=otNavy] at (1.05,-.15) {$n$, $n + 1$, $n + 2$};",
       r"\node[anchor=north,text=otGreenDark] at (5.45,-.15) {$3$ fois $n + 1$};",
       r"\node[anchor=north,text=otGreenDark] at (3.25,-.75) {$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$};"]
FIGURES["tr2200_q2"] = _tz(*_s)
