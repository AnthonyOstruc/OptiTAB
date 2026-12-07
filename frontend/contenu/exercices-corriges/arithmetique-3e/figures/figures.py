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
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"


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
# Exercice 2 : pourquoi la somme des chiffres (critère de 9)
# ---------------------------------------------------------------------------
def somme_chiffres():
    t = [r"\begin{tikzpicture}"]
    t.append(r"\node[anchor=west, text=otInk] at (0,1.6) {$7\,218 = 7 \times 1\,000 + 2 \times 100 + 1 \times 10 + 8$};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}] at (0,1.0) {{avec $1\,000 = 999 + 1$, $100 = 99 + 1$ et $10 = 9 + 1$ :}};")
    t.append(r"\node[anchor=west, text=otInk] at (0,0.35) {$7\,218 =$};")
    t.append(r"\node[anchor=west, draw=otGreenDark, fill=otGreen!12, rounded corners=3pt, text=otGreenDark, inner sep=4pt] (v) at (1.45,0.35) {$7 \times 999 + 2 \times 99 + 1 \times 9$};")
    t.append(r"\node[anchor=west, text=otInk] (p) at (v.east) {$+$};")
    t.append(r"\node[anchor=west, draw=otOrange!90!black, fill=otOrange!12, rounded corners=3pt, text=otOrange!80!black, inner sep=4pt] (o) at (p.east) {$7 + 2 + 1 + 8$};")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}, align=center] at ([yshift=-3pt]v.south) {{un multiple de $9$}};")
    t.append(rf"\node[anchor=north, text=otOrange!80!black, font={PETIT}, align=center] at ([yshift=-3pt]o.south) {{la somme des chiffres :\\$18$, multiple de $9$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : grille de 1 à 60 et crible d'Ératosthène
# ---------------------------------------------------------------------------
CRIBLE_MAX = 60


def grille(corrige):
    w, h = 0.62, 0.5
    t = [r"\begin{tikzpicture}"]
    for n in range(1, CRIBLE_MAX + 1):
        i, j = (n - 1) // 10, (n - 1) % 10
        x, y = j * w, -i * h
        if corrige and premier(n):
            t.append(rf"\fill[otGreen!22] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y - h)});")
        t.append(rf"\draw[otRule, line width=0.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y - h)});")
        if corrige and premier(n):
            t.append(rf"\node[text=otGreenDark, font=\otRegular\bfseries\fontsize{{10}}{{12}}\selectfont] at ({f2(x + w / 2)},{f2(y - h / 2)}) {{{n}}};")
        elif corrige:
            t.append(rf"\node[text=otMuted!80, font={TXT}] at ({f2(x + w / 2)},{f2(y - h / 2)}) {{{n}}};")
        else:
            t.append(rf"\node[text=otInk, font={TXT}] at ({f2(x + w / 2)},{f2(y - h / 2)}) {{{n}}};")
    if corrige:
        nb = sum(1 for n in range(1, CRIBLE_MAX + 1) if premier(n))
        t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}] at ({f2(5 * w)},{f2(-6 * h - 0.12)}) {{en vert : les {nb} nombres premiers inférieurs à {CRIBLE_MAX}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : arbre de 756 ; divisions successives de 1 650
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
# Exercice 5 : simplifier 756/1650 en barrant les facteurs communs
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
# Exercice 6 : macarons
# ---------------------------------------------------------------------------
MACARONS = (156, 120)
CHOCO, FRAMB = ("otOrange!60!black", "otOrange!35!black"), ("otRed!45", "otRed!75!black")


def macaron(x, y, coul, r=0.11):
    return rf"\filldraw[fill={coul[0]}, draw={coul[1]}, line width=0.3pt] ({f2(x)},{f2(y)}) circle ({r});"


def macarons_enonce():
    t = [r"\begin{tikzpicture}"]
    for k, (n, coul, nom, x0) in enumerate(((156, CHOCO, "au chocolat", 0.0), (120, FRAMB, "à la framboise", 3.3))):
        # icône d'un macaron et le nombre : aucun dessin ne prétend en montrer 156
        t.append(rf"\draw[otMuted, line width=0.8pt, rounded corners=6pt] ({f2(x0)},0) rectangle ({f2(x0 + 2.8)},1.5);")
        t.append(macaron(x0 + 0.85, 0.75, coul, 0.36))
        t.append(rf"\node[anchor=west, text=otInk, font=\otRegular\bfseries\fontsize{{14}}{{16}}\selectfont] at ({f2(x0 + 1.35)},0.75) {{$\times\,{n}$}};")
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at ({f2(x0 + 1.4)},-0.08) {{${n}$ macarons\\{nom}}};")
    t.append(rf"\draw[otMuted, line width=1pt, -{{Stealth[length=2.6mm]}}] (6.35,0.75) -- (7.05,0.75);")
    for i in range(3):
        y = 1.35 - i * 0.55
        t.append(rf"\draw[otNavy, line width=0.7pt, rounded corners=2pt] (7.25,{f2(y)}) rectangle (8.05,{f2(y - 0.42)});")
    t.append(rf"\node[text=otNavy] at (7.65,-0.25) {{$?$}};")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at (7.65,-0.45) {{boîtes\\identiques}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def boites():
    from math import gcd
    a, b = MACARONS
    g = gcd(a, b)
    ca, cb = a // g, b // g
    cols = 4
    s, pad = 0.27, 0.18
    bw = 5 * s + 2 * pad - s + 0.22
    bh = 5 * s + 2 * pad - s + 0.22
    t = [r"\begin{tikzpicture}"]
    for k in range(g):
        bx, by = (k % cols) * (bw + 0.3), -(k // cols) * (bh + 0.3)
        t.append(rf"\draw[otNavy, line width=0.8pt, rounded corners=3pt] ({f2(bx)},{f2(by)}) rectangle ({f2(bx + bw)},{f2(by - bh)});")
        for i in range(ca + cb):
            r, c = i // 5, i % 5
            t.append(macaron(bx + pad + 0.11 + c * s, by - pad - 0.11 - r * s, CHOCO if i < ca else FRAMB, 0.1))
    L = cols * (bw + 0.3) - 0.3
    H = (g // cols) * (bh + 0.3) - 0.3
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at ({f2(L / 2)},{f2(-H - 0.12)}) {{{g} boîtes, chacune avec\\{ca} macarons au chocolat et {cb} à la framboise}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 7 : deux phares
# ---------------------------------------------------------------------------
PHARES = (18, 24)


def phare(x, coul, texte):
    t = [rf"\fill[otMuted!25] ({f2(x - 0.32)},0) -- ({f2(x - 0.2)},1.7) -- ({f2(x + 0.2)},1.7) -- ({f2(x + 0.32)},0) -- cycle;"]
    t.append(rf"\draw[otNavy, line width=0.7pt] ({f2(x - 0.32)},0) -- ({f2(x - 0.2)},1.7) -- ({f2(x + 0.2)},1.7) -- ({f2(x + 0.32)},0);")
    for yy in (0.45, 1.0):
        t.append(rf"\fill[{coul}!70] ({f2(x - 0.29)},{f2(yy)}) rectangle ({f2(x + 0.29)},{f2(yy + 0.18)});")
    t.append(rf"\filldraw[fill=otOrange!25, draw=otNavy, line width=0.6pt] ({f2(x - 0.2)},1.7) rectangle ({f2(x + 0.2)},2.1);")
    t.append(rf"\draw[otNavy, line width=0.7pt] ({f2(x - 0.26)},2.1) -- ({f2(x)},2.38) -- ({f2(x + 0.26)},2.1);")
    for a in (-18, 0, 18):
        t.append(rf"\draw[otOrange, line width=1pt] ({f2(x + 0.3)},{f2(1.9 + 0.3 * sin(radians(a)))}) -- ({f2(x + 0.85)},{f2(1.9 + 0.85 * sin(radians(a)))});")
        t.append(rf"\draw[otOrange, line width=1pt] ({f2(x - 0.3)},{f2(1.9 + 0.3 * sin(radians(a)))}) -- ({f2(x - 0.85)},{f2(1.9 + 0.85 * sin(radians(a)))});")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at ({f2(x)},-0.1) {{{texte}}};")
    return t


def phares_enonce():
    a, b = PHARES
    t = [r"\begin{tikzpicture}"]
    t.append(r"\fill[otSky] (-1.2,-0.02) rectangle (5.2,0.02);")
    t += phare(0.0, "otRed", rf"un éclair\\toutes les ${a}$ s")
    t += phare(4.0, "otGreenDark", rf"un éclair\\toutes les ${b}$ s")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FRISE_MAX = 150


def frise():
    a, b = PHARES
    from math import lcm
    m = lcm(a, b)
    s = 0.039
    t = [r"\begin{tikzpicture}"]
    for k in range(0, FRISE_MAX // m + 1):
        x = k * m * s
        t.append(rf"\fill[otGreen!18] ({f2(x - 0.22)},-1.45) rectangle ({f2(x + 0.22)},1.05);")
    for y, p, coul, nom in ((0.6, a, NAVY, r"1\textsuperscript{er} phare"), (-0.6, b, ORANGE, r"2\textsuperscript{e} phare")):
        t.append(rf"\draw[otMuted, line width=0.6pt] (0,{f2(y)}) -- ({f2(FRISE_MAX * s)},{f2(y)});")
        t.append(rf"\node[anchor=east, text={coul}, font={PETIT}] at (-0.35,{f2(y)}) {{{nom}}};")
        for v in range(0, FRISE_MAX + 1, p):
            x = v * s
            t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle (2.2pt);")
            t.append(rf"\node[anchor=south, text={coul}, font={PETIT}, inner sep=2pt] at ({f2(x)},{f2(y + 0.08)}) {{{v}}};")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}, align=center] at ({f2(FRISE_MAX * s / 2)},-1.5) {{en vert : les deux phares s’allument ensemble,\\toutes les {m} s}};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}] at ({f2(FRISE_MAX * s + 0.1)},0) {{en s}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 8 : pièce de 3,36 m sur 2,16 m, dalles carrées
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
    "critere-de-divisibilite-par-9-somme-des-chiffres": somme_chiffres(),
    "grille-des-nombres-de-1-a-60": grille(False),
    "crible-d-eratosthene-nombres-premiers-jusqu-a-60": grille(True),
    "arbre-decomposition-756-a-completer": arbre(False),
    "arbre-decomposition-756-facteurs-premiers": arbre(True),
    "divisions-successives-1650-facteurs-premiers": echelle(),
    "fraction-756-sur-1650-facteurs-communs-entoures": facteurs_barres(),
    "macarons-156-chocolat-120-framboise-boites": macarons_enonce(),
    "douze-boites-13-macarons-chocolat-10-framboise": boites(),
    "deux-phares-eclairs-toutes-les-18-et-24-secondes": phares_enonce(),
    "frise-multiples-de-18-et-24-rencontre-a-72": frise(),
    "plan-piece-3-36-m-sur-2-16-m-dalle-carree": piece(False),
    "carrelage-14-sur-9-dalles-de-24-cm": piece(True),
    "carte-exercices-arithmetique-3e": carte(),
}
