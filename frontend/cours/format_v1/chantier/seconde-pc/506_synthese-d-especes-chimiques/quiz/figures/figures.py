# -*- coding: utf-8 -*-
r"""Figures du quiz « Synthèse d'espèces chimiques » (physique-chimie Seconde, notion 506).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Verrerie et pictogrammes repris du cours (../../figures/figures.py : montage à reflux, ampoule, Büchner, plaques de
chromatographie à l'échelle, pictogrammes) ; quatre pictogrammes ajoutés (corrosif, comburant, environnement, gaz sous
pression) ; énoncés sans vert ; corrigés avec le vert ; largeur ≤ 6,5 cm ; aucun texte posé sur un trait.
Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig506_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
picto, losange, plaque, cote, ampoule, buchner = _cours.picto, _cours.losange, _cours.plaque, _cours.cote, _cours.ampoule, _cours.buchner
ballon_reflux, refrigerant, fleches_eau, lab_gauche, CIBLES = (_cours.ballon_reflux, _cours.refrigerant, _cours.fleches_eau,
                                                               _cours.lab_gauche, _cours.CIBLES)
T_HAUT = _cours.T_HAUT

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  rappel/.style={otMuted,line width=0.45pt},
  proj/.style={otMuted,line width=0.45pt,dashed},
  verre/.style={otInk!75,line width=0.8pt},
  num/.style={circle,draw=otNavy,fill=white,line width=0.6pt,inner sep=0.5pt,minimum size=4.4mm,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otNavy},
  eauF/.style={blue!60!black,line width=1.0pt,-{Stealth[length=2.2mm]}},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flG/.style={otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}},
  flV/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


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


def vchaine(items, ops, larg=4.0, dy=1.2, x=0.0, y=0.0):
    """Chaîne de calcul verticale : boîtes (la dernière en vert) reliées par des flèches, opération à droite."""
    s = ""
    for k, t in enumerate(items):
        yk = y - dy * k
        s += bvert(x, yk, t, larg) if k == len(items) - 1 else boite(x, yk, t, w=larg)
    for k, op in enumerate(ops):
        y0, y1 = y - dy * k - 0.33, y - dy * (k + 1) + 0.33
        s += fleche(x, y0, x, y1, "flV")
        s += noeud(x + 0.15, (y0 + y1) / 2, op, "cel", "west")
    return s


def sans_cadre(code):
    """Retire \\begin{tikzpicture} et \\end{tikzpicture} d'une figure complète du cours."""
    return code.replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")


# ---------------------------------------------------------------- pictogrammes ajoutés (dans le losange du cours)
def corrosif(x, y):
    s = losange(x, y)
    for sg in (-1, 1):
        s += f"\\draw[black,line width=2.6pt,line cap=round] ({f(x + sg * 0.24)},{f(y + 0.36)}) -- ({f(x + sg * 0.07)},{f(y + 0.22)});\n"
        for yy in (0.1, -0.01):
            s += f"\\fill[black] ({f(x + sg * 0.1)},{f(y + yy)}) circle (0.032);\n"
    s += f"\\fill[black] ({f(x - 0.36)},{f(y - 0.22)}) rectangle ({f(x - 0.05)},{f(y - 0.1)});\n"
    s += f"\\fill[white] ({f(x - 0.2)},{f(y - 0.1)}) circle (0.05);\n"
    s += f"\\fill[black,rounded corners=1.5pt] ({f(x + 0.05)},{f(y - 0.22)}) rectangle ({f(x + 0.34)},{f(y - 0.1)});\n"
    for k in range(4):
        s += f"\\fill[black,rounded corners=1pt] ({f(x + 0.08 + 0.065 * k)},{f(y - 0.12)}) rectangle ({f(x + 0.125 + 0.065 * k)},{f(y - 0.03)});\n"
    s += f"\\fill[white] ({f(x + 0.22)},{f(y - 0.1)}) circle (0.04);\n"
    s += f"\\fill[black] ({f(x - 0.3)},{f(y - 0.34)}) rectangle ({f(x + 0.3)},{f(y - 0.28)});\n"
    return s


def comburant(x, y):
    s = losange(x, y)
    s += f"\\draw[black,line width=2.4pt] ({f(x)},{f(y - 0.2)}) circle (0.15);\n"
    s += (f"\\fill[black] ({f(x - 0.15)},{f(y + 0.0)}) .. controls ({f(x - 0.24)},{f(y + 0.15)}) and ({f(x - 0.09)},{f(y + 0.25)}) .. "
          f"({f(x - 0.03)},{f(y + 0.46)}) .. controls ({f(x + 0.05)},{f(y + 0.3)}) and ({f(x + 0.23)},{f(y + 0.2)}) .. ({f(x + 0.16)},{f(y + 0.0)}) -- cycle;\n")
    s += f"\\fill[black] ({f(x - 0.22)},{f(y - 0.46)}) rectangle ({f(x + 0.22)},{f(y - 0.41)});\n"
    return s


def environnement(x, y):
    s = losange(x, y)
    s += f"\\draw[black,line width=1.6pt] ({f(x - 0.42)},{f(y - 0.1)}) -- ({f(x + 0.42)},{f(y - 0.1)});\n"
    s += f"\\draw[black,line width=2.2pt] ({f(x - 0.18)},{f(y - 0.1)}) -- ({f(x - 0.18)},{f(y + 0.38)});\n"
    for x1, y1, x2, y2 in ((-0.18, 0.12, -0.33, 0.24), (-0.18, 0.2, -0.04, 0.32), (-0.18, 0.3, -0.27, 0.4), (-0.11, 0.26, -0.06, 0.4)):
        s += f"\\draw[black,line width=1.3pt,line cap=round] ({f(x + x1)},{f(y + y1)}) -- ({f(x + x2)},{f(y + y2)});\n"
    s += f"\\fill[black] ({f(x + 0.05)},{f(y - 0.27)}) ellipse (0.15 and 0.065);\n"
    s += f"\\fill[black] ({f(x + 0.18)},{f(y - 0.27)}) -- ({f(x + 0.29)},{f(y - 0.2)}) -- ({f(x + 0.29)},{f(y - 0.34)}) -- cycle;\n"
    s += f"\\fill[white] ({f(x - 0.05)},{f(y - 0.255)}) circle (0.02);\n"
    return s


def gaz(x, y):
    s = losange(x, y)
    s += f"\\fill[black,rounded corners=3pt] ({f(x - 0.38)},{f(y - 0.14)}) rectangle ({f(x + 0.26)},{f(y + 0.14)});\n"
    s += f"\\fill[black] ({f(x + 0.24)},{f(y - 0.06)}) rectangle ({f(x + 0.35)},{f(y + 0.06)});\n"
    s += f"\\fill[black] ({f(x + 0.35)},{f(y - 0.1)}) rectangle ({f(x + 0.41)},{f(y + 0.1)});\n"
    return s


NOUVEAUX = [(corrosif, "corrosif"), (comburant, "comburant"), (environnement, "dangereux pour\\\\l’environnement"),
            (gaz, "gaz sous\\\\pression")]

# ====================================================================== quiz 1
# a1 : le linalol fabriqué en usine
FIGURES["a1_corrige"] = fig(vchaine(["fabriqué en usine", "présent dans la lavande", "synthétique et identique"],
                                    ["oui : synthétique", "oui : pas artificiel"], larg=5.0))

# a2 : l'huile de girofle
_c = picto("exclamation", 0, 0)
_c += noeud(0.95, 0.25, "huile de girofle :", "legG", "west") + noeud(0.95, -0.25, "irritante (peau, yeux)", LV, "west")
_c += notes(-0.75, -0.95, [("naturelle ne veut pas dire", LV), ("sans danger", LV)])
FIGURES["a2_corrige"] = fig(_c)

# a3 : masse de fleurs de lavande
HUILE, LINA = 0.010, 0.30
_m_huile = 1.0 / LINA
_m_fleurs = _m_huile / HUILE
FIGURES["a3_corrige"] = fig(vchaine(["$1{,}0$ kg de linalol", f"${_m_huile:.1f}$ kg d’huile essentielle".replace(".", "{,}"),
                                     f"${_m_fleurs / 100:.1f} \\times 10^{{2}}$ kg de fleurs".replace(".", "{,}")],
                                    ["$\\div\\ 0{,}30$ ($30$ \\% de linalol)", "$\\div\\ 0{,}010$ ($1$ \\% d’huile)"], larg=4.2))
POINTS["a3"] = {"huile": _m_huile, "fleurs": _m_fleurs}

# a4 : quatre pictogrammes (énoncé numéroté ; corrigé légendé)
_e, _k = "", ""
for i, (fn, sens) in enumerate(NOUVEAUX):
    x, y = 3.0 * (i % 2), -2.3 * (i // 2)
    _e += fn(x, y) + f"\\node[num] at ({f(x + 1.05)},{f(y)}) {{{i + 1}}};\n"
    _k += fn(x, y) + noeud(x, y - 0.85, f"{i + 1} : {sens}", LV, "north")
FIGURES["a4_enonce"] = fig(_e)
FIGURES["a4_corrige"] = fig(_k)
POINTS["a4"] = [s for _, s in NOUVEAUX]

# a5 : l'étiquette du toluène
TOLUENE = ["flamme", "exclamation", "sante"]
_c = "\\filldraw[fill=white,draw=otInk!55,line width=0.7pt,rounded corners=3pt] (-0.15,-1.0) rectangle (5.4,1.75);\n"
_c += noeud(2.62, 1.38, "Toluène $\\mathrm{C_7H_8}$", "leg")
for i, p in enumerate(TOLUENE):
    _c += picto(p, 0.9 + 1.72 * i, 0.15)
FIGURES["a5_enonce"] = fig(_c)
_c = ""
for i, (p, t1, t2) in enumerate((("flamme", "inflammable :", "aucune flamme ni chaleur"), ("exclamation", "nocif, irritant :", "gants et lunettes"),
                                  ("sante", "danger grave :", "hotte, gants, lunettes"))):
    y = -1.8 * i
    _c += picto(p, 0, y) + noeud(0.95, y + 0.25, t1, "legG", "west") + noeud(0.95, y - 0.25, t2, LV, "west")
_c += notes(-0.75, -4.55, [("jamais sentir au-dessus du flacon", "legO")])
FIGURES["a5_corrige"] = fig(_c)
POINTS["a5"] = TOLUENE

# ====================================================================== quiz 2
# b1 : chauffer accélère, la quantité finale ne change pas
_AX1 = ("\\begin{axis}[otWeb, grid=none, axis lines=left, width=6.2cm, height=4.3cm, xmin=0, xmax=62, ymin=0, ymax=0.125, "
        "xtick={20,40,60}, ytick=\\empty, xlabel={$t$ (min)}, ylabel={produit formé}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-6pt}]\n")
_c = _AX1 + f"\\addplot[{VD},line width=1.3pt,domain=0:60,samples=80] {{0.1*(1-exp(-x/6))}};\n"
_c += "\\addplot[otMuted,line width=1.2pt,domain=0:60,samples=60] {0.1*(1-exp(-x/150))};\n"
_c += "\\draw[proj] (axis cs:0,0.1) -- (axis cs:60,0.1);\n"
_c += f"\\node[legV,anchor=south] at (axis cs:40,0.104) {{à reflux (chaud)}};\n"
_c += "\\node[legG,anchor=south west] at (axis cs:30,0.045) {à $20$ °C};\n\\end{axis}\n"
FIGURES["b1_corrige"] = fig(_c + notes(-0.4, -1.1, [("même quantité finale, atteinte plus vite", LV)]))
POINTS["b1"] = {"tau_chaud": 6, "tau_froid": 150}

# b2 : bidon de récupération, pas l'évier
_c = "\\draw[otInk!70,line width=0.9pt] (0,1.0) -- (0.2,0.2) -- (1.6,0.2) -- (1.8,1.0);\n"
_c += "\\draw[otInk!70,line width=0.9pt] (1.55,1.0) -- (1.55,1.55) -- (1.15,1.55) -- (1.15,1.4);\n"
_c += f"\\draw[{OR},line width=2pt] (0.35,0.35) -- (1.45,1.25) (0.35,1.25) -- (1.45,0.35);\n"
_c += noeud(0.9, 0.05, "évier :\\\\jamais", "legO", "north")
_c += "\\filldraw[fill=otGreen!15,draw=otGreenDark,line width=0.9pt,rounded corners=3pt] (2.7,0.2) rectangle (4.5,1.45);\n"
_c += "\\draw[otGreenDark,line width=0.9pt] (3.0,1.45) -- (3.0,1.67) -- (3.6,1.67) -- (3.6,1.45);\n"
_c += "\\filldraw[fill=otGreenDark,draw=otGreenDark] (3.95,1.45) rectangle (4.2,1.6);\n"
_c += noeud(3.6, 0.8, "solvants\\\\organiques", "petit,text=otGreenDark")
_c += noeud(3.6, 0.05, "bidon de\\\\récupération", LV, "north")
FIGURES["b2_corrige"] = fig(_c)

# b3 : densité du butanoate d'éthyle
M3, V3 = 22.0, 25.0
_rho = M3 / V3
FIGURES["b3_corrige"] = ampoule("ester\\\\$d = 0{,}88$", "eau\\\\$d = 1{,}00$", style=LV,
                                lab_extra=notes(-1.8, -1.35, [(f"$\\rho = 22{{,}}0 \\div 25{{,}}0 = {_rho:.3f}$ g/mL".replace(".", "{,}"), LV),
                                                              ("$d = 0{,}88 < 1$ : au-dessus de l’eau", LV)])) + "\n"
POINTS["b3"] = {"rho": _rho, "d": _rho / 1.00}

# b4 : le montage à reflux de bas en haut
_c = ballon_reflux(frac=0.5) + refrigerant() + fleches_eau(bon=True)
for (cle, txt) in (("support", "1 : support"), ("chauffe", "2 : chauffe-\\\\ballon"), ("ballon", "3 : ballon"), ("refrigerant", "4 : réfrigérant")):
    y, c = CIBLES[cle]
    _c += lab_gauche(y, c, txt, LV)
_c += noeud(0.3, T_HAUT, "5 : haut\\\\ouvert", LV, "west")
FIGURES["b4_corrige"] = fig(_c)
POINTS["b4"] = ["support", "chauffe-ballon", "ballon", "réfrigérant", "haut ouvert"]

# b5 : la filtration sous vide de l'acide cinnamique
_b = buchner(cor=True)
for a, b in (("{1 : entonnoir\\\\Büchner}", "{entonnoir\\\\Büchner}"), ("{2 : papier filtre}", "{papier filtre}"),
             ("{4 : fiole\\\\à vide}", "{fiole\\\\à vide}"), ("[leg,anchor=east] at (-1.5,0.22) {5 : filtrat}", "[legV,anchor=east] at (-1.5,0.22) {filtrat}"),
             ("[leg,anchor=south] at (0.0,4.0) {3 : cristaux d’aspirine}", "[legV,anchor=south] at (0.0,4.0) {cristaux d’acide cinnamique}"),
             ("{6 : vers la\\\\trompe à eau}", "{vers la\\\\trompe}")):
    assert _b.count(a) == 1, a
    _b = _b.replace(a, b)
FIGURES["b5_corrige"] = _b.replace("\\end{tikzpicture}", notes(-1.6, -0.25, [("lavage à l’eau glacée,", LV), ("puis séchage à l’étuve", LV)])
                                   + "\\end{tikzpicture}\n")

# ====================================================================== quiz 3
# c1 : un produit P et sa référence R
H1, FRONT1 = 3.3, 5.5
CCM_C1 = dict(depots=[[H1], [H1]], front=FRONT1, noms=["P", "R"], k=0.55, pas=1.2)
FIGURES["c1_enonce"] = plaque(**CCM_C1) + "\n"
FIGURES["c1_corrige"] = plaque(**CCM_C1, lignes=(H1,),
                               notes=notes(-0.1, -0.6, [("une seule tache, à la hauteur de R :", LV), ("même espèce, produit pur", LV)])) + "\n"
POINTS["c1"] = CCM_C1


# c2 : le camphre impur
def _xc(T):
    return (T - 158) * 0.19


_c = f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=1.8mm]}}] (0,0) -- ({f(_xc(191))},0);\n"
for T in (160, 170, 180, 190):
    _c += f"\\draw[otInk!70,line width=0.6pt] ({f(_xc(T))},-0.08) -- ({f(_xc(T))},0.08);\n" + noeud(_xc(T), -0.12, f"${T}$", "petit", "north")
_c += noeud(_xc(191), -0.12, "°C", "legG", "north west")
_c += f"\\draw[otNavy,line width=0.9pt] ({f(_xc(175))},0) -- ({f(_xc(175))},1.35);\n"
_c += noeud(_xc(175), 1.4, "camphre pur : $175$ °C", "legN", "south")
_c += fleche(_xc(175) - 0.05, 0.42, _xc(165), 0.42, "flV") + noeud((_xc(175) + _xc(165)) / 2, 0.52, "impur", LV, "south")
_c += notes(-0.1, -0.65, [("un solide impur commence à fondre", LV), ("en dessous de $175$ °C", LV)])
FIGURES["c2_corrige"] = fig(_c)
POINTS["c2"] = 175

# c3 : rapport frontal 4,8 / 7,5
FRONT3, D3 = 7.5, 4.8
K3 = 0.45


def _c3(cor):
    y0 = 1.0 * K3
    n = cote(-0.3, y0, (1.0 + FRONT3) * K3, "$D$") + cote(0.55, y0, (1.0 + D3) * K3, "$d$")
    if cor:
        n += noeud(2.5, (1.0 + D3) * K3, f"$R_f = 4{{,}}8 \\div 7{{,}}5 = {D3 / FRONT3:.2f}$".replace(".", "{,}"), LV, "west")
    return plaque([[D3]], FRONT3, ["P"], k=K3, pas=1.6, notes=n) + "\n"


FIGURES["c3_enonce"] = _c3(False)
FIGURES["c3_corrige"] = _c3(True)
POINTS["c3"] = {"D": FRONT3, "d": D3}

# c4 : quatre mélanges pour le butanoate d'éthyle
C4 = [(0.20, 0.10), (0.15, 0.40), (0.30, 0.30), (0.05, 0.50)]


def _lim(a, e):
    return "les deux" if abs(a - e) < 1e-12 else ("acide" if a < e else "éthanol")


_lig = [["acide", "éthanol", "limitant", "ester max"]]
_lig += [[f"${a:.2f}$".replace(".", "{,}"), f"${e:.2f}$".replace(".", "{,}"), _lim(a, e), f"${min(a, e):.2f}$".replace(".", "{,}")] for a, e in C4]
_t, _w, _b = tableau(_lig, [1.25, 1.55, 1.6, 2.0], verts={(i, 3) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("quantités en mol ; coefficients égaux à $1$", "legG"),
                                                        ("ester max = réactif limitant", LV)]))
POINTS["c4"] = [(a, e, min(a, e)) for a, e in C4]

# c5 : déroulé du programme de comparaison
D5, REF5, T5 = 7.0, 0.7, [2.1, 4.9]
_rows = [(d, round(d / D5, 2)) for d in T5]
_lig = [["\\texttt{d}", "\\texttt{Rf}", "\\texttt{Rf == ref}"]]
_lig += [[f"\\texttt{{{d}}}", f"\\texttt{{{rf}}}", f"\\texttt{{{rf == REF5}}}"] for d, rf in _rows]
_t, _w, _b = tableau(_lig, [1.2, 1.2, 2.2], verts={(2, 2)})
FIGURES["c5_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("tache à $4{,}9$ cm : l’espèce attendue", LV), ("deux taches : produit impur", "legO")]))
POINTS["c5"] = {"lignes": [f"{rf} {rf == REF5}" for _, rf in _rows]}

# ====================================================================== épreuve : l'huile de gaulthérie
FRONT_X = 6.5
H_ESTER, H_ACIDE = 3.9, 1.3
DEPOTS_X = [[H_ACIDE, H_ESTER], [0.7, H_ESTER, 5.2], [H_ESTER], [H_ACIDE]]
KX, PASX = 0.5, 0.9
_larg = PASX * 4 + 0.6
_yf, _y0 = (1.0 + FRONT_X) * KX, 1.0 * KX
_etiq = (f"\\draw[rappel] ({f(_larg)},{f(_yf)}) -- ({f(_larg + 0.25)},{f(_yf)});\n" + noeud(_larg + 0.28, _yf, "front", "legN", "west")
         + f"\\draw[rappel] ({f(_larg)},{f(_y0)}) -- ({f(_larg + 0.25)},{f(_y0)});\n" + noeud(_larg + 0.28, _y0, "ligne\\\\de dépôt", "leg", "west"))
CCM_X = dict(depots=DEPOTS_X, front=FRONT_X, noms=["S", "N", "R", "A"], k=KX, pas=PASX, etiq_droite=False)
FIGURES["ex_enonce"] = plaque(**CCM_X, notes=_etiq) + "\n"
POINTS["epreuve"] = {"front": FRONT_X, "depots": DEPOTS_X}

# x1 : même espèce, deux origines
_c = boite(1.35, 0, "extraite de\\\\la gaulthérie", w=2.7, h=0.95) + boite(4.35, 0, "fabriquée au\\\\laboratoire", w=2.7, h=0.95)
_c += fleche(1.35, -0.55, 2.45, -1.3, "flV") + fleche(4.35, -0.55, 3.25, -1.3, "flV")
_c += bvert(2.85, -1.75, "même espèce : $\\mathrm{C_8H_8O_3}$,\\\\mêmes propriétés", 5.7, h=0.9)
_c += notes(-0.1, -2.4, [("fabriquée : espèce synthétique ;", LV), ("dans la nature : pas artificielle", LV)])
FIGURES["x1_corrige"] = fig(_c)

# x2 : l'acide sulfurique corrosif
_c = corrosif(0, 0)
_c += noeud(0.95, 0.25, "corrosif :", "legG", "west") + noeud(0.95, -0.25, "gants, lunettes, blouse", LV, "west")
_c += notes(-0.75, -0.95, [("même pour quelques gouttes", LV)])
FIGURES["x2_corrige"] = fig(_c)

# x3 : le réfrigérant condense les vapeurs
_c = ballon_reflux(frac=0.5) + refrigerant() + fleches_eau(bon=True)
_c += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=1.6mm]}}] (0,3.15) -- (0,4.05);\n"
_c += "\\draw[rappel] (1.45,4.45) -- (0.0,4.45);\n\\fill[otMuted] (0.0,4.45) circle (0.025);\n"
_c += noeud(1.5, 4.45, "les vapeurs se\\\\condensent et\\\\retombent", LV, "west")
_c += noeud(0.3, T_HAUT, "haut ouvert", "legG", "west")
FIGURES["x3_corrige"] = fig(_c)

# x4 : le salicylate de méthyle en bas
D_ESTER, D_AQ = 1.18, 1.0
FIGURES["x4_corrige"] = ampoule("phase aqueuse\\\\$d \\approx 1{,}0$", "ester, produit S\\\\$d = 1{,}18$", style=LV,
                                lab_extra=notes(-1.8, -1.35, [("$1{,}18 > 1{,}0$ : l’ester est dessous,", LV), ("on le recueille par le robinet", LV)])) + "\n"
# l'ester (phase organique, teinte orangée) est la phase du bas : on échange les deux teintes du cours
_a4 = FIGURES["x4_corrige"]
for _av, _ap in (("\\fill[otNavy!14]", "@BAS@"), ("\\fill[otOrange!22]", "\\fill[otNavy!14]"), ("@BAS@", "\\fill[otOrange!22]"),
                 ("\\draw[otOrange!70!black,line width=0.5pt]", "\\draw[otNavy!45,line width=0.5pt]"),
                 ("\\fill[otNavy!8] (-0.62", "\\fill[otOrange!14] (-0.62")):
    assert _av in _a4, _av
    _a4 = _a4.replace(_av, _ap)
FIGURES["x4_corrige"] = _a4
POINTS["x4"] = {"ester": D_ESTER, "aqueuse": D_AQ}

# x5 : rapport frontal de la tache du produit
_n5 = cote(-0.3, _y0, _yf, "$D$") + cote(0.42, _y0, (1.0 + H_ESTER) * KX, "$d$")
_n5 += _etiq + notes(-0.1, -0.6, [("$R_f = 3{,}9 \\div 6{,}5 = 0{,}60$", LV)])
FIGURES["x5_corrige"] = plaque(**CCM_X, lignes=(H_ESTER,), notes=_n5) + "\n"

# x6 : lecture du chromatogramme
FIGURES["x6_corrige"] = plaque(**CCM_X, lignes=(H_ACIDE, H_ESTER),
                               notes=_etiq + notes(-0.1, -0.6, [("à $3{,}9$ cm : l’ester (S, N, R)", LV), ("à $1{,}3$ cm : l’acide (S, A)", LV),
                                                                ("S : deux taches, impur", "legO")])) + "\n"

# x7 : quantité maximale de salicylate de méthyle
M_AC, M_MOL, NA, N_MET = 13.8e-3, 2.29e-25, 6.02e23, 0.50
_N = M_AC / M_MOL
_n = _N / NA
FIGURES["x7_corrige"] = fig(vchaine(["$m = 1{,}38 \\times 10^{-2}$ kg", f"$N = {_N / 1e22:.2f} \\times 10^{{22}}$ molécules".replace(".", "{,}"),
                                     f"$n = {_n:.3f}$ mol d’acide".replace(".", "{,}"), f"ester : au plus ${_n:.3f}$ mol".replace(".", "{,}")],
                                    ["$\\div\\ 2{,}29 \\times 10^{-25}$ kg", "$\\div\\ N_A$", "acide limitant"], larg=4.6))
POINTS["x7"] = {"N": _N, "n": _n}

# x8 : déroulé du programme
_rows8 = []
for n_ac in (0.10, 0.30, 0.60):
    x = min(n_ac, N_MET)
    _rows8.append((n_ac, x, round(N_MET - x, 2), "acide" if n_ac < N_MET else "méthanol"))
_lig = [["\\texttt{n\\_ac}", "\\texttt{x}", "\\texttt{reste}", "limitant"]]
_lig += [[f"\\texttt{{{a}}}", f"\\texttt{{{b}}}", f"\\texttt{{{c}}}", d] for a, b, c, d in _rows8]
_t, _w, _b = tableau(_lig, [1.2, 0.9, 1.8, 2.2], verts={(i, 3) for i in range(1, 4)})
FIGURES["x8_corrige"] = fig(_t + notes(-0.1, _b - 0.1, [("\\texttt{reste} : méthanol restant", LV), ("trois lignes affichées", "legG")]))
POINTS["x8"] = {"lignes": [f"{a} {b} {c}" for a, b, c, _ in _rows8]}
