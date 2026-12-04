# -*- coding: utf-8 -*-
r"""Figures du quiz « Épreuve anticipée : sujets types » (mathématiques Première, notion 572).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Barème en barre de 20 points, frise des deux heures (calculatrice barrée), minutage de Léa, plan de travail,
cartes de calcul, parabole x² − 36 et bornes ouvertes, bandes de fractions, loyer en cases de 20 €, consignes,
rédaction, suite vers 50, tangente à x² − 4x + 1, cercle trigonométrique, copie modèle de k, pièges ;
épreuve : arbre (outils/quiz_arbres.py), chaîne de la relation, termes vers 3 000, tableau de suivi, 0,9^n,
carré des proportions. Valeurs calculées ici, relues par verif_quiz.py (POINTS). Énoncés sans vert ; corrigés en
vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "outils"))
from quiz_arbres import arbre  # noqa: E402

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt},
  tabT/.style={otMuted,line width=0.6pt},
  axe/.style={otInk,line width=0.7pt,-{Stealth[length=2.2mm]}},
  grille/.style={otRule,line width=0.4pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = f"leg,text={VD}"


def f(v):
    return f"{v:.3f}"


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def rect(x0, y0, x1, y1, cont="otNavy", rem="white", lw=0.6, extra=""):
    return f"\\draw[{cont},fill={rem},line width={lw}pt{extra}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"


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


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def chaine(valeurs, coefs, derniere_verte=True, w=0.95, L=0.78, y=0.0, sous=None):
    """Boîtes reliées par des flèches ; opération au-dessus de chaque flèche, commentaire éventuel en dessous."""
    s, x = "", w / 2
    for i, v in enumerate(valeurs):
        vert = derniere_verte and i == len(valeurs) - 1
        s += boite(x, y, v, "otGreen!20" if vert else "white", VD if vert else "otNavy", f"cel,text={VD}" if vert else "cel", w)
        if i < len(coefs):
            x0, x1 = x + w / 2 + 0.05, x + w / 2 + L - 0.05
            s += f"\\draw[fl] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"
            s += noeud((x0 + x1) / 2, y + 0.12, coefs[i], "petit,text=otNavy", "south")
            if sous:
                s += noeud((x0 + x1) / 2, y - 0.12, sous[i], "petit,text=otMuted", "north")
            x += w + L
    return s, x + w / 2


def cartes(items, w=6.0, h=0.95, pas=1.07):
    """Cartes : (titre, ligne, style de la ligne)."""
    s = ""
    for k, (titre, ligne, st) in enumerate(items):
        y0 = -pas * k
        s += f"\\draw[otRule,fill=otSky!60,line width=0.6pt,rounded corners=3pt] (0,{f(y0)}) rectangle ({f(w)},{f(y0 - h)});\n"
        s += noeud(0.12, y0 - 0.05, titre, "legN", "north west") + noeud(0.12, y0 - 0.47, ligne, st, "north west")
    return s, -pas * (len(items) - 1) - h


def courbe(fn, x0, x1, P, style, n=80):
    pts = [P(x0 + (x1 - x0) * i / n, fn(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return f"\\draw[{style}] plot coordinates {{" + " ".join(f"({f(a)},{f(b)})" for a, b in pts) + "};\n"


def pastille(x, y, t, coul=VD, r=0.17):
    return f"\\draw[{coul},fill=otGreen!20,line width=0.7pt] ({f(x)},{f(y)}) circle ({f(r)});\n" + noeud(x, y, t, f"petit,text={coul}")


# ====================================================================== quiz 1
# a1 : 20 points = 6 (partie 1) + 12 (exercices) + 2 (langue)
_u = 0.3
_c = rect(0, 0, 6 * _u, 0.6, VD, "otGreen!35") + noeud(3 * _u, 0.3, "$6$", f"cel,text={VD}")
_c += rect(6 * _u, 0, 18 * _u, 0.6, "otNavy", "otNavy!14") + noeud(12 * _u, 0.3, "$12$", "cel,text=otNavy")
_c += rect(18 * _u, 0, 20 * _u, 0.6, OR, "otOrange!22") + noeud(19 * _u, 0.3, "$2$", f"cel,text={OR}")
_c += noeud(3 * _u, -0.08, "partie 1", f"petit,text={VD}", "north")
_c += noeud(12 * _u, -0.08, "exercices", "petit,text=otNavy", "north")
_c += noeud(19 * _u, -0.08, "langue", f"petit,text={OR}", "north")
_c += f"\\draw[otNavy,line width=0.6pt] ({f(6 * _u)},0.7) -- ({f(6 * _u)},0.85) -- ({f(20 * _u)},0.85) -- ({f(20 * _u)},0.7);\n"
_c += noeud(13 * _u, 0.93, "partie 2 : $14$ points", "petit,text=otNavy", "south")
FIGURES["a1_corrige"] = fig(_c + notes(-0.1, -0.5, [
    (r"partie 1 : $6$ points sur $20$", LV),
    (r"$6 + 12 + 2 = 20$ points", "legG")]))
POINTS["a1"] = {"partie1": 6, "exercices": 12, "langue": 2}

# a2 : les deux heures, calculatrice interdite d'un bout à l'autre
_m = 0.04
_c = rect(0, 0, 25 * _m, 0.45, "otNavy", "otNavy!10") + rect(25 * _m, 0, 120 * _m, 0.45, "otNavy", "otNavy!18")
_c += noeud(12.5 * _m, -0.08, "partie 1", "petit,text=otNavy", "north")
_c += noeud(72.5 * _m, -0.08, "partie 2 (exercices)", "petit,text=otNavy", "north")
_c += noeud(-0.08, 0.225, "$0$ h", "petit,text=otMuted", "east") + noeud(120 * _m + 0.08, 0.225, "$2$ h", "petit,text=otMuted", "west")
_c += rect(0, 0.6, 120 * _m, 1.05, OR, "otOrange!16") + noeud(60 * _m, 0.825, "calculatrice interdite", f"cel,text={OR}")
# calculatrice barrée
_c += rect(-1.15, 0.5, -0.62, 1.22, "otNavy", "white", 0.7, ",rounded corners=2pt")
_c += rect(-1.07, 1.0, -0.70, 1.13, "otNavy", "otSky", 0.5)
for _i in range(3):
    for _j in range(3):
        _c += f"\\fill[otNavy!70] ({f(-1.03 + 0.13 * _j)},{f(0.62 + 0.12 * _i)}) rectangle ({f(-0.95 + 0.13 * _j)},{f(0.69 + 0.12 * _i)});\n"
_c += f"\\draw[{OR},line width=1.3pt] (-1.24,0.42) -- (-0.53,1.3);\n"
FIGURES["a2_corrige"] = fig(_c + notes(-1.2, -0.5, [
    (r"interdite pendant les $2$ heures", LV),
    (r"aide au calcul : donnée par le sujet", "legG")]))
POINTS["a2"] = {"duree_min": 120}

# a3 : Léa : 30 + 5 + 70 + 15 = 120 minutes
_m = 0.05
_t3 = [(30, "otNavy", "otNavy!10"), (5, "otNavy", "otNavy!22"), (70, VD, "otGreen!30"), (15, "otNavy", "otNavy!10")]
_c, _x = "", 0.0
_bords = []
for _d, _co, _re in _t3:
    _c += rect(_x, 0, _x + _d * _m, 0.5, _co, _re)
    _bords.append((_x, _x + _d * _m))
    _x += _d * _m
_c += noeud(sum(_bords[0]) / 2, 0.25, "$30$", "cel,text=otNavy") + noeud(sum(_bords[2]) / 2, 0.25, "$70$", f"cel,text={VD}")
_c += noeud(sum(_bords[3]) / 2, 0.25, "$15$", "cel,text=otNavy")
_c += f"\\draw[otNavy,line width=0.5pt] ({f(sum(_bords[1]) / 2)},0.52) -- ({f(sum(_bords[1]) / 2)},0.68);\n"
_c += noeud(sum(_bords[1]) / 2, 0.7, "lecture : $5$", "petit,text=otNavy", "south")
_c += noeud(sum(_bords[0]) / 2, -0.08, "partie 1", "petit,text=otNavy", "north")
_c += noeud(sum(_bords[2]) / 2, -0.08, "exercices", f"petit,text={VD}", "north")
_c += noeud(sum(_bords[3]) / 2, -0.08, "relecture", "petit,text=otNavy", "north")
FIGURES["a3_corrige"] = fig(_c + notes(-0.1, -0.5, [
    (r"$120 - (30 + 5 + 15) = 70$ minutes", LV),
    (r"$2$ heures $= 2 \times 60 = 120$ minutes", "legG")]))
POINTS["a3"] = {"durees": [d for d, _, _ in _t3]}

# a4 : le plan de travail sur la frise (repères du cours 25 / 5 / 80 / 10)
_m = 0.05
_t4 = [(25, "otNavy!10"), (5, "otNavy!22"), (80, "otNavy!10"), (10, "otNavy!22")]
_c, _x, _b4 = "", 0.0, []
for _d, _re in _t4:
    _c += rect(_x, 0, _x + _d * _m, 0.45, "otNavy", _re)
    _b4.append((_x, _x + _d * _m))
    _x += _d * _m
_c += noeud(sum(_b4[0]) / 2, -0.08, "$25$ min", "petit,text=otMuted", "north")
_c += noeud(sum(_b4[2]) / 2, -0.08, "$80$ min", "petit,text=otMuted", "north")
_c += noeud(sum(_b4[3]) / 2, -0.08, "$10$", "petit,text=otMuted", "north")
for _k, _xp in enumerate([0.38, 0.92, sum(_b4[1]) / 2, sum(_b4[2]) / 2, sum(_b4[3]) / 2]):
    _c += pastille(_xp, 0.72, f"${_k + 1}$")
_c += notes(-0.1, -0.5, [
    (r"$1$. partie 1 dans l'ordre", LV),
    (r"$2$. retour aux questions sautées", LV),
    (r"$3$. lecture de tous les exercices", LV),
    (r"$4$. le mieux maîtrisé d'abord", LV),
    (r"$5$. relecture", LV)], pas=0.43)
FIGURES["a4_corrige"] = fig(_c)
POINTS["a4"] = {"durees": [d for d, _ in _t4]}

# a5 : quatre réflexes de calcul
_c, _yb = cartes([
    ("Décimal et fraction", r"$0{,}375 = \frac{375}{1\,000} = \frac{3}{8}$ ; $\frac{2}{5} = 0{,}4$", LV),
    (r"Diviser par $0{,}8$", r"$0{,}8 = \frac{4}{5}$ : c'est multiplier par $\frac{5}{4} = 1{,}25$", LV),
    ("Racine", r"$\sqrt{18} = \sqrt{9} \times \sqrt{2} = 3\sqrt{2}$", f"leg,text={OR}"),
    ("Identité remarquable", r"$(1 + 0{,}02)^2 = 1 + 0{,}04 + 0{,}0004$", LV)], h=1.0, pas=1.12)
FIGURES["a5_corrige"] = fig(_c)
POINTS["a5"] = {"fraction": 0.375, "inverse": 1 / 0.8, "racine": math.sqrt(18) / math.sqrt(2), "carre": 1.02 ** 2}

# ====================================================================== quiz 2
# b1 : x² − 36 < 0 entre −6 et 6, bornes exclues (pastilles ouvertes)
_sx, _sy = 0.38, 0.045


def Pb(x, y):
    return x * _sx, y * _sy


_c = f"\\draw[axe] ({f(-7.9 * _sx)},0) -- ({f(7.9 * _sx)},0);\n"
_c += courbe(lambda t: t * t - 36, -7.5, 7.5, Pb, "otNavy,line width=1.1pt")
_c += f"\\draw[{VD},line width=2.2pt] ({f(-6 * _sx)},0) -- ({f(6 * _sx)},0);\n"
for _r, _anc, _dx in ((-6, "north east", -0.1), (6, "north west", 0.1)):
    _c += f"\\draw[{VD},fill=white,line width=1pt] ({f(_r * _sx)},0) circle (2.4pt);\n"
    _c += noeud(_r * _sx + _dx, -0.08, f"${_r}$", f"cel,text={VD}", _anc)
_c += noeud(0, 0.62, r"$x^2 - 36$", "petit,text=otNavy")
_c += noeud(7.9 * _sx, 0.08, "$x$", "petit,text=otMuted", "south east")
FIGURES["b1_corrige"] = fig(_c + notes(-2.9, -36 * _sy - 0.15, [
    (r"$x^2 - 36 < 0$ entre $-6$ et $6$", LV),
    (r"en $\pm 6$ : $x^2 - 36 = 0$ : bornes exclues", "legG")]))
POINTS["b1"] = {"racines": [-6, 6], "min": -36}

# b2 : 6/15 et 2/5 : même longueur
_L = 5.4
_c = ""
for _k in range(15):
    _c += rect(_k * _L / 15, 0, (_k + 1) * _L / 15, 0.45, "otNavy", "otNavy!28" if _k < 6 else "white", 0.5)
for _k in range(5):
    _c += rect(_k * _L / 5, -0.8, (_k + 1) * _L / 5, -0.35, VD, "otGreen!35" if _k < 2 else "white", 0.6)
_c += f"\\draw[{VD},line width=0.8pt,dash pattern=on 2pt off 1.5pt] ({f(0.4 * _L)},0.55) -- ({f(0.4 * _L)},-0.9);\n"
_c += noeud(_L + 0.1, 0.225, r"$\frac{6}{15}$", "cel,text=otNavy", "west") + noeud(_L + 0.1, -0.575, r"$\frac{2}{5}$", f"cel,text={VD}", "west")
FIGURES["b2_corrige"] = fig(_c + notes(-0.1, -1.05, [
    (r"$\frac{18}{45} = \frac{6}{15} = \frac{2}{5}$ : même longueur", LV),
    (r"$6$ et $15$ divisibles par $3$ : pas irréductible", f"leg,text={OR}")], pas=0.6))
POINTS["b2"] = {"parts": [6 / 15, 2 / 5, 18 / 45]}

# b3 : 500 → 520 € ; 25 cases de 20 € + 1 case verte
_c, _xd = chaine(["$500$ €", "$520$ €"], ["$+20$ €"], w=1.2, L=1.6)
_cw = 0.215
for _k in range(26):
    _c += rect(_k * _cw, -0.75, (_k + 1) * _cw - 0.03, -0.55, VD if _k == 25 else "otNavy", "otGreen!45" if _k == 25 else "otNavy!14", 0.4)
_c += noeud(0, -0.85, r"$500$ € $= 25$ cases de $20$ € ; $+1$ case", "petit,text=otMuted", "north west")
FIGURES["b3_corrige"] = fig(_c + notes(-0.1, -1.3, [
    (r"$\frac{20}{500} = \frac{4}{100} = 4\,\%$", LV),
    (r"on divise par la valeur de départ", "legG")], pas=0.6))
POINTS["b3"] = {"depart": 500, "arrivee": 520, "cases": 25}

# b4 : consigne → attendu
_r4 = [("Montrer que", "raisonnement complet"), ("En déduire", "utiliser la question d'avant"),
       ("Conjecturer", "observer, sans preuve"), ("Interpréter", "phrase en contexte + unité")]
_c = ""
for _k, (_g, _d) in enumerate(_r4):
    _y = -0.72 * _k
    _c += boite(1.2, _y, _g, "otSky", "otNavy", "cel,text=otNavy", w=2.4, h=0.5)
    _c += f"\\draw[fl] (2.48,{f(_y)}) -- (2.88,{f(_y)});\n" + noeud(2.94, _y, _d, f"petit,text={VD}", "west")
FIGURES["b4_corrige"] = fig(_c)
POINTS["b4"] = {"lignes": len(_r4)}

# b5 : bien rédiger
_c, _yb = cartes([
    ("Vocabulaire", r"« la fonction est croissante »", LV),
    (r"Le signe $=$", r"$\Delta = 49 - 40 = 9$, puis « donc »", LV),
    ("Interpréter", r"$P_F(T)$ : part de $T$ parmi les filles", LV),
    ("À éviter", r"« la courbe augmente » ; « $\ldots = \Delta$ »", f"leg,text={OR}")])
FIGURES["b5_corrige"] = fig(_c)
POINTS["b5"] = {"delta": 49 - 40}

# ====================================================================== quiz 3
# c1 : u0 = 10, u(n+1) = 0,6 u(n) + 20 → 50
_u1 = [10.0]
for _ in range(8):
    _u1.append(0.6 * _u1[-1] + 20)
_px, _py = 0.55, 0.05
_c = f"\\draw[axe] (0,0) -- ({f(8 * _px + 0.45)},0);\n\\draw[axe] (0,0) -- (0,{f(55 * _py + 0.3)});\n"
for _k in range(0, 9, 2):
    _c += f"\\draw[otInk,line width=0.5pt] ({f(_k * _px)},0) -- ({f(_k * _px)},-0.06);\n" + noeud(_k * _px, -0.1, f"${_k}$", "petit,text=otMuted", "north")
for _v in (10, 20, 30, 40, 50):
    _c += f"\\draw[otInk,line width=0.5pt] (0,{f(_v * _py)}) -- (-0.06,{f(_v * _py)});\n" + noeud(-0.1, _v * _py, f"${_v}$", "petit,text=otMuted", "east")
_c += f"\\draw[{VD},line width=0.9pt,dash pattern=on 4pt off 2pt] (0,{f(50 * _py)}) -- ({f(8 * _px + 0.2)},{f(50 * _py)});\n"
_c += noeud(8 * _px + 0.25, 50 * _py, r"$\ell = 50$", f"petit,text={VD}", "west")
for _k, _v in enumerate(_u1):
    _c += f"\\fill[otNavy] ({f(_k * _px)},{f(_v * _py)}) circle (1.8pt);\n"
_c += noeud(8 * _px + 0.45, -0.1, "$n$", "petit,text=otMuted", "north east") + noeud(0.1, 55 * _py + 0.3, "$u_n$", "petit,text=otMuted", "north west")
FIGURES["c1_corrige"] = fig(_c + notes(-0.4, -0.5, [
    (r"$0{,}4\ell = 20$, donc $\ell = 50$", LV),
    (r"$u_n$ se rapproche de $50$", "legG")]))
POINTS["c1"] = {"termes": [round(v, 6) for v in _u1], "l": 50}

# c2 : tangente à f(x) = x² − 4x + 1 en 3 : y = 2x − 8
_sx, _sy = 1.0, 0.25


def Pc(x, y):
    return x * _sx, y * _sy


def fc(x):
    return x * x - 4 * x + 1


_c = f"\\draw[axe] ({f(-0.6)},0) -- ({f(4.9)},0);\n\\draw[axe] (0,{f(-8.6 * _sy)}) -- (0,{f(3.9 * _sy)});\n"
_c += courbe(fc, -0.5, 4.5, Pc, "otNavy,line width=1.1pt")
_c += courbe(lambda t: 2 * t - 8, 0, 4.5, Pc, f"{VD},line width=1.1pt", n=2)
_c += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt] ({f(3 * _sx)},0) -- ({f(3 * _sx)},{f(-2 * _sy)}) -- (0,{f(-2 * _sy)});\n"
_c += noeud(3 * _sx, 0.08, "$3$", "petit,text=otMuted", "south") + noeud(-0.08, -2 * _sy, "$-2$", "petit,text=otMuted", "east")
_c += f"\\fill[otNavy] ({f(3 * _sx)},{f(-2 * _sy)}) circle (2.2pt);\n" + noeud(3 * _sx + 0.12, -2 * _sy - 0.1, r"$A(3\,;-2)$", "petit,text=otNavy", "north west")
_c += f"\\fill[{VD}] (0,{f(-8 * _sy)}) circle (2.2pt);\n" + noeud(-0.1, -8 * _sy, r"$p = -8$", f"petit,text={VD}", "east")
_c += noeud(1.15 * _sx, -6.3 * _sy, r"$y = 2x - 8$", f"petit,text={VD}", "north west")
FIGURES["c2_corrige"] = fig(_c + notes(-1.0, -8.6 * _sy - 0.2, [
    (r"$f(3) = -2$ ; $f'(x) = 2x - 4$, $f'(3) = 2$", "legG"),
    (r"$y = 2(x - 3) - 2 = 2x - 8$", LV)]))
POINTS["c2"] = {"f3": fc(3), "fp3": 2 * 3 - 4, "p": 2 * (0 - 3) + fc(3)}

# c3 : cercle trigonométrique, 5π/6
_R = 1.6
_a = math.radians(150)
_M = (_R * math.cos(_a), _R * math.sin(_a))
_c = f"\\draw[axe] ({f(-_R - 0.35)},0) -- ({f(_R + 0.35)},0);\n\\draw[axe] (0,{f(-_R - 0.3)}) -- (0,{f(_R + 0.35)});\n"
_c += f"\\draw[otNavy,line width=0.8pt] (0,0) circle ({f(_R)});\n"
_c += f"\\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (0,0) -- ({f(-_M[0])},{f(_M[1])}) -- ({f(-_M[0])},0);\n"
_c += f"\\draw[otNavy,line width=1pt] (0,0) -- ({f(_M[0])},{f(_M[1])});\n"
_c += f"\\draw[{VD},line width=0.9pt,dash pattern=on 2.5pt off 1.5pt] ({f(_M[0])},{f(_M[1])}) -- ({f(_M[0])},0);\n"
_c += f"\\draw[otNavy,line width=0.6pt,->] (0.4,0) arc (0:150:0.4);\n"
_c += noeud(0.37, 0.66, r"$\frac{5\pi}{6}$", "petit,text=otNavy")
_c += f"\\fill[otNavy] ({f(_M[0])},{f(_M[1])}) circle (2.2pt);\n" + noeud(_M[0] - 0.1, _M[1] + 0.1, "$M$", "cel,text=otNavy", "south east")
_c += f"\\fill[otMuted] ({f(-_M[0])},{f(_M[1])}) circle (1.8pt);\n" + noeud(-_M[0] + 0.1, _M[1] + 0.1, r"$\frac{\pi}{6}$", "petit,text=otMuted", "south west")
_c += f"\\fill[{VD}] ({f(_M[0])},0) circle (2.2pt);\n"
_c += noeud(_M[0] + 0.05, -0.1, r"$-\frac{\sqrt{3}}{2}$", f"petit,text={VD}", "north west")
_c += noeud(-_M[0] - 0.05, -0.1, r"$\frac{\sqrt{3}}{2}$", "petit,text=otMuted", "north east")
FIGURES["c3_corrige"] = fig(_c + notes(-2.0, -_R - 0.45, [
    (r"$\cos\frac{5\pi}{6} = -\cos\frac{\pi}{6} = -\frac{\sqrt{3}}{2}$", LV),
    (r"$M$ à gauche de l'axe : cosinus négatif", "legG")], pas=0.6))
POINTS["c3"] = {"cos": math.cos(5 * math.pi / 6), "M": [round(v, 6) for v in _M]}

# c4 : k(x) = (x − 3)(x − 7) sur [0 ; 8]
_sx, _sy = 0.65, 0.12


def Pk(x, y):
    return x * _sx, y * _sy


def kf(x):
    return (x - 3) * (x - 7)


_c = f"\\draw[axe] (-0.15,0) -- ({f(8.6 * _sx)},0);\n"
_c += courbe(kf, 0, 3, Pk, "otNavy,line width=1.1pt", 40) + courbe(kf, 7, 8, Pk, "otNavy,line width=1.1pt", 20)
_c += courbe(kf, 3, 7, Pk, f"{OR},line width=1.3pt", 50)
_c += f"\\draw[{OR},line width=2pt] ({f(3 * _sx)},0) -- ({f(7 * _sx)},0);\n"
for _r, _anc, _dx in ((3, "north east", -0.1), (7, "north west", 0.1)):
    _c += f"\\fill[{VD}] ({f(_r * _sx)},0) circle (2.2pt);\n" + noeud(_r * _sx + _dx, -0.06, f"${_r}$", f"cel,text={VD}", _anc)
_c += f"\\fill[{VD}] ({f(5 * _sx)},{f(-4 * _sy)}) circle (2.2pt);\n" + noeud(5 * _sx, -4 * _sy - 0.1, r"$k(5) = -4$", f"petit,text={VD}", "north")
_c += noeud(8.6 * _sx, 0.08, "$x$", "petit,text=otMuted", "south east")
FIGURES["c4_corrige"] = fig(_c + notes(-0.1, -4 * _sy - 0.55, [
    (r"orange : $k(x) < 0$ sur $]3\,;7[$", f"leg,text={OR}"),
    (r"$k'(x) = 2x - 10$ : minimum en $5$", LV)]))
POINTS["c4"] = {"racines": [3, 7], "k5": kf(5), "k0": kf(0), "k8": kf(8)}

# c5 : trois pièges
_c, _yb = cartes([
    ("Évolutions", r"$1{,}1 \times 1{,}1 = 1{,}21$ : $+21\,\%$, pas $+20\,\%$", LV),
    ("Indice", r"en retard, venu à vélo : $P_R(V)$", LV),
    ("Arrondi", r"garder $\sqrt{2}$, arrondir à la fin", LV)])
FIGURES["c5_corrige"] = fig(_c)
POINTS["c5"] = {"global": 1.1 * 1.1}

# ====================================================================== épreuve : vélos en libre-service
E, NE, L, NL = "E", r"\overline{E}", "L", r"\overline{L}"
X7 = [(E, "0{,}8", [(L, "0{,}2", []), (NL, "0{,}8", [])]),
      (NE, "0{,}2", [(L, "0{,}45", []), (NL, "0{,}55", [])])]
FIGURES["ex_enonce"], _ = arbre(X7)
POINTS["epreuve"] = {"PE": 0.8, "PEL": 0.2, "PnEL": 0.45, "u0": 2000}

# x1 : u_n → × 0,9 → + 300 → u_(n+1)
_c, _xd = chaine(["$u_n$", r"$0{,}9u_n$", "$u_{n+1}$"], [r"$\times 0{,}9$", "$+300$"], w=1.15, L=1.45,
                 sous=["départs", "arrivées"])
FIGURES["x1_corrige"] = fig(_c + notes(-0.1, -0.75, [(r"$u_{n+1} = 0{,}9u_n + 300$", LV)]))
POINTS["x1"] = {"coef": 0.9, "ajout": 300}

# x2 : 2 000 → 2 100 → 2 190
_u = [2000.0]
for _ in range(12):
    _u.append(0.9 * _u[-1] + 300)
_c, _xd = chaine([r"$2\,000$", r"$2\,100$", r"$2\,190$"], [r"$\times 0{,}9 + 300$", r"$\times 0{,}9 + 300$"], w=1.1, L=1.55)
FIGURES["x2_corrige"] = fig(_c + notes(-0.1, -0.45, [
    (r"$0{,}9 \times 2\,100 = 2\,100 - 210 = 1\,890$", LV),
    (r"$u_2 = 1\,890 + 300 = 2\,190$", LV)]))
POINTS["x2"] = {"termes": [round(v, 6) for v in _u[:3]]}

# x3 : résolution de ℓ = 0,9ℓ + 300
_c = boite(1.6, 0, r"$\ell = 0{,}9\ell + 300$", w=3.0, h=0.55)
_c += "\\draw[fl] (1.6,-0.32) -- (1.6,-0.88);\n" + noeud(1.72, -0.6, r"$-\,0{,}9\ell$ des deux côtés", "petit,text=otNavy", "west")
_c += boite(1.6, -1.2, r"$0{,}1\ell = 300$", w=3.0, h=0.55)
_c += "\\draw[fl] (1.6,-1.52) -- (1.6,-2.08);\n" + noeud(1.72, -1.8, r"$\div\,0{,}1$", "petit,text=otNavy", "west")
_c += boite(1.6, -2.4, r"$\ell = 3\,000$", "otGreen!20", VD, f"cel,text={VD}", w=3.0, h=0.55)
FIGURES["x3_corrige"] = fig(_c + notes(-0.1, -2.85, [(r"contrôle : $0{,}9 \times 3\,000 + 300 = 3\,000$", "legG")]))
POINTS["x3"] = {"l": 300 / 0.1}

# x4 : termes u_n vers 3 000
_px, _py, _y0 = 0.4, 0.0022, 1800


def Px(n, v):
    return 0.3 + n * _px, (v - _y0) * _py


_c = f"\\draw[axe] (0,0) -- ({f(Px(12, 0)[0] + 0.35)},0);\n\\draw[axe] (0,0) -- (0,{f(Px(0, 3150)[1] + 0.2)});\n"
for _v in (2000, 2500, 3000):
    _c += f"\\draw[otInk,line width=0.5pt] (0,{f(Px(0, _v)[1])}) -- (-0.06,{f(Px(0, _v)[1])});\n" + noeud(-0.1, Px(0, _v)[1], rf"${_v // 1000}\,{_v % 1000:03d}$", "petit,text=otMuted", "east")
for _k in (0, 5, 10):
    _c += f"\\draw[otInk,line width=0.5pt] ({f(Px(_k, 0)[0])},0) -- ({f(Px(_k, 0)[0])},-0.06);\n" + noeud(Px(_k, 0)[0], -0.1, f"${_k}$", "petit,text=otMuted", "north")
_c += f"\\draw[{VD},line width=0.9pt,dash pattern=on 4pt off 2pt] (0,{f(Px(0, 3000)[1])}) -- ({f(Px(12, 0)[0] + 0.2)},{f(Px(0, 3000)[1])});\n"
for _k, _v in enumerate(_u):
    _p = Px(_k, _v)
    _c += f"\\fill[otNavy] ({f(_p[0])},{f(_p[1])}) circle (1.7pt);\n"
_a0, _a1 = Px(0, 2000), Px(0, 3000)
_c += f"\\draw[{VD},line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f(_a0[0])},{f(_a0[1] + 0.07)}) -- ({f(_a1[0])},{f(_a1[1] - 0.07)});\n"
_c += noeud(_a0[0] + 0.1, Px(0, 2560)[1], r"$v_0 = -1\,000$", f"petit,text={VD}", "west")
_c += noeud(Px(12, 0)[0] + 0.35, -0.1, "$n$", "petit,text=otMuted", "north east")
FIGURES["x4_corrige"] = fig(_c + notes(-1.0, -0.5, [
    (r"$u_n = 3\,000 - 1\,000 \times 0{,}9^n$", LV),
    (r"$u_n$ croît et se rapproche de $3\,000$", "legG")]))
POINTS["x4"] = {"termes": [round(v, 6) for v in _u]}

# x5 : tableau de suivi de la boucle
_lig = [["$n$", "$u$", r"$u \le 2\,500$ ?"]]
for _k in (0, 1, 2):
    _lig.append([f"${_k}$", rf"${int(round(_u[_k])) // 1000}\,{int(round(_u[_k])) % 1000:03d}$", "oui"])
_lig.append([r"$\vdots$", r"$\vdots$", r"$\vdots$"])
for _k in (5, 6, 7):
    _v = f"{_u[_k]:.1f}".replace(".", "{,}")
    _lig.append([f"${_k}$", rf"$\approx {_v[0]}\,{_v[1:]}$", "oui" if _u[_k] <= 2500 else "non"])
_t, _w, _bas = tableau(_lig, [0.8, 1.7, 2.0], h=0.46, verts={(7, 0), (7, 1), (7, 2)})
FIGURES["x5_corrige"] = fig(_t + notes(-0.1, _bas - 0.12, [
    (r"boucle : tant que $u \le 2\,500$", LV),
    (r"renvoie $2026 + 7 = 2033$", "legG")]))
POINTS["x5"] = {"u5": _u[5], "u6": _u[6], "u7": _u[7]}

# x6 : 0,9^n autour de 0,5
_s6, _o6 = 25.0, 0.41


def X6(v):
    return (v - _o6) * _s6


_c = f"\\draw[axe] (0,0) -- ({f(X6(0.62))},0);\n"
_c += f"\\draw[{OR},line width=0.9pt,dash pattern=on 3pt off 2pt] ({f(X6(0.5))},-0.15) -- ({f(X6(0.5))},0.95);\n"
_c += noeud(X6(0.5), -0.55, r"$0{,}5$", f"petit,text={OR}", "north")
for _n in (5, 6, 7, 8):
    _v = 0.9 ** _n
    _vert = _n == 7
    _coul = VD if _vert else "otNavy"
    _c += f"\\fill[{_coul}] ({f(X6(_v))},0) circle (2.2pt);\n"
    _c += noeud(X6(_v), 0.14, f"$n = {_n}$", f"petit,text={_coul}", "south")
    _c += noeud(X6(_v), -0.1, rf"${_v:.2f}$".replace(".", "{,}"), f"petit,text={_coul}", "north")
FIGURES["x6_corrige"] = fig(_c + notes(-0.1, -1.0, [
    (r"$0{,}9^6 \approx 0{,}53 > 0{,}5$", "legG"),
    (r"$0{,}9^7 \approx 0{,}48 < 0{,}5$ : $n = 7$", LV),
    (r"année : $2026 + 7 = 2033$", LV)]))
POINTS["x6"] = {f"p{n}": 0.9 ** n for n in (5, 6, 7, 8)}

# x7 : arbre, chemins vers L en vert
_code, _ = arbre(X7, vert=lambda ch: ch[-1] == L,
                 feuille=lambda ch: {(E, L): "$0{,}16$", (NE, L): "$0{,}09$"}.get(tuple(ch), ""))
FIGURES["x7_corrige"] = _code.replace("\\end{tikzpicture}", notes(-0.1, -1.35, [
    (r"$P(L) = 0{,}16 + 0{,}09 = 0{,}25$", LV)]) + "\\end{tikzpicture}")
POINTS["x7"] = {"EL": 0.8 * 0.2, "nEL": 0.2 * 0.45}

# x8 : carré des proportions
_W, _H = 5.0, 2.4
_c = rect(0, 0, 0.8 * _W, _H, "otNavy", "otNavy!8", 0.7) + rect(0.8 * _W, 0, _W, _H, "otNavy", "otNavy!8", 0.7)
_c += rect(0, 0, 0.8 * _W, 0.2 * _H, VD, "otGreen!35", 0.7) + rect(0.8 * _W, 0, _W, 0.45 * _H, OR, "otOrange!25", 0.7)
_c += noeud(0.4 * _W, 0.1 * _H, r"$E \cap L$ : $0{,}16$", f"cel,text={VD}")
_c += noeud(0.9 * _W, 0.225 * _H, r"$0{,}09$", f"cel,text={OR}")
_c += noeud(0.4 * _W, _H + 0.08, r"$E$ : $0{,}8$", "petit,text=otNavy", "south") + noeud(0.9 * _W, _H + 0.08, r"$\overline{E}$ : $0{,}2$", "petit,text=otNavy", "south")
_c += noeud(0.4 * _W, 0.6 * _H, r"trajets en vélo électrique", "petit,text=otNavy")
_c += noeud(-0.08, 0.1 * _H, "$L$", f"petit,text={VD}", "east")
FIGURES["x8_corrige"] = fig(_c + notes(-0.4, -0.15, [
    (r"$P_L(E) = \frac{0{,}16}{0{,}16 + 0{,}09} = \frac{16}{25} = 0{,}64$", LV),
    (r"$P_E(L) = 0{,}2$ : l'indice est l'événement connu", "legG")], pas=0.62))
POINTS["x8"] = {"PLE": 0.16 / 0.25}

for _nom in ("ex_enonce",):
    assert "otGreen" not in FIGURES[_nom] and "legV" not in FIGURES[_nom], _nom
