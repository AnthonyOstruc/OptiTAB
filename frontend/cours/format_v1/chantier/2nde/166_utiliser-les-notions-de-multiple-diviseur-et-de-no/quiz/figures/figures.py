# -*- coding: utf-8 -*-
r"""Figures du quiz « Utiliser les notions de multiple, diviseur et de nombre premier » (mathématiques Seconde,
notion 166).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Toutes les valeurs sont calculées ici (sommes de chiffres, divisions euclidiennes, diviseurs, décompositions,
multiples, algorithme d'Euclide, damier) et exportées dans POINTS, contrôlées par verif_quiz.py. Barres et salles à
l'échelle. Énoncé (salle) sans vert ; corrigés complétés en vert foncé ; aucun texte sur un trait.
"""
from math import gcd

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
LO = "leg,text=otOrange!85!black"
OR = "otOrange!85!black"
BL = "otNavy"
FLECHE = "-{Stealth[length=1.6mm]}"
DFLECHE = "{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def m(n):
    """Entier écrit à la française : 1 176 → 1\\,176."""
    s = f"{n:,}".replace(",", "\\,")
    return s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(x, y, t, w, h=0.55, style="neutre"):
    cadres = {"neutre": ("fill=white,draw=otNavy!60", "cel"), "vert": (f"fill=otGreen!16,draw={VD}", CV),
              "gris": ("fill=otNavy!6,draw=otMuted", "cel,text=otMuted"),
              "orange": (f"fill=otOrange!12,draw={OR}", f"cel,text={OR}")}
    cadre, stc = cadres[style]
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, ecart=0.32):
    s, y = "", 0.0
    for i, (t, st, h) in enumerate(items):
        yc = y - h / 2
        s += boite(0, yc, t, w, h, st)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    return s


def tableau(x0, y0, larg, h, lignes, styles=None, fonds=None):
    styles, fonds = styles or {}, fonds or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for (i, j), coul in fonds.items():
        s += f"\\fill[{coul}] ({f(xs[j])},{f(y0 - (i + 1) * h)}) rectangle ({f(xs[j + 1])},{f(y0 - i * h)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, "\\strut " + t, st)
    return s, xs


def echelle(divisions, x0=0.0, h=0.46, verts=()):
    """Échelle de divisions successives : n | p ; divisions = [(n, p), …, (1, None)]."""
    s = ""
    n_l = len(divisions)
    s += f"\\draw[otInk!70,line width=0.6pt] ({f(x0)},0.2) -- ({f(x0)},{f(-(n_l - 1) * h - 0.2)});\n"
    for i, (n, p) in enumerate(divisions):
        y = -i * h
        s += noeud(x0 - 0.15, y, f"${m(n)}$", "cel", "east")
        if p is not None:
            s += noeud(x0 + 0.15, y, f"${p}$", CV if p in verts else "cel", "west")
    return s


def facteurs(lignes, verts, w=0.6, pas=0.78, dy=1.05, x0=1.6):
    """Lignes de facteurs premiers alignés en colonnes ; colonnes communes reliées en vert."""
    s = ""
    for r, (nom, cols) in enumerate(lignes):
        y = -r * dy
        s += noeud(x0 - 0.2, y, nom, "cel", "east")
        for c, p in enumerate(cols):
            if p is not None:
                s += boite(x0 + w / 2 + c * pas, y, f"${p}$", w, 0.5, "vert" if c in verts else "neutre")
    for c in verts:
        x = x0 + w / 2 + c * pas
        s += f"\\draw[{VD},line width=0.8pt,dash pattern=on 2pt off 1.5pt] ({f(x)},-0.25) -- ({f(x)},{f(-dy + 0.25)});\n"
    return s


def salle(L, l, k, pas_x=None, pas_y=None, coul_grille="otGreen!45", fond="otNavy!5", cadre="otNavy"):
    s = f"\\filldraw[fill={fond},draw={cadre},line width=1pt] (0,0) rectangle ({f(L * k)},{f(l * k)});\n"
    if pas_x:
        x = pas_x
        while x < L - 1e-9:
            s += f"\\draw[{coul_grille},line width=0.4pt] ({f(x * k)},0) -- ({f(x * k)},{f(l * k)});\n"
            x += pas_x
    if pas_y:
        y = pas_y
        while y < l - 1e-9:
            s += f"\\draw[{coul_grille},line width=0.4pt] (0,{f(y * k)}) -- ({f(L * k)},{f(y * k)});\n"
            y += pas_y
    return s


def cotes(L, l, k, tL, tl, st="leg"):
    s = f"\\draw[otMuted,line width=0.6pt,{DFLECHE}] (0,-0.3) -- ({f(L * k)},-0.3);\n"
    s += noeud(L * k / 2, -0.38, tL, st, "north")
    s += f"\\draw[otMuted,line width=0.6pt,{DFLECHE}] ({f(L * k + 0.3)},0) -- ({f(L * k + 0.3)},{f(l * k)});\n"
    s += noeud(L * k + 0.38, l * k / 2, tl, st, "west")
    return s


def chiffres(n):
    return [int(c) for c in str(n)]


def diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def decomposition(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def ppcm(a, b):
    return a * b // gcd(a, b)


# ================================================================ quiz 1
A1 = [5271, 4815, 6344, 4409]


def a1_corrige():
    lignes = [["nombre", "somme des chiffres", "multiple de $9$ ?"]]
    styles = {}
    for i, n in enumerate(A1, start=1):
        c = chiffres(n)
        som = sum(c)
        ok = som % 9 == 0
        lignes.append([f"${m(n)}$", "$" + " + ".join(map(str, c)) + f" = {som}$", "oui" if ok else "non"])
        if ok:
            styles.update({(i, j): CV for j in range(3)})
    s, _ = tableau(0, 0, [1.5, 3.6, 2.6], 0.55, lignes, styles)
    s += noeud(3.85, -2.95, f"${m(4815)} = 9 \\times {4815 // 9}$", LV, "north")
    POINTS["a1"] = [(n, sum(chiffres(n))) for n in A1]
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()


def barre(y, morceaux, k, h=0.5):
    """Barre découpée : morceaux = [(longueur, style, texte)]."""
    s, x = "", 0.0
    for lg, st, t in morceaux:
        cadre = {"bleu": "fill=otNavy!14,draw=otNavy!70", "vert": f"fill=otGreen!22,draw={VD}",
                 "orange": f"fill=otOrange!20,draw={OR}", "gris": "fill=otNavy!5,draw=otMuted"}[st]
        s += f"\\filldraw[{cadre},line width=0.5pt] ({f(x)},{f(y - h / 2)}) rectangle ({f(x + lg * k)},{f(y + h / 2)});\n"
        if t:
            s += noeud(x + lg * k / 2, y, t, CV if st == "vert" else ("cel,text=" + OR if st == "orange" else "cel"))
        x += lg * k
    return s


def a2_corrige():
    k = 0.027
    s = noeud(0, 0.62, "proposé : $15$ groupes de $15$, reste $22$", LO, "south west")
    s += barre(0.3, [(15, "bleu", "")] * 15 + [(22, "orange", "")], k, 0.42)
    s += noeud(15 * 15 * k + 11 * k, -0.02, "$22 \\geq 15$", LO, "north")
    y = -1.25
    s += noeud(0, y + 0.32, "division euclidienne : $16$ groupes de $15$, reste $7$", LV, "south west")
    s += barre(y, [(15, "bleu", "")] * 16 + [(7, "vert", "")], k, 0.42)
    s += noeud(247 * k, y - 0.3, "reste $7 < 15$", LV, "north east")
    s += noeud(0, y - 0.3, "$247 = 15 \\times 16 + 7$", LV, "north west")
    POINTS["a2"] = divmod(247, 15)
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    d = diviseurs(196)
    w, pas = 0.72, 0.84
    X = lambda i: i * pas  # noqa: E731
    s = ""
    for i, v in enumerate(d):
        centre = v * v == 196
        s += boite(X(i), 0, f"${v}$", w, 0.5, "vert" if centre else "neutre")
    for i in range(len(d) // 2):
        j = len(d) - 1 - i
        hauteur = 0.45 + 0.32 * (len(d) // 2 - i)
        s += (f"\\draw[otNavy!70,line width=0.7pt] ({f(X(i))},0.25) .. controls ({f(X(i))},{f(0.25 + hauteur)}) and "
              f"({f(X(j))},{f(0.25 + hauteur)}) .. ({f(X(j))},0.25);\n")
    s += noeud(X(4), -0.45, "$14 \\times 14$ : un seul diviseur", LV, "north")
    s += noeud(X(4), -0.95, "$4$ paires $+ 1 = 9$ diviseurs", LV, "north")
    POINTS["a3"] = d
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

A4 = [("$4n + 2$", lambda n: 4 * n + 2, "pair, jamais\\\\multiple de $4$"),
      ("$(2n + 1)^{2}$", lambda n: (2 * n + 1) ** 2, "impair"),
      ("$n + 5$", lambda n: n + 5, "selon $n$"),
      ("$(2n)^{2}$", lambda n: (2 * n) ** 2, "multiple de $4$")]


def a4_corrige():
    lignes = [["", "$n = 0$", "$1$", "$2$", "$3$", "nature"]]
    styles = {}
    for i, (nom, fn, nat) in enumerate(A4, start=1):
        lignes.append([nom] + [f"${fn(n)}$" for n in range(4)] + [nat])
        styles[(i, 5)] = CV
    s, _ = tableau(0, 0, [1.55, 0.85, 0.65, 0.65, 0.65, 2.35], 0.78, lignes, styles)
    POINTS["a4"] = [[fn(n) for n in range(4)] for _, fn, _ in A4]
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()


def a5_corrige():
    ns = [1, 3, 5, 7, 9]
    lignes = [["$n$"] + [f"${n}$" for n in ns], ["$n^{2} - 1$"] + [f"${n * n - 1}$" for n in ns],
              ["$= 8 \\times$"] + [f"${(n * n - 1) // 8}$" for n in ns]]
    styles = {(2, j): CV for j in range(6)}
    s, _ = tableau(0, 0, [1.6] + [0.85] * 5, 0.6, lignes, styles)
    s += noeud(3.7, -2.05, "toujours un multiple de $8$ pour $n$ impair", LV, "north")
    POINTS["a5"] = [(n, n * n - 1) for n in ns]
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================ quiz 2
def b1_corrige():
    ps = [2, 3, 5, 7, 11]
    lignes = [["diviseur $p$"] + [f"${p}$" for p in ps], ["reste de $127 \\div p$"] + [f"${127 % p}$" for p in ps]]
    s, _ = tableau(0, 0, [2.7] + [0.75] * 5, 0.6, lignes)
    s += noeud(3.2, -1.45, "$13^{2} = 169 > 127$ : on peut s'arrêter", "leg", "north")
    s += noeud(3.2, -1.95, "aucun reste nul : $127$ est premier", LV, "north")
    POINTS["b1"] = [127 % p for p in ps]
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()

B2 = [(3, 5), (7, 11), (2, 3)]


def b2_corrige():
    lignes = [["somme", "résultat", "parité"]]
    styles = {}
    for i, (a, b) in enumerate(B2, start=1):
        lignes.append([f"${a} + {b}$", f"${a + b}$", "pair" if (a + b) % 2 == 0 else "impair"])
        if (a + b) % 2:
            styles.update({(i, j): CV for j in range(3)})
    s, _ = tableau(0, 0, [1.8, 1.6, 1.6], 0.55, lignes, styles)
    s += noeud(2.5, -2.4, "contre-exemple : $2$ est premier et pair", LV, "north")
    POINTS["b2"] = [a + b for a, b in B2]
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def ladder(n):
    out = []
    for p in decomposition(n):
        out.append((n, p))
        n //= p
    out.append((1, None))
    return out


def b3_corrige():
    s = echelle(ladder(1176), x0=1.3, verts=(2,))
    s += noeud(2.6, -1.4, "$1\\,176 = 2^{3} \\times 3 \\times 7^{2}$", LV, "west")
    s += noeud(2.6, -1.95, "trois divisions par $2$ : $a = 3$", LV, "west")
    POINTS["b3"] = decomposition(1176)
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    s = facteurs([("$330 =$", [2, 3, 5, 11]), ("$462 =$", [2, 3, 7, 11])], verts=(0, 1, 3))
    s += noeud(0.0, -1.75, "plus grand diviseur commun : $2 \\times 3 \\times 11 = 66$", LV, "north west")
    s += noeud(0.0, -2.35, "$\\dfrac{330}{462} = \\dfrac{5 \\times 66}{7 \\times 66} = \\dfrac{5}{7}$", LV, "north west")
    POINTS["b4"] = (decomposition(330), decomposition(462), gcd(330, 462))
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    k = 0.085
    s = ""
    rangs = [(18, 1.5, OR, "premier arroseur : toutes les $18$ min"), (24, 0.0, BL, "second arroseur : toutes les $24$ min")]
    for pas, y, coul, titre in rangs:
        s += f"\\draw[otInk!60,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- ({f(80 * k)},{f(y)});\n"
        s += noeud(0, y + 0.55 if y > 0 else y - 0.55, titre, "leg,text=" + coul, "south west" if y > 0 else "north west")
        t = 0
        while t <= 78:
            commun = t % 18 == 0 and t % 24 == 0
            s += f"\\fill[{VD if commun else coul}] ({f(t * k)},{f(y)}) circle (0.08);\n"
            if 0 < t:
                s += noeud(t * k, y + 0.12 if y > 0 else y - 0.12, f"${t}$", LV if commun else "leg",
                           "south" if y > 0 else "north")
            t += pas
    s += f"\\draw[{VD},line width=0.9pt,dash pattern=on 3pt off 2pt] ({f(72 * k)},0.15) -- ({f(72 * k)},1.35);\n"
    s += noeud(72 * k - 0.12, 0.75, "ensemble\\\\à $72$ min", LV, "east")
    s += noeud(0, 0.75, "départ\\\\commun", "legG", "west")
    POINTS["b5"] = ppcm(18, 24)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3
def c1_corrige():
    k = 0.045
    s = noeud(-0.15, 0, "$132$", "cel", "east") + barre(0, [(88, "bleu", "$88$"), (44, "vert", "$44$")], k)
    s += noeud(0, 0.32, "$132 = 88 \\times 1 + 44$", "leg", "south west")
    s += noeud(-0.15, -1.3, "$88$", "cel", "east") + barre(-1.3, [(44, "vert", "$44$"), (44, "vert", "$44$")], k)
    s += noeud(0, -0.98, "$88 = 44 \\times 2 + 0$", "leg", "south west")
    s += noeud(-0.6, -1.75, "dernier reste non nul : $44$ lots\\\\un lot $= 3$ crayons $+ 2$ gommes", LV, "north west")
    POINTS["c1"] = (gcd(132, 88), 132 // gcd(132, 88), 88 // gcd(132, 88))
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    k = 0.135
    s = f"\\draw[otInk!70,line width=0.7pt,{FLECHE}] (-0.1,0) -- ({f(50 * k)},0);\n"
    for v in range(0, 49, 12):
        s += f"\\draw[otInk!70,line width=0.6pt] ({f(v * k)},-0.1) -- ({f(v * k)},0.1);\n"
    for v in range(4, 49, 4):
        s += f"\\fill[{VD if v % 6 == 0 else BL}] ({f(v * k)},0.45) circle (0.07);\n"
    for v in range(6, 49, 6):
        s += f"\\fill[{VD if v % 4 == 0 else OR}] ({f(v * k)},-0.45) circle (0.07);\n"
    for v in range(12, 49, 12):
        s += f"\\draw[{VD},line width=0.7pt] ({f(v * k)},0.36) -- ({f(v * k)},-0.36);\n"
    s += noeud(0, 1.0, "multiples de $4$", "leg,text=otNavy", "south west")
    s += noeud(0, -0.62, "multiples de $6$", f"leg,text={OR}", "north west")
    for v in (12, 24, 36, 48):
        s += noeud(v * k, 0.55, f"${v}$", LV, "south")
    s += noeud(3.2, -1.25, "multiples communs : $12$, $24$, $36$, $48$\\\\$12$ et $36$ ne sont pas divisibles par $24$", LV, "north")
    POINTS["c2"] = [v for v in range(1, 49) if v % 4 == 0 and v % 6 == 0]
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()

FIGURES["c3_corrige"] = fig(pile([
    ("$1\\,000 = 37 \\times 27 + 1$\\\\\\texttt{b // a} vaut $27$ ; \\texttt{b \\% a} vaut $1$", "neutre", 0.95),
    ("\\texttt{m} $= 27 \\times 37 = 999 \\leq 1\\,000$", "vert", 0.55),
    ("multiple suivant : $28 \\times 37 = 1\\,036 > 1\\,000$", "gris", 0.55)], 7.2))
POINTS["c3"] = ((1000 // 37) * 37, 1000 // 37, 1000 % 37)


def c4_corrige():
    s = facteurs([("$52 =$", [2, 2, 13]), ("$78 =$", [2, 3, 13])], verts=(0, 2))
    s += noeud(0.0, -1.75, "partage : $2 \\times 13 = 26$", LV, "north west")
    s += noeud(0.0, -2.3, "rendez-vous : $2^{2} \\times 3 \\times 13 = 156$", LV, "north west")
    s += noeud(0.0, -2.85, "$\\dfrac{52}{78} = \\dfrac{2 \\times 26}{3 \\times 26} = \\dfrac{2}{3}$", LV, "north west")
    POINTS["c4"] = (gcd(52, 78), ppcm(52, 78), divmod(78, 52))
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$n(n + 1)(n + 2)$", lambda n: n * (n + 1) * (n + 2), lambda v: v % 3 == 0),
      ("$2n + 1$", lambda n: 2 * n + 1, lambda v: v > 1 and all(v % d for d in range(2, v))),
      ("$n^{2} + 1$", lambda n: n * n + 1, lambda v: v % 2 == 1),
      ("$10n + 25$", lambda n: 10 * n + 25, lambda v: v % 5 == 0),
      ("$n^{3} - n$", lambda n: n ** 3 - n, lambda v: v % 2 == 0)]


def c5_corrige():
    ns = range(6)
    lignes = [["$n$"] + [f"${n}$" for n in ns] + ["toujours ?"]]
    styles, fonds = {}, {}
    verdicts = []
    for i, (nom, fn, test) in enumerate(C5, start=1):
        vals = [fn(n) for n in ns]
        ok = [test(v) for v in vals]
        tout = all(ok)
        verdicts.append(tout)
        lignes.append([nom] + [f"${v}$" for v in vals] + ["oui" if tout else "non"])
        styles[(i, 7)] = CV if tout else f"cel,text={OR}"
        for j, o in enumerate(ok, start=1):
            if not o:
                fonds[(i, j)] = "otOrange!22"
                styles[(i, j)] = f"cel,text={OR}"
    s, _ = tableau(0, 0, [2.1] + [0.66] * 6 + [1.85], 0.55, lignes, styles, fonds)
    s += noeud(3.85, -3.5,"cases orange : contre-exemples", f"leg,text={OR}", "north")
    POINTS["c5"] = verdicts
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : carreler une salle
KS = 0.017
FIGURES["ex_enonce"] = fig(salle(390, 270, KS) + cotes(390, 270, KS, "$390$ cm", "$270$ cm"))
POINTS["salle"] = (390, 270)


def x1_corrige():
    s = salle(390, 270, KS, 15, 15)
    s += cotes(390, 270, KS, f"${390 // 15}$ dalles de $15$ cm", f"${270 // 15}$\\\\dalles", LV)
    POINTS["x1"] = (390 % 15, 270 % 15, 390 // 15, 270 // 15)
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    k = 0.017
    s = noeud(-0.15, 0, "$390$", "cel", "east") + barre(0, [(270, "bleu", "$270$"), (120, "vert", "$120$")], k)
    s += noeud(-0.15, -0.8, "$270$", "cel", "east") + barre(-0.8, [(270, "bleu", "$270 \\times 1$")], k)
    s += noeud(0, -1.35, "$390 = 270 \\times 1 + 120$, avec $0 \\leq 120 < 270$", LV, "north west")
    POINTS["x2"] = divmod(390, 270)
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = echelle(ladder(270), x0=1.0, verts=(2, 3, 5))
    s += noeud(2.2, -1.0, "$270 = 2 \\times 3^{3} \\times 5$", LV, "west")
    s += noeud(2.2, -1.55, "chaque facteur est premier", "leg", "west")
    POINTS["x3"] = decomposition(270)
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    s = facteurs([("$390 =$", [2, 3, None, None, 5, 13]), ("$270 =$", [2, 3, 3, 3, 5, None])], verts=(0, 1, 4))
    s += noeud(0.0, -1.75, "facteurs communs : $2 \\times 3 \\times 5 = 30$", LV, "north west")
    s += noeud(0.0, -2.3, "$390 = 30 \\times 13$ et $270 = 30 \\times 9$", "leg", "north west")
    POINTS["x4"] = gcd(390, 270)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    s = salle(390, 270, KS, 30, 30)
    s += cotes(390, 270, KS, "$13$ dalles par rangée", "$9$\\\\rangées", LV)
    s += noeud(390 * KS / 2, -0.95, "$13 \\times 9 = 117$ dalles", LV, "north")
    POINTS["x5"] = (390 // 30) * (270 // 30)
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    c = 0.4
    nx, ny = 13, 9
    s = ""
    noires = 0
    for i in range(nx):
        for j in range(ny):
            noire = (i + j) % 2 == 0
            noires += noire
            s += (f"\\filldraw[fill={'otInk!72' if noire else 'white'},draw=otMuted,line width=0.3pt] "
                  f"({f(i * c)},{f(j * c)}) rectangle ({f((i + 1) * c)},{f((j + 1) * c)});\n")
    s += f"\\draw[otNavy,line width=1pt] (0,0) rectangle ({f(nx * c)},{f(ny * c)});\n"
    s += f"\\draw[{VD},line width=1.2pt] ({f(-0.04)},{f(-0.04)}) rectangle ({f(nx * c + 0.04)},{f(c + 0.04)});\n"
    s += noeud(nx * c / 2, -0.15, "rangée de $13$ dalles : la $1^{\\text{re}}$ et la $13^{\\text{e}}$ sont noires", LV, "north")
    s += noeud(nx * c / 2, -0.7, f"${noires}$ noires et ${nx * ny - noires}$ blanches : $117$ est impair", LV, "north")
    POINTS["x6"] = (noires, nx * ny - noires)
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    a, b = 390, 270
    lignes = [["tour", "\\texttt{a}", "\\texttt{b}", "\\texttt{a \\% b}"]]
    tour = 1
    while b != 0:
        lignes.append([f"${tour}$", f"${a}$", f"${b}$", f"${a % b}$"])
        a, b = b, a % b
        tour += 1
    lignes.append(["fin", f"${a}$", f"${b}$", ""])
    n = len(lignes) - 1
    styles = {(n, 0): CV, (n, 1): CV, (n, 2): CV}
    s, _ = tableau(0, 0, [1.2, 1.3, 1.3, 1.6], 0.55, lignes, styles)
    s += noeud(2.7, -0.55 * (n + 1) - 0.15, f"\\texttt{{b}} vaut $0$ : le programme affiche \\texttt{{a}} $= {a}$", LV, "north")
    POINTS["x7"] = a
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    k = 0.016
    s = salle(420, 285, k, 30, 30, coul_grille="otNavy!35")
    s += f"\\fill[otOrange!30,opacity=0.8] (0,{f(270 * k)}) rectangle ({f(420 * k)},{f(285 * k)});\n"
    s += f"\\draw[otNavy,line width=1pt] (0,0) rectangle ({f(420 * k)},{f(285 * k)});\n"
    s += cotes(420, 285, k, "$420$ cm $= 30 \\times 14$", "$285$ cm")
    s += noeud(420 * k / 2, 285 * k + 0.08, "bande de $15$ cm : dalles de $30$ cm à couper", f"leg,text={OR}", "south")
    s += noeud(420 * k / 2, -0.95, "$285 = 30 \\times 9 + 15$ ; dalles de $15$ cm : $28 \\times 19$", LV, "north")
    POINTS["x8"] = (divmod(285, 30), gcd(420, 285))
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
