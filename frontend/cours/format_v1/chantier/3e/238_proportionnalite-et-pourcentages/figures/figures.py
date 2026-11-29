# -*- coding: utf-8 -*-
"""Figures de la notion « Proportionnalité et pourcentages » (3e), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = éléments
de réponse (corrigés), orange = éléments d'alerte (partie fixe, etc.).
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=0pt,text=otMuted},
  case/.style={draw=otNavy,line width=.7pt,minimum height=.75cm,inner sep=2pt,text=otInk},
  valeur/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=2pt,minimum height=.8cm,minimum width=1.75cm,text=otInk},
  valeurV/.style={valeur,draw=otGreenDark,fill=otGreen!15,text=otGreenDark},
  fl/.style={otNavy,line width=.9pt,-{Stealth[length=2.3mm]}},
  flV/.style={otGreenDark,line width=.9pt,-{Stealth[length=2.3mm]}},
  flO/.style={otOrange!85!black,line width=.9pt,-{Stealth[length=2.3mm]}},
  accol/.style={decorate,decoration={brace,amplitude=5pt},otMuted,line width=.7pt},
}
"""


def figure(corps, opt="line cap=round"):
    return "\n".join([r"\begin{tikzpicture}[%s]" % opt] + corps + [r"\end{tikzpicture}"])


def axe(opts, corps):
    return "\n".join([r"\begin{tikzpicture}", r"\begin{axis}[otWeb, %s]" % opts] + corps
                     + [r"\end{axis}", r"\end{tikzpicture}"])


LAB = (r"every axis x label/.style={at={(current axis.right of origin)},anchor=north east,yshift=-15pt,"
       r"font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},"
       r"every axis y label/.style={at={(current axis.above origin)},anchor=south west,"
       r"font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted}")


# ================================================================== TABLEAU DE PROPORTIONNALITÉ
def tableau(entetes, l1, l2, coef, vert=False):
    w0, w, h = 2.6, 1.25, .75
    s = []
    x = 0
    for r, (ent, ligne) in enumerate(((entetes[0], l1), (entetes[1], l2))):
        y = -r * h
        s.append(r"\fill[otSky] (0,%.2f) rectangle (%.2f,%.2f);" % (y, w0, y - h))
        s.append(r"\node[txt,text=otNavy] at (%.2f,%.2f) {%s};" % (w0 / 2, y - h / 2, ent))
        for k, v in enumerate(ligne):
            s.append(r"\node[text=otInk] at (%.2f,%.2f) {$%s$};" % (w0 + (k + .5) * w, y - h / 2, v))
    n = len(l1)
    W = w0 + n * w
    s += [r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%.2f,%.2f);" % (W, -2 * h),
          r"\draw[otNavy,line width=.7pt] (0,%.2f) -- (%.2f,%.2f);" % (-h, W, -h)]
    for k in range(n):
        s.append(r"\draw[otNavy,line width=.7pt] (%.2f,0) -- (%.2f,%.2f);" % (w0 + k * w, w0 + k * w, -2 * h))
    st = "flV" if vert else "fl"
    c = "otGreenDark" if vert else "otNavy"
    s += [r"\draw[%s] (%.2f,%.2f) to[out=0,in=0,looseness=1.6] (%.2f,%.2f);" % (st, W + .1, -h / 2, W + .1, -1.5 * h),
          r"\node[text=%s,anchor=west] at (%.2f,%.2f) {$\times %s$};" % (c, W + .62, -h, coef)]
    return figure(s)


FIGURES = {}
FIGURES["cours_tableau"] = tableau(("masse (kg)", "prix (€)"), ("2", "5", "8"), ("7", "17{,}5", "28"), "3{,}5")
FIGURES["ex2234_corrige"] = tableau(("masse (kg)", "prix (€)"), ("2", "5", "8", "11"), ("7", "17{,}5", "28", "38{,}5"), "3{,}5", vert=True)


# ================================================================== CHAÎNES DE COEFFICIENTS
def chaine(vals, coefs, retour=None, glob=None, vert_fin=False, y=0, dx=3.2, notes=None):
    """vals : valeurs en boîtes ; coefs : étiquettes des flèches du haut ;
    retour : étiquette de la flèche de retour (dernier -> premier) ; glob : flèche globale (premier -> dernier)."""
    s = []
    for i, v in enumerate(vals):
        st = "valeurV" if (vert_fin and i == len(vals) - 1) else "valeur"
        s.append(r"\node[%s] (v%d%s) at (%.2f,%.2f) {%s};" % (st, i, "a" if y == 0 else "b", i * dx, y, v))
    t = "a" if y == 0 else "b"
    for i, c in enumerate(coefs):
        col, st = (("otGreenDark", "flV") if c.startswith("!") else ("otNavy", "fl"))
        c = c.lstrip("!")
        s.append(r"\draw[%s] (v%d%s.north) to[bend left=38] node[midway,above=2pt,text=%s] {%s} (v%d%s.north);"
                 % (st, i, t, col, c, i + 1, t))
    if retour:
        col, st = (("otGreenDark", "flV") if retour.startswith("!") else ("otOrange!85!black", "flO"))
        s.append(r"\draw[%s] (v%d%s.south) to[bend left=38] node[midway,below=2pt,text=%s] {%s} (v0%s.south);"
                 % (st, len(vals) - 1, t, col, retour.lstrip("!"), t))
    if glob:
        s.append(r"\draw[flV] (v0%s.south) to[bend right=22] node[midway,below=2pt,text=otGreenDark] {%s} (v%d%s.south);"
                 % (t, glob, len(vals) - 1, t))
    return s


FIGURES["cours_coef"] = figure(chaine(("$75$ €", "$81$ €"), ("hausse de $8\\ \\%$ : $\\times 1{,}08$",),
                                      retour="retour : $\\div 1{,}08$", dx=4.6))
FIGURES["cours_successives"] = figure(chaine(("$100$", "$120$", "$96$"), ("$+20\\ \\%$ : $\\times 1{,}2$", "$-20\\ \\%$ : $\\times 0{,}8$"),
                                             glob="$\\times 0{,}96$ : baisse de $4\\ \\%$", vert_fin=True, dx=3.5))
FIGURES["ex2236_corrige"] = figure(
    chaine(("$64$ €", "$48$ €"), ("!$-25\\ \\%$ : $\\times 0{,}75$",), vert_fin=True, dx=4.2)
    + [r"\begin{scope}[xshift=0cm]"]
    + chaine(("$160$", "$184$"), ("!$\\times 1{,}15$ : $+15\\ \\%$",), vert_fin=True, dx=4.2, y=-2.7)
    + [r"\end{scope}",
       r"\node[petit,anchor=east] at (-1.1,0) {sac};",
       r"\node[petit,anchor=east] at (-1.1,-2.7) {effectif};"])
FIGURES["ex2240_corrige"] = figure(
    chaine(("$75$ €", "$81$ €"), ("$+8\\ \\%$ : $\\times 1{,}08$",), retour="!$\\div 1{,}08$", dx=4.2)
    + chaine(("$120$ €", "$84$ €"), ("$-30\\ \\%$ : $\\times 0{,}7$",), retour="!$\\div 0{,}7$", dx=4.2, y=-4))
FIGURES["ex2241_corrige"] = figure(chaine(("$250$ €", "$225$ €", "$180$ €"), ("$\\times 0{,}9$", "$\\times 0{,}8$"),
                                          glob="$\\times 0{,}72$ : baisse de $28\\ \\%$", vert_fin=True, dx=3.2))
FIGURES["ex2253_corrige"] = figure(chaine(("$2{,}5$ M", "$2$ M", "$2{,}4$ M"), ("$-20\\ \\%$ : $\\times 0{,}8$", "$+20\\ \\%$ : $\\times 1{,}2$"),
                                          glob="$\\times 0{,}96$ : baisse de $4\\ \\%$", vert_fin=True, dx=3.5))


# ================================================================== GRAPHIQUES
def graphe_cours():
    return axe(
        r"width=5.8cm, height=5cm, xmin=0, xmax=8.6, ymin=0, ymax=13.4, xtick={1,...,8}, ytick={2,4,...,12},"
        r"xlabel={}, ylabel={}",
        [r"\addplot[courbe,domain=0:8] {1.5*x};",
         r"\addplot[otOrange!85!black,line width=1.35pt,domain=0:8] {.75*x+4};",
         r"\fill[otOrange!85!black] (axis cs:0,4) circle (2.4pt);",
         r"\node[text=otNavy,anchor=west,font=\otMedium\fontsize{8.5}{10}\selectfont] at (axis cs:8.2,12) {proportionnel};",
         r"\node[text=otOrange!80!black,anchor=west,font=\otMedium\fontsize{8.5}{10}\selectfont] at (axis cs:8.2,10) {non proportionnel};"])


FIGURES["cours_graphique"] = graphe_cours()


def graphe_2238():
    return axe(
        r"width=7cm, height=5cm, xmin=0, xmax=320, ymin=0, ymax=20, xtick={50,100,...,300}, ytick={3,6,...,18},"
        r"xlabel={distance (km)}, ylabel={essence (L)}," + LAB,
        [r"\addplot[courbe,domain=0:300] {0.06*x};",
         r"\fill[otGreenDark] (axis cs:100,6) circle (2.5pt);",
         r"\fill[otGreenDark] (axis cs:150,9) circle (2.5pt);",
         r"\fill[otGreenDark] (axis cs:250,15) circle (2.5pt);",
         r"\node[text=otGreenDark,anchor=north west] at (axis cs:104,5.6) {$(100\,;6)$};",
         r"\node[text=otGreenDark,anchor=north west] at (axis cs:154,8.6) {$(150\,;9)$};",
         r"\node[text=otGreenDark,anchor=north west] at (axis cs:254,14.6) {$(250\,;15)$};",
         r"\fill[otGreenDark] (axis cs:0,0) circle (2.5pt);"])


FIGURES["ex2238_corrige"] = graphe_2238()


def graphe_2243():
    pts = "".join("(%d,%d)" % (n, 5 + 2 * n) for n in range(1, 7))
    return axe(
        r"width=6cm, height=5.2cm, xmin=0, xmax=7, ymin=0, ymax=19, xtick={1,...,6}, ytick={5,10,15},"
        r"xlabel={colis}, ylabel={coût (€)}," + LAB,
        [r"\draw[otNavy!45,line width=1pt,dash pattern=on 4pt off 2.5pt] (axis cs:0,5) -- (axis cs:6.6,18.2);",
         r"\addplot[only marks,mark=*,mark size=2.4pt,otNavy] coordinates {%s};" % pts,
         r"\fill[otOrange!85!black] (axis cs:0,5) circle (2.6pt);",
         r"\node[text=otOrange!80!black,anchor=west,font=\otMedium\fontsize{8.5}{10}\selectfont] at (axis cs:.25,2.6) {frais fixes : $5$ € pour $0$ colis};",
         r"\node[text=otGreenDark,anchor=north west,align=left,font=\otMedium\fontsize{8.5}{10}\selectfont] at (axis cs:3.4,7.4) {la droite ne passe\\pas par l'origine};"])


FIGURES["ex2243_corrige"] = graphe_2243()


def graphe_2245(corr):
    c = [r"\addplot[%s,domain=0:6] {2*x};" % ("otGreenDark,line width=1.6pt" if corr else "courbe"),
         r"\addplot[courbe,domain=0:6] {.5*x+4};",
         r"\addplot[courbe,domain=0:6] {.25*x^2};",
         r"\node[text=%s,anchor=west] at (axis cs:6.15,12) {$\mathcal{D}_1$};" % ("otGreenDark" if corr else "otNavy"),
         r"\node[text=otNavy,anchor=west] at (axis cs:6.15,7) {$\mathcal{D}_2$};",
         r"\node[text=otNavy,anchor=west] at (axis cs:6.15,9) {$\mathcal{C}_3$};"]
    if corr:
        c += [r"\draw[guide] (axis cs:4,0) -- (axis cs:4,8) -- (axis cs:0,8);",
              r"\fill[otGreenDark] (axis cs:4,8) circle (2.6pt);",
              r"\node[text=otGreenDark,anchor=south east] at (axis cs:3.85,8.3) {$(4\,;8)$};"]
    return axe(
        r"width=6cm, height=5.6cm, xmin=0, xmax=6.6, ymin=0, ymax=13, xtick={1,...,6}, ytick={2,4,...,12}",
        c)


FIGURES["ex2245_enonce"] = graphe_2245(False)
FIGURES["ex2245_corrige"] = graphe_2245(True)


# ================================================================== RATIO
def ratio(corr):
    u = .95
    s = []
    for k in range(8):
        f = "otSky" if k < 3 else "otOrange!18"
        s.append(r"\fill[%s] (%.2f,0) rectangle (%.2f,.8);" % (f, k * u, (k + 1) * u))
        if corr:
            s.append(r"\node[text=otGreenDark] at (%.2f,.4) {$7$};" % ((k + .5) * u))
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%.2f,.8);" % (8 * u))
    for k in range(1, 8):
        w = "1.4pt" if k == 3 else ".6pt"
        s.append(r"\draw[otNavy,line width=%s] (%.2f,0) -- (%.2f,.8);" % (w, k * u, k * u))
    s += [r"\draw[accol] (0,.92) -- (%.2f,.92);" % (3 * u),
          r"\draw[accol] (%.2f,.92) -- (%.2f,.92);" % (3 * u, 8 * u),
          r"\draw[accol] (%.2f,-.12) -- (0,-.12);" % (8 * u)]
    if corr:
        s += [r"\node[text=otGreenDark,anchor=south] at (%.2f,1.2) {$3 \times 7 = 21$ billes};" % (1.5 * u),
              r"\node[text=otGreenDark,anchor=south] at (%.2f,1.2) {$5 \times 7 = 35$ billes};" % (5.5 * u),
              r"\node[text=otGreenDark,anchor=north] at (%.2f,-.42) {$8$ parts de $56 \div 8 = 7$ billes};" % (4 * u)]
    else:
        s += [r"\node[anchor=south] at (%.2f,1.2) {$3$ parts};" % (1.5 * u),
              r"\node[anchor=south] at (%.2f,1.2) {$5$ parts};" % (5.5 * u),
              r"\node[anchor=north] at (%.2f,-.42) {$56$ billes en tout};" % (4 * u)]
    return figure(s)


FIGURES["ex2237_enonce"] = ratio(False)
FIGURES["ex2237_corrige"] = ratio(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["cours_pommes"] = tableau(("masse (kg)", "prix (€)"), ("3", "1", "5"), ("7{,}20", "2{,}40", "12"), "2{,}4", vert=True)


def ratio_cours():
    u = 1.0
    s = []
    for k in range(5):
        fond = "otSky" if k < 2 else "otOrange!18"
        s.append(r"\fill[%s] (%.2f,0) rectangle (%.2f,.75);" % (fond, k * u, (k + 1) * u))
        s.append(r"\node[text=otGreenDark] at (%.2f,.375) {$7$ L};" % ((k + .5) * u))
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%.2f,.75);" % (5 * u))
    for k in range(1, 5):
        s.append(r"\draw[otNavy,line width=%s] (%.2f,0) -- (%.2f,.75);" % ("1.4pt" if k == 2 else ".6pt", k * u, k * u))
    s += [r"\draw[accol] (0,.87) -- (%.2f,.87);" % (2 * u),
          r"\draw[accol] (%.2f,.87) -- (%.2f,.87);" % (2 * u, 5 * u),
          r"\node[anchor=south] at (%.2f,1.15) {$2$ parts : \textcolor{otGreenDark}{$14$ L}};" % (1 * u),
          r"\node[anchor=south] at (%.2f,1.15) {$3$ parts : \textcolor{otGreenDark}{$21$ L}};" % (3.5 * u),
          r"\draw[accol] (%.2f,-.12) -- (0,-.12);" % (5 * u),
          r"\node[anchor=north] at (%.2f,-.42) {ratio $2 : 3$, soit $5$ parts de $35 \div 5 = 7$ L};" % (2.5 * u)]
    return figure(s)


FIGURES["cours_ratio"] = ratio_cours()


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["ex2246_corrige"] = figure(chaine(("$100$ €", "$80$ €", "$100$ €"),
                                          ("$-20\\ \\%$ : $\\times 0{,}8$", "!$+25\\ \\%$ : $\\times 1{,}25$"),
                                          glob="$0{,}8 \\times 1{,}25 = 1$ : retour au prix de départ", vert_fin=True, dx=3.5))


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _barre(n, segments, W=8.0, h=.6, haut=None, bas=()):
    """Barre en n parts égales ; segments = [(nombre de parts, couleur)] depuis la gauche ;
    bas = [(début, fin, texte, couleur)] accolades sous des groupes de parts."""
    c = W / n
    s, k = [], 0
    for nb, coul in segments:
        for _ in range(nb):
            s.append(r"\filldraw[fill=%s,draw=otNavy!45,line width=.4pt] (%s,0) rectangle (%s,%s);" % (coul, _f(k * c), _f((k + 1) * c), _f(h)))
            k += 1
    while k < n:
        s.append(r"\filldraw[fill=white,draw=otNavy!45,line width=.4pt] (%s,0) rectangle (%s,%s);" % (_f(k * c), _f((k + 1) * c), _f(h)))
        k += 1
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (_f(W), _f(h)))
    if haut:
        s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,%s) -- (%s,%s);" % (_f(h + .12), _f(W), _f(h + .12)))
        s.append(r"\node[anchor=south,text=otNavy] at (%s,%s) {%s};" % (_f(W / 2), _f(h + .35), haut))
    for a, b, t, coul in bas:
        s.append(r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] (%s,-.12) -- (%s,-.12);" % (coul, _f(a * c), _f(b * c)))
        s.append(r"\node[anchor=north,text=%s,align=center] at (%s,-.42) {%s};" % (coul, _f((a + b) * c / 2), t))
    return s


def _pile(etapes, ops, coul_fin="otGreenDark", dy=1.2):
    s = []
    for i, e in enumerate(etapes):
        c = coul_fin if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};" % (c, c, i, _f(-dy * i), e))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if o:
            s.append(r"\node[anchor=west,text=%s,font=%s] at (.25,%s) {%s};" % (ORANGE, PETIT, _f(-dy * i - dy / 2), o))
    return _tz(*s)


def _barres_h(items, u, bas=None):
    """Barres horizontales comparées : items = [(étiquette, valeur, texte, couleur)]."""
    s = []
    for k, (lab, v, t, coul) in enumerate(items):
        y = -k * .75
        s += [r"\node[anchor=east,text=otInk] at (-.15,%s) {%s};" % (_f(y + .2), lab),
              r"\fill[%s] (0,%s) rectangle (%s,%s);" % (coul, _f(y), _f(v * u), _f(y + .42)),
              r"\node[anchor=west,text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(v * u + .1), _f(y + .2), t)]
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,%s) {%s};" % (_f(max(v for _, v, _, _ in items) * u / 2), _f(-len(items) * .75 + .2), bas))
    return _tz(*s)


def _etiquette(x, titre, lignes, coul):
    return r"\node[draw=%s,line width=.9pt,rounded corners=4pt,inner sep=6pt,align=center,text=otInk] at (%s,0) {\textcolor{%s}{%s}\\[2pt]%s};" % (coul, _f(x), coul, titre, lignes)


def _recipient(x, w, H, niveaux, lab_bas):
    """Récipient : niveaux = [(hauteur, couleur, texte)] empilés depuis le fond."""
    s = [r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,0) -- (%s,0) -- (%s,%s);" % (_f(x), _f(H), _f(x), _f(x + w), _f(x + w), _f(H))]
    y = 0
    for h, coul, t in niveaux:
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (coul, _f(x + .04), _f(y + .02), _f(x + w - .04), _f(y + h)))
        if t:
            s.append(r"\node[text=otInk,font=%s] at (%s,%s) {%s};" % (PETIT, _f(x + w / 2), _f(y + h / 2), t))
        y += h
    s.append(r"\node[anchor=north,text=otNavy,align=center] at (%s,-.1) {%s};" % (_f(x + w / 2), lab_bas))
    return s


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_echelle"] = _tz(
    r"\node[anchor=east,text=otNavy] at (-.2,.9) {sur le plan};",
    r"\draw[otNavy,line width=2pt] (0,.9) -- (1,.9);", r"\node[anchor=south,text=otNavy] at (.5,1.0) {$1$ cm};",
    r"\node[anchor=east,text=otGreenDark] at (-.2,-.3) {dans la réalité};",
    r"\draw[otGreenDark,line width=2pt] (0,-.3) -- (7,-.3);", r"\node[anchor=north,text=otGreenDark] at (3.5,-.4) {$500$ cm $= 5$ m};",
    r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (1.2,.85) to[bend left=20] node[above,text=%s,font=%s] {$\times 500$} (5.0,-.15);" % (ORANGE, ORANGE, PETIT),
    r"\node[anchor=north,text=otMuted,font=%s] at (3.5,-.95) {échelle $\dfrac{1}{500}$ : la réalité est $500$ fois plus grande};" % PETIT)
FIGURES["tr_cours_pourcent"] = _tz(*_barre(10, [(3, "otGreen!45")], haut=r"$250$ : $10$ parts de $25$",
                                           bas=[(0, 3, r"$30\ \%$ : $3$ parts sur $10$, soit $75$", "otGreenDark")]))

# ---------------------------------------------------------------- énoncés
_s = []
for _k in range(4):
    _x = _k * 1.25
    _s += [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,0) rectangle (%s,1.4);" % (_f(_x), _f(_x + 1.0)),
           r"\draw[otNavy,line width=.6pt,dash pattern=on 1.5pt off 1.5pt] (%s,.1) -- (%s,1.3);" % (_f(_x + .15), _f(_x + .15))]
_s += [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otNavy,line width=.7pt] (0,-.12) -- (4.75,-.12);",
       r"\node[anchor=north,text=otNavy] at (2.375,-.42) {$4$ cahiers : $10{,}80$ €};"]
FIGURES["tr_en2233"] = _tz(*_s)
FIGURES["tr_en2238"] = _tz(
    r"\draw[otMuted,line width=3pt] (0,0) -- (7,0);", r"\draw[white,line width=.8pt,dash pattern=on 6pt off 5pt] (0,0) -- (7,0);",
    r"\draw[cote] (0,-.35) -- (7,-.35);", r"\node[coteTexte] at (3.5,-.35) {$100$ km};",
    r"\filldraw[fill=otOrange!30,draw=%s,line width=.8pt,rounded corners=2pt] (-.1,.3) rectangle (.7,1.3);" % ORANGE,
    r"\node[text=otInk] at (.3,.8) {$6$ L};",
    r"\node[anchor=west,text=otMuted,font=%s] at (1.0,.8) {essence consommée pour $100$ km};" % PETIT)
FIGURES["tr_en2242"] = _tz(*(_recipient(0, 1.8, 2.8, [(2.4, "otOrange!18", r"$4{,}5$ L")], "") + [
    r"\node[anchor=west,text=otInk,align=left] at (2.3,1.4) {sirop : eau : jus\\$= 1 : 6 : 3$};"]))
_s = [r"\node[draw=%s,fill=otOrange!15,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otInk] at (0,0) {frais fixes : $5$ €};" % ORANGE,
      r"\node[text=otMuted] at (1.75,0) {$+$};",
      r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otInk] at (3.6,0) {$2$ € par colis};"]
for _k in range(3):
    _s.append(r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.6pt] (%s,-1.15) rectangle (%s,-.65);" % (_f(2.95 + _k * .65), _f(3.45 + _k * .65)))
FIGURES["tr_en2243"] = _tz(*_s)
FIGURES["tr_en2247"] = _tz(_etiquette(0, r"article", r"$120$ €", "otNavy"), _etiquette(3.0, r"offre A", r"$-30$ €", ORANGE),
                           _etiquette(6.6, r"offre B", r"$-20\ \%$, puis\\bon de $10$ €", "otGreenDark"))
FIGURES["tr_en2248"] = _tz(*(_recipient(0, 1.3, 2.6, [(.5, "otOrange!45", r"$2$ L")], r"sirop") + [r"\node[text=otMuted] at (2.0,1.0) {$+$};"]
                             + _recipient(2.7, 1.3, 2.6, [(2.0, "otSky", r"$8$ L")], r"eau")
                             + [r"\node[anchor=west,text=otMuted,font=%s,align=left] at (4.4,1.3) {on veut ramener le sirop\\à $16\ \%%$ du mélange\\en ajoutant de l’eau};" % PETIT]))
FIGURES["tr_en2249"] = _tz(
    r"\filldraw[fill=otSky!50,draw=otNavy,line width=.9pt] (0,0) rectangle (8,2.6);",
    r"\node[anchor=north west,text=otNavy] at (.1,2.55) {collège : $720$ élèves};",
    r"\filldraw[fill=otOrange!20,draw=%s,line width=.8pt] (.3,.2) rectangle (3.9,2.0);" % ORANGE,
    r"\node[anchor=north west,text=%s,font=%s,align=left] at (.4,1.95) {association sportive :\\$45\ \%%$ du collège};" % (ORANGE, PETIT),
    r"\filldraw[fill=otGreen!35,draw=otGreenDark,line width=.8pt] (.45,.35) rectangle (2.65,.95);",
    r"\node[text=otGreenDark,font=%s] at (1.55,.65) {badminton};" % PETIT,
    r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (4.2,.65) {badminton : les $\dfrac{2}{9}$\\des inscrits};" % PETIT)
FIGURES["tr_en2252"] = _tz(_etiquette(0, r"stand P", r"$1{,}5$ kg : $4{,}80$ €", "otNavy"), _etiquette(4.0, r"stand Q", r"$2{,}3$ kg : $7{,}13$ €", "otGreenDark"))
_s = []
for _k, (_m, _v) in enumerate((("janvier", 2.5), ("février", 2.0), ("mars", 2.4))):
    _x = _k * 1.8
    _s += [r"\fill[otNavy!55] (%s,0) rectangle (%s,%s);" % (_f(_x), _f(_x + 1.0), _f(_v * 1.1)),
           r"\node[anchor=south,text=otNavy,font=%s] at (%s,%s) {$%s$ M};" % (PETIT, _f(_x + .5), _f(_v * 1.1 + .05), _f(_v).replace(".", "{,}")),
           r"\node[anchor=north,text=otInk,font=%s] at (%s,-.08) {%s};" % (PETIT, _f(_x + .5), _m)]
_s.append(r"\draw[otMuted,line width=.6pt] (-.2,0) -- (5.0,0);")
FIGURES["tr_en2253"] = _tz(*_s)

# ---------------------------------------------------------------- corrigés
FIGURES["tr2233_q1"] = _pile([r"$4$ cahiers : $10{,}80$ €", r"$1$ cahier : $2{,}70$ €", r"$7$ cahiers : $18{,}90$ €"], [r"$\div 4$", r"$\times 7$"])
FIGURES["tr2235_q3"] = _tz(*_barre(20, [(1, "otGreen!55")], haut=r"$480$ : $20$ parts de $24$",
                                   bas=[(0, 1, r"$5\ \%$ : $1$ part sur $20$, soit $24$", "otGreenDark")]))
_s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (5,.6);", r"\filldraw[fill=otGreen!45,draw=otNavy,line width=.8pt] (5,0) rectangle (7.5,.6);"]
_s += [r"\node[text=otNavy] at (2.5,.3) {$100\ \%$ : $60$};", r"\node[text=otGreenDark] at (6.25,.3) {$50\ \%$ : $30$};",
       r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.7pt] (0,-.12) -- (7.5,-.12);",
       r"\node[anchor=north,text=otGreenDark] at (3.75,-.42) {$150\ \%$ de $60$ : $60 + 30 = 90$};"]
FIGURES["tr2235_q4"] = _tz(*_s)
FIGURES["tr2237_q4"] = _tz(*_barre(9, [(4, "otSky"), (5, "otOrange!25")], haut=r"$72$ € : $9$ parts de $8$ €",
                                   bas=[(0, 4, r"$4$ parts : $32$ €", "otNavy"), (4, 9, r"$5$ parts : $40$ €", ORANGE)]))
FIGURES["tr2242_q2"] = _tz(*_barre(10, [(1, "otOrange!45"), (6, "otSky"), (3, "otGreen!40")], haut=r"$4{,}5$ L : $10$ parts de $0{,}45$ L",
                                   bas=[(0, 1, r"sirop\\$0{,}45$ L", ORANGE), (1, 7, r"eau : $6 \times 0{,}45 = 2{,}7$ L", "otNavy"),
                                        (7, 10, r"jus\\$1{,}35$ L", "otGreenDark")]))
FIGURES["tr2244_q3"] = _pile([r"réalité : $24$ m $= 2\,400$ cm", r"plan : $2\,400 \div 500 = 4{,}8$ cm"], [r"échelle $1/500$ : on divise par $500$"], dy=1.3)
FIGURES["tr2244_q4"] = _pile([r"$5$ cm $\leftrightarrow$ $15$ km $= 1\,500\,000$ cm", r"$\dfrac{5}{1\,500\,000} = \dfrac{1}{300\,000}$"],
                             [r"même unité, puis on simplifie par $5$"], dy=1.6)
FIGURES["tr2247_q2"] = _barres_h([(r"offre A", 90, r"$90$ €", "otNavy!55"), (r"offre B", 86, r"$86$ €", "otGreen!70")], .07,
                                 bas=r"l’offre B fait gagner $4$ €")
FIGURES["tr2248_q3"] = _tz(*(_recipient(0, 1.6, 3.4, [(.48, "otOrange!45", r"$2$ L"), (2.52, "otSky", r"$10{,}5$ L")], r"$12{,}5$ L") + [
    r"\node[anchor=west,text=otGreenDark,font=%s,align=left] at (2.0,1.6) {$16\ \%%$ de $V$ $= 2$ L\\$V = 2 \div 0{,}16 = 12{,}5$ L\\on ajoute $12{,}5 - 10 = 2{,}5$ L d’eau};" % PETIT]))
FIGURES["tr2249_q4"] = _tz(
    r"\draw[otNavy,line width=.9pt] (0,0) rectangle (8,2.7);",
    r"\fill[otOrange!20] (0,0) rectangle (3.6,2.7);", r"\fill[otGreen!45] (0,0) rectangle (3.6,.6);",
    r"\draw[otNavy,line width=.9pt] (0,0) rectangle (8,2.7);", r"\draw[%s,line width=.8pt] (3.6,0) -- (3.6,2.7);" % ORANGE,
    r"\draw[otGreenDark,line width=.8pt] (0,.6) -- (3.6,.6);",
    r"\draw[decorate,decoration={brace,amplitude=4pt},%s,line width=.7pt] (0,2.82) -- (3.6,2.82);" % ORANGE,
    r"\node[anchor=south,text=%s,font=%s] at (1.8,3.0) {$45\ \%%$ inscrits};" % (ORANGE, PETIT),
    r"\draw[decorate,decoration={brace,amplitude=3pt,mirror},otGreenDark,line width=.7pt] (3.72,0) -- (3.72,.6);",
    r"\node[anchor=west,text=otGreenDark,font=%s] at (3.95,.3) {$\tfrac{2}{9}$ des inscrits};" % PETIT,
    r"\node[anchor=north,text=otGreenDark] at (4,-.15) {$0{,}45 \times \dfrac{2}{9} = 0{,}1$ : $10\ \%$ du collège};")
FIGURES["tr2250_q3"] = _barres_h([(r"cyclistes avant", 96, r"$96$ ($12\ \%$)", "otNavy!55"), (r"cyclistes après", 120, r"$120$ ($15\ \%$)", "otGreen!70")], .05,
                                 bas=r"$+3$ points de pourcentage,\\mais $+24$ cyclistes : $\dfrac{24}{96} = +25\ \%$")
FIGURES["tr2251_q3"] = figure(chaine(("$240$ €", "$288$ €", "$201{,}60$ €"), ("$+20\\ \\%$ : $\\times 1{,}2$", "$-30\\ \\%$ : $\\times 0{,}7$"),
                                     glob="$\\times 0{,}84$ : baisse de $16\\ \\%$", vert_fin=True, dx=3.4))
FIGURES["tr2252_q1"] = _barres_h([(r"stand P", 3.2, r"$3{,}20$ € le kg", "otNavy!55"), (r"stand Q", 3.1, r"$3{,}10$ € le kg", "otGreen!70")], 1.6,
                                 bas=r"le stand Q est le moins cher")

FIGURES["tr2236_q2"] = _tz(*_barre(4, [(3, "otSky"), (1, "otOrange!35")], W=6.0, haut=r"$64$ € : $4$ parts de $16$ €",
                                   bas=[(0, 3, r"on garde $75\ \%$ : $48$ €", "otGreenDark"), (3, 4, r"réduction\\$16$ €", ORANGE)]))
