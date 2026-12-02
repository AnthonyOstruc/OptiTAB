# -*- coding: utf-8 -*-
"""Figures de la notion 134 « Proportionnalité et échelles » (6e), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Convention : énoncé = données seules ; cours = bleu marine ; corrigé = éléments de
réponse en vert (otGreenDark) ; contre-exemple en orange.
- Tableaux de proportionnalité (nom et unité de chaque grandeur en tête de ligne,
  comme le demande le programme de 6e), flèches « × k », « ÷ k » entre colonnes,
  flèche latérale du coefficient (prix d'une unité).
- Plans et cartes DESSINÉS À L'ÉCHELLE : chaque longueur de la figure est la longueur
  du plan (en cm) multipliée par un même facteur U ; échelles graphiques.
- Fiches recettes, étiquettes de prix, comparaison d'achats.
Modèle : 5e 271 (tableaux à flèches, plans), au niveau 6e.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=0pt,text=otMuted},
  fl/.style={otNavy,line width=.85pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=.85pt,-{Stealth[length=2.2mm]}},
  coteV/.style={otGreenDark,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
}
"""

FIGURES = {}
VERT = "otGreenDark"
ORANGE = "otOrange!85!black"


def figure(corps, opt="line cap=round"):
    return "\n".join([r"\begin{tikzpicture}[%s]" % opt] + corps + [r"\end{tikzpicture}"])


def f(x):
    return "%.3f" % x


# ====================================================================== TABLEAU DE PROPORTIONNALITÉ
def tableau(entetes, lignes, couleurs=None, w0=2.4, w=1.15, haut=(), bas=(), coef=None, coef_vert=False,
            notes=(), h=.75):
    """Tableau de proportionnalité, style des livres.

    entetes : noms des lignes (grandeur et unité) ; lignes : valeurs (LaTeX, sans $).
    couleurs : {(ligne, colonne): couleur} pour les cases de réponse.
    haut / bas : flèches courbes (i, j, étiquette, vert?, niveau) au-dessus de la 1re
    ligne / au-dessous de la dernière ligne ; niveau 1, 2, 3 pour des flèches emboîtées.
    coef : flèche latérale « × coef » de la 1re vers la 2e ligne.
    notes : lignes de texte sous le tableau (texte, couleur).
    """
    couleurs = couleurs or {}
    s = []
    n = len(lignes[0])
    nl = len(lignes)
    W = w0 + n * w
    for r, (ent, ligne) in enumerate(zip(entetes, lignes)):
        y = -r * h
        s.append(r"\fill[otSky] (0,%s) rectangle (%s,%s);" % (f(y), f(w0), f(y - h)))
        s.append(r"\node[txt,text=otNavy,align=center] at (%s,%s) {%s};" % (f(w0 / 2), f(y - h / 2), ent))
        for k, v in enumerate(ligne):
            c = couleurs.get((r, k), "otInk")
            s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(w0 + (k + .5) * w), f(y - h / 2), v))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(W), f(-nl * h)))
    for r in range(1, nl):
        s.append(r"\draw[otNavy,line width=.7pt] (0,%s) -- (%s,%s);" % (f(-r * h), f(W), f(-r * h)))
    for k in range(n):
        s.append(r"\draw[otNavy,line width=.7pt] (%s,0) -- (%s,%s);" % (f(w0 + k * w), f(w0 + k * w), f(-nl * h)))

    def arc(i, j, lab, vert, niveau, dessus):
        xi, xj = w0 + (i + .5) * w, w0 + (j + .5) * w
        sg = 1 if xj > xi else -1
        st, col = ("flV", VERT) if vert else ("fl", "otNavy")
        hauteur = .62 + (niveau - 1) * .92
        if dessus:
            y0, yc, sens, anc = .08, .08 + hauteur, 1, "south"
        else:
            y0, yc, sens, anc = -nl * h - .08, -nl * h - .08 - hauteur, -1, "north"
        xa = xi + sg * (.14 - (niveau - 1) * .13)
        xb = xj - sg * .14
        s.append(r"\draw[%s] (%s,%s) .. controls (%s,%s) and (%s,%s) .. (%s,%s);"
                 % (st, f(xa), f(y0), f(xa), f(yc), f(xb), f(yc), f(xb), f(y0)))
        pic = y0 + .75 * (yc - y0)
        s.append(r"\node[text=%s,anchor=%s,inner sep=1pt] at (%s,%s) {$%s$};"
                 % (col, anc, f((xa + xb) / 2), f(pic + sens * .07), lab))

    for a in haut:
        arc(a[0], a[1], a[2], a[3] if len(a) > 3 else False, a[4] if len(a) > 4 else 1, True)
    for a in bas:
        arc(a[0], a[1], a[2], a[3] if len(a) > 3 else False, a[4] if len(a) > 4 else 1, False)
    if coef is not None:
        st, c = ("flV", VERT) if coef_vert else ("fl", "otNavy")
        s += [r"\draw[%s] (%s,%s) to[out=0,in=0,looseness=1.6] (%s,%s);" % (st, f(W + .1), f(-h / 2), f(W + .1), f(-1.5 * h)),
              r"\node[text=%s,anchor=west] at (%s,%s) {$\times %s$};" % (c, f(W + .62), f(-h), coef)]
    if notes:
        prof = max([0] + [(.62 + ((a[4] if len(a) > 4 else 1) - 1) * .92) for a in bas])
        yb = -nl * h - (prof + .45 if bas else .25)
        for t, col in notes:
            s.append(r"\node[text=%s,anchor=north west] at (0,%s) {%s};" % (col, f(yb), t))
            yb -= .55
    return figure(s)


def verts(cols, ligne=1):
    return {(ligne, k): VERT for k in cols}


# Cours : pommes à 2,40 € le kilo (définition, coefficient)
FIGURES["cours_pommes"] = tableau(("masse (kg)", "prix (€)"), (("1", "2", "3", "5"), ("2{,}40", "4{,}80", "7{,}20", "12")),
                                  w0=2.15, w=1.1, coef="2{,}40")

# Cours / fiche : fromage, 300 g pour 4,50 € — fois plus, fois moins, addition
FIGURES["cours_fromage"] = tableau(("masse (g)", "prix (€)"), (("600", "300", "100", "400"), ("9", "4{,}50", "1{,}50", "6")),
                                   w0=2.15, w=1.1,
                                   haut=[(1, 0, r"\times 2"), (1, 2, r"\div 3")],
                                   bas=[(1, 0, r"\times 2"), (1, 2, r"\div 3")],
                                   notes=[(r"$400 = 300 + 100$, donc $4{,}50 + 1{,}50 = 6$ €", "otNavy")])

# Cours : yaourts, 6 pour 2,70 € — retour à l'unité, coefficient
FIGURES["cours_yaourts"] = tableau(("yaourts", "prix (€)"), (("6", "1", "10", "14"), ("2{,}70", "0{,}45", "4{,}50", "6{,}30")),
                                   w0=2.0, w=1.1, coef="0{,}45",
                                   haut=[(0, 1, r"\div 6"), (1, 2, r"\times 10")],
                                   bas=[(0, 1, r"\div 6"), (1, 2, r"\times 10")])

# 3357 : stylos (proportionnel) et bouteilles (non proportionnel)
FIGURES["ex3357_stylos"] = tableau((r"nombre\\de stylos", "prix (€)", r"prix d'un\\stylo (€)"),
                                   (("2", "5", "8"), ("3", "7{,}50", "12"), ("1{,}50", "1{,}50", "1{,}50")),
                                   couleurs=verts(range(3), 2), w0=2.3, w=1.15, h=.95, coef="1{,}50", coef_vert=True,
                                   notes=[("toujours le même nombre :", VERT), ("proportionnel", VERT)])
FIGURES["ex3357_bouteilles"] = tableau((r"nombre de\\bouteilles", "prix (€)", r"prix d'une\\bouteille (€)"),
                                       (("1", "6", "12"), ("1{,}20", "6", "10{,}80"), ("1{,}20", "1", "0{,}90")),
                                       couleurs={(2, k): ORANGE for k in range(3)}, w0=2.45, w=1.2, h=.95,
                                       notes=[("pas toujours le même nombre :", ORANGE), ("pas proportionnel", ORANGE)])

# 3359 : croissants (corrigé)
FIGURES["ex3359_corrige"] = tableau(("croissants", "prix (€)"),
                                    (("2", "4", "8", "12", "14"), ("1{,}80", "3{,}60", "7{,}20", "10{,}80", "12{,}60")),
                                    couleurs=verts((0, 2, 3, 4)), w0=2.15, w=1.12,
                                    haut=[(1, 0, r"\div 2", True), (1, 2, r"\times 2", True), (1, 3, r"\times 3", True, 2)],
                                    notes=[(r"$14 = 12 + 2$, donc $10{,}80 + 1{,}80 = 12{,}60$ €", VERT)])

# 3362 : classeurs (corrigé)
FIGURES["ex3362_corrige"] = tableau(("classeurs", "prix (€)"),
                                    (("5", "1", "3", "7"), ("13{,}50", "2{,}70", "8{,}10", "18{,}90")),
                                    couleurs=verts((1, 2, 3)), w0=2.15, w=1.12, coef="2{,}70", coef_vert=True,
                                    haut=[(0, 1, r"\div 5", True), (1, 2, r"\times 3", True), (1, 3, r"\times 7", True, 2)])

# 3363 : clémentines (corrigé)
FIGURES["ex3363_corrige"] = tableau(("masse (kg)", "prix (€)"),
                                    (("2", "4", "1", "0{,}5"), ("5{,}60", "11{,}20", "2{,}80", "1{,}40")),
                                    couleurs=verts((1, 2, 3)), w0=2.15, w=1.12, coef="2{,}80", coef_vert=True,
                                    haut=[(0, 1, r"\times 2", True), (0, 2, r"\div 2", True, 2), (2, 3, r"\div 2", True)])

# 3356 : gâteau au chocolat (corrigé, chocolat)
FIGURES["ex3356_corrige"] = tableau(("personnes", "chocolat (g)"),
                                    (("6", "2", "4", "10"), ("180", "60", "120", "300")),
                                    couleurs=verts((1, 2, 3)), w0=2.45, w=1.1,
                                    haut=[(0, 1, r"\div 3", True), (1, 2, r"\times 2", True)],
                                    notes=[(r"$10 = 6 + 4$, donc $180 + 120 = 300$ g", VERT)])

# 3369 : vélo (corrigé)
FIGURES["ex3369_corrige"] = tableau(("durée (min)", "distance (km)"),
                                    (("15", "30", "45", "60", "90"), ("4", "8", "12", "16", "24")),
                                    couleurs=verts((1, 2, 3, 4)), w0=2.6, w=1.05,
                                    haut=[(0, 1, r"\times 2", True), (0, 2, r"\times 3", True, 2), (0, 3, r"\times 4", True, 3)],
                                    notes=[(r"$90 = 60 + 30$, donc $16 + 8 = 24$ km", VERT)])


# ====================================================================== FICHE RECETTE
def recette(titre, pour, lignes, W=5.4):
    H = 1.32 + .47 * len(lignes) + .1
    s = [r"\fill[otSky!60] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\draw[otNavy,line width=.9pt,rounded corners=4pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\node[txt,text=otNavy,anchor=north] at (%s,%s) {%s};" % (f(W / 2), f(H - .22), titre),
         r"\node[petit,anchor=north] at (%s,%s) {%s};" % (f(W / 2), f(H - .62), pour),
         r"\draw[otNavy!40,line width=.5pt] (.4,%s) -- (%s,%s);" % (f(H - 1.07), f(W - .4), f(H - 1.07))]
    for i, (q, nom) in enumerate(lignes):
        y = H - 1.42 - i * .47
        s += [r"\fill[otNavy] (.55,%s) circle (1.6pt);" % f(y),
              r"\node[anchor=east] at (2.05,%s) {%s};" % (f(y), q),
              r"\node[anchor=west] at (2.2,%s) {%s};" % (f(y), nom)]
    return figure(s)


FIGURES["ex3356_recette"] = recette("Gâteau au chocolat", "pour 6 personnes",
                                    [(r"$180$ g", "de chocolat"), (r"$3$", "œufs"), (r"$120$ g", "de sucre"),
                                     (r"$90$ g", "de beurre"), (r"$60$ g", "de farine")])
FIGURES["ex3375_recette"] = recette("Citronnade", "pour 8 verres",
                                    [(r"$6$", "citrons"), (r"$120$ g", "de sucre"), (r"$1{,}5$ L", "d'eau")])


# ====================================================================== ÉCHELLE GRAPHIQUE
def echelle_graphique(x, y, u, etiquettes, n=2):
    """Barre noire et blanche : n segments de 1 cm du plan (u cm de figure chacun)."""
    s = []
    for i in range(n):
        col = "otInk" if i % 2 == 0 else "white"
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (col, f(x + i * u), f(y), f(x + (i + 1) * u), f(y + .14)))
    s.append(r"\draw[otInk,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + n * u), f(y + .14)))
    for i, t in enumerate(etiquettes):
        s.append(r"\node[petit,text=otInk,anchor=north] at (%s,%s) {%s};" % (f(x + i * u), f(y - .1), t))
    return s


def cote_h(x1, x2, y, texte, col="otInk", st="cote", ext=(0, 0), anc="north"):
    """Cote horizontale à la hauteur y ; ext = (y des extrémités) pour les traits de rappel."""
    s = [r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x1), f(y), f(x2), f(y))]
    if ext != (0, 0):
        s.append(r"\draw[otMuted!70,line width=.4pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);"
                 % (f(x1), f(ext[0]), f(x1), f(ext[1]), f(x2), f(ext[0]), f(x2), f(ext[1])))
    dy = -.1 if anc == "north" else .1
    s.append(r"\node[text=%s,anchor=%s] at (%s,%s) {%s};" % (col, anc, f((x1 + x2) / 2), f(y + dy), texte))
    return s


def cote_v(x, y1, y2, texte, col="otInk", st="cote", ext=(0, 0), anc="east"):
    s = [r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x), f(y1), f(x), f(y2))]
    if ext != (0, 0):
        s.append(r"\draw[otMuted!70,line width=.4pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);"
                 % (f(ext[0]), f(y1), f(ext[1]), f(y1), f(ext[0]), f(y2), f(ext[1]), f(y2)))
    dx = -.1 if anc == "east" else .1
    s.append(r"\node[text=%s,anchor=%s] at (%s,%s) {%s};" % (col, anc, f(x + dx), f((y1 + y2) / 2), texte))
    return s


# ====================================================================== COURS : PLAN DU PARC (1 cm -> 20 m)
def parc():
    U = .9                       # 1 cm du plan -> 0,9 cm de figure
    L, l = 6 * U, 4 * U          # parc : 6 cm sur 4 cm (120 m sur 80 m)
    e = 2.5 * U                  # étang : 2,5 cm de long (50 m)
    cx, cy = L * .62, l * .45
    s = [r"\fill[otGreen!14] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         r"\fill[otSky] (%s,%s) ellipse (%s and %s);" % (f(cx), f(cy), f(e / 2), f(.62)),
         r"\draw[otNavy!60,line width=.6pt] (%s,%s) ellipse (%s and %s);" % (f(cx), f(cy), f(e / 2), f(.62)),
         r"\node[txt,text=otNavy] at (%s,%s) {étang};" % (f(cx), f(cy)),
         r"\node[txt,text=otNavy,anchor=north west] at (.2,%s) {parc};" % f(l - .2)]
    # cote de l'étang (au-dessus, dans le parc)
    s += cote_h(cx - e / 2, cx + e / 2, cy + .62 + .22, r"$2{,}5$ cm", anc="south",
                ext=(cy + .1, cy + .62 + .34))
    s += cote_h(0, L, -.38, r"$6$ cm", ext=(-.08, -.5))
    s += cote_v(-.38, 0, l, r"$4$ cm", ext=(-.08, -.5))
    s += echelle_graphique(0, -1.5, U, ["0", "20 m"], n=1)
    return figure(s)


FIGURES["cours_parc"] = parc()


# ====================================================================== 3364 : CARTE DE RANDONNÉE (1 cm -> 500 m)
def carte(corr):
    U = .78
    seg = [(3, 38), (2.4, -18), (4.6, 32)]     # (longueur sur la carte en cm, direction en degrés)
    P = [(0.0, 0.0)]
    for d, a in seg:
        x, y = P[-1]
        P.append((x + d * U * math.cos(math.radians(a)), y + d * U * math.sin(math.radians(a))))
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    x0, x1, y0, y1 = min(xs) - .55, max(xs) + .55, min(ys) - .75, max(ys) + .7
    V, C, L, R = P
    s = [r"\fill[otGreen!9] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)),
         r"\draw[otMuted,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)),
         # le lac, sous le point L
         r"\fill[otSky] (%s,%s) ellipse (.55 and .27);" % (f(L[0] + .15), f(L[1] - .52)),
         r"\draw[otNavy!45,line width=.5pt] (%s,%s) ellipse (.55 and .27);" % (f(L[0] + .15), f(L[1] - .52)),
         r"\draw[otOrange!85!black,line width=1.5pt,line join=round] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s);"
         % (f(V[0]), f(V[1]), f(C[0]), f(C[1]), f(L[0]), f(L[1]), f(R[0]), f(R[1]))]
    for p in P:
        s.append(r"\fill[otNavy] (%s,%s) circle (2.6pt);" % (f(p[0]), f(p[1])))
    s += [r"\node[txt,text=otNavy,anchor=north] at (%s,%s) {$V$ village};" % (f(V[0] + .25), f(V[1] - .14)),
          r"\node[txt,text=otNavy,anchor=south] at (%s,%s) {$C$ cascade};" % (f(C[0]), f(C[1] + .14)),
          r"\node[txt,text=otNavy,anchor=west] at (%s,%s) {$L$ lac};" % (f(L[0] + .14), f(L[1] + .06)),
          r"\node[txt,text=otNavy,anchor=south] at (%s,%s) {$R$ refuge};" % (f(R[0] - .25), f(R[1] + .14))]
    if corr:
        vals, col = (r"$1\,500$ m", r"$1\,200$ m", r"$2\,300$ m"), VERT
    else:
        vals, col = (r"$3$ cm", r"$2{,}4$ cm", r"$4{,}6$ cm"), "otInk"
    # étiquettes du côté gauche du trajet (au-dessus des segments)
    for (A, B), t, cote in zip(((V, C), (C, L), (L, R)), vals, (1, -1, 1)):
        mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
        dx, dy = B[0] - A[0], B[1] - A[1]
        nrm = math.hypot(dx, dy)
        nx, ny = -cote * dy / nrm, cote * dx / nrm   # normale du côté choisi
        ang = math.degrees(math.atan2(ny, nx))
        anc = {0: "west", 1: "south west", 2: "south", 3: "south east", 4: "east", 5: "north east",
               6: "north", 7: "north west"}[int(((ang + 22.5) % 360) // 45)]
        s.append(r"\node[text=%s,anchor=%s] at (%s,%s) {%s};" % (col, anc, f(mx + .14 * nx), f(my + .14 * ny), t))
    s += echelle_graphique(x0, y0 - .55, U, ["0", "500 m"], n=1)
    if corr:
        s.append(r"\node[text=otGreenDark,anchor=west] at (%s,%s) {total : $5\,000$ m $= 5$ km};"
                 % (f(x0 + U + 1.3), f(y0 - .48)))
    return figure(s)


FIGURES["ex3364_enonce"] = carte(False)
FIGURES["ex3364_corrige"] = carte(True)


# ====================================================================== 3366 : PLAN DU JARDIN (1/200)
def jardin(corr):
    U = .6
    L, l = 9 * U, 6 * U
    pl, ph = 3 * U, 2 * U                 # potager, en haut à gauche
    bd = 1.5 * U                          # bassin
    bx, by = L - 1.3, l / 2 + .15
    tc, st = (VERT, "coteV") if corr else ("otInk", "cote")
    v = ((r"$18$ m", r"$12$ m", r"$6$ m", r"$4$ m", r"$3$ m") if corr else
         (r"$9$ cm", r"$6$ cm", r"$3$ cm", r"$2$ cm", r"$1{,}5$ cm"))
    s = [r"\fill[otGreen!12] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         r"\draw[otNavy,line width=1.2pt] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         # potager
         r"\fill[otOrange!18] (0,%s) rectangle (%s,%s);" % (f(l - ph), f(pl), f(l)),
         r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(l - ph), f(pl), f(l)),
         r"\node[txt,text=otNavy] at (%s,%s) {potager};" % (f(pl / 2), f(l - ph / 2)),
         # bassin
         r"\fill[otSky] (%s,%s) circle (%s);" % (f(bx), f(by), f(bd / 2)),
         r"\draw[otNavy,line width=.8pt] (%s,%s) circle (%s);" % (f(bx), f(by), f(bd / 2)),
         r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(bx - bd / 2), f(by), f(bx + bd / 2), f(by)),
         r"\node[text=%s,anchor=south] at (%s,%s) {%s};" % (tc, f(bx), f(by + bd / 2 + .08), v[4]),
         r"\node[txt,text=otNavy,anchor=north] at (%s,%s) {bassin};" % (f(bx), f(by - bd / 2 - .08))]
    # cotes du potager (dans le jardin, sous et à droite du potager)
    s += cote_h(0, pl, l - ph - .3, v[2], col=tc, st=st, ext=(l - ph - .05, l - ph - .42))
    s += cote_v(pl + .3, l - ph, l, v[3], col=tc, st=st, ext=(pl + .05, pl + .42), anc="west")
    # cotes du jardin
    s += cote_h(0, L, -.38, v[0], col=tc, st=st, ext=(-.08, -.5))
    s += cote_v(-.38, 0, l, v[1], col=tc, st=st, ext=(-.08, -.5))
    if corr:
        aL, al = 1.5 * U, 1.2 * U         # abri : 1,5 cm sur 1,2 cm sur le plan
        ax, ay = 1.0, .45
        s += [r"\fill[otGreen!30] (%s,%s) rectangle (%s,%s);" % (f(ax), f(ay), f(ax + aL), f(ay + al)),
              r"\draw[otGreenDark,line width=1pt] (%s,%s) rectangle (%s,%s);" % (f(ax), f(ay), f(ax + aL), f(ay + al)),
              r"\node[txt,text=otGreenDark,anchor=west] at (%s,%s) {abri : $3$ m sur $2{,}4$ m};" % (f(ax + aL + .15), f(ay + al / 2))]
    else:
        s.append(r"\node[txt,anchor=north east] at (%s,-.55) {échelle $\dfrac{1}{200}$};" % f(L + .1))
    return figure(s)


FIGURES["ex3366_enonce"] = jardin(False)
FIGURES["ex3366_corrige"] = jardin(True)


# ====================================================================== 3376 : ÉTIQUETTES DU RIZ
def paquet(x, y, w, hh, col):
    return [r"\fill[%s!22,rounded corners=1.5pt] (%s,%s) rectangle (%s,%s);" % (col, f(x), f(y), f(x + w), f(y + hh)),
            r"\draw[%s,line width=.7pt,rounded corners=1.5pt] (%s,%s) rectangle (%s,%s);" % (col, f(x), f(y), f(x + w), f(y + hh)),
            r"\fill[white] (%s,%s) rectangle (%s,%s);" % (f(x + .1), f(y + hh * .35), f(x + w - .1), f(y + hh * .62)),
            r"\node[font=\otMedium\fontsize{7}{8}\selectfont,text=%s,inner sep=0pt] at (%s,%s) {RIZ};" % (col, f(x + w / 2), f(y + hh * .485))]


def etiquettes_riz():
    s = []
    boites = [("paquet de $500$ g", r"$1{,}30$ €", ("p", .62, .82)),
              ("paquet de $2$ kg", r"$4{,}80$ €", ("p", .95, 1.25)),
              ("riz en vrac", r"$2{,}50$ € le kg", ("v", 0, 0))]
    B = 2.8                                  # largeur d'une étiquette
    for j, (nom, prix, (typ, pw, ph)) in enumerate(boites):
        x = j * (B + .25)
        c = x + B / 2
        s += [r"\draw[otNavy,line width=.9pt,rounded corners=4pt] (%s,0) rectangle (%s,2.75);" % (f(x), f(x + B))]
        if typ == "p":
            s += paquet(c - pw / 2, 1.05, pw, ph, "otNavy")
        else:
            # bac de riz en vrac
            s += [r"\fill[otOrange!20] (%s,1.05) -- (%s,1.05) -- (%s,1.85) -- (%s,1.85) -- cycle;" % (f(c - .55), f(c + .55), f(c + .7), f(c - .7)),
                  r"\draw[otOrange!85!black,line width=.7pt] (%s,1.85) -- (%s,1.05) -- (%s,1.05) -- (%s,1.85);" % (f(c - .7), f(c - .55), f(c + .55), f(c + .7)),
                  r"\fill[otOrange!45] (%s,1.6) .. controls (%s,1.78) and (%s,1.78) .. (%s,1.6) -- cycle;" % (f(c - .62), f(c - .2), f(c + .2), f(c + .62))]
        s += [r"\node[petit,text=otInk,anchor=north] at (%s,.92) {%s};" % (f(c), nom),
              r"\node[txt,text=otNavy,anchor=north,font=\otMedium\fontsize{10}{12}\selectfont] at (%s,.5) {%s};" % (f(c), prix)]
    return figure(s)


FIGURES["ex3376_enonce"] = etiquettes_riz()


def barres_achats():
    k = .62
    lignes = [("a) vrac", 7.5, r"$7{,}50$ €"), ("b) 6 × 500 g", 7.8, r"$7{,}80$ €"),
              ("c) 2 kg + 2 × 500 g", 7.4, r"$7{,}40$ €"), ("d) 2 kg + 1 kg vrac", 7.3, r"$7{,}30$ €")]
    s = []
    h, pas = .46, .72
    for i, (nom, v, t) in enumerate(lignes):
        y = -i * pas
        vert = i == 3
        cf, cd, ct = ("otGreen!40", VERT, VERT) if vert else ("otNavy!22", "otNavy", "otNavy")
        s += [r"\fill[%s] (0,%s) rectangle (%s,%s);" % (cf, f(y), f(v * k), f(y + h)),
              r"\draw[%s,line width=.7pt] (0,%s) rectangle (%s,%s);" % (cd, f(y), f(v * k), f(y + h)),
              r"\node[txt,text=%s,anchor=east] at (-.15,%s) {%s};" % (ct, f(y + h / 2), nom),
              r"\node[text=%s,anchor=west] at (%s,%s) {%s};" % (ct, f(v * k + .12), f(y + h / 2), t)]
    s.append(r"\draw[otMuted,line width=.6pt] (0,%s) -- (0,%s);" % (f(-3 * pas - .15), f(h + .15)))
    s.append(r"\node[text=otGreenDark,anchor=north west] at (0,%s) {le moins cher : d), $7{,}30$ €};" % f(-3 * pas - .3))
    return figure(s)


FIGURES["ex3376_corrige"] = barres_achats()


# ====================================================================== 3375 : PLAN DE LA COUR (1 cm -> 4 m)
def cour(corr):
    U = .62
    L, l = 10 * U, 6 * U                  # cour : 10 cm sur 6 cm sur le plan
    P = (0.0, 1.0 * U)                    # portail, sur le mur de gauche
    d = 6.5 * U                           # PS : 6,5 cm sur le plan
    ang = math.radians(28)
    S = (P[0] + d * math.cos(ang), P[1] + d * math.sin(ang))
    s = [r"\fill[otMuted!10] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         r"\draw[otNavy,line width=1.2pt] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         # portail : ouverture dans le mur de gauche
         r"\fill[white] (-.08,%s) rectangle (.08,%s);" % (f(P[1] - .32), f(P[1] + .32)),
         r"\draw[otNavy,line width=.8pt] (-.18,%s) -- (.18,%s) (-.18,%s) -- (.18,%s);"
         % (f(P[1] - .32), f(P[1] - .32), f(P[1] + .32), f(P[1] + .32)),
         # préau, en haut à gauche
         r"\fill[otSky] (0,%s) rectangle (%s,%s);" % (f(l - 1.0), f(3.0), f(l)),
         r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(l - 1.0), f(3.0), f(l)),
         r"\node[txt,text=otNavy] at (1.5,%s) {préau};" % f(l - .5),
         # stand de crêpes, en bas à droite
         r"\fill[otOrange!22] (%s,.3) rectangle (%s,.9);" % (f(L - 1.6), f(L - .3)),
         r"\draw[otOrange!85!black,line width=.7pt] (%s,.3) rectangle (%s,.9);" % (f(L - 1.6), f(L - .3)),
         r"\node[petit,text=otInk,anchor=south] at (%s,1.0) {crêpes};" % f(L - .95)]
    col, st = (VERT, "coteV") if corr else ("otInk", "cote")
    # segment PS (pointillés) et sa longueur
    s += [r"\draw[%s,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);"
          % ("otGreenDark" if corr else "otMuted", f(P[0]), f(P[1]), f(S[0]), f(S[1]))]
    mx, my = (P[0] + S[0]) / 2, (P[1] + S[1]) / 2
    nx, ny = -math.sin(ang), math.cos(ang)
    s.append(r"\node[text=%s,anchor=south east] at (%s,%s) {%s};"
             % (col, f(mx + .1 * nx), f(my + .1 * ny), r"$26$ m" if corr else r"$6{,}5$ cm"))
    s += [r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(P[0]), f(P[1])),
          r"\node[txt,text=otNavy,anchor=east] at (-.25,%s) {$P$};" % f(P[1])]
    if corr:
        w, hh = .75 * U, .5 * U
        s += [r"\fill[otGreen!40] (%s,%s) rectangle (%s,%s);" % (f(S[0]), f(S[1] - hh / 2), f(S[0] + w), f(S[1] + hh / 2)),
              r"\draw[otGreenDark,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(S[0]), f(S[1] - hh / 2), f(S[0] + w), f(S[1] + hh / 2)),
              r"\node[txt,text=otGreenDark,anchor=west] at (%s,%s) {$S$};" % (f(S[0] + w + .1), f(S[1])),
              r"\node[text=otGreenDark,anchor=north west] at (0,%s) {stand : $0{,}75$ cm sur $0{,}5$ cm sur le plan};" % f(-1.05)]
    else:
        s += [r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(S[0]), f(S[1])),
              r"\node[txt,text=otNavy,anchor=west] at (%s,%s) {$S$ stand};" % (f(S[0] + .14), f(S[1]))]
    s += echelle_graphique(L - U, -.5, U, ["0", "4 m"], n=1)
    return figure(s)


FIGURES["ex3375_enonce"] = cour(False)
FIGURES["ex3375_corrige"] = cour(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["cours_baguettes"] = tableau(("baguettes", "prix (€)"), (("2", "3", "5"), ("2{,}20", "3{,}30", "5{,}50")),
                                     w0=2.0, w=1.15, coef="1{,}10",
                                     notes=[(r"$2{,}20 \div 2 = 3{,}30 \div 3 = 5{,}50 \div 5 = 1{,}10$ : toujours le même nombre", "otNavy")])
FIGURES["cours_piscine"] = tableau(("entrées", "prix (€)"), (("1", "2", "4"), ("13", "16", "22")),
                                   w0=2.0, w=1.15, couleurs={(1, 1): ORANGE},
                                   haut=[(0, 1, r"\times 2")],
                                   notes=[(r"$2 \times 13 = 26$, mais $2$ entrées coûtent $16$ € : pas proportionnel", ORANGE)])


def fleches_pommes():
    s = []
    for k, (a, b) in enumerate([(r"$3$ kg", r"$7{,}20$ €"), (r"$5$ kg", r"$12$ €")]):
        y = -k * .9
        s.append(r"\node[draw=otNavy,fill=otSky,rounded corners=2pt,minimum width=1.5cm,minimum height=.6cm,text=otNavy] (a%d) at (0,%s) {%s};" % (k, f(y), a))
        s.append(r"\node[draw=otNavy,fill=otSky,rounded corners=2pt,minimum width=1.7cm,minimum height=.6cm,text=otNavy] (b%d) at (3.2,%s) {%s};" % (k, f(y), b))
        s.append(r"\draw[fl] (a%d.east) -- (b%d.west);" % (k, k))
    s.append(r"\node[anchor=north,text=otNavy] at (1.6,-1.45) {« $3$ kg de pommes coûtent $7{,}20$ € »};")
    return figure(s)


def etapes_probleme():
    s = []
    for k, t in enumerate(["1. Les deux grandeurs", "2. Proportionnelles ?", "3. Tableau ou flèches", "4. Calculer, vérifier"]):
        y = -k * 1.05
        s.append(r"\node[draw=otNavy,fill=otSky,rounded corners=3pt,text width=4.2cm,align=center,minimum height=.7cm,text=otNavy] (e%d) at (0,%s) {%s};" % (k, f(y), t))
        if k:
            s.append(r"\draw[fl] (e%d.south) -- (e%d.north);" % (k - 1, k))
    return figure(s)


FIGURES["cours_fleches"] = fleches_pommes()
FIGURES["cours_etapes"] = etapes_probleme()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
