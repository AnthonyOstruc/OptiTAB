# -*- coding: utf-8 -*-
r"""Figures du quiz « Proportionnalité et pourcentages » (5e, notion 271).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : tableau() de proportionnalité avec flèches et coefficient) ;
ajoute des tableaux à cases, des barres de pourcentage (quarts, hausse, remise), une grille de tomates, une
carte avec règle graduée et l'extrait du plan du parc (épreuve : la sortie au parc de loisirs).
Énoncés sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé sur un trait ;
largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from decimal import Decimal
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig271_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
ptab = _c.tableau
FT = r"\otMedium\fontsize{8}{10}\selectfont"


def f(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


def nb(v, dec=None):
    """Nombre exact → écriture française ; dec = 2 pour un prix non entier ($11{,}20$)."""
    v = Fr(v)
    if v.denominator == 1:
        s = str(v.numerator)
        if abs(v.numerator) >= 1000:
            s = "{:,}".format(v.numerator).replace(",", r"\,")
        return s
    if dec:
        c = v * 10 ** dec
        assert c.denominator == 1
        return "%d{,}%0*d" % (c.numerator // 10 ** dec, dec, c.numerator % 10 ** dec)
    d = Decimal(v.numerator) / Decimal(v.denominator)
    s = format(d.normalize(), "f")
    assert Fr(s) == v, v
    return s.replace(".", "{,}")


def pic(*L):
    out = []
    for x in L:
        if isinstance(x, list):
            out += x
        elif x:
            out.append(x)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]"] + out + [r"\end{tikzpicture}"])


def ajoute(fig, *L):
    fin = r"\end{tikzpicture}"
    assert fig.endswith(fin)
    return fig[: -len(fin)] + "\n".join(L) + "\n" + fin


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def gtab(entetes, lignes, larg, h=0.62, verts=(), oranges=()):
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for (i, j) in verts:
        L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for (i, j) in oranges:
        L.append(r"\fill[otOrange!14] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-n * h)))
    for j, e in enumerate(entetes):
        L.append(r"\node[text=otNavy,font=%s] at (%s,%s) {%s};" % (FT, f((X[j] + X[j + 1]) / 2), f(-h / 2), e))
    for i, ligne in enumerate(lignes):
        for j, v in enumerate(ligne):
            c = VD if (i, j) in verts else (OR if (i, j) in oranges else INK)
            L.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f((X[j] + X[j + 1]) / 2), f(-(i + 1.5) * h), v))
    return "\n".join(L), X[-1], -n * h


def blocs(liste, y=0.0, H=.62):
    """Barre horizontale : liste de (largeur, fond, bord, texte) ; renvoie (lignes, bords)."""
    L, x, bords = [], 0.0, [0.0]
    for w, fond, bord, t in liste:
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(x), f(y), f(x + w), f(y + H)))
        if t:
            L.append(r"\node[text=otInk,font=\otMedium\fontsize{8.5}{10}\selectfont] at (%s,%s) {%s};" % (f(x + w / 2), f(y + H / 2), t))
        x += w
        bords.append(x)
    return L, bords


def accolade(x0, x1, y, dessus, texte, coul=INK, style="accol"):
    if dessus:
        return [r"\draw[%s] (%s,%s) -- (%s,%s);" % (style, f(x0 + .03), f(y + .12), f(x1 - .03), f(y + .12)),
                T((x0 + x1) / 2, y + .42, texte, "south", coul)]
    return [r"\draw[%s] (%s,%s) -- (%s,%s);" % (style, f(x1 - .03), f(y - .12), f(x0 + .03), f(y - .12)),
            T((x0 + x1) / 2, y - .42, texte, "north", coul)]


VERT_FOND, ORANGE_FOND, BLEU_FOND = "otGreen!30", "otOrange!22", "otSky"


def quarts(total, unite, k, haut, bas, note=None, note_c=OR):
    """Barre en 4 quarts de total/4 ; k quarts verts ; accolades au-dessus (haut) et sous les k quarts (bas)."""
    q = Fr(total, 4)
    w = 1.45
    L, B = blocs([(w, VERT_FOND if i < k else BLEU_FOND, VD if i < k else NAVY, (r"$%s$ %s" % (nb(q), unite)).strip()) for i in range(4)])
    L += accolade(0, B[-1], .62, True, haut)
    L += accolade(0, B[k], 0, False, bas, VD, "accolV")
    if note:
        L.append(T(0, -1.15, note, "north west", note_c))
    return L


# ====================================================================== quiz 1 : reconnaître, quatrième proportionnelle
A1 = ([2, 3, 5], [Fr(13), Fr("19.5"), Fr("32.5")])     # noix : 6,50 € le kg
VALEURS["a1"] = A1
_ent1 = ("masse (kg)", "prix (€)")
FIGURES["a1_enonce"] = ptab(_ent1, tuple(nb(m) for m in A1[0]), tuple(nb(p) for p in A1[1]), w0=2.0, w=1.0)
_k1 = A1[1][0] / A1[0][0]
assert all(p / m == _k1 for m, p in zip(*A1))
FIGURES["a1_corrige"] = ajoute(ptab(_ent1, tuple(nb(m) for m in A1[0]), tuple(nb(p) for p in A1[1]), coef=nb(_k1), coef_vert=True, w0=2.0, w=1.0),
                               T(0, -1.75, r"$%s \div %s = %s$ ; $%s \div %s = %s$ ;" % (nb(A1[1][0]), nb(A1[0][0]), nb(_k1), nb(A1[1][1]), nb(A1[0][1]), nb(_k1)), "north west", VD),
                               T(0, -2.35, r"$%s \div %s = %s$ : quotients égaux" % (nb(A1[1][2]), nb(A1[0][2]), nb(_k1)), "north west", VD))
A2 = (6, Fr("6.6"), 10)       # 6 croissants : 6,60 €
VALEURS["a2"] = A2
_u2 = A2[1] / A2[0]
FIGURES["a2_corrige"] = ajoute(ptab(("croissants", "prix (€)"), (str(A2[0]), "1", str(A2[2])), (nb(A2[1], 2), nb(_u2, 2), nb(_u2 * A2[2], 2)),
                                    coef=nb(_u2), coef_vert=True, w0=2.0, w=1.05, vertes={(1, 1), (1, 2)},
                                    haut=[(0, 1, r"\div %d" % A2[0]), (1, 2, r"\times %d" % A2[2])],
                                    bas=[(0, 1, r"\div %d" % A2[0], True), (1, 2, r"\times %d" % A2[2], True)]),
                               T(0, -2.4, r"un croissant : $%s \div %d = %s$ €" % (nb(A2[1], 2), A2[0], nb(_u2, 2)), "north west", VD),
                               T(0, -3.0, r"$%d$ croissants : $%d \times %s = %s$ €" % (A2[2], A2[2], nb(_u2, 2), nb(_u2 * A2[2])), "north west", VD))
A3 = [("gommes : $0{,}80$ € pièce", r"oui : $\times 0{,}80$", True), ("taille et âge d’un enfant", "non", False),
      ("VTC : $3$ € fixes", "non", False), ("périmètre du carré", r"oui : $\times 4$", True), ("cycliste à $15$ km/h", r"oui : $\times 15$", True)]
VALEURS["a3"] = [ok for _, _, ok in A3]


def a3():
    t, W, H = gtab(["situation", "proportionnelle ?"], [[s, r] for s, r, _ in A3], [3.6, 2.7],
                   verts=[(i, 1) for i, (_, _, ok) in enumerate(A3) if ok], oranges=[(i, 1) for i, (_, _, ok) in enumerate(A3) if not ok])
    return pic(t, T(0, H - .25, r"VTC : $1$ km coûte $3 + 1{,}5 = 4{,}5$ €,", "north west", OR),
               T(0, H - .85, r"$2$ km coûtent $3 + 3 = 6$ €, et non $2 \times 4{,}5 = 9$ €", "north west", OR))


FIGURES["a3_corrige"] = a3()
A4 = (4, 18, 10)          # 18 L en 4 min ; 10 min ?
VALEURS["a4"] = A4
FIGURES["a4_enonce"] = ptab(("durée (min)", "volume (L)"), (str(A4[0]), str(A4[2])), (str(A4[1]), "?"), w0=2.2, w=1.1)
_u4 = Fr(A4[1], A4[0])
FIGURES["a4_corrige"] = ajoute(ptab(("durée (min)", "volume (L)"), (str(A4[0]), "1", str(A4[2])), (str(A4[1]), nb(_u4), nb(_u4 * A4[2])),
                                    coef=nb(_u4), coef_vert=True, w0=2.2, w=1.0, vertes={(1, 1), (1, 2)},
                                    haut=[(0, 1, r"\div %d" % A4[0]), (1, 2, r"\times %d" % A4[2])],
                                    bas=[(0, 1, r"\div %d" % A4[0], True), (1, 2, r"\times %d" % A4[2], True)]),
                               T(0, -2.4, r"$%d \div %d = %s$ L par minute ;" % (A4[1], A4[0], nb(_u4)), "north west", VD),
                               T(0, -3.0, r"$%d \times %s = %s$ L en $%d$ min" % (A4[2], nb(_u4), nb(_u4 * A4[2]), A4[2]), "north west", VD))
A5 = ((3, Fr("4.2")), (5, Fr(7)))     # 3 bouteilles 4,20 € ; 5 bouteilles 7 €
VALEURS["a5"] = A5


def a5():
    (n1, p1), (n2, p2) = A5
    lignes = [[r"$%d$" % (n1 + n2), r"$%d + %d$" % (n1, n2), r"$%s + %s$" % (nb(p1, 2), nb(p2)), r"$%s$ €" % nb(p1 + p2, 2)],
              [r"$%d$" % (n2 - n1), r"$%d - %d$" % (n2, n1), r"$%s - %s$" % (nb(p2), nb(p1, 2)), r"$%s$ €" % nb(p2 - p1, 2)],
              [r"$%d$" % (n1 * n2), r"$%d \times %d$" % (n1, n2), r"$%d \times %s$" % (n1, nb(p2)), r"$%s$ €" % nb(n1 * p2)],
              [r"$%d$" % (2 * n2), r"$2 \times %d$" % n2, r"$2 \times %s$" % nb(p2), r"$%s$ €" % nb(2 * p2)]]
    t, W, H = gtab(["bouteilles", "à partir de", "calcul", "prix"], lignes, [1.5, 1.7, 1.9, 1.35], verts=[(i, 3) for i in range(4)])
    return pic(t, T(0, .3, r"$%d$ bouteilles : $%s$ € ; $%d$ bouteilles : $%s$ €" % (n1, nb(p1, 2), n2, nb(p2)), "south west", NAVY))


FIGURES["a5_corrige"] = a5()

# ====================================================================== quiz 2 : pourcentages, échelles
B1 = (13, 20)
VALEURS["b1"] = B1


def b1():
    k, n = B1
    L = []
    for i in range(n):
        x, y = (i % 10) * .6 + .25, -(i // 10) * .6
        ok = i < k
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) circle (.22);" % (VERT_FOND if ok else ORANGE_FOND, VD if ok else OR, f(x), f(y)))
    L += [T(0, -.6 - .4, r"vert : $%d$ tomates mûres sur $%d$" % (k, n), "north west", VD),
          T(0, -1.6, r"$\dfrac{%d}{%d} = \dfrac{%d \times 5}{%d \times 5} = \dfrac{%d}{100} = %d\,\%%$" % (k, n, k, n, 5 * k, 5 * k), "north west", VD)]
    assert n * 5 == 100
    return pic(L)


FIGURES["b1_corrige"] = b1()
B2 = (48, 75)
VALEURS["b2"] = B2
FIGURES["b2_corrige"] = pic(quarts(B2[0], "€", 3, r"$%d$ € : $100\,\%%$" % B2[0], r"$75\,\%%$ : trois quarts, $3 \times %d = %d$ €" % (B2[0] // 4, 3 * B2[0] // 4),
                                   r"$%d$ €, c’est un seul quart : $25\,\%%$" % (B2[0] // 4)))
B3 = (240, 5)
VALEURS["b3"] = B3


def b3():
    p, t = B3
    h = Fr(p * t, 100)
    k = .022
    L, B = blocs([(p * k, BLEU_FOND, NAVY, r"prix de départ : $%d$ €" % p), (h * k, VERT_FOND, VD, "")])
    L += accolade(0, B[-1], .62, True, r"nouveau prix : $%d + %s = %s$ €" % (p, nb(h), nb(p + h)), VD, "accolV")
    L += [T(B[1] + h * k / 2, -.1, r"$+%s$ €" % nb(h), "north", VD), T(0, -.7, r"$10\,\%%$ de $%d$ €, c’est $%d$ € ;" % (p, p // 10), "north west", NAVY),
          T(0, -1.3, r"$5\,\%%$ en est la moitié : $%d \times \dfrac{%d}{100} = %s$ €" % (p, t, nb(h)), "north west", VD)]
    return pic(L)


FIGURES["b3_corrige"] = b3()
B4 = (6, 12)          # 6 km mesurent 12 cm
VALEURS["b4"] = B4


def b4():
    km, cm = B4
    u = .45
    L = []
    for i in range(cm):
        L.append(r"\fill[%s] (%s,0) rectangle (%s,.16);" % ("otNavy" if i % 2 == 0 else "white", f(i * u), f((i + 1) * u)))
    L.append(r"\draw[otNavy,line width=.6pt] (0,0) rectangle (%s,.16);" % f(cm * u))
    L += accolade(0, cm * u, .16, True, r"$%d$ cm sur la carte" % cm, NAVY)
    L += accolade(0, cm * u, 0, False, r"$%d$ km $= %s$ cm en réalité" % (km, nb(km * 100000)), NAVY)
    e = Fr(km * 100000, cm)
    L += [T(0, -1.2, r"$1$ cm représente $%s \div %d = %s$ cm" % (nb(km * 100000), cm, nb(e)), "north west", VD),
          T(0, -1.8, r"échelle : $\dfrac{1}{%s}$ ; contrôle : $%d \times %s = %s$" % (nb(e), cm, nb(e), nb(km * 100000)), "north west", VD)]
    return pic(L)


FIGURES["b4_corrige"] = b4()
B5 = (40, 30, 16)      # maquette au 1/40, longueur 30 cm ; mât réel 16 m
VALEURS["b5"] = B5
FIGURES["b5_corrige"] = ajoute(ptab(("maquette (cm)", "réel (cm)"), ("1", str(B5[1]), nb(Fr(B5[2] * 100, B5[0]))),
                                    (str(B5[0]), nb(B5[0] * B5[1]), nb(B5[2] * 100)), coef=str(B5[0]), coef_vert=True,
                                    w0=2.65, w=.98, vertes={(1, 1), (0, 2)}),
                               T(0, -1.75, r"voilier : $%d \times %d = %s$ cm, soit $%d$ m" % (B5[1], B5[0], nb(B5[0] * B5[1]), B5[0] * B5[1] // 100), "north west", VD),
                               T(0, -2.35, r"mât : $%s \div %d = %s$ cm sur la maquette" % (nb(B5[2] * 100), B5[0], nb(Fr(B5[2] * 100, B5[0]))), "north west", VD),
                               T(0, -2.95, r"la maquette est $%d$ fois plus petite" % B5[0], "north west", VD))

# ====================================================================== épreuve : la sortie au parc de loisirs
ECH = 5000
PB = 6                # plage – base de canoës : 6 cm sur le plan
VALEURS["plan"] = (ECH, PB)


def contexte():
    W, H0, Hl = 6.6, -.3, 3.2
    x0, x1, ys = .3, .3 + PB, 1.8
    L = [T(0, Hl + .15, "Extrait du plan du parc", "south west", NAVY),
         r"\fill[otSky] (0,%s) -- (%s,%s) -- (%s,%s) -- (0,%s) -- cycle;" % (f(ys), f(W), f(ys), f(W), f(Hl), f(Hl)),
         r"\draw[otNavy,line width=.9pt] (0,%s) -- (%s,%s);" % (f(ys), f(W), f(ys)),
         r"\draw[otMuted,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(H0), f(W), f(Hl)),
         T(W / 2, 2.65, "lac", "center", NAVY),
         r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(x0), f(ys)), r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(x1), f(ys)),
         T(x0 - .05, ys + .15, "plage", "south west", INK), T(x1 + .05, ys + .15, "base de canoës", "south east", INK),
         r"\draw[cote] (%s,1.45) -- (%s,1.45);" % (f(x0), f(x1)),
         r"\draw[otMuted!70,line width=.4pt] (%s,1.72) -- (%s,1.37) (%s,1.72) -- (%s,1.37);" % (f(x0), f(x0), f(x1), f(x1)),
         T((x0 + x1) / 2, 1.38, r"$%d$ cm" % PB, "north", INK),
         r"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.7pt] (4.9,.35) rectangle (5.25,.7);",
         T(5.35, .52, "snack", "west", INK),
         r"\draw[otNavy,line width=1.4pt] (2.9,%s) -- (3.7,%s);" % (f(H0), f(H0)),
         T(3.3, H0 + .12, "entrée", "south", INK)]
    # échelle graphique : 1 cm du plan = 50 m
    ey = -1.05
    for i in range(2):
        L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % ("otInk" if i == 0 else "white", f(i), f(ey), f(i + 1), f(ey + .14)))
    L += [r"\draw[otInk,line width=.5pt] (0,%s) rectangle (2,%s);" % (f(ey), f(ey + .14)),
          T(0, ey - .1, "0", "north", INK), T(1, ey - .1, r"$%d$ m" % (ECH // 100), "north", INK), T(2, ey - .1, r"$%d$ m" % (2 * ECH // 100), "north", INK),
          T(2.7, ey + .07, r"échelle $\dfrac{1}{%s}$" % nb(ECH), "west", NAVY)]
    return pic(L)


FIGURES["x_contexte"] = contexte()
X1 = ((3, 0), (2, 5), [1, 2, 4])      # Simple : 3 €/h ; Club : 5 € + 2 €/h
VALEURS["x1"] = X1


def x1():
    (a, a0), (b, b0), h = X1
    A = [a * t + a0 for t in h]
    Bv = [b * t + b0 for t in h]
    t, W, H = gtab(["durée (h)"] + ["$%d$" % t for t in h], [["Simple (€)"] + ["$%d$" % v for v in A], ["Club (€)"] + ["$%d$" % v for v in Bv]],
                   [2.4, 1.2, 1.2, 1.2], verts=[(0, j) for j in (1, 2, 3)], oranges=[(1, j) for j in (1, 2, 3)])
    return pic(t, T(0, H - .25, r"Simple : $%d \div %d = %d \div %d = %d \div %d = %d$" % (A[0], h[0], A[1], h[1], A[2], h[2], a), "north west", VD),
               T(0, H - .85, r"formule Simple : prix proportionnel à la durée", "north west", VD),
               T(0, H - 1.45, r"Club : $%d \div %d = %d$, mais $%d \div %d = %s$ : non" % (Bv[0], h[0], Bv[0], Bv[1], h[1], nb(Fr(Bv[1], h[1]))), "north west", OR))


FIGURES["x1_corrige"] = x1()
X2 = (4, Fr("9.2"), 10)
VALEURS["x2"] = X2
_u2x = X2[1] / X2[0]
FIGURES["x2_corrige"] = ajoute(ptab(("glaces", "prix (€)"), (str(X2[0]), "1", str(X2[2])), (nb(X2[1], 2), nb(_u2x, 2), nb(_u2x * X2[2])),
                                    coef=nb(_u2x), coef_vert=True, w0=1.8, w=1.05, vertes={(1, 1), (1, 2)},
                                    haut=[(0, 1, r"\div %d" % X2[0]), (1, 2, r"\times %d" % X2[2])],
                                    bas=[(0, 1, r"\div %d" % X2[0], True), (1, 2, r"\times %d" % X2[2], True)]),
                               T(0, -2.4, r"une glace : $%s \div %d = %s$ €" % (nb(X2[1], 2), X2[0], nb(_u2x, 2)), "north west", VD),
                               T(0, -3.0, r"$%d$ glaces : $%d \times %s = %s$ €" % (X2[2], X2[2], nb(_u2x, 2), nb(_u2x * X2[2])), "north west", VD))
X3 = (8, Fr("1.2"), 56)
VALEURS["x3"] = X3
_k3 = Fr(X3[2], X3[0])
FIGURES["x3_corrige"] = ajoute(ptab(("élèves", "taboulé (kg)"), (str(X3[0]), str(X3[2])), (nb(X3[1]), nb(X3[1] * _k3)),
                                    w0=2.4, w=1.2, vertes={(1, 1)}, haut=[(0, 1, r"\times %s" % nb(_k3))], bas=[(0, 1, r"\times %s" % nb(_k3), True)]),
                               T(0, -2.4, r"$%d = %s \times %d$, donc $%s \times %s = %s$ kg" % (X3[2], nb(_k3), X3[0], nb(_k3), nb(X3[1]), nb(X3[1] * _k3)), "north west", VD))
X4 = (42, 56)
VALEURS["x4"] = X4
FIGURES["x4_corrige"] = pic(quarts(X4[1], "", 3, r"$%d$ élèves : $100\,\%%$" % X4[1], r"canoë : $3 \times %d = %d$ élèves" % (X4[1] // 4, X4[0])),
                            T(0, -1.2, r"$\dfrac{%d}{%d} = \dfrac{3}{4} = \dfrac{75}{100} = 75\,\%%$" % X4, "north west", VD))
assert Fr(*X4) == Fr(3, 4)
X5 = (12, 15, Fr("10.8"))
VALEURS["x5"] = X5


def x5():
    p, t, faux = X5
    r = Fr(p * t, 100)
    k = .5
    L, B = blocs([((p - r) * k, VERT_FOND, VD, r"payé : $%s$ €" % nb(p - r, 2)), (r * k, ORANGE_FOND, OR, r"$%s$" % nb(r, 2))])
    L += accolade(0, B[-1], .62, True, r"prix de départ : $%d$ €" % p, NAVY)
    L += [T(B[1] + r * k / 2, -.12, "remise", "north", OR),
          T(0, -.75, r"remise : $%d \times \dfrac{%d}{100} = %s$ €" % (p, t, nb(r, 2)), "north west", NAVY),
          T(0, -1.75, r"prix payé : $%d - %s = %s$ €" % (p, nb(r, 2), nb(p - r, 2)), "north west", VD),
          T(0, -2.35, r"$%s$ €, ce serait une remise de $10\,\%%$" % nb(faux, 2), "north west", OR)]
    assert p - Fr(p * 10, 100) == faux
    return pic(L)


FIGURES["x5_corrige"] = x5()
X6 = 36               # cm sur le plan
VALEURS["x6"] = X6
FIGURES["x6_corrige"] = ajoute(ptab(("plan (cm)", "réel (cm)"), ("1", str(X6)), (nb(ECH), nb(ECH * X6)), w0=2.2, w=1.5, vertes={(1, 1)},
                                    haut=[(0, 1, r"\times %d" % X6)], bas=[(0, 1, r"\times %d" % X6, True)]),
                               T(0, -2.4, r"$%s$ cm $= %s$ m $= %s$ km" % (nb(ECH * X6), nb(ECH * X6 // 100), nb(Fr(ECH * X6, 100000))), "north west", VD))
X7 = [Fr(1), Fr(PB), Fr("0.4"), Fr(20)]   # longueurs sur le plan (cm)
VALEURS["x7"] = X7


def x7():
    m = Fr(ECH, 100)       # mètres pour 1 cm
    fig = ptab(("plan (cm)", "réel (m)"), tuple(nb(v) for v in X7), tuple(nb(v * m) for v in X7), w0=2.0, w=1.05, vertes={(1, 0), (1, 1), (0, 2), (1, 3)})
    return ajoute(fig, T(0, -1.75, r"$1$ cm représente $%s$ cm, soit $%s$ m" % (nb(ECH), nb(m)), "north west", VD),
                  T(0, -2.35, r"plage – base : $%s \times %s = %s$ m" % (nb(PB), nb(m), nb(PB * m)), "north west", VD),
                  T(0, -2.95, r"ponton de $20$ m : $20 \div %s = %s$ cm, et non $4$ cm" % (nb(m), nb(Fr(20) / m)), "north west", OR))


FIGURES["x7_corrige"] = x7()
X8 = (Fr("1.8"), 9)
VALEURS["x8"] = X8
_r8 = X8[0] * 100000
FIGURES["x8_corrige"] = ajoute(ptab(("dépliant (cm)", "réel (cm)"), (str(X8[1]), "1"), (nb(_r8), nb(_r8 / X8[1])), w0=2.4, w=1.5, vertes={(1, 1)},
                                    haut=[(0, 1, r"\div %d" % X8[1])], bas=[(0, 1, r"\div %d" % X8[1], True)]),
                               T(0, .9, r"$%s$ km $= %s$ cm" % (nb(X8[0]), nb(_r8)), "south west", NAVY),
                               T(0, -2.4, r"$%s \div %d = %s$ : échelle $\dfrac{1}{%s}$" % (nb(_r8), X8[1], nb(_r8 / X8[1]), nb(_r8 / X8[1])), "north west", VD))
