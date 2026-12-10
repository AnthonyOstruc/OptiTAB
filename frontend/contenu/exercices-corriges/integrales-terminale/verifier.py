# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les primitives et les intégrales (Terminale) ».

    python -X utf8 contenu/exercices-corriges/integrales-terminale/verifier.py

1. Chaque relation écrite dans la page (calculs en bloc et formules en ligne) est
   recalculée avec sympy : les intégrales « \\int_{a}^{b} … \\mathrm{d}x » sont
   calculées, les crochets « \\Big[…\\Big]_{a}^{b} » évalués, une égalité doit
   relier la même fonction ou le même nombre, une comparaison entre nombres doit
   être vraie, chaque « ≈ » doit être la valeur exacte arrondie. Les noms (f, F,
   u, v′, I_n, A(λ)…) prennent leur sens dans l'exercice ou la question où ils
   sont écrits ; les équations écrites sont résolues.
2. Chaque résultat des exercices est recalculé indépendamment (primitives par
   dérivation, intégrales, aires avec valeur absolue, valeur moyenne, suite
   d'intégrales, seuil) et le tableau de variations est contrôlé.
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


x = sp.symbols("x", positive=True)                       # égalités : contrôlées en des points x > 0
t = sp.symbols("t", real=True)                            # limites et équations : variable réelle
n = sp.symbols("n", integer=True, nonnegative=True)       # entier naturel (exercices 3 et 4)
lam = sp.symbols("lam", positive=True)                    # λ de l'exercice 4
E = sp.E
L = sp.log
EXP = sp.exp
oo = sp.oo


def lam_(expr, v=x):
    return sp.Lambda(v, expr)


# ---------------------------------------------------------------- Fonctions de chaque exercice
f1, F1 = 4 * x ** 3 - 6 * x + 1, x ** 4 - 3 * x ** 2 + x
g1, G1 = EXP(2 * x) + 1 / x, EXP(2 * x) / 2 + L(x)
h1, H1 = 2 * x / (x ** 2 + 1), L(x ** 2 + 1)
k1, K1 = sp.cos(x) * EXP(sp.sin(x)), EXP(sp.sin(x))
p1, P1 = 6 * x ** 2 - 2, 2 * x ** 3 - 2 * x + 5
f2, F2 = -x ** 2 + 4 * x, -x ** 3 / 3 + 2 * x ** 2
I_n = sp.Integral(x ** n / (1 + x), (x, 0, 1))
I_n1 = sp.Integral(x ** (n + 1) / (1 + x), (x, 0, 1))
f4, F4 = (x + 2) * EXP(-x), -(x + 3) * EXP(-x)
A4 = 3 - (lam + 3) * EXP(-lam)


def avec_derivees(d):
    """Ajoute « Fp » (écrit F′(x)) pour chaque fonction nommée."""
    for nom in list(d):
        if isinstance(d[nom], sp.Lambda):
            v = d[nom].variables[0]
            d[nom + "p"] = sp.Lambda(v, sp.diff(d[nom].expr, v))
    return d


NOMMES = {
    1: avec_derivees({"f": lam_(f1), "F": lam_(F1), "g": lam_(g1), "G": lam_(G1), "h": lam_(h1), "H": lam_(H1),
                      "k": lam_(k1), "K": lam_(K1), "p": lam_(p1), "P": lam_(P1)}),
    2: avec_derivees({"f": lam_(f2), "F": lam_(F2)}),
    3: {"In": I_n, "In1": I_n1, "I0": L(2), "I1": 1 - L(2)},
    4: avec_derivees({"f": lam_(f4), "F": lam_(F4), "A": lam_(A4, lam)}),
}
# noms propres à une question (u et v de l'intégration par parties, du produit)
NOMMES_Q = {
    (3, 1): avec_derivees({"u": lam_(2 * x + 1), "v": lam_(EXP(x))}),
    (3, 2): avec_derivees({"u": lam_(L(x)), "v": lam_(x ** 3 / 3)}),
    (4, 1): avec_derivees({"u": lam_(x + 2), "v": lam_(EXP(-x))}),
}
VARIABLES = {"x": x, "n": n, "lam": lam}


def INTEG(corps, a, b):
    corps, a, b = sp.sympify(corps), sp.sympify(a), sp.sympify(b)
    if (corps.free_symbols | a.free_symbols | b.free_symbols) - {x, lam}:
        return sp.Integral(corps, (x, a, b))           # dépend de n : calcul numérique plus loin
    return sp.integrate(corps, (x, a, b))


def CROCHET(corps, a, b):
    corps = sp.sympify(corps)
    return corps.subs(x, b) - corps.subs(x, a)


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
BORNE = r"\{((?:[^{}]|\{[^{}]*\})*)\}"
INT_RE = re.compile(r"\\int_" + BORNE + r"\^" + BORNE + r"(.*?)\\mathrm\{d\}x")
CROCHET_RE = re.compile(r"\\Big\[(.*?)\\Big\]_" + BORNE + r"\^" + BORNE)


def vers_sympy(s, ctx):
    s = re.sub(r"(\d)\\,(\d)", r"\1\2", s).replace("\\ ", " ")
    s = s.replace("\\lambda", " lam ").replace("I_{n+1}", " In1 ").replace("I_n", " In ").replace("I_0", " I0 ").replace("I_1", " I1 ")
    s = INT_RE.sub(lambda m: "\\INTEG{" + m.group(3).strip().removesuffix("\\,") + "}{" + m.group(1) + "}{" + m.group(2) + "}", s)
    s = CROCHET_RE.sub(lambda m: "\\CROCHET{" + m.group(1) + "}{" + m.group(2) + "}{" + m.group(3) + "}", s)
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\,", " ").replace("\\;", " ").replace("\\quad", " ").replace("{}", " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("−", "-")
    s = re.sub(r"\b([A-Za-z])'\(", r"\1p(", s)
    # « \cos x\,\mathrm{e}^{…} » : la fonction ne porte que sur x
    s = re.sub(r"\\(sin|cos|ln) ([a-z])(?![A-Za-z0-9(^])", lambda m: f" {'log' if m.group(1) == 'ln' else m.group(1)}({m.group(2)}) ", s)
    s = re.sub(r"\\mathrm\{e\}\^\{", "\\\\EXP{", s)
    s = s.replace("\\mathrm{e}", " EE ").replace("\\ln", " log ").replace("\\sin", " sin ").replace("\\cos", " cos ")
    for nom, nb, fab in (("\\INTEG", 3, lambda a, b, c: f" INTEG(({a}),({b}),({c})) "),
                         ("\\CROCHET", 3, lambda a, b, c: f" CROCHET(({a}),({b}),({c})) "),
                         ("\\EXP", 1, lambda a: f" exp({a}) "), ("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\tfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\sqrt", 1, lambda a: f" sqrt({a}) ")):
        s = macro(s, nom, nb, fab) if s is not None else None
    if s is None or "\\" in s or "'" in s or "_" in s or ":" in s or "[" in s or "]" in s or ";" in s:
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+[0-9]*", s))
    locaux = {**ctx, **VARIABLES, "EE": E, "exp": sp.exp, "sqrt": sp.sqrt, "log": sp.log,
              "sin": sp.sin, "cos": sp.cos, "INTEG": INTEG, "CROCHET": CROCHET}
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
    if not (a.has(sp.Integral) or b.has(sp.Integral)):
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
PASSER = {"x", "y", "n", "a", "\\lambda"}


def passer(m):
    return m.strip() in PASSER


def compare(a, op, b):
    va, vb = float(sp.N(a, 30)), float(sp.N(b, 30))
    return {"=": abs(va - vb) <= 1e-12 * max(1, abs(va)), "<": va < vb, ">": va > vb,
            "\\leqslant": va <= vb + 1e-12, "\\geqslant": va >= vb - 1e-12, "\\neq": abs(va - vb) > 1e-12}[op]


# Équations écrites dans la page : leurs solutions réelles doivent être exactement celles-ci
EQUATIONS = {
    (2, "-x^2 + 3x = 0"): {0, 3},
    (2, "x(3 - x) = 0"): {0, 3},
}
# Affirmations fausses des encadrés « Erreur fréquente » : chacune doit être réellement fausse
FAUSSES = set()

parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux = [(0, 0, parties[0])]
for i in range(1, len(parties), 2):
    k = int(parties[i])
    qs = re.split(r"^#### Question (\d+) :", parties[i + 1], flags=re.M)
    morceaux.append((k, 0, qs[0]))
    morceaux += [(k, int(qs[j]), qs[j + 1]) for j in range(1, len(qs), 2)]
nb_egalites = nb_approx = nb_comparaisons = nb_integrales = 0
vues_fausses, vues_equations = set(), set()
for k, q, txt in morceaux:
    ctx = {**NOMMES.get(k, {}), **NOMMES_Q.get((k, q), {})}
    ok("\\iff" not in txt and "\\lim" not in txt, f"Ex{k} Q{q} : écriture non prévue par ce vérificateur (\\iff, \\lim)")
    blocs = [" ".join(re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b).split()) for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S)]
    lignes = [" ".join(s.split()) for s in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    for brut in blocs + lignes:
        nb_integrales += brut.count("\\int_")
        if "\\to" in brut or "\\infty" in brut or "\\in " in brut:
            continue
        # « ≈ » : la valeur exacte arrondie doit donner le nombre écrit
        for m in re.finditer(r"([^=≈<>]+?)\\approx\s*(" + NOMBRE + ")", brut):
            gauche = vers_sympy(re.split(r"\\leqslant|\\geqslant", m.group(1))[-1], ctx)
            if gauche is None or gauche.free_symbols:
                continue
            ecrit_ = m.group(2).replace("\\,", "")
            nombre = float(ecrit_.replace("{,}", "."))
            dec = len(ecrit_.split("{,}")[1]) if "{,}" in ecrit_ else 0
            nb_approx += 1
            ok(abs(float(sp.N(gauche, 30)) - nombre) <= 0.5 * 10 ** -dec + 1e-12, f"Ex{k} Q{q} : arrondi faux « {brut} » ({float(sp.N(gauche))})")
        if not re.search(OPS, brut):
            continue
        if (k, brut) in EQUATIONS:
            vues_equations.add((k, brut))
            a, b = (vers_sympy(c, ctx) for c in brut.split(" = "))
            sol = sp.solveset((a - b).subs(x, t), t, sp.Reals) if a is not None and b is not None else None
            ok(sol == sp.FiniteSet(*EQUATIONS[(k, brut)]), f"Ex{k} Q{q} : l’équation « {brut} » a pour solutions {sol}")
            continue
        morceaux_ = re.split(OPS, brut)
        membres, ops = morceaux_[0::2], morceaux_[1::2]
        if (k, brut) in FAUSSES:
            vues_fausses.add((k, brut))
            a, b = vers_sympy(membres[0], ctx), vers_sympy(membres[1], ctx)
            ok(a is not None and b is not None and not egales(a, b), f"Ex{k} : l’erreur fréquente « {brut} » est en fait juste")
            continue
        vals = [vers_sympy(m, ctx) for m in membres]
        for i, op in enumerate(ops):
            a, b = vals[i], vals[i + 1]
            if op == "\\approx" or passer(membres[i]) or passer(membres[i + 1]) or a is None or b is None:
                continue
            if op == "=":
                nb_egalites += 1
                ok(egales(a, b), f"Ex{k} Q{q} : égalité fausse « {brut} » ({membres[i]} ≠ {membres[i + 1]})")
            elif not a.free_symbols and not b.free_symbols:
                nb_comparaisons += 1
                ok(compare(a, op, b), f"Ex{k} Q{q} : comparaison fausse « {brut} »")
ok(vues_fausses == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_fausses}")
ok(vues_equations == set(EQUATIONS), f"équations non retrouvées : {set(EQUATIONS) - vues_equations}")
ok(nb_egalites >= 160 and nb_approx >= 20 and nb_comparaisons >= 5 and nb_integrales >= 46,
   f"seulement {nb_egalites} égalités, {nb_approx} arrondis, {nb_comparaisons} comparaisons, {nb_integrales} intégrales")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
def grille(a, b, m=400):
    return [a + (b - a) * (i + 0.5) / m for i in range(m)]


def num(expr, z, v=x):
    return float(expr.subs(v, z))


def integrale(expr, a, b):
    return sp.simplify(sp.integrate(expr, (x, a, b)))


# Exercice 1
for nom_, prim, fn in (("F", F1, f1), ("G", G1, g1), ("H", H1, h1), ("K", K1, k1), ("P", P1, p1)):
    ok(sp.simplify(sp.diff(prim, x) - fn) == 0, f"Ex1 : {nom_}′ ≠ fonction de départ")
ok(P1.subs(x, 1) == 5 and sp.solve(sp.Symbol("C") + 2 - 2 - 5, sp.Symbol("C")) == [5], "Ex1 Q3 : P(1) = 5 et C = 5")
ok(2 * 2 ** 3 - 2 * 2 == 12 and 5 - 12 == -7, "Ex1 Q3 : erreur fréquente C = −7")
ok(integrale(2 * x - 1, 1, 3) == 6 and integrale(3 / x, 1, E) == 3, "Ex1 Q4 : 6 et 3")
ok(all(num(2 * x - 1, z) > 0 for z in grille(1, 3)) and (1 + 5) * 2 / 2 == 6, "Ex1 Q4 : trapèze")
for phrase, quoi in (("On pose $u(x) = x^2 + 1$, de dérivée $u'(x) = 2x$", "Ex1 Q2 : u de h"),
                     ("On pose $u(x) = \\sin x$, de dérivée $u'(x) = \\cos x$", "Ex1 Q2 : u de k"),
                     ("Les primitives de $p$ sont donc les fonctions $x \\mapsto 2x^3 - 2x + C$", "Ex1 Q3"),
                     ("La condition $P(1) = 5$ impose donc $C = 5$.", "Ex1 Q3 : C")):
    ecrit(phrase, quoi)
ok(sp.diff(EXP(2 * x), x) == 2 * EXP(2 * x) and sp.diff(L(x ** 2 + 1), x).subs(x, 1) == 1, "Ex1 : erreurs fréquentes Q1 et Q2")

# Exercice 2
ok(integrale(f2, 0, 4) == sp.Rational(32, 3) and all(num(f2, z) >= 0 for z in grille(0, 4)), "Ex2 Q1 : 32/3 et f ⩾ 0")
ok(sp.solveset((f2 - x).subs(x, t), t, sp.Reals) == sp.FiniteSet(0, 3) and f2.subs(x, 3) == 3, "Ex2 Q2 : points communs")
ok(all(num(f2 - x, z) >= 0 for z in grille(0, 3)) and integrale(f2 - x, 0, 3) == sp.Rational(9, 2), "Ex2 Q2 : aire 9/2")
ok(integrale(f2, 0, 3) == 9 and sp.Rational(9) - sp.Rational(9, 2) == sp.Rational(9, 2), "Ex2 Q2 : erreur fréquente")
ok(integrale(f2, 0, 4) / 4 == sp.Rational(8, 3) and sp.maximum(f2, x, sp.Interval(0, 4)) == 4, "Ex2 Q3 : μ = 8/3, maximum 4")
ok(integrale(f2, 0, 5) == sp.Rational(25, 3) and integrale(f2, 4, 5) == -sp.Rational(7, 3), "Ex2 Q4 : 25/3 et −7/3")
ok(abs(float(sp.Integral(sp.Abs(f2.subs(x, t)), (t, 0, 5)).evalf(30)) - 13) < 1e-12, "Ex2 Q4 : aire totale 13")
ok(all(num(f2, z) <= 0 for z in grille(4, 5)), "Ex2 Q4 : f ⩽ 0 sur [4 ; 5]")
ok(F2.subs(x, 4) == sp.Rational(32, 3) and (sp.Rational(64, 3) + 32) == sp.Rational(160, 3), "Ex2 Q1 : primitive et erreur fréquente")

# Exercice 3
ok(integrale((2 * x + 1) * EXP(x), 0, 1) == E + 1, "Ex3 Q1 : e + 1")
ok(sp.simplify(integrale(x ** 2 * L(x), 1, E) - (2 * E ** 3 + 1) / 9) == 0, "Ex3 Q2 : (2e³ + 1)/9")
ok(abs(float(E ** 3 / 3 + (E ** 3 - 1) / 9) - 8.82) < 0.005, "Ex3 Q2 : erreur fréquente ≈ 8,82")
In_ex = [sp.simplify(sp.integrate(x ** j / (1 + x), (x, 0, 1))) for j in range(9)]
ok(In_ex[0] == L(2) and sp.simplify(In_ex[1] - (1 - L(2))) == 0, "Ex3 Q3 : I₀ et I₁")
ok(all(sp.simplify(In_ex[j] + In_ex[j + 1] - sp.Rational(1, j + 1)) == 0 for j in range(8)), "Ex3 Q3 : Iₙ + Iₙ₊₁ = 1/(n + 1)")
ok(all(0 <= float(In_ex[j]) <= 1 / (j + 1) for j in range(9)) and all(float(In_ex[j + 1]) < float(In_ex[j]) for j in range(8)),
   "Ex3 Q4 : encadrement et décroissance")
ok(float(In_ex[0]) > 0.5 and float(sp.Integral(x ** 30 / (1 + x), (x, 0, 1)).evalf()) < 1 / 31, "Ex3 Q4 : faux majorant et limite")
ok(sp.Rational(1, 2) / sp.Rational(3, 2) == sp.Rational(1, 3), "Ex3 Q3 : erreur fréquente 1/3")
for phrase, quoi in (("On pose $u(x) = 2x + 1$ et $v'(x) = \\mathrm{e}^{x}$, d’où $u'(x) = 2$ et $v(x) = \\mathrm{e}^{x}$.", "Ex3 Q1 : u et v"),
                     ("On pose $u(x) = \\ln x$ et $v'(x) = x^2$, d’où $u'(x) = \\dfrac{1}{x}$ et $v(x) = \\dfrac{x^3}{3}$.", "Ex3 Q2 : u et v"),
                     ("D’après le théorème des gendarmes, la suite $(I_n)$ converge vers $0$.", "Ex3 Q4")):
    ecrit(phrase, quoi)

# Exercice 4
ok(sp.simplify(sp.diff(f4, x) + (x + 1) * EXP(-x)) == 0, "Ex4 Q1 : f′")
ok(all(num(sp.diff(f4, x), z) < 0 and num(f4, z) > 0 for z in grille(0, 60)), "Ex4 Q1 : f décroissante et positive")
ok(f4.subs(x, 0) == 2 and sp.limit(f4.subs(x, t), t, oo) == 0, "Ex4 Q1 : de 2 vers 0")
ecrit("x : 0, +\\infty\nf'(x) : , -,\nf(x) : +/2, -/0", "Ex4 : tableau de variations")
ok(sp.simplify(sp.diff(F4, x) - f4) == 0 and F4.subs(x, 0) == -3, "Ex4 Q2 : F′ = f et F(0) = −3")
ok(sp.simplify(sp.integrate(f4, (x, 0, lam)) - A4) == 0, "Ex4 Q3 : A(λ)")
ok(sp.limit(A4.subs(lam, t), t, oo) == 3, "Ex4 Q3 : limite 3")
seuil = next(j for j in range(60) if 3 - (j + 3) * math.exp(-j) >= 2.99)
ok(seuil == 7, f"Ex4 Q4 : seuil {seuil}")
ok(all((j + 4) * math.exp(-j - 1) < (j + 3) * math.exp(-j) for j in range(60)), "Ex4 Q4 : (n + 3)e⁻ⁿ décroissante")
ecrit("Le plus petit entier naturel $n$ tel que $A(n) \\geqslant 2{,}99$ est $n = 7$.", "Ex4 Q4 : résultat")
ecrit("s’écrit $3 - (n + 3)\\,\\mathrm{e}^{-n} \\geqslant 2{,}99$, soit $(n + 3)\\,\\mathrm{e}^{-n} \\leqslant 0{,}01$", "Ex4 Q4 : traduction")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

for nom_, fn, expr, zs in (("f1", FIG.f1, f1, (-1.5, 0.3, 1.8)), ("F1", FIG.F1, F1, (-1.5, 0.3, 1.8)),
                           ("fam1(5)", FIG.fam1(5), P1, (-1.2, 0.4, 1.6)), ("d1", FIG.d1, 2 * x - 1, (1.0, 2.5)),
                           ("q1", FIG.q1, 3 / x, (0.8, 2.0, 3.4)), ("f2", FIG.f2, f2, (-0.5, 1.5, 4.7)),
                           ("g2", FIG.g2, x, (0.5, 3.0)), ("a3", FIG.a3, (2 * x + 1) * EXP(x), (-0.3, 0.5, 1.0)),
                           ("b3", FIG.b3, x ** 2 * L(x), (0.4, 1.5, 3.0)), ("i3(0)", FIG.i3(0), 1 / (1 + x), (0.2, 0.9)),
                           ("i3(5)", FIG.i3(5), x ** 5 / (1 + x), (0.2, 0.9)), ("f4", FIG.f4, f4, (0.0, 1.5, 7.0)),
                           ("F4", FIG.F4, F4, (0.0, 1.5, 7.0)), ("A4", lambda z: FIG.A4(z), A4.subs(lam, x), (0.5, 3.0, 9.0)),
                           ("r4n", FIG.r4n, (x + 3) * EXP(-x), (5.0, 7.0, 9.0))):
    ok(all(abs(fn(z) - float(expr.subs(x, z))) < 1e-12 for z in zs), f"figure : {nom_} n’est pas la fonction de la page")
ok(FIG.EX1_C == (1, 5) and FIG.EX1_I == (1, 3) and FIG.EX2_INTER == (0, 3) and FIG.EX2_MOY == sp.Rational(8, 3)
   and FIG.EX3_N == (1, 2, 5, 10) and FIG.EX4_SEUIL == (sp.Rational(1, 100), 7), "figure : données de la page")
racines = sorted(float(r) for r in sp.Poly(f1, x).nroots() if abs(sp.im(r)) < 1e-12)
ok(all(abs(a - b) < 1e-9 for a, b in zip(racines, FIG.RAC1)) and [f"{r:.2f}" for r in racines] == ["-1.30", "0.17", "1.13"],
   f"figure : zéros de f {racines}")
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for frag, quoi in (("aire(d1, 1, 3)", "trapèze de 1 à 3"), ("aire(q1, 1, e,", "domaine de 1 à e"), ("aire(f2, 0, 4)", "domaine de 0 à 4"),
                   ("aire(f2, 0, 3, g2,", "domaine entre parabole et droite"), ("aire(f2, 4, 5,", "morceau sous l’axe"),
                   ("aire(a3, 0, 1)", "domaine (2x + 1)eˣ"), ("aire(b3, 1, e)", "domaine x² ln x"), ("aire(i3(0), 0, 1)", "domaine I₀"),
                   (r"\pnt[otRed]{1}{5}", "point (1 ; 5)"), (r"\guides{1}{5}", "guides (1 ; 5)"), (r"\pnt[otRed]{3}{3}", "point (3 ; 3)"),
                   (r"\pnt[otRed]{0}{2}", "point (0 ; 2)"), (r"\pnt[otRed]{0}{-3}", "point (0 ; −3)"), ("horiz(3, 0, 10.5)", "asymptote y = 3"),
                   (r"\frac{32}{3} \approx 10{,}67", "légende 32/3"), ("aire $= 4{,}5$", "légende 4,5"), (r"\mu = \frac{8}{3}", "légende μ"),
                   (r"\frac{32}{3} - \frac{7}{3} = \frac{25}{3}", "légende 25/3"), (r"\frac{32}{3} + \frac{7}{3} = 13", "légende 13"),
                   (r"\mathrm{e} + 1 \approx 3{,}72", "légende e + 1"), (r"\frac{2\mathrm{e}^3 + 1}{9} \approx 4{,}57", "légende (2e³ + 1)/9"),
                   (r"3\ln\mathrm{e} - 3\ln 1 = 3", "légende 3"), (r"\frac{(1 + 5) \times 2}{2} = 6", "légende 6"),
                   (r"$F(x) = -(x + 3)\,\mathrm{e}^{-x}$ : $F' = f$ et $F(0) = -3$", "légende F")):
    ok(frag in src, f"figures.py : {quoi} ({frag})")
alts = " ".join(f["alt"] for f in INFO["figures"])
for nombre in ("−1,30", "0,17", "1,13", "(1 ; 5)", "32/3", "10,67", "(3 ; 3)", "4,5", "8/3", "25/3", "13 unités", "3,72", "4,57",
               "I₀ = ln 2", "1/(n + 1)", "(0 ; 2)", "(0 ; −3)", "y = 3", "n = 7", "0,054", "0,022", "0,009", "= 6", "= 3"):
    ok(nombre in alts, f"textes des images : {nombre} absent")
ok(f"{8 * math.exp(-5):.3f}" == "0.054" and f"{9 * math.exp(-6):.3f}" == "0.022" and f"{10 * math.exp(-7):.3f}" == "0.009", "textes des images : barres")
# les schémas des énoncés ne donnent pas les réponses
for i, nom_, interdits in ((0, "tableau-des-primitives", ("x⁴", "4x³")), (5, "parabole-moins-x2", ("(3 ; 3)", "32/3", "4,5", "8/3", "13")),
                           (10, "formule-de-l-integration", ("e + 1", "4,57", "ln 2")), (15, "aire-a-lambda-sous", ("tend vers", "3 −", "2,99", "n = 7"))):
    alt = INFO["figures"][i]["alt"]
    ok(INFO["figures"][i]["nom"].startswith(nom_), f"figure d’énoncé {i + 1}")
    ok(not any(z in alt for z in interdits), f"énoncé : l’image {nom_} donne une réponse")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "terminale" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 5, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["terminale/calcul-integral", "terminale/primitives"], "chapitres remplacés (redirection des anciennes pages)")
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
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("formulaires/primitives", "formulaires/methodes-d-integration", "formulaires/primitive-de-ln",
               "exercices-corriges/exponentielle-terminale", "exercices-corriges/logarithme-terminale", "exercices-corriges/limites-terminale"):
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/integrales-terminale" in retour.get("liees", []), f"lien retour absent : {chemin}")
for chemin in ("exponentielle-terminale", "logarithme-terminale"):
    ok("/ressources-gratuites/exercices-corriges/integrales-terminale/" in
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
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for m in (re.match(r"(.*)", f_, re.S) for f_ in formules):
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|infty|sqrt|int|leqslant|geqslant|mathrm|lambda|ln)\b", m.group(1)),
       f"commande LaTeX sans antislash : {m.group(1)[:40]}")
# exemples de la FAQ : justes, et différents de ceux des exercices et des formulaires liés
faq = " ".join(r for _, r in INFO["faq"])
ok(sp.diff(x ** 3 + x ** 2, x) == 3 * x ** 2 + 2 * x, "FAQ : x³ + x²")
ok(sp.simplify(sp.diff(L(t ** 3 + 1), t) - 3 * t ** 2 / (t ** 3 + 1)) == 0
   and sp.solveset(t ** 3 + 1 > 0, t, sp.Reals) == sp.Interval.open(-1, oo), "FAQ : ln(x³ + 1) sur ]−1 ; +∞[")
ok(sp.integrate(3 * x ** 2 + 1, (x, 0, 2)) == 10, "FAQ : intégrale 10")
ok(sp.integrate(x - x ** 2, (x, 0, 1)) == sp.Rational(1, 6) and all(z >= z ** 2 for z in grille(0, 1)), "FAQ : aire 1/6")
ok(sp.integrate(x ** 2, (x, 0, 3)) == 9, "FAQ : valeur moyenne 3")
ok(sp.simplify(sp.integrate(x * EXP(2 * x), (x, 0, 1)) - (E ** 2 + 1) / 4) == 0, "FAQ : (e² + 1)/4")
for ex_faq in ("une primitive de 3x² + 2x sur ℝ est x³ + x²", "la dérivée de x³ + x² est 3x² + 2x", "u(x) = x³ + 1",
               "strictement positif sur ]−1 ; +∞[", "une primitive y est ln(x³ + 1)", "une primitive de 3x² + 1 est x³ + x",
               "(8 + 2) − 0 = 10", "entre y = x et y = x² sur [0 ; 1]", "(x − x²) dx = 1/2 − 1/3 = 1/6",
               "l’intégrale de x² vaut 9", "9/3 = 3", "u(x) = x et v′(x) = e^(2x)", "x e^(2x) dx vaut (e² + 1)/4"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("3x^2 + 2x", "x^3 + 1", "3x^2 + 1", "x - x^2", "\\mathrm{e}^{2x}\\,\\mathrm{d}x", "x\\,\\mathrm{e}^{2x}", "2x\\,\\mathrm{e}^{x^2}",
             "x\\,\\mathrm{e}^x", "x\\,\\mathrm{e}^{x}", "x\\sin x", "\\sqrt{1 - x^2}", "{1 + \\mathrm{e}^x}", "\\int_{0}^{1} x^2", "x\\ln x", "x \\ln x"):
    ok(deja not in CORPS, f"exemple de la FAQ ou d’un formulaire lié repris dans les exercices : {deja}")

print(f"{controles} contrôles ({nb_integrales} intégrales lues, {nb_egalites} égalités, {nb_comparaisons} comparaisons, "
      f"{nb_approx} arrondis), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
