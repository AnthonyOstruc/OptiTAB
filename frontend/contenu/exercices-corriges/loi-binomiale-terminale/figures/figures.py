# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur la loi binomiale : Terminale ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/loi-binomiale-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
diagrammes en barres sont à l'échelle : chaque hauteur est la probabilité
exacte calculée ici par la formule de la loi binomiale ; les arbres portent
les probabilités de la page. ../verifier.py relit ces données et les compare
à la page.

La page a 4 exercices : ex1_* (arbre de trois lancers francs), ex2_* (QCM
répondu au hasard), ex3_* (composants défectueux, probabilités cumulées) et
ex4_* (type bac : arbre pondéré puis loi binomiale et seuil).
"""
from fractions import Fraction as F
from math import comb

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
MATHP = r"\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = (3, F(7, 10))                     # trois lancers francs, réussite 0,7
EX2 = (8, F(1, 4))                      # QCM : 8 questions, 4 réponses dont une juste
EX2_BAREME = (1, F(1, 2))               # +1 par bonne réponse, −0,5 par mauvaise
EX3 = (40, F(3, 100))                   # 40 composants, 3 % de défectueux
EX3_SEUIL = F(95, 100)                  # plus petit k tel que P(X ⩽ k) ⩾ 0,95
EX3_OBS = 5                             # 5 défectueux observés
EX4_A, EX4_WA, EX4_WNA = F(25, 100), F(76, 100), F(28, 100)   # graines de l'année, germination si de l'année, sinon
EX4_N = 15                              # élèves interrogés
EX4_SEUIL = (F(1, 1000), 14)            # 0,6ⁿ ⩽ 0,001 à partir de n = 14


def loi(n, p):
    return [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d=None):
    """Écriture décimale française exacte (ou arrondie à d décimales) pour LaTeX."""
    x = F(x)
    if d is None:
        d = 0
        while (x * 10 ** d).denominator != 1 and d < 15:
            d += 1
    return f"{float(x):.{d}f}".replace(".", "{,}")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, fond=False):
    f = "fill=white, " if fond else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, {f}inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def legende(t, x, y, lignes, police=LEG, pas=0.58):
    """Lignes de texte centrées sous la figure (ancre nord) ; renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= pas + (0.4 if r"\dfrac" in texte else 0)
    return y


# ---------------------------------------------------------------------------
# Diagramme en barres d'une loi (échelle exacte)
# ---------------------------------------------------------------------------
def diagramme(t, x0, y0, valeurs, ks, k_y, pas, larg, couleurs, ticks, titre_y=r"$P(X = k)$", valeurs_ecrites=None,
              etiq_k=True, ymax=None):
    """Barres de hauteur valeur × k_y ; ks : valeurs de k ; couleurs : une par barre ;
    ticks : graduations de l'axe vertical ; valeurs_ecrites[k] = texte au-dessus de la barre."""
    haut = (ymax if ymax is not None else max(float(v) for v in valeurs)) * k_y
    xfin = x0 + 0.25 + pas * len(valeurs)
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y0)}) -- ({f2(xfin + 0.3)},{f2(y0)});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y0)}) -- ({f2(x0)},{f2(y0 + haut + 0.8)});")
    etiq(t, xfin + 0.35, y0, "$k$", ancre="west", coul="otMuted", police=MATHP)
    etiq(t, x0 + 0.1, y0 + haut + 0.8, titre_y, ancre="west", coul="otMuted", police=MATHP)
    for g in ticks:
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0 - 0.08)},{f2(y0 + float(g) * k_y)}) -- ({f2(x0)},{f2(y0 + float(g) * k_y)});")
        etiq(t, x0 - 0.12, y0 + float(g) * k_y, f"${dec(g)}$", ancre="east", coul="otMuted", police=PETIT)
    centres = {}
    for i, (v, k) in enumerate(zip(valeurs, ks)):
        x = x0 + 0.25 + pas * i + (pas - larg) / 2
        coul = couleurs[i]
        h = float(v) * k_y
        if h > 0.004:
            t.append(rf"\filldraw[fill={coul}!55, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + h)});")
        centres[k] = x + larg / 2
        if etiq_k:
            etiq(t, x + larg / 2, y0 - 0.1, f"${k}$", ancre="north", coul="otInk", police=PETIT)
        if valeurs_ecrites and k in valeurs_ecrites:
            etiq(t, x + larg / 2, y0 + h + 0.06, valeurs_ecrites[k], ancre="south", coul=coul, police=PETIT)
    return centres, xfin


# ---------------------------------------------------------------------------
# Arbre de trois épreuves de Bernoulli (exercice 1)
# ---------------------------------------------------------------------------
S, NS = "S", r"\overline{S}"


def arbre3(t, x0, y0, p, chemins, feuilles, dx=1.85, dys=(2.2, 1.1, 0.55)):
    """Arbre à 3 niveaux ; chemins : ensemble de mots sur {S, E} tracés en rouge ;
    feuilles[mot] = texte écrit au bout du chemin."""
    q = 1 - p
    xs = [x0 + dx * i for i in range(4)]

    def y_de(mot):
        return y0 + sum((dys[i] if c == "S" else -dys[i]) for i, c in enumerate(mot))

    vifs = {c[:i] for c in chemins for i in range(1, 4)}
    for niveau in range(3):
        for parent in ({""} if niveau == 0 else {a + b for a in ("S", "E") for b in ("S", "E")} if niveau == 2 else {"S", "E"}):
            if len(parent) != niveau:
                continue
            ya = y_de(parent)
            for c in ("S", "E"):
                mot = parent + c
                yb = y_de(mot)
                vif = mot in vifs
                coul = "otRed" if vif else "otNavy"
                xa = xs[niveau] + (0.0 if niveau == 0 else 0.3)
                xb = xs[niveau + 1] - 0.3
                t.append(rf"\draw[{coul}, line width={1.6 if vif else 0.9}pt] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")
                u = 0.38 if niveau == 2 else 0.5
                xm, ym = xa + (xb - xa) * u, ya + (yb - ya) * u
                if c == "S":
                    etiq(t, xm - 0.04, ym + 0.08, f"${dec(p)}$", ancre="south east", coul=coul, police=PETIT)
                else:
                    etiq(t, xm - 0.04, ym - 0.08, f"${dec(q)}$", ancre="north east", coul=coul, police=PETIT)
                etiq(t, xs[niveau + 1], yb, f"${S if c == 'S' else NS}$", coul=coul, police=MATH)
                if niveau == 2 and mot in feuilles:
                    etiq(t, xs[3] + 0.4, yb, feuilles[mot], ancre="west", coul=coul, police=MATHP)
    t.append(rf"\fill[otInk] ({f2(x0)},{f2(y0)}) circle (1.8pt);")
    for i in range(3):
        etiq(t, xs[i + 1], y0 + sum(dys) + 0.45, f"lancer {i + 1}", ancre="south", coul="otMuted", police=PETIT)


def mot_tex(mot):
    return r"\,".join(S if c == "S" else NS for c in mot)


# ---------------------------------------------------------------------------
# Exercice 1 : trois lancers francs
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = debut()
    n, p = EX1
    for i in range(n):
        x = 0.2 + 2.35 * i
        t.append(rf"\draw[otNavy, line width=0.9pt, rounded corners=5pt, fill=otSky] ({f2(x)},0) rectangle ({f2(x + 2.0)},2.1);")
        etiq(t, x + 1.1, 1.75, f"lancer {i + 1}", coul="otNavy", police=GRAS)
        # panier : cercle et filet stylisés
        t.append(rf"\draw[otOrange!90!black, line width=1.2pt] ({f2(x + 1.0)},1.22) ellipse (0.42 and 0.11);")
        t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(x + 0.62)},1.18) -- ({f2(x + 0.78)},0.86) -- ({f2(x + 1.22)},0.86) -- ({f2(x + 1.38)},1.18);")
        etiq(t, x + 1.0, 0.42, rf"réussi : ${dec(p)}$", coul="otGreenDark", police=PETIT)
        if i < n - 1:
            t.append(rf"\draw[otMuted, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(x + 2.04)},1.05) -- ({f2(x + 2.31)},1.05);")
    legende(t, 3.4, -0.25, [("otInk", "les trois lancers sont indépendants ;"), ("otInk", r"$X$ = nombre de paniers réussis")])
    return fin(t)


def ex1_corrige(qn):
    t = debut()
    n, p = EX1
    q = 1 - p
    if qn == 1:
        arbre3(t, 0, 0, p, {"SSE"}, {"SSE": rf"${dec(p * p * q)}$"})
        legende(t, 3.4, -4.45, [("otRed", rf"$P(S\,S\,\overline{{S}}) = {dec(p)} \times {dec(p)} \times {dec(q)} = {dec(p * p * q)}$")])
    elif qn == 2:
        chemins = {"SSE", "SES", "ESS"}
        arbre3(t, 0, 0, p, chemins, {m: rf"${dec(p * p * q)}$" for m in chemins})
        legende(t, 3.4, -4.45, [("otRed", rf"3 chemins à 2 réussites : $3 \times {dec(p * p * q)} = {dec(3 * p * p * q)}$")])
    else:
        L = loi(n, p)
        if qn == 3:
            cols = ["otNavy"] * 4
            ecr = {k: rf"${dec(L[k])}$" for k in range(4)}
            diagramme(t, 0.6, 0, L, range(4), 7.0, 1.25, 0.7, cols, [F(1, 10), F(2, 10), F(3, 10), F(4, 10)], valeurs_ecrites=ecr)
            legende(t, 3.2, -0.65, [("otInk", rf"loi de $X$ : la somme des probabilités vaut $1$")])
        else:
            cols = ["otNavy", "otNavy", "otGreen", "otGreen"]
            ecr = {k: rf"${dec(L[k])}$" for k in range(4)}
            centres, _ = diagramme(t, 0.6, 0, L, range(4), 7.0, 1.25, 0.7, cols, [F(1, 10), F(2, 10), F(3, 10), F(4, 10)], valeurs_ecrites=ecr)
            e = float(n * p)
            xe = centres[2] + (centres[3] - centres[2]) * (e - 2)
            t.append(rf"\fill[otRed] ({f2(xe)},-0.5) -- ({f2(xe - 0.16)},-0.78) -- ({f2(xe + 0.16)},-0.78) -- cycle;")
            etiq(t, xe + 0.22, -0.64, rf"$E(X) = {dec(n * p)}$", ancre="west", coul="otRed", police=MATHP)
            legende(t, 3.2, -1.0, [("otGreenDark", rf"en vert : $P(X \geqslant 2) = {dec(L[2] + L[3])}$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : QCM répondu au hasard, B(8 ; 1/4)
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    n, _ = EX2
    for j, lettre in enumerate("ABCD"):
        etiq(t, 1.0 + 0.5 * j + 0.16, 3.95, lettre, ancre="south", coul="otNavy", police=GRAS)
    for i in range(n):
        y = 3.6 - 0.48 * i
        etiq(t, 0.55, y, f"Question {i + 1}", ancre="east", coul="otNavy", police=PETIT)
        for j in range(4):
            x = 1.0 + 0.5 * j
            t.append(rf"\draw[otMuted, line width=0.7pt, rounded corners=1.5pt] ({f2(x)},{f2(y - 0.16)}) rectangle ({f2(x + 0.32)},{f2(y + 0.16)});")
    t.append(r"\draw[otNavy, line width=1.2pt] (3.1,0.6) -- (3.1,3.95);")
    etiq(t, 3.35, 3.95, "Pour chaque question :", ancre="north west", coul="otNavy", police=GRAS)
    etiq(t, 3.35, 3.25, "4 réponses proposées,", ancre="north west", coul="otInk", police=TXT)
    etiq(t, 3.35, 2.75, "une seule est juste ;", ancre="north west", coul="otInk", police=TXT)
    etiq(t, 3.35, 2.25, "l’élève coche au hasard,", ancre="north west", coul="otInk", police=TXT)
    etiq(t, 3.35, 1.75, "indépendamment", ancre="north west", coul="otInk", police=TXT)
    etiq(t, 3.35, 1.3, "d’une question à l’autre.", ancre="north west", coul="otInk", police=TXT)
    return fin(t)


def schema_bernoulli(t, n, p):
    for i in range(n):
        x = 0.45 + 0.95 * i
        t.append(rf"\draw[otNavy, line width=0.9pt, fill=otSky] ({f2(x)},1.6) circle (0.3);")
        etiq(t, x, 1.6, f"${i + 1}$", coul="otNavy", police=MATHP)
        t.append(rf"\draw[otGreenDark, line width=0.8pt] ({f2(x)},1.3) -- ({f2(x - 0.2)},0.95);")
        t.append(rf"\draw[otOrange!90!black, line width=0.8pt] ({f2(x)},1.3) -- ({f2(x + 0.2)},0.95);")
        etiq(t, x - 0.22, 0.92, "$S$", ancre="north", coul="otGreenDark", police=PETIT)
        etiq(t, x + 0.22, 0.92, r"$\overline{S}$", ancre="north", coul="otOrange!85!black", police=PETIT)
    xf = 0.45 + 0.95 * (n - 1)
    t.append(rf"\draw[otRed, line width=1pt, decorate, decoration={{brace, amplitude=6pt, mirror}}] (0.2,0.2) -- ({f2(xf + 0.25)},0.2);")


def ex2_corrige(qn):
    t = debut()
    n, p = EX2
    L = loi(n, p)
    ticks = [F(1, 10), F(2, 10), F(3, 10)]
    if qn == 1:
        schema_bernoulli(t, n, p)
        etiq(t, 3.8, -0.15, rf"$X$ compte les succès : $X$ suit la loi $\mathcal{{B}}({n}\,;{dec(p)})$", ancre="north", coul="otRed", police=LEG)
        legende(t, 3.8, -0.85, [("otGreenDark", rf"$S$ : bonne réponse, $p = {dec(p)}$ \quad " + rf"\textcolor{{otOrange!85!black}}{{$\overline{{S}}$ : mauvaise réponse, ${dec(1 - p)}$}}")], police=PETIT)
    elif qn == 2:
        cols = ["otRed" if k == 2 else "otNavy" for k in range(n + 1)]
        diagramme(t, 0.6, 0, L, range(n + 1), 9.0, 0.78, 0.5, cols, ticks, valeurs_ecrites={2: rf"${dec(L[2], 3)}$"})
        legende(t, 4.0, -0.65, [("otRed", r"$P(X = 2) = \binom{8}{2} \times 0{,}25^2 \times 0{,}75^6 \approx 0{,}311$")])
    elif qn == 3:
        cols = ["otOrange" if k == 0 else "otGreen" for k in range(n + 1)]
        centres, _ = diagramme(t, 0.6, 0, L, range(n + 1), 9.0, 0.78, 0.5, cols, ticks, valeurs_ecrites={0: rf"${dec(L[0], 3)}$"},
                               ymax=F(4, 10))
        xa, xb = centres[1] - 0.3, centres[n] + 0.3
        t.append(rf"\draw[otGreenDark, line width=1pt, decorate, decoration={{brace, amplitude=5pt}}] ({f2(xa)},3.05) -- ({f2(xb)},3.05);")
        etiq(t, (xa + xb) / 2, 3.3, r"$X \geqslant 1$", ancre="south", coul="otGreenDark", police=MATHP)
        legende(t, 4.0, -0.65, [("otOrange!85!black", rf"$P(X = 0) = 0{{,}}75^8 \approx {dec(L[0], 3)}$"),
                                ("otGreenDark", rf"$P(X \geqslant 1) = 1 - P(X = 0) \approx {dec(1 - L[0], 3)}$")])
    else:
        cols = ["otNavy"] * (n + 1)
        centres, _ = diagramme(t, 0.6, 0, L, range(n + 1), 9.0, 0.78, 0.5, cols, ticks, ymax=F(4, 10))
        e = float(n * p)
        sigma = (n * p * (1 - p)) ** 0.5
        pas = centres[1] - centres[0]
        xe = centres[0] + pas * e
        t.append(rf"\fill[otRed] ({f2(xe)},-0.5) -- ({f2(xe - 0.16)},-0.78) -- ({f2(xe + 0.16)},-0.78) -- cycle;")
        y_s = 3.1
        xa, xb = centres[0] + pas * (e - float(sigma)), centres[0] + pas * (e + float(sigma))
        t.append(rf"\draw[otGreenDark, line width=1.1pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(xa)},{f2(y_s)}) -- ({f2(xb)},{f2(y_s)});")
        t.append(rf"\draw[otGreenDark, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(xa)},0) -- ({f2(xa)},{f2(y_s)}) ({f2(xb)},0) -- ({f2(xb)},{f2(y_s)});")
        etiq(t, (xa + xb) / 2, y_s + 0.08, r"$E(X) \pm \sigma$", ancre="south", coul="otGreenDark", police=MATHP)
        legende(t, 4.0, -0.95, [("otRed", r"$E(X) = 8 \times 0{,}25 = 2$ \quad $\sigma(X) = \sqrt{1{,}5} \approx 1{,}22$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : composants défectueux, B(40 ; 0,03)
# ---------------------------------------------------------------------------
def puce(t, x, y, coul="otNavy", w=0.42, h=0.3):
    t.append(rf"\filldraw[fill={coul}!18, draw={coul}, line width=0.7pt, rounded corners=1pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    for i in range(3):
        xx = x + 0.08 + i * 0.13
        t.append(rf"\draw[{coul}, line width=0.6pt] ({f2(xx)},{f2(y + h)}) -- ({f2(xx)},{f2(y + h + 0.07)}) ({f2(xx)},{f2(y)}) -- ({f2(xx)},{f2(y - 0.07)});")


def ex3_enonce():
    t = debut()
    n, p = EX3
    for i in range(n):
        puce(t, 0.2 + 0.52 * (i % 8), 2.9 - 0.62 * (i // 8))
    etiq(t, 4.6, 3.1, "un lot de 40 composants", ancre="west", coul="otNavy", police=GRAS)
    etiq(t, 4.6, 2.5, "chacun est défectueux", ancre="west", coul="otInk", police=TXT)
    etiq(t, 4.6, 2.0, rf"avec la probabilité ${dec(p)}$,", ancre="west", coul="otInk", police=TXT)
    etiq(t, 4.6, 1.5, "indépendamment", ancre="west", coul="otInk", police=TXT)
    etiq(t, 4.6, 1.0, "des autres", ancre="west", coul="otInk", police=TXT)
    return fin(t)


def ex3_corrige(qn):
    t = debut()
    n, p = EX3
    L = loi(n, p)
    K = 9                                   # k de 0 à 8 (au-delà, probabilités < 0,000 02)
    ticks = [F(1, 10), F(2, 10), F(3, 10)]
    if qn == 1:
        cols = ["otRed" if k <= 1 else "otNavy" for k in range(K)]
        diagramme(t, 0.6, 0, L[:K], range(K), 8.0, 0.72, 0.46, cols, ticks,
                  valeurs_ecrites={0: rf"${dec(L[0], 3)}$", 1: rf"${dec(L[1], 3)}$"})
        legende(t, 3.8, -0.65, [("otRed", r"$P(X = 0) = 0{,}97^{40}$ et $P(X = 1) = 40 \times 0{,}03 \times 0{,}97^{39}$")], police=PETIT)
    elif qn == 2:
        cols = ["otGreen" if k <= 1 else "otOrange" for k in range(K)]
        diagramme(t, 0.6, 0, L[:K], range(K), 8.0, 0.72, 0.46, cols, ticks)
        legende(t, 3.8, -0.65, [("otGreenDark", rf"$P(X \leqslant 1) \approx {dec(L[0] + L[1], 3)}$ (en vert)"),
                                ("otOrange!85!black", rf"$P(X \geqslant 2) = 1 - P(X \leqslant 1) \approx {dec(1 - L[0] - L[1], 3)}$ (en orange)")])
    elif qn == 3:
        cumul = [sum(L[:k + 1]) for k in range(7)]
        k0 = next(k for k, c in enumerate(cumul) if c >= EX3_SEUIL)
        cols = ["otGreen" if k == k0 else ("otNavy" if c < EX3_SEUIL else "otMuted") for k, c in enumerate(cumul)]
        diagramme(t, 0.6, 0, cumul, range(7), 3.6, 0.95, 0.56, cols, [F(1, 2), F(1)], titre_y=r"$P(X \leqslant k)$", ymax=1)
        y95 = float(EX3_SEUIL) * 3.6
        t.append(rf"\draw[otRed, line width=1pt, dash pattern=on 4pt off 2.5pt] (0.6,{f2(y95)}) -- (7.6,{f2(y95)});")
        etiq(t, 7.65, y95, r"$0{,}95$", ancre="west", coul="otRed", police=PETIT)
        legende(t, 3.8, -0.65, [("otNavy", rf"$P(X \leqslant {k0 - 1}) \approx {dec(cumul[k0 - 1], 3)} < 0{{,}}95$"),
                                ("otGreenDark", rf"$P(X \leqslant {k0}) \approx {dec(cumul[k0], 3)} \geqslant 0{{,}}95$ : le plus petit $k$ est ${k0}$")])
    else:
        # en haut : toute la loi ; en bas : zoom sur k de 4 à 8
        cols = ["otRed" if k >= EX3_OBS else "otNavy" for k in range(K)]
        diagramme(t, 0.6, 3.9, L[:K], range(K), 6.0, 0.66, 0.42, cols, ticks[:-1] + [F(3, 10)])
        etiq(t, 4.5, 5.6, "toute la loi", ancre="west", coul="otMuted", police=PETIT)
        zoom = L[4:K]
        cols_z = ["otRed" if k >= EX3_OBS else "otNavy" for k in range(4, K)]
        diagramme(t, 0.6, 0, zoom, range(4, K), 80.0, 1.0, 0.56, cols_z, [F(1, 100), F(2, 100)], ymax=F(25, 1000))
        etiq(t, 4.5, 1.6, r"zoom : $k \geqslant 4$", ancre="west", coul="otMuted", police=PETIT)
        legende(t, 3.8, -0.65, [("otRed", rf"$P(X \geqslant 5) = 1 - P(X \leqslant 4) \approx {dec(1 - sum(L[:5]), 3)}$, moins de $1\,\%$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, arbre pondéré puis B(15 ; 0,4)
# ---------------------------------------------------------------------------
P_W = EX4_A * EX4_WA + (1 - EX4_A) * EX4_WNA


def ex4_enonce():
    t = debut()
    largeur = 8.4
    wa = largeur * float(EX4_A)
    t.append(rf"\filldraw[fill=otGreen!25, draw=otInk, line width=0.7pt] (0,1.2) rectangle ({f2(wa)},2.2);")
    t.append(rf"\filldraw[fill=otNavy!10, draw=otInk, line width=0.7pt] ({f2(wa)},1.2) rectangle ({f2(largeur)},2.2);")
    etiq(t, wa / 2, 1.9, "de l’année", coul="otGreenDark", police=PETIT)
    etiq(t, wa / 2, 1.48, r"$25\,\%$", coul="otGreenDark", police=PETIT)
    etiq(t, wa + (largeur - wa) / 2, 1.7, r"plus de six ans : $75\,\%$", coul="otNavy", police=PETIT)
    etiq(t, 0, 2.35, "les graines de la boîte", ancre="south west", coul="otMuted", police=PETIT)
    etiq(t, 0, 0.85, "probabilité de germer :", ancre="north west", coul="otInk", police=GRAS)
    etiq(t, 0, 0.3, r"$0{,}76$ pour une graine de l’année,", ancre="north west", coul="otInk", police=TXT)
    etiq(t, 0, -0.25, r"$0{,}28$ pour une graine de plus de six ans", ancre="north west", coul="otInk", police=TXT)
    return fin(t)


def arbre2(t, chemins, feuilles):
    """Arbre à deux épreuves : R / non R (âge de la graine), puis G / non G (germination)."""
    x0, y0, dx, dy1, dy2 = 0.0, 0.0, 2.3, 1.9, 0.9
    p1 = [("R", EX4_A), (r"\overline{R}", 1 - EX4_A)]
    p2 = {"R": [("G", EX4_WA), (r"\overline{G}", 1 - EX4_WA)], r"\overline{R}": [("G", EX4_WNA), (r"\overline{G}", 1 - EX4_WNA)]}
    for k, (i1, q1) in enumerate(p1):
        y1 = y0 + (dy1 if k == 0 else -dy1)
        vif1 = any(c[0] == i1 for c in chemins)
        c1 = "otRed" if vif1 else "otNavy"
        t.append(rf"\draw[{c1}, line width={1.6 if vif1 else 0.9}pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0 + dx - 0.3)},{f2(y1)});")
        xm, ym = x0 + (dx - 0.3) / 2, (y0 + y1) / 2
        etiq(t, xm - 0.08, ym + (0.12 if k == 0 else -0.12), f"${dec(q1)}$", ancre="south east" if k == 0 else "north east", coul=c1, police=MATHP)
        etiq(t, x0 + dx, y1, f"${i1}$", coul=c1, police=MATH)
        for j, (i2, q2) in enumerate(p2[i1]):
            y2 = y1 + (dy2 if j == 0 else -dy2)
            vif2 = (i1, i2) in chemins
            c2 = "otRed" if vif2 else "otNavy"
            t.append(rf"\draw[{c2}, line width={1.6 if vif2 else 0.9}pt] ({f2(x0 + dx + 0.3)},{f2(y1)}) -- ({f2(x0 + 2 * dx - 0.3)},{f2(y2)});")
            xm2, ym2 = x0 + 1.5 * dx, (y1 + y2) / 2
            etiq(t, xm2 - 0.05, ym2 + (0.1 if j == 0 else -0.1), f"${dec(q2)}$", ancre="south east" if j == 0 else "north east", coul=c2, police=MATHP)
            etiq(t, x0 + 2 * dx, y2, f"${i2}$", coul=c2, police=MATH)
            if (i1, i2) in feuilles:
                etiq(t, x0 + 2 * dx + 0.4, y2, feuilles[(i1, i2)], ancre="west", coul=c2, police=MATHP)
    t.append(rf"\fill[otInk] ({f2(x0)},{f2(y0)}) circle (1.8pt);")


def ex4_corrige(qn):
    t = debut()
    if qn == 1:
        aw = EX4_A * EX4_WA
        naw = (1 - EX4_A) * EX4_WNA
        arbre2(t, {("R", "G"), (r"\overline{R}", "G")},
               {("R", "G"): rf"$P(R \cap G) = {dec(aw)}$", (r"\overline{R}", "G"): rf"$P(\overline{{R}} \cap G) = {dec(naw)}$"})
        legende(t, 3.6, -3.15, [("otRed", rf"$P(G) = {dec(aw)} + {dec(naw)} = {dec(P_W)}$")])
    elif qn == 2:
        # la bande des graines qui germent, partagée entre graines de l'année et graines anciennes
        aw = EX4_A * EX4_WA
        larg = 7.2
        xa = larg * float(aw / P_W)
        t.append(rf"\filldraw[fill=otGreen!30, draw=otInk, line width=0.7pt] (0,0.6) rectangle ({f2(xa)},1.6);")
        t.append(rf"\filldraw[fill=otNavy!12, draw=otInk, line width=0.7pt] ({f2(xa)},0.6) rectangle ({f2(larg)},1.6);")
        etiq(t, xa / 2, 1.1, rf"$R \cap G$ : ${dec(aw)}$", coul="otGreenDark", police=MATHP)
        etiq(t, xa + (larg - xa) / 2, 1.1, rf"$\overline{{R}} \cap G$ : ${dec(P_W - aw)}$", coul="otNavy", police=MATHP)
        t.append(rf"\draw[otRed, line width=1pt, decorate, decoration={{brace, amplitude=6pt}}] (0,1.75) -- ({f2(larg)},1.75);")
        etiq(t, larg / 2, 2.0, rf"$G$ : ${dec(P_W)}$", ancre="south", coul="otRed", police=MATHP)
        legende(t, larg / 2, 0.35, [("otGreenDark", rf"$P_G(R) = \dfrac{{{dec(aw)}}}{{{dec(P_W)}}} = {dec(aw / P_W)}$")])
    elif qn == 3:
        n, p = EX4_N, P_W
        L = loi(n, p)
        cols = ["otRed" if k == 6 else "otNavy" for k in range(n + 1)]
        centres, _ = diagramme(t, 0.6, 0, L, range(n + 1), 12.0, 0.45, 0.3, cols, [F(1, 10), F(2, 10)],
                               valeurs_ecrites={6: rf"${dec(L[6], 3)}$"})
        xe = centres[6]
        t.append(rf"\fill[otRed] ({f2(xe)},-0.5) -- ({f2(xe - 0.14)},-0.76) -- ({f2(xe + 0.14)},-0.76) -- cycle;")
        etiq(t, xe + 0.2, -0.63, r"$E(X) = 6$", ancre="west", coul="otRed", police=MATHP)
        legende(t, 3.9, -1.0, [("otRed", r"$X$ suit la loi $\mathcal{B}(15\,;0{,}4)$ : $P(X = 6) \approx 0{,}207$")])
    else:
        seuil, n0 = EX4_SEUIL
        ns = list(range(10, 17))
        vals = [(1 - P_W) ** m for m in ns]
        cols = ["otGreen" if v <= seuil else "otNavy" for v in vals]
        diagramme(t, 0.6, 0, vals, ns, 500.0, 0.95, 0.56, cols, [F(1, 1000), F(3, 1000), F(5, 1000)], titre_y=r"$0{,}6^n$")
        ys = float(seuil) * 500
        t.append(rf"\draw[otRed, line width=1pt, dash pattern=on 4pt off 2.5pt] (0.6,{f2(ys)}) -- (7.6,{f2(ys)});")
        etiq(t, 7.65, ys, r"$0{,}001$", ancre="west", coul="otRed", police=PETIT)
        legende(t, 3.8, -0.65, [("otNavy", rf"$0{{,}}6^{{13}} \approx {dec(vals[n0 - 1 - 10], 4)}$ et "
                                           rf"\textcolor{{otGreenDark}}{{$0{{,}}6^{{14}} \approx {dec(vals[n0 - 10], 4)}$}}"),
                                ("otGreenDark", r"$0{,}6^n \leqslant 0{,}001$ à partir de $n = 14$")])
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Loi binomiale};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Arbre et schéma de Bernoulli", "Calculs et espérance", "Probabilités cumulées", "Sujet type bac"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    L = loi(8, F(1, 4))
    for k, v in enumerate(L[:7]):
        x = 6.15 + 0.33 * k
        t.append(rf"\fill[{'otGreen' if k == 2 else 'otNavy!60'}] ({x:.3f},0.7) rectangle ({x + 0.22:.3f},{0.7 + float(v) * 7:.3f});")
    t.append(r"\draw[otMuted, line width=0.8pt] (6.05,0.7) -- (8.55,0.7);")
    return fin(t)


FIGURES = {
    "trois-lancers-francs-reussis-avec-la-probabilite-0-7": ex1_enonce(),
    "arbre-des-trois-lancers-chemin-reussi-reussi-rate": ex1_corrige(1),
    "trois-chemins-avec-exactement-deux-paniers": ex1_corrige(2),
    "loi-du-nombre-de-paniers-sur-trois-lancers": ex1_corrige(3),
    "esperance-2-1-et-probabilite-d-au-moins-deux-paniers": ex1_corrige(4),
    "qcm-de-8-questions-a-4-reponses-au-hasard": ex2_enonce(),
    "schema-de-bernoulli-8-questions-independantes": ex2_corrige(1),
    "loi-binomiale-b-8-0-25-probabilite-de-2-bonnes-reponses": ex2_corrige(2),
    "au-moins-une-bonne-reponse-par-l-evenement-contraire": ex2_corrige(3),
    "esperance-2-et-ecart-type-du-nombre-de-bonnes-reponses": ex2_corrige(4),
    "lot-de-40-composants-3-pour-cent-de-defectueux": ex3_enonce(),
    "probabilites-de-0-et-de-1-composant-defectueux": ex3_corrige(1),
    "au-plus-un-ou-au-moins-deux-composants-defectueux": ex3_corrige(2),
    "probabilites-cumulees-seuil-0-95-atteint-pour-k-egal-3": ex3_corrige(3),
    "au-moins-5-defectueux-probabilite-inferieure-a-1-pour-cent": ex3_corrige(4),
    "graines-de-tomates-de-l-annee-et-de-plus-de-six-ans": ex4_enonce(),
    "arbre-pondere-age-de-la-graine-et-germination": ex4_corrige(1),
    "probabilite-conditionnelle-de-r-sachant-g": ex4_corrige(2),
    "loi-binomiale-b-15-0-4-probabilite-de-6-et-esperance": ex4_corrige(3),
    "seuil-0-6-puissance-n-inferieur-a-0-001-a-partir-de-14": ex4_corrige(4),
    "carte-exercices-loi-binomiale-terminale": carte(),
}
