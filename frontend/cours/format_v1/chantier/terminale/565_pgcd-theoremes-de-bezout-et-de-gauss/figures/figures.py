# -*- coding: utf-8 -*-
"""Figures de la notion 565 « PGCD, théorèmes de Bézout et de Gauss » (Terminale, option maths expertes).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]

Les figures du cours et des exercices repris de la notion 103 (1144, 1146, 1148, 1153) sont celles de
chantier/terminale/103_arithmetique/figures/figures.py : on les reprend telles quelles (même style).
Les figures nouvelles (préfixe f565_) sont définies ici ; toutes les valeurs sont calculées.
"""
import importlib.util
import math
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "103_arithmetique" / "figures" / "figures.py"
_spec = importlib.util.spec_from_file_location("figures_103", _SRC)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

PREAMBULE_EXTRA = _m.PREAMBULE_EXTRA + r"""
\tikzset{
  petitResidu/.style={circle,draw=otNavy,line width=0.8pt,fill=otSky,minimum size=0.62cm,inner sep=0pt,text=otNavy,font=\small},
  petitSolution/.style={circle,draw=otGreenDark,line width=1pt,fill=otGreen!25,minimum size=0.62cm,inner sep=0pt,text=otGreenDark,font=\small},
}
"""
REPRISES = ["euclide_carres", "cours_diophante_droite", "ex1144_euclide", "ex1144_plaque",
            "ex1148_euclide", "ex1146_droite", "ex1153_chiffrement"]
FIGURES = {nom: _m.FIGURES[nom] for nom in REPRISES}
ORANGE = "otOrange!85!black"


def axes(xmax, ymax, xmin=-0.6, ymin=-0.6):
    return [
        rf"\draw[-{{Stealth[length=2mm]}},otMuted,line width=.6pt] ({xmin},0) -- ({xmax},0) node[anchor=west,text=otMuted] {{$x$}};",
        rf"\draw[-{{Stealth[length=2mm]}},otMuted,line width=.6pt] (0,{ymin}) -- (0,{ymax}) node[anchor=south,text=otMuted] {{$y$}};",
        r"\node[anchor=north east,text=otMuted,font=\small] at (-.05,-.05) {$0$};",
    ]


# ------------------------------------------------ cours : payer 23 euros, 2x + 5y = 23, x ≥ 0, y ≥ 0
def monnaie():
    sols = [(x, (23 - 2 * x) // 5) for x in range(0, 12) if (23 - 2 * x) % 5 == 0 and 23 - 2 * x >= 0]
    assert sols == [(4, 3), (9, 1)]
    s = [r"\begin{tikzpicture}[x=.55cm,y=.55cm,line cap=round]"]
    for x in range(0, 13):
        for y in range(0, 6):
            s.append(r"\fill[otMuted!45] (%d,%d) circle (.9pt);" % (x, y))
    s += axes(13, 6)
    for x in (2, 4, 6, 8, 10, 12):
        s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%d,-.1) {$%d$};" % (x, x))
    for y in (1, 2, 3, 4, 5):
        s.append(r"\node[anchor=east,text=otMuted,font=\small] at (-.1,%d) {$%d$};" % (y, y))
    s.append(r"\draw[otNavy,line width=1pt] (-.3,%.3f) -- (11.8,%.3f);" % ((23 + 0.6) / 5, (23 - 23.6) / 5))
    s.append(rf"\draw[{ORANGE},line width=.9pt,dash pattern=on 3pt off 2pt,-{{Stealth[length=2.2mm]}}] (4,3) -- (9,3);")
    s.append(rf"\draw[{ORANGE},line width=.9pt,dash pattern=on 3pt off 2pt,-{{Stealth[length=2.2mm]}}] (9,3) -- (9,1);")
    s.append(rf"\node[anchor=south,text={ORANGE},fill=white,inner sep=1pt] at (6.5,3.12) {{$+5$}};")
    s.append(rf"\node[anchor=west,text={ORANGE},fill=white,inner sep=1pt] at (9.15,2) {{$-2$}};")
    for (x, y) in sols:
        s.append(r"\fill[otGreenDark] (%d,%d) circle (3pt);" % (x, y))
        s.append(r"\node[anchor=north east,text=otGreenDark,fill=white,inner sep=1pt] at (%.2f,%.2f) {$(%d\,;%d)$};" % (x - .2, y - .25, x, y))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (6,-1.1) {\textcolor{otNavy}{droite d’équation $2x + 5y = 23$}\\$x$ pièces de $2$ euros, $y$ billets de $5$ euros\\avec $x \geqslant 0$ et $y \geqslant 0$ : $(4\,;3)$ et $(9\,;1)$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f565_monnaie"] = monnaie()


# ------------------------------------------------ nouveau-2 : 7x − 12y = 3, points entiers d’abscisse entre 0 et 50
def droite_7_12():
    pts = [(x, (7 * x - 3) // 12) for x in range(0, 51) if (7 * x - 3) % 12 == 0]
    assert pts == [(9, 5), (21, 12), (33, 19), (45, 26)]
    s = [r"\begin{tikzpicture}[x=.14cm,y=.14cm,line cap=round]"]
    for x in range(5, 55, 5):
        s.append(r"\draw[otMuted!22,line width=.4pt] (%d,0) -- (%d,31);" % (x, x))
    for y in range(5, 35, 5):
        s.append(r"\draw[otMuted!22,line width=.4pt] (0,%d) -- (53,%d);" % (y, y))
    s += axes(55, 33, -2, -2)
    for x in (10, 20, 30, 40, 50):
        s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%d,-.6) {$%d$};" % (x, x))
    for y in (10, 20, 30):
        s.append(r"\node[anchor=east,text=otMuted,font=\small] at (-.6,%d) {$%d$};" % (y, y))
    s.append(r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 2pt] (50,0) -- (50,31);")
    s.append(r"\draw[otNavy,line width=1pt] (0,%.3f) -- (51,%.3f);" % (-3 / 12, (7 * 51 - 3) / 12))
    s.append(rf"\draw[{ORANGE},line width=.9pt,dash pattern=on 3pt off 2pt,-{{Stealth[length=2.2mm]}}] (21,12) -- (21,19);")
    s.append(rf"\draw[{ORANGE},line width=.9pt,dash pattern=on 3pt off 2pt,-{{Stealth[length=2.2mm]}}] (21,19) -- (33,19);")
    s.append(rf"\node[anchor=east,text={ORANGE},fill=white,inner sep=1pt] at (20.2,15.5) {{$+7$}};")
    s.append(rf"\node[anchor=south,text={ORANGE},fill=white,inner sep=1pt] at (27,19.6) {{$+12$}};")
    for (x, y) in pts:
        s.append(r"\fill[otGreenDark] (%d,%d) circle (3pt);" % (x, y))
        if x == 45:  # à gauche de la droite, pour ne pas couper la limite x = 50
            s.append(r"\node[anchor=south east,text=otGreenDark,fill=white,inner sep=1pt] at (%.2f,%.2f) {$(%d\,;%d)$};" % (x - .9, y + .9, x, y))
        else:
            s.append(r"\node[anchor=north west,text=otGreenDark,fill=white,inner sep=1pt] at (%.2f,%.2f) {$(%d\,;%d)$};" % (x + .9, y - .9, x, y))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (26,-6) {\textcolor{otNavy}{droite $\mathcal{D}$ d’équation $7x - 12y = 3$}\\points à coordonnées entières\\d’abscisse comprise entre $0$ et $50$\\d’un point au suivant : $+12$ en $x$, $+7$ en $y$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f565_droite"] = droite_7_12()


# ------------------------------------------------ 1152 : segment [O, (a ; b)] et PGCD(a, b)
def segments():
    def interieurs(a, b):
        d = math.gcd(a, b)
        return [(k * a // d, k * b // d) for k in range(1, d)]
    assert interieurs(5, 7) == [] and interieurs(10, 7) == [] and interieurs(4, 10) == [(2, 5)]
    s = [r"\begin{tikzpicture}[x=.42cm,y=.42cm,line cap=round]"]
    for x in range(0, 12):
        for y in range(0, 12):
            s.append(r"\fill[otMuted!45] (%d,%d) circle (.9pt);" % (x, y))
    s += axes(12, 12)
    for x in (2, 4, 6, 8, 10):
        s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%d,-.1) {$%d$};" % (x, x))
    for y in (2, 4, 6, 8, 10):
        s.append(r"\node[anchor=east,text=otMuted,font=\small] at (-.1,%d) {$%d$};" % (y, y))
    s.append(r"\draw[otNavy,line width=1pt] (0,0) -- (5,7);")
    s.append(r"\draw[otNavy,line width=1pt] (0,0) -- (10,7);")
    s.append(rf"\draw[{ORANGE},line width=1pt,dash pattern=on 4pt off 2pt] (0,0) -- (4,10);")
    s.append(r"\fill[otNavy] (5,7) circle (2.6pt) (10,7) circle (2.6pt);")
    s.append(rf"\fill[{ORANGE}] (4,10) circle (2.6pt);")
    s.append(rf"\draw[{ORANGE},line width=1pt,fill=white] (2,5) circle (3pt);")
    s.append(r"\node[anchor=west,text=otNavy,fill=white,inner sep=1pt] at (5.3,7.25) {$(5\,;7)$};")
    s.append(r"\node[anchor=west,text=otNavy,fill=white,inner sep=1pt] at (10.3,7) {$(10\,;7)$};")
    s.append(rf"\node[anchor=west,text={ORANGE},fill=white,inner sep=1pt] at (4.3,10.2) {{$(4\,;10)$}};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (6,-1.1) {\textcolor{otNavy}{$\mathrm{PGCD}(5, 7) = \mathrm{PGCD}(10, 7) = 1$ :}\\\textcolor{otNavy}{aucun point entier entre les extrémités}\\\textcolor{otOrange!85!black}{$\mathrm{PGCD}(4, 10) = 2$ :}\\\textcolor{otOrange!85!black}{le milieu $(2\,;5)$ est un point entier}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f565_segments"] = segments()


# ------------------------------------------------ 1160 : solutions de 6t ≡ 4 (mod 10) et 4y ≡ 12 (mod 16)
def horloge(n, sols, rayon, cx, titre, legende):
    assert sols == [t for t in range(n) if (titre[0] * t - titre[1]) % n == 0]
    s = []
    d = math.degrees((0.31 + 0.06) / rayon)
    for t in range(n):
        a1, a2 = 90 - 360 * t / n, 90 - 360 * (t + 1) / n
        x1, y1 = cx + rayon * math.cos(math.radians(a1 - d)), rayon * math.sin(math.radians(a1 - d))
        s.append(rf"\draw[otMuted!60,line width=.7pt] ({x1:.3f},{y1:.3f}) arc[start angle={a1 - d:.3f}, end angle={a2 + d:.3f}, radius={rayon}cm];")
    for t in range(n):
        a = 90 - 360 * t / n
        st = "petitSolution" if t in sols else "petitResidu"
        px, py = cx + rayon * math.cos(math.radians(a)), rayon * math.sin(math.radians(a))
        s.append(rf"\node[{st}] at ({px:.3f},{py:.3f}) {{${t}$}};")
    s.append(rf"\node[text=otNavy] at ({cx},.25) {{${titre[0]}{titre[2]} \equiv {titre[1]}$}};")
    s.append(rf"\node[note] at ({cx},-.3) {{modulo ${n}$}};")
    s.append(rf"\node[anchor=north,text=otGreenDark,align=center] at ({cx},{-rayon - .55}) {{{legende}}};")
    return s


def horloges():
    s = [r"\begin{tikzpicture}[line cap=round]"]
    s += horloge(10, [4, 9], 1.45, 0, (6, 4, "t"), r"$t \equiv 4$ ou $9 \pmod{10}$\\deux solutions modulo $10$")
    s += horloge(16, [3, 7, 11, 15], 2.0, 4.6, (4, 12, "y"), r"$y \equiv 3$, $7$, $11$ ou $15 \pmod{16}$\\quatre solutions, de $4$ en $4$")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f565_horloges"] = horloges()


# ------------------------------------------------ nouveau-1 : multiples communs (corollaire de Gauss)
def multiples():
    u = 0.105
    s = [rf"\begin{{tikzpicture}}[x={u}cm,y=1cm,line cap=round]"]
    for (yy, autre, nom) in ((1.75, 9, "4 et 9"), (0, 6, "4 et 6")):
        s.append(rf"\draw[otMuted,line width=.7pt,-{{Stealth[length=2mm]}}] (0,{yy}) -- (76,{yy});")
        s.append(rf"\node[anchor=east,text=otInk] at (-2,{yy}) {{{nom}}};")
        for m in range(0, 73, 4):
            s.append(rf"\draw[otNavy,line width=1pt] ({m},{yy}) -- ({m},{yy - .17});")
        for m in range(0, 73, autre):
            s.append(rf"\draw[{ORANGE},line width=1pt] ({m},{yy}) -- ({m},{yy + .17});")
        communs = [m for m in range(0, 73) if m % 4 == 0 and m % autre == 0]
        assert communs == list(range(0, 73, 36 if autre == 9 else 12))
        for m in communs:
            s.append(rf"\fill[otGreenDark] ({m},{yy}) circle (2.6pt);")
            if autre == 9:
                s.append(rf"\node[anchor=south,text=otGreenDark,font=\small] at ({m},{yy + .24}) {{${m}$}};")
            else:
                s.append(rf"\node[anchor=north,text=otGreenDark,font=\small] at ({m},{yy - .24}) {{${m}$}};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (38,-.75) {\textcolor{otNavy}{traits bleus : multiples de $4$}\\\textcolor{otOrange!85!black}{traits orange : multiples de $9$ ou de $6$}\\\textcolor{otGreenDark}{points verts : multiples communs}\\$4$ et $9$ : multiples de $36 = 4 \times 9$\\$4$ et $6$ : multiples de $12$, et $12$ n’est pas multiple de $24$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f565_multiples"] = multiples()

# ------------------------------------------------ nouveau-3 : algorithme d’Euclide pour 2026 et 312
FIGURES["f565_euclide_2026"] = _m.euclide_tableau(2026, 312)


# ------------------------------------------------ nouveau-4 : PGCD(n² + 1, n + 1) selon la parité de n
def parite():
    vals = [math.gcd(n * n + 1, n + 1) for n in range(12)]
    assert vals == [1 if n % 2 == 0 else 2 for n in range(12)]
    s = [r"\begin{tikzpicture}[x=.62cm,y=.8cm,line cap=round]"]
    s.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.6,0) -- (12.2,0) node[anchor=west,text=otMuted] {$n$};")
    s.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.6,0) -- (-.6,2.8);")
    for y in (1, 2):
        s.append(r"\draw[otMuted!35,line width=.4pt,dash pattern=on 2pt off 2pt] (-.6,%d) -- (11.6,%d);" % (y, y))
        s.append(r"\node[anchor=east,text=otMuted,font=\small] at (-.7,%d) {$%d$};" % (y, y))
    s.append(r"\node[anchor=south west,text=otMuted,font=\small] at (-.6,2.8) {$\mathrm{PGCD}(n^2 + 1, n + 1)$};")
    for n, v in enumerate(vals):
        coul = "otGreenDark" if v == 2 else "otNavy"
        fond = "otGreen!35" if v == 2 else "otNavy!18"
        s.append(rf"\fill[{fond}] ({n - .22},0) rectangle ({n + .22},{v});")
        s.append(rf"\draw[{coul},line width=.7pt] ({n - .22},0) rectangle ({n + .22},{v});")
        s.append(r"\node[anchor=north,text=otMuted,font=\small] at (%d,-.08) {$%d$};" % (n, n))
    s.append(r"\node[anchor=north,text=otInk,align=center] at (5.5,-.75) {\textcolor{otNavy}{$n$ pair : PGCD égal à $1$} ; \textcolor{otGreenDark}{$n$ impair : PGCD égal à $2$}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f565_parite"] = parite()
