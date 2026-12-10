# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les fonctions : seconde ».

    python -X utf8 contenu/exercices-corriges/fonctions-seconde/verifier.py

1. Chaque relation écrite dans la page (calculs en bloc et formules en ligne) est
   recalculée avec sympy. Les noms f, k, A, P et ℓ prennent leur sens dans
   l'exercice (ou la question) où ils sont écrits ; chaque relation en x est
   résolue sur le domaine de l'exercice (ℝ, [0 ; 4] ou [0 ; 20]) :
   - vraie pour tout x du domaine : c'est une identité, acceptée ;
   - sinon, c'est une équation ou une inéquation : elle doit figurer dans
     EQUATIONS avec son ensemble de solutions exact, ou dans FAUSSES (erreur
     fréquente volontaire, qui doit être réellement fausse) ;
   - les chaînes « ⟺ » sont contrôlées maillon par maillon (même ensemble de
     solutions), « ou » et « x ∈ intervalle » compris ;
   - une relation entre nombres doit être vraie, un « ≈ » doit être l'arrondi exact.
2. Chaque résultat est recalculé indépendamment (images, antécédents,
   résolutions, tableaux de signes et de variations refaits, extremums,
   nombre de solutions, aire maximale, inéquation finale).
3. Les figures sont tracées avec les fonctions et les données de la page ; leurs
   légendes sont contrôlées comme la page ; les schémas des énoncés ne donnent
   pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026).
"""
import json
import re
import sys
import warnings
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


x = sp.symbols("x", real=True)
R = sp.Reals

# ---------------------------------------------------------------- Fonctions et domaines de chaque exercice
f1 = (x - 2) ** 2 - 9
k3 = x ** 3 - 6 * x ** 2 + 9 * x + 1
A4 = x * (40 - 2 * x)
P2 = (x + 1) * (x - 2)
DOMAINES = {0: R, 1: R, 2: R, 3: sp.Interval(0, 4), 4: sp.Interval(0, 20)}
NOMMES = {1: {"f": sp.Lambda(x, f1)}, 3: {"k": sp.Lambda(x, k3)}, 4: {"A": sp.Lambda(x, A4)}}
NOMMES_Q = {(2, 4): {"P": sp.Lambda(x, P2)}, (4, 2): {"ell": 40 - 2 * x}}

# Équations et inéquations écrites : leur ensemble de solutions (sur le domaine de l'exercice)
EQUATIONS = {
    (1, "(x - 2)^2 = 9"): sp.FiniteSet(-1, 5),
    (1, "x - 2 = 3"): sp.FiniteSet(5),
    (1, "f(x) = -12"): sp.S.EmptySet,
    (1, "(x - 2)^2 = -3"): sp.S.EmptySet,
    (2, "x^2 = 4"): sp.FiniteSet(-2, 2),
    (2, "x^2 = -1"): sp.S.EmptySet,
    (2, "x^2 < 4"): sp.Interval.open(-2, 2),
    (2, "x^2 \\geqslant 1"): sp.Union(sp.Interval(-sp.oo, -1), sp.Interval(1, sp.oo)),
    (2, "x^2 \\leqslant x + 2"): sp.Interval(-1, 2),
    (2, "x^2 = x + 2"): sp.FiniteSet(-1, 2),
    (3, "k(x) = 3"): sp.FiniteSet(2 - sp.sqrt(3), 2, 2 + sp.sqrt(3)),
    (3, "k(x) = 5"): sp.FiniteSet(1, 4),
    (3, "k(x) = 6"): sp.S.EmptySet,
    (4, "A(x) \\geqslant 150"): sp.Interval(5, 15),
    (4, "(x - 10)^2 \\geqslant 25"): sp.Union(sp.Interval(0, 5), sp.Interval(15, 20)),
}
# Affirmations fausses des encadrés « Erreur fréquente » : chacune doit être réellement fausse
FAUSSES = {
    (1, "f(-2) = -16 - 9 = -25"),
    (1, "(x - 2)^2 = x^2 + 4"),
    (3, "k(1{,}5) < k(2{,}5)"),
}
# Chaînes « ⟺ » : ensemble de solutions du dernier maillon
CHAINES = {
    (1, "(x - 2)^2 - 9 = 0"): sp.FiniteSet(-1, 5),
    (1, "(x - 2)^2 - 9 = -9"): sp.FiniteSet(2),
    (2, "x^2 = 4"): sp.FiniteSet(-2, 2),
    (2, "x^2 = x + 2"): sp.FiniteSet(-1, 2),
    (2, "x^2 < 4"): sp.Interval.open(-2, 2),
    (2, "x^2 \\geqslant 1"): sp.Union(sp.Interval(-sp.oo, -1), sp.Interval(1, sp.oo)),
    (2, "x^2 \\leqslant x + 2"): sp.Interval(-1, 2),
    (4, "A(x) = 200"): sp.FiniteSet(10),
    (4, "200 - 2(x - 10)^2 \\geqslant 150"): sp.Interval(5, 15),
    (4, "(x - 10)^2 \\leqslant 25"): sp.Interval(5, 15),
    (4, "A(x) \\geqslant 150"): sp.Interval(5, 15),
}


# ---------------------------------------------------------------- Lecture des formules
def accolade(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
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
            fin = accolade(s, j)
            args.append(s[j + 1:fin])
            j = fin + 1
        s = s[:i] + fabrique(*args) + s[j:]
    return s


TRANSFO = standard_transformations + (implicit_multiplication_application,)


def vers_sympy(s, ctx):
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\!", "").replace("\\,", " ").replace("\\ ", " ")
    s = s.replace("\\ell", " ell ").replace("{,}", ".").replace("\\times", "*").replace("−", "-").replace("{}", " ")
    for nom, nb, fab in (("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\sqrt", 1, lambda a: f" sqrt({a}) ")):
        s = macro(s, nom, nb, fab) if s is not None else None
    if s is None or not s.strip() or any(c in s for c in "\\'_:;[]"):
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+", s))
    locaux = {**ctx, "x": x, "sqrt": sp.sqrt}
    if not noms <= set(locaux):
        return None
    try:
        v = parse_expr(s, local_dict=locaux, transformations=TRANSFO, evaluate=True)
    except Exception:
        return None
    if not isinstance(v, sp.Expr):
        return None
    return sp.nsimplify(v, rational=True)


OPS = r"(=|<|>|\\leqslant|\\geqslant|\\neq)"
SP_OP = {"=": sp.Eq, "<": sp.Lt, ">": sp.Gt, "\\leqslant": sp.Le, "\\geqslant": sp.Ge, "\\neq": sp.Ne}
NOMBRE = r"-?\d+(?:\{,\}\d+)?"
PASSER = {"x", "y"}


def intervalle(txt):
    """« \\left]-2\\,;2\\right[ », « [-1\\,;2] », réunions avec « \\cup »."""
    total = sp.S.EmptySet
    for morceau in txt.split("\\cup"):
        m = re.fullmatch(r"\s*(?:\\left)?([\[\]])(.+?)\\,;(.+?)(?:\\right)?([\[\]])\s*", morceau)
        if not m:
            return None
        bornes = []
        for b in (m.group(2), m.group(3)):
            b = b.strip()
            bornes.append(-sp.oo if b == "-\\infty" else sp.oo if b == "+\\infty" else vers_sympy(b, {}))
        if None in bornes:
            return None
        total = sp.Union(total, sp.Interval(bornes[0], bornes[1], left_open=m.group(1) == "]", right_open=m.group(4) == "["))
    return total


def ensemble(cond, k, ctx):
    """Ensemble des x du domaine qui vérifient la condition écrite (None si illisible)."""
    dom = DOMAINES[k]
    cond = cond.strip().removesuffix(",").strip()
    if "\\text{ou}" in cond:
        res = sp.S.EmptySet
        for p in re.split(r"\\ \\text\{ou\}\\ |\\text\{ou\}", cond):
            e = ensemble(p, k, ctx)
            if e is None:
                return None
            res = sp.Union(res, e)
        return res
    if "\\in" in cond:
        g, d = cond.split("\\in", 1)
        if g.strip() != "x":
            return None
        e = intervalle(d)
        return None if e is None else sp.Intersection(e, dom)
    morceaux = re.split(OPS, cond)
    membres, ops = morceaux[0::2], morceaux[1::2]
    if not ops:
        return None
    vals = [vers_sympy(m, ctx) for m in membres]
    if None in vals:
        return None
    res = dom
    for i, op in enumerate(ops):
        res = sp.Intersection(res, sp.solveset(SP_OP[op](vals[i], vals[i + 1]), x, dom))
    return sp.simplify(res) if not isinstance(res, sp.Intersection) else res


def meme_ensemble(a, b):
    try:
        return sp.Complement(a, b) == sp.S.EmptySet and sp.Complement(b, a) == sp.S.EmptySet
    except Exception:
        return a == b


def compare(a, op, b):
    va, vb = sp.nsimplify(a), sp.nsimplify(b)
    return bool({"=": sp.simplify(va - vb) == 0, "<": va < vb, ">": va > vb, "\\leqslant": va <= vb,
                 "\\geqslant": va >= vb, "\\neq": sp.simplify(va - vb) != 0}[op])


def enonces(txt):
    """Formules d'un texte : chaque bloc $$…$$ découpé en énoncés (une ligne qui commence par « & »
    ou par « \\iff » continue la précédente), puis les formules en ligne."""
    res = []
    for bloc in re.findall(r"\$\$(.+?)\$\$", txt, re.S):
        bloc = re.sub(r"\\(begin|end)\{aligned\}", " ", bloc)
        courant = None
        for ligne in bloc.split("\\\\"):
            ligne = " ".join(ligne.split())
            if not ligne:
                continue
            suite = ligne.startswith("&") or ligne.startswith("\\iff")
            ligne = ligne.replace("&", " ")
            if suite and courant is not None:
                courant += " " + ligne
            else:
                if courant is not None:
                    res.append(" ".join(courant.split()))
                courant = ligne
        if courant is not None:
            res.append(" ".join(courant.split()))
    res += [" ".join(s.split()) for s in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    return res


stats = {"pour_x": 0, "egalites": 0, "identites": 0, "equations": 0, "comparaisons": 0, "arrondis": 0, "maillons": 0, "chaines": 0}
vues_eq, vues_faux, vues_ch = set(), set(), set()


def relations(brut, k, q, ctx, ou, attention=False):
    """Contrôle d'un énoncé mathématique écrit dans la page (ou dans une figure) ; une affirmation fausse
    déclarée (FAUSSES) n'est admise que dans un encadré « Erreur fréquente » (attention=True)."""
    if "\\iff" in brut:
        parts = [p.strip() for p in brut.replace("\\iff {}", "\\iff").split("\\iff")]
        ens = [ensemble(p, k, ctx) for p in parts]
        ok(None not in ens, f"{ou} : chaîne illisible « {brut} »")
        if None in ens:
            return
        stats["chaines"] += 1
        for i in range(len(parts) - 1):
            stats["maillons"] += 1
            ok(meme_ensemble(ens[i], ens[i + 1]), f"{ou} : « {parts[i]} » n’équivaut pas à « {parts[i + 1]} » ({ens[i]} ≠ {ens[i + 1]})")
        cle = (k, parts[0])
        ok(cle in CHAINES, f"{ou} : chaîne non déclarée « {parts[0]} » ({ens[0]})")
        if cle in CHAINES:
            vues_ch.add(cle)
            ok(meme_ensemble(ens[-1], CHAINES[cle]), f"{ou} : la chaîne « {brut} » donne {ens[-1]} au lieu de {CHAINES[cle]}")
        return
    for m in re.finditer(r"([^=≈<>]+?)\\approx\s*(" + NOMBRE + ")", brut):
        gauche = vers_sympy(m.group(1).split("=")[-1], ctx)
        if gauche is None or gauche.free_symbols:
            continue
        ecrit_ = m.group(2)
        dec = len(ecrit_.split("{,}")[1]) if "{,}" in ecrit_ else 0
        stats["arrondis"] += 1
        ok(abs(float(gauche) - float(ecrit_.replace("{,}", "."))) <= 0.5 * 10 ** -dec + 1e-12, f"{ou} : arrondi faux « {brut} »")
    brut_sans = re.sub(r"\\approx\s*" + NOMBRE, "", brut)
    if not re.search(OPS, brut_sans):
        return
    morceaux = re.split(OPS, brut_sans)
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [vers_sympy(m, ctx) for m in membres]
    cle = (k, brut)
    if cle in FAUSSES:
        ok(attention, f"{ou} : affirmation fausse « {brut} » hors de l’encadré « Erreur fréquente »")
        vues_faux.add(cle)
        a, b = vals[0], vals[1]
        ok(a is not None and b is not None, f"{ou} : erreur fréquente illisible « {brut} »")
        if a is not None and b is not None:
            if a.free_symbols or b.free_symbols:
                ok(not meme_ensemble(sp.solveset(SP_OP[ops[0]](a, b), x, DOMAINES[k]), DOMAINES[k]), f"{ou} : l’erreur fréquente « {brut} » est en fait juste")
            else:
                ok(not compare(a, ops[0], b), f"{ou} : l’erreur fréquente « {brut} » est en fait juste")
        return
    en_x = False
    sol = DOMAINES[k]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if membres[i].strip() in PASSER or membres[i + 1].strip() in PASSER or a is None or b is None:
            continue
        if a.free_symbols or b.free_symbols:
            en_x = True
            sol = sp.Intersection(sol, sp.solveset(SP_OP[op](a, b), x, DOMAINES[k]))
        elif op == "=":
            stats["egalites"] += 1
            ok(compare(a, op, b), f"{ou} : égalité fausse « {brut} » ({membres[i]} ≠ {membres[i + 1]})")
        else:
            stats["comparaisons"] += 1
            ok(compare(a, op, b), f"{ou} : comparaison fausse « {brut} »")
    if not en_x:
        return
    if meme_ensemble(sol, DOMAINES[k]):
        stats["identites"] += 1
        return
    ok(cle in EQUATIONS, f"{ou} : relation en x qui n’est pas une identité, non déclarée « {brut} » (solutions {sol})")
    if cle in EQUATIONS:
        vues_eq.add(cle)
        stats["equations"] += 1
        ok(meme_ensemble(sol, EQUATIONS[cle]), f"{ou} : « {brut} » a pour solutions {sol}, pas {EQUATIONS[cle]}")


# ---------------------------------------------------------------- 1. Chaque relation de la page
parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux_page = [(0, 0, parties[0])]
for i in range(1, len(parties), 2):
    k = int(parties[i])
    qs = re.split(r"^#### Question (\d+) :", parties[i + 1], flags=re.M)
    morceaux_page.append((k, 0, qs[0]))
    morceaux_page += [(k, int(qs[j]), qs[j + 1]) for j in range(1, len(qs), 2)]
for k, q, txt in morceaux_page:
    ctx = {**NOMMES.get(k, {}), **NOMMES_Q.get((k, q), {})}
    blocs_att = re.findall(r"::: attention Erreur fréquente\n(.*?)\n:::", txt, re.S)
    reste = re.sub(r"::: attention Erreur fréquente\n.*?\n:::", "\n", txt, flags=re.S)
    for bloc in blocs_att:
        for brut in enonces(bloc):
            relations(brut, k, q, ctx, f"Ex{k} Q{q} (erreur fréquente)", attention=True)
    for brut in enonces(reste):
        relations(brut, k, q, ctx, f"Ex{k} Q{q}")
ok(vues_faux == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_faux}")
ok(vues_eq == set(EQUATIONS), f"équations non retrouvées : {set(EQUATIONS) - vues_eq}")
ok(vues_ch == set(CHAINES), f"chaînes non retrouvées : {set(CHAINES) - vues_ch}")
ok(stats["egalites"] >= 80 and stats["identites"] >= 28 and stats["equations"] >= 24 and stats["comparaisons"] >= 9
   and stats["arrondis"] >= 1 and stats["maillons"] >= 18, f"trop peu de relations lues : {stats}")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
def S(expr, dom=R):
    return sp.solveset(expr, x, dom)


# Exercice 1
ok([f1.subs(x, v) for v in (0, -2, sp.Rational(7, 2))] == [-5, 7, sp.Rational(-27, 4)], "Ex1 Q1 : images")
ok(sp.expand(f1) == x ** 2 - 4 * x - 5, "Ex1 Q2 : forme développée")
ok(f1.subs(x, 4) == -5 and f1.subs(x, 6) == 7 and f1.subs(x, 5) == 0, "Ex1 Q3 : A sur la courbe, B non")
ok(S(sp.Eq(f1, 0)) == sp.FiniteSet(-1, 5) and S(sp.Eq(f1, -9)) == sp.FiniteSet(2) and S(sp.Eq(f1, -12)) == sp.S.EmptySet,
   "Ex1 Q4 : antécédents")
ok(sp.minimum(f1, x, R) == -9 and S(sp.Eq(f1, -9)) == sp.FiniteSet(2), "Ex1 Q4 : minimum −9 en 2")
ok(sp.expand((x - 2) ** 2) != x ** 2 + 4 and (2 ** 2 + 4 - 9) == -1 and f1.subs(x, 2) == -9, "Ex1 Q2 : erreur fréquente")
ok(-4 ** 2 - 9 == -25 and (-4) ** 2 == 16, "Ex1 Q1 : erreur fréquente")
for phrase, quoi in (("$f(0) = -5$, $f(-2) = 7$ et $f\\!\\left(\\dfrac{7}{2}\\right) = -\\dfrac{27}{4} = -6{,}75$.", "Ex1 Q1"),
                     ("Pour tout réel $x$, $f(x) = x^2 - 4x - 5$.", "Ex1 Q2"),
                     ("$A(4\\,;-5)$ appartient à $\\mathcal{C}_f$, mais $B(6\\,;5)$ n’appartient pas à $\\mathcal{C}_f$", "Ex1 Q3"),
                     ("$0$ a deux antécédents, $-1$ et $5$ ; $-9$ en a un seul, $2$ ; $-12$ n’en a aucun.", "Ex1 Q4")):
    ecrit(phrase, quoi)

# Exercice 2
ok(S(sp.Eq(x ** 2, 4)) == sp.FiniteSet(-2, 2) and S(sp.Eq(x ** 2, -1)) == sp.S.EmptySet, "Ex2 Q1")
ok(S(x ** 2 < 4) == sp.Interval.open(-2, 2) and meme_ensemble(S(x ** 2 >= 1), EQUATIONS[(2, "x^2 \\geqslant 1")]), "Ex2 Q2")
ok(S(sp.Eq(x ** 2, x + 2)) == sp.FiniteSet(-1, 2) and sp.expand(P2) == x ** 2 - x - 2, "Ex2 Q3 : abscisses et factorisation")
ok([v ** 2 for v in (-1, 2)] == [1, 4] and [v + 2 for v in (-1, 2)] == [1, 4], "Ex2 Q3 : ordonnées")
ok(S(x ** 2 <= x + 2) == sp.Interval(-1, 2) and 0 in S(x ** 2 <= x + 2), "Ex2 Q4")
ok(2.02 ** 2 != 2.02 + 2 and abs(2.02 ** 2 - 4.0804) < 1e-12, "Ex2 Q3 : erreur fréquente 2,02")
for phrase, quoi in (("L’équation $x^2 = 4$ a deux solutions : $S = \\{-2\\,;2\\}$. L’équation $x^2 = -1$ n’a pas de solution : $S = \\varnothing$.", "Ex2 Q1"),
                     ("$\\mathcal{P}$ et $d$ se coupent en deux points : $(-1\\,;1)$ et $(2\\,;4)$.", "Ex2 Q3"),
                     ("il est négatif ou nul pour $-1 \\leqslant x \\leqslant 2$", "Ex2 Q4")):
    ecrit(phrase, quoi)


def tableaux():
    """Les blocs « ::: tableau » de la page, avec l'exercice et la question où ils sont."""
    res = []
    for k, q, txt in morceaux_page:
        for bloc in re.findall(r"::: tableau\n(.*?)\n:::", txt, re.S):
            lignes = [l.split(" : ", 1) for l in bloc.splitlines()]
            res.append((k, q, [(a.strip(), [c.strip() for c in b.split(",")]) for a, b in lignes]))
    return res


def borne(v):
    return -sp.oo if v == "-\\infty" else sp.oo if v == "+\\infty" else vers_sympy(v, {})


TAB = tableaux()
ok([(k, q) for k, q, _ in TAB] == [(2, 4), (3, 1), (4, 3)], f"tableaux trouvés : {[(k, q) for k, q, _ in TAB]}")
for k, q, lignes in TAB:
    ctx = {**NOMMES.get(k, {}), **NOMMES_Q.get((k, q), {})}
    (lx, xs), reste = lignes[0], lignes[1:]
    ok(lx == "x", f"Ex{k} Q{q} : tableau sans ligne x")
    xs = [borne(v) for v in xs]
    for nom, cases in reste:
        expr = vers_sympy(nom, ctx)
        ok(expr is not None, f"Ex{k} Q{q} : ligne illisible {nom}")
        if expr is None:
            continue
        if len(cases) == 2 * len(xs) - 1:                      # ligne de signes
            for j, c in enumerate(cases):
                if j % 2:
                    a, b = xs[j // 2], xs[j // 2 + 1]
                    milieu = (a + b) / 2 if a.is_finite and b.is_finite else (b - 1 if a == -sp.oo else a + 1)
                    v = expr.subs(x, milieu)
                    ok(c == ("+" if v > 0 else "-"), f"Ex{k} Q{q} : signe de {nom} faux sur ]{a} ; {b}[")
                elif xs[j // 2].is_finite:
                    nul = expr.subs(x, xs[j // 2]) == 0
                    ok((c == "z") == nul, f"Ex{k} Q{q} : zéro de {nom} en {xs[j // 2]}")
        else:                                                    # ligne de variations
            ok(len(cases) == len(xs), f"Ex{k} Q{q} : variations de {nom}")
            for j, c in enumerate(cases):
                sens, val = c.split("/")
                ok(expr.subs(x, xs[j]) == vers_sympy(val, {}), f"Ex{k} Q{q} : {nom} en {xs[j]} ≠ {val}")
                if j:
                    a, b = xs[j - 1], xs[j]
                    d = sp.diff(expr, x)
                    croit = all(d.subs(x, a + (b - a) * (i + 0.5) / 50) > 0 for i in range(50))
                    decroit = all(d.subs(x, a + (b - a) * (i + 0.5) / 50) < 0 for i in range(50))
                    attendu = "monte" if croit else "descend" if decroit else "?"
                    lu = "monte" if (cases[j - 1].startswith("-") and sens == "+") else "descend" if (cases[j - 1].startswith("+") and sens == "-") else "?"
                    ok(attendu == lu, f"Ex{k} Q{q} : flèche de {nom} sur [{a} ; {b}] ({lu} au lieu de {attendu})")

# Exercice 3
dk = sp.diff(k3, x)
ok(sp.expand(dk - 3 * (x - 1) * (x - 3)) == 0 and S(dk > 0, I3 := sp.Interval(0, 4)) == sp.Union(sp.Interval.Ropen(0, 1), sp.Interval.Lopen(3, 4)),
   "Ex3 Q1 : sens de variation de k (contrôle par la dérivée, hors programme de seconde, non écrit dans la page)")
ok([k3.subs(x, v) for v in (0, 1, 3, 4)] == [1, 5, 1, 5], "Ex3 Q2 : k(0), k(1), k(3), k(4)")
I3 = sp.Interval(0, 4)
ok(sp.maximum(k3, x, I3) == 5 and sp.minimum(k3, x, I3) == 1, "Ex3 Q2 : extremums")
ok(S(sp.Eq(k3, 5), I3) == sp.FiniteSet(1, 4) and S(sp.Eq(k3, 1), I3) == sp.FiniteSet(0, 3), "Ex3 Q2 : où ils sont atteints")
ok(k3.subs(x, sp.Rational(3, 2)) == sp.Rational(35, 8) and k3.subs(x, sp.Rational(5, 2)) == sp.Rational(13, 8), "Ex3 Q3 : 4,375 et 1,625")
ok(k3.subs(x, sp.Rational(16, 5)) < k3.subs(x, sp.Rational(19, 5)), "Ex3 Q3 : k(3,2) < k(3,8)")
ok([len(S(sp.Eq(k3, m), I3)) for m in (3, 5, 6)] == [3, 2, 0] and k3.subs(x, 2) == 3, "Ex3 Q4 : 3, 2 et 0 solutions")
ok(sp.expand(k3 - 5 - (x - 1) ** 2 * (x - 4)) == 0, "Ex3 Q4 : k(x) − 5 = (x − 1)²(x − 4)")
for phrase, quoi in (("$k$ est croissante sur $[0\\,;1]$, décroissante sur $[1\\,;3]$ et de nouveau croissante sur $[3\\,;4]$.", "Ex3 Q1"),
                     ("le maximum de $k$ est $5$, atteint en $x = 1$ et en $x = 4$ ; le minimum est $1$, atteint en $x = 0$ et en $x = 3$.", "Ex3 Q2"),
                     ("$k(1{,}5) > k(2{,}5)$ et $k(3{,}2) < k(3{,}8)$.", "Ex3 Q3"),
                     ("l’équation $k(x) = 3$ a trois solutions, $k(x) = 5$ en a deux, $x = 1$ et $x = 4$, et $k(x) = 6$ n’en a aucune.", "Ex3 Q4")):
    ecrit(phrase, quoi)

# Exercice 4
ell = 40 - 2 * x
ok(sp.Intersection(S(x >= 0), S(ell >= 0)) == sp.Interval(0, 20), "Ex4 Q1 : x ∈ [0 ; 20]")
ok(A4.subs(x, 5) == 150 and A4.subs(x, 12) == 192 and ell.subs(x, 5) == 30 and ell.subs(x, 12) == 16, "Ex4 Q1 : 150 et 192")
ok(5 * (20 - 5) == 75, "Ex4 Q1 : erreur fréquente (périmètre) 75")
ok(sp.expand(A4 - (200 - 2 * (x - 10) ** 2)) == 0, "Ex4 Q2 : forme canonique")
ok(sp.expand(200 - 2 * x ** 2 - 20 * x + 100).subs(x, 0) == 300 and A4.subs(x, 0) == 0, "Ex4 Q2 : erreur fréquente 300")
ok(sp.maximum(A4, x, sp.Interval(0, 20)) == 200 and S(sp.Eq(A4, 200), sp.Interval(0, 20)) == sp.FiniteSet(10) and ell.subs(x, 10) == 20,
   "Ex4 Q3 : maximum 200 en 10, 10 m sur 20 m")
ok(sp.Rational(40, 3) ** 2 == sp.Rational(1600, 9) and abs(1600 / 9 - 177.8) < 0.05 and sp.Rational(1600, 9) < 200, "Ex4 Q3 : enclos carré")
ok(S(A4 >= 150, sp.Interval(0, 20)) == sp.Interval(5, 15) and A4.subs(x, 15) == 150, "Ex4 Q4 : [5 ; 15]")
for phrase, quoi in (("$x + x + \\ell = 40$, donc $\\ell = 40 - 2x$.", "Ex4 Q1 : ℓ"),
                     ("Oublier le mur et écrire $2x + 2\\ell = 40$, comme pour un périmètre : on obtiendrait $\\ell = 20 - x$", "Ex4 Q1 : erreur"),
                     ("L’aire maximale est $200$ m², obtenue pour $x = 10$ : l’enclos mesure $10$ m sur $20$ m", "Ex4 Q3"),
                     ("$A(x) \\geqslant 150 \\iff x \\in [5\\,;15]$", "Ex4 Q4")):
    ecrit(phrase, quoi)

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

for nom_, fn, expr, zs in (("f1", FIG.f1, f1, (-2.0, 0.5, 3.7, 6.1)), ("carre", FIG.carre, x ** 2, (-2.6, 0.3, 2.9)),
                           ("d2", FIG.d2, x + 2, (-3.0, 1.4)), ("k3", FIG.k3, k3, (0.0, 0.7, 2.2, 3.9)),
                           ("A4", FIG.A4, A4, (0.0, 7.5, 13.0, 20.0))):
    ok(all(abs(fn(z) - float(expr.subs(x, z))) < 1e-9 for z in zs), f"figure : {nom_} n’est pas la fonction de la page")
ok(FIG.EX1_IMAGES == (0, -2, sp.Rational(7, 2)) and FIG.EX1_POINTS == ((4, -5), (6, 5)) and FIG.EX1_NIVEAUX == (0, -9, -12),
   "figure : données de l’exercice 1")
ok(FIG.EX2_NIVEAUX == (4, -1, 1) and FIG.EX3_DOMAINE == (0, 4) and FIG.EX3_NIVEAUX == (3, 5, 6)
   and FIG.EX3_COMPARE == ((sp.Rational(3, 2), sp.Rational(5, 2)), (sp.Rational(16, 5), sp.Rational(19, 5))),
   "figure : données des exercices 2 et 3")
ok(FIG.EX4_GRILLAGE == 40 and FIG.EX4_X == (5, 12) and FIG.EX4_SEUIL == 150 and FIG.EX4_X_ENONCE not in (5, 10, 12, 15),
   "figure : données de l’exercice 4 (l’enclos de l’énoncé n’est pas une réponse)")
noms_fig = list(FIG.FIGURES)
code = {nom: FIG.FIGURES[nom] for nom in noms_fig}
# légendes et étiquettes des figures : contrôlées comme la page (exercice = rang de la figure)
nb_avant = dict(stats)
for i, nom in enumerate(noms_fig[:20]):
    k = i // 5 + 1
    q = i % 5
    ctx = {**NOMMES.get(k, {}), **NOMMES_Q.get((k, q), {})}
    for brut in re.findall(r"\$([^$]+)\$", code[nom]):
        relations(" ".join(brut.split()), k, q, ctx, f"figure {nom}")
    for rel, inter in re.findall(r"\$([^$]+)\$ pour \$x \\in ([^$]+)\$", code[nom]):
        if not re.search(OPS, rel):
            continue
        stats["pour_x"] += 1
        relations(" ".join(rf"{rel} \iff x \in {inter}".split()), k, q, ctx, f"figure {nom} (pour x ∈ …)")
ok(stats["egalites"] - nb_avant["egalites"] >= 6 and stats["equations"] - nb_avant["equations"] >= 8
   and stats["comparaisons"] - nb_avant["comparaisons"] >= 3, f"figures : trop peu de relations lues ({stats} / {nb_avant})")


ok(stats["pour_x"] >= 3, f"figures : légendes « pour x ∈ … » non lues ({stats['pour_x']})")


def textes_calcules():
    """Phrases des légendes refaites à partir des fonctions : extremums, sens de variation, nombres de solutions."""
    I3 = sp.Interval(0, 4)
    mx, mn = sp.maximum(k3, x, I3), sp.minimum(k3, x, I3)
    amx, amn = sorted(S(sp.Eq(k3, mx), I3)), sorted(S(sp.Eq(k3, mn), I3))
    d = sp.diff(k3, x)
    crois = S(d > 0, I3)
    decr = S(d < 0, I3)
    nb = {m: len(S(sp.Eq(k3, m), I3)) for m in FIG.EX3_NIVEAUX}
    mots = {0: "aucune", 2: "deux", 3: "trois"}
    att = {
        "maximum-5-et-minimum-1-de-k-sur-0-4": [rf"maximum ${mx}$, atteint en ${amx[0]}$ et en ${amx[1]}$",
                                                rf"minimum ${mn}$, atteint en ${amn[0]}$ et en ${amn[1]}$"],
        "variations-de-k-croissante-decroissante-croissante": [
            rf"croissante sur $[{crois.args[0].inf}\,;{crois.args[0].sup}]$ et sur $[{crois.args[1].inf}\,;{crois.args[1].sup}]$",
            rf"décroissante sur $[{decr.inf}\,;{decr.sup}]$"],
        "nombre-de-solutions-de-k-x-egal-3-5-et-6": [rf"$k(x) = 3$ : {mots[nb[3]]} solutions ; \ $k(x) = 5$ : {mots[nb[5]]}",
                                                    rf"$k(x) = 6$ : {mots[nb[6]]}, car $6$ dépasse le maximum ${mx}$"],
        "antecedents-de-0-de-moins-9-et-de-moins-12": [
            rf"$0$ a deux antécédents, ${min(S(sp.Eq(f1, 0)))}$ et ${max(S(sp.Eq(f1, 0)))}$ ; \ $-9$ en a un seul, ${list(S(sp.Eq(f1, -9)))[0]}$"],
        "equations-x-carre-egal-4-et-x-carre-egal-moins-1": [rf"$x^2 = 4$ : deux solutions, ${min(S(sp.Eq(x**2, 4)))}$ et ${max(S(sp.Eq(x**2, 4)))}$"],
        "parabole-sous-la-droite-pour-x-entre-moins-1-et-2": [
            rf"$\mathcal{{P}}$ est sous $d$ pour $x \in [{S(x**2 <= x + 2).inf}\,;{S(x**2 <= x + 2).sup}]$"],
    }
    for nom, phrases in att.items():
        for ph in phrases:
            ok(ph in code[nom], f"figure {nom} : légende attendue « {ph} »")


def pnt(code_, x_, y_, coul=None):
    motif = rf"\\pnt(?:v)?\[{re.escape(coul)}\]" if coul else r"\\pntv?\[[^\]]*\]"
    return re.search(motif + rf"\{{{float(x_):.4f}\}}\{{{float(y_):.4f}\}}", code_) is not None


c = code
ok(all(pnt(c["images-de-0-de-moins-2-et-de-7-demis-sur-la-parabole"], v, f1.subs(x, v), "otRed") for v in FIG.EX1_IMAGES), "figure : trois images")
ok(pnt(c["point-a-sur-la-courbe-point-b-hors-de-la-courbe"], 4, -5, "otRed") and pnt(c["point-a-sur-la-courbe-point-b-hors-de-la-courbe"], 6, 7)
   and re.search(r"\\pntv\[[^\]]*\]\{6\.0000\}\{5\.0000\}", c["point-a-sur-la-courbe-point-b-hors-de-la-courbe"]), "figure : A, B et (6 ; 7)")
fa = c["antecedents-de-0-de-moins-9-et-de-moins-12"]
ok(pnt(fa, -1, 0, "otRed") and pnt(fa, 5, 0, "otRed") and pnt(fa, 2, -9, "otGreenDark") and "-9.0000) -- (axis cs:7.4000,-9.0000)" in fa
   and "-12.0000) -- (axis cs:7.4000,-12.0000)" in fa, "figure : antécédents")
fe = c["equations-x-carre-egal-4-et-x-carre-egal-moins-1"]
ok(pnt(fe, -2, 4, "otRed") and pnt(fe, 2, 4, "otRed") and "4.0000) -- (axis cs:3.3000,4.0000)" in fe, "figure : x² = 4")
fi = c["inequations-x-carre-inferieur-a-4-et-x-carre-superieur-a-1"]
ok(r"\sol{-2.0000}{2.0000}" in fi and r"\borneO{-2.0000}" in fi and r"\borneO{2.0000}" in fi and r"\sol{1.0000}{3.3000}" in fi
   and r"\sol{-3.3000}{-1.0000}" in fi and r"\borneF{-1.0000}" in fi and r"\borneF{1.0000}" in fi, "figure : inéquations")
ok(pnt(c["intersections-de-la-parabole-et-de-la-droite-en-moins-1-et-2"], -1, 1, "otRed")
   and pnt(c["intersections-de-la-parabole-et-de-la-droite-en-moins-1-et-2"], 2, 4, "otRed"), "figure : points communs")
fs = c["parabole-sous-la-droite-pour-x-entre-moins-1-et-2"]
ok(r"\sol{-1.0000}{2.0000}" in fs and r"\borneF{-1.0000}" in fs and r"\borneF{2.0000}" in fs, "figure : P sous d")
fm = c["maximum-5-et-minimum-1-de-k-sur-0-4"]
ok(all(pnt(fm, v, 5, "otRed") for v in (1, 4)) and all(pnt(fm, v, 1, "otGreenDark") for v in (0, 3)), "figure : extremums de k")
fc = c["comparer-deux-images-avec-le-sens-de-variation"]
ok(all(pnt(fc, v, k3.subs(x, v)) for pair in FIG.EX3_COMPARE for v in pair), "figure : points comparés")
fn_ = c["nombre-de-solutions-de-k-x-egal-3-5-et-6"]
ok(all(pnt(fn_, float(v), 3, "otGreenDark") for v in (2 - sp.sqrt(3), 2, 2 + sp.sqrt(3))) and all(pnt(fn_, v, 5, "otNavy") for v in (1, 4)),
   "figure : solutions de k(x) = 3 et k(x) = 5")
ok(pnt(c["aire-maximale-200-m2-pour-x-egal-10"], 10, 200, "otRed"), "figure : sommet (10 ; 200)")
f150 = c["aire-superieure-a-150-pour-x-entre-5-et-15"]
ok(r"\sol{5.0000}{15.0000}" in f150 and all(pnt(f150, v, 150, "otRed") for v in (5, 15)), "figure : aire ⩾ 150")
textes_calcules()
fd = c["enclos-pour-x-egal-5-et-x-egal-12"]
ok("$150$ m$^2$" in fd and "$192$ m$^2$" in fd and "$x = 5$ : $5$ m sur $30$ m" in fd and "$x = 12$ : $12$ m sur $16$ m" in fd,
   "figure : deux enclos")
# les rectangles des deux enclos sont à l'échelle (0,12 cm par mètre)
rects = re.findall(r"\\fill\[otGreen!12\] \(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\);", fd)
ok([(round(float(c2) - float(a), 3), round(float(b) - float(d), 3)) for a, b, c2, d in rects] == [(3.6, 0.6), (1.92, 1.44)],
   f"figure : enclos à l’échelle {rects}")
# schémas des énoncés : ils ne donnent pas les réponses
def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m.end():fin])
    return " ".join(res)


for nom, dessins, interdits in (("programme-de-calcul-de-la-fonction-x-moins-2-au-carre-moins-9", (), ("4x", "-5", "−5", "27")),
                                ("parabole-y-egal-x-carre-et-droite-y-egal-x-plus-2", ("\\pnt", "\\sol", "\\borne"), ("(-1", "(2\\,;4)", "coupe")),
                                ("courbe-de-la-fonction-k-sur-0-4", ("{1.0000}{5.0000}", "{3.0000}{1.0000}", "dashed", "guide"),
                                 ("max", "min", "croissante", "y = ")),
                                ("enclos-rectangulaire-contre-un-mur-40-m-de-grillage", (), ("40 - 2x", "200", "150", "192", "10 m"))):
    ecrits = textes(code[nom])
    ok(len(ecrits) > 5, f"énoncé : textes de {nom} non lus")
    ok(not any(z in code[nom] for z in dessins), f"énoncé : le schéma {nom} marque une réponse")
    ok(not any(z in ecrits for z in interdits), f"énoncé : le schéma {nom} écrit une réponse ({ecrits[:80]})")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in (("programme-de-calcul-de-la-fonction-x-moins-2-au-carre-moins-9", ("4x", "−5")),
                       ("parabole-y-egal-x-carre-et-droite-y-egal-x-plus-2", ("(−1 ; 1)", "(2 ; 4)", "coupent")),
                       ("courbe-de-la-fonction-k-sur-0-4", ("maximum", "minimum", "croissante", "5")),
                       ("enclos-rectangulaire-contre-un-mur-40-m-de-grillage", ("40 − 2x", "200", "150"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse")
tous_alts = " ".join(alts.values())
for v in ("(0 ; −5)", "(−2 ; 7)", "(7/2 ; −6,75)", "x² − 4x − 5", "A(4 ; −5)", "B(6 ; 5)", "(6 ; 7)", "en −1 et 5", "y = −9 en 2",
          "aux abscisses −2 et 2", "(−1 ; 1) et (2 ; 4)", "pour x de −1 à 2", "maximum 5 atteint en 1 et en 4", "minimum 1 atteint en 0 et en 3",
          "1,5 et 2,5", "3,2 et 3,8", "trois, deux puis aucun", "150 m²", "192 m²", "(10 ; 200)", "entre 5 et 15"):
    ok(v in tous_alts, f"textes des images : « {v} » absent")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "seconde" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["seconde/notion-de-fonction", "seconde/representer-algebriquement-et-graphiquement-les-fonctions",
                             "seconde/etudier-les-variations-et-les-extremums-d-une-fonction"], "chapitres remplacés (redirection des anciennes pages)")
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
ok(noms_fig == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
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
for chemin in ("formulaires/courbes-fonctions-usuelles", "formulaires/tableaux-de-signes-et-variations",
               "formulaires/fonctions-affines-equation-de-droite", "exercices-corriges/fonctions-3e", "exercices-corriges/second-degre-premiere"):
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/fonctions-seconde" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok("/ressources-gratuites/exercices-corriges/fonctions-seconde/" in
   (FRONT / "contenu" / "exercices-corriges" / "fonctions-3e" / "formulaire.md").read_text(encoding="utf-8"), "lien dans le texte de la page de 3e")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
sans_code = re.sub(r"::: tableau\n.*?\n:::", "", sans_code, flags=re.S)
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » au lycée")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|infty|sqrt|leqslant|geqslant|mathcal|text|iff|ell|cup)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
# exemples de la FAQ : justes, et différents de ceux des exercices
g_ = 3 * x ** 2 - 1
ok(g_.subs(x, -2) == 11 and g_.subs(x, 1) == 2 and g_.subs(x, 2) == 11, "FAQ : g(x) = 3x² − 1")
ok(S(sp.Eq(2 * x + 6, 0)) == sp.FiniteSet(-3) and S(sp.Eq(x ** 2, 25)) == sp.FiniteSet(-5, 5) and S(sp.Eq(x ** 2, -25)) == sp.S.EmptySet,
   "FAQ : antécédents")
ok(S(x ** 2 < 9) == sp.Interval.open(-3, 3) and (-5) ** 2 > (-4) ** 2 == 16, "FAQ : x² < 9 et (−5)² > (−4)²")
ok(sp.maximum(7 - (x + 1) ** 2, x, R) == 7 and (7 - (x + 1) ** 2).subs(x, -1) == 7, "FAQ : maximum 7 en −1")
faq = " ".join(r_ for _, r_ in INFO["faq"])
for ex_faq in ("g(x) = 3x² − 1", "g(−2) = 3 × (−2)² − 1 = 3 × 4 − 1 = 11", "h(x) = 2x + 6", "x = −3", "−5 et 5", "M(1 ; 2)",
               "g(2) = 11", "]−3 ; 3[", "25 > 16", "g(x) = 7 − (x + 1)²", "atteint en −1"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("3x^2 - 1", "2x + 6", "x^2 < 9", "7 - (x + 1)^2", "x^2 = 25"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# exemples des exercices : pas déjà dans les pages liées (formulaires et exercices voisins)
for chemin in INFO["liees"]:
    autre = (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")
    for propre in ("(x - 2)^2 - 9", "x^2 - 4x - 5", "x^3 - 6x^2 + 9x + 1", "x(40 - 2x)", "200 - 2(x - 10)^2", "enclos", "grillage",
                   "x^2 = x + 2", "x^2 \\leqslant x + 2"):
        ok(propre not in autre, f"exemple déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités entre nombres, {stats['identites']} identités en x, "
      f"{stats['equations']} équations ou inéquations résolues, {stats['chaines']} chaînes ⟺ ({stats['maillons']} maillons), "
      f"{stats['comparaisons']} comparaisons, {stats['arrondis']} arrondis), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
