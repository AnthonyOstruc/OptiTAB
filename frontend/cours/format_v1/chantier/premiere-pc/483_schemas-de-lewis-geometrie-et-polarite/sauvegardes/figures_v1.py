# -*- coding: utf-8 -*-
"""Figures de la notion « Schémas de Lewis, géométrie et polarité » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Schémas de Lewis dessinés à partir de descriptions (atomes, liaisons, doublets non liants, charges, lacunes) ;
géométries en représentation de Cram ; charges partielles δ+ en bleu, δ− en rouge.
"""
from math import cos, sin, radians, hypot

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legB/.style={leg,text=blue!70!black},
  legR/.style={leg,text=red!70!black},
  atome/.style={font=\otRegular\fontsize{12.5}{14}\selectfont,text=otInk,inner sep=0pt},
}
"""

FIGURES = {}
TRAIT = "otInk,line width=0.9pt"


def rayon(sym):
    return 0.27 if len(sym) > 1 else 0.2


def lewis(atomes, liaisons, dx=0.0, dy=0.0, titre=None, ytitre=None):
    """atomes : dict id -> dict(s=symbole, p=(x, y), d=[angles des doublets non liants], e=[angles d'électrons seuls],
    q=(signe, angle), l=angle de lacune) ; liaisons : liste (a, b, ordre) ou (a, b, 1, 'coin'|'hach')."""
    s = ""
    P = {k: (v["p"][0] + dx, v["p"][1] + dy) for k, v in atomes.items()}
    for k, v in atomes.items():
        x, y = P[k]
        s += f"\\node[atome] at ({x:.3f},{y:.3f}) {{{v['s']}}};\n"
        R = rayon(v["s"]) + 0.08
        for a in v.get("d", []):
            cx, cy = x + R * cos(radians(a)), y + R * sin(radians(a))
            tx, ty = -sin(radians(a)) * 0.12, cos(radians(a)) * 0.12
            s += f"\\draw[{TRAIT}] ({cx - tx:.3f},{cy - ty:.3f}) -- ({cx + tx:.3f},{cy + ty:.3f});\n"
        for a in v.get("e", []):
            cx, cy = x + R * cos(radians(a)), y + R * sin(radians(a))
            s += f"\\fill[otInk] ({cx:.3f},{cy:.3f}) circle (0.045);\n"
        if "l" in v:
            a = v["l"]
            cx, cy = x + (R + 0.03) * cos(radians(a)), y + (R + 0.03) * sin(radians(a))
            s += (f"\\draw[otInk,line width=0.7pt,rotate around={{{a - 90}:({cx:.3f},{cy:.3f})}}] "
                  f"({cx - 0.13:.3f},{cy - 0.05:.3f}) rectangle ({cx + 0.13:.3f},{cy + 0.05:.3f});\n")
        if "q" in v:
            sg, a = v["q"]
            Rq = R + 0.2
            cx, cy = x + Rq * cos(radians(a)), y + Rq * sin(radians(a))
            txt = "$+$" if sg == "+" else "$-$"
            s += (f"\\node[draw=otInk,circle,inner sep=0.2pt,minimum size=0.27cm,"
                  f"font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont] at ({cx:.3f},{cy:.3f}) {{{txt}}};\n")
    for li in liaisons:
        a, b, n = li[0], li[1], li[2]
        style = li[3] if len(li) > 3 else None
        (xa, ya), (xb, yb) = P[a], P[b]
        L = hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        ra, rb = rayon(atomes[a]["s"]), rayon(atomes[b]["s"])
        x0, y0 = xa + ux * ra, ya + uy * ra
        x1, y1 = xb - ux * rb, yb - uy * rb
        nx, ny = -uy, ux
        if style == "coin":
            s += (f"\\fill[otInk] ({x0:.3f},{y0:.3f}) -- ({x1 + nx * 0.09:.3f},{y1 + ny * 0.09:.3f}) -- "
                  f"({x1 - nx * 0.09:.3f},{y1 - ny * 0.09:.3f}) -- cycle;\n")
            continue
        if style == "hach":
            for i in range(1, 7):
                t = i / 7
                cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                w = 0.012 + 0.085 * t
                s += f"\\draw[otInk,line width=0.6pt] ({cx - nx * w:.3f},{cy - ny * w:.3f}) -- ({cx + nx * w:.3f},{cy + ny * w:.3f});\n"
            continue
        offs = {1: [0], 2: [-0.055, 0.055], 3: [-0.08, 0, 0.08]}[n]
        for o in offs:
            s += f"\\draw[{TRAIT}] ({x0 + nx * o:.3f},{y0 + ny * o:.3f}) -- ({x1 + nx * o:.3f},{y1 + ny * o:.3f});\n"
    if titre:
        xs = [p[0] for p in P.values()]
        ys = [p[1] for p in P.values()]
        yt = ytitre if ytitre is not None else min(ys) - 0.75
        s += f"\\node[legN,anchor=north] at ({(min(xs) + max(xs)) / 2:.3f},{yt:.3f}) {{{titre}}};\n"
    return s


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


A = lambda s, x, y, **k: dict(s=s, p=(x, y), **k)

# ---------------------------------------------------------------- molécules (schémas plans)
M = {}
M["H2"] = ({"a": A("H", 0, 0), "b": A("H", 0.9, 0)}, [("a", "b", 1)])
M["Cl2"] = ({"a": A("Cl", 0, 0, d=[90, 180, 270]), "b": A("Cl", 1.1, 0, d=[90, 0, 270])}, [("a", "b", 1)])
M["HCl"] = ({"a": A("H", 0, 0), "b": A("Cl", 1.0, 0, d=[90, 0, 270])}, [("a", "b", 1)])
M["N2"] = ({"a": A("N", 0, 0, d=[180]), "b": A("N", 1.0, 0, d=[0])}, [("a", "b", 3)])
M["O2"] = ({"a": A("O", 0, 0, d=[125, 235]), "b": A("O", 1.0, 0, d=[55, 305])}, [("a", "b", 2)])
M["H2O"] = ({"o": A("O", 0, 0, d=[90, 270]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0)},
            [("o", "h1", 1), ("o", "h2", 1)])
M["NH3"] = ({"n": A("N", 0, 0, d=[90]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9)},
            [("n", "h1", 1), ("n", "h2", 1), ("n", "h3", 1)])
M["CH4"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9), "h4": A("H", 0, 0.9)},
            [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "h4", 1)])
M["CO2"] = ({"c": A("C", 0, 0), "o1": A("O", -0.95, 0, d=[125, 235]), "o2": A("O", 0.95, 0, d=[55, 305])},
            [("c", "o1", 2), ("c", "o2", 2)])
M["HCN"] = ({"h": A("H", -0.9, 0), "c": A("C", 0, 0), "n": A("N", 0.95, 0, d=[0])}, [("h", "c", 1), ("c", "n", 3)])
M["H3O+"] = ({"o": A("O", 0, 0, d=[90], q=("+", 38)), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9)},
             [("o", "h1", 1), ("o", "h2", 1), ("o", "h3", 1)])
M["NH4+"] = ({"n": A("N", 0, 0, q=("+", 45)), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9),
              "h4": A("H", 0, 0.9)}, [("n", "h1", 1), ("n", "h2", 1), ("n", "h3", 1), ("n", "h4", 1)])
M["OH-"] = ({"o": A("O", 0, 0, d=[90, 0, 270], q=("-", 40)), "h": A("H", -0.9, 0)}, [("o", "h", 1)])
M["Cl-"] = ({"c": A("Cl", 0, 0, d=[0, 90, 180, 270], q=("-", 45))}, [])
M["Na+"] = ({"n": A("Na", 0, 0, q=("+", 45))}, [])
M["H+"] = ({"h": A("H", 0, 0, l=0, q=("+", 90))}, [])
M["BH3"] = ({"b": A("B", 0, 0, l=90), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9)},
            [("b", "h1", 1), ("b", "h2", 1), ("b", "h3", 1)])
M["CH2O"] = ({"c": A("C", 0, 0), "o": A("O", 0, 0.95, d=[35, 145]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0)},
             [("c", "o", 2), ("c", "h1", 1), ("c", "h2", 1)])
M["CH3OH"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0, 0.9), "h3": A("H", 0, -0.9),
               "o": A("O", 0.95, 0, d=[90, 270]), "h4": A("H", 1.85, 0)},
              [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "o", 1), ("o", "h4", 1)])
M["C2H4"] = ({"c1": A("C", 0, 0), "c2": A("C", 1.0, 0), "h1": A("H", -0.65, 0.65), "h2": A("H", -0.65, -0.65),
              "h3": A("H", 1.65, 0.65), "h4": A("H", 1.65, -0.65)},
             [("c1", "c2", 2), ("c1", "h1", 1), ("c1", "h2", 1), ("c2", "h3", 1), ("c2", "h4", 1)])


def rangee(noms, titres, pas=2.6, yt=-1.35):
    s = ""
    for i, (n, t) in enumerate(zip(noms, titres)):
        at, li = M[n]
        s += lewis(at, li, dx=i * pas, titre=t, ytitre=yt)
    return s


FIGURES["c_lewis"] = tikz(rangee(["H2O", "NH3", "CH4", "CO2"],
                                 [r"eau $\mathrm{H_2O}$", r"ammoniac $\mathrm{NH_3}$", r"méthane $\mathrm{CH_4}$",
                                  r"dioxyde de carbone"], pas=2.9))
FIGURES["c_ions"] = tikz(rangee(["H3O+", "NH4+", "OH-", "H+", "BH3"],
                                [r"$\mathrm{H_3O^+}$", r"$\mathrm{NH_4^+}$", r"$\mathrm{HO^-}$", r"$\mathrm{H^+}$ : lacune",
                                 r"$\mathrm{BH_3}$ : lacune"], pas=2.45))
FIGURES["ex2_cor"] = tikz(rangee(["H2", "Cl2", "HCl", "N2", "O2"],
                                 [r"$\mathrm{H_2}$", r"$\mathrm{Cl_2}$", r"$\mathrm{HCl}$", r"$\mathrm{N_2}$", r"$\mathrm{O_2}$"],
                                 pas=2.3, yt=-0.65))
FIGURES["ex4_cor"] = FIGURES["c_lewis"].replace("dioxyde de carbone", "$\\mathrm{CO_2}$")
FIGURES["ex5_cor"] = tikz(rangee(["H3O+", "NH4+", "OH-", "Cl-", "Na+"],
                                 [r"$\mathrm{H_3O^+}$", r"$\mathrm{NH_4^+}$", r"$\mathrm{HO^-}$", r"$\mathrm{Cl^-}$",
                                  r"$\mathrm{Na^+}$"], pas=2.35))
FIGURES["en3_lewis"] = tikz(rangee(["CH2O", "CH3OH", "C2H4"],
                                   [r"molécule A", r"molécule B", r"molécule C"], pas=3.2))


# ---------------------------------------------------------------- atomes (électrons de valence)
def atomes():
    L = [("H", [], [0]), ("C", [], [0, 90, 180, 270]), ("N", [90], [0, 180, 270]), ("O", [90, 180], [0, 270]),
         ("Cl", [90, 180, 270], [0])]
    s = ""
    for i, (sym, d, e) in enumerate(L):
        s += lewis({"a": A(sym, 0, 0, d=d, e=e)}, [], dx=i * 1.6)
        s += f"\\node[legG,anchor=north] at ({i * 1.6:.2f},-0.6) {{{len(d) * 2 + len(e)} e$^-$}};\n"
    return s


FIGURES["ex1_cor"] = tikz(atomes())


# ---------------------------------------------------------------- tableau périodique (électronégativités)
CHI = [[("H", 1, 2.20)] + [None] * 6,
       [("Li", 3, 0.98), ("Be", 4, 1.57), ("B", 5, 2.04), ("C", 6, 2.55), ("N", 7, 3.04), ("O", 8, 3.44), ("F", 9, 3.98)],
       [("Na", 11, 0.93), ("Mg", 12, 1.31), ("Al", 13, 1.61), ("Si", 14, 1.90), ("P", 15, 2.19), ("S", 16, 2.58),
        ("Cl", 17, 3.16)]]


def tableau(chi=True, z=False):
    c = 1.0
    s = "\\begin{tikzpicture}\n"
    for i, ligne in enumerate(CHI):
        for j, el in enumerate(ligne):
            if el is None:
                continue
            sym, Z, x = el
            X, Y = j * c, -i * c
            t = int(round((x - 0.9) / 3.1 * 70))
            fill = f"red!{t}!white" if chi else "white"
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({X:.2f},{Y:.2f}) rectangle ({X + c:.2f},{Y - c:.2f});\n"
            s += f"\\node[leg] at ({X + c / 2:.2f},{Y - 0.38:.2f}) {{{sym}}};\n"
            if chi:
                s += f"\\node[leg,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({X + c / 2:.2f},{Y - 0.74:.2f}) {{{str(x).replace('.', ',')}}};\n"
            if z:
                s += f"\\node[legG,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,anchor=north west] at ({X + 0.03:.2f},{Y - 0.02:.2f}) {{{Z}}};\n"
    if chi:
        s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (1.2,-3.3) -- (6.8,-3.3);\n"
        s += "\\node[legN,anchor=north] at (4.0,-3.35) {l’électronégativité augmente};\n"
        s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (7.3,-2.9) -- (7.3,-1.1);\n"
        s += "\\node[legN,anchor=west,align=left] at (7.4,-2.0) {elle\\\\augmente};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_electro"] = tableau(chi=True)
FIGURES["en1_tableau"] = tableau(chi=False, z=True)


# ---------------------------------------------------------------- géométries (Cram)
def cram(nom, x0, titre, angle=None):
    s = ""
    if nom == "CH4":
        at = {"c": A("C", 0, 0), "h1": A("H", 0, 1.0), "h2": A("H", -0.95, -0.4), "h3": A("H", 0.45, -0.85),
              "h4": A("H", 0.95, -0.25)}
        li = [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1, "coin"), ("c", "h4", 1, "hach")]
    elif nom == "NH3":
        at = {"n": A("N", 0, 0, d=[90]), "h2": A("H", -0.95, -0.4), "h3": A("H", 0.45, -0.85), "h4": A("H", 0.95, -0.25)}
        li = [("n", "h2", 1), ("n", "h3", 1, "coin"), ("n", "h4", 1, "hach")]
    elif nom == "H2O":
        at = {"o": A("O", 0, 0, d=[60, 120]), "h1": A("H", -0.75, -0.58), "h2": A("H", 0.75, -0.58)}
        li = [("o", "h1", 1), ("o", "h2", 1)]
    elif nom == "CO2":
        at = M["CO2"][0]
        li = M["CO2"][1]
    elif nom == "HCN":
        at, li = M["HCN"]
    s += lewis(at, li, dx=x0, titre=titre, ytitre=-1.35)
    if angle:
        s += f"\\node[legO] at ({x0 + angle[1]:.2f},{angle[2]:.2f}) {{{angle[0]}}};\n"
    return s


FIGURES["c_geometrie"] = tikz(cram("CH4", 0, "tétraédrique", ("$109{,}5$°", -0.75, 0.55)),
                              cram("NH3", 3.0, "pyramidale", ("$107$°", -0.1, -0.95 + 0.0)),
                              cram("H2O", 5.8, "coudée", ("$104{,}5$°", 0.0, -0.95)),
                              cram("CO2", 8.6, "linéaire", ("$180$°", 0.0, 0.55)))
FIGURES["ex6_cor"] = tikz(cram("CH4", 0, "$\\mathrm{CH_4}$ : tétraédrique"), cram("NH3", 3.0, "$\\mathrm{NH_3}$ : pyramidale"),
                          cram("H2O", 5.8, "$\\mathrm{H_2O}$ : coudée"), cram("HCN", 8.7, "$\\mathrm{HCN}$ : linéaire"))
