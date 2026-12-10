# -*- coding: utf-8 -*-
"""Figures de la page « Problèmes de maths corrigés : CE1 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/problemes-ce1 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
schémas en barres sont à l'échelle : une barre a la longueur de la quantité
qu'elle représente, avec la même échelle dans les trois corrigés de
l'exercice 1 ; la droite du complément est graduée à son échelle propre.
Les barques sont toutes dessinées, avec leurs 4 places.
../verifier.py relit ces données et les compare à la page.

La page a 2 exercices : ex1_* (la ligne de dominos : de moins que, réunir,
ce qui reste) et ex2_* (synthèse : les barques du lac).
"""
PREAMBULE_EXTRA = r"\definecolor{otLac}{HTML}{D6E8F7}"

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_AMBRE, EX1_DE_MOINS, EX1_TOMBES = 64, 18, 93          # dominos d'Ambre, « de moins » pour Timéo, dominos tombés
EX2_BARQUES, EX2_PLACES, EX2_PROMENADES, EX2_ENFANTS = 8, 4, 3, 28

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
S1 = 0.075                                   # exercice 1 : 1 domino = 0,075 cm (les trois corrigés)
S2 = 0.085                                   # exercice 2, question 2 : 1 promeneur = 0,085 cm
TIMEO = EX1_AMBRE - EX1_DE_MOINS
LIGNE = EX1_AMBRE + TIMEO
DEBOUT = LIGNE - EX1_TOMBES
CENTAINE = (EX1_TOMBES // 100 + 1) * 100     # 100 : premier saut du complément
PLACES = EX2_BARQUES * EX2_PLACES
PASSAGERS = EX2_PROMENADES * PLACES
PRISES = EX2_ENFANTS // EX2_PLACES
RESTE = EX2_BARQUES - PRISES


def f2(x):
    return f"{float(x):.3f}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def barre(t, xa, xb, y, h, fond, bord="otInk", style=""):
    """Morceau de barre d'un schéma en barres, de xa à xb (longueur = quantité × échelle)."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt{style}] ({f2(xa)},{f2(y)}) rectangle ({f2(xb)},{f2(y + h)});")


def accolade_haut(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def saut(t, xa, xb, y, h, texte, coul=VERT, police=PETIT):
    t.append(rf"\draw[{coul}, line width=1.0pt, {FLECHE}] ({f2(xa)},{f2(y)}) .. controls ({f2(xa)},{f2(y + h)}) and ({f2(xb)},{f2(y + h)}) .. ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.75 * h + 0.06, texte, ancre="south", coul=coul, police=police)


def guide(t, x, ya, yb):
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")


# ---------------------------------------------------------------------------
# Exercice 1 : la ligne de dominos
# ---------------------------------------------------------------------------
POINTS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)]}


def domino(t, x, y, haut, bas, w=0.42, h=0.84, bord=NAVY):
    """Domino debout : coin bas gauche (x, y), trait du milieu, points des deux moitiés."""
    t.append(rf"\filldraw[fill=white, draw={bord}, line width=0.8pt, rounded corners=1.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    t.append(rf"\draw[{bord}, line width=0.6pt] ({f2(x + 0.07)},{f2(y + h / 2)}) -- ({f2(x + w - 0.07)},{f2(y + h / 2)});")
    for n, yc in ((haut, y + 3 * h / 4), (bas, y + h / 4)):
        for dx, dy in POINTS[n]:
            t.append(rf"\fill[{bord}] ({f2(x + w / 2 + dx * 0.1)},{f2(yc + dy * 0.1)}) circle (0.042);")


def ardoise(t, xa, ya, xb, yb, nom, texte, coul):
    t.append(rf"\filldraw[fill=otNavy!6, draw=otNavy!50, line width=0.8pt, rounded corners=4pt] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(yb)});")
    etiq(t, (xa + xb) / 2, yb - 0.12, nom, ancre="north", coul=coul, police=GRAS)
    etiq(t, (xa + xb) / 2, (ya + yb - 0.5) / 2, texte, coul=coul, police=TXT)


def ex1_enonce():
    t = debut()
    t.append(rf"\draw[otMuted, line width=0.9pt] ({f2(0.3)},{f2(2.0)}) -- ({f2(8.6)},{f2(2.0)});")
    for k, (a, b) in enumerate([(1, 3), (2, 2), (3, 1), (1, 2), (3, 3), (2, 1), (1, 1), (3, 2), (2, 3), (1, 3), (2, 2), (3, 1)]):
        domino(t, 0.55 + 0.68 * k, 2.0, a, b)
    ardoise(t, 0.3, 0.2, 3.7, 1.6, "Ambre", f"${EX1_AMBRE}$ dominos", NAVY)
    ardoise(t, 4.1, 0.2, 8.6, 1.6, "Timéo", f"${EX1_DE_MOINS}$ de moins qu’Ambre", ORANGE)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    h = 0.55
    if q == 1:
        x0, ya, yt = 1.6, 2.1, 0.95
        X = lambda v: x0 + v * S1  # noqa: E731
        etiq(t, x0 - 0.15, ya + h / 2, "Ambre", ancre="east", coul="otInk", police=GRAS)
        etiq(t, x0 - 0.15, yt + h / 2, "Timéo", ancre="east", coul="otInk", police=GRAS)
        barre(t, x0, X(EX1_AMBRE), ya, h, "otNavy!22")
        etiq(t, X(EX1_AMBRE / 2), ya + h / 2, f"${EX1_AMBRE}$", coul=NAVY)
        barre(t, x0, X(TIMEO), yt, h, "otOrange!30")
        etiq(t, X(TIMEO / 2), yt + h / 2, f"${TIMEO}$", coul=ORANGE)
        barre(t, X(TIMEO), X(EX1_AMBRE), yt, h, "white", bord=ROUGE, style=", dash pattern=on 2pt off 1.5pt")
        guide(t, X(EX1_AMBRE), ya, yt + h)
        accolade_bas(t, X(TIMEO), X(EX1_AMBRE), yt - 0.08, f"${EX1_DE_MOINS}$ de moins", coul=ROUGE)
        etiq(t, 0.2, -0.15, rf"Timéo : ${EX1_AMBRE} - {EX1_DE_MOINS} = {TIMEO}$", ancre="west", coul="otInk")
    elif q == 2:
        x0, y = 0.4, 1.6
        X = lambda v: x0 + v * S1  # noqa: E731
        barre(t, x0, X(EX1_AMBRE), y, h, "otNavy!22")
        etiq(t, X(EX1_AMBRE / 2), y + h / 2, f"Ambre : ${EX1_AMBRE}$", coul=NAVY)
        barre(t, X(EX1_AMBRE), X(LIGNE), y, h, "otOrange!30")
        etiq(t, X(EX1_AMBRE + TIMEO / 2), y + h / 2, f"Timéo : ${TIMEO}$", coul=ORANGE)
        accolade_bas(t, x0, X(LIGNE), y - 0.08, rf"${EX1_AMBRE} + {TIMEO} = {LIGNE}$ dominos", police=TXT)
    else:
        x0, y = 0.4, 2.75
        X = lambda v: x0 + v * S1  # noqa: E731
        barre(t, x0, X(EX1_TOMBES), y, h, "otNavy!22")
        etiq(t, X(EX1_TOMBES / 2), y + h / 2, f"${EX1_TOMBES}$ dominos tombés", coul=NAVY)
        barre(t, X(EX1_TOMBES), X(LIGNE), y, h, "otGreenDark!22")
        etiq(t, X(EX1_TOMBES + DEBOUT / 2), y + h / 2, f"${DEBOUT}$", coul=VERT)
        accolade_haut(t, x0, X(LIGNE), y + h + 0.08, f"la grande ligne : ${LIGNE}$ dominos", police=TXT)
        accolade_bas(t, X(EX1_TOMBES), X(LIGNE), y - 0.08, deux_lignes(f"${DEBOUT}$ restent", "debout"), coul=VERT)
        # la droite du complément, à son échelle propre
        u, yl = 0.33, 0.75
        D = lambda v: 0.9 + (v - EX1_TOMBES) * u  # noqa: E731
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(D(EX1_TOMBES) - 0.3)},{f2(yl)}) -- ({f2(D(LIGNE) + 0.5)},{f2(yl)});")
        for v in (EX1_TOMBES, CENTAINE, LIGNE):
            t.append(rf"\draw[otInk, line width=0.9pt] ({f2(D(v))},{f2(yl - 0.12)}) -- ({f2(D(v))},{f2(yl + 0.12)});")
            etiq(t, D(v), yl - 0.17, f"${v}$", ancre="north", coul="otInk", police=PETIT)
        saut(t, D(EX1_TOMBES), D(CENTAINE) - 0.03, yl + 0.06, 0.55, f"$+{CENTAINE - EX1_TOMBES}$")
        saut(t, D(CENTAINE), D(LIGNE) - 0.03, yl + 0.06, 0.55, f"$+{LIGNE - CENTAINE}$")
        etiq(t, 0.2, -0.25, rf"${CENTAINE - EX1_TOMBES} + {LIGNE - CENTAINE} = {DEBOUT}$, et ${EX1_TOMBES} + {DEBOUT} = {LIGNE}$", ancre="west", coul=VERT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les barques du lac
# ---------------------------------------------------------------------------
def barque(t, xc, yb, places, w=1.1, h=0.42):
    """Barque vue de côté : coque en trapèze (bord haut plus large), ses places en ronds DANS la coque.

    places : liste de styles, un par place ("vide", "place" ou "enfant")."""
    t.append(rf"\filldraw[fill=otOrange!25, draw=otOrange!80!black, line width=0.8pt] ({f2(xc - 0.36 * w)},{f2(yb)}) -- ({f2(xc + 0.36 * w)},{f2(yb)}) "
             rf"-- ({f2(xc + w / 2)},{f2(yb + h)}) -- ({f2(xc - w / 2)},{f2(yb + h)}) -- cycle;")
    n = len(places)
    pas, r = 0.18 * w, 0.065 * w
    for k, style in enumerate(places):
        x = xc + (k - (n - 1) / 2) * pas
        rond = {"vide": "fill=white, draw=otNavy", "place": "fill=otNavy, draw=otNavy", "enfant": "fill=otRed, draw=otRed!70!black"}[style]
        t.append(rf"\filldraw[{rond}, line width=0.6pt] ({f2(x)},{f2(yb + h / 2)}) circle ({f2(r)});")


def ex2_enonce():
    t = debut()
    t.append(rf"\filldraw[fill=otLac, draw=otNavy!40, line width=0.8pt] ({f2(3.8)},{f2(1.75)}) ellipse ({f2(3.75)} and {f2(1.5)});")
    for k in range(EX2_BARQUES):
        ligne, col = divmod(k, 4)
        barque(t, 1.35 + 1.65 * col + 0.3 * ligne, 2.0 - 0.85 * ligne, ["vide"] * EX2_PLACES)
    # le ponton, au bord du lac
    t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.8pt] ({f2(7.35)},{f2(1.55)}) rectangle ({f2(8.85)},{f2(1.8)});")
    for x in (7.75, 8.65):
        t.append(rf"\draw[otOrange!80!black, line width=1.2pt] ({f2(x)},{f2(1.55)}) -- ({f2(x)},{f2(1.2)});")
    etiq(t, 8.3, 1.9, "le ponton", ancre="south", coul="otInk", police=PETIT)
    # légende : une barque et ses places
    barque(t, 2.5, -0.55, ["vide"] * EX2_PLACES)
    etiq(t, 3.25, -0.34, f"une barque : ${EX2_PLACES}$ places", ancre="west", coul=NAVY, police=TXT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        # les barques deux par deux : chaque paire fait 4 + 4 = 8 places
        for k in range(EX2_BARQUES):
            col, ligne = divmod(k, 2)
            barque(t, 1.0 + 2.2 * col, 1.75 - 0.8 * ligne, ["place"] * EX2_PLACES)
        for col in range(EX2_BARQUES // 2):
            xc = 1.0 + 2.2 * col
            accolade_bas(t, xc - 0.6, xc + 0.6, 0.85, f"${2 * EX2_PLACES}$", coul=NAVY, police=TXT)
        etiq(t, 0.2, -0.1, rf"${' + '.join([str(2 * EX2_PLACES)] * (EX2_BARQUES // 2))} = {PLACES}$, donc ${EX2_BARQUES} \times {EX2_PLACES} = {PLACES}$",
             ancre="west", coul="otInk")
    elif q == 2:
        x0, y, h = 0.4, 1.3, 0.55
        X = lambda v: x0 + v * S2  # noqa: E731
        for k in range(EX2_PROMENADES):
            barre(t, X(k * PLACES), X((k + 1) * PLACES), y, h, "otNavy!22")
            etiq(t, X((k + 0.5) * PLACES), y + h / 2, f"${PLACES}$", coul=NAVY)
            etiq(t, X((k + 0.5) * PLACES), y + h + 0.1, f"promenade {k + 1}", ancre="south", coul="otMuted", police=PETIT)
        accolade_bas(t, x0, X(PASSAGERS), y - 0.08, rf"${' + '.join([str(PLACES)] * EX2_PROMENADES)} = {PASSAGERS}$ promeneurs", police=TXT)
    else:
        for k in range(EX2_BARQUES):
            barque(t, 0.6 + 1.05 * k, 1.5, ["enfant"] * EX2_PLACES if k < PRISES else ["vide"] * EX2_PLACES, w=0.95)
        accolade_bas(t, 0.6 - 0.4, 0.6 + 1.05 * (PRISES - 1) + 0.4, 1.4, rf"${PRISES} \times {EX2_PLACES} = {EX2_ENFANTS}$ enfants", coul=ROUGE, police=TXT)
        xr = 0.6 + 1.05 * (EX2_BARQUES - 1)
        t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.8pt] ({f2(xr - 0.45)},{f2(1.2)}) rectangle ({f2(xr + 0.45)},{f2(1.42)});")
        etiq(t, xr, 2.05, "au ponton", ancre="south", coul="otInk", police=PETIT)
        etiq(t, 0.2, 0.15, rf"${EX2_BARQUES} - {PRISES} = {RESTE}$ : ${RESTE}$ barque reste au ponton", ancre="west", coul=VERT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Problèmes};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CE1};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["De moins que, réunir, ce qui reste", "Synthèse : multiplier et grouper"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit schéma en barres : une barre, puis une barre plus courte avec ce qui manque
    barre(t, 5.0, 8.2, 1.2, 0.4, "otNavy!22")
    barre(t, 5.0, 7.3, 0.45, 0.4, "otOrange!30")
    barre(t, 7.3, 8.2, 0.45, 0.4, "white", bord=ROUGE, style=", dash pattern=on 2pt off 1.5pt")
    return fin(t)


FIGURES = {
    "dominos-ambre-64-timeo-18-de-moins": ex1_enonce(),
    "timeo-64-moins-18-egal-46": ex1_corrige(1),
    "grande-ligne-64-plus-46-egal-110": ex1_corrige(2),
    "110-dominos-93-tombes-17-debout": ex1_corrige(3),
    "lac-8-barques-de-4-places": ex2_enonce(),
    "8-barques-de-4-places-egal-32": ex2_corrige(1),
    "3-promenades-de-32-egal-96": ex2_corrige(2),
    "28-enfants-dans-7-barques-1-au-ponton": ex2_corrige(3),
    "carte-exercices-problemes-ce1": carte(),
}
