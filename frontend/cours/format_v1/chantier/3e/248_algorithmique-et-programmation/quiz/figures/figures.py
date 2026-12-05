# -*- coding: utf-8 -*-
r"""Figures du quiz « Algorithmique et programmation » (3e, notion 248).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Les scripts sont de vrais blocs Scratch 3, dessinés par le module du cours (../../figures/scratch.py) :
formes et couleurs officielles, textes mesurés. Chaque script est décrit UNE fois dans SCRIPTS ; verif_quiz.py
l'exécute (traduction Python du même objet) et les tracés des corrigés sont produits par cette exécution.
Énoncé : le script seul (aucun vert). Corrigé : tableau d'exécution, tracé du lutin ou schéma, résultat en vert.
Contrôle « aucun texte sur un trait » des blocs : controle_scratch.py (fonds blancs, textes noirs).
Largeur : ≤ 6,8 cm pour les schémas ; scripts ≤ 900 px, sauf c5_enonce (le bloc « nombre aléatoire entre … et … »
dans une boucle impose environ 1 000 px, comme l'exercice 2455 du cours).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figures"))
from scratch import *  # noqa: E402,F401,F403
from scratch import _n, _tex  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_SCRATCH + r"""
\tikzset{
  noteV/.style={text=otGreenDark,align=center,inner sep=1pt},
  noteN/.style={text=otInk,align=center,inner sep=1pt},
  cot/.style={line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
}
"""
FIGURES = {}
TOLERE = {}
TEXTE_BLOC = "textes blancs écrits sur le fond coloré des blocs Scratch : aucun trait sous le texte " \
             "(contrôlé par controle_scratch.py sur une version à fonds blancs)"
VERT, NAVY, ORANGE = "otGreenDark", "otNavy", "otOrange!85!black"

# ======================================================================== SCRIPTS (relus par verif_quiz.py)
SCRIPTS = {}
SCRIPTS["a2"] = {"Lutin": [[Drapeau(), Mettre("total", 8), Ajouter("total", 5), Mettre("total", 4), Dire(V("total"))]]}
SCRIPTS["a3"] = {"Lutin": [[Drapeau(), Demander("Nombre ?"), Mettre("n", Reponse()), Mettre("r", Op(V("n"), "*", 5)),
                            Ajouter("r", 6), Mettre("r", Op(V("r"), "/", 2)), Dire(V("r"))]]}
SCRIPTS["a4"] = {"Lutin": [[Drapeau(), Demander("Température ?"), Mettre("t", Reponse()),
                            Si(Et(Cmp(V("t"), ">", 15), Cmp(V("t"), "<", 25)), [Dire("agréable")], sinon=[Dire("à éviter")])]]}
SCRIPTS["a5"] = {"Lutin": [[Drapeau(), Demander("Entier ?"), Mettre("n", Reponse()),
                            Si(Cmp(Mod(V("n"), 2), "=", 0),
                               [Si(Cmp(Mod(V("n"), 3), "=", 0), [Dire("multiple de 6")], sinon=[Dire("pair")])],
                               sinon=[Dire("impair")])]]}
SCRIPTS["b1"] = {"Lutin": [[Drapeau(), Mettre("m", 10), Repeter(7, [Ajouter("m", 4)]), Dire(V("m"))]]}
SCRIPTS["b3"] = {"Lutin": [[Drapeau(), Mettre("v", 200), JusquA(Cmp(V("v"), "<", 30), [Mettre("v", Op(V("v"), "-", 45))]),
                            Dire(V("v"))]]}
SCRIPTS["b4"] = {"Lutin": [[Drapeau(), EffacerTout(), AllerA(-50, 40), StyloBas(), AjouterX(80), AjouterY(-70),
                            Orienter(-90), Avancer(60)]]}
SCRIPTS["b5"] = {"Lutin": [[Drapeau(), EffacerTout(), AllerA(0, 0), Orienter(90), StyloBas(),
                            Repeter(8, [Avancer(25), TournerG(45)])]]}
SCRIPTS["c1"] = {"Lutin": [[Definir("motif", ["a"]), Repeter(2, [Avancer(Param("a")), TournerG(90),
                                                                 Avancer(Op(Param("a"), "/", 2)), TournerG(90)])],
                           [Drapeau(), EffacerTout(), AllerA(0, 0), Orienter(90), StyloBas(), Appel("motif", [60])]]}
SCRIPTS["c2"] = {"Chef": [[Drapeau(), Envoyer("go")]],
                 "Robot": [[Recoit("go"), Dire("Je pars !")]],
                 "Fusée": [[Recoit("go"), Dire("Décollage !")]]}
SCRIPTS["c3"] = {"Lutin": [[Definir("étape", ["L"]), Avancer(Param("L")), TournerG(90)],
                           [Drapeau(), EffacerTout(), AllerA(0, 0), Orienter(90), StyloBas(), Mettre("d", 10),
                            Repeter(4, [Appel("étape", [V("d")]), Ajouter("d", 10)])]]}
SCRIPTS["c5"] = {"Lutin": [[Drapeau(), Mettre("gains", 0),
                            Repeter(500, [Mettre("p", Alea(1, 5)), Si(Cmp(V("p"), "<", 3), [Ajouter("gains", 1)])]),
                            Dire(Op(V("gains"), "/", 500))]]}


def def_etoile():
    return [Definir("étoile", ["c"]), StyloBas(), Repeter(5, [Avancer(Param("c")), TournerD(144)]), StyloHaut()]


def principal(c=40, alea=False):
    entree = [Mettre("n", Alea(1, 8))] if alea else [Demander("Combien d'étoiles ?"), Mettre("n", Reponse())]
    return ([Drapeau(), EffacerTout(), Orienter(90)] + entree
            + [Si(Cmp(V("n"), ">", 5), [Mettre("n", 5)]), Mettre("x", -200),
               Repeter(V("n"), [AllerA(V("x"), 0), Appel("étoile", [c]), Ajouter("x", 80)])])


SCRIPTS["x"] = {"Lutin": [principal(), def_etoile()]}
SCRIPTS["x7"] = {"Lutin": [principal(80), def_etoile()]}
SCRIPTS["x8"] = {"Lutin": [principal(alea=True), def_etoile()]}

DONNEES = {"etoile": {"c": 40, "angle": 144, "depart": -200, "pas_x": 80, "max": 5}, "x7_c": 80, "x8_max_alea": 8,
           "c5": {"essais": 500, "boules": 5, "gagnantes": 2}}


# ======================================================================== outils
def f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *corps, r"\end{tikzpicture}"])


def piles(cle, titres=None):
    out = []
    for lutin, scripts in SCRIPTS[cle].items():
        for k, sc in enumerate(scripts):
            out.append(((titres or {}).get((lutin, k), ""), sc))
    return out


def scripts_fig(nom, scripts, corrige=False, notes=()):
    code = figure_scripts(scripts, corrige=corrige)
    if notes:
        code = code.replace(r"\end{tikzpicture}", "\n".join(notes) + "\n" + r"\end{tikzpicture}")
    FIGURES[nom] = code
    TOLERE[nom] = TEXTE_BLOC


def table(lignes, largeurs, h=.58, fonds=None, coul=None, police=r"\small"):
    """Tableau : première ligne d'en-tête (fond bleu clair). Renvoie (code, largeur, hauteur)."""
    fonds, coul = fonds or {}, coul or {}
    X = [0.0]
    for w in largeurs:
        X.append(X[-1] + w)
    W, nr = X[-1], len(lignes)
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(-h))]
    for (i, j), c in fonds.items():
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(X[j]), f(-i * h), f(X[j + 1]), f(-(i + 1) * h)))
    s.append(r"\draw[otNavy!55,line width=.6pt] (0,0) rectangle (%s,%s);" % (f(W), f(-nr * h)))
    for i in range(1, nr):
        s.append(r"\draw[otNavy!55,line width=.6pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(W), f(-i * h)))
    for x in X[1:-1]:
        s.append(r"\draw[otNavy!55,line width=.6pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-nr * h)))
    for i, row in enumerate(lignes):
        for j, t in enumerate(row):
            s.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};"
                     % (coul.get((i, j), "otInk"), police, f((X[j] + X[j + 1]) / 2), f(-(i + .5) * h), t))
    return s, W, nr * h


def sous(W, H, texte, style="noteN", dy=.14):
    return r"\node[%s,anchor=north] at (%s,%s) {%s};" % (style, f(W / 2), f(-H - dy), texte)


def C(x, y):
    return r"$(%s\ ;\ %s)$" % (f(x), f(y))


def executer_cle(cle, **kw):
    return executer(SCRIPTS[cle], **kw)


def trace_fig(segs, fenetre, pas, u, depart=None, fleche=None, pts=(), autres=(), pas_lab=None, sans_repere=False, extra=()):
    """Tracé du lutin (vert) ; étiquettes des points en police du texte, vertes."""
    code = figure_trace(segs, fenetre, pas, u, vert=True, depart=depart, fleche=fleche, autres=autres,
                        pas_lab=pas_lab, sans_repere=sans_repere, legende_axes=not sans_repere)
    lab = []
    for (x, y, t, anc) in pts:
        # étiquette écartée du point (4 pt) : son fond blanc ne touche jamais le tracé
        dx = .14 * (("west" in anc) - ("east" in anc))
        dy = .14 * (("south" in anc) - ("north" in anc))
        lab.append(r"\fill[otGreenDark] (%s,%s) circle (1.6pt);" % (f(x * u), f(y * u)))
        lab.append(r"\node[anchor=%s,inner sep=1.5pt,text=otGreenDark,font=\small] at (%s,%s) {%s};"
                   % (anc, f(x * u + dx), f(y * u + dy), t))
    return code.replace(r"\end{tikzpicture}", "\n".join(lab + list(extra)) + "\n" + r"\end{tikzpicture}")


# ======================================================================== quiz 1
FORMES = [("bloc chapeau", Drapeau(), "démarre un script"),
          ("bloc en C", Repeter(3, []), "contient d’autres blocs : boucle ou test"),
          ("bloc hexagonal", Seul(Cmp(V("a"), "=", 5)), "une condition, vraie ou fausse"),
          ("bloc arrondi", Seul(Op(V("a"), "*", 2)), "une valeur : nombre, variable, calcul")]


def fig_formes(corrige):
    s = []
    y = 0.0
    for nom, b, role in FORMES:
        s.append(r"\node[anchor=north west,inner sep=0pt,text=otNavy,font=\scrT] at (0,%s) {%s};" % (_n(y), _tex(nom)))
        yb = y - 15.0
        h = b.hauteur()
        s += dessin_pile([b], 0, yb) if b.genre == "chapeau" else b.dessin(0, yb)
        y = yb - h - 6.0
        if corrige:
            s.append(r"\node[anchor=north west,inner sep=0pt,text=otGreenDark] at (0,%s) {%s};" % (_n(y), role))
            y -= 14.0
        y -= 10.0
    return "\n".join([r"\begin{tikzpicture}[x=1pt,y=1pt,line cap=round]"] + s + [r"\end{tikzpicture}"])


FIGURES["a1_enonce"] = fig_formes(False)
FIGURES["a1_corrige"] = fig_formes(True)
TOLERE["a1_enonce"] = TOLERE["a1_corrige"] = TEXTE_BLOC

scripts_fig("a2_enonce", piles("a2"))
_s, _W, _H = table([["bloc exécuté", "total"], ["mettre total à $8$", "$8$"], ["ajouter $5$ à total", "$13$"],
                    ["mettre total à $4$", "$4$"]], [3.7, 1.4], fonds={(3, 1): "otGreen!25"}, coul={(3, 1): VERT})
FIGURES["a2_corrige"] = tz(*_s, sous(_W, _H, r"le lutin dit $4$ :\\« mettre » a remplacé $13$ par $4$", "noteV"))

scripts_fig("a3_enonce", piles("a3"))
_s, _W, _H = table([["bloc exécuté", "n", "r"], ["mettre n à réponse", "$2{,}4$", "—"],
                    [r"mettre r à n $\ast$ 5", "$2{,}4$", "$12$"], ["ajouter $6$ à r", "$2{,}4$", "$18$"],
                    ["mettre r à r / 2", "$2{,}4$", "$9$"]], [3.6, 1.15, 1.15], fonds={(4, 2): "otGreen!25"}, coul={(4, 2): VERT})
FIGURES["a3_corrige"] = tz(*_s, sous(_W, _H, r"le lutin dit $9$", "noteV"))

scripts_fig("a4_enonce", piles("a4"))


def fig_a4():
    u, x0 = .29, 12

    def X(v):
        return (v - x0) * u
    s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(X(32)),
         r"\draw[%s,line width=2.4pt] (%s,0) -- (%s,0);" % (ORANGE, f(X(12.3)), f(X(15))),
         r"\draw[%s,line width=2.4pt] (%s,0) -- (%s,0);" % (ORANGE, f(X(25)), f(X(31.4))),
         r"\draw[otGreenDark,line width=3pt] (%s,0) -- (%s,0);" % (f(X(15)), f(X(25)))]
    for v in range(13, 32):
        s.append(r"\draw[otInk,line width=.5pt] (%s,-.08) -- (%s,.08);" % (f(X(v)), f(X(v))))
    for v in (15, 19, 25, 30):
        s.append(r"\node[anchor=north,text=otInk,font=\small] at (%s,-.16) {$%d$};" % (f(X(v)), v))
    s += [r"\draw[%s,line width=1pt,fill=white] (%s,0) circle (3pt);" % (ORANGE, f(X(15))),
          r"\draw[%s,line width=1pt,fill=white] (%s,0) circle (3pt);" % (ORANGE, f(X(25))),
          r"\fill[otGreenDark] (%s,0) circle (2.6pt);" % f(X(19)),
          r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(X(30))),
          r"\node[anchor=south,text=otGreenDark] at (%s,.2) {« agréable »};" % f(X(20)),
          r"\node[anchor=south,text=%s] at (%s,.2) {« à éviter »};" % (ORANGE, f(X(28.5))),
          r"\node[noteN,anchor=north] at (%s,-.75) {$15 < 15$ et $25 < 25$ sont faux :\\$15$ et $25$ sont exclus};" % f(X(22))]
    return tz(*s)


FIGURES["a4_corrige"] = fig_a4()

scripts_fig("a5_enonce", piles("a5"))
_l = [["n", "reste ÷ 2", "reste ÷ 3", "le lutin dit"]]
for _v in (12, 21, 8, 15, 30):
    _dit = "impair" if _v % 2 else ("multiple de 6" if _v % 3 == 0 else "pair")
    _l.append(["$%d$" % _v, "$%d$" % (_v % 2), "$%d$" % (_v % 3), _dit])
_s, _W, _H = table(_l, [.95, 1.6, 1.6, 2.45], coul={(i, 3): VERT for i in range(1, 6)})
FIGURES["a5_corrige"] = tz(*_s, sous(_W, _H, r"pair (reste $0$ par $2$), puis reste $0$ par $3$ :\\multiple de $6$", "noteV"))

# ======================================================================== quiz 2
scripts_fig("b1_enonce", piles("b1"))
_s, _W, _H = table([["tour"] + ["$%d$" % k for k in range(1, 8)], ["m à la fin"] + ["$%d$" % (10 + 4 * k) for k in range(1, 8)]],
                   [2.0] + [.62] * 7, fonds={(1, 7): "otGreen!25"}, coul={(1, 7): VERT})
FIGURES["b1_corrige"] = tz(*_s, sous(_W, _H, r"au départ, m $= 10$ ; « dire m », après la boucle : $38$", "noteV"))


def fig_b2():
    L = 1.3
    return tz(r"\draw[otNavy,line width=1.2pt,-{Stealth[length=2.6mm]}] (0,0) -- (%s,0);" % f(-L),
              r"\node[anchor=east,text=otNavy,align=center] at (%s,0) {orientation $-90$\\(avant)};" % f(-L - .12),
              r"\draw[otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}] (0,0) -- (0,%s);" % f(L),
              r"\node[anchor=south,text=otGreenDark] at (0,%s) {orientation $0$ (après)};" % f(L + .08),
              r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] (172:.85) arc (172:98:.85);" % ORANGE,
              r"\node[anchor=north,text=%s,align=center] at (-.9,-.3) {$90^\circ$ dans le sens\\des aiguilles d’une montre};" % ORANGE,
              r"\fill[otNavy] (0,0) circle (2.4pt);")


FIGURES["b2_corrige"] = fig_b2()

scripts_fig("b3_enonce", piles("b3"))
_vals = [200, 155, 110, 65, 20]
_s, _W, _H = table([["v au test"] + ["$%d$" % v for v in _vals], ["v < 30 ?"] + ["non"] * 4 + ["oui"]],
                   [2.0] + [.86] * 5, fonds={(1, 5): "otGreen!25"}, coul={(1, 5): VERT})
FIGURES["b3_corrige"] = tz(*_s, sous(_W, _H, r"$4$ passages dans la boucle, puis arrêt :\\le lutin dit $20$", "noteV"))

scripts_fig("b4_enonce", piles("b4"))
_lu = executer_cle("b4").lutins["lutin"]
FIGURES["b4_corrige"] = trace_fig(
    _lu.segments, (-70, 50, -50, 60), 10, .05, depart=(-50, 40), pas_lab=20, fleche=(_lu.x, _lu.y, _lu.direction),
    pts=[(-50, 40, "1 : " + C(-50, 40), "south"), (30, 40, "2 : " + C(30, 40), "south"),
         (30, -30, "3 : " + C(30, -30), "north"), (-30, -30, "4 : " + C(-30, -30), "north")])

scripts_fig("b5_enonce", piles("b5"))


def fig_b5():
    lu = executer_cle("b5").lutins["lutin"]
    u = .062
    s = []
    P1 = (25 * u, 0)
    s += [r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.5pt] (%s,0) -- (%s,0);" % (ORANGE, f(P1[0]), f(P1[0] + .75)),
          r"\draw[%s,line width=.9pt] (%s,0) arc (0:45:.55);" % (ORANGE, f(P1[0] + .55)),
          r"\node[anchor=west,text=%s] at (%s,.12) {$45^\circ$};" % (ORANGE, f(P1[0] + .62)),
          r"\draw[otGreenDark,line width=.9pt] (.42,0) arc (0:135:.42);",
          r"\node[text=otGreenDark] at (.62,.62) {$135^\circ$};",
          r"\node[noteV,anchor=north west] at (%s,%s) {$8 \times 45^\circ = 360^\circ$\\périmètre :\\$8 \times 25 = 200$ pas};"
          % (f(45 * u), f(-.05))]
    code = figure_trace(lu.segments, (-20, 45, -5, 65), 10, u, vert=True, sans_repere=True, depart=(0, 0),
                        fleche=(lu.x, lu.y, lu.direction))
    return code.replace(r"\end{tikzpicture}", "\n".join(s) + "\n" + r"\end{tikzpicture}")


FIGURES["b5_corrige"] = fig_b5()

# ======================================================================== quiz 3
_TP = {("Lutin", 0): "Bloc personnalisé", ("Lutin", 1): "Script principal"}
scripts_fig("c1_enonce", piles("c1", _TP))


def fig_c1():
    lu = executer_cle("c1").lutins["lutin"]
    u = .065
    s = [r"\draw[cot,%s] (0,%s) -- (%s,%s);" % (ORANGE, f(-.42), f(60 * u), f(-.42)),
         r"\node[anchor=north,text=%s] at (%s,-.45) {a $= 60$ pas};" % (ORANGE, f(30 * u)),
         r"\draw[cot,%s] (%s,0) -- (%s,%s);" % (ORANGE, f(60 * u + .35), f(60 * u + .35), f(30 * u)),
         r"\node[anchor=west,text=%s,align=left] at (%s,%s) {a / 2\\$= 30$ pas};" % (ORANGE, f(60 * u + .42), f(15 * u)),
         r"\node[noteV] at (%s,%s) {rectangle};" % (f(30 * u), f(15 * u))]
    code = figure_trace(lu.segments, (0, 60, 0, 30), 10, u, vert=True, sans_repere=True, depart=(0, 0),
                        fleche=(lu.x, lu.y, lu.direction))
    return code.replace(r"\end{tikzpicture}", "\n".join(s) + "\n" + r"\end{tikzpicture}")


FIGURES["c1_corrige"] = fig_c1()

scripts_fig("c2_enonce", piles("c2", {("Chef", 0): "Lutin Chef", ("Robot", 0): "Lutin Robot", ("Fusée", 0): "Lutin Fusée"}))
FIGURES["c2_corrige"] = tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,align=center,inner sep=4pt,text=otInk] (c) at (0,0) {Chef :\\envoie « go »};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,align=center,inner sep=4pt,text=otGreenDark] (r) at (3.9,.75) {Robot :\\dit « Je pars ! »};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,align=center,inner sep=4pt,text=otGreenDark] (u) at (3.9,-.75) {Fusée :\\dit « Décollage ! »};",
    r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (c.east) -- (r.west);",
    r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (c.east) -- (u.west);",
    r"\node[noteN,anchor=north] at (2,-1.45) {« go » déclenche tous les scripts\\« quand je reçois go », de tous les lutins};")

scripts_fig("c3_enonce", piles("c3", _TP))


def fig_c3():
    lu = executer_cle("c3").lutins["lutin"]
    u = .085
    s = [r"\node[anchor=north,text=otGreenDark] at (%s,-.05) {$10$};" % f(5 * u),
         r"\node[anchor=west,text=otGreenDark] at (%s,%s) {$20$};" % (f(10 * u + .05), f(10 * u)),
         r"\node[anchor=south,text=otGreenDark] at (%s,%s) {$30$};" % (f(-5 * u), f(20 * u + .05)),
         r"\node[anchor=east,text=otGreenDark] at (%s,0) {$40$};" % f(-20 * u - .05),
         r"\node[noteV,anchor=north] at (%s,%s) {$10 + 20 + 30 + 40 = 100$ pas};" % (f(-5 * u), f(-20 * u - .3))]
    code = figure_trace(lu.segments, (-20, 10, -20, 20), 10, u, vert=True, sans_repere=True, depart=(0, 0),
                        fleche=(lu.x, lu.y, lu.direction))
    return code.replace(r"\end{tikzpicture}", "\n".join(s) + "\n" + r"\end{tikzpicture}")


FIGURES["c3_corrige"] = fig_c3()


def fig_c4():
    bx = r"\node[draw=%s,line width=.8pt,rounded corners=2pt,inner sep=3pt,minimum height=.5cm,text=%s,font=\small,anchor=west] (%s) at %s {%s};"
    t = r"\node[anchor=west,text=otNavy,font=\otRegular\bfseries\small] at (-1.6,%s) {%s};"
    lane = r"\node[anchor=east,text=otMuted,font=\small] at (-.1,%s) {%s};"
    fl = r"\draw[%s,line width=.8pt,-{Stealth[length=1.8mm]}] %s;"
    s = [t % ("0", "sans « et attendre »"),
         lane % ("-.6", "émetteur"), lane % ("-1.35", "récepteur"),
         bx % ("otNavy", "otInk", "e1", "(0,-.6)", "envoyer"),
         bx % (ORANGE, ORANGE, "s1", "($(e1.east)+(.45,0)$)", "suite, tout de suite"),
         bx % ("otNavy", "otInk", "r1", "(.35,-1.35)", "script « bonus »"),
         fl % ("otNavy", "(e1.east) -- (s1.west)"),
         fl % ("otNavy", "(e1.south -| r1.north west) ++(.25,0) -- ++(0,-.27)"),
         t % ("-2.1", "avec « et attendre »"),
         lane % ("-2.7", "émetteur"), lane % ("-3.45", "récepteur"),
         bx % ("otNavy", "otInk", "e2", "(0,-2.7)", "envoyer"),
         bx % ("otNavy", "otInk", "r2", "(.35,-3.45)", "script « bonus »"),
         bx % ("otGreenDark", "otGreenDark", "s2", "($(r2.east)+(.5,.75)$)", "suite"),
         r"\draw[otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt] (e2.east) -- (s2.west);",
         r"\node[anchor=south,text=otGreenDark,font=\small] at ($(e2.east)!.5!(s2.west)$) {attend};",
         fl % ("otNavy", "(e2.south -| r2.north west) ++(.25,0) -- ++(0,-.27)"),
         fl % ("otGreenDark", "(r2.east) -| (s2.south)")]
    return tz(*s)


FIGURES["c4_corrige"] = fig_c4()

scripts_fig("c5_enonce", piles("c5"))


def fig_c5():
    for g in range(2026, 2200):   # une exécution typique : fréquence à moins de 0,015 de 0,4, sans être égale
        fr = executer_cle("c5", graine=g).dits[0]
        if 0 < abs(fr - .4) < .015:
            break
    s = []
    for k in range(1, 6):
        x = (k - 1) * .82
        g = k < 3
        s.append(r"\draw[%s,line width=.9pt,fill=%s] (%s,0) circle (.3);" % (VERT if g else NAVY, "otGreen!25" if g else "white", f(x)))
        s.append(r"\node[text=%s] at (%s,0) {$%d$};" % (VERT if g else NAVY, f(x), k))
    s += [r"\draw[otGreenDark,line width=.6pt] (-.3,-.42) -- (1.12,-.42);",
          r"\node[anchor=north,text=otGreenDark,font=\small] at (.41,-.45) {p $< 3$ : gagné};",
          r"\node[noteV,anchor=north west] at (3.75,.42) {probabilité :\\$\dfrac{2}{5} = 0{,}4$};",
          r"\node[noteN,anchor=north] at (2.6,-1.05) {une exécution du script : le lutin dit $%s$,\\une fréquence proche de $0{,}4$, pas égale};"
          % ("%s" % ("%g" % fr)).replace(".", "{,}")]
    return tz(*s)


FIGURES["c5_corrige"] = fig_c5()

# ======================================================================== épreuve : la guirlande d'étoiles
_TX = {("Lutin", 0): "Script principal", ("Lutin", 1): "Bloc personnalisé"}
scripts_fig("x_etoiles", piles("x", _TX))

_h = Drapeau()
_h.hl = True
_p1, _p2 = [_h, EffacerTout(), Orienter(90)], [Definir("étoile", ["c"]), StyloBas()]
_bas = -(15 + mesure_script(_p1)[1] + 16 + 15 + mesure_script(_p2)[1]) - 9
scripts_fig("x1_corrige", [("Script principal (début)", _p1), ("Bloc personnalisé (début)", _p2)], corrige=True,
            notes=[r"\node[anchor=north west,inner sep=0pt,text=otGreenDark,align=left] at (0,%s) "
                   r"{chapeau vert : le script démarre\\au clic sur le drapeau vert ;\\« définir » : seulement à chaque appel};" % _n(_bas)])

_s, _W, _H = table([["tour", "x au début", "x à la fin"], ["$1$", "$-200$", "$-120$"], ["$2$", "$-120$", "$-40$"],
                    ["$3$", "$-40$", "$40$"]], [1.2, 2.2, 2.2], fonds={(1, 2): "otGreen!25"}, coul={(1, 2): VERT})
FIGURES["x2_corrige"] = tz(*_s, sous(_W, _H, r"chaque tour : « ajouter $80$ à x »", "noteV"))


def guirlande(cle, entrees):
    return executer(SCRIPTS[cle], entrees=entrees).lutins["lutin"]


_lu = guirlande("x", [8])
FIGURES["x3_corrige"] = trace_fig(
    _lu.segments, (-220, 180, -40, 40), 20, .0155, pas_lab=100,
    extra=[r"\node[anchor=south,text=otGreenDark,font=\small] at (%s,%s) {$%d$};" % (f((-180 + 80 * k) * .0155), f(17 * .0155), k + 1)
           for k in range(5)]
    + [r"\node[noteV,anchor=north] at (%s,%s) {réponse $8$ : $8 > 5$, donc n devient $5$ : $5$ étoiles};"
       % (f(-20 * .0155), f(-40 * .0155 - .42))])

_s, _W, _H = table([["tour", "$1$", "$2$", "$3$", "$4$"], ["x à la fin", "$-120$", "$-40$", "$40$", "$120$"]],
                   [2.0, 1.05, 1.05, 1.05, 1.05], fonds={(1, 4): "otGreen!25"}, coul={(1, 4): VERT})
FIGURES["x4_corrige"] = tz(*_s, sous(_W, _H, r"$-200 + 4 \times 80 = 120$", "noteV"))


def fig_x5():
    lu = executer({"Lutin": [[Drapeau(), EffacerTout(), AllerA(0, 0), Orienter(90), Appel("étoile", [40])], def_etoile()]}).lutins["lutin"]
    u = .07
    P1 = (40 * u, 0)
    s = [r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.5pt] (%s,0) -- (%s,0);" % (ORANGE, f(P1[0]), f(P1[0] + .8)),
         r"\draw[%s,line width=.9pt,-{Stealth[length=1.8mm]}] (%s,0) arc (0:-144:.5);" % (ORANGE, f(P1[0] + .5)),
         r"\node[anchor=north west,text=%s] at (%s,%s) {$144^\circ$};" % (ORANGE, f(P1[0] + .3), f(-.38)),
         r"\node[noteV,anchor=west] at (%s,%s) {$5$ virages de $144^\circ$ :\\$5 \times 144^\circ = 720^\circ$,\\soit $2$ tours complets};"
         % (f(P1[0] + 1.25), f(-.2))]
    code = figure_trace(lu.segments, (0, 40, -24, 15), 10, u, vert=True, sans_repere=True, depart=(0, 0))
    return code.replace(r"\end{tikzpicture}", "\n".join(s) + "\n" + r"\end{tikzpicture}")


FIGURES["x5_corrige"] = fig_x5()

_lu = guirlande("x", [3])
_u6 = .025
FIGURES["x6_corrige"] = trace_fig(
    _lu.segments, (-220, 20, -40, 40), 20, _u6, pas_lab=100, fleche=(_lu.x, _lu.y, _lu.direction),
    extra=[r"\fill[otNavy] (%s,0) circle (1.8pt);" % f(x * _u6) for x in (-200, -120, -40)]
    + [r"\draw[cot,%s] (%s,%s) -- (%s,%s);" % (ORANGE, f(-160 * _u6), f(8 * _u6), f(-120 * _u6), f(8 * _u6)),
       r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {$40$};" % (ORANGE, f(-140 * _u6), f(10 * _u6)),
       r"\node[noteV,anchor=north] at (%s,%s) {départs : $(-200\ ;\ 0)$, $(-120\ ;\ 0)$, $(-40\ ;\ 0)$\\stylo relevé entre deux étoiles};"
       % (f(-100 * _u6), f(-40 * _u6 - .42))])

_lu = guirlande("x7", [2])
_u7 = .03
FIGURES["x7_corrige"] = trace_fig(
    _lu.segments, (-210, -30, -60, 40), 20, _u7, pas_lab=100,
    pts=[(-120, 0, C(-120, 0), "south")],
    extra=[r"\node[noteV,anchor=north] at (%s,%s) {largeur d’une étoile : c $= 80$,\\égale à l’écart entre deux départs};"
           % (f(-120 * _u7), f(-60 * _u7 - .42))])


def fig_x8():
    u = .72
    s = [r"\draw[otMuted,line width=.6pt] (%s,0) -- (%s,0);" % (f(.6 * u), f(8.4 * u))]
    for k in range(1, 9):
        g = k >= 5
        s.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT if g else NAVY, f(k * u)))
        s.append(r"\node[anchor=north,text=%s] at (%s,-.12) {$%d$};" % (VERT if g else NAVY, f(k * u), k))
    s += [r"\draw[otGreenDark,line width=.7pt] (%s,.25) -- (%s,.25);" % (f(4.8 * u), f(8.2 * u)),
          r"\node[anchor=south,text=otGreenDark,font=\small] at (%s,.28) {$5$ étoiles};" % f(6.5 * u),
          r"\draw[otNavy,line width=.7pt] (%s,.25) -- (%s,.25);" % (f(.8 * u), f(4.2 * u)),
          r"\node[anchor=south,text=otNavy,font=\small] at (%s,.28) {n étoiles};" % f(2.5 * u),
          r"\node[noteV,anchor=north] at (%s,-.7) {$4$ valeurs sur $8$ : $\dfrac{4}{8} = 0{,}5$};" % f(4.5 * u)]
    return tz(*s)


FIGURES["x8_corrige"] = fig_x8()
