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
M["O2"] = ({"a": A("O", 0, 0, d=[90, 270]), "b": A("O", 1.0, 0, d=[90, 270])}, [("a", "b", 2)])
M["H2O"] = ({"o": A("O", 0, 0, d=[90, 270]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0)},
            [("o", "h1", 1), ("o", "h2", 1)])
M["NH3"] = ({"n": A("N", 0, 0, d=[90]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9)},
            [("n", "h1", 1), ("n", "h2", 1), ("n", "h3", 1)])
M["CH4"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0), "h3": A("H", 0, -0.9), "h4": A("H", 0, 0.9)},
            [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "h4", 1)])
M["CO2"] = ({"c": A("C", 0, 0), "o1": A("O", -0.95, 0, d=[90, 270]), "o2": A("O", 0.95, 0, d=[90, 270])},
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
M["CH2O"] = ({"c": A("C", 0, 0), "o": A("O", 0, 0.95, d=[0, 180]), "h1": A("H", -0.9, 0), "h2": A("H", 0.9, 0)},
             [("c", "o", 2), ("c", "h1", 1), ("c", "h2", 1)])
M["CH3OH"] = ({"c": A("C", 0, 0), "h1": A("H", -0.9, 0), "h2": A("H", 0, 0.9), "h3": A("H", 0, -0.9),
               "o": A("O", 0.95, 0, d=[90, 270]), "h4": A("H", 1.85, 0)},
              [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "o", 1), ("o", "h4", 1)])
M["C2H4"] = ({"c1": A("C", 0, 0), "c2": A("C", 1.0, 0), "h1": A("H", -0.65, 0.65), "h2": A("H", -0.65, -0.65),
              "h3": A("H", 1.65, 0.65), "h4": A("H", 1.65, -0.65)},
             [("c1", "c2", 2), ("c1", "h1", 1), ("c1", "h2", 1), ("c2", "h3", 1), ("c2", "h4", 1)])


def grille(noms, titres, ncol, px=2.7, py=2.6, yt=None):
    """Molécules en grille ; légendes alignées par rangée, sous la molécule la plus basse de la rangée."""
    s = ""
    rangs = {}
    for k, n in enumerate(noms):
        r = k // ncol
        bas = min(v["p"][1] for v in M[n][0].values())
        rangs[r] = min(rangs.get(r, 0.0), bas)
    for k, (n, t) in enumerate(zip(noms, titres)):
        at, li = M[n]
        r, c = divmod(k, ncol)
        ytit = (yt if yt is not None else rangs[r] - 0.4) - r * py
        s += lewis(at, li, dx=c * px, dy=-r * py, titre=t, ytitre=ytit)
    return s


FIGURES["c_lewis"] = tikz(grille(["H2O", "NH3", "CH4", "CO2"],
                                 [r"eau $\mathrm{H_2O}$", r"ammoniac $\mathrm{NH_3}$", r"méthane $\mathrm{CH_4}$",
                                  r"dioxyde de carbone $\mathrm{CO_2}$"], 2, px=3.6, py=2.9))
FIGURES["c_ions"] = tikz(grille(["H3O+", "NH4+", "OH-", "H+", "BH3"],
                                [r"ion oxonium\\$\mathrm{H_3O^+}$", r"ion ammonium\\$\mathrm{NH_4^+}$", r"ion hydroxyde\\$\mathrm{HO^-}$",
                                 r"$\mathrm{H^+}$ :\\une lacune", r"$\mathrm{BH_3}$ :\\une lacune"], 3, px=3.4, py=3.0))
FIGURES["ex2_cor"] = tikz(grille(["H2", "Cl2", "HCl", "N2", "O2"],
                                 [r"$\mathrm{H_2}$", r"$\mathrm{Cl_2}$", r"$\mathrm{HCl}$", r"$\mathrm{N_2}$", r"$\mathrm{O_2}$"],
                                 3, px=2.7, py=1.6, yt=-0.65))
FIGURES["ex4_cor"] = tikz(grille(["H2O", "NH3", "CH4", "CO2"],
                                 [r"$\mathrm{H_2O}$", r"$\mathrm{NH_3}$", r"$\mathrm{CH_4}$", r"$\mathrm{CO_2}$"], 2, px=3.2, py=2.9))
FIGURES["ex5_cor"] = tikz(grille(["H3O+", "NH4+", "OH-", "Cl-", "Na+"],
                                 [r"$\mathrm{H_3O^+}$", r"$\mathrm{NH_4^+}$", r"$\mathrm{HO^-}$", r"$\mathrm{Cl^-}$",
                                  r"$\mathrm{Na^+}$"], 3, px=2.9, py=2.9))
FIGURES["en3_lewis"] = tikz(grille(["CH2O", "CH3OH", "C2H4"],
                                   [r"molécule A", r"molécule B", r"molécule C"], 3, px=3.2))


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
            t = int(round((x - 0.9) / 3.1 * 24))
            fill = f"red!{t}!white" if chi else "white"
            s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({X:.2f},{Y:.2f}) rectangle ({X + c:.2f},{Y - c:.2f});\n"
            s += f"\\node[leg] at ({X + c / 2:.2f},{Y - 0.38:.2f}) {{{sym}}};\n"
            if chi:
                s += f"\\node[leg,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({X + c / 2:.2f},{Y - 0.74:.2f}) {{{f'{x:.2f}'.replace('.', ',')}}};\n"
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
        at = {"o": A("O", 0, 0, d=[30, 150]), "h1": A("H", -0.75, -0.58), "h2": A("H", 0.75, -0.58)}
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


def cram2(liste):
    s = ""
    for k, (nom, titre, ang) in enumerate(liste):
        r, c = divmod(k, 2)
        bloc = cram(nom, c * 3.4, titre, ang)
        s += "\\begin{scope}[yshift=%.2fcm]\n" % (-r * 3.0) + bloc + "\\end{scope}\n"
    return s


FIGURES["c_geometrie"] = tikz(cram2([("CH4", "méthane :\\\\tétraédrique", ("$109{,}5$°", -0.75, 0.55)),
                                     ("NH3", "ammoniac :\\\\pyramidale", ("$107$°", -0.85, -0.85)),
                                     ("H2O", "eau :\\\\coudée", ("$104{,}5$°", 0.0, -0.95)),
                                     ("CO2", "dioxyde de carbone :\\\\linéaire", ("$180$°", 0.0, 0.55))]))
FIGURES["ex6_cor"] = tikz(cram2([("CH4", "$\\mathrm{CH_4}$ : tétraédrique", None), ("NH3", "$\\mathrm{NH_3}$ : pyramidale", None),
                                 ("H2O", "$\\mathrm{H_2O}$ : coudée", None), ("HCN", "$\\mathrm{HCN}$ : linéaire", None)]))


# ---------------------------------------------------------------- polarité : charges partielles et barycentres
def dpl(x, y, txt, signe, ancre="south"):
    st = "legB" if signe == "+" else "legR"
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{txt}}};\n"


def G(x, y, signe, ancre):
    coul = "blue!70!black" if signe == "+" else "red!70!black"
    s = (f"\\draw[{coul},line width=0.9pt] ({x - 0.08:.3f},{y - 0.08:.3f}) -- ({x + 0.08:.3f},{y + 0.08:.3f}) "
         f"({x - 0.08:.3f},{y + 0.08:.3f}) -- ({x + 0.08:.3f},{y - 0.08:.3f});\n")
    s += (f"\\node[leg,text={coul},anchor={ancre},font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] "
          f"at ({x:.3f},{y:.3f}) {{$G_{signe}$}};\n")
    return s


def pol_HCl(x0=0, y0=0):
    s = lewis({"h": A("H", 0, 0), "c": A("Cl", 1.1, 0, d=[90, 0, 270])}, [("h", "c", 1)], dx=x0, dy=y0)
    s += dpl(x0, y0 + 0.25, "$\\delta+$", "+") + dpl(x0 + 1.1, y0 + 0.42, "$\\delta-$", "-")
    return s


def pol_H2O(x0=0, y0=0, bary=True, delta=True):
    s = lewis({"o": A("O", 0, 0), "h1": A("H", -0.75, -0.58), "h2": A("H", 0.75, -0.58)},
              [("o", "h1", 1), ("o", "h2", 1)], dx=x0, dy=y0)
    if delta:
        s += dpl(x0, y0 + 0.22, "$2\\delta-$", "-")
        s += dpl(x0 - 0.75, y0 - 0.8, "$\\delta+$", "+", "north") + dpl(x0 + 0.75, y0 - 0.8, "$\\delta+$", "+", "north")
    if bary:
        s += G(x0, y0 - 0.58, "+", "north")
        s += (f"\\node[legR,anchor=west,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] "
              f"at ({x0 + 0.28:.3f},{y0 + 0.05:.3f}) {{$G_-$ en O}};\n")
    return s


def pol_CO2(x0=0, y0=0, bary=True, delta=True):
    s = lewis({"o1": A("O", -1.0, 0), "c": A("C", 0, 0), "o2": A("O", 1.0, 0)}, [("o1", "c", 2), ("c", "o2", 2)],
              dx=x0, dy=y0)
    if delta:
        s += dpl(x0 - 1.0, y0 + 0.22, "$\\delta-$", "-") + dpl(x0 + 1.0, y0 + 0.22, "$\\delta-$", "-")
        s += dpl(x0, y0 + 0.22, "$2\\delta+$", "+")
    if bary:
        s += f"\\node[legV,anchor=north] at ({x0:.3f},{y0 - 0.3:.3f}) {{$G_+$ et $G_-$ en C}};\n"
    return s


FIGURES["c_polarite"] = tikz(
    pol_HCl(0, 0), "\\node[legN,anchor=north] at (0.55,-1.15) {liaison polarisée};\n",
    pol_H2O(3.4, 0.2), "\\node[legN,anchor=north,align=center] at (3.4,-1.15) {$\\mathrm{H_2O}$ polaire :\\\\$G_+$ et $G_-$ distincts};\n",
    pol_CO2(6.9, 0), "\\node[legN,anchor=north,align=center] at (6.9,-1.15) {$\\mathrm{CO_2}$ apolaire :\\\\$G_+$ et $G_-$ confondus};\n")


def liaison_pol(a, b, chi_a, chi_b, x0, y0):
    at = {"a": A(a, 0, 0), "b": A(b, 1.1, 0)}
    s = lewis(at, [("a", "b", 1)], dx=x0, dy=y0)
    d = round(abs(chi_a - chi_b), 2)
    dd = f"{d:.2f}".replace(".", "{,}")
    if d >= 0.4:
        pa, pb = ("+", "-") if chi_a < chi_b else ("-", "+")
        s += dpl(x0, y0 + 0.25, f"$\\delta{pa}$", pa) + dpl(x0 + 1.1, y0 + 0.25, f"$\\delta{pb}$", pb)
        txt = f"$\\Delta\\chi = {dd}$ : polarisée"
    else:
        txt = f"$\\Delta\\chi = {dd}$ : non polarisée"
    s += f"\\node[leg,anchor=north] at ({x0 + 0.55:.3f},{y0 - 0.32:.3f}) {{{txt}}};\n"
    return s


FIGURES["ex7_cor"] = tikz(liaison_pol("O", "H", 3.44, 2.20, 0, 0), liaison_pol("C", "H", 2.55, 2.20, 3.8, 0),
                          liaison_pol("C", "Cl", 2.55, 3.16, 0, -1.6), liaison_pol("N", "H", 3.04, 2.20, 3.8, -1.6),
                          liaison_pol("C", "C", 2.55, 2.55, 1.9, -3.2))


def ex8_cor():
    L = [("O–H", 1.24), ("C–O", 0.89), ("N–H", 0.84), ("C–Cl", 0.61), ("C–H", 0.35), ("C–C", 0.0)]
    s = "\\begin{tikzpicture}\n"
    k = 2.0
    for i, (nom, d) in enumerate(L):
        y = -0.55 * i
        coul = "otNavy" if d >= 0.4 else "otInk!30"
        if d > 0:
            s += f"\\fill[{coul}] (0,{y - 0.18:.2f}) rectangle ({d * k:.3f},{y + 0.18:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        dd = f"{d:.2f}".replace(".", "{,}")
        s += f"\\node[leg,anchor=west] at ({d * k + 0.08:.3f},{y:.2f}) {{${dd}$}};\n"
    s += (f"\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] ({0.4 * k:.2f},0.45) -- "
          f"({0.4 * k:.2f},{-0.55 * 5 - 0.35:.2f});\n")
    s += f"\\node[legO,anchor=south] at ({0.4 * k:.2f},0.45) {{seuil $0{{,}}4$}};\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0,0.3) -- (0,-3.1);\n"
    s += "\\node[legG,anchor=north] at (1.6,-3.15) {différence d’électronégativité $\\Delta\\chi$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = ex8_cor()


def cram_mol(nom, x0, y0, delta=False, bary=False):
    """Molécules en Cram (doublets non liants non représentés)."""
    s = ""
    if nom == "NH3":
        at = {"n": A("N", 0, 0), "h2": A("H", -0.95, -0.4), "h3": A("H", 0.45, -0.85), "h4": A("H", 0.95, -0.25)}
        li = [("n", "h2", 1), ("n", "h3", 1, "coin"), ("n", "h4", 1, "hach")]
        s += lewis(at, li, dx=x0, dy=y0)
        if delta:
            s += dpl(x0, y0 + 0.22, "$3\\delta-$", "-")
            s += dpl(x0 - 1.15, y0 - 0.4, "$\\delta+$", "+", "east")
            s += dpl(x0 + 0.45, y0 - 1.07, "$\\delta+$", "+", "north")
            s += dpl(x0 + 1.15, y0 - 0.25, "$\\delta+$", "+", "west")
        if bary:
            s += G(x0 - 0.15, y0 - 0.62, "+", "east")
            s += f"\\node[legV,anchor=north] at ({x0:.2f},{y0 - 1.5:.2f}) {{$G_+$ et $G_-$ distincts}};\n"
    elif nom == "CH4":
        at = {"c": A("C", 0, 0), "h1": A("H", 0, 1.0), "h2": A("H", -0.95, -0.4), "h3": A("H", 0.45, -0.85),
              "h4": A("H", 0.95, -0.25)}
        li = [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1, "coin"), ("c", "h4", 1, "hach")]
        s += lewis(at, li, dx=x0, dy=y0)
        if bary:
            s += f"\\node[legV,anchor=north] at ({x0:.2f},{y0 - 1.5:.2f}) {{aucune liaison polarisée}};\n"
    elif nom in ("CH2Cl2", "CCl4"):
        X = "Cl" if nom == "CCl4" else "H"
        at = {"c": A("C", 0, 0), "a1": A(X, 0, 1.05), "a2": A("Cl", -1.05, -0.4), "a3": A("Cl", 0.5, -0.9),
              "a4": A(X, 1.05, -0.25)}
        li = [("c", "a1", 1), ("c", "a2", 1), ("c", "a3", 1, "coin"), ("c", "a4", 1, "hach")]
        s += lewis(at, li, dx=x0, dy=y0)
        if delta:
            n = 4 if nom == "CCl4" else 2
            s += dpl(x0 + 0.3, y0 + 0.3, f"${n}\\delta+$", "+", "west")
            pos = [(-1.05, -0.4), (0.5, -0.9)] + ([(0, 1.05), (1.05, -0.25)] if nom == "CCl4" else [])
            for (cx, cy) in pos:
                if cy > 0.5:
                    s += dpl(x0 + cx + 0.3, y0 + cy, "$\\delta-$", "-", "west")
                else:
                    s += dpl(x0 + cx, y0 + cy - 0.26, "$\\delta-$", "-", "north")
        if bary:
            if nom == "CCl4":
                s += f"\\node[legV,anchor=north] at ({x0:.2f},{y0 - 1.6:.2f}) {{$G_+$ et $G_-$ confondus en C}};\n"
            else:
                s += G(x0 - 0.275, y0 - 0.65, "-", "north")
                s += f"\\node[legV,anchor=north] at ({x0:.2f},{y0 - 1.6:.2f}) {{$G_+$ en C, $G_-$ entre les Cl}};\n"
    return s


FIGURES["en9_geom"] = tikz(pol_H2O(0, 0, bary=False, delta=False), "\\node[legN,anchor=north] at (0,-1.1) {eau};\n",
                           pol_CO2(3.4, 0, bary=False, delta=False), "\\node[legN,anchor=north] at (3.4,-1.1) {dioxyde de carbone};\n",
                           cram_mol("NH3", 0, -3.0), "\\node[legN,anchor=north] at (0,-4.1) {ammoniac};\n",
                           cram_mol("CH4", 3.4, -3.0), "\\node[legN,anchor=north] at (3.4,-4.1) {méthane};\n")
FIGURES["ex9_cor"] = tikz(pol_H2O(0, 0), "\\node[legN,anchor=north] at (0,-1.35) {eau : polaire};\n",
                          pol_CO2(3.6, 0), "\\node[legN,anchor=north] at (3.6,-1.35) {$\\mathrm{CO_2}$ : apolaire};\n",
                          cram_mol("NH3", 0, -3.3, delta=True, bary=True), "\\node[legN,anchor=north] at (0,-5.4) {ammoniac : polaire};\n",
                          cram_mol("CH4", 3.6, -3.3, bary=True), "\\node[legN,anchor=north] at (3.6,-5.4) {méthane : apolaire};\n")
FIGURES["en12_cram"] = tikz(cram_mol("CH2Cl2", 0, 0), "\\node[legN,anchor=north] at (0,-1.4) {dichlorométhane};\n",
                            cram_mol("CCl4", 3.8, 0), "\\node[legN,anchor=north] at (3.8,-1.4) {tétrachlorométhane};\n")
FIGURES["ex12_cor"] = tikz(cram_mol("CH2Cl2", 0, 0, delta=True, bary=True), cram_mol("CCl4", 4.2, 0, delta=True, bary=True))


# ---------------------------------------------------------------- filet d'eau dévié
def filet(x0, devie, titre):
    s = f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x0 - 0.15:.2f},3.3) rectangle ({x0 + 0.15:.2f},3.9);\n"
    s += f"\\fill[otInk!60] ({x0 - 0.05:.2f},3.3) rectangle ({x0 + 0.05:.2f},3.15);\n"
    if devie:
        s += f"\\draw[cyan!60!blue,line width=1.4pt] ({x0:.2f},3.15) .. controls ({x0:.2f},2.3) and ({x0 + 0.5:.2f},1.6) .. ({x0 + 0.55:.2f},0.2);\n"
    else:
        s += f"\\draw[otOrange!70,line width=1.4pt] ({x0:.2f},3.15) -- ({x0:.2f},0.2);\n"
    s += f"\\filldraw[fill=otNavy!15,draw=otNavy,line width=0.7pt,rounded corners=2pt] ({x0 + 0.85:.2f},1.6) rectangle ({x0 + 2.1:.2f},2.0);\n"
    for k in range(4):
        s += f"\\node[legN,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont] at ({x0 + 1.02 + 0.3 * k:.2f},1.8) {{$+$}};\n"
    s += f"\\node[legN,anchor=north,align=center] at ({x0 + 1.48:.2f},1.55) {{règle\\\\électrisée}};\n"
    s += f"\\node[leg,anchor=north] at ({x0 + 0.8:.2f},0.1) {{{titre}}};\n"
    return s


FIGURES["en10_filet"] = tikz(filet(0, True, "filet d’eau : dévié"), filet(3.8, False, "cyclohexane : non dévié"))


def ex10_cor():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!15,draw=otNavy,line width=0.7pt,rounded corners=2pt] (3.0,-1.6) rectangle (3.45,1.6);\n"
    for k in range(6):
        s += f"\\node[legN,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont] at (3.225,{1.3 - 0.52 * k:.2f}) {{$+$}};\n"
    for (x, y) in ((1.7, 0.95), (1.7, -0.95), (0.4, 0.0)):
        s += lewis({"o": A("O", 0.55, 0), "h1": A("H", -0.1, 0.45), "h2": A("H", -0.1, -0.45)},
                   [("o", "h1", 1), ("o", "h2", 1)], dx=x, dy=y)
        s += dpl(x + 0.55, y + 0.2, "$\\delta-$", "-")
    s += ("\\node[legG,anchor=north,align=center] at (1.6,-1.7) {le côté $\\delta-$ (O) se tourne vers la règle\\\\"
          "positive : les molécules sont attirées};\n")
    return s + "\\end{tikzpicture}"


FIGURES["ex10_cor"] = ex10_cor()


# ---------------------------------------------------------------- ammoniac + H+ -> ammonium
def ex11_cor():
    s = "\\begin{tikzpicture}\n"
    s += lewis({"n": A("N", 0, 0, d=[0]), "h1": A("H", -0.9, 0), "h2": A("H", 0, 0.9), "h3": A("H", 0, -0.9)},
               [("n", "h1", 1), ("n", "h2", 1), ("n", "h3", 1)])
    s += lewis({"h": A("H", 1.55, 0, l=180, q=("+", 90))}, [])
    s += "\\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2mm]}] (0.3,0.14) .. controls (0.6,0.6) and (1.0,0.6) .. (1.27,0.14);\n"
    s += "\\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (2.3,0) -- (3.3,0);\n"
    s += lewis(*M["NH4+"], dx=4.6)
    s += "\\node[legO,anchor=north,align=center] at (0.55,-1.2) {le doublet non liant de N\\\\comble la lacune de $\\mathrm{H^+}$};\n"
    s += "\\node[legN,anchor=north] at (4.6,-1.2) {ion ammonium};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_cor"] = ex11_cor()


# ====================================================================== reprise du 27/11 (audit) : un schéma par question qui en demande un
M["CCl4"] = ({"c": A("C", 0, 0), "l1": A("Cl", -1.15, 0, d=[90, 180, 270]), "l2": A("Cl", 1.15, 0, d=[90, 0, 270]),
              "l3": A("Cl", 0, 1.15, d=[0, 90, 180]), "l4": A("Cl", 0, -1.15, d=[0, 180, 270])},
             [("c", "l1", 1), ("c", "l2", 1), ("c", "l3", 1), ("c", "l4", 1)])
FIGURES["ex7_oh_cor"] = tikz(liaison_pol("O", "H", 3.44, 2.20, 0, 0))
FIGURES["ex10_eau_cor"] = tikz(cram("H2O", 0, "eau : 2 doublets liants, 2 non liants\\\\géométrie coudée", ("$104{,}5$°", 0.0, -0.95)))
FIGURES["ex11_nh3_cor"] = tikz(grille(["NH3"], [r"$\mathrm{NH_3}$ : 3 doublets liants, 1 non liant"], 1))
FIGURES["ex11_nh4_cor"] = tikz(grille(["NH4+"], [r"$\mathrm{NH_4^+}$ : 4 doublets liants,\\charge $+$ sur l’azote"], 1))
FIGURES["ex12_ccl4_cor"] = tikz(grille(["CCl4"], [r"$\mathrm{CCl_4}$ : 4 doublets liants, 12 non liants"], 1, yt=-1.75))


# ====================================================================== reprise du 27/11 (niveau) : l'ion oxyde, dans la liste du programme
FIGURES["ex5_oxyde_cor"] = tikz(lewis({"o": A("O", 0, 0, d=[0, 90, 180, 270])}, [],
                                      titre=r"$\mathrm{O^{2-}}$ : 4 doublets non liants", ytitre=-0.75),
                                r"\node[draw=otInk,circle,inner sep=0.4pt,minimum size=0.38cm,font=\otRegular\fontsize{8}{9}\selectfont] at (0.52,0.52) {$2-$};" "\n")


# ====================================================================== reprise du 27/11 : un schéma par question
FIGURES["ex2_h2"] = tikz(grille(["H2"], [r"$\mathrm{H_2}$ : 1 doublet liant"], 1))
FIGURES["ex2_cl2"] = tikz(grille(["Cl2"], [r"$\mathrm{Cl_2}$ : 1 liant, 6 non liants"], 1))
FIGURES["ex2_hcl"] = tikz(grille(["HCl"], [r"$\mathrm{HCl}$ : 1 liant, 3 non liants"], 1))
FIGURES["ex2_cor"] = tikz(grille(["N2"], [r"$\mathrm{N_2}$ : triple liaison, 2 non liants"], 1))
FIGURES["ex2_o2"] = tikz(grille(["O2"], [r"$\mathrm{O_2}$ : double liaison, 4 non liants"], 1))
FIGURES["ex4_h2o"] = tikz(grille(["H2O"], [r"$\mathrm{H_2O}$ : 2 liants, 2 non liants"], 1))
FIGURES["ex4_nh3"] = tikz(grille(["NH3"], [r"$\mathrm{NH_3}$ : 3 liants, 1 non liant"], 1))
FIGURES["ex4_ch4"] = tikz(grille(["CH4"], [r"$\mathrm{CH_4}$ : 4 doublets liants"], 1))
FIGURES["ex4_cor"] = tikz(grille(["CO2"], [r"$\mathrm{CO_2}$ : 2 doubles liaisons, 4 non liants"], 1))
FIGURES["ex4_hcn"] = tikz(grille(["HCN"], [r"$\mathrm{HCN}$ : liaisons simple et triple, 1 non liant"], 1))
FIGURES["ex5_h3o"] = tikz(grille(["H3O+"], [r"$\mathrm{H_3O^+}$ : charge $+$ sur O"], 1))
FIGURES["ex5_nh4"] = tikz(grille(["NH4+"], [r"$\mathrm{NH_4^+}$ : charge $+$ sur N"], 1))
FIGURES["ex5_oh"] = tikz(grille(["OH-"], [r"$\mathrm{HO^-}$ : charge $-$ sur O"], 1))
FIGURES["ex5_cor"] = tikz(grille(["Cl-"], [r"$\mathrm{Cl^-}$ : 4 non liants, charge $-$"], 1))
FIGURES["ex5_na"] = tikz(grille(["Na+"], [r"$\mathrm{Na^+}$ : aucun doublet à dessiner"], 1))
FIGURES["ex6_ch4"] = tikz(cram("CH4", 0, r"$\mathrm{CH_4}$ : tétraédrique"))
FIGURES["ex6_nh3"] = tikz(cram("NH3", 0, r"$\mathrm{NH_3}$ : pyramidale"))
FIGURES["ex6_h2o"] = tikz(cram("H2O", 0, r"$\mathrm{H_2O}$ : coudée"))
FIGURES["ex6_cor"] = tikz(cram("HCN", 0, r"$\mathrm{HCN}$ : linéaire"))


# ====================================================================== reprise du 27/11 : un schéma par question (6203)
FIGURES["ex7_cor"] = tikz(liaison_pol("C", "H", 2.55, 2.20, 0, 0), liaison_pol("C", "Cl", 2.55, 3.16, 4.5, 0))
FIGURES["ex7_nh_cor"] = tikz(liaison_pol("N", "H", 3.04, 2.20, 0, 0))
FIGURES["ex7_cc_cor"] = tikz(liaison_pol("C", "C", 2.55, 2.55, 0, 0))


# ====================================================================== reprise du 27/11 : un schéma par question (6205)
FIGURES["ex9_cor"] = tikz(pol_H2O(0, 0), "\\node[legN,anchor=north] at (0,-1.35) {eau : polaire};\n")
FIGURES["ex9_co2_cor"] = tikz(pol_CO2(0, 0), "\\node[legN,anchor=north] at (0,-1.35) {$\\mathrm{CO_2}$ : apolaire};\n")
FIGURES["ex9_nh3_cor"] = tikz(cram_mol("NH3", 0, 0, delta=True, bary=True), "\\node[legN,anchor=north] at (0,-2.1) {ammoniac : polaire};\n")
FIGURES["ex9_ch4_cor"] = tikz(cram_mol("CH4", 0, 0, bary=True), "\\node[legN,anchor=north] at (0,-2.1) {méthane : apolaire};\n")
