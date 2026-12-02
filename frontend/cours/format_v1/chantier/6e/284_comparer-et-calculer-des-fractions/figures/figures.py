# -*- coding: utf-8 -*-
"""Figures de la notion 284 (6e : comparer et calculer des fractions), style des livres.

Bandes partagées et demi-droites graduées (outils repris de la notion 132). Convention :
énoncé = figure seule ; corrigé = parts, points et valeurs de la réponse en vert.
Toutes les valeurs écrites sont recontrôlées dans verif_284.py (fractions exactes).
"""
from fractions import Fraction as Fr

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={otMuted,line width=.5pt},
  gradF/.style={otMuted,line width=.8pt},
  gradTexte/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=north,inner sep=1pt},
  part/.style={draw=otNavy,line width=.7pt},
  accol/.style={otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}},
  accolV/.style={otGreenDark,line width=.6pt,decorate,decoration={brace,amplitude=4pt}},
  chiffre/.style={anchor=base,inner sep=0pt,text=otInk},
  titreFig/.style={text=otNavy,font=\bfseries,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
}
"""


def f(v):
    return ("%.4f" % float(v)).rstrip("0").rstrip(".")


BLEU = "otNavy!28"
VERT = "otGreen!55"
VERTF = "otGreenDark"
ORF = "otOrange!85!black"
MUET = "otMuted!75"


def tikz(lignes):
    return "\n".join([r"\begin{tikzpicture}"] + lignes + [r"\end{tikzpicture}"])


def fr(a, b):
    return r"$\dfrac{%d}{%d}$" % (a, b)


# ================================================================== outils
def disque(cx, cy, r, couleurs):
    """Disque partagé en len(couleurs) secteurs égaux (sens horaire depuis le haut)."""
    n = len(couleurs)
    s = []
    for i, c in enumerate(couleurs):
        a0 = 90 - 360 * i / n
        a1 = 90 - 360 * (i + 1) / n
        s.append(r"\filldraw[fill=%s,part] (%s,%s) -- ++(%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;"
                 % (c or "white", f(cx), f(cy), f(a0), f(r), f(a0), f(a1), f(r)))
    return "\n".join(s)


def barre(x, y, w, h, n, couleurs, trait="part"):
    """Barre de n parts égales ; couleurs : liste (None = blanc)."""
    s = []
    d = w / n
    for i in range(n):
        c = couleurs[i] if i < len(couleurs) and couleurs[i] else "white"
        s.append(r"\filldraw[fill=%s,%s] (%s,%s) rectangle (%s,%s);" % (c, trait, f(x + i * d), f(y), f(x + (i + 1) * d), f(y + h)))
    return "\n".join(s)


def grille(x, y, nc, nl, cote, colories):
    """Rectangle de nl lignes et nc colonnes ; colories = nombre de cases coloriées (ligne du haut d'abord)."""
    s = []
    k = 0
    for j in range(nl):
        for i in range(nc):
            c = BLEU if k < colories else "white"
            k += 1
            y0 = y + (nl - 1 - j) * cote
            s.append(r"\filldraw[fill=%s,part] (%s,%s) rectangle (%s,%s);" % (c, f(x + i * cote), f(y0), f(x + (i + 1) * cote), f(y0 + cote)))
    return "\n".join(s)


def accolade_dessous(x0, x1, y, texte, coul="otInk", dy=.12, style="accol"):
    return (r"\draw[%s] (%s,%s) -- (%s,%s);" % (style, f(x1), f(y - dy), f(x0), f(y - dy))
            + "\n" + r"\node[anchor=north,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y - dy - .2), texte))


def accolade_dessus(x0, x1, y, texte, coul="otInk", dy=.12, style="accol"):
    return (r"\draw[%s] (%s,%s) -- (%s,%s);" % (style, f(x0), f(y + dy), f(x1), f(y + dy))
            + "\n" + r"\node[anchor=south,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y + dy + .2), texte))


def point(x, y=0, coul="otNavy"):
    return r"\fill[%s] (%s,%s) circle (2.4pt);" % (coul, f(x), f(y))


def droite(den, kmax, U, pts, entiers, y=0.0, prolonge=.5):
    """Demi-droite graduée de 0 à kmax/den, unité U cm partagée en den.

    pts = [(k, texte_dessus, texte_dessous, couleur)] : point d'abscisse k/den.
    entiers = valeurs entières à écrire sous l'axe.
    """
    X = lambda k: U * k / den
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(-.3), f(y), f(X(kmax) + prolonge), f(y))]
    for k in range(kmax + 1):
        if k % den == 0:
            s.append(r"\draw[gradF] (%s,%s) -- (%s,%s);" % (f(X(k)), f(y - .13), f(X(k)), f(y + .13)))
        else:
            s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(k)), f(y - .08), f(X(k)), f(y + .08)))
    for e in entiers:
        s.append(r"\node[gradTexte] at (%s,%s) {$%d$};" % (f(X(e * den)), f(y - .2), e))
    for k, haut_txt, bas_txt, c in pts:
        s.append(point(X(k), y, c))
        if haut_txt:
            s.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,%s) {%s};" % (c, f(X(k)), f(y + .2), haut_txt))
        if bas_txt:
            s.append(r"\node[anchor=north,text=%s,inner sep=1pt,align=center] at (%s,%s) {%s};" % (c, f(X(k)), f(y - .2), bas_txt))
    return "\n".join(s)



FIGURES = {}
TOLERE = {}
DONNEES = {}


def etiquette(x, y, txt, ancre="east", coul="otInk"):
    return r"\node[anchor=%s,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (ancre, coul, f(x), f(y), txt)


W = 6.0    # longueur de la bande unité (cm)
H = 0.55


# ====================================================================== COURS
def cours_egales():
    s = [barre(0, 1.0, W, H, 4, [BLEU] * 3), etiquette(-.15, 1.0 + H / 2, fr(3, 4)),
         barre(0, 0, W, H, 8, [VERT] * 6), etiquette(-.15, H / 2, fr(6, 8))]
    s.append(r"\draw[otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (
        f(W * 3 / 4), f(-.2), f(W * 3 / 4), f(1.0 + H + .2)))
    return tikz(s)


FIGURES["cours_egales"] = cours_egales()


def cours_droite():
    pts = [(3, fr(3, 4), None, "otNavy"), (5, fr(5, 4), None, "otNavy"), (7, fr(7, 4), None, "otNavy")]
    return tikz([droite(4, 9, 3.2, pts, [0, 1, 2])])


FIGURES["cours_droite"] = cours_droite()


def cours_addition():
    s = [barre(0, 0, W, H, 6, [BLEU] * 4 + [VERT])]
    s.append(accolade_dessus(0, W * 4 / 6, H, fr(2, 3) + r" $=$ " + fr(4, 6)))
    s.append(accolade_dessus(W * 4 / 6, W * 5 / 6, H, fr(1, 6), coul=VERTF, style="accolV"))
    s.append(accolade_dessous(0, W * 5 / 6, 0, fr(5, 6), coul=VERTF, style="accolV"))
    return tikz(s)


FIGURES["cours_addition"] = cours_addition()


def cours_fraction_de():
    s = []
    u = 0.42
    for g in range(4):
        for i in range(3):
            x = g * (3 * u + 0.35) + i * u
            c = "otNavy!70" if g < 3 else "otMuted!35"
            s.append(r"\fill[%s] (%s,%s) circle (%s);" % (c, f(x + u / 2), f(0.3), f(u * 0.38)))
        x0 = g * (3 * u + 0.35)
        s.append(r"\draw[otMuted,line width=.6pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (
            f(x0 - .06), f(-.02), f(x0 + 3 * u + .06), f(.62)))
    s.append(accolade_dessous(0, 3 * (3 * u + 0.35) - .35, -.02, r"$3$ groupes sur $4$ : $9$ œufs", coul=VERTF, style="accolV"))
    return tikz(s)


FIGURES["cours_fraction_de"] = cours_fraction_de()


# ====================================================================== EXERCICES
def ex3294_corrige():
    s = [barre(0, 1.0, W, H, 3, [VERT] * 2), etiquette(-.15, 1.0 + H / 2, fr(2, 3)),
         barre(0, 0, W, H, 12, [VERT] * 8), etiquette(-.15, H / 2, fr(8, 12))]
    s.append(r"\draw[otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (
        f(W * 2 / 3), f(-.2), f(W * 2 / 3), f(1.0 + H + .2)))
    return tikz(s)


FIGURES["ex3294_corrige"] = ex3294_corrige()


def ex3293_corrige():
    s = [barre(0, 0, W, H, 4, [VERT] * 3)]
    for i in range(4):
        s.append(r"\node[text=otInk] at (%s,%s) {$15$ L};" % (f(W / 8 + i * W / 4), f(H / 2)))
    s.append(accolade_dessous(0, W * 3 / 4, 0, r"$\dfrac{3}{4}$ de $60$ L $= 45$ L", coul=VERTF, style="accolV"))
    s.append(accolade_dessus(0, W, H, r"$60$ L"))
    return tikz(s)


FIGURES["ex3293_corrige"] = ex3293_corrige()
TOLERE["ex3293_corrige"] = "« 15 L » écrit au centre de chaque part colorée (aplat clair), loin des traits de séparation"


def ex3299_corrige():
    s = [barre(0, 1.0, W, H, 2, [BLEU]), etiquette(-.15, 1.0 + H / 2, fr(1, 2)),
         barre(0, 0.25, W, H, 4, [None, None, VERT]), etiquette(-.15, .25 + H / 2, fr(1, 4))]
    s.append(barre(0, -.9, W, H, 4, [BLEU, BLEU, VERT]))
    s.append(etiquette(-.15, -.9 + H / 2, vert_txt(fr(3, 4))))
    return tikz(s)


def vert_txt(t):
    return r"\textcolor{otGreenDark}{%s}" % t


FIGURES["ex3299_corrige"] = ex3299_corrige()


def ex3301_corrige():
    pts = [(5, fr(5, 4), None, VERTF), (6, None, r"$1 + \dfrac{1}{2}$", VERTF), (7, fr(7, 4), None, VERTF),
           (9, None, r"$2 + \dfrac{1}{4}$", VERTF), (11, fr(11, 4), None, VERTF)]
    return tikz([droite(4, 12, 2.4, pts, [0, 1, 2, 3])])


FIGURES["ex3301_corrige"] = ex3301_corrige()


ARROSAGE = [(3, "lundi", "otNavy!45"), (2, "mardi", "otOrange!55"), (1, "mercredi", "otGreen!55")]


def ex3295_corrige():
    coul = []
    for n, _, c in ARROSAGE:
        coul += [c] * n
    s = [barre(0, 0, W, H, 8, coul)]
    x = 0
    for n, j, c in ARROSAGE:
        s.append(accolade_dessus(x, x + n * W / 8, H, r"\small %s" % j))
        x += n * W / 8
    s.append(accolade_dessous(0, W * 6 / 8, 0, fr(6, 8) + r" $=$ " + fr(3, 4), coul=VERTF, style="accolV"))
    s.append(accolade_dessous(W * 6 / 8, W, 0, r"reste " + fr(1, 4), coul=VERTF, style="accolV"))
    return tikz(s)


FIGURES["ex3295_corrige"] = ex3295_corrige()


def ex3300_corrige():
    pts = [(4, fr(1, 2), None, "otNavy"), (5, None, fr(5, 8), VERTF), (6, fr(3, 4), None, "otNavy")]
    return tikz([droite(8, 9, 6.4, pts, [0, 1])])


FIGURES["ex3300_corrige"] = ex3300_corrige()


def ex3312_corrige():
    s = [barre(0, 0, W, H, 6, [BLEU] * 3 + [VERT] + [None] * 2)]
    s.append(accolade_dessus(0, W / 2, H, r"matin : " + fr(1, 2)))
    s.append(accolade_dessus(W / 2, W * 4 / 6, H, fr(1, 6), coul=VERTF, style="accolV"))
    s.append(accolade_dessous(W * 4 / 6, W, 0, r"reste " + fr(2, 6) + r" $=$ " + fr(1, 3), coul=VERTF, style="accolV"))
    return tikz(s)


FIGURES["ex3312_corrige"] = ex3312_corrige()


# ------------------------------------------------------------------ reprise des schémas (17/11)
ORL = "otOrange!35"


def cours_randonnee():
    s = [barre(0, 0, W, H, 4, [BLEU, BLEU, VERT, None])]
    s.append(accolade_dessus(0, W / 2, H, r"matin : " + fr(1, 2)))
    s.append(accolade_dessus(W / 2, 3 * W / 4, H, fr(1, 4), coul=VERTF, style="accolV"))
    s.append(accolade_dessous(0, 3 * W / 4, 0, r"parcouru : " + fr(3, 4), coul=VERTF, style="accolV"))
    s.append(accolade_dessous(3 * W / 4, W, 0, r"reste " + fr(1, 4) + r"\\$= 3$ km", coul=ORF))
    s.append(etiquette(-.15, H / 2, r"$12$ km"))
    return tikz(s)


def cours_demi_tiers():
    s = [barre(0, 1.1, W, H, 2, [BLEU]), etiquette(-.15, 1.1 + H / 2, fr(1, 2)),
         barre(0, .35, W, H, 3, [VERT]), etiquette(-.15, .35 + H / 2, fr(1, 3)),
         barre(0, -.6, W, H, 6, [BLEU] * 3 + [VERT] * 2), etiquette(-.15, -.6 + H / 2, r"en sixièmes")]
    s.append(accolade_dessous(0, W * 5 / 6, -.6, fr(3, 6) + r" $+$ " + fr(2, 6) + r" $=$ " + fr(5, 6), coul=VERTF, style="accolV"))
    return tikz(s)


def ex3296_q5():
    pts = [(7, fr(7, 12), None, VERTF), (8, None, fr(2, 3) + r"\\$=$" + fr(8, 12), VERTF),
           (9, fr(3, 4) + r"$=$" + fr(9, 12), None, VERTF), (10, None, fr(5, 6) + r"\\$=$" + fr(10, 12), VERTF)]
    s = [droite(12, 12, 7.2, pts, [0, 1])]
    s.append(r"\node[anchor=north,text=otGreenDark] at (3.6,-1.65) {$\dfrac{7}{12} < \dfrac{2}{3} < \dfrac{3}{4} < \dfrac{5}{6}$};")
    return tikz(s)


def ex3306_q2():
    w = 3.6
    s = [barre(0, 0, w, H, 5, [VERT, VERT, BLEU, BLEU, ORL]), barre(w, 0, w, H, 5, [ORL])]
    s.append(etiquette(-.15, H / 2, r"$1$ unité"))
    s.append(accolade_dessus(0, 2 * w / 5, H, fr(2, 5), coul=VERTF, style="accolV"))
    s.append(accolade_dessus(2 * w / 5, 4 * w / 5, H, fr(2, 5)))
    s.append(accolade_dessus(4 * w / 5, 6 * w / 5, H, fr(2, 5), coul=ORF))
    s.append(accolade_dessous(0, 6 * w / 5, 0, r"$3 \times \dfrac{2}{5} = \dfrac{6}{5}$ : six cinquièmes", coul=VERTF, style="accolV"))
    return tikz(s)


def ex3297_q1():
    s = [barre(0, 0, W, H, 10, [BLEU] * 4 + [VERT] * 3 + [ORL] * 3)]
    s.append(accolade_dessus(0, 4 * W / 10, H, r"A : " + fr(2, 5) + r" $=$ " + fr(4, 10)))
    s.append(accolade_dessus(4 * W / 10, 7 * W / 10, H, r"B : " + fr(3, 10), coul=VERTF, style="accolV"))
    s.append(accolade_dessus(7 * W / 10, W, H, r"C : " + fr(3, 10), coul=ORF))
    s.append(accolade_dessous(0, W, 0, r"tout : $500$ L ; C reçoit $1 - \dfrac{4}{10} - \dfrac{3}{10} = \dfrac{3}{10}$", coul=VERTF, style="accolV"))
    return tikz(s)


FIGURES["cours_randonnee"] = cours_randonnee()
FIGURES["cours_demi_tiers"] = cours_demi_tiers()
FIGURES["ex3296_q5_corrige"] = ex3296_q5()
FIGURES["ex3306_q2_corrige"] = ex3306_q2()
FIGURES["ex3297_q1_corrige"] = ex3297_q1()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def bandes(lignes, note=None, w=W, unites=1):
    """lignes : (num, den, étiquette, couleur) ; bandes de même unité (unites unités côte à côte)."""
    s = []
    for i, (a, b, et, c) in enumerate(lignes):
        y = -i * (H + .35)
        for u in range(unites):
            pleins = max(0, min(b, a - u * b))
            s.append(barre(u * w, y, w, H, b, [c] * pleins))
        s.append(etiquette(-.15, y + H / 2, et))
    if unites > 1:
        s.append(r"\draw[otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (f(w), f(.15 + H), f(w), f(-(len(lignes) - 1) * (H + .35) - .15)))
    if note:
        s.append(r"\node[anchor=north west,text=otGreenDark,align=left] at (0,%s) {%s};" % (f(-(len(lignes) - 1) * (H + .35) - .3), note))
    return tikz(s)


def part_quantite(n, k, val, tout, note, w=W):
    s = [barre(0, 0, w, H, n, ["otGreen!22"] * k)]
    for i in range(n):
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % ("otGreenDark" if i < k else "otNavy", f((i + .5) * w / n), f(H / 2), val))
    s.append(accolade_dessus(0, w, H, tout))
    s.append(accolade_dessous(0, k * w / n, 0, note, coul=VERTF, style="accolV"))
    return tikz(s)


FIGURES["ex3294_q5_corrige"] = bandes([(3, 5, fr(3, 5), BLEU), (5, 7, fr(5, 7), ORL)],
                                      r"ajouter $2$ en haut et en bas : $\dfrac{3}{5}$ devient $\dfrac{5}{7}$, ce n'est pas la même longueur")
FIGURES["ex3296_q2_corrige"] = bandes([(3, 5, fr(3, 5), VERT), (3, 8, fr(3, 8), BLEU)], r"même nombre de parts, mais les cinquièmes sont plus grands : $\dfrac{3}{5} > \dfrac{3}{8}$")
FIGURES["ex3296_q3_corrige"] = bandes([(7, 6, fr(7, 6), VERT), (9, 10, fr(9, 10), BLEU)],
                                      r"pointillés : l'unité ; $\dfrac{7}{6}$ la dépasse, $\dfrac{9}{10}$ ne l'atteint pas", w=4.2, unites=2)
FIGURES["ex3293_q3_corrige"] = part_quantite(5, 2, r"12\text{ L}", r"réservoir : $60$ L, $5$ parts de $12$ L", r"$\dfrac{2}{5}$ : $2 \times 12 = 24$ L")
FIGURES["ex3293_q5_corrige"] = part_quantite(6, 5, r"10\text{ L}", r"réservoir : $60$ L, $6$ parts de $10$ L", r"$50$ L $= 5$ parts : $\dfrac{5}{6}$")
FIGURES["ex3299_q3_corrige"] = bandes([(5, 6, fr(5, 6), BLEU), (2, 6, fr(1, 3) + r"$=$" + fr(2, 6), ORL), (3, 6, r"reste", VERT)],
                                      r"$\dfrac{5}{6} - \dfrac{2}{6} = \dfrac{3}{6} = \dfrac{1}{2}$")
FIGURES["ex3299_q4_corrige"] = bandes([(6, 8, fr(3, 4) + r"$=$" + fr(6, 8), BLEU), (3, 8, fr(3, 8), ORL), (9, 8, r"somme", VERT)],
                                      r"$\dfrac{6}{8} + \dfrac{3}{8} = \dfrac{9}{8} = 1 + \dfrac{1}{8}$ : plus d'une unité", w=4.0, unites=2)
FIGURES["ex3306_q3_corrige"] = part_quantite(3, 2, "4", r"$12$, partagé en $3$ parts de $4$", r"$\dfrac{2}{3}$ de $12$ : $2 \times 4 = 8$")
FIGURES["ex3297_q4_corrige"] = tikz([barre(0, 0, W, H, 10, [BLEU] * 6 + [VERT] * 3 + [ORL] * 1),
                                     accolade_dessus(0, 6 * W / 10, H, r"A : $300$ L ($\dfrac{6}{10}$)"),
                                     accolade_dessus(6 * W / 10, 9 * W / 10, H, r"B : $\dfrac{3}{10}$", coul=VERTF, style="accolV"),
                                     accolade_dessous(9 * W / 10, W, 0, r"C : $\dfrac{1}{10}$\\$= 50$ L", coul=ORF)])
FIGURES["ex3300_q1_corrige"] = tikz([droite(5, 20, 1.5, [(17, fr(17, 5), r"$3 + \dfrac{2}{5}$", VERTF)], [0, 1, 2, 3, 4])])
FIGURES["ex3300_q4_corrige"] = tikz([droite(16, 16, 9.6, [(8, fr(8, 16), None, "otNavy"), (9, None, fr(9, 16), VERTF), (10, fr(10, 16), None, "otNavy")], [0, 1]),
                                     r"\node[anchor=north,text=otGreenDark] at (4.8,-1.2) {en seizièmes : $\dfrac{8}{16} < \dfrac{9}{16} < \dfrac{10}{16}$};"])
FIGURES["ex3312_q3_corrige"] = tikz([barre(0, 0, W, H, 6, [BLEU] * 3 + [VERT] + [None] * 2),
                                     accolade_dessus(0, 3 * W / 6, H, r"matin : $9$ km"),
                                     accolade_dessus(3 * W / 6, 4 * W / 6, H, r"$3$ km", coul=VERTF, style="accolV"),
                                     accolade_dessus(4 * W / 6, W, H, r"reste $6$ km", coul=ORF),
                                     accolade_dessous(0, W, 0, r"$18$ km en $6$ parts de $3$ km", coul=VERTF, style="accolV")])


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
