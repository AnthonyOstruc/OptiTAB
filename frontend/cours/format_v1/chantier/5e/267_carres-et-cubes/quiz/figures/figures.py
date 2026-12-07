# -*- coding: utf-8 -*-
r"""Figures du quiz « Carrés et cubes » (5e, notion 267).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : carre_quadrille(), empilement() en perspective cavalière, cotes) :
centièmes d'un carré unité, carré découpé (13², (3 + 5)²), encadrements sur une droite graduée, tableaux de contrôle,
chaîne de calcul, cubes de petits cubes (aquarium, caisse, coffre de l'épreuve), agrandissement d'un carré.
Énoncés sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé sur un trait ;
largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig267_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
FV = "otGreen!55"
f, cote_h, cote_v, carre_quadrille, empilement, proj = _c.f, _c.cote_h, _c.cote_v, _c.carre_quadrille, _c.empilement, _c.proj
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(*L):
    out = []
    for x in L:
        if isinstance(x, list):
            out += x
        elif x:
            out.append(x)
    return "\n".join([r"\begin{tikzpicture}"] + out + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def tableau(entetes, lignes, larg, h=0.62, verts=(), oranges=()):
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


def dec(x):
    """Écriture décimale française d'une fraction décimale : 0,81 → 0{,}81."""
    s = ("%.4f" % float(x)).rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


# ====================================================================== quiz 1 : carré et cube, nombres à connaître
U = .3


def centiemes(k):
    """Carré unité partagé en 100 carreaux ; carré de k × k carreaux colorié : (k/10)² = k²/100."""
    L = carre_quadrille(0, 0, 10, U, fond="white")
    L.insert(1, r"\fill[%s] (0,0) rectangle (%s,%s);" % (FV, f(k * U), f(k * U)))
    a = Fr(k, 10)
    L += cote_h(0, k * U, -.18, r"$%s$" % dec(a), VD)
    L += cote_v(-.18, 0, k * U, r"$%s$" % dec(a), VD)
    L += cote_h(0, 10 * U, 10 * U + .18, r"côté $1$", NAVY, dessous=False)
    L += [T(10 * U + .3, 2.0, r"$%d$ carreaux sur $100$" % (k * k), "west", VD),
          T(10 * U + .3, 1.2, r"$%s^2 = %s$" % (dec(a), dec(a * a)), "west", VD)]
    return pic(L)


A1, A3 = 9, 8
VALEURS.update(a1=Fr(A1, 10), a3=Fr(A3, 10))
FIGURES["a1_corrige"] = centiemes(A1)
FIGURES["a3_corrige"] = centiemes(A3)


def decoupe(a, b, u, couleurs, textes, cotes):
    """Carré de côté a + b (unités) découpé en a², b² et deux rectangles a × b ; coin bas gauche en (0, 0)."""
    s = a + b
    zones = [(0, 0, a, a), (a, 0, b, a), (0, a, a, b), (a, a, b, b)]   # (x, y, largeur, hauteur) en unités
    L = []
    for (x, y, w, h), c in zip(zones, couleurs):
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x * u), f(y * u), f((x + w) * u), f((y + h) * u)))
    for (x, y, w, h), t in zip(zones, textes):
        L.append(T((x + w / 2) * u, (y + h / 2) * u, t, "center", INK))
    L.append(r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(s * u), f(s * u)))
    L += cote_h(0, a * u, -.18, r"$%s$" % cotes[0], NAVY) + cote_h(a * u, s * u, -.18, r"$%s$" % cotes[1], NAVY)
    L += cote_v(-.18, 0, a * u, r"$%s$" % cotes[0], NAVY) + cote_v(-.18, a * u, s * u, r"$%s$" % cotes[1], NAVY)
    return L


A2 = (10, 3)
VALEURS["a2"] = A2
FIGURES["a2_corrige"] = pic(decoupe(10, 3, .24, ["otNavy!10", "otGreen!20", "otGreen!20", "otNavy!10"], ["$100$", "$30$", "$30$", "$9$"],
                                    ["10", "3"]),
                            T(3.5, 2.3, r"$13^2 = 13 \times 13$", "west", VD),
                            T(3.5, 1.5, r"$= 100 + 30 + 30 + 9$", "west", VD),
                            T(3.5, .7, r"$= 169$", "west", VD))
A4 = (90, 81, 100)
VALEURS["a4"] = A4


def droite_entiers(x0, x1, u, marques, point, legendes):
    """Droite graduée de x0 à x1 (entiers) ; marques : {valeur: texte au-dessus} ; point : (valeur, texte, couleur)."""
    X = lambda v: (v - x0) * u  # noqa: E731
    L = [r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (-.15,0) -- (%s,0);" % f(X(x1) + .3)]
    for v in range(x0, x1 + 1):
        h = .14 if v % 5 else .22
        L.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(X(v)), f(-h), f(X(v)), f(h)))
        if v % 5 == 0:
            L.append(T(X(v), -.3, "$%d$" % v, "north", "otMuted"))
    for v, t in marques.items():
        L.append(r"\draw[otNavy,line width=1pt] (%s,-.22) -- (%s,.22);" % (f(X(v)), f(X(v))))
        L.append(T(X(v), .32, t, "south", NAVY))
    v, t, c = point
    L.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (c, f(X(v))))
    L.append(T(X(v), .32, t, "south", c))
    for i, (t, c) in enumerate(legendes):
        L.append(T(0, -1.0 - .6 * i, t, "north west", c))
    return L


FIGURES["a4_corrige"] = pic(droite_entiers(78, 102, .25, {81: r"$9^2 = 81$", 100: r"$10^2 = 100$"}, (90, r"$90$", NAVY),
                                           [(r"$9^2 = 81 < 90 < 100 = 10^2$", VD),
                                            (r"aucun entier entre $9$ et $10$ :", VD),
                                            (r"$90$ n’est pas un carré parfait", VD)]))
# cas : (texte, calcul, juste ?)
A5 = [(r"$196$", r"$14 \times 14 = 196$", True), (r"$0{,}001$", r"$0{,}1 \times 0{,}1 \times 0{,}1 = 0{,}001$", True),
      (r"$8$", r"$2^2 = 4 < 8 < 9 = 3^2$", False), (r"$150$", r"$12^2 = 144 < 150 < 169 = 13^2$", False),
      (r"$1{,}1^2$", r"$1{,}1 \times 1{,}1 = 1{,}21$", True)]
VALEURS["a5"] = [x[2] for x in A5]


def a5():
    lignes = [[a, b, "oui" if ok else "non"] for a, b, ok in A5]
    juste = [i for i, x in enumerate(A5) if x[2]]
    t, W, H = tableau(["nombre", "calcul", "juste ?"], lignes, [1.5, 4.1, 1.35],
                      verts=[(i, 2) for i in juste], oranges=[(i, 2) for i in range(5) if i not in juste])
    return pic(t, T(0, H - .25, r"pas un carré parfait : le nombre est coincé", "north west", VD),
               T(0, H - .8, r"entre deux carrés parfaits qui se suivent", "north west", VD))


FIGURES["a5_corrige"] = a5()

# ====================================================================== quiz 2 : priorités, lettre, aires et volumes
B1 = [("4 \\times 5^2", "4 \\times 25", 100), ("(4 \\times 5)^2", "20^2", 400), ("4^2 \\times 5", "16 \\times 5", 80),
      ("4 + 5^2", "4 + 25", 29)]
VALEURS["b1"] = B1


def b1():
    lignes = [["$%s$" % e, "$%s$" % m, "$%d$" % r] for e, m, r in B1]
    t, W, H = tableau(["expression", "on calcule", "résultat"], lignes, [2.3, 2.1, 1.6], verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"le carré porte sur le nombre juste avant", "north west", VD),
               T(0, H - .8, r"(ou sur toute la parenthèse)", "north west", VD))


FIGURES["b1_corrige"] = b1()
B2 = (3, 5)
VALEURS["b2"] = B2
FIGURES["b2_corrige"] = pic(decoupe(3, 5, .42, ["otNavy!10", "otOrange!14", "otOrange!14", "otNavy!10"], ["$9$", "$15$", "$15$", "$25$"],
                                    ["3", "5"]),
                            T(0, -.85, r"$(3 + 5)^2 = 8^2 = 64$", "north west", VD),
                            T(0, -1.45, r"$3^2 + 5^2 = 9 + 25 = 34$ : il manque $15 + 15$", "north west", OR))
B3 = (4, 6, 3)   # 4x² − 3 pour x = 6
VALEURS["b3"] = B3


def b3():
    k, x, m = B3
    etapes = [(r"$x = %d$" % x, "boite"), (r"$%d^2 = %d$" % (x, x * x), "boiteV"), (r"$%d \times %d = %d$" % (k, x * x, k * x * x), "boiteV"),
              (r"$%d - %d = %d$" % (k * x * x, m, k * x * x - m), "boiteV,fill=otGreen!20,text=otGreenDark")]
    ops = [r"le carré d’abord", r"puis $\times %d$" % k, r"puis $- %d$" % m]
    L = []
    for i, (t, st) in enumerate(etapes):
        L.append(r"\node[%s,anchor=west] (e%d) at (0,%s) {%s};" % (st, i, f(-1.25 * i), t))
    for i, o in enumerate(ops):
        L.append(r"\draw[fleche] ($(e%d.south west)+(.45,-.06)$) -- ($(e%d.north west)+(.45,.06)$);" % (i, i + 1))
        L.append(r"\node[anchor=west,text=otNavy,inner sep=1pt] at ($(e%d.south west)!.5!(e%d.north west)+(.65,0)$) {%s};" % (i, i + 1, o))
    L.append(T(0, -4.45, r"$(%d \times %d)^2 - %d = %d$ : c’est un autre calcul" % (k, x, m, (k * x) ** 2 - m), "north west", OR))
    return pic(L)


FIGURES["b3_corrige"] = b3()
B4 = 9   # aquarium cubique de 9 dm d'arête
VALEURS["b4"] = B4


def cube_grille(n, u, vert=None, x0=0, y0=0):
    return empilement(x0, y0, n, n, n, u, vert=vert)


def b4():
    n, u = B4, .3
    L = cube_grille(n, u, vert=lambda fa, a, b: "vertc" if (fa == "de" or (fa in ("av", "dr") and b == n - 1)) else None)
    L += cote_h(0, n * u, -.18, r"$%d$ dm" % n, NAVY)
    xr = proj(0, 0, u, n, n, 0)[0] + .35
    L += [T(xr, 2.9, r"une couche :", "west", VD), T(xr, 2.35, r"$9 \times 9 = 81$ dm³", "west", VD),
          T(xr, 1.6, r"$9$ couches :", "west", VD), T(xr, 1.05, r"$9^3 = 729$ dm³", "west", VD), T(xr, .3, r"$729$ dm³ $= 729$ L", "west", VD)]
    return pic(L)


FIGURES["b4_corrige"] = b4()


def cube_enonce(texte, nom):
    L = empilement(0, 0, 1, 1, 1, 2.2, grille=False)
    L += cote_h(0, 2.2, -.18, texte, NAVY)
    L.append(T(1.1, -.85, nom, "north", NAVY))
    return pic(L)


FIGURES["b4_enonce"] = cube_enonce(r"$9$ dm", r"l’aquarium cubique")
FIGURES["b5_enonce"] = cube_enonce(r"$40$ cm", r"la caisse cubique")
B5 = 40   # caisse cubique de 40 cm d'arête
VALEURS["b5"] = B5


def b5():
    n, u = B5 // 10, .55
    L = cube_grille(n, u)
    L += cote_h(0, n * u, -.18, r"$40$ cm $= 4$ dm", NAVY)
    xr = proj(0, 0, u, n, n, 0)[0] + .35
    L += [T(xr, 2.75, r"$4^3 = 64$ dm³ $= 64$ L", "west", VD), T(xr, 2.05, r"$40^3 = 64\,000$ cm³", "west", VD),
          T(xr, 1.35, r"une face : $4^2 = 16$ dm²", "west", VD), T(xr, .65, r"arête $\times 2$ :", "west", OR),
          T(xr, .1, r"volume $\times 2^3 = 8$", "west", OR)]
    return pic(L)


FIGURES["b5_corrige"] = b5()

# ====================================================================== épreuve : la chambre de Mehdi
TAPIS, COFFRE, CHAMBRE, BOITE = (13, 10), 8, 12, 4      # tapis 1,3 m ; coffre 8 dm ; chambre 12 m² ; boîtes et coffre de la sœur 4 dm
VALEURS.update(tapis=Fr(*TAPIS), coffre=COFFRE, chambre=CHAMBRE, boite=BOITE)


def tapis(x0, y0, s, fond="otNavy!10"):
    L = [r"\filldraw[fill=%s,draw=otNavy,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x0), f(y0), f(x0 + s), f(y0 + s))]
    for k in (1, 2):
        L.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (f(x0 + .12 * k), f(y0 + .12 * k), f(x0 + s - .12 * k), f(y0 + s - .12 * k)))
    return L


FIGURES["x_contexte"] = pic(tapis(0, 0, 2.6),
                            T(1.3, -.15, r"le tapis carré", "north", NAVY),
                            empilement(3.6, 0, 1, 1, 1, 2.2, grille=False),
                            T(4.7, -.15, r"le coffre cubique", "north", NAVY))
FIGURES["x1_corrige"] = pic(cube_grille(COFFRE, .3, vert=lambda fa, a, b: "vertc" if (fa == "de" or (fa in ("av", "dr") and b == COFFRE - 1)) else None),
                            cote_h(0, COFFRE * .3, -.18, r"$8$ cubes", NAVY),
                            T(3.45, 2.5, r"une couche : $8 \times 8$", "west", VD),
                            T(3.45, 1.75, r"$8$ couches :", "west", VD),
                            T(3.45, 1.0, r"$8 \times 8 \times 8 = 8^3$", "west", VD))
s2 = 2.6
FIGURES["x2_corrige"] = pic(tapis(0, 0, s2, fond="otGreen!20"),
                            cote_h(0, s2, -.18, r"$1{,}3$ m", NAVY), cote_v(-.18, 0, s2, r"$1{,}3$ m", NAVY),
                            T(s2 + .4, 1.75, r"$1{,}3^2 = 1{,}3 \times 1{,}3$", "west", VD),
                            T(s2 + .4, 1.0, r"$= 1{,}69$ m²", "west", VD))
FIGURES["x3_corrige"] = pic(droite_entiers(7, 18, .52, {9: r"$3^2 = 9$", 16: r"$4^2 = 16$"}, (CHAMBRE, r"$12$", NAVY),
                                           [(r"$3^2 = 9 < 12 < 16 = 4^2$", VD),
                                            (r"le côté de la chambre est entre $3$ m et $4$ m", VD)]))


def x4():
    u = 1.4

    def coul(fa, a, b):
        if fa == "av":
            return None if b == 0 else "vertc"
        if fa == "dr":
            return None if (a == 0 and b == 0) else "vertc"
        return "vertc"
    L = empilement(0, 0, 2, 2, 2, u, vert=coul)
    xr = proj(0, 0, u, 2, 2, 0)[0] + .5
    L += cote_h(0, 2 * u, -.18, r"$8$ dm", NAVY)
    L += [r"\filldraw[fill=otNavy!20,draw=otNavy,line width=.6pt] (%s,2.43) rectangle (%s,2.77);" % (f(xr), f(xr + .34)),
          T(xr + .5, 2.6, r"deux boîtes", "west", NAVY),
          r"\filldraw[fill=otGreen!28,draw=otNavy,line width=.6pt] (%s,1.73) rectangle (%s,2.07);" % (f(xr), f(xr + .34)),
          T(xr + .5, 1.9, r"place libre", "west", VD),
          T(0, -.85, r"$8^3 = 512$ dm³ ; $2 \times 4^3 = 2 \times 64 = 128$ dm³", "north west", VD),
          T(0, -1.45, r"libre : $512 - 128 = 384$ dm³", "north west", VD)]
    return pic(L)


FIGURES["x4_corrige"] = x4()
X5 = [3, 1, 2]
VALEURS["x5"] = X5


def x5():
    lignes = [["$%d$" % x, "$%d$" % x ** 3, r"$3 \times %d = %d$" % (x * x, 3 * x * x), "oui" if x ** 3 == 3 * x * x else "non"] for x in X5]
    ok = [i for i, x in enumerate(X5) if x ** 3 == 3 * x * x]
    t, W, H = tableau(["$x$", "$x^3$", "$3x^2$", "égaux ?"], lignes, [1.0, 1.3, 2.4, 1.4],
                      verts=[(i, 3) for i in ok], oranges=[(i, 3) for i in range(3) if i not in ok])
    return pic(t, T(0, H - .25, r"un seul contre-exemple suffit : $x = 1$", "north west", VD))


FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = pic(cube_grille(COFFRE, .3),
                            cote_h(0, COFFRE * .3, -.18, r"$80$ cm $= 8$ dm", NAVY),
                            T(3.45, 2.6, r"$8^3 = 512$ dm³", "west", VD),
                            T(3.45, 2.05, r"$= 512$ L", "west", VD),
                            T(3.45, 1.3, r"$80^3 = 512\,000$ cm³", "west", VD),
                            T(0, -.85, r"le fond : $8^2 = 64$ dm² $= 6\,400$ cm²", "north west", VD))


def x7():
    a, b = 1.69, 3.38
    L = tapis(0, 0, a) + tapis(2.3, 0, b, fond="otGreen!20")
    L += [r"\draw[otNavy,dashed,line width=.6pt] (%s,0) -- (%s,%s);" % (f(2.3 + b / 2), f(2.3 + b / 2), f(b)),
          r"\draw[otNavy,dashed,line width=.6pt] (2.3,%s) -- (%s,%s);" % (f(b / 2), f(2.3 + b), f(b / 2))]
    L += cote_h(0, a, -.18, r"$1{,}3$ m", NAVY) + cote_h(2.3, 2.3 + b, -.18, r"$2{,}6$ m", NAVY)
    L += [T(0, -.95, r"côté $\times 2$ : aire $\times 2^2 = 4$", "north west", VD),
          T(0, -1.55, r"$2{,}6^2 = 6{,}76$ m² $= 4 \times 1{,}69$ m²", "north west", VD)]
    return pic(L)


FIGURES["x7_corrige"] = x7()


def x8():
    u = 1.3
    L = empilement(0, 0, 2, 2, 2, u, vert=lambda fa, a, b: "vertc" if (fa == "av" and a == 0 and b == 0) else None)
    L += cote_h(0, u, -.18, r"$4$ dm", VD) + cote_h(u, 2 * u, -.18, r"$4$ dm", NAVY)
    xr = proj(0, 0, u, 2, 2, 0)[0] + .45
    L += [T(xr, 2.75, r"$2$ par arête :", "west", VD), T(xr, 2.15, r"$2 \times 2 \times 2 = 8$", "west", VD),
          T(xr, 1.3, r"$8^3 \div 4^3$", "west", VD), T(xr, .7, r"$= 512 \div 64 = 8$", "west", VD)]
    return pic(L)


FIGURES["x8_corrige"] = x8()
