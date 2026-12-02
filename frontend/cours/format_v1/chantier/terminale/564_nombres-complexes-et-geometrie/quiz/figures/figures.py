# -*- coding: utf-8 -*-
"""Figures du quiz « Nombres complexes et géométrie » (maths expertes, notion 564).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Affixes dans POINTS (recoupées par verif_quiz.py). Grille limitée au rectangle des points ; étiquettes placées
vers l'extérieur de la figure (hors des traits) ; réponses en vert ; énoncé sans réponse.
"""
FIGURES = {}
POINTS = {}

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  grille/.style={otRule!75,line width=0.35pt,step=1},
  poly/.style={otGreenDark,line width=1.2pt,line join=round},
  polyN/.style={otNavy,line width=1pt,line join=round},
  pointille/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otGreenDark,inner sep=1.5pt},
  rot/.style={otOrange!85!black,line width=1pt,-{Stealth[length=2.2mm]}},
}
"""


def ancre(z, centre):
    """Ancre opposée à la direction centre -> z (étiquette vers l'extérieur)."""
    d = z - centre
    if abs(d) < 1e-9:
        return "north west"
    x, y = d.real / abs(d), d.imag / abs(d)
    v = "north" if y < -0.38 else ("south" if y > 0.38 else "")
    h = "east" if x < -0.38 else ("west" if x > 0.38 else "")
    return (f"{v} {h}".strip() or "west").replace("north west", "north west")


def plan(points, polys, unite=0.85, vert=(), extra=(), noms=None, centre=None):
    xs = [z.real for z in points.values()] + [0]
    ys = [z.imag for z in points.values()] + [0]
    x0, x1, y0, y1 = int(min(xs)), int(max(xs) + 0.999), int(min(ys)), int(max(ys) + 0.999)
    T = [rf"\begin{{tikzpicture}}[x={unite}cm,y={unite}cm,line cap=round,line join=round]",
         rf"\draw[grille] ({x0},{y0}) grid ({x1},{y1});",
         rf"\draw[axe] ({x0 - 0.6},0) -- ({x1 + 0.8},0);",
         rf"\draw[axe] (0,{y0 - 0.6}) -- (0,{y1 + 0.8});"]
    for noms_poly, style in polys:
        T.append(rf"\draw[{style}] " + " -- ".join(f"({points[n].real},{points[n].imag})" for n in noms_poly) + " -- cycle;")
    T += list(extra)
    c = centre if centre is not None else sum(points.values()) / len(points)
    for n, z in points.items():
        coul = "otGreenDark" if n in vert else "otNavy"
        T.append(rf"\fill[{coul}] ({z.real},{z.imag}) circle (2.3pt);")
        texte = (noms or {}).get(n, f"${n}$")
        a = ancre(z, c)
        dx = (0.12 if "west" in a else -0.12 if "east" in a else 0)
        dy = (0.12 if "south" in a else -0.12 if "north" in a else 0)
        T.append(rf"\node[lab,text={coul},anchor={a}] at ({z.real + dx},{z.imag + dy}) {{{texte}}};")
    T.append(r"\end{tikzpicture}")
    return "\n".join(T)


# --------------------------------------------------------------- a5 : parallélogramme A(1), B(3 + i), C(2 + 4i), D = a + c − b
A, B, C = 1 + 0j, 3 + 1j, 2 + 4j
D = A + C - B
POINTS["a5"] = {"A": A, "B": B, "C": C, "D": D}
FIGURES["a5_corrige"] = plan(POINTS["a5"], [("ABCD", "poly")], vert={"D"},
                             noms={"D": r"$D(3\mathrm{i})$"})

# --------------------------------------------------------------- b4 : A(1), B(4 + i), C(3i) : (c − a)/(b − a) = i
A, B, C = 1 + 0j, 4 + 1j, 0 + 3j
POINTS["b4"] = {"A": A, "B": B, "C": C}
u, v = (B - A) / abs(B - A), (C - A) / abs(C - A)
s = 0.32
angle_droit = rf"\draw[otGreenDark,line width=0.8pt] ({(A + s * u).real},{(A + s * u).imag}) -- ({(A + s * u + s * v).real},{(A + s * u + s * v).imag}) -- ({(A + s * v).real},{(A + s * v).imag});"
FIGURES["b4_corrige"] = plan(POINTS["b4"], [("ABC", "poly")], extra=[angle_droit],
                             noms={"A": "$A$", "B": "$B$", "C": "$C$"})

# --------------------------------------------------------------- épreuve : rotation de centre Ω(1 + 2i), d'angle −π/2
W = 1 + 2j
A = 3 + 2j
r = lambda z: -1j * (z - W) + W  # noqa: E731
B = r(A)
C = r(B)
D = r(C)
POINTS["ex"] = {"Omega": W, "A": A, "B": B, "C": C, "D": D}
FIGURES["ex_contexte"] = plan({"Ω": W, "A": A}, [], extra=[
    r"\draw[pointille] (1,2) -- (3,2);",
], noms={"Ω": r"$\Omega$"}, centre=complex(2, 0.5))
FIGURES["x5_corrige"] = plan({"A": A, "B": B, "C": C, "D": D, "Ω": W}, [("ABCD", "poly")],
                             vert={"B", "C", "D"}, noms={"Ω": r"$\Omega$"},
                             extra=[r"\draw[pointille] (3,2) -- (-1,2) (1,0) -- (1,4);"], centre=W)
