# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de pourcentages (Seconde) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/pourcentages-seconde --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : barres partant de zéro et à la
même échelle dans un schéma, 35 cases sur 100, aires proportionnelles aux
effectifs (proportion de proportion), chaînes de coefficients multiplicateurs
exactes. ../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (proportions : un marathon), ex2_* (taux
d'évolution et coefficient multiplicateur : un musée), ex3_* (évolutions
successives et réciproques : une chaîne de vidéos) et ex4_* (type bac : le tri
des déchets d'une commune).
"""
from fractions import Fraction as F
from math import radians, sin

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_PARTANTS, EX1_FEMMES = 3200, 1120                 # coureurs au départ, dont femmes
EX1_ARRIVEE = 85                                      # % des partants à l'arrivée
EX1_PREMIER = 40                                      # % des femmes qui courent leur premier marathon
EX1_AVANT_FEMMES, EX1_AVANT_PART = 1368, 36           # l’an dernier : 1 368 femmes, 36 % des partants
EX2_VISITEURS = {2023: 62500, 2024: 70000}
EX2_BAISSE = 6                                        # % de baisse en 2025
EX2_BILLET, EX2_HAUSSE_BILLET = F(1380, 100), 15      # billet 2024 (€) après une hausse de 15 %
EX2_SCOLAIRES = (8400, 7140)                          # visites scolaires 2024, 2025
EX3_DEPART = 48000                                    # abonnés au 1er janvier
EX3_JANVIER, EX3_FEVRIER = 40, -25                    # taux de janvier, de février (%)
EX3_ESPOIR, EX3_MOIS = 10, 3                          # hypothèse : +10 % par mois pendant 3 mois
EX3_PANNE = F(-375, 10)                               # mars : −37,5 %
EX3_FIN = 60480                                       # abonnés au 31 décembre
EX4_TOTAL, EX4_TRIES = 5000, 1500                     # 2022 : déchets (t), dont triés
EX4_EVOL_TOTAL, EX4_EVOL_TRI = -4, 20                 # 2023 : évolutions (%)
EX4_OBJECTIF = 45                                     # 2024 : part triée visée (%), total encore −4 %

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange", "otRed"


def coef(t):
    return 1 + F(t) / 100


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d=2):
    """Nombre à la française, au plus d décimales, sans zéro inutile : 1{,}12 ; 37{,}5 ; 12."""
    s = f"{float(x):.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def prix(x):
    return f"{float(x):.2f}".replace(".", "{,}")


def num(x, d=2):
    """Nombre avec séparateur de milliers : 3\\,200 ; 2\\,073{,}6."""
    s = dec(x, d)
    e, _, r = s.partition("{,}")
    neg = e.startswith("-")
    e = e.lstrip("-")
    if len(e) > 3:
        e = f"{e[:-3]}\\,{e[-3:]}"
    return ("-" if neg else "") + e + ("{,}" + r if r else "")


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


def pastille(t, x, y, coul, texte, police=LEG, pale=40):
    t.append(rf"\filldraw[fill={coul}!{pale}, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y - 0.12)}) rectangle ({f2(x + 0.24)},{f2(y + 0.12)});")
    t.append(rf"\node[anchor=west, text=otInk, font={police}, inner sep=0pt] at ({f2(x + 0.36)},{f2(y)}) {{{texte}}};")


def cellule(t, x, y, larg, haut, texte="", fond="white", bord="otMuted!70", police=TAB, coul="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def barre(t, x, y0, larg, h, coul, pale=40, epais=0.8):
    t.append(rf"\filldraw[fill={coul}!{pale}, draw={coul}, line width={epais}pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + h)});")


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def crochet(t, xa, ya, xb, yb, yh, texte, coul):
    """Flèche en crochet au-dessus de deux barres : de (xa, ya) monte à yh, va en xb, descend en (xb, yb)."""
    t.append(rf"\draw[{coul}, line width=1pt, -{{Stealth[length=2mm]}}] ({f2(xa)},{f2(ya)}) -- ({f2(xa)},{f2(yh)}) -- ({f2(xb)},{f2(yh)}) -- ({f2(xb)},{f2(yb)});")
    etiq(t, (xa + xb) / 2, yh + 0.05, texte, ancre="south", coul=coul, police=PETIT)


def axe_y(t, x, k, ticks, titre, haut):
    """Axe vertical gradué (origine en y = 0) ; ticks en unités de la grandeur, k cm par unité."""
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x)},0) -- ({f2(x)},{f2(haut)});")
    for g in ticks:
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x - 0.07)},{f2(g * k)}) -- ({f2(x)},{f2(g * k)});")
        etiq(t, x - 0.1, g * k, f"${num(g)}$", ancre="east", coul="otMuted", police=PETIT)
    etiq(t, x, haut + 0.05, titre, ancre="south west", coul="otMuted", police=PETIT, extra=", xshift=-6pt")


def chaine(t, x0, y, valeurs, fleches, w=2.0, g=1.25, h=0.72, fonds=None, glob=None):
    """Valeurs dans des cases reliées par des flèches courbes (coefficients au-dessus) ; flèche globale en crochet
    au-dessous. Renvoie le bas du dessin."""
    xs = []
    for i, v in enumerate(valeurs):
        x = x0 + i * (w + g)
        fond = (fonds or {}).get(i, "white")
        t.append(rf"\filldraw[fill={fond}, draw=otNavy, line width=0.8pt, rounded corners=3pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
        etiq(t, x + w / 2, y + h / 2, v, police=TXT)
        xs.append(x)
    for i, (texte, coul) in enumerate(fleches):
        xa, xb = xs[i] + w * 0.7, xs[i + 1] + w * 0.3
        sommet = 0.75 * 0.3915 * (xb - xa) * sin(radians(55))
        t.append(rf"\draw[{coul}, line width=1pt, -{{Stealth[length=2mm]}}] ({f2(xa)},{f2(y + h)}) to[out=55, in=125] ({f2(xb)},{f2(y + h)});")
        etiq(t, (xa + xb) / 2, y + h + sommet + 0.06, texte, ancre="south", coul=coul, police=PETIT)
    bas = y
    if glob:
        texte, coul = glob[:2]
        xa, xb, yb = xs[0] + w / 2, xs[-1] + w / 2, y - 0.45
        if len(glob) > 2 and glob[2] == "retour":
            xa, xb = xb, xa
        t.append(rf"\draw[{coul}, line width=1pt, -{{Stealth[length=2mm]}}] ({f2(xa)},{f2(y)}) -- ({f2(xa)},{f2(yb)}) -- ({f2(xb)},{f2(yb)}) -- ({f2(xb)},{f2(y)});")
        etiq(t, (xa + xb) / 2, yb - 0.08, texte, ancre="north", coul=coul, police=PETIT)
        bas = yb - 0.5
    return bas


# ---------------------------------------------------------------------------
# Exercice 1 : un marathon (proportions)
# ---------------------------------------------------------------------------
P_FEMMES = F(EX1_FEMMES, EX1_PARTANTS)
ARRIVES = EX1_PARTANTS * EX1_ARRIVEE // 100
P_PREMIER = P_FEMMES * EX1_PREMIER / 100
PREMIER = EX1_FEMMES * EX1_PREMIER // 100
AVANT = F(EX1_AVANT_FEMMES * 100, EX1_AVANT_PART)


def ex1_enonce():
    t = debut()
    etiq(t, 0.0, 0.08, "Marathon de la ville", ancre="south west", coul=NAVY, police=GRAS)
    lignes = [("partants", rf"${num(EX1_PARTANTS)}$"), ("dont femmes", rf"${num(EX1_FEMMES)}$"),
              ("à l’arrivée", rf"${EX1_ARRIVEE}$ \% des partants"), (r"1\textsuperscript{er} marathon", rf"${EX1_PREMIER}$ \% des femmes"),
              ("l’an dernier", rf"${num(EX1_AVANT_FEMMES)}$ femmes, ${EX1_AVANT_PART}$ \% des partants")]
    h = 0.62
    for i, (a, b) in enumerate(lignes):
        y = -(i + 1) * h
        cellule(t, 0.0, y, 2.8, h, a, fond="otNavy!8")
        cellule(t, 2.8, y, 6.0, h, b)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        c = 0.3
        n = int(P_FEMMES * 100)
        for i in range(100):
            ligne, col = divmod(i, 10)
            fond = "otOrange!45" if i < n else "white"
            t.append(rf"\filldraw[fill={fond}, draw=otMuted!70, line width=0.4pt] ({f2(col * c)},{f2(-ligne * c)}) rectangle ({f2((col + 1) * c)},{f2(-(ligne + 1) * c)});")
        legende(t, 3.45, 0.0, [("otInk", rf"${num(EX1_FEMMES)}$ femmes"), ("otInk", rf"sur ${num(EX1_PARTANTS)}$ partants"),
                               (ORANGE, rf"$\dfrac{{{num(EX1_FEMMES)}}}{{{num(EX1_PARTANTS)}}} = {dec(P_FEMMES)}$"),
                               (ORANGE, rf"soit ${n}$ cases sur $100$ : ${n}$ \%")])
    elif q == 2:
        k = 8 / EX1_PARTANTS
        la, lb = ARRIVES * k, (EX1_PARTANTS - ARRIVES) * k
        t.append(rf"\filldraw[fill=otGreen!35, draw={VERT}, line width=0.8pt] (0,0) rectangle ({f2(la)},0.6);")
        t.append(rf"\filldraw[fill=otRed!30, draw={ROUGE}, line width=0.8pt] ({f2(la)},0) rectangle ({f2(la + lb)},0.6);")
        accolade_haut(t, 0, la + lb, 0.7, rf"${num(EX1_PARTANTS)}$ partants", coul="otInk")
        accolade_bas(t, 0, la, -0.1, rf"${num(ARRIVES)}$ à l’arrivée : ${EX1_ARRIVEE}$ \%", coul=VERT)
        accolade_bas(t, la, la + lb, -0.1, rf"${num(EX1_PARTANTS - ARRIVES)}$ : ${100 - EX1_ARRIVEE}$ \%", coul=ROUGE)
        legende(t, 0.0, -0.95, [(VERT, rf"à l’arrivée : ${num(EX1_PARTANTS)} \times {dec(F(EX1_ARRIVEE, 100))} = {num(ARRIVES)}$"),
                                (ROUGE, rf"abandons : ${num(EX1_PARTANTS)} - {num(ARRIVES)} = {num(EX1_PARTANTS - ARRIVES)}$")])
    elif q == 3:
        W, H, x0 = 7.0, 3.0, 1.1
        lf, hp = W * float(P_FEMMES), H * EX1_PREMIER / 100
        t.append(rf"\filldraw[fill=white, draw=otInk, line width=0.9pt] ({f2(x0)},0) rectangle ({f2(x0 + W)},{f2(H)});")
        t.append(rf"\filldraw[fill=otOrange!15, draw={ORANGE}, line width=0.8pt] ({f2(x0)},0) rectangle ({f2(x0 + lf)},{f2(H)});")
        t.append(rf"\filldraw[fill=otOrange!55, draw={ORANGE}, line width=0.8pt] ({f2(x0)},0) rectangle ({f2(x0 + lf)},{f2(hp)});")
        etiq(t, x0 + lf / 2, hp / 2, rf"${PREMIER}$", coul="otInk", police=GRAS)
        accolade_haut(t, x0, x0 + lf, H + 0.1, rf"femmes : ${dec(P_FEMMES * 100)}$ \%", coul=ORANGE)
        accolade_haut(t, x0 + lf, x0 + W, H + 0.1, rf"hommes : ${dec(100 - P_FEMMES * 100)}$ \%", coul="otMuted")
        t.append(rf"\draw[{ORANGE}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(x0 - 0.1)},0) -- ({f2(x0 - 0.1)},{f2(hp)});")
        etiq(t, x0 - 0.25, hp / 2, rf"${EX1_PREMIER}$ \%", ancre="east", coul=ORANGE, police=PETIT)
        legende(t, 0.0, -0.3, [(ORANGE, rf"premier marathon : ${dec(P_FEMMES)} \times {dec(F(EX1_PREMIER, 100))} = {dec(P_PREMIER)}$"),
                               ("otInk", rf"soit ${dec(P_PREMIER * 100)}$ \% des partants : ${PREMIER}$ coureuses")])
    else:
        x0, Wt = 0.4, 8.0
        lp = Wt * EX1_AVANT_PART / 100
        t.append(rf"\filldraw[fill=white, draw=otInk, line width=0.8pt] ({f2(x0)},0) rectangle ({f2(x0 + Wt)},0.6);")
        t.append(rf"\filldraw[fill=otOrange!45, draw={ORANGE}, line width=0.8pt] ({f2(x0)},0) rectangle ({f2(x0 + lp)},0.6);")
        accolade_haut(t, x0, x0 + lp, 0.7, rf"${EX1_AVANT_PART}$ \% : ${num(EX1_AVANT_FEMMES)}$ femmes", coul=ORANGE)
        accolade_bas(t, x0, x0 + Wt, -0.1, rf"$100$ \% : ${num(AVANT)}$ partants", coul=NAVY)
        legende(t, 0.0, -0.95, [(NAVY, rf"${num(EX1_AVANT_FEMMES)} \div {dec(F(EX1_AVANT_PART, 100))} = {num(AVANT)}$"),
                                ("otMuted", rf"contrôle : ${num(AVANT)} \times {dec(F(EX1_AVANT_PART, 100))} = {num(EX1_AVANT_FEMMES)}$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : un musée (taux d'évolution et coefficient multiplicateur)
# ---------------------------------------------------------------------------
K2 = 0.00005                                   # cm par visiteur : 80 000 → 4 cm
V23, V24 = EX2_VISITEURS[2023], EX2_VISITEURS[2024]
T12 = F(V24 - V23, V23)
V25 = V24 * coef(-EX2_BAISSE)
BILLET_AVANT = EX2_BILLET / coef(EX2_HAUSSE_BILLET)
T_SCO = F(EX2_SCOLAIRES[1] - EX2_SCOLAIRES[0], EX2_SCOLAIRES[0])
XA, XB, LB = 1.95, 3.85, 1.3                   # abscisses des deux barres, largeur


def ex2_axes(t, annees):
    axe_y(t, 1.35, K2, [0, 20000, 40000, 60000, 80000], "visiteurs", 80000 * K2 + 0.3)
    t.append(r"\draw[otInk, line width=0.9pt] (1.35,0) -- (5.6,0);")
    for x, a in zip((XA, XB), annees):
        etiq(t, x + LB / 2, -0.1, f"${a}$", ancre="north", coul="otInk", police=PETIT)


def ex2_enonce():
    t = debut()
    ex2_axes(t, (2023, 2024))
    for x, v in ((XA, V23), (XB, V24)):
        barre(t, x, 0, LB, v * K2, NAVY, pale=30)
        etiq(t, x + LB / 2, v * K2 + 0.06, f"${num(v)}$", ancre="south", coul="otInk", police=PETIT)
    t.append(r"\filldraw[fill=otOrange!12, draw=otOrange, line width=0.9pt, rounded corners=4pt] (6.15,1.3) rectangle (8.85,2.7);")
    t.append(r"\draw[otOrange, line width=0.7pt, dash pattern=on 2pt off 2pt] (6.55,1.3) -- (6.55,2.7);")
    etiq(t, 7.7, 2.3, "billet 2024", coul="otInk", police=PETIT)
    etiq(t, 7.7, 1.75, rf"${prix(EX2_BILLET)}$ €", coul=ORANGE, police=GRAS)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        ex2_axes(t, (2023, 2024))
        barre(t, XA, 0, LB, V23 * K2, NAVY, pale=30)
        barre(t, XB, 0, LB, V23 * K2, NAVY, pale=30)
        barre(t, XB, V23 * K2, LB, (V24 - V23) * K2, "otGreen", pale=60, epais=0.8)
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(XA + LB)},{f2(V23 * K2)}) -- ({f2(XB)},{f2(V23 * K2)});")
        etiq(t, XA + LB / 2, V23 * K2 + 0.06, f"${num(V23)}$", ancre="south", coul="otInk", police=PETIT)
        etiq(t, XB + LB / 2, V24 * K2 + 0.06, f"${num(V24)}$", ancre="south", coul="otInk", police=PETIT)
        etiq(t, XB + LB + 0.08, (V23 + V24) / 2 * K2, rf"$+{num(V24 - V23)}$", ancre="west", coul=VERT, police=PETIT)
        crochet(t, XA + LB / 2, V23 * K2 + 0.5, XB + LB / 2, V24 * K2 + 0.47, 4.45, rf"$\times {dec(coef(T12 * 100))}$", VERT)
        legende(t, 0.0, -0.75, [(VERT, rf"$t = \dfrac{{{num(V24)} - {num(V23)}}}{{{num(V23)}}} = \dfrac{{{num(V24 - V23)}}}{{{num(V23)}}} = {dec(T12)}$"),
                                (VERT, rf"soit $+{dec(T12 * 100)}$ \% ; coefficient : $1 + {dec(T12)} = {dec(1 + T12)}$")])
    elif q == 2:
        ex2_axes(t, (2024, 2025))
        barre(t, XA, 0, LB, V24 * K2, NAVY, pale=30)
        barre(t, XB, 0, LB, V25 * K2, NAVY, pale=30)
        t.append(rf"\draw[{ROUGE}, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(XB)},{f2(V25 * K2)}) rectangle ({f2(XB + LB)},{f2(V24 * K2)});")
        etiq(t, XA + LB / 2, V24 * K2 + 0.06, f"${num(V24)}$", ancre="south", coul="otInk", police=PETIT)
        etiq(t, XB + LB / 2, V24 * K2 + 0.06, f"${num(V25)}$", ancre="south", coul="otInk", police=PETIT)
        etiq(t, XB + LB + 0.08, (V24 + V25) / 2 * K2, rf"$-{num(V24 - V25)}$", ancre="west", coul=ROUGE, police=PETIT)
        crochet(t, XA + LB / 2, V24 * K2 + 0.47, XB + LB / 2, V24 * K2 + 0.47, 4.45, rf"$\times {dec(coef(-EX2_BAISSE))}$", ROUGE)
        legende(t, 0.0, -0.75, [(ROUGE, rf"${EX2_BAISSE}$ \% de ${num(V24)}$ : ${num(V24)} \times {dec(F(EX2_BAISSE, 100))} = {num(V24 - V25)}$"),
                                (NAVY, rf"2025 : ${num(V24)} \times {dec(coef(-EX2_BAISSE))} = {num(V25)}$ visiteurs")])
    elif q == 3:
        bas = chaine(t, 0.6, 0.0, [rf"${prix(BILLET_AVANT)}$ €", rf"${prix(EX2_BILLET)}$ €"],
                     [(rf"$+{EX2_HAUSSE_BILLET}$ \% : $\times {dec(coef(EX2_HAUSSE_BILLET))}$", VERT)], w=2.4, g=2.6,
                     glob=(rf"retour : $\div {dec(coef(EX2_HAUSSE_BILLET))}$", ORANGE, "retour"), fonds={0: "otOrange!12"})
        etiq(t, 0.6, 0.78, "2023", ancre="south west", coul="otMuted", police=PETIT)
        etiq(t, 0.6 + 2.4 + 2.6 + 2.4, 0.78, "2024", ancre="south east", coul="otMuted", police=PETIT)
        legende(t, 0.0, bas - 0.1, [(ORANGE, rf"${prix(EX2_BILLET)} \div {dec(coef(EX2_HAUSSE_BILLET))} = {dec(BILLET_AVANT)}$"),
                                    ("otMuted", rf"contrôle : ${dec(BILLET_AVANT)} \times {dec(coef(EX2_HAUSSE_BILLET))} = {prix(EX2_BILLET)}$")])
    else:
        k, x0 = 0.32, 3.0
        for y, nom, taux, coul in ((1.1, "visites scolaires", -T_SCO * 100, ROUGE), (0.2, "toutes les visites", F(EX2_BAISSE), ORANGE)):
            barre(t, x0, y, float(taux) * k, 0.55, coul, pale=35)
            etiq(t, x0 - 0.1, y + 0.275, nom, ancre="east", coul="otInk", police=PETIT)
            etiq(t, x0 + float(taux) * k + 0.08, y + 0.275, rf"${dec(taux)}$ \%", ancre="west", coul=coul, police=PETIT)
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},0) -- ({f2(x0)},1.85);")
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0)},0) -- ({f2(x0 + 15 * k)},0);")
        for g in (0, 5, 10, 15):
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0 + g * k)},-0.07) -- ({f2(x0 + g * k)},0);")
            etiq(t, x0 + g * k, -0.1, f"${g}$", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, x0, 1.92, r"baisse entre 2024 et 2025 (en \%)", ancre="south west", coul="otMuted", police=PETIT)
        legende(t, 0.0, -0.75, [(ROUGE, rf"scolaires : $\dfrac{{{num(EX2_SCOLAIRES[1])} - {num(EX2_SCOLAIRES[0])}}}{{{num(EX2_SCOLAIRES[0])}}} = {dec(T_SCO)}$"),
                                (ORANGE, rf"toutes les visites : $-{EX2_BAISSE}$ \% (question 2)")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : une chaîne de vidéos (évolutions successives et réciproques)
# ---------------------------------------------------------------------------
C_JAN, C_FEV, C_PANNE = coef(EX3_JANVIER), coef(EX3_FEVRIER), coef(EX3_PANNE)
FIN_JAN = EX3_DEPART * C_JAN
FIN_FEV = FIN_JAN * C_FEV
C_ESPOIR = coef(EX3_ESPOIR) ** EX3_MOIS
FIN_MARS = FIN_FEV * C_PANNE
C_RETOUR = 1 / C_PANNE
C_AN = F(EX3_FIN, EX3_DEPART)
C_FIN = F(EX3_FIN) / FIN_MARS


def ex3_enonce():
    t = debut()
    etapes = [(r"1\textsuperscript{er} janvier", rf"${num(EX3_DEPART)}$ abonnés", NAVY),
              ("janvier", rf"$+{EX3_JANVIER}$ \%", VERT), ("février", rf"${EX3_FEVRIER}$ \%", ROUGE),
              ("mars : une panne", rf"${dec(EX3_PANNE, 1)}$ \%", ROUGE), ("31 décembre", rf"${num(EX3_FIN)}$ abonnés", NAVY)]
    pas = 0.82
    haut = (len(etapes) - 1) * pas
    t.append(rf"\draw[otMuted, line width=1.2pt] (0.3,0) -- (0.3,{f2(haut)});")
    for i, (quand, quoi, coul) in enumerate(etapes):
        y = haut - i * pas
        t.append(rf"\filldraw[fill=white, draw={coul}, line width=1.4pt] (0.3,{f2(y)}) circle (0.12);")
        etiq(t, 0.62, y, quand, ancre="west", coul="otMuted", police=TXT)
        etiq(t, 4.0, y, quoi, ancre="west", coul=coul, police=GRAS)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        bas = chaine(t, 0.0, 0.0, [f"${num(EX3_DEPART)}$", f"${num(FIN_JAN)}$", f"${num(FIN_FEV)}$"],
                     [(rf"$\times {dec(C_JAN)}$", VERT), (rf"$\times {dec(C_FEV)}$", ROUGE)], w=2.1, g=1.15,
                     glob=(rf"$\times {dec(C_JAN * C_FEV)}$ : $+{dec((C_JAN * C_FEV - 1) * 100)}$ \% en deux mois", NAVY))
        legende(t, 0.0, bas - 0.2, [(NAVY, rf"${dec(C_JAN)} \times {dec(C_FEV)} = {dec(C_JAN * C_FEV)}$, et non $+{EX3_JANVIER} - {-EX3_FEVRIER} = +{EX3_JANVIER + EX3_FEVRIER}$ \%")],
                police=PETIT)
    elif q == 2:
        k = 0.025
        vals = [100 * coef(EX3_ESPOIR) ** i for i in range(EX3_MOIS + 1)]
        noms = ["départ", "mars", "avril", "mai"]
        t.append(r"\draw[otInk, line width=0.9pt] (0.3,0) -- (8.6,0);")
        for i, v in enumerate(vals):
            x = 0.9 + 1.9 * i
            base = vals[i - 1] if i else v
            barre(t, x, 0, 1.0, float(base) * k, NAVY, pale=25)
            if i:
                barre(t, x, float(base) * k, 1.0, float(v - base) * k, "otGreen", pale=60)
                etiq(t, x + 1.0 + 0.06, float(base + v) / 2 * k, rf"$+{dec(v - base, 1)}$", ancre="west", coul=VERT, police=PETIT)
            etiq(t, x + 0.5, float(v) * k + 0.06, f"${dec(v, 1)}$", ancre="south", coul="otInk", police=PETIT)
            etiq(t, x + 0.5, -0.1, noms[i], ancre="north", coul="otMuted", police=PETIT)
        legende(t, 0.0, -0.75, [(VERT, rf"${dec(coef(EX3_ESPOIR))} \times {dec(coef(EX3_ESPOIR))} \times {dec(coef(EX3_ESPOIR))} = {dec(C_ESPOIR, 3)}$"),
                                (VERT, rf"soit $+{dec((C_ESPOIR - 1) * 100, 1)}$ \% en trois mois, et non $+{EX3_ESPOIR * EX3_MOIS}$ \%")])
    elif q == 3:
        bas = chaine(t, 0.0, 0.0, [f"${num(FIN_FEV)}$", f"${num(FIN_MARS)}$", f"${num(FIN_MARS * C_RETOUR)}$"],
                     [(rf"$\times {dec(C_PANNE, 3)}$", ROUGE), (rf"$\times {dec(C_RETOUR)}$", VERT)], w=2.1, g=1.15)
        etiq(t, 1.05, 0.0 - 0.08, "fin février", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, 1.05 + 3.25, -0.08, "fin mars", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, 1.05 + 6.5, -0.08, "retour", ancre="north", coul="otMuted", police=PETIT)
        legende(t, 0.0, -0.65, [(VERT, rf"$\dfrac{{1}}{{{dec(C_PANNE, 3)}}} = {dec(C_RETOUR)}$, soit $+{dec((C_RETOUR - 1) * 100)}$ \%"),
                                (ROUGE, rf"$+{dec(-EX3_PANNE, 1)}$ \% ne suffit pas : ${num(FIN_MARS)} \times {dec(1 - EX3_PANNE / 100, 3)} = {num(FIN_MARS * (1 - EX3_PANNE / 100), 1)}$")],
                police=PETIT)
    else:
        bas = chaine(t, 0.0, 0.0, [f"${num(EX3_DEPART)}$", f"${num(FIN_FEV)}$", f"${num(FIN_MARS)}$", f"${num(EX3_FIN)}$"],
                     [(rf"$\times {dec(C_JAN * C_FEV)}$", NAVY), (rf"$\times {dec(C_PANNE, 3)}$", ROUGE), (rf"$\times {dec(C_FIN)}$", VERT)],
                     w=1.6, g=0.73, glob=(rf"sur l’année : $\times {dec(C_AN)}$, soit $+{dec((C_AN - 1) * 100)}$ \%", NAVY))
        legende(t, 0.0, bas - 0.2, [(VERT, rf"fin mars $\to$ 31 décembre : $\dfrac{{{num(EX3_FIN)}}}{{{num(FIN_MARS)}}} = {dec(C_FIN)}$, soit $+{dec((C_FIN - 1) * 100)}$ \%")],
                police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, le tri des déchets d'une commune
# ---------------------------------------------------------------------------
K4 = 0.0007                                     # cm par tonne : 5 000 t → 3,5 cm
TOT23 = EX4_TOTAL * coef(EX4_EVOL_TOTAL)
TRI23 = EX4_TRIES * coef(EX4_EVOL_TRI)
NON22, NON23 = EX4_TOTAL - EX4_TRIES, TOT23 - TRI23
P22, P23 = F(EX4_TRIES, EX4_TOTAL), TRI23 / TOT23
T_NON = (NON23 - NON22) / NON22
TOT24 = TOT23 * coef(EX4_EVOL_TOTAL)
TRI24 = TOT24 * EX4_OBJECTIF / 100
C_TRI24 = TRI24 / TRI23


def ex4_axes(t, annees, x0=1.4):
    axe_y(t, x0, K4, [0, 1000, 2000, 3000, 4000, 5000], "déchets (t)", 5000 * K4 + 0.35)
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},0) -- ({f2(x0 + 0.6 + 2.2 * len(annees))},0);")
    xs = [x0 + 0.6 + 2.2 * i for i in range(len(annees))]
    for x, a in zip(xs, annees):
        etiq(t, x + 0.8, -0.1, a, ancre="north", coul="otInk", police=PETIT)
    return xs


def empile(t, x, tri, non, valeurs=True, total=True, non_ecrit=True):
    """Barre empilée : déchets triés (vert, en bas) et non triés (gris, au-dessus)."""
    t.append(rf"\filldraw[fill=otGreen!40, draw={VERT}, line width=0.8pt] ({f2(x)},0) rectangle ({f2(x + 1.6)},{f2(tri * K4)});")
    t.append(rf"\filldraw[fill=otMuted!18, draw=otMuted, line width=0.8pt] ({f2(x)},{f2(tri * K4)}) rectangle ({f2(x + 1.6)},{f2((tri + non) * K4)});")
    if valeurs:
        etiq(t, x + 0.8, tri * K4 / 2, f"${num(tri)}$", coul="otInk", police=PETIT)
        if non_ecrit:
            etiq(t, x + 0.8, (tri + non / 2) * K4, f"${num(non)}$", coul="otInk", police=PETIT)
    if total:
        etiq(t, x + 0.8, (tri + non) * K4 + 0.06, rf"${num(tri + non)}$ t", ancre="south", coul="otInk", police=PETIT)


def ex4_cle(t, x, y):
    pastille(t, x, y, VERT, "triés", police=PETIT)
    pastille(t, x, y - 0.45, "otMuted", "non triés", police=PETIT, pale=18)


def ex4_enonce():
    t = debut()
    xs = ex4_axes(t, ["2022"])
    empile(t, xs[0], EX4_TRIES, EX4_TOTAL - EX4_TRIES, non_ecrit=False)          # 3 500 t : réponse de la question 2
    ex4_cle(t, 4.75, 3.35)
    legende(t, 4.75, 2.35, [(NAVY, "en 2023 :"), ("otInk", rf"masse totale : ${EX4_EVOL_TOTAL}$ \%"),
                            ("otInk", rf"déchets triés : $+{EX4_EVOL_TRI}$ \%")], police=TXT)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    if q == 1:
        xs = ex4_axes(t, ["2022", "2023"])
        empile(t, xs[0], EX4_TRIES, NON22)
        empile(t, xs[1], TRI23, NON23)
        ex4_cle(t, 6.85, 3.35)
        legende(t, 0.0, -0.75, [("otInk", rf"total 2023 : ${num(EX4_TOTAL)} \times {dec(coef(EX4_EVOL_TOTAL))} = {num(TOT23)}$ t"),
                                (VERT, rf"triés 2023 : ${num(EX4_TRIES)} \times {dec(coef(EX4_EVOL_TRI))} = {num(TRI23)}$ t"),
                                (VERT, rf"part triée : $\dfrac{{{num(EX4_TRIES)}}}{{{num(EX4_TOTAL)}}} = {dec(P22, 3)}$ puis $\dfrac{{{num(TRI23)}}}{{{num(TOT23)}}} = {dec(P23, 3)}$")],
                police=PETIT)
    elif q == 2:
        xs = ex4_axes(t, ["2022", "2023"])
        for x, v in zip(xs, (NON22, NON23)):
            t.append(rf"\filldraw[fill=otMuted!18, draw=otMuted, line width=0.8pt] ({f2(x)},0) rectangle ({f2(x + 1.6)},{f2(v * K4)});")
            etiq(t, x + 0.8, NON22 * K4 + 0.06, rf"${num(v)}$ t", ancre="south", coul="otInk", police=PETIT)
        t.append(rf"\draw[{ROUGE}, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(xs[1])},{f2(NON23 * K4)}) rectangle ({f2(xs[1] + 1.6)},{f2(NON22 * K4)});")
        etiq(t, xs[1] + 1.68, (NON22 + NON23) / 2 * K4, rf"$-{num(NON22 - NON23)}$ t", ancre="west", coul=ROUGE, police=PETIT)
        pastille(t, 6.85, 3.35, "otMuted", "non triés", police=PETIT, pale=18)
        legende(t, 0.0, -0.75, [(ROUGE, rf"$t = \dfrac{{{num(NON23)} - {num(NON22)}}}{{{num(NON22)}}} = \dfrac{{-{num(NON22 - NON23)}}}{{{num(NON22)}}} \approx {dec(T_NON, 3)}$"),
                                (ROUGE, rf"soit environ ${dec(T_NON * 100, 1)}$ \%")])
    elif q == 3:
        k = 0.075
        for y, an, p in ((1.0, "2022", P22), (0.0, "2023", P23)):
            t.append(rf"\filldraw[fill=otMuted!18, draw=otMuted, line width=0.7pt] (1.0,{f2(y)}) rectangle ({f2(1.0 + 100 * k)},{f2(y + 0.6)});")
            t.append(rf"\filldraw[fill=otGreen!40, draw={VERT}, line width=0.8pt] (1.0,{f2(y)}) rectangle ({f2(1.0 + float(p) * 100 * k)},{f2(y + 0.6)});")
            etiq(t, 0.9, y + 0.3, an, ancre="east", coul="otInk", police=PETIT)
            etiq(t, 1.0 + float(p) * 100 * k / 2, y + 0.3, rf"${dec(p * 100, 1)}$ \%", coul="otInk", police=PETIT)
        t.append(rf"\draw[{VERT}, line width=0.7pt, dash pattern=on 2pt off 2pt] ({f2(1.0 + float(P22) * 100 * k)},0.6) -- ({f2(1.0 + float(P22) * 100 * k)},1.0);")
        etiq(t, 1.0 + float(P23) * 100 * k + 0.1, 0.3, rf"$+{dec((P23 - P22) * 100, 1)}$ points", ancre="west", coul=VERT, police=PETIT)
        etiq(t, 1.0 + 100 * k, 1.68, r"$100$ \%", ancre="south east", coul="otMuted", police=PETIT)
        legende(t, 0.0, -0.3, [(VERT, rf"$\dfrac{{{dec(P23, 3)}}}{{{dec(P22, 3)}}} = {dec(P23 / P22)}$ : la part triée augmente de ${dec((P23 / P22 - 1) * 100)}$ \%"),
                               ("otInk", rf"ou : $\dfrac{{{dec(coef(EX4_EVOL_TRI))}}}{{{dec(coef(EX4_EVOL_TOTAL))}}} = {dec(coef(EX4_EVOL_TRI) / coef(EX4_EVOL_TOTAL))}$")])
    else:
        xs = ex4_axes(t, ["2023", "2024 (objectif)"])
        empile(t, xs[0], TRI23, NON23)
        empile(t, xs[1], TRI24, TOT24 - TRI24)
        ex4_cle(t, 6.85, 3.35)
        legende(t, 0.0, -0.75, [("otInk", rf"total 2024 : ${num(TOT23)} \times {dec(coef(EX4_EVOL_TOTAL))} = {num(TOT24)}$ t"),
                                (VERT, rf"triés visés : ${num(TOT24)} \times {dec(F(EX4_OBJECTIF, 100))} = {num(TRI24)}$ t"),
                                (VERT, rf"$\dfrac{{{num(TRI24)}}}{{{num(TRI23)}}} = {dec(C_TRI24, 3)}$ : le tri doit augmenter de ${dec((C_TRI24 - 1) * 100, 1)}$ \%")],
                police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Pourcentages};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Proportion de proportion", "Taux et coefficient", "Évolutions successives", "Type bac : le tri des déchets"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petites barres qui augmentent de 10 % à chaque fois
    for i in range(3):
        h = 1.2 * 1.1 ** i
        t.append(rf"\filldraw[fill=otNavy!30, draw=otNavy, line width=0.8pt] ({6.95 + 0.55 * i:.2f},0.7) rectangle ({7.35 + 0.55 * i:.2f},{0.7 + h:.3f});")
    t.append(r"\draw[otInk, line width=0.8pt] (6.8,0.7) -- (8.6,0.7);")
    t.append(r"\draw[otGreenDark, line width=1pt, -{Stealth[length=1.8mm]}] (7.15,2.25) to[out=50, in=130] (8.25,2.55);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "marathon-3200-partants-dont-1120-femmes": ex1_enonce(),
    "35-pourcent-de-femmes-35-cases-sur-100": ex1_corrige(1),
    "85-pourcent-a-l-arrivee-2720-coureurs-480-abandons": ex1_corrige(2),
    "proportion-de-proportion-0-35-fois-0-40-egale-14-pourcent": ex1_corrige(3),
    "retrouver-le-total-1368-divise-par-0-36-egale-3800": ex1_corrige(4),
    "visiteurs-du-musee-en-2023-et-2024": ex2_enonce(),
    "taux-d-evolution-plus-12-pourcent-coefficient-1-12": ex2_corrige(1),
    "baisse-de-6-pourcent-coefficient-0-94": ex2_corrige(2),
    "prix-initial-du-billet-13-80-divise-par-1-15": ex2_corrige(3),
    "visites-scolaires-moins-15-pourcent-et-ensemble-moins-6-pourcent": ex2_corrige(4),
    "abonnes-de-la-chaine-de-janvier-a-decembre": ex3_enonce(),
    "plus-40-pourcent-puis-moins-25-pourcent-coefficient-1-05": ex3_corrige(1),
    "trois-hausses-de-10-pourcent-plus-33-1-pourcent": ex3_corrige(2),
    "evolution-reciproque-baisse-37-5-pourcent-hausse-60-pourcent": ex3_corrige(3),
    "coefficient-global-1-26-et-coefficient-1-92": ex3_corrige(4),
    "dechets-de-la-commune-en-2022-tries-et-non-tries": ex4_enonce(),
    "part-des-dechets-tries-30-pourcent-puis-37-5-pourcent": ex4_corrige(1),
    "dechets-non-tries-moins-14-3-pourcent": ex4_corrige(2),
    "plus-7-5-points-mais-plus-25-pourcent": ex4_corrige(3),
    "objectif-45-pourcent-de-tri-hausse-de-15-2-pourcent": ex4_corrige(4),
    "carte-exercices-pourcentages-seconde": carte(),
}
