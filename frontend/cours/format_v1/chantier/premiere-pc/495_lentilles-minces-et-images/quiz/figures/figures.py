# -*- coding: utf-8 -*-
r"""Figures du quiz « Lentilles minces et images » (physique-chimie Première, notion 495).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Constructions à l'échelle annoncée (POINTS, vérifiés par verif_quiz.py) : les rayons particuliers sont calculés
(parallèle à l'axe → par F' ; par F → parallèle à l'axe ; par O sans déviation) et se croisent exactement au point
image donné par la relation de conjugaison. Une couleur par rayon, prolongements en pointillés, image en vert dans
les corrigés ; énoncés sans vert et sans rayon qui donnerait la réponse ; aucun texte posé sur un trait.
"""
from math import cos, pi, radians, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  dep/.style={otMuted,line width=0.9pt,dash pattern=on 4pt off 2pt,-{Stealth[length=2.2mm]}},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
R1, R2, R3 = "otOrange!85!black", "otNavy!75", "red!65!black"   # parallèle → F' ; par O ; par F


def f(v):
    return f"{v:.3f}"


def nb(v, d=0):
    """Nombre à la française : 1\\,250 ; 0{,}40 ; -15{,}38."""
    s = f"{abs(v):,.{d}f}".replace(",", "X").replace(".", "{,}").replace("X", "\\,")
    return ("-" if v < 0 else "") + s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, w, h=0.55, verte=False):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, ecart=0.32, lignes=None, pas=0.5):
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes, pas)
    return s


def fl(x0, y0, x1, y1, style):
    return f"\\draw[{style}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, coul="otInk", r=0.05):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def tiret(x0, y0, x1, y1, coul="otMuted", ep=0.5):
    return f"\\draw[{coul},line width={ep}pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def cote_h(x0, x1, y, coul="otMuted"):
    return (f"\\draw[{coul},line width=0.6pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({f(x0)},{f(y)}) -- "
            f"({f(x1)},{f(y)});\n")


def tableau(x0, y0, larg, h, lignes, styles=None, entete=True):
    styles = styles or {}
    s = ""
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    if entete:
        s += f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if entete and i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, t, st)
    return s


# ---------------------------------------------------------------- éléments d'optique
def axe(x0, x1):
    return f"\\draw[otInk!55,line width=0.6pt,-{{Stealth[length=1.8mm]}}] ({f(x0)},0) -- ({f(x1)},0);\n"


def lentille(x, h):
    return (f"\\draw[otNavy,line width=1.1pt,{{Stealth[length=2.2mm,width=2mm]}}-{{Stealth[length=2.2mm,width=2mm]}}] "
            f"({f(x)},{f(-h)}) -- ({f(x)},{f(h)});\n")


def marque(x, t, ancre="north", dx=0.0, dy=-0.1, st="leg"):
    """Petit trait sur l'axe et son nom (F, F', A…), placé hors des rayons."""
    return (f"\\draw[otInk!70,line width=0.8pt] ({f(x)},-0.07) -- ({f(x)},0.07);\n"
            + noeud(x + dx, dy, t, st, ancre))


def fleche_obj(x, h, coul="otInk", tir=False):
    st = f"{coul},line width=1.3pt,-{{Stealth[length=2.2mm,width=1.9mm]}}" + (",dash pattern=on 3pt off 2pt" if tir else "")
    return f"\\draw[{st}] ({f(x)},0) -- ({f(x)},{f(h)});\n"


def seg(p, q, c, fleche=True, tir=False):
    st = f"{c},line width=0.9pt" + (",dash pattern=on 3pt off 2pt" if tir else "")
    if not fleche:
        return f"\\draw[{st}] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return (f"\\draw[{st},-{{Stealth[length=2mm,width=1.6mm]}}] ({f(p[0])},{f(p[1])}) -- ({f(m[0])},{f(m[1])});\n"
            f"\\draw[{st}] ({f(m[0])},{f(m[1])}) -- ({f(q[0])},{f(q[1])});\n")


def sur_droite(p, q, x):
    """Point d'abscisse x sur la droite (p, q)."""
    return (x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))


def py(v):
    """Nombre tel que Python l'affiche, avec la virgule : -0.133 → -0{,}133."""
    return "$" + str(v).replace(".", "{,}") + "$"


def image(fp, oa):
    """Conjugaison : position de l'image (même unité que fp et oa) et grandissement."""
    oap = 1 / (1 / fp + 1 / oa)
    return oap, oap / oa


def etoile(cx, cy, r, coul="otOrange!70", trait="otOrange!85!black"):
    pts = []
    for i in range(10):
        a = radians(90 + 36 * i)
        rr = r if i % 2 == 0 else 0.42 * r
        pts.append(f"({f(cx + rr * cos(a))},{f(cy + rr * sin(a))})")
    return f"\\filldraw[fill={coul},draw={trait},line width=0.5pt] " + " -- ".join(pts) + " -- cycle;\n"


# ====================================================================== quiz 1 : lentille et construction
def a1():
    fp = 2.0
    s = axe(-4.0, 4.0) + lentille(0, 1.4)
    s += marque(-fp, "$F$", "north east", -0.04, -0.06) + marque(fp, "$F'$", "north", 0, -0.1)
    s += noeud(0.08, -0.08, "$O$", "leg", "north west")
    p0 = (-3.8, -0.9)
    pl = sur_droite(p0, (-fp, 0), 0)
    s += seg(p0, pl, R3) + seg(pl, (3.8, pl[1]), R3)
    s += notes(-4.0, -1.65, [(r"rayon passant par $F$ : il ressort parallèle à l'axe", LV),
                             (r"rappel : parallèle à l'axe $\rightarrow$ ressort par $F'$", "legG"),
                             (r"rappel : par $O$ $\rightarrow$ non dévié", "legG")])
    POINTS["a1"] = {"fp": fp, "p0": p0, "pl": pl}
    return fig(s)


FIGURES["a1_corrige"] = a1()

FIGURES["a2_corrige"] = fig(pile([(r"$C = +2{,}0\ \delta$", False),
                                  (r"$f' = \frac{1}{C} = \frac{1}{2{,}0} = 0{,}50$ m", False, 0.8),
                                  (r"$f' = 50$ cm, et non $2{,}0$ cm", True)], 5.4,
                                 lignes=[(r"$C$ en dioptries, $f'$ en mètres", "legG"),
                                         (r"$C$ et $f'$ sont inverses l'un de l'autre", "legN")]))


def a3():
    fp = 2.5
    s = axe(-2.8, 3.6) + lentille(0, 1.1)
    for y in (0.8, 0.0, -0.8):
        q = sur_droite((0, y), (fp, 0), 3.1) if y else (3.1, 0)
        s += seg((-2.6, y), (0, y), R1) + seg((0, y), q, R1, fleche=False)
    s += point(fp, 0, VD, 0.06)
    s += noeud(fp, -0.38, "$F'$", "leg", "north")
    s += tiret(0, -0.85, 0, -1.4) + tiret(fp, -0.72, fp, -1.4)
    s += cote_h(0, fp, -1.3, VD)
    s += noeud(fp / 2, -1.4, r"$f' = 2{,}5$ cm $= 0{,}025$ m", LV, "north")
    s += notes(-2.8, -2.0, [(r"$C = \frac{1}{f'} = \frac{1}{0{,}025} = 40\ \delta$", LV),
                            (r"$\frac{1}{2{,}5} = 0{,}40$ : $f'$ laissé en cm, faux", "legR")], 0.65)
    POINTS["a3"] = {"fp": fp}
    return fig(s)


FIGURES["a3_corrige"] = a3()

A4 = {"fp": 4.0, "OA": [-12.0, -8.0, -6.0, -2.0], "s": 0.45}
A4["img"] = [image(A4["fp"], oa) for oa in A4["OA"]]
POINTS["a4"] = A4


def a4_enonce():
    k = A4["s"]
    s = axe(-6.0, 2.7) + lentille(0, 1.0)
    s += marque(-k * A4["fp"], "$F$") + marque(k * A4["fp"], "$F'$")
    s += noeud(0.08, -0.08, "$O$", "leg", "north west")
    for i, oa in enumerate(A4["OA"]):
        s += fleche_obj(k * oa, 0.55, "otInk!75")
        s += noeud(k * oa, -0.1, f"$A_{i + 1}$", "leg", "north")
    s += f"\\draw[otInk!60,line width=0.6pt] ({f(-k * 12)},-0.75) -- ({f(-k * 8)},-0.75);\n"
    s += f"\\draw[otInk!60,line width=0.6pt] ({f(-k * 12)},-0.69) -- ({f(-k * 12)},-0.81);\n"
    s += f"\\draw[otInk!60,line width=0.6pt] ({f(-k * 8)},-0.69) -- ({f(-k * 8)},-0.81);\n"
    s += noeud(-k * 10, -0.85, r"$4{,}0$ cm", "legG", "north")
    return fig(s)


FIGURES["a4_enonce"] = a4_enonce()


def a4_corrige():
    lignes = [[r"$\overline{OA}$ (cm)", r"$\overline{OA'}$ (cm)", r"$\gamma$", "image"]]
    noms = ["réelle, réduite", "réelle, même taille", "réelle, agrandie", "virtuelle, agrandie"]
    for oa, (oap, g), n in zip(A4["OA"], A4["img"], noms):
        lignes.append([f"${nb(oa)}$" if abs(oa) >= 10 else f"${nb(oa, 1)}$", f"${nb(oap, 1)}$" if abs(oap) < 10 else f"${nb(oap)}$",
                       f"${nb(g, 2 if abs(g) < 1 else 1)}$", n])
    s = tableau(0, 0, [1.9, 1.9, 1.3, 3.3], 0.62, lignes, {(i, 3): f"cel,text={VD}" for i in range(1, 5)})
    s += notes(0, -3.3, [(r"$\gamma < 0$ : renversée ; $\gamma > 0$ : droite", "legN"),
                         (r"objet entre $F$ et $O$ : image virtuelle (loupe)", "legG")])
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = {"fp": 6.0, "OA": -3.6, "AB": 1.5, "s": 0.42}
A5["OAp"], A5["g"] = image(A5["fp"], A5["OA"])
POINTS["a5"] = A5


def a5(cor):
    k = A5["s"]
    fp, xa, yb = k * A5["fp"], k * A5["OA"], k * A5["AB"]
    xi, yi = k * A5["OAp"], k * A5["OAp"] / A5["OA"] * A5["AB"]
    s = axe(-4.3, 3.7) + lentille(0, 1.9)
    s += fleche_obj(xa, yb)
    s += noeud(xa, -0.1, "$A$", "leg", "north")
    s += noeud(xa - 0.08, yb - 0.15, "$B$", "leg", "east") if cor else noeud(xa, yb + 0.05, "$B$", "leg", "south")
    s += noeud(0.08, -0.08, "$O$", "leg", "north west")
    if not cor:
        s += marque(-fp, "$F$") + marque(fp, "$F'$")
        return fig(s)
    s += marque(-fp, "$F$") + marque(fp, "$F'$", "south west", 0.04, 0.06)
    # rayon parallèle à l'axe → par F'
    s += seg((xa, yb), (0, yb), R1) + seg((0, yb), sur_droite((0, yb), (fp, 0), 3.5), R1)
    s += seg((0, yb), (xi, yi), R1, fleche=False, tir=True)
    # rayon par O
    s += seg((xa, yb), sur_droite((xa, yb), (0, 0), 3.5), R2)
    s += seg((xa, yb), (xi, yi), R2, fleche=False, tir=True)
    s += fleche_obj(xi, yi, VD, tir=True)
    s += noeud(xi, -0.1, "$A'$", "leg", "north") + noeud(xi - 0.08, yi, "$B'$", LV, "east")
    s += notes(-4.3, -2.1, [(r"image virtuelle, droite, agrandie ($\gamma = 2{,}5$)", LV),
                             ("prolongements en pointillés : aucune lumière réelle", "legG"),
                             ("aucune image sur un écran", "legR")])
    POINTS["a5_fig"] = {"xa": xa, "yb": yb, "xi": xi, "yi": yi, "fp": fp}
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


def construction_reelle(fpr, oar, abf, k, xmax, h_lent, lab_img=True):
    """Objet réel avant F : rayon parallèle (→ F') et rayon par F (→ parallèle), qui se croisent en B'."""
    fp, xa = k * fpr, k * oar
    oap, g = image(fpr, oar)
    xi, yi = k * oap, g * abf
    s = axe(xa - 0.35, xmax + 0.35) + lentille(0, h_lent)
    s += fleche_obj(xa, abf)
    s += noeud(xa, -0.1, "$A$", "leg", "north") + noeud(xa, abf + 0.05, "$B$", "leg", "south")
    s += marque(-fp, "$F$", "north east", -0.04, -0.06) + marque(fp, "$F'$", "south west", 0.04, 0.06)
    s += noeud(0.08, -0.08, "$O$", "leg", "north west")
    s += seg((xa, abf), (0, abf), R1) + seg((0, abf), sur_droite((0, abf), (fp, 0), xmax), R1)
    yl = sur_droite((xa, abf), (-fp, 0), 0)[1]
    s += seg((xa, abf), (0, yl), R3) + seg((0, yl), (xmax, yl), R3)
    s += fleche_obj(xi, yi, VD)
    if lab_img:
        s += noeud(xi + 0.04, 0.06, "$A'$", "leg", "south west") + noeud(xi - 0.06, yi - 0.03, "$B'$", LV, "north east")
    return s, {"fp": fp, "xa": xa, "xi": xi, "yi": yi, "yl": yl, "abf": abf, "oap": oap, "g": g}


def b1():
    s, P = construction_reelle(15, -60, 1.5, 0.09, 2.5, 1.8)
    s += notes(-5.75, -0.95, [(r"$\frac{1}{\overline{OA'}} = \frac{1}{15} - \frac{1}{60} = \frac{3}{60}$", "leg"),
                              (r"$\overline{OA'} = 20$ cm : image réelle", LV),
                              (r"avec $\overline{OA} = +60$ cm : $12$ cm, faux", "legR")], 0.65)
    POINTS["b1"] = P
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    s = "\\draw[otInk!55,line width=0.6pt] (-0.6,0) -- (4.2,0);\n"
    s += fleche_obj(0.4, 1.6) + noeud(0.55, 0.8, r"objet $\overline{AB}$", "leg", "west")
    s += fleche_obj(2.8, -0.8, VD) + noeud(2.95, -0.4, r"image : $\overline{A'B'} = -0{,}5\,\overline{AB}$", LV, "west")
    s += notes(-0.6, -1.15, [(r"$\gamma < 0$ : image renversée", LV),
                             (r"$|\gamma| = 0{,}5$ : deux fois plus petite", "legN"),
                             ("« droite » est faux", "legR")])
    return fig(s)


FIGURES["b2_corrige"] = b2()


def b3():
    s, P = construction_reelle(12, -36, 1.2, 0.12, 2.9, 1.5)
    s += notes(-4.65, -0.9, [(r"$\overline{OA'} = 18$ cm ; $\gamma = \frac{18}{-36} = -0{,}50$", "leg"),
                             (r"$\overline{A'B'} = -0{,}50 \times 3{,}0 = -1{,}5$ cm", LV),
                             ("image renversée, haute de $1{,}5$ cm", LV),
                             ("(hauteurs à l'échelle 0,4 ; distances 0,12)", "legG")], 0.6)
    POINTS["b3"] = P
    return fig(s)


FIGURES["b3_corrige"] = b3()

B4 = {"OA": [-0.40, -0.50, -0.75, -1.0], "fp": 0.25, "kx": 1.2, "ky": 0.85}
B4["pts"] = [(1 / oa, 1 / oa + 1 / B4["fp"]) for oa in B4["OA"]]
POINTS["b4"] = B4


def b4():
    kx, ky = B4["kx"], B4["ky"]
    s = f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] ({f(-3.3 * kx)},0) -- ({f(0.6 * kx)},0);\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,-0.1) -- (0,{f(5.0 * ky)});\n"
    for v in (-3, -2, -1):
        s += f"\\draw[otInk!60,line width=0.6pt] ({f(v * kx)},-0.06) -- ({f(v * kx)},0.06);\n"
        s += noeud(v * kx, -0.1, f"${v}$", "legG", "north")
    for v in (1, 2, 3, 4):
        s += f"\\draw[otInk!60,line width=0.6pt] (-0.06,{f(v * ky)}) -- (0.06,{f(v * ky)});\n"
        s += noeud(0.12, v * ky, f"${v}$", "legG", "west")
    s += noeud(0.65 * kx, 0, r"$\frac{1}{\overline{OA}}$ ($\mathrm{m^{-1}}$)", "leg", "west")
    s += noeud(-0.1, 5.0 * ky, r"$\frac{1}{\overline{OA'}}$ ($\mathrm{m^{-1}}$)", "leg", "east")
    s += fl(-3.0 * kx, 1.0 * ky, 0, 4.0 * ky, "otNavy!70,line width=0.9pt")
    for x, y in B4["pts"]:
        s += point(x * kx, y * ky, "otOrange!85!black", 0.07)
    s += point(0, 4.0 * ky, VD, 0.08)
    s += noeud(0.35, 4.0 * ky, r"$\frac{1}{f'} = 4{,}0\ \mathrm{m^{-1}}$", LV, "west")
    s += notes(-3.3 * kx, -0.7, [("droite de coefficient directeur $1$", "legN"),
                                 (r"ordonnée à l'origine : $\frac{1}{f'}$", "leg"),
                                 (r"$f' = \frac{1}{4{,}0} = 0{,}25$ m $= 25$ cm", LV)], 0.62)
    return fig(s)


FIGURES["b4_corrige"] = b4()

B5 = {"ecran": 16.0, "OA": -48.0, "k": 0.11, "ab": 0.9}
B5["fp"] = 1 / (1 / B5["ecran"] - 1 / B5["OA"])
B5["C_loin"] = 1 / (B5["ecran"] / 100)
B5["C_pres"] = 1 / (B5["fp"] / 100)
POINTS["b5"] = B5


def b5(cor):
    k = B5["k"]
    xa, xe, ab = k * B5["OA"], k * B5["ecran"], B5["ab"]
    s = axe(xa - 0.35, xe + 0.5) + lentille(0, 1.25)
    s += f"\\draw[otInk!55,line width=2.4pt] ({f(xe)},-1.1) -- ({f(xe)},1.1);\n"
    s += noeud(xe + 0.1, 1.1, "écran", "legG", "south west")
    s += fleche_obj(xa, ab) + noeud(xa, ab + 0.05, "objet", "leg", "south")
    s += noeud(0, 1.3, "lentille réglable", "legN", "south")
    if not cor:
        s += f"\\draw[otInk!50,line width=0.5pt] ({f(xa)},-0.08) -- ({f(xa)},-0.7);\n"
        s += cote_h(xa, 0, -0.6) + noeud(xa / 2, -0.7, "$48$ cm", "leg", "north")
        s += tiret(0, -1.3, 0, -1.52) + tiret(xe, -1.15, xe, -1.52)
        s += cote_h(0, xe, -1.45) + noeud(xe / 2, -1.55, "$16$ cm", "leg", "north")
        return fig(s)
    fp = k * B5["fp"]
    g = B5["ecran"] / B5["OA"]
    yi = g * ab
    s += marque(-fp, "$F$", "north east", -0.04, -0.06) + marque(fp, "$F'$", "south west", 0.04, 0.06)
    s += seg((xa, ab), (0, ab), R1) + seg((0, ab), (xe, yi), R1)
    yl = sur_droite((xa, ab), (-fp, 0), 0)[1]
    s += seg((xa, ab), (0, yl), R3) + seg((0, yl), (xe, yl), R3)
    s += f"\\draw[{VD},line width=1.3pt,-{{Stealth[length=2.2mm,width=1.9mm]}}] ({f(xe - 0.08)},0) -- ({f(xe - 0.08)},{f(yi)});\n"
    s += notes(xa - 0.35, -1.45, [(r"loin : $f' = 16$ cm, $C = \frac{1}{0{,}16} = 6{,}25\ \delta$", "legN"),
                                  (r"à $48$ cm : $\frac{1}{f'} = \frac{1}{16} + \frac{1}{48}$", "leg"),
                                  (r"$f' = 12$ cm, $C \approx 8{,}3\ \delta$ : la vergence augmente", LV),
                                  ("image renversée sur l'écran fixe", LV)], 0.62)
    POINTS["b5_fig"] = {"fp": fp, "yi": yi, "yl": yl, "xe": xe}
    return fig(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== quiz 3 : œil et programmes
def oeil(cx, r, xl, demi_l, ep_l):
    s = f"\\filldraw[fill=otSky!12,draw=otInk!50,line width=0.7pt] ({f(cx)},0) circle ({r});\n"
    s += f"\\draw[red!60!black,line width=2.2pt] ([shift={{({f(cx)},0)}}]-40:{r}) arc[start angle=-40,end angle=40,radius={r}];\n"
    s += f"\\filldraw[fill=otSky!45,draw=otNavy!70,line width=0.6pt] ({f(xl)},0) ellipse ({ep_l} and {demi_l});\n"
    return s


def bord(cx, r, p, q):
    """Point où le rayon (p → q, prolongé) atteint la rétine (cercle de centre (cx, 0) et de rayon r)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    a = dx * dx + dy * dy
    b = 2 * (dx * (p[0] - cx) + dy * p[1])
    c = (p[0] - cx) ** 2 + p[1] ** 2 - r * r
    t = (-b + sqrt(b * b - 4 * a * c)) / (2 * a)
    return (p[0] + t * dx, p[1] + t * dy)


def c1():
    cx, r, xl = 2.0, 1.3, 0.85
    P = (2.3, 0.0)
    s = oeil(cx, r, xl, 0.5, 0.1)
    for y in (0.35, -0.35):
        s += seg((-1.4, y), (xl, y), R1)
        fin = bord(cx, r, (xl, y), P)
        s += seg((xl, y), fin, R1, fleche=False)
    s += point(P[0], P[1], VD, 0.07)
    s += noeud(0.72, 0.6, "cristallin", "legN", "south east")
    s += noeud(cx + r + 0.1, 0.55, "rétine", "legR", "west")
    s += notes(-1.4, -1.55, [("œil myope, trop convergent :", "legN"),
                             ("les rayons convergent avant la rétine (point vert)", LV),
                             ("sur la rétine : une tache floue", "legG"),
                             ("correction : un verre divergent", "legG")])
    return fig(s)


FIGURES["c1_corrige"] = c1()


def c2():
    s = ""
    r = 1.0
    for cx, ep, src, titre in [(1.6, 0.06, None, "loin : au repos"), (5.7, 0.16, 3.45, "près : accommode")]:
        xl, xr = cx - 0.9, cx + r
        s += oeil(cx, r, xl, 0.45, ep)
        for y in (0.3, -0.3):
            if src is None:
                s += seg((cx - 2.0, y), (xl, y), R1)
            else:
                s += seg((src, 0), (xl, y), R1)
            s += seg((xl, y), (xr, 0), R1, fleche=False)
        if src is not None:
            s += point(src, 0, "otInk", 0.05)
        s += point(xr, 0, VD, 0.06)
        s += noeud(cx - 0.5, 1.15, titre, "legN", "south")
        s += tiret(xl, -0.5, xl, -1.32) + tiret(xr, -0.05, xr, -1.32)
        s += cote_h(xl, xr, -1.25)
        s += noeud((xl + xr) / 2, -1.35, "$17$ mm", "leg", "north")
    s += notes(-0.4, -2.05, [("distance cristallin-rétine fixe", LV),
                             ("de près, le cristallin se bombe : $f'$ diminue", LV),
                             ("il ne se déplace pas", "legR")])
    return fig(s)


FIGURES["c2_corrige"] = c2()

C3 = {"D": 17.0, "OA": -500.0}
C3["fp"] = 1 / (1 / C3["D"] - 1 / C3["OA"])
POINTS["c3"] = C3
FIGURES["c3_corrige"] = fig(pile([(r"$\overline{OA'} = 17$ mm ; $\overline{OA} = -500$ mm", False),
                                  (r"$\frac{1}{f'} = \frac{1}{\overline{OA'}} - \frac{1}{\overline{OA}} = \frac{1}{17} + \frac{1}{500}$", False, 0.8),
                                  (r"$f' \approx 16{,}4$ mm", True)], 6.6,
                                 lignes=[(r"un peu moins que $17$ mm : le cristallin s'est bombé", "legN"),
                                         (r"$\frac{1}{17} - \frac{1}{500}$ donnerait $17{,}6$ mm : faux", "legR")], pas=0.68))

C4 = {"f": 0.08, "OA": [-0.4, -0.16, -0.1, -0.05]}
C4["img"] = [image(C4["f"], oa) for oa in C4["OA"]]
POINTS["c4"] = C4


def c4():
    lignes = [[r"\texttt{OA}", r"\texttt{OAp}", r"\texttt{g}", "image"]]
    noms = ["réelle, renversée, réduite", "réelle, renversée, même taille", "réelle, renversée, agrandie",
            "virtuelle, droite, agrandie"]
    for oa, (oap, g), n in zip(C4["OA"], C4["img"], noms):
        lignes.append([py(oa), py(round(oap, 3)), py(round(g, 2)), n])
    s = tableau(0, 0, [1.25, 1.4, 1.2, 5.05], 0.6, lignes, {(i, 3): f"cel,text={VD}" for i in range(1, 5)})
    s += notes(0, -3.2, [(r"\texttt{OAp} $> 0$ : image réelle ; $< 0$ : virtuelle", "legN"),
                         (r"\texttt{g} $< 0$ : renversée ; $> 0$ : droite", "legN"),
                         (r"$|$\texttt{g}$| > 1$ : agrandie ; $< 1$ : réduite", "legG")])
    return fig(s)


FIGURES["c4_corrige"] = c4()

C5 = {"D": 0.017, "d": [20, 2.0, 0.40]}
C5["C"] = [1 / C5["D"] + 1 / d for d in C5["d"]]
C5["f"] = [1000 / c for c in C5["C"]]
POINTS["c5"] = C5


def c5():
    lignes = [[r"\texttt{d} (m)", r"$C$ ($\delta$)", r"$f'$ (mm)"]]
    for d, c, fo in zip(C5["d"], C5["C"], C5["f"]):
        lignes.append([f"${nb(d, 0 if d >= 10 else (1 if d >= 1 else 2))}$", f"${nb(c, 1)}$", f"${nb(fo, 2)}$"])
    s = tableau(0, 0, [1.7, 1.7, 1.7], 0.62, lignes, {(3, 1): f"cel,text={VD}", (3, 2): f"cel,text={VD}"})
    s += notes(0, -2.75, [(r"au repos : $C_0 = \frac{1}{0{,}017} \approx 58{,}8\ \delta$", "legG"),
                          ("objet plus proche : $C$ augmente, $f'$ diminue", LV),
                          (r"\texttt{D} fixe : la rétine ne bouge pas", "legN")], 0.62)
    return fig(s)


FIGURES["c5_corrige"] = c5()

# ====================================================================== épreuve : le projecteur de théâtre
EX = {"fp": 15.0, "D": 600.0, "D2": 900.0, "gobo": 2.0}
EX["OA"] = 1 / (1 / EX["D"] - 1 / EX["fp"])
EX["g"] = EX["D"] / EX["OA"]
EX["OA2"] = 1 / (1 / EX["D2"] - 1 / EX["fp"])
EX["g2"] = EX["D2"] / EX["OA2"]
POINTS["ex"] = EX


def ex_enonce():
    xg, xl, xm = 1.4, 2.4, 7.15
    s = f"\\draw[otInk!55,line width=0.6pt] (-0.6,0) -- (4.0,0);\n"
    s += f"\\draw[otInk!55,line width=0.6pt] (4.4,0) -- ({f(xm)},0);\n"
    s += "\\draw[otInk!55,line width=0.6pt] (3.9,-0.15) -- (4.1,0.15);\n\\draw[otInk!55,line width=0.6pt] (4.3,-0.15) -- (4.5,0.15);\n"
    s += f"\\fill[otOrange!14] ({f(xl)},0.55) -- ({f(xm)},1.6) -- ({f(xm)},-1.6) -- ({f(xl)},-0.55) -- cycle;\n"
    s += "\\filldraw[fill=otOrange!35,draw=otOrange!85!black,line width=0.6pt] (0,0) circle (0.28);\n"
    for a in range(0, 360, 45):
        s += fl(0.36 * cos(radians(a)), 0.36 * sin(radians(a)), 0.5 * cos(radians(a)), 0.5 * sin(radians(a)),
                "otOrange!85!black,line width=0.7pt")
    s += f"\\draw[otInk!80,line width=2.2pt] ({f(xg)},-0.45) -- ({f(xg)},0.45);\n"
    s += lentille(xl, 0.75)
    s += f"\\draw[otInk!55,line width=3pt] ({f(xm + 0.1)},-1.8) -- ({f(xm + 0.1)},1.8);\n"
    s += etoile(xm + 0.75, 0.0, 0.5)
    s += noeud(0, -0.6, "lampe", "legG", "north")
    s += noeud(xg, -0.6, "gobo", "legG", "north")
    s += noeud(xl - 0.1, -0.85, "objectif", "legN", "north west")
    s += noeud(xm + 0.1, -1.85, "mur", "legG", "north")
    s += noeud(xg, 0.55, r"$2{,}0$ cm", "leg", "south")
    s += noeud(xm + 0.75, 0.6, "étoile", "legO", "south")
    s += cote_h(xl, xm + 0.1, -2.35)
    s += f"\\draw[otMuted,line width=0.6pt] ({f(xl)},-2.25) -- ({f(xl)},-2.45);\n"
    s += noeud((xl + xm) / 2, -2.45, r"$6{,}0$ m (sans échelle)", "leg", "north")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()

FIGURES["x1_corrige"] = fig(pile([(r"$f' = 15$ cm $= 0{,}15$ m", False),
                                  (r"$C = \frac{1}{f'} = \frac{1}{0{,}15}$", False, 0.8),
                                  (r"$C \approx 6{,}7\ \delta$", True)], 5.0,
                                 lignes=[(r"$\frac{1}{15} \approx 0{,}067$ : $f'$ laissé en cm", "legR")], pas=0.68))

FIGURES["x2_corrige"] = fig(pile([("l'étoile se forme sur le mur", False),
                                  ("la lumière y arrive réellement", False),
                                  ("image recueillie sur un écran", False),
                                  ("image réelle", True)], 5.6,
                                 lignes=[("virtuelle : vue à travers la lentille (loupe)", "legG")]))


def x3():
    s = "\\draw[otInk!55,line width=0.6pt] (-3.3,0) -- (1.6,0);\n\\draw[otInk!55,line width=0.6pt] (2.0,0) -- (3.9,0);\n"
    s += "\\draw[otInk!55,line width=0.6pt] (1.5,-0.15) -- (1.7,0.15);\n\\draw[otInk!55,line width=0.6pt] (1.9,-0.15) -- (2.1,0.15);\n"
    s += lentille(0, 0.9)
    s += "\\draw[otInk!55,line width=3pt] (3.9,-1.0) -- (3.9,1.0);\n"
    s += marque(-2.0, "$F$", "north", 0, -0.1)
    s += fleche_obj(-2.6, 0.55, VD) + noeud(-2.6, 0.6, "gobo", LV, "south")
    s += noeud(0.08, -0.08, "$O$", "leg", "north west")
    s += noeud(3.9, -1.05, "mur", "legG", "north")
    s += tiret(-2.6, -0.08, -2.6, -0.95) + tiret(0, -0.95, 0, -0.95)
    s += cote_h(-2.6, 0, -0.85, VD) + noeud(-1.3, -0.95, r"$15{,}4$ cm", LV, "north")
    s += notes(-3.3, -1.6, [(r"$\frac{1}{\overline{OA}} = \frac{1}{\overline{OA'}} - \frac{1}{f'} = \frac{1}{600} - \frac{1}{15}$", "leg"),
                            (r"$\frac{1}{\overline{OA}} = -\frac{39}{600}$, $\overline{OA} \approx -15{,}4$ cm", LV),
                            ("le gobo est juste avant $F$ (schéma sans échelle)", "legG")], 0.68)
    return fig(s)


FIGURES["x3_corrige"] = x3()

FIGURES["x4_corrige"] = fig(pile([(r"$\gamma = \frac{\overline{OA'}}{\overline{OA}} = \frac{600}{-600/39} = -39$", False, 0.8),
                                  (r"$\overline{A'B'} = -39 \times 2{,}0 = -78$ cm", False),
                                  (r"étoile de $78$ cm de diamètre", True)], 6.0,
                                 lignes=[(r"$\overline{OA} = -15$ cm : $\gamma = -40$ et $80$ cm : faux", "legR")]))


def x5():
    s, P = construction_reelle(1.6, -2.4, 0.6, 1.0, 5.2, 1.4, lab_img=False)
    s = s.replace(noeud(-2.4, -0.1, "$A$", "leg", "north"), noeud(-2.4, -0.1, "$A$", "leg", "north"))
    s = s.replace(noeud(-2.4, 0.65, "$B$", "leg", "south"), noeud(-2.4, 0.65, "gobo", "leg", "south"))
    s += "\\draw[otInk!45,line width=2.6pt] (4.92,-1.7) -- (4.92,1.0);\n"
    s += noeud(4.95, 1.05, "mur", "legG", "south")
    s += noeud(5.05, -0.6, "étoile", LV, "west")
    s += notes(-2.75, -1.95, [("(schéma sans échelle)", "legG"),
                              ("réelle : les rayons se croisent sur le mur", LV),
                              (r"renversée et agrandie : $\gamma = -39$", LV)])
    POINTS["x5"] = P
    return fig(s)


FIGURES["x5_corrige"] = x5()


def x6():
    lignes = [[r"mur (m)", r"$\overline{OA}$ (cm)", r"$\gamma$", "étoile"]]
    for D, oa, g in [(6.0, EX["OA"], EX["g"]), (9.0, EX["OA2"], EX["g2"])]:
        lignes.append([f"${nb(D, 1)}$", f"${nb(oa, 2)}$", f"${nb(g)}$", f"${nb(-g * EX['gobo'])}$ cm"])
    s = tableau(0, 0, [1.8, 1.9, 1.2, 1.7], 0.62, lignes, {(2, 1): f"cel,text={VD}", (2, 3): f"cel,text={VD}"})
    s += notes(0, -2.15, [(r"gobo rapproché de $0{,}13$ cm $= 1{,}3$ mm", LV),
                          (r"étoile d'environ $1{,}2$ m", LV),
                          ("près du foyer, un petit déplacement suffit", "legN")])
    return fig(s)


FIGURES["x6_corrige"] = x6()

FIGURES["x7_corrige"] = fig(pile([(r"au repos : $C_0 = \frac{1}{0{,}017} \approx 58{,}8\ \delta$", False, 0.8),
                                  (r"à $20$ m : $C = \frac{1}{0{,}017} + \frac{1}{20}$", False, 0.8),
                                  (r"$C - C_0 = 0{,}05\ \delta$ : presque rien", True)], 6.0,
                                 lignes=[("à $20$ m, l'objet est presque « à l'infini »", "legN")]))

X8 = {"f": 0.15, "D": [3.0, 6.0, 12.0]}
X8["OA"] = [1 / (1 / D - 1 / X8["f"]) for D in X8["D"]]
X8["g"] = [D / oa for D, oa in zip(X8["D"], X8["OA"])]
POINTS["x8"] = X8


def x8():
    lignes = [[r"\texttt{D} (m)", r"$\overline{OA}$ (cm)", r"$\gamma$"]]
    for D, oa, g in zip(X8["D"], X8["OA"], X8["g"]):
        lignes.append([py(D), f"${nb(100 * round(oa, 4), 2)}$", py(round(g))])
    s = tableau(0, 0, [1.6, 2.0, 1.4], 0.62, lignes, {(i, 1): f"cel,text={VD}" for i in range(1, 4)})
    s += notes(0, -2.75, [(r"$|\overline{OA}|$ se rapproche de $f' = 15$ cm", LV),
                          (r"$|\gamma|$ augmente : étoile plus grande", LV),
                          (r"\texttt{g} $< 0$ : renversée ; \texttt{D} $> 0$ : réelle", "legN")])
    return fig(s)


FIGURES["x8_corrige"] = x8()
