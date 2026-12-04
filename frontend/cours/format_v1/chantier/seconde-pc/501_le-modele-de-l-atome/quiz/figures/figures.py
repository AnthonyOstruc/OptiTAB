# -*- coding: utf-8 -*-
r"""Figures du quiz « Le modèle de l'atome » (physique-chimie Seconde, notion 501).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Noyaux (proton rouge, neutron gris), nuages électroniques, configurations et positions dans le tableau repris
des figures du cours (../../figures/figures.py). Valeurs relues par verif_quiz.py (POINTS). Énoncés sans vert ;
corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait ;
atomes dessinés sans respecter l'échelle (c'est écrit).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig501_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
noyau, compte_noyau, nuage = _cours.noyau, _cours.compte_noyau, _cours.nuage
configuration, position, valence, SYMBOLES = _cours.configuration, _cours.position, _cours.valence, _cours.SYMBOLES
PROTON, NEUTRON, ELECTRON = _cours.PROTON, _cours.NEUTRON, _cours.ELECTRON

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  legR/.style={leg,text=red!65!black},
  gros/.style={leg,font=\otRegular\fontsize{20}{22}\selectfont},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"
SOUS = [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6)]
COLS = ["1", "2", "13", "14", "15", "16", "17", "18"]


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.55):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def rappel(x0, y0, x1, y1, t, st="petit", ancre="west"):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n" + noeud(x1 + (0.04 if ancre == "west" else -0.04), y1, t, st, ancre)


def tableau(lignes, larg, h=0.5, verts=(), oranges=(), st_corps="cel"):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"{st_corps},text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = st_corps
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def legende_pn(x, y):
    """Petite légende : proton (rouge), neutron (gris)."""
    s = f"\\shade[ball color={PROTON}] ({f(x)},{f(y)}) circle (0.09);\n" + noeud(x + 0.14, y, "proton", "petit", "west")
    s += f"\\shade[ball color={NEUTRON}] ({f(x + 1.55)},{f(y)}) circle (0.09);\n" + noeud(x + 1.69, y, "neutron", "petit", "west")
    return s


def couches_q(Z, titre=None, w=0.3, dy=0.55):
    """Sous-couches occupées jusqu'à la couche externe ; couche externe sur fond vert, crochets n = 1, 2, 3."""
    conf = dict(configuration(Z))
    nmax = max(int(k[0]) for k in conf)
    lignes = [(nom, cap) for nom, cap in SOUS if int(nom[0]) <= nmax]
    s = ""
    for i, (nom, cap) in enumerate(lignes):
        y = dy * i
        n = conf.get(nom, 0)
        if int(nom[0]) == nmax:
            s += f"\\fill[otGreen!16] (0,{f(y)}) rectangle ({f(cap * w)},{f(y + w)});\n"
        s += noeud(-0.08, y + w / 2, f"${nom}$", "petit", "east")
        for k in range(cap):
            s += f"\\draw[otInk!55,line width=0.5pt] ({f(k * w)},{f(y)}) rectangle ({f((k + 1) * w)},{f(y + w)});\n"
            if k < n:
                s += f"\\fill[{ELECTRON}] ({f((k + 0.5) * w)},{f(y + w / 2)}) circle (0.07);\n"
    xb = 6 * w + 0.25
    rangs = {1: (0, 0), 2: (1, 2), 3: (3, 4)}
    for ns in range(1, nmax + 1):
        i0, i1 = rangs[ns]
        y0, y1 = dy * i0, dy * i1 + w
        c = VD if ns == nmax else "otNavy"
        s += f"\\draw[{c},line width=0.7pt] ({f(xb - 0.08)},{f(y0)}) -- ({f(xb)},{f(y0)}) -- ({f(xb)},{f(y1)}) -- ({f(xb - 0.08)},{f(y1)});\n"
        s += noeud(xb + 0.06, (y0 + y1) / 2, f"$n = {ns}$" + (" : couche externe" if ns == nmax else ""), f"petit,text={c}", "west")
    haut = dy * (len(lignes) - 1) + w
    if titre:
        s += noeud(-0.55, haut + 0.15, titre, "leg", "south west")
    return s, haut


def mini_tab(texte=None, verts=(), col_verte=None, ligne_orange=None, pas=0.68, h=0.62):
    """Trois premières périodes ; texte : {Z: contenu} (symbole par défaut)."""
    s = ""
    for Z in range(1, 19):
        p, j = position(Z)
        X, Y = j * pas, -(p - 1) * h
        fill = "white"
        if ligne_orange == p:
            fill = "otOrange!14"
        if col_verte == j:
            fill = "otGreen!16"
        if Z in verts:
            fill = "otGreen!24"
        s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({f(X)},{f(Y)}) rectangle ({f(X + pas)},{f(Y - h)});\n"
        t = (texte or {}).get(Z, SYMBOLES[Z])
        st = f"petit,text={VD}" if (Z in verts or col_verte == j) else ("petit,text=otInk!70" if not texte or Z not in texte else "petit")
        s += noeud(X + pas / 2, Y - h / 2, t, st)
    for j, c in enumerate(COLS):
        s += noeud(j * pas + pas / 2, 0.05, c, "petit,text=otMuted", "south")
    for p in (1, 2, 3):
        s += noeud(-0.06, -(p - 1) * h - h / 2, str(p), "petit,text=otMuted", "east")
    return s, 8 * pas, -3 * h


def nb_dessin(Z, N):
    return dict(zip(("p", "n"), compte_noyau(Z, N)))


# ====================================================================== quiz 1
# a1 : phosphore 31
_c = noeud(0.55, 0.0, r"$^{31}_{15}\text{P}$", "gros")
_c += notes(1.55, 0.62, [("en haut : $A = 31$ nucléons", "legN"), ("en bas : $Z = 15$ protons", "legN"),
                         ("$N = 31 - 15 = 16$ neutrons", LV)])
FIGURES["a1_corrige"] = fig(_c)
POINTS["a1"] = {"A": 31, "Z": 15, "N": 31 - 15}

# a2 : le noyau est chargé, l'atome est neutre
_c = nuage(0.0, 0.0, 1.0, 4) + noyau(0.0, 0.0, 4, 5, r=0.075, c=0.09)
_c += rappel(0.18, 0.12, 1.3, 0.55, "noyau : charge $+Ze$", "petit,text=red!65!black")
_c += rappel(0.62, -0.42, 1.3, -0.35, "électrons : $-Ze$ en tout", "petit,text=otNavy")
FIGURES["a2_corrige"] = fig(_c + notes(-1.05, -1.15, [("atome : $+Ze - Ze = 0$, neutre", LV),
                                                      ("noyau seul : chargé positivement", LV),
                                                      ("échelle non respectée", "legG")]))
POINTS["a2"] = {"Z": 4, "electrons": 4}

# a3 : de la charge au numéro atomique
_c = boite(2.0, 1.7, "$q = 2{,}88 \\times 10^{-18}$ C", w=3.6)
_c += fleche(2.0, 1.4, 2.0, 0.6) + noeud(2.12, 1.0, "$\\div\\ e$", "petit,text=otNavy", "west")
_c += bvert(2.0, 0.25, r"$Z = \dfrac{2{,}88 \times 10^{-18}}{1{,}60 \times 10^{-19}} = 18$", w=4.6, h=0.75)
FIGURES["a3_corrige"] = fig(_c + notes(-0.3, -0.3, [("$Z = 18$ : l’argon, $18$ protons", LV),
                                                    (r"$\dfrac{10^{-18}}{10^{-19}} = 10^{1}$", "legG")], pas=0.6))
POINTS["a3"] = {"Z": 2.88e-18 / 1.60e-19}

# a4 : ordres de grandeur
_lig = [["grandeur", "valeur"],
        ["rayon d’un atome", "$\\approx 10^{-10}$ m"],
        ["rayon d’un noyau", "$\\approx 10^{-15}$ m"],
        ["masse d’un nucléon", "$1{,}67 \\times 10^{-27}$ kg"],
        ["masse d’un électron", "$9{,}11 \\times 10^{-31}$ kg"]]
_t, _w, _b = tableau(_lig, [3.5, 2.8], h=0.58, verts={(i, 1) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("noyau $10^{5}$ fois plus petit que l’atome ;", "legG"),
                                                        ("électron $\\approx 1\\,800$ fois plus léger", "legG")]))
POINTS["a4"] = {"rapport_tailles": 1e-10 / 1e-15, "rapport_masses": 1.67e-27 / 9.11e-31}

# a5 : bore 11
_c = noyau(0.5, 0.0, 5, 6, r=0.12, c=0.15)
_c += noeud(1.3, 0.12, "bore 11 : $5$ protons,", "petit", "west") + noeud(1.3, -0.25, "$6$ neutrons", "petit", "west")
_c += legende_pn(0.0, -0.75)
FIGURES["a5_corrige"] = fig(_c + notes(-0.2, -1.1, [
    (r"$m \approx 11 \times 1{,}67 \times 10^{-27} = 1{,}84 \times 10^{-26}$ kg", LV),
    (r"électrons : $5 \times 9{,}11 \times 10^{-31} = 4{,}6 \times 10^{-30}$ kg", "legG"),
    (r"$N = \dfrac{1{,}0 \times 10^{-3}}{1{,}84 \times 10^{-26}} \approx 5{,}4 \times 10^{22}$ atomes", LV)], pas=0.62)
    + notes(-0.2, -1.1 - 2 * 0.62 - 1.05, [("bille de $1$ cm : atome de $10^{5}$ cm $= 1$ km", LV)]))
POINTS["a5"] = {"dessin": nb_dessin(5, 6), "m": 11 * 1.67e-27, "m_e": 5 * 9.11e-31, "N": 1.0e-3 / (11 * 1.67e-27)}

# ====================================================================== quiz 2
# b1 : soufre 32 et soufre 34
_c = noyau(0.8, 0.0, 16, 16, r=0.085, c=0.105) + noyau(3.6, 0.0, 16, 18, r=0.085, c=0.105)
_c += noeud(0.8, -0.78, r"$^{32}_{16}\text{S}$ : $16$ p, $16$ n", "petit", "north")
_c += noeud(3.6, -0.78, r"$^{34}_{16}\text{S}$ : $16$ p, $18$ n", "petit", "north")
_c += legende_pn(0.3, -1.45)
FIGURES["b1_corrige"] = fig(_c + notes(-0.2, -1.75, [("même $Z = 16$, $A$ différents : isotopes", LV),
                                                     ("soufre 36 et argon 36 : même $A$, $Z$ différents", "legO")]))
POINTS["b1"] = {"S32": nb_dessin(16, 16), "S34": nb_dessin(16, 18)}

# b2 : atome de magnésium et ion Mg2+
_c = nuage(0.85, 0.0, 0.8, 12) + f"\\shade[ball color={PROTON}] (0.85,0) circle (0.07);\n"
_c += nuage(4.15, 0.0, 0.8, 10) + f"\\shade[ball color={PROTON}] (4.15,0) circle (0.07);\n"
_c += fleche(1.85, 0.0, 3.15, 0.0) + noeud(2.5, 0.08, "perd $2$ e", "petit,text=otNavy", "south")
_c += noeud(0.85, -0.88, "atome Mg :\\\\$12$ p, $12$ e", "petit", "north")
_c += noeud(4.15, -0.88, r"ion $\text{Mg}^{2+}$ :\\$12$ p, $10$ e", "petit", "north")
FIGURES["b2_corrige"] = fig(_c + notes(-0.05, -1.75, [("même $Z = 12$ : même élément", LV), ("échelle non respectée", "legG")]))
POINTS["b2"] = {"atome": (12, 12), "ion": (12, 10)}

# b3 : bore, 3 électrons de valence
_c, _h = couches_q(5, titre="bore, $Z = 5$")
FIGURES["b3_corrige"] = fig(_c + notes(-0.55, -0.2, [("$1s^2\\,2s^2\\,2p^1$", "legN"), ("couche externe : $2 + 1 = 3$ électrons", LV)]))
POINTS["b3"] = {"valence": valence(5)}

# b4 : soufre, ordre de remplissage
_c, _h = couches_q(16, titre="soufre, $Z = 16$")
_c += f"\\draw[{OR},line width=0.8pt,-{{Stealth[length=2mm]}}] (-0.75,0) -- (-0.75,{f(_h)});\n"
FIGURES["b4_corrige"] = fig(_c + notes(-0.9, -0.2, [("ordre (flèche) : $1s$, $2s$, $2p$, $3s$, $3p$", "legO"),
                                                    ("$2 + 2 + 6 + 2 + 4 = 16$", LV)]))
POINTS["b4"] = {"conf": configuration(16)}

# b5 : aluminium, 3 électrons de valence
_c, _h = couches_q(13, titre="X : $Z = 13$ (aluminium)")
FIGURES["b5_corrige"] = fig(_c + notes(-0.55, -0.2, [("$2 + 2 + 6 + 2 + 1 = 13$ ; $2p$ pleine", "legN"),
                                                     ("couche externe $n = 3$ : $2 + 1 = 3$", LV)]))
POINTS["b5"] = {"Z": sum(n for _, n in configuration(13)), "valence": valence(13)}

# ====================================================================== quiz 3
# c1 : colonne 17
_c, _w, _b = mini_tab(col_verte=COLS.index("17"))
FIGURES["c1_corrige"] = fig(_c + notes(-0.3, _b - 0.15, [("$7$ électrons de valence : $7 + 10 = 17$", LV),
                                                         ("colonne $17$ : les halogènes", LV)]))
POINTS["c1"] = {"colonne": 7 + 10}

# c2 : une période ou une colonne
_c, _w, _b = mini_tab(col_verte=COLS.index("17"), ligne_orange=3)
FIGURES["c2_corrige"] = fig(_c + notes(-0.3, _b - 0.15, [("colonne : même famille, propriétés voisines", LV),
                                                         ("période $3$ : du sodium au chlore,", "legO"),
                                                         ("des éléments très différents", "legO")]))
POINTS["c2"] = {"periode3": [SYMBOLES[z] for z in range(11, 19)]}

# c3 : période 2, colonne 17 → fluor
_c, _w, _b = mini_tab(texte={9: "F : $9$"}, verts={9})
FIGURES["c3_corrige"] = fig(_c + notes(-0.3, _b - 0.15, [("couche $n = 2$ : $7$ électrons, $2s^2\\,2p^5$", "legN"),
                                                         ("$1s^2\\,2s^2\\,2p^5$ : $Z = 2 + 2 + 5 = 9$", LV)]))
POINTS["c3"] = {"Z": 9, "position": position(9)}

# c4 : configurations et colonnes 13 à 16
_Z4 = [16, 5, 7, 6]
_lig = [["configuration", "valence", "colonne"]]
for _z in _Z4:
    _lig.append(["$" + "\\,".join(f"{_n}^{{{_k}}}" for _n, _k in configuration(_z)) + "$", f"${valence(_z)}$",
                 f"${COLS[position(_z)[1]]}$ ({SYMBOLES[_z]})"])
_t, _w, _b = tableau(_lig, [3.0, 1.65, 1.65], h=0.56, verts={(i, 2) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("de $3$ à $8$ électrons de valence :", "legG"), ("colonne $=$ valence plus $10$", LV)]))
POINTS["c4"] = {"Z": _Z4, "valence": [valence(z) for z in _Z4], "colonne": [int(COLS[position(z)[1]]) for z in _Z4]}

# c5 : déroulé de la boucle pour Z = 12
_lig = [["\\texttt{i}", "\\texttt{s[i]}", "\\texttt{n}", "\\texttt{Z} après", "ajout"]]
_Zr = 12
_tours = []
for _i, (_nom, _cap) in enumerate(SOUS):
    _n = min(_Zr, _cap)
    _Zr -= _n
    _tours.append((_nom, _n, _Zr))
    _lig.append([f"${_i}$", f"\\texttt{{{_nom}}}", f"${_n}$", f"${_Zr}$", "oui" if _n else "non"])
_t, _w, _b = tableau(_lig, [0.9, 1.3, 0.9, 1.6, 1.3], h=0.5, verts={(i, 4) for i in range(1, 5)}, oranges={(5, 4)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("affiche \\texttt{1s2 2s2 2p6 3s2} puis \\texttt{4}", "legN"),
                                                        ("$4$ sous-couches, mais $2$ électrons de valence", LV)]))
POINTS["c5"] = {"tours": _tours}

# ====================================================================== épreuve : l'oxygène des glaces
_c = ""
for _k in range(10):
    _c += f"\\fill[{'cyan!7' if _k % 2 else 'cyan!16'}] (0,{f(0.3 * _k)}) rectangle (0.9,{f(0.3 * (_k + 1))});\n"
_c += "\\draw[otInk!60,line width=0.6pt] (0,0) rectangle (0.9,3.0);\n"
_c += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=1.8mm]}}] (-0.3,2.9) -- (-0.3,0.1);\n"
_c += noeud(-0.4, 1.5, "profondeur", "petit,text=otMuted,rotate=90", "south")
_c += noeud(1.15, 2.85, "neige récente", "petit,text=otMuted", "west") + noeud(1.15, 0.15, "glace ancienne", "petit,text=otMuted", "west")
_c += boite(3.3, 1.5, r"oxygène 16 : $^{16}_{8}\text{O}$\\oxygène 18 : $^{18}_{8}\text{O}$", w=2.9, h=1.1)
FIGURES["ex_enonce"] = fig(_c + notes(-0.6, -0.2, [("carotte de glace (échelle non respectée)", "legG")]))
POINTS["epreuve"] = {"O16": (8, 8), "O18": (8, 10)}

# x1 : composition de l'oxygène 18
_c = noyau(0.6, 0.0, 8, 10, r=0.11, c=0.135)
_c += noeud(1.4, 0.2, "$8$ protons (rouge)", "petit", "west") + noeud(1.4, -0.2, "$10$ neutrons (gris)", "petit", "west")
FIGURES["x1_corrige"] = fig(_c + notes(-0.1, -0.8, [("$N = A - Z = 18 - 8 = 10$", LV), ("$8$ électrons : l’atome est neutre", LV)]))
POINTS["x1"] = {"dessin": nb_dessin(8, 10)}

# x2 : deux isotopes
_c = noyau(0.8, 0.0, 8, 8, r=0.1, c=0.122) + noyau(3.4, 0.0, 8, 10, r=0.1, c=0.122)
_c += noeud(0.8, -0.72, r"$^{16}_{8}\text{O}$ : $8$ p, $8$ n", "petit", "north")
_c += noeud(3.4, -0.72, r"$^{18}_{8}\text{O}$ : $8$ p, $10$ n", "petit", "north")
_c += legende_pn(0.3, -1.35)
FIGURES["x2_corrige"] = fig(_c + notes(-0.1, -1.65, [("même $Z = 8$ : même élément, l’oxygène", LV), ("$A$ différents : deux isotopes", LV)]))
POINTS["x2"] = {"O16": nb_dessin(8, 8), "O18": nb_dessin(8, 10)}

# x3 : masse d'un atome d'oxygène 18
_c = noyau(0.5, 0.0, 8, 10, r=0.09, c=0.11) + noeud(0.5, -0.6, "$18$ nucléons", "petit", "north")
_c += fleche(1.15, 0.0, 1.9, 0.0) + noeud(1.525, 0.08, "$\\times\\, m_{\\text{n}}$", "petit,text=otNavy", "south")
_c += bvert(3.6, 0.0, "$m \\approx 3{,}01 \\times 10^{-26}$ kg", w=3.3)
FIGURES["x3_corrige"] = fig(_c + notes(-0.2, -1.15, [(r"$18 \times 1{,}67 \times 10^{-27} = 30{,}06 \times 10^{-27}$ kg", LV),
                                                     ("électrons : masse négligeable", "legG")]))
POINTS["x3"] = {"m": 18 * 1.67e-27}

# x4 : configuration de l'oxygène
_c, _h = couches_q(8, titre="oxygène, $Z = 8$ : $8$ électrons")
FIGURES["x4_corrige"] = fig(_c + notes(-0.55, -0.2, [("$1s^2\\,2s^2\\,2p^4$ : $2 + 2 + 4 = 8$", LV), ("$Z = 8$ électrons, et non $A = 18$", "legO")]))
POINTS["x4"] = {"conf": configuration(8)}

# x5 : position de l'oxygène
_c, _w, _b = mini_tab(texte={8: "O"}, verts={8})
FIGURES["x5_corrige"] = fig(_c + notes(-0.3, _b - 0.15, [("couche externe $n = 2$ : période $2$", LV),
                                                         ("$2 + 4 = 6$ électrons : colonne $16$", LV),
                                                         ("fin en $2p$ : bloc p", LV)]))
POINTS["x5"] = {"position": position(8), "valence": valence(8)}

# x6 : une bille de 2 mm et un atome de 40 m
_c = "\\draw[otNavy,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0) circle (1.2);\n\\fill[red!60] (0,0) circle (0.05);\n"
_c += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=1.8mm]}}] (0.06,0.035) -- (1.039,0.6);\n"
_c += noeud(1.3, 0.75, "rayon de l’atome : $40$ m", f"petit,text={VD}", "west")
_c += rappel(0.04, -0.05, 1.3, -0.55, "noyau : bille de $2$ mm", "petit,text=red!65!black")
FIGURES["x6_corrige"] = fig(_c + notes(-1.25, -1.35, [(r"$\dfrac{6{,}0 \times 10^{-11}}{3{,}0 \times 10^{-15}} = 2{,}0 \times 10^{4}$", LV)])
                            + notes(-1.25, -2.4, [("$2 \\times 20\\,000 = 40\\,000$ mm $= 40$ m", LV),
                                                  ("échelle non respectée", "legG")]))
POINTS["x6"] = {"rapport": 6.0e-11 / 3.0e-15, "rayon_m": 2 * (6.0e-11 / 3.0e-15) / 1000}

# x7 : oxygène et soufre, même colonne
_c = noeud(0.35, 0.05, "16", "petit,text=otMuted", "south")
for _k, (_s, _z) in enumerate((("O", 8), ("S", 16))):
    _y = -0.7 * _k
    _c += f"\\filldraw[fill=otGreen!16,draw=otInk!55,line width=0.5pt] (0,{f(_y)}) rectangle (0.7,{f(_y - 0.7)});\n"
    _c += noeud(0.35, _y - 0.35, _s, f"cel,text={VD}")
    _c += noeud(-0.06, _y - 0.35, str(_k + 2), "petit,text=otMuted", "east")
_c += noeud(0.85, -0.35, "$1s^2\\,2s^2\\,2p^4$ : $6$ de valence ($n = 2$)", "petit", "west")
_c += noeud(0.85, -1.05, "$\\ldots\\,3s^2\\,3p^4$ : $6$ de valence ($n = 3$)", "petit", "west")
FIGURES["x7_corrige"] = fig(_c + notes(-0.4, -1.6, [("même colonne : même nombre", LV), ("d’électrons de valence, même famille", LV)]))
POINTS["x7"] = {"valences": (valence(8), valence(16)), "colonnes": (position(8)[1], position(16)[1])}

# x8 : verdicts du programme
_lig = [["affirmation", "justification", "verdict"],
        ["\\texttt{N} : électrons", "\\texttt{A - 8} : neutrons", "fausse"],
        ["deux lignes", "\\texttt{A} vaut $16$ puis $18$", "vraie"],
        ["\\texttt{16 8 2.67}", "$2{,}67 \\times 10^{-26}$ kg", "vraie"],
        ["même masse", "\\texttt{18 10 3.01}", "fausse"],
        ["le $8$ est $Z$", "$Z = 8$ protons", "vraie"]]
_t, _w, _b = tableau(_lig, [2.3, 2.6, 1.4], h=0.6, verts={(2, 2), (3, 2), (5, 2)}, oranges={(1, 2), (4, 2)}, st_corps="petit")
FIGURES["x8_corrige"] = fig(_t)
POINTS["x8"] = [False, True, True, False, True]

for _n in ("ex_enonce",):
    assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and VD not in FIGURES[_n], _n
