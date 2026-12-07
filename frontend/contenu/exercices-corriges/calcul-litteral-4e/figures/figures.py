# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de calcul littéral (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/calcul-litteral-4e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets : ils deviennent l'adresse de
l'image (recherche d'images de Google). Programme de 4e : pas d'identités
remarquables, un carré se développe par double distributivité.
../verifier.py recontrôle les nombres et les découpages dessinés.
"""

TXT = r"\otRegular\fontsize{10}{12}\selectfont"
PETIT = r"\otRegular\fontsize{9}{11}\selectfont"


def f2(x):
    return f"{x:.3f}"


def rect(x0, y0, x1, y1, couleur, texte, police=""):
    t = [rf"\fill[{couleur}] ({f2(x0)},{f2(y0)}) rectangle ({f2(x1)},{f2(y1)});",
         rf"\draw[otNavy, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x1)},{f2(y1)});"]
    if texte:
        f = f", font={police}" if police else ""
        t.append(rf"\node[text=otInk{f}] at ({f2((x0 + x1) / 2)},{f2((y0 + y1) / 2)}) {{{texte}}};")
    return t


# ---------------------------------------------------------------------------
# Exercice 1 : rectangle de longueur x + 3 et de largeur x
# ---------------------------------------------------------------------------
S1 = 0.75                    # cm par unité ; dessin avec x = 3,6
L1, W1 = (3.6 + 3) * S1, 3.6 * S1


def rectangle_enonce():
    t = [r"\begin{tikzpicture}"]
    t += rect(0, 0, L1, W1, "otSky", "")
    t.append(rf"\coordinate (A) at (0,0); \coordinate (B) at ({f2(L1)},0); \coordinate (D) at (0,{f2(W1)});")
    t.append(r"\cote[0.45]{B}{A}{$x + 3$}")
    t.append(r"\cote[0.45]{A}{D}{$x$}")
    t.append(rf"\node[text=otMuted, font={PETIT}] at ({f2(L1 / 2)},{f2(W1 / 2)}) {{longueurs en cm}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def rectangle_perimetre():
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otSky] (0,0) rectangle ({f2(L1)},{f2(W1)});")
    t.append(rf"\draw[otGreenDark, line width=2.4pt] (0,0) -- ({f2(L1)},0) ({f2(L1)},{f2(W1)}) -- (0,{f2(W1)});")
    t.append(rf"\draw[otOrange!90!black, line width=2.4pt] ({f2(L1)},0) -- ({f2(L1)},{f2(W1)}) (0,{f2(W1)}) -- (0,0);")
    t.append(rf"\node[anchor=north, text=otGreenDark, inner sep=3pt] at ({f2(L1 / 2)},-0.05) {{$x + 3$}};")
    t.append(rf"\node[anchor=south, text=otGreenDark, inner sep=3pt] at ({f2(L1 / 2)},{f2(W1 + 0.05)}) {{$x + 3$}};")
    t.append(rf"\node[anchor=east, text=otOrange!80!black, inner sep=3pt] at (-0.06,{f2(W1 / 2)}) {{$x$}};")
    t.append(rf"\node[anchor=west, text=otOrange!80!black, inner sep=3pt] at ({f2(L1 + 0.06)},{f2(W1 / 2)}) {{$x$}};")
    t.append(rf"\node[text=otInk, align=center] at ({f2(L1 / 2)},{f2(W1 / 2)}) {{$P = 2(x + 3) + 2x$\\$P = 4x + 6$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : 3x + 2 n'est pas 5x (barres « x » et petits carrés « 1 »)
# ---------------------------------------------------------------------------
BX, BY, U = 0.36, 1.5, 0.36      # barre x : 0,36 × 1,5 ; carré unité : 0,36 × 0,36


def barres(x0, n, unites, couleur="otNavy!45"):
    t = []
    for k in range(n):
        t.append(rf"\filldraw[fill={couleur}, draw=otNavy, line width=0.7pt] ({f2(x0 + k * (BX + 0.08))},0) rectangle ++({BX},{BY});")
    xu = x0 + n * (BX + 0.08) + 0.12
    for k in range(unites):
        t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.7pt] ({f2(xu + k * (U + 0.08))},0) rectangle ++({U},{U});")
    fin = xu + unites * (U + 0.08) - 0.08 if unites else x0 + n * (BX + 0.08) - 0.08
    return t, fin


def trois_x_plus_deux():
    t = [r"\begin{tikzpicture}"]
    g, fin_g = barres(0, 3, 2)
    t += g
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(fin_g / 2)},-0.12) {{$3x + 2$}};")
    t.append(rf"\node[text=otRed, font=\Large] at ({f2(fin_g + 0.6)},{f2(BY / 2)}) {{$\neq$}};")
    d, fin_d = barres(fin_g + 1.2, 5, 0)
    t += d
    t.append(rf"\node[anchor=north, text=otInk] at ({f2((fin_g + 1.2 + fin_d) / 2)},-0.12) {{$5x$}};")
    # légende
    xl = fin_d + 0.6
    t.append(rf"\filldraw[fill=otNavy!45, draw=otNavy, line width=0.7pt] ({f2(xl)},0.75) rectangle ++(0.2,0.75);")
    t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at ({f2(xl + 0.3)},1.12) {{une barre : $x$}};")
    t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.7pt] ({f2(xl)},0.1) rectangle ++(0.2,0.2);")
    t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at ({f2(xl + 0.3)},0.2) {{un carré : $1$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : 3(x + 4) = 3x + 12 ; exercice 4 : 6x + 18 = 6(x + 3)
# ---------------------------------------------------------------------------
def modele_simple(h, lx, l2, lib_h, lib_x, lib_2, aires=None, legende=None):
    t = [r"\begin{tikzpicture}"]
    c1, c2 = ("otNavy!14", "otGreen!28") if aires else ("otSky", "otSky")
    t += rect(0, 0, lx, h, c1, aires[0] if aires else "")
    t += rect(lx, 0, lx + l2, h, c2, aires[1] if aires else "")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (P) at (0,{f2(h)}); \coordinate (Q) at ({f2(lx)},{f2(h)}); \coordinate (R) at ({f2(lx + l2)},{f2(h)});")
    t.append(rf"\cote[0.4]{{O}}{{P}}{{{lib_h}}}")
    t.append(rf"\cote[0.4]{{P}}{{Q}}{{{lib_x}}}")
    t.append(rf"\cote[0.4]{{Q}}{{R}}{{{lib_2}}}")
    if legende:
        t.append(rf"\node[anchor=north, text=otInk] at ({f2((lx + l2) / 2)},-0.2) {{{legende}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def simple_enonce():
    return modele_simple(1.35, 3.4, 1.8, "$3$", "$x$", "$4$")


def simple_corrige():
    return modele_simple(1.35, 3.4, 1.8, "$3$", "$x$", "$4$", ("$3 \\times x = 3x$", "$3 \\times 4 = 12$"),
                         "$3(x + 4) = 3x + 12$")


def factoriser_corrige():
    return modele_simple(1.7, 3.4, 1.5, "$6$", "$x$", "$3$", ("$6x$", "$18$"),
                         "$6x + 18 = 6 \\times x + 6 \\times 3 = 6(x + 3)$")


# ---------------------------------------------------------------------------
# Exercice 5 : (x + 5)(x + 2), modèle d'aire
# ---------------------------------------------------------------------------
U5 = 0.38                         # cm par unité ; dessin avec x = 7
LX, L5, L2 = 7 * U5, 5 * U5, 2 * U5


def double_aire(corrige):
    t = [r"\begin{tikzpicture}"]
    H = LX + L2
    xs, ys = [0, LX, LX + L5], [H, L2, 0]          # colonnes x | 5 ; lignes x (haut) | 2 (bas)
    if corrige:
        cases = [[("otNavy!14", "$x \\times x = x^2$"), ("otGreen!28", "$5x$")],
                 [("otOrange!30", "$x \\times 2 = 2x$"), ("otRed!18", "$10$")]]
    else:
        cases = [[("otSky", ""), ("otSky", "")], [("otSky", ""), ("otSky", "")]]
    for i in range(2):
        for j in range(2):
            c, txt = cases[i][j]
            t += rect(xs[j], ys[i + 1], xs[j + 1], ys[i], c, txt, PETIT if corrige else "")
    t.append(rf"\coordinate (h0) at (0,{f2(H)}); \coordinate (h1) at ({f2(LX)},{f2(H)}); \coordinate (h2) at ({f2(LX + L5)},{f2(H)});")
    t.append(r"\cote[0.4]{h0}{h1}{$x$}")
    t.append(r"\cote[0.4]{h1}{h2}{$5$}")
    t.append(rf"\coordinate (g0) at (0,0); \coordinate (g1) at (0,{f2(L2)}); \coordinate (g2) at (0,{f2(H)});")
    t.append(r"\cote[0.4]{g0}{g1}{$2$}")
    t.append(r"\cote[0.4]{g1}{g2}{$x$}")
    if corrige:
        t.append(rf"\node[anchor=north, text=otInk] at ({f2((LX + L5) / 2)},-0.2) {{$(x + 5)(x + 2) = x^2 + 5x + 2x + 10$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 6 : programmes de calcul, expressions, tableur
# ---------------------------------------------------------------------------
STYLE_BOITES = (r"boite/.style={draw=otNavy, line width=0.9pt, fill=otSky, rounded corners=4pt, "
                r"text width=3.6cm, align=center, inner sep=4pt, text=otInk, font=" + TXT + "}, "
                r"fin/.style={boite, draw=otGreenDark, fill=otGreen!22}")
H_LIGNE, H_BOITE, ECART = 0.42, 0.30, 0.45      # hauteur d'une ligne, marges d'une boîte, écart entre boîtes


def hauts(etapes):
    """Ordonnée du haut de chaque boîte (ancre north), selon son nombre de lignes."""
    ys, y = [], 0.0
    for txt in etapes:
        ys.append(y)
        y -= (txt.count("\\\\") + 1) * H_LIGNE + H_BOITE + ECART
    return ys


def colonne(t, x, titre, etapes, cle):
    t.append(rf"\node[anchor=south, text=otNavy, font=\otRegular\bfseries\fontsize{{10.5}}{{13}}\selectfont] at ({x:.2f},0.12) {{{titre}}};")
    for k, (txt, y) in enumerate(zip(etapes, hauts(etapes))):
        style = "fin" if k == len(etapes) - 1 else "boite"
        t.append(rf"\node[{style}, anchor=north] ({cle}{k}) at ({x:.2f},{y:.2f}) {{{txt}}};")
        if k:
            t.append(rf"\draw[otNavy, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({cle}{k - 1}.south) -- ({cle}{k}.north);")


ETAPES_A = ["Choisir un nombre", "Multiplier par 4", "Ajouter 6", "Diviser par 2", "Soustraire le nombre\\\\de départ"]


def deux_programmes():
    t = [r"\begin{tikzpicture}[" + STYLE_BOITES + "]"]
    colonne(t, 0, "Programme A", ETAPES_A, "a")
    colonne(t, 4.5, "Programme B", ["Choisir un nombre", "Ajouter 3"], "b")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def programme_expressions():
    t = [r"\begin{tikzpicture}[" + STYLE_BOITES + "]"]
    expr = ["$x$", "$4x$", "$4x + 6$", "$(4x + 6) \\div 2 = 2x + 3$", "$2x + 3 - x = x + 3$"]
    for k, (txt, y) in enumerate(zip(ETAPES_A, hauts(ETAPES_A))):
        style = "fin" if k == len(ETAPES_A) - 1 else "boite"
        t.append(rf"\node[{style}, anchor=north] (e{k}) at (0,{y:.2f}) {{{txt}}};")
        if k:
            t.append(rf"\draw[otNavy, line width=0.9pt, -{{Stealth[length=2.2mm]}}] (e{k - 1}.south) -- (e{k}.north);")
        t.append(rf"\node[anchor=west, text=otGreenDark, inner sep=2pt] at ([xshift=0.25cm]e{k}.east) {{{expr[k]}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def tableur():
    cols = [("", 0.65), ("A", 3.0), ("B", 3.0)]
    lignes = [("1", "Nombre choisi", "Résultat"), ("2", "$-2$", ""), ("3", "$0$", ""), ("4", "$5$", ""), ("5", "$12$", "")]
    hl = 0.62
    xs = [0]
    for _, w in cols:
        xs.append(xs[-1] + w)
    W = xs[-1]
    t = [r"\begin{tikzpicture}"]
    yb = 0.95
    t.append(rf"\draw[otMuted, line width=0.6pt, fill=white] (0,{yb}) rectangle (1.25,{yb + 0.55});")
    t.append(rf"\node[font={PETIT}, text=otInk] at (0.625,{yb + 0.275}) {{B2}};")
    t.append(rf"\node[font=\otRegular\itshape\fontsize{{9}}{{11}}\selectfont, text=otMuted] at (1.6,{yb + 0.275}) {{fx}};")
    t.append(rf"\draw[otMuted, line width=0.6pt, fill=white] (1.95,{yb}) rectangle ({W},{yb + 0.55});")
    t.append(rf"\fill[otRule!45] (0,0) rectangle ({W},{hl});")
    for k, (lib, _) in enumerate(cols):
        if lib:
            t.append(rf"\node[font={PETIT}, text=otMuted] at ({f2((xs[k] + xs[k + 1]) / 2)},{hl / 2}) {{{lib}}};")
    for i, (num, a, b) in enumerate(lignes):
        y1 = -i * hl
        y0 = y1 - hl
        t.append(rf"\fill[otRule!45] (0,{f2(y0)}) rectangle ({xs[1]},{f2(y1)});")
        t.append(rf"\node[font={PETIT}, text=otMuted] at ({f2(xs[1] / 2)},{f2((y0 + y1) / 2)}) {{{num}}};")
        police = PETIT if i == 0 else TXT
        if a:
            t.append(rf"\node[font={police}, text=otInk] at ({f2((xs[1] + xs[2]) / 2)},{f2((y0 + y1) / 2)}) {{{a}}};")
        if b:
            t.append(rf"\node[font={police}, text=otInk] at ({f2((xs[2] + xs[3]) / 2)},{f2((y0 + y1) / 2)}) {{{b}}};")
    bas = -len(lignes) * hl
    for x in xs:
        t.append(rf"\draw[otMuted!70, line width=0.5pt] ({f2(x)},{hl}) -- ({f2(x)},{f2(bas)});")
    for i in range(len(lignes) + 2):
        y = hl - i * hl
        t.append(rf"\draw[otMuted!70, line width=0.5pt] (0,{f2(y)}) -- ({W},{f2(y)});")
    t.append(rf"\draw[otGreenDark, line width=2pt] ({xs[2]},{f2(-2 * hl)}) rectangle ({xs[3]},{f2(-hl)});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 7 : cinq entiers consécutifs ; somme de deux impairs
# ---------------------------------------------------------------------------
C7 = 0.3          # côté d'une case
N7 = 4            # n dessiné avec 4 cases


def colonne_cases(x0, n, extras, couleur_extra, y0=0.0):
    """Une colonne : n cases bleues puis des cases de couleur au-dessus, à partir de l'ordonnée y0."""
    t = []
    for k in range(n):
        t.append(rf"\filldraw[fill=otNavy!55, draw=white, line width=0.8pt] ({f2(x0)},{f2(y0 + k * C7)}) rectangle ++({C7},{C7});")
    for k in range(extras):
        t.append(rf"\filldraw[fill={couleur_extra[k]}, draw=white, line width=0.8pt] ({f2(x0)},{f2(y0 + (n + k) * C7)}) rectangle ++({C7},{C7});")
    return t


def cinq_consecutifs():
    t = [r"\begin{tikzpicture}"]
    pas = 0.95
    libs = ["$n$", "$n + 1$", "$n + 2$", "$n + 3$", "$n + 4$"]
    # en haut : n, n + 1, …, n + 4 ; les cases qui vont bouger en orange
    couleurs = [[], ["otGreen"], ["otGreen", "otGreen"], ["otGreen", "otGreen", "otOrange"],
                ["otGreen", "otGreen", "otOrange", "otOrange"]]
    y0 = 3.75                                     # bas des colonnes du haut
    for k in range(5):
        t += colonne_cases(k * pas, N7, k, couleurs[k], y0)
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({f2(k * pas + C7 / 2)},{f2(y0 - 0.08)}) {{{libs[k]}}};")
    t.append(rf"\draw[otOrange!85!black, line width=0.9pt, dash pattern=on 2pt off 1.5pt] ({f2(0.03)},{f2(y0 + N7 * C7 + 0.03)}) rectangle ++({C7 - 0.06},{2 * C7 - 0.06});")
    t.append(rf"\draw[otOrange!85!black, line width=0.9pt, dash pattern=on 2pt off 1.5pt] ({f2(pas + 0.03)},{f2(y0 + (N7 + 1) * C7 + 0.03)}) rectangle ++({C7 - 0.06},{C7 - 0.06});")
    t.append(rf"\node[anchor=west, text=otInk] at ({f2(4 * pas + C7 + 0.3)},{f2(y0 + 1.0)}) {{$5n + 10$}};")
    # flèche vers le bas
    xm = 2 * pas + C7 / 2
    t.append(rf"\draw[otMuted, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({f2(xm)},{f2(y0 - 0.55)}) -- ({f2(xm)},{f2(y0 - 1.05)});")
    t.append(rf"\node[anchor=west, text=otOrange!80!black, font={PETIT}] at ({f2(xm + 0.2)},{f2(y0 - 0.8)}) {{on déplace les cases orange}};")
    # en bas : cinq colonnes de n + 2
    for k in range(5):
        t += colonne_cases(k * pas, N7, 2, ["otGreen", "otGreen"] if k in (2, 3, 4) else ["otOrange", "otOrange"] if k == 0 else ["otGreen", "otOrange"])
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({f2(k * pas + C7 / 2)},-0.08) {{$n + 2$}};")
    t.append(rf"\node[anchor=west, text=otInk] at ({f2(4 * pas + C7 + 0.3)},{f2(0.9)}) {{$5(n + 2)$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


R7 = 0.11          # rayon d'un point
P7 = 0.34          # écart entre deux points


def points(x0, y0, n, couleur, extra=None):
    """Nombre impair 2n + 1 : deux rangées de n points, plus un point (extra) à droite en haut."""
    t = []
    for i in range(n):
        for j in range(2):
            t.append(rf"\fill[{couleur}] ({f2(x0 + i * P7)},{f2(y0 + j * P7)}) circle ({R7});")
    if extra:
        t.append(rf"\fill[{extra}] ({f2(x0 + n * P7)},{f2(y0 + P7)}) circle ({R7});")
    return t


def deux_impairs():
    n, p = 4, 3
    t = [r"\begin{tikzpicture}"]
    t += points(0, 0, n, "otNavy", "otOrange")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(n * P7 / 2)},-0.22) {{$2n + 1$}};")
    xb = (n + 1) * P7 + 0.55
    t.append(rf"\node[text=otInk] at ({f2(xb - 0.32)},{f2(P7 / 2)}) {{$+$}};")
    t += points(xb, 0, p, "otGreenDark", "otOrange")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(xb + p * P7 / 2)},-0.22) {{$2p + 1$}};")
    xc = xb + (p + 1) * P7 + 0.75
    t.append(rf"\draw[otMuted, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({f2(xc - 0.55)},{f2(P7 / 2)}) -- ({f2(xc - 0.15)},{f2(P7 / 2)});")
    # somme : deux rangées de n + p + 1 points
    for i in range(n):
        for j in range(2):
            t.append(rf"\fill[otNavy] ({f2(xc + i * P7)},{f2(j * P7)}) circle ({R7});")
    for i in range(p):
        for j in range(2):
            t.append(rf"\fill[otGreenDark] ({f2(xc + (n + i) * P7)},{f2(j * P7)}) circle ({R7});")
    for j in range(2):
        t.append(rf"\fill[otOrange] ({f2(xc + (n + p) * P7)},{f2(j * P7)}) circle ({R7});")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(xc + (n + p) * P7 / 2)},-0.22) {{$2(n + p + 1)$}};")
    t.append(rf"\node[anchor=south, text=otOrange!80!black, font={PETIT}] at ({f2(xc + (n + p) * P7 / 2)},{f2(P7 + 0.22)}) {{les deux points seuls font une paire}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 8 : jardin carré de côté x traversé par deux allées de 1 m
# ---------------------------------------------------------------------------
S8 = 0.5                     # cm par mètre ; dessin avec x = 8,4
X8 = 8.4
AV = 3.0                     # allée verticale entre 3 m et 4 m du bord gauche
AH = 4.6                     # allée horizontale entre 4,6 m et 5,6 m du bas


def m(v):
    return f2(v * S8)


def mv(v):
    return v * S8


def jardin_base(t, couleur_v="otOrange!25", couleur_h="otOrange!25"):
    t.append(rf"\fill[otGreen!30] (0,0) rectangle ({m(X8)},{m(X8)});")
    t.append(rf"\fill[{couleur_v}] ({m(AV)},0) rectangle ({m(AV + 1)},{m(X8)});")
    t.append(rf"\fill[{couleur_h}] (0,{m(AH)}) rectangle ({m(X8)},{m(AH + 1)});")


def jardin_enonce():
    t = [r"\begin{tikzpicture}"]
    jardin_base(t)
    t.append(rf"\draw[otOrange!80!black, line width=0.6pt] ({m(AV)},0) -- ({m(AV)},{m(X8)}) ({m(AV + 1)},0) -- ({m(AV + 1)},{m(X8)});")
    t.append(rf"\draw[otOrange!80!black, line width=0.6pt] (0,{m(AH)}) -- ({m(X8)},{m(AH)}) (0,{m(AH + 1)}) -- ({m(X8)},{m(AH + 1)});")
    t.append(rf"\draw[otGreenDark, line width=1.6pt] (0,0) rectangle ({m(X8)},{m(X8)});")
    t.append(rf"\node[text=otGreenDark, font={PETIT}] at ({m(AV / 2)},{m(AH / 2)}) {{fleurs}};")
    t.append(rf"\node[text=otGreenDark, font={PETIT}] at ({m((AV + 1 + X8) / 2)},{m(AH / 2)}) {{fleurs}};")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({m(X8)},0); \coordinate (Y) at (0,{m(X8)});")
    t.append(rf"\coordinate (V1) at ({m(AV)},{m(X8)}); \coordinate (V2) at ({m(AV + 1)},{m(X8)});")
    t.append(rf"\coordinate (H1) at ({m(X8)},{m(AH + 1)}); \coordinate (H2) at ({m(X8)},{m(AH)});")
    t.append(r"\cote[0.45]{X}{O}{$x$}")
    t.append(r"\cote[0.45]{O}{Y}{$x$}")
    t.append(rf"\draw[otMuted!70, line width=0.4pt] ({m(AV)},{mv(X8) + 0.05:.3f}) -- ({m(AV)},{mv(X8) + 0.5:.3f}) ({m(AV + 1)},{mv(X8) + 0.05:.3f}) -- ({m(AV + 1)},{mv(X8) + 0.5:.3f});")
    t.append(rf"\node[anchor=south, text=otInk, font={PETIT}] at ({m(AV + 0.5)},{mv(X8) + 0.5:.3f}) {{1 m}};")
    t.append(rf"\draw[otMuted!70, line width=0.4pt] ({mv(X8) + 0.05:.3f},{m(AH)}) -- ({mv(X8) + 0.5:.3f},{m(AH)}) ({mv(X8) + 0.05:.3f},{m(AH + 1)}) -- ({mv(X8) + 0.5:.3f},{m(AH + 1)});")
    t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at ({mv(X8) + 0.5:.3f},{m(AH + 0.5)}) {{1 m}};")
    t.append(rf"\node[anchor=west, text=otOrange!80!black, font={PETIT}] at ({mv(X8) + 0.5:.3f},{m(AH / 2)}) {{allées en beige}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def jardin_allees():
    t = [r"\begin{tikzpicture}"]
    jardin_base(t, "otNavy!35", "otOrange!50")
    t.append(rf"\fill[pattern=north east lines, pattern color=otRed] ({m(AV)},{m(AH)}) rectangle ({m(AV + 1)},{m(AH + 1)});")
    t.append(rf"\draw[otRed, line width=1.2pt] ({m(AV)},{m(AH)}) rectangle ({m(AV + 1)},{m(AH + 1)});")
    t.append(rf"\draw[otGreenDark, line width=1.6pt] (0,0) rectangle ({m(X8)},{m(X8)});")
    # légende sous le jardin
    xl = 0.0
    lignes = [("otNavy!35", "", r"allée verticale : $x \times 1 = x$"),
              ("otOrange!50", "", r"allée horizontale : $x \times 1 = x$"),
              ("white", "otRed", r"croisement : 1 m², compté dans les deux allées")]
    for k, (fond, motif, txt) in enumerate(lignes):
        y = -0.45 - 0.55 * k
        t.append(rf"\fill[{fond}] ({xl:.3f},{y - 0.17:.3f}) rectangle ++(0.34,0.34);")
        if motif:
            t.append(rf"\fill[pattern=north east lines, pattern color={motif}] ({xl:.3f},{y - 0.17:.3f}) rectangle ++(0.34,0.34);")
            t.append(rf"\draw[{motif}, line width=1pt] ({xl:.3f},{y - 0.17:.3f}) rectangle ++(0.34,0.34);")
        t.append(rf"\node[anchor=west, text=otInk, align=left, font={PETIT}] at ({xl + 0.45:.3f},{y:.3f}) {{{txt}}};")
    t.append(rf"\node[anchor=north west, text=otInk, inner sep=0pt] at (0,-1.95) {{aire des allées : $x + x - 1 = 2x - 1$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def jardin_rassemble():
    t = [r"\begin{tikzpicture}"]
    c = X8 - 1
    morceaux = [(0, 0, AV, AH, "otGreen!40"), (AV, 0, c, AH, "otGreen!28"),
                (0, AH, AV, c, "otGreen!28"), (AV, AH, c, c, "otGreen!40")]
    for x0, y0, x1, y1, col in morceaux:
        t.append(rf"\fill[{col}] ({m(x0)},{m(y0)}) rectangle ({m(x1)},{m(y1)});")
    t.append(rf"\draw[otGreenDark, line width=0.7pt, dash pattern=on 3pt off 2pt] ({m(AV)},0) -- ({m(AV)},{m(c)}) (0,{m(AH)}) -- ({m(c)},{m(AH)});")
    t.append(rf"\draw[otGreenDark, line width=1.6pt] (0,0) rectangle ({m(c)},{m(c)});")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({m(c)},0); \coordinate (Y) at (0,{m(c)});")
    t.append(r"\cote[0.45]{X}{O}{$x - 1$}")
    t.append(r"\cote[0.45]{O}{Y}{$x - 1$}")
    t.append(rf"\node[anchor=west, text=otInk, align=left, font={PETIT}] at ({mv(c) + 0.35:.3f},{m(c / 2)}) {{les 4 parties fleuries,\\collées les unes\\aux autres :\\un carré de côté $x - 1$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu (liste des exercices corrigés)
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Calcul littéral};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Réduire une expression", "Simple distributivité", "Double distributivité", "Programmes et preuves"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy = 5.75, 0.75
    lx, ly = (1.6, 1.15), (1.6, 0.55)
    cases = [[("otNavy!14", "$x^2$"), ("otGreen!28", "$5x$")], [("otOrange!30", "$2x$"), ("otRed!18", "$10$")]]
    ys = [oy + ly[0] + ly[1], oy + ly[1], oy]
    xs = [ox, ox + lx[0], ox + lx[0] + lx[1]]
    for i in range(2):
        for j in range(2):
            c, txt = cases[i][j]
            t.append(rf"\fill[{c}] ({f2(xs[j])},{f2(ys[i + 1])}) rectangle ({f2(xs[j + 1])},{f2(ys[i])});")
            t.append(rf"\draw[otNavy, line width=0.9pt] ({f2(xs[j])},{f2(ys[i + 1])}) rectangle ({f2(xs[j + 1])},{f2(ys[i])});")
            t.append(rf"\node[text=otInk, font=\small] at ({f2((xs[j] + xs[j + 1]) / 2)},{f2((ys[i] + ys[i + 1]) / 2)}) {{{txt}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "rectangle-longueur-x-plus-3-largeur-x": rectangle_enonce(),
    "perimetre-rectangle-en-fonction-de-x": rectangle_perimetre(),
    "reduire-3x-plus-2-different-de-5x": trois_x_plus_deux(),
    "simple-distributivite-rectangle-3-fois-x-plus-4": simple_enonce(),
    "simple-distributivite-aires-3x-et-12": simple_corrige(),
    "factoriser-6x-plus-18-modele-d-aire": factoriser_corrige(),
    "double-distributivite-rectangle-x-plus-5-x-plus-2": double_aire(False),
    "double-distributivite-quatre-produits-aires": double_aire(True),
    "deux-programmes-de-calcul-4e": deux_programmes(),
    "tableur-programme-de-calcul-4e": tableur(),
    "programme-de-calcul-expressions-en-fonction-de-x": programme_expressions(),
    "somme-cinq-entiers-consecutifs-multiple-de-5": cinq_consecutifs(),
    "somme-de-deux-nombres-impairs-est-paire": deux_impairs(),
    "jardin-carre-deux-allees-croisees": jardin_enonce(),
    "aire-des-allees-carre-compte-deux-fois": jardin_allees(),
    "parties-fleuries-rassemblees-carre-x-moins-1": jardin_rassemble(),
    "carte-exercices-calcul-litteral-4e": carte(),
}
