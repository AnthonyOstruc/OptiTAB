# -*- coding: utf-8 -*-
r"""Figures du quiz « Équations et résolution de problèmes » (4e, notion 256).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = opérations et pièges,
vert foncé = éléments de réponse (corrigés seulement). Résolutions alignées sur le signe =, balances de Roberval,
tableaux de tests, schémas en barres, citernes. Figures d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig256_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, figure, balance, etapes, barres, vert = _cours.f, _cours.figure, _cours.balance, _cours.etapes, _cours.barres, _cours.vert
_resol, _resol_corps, _test, _table, _boite = _cours._resol, _cours._resol_corps, _cours._test, _cours._table, _cours._boite
VERT, ORANGE = _cours.VERT, _cours.ORANGE   # otGreenDark, otOrange!85!black

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.6, verts=(), oranges=()):
    """Tableau : première ligne en en-tête (fond bleu clair) ; cases « verts » en vert, « oranges » en orange."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = "cel"
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otGreenDark"
            elif (i, j) in oranges:
                st = "cel,text=otOrange!85!black"
            elif i == 0:
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(bas)))
    return "\n".join(s), xs[-1], bas


def chaine(vals, libs, dx=2.1, y=0.0, pref="c"):
    """Boîtes reliées par des flèches légendées ; la dernière boîte en vert."""
    s = []
    for i, v in enumerate(vals):
        der = i == len(vals) - 1
        s.append(_boite("%s%d" % (pref, i), i * dx, y, "$%s$" % v, VERT if der else "otNavy", "white" if der else "otSky"))
    for i in range(len(vals) - 1):
        s.append(r"\draw[fleche] (%s%d.east) -- node[above,pt,text=otMuted,inner sep=3pt] {%s} (%s%d.west);" % (pref, i, libs[i], pref, i + 1))
    return s


# ================================================================== épreuve : les deux citernes
DONNEES["contexte"] = {"A": (200, -7), "B": (20, 5)}
ECH = 2.4 / 200     # 200 L ↔ 2,4 cm


def citerne(x0, nom, vol, texte, tx):
    W, H = 1.6, 2.6
    h = vol * ECH
    s = [r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + W), f(h)),
         r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,0) -- (%s,0) -- (%s,%s);" % (f(x0), f(H), f(x0), f(x0 + W), f(x0 + W), f(H)),
         r"\node[text=otNavy,font=\bfseries] at (%s,%s) {%s};" % (f(x0 + W / 2), f(H + .35), nom),
         r"\node[text=otInk] at (%s,%s) {%s};" % (f(tx), f(h / 2 if h > .8 else h + .3), texte)]
    return "\n".join(s)


FIGURES["x_contexte"] = tz(
    citerne(0, "A", 200, "$200$ L", .8),
    r"\draw[otNavy,line width=1.2pt] (1.6,.25) -- (2.05,.25);",
    r"\draw[fleche] (2.05,.18) -- (2.05,-.42);",
    r"\node[anchor=north,text=otOrange!85!black] at (2.05,-.5) {$-7$ L par minute};",
    citerne(3.4, "B", 20, "$20$ L", 4.55),
    r"\draw[fleche] (3.85,3.45) -- (3.85,.55);",
    r"\node[anchor=west,text=otOrange!85!black] at (4.02,3.45) {$+5$ L par minute};",
)

DONNEES["x1"] = (10, 200 - 7 * 10, 20 + 5 * 10)
FIGURES["x1_corrige"] = tz(*_table([["$x$", "$200 - 7x$", "$20 + 5x$"], ["$10$", "$130$", "$70$"]], w0=.8, w=1.9,
                                   couleurs={(0, 0): "otNavy", (0, 1): "otNavy", (1, 0): ORANGE, (1, 1): ORANGE}),
                            r"\node[anchor=north,text=%s] at (2.3,-1.45) {$130 \neq 70$ : $10$ n'est pas solution};" % VERT)
FIGURES["x2_corrige"] = _resol([("200 - 7x", "20 + 5x"), ("200", "20 + 12x")], ["$+7x$"], dy=1.0,
                               fin=r"même opération sur les deux membres")
FIGURES["x3_corrige"] = _resol([("200 - 7x", "20 + 5x"), ("200", "20 + 12x"), ("180", "12x"), ("15", "x")],
                               ["$+7x$", "$-20$", "$: 12$"], fin=r"vérification : $200 - 105 = 95$ et $20 + 75 = 95$")
FIGURES["x4_corrige"] = _resol([("20 + 5x", "2(200 - 7x)"), ("20 + 5x", "400 - 14x"), ("20 + 19x", "400"), ("19x", "380"), ("x", "20")],
                               ["!développer", "$+14x$", "$-20$", "$: 19$"], fin=r"A : $60$ L ; B : $120$ L $= 2 \times 60$ L")
FIGURES["x5_corrige"] = _resol([("20 + 5x", "50 + 5x"), ("20", "50")], ["$-5x$"], dy=1.0, der=ORANGE,
                               fin=r"$20 = 50$ est fausse : aucune solution")


def barres_x6():
    u, H = 1.0, .58
    s = [r"\node[txt,anchor=east] at (-.25,%s) {A};" % f(H / 2),
         r"\draw[barre,fill=otSky] (0,0) rectangle (2.6,%s);" % f(H),
         r"\node[text=otInk] at (1.3,%s) {$200 - 7x$};" % f(H / 2),
         r"\node[txt,anchor=east] at (-.25,%s) {B};" % f(-1 + H / 2),
         r"\draw[barre,fill=otSky] (0,-1) rectangle (2.6,%s);" % f(-1 + H),
         r"\node[text=otInk] at (1.3,%s) {$200 - 7x$};" % f(-1 + H / 2),
         r"\draw[barre,fill=otOrange!18] (2.6,-1) rectangle (4.2,%s);" % f(-1 + H),
         r"\node[text=otInk] at (3.4,%s) {$120$};" % f(-1 + H / 2),
         r"\draw[accol] (4.2,-1.1) -- (0,-1.1);",
         r"\node[anchor=north,text=otNavy] at (2.1,-1.3) {volume de B : $20 + 5x$};",
         r"\node[anchor=north,text=%s] at (2.1,-1.95) {$20 + 5x = (200 - 7x) + 120$};" % VERT]
    return tz(*s)


FIGURES["x6_corrige"] = barres_x6()
FIGURES["x7_corrige"] = _resol([("20 + 5x", "(200 - 7x) + 120"), ("20 + 5x", "320 - 7x"), ("20 + 12x", "320"), ("12x", "300"), ("x", "25")],
                               ["!réduire", "$+7x$", "$-20$", "$: 12$"], fin=r"A : $25$ L ; B : $145$ L ; $145 - 25 = 120$")
DONNEES["x8"] = [(28, 200 - 7 * 28), (29, 200 - 7 * 29)]
FIGURES["x8_corrige"] = tz(
    *_resol_corps([("200 - 7x", "0"), ("200", "7x"), ("x", r"\dfrac{200}{7} \approx 28{,}6")], ["$+7x$", "$: 7$"], dy=1.0),
    notes(-2.6, -2.75, [(r"au bout de $28$ min : $200 - 196 = 4$ L restent", "noteN"),
                        (r"au bout de $29$ min : $200 - 203 < 0$, impossible", "noteO"),
                        (r"vide entre la $28^\text{e}$ et la $29^\text{e}$ minute", "noteV")]),
)

# ================================================================== quiz 1 : solution et règles de la balance
DONNEES["a1"] = [(4, 22, 6), (-2, -8, -12), (0, 2, -6), (-4, -18, -18)]
FIGURES["a1_corrige"] = _test("5x + 2", "3x - 6", [(str(x), str(g), str(d), g == d) for x, g, d in DONNEES["a1"]])
DONNEES["a2"] = [(6, 36, 36), (-2, 4, 4)]
FIGURES["a2_corrige"] = _test("x^2", "4x + 12", [(str(x), str(g), str(d), g == d) for x, g, d in DONNEES["a2"]])

DONNEES["a3"] = [("x - 9 = -4", "+9", 5), ("-6x = 42", ": (-6)", -7), (r"\dfrac{x}{4} = -3", r"\times 4", -12), ("x + 11 = 2", "-11", -9)]
_t, _w, _b = tableau([["équation", "opération", "solution"]] + [["$%s$" % e, "$%s$" % o, "$x = %d$" % v] for e, o, v in DONNEES["a3"]],
                     [2.3, 1.7, 1.7], h=.82, verts={(i, 2) for i in range(1, 5)}, oranges={(i, 1) for i in range(1, 5)})
FIGURES["a3_corrige"] = tz(_t, r"\node[anchor=north,text=otMuted,pt] at (%s,%s) {la même opération sur les deux membres};" % (f(_w / 2), f(_b - .2)))

DONNEES["a4"] = {"gauche": (4, 6), "droite": (1, 21)}
FIGURES["a4"] = figure(balance((4, "6"), (1, "21")))
FIGURES["a4_corrige"] = etapes(
    [((4, "6"), (1, "21"), "4x + 6", "x + 21"),
     ((3, "6"), (0, "21"), "3x + 6", "21"),
     ((3, None), (0, "15"), "3x", "15")],
    ["on enlève une boîte sur chaque plateau", "on enlève $6$ g sur chaque plateau"],
    conclusion=r"donc $x = 15 \div 3 = 5$ g")

FIGURES["a5_corrige"] = tz(
    *_resol_corps([("2x - 7", "9"), ("2x", "16"), ("x", "8")], ["$+7$", "$: 2$"], dy=.9),
    notes(-2.7, -2.4, [(r"$\times 2$ : $4x - 14 = 18$, même solution $8$", "noteV"),
                       (r"$+3x$ : $2x - 7 + 3x = 9 + 3x$, permis", "noteV"),
                       (r"$\times 0$ : $0 = 0$, interdit (nombre non nul)", "noteO")]),
)

# ================================================================== quiz 2 : résoudre
FIGURES["b1_corrige"] = _resol([("9x - 4", "5x + 16"), ("4x - 4", "16"), ("4x", "20"), ("x", "5")],
                               ["$-5x$", "$+4$", "$: 4$"], fin=r"vérification : $41 = 41$")
FIGURES["b2_corrige"] = _resol([("5(x - 4)", "5x - 20"), ("5x - 20", "5x - 20"), ("-20", "-20")], ["!développer", "$-5x$"],
                               fin=r"toujours vraie : tous les nombres")
FIGURES["b3_corrige"] = _resol([("3(2x - 1)", "4(x + 2) + 1"), ("6x - 3", "4x + 9"), ("2x - 3", "9"), ("2x", "12"), ("x", "6")],
                               ["!développer", "$-4x$", "$+3$", "$: 2$"], fin=r"vérification : $33 = 33$")
FIGURES["b4_corrige"] = _resol([("9 - 4x", "2x - 15"), ("9", "6x - 15"), ("24", "6x"), ("4", "x")],
                               ["$+4x$", "$+15$", "$: 6$"], fin=r"vérification : $-7 = -7$")
FIGURES["b5_corrige"] = _resol([(r"0{,}3x + 1{,}5", r"0{,}1x + 2{,}7"), ("3x + 15", "x + 27"), ("2x + 15", "27"), ("2x", "12"), ("x", "6")],
                               [r"$\times 10$", "$-x$", "$-15$", "$: 2$"], fin=r"vérification : $3{,}3 = 3{,}3$")

# ================================================================== quiz 3 : mettre un problème en équation
FIGURES["c1_corrige"] = tz(
    *chaine(["x", "3x", "3x + 8"], [r"$\times 3$", "$+8$"], dx=2.0),
    r"\node[anchor=west,text=%s] at ([xshift=6pt]c2.east) {$= 50$};" % VERT,
    notes(-.4, -.75, [(r"$3x = 42$, donc $x = 14$", "noteV")]),
)


def rectangle_c2():
    L, l = 3.6, 1.8
    s = [r"\draw[otNavy,line width=1pt,fill=otSky!60] (0,0) rectangle (%s,%s);" % (f(L), f(l)),
         r"\draw[otOrange!85!black,line width=2.2pt] (0,%s) -- (0,0) -- (%s,0);" % (f(l), f(L)),
         r"\node[anchor=north,text=otNavy] at (%s,-.12) {$2x$};" % f(L / 2),
         r"\node[anchor=south,text=otNavy] at (%s,%s) {$2x$};" % (f(L / 2), f(l + .1)),
         r"\node[anchor=east,text=otNavy] at (-.15,%s) {$x$};" % f(l / 2),
         r"\node[anchor=west,text=otNavy] at (%s,%s) {$x$};" % (f(L + .15), f(l / 2)),
         notes(-.6, -.7, [(r"en orange, $x + 2x$ : la moitié du tour", "noteO"),
                          (r"périmètre : $x + 2x + x + 2x = 6x = 72$", "noteV"),
                          (r"$x = 12$ : $12$ cm sur $24$ cm", "noteV")])]
    return tz(*s)


FIGURES["c2_corrige"] = rectangle_c2()
DONNEES["c3"] = {"total": 130, "morceaux": ["x", "x + 10", "2*(x + 10)"]}
FIGURES["c3_corrige"] = barres(
    [("premier", [(1, "$x$", "x")]),
     ("deuxième", [(1, "$x$", "x"), (.4, "$10$", "n")]),
     ("troisième", [(1, "$x$", "x"), (.4, "$10$", "n"), (1, "$x$", "x"), (.4, "$10$", "n")])],
    1.25, total=r"$130$", bas=[vert(r"$4x + 30 = 130$, donc $x = 25$"), vert(r"$25 + 35 + 70 = 130$")])

FIGURES["c4_corrige"] = tz(
    *chaine(["x", "4x", "4x + 9"], [r"$\times 4$", "$+9$"], dx=2.0, pref="p"),
    *chaine(["x", "x + 9", "4(x + 9)"], ["$+9$", r"$\times 4$"], dx=2.0, y=-1.25, pref="q"),
    notes(-.4, -2.0, [(r"on part de $x$ : $x - 13$ ; on part de $60$ : $60 - x$", "noteV"),
                      (r"pour $x = 20$ : $89$ ; $116$ ; $7$ ; $40$", "noteN")]),
)

DONNEES["c5"] = {"personnes": 30, "prix": (12, 7), "total": 300, "adultes": 18}
_t, _w, _b = tableau([["", "adultes", "enfants", "total"],
                      ["nombre", "$x$", "$30 - x$", "$30$"],
                      ["prix (€)", "$12x$", "$7(30 - x)$", "$300$"]],
                     [1.5, 1.4, 1.8, 1.0], h=.62)
FIGURES["c5_corrige"] = tz(_t, notes(0, _b - .2, [(r"$5x + 210 = 300$, donc $x = 18$", "noteV"),
                                                  (r"$18$ adultes et $12$ enfants", "noteV"),
                                                  (r"avec $302$ € : $x = 18{,}4$, pas un entier", "noteO")]))
