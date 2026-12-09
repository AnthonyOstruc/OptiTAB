# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de calcul littéral (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/calcul-litteral-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets : ils deviennent l'adresse de
l'image (recherche d'images de Google). Les valeurs tracées sont calculées
ici ; ../verifier.py recontrôle les nombres de l'énoncé et du corrigé.
"""

TXT = r"\otRegular\fontsize{10}{12}\selectfont"
PETIT = r"\otRegular\fontsize{9}{11}\selectfont"


def f2(x):
    return f"{x:.3f}"


# ---------------------------------------------------------------------------
# Exercice 1 : identités remarquables vues comme des aires
# ---------------------------------------------------------------------------
def rect(x0, y0, x1, y1, couleur, texte):
    return [rf"\fill[{couleur}] ({f2(x0)},{f2(y0)}) rectangle ({f2(x1)},{f2(y1)});",
            rf"\draw[otNavy, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x1)},{f2(y1)});",
            rf"\node[text=otInk] at ({f2((x0 + x1) / 2)},{f2((y0 + y1) / 2)}) {{{texte}}};"]


def grille_aires(lx, ly, cases, haut, gauche, legende):
    """lx = (largeurs des colonnes), ly = (hauteurs des lignes, de haut en bas)."""
    t = [r"\begin{tikzpicture}"]
    H = sum(ly)
    xs = [0]
    for w in lx:
        xs.append(xs[-1] + w)
    ys = [H]
    for h in ly:
        ys.append(ys[-1] - h)
    for i in range(len(ly)):
        for j in range(len(lx)):
            couleur, texte = cases[i][j]
            t += rect(xs[j], ys[i + 1], xs[j + 1], ys[i], couleur, texte)
    for j, lib in enumerate(haut):
        t.append(rf"\coordinate (h{j}) at ({f2(xs[j])},{f2(H)}); \coordinate (h{j}b) at ({f2(xs[j + 1])},{f2(H)});")
        t.append(rf"\cote[0.4]{{h{j}}}{{h{j}b}}{{{lib}}}")
    for i, lib in enumerate(gauche):
        t.append(rf"\coordinate (g{i}) at (0,{f2(ys[i])}); \coordinate (g{i}b) at (0,{f2(ys[i + 1])});")
        t.append(rf"\cote[0.4]{{g{i}b}}{{g{i}}}{{{lib}}}")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(xs[-1] / 2)},-0.25) {{{legende}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def carre_somme():
    return grille_aires(
        (2.6, 1.6), (2.6, 1.6),
        [[("otNavy!14", "$x^2$"), ("otGreen!28", "$5x$")],
         [("otGreen!28", "$5x$"), ("otOrange!30", "$25$")]],
        ("$x$", "$5$"), ("$x$", "$5$"),
        "$(x + 5)^2 = x^2 + 10x + 25$")


# ---------------------------------------------------------------------------
# Exercice 2 : a² − b² = (a + b)(a − b), découpage et recollement
# ---------------------------------------------------------------------------
def difference_carres():
    a, b = 2.6, 1.0
    d = a + 1.55                      # décalage du dessin de droite
    t = [r"\begin{tikzpicture}"]
    # à gauche : carré de côté a privé du carré de côté b
    t.append(rf"\fill[otNavy!14] (0,0) rectangle ({a},{a - b});")
    t.append(rf"\fill[otGreen!28] (0,{a - b}) rectangle ({a - b},{a});")
    t.append(rf"\draw[guide] ({a - b},{a}) -- ({a},{a}) -- ({a},{a - b});")
    t.append(rf"\draw[otNavy, line width=0.9pt] (0,0) -- ({a},0) -- ({a},{a - b}) -- ({a - b},{a - b}) -- ({a - b},{a}) -- (0,{a}) -- cycle;")
    t.append(rf"\draw[otNavy, line width=0.6pt] (0,{a - b}) -- ({a - b},{a - b});")
    t.append(r"\coordinate (O) at (0,0); \coordinate (A) at (" + f"{a}" + r",0); \coordinate (Z) at (0," + f"{a}" + r");")
    t.append(r"\coordinate (Bh) at (" + f"{a - b}" + "," + f"{a}" + r"); \coordinate (Bd) at (" + f"{a}" + "," + f"{a}" + r");")
    t.append(r"\cote[0.4]{A}{O}{$a$}")
    t.append(r"\cote[0.4]{O}{Z}{$a$}")
    t.append(r"\cote[0.35]{Bh}{Bd}{$b$}")
    t.append(rf"\node[anchor=north, text=otInk] at ({a / 2},-0.85) {{$a^2 - b^2$}};")
    # flèche
    t.append(rf"\draw[otMuted, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({a + 0.3},{(a - b) / 2}) -- ({d - 0.3},{(a - b) / 2});")
    # à droite : rectangle de côtés a + b et a − b
    t.append(rf"\fill[otNavy!14] ({d},0) rectangle ({d + a},{a - b});")
    t.append(rf"\fill[otGreen!28] ({d + a},0) rectangle ({d + a + b},{a - b});")
    t.append(rf"\draw[otNavy, line width=0.9pt] ({d},0) rectangle ({d + a + b},{a - b});")
    t.append(rf"\draw[otNavy, line width=0.6pt] ({d + a},0) -- ({d + a},{a - b});")
    t.append(r"\coordinate (R0) at (" + f"{d}" + r",0); \coordinate (R1) at (" + f"{d + a + b}" + r",0); \coordinate (R2) at (" + f"{d + a + b}" + "," + f"{a - b}" + r");")
    t.append(r"\cote[0.4]{R1}{R0}{$a + b$}")
    t.append(r"\cote[0.4]{R2}{R1}{$a - b$}")
    t.append(rf"\node[anchor=north, text=otInk] at ({d + (a + b) / 2},-0.85) {{$(a + b)(a - b)$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : courbe de f(x) = (x − 3)(2x + 5)
# ---------------------------------------------------------------------------
def produit_nul_courbe():
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=7.2cm, height=5cm, xmin=-3.6, xmax=4.3, ymin=-16.5, ymax=14.5,
  xtick={-3,-2,-1,1,2,4}, ytick={-15,-10,-5,5,10}, xlabel={$x$}, ylabel={$y$}]
  \addplot[courbe, domain=-3.5:4] {(x-3)*(2*x+5)};
  \fill[otGreenDark] (axis cs:-2.5,0) circle (2.8pt);
  \fill[otGreenDark] (axis cs:3,0) circle (2.8pt);
  \node[anchor=south west, text=otGreenDark, fill=white, inner sep=1.5pt] at (axis cs:-2.42,0.5) {$-2{,}5$};
  \node[anchor=south east, text=otGreenDark, fill=white, inner sep=1.5pt] at (axis cs:2.9,0.5) {$3$};
  \node[anchor=east, text=otNavy, fill=white, inner sep=1.5pt] at (axis cs:3.15,11.6) {$y = (x - 3)(2x + 5)$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------------------
# Exercice 4 : programme de calcul (organigramme, tableur, expressions)
# ---------------------------------------------------------------------------
def organigramme(etapes, dernier_vert=True):
    t = [r"\begin{tikzpicture}[boite/.style={draw=otNavy, line width=0.9pt, fill=otSky, rounded corners=4pt, "
         r"text width=5.6cm, align=center, inner sep=5pt, text=otInk, font=" + TXT + "}, "
         r"fin/.style={boite, draw=otGreenDark, fill=otGreen!22}]"]
    y = 0.0
    for k, txt in enumerate(etapes):
        style = "fin" if dernier_vert and k == len(etapes) - 1 else "boite"
        t.append(rf"\node[{style}] (e{k}) at (0,{y:.2f}) {{{txt}}};")
        if k:
            t.append(rf"\draw[otNavy, line width=0.9pt, -{{Stealth[length=2.2mm]}}] (e{k - 1}.south) -- (e{k}.north);")
        y -= 1.25
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def programme_organigramme():
    return organigramme(["Choisir un nombre", "Ajouter 4",
                         "Multiplier le résultat par\\\\le nombre choisi au départ",
                         "Ajouter 4", "Résultat"])


def programme_expressions():
    return organigramme([r"Choisir un nombre : $x$",
                         r"Ajouter 4 : $x + 4$",
                         r"Multiplier par $x$ : $x(x + 4)$",
                         r"Ajouter 4 : $x(x + 4) + 4$",
                         r"$x^2 + 4x + 4 = (x + 2)^2$"])


def programme_tableur():
    cols = [("", 0.65), ("A", 3.0), ("B", 4.3)]
    lignes = [("1", "Nombre choisi", "Résultat du programme"), ("2", "$-5$", ""), ("3", "$-2$", ""),
              ("4", "$0$", ""), ("5", "$3$", "")]
    hl = 0.62
    xs = [0]
    for _, w in cols:
        xs.append(xs[-1] + w)
    W = xs[-1]
    t = [r"\begin{tikzpicture}"]
    # barre de formule
    yb = 0.95
    t.append(rf"\draw[otMuted, line width=0.6pt, fill=white] (0,{yb}) rectangle (1.25,{yb + 0.55});")
    t.append(rf"\node[font={PETIT}, text=otInk] at (0.625,{yb + 0.275}) {{B2}};")
    t.append(rf"\node[font=\otRegular\itshape\fontsize{{9}}{{11}}\selectfont, text=otMuted] at (1.6,{yb + 0.275}) {{fx}};")
    t.append(rf"\draw[otMuted, line width=0.6pt, fill=white] (1.95,{yb}) rectangle ({W},{yb + 0.55});")
    # en-têtes de colonnes
    t.append(rf"\fill[otRule!45] (0,0) rectangle ({W},{hl});")
    for k, (lib, _) in enumerate(cols):
        if lib:
            t.append(rf"\node[font={PETIT}, text=otMuted] at ({f2((xs[k] + xs[k + 1]) / 2)},{hl / 2}) {{{lib}}};")
    # lignes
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
    # cellule B2 sélectionnée
    t.append(rf"\draw[otGreenDark, line width=2pt] ({xs[2]},{f2(-2 * hl)}) rectangle ({xs[3]},{f2(-hl)});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu (liste des exercices corrigés)
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Calcul littéral};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e · type brevet};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Développer, réduire", "Factoriser, $a^2 - b^2$", "Équation produit nul", "Programme de calcul"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit schéma d'aire de l'identité remarquable (x + 3)² à droite
    ox, oy = 5.75, 0.75
    lx = ly = (1.5, 0.75)
    cases = [[("otNavy!14", "$x^2$"), ("otGreen!28", "$3x$")], [("otGreen!28", "$3x$"), ("otOrange!30", "$9$")]]
    ys = [oy + ly[0] + ly[1], oy + ly[1], oy]
    xs = [ox, ox + lx[0], ox + lx[0] + lx[1]]
    for i in range(2):
        for j in range(2):
            c, txt = cases[i][j]
            t.append(rf"\fill[{c}] ({f2(xs[j])},{f2(ys[i + 1])}) rectangle ({f2(xs[j + 1])},{f2(ys[i])});")
            t.append(rf"\draw[otNavy, line width=0.9pt] ({f2(xs[j])},{f2(ys[i + 1])}) rectangle ({f2(xs[j + 1])},{f2(ys[i])});")
            t.append(rf"\node[text=otInk, font=\small] at ({f2((xs[j] + xs[j + 1]) / 2)},{f2((ys[i] + ys[i + 1]) / 2)}) {{{txt}}};")
    for j, txt in enumerate(("$x$", "$3$")):      # côtés du carré : x + 3
        t.append(rf"\node[text=otMuted, font=\small, anchor=south] at ({f2((xs[j] + xs[j + 1]) / 2)},{f2(ys[0] + 0.05)}) {{{txt}}};")
        t.append(rf"\node[text=otMuted, font=\small, anchor=east] at ({f2(ox - 0.05)},{f2((ys[j] + ys[j + 1]) / 2)}) {{{txt}}};")
    t.append(rf"\node[text=otNavy, anchor=base] at ({f2(ox + (lx[0] + lx[1]) / 2)},{f2(ys[0] + 0.62)}) {{$(x + 3)^2 = x^2 + 6x + 9$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "identite-remarquable-carre-d-une-somme": carre_somme(),
    "difference-de-deux-carres-factorisation": difference_carres(),
    "equation-produit-nul-courbe": produit_nul_courbe(),
    "programme-de-calcul-organigramme": programme_organigramme(),
    "programme-de-calcul-tableur": programme_tableur(),
    "programme-de-calcul-expression-litterale": programme_expressions(),
    "carte-exercices-calcul-litteral-3e": carte(),
}
