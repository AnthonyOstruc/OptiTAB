# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les suites (1re) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/suites-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées à partir des données ci-dessous (gobelets, balle,
course, inscrits, salaires) : ../verifier.py relit ces
données et les compare à la page.
"""
from fractions import Fraction as F
from math import sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
ORANGE = "otOrange!90!black"
ORANGE_T = "otOrange!75!black"
FLECHE = "-{Stealth[length=2.2mm]}"


def m(v, dec=None):
    """Nombre en écriture mathématique : -2 ; 2{,}5 ; 1\\,800."""
    v = F(v)
    if dec is not None:
        s = f"{abs(float(v)):.{dec}f}"
    elif v.denominator == 1:
        s = str(abs(v.numerator))
    else:
        s = f"{abs(float(v)):g}"
    ent, _, fr = s.partition(".")
    if len(ent) > 3:
        ent = f"{int(ent):,}".replace(",", r"\,")
    s = ent + ("{,}" + fr if fr else "")
    return ("-" if v < 0 else "") + s


def pts(liste):
    return " ".join(f"({float(x):.4f},{float(y):.4f})" for x, y in liste)


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
GOBELET, AJOUT = F(12), F(3, 2)          # exercice 1 : h1 = 12 cm, + 1,5 cm par gobelet
PLACARD = 46


def h_gob(n):
    return GOBELET + (n - 1) * AJOUT


V4, V9 = 11, 31                          # exercice 1, question 5
R_V = F(V9 - V4, 9 - 4)


def v_arith(n):
    return V4 + (n - 4) * R_V


BALLE_H0, BALLE_Q = F(2), F(4, 5)        # exercice 2
SEUIL_BALLE = F(1, 10)


def h_balle(n):
    return BALLE_H0 * BALLE_Q ** n


W2, W5 = 12, 96                          # exercice 2, question 5
Q_W = 2                                   # q³ = 8


def w_geo(n):
    return F(W2) * F(Q_W) ** (n - 2)


D1, R_D, SEMAINES = 3, F(1, 2), 12        # exercice 3 : course de Lina


def d_course(n):
    return D1 + (n - 1) * R_D


INSCRITS0, Q_INS, SEM_INS = 64, F(3, 2), 7


def inscrits(k):                          # nouveaux inscrits de la semaine k (k ⩾ 1)
    return INSCRITS0 * Q_INS ** (k - 1)


A0, RA = 1800, 50                          # exercice 4 : contrats
B0S, QS = 1750, F(103, 100)
ANNEE0 = 2026


def a_sal(n):
    return A0 + RA * n


def b_sal(n):
    return B0S * QS ** n


# ---------------------------------------------------------------------------
# Exercice 1 : piles de gobelets
# ---------------------------------------------------------------------------
ECH_G = 0.16                              # cm de dessin par cm réel
G_BAS, G_HAUT = 0.42, 0.62                # demi-largeurs du gobelet (bas, haut)


def pile(cx, k):
    """Pile de k gobelets emboîtés, centrée en cx, posée sur y = 0.
    Les gobelets du haut sont tracés d'abord : chaque gobelet du dessous les cache."""
    H = float(GOBELET) * ECH_G
    off = float(AJOUT) * ECH_G
    t = []
    for i in reversed(range(k)):
        y0 = i * off
        t.append(rf"\draw[otNavy, line width=0.8pt, fill=otSky, line join=round] ({cx - G_BAS:.3f},{y0:.3f}) -- ({cx + G_BAS:.3f},{y0:.3f}) -- ({cx + G_HAUT:.3f},{y0 + H:.3f}) -- ({cx - G_HAUT:.3f},{y0 + H:.3f}) -- cycle;")
        t.append(rf"\draw[otNavy, line width=0.5pt] ({cx - G_HAUT + 0.018:.3f},{y0 + H - 0.09:.3f}) -- ({cx + G_HAUT - 0.018:.3f},{y0 + H - 0.09:.3f});")
    return t


def gobelets_enonce():
    H = float(GOBELET) * ECH_G
    off = float(AJOUT) * ECH_G
    xs = [0.9, 3.0, 5.1]
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otMuted, line width=0.9pt] (-0.35,0) -- (7.4,0);")
    for k, cx in enumerate(xs, start=1):
        t += pile(cx, k)
        haut = H + (k - 1) * off
        nom = "gobelet" if k == 1 else "gobelets"
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({cx:.3f},-0.12) {{{k} {nom}}};")
        if k == 1:
            t.append(rf"\draw[cote] ({cx - 0.8:.3f},0) -- ({cx - 0.8:.3f},{haut:.3f});")
            t.append(rf"\node[anchor=east, text=otInk, font={PETIT}] at ({cx - 0.86:.3f},{haut / 2:.3f}) {{$12$ cm}};")
        else:
            t.append(rf"\node[anchor=south, text=otNavy, font={TXT}] at ({cx:.3f},{haut + 0.08:.3f}) {{$h_{k} = \,?$}};")
    # le dépassement de 1,5 cm sur la pile de 3
    cx = xs[-1]
    y1, y2 = H + off, H + 2 * off
    t.append(rf"\draw[otGreenDark, line width=0.6pt] ({cx + G_HAUT + 0.05:.3f},{y1:.3f}) -- ({cx + G_HAUT + 0.5:.3f},{y1:.3f});")
    t.append(rf"\draw[otGreenDark, line width=0.6pt] ({cx + G_HAUT + 0.05:.3f},{y2:.3f}) -- ({cx + G_HAUT + 0.5:.3f},{y2:.3f});")
    t.append(rf"\draw[otGreenDark, line width=0.6pt, {{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({cx + G_HAUT + 0.38:.3f},{y1 - 0.42:.3f}) -- ({cx + G_HAUT + 0.38:.3f},{y1:.3f});")
    t.append(rf"\draw[otGreenDark, line width=0.6pt, {{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({cx + G_HAUT + 0.38:.3f},{y2 + 0.42:.3f}) -- ({cx + G_HAUT + 0.38:.3f},{y2:.3f});")
    t.append(rf"\node[anchor=west, text=otGreenDark, font={PETIT}, align=left] at ({cx + G_HAUT + 0.55:.3f},{(y1 + y2) / 2:.3f}) {{$1{{,}}5$ cm\\de plus}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def gobelets_corrige():
    H = float(GOBELET) * ECH_G
    off = float(AJOUT) * ECH_G
    pas = 1.85
    xs = [0.8 + i * pas for i in range(4)]
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[otMuted, line width=0.9pt] (0,0) -- ({xs[-1] + 0.95:.3f},0);")
    for k, cx in enumerate(xs, start=1):
        t += pile(cx, k)
        haut = H + (k - 1) * off
        t.append(rf"\node[anchor=north, text=otInk, font={TXT}] at ({cx:.3f},-0.1) {{$h_{k}$}};")
        t.append(rf"\node[anchor=south, text=otNavy, font={GRAS}] at ({cx:.3f},{haut + 0.1:.3f}) {{${m(h_gob(k))}$ cm}};")
        if k > 1:
            prev = H + (k - 2) * off
            xa = xs[k - 2] + G_HAUT + 0.04
            t.append(rf"\draw[guide] ({xa:.3f},{prev:.3f}) -- ({cx - G_HAUT - 0.04:.3f},{prev:.3f});")
            xf = cx - G_HAUT - 0.3
            t.append(rf"\draw[otGreenDark, line width=0.9pt, {FLECHE}] ({xf:.3f},{prev:.3f}) -- ({xf:.3f},{haut:.3f});")
            t.append(rf"\node[anchor=east, text=otGreenDark, font={PETIT}] at ({xf - 0.04:.3f},{(prev + haut) / 2 + 0.55:.3f}) {{$+1{{,}}5$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def placard():
    nuage = pts((n, h_gob(n)) for n in range(1, 27) if n not in (23, 24))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, grid=none, width=7cm, height=4.6cm, xmin=0, xmax=27.5, ymin=0, ymax=56,
  xtick={5,10,15,20,25}, ytick={10,20,30,40,50}, xlabel={$n$}, ylabel={hauteur (cm)},
  every axis y label/.style={at={(current axis.above origin)},anchor=south west,font=\otRegular\fontsize{9}{11}\selectfont,text=otMuted}]
  \draw[seuil] (axis cs:0,46) -- (axis cs:27,46);
  \node[anchor=south west, text=otOrange!75!black, font=\otRegular\fontsize{9}{11}\selectfont] at (axis cs:0.6,46.3) {placard : $46$ cm};
  \addplot[only marks, mark=*, mark size=1.7pt, otNavy] coordinates {""" + nuage + r"""};
  \fill[otGreenDark] (axis cs:23,45) circle (2.6pt);
  \fill[otRed!85!black] (axis cs:24,46.5) circle (2.6pt);
  \node[anchor=north west, text=otGreenDark, font=\otRegular\bfseries\fontsize{9}{11}\selectfont, inner sep=1pt] at (axis cs:23.4,44.2) {$h_{23} = 45$};
  \node[anchor=south east, text=otRed!85!black, font=\otRegular\bfseries\fontsize{9}{11}\selectfont, inner sep=1pt] at (axis cs:23.6,47.4) {$h_{24} = 46{,}5$};
  \node[anchor=north west, text=otNavy, font=\otRegular\fontsize{9}{11}\selectfont, align=left] at (axis cs:12,18) {points alignés :\\$h_n = 10{,}5 + 1{,}5n$};
\end{axis}
\end{tikzpicture}"""


def frise_v():
    k = 0.2                                # cm par unité
    vals = [v_arith(n) for n in range(10)]
    X = lambda v: (float(v) - float(vals[0])) * k + 0.3
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[otMuted, line width=0.8pt, {FLECHE}] (0,0) -- ({X(vals[-1]) + 0.45:.3f},0);")
    for n, v in enumerate(vals):
        cle = n in (0, 4, 9)
        coul = "otNavy" if n in (4, 9) else ("otGreenDark" if n == 0 else "otMuted")
        t.append(rf"\draw[{coul}, line width={'1pt' if cle else '0.6pt'}] ({X(v):.3f},-0.1) -- ({X(v):.3f},0.1);")
        if cle:
            t.append(rf"\node[anchor=north, text={coul}, font={GRAS}] at ({X(v):.3f},-0.14) {{${m(v)}$}};")
        t.append(rf"\node[anchor=south, text={coul}, font={PETIT}] at ({X(v):.3f},0.12) {{$v_{n}$}};")
    # 5 bonds de r de v4 à v9 (au-dessus), 4 bonds de r de v0 à v4 (en dessous)
    for n in range(4, 9):
        t.append(rf"\draw[otGreenDark, line width=0.8pt, {FLECHE}] ({X(vals[n]) + 0.04:.3f},0.5) to[bend left=50] ({X(vals[n + 1]) - 0.04:.3f},0.5);")
        t.append(rf"\node[text=otGreenDark, font={PETIT}] at ({(X(vals[n]) + X(vals[n + 1])) / 2:.3f},0.98) {{$+r$}};")
    for n in range(0, 4):
        t.append(rf"\draw[{ORANGE}, line width=0.8pt, {FLECHE}] ({X(vals[n + 1]) - 0.04:.3f},-0.62) to[bend left=50] ({X(vals[n]) + 0.04:.3f},-0.62);")
        t.append(rf"\node[text={ORANGE_T}, font={PETIT}] at ({(X(vals[n]) + X(vals[n + 1])) / 2:.3f},-1.1) {{$-4$}};")
    x9 = X(vals[-1])
    t.append(rf"\node[anchor=south east, text=otGreenDark, font={TXT}, align=right] at ({x9 + 0.2:.3f},1.3) {{5 bonds : $5r = 31 - 11 = 20$, donc $r = 4$}};")
    t.append(rf"\node[anchor=north west, text={ORANGE_T}, font={TXT}, align=left] at (0.1,-1.45) {{4 bonds en arrière : $v_0 = 11 - 4 \times 4 = -5$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : balle qui rebondit
# ---------------------------------------------------------------------------
ECH_B = 1.2                               # cm de dessin par mètre
LARG_B = 0.55


def balle_enonce():
    hs = [float(h_balle(k)) for k in range(5)]
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    H = hs[0] * ECH_B
    w = LARG_B * sqrt(H)
    t.append(rf"\draw[otNavy, line width=1.1pt, domain=0:{w:.4f}, samples=40] plot ({{\x}},{{{H:.4f}*(1-(\x/{w:.4f})^2)}});")
    t.append(rf"\fill[otOrange] (0,{H + 0.13:.4f}) circle (0.13);")
    t.append(rf"\draw[cote] (-0.42,0) -- (-0.42,{H:.4f});")
    t.append(rf"\node[anchor=east, text=otInk, font={TXT}] at (-0.5,{H / 2:.4f}) {{$h_0 = 2$ m}};")
    x = w
    for k in range(1, 5):
        H = hs[k] * ECH_B
        w = LARG_B * sqrt(H)
        xm = x + w
        t.append(rf"\draw[otNavy, line width=1.1pt, domain={x:.4f}:{x + 2 * w:.4f}, samples=50] plot ({{\x}},{{{H:.4f}*(1-((\x-{xm:.4f})/{w:.4f})^2)}});")
        if k <= 3:
            t.append(rf"\draw[cote] ({xm:.4f},0) -- ({xm:.4f},{H:.4f});")
            # étiquette basse, entre la cote et l'arc (là où l'arc est le plus écarté)
            t.append(rf"\node[anchor=west, text=otInk, font={PETIT}, inner sep=0.5pt] at ({xm + 0.05:.4f},{H * 0.18 + 0.02:.4f}) {{$h_{k}$}};")
        x += 2 * w
    t.append(rf"\draw[otMuted, line width=0.9pt] (-0.9,0) -- ({x + 0.3:.4f},0);")
    t.append(rf"\fill[pattern=north east lines, pattern color=otMuted!70] (-0.9,-0.16) rectangle ({x + 0.3:.4f},0);")
    t.append(rf"\node[anchor=north west, text=otGreenDark, font={PETIT}, align=left] at (1.05,{hs[0] * ECH_B + 0.32:.4f}) {{à chaque rebond, la balle remonte\\à $80\,\%$ de la hauteur précédente}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def balle_barres():
    k = 1.25                              # cm par mètre
    pas = 1.95
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[otMuted, line width=0.9pt] (-0.2,0) -- ({3 * pas + 0.75:.3f},0);")
    hs = [h_balle(n) for n in range(4)]
    for n, h in enumerate(hs):
        x = n * pas + 0.3
        y = float(h) * k
        t.append(rf"\draw[otNavy, line width=0.8pt, fill=otSky] ({x:.3f},0) rectangle ({x + 0.62:.3f},{y:.3f});")
        t.append(rf"\node[anchor=south, text=otNavy, font={GRAS}] at ({x + 0.31:.3f},{y + 0.06:.3f}) {{${m(h)}$ m}};")
        t.append(rf"\node[anchor=north, text=otInk, font={TXT}] at ({x + 0.31:.3f},-0.08) {{$h_{n}$}};")
        if n < 3:
            y2 = float(hs[n + 1]) * k
            t.append(rf"\draw[otGreenDark, line width=0.9pt, {FLECHE}] ({x + 0.62:.3f},{y - 0.25:.3f}) to[bend left=28] ({x + pas + 0.02:.3f},{y2 - 0.25:.3f});")
            t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}] at ({x + 0.62 + (pas - 0.62) / 2:.3f},{(y + y2) / 2 - 0.3:.3f}) {{$\times 0{{,}}8$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def balle_seuil():
    hors = pts((n, h_balle(n)) for n in range(8, 17) if n not in (13, 14))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, grid=none, axis lines=left, width=6.6cm, height=4.4cm, xmin=7.4, xmax=16.6, ymin=0, ymax=0.4,
  xtick={8,...,16}, ytick={0.1,0.2,0.3}, xlabel={$n$}, ylabel={hauteur (m)},
  yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted},
  every axis y label/.style={at={(current axis.north west)},anchor=south west,font=\otRegular\fontsize{9}{11}\selectfont,text=otMuted}]
  \draw[seuil] (axis cs:7.4,0.1) -- (axis cs:16.6,0.1);
  \node[anchor=south west, text=otOrange!75!black, font=\otRegular\fontsize{9}{11}\selectfont, inner sep=1pt] at (axis cs:7.55,0.106) {$10$ cm $= 0{,}1$ m};
  \addplot[only marks, mark=*, mark size=1.9pt, otNavy] coordinates {""" + hors + r"""};
  \fill[otNavy] (axis cs:13,""" + f"{float(h_balle(13)):.4f}" + r""") circle (2.6pt);
  \fill[otGreenDark] (axis cs:14,""" + f"{float(h_balle(14)):.4f}" + r""") circle (2.6pt);
  \node[anchor=south west, text=otNavy, font=\otRegular\bfseries\fontsize{9}{11}\selectfont, fill=white, inner sep=1pt] at (axis cs:13.15,0.135) {$h_{13} \approx 0{,}110$};
  \node[anchor=north east, text=otGreenDark, font=\otRegular\bfseries\fontsize{9}{11}\selectfont, fill=white, inner sep=1pt] at (axis cs:13.75,0.075) {$h_{14} \approx 0{,}088$};
  \node[anchor=north east, text=otMuted, font=\otRegular\fontsize{9}{11}\selectfont] at (axis cs:16.5,0.39) {du 8e au 16e rebond};
\end{axis}
\end{tikzpicture}"""


def raison_geo():
    pas = 1.32
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for n in range(6):
        x = n * pas
        cle = n in (2, 5)
        coul = "otNavy" if cle else ("otGreenDark" if n == 0 else "otMuted")
        fond = "otSky" if cle else "white"
        t.append(rf"\node[draw={coul}, line width={'1pt' if cle else '0.7pt'}, fill={fond}, rounded corners=3pt, minimum width=0.98cm, minimum height=0.62cm, text={coul}, font={GRAS}] (w{n}) at ({x:.3f},0) {{${m(w_geo(n))}$}};")
        t.append(rf"\node[anchor=north, text={coul}, font={PETIT}] at ({x:.3f},-0.36) {{$w_{n}$}};")
    for n in range(2, 5):
        t.append(rf"\draw[otGreenDark, line width=0.9pt, {FLECHE}] (w{n}.north) to[bend left=45] (w{n + 1}.north);")
        t.append(rf"\node[text=otGreenDark, font={PETIT}] at ({(n + 0.5) * pas:.3f},0.95) {{$\times q$}};")
    for n in (2, 1):
        t.append(rf"\draw[{ORANGE}, line width=0.9pt, {FLECHE}] (w{n}.north) to[bend right=45] (w{n - 1}.north);")
        t.append(rf"\node[text={ORANGE_T}, font={PETIT}] at ({(n - 0.5) * pas:.3f},0.95) {{$\div 2$}};")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={TXT}] at ({3.5 * pas:.3f},-0.95) {{$12 \times q^3 = 96$, donc $q^3 = 8$ et $q = 2$}};")
    t.append(rf"\node[anchor=north, text={ORANGE_T}, font={TXT}] at ({3.5 * pas:.3f},-1.55) {{en revenant de deux rangs : $w_0 = 12 \div 2^2 = 3$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : sommes
# ---------------------------------------------------------------------------
def course_enonce():
    k, pas, lb = 0.36, 0.72, 0.5
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    semaines = [1, 2, 3]
    for i, s in enumerate(semaines):
        x = 0.4 + i * pas
        y = float(d_course(s)) * k
        t.append(rf"\draw[otNavy, line width=0.8pt, fill=otSky] ({x:.3f},0) rectangle ({x + lb:.3f},{y:.3f});")
        t.append(rf"\node[anchor=south, text=otNavy, font={PETIT}] at ({x + lb / 2:.3f},{y + 0.04:.3f}) {{${m(d_course(s))}$}};")
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({x + lb / 2:.3f},-0.06) {{${s}$}};")
    xp = 0.4 + 3 * pas + 0.3
    t.append(rf"\node[text=otMuted, font={TXT}] at ({xp + 0.35:.3f},0.6) {{$\cdots$}};")
    x = xp + 1.0
    y = float(d_course(SEMAINES)) * k
    t.append(rf"\draw[otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt] ({x:.3f},0) rectangle ({x + lb:.3f},{y:.3f});")
    t.append(rf"\node[text=otNavy, font={GRAS}] at ({x + lb / 2:.3f},{y / 2:.3f}) {{?}};")
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({x + lb / 2:.3f},-0.06) {{${SEMAINES}$}};")
    t.append(rf"\draw[otMuted, line width=0.9pt] (0.1,0) -- ({x + lb + 0.35:.3f},0);")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({(x + lb) / 2 + 0.2:.3f},-0.45) {{semaine}};")
    t.append(rf"\node[anchor=north west, text=otGreenDark, font={PETIT}, align=left] at ({x + lb + 0.4:.3f},{y:.3f}) {{$+0{{,}}5$ km\\chaque\\semaine}};")
    t.append(rf"\node[anchor=south west, text=otMuted, font={PETIT}] at (0.1,{y + 0.1:.3f}) {{distance (km)}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def gauss_escaliers():
    n, c = 8, 0.36
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for i in range(n):
        bleu = i + 1
        for j in range(n + 1):
            fond, trait = ("otNavy!55", "otNavy") if j < bleu else ("otGreen!45", "otGreenDark")
            t.append(rf"\draw[{trait}, line width=0.5pt, fill={fond}] ({i * c:.3f},{j * c:.3f}) rectangle ({(i + 1) * c:.3f},{(j + 1) * c:.3f});")
    L, H = n * c, (n + 1) * c
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] (0,-0.1) -- ({L:.3f},-0.1) node[midway, below=5pt, text=otInk, font={PETIT}] {{$8$ colonnes}};")
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=4pt}}] (-0.1,0) -- (-0.1,{H:.3f}) node[midway, left=5pt, text=otInk, font={PETIT}] {{$9$}};")
    x = L + 0.35
    t.append(rf"\node[anchor=north west, text=otNavy, font={TXT}] at ({x:.3f},{H:.3f}) {{bleu : $1 + 2 + \cdots + 8$}};")
    t.append(rf"\node[anchor=north west, text=otGreenDark, font={TXT}] at ({x:.3f},{H - 0.55:.3f}) {{vert : $8 + 7 + \cdots + 1$}};")
    t.append(rf"\node[anchor=north west, text=otInk, font={TXT}, align=left] at ({x:.3f},{H - 1.25:.3f}) {{les deux escaliers forment\\un rectangle de $8 \times 9$ :\\$2S = 8 \times 9 = 72$}};")
    t.append(rf"\node[anchor=north west, text=otInk, font={GRAS}] at ({x:.3f},{H - 2.75:.3f}) {{$S = \dfrac{{8 \times 9}}{{2}} = 36$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def somme_course():
    k, lb = 0.21, 0.4
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    tot = float(d_course(1) + d_course(SEMAINES))
    for s in range(1, SEMAINES + 1):
        x = (s - 1) * lb
        y = float(d_course(s)) * k
        t.append(rf"\draw[otNavy, line width=0.5pt, fill=otNavy!50] ({x:.3f},0) rectangle ({x + lb:.3f},{y:.3f});")
        t.append(rf"\draw[otGreenDark, line width=0.5pt, fill=otGreen!40] ({x:.3f},{y:.3f}) rectangle ({x + lb:.3f},{tot * k:.3f});")
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({x + lb / 2:.3f},-0.04) {{${s}$}};")
    L, H = SEMAINES * lb, tot * k
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({L / 2:.3f},-0.42) {{semaine}};")
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({L + 0.1:.3f},0) -- ({L + 0.1:.3f},{H:.3f}) node[midway, right=5pt, text=otInk, font={PETIT}, align=left] {{chaque colonne :\\$3 + 8{{,}}5 = 11{{,}}5$}};")
    y = -0.95
    t.append(rf"\node[anchor=north west, text=otNavy, font={TXT}] at (0,{y:.3f}) {{bleu : les distances $3$ ; $3{{,}}5$ ; … ; $8{{,}}5$}};")
    t.append(rf"\node[anchor=north west, text=otGreenDark, font={TXT}] at (0,{y - 0.48:.3f}) {{vert : les mêmes, dans l’ordre inverse}};")
    t.append(rf"\node[anchor=north west, text=otInk, font={TXT}] at (0,{y - 0.96:.3f}) {{$2 \times$ somme $= 12 \times 11{{,}}5 = 138$, donc somme $= 69$ km}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def inscrits_barres():
    k, pas, lb = 0.0042, 0.78, 0.56
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for s in range(1, SEM_INS + 1):
        v = inscrits(s)
        x = (s - 1) * pas + 0.3
        y = float(v) * k
        t.append(rf"\draw[otGreenDark, line width=0.7pt, fill=otGreen!40] ({x:.3f},0) rectangle ({x + lb:.3f},{y:.3f});")
        t.append(rf"\node[anchor=south, text=otGreenDark, font={PETIT}] at ({x + lb / 2:.3f},{y + 0.03:.3f}) {{${m(v)}$}};")
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ({x + lb / 2:.3f},-0.05) {{${s}$}};")
    L = (SEM_INS - 1) * pas + 0.3 + lb
    t.append(rf"\draw[otMuted, line width=0.9pt] (0,0) -- ({L + 0.25:.3f},0);")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({L / 2 + 0.15:.3f},-0.42) {{semaine}};")
    t.append(rf"\node[anchor=south west, text=otInk, font={TXT}, align=left] at (0,3.5) {{nouveaux inscrits : $\times 1{{,}}5$ chaque semaine}};")
    t.append(rf"\node[anchor=north west, draw=otNavy, line width=0.8pt, rounded corners=3pt, fill=otSky, text=otNavy, font={GRAS}, inner sep=4pt] at (0.2,3.2) {{total : $2\,059$ inscrits}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : deux contrats de salaire
# ---------------------------------------------------------------------------
def carte_contrat(x0, nom, ligne1, ligne2, coul, fond):
    W, H = 4.0, 2.25
    t = [rf"\draw[{coul}, line width=1pt, fill=white, rounded corners=5pt] ({x0:.3f},0) rectangle ({x0 + W:.3f},{H:.3f});",
         rf"\fill[{fond}, rounded corners=5pt] ({x0 + 0.03:.3f},{H - 0.62:.3f}) rectangle ({x0 + W - 0.03:.3f},{H - 0.03:.3f});",
         rf"\node[text={coul}, font=\otRegular\bfseries\fontsize{{11.5}}{{13}}\selectfont] at ({x0 + W / 2:.3f},{H - 0.33:.3f}) {{{nom}}};",
         rf"\node[anchor=north, text=otInk, font={TXT}, align=center] at ({x0 + W / 2:.3f},{H - 0.78:.3f}) {{{ligne1}}};",
         rf"\node[anchor=north, text={coul}, font={GRAS}] at ({x0 + W / 2:.3f},{H - 1.62:.3f}) {{{ligne2}}};"]
    return t


def contrats():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t += carte_contrat(0, "Contrat A", r"$1\,800$ € par mois\\la première année", r"$+\,50$ € chaque année", "otNavy", "otSky")
    t += carte_contrat(4.3, "Contrat B", r"$1\,750$ € par mois\\la première année", r"$+\,3\,\%$ chaque année", "otGreenDark", "otGreen!18")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def salaires_croisement():
    a = pts((n, a_sal(n)) for n in range(11))
    b = pts((n, b_sal(n)) for n in range(11))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, grid=none, axis lines=left, width=6.8cm, height=4.6cm, xmin=-0.5, xmax=10.6, ymin=1700, ymax=2400,
  xtick={0,...,10}, ytick={1800,2000,2200,2400}, xlabel={$n$}, ylabel={€ par mois},
  scaled y ticks=false,
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted},
  every axis y label/.style={at={(current axis.north west)},anchor=south west,font=\otRegular\fontsize{9}{11}\selectfont,text=otMuted}]
  \draw[otOrange!90!black, line width=0.9pt] (axis cs:7,2151) ellipse [x radius=0.42, y radius=48];
  \addplot[only marks, mark=*, mark size=2pt, otNavy] coordinates {""" + a + r"""};
  \addplot[only marks, mark=square*, mark size=1.9pt, otGreenDark] coordinates {""" + b + r"""};
  \node[anchor=south east, text=otNavy, font=\otRegular\bfseries\fontsize{9}{11}\selectfont, fill=white, inner sep=1pt] at (axis cs:4.2,2045) {A : $a_n = 1\,800 + 50n$};
  \node[anchor=north west, text=otGreenDark, font=\otRegular\bfseries\fontsize{9}{11}\selectfont, fill=white, inner sep=1pt] at (axis cs:3.2,1905) {B : $b_n = 1\,750 \times 1{,}03^n$};
  \node[anchor=north west, text=otOrange!75!black, font=\otRegular\fontsize{9}{11}\selectfont, align=left, inner sep=1pt] at (axis cs:7.45,2100) {$n = 7$ :\\B dépasse A\\en $2033$};
\end{axis}
\end{tikzpicture}"""


def ecart_barres():
    """Barres horizontales de l'écart a(n) − b(n), une ligne par année."""
    k, ligne, ep = 0.045, 0.4, 0.28
    x0 = 3.05                              # abscisse de l'écart nul
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for n in range(10):
        e = a_sal(n) - b_sal(n)
        y = -n * ligne
        w = float(e) * k
        pos = e > 0
        fond, trait, tc = ("otNavy!45", "otNavy", "otNavy") if pos else ("otGreen!45", "otGreenDark", "otGreenDark")
        t.append(rf"\node[anchor=east, text=otInk, font={PETIT}] at (0.75,{y:.3f}) {{${ANNEE0 + n}$}};")
        t.append(rf"\draw[{trait}, line width=0.6pt, fill={fond}] ({x0:.3f},{y - ep / 2:.3f}) rectangle ({x0 + w:.3f},{y + ep / 2:.3f});")
        val = round(float(e))
        if pos:
            t.append(rf"\node[anchor=west, text={tc}, font={PETIT}] at ({x0 + w + 0.04:.3f},{y:.3f}) {{${m(val)}$}};")
        else:
            t.append(rf"\node[anchor=east, text={tc}, font={PETIT}] at ({x0 + w - 0.04:.3f},{y:.3f}) {{${m(val)}$}};")
    bas = -9 * ligne - 0.3
    t.append(rf"\draw[otMuted, line width=0.9pt] ({x0:.3f},0.32) -- ({x0:.3f},{bas:.3f});")
    t.append(rf"\node[anchor=south west, text=otNavy, font={PETIT}] at ({x0 + 0.05:.3f},0.3) {{A paie plus}};")
    t.append(rf"\node[anchor=south east, text=otGreenDark, font={PETIT}] at ({x0 - 0.05:.3f},0.3) {{B paie plus}};")
    t.append(rf"\node[anchor=north west, text=otInk, font={PETIT}, align=left] at (0,{bas - 0.12:.3f}) {{écart mensuel $a_n - b_n$, en euros (arrondi)\\sur $10$ ans : $12 \times$ (somme des écarts) $\approx 2\,259$ €\\en faveur du contrat A}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Suites};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 1re};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Suite arithmétique", "Suite géométrique", "Somme des termes", "Seuil en Python"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # deux nuages : arithmétique (alignés) et géométrique
    x0, y0 = 5.2, 0.7
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] ({x0:.2f},{y0:.2f}) -- ({x0 + 3.2:.2f},{y0:.2f});")
    t.append(rf"\draw[otMuted, line width=0.7pt, {FLECHE}] ({x0:.2f},{y0:.2f}) -- ({x0:.2f},{y0 + 4.2:.2f});")
    for n in range(7):
        x = x0 + 0.25 + 0.42 * n
        t.append(rf"\fill[otNavy] ({x:.2f},{y0 + 0.35 + 0.3 * n:.2f}) circle (0.075);")
        t.append(rf"\fill[otGreenDark] ({x:.2f},{y0 + 0.2 + 0.25 * 1.5 ** n:.2f}) circle (0.075);")
    t.append(rf"\node[anchor=west, text=otNavy, font={PETIT}] at ({x0 + 3.0:.2f},{y0 + 2.3:.2f}) {{$+r$}};")
    t.append(rf"\node[anchor=west, text=otGreenDark, font={PETIT}] at ({x0 + 2.2:.2f},{y0 + 3.85:.2f}) {{$\times q$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "pile-de-gobelets-12-cm-puis-1-5-cm-par-gobelet": gobelets_enonce(),
    "suite-arithmetique-gobelets-on-ajoute-1-5-cm": gobelets_corrige(),
    "suite-arithmetique-points-alignes-placard-46-cm": placard(),
    "raison-suite-arithmetique-a-partir-de-deux-termes": frise_v(),
    "balle-qui-rebondit-80-pour-cent-de-la-hauteur": balle_enonce(),
    "suite-geometrique-hauteurs-des-rebonds-fois-0-8": balle_barres(),
    "suite-geometrique-decroissante-seuil-10-cm": balle_seuil(),
    "raison-suite-geometrique-a-partir-de-deux-termes": raison_geo(),
    "distances-courues-par-semaine-plus-0-5-km": course_enonce(),
    "somme-des-entiers-de-1-a-n-deux-escaliers-rectangle": gauss_escaliers(),
    "somme-suite-arithmetique-premier-plus-dernier": somme_course(),
    "somme-suite-geometrique-nouveaux-inscrits-fois-1-5": inscrits_barres(),
    "deux-contrats-salaire-plus-50-euros-ou-plus-3-pour-cent": contrats(),
    "salaires-suite-arithmetique-et-suite-geometrique-croisement": salaires_croisement(),
    "ecart-mensuel-entre-deux-salaires-sur-10-ans": ecart_barres(),
    "carte-exercices-suites-premiere": carte(),
}
