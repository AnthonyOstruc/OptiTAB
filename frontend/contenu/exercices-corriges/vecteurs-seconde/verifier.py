# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les vecteurs : seconde ».

    python -X utf8 contenu/exercices-corriges/vecteurs-seconde/verifier.py

1. Recalcule par le calcul formel (sympy, valeurs exactes) chaque relation
   écrite dans la page et sur les schémas : les noms (x_D, y_M, AB, PG,
   det(u, v), det(AB, AD)…) sont remplacés par leur valeur dans l'exercice,
   les égalités de vecteurs (Chasles, AC = 3AB, AM = 2AB − AD…) sont
   contrôlées sur les deux coordonnées, avec un point M quelconque (deux
   inconnues) à l'exercice 1 ; chaque « ≠ », chaque arrondi, chaque équation
   (vérifiée par sa solution) et chaque chaîne « ⟺ » (mêmes solutions).
2. Contrôle chaque coordonnée écrite, de point ou de vecteur (avec son
   coefficient : 2AB(8 ; 2)), dans la page et sur les schémas.
3. Refait chaque réponse par un calcul indépendant, à partir des données
   relues dans les énoncés : vecteurs, translation, parallélogramme (et le
   quadrilatère croisé de l'erreur fréquente), milieux, distances,
   déterminants, alignement, paramètre m, droites parallèles, carte au
   trésor (centre de gravité, point G' de l'erreur, arrondis) ; la FAQ.
4. Schémas : données identiques à celles de la page, loupe de l'exercice 3,
   textes des images, et ceux des énoncés ne donnent pas la réponse.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type bac en dernier, pas d'outil).
"""
import importlib.util
import itertools
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from PIL import Image
from sympy.parsing.sympy_parser import parse_expr, rationalize, standard_transformations

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
erreurs = []
controles = 0
NB_EXOS, NB_QUESTIONS = 4, 16


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def exo(k):
    blocs = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
    return blocs[2 * list(map(int, blocs[1::2])).index(k) + 2]


def enonce(k):
    return exo(k).split("[CORRECTION]")[0]


def question(k, q):
    corr = exo(k).split("[CORRECTION]")[1].split("[FIN_CORRECTION]")[0]
    return re.split(r"^#### Question ", corr, flags=re.M)[q]


def resultat(k, q):
    return question(k, q).split("::: resultat")[1].split(":::")[0]


def erreur(k, q):
    return question(k, q).split("::: attention Erreur fréquente")[1].split(":::")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


# ---------------------------------------------------------------- 3. Calculs indépendants (données relues dans les énoncés)
def vecteur_de(P, Q):
    return (F(Q[0]) - F(P[0]), F(Q[1]) - F(P[1]))


def plus_k(P, u, k=1):
    return (F(P[0]) + k * F(u[0]), F(P[1]) + k * F(u[1]))


def moitie(P, Q):
    return ((F(P[0]) + F(Q[0])) / 2, (F(P[1]) + F(Q[1])) / 2)


def deter(u, v):
    return F(u[0]) * F(v[1]) - F(u[1]) * F(v[0])


def carre(u):
    return F(u[0]) ** 2 + F(u[1]) ** 2


def points_enonce(k):
    return {n: (F(int(x)), F(int(y))) for n, x, y in re.findall(r"\$([A-Z])\((-?\d+)\\,;(-?\d+)\)\$", enonce(k))}


def segments_se_coupent(P, Q, R_, S):
    """[PQ] et [RS] ont un point commun intérieur (calcul exact)."""
    d = deter(vecteur_de(P, Q), vecteur_de(R_, S))
    if d == 0:
        return False
    t = deter(vecteur_de(P, R_), vecteur_de(R_, S)) / d
    s = deter(vecteur_de(P, R_), vecteur_de(P, Q)) / d
    return 0 < t < 1 and 0 < s < 1


# Exercice 1
P1 = points_enonce(1)
ok(P1 == {k: (F(a), F(b)) for k, (a, b) in FIG.EX1.items()}, f"Ex1 : points de l'énoncé {P1} ≠ schémas")
A, B, C = P1["A"], P1["B"], P1["C"]
AB1, AC1, BC1, CA1 = vecteur_de(A, B), vecteur_de(A, C), vecteur_de(B, C), vecteur_de(C, A)
D1 = plus_k(C, AB1)
ok(AB1 == (5, 3) and AC1 == (6, -2) and D1 == (9, 2), "Ex1 : AB, AC et D")
ok(vecteur_de(C, D1) == AB1 and deter(AB1, AC1) != 0 and vecteur_de(D1, C) == (-5, -3), "Ex1 Q2 : ABDC parallélogramme non aplati, DC opposé")
ok(AB1[0] * AB1[1] > 0 and AC1[0] * AC1[1] < 0, "Ex1 Q2 : l'argument des signes (5 et 3 de même signe, 6 et −2 non)")
ok(plus_k(plus_k(AB1, BC1), CA1) == (0, 0) and BC1 == (1, -5) and CA1 == (-6, 2), "Ex1 Q3 : AB + BC + CA = 0")
ok((carre(AB1), carre(AC1), carre(BC1)) == (34, 40, 26), "Ex1 Q4 : AB², AC², BC²")
ok(carre(AB1) != carre(AC1) and sp.sqrt(40) == 2 * sp.sqrt(10) and 36 - 4 == 32, "Ex1 Q4 : non isocèle en A, √40 = 2√10, erreur √32")

# Exercice 2
P2 = points_enonce(2)
ok(P2 == {k: (F(a), F(b)) for k, (a, b) in FIG.EX2.items()}, f"Ex2 : points de l'énoncé {P2} ≠ schémas")
A, B, C = P2["A"], P2["B"], P2["C"]
AB2 = vecteur_de(A, B)
D2 = plus_k(C, AB2, -1)
ok(AB2 == (4, 1) and D2 == (2, 5) and vecteur_de(D2, C) == AB2, "Ex2 Q1 : D(2 ; 5)")
FAUX_D2 = plus_k(C, AB2)
ok(FAUX_D2 == (10, 7) and segments_se_coupent(B, C, FAUX_D2, A) and not segments_se_coupent(B, C, D2, A),
   "Ex2 Q1 : avec AB = CD, D(10 ; 7) et ABCD croisé ; avec D(2 ; 5), non croisé")
I2 = moitie(A, C)
ok(I2 == (F(7, 2), 4) and moitie(B, D2) == I2, "Ex2 Q2 : I(3,5 ; 4) milieu des deux diagonales")
ok(F(6 - 1, 2) == F(5, 2) and A[0] < I2[0] < C[0], "Ex2 Q2 : erreur 2,5 et abscisse entre 1 et 6")
ok((carre(vecteur_de(A, C)), carre(vecteur_de(B, D2))) == (41, 13), "Ex2 Q3 : AC² = 41, BD² = 13")
ok(carre(AB2) == carre(vecteur_de(D2, C)) == 17, "Ex2 Q3 : AB = DC = √17")
ok(deter(AB2, vecteur_de(A, D2)) != 0 and AB2[0] * vecteur_de(A, D2)[0] + AB2[1] * vecteur_de(A, D2)[1] != 0, "Ex2 Q3 : pas d'angle droit en A non plus")
AD2 = vecteur_de(A, D2)
AM2 = (2 * AB2[0] - AD2[0], 2 * AB2[1] - AD2[1])
M2 = plus_k(A, AM2)
ok(AD2 == (1, 3) and AM2 == (7, -1) and M2 == (8, 1), "Ex2 Q4 : M(8 ; 1)")
ok(M2 == FIG.ex2_m() and D2 == FIG.ex2_d() and FIG.EX2_K == (2, -1), "Ex2 : D et M des schémas")

# Exercice 3
P3 = points_enonce(3)
ok(P3 == {k: (F(a), F(b)) for k, (a, b) in FIG.EX3.items()}, f"Ex3 : points de l'énoncé {P3} ≠ schémas")
V3 = {n: (x, F(int(y))) for n, x, y in re.findall(r"\$\\vec\{(\w)\}\\,\((-?\w+)\\,;(-?\d+)\)\$", enonce(3))}
ok(set(V3) == set("uvwab") and V3["a"][0] == "m", f"Ex3 : vecteurs de l'énoncé {V3}")
U3, Vv3, W3, B3 = ((F(int(V3[n][0])), V3[n][1]) for n in "uvwb")
ok((U3, Vv3, W3, B3) == (FIG.EX3_U, FIG.EX3_V, FIG.EX3_W, FIG.EX3_V2) and V3["a"][1] == FIG.EX3_UY, "Ex3 : vecteurs de l'énoncé = schémas")
ok(deter(U3, Vv3) == 0 and plus_k((0, 0), U3, F(-3, 2)) == Vv3 and deter(U3, W3) == -2, "Ex3 Q1 : det(u, v) = 0, v = −3/2 u, det(u, w) = −2")
ok(U3[0] * U3[1] - Vv3[0] * Vv3[1] == 30, "Ex3 Q1 : l'erreur fréquente donne 30")
A, B, C, D = (P3[n] for n in "ABCD")
AB3 = vecteur_de(A, B)
ok(vecteur_de(A, C) == plus_k((0, 0), AB3, 3) and deter(AB3, vecteur_de(A, D)) == -1, "Ex3 Q2 : AC = 3AB, det(AB, AD) = −1")
Y_DROITE = A[1] + (D[0] - A[0]) / AB3[0] * AB3[1]
ok(Y_DROITE == F(16, 3) and Y_DROITE - D[1] == F(1, 3), "Ex3 Q2 : la droite passe 1/3 au-dessus de D")
M_SOL = sp.solve(sp.Symbol("m") * B3[1] - B3[0] * V3["a"][1], sp.Symbol("m"))
ok(M_SOL == [2] and plus_k((0, 0), (2, V3["a"][1]), 2) == B3, "Ex3 Q3 : m = 2, b = 2a")
ok(F(B3[0] * B3[1], V3["a"][1]) == 8 and deter((8, 3), B3) == 36, "Ex3 Q3 : l'erreur m = 8 et son déterminant 36")
E, F_ = P3["E"], P3["F"]
EF3 = vecteur_de(E, F_)
ok(EF3 == plus_k((0, 0), AB3, 2) and deter(AB3, EF3) == 0 and deter(AB3, vecteur_de(A, E)) == 13, "Ex3 Q4 : EF = 2AB, E hors de (AB)")

# Exercice 4
P4 = points_enonce(4)
ok(P4 == {k: (F(a), F(b)) for k, (a, b) in FIG.EX4.items()}, f"Ex4 : points de l'énoncé {P4} ≠ schémas")
ok("$\\overrightarrow{TG} = \\dfrac{2}{3}\\overrightarrow{TK}$" in enonce(4) and FIG.EX4_RAPPORT == F(2, 3), "Ex4 : rapport 2/3")
ok("une unité représente $10$ mètres" in enonce(4) and FIG.EX4_ECHELLE == 10, "Ex4 : échelle")
Pp, C, T = P4["P"], P4["C"], P4["T"]
K4 = moitie(Pp, C)
G4 = plus_k(T, vecteur_de(T, K4), F(2, 3))
I4 = moitie(C, T)
ok(K4 == (2, 0) and vecteur_de(T, K4) == (2, -5) and G4 == (F(4, 3), F(5, 3)) and I4 == (3, 3), "Ex4 : K, TK, G, I")
ok(G4 == ((Pp[0] + C[0] + T[0]) / 3, (Pp[1] + C[1] + T[1]) / 3), "Ex4 Q3 : G est le centre de gravité de PCT")
ok((K4, G4, I4) == (FIG.ex4_k(), FIG.ex4_g(), FIG.ex4_i()), "Ex4 : points des schémas")
PI4, PG4 = vecteur_de(Pp, I4), vecteur_de(Pp, G4)
ok(PI4 == (5, 4) and PG4 == (F(10, 3), F(8, 3)) and PG4 == plus_k((0, 0), PI4, F(2, 3)), "Ex4 Q3 : PG = 2/3 PI")
ok(carre(PG4) == F(164, 9) and sp.sqrt(164) == 2 * sp.sqrt(41), "Ex4 Q4 : PG² = 164/9")
PG_m = sp.sqrt(164) / 3 * FIG.EX4_ECHELLE
ok(sp.floor(PG_m * 10 + sp.Rational(1, 2)) == 427 and sp.floor(sp.sqrt(164) / 3 * 100 + sp.Rational(1, 2)) == 427, "Ex4 Q4 : 4,27 et 42,7 m")
G_ERR = plus_k(K4, vecteur_de(K4, T), F(2, 3))
ok(G_ERR == (F(2, 3), F(10, 3)) and carre(vecteur_de(T, G_ERR)) < carre(vecteur_de(T, G4)), "Ex4 Q2 : G' plus proche de la tour")
ok(F(2 + 6, 2) == 4 and deter(vecteur_de(Pp, C), vecteur_de(Pp, (4, 0))) != 0, "Ex4 Q1 : le point (4 ; 0) n'est pas sur [PC]")
PG_ARR = (F("1.33") - Pp[0], F("1.67") - Pp[1])
ok(PG_ARR == (F("3.33"), F("2.67")) and deter(PI4, PG_ARR) == F("0.03"), "Ex4 Q3 : avec les arrondis, déterminant 0,03")


def fr(x):
    """Nombre décimal exact écrit comme dans la page (−1, 3{,}33)."""
    x = F(x)
    for d in range(0, 6):
        if (x * 10 ** d).denominator == 1:
            return f"{float(x):.{d}f}".replace(".", "{,}")
    raise ValueError(x)


# conclusions écrites dans les étapes, comparées au calcul
ok(deter(AB1, AC1) != 0 and "Les points $A$, $B$ et $C$ ne sont donc pas alignés" in question(1, 2), "Ex1 Q2 : A, B, C non alignés")
ok(G4 == ((Pp[0] + C[0] + T[0]) / 3, (Pp[1] + C[1] + T[1]) / 3)
   and "c’est le point de rencontre des médianes du triangle $PCT$, son centre de gravité" in resultat(4, 3), "Ex4 Q3 : centre de gravité")
# points sans nom des erreurs fréquentes, recalculés
ecrit(f"Le point $({fr(AM2[0])}\\,;{fr(AM2[1])})$ est l’extrémité du vecteur", erreur(2, 4), "Ex2 Q4 : coordonnées de AM prises pour M")
ecrit(f"Le point $({fr((-Pp[0] + C[0]) / 2)}\\,;{fr(K4[1])})$ n’est même pas sur le segment $[PC]$", erreur(4, 1), "Ex4 Q1 : point de l'erreur")
ecrit(f"on trouve le vecteur $({fr(PG_ARR[0])}\\,;{fr(PG_ARR[1])})$", erreur(4, 3), "Ex4 Q3 : vecteur PG arrondi")
ok(PG4[0] + PG4[1] == 6 and carre(PG4) < 36, "Ex4 Q4 : chemin en escalier 6, plus long que PG")

# FAQ (exemples recalculés)
faq = " ".join(" ".join(x) for x in INFO["faq"])
ok(vecteur_de((2, 7), (5, 3)) == (3, -4) and "AB(5 − 2 ; 3 − 7), soit AB(3 ; −4)" in faq, "FAQ : coordonnées")
ok(deter((2, 5), (6, 15)) == 0 and plus_k((0, 0), (2, 5), 3) == (6, 15) and "2 × 15 − 6 × 5 = 30 − 30 = 0" in faq and "v = 3u" in faq, "FAQ : colinéarité")
ok(vecteur_de((0, 1), (2, 2)) == (2, 1) and vecteur_de((0, 1), (6, 4)) == (6, 3) and "AC = 3AB" in faq, "FAQ : alignement")
ok(carre((5, 12)) == 169 and "√(25 + 144) = √169 = 13" in faq, "FAQ : norme")
ok(plus_k((5, 4), (4, 1), -1) == (1, 3) and vecteur_de((0, 0), (4, 1)) == (4, 1) and "donc D(1 ; 3)" in faq, "FAQ : parallélogramme")
ok("RS + TR = TR + RS = TS" in faq and "EF + FG = EG" in faq, "FAQ : Chasles")

# ---------------------------------------------------------------- 1. Relations (sympy) et 2. coordonnées
W = sp.Rational
XM, YM, MS = sp.symbols("x_M y_M m")


def R(x):
    if isinstance(x, sp.Basic):
        return x
    x = F(x)
    return W(x.numerator, x.denominator)


def contexte(points, vecteurs=None, noms=None):
    pts = {k: (R(a), R(b)) for k, (a, b) in points.items()}
    n = {}
    for X, (x, y) in pts.items():
        n[f"x_{X}"], n[f"y_{X}"] = x, y
    for X, Y in itertools.permutations([p_ for p_ in pts if "'" not in p_], 2):
        n[X + Y] = sp.sqrt(sp.simplify((pts[Y][0] - pts[X][0]) ** 2 + (pts[Y][1] - pts[X][1]) ** 2))
    n.update(noms or {})
    return {"noms": n, "pts": pts, "vecs": {k: (R(a), R(b)) for k, (a, b) in (vecteurs or {}).items()}}


CTX_EX = {
    1: contexte({**P1, "D": D1, "M": (XM, YM)}),
    2: contexte({**P2, "D": D2, "I": I2, "M": M2}),
    3: contexte(P3, {"u": U3, "v": Vv3, "w": W3, "a": (2, 3), "b": B3}),
    4: contexte({**P4, "K": K4, "G": G4, "I": I4, "G'": G_ERR}),
}
CTX_ENONCE = {3: contexte(P3, {"u": U3, "v": Vv3, "w": W3, "a": (MS, 3), "b": B3}, {"m": MS})}
# l'erreur fréquente de l'exercice 2, question 1 (AB = CD) est contrôlée avec le point D qu'elle donne
CTX_ERR = {(2, 1): contexte({**P2, "D": FAUX_D2}),
           (3, 3): contexte(P3, {"u": U3, "v": Vv3, "w": W3, "a": (8, 3), "b": B3}, {"m": MS})}
CTX_Q = {(3, 3): contexte(P3, {"u": U3, "v": Vv3, "w": W3, "a": (2, 3), "b": B3}, {"m": MS, "\\det(\\vec{a}, \\vec{b})": 6 * MS - 12})}
SOLS = {(3, 3): [{MS: 2}]}             # chaque équation en m de la question est vérifiée par m = 2…
SOLS_ERR = {(3, 3): [{MS: 8}]}         # … et celle de l'erreur fréquente par m = 8 (l'erreur décrite)
TR = standard_transformations + (rationalize,)
VTOK = r"\\overrightarrow\{[A-Z]'?[A-Z]'?\}|\\vec\{\w\}"


def argument(e, j):
    """Contenu de l'accolade ouverte en e[j] et position après elle."""
    if j >= len(e) or e[j] != "{":
        raise ValueError
    prof, k = 0, j
    while True:
        prof += {"{": 1, "}": -1}.get(e[k], 0)
        if prof == 0:
            return e[j + 1:k], k + 1
        k += 1


def commande(e, motif, n, gabarit):
    while True:
        m = re.search(motif, e)
        if not m:
            return e
        j, args = m.end(), []
        for _ in range(n):
            a, j = argument(e, j)
            args.append(a)
        e = e[:m.start()] + gabarit.format(*args) + e[j:]


def vecteur(tok, ctx):
    m = re.fullmatch(r"\\overrightarrow\{([A-Z]'?)([A-Z]'?)\}", tok)
    if m:
        P_, Q_ = ctx["pts"].get(m.group(1)), ctx["pts"].get(m.group(2))
        return None if P_ is None or Q_ is None else (Q_[0] - P_[0], Q_[1] - P_[1])
    m = re.fullmatch(r"\\vec\{(\w)\}", tok)
    if m:
        return (sp.Integer(0), sp.Integer(0)) if m.group(1) == "0" else ctx["vecs"].get(m.group(1))
    return None


def sympy_de(e, ctx, comp=None):
    """Fragment LaTeX → valeur exacte, ou None. comp = None : nombre (aucun vecteur) ; comp = 0 ou 1 : coordonnée d'un
    calcul de vecteurs (au moins un vecteur)."""
    e = e.strip().rstrip(".,")
    if not e:
        return None
    vals = []

    def jeton(v):
        vals.append(R(v))
        return f"(nom{len(vals) - 1})"

    try:
        for nom_ in sorted((k for k in ctx["noms"] if k.startswith("\\")), key=len, reverse=True):
            e = e.replace(nom_, jeton(ctx["noms"][nom_]))

        def rdet(m):
            u, v = vecteur(m.group(1), ctx), vecteur(m.group(2), ctx)
            if u is None or v is None:
                raise KeyError
            return jeton(u[0] * v[1] - u[1] * v[0])

        e = re.sub(rf"\\det\(\s*({VTOK})\s*,\s*({VTOK})\s*\)", rdet, e)
        if comp is None:
            if re.search(VTOK, e):
                return None
        else:
            if not re.search(VTOK, e):
                return None

            def rvec(m):
                v = vecteur(m.group(0), ctx)
                if v is None:
                    raise KeyError
                return jeton(v[comp])

            e = re.sub(VTOK, rvec, e)
        for nom_ in sorted((k for k in ctx["noms"] if not k.startswith("\\")), key=len, reverse=True):
            e = re.sub(rf"(?<![A-Za-z\\]){re.escape(nom_)}(?![A-Za-z_{{'])", lambda _m, v=ctx["noms"][nom_]: jeton(v), e)
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        e = commande(e, r"\\d?frac", 2, "(({0})/({1}))")
        e = commande(e, r"\\sqrt", 1, "sqrt(({0}))")
        e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    except (ValueError, IndexError, KeyError):
        return None
    if "\\" in e or "{" in e or re.search(r"[A-Za-z]", re.sub(r"nom\d+|sqrt", "", e)):
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    e = re.sub(r"(?<=[\d)])\s*(?=\(|sqrt)", "*", e)        # 6(m) → 6*(m), 2sqrt(41) → 2*sqrt(41)
    try:
        return parse_expr(e, local_dict={**{f"nom{i}": v for i, v in enumerate(vals)}, "sqrt": sp.sqrt}, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


def nul(v):
    return sp.simplify(sp.expand(v)) == 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (5{,}83 → 2 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*-?\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


OPS = r"(=|<|>|\\approx|\\neq)"
nb = {"relations": 0, "noms": 0, "vecteurs": 0, "equations": 0, "identites": 0, "equivalences": 0, "differents": 0, "arrondis": 0, "coordonnees": 0}


def relations_seg(seg, ctx, ou, sols=None):
    """Contrôle chaque relation d'un segment (nombres ou vecteurs) ; renvoie le nombre de relations contrôlées."""
    n = 0
    parties = re.split(r"\\iff", seg)
    eqs = []
    for partie in parties:
        morceaux = re.split(OPS, partie)
        textes, ops = morceaux[0::2], morceaux[1::2]
        sc = [sympy_de(t, ctx) for t in textes]
        vx = [sympy_de(t, ctx, 0) for t in textes]
        vy = [sympy_de(t, ctx, 1) for t in textes]
        for i, op in enumerate(ops):
            quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
            if None not in (vx[i], vx[i + 1], vy[i], vy[i + 1]):
                n += 1
                nb["vecteurs"] += 1
                egal = nul(vx[i] - vx[i + 1]) and nul(vy[i] - vy[i + 1])
                if op == "=":
                    ok(egal, f"égalité de vecteurs fausse, {quoi}")
                elif op == r"\neq":
                    nb["differents"] += 1
                    ok(not egal, f"« ≠ » de vecteurs faux, {quoi}")
                else:
                    ok(False, f"relation de vecteurs inattendue, {quoi}")
                continue
            a, b = sc[i], sc[i + 1]
            if a is None or b is None:
                continue
            n += 1
            nb["relations"] += 1
            if re.search(r"[xy]_[A-Z]|[A-Z]{2}|\\det|(?<![A-Za-z\\])m(?![A-Za-z])", textes[i] + textes[i + 1]):
                nb["noms"] += 1
            if a.free_symbols | b.free_symbols:
                if op == "=" and nul(a - b):
                    nb["identites"] += 1
                elif op == "=":
                    nb["equations"] += 1
                    ok(bool(sols) and all(nul((a - b).subs(s_)) for s_ in sols), f"équation non vérifiée par sa solution, {quoi}")
                    if len(ops) == 1:
                        eqs.append(a - b)
                else:
                    ok(False, f"relation avec une inconnue non contrôlée, {quoi}")
                continue
            if op == "=":
                ok(nul(a - b), f"égalité fausse, {quoi} ({a} ≠ {b})")
            elif op == r"\neq":
                nb["differents"] += 1
                ok(not nul(a - b), f"« ≠ » faux, {quoi}")
            elif op == r"\approx":
                d = decimales(textes[i + 1])
                ok(d is not None, f"valeur approchée sans nombre arrondi à droite, {quoi}")
                if d is not None:
                    nb["arrondis"] += 1
                    ok(not nul(a - b) and sp.floor(a * 10 ** d + W(1, 2)) == b * 10 ** d, f"arrondi faux, {quoi} ({float(a):.5f})")
            else:
                ok({"<": bool(a < b), ">": bool(a > b)}[op], f"inégalité fausse, {quoi}")
    if len(parties) > 1 and len(eqs) == len(parties):
        ens = [sp.solveset(q_, MS, sp.S.Reals) for q_ in eqs]
        ok(all(s_ == ens[0] for s_ in ens), f"{ou} : équivalences fausses {ens}")
        nb["equivalences"] += len(ens) - 1
    return n


PT = re.compile(r"(?<![A-Za-z\\{])([A-Z]'?)\s*(?:\\left)?\(([^()$]*?)\\,;([^()$]*?)(?:\\right)?\)")
VC = re.compile(rf"(?<![\w}}])(-?\d*)\s*({VTOK})\s*(?:\\,)?\s*(?:\\left)?\(([^()$]*?)\\,;([^()$]*?)(?:\\right)?\)")


def coordonnees(seg, ctx, ou):
    """Chaque point X(a ; b) et chaque vecteur k·AB(a ; b) écrit : ses coordonnées sont les bonnes."""
    for m in VC.finditer(seg):
        k = {"": 1, "-": -1}.get(m.group(1), None)
        k = int(m.group(1)) if k is None else k
        v = vecteur(m.group(2), ctx)
        x, y = sympy_de(m.group(3), ctx), sympy_de(m.group(4), ctx)
        if x is None or y is None:
            ok((m.group(3).strip(), m.group(4).strip()) in (("x", "y"), ("x'", "y'")), f"{ou} : coordonnées illisibles « {m.group(0)} »")
            continue
        nb["coordonnees"] += 1
        ok(v is not None and nul(k * v[0] - x) and nul(k * v[1] - y), f"{ou} : coordonnées fausses « {m.group(0)} » (attendu {v})")
    for m in PT.finditer(VC.sub(" ", seg)):
        P_ = ctx["pts"].get(m.group(1))
        x, y = sympy_de(m.group(2), ctx), sympy_de(m.group(3), ctx)
        nb["coordonnees"] += 1
        ok(P_ is not None and x is not None and y is not None and nul(P_[0] - x) and nul(P_[1] - y),
           f"{ou} : coordonnées fausses « {m.group(0)} » (attendu {P_})")


def lignes_bloc(b):
    """Lignes d'un bloc $$…$$ ; une ligne « &= … » continue la précédente (son dernier membre), une ligne
    « &\\iff … » continue la précédente (sa dernière équation)."""
    b = re.sub(r"\\(begin|end)\{(aligned|cases)\}", " ", b)
    sortie, prec, prec_eq = [], None, None
    for ligne in re.split(r"\\\\", b):
        ligne = ligne.replace("&", " ").strip()
        if not ligne:
            continue
        if re.match(r"^(=|\\approx|\\neq|<|>)", ligne) and prec is not None:
            ligne = prec + " " + ligne
        elif ligne.startswith("\\iff") and prec_eq is not None:
            ligne = prec_eq + " " + ligne
        sortie.append(ligne)
        prec_eq = re.split(r"\\iff", ligne)[-1]
        prec = re.split(OPS, prec_eq)[-1]
    return sortie


def relations(texte, ctx, ou, sols=None, blocs=True):
    for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S):
        n = 0
        for ligne in lignes_bloc(b):
            n += relations_seg(ligne, ctx, ou, sols)
            coordonnees(ligne, ctx, ou)
        if blocs:
            ok(n > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, ctx, ou, sols)
        coordonnees(seg, ctx, ou)


def ctx_de(k, q=None):
    return CTX_Q.get((k, q), CTX_EX[k])


for k in range(1, NB_EXOS + 1):
    relations(enonce(k), CTX_ENONCE.get(k, ctx_de(k)), f"Ex{k} énoncé")
    for q in range(1, 5):
        qt = question(k, q)
        err = "::: attention Erreur fréquente" + erreur(k, q) + ":::"
        ok(qt.count(err) == 1, f"Ex{k} Q{q} : bloc d'erreur fréquente")
        relations(qt.replace(err, " "), ctx_de(k, q), f"Ex{k} Q{q}", SOLS.get((k, q)))
        relations(err, CTX_ERR.get((k, q), ctx_de(k, q)), f"Ex{k} Q{q} (erreur fréquente)", SOLS_ERR.get((k, q)))
ok(nb["relations"] >= 141, f"seulement {nb['relations']} relations recalculées dans la page")
ok(nb["noms"] >= 45, f"seulement {nb['noms']} relations avec des noms (x_D, AB, det…)")
ok(nb["vecteurs"] >= 25, f"seulement {nb['vecteurs']} égalités de vecteurs contrôlées")
ok(nb["coordonnees"] >= 60, f"seulement {nb['coordonnees']} coordonnées contrôlées")
ok(nb["equivalences"] == 2 and nb["equations"] >= 5, f"{nb['equivalences']} équivalences, {nb['equations']} équations en m")
ok(nb["identites"] >= 2, f"seulement {nb['identites']} identités (point M quelconque)")
ok(nb["differents"] >= 14, f"seulement {nb['differents']} « ≠ » contrôlés (erreurs fréquentes)")
ok(nb["arrondis"] >= 12, f"seulement {nb['arrondis']} arrondis contrôlés")
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():
        ok(decimales(m.group(1).split("\n")[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        e_ = erreur(k, q)
        ok("\\neq" in e_ or "=" in e_, f"Ex{k} Q{q} : erreur fréquente sans calcul")

# réponses écrites dans les résultats (valeurs du calcul indépendant)
ecrit("$\\overrightarrow{AB}\\,(5\\,;3)$ et $\\overrightarrow{AC}\\,(6\\,;-2)$", resultat(1, 1), "Ex1 Q1")
ecrit("$D(9\\,;2)$, et $ABDC$ est un parallélogramme", resultat(1, 2), "Ex1 Q2")
ecrit("= \\vec{0}$ et $\\overrightarrow{MA} - \\overrightarrow{MB} = \\overrightarrow{BA}$", resultat(1, 3), "Ex1 Q3")
ecrit("n’est pas isocèle en $A$", resultat(1, 4), "Ex1 Q4")
ecrit("$D(2\\,;5)$", resultat(2, 1), "Ex2 Q1")
ecrit("$I(3{,}5\\,;4)$ est aussi le milieu de $[BD]$", resultat(2, 2), "Ex2 Q2")
ecrit("n’est pas un rectangle", resultat(2, 3), "Ex2 Q3")
ecrit("$M(8\\,;1)$", resultat(2, 4), "Ex2 Q4")
ecrit("$\\vec{u}$ et $\\vec{v}$ sont colinéaires", resultat(3, 1), "Ex3 Q1")
ecrit("$\\vec{u}$ et $\\vec{w}$ ne sont pas colinéaires", resultat(3, 1), "Ex3 Q1")
ecrit("$A$, $B$ et $C$ sont alignés", resultat(3, 2), "Ex3 Q2")
ecrit("$D$ n’est pas sur la droite $(AB)$", resultat(3, 2), "Ex3 Q2")
ecrit("$m = 2$", resultat(3, 3), "Ex3 Q3")
ecrit("strictement parallèles, et non confondues", resultat(3, 4), "Ex3 Q4")
ecrit("$K(2\\,;0)$", resultat(4, 1), "Ex4 Q1")
ecrit("$G\\left(\\dfrac{4}{3}\\,;\\dfrac{5}{3}\\right)$", resultat(4, 2), "Ex4 Q2")
ecrit("les points $P$, $G$ et $I$ sont alignés", resultat(4, 3), "Ex4 Q3")
ecrit("\\approx 4{,}27$ unités, soit environ $42{,}7$ m", resultat(4, 4), "Ex4 Q4 : « soit » (× 10 m)")
ok(nb["coordonnees"] > 0 and Y_DROITE > D[1], "Ex3 Q2 : la droite passe au-dessus de D, comme le dit l'erreur fréquente")

# ---------------------------------------------------------------- 4. Schémas
figs = FIG.FIGURES
noms = [f["nom"] for f in INFO["figures"]]


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


def maths_schema(code):
    return re.findall(r"\$([^$]+)\$", code)


QUESTION_DE = {1: (1, 1), 2: (1, 2), 3: (1, 3), 4: (1, 4), 6: (2, 1), 7: (2, 2), 8: (2, 3), 9: (2, 4),
               11: (3, 1), 12: (3, 2), 13: (3, 3), 14: (3, 4), 16: (4, 1), 17: (4, 2), 18: (4, 3), 19: (4, 4)}
for i, (k, q) in QUESTION_DE.items():
    avant = nb["relations"] + nb["vecteurs"] + nb["coordonnees"]
    for s in maths_schema(figs[noms[i]]):
        relations_seg(s, ctx_de(k, q), f"schéma {noms[i]}", SOLS.get((k, q)))
        coordonnees(s, ctx_de(k, q), f"schéma {noms[i]}")
    ok(nb["relations"] + nb["vecteurs"] + nb["coordonnees"] > avant, f"schéma {noms[i]} : rien de recalculé")
for nom_, frag in {
        noms[1]: ["$+5$", "$+3$", "$-2$", "$+6$"], noms[2]: ["donc $D(9\\,;2)$"],
        noms[3]: ["\\overrightarrow{CA} = \\vec{0}", "\\overrightarrow{MA} = \\overrightarrow{BA}"],
        noms[4]: ["$AB = \\sqrt{34} \\approx 5{,}83$", "$AC = \\sqrt{40} \\approx 6{,}32$"],
        noms[6]: ["donc $D(2\\,;5)$"], noms[7]: ["$I(3{,}5\\,;4)$"], noms[8]: ["\\sqrt{41} \\approx 6{,}40", "\\sqrt{13} \\approx 3{,}61"],
        noms[9]: ["donc $M(8\\,;1)$", "$2\\overrightarrow{AB}$", "$-\\overrightarrow{AD}$"],
        noms[11]: ["= 0$", "= -2$"], noms[12]: ["= -1$", "3\\overrightarrow{AB}"], noms[13]: ["$m = 2$", "\\vec{b} = 2\\vec{a}"],
        noms[14]: ["\\overrightarrow{EF} = 2\\overrightarrow{AB}", "(AB) \\parallel (EF)"],
        noms[16]: ["$K(2\\,;0)$"], noms[17]: ["G(\\frac{4}{3}\\,;\\frac{5}{3})"],
        noms[18]: ["\\overrightarrow{PI}\\,(5\\,;4)", "\\overrightarrow{PG}\\,(\\frac{10}{3}\\,;\\frac{8}{3})"],
        noms[19]: ["$\\frac{10}{3}$", "$\\frac{8}{3}$", "\\approx 4{,}27$ unités, soit environ $42{,}7$ m"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
# la loupe de l'exercice 3 : grossissement 4 annoncé dans le texte de l'image, droite au-dessus de D
ok(FIG.LOUPE_ZOOM == 4 and "agrandit quatre fois" in INFO["figures"][12]["alt"], "schéma : loupe × 4")
ok("\\clip" in figs[noms[12]] and "circle" in figs[noms[12]], "schéma : loupe tracée")
# point M du schéma de l'exercice 1 : un point quelconque, hors des droites du triangle
ok(all(deter(vecteur_de(P1[a_], P1[b_]), vecteur_de(P1[a_], FIG.EX1_M)) != 0 for a_, b_ in ("AB", "BC", "CA")), "schéma : M quelconque")

# les schémas des énoncés ne donnent pas la réponse
ENONCES = {noms[0]: ["overrightarrow", "=", "D", "sqrt", "9", "5", "6"],
           noms[5]: ["overrightarrow", "=", "D", "I", "M", "sqrt", "(2"],
           noms[10]: ["overrightarrow", "=", "det", "vec", "\\parallel", "16"],
           noms[15]: ["overrightarrow", "=", "K", "G", "I", "sqrt", "42"]}
for nom_, interdits in ENONCES.items():
    aff = textes_affiches(figs[nom_])
    ok(len(aff) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        if x_ in ("D", "I", "M", "K", "G"):
            ok(f"${x_}$" not in aff, f"le schéma de l'énoncé {nom_} place le point {x_}")
        else:
            ok(x_ not in aff, f"le schéma de l'énoncé {nom_} donne « {x_} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
ecrit("une unité représente 10 m", textes_affiches(figs[noms[15]]), "échelle sur la carte")

# textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        noms[0]: ["A(−2 ; 1), B(3 ; 4) et C(4 ; −1)"], noms[1]: ["AB(5 ; 3)", "AC(6 ; −2)", "5 carreaux", "descend de 2"],
        noms[2]: ["C(4 ; −1)", "D(9 ; 2)", "ABDC"], noms[3]: ["AB + BC + CA = vecteur nul", "BM + MA = BA"],
        noms[4]: ["5 et 3", "6 et 2", "AB = √34 ≈ 5,83", "AC = √40 ≈ 6,32"],
        noms[5]: ["A(1 ; 2), B(5 ; 3) et C(6 ; 6)"], noms[6]: ["AB(4 ; 1)", "D(2 ; 5)"], noms[7]: ["I(3,5 ; 4)"],
        noms[8]: ["AC = √41 ≈ 6,40", "BD = √13 ≈ 3,61"], noms[9]: ["AM = 2AB − AD", "M(8 ; 1)"],
        noms[10]: ["A(−1 ; −2), B(2 ; 0), C(8 ; 4), D(10 ; 5), E(0 ; 3) et F(6 ; 7)"],
        noms[11]: ["u(6 ; −4), v(−9 ; 6) et w(4 ; −3)", "det(u, v) = 0", "det(u, w) = −2"],
        noms[12]: ["AC = 3AB", "D(10 ; 5)", "det(AB, AD) = −1"], noms[13]: ["a(2 ; 3) et b(4 ; 6)", "m = 2, b = 2a"],
        noms[14]: ["EF(6 ; 4)", "AB(3 ; 2)"], noms[15]: ["P(−2 ; −1)", "C(6 ; 1)", "T(0 ; 5)", "10 m"],
        noms[16]: ["K(2 ; 0)"], noms[17]: ["G(4/3 ; 5/3)", "TG = 2/3 TK"],
        noms[18]: ["PI(5 ; 4)", "PG(10/3 ; 8/3)", "PG = 2/3 PI"], noms[19]: ["10/3 et 8/3", "PG = √164/3 ≈ 4,27", "42,7 m"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")
ok(vecteur_de(P1["A"], P1["B"]) == (5, 3) and vecteur_de(P1["A"], P1["C"]) == (6, -2), "textes des images : escaliers 5, 3 et 6, −2")

# ---------------------------------------------------------------- 5. Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs_info = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs_info))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs_info)} figures")
ok(figs_info[-1].get("carte") and figs_info[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok([f["nom"] for f in figs_info] == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
for f in figs_info:
    ok(len(f["alt"]) >= 60, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p_.stem for p_ in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs_info}, f"images en trop : {pngs - {f['nom'] for f in figs_info}}")
for k in range(1, NB_EXOS + 1):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l'énoncé")
    for q in range(1, 5):
        ok(re.search(r"\[IMAGE_\d+\]", question(k, q)) is not None, f"Ex{k} Q{q} : pas de schéma dans la correction")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » sur une page de lycée")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == NB_EXOS, f"{NB_EXOS} exercices")
ok(re.search(rf"## Exercice {NB_EXOS} : [^\n]+ \{{Lycée\}}\n\n\*[^*]*· Type bac ·", CORPS) is not None, "le dernier exercice doit être type bac")
ok(CORPS.count("Type bac") == 2, "« Type bac » : niveau et tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([n_.strip() for _, n_ in niveaux] == ["Facile", "Moyen", "Moyen", "Type bac"], "tableau des exercices")
for k, th_ in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : {re.escape(th_.strip())} \{{Lycée\}}$", CORPS, re.M) is not None, f"Ex{k} : thème du tableau ≠ titre")
nq = 0
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        nq += 1
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    posees = len(re.findall(r"^\d+\. ", txt.split("[CORRECTION]")[0], re.M))
    corrigees = len(re.findall(r"^#### Question ", txt, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
ok(nq == NB_QUESTIONS, f"{nq} questions corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1, "marqueur ABONNEMENT")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l'exercice 2")
ok("[OUTIL]" not in CORPS and "outil" not in INFO, "pas d'outil sur cette page (décision du 08/12)")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
for chemin in INFO["liees"]:
    ok(f"(/ressources-gratuites/{chemin}/)" in CORPS, f"page liée sans lien dans le texte : {chemin}")
retour = (FRONT / "contenu" / "exercices-corriges" / "produit-scalaire-premiere" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/vecteurs-seconde"' in retour and "(/ressources-gratuites/exercices-corriges/vecteurs-seconde/)" in retour,
   "lien retour depuis produit-scalaire-premiere")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("'" not in json.dumps(INFO["figures"], ensure_ascii=False), "apostrophes typographiques (textes des images)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"] == ["seconde/manipuler-les-vecteurs-du-plan"], "chapitre lié (redirection de l'ancienne page)")
ok(INFO["section"] == "seconde" and INFO["niveaux"] == ["Lycée"], "classe et niveau")

print(f"{controles} contrôles ({nq} questions, {nb['relations']} relations recalculées dont {nb['noms']} avec des noms, "
      f"{nb['vecteurs']} égalités de vecteurs, {nb['coordonnees']} coordonnées, {nb['equations']} équations, "
      f"{nb['identites']} identités, {nb['equivalences']} équivalences, {nb['differents']} « ≠ », {nb['arrondis']} arrondis), "
      f"{len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
