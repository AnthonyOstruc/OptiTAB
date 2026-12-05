# -*- coding: utf-8 -*-
r"""Figures du quiz « Algorithmique et programmation » (4e, notion 290).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Les scripts sont de vrais blocs Scratch 3, dessinés par le module du cours (../../figures/scratch.py) :
formes et couleurs officielles, textes mesurés. Chaque script est décrit UNE fois dans SCRIPTS ; verif_quiz.py
l'exécute (traduction Python du même objet) et les tracés des corrigés sont produits par cette exécution.
Énoncé : le script seul (aucun vert). Corrigé : tableau d'exécution, tracé du lutin ou script annoté, résultat en vert.
Contrôle « aucun texte sur un trait » des blocs : controle_scratch.py (fonds blancs, textes noirs).
Largeur : ≤ 6,8 cm pour les schémas ; scripts ≤ 900 px.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figures"))
from scratch import *  # noqa: E402,F401,F403
from scratch import _n, _tex  # noqa: E402

PREAMBULE_EXTRA = PREAMBULE_SCRATCH + r"""
\tikzset{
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
SCRIPTS["a2"] = {"Lutin": [[Drapeau(), Mettre("a", 7), Mettre("b", Op(V("a"), "+", 4)), Mettre("a", 2), Dire(V("b"))]]}
SCRIPTS["a3"] = {"Lutin": [[Drapeau(), Demander("Un nombre ?"), Mettre("n", Reponse()), Mettre("r", Op(V("n"), "+", 7)),
                            Mettre("r", Op(V("r"), "*", 4)), Ajouter("r", -9), Dire(V("r"))]]}
SCRIPTS["a4"] = {"Lutin": [[Drapeau(), Demander("Nombre de départ ?"), Mettre("n", Reponse()), Mettre("r", Op(V("n"), "*", 6)),
                            Ajouter("r", -1), Dire(V("r"))]]}
SCRIPTS["a5"] = {"Lutin": [[Drapeau(), Demander("Ton nombre ?"), Mettre("n", Reponse()), Mettre("r", Op(V("n"), "+", 5)),
                            Mettre("r", Op(V("r"), "*", 3)), Mettre("r", Op(V("r"), "-", Op(3, "*", V("n")))), Dire(V("r"))]]}
SCRIPTS["b1"] = {"Lutin": [[Drapeau(), Demander("Ta vitesse en km/h ?"),
                            Si(Cmp(Reponse(), ">", 50), [Dire("Trop vite !")], sinon=[Dire("Vitesse correcte")])]]}
SCRIPTS["b2"] = {"Lutin": [[Drapeau(), Mettre("x", 2), Repeter(4, [Mettre("x", Op(V("x"), "*", 3))]), Dire(V("x"))]]}
SCRIPTS["b3"] = {"Lutin": [[Drapeau(), Demander("Ton âge ?"), Mettre("âge", Reponse()),
                            Si(Ou(Cmp(V("âge"), "<", 6), Cmp(V("âge"), ">", 70)), [Dire("Entrée gratuite")],
                               sinon=[Dire("Entrée payante")])]]}
SCRIPTS["b4"] = {"Lutin": [[Drapeau(), Mettre("s", 7), JusquA(Cmp(V("s"), ">", 60), [Ajouter("s", 12)]), Dire(V("s"))]]}
SCRIPTS["b5"] = {"Lutin": [[Drapeau(), Mettre("t", 50), JusquA(Cmp(V("t"), "=", 0), [Ajouter("t", -15)]), Dire(V("t"))]]}
SCRIPTS["c1"] = {"Lutin": [[Drapeau(), EffacerTout(), AllerA(-120, 50), StyloBas(), AjouterX(30), AjouterY(-20)]]}
SCRIPTS["c2"] = {"Lutin": [[Drapeau(), EffacerTout(), AllerA(0, 0), Orienter(90), StyloBas(),
                            Repeter(10, [Avancer(30), TournerD(36)])]]}
SCRIPTS["c3"] = {"Lutin": [[Definir("escalier", ["m"]), Repeter(3, [TournerG(90), Avancer(Param("m")), TournerD(90),
                                                                    Avancer(Param("m"))])],
                           [Drapeau(), EffacerTout(), AllerA(-50, -30), Orienter(90), StyloBas(), Appel("escalier", [20])]]}
SCRIPTS["c4"] = {"Lutin": [[ToucheHat("flèche haut"), AjouterY(15)],
                           [ToucheHat("flèche bas"), AjouterY(-15)],
                           [ToucheHat("espace"), AllerA(0, 0)]]}
SCRIPTS["c5"] = {"Abeille": [[Drapeau(), Mettre("miel", 10), Envoyer("récolte", attendre=True),
                              Mettre("miel", Op(V("miel"), "*", 2)), Dire(V("miel"))]],
                 "Fleur": [[Recoit("récolte"), Repeter(3, [Ajouter("miel", 5)])]]}


def def_creneau():
    c = Param("c")
    return [Definir("créneau", ["c"]), StyloBas(), TournerG(90), Avancer(c), TournerD(90), Avancer(c),
            TournerD(90), Avancer(c), TournerG(90), Avancer(c)]


def principal(c=30):
    return [Drapeau(), EffacerTout(), Demander("Combien de créneaux ?"), Mettre("n", Reponse()),
            Si(Cmp(V("n"), ">", 6), [Mettre("n", 6)]), AllerA(-180, -40), Orienter(90),
            Repeter(V("n"), [Appel("créneau", [c])])]


SCRIPTS["x"] = {"Lutin": [principal(), def_creneau()]}
SCRIPTS["x7"] = {"Lutin": [principal(35), def_creneau()]}
SCRIPTS["x8"] = {"Lutin": [principal(), def_creneau(), [ToucheHat("espace"), Appel("créneau", [30])]]}
DONNEES = {"rempart": {"c": 30, "depart": (-180, -40), "max": 6, "bord": 240}, "x7_c": 35, "x8": {"reponse": 2, "espace": 3}}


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


def sous(W, H, texte, couleur=VERT, dy=.14):
    return r"\node[text=%s,align=center,inner sep=1pt,anchor=north] at (%s,%s) {%s};" % (couleur, f(W / 2), f(-H - dy), texte)


def ligne_verte(lignes, colonnes):
    """fonds et couleurs verts pour les cases (i, j) données."""
    cases = [(i, j) for i in lignes for j in colonnes]
    return {c: "otGreen!25" for c in cases}, {c: VERT for c in cases}


def C(x, y):
    return r"$(%s\ ;\ %s)$" % (f(x), ("{%s}" % f(y)) if y < 0 else f(y))


def executer_cle(cle, **kw):
    return executer(SCRIPTS[cle], **kw)


def trace_fig(segs, fenetre, pas, u, depart=None, fleche=None, pts=(), autres=(), pas_lab=None, sans_repere=False, extra=()):
    """Tracé du lutin (vert) ; étiquettes des points en police du texte, vertes, écartées du point."""
    code = figure_trace(segs, fenetre, pas, u, vert=True, depart=depart, fleche=fleche, autres=autres,
                        pas_lab=pas_lab, sans_repere=sans_repere, legende_axes=not sans_repere)
    lab = []
    for (x, y, t, anc) in pts:
        dx = .14 * (("west" in anc) - ("east" in anc))
        dy = .14 * (("south" in anc) - ("north" in anc))
        lab.append(r"\fill[otGreenDark] (%s,%s) circle (1.6pt);" % (f(x * u), f(y * u)))
        lab.append(r"\node[anchor=%s,inner sep=1.5pt,text=otGreenDark,font=\small] at (%s,%s) {%s};"
                   % (anc, f(x * u + dx), f(y * u + dy), t))
    return code.replace(r"\end{tikzpicture}", "\n".join(lab + list(extra)) + "\n" + r"\end{tikzpicture}")


def milieux(pile, x0=0.0, y0=0.0):
    """Ordonnée (pt) du milieu de chaque bloc d'une pile dessinée en (x0, y0) par dessin_pile."""
    y, out = y0, []
    for b in pile:
        h = b.hauteur()
        if b.genre == "chapeau":
            out.append(y - CAP - (h - CAP) / 2)
        else:
            out.append(y - (h / 2 if b.genre != "C" else b.ligne()[2] / 2))
        y -= h
    return out


def numeros(pile, rangs, x, y0=0.0):
    """Numéros verts à droite des blocs (rangs : {indice du bloc : texte})."""
    m = milieux(pile, 0.0, y0)
    return [r"\node[anchor=west,inner sep=0pt,text=otGreenDark,font=\otMedium\fontsize{9}{10}\selectfont] at (%s,%s) {%s};"
            % (_n(x), _n(m[i]), t) for i, t in rangs.items()]


# ======================================================================== quiz 1
FAM = [("Événements", Drapeau()), ("Contrôle", Repeter(8, [])), ("Variables", Ajouter("score", 1)), ("Stylo", StyloBas())]


def fig_familles(corrige):
    s = []
    y = 0.0
    xb = 66.0 if corrige else 0.0
    for nom, b in FAM:
        h = b.hauteur()
        haut = y
        if b.genre == "chapeau":
            s += dessin_pile([b], xb, y)
            ym = y - CAP - (h - CAP) / 2
        else:
            s += b.dessin(xb, y)
            ym = y - (h / 2 if b.genre != "C" else b.ligne()[2] / 2)
        if corrige:
            s.append(r"\node[anchor=base west,inner sep=0pt,text=otGreenDark,font=\otMedium\fontsize{9}{10}\selectfont] at (0,%s) {%s};"
                     % (_n(ym - 3.2), _tex(nom)))
        y = haut - h - 10
    return "\n".join([r"\begin{tikzpicture}[x=1pt,y=1pt,line cap=round]"] + s + [r"\end{tikzpicture}"])


FIGURES["a1_enonce"] = fig_familles(False)
FIGURES["a1_corrige"] = fig_familles(True)
TOLERE["a1_enonce"] = TOLERE["a1_corrige"] = TEXTE_BLOC

scripts_fig("a2_enonce", piles("a2"))
_f, _c = ligne_verte([3], [2])
_s, _W, _H = table([["bloc exécuté", "a", "b"], ["mettre a à $7$", "$7$", "—"], ["mettre b à a $+\\ 4$", "$7$", "$11$"],
                    ["mettre a à $2$", "$2$", "$11$"]], [3.5, 1.1, 1.1], fonds=_f, coul=_c)
FIGURES["a2_corrige"] = tz(*_s, sous(_W, _H, r"le lutin dit $11$ :\\b a été calculé avec a $= 7$"))

scripts_fig("a3_enonce", piles("a3"))
_f, _c = ligne_verte([4], [2])
_s, _W, _H = table([["bloc exécuté", "n", "r"], ["mettre n à réponse", "$-5$", "—"], ["mettre r à n $+\\ 7$", "$-5$", "$2$"],
                    [r"mettre r à r $\ast$ $4$", "$-5$", "$8$"], ["ajouter $-9$ à r", "$-5$", "$-1$"]],
                   [3.6, 1.15, 1.15], fonds=_f, coul=_c)
FIGURES["a3_corrige"] = tz(*_s, sous(_W, _H, r"le lutin dit $-1$"))

_P4 = SCRIPTS["a4"]["Lutin"][0]
_x4 = largeur_pile(_P4) + 10
_bas4 = -15.0 - hauteur_pile(_P4) - 10
scripts_fig("a4_corrige", [("Script rangé", _P4)], corrige=True,
            notes=numeros(_P4, {k: str(k + 1) for k in range(6)}, _x4, -15.0)
            + [r"\node[anchor=north west,inner sep=0pt,text=otGreenDark,align=left] at (0,%s) "
               r"{1 : événement ; 2 et 3 : entrée ;\\4 et 5 : calcul ; 6 : sortie};" % _n(_bas4)])

scripts_fig("a5_enonce", piles("a5"))
_f, _c = ligne_verte([3], [1, 2, 3])
_s, _W, _H = table([["calcul", "avec $2$", "avec $-4$", "avec n"], ["n $+\\ 5$", "$7$", "$1$", "$n + 5$"],
                    [r"puis $\times\ 3$", "$21$", "$3$", "$3n + 15$"], [r"puis $-3 \times n$", "$15$", "$15$", "$15$"]],
                   [1.9, 1.2, 1.3, 1.75], fonds=_f, coul=_c)
FIGURES["a5_corrige"] = tz(*_s, sous(_W, _H, r"$3(n + 5) - 3n = 3n + 15 - 3n = 15$ :\\le lutin dit toujours $15$"))

# ======================================================================== quiz 2
scripts_fig("b1_enonce", piles("b1"))
_f, _c = ligne_verte([2], [0, 1, 2])
_s, _W, _H = table([["réponse", "réponse $> 50$ ?", "le lutin dit"], ["$49$", "faux", "Vitesse correcte"],
                    ["$50$", "faux", "Vitesse correcte"], ["$51$", "vrai", "Trop vite !"]], [1.4, 2.3, 2.7], fonds=_f, coul=_c)
FIGURES["b1_corrige"] = tz(*_s, sous(_W, _H, r"$50 > 50$ est faux : branche « sinon »"))

scripts_fig("b2_enonce", piles("b2"))
_f, _c = ligne_verte([1], [5])
_s, _W, _H = table([["tour", "départ", "$1$", "$2$", "$3$", "$4$"], ["x", "$2$", "$6$", "$18$", "$54$", "$162$"]],
                   [1.0, 1.15, .9, .9, .9, .95], fonds=_f, coul=_c)
FIGURES["b2_corrige"] = tz(*_s, sous(_W, _H, r"x est multiplié par $3$ à chaque tour : $2 \times 3^4 = 162$"))

scripts_fig("b3_enonce", piles("b3"))
_f, _c = ligne_verte([2], [0, 1, 2, 3, 4])
_s, _W, _H = table([["âge", "âge $< 6$", "âge $> 70$", "ou", "le lutin dit"], ["$5$", "vrai", "faux", "vrai", "gratuite"],
                    ["$70$", "faux", "faux", "faux", "payante"], ["$71$", "faux", "vrai", "vrai", "gratuite"]],
                   [.9, 1.3, 1.4, .9, 1.9], fonds=_f, coul=_c)
FIGURES["b3_corrige"] = tz(*_s, sous(_W, _H, r"avec $70$, les deux conditions sont fausses :\\« Entrée payante »"))

scripts_fig("b4_enonce", piles("b4"))
_vals = [7, 19, 31, 43, 55, 67]
_f, _c = ligne_verte([0, 1], [6])
_s, _W, _H = table([["s au test"] + ["$%d$" % v for v in _vals], ["s $> 60$ ?"] + ["non"] * 5 + ["oui"]],
                   [1.6] + [.78] * 6, fonds=_f, coul=_c)
FIGURES["b4_corrige"] = tz(*_s, sous(_W, _H, r"$5$ tours, puis arrêt : le lutin dit $67$"))

scripts_fig("b5_enonce", piles("b5"))
_vals = [50, 35, 20, 5, -10, -25]
_s, _W, _H = table([["t au test"] + ["$%d$" % v for v in _vals] + [r"\dots"], ["t $= 0$ ?"] + ["non"] * 6 + [r"\dots"]],
                   [1.5] + [.7] * 6 + [.5], fonds={(0, 4): "otOrange!20", (0, 5): "otOrange!20"})
FIGURES["b5_corrige"] = tz(*_s, sous(_W, _H, r"t passe de $5$ à $-10$ sans jamais valoir $0$ :\\la boucle ne s'arrête jamais"))

# ======================================================================== quiz 3
scripts_fig("c1_enonce", piles("c1"))
_lu = executer_cle("c1").lutins["lutin"]
_u1 = .042
FIGURES["c1_corrige"] = trace_fig(
    _lu.segments, (-140, -70, 20, 60), 10, _u1, sans_repere=True, fleche=(_lu.x, _lu.y, _lu.direction),
    pts=[(-120, 50, C(-120, 50), "south"), (-90, 50, C(-90, 50), "south west"), (-90, 30, C(-90, 30), "north")],
    extra=[r"\node[text=otGreenDark,align=center,anchor=north] at (%s,%s) {x : $-120 + 30 = -90$\\y : $50 + (-20) = 30$};"
           % (f(-105 * _u1), f(30 * _u1 - .65))])

scripts_fig("c2_enonce", piles("c2"))


def fig_c2():
    lu = executer_cle("c2").lutins["lutin"]
    u = .034
    P1 = (30 * u, 0)
    a = math.radians(-18)
    s = [r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.5pt] (%s,0) -- (%s,0);" % (ORANGE, f(P1[0]), f(P1[0] + .8)),
         r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (%s,0) arc (0:-36:.55);" % (ORANGE, f(P1[0] + .55)),
         r"\node[anchor=west,text=%s] at (%s,%s) {$36^\circ$};" % (ORANGE, f(P1[0] + .62 * math.cos(a)), f(.62 * math.sin(a))),
         r"\node[text=otGreenDark,align=left,anchor=west] at (%s,%s) {$10$ côtés de $30$ pas\\$10 \times 36^\circ = 360^\circ$ :\\retour au départ};"
         % (f(85 * u), f(-45 * u))]
    code = figure_trace(lu.segments, (-20, 80, -100, 5), 10, u, vert=True, sans_repere=True, depart=(0, 0),
                        fleche=(lu.x, lu.y, lu.direction))
    return code.replace(r"\end{tikzpicture}", "\n".join(s) + "\n" + r"\end{tikzpicture}")


FIGURES["c2_corrige"] = fig_c2()

_TP = {("Lutin", 0): "Bloc personnalisé", ("Lutin", 1): "Script principal"}
scripts_fig("c3_enonce", piles("c3", _TP))


def fig_c3():
    lu = executer_cle("c3").lutins["lutin"]
    u = .045
    ex = [r"\node[anchor=east,text=%s,font=\small] at (%s,%s) {$20$};" % (ORANGE, f(-50 * u - .08), f(-20 * u)),
          r"\node[anchor=north,text=%s,font=\small] at (%s,%s) {$20$};" % (ORANGE, f(-40 * u), f(-10 * u - .06)),
          r"\node[text=otGreenDark,anchor=north] at (%s,%s) {$y = -30 + 3 \times 20 = 30$};" % (f(-20 * u), f(-40 * u - .55))]
    return trace_fig(lu.segments, (-70, 30, -40, 50), 10, u, sans_repere=True, fleche=(lu.x, lu.y, lu.direction),
                     pts=[(-50, -30, C(-50, -30), "north"), (10, 30, C(10, 30), "south")], extra=ex)


FIGURES["c3_corrige"] = fig_c3()

scripts_fig("c4_enonce", piles("c4", {("Lutin", 0): "Script 1", ("Lutin", 1): "Script 2", ("Lutin", 2): "Script 3"}))
_TOUCHES = ["flèche haut", "flèche haut", "flèche haut", "espace", "flèche bas", "flèche haut", "flèche bas"]
_l, _y = [["touche", "y après"], ["départ", "$0$"]], 0
for _t in _TOUCHES:
    _y = 0 if _t == "espace" else _y + (15 if _t == "flèche haut" else -15)
    _l.append([_t, "$%d$" % _y])
_f, _c = ligne_verte([len(_l) - 1], [0, 1])
_f[(5, 0)] = _f[(5, 1)] = "otOrange!20"
_s, _W, _H = table(_l, [2.6, 1.5], h=.5, fonds=_f, coul=_c)
FIGURES["c4_corrige"] = tz(*_s, sous(_W, _H, r"espace : retour en $(0\ ;\ 0)$\\à la fin : $(0\ ;\ {-15})$"))

scripts_fig("c5_enonce", piles("c5", {("Abeille", 0): "Lutin Abeille", ("Fleur", 0): "Lutin Fleur"}))
_f, _c = ligne_verte([5], [0, 1])
_s, _W, _H = table([["étape", "miel"], ["Abeille : mettre miel à $10$", "$10$"], ["Fleur : tour $1$", "$15$"],
                    ["Fleur : tour $2$", "$20$"], ["Fleur : tour $3$", "$25$"], [r"Abeille : miel $\ast$ $2$", "$50$"]],
                   [4.4, 1.3], h=.52, fonds=_f, coul=_c)
FIGURES["c5_corrige"] = tz(*_s, sous(_W, _H, r"« et attendre » : l'Abeille attend la fin\\du script de la Fleur, puis double miel"))

# ======================================================================== épreuve : le rempart du château
_TX = {("Lutin", 0): "Script principal", ("Lutin", 1): "Bloc personnalisé"}
scripts_fig("x_rempart", piles("x", _TX))

_p1 = principal()[:4]
_p1[1].hl = True
_xn = _p1[1].largeur() + 10   # à droite du bloc « effacer tout », étroit : la figure garde la largeur du script
scripts_fig("x1_corrige", [("Script principal (début)", _p1)], corrige=True,
            notes=numeros(_p1, {1: r"$\leftarrow$ exécuté en premier"}, _xn, -15.0)
            + [r"\node[anchor=north west,inner sep=0pt,text=otGreenDark,align=left] at (0,%s) "
               r"{le chapeau démarre le script ;\\puis les blocs, de haut en bas};" % _n(-15.0 - hauteur_pile(_p1) - 10)])


def rempart(cle, entrees, touches=()):
    return executer(SCRIPTS[cle], entrees=entrees, touches=touches).lutins["lutin"]


_f, _c = ligne_verte([3], [1])
_s, _W, _H = table([["bloc exécuté", "n"], ["mettre n à réponse", "$3$"], ["si n $> 6$ : $3 > 6$ est faux", "$3$"],
                    ["répéter n fois : tours $1$ à $3$", "$3$"]], [4.6, 1.0], fonds=_f, coul=_c)
FIGURES["x2_corrige"] = tz(*_s, sous(_W, _H, r"aucun bloc ne modifie n pendant la boucle"))

_f, _c = ligne_verte([1], [0, 1, 2])
_s, _W, _H = table([["réponse", "n $> 6$ ?", "créneaux"], ["$7$", "vrai", "$6$"], ["$6$", "faux", "$6$"], ["$4$", "faux", "$4$"],
                    ["$1$", "faux", "$1$"]], [1.6, 1.8, 1.8], fonds=_f, coul=_c)
FIGURES["x3_corrige"] = tz(*_s, sous(_W, _H, r"seule la réponse $7$ fait exécuter « mettre n à 6 »"))


def fig_x4():
    lu = rempart("x", [4])
    u = .025
    X, Y = -180, -40

    def P(x, y):
        return "(%s,%s)" % (f(x * u), f(y * u))
    ex = [r"\node[anchor=east,text=%s,font=\small] at (%s,%s) {$30$};" % (ORANGE, f(X * u - .06), f((Y + 15) * u)),
          r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {$30$};" % (ORANGE, f((X + 15) * u), f((Y + 30) * u + .05)),
          r"\node[anchor=north,text=%s,font=\small] at (%s,%s) {$30$};" % (ORANGE, f((X + 45) * u), f(Y * u - .05)),
          r"\node[text=otGreenDark,align=center,anchor=north] at (%s,%s) {un créneau : $4 \times 30 = 120$ pas\\$4$ créneaux : $4 \times 120 = 480$ pas};"
          % (f(-60 * u), f(Y * u - .55))]
    return trace_fig(lu.segments, (-190, 70, -50, 0), 10, u, sans_repere=True, depart=(X, Y), fleche=(lu.x, lu.y, lu.direction),
                     extra=ex)


FIGURES["x4_corrige"] = fig_x4()


def fig_x5():
    lu = rempart("x", [1])
    u = .05
    pts = [(-180, -40, "north east"), (-180, -10, "south east"), (-150, -10, "south west"), (-150, -40, "north"), (-120, -40, "north west")]
    ex = []
    for k, (x, y, anc) in enumerate(pts, 1):
        dx = .12 * (("west" in anc) - ("east" in anc))
        dy = .12 * (("south" in anc) - ("north" in anc))
        ex.append(r"\fill[otGreenDark] (%s,%s) circle (1.6pt);" % (f(x * u), f(y * u)))
        ex.append(r"\node[anchor=%s,inner sep=1pt,text=otGreenDark,font=\otMedium\small] at (%s,%s) {%d};" % (anc, f(x * u + dx), f(y * u + dy), k))
    liste = r"\\".join("%d : %s" % (k, C(x, y)) for k, (x, y, _) in enumerate(pts, 1))
    ex.append(r"\node[text=otGreenDark,align=left,anchor=west] at (%s,%s) {%s};" % (f(-100 * u), f(-25 * u), liste))
    return trace_fig(lu.segments, (-190, -110, -50, 0), 10, u, sans_repere=True, fleche=(lu.x, lu.y, lu.direction), extra=ex)


FIGURES["x5_corrige"] = fig_x5()


def fig_x6():
    lu = rempart("x", [3])
    u = .03
    return trace_fig(
        lu.segments, (-190, 10, -50, 0), 10, u, sans_repere=True, depart=(-180, -40), fleche=(lu.x, lu.y, lu.direction),
        pts=[(-180, -40, C(-180, -40), "north"), (-90, -10, C(-90, -10), "south"), (0, -40, C(0, -40), "north")],
        extra=[r"\node[text=otGreenDark,align=center,anchor=north] at (%s,%s) {chaque créneau : $60$ pas vers la droite,\\le lutin finit tourné vers la droite};"
               % (f(-90 * u), f(-40 * u - .75))])


FIGURES["x6_corrige"] = fig_x6()


def fig_x7():
    lu = rempart("x7", [6])
    u = .0122
    yb = -40 * u - .45
    ex = [r"\draw[%s,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (ORANGE, f(240 * u), f(-60 * u), f(240 * u), f(20 * u)),
          r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {bord : $x = 240$};" % (ORANGE, f(240 * u), f(20 * u + .02)),
          r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {départ : $x = -180$};" % (NAVY, f(-180 * u + .2), f(20 * u + .02)),
          r"\draw[cot,otGreenDark] (%s,%s) -- (%s,%s);" % (f(-180 * u), f(yb), f(240 * u), f(yb)),
          r"\node[text=otGreenDark,align=center,anchor=north] at (%s,%s) {$240 - (-180) = 420$ pas $= 6 \times 2$c\\$12$c $= 420$, donc c $= 35$};"
          % (f(30 * u), f(yb - .1))]
    return trace_fig(lu.segments, (-190, 250, -50, 0), 10, u, sans_repere=True, depart=(-180, -40), extra=ex)


FIGURES["x7_corrige"] = fig_x7()


def fig_x8():
    lu = rempart("x8", [2], touches=["espace"] * 3)
    u = .019
    seg = lu.segments
    ex = [r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {drapeau : $2$ créneaux};" % (NAVY, f(-132 * u), f(-10 * u + .08)),
          r"\node[anchor=south,text=otGreenDark,font=\small] at (%s,%s) {espace : $3$ créneaux};" % (f(40 * u), f(-10 * u + .08)),
          r"\node[text=otGreenDark,align=center,anchor=north] at (%s,%s) {$-180 + 5 \times 60 = 120$};" % (f(-30 * u), f(-40 * u - .55))]
    return trace_fig(seg[8:], (-190, 130, -50, 0), 10, u, sans_repere=True, depart=(-180, -40), fleche=(lu.x, lu.y, lu.direction),
                     autres=[(seg[:8], "otNavy,line width=1.5pt")], pts=[(120, -40, C(120, -40), "north")], extra=ex)


FIGURES["x8_corrige"] = fig_x8()
