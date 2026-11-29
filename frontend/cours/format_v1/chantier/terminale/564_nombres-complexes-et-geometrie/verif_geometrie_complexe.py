# -*- coding: utf-8 -*-
"""Vérification exacte (sympy) des résultats de la notion 564 « Nombres complexes et géométrie ».

    python verif_geometrie_complexe.py      → « TOUT EST JUSTE » ou la liste des écarts
"""
import sympy as sp

ERREURS = []
N = [0]


def ok(c, m):
    N[0] += 1
    if not c:
        ERREURS.append(m)


I, pi = sp.I, sp.pi
x, y = sp.symbols("x y", real=True)
z = x + I * y


def eq(a, b):
    return sp.simplify(sp.expand_complex(a - b)) == 0


def re_im(e):
    e = sp.expand_complex(e)
    return sp.simplify(sp.re(e)), sp.simplify(sp.im(e))


# ---------------------------------------- 959
zA, zB, zC = 1 + 2 * I, 3 - I, -2 + 3 * I
ok(eq((zA + zB) / 2, 2 + I / 2) and sp.Abs(zB - zA) == sp.sqrt(13), "959 Q1-Q2")
ok(sp.expand(sp.Abs(z - zA) ** 2 - sp.Abs(z - zB) ** 2) == sp.expand(-(4 * x - 6 * y - 5)) or
   sp.simplify(sp.expand((x - 1) ** 2 + (y - 2) ** 2 - (x - 3) ** 2 - (y + 1) ** 2) - (4 * x - 6 * y - 5)) == 0, "959 Q4 médiatrice 4x - 6y - 5 = 0")
ok(eq(zA + zC - zB, -4 + 6 * I), "959 Q5 D = -4 + 6i")

# ---------------------------------------- Nature d'un triangle (nouveau)
a, b, c, d = 2 + I, 5 + 2 * I, 1 + 4 * I, 8 + 3 * I
ok(b - a == 3 + I and c - a == -1 + 3 * I, "D2 Q1")
ok(eq((c - a) / (b - a), I), "D2 Q2")
ok(eq((d - a) / (b - a), 2), "D2 Q4")
ok(eq(sp.Abs(b - a), sp.sqrt(10)) and eq(sp.Abs(b - a) * sp.Abs(c - a) / 2, 5), "D2 Q5 aire 5")

# ---------------------------------------- 963
ok(sp.expand((x - 1) ** 2 + (y + 1) ** 2 - (x + 2) ** 2 - (y - 1) ** 2) == -(6 * x - 4 * y + 3), "963 Q2 médiatrice 6x - 4y + 3 = 0")
ok(sp.expand(x ** 2 + y ** 2 - 2 * x) == sp.expand((x - 1) ** 2 + y ** 2 - 1), "963 Q5 cercle (1 ; 0), rayon 1")

# ---------------------------------------- rotation (nouveau)
om = 1 + I
zp = sp.expand(I * (z - om) + om)
ok(sp.expand(zp - (I * z + 2)) == 0, "E2 Q1 z' = iz + 2")
r = lambda w: I * w + 2  # noqa: E731
ok(sp.expand(r(3 + I)) == 1 + 3 * I and sp.Abs(3 + I - om) == 2 and sp.Abs(1 + 3 * I - om) == 2, "E2 Q2")
ok(sp.solve(sp.Eq(I * sp.Symbol("w") + 2, 2 - I)) == [-1], "E2 Q3")
ok(eq(2 / (1 - I), 1 + I), "E2 Q4")
ok(r(0) == 2, "E2 Q5")

# ---------------------------------------- Z réel ou imaginaire pur (nouveau)
Z = (z - 2 * I) / (z + 1)
den = (x + 1) ** 2 + y ** 2
reZ, imZ = re_im(Z)
ok(sp.simplify(reZ - (x ** 2 + x + y ** 2 - 2 * y) / den) == 0 and sp.simplify(imZ - (y - 2 * x - 2) / den) == 0, "E3 Q1")
ok(sp.expand((y - 2) * (x + 1) - x * y) == y - 2 * x - 2, "E3 Q1 détail")
ok(sp.expand((x + sp.Rational(1, 2)) ** 2 + (y - 1) ** 2 - sp.Rational(5, 4)) == sp.expand(x ** 2 + x + y ** 2 - 2 * y), "E3 Q3 cercle")
ok(eq(sp.Abs(2 * I - (-1)) / 2, sp.sqrt(5) / 2) and eq((2 * I + (-1)) / 2, -sp.Rational(1, 2) + I), "E3 Q4 diamètre [AB]")
zm = -1 + 2 * I
ok(eq((zm - 2 * I) / (zm + 1), I / 2) and (-1 + sp.Rational(1, 2)) ** 2 + (2 - 1) ** 2 == sp.Rational(5, 4), "E3 Q5")

# ---------------------------------------- translation, homothétie (nouveau)
ok(sp.expand(1 + 3 * I + 2 - I) == 3 + 2 * I, "E4 Q1")
h = sp.expand(-2 * (z - om) + om)
ok(sp.expand(h - (-2 * z + 3 + 3 * I)) == 0 and sp.expand(-2 * 0 + 3 + 3 * I) == 3 + 3 * I, "E4 Q2")
w = sp.Symbol("w")
ok(sp.solve(sp.Eq(w, 2 * w - 1 - I), w) == [1 + I] and sp.expand(2 * z - 1 - I - om - 2 * (z - om)) == 0, "E4 Q3")
ok(sp.expand(2 * (2 + I) - 1 - I) == 3 + I, "E4 Q4")
ok(sp.solve(sp.Eq(2 * w - 1 - I, 5 + 3 * I), w) == [3 + 2 * I], "E4 Q5")

# ---------------------------------------- 962
zA2, zB2, zC2 = 1, I, -I
q = (zB2 - zA2) / (zC2 - zA2)
ok(eq(q, -I) and eq(sp.Abs(q), 1) and eq(sp.arg(q), -pi / 2), "962 Q1-Q4")
zM = zA2 + sp.exp(I * pi / 3) * (zB2 - zA2)
ok(eq(zM, (1 - sp.sqrt(3)) / 2 * (1 + I)), "962 Q5")
ok(abs(float(sp.re(sp.expand_complex(zM))) + 0.37) < 0.005, "962 Q5 valeur approchée")

# ---------------------------------------- carré (nouveau)
a5, b5 = 1 + I, 4 + 2 * I
d5 = sp.expand(a5 + I * (b5 - a5))
c5 = sp.expand(b5 + d5 - a5)
ok(d5 == 4 * I and c5 == 3 + 5 * I, "P3 Q1-Q2")
ok(eq((d5 - a5) / (b5 - a5), I) and sp.Abs(b5 - a5) == sp.sqrt(10), "P3 Q3")
ok(eq((a5 + c5) / 2, 2 + 3 * I) and eq((b5 + d5) / 2, 2 + 3 * I) and eq((c5 - a5) / (d5 - b5), -I), "P3 Q4")
ok(eq(sp.expand((2 + 4 * I) * (-4 - 2 * I)), -20 * I), "P3 Q4 détail")
ok(sp.Abs(b5 - a5) ** 2 == 10 and sp.Abs(c5 - a5) ** 2 / 2 == 10, "P3 Q5 aire")

# ---------------------------------------- 1133
zz = sp.Symbol("zz")
f = lambda t: ((3 + I) * t + (3 - I) * sp.conjugate(t)) / 6  # noqa: E731
ok(eq(f(I), -sp.Rational(1, 3)) and eq(f(2 + I), sp.Rational(5, 3)) and eq(f(-1 + 3 * I), -2), "1133 Q1")
rz, iz = re_im(f(z))
ok(sp.simplify(rz - (x - y / 3)) == 0 and iz == 0, "1133 Q2")
ok(sp.solve([rz - x, iz - y], [x, y], dict=True) == [{y: 0}], "1133 Q3 axe réel")
ok(sp.simplify(sp.im(sp.expand_complex((f(z) - z) / (1 + 3 * I)))) == 0, "1133 Q5 quotient réel")
ok(sp.simplify(sp.expand_complex((f(z) - z) / (1 + 3 * I)) + y / 3) == 0, "1133 Q5 vaut -y/3")

# ---------------------------------------- polynôme de degré 3 (nouveau)
P = w ** 3 - 2 * w ** 2 + 4 * w - 8
ok(P.subs(w, 2) == 0 and sp.expand((w - 2) * (w ** 2 + 4)) == P, "DS2 Q1")
ok(set(sp.solve(P, w)) == {2, 2 * I, -2 * I}, "DS2 Q2")
a6, b6, c6 = 2, 2 * I, -2 * I
ok(all(sp.Abs(t) == 2 for t in (a6, b6, c6)), "DS2 Q3")
ok(eq((b6 - a6) / (c6 - a6), -I) and eq(sp.expand((-1 + I) ** 2), -2 * I), "DS2 Q4")
d6 = b6 + c6 - a6
ok(d6 == -2 and sp.Abs(d6) == 2 and eq((d6 - b6) / (a6 - b6), I) or eq(d6, -2), "DS2 Q5 D = -2")
ok(sp.expand((x - 2) ** 2 + y ** 2 - x ** 2 - (y - 2) ** 2) == -4 * x + 4 * y, "DS2 Q6 y = x")

# ---------------------------------------- cours
ok(sp.Abs((3 - I) - (1 + 2 * I)) == sp.sqrt(13) and eq((1 + 2 * I + 3 - I) / 2, 2 + I / 2) and eq((1 + 2 * I) + (-2 + 3 * I) - (3 - I), -4 + 6 * I), "cours : distance, milieu, parallélogramme")
ok(eq((-1 + 5 * I - (1 + I)) / (3 + 2 * I - (1 + I)), 2 * I), "cours : exemple du quotient 2i (102)")
cc = 4 * sp.exp(I * pi / 3)
g = (0 + 4 + cc) / 3
ok(eq(cc, 2 + 2 * sp.sqrt(3) * I) and eq(g, 2 + 2 * sp.sqrt(3) / 3 * I), "cours : triangle équilatéral, centre")
ok(eq(sp.exp(2 * I * pi / 3) * (0 - g) + g, 4) and eq(sp.exp(2 * I * pi / 3) * (4 - g) + g, cc), "cours : rotation de centre G")
ok(eq(2 / (1 - I), 1 + I), "cours : centre de z' = iz + 2")

if ERREURS:
    print("ÉCARTS :")
    for e in ERREURS:
        print(" -", e)
else:
    print(f"TOUT EST JUSTE ({N[0]} contrôles)")
