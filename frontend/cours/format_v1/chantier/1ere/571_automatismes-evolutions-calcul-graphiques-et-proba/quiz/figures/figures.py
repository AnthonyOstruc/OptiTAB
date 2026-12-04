# -*- coding: utf-8 -*-
r"""Figures du quiz « Automatismes » (mathématiques Première, notion 571).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Barres d'évolution, chaînes de coefficients, carré découpé, tableau de signes, courbe de g sur quadrillage,
diagramme en boîte, barres de notes, tableau croisé, arbres (outils/quiz_arbres.py), carré des proportions,
diagramme en barres de l'épreuve, grille de 100, parabole du bénéfice. Valeurs calculées ici, relues par
verif_quiz.py (POINTS). Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ;
aucun texte posé sur un trait (les graduations des quadrillages sont au bord, loin des courbes).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "outils"))
from quiz_arbres import arbre  # noqa: E402

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt},
  tabT/.style={otMuted,line width=0.6pt},
  axe/.style={otInk,line width=0.7pt,-{Stealth[length=2.2mm]}},
  grille/.style={otRule,line width=0.4pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"


def f(v):
    return f"{v:.3f}"


def fr(v, nd=4):
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def tableau(lignes, larg, h=0.62, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={OR}"
            elif i == 0 or j == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def legende(x, y, items, pas=0.46, c=0.26):
    s = ""
    for i, (rem, cont, t, st) in enumerate(items):
        yy = y - pas * i
        s += f"\\draw[{cont},fill={rem},line width=0.5pt] ({f(x)},{f(yy)}) rectangle ({f(x + c)},{f(yy - c)});\n"
        s += f"\\node[{st},anchor=west] at ({f(x + c + 0.1)},{f(yy - c / 2)}) {{{t}}};\n"
    return s


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def chaine(valeurs, coefs, derniere_verte=True, w=0.95, L=0.78, y=0.0):
    """Boîtes de valeurs reliées par des flèches ; le coefficient est écrit au-dessus de chaque flèche."""
    s, x = "", w / 2
    for i, v in enumerate(valeurs):
        vert = derniere_verte and i == len(valeurs) - 1
        s += boite(x, y, v, "otGreen!20" if vert else "white", VD if vert else "otNavy", f"cel,text={VD}" if vert else "cel", w)
        if i < len(coefs):
            x0, x1 = x + w / 2 + 0.05, x + w / 2 + L - 0.05
            s += f"\\draw[fl] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"
            s += noeud((x0 + x1) / 2, y + 0.12, coefs[i], "petit,text=otNavy", "south")
            x += w + L
    return s, x + w / 2


def barres_evol(vals, etiq, coefs, ech, larg=0.9, pas=2.0, ajout=None):
    """Barres verticales (valeurs vals, hauteur × ech), flèches entre les barres avec le coefficient au-dessus."""
    s = ""
    for i, (v, e) in enumerate(zip(vals, etiq)):
        x0 = i * pas
        h = v * ech
        s += f"\\draw[otNavy,fill=otNavy!14,line width=0.6pt] ({f(x0)},0) rectangle ({f(x0 + larg)},{f(h)});\n"
        s += noeud(x0 + larg / 2, h + 0.08, e, "cel", "south")
    s += f"\\draw[otInk,line width=0.6pt] (-0.2,0) -- ({f((len(vals) - 1) * pas + larg + 0.2)},0);\n"
    for i, c in enumerate(coefs):
        xa, xb = i * pas + larg + 0.12, (i + 1) * pas - 0.12
        ya = 0.45 * max(vals) * ech
        s += f"\\draw[fl] ({f(xa)},{f(ya)}) -- ({f(xb)},{f(ya)});\n" + noeud((xa + xb) / 2, ya + 0.1, c, "petit,text=otNavy", "south")
    return s


# ====================================================================== quiz 1
# a1 : 45 € → 50,40 € (hausse en vert)
_a1 = (45, 45 * 1.12)
_e1 = 0.06
_c = barres_evol([45, 45], [r"$45$ €", ""], [r"$\times 1{,}12$"], _e1)
_c += f"\\draw[{VD},fill=otGreen!35,line width=0.6pt] (2.0,{f(45 * _e1)}) rectangle (2.9,{f(_a1[1] * _e1)});\n"
_c += noeud(2.45, _a1[1] * _e1 + 0.08, r"$50{,}40$ €", f"cel,text={VD}", "south")
_c += noeud(3.0, (45 + _a1[1]) / 2 * _e1, r"$+5{,}40$ €", f"petit,text={VD}", "west")
FIGURES["a1_corrige"] = fig(_c + notes(-0.2, -0.15, [
    (r"$45 \times 1{,}12 = 45 + 5{,}40 = 50{,}40$ €", "legV"),
    (r"la hausse : $12\,\%$ de $45$, soit $5{,}40$ €", "legG")]))
POINTS["a1"] = {"avant": 45, "apres": round(_a1[1], 2)}

# a2 : 100 → 60 → 84
_v2 = [100, 100 * 0.6, 100 * 0.6 * 1.4]
_e2 = 0.024
_c = barres_evol(_v2, ["$100$", "$60$", ""], [r"$\times 0{,}6$", r"$\times 1{,}4$"], _e2, larg=0.8, pas=1.85)
_c += noeud(2 * 1.85 + 0.4, _v2[2] * _e2 / 2, "$84$", f"cel,text={VD}")
_c += f"\\draw[{OR},line width=0.8pt,dash pattern=on 3pt off 2pt] (-0.2,{f(100 * _e2)}) -- ({f(2 * 1.85 + 0.9)},{f(100 * _e2)});\n"
_c += noeud(2 * 1.85 + 0.95, (_v2[2] + 100) / 2 * _e2, r"$-16\,\%$", f"petit,text={OR}", "west")
FIGURES["a2_corrige"] = fig(_c + notes(-0.2, -0.15, [
    (r"$0{,}6 \times 1{,}4 = 0{,}84$ : $84 < 100$", "legV"),
    (r"baisse globale de $16\,\%$ (pointillés : $100$)", "legV")]))
POINTS["a2"] = {"valeurs": [round(v, 6) for v in _v2]}

# a3 : ? × 0,85 = 255 ; 255 ÷ 0,85 = 300
_c = boite(0.6, 0, "$300$ €", "otGreen!20", VD, f"cel,text={VD}", 1.1) + boite(4.2, 0, "$255$ €", w=1.1)
_c += "\\draw[fl] (1.2,0.12) -- (3.6,0.12);\n" + noeud(2.4, 0.2, r"baisse : $\times 0{,}85$", "petit,text=otNavy", "south")
_c += f"\\draw[{VD},line width=0.8pt,-{{Stealth[length=2.2mm]}}] (3.6,-0.12) -- (1.2,-0.12);\n"
_c += noeud(2.4, -0.2, r"retour : $\div 0{,}85$", f"petit,text={VD}", "north")
FIGURES["a3_corrige"] = fig(_c + notes(-0.05, -0.75, [
    (r"$255 \div 0{,}85 = 300$", "legV"),
    (r"contrôle : $300 \times 0{,}85 = 255$", "legG")]))
POINTS["a3"] = {"depart": 255 / 0.85}

# a4 : carré de côté x + 7 découpé
_X, _S = 2.3, 1.15
_c = ""
for (x0, y0, w, h, rem, t) in [(0, 0, _X, _X, "otNavy!10", "$x^2$"), (_X, 0, _S, _X, "otGreen!18", "$7x$"),
                               (0, -_S, _X, _S, "otGreen!18", "$7x$"), (_X, -_S, _S, _S, "otOrange!18", "$49$")]:
    _c += f"\\draw[otNavy,fill={rem},line width=0.7pt] ({f(x0)},{f(y0)}) rectangle ({f(x0 + w)},{f(y0 + h)});\n"
    _c += noeud(x0 + w / 2, y0 + h / 2, t, f"cel,text={VD}" if t == "$7x$" else "cel")
_c += noeud(_X / 2, _X + 0.08, "$x$", "legN", "south") + noeud(_X + _S / 2, _X + 0.08, "$7$", "legN", "south")
_c += noeud(-0.1, _X / 2, "$x$", "legN", "east") + noeud(-0.1, -_S / 2, "$7$", "legN", "east")
FIGURES["a4_corrige"] = fig(_c + notes(-0.5, -_S - 0.15, [
    (r"$(x + 7)^2 = x^2 + 2 \times 7x + 49$", "legV"),
    (r"$= x^2 + 14x + 49$ (deux rectangles $7x$)", "legV")]))
POINTS["a4"] = {"aires": ["x^2", "7x", "7x", "49"]}

# a5 : tableau de signes de (x − 1)(x − 6), colonnes = intervalles
T5 = [["$x$", r"${]}{-\infty}\,;1{[}$", r"${]}1\,;6{[}$", r"${]}6\,;+\infty{[}$"],
      ["$x - 1$", "$-$", "$+$", "$+$"],
      ["$x - 6$", "$-$", "$-$", "$+$"],
      ["produit", "$+$", "$-$", "$+$"]]
_t, _xd, _yb = tableau(T5, [1.5, 1.6, 1.35, 1.6], h=0.58, verts={(3, 2)})
FIGURES["a5_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"$(x - 1)(x - 6) < 0$ entre $1$ et $6$", "legV"),
    (r"$-(x + 3)(x - 2)$ : $a = -1$, négatif dehors", "legO")]))
POINTS["a5"] = {"signes": {"x-1": "-++", "x-6": "--+", "produit": "+-+"}}

# ====================================================================== quiz 2
# b1, b2 : g(x) = x² + 2x − 1 sur [−4 ; 2], quadrillage x ∈ [−5 ; 3], y ∈ [−3 ; 8]
_gx, _gy = 0.7, 0.38
XG0, XG1, YG0, YG1 = -5, 3, -3, 8


def G(x, y):
    return (x - XG0) * _gx, (y - YG0) * _gy


def g(x):
    return x * x + 2 * x - 1


def repere_g():
    s = ""
    for k in range(XG0, XG1 + 1):
        a, b = G(k, YG0), G(k, YG1)
        s += f"\\draw[grille] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n"
        if k != XG0:
            s += noeud(a[0], a[1] - 0.06, f"${k}$", "petit,text=otMuted", "north")
    for k in range(YG0, YG1 + 1):
        a, b = G(XG0, k), G(XG1, k)
        s += f"\\draw[grille] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n"
        s += noeud(a[0] - 0.08, a[1], f"${k}$", "petit,text=otMuted", "east")
    a, b = G(XG0, 0), G(XG1 + 0.4, 0)
    s += f"\\draw[axe] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n"
    a, b = G(0, YG0), G(0, YG1 + 0.6)
    s += f"\\draw[axe] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n"
    return s


def courbe_g(x0, x1, style, n=80):
    pts = [G(x0 + (x1 - x0) * i / n, g(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return f"\\draw[{style}] plot coordinates {{" + " ".join(f"({f(a)},{f(b)})" for a, b in pts) + "};\n"


_lab_g = noeud(*G(0.85, 6.3), r"$\mathcal{C}_g$", "cel,text=otNavy")
FIGURES["b1_enonce"] = fig(repere_g() + courbe_g(-4, 2, "otNavy,line width=1.2pt") + _lab_g)
_c = repere_g() + courbe_g(-4, 2, "otNavy,line width=1.2pt") + _lab_g
a, b = G(XG0, 2), G(XG1, 2)
_c += f"\\draw[{VD},line width=1.0pt,dash pattern=on 4pt off 2pt] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n"
_c += noeud(*G(2.5, 2.15), "$y = 2$", f"petit,text={VD},fill=white,inner sep=1pt", "south")
for xs in (-3, 1):
    p, q = G(xs, 2), G(xs, YG0)
    _c += f"\\draw[{VD},line width=0.8pt,dash pattern=on 1.5pt off 1.5pt] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"
    _c += f"\\fill[{VD}] ({f(p[0])},{f(p[1])}) circle (2.3pt);\n"
FIGURES["b1_corrige"] = fig(_c + notes(-0.4, -0.5, [
    (r"$g(x) = 2$ : abscisses $-3$ et $1$", "legV")]))
POINTS["b1"] = {"solutions": [x for x in range(-4, 3) if g(x) == 2]}

_c = repere_g() + courbe_g(-4, 2, "otNavy,line width=1.2pt") + _lab_g + courbe_g(-1, 0, f"{VD},line width=2.6pt", 20)
for xs in (-1, 0):
    p = G(xs, g(xs))
    _c += f"\\fill[{VD}] ({f(p[0])},{f(p[1])}) circle (2.2pt);\n"
FIGURES["b2_corrige"] = fig(_c + notes(-0.4, -0.5, [
    (r"sur $[-1\,;0]$ : la courbe monte de $-2$ à $-1$", "legV"),
    (r"et reste sous l'axe : $g(x) < 0$", "legV")]))
POINTS["b2"] = {"g(-1)": g(-1), "g(0)": g(0)}

# b3 : A(−2 ; 7), B(4 ; −2)
_bx, _by = 0.6, 0.36
XB0, XB1, YB0, YB1 = -3, 5, -3, 8


def H(x, y):
    return (x - XB0) * _bx, (y - YB0) * _by


_c = ""
for k in range(XB0, XB1 + 1):
    a, b = H(k, YB0), H(k, YB1)
    _c += f"\\draw[grille] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n" + (noeud(a[0], a[1] - 0.06, f"${k}$", "petit,text=otMuted", "north") if k != XB0 else "")
for k in range(YB0, YB1 + 1):
    a, b = H(XB0, k), H(XB1, k)
    _c += f"\\draw[grille] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n" + noeud(a[0] - 0.08, a[1], f"${k}$", "petit,text=otMuted", "east")
for p, q in ((H(XB0, 0), H(XB1 + 0.4, 0)), (H(0, YB0), H(0, YB1 + 0.6))):
    _c += f"\\draw[axe] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"
A_, B_ = (-2, 7), (4, -2)
p, q = H(-2.6, 7.9), H(4.6, -2.9)
_c += f"\\draw[otNavy,line width=1.0pt] ({f(p[0])},{f(p[1])}) -- ({f(q[0])},{f(q[1])});\n"
c1, c2, c3 = H(*A_), H(4, 7), H(*B_)
_c += f"\\draw[{VD},line width=1.1pt,-{{Stealth[length=2mm]}}] ({f(c1[0])},{f(c1[1])}) -- ({f(c2[0])},{f(c2[1])});\n"
_c += f"\\draw[{VD},line width=1.1pt,-{{Stealth[length=2mm]}}] ({f(c2[0])},{f(c2[1])}) -- ({f(c3[0])},{f(c3[1])});\n"
_c += noeud((c1[0] + c2[0]) / 2 + 0.3, c1[1] + 0.06, "$+6$", f"cel,text={VD}", "south")
_c += noeud(c2[0] + 0.1, (c2[1] + c3[1]) / 2 + 0.6, "$-9$", f"cel,text={VD}", "west")
for (pt, nom, anc, dx, dy) in ((A_, "$A$", "south west", 0.08, 0.06), (B_, "$B$", "north east", -0.08, -0.06)):
    h = H(*pt)
    _c += f"\\fill[otNavy] ({f(h[0])},{f(h[1])}) circle (2.2pt);\n" + noeud(h[0] + dx, h[1] + dy, nom, "cel,text=otNavy", anc)
FIGURES["b3_corrige"] = fig(_c + notes(-0.4, -0.5, [
    (r"$m = \frac{-9}{6} = -\frac{3}{2} = -1{,}5$", "legV"),
    (r"la droite descend : $m < 0$", "legG")], pas=0.6))
POINTS["b3"] = {"A": A_, "B": B_, "dx": 6, "dy": -9}

# b4 : diagramme en boîte 5 / 12 / 20 / 28 / 45
_q = {"min": 5, "Q1": 12, "Me": 20, "Q3": 28, "max": 45}
_e4 = 0.12


def boite_moustaches(annote):
    s = "\\draw[axe] (-0.1,0) -- (6.3,0);\n"
    for v in range(0, 51):
        h = 0.1 if v % 5 == 0 else 0.05
        s += f"\\draw[otInk,line width=0.5pt] ({f(v * _e4)},{f(h)}) -- ({f(v * _e4)},{f(-h)});\n"
        if v % 5 == 0:
            s += noeud(v * _e4, -0.14, f"${v}$", "petit,text=otMuted", "north")
    y0, y1 = 0.45, 1.05
    x = {k: v * _e4 for k, v in _q.items()}
    s += f"\\draw[otNavy,fill=otNavy!12,line width=0.8pt] ({f(x['Q1'])},{f(y0)}) rectangle ({f(x['Q3'])},{f(y1)});\n"
    s += f"\\draw[otNavy,line width=1.4pt] ({f(x['Me'])},{f(y0)}) -- ({f(x['Me'])},{f(y1)});\n"
    ym = (y0 + y1) / 2
    s += f"\\draw[otNavy,line width=0.8pt] ({f(x['min'])},{f(ym)}) -- ({f(x['Q1'])},{f(ym)});\n"
    s += f"\\draw[otNavy,line width=0.8pt] ({f(x['Q3'])},{f(ym)}) -- ({f(x['max'])},{f(ym)});\n"
    for k in ("min", "max"):
        s += f"\\draw[otNavy,line width=0.8pt] ({f(x[k])},{f(ym - 0.18)}) -- ({f(x[k])},{f(ym + 0.18)});\n"
    if annote:
        for k, t in (("min", "min"), ("Q1", "$Q_1$"), ("Me", "Me"), ("Q3", "$Q_3$"), ("max", "max")):
            s += noeud(x[k], y1 + 0.08, t, f"petit,text={VD}", "south")
        s += f"\\draw[{VD},line width=0.8pt] ({f(x['Q1'])},1.55) -- ({f(x['Q1'])},1.65) -- ({f(x['Q3'])},1.65) -- ({f(x['Q3'])},1.55);\n"
        s += noeud(x["Me"], 1.7, r"écart interquartile : $28 - 12 = 16$", f"petit,text={VD}", "south")
    return s


_unite4 = noeud(6.35, 0.12, "minutes", "petit,text=otMuted", "south east")
FIGURES["b4_enonce"] = fig(boite_moustaches(False) + _unite4)
FIGURES["b4_corrige"] = fig(boite_moustaches(True) + _unite4
                            + notes(-0.1, -0.55, [(r"étendue : $45 - 5 = 40$ minutes", "legV"),
                                                  (r"au moins $75\,\%$ des valeurs $\le Q_3 = 28$", "legV")]))
POINTS["b4"] = dict(_q)

# b5 : cinq notes de moyenne 11, puis 17
_n5 = [11] * 5 + [17]
_e5 = 0.15
_c = ""
for i, v in enumerate(_n5):
    x0 = i * 0.85
    rem, cont = ("otGreen!25", VD) if i == 5 else ("otNavy!14", "otNavy")
    _c += f"\\draw[{cont},fill={rem},line width=0.6pt] ({f(x0)},0) rectangle ({f(x0 + 0.55)},{f(v * _e5)});\n"
    _c += noeud(x0 + 0.275, 0.35, f"${v}$", f"cel,text={VD}" if i == 5 else "cel")
_c += "\\draw[otInk,line width=0.6pt] (-0.15,0) -- (5.1,0);\n"
_c += f"\\draw[otMuted,line width=0.8pt,dash pattern=on 3pt off 2pt] (-0.15,{f(11 * _e5)}) -- (5.1,{f(11 * _e5)});\n"
_c += noeud(-0.2, 11 * _e5, "$11$", "petit,text=otMuted", "east")
_c += f"\\draw[{VD},line width=1.0pt,dash pattern=on 4pt off 2pt] (-0.15,{f(12 * _e5)}) -- (5.1,{f(12 * _e5)});\n"
_c += noeud(5.15, 12 * _e5, "$12$", f"petit,text={VD}", "west")
FIGURES["b5_corrige"] = fig(_c + notes(-0.4, -0.15, [
    (r"somme : $5 \times 11 + 17 = 72$", "legG"),
    (r"moyenne : $72 \div 6 = 12$ (vert)", "legV"),
    (r"excédent $17 - 11 = 6$ : $+1$ par note", "legV")]))
POINTS["b5"] = {"notes": _n5}

# ====================================================================== quiz 3
# c1 : tableau du zoo, colonne T
TZ = [["", "$T$", r"$\overline{T}$", "Total"],
      ["$A$", "$30$", "$70$", "$100$"],
      [r"$\overline{A}$", "$20$", "$130$", "$150$"],
      ["Total", "$50$", "$200$", "$250$"]]
_t, _xd, _yb = tableau(TZ, [1.2, 1.1, 1.1, 1.1], verts={(1, 1), (2, 1), (3, 1)})
FIGURES["c1_corrige"] = fig(_t + notes(-0.05, _yb - 0.15, [
    (r"parmi les $50$ venus en train : $30$ abonnés", "legV"),
    (r"$P_T(A) = \frac{30}{50} = 0{,}6$", "legV")]))
POINTS["c1"] = {"AT": 30, "T": 50, "A": 100, "total": 250}

# c2 : arbre 0,8 / 0,35 / 0,1
A, NA, B, NB = "A", r"\overline{A}", "B", r"\overline{B}"
C2 = [(A, "0{,}8", [(B, "0{,}35", []), (NB, "0{,}65", [])]),
      (NA, "0{,}2", [(B, "0{,}1", []), (NB, "0{,}9", [])])]
FIGURES["c2_enonce"], _ = arbre(C2)
_code, _ = arbre(C2, vert=lambda ch: ch[-1] == B,
                 feuille=lambda ch: {(A, B): "$0{,}28$", (NA, B): "$0{,}02$"}.get(tuple(ch), ""))
FIGURES["c2_corrige"] = _code.replace("\\end{tikzpicture}", notes(-0.1, -1.35, [
    (r"$P(B) = 0{,}28 + 0{,}02 = 0{,}3$", "legV")]) + "\\end{tikzpicture}")
POINTS["c2"] = {"PA": 0.8, "PAB": 0.35, "PAbB": 0.1}

# c3 : 60 % × 35 %
_W, _Hc = 5.2, 2.4
_c = f"\\draw[otNavy,line width=0.7pt] (0,0) rectangle ({f(_W)},{f(_Hc)});\n"
_c += f"\\fill[otNavy!10] (0,0) rectangle ({f(0.6 * _W)},{f(_Hc)});\n"
_c += f"\\draw[{VD},fill=otGreen!35,line width=0.7pt] (0,0) rectangle ({f(0.6 * _W)},{f(0.35 * _Hc)});\n"
_c += f"\\draw[otNavy,line width=0.7pt] ({f(0.6 * _W)},0) -- ({f(0.6 * _W)},{f(_Hc)});\n"
_c += f"\\draw[otNavy,line width=0.7pt] (0,0) rectangle ({f(_W)},{f(_Hc)});\n"
_c += noeud(0.3 * _W, _Hc + 0.08, r"$60\,\%$ : un vélo", "petit,text=otNavy", "south")
_c += noeud(0.8 * _W, _Hc + 0.08, r"$40\,\%$", "petit,text=otMuted", "south")
_c += noeud(0.3 * _W, 0.175 * _Hc, r"$21\,\%$", f"cel,text={VD}")
_c += noeud(-0.08, 0.175 * _Hc, r"$35\,\%$", f"petit,text={VD}", "east")
_c += noeud(0.3 * _W, 0.68 * _Hc, "vélo, pas au travail", "petit,text=otNavy")
FIGURES["c3_corrige"] = fig(_c + notes(-0.65, -0.15, [
    (r"$35\,\%$ de $60\,\%$ : $0{,}35 \times 0{,}6 = 0{,}21$", "legV")]))
POINTS["c3"] = {"produit": 0.35 * 0.6}

# c4 : 100 → 110 → 121 → 96,8
_v4 = [100, 110, 121, 96.8]
_c, _xd = chaine([f"${fr(v)}$" for v in _v4], [r"$\times 1{,}1$", r"$\times 1{,}1$", r"$\times 0{,}8$"])
FIGURES["c4_corrige"] = fig(_c + notes(-0.05, -0.45, [
    (r"$1{,}1^2 \times 0{,}8 = 0{,}968$", "legV"),
    (r"$0{,}968 - 1 = -0{,}032$ : baisse de $3{,}2\,\%$", "legV")]))
POINTS["c4"] = {"valeurs": _v4}

# c5 : trois contrôles et la droite qui descend
_K = [("Bornes", r"une probabilité est entre $0$ et $1$"),
      ("Sens d'une évolution", r"après une baisse, la valeur diminue"),
      ("Sens d'une droite", r"elle descend : $m < 0$ (ci-dessous)")]
_c = ""
for k, (nom, ph) in enumerate(_K):
    y0 = -1.0 * k
    _c += f"\\draw[otRule,fill=otSky!60,line width=0.6pt,rounded corners=3pt] (0,{f(y0)}) rectangle (6.2,{f(y0 - 0.88)});\n"
    _c += noeud(0.12, y0 - 0.05, nom, "legN", "north west") + noeud(0.12, y0 - 0.45, ph, f"leg,text={VD}", "north west")
_oy = -3.35
_c += f"\\draw[axe] (0.2,{f(_oy - 1.6)}) -- (2.6,{f(_oy - 1.6)});\n\\draw[axe] (0.4,{f(_oy - 1.75)}) -- (0.4,{f(_oy + 0.15)});\n"
_c += f"\\draw[{OR},line width=1.1pt] (0.4,{f(_oy - 0.1)}) -- (2.2,{f(_oy - 1.18)});\n"
_c += f"\\fill[otNavy] (0.4,{f(_oy - 0.1)}) circle (2pt);\n\\fill[otNavy] (2.2,{f(_oy - 1.18)}) circle (2pt);\n"
_c += noeud(0.5, _oy - 0.05, r"$(0\,;5)$", "petit,text=otNavy", "south west")
_c += noeud(2.3, _oy - 1.1, r"$(3\,;2)$", "petit,text=otNavy", "south west")
_c += noeud(2.2, _oy - 0.2, r"$m = -1$, pas $1$", f"cel,text={VD}", "west")
FIGURES["c5_corrige"] = fig(_c)
POINTS["c5"] = {"m": (2 - 5) / (3 - 0)}

# ====================================================================== épreuve : salle d'escalade
_seances = [1, 2, 3, 4, 5]
_eff = [6, 10, 14, 12, 8]
_ey = 0.2


def diagramme(verts=(), cumul=False):
    s = ""
    for k in range(0, 17, 2):
        s += f"\\draw[grille] (0,{f(k * _ey)}) -- (5.4,{f(k * _ey)});\n" + noeud(-0.08, k * _ey, f"${k}$", "petit,text=otMuted", "east")
    for i, (v, e) in enumerate(zip(_seances, _eff)):
        x0 = 0.4 + i * 1.0
        rem, cont = ("otGreen!35", VD) if v in verts else ("otNavy!18", "otNavy")
        s += f"\\draw[{cont},fill={rem},line width=0.6pt] ({f(x0)},0) rectangle ({f(x0 + 0.6)},{f(e * _ey)});\n"
        s += noeud(x0 + 0.3, -0.08, f"${v}$", "cel", "north")
    s += "\\draw[axe] (0,0) -- (5.6,0);\n\\draw[axe] (0,0) -- (0,3.55);\n"
    s += noeud(-0.08, -0.14, "séances", "petit,text=otMuted", "north east")
    s += noeud(0.1, 3.55, "effectif", "petit,text=otMuted", "north west")
    if cumul:
        cum = 0
        s += noeud(-0.08, -0.75, "cumul", "petit,text=otMuted", "east")
        for i, e in enumerate(_eff):
            cum += e
            s += noeud(0.7 + i * 1.0, -0.75, f"${cum}$", f"cel,text={VD}" if _seances[i] == 3 else "cel")
    return s


FIGURES["ex_enonce"] = fig(diagramme())
FIGURES["x4_corrige"] = fig(diagramme(verts=(3,), cumul=True) + notes(-0.6, -1.1, [
    (r"$25^{\mathrm{e}}$ et $26^{\mathrm{e}}$ valeurs : dans la barre « $3$ »", "legV"),
    (r"médiane : $3$ ; moyenne : $\frac{156}{50} = 3{,}12$", "legG")]))
FIGURES["x5_corrige"] = fig(diagramme(verts=(4, 5)) + notes(-0.6, -0.6, [
    (r"au moins $4$ séances : $12 + 8 = 20$", "legV"),
    (r"$\frac{20}{50} = 0{,}4$, soit $40\,\%$", "legV")]))
POINTS["epreuve"] = {"seances": _seances, "effectifs": _eff}

_c = barres_evol([12, 12], [r"$12$ €", ""], [r"$\times 1{,}25$"], 0.17)
_c += f"\\draw[{VD},fill=otGreen!35,line width=0.6pt] (2.0,{f(12 * 0.17)}) rectangle (2.9,{f(15 * 0.17)});\n"
_c += noeud(2.45, 15 * 0.17 + 0.08, r"$15$ €", f"cel,text={VD}", "south") + noeud(3.0, 13.5 * 0.17, r"$+3$ €", f"petit,text={VD}", "west")
FIGURES["x1_corrige"] = fig(_c + notes(-0.2, -0.15, [
    (r"$\frac{3}{12} = 0{,}25$ : hausse de $25\,\%$", "legV"),
    (r"on divise par la valeur de départ, $12$", "legG")], pas=0.58))

_c, _xd = chaine(["$15$ €", "$12$ €"], [r"$\times 0{,}8$"], w=1.1, L=1.4)
FIGURES["x2_corrige"] = fig(_c + notes(-0.05, -0.45, [
    (r"$\frac{12}{15} = 0{,}8 = \frac{1}{1{,}25}$", "legV"),
    (r"$0{,}8 - 1 = -0{,}2$ : baisse de $20\,\%$", "legV")], pas=0.62))

_c, _xd = chaine([r"$2\,500$", r"$2\,700$", r"$2\,916$"], [r"$\times 1{,}08$", r"$\times 1{,}08$"], w=1.2, L=0.95)
FIGURES["x3_corrige"] = fig(_c + notes(-0.05, -0.45, [
    (r"$2\,500 \times 1{,}08^2 = 2\,500 \times 1{,}1664$", "legV"),
    (r"$= 2\,916$ grimpeurs", "legV")]))
POINTS["x3"] = {"valeurs": [2500, 2500 * 1.08, 2500 * 1.08 ** 2]}

C, NC, S, NS = "C", r"\overline{C}", "S", r"\overline{S}"
X6 = [(C, "0{,}4", [(S, "0{,}6", []), (NS, "0{,}4", [])]),
      (NC, "0{,}6", [(S, "0{,}1", []), (NS, "0{,}9", [])])]
_code, _ = arbre(X6, vert=lambda ch: ch[-1] == S,
                 feuille=lambda ch: {(C, S): "$0{,}24$", (NC, S): "$0{,}06$"}.get(tuple(ch), ""))
FIGURES["x6_corrige"] = _code.replace("\\end{tikzpicture}", notes(-0.1, -1.35, [
    (r"$P(S) = 0{,}24 + 0{,}06 = 0{,}3$", "legV")]) + "\\end{tikzpicture}")
POINTS["x6"] = {"PC": 0.4, "PCS": 0.6, "PnCS": 0.1}

# x7 : 100 grimpeurs : 24 C∩S (vert), 6 C̄∩S (orange)
_c = ""
for k in range(100):
    i, j = divmod(k, 10)
    x, y = j * 0.42, -i * 0.42
    rem, cont = ("otGreen!45", VD) if k < 24 else (("otOrange!35", "otOrange!85!black") if k < 30 else ("white", "otRule"))
    _c += f"\\draw[{cont},fill={rem},line width=0.5pt] ({f(x)},{f(y)}) rectangle ({f(x + 0.34)},{f(y - 0.34)});\n"
FIGURES["x7_corrige"] = fig(_c + legende(0.0, -4.35, [
    ("otGreen!45", VD, r"carte et souvent : $24$", "legV"),
    ("otOrange!35", "otOrange!85!black", r"sans carte, souvent : $6$", "legO")]) + notes(-0.05, -5.35, [
    (r"parmi les $30$ : $\frac{24}{30} = 0{,}8$", "legV")]))
POINTS["x7"] = {"CS": 24, "nCS": 6}

# x8 : B(x) = −(x − 8)(x − 20) sur [5 ; 25]
_ex, _ey8 = 0.27, 0.022


def Bf(x):
    return -(x - 8) * (x - 20)


def K(x, y):
    return (x - 5) * _ex, y * _ey8


def arc(x0, x1, style, n=60):
    pts = [K(x0 + (x1 - x0) * i / n, Bf(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return f"\\draw[{style}] plot coordinates {{" + " ".join(f"({f(a)},{f(b)})" for a, b in pts) + "};\n"


_c = f"\\draw[axe] ({f(K(4.5, 0)[0])},0) -- ({f(K(26, 0)[0])},0);\n"
_c += arc(5, 8, f"{OR},line width=1.1pt,dash pattern=on 4pt off 2pt") + arc(20, 25, f"{OR},line width=1.1pt,dash pattern=on 4pt off 2pt")
_c += arc(8, 20, f"{VD},line width=1.4pt")
for r_, anc, dx in ((8, "north west", 0.12), (20, "north east", -0.12)):
    p = K(r_, 0)
    _c += f"\\fill[{VD}] ({f(p[0])},0) circle (2.3pt);\n" + noeud(p[0] + dx, -0.06, f"${r_}$", f"cel,text={VD}", anc)
p = K(12, Bf(12))
_c += f"\\fill[otNavy] ({f(p[0])},{f(p[1])}) circle (2.2pt);\n" + noeud(p[0] - 0.08, p[1] + 0.08, r"$B(12) = 32$", "petit,text=otNavy", "south east")
_c += noeud(K(26, 0)[0], 0.08, r"$x$ (€)", "petit,text=otMuted", "south east")
FIGURES["x8_corrige"] = fig(_c + notes(-0.05, K(25, Bf(25))[1] - 0.1, [
    (r"vert : $B(x) > 0$ entre $8$ et $20$", "legV"),
    (r"orange : $B(x) < 0$ à l'extérieur", "legO")]))
POINTS["x8"] = {"racines": [8, 20], "B12": Bf(12)}

for _nom in ("b1_enonce", "b4_enonce", "c2_enonce", "ex_enonce"):
    assert "otGreen" not in FIGURES[_nom] and "legV" not in FIGURES[_nom], _nom
