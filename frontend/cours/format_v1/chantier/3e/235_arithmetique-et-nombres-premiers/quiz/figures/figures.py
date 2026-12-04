# -*- coding: utf-8 -*-
r"""Figures du quiz « Arithmétique et nombres premiers » (3e, notion 235).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions et mêmes outils que le cours (../../figures/figures.py) : arbres de décomposition (cases bleues =
nombres à décomposer, cases orange = facteurs premiers), fractions écrites avec leurs facteurs (paires communes
grisées), frises de rencontres ; vert foncé = éléments de réponse (corrigés seulement). Aucune figure d'énoncé :
chaque question se lit sans schéma, et un schéma d'énoncé donnerait la réponse. Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig235_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, arbre, _cases, _simplif, _rencontre = _cours.f, _cours.arbre, _cours._cases, _cours._simplif, _cours._rencontre

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  petit/.style={font=\otRegular\fontsize{9}{10}\selectfont},
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  accol/.style={otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}},
  axe/.style={otMuted,line width=.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={otMuted,line width=.5pt},
  gradTexte/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=north,inner sep=1pt},
}
"""

ORANGE = "otOrange!85!black"
BLEU = ("otSky", "otNavy", "otInk")
VERT = ("otGreen!25", "otGreenDark", "otInk")
GRIS = ("otMuted!12", "otMuted!70", "otMuted")
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes séparées par des filets clairs ; couleurs[k][j] par case."""
    s = [r"\node[petit,text=otMuted,align=center] at (%s,0) {%s};" % (f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, h) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - h / 2), t))
        y -= h
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def paquet(n1, n2, lab1, lab2, fois, x0=0.0, y0=0.0, pas=.38):
    """Un sachet (ou une trousse) : n1 ronds bleus et n2 carrés orange, puis « × fois » en vert."""
    xl = x0 + 1.85
    larg = xl + max(n1, n2) * pas + .15 - x0
    s = [r"\draw[otMuted,line width=.8pt,rounded corners=6pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x0 + larg), f(y0 + 1.15))]
    s.append(r"\node[petit,anchor=west,text=otNavy] at (%s,%s) {%s};" % (f(x0 + .12), f(y0 + .82), lab1))
    s.append(r"\node[petit,anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x0 + .12), f(y0 + .33), lab2))
    for i in range(n1):
        s.append(r"\filldraw[fill=otNavy!22,draw=otNavy,line width=.6pt] (%s,%s) circle (.12);" % (f(xl + (i + .5) * pas), f(y0 + .82)))
    for i in range(n2):
        cx = xl + (i + .5) * pas
        s.append(r"\filldraw[fill=otOrange!40,draw=%s,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (ORANGE, f(cx - .12), f(y0 + .21), f(cx + .12), f(y0 + .45)))
    s.append(r"\node[anchor=west,text=otGreenDark,font=\large] at (%s,%s) {$\times\ %d$};" % (f(x0 + larg + .15), f(y0 + .58), fois))
    return "\n".join(s), larg


def exposants(cx, larg, premiers, lignes):
    """Tableau des exposants : colonnes = facteurs premiers ; lignes = (nom, exposants, couleur)."""
    s = [r"\node[petit,text=otMuted] at (%s,0) {exposant de};" % f(cx[0])]
    s += [r"\node[text=otMuted] at (%s,0) {$%d$};" % (f(x), p) for x, p in zip(cx[1:], premiers)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (nom, ex, c) in enumerate(lignes):
        yc = y - .3
        s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f(cx[0]), f(yc), nom))
        for x, e in zip(cx[1:], ex):
            s.append(r"\node[text=%s] at (%s,%s) {$%d$};" % (c, f(x), f(yc), e))
        y -= .6
        if k == 1:
            s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


# ====================================================================== épreuve : le marché de Noël
def f_x1():
    """Division posée 396 ÷ 5 = 79, reste 1."""
    cx, dy = (0.0, .45, .9), .5
    s = []

    def ch(i, r, t, c="otInk"):
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(cx[i]), f(-r * dy), t))

    for i, t in enumerate("396"):
        ch(i, 0, t)
    ch(0, 1, "3"), ch(1, 1, "5")
    s.append(r"\node[text=otInk] at (%s,%s) {$-$};" % (f(cx[0] - .35), f(-dy)))
    s.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(cx[0] - .5), f(-1.5 * dy), f(cx[1] + .2), f(-1.5 * dy)))
    ch(1, 2, "4"), ch(2, 2, "6")
    ch(1, 3, "4"), ch(2, 3, "5")
    s.append(r"\node[text=otInk] at (%s,%s) {$-$};" % (f(cx[1] - .35), f(-3 * dy)))
    s.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(cx[1] - .5), f(-3.5 * dy), f(cx[2] + .2), f(-3.5 * dy)))
    ch(2, 4, "1", "otGreenDark")
    s.append(r"\draw[otInk,line width=.6pt] (1.3,.3) -- (1.3,-.85);")
    s.append(r"\draw[otInk,line width=.6pt] (1.3,-.28) -- (2.5,-.28);")
    s.append(r"\node[text=otInk] at (1.65,0) {$5$};")
    s.append(r"\node[text=otGreenDark,anchor=west] at (1.4,-.6) {$79$};")
    s.append(notes(2.85, -.75, [(r"$396 = 5 \times 79 + 1$", "noteV"), (r"reste $1 < 5$", "noteV"),
                                (r"$79$ boîtes pleines,", "noteG"), (r"$1$ chocolat en trop", "noteG")], dy=.5))
    DONNEES["x1"] = {"dividende": 396, "diviseur": 5, "quotient": 79, "reste": 1, "lignes": ((39, 35, 4), (46, 45, 1))}
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()


def f_x2():
    lignes = [(2, 159, 1), (3, 106, 1), (5, 63, 4), (7, 45, 4), (11, 29, 0)]
    rows = [(r"$%d$" % p, r"$319 = %d \times %d + %d$" % (p, q, r), r"$%d$" % r) for p, q, r in lignes]
    coul = [("otInk", "otNavy", "otNavy")] * 4 + [("otGreenDark",) * 3]
    s, y = tableau((.45, 3.0, 5.65), 6.2, ("$p$", "division par $p$", "reste"), rows, (.6,) * 5, coul)
    s.append(notes(0, y - .15, [(r"$319 = 11 \times 29$ : pas premier", "noteV")]))
    DONNEES["x2"] = {"essais": lignes}
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()

FIGURES["x3_corrige"] = arbre(396, [(2, 198), (2, 99), (3, 33), (3, 11)], resultat=r"396 = 2^2 \times 3^2 \times 11")
FIGURES["x4_corrige"] = _simplif(["2", "2", "7", "11"], ["2", "2", "3", "3", "11"], droite=r"$= \dfrac{7}{3 \times 3} = \dfrac{7}{9}$",
                                 note=r"les facteurs communs $2$, $2$ et $11$ se simplifient")
DONNEES["x3"] = {"etapes": [(2, 198), (2, 99), (3, 33), (3, 11)]}
DONNEES["x4"] = {"num": [2, 2, 7, 11], "den": [2, 2, 3, 3, 11]}


def f_x5():
    s, larg = paquet(7, 9, "sablés", "chocolats", 44)
    s = [s, notes(0, -.2, [(r"un sachet : $7$ sablés et $9$ chocolats", "noteN"),
                           (r"$44 \times 7 = 308$ et $44 \times 9 = 396$", "noteV"),
                           (r"$7$ et $9$ : aucun facteur commun", "noteV")], dy=.5)]
    DONNEES["x5"] = {"sachets": 44, "par_sachet": (7, 9)}
    return tz(*s)


FIGURES["x5_corrige"] = f_x5()


def f_x6():
    rows = [("$44$", "$7$", "$9$", "oui"), ("$22$", "$14$", "$18$", "oui"),
            ("$36$", r"$8{,}55\ldots$", "$11$", "non"), ("$88$", r"$3{,}5$", r"$4{,}5$", "non")]
    coul = [("otGreenDark",) * 4] * 2 + [("otInk", ORANGE, "otNavy", ORANGE), ("otInk", ORANGE, ORANGE, ORANGE)]
    s, y = tableau((.55, 1.95, 3.55, 5.45), 6.3, ("sachets", "sablés", "chocolats", "possible ?"), rows, (.6,) * 4, coul)
    s.append(notes(0, y - .15, [(r"diviseurs communs = diviseurs de $44$ :", "noteV"), (r"$1$, $2$, $4$, $11$, $22$, $44$", "noteV")], dy=.5))
    DONNEES["x6"] = {"lignes": (44, 22, 36, 88)}
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()

FIGURES["x7_corrige"] = tz(*(_rencontre(32, 56, r"dorée", r"bleue", 224, .021) + [
    r"\node[anchor=north west,text=otGreenDark] at (-1.1,-.55) {$224 = 32 \times 7 = 56 \times 4 = 2^5 \times 7$};"]))
DONNEES["x7"] = {"periodes": (32, 56), "fin": 224}


def f_x8():
    U = 5.6 / 1800
    X = lambda t: .3 + t * U
    s = [r"\draw[axe] (0,0) -- (%s,0);" % f(X(1800) + .35)]
    for t in (0, 1800):
        s.append(r"\draw[grad] (%s,-.1) -- (%s,.1);" % (f(X(t)), f(X(t))))
    s.append(r"\node[anchor=north,text=otMuted] at (%s,-.15) {17 h 00};" % f(X(0)))
    s.append(r"\node[anchor=north,text=otMuted] at (%s,-.15) {17 h 30};" % f(X(1800)))
    for k in range(1, 9):
        s.append(r"\fill[otGreenDark] (%s,0) circle (2.3pt);" % f(X(224 * k)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.15) {17 h 03 min 44 s};" % f(X(224) + .55))
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.7pt] (%s,-.78) -- (%s,-.78);" % (f(X(224)), f(X(1792))))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-1.02) {$8$ rencontres};" % f(X(1008)))
    s.append(notes(0, -1.55, [(r"$1\,800 = 224 \times 8 + 8$", "noteV"),
                              (r"$224 = 2^5 \times 7$ ; $224$ s $= 3$ min $44$ s", "noteV"),
                              (r"dorée : $224 \div 32 = 7$ cycles", "noteG"),
                              (r"bleue : $224 \div 56 = 4$ cycles", "noteG")], dy=.5))
    DONNEES["x8"] = {"periode": 224, "duree": 1800, "points": 8}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1 : diviseurs et nombres premiers
def f_a1():
    u = 5.6 / 158
    X = lambda v: v * u
    s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.2mm]}] (-.2,0) -- (%s,0);" % f(X(158) + .45)]
    for k in range(15):
        s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(X(11 * k)), f(X(11 * k))))
    for k in range(14):
        s.append(r"\draw[otNavy,line width=.55pt] (%s,.08) to[bend left=60] (%s,.08);" % (f(X(11 * k)), f(X(11 * (k + 1)))))
    s.append(r"\draw[otOrange,line width=3pt] (%s,0) -- (%s,0);" % (f(X(154)), f(X(158))))
    s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(X(158)), f(X(158))))
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.5) -- (%s,.5);" % f(X(154)))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,.72) {$14$ bonds de $11$ : $11 \times 14 = 154$};" % f(X(77)))
    s.append(r"\node[petit,anchor=north,text=otMuted] at (0,-.12) {$0$};")
    s.append(r"\node[petit,anchor=north east,text=otMuted] at (%s,-.12) {$154$};" % f(X(154)))
    s.append(r"\node[petit,anchor=north west,text=otMuted] at (%s,-.12) {$158$};" % f(X(158)))
    s.append(r"\node[anchor=south west,text=%s] at (%s,.12) {reste $4$};" % (ORANGE, f(X(158) + .1)))
    s.append(notes(0, -.6, [(r"$158 = 11 \times 14 + 4$ avec $4 < 11$", "noteV"),
                            (r"un bond de plus : $11 \times 15 = 165 > 158$", "noteG")], dy=.5))
    DONNEES["a1"] = {"pas": 11, "bonds": 14, "fin": 158}
    return tz(*s)


FIGURES["a1_corrige"] = f_a1()


def f_a2():
    u, L, H = .2, 13, 9
    s = [r"\fill[otNavy!22] (0,0) rectangle (%s,%s);" % (f(L * u), f(H * u)),
         r"\draw[otNavy!45,line width=.3pt] (0,0) grid[step=%s] (%s,%s);" % (f(u), f(L * u), f(H * u)),
         r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(L * u), f(H * u)),
         r"\draw[accol] (0,%s) -- (%s,%s);" % (f(H * u + .1), f(L * u), f(H * u + .1)),
         r"\node[anchor=south,text=otNavy] at (%s,%s) {$13$};" % (f(L * u / 2), f(H * u + .3)),
         r"\draw[accol] (-.1,0) -- (-.1,%s);" % f(H * u),
         r"\node[anchor=east,text=otNavy] at (-.3,%s) {$9$};" % f(H * u / 2)]
    s.append(notes(3.0, 1.95, [(r"$1 + 1 + 7 = 9$", "noteN"), (r"$117 = 9 \times 13$", "noteV"),
                               (r"$117$ carreaux en", "noteG"), (r"rectangle : pas premier", "noteV")], dy=.5))
    DONNEES["a2"] = {"longueur": L, "largeur": H}
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()


def f_a3():
    div = [1, 2, 3, 6, 9, 18, 27, 54]
    w, g = .6, .1
    xc = [i * (w + g) + w / 2 for i in range(len(div))]
    s = _cases([str(d) for d in div], w=w, g=g)
    for k in range(4):
        a, b = xc[k], xc[len(div) - 1 - k]
        h = .35 + .32 * (4 - k)
        s.append(r"\draw[otGreenDark,line width=.7pt] (%s,.62) .. controls (%s,%s) and (%s,%s) .. (%s,.62);"
                 % (f(a), f(a), f(.62 + h), f(b), f(.62 + h), f(b)))
    xm = (xc[3] + xc[4]) / 2
    s.append(r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.8pt] (%s,-.15) -- (%s,1.0);" % (ORANGE, f(xm), f(xm)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,%s) {$4$ paires, donc $8$ diviseurs};" % (f(xm), f(.62 + .75 * 1.63 + .15)))
    s.append(notes(0, -.25, [(r"$1 \times 54$ ; $2 \times 27$ ; $3 \times 18$ ; $6 \times 9$", "noteN"),
                             (r"$7 \times 7 = 49 < 54 < 64 = 8 \times 8$ : on s'arrête", "noteO")], dy=.5))
    DONNEES["a3"] = {"diviseurs": div}
    return tz(*s)


FIGURES["a3_corrige"] = f_a3()


def f_a4():
    lignes = [(161, 7, 23), (209, 11, 19), (221, 13, 17), (323, 17, 19)]
    rows = [(r"$%d$" % n, r"$%d$" % p, r"$%d \times %d$" % (p, q)) for n, p, q in lignes]
    coul = [("otInk", "otNavy", "otGreenDark")] * 4
    s, y = tableau((.55, 3.0, 5.45), 6.3, ("nombre", r"premier diviseur", "produit"), rows, (.6,) * 4, coul)
    s.append(notes(0, y - .15, [(r"$2$, $3$ et $5$ ne divisent aucun", "noteG"), (r"de ces quatre nombres", "noteG")], dy=.45))
    DONNEES["a4"] = {"lignes": lignes}
    return tz(*s)


FIGURES["a4_corrige"] = f_a4()


def f_a5():
    lignes = [(2, 44, 1), (3, 29, 2), (5, 17, 4), (7, 12, 5)]
    rows = [(r"$%d$" % p, r"$%d$" % (p * p), r"$89 = %d \times %d + %d$" % (p, q, r)) for p, q, r in lignes]
    rows.append((r"$11$", r"$121 > 89$", r"on s'arrête"))
    coul = [("otInk", "otNavy", "otNavy")] * 4 + [("otGreenDark",) * 3]
    s, y = tableau((.4, 1.6, 4.35), 6.2, ("$p$", r"$p \times p$", "division de $89$"), rows, (.6,) * 5, coul)
    s.append(notes(0, y - .15, [(r"$89$ est premier", "noteV"), (r"$133 = 7 \times 19$ ; $203 = 7 \times 29$", "noteG")], dy=.5))
    DONNEES["a5"] = {"essais": lignes}
    return tz(*s)


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2 : décomposition et fractions irréductibles
FIGURES["b1_corrige"] = arbre(r"1\,100", [(2, 550), (2, 275), (5, 55), (5, 11)], resultat=r"1\,100 = 2^2 \times 5^2 \times 11")
DONNEES["b1"] = {"etapes": [(2, 550), (2, 275), (5, 55), (5, 11)]}
FIGURES["b2_corrige"] = _simplif(["5", "13"], ["2", "2", "3", "11"], droite=r"aucun facteur commun", note=r"$1$ est le seul diviseur commun")
DONNEES["b2"] = {"num": [5, 13], "den": [2, 2, 3, 11]}
FIGURES["b3_corrige"] = _simplif(["2", "3", "3", "17"], ["2", "11", "17"], droite=r"$= \dfrac{3 \times 3}{11} = \dfrac{9}{11}$",
                                 note=r"les facteurs communs $2$ et $17$ se simplifient")
DONNEES["b3"] = {"num": [2, 3, 3, 17], "den": [2, 11, 17]}
FIGURES["b4_corrige"] = arbre(r"1\,518", [(2, 759), (3, 253), (11, 23)], resultat=r"1\,518 = 2 \times 3 \times 11 \times 23").replace(
    "(lg) at (1.72,0)", "(lg) at (2.75,0)")
DONNEES["b4"] = {"etapes": [(2, 759), (3, 253), (11, 23)]}


def f_b5():
    fac = ["2", "2", "3", "7", "7"]
    w, g = .55, .1
    s = []
    lignes = [(r"$N$", [BLEU] * 5, "otNavy"),
              (r"$14 = 2 \times 7$", [VERT, GRIS, GRIS, VERT, GRIS], "otGreenDark"),
              (r"$147 = 3 \times 7^2$", [GRIS, GRIS, VERT, VERT, VERT], "otGreenDark")]
    for k, (lab, st, c) in enumerate(lignes):
        y = -k * .9
        s += _cases(fac, x0=2.45, y0=y, w=w, g=g, styles=st)
        s.append(r"\node[anchor=east,text=%s] at (2.3,%s) {%s};" % (c, f(y + .3), lab))
    s.append(notes(0, -2.05, [(r"$N = 4 \times 3 \times 49 = 588$", "noteV"),
                              (r"$9 = 3 \times 3$ : $N$ n'a qu'un facteur $3$", "noteO")], dy=.5))
    DONNEES["b5"] = {"facteurs": [2, 2, 3, 7, 7], "diviseurs": (14, 147)}
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3 : partages et rencontres
FIGURES["c1_corrige"] = tz(*(_rencontre(16, 20, r"phare 1", r"phare 2", 80, .055) + [
    r"\node[anchor=north west,text=otGreenDark] at (-1.4,-.55) {$80 = 16 \times 5 = 20 \times 4 = 2^4 \times 5$};"]))
DONNEES["c1"] = {"periodes": (16, 20), "fin": 80}


def f_c2():
    s, larg = paquet(2, 3, "crayons", "gommes", 23)
    s = [s, notes(0, -.2, [(r"$46 = 2 \times 23$ et $69 = 3 \times 23$", "noteN"),
                           (r"$23$ trousses de $2$ crayons et $3$ gommes", "noteV"),
                           (r"$2$ et $3$ : aucun facteur commun", "noteV")], dy=.5)]
    DONNEES["c2"] = {"trousses": 23, "par_trousse": (2, 3)}
    return tz(*s)


FIGURES["c2_corrige"] = f_c2()


def f_c3():
    s = []
    for k, (lab, fac, st) in enumerate(((r"$114$", ["2", "3", "19"], [VERT, BLEU, VERT]),
                                         (r"$190$", ["2", "5", "19"], [VERT, BLEU, VERT]))):
        y = -k * .85
        s += _cases(fac, x0=1.3, y0=y, w=.62, g=.1, styles=st)
        s.append(r"\node[anchor=east,text=otInk] at (1.15,%s) {%s};" % (f(y + .3), lab))
    s.append(notes(3.7, .55, [(r"facteurs", "noteG"), (r"communs :", "noteG"), (r"$2$ et $19$", "noteV")], dy=.45))
    s.append(notes(0, -1.05, [(r"$2 \times 19 = 38$ massifs", "noteV"),
                              (r"$3$ tulipes et $5$ jonquilles par massif", "noteN")], dy=.5))
    DONNEES["c3"] = {"a": [2, 3, 19], "b": [2, 5, 19]}
    return tz(*s)


FIGURES["c3_corrige"] = f_c3()

FIGURES["c4_corrige"] = tz(*(_rencontre(27, 45, r"navette A", r"navette B", 135, .035) + [
    r"\node[anchor=north west,text=otGreenDark] at (-1.6,-.55) {$135 = 27 \times 5 = 45 \times 3$ : $2$ h $15$ min};"]))
DONNEES["c4"] = {"periodes": (27, 45), "fin": 135}


def f_c5():
    s, y = exposants((.85, 2.45, 3.6, 4.75, 5.9), 6.3, (2, 3, 5, 7),
                     [(r"$A$", (4, 2, 1, 0), "otNavy"), (r"$B$", (3, 1, 2, 1), ORANGE),
                      (r"diviseur", (3, 1, 1, 0), "otGreenDark"), (r"multiple", (4, 2, 2, 1), "otGreenDark")])
    s.append(notes(0, y - .1, [(r"diviseur : plus petits exposants", "noteG"), (r"$2^3 \times 3 \times 5$", "noteV"),
                               (r"multiple : plus grands exposants", "noteG"), (r"$2^4 \times 3^2 \times 5^2 \times 7$", "noteV")], dy=.5))
    DONNEES["c5"] = {"A": (4, 2, 1, 0), "B": (3, 1, 2, 1)}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()
