# -*- coding: utf-8 -*-
"""Figures de la notion « Puissances, racines et écriture scientifique » (3e), style des livres.

Compilées par outils/figures_livre.py : axe des ordres de grandeur, carrés et
racines carrées, encadrement d'une racine par zooms. Réponses en vert foncé.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={otMuted,line width=.5pt},
  gradTexte/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=north,inner sep=1pt},
  bande/.style={line width=3.2pt,line cap=butt},
  objet/.style={font=\otRegular\fontsize{9}{11}\selectfont,anchor=south,inner sep=1pt,align=center},
}
"""


def f(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


# ------------------------------------------------------------------ axe des puissances de 10
def axe_puissances(n0, n1, pas, objets, coul="otNavy", titre=None):
    """Axe VERTICAL gradué en puissances de 10 de 10^n0 (bas) à 10^n1 (haut) ; objets : [(exposant, nom)]."""
    Y = lambda n: (n - n0) * pas
    s = [r"\begin{tikzpicture}"]
    s.append(r"\draw[axe] (0,-.3) -- (0,%s);" % f(Y(n1) + .5))
    for n in range(n0, n1 + 1):
        s.append(r"\draw[grad] (-.08,%s) -- (.08,%s);" % (f(Y(n)), f(Y(n))))
        s.append(r"\node[font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=east,inner sep=1pt] at (-.15,%s) {$10^{%d}$};" % (f(Y(n)), n))
    for n, nom in objets:
        s.append(r"\fill[%s] (0,%s) circle (2.4pt);" % (coul, f(Y(n))))
        s.append(r"\draw[%s,line width=.4pt] (.1,%s) -- (.4,%s);" % (coul, f(Y(n)), f(Y(n))))
        s.append(r"\node[anchor=west,text=%s,inner sep=1pt] at (.45,%s) {%s};" % (coul, f(Y(n)), nom))
    if titre:
        s.append(r"\node[anchor=south,text=otMuted,font=\otRegular\fontsize{8.5}{10}\selectfont] at (0,%s) {%s};"
                 % (f(Y(n1) + .6), titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES = {}
FIGURES["ordres_cours"] = axe_puissances(-8, 8, .5, [
    (-7, "virus"), (-5, "cellule"), (-3, "fourmi"), (0, "humain"),
    (2, "tour Eiffel"), (4, "Everest"), (7, "diamètre de la Terre")], titre="longueurs en mètres")

FIGURES["ex_ordres_enonce"] = axe_puissances(-8, 6, .5, [], titre="longueurs en mètres")
FIGURES["ex_ordres_corrige"] = axe_puissances(-8, 6, .5, [
    (-7, "virus"), (-6, "bactérie"), (-4, "cheveu"), (2, "terrain"),
    (5, "Paris – Lyon")], coul="otGreenDark", titre="longueurs en mètres")


# ------------------------------------------------------------------ carrés : aire et côté
def carre(c, aire, cote, coul_cote="otInk", x=0.0):
    """Carré de côté c (cm de dessin), aire écrite au centre, cote dessous."""
    s = []
    s.append(r"\draw[otNavy,line width=.9pt,fill=otSky] (%s,0) rectangle (%s,%s);" % (f(x), f(x + c), f(c)))
    s.append(r"\node[text=otNavy,fill=otSky,inner sep=1pt] at (%s,%s) {%s};" % (f(x + c / 2), f(c / 2), aire))
    s.append(r"\draw[cote] (%s,-.4) -- (%s,-.4);" % (f(x), f(x + c)))
    s.append(r"\draw[otMuted!70,line width=.4pt] (%s,-.05) -- (%s,-.5) (%s,-.05) -- (%s,-.5);" % (f(x), f(x), f(x + c), f(x + c)))
    s.append(r"\node[coteTexte,text=%s] at (%s,-.4) {%s};" % (coul_cote, f(x + c / 2), cote))
    return "\n".join(s)


_s = [r"\begin{tikzpicture}"]
_s.append(carre(3.0, r"aire $25$ cm²", r"$5$ cm"))
_s.append(carre(4.025, r"aire $45$ cm²", r"$\sqrt{45}$ cm $\approx 6{,}71$ cm", "otGreenDark", x=4.0))
_s.append(r"\end{tikzpicture}")
FIGURES["carre_racine"] = "\n".join(_s)

FIGURES["ex_carre169_enonce"] = "\n".join([r"\begin{tikzpicture}", carre(3.9, r"aire $169$ cm²", r"côté ?"), r"\end{tikzpicture}"])
FIGURES["ex_carre169_corrige"] = "\n".join([r"\begin{tikzpicture}", carre(3.9, r"aire $169$ cm²", r"$\sqrt{169} = 13$ cm", "otGreenDark"), r"\end{tikzpicture}"])
FIGURES["ex_dalle_enonce"] = "\n".join([r"\begin{tikzpicture}", carre(3.6, r"aire $2$ m²", r"côté ?"), r"\end{tikzpicture}"])
FIGURES["ex_dalle_corrige"] = "\n".join([r"\begin{tikzpicture}", carre(3.6, r"aire $2$ m²", r"$\sqrt{2}$ m $\approx 1{,}414$ m", "otGreenDark"), r"\end{tikzpicture}"])

# ------------------------------------------------------------------ encadrement de racine de 37 (zooms)
r37 = 37 ** .5
_s = [r"\begin{tikzpicture}"]
U = 2.0
X1 = lambda v: (v - 5) * U          # ligne 1 : de 5 à 8
_s.append(r"\draw[axe] (-.3,0) -- (%s,0);" % f(X1(8) + .5))
for k in range(5, 9):
    _s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X1(k)), f(X1(k))))
    _s.append(r"\node[gradTexte] at (%s,-.2) {$%d$};" % (f(X1(k)), k))
_s.append(r"\draw[bande,otOrange] (%s,0) -- (%s,0);" % (f(X1(6)), f(X1(7))))
_s.append(r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(X1(r37)))
_s.append(r"\node[anchor=south,text=otNavy] at (%s,.15) {$\sqrt{37}$};" % f(X1(r37)))
_s.append(r"\node[anchor=south,text=otMuted] at (%s,.15) {$6^2 = 36 < 37 < 49 = 7^2$};" % f(X1(7.4)))
Y2, W, x0 = -2.0, 6.0, X1(5)
X2 = lambda v: x0 + (v - 6) * W
_s.append(r"\draw[otOrange,line width=.5pt,dash pattern=on 2.5pt off 1.8pt] (%s,-.55) -- (%s,%s);" % (f(X1(6)), f(X2(6)), f(Y2 + .55)))
_s.append(r"\draw[otOrange,line width=.5pt,dash pattern=on 2.5pt off 1.8pt] (%s,-.55) -- (%s,%s);" % (f(X1(7)), f(X2(7)), f(Y2 + .55)))
_s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(X2(6)), f(Y2), f(X2(7)), f(Y2)))
for k in range(11):
    v = 6 + k / 10
    h = .12 if k in (0, 10) else .07
    _s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X2(v)), f(Y2 - h), f(X2(v)), f(Y2 + h)))
    lab = "6" if k == 0 else ("7" if k == 10 else "6{,}%d" % k)
    _s.append(r"\node[gradTexte] at (%s,%s) {$%s$};" % (f(X2(v)), f(Y2 - .2), lab))
_s.append(r"\draw[bande,otGreen!85] (%s,%s) -- (%s,%s);" % (f(X2(6)), f(Y2), f(X2(6.1)), f(Y2)))
_s.append(r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(X2(r37)), f(Y2)))
_s.append(r"\node[anchor=south,text=otNavy] at (%s,%s) {$\sqrt{37}$};" % (f(X2(r37)), f(Y2 + .15)))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,%s) {$6{,}0^2 = 36 < 37 < 37{,}21 = 6{,}1^2$, donc $6{,}0 < \sqrt{37} < 6{,}1$};" % (f(X2(6.5)), f(Y2 - .75)))
_s.append(r"\end{tikzpicture}")
FIGURES["encadrement"] = "\n".join(_s)

# ------------------------------------------------------------------ exercice 2138 : carré construit sur la diagonale
_s = [r"\begin{tikzpicture}"]
_s.append(r"\coordinate (A) at (0,0); \coordinate (B) at (3,0); \coordinate (C) at (3,3); \coordinate (D) at (0,3);")
_s.append(r"\coordinate (E) at (6,0); \coordinate (F) at (3,-3);")
_s.append(r"\fill[otGreen!25] (A) -- (C) -- (E) -- (F) -- cycle;")
_s.append(r"\draw[otGreenDark,line width=1pt] (A) -- (C) -- (E) -- (F) -- cycle;")
_s.append(r"\draw[geoTrait] (A) -- (B) -- (C) -- (D) -- cycle;")
_s.append(r"\angledroit{A}{B}{C}")
for p, a in [("A", "west"), ("B", "north west"), ("C", "south"), ("D", "south east"), ("E", "west"), ("F", "north")]:
    _s.append(r"\fill[otNavy] (%s) circle (1.6pt);" % p)
_s.append(r"\node[anchor=east] at (A) {$A$};")
_s.append(r"\node[anchor=north east,xshift=-1pt] at (B) {$B$};")
_s.append(r"\node[anchor=south] at (C) {$C$};")
_s.append(r"\node[anchor=south east] at (D) {$D$};")
_s.append(r"\node[anchor=west] at (E) {$E$};")
_s.append(r"\node[anchor=north] at (F) {$F$};")
_s.append(r"\draw[cote] (-.45,0) -- (-.45,3);")
_s.append(r"\node[coteTexte,anchor=east] at (-.55,1.5) {$5$ cm};")
_s.append(r"\node[text=otNavy] at (1.0,2.0) {$25$ cm²};")
_s.append(r"\node[text=otGreenDark,fill=otGreen!25,inner sep=1pt] at (3,-1.25) {aire $50$ cm²};")
_s.append(r"\node[anchor=south west,text=otGreenDark] at (4.6,1.55) {$CE = AC = \sqrt{50}$ cm};")
_s.append(r"\end{tikzpicture}")
FIGURES["ex_double"] = "\n".join(_s)

TOLERE = {
    "carre_racine": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "ex_carre169_enonce": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "ex_carre169_corrige": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "ex_dalle_enonce": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "ex_dalle_corrige": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "ex_double": "aires écrites à l’intérieur des carrés, sur leur fond coloré : aucun trait sous le texte",
}


# ------------------------------------------------------------------ reprise des schémas (17/11)
def _r(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def facteurs_puissance():
    w, h, g = .62, .55, .35
    s = [r"\begin{tikzpicture}"]
    xs = []
    for i in range(6):
        x = i * w + (g if i >= 4 else 0)
        xs.append(x)
        fond, bord = ("otSky", "otNavy") if i < 4 else ("otOrange!25", "otOrange!85!black")
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=2pt] (%s,0) rectangle (%s,%s);" % (fond, bord, _r(x), _r(x + w - .08), _r(h)))
        s.append(r"\node[text=otInk] at (%s,%s) {$3$};" % (_r(x + (w - .08) / 2), _r(h / 2)))
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,%s) -- (%s,%s);" % (_r(h + .1), _r(xs[3] + w - .08), _r(h + .1)))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,%s) {$3^4$ : $4$ facteurs};" % (_r((xs[3] + w) / 2), _r(h + .35)))
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otOrange!85!black,line width=.7pt] (%s,%s) -- (%s,%s);" % (_r(xs[4]), _r(h + .1), _r(xs[5] + w - .08), _r(h + .1)))
    s.append(r"\node[anchor=south,text=otOrange!85!black] at (%s,%s) {$3^2$ : $2$};" % (_r((xs[4] + xs[5] + w) / 2), _r(h + .35)))
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (0,-.12) -- (%s,-.12);" % _r(xs[5] + w - .08))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.42) {$3^4 \times 3^2$ : $4 + 2 = 6$ facteurs égaux à $3$, soit $3^6$};" % _r((xs[5] + w) / 2))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def sauts(chiffres, depart, arrivee, haut, bas, w=.42):
    s = []
    for i, c in enumerate(chiffres):
        s.append(r"\draw[otNavy!40,line width=.4pt] (%s,0) rectangle (%s,.6);" % (_r(i * w), _r((i + 1) * w)))
        s.append(r"\node[text=otInk] at (%s,.3) {$%s$};" % (_r((i + .5) * w), c))
    s.append(r"\fill[otOrange!85!black] (%s,.06) circle (2.2pt);" % _r(depart * w))
    s.append(r"\fill[otGreenDark] (%s,.06) circle (2.6pt);" % _r(arrivee * w))
    pas = 1 if arrivee > depart else -1
    k = depart
    while k != arrivee:
        s.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=1.5mm]}] (%s,.7) to[out=%d,in=%d] (%s,.7);" % (_r(k * w), 60 if pas > 0 else 120, 120 if pas > 0 else 60, _r((k + pas) * w)))
        k += pas
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,1.02) {%s};" % (_r((depart + arrivee) / 2 * w), haut))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.12) {%s};" % (_r(len(chiffres) / 2 * w), bas))
    return s


def cours_sauts():
    s = [r"\begin{tikzpicture}"]
    s += sauts(list("74000000"), 8, 1, r"$7$ rangs vers la gauche", r"$74\,000\,000 = 7{,}4 \times 10^7$\\{\small exposant positif}")
    s.append(r"\begin{scope}[xshift=4.6cm]")
    s += sauts(list("0000056"), 1, 6, r"$5$ rangs vers la droite", r"$0{,}000\,056 = 5{,}6 \times 10^{-5}$\\{\small exposant négatif}")
    s.append(r"\end{scope}")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_facteurs"] = facteurs_puissance()
FIGURES["cours_sauts"] = cours_sauts()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"


def _chaine(etapes, ops, coul_fin="otGreenDark", larg=1.7, pas=3.3):
    """Boîtes (valeurs) reliées par des flèches portant les opérations."""
    s = []
    for i, v in enumerate(etapes):
        c = coul_fin if (i == len(etapes) - 1 and coul_fin) else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,minimum width=%scm,minimum height=.95cm,text=%s,align=center] (b%d) at (%s,0) {%s};"
                 % (c, f(larg), c, i, f(i * pas), v))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (b%d) -- (b%d);" % (i, i + 1))
        s.append(r"\node[anchor=south,text=otOrange!85!black,font=%s] at (%s,.55) {%s};" % (PETIT, f((i + .5) * pas), o))
    return _tz(*s)


def _facteurs(n, val, haut, bas=None, coul="otNavy", fond="otSky", w=.62, g=.42):
    """n boîtes « val » séparées par des signes ×, accolade au-dessus, texte en vert dessous."""
    s = []
    for i in range(n):
        x = i * (w + g)
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=2pt] (%s,0) rectangle (%s,.6);" % (fond, coul, f(x), f(x + w)))
        s.append(r"\node[text=otInk] at (%s,.3) {$%s$};" % (f(x + w / 2), val))
        if i < n - 1:
            s.append(r"\node[text=otMuted] at (%s,.3) {$\times$};" % f(x + w + g / 2))
    L = n * w + (n - 1) * g
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},%s,line width=.7pt] (0,.72) -- (%s,.72);" % (coul, f(L)))
    s.append(r"\node[anchor=south,text=%s] at (%s,.95) {%s};" % (coul, f(L / 2), haut))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.2) {%s};" % (f(L / 2), bas))
    return s


def _groupes(ng, t, val, lab_g, bas, w=.5, gi=.08, ge=.5):
    """ng groupes de t boîtes « val » : accolade au-dessus de chaque groupe, accolade verte sous l'ensemble."""
    s, x = [], 0.0
    for k in range(ng):
        x0 = x
        for i in range(t):
            s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,0) rectangle (%s,.55);" % (f(x), f(x + w)))
            s.append(r"\node[text=otInk] at (%s,.275) {$%s$};" % (f(x + w / 2), val))
            x += w + gi
        x -= gi
        s.append(r"\draw[decorate,decoration={brace,amplitude=3pt},otOrange!85!black,line width=.7pt] (%s,.67) -- (%s,.67);" % (f(x0), f(x)))
        s.append(r"\node[anchor=south,text=otOrange!85!black] at (%s,.85) {%s};" % (f((x0 + x) / 2), lab_g))
        if k < ng - 1:
            s.append(r"\node[text=otMuted] at (%s,.275) {$\times$};" % f(x + ge / 2))
        x += ge
    x -= ge
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (0,-.12) -- (%s,-.12);" % f(x))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.4) {%s};" % (f(x / 2), bas))
    return _tz(*s)


def _quotient(nh, nb, val, bas, w=.55, g=.1):
    """Quotient de puissances : nh boîtes en haut, nb en bas ; les nb premières paires (grisées) se simplifient."""
    s = []
    for i in range(nh):
        x = i * (w + g)
        fond, coul, tx = ("otMuted!18", "otMuted", "otMuted") if i < nb else ("otGreen!30", "otGreenDark", "otInk")
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.7pt,rounded corners=2pt] (%s,.55) rectangle (%s,1.1);" % (fond, coul, f(x), f(x + w)))
        s.append(r"\node[text=%s] at (%s,.825) {$%s$};" % (tx, f(x + w / 2), val))
    L = nh * w + (nh - 1) * g
    s.append(r"\draw[otInk,line width=.9pt] (-.1,.35) -- (%s,.35);" % f(L + .1))
    for i in range(nb):
        x = i * (w + g)
        s.append(r"\filldraw[fill=otMuted!18,draw=otMuted,line width=.7pt,rounded corners=2pt] (%s,-.4) rectangle (%s,.15);" % (f(x), f(x + w)))
        s.append(r"\node[text=otMuted] at (%s,-.125) {$%s$};" % (f(x + w / 2), val))
    s.append(r"\node[anchor=west,text=otGreenDark] at (%s,.35) {$= %s^{%d}$};" % (f(L + .3), val, nh - nb))
    s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.6) {%s};" % (PETIT, f(L / 2 + .6), bas))
    return _tz(*s)


def _signes(base, nmax, pas=2.35):
    """(-2)^1 … (-2)^nmax : orange si négatif (exposant impair), vert si positif (exposant pair)."""
    s = []
    for n in range(1, nmax + 1):
        v = base ** n
        coul = "otOrange!85!black" if v < 0 else "otGreenDark"
        fond = "otOrange!12" if v < 0 else "otGreen!15"
        s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,minimum width=2.1cm,minimum height=.85cm,text=%s] at (%s,0) {$(%d)^{%d} = %d$};"
                 % (coul, fond, coul, f((n - 1) * pas), base, n, v))
        s.append(r"\node[anchor=north,text=%s,font=%s,align=center] at (%s,-.55) {%s};"
                 % (coul, PETIT, f((n - 1) * pas), r"impair :\\négatif" if n % 2 else r"pair :\\positif"))
    return _tz(*s)


def _prefixes(marque=None):
    """Échelle des préfixes, de nano à giga, de 1 000 en 1 000."""
    noms = [(r"nano\\(n)", "-9"), (r"micro\\(µ)", "-6"), (r"milli\\(m)", "-3"), (r"unité\\ ", "0"), (r"kilo\\(k)", "3"), (r"méga\\(M)", "6"), (r"giga\\(G)", "9")]
    pas = 1.3
    s = []
    for i, (nom, e) in enumerate(noms):
        coul = "otGreenDark" if marque == nom else "otNavy"
        s.append(r"\node[draw=%s,line width=.7pt,rounded corners=3pt,minimum width=1.08cm,minimum height=1.35cm,align=center,text=%s,font=%s] (p%d) at (%s,0) {%s\\[1pt]$10^{%s}$};"
                 % (coul, coul, PETIT, i, f(i * pas), nom, e))
    for i in range(len(noms) - 1):
        s.append(r"\draw[otOrange!85!black,line width=.6pt,-{Stealth[length=1.6mm]}] (p%d.north) to[bend left=50] (p%d.north);" % (i, i + 1))
        s.append(r"\node[anchor=south,text=otOrange!85!black,font=\otRegular\fontsize{8}{9}\selectfont] at (%s,1.08) {$\times 1\,000$};" % f((i + .5) * pas))
    return _tz(*s)


def _somme_carres(a, b, u=.5):
    """Carrés de côtés a et b, puis carré d'aire a² + b² : la racine d'une somme n'est pas la somme des racines."""
    c = (a * a + b * b) ** .5
    xb = a * u + .3
    xc = xb + b * u + 1.5
    s = [carre(a * u, r"$%d$" % (a * a), r"$%d$" % a, x=0), carre(b * u, r"$%d$" % (b * b), r"$%d$" % b, x=xb),
         carre(c * u, r"$%d$" % (a * a + b * b), r"$%s$" % f(c), "otGreenDark", x=xc)]
    s.append(r"\node[anchor=north,text=otOrange!85!black] at (%s,-.95) {$\sqrt{%d} + \sqrt{%d} = %d + %d = %d$};" % (f((xb + b * u) / 2), a * a, b * b, a, b, a + b))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.95) {$\sqrt{%d + %d} = \sqrt{%d} = %s$};" % (f(xc + c * u / 2), a * a, b * b, a * a + b * b, f(c)))
    return _tz(*s)


def _grille(n, k, L, lab_k, droite):
    """Carré unité en n × n cases ; le carré de k × k cases est colorié (côté k/n)."""
    c = L / n
    s = [r"\fill[otGreen!35] (0,0) rectangle (%s,%s);" % (f(k * c), f(k * c)),
         r"\draw[otNavy!30,line width=.3pt] (0,0) grid[step=%s] (%s,%s);" % (f(c), f(L), f(L)),
         r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(L), f(L)),
         r"\draw[otGreenDark,line width=1.1pt] (0,0) rectangle (%s,%s);" % (f(k * c), f(k * c)),
         r"\draw[cote] (0,-.35) -- (%s,-.35);" % f(L),
         r"\node[coteTexte] at (%s,-.35) {côté $1$};" % f(L / 2),
         r"\draw[cote,otGreenDark] (-.65,0) -- (-.65,%s);" % f(k * c),
         r"\node[coteTexte,text=otGreenDark] at (-.65,%s) {%s};" % (f(k * c / 2), lab_k),
         r"\node[anchor=west,text=otGreenDark,align=left] at (%s,%s) {%s};" % (f(L + .4), f(L / 2), droite)]
    return _tz(*s)


def _zoom_racine(N, a, t, haut, bas):
    """Encadrement de racine de N : entre a et a + 1, puis entre a,t et a,(t+1) (zoom sur les dixièmes)."""
    r = N ** .5
    U = 2.0
    X1 = lambda v: (v - (a - 1)) * U
    s = [r"\draw[axe] (-.3,0) -- (%s,0);" % f(X1(a + 2) + .5)]
    for k in range(a - 1, a + 3):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X1(k)), f(X1(k))))
        s.append(r"\node[gradTexte] at (%s,-.2) {$%d$};" % (f(X1(k)), k))
    s.append(r"\draw[bande,otOrange] (%s,0) -- (%s,0);" % (f(X1(a)), f(X1(a + 1))))
    s.append(r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(X1(r)))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,.15) {$\sqrt{%d}$};" % (f(X1(r)), N))
    s.append(r"\node[anchor=south,text=otMuted] at (%s,.8) {%s};" % (f(X1(a + .5)), haut))
    Y2, W = -2.0, 6.0
    X2 = lambda v: (v - a) * W
    for v in (a, a + 1):
        s.append(r"\draw[otOrange,line width=.5pt,dash pattern=on 2.5pt off 1.8pt] (%s,-.55) -- (%s,%s);" % (f(X1(v)), f(X2(v)), f(Y2 + .55)))
    s.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(X2(a)), f(Y2), f(X2(a + 1)), f(Y2)))
    for k in range(11):
        v = a + k / 10
        h = .12 if k in (0, 10) else .07
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X2(v)), f(Y2 - h), f(X2(v)), f(Y2 + h)))
        lab = "%d" % a if k == 0 else ("%d" % (a + 1) if k == 10 else "%d{,}%d" % (a, k))
        s.append(r"\node[gradTexte] at (%s,%s) {$%s$};" % (f(X2(v)), f(Y2 - .2), lab))
    s.append(r"\draw[bande,otGreen!85] (%s,%s) -- (%s,%s);" % (f(X2(a + t / 10)), f(Y2), f(X2(a + (t + 1) / 10)), f(Y2)))
    s.append(r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(X2(r)), f(Y2)))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,%s) {$\sqrt{%d}$};" % (f(X2(r)), f(Y2 + .15), N))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,%s) {%s};" % (f(X2(a + .5)), f(Y2 - .75), bas))
    return _tz(*s)


def _doublement(valeurs, bas=None, pas=1.38):
    """Frise du temps (toutes les 20 min) : valeurs au-dessus, flèches « × 2 » entre deux valeurs."""
    n = len(valeurs)
    s = [r"\draw[axe] (-.25,0) -- (%s,0);" % f((n - 1) * pas + .45)]
    for i, v in enumerate(valeurs):
        x = i * pas
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(x), f(x)))
        s.append(r"\node[gradTexte] at (%s,-.2) {$%d$ min};" % (f(x), 20 * i))
        coul = "otGreenDark" if (bas and i == n - 1) else ("otMuted" if v == "?" else "otNavy")
        s.append(r"\node[anchor=south,text=%s] at (%s,.2) {%s};" % (coul, f(x), v if v == "?" else "$%s$" % v))
    for i in range(n - 1):
        s.append(r"\draw[otOrange!85!black,line width=.6pt,-{Stealth[length=1.5mm]}] (%s,.85) to[bend left=45] (%s,.85);" % (f(i * pas + .2), f((i + 1) * pas - .2)))
        s.append(r"\node[anchor=south,text=otOrange!85!black,font=\otRegular\fontsize{8}{9}\selectfont] at (%s,1.08) {$\times 2$};" % f((i + .5) * pas))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.75) {%s};" % (f((n - 1) * pas / 2), bas))
    return _tz(*s)


def _globules(n, cote_lab, droite=None, dessous=None):
    """Globules rouges (disques de même diamètre) alignés côte à côte."""
    R = .36
    s = []
    for i in range(n):
        s.append(r"\filldraw[fill=otRed!35,draw=otRed!75!black,line width=.7pt] (%s,0) circle (%s);" % (f(R + 2 * R * i), f(R)))
        s.append(r"\fill[otRed!55] (%s,0) circle (%s);" % (f(R + 2 * R * i), f(R * .45)))
    s.append(r"\node[text=otMuted] at (%s,0) {$\ldots$};" % f(2 * R * n + .35))
    s.append(r"\draw[cote] (0,.62) -- (%s,.62);" % f(2 * R))
    s.append(r"\node[anchor=south,text=otInk] at (%s,.7) {%s};" % (f(R), cote_lab))
    L = 2 * R * n + .7
    if droite:
        s.append(r"\node[anchor=west,align=left,text=otNavy] at (%s,0) {%s};" % (f(L + .2), droite))
    if dessous:
        s.append(r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (0,-.5) -- (%s,-.5);" % f(L))
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.8) {%s};" % (f(L / 2 + .8), dessous))
    return _tz(*s)


def _astro(haut_st, bas_st=None, haut_lt="$1{,}28$ s"):
    """Soleil, Terre, Lune (distances non à l'échelle) ; la lumière va vers la Terre."""
    xT, xL = 6.4, 8.2
    s = [r"\fill[otOrange!70] (0,0) circle (.9);",
         r"\node[anchor=north,text=otOrange!85!black] at (0,-1.0) {Soleil};",
         r"\fill[otNavy!75] (%s,0) circle (.22);" % f(xT),
         r"\node[anchor=north,text=otNavy] at (%s,-.35) {Terre};" % f(xT),
         r"\fill[otMuted!60] (%s,0) circle (.13);" % f(xL),
         r"\node[anchor=north,text=otMuted] at (%s,-.35) {Lune};" % f(xL),
         r"\draw[otOrange!85!black,line width=.8pt,-{Stealth[length=2mm]}] (1.05,.55) -- (%s,.55);" % f(xT - .25),
         r"\node[anchor=south,text=otOrange!85!black] at (%s,.62) {%s};" % (f((1.05 + xT) / 2), haut_st),
         r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (%s,.55) -- (%s,.55);" % (f(xL - .1), f(xT + .25)),
         r"\node[anchor=south,text=otMuted] at (%s,.62) {%s};" % (f((xL + xT) / 2), haut_lt),
         r"\node[anchor=north,text=otMuted,font=%s] at (4.0,-1.6) {lumière : $3 \times 10^5$ km/s ; distances non à l’échelle};" % PETIT]
    if bas_st:
        s.append(r"\node[anchor=north,text=otGreenDark,font=%s,align=center] at (%s,.42) {%s};" % (PETIT, f((1.05 + xT) / 2), bas_st))
    return _tz(*s)


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_signes"] = _signes(-2, 4)
FIGURES["tr_cours_prefixes"] = _prefixes()
FIGURES["tr_cours_somme"] = _somme_carres(3, 4)

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2118"] = _tz(*_facteurs(4, "7", r"combien de facteurs ?", coul="otMuted"))
FIGURES["tr_en2121"] = _tz(
    r"\node[draw=otOrange!85!black,dash pattern=on 3pt off 2pt,line width=.9pt,minimum width=1.2cm,minimum height=.9cm,text=otOrange!85!black] (a) at (0,0) {$a$};",
    r"\node[anchor=west,text=otInk] (x) at (.7,0) {$\times\ 10$};",
    r"\node[draw=otNavy,dash pattern=on 3pt off 2pt,line width=.8pt,minimum width=.62cm,minimum height=.55cm,text=otNavy,font=%s] (n) at ($(x.east)+(.4,.38)$) {$n$};" % PETIT,
    r"\node[anchor=north,text=otOrange!85!black] at (0,-.6) {$1 \le a < 10$};",
    r"\node[anchor=west,text=otNavy] at ($(n.east)+(.3,0)$) {$n$ : entier relatif};",
    r"\node[anchor=south,text=otMuted,font=%s] at (1.3,.95) {la forme à obtenir};" % PETIT)
FIGURES["tr_en2128"] = _prefixes()
FIGURES["tr_en2132"] = _doublement(["800"] + ["?"] * 6)
FIGURES["tr_en2133"] = _globules(5, r"$7$ µm", droite=r"$5 \times 10^{12}$ globules par litre\\$5$ L de sang")
FIGURES["tr_en2190"] = _astro(r"$8$ min $20$ s")
FIGURES["tr_en2136"] = _tz(
    r"\node[draw=otNavy,fill=otSky,line width=.8pt,minimum width=2.5cm,minimum height=2.2cm,align=center,text=otNavy] (F) at (0,0) {fichier\\$6{,}4 \times 10^9$\\octets};",
    r"\node[draw=otInk!70,line width=.8pt,rounded corners=3pt,minimum width=2.2cm,minimum height=.9cm,text=otInk] (S1) at (6.6,.65) {système 1};",
    r"\node[draw=otInk!70,line width=.8pt,rounded corners=3pt,minimum width=2.2cm,minimum height=.9cm,text=otInk] (S2) at (6.6,-.65) {système 2};",
    r"\draw[otOrange!85!black,line width=.8pt,-{Stealth[length=2mm]}] (1.25,.65) -- (S1.west);",
    r"\node[anchor=south,text=otOrange!85!black,font=%s] at (3.4,.72) {$8 \times 10^6$ octets/s};" % PETIT,
    r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (1.25,-.65) -- (S2.west);",
    r"\node[anchor=north,text=otMuted,font=%s] at (3.4,-.72) {tout le fichier en $10$ min};" % PETIT)
_s = [r"\coordinate (A) at (0,0); \coordinate (B) at (2.7,0); \coordinate (C) at (2.7,2.7); \coordinate (D) at (0,2.7);",
      r"\draw[geoTrait,fill=otSky] (A) -- (B) -- (C) -- (D) -- cycle;", r"\angledroit{A}{B}{C}",
      r"\node[anchor=north east] at (A) {$A$};", r"\node[anchor=north west] at (B) {$B$};",
      r"\node[anchor=south west] at (C) {$C$};", r"\node[anchor=south east] at (D) {$D$};",
      r"\draw[cote] (0,-.5) -- (2.7,-.5);", r"\node[coteTexte] at (1.35,-.5) {$5$ cm};",
      r"\draw[otGreenDark,line width=.9pt,dash pattern=on 4pt off 2.5pt] (4.0,0) rectangle (7.82,3.82);",
      r"\node[text=otGreenDark,align=center] at (5.91,1.91) {carré cherché\\aire double\\de celle de $ABCD$};",
      r"\draw[cote] (4.0,-.5) -- (7.82,-.5);", r"\node[coteTexte] at (5.91,-.5) {côté ?};"]
FIGURES["tr_en2138"] = _tz(*_s)
_U = .1
_X = lambda v: (v - 20) * _U
_s = [r"\draw[axe] (-.2,0) -- (%s,0);" % f(_X(100) + .5)]
for _n in range(5, 11):
    _s.append(r"\draw[otNavy,line width=.8pt] (%s,-.1) -- (%s,.1);" % (f(_X(_n * _n)), f(_X(_n * _n))))
    _s.append(r"\node[gradTexte,text=otNavy] at (%s,-.2) {$%d$};" % (f(_X(_n * _n)), _n * _n))
    _s.append(r"\node[gradTexte,text=otMuted] at (%s,-.62) {$%d^2$};" % (f(_X(_n * _n)), _n))
for _v in (37, 90):
    _s.append(r"\fill[otOrange!85!black] (%s,0) circle (2.2pt);" % f(_X(_v)))
    _s.append(r"\draw[otOrange!85!black,line width=.6pt,-{Stealth[length=1.5mm]}] (%s,.75) -- (%s,.15);" % (f(_X(_v)), f(_X(_v))))
    _s.append(r"\node[anchor=south,text=otOrange!85!black] at (%s,.75) {$%d$};" % (f(_X(_v)), _v))
_s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-1.0) {les carrés parfaits de $25$ à $100$, et les nombres $37$ et $90$};" % (PETIT, f(_X(60))))
FIGURES["tr_en2188"] = _tz(*_s)

# ---------------------------------------------------------------- corrigés
FIGURES["tr2118_q1"] = _tz(*_facteurs(4, "7", r"$4$ facteurs égaux à $7$ : $7^4$", r"$7^4 = 49 \times 49 = 2\,401$"))
_s = []
for _i in range(8):
    _s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,.6);" % ("otGreen!45" if _i == 0 else "otSky", f(_i * .95), f((_i + 1) * .95)))
_s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.72) -- (7.6,.72);")
_s.append(r"\node[anchor=south,text=otNavy] at (3.8,.95) {l’unité partagée en $2^3 = 8$ parts égales};")
_s.append(r"\draw[decorate,decoration={brace,amplitude=3pt,mirror},otGreenDark,line width=.7pt] (0,-.12) -- (.95,-.12);")
_s.append(r"\node[anchor=north west,text=otGreenDark] at (0,-.35) {une part : $2^{-3} = \dfrac{1}{2^3} = \dfrac{1}{8}$, un nombre positif};")
FIGURES["tr2118_q3"] = _tz(*_s)
FIGURES["tr2119_q2"] = _tz(
    r"\node[draw=otGreenDark,fill=otGreen!12,line width=.8pt,rounded corners=3pt,align=center,text=otGreenDark,inner sep=5pt] at (0,0) {$(-5)^2$\\[2pt]$(-5) \times (-5)$\\[2pt]$= 25$};",
    r"\node[anchor=south,text=otGreenDark,font=%s] at (0,.95) {le carré porte sur $-5$};" % PETIT,
    r"\node[draw=otOrange!85!black,fill=otOrange!10,line width=.8pt,rounded corners=3pt,align=center,text=otOrange!85!black,inner sep=5pt] at (4.6,0) {$-5^2$\\[2pt]$-(5 \times 5)$\\[2pt]$= -25$};",
    r"\node[anchor=south,text=otOrange!85!black,font=%s] at (4.6,.95) {le carré porte sur $5$ seulement};" % PETIT)
FIGURES["tr2119_q4"] = _signes(-2, 4)
FIGURES["tr2120_q2"] = _quotient(7, 3, "5", r"$3$ facteurs se simplifient : il en reste $7 - 3 = 4$")
FIGURES["tr2120_q3"] = _groupes(4, 3, "2", r"$2^3$", r"$4$ groupes de $3$ facteurs : $3 \times 4 = 12$ facteurs, soit $2^{12}$")
_s = [r"\begin{tikzpicture}"]
_s += sauts(list("0000092"), 1, 6, r"$5$ rangs vers la droite", r"$0{,}000\,092 = 9{,}2 \times 10^{-5}$\\{\small exposant négatif}")
_s.append(r"\end{tikzpicture}")
FIGURES["tr2121_q2"] = "\n".join(_s)
_s = [r"\begin{tikzpicture}"]
_s += sauts(list("3450"), 4, 1, r"$3$ rangs vers la gauche", r"$3\,450 = 3{,}45 \times 10^3$\\{\small exposant positif}")
_s.append(r"\end{tikzpicture}")
FIGURES["tr2121_q3"] = "\n".join(_s)
FIGURES["tr2122_q2"] = _grille(10, 9, 3.0, r"$0{,}9$", r"$81$ cases sur $100$ :\\$0{,}9^2 = 0{,}81$\\donc $\sqrt{0{,}81} = 0{,}9$")
FIGURES["tr2122_q3"] = _grille(8, 7, 3.0, r"$\dfrac{7}{8}$", r"$49$ cases sur $64$ :\\[7pt]$\left(\dfrac{7}{8}\right)^2 = \dfrac{49}{64}$\\[7pt]donc $\sqrt{\dfrac{49}{64}} = \dfrac{7}{8}$")
FIGURES["tr2124_q1"] = _tz(carre(2.6, r"aire $5$", r"$\sqrt{5}$", "otGreenDark"),
                           r"\node[anchor=west,text=otGreenDark,align=left] at (3.1,1.3) {côté $\sqrt{5}$, aire $5$ :\\[6pt]$\left(\sqrt{5}\right)^2 = 5$};")
FIGURES["tr2124_q4"] = _somme_carres(4, 3)


def _regroupe(haut, gauche, droite, bas, dx=2.7):
    return _tz(r"\node[text=otInk] (h) at (0,0) {%s};" % haut,
               r"\node[draw=otNavy,rounded corners=3pt,line width=.8pt,text=otNavy,inner sep=4pt] (g) at (%s,-1.55) {%s};" % (f(-dx), gauche),
               r"\node[draw=otOrange!85!black,rounded corners=3pt,line width=.8pt,text=otOrange!85!black,inner sep=4pt] (d) at (%s,-1.55) {%s};" % (f(dx), droite),
               r"\node[draw=otGreenDark,rounded corners=3pt,line width=1pt,text=otGreenDark,inner sep=4pt] (b) at (0,-3.1) {%s};" % bas,
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (g.north);",
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (d.north);",
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (g.south) -- (b.north);",
               r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (d.south) -- (b.north);")


FIGURES["tr2186_q1"] = _regroupe(r"$(6 \times 10^8) \times (4 \times 10^{-5})$", r"nombres : $6 \times 4 = 24$",
                                 r"puissances : $10^8 \times 10^{-5} = 10^{3}$", r"$24 \times 10^3$", dx=2.45)
FIGURES["tr2186_q2"] = _chaine([r"$24 \times 10^3$", r"$2{,}4 \times 10 \times 10^3$", r"$2{,}4 \times 10^4$"],
                               [r"$24 = 2{,}4 \times 10$", r"$10 \times 10^3 = 10^4$"], larg=2.6, pas=3.35)
FIGURES["tr2187_q1"] = _regroupe(r"$\dfrac{8{,}4 \times 10^{-3}}{2{,}1 \times 10^5}$", r"nombres : $\dfrac{8{,}4}{2{,}1} = 4$",
                                 r"puissances : $\dfrac{10^{-3}}{10^{5}} = 10^{-3-5} = 10^{-8}$", r"$4 \times 10^{-8}$", dx=2.55)
FIGURES["tr2188_q4"] = _zoom_racine(90, 9, 4, r"$9^2 = 81 < 90 < 100 = 10^2$",
                                    r"$9{,}4^2 = 88{,}36 < 90 < 90{,}25 = 9{,}5^2$, donc $9{,}4 < \sqrt{90} < 9{,}5$")
FIGURES["tr2128_q3"] = _chaine([r"$45$ nm", r"$45 \times 10^{-9}$ m", r"$4{,}5 \times 10^{-8}$ m"],
                               [r"n $= 10^{-9}$", r"$45 = 4{,}5 \times 10$"], larg=2.3, pas=3.15)
_U2 = .32
_X2 = lambda v: (v - 60) * _U2
_s = [r"\draw[axe] (-.2,0) -- (%s,0);" % f(_X2(85) + .4)]
for _v in range(60, 86, 5):
    _s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(_X2(_v)), f(_X2(_v))))
    _s.append(r"\node[gradTexte] at (%s,-.2) {$%d$};" % (f(_X2(_v)), _v))
_s.append(r"\fill[otGreenDark] (%s,0) circle (2.4pt);" % f(_X2(64)))
_s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.15) {$4^3 = 2^6 = 64$};" % f(_X2(64)))
_s.append(r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(_X2(81)))
_s.append(r"\node[anchor=south,text=otNavy] at (%s,.15) {$3^4 = 81$};" % f(_X2(81)))
_s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.65) {$4^3 = 2^6 < 3^4$};" % f(_X2(72.5)))
FIGURES["tr2130_q2"] = _tz(*_s)
_s = [r"\draw[otMuted,line width=.8pt,dash pattern=on 3pt off 2pt] (0,0) rectangle (3,3);",
      r"\fill[otGreen!30] (0,0) rectangle (2.83,2.83);",
      r"\draw[otGreenDark,line width=1pt] (0,0) rectangle (2.83,2.83);",
      r"\draw[otNavy,line width=.9pt,fill=otSky] (0,0) rectangle (2.5,2.5);",
      r"\node[anchor=west,text=otNavy] at (3.4,2.6) {aire $25$ : côté $5$};",
      r"\node[anchor=west,text=otGreenDark] at (3.4,1.9) {aire $32$ : côté $\sqrt{32} \approx 5{,}7$};",
      r"\node[anchor=west,text=otMuted] at (3.4,1.2) {aire $36$ : côté $6$};",
      r"\node[anchor=west,text=otGreenDark] at (3.4,.3) {$25 < 32 < 36$, donc $5 < \sqrt{32} < 6$};"]
FIGURES["tr2131_q5"] = _tz(*_s)
FIGURES["tr2132_q2"] = _doublement(["800", "1\\,600", "3\\,200", "6\\,400", "12\\,800", "25\\,600", "51\\,200"],
                                   bas=r"$800 \times 2^6 = 51\,200 = 5{,}12 \times 10^4$ cellules")
FIGURES["tr2133_q3"] = _globules(6, r"$7 \times 10^{-6}$ m",
                                 dessous=r"$2{,}5 \times 10^{13}$ globules mis bout à bout :\\$2{,}5 \times 10^{13} \times 7 \times 10^{-6} = 1{,}75 \times 10^8$ m")
FIGURES["tr2190_q2"] = _astro(r"$t = 500$ s", r"$d = 3 \times 10^5 \times 500$\\$= 1{,}5 \times 10^8$ km")
_s = [r"\node[anchor=east,text=otInk] at (-.15,.35) {système 1};",
      r"\fill[otNavy!55] (0,.1) rectangle (6.4,.6);",
      r"\node[anchor=west,text=otNavy] at (6.55,.35) {$800$ s};",
      r"\node[anchor=east,text=otInk] at (-.15,-.55) {système 2};",
      r"\fill[otGreen!70] (0,-.8) rectangle (4.8,-.3);",
      r"\node[anchor=west,text=otGreenDark] at (4.95,-.55) {$600$ s};",
      r"\node[anchor=north,text=otGreenDark] at (3.2,-1.05) {$\dfrac{800}{600} = \dfrac{4}{3} \approx 1{,}33$ : le système 2 est $\dfrac{4}{3}$ fois plus rapide};"]
FIGURES["tr2136_q3"] = _tz(*_s)
FIGURES["tr2138_q1"] = _tz(carre(2.25, r"$25$ cm²", r"$5$ cm"), carre(3.18, r"$50$ cm²", r"$\sqrt{50}$ cm", "otGreenDark", x=3.0))
FIGURES["tr2138_q3"] = _zoom_racine(50, 7, 0, r"$7^2 = 49 < 50 < 64 = 8^2$",
                                    r"$7{,}0^2 = 49 < 50 < 50{,}41 = 7{,}1^2$, donc $7{,}0 < \sqrt{50} < 7{,}1$")

for _n in ("tr_cours_somme", "tr2124_q1", "tr2124_q4", "tr2138_q1"):
    TOLERE[_n] = "aires écrites au centre des carrés, sur leur fond coloré : aucun trait sous le texte"
