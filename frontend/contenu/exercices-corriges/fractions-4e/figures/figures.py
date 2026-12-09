# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les fractions (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fractions-4e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées à partir des données ci-dessous (réservoir, tarte,
trajet, bidon, inverses, arbres de calcul, dépenses de Léa) : ../verifier.py
relit ces données et les compare à la page.
"""
from fractions import Fraction as F
from math import lcm

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
NB = r"\fontsize{12}{14}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"
VERT_F = "otGreen!45"
ORANGE_F = "otOrange!45"
BLEU_F = "otNavy!22"
EAU = "otNavy!38"
EAU_CLAIR = "otNavy!14"
PATE = "otOrange!35"
PATE_T = "otOrange!80!black"


def f2(x):
    return f"{float(x):.3f}"


def tex(v, droit=True):
    """Fraction en écriture mathématique : -\\dfrac{3}{4} ; 5."""
    v = F(v)
    s = "-" if v < 0 else ""
    a = abs(v)
    if a.denominator == 1:
        return s + str(a.numerator)
    cmd = r"\dfrac" if droit else r"\frac"
    return s + cmd + f"{{{a.numerator}}}{{{a.denominator}}}"


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
A_TERMES = (F(2, 3), F(5, 6))           # exercice 1 : A = 2/3 + 5/6
MULTIPLES = (4, 6, 24)                  # multiples de 4 et de 6 jusqu'à 24
RESERVOIR = (F(3, 8), F(1, 3))          # rempli aux 3/8, l'orage ajoute 1/3 de la capacité
TRAJET = (45, F(3, 5))                  # exercice 2 : 45 km, 3/5 parcourus
TARTE = (F(3, 4), F(2, 3))              # il reste 3/4, Tom mange les 2/3 du reste
BIDON = (12, F(3, 4))                   # exercice 3 : 12 L, bouteilles de 3/4 L
INVERSES = [F(4, 7), F(-3), F(1, 5), F(1, 4)]   # le dernier est écrit 0,25
LEA = (F(1, 6), F(3, 5), 20)            # exercice 4 : livre 1/6, jeu 3/5 du reste, il reste 20 €


def lea():
    livre, part_jeu, reste_final = LEA
    apres_livre = 1 - livre
    jeu = part_jeu * apres_livre
    reste = 1 - livre - jeu
    somme = F(reste_final) / reste
    return {"apres_livre": apres_livre, "jeu": jeu, "depense": livre + jeu, "reste": reste, "somme": somme,
            "prix_livre": livre * somme, "prix_jeu": jeu * somme}


# ---------------------------------------------------------------------------
# Petits outils de dessin
# ---------------------------------------------------------------------------
def barre(x, y, L, h, n, segments, trait="otNavy"):
    """Barre de longueur L partagée en n parts ; segments = [(parts, remplissage)] depuis la gauche."""
    c = L / n
    t, k = [], 0
    for nb, fond in segments:
        if fond:
            t.append(rf"\fill[{fond}] ({f2(x + k * c)},{f2(y)}) rectangle ({f2(x + (k + nb) * c)},{f2(y + h)});")
        k += nb
    for i in range(1, n):
        t.append(rf"\draw[{trait}, line width=0.6pt] ({f2(x + i * c)},{f2(y)}) -- ({f2(x + i * c)},{f2(y + h)});")
    t.append(rf"\draw[{trait}, line width=1pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + L)},{f2(y + h)});")
    return t


def accolade(x1, y1, x2, y2, texte, pos="above", miroir=False, police=PETIT, align="center", couleur="otInk"):
    m = ", mirror" if miroir else ""
    return (rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=5pt{m}}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)}) "
            rf"node[midway, {pos}=7pt, text={couleur}, font={police}, align={align}] {{{texte}}};")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 1 : sommes et différences
# ---------------------------------------------------------------------------
def reservoir_enonce():
    rempli, ajout = RESERVOIR
    W, H = 2.2, 4.0
    n = rempli.denominator
    hr = H * rempli
    t = debut()
    t.append(rf"\fill[{EAU}] (0,0) rectangle ({f2(W)},{f2(hr)});")
    for i in range(1, n):
        y = H * i / n
        t.append(rf"\draw[otNavy!60, line width=0.6pt] ({f2(W - 0.3)},{f2(y)}) -- ({f2(W)},{f2(y)});")
    t.append(rf"\draw[otNavy, line width=1.4pt] (0,{f2(H)}) -- (0,0) -- ({f2(W)},0) -- ({f2(W)},{f2(H)});")
    t.append(accolade(W + 0.15, hr, W + 0.15, 0, rf"rempli aux ${tex(rempli)}$", pos="right", align="left"))
    for x, y in [(0.35, 5.05), (0.85, 4.7), (1.35, 5.1), (1.85, 4.75), (0.6, 4.45), (1.6, 4.4), (1.1, 4.85)]:
        t.append(rf"\draw[otNavy!65, line width=1pt, line cap=round] ({f2(x)},{f2(y)}) -- ({f2(x - 0.1)},{f2(y - 0.28)});")
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}, align=left] at ({f2(W + 0.4)},4.75) {{l’orage ajoute ${tex(ajout)}$\\de la capacité}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({f2(W / 2)},-0.15) {{gradué en huitièmes}};")
    return fin(t)


def barres_somme():
    a, b = A_TERMES
    d = lcm(a.denominator, b.denominator)
    na, nb = int(a * d), int(b * d)
    U, h = 3.6, 0.55
    t = debut()
    lignes = [(3.3, a.denominator, [(a.numerator, VERT_F)], rf"${tex(a)}$", f"{a.numerator} tiers"),
              (2.35, d, [(na, VERT_F)], rf"$= \dfrac{{{na}}}{{{d}}}$", f"{na} sixièmes"),
              (1.4, d, [(nb, ORANGE_F)], rf"$+\;{tex(b)}$", f"{nb} sixièmes")]
    for y, n, seg, lib, note in lignes:
        t += barre(0, y, U, h, n, seg)
        t.append(rf"\node[anchor=east, text=otInk] at (-0.2,{f2(y + h / 2)}) {{{lib}}};")
        t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}] at ({f2(U + 0.25)},{f2(y + h / 2)}) {{{note}}};")
    # même longueur : 2 tiers = 4 sixièmes
    xg = U * a
    t.append(rf"\draw[otGreenDark, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(xg)},{f2(3.3 - 0.05)}) -- ({f2(xg)},{f2(2.35 + h + 0.05)});")
    # la somme : 9 sixièmes sur deux unités
    y4, ecart = 0.2, 0.25
    total = na + nb
    t += barre(0, y4, U, h, d, [(na, VERT_F), (d - na, ORANGE_F)])
    t += barre(U + ecart, y4, U, h, d, [(total - d, ORANGE_F)])
    t.append(rf"\node[anchor=east, text=otInk] at (-0.2,{f2(y4 + h / 2)}) {{$= \dfrac{{{total}}}{{{d}}}$}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({f2(U / 2)},{f2(y4 - 0.12)}) {{une unité entière}};")
    reste = F(total - d, d)
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({f2(U + ecart + U / 2)},{f2(y4 - 0.12)}) {{$\dfrac{{{total - d}}}{{{d}}} = {tex(reste)}$}};")
    return fin(t)


def multiples():
    a, b, haut = MULTIPLES
    p = lcm(a, b)
    s = 0.27
    t = debut()
    rangs = [(a, 2.1), (b, 0.55)]
    for k, y in rangs:
        t.append(rf"\node[anchor=west, text=otInk, font={TXT}] at (0,{f2(y + 0.62)}) {{Multiples de ${k}$}};")
        for v in range(k, haut + 1, k):
            if v == p:
                st = "draw=otGreenDark, line width=1.4pt, fill=otGreen!30, text=otGreenDark"
            elif v % a == 0 and v % b == 0:
                st = "draw=otGreenDark, line width=0.8pt, fill=white, text=otGreenDark"
            else:
                st = "draw=otNavy, line width=0.8pt, fill=white, text=otInk"
            t.append(rf"\node[{st}, rounded corners=3pt, minimum width=0.68cm, minimum height=0.52cm, font={NB}] ({'m' + str(k) + '_' + str(v)}) at ({f2(v * s)},{f2(y)}) {{${v}$}};")
    t.append(rf"\draw[otGreenDark, line width=0.9pt, dash pattern=on 3pt off 2pt] (m{a}_{p}.south) -- (m{b}_{p}.north);")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={TXT}] at ({f2(p * s)},{f2(0.55 - 0.42)}) {{${p}$ : le plus petit multiple commun de ${a}$ et de ${b}$}};")
    return fin(t)


def reservoir_vingt_quatriemes():
    rempli, ajout = RESERVOIR
    d = lcm(rempli.denominator, ajout.denominator)
    n1, n2 = int(rempli * d), int(ajout * d)
    W, H = 2.2, 6.0
    c = H / d
    y1, y2 = n1 * c, (n1 + n2) * c
    t = debut()
    t.append(rf"\fill[{EAU}] (0,0) rectangle ({f2(W)},{f2(y1)});")
    t.append(rf"\fill[{EAU_CLAIR}] (0,{f2(y1)}) rectangle ({f2(W)},{f2(y2)});")
    for i in range(1, d):
        t.append(rf"\draw[otNavy!45, line width=0.35pt] (0,{f2(i * c)}) -- ({f2(W)},{f2(i * c)});")
    t.append(rf"\draw[otNavy, line width=1.4pt] (0,{f2(H)}) -- (0,0) -- ({f2(W)},0) -- ({f2(W)},{f2(H)});")
    x = W + 0.15
    t.append(accolade(x, y1 - 0.03, x, 0, rf"avant l’orage\\[4pt]${tex(rempli)} = \dfrac{{{n1}}}{{{d}}}$", pos="right", align="left"))
    t.append(accolade(x, y2 - 0.03, x, y1 + 0.03, rf"l’orage\\[4pt]${tex(ajout)} = \dfrac{{{n2}}}{{{d}}}$", pos="right", align="left"))
    t.append(accolade(x, H, x, y2 + 0.03, rf"vide\\[4pt]$\dfrac{{{d - n1 - n2}}}{{{d}}}$", pos="right", align="left"))
    t.append(accolade(-0.15, 0, -0.15, y2, rf"rempli\\[4pt]$\dfrac{{{n1 + n2}}}{{{d}}}$", pos="left", align="right", couleur="otNavy"))
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({f2(W / 2)},-0.15) {{${d}$ parts égales}};")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : produits et fraction d'une quantité
# ---------------------------------------------------------------------------
def tarte():
    reste, part = TARTE
    R = 1.35
    n = reste.denominator
    angle = 360 * (1 - reste)          # la part déjà mangée, en haut à droite
    t = debut()
    t.append(rf"\fill[{PATE}] (0,0) -- ({f2(angle)}:{R}) arc[start angle={f2(angle)}, end angle=360, radius={R}] -- cycle;")
    t.append(rf"\draw[otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt] (0,0) -- (0:{R}) arc[start angle=0, end angle={f2(angle)}, radius={R}] -- cycle;")
    t.append(rf"\draw[{PATE_T}, line width=1.2pt] ({f2(angle)}:{R}) arc[start angle={f2(angle)}, end angle=360, radius={R}];")
    for k in range(n):
        t.append(rf"\draw[{PATE_T}, line width=1pt] (0,0) -- ({f2(k * 360 / n)}:{R});")
    t.append(rf"\node[anchor=south west, text=otMuted, font={PETIT}] at ({f2(angle / 2)}:{f2(R + 0.08)}) {{déjà mangé}};")
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}] at ({f2(R + 0.55)},0.05) {{il reste ${tex(reste)}$ de la tarte}};")
    t.append(rf"\node[anchor=west, text={PATE_T}, font={TXT}, align=left] at ({f2(R + 0.55)},-1.0) {{Tom mange les ${tex(part)}$\\de ce reste}};")
    return fin(t)


def bande_trajet():
    total, part = TRAJET
    n = part.denominator
    k = part.numerator
    L, h = 7.5, 0.7
    c = L / n
    t = debut()
    t += barre(0, 0, L, h, n, [(k, VERT_F)])
    for i in range(n):
        t.append(rf"\node[text=otInk, font={TXT}] at ({f2((i + 0.5) * c)},{f2(h / 2)}) {{${total // n}$ km}};")
    t.append(accolade(0, h + 0.12, L, h + 0.12, rf"trajet : ${total}$ km, soit ${n}$ parts de ${total} \div {n} = {total // n}$ km", police=TXT))
    t.append(accolade(0, -0.12, k * c - 0.03, -0.12, rf"parcouru : ${k} \times {total // n} = {k * total // n}$ km", pos="below", miroir=True, couleur="otGreenDark"))
    t.append(accolade(k * c + 0.03, -0.12, L, -0.12, rf"reste : ${total - k * total // n}$ km", pos="below", miroir=True))
    return fin(t)


def modele_aire():
    reste, part = TARTE
    cols, rangs = reste.denominator, part.denominator
    cw, rh = 1.5, 1.1
    W, H = cols * cw, rangs * rh
    pris = reste.numerator                  # colonnes qui restent
    tom = part.numerator                    # rangées mangées par Tom
    t = debut()
    t.append(rf"\fill[otRule!80] ({f2(pris * cw)},0) rectangle ({f2(W)},{f2(H)});")
    t.append(rf"\fill[{VERT_F}] (0,{f2((rangs - tom) * rh)}) rectangle ({f2(pris * cw)},{f2(H)});")
    t.append(rf"\fill[otSky] (0,0) rectangle ({f2(pris * cw)},{f2((rangs - tom) * rh)});")
    for i in range(1, cols):
        t.append(rf"\draw[otNavy, line width=0.7pt] ({f2(i * cw)},0) -- ({f2(i * cw)},{f2(H)});")
    for j in range(1, rangs):
        t.append(rf"\draw[otNavy, line width=0.7pt] (0,{f2(j * rh)}) -- ({f2(W)},{f2(j * rh)});")
    t.append(rf"\draw[otNavy, line width=1.2pt] (0,0) rectangle ({f2(W)},{f2(H)});")
    t.append(accolade(0, H + 0.12, pris * cw - 0.03, H + 0.12, rf"le reste : ${tex(reste)}$ de la tarte"))
    t.append(accolade(pris * cw + 0.03, H + 0.12, W, H + 0.12, r"déjà\\mangé", couleur="otMuted"))
    t.append(accolade(-0.12, (rangs - tom) * rh, -0.12, H, rf"${tex(part)}$\\du reste", pos="left", align="right", couleur="otGreenDark"))
    total = cols * rangs
    n_tom, n_reste = pris * tom, pris * (rangs - tom)
    y = -0.6
    t.append(rf"\fill[{VERT_F}] (0,{f2(y - 0.17)}) rectangle (0.34,{f2(y + 0.17)}); \draw[otNavy, line width=0.6pt] (0,{f2(y - 0.17)}) rectangle (0.34,{f2(y + 0.17)});")
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}] at (0.5,{f2(y)}) {{Tom : ${n_tom}$ cases sur ${total}$, $\dfrac{{{n_tom}}}{{{total}}} = {tex(F(n_tom, total))}$}};")
    y = -1.5
    t.append(rf"\fill[otSky] (0,{f2(y - 0.17)}) rectangle (0.34,{f2(y + 0.17)}); \draw[otNavy, line width=0.6pt] (0,{f2(y - 0.17)}) rectangle (0.34,{f2(y + 0.17)});")
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}] at (0.5,{f2(y)}) {{il reste ${n_reste}$ cases sur ${total}$, $\dfrac{{{n_reste}}}{{{total}}} = {tex(F(n_reste, total))}$}};")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : inverse et division
# ---------------------------------------------------------------------------
def bidon_bouteille():
    litres, contenance = BIDON
    t = debut()
    # le bidon
    t.append(r"\fill[otOrange!30] (0.06,0.06) rectangle (1.84,2.2);")
    t.append(r"\draw[otNavy, line width=1.3pt, rounded corners=6pt] (0,0) rectangle (1.9,2.5);")
    t.append(r"\draw[otNavy, line width=2.2pt, rounded corners=3pt] (0.45,2.5) -- (0.45,2.88) -- (1.05,2.88) -- (1.05,2.5);")
    t.append(r"\filldraw[draw=otNavy, fill=otGreenDark, line width=0.8pt] (1.42,2.5) rectangle (1.72,2.74);")
    t.append(rf"\node[text=otInk, font=\fontsize{{15}}{{18}}\selectfont] at (0.95,1.15) {{${litres}$ L}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at (0.95,-0.15) {{le bidon}};")
    # la bouteille
    x0, x1 = 4.4, 5.3
    forme = (rf"({x0},0) -- ({x1},0) -- ({x1},1.7) .. controls ({x1},2.0) and ({f2(x1 - 0.25)},2.05) .. ({f2(x1 - 0.28)},2.3) -- ({f2(x1 - 0.28)},2.62) "
             rf"-- ({f2(x0 + 0.28)},2.62) -- ({f2(x0 + 0.28)},2.3) .. controls ({f2(x0 + 0.25)},2.05) and ({x0},2.0) .. ({x0},1.7) -- cycle")
    t.append(rf"\begin{{scope}}\clip {forme}; \fill[otOrange!30] ({x0},0) rectangle ({x1},1.75); \end{{scope}}")
    t.append(rf"\draw[otNavy, line width=1.2pt] {forme};")
    t.append(rf"\fill[otGreenDark] ({f2(x0 + 0.26)},2.62) rectangle ({f2(x1 - 0.26)},2.82);")
    t.append(rf"\node[anchor=north, text=otInk, font={TXT}, align=center] at ({f2((x0 + x1) / 2)},-0.15) {{une bouteille\\[4pt]${tex(contenance)}$ L}};")
    t.append(rf"\draw[otNavy, line width=1pt, {FLECHE}] (2.15,1.25) -- (4.15,1.25) node[midway, above=4pt, text=otMuted, font={PETIT}, align=center] {{on remplit\\des bouteilles}};")
    return fin(t)


def inverses():
    t = debut()
    ys = [3.3, 2.2, 1.1, 0.0]
    t.append(rf"\node[text=otMuted, font={PETIT}] at (0.8,4.1) {{le nombre}};")
    t.append(rf"\node[text=otMuted, font={PETIT}] at (3.6,4.1) {{son inverse}};")
    for k, (v, y) in enumerate(zip(INVERSES, ys)):
        inv = 1 / v
        ecrit = r"0{,}25 = \dfrac{1}{4}" if k == 3 else tex(v)
        t.append(rf"\node[anchor=east, draw=otNavy, line width=0.9pt, fill=otSky, rounded corners=3pt, minimum width=1.3cm, minimum height=0.85cm, "
                 rf"text=otInk, font={NB}] (n{k}) at (1.45,{f2(y)}) {{${ecrit}$}};")
        t.append(rf"\node[anchor=west, draw=otGreenDark, line width=0.9pt, fill=otGreen!18, rounded corners=3pt, minimum width=1.3cm, minimum height=0.85cm, "
                 rf"text=otGreenDark, font={NB}] (i{k}) at (2.95,{f2(y)}) {{${tex(inv)}$}};")
        t.append(rf"\draw[otGreenDark, line width=0.9pt, {FLECHE}] (n{k}.east) -- (i{k}.west) node[midway, above=2pt, text=otMuted, font={PETIT}] {{inverse}};")
        g = r"0{,}25" if k == 3 else (rf"({tex(v)})" if v < 0 else tex(v))
        d = rf"\left({tex(inv)}\right)" if inv < 0 else tex(inv)
        t.append(rf"\node[anchor=west, text=otInk, font={TXT}] at (4.65,{f2(y)}) {{${g} \times {d} = {v * inv}$}};")
    return fin(t)


def droite_bouteilles():
    litres, contenance = BIDON
    n = int(litres / contenance)
    s = 0.62
    t = debut()
    L = litres * s
    t.append(rf"\draw[otNavy, line width=1pt, {FLECHE}] (-0.2,0) -- ({f2(L + 0.45)},0);")
    for k in range(n + 1):
        x = float(k * contenance) * s
        grand = (k * contenance).denominator == 1 and (k * contenance) % 3 == 0
        t.append(rf"\draw[otNavy, line width={'1pt' if grand else '0.6pt'}] ({f2(x)},{'-0.14' if grand else '-0.08'}) -- ({f2(x)},{'0.14' if grand else '0.08'});")
        if grand:
            v = int(k * contenance)
            t.append(rf"\node[anchor=north, text=otInk, font={TXT}] at ({f2(x)},-0.2) {{${v}$}};")
    t.append(rf"\node[anchor=north west, text=otMuted, font={PETIT}] at ({f2(L + 0.2)},-0.2) {{litres}};")
    for k in range(n):
        xa, xb = float(k * contenance) * s, float((k + 1) * contenance) * s
        coul = "otGreenDark" if k % 2 == 0 else "otNavy"
        t.append(rf"\draw[{coul}, line width=0.9pt, -{{Stealth[length=1.4mm]}}] ({f2(xa + 0.02)},0.08) .. controls ({f2(xa + 0.1)},0.5) and ({f2(xb - 0.1)},0.5) .. ({f2(xb - 0.02)},0.1);")
    t.append(accolade(0, 0.62, L, 0.62, rf"${n}$ bonds de ${tex(contenance)}$ L : ${litres} \div {tex(contenance)} = {n}$", police=TXT))
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : les dépenses de Léa
# ---------------------------------------------------------------------------
def flux_lea():
    livre, part_jeu, reste_final = LEA
    boite = ("draw=otNavy, line width=0.9pt, fill=otSky, rounded corners=4pt, minimum width=4.6cm, minimum height=0.8cm, "
             "align=center, text=otInk, font=" + TXT)
    fin_b = ("draw=otGreenDark, line width=1pt, fill=otGreen!14, rounded corners=4pt, minimum width=4.6cm, minimum height=0.8cm, "
             "align=center, text=otGreenDark, font=" + TXT)
    t = debut()
    t.append(rf"\node[{boite}] (b0) at (0,0) {{somme reçue par Léa : ? €}};")
    t.append(rf"\node[{boite}] (b1) at (0,-2.1) {{ce qui reste après le livre}};")
    t.append(rf"\node[{fin_b}] (b2) at (0,-4.2) {{il reste ${reste_final}$ €}};")
    t.append(rf"\draw[otNavy, line width=1pt, {FLECHE}] (b0.south) -- (b1.north);")
    t.append(rf"\draw[otNavy, line width=1pt, {FLECHE}] (b1.south) -- (b2.north);")
    t.append(rf"\node[anchor=west, text={PATE_T}, font={TXT}] at (0.3,-1.05) {{livre : ${tex(livre)}$ de la somme reçue}};")
    t.append(rf"\node[anchor=west, text=otNavy, font={TXT}] at (0.3,-3.15) {{jeu : ${tex(part_jeu)}$ de ce reste}};")
    return fin(t)


def bande_lea(euros):
    livre, part_jeu, reste_final = LEA
    v = lea()
    n = livre.denominator
    p_livre = int(livre * n)
    p_jeu = int(v["jeu"] * n)
    p_reste = n - p_livre - p_jeu
    L, h = 7.2, 0.75
    c = L / n
    t = debut()
    t += barre(0, 0, L, h, n, [(p_livre, ORANGE_F), (p_jeu, BLEU_F), (p_reste, VERT_F)])
    part = v["somme"] / n
    if euros:
        for i in range(n):
            t.append(rf"\node[text=otInk, font={TXT}] at ({f2((i + 0.5) * c)},{f2(h / 2)}) {{${part}$ €}};")
        t.append(accolade(0, h + 0.12, L, h + 0.12, rf"somme reçue : ${n} \times {part} = {v['somme']}$ €", police=TXT))
        x1, x2 = p_livre * c, (p_livre + p_jeu) * c
        t.append(accolade(0, -0.12, x1 - 0.03, -0.12, rf"livre\\[4pt]${v['prix_livre']}$ €", pos="below", miroir=True, couleur=PATE_T))
        t.append(accolade(x1 + 0.03, -0.12, x2 - 0.03, -0.12, rf"jeu\\[4pt]${p_jeu} \times {part} = {v['prix_jeu']}$ €", pos="below", miroir=True, couleur="otNavy"))
        t.append(accolade(x2 + 0.03, -0.12, L, -0.12, rf"reste : ${tex(v['reste'])}$\\[4pt]${p_reste} \times {part} = {reste_final}$ €", pos="below", miroir=True, couleur="otGreenDark"))
    else:
        t.append(accolade(p_livre * c + 0.03, h + 0.12, L, h + 0.12, rf"après le livre : ${tex(v['apres_livre'])}$, soit ${n - p_livre}$ parts"))
        x1, x2 = p_livre * c, (p_livre + p_jeu) * c
        t.append(accolade(0, -0.12, x1 - 0.03, -0.12, rf"livre\\[4pt]${tex(livre)}$", pos="below", miroir=True, couleur=PATE_T))
        t.append(accolade(x1 + 0.03, -0.12, x2 - 0.03, -0.12, rf"jeu : ${p_jeu}$ parts sur ${n - p_livre}$\\[4pt]$\dfrac{{{p_jeu}}}{{{n}}} = {tex(v['jeu'])}$", pos="below", miroir=True, couleur="otNavy"))
        t.append(accolade(x2 + 0.03, -0.12, L, -0.12, rf"reste\\[4pt]$\dfrac{{{p_reste}}}{{{n}}} = {tex(v['reste'])}$", pos="below", miroir=True, couleur="otGreenDark"))
    return fin(t)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Fractions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Addition, soustraction", "Multiplication", "Inverse et division", "Problème de synthèse"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # 3/4 = 6/8 en deux barres de même longueur
    t += barre(5.5, 3.35, 2.8, 0.5, 4, [(3, VERT_F)])
    t += barre(5.5, 2.45, 2.8, 0.5, 8, [(6, VERT_F)])
    t.append(r"\draw[otGreenDark, line width=0.8pt, dash pattern=on 3pt off 2pt] (7.6,3.3) -- (7.6,3.0);")
    t.append(r"\node[text=otNavy, font=\fontsize{15}{18}\selectfont] at (6.9,1.35) {$\dfrac{3}{4} = \dfrac{6}{8}$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "reservoir-eau-de-pluie-rempli-aux-trois-huitiemes": reservoir_enonce(),
    "addition-de-fractions-deux-tiers-plus-cinq-sixiemes-en-barres": barres_somme(),
    "multiples-de-4-et-de-6-denominateur-commun-12": multiples(),
    "reservoir-en-vingt-quatriemes-dix-sept-remplis-sept-vides": reservoir_vingt_quatriemes(),
    "tarte-dont-il-reste-les-trois-quarts": tarte(),
    "trois-cinquiemes-de-45-km-bande-de-5-parts": bande_trajet(),
    "deux-tiers-des-trois-quarts-d-une-tarte-modele-d-aire": modele_aire(),
    "bidon-de-12-litres-et-bouteille-de-trois-quarts-de-litre": bidon_bouteille(),
    "un-nombre-et-son-inverse-produit-egal-a-1": inverses(),
    "seize-bouteilles-de-trois-quarts-de-litre-dans-12-litres": droite_bouteilles(),
    "depenses-de-lea-livre-un-sixieme-jeu-trois-cinquiemes-du-reste": flux_lea(),
    "bande-en-sixiemes-livre-jeu-et-reste": bande_lea(False),
    "bande-en-sixiemes-10-euros-par-part-somme-60-euros": bande_lea(True),
    "carte-exercices-fractions-4e": carte(),
}
