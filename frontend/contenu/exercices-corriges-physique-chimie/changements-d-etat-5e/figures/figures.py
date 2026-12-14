# -*- coding: utf-8 -*-
"""Figures de la page « Les changements d'état : exercices corrigés (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/changements-d-etat-5e --planche --jobs 3

Les données de la page sont écrites une seule fois, ci-dessous, et relues par
../verifier.py. Les courbes de température suivent la loi de refroidissement
de Newton (vitesse de refroidissement proportionnelle à l'écart avec l'air
ambiant) ; la durée de chaque palier est celle que donne la chaleur de
changement d'état du corps (bismuth : 54 J/g ; eau : 334 J/g), avec la même
vitesse de perte de chaleur qu'au début du palier.

Couleurs : une par état (solide, liquide, gaz), rouge quand le corps reçoit de
la chaleur, bleu nuit quand il en cède, ambre pour le palier, framboise pour
les durées, vert pour les masses, brun pour les volumes ; les courbes 1 et 2
de l'exercice 3 ont chacune leur couleur.

La page a 3 exercices : ex1_* (la patinoire), ex2_* (les cristaux de bismuth) et
ex3_* (synthèse : le distillateur solaire).
"""
import math
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
GRIS = "otMuted"
MASSE = "otGreenDark"

PREAMBULE_EXTRA = r"""
\definecolor{cSolide}{HTML}{5D8AC4}
\definecolor{cLiquide}{HTML}{17A2A2}
\definecolor{cGaz}{HTML}{A774D1}
\definecolor{cChaud}{HTML}{D2463C}
\definecolor{cFroid}{HTML}{2E3F8F}
\definecolor{cPalier}{HTML}{E8A33D}
\definecolor{cDuree}{HTML}{C2185B}
\definecolor{cVolume}{HTML}{8D5A2B}
\definecolor{cUn}{HTML}{E07A2E}
\definecolor{cDeux}{HTML}{1E88E5}
\tikzset{
  chaud/.style={cChaud,line width=1.3pt,-{Stealth[length=2.6mm,width=2.2mm]}},
  froid/.style={cFroid,line width=1.3pt,-{Stealth[length=2.6mm,width=2.2mm]}},
}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_EAU_L = 400                  # la surfaceuse étale 400 L d'eau, soit 400 kg
EX1_FACTEUR = F("1.09")          # 1 L d'eau liquide donne environ 1,09 L de glace (glace : 0,917 kg/L)
EX1_GLACE_L = EX1_EAU_L * EX1_FACTEUR            # 436 L

EX2_MASSE_G = 150                # bismuth pur fondu dans le creuset
EX2_T0, EX2_TF, EX2_TA = 350, 271, 20            # départ, solidification du bismuth pur, air de la pièce (°C)
EX2_DEBUT, EX2_FIN, EX2_TMAX = 4, 26, 32         # palier de 4 à 26 min ; enregistrement jusqu'à 32 min
EX2_LECTURE = 270                # lecture sur la courbe : environ 270 °C
EX2_INSTANTS = (2, 14, 30)       # instants de la question 3, en min
EX2_C_LIQ, EX2_C_SOL, EX2_L = 0.146, 0.122, 54.1  # capacités thermiques (J/g/K) du bismuth liquide et solide, chaleur de fusion (J/g)
EX2_K = math.log((EX2_T0 - EX2_TA) / (EX2_TF - EX2_TA)) / EX2_DEBUT     # constante de refroidissement du liquide (par min)
EX2_K_SOL = EX2_K * EX2_C_LIQ / EX2_C_SOL                                # le solide se refroidit un peu plus vite


def ex2_theta(t):
    """Température du bismuth (°C) à l'instant t (min)."""
    if t <= EX2_DEBUT:
        return EX2_TA + (EX2_T0 - EX2_TA) * math.exp(-EX2_K * t)
    if t <= EX2_FIN:
        return float(EX2_TF)
    return EX2_TA + (EX2_TF - EX2_TA) * math.exp(-EX2_K_SOL * (t - EX2_FIN))


EX2_POINTS = [(i / 4, round(ex2_theta(i / 4), 2)) for i in range(4 * EX2_TMAX + 1)]
EX2_LECTURES = {t: 10 * round(ex2_theta(t) / 10) for t in EX2_INSTANTS}   # lectures à 10 °C près : 310, 270 (palier), 200

EX3_MER_KG = F("12.0")           # eau de mer versée le matin
EX3_DOUCE_KG = F("3.5")          # eau douce recueillie le soir
EX3_SEL_G_PAR_KG = 35            # sel dissous dans 1 kg d'eau de mer
EX3_RESTE_KG = EX3_MER_KG - EX3_DOUCE_KG          # 8,5 kg
EX3_SEL_G = EX3_MER_KG * EX3_SEL_G_PAR_KG         # 420 g
EX3_SEL_SOIR = EX3_SEL_G / EX3_RESTE_KG           # ≈ 49 g par kg
EX3_TA = -18                     # mélange réfrigérant (glace pilée et gros sel)
EX3_T0 = {1: 16, 2: 24}          # température de départ des tubes : eau de mer du matin (courbe 1), eau du bidon (courbe 2)
EX3_GEL_MER = F("-1.9")          # l'eau de mer (35 g/kg) commence à geler vers −1,9 °C
EX3_DEBUT, EX3_FIN, EX3_TMAX = 3, 19, 30          # palier de l'eau pure de 3 à 19 min ; enregistrement jusqu'à 30 min
EX3_K = math.log((EX3_T0[2] - EX3_TA) / (0 - EX3_TA)) / EX3_DEBUT
EX3_C_EAU, EX3_C_GLACE, EX3_L_EAU = 4.18, 2.09, 334.0


def ex3_douce(t):
    """Eau du bidon (eau pure) : refroidissement, palier à 0 °C, puis glace."""
    if t <= EX3_DEBUT:
        return EX3_TA + (EX3_T0[2] - EX3_TA) * math.exp(-EX3_K * t)
    if t <= EX3_FIN:
        return 0.0
    return EX3_TA + (0 - EX3_TA) * math.exp(-EX3_K * EX3_C_EAU / EX3_C_GLACE * (t - EX3_FIN))


EX3_DEBUT_MER = math.log((EX3_T0[1] - EX3_TA) / (float(EX3_GEL_MER) - EX3_TA)) / EX3_K   # ≈ 2,6 min
EX3_FIN_MER_T = -8.0             # vers 19 min, l'eau de mer est presque toute prise en glace, à −8 °C environ


def ex3_mer(t):
    """Eau de mer (même tube) : refroidissement, puis solidification sans palier (la température continue de baisser)."""
    if t <= EX3_DEBUT_MER:
        return EX3_TA + (EX3_T0[1] - EX3_TA) * math.exp(-EX3_K * t)
    if t <= EX3_FIN:
        return float(EX3_GEL_MER) + (EX3_FIN_MER_T - float(EX3_GEL_MER)) * (t - EX3_DEBUT_MER) / (EX3_FIN - EX3_DEBUT_MER)
    return EX3_TA + (EX3_FIN_MER_T - EX3_TA) * math.exp(-0.6 * (t - EX3_FIN))


EX3_COURBE_MER = 1               # dans l'énoncé, la courbe 1 est celle de l'eau de mer, la courbe 2 celle de l'eau du bidon
EX3_POINTS = {1: sorted([(i / 4, round(ex3_mer(i / 4), 3)) for i in range(4 * EX3_TMAX + 1)]
                        + [(round(EX3_DEBUT_MER, 3), float(EX3_GEL_MER))]),        # le début du gel est un sommet de la courbe
              2: [(i / 4, round(ex3_douce(i / 4), 3)) for i in range(4 * EX3_TMAX + 1)]}

ETATS = {"solide": "cSolide", "liquide": "cLiquide", "gaz": "cGaz"}
CHANGEMENTS = {("solide", "liquide"): "fusion", ("liquide", "solide"): "solidification", ("liquide", "gaz"): "vaporisation",
               ("gaz", "liquide"): "liquéfaction", ("solide", "gaz"): "sublimation", ("gaz", "solide"): "condensation"}
RECOIT = {"fusion", "vaporisation", "sublimation"}           # le corps reçoit de la chaleur ; il en cède pour les trois autres
EX1_PHENOMENES = {"A": ("liquide", "solide"), "B": ("solide", "liquide"), "C": ("gaz", "liquide"), "D": ("liquide", "gaz")}

# Échelles des dessins (relues par verifier.py)
EX1_BARRE_CM = F(12, 1000)       # barres : 1,2 cm pour 100 kg ou 100 L
EX2_KX, EX2_KY = F(1, 5), F(1, 40)       # courbe du bismuth : 0,2 cm par minute, 0,025 cm par degré
EX2_X0, EX2_Y0, EX2_YMIN, EX2_YMAX = F(13, 10), F(7, 10), 160, 360      # origine : (0 min, 160 °C) ; axe coupé sous 160 °C
EX3_KX, EX3_KY = F(22, 100), F(1, 10)    # courbes de l'exercice 3 : 0,22 cm par minute, 0,1 cm par degré
EX3_X0, EX3_Y0, EX3_YMIN, EX3_YMAX = F(13, 10), F(6, 10), -20, 24      # origine : (0 min, −20 °C)
EX3_BARRE_CM = F(1, 2)           # barres des masses : 0,5 cm par kilogramme
EX3_GRAINS = 21                  # grains de sel dessinés, les mêmes matin et soir


def halton(i, base):
    f, r = 1.0, 0.0
    while i:
        f /= base
        r += f * (i % base)
        i //= base
    return r


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    s = f"{float(x):.{d}f}".replace(".", "{,}")
    return s


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FONDS = [0]


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, fond=False, nom=None):
    """fond=True : l'étiquette est posée sur une pastille blanche (un rectangle tracé à sa taille avant elle), qui
    cache seulement le quadrillage ; elle est placée à l'écart des courbes et des repères."""
    if fond:
        FONDS[0] += 1
        n = f"fond{FONDS[0]}"
        t.append(rf"\node[anchor={ancre}, font={police}, inner sep=2.2pt, opacity=0] ({n}) at ({f2(x)},{f2(y)}) {{{texte}}};")
        t.append(rf"\fill[white] ({n}.south west) rectangle ({n}.north east);")
    n = f" ({nom})" if nom else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt]{n} at ({f2(x)},{f2(y)}) {{{texte}}};")


def boite_etat(t, x, y, etat, larg=1.7, haut=0.6):
    c = ETATS[etat]
    t.append(rf"\draw[{c}, line width=1pt, fill={c}!18, rounded corners=3pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
    etiq(t, x, y, etat, coul=c + "!70!black", police=AFF)


def pastille(t, x, y, lettre):
    t.append(rf"\draw[otNavy, line width=0.8pt, fill=white] ({f2(x)},{f2(y)}) circle (0.2);")
    etiq(t, x, y, lettre, coul="otNavy", police=AFF)


def pastille_a(t, ref, cote, lettre):
    """Pastille posée juste à droite (cote « east ») ou juste à gauche (« west ») de l'étiquette nommée ref."""
    d = "2.8mm" if cote == "east" else "-2.8mm"
    t.append(rf"\draw[otNavy, line width=0.8pt, fill=white] ([xshift={d}]{ref}.{cote}) circle (0.2);")
    t.append(rf"\node[anchor=center, text=otNavy, font={AFF}, inner sep=1.3pt] at ([xshift={d}]{ref}.{cote}) {{{lettre}}};")


# ---------------------------------------------------------------------------
# Exercice 1 : la patinoire
# ---------------------------------------------------------------------------
def plan_patinoire(t):
    # piste de glace, avec la bande d'eau fraîchement étalée derrière la surfaceuse
    t.append(r"\draw[cSolide, line width=1pt, fill=cSolide!14, rounded corners=14pt] (0.3,0.3) rectangle (5.0,2.6);")
    t.append(r"\fill[cLiquide!30] (0.85,1.25) rectangle (2.55,1.75);")
    t.append(r"\draw[otInk!70, line width=0.8pt, fill=otInk!12, rounded corners=2pt] (2.55,1.15) rectangle (3.45,1.85);")
    t.append(r"\draw[otInk!70, line width=0.8pt, fill=white] (3.45,1.3) rectangle (3.7,1.7);")
    etiq(t, 3.0, 1.0, r"surfaceuse", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 4.75, 2.45, r"piste", ancre="north east", coul=GRIS, police=PETIT)
    pastille(t, 1.7, 2.1, "A")
    # vitre et tribune chauffée
    t.append(r"\draw[cSolide!60, line width=2.2pt] (0.3,2.95) -- (5.0,2.95);")
    for x in (0.8, 1.45, 2.1, 2.75, 3.4, 4.05):
        t.append(rf"\fill[cLiquide] ({f2(x)},3.05) circle (0.045);")
    t.append(r"\draw[otInk!50, line width=0.8pt, fill=otInk!5] (0.3,3.25) rectangle (4.4,4.05);")
    etiq(t, 2.35, 3.65, r"tribune chauffée", coul=GRIS, police=PETIT)
    etiq(t, 5.1, 2.95, r"vitre", ancre="west", coul=GRIS, police=PETIT)
    pastille(t, 4.75, 3.25, "C")
    # dehors, au soleil : copeaux de glace déversés
    t.append(r"\draw[otInk!35, line width=0.6pt, dash pattern=on 2pt off 2pt] (6.05,2.15) rectangle (8.75,4.05);")
    etiq(t, 6.15, 3.95, r"dehors", ancre="north west", coul=GRIS, police=PETIT)
    t.append(r"\fill[otOrange] (8.05,3.55) circle (0.22);")
    for a in range(0, 360, 45):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        t.append(rf"\draw[otOrange, line width=0.8pt] ({f2(8.05 + 0.3 * ca)},{f2(3.55 + 0.3 * sa)}) -- ({f2(8.05 + 0.42 * ca)},{f2(3.55 + 0.42 * sa)});")
    t.append(r"\draw[cSolide, line width=0.8pt, fill=cSolide!12] (6.4,2.45) -- (6.85,3.05) -- (7.3,2.45) -- cycle;")
    t.append(r"\fill[cLiquide!45] (7.75,2.5) ellipse (0.38 and 0.09);")
    pastille(t, 7.15, 3.38, "B")
    # vestiaires : un patin aux lames mouillées, posé près du radiateur
    t.append(r"\draw[otInk!35, line width=0.6pt, dash pattern=on 2pt off 2pt] (6.05,0.3) rectangle (8.75,1.85);")
    etiq(t, 8.65, 1.75, r"vestiaires", ancre="north east", coul=GRIS, police=PETIT)
    t.append(r"\draw[otInk!70, line width=0.8pt, fill=otInk!10] (6.45,0.75) -- (6.45,1.25) -- (6.85,1.25) -- (6.85,0.98) -- (7.3,0.88) -- (7.3,0.75) -- cycle;")
    t.append(r"\draw[otInk!70, line width=0.8pt] (6.6,0.75) -- (6.6,0.62) (7.15,0.75) -- (7.15,0.62);")
    t.append(r"\draw[otInk, line width=1.4pt, line cap=round] (6.35,0.6) -- (7.4,0.6);")
    for x in (6.7, 6.95, 7.2):
        t.append(rf"\fill[cLiquide] ({f2(x)},0.48) circle (0.045);")
    t.append(r"\draw[otOrange!80!black, line width=0.8pt, fill=otOrange!15] (7.9,0.45) rectangle (8.6,1.2);")
    for x in (8.04, 8.18, 8.32, 8.46):
        t.append(rf"\draw[otOrange!80!black, line width=0.7pt] ({f2(x)},0.53) -- ({f2(x)},1.12);")
    pastille(t, 6.65, 1.5, "D")


def ex1_enonce():
    t = debut()
    plan_patinoire(t)
    return fin(t)


def ex1_q1():
    t = debut()
    for j, (lettre, (dep, arr)) in enumerate(sorted(EX1_PHENOMENES.items())):
        y = 3.3 - 0.95 * j
        pastille(t, 0.45, y, lettre)
        boite_etat(t, 1.7, y, dep, larg=1.5)
        t.append(rf"\draw[otInk, line width=1pt, -{{Stealth[length=2.2mm]}}] (2.6,{f2(y)}) -- (3.3,{f2(y)});")
        boite_etat(t, 4.2, y, arr, larg=1.5)
    etiq(t, 1.7, 3.85, r"départ", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, 4.2, 3.85, r"arrivée", ancre="south", coul=GRIS, police=PETIT)
    for j, texte in enumerate((r"eau étalée, puis glace", r"copeaux, puis eau", r"vapeur de l’air, puis gouttes", r"eau des lames, puis vapeur")):
        etiq(t, 5.1, 3.3 - 0.95 * j, texte, ancre="west", coul=GRIS, police=PETIT)
    return fin(t)


# triangle des changements d'état : centre des boîtes, et extrémités de chaque flèche
POS = {"solide": (1.3, 0.7), "liquide": (6.8, 0.7), "gaz": (4.2, 3.9)}
FLECHES = {"fusion": ((2.2, 0.85), (5.9, 0.85)), "solidification": ((5.9, 0.55), (2.2, 0.55)),
           "sublimation": ((1.0, 1.0), (3.3, 4.05)), "condensation": ((3.3, 3.7), (1.4, 1.0)),
           "vaporisation": ((6.9, 1.0), (5.1, 4.05)), "liquéfaction": ((5.1, 3.7), (6.7, 1.0))}
PASTILLES = {"fusion": "east", "solidification": "east", "liquéfaction": "west", "vaporisation": "east"}
NOMS_FLECHES = {"fusion": (4.05, 1.0, "south"), "solidification": (4.05, 0.4, "north"), "sublimation": (2.0, 2.6, "east"),
                "condensation": (2.25, 2.0, "west"), "vaporisation": (6.1, 2.6, "west"), "liquéfaction": (5.5, 2.7, "east")}


def triangle(t, mode):
    """mode « noms » : les quatre changements des phénomènes en bleu marine ; mode « chaleur » : rouge si l'eau reçoit de la chaleur, bleu nuit si elle en cède."""
    lettres = {CHANGEMENTS[v]: k for k, v in EX1_PHENOMENES.items()}
    for nom, (a, b) in FLECHES.items():
        if mode == "chaleur":
            style, coul = ("chaud", "cChaud") if nom in RECOIT else ("froid", "cFroid")
        else:
            style, coul = ("otNavy, line width=1.3pt, -{Stealth[length=2.6mm,width=2.2mm]}", "otNavy") if nom in lettres else \
                ("otMuted, line width=0.8pt, -{Stealth[length=2.2mm]}", GRIS)
        t.append(rf"\draw[{style}] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
        x, y, anc = NOMS_FLECHES[nom]
        ref = "n" + nom.replace("é", "e")
        etiq(t, x, y, nom, ancre=anc, coul=coul, police=TXT, nom=ref)
        if nom in lettres:
            pastille_a(t, ref, PASTILLES[nom], lettres[nom])
    for etat, (x, y) in POS.items():
        boite_etat(t, x, y, etat)


def ex1_q2():
    t = debut()
    triangle(t, "noms")
    return fin(t)


def ex1_q3():
    t = debut()
    triangle(t, "chaleur")
    for y, style, coul, texte in ((-0.3, "chaud", "cChaud", r"le corps reçoit de la chaleur"), (-0.75, "froid", "cFroid", r"le corps cède de la chaleur")):
        t.append(rf"\draw[{style}] (0.4,{f2(y)}) -- (1.2,{f2(y)});")
        etiq(t, 1.35, y, texte, ancre="west", coul=coul, police=TXT)
    return fin(t)


def ex1_q4():
    t = debut()
    x0, k = 1.5, float(EX1_BARRE_CM)
    lignes = [(3.3, r"eau", EX1_EAU_L, MASSE, rf"${EX1_EAU_L}$ kg"), (2.6, r"glace", EX1_EAU_L, MASSE, rf"${EX1_EAU_L}$ kg"),
              (1.2, r"eau", EX1_EAU_L, "cVolume", rf"${EX1_EAU_L}$ L"), (0.5, r"glace", EX1_GLACE_L, "cVolume", rf"${int(EX1_GLACE_L)}$ L")]
    for y, nom, v, coul, texte in lignes:
        t.append(rf"\draw[{coul}, line width=0.8pt, fill={coul}!45] ({f2(x0)},{f2(y - 0.2)}) rectangle ({f2(x0 + k * float(v))},{f2(y + 0.2)});")
        etiq(t, x0 - 0.12, y, nom, ancre="east", police=TXT)
        etiq(t, x0 + k * float(v) + 0.1, y, texte, ancre="west", coul=coul, police=TXT)
    etiq(t, x0, 3.75, r"masse : elle se conserve", ancre="south west", coul=MASSE, police=AFF)
    etiq(t, x0, 1.65, r"volume : il augmente", ancre="south west", coul="cVolume", police=AFF)
    etiq(t, x0, -0.1, r"échelle : $1{,}2$ cm pour $100$ kg ou $100$ L", ancre="north west", coul=GRIS, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les cristaux de bismuth
# ---------------------------------------------------------------------------
def gx2(m):
    return float(EX2_X0 + EX2_KX * F(m).limit_denominator(1000))


def gy2(c):
    return float(EX2_Y0 + EX2_KY * (F(c).limit_denominator(1000) - EX2_YMIN))


def axes2(t):
    for m in range(0, EX2_TMAX + 1, 2):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx2(m))},{f2(gy2(EX2_YMIN))}) -- ({f2(gx2(m))},{f2(gy2(EX2_YMAX))});")
    for c in range(EX2_YMIN, EX2_YMAX + 1, 10):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx2(0))},{f2(gy2(c))}) -- ({f2(gx2(EX2_TMAX))},{f2(gy2(c))});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx2(0))},{f2(gy2(EX2_YMIN))}) -- ({f2(gx2(EX2_TMAX) + 0.45)},{f2(gy2(EX2_YMIN))});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx2(0))},{f2(gy2(EX2_YMIN))}) -- ({f2(gx2(0))},{f2(gy2(EX2_YMAX) + 0.4)});")
    # axe des températures coupé : il commence à 160 °C
    y_ = gy2(EX2_YMIN) + 0.13
    t.append(rf"\fill[white] ({f2(gx2(0) - 0.12)},{f2(y_ - 0.05)}) rectangle ({f2(gx2(0) + 0.12)},{f2(y_ + 0.05)});")
    t.append(rf"\draw[otInk, line width=0.7pt] ({f2(gx2(0) - 0.12)},{f2(y_ - 0.09)}) -- ({f2(gx2(0) + 0.12)},{f2(y_ - 0.01)}) "
             rf"({f2(gx2(0) - 0.12)},{f2(y_ + 0.01)}) -- ({f2(gx2(0) + 0.12)},{f2(y_ + 0.09)});")
    for m in range(0, EX2_TMAX + 1, 4):
        etiq(t, gx2(m), gy2(EX2_YMIN) - 0.06, f"${m}$", ancre="north", coul=GRIS, police=PETIT)
    for c in range(EX2_YMIN, EX2_YMAX + 1, 40):
        etiq(t, gx2(0) - 0.12, gy2(c), f"${c}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, gx2(EX2_TMAX) + 0.5, gy2(EX2_YMIN), r"$t$ (min)", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, gx2(0) + 0.1, gy2(EX2_YMAX) + 0.4, r"température (°C)", ancre="north west", coul=GRIS, police=PETIT)
    pts = " ".join(f"({f2(gx2(m))},{f2(gy2(c))})" for m, c in EX2_POINTS)
    t.append(rf"\draw[otInk, line width=1.5pt, line join=round] plot coordinates {{{pts}}};")


def ex2_enonce():
    t = debut()
    axes2(t)
    return fin(t)


def ex2_corrige(qn):
    t = debut()
    milieu = (EX2_DEBUT + EX2_FIN) / 2
    if qn in (1, 4):
        t.append(rf"\draw[cPalier, line width=6pt, opacity=0.45, line cap=round] ({f2(gx2(EX2_DEBUT))},{f2(gy2(EX2_TF))}) -- ({f2(gx2(EX2_FIN))},{f2(gy2(EX2_TF))});")
    axes2(t)
    if qn == 1:
        t.append(rf"\draw[cPalier, line width=1pt, dash pattern=on 3pt off 2pt] ({f2(gx2(EX2_DEBUT))},{f2(gy2(EX2_TF))}) -- ({f2(gx2(0))},{f2(gy2(EX2_TF))});")
        etiq(t, gx2(milieu), gy2(EX2_TF) + 0.2, rf"palier : environ ${EX2_LECTURE}$ °C", ancre="south", coul="cPalier!80!black", police=TXT, fond=True)
        etiq(t, gx2(milieu), gy2(EX2_TF) - 0.2, r"solidification", ancre="north", coul="cPalier!80!black", police=TXT, fond=True)
        etiq(t, gx2(3.0), gy2(330), r"liquide", ancre="west", coul="cLiquide", police=TXT, fond=True)
        etiq(t, gx2(25.5), gy2(205), r"solide", ancre="east", coul="cSolide", police=TXT, fond=True)
    elif qn == 2:
        for m in (EX2_DEBUT, EX2_FIN):
            t.append(rf"\draw[cDuree, line width=1pt, dash pattern=on 3pt off 2pt] ({f2(gx2(m))},{f2(gy2(EX2_TF))}) -- ({f2(gx2(m))},{f2(gy2(EX2_YMIN))});")
        y_ = gy2(EX2_YMIN) - 0.62
        t.append(rf"\draw[cDuree, line width=1pt, {{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({f2(gx2(EX2_DEBUT))},{f2(y_)}) -- ({f2(gx2(EX2_FIN))},{f2(y_)});")
        etiq(t, gx2(milieu), y_ - 0.08, rf"${EX2_FIN} - {EX2_DEBUT} = {EX2_FIN - EX2_DEBUT}$ min", ancre="north", coul="cDuree", police=TXT)
        etiq(t, gx2(milieu), gy2(EX2_TF) + 0.2, r"la solidification dure", ancre="south", coul="cDuree", police=TXT, fond=True)
    elif qn == 3:
        for m, etat, texte in zip(EX2_INSTANTS, ("liquide", "palier", "solide"), (r"liquide", r"liquide et solide", r"solide")):
            x_, y_ = gx2(m), gy2(ex2_theta(m))
            coul = {"liquide": "cLiquide", "solide": "cSolide", "palier": "cPalier!80!black"}[etat]
            t.append(rf"\fill[{coul}] ({f2(x_)},{f2(y_)}) circle (0.09);")
            t.append(rf"\draw[{coul}, line width=0.8pt, dash pattern=on 2pt off 2pt] ({f2(x_)},{f2(y_)}) -- ({f2(x_)},{f2(gy2(EX2_YMIN))});")
            y_l = gy2(EX2_YMIN) - 0.55 - 0.45 * EX2_INSTANTS.index(m)
            t.append(rf"\fill[{coul}] ({f2(gx2(0) + 0.1)},{f2(y_l - 0.2)}) circle (0.07);")
            etiq(t, gx2(0) + 0.25, y_l, rf"à ${m}$ min : " + texte, ancre="north west", coul=coul, police=TXT)
    else:
        etiq(t, gx2(milieu), gy2(EX2_TF) + 0.2, r"palier : corps pur", ancre="south", coul="cPalier!80!black", police=TXT, fond=True)
        y_ = gy2(EX2_YMIN) - 0.5
        etiq(t, gx2(0), y_, rf"avant : ${EX2_MASSE_G}$ g de bismuth liquide", ancre="north west", coul=MASSE, police=TXT)
        etiq(t, gx2(0), y_ - 0.48, rf"après : ${EX2_MASSE_G}$ g de bismuth solide", ancre="north west", coul=MASSE, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : synthèse, le distillateur solaire
# ---------------------------------------------------------------------------
BAC = (1.0, 0.35, 5.5, 1.0)               # bac noir posé au sol : x1, y1, x2, y2
EAU_Y = 0.85                              # surface de l'eau de mer
VITRE = ((0.75, 2.75), (6.25, 1.6))       # vitre inclinée, du haut (paroi de gauche) au bas (paroi de droite)
GOUTTIERE = (5.75, 1.1, 6.25, 1.4)        # gouttière sous le bas de la vitre : x1, y1, x2, y2
SOLEIL = (8.2, 3.9)


def vitre_y(x):
    (x1, y1), (x2, y2) = VITRE
    return y1 + (y2 - y1) * (x - x1) / (x2 - x1)


def distillateur(t, gouttes=True):
    x1, y1, x2, y2 = BAC
    e = 0.1
    t.append(r"\draw[otInk!60, line width=0.8pt] (0.2,0.35) -- (8.6,0.35);")
    # parois du distillateur, posées au sol
    t.append(rf"\draw[otInk!70, line width=1pt] ({f2(VITRE[0][0])},0.35) -- ({f2(VITRE[0][0])},{f2(VITRE[0][1])});")
    t.append(rf"\draw[otInk!70, line width=1pt] ({f2(VITRE[1][0])},0.35) -- ({f2(VITRE[1][0])},{f2(VITRE[1][1])});")
    # bac noir et eau de mer
    t.append(rf"\fill[cLiquide!55] ({f2(x1 + e)},{f2(y1 + e)}) rectangle ({f2(x2 - e)},{f2(EAU_Y)});")
    t.append(rf"\fill[otInk!85] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y1)}) -- ({f2(x2)},{f2(y2)}) -- ({f2(x2 - e)},{f2(y2)}) -- "
             rf"({f2(x2 - e)},{f2(y1 + e)}) -- ({f2(x1 + e)},{f2(y1 + e)}) -- ({f2(x1 + e)},{f2(y2)}) -- ({f2(x1)},{f2(y2)}) -- cycle;")
    # vitre
    t.append(rf"\draw[cSolide!55, line width=2.4pt] ({f2(VITRE[0][0])},{f2(VITRE[0][1])}) -- ({f2(VITRE[1][0])},{f2(VITRE[1][1])});")
    if gouttes:
        for x in (1.5, 2.3, 3.1, 3.9, 4.7):
            t.append(rf"\fill[cLiquide] ({f2(x)},{f2(vitre_y(x) - 0.09)}) circle (0.05);")
    # gouttière contre la paroi de droite, tuyau à travers la paroi jusqu'au bidon
    g1, h1, g2, h2 = GOUTTIERE
    t.append(rf"\draw[otInk!70, line width=1pt] ({f2(g1)},{f2(h2)}) -- ({f2(g1)},{f2(h1)}) -- ({f2(g2)},{f2(h1)});")
    t.append(rf"\fill[cLiquide!55] ({f2(g1 + 0.05)},{f2(h1 + 0.04)}) rectangle ({f2(g2 - 0.03)},{f2(h1 + 0.12)});")
    t.append(rf"\draw[otInk!70, line width=1pt] ({f2(g2)},{f2(h1 + 0.06)}) -- (7.2,{f2(h1 + 0.06)}) -- (7.2,1.1);")
    t.append(r"\draw[otInk, line width=1pt, fill=white, rounded corners=2pt] (6.8,0.35) rectangle (7.8,1.1);")
    t.append(r"\fill[cLiquide!55] (6.88,0.43) rectangle (7.72,0.68);")
    # Soleil
    xs, ys = SOLEIL
    t.append(rf"\fill[otOrange] ({f2(xs)},{f2(ys)}) circle (0.25);")
    for a in range(0, 360, 45):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        t.append(rf"\draw[otOrange, line width=0.8pt] ({f2(xs + 0.33 * ca)},{f2(ys + 0.33 * sa)}) -- ({f2(xs + 0.46 * ca)},{f2(ys + 0.46 * sa)});")


def ex3_enonce():
    t = debut()
    distillateur(t)
    t.append(r"\draw[otMuted, line width=0.6pt] (3.2,0.78) -- (3.2,1.3);")
    etiq(t, 3.2, 1.3, r"eau de mer", ancre="south", coul=GRIS, police=PETIT)
    etiq(t, 3.2, 0.3, r"bac noir", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, 2.2, vitre_y(2.2) + 0.15, r"vitre", ancre="south west", coul=GRIS, police=PETIT)
    t.append(r"\draw[otMuted, line width=0.6pt] (6.1,1.3) -- (6.45,1.5);")
    etiq(t, 6.45, 1.5, r"gouttière", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, 7.3, 0.3, r"bidon", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, SOLEIL[0], SOLEIL[1] - 0.5, r"Soleil", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def gx3(m):
    return float(EX3_X0 + EX3_KX * F(m).limit_denominator(1000))


def gy3(c):
    return float(EX3_Y0 + EX3_KY * (F(c).limit_denominator(1000) - EX3_YMIN))


def axes3(t):
    for m in range(0, EX3_TMAX + 1):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx3(m))},{f2(gy3(EX3_YMIN))}) -- ({f2(gx3(m))},{f2(gy3(EX3_YMAX))});")
    for c in range(EX3_YMIN, EX3_YMAX + 1, 2):
        t.append(rf"\draw[otInk!{25 if c == 0 else 12}, line width=0.4pt] ({f2(gx3(0))},{f2(gy3(c))}) -- ({f2(gx3(EX3_TMAX))},{f2(gy3(c))});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx3(0))},{f2(gy3(EX3_YMIN))}) -- ({f2(gx3(EX3_TMAX) + 0.45)},{f2(gy3(EX3_YMIN))});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(gx3(0))},{f2(gy3(EX3_YMIN))}) -- ({f2(gx3(0))},{f2(gy3(EX3_YMAX) + 0.4)});")
    for m in range(0, EX3_TMAX + 1, 5):
        etiq(t, gx3(m), gy3(EX3_YMIN) - 0.06, f"${m}$", ancre="north", coul=GRIS, police=PETIT)
    for c in range(EX3_YMIN, EX3_YMAX + 1, 4):
        etiq(t, gx3(0) - 0.12, gy3(c), f"${c}$" if c >= 0 else f"$-{-c}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, gx3(EX3_TMAX) + 0.5, gy3(EX3_YMIN), r"$t$ (min)", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, gx3(0) + 0.1, gy3(EX3_YMAX) + 0.4, r"température (°C)", ancre="north west", coul=GRIS, police=PETIT)
    for n, coul in ((1, "cUn"), (2, "cDeux")):
        pts = " ".join(f"({f2(gx3(m))},{f2(gy3(c))})" for m, c in EX3_POINTS[n])
        t.append(rf"\draw[{coul}, line width=1.5pt, line join=round] plot coordinates {{{pts}}};")
    etiq(t, gx3(12), gy3(-10.5), r"courbe 1", coul="cUn", police=TXT, fond=True)
    etiq(t, gx3(11), gy3(4.5), r"courbe 2", coul="cDeux", police=TXT, fond=True)


def ex3_documents():
    t = debut()
    axes3(t)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    if qn == 1:
        distillateur(t)
        for x in (3.8, 4.5, 5.2):
            t.append(rf"\draw[chaud] ({f2(x)},{f2(EAU_Y + 0.08)}) -- ({f2(x)},{f2(EAU_Y + 0.6)});")
        etiq(t, 1.15, EAU_Y + 0.35, r"vaporisation", ancre="south west", coul="cChaud", police=TXT)
        t.append(rf"\draw[froid] (2.6,{f2(vitre_y(2.6) + 0.05)}) -- (2.95,{f2(vitre_y(2.6) + 0.6)});")
        etiq(t, 0.85, vitre_y(0.85) + 0.75, r"liquéfaction sur la vitre", ancre="south west", coul="cFroid", police=TXT)
        etiq(t, 3.1, vitre_y(2.6) + 0.62, r"chaleur cédée à l’air", ancre="west", coul="cFroid", police=PETIT)
        etiq(t, 3.5, 0.3, r"chaleur reçue du Soleil", ancre="north", coul="cChaud", police=PETIT)
    elif qn == 2:
        k, x0 = float(EX3_BARRE_CM), 1.6
        t.append(rf"\draw[{MASSE}, line width=0.8pt, fill={MASSE}!45] ({f2(x0)},2.1) rectangle ({f2(x0 + k * float(EX3_MER_KG))},2.6);")
        t.append(rf"\draw[{MASSE}, line width=0.8pt, fill={MASSE}!20] ({f2(x0)},0.9) rectangle ({f2(x0 + k * float(EX3_DOUCE_KG))},1.4);")
        t.append(rf"\draw[{MASSE}, line width=0.8pt, fill={MASSE}!45] ({f2(x0 + k * float(EX3_DOUCE_KG))},0.9) rectangle ({f2(x0 + k * float(EX3_MER_KG))},1.4);")
        etiq(t, x0 - 0.12, 2.35, r"matin", ancre="east", police=TXT)
        etiq(t, x0 - 0.12, 1.15, r"soir", ancre="east", police=TXT)
        etiq(t, x0 + k * float(EX3_MER_KG) / 2, 2.7, rf"eau de mer : ${dec(EX3_MER_KG, 1)}$ kg", ancre="south", coul=MASSE, police=TXT)
        etiq(t, x0 + k * float(EX3_DOUCE_KG) / 2, 0.8, rf"bidon : ${dec(EX3_DOUCE_KG, 1)}$ kg", ancre="north", coul=MASSE, police=TXT)
        etiq(t, x0 + k * float(EX3_DOUCE_KG + EX3_MER_KG) / 2, 0.8, rf"bac : ${dec(EX3_RESTE_KG, 1)}$ kg", ancre="north", coul=MASSE, police=TXT)
        etiq(t, x0, 0.1, r"échelle : $0{,}5$ cm pour $1$ kg", ancre="north west", coul=GRIS, police=PETIT)
    elif qn == 3:
        for x0, masse, texte in ((0.6, EX3_MER_KG, rf"matin : ${dec(EX3_MER_KG, 1)}$ kg d’eau de mer"),
                                 (4.9, EX3_RESTE_KG, rf"soir : ${dec(EX3_RESTE_KG, 1)}$ kg d’eau de mer")):
            haut = 0.2 * float(masse)
            t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},2.9) -- ({f2(x0)},0.5) -- ({f2(x0 + 3.2)},0.5) -- ({f2(x0 + 3.2)},2.9);")
            t.append(rf"\fill[cLiquide!35] ({f2(x0 + 0.05)},0.55) rectangle ({f2(x0 + 3.15)},{f2(0.5 + haut)});")
            for i in range(1, EX3_GRAINS + 1):
                gx_ = x0 + 0.25 + 2.7 * halton(i, 2)
                gy_ = 0.65 + (haut - 0.3) * halton(i, 3)
                t.append(rf"\fill[otInk!70] ({f2(gx_)},{f2(gy_)}) circle (0.045);")
            etiq(t, x0 + 1.6, 0.4, texte, ancre="north", police=PETIT)
        etiq(t, 2.2, 3.05, rf"${EX3_SEL_G_PAR_KG}$ g de sel par kg", ancre="south", coul=MASSE, police=TXT)
        etiq(t, 6.5, 3.05, rf"environ ${round(float(EX3_SEL_SOIR))}$ g par kg", ancre="south", coul=MASSE, police=TXT)
        etiq(t, 4.35, -0.15, rf"les mêmes ${int(EX3_SEL_G)}$ g de sel, dans moins d’eau", ancre="north", coul=MASSE, police=TXT)
    else:
        t.append(rf"\draw[cPalier, line width=6pt, opacity=0.45, line cap=round] ({f2(gx3(EX3_DEBUT))},{f2(gy3(0))}) -- ({f2(gx3(EX3_FIN))},{f2(gy3(0))});")
        axes3(t)
        t.append(rf"\fill[cUn] ({f2(gx3(EX3_DEBUT_MER))},{f2(gy3(EX3_GEL_MER))}) circle (0.08);")
        y_ = gy3(EX3_YMIN) - 0.55
        etiq(t, gx3(0), y_, r"courbe 2 : eau du bidon, palier à $0$ °C, corps pur", ancre="north west", coul="cDeux", police=TXT)
        etiq(t, gx3(0), y_ - 0.45, r"courbe 1 : eau de mer, pas de palier, mélange", ancre="north west", coul="cUn", police=TXT)
        t.append(rf"\fill[cUn] ({f2(gx3(0) + 0.1)},{f2(y_ - 1.1)}) circle (0.08);")
        etiq(t, gx3(0) + 0.25, y_ - 0.9, r"l’eau de mer commence à geler vers $-2$ °C", ancre="north west", coul="cUn", police=TXT)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Les changements d’état};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"À la patinoire", r"Les cristaux de bismuth", r"Synthèse : le distillateur solaire"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite courbe avec son palier
    pts = [(5.75, 4.35), (6.3, 3.85), (6.6, 3.7), (7.6, 3.7), (8.2, 3.35)]
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=1.8mm]}] (5.6,3.2) -- (8.5,3.2);")
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=1.8mm]}] (5.6,3.2) -- (5.6,4.5);")
    t.append(r"\draw[cPalier, line width=5pt, opacity=0.45, line cap=round] (6.6,3.7) -- (7.6,3.7);")
    t.append(r"\draw[otInk, line width=1.4pt, line join=round] " + " -- ".join(f"({x},{y})" for x, y in pts) + ";")
    return fin(t)


FIGURES = {
    "plan-de-la-patinoire": ex1_enonce(),
    "etats-de-depart-et-d-arrivee": ex1_q1(),
    "noms-des-changements-d-etat": ex1_q2(),
    "chaleur-recue-ou-cedee": ex1_q3(),
    "masse-et-volume-de-la-glace": ex1_q4(),
    "courbe-de-refroidissement-du-bismuth": ex2_enonce(),
    "palier-de-solidification-du-bismuth": ex2_corrige(1),
    "duree-de-la-solidification": ex2_corrige(2),
    "etats-du-bismuth-a-trois-instants": ex2_corrige(3),
    "corps-pur-et-masse-conservee": ex2_corrige(4),
    "distillateur-solaire": ex3_enonce(),
    "courbes-de-refroidissement-des-deux-tubes": ex3_documents(),
    "vaporisation-et-liquefaction-dans-le-distillateur": ex3_corrige(1),
    "masses-du-matin-et-du-soir": ex3_corrige(2),
    "le-sel-reste-dans-le-bac": ex3_corrige(3),
    "eau-pure-et-eau-de-mer": ex3_corrige(4),
    "carte-exercices-changements-d-etat": carte(),
}
