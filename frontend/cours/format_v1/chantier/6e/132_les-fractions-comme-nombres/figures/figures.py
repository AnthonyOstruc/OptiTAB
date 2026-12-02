# -*- coding: utf-8 -*-
"""Figures de la notion 132 (6e : les fractions comme nombres), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Bandes, disques et rectangles partagés, demi-droites graduées, guide-âne,
divisions posées (1 ÷ 3 et 2 ÷ 3). Convention : énoncé = figure seule (rien de
la réponse) ; corrigé = parts, points et valeurs de la réponse en vert
(otGreenDark / otGreen). Outils repris des notions 5e 265 et 6e 131.
Toutes les valeurs écrites sont recontrôlées dans verif_132.py.
"""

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


# ------------------------------------------------------------------ division posée (reprise de la notion 131)
CW = .37      # largeur d'une colonne de chiffres (cm)
RH = .62      # hauteur d'une ligne (cm)


def division(dividende, diviseur, quotient, lignes, note=None):
    """Division posée qui ne s'arrête pas. lignes : (texte, p_fin, soustraction ?).

    Le dernier chiffre du dividende (zéros ajoutés « o » compris) est en p = 0 ; p croît vers la gauche.
    Les restes (chiffres des lignes sans soustraction, sauf le chiffre abaissé) sont en orange.
    """
    s = [r"\begin{tikzpicture}"]
    ent, dec = dividende.split(",")
    nd = len(dec)
    chif = [(len(ent) - 1 - i + nd, ch) for i, ch in enumerate(ent)] + [(nd - 1 - j, ch) for j, ch in enumerate(dec)]
    for p, ch in chif:
        coul = MUET if ch == "o" else "otInk"
        s.append(r"\node[chiffre,text=%s] at (%s,0) {$%s$};" % (coul, f(-p * CW), "0" if ch == "o" else ch))
    s.append(r"\node[chiffre] at (%s,0) {$,$};" % f(-(nd - .5) * CW))
    for i, (txt, pf, moins) in enumerate(lignes, start=1):
        y = -i * RH
        n = len(txt)
        dernier = i == len(lignes)
        for k, ch in enumerate(txt):
            p = pf + (n - 1 - k)
            reste = (not moins) and (dernier or k < n - 1)
            s.append(r"\node[chiffre,text=%s] at (%s,%s) {$%s$};" % (ORF if reste else "otInk", f(-p * CW), f(y), ch))
        if moins:
            pg = pf + n
            s.append(r"\node[chiffre] at (%s,%s) {$-$};" % (f(-pg * CW + .02), f(y)))
            s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(-pg * CW - .17), f(y - .2), f(-pf * CW + .17), f(y - .2)))
    xb = .5 * CW + .12
    nl = len(lignes)
    s.append(r"\draw[otNavy,line width=.9pt] (%s,.45) -- (%s,%s);" % (f(xb), f(xb), f(-nl * RH - .22)))
    s.append(r"\draw[otNavy,line width=.9pt] (%s,-.2) -- (%s,-.2);" % (f(xb), f(xb + 1.9)))
    s.append(r"\node[anchor=base west,inner sep=0pt,text=otInk] at (%s,0) {$%s$};" % (f(xb + .22), diviseur))
    s.append(r"\node[anchor=base west,inner sep=0pt,text=%s] at (%s,%s) {$%s$};" % (VERTF, f(xb + .22), f(-RH), quotient.replace(",", "{,}")))
    if note:
        s.append(r"\node[anchor=north west,petit,text=%s,align=left] at (%s,%s) {%s};" % (ORF, f(xb + .22), f(-2 * RH), note))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES = {}

# ================================================================== COURS
# 1. Représentations : 3/4 d'un disque, 2/5 d'une bande, 5/6 d'un rectangle
_s = [disque(.65, 0, .65, [BLEU] * 3 + [None])]
_s.append(r"\node[anchor=north,text=otNavy] at (.65,-.8) {%s};" % fr(3, 4))
_s.append(barre(1.7, -.3, 2.8, .6, 5, [BLEU] * 2))
_s.append(r"\node[anchor=north,text=otNavy] at (3.1,-.8) {%s};" % fr(2, 5))
_s.append(grille(4.95, -.5, 3, 2, .5, 5))
_s.append(r"\node[anchor=north,text=otNavy] at (5.7,-.8) {%s};" % fr(5, 6))
FIGURES["cours_representations"] = tikz(_s)


# 2. Le quart de 3 : deux façons de partager 3 bandes entre 4
def quotient_cours():
    U, g, h = 1.95, .25, .55
    s = []
    s.append(r"\node[anchor=south west,titreFig] at (0,.68) {Première façon : un quart de chaque bande};")
    for i in range(3):
        s.append(barre(i * (U + g), 0, U, h, 4, [VERT]))
    s.append(r"\node[anchor=north west,text=%s] at (0,-.12) {$3$ quarts : %s d'unité};" % (VERTF, fr(3, 4)))
    y = -2.35
    s.append(r"\node[anchor=south west,titreFig] at (0,%s) {Deuxième façon : le quart de $3$ unités};" % f(y + .68))
    L = 3 * U
    d = L / 4
    for k in range(4):
        c = VERT if k == 0 else "white"
        s.append(r"\filldraw[fill=%s,part] (%s,%s) rectangle (%s,%s);" % (c, f(k * d), f(y), f((k + 1) * d), f(y + h)))
    for k in range(4):
        x = k * U
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(x), f(y - .05), f(x), f(y - .22)))
        s.append(r"\node[gradTexte] at (%s,%s) {$%d$};" % (f(x), f(y - .27), k))
    s.append(r"\node[anchor=north west,text=%s] at (0,%s) {une part : %s d'unité};" % (VERTF, f(y - .78), fr(3, 4)))
    return tikz(s)


FIGURES["cours_quotient"] = quotient_cours()

# 3. Demi-droite graduée en cinquièmes : A(3/5), B(7/5), C(10/5 = 2)
FIGURES["cours_droite"] = tikz([droite(5, 10, 2.9,
                                       [(3, "$A$", fr(3, 5), "otNavy"),
                                        (7, "$B$", fr(7, 5), "otNavy"),
                                        (10, "$C$", fr(10, 5) + r"\\$= 2$", "otNavy")],
                                       [0, 1], prolonge=.6)])


# 4. Guide-âne : segment partagé en 3
def guide_ane(n_droites, s_esp, L, xa, k_b, corrige, n_parts=None, labels_m=False, lettres=True):
    """Réseau de n_droites parallèles horizontales (espacement s_esp, longueur L), numérotées.

    A sur la droite 0 en x = xa ; B sur la droite k_b (si corrige)."""
    s = []
    for i in range(n_droites):
        y = i * s_esp
        s.append(r"\draw[otMuted!80,line width=.5pt] (0,%s) -- (%s,%s);" % (f(y), f(L), f(y)))
        s.append(r"\node[anchor=east,petit,text=otMuted] at (-.12,%s) {%d};" % (f(y), i))
    if corrige:
        xb = xa + 2.4 if n_parts is None else xa + 2.6
        yb = k_b * s_esp
        s.append(r"\draw[otNavy,line width=1.6pt] (%s,0) -- (%s,%s);" % (f(xa), f(xb), f(yb)))
        for i in range(1, k_b):
            x = xa + (xb - xa) * i / k_b
            y = i * s_esp
            s.append(r"\fill[%s] (%s,%s) circle (2.4pt);" % (VERTF, f(x), f(y)))
            if labels_m:
                s.append(r"\node[anchor=south east,text=%s,inner sep=1pt] at (%s,%s) {$M_{%d}$};" % (VERTF, f(x - .08), f(y + .04), i))
        s.append(r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(xb), f(yb)))
        s.append(r"\node[anchor=south west,text=otNavy,inner sep=1.5pt] at (%s,%s) {$B$};" % (f(xb + .05), f(yb + .04)))
    s.append(r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(xa))
    s.append(r"\node[anchor=north,text=otNavy,inner sep=2pt] at (%s,-.06) {$A$};" % f(xa))
    return tikz(s)


FIGURES["cours_guide_ane"] = guide_ane(5, .62, 4.6, 1.2, 3, True)

# 5. Nombre mixte : 11/4 = 2 + 3/4
_s = []
W, g = 1.85, .25
for i in range(3):
    _s.append(barre(i * (W + g), 0, W, .6, 4, [BLEU] * (4 if i < 2 else 3)))
_s.append(accolade_dessous(0, W, 0, "$1$", "otNavy"))
_s.append(accolade_dessous(W + g, 2 * W + g, 0, "$1$", "otNavy"))
_s.append(accolade_dessous(2 * (W + g), 2 * (W + g) + .75 * W, 0, fr(3, 4), "otNavy"))
_s.append(r"\node[anchor=south,text=otInk] at (%s,.75) {$11$ quarts : $\dfrac{11}{4} = 2 + \dfrac{3}{4}$};" % f((3 * W + 2 * g) / 2))
FIGURES["cours_mixte"] = tikz(_s)

# 6. Fractions égales : 1/2 = 2/4 = 4/8
_s = []
for i, (n, k, lab) in enumerate([(2, 1, fr(1, 2)), (4, 2, fr(2, 4)), (8, 4, fr(4, 8))]):
    y = -1.0 * i
    _s.append(barre(0, y, 5.2, .58, n, [BLEU] * k))
    _s.append(r"\node[anchor=east,text=otInk] at (-.2,%s) {%s};" % (f(y + .29), lab))
_s.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt] (2.6,-2.25) -- (2.6,.82);")
FIGURES["cours_egales"] = tikz(_s)

# 7. Division posée de 1 par 3
FIGURES["cours_division"] = division(
    "1,ooo", "3", r"0,333\ldots",
    [("9", 2, True), ("10", 1, False), ("9", 1, True), ("10", 0, False), ("9", 0, True), ("1", 0, False)],
    note=r"le reste 1\\revient toujours")


# 8. 3/4 de 20 €
def quantite(total, n, k, unite, w=1.45):
    s = [barre(0, 0, n * w, .7, n, [VERT] * k)]
    part = total // n
    for i in range(n):
        s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.1) {$%d$ %s};" % (f(w * i + w / 2), part, unite))
    return s


_s = quantite(20, 4, 3, "€")
_s.append(accolade_dessus(0, 4 * 1.45, .7, r"$20$ €"))
_s.append(accolade_dessous(0, 3 * 1.45, -.55, r"%s de $20$ € : $3 \times 5 = 15$ €" % fr(3, 4), VERTF, style="accolV"))
FIGURES["cours_quantite"] = tikz(_s)


# ================================================================== 3272 : lire et représenter
def ex3272(corrige):
    s = []
    lab = lambda x, y, t: r"\node[anchor=south,titreFig] at (%s,%s) {%s};" % (f(x), f(y), t)
    rep = lambda x, y, t: (r"\node[anchor=north,text=%s] at (%s,%s) {%s};" % (VERTF, f(x), f(y), t)) if corrige else ""
    # ligne 1
    s.append(lab(.6, .7, "a)"))
    s.append(disque(.6, 0, .6, [BLEU] * 2 + [None]))
    s.append(rep(.6, -.72, fr(2, 3)))
    s.append(lab(2.9, .7, "b)"))
    s.append(barre(1.6, -.25, 2.6, .5, 10, [BLEU] * 7))
    s.append(rep(2.9, -.72, fr(7, 10)))
    s.append(lab(5.45, .7, "c)"))
    s.append(grille(4.65, -.4, 4, 2, .4, 6))
    s.append(rep(5.45, -.72, fr(6, 8)))
    # ligne 2
    y = -2.75
    s.append(lab(1.3, y + .7, "d)"))
    s.append(disque(.6, y, .6, [BLEU] * 4))
    s.append(disque(2.0, y, .6, [BLEU] + [None] * 3))
    s.append(rep(1.3, y - .72, fr(5, 4)))
    s.append(lab(4.3, y + .7, "e)"))
    r = .6
    s.append(r"\filldraw[fill=%s,part] (%s,%s) -- ++(90:%s) arc[start angle=90,end angle=270,radius=%s] -- cycle;" % (BLEU, f(4.3), f(y), f(r), f(r)))
    for a0, a1 in ((90, 30), (30, -30), (-30, -90)):
        s.append(r"\filldraw[fill=white,part] (4.3,%s) -- ++(%d:%s) arc[start angle=%d,end angle=%d,radius=%s] -- cycle;" % (f(y), a0, f(r), a0, a1, f(r)))
    s.append(rep(4.3, y - .72, fr(1, 2)))
    return tikz([l for l in s if l])


FIGURES["ex3272_enonce"] = ex3272(False)
FIGURES["ex3272_corrige"] = ex3272(True)

_s = [barre(0, 0, 6.0, .65, 4, [VERT] * 3)]
_s.append(accolade_dessus(0, 3.0, .65, r"un demi : %s $=$ %s" % (fr(2, 4), fr(1, 2)), VERTF, style="accolV"))
_s.append(accolade_dessous(0, 4.5, 0, r"trois quarts : %s" % fr(3, 4), VERTF, style="accolV"))
_s.append(r"\node[anchor=north,text=otMuted,inner sep=1pt] at (5.25,-.1) {un quart};")
FIGURES["ex3272_quarts_corrige"] = tikz(_s)


# ================================================================== 3274 : trois bandes pour cinq enfants
def ex3274(corrige):
    U, g, h = 1.85, .25, .55
    s = []
    s.append(r"\node[anchor=east,titreFig] at (-.2,%s) {Nina};" % f(h / 2))
    for i in range(3):
        s.append(barre(i * (U + g), 0, U, h, 5, [VERT] if corrige else []))
    y = -1.5
    s.append(r"\node[anchor=east,titreFig] at (-.2,%s) {Tom};" % f(y + h / 2))
    L = 3 * U
    if corrige:
        d = L / 5
        for k in range(5):
            c = VERT if k == 0 else "white"
            s.append(r"\filldraw[fill=%s,part] (%s,%s) rectangle (%s,%s);" % (c, f(k * d), f(y), f((k + 1) * d), f(y + h)))
    else:
        s.append(barre(0, y, L, h, 3, []))
    for k in range(4):
        x = k * U
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(x), f(y - .05), f(x), f(y - .22)))
        s.append(r"\node[gradTexte] at (%s,%s) {$%d$};" % (f(x), f(y - .27), k))
    if corrige:
        s.append(r"\node[anchor=north west,text=%s,inner sep=1pt] at (0,%s) {une part : le cinquième de $3$, soit %s d'unité};" % (VERTF, f(y - .8), fr(3, 5)))
        s.append(r"\node[anchor=north west,text=%s,inner sep=1pt] at (0,%s) {une part de chaque bande : $3$ cinquièmes};" % (VERTF, f(-.12)))
    return tikz(s)


FIGURES["ex3274_enonce"] = ex3274(False)
FIGURES["ex3274_corrige"] = ex3274(True)


# ================================================================== 3273 : demi-droite graduée en tiers
def ex3273(corrige):
    pts = [(1, "$A$", fr(1, 3) if corrige else "", "otNavy"),
           (5, "$B$", fr(5, 3) if corrige else "", "otNavy"),
           (8, "$C$", fr(8, 3) if corrige else "", "otNavy")]
    entiers = [0, 1, 2, 3]
    if corrige:
        pts += [(2, "$D$", fr(2, 3), VERTF), (6, "$E$", fr(6, 3) + r"\\$= 2$", VERTF), (7, "$F$", fr(7, 3), VERTF)]
        entiers = [0, 1, 3]
    return tikz([droite(3, 9, 2.05, pts, entiers, prolonge=.5)])


FIGURES["ex3273_enonce"] = ex3273(False)
FIGURES["ex3273_corrige"] = ex3273(True)


# ================================================================== 3275 : le quart de 7
def ex3275(corrige):
    w, h = .85, .6
    s = []
    if corrige:
        s.append(r"\fill[%s] (0,0) rectangle (%s,%s);" % (VERT, f(7 * w / 4), f(h)))
    for i in range(7):
        s.append(r"\draw[%s] (%s,0) rectangle (%s,%s);" % ("otMuted!80,line width=.5pt" if corrige else "part", f(i * w), f((i + 1) * w), f(h)))
    for k in range(8):
        x = k * w
        s.append(r"\draw[grad] (%s,-.05) -- (%s,-.22);" % (f(x), f(x)))
        s.append(r"\node[gradTexte] at (%s,-.27) {$%d$};" % (f(x), k))
    if corrige:
        s.append(r"\draw[otNavy,line width=1.1pt] (0,0) rectangle (%s,%s);" % (f(7 * w), f(h)))
        for k in range(1, 4):
            x = 7 * w * k / 4
            s.append(r"\draw[otNavy,line width=1.1pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(h)))
        s.append(accolade_dessus(0, 7 * w / 4, h, r"$\dfrac{7}{4} = 1 + \dfrac{3}{4}$", VERTF, style="accolV"))
    return tikz(s)


FIGURES["ex3275_enonce"] = ex3275(False)
FIGURES["ex3275_corrige"] = ex3275(True)


# ================================================================== 3285 : demi-droite graduée en quarts
def ex3285(corrige):
    pts = []
    if corrige:
        pts = [(6, "$R$", fr(6, 4), VERTF), (7, "$Q$", fr(7, 4), VERTF), (9, "$P$", fr(9, 4), VERTF)]
    return tikz([droite(4, 12, 2.05, pts, [0, 1, 2, 3], prolonge=.5)])


FIGURES["ex3285_enonce"] = ex3285(False)
FIGURES["ex3285_corrige"] = ex3285(True)


# ================================================================== 3279 : fractions égales
def ex3279(corrige):
    W = 4.9
    s = [barre(0, 0, W, .6, 5, [BLEU] * 3)]
    s.append(barre(0, -1.0, W, .6, 10, [VERT] * 6 if corrige else []))
    s.append(r"\node[anchor=east,text=otInk] at (-.2,.3) {bande $A$};")
    s.append(r"\node[anchor=east,text=otInk] at (-.2,-.7) {bande $B$};")
    if corrige:
        s.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,-1.25) -- (%s,.85);" % (f(W * 3 / 5), f(W * 3 / 5)))
        s.append(r"\node[anchor=north,text=%s] at (%s,-1.3) {%s $=$ %s};" % (VERTF, f(W * 3 / 5), fr(3, 5), fr(6, 10)))
    return tikz(s)


FIGURES["ex3279_enonce"] = ex3279(False)
FIGURES["ex3279_corrige"] = ex3279(True)

_s = []
W = 5.2
_s.append(barre(0, 0, W, .6, 3, [VERT] * 2))
_s.append(barre(0, -1.0, W, .6, 4, [VERT] * 3))
_s.append(r"\node[anchor=east,text=otInk] at (-.2,.3) {%s};" % fr(2, 3))
_s.append(r"\node[anchor=east,text=otInk] at (-.2,-.7) {%s};" % fr(3, 4))
for x in (W * 2 / 3, W * 3 / 4):
    _s.append(r"\draw[otOrange!85!black,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,-1.3) -- (%s,.85);" % (f(x), f(x)))
_s.append(r"\node[anchor=north,text=%s,align=center] at (%s,-1.35) {les longueurs coloriées\\ne sont pas égales};" % (VERTF, f(W * 17 / 24)))
FIGURES["ex3279_lea_corrige"] = tikz(_s)

# ================================================================== 3278 : division de 2 par 3
FIGURES["ex3278_division_corrige"] = division(
    "2,ooo", "3", r"0,666\ldots",
    [("18", 2, True), ("20", 1, False), ("18", 1, True), ("20", 0, False), ("18", 0, True), ("2", 0, False)],
    note=r"le reste 2\\revient toujours")


# ================================================================== 3280 : guide-âne en 7
def ex3280(corrige):
    return guide_ane(10, .62, 5.6, 1.1, 7, corrige, n_parts=7, labels_m=True)


FIGURES["ex3280_enonce"] = ex3280(False)
FIGURES["ex3280_corrige"] = ex3280(True)


# ================================================================== 3286 : fête du collège
def oeufs():
    w = 2.1
    s = []
    for g in range(3):
        c = VERT if g < 2 else "white"
        s.append(r"\filldraw[fill=%s,part] (%s,0) rectangle (%s,.8);" % (c, f(g * w), f((g + 1) * w)))
        for i in range(4):
            x = g * w + w * (i + .5) / 4
            s.append(r"\filldraw[fill=white,draw=otNavy,line width=.5pt] (%s,.4) ellipse (.17 and .23);" % f(x))
    s.append(accolade_dessus(0, 3 * w, .8, r"la boîte : $12$ œufs"))
    s.append(accolade_dessous(0, 2 * w, 0, r"%s de $12$ : $2 \times 4 = 8$ œufs" % fr(2, 3), VERTF, style="accolV"))
    return tikz(s)


FIGURES["ex3286_oeufs_corrige"] = oeufs()


def banderole(corrige):
    w = 1.35
    s = [barre(0, 0, 5 * w, .7, 5, [BLEU] * 3)]
    if corrige:
        for i in range(5):
            s.append(r"\node[text=%s] at (%s,.35) {$3$ m};" % (VERTF, f(w * i + w / 2)))
        s.append(accolade_dessus(0, 5 * w, .7, r"la banderole : $5 \times 3 = 15$ m", VERTF, style="accolV"))
        s.append(accolade_dessous(0, 3 * w, 0, r"déjà peint : $9$ m"))
        s.append(accolade_dessous(3 * w, 5 * w, 0, r"reste : $6$ m", VERTF, style="accolV"))
    else:
        s.append(accolade_dessus(0, 5 * w, .7, r"la banderole : $?$ m"))
        s.append(accolade_dessous(0, 3 * w, 0, r"déjà peint : $9$ m"))
    return tikz(s)


FIGURES["ex3286_banderole_enonce"] = banderole(False)
FIGURES["ex3286_banderole_corrige"] = banderole(True)


# ================================================================== 3291 : parcours de la randonnée (0 à 3 km)
def ex3291(corrige):
    U = 1.9
    pts = []
    if corrige:
        pts = [(7, "$F$", fr(7, 4), VERTF), (10, "$V$", fr(10, 4), VERTF)]
    s = [droite(4, 12, U, pts, [0, 1, 2, 3], prolonge=.55)]
    s.append(r"\node[anchor=south,text=otNavy,inner sep=1.5pt] at (0,.2) {départ};")
    s.append(r"\node[anchor=south,text=otNavy,inner sep=1.5pt] at (%s,.2) {arrivée};" % f(3 * U))
    s.append(r"\node[anchor=north west,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont] at (%s,-.2) {km};" % f(3 * U + .3))
    if corrige:
        s.append(accolade_dessus(7 * U / 4, 10 * U / 4, .62, r"$3$ quarts : %s km" % fr(3, 4), VERTF, style="accolV"))
    return tikz(s)


FIGURES["ex3291_enonce"] = ex3291(False)
FIGURES["ex3291_corrige"] = ex3291(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
ORL = "otOrange!35"


def unites(nu, den, k, U, h=.55, coul=VERT):
    """nu unités côte à côte, chacune en den parts ; les k premières parts coloriées ; graduations 0..nu."""
    s = []
    for u in range(nu):
        pleins = max(0, min(den, k - u * den))
        s.append(barre(u * U, 0, U, h, den, [coul] * pleins))
    for u in range(nu + 1):
        s.append(r"\draw[gradF] (%s,-.05) -- (%s,-.22);" % (f(u * U), f(u * U)))
        s.append(r"\node[gradTexte] at (%s,-.27) {$%d$};" % (f(u * U), u))
    return s


def ex3274_q6():
    U = 3.0
    s = unites(2, 5, 7, U)
    s.append(accolade_dessus(0, U, .55, r"$1$ bande $= 5$ cinquièmes", VERTF, style="accolV"))
    s.append(accolade_dessus(U, U * 7 / 5, .55, fr(2, 5), VERTF, style="accolV"))
    s.append(r"\node[anchor=north west,text=%s,align=left,inner sep=1pt] at (0,-.75) {part d'un enfant : $7$ cinquièmes\\$\dfrac{7}{5} = 1 + \dfrac{2}{5}$ : plus d'une bande};" % VERTF)
    return tikz(s)


def ex3285_q6():
    U = 1.9
    s = unites(4, 4, 13, U)
    for i in range(3):
        s.append(accolade_dessus(i * U, (i + 1) * U, .55, r"$1$ m", VERTF, style="accolV"))
    s.append(accolade_dessus(3 * U, 3.25 * U, .55, r"reste", ORF))
    s.append(r"\node[anchor=north west,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont] at (%s,-.27) {m};" % f(4 * U + .15))
    s.append(r"\node[anchor=north west,text=%s,inner sep=1pt] at (0,-.8) {$\dfrac{13}{4}$ m $= 3 + \dfrac{1}{4}$ m : $3$ morceaux de $1$ m, il reste $\dfrac{1}{4}$ m $= 25$ cm};" % VERTF)
    return tikz(s)


def ex3286_q3():
    w = 1.05
    s = [barre(0, 0, 7 * w, .6, 7, [VERT] * 3 + [ORL] * 4)]
    s.append(accolade_dessus(0, 7 * w, .6, r"la classe : $28$ élèves, $7$ parts de $28 \div 7 = 4$ élèves"))
    s.append(accolade_dessous(0, 3 * w, 0, r"stand : %s\\$3 \times 4 = 12$ élèves" % fr(3, 7), VERTF, style="accolV"))
    s.append(accolade_dessous(3 * w, 7 * w, 0, r"pas de stand : %s\\$4 \times 4 = 16$ élèves" % fr(4, 7), ORF))
    return tikz(s)


def ex3291_q6():
    w = 1.4
    s = [barre(0, 0, 5 * w, .6, 5, [VERT] * 2 + [ORL] * 3)]
    s.append(accolade_dessus(0, 5 * w, .6, r"$30$ participants : $5$ parts de $30 \div 5 = 6$"))
    s.append(accolade_dessous(0, 2 * w, 0, r"enfants : %s\\$2 \times 6 = 12$" % fr(2, 5), VERTF, style="accolV"))
    s.append(accolade_dessous(2 * w, 5 * w, 0, r"adultes : $30 - 12 = 18$", ORF))
    return tikz(s)


def ex3291_q7():
    w = .9
    s = []
    for b in range(8):
        pleins = 4 if b < 7 else 2
        s.append(barre(b * w, 0, w * .86, .5, 4, [VERT] * pleins))
    s.append(accolade_dessus(0, 7 * w - w * .14, .5, r"$7$ baguettes entières : $28$ quarts", VERTF, style="accolV"))
    s.append(accolade_dessous(7 * w, 7 * w + w * .43, 0, r"$2$ quarts", VERTF, style="accolV"))
    s.append(r"\node[anchor=north west,text=%s,align=left,inner sep=1pt] at (0,-.85) {$30$ quarts : $\dfrac{30}{4} = 7 + \dfrac{1}{2}$\\on entame une $8^{\text{e}}$ baguette : il faut en acheter $8$};" % VERTF)
    return tikz(s)


FIGURES["ex3274_q6_corrige"] = ex3274_q6()
FIGURES["ex3285_q6_corrige"] = ex3285_q6()
FIGURES["ex3286_q3_corrige"] = ex3286_q3()
FIGURES["ex3291_q6_corrige"] = ex3291_q6()
FIGURES["ex3291_q7_corrige"] = ex3291_q7()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
