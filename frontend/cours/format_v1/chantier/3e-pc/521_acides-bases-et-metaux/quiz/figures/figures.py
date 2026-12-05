# -*- coding: utf-8 -*-
r"""Figures du quiz « Acides, bases et métaux » (physique-chimie 3e, notion 521).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Verrerie, métaux, couleurs du précipité de fer II et du bleu de bromothymol, pictogrammes SGH : ceux du cours
(figures/figures.py de la notion). Modèle « avant / après » : ions comptés un par un (AVANT, APRES, relus par
verif_quiz.py, charges nulles) ; courbes de pH tracées point par point (PH_ZN, PH_MG, recalculées par verif_quiz.py) ;
échelle de pH de 0 à 14 à l'échelle (PHX = 0,42 cm par unité). Énoncés sans vert ; largeur ≤ 6,6 cm ;
aucun texte posé sur un trait. Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig521_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
tube, tube_retourne = _cours.tube, _cours.tube_retourne
picto_corrosif, picto_inflammable = _cours.picto_corrosif, _cours.picto_inflammable
ACIDE, BBT = _cours.ACIDE, _cours.BBT
COUL_METAL = {nom: col for nom, col, _ in _cours.METAUX}       # couleurs des métaux du cours
COUL_METAL.update({"or": "yellow!60!orange", "magnésium": "otInk!25"})
FE2_LIQ, FE2_PREC = "green!12", "green!45!black!70"             # tube « solution + soude » du cours
ATTAQUES = {nom for nom, _, att in _cours.METAUX if att}        # zinc, fer, aluminium (cours)

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  ion/.style={font=\otRegular\fontsize{7.5}{8.5}\selectfont,text=otInk,inner sep=0pt},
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
AVANT = {"H+": 6, "Cl-": 6}                          # modèle de a2 : ions au départ
FE_REAGI = 2                                          # atomes de fer qui réagissent
APRES = {"H+": 2, "Fe2+": 2, "Cl-": 6}                # ions à la fin
CHARGE = {"H+": 1, "Cl-": -1, "Fe2+": 2}
TXT_ION = {"H+": "H$^{+}$", "Cl-": "Cl$^{-}$", "Fe2+": "Fe$^{2+}$"}
REM_ION = {"H+": "otSky", "Cl-": "otOrange!15", "Fe2+": "otInk!10"}
METAUX_B1 = ["or", "zinc", "fer", "cuivre", "aluminium"]
PH_ZN = [(0, 1.3), (3, 1.6), (6, 1.85), (9, 2.05), (12, 2.2), (15, 2.3), (18, 2.3), (21, 2.3), (24, 2.3)]
PH_ZN_CONC = 0.6                                      # b5 : acide plus concentré
PH_MG = [(0, 0.7), (0.5, 0.95), (1, 1.15), (1.5, 1.3), (2, 1.4), (2.5, 1.47), (3, 1.5), (3.5, 1.5), (4, 1.5)]
PH_SODA = 2.5
NEUTRA = (15, 12.5, 30)                               # c4 : mL d'acide, mL de soude, nouveau volume d'acide
PHX = 0.42                                            # cm par unité de pH (échelle 0-14)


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
FLO = f"{OR},line width=0.9pt,-{{Stealth[length=2.2mm]}}"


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


def ion_rond(x, y, cle, r=0.3):
    return (f"\\filldraw[fill={REM_ION[cle]},draw=otNavy,line width=0.5pt] ({f(x)},{f(y)}) circle ({r});\n"
            + noeud(x, y, TXT_ION[cle], "ion"))


def boite_eq(x, t, st="boite"):
    return f"\\node[{st}] at ({f(x)},0) {{{t}}};\n"


def equation(termes, xs, plus, fl, natures=None, charges=None):
    """Équation en boîtes ; sous chaque terme, sa nature (vert) et sa charge (gris)."""
    s = "".join(boite_eq(x, t) for t, x in zip(termes, xs))
    s += "".join(noeud(x, 0, "$+$", "leg") for x in plus) + fleche(fl[0], 0, fl[1], 0, "flN")
    for k, x in enumerate(xs):
        if natures:
            s += noeud(x, -0.5, natures[k], LV, "north")
        if charges is not None:
            s += noeud(x, -0.95 if natures else -0.5, f"(${charges[k]}$)", LG, "north")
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


def point_ph(p):
    return f"\\fill[otInk] ({f(x_ph(p))},0.3) circle (0.04);\n"


def repere(p, texte, x_lab=None, y_lab=0.75, st=LV):
    """Point à la valeur p sur l'échelle, relié à une étiquette au-dessus."""
    xl = x_ph(p) if x_lab is None else x_lab
    return point_ph(p) + rappel(x_ph(p), 0.3, xl, y_lab) + noeud(xl, y_lab, texte, st, "south")


# ---------------------------------------------------------------- courbes de pH
def courbe(pts, xmax, xtick, ymax, ytick, xlab="temps (min)", extra="", dessous=()):
    """Courbe de pH ; « dessous » : lignes de texte placées sous l'axe, hors de la grille."""
    s = (f"\\begin{{axis}}[otWeb, axis lines=left, width=5.3cm, height=3.4cm, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, "
         f"xtick={{{xtick}}}, ytick={{{ytick}}}, "
         f"xlabel={{{xlab}}}, ylabel={{pH}}, "
         "every axis x label/.style={at={(axis description cs:0.5,0)},anchor=north,yshift=-16pt,font=\\otRegular\\fontsize{9.5}{11}\\selectfont,text=otMuted}, "
         "every axis y label/.style={at={(axis description cs:0,1)},anchor=south west,xshift=4pt,yshift=1pt,font=\\otRegular\\fontsize{9.5}{11}\\selectfont,text=otMuted}]\n")
    coords = " ".join(f"({t},{p})" for t, p in pts)
    s += f"\\addplot[red!70!black,line width=1.1pt,mark=*,mark size=1.2pt] coordinates {{{coords}}};\n"
    return fig(s + extra + "\\end{axis}\n" + notes(-0.6, -1.1, dessous))


def courbe_zn(extra="", dessous=()):
    return courbe(PH_ZN, 25, "0,3,...,24", 3, "0,1,2,3", extra=extra, dessous=dessous)


def courbe_mg(extra="", dessous=()):
    return courbe(PH_MG, 4.5, "0,1,2,3,4", 2, "0,0.5,1,1.5,2", extra=extra, dessous=dessous)


# ====================================================================== quiz 1
def a1():
    s = tube(0, 0, liquide=FE2_LIQ, precipite=FE2_PREC)
    s += noeud(0, 0.0, "solution\\\\+ soude", "leg", "north")
    s += notes(0.6, 1.75, [("précipité vert :", LV), ("ions fer II Fe$^{2+}$", LV), ("rouille : Fe$^{3+}$ ; bleu : Cu$^{2+}$", LG),
                           ("Cl$^{-}$ : test au nitrate d’argent", LG)])
    return fig(s)


def grille_ions(x0, places):
    """Ions d'un bécher : 4 colonnes × 3 lignes ; places = {indice de case : ion}."""
    s = f"\\draw[otMuted,line width=0.7pt,rounded corners=3pt] ({f(x0)},0) rectangle ({f(x0 + 2.85)},-2.1);\n"
    for k, cle in places.items():
        i, j = divmod(k, 4)
        s += ion_rond(x0 + 0.39 + 0.69 * j, -0.4 - 0.66 * i, cle)
    return s


def places(compte, ordre):
    """Range les ions dans les cases ; les Cl⁻ gardent les mêmes cases avant et après."""
    pl, libres = {}, list(range(12))
    for k in range(4, 10):
        pl[k] = "Cl-"
        libres.remove(k)
    for cle in ordre:
        for _ in range(compte.get(cle, 0)):
            pl[libres.pop(0)] = cle
    return pl


def a2():
    s = grille_ions(0, places(AVANT, ["H+"])) + grille_ions(3.4, places(APRES, ["H+", "Fe2+"]))
    s += noeud(1.425, 0.08, "avant", LN, "south") + noeud(4.825, 0.08, "après", LN, "south")
    s += fleche(2.92, -1.05, 3.33, -1.05)
    s += notes(0, -2.25, [(f"${FE_REAGI}$ atomes Fe ont réagi : H$^{{+}}$ ${AVANT['H+']} \\to {APRES['H+']}$", LN),
                          (f"${APRES['Fe2+']}$ ions Fe$^{{2+}}$ formés ; charges : $+2 + 4 - 6 = 0$", LN),
                          (f"Cl$^{{-}}$ : ${AVANT['Cl-']}$ avant, ${APRES['Cl-']}$ après : spectateurs", LV)])
    return fig(s)


def a3():
    s, _, bas = tableau([["atomes Fe", "ions H$^{+}$ consommés"], ["$1$", "$2$"], ["$5$", "$10$"]], [2.3, 3.6], verts={(2, 1)})
    s += notes(0, bas - 0.12, [("$5$ fois plus de fer : $5 \\times 2 = 10$", LV),
                               ("Fe + 2 H$^{+}$ $\\rightarrow$ Fe$^{2+}$ + H$_2$", LN)])
    return fig(s)


A4 = [("Ag", "atome"), ("K$^{+}$", "ion positif"), ("HO$^{-}$", "ion négatif"), ("O$_2$", "molécule")]


def a4():
    s, _, bas = tableau([["entité", "sorte"]] + [list(l) for l in A4], [2.0, 3.0], verts={(i, 1) for i in range(1, 5)})
    s += notes(0, bas - 0.12, [("une charge $+$ ou $-$ : un ion", LN), ("HO$^{-}$ : $2$ atomes, mais chargé", LV)])
    return fig(s)


def a5():
    s = equation(["Fe", "Cu$^{2+}$", "Fe$^{2+}$", "Cu"], [0, 1.55, 3.75, 5.3], [0.78, 4.53], (2.15, 3.15),
                 natures=["atome", "ion", "ion", "atome"], charges=["0", "+2", "+2", "0"])
    s += notes(-0.3, -1.5, [("atomes : $1$ Fe et $1$ Cu de chaque côté", LV), ("charges : $+2$ à gauche, $+2$ à droite", LV),
                            ("sulfate : spectateur ; pas de H$_2$", LN)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2
XS_B1 = [0, 1.05, 2.1, 3.3, 5.0]


def b1():
    s = ""
    for nom, x in zip(METAUX_B1, XS_B1):
        att = nom in ATTAQUES
        s += tube(x, 0, metal=COUL_METAL[nom], bulles=att)
        s += noeud(x, 0.0, nom, "leg", "north") + (coche if att else croix)(x, -0.7)
    s += notes(-0.3, -1.05, [("bulles de dihydrogène : métal attaqué", LV), ("or et cuivre : pas attaqués", LO)])
    return fig(s)


def b2():
    s = "\\draw[yellow!55!orange!90!black,line width=3pt] (0,0) ellipse (0.75 and 0.3);\n"
    s += f"\\filldraw[fill={ACIDE},draw=otInk!60,line width=0.5pt] (0,0.42) ellipse (0.24 and 0.12);\n"
    for dx, dy in ((-0.06, 0.66), (0.08, 0.76), (-0.02, 0.88)):
        s += f"\\draw[otInk!60,line width=0.4pt] ({f(dx)},{f(dy)}) circle (0.045);\n"
    s += noeud(-0.95, 0, "bague", "leg", "east")
    s += rappel(0.27, 0.45, 0.95, 0.6) + noeud(1.0, 0.6, "goutte d’acide : bulles", "leg", "west")
    s += boite_t(1.45, -0.85, "sur de l’or : aucune bulle", 5.9, h=0.52)
    s += boite_t(1.45, -1.75, "ici : bulles, un métal est attaqué", 5.9, h=0.52)
    s += boite_t(1.45, -2.65, "la surface n’est pas en or", 5.9, h=0.52, vert=True)
    s += fleche(1.45, -1.11, 1.45, -1.49, FLV) + fleche(1.45, -2.01, 1.45, -2.39, FLV)
    return fig(s)


def b3(cor=False):
    if not cor:
        return courbe_zn()
    extra = ("\\draw[otGreenDark,line width=0.9pt,dashed] (axis cs:15,0) -- (axis cs:15,2.3);\n"
             "\\fill[otGreenDark] (axis cs:15,2.3) circle (0.07);\n")
    return courbe_zn(extra, dessous=[("le pH ne varie plus dès $15$ min :", LV), ("la réaction est terminée", LV)])


def b4():
    s = echelle() + repere(PH_ZN[0][1], "début\\\\$1{,}3$", x_lab=0.2, st=LN) + repere(PH_ZN[-1][1], "fin\\\\$2{,}3$", x_lab=1.55)
    s += notes(0, -1.15, [("$2{,}3 < 7$ : encore acide, il reste des H$^{+}$", LV), ("c’est le zinc qui est épuisé", LV)])
    return fig(s)


def tube_bulles(x, n):
    s = tube(x, 0, metal=COUL_METAL["zinc"])
    pos = [(-0.08, 0.5), (0.07, 0.6), (-0.04, 0.72), (0.1, 0.82), (-0.11, 0.9), (0.02, 0.45), (0.12, 0.52),
           (-0.12, 0.62), (0.04, 0.68), (-0.06, 0.82), (0.08, 0.93), (-0.01, 0.58)]
    for dx, dy in pos[:n]:
        s += f"\\draw[otInk!60,line width=0.4pt] ({f(x + dx)},{f(dy)}) circle (0.035);\n"
    return s


B5_BULLES = (3, 12)


def b5():
    s = tube_bulles(0, B5_BULLES[0]) + tube_bulles(3.0, B5_BULLES[1])
    s += noeud(0, 0.0, f"pH ${fr(PH_ZN[0][1])}$", "leg", "north") + noeud(3.0, 0.0, f"pH ${fr(PH_ZN_CONC)}$", "leg", "north")
    s += noeud(0, -0.45, "effervescence", LN, "north") + noeud(3.0, -0.45, "effervescence\\\\plus vive", LV, "north")
    s += notes(-0.75, -1.45, [("plus d’ions H$^{+}$ : réaction plus rapide", LV), ("le pH monte toujours", LN)])
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(cor=True)
FIGURES["b4_enonce"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3
def c1():
    s = ""
    for k, (coul, col, car) in enumerate(BBT):
        x = 1.6 * k
        s += tube(x, 0, liquide=col)
        s += noeud(x, 0.0, coul, "leg", "north") + noeud(x, -0.45, car, LG, "north")
    s += fleche(0, 2.45, 0, 1.85, FLV) + noeud(0, 2.5, f"soda : pH ${fr(PH_SODA)}$", LV, "south")
    s += notes(-0.4, -1.0, [(f"${fr(PH_SODA)} < 7$ : acide, teinte jaune", LV)])
    return fig(s)


def c2():
    s = echelle() + point_ph(2)
    s += fleche(x_ph(2), 0.55, x_ph(3), 0.55, FLO) + noeud(x_ph(3) + 0.08, 0.55, "eau : pH $3$, encore acide", LO, "west")
    s += fleche(x_ph(2), 1.05, x_ph(7), 1.05, FLV) + noeud(x_ph(7) + 0.08, 1.05, "soude : pH $7$", LV, "west")
    s += rappel(x_ph(2), 0.3, x_ph(2), 1.05)
    s += notes(0, -1.15, [("eau : les H$^{+}$ sont dispersés,", LO), ("mais pas transformés", LO),
                          ("base : H$^{+}$ + HO$^{-}$ $\\rightarrow$ H$_2$O", LV)])
    return fig(s)


ETAPES_C3 = ["1. acide dans le bécher", "2. bleu de bromothymol : jaune", "3. soude goutte à goutte",
             "4. arrêt au virage au vert", "5. lire le volume de soude"]


def c3():
    s = ""
    for k, t in enumerate(ETAPES_C3):
        s += boite_t(0, -0.85 * k, t, 5.6, h=0.52, vert=True)
    for k in range(len(ETAPES_C3) - 1):
        s += fleche(0, -0.85 * k - 0.26, 0, -0.85 * (k + 1) + 0.26, FLV)
    return fig(s)


def c4():
    va, vs, va2 = NEUTRA
    vs2 = vs * va2 / va
    s, w, bas = tableau([["acide", "soude"], [f"${va}$ mL", f"${fr(vs)}$ mL"], [f"${va2}$ mL", f"${vs2:g}$ mL"]], [2.2, 2.2],
                        verts={(2, 1)})
    for x, sgn in ((-0.1, -1), (w + 0.1, 1)):
        s += (f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(x)},-0.75) to[bend {'right' if sgn < 0 else 'left'}=50] "
              f"({f(x)},-1.25);\n")
        s += noeud(x + sgn * 0.3, -1.0, "$\\times 2$", LV, "east" if sgn < 0 else "west")
    s += notes(0, bas - 0.12, [("deux fois plus d’ions H$^{+}$ :", LN), ("deux fois plus d’ions HO$^{-}$", LV)])
    return fig(s)


def c5():
    return fig(verdicts([("lunettes et gants", True), ("eau dans l’acide ? non : projections", False),
                         ("l’acide dans l’eau, lentement", True), ("soude sans risque ? non : corrosive", False),
                         ("projection : rincer longuement", True)]))


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : le TP de magnésium
def tube_ruban(bulles):
    """Tube d'acide avec un ruban de magnésium debout (bande fine) et des bulles autour."""
    s = tube(0, 0) + f"\\fill[otInk!45] (-0.035,0.22) rectangle (0.035,0.8);\n"
    for dx, dy in bulles:
        s += f"\\draw[otInk!60,line width=0.4pt] ({f(dx)},{f(dy)}) circle (0.035);\n"
    return s


def x_contexte():
    s = tube_ruban([(-0.12, 0.42), (0.12, 0.52), (-0.11, 0.68), (0.12, 0.8), (-0.06, 0.92), (0.06, 0.95)])
    s += tube_retourne(0, 1.85)
    s += rappel(0.24, 0.4, 0.8, 0.27) + noeud(0.85, 0.27, "ruban de magnésium, $2$ cm", "leg", "west")
    s += rappel(0.24, 0.8, 0.8, 1.0) + noeud(0.85, 1.0, "acide chlorhydrique :\\\\$10$ mL, pH $0{,}7$", "leg,align=left", "west")
    s += rappel(0.24, 2.7, 0.8, 2.7) + noeud(0.85, 2.7, "tube retourné :\\\\le gaz s’y accumule", "leg,align=left", "west")
    return fig(s)


def x1():
    s = tube_retourne(0, 0.45)
    s += "\\draw[otInk!70,line width=0.8pt] (0.45,-0.1) -- (0.05,0.25);\n\\fill[otOrange!70] (0,0.3) ellipse (0.07 and 0.14);\n"
    s += noeud(0, -0.2, "flamme", "leg", "north")
    s += notes(0.75, 1.9, [("« pop » :", LV), ("dihydrogène H$_2$", LV), ("bûchette rallumée :", LO), ("ce serait le dioxygène", LO)])
    return fig(s)


def x2():
    s = "\\filldraw[fill=otSky,draw=otNavy,line width=0.6pt] (0,0) circle (0.4);\n"
    s += "\\filldraw[fill=otSky,draw=otNavy,line width=0.6pt] (0.6,0) circle (0.4);\n"
    s += "\\draw[otNavy,line width=0.6pt] (0,0) ++(41.41:0.4) arc[start angle=41.41,end angle=-41.41,radius=0.4];\n"
    s += noeud(-0.08, 0, "H", "cel") + noeud(0.68, 0, "H", "cel")
    s += noeud(0.3, 0.5, "molécule H$_2$", LV, "south")
    s += notes(1.3, 0.45, [("$2$ atomes H liés", LV), ("aucune charge : neutre", LV), ("H$^{+}$, lui, est un ion", LO)])
    return fig(s)


def x3():
    s = equation(["Mg", "{\\color{otGreenDark}2} H$^{+}$", "Mg$^{2+}$", "H$_2$"], [0, 1.6, 3.85, 5.45], [0.8, 4.65], (2.3, 3.25),
                 charges=["0", "+2", "+2", "0"])
    s += notes(-0.3, -1.45, [("H : $2$ à gauche, $2$ dans H$_2$", LV), ("à gauche : $2 \\times (+1) = +2$", LV),
                             ("à droite : $+2 + 0 = +2$", LV)])
    return fig(s)


def x4():
    s = tube_ruban([(-0.1, 0.86), (0.1, 0.9), (-0.02, 0.95)])
    for k in range(5):
        y = 0.3 + 0.11 * k
        s += f"\\draw[{COUL_METAL['cuivre']},line width=1.1pt] (-0.15,{f(y)}) -- (0.15,{f(y + 0.06)});\n"
    s += rappel(0.24, 0.55, 0.8, 0.75) + noeud(0.85, 0.75, "spirale de cuivre : intacte", LV, "west")
    s += rappel(0.24, 0.88, 0.8, 1.3) + noeud(0.85, 1.3, "magnésium : attaqué", LN, "west")
    s += notes(-0.3, -0.15, [("fer, zinc, aluminium : attaqués eux aussi", LO)])
    return fig(s)


def x5(cor=False):
    if not cor:
        return courbe_mg()
    extra = ("\\draw[otGreenDark,line width=0.9pt,dashed] (axis cs:3,0) -- (axis cs:3,1.5);\n"
             "\\fill[otGreenDark] (axis cs:3,1.5) circle (0.07);\n")
    return courbe_mg(extra, dessous=[("de $0{,}7$ à $1{,}5$ : H$^{+}$ consommés", LV), ("palier dès $3$ min : réaction terminée", LN)])


def x6():
    return fig(verdicts([("jaune au départ : pH $1{,}5 < 7$", True), ("trop de soude : jaune ? non, bleu", False),
                         ("H$^{+}$ + HO$^{-}$ $\\rightarrow$ H$_2$O", True), ("vert : neutre, pH $7$", True),
                         ("Cl$^{-}$ disparaissent ? non : spectateurs", False)]))


def x7():
    s = picto_inflammable(0, 0, 0.62) + noeud(0, -0.85, "inflammable", LV, "north")
    s += notes(1.1, 0.62, [("dihydrogène + air + flamme :", LV), ("explosion, d’où le « pop »", LV), ("corrosif ? non : c’est l’acide", LO)])
    return fig(s)


def x8():
    s = picto_corrosif(0, 0, 0.55) + noeud(0, -0.65, "soude\\\\pH $14$", "leg", "north")
    s += notes(0.85, 0.75, [("soude concentrée ? non :", LO), ("corrosive, excès de base", LO), ("gants, essuyer, puis", LV),
                          ("rincer à grande eau", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_enonce"] = x5()
FIGURES["x5_corrige"] = x5(cor=True)
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
