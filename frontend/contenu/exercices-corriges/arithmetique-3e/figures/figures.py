# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés d'arithmétique (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/arithmetique-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
figures sont exactes : 72 photos en 8 rangées de 9, crible calculé, arbres et
divisions calculés, 12 boîtes de 13 + 10 macarons, frise à l'échelle des
secondes, pièce et dalles à l'échelle. ../verifier.py recompte tout.
"""
from math import cos, radians, sin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"


def f2(x):
    return f"{x:.3f}"


def facteurs(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def premier(n):
    return n > 1 and facteurs(n) == [n]


def milliers(n):
    s = f"{n:,}".replace(",", r"\,")
    return s


# ---------------------------------------------------------------------------
# Exercice 1 : album de 72 photos ; diviseurs de 72 par paires
# ---------------------------------------------------------------------------
ALBUM = (8, 9)          # rangées, photos par rangée


def album():
    r, c = ALBUM
    w, h, g = 0.44, 0.34, 0.08
    t = [r"\begin{tikzpicture}"]
    for i in range(r):
        for j in range(c):
            x, y = j * (w + g), -i * (h + g)
            t.append(rf"\filldraw[fill=otSky, draw=otNavy!70, line width=0.4pt, rounded corners=1pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y - h)});")
    L = c * (w + g) - g
    H = r * (h + g) - g
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=5pt}}] (0,0.12) -- ({f2(L)},0.12) node[midway, above=6pt, text=otInk, font={PETIT}] {{{c} photos par rangée}};")
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=5pt}}] ({f2(L + 0.12)},0) -- ({f2(L + 0.12)},{f2(-H)}) node[midway, right=6pt, text=otInk, font={PETIT}, align=left] {{{r} rangées}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def paires_72():
    petits = [d for d in range(1, 73) if 72 % d == 0 and d * d < 72]
    dx = 1.08
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\node[anchor=east, text=otMuted, font={PETIT}] at (-0.45,0.8) {{petit}};")
    t.append(rf"\node[anchor=east, text=otMuted, font={PETIT}] at (-0.45,-0.8) {{grand}};")
    for k, d in enumerate(petits):
        x = k * dx
        t.append(rf"\draw[otRule, line width=0.8pt] ({f2(x)},0.45) -- ({f2(x)},-0.45);")
        t.append(rf"\node[draw=otNavy, fill=otSky, rounded corners=3pt, minimum width=0.85cm, minimum height=0.6cm, text=otNavy] at ({f2(x)},0.8) {{${d}$}};")
        t.append(rf"\node[draw=otGreenDark, fill=otGreen!12, rounded corners=3pt, minimum width=0.85cm, minimum height=0.6cm, text=otGreenDark] at ({f2(x)},-0.8) {{${72 // d}$}};")
        t.append(rf"\node[fill=white, text=otMuted, font={PETIT}, inner sep=1pt] at ({f2(x)},0) {{$\times$}};")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at ({f2((len(petits) - 1) * dx / 2)},-1.35) {{chaque colonne donne $72$ ;\\après $8 \times 9$, les paires se répètent ($9 \times 8$)}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : arbre de 756 ; divisions successives de 1 650
# ---------------------------------------------------------------------------
ARBRE_N = 756


def chaine(n):
    """[(n, p, n // p), …] : on divise par le plus petit facteur premier."""
    out = []
    while not premier(n):
        p = facteurs(n)[0]
        out.append((n, p, n // p))
        n //= p
    return out


def arbre(corrige):
    etapes = chaine(ARBRE_N)
    d = 0.78
    t = [r"\begin{tikzpicture}"]
    noeud = r"draw=otNavy, fill=otSky, rounded corners=3pt, minimum width=0.95cm, minimum height=0.55cm, text=otNavy"
    feuille = r"draw=otGreenDark, fill=otGreen!12, circle, minimum size=0.6cm, inner sep=0pt, text=otGreenDark"
    vide = r"draw=otMuted, dashed, rounded corners=3pt, minimum width=0.95cm, minimum height=0.55cm"
    vide_rond = r"draw=otMuted, dashed, circle, minimum size=0.6cm, inner sep=0pt"
    montre = lambda k: corrige or k == 0
    t.append(rf"\node[{noeud}] (n0) at (0,0) {{${milliers(ARBRE_N)}$}};")
    for k, (n, p, q) in enumerate(etapes):
        x, y = k * d, -(k + 1) * 1.0
        last = k == len(etapes) - 1
        sp = feuille if montre(k) else vide_rond
        sq = (feuille if last else noeud) if montre(k) else (vide_rond if last else vide)
        tp = f"${p}$" if montre(k) else ""
        tq = f"${q}$" if montre(k) else ""
        t.append(rf"\node[{sp}] (p{k}) at ({f2(x - d)},{f2(y)}) {{{tp}}};")
        t.append(rf"\node[{sq}] (n{k + 1}) at ({f2(x + d)},{f2(y)}) {{{tq}}};")
        t.append(rf"\draw[otMuted, line width=0.6pt] (n{k}) -- (p{k}); \draw[otMuted, line width=0.6pt] (n{k}) -- (n{k + 1});")
    if corrige:
        fs = facteurs(ARBRE_N)
        exp = []
        for p in sorted(set(fs)):
            c = fs.count(p)
            exp.append(f"{p}^{{{c}}}" if c > 1 else f"{p}")
        t.append(rf"\node[anchor=west, text=otGreenDark] at ({f2(len(etapes) * d - 0.2)},-0.35) {{${milliers(ARBRE_N)} = {r' \times '.join(exp)}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


ECHELLE_N = 1650


def echelle():
    n = ECHELLE_N
    lignes = []
    while n > 1:
        p = facteurs(n)[0]
        lignes.append((n, p))
        n //= p
    lignes.append((1, None))
    h = 0.5
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\draw[otNavy, line width=0.9pt] (0,0.25) -- (0,{f2(-(len(lignes) - 1) * h - 0.25)});")
    for k, (n, p) in enumerate(lignes):
        y = -k * h
        t.append(rf"\node[anchor=east, text=otInk] at (-0.15,{f2(y)}) {{${milliers(n)}$}};")
        if p:
            t.append(rf"\node[anchor=west, text=otGreenDark] at (0.15,{f2(y)}) {{${p}$}};")
            t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}] at (0.75,{f2(y)}) {{${milliers(n)} \div {p} = {milliers(n // p)}$}};")
    t.append(rf"\node[anchor=north west, text=otMuted, font={PETIT}] at (-1.2,{f2(-(len(lignes) - 1) * h - 0.4)}) {{on s’arrête quand il reste $1$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : simplifier 756/1650 en barrant les facteurs communs
# ---------------------------------------------------------------------------
FRAC = (756, 1650)


def facteurs_barres():
    a, b = FRAC
    fa, fb = facteurs(a), facteurs(b)
    # on barre, dans l'ordre, chaque facteur commun une fois de chaque côté
    reste_b = list(fb)
    barre_a, barre_b = [], [False] * len(fb)
    for p in fa:
        if p in reste_b:
            i = next(i for i, q in enumerate(fb) if q == p and not barre_b[i])
            barre_b[i] = True
            reste_b.remove(p)
            barre_a.append(True)
        else:
            barre_a.append(False)
    dx = 0.92
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\node[anchor=east, text=otInk] at (-0.2,0) {{$\dfrac{{{milliers(a)}}}{{{milliers(b)}}} =$}};")
    L = max(len(fa), len(fb)) * dx
    t.append(rf"\draw[otInk, line width=0.6pt] (0,0) -- ({f2(L)},0);")
    for ligne, fs, barres, y in ((0, fa, barre_a, 0.38), (1, fb, barre_b, -0.38)):
        x0 = (L - len(fs) * dx) / 2
        for k, p in enumerate(fs):
            x = x0 + k * dx + dx / 2
            coul = "otRed" if barres[k] else "otInk"
            t.append(rf"\node[text={coul}] at ({f2(x)},{f2(y)}) {{${p}$}};")
            if k < len(fs) - 1:
                t.append(rf"\node[text=otMuted] at ({f2(x + dx / 2)},{f2(y)}) {{$\times$}};")
            if barres[k]:
                t.append(rf"\draw[otRed, line width=0.8pt] ({f2(x)},{f2(y)}) circle (0.2);")
    from math import gcd
    g = gcd(a, b)
    t.append(rf"\node[anchor=west, text=otGreenDark] at ({f2(L + 0.2)},0) {{$= \dfrac{{{a // g}}}{{{b // g}}}$}};")
    t.append(rf"\node[anchor=north, text=otRed, font={PETIT}, align=center] at ({f2(L / 2)},-0.75) {{entourés en rouge : les facteurs communs,\\$2 \times 3 = {g}$, que l’on simplifie}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : pièce de 3,36 m sur 2,16 m, dalles carrées
# ---------------------------------------------------------------------------
PIECE = (336, 216)      # cm
ECH = 0.02              # cm de dessin par cm réel


def piece(corrige):
    from math import gcd
    L, H = PIECE
    c = gcd(L, H)
    W, Hh = L * ECH, H * ECH
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otSky] (0,0) rectangle ({f2(W)},{f2(Hh)});")
    if corrige:
        for i in range(L // c + 1):
            t.append(rf"\draw[otNavy!45, line width=0.5pt] ({f2(i * c * ECH)},0) -- ({f2(i * c * ECH)},{f2(Hh)});")
        for j in range(H // c + 1):
            t.append(rf"\draw[otNavy!45, line width=0.5pt] (0,{f2(j * c * ECH)}) -- ({f2(W)},{f2(j * c * ECH)});")
        t.append(rf"\fill[otGreen!35] (0,0) rectangle ({f2(c * ECH)},{f2(c * ECH)});")
        t.append(rf"\draw[otGreenDark, line width=1pt] (0,0) rectangle ({f2(c * ECH)},{f2(c * ECH)});")
    else:
        t.append(rf"\fill[otOrange!25] (0,0) rectangle (0.5,0.5);")
        t.append(rf"\draw[otOrange!90!black, line width=0.8pt] (0,0) rectangle (0.5,0.5);")
        t.append(rf"\node[anchor=west, text=otOrange!80!black, font={PETIT}] at (0.6,0.25) {{une dalle carrée ?}};")
    t.append(rf"\draw[otNavy, line width=1.4pt] (0,0) rectangle ({f2(W)},{f2(Hh)});")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({f2(W)},0); \coordinate (Y) at (0,{f2(Hh)}); \coordinate (Z) at ({f2(W)},{f2(Hh)});")
    if corrige:
        t.append(rf"\cote[0.45]{{Y}}{{Z}}{{{L // c} dalles}}")
        t.append(rf"\cote[0.45]{{O}}{{Y}}{{{H // c} dalles}}")
        t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}] at ({f2(c * ECH / 2)},-0.08) {{${c}$ cm}};")
    else:
        t.append(rf"\cote[0.45]{{X}}{{O}}{{$3{{,}}36$ m}}")
        t.append(rf"\cote[0.45]{{O}}{{Y}}{{$2{{,}}16$ m}}")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Arithmétique};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Diviseurs, multiples", "Nombres premiers", "Décompositions", "Problèmes de partage"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    noeud = r"draw=otNavy, fill=otSky, rounded corners=3pt, minimum width=0.8cm, minimum height=0.5cm, text=otNavy"
    feuille = r"draw=otGreenDark, fill=otGreen!12, circle, minimum size=0.52cm, inner sep=0pt, text=otGreenDark"
    pts = [("60", 6.3, 4.2, noeud), ("2", 5.75, 3.3, feuille), ("30", 6.85, 3.3, noeud), ("2", 6.3, 2.4, feuille),
           ("15", 7.4, 2.4, noeud), ("3", 6.85, 1.5, feuille), ("5", 7.95, 1.5, feuille)]
    for k, (txt, x, y, st) in enumerate(pts):
        t.append(rf"\node[{st}] (c{k}) at ({x},{y}) {{${txt}$}};")
    for a, b in ((0, 1), (0, 2), (2, 3), (2, 4), (4, 5), (4, 6)):
        t.append(rf"\draw[otMuted, line width=0.6pt] (c{a}) -- (c{b});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "album-72-photos-8-rangees-de-9": album(),
    "diviseurs-de-72-par-paires": paires_72(),
    "arbre-decomposition-756-a-completer": arbre(False),
    "arbre-decomposition-756-facteurs-premiers": arbre(True),
    "divisions-successives-1650-facteurs-premiers": echelle(),
    "fraction-756-sur-1650-facteurs-communs-entoures": facteurs_barres(),
    "plan-piece-3-36-m-sur-2-16-m-dalle-carree": piece(False),
    "carrelage-14-sur-9-dalles-de-24-cm": piece(True),
    "carte-exercices-arithmetique-3e": carte(),
}
