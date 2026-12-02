# -*- coding: utf-8 -*-
"""Figures du quiz « Nombres premiers et petit théorème de Fermat » (maths expertes, notion 566).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Valeurs calculées ici (POINTS, recoupées par verif_quiz.py) ; réponses en vert ; aucun texte sur un trait.
"""
FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\colorlet{otGreenTint}{otGreen!18}
\tikzset{
  caseB/.style={draw=otMuted,fill=white,line width=0.6pt},
  caseO/.style={draw=otMuted,fill=otRule!45,line width=0.6pt},
  caseV/.style={draw=otGreenDark,fill=otGreenTint,line width=0.9pt},
  nombre/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  nombreV/.style={font=\otMedium\fontsize{9.5}{11}\selectfont,text=otGreenDark,inner sep=1pt},
  entete/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,inner sep=1pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  legende/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.5pt},
  boite/.style={draw=otNavy,fill=otNavy!7,line width=0.8pt,rounded corners=1.5mm,minimum width=13mm,minimum height=8mm,
    font=\otMedium\fontsize{10}{12}\selectfont,text=otInk},
  boiteV/.style={boite,draw=otGreenDark,fill=otGreenTint,text=otGreenDark},
  fleche/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  code/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otGreenDark,inner sep=1pt},
}
"""


def table(titres, lignes, verts, larg_titre, larg, legendes=()):
    T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
    h = 0.62
    for r, (titre, vals) in enumerate(zip(titres, lignes)):
        y = -r * h
        T.append(rf"\draw[caseO] (0,{y}) rectangle ({larg_titre},{y + h});")
        T.append(rf"\node[entete] at ({larg_titre / 2},{y + h / 2}) {{{titre}}};")
        for j, v in enumerate(vals):
            x0 = larg_titre + j * larg
            st, tx = ("caseV", "nombreV") if j in verts else ("caseB", "nombre")
            T.append(rf"\draw[{st}] ({x0},{y}) rectangle ({x0 + larg},{y + h});")
            T.append(rf"\node[{tx}] at ({x0 + larg / 2},{y + h / 2}) {{{v}}};")
    y = -(len(lignes) - 1) * h
    for k, (texte, style) in enumerate(legendes):
        T.append(rf"\node[{style},anchor=north west] at (0,{y - 0.14 - 0.45 * k}) {{{texte}}};")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


# --------------------------------------------------------------- a3 : divisions successives de 252
n, d, echelle = 252, 2, []
while n > 1:
    while n % d == 0:
        echelle.append((n, d))
        n //= d
    d += 1
POINTS["a3"] = echelle
T = [r"\begin{tikzpicture}[x=10mm,y=10mm]"]
y = 0
for n_, p in echelle:
    T.append(rf"\node[nombre,anchor=east] at (0.9,{y}) {{${n_}$}};")
    T.append(rf"\node[nombreV,anchor=west] at (1.25,{y}) {{${p}$}};")
    y -= 0.55
T.append(rf"\node[nombre,anchor=east] at (0.9,{y}) {{$1$}};")
T.append(rf"\draw[otMuted,line width=0.7pt] (1.08,0.3) -- (1.08,{y - 0.25});")
T.append(rf"\node[legendeV,anchor=west] at (2.0,{y / 2}) {{$252 = 2^2 \times 3^2 \times 7$}};")
T.append(rf"\node[legendeV,anchor=west] at (2.0,{y / 2 - 0.55}) {{$(2 + 1)(2 + 1)(1 + 1) = 18$ diviseurs}};")
T.append(r"\end{tikzpicture}")
FIGURES["a3_corrige"] = "\n".join(T)

# --------------------------------------------------------------- b3 : restes de 3^k modulo 11
restes = [pow(3, k, 11) for k in range(1, 11)]
POINTS["b3"] = restes
FIGURES["b3_corrige"] = table([r"$k$", r"reste de $3^k$ mod $11$"], [[str(k) for k in range(1, 11)], [str(v) for v in restes]],
                              verts={4, 9}, larg_titre=3.1, larg=0.57,
                              legendes=[(r"$3^5 \equiv 1$ et $3^{10} \equiv 1$ (Fermat) ; $3^{2026} = (3^{10})^{202} \times 3^6 \equiv 3$", "legendeV")])

# --------------------------------------------------------------- c4 : RSA avec n = 55, e = 3, d = 27 : m = 2 -> c = 8 -> 2
n_rsa, e, dd, m = 55, 3, 27, 2
c = pow(m, e, n_rsa)
POINTS["rsa"] = (n_rsa, e, dd, m, c)
FIGURES["c4_corrige"] = "\n".join([
    r"\begin{tikzpicture}[x=10mm,y=10mm]",
    rf"\node[boite] (m) at (0,0) {{$m = {m}$}};",
    rf"\node[boiteV] (c) at (3.6,0) {{$c = {c}$}};",
    rf"\node[boiteV] (m2) at (7.2,0) {{$m = {pow(c, dd, n_rsa)}$}};",
    r"\draw[fleche] (m.east) -- (c.west);",
    r"\draw[fleche] (c.east) -- (m2.west);",
    rf"\node[code,anchor=south] at (1.8,0.5) {{pow(2, 3, 55)}};",
    rf"\node[code,anchor=south] at (5.4,0.5) {{pow(8, 27, 55)}};",
    r"\node[legende,anchor=north] at (1.8,-0.5) {chiffrer : $e = 3$};",
    r"\node[legende,anchor=north] at (5.4,-0.5) {déchiffrer : $d = 27$};",
    r"\node[legendeV,anchor=north west] at (-0.65,-1.05) {$n = 5 \times 11 = 55$ ; $3 \times 27 = 81 \equiv 1 \pmod{40}$};",
    r"\end{tikzpicture}",
])

# --------------------------------------------------------------- épreuve : nombres premiers p tels que p − 1 divise 12
premiers = [2, 3, 5, 7, 11, 13]
divise = [12 % (p - 1) == 0 for p in premiers]
POINTS["ex"] = list(zip(premiers, divise))
FIGURES["x5_corrige"] = table([r"$p$ premier", r"$p - 1$", r"$p - 1$ divise $12$ ?"],
                              [[str(p) for p in premiers], [str(p - 1) for p in premiers], ["oui" if d_ else "non" for d_ in divise]],
                              verts={j for j, d_ in enumerate(divise) if d_}, larg_titre=3.2, larg=0.82,
                              legendes=[(r"$2730 = 2 \times 3 \times 5 \times 7 \times 13$ : $11$ ne convient pas", "legendeV")])
