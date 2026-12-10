# -*- coding: utf-8 -*-
"""Figures de la page « Monnaie : exercices corrigés de CE1 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/monnaie-ce1 --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
pièces et les billets sont À L'ÉCHELLE de leurs vraies tailles (diamètres
officiels des pièces en euros, format des billets), à la même échelle dans
toutes les figures ; pièces de 1, 2 et 5 centimes cuivrées, de 10, 20 et
50 centimes dorées, de 1 € et 2 € bicolores. Les schémas en barres et les
droites graduées sont à l'échelle. ../verifier.py relit ces données et les
compare à la page.

La page a 2 exercices : ex1_* (la tirelire de Maëlle : compter, centimes,
comparer) et ex2_* (synthèse : à la boulangerie, payer et rendre la monnaie).
"""
PREAMBULE_EXTRA = r"""\definecolor{otCuivre}{HTML}{F0C3A3}
\definecolor{otOr}{HTML}{F3DD8E}
\definecolor{otArgent}{HTML}{D9DDE3}"""

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
PIECE = r"\otRegular\bfseries\fontsize{6.5}{7.5}\selectfont"
GROS = r"\otRegular\bfseries\fontsize{15}{18}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) ; les sommes sont en centimes
# ---------------------------------------------------------------------------
EX1_TIRELIRE = {500: 1, 200: 2, 50: 1, 20: 2, 5: 1}       # un billet de 5 €, deux pièces de 2 €, …
EX1_PRIX = 1000                                             # le puzzle : 10 €
EX2_CROISSANT, EX2_BRIOCHE, EX2_BILLET = 105, 170, 500

# Diamètres officiels des pièces en euros (mm) ; formats des billets (mm)
DIAMETRES = {1: 16.25, 2: 18.75, 5: 21.25, 10: 19.75, 20: 22.25, 50: 24.25, 100: 23.25, 200: 25.75}
BILLETS = {500: (120, 62), 1000: (127, 67), 2000: (133, 72)}
MM = 0.032                                                  # 1 mm = 0,032 cm dans toutes les figures

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
TOTAL1 = sum(v * n for v, n in EX1_TIRELIRE.items())
EUROS1 = sum(v * n for v, n in EX1_TIRELIRE.items() if v >= 100) // 100
CENTIMES1 = TOTAL1 - 100 * EUROS1
TOTAL2 = EX2_CROISSANT + EX2_BRIOCHE
RENDU = EX2_BILLET - TOTAL2
CENTAINE2 = (TOTAL2 // 100 + 1) * 100


def f2(x):
    return f"{float(x):.3f}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, sep="1.3pt"):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep={sep}] at ({f2(x)},{f2(y)}) {{{texte}}};")


def accolade_haut(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def saut(t, xa, xb, y, h, texte, coul=VERT, police=PETIT):
    t.append(rf"\draw[{coul}, line width=1.0pt, {FLECHE}] ({f2(xa)},{f2(y)}) .. controls ({f2(xa)},{f2(y + h)}) and ({f2(xb)},{f2(y + h)}) .. ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.75 * h + 0.06, texte, ancre="south", coul=coul, police=police)


def barre(t, xa, xb, y, h, fond, bord="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt] ({f2(xa)},{f2(y)}) rectangle ({f2(xb)},{f2(y + h)});")


def prix(c):
    """Prix en euros, écrit avec une virgule : 110 → $1{,}10$ €."""
    return rf"${c // 100}{{,}}{c % 100:02d}$ €"


def nom_piece(v):
    return f"{v // 100} €" if v >= 100 else f"{v} c"


# ---------------------------------------------------------------------------
# La monnaie, à l'échelle
# ---------------------------------------------------------------------------
def piece(t, xc, yc, v):
    """Pièce de v centimes, centrée en (xc, yc), à son vrai diamètre."""
    r = DIAMETRES[v] / 2 * MM
    if v >= 100:
        ext, intr = ("otOr", "otArgent") if v == 200 else ("otArgent", "otOr")
        t.append(rf"\filldraw[fill={ext}, draw=otInk!70, line width=0.6pt] ({f2(xc)},{f2(yc)}) circle ({f2(r)});")
        t.append(rf"\fill[{intr}] ({f2(xc)},{f2(yc)}) circle ({f2(0.7 * r)});")
    else:
        fond = "otCuivre" if v < 10 else "otOr"
        t.append(rf"\filldraw[fill={fond}, draw=otInk!70, line width=0.6pt] ({f2(xc)},{f2(yc)}) circle ({f2(r)});")
    etiq(t, xc, yc, nom_piece(v), coul="otInk", police=PIECE, sep="0pt")
    return r


def billet(t, x, y, v):
    """Billet de v centimes, coin bas gauche (x, y), à son vrai format."""
    w, h = (d * MM for d in BILLETS[v])
    t.append(rf"\filldraw[fill=otMuted!22, draw=otInk!70, line width=0.8pt, rounded corners=2pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    t.append(rf"\draw[otInk!40, line width=0.5pt, rounded corners=2pt] ({f2(x + 0.15)},{f2(y + 0.15)}) rectangle ({f2(x + w - 0.15)},{f2(y + h - 0.15)});")
    etiq(t, x + w / 2, y + h / 2, f"{v // 100} €", coul="otInk", police=GROS)
    return w, h


# ---------------------------------------------------------------------------
# Exercice 1 : la tirelire de Maëlle
# ---------------------------------------------------------------------------
PIECES1 = [v for v in sorted(EX1_TIRELIRE, reverse=True) if v < 500 for _ in range(EX1_TIRELIRE[v])]


def ex1_enonce():
    t = debut()
    t.append(rf"\filldraw[fill=otSky, draw=otNavy!40, line width=0.8pt, rounded corners=6pt] ({f2(0.2)},{f2(0.3)}) rectangle ({f2(8.5)},{f2(3.2)});")
    etiq(t, 4.35, 3.05, "dans la tirelire de Maëlle", ancre="north", coul=NAVY, police=GRAS)
    billet(t, 0.5, 0.6, 500)
    places = [(5.0, 2.0), (6.0, 2.0), (7.05, 2.0), (5.0, 1.0), (6.0, 1.0), (7.0, 1.0)]
    for v, (x, y) in zip(PIECES1, places):
        piece(t, x, y, v)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        w, h = billet(t, 0.5, 3.3, 500)
        euros = [v for v in PIECES1 if v >= 100]
        cent = [v for v in PIECES1 if v < 100]
        for k, v in enumerate(euros):
            piece(t, 4.95 + 0.95 * k, 3.3 + h / 2, v)
        xe = 4.95 + 0.95 * (len(euros) - 1) + DIAMETRES[200] / 2 * MM
        accolade_bas(t, 0.5, xe, 3.15, rf"${' + '.join(str(v // 100) for v in [500] + euros)} = {EUROS1}$ euros", coul=NAVY, police=TXT)
        xs = [1.0 + 0.95 * k for k in range(len(cent))]
        for x, v in zip(xs, cent):
            piece(t, x, 1.75, v)
        accolade_bas(t, xs[0] - 0.45, xs[-1] + 0.45, 1.25, rf"${' + '.join(str(v) for v in cent)} = {CENTIMES1}$ centimes", coul=ORANGE, police=TXT)
        etiq(t, 0.5, 0.25, rf"${EUROS1}$ euros et ${CENTIMES1}$ centimes : {prix(TOTAL1)}", ancre="west", coul="otInk", police=GRAS)
    elif q == 2:
        u, x0, y, h = 0.0085, 0.25, 1.4, 0.55
        X = lambda c: x0 + c * u  # noqa: E731
        for k in range(EUROS1):
            barre(t, X(100 * k), X(100 * (k + 1)), y, h, "otNavy!15")
            etiq(t, X(100 * k + 50), y + h / 2, "$100$", coul=NAVY, police=PETIT)
        barre(t, X(100 * EUROS1), X(TOTAL1), y, h, "otOrange!25")
        etiq(t, X(100 * EUROS1 + CENTIMES1 / 2), y + h / 2, f"${CENTIMES1}$", coul=ORANGE, police=PETIT)
        accolade_haut(t, X(0), X(100 * EUROS1), y + h + 0.08, rf"${EUROS1}$ euros : ${EUROS1} \times 100 = {100 * EUROS1}$ centimes", coul=NAVY, police=TXT)
        accolade_bas(t, X(0), X(TOTAL1), y - 0.08, rf"${100 * EUROS1} + {CENTIMES1} = {TOTAL1}$ centimes", coul="otInk", police=TXT)
    else:
        y = 1.2
        Z = lambda c: 0.7 + (c - (EX1_PRIX - 10)) * 0.75  # noqa: E731
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(Z(EX1_PRIX - 10) - 0.3)},{f2(y)}) -- ({f2(Z(EX1_PRIX) + 0.45)},{f2(y)});")
        for c in range(EX1_PRIX - 10, EX1_PRIX + 1):
            dy = 0.17 if c in (EX1_PRIX - 10, EX1_PRIX) else 0.1
            t.append(rf"\draw[otInk, line width=0.9pt] ({f2(Z(c))},{f2(y - dy)}) -- ({f2(Z(c))},{f2(y + dy)});")
        t.append(rf"\fill[{VERT}] ({f2(Z(TOTAL1))},{f2(y)}) circle (0.08);")
        for c in range(TOTAL1, EX1_PRIX):
            saut(t, Z(c), Z(c + 1) - 0.03, y + 0.06, 0.45, "$+1$")
        for c, coul, pol in ((EX1_PRIX - 10, "otInk", PETIT), (TOTAL1, VERT, GRAS), (EX1_PRIX, "otInk", GRAS)):
            etiq(t, Z(c), y - 0.22, rf"${c // 1000}\,{c % 1000:03d}$" if c >= 1000 else f"${c}$", ancre="north", coul=coul, police=pol)
        etiq(t, Z(TOTAL1), y - 0.6, "Maëlle", ancre="north", coul=VERT, police=PETIT)
        etiq(t, Z(EX1_PRIX), y - 0.6, "le puzzle", ancre="north", coul="otInk", police=PETIT)
        etiq(t, 4.4, -0.3, rf"${TOTAL1} + {EX1_PRIX - TOTAL1} = 1\,000$ : il manque ${EX1_PRIX - TOTAL1}$ centimes", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : à la boulangerie
# ---------------------------------------------------------------------------
def croissant(t, xc, yb):
    """Croissant posé : demi-couronne, ses trois sillons."""
    t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.8pt] ({f2(xc - 0.75)},{f2(yb)}) arc[start angle=180, end angle=0, radius=0.75] "
             rf"-- ({f2(xc + 0.38)},{f2(yb)}) arc[start angle=0, end angle=180, radius=0.38] -- cycle;")
    for a in (60, 90, 120):
        t.append(rf"\draw[otOrange!80!black, line width=0.6pt] ([shift={{({f2(xc)},{f2(yb)})}}]{a}:0.42) -- ([shift={{({f2(xc)},{f2(yb)})}}]{a}:0.71);")


def brioche(t, xc, yb):
    """Brioche : un gros corps et sa petite tête."""
    t.append(rf"\filldraw[fill=otOrange!45, draw=otOrange!80!black, line width=0.8pt] ({f2(xc)},{f2(yb + 0.42)}) ellipse ({f2(0.62)} and {f2(0.42)});")
    t.append(rf"\filldraw[fill=otOrange!60, draw=otOrange!80!black, line width=0.8pt] ({f2(xc)},{f2(yb + 1.0)}) circle ({f2(0.24)});")


def etiquette(t, xc, y, c):
    t.append(rf"\filldraw[fill=white, draw=otInk!70, line width=0.8pt, rounded corners=2pt] ({f2(xc - 0.8)},{f2(y)}) rectangle ({f2(xc + 0.8)},{f2(y + 0.5)});")
    etiq(t, xc, y + 0.25, prix(c), coul="otInk", police=GRAS)


def ex2_enonce():
    t = debut()
    t.append(rf"\filldraw[fill=otOrange!15, draw=otOrange!80!black, line width=0.8pt] ({f2(0.2)},{f2(0.3)}) rectangle ({f2(4.7)},{f2(0.75)});")
    etiq(t, 2.45, 0.15, "le comptoir de la boulangerie", ancre="north", coul="otMuted", police=PETIT)
    croissant(t, 1.2, 0.75)
    etiquette(t, 1.2, 1.85, EX2_CROISSANT)
    etiq(t, 1.2, 2.45, "croissant", ancre="south", coul="otInk", police=PETIT)
    brioche(t, 3.6, 0.75)
    etiquette(t, 3.6, 2.2, EX2_BRIOCHE)
    etiq(t, 3.6, 2.8, "brioche", ancre="south", coul="otInk", police=PETIT)
    w, h = billet(t, 5.0, 0.6, EX2_BILLET)
    etiq(t, 5.0 + w / 2, 0.45, "Gaspard paie avec ce billet", ancre="north", coul=NAVY, police=PETIT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        u, x0, y, h = 0.024, 0.3, 1.3, 0.55
        X = lambda c: x0 + c * u  # noqa: E731
        barre(t, X(0), X(EX2_CROISSANT), y, h, "otOrange!30")
        etiq(t, X(EX2_CROISSANT / 2), y + h / 2, f"${EX2_CROISSANT}$", coul=ORANGE, police=PETIT)
        etiq(t, X(EX2_CROISSANT / 2), y + h + 0.1, "croissant", ancre="south", coul="otMuted", police=PETIT)
        barre(t, X(EX2_CROISSANT), X(TOTAL2), y, h, "otNavy!15")
        etiq(t, X(EX2_CROISSANT + EX2_BRIOCHE / 2), y + h / 2, f"${EX2_BRIOCHE}$", coul=NAVY, police=PETIT)
        etiq(t, X(EX2_CROISSANT + EX2_BRIOCHE / 2), y + h + 0.1, "brioche", ancre="south", coul="otMuted", police=PETIT)
        accolade_bas(t, X(0), X(TOTAL2), y - 0.08, rf"${EX2_CROISSANT} + {EX2_BRIOCHE} = {TOTAL2}$ centimes, soit {prix(TOTAL2)}", coul="otInk", police=TXT)
    elif q == 2:
        y = 1.0
        u = 0.03
        D = lambda c: 0.8 + (c - TOTAL2) * u  # noqa: E731
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(D(TOTAL2) - 0.4)},{f2(y)}) -- ({f2(D(EX2_BILLET) + 0.45)},{f2(y)});")
        for c in (TOTAL2, CENTAINE2, EX2_BILLET):
            t.append(rf"\draw[otInk, line width=0.9pt] ({f2(D(c))},{f2(y - 0.12)}) -- ({f2(D(c))},{f2(y + 0.12)});")
            etiq(t, D(c), y - 0.17, f"${c}$", ancre="north", coul="otInk", police=PETIT)
        saut(t, D(TOTAL2), D(CENTAINE2) - 0.03, y + 0.06, 0.55, f"$+{CENTAINE2 - TOTAL2}$")
        saut(t, D(CENTAINE2), D(EX2_BILLET) - 0.03, y + 0.06, 0.55, f"$+{EX2_BILLET - CENTAINE2}$")
        etiq(t, D(TOTAL2), y - 0.55, "les achats", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, D(EX2_BILLET), y - 0.55, "le billet", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, 0.3, -0.2, rf"${CENTAINE2 - TOTAL2} + {EX2_BILLET - CENTAINE2} = {RENDU}$ centimes, soit {prix(RENDU)}", ancre="west", coul=VERT, police=TXT)
    else:
        rendu = []
        reste = RENDU
        for v in sorted(DIAMETRES, reverse=True):
            while reste >= v:
                rendu.append(v)
                reste -= v
        xs = [1.0 + 1.6 * k for k in range(len(rendu))]
        for k, (x, v) in enumerate(zip(xs, rendu)):
            piece(t, x, 1.5, v)
            if k:
                etiq(t, x - 0.8, 1.5, "$+$", coul="otInk", police=GRAS)
        accolade_bas(t, xs[1] - 0.45, xs[-1] + 0.45, 0.95, rf"${' + '.join(str(v) for v in rendu[1:])} = {RENDU - rendu[0]}$ centimes", coul=ORANGE, police=PETIT)
        etiq(t, 0.3, -0.05, rf"${' + '.join(str(v) for v in rendu)} = {RENDU}$ centimes : ${len(rendu)}$ pièces", ancre="west", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Monnaie};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CE1};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Compter les euros et les centimes", "Synthèse : payer, rendre la monnaie"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    for x, v in ((5.6, 200), (6.55, 100), (7.45, 50), (8.25, 10)):
        piece(t, x, 0.9, v)
    return fin(t)


FIGURES = {
    "tirelire-billet-de-5-euros-et-pieces": ex1_enonce(),
    "compter-9-euros-et-95-centimes": ex1_corrige(1),
    "9-euros-95-centimes-egal-995-centimes": ex1_corrige(2),
    "995-plus-5-egal-1000-centimes-10-euros": ex1_corrige(3),
    "boulangerie-croissant-brioche-billet-5-euros": ex2_enonce(),
    "105-plus-170-egal-275-centimes": ex2_corrige(1),
    "rendre-la-monnaie-de-275-a-500": ex2_corrige(2),
    "rendre-225-centimes-en-3-pieces": ex2_corrige(3),
    "carte-exercices-monnaie-ce1": carte(),
}
