# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de thermodynamique : premier et second principe » (supérieur).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-superieur/thermodynamique-premier-et-second-principe --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Tout est
à l'échelle et calculé à partir des données ci-dessous (R, γ, états des gaz),
que ../verifier.py recalcule et compare au texte de la page : courbes de
Laplace et isothermes, aires (travaux, entropies), flèches d'énergie de
largeur proportionnelle aux énergies.

Couleurs : travail en orange, chaleur reçue en rouge, chaleur cédée en bleu
ciel (bleu), énergie interne en vert ; adiabatique en bleu foncé, isotherme
en vert.

La page a 4 exercices : ex1_* (premier principe, transformations d'un gaz
parfait), ex2_* (compression adiabatique, Laplace), ex3_* (second principe,
entropie créée) et ex4_* (type concours : cycle de Beau de Rochas).
"""
from math import exp, log, sin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"

TRAVAIL = "otOrange!85!black"
CHAUD = "otRed"
FROID = "otNavy!70"
NAVY = "otNavy"
VERT = "otGreenDark"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
R = 8.314                 # J·mol⁻¹·K⁻¹
GAMMA = 1.4               # air, gaz parfait diatomique
CV = R / (GAMMA - 1)      # J·mol⁻¹·K⁻¹
CP = GAMMA * R / (GAMMA - 1)

# exercice 1 : n = 0,10 mol d'air, état A (1,0 bar ; 300 K), B = A comprimé de moitié (isotherme),
# C à 450 K (isochore), D à P_C et V_A (isobare)
EX1_N, EX1_PA, EX1_TA, EX1_TC = 0.10, 1.0e5, 300.0, 450.0
EX1_VA = EX1_N * R * EX1_TA / EX1_PA             # m³
EX1_VB = EX1_VA / 2
EX1_PB = EX1_PA * EX1_VA / EX1_VB
EX1_PC = EX1_PB * EX1_TC / EX1_TA
EX1_TD = EX1_TC * EX1_VA / EX1_VB
EX1_W = {"AB": EX1_N * R * EX1_TA * log(2), "BC": 0.0, "CD": -EX1_PC * (EX1_VA - EX1_VB)}
EX1_Q = {"AB": -EX1_W["AB"], "BC": EX1_N * CV * (EX1_TC - EX1_TA), "CD": EX1_N * CP * (EX1_TD - EX1_TC)}

# exercice 2 : air à 1,0 bar et 293 K dans 0,50 L, compression adiabatique réversible, taux 16
EX2_P1, EX2_T1, EX2_V1, EX2_A = 1.0e5, 293.0, 0.50e-3, 16
EX2_N = EX2_P1 * EX2_V1 / (R * EX2_T1)
EX2_T2 = EX2_T1 * EX2_A ** (GAMMA - 1)
EX2_P2 = EX2_P1 * EX2_A ** GAMMA
EX2_W = EX2_N * CV * (EX2_T2 - EX2_T1)
EX2_WISO = EX2_P1 * EX2_V1 * log(EX2_A)

# exercice 3 : 0,50 kg de cuivre (c = 385 J·kg⁻¹·K⁻¹) à 373 K plongé dans un lac à 283 K
EX3_M, EX3_C, EX3_TI, EX3_T0 = 0.50, 385.0, 373.0, 283.0
EX3_CAP = EX3_M * EX3_C                        # J/K
EX3_Q = EX3_CAP * (EX3_T0 - EX3_TI)
EX3_DS = EX3_CAP * log(EX3_T0 / EX3_TI)
EX3_SE = EX3_Q / EX3_T0
EX3_N = (1, 2, 3, 5, 10)                       # nombres de lacs successifs du dernier schéma


def ex3_s_creee(nb):
    """Entropie créée quand le cuivre passe de 373 K à 283 K par nb lacs de températures régulièrement espacées."""
    ts = [EX3_TI + (EX3_T0 - EX3_TI) * k / nb for k in range(nb + 1)]
    return sum(EX3_CAP * log(ts[k + 1] / ts[k]) - EX3_CAP * (ts[k + 1] - ts[k]) / ts[k + 1] for k in range(nb))


# exercice 4 : cycle de Beau de Rochas, 1 (1,0 bar ; 300 K ; 0,50 L), taux a = 9, T3 = 2 000 K
EX4_P1, EX4_T1, EX4_V1, EX4_A, EX4_T3 = 1.0e5, 300.0, 0.50e-3, 9, 2000.0
EX4_N = EX4_P1 * EX4_V1 / (R * EX4_T1)
EX4_V2 = EX4_V1 / EX4_A
EX4_T2 = EX4_T1 * EX4_A ** (GAMMA - 1)
EX4_T4 = EX4_T3 * EX4_A ** (1 - GAMMA)
EX4_P2 = EX4_P1 * EX4_A ** GAMMA
EX4_P3 = EX4_P2 * EX4_T3 / EX4_T2
EX4_P4 = EX4_P1 * EX4_T4 / EX4_T1
EX4_Q23 = EX4_N * CV * (EX4_T3 - EX4_T2)
EX4_Q41 = EX4_N * CV * (EX4_T1 - EX4_T4)
EX4_W = -(EX4_Q23 + EX4_Q41)
EX4_ETA = -EX4_W / EX4_Q23
EX4_DS = EX4_N * CV * log(EX4_T3 / EX4_T2)


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def r4(v):
    return f"{float(v):.4f}"


def axe(x0, x1, y0, y1, xt, yt, xl, yl, w=6.0, h=4.4, autres=""):
    def liste(v):
        return ",".join(str(t) for t in v) if v else r"\empty"
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1},"
            rf" xtick={{{liste(xt)}}}, ytick={{{liste(yt)}}}, xlabel={{{xl}}}, ylabel={{{yl}}}{autres}]")


def courbe(fn, a, b, style, n=160):
    pts = " ".join(f"({a + (b - a) * i / n:.5f},{fn(a + (b - a) * i / n):.5f})" for i in range(n + 1))
    return rf"  \addplot[{style}] coordinates {{{pts}}};"


def aire_sous(fn, a, b, style, n=160):
    haut = " -- ".join(f"(axis cs:{a + (b - a) * i / n:.5f},{fn(a + (b - a) * i / n):.5f})" for i in range(n + 1))
    return rf"  \fill[{style}] (axis cs:{a:.5f},0) -- {haut} -- (axis cs:{b:.5f},0) -- cycle;"


def noeud(x, y, texte, ancre, coul="otInk", fond=True, police=""):
    f = "fill=white, " if fond else ""
    pol = f"font={police}, " if police else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}{pol}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def pnt(x, y, coul="otInk"):
    return rf"  \fill[{coul}] (axis cs:{r4(x)},{r4(y)}) circle (2.1pt);"


def rappel(x, y, xt, yt, texte, coul="otInk"):
    """Étiquette déportée à droite (xt, yt), reliée au point (x, y) par un trait fin : pour les points 1 et 4,
    très proches sur le diagramme (1,0 bar et 2,8 bar sur une échelle de 66 bar)."""
    return [rf"  \draw[otMuted, line width=0.5pt] (axis cs:{r4(x)},{r4(y)}) -- (axis cs:{r4(xt)},{r4(yt)});",
            rf"  \node[anchor=west, text={coul}, inner sep=1.5pt] at (axis cs:{r4(xt)},{r4(yt)}) {{{texte}}};"]


def fleche_milieu(fn, a, b, coul, sens=1):
    """Petite flèche sur une courbe, au milieu de [a ; b], dans le sens de parcours (a vers b si sens = 1)."""
    m = (a + b) / 2
    d = (b - a) / 40 * sens
    return rf"  \draw[{coul}, line width=1.3pt, -{{Stealth[length=2.6mm]}}] (axis cs:{m - d:.5f},{fn(m - d):.5f}) -- (axis cs:{m + d:.5f},{fn(m + d):.5f});"


def legende(lignes, decale=20, pas=16):
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


def L(v_m3):
    return v_m3 * 1e3      # m³ → L


def bar(p_pa):
    return p_pa / 1e5      # Pa → bar


VA, VB = L(EX1_VA), L(EX1_VB)


def iso1(v):               # isotherme 300 K de l'exercice 1, P en bar, V en L
    return bar(EX1_PA) * VA / v


FL = "-{Stealth[length=2.6mm]}"


# ---------------------------------------------------------------------------
# Exercice 1 : premier principe, gaz parfait
# ---------------------------------------------------------------------------
def ex1_enonce():
    c = [axe(0, 3.0, 0, 3.6, [], [], r"$V$", r"$P$", w=5.6, h=4.0)]
    c.append(courbe(iso1, VB, VA, f"{NAVY}, line width=1.3pt"))
    c.append(fleche_milieu(iso1, VB, VA, NAVY, sens=-1))
    c.append(rf"  \draw[{NAVY}, line width=1.3pt, {FL}] (axis cs:{r4(VB)},2) -- (axis cs:{r4(VB)},3);")
    c.append(rf"  \draw[{NAVY}, line width=1.3pt, {FL}] (axis cs:{r4(VB)},3) -- (axis cs:{r4(VA)},3);")
    for nom, v, p, ancre in (("A", VA, 1, "north west"), ("B", VB, 2, "east"), ("C", VB, 3, "south east"), ("D", VA, 3, "south west")):
        c.append(pnt(v, p))
        c.append(noeud(v, p, f"${nom}$", ancre, fond=False))
    c.append(noeud(1.95, 1.3, "isotherme", "south west", coul=NAVY, police=PETIT))
    c.append(noeud(VB, 2.5, "isochore", "west", coul=NAVY, police=PETIT))
    c.append(noeud(1.87, 3, "isobare", "north", coul=NAVY, police=PETIT))
    c += legende([(r"$A$ : $P_A = 1{,}0$ bar, $T_A = 300$ K ; $n = 0{,}10$ mol d’air", "otInk")], decale=12)
    return figure(c)


def ex1_isotherme():
    c = [axe(0, 3.0, 0, 2.6, [r4(VB), r4(VA)], [1, 2], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.0,
             autres=r", xticklabels={$1{,}25$,$2{,}49$}")]
    c.append(aire_sous(iso1, VB, VA, f"{TRAVAIL}, fill opacity=0.3"))
    c.append(courbe(iso1, VB, VA, f"{VERT}, line width=1.4pt"))
    c.append(fleche_milieu(iso1, VB, VA, VERT, sens=-1))
    c.append(pnt(VA, 1))
    c.append(pnt(VB, 2))
    c.append(noeud(VA, 1, "$A$", "south west", fond=False))
    c.append(noeud(VB, 2, "$B$", "south west", fond=False))
    c.append(noeud(1.85, 0.5, r"$173$ J", "center", coul="otInk"))
    c += legende([(r"isotherme $PV = nRT_A$ ; l’aire orange vaut $nRT_A \ln 2 \approx 173$ J", VERT),
                  (r"compression : le gaz reçoit $W_{AB} \approx 173$ J et cède $173$ J", TRAVAIL)])
    return figure(c)


def ex1_isochore():
    c = [axe(0, 3.0, 0, 3.6, [r4(VB), r4(VA)], [1, 2, 3], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.2,
             autres=r", xticklabels={$1{,}25$,$2{,}49$}")]
    c.append(courbe(iso1, VB, VA, "otMuted, line width=1pt"))
    c.append(rf"  \draw[{CHAUD}, line width=1.5pt, {FL}] (axis cs:{r4(VB)},2) -- (axis cs:{r4(VB)},3);")
    c.append(pnt(VB, 2))
    c.append(pnt(VB, 3))
    c.append(noeud(VB, 2, "$B$", "north east", fond=False))
    c.append(noeud(VB, 3, "$C$", "south east", fond=False))
    c.append(noeud(VB, 2.5, r"$Q_{BC} \approx 312$ J", "west", coul=CHAUD))
    c += legende([(r"volume constant : $W_{BC} = 0$", TRAVAIL),
                  (r"$T$ : $300 \to 450$ K, $P$ : $2{,}0 \to 3{,}0$ bar ; $Q_{BC} = \Delta U_{BC}$", CHAUD)])
    return figure(c)


def ex1_isobare():
    c = [axe(0, 3.0, 0, 3.6, [r4(VB), r4(VA)], [1, 2, 3], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.2,
             autres=r", xticklabels={$1{,}25$,$2{,}49$}")]
    c.append(rf"  \fill[{TRAVAIL}, fill opacity=0.3] (axis cs:{r4(VB)},0) rectangle (axis cs:{r4(VA)},3);")
    c.append(courbe(iso1, VB, VA, "otMuted, line width=1pt"))
    c.append(rf"  \draw[otMuted, line width=1pt] (axis cs:{r4(VB)},2) -- (axis cs:{r4(VB)},3);")
    c.append(rf"  \draw[{NAVY}, line width=1.5pt, {FL}] (axis cs:{r4(VB)},3) -- (axis cs:{r4(VA)},3);")
    c.append(pnt(VB, 3))
    c.append(pnt(VA, 3))
    c.append(noeud(VB, 3, "$C$", "south east", fond=False))
    c.append(noeud(VA, 3, "$D$", "south west", fond=False))
    c.append(noeud(1.87, 0.7, r"$374$ J", "center"))
    c += legende([(r"aire du rectangle : $3{,}0$ bar $\times$ $1{,}247$ L $\approx 374$ J", TRAVAIL),
                  (r"détente : $W_{CD} \approx -374$ J, $Q_{CD} \approx 1\,309$ J", NAVY)])
    return figure(c)


def ex1_chemins():
    c = [axe(0, 3.0, 0, 3.6, [r4(VB), r4(VA)], [1, 2, 3], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.2,
             autres=r", xticklabels={$1{,}25$,$2{,}49$}")]
    c.append(courbe(iso1, VB, VA, f"{NAVY}, line width=1.3pt"))
    c.append(rf"  \draw[{NAVY}, line width=1.3pt] (axis cs:{r4(VB)},2) -- (axis cs:{r4(VB)},3) -- (axis cs:{r4(VA)},3);")
    c.append(rf"  \draw[{VERT}, line width=1.4pt, dash pattern=on 5pt off 3pt, {FL}] (axis cs:{r4(VA)},1) -- (axis cs:{r4(VA)},3);")
    for nom, v, p, ancre in (("A", VA, 1, "north west"), ("B", VB, 2, "east"), ("C", VB, 3, "south east"), ("D", VA, 3, "south west")):
        c.append(pnt(v, p))
        c.append(noeud(v, p, f"${nom}$", ancre, fond=False))
    c += legende([(r"chemin $ABCD$ : $W \approx -201$ J, $Q \approx 1\,448$ J", NAVY),
                  (r"chemin direct $AD$ (vert) : $W = 0$, $Q \approx 1\,247$ J", VERT),
                  (r"dans les deux cas : $\Delta U = nC_{V,m}(T_D - T_A) \approx 1\,247$ J", "otInk")])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 2 : compression adiabatique (Laplace)
# ---------------------------------------------------------------------------
V1L, V2L = L(EX2_V1), L(EX2_V1) / EX2_A


def adia2(v):
    return bar(EX2_P1) * (V1L / v) ** GAMMA


def iso2(v):
    return bar(EX2_P1) * V1L / v


def ex2_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    long1, h = 6.8, 1.1
    TIGE = 1.4     # tige rigide du piston : même longueur avant et après
    for y0, long_, titre in ((2.2, long1, r"avant : $V_1 = 0{,}50$ L, $P_1 = 1{,}0$ bar, $T_1 = 293$ K"),
                             (0, long1 / EX2_A, r"après : $V_2 = \dfrac{V_1}{16}$")):
        t.append(rf"\fill[otSky] (0,{y0}) rectangle ({long_:.4f},{y0 + h});")
        t.append(rf"\draw[otInk, line width=1.2pt] ({long1 + 0.9:.2f},{y0}) -- (0,{y0}) -- (0,{y0 + h}) -- ({long1 + 0.9:.2f},{y0 + h});")
        t.append(rf"\fill[otMuted] ({long_:.4f},{y0 + 0.04}) rectangle ({long_ + 0.22:.4f},{y0 + h - 0.04});")
        t.append(rf"\fill[otMuted] ({long_ + 0.22:.4f},{y0 + h / 2 - 0.08}) rectangle ({long_ + 0.22 + TIGE:.4f},{y0 + h / 2 + 0.08});")
        t.append(rf"\node[anchor=south west, text=otInk, font={TXT}, inner sep=0pt] at (0,{y0 + h + 0.15}) {{{titre}}};")
    t.append(rf"\node[anchor=center, text=otNavy, font={TXT}, inner sep=0pt] at (3.4,2.75) {{air}};")
    t.append(rf"\draw[{TRAVAIL}, line width=1.4pt, {FL}] ({long1 + 2.0:.2f},2.75) -- ({long1 + 2.0:.2f},0.55);")
    t.append(rf"\node[anchor=east, text={TRAVAIL}, font={PETIT}, inner sep=1pt, align=right] at ({long1 + 1.9:.2f},1.65) {{compression\\rapide}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex2_temperature():
    def temp(v):
        return EX2_T1 * (V1L / v) ** (GAMMA - 1)
    c = [axe(0, 0.56, 0, 1000, [r4(V2L), 0.25, 0.5], [293, 888], r"$V$ (L)", r"$T$ (K)", w=6.0, h=4.2,
             autres=r", xticklabels={$\frac{0{,}50}{16}$,$0{,}25$,$0{,}50$}")]
    c.append(courbe(temp, V2L, V1L, f"{NAVY}, line width=1.4pt"))
    c.append(fleche_milieu(temp, 0.2, 0.36, NAVY, sens=-1))
    c.append(pnt(V1L, EX2_T1))
    c.append(pnt(V2L, EX2_T2, CHAUD))
    c.append(rf"  \draw[guide] (axis cs:0,{r4(EX2_T2)}) -- (axis cs:{r4(V2L)},{r4(EX2_T2)});")
    c.append(noeud(V1L, EX2_T1, "$1$", "south", fond=False))
    c.append(noeud(V2L + 0.03, 860, r"$2$ : $888$ K, soit $615$ °C", "north west", coul=CHAUD, fond=False))
    c += legende([(r"$TV^{\gamma - 1} = $ constante : $T_2 = T_1 \times 16^{0{,}4} \approx 888$ K", NAVY),
                  (r"$PV^{\gamma} = $ constante : $P_2 = P_1 \times 16^{1{,}4} \approx 48{,}5$ bar", "otInk")])
    return figure(c)


def ex2_travail():
    c = [axe(0, 0.56, 0, 55, [r4(V2L), 0.25, 0.5], [16, 48.5], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.4,
             autres=r", xticklabels={$\frac{0{,}50}{16}$,$0{,}25$,$0{,}50$}, yticklabels={$16$,$48{,}5$}")]
    c.append(aire_sous(adia2, V2L, V1L, f"{TRAVAIL}, fill opacity=0.3", n=300))
    c.append(courbe(adia2, V2L, V1L, f"{NAVY}, line width=1.4pt", n=300))
    c.append(pnt(V1L, 1))
    c.append(pnt(V2L, bar(EX2_P2)))
    c.append(noeud(V1L, 1, "$1$", "south", fond=False))
    c.append(noeud(V2L, bar(EX2_P2), "$2$", "south west", fond=False))
    c.append(noeud(0.095, 3.8, r"$254$ J", "center", fond=False))
    c += legende([(r"aire orange sous l’adiabatique : $W = \Delta U \approx 254$ J", TRAVAIL),
                  (r"$W = \dfrac{P_2V_2 - P_1V_1}{\gamma - 1}$", "otInk")], pas=18)
    return figure(c)


def ex2_comparaison():
    c = [axe(0, 0.56, 0, 55, [r4(V2L), 0.25, 0.5], [16, 48.5], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.4,
             autres=r", xticklabels={$\frac{0{,}50}{16}$,$0{,}25$,$0{,}50$}, yticklabels={$16$,$48{,}5$}")]
    c.append(courbe(adia2, V2L, V1L, f"{NAVY}, line width=1.4pt", n=300))
    c.append(courbe(iso2, V2L, V1L, f"{VERT}, line width=1.4pt", n=300))
    c.append(pnt(V1L, 1))
    c.append(pnt(V2L, bar(EX2_P2), NAVY))
    c.append(pnt(V2L, EX2_A, VERT))
    c += legende([(r"en bleu, adiabatique : $W \approx 254$ J, $P_2 \approx 48{,}5$ bar", NAVY),
                  (r"en vert, isotherme : $W \approx 139$ J, $P_2 = 16$ bar", VERT),
                  (r"l’adiabatique est au-dessus : le gaz s’échauffe", "otInk")])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 3 : second principe, entropie créée
# ---------------------------------------------------------------------------
def lac(t, x0, x1, y_haut, y_bas):
    """Lac : surface légèrement ondulée (amplitude 0,06 cm), eau en bleu clair."""
    pts = [f"({x0 + (x1 - x0) * i / 60:.3f},{y_haut + 0.06 * sin(i * 0.9):.3f})" for i in range(61)]
    t.append(rf"\fill[otSky] ({x0},{y_bas}) -- " + " -- ".join(pts) + rf" -- ({x1},{y_bas}) -- cycle;")
    t.append(r"\draw[otNavy!70, line width=1pt] " + " -- ".join(pts) + ";")


def ex3_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    lac(t, 0, 8.4, 1.4, 0)
    t.append(r"\node[anchor=center, text=otNavy, font=\otRegular\fontsize{10}{12}\selectfont, inner sep=0pt] at (4.2,0.65) {lac à $10$ °C, soit $T_0 = 283$ K};")
    t.append(r"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=1pt] (1.2,2.6) rectangle (2.4,3.5);")
    t.append(r"\node[anchor=center, text=otInk, font=\otRegular\fontsize{9}{11}\selectfont, inner sep=0pt] at (1.8,3.05) {cuivre};")
    t.append(rf"\draw[otMuted, line width=1pt, dash pattern=on 3pt off 2pt, {FL}] (1.8,2.5) -- (1.8,1.6);")
    t.append(r"\node[anchor=west, text=otInk, font=\otRegular\fontsize{10}{12}\selectfont, inner sep=0pt, align=left] at (2.8,3.05) "
             r"{$m = 0{,}50$ kg, $c = 385$ J·kg$^{-1}$·K$^{-1}$\\à $100$ °C, soit $T_i = 373$ K};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex3_chaleur():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\filldraw[fill=otOrange!40, draw=otOrange!80!black, line width=1pt, rounded corners=3pt] (0,0) rectangle (3.0,1.6);")
    t.append(r"\node[anchor=center, text=otInk, font=\otRegular\fontsize{10}{12}\selectfont, align=center, inner sep=0pt] at (1.5,0.8) {cuivre\\$373 \to 283$ K};")
    t.append(r"\filldraw[fill=otSky, draw=otNavy!70, line width=1pt, rounded corners=3pt] (5.6,0) rectangle (8.6,1.6);")
    t.append(r"\node[anchor=center, text=otNavy, font=\otRegular\fontsize{10}{12}\selectfont, align=center, inner sep=0pt] at (7.1,0.8) {lac\\$T_0 = 283$ K};")
    t.append(rf"\draw[{CHAUD}, line width=3.2pt, -{{Stealth[length=4mm, width=6mm]}}] (3.15,0.8) -- (5.45,0.8);")
    t.append(rf"\node[anchor=south, text={CHAUD}, font=\otRegular\fontsize{{10}}{{12}}\selectfont, inner sep=2pt] at (4.3,0.95) {{$17{{,}}3$ kJ}};")
    t.append(r"\node[anchor=north west, text=otInk, font=\otRegular\fontsize{10}{12}\selectfont, inner sep=0pt] at (0,-0.35) "
             r"{$Q = mc\,(T_0 - T_i) = 192{,}5 \times (-90) \approx -17{,}3$ kJ};")
    t.append(r"\node[anchor=north west, text=otMuted, font=\otRegular\fontsize{9}{11}\selectfont, inner sep=0pt] at (0,-0.95) "
             r"{lac très grand : sa température reste $283$ K};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def c_sur_t(tk):
    return EX3_CAP / tk


def ex3_entropie(rectangle=False):
    c = [axe(260, 395, 0, 0.85, [283, 373], [0.5], r"$T$ (K)", r"$\frac{C}{T}$ (J/K$^2$)", w=6.0, h=4.2,
             autres=r", yticklabels={$0{,}5$}, axis lines=left, axis x line shift=0")]
    if rectangle:
        c.append(rf"  \fill[{TRAVAIL}, fill opacity=0.35] (axis cs:283,{r4(c_sur_t(283))}) -- "
                 + " -- ".join(f"(axis cs:{283 + 90 * i / 120:.4f},{c_sur_t(283 + 90 * i / 120):.5f})" for i in range(121))
                 + rf" -- (axis cs:373,{r4(c_sur_t(283))}) -- cycle;")
        c.append(aire_sous(c_sur_t, 283, 373, f"{NAVY}, fill opacity=0.18"))
        c.append(rf"  \draw[{CHAUD}, line width=1.2pt] (axis cs:283,{r4(c_sur_t(283))}) -- (axis cs:373,{r4(c_sur_t(283))});")
        c.append(noeud(380, c_sur_t(283), r"$\frac{C}{T_0}$", "west", coul=CHAUD))
        c.append(noeud(345, 0.635, r"$8{,}06$", "center", coul=TRAVAIL))
        c += legende([(r"rectangle rouge : $\frac{|Q|}{T_0} \approx 61{,}22$ J/K ; aire bleue : $|\Delta S| \approx 53{,}16$ J/K", "otInk"),
                      (r"l’écart orange est l’entropie créée : $S_c \approx 8{,}06$ J/K", TRAVAIL)], decale=22, pas=22)
    else:
        c.append(aire_sous(c_sur_t, 283, 373, f"{NAVY}, fill opacity=0.25"))
        c += legende([(r"$\Delta S = \int_{T_i}^{T_0} \frac{C\,\mathrm{d}T}{T} = C \ln\frac{T_0}{T_i} \approx -53{,}16$ J/K", NAVY),
                      (r"l’aire bleue vaut $53{,}16$ J/K ; on la parcourt de $373$ à $283$ K", "otInk")], decale=22, pas=19)
    c.append(courbe(c_sur_t, 270, 390, f"{NAVY}, line width=1.3pt"))
    c.append(noeud(392, c_sur_t(390), r"$\frac{C}{T}$", "south", coul=NAVY, fond=False))
    c.append(noeud(330, 0.2, r"$53{,}16$", "center", coul=NAVY))
    return figure(c)


def ex3_paliers():
    vals = [ex3_s_creee(k) for k in EX3_N]
    coords = " ".join(f"({k},{v:.4f})" for k, v in zip(range(len(EX3_N)), vals))
    lab = ",".join(str(k) for k in EX3_N)
    t = [r"\begin{tikzpicture}",
         rf"\begin{{axis}}[otBarres, ymajorgrids=false, width=6.0cm, height=4.0cm, ymax=9.5, ytick={{0,2,...,8}}, xtick={{0,...,{len(EX3_N) - 1}}}, xticklabels={{{lab}}},"
         r" xlabel={nombre de lacs successifs}, ylabel={$S_c$ (J/K)}, enlarge x limits=0.14,"
         r" nodes near coords, nodes near coords style={font=\otRegular\fontsize{8.5}{10}\selectfont, text=otInk, /pgf/number format/fixed, /pgf/number format/precision=2, /pgf/number format/fixed zerofill, /pgf/number format/use comma}]",
         rf"\addplot[fill={TRAVAIL}!60, draw={TRAVAIL}] coordinates {{{coords}}};",
         r"\end{axis}"]
    t.append(r"\node[anchor=north, text=otInk, font=\otRegular\fontsize{10}{12}\selectfont, inner sep=0pt, align=center] at (3.0,-1.15) "
             r"{plus il y a de lacs, plus on s’approche\\d’une transformation réversible : $S_c \to 0$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : cycle de Beau de Rochas
# ---------------------------------------------------------------------------
W1L, W2L = L(EX4_V1), L(EX4_V2)


def adia_haut(v):          # 3 → 4
    return bar(EX4_P3) * (W2L / v) ** GAMMA


def adia_bas(v):           # 1 → 2
    return bar(EX4_P1) * (W1L / v) ** GAMMA


def cycle_pv(c, couleurs=True):
    c.append(courbe(adia_bas, W2L, W1L, f"{NAVY}, line width=1.3pt", n=300))
    c.append(courbe(adia_haut, W2L, W1L, f"{NAVY}, line width=1.3pt", n=300))
    c.append(rf"  \draw[{CHAUD if couleurs else NAVY}, line width=1.5pt, {FL}] (axis cs:{r4(W2L)},{r4(bar(EX4_P2))}) -- (axis cs:{r4(W2L)},{r4(bar(EX4_P3))});")
    c.append(rf"  \draw[{FROID if couleurs else NAVY}, line width=1.5pt, {FL}] (axis cs:{r4(W1L)},{r4(bar(EX4_P4))}) -- (axis cs:{r4(W1L)},{r4(bar(EX4_P1))});")
    c.append(fleche_milieu(adia_bas, 0.2, 0.3, NAVY, sens=-1))
    c.append(fleche_milieu(adia_haut, 0.2, 0.3, NAVY, sens=1))


def ex4_enonce():
    c = [axe(0, 0.6, 0, 66, [r4(W2L), r4(W1L)], [], r"$V$", r"$P$", w=6.0, h=4.4,
             autres=r", xticklabels={$\frac{V_1}{9}$,$V_1$}")]
    cycle_pv(c, couleurs=False)
    for nom, v, p, ancre in (("2", W2L, bar(EX4_P2), "east"), ("3", W2L, bar(EX4_P3), "south west")):
        c.append(pnt(v, p))
        c.append(noeud(v, p, f"${nom}$", ancre, fond=False))
    c.append(pnt(W1L, bar(EX4_P1)))
    c.append(pnt(W1L, bar(EX4_P4)))
    c += rappel(W1L, bar(EX4_P4), W1L + 0.04, 15, "$4$")
    c += rappel(W1L, bar(EX4_P1), W1L + 0.04, 7, "$1$")
    c += legende([(r"$1 \to 2$ : compression adiabatique réversible", "otInk"),
                  (r"$2 \to 3$ : combustion, à volume constant", "otInk"),
                  (r"$3 \to 4$ : détente adiabatique réversible", "otInk"),
                  (r"$4 \to 1$ : échappement, à volume constant", "otInk")], decale=26)
    return figure(c)


def ex4_temperatures():
    c = [axe(0, 0.6, 0, 66, [r4(W2L), 0.25, r4(W1L)], [r4(bar(EX4_P2)), 60], r"$V$ (L)", r"$P$ (bar)", w=6.0, h=4.4,
             autres=r", xticklabels={$0{,}056$,$0{,}25$,$0{,}50$}, yticklabels={$21{,}7$,$60$}")]
    cycle_pv(c)
    for v, p, nom in ((W2L, bar(EX4_P2), "2"), (W2L, bar(EX4_P3), "3")):
        c.append(pnt(v, p))
        c.append(noeud(v, p, f"${nom}$", "south east", fond=False))
    c.append(pnt(W1L, bar(EX4_P1)))
    c.append(pnt(W1L, bar(EX4_P4)))
    c += rappel(W1L, bar(EX4_P4), W1L + 0.04, 15, "$4$")
    c += rappel(W1L, bar(EX4_P1), W1L + 0.04, 7, "$1$")
    c += legende([(r"$T_1 = 300$ K, $T_2 \approx 722$ K, $T_3 = 2\,000$ K, $T_4 \approx 830$ K", "otInk"),
                  (r"$T_2 = T_1 \times 9^{0{,}4}$ et $T_4 = T_3 \times 9^{-0{,}4}$ (Laplace)", NAVY),
                  (r"combustion en rouge, échappement en bleu clair", "otMuted")])
    return figure(c)


def ex4_bilan():
    """Flèches d'énergie de largeur proportionnelle aux énergies (0,0045 cm par joule) : Q23 = |W| + |Q41|."""
    k = 0.0045
    hq, hf, hw = EX4_Q23 * k, -EX4_Q41 * k, -EX4_W * k
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    # chaleur reçue (rouge), qui entre par la gauche
    t.append(rf"\fill[{CHAUD}!80] (0.5,0) rectangle (2.72,{hq:.4f});")
    t.append(rf"\fill[{CHAUD}!80] (2.72,-0.2) -- (2.72,{hq + 0.2:.4f}) -- (2.98,{hq / 2:.4f}) -- cycle;")
    # moteur
    t.append(rf"\filldraw[fill=otSky, draw=otNavy, line width=1.1pt, rounded corners=4pt] (3.0,-0.3) rectangle (5.0,{hq + 0.3:.4f});")
    t.append(rf"\node[anchor=center, text=otNavy, font={GRAS}, inner sep=0pt] at (4.0,{hq / 2:.4f}) {{moteur}};")
    # chaleur cédée (bleu), en haut à droite : même hauteur que le haut de la flèche rouge
    t.append(rf"\fill[{FROID}] (5.0,{hw:.4f}) rectangle (6.9,{hq:.4f});")
    t.append(rf"\fill[{FROID}] (6.9,{hw - 0.2:.4f}) -- (6.9,{hq + 0.2:.4f}) -- (7.16,{(hw + hq) / 2:.4f}) -- cycle;")
    # travail fourni (orange), vers le bas
    t.append(rf"\fill[{TRAVAIL}] (3.3,-0.3) rectangle ({3.3 + hw:.4f},-1.55);")
    t.append(rf"\fill[{TRAVAIL}] (3.1,-1.55) -- ({3.5 + hw:.4f},-1.55) -- ({3.3 + hw / 2:.4f},-1.81) -- cycle;")
    t.append(rf"\node[anchor=south, text={CHAUD}, font={TXT}, align=center, inner sep=0pt] at (1.6,{hq + 0.35:.4f}) {{combustion\\$Q_{{23}} \approx 532$ J}};")
    t.append(rf"\node[anchor=south, text=otNavy, font={TXT}, align=center, inner sep=0pt] at (6.0,{hq + 0.35:.4f}) {{échappement\\$|Q_{{41}}| \approx 221$ J}};")
    t.append(rf"\node[anchor=west, text={TRAVAIL}, font={TXT}, align=left, inner sep=0pt] at ({3.3 + hw + 0.35:.4f},-1.05) {{travail fourni\\$|W| \approx 311$ J}};")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center, inner sep=0pt] at (3.8,-2.1) "
             r"{largeur de chaque flèche proportionnelle à l’énergie :\\$532 \approx 311 + 221$ (en joules)};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_rendement():
    c = [axe(0, 21, 0, 0.8, [5, 9, 15, 20], [0.2, 0.4, 0.585], r"$a$", r"$\eta$", w=6.0, h=4.0,
             autres=r", yticklabels={$0{,}2$,$0{,}4$,$0{,}585$}")]
    c.append(courbe(lambda a: 1 - a ** (1 - GAMMA), 1, 20, f"{NAVY}, line width=1.4pt"))
    c.append(r"  \guides{9}{0.5848}")
    c.append(pnt(9, EX4_ETA, CHAUD))
    c.append(noeud(9, EX4_ETA, r"$a = 9$ : $\eta \approx 58{,}5\,\%$", "south east", coul=CHAUD))
    c += legende([(r"$\eta = 1 - a^{1 - \gamma}$ augmente avec le taux de compression $a$", NAVY)])
    return figure(c)


def ex4_ts():
    s3 = EX4_DS
    nc = EX4_N * CV

    def haut(s):
        return EX4_T2 * exp(s / nc)

    def bas(s):
        return EX4_T1 * exp(s / nc)
    c = [axe(-0.3, 0.55, 0, 2250, [0, 0.2, 0.42], [300, 1000, 2000], r"$S - S_1$ (J/K)", r"$T$ (K)", w=6.0, h=4.6,
             autres=r", xticklabels={$0$,$0{,}2$,$0{,}42$}, yticklabels={$300$,$1\,000$,$2\,000$}, axis lines=left")]
    c.append(rf"  \draw[{CHAUD}, line width=1pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,300) rectangle (axis cs:{r4(s3)},2000);")
    poly = " -- ".join(f"(axis cs:{s3 * i / 80:.5f},{haut(s3 * i / 80):.3f})" for i in range(81))
    poly2 = " -- ".join(f"(axis cs:{s3 * (80 - i) / 80:.5f},{bas(s3 * (80 - i) / 80):.3f})" for i in range(81))
    c.append(rf"  \fill[{TRAVAIL}, fill opacity=0.35] {poly} -- {poly2} -- cycle;")
    c.append(courbe(haut, 0, s3, f"{NAVY}, line width=1.4pt"))
    c.append(courbe(bas, 0, s3, f"{NAVY}, line width=1.4pt"))
    c.append(rf"  \draw[{NAVY}, line width=1.4pt] (axis cs:0,300) -- (axis cs:0,{r4(EX4_T2)});")
    c.append(rf"  \draw[{NAVY}, line width=1.4pt] (axis cs:{r4(s3)},{r4(EX4_T4)}) -- (axis cs:{r4(s3)},2000);")
    for s, tk, texte, ancre in ((0, 300, r"$1$ : $300$ K", "north west"), (0, EX4_T2, r"$2$ : $722$ K", "east"),
                                (s3, 2000, r"$3$ : $2\,000$ K", "south"), (s3, EX4_T4, r"$4$ : $830$ K", "west")):
        c.append(pnt(s, tk))
        c.append(noeud(s, tk, texte, ancre, fond=False))
    c.append(noeud(0.25, 800, r"$311$ J", "center", coul=TRAVAIL, fond=False))
    c += legende([(r"aire orange : travail du cycle, $|W| \approx 311$ J", TRAVAIL),
                  (r"rectangle de Carnot entre $300$ et $2\,000$ K : $721$ J", CHAUD)])
    return figure(c)


# ---------------------------------------------------------------------------
# Carte
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Thermodynamique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Supérieur};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Premier principe", "Loi de Laplace", "Entropie créée", "Cycle moteur"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit cycle de Beau de Rochas à l'échelle (V de 0,056 à 0,50 L, P jusqu'à 60 bar)
    x0, y0, sx, sy = 6.0, 0.55, 4.4, 0.05

    def pt(v, p):
        return f"({x0 + sx * v:.3f},{y0 + sy * p:.3f})"
    vs = [W2L + (W1L - W2L) * i / 60 for i in range(61)]
    bas_ = " -- ".join(pt(v, adia_bas(v)) for v in vs)
    haut_ = " -- ".join(pt(v, adia_haut(v)) for v in reversed(vs))
    t.append(rf"\fill[otOrange, fill opacity=0.25] {bas_} -- {haut_} -- cycle;")
    t.append(rf"\draw[otNavy, line width=1.4pt, line join=round] {bas_} -- {haut_} -- cycle;")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({x0 - 0.1:.2f},{y0:.2f}) -- ({x0 + 2.45:.2f},{y0:.2f});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({x0:.2f},{y0 - 0.1:.2f}) -- ({x0:.2f},{y0 + 3.3:.2f});")
    t.append(rf"\node[anchor=west, text=otMuted, inner sep=1pt] at ({x0 + 2.45:.2f},{y0:.2f}) {{$V$}};")
    t.append(rf"\node[anchor=south, text=otMuted, inner sep=1pt] at ({x0:.2f},{y0 + 3.3:.2f}) {{$P$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "cycle-isotherme-isochore-isobare-d-un-gaz-parfait-diagramme-de-clapeyron": ex1_enonce(),
    "compression-isotherme-travail-recu-173-j-aire-sous-la-courbe": ex1_isotherme(),
    "chauffage-isochore-travail-nul-chaleur-recue-312-j": ex1_isochore(),
    "detente-isobare-travail-aire-du-rectangle-374-j": ex1_isobare(),
    "energie-interne-fonction-d-etat-deux-chemins-de-a-a-d": ex1_chemins(),
    "compression-rapide-de-l-air-dans-un-cylindre-de-moteur-diesel": ex2_enonce(),
    "loi-de-laplace-temperature-pendant-la-compression-888-k": ex2_temperature(),
    "travail-de-compression-adiabatique-aire-sous-la-courbe-254-j": ex2_travail(),
    "adiabatique-et-isotherme-comparees-254-j-et-139-j": ex2_comparaison(),
    "bloc-de-cuivre-chaud-plonge-dans-un-lac-thermostat": ex3_enonce(),
    "chaleur-cedee-par-le-cuivre-au-lac-17-3-kj": ex3_chaleur(),
    "variation-d-entropie-du-cuivre-aire-sous-c-sur-t": ex3_entropie(),
    "entropie-creee-ecart-entre-entropie-echangee-et-variation": ex3_entropie(rectangle=True),
    "entropie-creee-selon-le-nombre-de-lacs-successifs": ex3_paliers(),
    "cycle-de-beau-de-rochas-moteur-a-essence-diagramme-p-v": ex4_enonce(),
    "temperatures-du-cycle-de-beau-de-rochas-300-722-2000-830-k": ex4_temperatures(),
    "bilan-energetique-du-moteur-chaleur-recue-cedee-et-travail": ex4_bilan(),
    "rendement-du-cycle-de-beau-de-rochas-selon-le-taux-de-compression": ex4_rendement(),
    "diagramme-entropique-t-s-du-cycle-et-rectangle-de-carnot": ex4_ts(),
    "carte-exercices-thermodynamique-premier-et-second-principe": carte(),
}
