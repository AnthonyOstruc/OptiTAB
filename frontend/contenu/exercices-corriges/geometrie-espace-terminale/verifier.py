# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de géométrie dans l’espace : Terminale ».

    python -X utf8 contenu/exercices-corriges/geometrie-espace-terminale/verifier.py

1. Chaque relation écrite dans la page (« = », « ≈ », « < », « > », « \\leqslant »,
   « \\neq ») est recalculée exactement avec sympy : racines carrées, fractions,
   coordonnées entre parenthèses comparées une à une. Une relation entre deux
   expressions littérales (t, s, k, a, b, c, d, x, y, z) doit être une identité
   vraie ; une équation (lettre d'un côté, nombre de l'autre) est vérifiée par
   la partie 2.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée avec
   sympy à partir d'elles seules (vecteurs, paramètres, systèmes, produits
   scalaires, équations de plans, projetés, distances, volume), puis les
   phrases d'étapes, de résultats, d'erreurs fréquentes et les textes des
   schémas sont refaits avec ces valeurs et cherchés dans la page.
3. Les schémas ont les données de la page et sont de vraies projections :
   chaque trait part de la projection calculée de ses points ; les parties
   cachées sont recalculées ici par une AUTRE méthode que figures.py (point du
   dessin dans le polygone projeté d'une face, profondeur interpolée par
   coordonnées barycentriques) ; deux points nommés ne sont jamais confondus
   sur le dessin, aucun ne tombe sur un trait qui ne passe pas par lui ; la
   coupe de l'exercice 2 est à l'échelle ; les schémas des énoncés ne donnent
   aucune réponse.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ; au
   lycée, le dernier exercice est « Type bac »), contextes jamais vus dans les
   pages liées ni dans les chapitres de Terminale de la plateforme.
"""
import json
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, rationalize, standard_transformations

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


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402


# ---------------------------------------------------------------- Écritures
def n_(x):
    """Nombre en LaTeX à la française : 2{,}5 ; -3 ; 0{,}625. Un nombre qui n'a pas d'écriture décimale (donnée
    modifiée) s'écrit \\dfrac{p}{q} ou ?…? : la phrase cherchée est alors absente de la page, l'erreur est signalée."""
    try:
        x = F(str(x)) if isinstance(x, sp.Basic) else F(x)
    except (ValueError, TypeError):
        return f"?{x}?"
    k = 0
    while (x * 10 ** k).denominator != 1:
        k += 1
        if k > 6:
            return ("-" if x < 0 else "") + rf"\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"
    s = f"{float(x):.{k}f}"
    return s.replace(".", "{,}")


def t_(x):
    """Nombre en texte simple : 2,5 ; −3."""
    return n_(x).replace("{,}", ",").replace("-", "−")


def co(P):
    return "(" + r"\,;".join(n_(v) for v in P) + ")"


def cot(P):
    return "(" + " ; ".join(t_(v) for v in P) + ")"


def lin(c0, c1, v):
    """c0 + c1·v écrit comme dans la page : 20 - t ; 5 + 2t ; -3 - 2t ; 4t ; 1{,}5."""
    c0, c1 = F(c0), F(c1)
    if c1 == 0:
        return n_(c0)
    terme = v if abs(c1) == 1 else f"{n_(abs(c1))}{v}"
    if c0 == 0:
        return ("-" if c1 < 0 else "") + terme
    return f"{n_(c0)} {'-' if c1 < 0 else '+'} {terme}"


def sub(P, Q):
    return tuple(F(a) - F(b) for a, b in zip(P, Q))


def add(P, Q):
    return tuple(F(a) + F(b) for a, b in zip(P, Q))


def mul(k, P):
    return tuple(F(k) * F(a) for a in P)


def dot(P, Q):
    r = sp.sympify(sum(sp.sympify(a) * sp.sympify(b) for a, b in zip(P, Q)))
    return F(str(r)) if r.is_Rational else r


def colineaires(u, v):
    return all(u[i] * v[j] - u[j] * v[i] == 0 for i in range(3) for j in range(3))


def norme(u):
    return sp.sqrt(sp.Rational(dot(u, u)))


def r_(x, k):
    return F(round(float(x) * 10 ** k)) / 10 ** k


def ecrit(fragment, quoi):
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")


# ---------------------------------------------------------------- Découpage de la page
parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
EX = {int(parties[i]): parties[i + 1] for i in range(1, len(parties), 2)}
ok(sorted(EX) == [1, 2, 3, 4], "4 exercices")
EN = {k: v.split("[CORRECTION]")[0] for k, v in EX.items()}
CO = {k: v.split("[CORRECTION]")[1] for k, v in EX.items()}


def questions(k):
    return {int(m.group(1)): m.group(2) for m in re.finditer(r"^#### Question (\d+) :(.*?)(?=^#### Question|\[FIN_CORRECTION\])", CO[k], re.M | re.S)}


Q = {k: questions(k) for k in EX}
NB = r"-?\d+(?:\{,\}\d+)?"


def nb(s):
    return F(s.replace("{,}", "."))


def point(nom, texte, quoi):
    m = re.search(rf"\${re.escape(nom)}\(({NB})\\,;({NB})\\,;({NB})\)\$", texte)
    ok(m is not None, f"donnée illisible : {quoi} {nom}")
    return tuple(nb(g) for g in m.groups()) if m else (F(-999),) * 3


def vecteur(latex, texte, quoi):
    m = re.search(rf"\${re.escape(latex)}\\,\(({NB})\\,;({NB})\\,;({NB})\)\$", texte)
    ok(m is not None, f"donnée illisible : {quoi}")
    return tuple(nb(g) for g in m.groups()) if m else (F(-999),) * 3


def nombre(motif, texte, quoi):
    m = re.search(motif, texte)
    ok(m is not None, f"donnée illisible : {quoi}")
    return nb(m.group(1)) if m else F(-999)


# ---------------------------------------------------------------- Données lues dans les énoncés
P1 = {c: point(c, EN[1], "Ex1") for c in "OABCDEFGKL"}
M1, S1_ = point("M", EN[1], "Ex1 lampe"), point("S", EN[1], "Ex1 câble")
N1, PG = point("N", EN[1], "Ex1 panneau"), point("P", EN[1], "Ex1 girouette")
P2 = {c: point(c, EN[2], "Ex2") for c in "ABCT"}
LAMPE = nombre(rf"Un lampadaire de \$({NB})\$ m de haut", EN[2], "Ex2 lampadaire")
N2X = nombre(rf"\\vec\{{n\}}\\,\(({NB})\\,;b\\,;c\)", EN[2], "Ex2 vecteur n(4 ; b ; c)")
m_ = re.search(r"plan \$\\mathcal\{P\}\$ d’équation \$([^$]+) = 0\$", EN[3])
ok(m_ is not None, "donnée illisible : Ex3 équation de la piste")
X_, Y_, Z_ = sp.symbols("x y z")


def poly(latex):
    s = latex.replace("{,}", ".").replace("\\times", "*")
    return parse_expr(s, local_dict={"x": X_, "y": Y_, "z": Z_}, transformations=standard_transformations + (implicit_multiplication_application,))


PISTE = sp.Poly(poly(m_.group(1)), X_, Y_, Z_) if m_ else None
N3 = tuple(F(str(PISTE.coeff_monomial(v))) for v in (X_, Y_, Z_)) if PISTE else (0, 0, 0)
D3_ = F(str(PISTE.coeff_monomial(1))) if PISTE else F(0)
D3 = point("D", EN[3], "Ex3 drone")
U3 = vecteur(r"\vec{u}", EN[3], "Ex3 vecteur u")
W3 = vecteur(r"\vec{w}", EN[3], "Ex3 vecteur w")
P4 = {c: point(c, EN[4], "Ex4") for c in "ABCD"}
N4 = vecteur(r"\vec{n}", EN[4], "Ex4 vecteur n")
RHO = nombre(rf"masse volumique de \$({NB})\$ kg/L", EN[4], "Ex4 résine")

# les figures utilisent les mêmes données
ok({c: tuple(F(v) for v in p) for c, p in FIG.EX1.items()} == P1, "figures ≠ énoncé (Ex1 : sommets)")
ok(tuple(map(F, FIG.EX1_M)) == M1 and tuple(map(F, FIG.EX1_S)) == S1_ and tuple(map(F, FIG.EX1_N)) == N1 and tuple(map(F, FIG.EX1_P)) == PG,
   "figures ≠ énoncé (Ex1 : M, S, N, P)")
ok({c: tuple(map(F, p)) for c, p in FIG.EX2.items()} == {c: P2[c] for c in "ABC"} and tuple(map(F, FIG.EX2_T)) == P2["T"]
   and F(FIG.EX2_LAMPE) == LAMPE and F(FIG.EX2_N1) == N2X, "figures ≠ énoncé (Ex2)")
ok(tuple(map(F, FIG.EX3_PLAN)) == N3 + (D3_,) and tuple(map(F, FIG.EX3_D)) == D3 and tuple(map(F, FIG.EX3_U)) == U3 and tuple(map(F, FIG.EX3_W)) == W3,
   "figures ≠ énoncé (Ex3)")
ok({c: tuple(map(F, p)) for c, p in FIG.EX4.items()} == P4 and tuple(map(F, FIG.EX4_N)) == N4 and F(FIG.EX4_RHO) == RHO, "figures ≠ énoncé (Ex4)")

# ---------------------------------------------------------------- 1. Chaque relation
OPS = r"(=|<|>|\\leqslant|\\geqslant|\\leq|\\geq|\\neq|\\approx)"
UNITES = r"\\text\{\s*(?:cm|dm|mm|m|L|kg)\s*\}(?:\^\{?[23]\}?)?"
SYMB = {c: sp.Symbol(c) for c in "tskabcdxyz"}
stats = {"egalites": 0, "arrondis": 0, "comparaisons": 0, "identites": 0, "equations": 0, "litteral": 0, "illisibles": 0,
         "equations_vues": 0, "nommees": 0, "definitions": 0, "points": 0}


def accolade(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def commandes(s):
    """\\dfrac{a}{b} → ((a)/(b)) ; \\sqrt{a} → sqrt((a)), multiplication implicite comprise."""
    for nom in ("\\dfrac", "\\tfrac", "\\frac"):
        while nom in s:
            i = s.index(nom)
            j = i + len(nom)
            if j >= len(s) or s[j] != "{":
                return None
            f1 = accolade(s, j)
            if f1 + 1 >= len(s) or s[f1 + 1] != "{":
                return None
            f2 = accolade(s, f1 + 1)
            s = s[:i] + f"(({s[j + 1:f1]})/({s[f1 + 2:f2]}))" + s[f2 + 1:]
    while "\\sqrt{" in s:
        i = s.index("\\sqrt{")
        f1 = accolade(s, i + 5)
        avant = "*" if i > 0 and (s[i - 1].isdigit() or s[i - 1] == ")") else ""
        s = s[:i] + f"{avant}RAC(({s[i + 6:f1]}))" + s[f1 + 1:]
    return s


def valeur(s):
    """Valeur exacte (sympy) d'une expression numérique LaTeX, ou d'un triplet (a ; b ; c) ; None sinon."""
    s = re.sub(UNITES, "", s).replace("^\\circ", "").replace("\\left", "").replace("\\right", "").strip()
    if not s:
        return None
    m = re.fullmatch(r"\((.+)\)", s)
    if m and "\\,;" in m.group(1):
        morceaux = m.group(1).split("\\,;")
        vals = [valeur(x) for x in morceaux]
        return None if None in vals or any(isinstance(v, tuple) for v in vals) else tuple(vals)
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\,", " ").replace("\\ ", " ")
    s = commandes(s)
    if s is None:
        return None
    if re.search(r"[A-Za-z\\_'\[\];:]", s.replace("RAC", "")):
        return None
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    s = re.sub(r"(\d)\s*\(", r"\1*(", s)
    s = re.sub(r"(\d+\.\d+|\d+)", r"R('\1')", s)
    try:
        v = eval(s, {"R": sp.Rational, "RAC": sp.sqrt, "__builtins__": {}})
    except Exception:
        return None
    return sp.nsimplify(v) if not isinstance(v, sp.Basic) else v


def litteral(s):
    """Expression polynomiale en t, s, k, a, b, c, d, x, y, z (sympy), ou None."""
    s = re.sub(UNITES, "", s).strip()
    if not s or re.search(r"\\(?!times\b)[A-Za-z]+|[A-Z'_\[\];:]", s):
        return None
    s = s.replace("{,}", ".").replace("\\times", "*")
    if re.search(r"[a-z]{2}", s) or re.search(r"[^tskabcdxyz0-9.+\-*/() ^{}]", s):
        return None
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    try:
        return parse_expr(s, local_dict=SYMB, transformations=standard_transformations + (implicit_multiplication_application, rationalize))
    except Exception:
        return None


def enonces(txt):
    res = []
    for bloc in re.findall(r"\$\$(.+?)\$\$", txt, re.S):
        bloc = re.sub(r"\\(begin|end)\{(aligned|cases)\}", " ", bloc)
        bloc = re.sub(r"\\quad \([a-z] \\in \\mathbb\{R\}\)", " ", bloc)
        bloc = re.sub(r"^\s*(?:d|\\Delta) :", " ", bloc)
        courant = None
        for ligne in bloc.split("\\\\"):
            ligne = " ".join(ligne.split())
            if not ligne:
                continue
            suite = ligne.startswith("&")
            ligne = ligne.replace("&", " ").replace("\\quad", " ").replace("{}", " ")
            if suite and courant is not None:
                courant += " " + ligne
            else:
                if courant is not None:
                    res.append(courant)
                courant = ligne
        if courant is not None:
            res.append(courant)
    res += re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))
    return [" ".join(r.split()) for r in res]


def decimales(ecrit_):
    m = re.fullmatch(r"-?\d+(?:\{,\}(\d+))?", re.sub(UNITES, "", ecrit_).replace("^\\circ", "").strip())
    return None if m is None else len(m.group(1) or "")


def egal(a, b):
    if isinstance(a, tuple) or isinstance(b, tuple):
        return isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(sp.simplify(x - y) == 0 for x, y in zip(a, b))
    return sp.simplify(a - b) == 0


def relations(brut, ou, partie):
    """partie = (exercice, question, "" ou "E" pour l'encadré Erreur fréquente) : donne les valeurs attendues (partie 2 bis)."""
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [valeur(m) for m in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        ga, gb = membres[i].strip(), membres[i + 1].strip()
        if not re.sub(UNITES, "", ga).strip() or not re.sub(UNITES, "", gb).strip():
            continue
        if a is None or b is None:
            la, lb = litteral(ga), litteral(gb)
            if la is None or lb is None:
                if re.search(r"[A-Za-z]", re.sub(r"\\[A-Za-z]+", "", re.sub(UNITES, "", ga + gb))):
                    stats["litteral"] += 1
                    nommee(ga, gb, op, partie, ou, brut)
                else:
                    stats["illisibles"] += 1
                    ok(False, f"{ou} : relation illisible « {brut} »")
                continue
            if op != "=":
                stats["litteral"] += 1
                continue
            libres_a, libres_b = la.free_symbols, lb.free_symbols
            if not libres_a or not libres_b or isinstance(la, sp.Symbol) or isinstance(lb, sp.Symbol):
                stats["equations"] += 1
                equation(la, lb, partie, ou, brut)
                continue
            stats["identites"] += 1
            ok(sp.expand(la - lb) == 0, f"{ou} : identité fausse « {ga} = {gb} »")
            continue
        if op == "\\approx":
            k = decimales(gb)
            ok(k is not None and not isinstance(a, tuple), f"{ou} : arrondi illisible « {brut} »")
            if k is None or isinstance(a, tuple):
                continue
            stats["arrondis"] += 1
            ok(abs(float(a) - float(b)) <= 0.5 * 10 ** -k + 1e-12, f"{ou} : arrondi faux « {brut} » ({float(a)})")
        elif op == "=":
            stats["egalites"] += 1
            ok(egal(a, b), f"{ou} : égalité fausse « {brut} »")
        else:
            if isinstance(a, tuple) or isinstance(b, tuple):
                ok(op == "\\neq", f"{ou} : comparaison de triplets « {brut} »")
                stats["comparaisons"] += 1
                ok(not egal(a, b), f"{ou} : « {brut} » faux")
                continue
            fa, fb = float(a), float(b)
            stats["comparaisons"] += 1
            ok({"<": fa < fb, ">": fa > fb, "\\leqslant": fa <= fb, "\\geqslant": fa >= fb, "\\leq": fa <= fb, "\\geq": fa >= fb,
                "\\neq": fa != fb}[op], f"{ou} : comparaison fausse « {brut} »")


# calculs écrits en texte simple (FAQ, textes des images) : « 1/3 × 4,5 × 4 = 6 »
texte_stats = {"FAQ": 0, "images": 0}
NT = r"\d+(?:,\d+)?"
TERME = rf"(?:{NT}(?:/{NT})?)"
EXPR = rf"{TERME}(?: [×÷+−] {TERME})*"


def calcul_texte(e):
    e = e.replace(",", ".").replace("×", "*").replace("÷", "/").replace("−", "-")
    e = re.sub(r"(\d+\.\d+|\d+)", r"R('\1')", e)
    return eval(e, {"R": sp.Rational, "__builtins__": {}})


def relations_texte(txt, ou, cle):
    for m in re.finditer(rf"(?<![\d,(;])(?<![×÷+−] )(?<!− ){EXPR}(?: = {EXPR})+(?![\d,]\d)(?! [×÷+−] )(?! ;)", txt):
        membres = m.group(0).split(" = ")
        vals = [calcul_texte(x) for x in membres]
        for i in range(len(vals) - 1):
            texte_stats[cle] += 1
            ok(sp.simplify(vals[i] - vals[i + 1]) == 0, f"{ou} : calcul faux « {m.group(0)} »")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée depuis l'énoncé
t, s_, k_, a_, b_, c_, d_ = sp.symbols("t s k a b c d")


def resoudre(eq, v):
    sol = sp.solve(eq, v)
    ok(len(sol) == 1, f"équation sans solution unique : {eq}")
    return F(str(sol[0])) if sol else F(-999)


# Exercice 1 : la charpente
DE, KL, DK, OG = sub(P1["E"], P1["D"]), sub(P1["L"], P1["K"]), sub(P1["K"], P1["D"]), sub(P1["G"], P1["O"])
ok(DE == KL, "Ex1 : DE = KL (parallélogramme DELK)")
ok(not colineaires(DE, sub(P1["K"], P1["D"])), "Ex1 : D, E, K non alignés")
q = Q[1]
for frag in (rf"$\overrightarrow{{DE}}\,{co(DE)}$", rf"$\overrightarrow{{KL}}\,{co(KL)}$",
             rf"$\overrightarrow{{DE}}\,({n_(P1['E'][0])} - {n_(P1['D'][0])}\,;{n_(P1['E'][1])} - {n_(P1['D'][1])}\,;{n_(P1['E'][2])} - {n_(P1['D'][2])})$",
             rf"$\overrightarrow{{KL}}\,({n_(P1['L'][0])} - {n_(P1['K'][0])}\,;{n_(P1['L'][1])} - {n_(P1['K'][1])}\,;{n_(P1['L'][2])} - {n_(P1['K'][2])})$",
             rf"$({n_(P1['K'][0])} - {n_(P1['L'][0])}\,;{n_(P1['K'][1])} - {n_(P1['L'][1])}\,;{n_(P1['K'][2])} - {n_(P1['L'][2])}) = {co(mul(-1, KL))}$"):
    ok(frag in q[1], f"Ex1 Q1 : « {frag} »")
# (KL) : K + t·KL ; M et S
ok(KL[1] == KL[2] == 0 and KL[0] != 0, "Ex1 : (KL) parallèle à l'axe des abscisses (forme de la page)")
tM, tS = (M1[0] - P1["K"][0]) / KL[0], (S1_[0] - P1["K"][0]) / KL[0]
ok(M1[1:] == P1["K"][1:] and S1_[1:] == P1["K"][1:], "Ex1 : M et S ont y et z du faîtage")
ok(0 <= tM <= 1 and tS > 1, "Ex1 : M sur [KL], S hors de [KL]")
reps = rf"\begin{{cases}} x = {lin(P1['K'][0], KL[0], 't')} \\ y = {lin(P1['K'][1], KL[1], 't')} \\ z = {lin(P1['K'][2], KL[2], 't')} \end{{cases}}"
for frag in (reps, rf"${n_(KL[0])}t = {n_(M1[0])}$ donne $t = {n_(tM)}$", rf"$0 \leqslant {n_(tM)} \leqslant 1$",
             rf"${n_(KL[0])}t = {n_(S1_[0])}$ donne $t = {n_(tS)}$", rf"${n_(tS)} > 1$", rf"($t = {n_(tM)}$)", rf"($t = {n_(tS)}$)"):
    ok(frag in q[2], f"Ex1 Q2 : « {frag} »")
mQ = re.search(rf"\$Q\(({NB})\\,;({NB})\\,;({NB})\)\$", q[2])
ok(mQ is not None, "Ex1 Q2 : point Q de l’erreur fréquente")
QQ = tuple(nb(v) for v in mQ.groups()) if mQ else (F(-999),) * 3
ok(QQ[2] == P1["K"][2] and QQ[1] != P1["K"][1], "Ex1 Q2 : Q a la bonne cote et une mauvaise ordonnée")
ok(rf"${n_(KL[0])}t = {n_(QQ[0])}$ donne $t = {n_(QQ[0] / KL[0])}$" in q[2] and rf"${n_(QQ[1])} \neq {n_(P1['K'][1])}$" in q[2], "Ex1 Q2 : erreur fréquente")


# N et P dans (DEK) : DX = a DE + b DK
def decompose(X):
    DX = sub(X, P1["D"])
    sol = sp.solve([sp.Eq(a_ * DE[i] + b_ * DK[i], DX[i]) for i in range(3)], [a_, b_], dict=True)
    return DX, sol


DN, solN = decompose(N1)
DP, solP = decompose(PG)
ok(len(solN) == 1 and len(solP) == 0, "Ex1 : N dans (DEK), P hors de (DEK)")
aN, bN = (F(str(solN[0][a_])), F(str(solN[0][b_]))) if solN else (F(0), F(0))
ok(0 <= aN <= 1 and 0 <= bN <= 1, "Ex1 : N sur le versant (parallélogramme DELK)")
ok(DE[1] == DE[2] == 0 and DK[0] == 0, "Ex1 : forme du système de la page")
aP, bP = DP[0] / DE[0], DP[1] / DK[1]
ok(bP * DK[2] != DP[2], "Ex1 : P, troisième équation fausse")
ok(PG[2] > P1["D"][2] + (PG[1] / DK[1]) * DK[2], "Ex1 : P au-dessus du plan")
for frag in (rf"$\overrightarrow{{DE}}\,{co(DE)}$ et $\overrightarrow{{DK}}\,{co(DK)}$", rf"$\overrightarrow{{DN}}\,{co(DN)}$", rf"$\overrightarrow{{DP}}\,{co(DP)}$",
             rf"\begin{{cases}} {n_(DE[0])}a = {n_(DN[0])} \\ {n_(DK[1])}b = {n_(DN[1])} \\ b = {n_(DN[2])} \end{{cases}}",
             rf"\begin{{cases}} {n_(DE[0])}a = {n_(DP[0])} \\ {n_(DK[1])}b = {n_(DP[1])} \\ b = {n_(DP[2])} \end{{cases}}",
             rf"$a = \dfrac{{{aN.numerator}}}{{{aN.denominator}}}$", rf"$b = \dfrac{{{n_(DN[1])}}}{{{n_(DK[1])}}} = {n_(bN)}$",
             rf"$\overrightarrow{{DN}} = \dfrac{{{aN.numerator}}}{{{aN.denominator}}}\,\overrightarrow{{DE}} + \dfrac{{{bN.numerator}}}{{{bN.denominator}}}\,\overrightarrow{{DK}}$",
             rf"$a = {n_(aP)}$ et $b = \dfrac{{{n_(DP[1])}}}{{{n_(DK[1])}}} = {n_(bP)}$", rf"$b = {n_(DP[2])}$",
             rf"${n_(bP)} \times {n_(DK[2])} = {n_(bP * DK[2])} \neq {n_(DP[2])}$"):
    ok(frag in q[3], f"Ex1 Q3 : « {frag} »")
# (OG) // (DK) ; (OG) et (KL) non coplanaires
ok(colineaires(OG, DK) and OG == mul(2, DK), "Ex1 : OG = 2 DK")
ok(not colineaires(OG, KL), "Ex1 : OG et KL non colinéaires")
sol = sp.solve([sp.Eq(P1["O"][i] + s_ * OG[i], P1["K"][i] + t * KL[i]) for i in range(3)], [s_, t], dict=True)
ok(sol == [], "Ex1 : (OG) et (KL) sans point commun")
sY = (P1["K"][1] - P1["O"][1]) / OG[1]
for frag in (rf"$\overrightarrow{{OG}}\,{co(OG)}$ et $\overrightarrow{{DK}}\,{co(DK)}$", r"$\overrightarrow{OG} = 2\,\overrightarrow{DK}$",
             rf"$\overrightarrow{{OG}}\,{co(OG)}$ et $\overrightarrow{{KL}}\,{co(KL)}$", rf"${n_(KL[0])} = k \times 0$",
             rf"$x = 0$, $y = {lin(0, OG[1], 's')}$, $z = {lin(0, OG[2], 's')}$",
             rf"\begin{{cases}} 0 = {n_(KL[0])}t \\ {n_(OG[1])}s = {n_(P1['K'][1])} \\ {n_(OG[2])}s = {n_(P1['K'][2])} \end{{cases}}",
             rf"$s = {n_(sY)}$", rf"${n_(OG[2])} \times {n_(sY)} = {n_(OG[2] * sY)} \neq {n_(P1['K'][2])}$"):
    ok(frag in q[4], f"Ex1 Q4 : « {frag} »")
OA = sub(P1["A"], P1["O"])
ok(not colineaires(OG, OA) and rf"${co(OG)}$ et ${co(OA)}$" in q[4], "Ex1 Q4 : erreur fréquente (OG) et (OA)")

# Exercice 2 : la voile
A2, B2, C2, T2 = P2["A"], P2["B"], P2["C"], P2["T"]
AB2, AC2 = sub(B2, A2), sub(C2, A2)
PS2 = dot(AB2, AC2)
ANG2 = math.degrees(math.acos(float(PS2) / math.sqrt(float(dot(AB2, AB2) * dot(AC2, AC2)))))
q = Q[2]
for frag in (rf"$\overrightarrow{{AB}}\,{co(AB2)}$ et $\overrightarrow{{AC}}\,{co(AC2)}$",
             rf"$AB = \sqrt{{{n_(AB2[0])}^2 + {n_(AB2[1])}^2 + ({n_(AB2[2])})^2}} = \sqrt{{{n_(dot(AB2, AB2))}}}$",
             rf"$AC = \sqrt{{{n_(AC2[0])}^2 + {n_(AC2[1])}^2 + ({n_(AC2[2])})^2}} = \sqrt{{{n_(dot(AC2, AC2))}}}$",
             rf"\dfrac{{{n_(PS2)}}}{{\sqrt{{{n_(dot(AB2, AB2))}}} \times \sqrt{{{n_(dot(AC2, AC2))}}}}} = \dfrac{{{n_(PS2)}}}{{\sqrt{{{n_(dot(AB2, AB2) * dot(AC2, AC2))}}}}}",
             rf"$\widehat{{BAC}} \approx {n_(r_(ANG2, 1))}^\circ$", rf"$\overrightarrow{{AB}} \cdot \overrightarrow{{AC}} = {n_(PS2)}$",
             rf"$zz' = ({n_(AB2[2])}) \times ({n_(AC2[2])}) = {n_(AB2[2] * AC2[2])}$"):
    ok(frag in q[1], f"Ex2 Q1 : « {frag} »")
ok(PS2 != 0 and AB2[0] * AC2[0] + AB2[1] * AC2[1] == 0, "Ex2 Q1 : le calcul « dans le plan » donne bien 0 (erreur fréquente)")
sol = sp.solve([N2X * AB2[0] + b_ * AB2[1] + c_ * AB2[2], N2X * AC2[0] + b_ * AC2[1] + c_ * AC2[2]], [b_, c_], dict=True)
ok(len(sol) == 1, "Ex2 Q2 : b et c uniques")
N2 = (N2X, F(str(sol[0][b_])), F(str(sol[0][c_]))) if sol else (0, 0, 0)
ok(dot(N2, AB2) == 0 and dot(N2, AC2) == 0, "Ex2 : n normal")
for frag in (rf"$c = {n_(N2[2])}$", rf"$b = {n_(N2[1])}$", rf"$\vec{{n}}\,{co(N2)}$", rf"$b = {n_(N2[1])}$ et $c = {n_(N2[2])}$"):
    ok(frag in q[2] or frag in q[3], f"Ex2 Q2 : « {frag} »")
FAUX2 = (N2X, 0, N2[2])
ok(dot(FAUX2, AB2) == 0 and dot(FAUX2, AC2) != 0 and rf"${co(FAUX2)}$" in q[2] and rf"= {n_(dot(FAUX2, AC2))}$" in q[2], "Ex2 Q2 : erreur fréquente")
D2 = -dot(N2, A2)
EQ2 = rf"{n_(N2[0])}x + {n_(N2[1])}y + {n_(N2[2])}z - {n_(-D2)} = 0"
ok(D2 < 0, "Ex2 : forme « - d » de l’équation")
for frag in (rf"${EQ2}$", rf"$d = {n_(D2)}$", rf"${n_(N2[2])} \times {n_(A2[2])} + {n_(-D2)} = {n_(N2[2] * A2[2] - D2)}$"):
    ok(frag in q[3], f"Ex2 Q3 : « {frag} »")
for X in (A2, B2, C2):
    ok(dot(N2, X) + D2 == 0, f"Ex2 : {X} dans le plan")
ok(EQ2 in INFO["figures"][8]["alt"].replace("−", "-") and rf"${EQ2}$" in FIG.FIGURES["equation-cartesienne-du-plan-4x-5y-20z-60"], "Ex2 Q3 : équation dans le schéma et son texte")
zR = resoudre(sp.Eq(N2[0] * T2[0] + N2[1] * T2[1] + N2[2] * sp.Symbol("z") + D2, 0), sp.Symbol("z"))
ok(T2[0] >= 0 and T2[1] >= 0 and T2[0] / B2[0] + T2[1] / C2[1] <= 1, "Ex2 : T sous la voile")
for frag in (rf"${n_(N2[0])} \times {n_(T2[0])} + {n_(N2[1])} \times {n_(T2[1])} + {n_(N2[2])}z - {n_(-D2)} = 0$",
             rf"${n_(N2[2])}z - {n_(-D2 - N2[0] * T2[0] - N2[1] * T2[1])} = 0$", rf"$({n_(T2[0])}\,;{n_(T2[1])}\,;{n_(zR)})$",
             rf"${n_(zR)} - {n_(LAMPE)} = {n_(zR - LAMPE)}$", rf"marge de ${n_(zR - LAMPE)}$ m, soit ${n_((zR - LAMPE) * 100)}$ cm"):
    ok(frag in q[4], f"Ex2 Q4 : « {frag} »")
ok(zR > LAMPE and min(B2[2], C2[2]) < LAMPE, "Ex2 Q4 : la voile passe, l’erreur fréquente (hauteur d’attache) conclurait l’inverse")

# Exercice 3 : le drone
q = Q[3]
N3_ = N3
eqP = lambda X: N3_[0] * X[0] + N3_[1] * X[1] + N3_[2] * X[2] + D3_  # noqa: E731
zV = resoudre(sp.Eq(N3_[0] * D3[0] + N3_[1] * D3[1] + N3_[2] * sp.Symbol("z") + D3_, 0), sp.Symbol("z"))
V3 = (D3[0], D3[1], zV)
ok(tuple(map(F, FIG.EX3_V)) == V3, "figures ≠ calcul (Ex3 : point V)")
for frag in (rf"$\vec{{n}}\,{co(N3_)}$", rf"$V{co(V3)}$", rf"$DV = {n_(D3[2])} - {n_(zV)} = {n_(D3[2] - zV)}$ m",
             rf"$-{n_(D3[0])} + {n_(N3_[2])} \times {n_(zV)} - {n_(-D3_)} = 0$"):
    ok(frag in q[1], f"Ex3 Q1 : « {frag} »")
FAUX3 = (N3_[0], N3_[2], D3_)
W0 = (0, 0, -D3_ / N3_[2])
ok(eqP(W0) == 0 and eqP(V3) == 0 and rf"${co(sub(V3, W0))}$" in q[1] and rf"${co(W0)}$" in q[1]
   and rf"= {n_(dot(FAUX3, sub(V3, W0)))}$" in q[1] and dot(N3_, sub(V3, W0)) == 0, "Ex3 Q1 : erreur fréquente (faux vecteur normal)")
tI = resoudre(sp.Eq(eqP(tuple(D3[i] + t * U3[i] for i in range(3))), 0), t)
I3 = add(D3, mul(tI, U3))
DI = abs(tI) * norme(U3)
ok(eqP(I3) == 0, "Ex3 : I sur la piste")
cst = sp.expand(eqP(tuple(D3[i] + t * U3[i] for i in range(3))))
for frag in (rf"\begin{{cases}} x = {lin(D3[0], U3[0], 't')} \\ y = {lin(D3[1], U3[1], 't')} \\ z = {lin(D3[2], U3[2], 't')} \end{{cases}}",
             rf"${n_(cst.coeff(t, 0))} - {n_(-cst.coeff(t, 1))}t = 0$ et $t = {n_(tI)}$", rf"$I{co(I3)}$",
             rf"$I({n_(D3[0])} - {n_(-tI * U3[0])}\,;{n_(D3[1])}\,;{n_(D3[2])} - {n_(-tI * U3[2])})$",
             rf"$\overrightarrow{{DI}} = {n_(tI)}\,\vec{{u}}$", rf"$DI = {n_(tI)}\sqrt{{{n_(dot(U3, U3))}}} \approx {n_(r_(DI, 1))}$ m"):
    ok(frag in q[2], f"Ex3 Q2 : « {frag} »")
# erreur fréquente : signe oublié devant -(20 - t)
faux = sp.expand(-D3[0] - t * (-U3[0]) * 1 + N3_[2] * (D3[2] + t * U3[2]) + D3_)  # -20 - t + 70 - 4t - 20
tF = resoudre(sp.Eq(faux, 0), t)
PF = add(D3, mul(tF, U3))
ok(rf"$t = {n_(tF)}$" in q[2] and rf"${co(PF)}$" in q[2] and rf"= {n_(eqP(PF))}$" in q[2] and eqP(PF) != 0, "Ex3 Q2 : erreur fréquente")
kH = resoudre(sp.Eq(eqP(tuple(D3[i] + k_ * N3_[i] for i in range(3))), 0), k_)
H3 = add(D3, mul(kH, N3_))
DH3 = abs(kH) * norme(N3_)
ok(eqP(H3) == 0, "Ex3 : H sur la piste")
cstH = sp.expand(eqP(tuple(D3[i] + k_ * N3_[i] for i in range(3))))
for frag in (rf"$H({lin(D3[0], N3_[0], 'k')}\,;{lin(D3[1], N3_[1], 'k')}\,;{lin(D3[2], N3_[2], 'k')})$",
             rf"${n_(cstH.coeff(k_, 0))} + {n_(cstH.coeff(k_, 1))}k = 0$", rf"$k = {n_(kH)}$", rf"$H{co(H3)}$",
             rf"$\overrightarrow{{DH}} = {n_(kH)}\,\vec{{n}}$", rf"${co(mul(kH, N3_))}$", rf"= 6\sqrt{{5}} \approx {n_(r_(DH3, 1))}",
             rf"\approx {n_(r_(DH3, 1))} < {n_(D3[2] - zV)}$"):
    ok(frag in q[3], f"Ex3 Q3 : « {frag} »")
ok(sp.simplify(DH3 - 6 * sp.sqrt(5)) == 0 and DH3 < D3[2] - zV, "Ex3 : DH = 6√5 < DV")
VH = sub(H3, V3)
ok(eqP(add(V3, VH)) == 0 and rf"$\overrightarrow{{VH}}\,{co(VH)}$" in q[3] and rf"= {n_(dot(sub(V3, D3), VH))}$" in q[3], "Ex3 Q3 : erreur fréquente (DV non perpendiculaire)")
# d' : parallèle à la piste, sans point commun, distance constante
ok(dot(N3_, W3) == 0 and eqP(D3) != 0, "Ex3 : d′ parallèle à la piste et strictement")
cstW = sp.expand(eqP(tuple(D3[i] + s_ * W3[i] for i in range(3))))
ok(cstW.free_symbols == set() and cstW == eqP(D3), "Ex3 : la constante ne dépend pas de s")
for frag in (rf"&= ({n_(N3_[0])}) \times ({n_(W3[0])}) + {n_(N3_[1])} \times {n_(W3[1])} + {n_(N3_[2])} \times ({n_(W3[2])}) \\",
             rf"$x = {lin(D3[0], W3[0], 's')}$, $y = {lin(D3[1], W3[1], 's')}$, $z = {lin(D3[2], W3[2], 's')}$",
             rf"$-({lin(D3[0], W3[0], 's')}) + {n_(N3_[2])}({lin(D3[2], W3[2], 's')}) - {n_(-D3_)} = {n_(cstW)}$", rf"${n_(cstW)} \neq 0$",
             r"$MM' = HD = 6\sqrt{5}$", rf"$6\sqrt{{5}} \approx {n_(r_(DH3, 1))}$ m de la piste"):
    ok(frag in q[4], f"Ex3 Q4 : « {frag} »")
VFAUX = mul(-1, N3_)
ok(colineaires(VFAUX, N3_) and rf"${co(VFAUX)}$" in q[4] and rf"= {n_(dot(N3_, VFAUX))} \neq 0$" in q[4], "Ex3 Q4 : erreur fréquente")
ok(sp.expand(-(20 - 2 * s_) + 2 * (35 - s_) - 20) == cstW and N3_ == (-1, 0, 2) and D3_ == -20, "Ex3 Q4 : expression développée de la page")

# Exercice 4 : la sculpture
A4, B4, C4, DD4 = P4["A"], P4["B"], P4["C"], P4["D"]
AB4, AC4 = sub(B4, A4), sub(C4, A4)
q = Q[4]
ok(dot(AB4, AC4) == 0, "Ex4 : rectangle en A")
LAB, LAC = norme(AB4), norme(AC4)
AIRE = LAB * LAC / 2
ok(AIRE == 6 and LAB == 2 * sp.sqrt(2) and LAC == 3 * sp.sqrt(2), "Ex4 : longueurs et aire")
for frag in (rf"$\overrightarrow{{AB}}\,{co(AB4)}$ et $\overrightarrow{{AC}}\,{co(AC4)}$", r"$AB = \sqrt{2^2 + 2^2 + 0^2} = \sqrt{8} = 2\sqrt{2}$",
             r"AC &= \sqrt{(-1)^2 + 1^2 + 4^2} \\", r"&= \sqrt{18} = 3\sqrt{2}", rf"son aire vaut ${n_(AIRE)}$ dm²"):
    ok(frag in q[1], f"Ex4 Q1 : « {frag} »")
ok(dot(N4, AB4) == 0 and dot(N4, AC4) == 0, "Ex4 : n normal")
D4_ = -dot(N4, A4)
EQ4 = rf"2x - 2y + z - {n_(-D4_)} = 0"
ok(N4 == (2, -2, 1) and D4_ == -3, "Ex4 : équation de la page")
for X in (A4, B4, C4):
    ok(dot(N4, X) + D4_ == 0, f"Ex4 : {X} dans le plan")
for frag in (rf"${EQ4}$", rf"$d = {n_(D4_)}$", rf"pour $B$, ${n_(N4[0] * B4[0])} - {n_(-N4[1] * B4[1])} + {n_(N4[2] * B4[2])} - {n_(-D4_)} = 0$",
             rf"pour $C$, ${n_(N4[0] * C4[0])} - {n_(-N4[1] * C4[1])} + {n_(N4[2] * C4[2])} - {n_(-D4_)} = 0$"):
    ok(frag in q[2], f"Ex4 Q2 : « {frag} »")
FAUX4 = (1, -1, 3)
ok(dot(FAUX4, AB4) == 0 and dot(FAUX4, AC4) == 10 and r"$-1 - 1 + 12 = 10$" in q[2], "Ex4 Q2 : erreur fréquente")
for frag in (rf"\begin{{cases}} x = {lin(DD4[0], N4[0], 't')} \\ y = {lin(DD4[1], N4[1], 't')} \\ z = {lin(DD4[2], N4[2], 't')} \end{{cases}}",
             rf"$D{co(DD4)}$"):
    ok(frag in q[3], f"Ex4 Q3 : « {frag} »")
ok(r"$x = 2 + 5t$, $y = -2 - 3t$, $z = 1 + 5t$" in q[3] and rf"$({n_(N4[0])}\,;{n_(N4[1])}\,;{n_(N4[2])})$" in q[3], "Ex4 Q3 : erreur fréquente")
tH = resoudre(sp.Eq(dot(N4, tuple(DD4[i] + t * N4[i] for i in range(3))) + D4_, 0), t)
H4 = add(DD4, mul(tH, N4))
DH4 = abs(tH) * norme(N4)
cst4 = sp.expand(dot(N4, tuple(DD4[i] + t * N4[i] for i in range(3))) + D4_)
for frag in (rf"${n_(cst4.coeff(t, 0))} + {n_(cst4.coeff(t, 1))}t = 0$, soit $t = {n_(tH)}$", rf"$H{co(H4)}$", rf"$H(5 - 4\,;-3 + 4\,;5 - 2)$",
             rf"$\overrightarrow{{DH}}\,{co(sub(H4, DD4))}$", rf"$DH = \sqrt{{16 + 16 + 4}} = \sqrt{{36}} = {n_(DH4)}$"):
    ok(frag in q[4], f"Ex4 Q4 : « {frag} »")
ok(tuple(map(F, FIG.H4)) == H4, "figures ≠ calcul (Ex4 : point H)")
ok(sp.expand(2 * (5 + 2 * t) - 2 * (-3 - 2 * t) + (5 + t) - 3) == cst4 and sp.expand(10 + 4 * t + 6 + 4 * t + 5 + t - 3) == cst4, "Ex4 Q4 : développement")
al, be = sp.symbols("al be")
bary = sp.solve([sp.Eq(A4[i] + al * AB4[i] + be * AC4[i], H4[i]) for i in range(3)], [al, be], dict=True)
ok(len(bary) == 1 and bary[0][al] >= 0 and bary[0][be] >= 0 and bary[0][al] + bary[0][be] <= 1, "Ex4 : H est dans le triangle ABC (schéma)")
tF4 = resoudre(sp.Eq(2 * (5 + 2 * t) + (-6 - 4 * t) + (5 + t) - 3, 0), t)
PF4 = add(DD4, mul(tF4, N4))
ok(rf"$t = {n_(tF4)}$" in q[4] and rf"${co(PF4)}$" in q[4] and rf"= {n_(dot(N4, PF4) + D4_)}$" in q[4] and dot(N4, PF4) + D4_ != 0, "Ex4 Q4 : erreur fréquente")
VOL = sp.Rational(1, 3) * AIRE * DH4
MASSE = F(str(VOL)) * RHO
for frag in (rf"V = \dfrac{{1}}{{3}} \times {n_(AIRE)} \times {n_(DH4)} = {n_(VOL)} \text{{ dm}}^3", rf"${n_(VOL)} \times {n_(RHO)} = {n_(MASSE)}$ kg",
             rf"la sculpture pèse ${n_(MASSE)}$ kg", rf"${n_(AIRE * DH4)} \times {n_(RHO)} = {n_(F(str(AIRE * DH4)) * RHO)}$ kg"):
    ok(frag in q[5], f"Ex4 Q5 : « {frag} »")

# ---------------------------------------------------------------- 2 bis. Toutes les relations, question par question
# Chaque équation (« 2z = 40 », « z = 20 », « x = 4t », « 60 + d = 0 »…) et chaque égalité écrite avec des noms
# (« DV = 15 », « \widehat{BAC} ≈ 87,3° », « \overrightarrow{OG} = 2\,\overrightarrow{DK} ») est recalculée avec les
# valeurs de SA question, refaites ci-dessus depuis l'énoncé ; chaque point et chaque vecteur écrits avec leurs
# coordonnées (page, textes des images, textes des schémas) sont comparés à leurs coordonnées calculées.
X3 = {X_, Y_, Z_}


def droite(P, u, v):
    return {X_: P[0] + u[0] * v, Y_: P[1] + u[1] * v, Z_: P[2] + u[2] * v}


def plan(n, d):
    return n[0] * X_ + n[1] * Y_ + n[2] * Z_ + d


# (exercice, question, "" ou "E" = encadré Erreur fréquente ; question 0 = énoncé) : coordonnées des droites
# paramétrées de la question, valeurs possibles des inconnues, plans, inconnues qui ne doivent avoir aucune solution
CTX = {
    (1, 2, ""): {"coords": droite(P1["K"], KL, t), "vals": [{t: tM}, {t: tS}, {t: 0}, {t: 1}]},  # M, S ; K et L sur le schéma
    (1, 2, "E"): {"vals": [{t: QQ[0] / KL[0]}]},
    (1, 3, ""): {"vals": [{a_: aN, b_: bN}, {a_: aP, b_: bP}, {b_: DP[2] / DK[2]}], "impossible": {k_}},
    (1, 3, "E"): {"vals": [{a_: aP, b_: bP}]},
    (1, 4, ""): {"coords": droite(P1["O"], OG, s_), "vals": [{t: 0, s_: sY}, {t: 0, s_: P1["K"][2] / OG[2]}], "impossible": {k_}},
    (1, 4, "E"): {"vals": [{t: 0, s_: 0}]},
    (2, 2, ""): {"vals": [{k_: AC2[0] / AB2[0], b_: N2[1], c_: N2[2]}], "impossible": {k_}},
    (2, 3, ""): {"vals": [{d_: D2}], "plans": [plan(N2, D2)]},
    (2, 3, "E"): {"vals": [{d_: -D2}], "plans": [plan(N2, -D2)]},
    (2, 4, ""): {"vals": [{Z_: zR}]},
    (3, 0, ""): {"plans": [plan(N3_, D3_)]},
    (3, 1, ""): {"vals": [{Z_: zV}], "plans": [plan(N3_, D3_)]},
    (3, 1, "E"): {"vecteurs": {"n": FAUX3}},
    (3, 2, ""): {"coords": droite(D3, U3, t), "vals": [{t: tI}]},
    (3, 2, "E"): {"vals": [{t: tF}]},
    (3, 3, ""): {"vals": [{k_: kH}]},
    (3, 4, ""): {"coords": droite(D3, W3, s_)},
    (4, 2, ""): {"vals": [{d_: D4_}], "plans": [plan(N4, D4_)]},
    (4, 3, ""): {"coords": droite(DD4, N4, t), "vals": [{t: 0}]},
    (4, 3, "E"): {"coords": droite(N4, DD4, t), "vals": [{t: 0}]},
    (4, 4, ""): {"vals": [{t: tH}]},
    (4, 4, "E"): {"vals": [{t: tF4}]},
}
POINTS = {1: {**P1, "M": M1, "S": S1_, "N": N1, "P": PG, "Q": QQ}, 2: {**P2, "O": (0, 0, 0)},
          3: {"O": (0, 0, 0), "D": D3, "V": V3, "I": I3, "H": H3}, 4: {**P4, "O": (0, 0, 0), "H": H4}}
VECTEURS = {2: {"n": N2}, 3: {"n": N3_, "u": U3, "w": W3}, 4: {"n": N4}}
NOMMES = {3: {"MM'": DH3}, 4: {"V": VOL, r"\mathcal{A}": AIRE}}
VEC = r"\\overrightarrow\{[A-Z]'?[A-Z]'?\}|\\vec\{[a-z]\}"


def proportionnel(p, q):
    q = sp.expand(q)
    for v in (X_, Y_, Z_):
        if q.coeff(v) != 0:
            lam = p.coeff(v) / q.coeff(v)
            return lam != 0 and sp.expand(p - lam * q) == 0
    return False


def equation(la, lb, partie, ou, brut):
    ctx = CTX.get(partie)
    ok(ctx is not None, f"{ou} : équation sans valeurs attendues « {brut} »")
    if ctx is None:
        return
    stats["equations_vues"] += 1
    coords = ctx.get("coords", {})
    if isinstance(la, sp.Symbol) and la in coords:
        ok(sp.expand(coords[la] - lb) == 0, f"{ou} : « {brut} » n’est pas la représentation de la droite")
        return
    e = sp.expand((la - lb).subs(coords))
    plans = ctx.get("plans", [])
    for f_ in [e] + [sp.expand(e.subs(alt)) for alt in ctx.get("vals", [])]:
        if f_ == 0 or (f_.free_symbols <= X3 and len(f_.free_symbols) >= 2 and any(proportionnel(f_, p) for p in plans)):
            return
    libres = e.free_symbols
    impossibles = ctx.get("impossible", set())
    if not libres:
        # « 1,5 = k × 0 » : le coefficient nul fait disparaître k, il reste une égalité fausse, voulue
        ok(any(re.search(rf"(?<![A-Za-z\\]){v}(?![A-Za-z])", brut) for v in impossibles), f"{ou} : équation fausse « {brut} »")
        return
    ok(libres <= impossibles and sp.solve(e, list(libres), dict=True) == [], f"{ou} : équation fausse « {brut} »")


def vect(tok, k, autres=None):
    """autres : vecteurs propres à une partie (le faux vecteur normal d'un encadré Erreur fréquente)."""
    m = re.fullmatch(r"\\overrightarrow\{([A-Z]'?)([A-Z]'?)\}", tok)
    if m:
        A, B = POINTS.get(k, {}).get(m.group(1)), POINTS.get(k, {}).get(m.group(2))
        return None if A is None or B is None else sub(B, A)
    return {**VECTEURS.get(k, {}), **(autres or {})}.get(tok[5])


def longueur(a, b, k):
    A, B = POINTS.get(k, {}).get(a), POINTS.get(k, {}).get(b)
    return None if A is None or B is None else norme(sub(B, A))


def cosinus(nom, k):
    A, B, C = (POINTS.get(k, {}).get(c) for c in nom)
    if A is None or B is None or C is None:
        return None
    u, v = sub(A, B), sub(C, B)
    return sp.sympify(dot(u, v)) / (norme(u) * norme(v))


def expr_nommee(s, k):
    """Valeur (nombre exact ou vecteur sympy) d'un membre écrit avec des noms ; None si un nom n'est pas connu."""
    jetons, inconnus = {}, []

    def jeton(v):
        if v is None:
            inconnus.append(1)
            return " 0 "
        nom = "_j" + "".join(chr(97 + int(c)) for c in str(len(jetons)))
        jetons[nom] = sp.Matrix(v) if isinstance(v, tuple) else sp.sympify(v)
        return f" {nom} "

    def produit(m):
        u, v = vect(m.group(1), k), vect(m.group(2), k)
        return jeton(None if u is None or v is None else dot(u, v))

    s = re.sub(UNITES, "", s).replace("^\\circ", "").replace("\\left", "").replace("\\right", "")
    s = re.sub(rf"({VEC}) \\cdot ({VEC})", produit, s)
    s = re.sub(rf"\\lVert ({VEC}) \\rVert", lambda m: jeton(None if vect(m.group(1), k) is None else norme(vect(m.group(1), k))), s)
    s = re.sub(r"\\cos\s*\\widehat\{([A-Z]{3})\}", lambda m: jeton(cosinus(m.group(1), k)), s)
    s = re.sub(r"\\widehat\{([A-Z]{3})\}", lambda m: jeton(None if cosinus(m.group(1), k) is None else sp.acos(cosinus(m.group(1), k)) * 180 / sp.pi), s)
    s = re.sub(VEC, lambda m: jeton(vect(m.group(0), k)), s)
    for nom, v in NOMMES.get(k, {}).items():
        s = re.sub(rf"(?<![A-Za-z\\]){re.escape(nom)}(?![A-Za-z'])", lambda m, v=v: jeton(v), s)
    s = re.sub(r"(?<![A-Za-z\\_])([A-Z]'?)([A-Z]'?)(?![A-Za-z'(_])", lambda m: jeton(longueur(m.group(1), m.group(2), k)), s)
    if inconnus:
        return None
    s = commandes(s.replace("{,}", ".").replace("\\times", "*"))
    if s is None:
        return None
    s = s.replace("\\,", " ").replace("\\ ", " ").replace("{", "(").replace("}", ")").replace("^", "**")
    reste = re.sub(r"_j[a-z]+", " ", s.replace("RAC", " "))
    if re.search(r"[^0-9.+\-*/() tskabcdxyz]", reste) or re.search(r"[a-z]{2}", reste):
        return None
    try:
        return parse_expr(s, local_dict={**SYMB, **jetons, "RAC": sp.sqrt},
                          transformations=standard_transformations + (implicit_multiplication_application, rationalize))
    except Exception:
        return None


def nul(x):
    return all(sp.simplify(e) == 0 for e in x) if isinstance(x, sp.MatrixBase) else sp.simplify(x) == 0


def nommee(ga, gb, op, partie, ou, brut):
    A, B = expr_nommee(ga, partie[0]), expr_nommee(gb, partie[0])
    if A is None or B is None:
        stats["definitions"] += 1
        return
    stats["nommees"] += 1
    if isinstance(A, sp.MatrixBase) != isinstance(B, sp.MatrixBase):
        ok(False, f"{ou} : vecteur égal à un nombre « {brut} »")
        return
    ctx = CTX.get(partie, {})
    diff = A - B
    libres = diff.free_symbols
    if op == "\\approx":
        k = decimales(gb)
        ok(k is not None and not libres and not isinstance(A, sp.MatrixBase) and abs(float(A) - float(B)) <= 0.5 * 10 ** -k + 1e-12,
           f"{ou} : arrondi faux « {brut} »")
    elif op != "=":
        if not libres and not isinstance(A, sp.MatrixBase):
            fa, fb = float(A), float(B)
            ok({"<": fa < fb, ">": fa > fb, "\\leqslant": fa <= fb, "\\geqslant": fa >= fb, "\\neq": fa != fb}.get(op, False),
               f"{ou} : comparaison fausse « {brut} »")
        else:
            stats["definitions"] += 1
            stats["nommees"] -= 1
    elif not libres:
        ok(nul(diff), f"{ou} : égalité fausse « {brut} »")
    elif not any(libres <= set(alt) and nul(diff.subs(alt)) for alt in ctx.get("vals", [])):
        comp = list(diff) if isinstance(diff, sp.MatrixBase) else [diff]
        ok(libres <= ctx.get("impossible", set()) and sp.solve(comp, list(libres), dict=True) == [], f"{ou} : égalité fausse « {brut} »")


PT = rf"(?<![A-Za-z\\{{])([A-Z]'?)\(({NB})\\,;({NB})\\,;({NB})\)"
VE = rf"(?<!\\,)({VEC})(?:\\,)?\(({NB})\\,;({NB})\\,;({NB})\)"
VE_K = rf"\\dfrac\{{(\d+)\}}\{{(\d+)\}}\\,({VEC})\(({NB})\\,;({NB})\\,;({NB})\)"


def points_ecrits(txt, k, ou, partie=None):
    """Chaque point ou vecteur écrit avec ses coordonnées en LaTeX : A(1\\,;0\\,;1), \\vec{n}\\,(4\\,;5\\,;20)…"""
    autres = CTX.get(partie, {}).get("vecteurs")
    for m in re.finditer(PT, txt):
        P = POINTS.get(k, {}).get(m.group(1))
        if P is not None:
            stats["points"] += 1
            ok(tuple(nb(g) for g in m.groups()[1:]) == tuple(map(F, P)), f"{ou} : {m.group(0)} au lieu de {m.group(1)}{co(P)}")
    for m in re.finditer(VE, txt):
        v = vect(m.group(1), k, autres)
        if v is not None:
            stats["points"] += 1
            ok(tuple(nb(g) for g in m.groups()[1:]) == tuple(map(F, v)), f"{ou} : {m.group(0)} au lieu de {co(v)}")
    for m in re.finditer(VE_K, txt):
        v = vect(m.group(3), k)
        if v is not None:
            stats["points"] += 1
            ok(tuple(nb(g) for g in m.groups()[3:]) == mul(F(int(m.group(1)), int(m.group(2))), v), f"{ou} : {m.group(0)} faux")


NT_ = r"−?\d+(?:,\d+)?"


def tn(x):
    return F(x.replace("−", "-").replace(",", "."))


def points_ecrits_texte(txt, k, ou):
    """Même contrôle dans un texte simple (textes des images) : V(20 ; 10 ; 20), AB(5 ; 0 ; −1), n(4 ; 5 ; 20), DH = 6√5, AB · AC = 1."""
    for m in re.finditer(rf"(?<![A-Za-z])([A-Z][A-Z]|[A-Z]|[a-z])\(({NT_}) ; ({NT_}) ; ({NT_})\)", txt):
        nom = m.group(1)
        v = POINTS.get(k, {}).get(nom) if len(nom) == 1 and nom.isupper() else (
            vect(rf"\overrightarrow{{{nom}}}", k) if len(nom) == 2 else VECTEURS.get(k, {}).get(nom))
        if v is not None:
            stats["points"] += 1
            ok(tuple(tn(g) for g in m.groups()[1:]) == tuple(map(F, v)), f"{ou} : {m.group(0)} au lieu de {cot(v)}")
    for m in re.finditer(r"(?<![A-Za-z·] )(?<![A-Za-z])([A-Z])([A-Z]) = (\d+(?:,\d+)?)?(√\d+)?(?!\d|,\d|√)(?! [A-Z]{2})", txt):
        L = longueur(m.group(1), m.group(2), k)
        if L is not None and (m.group(3) or m.group(4)):
            stats["points"] += 1
            v = (tn(m.group(3)) if m.group(3) else 1) * (sp.sqrt(int(m.group(4)[1:])) if m.group(4) else 1)
            ok(sp.simplify(L - v) == 0, f"{ou} : « {m.group(0)} » au lieu de {L}")
    for m in re.finditer(rf"(?<![A-Za-z])([A-Z][A-Z]|[a-z]) · ([A-Z][A-Z]) = ({EXPR})", txt):
        u = vect(rf"\overrightarrow{{{m.group(1)}}}", k) if len(m.group(1)) == 2 else VECTEURS.get(k, {}).get(m.group(1))
        v = vect(rf"\overrightarrow{{{m.group(2)}}}", k)
        if u is not None and v is not None:
            stats["points"] += 1
            ok(sp.simplify(dot(u, v) - calcul_texte(m.group(3))) == 0, f"{ou} : « {m.group(0)} » faux")
    for m in re.finditer(r"angle ([A-Z]{3})\b[^.;:]*?environ (\d+(?:,\d+)?)°", txt):
        c_ = cosinus(m.group(1), k)
        if c_ is not None:
            stats["points"] += 1
            dec = len(m.group(2).split(",")[1]) if "," in m.group(2) else 0
            ok(abs(math.degrees(math.acos(float(c_))) - float(tn(m.group(2)))) <= 0.5 * 10 ** -dec + 1e-12, f"{ou} : « {m.group(0)} » faux")


def parties_de(k):
    en, co_ = EX[k].split("[CORRECTION]", 1)
    morceaux = re.split(r"(?=^#### Question \d+ :)", co_, flags=re.M)
    res = [((k, 0, ""), en), ((k, 0, ""), morceaux[0])]
    for m in morceaux[1:]:
        qn = int(re.match(r"#### Question (\d+) :", m).group(1))
        princ, sep, att = m.partition("::: attention Erreur fréquente")
        res.append(((k, qn, ""), princ))
        if sep:
            att, sep2, reste = att.partition("\n:::")
            res += [((k, qn, "E"), att), ((k, qn, ""), reste)]
    return res


for k in EX:
    for partie, txt in parties_de(k):
        ou = f"Ex{k}" + (f" Q{partie[1]}" if partie[1] else "") + (" (erreur fréquente)" if partie[2] else "")
        for brut in enonces(txt):
            relations(brut, ou, partie)
        points_ecrits(txt, k, ou, partie)
for brut in enonces(parties[0]):
    relations(brut, "introduction", (0, 0, ""))
ok(stats["egalites"] >= 55 and stats["arrondis"] >= 6 and stats["comparaisons"] >= 10 and stats["identites"] >= 4 and stats["equations"] >= 90
   and stats["equations_vues"] == stats["equations"] and stats["nommees"] >= 50 and stats["illisibles"] == 0, f"relations lues : {stats}")

# ---------------------------------------------------------------- 3. Les schémas
N_ = list(FIG.FIGURES)
code = FIG.FIGURES


def textes(code_):
    res = []
    for m in re.finditer(r"\\node\[[^\]]*\] at \([^)]*\) \{", code_):
        j = m.end() - 1
        res.append(code_[j + 1:accolade(code_, j)])
    return res


VUES = {1: (-120, 22), 2: (-120, 38), 3: (-120, 30), 4: (130, 35)}
ok(FIG.VUES == VUES, "vues des figures")
EXERCICE_SCENE = {"ex1": 1, "ex2": 2, "ex3": 3, "ex4": 4, "carte": 4}
ECHELLES = {1: FIG.S1, 2: FIG.S2, 3: FIG.S3, 4: FIG.S4}


def projette(P, sc):
    """Projection orthogonale recalculée ici (vue d'azimut θ, d'élévation φ, axe des cotes vertical)."""
    th, ph = math.radians(sc.theta), math.radians(sc.phi)
    x, y, z = (float(v) for v in P)
    return (sc.o[0] + sc.s * (-x * math.sin(th) + y * math.cos(th)),
            sc.o[1] + sc.s * (z * math.cos(ph) - (x * math.cos(th) + y * math.sin(th)) * math.sin(ph)))


def profondeur(P, sc):
    th, ph = math.radians(sc.theta), math.radians(sc.phi)
    d = (math.cos(th) * math.cos(ph), math.sin(th) * math.cos(ph), math.sin(ph))
    return sum(float(a) * b for a, b in zip(P, d))


def cache2(X, sc):
    """Autre méthode : X est caché si son point du dessin tombe dans le polygone projeté d'une face plus proche de l'observateur."""
    u = projette(X, sc)
    dx = profondeur(X, sc)
    for poly in sc.faces:
        pts = [projette(P, sc) for P in poly]
        deps = [profondeur(P, sc) for P in poly]
        for i in range(1, len(poly) - 1):
            (x1, y1), (x2, y2), (x3, y3) = pts[0], pts[i], pts[i + 1]
            det = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
            if abs(det) < 1e-12:
                continue
            l1 = ((y2 - y3) * (u[0] - x3) + (x3 - x2) * (u[1] - y3)) / det
            l2 = ((y3 - y1) * (u[0] - x3) + (x1 - x3) * (u[1] - y3)) / det
            l3 = 1 - l1 - l2
            if min(l1, l2, l3) < -1e-9:
                continue
            if l1 * deps[0] + l2 * deps[i] + l3 * deps[i + 1] > dx + 1e-6:
                return True
    return False


def dist_seg(P, A, B):
    ax, ay = B[0] - A[0], B[1] - A[1]
    L2 = ax * ax + ay * ay
    tt = 0.0 if L2 < 1e-12 else max(0.0, min(1.0, ((P[0] - A[0]) * ax + (P[1] - A[1]) * ay) / L2))
    return math.hypot(P[0] - A[0] - tt * ax, P[1] - A[1] - tt * ay)


DONNEES = {1: {**P1, "M": M1, "S": S1_, "N": N1, "P": PG}, 2: {**P2, "O": (0, 0, 0)},
           3: {"O": (0, 0, 0), "D": D3, "V": V3, "I": I3, "H": H3, "D'": add(D3, mul(5, W3))}, 4: {**P4, "O": (0, 0, 0), "H": H4}}
ok(set(FIG.SCENES) == {"ex1_enonce", "ex1_q1", "ex1_q2", "ex1_q3", "ex1_q4", "ex2_enonce", "ex2_q1", "ex2_q2", "ex2_q3", "ex3_enonce", "ex3_q1", "ex3_q2",
                       "ex3_q3", "ex3_q4", "ex4_enonce", "ex4_q1", "ex4_q2", "ex4_q3", "ex4_q4", "ex4_q5", "carte"}, f"scènes : {sorted(FIG.SCENES)}")
SCODE = {"ex1_enonce": N_[0], "ex1_q1": N_[1], "ex1_q2": N_[2], "ex1_q3": N_[3], "ex1_q4": N_[4], "ex2_enonce": N_[5], "ex2_q1": N_[6], "ex2_q2": N_[7],
         "ex2_q3": N_[8], "ex3_enonce": N_[10], "ex3_q1": N_[11], "ex3_q2": N_[12], "ex3_q3": N_[13], "ex3_q4": N_[14], "ex4_enonce": N_[15],
         "ex4_q1": N_[16], "ex4_q2": N_[17], "ex4_q3": N_[18], "ex4_q4": N_[19], "ex4_q5": N_[20], "carte": N_[21]}
vis = {"echantillons": 0, "caches": 0, "traits": 0, "morceaux": 0}
for nom, sc in FIG.SCENES.items():
    k = EXERCICE_SCENE[nom.split("_")[0]]
    ok((sc.theta, sc.phi) == VUES[k], f"{nom} : vue de l’exercice {k}")
    if nom != "carte":
        ok(sc.s == float(ECHELLES[k]), f"{nom} : échelle de l’exercice")
    for c, P in sc.noms.items():
        ok(c in DONNEES[k] and all(abs(float(a) - float(b)) < 1e-12 for a, b in zip(P, DONNEES[k][c])), f"{nom} : point {c} ≠ page")
    code_ = code[SCODE[nom]]
    for A, B, runs, genre in sc.traits:
        vis["traits"] += 1
        P0 = projette(A, sc)
        ok(f"({P0[0]:.3f},{P0[1]:.3f})" in code_ or f"({P0[0] + 0:.3f},{P0[1] + 0:.3f})".replace("-0.000", "0.000") in code_,
           f"{nom} : le trait {genre} ne part pas de la projection de {A}")
        ok(abs(runs[0][0]) < 1e-9 and abs(runs[-1][1] - 1) < 1e-9 and all(abs(runs[i][1] - runs[i + 1][0]) < 1e-9 for i in range(len(runs) - 1)),
           f"{nom} : morceaux de {genre} discontinus")
        for t0, t1, c in runs:
            # le morceau est dessiné, en pointillés s'il est caché et en trait plein s'il est vu
            X0 = tuple(float(a) + t0 * (float(b) - float(a)) for a, b in zip(A, B))
            X1 = tuple(float(a) + t1 * (float(b) - float(a)) for a, b in zip(A, B))
            (u0, v0), (u1, v1) = projette(X0, sc), projette(X1, sc)
            fin_ = f"({u0:.3f},{v0:.3f}) -- ({u1:.3f},{v1:.3f});"
            lignes_ = [l_ for l_ in code_.splitlines() if l_.startswith("\\draw[") and l_.endswith(fin_)]
            ok(len(lignes_) >= 1, f"{nom} : morceau de {genre} {A}–{B} ({t0:.3f} → {t1:.3f}) non dessiné")
            if genre != "guide":
                ok(all(("dash pattern" in l_) == bool(c) for l_ in lignes_), f"{nom} : {genre} {A}–{B} : {'caché mais en trait plein' if c else 'vu mais en pointillés'}")
            vis["morceaux"] += 1
            if t1 - t0 < 0.02:
                continue
            for f_ in (0.2, 0.5, 0.8):
                tt = t0 + f_ * (t1 - t0)
                X = tuple(float(a) + tt * (float(b) - float(a)) for a, b in zip(A, B))
                vis["echantillons"] += 1
                vis["caches"] += c
                ok(cache2(X, sc) == c, f"{nom} : {genre} {A}–{B} à t = {tt:.3f} : {'caché' if c else 'vu'} sur le dessin, {'vu' if c else 'caché'} au calcul")
    noms = list(sc.noms.items())
    for i in range(len(noms)):
        for j in range(i + 1, len(noms)):
            a, b = projette(noms[i][1], sc), projette(noms[j][1], sc)
            ok(math.hypot(a[0] - b[0], a[1] - b[1]) >= 0.3, f"{nom} : {noms[i][0]} et {noms[j][0]} confondus sur le dessin")
    for c, P in noms:
        u = projette(P, sc)
        for A, B, runs, genre in sc.traits:
            AP = [float(p) - float(a) for p, a in zip(P, A)]
            AB_ = [float(b) - float(a) for a, b in zip(A, B)]
            cr = (AP[1] * AB_[2] - AP[2] * AB_[1], AP[2] * AB_[0] - AP[0] * AB_[2], AP[0] * AB_[1] - AP[1] * AB_[0])
            sur = math.sqrt(sum(x * x for x in cr)) < 1e-6 and -1e-9 <= sum(x * y for x, y in zip(AP, AB_)) <= sum(x * x for x in AB_) + 1e-9
            if not sur:
                ok(dist_seg(u, projette(A, sc), projette(B, sc)) >= 0.1, f"{nom} : {c} tombe sur le trait {genre} {A}–{B} (coïncidence de perspective)")
ok(vis["echantillons"] >= 750 and vis["caches"] >= 140 and vis["morceaux"] >= 250, f"parties cachées contrôlées : {vis}")
# nombre de morceaux cachés attendus sur les solides : 5 arêtes cachées pour l'abri, 3 pour le massif, 1 pour le tétraèdre
for nom, attendu in (("ex1_enonce", 5), ("ex3_enonce", 3), ("ex4_enonce", 1)):
    sc = FIG.SCENES[nom]
    caches = [(A, B) for A, B, runs, g in sc.traits if g == "arête" and all(c for _, _, c in runs)]
    ok(len(caches) == attendu, f"{nom} : {len(caches)} arêtes cachées, {attendu} attendues")
# vecteur normal de l'Ex4 Q2 : il part derrière la face ABC, d'où ses pointillés
sc = FIG.SCENES["ex4_q2"]
vn = [r for A, B, r, g in sc.traits if g == "vecteur"]
ok(len(vn) == 1 and vn[0][0][2] is True and vn[0][-1][2] is False, "Ex4 Q2 : vecteur normal en pointillés derrière la face, puis vu")
# droite Δ : cachée dans le tétraèdre, vue dehors
sc = FIG.SCENES["ex4_q3"]
dl = [r for A, B, r, g in sc.traits if g == "droite Delta"]
ok(len(dl) == 1 and [c for _, _, c in dl[0]] == [False, True, False], f"Ex4 Q3 : Δ vue, cachée dans le tétraèdre, puis vue ({dl})")
# angle droit au bon endroit et vecteurs dessinés dans les bonnes directions
ok(FIG.SCENES["ex3_q1"].noms["V"] == tuple(float(v) for v in V3), "Ex3 Q1 : V")

# coupe de l'exercice 2 à l'échelle 1 m = 1,3 cm
ch = code[N_[9]]
for frag in (f"({1.6:.3f},{float(LAMPE) * 1.3:.3f})", f"({1.6 - 1.3:.3f},{float(zR) * 1.3:.3f})", rf"${n_(zR)}$ m", rf"${n_(zR - LAMPE)}$ m"):
    ok(frag in ch, f"coupe de l’Ex2 : « {frag} »")

# textes des schémas
ATTENDUS = {
    N_[1]: [rf"$\overrightarrow{{DE}}{co(DE)}$", rf"$\overrightarrow{{KL}}{co(KL)}$", "parallélogramme"],
    N_[2]: [rf"$M$ : $t = {n_(tM)}$", rf"$S$ : $t = {n_(tS)}$"],
    N_[3]: [rf"$\dfrac{{1}}{{4}}\,\overrightarrow{{DE}}{co(mul(aN, DE))}$", rf"$\dfrac{{1}}{{2}}\,\overrightarrow{{DK}}{co(mul(bN, DK))}$"],
    N_[4]: [r"$\overrightarrow{OG} = 2\,\overrightarrow{DK}$", "non coplanaires"],
    N_[6]: [rf"$\overrightarrow{{AB}}{co(AB2)}$", rf"$\overrightarrow{{AC}}{co(AC2)}$", rf"= {n_(PS2)}$", rf"\approx {n_(r_(ANG2, 1))}^\circ$"],
    N_[7]: [rf"$\vec{{n}}{co(N2)}$"],
    N_[8]: [rf"${EQ2}$"],
    N_[11]: [rf"$\vec{{n}}{co(N3_)}$", rf"$DV = {n_(D3[2])} - {n_(zV)} = {n_(D3[2] - zV)}$ m"],
    N_[12]: [rf"$\vec{{u}}{co(U3)}$", rf"$t = {n_(tI)}$", rf"$I{co(I3)}$"],
    N_[13]: [rf"$H{co(H3)}$", rf"\approx {n_(r_(DH3, 1))}$ m"],
    N_[14]: [rf"$\vec{{w}}{co(W3)}$", r"\vec{n} \cdot \vec{w} = 2 + 0 - 2 = 0"],
    N_[16]: [rf"= {n_(dot(AB4, AC4))}$", rf"= {n_(AIRE)}$"],
    N_[17]: [rf"$\vec{{n}}{co(N4)}$", rf"${EQ4}$"],
    N_[18]: [rf"x = {lin(DD4[0], N4[0], 't')}$", rf"y = {lin(DD4[1], N4[1], 't')}$", rf"z = {lin(DD4[2], N4[2], 't')}$"],
    N_[19]: [rf"$t = {n_(tH)}$", rf"$H{co(H4)}$", rf"$DH = {n_(DH4)}$ dm"],
    N_[20]: [rf"= {n_(VOL)}$ dm³", rf"${n_(VOL)} \times {n_(RHO)} = {n_(MASSE)}$ kg"],
}
for nom, attendus in ATTENDUS.items():
    ecrits = " | ".join(textes(code[nom]))
    for a_t in attendus:
        ok(a_t in ecrits, f"figure {nom} : texte attendu « {a_t} »")
# chaque point, vecteur, longueur, produit scalaire et angle écrits dans les textes des images et des schémas
# (les calculs des légendes sont refaits avec les valeurs de la question où le schéma est placé)
FIG_PARTIE = {int(n) - 1: partie for k in EX for partie, txt in parties_de(k) for n in re.findall(r"\[IMAGE_(\d+)\]", txt)}
avant = stats["egalites"] + stats["equations_vues"] + stats["nommees"]
for i, f_ in enumerate(INFO["figures"]):
    partie = FIG_PARTIE.get(i, (0, 0, ""))
    points_ecrits_texte(f_["alt"], partie[0], f"texte de l’image {f_['nom']}")
    legendes = " | ".join(textes(code[f_["nom"]]))
    points_ecrits(legendes, partie[0], f"schéma {f_['nom']}", partie)
    for brut in enonces(legendes):
        relations(brut, f"schéma {f_['nom']}", partie)
ok(stats["egalites"] + stats["equations_vues"] + stats["nommees"] - avant >= 15 and stats["points"] >= 100, f"légendes des schémas lues : {stats}")
# schémas des énoncés : aucune réponse
for nom in (N_[0], N_[5], N_[10], N_[15]):
    ecrits = " | ".join(textes(code[nom]))
    ok(not re.search(r"=|\\vec\{n\}|\$[HIMNPRSTV]\$|parallélogramme|\\approx", ecrits), f"énoncé : le schéma {nom} donne une réponse ({ecrits})")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom, interdits in ((N_[0], ("parallélogramme", "t =", "coplanaire")), (N_[5], ("87", "4x", "normal", "2,3")),
                       (N_[10], ("15 m", "V(", "I(", "H(", "6√5")), (N_[15], ("6 dm", "H(", "12", "rectangle"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
    ok(not re.search(r" - |\(-|; -", f_["alt"]), f"alt {f_['nom']} : signe moins typographique « − »")
ok(texte_stats["images"] >= 4, f"calculs des textes des images lus : {texte_stats}")
tous = " ".join(alts.values())
for frag in (f"AB{cot(AB2)} et AC{cot(AC2)}", f"environ {t_(r_(ANG2, 1))}°", f"n{cot(N2)}", f"V{cot(V3)}", f"I{cot(I3)}", f"t = {t_(tI)}",
             f"H{cot(H3)}", f"w{cot(W3)}", f"n{cot(N4)}", f"H{cot(H4)}", f"t = {t_(tH)}", f"DH = {t_(DH4)} dm", f"{t_(VOL)} dm³",
             f"{t_(VOL)} × {t_(RHO)} = {t_(MASSE)} kg", f"{t_(zR)} m au-dessus de T", f"{float(LAMPE):.2f} m".replace(".", ","), f"t = {t_(tM)}", f"t = {t_(tS)}",
             f"A{cot(A4)}", f"B{cot(B4)}", f"C{cot(C4)}", f"D{cot(DD4)}", "environ 13,4 m", "6√5"):
    ok(frag in tous, f"textes des images : « {frag} » absent")

# ---------------------------------------------------------------- 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "terminale" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 7, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["terminale/manipulation-des-vecteurs-des-droites-et-des-plans-de-l-espace",
                             "terminale/representations-parametriques-et-equations-cartesiennes",
                             "terminale/orthogonalite-et-distances-dans-l-espace"], "chapitres de la plateforme (redirection des anciennes pages)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Type|Sujet)[^\n]+\{Lycée\}$", CORPS, re.M) is not None, "titre de l’exercice type bac sans préfixe")
ok(all(re.search(rf"^## Exercice {k} : [^\n]+\{{Lycée\}}$", CORPS, re.M) for k in "1234"), "exercices marqués {Lycée}")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » sur une page de Terminale")
titres_tab = dict((k, th.strip()) for k, th, _ in re.findall(r"^\| (\d) \| ([^|]+) \| ([^|]+) \|$", CORPS, re.M))
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") is True and all("carte" not in f for f in figs[:-1]) and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
ok(figs[-1]["nom"] == INFO["vignette"] == "carte-exercices-geometrie-espace-terminale", "vignette = carte, dernière figure")
ok(N_ == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
for k, txt in EX.items():
    en, co_ = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co_, re.M))
    ok(posees == corrigees == (5 if k == 4 else 4), f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    ok(co_.strip().endswith("[FIN_CORRECTION]") or "[FIN_CORRECTION]\n\n[ABONNEMENT]" in co_, f"Ex{k} : fin de correction")
    for qq in re.split(r"^#### ", co_.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1].split(":::")[0]
        ok(re.search(r"\$[^$]*\d[^$]*(=|\\neq|<|>)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(sum(len(v) for v in Q.values()) == 17, "17 questions corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok("[ABONNEMENT]" in CORPS and CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO["liees"]:
    f_ = FRONT / "contenu" / chemin / "formulaire.md"
    ok(f_.exists(), f"page liée introuvable : {chemin}")
    if f_.exists():
        retour = json.loads(f_.read_text(encoding="utf-8").split("---")[1])
        ok("exercices-corriges/geometrie-espace-terminale" in retour.get("liees", []), f"lien retour absent : {chemin}")
    ok(f"/ressources-gratuites/{chemin}/" in CORPS, f"page liée sans lien dans le texte : {chemin}")
ok("/ressources-gratuites/exercices-corriges/geometrie-espace-terminale/" in
   (FRONT / "contenu" / "formulaires" / "produit-scalaire" / "formulaire.md").read_text(encoding="utf-8").split("---", 2)[2], "lien dans le texte du formulaire du produit scalaire")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(not re.search(r"€\s?(?:par heure|de l[’']heure|/\s?h\b)", TEXTE), "aucun « € par heure »")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 400, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|approx|text|leqslant|sqrt|vec|overrightarrow|cdot|widehat|mathcal|lVert|rVert)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades : {f_[:50]}")
ok(not re.search(r"[₀-₉⁰-⁹]", CORPS.replace("³", "").replace("²", "")), "pas d’indice ni d’exposant Unicode dans le texte")
ok(not any(re.search("[²³−]", f_) for f_ in formules), "pas de ², ³ ou − Unicode dans une formule")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_f for _, r_f in INFO["faq"])
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 4, f"calculs de la FAQ lus : {texte_stats}")
ok(not re.search(r" - |\(-|; -", faq), "FAQ : signe moins typographique « − »")
for ex_faq in ("1 − 1 + 0 = 0", "0 + 1 − 1 = 0", "7 − 4 = 3", "1/3 × 4,5 × 4 = 6", "x = 1 + 3t, y = 2 − t, z = 2t", "point (4 ; 1 ; 2)",
               "d = −2", "x + 2y − z − 2 = 0", "3 + 0 − 1 + d = 0"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
# la FAQ : x = 1 + 3t… passe par A(1 ; 2 ; 0) dirigée par u(3 ; −1 ; 2) ; t = 1 donne (4 ; 1 ; 2) ; plan n(1 ; 2 ; −1) par (3 ; 0 ; 1)
ok(add((1, 2, 0), (3, -1, 2)) == (4, 1, 2) and dot((1, 2, -1), (3, 0, 1)) - 2 == 0 and dot((1, 1, 1), (1, -1, 0)) == 0 and dot((1, 1, 1), (0, 1, -1)) == 0,
   "FAQ : exemples recalculés")
for deja in ("(4\\,;1\\,;2)", "(1\\,;1\\,;1)", "x + 2y - z - 2", "4{,}5", "(0\\,;0\\,;7)", "(3\\,;-1\\,;2)"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes : pas déjà dans les pages liées, ni dans les chapitres de Terminale de la plateforme (cours, fiche, exercices, quiz)
CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "terminale"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("92_produit-scalaire-et-orthogonalite", "93_representations-parametriques-et-equations-cartesi",
                "180_manipulation-des-vecteurs-des-droites-et-des-plans", "369_sujets-type-bac"):
    d_ = CHANTIER / dossier
    for f_ in sorted(d_.glob("exercices*.txt")) + sorted(d_.glob("cours_*.txt")) + sorted(d_.glob("fiche_*.txt")) + sorted((d_ / "quiz").glob("*.py")):
        autres.append((f"{dossier}/{f_.name}", f_.read_text(encoding="utf-8")))
ok(len(autres) >= 20, f"chapitres de Terminale de la plateforme introuvables ({len(autres)})")
for chemin, autre in autres:
    for propre in ("abri de jardin", "charpente", "faîtage", "girouette", "panneau solaire", "écharpe", "voile d’ombrage", "lampadaire", "drone",
                   "piste de ski", "skieur", "sculpture", "résine", "4x + 5y + 20z", "-x + 2z - 20", "2x - 2y + z - 3", "5\\,;-3\\,;5", "20\\,;10\\,;35"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['arrondis']} arrondis, {stats['comparaisons']} comparaisons, "
      f"{stats['identites']} identités, {stats['equations_vues']} équations résolues dans leur question, {stats['nommees']} égalités avec des noms "
      f"recalculées ({stats['definitions']} définitions générales), {stats['points']} points, vecteurs et longueurs écrits ; {vis['echantillons']} points de traits "
      f"dont {vis['caches']} cachés, {vis['morceaux']} morceaux de traits ; {texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:60]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
