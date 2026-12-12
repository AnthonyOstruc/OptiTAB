# -*- coding: utf-8 -*-
"""Figures de la page « Vitesse : exercices corrigés (4e et 3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-chimie/vitesse-4e --planche --jobs 4

Les données de la page sont déclarées ici une seule fois ; ../verifier.py les
relit, refait chaque calcul et mesure les dessins : boucle du cross et aiguille
du chronomètre, coureurs à deux instants, positions de la chronophotographie à
l'échelle de la règle, barres des distances parcourues toutes les 0,5 s,
graphique distance-temps (points, pentes, moyenne), carte de la Manche à
l'échelle (ligne droite de 33 km, trajectoire en S de 44 km mesurée sur la
courbe de Bézier), frise des heures et barres des durées.

La page a 4 exercices : ex1_* (le cross du collège), ex2_* (la voiture
radiocommandée), ex3_* (la sortie en rollers) et ex4_* (type brevet : la
traversée de la Manche à la nage).
"""
import math
from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction as F

getcontext().prec = 60

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
AFF = r"\otMedium\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, GRIS = "otNavy", "otGreenDark", "otOrange", "otMuted"
ORANGE_TXT = "otOrange!75!black"

PREAMBULE_EXTRA = r"""
\definecolor{cParc}{HTML}{4E9F5B}
\definecolor{cCoral}{HTML}{E4572E}
\definecolor{cMer}{HTML}{3F8FD8}
\definecolor{cTerre}{HTML}{C9B98F}
\definecolor{cRoller}{HTML}{8E6CC4}
\colorlet{fParc}{cParc!14}
\colorlet{fElise}{cCoral!30}
\colorlet{fProf}{otNavy!18}
\colorlet{fMer}{cMer!12}
\colorlet{fTerre}{cTerre!40}
\colorlet{fAccel}{otOrange!30}
\colorlet{fUnif}{cParc!28}
\colorlet{fRalenti}{otNavy!16}
"""

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_BOUCLE_M = 900               # une boucle du cross : 900 m
EX1_TOURS = 3                    # Élise fait 3 tours
EX1_DUREE_MIN = 15               # en 15 min
EX1_V_AMIE_KMH = 9               # Maëlle court à 9 km/h
EX2_DT = F(1, 2)                 # une position toutes les 0,5 s
EX2_POS = [F(0), F("0.2"), F("0.6"), F("1.2"), F("2.0"), F("2.8"), F("3.6"), F("4.4"), F("5.0"), F("5.4"), F("5.6")]   # M0 à M10, en m
EX3_POINTS = [(0, 0), (20, 5), (30, 5), (60, 11)]       # sortie en rollers : (temps en min, distance en km)
EX4_D_DROITE = 33                # Douvres – cap Gris-Nez en ligne droite : 33 km
EX4_D_TRAJ = 44                  # trajectoire de Manon mesurée par le GPS : 44 km
EX4_DEPART = (6, 0)              # départ à 6 h 00
EX4_ARRIVEE = (19, 20)           # arrivée à 19 h 20, le même jour

# Grandeurs calculées, comme dans la page
EX1_D_M = EX1_TOURS * EX1_BOUCLE_M                      # 2 700 m
EX1_T_S = EX1_DUREE_MIN * 60                            # 900 s
EX1_V = F(EX1_D_M, EX1_T_S)                             # 3 m/s
EX1_V_KMH = EX1_V * F(36, 10)                           # 10,8 km/h
EX1_T_AMIE_H = F(EX1_D_M, 1000) / EX1_V_AMIE_KMH        # 0,3 h
EX1_T_AMIE_MIN = EX1_T_AMIE_H * 60                      # 18 min
EX2_ECARTS = [b - a for a, b in zip(EX2_POS, EX2_POS[1:])]   # 0,2 … 0,8 … 0,2 m
EX2_PHASES = (("accéléré", 0, 3), ("uniforme", 3, 7), ("ralenti", 7, 10))   # intervalles [début, fin[ : M0→M3, M3→M7, M7→M10
EX2_V_UNIF = EX2_ECARTS[3] / EX2_DT                     # 1,6 m/s
EX2_V_UNIF_KMH = EX2_V_UNIF * F(36, 10)                 # 5,76 km/h
EX2_DUREE = EX2_DT * (len(EX2_POS) - 1)                 # 5,0 s
EX2_V_MOY = EX2_POS[-1] / EX2_DUREE                     # 1,12 m/s
EX3_V1 = F(EX3_POINTS[1][1] - EX3_POINTS[0][1]) / F(EX3_POINTS[1][0] - EX3_POINTS[0][0], 60)   # 15 km/h
EX3_V2 = F(EX3_POINTS[3][1] - EX3_POINTS[2][1]) / F(EX3_POINTS[3][0] - EX3_POINTS[2][0], 60)   # 12 km/h
EX3_V_MOY = F(EX3_POINTS[3][1]) / F(EX3_POINTS[3][0], 60)                                     # 11 km/h
EX4_T_H = F(EX4_ARRIVEE[0] - EX4_DEPART[0]) + F(EX4_ARRIVEE[1] - EX4_DEPART[1], 60)          # 40/3 h
EX4_V_KMH = EX4_D_TRAJ / EX4_T_H                        # 3,3 km/h
EX4_V_MS = EX4_V_KMH / F(36, 10)                        # ≈ 0,92 m/s
EX4_T_DROITE = EX4_D_DROITE / EX4_V_KMH                 # 10 h
EX4_PERTE_H = EX4_T_H - EX4_T_DROITE                    # 10/3 h = 3 h 20 min

# Échelles des dessins (relues par verifier.py)
EX1_CHRONO_MIN = 60              # cadran du chronomètre : un tour en 60 min
EX1_BARRE_CM = F(17, 50)         # barres des durées : 0,34 cm par minute
EX2_CHRONO_CM = F(13, 10)        # chronophotographie : 1,3 cm par mètre
EX2_ZOOM_CM = F(2)               # agrandissement de la phase uniforme : 2 cm par mètre
EX2_BARRES_CM = F(13, 5)         # barres des distances : 2,6 cm par mètre
EX3_KX, EX3_KY = F(11, 100), F(27, 100)   # graphique : 0,11 cm par minute, 0,27 cm par kilomètre
EX3_X0, EX3_Y0 = F(9, 10), F(3, 5)       # origine du graphique
EX4_CARTE_CM = F(3, 25)          # carte : 0,12 cm par kilomètre
EX4_FRISE_CM = F(11, 20)         # frise des heures : 0,55 cm par heure
EX4_BARRE_CM = F(1, 2)           # barres des durées : 0,5 cm par heure


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d):
    """Nombre à la française avec d décimales (demi vers le haut) : 1{,}12."""
    x = F(x)
    q = (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return f"{q}".replace(".", "{,}")


def num(n):
    """Entier écrit à la française pour LaTeX : 2\\,700."""
    s = str(int(n))
    groupes = []
    while len(s) > 3:
        groupes.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join([s] + groupes)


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


def fleche(t, x1, y1, x2, y2, coul=GRIS, epais=1.0):
    t.append(rf"\draw[{coul}, line width={epais}pt, -{{Stealth[length=2.2mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")


def cote(t, x1, x2, y, texte, coul=GRIS, police=TXT, dessous=False):
    """Ligne de cote horizontale de x1 à x2, petits traits aux bouts, texte au-dessus (ou au-dessous)."""
    t.append(rf"\draw[{coul}, line width=0.7pt] ({f2(x1)},{f2(y - 0.1)}) -- ({f2(x1)},{f2(y + 0.1)}) ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)}) ({f2(x2)},{f2(y - 0.1)}) -- ({f2(x2)},{f2(y + 0.1)});")
    if dessous:
        etiq(t, (x1 + x2) / 2, y - 0.14, texte, ancre="north", police=police)
    else:
        etiq(t, (x1 + x2) / 2, y + 0.08, texte, ancre="south", police=police)


def boite(t, x, y, larg, texte, coul=NAVY, fond="white", haut=0.66):
    """Encadré centré en (x, y)."""
    t.append(rf"\draw[{coul}, line width=1pt, fill={fond}, rounded corners=4pt] ({f2(x - larg / 2)},{f2(y - haut / 2)}) rectangle ({f2(x + larg / 2)},{f2(y + haut / 2)});")
    etiq(t, x, y, texte)


def chaine(t, x, y, larg, elements, lg=0.95):
    """Calcul en chaîne vertical : encadrés (texte, couleur) reliés par des flèches (texte, couleur) ;
    le texte d'une flèche est écrit à sa droite. Renvoie le bas du dernier encadré."""
    haut = 0.66
    for k, (texte, coul) in enumerate(elements):
        if k % 2 == 0:
            boite(t, x, y, larg, texte, coul=coul)
            y -= haut / 2
        else:
            fleche(t, x, y - 0.06, x, y - lg + 0.06, coul, 1.2)
            etiq(t, x + 0.18, y - lg / 2, texte, ancre="west", coul=ORANGE_TXT if coul == ORANGE else coul)
            y -= lg + haut / 2
    return y


def deux_instants(t, mobiles, xs, xf, fixe, conclusions, bande="otInk!7"):
    """Vue de dessus à deux instants t1 et t2 : deux mobiles côte à côte (même abscisse, même vitesse),
    un repère fixe à l'abscisse xf ; la cote va du mobile au repère fixe. mobiles = [(nom, fond, dy)]."""
    for k, (x, y0) in enumerate(zip(xs, (2.6, 0.5))):
        t.append(rf"\fill[{bande}] (1.0,{f2(y0 - 0.3)}) rectangle (7.6,{f2(y0 + 0.75)});")
        t.append(rf"\draw[otInk!45, line width=0.7pt] (1.0,{f2(y0 - 0.3)}) -- (7.6,{f2(y0 - 0.3)}) (1.0,{f2(y0 + 0.75)}) -- (7.6,{f2(y0 + 0.75)});")
        t.append(rf"\draw[otInk, line width=1.6pt] ({f2(xf)},{f2(y0 - 0.3)}) -- ({f2(xf)},{f2(y0 + 0.75)});")
        etiq(t, 0.95, y0 + 0.22, rf"à $t_{k + 1}$", ancre="east", police=TXT)
        for _, fond, dy in mobiles:
            t.append(rf"\draw[otInk, line width=0.7pt, fill={fond}] ({f2(x)},{f2(y0 + dy)}) circle (0.17);")
            fleche(t, x + 0.24, y0 + dy, x + 0.95, y0 + dy, coul="otInk!70", epais=1.1)
        cote(t, x, xf, y0 + 1.0, rf"distance {fixe}", police=PETIT)
    xl = 1.2
    for nom, fond, _ in mobiles:
        t.append(rf"\draw[otInk, line width=0.7pt, fill={fond}] ({f2(xl)},-0.25) circle (0.17);")
        etiq(t, xl + 0.25, -0.25, nom, ancre="west", police=PETIT)
        xl += 3.0
    legende(t, 0.3, -0.7, [(VERT, c_) for c_ in conclusions], police=TXT)


# ---------------------------------------------------------------------------
# Exercice 1 : le cross du collège
# ---------------------------------------------------------------------------
EX1_PISTE = (1.6, 5.4, 1.7, 1.1)        # boucle : centres des demi-cercles en x = 1,6 et 5,4, y = 1,7, rayon 1,1
EX1_ARRIVEE_X = 3.5
EX1_CHRONO = (8.0, 1.9, 0.55)          # chronomètre : centre et rayon


def ex1_enonce():
    t = debut()
    xa, xb, yc, r = EX1_PISTE
    t.append(r"\fill[fParc, rounded corners=8pt] (0.2,0.3) rectangle (7.0,3.1);")
    t.append(rf"\draw[otInk!30, line width=5pt] ({f2(xa)},{f2(yc - r)}) -- ({f2(xb)},{f2(yc - r)}) arc (-90:90:{f2(r)}) -- ({f2(xa)},{f2(yc + r)}) arc (90:270:{f2(r)}) -- cycle;")
    t.append(rf"\draw[otInk, line width=1.6pt] ({f2(EX1_ARRIVEE_X)},{f2(yc - r - 0.2)}) -- ({f2(EX1_ARRIVEE_X)},{f2(yc - r + 0.2)});")
    fleche(t, xa + 1.2, yc + r, xa + 0.5, yc + r, coul="otInk", epais=1.0)
    fleche(t, xb - 1.2, yc - r, xb - 0.5, yc - r, coul="otInk", epais=1.0)
    etiq(t, (xa + xb) / 2, yc + 0.25, rf"boucle de ${EX1_BOUCLE_M}$ m", police=AFF)
    etiq(t, (xa + xb) / 2, yc - 0.25, rf"Élise fait ${EX1_TOURS}$ tours", police=TXT)
    etiq(t, EX1_ARRIVEE_X, 0.18, r"départ et arrivée", ancre="north", police=PETIT)
    cx, cy, cr = EX1_CHRONO
    t.append(rf"\draw[otInk, line width=0.8pt, fill=otInk!45] ({f2(cx - 0.09)},{f2(cy + cr)}) rectangle ({f2(cx + 0.09)},{f2(cy + cr + 0.16)});")
    t.append(rf"\draw[otInk, line width=1pt, fill=white] ({f2(cx)},{f2(cy)}) circle ({f2(cr)});")
    for k in range(12):
        a = math.radians(90 - 30 * k)
        long_ = 0.12 if k % 3 == 0 else 0.06
        t.append(rf"\draw[otInk, line width=0.6pt] ({f2(cx + (cr - long_) * math.cos(a))},{f2(cy + (cr - long_) * math.sin(a))}) -- ({f2(cx + cr * math.cos(a))},{f2(cy + cr * math.sin(a))});")
    a = math.radians(90 - 360 * EX1_DUREE_MIN / EX1_CHRONO_MIN)
    t.append(rf"\draw[cCoral, line width=1.2pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx + 0.4 * math.cos(a))},{f2(cy + 0.4 * math.sin(a))});")
    t.append(rf"\fill[otInk] ({f2(cx)},{f2(cy)}) circle (0.05);")
    etiq(t, cx, cy - cr - 0.12, rf"${EX1_DUREE_MIN}$ min", ancre="north", police=AFF)
    etiq(t, cx, cy - cr - 0.55, r"chronomètre", ancre="north", police=PETIT)
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    if qn == 1:
        deux_instants(t, [("Élise", "fElise", 0.45), ("professeur", "fProf", 0.0)], (2.0, 4.9), 7.2, "à l’arrivée",
                      [r"Élise est immobile par rapport au professeur", r"Élise est en mouvement par rapport à l’arrivée"])
    elif qn == 2:
        bas = chaine(t, 2.6, 2.4, 4.6, [(rf"$d = {EX1_TOURS} \times {EX1_BOUCLE_M} = {num(EX1_D_M)}$ m", NAVY),
                                        (rf"$\div\, t = {EX1_T_S}$ s", ORANGE),
                                        (rf"$v = {EX1_V}$ m/s", VERT)])
        legende(t, 0.3, bas - 0.35, [("otInk", rf"$t = {EX1_DUREE_MIN} \times 60 = {EX1_T_S}$ s"),
                                     (VERT, rf"$v = \dfrac{{{num(EX1_D_M)}}}{{{EX1_T_S}}} = {EX1_V}$ m/s")], police=TXT)
    elif qn == 3:
        boite(t, 1.2, 1.3, 1.9, rf"${EX1_V}$ m/s", coul=NAVY)
        boite(t, 6.0, 1.3, 2.3, rf"${dec(EX1_V_KMH, 1)}$ km/h", coul=VERT)
        fleche(t, 2.25, 1.5, 4.75, 1.5, coul=ORANGE, epais=1.2)
        etiq(t, 3.5, 1.6, r"$\times\, 3{,}6$", ancre="south", coul=ORANGE_TXT)
        fleche(t, 4.75, 1.1, 2.25, 1.1, coul=GRIS, epais=1.2)
        etiq(t, 3.5, 1.0, r"$\div\, 3{,}6$", ancre="north", coul=GRIS)
        legende(t, 0.2, 0.2, [("otInk", rf"en $1$ h $= 3\,600$ s : ${EX1_V} \times 3\,600 = {num(EX1_V * 3600)}$ m"),
                              (VERT, rf"${num(EX1_V * 3600)}$ m $= {dec(EX1_V_KMH, 1)}$ km, donc ${dec(EX1_V_KMH, 1)}$ km/h")], police=TXT)
    else:
        x0, k = 1.6, float(EX1_BARRE_CM)
        for nom, duree, fond, y in (("Élise", EX1_DUREE_MIN, "fElise", 1.3), ("Maëlle", EX1_T_AMIE_MIN, "fProf", 0.5)):
            t.append(rf"\draw[otInk, line width=0.8pt, fill={fond}] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + k * float(duree))},{f2(y + 0.45)});")
            etiq(t, x0 - 0.1, y + 0.225, nom, ancre="east")
            etiq(t, x0 + k * float(duree) - 0.1, y + 0.225, rf"${duree}$ min", ancre="east", police=PETIT)
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x0)},0.3) -- ({f2(x0 + 20 * k)},0.3);")
        for m in range(0, 21, 5):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0 + m * k)},0.22) -- ({f2(x0 + m * k)},0.38);")
            etiq(t, x0 + m * k, 0.18, f"${m}$", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, x0 + 20 * k + 0.12, 0.3, r"min", ancre="west", coul=GRIS, police=PETIT)
        for xv, yb in ((x0 + k * EX1_DUREE_MIN, 1.75), (x0 + k * float(EX1_T_AMIE_MIN), 0.95)):
            t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(xv)},{f2(yb)}) -- ({f2(xv)},1.95);")
        cote(t, x0 + k * EX1_DUREE_MIN, x0 + k * float(EX1_T_AMIE_MIN), 2.05, rf"${EX1_T_AMIE_MIN - EX1_DUREE_MIN}$ min", police=PETIT)
        legende(t, 0.2, -0.35, [("otInk", rf"$t = {dec(F(EX1_D_M, 1000), 1)} \div {EX1_V_AMIE_KMH} = {dec(EX1_T_AMIE_H, 1)}$ h"),
                                (VERT, rf"${dec(EX1_T_AMIE_H, 1)}$ h $= {dec(EX1_T_AMIE_H, 1)} \times 60$ min $= {EX1_T_AMIE_MIN}$ min")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la voiture radiocommandée
# ---------------------------------------------------------------------------
def chrono(t, x0, y, k, indices=range(len(EX2_POS)), numeros=True):
    """Positions de la voiture (points) au-dessus d'une règle graduée en mètres (k cm par mètre)."""
    for i in indices:
        x = x0 + k * float(EX2_POS[i])
        t.append(rf"\fill[otNavy] ({f2(x)},{f2(y)}) circle (0.055);")
        if numeros:
            etiq(t, x, y + 0.1, f"${i}$", ancre="south", police=PETIT)
    yr = y - 0.45
    t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x0)},{f2(yr)}) -- ({f2(x0 + 6 * k)},{f2(yr)});")
    for d in range(0, 31):
        x = x0 + k * d / 5
        long_ = 0.16 if d % 5 == 0 else 0.08
        t.append(rf"\draw[otInk, line width=0.5pt] ({f2(x)},{f2(yr)}) -- ({f2(x)},{f2(yr + long_)});")
        if d % 5 == 0:
            etiq(t, x, yr - 0.06, f"${d // 5}$", ancre="north", coul=GRIS, police=PETIT)
    etiq(t, x0 + 6 * k + 0.12, yr, r"m", ancre="west", coul=GRIS, police=PETIT)


def ex2_enonce():
    t = debut()
    x0, k = 0.4, float(EX2_CHRONO_CM)
    chrono(t, x0, 1.0, k)
    etiq(t, x0, 1.62, r"positions $M_0$ à $M_{10}$ de la voiture, vue de dessus", ancre="south west", police=PETIT)
    etiq(t, x0 + 3 * k, -0.15, rf"une position toutes les ${dec(EX2_DT, 1)}$ s", ancre="north", coul=GRIS, police=PETIT)
    return fin(t)


def ex2_corrige(qn):
    t = debut()
    x0, k = 0.4, float(EX2_CHRONO_CM)
    if qn == 1:
        y = 1.0
        t.append(rf"\draw[cParc, line width=3pt, opacity=0.35] ({f2(x0 - 0.15)},{f2(y)}) -- ({f2(x0 + k * float(EX2_POS[-1]) + 0.15)},{f2(y)});")
        chrono(t, x0, y, k)
        etiq(t, x0, 1.62, r"trajectoire : une portion de droite", ancre="south west", coul=VERT, police=TXT)
        legende(t, 0.3, -0.25, [("otInk", r"référentiel terrestre : le sol de la cour"),
                                (VERT, r"points alignés : trajectoire rectiligne")], police=TXT)
    elif qn == 2:
        xb, kb, larg, pas = 1.2, float(EX2_BARRES_CM), 0.5, 0.72
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xb)},0) -- ({f2(xb + 10 * pas + 0.1)},0);")
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xb)},0) -- ({f2(xb)},{f2(0.9 * kb)});")
        for v in range(0, 9, 2):
            yv = kb * v / 10
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(xb - 0.08)},{f2(yv)}) -- ({f2(xb)},{f2(yv)});")
            etiq(t, xb - 0.12, yv, f"${dec(F(v, 10), 1)}$", ancre="east", coul=GRIS, police=PETIT)
        etiq(t, xb - 0.12, 0.9 * kb + 0.05, r"m", ancre="south east", coul=GRIS, police=PETIT)
        fonds = {"accéléré": "fAccel", "uniforme": "fUnif", "ralenti": "fRalenti"}
        for nom, a, b in EX2_PHASES:
            for i in range(a, b):
                xc = xb + (i + 0.5) * pas
                h = kb * float(EX2_ECARTS[i])
                t.append(rf"\draw[otInk, line width=0.7pt, fill={fonds[nom]}] ({f2(xc - larg / 2)},0) rectangle ({f2(xc + larg / 2)},{f2(h)});")
                etiq(t, xc, -0.06, f"${i + 1}$", ancre="north", coul=GRIS, police=PETIT)
            hmax = kb * float(max(EX2_ECARTS[a:b]))
            etiq(t, xb + (a + b) / 2 * pas, hmax + 0.12, nom, ancre="south", police=AFF)
        etiq(t, xb + 5 * pas, -0.45, rf"intervalle de ${dec(EX2_DT, 1)}$ s n° $1$ à $10$", ancre="north", coul=GRIS, police=PETIT)
        legende(t, 0.2, -1.0, [("otInk", rf"barre : distance parcourue en ${dec(EX2_DT, 1)}$ s")], police=TXT)
    elif qn == 3:
        kz, xz, y = float(EX2_ZOOM_CM), 1.0, 1.2
        for i in range(3, 8):
            x = xz + kz * float(EX2_POS[i] - EX2_POS[3])
            t.append(rf"\fill[otNavy] ({f2(x)},{f2(y)}) circle (0.07);")
            etiq(t, x, y - 0.12, rf"$M_{i}$", ancre="north", police=PETIT)
        t.append(rf"\draw[otNavy!50, line width=0.8pt] ({f2(xz)},{f2(y)}) -- ({f2(xz + kz * float(EX2_POS[7] - EX2_POS[3]))},{f2(y)});")
        for i in range(3, 7):
            xa_ = xz + kz * float(EX2_POS[i] - EX2_POS[3])
            xb_ = xz + kz * float(EX2_POS[i + 1] - EX2_POS[3])
            cote(t, xa_, xb_, y + 0.45, rf"${dec(EX2_ECARTS[i], 1)}$ m", police=PETIT)
            etiq(t, (xa_ + xb_) / 2, y - 0.55, rf"${dec(EX2_DT, 1)}$ s", ancre="north", coul=GRIS, police=PETIT)
        legende(t, 0.3, 0.1, [("otInk", rf"$v = \dfrac{{{dec(EX2_ECARTS[3], 1)}}}{{{dec(EX2_DT, 1)}}} = {dec(EX2_V_UNIF, 1)}$ m/s"),
                              (VERT, rf"${dec(EX2_V_UNIF, 1)} \times 3{{,}}6 = {dec(EX2_V_UNIF_KMH, 2)}$ km/h")], police=TXT)
    else:
        y = 1.0
        chrono(t, x0, y, k)
        cote(t, x0, x0 + k * float(EX2_POS[-1]), 1.75, rf"${dec(EX2_POS[-1], 1)}$ m de $M_0$ à $M_{{10}}$", police=PETIT)
        legende(t, 0.3, -0.3, [("otInk", rf"durée : ${len(EX2_POS) - 1} \times {dec(EX2_DT, 1)} = {dec(EX2_DUREE, 1)}$ s"),
                               (VERT, rf"$v_{{\text{{moy}}}} = \dfrac{{{dec(EX2_POS[-1], 1)}}}{{{dec(EX2_DUREE, 1)}}} = {dec(EX2_V_MOY, 2)}$ m/s"),
                               ("otInk", rf"${dec(EX2_V_MOY, 2)}$ m/s $< {dec(EX2_V_UNIF, 1)}$ m/s")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : la sortie en rollers
# ---------------------------------------------------------------------------
def gx(m):
    return float(EX3_X0 + EX3_KX * m)


def gy(km):
    return float(EX3_Y0 + EX3_KY * km)


def graphe(t):
    """Graphique distance-temps : quadrillage clair, axes, graduations, courbe de la sortie."""
    for m in range(0, 61, 5):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(m))},{f2(gy(0))}) -- ({f2(gx(m))},{f2(gy(12))});")
    for km in range(0, 13):
        t.append(rf"\draw[otInk!12, line width=0.4pt] ({f2(gx(0))},{f2(gy(km))}) -- ({f2(gx(60))},{f2(gy(km))});")
    fleche(t, gx(0), gy(0), gx(60) + 0.45, gy(0), coul="otInk", epais=0.9)
    fleche(t, gx(0), gy(0), gx(0), gy(12) + 0.4, coul="otInk", epais=0.9)
    for m in range(0, 61, 10):
        etiq(t, gx(m), gy(0) - 0.06, f"${m}$", ancre="north", coul=GRIS, police=PETIT)
    for km in range(0, 13, 2):
        etiq(t, gx(0) - 0.08, gy(km), f"${km}$", ancre="east", coul=GRIS, police=PETIT)
    etiq(t, gx(60) + 0.5, gy(0), r"$t$ (min)", ancre="west", coul=GRIS, police=PETIT)
    etiq(t, gx(0) + 0.1, gy(12) + 0.4, r"$d$ (km)", ancre="north west", coul=GRIS, police=PETIT)
    pts = " -- ".join(f"({f2(gx(m))},{f2(gy(km))})" for m, km in EX3_POINTS)
    t.append(rf"\draw[otNavy, line width=1.6pt, line join=round] {pts};")


def ex3_enonce():
    t = debut()
    graphe(t)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    graphe(t)
    (m0, d0), (m1, d1), (m2, d2), (m3, d3) = EX3_POINTS
    if qn == 1:
        t.append(rf"\draw[otOrange, line width=1.2pt, dash pattern=on 3pt off 2pt] ({f2(gx(m1))},{f2(gy(0))}) -- ({f2(gx(m1))},{f2(gy(d1))}) -- ({f2(gx(0))},{f2(gy(d1))});")
        t.append(rf"\draw[otOrange, line width=3pt, opacity=0.5] ({f2(gx(m1))},{f2(gy(d1))}) -- ({f2(gx(m2))},{f2(gy(d2))});")
        cote(t, gx(m1), gx(m2), gy(0) - 0.55, rf"pause de ${m2 - m1}$ min", coul=ORANGE, police=PETIT, dessous=True)
        legende(t, 0.2, -0.65, [("otInk", rf"à ${m1}$ min : $d = {d1}$ km"),
                                (VERT, rf"de ${m1}$ à ${m2}$ min, $d$ reste égale à ${d1}$ km")], police=TXT)
    elif qn == 2:
        t.append(rf"\draw[otOrange, line width=2.4pt, opacity=0.6] ({f2(gx(m0))},{f2(gy(d0))}) -- ({f2(gx(m1))},{f2(gy(d1))});")
        t.append(rf"\draw[otOrange, line width=1.2pt, dash pattern=on 3pt off 2pt] ({f2(gx(m1))},{f2(gy(0))}) -- ({f2(gx(m1))},{f2(gy(d1))}) -- ({f2(gx(0))},{f2(gy(d1))});")
        cote(t, gx(m0), gx(m1), gy(0) - 0.55, rf"${d1}$ km en ${m1}$ min", coul=ORANGE, police=PETIT, dessous=True)
        legende(t, 0.2, -0.65, [("otInk", rf"${m1}$ min $= \dfrac{{{m1}}}{{60}}$ h $= \dfrac{{1}}{{3}}$ h"),
                               (VERT, rf"$v_1 = {d1} \div \dfrac{{1}}{{3}} = {d1} \times 3 = {EX3_V1}$ km/h")], police=TXT)
    elif qn == 3:
        t.append(rf"\draw[cParc, line width=1.2pt] ({f2(gx(m2))},{f2(gy(d2))}) -- ({f2(gx(m3))},{f2(gy(d2))}) -- ({f2(gx(m3))},{f2(gy(d3))});")
        cote(t, gx(m2), gx(m3), gy(0) - 0.55, rf"${m3 - m2}$ min", coul=VERT, police=PETIT, dessous=True)
        etiq(t, gx(m3) + 0.08, (gy(d2) + gy(d3)) / 2, rf"${d3 - d2}$ km", ancre="west", coul=VERT, police=PETIT)
        legende(t, 0.2, -0.65, [("otInk", rf"$v_2 = \dfrac{{{d3 - d2}}}{{{dec(F(m3 - m2, 60), 1)}}} = {EX3_V2}$ km/h"),
                               (VERT, rf"${EX3_V1} > {EX3_V2}$ : la première partie est plus rapide")], police=TXT)
    else:
        t.append(rf"\draw[cParc, line width=1.2pt, dash pattern=on 4pt off 2pt] ({f2(gx(m0))},{f2(gy(d0))}) -- ({f2(gx(m3))},{f2(gy(d3))});")
        cote(t, gx(m0), gx(m3), gy(0) - 0.55, rf"${d3}$ km en ${m3}$ min, pause comprise", coul=VERT, police=PETIT, dessous=True)
        legende(t, 0.2, -0.65, [("otInk", rf"${m3}$ min $= 1$ h"),
                               (VERT, rf"$v_{{\text{{moy}}}} = \dfrac{{{d3}}}{{1}} = {EX3_V_MOY}$ km/h")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : la traversée de la Manche à la nage
# ---------------------------------------------------------------------------
EX4_DOUVRES = (1.2, 3.8)
EX4_CAP_ANGLE = -53.0            # direction Douvres → cap Gris-Nez : environ 27 km vers le sud et 20 km vers l'est
EX4_CAP = (EX4_DOUVRES[0] + float(EX4_CARTE_CM * EX4_D_DROITE) * math.cos(math.radians(EX4_CAP_ANGLE)),
           EX4_DOUVRES[1] + float(EX4_CARTE_CM * EX4_D_DROITE) * math.sin(math.radians(EX4_CAP_ANGLE)))
COTE_ANGLAISE = [(0.0, 3.35), (0.6, 3.55), EX4_DOUVRES, (1.9, 4.15), (2.4, 4.55), (2.6, 4.9)]


def cote_francaise():
    cx, cy = EX4_CAP
    return [(cx + 0.23, cy - 1.09), (cx + 0.08, cy - 0.39), (cx, cy), (cx + 0.33, cy + 0.46), (cx + 1.03, cy + 0.76), (cx + 2.03, cy + 1.06), (6.4, cy + 1.46)]


def bezier(p0, p1, p2, p3, n=400):
    pts = []
    for i in range(n + 1):
        s = i / n
        pts.append(tuple((1 - s) ** 3 * a + 3 * (1 - s) ** 2 * s * b + 3 * (1 - s) * s * s * c + s ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)))
    return pts


def longueur(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def trajectoire_s():
    """Deux arcs de Bézier en S de Douvres au cap Gris-Nez, d'écart h choisi pour que la longueur soit 44/33 de la ligne droite."""
    (x0, y0), (x3, y3) = EX4_DOUVRES, EX4_CAP
    L = math.hypot(x3 - x0, y3 - y0)
    ux, uy = (x3 - x0) / L, (y3 - y0) / L
    nx, ny = -uy, ux                          # perpendiculaire, vers le nord-est
    m = ((x0 + x3) / 2, (y0 + y3) / 2)

    def points(h):
        a = L / 6
        c1 = (x0 + a * ux + h * nx, y0 + a * uy + h * ny)
        c2 = (m[0] - a * ux + h * nx, m[1] - a * uy + h * ny)
        c3 = (m[0] + a * ux - h * nx, m[1] + a * uy - h * ny)
        c4 = (x3 - a * ux - h * nx, y3 - a * uy - h * ny)
        return [(x0, y0), c1, c2, m, c3, c4, (x3, y3)]

    lo, hi = 0.0, 3.0
    for _ in range(80):
        h = (lo + hi) / 2
        p = [tuple(round(v, 3) for v in q) for q in points(h)]
        if longueur(bezier(*p[:4])) + longueur(bezier(*p[3:])) < L * EX4_D_TRAJ / EX4_D_DROITE:
            lo = h
        else:
            hi = h
    return [tuple(round(v, 3) for v in q) for q in points((lo + hi) / 2)]


def carte_manche(t, avec_trajectoire=True):
    t.append(r"\fill[fMer] (0,-0.6) rectangle (6.4,4.9);")
    ang = " -- ".join(f"({f2(x)},{f2(y)})" for x, y in COTE_ANGLAISE)
    t.append(rf"\fill[fTerre] {ang} -- (0,4.9) -- cycle;")
    t.append(rf"\draw[otInk!70, line width=0.8pt] {ang};")
    fr = cote_francaise()
    fra = " -- ".join(f"({f2(x)},{f2(y)})" for x, y in fr)
    t.append(rf"\fill[fTerre] {fra} -- (6.4,-0.6) -- ({f2(fr[0][0])},-0.6) -- cycle;")
    t.append(rf"\draw[otInk!70, line width=0.8pt] {fra};")
    etiq(t, 0.75, 4.45, r"Angleterre", police=AFF)
    etiq(t, 5.0, -0.25, r"France", police=AFF)
    etiq(t, 0.9, 0.9, r"\textit{la Manche}", coul=GRIS, police=TXT)
    (xd, yd), (xc, yc) = EX4_DOUVRES, EX4_CAP
    t.append(rf"\draw[otInk, line width=1pt, dash pattern=on 4pt off 2pt] ({f2(xd)},{f2(yd)}) -- ({f2(xc)},{f2(yc)});")
    if avec_trajectoire:
        p = trajectoire_s()
        t.append(rf"\draw[otOrange, line width=1.5pt] ({f2(p[0][0])},{f2(p[0][1])}) .. controls ({f2(p[1][0])},{f2(p[1][1])}) and ({f2(p[2][0])},{f2(p[2][1])}) .. ({f2(p[3][0])},{f2(p[3][1])}) .. controls ({f2(p[4][0])},{f2(p[4][1])}) and ({f2(p[5][0])},{f2(p[5][1])}) .. ({f2(p[6][0])},{f2(p[6][1])});")
        etiq(t, 3.2, 3.35, r"trajectoire de Manon", ancre="west", coul=ORANGE_TXT, police=PETIT)
        etiq(t, 3.2, 2.98, rf"${EX4_D_TRAJ}$ km", ancre="west", coul=ORANGE_TXT, police=AFF)
    for x, y in (EX4_DOUVRES, EX4_CAP):
        t.append(rf"\fill[otInk] ({f2(x)},{f2(y)}) circle (0.06);")
    etiq(t, xd - 0.1, yd + 0.08, r"Douvres", ancre="south east", police=PETIT)
    etiq(t, xc + 0.18, yc - 0.15, r"cap Gris-Nez", ancre="west", police=PETIT)
    s = 0.3
    xm, ym = xd + s * (xc - xd), yd + s * (yc - yd)
    etiq(t, xm - 0.12, ym, rf"${EX4_D_DROITE}$ km", ancre="east", police=PETIT)
    k = float(EX4_CARTE_CM)
    t.append(rf"\draw[otInk, line width=0.9pt] (0.3,-0.3) -- ({f2(0.3 + 10 * k)},-0.3);")
    t.append(rf"\draw[otInk, line width=0.9pt] (0.3,-0.38) -- (0.3,-0.22) ({f2(0.3 + 10 * k)},-0.38) -- ({f2(0.3 + 10 * k)},-0.22);")
    etiq(t, 0.3 + 5 * k, -0.2, r"$10$ km", ancre="south", police=PETIT)
    fleche(t, 0.4, 1.55, 0.4, 2.15, coul="otInk", epais=1.0)
    etiq(t, 0.4, 2.2, r"N", ancre="south", police=AFF)


def ex4_enonce():
    t = debut()
    carte_manche(t)
    return fin(t)


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        deux_instants(t, [("Manon", "fElise", 0.0), ("bateau pilote", "fProf", 0.45)], (2.0, 4.9), 7.2, "à la côte",
                      [r"Manon est immobile par rapport au bateau pilote", r"Manon est en mouvement par rapport à la côte",
                       r"trajectoire en S : elle est curviligne"], bande="fMer")
    elif qn == 2:
        x0, k = 0.6, float(EX4_FRISE_CM)

        def xh(h):
            return x0 + k * float(h - 6)

        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(xh(6))},0.8) -- ({f2(xh(20))},0.8);")
        for h in range(6, 21):
            long_ = 0.12 if h % 2 == 0 else 0.07
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(xh(h))},{f2(0.8 - long_)}) -- ({f2(xh(h))},{f2(0.8 + long_)});")
            if h % 2 == 0:
                etiq(t, xh(h), 0.62, rf"${h}$ h", ancre="north", coul=GRIS, police=PETIT)
        hd = EX4_DEPART[0] + F(EX4_DEPART[1], 60)
        ha = EX4_ARRIVEE[0] + F(EX4_ARRIVEE[1], 60)
        for h, texte, ancre in ((hd, rf"départ ${EX4_DEPART[0]}$ h ${EX4_DEPART[1]:02d}$", "south west"),
                                (ha, rf"arrivée ${EX4_ARRIVEE[0]}$ h ${EX4_ARRIVEE[1]}$", "south east")):
            t.append(rf"\fill[otOrange] ({f2(xh(h))},0.8) circle (0.08);")
            etiq(t, xh(h), 1.0, texte, ancre=ancre, coul=ORANGE_TXT, police=PETIT)
        cote(t, xh(hd), xh(ha), 1.75, rf"${EX4_ARRIVEE[0] - EX4_DEPART[0]}$ h ${EX4_ARRIVEE[1] - EX4_DEPART[1]}$ min", police=TXT)
        legende(t, 0.3, -0.15, [("otInk", r"$20$ min $= \dfrac{20}{60}$ h $= \dfrac{1}{3}$ h"),
                                (VERT, r"$t = 13 + \dfrac{1}{3} = \dfrac{40}{3}$ h $\approx 13{,}3$ h")], police=TXT)
    elif qn == 3:
        bas = chaine(t, 2.4, 4.4, 3.6, [(rf"$d = {EX4_D_TRAJ}$ km", NAVY),
                                        (r"$\div\, t = \dfrac{40}{3}$ h", ORANGE),
                                        (rf"$v = {dec(EX4_V_KMH, 1)}$ km/h", NAVY),
                                        (r"$\div\, 3{,}6$", ORANGE),
                                        (rf"$v \approx {dec(EX4_V_MS, 2)}$ m/s", VERT)], lg=1.15)
        legende(t, 0.2, bas - 0.35, [("otInk", rf"${EX4_D_TRAJ} \times \dfrac{{3}}{{40}} = {dec(EX4_V_KMH, 1)}$ km/h")], police=TXT)
    else:
        x0, k = 0.3, float(EX4_BARRE_CM)
        for nom, duree, texte, fond, y in (("en ligne droite", EX4_T_DROITE, rf"${EX4_D_DROITE}$ km : ${int(EX4_T_DROITE)}$ h", "fProf", 1.6),
                                           ("trajectoire réelle", EX4_T_H, rf"${EX4_D_TRAJ}$ km : $13$ h $20$ min", "fElise", 0.45)):
            t.append(rf"\draw[otInk, line width=0.8pt, fill={fond}] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + k * float(duree))},{f2(y + 0.5)});")
            etiq(t, x0, y + 0.58, nom, ancre="south west", coul=GRIS, police=PETIT)
            etiq(t, x0 + k * float(duree) / 2, y + 0.25, texte, police=PETIT)
        cote(t, x0 + k * float(EX4_T_DROITE), x0 + k * float(EX4_T_H), 2.55, r"$3$ h $20$ min", police=PETIT)
        t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(x0 + k * float(EX4_T_DROITE))},2.1) -- ({f2(x0 + k * float(EX4_T_DROITE))},2.45);")
        t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] ({f2(x0 + k * float(EX4_T_H))},1.0) -- ({f2(x0 + k * float(EX4_T_H))},2.45);")
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x0)},0.25) -- ({f2(x0 + 14 * k)},0.25);")
        for h in range(0, 15, 2):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(x0 + h * k)},0.17) -- ({f2(x0 + h * k)},0.33);")
            etiq(t, x0 + h * k, 0.12, f"${h}$", ancre="north", coul=GRIS, police=PETIT)
        etiq(t, x0 + 14 * k + 0.12, 0.25, r"h", ancre="west", coul=GRIS, police=PETIT)
        legende(t, 0.2, -0.4, [("otInk", rf"$t = {EX4_D_DROITE} \div {dec(EX4_V_KMH, 1)} = {int(EX4_T_DROITE)}$ h"),
                               (VERT, r"$13$ h $20$ min $-$ $10$ h $= 3$ h $20$ min perdues")], police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Vitesse};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e et 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = [r"Le cross du collège", r"La voiture radiocommandée", r"La sortie en rollers", r"Type brevet : la Manche à la nage"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    for p in EX2_POS[1:8]:
        t.append(rf"\fill[otNavy] ({f2(5.3 + 0.62 * float(p - EX2_POS[1]))},4.9) circle (0.07);")
    t.append(r"\draw[otOrange, line width=1.4pt, -{Stealth[length=2.2mm]}] (8.0,4.9) -- (8.55,4.9);")
    return fin(t)


FIGURES = {
    "boucle-du-cross-de-900-m-et-chronometre": ex1_enonce(),
    "elise-immobile-par-rapport-a-son-professeur": ex1_corrige(1),
    "vitesse-moyenne-d-elise-3-m-s": ex1_corrige(2),
    "conversion-3-m-s-en-10-8-km-h": ex1_corrige(3),
    "duree-de-maelle-18-min-contre-15-min": ex1_corrige(4),
    "chronophotographie-de-la-voiture-radiocommandee": ex2_enonce(),
    "trajectoire-rectiligne-de-la-voiture": ex2_corrige(1),
    "distances-parcourues-toutes-les-0-5-s": ex2_corrige(2),
    "vitesse-de-la-phase-uniforme-1-6-m-s": ex2_corrige(3),
    "vitesse-moyenne-de-la-voiture-1-12-m-s": ex2_corrige(4),
    "graphique-distance-temps-de-la-sortie-en-rollers": ex3_enonce(),
    "lecture-du-graphique-5-km-et-pause": ex3_corrige(1),
    "vitesse-de-la-premiere-partie-15-km-h": ex3_corrige(2),
    "vitesse-de-la-deuxieme-partie-12-km-h": ex3_corrige(3),
    "vitesse-moyenne-de-la-sortie-11-km-h": ex3_corrige(4),
    "carte-de-la-traversee-de-la-manche": ex4_enonce(),
    "manon-immobile-par-rapport-au-bateau-pilote": ex4_corrige(1),
    "duree-de-la-traversee-13-h-20-min": ex4_corrige(2),
    "vitesse-moyenne-de-manon-3-3-km-h": ex4_corrige(3),
    "dix-heures-en-ligne-droite": ex4_corrige(4),
    "carte-exercices-vitesse": carte(),
}
