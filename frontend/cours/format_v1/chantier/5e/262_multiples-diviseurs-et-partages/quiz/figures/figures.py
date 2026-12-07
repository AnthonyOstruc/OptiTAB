# -*- coding: utf-8 -*-
r"""Figures du quiz « Multiples, diviseurs et partages » (5e, notion 262).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py et figures_transition.py : division(), rectangles(), carte(),
tableau(), diviseurs_communs(), T()) : divisions posées calculées par le programme, rectangles de diviseurs,
cartes des diviseurs, tests de primalité, frise des rendez-vous. Réponses en vert foncé ; erreurs en orange ;
contexte sans vert et sans réponse ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Les valeurs affichées sont relues par verif_quiz.py (VALEURS).
"""
import importlib.util
from pathlib import Path

from sympy import divisors

_spec = importlib.util.spec_from_file_location("fig262_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

FIGURES = {}
VALEURS = {}
VD = "otGreenDark"
OR = "otOrange!85!black"
f, tikz, T, carte, division, rectangles = _c.f, _c.tikz, _c.T, _c.carte, _c.division, _c.rectangles
FT = _c.FT


def ajoute(code, *lignes):
    """Ajoute des éléments TikZ à la fin d'une figure déjà construite."""
    return code.replace("\n\\end{tikzpicture}", "\n" + "\n".join(lignes) + "\n\\end{tikzpicture}")


def bas_division(a, b):
    """Ordonnée sous l'égalité écrite par division(…, 'corrige')."""
    q, r, etapes = _c.etapes_division(a, b)
    return -2 * len(etapes) * 0.56 - 1.35


def x_division(a):
    return (len(str(a)) - 0.35) * 0.33 + 0.12


# ====================================================================== quiz 1
def a1():
    L = []
    w, h, pas, e = 0.56, 1.25, 0.76, 0.24
    for s in range(7):
        x0 = s * pas
        L.append(r"\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + w), f(h)))
        for i in range(8):
            r, k = divmod(i, 2)
            L.append(r"\fill[otNavy] (%s,%s) circle (3.2pt);" % (f(x0 + 0.16 + k * e), f(0.2 + r * e * 1.15)))
    xr = 7 * pas + 0.15
    for i in range(3):
        L.append(r"\fill[otOrange] (%s,%s) circle (3.2pt);" % (f(xr + 0.12), f(0.2 + i * 0.28)))
    L.append(r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=5pt,raise=3pt,mirror}] (0,0) -- (%s,0);" % (VD, f(6 * pas + w)))
    L.append(T((6 * pas + w) / 2, -0.38, r"$7$ pots de $8$ : $56$ crayons", "north", VD))
    L.append(T(xr + 0.12, -0.38, r"reste\\$3$", "north", OR))
    L.append(T(0, h + 0.2, r"$59 = 8 \times 7 + 3$ \quad avec \quad $3 < 8$", "south west", VD))
    VALEURS["a1"] = (7 * 8 + 3, 7, 3)
    return tikz(L)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = ajoute(division(78, 6, "corrige"),
                               T(x_division(78) / 2 + 0.6, bas_division(78, 6), r"reste nul : $6$ divise $78$", "north", VD))
FIGURES["a3_corrige"] = ajoute(division(317, 8, "corrige"),
                               T(x_division(317) / 2 + 0.6, bas_division(317, 8), r"quotient $39$, reste $5$", "north", VD))
FIGURES["a4_corrige"] = rectangles(40, [(40, 1, "otGreen!14"), (20, 2, "otGreen!14"), (10, 4, "otGreen!14"), (8, 5, "otGreen!14")],
                                   u=0.15, corrige=True)
VALEURS["a4"] = sorted({d for p in ((40, 1), (20, 2), (10, 4), (8, 5)) for d in p})


def a5():
    u, lg, ht = 0.17, 12, 9
    W, H = lg * u, ht * u
    L = [r"\fill[otGreen!14] (0,0) rectangle (%s,%s);" % (f(W), f(H))]
    for i in range(1, lg):
        L.append(r"\draw[otGreenDark!35,line width=.3pt] (%s,0) -- (%s,%s);" % (f(i * u), f(i * u), f(H)))
    for j in range(1, ht):
        L.append(r"\draw[otGreenDark!35,line width=.3pt] (0,%s) -- (%s,%s);" % (f(j * u), f(W), f(j * u)))
    L.append(r"\draw[%s,line width=.8pt] (0,0) rectangle (%s,%s);" % (VD, f(W), f(H)))
    L.append(r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=5pt}] (0,%s) -- (%s,%s);" % (f(H + .1), f(W), f(H + .1)))
    L.append(T(W / 2, H + .42, "$12$", "south", "otInk"))
    L.append(r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=5pt}] (-.1,0) -- (-.1,%s);" % f(H))
    L.append(T(-.42, H / 2, "$9$", "east", "otInk"))
    x = W + 0.35
    L.append(T(x, H - 0.1, r"$108 = 12 \times 9$", "north west", VD))
    L.append(T(x, H - 0.65, r"multiple de $12$ et de $9$", "north west", VD))
    L.append(T(x, H - 1.2, r"$12$ et $9$ divisent $108$", "north west", VD))
    L.append(T(0, -0.3, r"$216 = 108 \times 2$ : $108$ divise $216$", "north west", VD))
    L.append(T(0, -0.85, r"$108 = 5 \times 21 + 3$ : $5$ ne divise pas $108$", "north west", OR))
    VALEURS["a5"] = (lg * ht, 108 * 2, divmod(108, 5))
    return tikz(L)


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2
def b1():
    L, W, H = _c.tableau(["par", "critère", "exemple"],
                         [["$4$", r"deux derniers\\chiffres", r"$2\,316$ : $16 = 4 \times 4$"],
                          ["$9$", r"somme\\des chiffres", r"$4\,743$ : $4 + 7 + 4 + 3 = 18$"],
                          ["$5$", r"unités\\$0$ ou $5$", r"$1\,265$"],
                          ["$10$", r"unités $0$", r"$3\,870$"]],
                         [0.9, 2.3, 3.4], h=0.92, couleurs={(i, 1): "ok" for i in range(4)})
    VALEURS["b1"] = (2316 % 4, 4743 % 9, 1265 % 5, 3870 % 10, 2316 % 100, 4 + 7 + 4 + 3)
    return tikz(L)


FIGURES["b1_corrige"] = b1()


def b2():
    L, W, H = _c.tableau(["on teste", "résultat pour $83$"],
                         [["$2$", r"impair : non"], ["$3$", r"$8 + 3 = 11$ : non"], ["$5$", r"unités $3$ : non"],
                          ["$7$", r"$83 = 7 \times 11 + 6$ : non"]], [1.6, 4.2], h=0.56)
    L.append(T(0, H - 0.25, r"aucun ne divise $83$ : ses seuls diviseurs", "north west", VD))
    L.append(T(0, H - 0.75, r"sont $1$ et $83$, il est premier", "north west", VD))
    VALEURS["b2"] = (83 % 2, 83 % 3, 83 % 5, divmod(83, 7))
    return tikz(L)


FIGURES["b2_corrige"] = b2()


def b3():
    L = []
    for i, (c, e) in enumerate((("$5$", "neutre"), ("$2$", "neutre"), ("$5$", "ok"), ("$6$", "neutre"))):
        L += carte(i * 0.85, 0, c, e, w=0.66, h=0.7)
    L.append(T(2 * 0.85, 0.48, "chiffre cherché", "south", VD))
    L.append(r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=5pt,mirror}] (-.33,-.45) -- (%s,-.45);" % (VD, f(3 * 0.85 + .33)))
    L.append(T(1.27, -0.8, r"$5 + 2 + 5 + 6 = 18 = 9 \times 2$", "north", VD))
    L.append(T(-0.33, -1.45, r"sans lui : $5 + 2 + 6 = 13$ ; seul $18$ est possible", "north west", "otInk"))
    L.append(T(-0.33, -2.0, r"$5\,256 = 9 \times 584$", "north west", VD))
    VALEURS["b3"] = [c for c in range(10) if (5 + 2 + c + 6) % 9 == 0]
    return tikz(L)


FIGURES["b3_corrige"] = b3()


def b4():
    L, W, H = _c.tableau(["nombre", "somme", "premier ?"],
                         [["$69$", "$15$", r"non : $3 \times 23$"], ["$61$", "$7$", "oui"], ["$67$", "$13$", "oui"],
                          ["$73$", "$10$", "oui"]], [1.5, 1.8, 2.6], h=0.56,
                         couleurs={(0, 2): "non", (1, 2): "ok", (2, 2): "ok", (3, 2): "ok"})
    L.append(T(0, H - 0.25, r"$61$, $67$, $73$ : ni $2$, ni $3$, ni $5$, ni $7$", "north west", VD))
    VALEURS["b4"] = [n for n in (69, 61, 67, 73) if len(divisors(n)) == 2]
    return tikz(L)


FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = ajoute(_c.diviseurs_communs(45, 75, "b5"),
                               T(0, -2.25, r"au maximum $15$ bouquets : $3$ tulipes et $5$ roses", "north west", VD))
VALEURS["b5"] = _c.TRX["b5"]


# ====================================================================== épreuve : le tournoi de basket de Lina
def contexte():
    L = []
    # le ballon
    L.append(r"\filldraw[fill=otOrange!55,draw=otOrange!60!black,line width=.8pt] (0,0) circle (0.75);")
    L.append(r"\draw[otOrange!35!black,line width=.7pt] (-0.75,0) -- (0.75,0);")
    L.append(r"\draw[otOrange!35!black,line width=.7pt] (0,-0.75) -- (0,0.75);")
    L.append(r"\draw[otOrange!35!black,line width=.7pt] (-0.53,0.53) arc (135:225:0.75);")
    L.append(r"\draw[otOrange!35!black,line width=.7pt] (0.53,0.53) arc (45:-45:0.75);")
    L.append(r"\draw[otOrange!35!black,line width=.7pt] (-0.53,0.53) .. controls (-0.2,0.2) and (-0.2,-0.2) .. (-0.53,-0.53);")
    L.append(r"\draw[otOrange!35!black,line width=.7pt] (0.53,0.53) .. controls (0.2,0.2) and (0.2,-0.2) .. (0.53,-0.53);")
    infos = [r"$154$ joueurs inscrits", r"$90$ bouteilles d’eau", r"$132$ barres de céréales",
             r"terrains A et B : début à $14$ h"]
    for i, t in enumerate(infos):
        y = 1.05 - i * 0.7
        L.append(r"\draw[otNavy,line width=.75pt,rounded corners=3pt,fill=otSky] (1.25,%s) rectangle (5.95,%s);" % (f(y - 0.27), f(y + 0.27)))
        L.append(T(1.42, y, t, "west", "otInk"))
    L.append(T(3.6, 1.55, "le tournoi du club de Lina", "south", "otNavy"))
    return tikz(L)


FIGURES["x_contexte"] = contexte()
FIGURES["x1_corrige"] = ajoute(division(154, 5, "corrige"),
                               T(x_division(154) / 2 + 0.6, bas_division(154, 5), r"$30$ équipes complètes, $4$ joueurs restants", "north", VD))
FIGURES["x2_corrige"] = ajoute(division(154, 8, "corrige"),
                               T(x_division(154) / 2 + 0.6, bas_division(154, 8), r"reste $2$, pas nul : $154$ n’est pas un multiple de $8$", "north", OR))


def x3():
    paires = [(d, 90 // d) for d in divisors(90) if d * d < 90]
    VALEURS["x3"] = (paires, len(divisors(90)))
    L = [T(-0.45, 0.65, "$90 =$", "east", "otInk")]
    for k, (a, b) in enumerate(paires):
        x = k * 0.92
        L += carte(x, 0.65, "$%d$" % a, "ok", w=0.7, h=0.5)
        L += carte(x, -0.35, "$%d$" % b, "ok", w=0.7, h=0.5)
        L.append(T(x, 0.15, r"$\times$", "center", VD))
    L.append(T(-0.35, -0.85, r"$6$ paires de deux nombres : $12$ diviseurs", "north west", VD))
    L.append(T(-0.35, -1.4, r"$4$, $7$ et $8$ ne divisent pas $90$", "north west", "otInk"))
    return tikz(L)


FIGURES["x3_corrige"] = x3()


def x4():
    L = []
    d, w, h = 0.72, 0.6, 0.72
    for i, c in enumerate("132"):
        x = i * d
        L.append(r"\draw[otNavy!60,line width=.6pt,fill=otSky] (%s,0) rectangle (%s,%s);" % (f(x), f(x + w), f(h)))
        L.append(r"\node[text=otInk,font=\Large] at (%s,%s) {$%s$};" % (f(x + w / 2), f(h / 2), c))
    L.append(r"\draw[%s,line width=.8pt,decorate,decoration={brace,amplitude=5pt}] (%s,%s) -- (%s,%s);" % (VD, f(d), f(h + .12), f(2 * d + w), f(h + .12)))
    L.append(T(d + (d + w) / 2, h + 0.42, r"$32 = 4 \times 8$", "south", VD))
    L.append(T(0, -0.3, r"$32 = 4 \times 8$ : divisible par $4$", "north west", VD))
    L.append(T(0, -0.85, r"unités $2$ : ni par $5$, ni par $10$", "north west", OR))
    L.append(T(0, -1.4, r"$1 + 3 + 2 = 6$ : pas par $9$", "north west", OR))
    VALEURS["x4"] = [k for k in (4, 5, 9, 10) if 132 % k == 0]
    return tikz(L)


FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = ajoute(rectangles(39, [(39, 1, "otGreen!14"), (13, 3, "otGreen!14")], u=0.15, corrige=True),
                               T(0, -2.95, r"$3 + 9 = 12$ : $3$ divise $39$, qui n’est pas premier", "north west", OR))
VALEURS["x5"] = list(divisors(39))


def x6():
    L, W, H = _c.tableau(["dossard", "diviseurs", "premier ?"],
                         [["$1$", "$1$", "non"], ["$33$", r"$1$ ; $3$ ; $11$ ; $33$", "non"], ["$53$", r"$1$ ; $53$", "oui"],
                          ["$65$", r"$1$ ; $5$ ; $13$ ; $65$", "non"]], [1.5, 3.2, 1.8], h=0.56,
                         couleurs={(0, 2): "non", (1, 2): "non", (2, 2): "ok", (3, 2): "non"})
    L.append(T(0, H - 0.25, "premier : exactement deux diviseurs", "north west", VD))
    VALEURS["x6"] = {n: list(divisors(n)) for n in (1, 33, 53, 65)}
    return tikz(L)


FIGURES["x6_corrige"] = x6()


def x7():
    da, db = list(divisors(90)), list(divisors(132))
    com = sorted(set(da) & set(db))
    VALEURS["x7"] = (da, db, com)
    L, y = [], 0.0
    for n, ds in ((90, da), (132, db)):
        L.append(T(-0.35, y + 0.42, "diviseurs de $%d$" % n, "south west", "otNavy"))
        for k, dv in enumerate(ds):
            r, c = divmod(k, 6)
            L += carte(c * 0.9, y - r * 0.68, "$%d$" % dv, "ok" if dv in com else "neutre", w=0.76, h=0.52)
        y -= 2.15
    L.append(T(-0.35, y + 0.95, r"en vert : diviseurs communs $1$ ; $2$ ; $3$ ; $6$", "north west", VD))
    L.append(T(-0.35, y + 0.4, r"$6$ sacs : $90 \div 6 = 15$ et $132 \div 6 = 22$", "north west", VD))
    return tikz(L)


FIGURES["x7_corrige"] = x7()


def x8():
    s, T_ = 0.08, 72
    L = []
    yA, yB = 1.05, 0.55
    communs = [t for t in range(0, T_ + 1) if t % 12 == 0 and t % 18 == 0 and t > 0]
    VALEURS["x8"] = communs
    for t in communs:
        L.append(r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.8pt] (%s,0) -- (%s,%s);" % (VD, f(t * s), f(t * s), f(yA + 0.3)))
    L.append(r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.3mm]}] (-0.1,0) -- (%s,0);" % f(T_ * s + 0.5))
    for t in range(0, T_ + 1, 6):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-0.06) -- (%s,0.06);" % (f(t * s), f(t * s)))
    L.append(T(0, -0.14, "14 h", "north", "otMuted", r"\otRegular\fontsize{9}{10}\selectfont"))
    for t, hh in zip(communs, ["14 h 36", "15 h 12"]):
        L.append(T(t * s, -0.14, hh, "north", VD, r"\otMedium\bfseries\fontsize{9.5}{11}\selectfont"))
    for t in range(0, T_ + 1, 12):
        L.append(r"\fill[otNavy] (%s,%s) circle (2.6pt);" % (f(t * s), f(yA)))
    for t in range(0, T_ + 1, 18):
        L.append(r"\fill[otOrange] (%s,%s) circle (2.6pt);" % (f(t * s), f(yB)))
    L.append(T(-0.2, yA, "A", "east", "otNavy"))
    L.append(T(-0.2, yB, "B", "east", "otOrange!80!black"))
    L.append(r"\fill[otNavy] (0.1,2.4) circle (2.6pt);")
    L.append(T(0.25, 2.4, r"terrain A : toutes les $12$ min", "west", "otInk"))
    L.append(r"\fill[otOrange] (0.1,1.9) circle (2.6pt);")
    L.append(T(0.25, 1.9, r"terrain B : toutes les $18$ min", "west", "otInk"))
    L.append(T(T_ * s / 2, -0.7, r"de nouveau ensemble après $36$ min", "north", VD))
    return tikz(L)


FIGURES["x8_corrige"] = x8()
