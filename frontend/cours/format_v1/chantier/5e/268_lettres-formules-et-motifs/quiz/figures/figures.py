# -*- coding: utf-8 -*-
r"""Figures du quiz « Lettres, formules et motifs » (5e, notion 268).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : allumettes, bandes, balance, programmes de calcul, tableur) :
bandes « double de la somme », chaînes de réécriture, maisons en allumettes, tableau de prix, chaîne de calcul,
balances (tester une égalité), programmes, feuilles de tableur ; épreuve : le stand de crêpes d'Inès.
Énoncés sans vert et sans réponse ; réponses en vert foncé ; parties fixes et erreurs en orange ; aucun texte posé
sur un trait ; largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
import math
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig268_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
f, allumette, segments, balance, programme, tableur = _c.f, _c.allumette, _c.segments, _c.balance, _c.programme, _c.tableur
FT = r"\otMedium\fontsize{9}{11}\selectfont"
BOX = "draw=otNavy,fill=otSky,text=otInk,line width=.8pt,rounded corners=3pt,minimum height=.66cm,inner sep=3.5pt"
BOXV = "draw=otGreenDark,fill=otGreen!14,text=otGreenDark,line width=.8pt,rounded corners=3pt,minimum height=.66cm,inner sep=3.5pt"


def pic(*L):
    out = []
    for x in L:
        if isinstance(x, list):
            out += x
        elif x:
            out.append(x)
    return "\n".join([r"\begin{tikzpicture}"] + out + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def dec(x):
    s = ("%.4f" % float(x)).rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def tableau(entetes, lignes, larg, h=0.62, verts=(), oranges=()):
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for (i, j) in verts:
        L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for (i, j) in oranges:
        L.append(r"\fill[otOrange!14] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-n * h)))
    for j, e in enumerate(entetes):
        L.append(r"\node[text=otNavy,font=%s] at (%s,%s) {%s};" % (FT, f((X[j] + X[j + 1]) / 2), f(-h / 2), e))
    for i, ligne in enumerate(lignes):
        for j, v in enumerate(ligne):
            c = VD if (i, j) in verts else (OR if (i, j) in oranges else INK)
            L.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f((X[j] + X[j + 1]) / 2), f(-(i + 1.5) * h), v))
    return "\n".join(L), X[-1], -n * h


def chaine(etapes, notes, dy=1.15):
    """Chaîne verticale de boîtes (texte, vert ?) reliées par des flèches ; notes à droite des flèches."""
    L = []
    for i, (t, v) in enumerate(etapes):
        L.append(r"\node[%s,anchor=west] (e%d) at (0,%s) {%s};" % (BOXV if v else BOX, i, f(-dy * i), t))
    for i, o in enumerate(notes):
        L.append(r"\draw[fleche] ($(e%d.south west)+(.45,-.06)$) -- ($(e%d.north west)+(.45,.06)$);" % (i, i + 1))
        L.append(r"\node[anchor=west,text=otNavy,inner sep=1pt] at ($(e%d.south west)!.5!(e%d.north west)+(.65,0)$) {%s};" % (i, i + 1, o))
    return L


def cote_h(x0, x1, y, texte, coul=INK, dessous=True):
    a, dy = ("north", -.06) if dessous else ("south", .06)
    return [r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0), f(y), f(x1), f(y)),
            r"\node[anchor=%s,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (a, coul, f((x0 + x1) / 2), f(y + dy), texte)]


def cote_v(x, y0, y1, texte, coul=INK, gauche=True):
    a, dx = ("east", -.06) if gauche else ("west", .06)
    return [r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x), f(y0), f(x), f(y1)),
            r"\node[anchor=%s,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (a, coul, f(x + dx), f((y0 + y1) / 2), texte)]


def accolade(x0, x1, y, texte, coul=NAVY, dessous=False):
    if dessous:
        return [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (%s,%s) -- (%s,%s);" % (coul, f(x0 + .04), f(y), f(x1 - .04), f(y)),
                r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y - .2), texte)]
    return [r"\draw[decorate,decoration={brace,amplitude=4pt},%s,line width=.7pt] (%s,%s) -- (%s,%s);" % (coul, f(x0 + .04), f(y), f(x1 - .04), f(y)),
            r"\node[anchor=south,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y + .2), texte)]


# ====================================================================== quiz 1 : écrire avec des lettres, formules
A1 = [("La somme de $b$ et de $6$", r"b + 6"), ("Le sextuple de $b$", r"6 \times b"),
      ("Le double de la somme de $b$ et de $6$", r"2 \times (b + 6)"), ("Le double de $b$, augmenté de $6$", r"2 \times b + 6")]
VALEURS["a1"] = A1


def a1():
    wl, wn, H = 1.1, .5, .5
    B = ("$b$", wl, "otSky", "otNavy")
    N = ("$6$", wn, "otOrange!30", OR)
    L, xf = segments(0, 0, [B, N, B, N], H)
    for k in range(2):
        L += accolade(k * (wl + wn), (k + 1) * (wl + wn), H + .08, r"$b + 6$")
    L.append(T(xf + .3, H / 2, r"$2 \times (b + 6)$", "west", VD))
    L2, xf2 = segments(0, -1.0, [B, B, N], H)
    L += L2
    L.append(T(xf2 + .3, -1.0 + H / 2, r"$2 \times b + 6$", "west", VD))
    L += [T(0, -1.3, r"la somme est doublée : $6$ compte deux fois ;", "north west", NAVY),
          T(0, -1.85, r"le double de $b$, augmenté de $6$ : une seule fois", "north west", NAVY),
          T(0, -2.55, r"somme : $b + 6$ ; sextuple : $6 \times b$", "north west", VD)]
    return pic(L)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = pic(chaine([(r"$m \times 9 \times m$", False), (r"$9 \times m \times m$", False), (r"$9m^2$", True)],
                                   [r"le nombre s’écrit devant", r"$m \times m = m^2$, on retire les $\times$"]))
FIGURES["a3_corrige"] = pic(chaine([(r"$2 \times x \times 7 \times x$", False), (r"$2 \times 7 \times x \times x$", False),
                                    (r"$14 \times x^2$", False), (r"$14x^2$", True)],
                                   [r"les nombres ensemble", r"$2 \times 7 = 14$ ; $x \times x = x^2$", r"on retire le $\times$"]),
                            T(0, -4.05, r"pas $27x^2$ : entre deux nombres, le $\times$ reste", "north west", OR))

# --- maisons en allumettes : 5n + 1
S_M = .85
H_TOIT = S_M * math.sqrt(3) / 2
G, R = .14, 2.1
A4 = 15
VALEURS["a4"] = A4


def maisons(nb, s, x0, y0=0, corrige=False):
    L = []
    st0 = "allumO" if corrige else "allum"
    L += allumette(x0, y0, x0, y0 + s, st0, G, R)
    for k in range(nb):
        st = ("allumV" if k % 2 == 0 else "allumV2") if corrige else "allum"
        a, b = x0 + k * s, x0 + (k + 1) * s
        L += allumette(a, y0, b, y0, st, G, R)                               # plancher
        L += allumette(b, y0, b, y0 + s, st, G, R)                           # mur de droite
        L += allumette(a, y0 + s, b, y0 + s, st, G, R)                       # plafond
        L += allumette(a, y0 + s, (a + b) / 2, y0 + s + H_TOIT * s / S_M, st, G, R)   # toit gauche
        L += allumette((a + b) / 2, y0 + s + H_TOIT * s / S_M, b, y0 + s, st, G, R)   # toit droit
    return L


def a4_enonce():
    L, x = [], 0.0
    for n in (1, 2, 3):
        L += maisons(n, S_M, x)
        L.append(r"\node[etape,anchor=north] at (%s,-.22) {Étape %d};" % (f(x + n * S_M / 2), n))
        x += n * S_M + .75
    return pic(L)


def a4_corrige():
    s = 1.0
    L = maisons(3, s, 0, corrige=True)
    L += [T(3 * s + .5, s + .55, r"étape $3$ :", "west", NAVY),
          T(3 * s + .5, s - .1, r"$1 + 5 \times 3 = 16$", "west", VD),
          T(0, -.3, r"en orange : le premier mur ;", "north west", OR),
          T(0, -.85, r"en vert : $5$ allumettes par maison", "north west", VD),
          T(0, -1.55, r"$N = 5n + 1$ ; étape $15$ : $5 \times 15 + 1 = 76$", "north west", VD)]
    return pic(L)


FIGURES["a4_enonce"] = a4_enonce()
FIGURES["a4_corrige"] = a4_corrige()

A5 = (25, 6)   # adhésion 25 €, 6 € par séance
VALEURS["a5"] = A5


def a5():
    fixe, u = A5
    ns = [1, 10, 14, 28]
    lignes = [["$%d$" % n, r"$%d + %d \times %d$" % (fixe, u, n), "$%d$ €" % (fixe + u * n)] for n in ns]
    t, W, H = tableau(["séances $n$", "prix : $25 + 6n$", "prix"], lignes, [1.8, 2.7, 1.3], verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"$28$ séances : $193$ € et non $2 \times 109 = 218$ €", "north west", OR),
               T(0, H - .8, r"l’adhésion n’est payée qu’une fois", "north west", NAVY))


FIGURES["a5_corrige"] = a5()

# ====================================================================== quiz 2 : calculer, programmes, tableur
B1 = (3, 4, 2, 5)   # 3y² − 4y + 2 pour y = 5
VALEURS["b1"] = B1


def b1():
    a, b, c, y = B1
    lignes = [(r"$3 \times 5^2 - 4 \times 5 + 2$", r"on remplace $y$ par $5$"), (r"$= 3 \times 25 - 20 + 2$", r"la puissance d’abord"),
              (r"$= 75 - 20 + 2$", r"puis les produits"), (r"$= 57$", r"de gauche à droite")]
    L = []
    for i, (t, n) in enumerate(lignes):
        L.append(T(0, -.75 * i, t, "west", VD if i == 3 else INK))
        L.append(T(4.2, -.75 * i, n, "west", NAVY))
    L.append(T(0, -3.0, r"$(3 \times 5)^2 = 225$ : le carré ne porte que sur $5$", "west", OR))
    return pic(L)


FIGURES["b1_corrige"] = b1()
B2 = 4      # 5x − 4 = 3x + 6 pour x = 4
VALEURS["b2"] = B2
FIGURES["b2_corrige"] = pic(balance(0, r"$16$", r"$18$", r"gauche : $5 \times 4 - 4 = 16$", r"droite : $3 \times 4 + 6 = 18$", 1,
                                    r"Pour $x = 4$", r"$16 \neq 18$ : l’égalité est fausse", VD))
B3 = [r"Choisir un nombre", r"Soustraire $3$", r"Multiplier par $7$", r"Ajouter $2$"]
VALEURS["b3"] = (3, 7, 2)
FIGURES["b3_enonce"] = pic(programme(B3, largeur=3.2))
FIGURES["b3_corrige"] = pic(programme(B3, ["$x$", "$x - 3$", r"$7(x - 3)$", r"$7(x - 3) + 2$"], largeur=3.2),
                            T(-1.6, -4.15, r"on multiplie la différence : parenthèses", "north west", NAVY))

B4 = 7      # =A2*A2-2*A2 avec A2 = 7
VALEURS["b4"] = B4
_b4 = [["$x$", "résultat"], ["$%d$" % B4, ""]]
FIGURES["b4_enonce"] = pic(tableur(["A", "B"], _b4, [1.6, 2.2], active=(2, 1), barre=("B2", "=A2*A2-2*A2")))
FIGURES["b4_corrige"] = pic(tableur(["A", "B"], [["$x$", "résultat"], ["$%d$" % B4, "$%d$" % (B4 * B4 - 2 * B4)]], [1.6, 2.2],
                                    active=(2, 1), barre=("B2", "=A2*A2-2*A2"), vert={(2, 1), "barre"}),
                            T(0, -1.85, r"$7 \times 7 - 2 \times 7 = 49 - 14 = 35$", "north west", VD))

B5 = [3, 4, 5, 6, 7]   # =4*A2-1
VALEURS["b5"] = B5
FIGURES["b5_enonce"] = pic(tableur(["A", "B"], [["$x$", "résultat"]] + [["$%d$" % v, ""] for v in B5], [1.6, 2.2],
                                   active=(2, 1), barre=("B2", "=4*A2-1")))
FIGURES["b5_corrige"] = pic(tableur(["A", "B"], [["$x$", "résultat"]] + [["$%d$" % v, "$%d$" % (4 * v - 1)] for v in B5], [1.6, 2.2],
                                    active=(4, 1), barre=("B4", "=4*A4-1"), vert={(r, 1) for r in range(2, 7)} | {"barre"}),
                            T(0, -3.85, r"B2 : $4 \times 3 - 1 = 11$", "north west", VD),
                            T(0, -4.45, r"B4 : $4 \times 5 - 1 = 19$", "north west", VD))

# ====================================================================== épreuve : le stand de crêpes d'Inès
LOC, PATE, VENTE = 9, Fr(1, 2), 2     # crêpière 9 € ; pâte 0,5 € par crêpe ; vente 2 €
VALEURS.update(loc=LOC, pate=PATE, vente=VENTE)


def x_contexte():
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt,rounded corners=4pt] (0,0) rectangle (6.3,2.7);",
         T(3.15, 2.3, r"\textbf{Stand de crêpes}", "center", NAVY),
         T(.3, 1.6, r"crêpière louée : $9$ € la journée", "west", INK),
         T(.3, 1.0, r"pâte : $0{,}5$ € par crêpe", "west", INK),
         T(.3, .4, r"prix de vente : $2$ € la crêpe", "west", INK)]
    return pic(L)


FIGURES["x_contexte"] = x_contexte()


def x1():
    H = .5
    m = [("$9$", .9, "otOrange!30", OR)] + [(r"$0{,}5$", .75, "otSky", NAVY)] * 3 + [(r"$\ldots$", .6, "white", "otNavy!45"),
                                                                                    (r"$0{,}5$", .75, "otSky", NAVY)]
    L, xf = segments(0, 0, m, H)
    L += accolade(0, .9, H + .08, r"location", OR)
    L += accolade(.9, xf, -.08, r"$n$ crêpes : $0{,}5 \times n$", NAVY, dessous=True)
    L.append(T(0, -1.1, r"coût : $9 + 0{,}5 \times n$", "north west", VD))
    return pic(L)


FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = pic(chaine([(r"$n \times 2$", False), (r"$2 \times n$", False), (r"$2n$", True)],
                                   [r"le nombre s’écrit devant", r"on retire le $\times$"]),
                            T(0, -2.95, r"$n2$ ne s’écrit jamais", "north west", OR))


def x3():
    l = 1.45
    W, Hh = 3 * l, l
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(W), f(Hh))]
    for k in (1, 2):
        L.append(r"\draw[otNavy!55,dashed,line width=.6pt] (%s,0) -- (%s,%s);" % (f(k * l), f(k * l), f(Hh)))
    L += cote_h(0, W, Hh + .3, r"$3\ell$", VD, dessous=False) + cote_h(0, W, -.3, r"$3\ell$", VD)
    L += cote_v(-.3, 0, Hh, r"$\ell$", VD) + cote_v(W + .3, 0, Hh, r"$\ell$", VD, gauche=False)
    L += [T(0, -.95, r"$P = 3\ell + \ell + 3\ell + \ell$", "north west", VD),
          T(0, -1.55, r"$P = 2 \times 3\ell + 2\ell$", "north west", VD)]
    return pic(L)


FIGURES["x3_corrige"] = x3()
X4 = 40
VALEURS["x4"] = X4


def x4():
    n = X4
    rec, cout = VENTE * n, LOC + PATE * n
    k = .06
    wc, wr = float(cout) * k, float(rec) * k
    L = [r"\filldraw[fill=otOrange!30,draw=%s,line width=.8pt] (0,0) rectangle (%s,.6);" % (OR, f(wc)),
         r"\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.8pt] (%s,0) rectangle (%s,.6);" % (f(wc), f(wr)),
         T(wc / 2, .3, "$%s$" % dec(cout), "center", OR), T((wc + wr) / 2, .3, "$%s$" % dec(rec - cout), "center", VD)]
    L += accolade(0, wr, .68, r"recette : $2 \times 40 = 80$ €", NAVY)
    L += [T(0, -.25, r"coût : $9 + 0{,}5 \times 40 = 9 + 20 = 29$ €", "north west", OR),
          T(0, -.85, r"bénéfice : $80 - 29 = 51$ €", "north west", VD)]
    return pic(L)


FIGURES["x4_corrige"] = x4()
X5 = 6
VALEURS["x5"] = X5
FIGURES["x5_corrige"] = pic(balance(0, r"$12$", r"$12$", r"recette : $2 \times 6 = 12$", r"coût : $9 + 0{,}5 \times 6 = 12$", 0,
                                    r"Pour $n = 6$", r"$12 = 12$ : l’égalité est vraie", VD))
X6 = ([r"Choisir le nombre\\de crêpes", r"Soustraire $6$", r"Multiplier par $1{,}5$"], 6, Fr(3, 2), 30)
VALEURS["x6"] = X6


def x6(corrige):
    et, m, k, n = X6
    if not corrige:
        return pic(programme(et, largeur=3.2))
    L = programme(et, ["$n$", "$n - 6$", r"$1{,}5(n - 6)$"], largeur=3.2)
    vals = [n, n - m, k * (n - m)]
    for i, v in enumerate(vals):
        L.append(r"\node[anchor=west,text=%s] at ($(p%d.east)+(2.55,0)$) {$%s$};" % (VD, i, dec(v)))
    L.append(r"\node[anchor=south west,text=%s] at ($(p0.north east)+(2.3,.12)$) {pour $30$ :};" % NAVY)
    return pic(L)


FIGURES["x6_enonce"] = x6(False)
FIGURES["x6_corrige"] = x6(True)
X7 = [10, 20, 30, 40]
VALEURS["x7"] = X7


def benef(n):
    return Fr(3, 2) * (n - 6)


FIGURES["x7_enonce"] = pic(tableur(["A", "B"], [["crêpes", "bénéfice (€)"]] + [["$%d$" % v, ""] for v in X7], [1.6, 2.4], active=(2, 1),
                                   barre=("B2", "")))
FIGURES["x7_corrige"] = pic(tableur(["A", "B"], [["crêpes", "bénéfice (€)"]] + [["$%d$" % v, "$%s$" % dec(benef(v))] for v in X7], [1.6, 2.4],
                                    active=(2, 1), barre=("B2", "=1,5*(A2-6)"), vert={(r, 1) for r in range(2, 6)} | {"barre"}),
                            T(0, -3.35, r"B2 : $1{,}5 \times (10 - 6) = 6$", "north west", VD),
                            T(0, -3.95, r"B3 : $1{,}5 \times (20 - 6) = 21$", "north west", VD))
X8 = [42, 44, 46, 48]
VALEURS["x8"] = X8
FIGURES["x8_enonce"] = pic(tableur(["A", "B"], [["crêpes", "bénéfice (€)"]] + [["$%d$" % v, ""] for v in X8], [1.6, 2.4], active=(2, 1),
                                   barre=("B2", "=1,5*(A2-6)")))
FIGURES["x8_corrige"] = pic(tableur(["A", "B"], [["crêpes", "bénéfice (€)"]] + [["$%d$" % v, "$%s$" % dec(benef(v))] for v in X8], [1.6, 2.4],
                                    active=(4, 1), barre=("B4", "=1,5*(A4-6)"), vert={(4, 0), (4, 1)}, surligne=4),
                            T(4.6, -1.3, r"$54 < 60$ ; $57 < 60$", "west", NAVY),
                            T(4.6, -1.9, r"B4 : $1{,}5 \times 40 = 60$", "west", VD),
                            T(4.6, -2.5, r"dès $46$ crêpes", "west", VD))
