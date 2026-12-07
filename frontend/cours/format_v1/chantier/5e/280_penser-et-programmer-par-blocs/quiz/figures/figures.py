# -*- coding: utf-8 -*-
r"""Figures du quiz « Penser et programmer par blocs » (5e, notion 280).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Les scripts sont de vrais blocs Scratch 3, dessinés par le module du cours (../../figures/scratch.py) :
formes et couleurs officielles, textes mesurés. Chaque script est décrit UNE fois dans SCRIPTS ; verif_quiz.py
l'exécute (traduction Python du même objet) et les tracés des corrigés sont produits par cette exécution.
Énoncé : le script seul, ou la scène (aucun vert). Corrigé : tableau d'exécution, tracé du lutin ou script annoté,
résultat en vert. Contrôle « aucun texte sur un trait » des blocs : controle_scratch.py (fonds blancs, textes noirs).
Largeur : ≤ 730 px pour les schémas ; scripts ≤ 900 px.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "figures"))
from scratch import *  # noqa: E402,F401,F403
from scratch import _n, _tex  # noqa: E402,F401

PREAMBULE_EXTRA = PREAMBULE_SCRATCH
FIGURES = {}
TOLERE = {}
TEXTE_BLOC = "textes blancs écrits sur le fond coloré des blocs Scratch : aucun trait sous le texte " \
             "(contrôlé par controle_scratch.py sur une version à fonds blancs)"
VERT, NAVY, ORANGE = "otGreenDark", "otNavy", "otOrange!85!black"

# ======================================================================== SCRIPTS (relus par verif_quiz.py)
SCRIPTS = {}
SCRIPTS["a1"] = {"Lutin": [[ToucheHat("flèche haut"), Dire("Je monte !"), AjouterY(30)]]}
SCRIPTS["a2"] = {"Lutin": [[Drapeau(), Mettre("étoiles", 4), Ajouter("étoiles", 3), Mettre("étoiles", 2), Dire(V("étoiles"))]]}
SCRIPTS["a3"] = {"Lutin": [[Drapeau(), Demander("Ton nombre ?"), Mettre("n", Reponse()),
                            Mettre("r", Op(Op(V("n"), "-", 2), "*", 5)), Dire(V("r"))]]}
SCRIPTS["a4"] = {"Lutin": [[Drapeau(), AllerA(0, 0), Orienter(0), StyloBas(), Avancer(50), TournerD(90), Avancer(70),
                            TournerD(90), Avancer(50), TournerD(90), Avancer(30)]]}
A5_DEPART = (20, 10)
A5 = [(0, 30), (180, 30), (-90, 30), (None, 30)]   # (orientation imposée, pas) ; None : le lutin garde l'orientation 90
for _k, (_o, _d) in enumerate(A5):
    SCRIPTS["a5_%d" % _k] = {"Lutin": [[Drapeau(), AllerA(*A5_DEPART), Orienter(90)]
                                       + ([Orienter(_o)] if _o is not None else []) + [Avancer(_d)]]}
SCRIPTS["b1"] = {"Lutin": [[Drapeau(), StyloBas(), Repeter(5, [Avancer(40), TournerD(72)]), Dire("Fini !")]]}
SCRIPTS["b2"] = {"Lutin": [[Drapeau(), EffacerTout(), StyloBas(), Repeter(8, [Avancer(30), TournerG(45)])]]}
SCRIPTS["b3"] = {"Lutin": [[Drapeau(), Demander("Pièces ramassées ?"), Mettre("bonus", 0),
                            Si(Cmp(Reponse(), ">", 80), [Mettre("bonus", 20)]), Dire(Op(Reponse(), "+", V("bonus")))]]}
SCRIPTS["b4"] = {"Lutin": [[Drapeau(), AllerA(-30, 0)],
                           [ToucheHat("flèche droite"), AjouterX(20)],
                           [ToucheHat("flèche haut"), AjouterY(10)]]}
B4_TOUCHES = ["flèche droite", "flèche droite", "flèche haut", "flèche droite"]
SCRIPTS["b5"] = {"Lutin": [[Drapeau(), Mettre("vies", 3)],
                           [ToucheHat("espace"), Ajouter("vies", -1), Si(Cmp(V("vies"), "<", 1), [Dire("Perdu !")])]]}


def principal():
    """Script du drapeau de l'épreuve (nouveaux objets à chaque appel : surlignage possible)."""
    return [Drapeau(), Demander("Combien de côtés ?"), Mettre("n", Reponse()), Si(Cmp(V("n"), "<", 3), [Mettre("n", 3)]),
            Mettre("total", 0), AllerA(0, -80), Orienter(90), StyloBas(),
            Repeter(V("n"), [Avancer(50), TournerG(Op(360, "/", V("n"))), Ajouter("total", 50)]), Dire(V("total"))]


def effacer():
    return [ToucheHat("e"), EffacerTout()]


SCRIPTS["x"] = {"Lutin": [principal(), effacer()]}
# x8 : second clic sur le drapeau simulé par une touche « z » qui relance le même script principal
SCRIPTS["x8"] = {"Lutin": [principal(), [ToucheHat("z")] + principal()[1:], effacer()]}
DONNEES = {"x8": {"reponses": [5, 4]}, "x": {"depart": (0, -80), "cote": 50}}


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


def trace_fig(segs, fenetre, pas, u, depart=None, fleche=None, pts=(), autres=(), pas_lab=None, sans_repere=True, extra=()):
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
    """Textes verts à droite des blocs (rangs : {indice du bloc : texte})."""
    m = milieux(pile, 0.0, y0)
    return [r"\node[anchor=west,inner sep=0pt,text=otGreenDark,font=\otMedium\fontsize{9}{10}\selectfont] at (%s,%s) {%s};"
            % (_n(x), _n(m[i]), t) for i, t in rangs.items()]


def note_pt(x, y, texte, couleur=VERT, anchor="north west"):
    """Note sous un script (coordonnées en pt)."""
    return r"\node[anchor=%s,inner sep=0pt,text=%s,align=left] at (%s,%s) {%s};" % (anchor, couleur, _n(x), _n(y), texte)


def note(x, y, texte, couleur=VERT, anchor="west", align="left"):
    return r"\node[anchor=%s,inner sep=1pt,text=%s,align=%s] at (%s,%s) {%s};" % (anchor, couleur, align, f(x), f(y), texte)


def angle_lutin(px, py, a0, a1, lab, r=.55):
    """Angle de rotation du lutin en (px, py) (cm) : prolongement orange en pointillés, arc de a0 à a1 (degrés)."""
    c0, s0 = math.cos(math.radians(a0)), math.sin(math.radians(a0))
    am = math.radians((a0 + a1) / 2)
    return [r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.5pt] (%s,%s) -- (%s,%s);"
            % (ORANGE, f(px), f(py), f(px + .85 * c0), f(py + .85 * s0)),
            r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (%s,%s) arc (%s:%s:%s);"
            % (ORANGE, f(px + r * c0), f(py + r * s0), f(a0), f(a1), f(r)),
            r"\node[anchor=west,inner sep=1pt,text=%s] at (%s,%s) {%s};"
            % (ORANGE, f(px + (r + .15) * math.cos(am)), f(py + (r + .15) * math.sin(am)), lab)]


def numeros_cotes(segs, u, ecart=.27):
    """Numéros verts des côtés d'un polygone fermé, à l'extérieur, au milieu de chaque côté."""
    pts = [a for a, _ in segs]
    gx, gy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    out = []
    for k, (a, b) in enumerate(segs, 1):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = mx - gx, my - gy
        d = math.hypot(dx, dy)
        out.append(r"\node[text=otGreenDark,font=\otMedium\small,inner sep=0pt] at (%s,%s) {%d};"
                   % (f(mx * u + ecart * dx / d), f(my * u + ecart * dy / d), k))
    return out


# ======================================================================== quiz 1
scripts_fig("a1_enonce", piles("a1"))
_P1 = [ToucheHat("flèche haut"), Dire("Je monte !"), AjouterY(30)]
_P1[0].hl = True
scripts_fig("a1_corrige", [("", _P1)], corrige=True,
            notes=[note_pt(0, -hauteur_pile(_P1) - 12, r"le chapeau est l'événement : le script\\démarre à chaque appui sur la flèche\\"
                           r"haut ; le drapeau vert ne le lance pas")])

scripts_fig("a2_enonce", piles("a2"))
_f, _c = ligne_verte([3], [0, 1])
_s, _W, _H = table([["bloc exécuté", "étoiles"], ["mettre étoiles à $4$", "$4$"], ["ajouter $3$ à étoiles", "$4 + 3 = 7$"],
                    ["mettre étoiles à $2$", "$2$"]], [3.5, 1.9], fonds=_f, coul=_c)
FIGURES["a2_corrige"] = tz(*_s, sous(_W, _H, r"« mettre » remplace la valeur $7$ par $2$ :\\le lutin dit $2$"))

scripts_fig("a3_enonce", piles("a3"))
_f, _c = ligne_verte([3], [0, 1, 2])
_s, _W, _H = table([["étape", "calcul", "valeur"], ["mettre n à réponse", "—", "$9$"], ["bloc intérieur", "$9 - 2$", "$7$"],
                    ["bloc extérieur", r"$7 \times 5$", "$35$"]], [3.1, 1.6, 1.3], fonds=_f, coul=_c)
FIGURES["a3_corrige"] = tz(*_s, sous(_W, _H, r"le bloc intérieur d'abord : r $= (9 - 2) \times 5 = 35$"))

scripts_fig("a4_enonce", piles("a4"))


def fig_a4():
    lu = executer_cle("a4").lutins["lutin"]
    u = .04
    pts = lu.positions[2:]   # après « aller à » : (0 ; 0), puis après chaque « avancer »
    pts = [(0, 0)] + pts
    ancres = ["north east", "south east", "south west", "north west", "north"]
    ex = []
    for k, ((x, y), anc) in enumerate(zip(pts, ancres), 1):
        dx = .12 * (("west" in anc) - ("east" in anc))
        dy = .12 * (("south" in anc) - ("north" in anc))
        ex.append(r"\fill[otGreenDark] (%s,%s) circle (1.6pt);" % (f(x * u), f(y * u)))
        ex.append(r"\node[anchor=%s,inner sep=1pt,text=otGreenDark,font=\otMedium\small] at (%s,%s) {%d};"
                  % (anc, f(x * u + dx), f(y * u + dy), k))
    liste = r"\\".join("%d : %s" % (k, C(x, y)) for k, (x, y) in enumerate(pts, 1))
    ex.append(note(95 * u, 25 * u, liste))
    return trace_fig(lu.segments, (-10, 80, -10, 60), 10, u, fleche=(lu.x, lu.y, lu.direction), extra=ex)


FIGURES["a4_corrige"] = fig_a4()

FIGURES["a5_enonce"] = figure_trace([], (-20, 60, -30, 50), 10, .055, vert=False, fleche=(20, 10, 90), pas_lab=20)


def fig_a5():
    u = .05
    x0, y0 = A5_DEPART
    segs, pts = [], []
    ancres = ["south", "north", "east", "west"]
    for k, anc in enumerate(ancres):
        lu = executer_cle("a5_%d" % k).lutins["lutin"]
        segs.append(((x0, y0), (lu.x, lu.y)))
        pts.append((lu.x, lu.y, C(lu.x, lu.y), anc))
    ex = [note(x0 * u + .1, 25 * u, "$0$", NAVY), note(x0 * u + .1, -5 * u, "$180$", NAVY),
          note(5 * u, y0 * u + .06, "$-90$", NAVY, anchor="south", align="center"),
          note(35 * u, y0 * u + .06, "$90$", NAVY, anchor="south", align="center"),
          note(x0 * u + .1, y0 * u - .1, "départ", NAVY, anchor="north west")]
    return trace_fig(segs, (-15, 55, -25, 45), 10, u, depart=A5_DEPART, pts=pts, extra=ex)


FIGURES["a5_corrige"] = fig_a5()

# ======================================================================== quiz 2
scripts_fig("b1_enonce", piles("b1"))


def fig_b1():
    lu = executer_cle("b1").lutins["lutin"]
    u = .04
    xs = [p[0] for s in lu.segments for p in s]
    ex = numeros_cotes(lu.segments, u)
    ex.append(note(max(xs) * u + .55, -20 * u, r"$5$ tours : « avancer »\\exécuté $5$ fois ;\\« dire Fini ! » : une fois,\\après la boucle"))
    return trace_fig(lu.segments, (-20, 60, -60, 10), 10, u, depart=(0, 0), fleche=(lu.x, lu.y, lu.direction), extra=ex)


FIGURES["b1_corrige"] = fig_b1()

scripts_fig("b2_enonce", piles("b2"))


def fig_b2():
    lu = executer_cle("b2").lutins["lutin"]
    u = .041
    xs = [p[0] for s in lu.segments for p in s]
    ex = angle_lutin(30 * u, 0, 0, 45, r"$45^\circ$")
    ex.append(note(max(xs) * u + .9, 36 * u, r"$8$ côtés de $30$ pas\\$8 \times 45^\circ = 360^\circ$ :\\retour au départ"))
    return trace_fig(lu.segments, (-30, 60, -5, 80), 10, u, depart=(0, 0), fleche=(lu.x, lu.y, lu.direction), extra=ex)


FIGURES["b2_corrige"] = fig_b2()

scripts_fig("b3_enonce", piles("b3"))
_f, _c = ligne_verte([2], [0, 1, 2, 3])
_s, _W, _H = table([["réponse", "réponse $> 80$ ?", "bonus", "le lutin dit"], ["$79$", "faux", "$0$", "$79$"],
                    ["$80$", "faux", "$0$", "$80$"], ["$81$", "vrai", "$20$", "$101$"]], [1.4, 2.3, 1.2, 1.9], fonds=_f, coul=_c)
FIGURES["b3_corrige"] = tz(*_s, sous(_W, _H, r"$80 > 80$ est faux : bonus reste à $0$"))

scripts_fig("b4_enonce", piles("b4", {("Lutin", 0): "Script 1", ("Lutin", 1): "Script 2", ("Lutin", 2): "Script 3"}))
_l, _x, _y = [["touche", "$x$", "$y$"], ["drapeau", "$-30$", "$0$"]], -30, 0
for _t in B4_TOUCHES:
    _x, _y = (_x + 20, _y) if _t == "flèche droite" else (_x, _y + 10)
    _l.append([_t, "$%d$" % _x, "$%d$" % _y])
_f, _c = ligne_verte([len(_l) - 1], [0, 1, 2])
_s, _W, _H = table(_l, [2.8, 1.2, 1.2], h=.52, fonds=_f, coul=_c)
FIGURES["b4_corrige"] = tz(*_s, sous(_W, _H, r"le lutin finit en %s" % C(_x, _y)))
B4_FIN = (_x, _y)

scripts_fig("b5_enonce", piles("b5", {("Lutin", 0): "Script 1", ("Lutin", 1): "Script 2"}))
_f, _c = ligne_verte([4], [0, 1, 2, 3])
_s, _W, _H = table([["événement", "vies", "vies $< 1$ ?", "le lutin dit"], ["drapeau", "$3$", "—", "—"],
                    ["espace, appui $1$", "$2$", "faux", "—"], ["espace, appui $2$", "$1$", "faux", "—"],
                    ["espace, appui $3$", "$0$", "vrai", "Perdu !"]], [2.7, 1.0, 1.7, 1.6], h=.52, fonds=_f, coul=_c)
FIGURES["b5_corrige"] = tz(*_s, sous(_W, _H, r"$1 < 1$ est faux ; $0 < 1$ est vrai :\\« Perdu ! » au troisième appui seulement"))

# ======================================================================== épreuve : les polygones de Noa
scripts_fig("x_contexte", piles("x", {("Lutin", 0): "Script principal", ("Lutin", 1): "Script 2"}))

_p1 = principal()[:3]
_p1[1].hl = True
_xn = _p1[1].largeur() + 10
scripts_fig("x1_corrige", [("Script principal (début)", _p1)], corrige=True,
            notes=numeros(_p1, {1: "1"}, _xn, -15.0)
            + [note_pt(0, -15.0 - hauteur_pile(_p1) - 10, r"le chapeau démarre le script, puis les blocs\\sont exécutés de haut en bas : « demander »\\"
                       r"est le bloc 1 ; « effacer tout » est dans le script 2")])


def polygone(rep, cle="x"):
    return executer(SCRIPTS[cle], entrees=[rep]).lutins["lutin"]


_f, _c = ligne_verte([3], [0, 1, 2])
_s, _W, _H = table([["bloc exécuté", "n", "total"], ["mettre n à réponse", "$5$", "—"], [r"si n $< 3$ : $5 < 3$ est faux", "$5$", "—"],
                    ["mettre total à $0$", "$5$", "$0$"]], [4.3, 1.0, 1.1], fonds=_f, coul=_c)
FIGURES["x2_corrige"] = tz(*_s, sous(_W, _H, r"avant la boucle : n $= 5$ et total $= 0$"))

_tot = [50 * k for k in range(1, 6)]
_f, _c = ligne_verte([1], [5])
_s, _W, _H = table([["tour"] + ["$%d$" % k for k in range(1, 6)], ["total"] + ["$%d$" % t for t in _tot]],
                   [1.3] + [.98] * 5, fonds=_f, coul=_c)
FIGURES["x3_corrige"] = tz(*_s, sous(_W, _H, r"$5$ tours de $+\,50$ : $5 \times 50 = 250$\\le lutin dit $250$"))


def fig_x4():
    lu = polygone(5)
    u = .05
    seg = lu.segments[:1]
    (xa, ya), (xb, yb) = seg[0]
    ex = [note(-10 * u, ya * u + .55, r"orientation $90$ : vers la droite ;\\$x$ augmente de $50$, $y$ ne change pas",
               anchor="south west")]
    return trace_fig(seg, (-10, 60, -90, -70), 10, u, depart=(xa, ya), fleche=(xb, yb, 90),
                     pts=[(xb, yb, C(xb, yb), "north")], extra=ex
                     + [note(xa * u, ya * u - .14, C(xa, ya), NAVY, anchor="north", align="center")])


FIGURES["x4_corrige"] = fig_x4()


def fig_x5():
    lu = polygone(6)
    u = .028
    xs = [p[0] for s in lu.segments for p in s]
    ex = angle_lutin(50 * u, -80 * u, 0, 60, r"$60^\circ$")
    ex.append(note(max(xs) * u + .95, -40 * u, r"$360 / 6 = 60$ :\\le lutin tourne\\de $60^\circ$ à chaque\\sommet"))
    return trace_fig(lu.segments, (-30, 80, -85, 10), 10, u, depart=(0, -80), extra=ex)


FIGURES["x5_corrige"] = fig_x5()

_f, _c = {}, {}
for _cell in [(1, 0), (1, 1), (3, 2), (1, 3), (2, 3), (3, 3)]:
    _f[_cell], _c[_cell] = "otGreen!25", VERT
_s, _W, _H = table([["réponse", "angle", "le lutin dit", "arrivée"], ["$4$", r"$90^\circ$", "$200$", C(0, -80)],
                    ["$8$", r"$45^\circ$", "$400$", C(0, -80)], ["$10$", r"$36^\circ$", "$500$", C(0, -80)]],
                   [1.4, 1.3, 1.9, 2.0], fonds=_f, coul=_c)
FIGURES["x6_corrige"] = tz(*_s, sous(_W, _H, r"chaque polygone se referme au départ ;\\« ajouter $50$ à total » : n fois"))


def fig_x7():
    lu = polygone(2)
    u = .04
    xs = [p[0] for s in lu.segments for p in s]
    ex = numeros_cotes(lu.segments, u, .25)
    ex.append(note(max(xs) * u + .6, -55 * u, r"$2 < 3$ : n devient $3$ ;\\triangle de côté $50$ ;\\total $= 3 \times 50 = 150$"))
    return trace_fig(lu.segments, (-10, 60, -90, -30), 10, u, depart=(0, -80), extra=ex)


FIGURES["x7_corrige"] = fig_x7()


def fig_x8():
    lu = executer(SCRIPTS["x8"], entrees=DONNEES["x8"]["reponses"], touches=["z"]).lutins["lutin"]
    u = .03
    penta, carre = lu.segments[:5], lu.segments[5:]
    xs = [p[0] for s in lu.segments for p in s]
    x0 = max(xs) * u + .5
    ex = [note(x0, -14 * u, r"pentagone (réponse $5$) :\\il n'a pas été effacé", NAVY),
          note(x0, -66 * u, r"carré (réponse $4$) :\\tracé par-dessus ;\\la touche e n'a pas\\été pressée")]
    return trace_fig(carre, (-20, 70, -85, 0), 10, u, depart=(0, -80), autres=[(penta, "otNavy,line width=1.5pt")], extra=ex)


FIGURES["x8_corrige"] = fig_x8()
