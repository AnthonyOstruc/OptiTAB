# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de fractions : CE2 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fractions-ce2 --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
gommettes sont toutes dessinées (2 rangées de 6, au même pas sur chaque
feuille) ; la fontaine est un cylindre droit : 8 parts égales = 8 hauteurs
égales ; les bandes d'une même figure ont la même unité. ../verifier.py relit
ces données et les compare à la page.

La page a 2 exercices : ex1_* (la feuille de gommettes : lire, fractions
égales, comparer) et ex2_* (synthèse : la citronnade de la kermesse).
"""

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
GROS = r"\otRegular\fontsize{12}{14}\selectfont"
PREAMBULE_EXTRA = r"\definecolor{otCitron}{HTML}{F2C94C}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_RANGEES, EX1_PAR_RANGEE = 2, 6                # feuille de gommettes : 2 rangées de 6
EX2_PARTS, EX2_MATIN, EX2_APRES_MIDI = 8, 3, 2    # fontaine en 8 parts ; 3/8 le matin ; 1/2 l'après-midi
EX2_LENDEMAIN = 2                                 # pour le lendemain : remplie à moitié (1/2)

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
TOTAL = EX1_RANGEES * EX1_PAR_RANGEE              # 12 gommettes
CAP = EX1_RANGEES                                 # une colonne : 2 gommettes
ELIO = EX1_PAR_RANGEE                             # une rangée : 6 gommettes
AM8 = EX2_PARTS // EX2_APRES_MIDI                 # 1/2 = 4/8
SERVI = EX2_MATIN + AM8                           # 7/8
RESTE = EX2_PARTS - SERVI                         # 1/8
CIBLE = EX2_PARTS // EX2_LENDEMAIN                # 1/2 = 4/8
AJOUT = CIBLE - RESTE                             # 3/8
PAS, COTE = 0.6, 0.48                             # pas et côté des gommettes (cm)
HP = 0.45                                         # hauteur d'une part de la fontaine (cm)
UB = 0.8                                          # bandes de l'exercice 2 : un huitième = 0,8 cm


def f2(x):
    return f"{float(x):.3f}"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}l@{{}}}}{a}\\{b}\end{{tabular}}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def accolade(t, xa, ya, xb, yb, texte, ancre, dx, dy, coul="otInk", police=TXT):
    """Accolade de (xa, ya) à (xb, yb) : la pointe est à gauche du sens de parcours ; étiquette décalée de (dx, dy) depuis le milieu."""
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")
    etiq(t, (xa + xb) / 2 + dx, (ya + yb) / 2 + dy, texte, ancre=ancre, coul=coul, police=police)


def guide(t, xa, ya, xb, yb, coul="otMuted"):
    t.append(rf"\draw[{coul}, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")


def case(t, xa, ya, xb, yb, fond, bord="otInk", style=""):
    """Morceau de bande (une part)."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt{style}] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(yb)});")


# ---------------------------------------------------------------------------
# Exercice 1 : la feuille de gommettes
# ---------------------------------------------------------------------------
def feuille(t, x0, y0, utilisee, couleur_util):
    """Feuille de 2 rangées de 6 gommettes, coin bas gauche (x0, y0) ; rangée 0 en haut.
    utilisee(rg, col) -> bool ; couleur_util = None : emplacement vide (énoncé), sinon (fond, bord).
    Renvoie les bords de la feuille (x0, y0, x1, y1)."""
    m = 0.14
    x1, y1 = x0 + 2 * m + EX1_PAR_RANGEE * PAS, y0 + 2 * m + EX1_RANGEES * PAS
    t.append(rf"\filldraw[fill=white, draw=otMuted, line width=0.8pt, rounded corners=3pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x1)},{f2(y1)});")
    for rg in range(EX1_RANGEES):
        for col in range(EX1_PAR_RANGEE):
            xc = x0 + m + (col + 0.5) * PAS
            yc = y0 + m + (EX1_RANGEES - 1 - rg + 0.5) * PAS
            if utilisee(rg, col):
                if couleur_util is None:
                    fond, bord, style = "white", "otMuted", ", dash pattern=on 1.5pt off 1.2pt"
                else:
                    (fond, bord), style = couleur_util, ""
            else:
                fond, bord, style = "otSky!55", "otNavy!45", ""
            t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt, rounded corners=1.5pt{style}] "
                     rf"({f2(xc - COTE / 2)},{f2(yc - COTE / 2)}) rectangle ({f2(xc + COTE / 2)},{f2(yc + COTE / 2)});")
    return x0, y0, x1, y1


def colonne(rg, col):
    return col == EX1_PAR_RANGEE - 1                # Capucine : la dernière colonne


def rangee(rg, col):
    return rg == 0                                  # Elio : la rangée du haut


CAP_COUL = ("otOrange!45", ORANGE)
ELIO_COUL = ("otNavy!30", NAVY)


def ex1_enonce():
    t = debut()
    for y0, nom, coul, util in ((1.75, "Capucine", ORANGE, colonne), (0.0, "Elio", NAVY, rangee)):
        x0, _, _, y1 = feuille(t, 2.2, y0, util, None)
        etiq(t, x0 - 0.2, (y0 + y1) / 2, nom, ancre="east", coul=coul, police=GRAS)
    return fin(t)


def ex1_q1():
    t = debut()
    x0, y0, x1, y1 = feuille(t, 1.9, 1.0, colonne, CAP_COUL)
    m = 0.14
    accolade(t, x0 + m, y1 + 0.08, x1 - m, y1 + 0.08, f"${EX1_PAR_RANGEE}$ gommettes par rangée", "south", 0, 0.2)
    accolade(t, x0 - 0.08, y0 + m, x0 - 0.08, y1 - m, f"${EX1_RANGEES}$ rangées", "east", -0.2, 0)
    accolade(t, x1 + 0.08, y1 - m, x1 + 0.08, y0 + m, f"${CAP}$ utilisées", "west", 0.2, 0, coul=ORANGE)
    etiq(t, (x0 + x1) / 2, 0.5, rf"${EX1_RANGEES} \times {EX1_PAR_RANGEE} = {TOTAL}$ gommettes en tout", police=TXT)
    etiq(t, (x0 + x1) / 2, -0.2, rf"Capucine a utilisé ${fr(CAP, TOTAL)}$ de la feuille", coul=ORANGE, police=TXT)
    return fin(t)


def ex1_q2():
    t = debut()
    x0, y0, x1, y1 = feuille(t, 1.0, 0.9, colonne, CAP_COUL)
    m = 0.14
    for col in range(EX1_PAR_RANGEE):                   # les 6 groupes égaux : une colonne de 2
        xa = x0 + m + col * PAS + 0.03
        t.append(rf"\draw[{ORANGE if colonne(0, col) else NAVY}, line width=1.1pt, rounded corners=2pt] ({f2(xa)},{f2(y0 + m + 0.03)}) rectangle ({f2(xa + PAS - 0.06)},{f2(y1 - m - 0.03)});")
        etiq(t, xa + (PAS - 0.06) / 2, y0 - 0.2, f"${col + 1}$", ancre="north", coul=ORANGE if colonne(0, col) else NAVY, police=PETIT)
    accolade(t, x1 - m, y0 - 0.62, x0 + m, y0 - 0.62, f"${EX1_PAR_RANGEE}$ colonnes égales de ${EX1_RANGEES}$ gommettes", "north", 0, -0.2)
    etiq(t, x1 + 0.5, (y0 + y1) / 2, rf"${fr(CAP, TOTAL)} = {fr(1, EX1_PAR_RANGEE)}$", ancre="west", coul=ORANGE, police=GROS)
    return fin(t)


def ex1_q3():
    t = debut()
    lignes = ((2.4, "Capucine", ORANGE, colonne, CAP_COUL, rf"${fr(CAP, TOTAL)} = {fr(1, EX1_PAR_RANGEE)}$"),
              (0.55, "Elio", NAVY, rangee, ELIO_COUL, rf"${fr(ELIO, TOTAL)} = {fr(1, EX1_RANGEES)}$"))
    for y0, nom, coul, util, cu, texte in lignes:
        x0, _, x1, y1 = feuille(t, 1.9, y0, util, cu)
        etiq(t, x0 - 0.2, (y0 + y1) / 2, nom, ancre="east", coul=coul, police=GRAS)
        etiq(t, x1 + 0.35, (y0 + y1) / 2, texte, ancre="west", coul=coul, police=GROS)
    etiq(t, 4.6, -0.12, rf"${fr(CAP, TOTAL)} < {fr(ELIO, TOTAL)}$", coul="otInk", police=GROS)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la citronnade de la kermesse
# ---------------------------------------------------------------------------
def fontaine(t, x0, y0, larg, niveaux):
    """Fontaine droite (cylindre vu de face) : corps de x0 à x0 + larg, fond à y0, 8 parts de hauteur HP.
    niveaux : liste de (part de départ, part d'arrivée, fond, style) remplies de citronnade.
    Renvoie le haut du corps (niveau « plein »)."""
    haut = y0 + EX2_PARTS * HP
    for a_, b_, fond, style in niveaux:
        t.append(rf"\fill[{fond}{style}] ({f2(x0)},{f2(y0 + a_ * HP)}) rectangle ({f2(x0 + larg)},{f2(y0 + b_ * HP)});")
    t.append(rf"\draw[otInk, line width=1.0pt] ({f2(x0)},{f2(haut)}) -- ({f2(x0)},{f2(y0)}) -- ({f2(x0 + larg)},{f2(y0)}) -- ({f2(x0 + larg)},{f2(haut)});")
    # couvercle, pieds et robinet (à gauche, au ras du fond)
    t.append(rf"\filldraw[fill=otMuted!35, draw=otInk, line width=0.8pt, rounded corners=2pt] ({f2(x0 - 0.08)},{f2(haut)}) rectangle ({f2(x0 + larg + 0.08)},{f2(haut + 0.22)});")
    for xp in (x0 + 0.12, x0 + larg - 0.32):
        t.append(rf"\filldraw[fill=otMuted!35, draw=otInk, line width=0.8pt] ({f2(xp)},{f2(y0 - 0.3)}) rectangle ({f2(xp + 0.2)},{f2(y0)});")
    t.append(rf"\filldraw[fill=otMuted!35, draw=otInk, line width=0.8pt] ({f2(x0 - 0.42)},{f2(y0 + 0.06)}) rectangle ({f2(x0)},{f2(y0 + 0.2)});")
    t.append(rf"\filldraw[fill=otMuted!35, draw=otInk, line width=0.8pt] ({f2(x0 - 0.42)},{f2(y0 - 0.12)}) rectangle ({f2(x0 - 0.3)},{f2(y0 + 0.06)});")
    # graduations : un trait à chaque huitième, côté droit, vers l'intérieur
    for k in range(1, EX2_PARTS):
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0 + larg - 0.3)},{f2(y0 + k * HP)}) -- ({f2(x0 + larg)},{f2(y0 + k * HP)});")
    return haut


def badge(t, x, y, larg, texte, fond, bord, coul):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt, rounded corners=4pt] ({f2(x)},{f2(y - 0.36)}) rectangle ({f2(x + larg)},{f2(y + 0.36)});")
    etiq(t, x + larg / 2, y, texte, coul=coul, police=TXT)


def ex2_enonce():
    t = debut()
    x0, y0, larg = 1.4, 0.6, 1.8
    haut = fontaine(t, x0, y0, larg, [(0, EX2_PARTS, "otCitron!80", "")])
    accolade(t, x0 + larg + 0.12, haut, x0 + larg + 0.12, y0, deux_lignes(f"${EX2_PARTS}$ parts", "égales"), "west", 0.2, 0)
    badge(t, 5.3, 2.75, 3.0, rf"le matin : ${fr(EX2_MATIN, EX2_PARTS)}$", "otOrange!15", ORANGE, ORANGE)
    badge(t, 5.3, 1.55, 3.0, rf"l’après-midi : ${fr(1, EX2_APRES_MIDI)}$", "otGreenDark!12", VERT, VERT)
    return fin(t)


def bande(t, x0, y, h, n, pleines, fond, unite=EX2_PARTS * UB, bord_fin="otInk"):
    """Bande unité de longueur unite, partagée en n parts égales ; les parts d'indice dans pleines sont coloriées."""
    for k in range(n):
        case(t, x0 + k * unite / n, y, x0 + (k + 1) * unite / n, y + h, fond if k in pleines else "white", bord=bord_fin)


def ex2_q1():
    t = debut()
    x0, h = 1.6, 0.5
    ya, yb, yc = 3.9, 2.95, 1.3
    X = lambda k: x0 + k * UB  # noqa: E731
    bande(t, x0, ya, h, EX2_APRES_MIDI, {0}, "otGreenDark!22")
    etiq(t, x0 - 0.15, ya + h / 2, f"${fr(1, EX2_APRES_MIDI)}$", ancre="east", coul=VERT, police=GROS)
    bande(t, x0, yb, h, EX2_PARTS, set(range(AM8)), "otGreenDark!22")
    etiq(t, x0 - 0.15, yb + h / 2, f"${fr(AM8, EX2_PARTS)}$", ancre="east", coul=VERT, police=GROS)
    guide(t, X(AM8), yb + h, X(AM8), ya)
    for k in range(EX2_PARTS):
        fond = "otOrange!30" if k < EX2_MATIN else ("otGreenDark!22" if k < SERVI else "white")
        case(t, X(k), yc, X(k + 1), yc + h, fond)
    accolade(t, X(0), yc + h + 0.08, X(EX2_MATIN), yc + h + 0.08, rf"matin : ${fr(EX2_MATIN, EX2_PARTS)}$", "south", 0, 0.2, coul=ORANGE)
    accolade(t, X(EX2_MATIN), yc + h + 0.08, X(SERVI), yc + h + 0.08, rf"après-midi : ${fr(AM8, EX2_PARTS)}$", "south", 0, 0.2, coul=VERT)
    accolade(t, X(SERVI), yc - 0.08, X(0), yc - 0.08, rf"${fr(EX2_MATIN, EX2_PARTS)} + {fr(AM8, EX2_PARTS)} = {fr(SERVI, EX2_PARTS)}$", "north", 0, -0.2)
    return fin(t)


def ex2_q2():
    t = debut()
    x0, y0, larg = 1.4, 0.6, 1.8
    haut = fontaine(t, x0, y0, larg, [(0, RESTE, "otCitron!80", "")])
    xb = x0 + larg + 0.12
    accolade(t, xb, haut, xb, y0 + RESTE * HP, rf"servi : ${fr(SERVI, EX2_PARTS)}$", "west", 0.2, 0, coul=ORANGE)
    accolade(t, xb, y0 + RESTE * HP, xb, y0, rf"reste : ${fr(RESTE, EX2_PARTS)}$", "west", 0.2, 0, coul=VERT)
    etiq(t, 6.6, 3.7, rf"${fr(EX2_PARTS, EX2_PARTS)} - {fr(SERVI, EX2_PARTS)} = {fr(RESTE, EX2_PARTS)}$", police=GROS)
    return fin(t)


def ex2_q3():
    t = debut()
    x0, y0, larg = 3.0, 0.6, 1.8
    fontaine(t, x0, y0, larg, [(0, RESTE, "otCitron!80", ""), (RESTE, CIBLE, "otCitron!35", "")])
    t.append(rf"\draw[otInk, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f2(x0)},{f2(y0 + RESTE * HP)}) -- ({f2(x0 + larg)},{f2(y0 + RESTE * HP)});")
    ym = y0 + CIBLE * HP
    t.append(rf"\draw[{ROUGE}, line width=1.0pt] ({f2(x0 - 0.25)},{f2(ym)}) -- ({f2(x0 + larg)},{f2(ym)});")
    etiq(t, x0 - 0.35, ym, rf"moitié : ${fr(1, EX2_LENDEMAIN)} = {fr(CIBLE, EX2_PARTS)}$", ancre="east", coul=ROUGE, police=TXT)
    xb = x0 + larg + 0.12
    accolade(t, xb, ym, xb, y0 + RESTE * HP, rf"à ajouter : ${fr(AJOUT, EX2_PARTS)}$", "west", 0.2, 0, coul=ORANGE)
    accolade(t, xb, y0 + RESTE * HP, xb, y0, rf"reste : ${fr(RESTE, EX2_PARTS)}$", "west", 0.2, 0, coul=VERT)
    etiq(t, 6.5, 3.4, rf"${fr(CIBLE, EX2_PARTS)} - {fr(RESTE, EX2_PARTS)} = {fr(AJOUT, EX2_PARTS)}$", police=GROS)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Fractions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CE2};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Lire, fractions égales, comparer", "Synthèse : la citronnade"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite bande : 8 huitièmes, 3 + 4 coloriés
    for k in range(EX2_PARTS):
        fond = "otOrange!30" if k < EX2_MATIN else ("otGreenDark!22" if k < SERVI else "white")
        case(t, 4.9 + k * 0.45, 0.55, 4.9 + (k + 1) * 0.45, 1.0, fond)
    return fin(t)


FIGURES = {
    "feuilles-de-gommettes-capucine-et-elio": ex1_enonce(),
    "2-gommettes-sur-12-deux-douziemes": ex1_q1(),
    "2-douziemes-egal-1-sixieme-6-colonnes": ex1_q2(),
    "1-sixieme-plus-petit-que-1-demi": ex1_q3(),
    "fontaine-de-citronnade-graduee-en-8-parts": ex2_enonce(),
    "3-huitiemes-plus-1-demi-egal-7-huitiemes": ex2_q1(),
    "fontaine-il-reste-1-huitieme": ex2_q2(),
    "fontaine-ajouter-3-huitiemes-jusqu-a-la-moitie": ex2_q3(),
    "carte-exercices-fractions-ce2": carte(),
}
