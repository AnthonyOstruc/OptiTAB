# -*- coding: utf-8 -*-
"""Figures de la notion 251 (4e : fractions et nombres premiers), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Barres et disques partagés, modèles d'aire, droites graduées, arbres de
décomposition, cribles, frise, schémas de partage. Éléments de réponse en
vert foncé dans les corrigés.
"""
from sympy import isprime

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={otMuted,line width=.5pt},
  gradTexte/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=north,inner sep=1pt},
  part/.style={draw=otNavy,line width=.7pt},
  accol/.style={otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}},
  noeudC/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,
    minimum width=1.05cm,minimum height=.62cm,inner sep=2pt,text=otNavy,font=\bfseries},
  noeudP/.style={draw=otOrange!85!black,fill=otOrange!16,line width=.8pt,rounded corners=3pt,
    minimum width=.7cm,minimum height=.62cm,inner sep=2pt,text=otInk,font=\bfseries},
  noeudV/.style={draw=otGreenDark,fill=otGreen!16,line width=.9pt,rounded corners=3pt,
    minimum width=1.05cm,minimum height=.62cm,inner sep=2pt,text=otGreenDark,font=\bfseries},
  noeudQ/.style={draw=otMuted,dash pattern=on 2.5pt off 1.5pt,fill=white,line width=.7pt,rounded corners=3pt,
    minimum width=1.05cm,minimum height=.62cm,inner sep=2pt,text=otMuted},
  branche/.style={otMuted,line width=.7pt},
}
"""


def f(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


BLEU = "otNavy!28"
VERT = "otGreen!55"
ORANGE = "otOrange!55"
GRIS = "otMuted!22"
VERTF = "otGreenDark"
ORF = "otOrange!85!black"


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


def accolade_dessous(x0, x1, y, texte, coul="otInk", dy=.12):
    return (r"\draw[accol] (%s,%s) -- (%s,%s);" % (f(x1), f(y - dy), f(x0), f(y - dy))
            + "\n" + r"\node[anchor=north,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y - dy - .2), texte))


def accolade_dessus(x0, x1, y, texte, coul="otInk", dy=.12):
    return (r"\draw[accol] (%s,%s) -- (%s,%s);" % (f(x0), f(y + dy), f(x1), f(y + dy))
            + "\n" + r"\node[anchor=south,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y + dy + .2), texte))


def accolade_gauche(x, y0, y1, texte, coul="otInk", dx=.15):
    """Accolade verticale à gauche (de y0 en bas à y1 en haut), texte à gauche."""
    return (r"\draw[accol] (%s,%s) -- (%s,%s);" % (f(x - dx), f(y0), f(x - dx), f(y1))
            + "\n" + r"\node[anchor=east,text=%s,align=right] at (%s,%s) {%s};" % (coul, f(x - dx - .22), f((y0 + y1) / 2), texte))


def axe(x0, x1, y=0.0, ticks=(), labels=None):
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(x0), f(y), f(x1), f(y))]
    for t in ticks:
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(t), f(y - .08), f(t), f(y + .08)))
    for t, txt in (labels or {}).items():
        s.append(r"\node[gradTexte] at (%s,%s) {%s};" % (f(t), f(y - .2), txt))
    return "\n".join(s)


def point(x, y=0, coul="otNavy"):
    return r"\fill[%s] (%s,%s) circle (2.4pt);" % (coul, f(x), f(y))


def tikz(lignes):
    return "\n".join([r"\begin{tikzpicture}"] + lignes + [r"\end{tikzpicture}"])


FIGURES = {}


# ================================================================== crible
def crible(nmax, mode, c=0.8):
    """mode : 'cours' (premiers sur fond bleu), 'enonce' (sans marquage), 'corrige' (premiers en vert)."""
    L = []
    lignes = (nmax + 9) // 10
    for n in range(1, nmax + 1):
        r, k = divmod(n - 1, 10)
        x0, y0 = k * c, -(r + 1) * c
        if isprime(n) and mode != "enonce":
            fond = "otSky" if mode == "cours" else "otGreen!22"
            L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f(x0), f(y0), f(x0 + c), f(y0 + c)))
    L.append(r"\draw[otRule,line width=.6pt] (0,%s) grid[step=%s] (%s,0);" % (f(-lignes * c), f(c), f(10 * c)))
    if mode != "enonce":
        bord = "otNavy" if mode == "cours" else VERTF
        for n in range(1, nmax + 1):
            if isprime(n):
                r, k = divmod(n - 1, 10)
                L.append(r"\draw[%s,line width=.9pt] (%s,%s) rectangle (%s,%s);"
                         % (bord, f(k * c), f(-(r + 1) * c), f((k + 1) * c), f(-r * c)))
    for n in range(1, nmax + 1):
        r, k = divmod(n - 1, 10)
        x, y = (k + .5) * c, -(r + .5) * c
        if mode == "enonce":
            L.append(r"\node[text=otInk,font=\otRegular\fontsize{10}{12}\selectfont] at (%s,%s) {%d};" % (f(x), f(y), n))
        elif isprime(n):
            coul = "otNavy" if mode == "cours" else VERTF
            L.append(r"\node[text=%s,font=\otMedium\bfseries\fontsize{10.5}{12}\selectfont] at (%s,%s) {%d};" % (coul, f(x), f(y), n))
        else:
            L.append(r"\node[text=otMuted!70,font=\otRegular\fontsize{10}{12}\selectfont] at (%s,%s) {%d};" % (f(x), f(y), n))
    if mode != "enonce":
        nb = sum(1 for n in range(2, nmax + 1) if isprime(n))
        fond = "otSky" if mode == "cours" else "otGreen!22"
        bord = "otNavy" if mode == "cours" else VERTF
        yl = -lignes * c - .55
        L.append(r"\fill[%s] (0,%s) rectangle (.4,%s);" % (fond, f(yl - .2), f(yl + .2)))
        L.append(r"\draw[%s,line width=.9pt] (0,%s) rectangle (.4,%s);" % (bord, f(yl - .2), f(yl + .2)))
        coul = "otInk" if mode == "cours" else VERTF
        L.append(r"\node[anchor=west,text=%s] at (.55,%s) {nombre premier : il y en a $%d$ inférieurs à $%d$};"
                 % (coul, f(yl), nb, nmax))
    return tikz(L)


FIGURES["crible_50"] = crible(50, "cours")
FIGURES["crible60_enonce"] = crible(60, "enonce")
FIGURES["crible60_corrige"] = crible(60, "corrige")


# ================================================================== arbres
def arbre(n, etapes, resultat="", connus=None, corrige=False, dx=1.08, dy=.95):
    """etapes = [(p, q), …] : n = p × q, puis q = p' × q'…  Les étapes au-delà de
    `connus` sont masquées (« ? ») dans l'énoncé, en vert dans le corrigé."""
    k = len(etapes)
    connus = k if connus is None else connus
    L = [r"\node[noeudC] (c0) at (%s,0) {%d};" % (f(dx), n)]
    for i, (p, q) in enumerate(etapes, start=1):
        dernier = i == k
        if i <= connus:
            sp, sq = "noeudP", ("noeudP" if dernier else "noeudC")
            tp, tq = str(p), str(q)
        elif corrige:
            # même code que l'arbre (orange = facteur premier) ; réponses en vert
            sp = "noeudP,draw=otGreenDark,text=otGreenDark"
            sq = "noeudP,draw=otGreenDark,text=otGreenDark" if dernier else "noeudC,draw=otGreenDark,text=otGreenDark"
            tp, tq = str(p), str(q)
        else:
            sp, sq = "noeudQ,minimum width=.7cm", ("noeudQ,minimum width=.7cm" if dernier else "noeudQ")
            tp, tq = "?", "?"
        L.append(r"\node[%s] (p%d) at (%s,%s) {%s};" % (sp, i, f((i - 1) * dx), f(-i * dy), tp))
        L.append(r"\node[%s] (c%d) at (%s,%s) {%s};" % (sq, i, f((i + 1) * dx), f(-i * dy), tq))
        L.append(r"\draw[branche] (c%d) -- (p%d); \draw[branche] (c%d) -- (c%d);" % (i - 1, i, i - 1, i))
    L.append(r"\node[noeudP,minimum width=.45cm,minimum height=.38cm] (lg) at (%s,0) {};" % f((k + 1) * dx - 2.6))
    L.append(r"\node[anchor=west,text=otInk] at ($(lg.east)+(.12,0)$) {facteur premier};")
    if resultat:
        coul = VERTF if (corrige or connus == k) else "otInk"
        L.append(r"\node[anchor=west,text=%s,font=\large] at (-.35,%s) {$%s$};" % (coul, f(-k * dy - 1.0), resultat))
    return tikz(L)


FIGURES["arbre_360"] = arbre(360, [(2, 180), (2, 90), (2, 45), (3, 15), (3, 5)],
                             resultat=r"360 = 2^3 \times 3^2 \times 5")
FIGURES["arbre504_enonce"] = arbre(504, [(2, 252), (2, 126), (2, 63), (3, 21), (3, 7)], connus=1)
FIGURES["arbre504_corrige"] = arbre(504, [(2, 252), (2, 126), (2, 63), (3, 21), (3, 7)], connus=1, corrige=True,
                                    resultat=r"504 = 2^3 \times 3^2 \times 7")


# ================================================================== droites graduées
def droite(a, b, den, U, pts, labels, y=0.0, dx=0.0, sous=None):
    """Droite de a/den à b/den ; pts = [(q, texte, couleur, hauteur)] ; sous = {q: texte vert sous l'axe}."""
    X = lambda q: dx + U * (q - a) / den
    s = [axe(X(a) - .35, X(b) + .5, y, [X(k) for k in range(a, b + 1)], labels(X))]
    for q, txt, c, haut in pts:
        s.append(point(X(q), y, c))
        if haut > .3:
            s.append(r"\draw[%s,line width=.4pt] (%s,%s) -- (%s,%s);" % (c, f(X(q)), f(y + .1), f(X(q)), f(y + haut - .05)))
        s.append(r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (c, f(X(q)), f(y + haut), txt))
    for q, txt in (sous or {}).items():
        s.append(r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (VERTF, f(X(q)), f(y - .2), txt))
    return "\n".join(s)


_d1 = droite(-12, 0, 12, 5.4,
             [(-10, r"$-\dfrac{5}{6}$", "otNavy", .2), (-9, r"$-\dfrac{3}{4}$", "otNavy", 1.15)],
             lambda X: {X(-12): "$-1$", X(0): "$0$"})
_d2 = droite(0, 12, 12, 5.4,
             [(8, r"$\dfrac{2}{3}$", "otNavy", .2), (9, r"$\dfrac{3}{4}$", "otNavy", 1.15)],
             lambda X: {X(0): "$0$", X(12): "$1$"}, y=-2.6)
FIGURES["comparer_cours"] = tikz([_d1, _d2])

FIGURES["ranger_corrige"] = tikz([droite(
    12, 20, 24, 23.0,
    [(14, r"$\dfrac{7}{12}$", "otNavy", .2), (15, r"$\dfrac{5}{8}$", "otNavy", .2),
     (16, r"$\dfrac{2}{3}$", "otNavy", .2), (17, r"$\dfrac{17}{24}$", VERTF, .2),
     (18, r"$\dfrac{3}{4}$", "otNavy", .2)],
    lambda X: {X(12): r"$\dfrac{1}{2}$"},
    sous={q: r"$\dfrac{%d}{24}$" % q for q in range(14, 19)})])


# ================================================================== sommes en barres
def somme_barres(lignes, n, w=4.8):
    """lignes : [(étiquette, [couleurs])] ; barres de n parts alignées, étiquettes à gauche."""
    s = []
    for i, (lab, cs) in enumerate(lignes):
        y = -1.0 * i
        s.append(barre(0, y, w, .6, n, cs))
        s.append(r"\node[anchor=east,text=otInk] at (-.2,%s) {%s};" % (f(y + .3), lab))
    return tikz(s)


FIGURES["somme_cours"] = somme_barres([
    (r"$\dfrac{1}{2} = \dfrac{3}{6}$", [BLEU] * 3),
    (r"$\dfrac{1}{3} = \dfrac{2}{6}$", [ORANGE] * 2),
    (r"$\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{5}{6}$", [BLEU] * 3 + [ORANGE] * 2),
], 6)

_s = []
_s.append(barre(0, 0, 4.8, .6, 2, [BLEU]))
_s.append(r"\node[anchor=east,text=otInk] at (-.2,.3) {$\dfrac{1}{2}$};")
_s.append(barre(0, -1, 4.8, .6, 3, [ORANGE]))
_s.append(r"\node[anchor=east,text=otInk] at (-.2,-.7) {$\dfrac{1}{3}$};")
FIGURES["somme_enonce"] = tikz(_s)

FIGURES["somme_corrige"] = somme_barres([
    (r"$\dfrac{1}{2} = \dfrac{3}{6}$", [BLEU] * 3),
    (r"$\dfrac{1}{3} = \dfrac{2}{6}$", [ORANGE] * 2),
    (r"\textcolor{otGreenDark}{$\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{5}{6}$}", [VERT] * 5),
], 6)


# ================================================================== modèles d'aire
def aire(cols, lignes, kc, kl, c=.9, mode="cours"):
    """Rectangle unité cols × lignes ; kc colonnes en bleu ; kl lignes (du bas) de cette partie :
    hachurées (énoncé), en vert (corrigé, cours)."""
    W, H = cols * c, lignes * c
    s = []
    s.append(r"\fill[%s] (0,0) rectangle (%s,%s);" % (BLEU, f(kc * c), f(H)))
    if mode == "enonce":
        s.append(r"\fill[pattern=north east lines,pattern color=otOrange] (0,0) rectangle (%s,%s);" % (f(kc * c), f(kl * c)))
    else:
        s.append(r"\fill[%s] (0,0) rectangle (%s,%s);" % (VERT, f(kc * c), f(kl * c)))
    for i in range(1, cols):
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,0) -- (%s,%s);" % (f(i * c), f(i * c), f(H)))
    for j in range(1, lignes):
        s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(j * c), f(W), f(j * c)))
    if mode == "enonce":
        s.append(r"\draw[%s,line width=1pt] (0,0) rectangle (%s,%s);" % (ORF, f(kc * c), f(kl * c)))
    s.append(r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
    return s, W, H, c


# cours : 2/3 × 4/5 = 8/15
_s, W, H, c = aire(5, 3, 4, 2)
_s.append(accolade_dessus(0, 4 * c, H, r"$\dfrac{4}{5}$ de la largeur", "otNavy"))
_s.append(accolade_gauche(0, 0, 2 * c, r"$\dfrac{2}{3}$", VERTF))
_s.append(r"\node[anchor=north,text=%s] at (%s,-.2) {$8$ cases sur $15$ : $\dfrac{2}{3} \times \dfrac{4}{5} = \dfrac{8}{15}$};"
          % (VERTF, f(W / 2)))
FIGURES["aire_cours"] = tikz(_s)

# exercice 2510 : 2/3 de 3/4
_s, W, H, c = aire(4, 3, 3, 2, mode="enonce")
_s.append(accolade_dessus(0, 3 * c, H, r"$\dfrac{3}{4}$ du rectangle", "otNavy"))
_s.append(accolade_gauche(0, 0, 2 * c, r"$\dfrac{2}{3}$", ORF))
FIGURES["aire_enonce"] = tikz(_s)

_s, W, H, c = aire(4, 3, 3, 2, mode="corrige")
_s.append(accolade_dessus(0, 3 * c, H, r"$\dfrac{3}{4}$ du rectangle", "otNavy"))
_s.append(accolade_gauche(0, 0, 2 * c, r"$\dfrac{2}{3}$", VERTF))
_s.append(r"\node[anchor=north,text=%s] at (%s,-.2) {$6$ cases sur $12$ : $\dfrac{6}{12} = \dfrac{1}{2}$};" % (VERTF, f(W / 2)))
FIGURES["aire_corrige"] = tikz(_s)


# ================================================================== fraction d'une quantité (cours)
_s = []
w = 1.6
_s.append(barre(0, 0, 4 * w, .7, 4, [VERT] * 3))
for i in range(4):
    _s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.1) {$7$};" % f(w * i + w / 2))
_s.append(accolade_dessus(0, 4 * w, .7, r"la classe : $28$ élèves"))
_s.append(accolade_dessous(0, 3 * w, -.5, r"$\dfrac{3}{4}$ de $28$ : $3 \times 7 = 21$ élèves", VERTF))
FIGURES["quantite_cours"] = tikz(_s)


# ================================================================== 2511 : verres de 1/8 L
_s = []
w = .82
_s.append(barre(0, 0, 8 * w, .7, 8, [VERT] * 6))
_s.append(r"\node[anchor=east,text=otInk] at (-.2,.35) {$1$ L};")
for i in range(6):
    _s.append(r"\node[anchor=north,text=%s,inner sep=1pt] at (%s,-.1) {$\dfrac{1}{8}$};" % (VERTF, f(w * i + w / 2)))
_s.append(accolade_dessus(0, 6 * w, .7, r"la bouteille : $\dfrac{3}{4}$ L $= \dfrac{6}{8}$ L", "otNavy"))
_s.append(accolade_dessous(0, 6 * w, -.85, r"$6$ verres de $\dfrac{1}{8}$ L", VERTF))
FIGURES["verres_corrige"] = tikz(_s)


# ================================================================== 2513 : gâteau
_s = []
R = 1.55
cols = [BLEU] * 3 + [ORANGE] * 4 + [GRIS] * 2 + [VERT] * 3
_s.append(disque(0, 0, R, cols))
leg = [(BLEU, r"Léa : $\dfrac{3}{12} = \dfrac{1}{4}$", "otInk"),
       (ORANGE, r"Tom : $\dfrac{4}{12} = \dfrac{1}{3}$", "otInk"),
       (GRIS, r"Inès : $\dfrac{2}{12} = \dfrac{1}{6}$", "otInk"),
       (VERT, r"reste : $\dfrac{3}{12} = \dfrac{1}{4}$", VERTF)]
for i, (cc, t, tc) in enumerate(leg):
    y = 1.3 - .87 * i
    _s.append(r"\filldraw[fill=%s,part] (2.1,%s) rectangle (2.5,%s);" % (cc, f(y - .2), f(y + .2)))
    _s.append(r"\node[anchor=west,text=%s] at (2.65,%s) {%s};" % (tc, f(y), t))
FIGURES["gateau_corrige"] = tikz(_s)


# ================================================================== 2514 : la classe
_s = []
w = 1.6
_s.append(barre(0, 0, 4 * w, .7, 4, [VERT, VERT, BLEU, None]))
for i in range(4):
    _s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.1) {$7$};" % f(w * i + w / 2))
_s.append(r"\node[anchor=east,text=otInk,align=right] at (-.2,.35) {classe :\\$28$ élèves};")
_s.append(accolade_dessus(0, 3 * w, .7, r"demi-pensionnaires : $\dfrac{3}{4}$ de $28 = 21$", "otNavy"))
_s.append(accolade_dessous(0, 2 * w, -.5, r"dessert : $\dfrac{2}{3}$ de $21 = 14$\\soit $\dfrac{1}{2}$ de la classe", VERTF))
_s.append(accolade_dessous(2 * w, 3 * w, -.5, r"sans\\dessert", "otNavy"))
_s.append(accolade_dessous(3 * w, 4 * w, -.5, r"externes", "otMuted"))
FIGURES["classe_corrige"] = tikz(_s)


# ================================================================== 2517 : réservoir
def reservoir(corrige):
    s = []
    L, h = 2.2, .8
    s.append(r"\fill[%s] (0,0) rectangle (%s,%s);" % (BLEU, f(L), f(3 * h)))
    if corrige:
        for j in range(1, 5):
            s.append(r"\draw[%s,line width=.6pt,dash pattern=on 3pt off 2pt] (0,%s) -- (%s,%s);" % (VERTF, f(j * h), f(L), f(j * h)))
        for j in range(5):
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {$12$ L};" % (VERTF, f(L + .25), f(j * h + h / 2)))
        s.append(r"\node[anchor=south,text=%s] at (%s,%s) {capacité : $5 \times 12 = 60$ L};" % (VERTF, f(L / 2), f(5 * h + .15)))
    else:
        for j in range(1, 5):
            s.append(r"\draw[otNavy,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(L - .25), f(j * h), f(L), f(j * h)))
    s.append(r"\draw[otNavy,line width=1.1pt] (0,%s) -- (0,0) -- (%s,0) -- (%s,%s) -- cycle;" % (f(5 * h), f(L), f(L), f(5 * h)))
    s.append(accolade_gauche(0, 0, 3 * h, r"$\dfrac{3}{5}$ :\\$36$ L", "otNavy"))
    return tikz(s)


FIGURES["reservoir_enonce"] = reservoir(False)
FIGURES["reservoir_corrige"] = reservoir(True)


# ================================================================== 2521 : jardin
def jardin(corrige):
    k = .36
    W, H = 18 * k, 12 * k
    s = []
    if not corrige:
        s.append(r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
    else:
        b = W / 8
        zones = ["otOrange!70"] + ["otOrange!28"] * 2 + [BLEU] * 2 + ["otGreen!35"] * 3
        for i, c in enumerate(zones):
            s.append(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (c, f(i * b), f((i + 1) * b), f(H)))
        for i in range(1, 8):
            fort = i in (3, 5)
            s.append(r"\draw[%s,line width=%spt] (%s,0) -- (%s,%s);"
                     % ("otNavy" if fort else "otNavy!40", ".8" if fort else ".4", f(i * b), f(i * b), f(H)))
        s.append(accolade_dessous(0, 3 * b, 0, r"potager\\[5pt]$\dfrac{3}{8}$\\[5pt]$81$ m²", VERTF))
        s.append(accolade_dessous(3 * b, 5 * b, 0, r"fleurs\\[5pt]$\dfrac{1}{4}$\\[5pt]$54$ m²", VERTF))
        s.append(accolade_dessous(5 * b, 8 * b, 0, r"pelouse\\[5pt]$\dfrac{3}{8}$\\[5pt]$81$ m²", VERTF))
        s.append(r"\draw[accol] (0,%s) -- (%s,%s);" % (f(H + .12), f(b), f(H + .12)))
        s.append(r"\node[anchor=south west,text=%s,inner sep=1pt] at (0,%s) {tomates : $\dfrac{1}{8}$ du jardin, $27$ m²};"
                 % (VERTF, f(H + .38)))
    s.append(r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
    s.append(r"\draw[cote] (-.35,0) -- (-.35,%s);" % f(H))
    s.append(r"\node[anchor=east,text=otInk] at (-.45,%s) {$12$ m};" % f(H / 2))
    if not corrige:
        s.append(r"\draw[cote] (0,-.35) -- (%s,-.35);" % f(W))
        s.append(r"\node[anchor=north,text=otInk] at (%s,-.45) {$18$ m};" % f(W / 2))
    return tikz(s)


FIGURES["jardin_enonce"] = jardin(False)
FIGURES["jardin_corrige"] = jardin(True)


# ================================================================== 2522 : chameaux
_s = []
pas, gap, r = .39, .36, .16
groupes = [(9, "otNavy!70", r"aîné\\$9$", "otNavy"),
           (6, "otOrange", r"2\textsuperscript{e} fils\\$6$", ORF),
           (2, "otGreen", r"3\textsuperscript{e} fils\\$2$", VERTF)]
x = 0.0
for nb, coul, lab, tc in groupes:
    x0 = x
    for i in range(nb):
        _s.append(r"\fill[%s] (%s,0) circle (%spt);" % (coul, f(x), f(r * 28.35)))
        x += pas
    x1 = x - pas
    _s.append(accolade_dessous(x0 - r, x1 + r, -r, lab, tc, dy=.1))
    x += gap
_s.append(r"\draw[otMuted,line width=1pt,fill=white] (%s,0) circle (%spt);" % (f(x), f(r * 28.35)))
_s.append(r"\node[anchor=south,text=otMuted,align=center] at (%s,%s) {chameau\\du sage};" % (f(x), f(r + .12)))
_s.append(r"\node[anchor=north west,text=%s,align=left] at (%s,-1.75) {$9 + 6 + 2 = 17$ chameaux distribués :\\le sage reprend le sien.};"
          % (VERTF, f(-r)))
FIGURES["chameaux_corrige"] = tikz(_s)


# ================================================================== 2523 : phares
_s = []
sc, T = .11, 72
yA, yB = 1.0, .5
for t in (0, 36, 72):
    _s.append(r"\draw[%s,line width=.8pt,dash pattern=on 2.5pt off 1.8pt] (%s,0) -- (%s,%s);" % (VERTF, f(t * sc), f(t * sc), f(yA + .3)))
_s.append(r"\draw[otMuted,line width=.7pt,-{Stealth[length=2.3mm]}] (0,0) -- (%s,0);" % f(T * sc + .45))
_s.append(r"\node[anchor=west,text=otMuted] at (%s,0) {s};" % f(T * sc + .5))
for t in range(0, T + 1, 6):
    _s.append(r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (f(t * sc), f(t * sc)))
for t in (0, 12, 18, 24, 36, 48, 54, 60, 72):
    if t in (0, 36, 72):
        _s.append(r"\node[anchor=north,text=%s,font=\otMedium\bfseries\fontsize{9.5}{11}\selectfont] at (%s,-.14) {%d};" % (VERTF, f(t * sc), t))
    else:
        _s.append(r"\node[anchor=north,text=otMuted,font=\otRegular\fontsize{9}{11}\selectfont] at (%s,-.14) {%d};" % (f(t * sc), t))
for t in range(0, T + 1, 12):
    _s.append(r"\fill[otNavy] (%s,%s) circle (2.6pt);" % (f(t * sc), f(yA)))
for t in range(0, T + 1, 18):
    _s.append(r"\fill[otOrange] (%s,%s) circle (2.6pt);" % (f(t * sc), f(yB)))
_s.append(r"\fill[otNavy] (.1,2.35) circle (2.6pt);")
_s.append(r"\node[anchor=west,text=otInk] at (.25,2.35) {phare 1 : un éclair toutes les $12$ s};")
_s.append(r"\fill[otOrange] (.1,1.85) circle (2.6pt);")
_s.append(r"\node[anchor=west,text=otInk] at (.25,1.85) {phare 2 : un éclair toutes les $18$ s};")
_s.append(r"\node[anchor=north,text=%s] at (%s,-.62) {éclairs simultanés : toutes les $36$ s};" % (VERTF, f(36 * sc)))
FIGURES["phares_corrige"] = tikz(_s)


# ================================================================== 2525 : robinets
_s = []
w, n, hb = 6.0, 12, .55
d = w / n
lignes = [
    (r"$A$ en $1$ h : $\dfrac{1}{6} = \dfrac{2}{12}$ du bassin", "otNavy", [BLEU] * 2, 0),
    (r"$B$ en $1$ h : $\dfrac{1}{3} = \dfrac{4}{12}$ du bassin", "otNavy", [ORANGE] * 4, 0),
    (r"$A$ et $B$ ensemble : $\dfrac{6}{12} = \dfrac{1}{2}$ du bassin", VERTF, [VERT] * 6, 0),
    (r"avec la vidange : $\dfrac{6}{12} - \dfrac{3}{12} = \dfrac{1}{4}$ du bassin", VERTF, [VERT] * 3, 3),
]
y = 0.0
for lab, tc, cs, hach in lignes:
    _s.append(barre(0, y, w, hb, n, cs))
    if hach:
        k0 = len(cs)
        _s.append(r"\fill[pattern=north east lines,pattern color=otRed] (%s,%s) rectangle (%s,%s);"
                  % (f(k0 * d), f(y), f((k0 + hach) * d), f(y + hb)))
        _s.append(r"\draw[otRed,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (f(k0 * d), f(y), f((k0 + hach) * d), f(y + hb)))
    _s.append(r"\node[anchor=south west,text=%s,inner sep=1pt] at (0,%s) {%s};" % (tc, f(y + hb + .12), lab))
    y -= 1.75
_s.append(r"\fill[pattern=north east lines,pattern color=otRed] (0,%s) rectangle (.45,%s);" % (f(y + .9), f(y + 1.2)))
_s.append(r"\draw[otRed,line width=.9pt] (0,%s) rectangle (.45,%s);" % (f(y + .9), f(y + 1.2)))
_s.append(r"\node[anchor=west,text=otInk] at (.6,%s) {vidé par $V$ en $1$ h : $\dfrac{1}{4} = \dfrac{3}{12}$};" % f(y + 1.05))
FIGURES["robinets_corrige"] = tikz(_s)


# ================================================================== 2526 : carrelage
def piece(corrige):
    k = 5.6 / 420
    W, H = 420 * k, 300 * k
    s = []
    if corrige:
        d = 60 * k
        s.append(r"\fill[otGreen!14] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
        for i in range(1, 7):
            s.append(r"\draw[%s,line width=.6pt] (%s,0) -- (%s,%s);" % (VERTF, f(i * d), f(i * d), f(H)))
        for j in range(1, 5):
            s.append(r"\draw[%s,line width=.6pt] (0,%s) -- (%s,%s);" % (VERTF, f(j * d), f(W), f(j * d)))
        s.append(r"\fill[otGreen!45] (0,%s) rectangle (%s,%s);" % (f(H - d), f(d), f(H)))
        s.append(r"\draw[%s,line width=.6pt] (0,%s) rectangle (%s,%s);" % (VERTF, f(H - d), f(d), f(H)))
    else:
        s.append(r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
    s.append(r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)))
    s.append(r"\draw[cote] (0,-.35) -- (%s,-.35);" % f(W))
    s.append(r"\node[anchor=north,text=otInk] at (%s,-.45) {$4{,}20$ m};" % f(W / 2))
    s.append(r"\draw[cote] (-.35,0) -- (-.35,%s);" % f(H))
    s.append(r"\node[anchor=east,text=otInk] at (-.45,%s) {$3$ m};" % f(H / 2))
    if corrige:
        d = 60 * k
        s.append(r"\draw[cote,%s] (0,%s) -- (%s,%s);" % (VERTF, f(H + .3), f(d), f(H + .3)))
        s.append(r"\node[anchor=south,text=%s] at (%s,%s) {$60$ cm};" % (VERTF, f(d / 2), f(H + .38)))
        s.append(r"\node[anchor=south east,text=%s] at (%s,%s) {$7 \times 5 = 35$ carreaux};" % (VERTF, f(W), f(H + .38)))
    return tikz(s)


FIGURES["piece_enonce"] = piece(False)
FIGURES["piece_corrige"] = piece(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
# ================================================================== reprise des schémas (17/11)
def egales():
    s = somme_barres([
        (r"$\dfrac{2}{3}$", [BLEU] * 2),
        (r"$\dfrac{2 \times 2}{3 \times 2} = \dfrac{4}{6}$", [BLEU] * 4),
        (r"$\dfrac{2 \times 4}{3 \times 4} = \dfrac{8}{12}$", [BLEU] * 8),
    ], 3).split("\n")
    # les barres 2 et 3 ont 6 et 12 parts : on les redessine
    s = [l for l in s if l not in ("\\end{tikzpicture}",)]
    out = [r"\begin{tikzpicture}"]
    for i, (lab, n, k) in enumerate(((r"$\dfrac{2}{3}$", 3, 2),
                                     (r"$\dfrac{2 \times 2}{3 \times 2} = \dfrac{4}{6}$", 6, 4),
                                     (r"$\dfrac{2 \times 4}{3 \times 4} = \dfrac{8}{12}$", 12, 8))):
        y = -1.0 * i
        out.append(barre(0, y, 4.8, .6, n, [BLEU] * k))
        out.append(r"\node[anchor=east,text=otInk] at (-.2,%s) {%s};" % (f(y + .3), lab))
    out.append(r"\draw[otGreenDark,line width=.9pt,dash pattern=on 3pt off 2pt] (3.2,.75) -- (3.2,-2.15);")
    out.append(r"\node[anchor=north,text=otGreenDark,align=center] at (2.4,-2.2) {même longueur coloriée :\\les trois fractions sont égales};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


FIGURES["cours_egales"] = egales()

FIGURES["ex2519_q4_corrige"] = somme_barres([
    (r"$\dfrac{1}{3} = \dfrac{4}{12}$", [BLEU] * 4),
    (r"$\dfrac{1}{4} = \dfrac{3}{12}$", [ORANGE] * 3),
    (r"\textcolor{otGreenDark}{$\dfrac{1}{3} - \dfrac{1}{4} = \dfrac{1}{12}$}", [None] * 3 + [VERT]),
], 12)


# ================================================================== TRANSITION TEXTE → IMAGES (30/11)
def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *corps, r"\end{tikzpicture}"])


def _pile(etapes, notes=(), dy=1.15):
    s = []
    for i, (e, c) in enumerate(etapes):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};"
                 % (c, "otInk" if c != VERTF else VERTF, i, f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if i < len(notes) and notes[i]:
            s.append(r"\node[anchor=west,text=%s,font=\small] at (.25,%s) {%s};" % (ORF, f(-dy * i - dy / 2), notes[i]))
    return _tz(*s)


def _case(x, y, t, commun=False, nom=None, w=.62):
    st = ("draw=otGreenDark,fill=otGreen!22,text=otGreenDark" if commun else "draw=otNavy,fill=otSky,text=otInk")
    n = "(%s) " % nom if nom else ""
    return r"\node[%s,line width=.8pt,rounded corners=2pt,minimum width=%scm,minimum height=.56cm,inner sep=1pt] %sat (%s,%s) {$%s$};" % (st, f(w), n, f(x), f(y), t)


def _fraction_facteurs(num, den, communs, resultat, gauche=None, w=.95):
    """Numérateur et dénominateur décomposés en cases ; facteurs communs en vert et barrés ; = résultat."""
    n = max(len(num), len(den))
    s = []
    for row, y in ((num, .42), (den, -.42)):
        x0 = (n - len(row)) * w / 2
        for i, v in enumerate(row):
            c = i in communs[0 if y > 0 else 1]
            s.append(_case(x0 + i * w, y, v, c))
            if i:
                s.append(r"\node[text=otInk,font=\small] at (%s,%s) {$\times$};" % (f(x0 + (i - .5) * w), f(y)))
    s.append(r"\draw[otInk,line width=.9pt] (-.4,0) -- (%s,0);" % f((n - 1) * w + .4))
    if gauche:
        s.append(r"\node[anchor=east,text=otInk] at (-.55,0) {%s};" % gauche)
    s.append(r"\node[anchor=west,text=%s] at (%s,0) {%s};" % (VERTF, f((n - 1) * w + .6), resultat))
    s.append(r"\node[anchor=north,text=%s,font=\small] at (%s,-.85) {en vert : les facteurs communs, que l'on simplifie};" % (VERTF, f((n - 1) * w / 2)))
    return s


def _tests(lignes, conclusion, w1=1.7, w2=5.2, h=.56):
    """Tableau des essais de division : [(diviseur, raison)], conclusion en vert dessous."""
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w1), f(-len(lignes) * h))]
    for i, (dv, raison) in enumerate(lignes):
        y = -(i + .5) * h
        s.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(w1 / 2), f(y), dv))
        s.append(r"\node[anchor=west,text=otInk,font=\small] at (%s,%s) {%s};" % (f(w1 + .15), f(y), raison))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(w1 + w2), f(-len(lignes) * h)))
    s.append(r"\draw[otNavy,line width=.7pt] (%s,0) -- (%s,%s);" % (f(w1), f(w1), f(-len(lignes) * h)))
    for i in range(1, len(lignes)):
        s.append(r"\draw[otNavy!40,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(w1 + w2), f(-i * h)))
    s.append(r"\node[anchor=north west,text=%s] at (0,%s) {%s};" % (VERTF, f(-len(lignes) * h - .12), conclusion))
    return _tz(*s)


def _rectangles(specs, u=.27, dx=.5):
    """specs : [(lignes, colonnes, texte)] : rectangles de carreaux côte à côte."""
    s, x = [], 0.0
    for l, c, t in specs:
        s.append(r"\fill[otSky] (%s,0) rectangle (%s,%s);" % (f(x), f(x + c * u), f(l * u)))
        s.append(r"\draw[otNavy!55,line width=.4pt,step=%s] (%s,0) grid (%s,%s);" % (f(u), f(x), f(x + c * u), f(l * u)))
        s.append(r"\draw[otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(x), f(x + c * u), f(l * u)))
        s.append(r"\node[anchor=north,text=otInk,font=\small] at (%s,-.08) {%s};" % (f(x + c * u / 2), t))
        x += c * u + dx
    return s


def _barres(lignes, n, w=4.8, h=.55, dy=.95, xlab=-.2):
    """lignes : [(étiquette, nb de parts colorées, couleur, n propre ou None)]."""
    s = []
    for i, (lab, k, c, nn) in enumerate(lignes):
        y = -dy * i
        s.append(barre(0, y, w, h, nn or n, [c] * k))
        s.append(r"\node[anchor=east,text=otInk] at (%s,%s) {%s};" % (f(xlab), f(y + h / 2), lab))
    return s


# ---------------------------------------------------------------- 2506
FIGURES["tr2506_q1"] = _tz(*_rectangles([(1, 12, r"$1 \times 12$"), (2, 6, r"$2 \times 6$"), (3, 4, r"$3 \times 4$")]),
                           r"\begin{scope}[yshift=-1.55cm]", *_rectangles([(1, 13, r"$13 = 1 \times 13$ seulement")]), r"\end{scope}",
                           r"\node[anchor=west,text=%s] at (4.4,-1.42) {$13$ est premier};" % VERTF)
FIGURES["tr2506_q5"] = _tests([(r"$\div 2$", r"non : $97$ est impair"), (r"$\div 3$", r"non : $9 + 7 = 16$"),
                               (r"$\div 5$", r"non : ne finit ni par $0$ ni par $5$"), (r"$\div 7$", r"non : $97 = 7 \times 13 + 6$"),
                               (r"$11$ ?", r"inutile : $11 \times 11 = 121 > 97$")], r"$97$ est premier")

# ---------------------------------------------------------------- 2507 : arbres et tests
def _arbre3(n, etapes, resultat):
    """Arbre à 3 étages : la légende « facteur premier » va à droite de la racine (sinon elle tombait dessus)."""
    t = arbre(n, etapes, resultat=resultat)
    vieux = "(lg) at (%s,0)" % f((len(etapes) + 1) * 1.08 - 2.6)
    assert vieux in t, vieux
    return t.replace(vieux, "(lg) at (2.55,0)")


FIGURES["tr2507_q1"] = _arbre3(60, [(2, 30), (2, 15), (3, 5)], resultat=r"60 = 2^2 \times 3 \times 5")
FIGURES["tr2507_q2"] = _arbre3(84, [(2, 42), (2, 21), (3, 7)], resultat=r"84 = 2^2 \times 3 \times 7")
FIGURES["tr2507_q6"] = _tests([(r"$2,\ 3,\ 5,\ 7$", r"reste $1$ : $211 = 210 + 1$"), (r"$\div 11$", r"$211 = 11 \times 19 + 2$"),
                               (r"$\div 13$", r"$211 = 13 \times 16 + 3$"), (r"$17$ ?", r"inutile : $17 \times 17 = 289 > 211$")],
                              r"$N = 211$ est premier")

# ---------------------------------------------------------------- 2508 : facteurs communs
def _deux_arbres(a, b):
    s = []
    for k, t in enumerate((a, b)):
        corps = t.split("\n")[1:-1]
        s += [r"\begin{scope}[xshift=%scm,scale=.85,transform shape]" % f(k * 4.55)] + corps + [r"\end{scope}"]
    return _tz(*s)


FIGURES["tr2508_q1"] = _deux_arbres(_arbre3(90, [(2, 45), (3, 15), (3, 5)], resultat=r"90 = 2 \times 3^2 \times 5"),
                                    _arbre3(126, [(2, 63), (3, 21), (3, 7)], resultat=r"126 = 2 \times 3^2 \times 7"))
FIGURES["tr2508_q2"] = _tz(*_fraction_facteurs(["2", "3", "3", "5"], ["2", "3", "3", "7"], ({0, 1, 2}, {0, 1, 2}),
                                               r"$= \dfrac{5}{7}$", gauche=r"$\dfrac{90}{126} =$"))
FIGURES["tr2508_q6"] = _tz(*_fraction_facteurs(["7", "11", "13"], ["2", "5", "11", "13"], ({1, 2}, {2, 3}),
                                               r"$= \dfrac{7}{10}$", gauche=r"$\dfrac{1\,001}{1\,430} =$"))

# ---------------------------------------------------------------- 2509 : barres
FIGURES["tr2509_q1"] = _tz(*_barres([(r"$\dfrac{1}{4}$", 1, BLEU, None), (r"$\dfrac{2}{4}$", 2, ORANGE, None)], 4),
                           barre(0, -1.9, 4.8, .55, 4, [VERT] * 3),
                           r"\node[anchor=east,text=%s] at (-.2,-1.62) {$\dfrac{3}{4}$};" % VERTF)
FIGURES["tr2509_q2"] = _tz(*_barres([(r"$\dfrac{1}{2} = \dfrac{2}{4}$", 2, BLEU, None), (r"$\dfrac{1}{4}$", 1, ORANGE, None)], 4),
                           barre(0, -1.9, 4.8, .55, 4, [VERT] * 3),
                           r"\node[anchor=east,text=%s] at (-.2,-1.62) {$\dfrac{3}{4}$};" % VERTF)
FIGURES["tr2509_q4"] = _tz(*_barres([(r"$\dfrac{3}{4} = \dfrac{9}{12}$", 9, BLEU, None), (r"$\dfrac{2}{3} = \dfrac{8}{12}$", 8, ORANGE, None)], 12),
                           r"\draw[%s,line width=1.4pt] (%s,-1.07) rectangle (%s,.62);" % (VERTF, f(8 * .4), f(9 * .4)),
                           r"\node[anchor=north,text=%s] at (%s,-1.15) {différence : $\dfrac{1}{12}$};" % (VERTF, f(8.5 * .4)))
FIGURES["tr2509_q6"] = _tz(barre(0, 0, 3.0, .55, 5, [BLEU] * 5), barre(3.0, 0, 3.0, .55, 5, [BLEU] * 2),
                           r"\fill[pattern=north east lines,pattern color=otOrange] (%s,0) rectangle (6,.55);" % f(3.0 + 2 * .6),
                           r"\draw[otNavy,line width=.9pt] (0,0) rectangle (6,.55);",
                           r"\node[anchor=south,text=otInk] at (3,.62) {$2 = \dfrac{10}{5}$ : on enlève $\dfrac{3}{5}$ (hachurés)};",
                           r"\node[anchor=north,text=%s] at (3,-.1) {il reste $\dfrac{7}{5}$};" % VERTF)

# ---------------------------------------------------------------- 2510
FIGURES["tr2510_q3"] = _tz(*_fraction_facteurs(["2", "7", "5", "5"], ["3", "5", "3", "7"], ({1, 2}, {1, 3}),
                                               r"$= \dfrac{2 \times 5}{3 \times 3} = \dfrac{10}{9}$", gauche=r"$\dfrac{14 \times 25}{15 \times 21} =$"))
FIGURES["tr2510_q6"] = _tz(barre(0, 0, 4.8, .55, 3, [BLEU] * 2), r"\node[anchor=east,text=otInk] at (-.2,.27) {$36$};",
                           accolade_dessous(0, 3.2, 0, r"$\dfrac{2}{3}$ de $36$ : $24$", "otNavy"),
                           barre(0, -2.0, 3.2, .55, 4, [VERT] * 3), r"\node[anchor=east,text=otInk] at (-.2,-1.73) {$24$};",
                           accolade_dessous(0, 2.4, -2.0, r"$\dfrac{3}{4}$ de $24$ : $18$", VERTF))

# ---------------------------------------------------------------- 2511
FIGURES["tr2511_q2"] = _pile([(r"$\dfrac{2}{3} \div \dfrac{4}{5}$", "otNavy"), (r"$\dfrac{2}{3} \times \dfrac{5}{4}$", "otNavy"),
                              (r"$\dfrac{10}{12} = \dfrac{5}{6}$", VERTF)],
                             [r"diviser par $\dfrac{4}{5}$ = multiplier par $\dfrac{5}{4}$", r"on simplifie par $2$"], dy=1.8)


def _quarts():
    s = [barre(0, 0, 5 * 1.2, .55, 20, [BLEU] * 20)]
    for k in range(6):
        s.append(r"\draw[otNavy,line width=1.2pt] (%s,-.05) -- (%s,.6);" % (f(1.2 * k), f(1.2 * k)))
    s.append(accolade_dessus(0, 6.0, .55, r"$5$ unités", "otNavy"))
    s.append(r"\node[anchor=north,text=%s] at (3,-.1) {$4$ quarts dans chaque unité : $5 \times 4 = 20$ quarts};" % VERTF)
    return _tz(*s)


FIGURES["tr2511_q4"] = _quarts()

# ---------------------------------------------------------------- 2512
FIGURES["tr2512_q3"] = _pile([(r"$C = \dfrac{1}{2} - \dfrac{3}{4} \times \dfrac{2}{9}$", "otNavy"), (r"$C = \dfrac{1}{2} - \dfrac{1}{6}$", "otNavy"),
                              (r"$C = \dfrac{3}{6} - \dfrac{1}{6} = \dfrac{1}{3}$", VERTF)],
                             [r"le produit d'abord", r"même dénominateur"], dy=1.35)
FIGURES["tr2512_q6"] = _pile([(r"$F = \left(-\dfrac{5}{6} + \dfrac{1}{3}\right) \div \left(-\dfrac{3}{4}\right)$", "otNavy"),
                              (r"$F = \left(-\dfrac{1}{2}\right) \times \left(-\dfrac{4}{3}\right)$", "otNavy"),
                              (r"$F = \dfrac{4}{6} = \dfrac{2}{3}$", VERTF)],
                             [r"la parenthèse, puis l'inverse de $-\dfrac{3}{4}$", r"deux négatifs : positif"], dy=1.45)

# ---------------------------------------------------------------- 2513 : le gâteau
FIGURES["tr2513_q1"] = _tz(disque(0, 0, 1.3, [BLEU] * 3 + [ORANGE] * 4 + [VERT] * 2 + [None] * 3),
                           r"\node[anchor=west,text=otNavy] at (1.6,.95) {Léa : $\dfrac{1}{4} = \dfrac{3}{12}$};",
                           r"\node[anchor=west,text=%s] at (1.6,0) {Tom : $\dfrac{1}{3} = \dfrac{4}{12}$};" % ORF,
                           r"\node[anchor=west,text=%s] at (1.6,-.95) {Inès : $\dfrac{1}{6} = \dfrac{2}{12}$};" % VERTF,
                           r"\node[anchor=north,text=%s] at (1.9,-1.6) {mangé : $\dfrac{9}{12} = \dfrac{3}{4}$};" % VERTF)


def _masses():
    w = .55
    s = [barre(0, 0, 12 * w, .55, 12, ["otNavy!15"] * 3 + ["otOrange!22"] * 4 + ["otGreen!25"] * 2)]
    for i in range(12):
        s.append(r"\node[text=otInk,font=\scriptsize] at (%s,.27) {$80$};" % f((i + .5) * w))
    s.append(accolade_dessus(0, 12 * w, .55, r"$960$ g $= 12 \times 80$ g", "otInk"))
    for a, b, t, c in ((0, 3, r"Léa\\$240$ g", "otNavy"), (3, 7, r"Tom\\$320$ g", ORF), (7, 9, r"Inès\\$160$ g", VERTF)):
        s.append(accolade_dessous(a * w, b * w, 0, t, c))
    return _tz(*s)


FIGURES["tr2513_q3"] = _masses()

# ---------------------------------------------------------------- 2514 : la classe
def _classe():
    s = []
    for g in range(4):
        for k in range(7):
            x, y = g * 1.55 + (k % 4) * .32, -(k // 4) * .36
            c = BLEU if g < 3 else "white"
            s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) circle (.12);" % (c, f(x), f(y)))
        s.append(r"\draw[otMuted,line width=.5pt,rounded corners=3pt] (%s,.22) rectangle (%s,-.58);" % (f(g * 1.55 - .22), f(g * 1.55 + 1.18)))
    s.append(accolade_dessous(-.22, 3 * 1.55 - .37, -.62, r"$\dfrac{3}{4}$ : $3$ groupes de $7$ $= 21$ demi-pensionnaires", VERTF))
    return _tz(*s)


FIGURES["tr2514_q1"] = _classe()

# ---------------------------------------------------------------- 2516
def _tableau_div():
    nombres = [r"$2\,340$", r"$1\,485$", r"$7\,128$", r"$4\,011$"]
    div = [2, 3, 4, 5, 9, 10]
    oui = {0: {2, 3, 4, 5, 9, 10}, 1: {3, 5, 9}, 2: {2, 3, 4, 9}, 3: {3}}
    w0, w, h = 1.4, .72, .52
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w0 + 6 * w), f(-h))]
    for j, d in enumerate(div):
        s.append(r"\node[text=otNavy] at (%s,%s) {$%d$};" % (f(w0 + (j + .5) * w), f(-h / 2), d))
    for i, n in enumerate(nombres):
        y = -(i + 1.5) * h
        s.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(w0 / 2), f(y), n))
        for j, d in enumerate(div):
            ok = d in oui[i]
            s.append(r"\node[text=%s,font=\small] at (%s,%s) {%s};" % (VERTF if ok else ORF, f(w0 + (j + .5) * w), f(y), "oui" if ok else "non"))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(w0 + 6 * w), f(-5 * h)))
    for i in range(1, 5):
        s.append(r"\draw[otNavy!40,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(w0 + 6 * w), f(-i * h)))
    for j in range(7):
        s.append(r"\draw[otNavy!40,line width=.5pt] (%s,0) -- (%s,%s);" % (f(w0 + j * w), f(w0 + j * w), f(-5 * h)))
    return _tz(*s)


FIGURES["tr2516_q1"] = _tableau_div()
FIGURES["tr2516_q3"] = _tz(axe(-.3, 5.4, 0, [k * .5 for k in range(10)], {k * .5: "$%d$" % (12 + k) for k in range(0, 10, 3)}),
                           point(3.0, 0, VERTF), r"\node[anchor=south,text=%s] at (3.0,.12) {$18 = 9 \times 2$};" % VERTF,
                           r"\node[anchor=north,text=otInk,align=center] at (2.25,-.55) {$4 + \boxed{\phantom{0}} + 8$ va de $12$ à $21$ :\\seul multiple de $9$ : $18$, donc le chiffre est $6$};")

# ---------------------------------------------------------------- 2517 : le réservoir
FIGURES["tr2517_q2"] = _tz(barre(0, 0, 4.8, .6, 4, ["otNavy!15"] * 3 + ["otOrange!22"]),
                           *[r"\node[text=otInk] at (%s,.3) {$9$ L};" % f(1.2 * i + .6) for i in range(4)],
                           accolade_dessus(0, 4.8, .6, r"contenu : $36$ L", "otInk"),
                           accolade_dessous(0, 3.6, 0, r"il reste $3 \times 9 = 27$ L", VERTF),
                           r"\node[anchor=north,text=%s,font=\small] at (4.2,-.1) {utilisé};" % ORF)
FIGURES["tr2517_q4"] = _tz(barre(0, 0, 6.0, .6, 10, ["otGreen!25"] * 7),
                           *[r"\node[text=otInk,font=\small] at (%s,.3) {$6$};" % f(.6 * i + .3) for i in range(10)],
                           accolade_dessus(0, 6.0, .6, r"capacité : $60$ L $= 10 \times 6$ L", "otInk"),
                           accolade_dessous(0, 4.2, 0, r"$42$ L $= 7 \times 6$ L : $\dfrac{7}{10}$", VERTF))

# ---------------------------------------------------------------- 2518 : droites
FIGURES["tr2518_q1"] = tikz([droite(20, 24, 24, 36.0, [(21, r"$\dfrac{7}{8} = \dfrac{21}{24}$", "otNavy", .2),
                                                       (22, r"$\dfrac{11}{12} = \dfrac{22}{24}$", VERTF, 1.15)],
                                    lambda X: {X(20): r"$\dfrac{20}{24}$", X(24): "$1$"})])
FIGURES["tr2518_q2"] = tikz([droite(-16, -12, 18, 27.0, [(-15, r"$-\dfrac{5}{6} = -\dfrac{15}{18}$", VERTF, .2),
                                                         (-14, r"$-\dfrac{7}{9} = -\dfrac{14}{18}$", "otNavy", 1.15)],
                                    lambda X: {X(-16): r"$-\dfrac{16}{18}$", X(-12): r"$-\dfrac{12}{18}$"})])


def _vers_un():
    U = 30.0
    X = lambda v: U * (v - .85)
    s = [axe(-.3, X(1) + .5, 0, [X(.85), X(.9), X(.95), X(1)], {X(.85): "$0{,}85$", X(.9): "$0{,}9$", X(.95): "$0{,}95$", X(1): "$1$"})]
    for v, t, c, hh in ((7 / 8, r"$\dfrac{7}{8}$", "otNavy", .2), (9 / 10, r"$\dfrac{9}{10}$", "otNavy", 1.05), (11 / 12, r"$\dfrac{11}{12}$", VERTF, .2)):
        s.append(point(X(v), 0, c))
        if hh > .3:
            s.append(r"\draw[%s,line width=.4pt] (%s,.1) -- (%s,%s);" % (c, f(X(v)), f(X(v)), f(hh - .05)))
        s.append(r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (c, f(X(v)), f(hh), t))
    s.append(r"\node[anchor=north,text=%s] at (%s,-.65) {écarts à $1$ : $\dfrac{1}{8} > \dfrac{1}{10} > \dfrac{1}{12}$};" % (VERTF, f(X(.925))))
    return tikz(s)


FIGURES["tr2518_q5"] = _vers_un()

# ---------------------------------------------------------------- 2519
FIGURES["tr2519_q2"] = _tz(*_barres([(r"$\dfrac{1}{3} = \dfrac{4}{12}$", 4, BLEU, None), (r"$\dfrac{1}{4} = \dfrac{3}{12}$", 3, ORANGE, None)], 12),
                           barre(0, -1.9, 4.8, .55, 12, [VERT] * 7),
                           r"\node[anchor=east,text=%s] at (-.2,-1.62) {$\dfrac{7}{12}$};" % VERTF)


def _escalier():
    U = 7.0
    s = [axe(-.2, U + .45, 0, [0, U / 2, U * 2 / 3, U * 3 / 4, U * 4 / 5, U], {0: "$0$", U: "$1$"})]
    bornes = [0, 1 / 2, 2 / 3, 3 / 4, 4 / 5]
    noms = [r"$\dfrac{1}{2}$", r"$\dfrac{1}{6}$", r"$\dfrac{1}{12}$", r"$\dfrac{1}{20}$"]
    cs = [BLEU, ORANGE, VERT, "otNavy!45"]
    for k in range(4):
        a, b = U * bornes[k], U * bornes[k + 1]
        s.append(r"\fill[%s] (%s,.12) rectangle (%s,.42);" % (cs[k], f(a), f(b)))
        s.append(r"\node[anchor=south,text=otInk,font=\small] at (%s,%s) {%s};" % (f((a + b) / 2), f(.48 + (k % 2) * .62), noms[k]))
    s.append(r"\draw[accol] (%s,-.55) -- (0,-.55);" % f(U * 4 / 5))
    s.append(r"\node[anchor=north,text=%s] at (%s,-.72) {$S = \dfrac{4}{5}$ : on s'arrête à $1 - \dfrac{1}{5}$};" % (VERTF, f(U * 2 / 5)))
    return tikz(s)


FIGURES["tr2519_q6"] = _escalier()

# ---------------------------------------------------------------- 2521 : le jardin
def _jardin(parts, legende):
    W, H = 6.0, 4.0 * .6
    s, x = [], 0.0
    for k, c, t in parts:
        w = W * k / 8
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.7pt] (%s,0) rectangle (%s,%s);" % (c, f(x), f(x + w), f(H)))
        s.append(r"\node[text=otInk,align=center,font=\small] at (%s,%s) {%s};" % (f(x + w / 2), f(H / 2), t.replace("\\\\$", "\\\\[6pt]$")))
        x += w
    s.append(r"\node[anchor=north,text=%s] at (3,-.1) {%s};" % (VERTF, legende))
    return _tz(*s)


FIGURES["tr2521_q2"] = _jardin([(3, "otGreen!25", r"potager\\$\dfrac{3}{8}$"), (5, "white", r"le reste\\$\dfrac{5}{8}$")],
                               r"$\dfrac{3}{8} \times 216 = 81$ m²")
FIGURES["tr2521_q4"] = _jardin([(3, "otNavy!15", r"potager\\$\dfrac{3}{8}$"), (2, "otOrange!22", r"fleurs\\$\dfrac{2}{8}$"), (3, "otGreen!25", r"pelouse\\$\dfrac{3}{8}$")],
                               r"pelouse : $1 - \dfrac{3}{8} - \dfrac{2}{8} = \dfrac{3}{8}$, soit $81$ m²")

# ---------------------------------------------------------------- 2522 : les 18 chameaux
def _chameaux():
    s = []
    groupes = [(9, BLEU, r"aîné : $9$"), (6, ORANGE, r"deuxième : $6$"), (2, VERT, r"cadet : $2$"), (1, "otMuted!30", r"sage : $1$")]
    x = 0.0
    for n, c, t in groupes:
        for k in range(n):
            s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt,rounded corners=2pt] (%s,0) rectangle (%s,.42);" % (c, f(x + k * .33), f(x + k * .33 + .27)))
        s.append(r"\node[anchor=north,text=otInk,font=\small] at (%s,-.08) {%s};" % (f(x + (n * .33 - .06) / 2), t))
        x += n * .33 + .75
    s.append(r"\node[anchor=north,text=%s] at (%s,-.65) {$9 + 6 + 2 = 17$ : le chameau du sage revient au sage};" % (VERTF, f(x / 2)))
    return _tz(*s)


FIGURES["tr2522_q4"] = _chameaux()

# ---------------------------------------------------------------- 2523
def _ppcm():
    s = []
    for row, y, nom in ((["2", "2", "3"], .45, "$12$"), (["2", "3", "3"], -.45, "$18$")):
        s.append(r"\node[anchor=east,text=otInk] at (-.45,%s) {%s $=$};" % (f(y), nom))
        for i, v in enumerate(row):
            s.append(_case(i * .95, y, v))
            if i:
                s.append(r"\node[text=otInk,font=\small] at (%s,%s) {$\times$};" % (f((i - .5) * .95), f(y)))
    s.append(r"\node[anchor=west,text=otInk,align=left] at (2.55,0) {le plus petit nombre qui contient\\les deux : $2 \times 2 \times 3 \times 3$};")
    for i, v in enumerate(["2", "2", "3", "3"]):
        s.append(_case(i * .95, -1.55, v, True))
        if i:
            s.append(r"\node[text=otInk,font=\small] at (%s,-1.55) {$\times$};" % f((i - .5) * .95))
    s.append(r"\node[anchor=west,text=%s] at (3.25,-1.55) {$= 36$ s};" % VERTF)
    return _tz(*s)


FIGURES["tr2523_q4"] = _ppcm()
FIGURES["tr2523_q7"] = _pile([(r"$\dfrac{1}{12} + \dfrac{1}{18}$", "otNavy"), (r"$\dfrac{3}{36} + \dfrac{2}{36}$", "otNavy"),
                              (r"$\dfrac{5}{36}$", VERTF)],
                             [r"$36$ : plus petit multiple commun", ""], dy=1.8)

# ---------------------------------------------------------------- 2525 : le bassin
FIGURES["tr2525_q3"] = _tz(barre(0, 0, 4.8, .6, 2, ["otGreen!25", "otGreen!25"]),
                           r"\node[text=otInk] at (1.2,.3) {$1$ h};", r"\node[text=otInk] at (3.6,.3) {$1$ h};",
                           accolade_dessus(0, 4.8, .6, r"le bassin", "otInk"),
                           r"\node[anchor=north,text=%s] at (2.4,-.1) {$\dfrac{1}{2}$ par heure : $2$ h};" % VERTF)
FIGURES["tr2525_q4"] = _tz(*_barres([(r"$A$ et $B$ : $\dfrac{1}{2}$", 2, BLEU, None), (r"vidange : $-\dfrac{1}{4}$", 1, ORANGE, None)], 4),
                           barre(0, -1.9, 4.8, .55, 4, [VERT]),
                           r"\node[anchor=east,text=%s] at (-.2,-1.62) {$\dfrac{1}{4}$ par heure};" % VERTF,
                           r"\node[anchor=north,text=%s] at (2.4,-2.0) {$4$ quarts : $4$ h};" % VERTF)

# ---------------------------------------------------------------- 2526 : le carrelage
def _carreaux(nx, ny, cote, legende, u):
    W, H = nx * u, ny * u
    return _tz(r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
               r"\draw[otNavy!45,line width=.3pt,step=%s] (0,0) grid (%s,%s);" % (f(u), f(W), f(H)),
               r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
               r"\node[anchor=north,text=otInk] at (%s,-.08) {$%d$ carreaux de $%d$ cm};" % (f(W / 2), nx, cote),
               r"\node[anchor=west,text=otInk] at (%s,%s) {$%d$};" % (f(W + .1), f(H / 2), ny),
               r"\node[anchor=north,text=%s] at (%s,-.6) {%s};" % (VERTF, f(W / 2), legende))


FIGURES["tr2526_q2"] = _carreaux(21, 15, 20, r"$21 \times 15 = 315$ carreaux", .25)


def _commun():
    s = []
    for row, y, nom, com in ((["2", "2", "3", "5", "7"], .45, "$420$", {0, 1, 2, 3}), (["2", "2", "3", "5", "5"], -.45, "$300$", {0, 1, 2, 3})):
        s.append(r"\node[anchor=east,text=otInk] at (-.45,%s) {%s $=$};" % (f(y), nom))
        for i, v in enumerate(row):
            s.append(_case(i * .95, y, v, i in com))
            if i:
                s.append(r"\node[text=otInk,font=\small] at (%s,%s) {$\times$};" % (f((i - .5) * .95), f(y)))
    s.append(r"\node[anchor=north,text=%s] at (1.9,-.9) {facteurs communs : $2 \times 2 \times 3 \times 5 = 60$ cm};" % VERTF)
    return _tz(*s)


FIGURES["tr2526_q4"] = _commun()

# ---------------------------------------------------------------- énoncés
def _verres():
    s = [r"\draw[otNavy,line width=1pt,rounded corners=3pt] (0,0) rectangle (.9,2.4);",
         r"\fill[otSky] (.06,.06) rectangle (.84,1.8);",
         r"\draw[otNavy,line width=1pt] (.3,2.4) -- (.3,2.75) -- (.6,2.75) -- (.6,2.4);",
         r"\node[anchor=north,text=otInk] at (.45,-.08) {$\dfrac{3}{4}$ L};"]
    for k in range(3):
        x = 1.6 + k * .9
        s += [r"\draw[otNavy,line width=.9pt] (%s,1.0) -- (%s,0) -- (%s,0) -- (%s,1.0);" % (f(x), f(x + .1), f(x + .55), f(x + .65)),
              r"\fill[otSky] (%s,.05) -- (%s,.6) -- (%s,.6) -- (%s,.05) -- cycle;" % (f(x + .12), f(x + .07), f(x + .58), f(x + .53))]
    s.append(r"\node[anchor=north,text=otInk] at (2.9,-.08) {verres de $\dfrac{1}{8}$ L};")
    s.append(r"\node[text=otMuted] at (4.55,.5) {$\ldots$};")
    return _tz(*s)


FIGURES["tr_en2511"] = _verres()
FIGURES["tr_en2513"] = _tz(disque(0, 0, 1.2, [None] * 12),
                           r"\node[anchor=north,text=otInk] at (0,-1.3) {$960$ g};",
                           r"\node[anchor=west,text=otNavy] at (1.6,.7) {Léa : $\dfrac{1}{4}$};",
                           r"\node[anchor=west,text=%s] at (1.6,0) {Tom : $\dfrac{1}{3}$};" % ORF,
                           r"\node[anchor=west,text=%s] at (1.6,-.7) {Inès : $\dfrac{1}{6}$};" % VERTF)


def _classe_en():
    s = []
    for k in range(28):
        x, y = (k % 14) * .34, -(k // 14) * .38
        s.append(r"\filldraw[fill=white,draw=otNavy,line width=.6pt] (%s,%s) circle (.12);" % (f(x), f(y)))
    s.append(r"\node[anchor=north,text=otInk] at (2.2,-.65) {$28$ élèves};")
    return _tz(*s)


FIGURES["tr_en2514"] = _classe_en()
FIGURES["tr_en2519"] = _tz(barre(0, 0, 4.8, .55, 4, [BLEU, BLEU, ORANGE]),
                           r"\node[anchor=east,text=otInk] at (-.2,.27) {$\dfrac{3}{4}$};",
                           accolade_dessous(0, 2.4, 0, r"$\dfrac{1}{2}$", "otNavy"), accolade_dessous(2.4, 3.6, 0, r"$\dfrac{1}{4}$", ORF),
                           r"\node[anchor=west,text=otMuted,font=\small] at (5.0,.27) {écriture égyptienne};")


def _troupeau():
    s = []
    for k in range(17):
        x, y = (k % 9) * .42, -(k // 9) * .5
        s.append(r"\filldraw[fill=otOrange!20,draw=%s,line width=.6pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (ORF, f(x), f(y), f(x + .32), f(y + .36)))
    s.append(r"\node[anchor=north,text=otInk] at (1.8,-.65) {$17$ chameaux};")
    s.append(r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,align=left,inner sep=5pt,anchor=west] at (4.2,-.05) {aîné : $\dfrac{1}{2}$\\deuxième : $\dfrac{1}{3}$\\cadet : $\dfrac{1}{9}$};")
    return _tz(*s)


FIGURES["tr_en2522"] = _troupeau()


def _phare(x, t, c):
    return [r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (%s,0) -- (%s,1.6) -- (%s,1.6) -- (%s,0) -- cycle;" % (f(x - .3), f(x - .18), f(x + .18), f(x + .3)),
            r"\fill[%s] (%s,1.6) rectangle (%s,1.95);" % (c, f(x - .2), f(x + .2)),
            r"\draw[%s,line width=.8pt] (%s,1.78) -- (%s,2.05) (%s,1.78) -- (%s,2.05);" % (c, f(x + .25), f(x + .65), f(x - .25), f(x - .65)),
            r"\node[anchor=north,text=otInk,align=center] at (%s,-.08) {%s};" % (f(x), t)]


FIGURES["tr_en2523"] = _tz(*_phare(0, r"un éclair\\toutes les $12$ s", "otOrange!70"), *_phare(3.2, r"un éclair\\toutes les $18$ s", "otOrange!70"))
FIGURES["tr_en2524"] = _tz(r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,align=left,inner sep=7pt] at (0,0) "
                           r"{\textbf{Crêpes pour $6$ personnes}\\[3pt]lait : $\dfrac{3}{4}$ L\\[2pt]farine : $\dfrac{2}{5}$ kg\\[2pt]beurre : $\dfrac{1}{8}$ kg\\[2pt]œufs : $6$};")


def _bassin():
    s = [r"\draw[otNavy,line width=1pt] (0,1.6) -- (0,0) -- (3.6,0) -- (3.6,1.6);",
         r"\fill[otSky] (.05,.05) rectangle (3.55,.9);"]
    for x, t in ((.6, r"$A$ : $6$ h"), (2.6, r"$B$ : $3$ h")):
        s += [r"\draw[otNavy,line width=1pt] (%s,2.2) -- (%s,1.9) -- (%s,1.9);" % (f(x - .3), f(x - .3), f(x)),
              r"\draw[otNavy!60,line width=.8pt,dash pattern=on 1.5pt off 1.5pt] (%s,1.85) -- (%s,1.0);" % (f(x), f(x)),
              r"\node[anchor=south,text=otNavy] at (%s,2.2) {%s};" % (f(x - .1), t)]
    s += [r"\draw[%s,line width=1pt] (3.6,.15) -- (4.2,.15);" % ORF,
          r"\node[anchor=west,text=%s] at (4.25,.15) {vidange $V$ : $4$ h};" % ORF]
    return _tz(*s)


FIGURES["tr_en2525"] = _bassin()

# ---------------------------------------------------------------- cours
FIGURES["tr_cours_irreductible"] = _tz(*_fraction_facteurs(["2", "2", "3", "7"], ["2", "2", "3", "5"], ({0, 1, 2}, {0, 1, 2}),
                                                           r"$= \dfrac{7}{5}$", gauche=r"$\dfrac{84}{60} =$"))
FIGURES["tr_cours_inverse"] = _pile([(r"$\dfrac{3}{5}$", "otNavy"), (r"$\dfrac{5}{3}$", "otNavy"),
                                     (r"$\dfrac{3}{5} \times \dfrac{5}{3} = \dfrac{15}{15} = 1$", VERTF)],
                                    [r"on retourne la fraction", r"le produit vaut $1$ : ce sont des inverses"], dy=1.35)
