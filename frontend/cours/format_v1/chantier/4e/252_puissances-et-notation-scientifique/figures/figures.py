# -*- coding: utf-8 -*-
"""Figures de la notion 252 (4e : puissances et notation scientifique), style des livres.

Compilées par outils/figures_livre.py : déplacement de la virgule, échelle des
préfixes de nano à giga, échelles des tailles graduées en puissances de 10,
feuille pliée, plage (pavé droit), satellite géostationnaire.
Éléments de réponse en vert foncé (otGreenDark) dans les corrigés.
"""
from math import cos, log10, pi, sin

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=.6pt,-{Stealth[length=2.2mm]}},
  grad/.style={otMuted,line width=.5pt},
  gradTexteG/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=east,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont},
  saut/.style={line width=.9pt,-{Stealth[length=1.9mm]}},
  fleche/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
  pref/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,
    minimum width=2.7cm,minimum height=.62cm,inner sep=2pt,text=otInk},
  prefU/.style={draw=otMuted,fill=white,line width=.7pt,rounded corners=3pt,dash pattern=on 2pt off 1.5pt,
    minimum width=2.7cm,minimum height=.62cm,inner sep=2pt,text=otMuted},
  couche/.style={draw=otNavy,fill=otSky,line width=.5pt},
  coucheV/.style={draw=otGreenDark,fill=otGreen!25,line width=.5pt},
}
"""

VERT = "otGreenDark"
ORANGE = "otOrange!85!black"


def f(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


FIGURES = {}


# ===================================================================== virgule
def virgule(lignes):
    """lignes : [(operation, chiffres, i_depart, i_arrivee, resultat, couleur, texte_saut, ajoutes)].

    chiffres : liste de chiffres affichés ; la virgule « après l'indice i » ;
    i_arrivee = dernier indice → nombre entier (pas de virgule finale affichée) ;
    ajoutes : indices des zéros ajoutés (gris).
    """
    w = .56
    s = [r"\begin{tikzpicture}"]
    for k, (op, ch, i0, i1, res, coul, txt, ajoutes) in enumerate(lignes):
        y = -k * 1.75
        x0 = 0.0
        s.append(r"\node[anchor=east,text=otInk] at (%s,%s) {%s};" % (f(x0 - .45), f(y), op))
        for j, c in enumerate(ch):
            col = "otMuted!70" if j in ajoutes else "otInk"
            s.append(r"\node[text=%s,font=\large,inner sep=0pt] at (%s,%s) {$%s$};" % (col, f(x0 + j * w), f(y), c))
        xv = lambda i: x0 + (i + .5) * w
        # ancienne virgule (grise)
        s.append(r"\node[text=otMuted!70,font=\large,inner sep=0pt,anchor=north] at (%s,%s) {$,$};" % (f(xv(i0) - .05), f(y - .02)))
        # nouvelle virgule (sauf nombre entier)
        if i1 != len(ch) - 1:
            s.append(r"\node[text=%s,font=\large\bfseries,inner sep=0pt,anchor=north] at (%s,%s) {$\boldsymbol{,}$};" % (coul, f(xv(i1) - .05), f(y - .02)))
        pas = 1 if i1 > i0 else -1
        bend = "bend left=55" if pas > 0 else "bend right=55"
        for i in range(i0, i1, pas):
            s.append(r"\draw[saut,%s] (%s,%s) to[%s] (%s,%s);" % (coul, f(xv(i) + .05 * pas), f(y + .3), bend, f(xv(i + pas) - .05 * pas), f(y + .3)))
        xm = (xv(i0) + xv(i1)) / 2
        s.append(r"\node[anchor=south,text=%s,petit,inner sep=1pt] at (%s,%s) {%s};" % (coul, f(xm), f(y + .62), txt))
        s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (coul, f(x0 + (len(ch) - 1) * w + .45), f(y), res))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["virgule_cours"] = virgule([
    (r"$5{,}8 \times 10^{3}$", ["5", "8", "0", "0"], 0, 3, r"$= 5\,800$", "otNavy", r"$3$ rangs vers la droite", {2, 3}),
    (r"$5{,}8 \times 10^{-2}$", ["0", "0", "5", "8"], 2, 0, r"$= 0{,}058$", ORANGE, r"$2$ rangs vers la gauche", {0, 1}),
])

FIGURES["ex_virgule_corrige"] = virgule([
    (r"$3{,}45 \times 10^{2}$", ["3", "4", "5"], 0, 2, r"$= 345$", VERT, r"$2$ rangs vers la droite", set()),
    (r"$3{,}45 \times 10^{-2}$", ["0", "0", "3", "4", "5"], 2, 0, r"$= 0{,}034\,5$", VERT, r"$2$ rangs vers la gauche", {0, 1}),
])


# ===================================================================== préfixes
PREFIXES = [("giga", "G", 9), ("méga", "M", 6), ("kilo", "k", 3), ("unité", "", 0),
            ("milli", "m", -3), ("micro", "µ", -6), ("nano", "n", -9)]


def prefixes(verts=()):
    dy = .82
    s = [r"\begin{tikzpicture}"]
    for k, (nom, sym, n) in enumerate(PREFIXES):
        y = -k * dy
        if nom == "unité":
            s.append(r"\node[prefU] at (0,%s) {sans préfixe};" % f(y))
        else:
            s.append(r"\node[pref] at (0,%s) {%s\enspace(%s)};" % (f(y), nom, sym))
        coul = VERT if n in verts else ("otMuted" if n == 0 else "otNavy")
        s.append(r"\node[anchor=west,text=%s] at (1.6,%s) {$10^{%d}$};" % (coul, f(y), n))
        if k > 0:
            ya, yb = y + .12, y + dy - .12
            s.append(r"\draw[fleche] (3.05,%s) to[bend right=55] (3.05,%s);" % (f(ya), f(yb)))
            s.append(r"\node[anchor=west,text=otMuted,petit] at (3.32,%s) {$\times 1\,000$};" % f(y + dy / 2))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["prefixes"] = prefixes()
FIGURES["ex_prefixes_corrige"] = prefixes(verts=(9, 3, -3, -6))


# ===================================================================== échelles en puissances de 10
def echelle(n0, n1, pas, objets, coul="otNavy", labels=None, unites=None, titre="longueurs en mètres",
            majeures=None):
    """Axe vertical de 10^n0 (bas) à 10^n1 (haut).

    objets : [(log10 de la taille, texte)] ; labels : exposants écrits à gauche ;
    unites : {exposant: texte gris à gauche des puissances} ; majeures : exposants à grand trait.
    """
    Y = lambda v: (v - n0) * pas
    labels = range(n0, n1 + 1) if labels is None else labels
    majeures = set(labels) if majeures is None else set(majeures)
    s = [r"\begin{tikzpicture}"]
    s.append(r"\draw[axe] (0,-.25) -- (0,%s);" % f(Y(n1) + .45))
    for n in range(n0, n1 + 1):
        h = .11 if n in majeures else .06
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(-h), f(Y(n)), f(h), f(Y(n))))
    for n in labels:
        s.append(r"\node[gradTexteG] at (-.18,%s) {$10^{%d}$};" % (f(Y(n)), n))
        if unites and n in unites:
            s.append(r"\node[anchor=east,text=otMuted!80,petit,inner sep=1pt] at (-1.05,%s) {%s};" % (f(Y(n)), unites[n]))
    for v, nom in objets:
        s.append(r"\fill[%s] (0,%s) circle (2.3pt);" % (coul, f(Y(v))))
        s.append(r"\draw[%s,line width=.45pt] (.12,%s) -- (.42,%s);" % (coul, f(Y(v)), f(Y(v))))
        s.append(r"\node[anchor=west,text=%s,inner sep=1pt] at (.47,%s) {%s};" % (coul, f(Y(v)), nom))
    if titre:
        s.append(r"\node[anchor=south,text=otMuted,petit] at (0,%s) {%s};" % (f(Y(n1) + .55), titre))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["echelle_cours"] = echelle(-10, 21, .3, [
    (-10, "atome"), (-7, "virus"), (-5, "cellule"), (-3, "fourmi"), (0, "être humain"),
    (2, "tour Eiffel"), (7, "diamètre de la Terre"), (11, "distance Terre – Soleil"),
    (16, "année-lumière"), (21, "diamètre de la Voie lactée")],
    labels=range(-9, 22, 3), unites={-9: "1 nm", -6: "1 µm", -3: "1 mm", 0: "1 m", 3: "1 km"})

# exercice 2536 : tailles microscopiques (positions réelles sur l'échelle)
MICRO = [(log10(1e-10), r"atome : $1 \times 10^{-10}$ m"), (log10(1.2e-7), r"virus : $1{,}2 \times 10^{-7}$ m"),
         (log10(7e-6), r"globule rouge : $7 \times 10^{-6}$ m"), (log10(8e-5), r"cheveu : $8 \times 10^{-5}$ m")]
FIGURES["ex_micro_enonce"] = echelle(-11, -3, .62, [])
FIGURES["ex_micro_corrige"] = echelle(-11, -3, .62, MICRO, coul=VERT)

# exercice 2542 : de la bactérie à la galaxie d'Andromède (ordres de grandeur)
GRANDS = [(-6, "bactérie"), (-2, "grain de riz"), (1, "girafe"), (4, "mont Everest"),
          (8, "diamètre de Jupiter"), (12, "distance Soleil – Jupiter"), (21, "galaxie d'Andromède")]
FIGURES["ex_echelle_enonce"] = echelle(-6, 21, .3, [], labels=range(-6, 22, 3))
FIGURES["ex_echelle_corrige"] = echelle(-6, 21, .3, GRANDS, coul=VERT, labels=range(-6, 22, 3))


# ===================================================================== feuille pliée (2528)
def pliage(corrige):
    lw, h, gap = 1.55, .13, .62
    s = [r"\begin{tikzpicture}"]
    for k in range(4):
        x = k * (lw + gap)
        n = 2 ** k
        cache = (k == 3 and not corrige)
        if cache:
            s.append(r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 1.5pt] (%s,0) rectangle (%s,%s);"
                     % (f(x), f(x + lw), f(8 * h)))
            s.append(r"\node[text=otOrange!85!black,font=\Large] at (%s,%s) {?};" % (f(x + lw / 2), f(4 * h)))
            haut, txt, coul = 8 * h, r"? couches", ORANGE
            txt = r"$?$ couches"
        else:
            st = "coucheV" if (k == 3 and corrige) else "couche"
            for j in range(n):
                s.append(r"\draw[%s] (%s,%s) rectangle (%s,%s);" % (st, f(x), f(j * h), f(x + lw), f((j + 1) * h)))
            haut = n * h
            if k == 3:
                txt, coul = r"$2^3 = 8$ couches", VERT
            else:
                txt, coul = (r"$1$ couche" if n == 1 else r"$%d$ couches" % n), "otNavy"
        s.append(r"\node[anchor=south,text=%s,inner sep=1pt] at (%s,%s) {%s};" % (coul, f(x + lw / 2), f(haut + .1), txt))
        s.append(r"\node[anchor=north,text=otMuted,petit,inner sep=1pt] at (%s,-.12) {%s};"
                 % (f(x + lw / 2), "0 pli" if k == 0 else ("1 pli" if k == 1 else "%d plis" % k)))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex_pliage_enonce"] = pliage(False)
FIGURES["ex_pliage_corrige"] = pliage(True)


# ===================================================================== plage (2545)
def plage():
    L, H, dx, dy = 4.6, .85, 1.2, .6
    s = [r"\begin{tikzpicture}"]
    s.append(r"\coordinate (A) at (0,0); \coordinate (B) at (%s,0); \coordinate (C) at (%s,%s); \coordinate (D) at (0,%s);"
             % (f(L), f(L), f(H), f(H)))
    s.append(r"\coordinate (E) at (%s,%s); \coordinate (F) at (%s,%s); \coordinate (G) at (%s,%s); \coordinate (Hh) at (%s,%s);"
             % (f(dx), f(dy), f(L + dx), f(dy), f(L + dx), f(H + dy), f(dx), f(H + dy)))
    s.append(r"\fill[otOrange!22] (A) -- (B) -- (F) -- (G) -- (Hh) -- (D) -- cycle;")
    s.append(r"\fill[otOrange!35] (B) -- (F) -- (G) -- (C) -- cycle;")
    s.append(r"\draw[otMuted,line width=.55pt,dash pattern=on 2.5pt off 1.8pt] (A) -- (E) -- (F) (E) -- (Hh);")
    s.append(r"\draw[otOrange!70!black,line width=.85pt,line join=round] (A) -- (B) -- (C) -- (D) -- cycle (B) -- (F) -- (G) -- (C) (D) -- (Hh) -- (G);")
    # cotes
    s.append(r"\draw[cote] (0,-.38) -- (%s,-.38);" % f(L))
    s.append(r"\draw[otMuted!70,line width=.4pt] (0,-.05) -- (0,-.5) (%s,-.05) -- (%s,-.5);" % (f(L), f(L)))
    s.append(r"\node[coteTexte] at (%s,-.38) {$3$ km};" % f(L / 2))
    s.append(r"\draw[cote] (-.38,0) -- (-.38,%s);" % f(H))
    s.append(r"\draw[otMuted!70,line width=.4pt] (-.05,0) -- (-.5,0) (-.05,%s) -- (-.5,%s);" % (f(H), f(H)))
    s.append(r"\node[anchor=east,text=otInk,inner sep=1pt] at (-.5,%s) {$2$ m};" % f(H / 2))
    s.append(r"\node[anchor=north west,text=otInk,inner sep=1pt] at (%s,%s) {$50$ m};" % (f(L + dx / 2 + .12), f(dy / 2 - .02)))
    # grain de sable
    c, x0 = .62, L + dx + 1.0
    s.append(r"\fill[otOrange!35] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + c), f(c)))
    s.append(r"\fill[otOrange!22] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;"
             % (f(x0), f(c), f(x0 + .25), f(c + .2), f(x0 + c + .25), f(c + .2), f(x0 + c), f(c)))
    s.append(r"\fill[otOrange!45] (%s,0) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;"
             % (f(x0 + c), f(x0 + c + .25), f(.2), f(x0 + c + .25), f(c + .2), f(x0 + c), f(c)))
    # 30/11 : arêtes cachées du grain en pointillés, comme celles de la couche de sable (même convention dans la figure)
    s.append(r"\draw[otMuted,line width=.45pt,dash pattern=on 1.6pt off 1.2pt] (%s,0) -- (%s,.2) -- (%s,.2) (%s,.2) -- (%s,%s);"
             % (f(x0), f(x0 + .25), f(x0 + c + .25), f(x0 + .25), f(x0 + .25), f(c + .2)))
    s.append(r"\draw[otOrange!70!black,line width=.7pt,line join=round] (%s,0) rectangle (%s,%s) (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) (%s,0) -- (%s,%s) -- (%s,%s);"
             % (f(x0), f(x0 + c), f(c), f(x0), f(c), f(x0 + .25), f(c + .2), f(x0 + c + .25), f(c + .2), f(x0 + c), f(c),
                f(x0 + c), f(x0 + c + .25), f(.2), f(x0 + c + .25), f(c + .2)))
    s.append(r"\draw[cote] (%s,-.38) -- (%s,-.38);" % (f(x0), f(x0 + c)))
    s.append(r"\draw[otMuted!70,line width=.4pt] (%s,-.05) -- (%s,-.5) (%s,-.05) -- (%s,-.5);" % (f(x0), f(x0), f(x0 + c), f(x0 + c)))
    s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.52) {$1$ mm};" % f(x0 + c / 2))
    s.append(r"\node[anchor=south,text=otMuted,petit,inner sep=1pt] at (%s,%s) {un grain};" % (f(x0 + c / 2 + .12), f(c + .32)))
    s.append(r"\node[anchor=south,text=otMuted,petit,inner sep=1pt] at (%s,%s) {la couche de sable (pas à l'échelle)};" % (f((L + dx) / 2), f(H + dy + .15)))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex_plage_enonce"] = plage()


# ===================================================================== satellite (2546)
def satellite(corrige):
    """Orbite à l'échelle : rayon de la Terre 6,4 et rayon de l'orbite 42,4 (milliers de km)."""
    Ro = 3.8
    rT = Ro * 6.4 / 42.4
    deg = 38
    a = deg * pi / 180
    ux, uy = cos(a), sin(a)
    nx, ny = -uy, ux                      # normale à gauche du rayon [OS]
    S = (Ro * ux, Ro * uy)
    E = (rT * ux, rT * uy)
    orange = "otOrange!85!black"
    s = [r"\begin{tikzpicture}"]
    s.append(r"\draw[%s,line width=.7pt,dash pattern=on 3pt off 2pt] (0,0) circle (%s);" % (orange, f(Ro)))
    s.append(r"\draw[otNavy,line width=.8pt,fill=otSky] (0,0) circle (%s);" % f(rT))
    s.append(r"\draw[otNavy,line width=.9pt] (0,0) -- (%s,%s);" % (f(E[0]), f(E[1])))
    s.append(r"\draw[%s,line width=.9pt] (%s,%s) -- (%s,%s);" % (orange, f(E[0]), f(E[1]), f(S[0]), f(S[1])))
    s.append(r"\fill[otNavy] (0,0) circle (1.6pt);")
    s.append(r"\node[anchor=south east,text=otInk,inner sep=1pt] at (-.02,.02) {$O$};")
    s.append(r"\node[anchor=north,text=otNavy,align=center,inner sep=1pt] at (0,%s) {Terre\\{\otRegular\fontsize{8.5}{10}\selectfont rayon : $6{,}4 \times 10^{3}$ km}};"
             % f(-rT - .1))
    # satellite : corps et panneaux solaires
    s.append(r"\begin{scope}[shift={(%s,%s)},rotate=%s]" % (f(S[0]), f(S[1]), f(deg - 90)))
    s.append(r"\fill[otNavy] (-.11,-.09) rectangle (.11,.09);")
    s.append(r"\fill[otNavy!55] (-.34,-.05) rectangle (-.15,.05) (.15,-.05) rectangle (.34,.05);")
    s.append(r"\end{scope}")
    s.append(r"\node[anchor=south west,text=otInk,inner sep=1.5pt] at (%s,%s) {$S$};" % (f(S[0] + .22), f(S[1] + .12)))
    m = ((E[0] + S[0]) / 2, (E[1] + S[1]) / 2)
    s.append(r"\node[anchor=south east,text=%s,petit,align=right,inner sep=1pt] at (%s,%s) {altitude\\$3{,}6 \times 10^{4}$ km};"
             % (orange, f(m[0] + .22 * nx - .05), f(m[1] + .22 * ny)))
    s.append(r"\node[anchor=north east,text=%s,petit,inner sep=1pt] at (%s,%s) {orbite};"
             % (orange, f(Ro * cos(-2.4) - .05), f(Ro * sin(-2.4) - .05)))
    if corrige:
        d = .5
        P = (-d * nx, -d * ny)            # cote parallèle à [OS], décalée vers la droite
        Q = (S[0] + P[0] - .1 * ux, S[1] + P[1] - .1 * uy)
        s.append(r"\draw[%s,line width=.75pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%s,%s) -- (%s,%s);"
                 % (VERT, f(P[0]), f(P[1]), f(Q[0]), f(Q[1])))
        t = (rT + Ro) / 2 - .05           # texte centré sur la partie de la cote hors de la Terre
        s.append(r"\node[coteTexte,text=%s,rotate=%s,font=\small] at (%s,%s) {$OS = 4{,}24 \times 10^{4}$ km};"
                 % (VERT, f(deg), f(P[0] + t * ux), f(P[1] + t * uy)))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["ex_satellite_enonce"] = satellite(False)
FIGURES["ex_satellite_corrige"] = satellite(True)

TOLERE = {
    "ex_satellite_corrige": "cote verte inclinée le long de [OS] : son texte est posé sur la cote avec un fond blanc "
                            "(comme toute cote) ; le cadre horizontal du texte incliné englobe le rayon orange parallèle, "
                            "qui reste à 0,5 cm du texte : aucun trait sous le texte (vérifié à l'œil)",
}


# ------------------------------------------------------------------ reprise des schémas (17/11)
# ================================================================== reprise des schémas (17/11)
def _ff(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def echelle_puissances():
    """2^3 → 2^-3 : chaque étape divise par 2 ; l'exposant diminue de 1."""
    vals = [("2^3", "8"), ("2^2", "4"), ("2^1", "2"), ("2^0", "1"),
            ("2^{-1}", r"\dfrac{1}{2}"), ("2^{-2}", r"\dfrac{1}{4}"), ("2^{-3}", r"\dfrac{1}{8}")]
    dx = 1.45
    s = [r"\begin{tikzpicture}"]
    for i, (p, v) in enumerate(vals):
        x = i * dx
        neg = i >= 4
        bord, fond = ("otGreenDark", "otGreen!15") if neg else ("otNavy", "otSky")
        s.append(r"\node[draw=%s,fill=%s,rounded corners=3pt,line width=.8pt,minimum width=1.05cm,minimum height=1.05cm,align=center,text=otInk] (b%d) at (%s,0) {$%s$\\[2pt]$= %s$};" % (bord, fond, i, _ff(x), p, v))
        if i:
            s.append(r"\draw[otOrange!85!black,line width=.8pt,-{Stealth[length=2mm]}] (b%d.north) to[out=50,in=130] (b%d.north);" % (i - 1, i))
            s.append(r"\node[anchor=south,text=otOrange!85!black,font=\small] at (%s,.95) {$\div 2$};" % _ff(x - dx / 2))
    s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.8) {en continuant à diviser par $2$ : $2^{-3} = \dfrac{1}{2^3} = \dfrac{1}{8}$, un inverse (positif)};" % _ff(3 * dx))
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def sauts(chiffres, depart, arrivee, haut, bas, w=.5):
    """Chiffres en cases ; la virgule passe de la frontière « depart » à « arrivee » par sauts d'un rang."""
    s = []
    for i, c in enumerate(chiffres):
        s.append(r"\draw[otNavy!40,line width=.4pt] (%s,0) rectangle (%s,.6);" % (_ff(i * w), _ff((i + 1) * w)))
        s.append(r"\node[text=otInk] at (%s,.3) {$%s$};" % (_ff((i + .5) * w), c))
    s.append(r"\fill[otOrange!85!black] (%s,.06) circle (2.2pt);" % _ff(depart * w))
    s.append(r"\fill[otGreenDark] (%s,.06) circle (2.6pt);" % _ff(arrivee * w))
    pas = 1 if arrivee > depart else -1
    k = depart
    while k != arrivee:
        x1, x2 = k * w, (k + pas) * w
        s.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=1.6mm]}] (%s,.7) to[out=%d,in=%d] (%s,.7);" % (_ff(x1), 60 if pas > 0 else 120, 120 if pas > 0 else 60, _ff(x2)))
        k += pas
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,1.05) {%s};" % (_ff((depart + arrivee) / 2 * w), haut))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.12) {%s};" % (_ff(len(chiffres) / 2 * w), bas))
    return s


def cours_sauts():
    s = [r"\begin{tikzpicture}"]
    s += sauts(["4", "5", "0", "0", "0"], 5, 1, r"$4$ rangs vers la gauche",
               r"$45\,000 = 4{,}5 \times 10^4$\\{\small nombre supérieur à $10$ :}\\{\small exposant positif}")
    s.append(r"\begin{scope}[xshift=5.2cm]")
    s += sauts(["0", "0", "0", "0", "7", "2"], 1, 5, r"$4$ rangs vers la droite",
               r"$0{,}000\,72 = 7{,}2 \times 10^{-4}$\\{\small nombre inférieur à $1$ :}\\{\small exposant négatif}")
    s.append(r"\end{scope}")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def ex2540_q3():
    s = [r"\begin{tikzpicture}"]
    s += sauts(["0", "0", "3", "5"], 3, 1, r"$2$ rangs vers la gauche",
               r"$3{,}5 \times 10^{-2} = 0{,}035$\\{\small exposant négatif : le nombre devient plus petit}")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_exposant_negatif"] = echelle_puissances()
FIGURES["cours_sauts"] = cours_sauts()
FIGURES["ex2540_q3_corrige"] = ex2540_q3()


# ================================================================== TRANSITION TEXTE → IMAGES (30/11)
def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *corps, r"\end{tikzpicture}"])


def _pile(etapes, notes=(), dy=1.15):
    s = []
    for i, (e, c) in enumerate(etapes):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};"
                 % (c, VERT if c == VERT else "otInk", i, f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[fleche] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if i < len(notes) and notes[i]:
            s.append(r"\node[anchor=west,text=%s,petit] at (.25,%s) {%s};" % (ORANGE, f(-dy * i - dy / 2), notes[i]))
    return _tz(*s)


def _cases(vals, y=0.0, w=1.08, neg=False, op=r"\times"):
    s = []
    for i, v in enumerate(vals):
        c, fond = (ORANGE, "otOrange!14") if neg else ("otNavy", "otSky")
        s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=2pt,minimum width=.72cm,minimum height=.56cm,inner sep=2pt,text=otInk] at (%s,%s) {$%s$};"
                 % (c, fond, f(i * w), f(y), v))
        if i:
            s.append(r"\node[text=otInk,font=\small] at (%s,%s) {$%s$};" % (f((i - .5) * w), f(y), op))
    return s


def _accol(x0, x1, y, t, c=VERT):
    return [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (%s,%s) -- (%s,%s);" % (c, f(x0), f(y), f(x1), f(y)),
            r"\node[anchor=north,text=%s] at (%s,%s) {%s};" % (c, f((x0 + x1) / 2), f(y - .18), t)]


def _signe_puissance(base, n, res, regle, y=0.0):
    s = _cases([base] * n, y=y, neg=True)
    s.append(r"\node[anchor=west,text=%s] at (%s,%s) {$= %s$};" % (VERT, f((n - 1) * 1.08 + .5), f(y), res))
    s.append(r"\node[anchor=north west,text=otInk,petit] at (-.4,%s) {%s};" % (f(y - .38), regle))
    return s


def _groupe(nombres, puissances, brut, final):
    """Notation scientifique : les nombres ensemble, les puissances de 10 ensemble, puis on corrige."""
    return _tz(r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center] (n) at (0,0) {{\small nombres}\\[2pt]%s};" % nombres,
               r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center] (p) at (3.6,0) {{\small puissances de $10$}\\[2pt]%s};" % puissances,
               r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt] (b) at (1.8,-1.55) {%s};" % brut,
               r"\draw[fleche] (n.south) -- (b.north west);", r"\draw[fleche] (p.south) -- (b.north east);",
               r"\node[draw=%s,line width=.9pt,rounded corners=3pt,inner sep=5pt,text=%s] (r) at (1.8,-2.75) {%s};" % (VERT, VERT, final),
               r"\draw[fleche] (b.south) -- (r.north);")


def _zeros(lignes):
    """lignes : [(gauche, chiffres, nb_zeros_colores, droite)] ; les zéros comptés sont en vert."""
    s = []
    for k, (g, ch, nz, d) in enumerate(lignes):
        y = -k * .75
        s.append(r"\node[anchor=east,text=otInk] at (-.15,%s) {%s};" % (f(y), g))
        for i, c in enumerate(ch):
            col = VERT if (c == "0" and i >= len(ch) - nz) else "otInk"
            s.append(r"\node[text=%s,font=\large] at (%s,%s) {%s};" % (col, f(.3 + i * .32), f(y), c))
        s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (VERT, f(.3 + len(ch) * .32), f(y), d))
    return s


def _barres_h(items, u, legende):
    s = []
    for k, (lab, v, t) in enumerate(items):
        y = -k * .7
        s += [r"\node[anchor=east,text=otInk] at (-.15,%s) {%s};" % (f(y + .2), lab),
              r"\fill[otNavy!35] (0,%s) rectangle (%s,%s);" % (f(y), f(v * u), f(y + .4)),
              r"\node[anchor=west,text=otInk,petit] at (%s,%s) {%s};" % (f(v * u + .1), f(y + .2), t)]
    s.append(r"\node[anchor=north,text=%s] at (%s,%s) {%s};" % (VERT, f(max(v for _, v, _ in items) * u / 2), f(-len(items) * .7 + .25), legende))
    return _tz(*s)


# ---------------------------------------------------------------- 2527
def _doubles():
    s = _cases(["2"] * 5)
    s += _accol(-.36, 4 * 1.08 + .36, -.38, r"$5$ facteurs : $2^5$", "otNavy")
    vals = ["2", "4", "8", "16", "32"]
    for i, v in enumerate(vals):
        s.append(r"\node[text=%s] (d%d) at (%s,-1.75) {$%s$};" % (VERT if i == 4 else "otInk", i, f(i * 1.05), v))
        if i:
            s.append(r"\draw[otOrange!85!black,line width=.7pt,-{Stealth[length=1.6mm]}] (d%d.north east) to[bend left=40] node[above,petit,text=%s] {$\times 2$} (d%d.north west);" % (i - 1, ORANGE, i))
    return _tz(*s)


FIGURES["tr2527_q1"] = _doubles()
FIGURES["tr2527_q3"] = _tz(*_signe_puissance("-2", 3, "-8", r"$(-2)^3$ : $3$ facteurs négatifs, impair : négatif"),
                           *_signe_puissance("-2", 4, "16", r"$(-2)^4$ : $4$ facteurs négatifs, pair : positif", y=-1.5))
FIGURES["tr2527_q4"] = _tz(r"\node[anchor=west,text=otInk] at (0,0) {$-3^2 = -\underbrace{(3 \times 3)}_{\text{le carré de } 3} = -9$};",
                           r"\node[anchor=west,text=otInk] at (0,-1.5) {$(-3)^2 = \underbrace{(-3) \times (-3)}_{\text{le carré de } -3} = 9$};",
                           r"\node[anchor=west,text=%s,petit] at (0,-2.45) {sans parenthèses, le carré ne porte que sur $3$};" % VERT)

# ---------------------------------------------------------------- 2528 : pliages
def _table(lignes, w0=2.2, w=.82, h=.56, verts=()):
    nc = len(lignes[0]) - 1
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w0), f(-len(lignes) * h))]
    for i, ligne in enumerate(lignes):
        y = -(i + .5) * h
        s.append(r"\node[text=otInk,petit] at (%s,%s) {%s};" % (f(w0 / 2), f(y), ligne[0]))
        for j, v in enumerate(ligne[1:]):
            c = VERT if (i, j) in verts else "otInk"
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f(w0 + (j + .5) * w), f(y), v))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(w0 + nc * w), f(-len(lignes) * h)))
    for i in range(1, len(lignes)):
        s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(w0 + nc * w), f(-i * h)))
    for j in range(nc):
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,0) -- (%s,%s);" % (f(w0 + j * w), f(w0 + j * w), f(-len(lignes) * h)))
    return s


FIGURES["tr2528_q2"] = _tz(*_table([["pliages"] + ["$%d$" % k for k in range(8)], ["couches"] + ["$%d$" % 2 ** k for k in range(8)]],
                                   verts={(1, 7)}),
                           r"\node[anchor=north west,text=%s] at (0,-1.25) {$7$ pliages : $2^7 = 128$ couches, soit $12{,}8$ mm};" % VERT)
FIGURES["tr2528_q5"] = _tz(*_table([["$n$"] + ["$%d$" % k for k in range(10, 15)],
                                    [r"$2^n$"] + [r"$%s$" % ("{:,}".format(2 ** k).replace(",", r"\,")) for k in range(10, 15)]],
                                   w=1.25, verts={(1, 4)}),
                           r"\node[anchor=north west,text=%s] at (0,-1.25) {il faut $2^n > 10\,000$ : $14$ pliages};" % VERT)

# ---------------------------------------------------------------- 2529
FIGURES["tr2529_q1"] = _tz(*_table([[r"puissance", r"$10^0$", r"$10^1$", r"$10^3$", r"$10^6$"],
                                    [r"écriture", r"$1$", r"$10$", r"$1\,000$", r"$1\,000\,000$"],
                                    [r"zéros", r"$0$", r"$1$", r"$3$", r"$6$"]], w=1.6))
FIGURES["tr2529_q4"] = _tz(*_zeros([(r"$10^4 \times 10^3 =$", "10000000", 7, r"$= 10^{4 + 3} = 10^7$")]),
                           r"\node[anchor=north west,text=otInk,petit] at (-2.4,-.45) {un $1$ suivi de $4 + 3 = 7$ zéros (en vert)};")
FIGURES["tr2529_q5"] = _pile([(r"$\dfrac{10^5}{10^2} = \dfrac{100\,000}{100}$", "otNavy"), (r"$1\,000 = 10^3$", VERT)],
                             [r"on enlève $2$ zéros : $5 - 2 = 3$"], dy=1.55)

# ---------------------------------------------------------------- 2530 : la virgule
FIGURES["tr2530_q3"] = virgule([(r"$72 \times 10^{-3}$", ["0", "0", "7", "2"], 3, 0, r"$= 0{,}072$", VERT, r"$3$ rangs vers la gauche", {0, 1})])
FIGURES["tr2530_q4"] = virgule([(r"$0{,}6 \times 10^{4}$", ["0", "6", "0", "0", "0"], 0, 4, r"$= 6\,000$", VERT, r"$4$ rangs vers la droite", {2, 3, 4})])
FIGURES["tr2530_q5"] = virgule([(r"$4{,}7 \to 47\,000$", ["4", "7", "0", "0", "0"], 0, 4, r"$n = 4$", VERT, r"$4$ rangs vers la droite", {2, 3, 4})])
FIGURES["tr2530_q6"] = virgule([(r"$2{,}5 \to 0{,}000\,25$", ["0", "0", "0", "0", "2", "5"], 4, 0, r"$n = -4$", VERT, r"$4$ rangs vers la gauche", {0, 1, 2, 3})])

# ---------------------------------------------------------------- 2531 : corriger le premier facteur
FIGURES["tr2531_q4"] = _pile([(r"$32 \times 10^4$", "otNavy"), (r"$3{,}2 \times 10^1 \times 10^4$", "otNavy"), (r"$3{,}2 \times 10^5$", VERT)],
                             [r"$32 = 3{,}2 \times 10$", r"on ajoute les exposants"])
FIGURES["tr2531_q5"] = _pile([(r"$0{,}8 \times 10^3$", "otNavy"), (r"$8 \times 10^{-1} \times 10^3$", "otNavy"), (r"$8 \times 10^2$", VERT)],
                             [r"$0{,}8 = 8 \times 10^{-1}$", r"$-1 + 3 = 2$"])
FIGURES["tr2531_q6"] = _pile([(r"$0{,}056 \times 10^{-3}$", "otNavy"), (r"$5{,}6 \times 10^{-2} \times 10^{-3}$", "otNavy"), (r"$5{,}6 \times 10^{-5}$", VERT)],
                             [r"$0{,}056 = 5{,}6 \times 10^{-2}$", r"$-2 + (-3) = -5$"])

# ---------------------------------------------------------------- 2532 : préfixes
FIGURES["tr2532_q3"] = _pile([(r"$5$ GHz", "otNavy"), (r"$5 \times 10^9$ Hz", VERT)], [r"giga $= 10^9$"])
FIGURES["tr2532_q5"] = _pile([(r"$80$ nm", "otNavy"), (r"$80 \times 10^{-9}$ m", "otNavy"), (r"$8 \times 10^{-8}$ m", VERT)],
                             [r"nano $= 10^{-9}$", r"$80 = 8 \times 10^1$ : $1 + (-9) = -8$"])

# ---------------------------------------------------------------- 2533
FIGURES["tr2533_q1"] = _groupe(r"$3 \times 2 = 6$", r"$10^4 \times 10^5 = 10^9$", r"$6 \times 10^9$", r"$6 \times 10^9$ : déjà scientifique")
FIGURES["tr2533_q3"] = _groupe(r"$9 : 3 = 3$", r"$10^8 : 10^2 = 10^6$", r"$3 \times 10^6$", r"$3 \times 10^6$ : déjà scientifique")


def _ranger():
    U = 2.4 / 1e-3
    X = lambda v: U * v
    s = [r"\draw[axe] (-.2,0) -- (%s,0);" % f(X(2.5e-3) + .3)]
    for k in range(6):
        v = k * 0.5e-3
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X(v)), f(X(v))))
    s.append(r"\node[anchor=north,text=otMuted,petit] at (0,-.12) {$0$};")
    s.append(r"\node[anchor=north,text=otMuted,petit] at (%s,-.12) {$10^{-3}$};" % f(X(1e-3)))
    s.append(r"\node[anchor=north,text=otMuted,petit] at (%s,-.12) {$2 \times 10^{-3}$};" % f(X(2e-3)))
    for v, t, h in ((5e-4, r"$5 \times 10^{-4}$", .25), (1.5e-3, r"$1{,}5 \times 10^{-3}$", .25), (2e-3, r"$2 \times 10^{-3}$", .95)):
        s.append(r"\fill[%s] (%s,0) circle (2.3pt);" % (VERT, f(X(v))))
        if h > .5:
            s.append(r"\draw[%s,line width=.4pt] (%s,.1) -- (%s,%s);" % (VERT, f(X(v)), f(X(v)), f(h - .05)))
        s.append(r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (VERT, f(X(v)), f(h), t))
    return _tz(*s)


FIGURES["tr2533_q6"] = _ranger()

# ---------------------------------------------------------------- 2534
FIGURES["tr2534_q3"] = _pile([(r"$C = \dfrac{10^{6} \times 10^{-2}}{10^{-5}}$", "otNavy"), (r"$C = \dfrac{10^{4}}{10^{-5}}$", "otNavy"),
                              (r"$C = 10^{4 - (-5)} = 10^{9}$", VERT)], [r"$6 + (-2) = 4$", r"soustraire $-5$, c'est ajouter $5$"], dy=1.55)
FIGURES["tr2534_q5"] = _groupe(r"$\dfrac{3 \times 8}{6} = 4$", r"$\dfrac{10^{5} \times 10^{-2}}{10^{-4}} = 10^{7}$", r"$4 \times 10^7$",
                               r"$E = 4 \times 10^7 = 40\,000\,000$")

# ---------------------------------------------------------------- 2537
FIGURES["tr2537_q1"] = _tz(*_signe_puissance("-3", 4, "81", r"$A = (-3)^4$ : $4$ facteurs négatifs, pair : positif"),
                           r"\node[anchor=west,text=otInk] at (-.4,-1.6) {$B = -3^4 = -(3 \times 3 \times 3 \times 3) = -81$};",
                           r"\node[anchor=west,text=otInk,petit] at (-.4,-2.2) {sans parenthèses, la puissance ne porte que sur $3$};")
FIGURES["tr2537_q4"] = _pile([(r"$E = (5 - 7)^3 \times 10^2$", "otNavy"), (r"$E = (-2)^3 \times 100$", "otNavy"), (r"$E = -8 \times 100 = -800$", VERT)],
                             [r"la parenthèse d'abord", r"exposant impair : négatif"])

# ---------------------------------------------------------------- 2539 : densités
FIGURES["tr2539_q2"] = _pile([(r"$\dfrac{6{,}8 \times 10^{7}}{5{,}5 \times 10^{5}}$", "otNavy"), (r"$\approx 1{,}236 \times 10^{2}$", "otNavy"),
                              (r"$\approx 124$ hab./km²", VERT)], [r"habitants $:$ km²", r"$10^2 = 100$"], dy=1.8)
FIGURES["tr2539_q5"] = _barres_h([("Monde", 54, r"$54$"), ("France", 124, r"$124$"), ("Inde", 438, r"$438$ hab./km²")], .0105,
                                 r"$54 < 124 < 438$")

# ---------------------------------------------------------------- 2540
FIGURES["tr2540_q1"] = _tz(*_zeros([(r"$10^3 \times 10^4 =$", "10000000", 7, r"$= 10^{7}$, pas $10^{12}$")]),
                           r"\node[anchor=north west,text=otInk,petit] at (-2.4,-.45) {$3 + 4 = 7$ zéros : on additionne les exposants};")
FIGURES["tr2540_q5"] = _tz(*_signe_puissance("-3", 2, "9", r"deux facteurs négatifs : produit positif"))

# ---------------------------------------------------------------- 2541 : Proxima
FIGURES["tr2541_q1"] = _pile([(r"$6 \times 10^{4}$ km/h $\times 24$ h", "otNavy"), (r"$144 \times 10^{4}$ km", "otNavy"), (r"$1{,}44 \times 10^{6}$ km", VERT)],
                             [r"$6 \times 24 = 144$", r"$144 = 1{,}44 \times 10^2$"])
FIGURES["tr2541_q4"] = _pile([(r"$\dfrac{4 \times 10^{13}}{5{,}256 \times 10^{8}}$", "otNavy"), (r"$\approx 0{,}761 \times 10^{5}$", "otNavy"),
                              (r"$\approx 76\,000$ ans", VERT)], [r"distance $:$ distance parcourue en un an", r"au millier d'années près"], dy=1.8)

# ---------------------------------------------------------------- 2542 : rapport des ordres de grandeur
def _girafe():
    s = [r"\draw[axe] (-.2,0) -- (6.4,0);"]
    for k in range(6):
        s += [r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(k * 1.2), f(k * 1.2)), r"\node[anchor=north,text=otMuted,petit] at (%s,-.12) {$10^{%d}$};" % (f(k * 1.2), k)]
    s += [r"\fill[otNavy] (1.2,0) circle (2.4pt);", r"\node[anchor=south,text=otNavy] at (1.2,.15) {girafe};",
          r"\fill[otNavy] (4.8,0) circle (2.4pt);", r"\node[anchor=south,text=otNavy] at (4.8,.15) {Everest};",
          r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (1.2,.65) to[bend left=25] node[above,text=otGreenDark] {$\times 10^{4 - 1} = \times 10^3$} (4.8,.65);"]
    return _tz(*s)


FIGURES["tr2542_q4"] = _girafe()

# ---------------------------------------------------------------- 2544 : film 4K
FIGURES["tr2544_q1"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (3.84,2.16);",
                           r"\draw[otNavy!25,line width=.3pt,step=.24] (0,0) grid (3.84,2.16);",
                           r"\node[anchor=north,text=otInk] at (1.92,-.08) {$3\,840$ pixels};",
                           r"\node[anchor=west,text=otInk] at (3.92,1.08) {$2\,160$ pixels};",
                           r"\node[anchor=north,text=%s] at (1.92,-.6) {$3\,840 \times 2\,160 = 8\,294\,400 \approx 8{,}3 \times 10^{6}$ pixels};" % VERT)
FIGURES["tr2544_q3"] = _pile([(r"une image : $24\,883\,200$ octets", "otNavy"), (r"$\times 60$ images par seconde", "otNavy"),
                              (r"$1\,492\,992\,000 \approx 1{,}5 \times 10^{9}$ octets", VERT)], ["", ""])

# ---------------------------------------------------------------- 2545 : la plage
FIGURES["tr2545_q1"] = _pile([(r"$V = 3\,000 \times 50 \times 2$", "otNavy"), (r"$V = 300\,000$ m³", "otNavy"), (r"$V = 3 \times 10^{5}$ m³", VERT)],
                             [r"$3$ km $= 3\,000$ m", r"notation scientifique"])
FIGURES["tr2545_q3"] = _pile([(r"$\dfrac{3 \times 10^{5}}{10^{-9}}$", "otNavy"), (r"$3 \times 10^{5 - (-9)}$", "otNavy"), (r"$3 \times 10^{14}$ grains", VERT)],
                             [r"volume de la plage $:$ volume d'un grain", r"soustraire $-9$, c'est ajouter $9$"], dy=1.8)

# ---------------------------------------------------------------- 2546 : le signal
def _signal():
    s = [r"\fill[otSky] (-3,-.4) arc[start angle=180,end angle=0,x radius=3,y radius=.8] -- cycle;",
         r"\draw[otNavy,line width=.9pt] (-3,-.4) arc[start angle=180,end angle=0,x radius=3,y radius=.8];",
         r"\node[text=otNavy,petit] at (0,-.05) {Terre (rayon non à l'échelle)};",
         r"\fill[otOrange!85!black] (0,3.0) circle (3pt);", r"\node[anchor=south,text=otInk] at (0,3.1) {satellite};",
         r"\draw[otNavy,line width=.8pt] (-1.6,.28) -- (-1.6,.55);", r"\draw[otNavy,line width=.8pt] (1.6,.28) -- (1.6,.55);",
         r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (-1.6,.6) -- (-.1,2.92);",
         r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (.1,2.92) -- (1.6,.6);",
         r"\node[anchor=east,text=otGreenDark] at (-.95,1.85) {$3{,}6 \times 10^4$ km};",
         r"\node[anchor=west,text=otGreenDark] at (.95,1.85) {$3{,}6 \times 10^4$ km};",
         r"\node[anchor=north,text=otGreenDark] at (0,-.55) {$\dfrac{7{,}2 \times 10^{4}}{3 \times 10^{5}} = 0{,}24$ s};"]
    return _tz(*s)


FIGURES["tr2546_q5"] = _signal()

# ---------------------------------------------------------------- 2547 : réacteur
FIGURES["tr2547_q2"] = _pile([(r"$1{,}3 \times 10^{6}$ kW $\times 8\,760$ h", "otNavy"), (r"$(1{,}3 \times 8{,}76) \times 10^{9}$", "otNavy"),
                              (r"$\approx 1{,}14 \times 10^{10}$ kWh", VERT)], [r"$8\,760 = 8{,}76 \times 10^3$", ""])


def _reacteurs():
    s = [r"\draw[axe] (-.2,0) -- (5.2,0);"]
    for k, v in enumerate((38, 39, 40, 41)):
        s += [r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(k * 1.5), f(k * 1.5)), r"\node[anchor=north,text=otMuted,petit] at (%s,-.12) {$%d$};" % (f(k * 1.5), v)]
    s += [r"\fill[otOrange!85!black] (2.25,0) circle (2.4pt);", r"\node[anchor=south,text=%s] at (2.25,.15) {besoin : $39{,}5$};" % ORANGE,
          r"\fill[otGreenDark] (3.0,0) circle (2.6pt);", r"\node[anchor=north,text=%s] at (3.0,-.55) {$39$ ne suffisent pas : il en faut $40$};" % VERT]
    return _tz(*s)


FIGURES["tr2547_q4"] = _reacteurs()

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2527"] = _tz(*_cases(["a", "a", "a", r"\cdots", "a"]),
                           *_accol(-.36, 4 * 1.08 + .36, -.38, r"$n$ facteurs : on écrit $a^n$", "otNavy"))
FIGURES["tr_en2530"] = _tz(*[r"\draw[otNavy!55,line width=.6pt,fill=otSky] (%s,-.56) rectangle (%s,0);" % (f(k * 1.6), f((k + 1) * 1.6)) for k in range(6)],
                           *[r"\node[text=otInk,petit] at (%s,-.28) {%s};" % (f((k + .5) * 1.6), n) for k, n in enumerate(
                               ["milliers", "centaines", "dizaines", "unités", "dixièmes", "centièmes"])],
                           r"\fill[otOrange!85!black] (6.4,-.62) circle (2.6pt);",
                           r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (6.4,.25) -- (8.6,.25);",
                           r"\node[anchor=south,text=otGreenDark,petit] at (7.5,.45) {$\times 10^{n}$ : la virgule va à droite};",
                           r"\draw[otOrange!85!black,line width=.9pt,-{Stealth[length=2mm]}] (6.4,-.95) -- (4.2,-.95);",
                           r"\node[anchor=north,text=otOrange!85!black,petit] at (5.3,-1.15) {$\times 10^{-n}$ : la virgule va à gauche};")
FIGURES["tr_en2531"] = _tz(r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,inner sep=7pt,font=\Large] (a) at (0,0) {$a$};",
                           r"\node[font=\Large] at (.95,0) {$\times\, 10$};",
                           r"\node[draw=otOrange!85!black,fill=otOrange!14,line width=.9pt,rounded corners=3pt,inner sep=4pt] (n) at (1.75,.32) {$n$};",
                           r"\node[anchor=north,text=otNavy,align=center,petit] at (0,-.45) {$1 \leq a < 10$\\un seul chiffre\\non nul avant la virgule};",
                           r"\node[anchor=west,text=%s,align=left,petit] at (2.2,.32) {$n$ : entier relatif\\(positif, nul ou négatif)};" % ORANGE)


def _km2():
    s = [r"\draw[otNavy,line width=.9pt,fill=otSky] (0,0) rectangle (2,2);", r"\node[anchor=north,text=otInk] at (1,-.05) {$1$ km²};"]
    import random
    rnd = random.Random(7)
    for _ in range(26):
        s.append(r"\fill[otNavy!70] (%s,%s) circle (1.3pt);" % (f(.15 + rnd.random() * 1.7), f(.15 + rnd.random() * 1.7)))
    s.append(r"\node[anchor=west,text=otInk,align=left] at (2.3,1) {densité de population :\\nombre d'habitants par km²};")
    return _tz(*s)


FIGURES["tr_en2539"] = _km2()
FIGURES["tr_en2540"] = _tz(r"\filldraw[fill=otSky!40,draw=otNavy!60,line width=.6pt,rounded corners=3pt] (-.3,.45) rectangle (8.3,-4.4);",
                           r"\node[anchor=west,text=otNavy,petit] at (-.1,.15) {copie d'un élève};",
                           *[r"\node[anchor=west,text=otInk] at (.2,%s) {%s};" % (f(-.42 - .6 * k), t) for k, t in enumerate([
                               r"1. $10^3 \times 10^4 = 10^{12}$", r"2. $2^3 = 6$", r"3. $3{,}5 \times 10^{-2} = 350$",
                               r"4. $45 \times 10^3$ est la notation scientifique de $45\,000$", r"5. $(-3)^2 = -9$",
                               r"6. $10^{-2}$ est un nombre négatif", r"7. $\dfrac{10^5}{10^{-2}} = 10^3$"])],
                           *[r"\node[text=%s,font=\bfseries] at (7.95,%s) {$\times$};" % (ORANGE, f(-.42 - .6 * k)) for k in range(7)])
FIGURES["tr_en2541"] = _tz(r"\fill[otNavy] (0,0) circle (4pt);", r"\node[anchor=north,text=otNavy] at (0,-.15) {Terre};",
                           r"\fill[otOrange!85!black] (6.4,0) circle (5pt);", r"\node[anchor=north,text=%s] at (6.4,-.15) {Proxima du Centaure};" % ORANGE,
                           r"\draw[otMuted,line width=.6pt,dash pattern=on 3pt off 2pt] (.2,0) -- (6.2,0);",
                           r"\draw[{Stealth[length=2mm]}-{Stealth[length=2mm]},otMuted,line width=.7pt] (0,.55) -- (6.4,.55);",
                           r"\node[anchor=south,text=otInk] at (3.2,.6) {$4 \times 10^{13}$ km};",
                           r"\draw[otNavy,line width=.9pt,-{Stealth[length=2mm]}] (1.0,-.75) -- (2.4,-.75);",
                           r"\node[anchor=west,text=otNavy] at (2.5,-.75) {sonde : $6 \times 10^{4}$ km/h};")
FIGURES["tr_en2544"] = _tz(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (3.84,2.16);",
                           r"\draw[otNavy,line width=1.4pt] (1.6,0) -- (1.4,-.35) (2.24,0) -- (2.44,-.35) (1.2,-.35) -- (2.64,-.35);",
                           r"\node[anchor=south,text=otInk] at (1.92,2.2) {$3\,840$ pixels};",
                           r"\node[anchor=west,text=otInk] at (3.92,1.08) {$2\,160$ pixels};",
                           r"\node[anchor=north west,text=otInk,align=left,petit] at (4.0,.55) {$3$ octets par pixel\\$60$ images par seconde};")
FIGURES["tr_en2547"] = _tz(r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,inner sep=6pt,align=center] at (0,0) {réacteur\\[2pt]$1{,}3$ GW};",
                           r"\node[anchor=west,text=otInk,align=left,petit] at (1.5,0) {$1$ GW $= 10^{9}$ W\\$1$ kW $= 10^{3}$ W\\$1$ an $= 8\,760$ h};")

# ---------------------------------------------------------------- cours
FIGURES["tr_cours_produit10"] = _tz(*_cases(["10", "10"]), r"\node[text=otInk] at (1.62,0) {$\times$};",
                                    r"\begin{scope}[xshift=2.16cm]", *_cases(["10", "10", "10"]), r"\end{scope}",
                                    *_accol(-.36, 1.08 + .36, -.38, r"$10^2$", "otNavy"),
                                    *_accol(2.16 - .36, 2.16 + 2 * 1.08 + .36, -.38, r"$10^3$", "otNavy"),
                                    r"\node[anchor=west,text=%s] at (4.85,0) {$= 10^{2 + 3} = 10^5$};" % VERT,
                                    r"\node[anchor=north,text=%s,petit] at (2.3,-1.05) {$2 + 3 = 5$ facteurs égaux à $10$};" % VERT)
FIGURES["tr_cours_puissances10"] = _tz(*_table([[r"$10^{9}$", r"un milliard"], [r"$10^{6}$", r"un million"], [r"$10^{3}$", r"mille"],
                                                [r"$10^{0}$", r"un"], [r"$10^{-3}$", r"un millième"], [r"$10^{-6}$", r"un millionième"],
                                                [r"$10^{-9}$", r"un milliardième"]], w=3.0, w0=1.3))
FIGURES["tr_cours_ns_calcul"] = _groupe(r"$4 \times 5 = 20$", r"$10^{3} \times 10^{-7} = 10^{-4}$", r"$20 \times 10^{-4}$",
                                        r"$2 \times 10^{-3}$ (on corrige $20$)")
FIGURES["tr_cours_parentheses"] = _tz(r"\node[anchor=west,text=otInk] at (0,0) {$-3^2 = -\underbrace{(3 \times 3)}_{9} = -9$};",
                                      r"\node[anchor=west,text=otInk] at (4.6,0) {$(-3)^2 = \underbrace{(-3) \times (-3)}_{\text{pair : positif}} = 9$};")
