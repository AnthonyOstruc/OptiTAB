# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de statistiques (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/statistiques-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : barres à l'échelle (hauteur =
valeur × échelle, même échelle pour toutes), points des axes à leur abscisse,
secteurs du diagramme circulaire à la bonne mesure d'angle, cellules du tableur
égales aux données de la page. ../verifier.py relit ces données et les compare
à la page.

La page a 4 exercices : ex1_* (moyenne, médiane, étendue d'une série de
masses), ex2_* (tableau d'effectifs : fréquences, moyenne pondérée, médiane,
diagramme circulaire), ex3_* (comparer deux séries, tableur) et ex4_* (type
brevet : précipitations de deux villes).
"""
from fractions import Fraction as F
from math import cos, radians, sin

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TABG = r"\otRegular\bfseries\fontsize{9.5}{11}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_MASSES = [148, 162, 135, 171, 183, 150, 140, 165, 150]        # masses des 9 pommes (g), dans l'ordre du panier
EX1_CALIBRE_A = 160                                               # calibre A : au moins 160 g
EX1_AJOUT = 76                                                    # dixième pomme, abîmée
EX2_VALEURS = [1, 2, 3, 4, 5]                                     # personnes dans la voiture (conducteur compris)
EX2_EFFECTIFS = [14, 9, 4, 2, 1]
EX3_INES = [12, 15, 9, 14, 13, 11, 16, 14]                       # paniers marqués lors des 8 matchs
EX3_HUGO = [5, 22, 13, 8, 20, 18, 7, 11]
EX3_SEUIL = 15                                                    # « plus de 15 paniers »
EX4_MOIS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
EX4_PLUIE = [78, 64, 55, 49, 61, 38, 22, 30, 52, 87, 95, 89]      # précipitations mensuelles de la ville A (mm)
EX4_ETE = (5, 6, 7)                                               # juin, juillet, août (rangs 0 à 11)
EX4_VILLE_B = {"moyenne": 60, "médiane": 70, "étendue": 40}

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange", "otRed"
COUL_EX2 = ["otNavy", "otGreenDark", "otOrange", "otRed", "otMuted"]


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d=1):
    """Nombre à la française : 46{,}7 ; sans décimale inutile."""
    x = F(x).limit_denominator(10 ** 6) if not isinstance(x, F) else x
    s = f"{float(x):.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def num(n):
    """Entier écrit à la française pour LaTeX : 1\\,404."""
    s = str(n)
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS_LEG, PAS_FRAC = 0.56, 1.05


def legende(t, x, y, lignes, police=LEG):
    """Lignes de texte (ancre nord-ouest) ; une ligne avec \\dfrac prend plus de place. Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS_LEG
    return y


def pastille(t, x, y, coul, texte, police=LEG):
    """Petit carré de couleur suivi d'un texte (légende de diagramme)."""
    t.append(rf"\filldraw[fill={coul}!55, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y - 0.12)}) rectangle ({f2(x + 0.24)},{f2(y + 0.12)});")
    t.append(rf"\node[anchor=west, text=otInk, font={police}, inner sep=0pt] at ({f2(x + 0.36)},{f2(y)}) {{{texte}}};")


def tiret(t, x, y, coul, texte, police=LEG):
    """Petit trait pointillé suivi d'un texte (légende d'une ligne de référence)."""
    t.append(rf"\draw[{coul}, line width=1.4pt, dash pattern=on 4pt off 2.5pt] ({f2(x)},{f2(y)}) -- ({f2(x + 0.6)},{f2(y)});")
    t.append(rf"\node[anchor=west, text=otInk, font={police}, inner sep=0pt] at ({f2(x + 0.75)},{f2(y)}) {{{texte}}};")


# ---------------------------------------------------------------------------
# Éléments de dessin
# ---------------------------------------------------------------------------
def axe_y(t, x0, y0, k, vmax, ticks, titre=None, fmt=str):
    """Axe vertical gradué (petits traits, pas de quadrillage) ; titre au-dessus de la flèche."""
    haut = y0 + vmax * k + 0.3
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y0)}) -- ({f2(x0)},{f2(haut)});")
    for g in ticks:
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0 - 0.08)},{f2(y0 + g * k)}) -- ({f2(x0)},{f2(y0 + g * k)});")
        etiq(t, x0 - 0.13, y0 + g * k, fmt(g), ancre="east", coul="otMuted", police=PETIT)
    if titre:
        etiq(t, x0, haut + 0.08, titre, ancre="south west", coul="otMuted", police=PETIT, extra=", xshift=-4pt")


def barres(t, x0, y0, valeurs, etiquettes, k, pas, larg, couleurs=None, valeurs_ecrites=None, pale=None):
    """Barres de hauteur valeur × k (même échelle) ; étiquettes sous l'axe ; valeurs au-dessus si demandé.
    Renvoie les abscisses des centres des barres et la fin de l'axe."""
    xfin = x0 + 0.25 + pas * len(valeurs)
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) -- ({f2(xfin)},{f2(y0)});")
    centres = []
    for i, (v, e) in enumerate(zip(valeurs, etiquettes)):
        x = x0 + 0.25 + pas * i + (pas - larg) / 2
        coul = (couleurs or [NAVY] * len(valeurs))[i]
        fond = f"{coul}!{(pale or {}).get(i, 55)}"
        t.append(rf"\filldraw[fill={fond}, draw={coul}, line width=0.8pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + float(v) * k)});")
        if e is not None:
            etiq(t, x + larg / 2, y0 - 0.1, e, ancre="north", coul="otInk", police=PETIT)
        if valeurs_ecrites and valeurs_ecrites[i] is not None:
            etiq(t, x + larg / 2, y0 + float(v) * k + 0.07, valeurs_ecrites[i], ancre="south", coul=coul if coul != NAVY else "otInk", police=PETIT)
        centres.append(x + larg / 2)
    return centres, xfin


def ligne_ref(t, x0, x1, y, coul=ROUGE):
    t.append(rf"\draw[{coul}, line width=1.4pt, dash pattern=on 4pt off 2.5pt] ({f2(x0)},{f2(y)}) -- ({f2(x1)},{f2(y)});")


def rangee(t, x0, y0, valeurs, larg, haut=0.56, marques=(), coul_marque=ORANGE, rangs=True, police=TAB, couleurs=None):
    """Série rangée : une case par valeur (texte au centre), rang au-dessus ; cases marquées en couleur."""
    for i, v in enumerate(valeurs):
        x = x0 + i * larg
        if i in marques:
            t.append(rf"\filldraw[fill={coul_marque}!30, draw={coul_marque}, line width=1.2pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + haut)});")
        else:
            fond = f"{couleurs[i]}!14" if couleurs else "white"
            bord = couleurs[i] if couleurs else "otMuted"
            t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + haut)});")
        etiq(t, x + larg / 2, y0 + haut / 2, f"${v}$" if not isinstance(v, str) else v, police=police, coul="otInk")
        if rangs:
            etiq(t, x + larg / 2, y0 + haut + 0.06, f"{i + 1}", ancre="south", coul="otMuted", police=PETIT)
    return x0 + len(valeurs) * larg


def accolade_bas(t, xa, xb, y, texte, coul="otMuted"):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=PETIT)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted"):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=PETIT)


def axe_x(t, x0, y0, vmin, vmax, k, ticks, titre=None):
    """Axe horizontal gradué de vmin à vmax (abscisse x0 + (v − vmin) × k) ; graduations dessous."""
    xa, xb = x0, x0 + (vmax - vmin) * k
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(xa - 0.15)},{f2(y0)}) -- ({f2(xb + 0.35)},{f2(y0)});")
    for g in ticks:
        x = x0 + (g - vmin) * k
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x)},{f2(y0 - 0.08)}) -- ({f2(x)},{f2(y0 + 0.08)});")
        etiq(t, x, y0 - 0.13, f"{g}", ancre="north", coul="otMuted", police=PETIT)
    if titre:
        etiq(t, xb + 0.35, y0 - 0.13, titre, ancre="north east", coul="otMuted", police=PETIT, extra=", yshift=-11pt")
    return lambda v: x0 + (v - vmin) * k


def point(t, x, y, coul=NAVY, r=0.085):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def points_empiles(t, X, y0, valeurs, couleur_de, pas=0.21, depart=0.2):
    """Un point par valeur au-dessus de l'axe ; les valeurs égales s'empilent."""
    vus = {}
    for v in valeurs:
        n = vus.get(v, 0)
        vus[v] = n + 1
        point(t, X(v), y0 + depart + n * pas, couleur_de(v))


def cellule(t, x, y, larg, haut, texte="", fond="white", bord="otRule", police=TAB, coul="otInk", ancre="center", epais=0.6):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width={epais}pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        if ancre == "west":
            etiq(t, x + 0.12, y + haut / 2, texte, ancre="west", coul=coul, police=police)
        else:
            etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


# ---------------------------------------------------------------------------
# Exercice 1 : masses de neuf pommes
# ---------------------------------------------------------------------------
K1 = 0.0155          # cm par gramme
PAS1, LARG1 = 0.8, 0.5


def ex1_barres(t, moyenne=False):
    axe_y(t, 0, 0, K1, 200, [0, 50, 100, 150, 200], titre="masse (g)")
    noms = [f"P{i + 1}" for i in range(len(EX1_MASSES))]
    ecrites = None if moyenne else [f"${m}$" for m in EX1_MASSES]
    centres, xfin = barres(t, 0, 0, EX1_MASSES, noms, K1, PAS1, LARG1, valeurs_ecrites=ecrites)
    return centres, xfin


def ex1_enonce():
    t = debut()
    ex1_barres(t)
    etiq(t, 0, -0.62, "les neuf pommes du panier, de P1 à P9", ancre="north west", coul="otMuted", police=PETIT)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    srt = sorted(EX1_MASSES)
    if q == 1:
        moy = F(sum(EX1_MASSES), len(EX1_MASSES))
        centres, xfin = ex1_barres(t, moyenne=True)
        ligne_ref(t, 0, xfin, float(moy) * K1)
        tiret(t, 0.1, -0.75, ROUGE, rf"moyenne : ${num(sum(EX1_MASSES))} \div {len(EX1_MASSES)} = {dec(moy)}$ g")
        legende(t, 0.1, -1.15, [("otMuted", r"ce qui dépasse la ligne comble ce qui manque")], police=PETIT)
    elif q == 2:
        fin_x = rangee(t, 0, 0, srt, 0.86, marques={4})
        accolade_bas(t, 0.03, 4 * 0.86 - 0.03, -0.1, "4 valeurs")
        accolade_bas(t, 5 * 0.86 + 0.03, fin_x - 0.03, -0.1, "4 valeurs")
        etiq(t, 4.5 * 0.86, -0.12, r"$\uparrow$", ancre="north", coul=ORANGE, police=TXT)
        legende(t, 0, -0.95, [(ORANGE, rf"médiane : la $5^{{\text{{e}}}}$ valeur sur $9$, soit ${srt[4]}$ g"),
                             ("otMuted", r"masses rangées dans l’ordre croissant")])
    elif q == 3:
        X = axe_x(t, 0.3, 0, 130, 190, 0.125, [130, 140, 150, 160, 170, 180, 190])
        points_empiles(t, X, 0, EX1_MASSES, lambda v: VERT if v >= EX1_CALIBRE_A else NAVY)
        lo, hi = min(EX1_MASSES), max(EX1_MASSES)
        yf = 0.95
        t.append(rf"\draw[{ROUGE}, line width=1pt, {{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({f2(X(lo))},{f2(yf)}) -- ({f2(X(hi))},{f2(yf)});")
        t.append(rf"\draw[{ROUGE}, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(X(lo))},{f2(0.32)}) -- ({f2(X(lo))},{f2(yf)});")
        t.append(rf"\draw[{ROUGE}, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(X(hi))},{f2(0.32)}) -- ({f2(X(hi))},{f2(yf)});")
        etiq(t, (X(lo) + X(hi)) / 2, yf + 0.08, rf"étendue : ${hi} - {lo} = {hi - lo}$ g", ancre="south", coul=ROUGE, police=TXT)
        nA = sum(1 for m in EX1_MASSES if m >= EX1_CALIBRE_A)
        t.append(rf"\draw[{VERT}, line width=2.6pt, line cap=butt] ({f2(X(EX1_CALIBRE_A))},{f2(-0.62)}) -- ({f2(X(190))},{f2(-0.62)});")
        legende(t, 0, -0.95, [(VERT, rf"calibre A (au moins ${EX1_CALIBRE_A}$ g) : ${nA}$ pommes sur ${len(EX1_MASSES)}$"),
                             (NAVY, rf"les ${len(EX1_MASSES) - nA}$ autres pèsent moins de ${EX1_CALIBRE_A}$ g (masses en g)")])
    elif q == 4:
        avant, apres = srt, sorted(EX1_MASSES + [EX1_AJOUT])
        etiq(t, 0, 0.28 + 0.56 / 2 + 1.05, "avant", ancre="east", coul="otMuted", police=PETIT, extra=", xshift=-2pt")
        rangee(t, 0, 1.05 + 0.28, avant, 0.78, marques={4}, rangs=False)
        etiq(t, 0, 0.28, "après", ancre="east", coul="otMuted", police=PETIT, extra=", xshift=-2pt")
        rangee(t, 0, 0, apres, 0.78, marques={4, 5}, rangs=False,
               couleurs=[ROUGE if v == EX1_AJOUT else "otMuted" for v in apres])
        m1, m2 = F(sum(avant), len(avant)), F(sum(apres), len(apres))
        med2 = F(apres[4] + apres[5], 2)
        legende(t, -0.7, -0.25, [(ROUGE, rf"avec la pomme de ${EX1_AJOUT}$ g : moyenne ${dec(m1)}$ g $\to$ ${dec(m2)}$ g"),
                                 (ORANGE, rf"médiane : ${avant[4]}$ g $\to$ $\dfrac{{{apres[4]} + {apres[5]}}}{{2}} = {dec(med2)}$ g")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : personnes par voiture
# ---------------------------------------------------------------------------
K2 = 0.19
PAS2, LARG2 = 1.25, 0.55


def ex2_enonce():
    t = debut()
    axe_y(t, 0, 0, K2, 15, [0, 5, 10, 15], titre="nombre de voitures")
    barres(t, 0, 0, EX2_EFFECTIFS, [f"${v}$" for v in EX2_VALEURS], K2, PAS2, LARG2, valeurs_ecrites=[f"${n}$" for n in EX2_EFFECTIFS])
    etiq(t, 0.25 + 2.5 * PAS2, -0.55, "personnes dans la voiture (conducteur compris)", ancre="north", coul="otMuted", police=PETIT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    N = sum(EX2_EFFECTIFS)
    freqs = [F(100 * n, N) for n in EX2_EFFECTIFS]
    if q == 1:
        k = 0.056
        axe_y(t, 0, 0, k, 50, [0, 10, 20, 30, 40, 50], titre=r"fréquence (\%)")
        couleurs = [NAVY, NAVY, VERT, VERT, VERT]
        barres(t, 0, 0, [float(f) for f in freqs], [f"${v}$" for v in EX2_VALEURS], k, PAS2, LARG2, couleurs=couleurs,
               valeurs_ecrites=[rf"${dec(f)}$ \%" for f in freqs])
        au_moins_3 = sum(EX2_EFFECTIFS[2:])
        legende(t, 0, -0.62, [("otInk", rf"effectif total : ${' + '.join(map(str, EX2_EFFECTIFS))} = {N}$ voitures"),
                             (VERT, rf"au moins $3$ personnes : ${au_moins_3}$ voitures, soit $\approx {dec(F(100 * au_moins_3, N))}$ \%")])
    elif q == 2:
        lc, cc, h = 2.25, 0.95, 0.5
        lignes = [("personnes", [f"${v}$" for v in EX2_VALEURS] + ["Total"]),
                  ("effectif", [f"${n}$" for n in EX2_EFFECTIFS] + [f"${N}$"]),
                  ("produit", [f"${v} \\times {n} = {v * n}$" if False else f"${v * n}$" for v, n in zip(EX2_VALEURS, EX2_EFFECTIFS)]
                   + [f"${sum(v * n for v, n in zip(EX2_VALEURS, EX2_EFFECTIFS))}$"])]
        for r, (titre, cases) in enumerate(lignes):
            y = (len(lignes) - 1 - r) * h
            cellule(t, 0, y, lc, h, titre, fond="otSky", police=TABG, ancre="west")
            for c, texte in enumerate(cases):
                total = c == len(cases) - 1
                cellule(t, lc + c * cc, y, cc, h, texte, fond=("otOrange!22" if total and r == 2 else "otSky" if total else "white"),
                        police=TABG if total else TAB)
        etiq(t, lc - 0.05, len(lignes) * h + 0.06, r"produit = personnes $\times$ effectif", ancre="south west", coul="otMuted", police=PETIT)
        tot = sum(v * n for v, n in zip(EX2_VALEURS, EX2_EFFECTIFS))
        legende(t, 0, -0.3, [(ORANGE, rf"moyenne : ${tot} \div {N} = {dec(F(tot, N))}$ personne par voiture"),
                             ("otMuted", r"on divise par le nombre de voitures, pas par $5$")])
    elif q == 3:
        serie = [v for v, n in zip(EX2_VALEURS, EX2_EFFECTIFS) for _ in range(n)]
        c, g = 0.235, 0.028
        for i, v in enumerate(serie):
            x = i * (c + g)
            coul = COUL_EX2[v - 1]
            if i in (14, 15):
                t.append(rf"\filldraw[fill={ORANGE}, draw=otInk, line width=0.9pt] ({f2(x)},0) rectangle ({f2(x + c)},{f2(c)});")
            else:
                t.append(rf"\filldraw[fill={coul}!45, draw={coul}, line width=0.5pt] ({f2(x)},0) rectangle ({f2(x + c)},{f2(c)});")
        accolade_haut(t, 14 * (c + g), 16 * (c + g) - g, c + 0.07, rf"$15^{{\text{{e}}}}$ et $16^{{\text{{e}}}}$ : $2$ personnes", coul=ORANGE)
        debut_g = 0
        for v, n in zip(EX2_VALEURS, EX2_EFFECTIFS):
            xa, xb = debut_g * (c + g), (debut_g + n) * (c + g) - g
            etiq(t, (xa + xb) / 2, -0.08, f"${v}$", ancre="north", coul=COUL_EX2[v - 1], police=PETIT)
            debut_g += n
        cumul, s = [], 0
        for n in EX2_EFFECTIFS:
            s += n
            cumul.append(s)
        legende(t, 0, -0.62, [("otInk", r"les $30$ voitures, rangées dans l’ordre"),
                             ("otMuted", rf"effectifs cumulés : ${' \\,;\\ '.join(map(str, cumul))}$"),
                             (ORANGE, rf"médiane : $\dfrac{{2 + 2}}{{2}} = 2$ personnes")])
    elif q == 4:
        r = 1.5
        cx, cy = 3.0, 0
        angles = [F(360 * n, N) for n in EX2_EFFECTIFS]
        # secteurs dans le sens direct : 5, 4, 3, 2, 1 (les petits à droite, étiquettes empilées)
        depart = -15
        a = depart
        ordre = [4, 3, 2, 1, 0]
        for i in ordre:
            b = a + float(angles[i])
            coul = COUL_EX2[i]
            t.append(rf"\filldraw[fill={coul}!55, draw=white, line width=1pt] ({f2(cx)},{f2(cy)}) -- ++({f2(a)}:{f2(r)}) arc[start angle={f2(a)}, end angle={f2(b)}, radius={f2(r)}] -- cycle;")
            m = radians((a + b) / 2)
            xr, yr = cx + (r + 0.12) * cos(m), cy + (r + 0.12) * sin(m)
            ca, sa = cos(m), sin(m)
            ancre = ("west" if ca > 0.35 else "east" if ca < -0.35 else "")
            ancre = ("south " if sa > 0.35 else "north " if sa < -0.35 else "") + ancre
            ancre = ancre.strip() or "west"
            texte = rf"${EX2_VALEURS[i]}$ : ${dec(angles[i])}^\circ$"
            etiq(t, xr, yr, texte, ancre=ancre, coul=coul if coul != "otMuted" else "otInk", police=TXT)
            a = b
        legende(t, 0.1, -2.4, [("otInk", r"angle = fréquence $\times\ 360^\circ$"),
                                ("otMuted", rf"conducteur seul : $\dfrac{{{EX2_EFFECTIFS[0]}}}{{{N}}} \times 360^\circ = {dec(angles[0])}^\circ$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : paniers d'Inès et de Hugo, tableur
# ---------------------------------------------------------------------------
TAB_LARG = [0.55, 1.8, 3.05, 3.05]       # colonne des numéros, A, B, C
TAB_H = 0.47


def tableur(t, formule=None, surligne_c=()):
    """Feuille de tableur : ligne 1 = titres, lignes 2 à 9 = matchs, ligne 10 = moyenne."""
    xs = [0]
    for w in TAB_LARG:
        xs.append(xs[-1] + w)
    lignes = [["Match", "Inès", "Hugo"]] + [[f"Match {i + 1}", f"{a}", f"{b}"] for i, (a, b) in enumerate(zip(EX3_INES, EX3_HUGO))]
    lignes.append(["Moyenne", formule[0] if formule else "", formule[1] if formule else ""])
    n = len(lignes)
    y_haut = (n + 1) * TAB_H
    # en-tête des colonnes
    cellule(t, xs[0], y_haut - TAB_H, TAB_LARG[0], TAB_H, "", fond="otRule!60", bord="otMuted!70")
    for j, lettre in enumerate("ABC"):
        cellule(t, xs[j + 1], y_haut - TAB_H, TAB_LARG[j + 1], TAB_H, lettre, fond="otRule!60", bord="otMuted!70", police=TABG, coul="otMuted")
    for i, ligne in enumerate(lignes):
        y = y_haut - (i + 2) * TAB_H
        cellule(t, xs[0], y, TAB_LARG[0], TAB_H, f"{i + 1}", fond="otRule!60", bord="otMuted!70", police=PETIT, coul="otMuted")
        for j, texte in enumerate(ligne):
            fond, police, coul = "white", TAB, "otInk"
            if i == 0:
                fond, police = "otSky", TABG
            if j == 2 and 1 <= i <= 8 and (i - 1) in surligne_c:
                fond = "otOrange!30"
            if i == n - 1 and j >= 1 and formule:
                fond, coul = "otGreen!18", VERT
            if texte.startswith("="):
                texte, police = texte.replace("=", r"$=$", 1), PETIT
            cellule(t, xs[j + 1], y, TAB_LARG[j + 1], TAB_H, texte, fond=fond, bord="otMuted!70", police=police, coul=coul,
                    ancre="west" if j == 0 else "center")
    return xs[-1]


def ex3_enonce():
    t = debut()
    tableur(t)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        k = 0.27
        for nom, serie, y0, coul in (("Inès", EX3_INES, 1.75, NAVY), ("Hugo", EX3_HUGO, 0, VERT)):
            X = axe_x(t, 1.0, y0, 0, 25, k, [0, 5, 10, 15, 20, 25])
            etiq(t, 0.62, y0 + 0.3, nom, ancre="east", coul=coul, police=GRAS)
            points_empiles(t, X, y0, serie, lambda v, c=coul: c)
            moy = F(sum(serie), len(serie))
            t.append(rf"\draw[{ROUGE}, line width=1.2pt] ({f2(X(moy))},{f2(y0 + 0.12)}) -- ({f2(X(moy))},{f2(y0 + 0.75)});")
        legende(t, 0.1, -0.7, [(ROUGE, r"trait rouge : la moyenne, $13$ paniers"),
                              ("otMuted", r"$104 \div 8 = 13$ dans les deux cas")])
    elif q == 2:
        for nom, serie, y0, coul in (("Inès", EX3_INES, 1.35, NAVY), ("Hugo", EX3_HUGO, 0, VERT)):
            s = sorted(serie)
            etiq(t, -0.05, y0 + 0.28, nom, ancre="east", coul=coul, police=GRAS)
            rangee(t, 0, y0, s, 0.8, marques={3, 4}, rangs=(y0 > 0))
        si, sh = sorted(EX3_INES), sorted(EX3_HUGO)
        legende(t, -1.0, -0.3, [(ORANGE, rf"Inès : $\dfrac{{{si[3]} + {si[4]}}}{{2}} = {dec(F(si[3] + si[4], 2))}$ \quad Hugo : $\dfrac{{{sh[3]} + {sh[4]}}}{{2}} = {dec(F(sh[3] + sh[4], 2))}$"),
                                ("otMuted", r"$8$ valeurs : la médiane est entre la $4^{\text{e}}$ et la $5^{\text{e}}$")])
    elif q == 3:
        k = 0.27
        X = axe_x(t, 1.0, 0, 0, 25, k, [0, 5, 10, 15, 20, 25], titre="paniers")
        for nom, serie, y, coul in (("Inès", EX3_INES, 1.55, NAVY), ("Hugo", EX3_HUGO, 0.7, VERT)):
            lo, hi = min(serie), max(serie)
            etiq(t, 0.62, y, nom, ancre="east", coul=coul, police=GRAS)
            t.append(rf"\draw[{coul}, line width=3pt, line cap=butt] ({f2(X(lo))},{f2(y)}) -- ({f2(X(hi))},{f2(y)});")
            point(t, X(lo), y, coul, 0.1)
            point(t, X(hi), y, coul, 0.1)
            etiq(t, X(lo) - 0.14, y, f"${lo}$", ancre="east", coul=coul, police=PETIT)
            etiq(t, X(hi) + 0.14, y, f"${hi}$", ancre="west", coul=coul, police=PETIT)
        legende(t, 0.1, -0.75, [(NAVY, rf"Inès : ${max(EX3_INES)} - {min(EX3_INES)} = {max(EX3_INES) - min(EX3_INES)}$ paniers d’écart"),
                               (VERT, rf"Hugo : ${max(EX3_HUGO)} - {min(EX3_HUGO)} = {max(EX3_HUGO) - min(EX3_HUGO)}$ paniers d’écart")])
    elif q == 4:
        au_dessus = [i for i, v in enumerate(EX3_HUGO) if v > EX3_SEUIL]
        tableur(t, formule=("=MOYENNE(B2:B9)", "=MOYENNE(C2:C9)"), surligne_c=au_dessus)
        n = len(au_dessus)
        legende(t, 0, -0.25, [(VERT, r"ligne 10 : la moyenne de chaque colonne"),
                             (ORANGE, rf"Hugo, plus de ${EX3_SEUIL}$ paniers : ${n}$ matchs sur $8$"),
                             (ORANGE, rf"${n} \div 8 = {dec(F(n, 8), 3)}$, soit ${dec(F(100 * n, 8))}$ \%")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : précipitations mensuelles (type brevet)
# ---------------------------------------------------------------------------
K4 = 0.03
PAS4, LARG4 = 0.54, 0.36


def ex4_barres(t, couleurs=None, ecrites=None, pale=None):
    axe_y(t, 0, 0, K4, 100, [0, 20, 40, 60, 80, 100], titre="précipitations (mm)")
    return barres(t, 0, 0, EX4_PLUIE, [f"{m}" for m in EX4_MOIS], K4, PAS4, LARG4, couleurs=couleurs, valeurs_ecrites=ecrites, pale=pale)


def ex4_enonce():
    t = debut()
    ex4_barres(t, ecrites=[f"${v}$" for v in EX4_PLUIE])
    etiq(t, 0, -0.55, "ville A, de janvier (J) à décembre (D)", ancre="north west", coul="otMuted", police=PETIT)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    lo, hi = min(EX4_PLUIE), max(EX4_PLUIE)
    if q == 1:
        coul = [ROUGE if v == hi else VERT if v == lo else NAVY for v in EX4_PLUIE]
        ecr = [f"${v}$" if v in (lo, hi) else None for v in EX4_PLUIE]
        pale = {i: 20 for i, v in enumerate(EX4_PLUIE) if v not in (lo, hi)}
        centres, xfin = ex4_barres(t, couleurs=coul, ecrites=ecr, pale=pale)
        xa = xfin + 0.25
        for v, c in ((hi, ROUGE), (lo, VERT)):
            i = EX4_PLUIE.index(v)
            t.append(rf"\draw[{c}, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(centres[i] + LARG4 / 2 + 0.05)},{f2(v * K4)}) -- ({f2(xa + 0.1)},{f2(v * K4)});")
        t.append(rf"\draw[{ROUGE}, line width=1pt, {{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({f2(xa)},{f2(lo * K4)}) -- ({f2(xa)},{f2(hi * K4)});")
        etiq(t, xa + 0.12, (lo + hi) / 2 * K4, rf"${hi - lo}$ mm", ancre="west", coul=ROUGE, police=TXT)
        legende(t, 0.1, -0.62, [(ROUGE, rf"mois le plus pluvieux : novembre, ${hi}$ mm"),
                               (VERT, rf"le moins pluvieux : juillet, ${lo}$ mm"),
                               ("otInk", rf"étendue : ${hi} - {lo} = {hi - lo}$ mm")])
    elif q == 2:
        coul = [ORANGE if i in EX4_ETE else NAVY for i in range(12)]
        centres, xfin = ex4_barres(t, couleurs=coul)
        moy = F(sum(EX4_PLUIE), 12)
        ligne_ref(t, 0, xfin, float(moy) * K4)
        ete = sum(EX4_PLUIE[i] for i in EX4_ETE)
        tiret(t, 0.1, -0.75, ROUGE, rf"moyenne : ${num(sum(EX4_PLUIE))} \div 12 = {dec(moy)}$ mm")
        legende(t, 0.1, -1.1, [(ORANGE, rf"été : ${' + '.join(str(EX4_PLUIE[i]) for i in EX4_ETE)} = {ete}$ mm"),
                               (ORANGE, rf"${ete} \div {num(sum(EX4_PLUIE))} = {dec(F(ete, sum(EX4_PLUIE)), 3)}$, soit ${dec(F(100 * ete, sum(EX4_PLUIE)))}$ \% de l’année")])
    elif q == 3:
        s = sorted(EX4_PLUIE)
        fin_x = rangee(t, 0, 0, s, 0.66, marques={5, 6})
        accolade_bas(t, 0.03, 5 * 0.66 - 0.03, -0.1, "5 mois")
        accolade_bas(t, 7 * 0.66 + 0.03, fin_x - 0.03, -0.1, "5 mois")
        legende(t, 0, -0.95, [(ORANGE, rf"médiane : $\dfrac{{{s[5]} + {s[6]}}}{{2}} = {dec(F(s[5] + s[6], 2))}$ mm"),
                             ("otMuted", r"les $12$ mois rangés du moins au plus pluvieux")])
    elif q == 4:
        moy = F(sum(EX4_PLUIE), 12)
        s = sorted(EX4_PLUIE)
        A = {"moyenne": moy, "médiane": F(s[5] + s[6], 2), "étendue": max(EX4_PLUIE) - min(EX4_PLUIE)}
        k = 0.032
        axe_y(t, 0, 0, k, 80, [0, 20, 40, 60, 80], titre="mm")
        xfin = 0.25 + 3 * 2.2
        t.append(rf"\draw[otInk, line width=0.9pt] (0,0) -- ({f2(xfin)},0);")
        for g, cle in enumerate(("moyenne", "médiane", "étendue")):
            x0 = 0.25 + g * 2.2 + 0.35
            for j, (val, coul) in enumerate(((A[cle], NAVY), (EX4_VILLE_B[cle], ORANGE))):
                x = x0 + j * 0.7
                t.append(rf"\filldraw[fill={coul}!55, draw={coul}, line width=0.8pt] ({f2(x)},0) rectangle ({f2(x + 0.55)},{f2(float(val) * k)});")
                etiq(t, x + 0.275, float(val) * k + 0.07, f"${dec(val)}$", ancre="south", coul="otInk" if coul == NAVY else ORANGE, police=PETIT)
            etiq(t, x0 + 0.625, -0.1, cle, ancre="north", coul="otInk", police=PETIT)
        pastille(t, 0.2, -0.85, NAVY, "ville A")
        pastille(t, 2.4, -0.85, ORANGE, "ville B")
        legende(t, 0.1, -1.3, [("otInk", r"même total : $12 \times 60 = 720$ mm par an"),
                              ("otMuted", r"étendue de B plus petite : pluie plus régulière")], police=TXT)
    return fin(t)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Statistiques};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Moyenne, médiane, étendue", "Effectifs et fréquences", "Comparer deux séries", "Type brevet : la pluie"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    vals = [3, 5, 4, 7, 6]
    for i, v in enumerate(vals):
        x = 5.85 + i * 0.48
        t.append(rf"\filldraw[fill=otNavy!55, draw=otNavy, line width=0.7pt] ({x:.2f},0.9) rectangle ({x + 0.32:.2f},{0.9 + v * 0.36:.2f});")
    t.append(r"\draw[otInk, line width=0.9pt] (5.7,0.9) -- (8.35,0.9);")
    t.append(rf"\draw[otRed, line width=1.4pt, dash pattern=on 4pt off 2.5pt] (5.7,{0.9 + 5 * 0.36:.2f}) -- (8.35,{0.9 + 5 * 0.36:.2f});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "masses-de-neuf-pommes-diagramme-en-barres": ex1_enonce(),
    "masse-moyenne-des-pommes-156-g": ex1_corrige(1),
    "mediane-des-masses-5e-valeur-150-g": ex1_corrige(2),
    "etendue-48-g-et-pommes-de-calibre-a": ex1_corrige(3),
    "dixieme-pomme-de-76-g-moyenne-et-mediane": ex1_corrige(4),
    "nombre-de-personnes-par-voiture-diagramme-en-batons": ex2_enonce(),
    "frequences-en-pourcentage-des-voitures": ex2_corrige(1),
    "moyenne-ponderee-57-personnes-pour-30-voitures": ex2_corrige(2),
    "mediane-15e-et-16e-voitures-2-personnes": ex2_corrige(3),
    "diagramme-circulaire-angles-168-108-48-24-12-degres": ex2_corrige(4),
    "tableur-paniers-de-ines-et-de-hugo-sur-8-matchs": ex3_enonce(),
    "meme-moyenne-13-paniers-pour-ines-et-hugo": ex3_corrige(1),
    "medianes-13-5-et-12-des-deux-series": ex3_corrige(2),
    "etendues-7-et-17-paniers-regularite": ex3_corrige(3),
    "formule-moyenne-du-tableur-et-matchs-de-plus-de-15-paniers": ex3_corrige(4),
    "precipitations-mensuelles-de-la-ville-a": ex4_enonce(),
    "mois-le-plus-pluvieux-et-etendue-73-mm": ex4_corrige(1),
    "moyenne-60-mm-et-pluie-de-l-ete-12-5-pourcent": ex4_corrige(2),
    "mediane-58-mm-des-precipitations": ex4_corrige(3),
    "comparer-les-villes-a-et-b-moyenne-mediane-etendue": ex4_corrige(4),
    "carte-exercices-statistiques-3e": carte(),
}
