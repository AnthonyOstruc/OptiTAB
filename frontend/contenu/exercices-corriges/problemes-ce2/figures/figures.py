# -*- coding: utf-8 -*-
"""Figures de la page « Problèmes de maths corrigés : CE2 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/problemes-ce2 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
schémas en barres sont à l'échelle : une barre a la longueur de la quantité
qu'elle représente, avec la même échelle dans les trois corrigés de chaque
exercice ; la droite du complément est graduée à son échelle propre.
../verifier.py relit ces données et les compare à la page.

La page a 2 exercices : ex1_* (problème en deux étapes : le chapiteau du
cirque) et ex2_* (synthèse : les coquillages de la plage).
"""
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
GROS = r"\otRegular\fontsize{12}{14}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_PLACES, EX1_SAMEDI, EX1_DE_PLUS = 1500, 1186, 245     # places, spectateurs samedi, de plus dimanche
EX2_ANOUK, EX2_FOIS, EX2_BOITES = 42, 4, 7                # coquillages d'Anouk, « fois plus », boîtes

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
S1 = 0.0028                                  # exercice 1 : 1 spectateur = 0,0028 cm (les trois corrigés)
S2 = 0.033                                   # exercice 2 : 1 coquillage = 0,033 cm (les trois corrigés)
DIMANCHE = EX1_SAMEDI + EX1_DE_PLUS
VIDES = EX1_PLACES - DIMANCHE
WEEKEND = EX1_SAMEDI + DIMANCHE
GASPARD = EX2_FOIS * EX2_ANOUK
ECART = GASPARD - EX2_ANOUK
TOTAL2 = EX2_ANOUK + GASPARD
PAR_BOITE = TOTAL2 // EX2_BOITES
DIZAINE_SUP = (DIMANCHE // 10 + 1) * 10      # 1 440 : la dizaine suivante, premier saut du complément


def f2(x):
    return f"{float(x):.3f}"


def lx(n):
    """Entier en LaTeX : 1\\,186 (espace fine dès 4 chiffres)."""
    s = str(n)
    return r"\,".join([s[max(0, i - 3):i] for i in range(len(s), 0, -3)][::-1]) if len(s) >= 4 else s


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
    etiq(t, (xa + xb) / 2, y + 0.75 * h, texte, ancre="south", coul=coul, police=police)


def guide(t, x, ya, yb):
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")


# ---------------------------------------------------------------------------
# Exercice 1 : le chapiteau du cirque
# ---------------------------------------------------------------------------
def chapiteau(t, xa, xb, yb, yt, ys):
    """Chapiteau : murs rayés de xa à xb (de yb à yt), toit pointu jusqu'à ys, porte et fanion."""
    n = 8
    w = (xb - xa) / n
    for k in range(n):
        fond = "otRed!45" if k % 2 == 0 else "white"
        t.append(rf"\fill[{fond}] ({f2(xa + k * w)},{f2(yb)}) rectangle ({f2(xa + (k + 1) * w)},{f2(yt)});")
    t.append(rf"\draw[otRed!70!black, line width=0.9pt] ({f2(xa)},{f2(yb)}) rectangle ({f2(xb)},{f2(yt)});")
    xm = (xa + xb) / 2
    t.append(rf"\filldraw[fill=otRed!60, draw=otRed!70!black, line width=0.9pt] ({f2(xa - 0.2)},{f2(yt)}) -- ({f2(xm)},{f2(ys)}) -- ({f2(xb + 0.2)},{f2(yt)}) -- cycle;")
    t.append(rf"\filldraw[fill=otInk!80, draw=otInk, line width=0.6pt] ({f2(xm - 0.32)},{f2(yb)}) -- ({f2(xm)},{f2(yb + 0.75)}) -- ({f2(xm + 0.32)},{f2(yb)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xm)},{f2(ys)}) -- ({f2(xm)},{f2(ys + 0.42)});")
    t.append(rf"\filldraw[fill=otOrange!70, draw=otOrange!80!black, line width=0.5pt] ({f2(xm)},{f2(ys + 0.42)}) -- ({f2(xm + 0.3)},{f2(ys + 0.33)}) -- ({f2(xm)},{f2(ys + 0.24)}) -- cycle;")


def ardoise(t, xa, ya, xb, yb, jour, texte, coul):
    t.append(rf"\filldraw[fill=otNavy!6, draw=otNavy!50, line width=0.8pt, rounded corners=4pt] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(yb)});")
    etiq(t, (xa + xb) / 2, yb - 0.12, jour, ancre="north", coul=NAVY, police=GRAS)
    etiq(t, (xa + xb) / 2, (ya + yb - 0.5) / 2, texte, coul=coul, police=TXT)


def ex1_enonce():
    t = debut()
    chapiteau(t, 0.6, 3.2, 1.0, 2.2, 3.3)
    etiq(t, 1.9, 0.85, f"${lx(EX1_PLACES)}$ places", ancre="north", coul="otInk", police=GRAS)
    ardoise(t, 4.0, 2.0, 8.9, 3.2, "samedi", f"${lx(EX1_SAMEDI)}$ spectateurs", NAVY)
    ardoise(t, 4.0, 0.5, 8.9, 1.7, "dimanche", f"${EX1_DE_PLUS}$ de plus que samedi", VERT)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    h = 0.55
    if q == 1:
        x0, ys, yd = 1.85, 2.1, 0.95
        X = lambda v: x0 + v * S1  # noqa: E731
        etiq(t, x0 - 0.15, ys + h / 2, "samedi", ancre="east", coul="otInk", police=GRAS)
        etiq(t, x0 - 0.15, yd + h / 2, "dimanche", ancre="east", coul="otInk", police=GRAS)
        barre(t, x0, X(EX1_SAMEDI), ys, h, "otNavy!22")
        etiq(t, X(EX1_SAMEDI / 2), ys + h / 2, f"${lx(EX1_SAMEDI)}$", coul=NAVY)
        barre(t, x0, X(EX1_SAMEDI), yd, h, "otNavy!22")
        etiq(t, X(EX1_SAMEDI / 2), yd + h / 2, f"${lx(EX1_SAMEDI)}$", coul=NAVY)
        barre(t, X(EX1_SAMEDI), X(DIMANCHE), yd, h, "otGreenDark!22")
        etiq(t, X(EX1_SAMEDI + EX1_DE_PLUS / 2), yd + h / 2, f"${EX1_DE_PLUS}$", coul=VERT)
        guide(t, X(EX1_SAMEDI), ys, yd + h)
        accolade_bas(t, X(EX1_SAMEDI), X(DIMANCHE), yd - 0.08, f"${EX1_DE_PLUS}$ de plus", coul=VERT)
        etiq(t, 0.2, -0.15, rf"dimanche : ${lx(EX1_SAMEDI)} + {EX1_DE_PLUS} = {lx(DIMANCHE)}$", ancre="west", coul="otInk")
    elif q == 2:
        x0, y = 1.0, 2.75
        X = lambda v: x0 + v * S1  # noqa: E731
        barre(t, x0, X(DIMANCHE), y, h, "otGreenDark!22")
        etiq(t, X(DIMANCHE / 2), y + h / 2, f"${lx(DIMANCHE)}$ spectateurs", coul=VERT)
        barre(t, X(DIMANCHE), X(EX1_PLACES), y, h, "white", bord=ROUGE, style=", dash pattern=on 2pt off 1.5pt")
        accolade_haut(t, x0, X(EX1_PLACES), y + h + 0.08, f"le chapiteau : ${lx(EX1_PLACES)}$ places", police=TXT)
        accolade_bas(t, X(DIMANCHE), X(EX1_PLACES), y - 0.08, deux_lignes(f"${VIDES}$ places", "vides"), coul=ROUGE)
        # la droite du complément, à son échelle propre
        u, yl = 0.095, 0.75
        D = lambda v: 0.6 + (v - DIMANCHE) * u  # noqa: E731
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(D(DIMANCHE) - 0.2)},{f2(yl)}) -- ({f2(D(EX1_PLACES) + 0.4)},{f2(yl)});")
        for v in (DIMANCHE, DIZAINE_SUP, EX1_PLACES):
            t.append(rf"\draw[otInk, line width=0.9pt] ({f2(D(v))},{f2(yl - 0.12)}) -- ({f2(D(v))},{f2(yl + 0.12)});")
            etiq(t, D(v), yl - 0.17, f"${lx(v)}$", ancre="north", coul="otInk", police=PETIT)
        saut(t, D(DIMANCHE), D(DIZAINE_SUP) - 0.03, yl + 0.06, 0.5, f"$+{DIZAINE_SUP - DIMANCHE}$")
        saut(t, D(DIZAINE_SUP), D(EX1_PLACES) - 0.03, yl + 0.06, 0.7, f"$+{EX1_PLACES - DIZAINE_SUP}$")
        etiq(t, 0.2, -0.25, rf"${DIZAINE_SUP - DIMANCHE} + {EX1_PLACES - DIZAINE_SUP} = {VIDES}$, et ${lx(DIMANCHE)} + {VIDES} = {lx(EX1_PLACES)}$", ancre="west", coul=ROUGE)
    else:
        x0, y = 0.4, 1.6
        X = lambda v: x0 + v * S1  # noqa: E731
        barre(t, x0, X(EX1_SAMEDI), y, h, "otNavy!22")
        etiq(t, X(EX1_SAMEDI / 2), y + h / 2, f"samedi : ${lx(EX1_SAMEDI)}$", coul=NAVY)
        barre(t, X(EX1_SAMEDI), X(WEEKEND), y, h, "otGreenDark!22")
        etiq(t, X(EX1_SAMEDI + DIMANCHE / 2), y + h / 2, f"dimanche : ${lx(DIMANCHE)}$", coul=VERT)
        accolade_bas(t, x0, X(WEEKEND), y - 0.08, rf"${lx(EX1_SAMEDI)} + {lx(DIMANCHE)} = {lx(WEEKEND)}$ spectateurs", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les coquillages de la plage
# ---------------------------------------------------------------------------
def seau(t, xc, yb, fond, bord):
    """Seau de plage : corps évasé vers le haut, anse en arc."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.9pt] ({f2(xc - 0.5)},{f2(yb)}) -- ({f2(xc + 0.5)},{f2(yb)}) -- ({f2(xc + 0.68)},{f2(yb + 1.2)}) "
             rf"-- ({f2(xc - 0.68)},{f2(yb + 1.2)}) -- cycle;")
    t.append(rf"\draw[{bord}, line width=0.9pt] ({f2(xc - 0.62)},{f2(yb + 1.1)}) .. controls ({f2(xc - 0.5)},{f2(yb + 1.95)}) and ({f2(xc + 0.5)},{f2(yb + 1.95)}) .. ({f2(xc + 0.62)},{f2(yb + 1.1)});")


def coquillage(t, x, y, s=1.0):
    """Coquille Saint-Jacques stylisée (décor, un seul dessin)."""
    t.append(rf"\filldraw[fill=otOrange!35, draw=otOrange!80!black, line width=0.7pt] ({f2(x)},{f2(y)}) -- ({f2(x - 0.42 * s)},{f2(y + 0.42 * s)}) "
             rf"arc[start angle=135, end angle=45, radius={f2(0.594 * s)}] -- cycle;")
    for a in (-0.24, 0, 0.24):
        t.append(rf"\draw[otOrange!80!black, line width=0.5pt] ({f2(x)},{f2(y)}) -- ({f2(x + a * s)},{f2(y + 0.55 * s)});")


def ex2_enonce():
    t = debut()
    for xc, nom, contenu, sous, fond, bord in ((1.2, "Anouk", f"${EX2_ANOUK}$", "coquillages", "otNavy!18", NAVY),
                                              (5.6, "Gaspard", "?", f"${EX2_FOIS}$ fois plus", "otOrange!22", ORANGE)):
        seau(t, xc, 1.0, fond, bord)
        etiq(t, xc, 1.6, contenu, coul=bord, police=GROS)
        etiq(t, xc, 0.85, nom, ancre="north", coul="otInk", police=GRAS)
        etiq(t, xc, 0.4, sous, ancre="north", coul=bord, police=PETIT)
    coquillage(t, 3.4, 1.3, 1.3)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    h = 0.55
    if q in (1, 2):
        x0, ya, yg = 1.75, 2.0, 0.9
        X = lambda v: x0 + v * S2  # noqa: E731
        etiq(t, x0 - 0.15, ya + h / 2, "Anouk", ancre="east", coul="otInk", police=GRAS)
        etiq(t, x0 - 0.15, yg + h / 2, "Gaspard", ancre="east", coul="otInk", police=GRAS)
        barre(t, x0, X(EX2_ANOUK), ya, h, "otNavy!22")
        etiq(t, X(EX2_ANOUK / 2), ya + h / 2, f"${EX2_ANOUK}$", coul=NAVY)
        for k in range(EX2_FOIS):
            fond = "otOrange!30" if (q == 1 or k == 0) else "otGreenDark!22"
            barre(t, X(k * EX2_ANOUK), X((k + 1) * EX2_ANOUK), yg, h, fond)
            etiq(t, X((k + 0.5) * EX2_ANOUK), yg + h / 2, f"${EX2_ANOUK}$", coul=ORANGE if fond == "otOrange!30" else VERT)
        guide(t, X(EX2_ANOUK), ya, yg + h)
        if q == 1:
            accolade_bas(t, x0, X(GASPARD), yg - 0.08, rf"${EX2_FOIS} \times {EX2_ANOUK} = {GASPARD}$", coul=ORANGE, police=TXT)
        else:
            accolade_bas(t, X(EX2_ANOUK), X(GASPARD), yg - 0.08, rf"de plus : ${EX2_FOIS - 1} \times {EX2_ANOUK} = {ECART}$", coul=VERT, police=TXT)
            etiq(t, 0.2, -0.15, rf"${GASPARD} - {EX2_ANOUK} = {ECART}$", ancre="west", coul=VERT)
    else:
        x0, yh, yb = 0.6, 2.2, 1.1
        X = lambda v: x0 + v * S2  # noqa: E731
        barre(t, x0, X(EX2_ANOUK), yh, h, "otNavy!22")
        etiq(t, X(EX2_ANOUK / 2), yh + h / 2, f"${EX2_ANOUK}$", coul=NAVY)
        barre(t, X(EX2_ANOUK), X(TOTAL2), yh, h, "otOrange!30")
        etiq(t, X(EX2_ANOUK + GASPARD / 2), yh + h / 2, f"${GASPARD}$", coul=ORANGE)
        accolade_haut(t, x0, X(TOTAL2), yh + h + 0.08, rf"ensemble : ${EX2_ANOUK} + {GASPARD} = {TOTAL2}$", police=TXT)
        for k in range(EX2_BOITES):
            barre(t, X(k * PAR_BOITE), X((k + 1) * PAR_BOITE), yb, h, "otGreenDark!22")
            etiq(t, X((k + 0.5) * PAR_BOITE), yb + h / 2, f"${PAR_BOITE}$", coul=VERT)
        accolade_bas(t, x0, X(TOTAL2), yb - 0.08, rf"${EX2_BOITES}$ boîtes : ${EX2_BOITES} \times {PAR_BOITE} = {TOTAL2}$", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Problèmes};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CE2};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Problème en deux étapes", "Synthèse : fois plus, écart, partage"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit schéma en barres : une part, puis quatre fois plus
    barre(t, 4.9, 5.7, 1.2, 0.4, "otNavy!22")
    for k in range(4):
        barre(t, 4.9 + 0.8 * k, 5.7 + 0.8 * k, 0.45, 0.4, "otOrange!30")
    etiq(t, 8.25, 0.65, r"$\times 4$", ancre="west", coul=VERT, police=GRAS)
    return fin(t)


FIGURES = {
    "chapiteau-du-cirque-1500-places-samedi-et-dimanche": ex1_enonce(),
    "dimanche-1186-plus-245-egal-1431": ex1_corrige(1),
    "1500-places-1431-occupees-69-vides": ex1_corrige(2),
    "week-end-1186-plus-1431-egal-2617": ex1_corrige(3),
    "coquillages-anouk-42-gaspard-4-fois-plus": ex2_enonce(),
    "gaspard-4-fois-42-egal-168": ex2_corrige(1),
    "ecart-168-moins-42-egal-126": ex2_corrige(2),
    "210-coquillages-dans-7-boites-de-30": ex2_corrige(3),
    "carte-exercices-problemes-ce2": carte(),
}
