# -*- coding: utf-8 -*-
r"""Figures du quiz « Les ions et le pH » (physique-chimie 3e, notion 520).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Ions dessinés avec petit_atome() du cours (noyau + électrons comptés un par un, recomptés par verif_quiz.py) ;
échelle de pH de 0 à 14 à l'échelle (PHX = 0,42 cm par unité), chaque solution placée à sa valeur ; barres de
précision à l'échelle (PREC = 2 cm par unité de pH) ; couleurs des précipités = celles des tests du cours ;
pictogrammes SGH du cours. Énoncés sans vert ; largeur ≤ 6,6 cm ; aucun texte posé sur un trait.
Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig520_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
petit_atome, tube = _cours.petit_atome, _cours.tube
picto_corrosif, picto_inflammable, picto_toxique = _cours.picto_corrosif, _cours.picto_inflammable, _cours.picto_toxique
C_E = _cours.C_E
COUL_TEST = {t[0]: t[2] for t in _cours.TESTS}          # couleurs des précipités du cours

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "leg,text=otGreenDark"
LO = "leg,text=otOrange!80!black"
LN = "leg,text=otNavy"
LG = "leg,text=otMuted"

# Données relues par verif_quiz.py
IONS = {                       # (Z, électrons de l'atome, électrons de l'ion)
    "a1": (19, 19, 18),        # K+
    "a2": (9, 9, 10),          # F-
    "a3": (13, 13, 10),        # Al3+
    "x1": (1, 1, 0),           # H+
}
PH = {"tomate": 4.2, "cafe": 5.0, "orange": 3.5, "lessive": 10.5, "sol": 5.2, "D": 1.3, "D_dilue": 2.3}
PLAGE_B5 = (4.5, 5.5)
PHX = 0.42                     # cm par unité de pH (échelle 0-14)
PREC = 2.0                     # cm par unité de pH (barres de précision)


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


FLV = f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}"


def rappel(x0, y0, x1, y1):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def coche(x, y):
    return (f"\\draw[{VD},line width=1.2pt,line join=round] ({f(x - .11)},{f(y + .01)}) -- ({f(x - .03)},{f(y - .08)}) "
            f"-- ({f(x + .12)},{f(y + .13)});\n")


def croix(x, y):
    return (f"\\draw[{OR},line width=1.2pt] ({f(x - .09)},{f(y - .09)}) -- ({f(x + .09)},{f(y + .09)});\n"
            f"\\draw[{OR},line width=1.2pt] ({f(x - .09)},{f(y + .09)}) -- ({f(x + .09)},{f(y - .09)});\n")


def verdicts(lignes, dy=0.56):
    s = ""
    for k, (t, ok) in enumerate(lignes):
        y = -dy * k
        s += (coche if ok else croix)(0, y)
        s += noeud(0.3, y, t, LV if ok else LO, "west")
    return s


# ---------------------------------------------------------------- ions (électrons comptés)
def pl(n, mot):
    """Accord en français : 0 et 1 au singulier."""
    return f"${n}$ {mot}{'s' if n > 1 else ''}"


def composition(x, Z, ne):
    return noeud(x, -0.75, f"{pl(Z, 'proton')}\\\\{pl(ne, 'électron')}", "leg", "north")


def transfo(Z, ne_a, ne_i, nom_a, nom_i, x_ion=4.5):
    s = petit_atome(0, 0, Z, ne_a, txt=False) + composition(0, Z, ne_a) + noeud(0, 0.78, nom_a, LN, "south")
    d = ne_a - ne_i
    lab = f"perd {pl(d, 'électron')}" if d > 0 else f"gagne {pl(-d, 'électron')}"
    s += fleche(0.85, -0.1, x_ion - 0.85, -0.1) + noeud(x_ion / 2, -0.02, lab, LN, "south")
    s += petit_atome(x_ion, 0, Z, ne_i, txt=False) + composition(x_ion, Z, ne_i) + noeud(x_ion, 0.78, nom_i, LV, "south")
    return s


# ---------------------------------------------------------------- échelle de pH (0 à 14)
def x_ph(p):
    return p * PHX


def echelle(zones=True):
    s = ""
    for k in range(14):
        c = f"red!{int(70 - 9 * k)}!yellow" if k < 7 else f"blue!{int(10 + 8 * (k - 7))}!green!60"
        s += f"\\fill[{c}] ({f(x_ph(k))},0) rectangle ({f(x_ph(k + 1))},0.3);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) rectangle ({f(x_ph(14))},0.3);\n"
    for k in range(15):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(x_ph(k))},0) -- ({f(x_ph(k))},-0.08);\n"
        if k % 2 == 0:
            s += noeud(x_ph(k), -0.1, f"${k}$", "leg", "north")
    s += noeud(x_ph(14) + 0.12, -0.1, "pH", "leg", "north west")
    if zones:
        s += noeud(x_ph(3.5), -0.62, "acide", "legR", "north") + noeud(x_ph(7), -0.62, "neutre", "legV", "north")
        s += noeud(x_ph(10.5), -0.62, "basique", "legB", "north")
    return s


def repere(p, texte, x_lab=None, y_lab=0.75, st=LV):
    """Point à la valeur p sur l'échelle, relié à une étiquette au-dessus."""
    xl = x_ph(p) if x_lab is None else x_lab
    return (f"\\fill[otInk] ({f(x_ph(p))},0.3) circle (0.04);\n" + rappel(x_ph(p), 0.3, xl, y_lab)
            + noeud(xl, y_lab, texte, st, "south"))


# ====================================================================== quiz 1
def ion_fig(cle, nom_a, nom_i, lignes):
    Z, a, i = IONS[cle]
    return fig(transfo(Z, a, i, nom_a, nom_i) + notes(-0.7, -1.55, lignes))


FIGURES["a1_corrige"] = ion_fig("a1", "atome K", "ion K$^{+}$", [("$+19\\,e - 18\\,e = +e$ : ion positif", LV),
                                                                   ("les $19$ protons ne bougent pas", LN)])
FIGURES["a2_corrige"] = ion_fig("a2", "atome F", "ion F$^{-}$", [("un proton de moins ? non : toujours $9$", LO),
                                                                   ("$+9\\,e - 10\\,e = -e$ : un électron gagné", LV)])
FIGURES["a3_corrige"] = ion_fig("a3", "atome Al", "ion Al$^{3+}$", [("$13 - 3 = 10$ électrons", LV),
                                                                      ("$+13\\,e - 10\\,e = +3\\,e$", LV)])


def a4():
    s, _, bas = tableau([["ion", "l’atome a…"], ["Ag$^{+}$", "perdu $1$ électron"], ["Zn$^{2+}$", "perdu $2$ électrons"],
                         ["Br$^{-}$", "gagné $1$ électron"], ["S$^{2-}$", "gagné $2$ électrons"]], [2.2, 3.6],
                        verts={(1, 1), (2, 1), (3, 1), (4, 1)})
    s += notes(0, bas - 0.12, [("signe $+$ : électrons perdus", LN), ("signe $-$ : électrons gagnés", LN)])
    return fig(s)


def ion_rond(x, y, t, r, rem="otSky"):
    return f"\\filldraw[fill={rem},draw=otNavy,line width=0.6pt] ({f(x)},{f(y)}) circle ({r});\n" + noeud(x, y, t, "cel")


def a5():
    s = ion_rond(0, 0, "Al$^{3+}$", 0.42)
    for k in range(3):
        s += ion_rond(1.6 + 1.05 * k, 0, "Cl$^{-}$", 0.38)
    s += noeud(0.8, 0, "$+$", "leg")
    s += notes(-0.42, -0.65, [("charges : $+3$ et $3 \\times (-1) = -3$", LN), ("total : $0$, solution neutre", LV),
                              ("$3$ fois plus de Cl$^{-}$ : AlCl$_3$", LV)])
    return fig(s)


FIGURES["a4_corrige"] = a4()
FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2
def b1():
    s = echelle() + repere(PH["tomate"], "jus de tomate\\\\$4{,}2$")
    s += notes(0, -1.15, [("$4{,}2 < 7$ : acide", LV)])
    return fig(s)


def b2():
    s = echelle() + repere(PH["orange"], "jus d’orange\\\\$3{,}5$", x_lab=0.95)
    s += repere(PH["cafe"], "café\\\\$5{,}0$", x_lab=2.6, st=LN)
    s += notes(0, -1.15, [("$3{,}5 < 5{,}0$ : l’orange est plus acide", LV)])
    return fig(s)


def b3():
    s = echelle() + repere(PH["lessive"], "lessive\\\\$10{,}5$")
    s += notes(0, -1.15, [("$10{,}5 > 7$ : basique, ions HO$^{-}$ majoritaires", LV), ("diluée : le pH baisse vers $7$,", LV),
                          ("sans passer en dessous", LV)])
    return fig(s)


ETAPES_B4 = ["1. papier pH sur une soucoupe", "2. tige de verre dans le jus", "3. une goutte sur le papier",
             "4. comparer à l’échelle de teintes", "5. rincer la tige"]


def b4():
    s = ""
    for k, t in enumerate(ETAPES_B4):
        s += boite_t(0, -0.85 * k, t, 6.0, h=0.52, vert=True)
    for k in range(len(ETAPES_B4) - 1):
        s += fleche(0, -0.85 * k - 0.26, 0, -0.85 * (k + 1) + 0.26, FLV)
    return fig(s)


def barre(x0, y, longueur, couleur, texte, st):
    return (f"\\fill[{couleur}] ({f(x0)},{f(y)}) rectangle ({f(x0 + longueur)},{f(y + 0.22)});\n"
            + noeud(x0 + longueur + 0.15, y + 0.11, texte, st, "west"))


def b5():
    lo, hi = PLAGE_B5
    s = barre(0, 0, (hi - lo) * PREC, "otGreen!35", "plage voulue", LN)
    s += noeud(0, -0.05, f"${fr(lo)}$", "leg", "north") + noeud((hi - lo) * PREC, -0.05, f"${fr(hi)}$", "leg", "north")
    s += barre(0, -1.0, 1 * PREC, "otOrange!55", "papier pH :", LO) + noeud(2.15, -1.32, "à $1$ unité près", LO, "west")
    s += barre(0, -2.0, 0.1 * PREC, VD, "pH-mètre : au dixième", LV)
    s += notes(0, -2.45, [("papier pH : imprécision aussi", LO), ("large que toute la plage", LO),
                          ("le pH-mètre convient", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3
def tube_test(x, liquide, precipite):
    """Tube à essais du cours, liquide coloré au choix."""
    s = tube(x, 0, precipite)
    return s.replace("otNavy!8", liquide, 1)


def c1():
    s = tube(0, 0, COUL_TEST["Cl⁻"])
    s += noeud(0, 0.05, "+ nitrate\\\\d’argent", "leg", "north")
    s += notes(0.85, 1.6, [("nitrate d’argent → Cl$^{-}$", LV), ("soude → Cu$^{2+}$, Fe$^{2+}$, Fe$^{3+}$", LN),
                          ("oxalate d’ammonium → Ca$^{2+}$", LN), ("précipité blanc, noircit :", LV), ("ions chlorure", LV)])
    return fig(s)


C2 = [("Cu²⁺", "soude", "bleu", "Cu$^{2+}$"), ("Fe³⁺", "soude", "rouille", "Fe$^{3+}$"),
      ("Fe²⁺", "soude", "vert", "Fe$^{2+}$"), ("Ca²⁺", "oxalate", "blanc", "Ca$^{2+}$")]


def c2():
    s = ""
    for j, (cle, reactif, obs, nom) in enumerate(C2):
        x = 1.65 * j
        s += tube(x, 0, COUL_TEST[cle])
        s += noeud(x, 0.05, f"+ {reactif}", "leg", "north") + noeud(x, -0.42, obs, LN, "north")
        s += noeud(x, -0.95, nom, LV, "north")
    return fig(s)


def c3():
    s = tube_test(0, "blue!30", "blue!30")
    s += noeud(0, 0.05, "solution\\\\bleue", "leg", "north") + noeud(0, -0.85, "indice\\\\seulement", LO, "north")
    s += fleche(0.55, 0.9, 2.05, 0.9) + noeud(1.3, 0.98, "+ soude", LN, "south")
    s += tube(2.6, 0, COUL_TEST["Cu²⁺"])
    s += noeud(2.6, 0.05, "précipité\\\\bleu", "leg", "north") + noeud(2.6, -0.85, "preuve :\\\\Cu$^{2+}$", LV, "north")
    return fig(s)


def c4(cor=False):
    if not cor:
        return fig(picto_corrosif(0, 0, r=0.9))
    s = picto_corrosif(0, 0, r=0.62) + picto_inflammable(2.0, 0, r=0.62) + picto_toxique(4.0, 0, r=0.62)
    s += noeud(0, -0.75, "corrosif", LV, "north") + noeud(2.0, -0.75, "inflammable", LG, "north")
    s += noeud(4.0, -0.75, "toxique", LG, "north")
    s += notes(-0.62, -1.35, [("corrosif : attaque la peau,", LV), ("les yeux et des matériaux", LV)])
    return fig(s)


def monte(p0, p1, y=0.55, texte=""):
    s = fleche(x_ph(p0), y, x_ph(p1), y, FLV)
    return s + (noeud((x_ph(p0) + x_ph(p1)) / 2, y + 0.05, texte, LV, "south") if texte else "")


def c5():
    s = echelle() + f"\\fill[otInk] ({f(x_ph(PH['sol']))},0.3) circle (0.04);\n"
    s += monte(PH["sol"], 6.9, texte="chaux : le pH monte")
    s += notes(0, -1.15, [("terre : pH $5{,}2$, acide", LN), ("H$^{+}$ + base : neutralisation,", LV), ("le pH se rapproche de $7$", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_enonce"] = c4()
FIGURES["c4_corrige"] = c4(cor=True)
FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : l'acide chlorhydrique
def x_contexte():
    s, w, bas = tableau([["donnée", "valeur"], ["ions de la solution D", "H$^{+}$ et Cl$^{-}$"], ["pH de D (pH-mètre)", "$1{,}3$"],
                         ["hydrogène", "$Z = 1$"], ["chlore", "$Z = 17$"], ["flacon concentré", "pictogramme :"]],
                        [3.8, 2.6], h=0.55)
    s += picto_corrosif(w - 1.3, bas - 0.75, r=0.6)
    return fig(s)


def x1():
    Z, a, i = IONS["x1"]
    return fig(transfo(Z, a, i, "atome H", "ion H$^{+}$") + notes(-0.7, -1.55, [("$1 - 1 = 0$ électron :", LV),
                                                                                  ("il ne reste qu’un proton", LV)]))


def x2():
    s = ""
    for k in range(3):
        s += ion_rond(1.6 * k, 0.55, "H$^{+}$", 0.32) + ion_rond(1.6 * k, -0.35, "Cl$^{-}$", 0.38)
    s += notes(-0.38, -0.95, [("autant de H$^{+}$ que de Cl$^{-}$", LV), ("$+1 - 1 = 0$ par paire : neutre", LV)])
    return fig(s)


def x3():
    s = echelle() + repere(PH["D"], "solution D\\\\$1{,}3$")
    s += notes(0, -1.15, [("$1{,}3 < 7$ : très acide, H$^{+}$ majoritaires", LV), ("électriquement neutre ≠ pH $7$", LO)])
    return fig(s)


def x4():
    s = echelle() + repere(PH["D"], "D\\\\$1{,}3$", x_lab=0.25, st=LN) + monte(PH["D"], PH["D_dilue"], y=0.45)
    s += repere(PH["D_dilue"], "diluée\\\\$2{,}3$", x_lab=1.6)
    s += notes(0, -1.15, [("le pH monte, mais reste sous $7$", LV), ("$0{,}9$ ? non : le pH augmente", LO),
                          ("$7{,}0$ ou $8{,}5$ ? non : reste acide", LO)])
    return fig(s)


def x5():
    s = barre(0, 0, 1 * PREC, "otOrange!55", "papier pH :", LO) + noeud(2.15, -0.32, "environ $1$, à $1$ unité près", LO, "west")
    s += barre(0, -1.0, 0.1 * PREC, VD, "pH-mètre : $1{,}3$, au dixième", LV)
    s += notes(0, -1.5, [("même solution : seul le pH-mètre", LV), ("donne le dixième", LV)])
    return fig(s)


def x6():
    s = tube(0, 0, COUL_TEST["Cl⁻"]) + tube(3.0, 0, "otInk!60")
    s += noeud(0, 0.05, "+ nitrate\\\\d’argent", "leg", "north") + noeud(0, -0.85, "précipité\\\\blanc", LN, "north")
    s += fleche(0.55, 0.9, 2.45, 0.9) + noeud(1.5, 0.98, "à la lumière", LN, "south")
    s += noeud(3.0, 0.05, "il noircit", "leg", "north") + noeud(3.0, -0.42, "ions Cl$^{-}$", LV, "north")
    return fig(s)


def x7():
    return fig(verdicts([("lunettes et gants", True), ("l’eau dans l’acide ? non : projections", False),
                         ("l’acide dans l’eau, lentement", True), ("flacon étiqueté, hors de portée", True),
                         ("avec l’eau de Javel ? non : gaz toxiques", False)]))


def x8():
    s = echelle() + f"\\fill[otInk] ({f(x_ph(PH['D']))},0.3) circle (0.04);\n"
    s += monte(PH["D"], 6.9, texte="base : le pH monte")
    s += notes(0, -1.15, [("H$^{+}$ + base : neutralisation", LV), ("le liquide devient moins acide", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
