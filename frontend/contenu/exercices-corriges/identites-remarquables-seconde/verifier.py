# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les identités remarquables : Seconde ».

    python -X utf8 contenu/exercices-corriges/identites-remarquables-seconde/verifier.py

1. Chaque relation écrite dans la page ou sur un schéma est relue avec sympy,
   membre à membre :
   - une égalité doit être une identité (vraie pour tout x, ou entre nombres),
     ou bien être vraie pour la valeur de x annoncée juste avant dans le même
     paragraphe (« Pour x = 1 : … ») ;
   - sinon, c'est une équation : ses solutions doivent être des solutions de
     la question (ensembles recalculés à partir des données des énoncés) ;
     les équivalences « ⟺ » doivent relier des équations de mêmes solutions ;
   - « ≠ » doit être vrai, une inégalité en x doit être vraie pour tout x ;
   - A, B, C… et S(x) sont remplacés par leur définition dans l'exercice.
   Les calculs écrits en texte (FAQ, textes des images) sont recalculés aussi.
2. Chaque réponse est recalculée à partir des données, puis cherchée dans la
   phrase de résultat de sa question.
3. Les schémas : chaque aire notée est celle du morceau dessiné, chaque cote
   mesure sa valeur à l'échelle pour le x du dessin, chaque case d'un tableau
   est le produit de ses en-têtes, les 16 pièces pavent exactement le carré,
   chaque courbe passe par les points calculés ; les schémas des énoncés ne
   donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   au lycée, le dernier exercice est « Type bac »).
"""
import json
import os
import re
import sys
import warnings
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr,
                                        standard_transformations)

warnings.filterwarnings("ignore", category=SyntaxWarning)
ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
# IR_TEXTE / IR_FIGURES : autre texte ou autres figures à contrôler (tests de mutation)
TEXTE = Path(os.environ.get("IR_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].lstrip("-\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = INFO["slug"]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi, ou=None):
    ok(fragment in (CORPS if ou is None else ou), f"absent de la page : {quoi} ({fragment})")


sys.path.insert(0, str(Path(os.environ.get("IR_FIGURES", ICI / "figures"))))
import figures as FIG  # noqa: E402

x = sp.Symbol("x", real=True)
a_, b_, k_ = sp.symbols("a b k", real=True)
PARAM = {"a": a_, "b": b_, "k": k_}
R = sp.Rational


def lin(f):
    return f[0] * x + f[1]


# ---------------------------------------------------------------- Données refaites à partir des énoncés
A_ = lin(FIG.EX1_A) ** 2
B_ = lin(FIG.EX1_B) ** 2
C_ = lin(FIG.EX1_C[0]) * lin(FIG.EX1_C[1])
k2, f2a, f2b = FIG.EX2_D
D_ = lin(k2) * lin(f2a) - lin(k2) * lin(f2b)
E_ = FIG.EX2_E[0] * x ** 2 + FIG.EX2_E[1] * x + FIG.EX2_E[2]
F_ = lin(FIG.EX2_F[0]) ** 2 - lin(FIG.EX2_F[1]) ** 2
G_ = (lin(FIG.EX2_G[0]) * (FIG.EX2_G[0][0] * x - FIG.EX2_G[0][1])) + lin(FIG.EX2_G[0]) * lin(FIG.EX2_G[1])
S_ = x ** 2 + (FIG.EX4_AB - x) ** 2
NOMS = {1: {"A": A_, "B": B_, "C": C_}, 2: {"D": D_, "E": E_, "F": F_, "G": G_}, 3: {}, 4: {}}


def reels(eq):
    s_ = sp.solveset(eq, x, sp.S.Reals)
    assert isinstance(s_, sp.FiniteSet) or s_ == sp.S.EmptySet, eq
    return set(s_)


q1, q2, q3, q4 = FIG.EX3_Q1, FIG.EX3_Q2, FIG.EX3_Q3, FIG.EX3_Q4
SOL = {
    (3, 1): reels(sp.Eq(lin(q1[0]) * lin(q1[1]), 0)),
    (3, 2): reels(sp.Eq(x ** 2, q2[0])) | reels(sp.Eq(x ** 2, q2[1])),
    (3, 3): reels(sp.Eq(lin(q3[0]) * lin(q3[1]), lin(q3[0]) * lin(q3[2]))),
    (3, 4): reels(sp.Eq(lin(q4[0]) ** 2, lin(q4[1]) ** 2)),
    (4, 3): {sp.Integer(5)},
    (4, 4): reels(sp.Eq(S_, FIG.EX4_AIRE)),
}
ok(SOL[(3, 1)] == {R(-7, 4), 3} and SOL[(3, 2)] == {-2 * sp.sqrt(3), 2 * sp.sqrt(3)} and reels(sp.Eq(x ** 2, q2[1])) == set(),
   "ex3 : solutions des questions 1 et 2")
ok(SOL[(3, 3)] == {-1, 3} and SOL[(3, 4)] == {R(-2, 3), 4} and SOL[(4, 4)] == {3, 7}, "ex3 et ex4 : solutions des questions 3 et 4")
# le minimum de S sur [0 ; 10] est atteint en 5 et vaut 50
ok(sp.solve(sp.diff(S_, x), x) == [5] and S_.subs(x, 5) == 50 and S_.subs(x, 0) == S_.subs(x, 10) == 100, "ex4 : minimum de S")


def att(k, q):
    if q:
        return SOL.get((k, q), set())
    return set().union(*[v for (k2_, _), v in SOL.items() if k2_ == k])


# formules générales admises (paramètres a, b ou k libres, hors identités)
GEN_OK = {"x^2 = a", "a > 0", "a = 0", "a < 0"}


# ---------------------------------------------------------------- Lecture des formules
def accolade(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def macro(s, nom, nargs, fabrique):
    while s is not None and nom in s:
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


def parenthese(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"(": 1, ")": -1}.get(s[i], 0)
        if prof == 0:
            return i
    return None


TRANSFO = standard_transformations + (implicit_multiplication_application,)


def analyse(s, noms):
    """Écriture Python (déjà sans LaTeX) → sympy ; None si illisible."""
    # S(…) : la fonction de l'exercice 4
    while "S(" in s and "S" in noms:
        i = s.index("S(")
        j = parenthese(s, i + 1)
        if j is None:
            return None
        arg = analyse(s[i + 2:j], {})
        if arg is None:
            return None
        s = s[:i] + f"({sp.sstr(sp.expand(noms['S'].subs(x, arg)))})" + s[j + 1:]
    for nom, val in noms.items():
        if nom != "S":
            s = re.sub(rf"(?<![A-Za-z]){nom}(?![A-Za-z(])", f"({sp.sstr(val)})", s)
    s = s.replace("sqrt(", "√(")
    if re.search(r"[A-Z]", s):
        return None
    s = re.sub(r"([a-z])(?=[a-z])", r"\1*", s)
    s = re.sub(r"([0-9a-z)])\(", r"\1*(", s)
    s = s.replace("√(", "sqrt(")
    lettres = set(re.findall(r"[a-z]+", s)) - {"sqrt"}
    if not lettres <= {"x", "a", "b", "k"}:
        return None
    s = re.sub(r"\d+\.\d+", lambda m_: f"Rational('{m_.group()}')", s)
    try:
        v = parse_expr(s, local_dict={"x": x, **PARAM, "sqrt": sp.sqrt, "Rational": sp.Rational}, transformations=TRANSFO)
    except Exception:
        return None
    return v if isinstance(v, sp.Expr) else None


def vers_sympy(s, noms):
    s = s.strip()
    for z in ("\\left", "\\right", "\\big", "\\Big"):
        s = s.replace(z, "")
    for z in ("\\,", "\\;", "\\!"):
        s = s.replace(z, "")
    s = s.replace("\\ ", " ").replace("{,}", ".").replace("\\times", "*").replace("\\cdot", "*").replace("\\div", "/").replace("−", "-")
    for nom in ("\\dfrac", "\\frac"):
        s = macro(s, nom, 2, lambda p_, q_: f"(({p_})/({q_}))")
    s = macro(s, "\\sqrt", 1, lambda p_: f"sqrt({p_})")
    if s is None or not s.strip() or any(ch in s for ch in "\\'_:;…"):
        return None
    s = s.replace("[", "(").replace("]", ")")
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s)
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    return analyse(s, noms)


OPS = r"(\\iff|\\neq|\\leqslant|\\geqslant|\\leq|\\geq|\\approx|=|<|>)"
stats = {"identites": 0, "nombres": 0, "evaluees": 0, "equations": 0, "equivalences": 0, "differents": 0,
         "inegalites": 0, "generales": 0, "illisibles": 0, "affectations": 0, "centrees": 0}
ILLISIBLES, GENERALES = [], set()


def solutions(e):
    try:
        return reels(sp.Eq(e, 0))
    except Exception:
        return None


def formules(txt):
    """Formules du texte, dans le texte ou centrées (« $$…$$ », lue en entier)."""
    return [" ".join((m_.group(1) or m_.group(2)).split()) for m_ in re.finditer(r"\$\$(.+?)\$\$|\$([^$]+)\$", txt, re.S)]


def lone(m_):
    """Nom de la lettre seule d'un membre (« x », « a »…), sinon None."""
    m_ = m_.strip()
    return m_ if m_ in ("x", "a", "b", "k") else None


def relations(brut, k, q, ctx, ou):
    """ctx : {"x": valeur ou None, "ab": {a: …, b: …}} — modifié par les affectations « x = 3 »."""
    if not re.search(OPS, brut):
        return
    noms = NOMS.get(k, {}) | ({"S": S_} if k == 4 else {})
    segments = re.split(r"\\iff", brut)
    if len(segments) > 1:
        ens = []
        for seg in segments:
            m2 = re.split(r"(?<![<>\\])=", seg)
            if len(m2) != 2 or re.search(r"\\neq|<|>|\\leq|\\geq", seg):
                ok(False, f"{ou} : équivalence illisible « {brut} »")
                return
            g, d = vers_sympy(m2[0], noms), vers_sympy(m2[1], noms)
            if g is None or d is None:
                ok(False, f"{ou} : équivalence illisible « {brut} »")
                return
            g, d = g.subs(ctx["ab"]), d.subs(ctx["ab"])      # « (a - b)(a + b) = 0 » avec a et b de la question
            ens.append(solutions(g - d))
        stats["equivalences"] += 1
        ok(all(e_ == ens[0] for e_ in ens), f"{ou} : les équations de « {brut} » n'ont pas les mêmes solutions {ens}")
        attendu = att(k, q)
        ok(all(e_ is not None and e_ <= attendu for e_ in ens), f"{ou} : « {brut} » donne des solutions étrangères à la question ({ens[0]} ⊄ {attendu})")
        return
    morceaux = re.split(OPS, brut)
    membres, ops = morceaux[0::2], morceaux[1::2]
    # affectation : « Pour x = 3 », « a = 2x » (une lettre seule à gauche, une seule relation)
    if len(ops) == 1 and ops[0] == "=" and lone(membres[0]):
        v = vers_sympy(membres[1], noms)
        nom_ = membres[0].strip()
        if v is not None and nom_ == "x" and not v.free_symbols:
            stats["affectations"] += 1
            if ctx.get("pour"):
                ctx["x"] = v                      # « Pour x = 1 : … » : valeur de x pour la suite du paragraphe
            elif q and att(k, q) and not ctx.get("attention"):
                ok(v in att(k, q), f"{ou} : x = {v} n’est pas une solution de la question ({att(k, q)})")
            return
        if v is not None and nom_ != "x" and q:
            stats["affectations"] += 1
            ctx["ab"][PARAM[nom_]] = v            # « avec a = 2x et b = 5 » : pour toute la question
            return
    vals = []
    for m_ in membres:
        v = vers_sympy(m_, noms)
        if v is not None:
            v = v.subs(ctx["ab"])
        vals.append(v)
    if None in vals:
        stats["illisibles"] += 1
        ILLISIBLES.append(brut)
    for i, op in enumerate(ops):
        g, d = vals[i], vals[i + 1]
        if g is None or d is None:
            continue
        diff = sp.simplify(sp.expand(g - d))
        libres = diff.free_symbols
        params = libres - {x}
        if op == "=":
            if diff == 0:
                stats["identites" if (g.free_symbols or d.free_symbols) else "nombres"] += 1
                continue
            if params:
                GENERALES.add(brut)
                stats["generales"] += 1
                ok(brut in GEN_OK, f"{ou} : formule générale non prévue « {brut} »")
                continue
            if libres and ctx["x"] is not None:
                stats["evaluees"] += 1
                ok(sp.simplify(diff.subs(x, ctx["x"])) == 0, f"{ou} : « {brut} » faux pour x = {ctx['x']}")
                continue
            if libres:
                s_ = solutions(diff)
                stats["equations"] += 1
                attendu = att(k, q)
                ok(s_ is not None and bool(attendu) and s_ <= attendu,
                   f"{ou} : égalité fausse ou équation étrangère à la question « {brut} » (solutions {s_}, attendues {attendu})")
                continue
            ok(False, f"{ou} : égalité fausse « {brut} »")
        elif op == "\\neq":
            stats["differents"] += 1
            if libres and ctx["x"] is not None and not params:
                ok(sp.simplify(diff.subs(x, ctx["x"])) != 0, f"{ou} : « {brut} » : ≠ faux pour x = {ctx['x']}")
            else:
                ok(diff != 0, f"{ou} : « {brut} » : les deux membres sont égaux")
        elif op == "\\approx":
            ok(not libres and abs(float(diff)) < 0.006, f"{ou} : valeur approchée fausse « {brut} »")
        else:
            sens = {"<": (lambda e: e < 0), ">": (lambda e: e > 0), "\\leq": (lambda e: e <= 0), "\\leqslant": (lambda e: e <= 0),
                    "\\geq": (lambda e: e >= 0), "\\geqslant": (lambda e: e >= 0)}[op]
            stats["inegalites"] += 1
            if params:
                GENERALES.add(brut)
                stats["generales"] += 1
                ok(brut in GEN_OK, f"{ou} : formule générale non prévue « {brut} »")
            elif not libres:
                ok(bool(sens(diff)), f"{ou} : inégalité fausse « {brut} »")
            elif ctx["x"] is not None:
                ok(bool(sens(diff.subs(x, ctx["x"]))), f"{ou} : inégalité fausse pour x = {ctx['x']} « {brut} »")
            elif lone(membres[i]) or lone(membres[i + 1]):
                continue          # « 0 ≤ x ≤ 10 » : le domaine
            else:
                # inégalité en x : vraie pour tout réel x
                m_ = sp.minimum(diff, x, sp.S.Reals) if op in (">", "\\geq", "\\geqslant") else -sp.maximum(diff, x, sp.S.Reals)
                ok(bool(sens(m_) if op in (">", "\\geq", "\\geqslant") else sens(-m_)), f"{ou} : inégalité fausse pour certains x « {brut} »")


def blocs(txt):
    """Paragraphes et encadrés d'un texte, dans l'ordre (contexte « x = … » remis à zéro à chaque bloc)."""
    return [b for b in re.split(r"\n\s*\n|\n(?=::: )|\n:::\n", txt) if b.strip()]


FORMULE = r"\$\$(.+?)\$\$|\$([^$]+)\$"          # formule centrée (sur plusieurs lignes) ou dans le texte


def chaines(centree):
    """Formule centrée « \\begin{aligned} &A = B \\\\ &= C \\\\ &\\iff … \\end{aligned} » → chaînes « A = B = C … ».
    Une ligne qui commence par une relation (=, \\iff, \\neq…) ou par +, −, × continue la chaîne de la ligne
    précédente ; toute autre ligne en commence une nouvelle."""
    c = centree.strip()
    ok(c.startswith("\\begin{aligned}") and c.endswith("\\end{aligned}"), f"formule centrée sans aligned : « {c[:60]} »")
    c = c.removeprefix("\\begin{aligned}").removesuffix("\\end{aligned}")
    res = []
    for ligne in c.split("\\\\"):
        l_ = " ".join(ligne.replace("&", " ").replace("\\qquad", " ").replace("\\quad", " ").replace("{}", " ").split())
        ok(bool(l_), "ligne vide dans une formule centrée")
        if res and re.match(r"(=|\\iff|\\neq|\\leq|\\geq|<|>|\\approx|\+|-|\\times)", l_):
            res[-1] += " " + l_
        else:
            res.append(l_)
    return res


def parcourir(txt, k, q, ou):
    ctx_ab = {}
    for bloc in blocs(txt):
        ctx = {"x": None, "ab": ctx_ab, "attention": bloc.lstrip().startswith("::: attention")}
        for m_ in re.finditer(FORMULE, bloc, re.S):
            ctx["pour"] = bool(re.search(r"[Pp]our\s*$", bloc[:m_.start()]))
            if m_.group(1) is not None:
                stats["centrees"] += 1
                for ch in chaines(m_.group(1)):
                    relations(ch, k, q, ctx, ou)
            else:
                ok("\n\n" not in m_.group(2), f"{ou} : formule ouverte et jamais fermée")
                relations(" ".join(m_.group(2).split()), k, q, ctx, ou)


# ---------------------------------------------------------------- 1. Chaque relation de la page
tete_page, *reste_page = re.split(r"^## Exercice ", CORPS, flags=re.M)
parcourir(tete_page, 0, 0, "introduction")
EXOS = {}
for bloc_ex in reste_page:
    k = int(bloc_ex.split(" ", 1)[0])
    EXOS[k] = bloc_ex
    enonce, corrige = bloc_ex.split("[CORRECTION]", 1)
    parcourir(enonce, k, 0, f"Ex{k} énoncé")
    for qq in re.split(r"^#### Question ", corrige.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        q = int(qq.split(" ", 1)[0])
        parcourir(qq, k, q, f"Ex{k} Q{q}")
ok(sorted(EXOS) == [1, 2, 3, 4], "exercices 1 à 4")
ok(GENERALES <= GEN_OK and GEN_OK <= GENERALES, f"formules générales : {GENERALES ^ GEN_OK}")
ok(not ILLISIBLES or all(re.search(r"\[AB\]|AM|MB|AB|\\\{|varnothing|mathbb|y =|\\ldots|AMNP|MBQR", s_) for s_ in ILLISIBLES),
   f"formules illisibles : {[s_ for s_ in ILLISIBLES if not re.search(r'AM|MB|AB|y =', s_)]}")
NB_PAGE = dict(stats)
ok(stats["identites"] >= 85 and stats["nombres"] >= 65 and stats["equations"] >= 18 and stats["equivalences"] >= 10
   and stats["evaluees"] >= 3 and stats["differents"] >= 9 and stats["inegalites"] >= 8 and stats["centrees"] >= 14,
   f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
def question(k, q):
    corr = EXOS[k].split("[CORRECTION]", 1)[1]
    for qq in re.split(r"^#### Question ", corr, flags=re.M)[1:]:
        if qq.startswith(f"{q} "):
            return qq
    return ""


def resultat(k, q):
    m_ = re.search(r"::: resultat\n(.*?)\n:::", question(k, q), re.S)
    return m_.group(1) if m_ else ""


def P(e):
    """Polynôme en x écrit comme dans la page : « 4x^2 + 20x + 25 »."""
    c = sp.Poly(sp.expand(e), x).all_coeffs()
    return FIG.poly(*[F(int(v.p), int(v.q)) for v in c])


def Lt(e):
    return P(e)


def egal(chaine, e, noms=None):
    v = vers_sympy(chaine, noms or {})
    return v is not None and sp.expand(v - e) == 0


# Exercice 1
for q, nom, e in ((1, "A", A_), (2, "B", B_), (3, "C", C_)):
    ecrit(f"${nom} = {P(e)}$", f"Ex1 Q{q} résultat", resultat(1, q))
ok(P(A_) == "4x^2 + 20x + 25" and P(B_) == "25x^2 - 30x + 9" and P(C_) == "16x^2 - 9", "Ex1 : développements")
n_, r_ = FIG.EX1_CARRE, FIG.EX1_ROND
p_, q_ = FIG.EX1_PRODUIT
ok(n_ ** 2 == 9604 and p_ * q_ == 9991 and (r_ - n_) == 2 and p_ - r_ == r_ - q_ == 3 and r_ ** 2 - (r_ - n_) ** 2 == 9996, "Ex1 Q4 : calculs")
ecrit(f"${n_}^2 = {FIG.nb(n_ ** 2)}$ et ${p_} \\times {q_} = {FIG.nb(p_ * q_)}$", "Ex1 Q4 résultat", resultat(1, 4))

# Exercice 2 : chaque résultat est une factorisation complète, égale à l'expression de départ
for q, nom, e, attendu in ((1, "D", D_, "(3x - 2)(-3x + 7)"), (2, "E", E_, "(3x + 1)^2"), (3, "F", F_, "(2x + 3)(4x + 1)"),
                           (4, "G", G_, "(2x + 3)(3x - 1)")):
    v = vers_sympy(attendu, {})
    ok(v is not None and sp.expand(v - e) == 0, f"Ex2 {nom} : {attendu} ≠ {nom}")
    ok(v is not None and isinstance(v, (sp.Mul, sp.Pow)) and all(sp.degree(f_, x) == 1 for f_, _ in sp.factor_list(v)[1]),
       f"Ex2 {nom} : {attendu} n’est pas un produit de facteurs du premier degré")
    ecrit(f"{nom} = {attendu}$", f"Ex2 Q{q} résultat", resultat(2, q))
ecrit("$4x^2 - 9 = (2x + 3)(2x - 3)$", "Ex2 Q4 : 4x² − 9", resultat(2, 4))
ok(sp.factor(E_) == (3 * x + 1) ** 2 and FIG.EX2_E == (9, 6, 1), "Ex2 : E est un carré parfait")

# Exercice 3
for q, chaine in ((1, "S = \\left\\{-\\dfrac{7}{4}\\,;3\\right\\}"), (2, "S = \\left\\{-2\\sqrt{3}\\,;2\\sqrt{3}\\right\\}"),
                  (3, "S = \\{-1\\,;3\\}"), (4, "S = \\left\\{-\\dfrac{2}{3}\\,;4\\right\\}")):
    ecrit(chaine, f"Ex3 Q{q} : ensemble des solutions", resultat(3, q))
    valeurs = re.findall(r"(-?\\dfrac\{\d+\}\{\d+\}|-?\d*\\sqrt\{\d+\}|-?\d+)", chaine.split("=", 1)[1])
    lues = {vers_sympy(v_, {}) for v_ in valeurs}
    ok(lues == SOL[(3, q)], f"Ex3 Q{q} : {lues} ≠ {SOL[(3, q)]}")
ecrit("$S = \\varnothing$", "Ex3 Q2 : x² + 3 = 0 sans solution", resultat(3, 2))
ok(sp.sqrt(q2[0]) == 2 * sp.sqrt(3), "Ex3 : √12 = 2√3")

# Exercice 4
ecrit("$S(x) = x^2 + (10 - x)^2$, soit $S(x) = 2x^2 - 20x + 100$", "Ex4 Q1", resultat(4, 1))
ok(sp.expand(2 * (x - 5) ** 2 + 50 - S_) == 0, "Ex4 Q2 : forme canonique")
ecrit("$AM = 5$ cm", "Ex4 Q3 : position", resultat(4, 3))
ecrit("vaut $50$ cm²", "Ex4 Q3 : valeur", resultat(4, 3))
ecrit("$AM = 3$ cm ou pour $AM = 7$ cm", "Ex4 Q4", resultat(4, 4))
ecrit("$MB = AB - AM = 10 - x$", "Ex4 : côté du second carré")
ok(FIG.EX4_AB == 10 and FIG.EX4_AIRE == 58 and S_.subs(x, 3) == S_.subs(x, 7) == 58, "Ex4 : données")
ok(FIG.EX4_X_ENONCE not in (3, 5, 7), "Ex4 : la figure de l’énoncé ne place pas M à une position réponse")

# titres des questions et des étapes : refaits à partir des données
def U(latex):
    return latex.replace("^2", "²").replace("-", "−")


L1 = lambda f_: U(FIG.lin(f_))
TITRES = [
    f"Développer A = ({L1(FIG.EX1_A)})²", f"Développer B = ({L1(FIG.EX1_B)})²", f"Développer C = ({L1(FIG.EX1_C[0])})({L1(FIG.EX1_C[1])})",
    f"Calculer {FIG.EX1_CARRE}² et {FIG.EX1_PRODUIT[0]} × {FIG.EX1_PRODUIT[1]} de tête",
    "Factoriser D", "Factoriser E et former un carré", "Factoriser F", f"Factoriser {U(FIG.poly(FIG.EX2_G[0][0] ** 2, 0, -FIG.EX2_G[0][1] ** 2))}, puis G",
    f"L’équation ({L1(q1[0])})({q1[1][1]} − x) = 0", f"Les équations x² = {q2[0]} et x² + {-q2[1]} = 0",
    f"L’équation ({L1(q3[0])})({L1(q3[1])}) = ({L1(q3[0])})({L1(q3[2])})", f"L’équation ({L1(q4[0])})² = ({L1(q4[1])})²",
    "L’expression de S(x)", "La forme canonique de S(x)", "La plus petite somme des aires", f"Une somme des aires égale à {FIG.EX4_AIRE} cm²"]
ok(q1[1][0] == -1, "Ex3 Q1 : le second facteur s’écrit « 3 − x »")
ok(re.findall(r"^#### Question \d : (.+)$", CORPS, re.M) == TITRES, "titres des questions ≠ données des énoncés")
ok([l_ for l_ in re.findall(r"^::: etape (.+)$", CORPS, re.M) if re.search(r"\d", l_)] ==
   [f"Le carré de {FIG.EX1_CARRE}", f"Le produit {FIG.EX1_PRODUIT[0]} × {FIG.EX1_PRODUIT[1]}", f"L’équation x² = {q2[0]}", f"L’équation x² + {-q2[1]} = 0"],
   "titres des étapes ≠ données")
ok(re.findall(r"· (\d+) minutes\*$", CORPS, re.M) == ["20", "25", "25", "35"], "durées des exercices")
ecrit(f"$A = ({FIG.lin(FIG.EX1_A)})^2$, $B = ({FIG.lin(FIG.EX1_B)})^2$ et $C = ({FIG.lin(FIG.EX1_C[0])})({FIG.lin(FIG.EX1_C[1])})$", "Ex1 : énoncé")
ecrit(f"$x^2 = {q2[0]}$, puis $x^2 + {-q2[1]} = 0$", "Ex3 : énoncé Q2")

# ---------------------------------------------------------------- 3. Figures
N_ = list(FIG.FIGURES)
code = FIG.FIGURES
figs = INFO["figures"]
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
EXO_FIG = [1] * 5 + [2] * 5 + [3] * 5 + [4] * 6


def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


# relations écrites sur les schémas
for nom, k in zip(N_, EXO_FIG):
    ctx = {"x": None, "ab": {}}
    for t_ in textes(code[nom]):
        for brut in formules(t_):
            relations(brut, k, 0, ctx, f"figure {nom}")
ok(stats["identites"] - NB_PAGE["identites"] >= 8 and stats["nombres"] - NB_PAGE["nombres"] >= 6, f"figures : relations lues ({stats} / {NB_PAGE})")

# aires et cotes à l'échelle
fstats = {"pieces": 0, "cotes": 0, "cases": 0}


def mesure(s, latex, xval):
    v = vers_sympy(latex.replace("\\text{ cm}", ""), {})
    return None if v is None else float(v.subs(x, R(str(F(xval)))))


for nom, s in FIG.TOUS.items():
    configs = getattr(s, "configs", None)
    groupes = [(xv, pieces, cotes) for xv, pieces, cotes in configs] if configs else [(s.xval, s.pieces, s.cotes)]
    for xv, pieces, cotes in groupes:
        for (x0, y0, x1, y1, aire) in pieces:
            if aire is None or xv is None:
                continue
            v = mesure(s, aire, xv)
            fstats["pieces"] += 1
            ok(v is not None and abs(v * s.u ** 2 - abs((x1 - x0) * (y1 - y0))) < 1e-9,
               f"figure {nom} : le morceau d’aire {aire} n’est pas à l’échelle ({v} × {s.u}² ≠ {abs((x1 - x0) * (y1 - y0)):.4f} cm²)")
            ok(f"({FIG.f3(x0)},{FIG.f3(y0)}) rectangle ({FIG.f3(x1)},{FIG.f3(y1)})" in code[nom], f"figure {nom} : morceau {aire} non dessiné")
        for (long_, texte) in cotes:
            if xv is None:
                continue
            v = mesure(s, texte, xv)
            fstats["cotes"] += 1
            ok(v is not None and abs(v * s.u - long_) < 1e-9, f"figure {nom} : la cote {texte} ne mesure pas {v} unités ({long_:.3f} cm)")
    for tc, tl, cases in getattr(s, "tableaux", []):
        for i, ligne in enumerate(tl):
            for j, col in enumerate(tc):
                fstats["cases"] += 1
                ok(egal(cases[i][j], vers_sympy(ligne, {}) * vers_sympy(col, {})), f"figure {nom} : case {cases[i][j]} ≠ {ligne} × {col}")
ok(fstats["pieces"] >= 50 and fstats["cotes"] >= 36 and fstats["cases"] == 12, f"figures : morceaux et cotes lus {fstats}")

# tableaux : en-têtes = facteurs de l'énoncé
TAB = {N_[2]: (FIG.EX1_B, FIG.EX1_B), N_[3]: FIG.EX1_C, N_[17]: ((1, -5), (1, -5))}
for nom, (f_, g_) in TAB.items():
    tc, tl, _ = FIG.TOUS[nom].tableaux[0]
    ok(sp.expand(sum(vers_sympy(t_, {}) for t_ in tl) - lin(f_)) == 0 and sp.expand(sum(vers_sympy(t_, {}) for t_ in tc) - lin(g_)) == 0,
       f"figure {nom} : en-têtes ≠ facteurs")

# les 16 pièces : 9 + 6 + 1, et elles pavent exactement le carré de côté 3x + 1
for nom in (N_[5], N_[7]):
    s = FIG.TOUS[nom]
    nb_ = {}
    for p_ in s.pieces:
        nb_[p_[4]] = nb_.get(p_[4], 0) + 1
    ok(nb_ == {"x^2": 9, "x": 6, "1": 1} == s.tuiles, f"figure {nom} : pièces {nb_}")
s = FIG.TOUS[N_[7]]
cote_ = s.carre_total
ok(abs(cote_ - (3 * FIG.TUILE_X + FIG.TUILE_U)) < 1e-12, "carré des pièces : côté 3x + 1")
rects = [p_[:4] for p_ in s.pieces]
ok(abs(sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in rects) - cote_ ** 2) < 1e-9, "carré des pièces : aire totale")
ok(all(-1e-9 <= min(x0, x1) and max(x0, x1) <= cote_ + 1e-9 and -1e-9 <= min(y0, y1) and max(y0, y1) <= cote_ + 1e-9 for x0, y0, x1, y1 in rects),
   "carré des pièces : une pièce dépasse")
ok(all(min(r1[2], r2[2]) - max(r1[0], r2[0]) <= 1e-9 or min(r1[3], r2[3]) - max(r1[1], r2[1]) <= 1e-9
       for i, r1 in enumerate(rects) for r2 in rects[i + 1:]), "carré des pièces : deux pièces se chevauchent")
ok(abs(FIG.TUILE_X / FIG.TUILE_U - float(FIG.XV_TUILES)) < 1e-12, "pièces : x du dessin")

# différence de deux carrés : les deux morceaux recollés ont les mêmes dimensions
s = FIG.TOUS[N_[8]]
gauche, droite = s.pieces[:2], s.pieces[3:5]
dims = lambda p_: sorted((round(abs(p_[2] - p_[0]), 9), round(abs(p_[3] - p_[1]), 9)))
ok([dims(p_) for p_ in gauche] == [dims(p_) for p_ in droite], "découpage de F : morceaux non superposables")
ok(s.pieces[2][4] == "(x - 1)^2" and s.pieces[2][:2] == (s.recollement[0] - s.recollement[1],) * 2, "découpage de F : carré retiré dans le coin")

# courbes : chaque point tracé est sur une courbe de l'exercice, chaque point marqué sur toutes ses courbes
for nom, dct in FIG.COURBES.items():
    fs = [vers_sympy(f_, {"S": S_}) for f_ in dct["fonctions"]]
    ok(None not in fs, f"courbe {nom} : fonction illisible")
    r_ = dct["repere"]
    traits = "\n".join(r_.traits)
    for bloc_pts in re.findall(r"\\addplot\[[^\]]*\] coordinates \{([^}]*)\}", traits):
        pts = [tuple(map(float, c_.split(","))) for c_ in re.findall(r"\(([-\d.]+,[-\d.]+)\)", bloc_pts)]
        ok(len(pts) > 100 and any(all(abs(float(f_.subs(x, X)) - Y) < 2e-3 for X, Y in pts) for f_ in fs),
           f"courbe {nom} : un tracé ne suit aucune fonction de l’exercice")
    for (X, Y) in dct["points"]:
        X_ = sp.nsimplify(X) if not isinstance(X, float) else X
        sur = [abs(float(f_.subs(x, X_)) - float(Y)) < 1e-9 for f_ in fs] + [abs(float(dct.get("droites", [None])[0] or 0) - float(Y)) < 1e-9] * bool(dct.get("droites"))
        ok(any(sur), f"courbe {nom} : le point ({X} ; {Y}) n’est sur aucune courbe")
        ok(f"{{{FIG.r4(X)}}}{{{FIG.r4(Y)}}}" in traits, f"courbe {nom} : point ({X} ; {Y}) non dessiné")
    for dv in dct.get("droites", []):
        ok(re.search(rf"\\draw\[[^\]]*\] \(axis cs:[-\d.]+,{re.escape(FIG.r4(dv))}\) -- \(axis cs:[-\d.]+,{re.escape(FIG.r4(dv))}\);", traits) is not None,
           f"courbe {nom} : droite y = {dv} non tracée")
    # nombres écrits sur le repère : graduations, ou coordonnées des points marqués
    permis = {sp.nsimplify(v) for v in r_.xt + r_.yt} | {sp.nsimplify(p_[0]) for p_ in dct["points"]} | {sp.nsimplify(p_[1]) for p_ in dct["points"]}
    permis |= {sp.nsimplify(v) for v in dct.get("droites", [])}
    nombres = []
    for t_ in re.findall(r"\{(\$[^{}]*(?:\{[^{}]*\}[^{}]*)*\$)\};", "\n".join(r_.noeuds)):
        for brut in formules(t_):
            if "=" in brut or ";" in brut:
                continue
            v = vers_sympy(brut, {})
            if v is not None and not v.free_symbols:
                nombres.append(v)
                ok(any(sp.simplify(v - w) == 0 for w in permis), f"courbe {nom} : nombre écrit {brut} ni graduation ni coordonnée d’un point")
    ok(len(nombres) >= 5, f"courbe {nom} : nombres écrits non lus ({len(nombres)})")
C1, C2, C3, C4, C5 = (FIG.COURBES[n_] for n_ in (N_[11], N_[12], N_[13], N_[14], N_[19]))
ok(sp.expand(vers_sympy(C1["fonctions"][0], {}) - lin(q1[0]) * lin(q1[1])) == 0 and {sp.nsimplify(p_[0]) for p_ in C1["points"]} == SOL[(3, 1)],
   "courbe de l’ex3 Q1")
ok(C2["droites"] == [12, -3] and {round(p_[0], 9) for p_ in C2["points"]} == {round(float(v), 9) for v in SOL[(3, 2)]}, "parabole de l’ex3 Q2")
ok({sp.expand(vers_sympy(f_, {})) for f_ in C3["fonctions"]} == {sp.expand(lin(q3[0]) * lin(q3[1])), sp.expand(lin(q3[0]) * lin(q3[2]))}
   and {sp.nsimplify(p_[0]) for p_ in C3["points"]} == SOL[(3, 3)], "courbes de l’ex3 Q3")
ok({sp.expand(vers_sympy(f_, {})) for f_ in C4["fonctions"]} == {sp.expand(lin(q4[0]) ** 2), sp.expand(lin(q4[1]) ** 2)}
   and {sp.nsimplify(p_[0]) for p_ in C4["points"]} == SOL[(3, 4)], "courbes de l’ex3 Q4")
ok(sp.expand(vers_sympy(C5["fonctions"][0], {}) - S_) == 0 and {p_[0] for p_ in C5["points"][:2]} == SOL[(4, 4)] and C5["points"][2] == (5, 50),
   "courbe de S")
for nom in N_[11:15] + [N_[19]]:
    r_ = FIG.COURBES[nom]["repere"]
    for (X, Y) in FIG.COURBES[nom]["points"]:
        ok(r_.x0 < float(X) < r_.x1 and r_.y0 < float(Y) < r_.y1, f"courbe {nom} : point hors du cadre")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: ("^2", "=", "4x^2", "20x", "25", "16x"), N_[5]: ("=", "3x + 1", "(3x", "^2 + "),
           N_[10]: ("-\\dfrac", "\\{", "12", "2\\sqrt{3}", "S ="), N_[15]: ("^2", "=", "58", "50", "$3$", "$5$", "$7$")}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(code[nom]))
    ok(len(textes(code[nom])) >= 3, f"énoncé : textes de {nom} non lus")
    trouves = [z for z in interdits if z in ecrits]
    ok(not trouves, f"énoncé : le schéma {nom} donne une réponse ({trouves})")
alts = {f_["nom"]: f_["alt"] for f_ in figs}
for nom, interdits in ((N_[0], ("²", "=", "4x²", "25")), (N_[5], ("=", "3x + 1", "carré de côté 3x")),
                       (N_[10], ("12", "√", "−7")), (N_[15], ("=", "58", "50", "AM = 3", "AM = 5", "AM = 7"))):
    ok(not any(z in alts[nom].replace("AM = x", "") for z in interdits),
       f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")


# ---------------------------------------------------------------- calculs écrits en texte (FAQ, textes des images)
texte_stats = {"FAQ": 0, "images": 0}
EQ_TEXTE = {"4x² − 81 = 0": {R(9, 2), R(-9, 2)}, "(2x − 9)(2x + 9) = 0": {R(9, 2), R(-9, 2)},
            "x² − 24x + 144 = 0": {12}, "(x − 12)² = 0": {12}}
vues_eq = set()
GEN_TXT = {"x² = a"}
DEBUG = os.environ.get("IR_DEBUG")


def vers_sympy_txt(s):
    s = s.strip()
    if not s or not re.search(r"[\dxab]", s):
        return None
    s = re.sub(r"(?<=\d)[\u00a0\u202f ](?=\d{3}\b)", "", s)
    s = re.sub(r"√(\d+)", r"\\sqrt{\1}", s)
    s = re.sub(r"(\d),(\d)", r"\1{,}\2", s)
    s = s.replace("²", "^2").replace("×", "\\times ").replace("÷", "/").replace("−", "-")
    if "," in s.replace("{,}", "") or s.count("(") != s.count(")") or re.search(r"[-+*/×(]$|^[*/+)]", s.replace("\\times ", "*").strip()):
        return None
    return vers_sympy(s, {})


RUN = re.compile(r"[\dxab²√ \u00a0\u202f,()×÷+−=≠/]+")


def relations_texte(txt, ou, cle):
    for phrase in re.split(r"(?<=[.;:])\s", txt):
        ctx_x = None
        for m_ in RUN.finditer(phrase):
            run, debut, fin = m_.group(0), m_.start(), m_.end()
            for sous in re.split(r", (?!\d)|,$", run):
                if "=" not in sous and "≠" not in sous:
                    continue
                cotes = re.split(r"(=|≠)", sous)
                membres, ops = cotes[0::2], cotes[1::2]
                debut_s = debut + run.index(sous)
                fin_s = debut_s + len(sous)
                if not membres[0].strip() or (sous[0] != " " and debut_s > 0 and phrase[debut_s - 1].isalpha()):
                    membres, ops = membres[1:], ops[1:]
                if membres and (not membres[-1].strip() or (sous[-1] != " " and fin_s < len(phrase) and phrase[fin_s].isalpha())
                                or re.search(r"[×÷+−(]\s*$", membres[-1])):
                    membres, ops = membres[:-1], ops[:-1]
                if len(ops) == 1 and membres[0].strip() == "x":
                    v = vers_sympy_txt(membres[1])
                    if v is not None and not v.free_symbols:
                        ctx_x = v
                    continue
                for i, op in enumerate(ops):
                    g, d = vers_sympy_txt(membres[i]), vers_sympy_txt(membres[i + 1])
                    ok(g is not None and d is not None, f"{ou} : calcul illisible « {sous.strip()} »")
                    if g is None or d is None:
                        continue
                    texte_stats[cle] += 1
                    if DEBUG:
                        print("   ", cle, "|", membres[i].strip(), op, membres[i + 1].strip(), "| x =", ctx_x)
                    diff = sp.expand(g - d)
                    if op == "≠":
                        ok(diff != 0, f"{ou} : « {sous.strip()} » faux")
                    elif diff == 0:
                        continue
                    elif diff.free_symbols and ctx_x is not None:
                        ok(sp.simplify(diff.subs(x, ctx_x)) == 0, f"{ou} : « {sous.strip()} » faux pour x = {ctx_x}")
                    elif diff.free_symbols - {x}:
                        cle_eq = f"{membres[i].strip()} = {membres[i + 1].strip()}"
                        ok(cle_eq in GEN_TXT, f"{ou} : formule générale non prévue « {sous.strip()} »")
                    else:
                        cle_eq = f"{membres[i].strip()} = {membres[i + 1].strip()}"
                        vues_eq.add(cle_eq)
                        ok(cle_eq in EQ_TEXTE and solutions(diff) == EQ_TEXTE[cle_eq], f"{ou} : calcul faux « {sous.strip()} »")


for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 17, f"calculs des textes des images lus : {texte_stats}")
tous = " ".join(alts.values())
for frag in ("un carré A de côté 2x + 5, un carré B de côté 5x − 3 et un rectangle C de côtés 4x + 3 et 4x − 3",
             "(2x + 5)² = 4x² + 20x + 25", "25x², −15x, −15x et 9", "(5x − 3)² = 25x² − 30x + 9", "16x², −12x, 12x et −9",
             "(4x + 3)(4x − 3) = 16x² − 9", "98² = (100 − 2)² = 9\u00a0604", "103 × 97 = 100² − 3² = 9\u00a0991",
             "9 carrés de côté x, d’aire x², 6 rectangles de côtés x et 1, d’aire x, et un petit carré de côté 1",
             "D = (3x − 2)(−3x + 7)", "9x² + 6x + 1 = (3x + 1)²", "(3x + 2)² − (x − 1)² = (2x + 3)(4x + 1)", "G = (2x + 3)(3x − 1)",
             "y = (4x + 7)(3 − x)", "−7/4 et 3", "−2√3 et 2√3", "(−1 ; 0) et (3 ; 28)", "−2/3 et 4", "AM = x",
             "S(x) = x² + (10 − x)²", "2(x − 5)² + 50 = 2x² − 20x + 100", "S(5) = 25 + 25 = 50", "(5 ; 50)", "abscisses 3 et 7",
             "9 + 49 = 58"):
    ok(frag in tous, f"textes des images : « {frag} » absent")
ok(S_.subs(x, -1) != 0 and sp.expand((x + 1) * (3 * x - 2)).subs(x, 3) == 28, "point (3 ; 28)")

# ---------------------------------------------------------------- 3 bis. Phrases refaites à partir des données
# Ce que les relations ne suffisent pas à contrôler (valeur de contrôle choisie, faute annoncée dans une erreur
# fréquente, expression citée seule, texte d'une image) est réécrit ici avec les données des énoncés, puis cherché
# dans la page : un chiffre ou un signe changé n'importe où est repéré (test de mutation).
L = FIG.lin
Pl = FIG.poly


def UL(f_):
    return U(L(f_))


def Up(e):
    return U(P(e))


def esp(v):
    """9 604 : milliers séparés par une espace insécable (textes des images)."""
    return f"{v:,}".replace(",", " ")


XC = 1                       # valeur de contrôle conseillée dans l’introduction, reprise aux exercices 1 et 2
ecrit(f"**remplacez** $x$ par ${XC}$ dans les deux écritures", "introduction : valeur de contrôle")
ok(sp.solve(x ** 2, x) == [0], "x² = 0 n’a qu’une solution")
ecrit(f"si $a = 0$, une seule, ${sp.solve(x ** 2, x)[0]}$ ;", "rappel : x² = 0")
# exercice 1
nC, rC, (pC, qC) = FIG.EX1_CARRE, FIG.EX1_ROND, FIG.EX1_PRODUIT
(a1, b1), (a2, b2), (c0, c1) = FIG.EX1_A, FIG.EX1_B, FIG.EX1_C
borne = max(sp.ceiling(R(-f_[1], f_[0])) for f_ in (FIG.EX1_A, FIG.EX1_B, c0, c1))
ecrit(f"Pour $x > {borne}$, ce sont les aires des trois figures", "Ex1 énoncé : plus petite borne entière où tous les côtés sont positifs")
ecrit(f"4. Sans calculatrice, calculer ${nC}^2$ et ${pC} \\times {qC}$ à l’aide d’une identité remarquable.", "Ex1 énoncé Q4")
vA = (a1 * XC + b1) ** 2
ecrit(f"Pour $x = {XC}$ : $({a1} \\times {XC} + {b1})^2 = {a1 * XC + b1}^2 = {vA}$ et ${a1 ** 2 * XC ** 2} + {2 * a1 * b1 * XC} + {b1 ** 2} = {vA}$.",
      "Ex1 Q1 : contrôle")
ecrit(f"Oublier le double produit : $({L(FIG.EX1_A)})^2 \\neq {Pl(a1 ** 2, 0, b1 ** 2)}$. Pour $x = {XC}$, on trouverait "
      f"${a1 ** 2 * XC ** 2} + {b1 ** 2} = {a1 ** 2 * XC ** 2 + b1 ** 2}$ au lieu de ${vA}$ ; sur le schéma, ce sont les deux rectangles "
      f"d’aire ${a1 * b1}x$ qui manquent.", "Ex1 Q1 : erreur fréquente (a² + b²)")
vB = (a2 * XC + b2) ** 2
ecrit(f"Pour $x = {XC}$ : $({a2 * XC} - {-b2})^2 = {a2 * XC + b2}^2 = {vB}$ et ${a2 ** 2 * XC ** 2} - {-2 * a2 * b2 * XC} + {b2 ** 2} = {vB}$.",
      "Ex1 Q2 : contrôle")
ecrit(f"Mettre un signe moins devant le dernier terme : $({L(FIG.EX1_B)})^2 \\neq {Pl(a2 ** 2, 2 * a2 * b2, -b2 ** 2)}$. Dans le tableau, "
      f"la case du bas à droite contient $({b2}) \\times ({b2}) = {b2 ** 2}$ : le carré d’un nombre négatif est positif.", "Ex1 Q2 : erreur fréquente")
ecrit(f"Se tromper de signe : $({L(c0)})({L(c1)}) \\neq {Pl(c0[0] * c1[0], 0, -c0[1] * c1[1])}$. Le produit des deux derniers termes est "
      f"${c0[1]} \\times ({c1[1]}) = {c0[1] * c1[1]}$, un nombre négatif.", "Ex1 Q3 : erreur fréquente")
ecrit(f"On écrit chaque nombre à partir de ${rC}$, dont le carré se calcule de tête", "Ex1 Q4 : méthode")
ecrit(f"Confondre les identités : ${nC}^2 = ({rC} - {rC - nC})^2 \\neq {rC}^2 - {rC - nC}^2$, qui vaut ${FIG.nb(rC ** 2 - (rC - nC) ** 2)}$. "
      "La différence de deux carrés $a^2 - b^2$ vient du produit $(a + b)(a - b)$, pas du carré $(a - b)^2$.", "Ex1 Q4 : erreur fréquente")
# exercice 2
(E0, E1, E2), (F0, F1), (G0, G1) = FIG.EX2_E, FIG.EX2_F, FIG.EX2_G
r0, r2 = sp.sqrt(E0), sp.sqrt(E2)
ok(r0.is_integer and r2.is_integer and E1 == 2 * r0 * r2 and E0 + E1 + E2 == 16, "Ex2 : E = (√E0 x + √E2)² et 16 pièces")
ecrit(f", {E0} carrés de côté $x$, {E1} rectangles de côtés $x$ et $1$ et un petit carré de côté ${r2}$, ont pour aire totale $E$.", "Ex2 énoncé")
ecrit(f"4. Factoriser ${Pl(G0[0] ** 2, 0, -G0[1] ** 2)}$, puis $G$.", "Ex2 énoncé Q4")
ecrit(f"$D$ est la différence de deux produits qui ont le même facteur ${L(k2)}$ : on le met en facteur", "Ex2 Q1 : méthode")
faux_d, vrai_d = (f2a[0] - f2b[0], f2a[1] + f2b[1]), (f2a[0] - f2b[0], f2a[1] - f2b[1])
ok(sp.expand(lin(k2) * lin(vrai_d) - D_) == 0, "Ex2 Q1 : facteur juste")
ecrit(f"Oublier que le signe moins porte sur toute la parenthèse : $({L(f2a)}) - ({L(f2b)}) \\neq {L(f2a)} - {L(f2b)}$. On obtiendrait "
      f"$({L(k2)})({L(faux_d)})$, qui vaut ${(lin(k2) * lin(faux_d)).subs(x, XC)}$ pour $x = {XC}$, au lieu de ${D_.subs(x, XC)}$. "
      f"En effet, $-({L(f2b)}) = {L((-f2b[0], -f2b[1]))}$.", "Ex2 Q1 : erreur fréquente")
ecrit(f"$E$ a trois termes, dont deux carrés, ${E0}x^2 = ({r0}x)^2$ et ${E2} = {r2}^2$ : on teste l’identité $a^2 + 2ab + b^2 = (a + b)^2$ "
      f"avec $a = {r0}x$ et $b = {r2}$, en vérifiant", "Ex2 Q2 : méthode")
ecrit(f"${E0}x^2 = ({r0}x)^2$ et ${E2} = {r2}^2$ : on prend $a = {r0}x$ et $b = {r2}$.", "Ex2 Q2 : les deux carrés")
ecrit(f"$E = ({L((r0, r2))})^2$ : $E$ est l’aire d’un carré de côté ${L((r0, r2))}$. Les {E0} carrés forment un carré de côté ${r0}x$, "
      f"les {E1} rectangles le bordent", "Ex2 Q2 : résultat")
ecrit(f"Prendre $a = {E0}x$ au lieu de ${r0}x$ :\n$$\n\\begin{{aligned}}\n&({L((E0, r2))})^2 \\\\\n&= {Pl(E0 ** 2, 2 * E0 * r2, r2 ** 2)} \\\\\n"
      f"&\\neq {Pl(E0, E1, E2)}\n\\end{{aligned}}\n$$\nOn cherche le terme dont le carré vaut ${E0}x^2$, c’est ${r0}x$.", "Ex2 Q2 : erreur fréquente")
somme_f, diff_f, faux_f = (F0[0] + F1[0], F0[1] + F1[1]), (F0[0] - F1[0], F0[1] - F1[1]), (F0[0] - F1[0], F0[1] + F1[1])
ok(sp.expand(lin(diff_f) * lin(somme_f) - F_) == 0, "Ex2 Q3 : facteurs justes")
ecrit(f"avec $a = {L(F0)}$ et $b = {L(F1)}$. On garde des parenthèses autour de $b$", "Ex2 Q3 : méthode")
ecrit(f"Oublier les parenthèses autour de ${L(F1)}$ : ${L(F0)} - {L(F1)} = {L(faux_f)}$, ce qui donne $({L(faux_f)})({L(somme_f)})$. "
      f"Pour $x = {XC}$, ce produit vaut ${lin(faux_f).subs(x, XC)} \\times {lin(somme_f).subs(x, XC)} = {(lin(faux_f) * lin(somme_f)).subs(x, XC)}$, "
      f"alors que $({F0[0] * XC} + {F0[1]})^2 - ({F1[0] * XC} - {-F1[1]})^2 = {F_.subs(x, XC)}$.", "Ex2 Q3 : erreur fréquente")
for q_ex in re.split(r"^#### Question ", CORPS, flags=re.M)[1:]:
    t_et = re.findall(r"^::: etape (.+)$", q_ex.split("[FIN_CORRECTION]")[0], re.M)
    ok(len(set(t_et)) == len(t_et), f"titres d’étapes en double : {t_et}")
ecrit(f"::: etape Le facteur a − b\n$$\n\\begin{{aligned}}\n&({L(F0)}) - ({L(F1)})", "Ex2 Q3 : étape a − b")
ecrit(f"::: etape Le facteur a + b\n$({L(F0)}) + ({L(F1)}) = {L(somme_f)}$.", "Ex2 Q3 : étape a + b")
tot_g, moins_g = (G0[0] + G1[0], -G0[1] + G1[1]), (G0[0], -G0[1])
ok(sp.expand(lin(G0) * lin(tot_g) - G_) == 0, "Ex2 Q4 : facteurs justes")
ecrit(f"On reconnaît d’abord une différence de deux carrés dans ${Pl(G0[0] ** 2, 0, -G0[1] ** 2)}$. Elle fait apparaître le facteur ${L(G0)}$, "
      "commun aux deux termes de $G$.", "Ex2 Q4 : méthode")
ecrit(f"Confondre avec le carré d’une différence : ${Pl(G0[0] ** 2, 0, -G0[1] ** 2)} \\neq ({L(moins_g)})^2$, car $({L(moins_g)})^2 = "
      f"{P(lin(moins_g) ** 2)}$ contient un double produit. Sans le facteur ${L(G0)}$, on ne voit pas de facteur commun dans $G$.",
      "Ex2 Q4 : erreur fréquente")
# exercice 3
ecrit(f"1. $({L(q1[0])})({q1[1][1]} - x) = 0$.\n2. $x^2 = {q2[0]}$, puis $x^2 + {-q2[1]} = 0$.\n3. $({L(q3[0])})({L(q3[1])}) = "
      f"({L(q3[0])})({L(q3[2])})$.\n4. $({L(q4[0])})^2 = ({L(q4[1])})^2$.", "Ex3 : énoncé")
ecrit("L’équation est déjà un produit égal à $0$.", "Ex3 Q1 : méthode")
c_ = q1[1][1]
ok(sp.Integer(c_) in SOL[(3, 1)], "Ex3 Q1 : solution du second facteur")
ecrit(f"Pour $x = {c_}$ : ${q1[0][0]} \\times {c_} + {q1[0][1]} = {q1[0][0] * c_ + q1[0][1]}$ et ${c_} - {c_} = 0$, donc le produit vaut "
      f"${q1[0][0] * c_ + q1[0][1]} \\times 0 = 0$.", "Ex3 Q1 : contrôle")
ecrit(f"la courbe d’équation $y = ({L(q1[0])})({c_} - x)$ coupe l’axe des abscisses.", "Ex3 Q1 : résultat")
ecrit(f"Se tromper de signe avec le second facteur et donner $x = {-c_}$ : pour $x = {-c_}$, ${c_} - x = {c_} + {c_} = {2 * c_} \\neq 0$.",
      "Ex3 Q1 : erreur fréquente")
coef_, rad_ = sp.sqrt(q2[0]).as_coeff_Mul()
rad2 = rad_ ** 2
ok(coef_ ** 2 * rad2 == q2[0] and coef_ > 1, "Ex3 Q2 : √12 = 2√3")
ecrit(f"${q2[0]} > 0$, donc $x = \\sqrt{{{q2[0]}}}$ ou $x = -\\sqrt{{{q2[0]}}}$, avec $\\sqrt{{{q2[0]}}} = \\sqrt{{{coef_ ** 2} \\times {rad2}}} = "
      f"{coef_}\\sqrt{{{rad2}}}$.", "Ex3 Q2 : x² = 12")
ecrit(f"Elle s’écrit $x^2 = {q2[1]}$. Or $x^2 \\geq 0$", "Ex3 Q2 : x² + 3 = 0")
ecrit(f"L’équation $x^2 + {-q2[1]} = 0$ n’en a aucune : $S = \\varnothing$.", "Ex3 Q2 : résultat")
ecrit(f"Oublier la solution négative : $\\left(-{coef_}\\sqrt{{{rad2}}}\\right)^2 = {coef_ ** 2} \\times {rad2} = {q2[0]}$, donc "
      f"$-{coef_}\\sqrt{{{rad2}}}$ est aussi solution. Sur le schéma, la droite d’équation $y = {q2[0]}$ coupe la parabole en deux points.",
      "Ex3 Q2 : erreur fréquente")
k3, g3, d3 = q3
reste3 = (g3[0] - d3[0], g3[1] - d3[1])
s3 = R(-reste3[1], reste3[0])
r3 = R(-k3[1], k3[0])
ok({s3, r3} == SOL[(3, 3)], "Ex3 Q3 : les deux solutions")
ecrit(f"On ne divise pas les deux membres par ${L(k3)}$, qui peut être nul : on regroupe tout dans le premier membre, puis on met ${L(k3)}$ en facteur",
      "Ex3 Q3 : méthode")
ecrit(f"$({L(k3)})({L(g3)}) - ({L(k3)})({L(d3)}) = 0$.", "Ex3 Q3 : tout dans un membre")
ecrit(f"$({L(k3)})\\left[({L(g3)}) - ({L(d3)})\\right] = 0$, soit $({L(k3)})({L(reste3)}) = 0$.", "Ex3 Q3 : factorisation")
vk, vg, vd = (lin(f_).subs(x, s3) for f_ in q3)
ecrit(f"Pour $x = {s3}$ : $({s3} + {k3[1]})({g3[0]} \\times {s3} - {-g3[1]}) = {vk} \\times {vg} = {vk * vg}$ et $({s3} + {k3[1]})({s3} + {d3[1]}) = "
      f"{vk} \\times {vd} = {vk * vd}$.", "Ex3 Q3 : contrôle")
ecrit(f"les deux courbes se coupent aux points d’abscisses ${min(r3, s3)}$ et ${max(r3, s3)}$.", "Ex3 Q3 : résultat")
ecrit(f"Simplifier par ${L(k3)}$ : on obtient ${L(g3)} = {L(d3)}$, donc $x = {s3}$ seulement, et on perd la solution ${r3}$. Pour $x = {r3}$, "
      f"les deux membres valent $0 \\times ({lin(g3).subs(x, r3)}) = 0$ et $0 \\times {lin(d3).subs(x, r3)} = 0$.", "Ex3 Q3 : erreur fréquente")
a4, b4 = q4
amb, apb = (a4[0] - b4[0], a4[1] - b4[1]), (a4[0] + b4[0], a4[1] + b4[1])
s4, r4 = R(-amb[1], amb[0]), R(-apb[1], apb[0])
ok({s4, r4} == SOL[(3, 4)] and r4 < 0, "Ex3 Q4 : les deux solutions")
ecrit(f"la différence de deux carrés $a^2 - b^2 = (a - b)(a + b)$, avec $a = {L(a4)}$ et $b = {L(b4)}$.", "Ex3 Q4 : méthode")
ecrit(f"on factorise avec $a = {L(a4)}$ et $b = {L(b4)}$ :", "Ex3 Q4 : étape")
ecrit(f"Pour $a - b$ : $({L(a4)}) - ({L(b4)}) = {L(amb)}$. Pour $a + b$ : $({L(a4)}) + ({L(b4)}) = {L(apb)}$.", "Ex3 Q4 : réduction")
ecrit(f"Pour $x = {s4}$ : $({s4} + {a4[1]})^2 = {lin(a4).subs(x, s4) ** 2}$ et $({b4[0]} \\times {s4} - {-b4[1]})^2 = {lin(b4).subs(x, s4) ** 2}$.",
      "Ex3 Q4 : contrôle")
ecrit(f"Écrire seulement ${L(a4)} = {L(b4)}$, soit $x = {s4}$ :", "Ex3 Q4 : erreur fréquente")
ecrit(f"Le cas ${L(a4)} = -({L(b4)})$ donne la seconde solution, $x = -\\dfrac{{{-r4.p}}}{{{r4.q}}}$.", "Ex3 Q4 : seconde solution")
# exercice 4
AB_, AIRE_ = FIG.EX4_AB, FIG.EX4_AIRE
al_ = R(AB_, 2)
be_, c4 = S_.subs(x, al_), sp.Poly(S_, x).LC()
ok(sp.expand(c4 * (x - al_) ** 2 + be_ - S_) == 0, "Ex4 : forme canonique refaite")
canon = f"{c4}(x - {al_})^2 + {be_}"
s41, s42 = sorted(SOL[(4, 4)])
XA = 4                       # valeur prise dans l’erreur fréquente de la question 1
ok(AB_ - XA > XA, "Ex4 Q1 : pour x = 4, MBQR est le grand carré")
ecrit(f"Le segment $[AB]$ mesure ${AB_}$ cm", "Ex4 énoncé : AB")
ecrit(f"avec $0 \\leq x \\leq {AB_}$.", "Ex4 énoncé : domaine")
ecrit(f"2. Montrer que, pour tout $x$ de $[0\\,;{AB_}]$, $S(x) = {canon}$.", "Ex4 énoncé Q2")
ecrit(f"la somme des aires est égale à ${AIRE_}$ cm².", "Ex4 énoncé Q4")
ecrit(f"On additionne les deux aires, puis on développe $({AB_} - x)^2$ avec l’identité $(a - b)^2 = a^2 - 2ab + b^2$.", "Ex4 Q1 : méthode")
ecrit(f"L’aire de $AMNP$ est $x^2$, celle de $MBQR$ est $({AB_} - x)^2$, donc $S(x) = x^2 + ({AB_} - x)^2$.", "Ex4 Q1 : les deux aires")
ecrit(f"Oublier le double produit : $({AB_} - x)^2 \\neq {AB_ ** 2} - x^2$. Pour $x = {XA}$, le grand carré a pour côté ${AB_} - {XA} = {AB_ - XA}$ "
      f"et pour aire ${AB_ - XA}^2 = {(AB_ - XA) ** 2}$, alors que ${AB_ ** 2} - {XA}^2 = {AB_ ** 2 - XA ** 2}$.", "Ex4 Q1 : erreur fréquente")
ecrit(f"Pour $x = 0$ : ${c4} \\times ({-al_})^2 + {be_} = {S_.subs(x, 0)}$, et $S(0) = 0^2 + {AB_}^2 = {S_.subs(x, 0)}$.", "Ex4 Q2 : contrôle")
ecrit(f"::: resultat\nPour tout $x$ de $[0\\,;{AB_}]$, $S(x) = {canon}$.", "Ex4 Q2 : résultat")
ecrit(f"Ne multiplier par ${c4}$ que le premier terme : ${c4}(x - {al_})^2 \\neq {Pl(c4, -2 * al_, al_ ** 2)}$. Le facteur ${c4}$ multiplie tout "
      f"le développement : ${c4}(x^2 - {2 * al_}x + {al_ ** 2}) = {Pl(c4, -2 * c4 * al_, c4 * al_ ** 2)}$.", "Ex4 Q2 : erreur fréquente")
ecrit(f"La forme $S(x) = {canon}$ montre donc que $S(x)$ ne descend jamais sous ${be_}$.", "Ex4 Q3 : méthode")
ecrit(f"Pour tout $x$, $(x - {al_})^2 \\geq 0$, donc ${c4}(x - {al_})^2 \\geq 0$ et $S(x) = {canon} \\geq {be_}$.", "Ex4 Q3 : minoration")
ecrit(f"$S(x) = {be_}$ seulement si $(x - {al_})^2 = 0$, c’est-à-dire pour $x = {al_}$ : $S({al_}) = {c4} \\times 0 + {be_} = {be_}$.",
      "Ex4 Q3 : cas d’égalité")
ecrit(f"la plus petite somme est $S({al_}) = {be_}$, et non ${al_}$, qui est la valeur de $x$. Autre piège : croire que la somme est la plus "
      f"petite pour $x = 0$, alors que $S(0) = {S_.subs(x, 0)}$.", "Ex4 Q3 : erreur fréquente")
ecrit(f"les deux valeurs sont dans $[0\\,;{AB_}]$.", "Ex4 Q4 : domaine")
ecrit(f"La somme des aires vaut ${AIRE_}$ cm² pour $AM = {s41}$ cm ou pour $AM = {s42}$ cm", "Ex4 Q4 : résultat")
ecrit(f"En oubliant $x - {al_} = {s41 - al_}$, on perd la position $AM = {s41}$ cm.", "Ex4 Q4 : erreur fréquente")
# textes des images, refaits
ALTS = [
    f"Carré de côté {UL(FIG.EX1_A)} découpé en quatre morceaux : un carré d’aire ({a1}x)² = {a1 ** 2}x², deux rectangles d’aire {a1}x × {b1} = "
    f"{a1 * b1}x et un carré d’aire {b1}² = {b1 ** 2}, d’où ({UL(FIG.EX1_A)})² = {Up(A_)}",
    U(f"Tableau de multiplication de {L(FIG.EX1_B)} par lui-même : les cases contiennent {a2 ** 2}x^2, {a2 * b2}x, {a2 * b2}x et {b2 ** 2}, "
      f"d’où ({L(FIG.EX1_B)})^2 = {P(B_)}"),
    U(f"Tableau de multiplication de {L(c0)} par {L(c1)} : les cases contiennent {c0[0] * c1[0]}x^2, {c0[0] * c1[1]}x, {c0[1] * c1[0]}x et "
      f"{c0[1] * c1[1]} ; les deux termes en x sont opposés, {c0[0] * c1[1]}x + {c0[1] * c1[0]}x = 0, d’où ({L(c0)})({L(c1)}) = {P(C_)}"),
    f"Deux droites graduées autour de {rC} : {nC} est {rC - nC} unités avant {rC}, d’où {nC}² = ({rC} − {rC - nC})² = {esp(nC ** 2)} ; {qC} et {pC} "
    f"sont à {pC - rC} unités de part et d’autre de {rC}, d’où {pC} × {qC} = {rC}² − {pC - rC}² = {esp(pC * qC)}",
    f"Seize pièces : {E0} carrés de côté x, d’aire x², {E1} rectangles de côtés x et 1, d’aire x, et un petit carré de côté {r2}, d’aire {E2}",
    U(f"Rectangle de côtés {L(k2)} et {L(f2a)} dont on retire un rectangle de côtés {L(k2)} et {L(f2b)} : il reste le rectangle D, de côtés "
      f"{L(k2)} et {L(f2a)} - ({L(f2b)}) = {L(vrai_d)}, d’où D = ({L(k2)})({L(vrai_d)})"),
    U(f"Les {E0 + E1 + E2} pièces assemblées en un carré de côté {L((r0, r2))} : un bloc de {E0} carrés d’aire x^2, {E1 // 2} rectangles en haut, "
      f"{E1 // 2} à droite et le petit carré dans le coin, d’où {Pl(E0, E1, E2)} = ({L((r0, r2))})^2"),
    U(f"Carré de côté {L(F0)} privé d’un carré de côté {L(F1)} dans un coin : les deux morceaux restants, recollés, forment un rectangle de côtés "
      f"{L(somme_f)} et {L(diff_f)}, d’où ({L(F0)})^2 - ({L(F1)})^2 = ({L(diff_f)})({L(somme_f)})"),
    U(f"Deux rectangles de même hauteur {L(G0)} : l’un de largeur {L(moins_g)}, d’aire {Pl(G0[0] ** 2, 0, -G0[1] ** 2)}, l’autre de largeur "
      f"{L(G1)} ; ensemble, ils forment un rectangle de largeur {L(tot_g)}, d’où G = ({L(G0)})({L(tot_g)})"),
    "tout regrouper dans un membre pour obtenir une équation de la forme … = 0, factoriser ce membre",
    U(f"Parabole d’équation y = x^2 et droites d’équations y = {q2[0]} et y = {q2[1]} : la droite y = {q2[0]} coupe la parabole en deux points, "
      f"d’abscisses -{coef_}√{rad2} et {coef_}√{rad2} ; la droite y = {q2[1]} ne la coupe pas"),
    U(f"Courbes d’équations y = ({L(k3)})({L(g3)}) et y = ({L(k3)})({L(d3)}) : elles se coupent en deux points, ({r3} ; 0) et ({s3} ; {vk * vg})"),
    U(f"Courbes d’équations y = ({L(a4)})^2 et y = ({L(b4)})^2 : elles se coupent en deux points, d’abscisses -{-r4.p}/{r4.q} et {s4}"),
    f"Segment [AB] de {AB_} cm et point M de [AB], avec AM = x ;",
    f"Le carré AMNP, de côté x, a pour aire x² ; le carré MBQR, de côté {AB_} − x, a pour aire ({AB_} − x)² ; donc S(x) = x² + ({AB_} − x)²",
    U(f"Tableau de multiplication de x - {al_} par lui-même : x^2, -{al_}x, -{al_}x et {al_ ** 2}, d’où (x - {al_})^2 = {Pl(1, -2 * al_, al_ ** 2)}, "
      f"puis {canon} = {P(S_)}"),
    f"Le point M au milieu de [AB] : AM = MB = {al_} cm, deux carrés de {al_ ** 2} cm² chacun, et S({al_}) = {al_ ** 2} + {al_ ** 2} = {be_} cm²",
    f"Courbe de la fonction S sur [0 ; {AB_}], de sommet ({al_} ; {be_}), et droite d’équation y = {AIRE_} : elles se coupent aux points "
    f"d’abscisses {s41} et {s42}",
    f"Les deux positions du point M : pour AM = {s41} cm, les carrés ont pour aires {s41 ** 2} cm² et {(AB_ - s41) ** 2} cm² ; pour AM = {s42} cm, "
    f"{s42 ** 2} cm² et {(AB_ - s42) ** 2} cm² ; dans les deux cas, {s41 ** 2} + {(AB_ - s41) ** 2} = {AIRE_}",
    "avec le carré de côté a + b découpé en quatre morceaux d’aires a², ab, ab et b²",
]
ok(E0 + E1 + E2 == 16 and E1 % 2 == 0, "pièces : seize, rectangles répartis en deux bandes")
for frag in ALTS:
    frag = frag.replace("lui−même", "lui-même")
    ok(frag in tous, f"texte d’image refait absent : « {frag[:90]}… »")
# FAQ : exemples relus avec leurs liens
FAQ_T = " ".join(rC for _, rC in INFO["faq"])
m_ = re.search(r"Une somme de deux carrés, comme x² \+ (\d+), ne se factorise pas", FAQ_T)
ok(m_ is not None and sp.sqrt(int(m_.group(1))).is_integer, "FAQ : x² + 16 est une somme de deux carrés")
ecrit("Parce qu’il manque le double produit 2ab.", "FAQ : double produit", FAQ_T)
m_ = re.search(r"\((\d+) \+ (\d+)\)² = (\d+)² = (\d+), alors que \1² \+ \2² = (\d+) \+ (\d+) = (\d+) ; l’écart \4 − \7 = (\d+) est bien "
               r"2 × \1 × \2\. Sur un carré de côté a \+ b découpé en quatre morceaux, ce sont les deux rectangles d’aire ab qui sont oubliés", FAQ_T)
ok(m_ is not None and int(m_.group(8)) == 2 * int(m_.group(1)) * int(m_.group(2)), "FAQ : écart = double produit")
m_ = re.search(r"Le test x = (\d+) ne distingue pas \(x \+ (\d+)\)² de x² \+ (\d+), qui valent (\d+) tous les deux", FAQ_T)
if m_:
    v_, c_f, d_f, w_ = map(int, m_.groups())
ok(m_ is not None and (v_ + c_f) ** 2 == v_ ** 2 + d_f == w_ and d_f == c_f ** 2 and c_f != 0, "FAQ : le test x = 0 ne distingue pas")

# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "seconde" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 5, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["seconde/utiliser-le-calcul-litteral"], "chapitre remplacé (redirection de l’ancienne page)")
ok(INFO["titreSeo"].lower().startswith("identités remarquables seconde") and "identités remarquables" in INFO["description"], "mots cherchés en tête")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", EXAMEN], "niveaux : Facile, Moyen, Moyen, Type bac")
ok(re.search(r"^## Exercice 4 : (?!Type|Sujet)[^\n]+\{Lycée\}$", CORPS, re.M) is not None, "titre de l’exercice type bac sans préfixe")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » sur une page de lycée")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
for f_ in figs:
    ok(len(f_["alt"]) >= 15, f"alt trop court : {f_['nom']}")
    png = ICI / "figures" / "images" / (f_["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p_.stem for p_ in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f_["nom"] for f_ in figs}, f"images en trop : {pngs - {f_['nom'] for f_ in figs}}")
for k, txt in EXOS.items():
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") >= 2, f"Ex{k} « {qq.splitlines()[0]} » : au moins deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|\\neq|<|>)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        ok(qq.index("[IMAGE_") < qq.index("::: resultat"), f"Ex{k} « {qq.splitlines()[0]} » : le schéma avant le résultat")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(not re.search(r"«[^»]*»", CORPS), "pas de guillemets dans les exercices (réservés aux valeurs fausses)")
for chemin in INFO["liees"]:
    page = FRONT / "contenu" / chemin / "formulaire.md"
    ok(page.exists(), f"page liée introuvable : {chemin}")
    if page.exists():
        brut_ = page.read_text(encoding="utf-8")
        retour = json.loads(brut_.split("\n---\n")[0].lstrip("-\n"))
        ok(f"exercices-corriges/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
        ok(f"/ressources-gratuites/exercices-corriges/{SLUG}/" in brut_.split("\n---\n", 1)[1], f"lien dans le texte absent : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok(all(f"/ressources-gratuites/{c_}/" in CORPS for c_ in INFO["liees"]), "chaque page liée citée dans le texte")
sans_code = re.sub(r"`[^`]*`", "", re.sub(FORMULE, "", CORPS, flags=re.S))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(not re.search(r"\d \d{3}\b", json.dumps(INFO, ensure_ascii=False)), "milliers séparés par une espace insécable")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
tout_f = formules(CORPS)
ok(len(tout_f) > 330, f"formules lues : {len(tout_f)}")
for f_ in tout_f:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant|iff|sqrt|varnothing|mathbb)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("(") == f_.count(")") and f_.count("{") == f_.count("}"), f"parenthèses ou accolades déséquilibrées : {f_[:50]}")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 30, f"calculs de la FAQ lus : {texte_stats}")
ok(vues_eq == set(EQ_TEXTE), f"équations de la FAQ : {vues_eq ^ set(EQ_TEXTE)}")
for ex_faq in ("(x + 9)² = x² + 18x + 81", "(x − 8)² = x² − 16x + 64", "(x + 11)(x − 11) = x² − 121", "25x² − 36 = (5x − 6)(5x + 6)",
               "16x² − 40x + 25 = (4x − 5)²", "2 × 4x × 5 = 40x", "(6 + 2)² = 8² = 64", "6² + 2² = 36 + 4 = 40", "64 − 40 = 24",
               "51² = (50 + 1)² = 2\u00a0500 + 100 + 1 = 2\u00a0601", "79² = (80 − 1)² = 6\u00a0400 − 160 + 1 = 6\u00a0241",
               "21 × 19 = (20 + 1)(20 − 1) = 400 − 1 = 399", "x = 4,5 ou x = −4,5", "x = 12", "(5x − 2)² = 3² = 9"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
ok(2 * 6 * 2 == 24 and 51 ** 2 == 2601 and 79 ** 2 == 6241 and 21 * 19 == 399, "FAQ : calculs")
for deja in ("(x + 9)", "(x - 8)", "(x + 11)", "(5x - 6)", "(4x - 5)", "x^2 + 16", "51^2", "79^2", "21 \\times 19", "(2x - 9)", "(x - 12)", "(5x - 2)"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# calculs : pas déjà dans les pages liées, ni dans le chapitre de Seconde de la plateforme
CHAPITRE = FRONT / "cours" / "format_v1" / "chantier" / "2nde" / "167_utiliser-le-calcul-litteral"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
autres += [(f"chapitre de Seconde : {n_}", (CHAPITRE / n_).read_text(encoding="utf-8"))
           for n_ in ("exercices.txt", "cours_213.txt", "fiche_135.txt", "quiz/quiz.py") if (CHAPITRE / n_).exists()]
ok(len(autres) >= 9, "chapitre de Seconde de la plateforme introuvable")
for chemin, autre in autres:
    for propre in ("(2x + 5)^2", "(5x - 3)^2", "(4x + 3)(4x - 3)", "98^2", "103 \\times 97", "(3x - 2)(x + 6)", "9x^2 + 6x + 1",
                   "(3x + 2)^2", "(2x + 3)(x + 2)", "(4x + 7)(3 - x)", "x^2 = 12", "(x + 1)(3x - 2)", "(x + 3)^2 = (2x - 1)^2",
                   "MBQR", "AMNP", "deux carrés construits", "2(x - 5)^2 + 50"):
        ok(propre not in autre, f"calcul déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['identites']} identités, {stats['nombres']} égalités entre nombres, {stats['evaluees']} égalités pour une valeur de x, "
      f"{stats['equations']} équations, {stats['equivalences']} équivalences, {stats['differents']} « ≠ », {stats['inegalites']} inégalités, "
      f"{stats['generales']} formules générales ; {fstats['pieces']} morceaux, {fstats['cotes']} cotes et {fstats['cases']} cases de tableaux à l’échelle ; "
      f"{texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
