# -*- coding: utf-8 -*-
"""Figures de la notion 152 (6e : Instructions, répétitions et chemins), style des livres.

Scripts : vrais blocs Scratch 3 dessinés par scratch.py (repris de la notion 248 de 3e) ;
chaque script est décrit une seule fois dans SCRIPTS, exécuté par scratch.executer, et les
tracés des corrigés sont produits par cette exécution (en vert). Les chemins sur quadrillage
sont calculés à partir des codes de flèches (fonction marcher), puis dessinés.
"""
import math
from scratch import *
from scratch import _n, _tex

PREAMBULE_EXTRA = PREAMBULE_SCRATCH
FIGURES = {}
TOLERE = {}
DONNEES = {}
TEXTE_BLOC = "textes blancs écrits sur le fond coloré des blocs Scratch : aucun trait sous le texte " \
             "(contrôlé par controle_scratch.py sur une version à fonds blancs)"


def scripts_fig(nom, scripts, corrige=False, **kw):
    FIGURES[nom] = figure_scripts(scripts, corrige=corrige, **kw)
    TOLERE[nom] = TEXTE_BLOC


def C(x, y):
    return "(%s ; %s)" % (nombre_fr(x), nombre_fr(y))


def depart(x=0, y=0, o=90):
    return [Drapeau(), EffacerTout(), AllerA(x, y), Orienter(o), StyloBas()]


# ======================================================================== SCRIPTS
SCRIPTS = {}
SCRIPTS["cours_calcul"] = {"Lutin": [[Drapeau(), Demander("Choisis un nombre"), Mettre("r", Op(Reponse(), "+", 2)),
                                      Mettre("r", Op(V("r"), "*", 4)), Mettre("r", Op(V("r"), "-", 3)), Dire(V("r"))]]}
SCRIPTS["cours_sequence"] = {"Lutin": [depart() + [Avancer(40), TournerG(90), Avancer(40), TournerG(90), Avancer(40),
                                                   TournerG(90), Avancer(40), TournerG(90)]]}
SCRIPTS["cours_repeter"] = {"Lutin": [depart() + [Repeter(4, [Avancer(40), TournerG(90)])]]}
SCRIPTS["cours_triangle"] = {"Lutin": [depart() + [Repeter(3, [Avancer(60), TournerG(120)])]]}

SCRIPTS["3609"] = {"Lutin": [[Drapeau(), Demander("Choisis un nombre"), Mettre("r", Op(Reponse(), "*", 3)),
                              Ajouter("r", 4), Dire(V("r"))]]}
SCRIPTS["3613"] = {"Lutin": [depart(20, 40) + [Avancer(60), TournerD(90), Avancer(30), TournerD(90), Avancer(60)]]}
SCRIPTS["3615"] = {"Lutin": [depart() + [Repeter(4, [Avancer(50), TournerG(90)])]]}
SCRIPTS["3616"] = {"Lutin": [depart(20, 20) + [Repeter(3, [Avancer(40), TournerG(90)])]]}
SCRIPTS["3616_corr"] = {"Lutin": [depart(20, 20) + [Repeter(4, [Avancer(40), TournerG(90)], hl=True)]]}
SCRIPTS["3612"] = {"Lutin": [[Drapeau(), Mettre("x", 0), Repeter(6, [Ajouter("x", 5)]), Dire(V("x"))]]}
SCRIPTS["3617"] = {"Lutin": [depart() + [Repeter(4, [Avancer(20), TournerG(90), Avancer(20), TournerD(90)])]]}
SCRIPTS["3628"] = {"Lutin": [depart() + [Repeter(3, [Repeter(4, [Avancer(30), TournerG(90)]), Avancer(40)])]]}
SCRIPTS["3622"] = {"Lutin": [depart() + [Repeter(2, [Avancer(80), TournerG(90), Avancer(40), TournerG(90)])]]}


def trace(cle):
    return executer(SCRIPTS[cle]).lutins["lutin"]


# ---------------------------------------------------------------- scripts dessinés
for cle in ("cours_calcul", "cours_sequence", "cours_repeter", "3609", "3613", "3615", "3616", "3612", "3617", "3628",
            "3622"):
    scripts_fig("sc_" + cle, [(None, SCRIPTS[cle]["Lutin"][0])])
scripts_fig("sc_3616_corr", [(None, SCRIPTS["3616_corr"]["Lutin"][0])], corrige=True)

# ---------------------------------------------------------------- tracés
lu = trace("cours_repeter")
FIGURES["cours_carre_trace"] = figure_trace(lu.segments, (-10, 50, -10, 50), 10, .075, depart=(0, 0), pas_lab=20,
                                            fleche=(lu.x, lu.y, lu.direction))
lu = trace("3613")
DONNEES["3613"] = (lu.x, lu.y, lu.direction, list(lu.segments))
FIGURES["tr_3613"] = figure_trace(lu.segments, (-10, 100, -10, 60), 10, .06, depart=(20, 40), pas_lab=20,
                                  fleche=(lu.x, lu.y, lu.direction),
                                  points=[(20, 40, C(20, 40), "south"), (80, 40, C(80, 40), "south"),
                                          (80, 10, C(80, 10), "north west")])
lu = trace("3615")
DONNEES["3615"] = (lu.x, lu.y, lu.direction, list(lu.segments))
FIGURES["tr_3615"] = figure_trace(lu.segments, (-10, 60, -10, 60), 10, .07, depart=(0, 0), pas_lab=20,
                                  fleche=(lu.x, lu.y, lu.direction))
lu = trace("3616")
DONNEES["3616"] = (lu.x, lu.y, lu.direction, list(lu.segments))
FIGURES["tr_3616"] = figure_trace(lu.segments, (-10, 70, -10, 70), 10, .065, vert=False, depart=(20, 20), pas_lab=20,
                                  fleche=(lu.x, lu.y, lu.direction))
lu = trace("3617")
DONNEES["3617"] = (lu.x, lu.y, lu.direction, list(lu.segments))
FIGURES["tr_3617"] = figure_trace(lu.segments, (-10, 90, -10, 90), 10, .055, depart=(0, 0), pas_lab=20,
                                  fleche=(lu.x, lu.y, lu.direction), points=[(80, 80, C(80, 80), "south east")])
lu = trace("3628")
DONNEES["3628"] = (lu.x, lu.y, lu.direction, list(lu.segments))
FIGURES["tr_3628"] = figure_trace(lu.segments, (-10, 130, -10, 40), 10, .055, depart=(0, 0), pas_lab=20,
                                  fleche=(lu.x, lu.y, lu.direction))
lu = trace("3622")
DONNEES["3622"] = (lu.x, lu.y, lu.direction, list(lu.segments))
FIGURES["tr_3622"] = figure_trace(lu.segments, (-10, 90, -10, 50), 10, .06, depart=(0, 0), pas_lab=20,
                                  fleche=(lu.x, lu.y, lu.direction))
DONNEES["3609"] = {e: executer(SCRIPTS["3609"], entrees=[e]).dits for e in (5, 0, 2.5, 9)}
DONNEES["3612"] = executer(SCRIPTS["3612"]).dits
DONNEES["cours_calcul"] = executer(SCRIPTS["cours_calcul"], entrees=[5]).dits


# ======================================================================== chemins sur quadrillage
DIR = {"→": (1, 0), "←": (-1, 0), "↑": (0, 1), "↓": (0, -1)}


def marcher(code, d=(0, 0)):
    pts = [d]
    for c in code:
        dx, dy = DIR[c]
        pts.append((pts[-1][0] + dx, pts[-1][1] + dy))
    return pts


def quadrillage(nx, ny, depart_, arrivee, obstacles, chemin=None, u=0.55, coul="otGreenDark", bloque=None):
    s = [r"\begin{tikzpicture}[line cap=round,line join=round]"]

    def P(x, y):
        return "(%s,%s)" % (_n(x * u), _n(y * u))
    for (a, b) in obstacles:
        s.append(r"\fill[otMuted!70] %s rectangle %s;" % (P(a, b), P(a + 1, b + 1)))
    s.append(r"\draw[otRule,line width=.5pt] %s grid %s;" % (P(0, 0), P(nx, ny)) if False else "")
    for i in range(nx + 1):
        s.append(r"\draw[otRule!80!black,line width=.45pt] %s -- %s;" % (P(i, 0), P(i, ny)))
    for j in range(ny + 1):
        s.append(r"\draw[otRule!80!black,line width=.45pt] %s -- %s;" % (P(0, j), P(nx, j)))
    s.append(r"\draw[otNavy,line width=.9pt] %s rectangle %s;" % (P(0, 0), P(nx, ny)))
    if chemin:
        pts = [(x + .5, y + .5) for x, y in chemin]
        s.append(r"\draw[%s,line width=1.6pt,-{Stealth[length=2.6mm]}] %s;" % (coul, " -- ".join(P(*p) for p in pts)))
    if bloque:
        x, y = bloque
        s.append(r"\draw[otRed!85!black,line width=1.4pt] %s -- %s;" % (P(x + .2, y + .2), P(x + .8, y + .8)))
        s.append(r"\draw[otRed!85!black,line width=1.4pt] %s -- %s;" % (P(x + .2, y + .8), P(x + .8, y + .2)))
    for (x, y), t, c in ((depart_, "D", "otNavy"), (arrivee, "A", "otOrange!90!black")):
        s.append(r"\draw[%s,line width=1.1pt,fill=white] %s circle (%s);" % (c, P(x + .5, y + .5), _n(u * .36)))
        s.append(r"\node[text=%s,font=\otMedium\bfseries\fontsize{9}{10}\selectfont] at %s {%s};" % (c, P(x + .5, y + .5), t))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


OBST11 = [(3, 0), (3, 1), (3, 2)]
CODE11 = "↑↑↑→→→→→→↓↓"
OBST23 = [(6, 2), (2, 3), (3, 3)]
CODE23 = "→→↑" * 4
CODE23B = "→↑→" * 4
DONNEES.update(OBST11=OBST11, CODE11=CODE11, OBST23=OBST23, CODE23=CODE23, CODE23B=CODE23B)

FIGURES["ch_3611_enonce"] = quadrillage(7, 5, (0, 0), (6, 1), OBST11)
FIGURES["ch_3611_corrige"] = quadrillage(7, 5, (0, 0), (6, 1), OBST11, chemin=marcher(CODE11))
FIGURES["ch_3623_enonce"] = quadrillage(10, 6, (0, 0), (8, 4), OBST23)
p23 = marcher(CODE23)
bloc = next(p for p in p23 if p in OBST23)
DONNEES["3623_bloque"] = bloc
FIGURES["ch_3623_corrige1"] = quadrillage(10, 6, (0, 0), (8, 4), OBST23, chemin=p23[:p23.index(bloc) + 1],
                                          coul="otRed!85!black", bloque=bloc)
FIGURES["ch_3623_corrige2"] = quadrillage(10, 6, (0, 0), (8, 4), OBST23, chemin=marcher(CODE23B))
FIGURES["cours_chemin"] = quadrillage(6, 4, (0, 0), (5, 3), [(2, 0), (2, 1)], chemin=marcher("↑↑→→→→→↑"))


# ------------------------------------------------------------------ reprise des schémas (17/11)
def suite_boites(etapes, titre=None, coul="otGreenDark", fond="otGreen!12", x0=0.0, croix=False):
    s = []
    if titre:
        s.append(r"\node[text=%s,anchor=south] at (%s,.45) {%s};" % (coul, _n(x0), titre))
    for i, t in enumerate(etapes):
        y = -i * .95
        s.append(r"\node[draw=%s,fill=%s,rounded corners=3pt,text=%s,minimum width=4.6cm,minimum height=.6cm] (b%d_%d) at (%s,%s) {%s};"
                 % (coul, fond, coul, int(x0 * 10), i, _n(x0), _n(y), t))
        if i:
            s.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] (b%d_%d.south) -- (b%d_%d.north);" % (coul, int(x0 * 10), i - 1, int(x0 * 10), i))
    return s


def chaussettes():
    s = [r"\begin{tikzpicture}"]
    s += suite_boites(["mettre ses chaussettes", "mettre ses chaussures"], "dans cet ordre : correct", x0=0.0)
    s += suite_boites(["mettre ses chaussures", "mettre ses chaussettes"], "ordre inversé : impossible", "otOrange!85!black", "otOrange!12", x0=5.4)
    s.append(r"\node[text=otNavy,anchor=north] at (2.7,-1.55) {mêmes instructions, ordre différent : autre résultat};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def tartine():
    s = [r"\begin{tikzpicture}"]
    s += suite_boites(["b. prendre une tranche de pain", "d. ouvrir le pot de confiture", "a. étaler la confiture", "e. refermer le pot de confiture"],
                      "la séquence : 4 instructions")
    s.append(r"\node[text=otOrange!85!black,anchor=west,align=left] at (2.6,-1.4) {c. « fais quelque chose\\de bon » : écartée,\\pas une instruction};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


SCRIPTS["tri_rate"] = {"Lutin": [depart() + [Repeter(3, [Avancer(60), TournerG(60)])]]}
SCRIPTS["tri_juste"] = {"Lutin": [depart() + [Repeter(3, [Avancer(60), TournerG(120)])]]}
_lr = trace("tri_rate")
_lj = trace("tri_juste")
_t = figure_trace(_lj.segments, (-10, 100, -10, 110), 10, .042, depart=(0, 0), pas_lab=20,
                  autres=[(_lr.segments, "otOrange!85!black,line width=1.1pt,dash pattern=on 3pt off 2pt")])
FIGURES["cours_triangle_rate"] = _t.replace(r"\end{tikzpicture}",
    r"\node[text=otGreenDark,anchor=north west,align=left] at (0,-1.0) {vert : virages de $120$ degrés, le triangle se ferme};" + "\n"
    + r"\node[text=otOrange!85!black,anchor=north west,align=left] at (0,-1.5) {pointillés : virages de $60$ degrés, il reste ouvert};" + "\n"
    + r"\end{tikzpicture}")
FIGURES["cours_chaussettes"] = chaussettes()
FIGURES["ex3608_q2_corrige"] = tartine()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def chaine(valeurs, ops, y, coul, fond, sens=1, pas=2.6, nom="c"):
    """Cases reliées par des flèches portant l'opération ; sens=-1 : flèches de droite à gauche."""
    s = []
    for i, v in enumerate(valeurs):
        s.append(r"\node[draw=%s,fill=%s,rounded corners=3pt,text=%s,minimum width=1.2cm,minimum height=.62cm] (%s%d) at (%s,%s) {%s};"
                 % (coul, fond, coul, nom, i, i * pas, y, v))
    for i, op in enumerate(ops):
        a, b = ("%s%d" % (nom, i), "%s%d" % (nom, i + 1)) if sens == 1 else ("%s%d" % (nom, i + 1), "%s%d" % (nom, i))
        s.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2.2mm]}] (%s) -- node[above,text=%s,inner sep=2pt] {%s} (%s);" % (coul, a, coul, op, b))
    return s


def ex3609_q5():
    s = [r"\begin{tikzpicture}"]
    s += chaine([r"$?$", r"$?$", r"$31$"], [r"$\times 3$", r"$+ 4$"], 0, "otNavy", "otSky", nom="a")
    s += chaine([r"$9$", r"$27$", r"$31$"], [r"$\div 3$", r"$- 4$"], -1.5, "otGreenDark", "otGreen!12", sens=-1, nom="r")
    s.append(r"\node[anchor=east,text=otNavy] at (-.8,0) {le programme};")
    s.append(r"\node[anchor=east,text=otGreenDark] at (-.8,-1.5) {on remonte};")
    s.append(r"\node[anchor=north west,text=otGreenDark,align=left] at (-3.0,-2.15) {on défait les opérations dans l'ordre inverse :\\$31 - 4 = 27$, puis $27 \div 3 = 9$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def ex3612_q2():
    k = .26
    s = [r"\begin{tikzpicture}"]
    s.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2.2mm]}] (-.3,0) -- (%s,0);" % _n(30 * k + .5))
    for v in range(0, 31, 5):
        s.append(r"\draw[otMuted,line width=.8pt] (%s,-.12) -- (%s,.12);" % (_n(v * k), _n(v * k)))
        s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.18) {$%d$};" % (_n(v * k), v))
    for t in range(6):
        a, b = t * 5 * k, (t + 1) * 5 * k
        s.append(r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (%s,.15) to[bend left=55] (%s,.15);" % (_n(a), _n(b)))
        s.append(r"\node[anchor=south,text=otGreenDark,inner sep=1pt] at (%s,.62) {\small tour %d};" % (_n((a + b) / 2), t + 1))
    s.append(r"\node[anchor=north west,text=otGreenDark,align=left] at (0,-.75) {x part de $0$ ; chaque tour ajoute $5$\\à la valeur précédente : $6 \times 5 = 30$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex3609_q5_corrige"] = ex3609_q5()
FIGURES["ex3612_q2_corrige"] = ex3612_q2()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
