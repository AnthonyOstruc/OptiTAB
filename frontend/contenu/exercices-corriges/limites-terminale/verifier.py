# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les limites de fonctions (Terminale) ».

    python -X utf8 contenu/exercices-corriges/limites-terminale/verifier.py

1. Chaque relation écrite dans la page (calculs en bloc et formules en ligne) est
   recalculée avec sympy : une égalité doit relier la même fonction ou le même
   nombre, une comparaison entre nombres doit être vraie, chaque « ≈ » doit être
   la valeur exacte arrondie. Chaque limite écrite « lim … = … » est recalculée
   par sympy (et l'écriture d'une limite non reconnue est une erreur).
2. Chaque résultat des exercices est recalculé indépendamment (limites,
   factorisations, signes, positions, encadrements, dérivée, extremums) et les
   tableaux de signes et de variations sont contrôlés.
3. Les figures sont tracées avec les fonctions de la page, et leurs valeurs
   sont celles du corrigé.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026).
"""
import json
import math
import re
import warnings
import sys
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr,
                                        standard_transformations)

warnings.filterwarnings("ignore", category=SyntaxWarning)
ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in TEXTE, f"absent de formulaire.md : {quoi} ({fragment})")


def fr(v, dec):
    """Écriture LaTeX française d'un arrondi : 0,995 → 0{,}995."""
    return f"{v:.{dec}f}".replace(".", "{,}")


x = sp.symbols("x", positive=True)          # égalités : contrôlées en des points x > 0
t = sp.symbols("t", real=True)               # limites : variable réelle quelconque
X = sp.symbols("X", positive=True)
E = sp.E
L = sp.log
oo = sp.oo

# ---------------------------------------------------------------- Fonctions de chaque exercice
f1 = -2 * x ** 3 + 5 * x ** 2 - 1
g1 = (3 * x ** 2 - x + 4) / (1 - 2 * x ** 2)
h1 = (x ** 2 + 1) / (x - 3)
k1 = (4 * x + 1) / (x ** 2 + 2)
m1 = sp.sqrt(x ** 2 + 3 * x) - x
f2 = (2 * x + 1) / (x - 2)
g2 = (x ** 2 + x - 6) / (x - 2)
r2 = (sp.sqrt(x + 9) - 3) / x
f3 = (2 * x + sp.sin(x)) / (x + 1)
g3 = 3 * x - 2 * sp.cos(x)
f4 = (x ** 2 + 1) / (x ** 2 + x + 1)


def lam(expr):
    return sp.Lambda(x, expr)


NOMMES = {
    1: {"f": lam(f1), "g": lam(g1), "h": lam(h1), "k": lam(k1), "m": lam(m1)},
    2: {"f": lam(f2), "fp": lam(sp.diff(f2, x)), "g": lam(g2), "r": lam(r2)},
    3: {"f": lam(f3), "g": lam(g3)},
    4: {"f": lam(f4), "fp": lam(sp.diff(f4, x))},
}
VARIABLES = {"x": x, "X": X}


# ---------------------------------------------------------------- Lecture des formules
def accolade(s, j):
    prof = 0
    for k in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[k], 0)
        if prof == 0:
            return k
    raise ValueError(s)


def macro(s, nom, nargs, fabrique):
    while nom in s:
        i = s.index(nom)
        j, args = i + len(nom), []
        for _ in range(nargs):
            while j < len(s) and s[j] == " ":
                j += 1
            if j >= len(s) or s[j] != "{":
                return None
            k = accolade(s, j)
            args.append(s[j + 1:k])
            j = k + 1
        s = s[:i] + fabrique(*args) + s[j:]
    return s


TRANSFO = standard_transformations + (implicit_multiplication_application,)


def vers_sympy(s, k):
    s = re.sub(r"(\d)\\,(\d)", r"\1\2", s).replace("\\ ", " ")
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\,", " ").replace("\\;", " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("−", "-").replace("\\limits", "")
    s = re.sub(r"\b([fg])'\(", r"\1p(", s)
    s = re.sub(r"\\mathrm\{e\}\^\{", "\\\\EXP{", s)
    s = s.replace("\\mathrm{e}", " EE ").replace("\\ln", " log ").replace("\\sin", " sin ").replace("\\cos", " cos ")
    for nom, nb, fab in (("\\EXP", 1, lambda a: f" exp({a}) "), ("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\tfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\sqrt", 1, lambda a: f" sqrt({a}) ")):
        s = macro(s, nom, nb, fab) if s is not None else None
    if s is None or "\\" in s or "'" in s or "_" in s or ":" in s or "[" in s or "]" in s:
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+", s))
    locaux = {**NOMMES.get(k, {}), **VARIABLES, "EE": E, "exp": sp.exp, "sqrt": sp.sqrt, "log": sp.log,
              "sin": sp.sin, "cos": sp.cos}
    if not noms <= set(locaux) or not s.strip():
        return None
    try:
        v = parse_expr(s, local_dict=locaux, transformations=TRANSFO, evaluate=True)
    except Exception:
        return None
    if not isinstance(v, sp.Expr) or v.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
        return None
    return v


POINTS = [0.35, 1.7, 2.9, 4.6, 7.3]


def valeur(e, p):
    return complex(e.subs({s: p for s in e.free_symbols}).evalf(30))


def egales(a, b):
    try:
        if sp.simplify(a - b) == 0:
            return True
    except Exception:
        pass
    for p in POINTS:
        try:
            va, vb = valeur(a, p), valeur(b, p)
        except Exception:
            return False
        if abs(va - vb) > 1e-9 * max(1, abs(va)):
            return False
    return True


OPS = r"(=|<|>|\\leqslant|\\geqslant|\\approx|\\neq)"
NOMBRE = r"-?\d+(?:\\,\d{3})*(?:\{,\}\d+(?:\\,\d+)*)?"
PASSER = {"x", "X", "y", "\\Delta", "a"}


def passer(m):
    return m.strip() in PASSER


def compare(a, op, b):
    va, vb = float(sp.N(a, 30)), float(sp.N(b, 30))
    return {"=": abs(va - vb) <= 1e-12 * max(1, abs(va)), "<": va < vb, ">": va > vb,
            "\\leqslant": va <= vb + 1e-12, "\\geqslant": va >= vb - 1e-12, "\\neq": abs(va - vb) > 1e-12}[op]


# Affirmations fausses des encadrés « Erreur fréquente » : chacune doit être réellement fausse
FAUSSES = {
    (4, "f(x) - 1 = \\dfrac{x^2}{x^2 + x + 1}"),
}

# ---------------------------------------------------------------- Limites écrites « lim … = … »
LIM = re.compile(r"\\lim\\limits_\{x \\to ([^{}]+)\} (.+) = (.+)")


def point_limite(p):
    p = p.strip()
    if p == "+\\infty":
        return oo, "+"
    if p == "-\\infty":
        return -oo, "+"
    m = re.fullmatch(r"(-?\d+)\^([+-])", p)
    if m:
        return sp.Integer(m.group(1)), m.group(2)
    if re.fullmatch(r"-?\d+", p):
        return sp.Integer(p), "+-"
    return None, None


def valeur_limite(v, k):
    v = v.strip()
    if v == "+\\infty":
        return oo
    if v == "-\\infty":
        return -oo
    return vers_sympy(v, k)


def limite(expr, a, sens):
    e = expr.subs(x, t)
    return sp.limit(e, t, a, sens if a not in (oo, -oo) else "+" if a == -oo else "-")


nb_limites = 0
LIMITES_VUES = []

parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux = [(0, parties[0])] + [(int(parties[i]), parties[i + 1]) for i in range(1, len(parties), 2)]
nb_egalites = nb_approx = nb_comparaisons = 0
vues_fausses = set()
for k, txt in morceaux:
    ok("\\iff" not in txt, f"Ex{k} : chaîne d’équivalences non prévue par ce vérificateur")
    blocs = [" ".join(re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b).split()) for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S)]
    lignes = [" ".join(s.split()) for s in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    for brut in blocs + lignes:
        if "\\lim" in brut:
            ok(brut in lignes, f"Ex{k} : limite écrite dans un bloc « {brut} »")
            m = LIM.fullmatch(brut)
            ok(m is not None, f"Ex{k} : limite illisible « {brut} »")
            if m is None:
                continue
            a, sens = point_limite(m.group(1))
            fonction, attendu = vers_sympy(m.group(2), k), valeur_limite(m.group(3), k)
            ok(a is not None and fonction is not None and attendu is not None, f"Ex{k} : limite illisible « {brut} »")
            if a is None or fonction is None or attendu is None:
                continue
            obtenu = limite(fonction, a, sens)
            nb_limites += 1
            LIMITES_VUES.append((k, m.group(1), m.group(2), m.group(3)))
            ok(sp.simplify(obtenu - attendu) == 0 if attendu not in (oo, -oo) else obtenu == attendu,
               f"Ex{k} : « {brut} » mais sympy trouve {obtenu}")
            continue
        if "\\to" in brut or "\\infty" in brut or "\\in " in brut:
            continue
        # « ≈ » : la valeur exacte arrondie doit donner le nombre écrit
        for m in re.finditer(r"([^=≈<>]+?)\\approx\s*(" + NOMBRE + ")", brut):
            gauche = vers_sympy(re.split(r"\\leqslant|\\geqslant", m.group(1))[-1], k)
            if gauche is None or gauche.free_symbols:
                continue
            ecrit_ = m.group(2).replace("\\,", "")
            nombre = float(ecrit_.replace("{,}", "."))
            dec = len(ecrit_.split("{,}")[1]) if "{,}" in ecrit_ else 0
            nb_approx += 1
            ok(abs(float(sp.N(gauche, 30)) - nombre) <= 0.5 * 10 ** -dec + 1e-12, f"Ex{k} : arrondi faux « {brut} » ({float(sp.N(gauche))})")
        if not re.search(OPS, brut):
            continue
        morceaux_ = re.split(OPS, brut)
        membres, ops = morceaux_[0::2], morceaux_[1::2]
        if (k, brut) in FAUSSES:
            vues_fausses.add((k, brut))
            a, b = vers_sympy(membres[0], k), vers_sympy(membres[1], k)
            ok(a is not None and b is not None and not egales(a, b), f"Ex{k} : l’erreur fréquente « {brut} » est en fait juste")
            continue
        vals = [vers_sympy(m, k) for m in membres]
        for i, op in enumerate(ops):
            a, b = vals[i], vals[i + 1]
            if op == "\\approx" or passer(membres[i]) or passer(membres[i + 1]) or a is None or b is None:
                continue
            if k == 3 and X in (a.free_symbols | b.free_symbols):
                # exercice 3, question 2 : on a posé X = √x
                a, b = a.subs(X, sp.sqrt(x)), b.subs(X, sp.sqrt(x))
            if op == "=":
                nb_egalites += 1
                ok(egales(a, b), f"Ex{k} : égalité fausse « {brut} » ({membres[i]} ≠ {membres[i + 1]})")
            elif not a.free_symbols and not b.free_symbols:
                nb_comparaisons += 1
                ok(compare(a, op, b), f"Ex{k} : comparaison fausse « {brut} »")
ok(vues_fausses == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_fausses}")
ok(nb_egalites >= 95 and nb_approx >= 10 and nb_comparaisons >= 3 and nb_limites == 21,
   f"seulement {nb_egalites} égalités, {nb_approx} arrondis, {nb_comparaisons} comparaisons, {nb_limites} limites")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
ATTENDUES = {
    (1, "-\\infty", "f(x)", "+\\infty"), (1, "+\\infty", "f(x)", "-\\infty"),
    (1, "+\\infty", "g(x)", "-\\dfrac{3}{2}"), (1, "+\\infty", "h(x)", "+\\infty"),
    (1, "+\\infty", "k(x)", "0"), (1, "+\\infty", "m(x)", "\\dfrac{3}{2}"),
    (2, "2^-", "f(x)", "-\\infty"), (2, "2^+", "f(x)", "+\\infty"),
    (2, "-\\infty", "f(x)", "2"), (2, "+\\infty", "f(x)", "2"),
    (2, "2", "g(x)", "5"), (2, "0", "r(x)", "\\dfrac{1}{6}"),
    (3, "+\\infty", "\\sqrt{\\dfrac{9x + 1}{x + 2}}", "3"), (3, "0^+", "\\mathrm{e}^{-\\frac{1}{x}}", "0"),
    (3, "+\\infty", "\\dfrac{\\ln x}{\\sqrt{x}}", "0"), (3, "+\\infty", "\\left(\\mathrm{e}^{x} - x^3\\right)", "+\\infty"),
    (3, "+\\infty", "f(x)", "2"), (3, "+\\infty", "g(x)", "+\\infty"), (3, "-\\infty", "g(x)", "-\\infty"),
    (4, "-\\infty", "f(x)", "1"), (4, "+\\infty", "f(x)", "1"),
}
ok(set(LIMITES_VUES) == ATTENDUES, f"limites annoncées : manquent {ATTENDUES - set(LIMITES_VUES)}, en trop {set(LIMITES_VUES) - ATTENDUES}")


def grille(a, b, n=400):
    return [a + (b - a) * (i + 0.5) / n for i in range(n)]


def num(expr, z):
    return float(expr.subs(x, z)) if not isinstance(expr, (int, float)) else float(expr)


# Exercice 1
ok(sp.simplify(f1 - x ** 3 * (-2 + 5 / x - 1 / x ** 3)) == 0, "Ex1 Q1 : factorisation par x³")
ok(sp.limit(f1.subs(x, t), t, -oo) == oo and sp.limit(f1.subs(x, t), t, oo) == -oo and f1.subs(x, -10) == 2499, "Ex1 Q1")
gp = g1 + sp.Rational(3, 2)
ok(sp.simplify(gp - (11 - 2 * x) / (2 * (1 - 2 * x ** 2))) == 0 and g1.subs(x, sp.Rational(11, 2)) == -sp.Rational(3, 2), "Ex1 Q2 : g + 3/2 et g(11/2)")
ok(all(num(gp, z) < 0 for z in grille(0.71, 5.49)) and all(num(gp, z) > 0 for z in grille(5.51, 200)), "Ex1 Q2 : position par rapport à y = −3/2")
ok(sp.limit(h1.subs(x, t), t, 3, "+") == oo, "Ex1 Q3 : h → +∞ en 3⁺ (asymptote x = 3 du schéma)")
ok(all(num(m1, z) < 1.5 for z in grille(0.01, 500)), "Ex1 Q4 : m(x) < 3/2")
ok(sp.simplify(m1 - 3 / (sp.sqrt(1 + 3 / x) + 1)) == 0, "Ex1 Q4 : quantité conjuguée")
ecrit("la courbe coupe l’asymptote en $x = 5{,}5$, puis reste au-dessus", "Ex1 Q2 : position")

# Exercice 2
ok(sp.simplify(f2 - 2 - 5 / (x - 2)) == 0, "Ex2 Q2 : f(x) = 2 + 5/(x − 2)")
ok(sp.simplify(sp.diff(f2, x) + 5 / (x - 2) ** 2) == 0, "Ex2 Q2 : f′(x) = −5/(x − 2)²")
ok(all(num(f2 - 2, z) < 0 for z in grille(-50, 1.99)) and all(num(f2 - 2, z) > 0 for z in grille(2.01, 50)), "Ex2 Q2 : position")
ecrit("f(x) : +/2, -D+/-\\infty/+\\infty, -/2", "Ex2 : tableau de f")
ecrit("f'(x) : , -, d, -,", "Ex2 : signe de f′")
ok(sp.factor(x ** 2 + x - 6) == (x - 2) * (x + 3), "Ex2 Q3 : factorisation")
ok(sp.simplify(r2 - 1 / (sp.sqrt(x + 9) + 3)) == 0 and sp.diff(sp.sqrt(x + 9), x).subs(x, 0) == sp.Rational(1, 6), "Ex2 Q4 : conjuguée et nombre dérivé")
ok(sp.limit(r2.subs(x, t), t, 0, "-") == sp.Rational(1, 6), "Ex2 Q4 : limite à gauche aussi")
ecrit("La courbe est au-dessous de cette droite sur $]-\\infty\\,;2[$ et au-dessus sur $]2\\,;+\\infty[$.", "Ex2 Q2 : position")
ecrit("C’est la droite d’équation $y = x + 3$ privée du point $(2\\,;5)$.", "Ex2 Q3 : trou")

# Exercice 3
ok(all(num((2 * x - 1) / (x + 1), z) <= num(f3, z) <= num((2 * x + 1) / (x + 1), z) for z in grille(0, 300, 3000)), "Ex3 Q3 : encadrement")
ok(sp.limit((2 * t - 1) / (t + 1), t, oo) == 2 and sp.limit((2 * t + 1) / (t + 1), t, oo) == 2, "Ex3 Q3 : limites des bornes")
ok(all(num(3 * x - 2, z) <= num(g3, z) <= num(3 * x + 2, z) for z in grille(-300, 300, 3000)), "Ex3 Q4 : encadrement de g")
ok(sp.simplify(L(X ** 2) - 2 * L(X)) == 0, "Ex3 Q2 : ln(X²) = 2 ln X pour X > 0")
ok(sp.limit(L(t) / t, t, oo) == 0 and sp.limit(t ** 3 / sp.exp(t), t, oo) == 0, "Ex3 Q2 : croissances comparées")
racines_exp = [float(sp.nsolve(sp.exp(t) - t ** 3, t, z)) for z in (1.8, 4.5)]
ok(f"{racines_exp[0]:.1f}" == "1.9" and f"{racines_exp[1]:.1f}" == "4.5", f"figure : eˣ = x³ en {racines_exp}")
ok(f"{2 / math.e:.2f}" == "0.74" and sp.solve(sp.diff(L(x) / sp.sqrt(x), x), x) == [E ** 2], "figure : maximum 2/e de ln x / √x")

# Exercice 4
ok(sp.discriminant(x ** 2 + x + 1, x) == -3 and sp.simplify(x ** 2 + x + 1 - ((x + sp.Rational(1, 2)) ** 2 + sp.Rational(3, 4))) == 0, "Ex4 Q1")
ok(sp.simplify(f4 - 1 + x / (x ** 2 + x + 1)) == 0, "Ex4 Q3 : f(x) − 1 = −x/(x² + x + 1)")
ok(all(num(f4 - 1, -z) > 0 and num(f4 - 1, z) < 0 for z in grille(0.001, 100)), "Ex4 Q3 : position")
ok(sp.simplify(sp.diff(f4, x) - (x ** 2 - 1) / (x ** 2 + x + 1) ** 2) == 0, "Ex4 Q4 : f′")
ok(f4.subs(x, -1) == 2 and f4.subs(x, 1) == sp.Rational(2, 3) and f4.subs(x, 0) == 1, "Ex4 Q4 : f(−1), f(1), f(0)")
ok(all(sp.Rational(2, 3) - 1e-12 <= num(f4, z) <= 2 + 1e-12 for z in grille(-200, 200, 4000)), "Ex4 Q4 : 2/3 ⩽ f ⩽ 2")
ecrit("f(x) : -/1, +/2, -/\\frac{2}{3}, +/1", "Ex4 : tableau de variations")
ecrit("f'(x) : , +, z, -, z, +,", "Ex4 : signe de f′")
ecrit("f(x) - 1 : , +, z, -,", "Ex4 : signe de f − 1")
ecrit("-x : , +, z, -,", "Ex4 : signe de −x")
ecrit("x^2 + x + 1 : , +, t, +,", "Ex4 : signe du dénominateur")
for phrase, quoi in (
        ("$\\mathcal{C}_f$ est au-dessus de $D$ sur $]-\\infty\\,;0[$ et au-dessous sur $]0\\,;+\\infty[$ ; elles se coupent au point $(0\\,;1)$.", "Ex4 Q3"),
        ("$f$ est croissante sur $]-\\infty\\,;-1]$, décroissante sur $[-1\\,;1]$ et croissante sur $[1\\,;+\\infty[$.", "Ex4 Q4 : variations"),
        ("Son maximum est $f(-1) = 2$ et son minimum $f(1) = \\dfrac{2}{3}$, donc $\\dfrac{2}{3} \\leqslant f(x) \\leqslant 2$", "Ex4 Q4 : encadrement"),
        ("Le dénominateur ne s’annule jamais : $f$ est définie sur $\\mathbb{R}$.", "Ex4 Q1")):
    ecrit(phrase, quoi)

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

for nom_, fn, expr, zs in (("f1", FIG.f1, f1, (-1.3, 0.4, 2.2)), ("g1", FIG.g1, g1, (1.2, 5.5, 9.0)), ("h1", FIG.h1, h1, (3.4, 8.0, 15.0)),
                           ("k1", FIG.k1, k1, (0.3, 2.0, 25.0)), ("m1", FIG.m1, m1, (0.2, 3.0, 28.0)),
                           ("f2", FIG.f2, f2, (-6.0, 1.5, 2.6, 9.0)), ("g2", FIG.g2, g2, (-2.0, 1.0, 3.5)), ("r2", FIG.r2, r2, (-8.0, -0.5, 0.7, 8.0)),
                           ("c3", FIG.c3, sp.sqrt((9 * x + 1) / (x + 2)), (0.5, 3.0, 40.0)), ("l3", FIG.l3, L(x) / sp.sqrt(x), (0.6, 7.4, 250.0)),
                           ("d3", FIG.d3, sp.exp(x) - x ** 3, (0.5, 3.7, 6.0)), ("s3", FIG.s3, f3, (0.3, 7.0, 29.0)),
                           ("t3", FIG.t3, g3, (-6.0, -1.0, 2.5, 6.2)), ("f4", FIG.f4, f4, (-9.0, -1.0, 0.0, 1.0, 9.0)),
                           ("p4", FIG.p4, x ** 2 + x + 1, (-3.0, -0.5, 2.0))):
    ok(all(abs(fn(z) - float(expr.subs(x, z))) < 1e-12 for z in zs), f"figure : {nom_} n’est pas la fonction de la page")
ok(FIG.EX1_F == (-2, 5, 0, -1) and FIG.EX1_G == ((3, -1, 4), (-2, 0, 1)) and FIG.EX1_H == ((1, 0, 1), (1, -3))
   and FIG.EX1_K == ((4, 1), (1, 0, 2)) and FIG.EX1_M == 3, "figure : données de l’exercice 1")
ok(FIG.EX2_F == ((2, 1), (1, -2)) and FIG.EX2_G == ((1, 1, -6), (1, -2)) and FIG.EX2_R == 9, "figure : données de l’exercice 2")
ok(FIG.EX3_C == ((9, 1), (1, 2)) and FIG.EX3_ENC == (2, 1) and FIG.EX3_CMP == (3, 2), "figure : données de l’exercice 3")
ok(FIG.EX4 == ((1, 0, 1), (1, 1, 1)) and FIG.CROISE == sp.Rational(11, 2), "figure : données de l’exercice 4 et x = 11/2")
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for frag, quoi in (("horiz(-1.5,", "asymptote y = −3/2"), ("vert(3,", "asymptote x = 3"), ("horiz(1.5,", "asymptote y = 3/2"),
                   ("vert(2,", "asymptote x = 2"), ("horiz(2,", "asymptote y = 2"), ("droite(1, 3,", "droite y = x + 3"),
                   (r"\pntv[otRed]{2}{5}", "trou en (2 ; 5)"), ("F(1, 6)", "point (0 ; 1/6)"), ("droite(3, -2,", "y = 3x − 2"),
                   ("droite(3, 2,", "y = 3x + 2"), ("horiz(1, -10.5", "asymptote y = 1"), (r"\pnt[otRed]{-1}{2}", "maximum (−1 ; 2)"),
                   ("F(2, 3)", "minimum 2/3"), (r"\pnt[otRed]{-0.5}{0.75}", "sommet (−1/2 ; 3/4)"), ("polygone(f4, -10.5, 0, 1)", "zone x < 0"),
                   ("courbe(lambda x: -2 * x ** 3", "terme dominant −2x³")):
    ok(frag in src, f"figures.py : {quoi} ({frag})")
k_max = (-1 + math.sqrt(33)) / 4
ok(f"{FIG.k1(k_max):.1f}" == "1.7", f"figure : maximum de k ≈ {FIG.k1(k_max)}")
alts = " ".join(f["alt"] for f in INFO["figures"])
for nombre in ("5,5", "−3/2", "x = 3", "1,7", "3/2", "x = 2", "y = 2", "(2 ; 5)", "(0 ; 1/6)", "4π", "√X", "0,74", "1,9", "4,5",
               "y = 3x + 2", "y = 3x − 2", "(−1/2 ; 3/4)", "Δ = −3", "y = 1", "(0 ; 1)", "(−1 ; 2)", "(1 ; 2/3)"):
    ok(nombre in alts, f"textes des images : {nombre} absent")
# les schémas des énoncés ne donnent pas les réponses
for i, nom_ in ((0, "formes-indeterminees"), (5, "x-tend-vers-2"), (10, "sinus-et-cosinus"), (15, "plan-d-etude")):
    alt = INFO["figures"][i]["alt"]
    ok(INFO["figures"][i]["nom"].startswith(nom_), f"figure d’énoncé {i + 1}")
    ok(not re.search(r"\b[fghkmr]\(x\) tend vers|\(x\) →", alt) and "asymptote verticale" not in alt and "asymptote horizontale" not in alt and "2/3" not in alt, f"énoncé : l’image {nom_} donne une réponse")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "terminale" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 4, "classe, niveau et ordre")
ok(INFO["chapitresLies"][0] == "terminale/limites-des-fonctions", "chapitre principal en premier (redirection de l'ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN,
   f"le dernier exercice, et lui seul, est « {EXAMEN} »")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == [f["nom"] for f in figs],
   "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
# un schéma dans chaque énoncé et dans chaque question corrigée
exos_forme = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos_forme), 2):
    k, txt = exos_forme[i], exos_forme[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for q in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in q, f"Ex{k} « {q.splitlines()[0]} » : il manque {boite}")
        attention = q.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {q.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("formulaires/limites", "exercices-corriges/exponentielle-terminale", "exercices-corriges/logarithme-terminale",
               "exercices-corriges/suites-terminale"):
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/limites-terminale" in retour.get("liees", []), f"lien retour absent : {chemin}")
for chemin in ("exponentielle-terminale", "logarithme-terminale"):
    ok("/ressources-gratuites/exercices-corriges/limites-terminale/" in
       (FRONT / "contenu" / "exercices-corriges" / chemin / "formulaire.md").read_text(encoding="utf-8"),
       f"lien dans le texte de la page {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", CORPS, flags=re.S))
sans_code = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", sans_code, flags=re.S))
sans_code = re.sub(r"::: tableau\n.*?\n:::", "", sans_code, flags=re.S)
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » au lycée")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
for m in re.finditer(r"\$([^$]+)\$", CORPS):
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|infty|sqrt|lim|limits|leqslant|geqslant)\b", m.group(1)),
       f"commande LaTeX sans antislash : {m.group(1)[:40]}")
# exemples de la FAQ : justes, et différents de ceux des exercices et du formulaire des limites
faq = " ".join(r for _, r in INFO["faq"])
ok(sp.limit(t ** 4 - 7 * t ** 3, t, oo) == oo and sp.simplify(x ** 4 - 7 * x ** 3 - x ** 4 * (1 - 7 / x)) == 0, "FAQ : x⁴ − 7x³")
ok(sp.limit((6 * t ** 2 + t) / (3 - 2 * t ** 2), t, oo) == -3
   and sp.simplify((6 * x ** 2 + x) / (3 - 2 * x ** 2) - (6 + 1 / x) / (3 / x ** 2 - 2)) == 0, "FAQ : (6x² + x)/(3 − 2x²) → −3")
ok(sp.limit(3 / (t - 5), t, 5, "+") == oo and sp.limit(3 / (t - 5), t, 5, "-") == -oo, "FAQ : 3/(x − 5)")
ok(sp.simplify(sp.sqrt(x + 1) - sp.sqrt(x) - 1 / (sp.sqrt(x + 1) + sp.sqrt(x))) == 0 and sp.limit(sp.sqrt(t + 1) - sp.sqrt(t), t, oo) == 0,
   "FAQ : √(x + 1) − √x")
ok(sp.limit((t + sp.cos(t)) / t, t, oo) == 1 and all(num((x - 1) / x, z) <= num((x + sp.cos(x)) / x, z) <= num((x + 1) / x, z) for z in grille(0.01, 100)),
   "FAQ : (x + cos x)/x")
ok(sp.limit(t ** 2 * sp.exp(-t), t, oo) == 0 and sp.limit(L(t) / t ** 3, t, oo) == 0, "FAQ : x² e⁻ˣ et ln x / x³")
for ex_faq in ("x⁴ − 7x³ = x⁴(1 − 7/x)", "donc x⁴ − 7x³ tend vers +∞", "(6x² + x)/(3 − 2x²) = (6 + 1/x)/(3/x² − 2)", "6/(−2) = −3 en +∞",
               "la droite y = −3", "3/(x − 5) tend vers +∞ quand x tend vers 5 par la droite et vers −∞ par la gauche", "la droite x = 5",
               "√(x + 1) − √x = 1/(√(x + 1) + √x), qui tend vers 0", "(x − 1)/x ⩽ (x + cos x)/x ⩽ (x + 1)/x",
               "les deux bornes tendent vers 1", "(x + cos x)/x tend aussi vers 1", "x² e⁻ˣ = x²/eˣ tend vers 0", "ln x / x³"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("7x^3", "6x^2 + x", "x - 5}", "\\sqrt{x + 1}", "x + \\cos x", "x^2\\mathrm{e}^{-x}", "2x^2 + 1", "\\sin x}{x}", "\\sin(x)"):
    ok(deja not in CORPS, f"exemple de la FAQ ou du formulaire repris dans les exercices : {deja}")

print(f"{controles} contrôles ({nb_limites} limites recalculées, {nb_egalites} égalités, {nb_comparaisons} comparaisons, "
      f"{nb_approx} arrondis), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
