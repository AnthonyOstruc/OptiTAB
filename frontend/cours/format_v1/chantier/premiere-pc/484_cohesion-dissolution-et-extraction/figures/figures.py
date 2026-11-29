# -*- coding: utf-8 -*-
"""Figures de la notion « Cohésion, dissolution et extraction » (Première, physique-chimie).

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



# ====================================================================== outils communs
def dpl(x, y, txt, signe, ancre="south"):
    st = "legB" if signe == "+" else "legR"
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{txt}}};\n"


def ion(x, y, r, fill, txt, taille=9):
    return (f"\\filldraw[fill={fill},draw=otInk!60,line width=0.5pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
            f"\\node[leg,font=\\otRegular\\fontsize{{{taille}}}{{{taille + 1}}}\\selectfont] at ({x:.3f},{y:.3f}) {{{txt}}};\n")


NA = ("violet!35", 0.2, "$+$")
CL = ("green!40", 0.32, "$-$")


def eau(xo, yo, theta, echelle=1.0):
    """Molécule d'eau compacte : O rouge orienté dans la direction theta (degrés), H blancs du côté opposé."""
    s = ""
    for d in (52, -52):
        a = radians(theta + 180 + d)
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.4pt] ({xo + 0.2 * echelle * cos(a):.3f},{yo + 0.2 * echelle * sin(a):.3f}) circle ({0.085 * echelle:.3f});\n"
    s += f"\\filldraw[fill=red!55,draw=red!40!black,line width=0.4pt] ({xo:.3f},{yo:.3f}) circle ({0.14 * echelle:.3f});\n"
    return s


def legende(x, y, items):
    s = ""
    for i, (fill, r, txt, lab) in enumerate(items):
        yy = y - 0.55 * i
        s += ion(x, yy, min(r, 0.2), fill, "", 8)
        s += f"\\node[legG,anchor=west] at ({x + 0.3:.2f},{yy:.2f}) {{{lab}}};\n"
    return s


# ====================================================================== cristal de chlorure de sodium
def cristal(fleches=False):
    s = "\\begin{tikzpicture}\n"
    a = 0.66
    for i in range(5):
        for j in range(4):
            x, y = i * a, -j * a
            f, r, t = CL if (i + j) % 2 == 0 else NA
            s += ion(x, y, r, f, t, 8)
    if fleches:
        x0 = 4.4
        s += ion(x0, -0.3, 0.2, "violet!35", "$+$", 8) + ion(x0 + 1.9, -0.3, 0.32, "green!40", "$-$", 8)
        s += f"\\draw[otGreenDark,line width=1.1pt,-{{Stealth[length=2mm]}}] ({x0 + 0.25:.2f},-0.3) -- ({x0 + 0.8:.2f},-0.3);\n"
        s += f"\\draw[otGreenDark,line width=1.1pt,-{{Stealth[length=2mm]}}] ({x0 + 1.55:.2f},-0.3) -- ({x0 + 1.0:.2f},-0.3);\n"
        s += f"\\node[legV,anchor=north] at ({x0 + 0.95:.2f},-0.6) {{attraction : ions voisins}};\n"
        s += ion(x0, -1.7, 0.2, "violet!35", "$+$", 8) + ion(x0 + 1.9, -1.7, 0.2, "violet!35", "$+$", 8)
        s += f"\\draw[red!70!black,line width=1.1pt,-{{Stealth[length=2mm]}}] ({x0 + 0.25:.2f},-1.7) -- ({x0 + 0.8:.2f},-1.7);\n"
        s += f"\\draw[red!70!black,line width=1.1pt,-{{Stealth[length=2mm]}}] ({x0 + 1.65:.2f},-1.7) -- ({x0 + 1.1:.2f},-1.7);\n"
        s = s.replace(f"({x0 + 0.25:.2f},-1.7) -- ({x0 + 0.8:.2f},-1.7)", f"({x0 + 0.8:.2f},-1.7) -- ({x0 + 0.25:.2f},-1.7)")
        s = s.replace(f"({x0 + 1.65:.2f},-1.7) -- ({x0 + 1.1:.2f},-1.7)", f"({x0 + 1.1:.2f},-1.7) -- ({x0 + 1.65:.2f},-1.7)")
        s += f"\\node[legR,anchor=north,align=center] at ({x0 + 0.95:.2f},-2.0) {{répulsion : ions de même\\\\signe, plus éloignés}};\n"
    s += legende(0.0, -4 * a - 0.15, [("green!40", 0.32, "", "ion chlorure $\\mathrm{Cl^-}$"), ("violet!35", 0.2, "", "ion sodium $\\mathrm{Na^+}$")])
    return s + "\\end{tikzpicture}"


FIGURES["c_nacl"] = cristal()
FIGURES["ex1_cor"] = cristal(fleches=True)


# ====================================================================== pont hydrogène
def molecule_eau(x, y, rot):
    """Molécule d'eau en schéma de Lewis coudé ; rot en degrés (0 : H vers le bas)."""
    def R(px, py):
        a = radians(rot)
        return (x + px * cos(a) - py * sin(a), y + px * sin(a) + py * cos(a))
    o = R(0, 0)
    h1, h2 = R(-0.62, -0.48), R(0.62, -0.48)
    at = {"o": A("O", *o, d=[(30 + rot), (150 + rot)]), "h1": A("H", *h1), "h2": A("H", *h2)}
    return lewis(at, [("o", "h1", 1), ("o", "h2", 1)]), o, h1, h2


def ponts():
    s = "\\begin{tikzpicture}\n"
    m1, o1, h11, h12 = molecule_eau(0, 0, 0)
    m2, o2, h21, h22 = molecule_eau(1.55, -1.5, 25)
    m3, o3, h31, h32 = molecule_eau(-1.6, -1.55, -20)
    s += m1 + m2 + m3
    # H de la molécule 1 vers O des molécules 2 et 3
    for (hx, hy), (ox, oy) in ((h12, o2), (h11, o3)):
        L = hypot(ox - hx, oy - hy)
        ux, uy = (ox - hx) / L, (oy - hy) / L
        s += f"\\draw[otOrange!85!black,line width=1.1pt,dash pattern=on 2pt off 1.6pt] ({hx + ux * 0.2:.3f},{hy + uy * 0.2:.3f}) -- ({ox - ux * 0.32:.3f},{oy - uy * 0.32:.3f});\n"
    s += "\\node[legO,anchor=west,align=left] at (2.0,-0.35) {pont hydrogène :\\\\H (lié à O) attiré par un\\\\doublet non liant de O};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_pont_h"] = ponts()


def ex7_cor():
    s = "\\begin{tikzpicture}\n"
    m1, o1, h11, h12 = molecule_eau(0, 0, 0)
    m2, o2, h21, h22 = molecule_eau(1.55, -1.5, 25)
    s += m1 + m2
    hx, hy = h12
    ox, oy = o2
    L = hypot(ox - hx, oy - hy)
    ux, uy = (ox - hx) / L, (oy - hy) / L
    s += f"\\draw[otOrange!85!black,line width=1.1pt,dash pattern=on 2pt off 1.6pt] ({hx + ux * 0.2:.3f},{hy + uy * 0.2:.3f}) -- ({ox - ux * 0.32:.3f},{oy - uy * 0.32:.3f});\n"
    s += "\\node[legO,anchor=west] at (1.25,-0.8) {pont hydrogène};\n"
    s += "\\node[legN,anchor=north,align=center] at (0.6,-2.35) {eau : ponts hydrogène\\\\entre les molécules};\n"
    # H2S : pas de pont hydrogène
    at = {"s": A("S", 5.4, 0, d=[30, 150]), "h1": A("H", 4.78, -0.48), "h2": A("H", 6.02, -0.48)}
    s += lewis(at, [("s", "h1", 1), ("s", "h2", 1)])
    at = {"s": A("S", 6.6, -1.5, d=[30, 150]), "h1": A("H", 5.98, -1.98), "h2": A("H", 7.22, -1.98)}
    s += lewis(at, [("s", "h1", 1), ("s", "h2", 1)])
    s += "\\node[legN,anchor=north,align=center] at (6.0,-2.35) {sulfure d’hydrogène :\\\\pas de pont hydrogène};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor"] = ex7_cor()


# ====================================================================== dissolution : ions hydratés
def hydrate(x, y, signe, n=6, R=0.62):
    s = ""
    if signe == "+":
        s += ion(x, y, 0.2, "violet!35", "$+$", 8)
        for k in range(n):
            th = 360 / n * k + 15
            xo, yo = x + R * cos(radians(th)), y + R * sin(radians(th))
            s += eau(xo, yo, th + 180)   # O tourné vers le cation
    else:
        s += ion(x, y, 0.32, "green!40", "$-$", 8)
        for k in range(n):
            th = 360 / n * k + 15
            xo, yo = x + (R + 0.12) * cos(radians(th)), y + (R + 0.12) * sin(radians(th))
            # un H tourné vers l'anion : O à l'extérieur, une liaison O-H pointant vers l'ion
            s += eau(xo, yo, th + 52)
    return s


def c_dissolution():
    s = "\\begin{tikzpicture}\n"
    s += hydrate(0, 0, "+") + hydrate(3.7, 0, "-")
    s += "\\node[legN,anchor=north,align=center] at (0,-1.0) {ion sodium hydraté :\\\\O ($\\delta-$) vers l’ion};\n"
    s += "\\node[legN,anchor=north,align=center] at (3.7,-1.1) {ion chlorure hydraté :\\\\H ($\\delta+$) vers l’ion};\n"
    s += legende(5.2, 0.4, [("red!55", 0.14, "", "atome O"), ("white", 0.085, "", "atome H")])
    return s + "\\end{tikzpicture}"


FIGURES["c_dissolution"] = c_dissolution()


# ====================================================================== tubes : miscibilité
def tube(x, phases, H=2.6, l=0.6):
    """phases : liste (hauteur_haut, couleur) de bas en haut ; fond arrondi."""
    s = ""
    bas = 0.0
    for haut, coul in phases:
        y0 = max(bas, 0.3)
        if bas == 0:
            s += (f"\\fill[{coul}] ({x:.2f},{haut:.2f}) -- ({x:.2f},0.3) arc[start angle=180,end angle=360,radius={l / 2:.2f}] -- "
                  f"({x + l:.2f},{haut:.2f}) -- cycle;\n")
        else:
            s += f"\\fill[{coul}] ({x:.2f},{y0:.2f}) rectangle ({x + l:.2f},{haut:.2f});\n"
            s += f"\\draw[otInk!50,line width=0.4pt] ({x:.2f},{y0:.2f}) -- ({x + l:.2f},{y0:.2f});\n"
        bas = haut
    s += f"\\draw[otInk!70,line width=0.8pt] ({x:.2f},{H:.2f}) -- ({x:.2f},0.3) arc[start angle=180,end angle=360,radius={l / 2:.2f}] -- ({x + l:.2f},{H:.2f});\n"
    return s


EAU, ORG = "cyan!12", "yellow!22"


def tubes(legendes):
    s = "\\begin{tikzpicture}\n"
    X = (0, 2.9, 5.9)
    s += tube(X[0], [(1.8, EAU)])
    s += tube(X[1], [(1.0, EAU), (1.8, ORG)])
    s += tube(X[2], [(1.0, ORG), (1.8, EAU)])
    caps = ("eau +\\\\éthanol", "eau +\\\\cyclohexane", "eau +\\\\dichlorométhane")
    for x, t in zip(X, caps):
        s += f"\\node[leg,anchor=north,align=center] at ({x + 0.3:.2f},-0.1) {{{t}}};\n"
    if legendes:
        s += "\\node[legG,anchor=north,align=center] at (0.3,-0.95) {une seule phase};\n"
        s += f"\\draw[otMuted,line width=0.4pt] ({X[1]:.2f},1.4) -- ({X[1] - 0.4:.2f},1.6);\n\\node[leg,anchor=east,align=right] at ({X[1] - 0.42:.2f},1.65) {{cyclo-\\\\hexane\\\\($d = 0{{,}}78$)}};\n"
        s += f"\\draw[otMuted,line width=0.4pt] ({X[1]:.2f},0.6) -- ({X[1] - 0.4:.2f},0.5);\n\\node[leg,anchor=east] at ({X[1] - 0.42:.2f},0.45) {{eau}};\n"
        s += f"\\draw[otMuted,line width=0.4pt] ({X[2]:.2f},1.4) -- ({X[2] - 0.4:.2f},1.6);\n\\node[leg,anchor=east] at ({X[2] - 0.42:.2f},1.65) {{eau}};\n"
        s += f"\\draw[otMuted,line width=0.4pt] ({X[2]:.2f},0.6) -- ({X[2] - 0.4:.2f},0.5);\n\\node[leg,anchor=east,align=right] at ({X[2] - 0.42:.2f},0.45) {{dichloro-\\\\méthane\\\\($d = 1{{,}}33$)}};\n"
    else:
        for x, t in zip(X, ("tube 1", "tube 2", "tube 3")):
            s += f"\\node[legN,anchor=south] at ({x + 0.3:.2f},2.65) {{{t}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_miscibilite"] = tubes(True)
FIGURES["en3_tubes"] = tubes(False)


# ====================================================================== ampoule à décanter
def ampoule(haut_coul, bas_coul, leg_haut, leg_bas, interface=1.9, niveau=2.75, titre=None, agite=False):
    contour = ("(-0.14,3.25) .. controls (-0.95,2.95) and (-1.05,1.9) .. (-0.08,0.78) -- (-0.08,0.05) -- "
               "(0.08,0.05) -- (0.08,0.78) .. controls (1.05,1.9) and (0.95,2.95) .. (0.14,3.25) -- cycle")
    s = "\\begin{tikzpicture}\n"
    s += f"\\begin{{scope}}\n\\clip {contour};\n"
    s += f"\\fill[{bas_coul}] (-1.2,0.0) rectangle (1.2,{interface:.2f});\n"
    s += f"\\fill[{haut_coul}] (-1.2,{interface:.2f}) rectangle (1.2,{niveau:.2f});\n"
    s += f"\\draw[otInk!45,line width=0.5pt] (-1.2,{interface:.2f}) -- (1.2,{interface:.2f});\n"
    s += "\\end{scope}\n"
    s += f"\\draw[otInk!70,line width=0.8pt] {contour};\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!75] (-0.2,3.25) rectangle (0.2,3.55);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!75] (-0.28,0.38) rectangle (0.28,0.52);\n"
    s += f"\\draw[otMuted,line width=0.4pt] (0.75,{(interface + niveau) / 2:.2f}) -- (1.25,{(interface + niveau) / 2 + 0.3:.2f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (1.27,{(interface + niveau) / 2 + 0.3:.2f}) {{{leg_haut}}};\n"
    s += f"\\draw[otMuted,line width=0.4pt] (0.6,{(interface + 0.9) / 2:.2f}) -- (1.25,{(interface + 0.9) / 2 - 0.3:.2f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (1.27,{(interface + 0.9) / 2 - 0.3:.2f}) {{{leg_bas}}};\n"
    s += "\\node[legG,anchor=east] at (-0.3,3.4) {bouchon};\n\\node[legG,anchor=east] at (-0.35,0.45) {robinet};\n"
    if titre:
        s += f"\\node[legN,anchor=north] at (0.4,-0.1) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_ampoule"] = ampoule("violet!35", EAU, "phase organique :\\\\cyclohexane + diiode\\\\(violette)",
                               "phase aqueuse\\\\(presque incolore)")
FIGURES["en9_ampoule"] = ampoule("white", "orange!35", "cyclohexane\\\\versé, incolore", "solution aqueuse\\\\de diiode, brune",
                                 titre="avant agitation")
FIGURES["ex9_cor"] = ampoule("violet!35", "yellow!12", "cyclohexane :\\\\diiode extrait,\\\\violet", "eau : presque\\\\incolore",
                             titre="après agitation et décantation")
FIGURES["ex6_cor"] = ampoule("yellow!25", EAU, "cyclohexane\\\\+ eugénol ($d = 0{,}78$)", "phase aqueuse\\\\($d = 1{,}00$)",
                             titre="le solvant le moins dense en haut")
FIGURES["ex11_cor"] = ampoule(EAU, "otInk!8", "phase aqueuse\\\\($d = 1{,}00$)", "dichlorométhane\\\\+ caféine ($d = 1{,}33$)",
                              titre="le solvant le plus dense en bas")


# ====================================================================== savon : ion carboxylate et micelle
def queue(x0, y0, theta, n=7, pas=0.17):
    a = radians(theta)
    pts = []
    for k in range(n + 1):
        d = k * pas
        off = 0.06 if k % 2 else -0.06
        pts.append((x0 + d * cos(a) - off * sin(a), y0 + d * sin(a) + off * cos(a)))
    return "\\draw[otInk,line width=0.8pt] " + " -- ".join(f"({p[0]:.3f},{p[1]:.3f})" for p in pts) + ";\n"


def tete(x, y):
    return (f"\\filldraw[fill=red!30,draw=red!55!black,line width=0.5pt] ({x:.3f},{y:.3f}) circle (0.13);\n"
            f"\\node[leg,font=\\otRegular\\fontsize{{7}}{{8}}\\selectfont] at ({x:.3f},{y:.3f}) {{$-$}};\n")


def c_savon():
    s = "\\begin{tikzpicture}\n"
    s += tete(0, 0) + queue(0.13, 0, 0, n=11)
    s += "\\node[legR,anchor=east,align=right] at (-0.2,0) {tête hydrophile\\\\$-\\mathrm{COO^-}$};\n"
    s += "\\draw[otMuted,line width=0.4pt] (1.2,0.1) -- (1.2,0.45);\n\\node[leg,anchor=south] at (1.2,0.45) {queue lipophile (hydrophobe)};\n"
    xc, yc = 5.2, -0.2
    s += f"\\fill[yellow!45] ({xc},{yc}) circle (0.55);\n\\node[leg] at ({xc},{yc}) {{graisse}};\n"
    for k in range(12):
        th = 30 * k
        xh, yh = xc + 1.45 * cos(radians(th)), yc + 1.45 * sin(radians(th))
        s += queue(xh - 0.13 * cos(radians(th)), yh - 0.13 * sin(radians(th)), th + 180, n=4, pas=0.16)
        s += tete(xh, yh)
    s += f"\\node[legN,anchor=north] at ({xc},{yc - 1.7:.2f}) {{micelle dans l’eau}};\n"
    s += "\\node[legN,anchor=north] at (1.0,-0.5) {ion carboxylate du savon};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_savon"] = c_savon()


# ====================================================================== dissolution : décompte des ions (exercice 2)
def ex2_cor():
    s = "\\begin{tikzpicture}\n"
    cas = [("$\\mathrm{NaCl}$", [("violet!35", 0.2, "$+$")], [("green!40", 0.3, "$-$")]),
           ("$\\mathrm{CaCl_2}$", [("orange!22", 0.36, "$2+$")], [("green!40", 0.3, "$-$"), ("green!40", 0.3, "$-$")]),
           ("$\\mathrm{Na_2SO_4}$", [("violet!35", 0.2, "$+$"), ("violet!35", 0.2, "$+$")], [("blue!12", 0.44, "$2-$")])]
    for i, (nom, cat, an) in enumerate(cas):
        y = -1.15 * i
        s += f"\\node[leg,anchor=east] at (1.2,{y:.2f}) {{{nom}}};\n"
        s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2mm]}}] (1.4,{y:.2f}) -- (2.1,{y:.2f});\n"
        x = 2.55
        for f, r, t in cat + an:
            s += ion(x, y, r, f, t, 7)
            x += 0.78
    s += "\\node[legG,anchor=north,align=center] at (3.6,-2.75) {autant de charges $+$ que de charges $-$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_cor"] = ex2_cor()


# ====================================================================== températures d'ébullition (exercice 7)
def en7_eb():
    data = [("$\\mathrm{H_2O}$", 100, "otNavy"), ("$\\mathrm{H_2S}$", -60, "otInk!35"),
            ("$\\mathrm{NH_3}$", -33, "otNavy"), ("$\\mathrm{PH_3}$", -88, "otInk!35"),
            ("$\\mathrm{CH_4}$", -162, "otNavy"), ("$\\mathrm{SiH_4}$", -112, "otInk!35")]
    k = 0.014
    s = "\\begin{tikzpicture}\n"
    for i, (nom, t, c) in enumerate(data):
        x = 0.62 * i + (0.3 if i >= 2 else 0) + (0.3 if i >= 4 else 0)
        s += f"\\fill[{c}] ({x:.2f},{-180 * k:.3f}) rectangle ({x + 0.48:.2f},{t * k:.3f});\n"
        s += f"\\node[leg,anchor=south] at ({x + 0.24:.3f},{max(t, -175) * k + 0.02:.3f}) {{${t}$}};\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.24:.3f},{-180 * k - 0.05:.3f}) {{{nom}}};\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (-0.15,0) -- (4.4,0);\n\\node[legG,anchor=east] at (-0.15,0) {{$0$ °C}};\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (-0.15,{-180 * k:.3f}) -- (4.4,{-180 * k:.3f});\n"
    s += "\\fill[otNavy] (0,2.0) rectangle (0.3,2.2);\n\\node[legG,anchor=west] at (0.35,2.1) {ligne 2};\n"
    s += "\\fill[otInk!35] (1.9,2.0) rectangle (2.2,2.2);\n\\node[legG,anchor=west] at (2.25,2.1) {ligne 3 (même colonne)};\n"
    s += "\\node[legG,anchor=south] at (2.1,-3.55) {températures d’ébullition (°C), pression atmosphérique};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_eb"] = en7_eb()


# ====================================================================== barres de concentrations
def barres(liste, k, unite, titre, x0=0.0, pas=1.1):
    s = ""
    for i, (nom, v, c) in enumerate(liste):
        x = x0 + pas * i
        s += f"\\fill[{c}] ({x:.2f},0) rectangle ({x + 0.7:.2f},{v * k:.3f});\n"
        vv = f"{v:.2f}".replace(".", "{,}")
        s += f"\\node[leg,anchor=south] at ({x + 0.35:.2f},{v * k + 0.02:.3f}) {{${vv}$}};\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.35:.2f},-0.06) {{{nom}}};\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({x0 - 0.15:.2f},0) -- ({x0 + pas * len(liste) - 0.25:.2f},0);\n"
    s += f"\\node[legG,anchor=south west] at ({x0 - 0.15:.2f},{max(v for _, v, _ in liste) * k + 0.45:.2f}) {{{titre} ({unite})}};\n"
    return s


FIGURES["ex8_cor"] = tikz(barres([("$\\mathrm{Al^{3+}}$", 0.10, "orange!55"), ("$\\mathrm{SO_4^{2-}}$", 0.15, "blue!35")],
                                 16, "mol/L", "concentrations"),
                          "\\node[legV,anchor=west,align=left] at (2.4,1.2) {charges $+$ : $3 \\times 0{,}10 = 0{,}30$\\\\charges $-$ : $2 \\times 0{,}15 = 0{,}30$};\n")


def ex12_cor():
    s = "\\begin{tikzpicture}\n"
    k = 0.032
    pos = [("$\\mathrm{Na^+}$", 74.0, "violet!35"), ("$\\mathrm{K^+}$", 20.1, "orange!45")]
    neg = [("$\\mathrm{Cl^-}$", 64.6, "green!40"), ("citrate ($\\times 3$)", 29.6, "blue!25")]
    for x, pile, titre in ((0, pos, "charges $+$ : $\\approx 94$"), (3.0, neg, "charges $-$ : $\\approx 94$")):
        y = 0
        for nom, v, c in pile:
            s += f"\\filldraw[fill={c},draw=white,line width=0.8pt] ({x:.2f},{y:.3f}) rectangle ({x + 0.9:.2f},{y + v * k:.3f});\n"
            vv = f"{v:.1f}".replace(".", "{,}")
            s += f"\\node[leg,anchor=west] at ({x + 1.0:.2f},{y + v * k / 2:.3f}) {{{nom} : ${vv}$}};\n"
            y += v * k
        s += f"\\node[legV,anchor=south] at ({x + 0.45:.2f},{y + 0.05:.3f}) {{{titre}}};\n"
    s += "\\draw[otInk!60,line width=0.5pt] (-0.15,0) -- (4.2,0);\n"
    s += "\\node[legG,anchor=north,align=center] at (2.2,-0.08) {en mmol de charges par litre :\\\\la solution est électriquement neutre};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_cor"] = ex12_cor()


# ====================================================================== documents
def etiquette(lignes, titre, couleur="otNavy", largeur=5.6):
    s = "\\begin{tikzpicture}\n"
    h = 0.78 + 0.42 * len(lignes)
    s += f"\\filldraw[fill={couleur}!6,draw={couleur},line width=0.9pt,rounded corners=5pt] (0,0) rectangle ({largeur:.2f},{-h:.2f});\n"
    s += f"\\draw[{couleur},line width=0.7pt] (0.15,-0.56) -- ({largeur - 0.15:.2f},-0.56);\n"
    s += f"\\node[leg,text={couleur},anchor=center] at ({largeur / 2:.2f},-0.28) {{{titre}}};\n"
    for i, l in enumerate(lignes):
        s += f"\\node[leg,anchor=west] at (0.25,{-0.85 - 0.42 * i:.2f}) {{{l}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_sachet"] = etiquette(["Chlorure de sodium : 2,6 g", "Chlorure de potassium : 1,5 g",
                                    "Citrate trisodique dihydraté : 2,9 g", "Glucose anhydre : 13,5 g",
                                    "Dissoudre dans 1,0 L d’eau potable"],
                                   "Sels de réhydratation orale : un sachet", couleur="otGreenDark", largeur=6.6)


def en4_fiole():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[cyan!30!green!25] (0.6,0.6) circle (0.6);\n\\fill[cyan!30!green!25] (0.45,1.05) rectangle (0.75,2.3);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.45,2.85) -- (0.45,1.16) arc[start angle=104,end angle=436,radius=0.62] -- (0.75,2.85);\n"
    s += "\\draw[otInk,line width=0.7pt] (0.4,2.3) -- (0.8,2.3);\n"
    s += "\\draw[otMuted,line width=0.4pt] (0.8,2.3) -- (1.3,2.5);\n\\node[legG,anchor=west] at (1.32,2.5) {trait de jauge : $250{,}0$ mL};\n"
    s += "\\node[leg,anchor=west,align=left] at (1.45,0.75) {solution de chlorure de cuivre(II)\\\\préparée avec $m = 2{,}69$ g de solide};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_fiole"] = en4_fiole()


# ====================================================================== reprise du 27/11 (audit)
# Énoncé ex. 10 : l'ion stéarate seul, sans dire quelle partie est hydrophile ou lipophile
def en10_stearate():
    s = "\\begin{tikzpicture}\n"
    s += tete(0, 0) + queue(0.13, 0, 0, n=11)
    s += "\\node[leg,anchor=east] at (-0.2,0) {groupe $-\\mathrm{COO^-}$};\n"
    s += "\\draw[otMuted,line width=0.4pt] (1.9,0.1) -- (1.9,0.5);\n\\node[leg,anchor=south] at (1.9,0.5) {longue chaîne carbonée $\\mathrm{C_{17}H_{35}}-$};\n"
    s += "\\node[legN,anchor=north] at (1.0,-0.5) {ion stéarate $\\mathrm{C_{17}H_{35}COO^-}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_stearate"] = en10_stearate()
