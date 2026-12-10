# -*- coding: utf-8 -*-
"""Figures de la page « Nombres jusqu’à 1 000 : exercices corrigés de CE1 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/nombres-jusqu-a-1000-ce1 --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Code
couleur constant du CE1 : centaines en orange, dizaines en bleu, unités en
vert. Chaque carton, chaque fagot et chaque bûchette est dessiné : un fagot a
ses 10 bûchettes. Les droites graduées sont régulières (une graduation = 10 ou
1 selon la droite). ../verifier.py relit ces données et les compare à la page.

La page a 2 exercices : ex1_* (les bûchettes de la classe : écrire,
décomposer, comparer) et ex2_* (synthèse : la tombola de la kermesse).
"""
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
MINI = r"\otRegular\bfseries\fontsize{6.5}{7.5}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
GROS = r"\otRegular\bfseries\fontsize{17}{20}\selectfont"
BILLET = r"\otRegular\bfseries\fontsize{12}{14}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_CARTONS, EX1_FAGOTS, EX1_SEULES = 7, 4, 6              # la classe de Jade
EX1_ROMANE = (7, 6, 4)                                      # cartons, fagots, bûchettes seules de la classe de Romane
EX2_DEBUT, EX2_FIN = 800, 900                               # la droite de l'affiche, graduée de 10 en 10
EX2_LETTRES = {"A": 830, "B": 860, "C": 880}
EX2_AGATHE = 856
EX2_BILLETS = [856, 865, 586, 805]

ORANGE, BLEU, VERT, ROUGE = "otOrange!90!black", "otNavy", "otGreenDark", "otRed"
JADE = 100 * EX1_CARTONS + 10 * EX1_FAGOTS + EX1_SEULES
ROMANE = 100 * EX1_ROMANE[0] + 10 * EX1_ROMANE[1] + EX1_ROMANE[2]
PAS2 = (EX2_FIN - EX2_DEBUT) // 10                         # 10 : une graduation de l'affiche
BAS2 = EX2_AGATHE // 10 * 10                                # 850
HAUT2 = BAS2 + 10                                           # 860
TRIES = sorted(EX2_BILLETS)
PAS_F, W_F, DEB_F = 0.046, 0.032, 0.012                    # petits fagots des corrigés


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


def colore(n):
    """Nombre de trois chiffres, chaque chiffre à la couleur de son rang."""
    c, d, u = str(n)
    return rf"\textcolor{{{ORANGE}}}{{{c}}}\textcolor{{{BLEU}}}{{{d}}}\textcolor{{{VERT}}}{{{u}}}"


# ---------------------------------------------------------------------------
# Le matériel : cartons de 100, fagots de 10, bûchettes seules
# ---------------------------------------------------------------------------
def carton(t, x, y, w=0.8, h=0.6, ouvert=False):
    """Carton de 100 bûchettes : boîte orange marquée 100, avec son couvercle ; ouvert = vide, en pointillés."""
    if ouvert:
        t.append(rf"\draw[draw=otOrange!80!black, line width=0.8pt, dash pattern=on 2pt off 1.5pt, rounded corners=1pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
        return
    t.append(rf"\filldraw[fill=otOrange!25, draw=otOrange!80!black, line width=0.8pt, rounded corners=1pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    if h >= 0.55:
        t.append(rf"\draw[otOrange!80!black, line width=0.5pt] ({f2(x)},{f2(y + 0.78 * h)}) -- ({f2(x + w)},{f2(y + 0.78 * h)});")
        etiq(t, x + w / 2, y + 0.39 * h, "100", coul=ORANGE, police=PETIT, sep="0.5pt")
    else:
        etiq(t, x + w / 2, y + h / 2, "100", coul=ORANGE, police=MINI, sep="0.5pt")


def buchette(t, x, y, h=0.9, w=0.06):
    """Bûchette seule (une unité), debout."""
    t.append(rf"\filldraw[fill=otGreen!45, draw=otGreenDark, line width=0.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")


def fagot(t, x, y, h=0.9, pas=0.065, w=0.045, deb=0.03):
    """Fagot de 10 bûchettes serrées, tenues par un élastique (qui dépasse de `deb` de chaque côté)."""
    for k in range(10):
        t.append(rf"\filldraw[fill=otNavy!30, draw=otNavy, line width=0.4pt] ({f2(x + k * pas)},{f2(y)}) rectangle ({f2(x + k * pas + w)},{f2(y + h)});")
    t.append(rf"\fill[otRed!80!black] ({f2(x - deb)},{f2(y + 0.45 * h - 0.035)}) rectangle ({f2(x + 9 * pas + w + deb)},{f2(y + 0.45 * h + 0.035)});")
    return 9 * pas + w


# ---------------------------------------------------------------------------
# Exercice 1 : les bûchettes de la classe
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = debut()
    for k in range(EX1_CARTONS):
        carton(t, 0.3 + 1.1 * k, 2.65)
    etiq(t, (0.3 + 0.3 + 1.1 * (EX1_CARTONS - 1) + 0.8) / 2, 2.5, "cartons de $100$ bûchettes", ancre="north", coul=ORANGE, police=PETIT)
    for k in range(EX1_FAGOTS):
        larg = fagot(t, 0.3 + 0.95 * k, 0.75)
    etiq(t, (0.3 + 0.3 + 0.95 * (EX1_FAGOTS - 1) + larg) / 2, 0.6, "fagots de $10$", ancre="north", coul=BLEU, police=PETIT)
    for k in range(EX1_SEULES):
        buchette(t, 5.0 + 0.32 * k, 0.75)
    etiq(t, (5.0 + 5.0 + 0.32 * (EX1_SEULES - 1) + 0.06) / 2, 0.6, "bûchettes seules", ancre="north", coul=VERT, police=PETIT)
    return fin(t)


def tableau_cdu(t, x0, colw, yh, hh, yb, en_tete=True):
    """Grille centaines | dizaines | unités, de yb (bas) à yh + hh (haut de l'en-tête)."""
    for k, (nom, fond, coul) in enumerate((("centaines", "otOrange!20", ORANGE), ("dizaines", "otNavy!12", BLEU), ("unités", "otGreen!20", VERT))):
        xa = x0 + k * colw
        t.append(rf"\filldraw[fill={fond}, draw=otInk!70, line width=0.8pt] ({f2(xa)},{f2(yh)}) rectangle ({f2(xa + colw)},{f2(yh + hh)});")
        etiq(t, xa + colw / 2, yh + hh / 2, nom, coul=coul, police=GRAS)
        t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(xa)},{f2(yb)}) rectangle ({f2(xa + colw)},{f2(yh)});")


def ex1_corrige(q):
    t = debut()
    if q == 1:
        x0, colw = 0.3, 2.7
        tableau_cdu(t, x0, colw, 3.45, 0.5, 0.75)
        t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(x0)},{f2(1.5)}) -- ({f2(x0 + 3 * colw)},{f2(1.5)});")
        for k in range(EX1_CARTONS):
            ligne, col = divmod(k, 4)
            carton(t, x0 + 0.2 + 0.6 * col + 0.3 * ligne, 2.6 - 0.65 * ligne, w=0.5, h=0.42)
        pas, larg = 0.6, 9 * PAS_F + W_F
        for k in range(EX1_FAGOTS):
            fagot(t, x0 + colw + (colw - (EX1_FAGOTS - 1) * pas - larg) / 2 + pas * k, 2.1, h=0.75, pas=PAS_F, w=W_F, deb=DEB_F)
        for k in range(EX1_SEULES):
            buchette(t, x0 + 2 * colw + (colw - (EX1_SEULES - 1) * 0.35 - 0.05) / 2 + 0.35 * k, 2.1, h=0.75, w=0.05)
        for k, (ch, coul) in enumerate(zip(str(JADE), (ORANGE, BLEU, VERT))):
            etiq(t, x0 + colw * (k + 0.5), 1.125, ch, coul=coul, police=GROS)
        c, d, u = (int(ch) for ch in str(JADE))
        etiq(t, x0 + 1.5 * colw, 0.4, rf"${100 * c} + {10 * d} + {u} = {JADE}$", coul="otInk", police=TXT)
        mots = lettres(JADE).split("-")
        etiq(t, x0 + 1.5 * colw, -0.15, rf"\textcolor{{{ORANGE}}}{{{mots[0]}-{mots[1]}}}-\textcolor{{{BLEU}}}{{{mots[2]}}}-\textcolor{{{VERT}}}{{{mots[3]}}}",
             coul="otInk", police=GRAS)
    elif q == 2:
        # en haut : les cartons, dont celui que l'on ouvre, et les bûchettes seules
        for k in range(EX1_CARTONS):
            carton(t, 0.3 + 0.95 * k, 3.5, ouvert=(k == EX1_CARTONS - 1))
        xo = 0.3 + 0.95 * (EX1_CARTONS - 1) + 0.4
        for k in range(EX1_SEULES):
            buchette(t, 7.25 + 0.2 * k, 3.5, h=0.75, w=0.05)
        # en bas : les fagots d'avant, puis les 10 fagots du carton ouvert
        pas = 0.585
        n = EX1_FAGOTS + 10
        for k in range(n):
            larg = fagot(t, 0.3 + pas * k, 1.55, h=0.75, pas=PAS_F, w=W_F, deb=DEB_F)
        xa_new, xb_new = 0.3 + pas * EX1_FAGOTS, 0.3 + pas * (n - 1) + larg
        accolade_haut(t, xa_new, xb_new, 2.4, "le carton ouvert : $10$ fagots", coul=BLEU)
        t.append(rf"\draw[{ORANGE}, line width=1.0pt, {FLECHE}] ({f2(xo)},{f2(3.45)}) -- ({f2(xo)},{f2(3.1)});")
        accolade_bas(t, 0.3, 0.3 + pas * (EX1_FAGOTS - 1) + larg, 1.45, f"${EX1_FAGOTS}$ fagots", coul=BLEU)
        etiq(t, 4.35, 0.55, rf"${EX1_CARTONS} - 1 = {EX1_CARTONS - 1}$ cartons et ${EX1_FAGOTS} + 10 = {n}$ fagots", coul="otInk", police=TXT)
        etiq(t, 4.35, 0.05, rf"${100 * (EX1_CARTONS - 1)} + {10 * n} + {EX1_SEULES} = {JADE}$ bûchettes, comme avant", coul="otInk", police=TXT)
    else:
        xn, wn, colw = 0.3, 1.6, 2.1
        x0 = xn + wn
        tableau_cdu(t, x0, colw, 2.9, 0.5, 1.1)
        t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(xn)},{f2(1.1)}) rectangle ({f2(x0)},{f2(2.9)});")
        t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(xn)},{f2(2.0)}) -- ({f2(x0 + 3 * colw)},{f2(2.0)});")
        for nom, n, y in (("Jade", JADE, 2.45), ("Romane", ROMANE, 1.55)):
            etiq(t, xn + wn / 2, y, nom, coul="otInk", police=GRAS)
            for k, (ch, coul) in enumerate(zip(str(n), (ORANGE, BLEU, VERT))):
                etiq(t, x0 + colw * (k + 0.5), y, ch, coul=coul, police=GROS)
        # la colonne qui décide : les dizaines
        t.append(rf"\draw[{VERT}, line width=1.6pt, rounded corners=4pt] ({f2(x0 + colw + 0.1)},{f2(1.18)}) rectangle ({f2(x0 + 2 * colw - 0.1)},{f2(2.82)});")
        cj, dj, _ = (int(ch) for ch in str(JADE))
        cr, dr, _ = (int(ch) for ch in str(ROMANE))
        etiq(t, x0 + colw / 2, 0.8, rf"${cj} = {cr}$", coul="otMuted", police=TXT)
        etiq(t, x0 + 1.5 * colw, 0.8, rf"${dj} < {dr}$", coul=VERT, police=GRAS)
        etiq(t, x0 + 1.5 * colw, 0.2, rf"${JADE} < {ROMANE}$", coul=VERT, police=GRAS)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la tombola de la kermesse
# ---------------------------------------------------------------------------
def droite(t, X, y, debut_, fin_, pas, grand=()):
    """Droite graduée : un trait fléché, une graduation tous les `pas` ; grandes graduations aux valeurs de `grand`."""
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(X(debut_) - 0.25)},{f2(y)}) -- ({f2(X(fin_) + 0.35)},{f2(y)});")
    for v in range(debut_, fin_ + 1, pas):
        dy = 0.17 if v in grand else 0.1
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(X(v))},{f2(y - dy)}) -- ({f2(X(v))},{f2(y + dy)});")


def lettre(t, x, y, nom):
    etiq(t, x, y + 0.75, nom, ancre="south", coul=BLEU, police=GRAS)
    t.append(rf"\draw[{BLEU}, line width=0.9pt, {FLECHE}] ({f2(x)},{f2(y + 0.72)}) -- ({f2(x)},{f2(y + 0.2)});")


def billet(t, x, y, texte, w=1.5, h=0.7):
    """Billet de tombola : bord pointillé de la souche à gauche, numéro à droite."""
    t.append(rf"\filldraw[fill=white, draw=otMuted, line width=0.8pt, rounded corners=2pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 1.5pt off 1.5pt] ({f2(x + 0.3)},{f2(y + 0.06)}) -- ({f2(x + 0.3)},{f2(y + h - 0.06)});")
    etiq(t, x + 0.3 + (w - 0.3) / 2, y + h / 2, texte, coul="otInk", police=BILLET)


U2 = 0.073                                                   # 1 unité = 0,073 cm sur la droite de l'affiche


def XA(v):
    return 0.75 + (v - EX2_DEBUT) * U2


def ex2_enonce():
    t = debut()
    t.append(rf"\filldraw[fill=otSky, draw=otNavy!50, line width=0.8pt, rounded corners=4pt] ({f2(0.2)},{f2(1.75)}) rectangle ({f2(8.6)},{f2(4.45)});")
    etiq(t, 4.4, 4.3, "Tombola de la kermesse : numéros gagnants", ancre="north", coul=BLEU, police=GRAS)
    y = 2.55
    droite(t, XA, y, EX2_DEBUT, EX2_FIN, PAS2, grand=(EX2_DEBUT, EX2_FIN))
    for v in (EX2_DEBUT, EX2_FIN):
        etiq(t, XA(v), y - 0.22, f"${v}$", ancre="north", coul="otInk", police=PETIT)
    for nom, v in EX2_LETTRES.items():
        lettre(t, XA(v), y, nom)
    for k, n in enumerate(EX2_BILLETS):
        billet(t, 0.6 + 2.0 * k, 0.65, f"${n}$")
    etiq(t, 0.6 + (2.0 * (len(EX2_BILLETS) - 1) + 1.5) / 2, 0.5, "les billets de la famille d’Agathe", ancre="north", coul="otMuted", police=PETIT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        y = 2.0
        droite(t, XA, y, EX2_DEBUT, EX2_FIN, PAS2, grand=(EX2_DEBUT, EX2_FIN))
        trouves = set(EX2_LETTRES.values())
        for v in range(EX2_DEBUT, EX2_FIN + 1, PAS2):
            etiq(t, XA(v), y - 0.22, f"${v}$", ancre="north", coul=BLEU if v in trouves else "otMuted", police=GRAS if v in trouves else PETIT)
        for nom, v in EX2_LETTRES.items():
            lettre(t, XA(v), y, nom)
        a, c = EX2_LETTRES["A"], EX2_LETTRES["C"]
        etiq(t, 0.3, 0.95, rf"A : ${EX2_DEBUT} + {' + '.join(['10'] * ((a - EX2_DEBUT) // PAS2))} = {a}$", ancre="west", coul="otInk", police=TXT)
        etiq(t, 0.3, 0.4, rf"C : ${EX2_FIN} - {' - '.join(['10'] * ((EX2_FIN - c) // PAS2))} = {c}$", ancre="west", coul="otInk", police=TXT)
    elif q == 2:
        y1, y2 = 3.3, 1.0
        t.append(rf"\draw[otNavy!35, line width=3pt] ({f2(XA(BAS2))},{f2(y1)}) -- ({f2(XA(HAUT2))},{f2(y1)});")
        droite(t, XA, y1, EX2_DEBUT, EX2_FIN, PAS2, grand=(EX2_DEBUT, EX2_FIN))
        for v in (EX2_DEBUT, BAS2, HAUT2, EX2_FIN):
            etiq(t, XA(v), y1 - 0.22, f"${v}$", ancre="north", coul="otInk", police=PETIT)
        Z = lambda v: 0.6 + (v - BAS2) * 0.76  # noqa: E731
        for xa, xb in ((XA(BAS2), Z(BAS2)), (XA(HAUT2), Z(HAUT2))):
            t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(xa)},{f2(2.75)}) -- ({f2(xb)},{f2(2.0)});")
        t.append(rf"\draw[otNavy!35, line width=3pt] ({f2(Z(BAS2))},{f2(y2)}) -- ({f2(Z(HAUT2))},{f2(y2)});")
        droite(t, Z, y2, BAS2, HAUT2, 1, grand=(BAS2, HAUT2))
        t.append(rf"\fill[{VERT}] ({f2(Z(EX2_AGATHE))},{f2(y2)}) circle (0.08);")
        for v in range(EX2_AGATHE, HAUT2):
            saut(t, Z(v), Z(v + 1) - 0.03, y2 + 0.06, 0.45, "$+1$")
        for v, coul in ((BAS2, "otInk"), (EX2_AGATHE, VERT), (HAUT2, "otInk")):
            etiq(t, Z(v), y2 - 0.22, f"${v}$", ancre="north", coul=coul, police=GRAS if v == EX2_AGATHE else PETIT)
        etiq(t, Z(EX2_AGATHE), 0.42, "Agathe", ancre="north", coul=VERT, police=PETIT)
        etiq(t, Z(HAUT2), 0.42, "B", ancre="north", coul=BLEU, police=GRAS)
        etiq(t, 4.4, -0.3, rf"${BAS2} < {EX2_AGATHE} < {HAUT2}$ et ${EX2_AGATHE} + {HAUT2 - EX2_AGATHE} = {HAUT2}$", coul="otInk", police=TXT)
    else:
        for k, n in enumerate(TRIES):
            x = 0.3 + 2.15 * k
            billet(t, x, 1.6, colore(n))
            if k:
                etiq(t, x - 0.325, 1.95, "$<$", coul="otInk", police=GRAS)
            c, d, _ = (int(ch) for ch in str(n))
            if c == min(int(str(m)[0]) for m in TRIES) and k == 0:
                etiq(t, x + 0.75, 1.45, f"${c}$ centaines", ancre="north", coul=ORANGE, police=PETIT)
            else:
                etiq(t, x + 0.75, 1.45, f"${d}$ dizaine" + ("s" if d > 1 else ""), ancre="north", coul=BLEU, police=PETIT)
        accolade_haut(t, 0.3 + 2.15, 0.3 + 2.15 * 3 + 1.5, 2.4, f"${str(TRIES[1])[0]}$ centaines : on compare les dizaines", coul=ORANGE)
        etiq(t, 0.3 + (2.15 * 3 + 1.5) / 2, 0.55, rf"${' < '.join(str(n) for n in TRIES)}$", coul="otInk", police=GRAS)
    return fin(t)


# ---------------------------------------------------------------------------
# Les nombres en lettres (orthographe rectifiée : des traits d'union partout)
# ---------------------------------------------------------------------------
UNITES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize",
          "dix-sept", "dix-huit", "dix-neuf"]
DIZAINES = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def lettres(n):
    if n == 1000:
        return "mille"
    c, r = divmod(n, 100)
    if c:
        tete = "cent" if c == 1 else f"{UNITES[c]}-cent"
        return tete + ("s" if c > 1 else "") if r == 0 else f"{tete}-{lettres(r)}"
    if n < 20:
        return UNITES[n]
    d, u = divmod(n, 10)
    if d == 7:
        return "soixante-et-onze" if u == 1 else f"soixante-{UNITES[10 + u]}"
    if d == 8:
        return "quatre-vingts" if u == 0 else f"quatre-vingt-{UNITES[u]}"
    if d == 9:
        return f"quatre-vingt-{UNITES[10 + u]}"
    return DIZAINES[d] if u == 0 else f"{DIZAINES[d]}-et-un" if u == 1 else f"{DIZAINES[d]}-{UNITES[u]}"


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Nombres jusqu’à 1\,000};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CE1};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Écrire, décomposer, comparer", "Synthèse : droite graduée, ranger"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # le matériel : un carton, un fagot, des bûchettes seules
    carton(t, 5.0, 0.45)
    fagot(t, 6.2, 0.45)
    for k in range(3):
        buchette(t, 7.3 + 0.3 * k, 0.45)
    return fin(t)


FIGURES = {
    "buchettes-7-cartons-4-fagots-6-seules": ex1_enonce(),
    "tableau-centaines-dizaines-unites-746": ex1_corrige(1),
    "ouvrir-un-carton-6-cartons-14-fagots": ex1_corrige(2),
    "comparer-746-et-764-par-les-dizaines": ex1_corrige(3),
    "droite-graduee-de-800-a-900-tombola": ex2_enonce(),
    "lire-une-droite-graduee-de-10-en-10": ex2_corrige(1),
    "856-entre-850-et-860-plus-4": ex2_corrige(2),
    "ranger-586-805-856-865": ex2_corrige(3),
    "carte-exercices-nombres-jusqu-a-1000-ce1": carte(),
}
