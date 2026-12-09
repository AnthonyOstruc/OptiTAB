# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur la fonction logarithme népérien (Terminale) ».

    python -X utf8 contenu/exercices-corriges/logarithme-terminale/verifier.py

1. Chaque relation écrite dans la page (calculs en bloc et formules en ligne) est
   recalculée avec sympy : une égalité doit relier la même fonction ou le même
   nombre, une comparaison entre nombres doit être vraie, chaque « ≈ » doit être
   la valeur exacte arrondie. Les équations sont résolues (solutions annoncées
   et aucune autre), chaque chaîne de « ⟺ » est contrôlée maillon par maillon
   sur son domaine (mêmes solutions, ou même ensemble pour une inéquation).
2. Chaque résultat des exercices est recalculé indépendamment (formes en ln 2
   et ln 3, solutions, limites, dérivées, extremums, tangente, encadrement,
   position relative) et les tableaux de variations sont contrôlés.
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


def exo(k):
    return re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)[k]


def fr(v, dec):
    """Écriture LaTeX française d'un arrondi : 0,995 → 0{,}995."""
    return f"{v:.{dec}f}".replace(".", "{,}")


x = sp.symbols("x", positive=True)
n, X = sp.symbols("n X", real=True)
E = sp.E
L = sp.log

# ---------------------------------------------------------------- Fonctions et nombres de chaque exercice
def derivees(nom, expr):
    return {nom: sp.Lambda(x, expr), nom + "p": sp.Lambda(x, sp.diff(expr, x))}


f3 = x * L(x)
g4 = x ** 2 - 1 + L(x)
f4 = x - 1 - L(x) / x
NOMMES = {
    1: {"A": L(72), "B": L(sp.Rational(9, 16)), "C": L(18) - L(12), "D": sp.exp(2 * L(3)),
        "E": L(sp.exp(7) / sp.exp(2)), "F": L(E * sp.sqrt(E))},
    3: {**derivees("f", f3)},
    4: {**derivees("f", f4), **derivees("g", g4)},
}
VARIABLES = {"x": x, "n": n, "X": X}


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
    s = s.replace("\\mathrm{e}", " EE ").replace("\\ln", " log ")
    for nom, nb, fab in (("\\EXP", 1, lambda a: f" exp({a}) "), ("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\tfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\sqrt", 1, lambda a: f" sqrt({a}) ")):
        s = macro(s, nom, nb, fab) if s is not None else None
    if s is None or "\\" in s or "'" in s or "_" in s or ":" in s or "[" in s or "]" in s:
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+", s))
    locaux = {**NOMMES.get(k, {}), **VARIABLES, "EE": E, "exp": sp.exp, "sqrt": sp.sqrt, "log": sp.log}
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
        if sp.simplify(sp.expand_log(a - b, force=True)) == 0:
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


def racines(expr, var, a, b, pas=6000):
    """Zéros réels de expr sur ]a ; b[ : changements de signe sur une grille fine, affinés par dichotomie."""
    fn = sp.lambdify(var, expr, "math")

    def val(z):
        try:
            v = fn(z)
            return v if isinstance(v, float) or isinstance(v, int) else None
        except (ValueError, ZeroDivisionError, OverflowError):
            return None
    zs = [a + (b - a) * (i + 0.5) / pas for i in range(pas)]
    vs = [val(z) for z in zs]
    trouves = []
    for z0, z1, v0, v1 in zip(zs, zs[1:], vs, vs[1:]):
        if v0 is None or v1 is None:
            continue
        if v0 == 0:
            trouves.append(z0)
        elif v0 * v1 < 0:
            lo, hi = z0, z1
            for _ in range(80):
                m = (lo + hi) / 2
                if (val(m) > 0) == (v0 > 0):
                    lo = m
                else:
                    hi = m
            trouves.append((lo + hi) / 2)
    return trouves


OPS = r"(=|<|>|\\leqslant|\\geqslant|\\approx|\\neq)"
NOMBRE = r"-?\d+(?:\\,\d{3})*(?:\{,\}\d+(?:\\,\d+)*)?"
PASSER = {"x", "n", "X", "y", "\\Delta"}


def passer(m):
    return m.strip() in PASSER or re.fullmatch(r"[xX]_\d", m.strip()) is not None


def compare(a, op, b):
    va, vb = float(sp.N(a, 30)), float(sp.N(b, 30))
    return {"=": abs(va - vb) <= 1e-12 * max(1, abs(va)), "<": va < vb, ">": va > vb,
            "\\leqslant": va <= vb + 1e-12, "\\geqslant": va >= vb - 1e-12, "\\neq": abs(va - vb) > 1e-12}[op]


# Équations écrites dans la page : variable et solutions réelles (aucune autre ne doit exister sur le domaine)
ALPHA = float(sp.nsolve(f3 - 1, x, 1.7))
EQUATIONS = {
    (1, "\\ln(2x - 1) = 0"): (x, [1], (0.5, 60)),
    (1, "\\ln(x + 3) = 2"): (x, [E ** 2 - 3], (1e-9, 60)),
    (1, "\\mathrm{e}^{x} = 5"): (x, [L(5)], (1e-9, 30)),
    (1, "3\\,\\mathrm{e}^{2x} - 1 = 11"): (x, [L(2)], (1e-9, 30)),
    (1, "2x = 2\\ln 2"): (x, [L(2)], (1e-9, 30)),
    (2, "\\ln x + \\ln(x - 3) = \\ln 4"): (x, [4], (3, 60)),
    (2, "\\ln\\left(x^2 - 3x\\right) = \\ln 4"): (x, [4], (3, 60)),
    (2, "(\\ln x)^2 - \\ln x - 2 = 0"): (x, [1 / E, E ** 2], (1e-9, 60)),
    (2, "X^2 - X - 2 = 0"): (X, [-1, 2], (-30, 30)),
    (2, "\\mathrm{e}^{x} = -1"): (x, [], (1e-9, 30)),
    (3, "f(x) = 1"): (x, [ALPHA], (1e-9, 60)),
}
# x = −1 est l'autre solution de ln(x² − 3x) = ln 4 (x < 0), contrôlée à part
ok(abs(valeur(L(x ** 2 - 3 * x) - L(4), -1)) < 1e-12, "Ex2 : x = −1 vérifie ln(x² − 3x) = ln 4")
ok(abs(valeur(2 * x + 1, -2) + 3) < 1e-12, "Ex2 erreur : pour x = −2, 2x + 1 = −3")
# Affirmations fausses des encadrés « Erreur fréquente » : chacune doit être réellement fausse
FAUSSES = {
    (1, "\\ln 18 - \\ln 12 = \\ln 6"),
    (1, "\\mathrm{e}^{2\\ln 3} = 2 \\times 3"),
    (1, "x + 3 = \\ln 2"),
    (1, "\\ln\\left(3\\,\\mathrm{e}^{2x} - 1\\right) = 3 \\times 2x - 1"),
    (2, "2x + 1 = -3"),
    (3, "f'(x) = \\dfrac{1}{x}"),
    (3, "\\ln\\mathrm{e} = 0"),
    (3, "f(\\mathrm{e}) = 0"),
}
ok(sp.exp(2 * L(3)) == 9 and 2 * 3 == 6, "Ex1 erreur : 9 et non 6")
ok(sp.solveset(x + 3 - L(2), x, sp.S.Reals) != sp.FiniteSet(E ** 2 - 3), "Ex1 erreur : x + 3 = ln 2 ne donne pas e² − 3")
# Chaînes de « ⟺ » : domaine de chacune (bornes ouvertes) ; celles écrites avec des lettres
# génériques (a, b, k, A, B) sont des règles du cours, non recalculées ici.
DOMAINES = {
    (1, "\\ln(2x - 1) = 0"): (x, 0.5, 60),
    (1, "\\ln(x + 3) = 2"): (x, -3, 60),
    (1, "\\mathrm{e}^{x} = 5"): (x, -30, 30),
    (1, "3\\,\\mathrm{e}^{2x} - 1 = 11"): (x, -30, 30),
    (2, "\\ln x + \\ln(x - 3) = \\ln 4"): (x, 3, 60),
    (2, "\\ln(2x + 1) \\leqslant \\ln(x + 4)"): (x, -0.5, 60),
    (2, "\\ln x = -1"): (x, 0, 60),
    (2, "\\ln x = 2"): (x, 0, 60),
    (2, "0{,}8^n \\leqslant 0{,}01"): (n, 0, 80),
    (3, "\\ln x + 1 \\geqslant 0"): (x, 0, 60),
}
SANS_VERIF = {
    (0, "\\ln a = \\ln b \\iff a = b"), (0, "\\ln a < \\ln b \\iff a < b"), (0, "\\ln x = k \\iff x = \\mathrm{e}^{k}"),
    (2, "\\ln A = \\ln B \\iff A = B"), (2, "\\ln a \\leqslant \\ln b \\iff a \\leqslant b"),
    (2, "\\ln x = X \\iff x = \\mathrm{e}^{X}"),
}


def relation(part, k):
    """« gauche op droite » (op = <, >, ⩽, ⩾ ou =) ; d'autres « = » à droite sont des égalités de nombres."""
    part = re.sub(r"\\approx.*$", "", part).strip()
    morceaux = re.split(OPS, part)
    membres, ops = morceaux[0::2], morceaux[1::2]
    if len(ops) < 1 or any(o not in ("=", "<", ">", "\\leqslant", "\\geqslant") for o in ops):
        return None
    vals = [vers_sympy(m, k) for m in membres]
    if any(v is None for v in vals):
        return None
    for a, o, b in zip(vals[1:], ops[1:], vals[2:]):
        ok(not a.free_symbols and not b.free_symbols and compare(a, o, b), f"Ex{k} : « {part} » ({o})")
    return vals[0], ops[0], vals[1]


def ensemble(rel, var, a, b):
    """Solutions d'une relation sur ]a ; b[ : liste de zéros, ou vecteur de vérité sur une grille."""
    g, op, d = rel
    if op == "=":
        return ("=", sorted(racines(g - d, var, a, b)))
    fn = sp.lambdify(var, g - d, "math")
    grille = [a + (b - a) * (i + 0.37) / 2000 for i in range(2000)]
    signe = {"<": lambda v: v < 0, ">": lambda v: v > 0, "\\leqslant": lambda v: v <= 0, "\\geqslant": lambda v: v >= 0}[op]
    return ("ineq", [signe(fn(z)) for z in grille])


def meme(e1, e2):
    if e1[0] != e2[0]:
        return False
    if e1[0] == "=":
        return len(e1[1]) == len(e2[1]) and all(abs(p - q) < 1e-7 for p, q in zip(e1[1], e2[1]))
    return e1[1] == e2[1]


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux = [(0, parties[0])] + [(int(parties[i]), parties[i + 1]) for i in range(1, len(parties), 2)]
nb_egalites = nb_approx = nb_comparaisons = nb_chaines = 0
vues_fausses, vues_equations, vues_chaines = set(), set(), set()
for k, txt in morceaux:
    blocs = [" ".join(re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b).split()) for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S)]
    lignes = [" ".join(s.split()) for s in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    for brut in blocs + lignes:
        if "\\lim" in brut or "\\to" in brut or "\\infty" in brut or "\\in " in brut:
            continue
        # « ≈ » : la valeur exacte arrondie doit donner le nombre écrit
        for m in re.finditer(r"([^=≈<>]+?)\\approx\s*(" + NOMBRE + ")", brut):
            gauche = vers_sympy(re.split(r"\\iff|\\leqslant|\\geqslant", m.group(1))[-1], k)
            if gauche is None or gauche.free_symbols:
                continue
            ecrit_ = m.group(2).replace("\\,", "")
            nombre = float(ecrit_.replace("{,}", "."))
            dec = len(ecrit_.split("{,}")[1]) if "{,}" in ecrit_ else 0
            nb_approx += 1
            ok(abs(float(sp.N(gauche, 30)) - nombre) <= 0.5 * 10 ** -dec + 1e-12, f"Ex{k} : arrondi faux « {brut} » ({float(gauche)})")
        # chaînes d'équivalences
        if "\\iff" in brut:
            maillons = [p.strip() for p in brut.split("\\iff")]
            if (k, brut) in SANS_VERIF:
                vues_chaines.add((k, brut))
                continue
            cle = (k, maillons[0])
            if cle not in DOMAINES:
                erreurs.append(f"Ex{k} : chaîne d'équivalences sans domaine « {brut} »")
                continue
            vues_chaines.add(cle)
            var, a, b = DOMAINES[cle]
            rels = [relation(p, k) for p in maillons]
            if any(r is None for r in rels):
                erreurs.append(f"Ex{k} : chaîne illisible « {brut} »")
                continue
            ens = [ensemble(r, var, a, b) for r in rels]
            nb_chaines += 1
            for p, q, e1, e2 in zip(maillons, maillons[1:], ens, ens[1:]):
                ok(meme(e1, e2), f"Ex{k} : « {p} » et « {q} » ne sont pas équivalentes sur ]{a} ; {b}[")
            continue
        if not re.search(OPS, brut):
            continue
        morceaux_ = re.split(OPS, brut)
        membres, ops = morceaux_[0::2], morceaux_[1::2]
        if (k, brut) in FAUSSES:
            vues_fausses.add((k, brut))
            a, b = vers_sympy(membres[0], k), vers_sympy(membres[1], k)
            ok(a is not None and b is not None and not egales(a, b), f"Ex{k} : l’erreur fréquente « {brut} » est en fait juste")
            continue
        if (k, brut) in EQUATIONS:
            vues_equations.add((k, brut))
            var, sols, (a, b) = EQUATIONS[(k, brut)]
            g, d = vers_sympy(membres[0], k), vers_sympy(membres[1], k)
            ok(g is not None and d is not None, f"Ex{k} : équation illisible « {brut} »")
            if g is not None and d is not None:
                for s_ in sols:
                    ok(abs(valeur(g - d, s_)) < 1e-9, f"Ex{k} : {s_} ne vérifie pas « {brut} »")
                trouvees = racines(g - d, var, a, b)
                attendues = sorted(float(s_) for s_ in sols if a < float(s_) < b)
                ok(len(trouvees) == len(attendues) and all(abs(p - q) < 1e-7 for p, q in zip(trouvees, attendues)),
                   f"Ex{k} : « {brut} » a pour solutions {trouvees} sur ]{a} ; {b}[")
            continue
        vals = [vers_sympy(m, k) for m in membres]
        for i, op in enumerate(ops):
            a, b = vals[i], vals[i + 1]
            if op == "\\approx" or passer(membres[i]) or passer(membres[i + 1]) or a is None or b is None:
                continue
            if op == "=":
                nb_egalites += 1
                ok(egales(a, b), f"Ex{k} : égalité fausse « {brut} » ({membres[i]} ≠ {membres[i + 1]})")
            elif not a.free_symbols and not b.free_symbols:
                nb_comparaisons += 1
                ok(compare(a, op, b), f"Ex{k} : comparaison fausse « {brut} »")
ok(vues_fausses == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_fausses}")
ok(vues_equations == set(EQUATIONS), f"équations non retrouvées : {set(EQUATIONS) - vues_equations}")
ok(vues_chaines == set(DOMAINES) | SANS_VERIF, f"chaînes non retrouvées : {(set(DOMAINES) | SANS_VERIF) - vues_chaines}")
ok(nb_egalites >= 78 and nb_approx >= 14 and nb_comparaisons >= 11 and nb_chaines == len(DOMAINES),
   f"seulement {nb_egalites} égalités, {nb_approx} arrondis, {nb_comparaisons} comparaisons, {nb_chaines} chaînes")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
def forme_ln(v, a2, a3):
    """v = a2 ln 2 + a3 ln 3 (avec la décomposition en facteurs premiers)."""
    return sp.simplify(sp.expand_log(v, force=True) - (a2 * L(2) + a3 * L(3))) == 0


# Exercice 1
ok(sp.factorint(72) == {2: 3, 3: 2} and forme_ln(L(72), 3, 2), "Ex1 Q1 : A = 3 ln 2 + 2 ln 3")
ok(forme_ln(L(sp.Rational(9, 16)), -4, 2), "Ex1 Q1 : B = 2 ln 3 − 4 ln 2")
ok(forme_ln(L(18) - L(12), -1, 1) and sp.Rational(18, 12) == sp.Rational(3, 2), "Ex1 Q1 : C = ln 3 − ln 2")
ok(sp.simplify(sp.exp(2 * L(3))) == 9 and sp.simplify(L(sp.exp(7) / sp.exp(2))) == 5 and sp.simplify(L(E * sp.sqrt(E))) == sp.Rational(3, 2),
   "Ex1 Q2 : D = 9, E = 5, F = 3/2")
ok(sp.solveset(L(2 * x - 1), x, sp.Interval.open(sp.Rational(1, 2), sp.oo)) == sp.FiniteSet(1), "Ex1 Q3 : x = 1")
ok(sp.solveset(L(x + 3) - 2, x, sp.S.Reals) == sp.FiniteSet(E ** 2 - 3), "Ex1 Q3 : x = e² − 3")
ok(sp.solveset(sp.exp(n) - 5, n, sp.S.Reals) == sp.FiniteSet(L(5)), "Ex1 Q4 : x = ln 5")
sol4 = list(sp.solveset(3 * sp.exp(2 * n) - 1 - 11, n, sp.S.Reals))
ok(len(sol4) == 1 and sp.simplify(sp.expand_log(sol4[0], force=True) - L(2)) == 0, "Ex1 Q4 : x = ln 2")
ecrit("la première équation a pour solution $x = 1$, la seconde $x = \\mathrm{e}^{2} - 3 \\approx 4{,}39$".replace("la première", "La première"), "Ex1 Q3 : résultat")
ecrit("La première équation a pour solution $x = \\ln 5$, la seconde $x = \\ln 2$.", "Ex1 Q4 : résultat")
ecrit("$A = 3\\ln 2 + 2\\ln 3$, $B = 2\\ln 3 - 4\\ln 2$ et $C = \\ln 3 - \\ln 2$.", "Ex1 Q1 : résultat")
ecrit("$D = 9$, $E = 5$ et $F = \\dfrac{3}{2}$.", "Ex1 Q2 : résultat")

# Exercice 2
ok(sp.solveset(L(x) + L(x - 3) - L(4), x, sp.Interval.open(3, sp.oo)) == sp.FiniteSet(4), "Ex2 Q1 : S = {4}")
u = sp.Symbol("u", real=True)
ok(set(sp.solve(u ** 2 - 3 * u - 4, u)) == {-1, 4} and sp.discriminant(u ** 2 - 3 * u - 4, u) == 25, "Ex2 Q1 : −1 et 4, Δ = 25")
ok(sp.solve_univariate_inequality(sp.log(2 * u + 1) <= sp.log(u + 4), u, relational=False, domain=sp.Interval.open(-sp.Rational(1, 2), sp.oo))
   == sp.Interval.Lopen(-sp.Rational(1, 2), 3), "Ex2 Q2 : ]−1/2 ; 3]")
ok(set(sp.solve(X ** 2 - X - 2, X)) == {-1, 2} and sp.discriminant(X ** 2 - X - 2, X) == 9, "Ex2 Q3 : X = −1 ou 2, Δ = 9")
ok(sp.solveset(L(x) ** 2 - L(x) - 2, x, sp.Interval.open(0, sp.oo)) == sp.FiniteSet(sp.exp(-1), sp.exp(2)), "Ex2 Q3 : S = {1/e ; e²}")
ok(sp.solveset(sp.exp(u) + 1, u, sp.S.Reals) == sp.EmptySet, "Ex2 Q3 erreur : eˣ = −1 impossible")
seuil = math.log(0.01) / math.log(0.8)
plus_petit = next(m for m in range(1, 200) if 0.8 ** m <= 0.01)
ok(plus_petit == 21 == math.ceil(seuil) and 0.8 ** 20 > 0.01 and math.log(0.8) < 0, f"Ex2 Q4 : n = {plus_petit}")
ecrit("Il faut empiler au moins $21$ plaques.", "Ex2 Q4 : résultat")
ecrit("« au plus $20$ plaques »", "Ex2 Q4 : erreur (sens non changé)")
ok(math.floor(seuil) == 20, "Ex2 Q4 erreur : au plus 20")
ecrit("$S = \\{4\\}$", "Ex2 Q1")
ecrit("$S = \\left]-\\dfrac{1}{2}\\,;3\\right]$", "Ex2 Q2")
ecrit("$S = \\left\\{\\dfrac{1}{\\mathrm{e}}\\,;\\mathrm{e}^{2}\\right\\}$, soit environ $0{,}37$ et $7{,}39$", "Ex2 Q3")
ok(fr(float(1 / E), 2) == "0{,}37" and fr(float(E ** 2), 2) == "7{,}39", "Ex2 Q3 : arrondis 0,37 et 7,39")

# Exercice 3
ok(sp.limit(f3, x, 0, "+") == 0 and sp.limit(f3, x, sp.oo) == sp.oo, "Ex3 Q1 : limites 0 et +∞")
f3p = sp.diff(f3, x)
ok(sp.simplify(f3p - (L(x) + 1)) == 0, "Ex3 Q2 : f′(x) = ln x + 1")
ok(sp.solve(f3p, x) == [sp.exp(-1)] and sp.simplify(f3.subs(x, sp.exp(-1)) + sp.exp(-1)) == 0, "Ex3 Q2 : minimum −1/e en 1/e")
ok(f3p.subs(x, sp.Rational(1, 10)) < 0 < f3p.subs(x, 1), "Ex3 Q2 : signe de f′")
ecrit("f(x) : D+/0, -/-\\frac{1}{\\mathrm{e}}, +/+\\infty", "Ex3 : tableau (limite 0 en 0, minimum −1/e)")
ecrit("f'(x) : d, -, z, +,", "Ex3 : signe de f′")
tang = sp.expand(f3p.subs(x, E) * (x - E) + f3.subs(x, E))
ok(sp.simplify(tang - (2 * x - E)) == 0 and f3.subs(x, E) == E and f3p.subs(x, E) == 2, "Ex3 Q3 : T : y = 2x − e")
ecrit("$T : y = 2x - \\mathrm{e}$.", "Ex3 Q3 : résultat")
ok(1.76 < ALPHA < 1.77 and float(f3.subs(x, 1.76)) < 1 < float(f3.subs(x, 1.77)), f"Ex3 Q4 : α = {ALPHA}")
for v, txt in ((1.76, "0{,}995"), (1.77, "1{,}011")):
    ok(fr(v * math.log(v), 3) == txt, f"Ex3 Q4 : f({v}) ≈ {v * math.log(v):.4f}")
    ecrit(f"f({fr(v, 2)}) \\approx {txt}", f"Ex3 Q4 : f({v})")
ok(all(float(f3.subs(x, z / 100)) <= 0 for z in range(1, 101)), "Ex3 Q4 : f ⩽ 0 sur ]0 ; 1]")
ok(len(racines(f3 - 1, x, 1e-9, 60)) == 1, "Ex3 Q4 : une seule solution")
ecrit("$1{,}76 < \\alpha < 1{,}77$", "Ex3 Q4 : encadrement")

# Exercice 4
ok(sp.limit(g4, x, 0, "+") == -sp.oo and sp.limit(g4, x, sp.oo) == sp.oo, "Ex4 Q1 : limites de g")
ok(sp.simplify(sp.diff(g4, x) - (2 * x + 1 / x)) == 0 and g4.subs(x, 1) == 0, "Ex4 Q1 : g′ et g(1) = 0")
ok(all(float(g4.subs(x, z / 10)) < 0 for z in range(1, 10)) and all(float(g4.subs(x, z / 10)) > 0 for z in range(11, 80)), "Ex4 Q1 : signe de g")
ecrit("g(x) : D-/-\\infty, =/0, +/+\\infty", "Ex4 : tableau de g (valeur 0 en 1)")
ecrit("g'(x) : d, +, t, +,", "Ex4 : signe de g′")
ok(sp.limit(f4, x, 0, "+") == sp.oo and sp.limit(f4, x, sp.oo) == sp.oo, "Ex4 Q2 : limites de f")
ok(sp.limit(L(x) / x, x, 0, "+") == -sp.oo and sp.limit(L(x) / x, x, sp.oo) == 0, "Ex4 Q2 : ln x / x")
ok(sp.simplify(sp.diff(L(x) / x, x) - (1 - L(x)) / x ** 2) == 0, "Ex4 Q3 : dérivée de ln x / x")
ok(sp.simplify(sp.diff(f4, x) - g4 / x ** 2) == 0 and f4.subs(x, 1) == 0, "Ex4 Q3 : f′ = g / x², f(1) = 0")
ecrit("f(x) : D+/+\\infty, -/0, +/+\\infty", "Ex4 : tableau de f")
ok(sp.simplify(f4 - (x - 1) + L(x) / x) == 0 and sp.limit(f4 - (x - 1), x, sp.oo) == 0, "Ex4 Q4 : f(x) − (x − 1) = −ln x / x → 0")
ok(all(float((f4 - (x - 1)).subs(x, z / 10)) > 0 for z in range(1, 10)) and all(float((f4 - (x - 1)).subs(x, z / 10)) < 0 for z in range(11, 90)),
   "Ex4 Q4 : position relative")
ok(all(float(f4.subs(x, z / 20)) >= 0 for z in range(1, 200)), "Ex4 Q3 : f ⩾ 0")
# conclusions écrites en toutes lettres (sens de variation, signe, position)
for phrase, quoi in (
        ("$f$ est décroissante sur $\\left]0\\,;\\dfrac{1}{\\mathrm{e}}\\right]$ et croissante sur $\\left[\\dfrac{1}{\\mathrm{e}}\\,;+\\infty\\right[$", "Ex3 Q2 : variations"),
        ("Son minimum vaut $-\\dfrac{1}{\\mathrm{e}} \\approx -0{,}37$, atteint en $x = \\dfrac{1}{\\mathrm{e}}$.", "Ex3 Q2 : minimum"),
        ("$g(x) < 0$ sur $]0\\,;1[$, $g(1) = 0$ et $g(x) > 0$ sur $]1\\,;+\\infty[$.", "Ex4 Q1 : signe de g"),
        ("$g$ est strictement croissante sur $]0\\,;+\\infty[$", "Ex4 Q1 : variations de g"),
        ("$f$ est décroissante sur $]0\\,;1]$ et croissante sur $[1\\,;+\\infty[$. Son minimum est $f(1) = 0$, donc $f(x) \\geqslant 0$", "Ex4 Q3"),
        ("$\\mathcal{C}_f$ est au-dessus de $D$ sur $]0\\,;1[$ et au-dessous sur $]1\\,;+\\infty[$ ; elles se coupent au point $(1\\,;0)$.", "Ex4 Q4"),
        ("positif sur $]0\\,;1[$, nul en $1$, négatif sur $]1\\,;+\\infty[$", "Ex4 Q4 : signe de −ln x"),
        ("La droite d’équation $x = 0$, l’axe des ordonnées, est asymptote verticale", "Ex4 Q2 : asymptote"),
        ("La droite $D$ est asymptote à $\\mathcal{C}_f$ en $+\\infty$.", "Ex4 Q4 : asymptote"),
        ("$-1$ n’est pas dans $]3\\,;+\\infty[$ : on l’élimine. $4$ convient", "Ex2 Q1 : tri"),
        ("On garde les $x$ tels que $x > -\\dfrac{1}{2}$ et $x \\leqslant 3$.", "Ex2 Q2"),
        ("il faut $n \\geqslant 21$", "Ex2 Q4"),
        ("Domaine : $2x - 1 > 0$, soit $x > \\dfrac{1}{2}$.", "Ex1 Q3 : domaine 1"),
        ("Domaine : $x + 3 > 0$, soit $x > -3$.", "Ex1 Q3 : domaine 2"),
        ("Il faut $x > 0$ et $x - 3 > 0$, soit $x > 3$.", "Ex2 Q1 : domaine"),
        ("soit $x > -\\dfrac{1}{2}$ et $x > -4$ : il faut donc $x > -\\dfrac{1}{2}$", "Ex2 Q2 : domaine"),
        ("l’équation $f(x) = 1$ a une unique solution $\\alpha$ dans $]1\\,;+\\infty[$", "Ex3 Q4 : TVI"),
        ("L’équation $f(x) = 1$ a une unique solution $\\alpha$ sur $]0\\,;+\\infty[$, et $1{,}76 < \\alpha < 1{,}77$.", "Ex3 Q4 : résultat")):
    ecrit(phrase, quoi)
ok(TEXTE.count("1{,}76 < \\alpha < 1{,}77") == 2, "Ex3 Q4 : encadrement écrit deux fois (étape et résultat)")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

for nom_, fn, expr in (("f1", FIG.f1, L(x)), ("f_xlnx", FIG.f_xlnx, f3), ("g4", FIG.g4, g4), ("f4", FIG.f4, f4)):
    ok(all(abs(fn(z) - float(expr.subs(x, z))) < 1e-12 for z in (0.13, 0.7, 1.9, 3.3, 5.6)), f"figure : {nom_} n’est pas la fonction de la page")
ok(abs(FIG.ALPHA - ALPHA) < 1e-9 and FIG.SEUIL_N == plus_petit, "figure : α et seuil n = 21")
ok(FIG.EX1_A == (72, 3, 2) and FIG.EX2_SOMME == (3, 4) and FIG.EX2_QUAD == (1, -1, -2) and FIG.EX3_ENC == (sp.Rational(176, 100), sp.Rational(177, 100)),
   "figure : données reprises de la page")
ok(float(FIG.EX2_PUIS[0]) == 0.8 and float(FIG.EX2_PUIS[1]) == 0.01, "figure : 0,8 et 0,01")
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for frag, quoi in (("courbe(f_xlnx", "courbe de x ln x"), ("courbe(g4", "courbe de g"), ("courbe(f4", "courbe de f (Ex4)"),
                   ("droite(2, -E,", "tangente y = 2x − e"), ("droite(1, -1,", "droite D : y = x − 1"),
                   ("courbe(lambda x: log(x) + log(x - a)", "ln x + ln(x − 3)"), ("courbe(lambda x: log(x * (x - a))", "ln(x² − 3x)"),
                   ("horiz(EX3_K", "droite y = 1"), ("2 * log(EX1_D)", "point (2 ln 3 ; 9)")):
    ok(frag in src, f"figures.py : {quoi} ({frag})")
alts = " ".join(f["alt"] for f in INFO["figures"])
for nombre in ("4,28", "−0,58", "0,41", "4,39", "1,61", "−1/2", "7,39", "0,37", "1,76", "1,77", "0,995", "1,011",
               "y = 2x − e", "y = x − 1", "−1/e ≈ −0,37", "(1 ; 0)", "e² − 3", "(3 ; ln 7)", "0,0115", "0,0092"):
    ok(nombre in alts, f"textes des images : {nombre} absent")
ok(fr(0.8 ** 20, 4) == "0{,}0115" and fr(0.8 ** 21, 4) == "0{,}0092", "figure : 0,8²⁰ et 0,8²¹")
ok(fr(float(L(7)), 2) == "1{,}95" and 2 * 3 + 1 == 3 + 4, "figure : point (3 ; ln 7)")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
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
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for q in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in q, f"Ex{k} « {q.splitlines()[0]} » : il manque {boite}")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("formulaires/exponentielle-logarithme", "formulaires/limites", "formulaires/primitive-de-ln", "exercices-corriges/exponentielle-terminale"):
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/logarithme-terminale" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/logarithme-terminale/" in
   (FRONT / "contenu" / "exercices-corriges" / "exponentielle-terminale" / "formulaire.md").read_text(encoding="utf-8"),
   "lien dans le texte de la page exponentielle")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok((FRONT / "dist" / "ressources-gratuites" / "maths" / "terminale" / INFO["chapitresLies"][0].split("/")[1]).exists()
   or not (FRONT / "dist").exists(), "chapitre lié inconnu")
sans_code = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", CORPS, flags=re.S))
sans_code = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", sans_code, flags=re.S))
sans_code = re.sub(r"::: tableau\n.*?\n:::", "", sans_code, flags=re.S)
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » au lycée")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
# exemples de la FAQ : différents de ceux des exercices, et justes
faq = " ".join(r for _, r in INFO["faq"])
ok(sp.solveset(3 * u - 2 - (u + 4), u) == sp.FiniteSet(3) and 3 > sp.Rational(2, 3), "FAQ : ln(3x − 2) = ln(x + 4) → 3")
ok(set(sp.solve(u ** 2 + u - 6, u)) == {2, -3}, "FAQ : x² + x − 6 = 0")
ok(sp.simplify(sp.expand_log(L(50), force=True) - (L(2) + 2 * L(5))) == 0, "FAQ : ln 50 = ln 2 + 2 ln 5")
ok(f"{math.log(0.5) / math.log(0.9):.2f}" == "6.58" and 0.9 ** 7 < 0.5 < 0.9 ** 6, "FAQ : 0,9ⁿ < 0,5 → n ⩾ 7")
ok(sp.simplify(sp.diff(L(x ** 2 + 1), x) - 2 * x / (x ** 2 + 1)) == 0, "FAQ : dérivée de ln(x² + 1)")
ok(sp.limit(x - L(x), x, sp.oo) == sp.oo, "FAQ : x − ln x → +∞")
for ex_faq in ("6,58", "x = 3", "x = 2", "ln 50 = ln 2 + 2 ln 5", "2x/(x² + 1)"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
corps_sans_faq = CORPS
for deja in ("3x - 2", "x + 1) = \\ln 6", "\\ln 50", "0{,}9^n"):
    ok(deja not in corps_sans_faq, f"exemple de la FAQ repris dans les exercices : {deja}")

print(f"{controles} contrôles ({nb_egalites} égalités, {nb_comparaisons} comparaisons, {nb_approx} arrondis, "
      f"{nb_chaines} chaînes d’équivalences, {len(EQUATIONS)} équations résolues), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
