# -*- coding: utf-8 -*-
"""Figures de la notion 564 « Nombres complexes et géométrie » (option maths expertes).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]

Les figures du cours et des exercices repris de la notion 102 (959, 962, 963, 1133) sont celles de
chantier/terminale/102_nombres-complexes/figures/figures.py, reprises telles quelles (même style).
Les figures nouvelles (préfixe f564_) sont définies ici ; toutes les coordonnées sont calculées.
"""
import importlib.util
import math
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "102_nombres-complexes" / "figures" / "figures.py"
_spec = importlib.util.spec_from_file_location("figures_102", _SRC)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

PREAMBULE_EXTRA = _m.PREAMBULE_EXTRA
repere, FIN = _m.repere, _m.FIN
REPRISES = ["c_affixe", "c_lieux", "c_quotient",
            "ds_points", "ds_construction", "lieux_e1", "lieux_e2", "lieux_e3", "lieux_e5",
            "angles_abc", "angles_abm", "transfo_cercle_med", "transfo_parallelogramme"]
FIGURES = {nom: _m.FIGURES[nom] for nom in REPRISES}


def f(v):
    return f"{v:.4f}"


def pt(z, nom, anc, coul="otNavy"):
    return (rf"\pz[{coul}]{{{f(z.real)},{f(z.imag)}}}" + "\n"
            + rf"\node[lab,text={coul},anchor={anc}] at ({f(z.real)},{f(z.imag)}) {{{nom}}};" + "\n")


# ------------------------------------------------ cours : rotation et homothétie
def f564_transfo():
    s = r"\begin{tikzpicture}[x=1cm,y=1cm,line cap=round,line join=round]" + "\n"
    O, M = complex(0, 0), complex(2.2, 0.4)
    Mp = O + (M - O) * complex(math.cos(math.pi / 3), math.sin(math.pi / 3))
    s += rf"\draw[otNavy,line width=0.9pt] (0,0) -- ({f(M.real)},{f(M.imag)});" + "\n"
    s += rf"\draw[otGreenDark,line width=0.9pt] (0,0) -- ({f(Mp.real)},{f(Mp.imag)});" + "\n"
    a0 = math.degrees(math.atan2(M.imag, M.real))
    s += rf"\draw[ang] ({f(a0)}:0.7) arc ({f(a0)}:{f(a0 + 60)}:0.7);" + "\n"
    s += rf"\node[lab,text=otOrange!80!black,anchor=west] at ({f(a0 + 30)}:0.75) {{$\theta$}};" + "\n"
    s += pt(O, r"$\Omega$", "north east") + pt(M, "$M$", "west") + pt(Mp, "$M'$", "south", "otGreenDark")
    s += r"\node[lab,text=otInk,anchor=north] at (1.1,-0.55) {rotation : $\Omega M' = \Omega M$};" + "\n"
    # homothétie de rapport 2
    s += r"\begin{scope}[xshift=4.6cm]" + "\n"
    W, N = complex(0, 0.2), complex(1.1, 0.75)
    Np = W + 2 * (N - W)
    s += rf"\draw[otGreenDark,line width=0.9pt] ({f(W.real)},{f(W.imag)}) -- ({f(Np.real)},{f(Np.imag)});" + "\n"
    s += rf"\draw[otNavy,line width=1.3pt] ({f(W.real)},{f(W.imag)}) -- ({f(N.real)},{f(N.imag)});" + "\n"
    s += pt(W, r"$\Omega$", "north east") + pt(N, "$M$", "south east") + pt(Np, "$M'$", "south east", "otGreenDark")
    s += r"\node[lab,text=otInk,anchor=north] at (1.2,-0.55) {homothétie : $\Omega M' = 2\,\Omega M$};" + "\n"
    s += r"\end{scope}" + "\n"
    return s + FIN


FIGURES["f564_transfo"] = f564_transfo()

# ------------------------------------------------ nouveau-1 : triangle rectangle isocèle et alignement
A, B, C, D = complex(2, 1), complex(5, 2), complex(1, 4), complex(8, 3)
s = repere(-0.5, 8.8, -0.5, 4.8, 0.62, grille=(-0.4, -0.4, 8.6, 4.6),
           tx=((2, "2", None), (5, "5", None), (8, "8", None)), ty=((1, "1", None), (4, "4", None)))
s += rf"\fill[otGreen!16] ({f(A.real)},{f(A.imag)}) -- ({f(B.real)},{f(B.imag)}) -- ({f(C.real)},{f(C.imag)}) -- cycle;" + "\n"
s += rf"\draw[otNavy,line width=1pt] ({f(A.real)},{f(A.imag)}) -- ({f(B.real)},{f(B.imag)}) -- ({f(C.real)},{f(C.imag)}) -- cycle;" + "\n"
s += rf"\draw[otOrange,line width=0.9pt,dash pattern=on 3pt off 2pt] ({f(B.real)},{f(B.imag)}) -- ({f(D.real)},{f(D.imag)});" + "\n"
u, v = (B - A) / abs(B - A) * 0.3, (C - A) / abs(C - A) * 0.3
s += rf"\draw[otGreenDark,line width=0.7pt] ({f((A + u).real)},{f((A + u).imag)}) -- ({f((A + u + v).real)},{f((A + u + v).imag)}) -- ({f((A + v).real)},{f((A + v).imag)});" + "\n"
s += pt(A, "$A$", "north") + pt(B, "$B$", "north west") + pt(C, "$C$", "south") + pt(D, "$D$", "south", "otOrange!90!black")
FIGURES["f564_triangle"] = s + FIN

# ------------------------------------------------ nouveau-2 : rotation de centre Ω(1 + i), angle π/2
Om, A2 = complex(1, 1), complex(3, 1)
A2p = complex(1, 3)
s = repere(-1.6, 3.8, -0.6, 3.8, 0.85, grille=(-1.5, -0.5, 3.6, 3.6),
           tx=((1, "1", None),), ty=((1, "1", None), (3, "3", None)))
s += rf"\draw[otNavy,line width=0.9pt] ({f(Om.real)},{f(Om.imag)}) -- ({f(A2.real)},{f(A2.imag)});" + "\n"
s += rf"\draw[otGreenDark,line width=0.9pt] ({f(Om.real)},{f(Om.imag)}) -- ({f(A2p.real)},{f(A2p.imag)});" + "\n"
s += r"\draw[ang] (1.6,1) arc (0:90:0.6);" + "\n"
s += r"\node[lab,text=otOrange!80!black,anchor=south west] at (1.45,1.45) {$\frac{\pi}{2}$};" + "\n"
s += rf"\draw[pointille] (0,0) circle (1);" + "\n"
s += rf"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (2,0) circle (1);" + "\n"
s += pt(Om, r"$\Omega$", "north east") + pt(A2, "$A$", "west") + pt(A2p, "$A'$", "west", "otGreenDark")
s += rf"\pz[otGreenDark]{{2,0}}" + "\n" + r"\node[lab,text=otGreenDark,anchor=south] at (2,0.1) {$r(O)$};" + "\n"
FIGURES["f564_rotation"] = s + FIN

# ------------------------------------------------ nouveau-3 : Z réel (droite AB) ou imaginaire pur (cercle de diamètre AB)
s = repere(-2.5, 1.6, -0.9, 3.0, 1.6, grille=(-2.4, -0.8, 1.5, 2.8), tx=((1, "1", None),), ty=((2, "2", "west"),))
s += r"\draw[otNavy,line width=1.1pt] (-1.45,-0.9) -- (0.45,2.9);" + "\n"
s += rf"\draw[otGreenDark,line width=1.1pt] (-0.5,1) circle ({f(math.sqrt(5) / 2)});" + "\n"
s += r"\pz{0,2}" + "\n" + r"\node[lab,text=otNavy,anchor=west] at (0.08,2.0) {$A$};" + "\n"
s += r"\pzv[otNavy]{-1,0}" + "\n" + r"\node[lab,text=otNavy,anchor=north west] at (-0.97,-0.1) {$B$};" + "\n"
s += r"\pz[otGreenDark]{-1,2}" + "\n" + r"\node[lab,text=otGreenDark,anchor=south east] at (-1.03,2.03) {$M$};" + "\n"
s += r"\node[lab,text=otNavy,anchor=west] at (0.62,2.6) {$\mathcal{E}_1$};" + "\n"
s += r"\node[lab,text=otGreenDark,anchor=east] at (-1.65,1.6) {$\mathcal{E}_2$};" + "\n"
FIGURES["f564_zreel"] = s + FIN

# ------------------------------------------------ nouveau-4 : homothétie de centre Ω(1 + i), rapport 2 ; cercle (2 + i, 1) → (3 + i, 2)
s = repere(-0.6, 5.6, -1.4, 3.6, 0.72, grille=(-0.5, -1.3, 5.4, 3.4),
           tx=((2, "2", None), (5, "5", None)), ty=((3, "3", None),))
s += r"\draw[otNavy,line width=1pt] (2,1) circle (1);" + "\n"
s += r"\draw[otGreenDark,line width=1.1pt] (3,1) circle (2);" + "\n"
s += r"\draw[pointille] (1,1) -- (3,1);" + "\n"
s += r"\pz{1,1} \node[lab,text=otNavy,anchor=east] at (0.93,1.0) {$\Omega$};" + "\n"
s += r"\pz{2,1} \node[lab,text=otNavy,anchor=south] at (2,1.05) {$C$};" + "\n"
s += r"\pz[otGreenDark]{3,1} \node[lab,text=otGreenDark,anchor=south west] at (3.05,1.05) {$C'$};" + "\n"
s += r"\node[lab,text=otNavy,anchor=south] at (2,2.05) {$\mathcal{C}$};" + "\n"
s += r"\node[lab,text=otGreenDark,anchor=west] at (4.45,2.4) {$g(\mathcal{C})$};" + "\n"
FIGURES["f564_homothetie"] = s + FIN

# ------------------------------------------------ nouveau-5 : carré ABCD, A(1 + i), B(4 + 2i), C(3 + 5i), D(4i)
A5, B5, C5, D5 = complex(1, 1), complex(4, 2), complex(3, 5), complex(0, 4)
W5 = (A5 + C5) / 2
s = repere(-0.6, 5.0, -0.6, 5.6, 0.7, grille=(-0.5, -0.5, 4.8, 5.4),
           tx=((1, "1", None), (3, "3", None), (4, "4", None)), ty=((1, "1", None), (4, "4", "west"), (5, "5", None)))
cyc = " -- ".join(f"({f(z.real)},{f(z.imag)})" for z in (A5, B5, C5, D5))
s += rf"\fill[otGreen!14] {cyc} -- cycle;" + "\n"
s += rf"\draw[otNavy,line width=1.1pt] {cyc} -- cycle;" + "\n"
s += rf"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] ({f(A5.real)},{f(A5.imag)}) -- ({f(C5.real)},{f(C5.imag)});" + "\n"
s += rf"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] ({f(B5.real)},{f(B5.imag)}) -- ({f(D5.real)},{f(D5.imag)});" + "\n"
s += pt(A5, "$A$", "north") + pt(B5, "$B$", "west") + pt(C5, "$C$", "south") + pt(D5, "$D$", "east")
s += rf"\pz[otGreenDark]{{{f(W5.real)},{f(W5.imag)}}}" + "\n" + rf"\node[lab,text=otGreenDark,anchor=south] at ({f(W5.real - 0.11)},{f(W5.imag + 0.33)}) {{$\Omega$}};" + "\n"
FIGURES["f564_carre"] = s + FIN

# ------------------------------------------------ nouveau-6 : cercle de centre O et de rayon 2, carré ABDC
s = repere(-2.9, 3.1, -2.8, 2.9, 0.85, grille=(-2.5, -2.5, 2.5, 2.5), tx=((-2, "-2", "north east"), (2, "2", "north west")), ty=((2, "2", "south east"), (-2, "-2", "north east")))
s += r"\draw[otMuted,line width=0.7pt] (0,0) circle (2);" + "\n"
s += r"\fill[otGreen!14] (2,0) -- (0,2) -- (-2,0) -- (0,-2) -- cycle;" + "\n"
s += r"\draw[otNavy,line width=1.1pt] (2,0) -- (0,2) -- (-2,0) -- (0,-2) -- cycle;" + "\n"
s += r"\draw[otOrange,line width=0.9pt,dash pattern=on 3pt off 2pt] (-2.4,-2.4) -- (2.6,2.6);" + "\n"
s += r"\pz{2,0} \node[lab,text=otNavy,anchor=south west] at (2.03,0.03) {$A$};" + "\n"
s += r"\pz{0,2} \node[lab,text=otNavy,anchor=south west] at (0.05,2.03) {$B$};" + "\n"
s += r"\pz{0,-2} \node[lab,text=otNavy,anchor=north west] at (0.05,-2.03) {$C$};" + "\n"
s += r"\pz[otGreenDark]{-2,0} \node[lab,text=otGreenDark,anchor=south east] at (-2.03,0.03) {$D$};" + "\n"
s += r"\node[lab,text=otOrange!80!black,anchor=east] at (1.6,2.6) {$y = x$};" + "\n"
FIGURES["f564_cercle_carre"] = s + FIN
