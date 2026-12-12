# -*- coding: utf-8 -*-
"""Figures de la page « Lentille convergente : exercices corrigés (Seconde) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/lentille-convergente-seconde --planche --jobs 3

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : lentille, foyers symétriques,
rayons particuliers (par O non dévié, parallèle à l'axe puis par F', par F puis
parallèle), image au point où les rayons se coupent, cotes et échelles.

La page a 4 exercices : ex1_* (la lentille du phare), ex2_* (la flamme de
l'escape game), ex3_* (l'œil qui accommode) et ex4_* (type bac : la Lune à la
grande lunette de Meudon).
"""
import math
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
NAVY, VERT, GRIS = "otNavy", "otGreenDark", "otMuted"

PREAMBULE_EXTRA = r"""
\definecolor{cLampe}{HTML}{D29A00}
\definecolor{cSoleil}{HTML}{E2662B}
\definecolor{cFlamme}{HTML}{E8741A}
\definecolor{cParO}{HTML}{1F6FB2}
\definecolor{cPara}{HTML}{C2185B}
\definecolor{cParF}{HTML}{7B2FBE}
\definecolor{cMur}{HTML}{D9D4CC}
\definecolor{cOeil}{HTML}{FBE6DF}
\definecolor{cRetine}{HTML}{C0392B}
\definecolor{cVue}{HTML}{D98404}
\definecolor{cLune}{HTML}{A7ADB5}
\definecolor{cTube}{HTML}{E4E7EC}
\definecolor{cNuit}{HTML}{3F6FB5}
\definecolor{cIris}{HTML}{3F6FB5}
\definecolor{cCristallin}{HTML}{E4E7EC}
\definecolor{cCocci}{HTML}{D32F2F}
\definecolor{cSud}{HTML}{C0392B}
"""


def arrondi(x, d):
    q = Decimal(F(x).numerator) / Decimal(F(x).denominator)
    return F(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_F_MM = 920                     # lentille de Fresnel du premier ordre : distance focale 920 mm
EX1_F6_MM = 150                    # lentille du sixième ordre : 150 mm
EX1_CM_PAR_CM = F(1, 30)           # schémas : 1 cm de dessin pour 30 cm
EX2_F = F(15)                      # distance focale de la lentille de l'escape game, en cm
EX2_OA = F(-25)                    # position de la flamme (algébrique, en cm)
EX2_AB = F(5)                      # hauteur de la flamme, en cm
EX2_CARREAU = F(5, 2)              # un carreau du quadrillage représente 2,5 cm
EX3_RETINE_MM = 17                 # œil réduit : écran (rétine) à 17 mm de la lentille
EX3_EOL_M, EX3_EOL_KM = 200, 10    # éolienne : 200 m de haut, pale dressée, à 10 km
EX3_COCCI_MM, EX3_COCCI_CM = F(8), 20   # coccinelle de 8,0 mm, à 20 cm de l'œil
EX4_F_M = F(1623, 100)             # grande lunette de Meudon : distance focale 16,23 m
EX4_DIAM_CM = 83                   # diamètre de l'objectif
EX4_LUNE_KM, EX4_DIST_KM = 3474, 384400   # diamètre de la Lune et distance moyenne Terre-Lune
EX4_PLAQUE_CM = (18, 24)           # plaques photographiques de 18 cm × 24 cm

# Grandeurs calculées, comme dans la page
EX1_F_M = F(EX1_F_MM, 1000)                                   # 0,92 m
EX1_FF_M = 2 * EX1_F_M                                        # 1,84 m
EX1_RAPPORT = arrondi(F(EX1_F_MM, EX1_F6_MM), 1)              # 6,1
EX2_OA2 = 1 / (1 / EX2_F + 1 / EX2_OA)                        # 37,5 cm (lu sur la construction)
EX2_GAMMA = EX2_OA2 / EX2_OA                                  # −1,5
EX2_A2B2 = EX2_GAMMA * EX2_AB                                 # −7,5 cm
EX2_CAR = {nom: v / EX2_CARREAU for nom, v in (("f", EX2_F), ("OA", EX2_OA), ("AB", EX2_AB), ("OA2", EX2_OA2), ("A2B2", EX2_A2B2))}
EX3_IMG_EOL_MM = F(EX3_EOL_M * 1000) * EX3_RETINE_MM / (EX3_EOL_KM * 10 ** 6)            # 0,34 mm (exact)
EX3_IMG_COC_MM = EX3_COCCI_MM * EX3_RETINE_MM / (EX3_COCCI_CM * 10)                      # 0,68 mm (exact)
EX3_F_ACCOM = EX3_RETINE_MM * EX3_COCCI_MM / (EX3_COCCI_MM + EX3_IMG_COC_MM)             # 3400/217 mm
EX3_F_ACCOM_MM = arrondi(EX3_F_ACCOM, 1)                                                 # 15,7 mm
EX4_IMG_CM = arrondi(F(EX4_LUNE_KM) * EX4_F_M * 100 / EX4_DIST_KM, 1)                    # 14,7 cm
EX4_IMG_OEIL_MM = arrondi(F(EX4_LUNE_KM) * EX3_RETINE_MM / EX4_DIST_KM, 2)              # 0,15 mm
EX4_RAPPORT = arrondi(EX4_F_M * 1000 / EX3_RETINE_MM, 0)                                 # 955


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 0{,}92 ; 384\\,400."""
    x = F(x)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    s = f"{q}"
    signe = ""
    if s.startswith("-"):
        signe, s = "-", s[1:]
    ent, _, frac = s.partition(".")
    groupes = []
    while len(ent) > 3 and ent.isdigit():
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = "\\,".join([ent] + groupes)
    return signe + ent + ("{,}" + frac if frac else "")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


BLANC = ", fill=white"


def rayon(t, a, b, coul, epais=1.2, fleche=True):
    """Rayon lumineux de a vers b ; flèche au milieu, dans le sens de propagation."""
    t.append(rf"\draw[{coul}, line width={epais}pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    if fleche:
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.4mm, width=2mm]}}] ({f2(a[0])},{f2(a[1])}) -- ({f2(m[0])},{f2(m[1])});")


def lentille(t, x, h, y=0.0):
    """Lentille mince convergente : segment, pointes de flèche tournées vers l'extérieur."""
    t.append(rf"\draw[{NAVY}, line width=1.4pt, {{Stealth[length=2.2mm, width=2.6mm]}}-{{Stealth[length=2.2mm, width=2.6mm]}}] "
             rf"({f2(x)},{f2(y - h)}) -- ({f2(x)},{f2(y + h)});")


def axe(t, x1, x2, y=0.0):
    t.append(rf"\draw[otInk!70, line width=0.7pt] ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)});")


def marque(t, x, nom, y=0.0, coul="otInk", ancre="north", dx=0.0, dy=-0.14, extra=""):
    """Point de l'axe (foyer, centre optique, image) : petit trait vertical et son nom."""
    t.append(rf"\draw[{coul}, line width=0.9pt] ({f2(x)},{f2(y - 0.09)}) -- ({f2(x)},{f2(y + 0.09)});")
    etiq(t, x + dx, y + dy, nom, ancre=ancre, coul=coul, extra=extra)


def cote(t, a, b, texte, coul=GRIS, ancre="south", dx=0.0, dy=0.06, police=TXT, extra=""):
    """Cote de a à b (flèches aux deux bouts) ; texte au milieu, décalé de (dx, dy)."""
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm, width=1.4mm]}}-{{Stealth[length=1.6mm, width=1.4mm]}}] "
             rf"({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    etiq(t, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, texte, ancre=ancre, coul=coul, police=police, extra=extra)


def echelle(t, x, y, longueur, texte):
    """Échelle graphique : un segment de la longueur donnée (en cm de dessin) et sa valeur réelle."""
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x)},{f2(y)}) -- ({f2(x + longueur)},{f2(y)});")
    for xx in (x, x + longueur):
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(xx)},{f2(y - 0.07)}) -- ({f2(xx)},{f2(y + 0.07)});")
    etiq(t, x + longueur / 2, y - 0.1, texte, ancre="north", police=PETIT)


def legende(t, x, y, lignes, ancre="north west", pas=0.5, police=LEG):
    for coul, texte in lignes:
        etiq(t, x, y, texte, ancre=ancre, coul=coul, police=police)
        y -= pas
    return y


def sans_echelle(t, x, y, ancre="south east"):
    etiq(t, x, y, "schéma sans échelle", ancre=ancre, coul=GRIS, police=PETIT)


# ---------------------------------------------------------------------------
# Exercice 1 : la lentille du phare (1 cm de dessin pour 30 cm)
# ---------------------------------------------------------------------------
K1 = float(EX1_CM_PAR_CM)
FX1 = EX1_F_MM / 10 * K1           # distance focale dessinée : 3,067 cm
H1 = 1.6                           # demi-hauteur du symbole de la lentille
HAUTEURS1 = (1.3, 0.65, 0.0, -0.65, -1.3)
XD1 = FX1 + 1.15                   # bout droit des rayons


def lampe(t, x, y=0.0, nom=True):
    t.append(rf"\fill[cLampe] ({f2(x)},{f2(y)}) circle (0.13);")
    t.append(rf"\draw[otInk!70, line width=0.5pt] ({f2(x)},{f2(y)}) circle (0.13);")
    if nom:
        etiq(t, x - 0.12, y + 0.14, "lampe", ancre="south east", coul="otInk!80")


def ex1_base(t, echelle_x=None):
    axe(t, -FX1 - 1.0, XD1)
    lentille(t, 0, H1)
    etiq(t, 0.1, -0.12, "$O$", ancre="north west")
    echelle(t, echelle_x if echelle_x is not None else -FX1 - 0.95, -H1 - 0.45, 1.0, "$30$ cm")


def ex1_enonce():
    t = debut()
    ex1_base(t)
    lampe(t, -FX1)
    etiq(t, 0, H1 + 0.12, "lentille de Fresnel", ancre="south", coul=NAVY)
    etiq(t, XD1, 0.95, "vers la mer", ancre="south east", coul=GRIS)
    return fin(t)


def ex1_foyers():
    t = debut()
    ex1_base(t)
    lampe(t, -FX1)
    marque(t, -FX1, "$F$", coul=NAVY, dy=-0.18)
    marque(t, FX1, "$F'$", coul=NAVY, dy=-0.18)
    cote(t, (-FX1, 0.75), (0, 0.75), r"$0{,}92$ m")
    cote(t, (0, 0.75), (FX1, 0.75), r"$0{,}92$ m")
    cote(t, (-FX1, -1.05), (FX1, -1.05), r"$FF' = 1{,}84$ m", coul=VERT, ancre="north", dx=1.5, dy=-0.06)
    return fin(t)


def ex1_nuit():
    t = debut()
    ex1_base(t)
    for h in HAUTEURS1:
        rayon(t, (-FX1, 0), (0, h), "cLampe")
        rayon(t, (0, h), (XD1, h), "cLampe")
    lampe(t, -FX1)
    marque(t, -FX1, "$F$", coul=NAVY, dy=-0.18)
    etiq(t, XD1, H1 + 0.08, "faisceau parallèle", ancre="south east", coul=VERT)
    return fin(t)


def ex1_jour():
    t = debut()
    ex1_base(t, echelle_x=FX1 + 0.1)
    for h in HAUTEURS1:
        rayon(t, (XD1, h), (0, h), "cSoleil")
        rayon(t, (0, h), (-FX1, 0), "cSoleil")
    lampe(t, -FX1)
    etiq(t, XD1, H1 + 0.08, "rayons du Soleil", ancre="south east", coul="cSoleil")
    cote(t, (-FX1, -H1 - 0.3), (0, -H1 - 0.3), r"$0{,}92$ m", ancre="north", dy=-0.06)
    return fin(t)


def ex1_ordres():
    """Question 4 : les deux lentilles à la même échelle ; rayons parallèles convergeant en F'."""
    t = debut()
    for y0, f_mm, nom in ((1.25, EX1_F_MM, "premier ordre"), (-1.25, EX1_F6_MM, "sixième ordre")):
        fx = f_mm / 10 * K1
        axe(t, -1.3, FX1 + 0.6, y=y0)
        lentille(t, 0, 0.75, y=y0)
        for h in (0.45, -0.45):
            rayon(t, (-1.3, y0 + h), (0, y0 + h), "cLampe")
            rayon(t, (0, y0 + h), (fx, y0), "cLampe")
        marque(t, fx, "$F'$", y=y0, coul=NAVY, ancre="south west", dx=0.06, dy=0.08)
        etiq(t, -1.35, y0 + 0.95, rf"{nom} : $f' = {f_mm}$ mm", ancre="south west", coul=NAVY)
    echelle(t, FX1 - 0.4, -2.55, 1.0, "$30$ cm")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la flamme de l'escape game (quadrillage : un carreau pour 2,5 cm)
# ---------------------------------------------------------------------------
C2 = 0.27                          # côté d'un carreau, en cm de dessin
X2MIN, X2MAX, Y2 = -11, 17, 4      # quadrillage, en carreaux
XA2, YB2 = float(EX2_CAR["OA"]), float(EX2_CAR["AB"])          # −10 ; 2
XF2 = float(EX2_CAR["f"])                                       # 6
XA2b, YB2b = float(EX2_CAR["OA2"]), float(EX2_CAR["A2B2"])      # 15 ; −3


def c(x):
    return x * C2


def ex2_base(t, foyers=True):
    t.append(rf"\draw[otMuted!40, line width=0.3pt, step={f2(C2)}] ({f2(c(X2MIN))},{f2(c(-Y2))}) grid ({f2(c(X2MAX))},{f2(c(Y2))});")
    axe(t, c(X2MIN), c(X2MAX))
    lentille(t, 0, c(3.6))
    etiq(t, -0.06, -0.08, "$O$", ancre="north east", extra=BLANC)
    if foyers:
        marque(t, c(-XF2), "$F$", coul=NAVY, ancre="north east", dx=-0.04, dy=-0.08, extra=BLANC)
        marque(t, c(XF2), "$F'$", coul=NAVY, ancre="south west", dx=0.05, dy=0.07, extra=BLANC)
    t.append(rf"\draw[cFlamme, line width=1.7pt, -{{Stealth[length=2.4mm, width=2.2mm]}}] ({f2(c(XA2))},0) -- ({f2(c(XA2))},{f2(c(YB2))});")
    etiq(t, c(XA2), -0.08, "$A$", ancre="north", extra=BLANC)
    etiq(t, c(XA2) - 0.08, c(YB2), "$B$", ancre="east", extra=BLANC)


def ex2_carreau(t):
    etiq(t, c(X2MIN), c(Y2) + 0.06, r"un carreau représente $2{,}5$ cm", ancre="south west", coul=GRIS, police=PETIT)


def ex2_rayons(t, epais=1.1):
    b, bb = (c(XA2), c(YB2)), (c(XA2b), c(YB2b))
    rayon(t, b, bb, "cParO", epais)                                   # par O, non dévié
    rayon(t, b, (0, c(YB2)), "cPara", epais)                          # parallèle à l'axe…
    rayon(t, (0, c(YB2)), bb, "cPara", epais)                         # … puis par F'
    rayon(t, b, (0, c(YB2b)), "cParF", epais)                         # par F…
    rayon(t, (0, c(YB2b)), bb, "cParF", epais)                        # … puis parallèle à l'axe


def ex2_image(t):
    t.append(rf"\draw[cFlamme, line width=1.7pt, -{{Stealth[length=2.4mm, width=2.2mm]}}] ({f2(c(XA2b))},0) -- ({f2(c(XA2b))},{f2(c(YB2b))});")


def ex2_enonce():
    t = debut()
    ex2_base(t)
    ex2_carreau(t)
    etiq(t, c(XA2) + 0.1, c(YB2) + 0.12, "flamme", ancre="south west", coul="cFlamme", extra=BLANC)
    return fin(t)


def ex2_construction():
    t = debut()
    ex2_base(t)
    ex2_rayons(t)
    ex2_image(t)
    etiq(t, c(XA2b), 0.08, "$A'$", ancre="south", extra=BLANC)
    etiq(t, c(XA2b) + 0.08, c(YB2b), "$B'$", ancre="west", extra=BLANC)
    legende(t, c(X2MIN) + 0.05, c(-Y2) - 0.08, [("cParO", "par $O$ : non dévié"), ("cPara", "parallèle à l’axe, puis par $F'$"),
                                                 ("cParF", "par $F$, puis parallèle à l’axe")], pas=0.42, police=TXT)
    return fin(t)


def ex2_lecture():
    t = debut()
    ex2_base(t)
    ex2_rayons(t, epais=0.7)
    ex2_image(t)
    etiq(t, c(XA2b) + 0.03, c(YB2b) - 0.05, "$B'$", ancre="north west", extra=BLANC)
    cote(t, (0, c(Y2) + 0.25), (c(XA2b), c(Y2) + 0.25), r"$15$ carreaux, soit $\overline{OA'} = 37{,}5$ cm", coul=VERT)
    t.append(rf"\draw[{VERT}, line width=0.5pt, dash pattern=on 2pt off 2pt] ({f2(c(XA2b))},0) -- ({f2(c(XA2b))},{f2(c(Y2) + 0.25)});")
    t.append(rf"\draw[{VERT}, line width=0.6pt, {{Stealth[length=1.6mm, width=1.4mm]}}-{{Stealth[length=1.6mm, width=1.4mm]}}] "
             rf"({f2(c(XA2b + 1.5))},0) -- ({f2(c(XA2b + 1.5))},{f2(c(YB2b))});")
    etiq(t, c(X2MAX), c(-Y2) - 0.16, r"hauteur de l’image : $3$ carreaux, soit $7{,}5$ cm", ancre="north east", coul=VERT)
    return fin(t)


def ex2_mur():
    t = debut()
    ex2_base(t)
    t.append(rf"\fill[cMur] ({f2(c(XA2b))},{f2(c(-Y2))}) rectangle ({f2(c(XA2b) + 0.22)},{f2(c(Y2))});")
    t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(c(XA2b))},{f2(c(-Y2))}) -- ({f2(c(XA2b))},{f2(c(Y2))});")
    ex2_rayons(t, epais=0.7)
    ex2_image(t)
    etiq(t, c(XA2b) + 0.3, c(Y2) - 0.05, "mur", ancre="north west", coul="otInk!80")
    legende(t, c(X2MIN) + 0.05, c(-Y2) - 0.08, [(VERT, "image réelle, renversée, agrandie"),
                                                 (GRIS, r"mur à $37{,}5$ cm de la lentille")], pas=0.45, police=TXT)
    return fin(t)


def ex2_triangles():
    t = debut()
    ex2_base(t, foyers=False)
    b, bb = (c(XA2), c(YB2)), (c(XA2b), c(YB2b))
    t.append(rf"\fill[cFlamme!18] ({f2(c(XA2))},0) -- ({f2(b[0])},{f2(b[1])}) -- (0,0) -- cycle;")
    t.append(rf"\fill[otGreen!22] (0,0) -- ({f2(c(XA2b))},0) -- ({f2(bb[0])},{f2(bb[1])}) -- cycle;")
    rayon(t, b, bb, "cParO", 1.1)
    ex2_image(t)
    t.append(rf"\draw[cFlamme, line width=1.7pt, -{{Stealth[length=2.4mm, width=2.2mm]}}] ({f2(c(XA2))},0) -- ({f2(c(XA2))},{f2(c(YB2))});")
    etiq(t, c(XA2b), 0.08, "$A'$", ancre="south", extra=BLANC)
    etiq(t, c(XA2b) + 0.08, c(YB2b), "$B'$", ancre="west", extra=BLANC)
    cote(t, (c(XA2), c(Y2) + 0.25), (0, c(Y2) + 0.25), r"$\overline{OA} = -25$ cm", coul="cFlamme")
    cote(t, (0, c(Y2) + 0.25), (c(XA2b), c(Y2) + 0.25), r"$\overline{OA'} = 37{,}5$ cm", coul=VERT)
    legende(t, c(X2MIN) + 0.05, c(-Y2) - 0.08, [("cFlamme", r"$\overline{AB} = 5{,}0$ cm"), (VERT, r"$\overline{A'B'} = -7{,}5$ cm")], pas=0.45, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'œil qui accommode
# ---------------------------------------------------------------------------
S3 = 0.2                           # coupe de l'œil : 0,2 cm de dessin par mm
M3 = 0.25                          # œil réduit : 0,25 cm de dessin par mm


def ex3_coupe():
    """Coupe de l'œil (dimensions moyennes : 24 mm de long)."""
    t = debut()
    s = S3
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=cOeil] ({f2(12 * s)},0) circle ({f2(12 * s)});")
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=cOeil] ({f2(1.33 * s)},{f2(5.5 * s)}) arc[start angle=135.2, end angle=224.8, radius={f2(7.8 * s)}];")
    for sg in (1, -1):
        t.append(rf"\draw[cIris, line width=2.2pt] ({f2(3.0 * s)},{f2(sg * 1.9 * s)}) -- ({f2(3.0 * s)},{f2(sg * 5.6 * s)});")
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=cCristallin] ({f2(5.0 * s)},0) ellipse ({f2(1.9 * s)} and {f2(4.3 * s)});")
    t.append(rf"\draw[cRetine, line width=2.0pt] ({f2(12 * s)},0) ++(-62:{f2(12 * s)}) arc[start angle=-62, end angle=62, radius={f2(12 * s)}];")
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=cOeil] ({f2(23.6 * s)},{f2(-1.6 * s)}) -- ({f2(28.5 * s)},{f2(-2.4 * s)}) -- "
             rf"({f2(28.5 * s)},{f2(1.0 * s)}) -- ({f2(23.8 * s)},{f2(1.4 * s)});")
    for (xp, yp), (xt, yt), texte, ancre in (((0.4, 4.0), (-1.2, 9.0), "cornée", "south"), ((3.0, 5.6), (1.6, 12.5), "iris", "south"),
                                              ((5.0, 3.6), (9.5, 12.5), "cristallin", "south"), ((22.6, 6.0), (25.5, 10.5), "rétine", "south west"),
                                              ((27.0, -2.2), (27.5, -7.0), "nerf optique", "north")):
        t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(xp * s)},{f2(yp * s)}) -- ({f2(xt * s)},{f2(yt * s)});")
        etiq(t, xt * s, yt * s, texte, ancre=ancre, coul="otInk!85")
    t.append(rf"\draw[cVue, line width=0.9pt, dash pattern=on 3pt off 2pt] ({f2(-3.0 * s)},0) -- ({f2(24 * s)},0);")
    etiq(t, -3.0 * s - 0.06, 0, "lumière", ancre="east", coul="cVue", police=PETIT)
    return fin(t)


def ex3_modele():
    t = debut()
    m = M3
    x0, xe = -6.0, float(EX3_RETINE_MM)
    axe(t, x0 * m, (xe + 1.0) * m)
    for sg in (1, -1):
        t.append(rf"\draw[cIris, line width=2.4pt] ({f2(-0.9 * m)},{f2(sg * 2.0 * m)}) -- ({f2(-0.9 * m)},{f2(sg * 3.4 * m)});")
    lentille(t, 0, 3.4 * m)
    t.append(rf"\draw[cRetine, line width=1.8pt] ({f2(xe * m)},{f2(-3.6 * m)}) -- ({f2(xe * m)},{f2(3.6 * m)});")
    for h in (1.5, 0.0, -1.5):
        rayon(t, (x0 * m, h * m), (0, h * m), "cVue", 1.0)
        rayon(t, (0, h * m), (xe * m, 0), "cVue", 1.0)
    etiq(t, -0.9 * m - 0.08, 3.4 * m + 0.55, "diaphragme : l’iris", ancre="south west", coul="cIris")
    etiq(t, -0.05, 3.4 * m + 0.1, "lentille : cornée et cristallin", ancre="south west", coul=NAVY)
    etiq(t, xe * m + 0.12, 2.6 * m, "écran : la rétine", ancre="west", coul="cRetine")
    etiq(t, xe * m + 0.12, -0.12, r"$F' = A'$", ancre="north west", coul=VERT)
    cote(t, (0, -4.4 * m), (xe * m, -4.4 * m), r"$17$ mm", ancre="north", dy=-0.06)
    return fin(t)


def ex3_lointain(objet, ab_txt, oa_txt, img_txt, haut=2.0, xo=-3.1, xr=2.1):
    """Questions 2 et 3 : le rayon issu du haut de l'objet passe par O sans être dévié (Thalès) ; sans échelle."""
    t = debut()
    axe(t, xo - 0.4, xr + 0.35)
    lentille(t, 0, 1.05)
    t.append(rf"\draw[cRetine, line width=1.6pt] ({f2(xr)},-1.6) -- ({f2(xr)},1.0);")
    yb2 = -haut * xr / -xo
    if objet == "eolienne":
        hub = haut - 0.55
        t.append(rf"\draw[otInk!80, line width=1.6pt] ({f2(xo)},0) -- ({f2(xo)},{f2(hub)});")
        for a in (90, 210, 330):
            p = (xo + 0.55 * math.cos(math.radians(a)), hub + 0.55 * math.sin(math.radians(a)))
            t.append(rf"\draw[otInk!80, line width=1.3pt] ({f2(xo)},{f2(hub)}) -- ({f2(p[0])},{f2(p[1])});")
        t.append(rf"\fill[otInk!80] ({f2(xo)},{f2(hub)}) circle (0.06);")
    else:                                   # coccinelle vue de dessus : corps de A (sur l'axe) à la tête, dont le haut est B
        t.append(rf"\draw[otInk!80, line width=0.7pt, fill=cCocci] ({f2(xo)},{f2(0.42 * haut)}) ellipse (0.3 and {f2(0.42 * haut)});")
        t.append(rf"\draw[otInk!80, line width=0.7pt] ({f2(xo)},0) -- ({f2(xo)},{f2(0.84 * haut)});")
        for dx_, dy_ in ((-0.15, 0.25), (0.15, 0.25), (-0.13, 0.55), (0.13, 0.55)):
            t.append(rf"\fill[otInk] ({f2(xo + dx_)},{f2(dy_ * haut)}) circle (0.05);")
        t.append(rf"\draw[otInk!80, line width=0.7pt, fill=otInk] ({f2(xo)},{f2(0.92 * haut)}) ellipse (0.15 and {f2(0.08 * haut)});")
    rayon(t, (xo, haut), (xr, yb2), "cVue", 1.1)
    t.append(rf"\draw[{VERT}, line width=1.6pt] ({f2(xr)},0) -- ({f2(xr)},{f2(yb2)});")
    etiq(t, xo, haut + 0.08, ab_txt, ancre="south", coul="otInk!85")
    cote(t, (xo, -0.55), (0, -0.55), oa_txt, ancre="north", dy=-0.06)
    cote(t, (0, 0.45), (xr, 0.45), r"$17$ mm", ancre="south")
    etiq(t, xr + 0.12, yb2 / 2, img_txt, ancre="west", coul=VERT)
    etiq(t, -0.08, -0.1, "$O$", ancre="north east")
    sans_echelle(t, xr + 0.35, -1.75, ancre="north east")
    return fin(t)


def ex3_accommodation():
    """Question 4 : zoom à l'échelle (0,28 cm de dessin par mm) ; le rayon issu de B, parallèle à l'axe,
    ressort par F' et arrive en B', sur la rétine, 0,68 mm sous l'axe. La lentille est prolongée pour la construction."""
    t = debut()
    m = 0.28
    x0, xe = -10.0, float(EX3_RETINE_MM)
    fl = float(EX3_F_ACCOM)                       # 15,67 mm (exact)
    yb2 = -float(EX3_IMG_COC_MM)
    h = float(EX3_COCCI_MM)
    axe(t, x0 * m, (xe + 0.8) * m)
    lentille(t, 0, 9.5 * m)
    t.append(rf"\draw[cRetine, line width=1.8pt] ({f2(xe * m)},{f2(-4.0 * m)}) -- ({f2(xe * m)},{f2(4.0 * m)});")
    rayon(t, (x0 * m, h * m), (0, h * m), "cVue", 1.1)
    rayon(t, (0, h * m), (xe * m, yb2 * m), "cVue", 1.1)
    marque(t, fl * m, "$F'$", coul=NAVY, ancre="north east", dx=-0.02, dy=-0.12)
    etiq(t, xe * m, 4.0 * m + 0.06, "rétine", ancre="south", coul="cRetine")
    etiq(t, 0.1, 9.5 * m + 0.1, "cristallin bombé", ancre="south west", coul=NAVY)
    etiq(t, x0 * m, h * m + 0.06, "parallèle à l’axe", ancre="south west", coul="cVue", police=PETIT)
    cote(t, (-0.35, 0), (-0.35, h * m), r"$8{,}0$ mm", ancre="east", dx=-0.06, dy=0.0, police=PETIT)
    cote(t, (0, -5.6 * m), (fl * m, -5.6 * m), r"$f' \approx 15{,}7$ mm", coul=VERT, ancre="south", dy=0.04)
    cote(t, (0, -7.4 * m), (xe * m, -7.4 * m), r"$17$ mm", ancre="north", dy=-0.06)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la Lune à la grande lunette de Meudon (schémas sans échelle)
# ---------------------------------------------------------------------------
def lune(t, x, y, r, faces=False):
    t.append(rf"\draw[otInk!60, line width=0.7pt, fill=cLune] ({f2(x)},{f2(y)}) circle ({f2(r)});")
    if faces:
        etiq(t, x, y + r + 0.06, "N", ancre="south", coul="otInk!85")
        etiq(t, x, y - r - 0.06, "S", ancre="north", coul="otInk!85")


def ex4_enonce():
    t = debut()
    lune(t, -3.0, 0, 0.5)
    etiq(t, -3.0, -0.6, "la Lune, très loin", ancre="north", coul="otInk!85")
    t.append(rf"\draw[otInk!70, line width=0.8pt, fill=cTube] (-0.8,-0.42) rectangle (4.3,0.42);")
    axe(t, -2.2, 4.6)
    lentille(t, -0.8, 0.78)
    etiq(t, -0.8, 0.88, "objectif", ancre="south", coul=NAVY)
    etiq(t, 1.75, 0.5, "tube de la lunette", ancre="south", coul="otInk!85")
    sans_echelle(t, 4.6, -0.95, ancre="north east")
    return fin(t)


def ex4_plaque():
    t = debut()
    xf = 4.6
    axe(t, -3.0, xf + 0.6)
    lentille(t, 0, 0.95)
    for h in (0.62, 0.0, -0.62):
        rayon(t, (-3.0, h), (0, h), "cNuit", 1.1)
        rayon(t, (0, h), (xf, 0), "cNuit", 1.1)
    t.append(rf"\draw[otInk, line width=2.2pt] ({f2(xf)},-0.55) -- ({f2(xf)},0.55);")
    etiq(t, xf, 0.62, "plaque", ancre="south", coul="otInk!85")
    etiq(t, xf + 0.12, -0.12, "$F'$", ancre="north west", coul=NAVY)
    cote(t, (0, -1.25), (xf, -1.25), r"$f' = 16{,}23$ m", coul=VERT, ancre="north", dy=-0.06)
    etiq(t, -3.0, 0.7, "lumière de la Lune", ancre="south west", coul="cNuit", police=PETIT)
    sans_echelle(t, xf + 0.6, -1.9, ancre="north east")
    return fin(t)


def ex4_image():
    t = debut()
    xa, r, xb = -3.0, 0.7, 2.1
    yb2 = -2 * r * xb / -xa
    axe(t, xa - 0.3, xb + 0.4)
    lune(t, xa, r, r)
    lentille(t, 0, 1.1)
    rayon(t, (xa, 2 * r), (xb, yb2), "cNuit", 1.1)
    t.append(rf"\draw[otInk, line width=2.2pt] ({f2(xb)},{f2(yb2 - 0.25)}) -- ({f2(xb)},0.25);")
    t.append(rf"\draw[{VERT}, line width=1.6pt] ({f2(xb)},0) -- ({f2(xb)},{f2(yb2)});")
    etiq(t, xa, 2 * r + 0.08, r"$AB = 3\,474$ km", ancre="south", coul="otInk!85")
    cote(t, (xa, -0.5), (0, -0.5), r"$384\,400$ km", ancre="north", dy=-0.06)
    cote(t, (0, 0.5), (xb, 0.5), r"$16{,}23$ m", ancre="south")
    etiq(t, xb + 0.14, yb2 / 2, r"$A'B' \approx 14{,}7$ cm", ancre="west", coul=VERT)
    etiq(t, 0.08, -0.1, "$O$", ancre="north west")
    sans_echelle(t, xb + 0.4, yb2 - 0.35, ancre="north east")
    return fin(t)


def ex4_meme_angle():
    t = debut()
    xo, x1, x2, pente = 0.0, 2.1, 6.6, -0.2
    axe(t, -2.2, x2 + 0.15)
    rayon(t, (-2.2, pente * -2.2), (xo, 0), "cNuit", 1.1)
    rayon(t, (xo, 0), (x1, pente * x1), "cNuit", 1.1)
    rayon(t, (x1, pente * x1), (x2, pente * x2), "cNuit", 1.1, fleche=False)
    for x in (x1, x2):
        t.append(rf"\draw[otInk, line width=1.8pt] ({f2(x)},{f2(pente * x - 0.25)}) -- ({f2(x)},0.25);")
        t.append(rf"\draw[{VERT}, line width=1.6pt] ({f2(x)},0) -- ({f2(x)},{f2(pente * x)});")
    etiq(t, x1, 0.32, r"œil : $17$ mm", ancre="south", coul="otInk!85")
    etiq(t, x1 + 0.12, -0.04, r"$0{,}15$ mm", ancre="north west", coul=VERT, police=PETIT)
    etiq(t, x2, 0.32, r"lunette : $16{,}23$ m", ancre="south east", coul="otInk!85")
    etiq(t, x2 - 0.12, pente * x2 / 2, r"$14{,}7$ cm", ancre="east", coul=VERT)
    etiq(t, -2.2, pente * -2.2 + 0.12, "du haut de la Lune", ancre="south west", coul="cNuit", police=PETIT)
    t.append(rf"\fill[otInk] ({f2(xo)},0) circle (0.05);")
    etiq(t, xo - 0.08, -0.1, "$O$", ancre="north east")
    legende(t, -2.2, -0.85, [(VERT, r"$\dfrac{16\,230}{17} \approx 955$ fois plus grande")], police=TXT)
    sans_echelle(t, x2 + 0.15, pente * x2 - 0.35, ancre="north east")
    return fin(t)


def ex4_renversee():
    t = debut()
    xa, r, xb = -3.4, 0.8, 2.7
    rb = r * xb / -xa
    axe(t, xa - r - 0.3, xb + 0.5)
    lune(t, xa, 0, r, faces=True)
    lentille(t, 0, 1.15)
    rayon(t, (xa, r), (xb, -rb), "cNuit", 1.1)
    rayon(t, (xa, -r), (xb, rb), "cSud", 1.1)
    t.append(rf"\draw[otInk, line width=2.2pt] ({f2(xb)},{f2(-rb - 0.3)}) -- ({f2(xb)},{f2(rb + 0.3)});")
    t.append(rf"\draw[{VERT}, line width=1.6pt] ({f2(xb)},{f2(-rb)}) -- ({f2(xb)},{f2(rb)});")
    etiq(t, xb + 0.14, rb, "S", ancre="west", coul="otInk!85")
    etiq(t, xb + 0.14, -rb, "N", ancre="west", coul="otInk!85")
    etiq(t, xb, rb + 0.36, "plaque", ancre="south", coul="otInk!85")
    etiq(t, 0.08, -0.1, "$O$", ancre="north west")
    sans_echelle(t, xb + 0.5, -rb - 0.45, ancre="north east")
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Lentille convergente};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"La lentille du phare", r"La flamme de l’escape game", r"L’œil qui accommode", r"Type bac : la Lune à la grande lunette"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    x0, y0 = 7.3, 3.95
    axe(t, x0 - 0.9, x0 + 1.4, y=y0)
    lentille(t, x0, 0.7, y=y0)
    for h in (0.45, -0.45):
        rayon(t, (x0 - 0.9, y0 + h), (x0, y0 + h), "cLampe", epais=1.1)
        rayon(t, (x0, y0 + h), (x0 + 1.2, y0), "cLampe", epais=1.1)
    return fin(t)


FIGURES = {
    "lampe-au-centre-du-phare": ex1_enonce(),
    "foyers-de-la-lentille-du-phare": ex1_foyers(),
    "faisceau-parallele-la-nuit": ex1_nuit(),
    "soleil-concentre-sur-la-lampe": ex1_jour(),
    "lentilles-du-premier-et-du-sixieme-ordre": ex1_ordres(),
    "flamme-devant-la-lentille": ex2_enonce(),
    "construction-de-l-image-de-la-flamme": ex2_construction(),
    "lecture-de-l-image-sur-le-quadrillage": ex2_lecture(),
    "flamme-renversee-sur-le-mur": ex2_mur(),
    "triangles-semblables-et-grandissement": ex2_triangles(),
    "coupe-de-l-oeil": ex3_coupe(),
    "modele-de-l-oeil-reduit": ex3_modele(),
    "image-de-l-eolienne-sur-la-retine": ex3_lointain("eolienne", r"$AB = 200$ m", r"$OA = 10$ km", r"$A'B' = 0{,}34$ mm"),
    "image-de-la-coccinelle-sur-la-retine": ex3_lointain("coccinelle", r"$AB = 8{,}0$ mm", r"$OA = 20$ cm", r"$A'B' = 0{,}68$ mm", haut=1.4),
    "foyer-de-l-oeil-qui-accommode": ex3_accommodation(),
    "grande-lunette-et-la-lune": ex4_enonce(),
    "plaque-au-foyer-de-l-objectif": ex4_plaque(),
    "image-de-la-lune-sur-la-plaque": ex4_image(),
    "meme-angle-pour-l-oeil-et-la-lunette": ex4_meme_angle(),
    "lune-renversee-sur-la-plaque": ex4_renversee(),
    "carte-exercices-lentilles": carte(),
}
