# -*- coding: utf-8 -*-
"""Figures de la notion « Statistiques » (3e), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = éléments
de réponse (corrigés), orange = éléments d'alerte.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=1pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt,text=otMuted},
  barre/.style={fill=otNavy!55,draw=otNavy,line width=.6pt},
  barreV/.style={fill=otGreen!60,draw=otGreenDark,line width=.6pt},
  barreO/.style={fill=otOrange!70,draw=otOrange!80!black,line width=.6pt},
  grille/.style={otRule,line width=.35pt},
  axeS/.style={otMuted,line width=.7pt},
}
"""


def figure(corps, opt="line cap=round"):
    return "\n".join([r"\begin{tikzpicture}[%s]" % opt] + corps + [r"\end{tikzpicture}"])


# ================================================================== DIAGRAMME EN BÂTONS / BARRES
def barres(etiq, hauteurs, ymax, pas, unite=.32, dx=1.1, larg=.22, titre_x="", titre_y="",
           valeurs=False, vert=(), y0=0, style="barre"):
    """Diagramme vertical : etiq = étiquettes sous l'axe, hauteurs = effectifs."""
    s = []
    n = len(etiq)
    W = (n + .2) * dx
    H = (ymax - y0) * unite
    k = y0
    while k <= ymax:
        y = (k - y0) * unite
        if k > y0:
            s.append(r"\draw[grille] (0,%.3f) -- (%.3f,%.3f);" % (y, W, y))
        s.append(r"\draw[axeS] (-.08,%.3f) -- (0,%.3f);" % (y, y))
        s.append(r"\node[petit,anchor=east] at (-.12,%.3f) {%s};" % (y, k))
        k += pas
    for i, (e, h) in enumerate(zip(etiq, hauteurs)):
        x = (i + .7) * dx
        st = "barreV" if i in vert else style
        s.append(r"\draw[%s] (%.3f,0) rectangle (%.3f,%.3f);" % (st, x - larg, x + larg, (h - y0) * unite))
        s.append(r"\node[txt,anchor=north] at (%.3f,-.12) {%s};" % (x, e))
        if valeurs:
            c = "otGreenDark" if i in vert else "otInk"
            s.append(r"\node[txt,anchor=south,text=%s] at (%.3f,%.3f) {%s};" % (c, x, (h - y0) * unite + .06, h))
    s.append(r"\draw[axeS] (0,0) -- (%.3f,0);" % W)
    s.append(r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (0,%.3f);" % (H + .35))
    if titre_y:
        s.append(r"\node[petit,anchor=south west] at (.1,%.3f) {%s};" % (H + .3, titre_y))
    if titre_x:
        s.append(r"\node[petit,anchor=north] at (%.3f,-.62) {%s};" % (W / 2, titre_x))
    return s


FIGURES = {}
NOTES = ["6", "8", "10", "12", "16"]
EFF = [2, 3, 6, 5, 4]
FIGURES["cours_batons"] = figure(barres(NOTES, EFF, 7, 1, titre_x="note sur 20", titre_y="effectif"))
FIGURES["ex2322_corrige"] = figure(barres(NOTES, EFF, 7, 1, titre_x="note sur 20", titre_y="effectif",
                                          valeurs=True, vert=(3, 4)))

# Histogramme : classes accolées
def histo(classes_bornes, eff, ymax, pas, unite=.36, dx=1.6, titre_x="", titre_y="", valeurs=False):
    s = []
    n = len(eff)
    W = (n + .3) * dx
    H = ymax * unite
    k = 0
    while k <= ymax:
        y = k * unite
        if k > 0:
            s.append(r"\draw[grille] (0,%.3f) -- (%.3f,%.3f);" % (y, W, y))
        s.append(r"\draw[axeS] (-.08,%.3f) -- (0,%.3f);" % (y, y))
        s.append(r"\node[petit,anchor=east] at (-.12,%.3f) {%s};" % (y, k))
        k += pas
    for i, h in enumerate(eff):
        x0, x1 = (i + .15) * dx, (i + 1.15) * dx
        s.append(r"\draw[barre] (%.3f,0) rectangle (%.3f,%.3f);" % (x0, x1, h * unite))
        if valeurs:
            s.append(r"\node[txt,anchor=south,text=otGreenDark] at (%.3f,%.3f) {%s};" % ((x0 + x1) / 2, h * unite + .06, h))
    for i, b in enumerate(classes_bornes):
        x = (i + .15) * dx
        s.append(r"\draw[axeS] (%.3f,0) -- (%.3f,-.08);" % (x, x))
        s.append(r"\node[petit,anchor=north] at (%.3f,-.12) {%s};" % (x, b))
    s.append(r"\draw[axeS] (0,0) -- (%.3f,0);" % W)
    s.append(r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (0,%.3f);" % (H + .35))
    s.append(r"\node[petit,anchor=south west] at (.1,%.3f) {%s};" % (H + .3, titre_y))
    s.append(r"\node[petit,anchor=north] at (%.3f,-.55) {%s};" % (W / 2, titre_x))
    return s


FIGURES["ex2325_enonce"] = figure(histo(["0", "10", "20", "30", "40"], [4, 8, 6, 2], 9, 1,
                                        titre_x="durée du trajet (min)", titre_y="effectif"))
FIGURES["cours_histo"] = FIGURES["ex2325_enonce"]


# ================================================================== DIAGRAMME CIRCULAIRE
def camembert(parts, r=1.7, vert=False, deux_lignes=False):
    """parts : liste (étiquette, angle en degrés, texte de l'angle).
    deux_lignes : angle sous l'étiquette (figure plus étroite, lisible sur téléphone)."""
    cols = ["otNavy!55", "otGreen!60", "otOrange!70", "otMuted!40"]
    s = []
    a = 90
    for i, (lab, ang, txt) in enumerate(parts):
        b = a - ang
        s.append(r"\fill[%s] (0,0) -- (%.3f:%.2f) arc[start angle=%.3f,end angle=%.3f,radius=%.2f] -- cycle;"
                 % (cols[i], a, r, a, b, r))
        a = b
    a = 90
    for i, (lab, ang, txt) in enumerate(parts):
        s.append(r"\draw[white,line width=1.2pt] (0,0) -- (%.3f:%.2f);" % (a, r))
        a -= ang
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) circle (%.2f);" % r)
    a = 90
    for i, (lab, ang, txt) in enumerate(parts):
        m = a - ang / 2
        c = "otGreenDark" if vert else "otInk"
        sep = r"\\" if deux_lignes else " : "
        lab2 = lab + (r"%s\textcolor{%s}{%s}" % (sep, c, txt) if txt else "")
        s.append(r"\node[txt,align=center,anchor=%s] at (%.3f:%.2f) {%s};" % (_ancre(m), m, r + .15, lab2))
        a -= ang
    return s


def _ancre(m):
    m = m % 360
    if 80 <= m < 100:
        return "south"
    if 260 <= m < 280:
        return "north"
    if m < 10 or m >= 350:
        return "west"
    if 170 <= m < 190:
        return "east"
    if m < 90:
        return "south west"
    if m < 180:
        return "south east"
    if m < 270:
        return "north east"
    return "north west"


FIGURES["ex2324_corrige"] = figure(camembert([("A", 90, "90°"), ("B", 162, "162°"),
                                              ("C", 108, "108°")], vert=True))
FIGURES["ex2336_corrige"] = figure(camembert([("moins de 1 h", 54, "54°"), ("1 h à 2 h", 126, "126°"),
                                              ("2 h à 3 h", 108, "108°"), ("3 h ou plus", 72, "72°")],
                                             vert=True, deux_lignes=True))
FIGURES["cours_circulaire"] = figure(camembert([("A", 90, r"25\,\%"), ("B", 162, r"45\,\%"),
                                                ("C", 108, r"30\,\%")]))


# ================================================================== TABLEAUX
def tableau(lignes, w0=2.6, w=1.15, h=.62, vert_lignes=(), vert_cases=(), fs=9.5):
    """lignes : liste de (en-tête, [cases]). vert_lignes : indices des lignes en vert.
    Largeur totale ≤ 6,6 cm pour un affichage sans réduction sur téléphone."""
    s = []
    n = len(lignes[0][1])
    W = w0 + n * w
    for r, (ent, cases) in enumerate(lignes):
        y = -r * h
        fond = "otGreen!15" if r in vert_lignes else "otSky"
        s.append(r"\fill[%s] (0,%.3f) rectangle (%.3f,%.3f);" % (fond, y, w0, y - h))
        ce = "otGreenDark" if r in vert_lignes else "otNavy"
        s.append(r"\node[txt,align=center,text=%s] at (%.3f,%.3f) {%s};" % (ce, w0 / 2, y - h / 2, ent))
        for k, v in enumerate(cases):
            c = "otGreenDark" if (r in vert_lignes or (r, k) in vert_cases) else "otInk"
            if (r, k) in vert_cases:
                s.append(r"\fill[otGreen!15] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (w0 + k * w, y, w0 + (k + 1) * w, y - h))
            s.append(r"\node[text=%s,align=center,font=\fontsize{%s}{%s}\selectfont] at (%.3f,%.3f) {%s};"
                     % (c, fs, fs + 1.5, w0 + (k + .5) * w, y - h / 2, v))
    R = len(lignes)
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%.3f,%.3f);" % (W, -R * h))
    for r in range(1, R):
        s.append(r"\draw[otNavy,line width=.6pt] (0,%.3f) -- (%.3f,%.3f);" % (-r * h, W, -r * h))
    for k in range(n):
        s.append(r"\draw[otNavy,line width=.6pt] (%.3f,0) -- (%.3f,%.3f);" % (w0 + k * w, w0 + k * w, -R * h))
    return s


FIGURES["ex2323_enonce"] = figure(tableau([("Note", ["$6$", "$8$", "$10$", "$12$", "$16$"]),
                                           ("Effectif", ["$2$", "$3$", "$6$", "$5$", "$4$"])],
                                          w0=2.1, w=.9, h=.8, fs=11))
FIGURES["ex2323_corrige"] = figure(tableau([("Note", ["$6$", "$8$", "$10$", "$12$", "$16$"]),
                                            ("Effectif", ["$2$", "$3$", "$6$", "$5$", "$4$"]),
                                            (r"Effectif\\cumulé", ["$2$", "$5$", "$11$", "$16$", "$20$"])],
                                           w0=2.1, w=.9, h=.8, fs=11, vert_lignes=(2,), vert_cases=((0, 2),)))
FIGURES["ex2336_enonce"] = figure(tableau([(r"Temps\\d'écran", [r"moins\\de 1 h", r"1 h\\à 2 h", r"2 h\\à 3 h", r"3 h\\ou plus"]),
                                           ("Effectif", ["$30$", "$70$", "$60$", "$?$"])], w0=1.9, w=1.2, h=.95, fs=10))


# ================================================================== TABLEUR
def tableur():
    s = []
    cols = ["", "A", "B", "C"]
    wc = [.6, 2.0, 2.0, 2.6]
    xs = [0]
    for w in wc:
        xs.append(xs[-1] + w)
    h = .55
    data = [["1", "Valeur", "Effectif", ""], ["2", "$4$", "$3$", ""], ["3", "$7$", "$5$", ""],
            ["4", "$12$", "$2$", ""], ["5", "", "", ""]]
    R = len(data) + 1
    s.append(r"\fill[otSky] (0,0) rectangle (%.3f,%.3f);" % (xs[-1], -h))
    s.append(r"\fill[otSky] (0,0) rectangle (%.3f,%.3f);" % (xs[1], -R * h))
    for k, c in enumerate(cols):
        if c:
            s.append(r"\node[petit,text=otNavy] at (%.3f,%.3f) {%s};" % ((xs[k] + xs[k + 1]) / 2, -h / 2, c))
    for r, ligne in enumerate(data):
        y = -(r + 1) * h - h / 2
        for k, v in enumerate(ligne):
            if not v:
                continue
            st = "petit,text=otNavy" if k == 0 else ("txt" if r == 0 else "text=otInk")
            s.append(r"\node[%s] at (%.3f,%.3f) {%s};" % (st, (xs[k] + xs[k + 1]) / 2, y, v))
    for r in range(R + 1):
        s.append(r"\draw[otMuted!70,line width=.5pt] (0,%.3f) -- (%.3f,%.3f);" % (-r * h, xs[-1], -r * h))
    for x in xs:
        s.append(r"\draw[otMuted!70,line width=.5pt] (%.3f,0) -- (%.3f,%.3f);" % (x, x, -R * h))
    return s


FIGURES["ex2326_enonce"] = figure(tableur())


# ================================================================== GRAPHIQUE TROMPEUR
def trompeur(corrige=False):
    s = []
    # gauche : axe à partir de 78
    u = .5
    for k in range(78, 86, 2):
        y = (k - 78) * u
        s.append(r"\draw[grille] (0,%.3f) -- (2.6,%.3f);" % (y, y))
        s.append(r"\node[petit,anchor=east] at (-.1,%.3f) {%d};" % (y, k))
    for i, (an, v) in enumerate((("2025", 80), ("2026", 84))):
        x = .75 + i * 1.1
        s.append(r"\draw[barreO] (%.3f,0) rectangle (%.3f,%.3f);" % (x - .3, x + .3, (v - 78) * u))
        s.append(r"\node[txt,anchor=north] at (%.3f,-.12) {%s};" % (x, an))
    s.append(r"\draw[axeS] (0,0) -- (2.6,0);")
    s.append(r"\draw[axeS] (0,0) -- (0,%.3f);" % (7 * u))
    s.append(r"\node[txt,text=otOrange!80!black,anchor=south] at (1.3,%.3f) {Graphique 1};" % (7 * u + .2))
    # droite : axe à partir de 0
    ox = 4.4
    u2 = 3.5 / 90
    for k in range(0, 91, 20):
        y = k * u2
        s.append(r"\draw[grille] (%.3f,%.3f) -- (%.3f,%.3f);" % (ox, y, ox + 2.6, y))
        s.append(r"\node[petit,anchor=east] at (%.3f,%.3f) {%d};" % (ox - .1, y, k))
    for i, (an, v) in enumerate((("2025", 80), ("2026", 84))):
        x = ox + .75 + i * 1.1
        s.append(r"\draw[barre] (%.3f,0) rectangle (%.3f,%.3f);" % (x - .3, x + .3, v * u2))
        s.append(r"\node[txt,anchor=north] at (%.3f,-.12) {%s};" % (x, an))
    s.append(r"\draw[axeS] (%.3f,0) -- (%.3f,0);" % (ox, ox + 2.6))
    s.append(r"\draw[axeS] (%.3f,0) -- (%.3f,%.3f);" % (ox, ox, 3.5))
    s.append(r"\node[txt,text=otNavy,anchor=south] at (%.3f,%.3f) {Graphique 2};" % (ox + 1.3, 3.7))
    if not corrige:
        s.append(r"\node[petit,anchor=north] at (3.3,-.62) {nombre d'inscrits au club};")
        return s
    # corrigé : hauteurs visibles (graphique 1) et valeurs (graphique 2) en vert
    fl = r"otGreenDark,line width=.8pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"
    for i, v in enumerate((80, 84)):
        x = .75 + i * 1.1 + .4
        h = (v - 78) * u
        s.append(r"\draw[%s] (%.3f,0) -- (%.3f,%.3f);" % (fl, x, x, h))
        s.append(r"\node[txt,text=otGreenDark,anchor=west] at (%.3f,%.3f) {%d};" % (x + .05, h / 2, v - 78))
    for i, v in enumerate((80, 84)):
        x = ox + .75 + i * 1.1
        s.append(r"\node[txt,text=otGreenDark,anchor=south] at (%.3f,%.3f) {%d};" % (x, v * u2 + .06, v))
    s.append(r"\node[txt,text=otGreenDark,align=center,anchor=north] at (1.3,-.62)"
             r" {rapport visuel\\$6 \div 2 = 3$};")
    s.append(r"\node[txt,text=otGreenDark,align=center,anchor=north] at (%.3f,-.62)"
             r" {rapport réel\\$84 \div 80 = 1{,}05$};" % (ox + 1.3))
    return s


FIGURES["ex2332_enonce"] = figure(trompeur())
FIGURES["ex2332_corrige"] = figure(trompeur(corrige=True))


# ================================================================== SÉRIE TRIÉE, MÉDIANE EN VERT
def serie(vals, med_idx, med_txt, rangs=True, w=.66, rang_haut=False):
    """rang_haut : le mot « rang » au-dessus des rangs (figure plus étroite, pour 12 valeurs)."""
    s = []
    n = len(vals)
    for i, v in enumerate(vals):
        x = i * w
        st = "draw=otGreenDark,fill=otGreen!18,text=otGreenDark" if i in med_idx else "draw=otNavy,fill=otSky,text=otInk"
        s.append(r"\node[%s,line width=.7pt,minimum width=%.2fcm,minimum height=.6cm,inner sep=0pt,rounded corners=1.5pt]"
                 r" at (%.3f,0) {$%s$};" % (st, w - .02, x, v))
        if rangs:
            s.append(r"\node[petit] at (%.3f,.55) {%d};" % (x, i + 1))
    xm = sum(i * w for i in med_idx) / len(med_idx)
    s.append(r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2.2mm]}] (%.3f,-1.05) -- (%.3f,-.4);" % (xm, xm))
    s.append(r"\node[txt,text=otGreenDark,anchor=north] at (%.3f,-1.1) {%s};" % (xm, med_txt))
    if rangs and rang_haut:
        s.append(r"\node[petit,anchor=south west] at (%.3f,.85) {rang};" % (-w / 2))
    elif rangs:
        s.append(r"\node[petit,anchor=east] at (-.45,.55) {rang};")
    return s


FIGURES["cours_mediane"] = figure(serie(["2", "3", "5", "6", "6", "9", "11", "12"], (3, 4),
                                        r"médiane $=\dfrac{6+6}{2}=6$"))
FIGURES["ex2334_corrige"] = figure(serie(["22", "30", "38", "48", "51", "54", "55", "62", "66", "70", "72", "78"],
                                         (5, 6), r"médiane $=\dfrac{54+55}{2}=54{,}5$ mm",
                                         w=.52, rang_haut=True))


# ================================================================== COMPARAISON DE DEUX SÉRIES
def comparaison():
    s = []
    # deux séries de notes représentées sur une même droite graduée
    u = .34
    A = [10, 10, 11, 12, 12]
    B = [4, 8, 12, 14, 17]
    for k in range(0, 21, 2):
        x = k * u
        s.append(r"\draw[axeS] (%.3f,-.06) -- (%.3f,.06);" % (x, x))
        s.append(r"\node[petit,anchor=north] at (%.3f,-.12) {%d};" % (x, k))
    s.append(r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (%.3f,0);" % (20.6 * u))
    for nom, ser, y, col in (("Série A", A, 1.9, "otNavy"), ("Série B", B, .9, "otOrange!85!black")):
        vu = {}
        for v in ser:
            j = vu.get(v, 0)
            vu[v] = j + 1
            s.append(r"\fill[%s] (%.3f,%.3f) circle (2.4pt);" % (col, v * u, y + j * .2))
        s.append(r"\draw[%s,line width=1.6pt,opacity=.45] (%.3f,%.3f) -- (%.3f,%.3f);" % (col, min(ser) * u, y - .22, max(ser) * u, y - .22))
        s.append(r"\node[txt,text=%s,anchor=south west] at (0,%.3f) {%s};" % (col, y + .25, nom))
    s.append(r"\node[petit,anchor=west] at (%.3f,1.9) {étendue 2};" % (13 * u))
    s.append(r"\node[petit,anchor=west] at (%.3f,.9) {étendue 13};" % (17.6 * u))
    return s


FIGURES["cours_comparaison"] = figure(comparaison())


def joueurs():
    """Exercice 2337 : points de A et B sur une droite graduée, étendues en vert."""
    s = []
    u = .28
    A = [12, 14, 15, 13, 16, 14]
    B = [5, 25, 8, 22, 6, 24]
    for k in range(0, 27, 5):
        x = k * u
        s.append(r"\draw[axeS] (%.3f,-.06) -- (%.3f,.06);" % (x, x))
        s.append(r"\node[petit,anchor=north] at (%.3f,-.12) {%d};" % (x, k))
    s.append(r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (%.3f,0);" % (26.8 * u))
    s.append(r"\node[petit,anchor=north west] at (%.3f,-.5) {points};" % (21 * u))
    for nom, ser, y, col in (("Joueur A", A, 2.0, "otNavy"), ("Joueur B", B, .95, "otOrange!85!black")):
        vu = {}
        for v in ser:
            j = vu.get(v, 0)
            vu[v] = j + 1
            s.append(r"\fill[%s] (%.3f,%.3f) circle (2.4pt);" % (col, v * u, y + j * .2))
        lo, hi = min(ser) * u, max(ser) * u
        s.append(r"\draw[otGreenDark,line width=.8pt,{Bar[width=5pt]}-{Bar[width=5pt]}] (%.3f,%.3f) -- (%.3f,%.3f);"
                 % (lo, y - .25, hi, y - .25))
        s.append(r"\node[txt,text=%s,anchor=south west] at (0,%.3f) {%s};" % (col, y + .25, nom))
    s.append(r"\node[txt,text=otGreenDark,anchor=west] at (%.3f,2.0) {étendue 4};" % (17 * u))
    s.append(r"\node[txt,text=otGreenDark,anchor=south] at (%.3f,.98) {étendue 20};" % (15 * u))
    return s


FIGURES["ex2337_corrige"] = figure(joueurs())


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cumul_cours():
    w0, w, h = 2.1, .95, .8
    s = tableau([("Note", ["$6$", "$8$", "$10$", "$12$", "$16$"]),
                 ("Effectif", ["$2$", "$3$", "$6$", "$5$", "$4$"]),
                 (r"Effectif\\cumulé", ["$2$", "$5$", "$11$", "$16$", "$20$"])],
                w0=w0, w=w, h=h, fs=11, vert_lignes=(2,))
    for k, e in enumerate([3, 6, 5, 4]):
        x1, x2 = w0 + (k + .5) * w, w0 + (k + 1.5) * w
        s.append(r"\draw[otGreenDark,line width=.7pt,-{Stealth[length=1.6mm]}] (%.3f,%.3f) to[out=-50,in=-130] (%.3f,%.3f);" % (x1 + .1, -3 * h - .08, x2 - .1, -3 * h - .08))
        s.append(r"\node[text=otGreenDark,font=\small,anchor=north] at (%.3f,%.3f) {$+%d$};" % ((x1 + x2) / 2, -3 * h - .3, e))
    s.append(r"\node[txt,text=otGreenDark,anchor=north west,align=left] at (0,%.3f) {on ajoute l'effectif suivant ; le dernier effectif cumulé\\est l'effectif total : $20$ élèves};" % (-3 * h - .75))
    return figure(s)


FIGURES["cours_cumul"] = cumul_cours()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _nb(v):
    return _f(v).replace(".", "{,}")


def _barres_moy(vals, m, V=.18, w=.7, g=.35, bas=None, y0=0):
    """Barres verticales des valeurs (y0 = valeur de l'axe) et ligne de la moyenne m."""
    s, n = [], len(vals)
    L = n * (w + g) - g
    s.append(r"\draw[otMuted,line width=.6pt] (-.2,0) -- (%s,0);" % _f(L + .2))
    for i, v in enumerate(vals):
        x = i * (w + g)
        h = (v - y0) * V
        s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (_f(x), _f(x + w), _f(h)))
        s.append(r"\node[anchor=north,text=otInk,font=%s] at (%s,%s) {$%s$};" % (PETIT, _f(x + w / 2), _f(min(h, 0) - .05), _nb(v)))
    hm = (m - y0) * V
    s.append(r"\draw[otGreenDark,line width=1.2pt,dash pattern=on 5pt off 3pt] (-.3,%s) -- (%s,%s);" % (_f(hm), _f(L + .3), _f(hm)))
    s.append(r"\node[anchor=west,text=otGreenDark,font=%s] at (%s,%s) {moyenne $%s$};" % (PETIT, _f(L + .35), _f(hm), _nb(m)))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,%s) {%s};" % (_f(L / 2), _f(min(0, min((v - y0) * V for v in vals)) - .5), bas))
    return _tz(*s)


def _rangee(vals, centre, bas, w=.75):
    """Série rangée dans des cases ; les indices « centre » (0-based) en vert ; texte dessous."""
    s = []
    for i, v in enumerate(vals):
        x = i * (w + .1)
        c = i in centre
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.7pt,rounded corners=2pt] (%s,0) rectangle (%s,.6);" % ("otGreen!35" if c else "otSky", "otGreenDark" if c else "otNavy", _f(x), _f(x + w)))
        s.append(r"\node[text=otInk] at (%s,.3) {$%s$};" % (_f(x + w / 2), _nb(v)))
    L = len(vals) * (w + .1) - .1
    s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.15) {%s};" % (_f(L / 2), bas))
    return _tz(*s)


def _etendue(a, b, pts, u, bas, pas=1):
    """Droite graduée de a à b, points (valeurs) et accolade min → max."""
    X = lambda v: (v - a) * u
    s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % _f(X(b) + .4)]
    v = a
    while v <= b + 1e-9:
        s += [r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (_f(X(v)), _f(X(v))),
              r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%s$};" % (PETIT, _f(X(v)), _nb(v))]
        v += pas
    for p in pts:
        s.append(r"\fill[otNavy] (%s,.18) circle (2.4pt);" % _f(X(p)))
    mi, ma = min(pts), max(pts)
    s += [r"\draw[decorate,decoration={brace,amplitude=4pt},otGreenDark,line width=.8pt] (%s,.4) -- (%s,.4);" % (_f(X(mi)), _f(X(ma))),
          r"\node[anchor=south,text=otGreenDark] at (%s,.62) {%s};" % (_f((X(mi) + X(ma)) / 2), bas)]
    return _tz(*s)


def _nuages(series, a, b, u, bas=None, pas=5):
    """Plusieurs séries en nuages de points sur une même graduation ; series = [(nom, valeurs, couleur)]."""
    X = lambda v: (v - a) * u
    s = []
    for k, (nom, vals, coul) in enumerate(series):
        y = -k * .9
        s += [r"\draw[otMuted,line width=.5pt] (0,%s) -- (%s,%s);" % (_f(y), _f(X(b)), _f(y)),
              r"\node[anchor=east,text=%s] at (-.15,%s) {%s};" % (coul, _f(y), nom)]
        vus = {}
        for v in vals:
            n = vus.get(v, 0)
            vus[v] = n + 1
            s.append(r"\fill[%s] (%s,%s) circle (2.6pt);" % (coul, _f(X(v)), _f(y + .15 + .2 * n)))
        mi, ma = min(vals), max(vals)
        s.append(r"\draw[%s,line width=1pt,{|[width=6pt]}-{|[width=6pt]}] (%s,%s) -- (%s,%s);" % (coul, _f(X(mi)), _f(y - .18), _f(X(ma)), _f(y - .18)))
    yb = -(len(series) - 1) * .9 - .45
    v = a
    while v <= b + 1e-9:
        s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,%s) {$%s$};" % (PETIT, _f(X(v)), _f(yb), _nb(v)))
        v += pas
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,%s) {%s};" % (_f(X((a + b) / 2)), _f(yb - .45), bas))
    return _tz(*s)


def _empile(parts, W=8.0, h=.7, bas=None, groupes=()):
    """Barre de 100 % en segments ; parts = [(pourcentage, couleur, texte)] ; groupes = [(i0, i1, texte)] accolades dessous."""
    s, x, pos = [], 0.0, []
    for p, coul, t in parts:
        w = W * p / 100
        pos.append((x, x + w))
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (coul, _f(x), _f(x + w), _f(h)))
        s.append(r"\node[text=otInk,font=%s,align=center] at (%s,%s) {%s};" % (PETIT, _f(x + w / 2), _f(h / 2), t))
        x += w
    for i0, i1, t in groupes:
        a, b = pos[i0][0], pos[i1][1]
        s += [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (%s,-.12) -- (%s,-.12);" % (_f(a), _f(b)),
              r"\node[anchor=north,text=otGreenDark] at (%s,-.42) {%s};" % (_f((a + b) / 2), t)]
    if bas:
        s.append(r"\node[anchor=south,text=otNavy,font=%s] at (%s,%s) {%s};" % (PETIT, _f(W / 2), _f(h + .1), bas))
    return _tz(*s)


def _pile(etapes, ops, coul_fin="otGreenDark", dy=1.2):
    s = []
    for i, e in enumerate(etapes):
        c = coul_fin if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};" % (c, c, i, _f(-dy * i), e))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if o:
            s.append(r"\node[anchor=west,text=%s,font=%s] at (.25,%s) {%s};" % (ORANGE, PETIT, _f(-dy * i - dy / 2), o))
    return _tz(*s)


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_moyenne"] = _barres_moy([7, 9, 10, 14], 10, bas=r"la moyenne « égalise » les valeurs : $\dfrac{7 + 9 + 10 + 14}{4} = 10$")
FIGURES["tr_cours_etendue"] = _etendue(-4, 9, [-3, 2, 5, -1, 8, 0, 3], .55, r"étendue $= 8 - (-3) = 11$")

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2318"] = _tz(*[r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=6pt,align=center,text=otInk,minimum width=2.2cm] at (%s,0) {\textcolor{%s}{%s}\\[2pt]%s};" % (c, _f(k * 2.6), c, t, v)
                             for k, (t, v, c) in enumerate(((r"vélo", r"$12$ élèves", "otNavy"), (r"bus", r"$9$ élèves", ORANGE), (r"à pied", r"?", "otGreenDark")))] + [
    r"\node[anchor=north,text=otMuted,font=%s] at (2.6,-.65) {groupe de $30$ élèves};" % PETIT])
FIGURES["tr_en2327"] = _tz(r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=6pt,align=center,text=otInk] at (0,0) {\textcolor{otNavy}{groupe 1}\\$12$ élèves\\moyenne $13$};",
                           r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=6pt,align=center,text=otInk] at (3.2,0) {\textcolor{%s}{groupe 2}\\$18$ élèves\\moyenne $11$};" % (ORANGE, ORANGE))
_s = []
for _i, _v in enumerate((1800, 1900, 2000, 2100, 2200)):
    _x = _i * .9
    _s += [r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (_f(_x), _f(_x + .65), _f(_v * .001)),
           r"\node[anchor=south,text=otInk,font=%s] at (%s,%s) {$%s$};" % (PETIT, _f(_x + .33), _f(_v * .001 + .03), "%d\\,%03d" % divmod(_v, 1000))]
_s += [r"\draw[otMuted,line width=.6pt] (-.2,0) -- (4.5,0);", r"\node[anchor=north,text=otMuted,font=%s] at (2.2,-.08) {salaires mensuels (€)};" % PETIT]
FIGURES["tr_en2330"] = _tz(*_s)
_s = []
for _k in range(6):
    _c = "otSky" if _k < 4 else "white"
    _s += [r"\filldraw[fill=%s,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,0) rectangle (%s,.7);" % (_c, _f(_k * 1.0), _f(_k * 1.0 + .85)),
           r"\node[text=otInk,font=%s] at (%s,.35) {%s};" % (PETIT, _f(_k * 1.0 + .425), ("$%d$" % (_k + 1)) if _k < 4 else "?")]
_s += [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otNavy,line width=.7pt] (0,-.12) -- (3.85,-.12);",
       r"\node[anchor=north,text=otNavy,font=%s] at (1.92,-.42) {$4$ contrôles : moyenne $11$};" % PETIT,
       r"\node[anchor=north,text=otMuted,font=%s] at (4.92,-.42) {$2$ à venir};" % PETIT]
FIGURES["tr_en2335"] = _tz(*_s)

# ---------------------------------------------------------------- corrigés
FIGURES["tr2318_q2"] = _empile([(40, "otSky", r"vélo\\$40\ \%$"), (30, "otOrange!25", r"bus\\$30\ \%$"), (30, "otGreen!30", r"à pied\\$30\ \%$")],
                               bas=r"$\dfrac{12}{30} = 0{,}4$ ; $\dfrac{9}{30} = 0{,}3$ ; $\dfrac{9}{30} = 0{,}3$")
FIGURES["tr2319_q1"] = _barres_moy([7, 9, 10, 14], 10)
FIGURES["tr2319_q3"] = _barres_moy([-3, 5, 0, 2], 1, V=.3, bas=r"moyenne $1$ : ce n’est aucune des valeurs")
FIGURES["tr2319_q5"] = _barres_moy([9, 11, 12, 16], 12, bas=r"$+2$ à chaque valeur : la moyenne passe de $10$ à $12$")
FIGURES["tr2320_q2"] = _rangee([4, 7, 9, 11, 13], [2], r"$5$ valeurs : la $3^{\text{e}}$ est au milieu, médiane $9$")
FIGURES["tr2320_q3"] = _rangee([1, 3, 6, 8, 10, 20], [2, 3], r"$6$ valeurs : médiane $= \dfrac{6 + 8}{2} = 7$")
FIGURES["tr2321_q2"] = _etendue(-4, 9, [-3, 2, 5, -1, 8, 0, 3], .55, r"étendue $= 8 - (-3) = 11$ °C")
FIGURES["tr2321_q4"] = _rangee([-3, -1, 0, 2, 3, 5, 8], [3], r"rangées : la $4^{\text{e}}$ valeur sur $7$, médiane $2$ °C")
FIGURES["tr2322_q5"] = _empile([(55, "otSky", r"moins de $12$ : $11$"), (45, "otGreen!35", r"au moins $12$ : $9$")],
                               bas=r"$20$ élèves", groupes=[(1, 1, r"$\dfrac{9}{20} = 45\ \%$")])
_s = [r"\draw[otMuted,line width=.6pt] (-.2,0) -- (8.4,0);"]
for _k, (_c, _n, _cum) in enumerate(((r"[0\ ;\ 10[", 4, 4), (r"[10\ ;\ 20[", 8, 12), (r"[20\ ;\ 30[", 6, 18), (r"[30\ ;\ 40[", 2, 20))):
    _x = _k * 2.0
    _s += [r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % ("otGreen!35" if _k == 1 else "otSky", _f(_x), _f(_x + 2.0), _f(_n * .2)),
           r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%s$};" % (PETIT, _f(_x + 1.0), _c),
           r"\node[anchor=south,text=otInk,font=%s] at (%s,%s) {cumul $%d$};" % (PETIT, _f(_x + 1.0), _f(_n * .2 + .03), _cum)]
_s.append(r"\node[anchor=north,text=otGreenDark] at (4,-.6) {$20$ trajets : les $10^{\text{e}}$ et $11^{\text{e}}$ sont dans $[10\ ;\ 20[$ (cumul $4 < 10 \le 12$)};")
FIGURES["tr2325_q3"] = _tz(*_s)
_rows = [("", "A", "B"), ("1", "valeur", "effectif"), ("2", "4", "3"), ("3", "7", "5"), ("4", "12", "2")]
_s = []
for _i, _r in enumerate(_rows):
    for _j, _v in enumerate(_r):
        _w = (.6, 1.3, 1.3)[_j]
        _x0 = (0, .6, 1.9)[_j]
        _s.append(r"\filldraw[fill=%s,draw=otMuted,line width=.5pt] (%s,%s) rectangle (%s,%s);" % ("otMuted!18" if (_i == 0 or _j == 0) else "white", _f(_x0), _f(-_i * .5), _f(_x0 + _w), _f(-_i * .5 + .5)))
        _s.append(r"\node[text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(_x0 + _w / 2), _f(-_i * .5 + .25), _v))
_s.append(r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (3.5,-1.0) {\texttt{=SOMMEPROD(A2:A4;B2:B4)}\\$4 \times 3 + 7 \times 5 + 12 \times 2 = 71$};" % PETIT)
FIGURES["tr2326_q1"] = _tz(*_s)
_s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (0,0) rectangle (3.2,.7);", r"\node[text=otInk,font=%s] at (1.6,.35) {$12 \times 13 = 156$};" % PETIT,
      r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.7pt] (3.2,0) rectangle (8.0,.7);", r"\node[text=otInk,font=%s] at (5.6,.35) {$18 \times 11 = 198$};" % PETIT,
      r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (0,-.12) -- (8.0,-.12);",
      r"\node[anchor=north,text=otGreenDark] at (4.0,-.42) {$30$ élèves : $\dfrac{156 + 198}{30} = \dfrac{354}{30} = 11{,}8$};",
      r"\node[anchor=south,text=otMuted,font=%s] at (4.0,.8) {le groupe de $18$ pèse plus lourd que celui de $12$};" % PETIT]
FIGURES["tr2327_q3"] = _tz(*_s)
FIGURES["tr2329_q4"] = _nuages([(r"A", [9, 10, 10, 11], "otNavy"), (r"B", [2, 10, 10, 18], ORANGE)], 0, 20, .4,
                               bas=r"même moyenne $10$ ; étendues $2$ et $16$ : B est bien plus dispersée")
FIGURES["tr2330_q4"] = _nuages([(r"salaires", [1800, 1900, 2000, 2100, 2200, 9000], "otNavy")], 1000, 9000, .00085, pas=2000,
                               bas=r"médiane $2\,050$ : presque inchangée\\moyenne $\approx 3\,167$ : tirée par $9\,000$")
FIGURES["tr2334_q3"] = _rangee([22, 30, 38, 48, 51, 54, 55, 62, 66, 70, 72, 78], [5, 6], r"$12$ mois : médiane $= \dfrac{54 + 55}{2} = 54{,}5$ mm", w=.62)
FIGURES["tr2335_q3"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (0,0) rectangle (4.89,.7);", r"\node[text=otInk,font=%s] at (2.44,.35) {déjà : $4 \times 11 = 44$};" % PETIT,
                           r"\filldraw[fill=otGreen!35,draw=otGreenDark,line width=.7pt] (4.89,0) rectangle (8.0,.7);", r"\node[text=otGreenDark,font=%s] at (6.44,.35) {à faire : $28$};" % PETIT,
                           r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.8pt] (0,.82) -- (8.0,.82);",
                           r"\node[anchor=south,text=otNavy] at (4.0,1.05) {objectif : $6 \times 12 = 72$ points};")
FIGURES["tr2336_q4"] = _empile([(15, "otSky", r"$15\ \%$"), (35, "otSky", r"$35\ \%$"), (30, "otGreen!35", r"$30\ \%$"), (20, "otGreen!35", r"$20\ \%$")],
                               bas=r"moins de $1$ h \quad $1$ à $2$ h \quad $2$ à $3$ h \quad $3$ h ou plus", groupes=[(2, 3, r"au moins $2$ h : $30 + 20 = 50\ \%$")])
FIGURES["tr2337_q4"] = _nuages([(r"A", [12, 14, 15, 13, 16, 14], "otNavy"), (r"B", [5, 25, 8, 22, 6, 24], ORANGE)], 0, 25, .3,
                               bas=r"A : étendue $4$, très régulier ; B : étendue $20$")
