# -*- coding: utf-8 -*-
"""Figures de la notion 566 « Nombres premiers et petit théorème de Fermat » (Terminale, option maths expertes).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]

Les figures du cours et des exercices repris de la notion 103 (1149, 1154, 1155) sont celles de
chantier/terminale/103_arithmetique/figures/figures.py : on les reprend telles quelles (même style).
Les figures nouvelles (préfixe f566_) sont définies ici ; toutes les valeurs sont calculées.
"""
import importlib.util
import math
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "103_arithmetique" / "figures" / "figures.py"
_spec = importlib.util.spec_from_file_location("figures_103", _SRC)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

PREAMBULE_EXTRA = _m.PREAMBULE_EXTRA
REPRISES = ["crible_100", "arbre_360", "cours_fermat_restes", "ex1149_arbre", "ex1154_rsa", "cycle_3_mod7"]
FIGURES = {nom: _m.FIGURES[nom] for nom in REPRISES}
ORANGE = "otOrange!85!black"


def premier(k):
    return k >= 2 and all(k % d for d in range(2, int(k ** 0.5) + 1))


# ------------------------------------------------ cours : RSA à la main, n = 33
def rsa33():
    p, q, e = 3, 11, 3
    n, phi = p * q, (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    m = 4
    c = pow(m, e, n)
    assert (n, phi, d, c, pow(c, d, n)) == (33, 20, 7, 31, 4)
    return rf"""\begin{{tikzpicture}}[boite/.style={{rectangle,rounded corners=2pt,draw=otNavy!70,line width=0.8pt,fill=otSky,minimum width=1.5cm,minimum height=0.8cm,inner sep=3pt,text=otNavy,align=center}}]
  \node[boite] (m) at (0,0) {{message\\$m = {m}$}};
  \node[boite,draw=otOrange!90!black,fill=otOrange!18,text=otInk] (c) at (3.7,0) {{message codé\\$c = {c}$}};
  \node[boite,draw=otGreenDark,fill=otGreen!20,text=otGreenDark] (m2) at (7.2,0) {{message\\$m = {pow(c, d, n)}$}};
  \draw[otNavy!80,line width=0.9pt,-{{Stealth[length=2.4mm]}}] (m) -- (c);
  \draw[otGreenDark,line width=0.9pt,-{{Stealth[length=2.4mm]}}] (c) -- (m2);
  \node[note,anchor=south] at (1.85,0.66) {{$c \equiv m^{{{e}}} \pmod{{{n}}}$}};
  \node[note,anchor=north] at (1.85,-0.66) {{clé publique $({n}\,;{e})$}};
  \node[note,anchor=south,text=otGreenDark] at (5.45,0.66) {{$c^{{{d}}} \equiv m \pmod{{{n}}}$}};
  \node[note,anchor=north,text=otGreenDark] at (5.45,-0.66) {{clé secrète ${d}$}};
  \node[anchor=north,text=otInk,align=center] at (3.6,-1.45) {{$n = {p} \times {q} = {n}$, $(p - 1)(q - 1) = {phi}$\\$e \times d = {e} \times {d} = {e * d} \equiv 1 \pmod{{{phi}}}$}};
\end{{tikzpicture}}"""


FIGURES["f566_rsa33"] = rsa33()

# ------------------------------------------------ nouveau-1 : crible jusqu’à 30
FIGURES["f566_crible30"] = _m.crible(30, 10)


# ------------------------------------------------ nouveau-2 : les 24 diviseurs de 540
def diviseurs540():
    assert 2 ** 2 * 3 ** 3 * 5 == 540
    s = [r"\begin{tikzpicture}[x=0.92cm,y=0.72cm]"]
    for g, (c, x0, titre) in enumerate(((0, 0, r"sans facteur $5$ ($c = 0$)"), (1, 5.0, r"avec le facteur $5$ ($c = 1$)"))):
        s.append(rf"\node[anchor=south,text=otInk] at ({x0 + 2.1},0.55) {{{titre}}};")
        for b in range(4):
            s.append(rf"\node[text=otMuted,font=\small] at ({x0 + 0.6 + b},0.15) {{$3^{{{b}}}$}};")
        for a in range(3):
            s.append(rf"\node[text=otMuted,font=\small,anchor=east] at ({x0 + 0.05},{-0.5 - a}) {{$2^{{{a}}}$}};")
            for b in range(4):
                v = 2 ** a * 3 ** b * 5 ** c
                assert 540 % v == 0
                fond = "otGreen!22" if v < 20 else "otSky"
                trait = "otGreenDark" if v < 20 else "otNavy!60"
                txt = "otGreenDark" if v < 20 else "otNavy"
                s.append(rf"\draw[{trait},line width=.6pt,fill={fond}] ({x0 + 0.12 + b},{-0.12 - a}) rectangle ({x0 + 1.08 + b},{-0.88 - a});")
                s.append(rf"\node[text={txt}] at ({x0 + 0.6 + b},{-0.5 - a}) {{${v}$}};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (4.55,-3.15) {diviseur $= 2^a \times 3^b \times 5^c$ : $3 \times 4 \times 2 = 24$ diviseurs\\\textcolor{otGreenDark}{en vert : les $11$ diviseurs inférieurs à $20$}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f566_diviseurs540"] = diviseurs540()

# ------------------------------------------------ nouveau-3 : cycle des restes de 2^k modulo 11 (période 10)
FIGURES["f566_cycle_2_mod11"] = _m.cycle(2, 11, 2.0)


# ------------------------------------------------ nouveau-4 : nombres premiers inférieurs à 50 selon leur reste modulo 4
def premiers_mod4():
    u = 0.17
    s = [rf"\begin{{tikzpicture}}[x={u}cm,y=1cm,line cap=round]"]
    s.append(r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (52,0);")
    for k in range(0, 51, 10):
        s.append(rf"\draw[otMuted,line width=.6pt] ({k},.08) -- ({k},-.08);")
        s.append(rf"\node[anchor=north,text=otMuted,font=\small] at ({k},-.1) {{${k}$}};")
    ps = [k for k in range(2, 51) if premier(k)]
    un = [k for k in ps if k % 4 == 1]
    trois = [k for k in ps if k % 4 == 3]
    assert un == [5, 13, 17, 29, 37, 41] and trois == [3, 7, 11, 19, 23, 31, 43, 47]
    for k in un:
        s.append(rf"\draw[otGreenDark,line width=.7pt] ({k},0) -- ({k},.55);")
        s.append(rf"\fill[otGreenDark] ({k},.55) circle (2.4pt);")
        s.append(rf"\node[anchor=south,text=otGreenDark,font=\small] at ({k},.62) {{${k}$}};")
    for k in trois:
        s.append(rf"\draw[{ORANGE},line width=.7pt] ({k},0) -- ({k},-.75);")
        s.append(rf"\fill[{ORANGE}] ({k},-.75) circle (2.4pt);")
        s.append(rf"\node[anchor=north,text={ORANGE},font=\small] at ({k},-.82) {{${k}$}};")
    s.append(r"\fill[otMuted] (2,0) circle (2.2pt);")
    s.append(r"\node[anchor=south,text=otMuted,font=\small] at (2,.12) {$2$};")
    s.append(rf"\node[anchor=north,text=otInk,align=center] at (26,-1.45) {{\textcolor{{otGreenDark}}{{en haut : premiers congrus à $1$ modulo $4$}}\\\textcolor{{otOrange!85!black}}{{en bas : premiers congrus à $3$ modulo $4$}}\\$2$, seul premier pair, n’est dans aucune des deux familles}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f566_premiers_mod4"] = premiers_mod4()


# ------------------------------------------------ nouveau-5 : x² − y² = (x − y)(x + y), 16 − 1 = 3 × 5
def difference_carres():
    x, y = 4, 1
    assert x * x - y * y == (x - y) * (x + y) == 15
    s = [r"\begin{tikzpicture}[x=.5cm,y=.5cm,line cap=round]"]
    for i in range(x):
        for j in range(x):
            if i >= x - y and j >= x - y:
                s.append(rf"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.5pt] ({i},{j}) rectangle ({i + 1},{j + 1});")
            else:
                s.append(rf"\draw[otNavy!70,line width=.5pt,fill=otSky] ({i},{j}) rectangle ({i + 1},{j + 1});")
    s.append(r"\node[anchor=north,text=otNavy] at (2,-.15) {$x = 4$};")
    s.append(r"\node[anchor=south,text=otMuted,font=\small] at (3.5,4.05) {$y = 1$};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (2,-1.1) {$x^2 - y^2 = 16 - 1 = 15$};")
    s.append(rf"\draw[{ORANGE},line width=1pt,-{{Stealth[length=2.4mm]}}] (5,2) -- (7,2);")
    x0 = 8
    for i in range(x + y):
        for j in range(x - y):
            s.append(rf"\draw[otGreenDark,line width=.5pt,fill=otGreen!20] ({x0 + i},{j + 0.5}) rectangle ({x0 + i + 1},{j + 1.5});")
    s.append(rf"\node[anchor=north,text=otGreenDark] at ({x0 + 2.5},.35) {{$x + y = 5$}};")
    s.append(rf"\node[anchor=west,text=otGreenDark] at ({x0 + 5.15},2) {{$x - y = 3$}};")
    s.append(rf"\node[anchor=north,text=otInk,align=center] at ({x0 + 2.5},-1.1) {{$(x - y)(x + y) = 3 \times 5$}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f566_difference_carres"] = difference_carres()


# ------------------------------------------------ nouveau-6 : 42 = 2 × 3 × 7 divise n⁷ − n
def schema42():
    s = [r"\begin{tikzpicture}[boite/.style={rectangle,rounded corners=2pt,draw=otNavy!70,line width=0.8pt,fill=otSky,minimum width=2.2cm,minimum height=0.95cm,inner sep=3pt,text=otNavy,align=center,font=\small}]"]
    for k, (p, txt) in enumerate(((2, r"$n^2 \equiv n$"), (3, r"$n^3 \equiv n$"), (7, r"$n^7 \equiv n$"))):
        s.append(rf"\node[boite] (b{p}) at ({2.55 * k},0) {{Fermat, $p = {p}$\\${p} \mid n^7 - n$}};")
    s.append(r"\node[boite,draw=otGreenDark,fill=otGreen!20,text=otGreenDark,minimum width=4.2cm] (r) at (2.55,-2.3) {$42 = 2 \times 3 \times 7$\\divise $n^7 - n$};")
    for p in (2, 3, 7):
        s.append(rf"\draw[otGreenDark,line width=.9pt,-{{Stealth[length=2.3mm]}}] (b{p}.south) -- (r.north);")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (2.55,-3.05) {$2$, $3$ et $7$ sont premiers entre eux deux à deux :\\corollaire du théorème de Gauss};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f566_schema42"] = schema42()


# ------------------------------------------------ nouveau-7 : nombres de Mersenne M_n = 2^n − 1, n = 2 … 13
def mersenne():
    s = [r"\begin{tikzpicture}[x=1.2cm,y=1cm]"]
    for k, n in enumerate(range(2, 14)):
        col, lig = k % 6, k // 6
        x0, y0 = col, -1.6 * lig
        M = 2 ** n - 1
        ok = premier(M)
        assert ok == (n in (2, 3, 5, 7, 13))
        fond, trait = ("otGreen!22", "otGreenDark") if ok else ("otOrange!16", ORANGE)
        coul_n = "otNavy" if premier(n) else "otMuted"
        s.append(rf"\node[text={coul_n},font=\small] at ({x0},{y0 + 0.42}) {{$n = {n}$}};")
        s.append(rf"\draw[{trait},line width=.7pt,fill={fond},rounded corners=2pt] ({x0 - 0.52},{y0 - 0.25}) rectangle ({x0 + 0.52},{y0 + 0.18});")
        s.append(rf"\node[text=otInk,font=\small] at ({x0},{y0 - 0.035}) {{${_m.nombre(M)}$}};")
    assert 23 * 89 == 2 ** 11 - 1
    s.append(rf"\node[anchor=north,text={ORANGE},font=\small] at (3,-1.95) {{$2\,047 = 23 \times 89$}};")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (2.5,-2.45) {\textcolor{otGreenDark}{vert : $M_n = 2^n - 1$ premier} ; \textcolor{otOrange!85!black}{orange : composé}\\\textcolor{otNavy}{$n$ premier écrit en bleu}\\$M_{11}$ est composé alors que $11$ est premier};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f566_mersenne"] = mersenne()
