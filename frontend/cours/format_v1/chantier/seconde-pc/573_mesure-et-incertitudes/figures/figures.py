# -*- coding: utf-8 -*-
"""Figures de la notion « Mesure et incertitudes » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Toutes les séries de mesures sont définies ici une seule fois : histogrammes, nuages de points, moyennes, écarts-types et
intervalles sont calculés à partir de ces listes (la vérification du texte relit les mêmes listes).
Données différentes de celles du chapitre de Première (498) : situations et valeurs nouvelles.
"""
from math import sqrt, floor
import statistics as st

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  cote/.style={otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  fil/.style={otInk!80,line width=0.6pt},
}
"""

FIGURES = {}


def fr(x, nd=2):
    return f"{x + (1e-12 if x >= 0 else -1e-12):.{nd}f}".replace(".", "{,}")


def stats(v):
    m = st.mean(v)
    s = st.stdev(v)
    return m, s, s / sqrt(len(v))


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


# ====================================================================== séries de mesures (source unique)
MAIN = [0.62, 0.66, 0.65, 0.68, 0.63, 0.64, 0.66, 0.70, 0.64, 0.65, 0.61, 0.66]       # cours : chute, chronomètre à la main (s)
CAPTEUR = [0.639, 0.638, 0.640, 0.639, 0.638, 0.639, 0.640, 0.639, 0.638, 0.639, 0.640, 0.639]   # cours : capteur (s)
REF_C = 0.639                     # cours : valeur de référence (mesure au capteur)
RES_C = [("élève A", 0.650, 0.007), ("élève B", 0.718, 0.004)]   # cours : deux résultats comparés à la référence
DESCENTE = [1.24, 1.26, 1.25, 1.25, 1.23, 1.27, 1.25, 1.25]                          # ex1 (s)
REACTION = [212, 245, 228, 236, 219, 252, 230, 224, 241, 233, 208, 238, 226, 231, 247, 222, 235, 229, 216, 239]  # ex2 (ms)
EBUL = [99.6, 100.1, 99.8, 99.9, 100.2, 99.7, 100.0, 99.9]                           # ex4 (°C)
MANU = [1.42, 1.31, 1.38, 1.47, 1.35, 1.40, 1.29, 1.44, 1.37, 1.36]                  # ex5 chronomètre (s)
VIDEO = [1.38, 1.39, 1.37, 1.38, 1.39, 1.38, 1.37, 1.38, 1.39, 1.38]                 # ex5 vidéo (s)
RAMETTE = [50.0, 49.5, 50.5, 50.0, 51.0, 49.5, 50.0, 50.5, 49.0, 50.0]               # ex6 (mm)
N_FEUILLES = 500
FILTRE = [1.12, 1.18, 1.09, 1.16]                                                    # ex7 (s)
SIG_FILTRE = 0.040                                                                   # ex7 : écart-type admis
D_SON = 1.50                                                                         # ex8 (m)
DT_SON = [4.41, 4.35, 4.38, 4.46, 4.32, 4.39, 4.43, 4.36]                            # ex8 (ms)
V_SON = [round(D_SON / (dt * 1e-3), 1) for dt in DT_SON]                             # ex8 (m/s), arrondies au dixième
REF_SON = 343
SERUM = [("groupe 1", 8.9, 0.1), ("groupe 2", 9.6, 0.1), ("groupe 3", 8.6, 0.4)]     # ex9 (g/L)
REF_SERUM = 9.0
CELL = [0.82, 0.85, 0.83, 0.85, 0.84, 0.86, 0.84, 0.85, 0.83, 0.84, 0.85, 0.84]      # ex10 (s)
RHO = [7.78, 7.92, 7.85, 7.81, 7.88, 7.90, 7.83, 7.86]                               # ex11 (g/cm³)
M11, V11A, V11B = 93.36, 50.0, 62.0                                                  # ex11 groupe 1 : g, mL, mL
PIP = [9.98, 10.01, 9.99, 10.00, 10.02, 9.99, 10.00, 10.01, 9.98, 10.00]             # ex12 pipette (mL)
EPR = [9.8, 10.3, 10.1, 9.7, 10.2, 9.9, 10.4, 9.8, 10.0, 10.1]                       # ex12 éprouvette (mL)


# ====================================================================== légende commune (pastilles à gauche du texte)
def legende(items, x0, y0, dy=0.42):
    """items : liste de (type, texte) avec type 'moy' (trait orange), 'sig' (bande claire), 'u' (bande foncée),
    'ref' (tirets rouges), 'pt' (point bleu), 'barre' (trait bleu ± u), 'deux' (bande ± 2u)."""
    s = ""
    for i, (t, txt) in enumerate(items):
        y = y0 - dy * i
        if t == "moy":
            s += f"\\draw[otOrange!80!black,line width=1.2pt] ({x0 + 0.15:.3f},{y - 0.15:.3f}) -- ({x0 + 0.15:.3f},{y + 0.15:.3f});\n"
        elif t == "sig":
            s += f"\\fill[otOrange!22] ({x0:.3f},{y - 0.13:.3f}) rectangle ({x0 + 0.3:.3f},{y + 0.13:.3f});\n"
        elif t == "u":
            s += f"\\fill[otOrange!60] ({x0:.3f},{y - 0.13:.3f}) rectangle ({x0 + 0.3:.3f},{y + 0.13:.3f});\n"
        elif t == "deux":
            s += f"\\fill[otOrange!25] ({x0:.3f},{y - 0.13:.3f}) rectangle ({x0 + 0.3:.3f},{y + 0.13:.3f});\n"
        elif t == "ref":
            s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({x0 + 0.15:.3f},{y - 0.17:.3f}) -- ({x0 + 0.15:.3f},{y + 0.17:.3f});\n"
        elif t == "pt":
            s += f"\\fill[otNavy] ({x0 + 0.15:.3f},{y:.3f}) circle (0.065);\n"
        elif t == "barre":
            s += (f"\\draw[otNavy,line width=1.2pt] ({x0:.3f},{y:.3f}) -- ({x0 + 0.3:.3f},{y:.3f});\n"
                  f"\\draw[otNavy,line width=1.2pt] ({x0:.3f},{y - 0.09:.3f}) -- ({x0:.3f},{y + 0.09:.3f}) ({x0 + 0.3:.3f},{y - 0.09:.3f}) -- ({x0 + 0.3:.3f},{y + 0.09:.3f});\n")
        s += f"\\node[legG,anchor=west] at ({x0 + 0.42:.3f},{y:.3f}) {{{txt}}};\n"
    return s


# ====================================================================== nuage de points sur un axe
def decal_titre(v_dernier, nd):
    """Écart entre la fin de l'axe et le titre : la moitié de la dernière graduation, plus une marge."""
    return 0.14 + 0.095 * len(fr(v_dernier, nd).replace("{,}", ","))


def axe_points(series, vmin, vmax, larg=6.4, pas_grad=0.01, nd=2, titre="", moyennes=False, sigma=False, incert=False,
               refs=(), note=None, pile=None, etendue=False, ecart=1.35, leg=None, xleg=-0.4):
    """series : liste de (nom, valeurs) ; une ligne par série ; valeurs égales (à pile près) empilées.
    sigma : bande de la moyenne − σ à la moyenne + σ ; incert : bande plus foncée de la moyenne − u à la moyenne + u.
    refs : liste de (valeur, texte) tracées en tirets rouges sur toute la hauteur."""
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    s = "\\begin{tikzpicture}\n"
    nl = len(series)
    hauts = []
    for i, (nom, val) in enumerate(series):
        y = -ecart * i
        m, sd, u = stats(val)
        cpt = {}
        for v in val:
            k = round(v / pile) if pile else round(v, 6)
            cpt[k] = cpt.get(k, 0) + 1
        h = 0.12 + 0.16 * (max(cpt.values()) - 1) + 0.2
        hauts.append(h)
        if sigma:
            s += f"\\fill[otOrange!22] ({X(m - sd):.3f},{y:.3f}) rectangle ({X(m + sd):.3f},{y + h:.3f});\n"
        if incert:
            s += f"\\fill[otOrange!60] ({X(m - u):.3f},{y:.3f}) rectangle ({X(m + u):.3f},{y + h:.3f});\n"
        s += f"\\draw[otInk!70,line width=0.6pt] (0,{y:.3f}) -- ({larg},{y:.3f});\n"
        if nom:
            s += f"\\node[leg,anchor=east] at (-0.2,{y + 0.1:.3f}) {{{nom}}};\n"
        vus = {}
        for v in val:
            k = round(v / pile) if pile else round(v, 6)
            vus[k] = vus.get(k, 0) + 1
            s += f"\\fill[otNavy] ({X(v):.3f},{y + 0.12 + 0.16 * (vus[k] - 1):.3f}) circle (0.065);\n"
        if moyennes:
            s += f"\\draw[otOrange!80!black,line width=1.2pt] ({X(m):.3f},{y - 0.1:.3f}) -- ({X(m):.3f},{y + h + 0.05:.3f});\n"
        if etendue:
            yc = y + h + 0.3
            s += f"\\draw[cote] ({X(min(val)):.3f},{yc:.3f}) -- ({X(max(val)):.3f},{yc:.3f});\n"
            s += f"\\node[leg,anchor=south] at ({X((min(val) + max(val)) / 2):.3f},{yc + 0.04:.3f}) {{étendue}};\n"
    yb = -ecart * (nl - 1)
    v = vmin
    while v <= vmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.3f},{yb:.3f}) -- ({X(v):.3f},{yb - 0.08:.3f});\n\\node[leg,anchor=north] at ({X(v):.3f},{yb - 0.1:.3f}) {{${fr(v, nd)}$}};\n"
        v += pas_grad
    s += f"\\node[leg,anchor=north west] at ({larg + decal_titre(v - pas_grad, nd):.3f},{yb - 0.1:.3f}) {{{titre}}};\n"
    top = hauts[0] + (0.85 if etendue else 0.25)
    for (vr, nom) in refs:
        s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(vr):.3f},{yb - 0.05:.3f}) -- ({X(vr):.3f},{top:.3f});\n"
        s += f"\\node[legR,anchor=south] at ({X(vr):.3f},{top + 0.02:.3f}) {{{nom}}};\n"
    yl = yb - 0.85
    if note:
        s += f"\\node[legG,anchor=north west,align=left] at ({xleg:.3f},{yl + 0.2:.3f}) {{{note}}};\n"
        yl -= 0.45 * (note.count("\\\\") + 1) + 0.15
    if leg:
        s += legende(leg, xleg, yl)
    return s + "\\end{tikzpicture}"


# ====================================================================== histogramme à classes [a ; a + pas[
def classe(v, a, pas):
    return int(floor((v - a) / pas + 1e-9))


def effectifs(valeurs, a, pas, nb):
    cpt = [0] * nb
    for v in valeurs:
        k = classe(v, a, pas)
        assert 0 <= k < nb, (v, a, pas, nb)
        cpt[k] += 1
    return cpt


def histo(valeurs, a, pas, nb, larg=6.0, h=0.5, titre_x="", nd=2, moyenne=False, sigma=False, surligner=(),
          leg=None, refs=(), xleg=-0.3, etiq=False):
    cpt = effectifs(valeurs, a, pas, nb)
    dx = larg / nb
    X = lambda v: 0.3 + (v - a) / pas * dx
    hmax = max(cpt)
    m, sd, u = stats(valeurs)
    haut = (hmax + 0.4) * h
    s = "\\begin{tikzpicture}\n"
    if sigma:
        s += f"\\fill[otOrange!22] ({X(m - sd):.3f},0) rectangle ({X(m + sd):.3f},{haut:.3f});\n"
    for k, n in enumerate(cpt):
        if n:
            col = "otOrange!65" if k in surligner else "otNavy!40"
            s += f"\\filldraw[fill={col},draw=white,line width=1.2pt] ({X(a + k * pas):.3f},0) rectangle ({X(a + (k + 1) * pas):.3f},{n * h:.3f});\n"
            if etiq:
                s += f"\\node[legO,anchor=south] at ({X(a + (k + 0.5) * pas):.3f},{n * h + 0.02:.3f}) {{{n}}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({0.3 + larg + 0.5:.3f},0);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{(hmax + 1) * h:.3f});\n"
    for j in range(1, hmax + 1):
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.07,{j * h:.3f}) -- (0,{j * h:.3f});\n\\node[leg,anchor=east] at (-0.08,{j * h:.3f}) {{{j}}};\n"
    s += f"\\node[leg,anchor=west] at (0.1,{(hmax + 1) * h:.3f}) {{effectif}};\n"
    for k in range(nb + 1):
        g = a + k * pas
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(g):.3f},0) -- ({X(g):.3f},-0.07);\n\\node[leg,anchor=north] at ({X(g):.3f},-0.08) {{${fr(g, nd)}$}};\n"
    s += f"\\node[leg,anchor=north] at ({0.3 + larg + 0.45:.3f},-0.5) {{{titre_x}}};\n"
    if moyenne:
        s += f"\\draw[otOrange!80!black,line width=1.3pt] ({X(m):.3f},0) -- ({X(m):.3f},{haut:.3f});\n"
    for (vr, nom) in refs:
        s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(vr):.3f},0) -- ({X(vr):.3f},{haut + 0.35:.3f});\n"
        s += f"\\node[legR,anchor=south] at ({X(vr):.3f},{haut + 0.37:.3f}) {{{nom}}};\n"
    if leg:
        s += legende(leg, xleg, -1.25)
    return s + "\\end{tikzpicture}"


# ====================================================================== résultats « valeur ± u » et référence
def resultats(lignes, vmin, vmax, pas_grad, nd, titre, ref=None, ref_nom="", deux=False, larg=6.0, vides=False, leg=None,
              xleg=-1.6):
    """lignes : (nom, x, u). deux : bande de x − 2u à x + 2u. vides : lignes sans résultat (énoncé à compléter)."""
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    s = "\\begin{tikzpicture}\n"
    for i, (nom, x, u) in enumerate(lignes):
        y = -0.8 * i
        s += f"\\draw[otInk!30,line width=0.4pt,dash pattern=on 1pt off 1.5pt] (0,{y:.3f}) -- ({larg},{y:.3f});\n"
        s += f"\\node[leg,anchor=east] at (-0.15,{y:.3f}) {{{nom}}};\n"
        if vides:
            continue
        if deux:
            s += f"\\fill[otOrange!25] ({X(x - 2 * u):.3f},{y - 0.17:.3f}) rectangle ({X(x + 2 * u):.3f},{y + 0.17:.3f});\n"
        s += f"\\draw[otNavy,line width=1.2pt] ({X(x - u):.3f},{y:.3f}) -- ({X(x + u):.3f},{y:.3f});\n"
        s += (f"\\draw[otNavy,line width=1.2pt] ({X(x - u):.3f},{y - 0.1:.3f}) -- ({X(x - u):.3f},{y + 0.1:.3f}) "
              f"({X(x + u):.3f},{y - 0.1:.3f}) -- ({X(x + u):.3f},{y + 0.1:.3f});\n")
        s += f"\\fill[otNavy] ({X(x):.3f},{y:.3f}) circle (0.075);\n"
    yb = -0.8 * (len(lignes) - 1) - 0.5
    if ref is not None:
        s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(ref):.3f},{yb:.3f}) -- ({X(ref):.3f},0.45);\n"
        s += f"\\node[legR,anchor=south] at ({X(ref):.3f},0.47) {{{ref_nom}}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,{yb:.3f}) -- ({larg},{yb:.3f});\n"
    v = vmin
    while v <= vmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.3f},{yb:.3f}) -- ({X(v):.3f},{yb - 0.08:.3f});\n\\node[leg,anchor=north] at ({X(v):.3f},{yb - 0.1:.3f}) {{${fr(v, nd)}$}};\n"
        v += pas_grad
    s += f"\\node[leg,anchor=north west] at ({larg + decal_titre(v - pas_grad, nd):.3f},{yb - 0.1:.3f}) {{{titre}}};\n"
    if leg:
        s += legende(leg, xleg, yb - 0.85)
    return s + "\\end{tikzpicture}"


# ====================================================================== tableur
def tableur(cols, n, cells, fusion=(), titre=None):
    """cols : liste de (lettre, largeur cm) ; n lignes ; cells : {(j, i): texte} (j colonne 0.., i ligne 1..) ;
    fusion : {(j, i)} cellules dont le texte déborde sur la cellule j + 1 (trait vertical entre j et j + 1 retiré)."""
    hl, wnum = 0.46, 0.5
    xs = [wnum]
    for _, w in cols:
        xs.append(xs[-1] + w)
    W = xs[-1]
    H = hl * (n + 1)
    s = "\\begin{tikzpicture}\n"
    # traits horizontaux
    for i in range(n + 2):
        s += f"\\draw[otInk!35,line width=0.4pt] (0,{-hl * i:.3f}) -- ({W:.3f},{-hl * i:.3f});\n"
    # traits verticaux, ligne par ligne (pour retirer ceux recouverts par un texte qui déborde)
    for jx, x in enumerate(xs[:-1] + [W]):
        for i in range(n + 1):
            jcol = jx - 1           # trait entre la colonne jcol et jcol + 1
            if i >= 1 and (jcol, i) in fusion:
                continue
            s += f"\\draw[otInk!35,line width=0.4pt] ({x:.3f},{-hl * i:.3f}) -- ({x:.3f},{-hl * (i + 1):.3f});\n"
    s += f"\\draw[otInk!35,line width=0.4pt] (0,0) -- (0,{-H:.3f});\n"
    for j, (lettre, w) in enumerate(cols):
        s += f"\\node[legP,text=otMuted] at ({xs[j] + w / 2:.3f},{-hl / 2:.3f}) {{{lettre}}};\n"
    for i in range(1, n + 1):
        s += f"\\node[legP,text=otMuted] at ({wnum / 2:.3f},{-hl * (i + 0.5):.3f}) {{{i}}};\n"
    for (j, i), t in cells.items():
        s += f"\\node[legP,anchor=west] at ({xs[j] + 0.08:.3f},{-hl * (i + 0.5):.3f}) {{{t}}};\n"
    if titre:
        s += f"\\node[legG,anchor=north west,align=left] at (0,{-H - 0.15:.3f}) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


def v_fr(x, nd):
    return f"{x:.{nd}f}".replace(".", ",")


# ====================================================================== I. COURS
FIGURES["c_series"] = axe_points([("capteur", CAPTEUR), ("à la main", MAIN)], 0.60, 0.72, larg=6.0, pas_grad=0.02,
                                 titre="$t$ (s)", ecart=1.0,
                                 note="douze mesures de la même chute ;\\\\les douze valeurs du capteur, entre $0{,}638$ et\\\\$0{,}640$ s, se superposent à cette échelle",
                                 xleg=-1.9)
FIGURES["c_histogramme"] = histo(MAIN, 0.60, 0.02, 6, larg=6.0, h=0.55, titre_x="$t$ (s)", moyenne=True, sigma=True,
                                 leg=[("moy", "moyenne $\\bar{t} = 0{,}650$ s"),
                                      ("sig", "de $\\bar{t} - \\sigma$ à $\\bar{t} + \\sigma$ ($\\sigma = 0{,}025$ s)")])
_cells_c = {(0, 1): "$t$ (s)", (1, 1): "classe", (2, 1): "effectif"}
for i, v in enumerate(MAIN):
    _cells_c[(0, i + 2)] = v_fr(v, 2)
for k, n in enumerate(effectifs(MAIN, 0.60, 0.02, 6)):
    _cells_c[(1, k + 2)] = f"{v_fr(0.60 + 0.02 * k, 2)} à {v_fr(0.62 + 0.02 * k, 2)}"
    _cells_c[(2, k + 2)] = str(n)
_cells_c[(0, 15)] = "moyenne"
_cells_c[(1, 15)] = "=MOYENNE(A2:A13)"
_cells_c[(0, 16)] = "écart-type"
_cells_c[(1, 16)] = "=ECARTYPE(A2:A13)"
FIGURES["c_tableur"] = tableur([("A", 1.9), ("B", 2.2), ("C", 1.6)], 16, _cells_c, fusion={(1, 15), (1, 16)},
                               titre="colonne A : les mesures ; colonnes B et C : les classes\\\\et leurs effectifs ; lignes 15 et 16 : les formules")
FIGURES["c_incertitude"] = axe_points([("", MAIN)], 0.60, 0.72, larg=6.4, pas_grad=0.02, titre="$t$ (s)", moyennes=True,
                                      sigma=True, incert=True, xleg=-0.3,
                                      leg=[("pt", "une mesure"), ("moy", "moyenne $\\bar{t}$"),
                                           ("sig", "$\\bar{t} \\pm \\sigma$ : dispersion d’une mesure"),
                                           ("u", "$\\bar{t} \\pm u$ : incertitude sur la moyenne")])
FIGURES["c_reference"] = resultats(RES_C, 0.62, 0.74, 0.02, 2, "$t$ (s)", ref=REF_C, ref_nom="référence", deux=True,
                                   leg=[("barre", "résultat $\\pm\\, u$"), ("deux", "résultat $\\pm\\, 2u$"),
                                        ("ref", "valeur de référence $0{,}639$ s")])


# ====================================================================== ex1 : huit chronométrages d'une descente
FIGURES["en1_axe"] = axe_points([("", DESCENTE)], 1.22, 1.28, larg=6.0, pas_grad=0.01, titre="$t$ (s)")
FIGURES["ex1_cor"] = axe_points([("", DESCENTE)], 1.22, 1.28, larg=6.0, pas_grad=0.01, titre="$t$ (s)", moyennes=True,
                                etendue=True, xleg=0.0, leg=[("moy", "moyenne $\\bar{t} = 1{,}250$ s")])


def rail_cellules(objet="bille", incline=True, d_txt="", chrono_txt=None):
    """Rail (incliné ou horizontal), objet au départ, deux cellules photoélectriques reliées à un chronomètre électronique."""
    s = "\\begin{tikzpicture}\n"
    L = 6.2
    y0 = 2.0 if incline else 1.2
    pente = -0.22 if incline else 0.0
    y = lambda x: y0 + pente * x
    if incline:
        s += f"\\fill[pattern=north east lines,pattern color=otInk!45] (-0.2,-0.2) rectangle ({L + 0.2:.2f},0);\n"
        s += f"\\draw[otInk,line width=0.8pt] (-0.2,0) -- ({L + 0.2:.2f},0);\n"
        for xp in (0.15, L - 0.15):
            s += f"\\draw[otInk!70,line width=0.9pt] ({xp:.2f},{y(xp):.3f}) -- ({xp:.2f},0);\n"
    else:
        for xp in (0.15, L - 0.15):
            s += f"\\draw[otInk!70,line width=0.9pt] ({xp:.2f},{y0:.3f}) -- ({xp:.2f},{y0 - 0.25:.3f});\n"
    s += f"\\draw[otInk,line width=1.4pt] (0,{y(0):.3f}) -- ({L},{y(L):.3f});\n"
    if objet == "bille":
        s += f"\\shade[ball color=otNavy!70] (0.5,{y(0.5) + 0.21:.3f}) circle (0.2);\n"
    else:
        s += f"\\filldraw[fill=otNavy!55,draw=otInk,line width=0.5pt] (0.25,{y0 + 0.04:.3f}) rectangle (1.05,{y0 + 0.42:.3f});\n"
    xc = (1.7, 5.0)
    yt = y(xc[0]) + 1.55
    for k, x in enumerate(xc):
        yy = y(x)
        s += (f"\\draw[otOrange!85!black,line width=1.2pt] ({x - 0.12:.3f},{yy - 0.25:.3f}) -- ({x - 0.12:.3f},{yy + 0.75:.3f}) "
              f"-- ({x + 0.12:.3f},{yy + 0.75:.3f}) -- ({x + 0.12:.3f},{yy - 0.25:.3f});\n")
        xa = 2.55 if k == 0 else 4.15
        s += f"\\draw[fil] ({x:.3f},{yy + 0.75:.3f}) -- ({x:.3f},{yt + 0.3:.3f}) -- ({xa:.3f},{yt + 0.3:.3f});\n"
        s += f"\\node[leg,anchor=north] at ({x:.3f},{yy - 0.3:.3f}) {{cellule {k + 1}}};\n"
    s += f"\\filldraw[fill=white,draw=otInk,line width=0.7pt,rounded corners=2pt] (2.55,{yt - 0.05:.3f}) rectangle (4.15,{yt + 0.65:.3f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] (2.75,{yt + 0.12:.3f}) rectangle (3.95,{yt + 0.5:.3f});\n"
    if chrono_txt:
        s += f"\\node[legP] at (3.35,{yt + 0.31:.3f}) {{{chrono_txt}}};\n"
    s += f"\\node[leg,anchor=south] at (3.35,{yt + 0.68:.3f}) {{chronomètre électronique}};\n"
    if d_txt:
        yd = y(xc[1]) - 0.95
        s += f"\\draw[cote] ({xc[0]:.3f},{yd:.3f}) -- ({xc[1]:.3f},{yd:.3f});\n\\node[leg,anchor=north] at ({(xc[0] + xc[1]) / 2:.3f},{yd - 0.04:.3f}) {{{d_txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex1_cor2"] = rail_cellules("bille", True)


# ====================================================================== ex2 : lire un histogramme (temps de réaction)
FIGURES["en2_histo"] = histo(REACTION, 200, 10, 6, larg=6.0, h=0.42, titre_x="$t$ (ms)", nd=0)
FIGURES["ex2_cor0"] = histo(REACTION, 200, 10, 6, larg=6.0, h=0.42, titre_x="$t$ (ms)", nd=0, etiq=True,
                            leg=[("", "effectifs : $1 + 3 + 5 + 7 + 3 + 1 = 20$")])
FIGURES["ex2_cor"] = histo(REACTION, 200, 10, 6, larg=6.0, h=0.42, titre_x="$t$ (ms)", nd=0, surligner=(3,),
                           leg=[("u", "classe la plus fréquente : de 230 à 240 ms")])
FIGURES["ex2_cor2"] = histo(REACTION, 200, 10, 6, larg=6.0, h=0.42, titre_x="$t$ (ms)", nd=0, surligner=(0, 1),
                            leg=[("u", "les 4 mesures inférieures à 220 ms")])
FIGURES["ex2_cor3"] = histo(REACTION, 200, 10, 6, larg=6.0, h=0.42, titre_x="$t$ (ms)", nd=0, moyenne=True, sigma=True,
                            leg=[("moy", "moyenne $\\bar{t} = 230{,}55$ ms"), ("sig", "de $\\bar{t} - \\sigma$ à $\\bar{t} + \\sigma$")])


# ====================================================================== ex3 : chiffres significatifs (afficheurs)
AFF = [("balance", "24,30", "g", 4), ("chronomètre", "1,38", "s", 3), ("ampèremètre", "0,052", "A", 2), ("thermomètre", "21,5", "°C", 3)]


def significatifs(chaine):
    """Indices des chiffres significatifs d'une écriture décimale (zéros de tête exclus)."""
    idx, debut = [], False
    for i, c in enumerate(chaine):
        if c.isdigit():
            if c != "0":
                debut = True
            if debut:
                idx.append(i)
    return idx


def afficheurs(cor=False):
    s = "\\begin{tikzpicture}\n"
    for k, (nom, val, unite, ncs) in enumerate(AFF):
        x0, y0 = 3.9 * (k % 2), -2.5 * (k // 2)
        s += f"\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.7pt,rounded corners=3pt] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 3.2:.2f},{y0 + 1.3:.2f});\n"
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({x0 + 0.25:.2f},{y0 + 0.25:.2f}) rectangle ({x0 + 2.95:.2f},{y0 + 1.05:.2f});\n"
        if not cor:
            s += f"\\node[font=\\otMedium\\fontsize{{15}}{{17}}\\selectfont,text=otInk] at ({x0 + 1.6:.2f},{y0 + 0.65:.2f}) {{{val} {unite}}};\n"
        else:
            # chiffre par chiffre, les significatifs soulignés
            larg = sum(0.16 if c == "," else 0.36 for c in val)
            x = x0 + 1.6 - (larg + 0.12 + 0.36 * len(unite)) / 2
            sig = significatifs(val)
            for i, c in enumerate(val):
                w = 0.16 if c == "," else 0.36
                s += f"\\node[font=\\otMedium\\fontsize{{15}}{{17}}\\selectfont,text=otInk,inner sep=0pt,anchor=base] at ({x + w / 2:.3f},{y0 + 0.55:.2f}) {{{c}}};\n"
                if i in sig:
                    s += f"\\draw[otOrange!85!black,line width=1.4pt] ({x + 0.03:.3f},{y0 + 0.44:.2f}) -- ({x + w - 0.03:.3f},{y0 + 0.44:.2f});\n"
                x += w
            s += f"\\node[font=\\otMedium\\fontsize{{15}}{{17}}\\selectfont,text=otInk,inner sep=0pt,anchor=base west] at ({x + 0.12:.3f},{y0 + 0.55:.2f}) {{{unite}}};\n"
        s += f"\\node[leg,anchor=north] at ({x0 + 1.6:.2f},{y0 - 0.05:.2f}) {{{nom}}};\n"
        if cor:
            s += f"\\node[legO,anchor=north] at ({x0 + 1.6:.2f},{y0 - 0.45:.2f}) {{{ncs} chiffres significatifs}};\n"
    if cor:
        s += "\\node[legG,anchor=north west,align=left] at (0,-3.85) {souligné : chiffre significatif ; les zéros placés\\\\avant le premier chiffre non nul ne comptent pas};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_afficheurs"] = afficheurs()
FIGURES["ex3_cor"] = afficheurs(cor=True)


# ====================================================================== ex4 : histogramme au tableur (ébullition de l'eau)
_c4 = {(0, 1): "$\\theta$ (°C)", (1, 1): "classe", (2, 1): "effectif"}
for i, v in enumerate(EBUL):
    _c4[(0, i + 2)] = v_fr(v, 1)
E4 = effectifs(EBUL, 99.6, 0.2, 4)
for k in range(4):
    _c4[(1, k + 2)] = f"{v_fr(99.6 + 0.2 * k, 1)} à {v_fr(99.8 + 0.2 * k, 1)}"
_c4[(0, 11)] = "moyenne"
_c4[(0, 12)] = "écart-type"
_c4e = dict(_c4)
_c4e[(1, 11)] = "?"
_c4e[(1, 12)] = "?"
for k in range(4):
    _c4e[(2, k + 2)] = "?"
FIGURES["en4_tableur"] = tableur([("A", 1.9), ("B", 2.5), ("C", 1.6)], 12, _c4e,
                                 titre="les huit températures d’ébullition mesurées\\\\par les groupes sont dans la colonne A")
_c4c = dict(_c4)
_c4c[(1, 11)] = "=MOYENNE(A2:A9)"
_c4c[(1, 12)] = "=ECARTYPE(A2:A9)"
for k, n in enumerate(E4):
    _c4c[(2, k + 2)] = str(n)
FIGURES["ex4_cor"] = tableur([("A", 1.9), ("B", 2.5), ("C", 1.6)], 12, _c4c, fusion={(1, 11), (1, 12)},
                             titre="formules des cellules B11 et B12 ; effectifs comptés\\\\dans la colonne C")
FIGURES["ex4_cor2"] = histo(EBUL, 99.6, 0.2, 4, larg=5.6, h=0.55, titre_x="$\\theta$ (°C)", nd=1)
m4_, s4_, u4_ = stats(EBUL)
FIGURES["ex4_cor3"] = resultats([("mesure", round(m4_, 2), round(u4_, 2))], 99.6, 100.2, 0.1, 1, "$\\theta$ (°C)", ref=100.0,
                                ref_nom="référence $100{,}0$ °C", deux=True,
                                leg=[("barre", "résultat $\\pm\\, u$"), ("deux", "résultat $\\pm\\, 2u$")], xleg=-1.2)


# ====================================================================== ex5 : chronomètre à la main ou vidéo
FIGURES["en5_series"] = axe_points([("vidéo", VIDEO), ("chronomètre", MANU)], 1.28, 1.48, larg=5.2, pas_grad=0.04,
                                   titre="$t$ (s)", ecart=1.0)
FIGURES["ex5_cor"] = axe_points([("vidéo", VIDEO), ("chronomètre", MANU)], 1.28, 1.48, larg=5.2, pas_grad=0.04,
                                titre="$t$ (s)", ecart=1.0, moyennes=True, sigma=True, xleg=-1.9,
                                leg=[("moy", "moyenne de chaque série"), ("sig", "de $\\bar{t} - \\sigma$ à $\\bar{t} + \\sigma$")])
m5a, s5a, u5a = stats(MANU)
m5b, s5b, u5b = stats(VIDEO)
FIGURES["ex5_cor2"] = resultats([("chronomètre", 1.38, 0.02), ("vidéo", 1.381, 0.002)], 1.34, 1.42, 0.02, 2, "$t$ (s)", larg=5.2,
                                leg=[("barre", "résultat $\\pm\\, u$")], xleg=-1.9)


# ====================================================================== ex6 : épaisseur d'une feuille (ramette)
def ramette():
    s = "\\begin{tikzpicture}\n"
    k = 0.085          # cm par mm
    # règle verticale graduée en millimètres, de 0 à 60 mm
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (-1.0,-0.15) rectangle (0,{60 * k + 0.15:.3f});\n"
    for mm in range(0, 61):
        lg = 0.4 if mm % 10 == 0 else (0.28 if mm % 5 == 0 else 0.16)
        s += f"\\draw[otInk,line width=0.3pt] (0,{mm * k:.4f}) -- ({-lg},{mm * k:.4f});\n"
        if mm % 10 == 0:
            s += f"\\node[legP,anchor=east] at (-0.42,{mm * k:.4f}) {{{mm}}};\n"
    s += f"\\node[leg,anchor=south] at (-0.5,{60 * k + 0.2:.3f}) {{mm}};\n"
    # pile de feuilles
    H = 50.0 * k
    s += f"\\filldraw[fill=otSky,draw=otInk!70,line width=0.6pt] (0.15,0) rectangle (3.2,{H:.3f});\n"
    for j in range(1, 25):
        s += f"\\draw[otNavy!35,line width=0.3pt] (0.15,{j * H / 25:.3f}) -- (3.2,{j * H / 25:.3f});\n"
    s += f"\\draw[otInk,line width=0.8pt] (0.05,0) -- (3.6,0);\n"
    s += f"\\draw[red!65!black,line width=0.7pt,dash pattern=on 2pt off 1.5pt] (-0.05,{H:.3f}) -- (3.6,{H:.3f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (3.35,{H / 2:.3f}) {{ramette\\\\de 500\\\\feuilles}};\n"
    s += f"\\node[legR,anchor=west] at (3.65,{H:.3f}) {{lecture}};\n"
    return s + "\\end{tikzpicture}"


def zoom_feuille():
    """Une feuille (0,1 mm) devant les graduations millimétriques d'une règle, très agrandies."""
    s = "\\begin{tikzpicture}\n"
    k = 1.6            # cm par mm
    for mm in range(0, 3):
        s += f"\\draw[otInk,line width=0.8pt] (0,{mm * k:.3f}) -- (0.8,{mm * k:.3f});\n\\node[leg,anchor=east] at (-0.05,{mm * k:.3f}) {{{mm} mm}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0.8,-0.2) -- (0.8,{2 * k + 0.2:.3f});\n"
    e = 0.1 * k
    s += f"\\filldraw[fill=otNavy!45,draw=otInk,line width=0.4pt] (1.3,{k:.3f}) rectangle (4.3,{k + e:.3f});\n"
    s += f"\\node[leg,anchor=south west] at (1.15,{k + e + 0.08:.3f}) {{une feuille : environ $0{{,}}1$ mm}};\n"
    s += f"\\draw[cote] (4.9,0) -- (4.9,{k:.3f});\n\\node[leg,anchor=west,align=left] at (5.0,{k / 2:.3f}) {{une graduation :\\\\$1$ mm}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-1.0,-0.35) {graduations de la règle très agrandies : la feuille\\\\est dix fois plus fine qu’une graduation};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_ramette"] = ramette()
FIGURES["ex6_cor"] = zoom_feuille()
FIGURES["ex6_cor2"] = axe_points([("", RAMETTE)], 48.5, 51.5, larg=6.0, pas_grad=0.5, nd=1, titre="$E$ (mm)", moyennes=True,
                                 xleg=0.0, leg=[("moy", "moyenne $\\bar{E} = 50{,}0$ mm")])


# ====================================================================== ex7 : chute d'un filtre à café, nombre de mesures
def filtre():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[pattern=north east lines,pattern color=otInk!50] (-0.6,-0.25) rectangle (3.4,0);\n\\draw[otInk,line width=0.8pt] (-0.6,0) -- (3.4,0);\n"
    hy = 3.6
    # filtre (tronc de cône vu de profil), fond plat vers le bas
    s += f"\\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.7pt] (0.55,{hy:.2f}) -- (1.25,{hy:.2f}) -- (1.6,{hy + 0.55:.2f}) -- (0.2,{hy + 0.55:.2f}) -- cycle;\n"
    s += f"\\draw[otInk!50,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.9,{hy - 0.15:.2f}) -- (0.9,0.12);\n"
    s += f"\\draw[otInk!80,line width=0.9pt,-{{Stealth[length=2.2mm]}}] (1.9,{hy - 0.3:.2f}) -- (1.9,{hy - 1.3:.2f});\n"
    s += f"\\node[leg,anchor=west] at (2.0,{hy - 0.8:.2f}) {{chute}};\n"
    s += f"\\draw[cote] (-0.35,0) -- (-0.35,{hy:.2f});\n\\node[leg,anchor=east] at (-0.42,{hy / 2:.2f}) {{$h = 1{{,}}50$ m}};\n"
    s += f"\\draw[otInk!40,line width=0.4pt] (-0.5,{hy:.2f}) -- (0.5,{hy:.2f});\n"
    s += f"\\node[leg,anchor=south] at (0.9,{hy + 0.6:.2f}) {{filtre à café lâché sans vitesse}};\n"
    # chronomètre
    cx, cy = 3.1, 1.6
    s += f"\\filldraw[fill=white,draw=otInk,line width=0.8pt] ({cx},{cy}) circle (0.5);\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk,line width=0.5pt] ({cx - 0.1},{cy + 0.5}) rectangle ({cx + 0.1},{cy + 0.65});\n"
    s += f"\\draw[otInk,line width=0.8pt] ({cx},{cy}) -- ({cx + 0.25},{cy + 0.25});\n"
    s += f"\\node[leg,anchor=north] at ({cx},{cy - 0.55}) {{chronomètre}};\n"
    return s + "\\end{tikzpicture}"


def courbe_u():
    """u = σ/√n avec σ = 0,040 s : points pour n = 4, 16 et 64."""
    s = "\\begin{tikzpicture}\n"
    kx, ky = 6.0 / 70, 3.0 / 0.025
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({70 * kx + 0.4:.3f},0);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{0.025 * ky + 0.4:.3f});\n"
    for n in range(10, 71, 10):
        s += f"\\draw[otInk!70,line width=0.5pt] ({n * kx:.3f},0) -- ({n * kx:.3f},-0.07);\n\\node[leg,anchor=north] at ({n * kx:.3f},-0.08) {{{n}}};\n"
    for i in range(1, 6):
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.07,{i * 0.005 * ky:.3f}) -- (0,{i * 0.005 * ky:.3f});\n\\node[leg,anchor=east] at (-0.08,{i * 0.005 * ky:.3f}) {{${fr(i * 0.005, 3)}$}};\n"
    s += f"\\node[leg,anchor=north] at ({70 * kx + 0.35:.3f},-0.45) {{$n$}};\n"
    s += f"\\node[leg,anchor=west] at (0.1,{0.025 * ky + 0.4:.3f}) {{$u$ (s)}};\n"
    pts = " -- ".join(f"({n * kx:.3f},{SIG_FILTRE / sqrt(n) * ky:.3f})" for n in [3 + 0.25 * i for i in range(0, 269)])
    s += f"\\draw[otNavy,line width=1.1pt] {pts};\n"
    for n, place in ((4, "east"), (16, "south west"), (64, "south")):
        u = SIG_FILTRE / sqrt(n)
        s += f"\\fill[otOrange!85!black] ({n * kx:.3f},{u * ky:.3f}) circle (0.08);\n"
    s += f"\\node[legO,anchor=west] at ({4 * kx + 0.18:.3f},{0.020 * ky + 0.05:.3f}) {{$n = 4$ : $0{{,}}020$ s}};\n"
    s += f"\\node[legO,anchor=south west] at ({16 * kx + 0.1:.3f},{0.010 * ky + 0.08:.3f}) {{$n = 16$ : $0{{,}}010$ s}};\n"
    s += f"\\node[legO,anchor=south] at ({64 * kx:.3f},{0.005 * ky + 0.22:.3f}) {{$n = 64$ : $0{{,}}005$ s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_filtre"] = filtre()
FIGURES["ex7_cor"] = axe_points([("", FILTRE)], 1.08, 1.20, larg=6.0, pas_grad=0.02, titre="$t$ (s)", moyennes=True,
                                xleg=0.0, leg=[("moy", "moyenne $\\bar{t} = 1{,}1375$ s")])
FIGURES["ex7_cor2"] = courbe_u()


# ====================================================================== ex8 : vitesse du son entre deux micros
def micros(cor=False):
    s = "\\begin{tikzpicture}\n"
    # claquoir : deux planchettes
    s += "\\filldraw[fill=otOrange!45,draw=otInk,line width=0.5pt] (0,1.6) rectangle (0.7,1.75);\n"
    s += "\\filldraw[fill=otOrange!45,draw=otInk,line width=0.5pt,rotate around={25:(0,1.82)}] (0,1.82) rectangle (0.7,1.97);\n"
    s += "\\node[leg,anchor=north] at (0.35,1.5) {claquoir};\n"
    for r_ in (0.2, 0.32, 0.44):
        s += f"\\draw[otInk!40,line width=0.5pt] (0.85,1.85) ++(-35:{r_:.2f}) arc[start angle=-35,end angle=35,radius={r_:.2f}];\n"
    xs = (2.0, 6.0)
    for x, nom in zip(xs, ("micro 1", "micro 2")):
        s += f"\\filldraw[fill=otNavy!60,draw=otInk,line width=0.5pt] ({x - 0.12},1.72) rectangle ({x + 0.12},1.98);\n"
        s += f"\\draw[otInk,line width=0.7pt] ({x},1.72) -- ({x},1.3);\n"
        s += f"\\node[leg,anchor=south] at ({x},2.0) {{{nom}}};\n"
    s += "\\draw[cote] (2.0,1.1) -- (6.0,1.1);\n\\node[leg,anchor=north] at (4.0,1.06) {$d = 1{,}50$ m};\n"
    # interface d'acquisition
    s += "\\filldraw[fill=white,draw=otInk,line width=0.7pt,rounded corners=2pt] (2.6,-0.85) rectangle (5.4,0.0);\n"
    s += "\\node[legP,align=center] at (4.0,-0.425) {interface\\\\et ordinateur};\n"
    s += "\\draw[fil] (2.0,1.3) -- (2.0,-0.425) -- (2.6,-0.425);\n\\draw[fil] (6.0,1.3) -- (6.0,-0.425) -- (5.4,-0.425);\n"
    if cor:
        s += "\\node[legO,anchor=north] at (4.0,-0.95) {le son arrive au micro 2 avec un retard $\\Delta t$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_micros"] = micros()
FIGURES["ex8_cor"] = micros(cor=True)
m8, s8, u8 = stats(V_SON)
FIGURES["ex8_cor2"] = axe_points([("", V_SON)], 334, 350, larg=6.4, pas_grad=2, nd=0, titre="$v$ (m/s)", moyennes=True,
                                 xleg=0.0, leg=[("moy", "moyenne $\\bar{v} = 341{,}9$ m/s")])
FIGURES["ex8_cor3"] = resultats([("mesure", 342, 1)], 336, 348, 2, 0, "$v$ (m/s)", larg=5.6, ref=REF_SON, ref_nom="référence $343$ m/s",
                                deux=True, leg=[("barre", "résultat $\\pm\\, u$"), ("deux", "résultat $\\pm\\, 2u$")], xleg=-1.2)


# ====================================================================== ex9 : trois groupes, sérum physiologique
FIGURES["en9_groupes"] = resultats(SERUM, 7.8, 10.2, 0.4, 1, "$C_m$ (g/L)", ref=REF_SERUM, ref_nom="étiquette $9{,}0$ g/L",
                                   vides=True, larg=5.2)
FIGURES["ex9_cor"] = resultats(SERUM, 7.8, 10.2, 0.4, 1, "$C_m$ (g/L)", ref=REF_SERUM, ref_nom="étiquette $9{,}0$ g/L",
                               larg=5.2, leg=[("barre", "résultat $\\pm\\, u$")])
FIGURES["ex9_cor2"] = resultats(SERUM, 7.8, 10.2, 0.4, 1, "$C_m$ (g/L)", ref=REF_SERUM, ref_nom="étiquette $9{,}0$ g/L",
                               deux=True, larg=5.2, leg=[("barre", "résultat $\\pm\\, u$"), ("deux", "résultat $\\pm\\, 2u$")])


# ====================================================================== ex10 : Python, chariot et cellules
FIGURES["en10_montage"] = rail_cellules("chariot", False, d_txt="$d = 0{,}50$ m", chrono_txt="0,84 s")
def console10():
    """Sortie du programme de l'exercice 10, chaque nombre relié à sa signification."""
    s = "\\begin{tikzpicture}\n"
    w, x0 = 0.19, 0.25
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt,rounded corners=2pt] (0,0) rectangle ({x0 + 11 * w + 0.25:.3f},1.3);\n"
    mots = [("12", 0, 0.9), ("0.842", 3, 0.9), ("0.011", 0, 0.4), ("0.003", 6, 0.4)]
    pos = []
    for txt, i, y in mots:
        xc = x0 + (i + len(txt) / 2) * w
        pos.append((xc, y))
        s += f"\\node[font=\\ttfamily\\fontsize{{10.5}}{{12}}\\selectfont,text=otInk,inner sep=0pt] at ({xc:.3f},{y}) {{{txt}}};\n"
    etiq = [("nombre de mesures $n$", (-0.75, 1.95), "south", (0.0, 0.18)),
            ("moyenne (s)", (3.0, 1.95), "south", (0.0, 0.18)),
            ("écart-type (s)", (-0.6, -0.65), "north", (0.0, -0.18)),
            ("incertitude-type (s)", (3.2, -0.65), "north", (0.0, -0.18))]
    for (txt, (xe, ye), anc, (dx, dy)), (xn, yn) in zip(etiq, pos):
        s += f"\\node[legN,anchor={anc}] at ({xe},{ye}) {{{txt}}};\n"
        s += f"\\draw[otNavy,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({xe},{ye}) -- ({xn:.3f},{yn + dy:.3f});\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_console"] = console10()
FIGURES["ex10_cor"] = axe_points([("", CELL)], 0.81, 0.87, larg=6.0, pas_grad=0.01, titre="$t$ (s)", moyennes=True,
                                 incert=True, xleg=0.0, leg=[("moy", "moyenne $\\bar{t} = 0{,}842$ s"),
                                                             ("u", "de $\\bar{t} - u$ à $\\bar{t} + u$ ($u = 0{,}003$ s)")])
FIGURES["ex10_cor2"] = axe_points([("", CELL)], 0.81, 0.87, larg=6.0, pas_grad=0.01, titre="$t$ (s)", etendue=True,
                                  xleg=0.0, note="étendue : $0{,}86 - 0{,}82 = 0{,}04$ s")


# ====================================================================== ex11 : masse volumique d'un cylindre métallique
HAUT_CYL = (V11B - V11A) / ((1 / 0.09) * 0.8 ** 2)    # hauteur (cm) du cylindre de 12 mL dans l'éprouvette dessinée


def eprouvettes(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 0.09     # cm par mL (éprouvette de 0 à 60 mL)
    for j, (niv, objet, nom) in enumerate(((V11A, False, "avant"), (V11B, True, "après"))):
        x0 = 4.0 * j
        w = 1.1
        s += f"\\fill[otNavy!14] ({x0:.3f},0) rectangle ({x0 + w:.3f},{niv * k:.3f});\n"
        if objet:
            s += f"\\filldraw[fill=otInk!55,draw=otInk,line width=0.5pt] ({x0 + 0.11:.3f},0.02) rectangle ({x0 + 0.99:.3f},{0.02 + HAUT_CYL:.3f});\n"
        s += f"\\draw[otNavy,line width=0.8pt] ({x0:.3f},{niv * k:.3f}) -- ({x0 + w:.3f},{niv * k:.3f});\n"
        s += f"\\draw[otInk!75,line width=0.8pt] ({x0:.3f},{65 * k:.3f}) -- ({x0:.3f},0) -- ({x0 + w:.3f},0) -- ({x0 + w:.3f},{65 * k:.3f});\n"
        s += f"\\draw[otInk!75,line width=0.8pt] ({x0 - 0.35:.3f},-0.12) -- ({x0 + w + 0.35:.3f},-0.12);\n"
        for v in range(0, 61, 2):
            lg = 0.32 if v % 10 == 0 else 0.16
            s += f"\\draw[otInk,line width=0.35pt] ({x0 + w:.3f},{v * k:.3f}) -- ({x0 + w - lg:.3f},{v * k:.3f});\n"
            if v % 10 == 0 and v > 0:
                s += f"\\node[legP,anchor=west] at ({x0 + w + 0.06:.3f},{v * k:.3f}) {{{v}}};\n"
        s += f"\\node[leg,anchor=south] at ({x0 + w / 2:.3f},{65 * k + 0.05:.3f}) {{{nom}}};\n"
        if cor:
            s += f"\\draw[otOrange!85!black,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({x0 + w + 0.55:.3f},{niv * k:.3f}) -- ({x0 + w + 0.95:.3f},{niv * k:.3f});\n"
            s += f"\\node[legO,anchor=west] at ({x0 + w + 0.95:.3f},{niv * k:.3f}) {{${fr(niv, 1)}$ mL}};\n"
    s += f"\\node[legG,anchor=north] at (0.55,-0.2) {{eau seule}};\n\\node[legG,anchor=north] at (4.55,-0.2) {{eau et cylindre}};\n"
    s += "\\node[legG,anchor=north west] at (-0.4,-0.65) {éprouvette graduée tous les 2 mL ; volumes en mL};\n"
    if cor:
        s += f"\\node[legO,anchor=north west] at (-0.4,-1.1) {{$V = {fr(V11B, 1)} - {fr(V11A, 1)} = {fr(V11B - V11A, 1)}$ mL $= {fr(V11B - V11A, 1)}$ cm³}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_eprouvettes"] = eprouvettes()
FIGURES["ex11_cor"] = eprouvettes(cor=True)
m11, s11, u11 = stats(RHO)
FIGURES["ex11_cor2"] = axe_points([("", RHO)], 7.76, 7.96, larg=6.0, pas_grad=0.04, titre="$\\rho$ (g/cm³)", moyennes=True,
                                  xleg=0.0, leg=[("moy", "moyenne $\\bar{\\rho} = 7{,}854$ g/cm³")])
FIGURES["ex11_cor3"] = resultats([("mesure", 7.85, 0.02)], 7.76, 7.94, 0.04, 2, "$\\rho$ (g/cm³)", ref=7.85, larg=5.2,
                                 ref_nom="acier $7{,}85$ g/cm³", deux=True,
                                 leg=[("barre", "résultat $\\pm\\, u$"), ("deux", "résultat $\\pm\\, 2u$")], xleg=-1.2)


# ====================================================================== ex12 : pipette jaugée ou éprouvette graduée
def verrerie():
    s = "\\begin{tikzpicture}\n"
    # pipette jaugée : tube fin, renflement, un trait de jauge
    x = 0.6
    s += f"\\draw[otInk!75,line width=0.7pt] ({x - 0.06},5.2) -- ({x - 0.06},3.6) .. controls ({x - 0.3},3.4) and ({x - 0.3},2.4) .. ({x - 0.06},2.2) -- ({x - 0.06},0.5) -- ({x - 0.02},0.1);\n"
    s += f"\\draw[otInk!75,line width=0.7pt] ({x + 0.06},5.2) -- ({x + 0.06},3.6) .. controls ({x + 0.3},3.4) and ({x + 0.3},2.4) .. ({x + 0.06},2.2) -- ({x + 0.06},0.5) -- ({x + 0.02},0.1);\n"
    s += f"\\draw[otInk,line width=0.9pt] ({x - 0.16},4.6) -- ({x + 0.16},4.6);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({x + 0.2},4.6) -- ({x + 0.6},4.75);\n\\node[leg,anchor=west] at ({x + 0.62},4.75) {{trait de jauge}};\n"
    s += f"\\node[leg,anchor=north,align=center] at ({x},0.0) {{pipette jaugée\\\\$10{{,}}0$ mL}};\n"
    # éprouvette graduée 25 mL, graduée tous les 0,5 mL
    x0, w, k = 3.6, 0.9, 0.17
    s += f"\\draw[otInk!75,line width=0.8pt] ({x0:.2f},{27 * k:.3f}) -- ({x0:.2f},0.25) -- ({x0 + w:.2f},0.25) -- ({x0 + w:.2f},{27 * k:.3f});\n"
    s += f"\\draw[otInk!75,line width=0.8pt] ({x0 - 0.3:.2f},0.13) -- ({x0 + w + 0.3:.2f},0.13);\n"
    for i in range(0, 51):
        v = i * 0.5
        lg = 0.3 if v % 5 == 0 else (0.2 if v % 1 == 0 else 0.11)
        s += f"\\draw[otInk,line width=0.3pt] ({x0 + w:.2f},{0.25 + v * k:.3f}) -- ({x0 + w - lg:.3f},{0.25 + v * k:.3f});\n"
        if v % 5 == 0 and v > 0:
            s += f"\\node[legP,anchor=west] at ({x0 + w + 0.06:.2f},{0.25 + v * k:.3f}) {{{int(v)}}};\n"
    s += f"\\node[leg,anchor=north,align=center] at ({x0 + w / 2:.2f},0.0) {{éprouvette graduée\\\\de $25$ mL}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_verrerie"] = verrerie()
FIGURES["ex12_cor"] = axe_points([("pipette", PIP), ("éprouvette", EPR)], 9.6, 10.6, larg=5.2, pas_grad=0.2, nd=1,
                                 titre="$V$ (mL)", ecart=1.0, moyennes=True, sigma=True, pile=0.01, xleg=-1.9,
                                 leg=[("moy", "moyenne de chaque série"), ("sig", "de $\\bar{V} - \\sigma$ à $\\bar{V} + \\sigma$")])
FIGURES["ex12_cor2"] = resultats([("pipette", 9.998, 0.004), ("éprouvette", 10.03, 0.07)], 9.8, 10.2, 0.1, 1, "$V$ (mL)", larg=5.2,
                                 ref=10.0, ref_nom="volume visé $10{,}00$ mL", deux=True,
                                 leg=[("barre", "résultat $\\pm\\, u$"), ("deux", "résultat $\\pm\\, 2u$")], xleg=-1.9)
