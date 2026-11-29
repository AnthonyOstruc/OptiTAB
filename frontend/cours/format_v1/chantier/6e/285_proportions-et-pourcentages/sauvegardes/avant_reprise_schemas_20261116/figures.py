# -*- coding: utf-8 -*-
"""Figures de la notion 285 (6e : proportions et pourcentages), style des livres.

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



def etiquette(x, y, txt, ancre="east", coul="otInk"):
    return r"\node[anchor=%s,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (ancre, coul, f(x), f(y), txt)


def grille100(x0, y0, n, cote=0.3, coul=BLEU):
    """Carré de 100 cases ; n cases coloriées (ligne par ligne, en partant du haut)."""
    s = []
    k = 0
    for j in range(10):
        for i in range(10):
            c = coul if k < n else "white"
            k += 1
            y = y0 + (9 - j) * cote
            s.append(r"\filldraw[fill=%s,draw=otNavy!45,line width=.35pt] (%s,%s) rectangle (%s,%s);" % (
                c, f(x0 + i * cote), f(y), f(x0 + (i + 1) * cote), f(y + cote)))
    s.append(r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x0 + 10 * cote), f(y0 + 10 * cote)))
    return "\n".join(s)


PAL = ["otNavy!45", "otOrange!55", "otGreen!55", "otMuted!40", "otRed!35"]


def bande100(parts, W=8.0, H=0.95, y=0.0, x0=0.0):
    """Bande représentant 100 % ; parts = [(pourcentage, nom)]."""
    s = []
    x = x0
    for i, (pc, nom) in enumerate(parts):
        w = W * pc / 100
        s.append(r"\filldraw[fill=%s,draw=white,line width=1.2pt] (%s,%s) rectangle (%s,%s);" % (
            PAL[i % len(PAL)], f(x), f(y), f(x + w), f(y + H)))
        s.append(r"\node[text=otInk,font=\otMedium\fontsize{8}{9}\selectfont,align=center] at (%s,%s) {%s\\$%s\,\%%$};" % (
            f(x + w / 2), f(y + H / 2), nom, f(pc).replace(".", "{,}")))
        x += w
    s.append(r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y), f(x0 + W), f(y + H)))
    return "\n".join(s)


# ====================================================================== COURS
def cours_grille():
    s = [grille100(0, 0, 35)]
    s.append(etiquette(3.3, 1.5, r"$35$ cases sur $100$ : $\dfrac{35}{100} = 35\,\%$", "west"))
    return tikz(s)


FIGURES["cours_grille"] = cours_grille()


def cours_reperes():
    W = 8.0
    s = [r"\draw[otNavy,line width=.8pt,fill=otSky] (0,0) rectangle (%s,.5);" % f(W)]
    for pc, frac in ((10, r"\dfrac{1}{10}"), (25, r"\dfrac{1}{4}"), (50, r"\dfrac{1}{2}"), (75, r"\dfrac{3}{4}"), (100, "1")):
        x = W * pc / 100
        s.append(r"\draw[otNavy,line width=.8pt] (%s,-.12) -- (%s,.62);" % (f(x), f(x)))
        s.append(r"\node[anchor=south,text=otInk] at (%s,.68) {$%d\,\%%$};" % (f(x), pc))
        s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.18) {$%s$};" % (f(x), frac))
    s.append(r"\node[anchor=north,text=otInk] at (0,-.18) {$0$};")
    s.append(r"\node[anchor=south,text=otInk] at (0,.68) {$0\,\%$};")
    return tikz(s)


FIGURES["cours_reperes"] = cours_reperes()


def cours_appliquer():
    W = 8.0
    s = [barre(0, 0, W, H, 10, [VERT] * 2)]
    for i in range(10):
        s.append(r"\node[text=otInk,font=\otMedium\fontsize{7.5}{8}\selectfont] at (%s,%s) {$4{,}5$};" % (f(W / 20 + i * W / 10), f(H / 2)))
    s.append(accolade_dessus(0, W, H, r"$45$ € $= 100\,\%$"))
    s.append(accolade_dessous(0, W / 5, 0, r"$20\,\% = 9$ €", coul=VERTF, style="accolV"))
    return tikz(s)


H = 0.55
FIGURES["cours_appliquer"] = cours_appliquer()
TOLERE["cours_appliquer"] = "« 4,5 » écrit au centre de chaque part (aplat clair), loin des traits de séparation"


# ====================================================================== EXERCICES
def ex3315_corrige():
    s = []
    for i, (n, t) in enumerate(((50, r"$50\,\% = \dfrac{1}{2}$"), (25, r"$25\,\% = \dfrac{1}{4}$"), (10, r"$10\,\% = \dfrac{1}{10}$"))):
        x = i * 3.3
        s.append(grille100(x, 0, n, cote=0.22, coul=VERT))
        s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.15) {%s};" % (f(x + 1.1), t))
    return tikz(s)


FIGURES["ex3315_corrige"] = ex3315_corrige()

ENQUETE14 = [(45, "voiture"), (25, "bus"), (15, "vélo"), (15, "à pied")]


def ex3314_corrige():
    return tikz([bande100(ENQUETE14)])


FIGURES["ex3314_corrige"] = ex3314_corrige()
TOLERE["ex3314_corrige"] = "noms et pourcentages écrits au centre des parts colorées (aplats clairs) de la bande"

CLUBS = [("club A", 18, 40), ("club B", 14, 28), ("club C", 33, 60)]


def ex3322_corrige():
    s = []
    W = 6.0
    for i, (nom, a, b) in enumerate(CLUBS):
        y = -i * 0.8
        pc = 100 * a / b
        s.append(r"\filldraw[fill=white,draw=otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y), f(W), f(y + .5)))
        s.append(r"\fill[%s] (0,%s) rectangle (%s,%s);" % (VERT, f(y), f(W * pc / 100), f(y + .5)))
        s.append(r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y), f(W), f(y + .5)))
        s.append(etiquette(-.15, y + .25, nom))
        s.append(etiquette(W + .15, y + .25, r"\textcolor{otGreenDark}{$%d\,\%%$}" % round(pc), "west"))
    s.append(r"\draw[otOrange!85!black,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (f(W / 2), f(-1.75), f(W / 2), f(.65)))
    s.append(r"\node[anchor=south,text=otOrange!85!black] at (%s,.68) {\small $50\,\%%$};" % f(W / 2))
    return tikz(s)


FIGURES["ex3322_corrige"] = ex3322_corrige()

LECTEURS = [("6e A", 15, 20), ("6e B", 18, 30), ("les deux classes", 33, 50)]


def ex3323_corrige():
    s = []
    for i, (nom, a, b) in enumerate(LECTEURS):
        y = -i * 1.3
        s.append(r"\node[anchor=west,text=otInk] at (0,%s) {%s : $%d$ lecteurs sur $%d$};" % (f(y + .55), nom, a, b))
        s.append(grille100(0, y - 0.9, round(100 * a / b), cote=0.12, coul=VERT if i == 2 else BLEU) if False else "")
        W = 7.0
        pc = 100 * a / b
        s.append(r"\fill[%s] (0,%s) rectangle (%s,%s);" % (VERT if i == 2 else BLEU, f(y - .05), f(W * pc / 100), f(y + .3)))
        s.append(r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y - .05), f(W), f(y + .3)))
        s.append(etiquette(W + .15, y + .125, r"$%d\,\%%$" % round(pc), "west", "otGreenDark" if i == 2 else "otInk"))
    return tikz(s)


FIGURES["ex3323_corrige"] = ex3323_corrige()

DECHETS24 = [(35, "papier"), (20, "plastique"), (15, "verre"), (30, "ordures")]


def ex3324_corrige():
    return tikz([bande100(DECHETS24)])


FIGURES["ex3324_corrige"] = ex3324_corrige()
TOLERE["ex3324_corrige"] = "noms et pourcentages écrits au centre des parts colorées (aplats clairs) de la bande"
DONNEES.update(ENQUETE14=ENQUETE14, CLUBS=CLUBS, LECTEURS=LECTEURS, DECHETS24=DECHETS24)
