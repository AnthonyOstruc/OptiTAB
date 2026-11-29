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
