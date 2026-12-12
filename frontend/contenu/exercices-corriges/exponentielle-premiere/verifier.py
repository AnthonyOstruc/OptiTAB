# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur la fonction exponentielle : Première ».

    python -X utf8 -B contenu/exercices-corriges/exponentielle-premiere/verifier.py

0. Les données sont relues dans les énoncés de la page, et seulement là ; chaque réponse est
   recalculée avec sympy (exposants, dérivées, extremum, tangentes, racines, raison, seuils par boucle).
1. Chaque relation écrite dans la page est recalculée en valeurs exactes : égalité exacte ou identité
   (testée en de nombreux points), comparaison vraie, « ≈ » égal à la valeur exacte arrondie, équation
   ou inéquation avec exactement l'ensemble de solutions attendu, valeur donnée à x ou t prévue ;
   tableaux de signes et de variations recalculés ; programmes Python exécutés.
2. Les phrases (énoncés, méthodes, étapes, résultats, erreurs fréquentes) sont réécrites à partir des
   données et doivent figurer telles quelles, une seule fois (tests de mutation).
3. Les schémas : données, courbes et points sur les bonnes fonctions, barres à l'échelle, textes
   refaits, énoncés sans les réponses, textes des images.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026), liens retour, exemples
   non repris des pages liées ni du chapitre de la plateforme.

Variables d'environnement (tests de mutation) : EP_TEXTE (autre texte), EP_FIGURES (autre dossier
de figures), EP_ARRET=1 (s'arrêter à la première faute).
"""
import json
import math
import os
import random
import re
import sys
import warnings
from fractions import Fraction as Fr
from pathlib import Path

import mpmath
import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication_application, parse_expr, standard_transformations

warnings.filterwarnings("ignore", category=SyntaxWarning)
mpmath.mp.dps = 40
ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = Path(os.environ.get("EP_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].lstrip("-\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)
        if os.environ.get("EP_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


def fin_si_erreur():
    if erreurs:
        print("\n".join(erreurs[:40]))
        sys.exit(1)


def epingle(fragment, quoi, ou=None):
    ou = CORPS if ou is None else ou
    ok(ou.count(fragment) == 1, f"phrase absente ou en double : {quoi} ({fragment})")


x, t, n, a_, b_, k_ = sp.symbols("x t n a b k", real=True)
EUL = sp.E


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


def derivees(s):
    """(…)' → DIFF(…)."""
    while ")'" in s:
        j = s.index(")'")
        prof, i = 0, None
        for i_ in range(j, -1, -1):
            prof += {")": 1, "(": -1}.get(s[i_], 0)
            if prof == 0:
                i = i_
                break
        if i is None:
            return None
        s = s[:i] + "DIFF(" + s[i + 1:j] + ")" + s[j + 2:]
    return s


TRANSFO = standard_transformations + (implicit_multiplication_application,)
CTX = {}          # (k, q) → noms définis : fonctions (expression, variable) et constantes


def vers_sympy(s, k, q):
    """Un membre écrit en LaTeX → expression sympy ; None si illisible ; "Y" s'il contient y (droite)."""
    s = " ".join(s.split())
    for z in ("\\left", "\\right"):
        s = s.replace(z, "")
    for z in ("\\,", "\\;", "\\!", "\\ "):
        s = s.replace(z, " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\cdot", "*").replace("−", "-")
    s = s.replace("\\mathrm{e}", " EUL ").replace("\\Delta", " DELTA ")
    s = s.replace("x_1", " XUN ").replace("x_2", " XDEUX ")
    s = re.sub(r"u_\{([^{}]*)\}", r" SUITE(\1) ", s)
    s = re.sub(r"u_([0-9n])", r" SUITE(\1) ", s)
    for nom in ("\\dfrac", "\\frac"):
        s = macro(s, nom, 2, lambda p_, q_: f"(({p_})/({q_}))")
    if s is None or not s.strip() or "\\" in s or re.search(r"[:;_\[\]%]", s):
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s)
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    ctx = CTX.get((k, q), {})
    fonctions = {}
    for nom, val in ctx.items():
        if isinstance(val, tuple):
            e, v = val
            fonctions[f"DER{nom}"] = (lambda z, e=e, v=v: sp.diff(e, v).subs(v, z))
            fonctions[f"FUN{nom}"] = (lambda z, e=e, v=v: e.subs(v, z))
            s = re.sub(rf"(?<![A-Za-z]){nom}'\(", f"DER{nom}(", s)
            s = re.sub(rf"(?<![A-Za-z]){nom}\(", f"FUN{nom}(", s)
            s = re.sub(rf"(?<![A-Za-z]){nom}'(?![A-Za-z(])", f"DER{nom}({v})", s)
            s = re.sub(rf"(?<![A-Za-z]){nom}(?![A-Za-z(])", f"FUN{nom}({v})", s)
    s = derivees(s)
    if s is None or "'" in s:
        return None
    if re.search(r"(?<![A-Za-z])y(?![A-Za-z])", s):
        return "Y"
    s = re.sub(r"(?<![A-Za-z])([xtnabkq]{2,})(?![A-Za-z(])", lambda m__: " ".join(m__.group(1)), s)     # na → n a
    s = re.sub(r"(?<![\w.])(\d+\.\d+)", lambda m__: f" Rational('{m__.group(1)}') ", s)
    s = re.sub(r"\)\s*\(", ")*(", s)
    lettres = set(re.findall(r"[A-Za-z]+", s)) - set(fonctions) - {"EUL", "DELTA", "XUN", "XDEUX", "SUITE", "DIFF", "Rational"}
    constantes = {nom: (sp.sympify(val) if not callable(val) else val) for nom, val in ctx.items() if not isinstance(val, tuple)}
    if not lettres <= {"x", "t", "n", "a", "b", "k"} | set(constantes):
        return None
    var = ctx.get("_var", x)
    loc = {"x": x, "t": t, "n": n, "a": a_, "b": b_, "k": k_, "EUL": EUL, "Rational": sp.Rational,
           "DELTA": sp.sympify(ctx.get("DELTA", sp.nan)), "XUN": sp.sympify(ctx.get("XUN", sp.nan)), "XDEUX": sp.sympify(ctx.get("XDEUX", sp.nan)),
           "SUITE": ctx.get("SUITE", lambda z: sp.nan), "DIFF": (lambda e: sp.diff(e, var)), **fonctions, **constantes}
    try:
        e = parse_expr(s, local_dict=loc, transformations=TRANSFO)
    except Exception:
        return None
    if not isinstance(e, sp.Expr) or e.has(sp.nan):
        return None
    return e


def lin(s):
    """« 2x + 7 » → (2, 7)."""
    e = vers_sympy(s, 0, 0)
    if not isinstance(e, sp.Expr):
        return None
    p = sp.Poly(sp.expand(e), x)
    ok(p.degree() == 1, f"exposant non affine : {s}")
    return int(p.coeff_monomial(x)), int(p.coeff_monomial(1))


def lu(motif, quoi):
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée introuvable dans l’énoncé : {quoi}")
    fin_si_erreur()
    return m.groups()


def dec_lu(s):
    return sp.Rational(s.replace("{,}", "."))


# ---------------------------------------------------------------- 0. Données des énoncés, réponses recalculées
E_ = r"\\mathrm\{e\}\^\{([^{}]+)\}"
A1, A2 = map(lin, lu(rf"1\. Écrire \$A = {E_} \\times {E_}\$ sous la forme \$\\mathrm\{{e\}}\^\{{ax \+ b\}}\$\.", "Ex1 Q1"))
B_A, B_N, B_D = lu(rf"2\. Écrire \$B = \\dfrac\{{\\left\({E_}\\right\)\^(\d+)\}}\{{{E_}\}}\$ sous la forme", "Ex1 Q2")
B_A, B_N, B_D = lin(B_A), int(B_N), lin(B_D)
ok(B_A[1] == 0, "Ex1 Q2 : l’exposant de la puissance est de la forme ax")
EQ1, EQ2 = map(lin, lu(rf"3\. Résoudre dans \$\\mathbb\{{R\}}\$ l’équation \${E_} = {E_}\$\.", "Ex1 Q3"))
IN_E, IN_C = lu(rf"4\. Résoudre dans \$\\mathbb\{{R\}}\$ l’inéquation \${E_} \\leqslant \\mathrm\{{e\}}\^\{{(\d+)\}}\$\.", "Ex1 Q4")
IN_C = int(IN_C)
IN_P = sp.Poly(sp.expand(vers_sympy(IN_E, 0, 0)), x)
ok(IN_P.degree() == 2 and IN_P.coeff_monomial(x ** 2) == 1 and IN_P.coeff_monomial(1) == 0, "Ex1 Q4 : exposant x² + bx")
IN_B = int(IN_P.coeff_monomial(x))
(F2_A, F2_C), = [lin(s_) for s_ in lu(r"On considère la fonction \$f\$ définie sur \$\\mathbb\{R\}\$ par \$f\(x\) = \(([^()]+)\)\\,\\mathrm\{e\}\^\{x\}\$\.", "Ex2")]
D3, A3, K3 = lu(r"est modélisé par la fonction \$E\$ définie sur \$\[0\\,;(\d+)\]\$ par \$E\(x\) = (\d+)\\,\\mathrm\{e\}\^\{(-\d+\{,\}\d+)x\}\$\.", "Ex3")
D3, A3, K3 = int(D3), int(A3), dec_lu(K3)
X3_PT, = lu(r"1\. Calculer \$E\(0\)\$, puis \$E\((\d+)\)\$ arrondi à \$0\{,\}1\$\.", "Ex3 Q1")
X3_PT = int(X3_PT)
S3, = lu(r"Une algue a besoin d’au moins \$(\d+)\\,\\%\$ de l’éclairement de la surface pour pousser\.", "Ex3 Q4")
S3 = int(S3)
ok(re.search(rf"premi.re profondeur enti.re où l’éclairement est inférieur à \${S3}\\,\\%\$", CORPS) is not None, "Ex3 Q4 : même seuil")
CH4, = lu(r"On branche un téléphone dont la batterie est chargée à \$(\d+)\\,\\%\$\.", "Ex4 : charge au branchement")
D4, C4, M4, K4 = lu(r"est modélisé par la fonction \$f\$ définie sur \$\[0\\,;(\d+)\]\$ par \$f\(t\) = (\d+) - (\d+)\\,\\mathrm\{e\}\^\{(-\d+\{,\}\d+)t\}\$\.", "Ex4")
CH4, D4, C4, M4, K4 = int(CH4), int(D4), int(C4), int(M4), dec_lu(K4)
F0_LU, T1 = map(int, lu(r"1\. Vérifier que \$f\(0\) = (\d+)\$, puis calculer \$f\((\d+)\)\$ arrondi à \$0\{,\}1\$\.", "Ex4 Q1"))
ok(F0_LU == CH4, "Ex4 Q1 : f(0) = charge au branchement")
ok(lu(r"Calculer \$f'\(0\)\$, puis \$f'\((\d+)\)\$ arrondi à \$0\{,\}01\$\.", "Ex4 Q3")[0] == str(T1), "Ex4 Q3 : même instant qu’à la question 1")
T_FIN, PAS4 = lu(r"Montrer que, pour tout \$t\$ de \$\[0\\,;(\d+)\]\$, \$100 - f\(t \+ (\d+)\) = \\mathrm\{e\}\^\{-1\} \\times", "Ex4 Q4")
T_FIN, PAS4 = int(T_FIN), int(PAS4)
ok(T_FIN + PAS4 == D4, "Ex4 Q4 : t + 20 reste dans [0 ; 90]")
S4, = lu(r"quand le niveau atteint \$(\d+)\\,\\%\$\.", "Ex4 Q5")
S4 = int(S4)
ok(re.search(rf"tel que \$f\(t\) \\geqslant {S4}\$, puis donner ce nombre\.", CORPS) is not None, "Ex4 Q5 : même seuil")

# exercice 1
A_EXP = (A1[0] + A2[0], A1[1] + A2[1])
B_EXP = (B_N * B_A[0] - B_D[0], -B_D[1])
X_EQ = Fr(EQ2[1] - EQ1[1], EQ1[0] - EQ2[0])
X_FAUX = Fr(EQ2[1] + EQ1[1], EQ1[0] - EQ2[0])          # erreur : « 4x − x = 8 − 7 »
DELTA1 = IN_B ** 2 + 4 * IN_C
RD = math.isqrt(DELTA1)
ok(RD * RD == DELTA1, "Ex1 Q4 : discriminant carré parfait")
R1, R2 = Fr(-IN_B - RD, 2), Fr(-IN_B + RD, 2)
ok(sp.solveset(x ** 2 + IN_B * x - IN_C <= 0, x, sp.S.Reals) == sp.Interval(R1, R2), "Ex1 Q4 : ensemble des solutions")
# exercice 2
F2 = (F2_C + F2_A * x) * sp.exp(x)
FP2 = sp.diff(F2, x)
ok(sp.simplify(FP2 - (F2_C + F2_A + F2_A * x) * sp.exp(x)) == 0, "Ex2 : dérivée")
XM = Fr(-(F2_C + F2_A), F2_A)
X0 = Fr(-F2_C, F2_A)
ok(sp.solveset(FP2, x, sp.S.Reals) == sp.FiniteSet(sp.Rational(XM.numerator, XM.denominator)) and F2_A < 0, "Ex2 : f′ s’annule une fois, f croît puis décroît")
FMAX = F2.subs(x, sp.Rational(XM.numerator, XM.denominator))
TAN2 = (FP2.subs(x, 0), F2.subs(x, 0))
# exercice 3
E3 = A3 * sp.exp(K3 * x)
E3P = sp.diff(E3, x)
U3 = lambda m: A3 * sp.exp(K3 * m)
Q3 = sp.exp(K3)
BAISSE3 = 1 - Q3
N3 = next(m for m in range(D3 + 1) if U3(m) < S3)
N_LIM = sp.log(sp.Rational(A3, S3)) / (-K3)
ok(N3 == math.ceil(float(N_LIM)) and U3(N3 - 1) >= S3, "Ex3 Q4 : première profondeur, par boucle")
# exercice 4
F4 = C4 - M4 * sp.exp(K4 * t)
FP4 = sp.diff(F4, t)
ok(F4.subs(t, 0) == CH4, "Ex4 : f(0) = charge au branchement")
TAN4 = (FP4.subs(t, 0), F4.subs(t, 0))
T_PLEIN = (C4 - TAN4[1]) / TAN4[0]
ok(K4 * PAS4 == -1 and sp.simplify((C4 - F4.subs(t, t + PAS4)) - sp.exp(-1) * (C4 - F4)) == 0, "Ex4 Q4 : charge manquante divisée par e")
MANQ = [M4 * sp.exp(K4 * j * PAS4) for j in range(4)]
T_SEUIL = next(m for m in range(D4 + 1) if F4.subs(t, m) >= S4)
T_LIM = sp.log(sp.Rational(M4, C4 - S4)) / (-K4)
ok(T_SEUIL == math.ceil(float(T_LIM)), "Ex4 Q5 : premier entier, par boucle")

# ---------------------------------------------------------------- 1. Chaque relation de la page
R_ = lambda v: sp.Rational(v.numerator, v.denominator) if isinstance(v, Fr) else sp.nsimplify(v)
DOMAINES = {0: sp.Interval(-10, 10), 1: sp.Interval(-10, 10), 2: sp.Interval(-10, 10), 3: sp.Interval(0, D3), 4: sp.Interval(0, D4)}
VAR = {0: x, 1: x, 2: x, 3: x, 4: t}
for q in range(6):
    CTX[(1, q)] = {"_var": x}
    CTX[(2, q)] = {"_var": x, "f": (F2, x)}
    CTX[(3, q)] = {"_var": x, "E": (E3, x), "SUITE": U3, "q": Q3}
    CTX[(4, q)] = {"_var": t, "f": (F4, t)}
for q_ in (0, 1, 2):
    CTX[(1, q_)]["A"] = sp.exp(A1[0] * x + A1[1]) * sp.exp(A2[0] * x + A2[1])
    CTX[(1, q_)]["B"] = sp.exp(B_N * B_A[0] * x) / sp.exp(B_D[0] * x + B_D[1])
CTX[(1, 4)].update({"DELTA": DELTA1, "XUN": R_(R1), "XDEUX": R_(R2), "p": (x ** 2 + IN_B * x - IN_C, x)})
CTX[(2, 1)].update({"u": (F2_C + F2_A * x, x), "v": (sp.exp(x), x)})
CTX[(0, 0)] = {"_var": x}

# ensembles de solutions attendus : c = correction, a = erreur fréquente, e = énoncé
I_ = sp.Interval
ENS = {
    (1, 3, "c"): [sp.FiniteSet(R_(X_EQ))],
    (1, 4, "c"): [I_(R_(R1), R_(R2))],
    (1, 0, "e"): [sp.FiniteSet(R_(X_EQ)), I_(R_(R1), R_(R2))],
    (1, 1, "c"): [sp.FiniteSet(0)], (1, 1, "a"): [sp.FiniteSet(0)], (1, 2, "a"): [sp.FiniteSet(0)],
    (2, 0, "e"): [sp.FiniteSet(R_(X0))],
    (2, 2, "c"): [I_.Ropen(-10, R_(XM)), I_.Lopen(R_(XM), 10)],
    (2, 4, "c"): [sp.FiniteSet(R_(X0)), I_.Ropen(-10, R_(X0)), I_.Lopen(R_(X0), 10)],
    (3, 4, "c"): [I_(0, N_LIM)],
    (4, 0, "e"): [I_(T_LIM, D4)],
    (4, 3, "c"): [sp.FiniteSet(T_PLEIN)],
    (4, 5, "c"): [I_.Ropen(0, T_LIM), I_(T_LIM, D4)],
}
# valeurs données à une lettre (« pour x = 0 », « donc x = 5 », « ici k = −0,15 »)
VALEURS = {
    (1, 1, "c"): {"x": {0}}, (1, 1, "a"): {"x": {0}}, (1, 2, "a"): {"x": {0}}, (1, 4, "a"): {"x": {0}},
    (1, 3, "c"): {"x": {R_(X_EQ)}}, (1, 3, "a"): {"x": {R_(X_FAUX)}},
    (2, 1, "a"): {"x": {0}}, (2, 3, "c"): {"a": {0}}, (2, 4, "c"): {"x": {R_(X0)}}, (2, 4, "a"): {"x": {-10}},
    (3, 2, "c"): {"k": {K3}}, (4, 2, "c"): {"k": {K4}}, (4, 3, "c"): {"t": {T_PLEIN}}, (4, 4, "a"): {"t": {0}},
}
GEN_OK = {"(uv)' = u'v + uv'", "y = f'(a)(x - a) + f(a)", "\\mathrm{e}^{a} = \\mathrm{e}^{b}", "a = b", "\\mathrm{e}^{a} < \\mathrm{e}^{b}", "a < b",
          "\\mathrm{e}^{a} \\leqslant \\mathrm{e}^{b}", "a \\leqslant b", "u_n = \\mathrm{e}^{kn}"}
OPS = r"(\\neq|\\leqslant|\\geqslant|\\approx|=|<|>)"
stats = {"nombres": 0, "identites": 0, "equations": 0, "inequations": 0, "approx": 0, "comparaisons": 0, "valeurs": 0,
         "generales": 0, "droites": 0, "centrees": 0}
ILLISIBLES, GENERALES = [], set()


def decimales(brut):
    m_ = re.search(r"(\d+)(?:\{,\}(\d+))?\s*$", brut.strip())
    return len(m_.group(2)) if m_ and m_.group(2) else 0


def numerique(e):
    return mpmath.mpf(str(sp.N(e, 50)))


def tirages(e, nb_=10):
    """Valeurs de e en nb_ points tirés au hasard (toutes ses variables)."""
    symb = sorted(e.free_symbols, key=str)
    f_ = sp.lambdify(symb, e, "mpmath")
    rnd = random.Random(7)
    res = []
    for _ in range(nb_):
        res.append(f_(*[mpmath.mpf(rnd.randint(-30, 30)) / 8 + mpmath.mpf(1) / 7 for _ in symb]))
    return res


def identite(d):
    if not d.free_symbols:
        return sp.simplify(d) == 0
    return all(abs(v) < mpmath.mpf(10) ** -25 for v in tirages(d, 12))


def vrai(g, op, d, z):
    gv, dv = g, d
    diff = gv - dv
    if op == "=":
        return diff == 0
    if op == "\\neq":
        return diff != 0
    return {"<": diff < 0, ">": diff > 0, "\\leqslant": diff <= 0, "\\geqslant": diff >= 0}[op]


def ensemble_vrai(g, op, d, var, dom, attendu):
    """La relation g op d (en var) est vraie exactement sur l'ensemble attendu (points de contrôle + bords)."""
    a0, b0 = float(dom.inf), float(dom.sup)
    pts = [sp.Rational(round(a0 * 64 + (b0 - a0) * 64 * i / 240), 64) for i in range(241)]
    bords = set()
    for s_ in [attendu]:
        for z in ([s_.inf, s_.sup] if isinstance(s_, sp.Interval) else list(s_)):
            bords.add(z)
    for z in bords:
        if not z.is_finite:
            continue
        if z.is_Rational:
            pts.append(z)
        zr = z if z.is_Rational else sp.Rational(str(sp.N(z, 40)))
        pts += [zr + sp.Rational(1, 10 ** 6), zr - sp.Rational(1, 10 ** 6)]
    gl = sp.lambdify(var, g - d, "mpmath")
    for z in pts:
        if not dom.contains(z):
            continue
        if z.is_Rational and z in bords:
            ecart = sp.simplify((g - d).subs(var, z))
            val = vrai(ecart, op, 0, z)
        else:
            ecart = gl(mpmath.mpf(z.p) / z.q)
            val = vrai(ecart, op, 0, z) if op not in ("=", "\\neq") else (abs(ecart) < mpmath.mpf(10) ** -30) == (op == "=")
        if bool(val) != bool(attendu.contains(z) == sp.true):
            return False
    return True


def relation(brut, k, q, zone, ou):
    brut = brut.strip()
    if brut in GEN_OK:
        stats["generales"] += 1
        GENERALES.add(brut)
        return
    if not re.search(OPS, brut) or re.search(r"\\mathbb|\\mapsto|\\in\b|\\cup|\\\{|;| : ", brut):
        return
    morceaux = re.split(OPS, brut)
    membres, ops = morceaux[0::2], morceaux[1::2]
    if any(not m_.strip() for m_ in membres):
        ok(False, f"{ou} : membre vide « {brut} »")
        return
    if len(ops) == 1 and ops[0] == "=" and membres[0].strip() in ("x", "t", "a", "k"):
        val = vers_sympy(membres[1], k, q)
        stats["valeurs"] += 1
        permis = VALEURS.get((k, q, zone), {}).get(membres[0].strip(), set())
        ok(isinstance(val, sp.Expr) and not val.free_symbols and any(sp.simplify(val - p_) == 0 for p_ in permis),
           f"{ou} : valeur non prévue « {brut} » (prévues : {permis})")
        return
    vals = [vers_sympy(m_, k, q) for m_ in membres]
    if any(v is None for v in vals):
        ILLISIBLES.append(f"{ou} : {brut}")
        return
    ref = None
    for i, op in enumerate(ops):
        g, d = vals[i], vals[i + 1]
        if isinstance(g, str) or isinstance(d, str):
            stats["droites"] += 1
            continue
        libres = (g - d).free_symbols
        if op == "\\approx":
            stats["approx"] += 1
            base = ref if ref is not None else g
            ok(not base.free_symbols and not d.free_symbols
               and abs(numerique(base) - numerique(d)) <= mpmath.mpf(5) / 10 ** (decimales(membres[i + 1]) + 1) + mpmath.mpf(10) ** -20,
               f"{ou} : valeur approchée fausse « {brut} » ({sp.N(base, 8) if not base.free_symbols else base})")
            continue
        if ref is None or op == "=":
            ref = g if ref is None else ref
        if not libres:
            if op == "=":
                stats["nombres"] += 1
                ok(sp.simplify(g - d) == 0, f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} ≠ {membres[i + 1].strip()})")
            else:
                stats["comparaisons"] += 1
                ok(vrai(numerique(g) - numerique(d), op, 0, None) if op != "\\neq" else sp.simplify(g - d) != 0,
                   f"{ou} : comparaison fausse « {brut} »")
            continue
        if op == "=" and identite(g - d):
            stats["identites"] += 1
            continue
        if len(libres) != 1:
            ok(False, f"{ou} : relation fausse ou non prévue « {brut} » ({membres[i].strip()} {op} {membres[i + 1].strip()})")
            continue
        var = next(iter(libres))
        dom = DOMAINES[k] if var != n else DOMAINES[3]
        attendus = ENS.get((k, q, zone), []) + [dom]
        stats["equations" if op == "=" else "inequations"] += 1
        ok(any(ensemble_vrai(g, op, d, var, dom, s_) for s_ in attendus),
           f"{ou} : « {membres[i].strip()} {op} {membres[i + 1].strip()} » n’a pas l’ensemble de solutions attendu {ENS.get((k, q, zone))}")


def sans_guillemets(txt):
    return re.sub(r"«[^»]*»", " ", txt)


def chaines(centree):
    c = centree.strip()
    ok(c.startswith("\\begin{aligned}") and c.endswith("\\end{aligned}"), f"formule centrée sans aligned : « {c[:60]} »")
    c = c.removeprefix("\\begin{aligned}").removesuffix("\\end{aligned}")
    res = []
    for ligne in c.split("\\\\"):
        l_ = " ".join(ligne.replace("&", " ").split())
        if res and re.match(r"(=|\\neq|\\leqslant|\\geqslant|<|>|\\approx)", l_):
            res[-1] += " " + l_
        else:
            res.append(l_)
    return res


def parcourir(txt, k, q, zone, ou):
    txt = sans_guillemets(re.sub(r"```.*?```", " ", txt, flags=re.S))
    for m_ in re.finditer(r"\$\$(.+?)\$\$|\$([^$]+)\$", txt, re.S):
        if m_.group(1) is not None:
            stats["centrees"] += 1
            for ch in chaines(m_.group(1)):
                relation(ch, k, q, zone, ou)
        else:
            ok("\n\n" not in m_.group(2), f"{ou} : formule ouverte et jamais fermée")
            relation(" ".join(m_.group(2).split()), k, q, zone, ou)


tete_page, *reste_page = re.split(r"^## Exercice ", CORPS, flags=re.M)
parcourir(tete_page, 0, 0, "c", "introduction")
EXOS = {}
for bloc_ex in reste_page:
    k = int(bloc_ex.split(" ", 1)[0])
    EXOS[k] = bloc_ex
    enonce, corrige = bloc_ex.split("[CORRECTION]", 1)
    parcourir(enonce, k, 0, "e", f"Ex{k} énoncé")
    for qq in re.split(r"^#### Question ", corrige.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        q = int(qq.split(" ", 1)[0])
        corps_q, _, att = qq.partition("::: attention Erreur fréquente")
        parcourir(corps_q, k, q, "c", f"Ex{k} Q{q}")
        parcourir(att, k, q, "a", f"Ex{k} Q{q} erreur")
ok(sorted(EXOS) == [1, 2, 3, 4], "exercices 1 à 4")
ok(GENERALES == GEN_OK, f"formules générales : {GEN_OK - GENERALES} absentes")
ok(not ILLISIBLES, f"formules illisibles : {ILLISIBLES}")
NB_PAGE = dict(stats)
ok(stats["nombres"] >= 90 and stats["identites"] >= 16 and stats["equations"] >= 14 and stats["inequations"] >= 26 and stats["approx"] >= 23
   and stats["valeurs"] >= 16 and stats["centrees"] == 12, f"relations lues : {stats}")


# ---------------------------------------------------------------- 1 bis. Tableaux de signes et de variations, programmes Python
def borne(s, k, q):
    s = s.strip()
    if s in ("-\\infty", "+\\infty"):
        return -sp.oo if s[0] == "-" else sp.oo
    return vers_sympy(s, k, q)


def morceaux_questions():
    for k_, bloc_ex in EXOS.items():
        enonce, corrige = bloc_ex.split("[CORRECTION]", 1)
        yield k_, 0, enonce
        for qq in re.split(r"^#### Question ", corrige.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
            yield k_, int(qq.split(" ", 1)[0]), qq


nb_tableaux = 0
for k, q, txt in morceaux_questions():
    for tab in re.findall(r"^::: tableau\n(.*?)\n:::$", txt, re.M | re.S):
        nb_tableaux += 1
        lignes = [l_.split(" : ", 1) for l_ in tab.splitlines()]
        ok(lignes[0][0] == str(VAR[k]), f"Ex{k} Q{q} : tableau sans ligne {VAR[k]}")
        xs = [borne(v, k, q) for v in lignes[0][1].split(",")]
        ok(all(isinstance(v, sp.Expr) for v in xs) and xs[0] == -sp.oo and xs[-1] == sp.oo, f"Ex{k} Q{q} : valeurs de x du tableau")
        if not all(isinstance(v, sp.Expr) for v in xs):
            continue
        m = len(xs)
        milieux = [(xs[i] + xs[i + 1]) / 2 if xs[i].is_finite and xs[i + 1].is_finite else (xs[i + 1] - 1 if xs[i] == -sp.oo else xs[i] + 1)
                   for i in range(m - 1)]
        for nom, contenu in lignes[1:]:
            e = vers_sympy(nom, k, q)
            ok(isinstance(e, sp.Expr), f"Ex{k} Q{q} : ligne illisible « {nom} »")
            if not isinstance(e, sp.Expr):
                continue
            v = VAR[k]
            cases = [c_.strip() for c_ in contenu.split(",")]
            if "/" in contenu:                       # ligne de variations
                ok(len(cases) == m, f"Ex{k} Q{q} : {nom} : {len(cases)} cases pour {m} valeurs")
                if len(cases) != m:
                    continue
                sens = [c_.split("/")[0] for c_ in cases]
                for i in range(m - 1):
                    pente = sp.N(sp.diff(e, v).subs(v, milieux[i]))
                    ok((sens[i], sens[i + 1]) in (("-", "+"), ("+", "-")) and (pente > 0) == (sens[i] == "-"),
                       f"Ex{k} Q{q} : {nom} : sens de variation faux entre {xs[i]} et {xs[i + 1]}")
                for i, c_ in enumerate(cases):
                    val = c_.split("/", 1)[1] if "/" in c_ else "??"
                    if xs[i].is_finite:
                        lu_ = vers_sympy(val, k, q)
                        ok(isinstance(lu_, sp.Expr) and sp.simplify(lu_ - e.subs(v, xs[i])) == 0, f"Ex{k} Q{q} : {nom} : valeur fausse en {xs[i]}")
                    else:
                        ok(val == "", f"Ex{k} Q{q} : {nom} : valeur à l’infini")
            else:                                    # ligne de signes
                ok(len(cases) == 2 * m - 1 and cases[0] == "" and cases[-1] == "", f"Ex{k} Q{q} : {nom} : {len(cases)} cases")
                if len(cases) != 2 * m - 1:
                    continue
                for i in range(m - 1):
                    s_ = sp.sign(sp.N(e.subs(v, milieux[i])))
                    ok(cases[2 * i + 1] == ("+" if s_ > 0 else "-"), f"Ex{k} Q{q} : {nom} : signe faux entre {xs[i]} et {xs[i + 1]}")
                for i in range(1, m - 1):
                    zero = sp.simplify(e.subs(v, xs[i])) == 0
                    ok(cases[2 * i] == ("z" if zero else "t"), f"Ex{k} Q{q} : {nom} : en {xs[i]}, « {cases[2 * i]} »")
ok(nb_tableaux == 3, f"{nb_tableaux} tableaux")

CODES_PY = re.findall(r"```python\n(.*?)```", CORPS, re.S)
ok(len(CODES_PY) == 4, f"{len(CODES_PY)} programmes Python")


def lance(code, nom):
    ns = {}
    try:
        exec(code, ns)                       # programmes de la page (boucles bornées par la donnée)
        return ns[nom]()
    except Exception as exc:                 # un programme abîmé ne doit pas arrêter la vérification
        return f"plantage : {exc}"


COND3 = f"{A3} * exp({float(K3)} * n) >= {S3}"
COND4 = f"{C4} - {M4} * exp({float(K4)} * t) < {S4}"
COND4_FAUX = f"{C4} - {M4} * exp({float(K4)} * t) >= {S4}"
if len(CODES_PY) == 4:
    for code_en, code_co, cond, nom, attendu in ((CODES_PY[0], CODES_PY[1], COND3, "profondeur", N3), (CODES_PY[2], CODES_PY[3], COND4, "attente", T_SEUIL)):
        ok("while ........ :" in code_en and code_en.replace("........ ", cond) == code_co, f"programme {nom} : corrigé ≠ énoncé complété par « {cond} »")
        ok(lance(code_co, nom) == attendu, f"programme {nom} : ne renvoie pas {attendu}")
    ok(lance(CODES_PY[3].replace(COND4, COND4_FAUX), "attente") == 0, "Ex4 Q5 erreur : la condition d’arrêt renvoie 0")


# ---------------------------------------------------------------- 2. Phrases refaites à partir des données
def question(k, q):
    for k_, q_, txt in morceaux_questions():
        if (k_, q_) == (k, q):
            return txt
    return ""


def boite(k, q, nom):
    m_ = re.findall(rf"^::: {re.escape(nom)}\n(.*?)\n:::$", question(k, q), re.S | re.M)
    return m_[0] if len(m_) == 1 else f"{len(m_)} boîtes"


def exact(k, q, nom, attendu, quoi):
    lu_ = boite(k, q, nom)
    ok(lu_ == attendu, f"Ex{k} Q{q} {quoi} : « {lu_} » au lieu de « {attendu} »")


def mono(a, v="x"):
    return v if a == 1 else f"-{v}" if a == -1 else f"{a}{v}"


def aff(a, b, v="x"):
    return mono(a, v) if b == 0 else f"{mono(a, v)} {'+' if b > 0 else '-'} {abs(b)}"


def nbq(v):
    v = Fr(str(sp.Rational(v)))
    return str(v.numerator) if v.denominator == 1 else ("-" if v < 0 else "") + rf"\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def frq(v):
    v = Fr(str(sp.Rational(v)))
    return str(v.numerator) if v.denominator == 1 else ("-" if v < 0 else "") + rf"\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def kq(v):
    v = Fr(str(sp.Rational(v)))
    return str(v.numerator) if v.denominator == 1 else f"{float(v):.10f}".rstrip("0").replace(".", "{,}")


def dv(v, d):
    return f"{float(v):.{d}f}".replace(".", "{,}")


def ex(s):
    return rf"\mathrm{{e}}^{{{s}}}"


E_X = r"\,\mathrm{e}^{x}"
# exercice 1
ok(A1[1] > 0 > A2[1] and A2[0] > 0 and B_D[1] > 0 and EQ1[1] < 0 < EQ2[1] and R1 < 0 < R2, "Ex1 : signes supposés par les phrases")
epingle("Dans tout l’exercice, $x$ désigne un nombre réel. Le schéma rappelle la propriété qui sert à résoudre les équations et les inéquations : "
        "la fonction exponentielle est strictement croissante.\n\n[IMAGE_1]\n\n", "Ex1 énoncé")
epingle(rf"2. Écrire $B = \dfrac{{\left({ex(mono(B_A[0]))}\right)^{B_N}}}{{{ex(aff(*B_D))}}}$ sous la forme $\mathrm{{e}}^{{ax + b}}$." + "\n", "Ex1 énoncé Q2")
exact(1, 1, "methode", r"Pour tous réels $a$ et $b$, $\mathrm{e}^{a} \times \mathrm{e}^{b} = \mathrm{e}^{a + b}$ : pour un produit, on **ajoute** les exposants.",
      "méthode")
exact(1, 1, "etape Ajouter les exposants", f"$$\n\\begin{{aligned}}\n&({aff(*A1)}) + ({aff(*A2)}) \\\\\n&= {mono(A1[0])} + {mono(A2[0])} + {A1[1]} - "
      f"{-A2[1]} \\\\\n&= {aff(*A_EXP)}\n\\end{{aligned}}\n$$", "étape 1")
exact(1, 1, "etape Vérifier avec x = 0", f"Pour $x = 0$ : $A = {ex(A1[1])} \\times {ex(A2[1])} = {ex(A1[1] + A2[1])}$, et "
      f"$\\mathrm{{e}}^{{{A_EXP[0]} \\times 0 + {A_EXP[1]}}} = {ex(A_EXP[1])}$ : les deux écritures donnent la même valeur.", "étape 2")
exact(1, 1, "resultat", f"$A = {ex(aff(*A_EXP))}$.", "résultat")
exact(1, 1, "attention Erreur fréquente", f"Multiplier les exposants : « ${ex('(' + aff(*A1) + ')(' + aff(*A2) + ')')}$ » est faux. Pour $x = 0$, cette "
      f"écriture donne ${ex(A1[1] * A2[1])}$, alors que $A = {ex(A1[1])} \\times {ex(A2[1])} = {ex(A1[1] + A2[1])}$.", "erreur")
P6 = mono(B_N * B_A[0])
exact(1, 2, "methode", r"$\left(\mathrm{e}^{a}\right)^n = \mathrm{e}^{na}$ : pour une puissance, on **multiplie** l’exposant par $n$. "
      r"$\dfrac{\mathrm{e}^{a}}{\mathrm{e}^{b}} = \mathrm{e}^{a - b}$ : pour un quotient, on **soustrait** l’exposant du dénominateur, écrit entre "
      "parenthèses.", "méthode")
exact(1, 2, "etape La puissance", f"$\\left({ex(mono(B_A[0]))}\\right)^{B_N} = \\mathrm{{e}}^{{{B_N} \\times {mono(B_A[0])}}} = {ex(P6)}$.", "étape 1")
exact(1, 2, "etape Le quotient", f"$$\n\\begin{{aligned}}\nB &= \\dfrac{{{ex(P6)}}}{{{ex(aff(*B_D))}}} = \\mathrm{{e}}^{{{P6} - ({aff(*B_D)})}} \\\\\n"
      f"&= \\mathrm{{e}}^{{{P6} - {mono(B_D[0])} - {B_D[1]}}} = {ex(aff(*B_EXP))}\n\\end{{aligned}}\n$$", "étape 2")
exact(1, 2, "resultat", f"$B = {ex(aff(*B_EXP))}$.", "résultat")
exact(1, 2, "attention Erreur fréquente", f"Oublier les parenthèses : « ${P6} - {mono(B_D[0])} + {B_D[1]} = {aff(B_EXP[0], B_D[1])}$ » donne "
      f"${ex(aff(B_EXP[0], B_D[1]))}$, ce qui est faux. Pour $x = 0$, on a $B = \\dfrac{{1}}{{{ex(B_D[1])}}} = {ex(-B_D[1])}$, et non ${ex(B_D[1])}$.", "erreur")
exact(1, 3, "methode", r"La fonction exponentielle est strictement croissante, donc $\mathrm{e}^{a} = \mathrm{e}^{b}$ équivaut à $a = b$ : on **égale les "
      "exposants**, puis on résout l’équation du premier degré obtenue.", "méthode")
exact(1, 3, "etape Égaler les exposants", f"${ex(aff(*EQ1))} = {ex(aff(*EQ2))}$ équivaut à ${aff(*EQ1)} = {aff(*EQ2)}$.", "étape 1")
VX = EQ1[0] * X_EQ + EQ1[1]
exact(1, 3, "etape Résoudre et vérifier", f"${mono(EQ1[0])} - {mono(EQ2[0])} = {EQ2[1]} + {-EQ1[1]}$, soit ${mono(EQ1[0] - EQ2[0])} = {EQ2[1] - EQ1[1]}$, donc "
      f"$x = {nbq(X_EQ)}$. Vérification : $\\mathrm{{e}}^{{{EQ1[0]} \\times {nbq(X_EQ)} - {-EQ1[1]}}} = {ex(nbq(VX))}$ et "
      f"$\\mathrm{{e}}^{{{nbq(X_EQ)} + {EQ2[1]}}} = {ex(nbq(X_EQ + EQ2[1]))}$.", "étape 2")
exact(1, 3, "resultat", f"L’équation a une seule solution : $S = \\{{{nbq(X_EQ)}\\}}$.", "résultat")
exact(1, 3, "attention Erreur fréquente", f"Mal changer les termes de membre : « ${mono(EQ1[0])} - {mono(EQ2[0])} = {EQ2[1]} - {-EQ1[1]}$ » donne "
      f"$x = {nbq(X_FAUX)}$, qui ne convient pas. Pour $x = {nbq(X_FAUX)}$, l’exposant ${aff(*EQ1)}$ vaut ${nbq(EQ1[0] * X_FAUX + EQ1[1])}$ et l’exposant "
      f"${aff(*EQ2)}$ vaut ${nbq(EQ2[0] * X_FAUX + EQ2[1])}$ : ils ne sont pas égaux.", "erreur")
TRI = f"{IN_E} - {IN_C}"
exact(1, 4, "methode", r"$\mathrm{e}^{a} \leqslant \mathrm{e}^{b}$ équivaut à $a \leqslant b$ : on compare les exposants **sans changer le sens** de "
      "l’inégalité. On obtient une inéquation du second degré, que l’on résout avec le signe d’un trinôme.", "méthode")
exact(1, 4, "etape Comparer les exposants", f"${ex(IN_E)} \\leqslant {ex(IN_C)}$ équivaut à ${IN_E} \\leqslant {IN_C}$, soit ${TRI} \\leqslant 0$.", "étape 1")
exact(1, 4, "etape Les racines du trinôme", f"$$\n\\begin{{aligned}}\n\\Delta &= ({IN_B})^2 - 4 \\times 1 \\times (-{IN_C}) \\\\\n"
      f"&= {IN_B ** 2} + {4 * IN_C} = {DELTA1}\n\\end{{aligned}}\n$$\n\nDonc "
      f"$x_1 = \\dfrac{{{-IN_B} - {RD}}}{{2}} = {nbq(R1)}$ et $x_2 = \\dfrac{{{-IN_B} + {RD}}}{{2}} = {nbq(R2)}$.", "étape 2")
exact(1, 4, "etape Le signe du trinôme", f"Notons $p(x) = {TRI}$. Le coefficient de $x^2$ vaut $1 > 0$ : $p(x)$ est négatif entre ses racines et positif "
      "à l’extérieur.",
      "étape 3")
exact(1, 4, "tableau", f"x : -\\infty, {nbq(R1)}, {nbq(R2)}, +\\infty\np(x) : , +, z, -, z, +,", "tableau")
exact(1, 4, "resultat", f"$S = [{nbq(R1)}\\,;{nbq(R2)}]$.", "résultat")
exact(1, 4, "attention Erreur fréquente", f"Prendre l’extérieur des racines : « $\\left]-\\infty\\,;{nbq(R1)}\\right] \\cup \\left[{nbq(R2)}\\,;+\\infty\\right[$ » "
      f"est faux. Pour $x = 0$, on a $\\mathrm{{e}}^{{0}} = 1 \\leqslant {ex(IN_C)}$ : $0$ est solution, alors qu’il n’est pas dans cet ensemble.", "erreur")
# exercice 2
ok(F2_A < 0 < F2_C + F2_A and XM > 0, "Ex2 : signes supposés par les phrases")
U2, UP2 = f"{F2_C} - {mono(-F2_A)}", f"{F2_C + F2_A} - {mono(-F2_A)}"
FM_C = F2_C + F2_A * XM
epingle("On note $\\mathcal{C}_f$ sa courbe représentative, tracée ci-dessous.\n\n[IMAGE_6]\n\n", "Ex2 énoncé")
epingle(f"1. Montrer que, pour tout réel $x$, $f'(x) = ({UP2}){E_X}$.\n", "Ex2 énoncé Q1")
epingle("2. Étudier le signe de $f'(x)$, puis dresser le tableau de variations de $f$. Donner la valeur exacte du maximum de $f$, puis une valeur "
        "approchée à $0{,}01$ près.\n", "Ex2 énoncé Q2")
epingle("3. Déterminer une équation de la tangente $T$ à $\\mathcal{C}_f$ au point d’abscisse $0$.\n", "Ex2 énoncé Q3")
epingle("4. Résoudre l’équation $f(x) = 0$, puis donner le signe de $f(x)$ selon les valeurs de $x$.\n", "Ex2 énoncé Q4")
exact(2, 1, "methode", f"$f$ est un produit $uv$ avec $u(x) = {U2}$ et $v(x) = \\mathrm{{e}}^{{x}}$. On applique $(uv)' = u'v + uv'$, en se souvenant que "
      "la fonction exponentielle est sa propre dérivée, puis on factorise par $\\mathrm{e}^{x}$.", "méthode")
exact(2, 1, "etape Dériver u et v", f"$u'(x) = {F2_A}$ et $v'(x) = \\mathrm{{e}}^{{x}}$.", "étape 1")
exact(2, 1, "etape Appliquer la formule et factoriser", f"$$\n\\begin{{aligned}}\nf'(x) &= {F2_A}{E_X} + ({U2}){E_X} \\\\\n"
      f"&= ({F2_A} + {U2}){E_X} \\\\\n&= ({UP2}){E_X}\n\\end{{aligned}}\n$$", "étape 2")
exact(2, 1, "resultat", f"Pour tout réel $x$, $f'(x) = ({UP2}){E_X}$.", "résultat")
exact(2, 1, "attention Erreur fréquente", f"Dériver chaque facteur et multiplier : « $(uv)' = u'v'$ » donne ${F2_A}{E_X}$, ce qui est faux. Pour $x = 0$, "
      f"on obtiendrait « $f'(0) = {F2_A} < 0$ », alors que $f'(0) = {F2_C + F2_A}$ : la courbe monte en $0$.", "erreur")
EM = f"\\mathrm{{e}}^{{{frq(XM)}}}"
exact(2, 2, "methode", f"Pour tout réel $x$, $\\mathrm{{e}}^{{x}} > 0$ : $f'(x)$ a le signe de ${UP2}$. Là où $f' > 0$, $f$ est croissante ; là où $f' < 0$, "
      "elle est décroissante.", "méthode")
exact(2, 2, "etape Signe de f′(x)", f"${UP2} > 0$ équivaut à $x < {nbq(XM)}$. Donc $f'(x) > 0$ sur $\\left]-\\infty\\,;{nbq(XM)}\\right[$, $f'(x) < 0$ sur "
      f"$\\left]{nbq(XM)}\\,;+\\infty\\right[$, et $f'\\left({nbq(XM)}\\right) = 0$.", "étape 1")
exact(2, 2, "etape Le maximum", f"$$\n\\begin{{aligned}}\nf\\left({nbq(XM)}\\right) &= \\left({F2_C} - {-F2_A} \\times {nbq(XM)}\\right){EM} \\\\\n"
      f"&= {nbq(FM_C)}\\,{EM} \\approx {dv(FMAX, 2)}\n\\end{{aligned}}\n$$",
      "étape 2")
exact(2, 2, "tableau", f"x : -\\infty, {frq(XM)}, +\\infty\nf'(x) : , +, z, -,\nf(x) : -/, +/{nbq(FM_C)}{EM}, -/", "tableau")
exact(2, 2, "resultat", f"$f$ est croissante sur $\\left]-\\infty\\,;{nbq(XM)}\\right]$ et décroissante sur $\\left[{nbq(XM)}\\,;+\\infty\\right[$. Son maximum vaut "
      f"$f\\left({nbq(XM)}\\right) = {nbq(FM_C)}\\,{EM} \\approx {dv(FMAX, 2)}$.", "résultat")
exact(2, 2, "attention Erreur fréquente", f"Oublier le facteur exponentiel dans la valeur du maximum : « $f\\left({nbq(XM)}\\right) = {F2_C} - {nbq(-F2_A * XM)} = "
      f"{nbq(FM_C)}$ » est faux. Il faut garder ${EM} \\approx {dv(sp.exp(R_(XM)), 2)}$ : $f\\left({nbq(XM)}\\right) = {nbq(FM_C)}\\,{EM} \\approx {dv(FMAX, 2)}$.",
      "erreur")
P2, O2 = TAN2
exact(2, 3, "methode", "La tangente au point d’abscisse $a$ a pour équation $y = f'(a)(x - a) + f(a)$. Ici $a = 0$, et $\\mathrm{e}^{0} = 1$.", "méthode")
exact(2, 3, "etape Calculer f(0) et f′(0)", f"$f(0) = ({F2_C} - 0)\\,\\mathrm{{e}}^{{0}} = {O2}$ et $f'(0) = ({F2_C + F2_A} - 0)\\,\\mathrm{{e}}^{{0}} = {P2}$.", "étape 1")
exact(2, 3, "etape Écrire l’équation", f"$y = {P2}(x - 0) + {O2} = {P2}x + {O2}$.", "étape 2")
exact(2, 3, "resultat", f"$T : y = {P2}x + {O2}$.", "résultat")
exact(2, 3, "attention Erreur fréquente", f"Échanger $f(0)$ et $f'(0)$ : « $y = {O2}x + {P2}$ » est faux. Cette droite passe par le point $(0\\,;{P2})$, alors "
      f"que la tangente passe par le point $A(0\\,;{O2})$ de la courbe, et son coefficient directeur est $f'(0) = {P2}$.", "erreur")
exact(2, 4, "methode", f"Pour tout réel $x$, $\\mathrm{{e}}^{{x}} > 0$ : le produit $({U2}){E_X}$ est nul seulement quand ${U2} = 0$, et il a le signe de ${U2}$.",
      "méthode")
exact(2, 4, "etape Résoudre f(x) = 0", f"$({U2}){E_X} = 0$ équivaut à ${U2} = 0$, car $\\mathrm{{e}}^{{x}} \\neq 0$, soit $x = {nbq(X0)}$.", "étape 1")
exact(2, 4, "etape Le tableau de signes", f"On porte le signe de chaque facteur dans un tableau : $\\mathrm{{e}}^{{x}}$ est toujours positif, donc $f(x)$ a le signe "
      f"de ${U2}$.", "étape 2")
exact(2, 4, "tableau", f"x : -\\infty, {frq(X0)}, +\\infty\n{U2} : , +, z, -,\n\\mathrm{{e}}^{{x}} : , +, t, +,\nf(x) : , +, z, -,", "tableau")
exact(2, 4, "resultat", f"$f(x) = 0$ pour $x = {nbq(X0)}$ seulement. $f(x) > 0$ sur $\\left]-\\infty\\,;{nbq(X0)}\\right[$ et $f(x) < 0$ sur "
      f"$\\left]{nbq(X0)}\\,;+\\infty\\right[$.", "résultat")
exact(2, 4, "attention Erreur fréquente", "Chercher une deuxième solution avec « $\\mathrm{e}^{x} = 0$ » : cette équation n’a aucune solution, car une "
      "exponentielle est toujours strictement positive. Même pour $x = -10$, $\\mathrm{e}^{-10} \\approx 0{,}000045$ est très petit, mais pas nul.", "erreur")
# exercice 3
EK3 = f"\\mathrm{{e}}^{{{kq(K3)}x}}"
V3 = E3.subs(x, X3_PT)
q4 = round(float(Q3), 4)
epingle(f"Dans un lac, l’éclairement reçu à $x$ mètres de profondeur, exprimé en pourcentage de l’éclairement à la surface, est modélisé par la "
        f"fonction $E$ définie sur $[0\\,;{D3}]$ par $E(x) = {A3}\\,{EK3}$.\n\n[IMAGE_11]\n\n", "Ex3 énoncé")
epingle(f"1. Calculer $E(0)$, puis $E({X3_PT})$ arrondi à $0{{,}}1$. Interpréter ces deux valeurs.\n", "Ex3 énoncé Q1")
epingle(f"2. Calculer $E'(x)$. En déduire le sens de variation de $E$ sur $[0\\,;{D3}]$.\n", "Ex3 énoncé Q2")
epingle(f"3. Pour tout entier $n$ de $0$ à ${D3}$, on pose $u_n = E(n)$. Montrer que la suite $(u_n)$ est géométrique et préciser sa raison. De quel "
        f"pourcentage l’éclairement diminue-t-il à chaque mètre de descente, arrondi à $0{{,}}1\\,\\%$ ?\n", "Ex3 énoncé Q3")
epingle(f"4. Une algue a besoin d’au moins ${S3}\\,\\%$ de l’éclairement de la surface pour pousser. Compléter la fonction Python suivante pour qu’elle "
        f"renvoie la première profondeur entière où l’éclairement est inférieur à ${S3}\\,\\%$. En déduire la profondeur maximale, en mètres entiers, où "
        f"l’algue peut pousser.\n\n```python\nfrom math import exp\n\ndef profondeur():\n    n = 0\n    while ........ :\n        n = n + 1\n    return n\n```\n",
        "Ex3 énoncé Q4")
exact(3, 1, "methode", f"On remplace $x$ par $0$, puis par ${X3_PT}$, dans $E(x) = {A3}\\,{EK3}$, en calculant d’abord l’exposant. On se souvient que "
      "$\\mathrm{e}^{0} = 1$.", "méthode")
exact(3, 1, "etape À la surface", f"$E(0) = {A3}\\,\\mathrm{{e}}^{{0}} = {A3} \\times 1 = {A3}$.", "étape 1")
exact(3, 1, f"etape À {X3_PT} mètres", f"$$\n\\begin{{aligned}}\nE({X3_PT}) &= {A3}\\,\\mathrm{{e}}^{{{kq(K3)} \\times {X3_PT}}} \\\\\n"
      f"&= {A3}\\,{ex(kq(K3 * X3_PT))} \\approx {dv(V3, 1)}\n\\end{{aligned}}\n$$",
      "étape 2")
exact(3, 1, "resultat", f"$E(0) = {A3}$ : à la surface, on reçoit ${A3}\\,\\%$ de l’éclairement. $E({X3_PT}) \\approx {dv(V3, 1)}$ : à ${X3_PT}$ mètres de "
      f"profondeur, il ne reste qu’environ ${dv(V3, 1)}\\,\\%$ de l’éclairement de la surface.", "résultat")
exact(3, 1, "attention Erreur fréquente", f"Calculer ${ex(kq(K3))}$ puis multiplier par ${X3_PT}$ : « ${A3} \\times {ex(kq(K3))} \\times {X3_PT} \\approx "
      f"{dv(A3 * sp.exp(K3) * X3_PT, 1)}$ » est faux. Un pourcentage de l’éclairement de surface ne peut pas dépasser ${A3}$ : l’exposant est "
      f"${kq(K3)} \\times {X3_PT} = {kq(K3 * X3_PT)}$.", "erreur")
ok(A3 * sp.exp(K3) * X3_PT > A3, "Ex3 Q1 erreur : plus de 100 %")
exact(3, 2, "methode", f"Pour tout réel $k$, la dérivée de $x \\mapsto \\mathrm{{e}}^{{kx}}$ est $x \\mapsto k\\,\\mathrm{{e}}^{{kx}}$. Ici $k = {kq(K3)}$, et le "
      f"facteur ${A3}$ se garde. On étudie ensuite le signe de $E'(x)$.", "méthode")
exact(3, 2, "etape Dériver", f"$$\n\\begin{{aligned}}\nE'(x) &= {A3} \\times ({kq(K3)})\\,{EK3} \\\\\n&= {kq(A3 * K3)}\\,{EK3}\n\\end{{aligned}}\n$$", "étape 1")
exact(3, 2, "etape Le signe de E′(x)", f"Pour tout $x$, ${EK3} > 0$, donc $E'(x) = {kq(A3 * K3)}\\,{EK3} < 0$.", "étape 2")
exact(3, 2, "resultat", f"$E'(x) = {kq(A3 * K3)}\\,{EK3} < 0$ : la fonction $E$ est strictement décroissante sur $[0\\,;{D3}]$. Plus on descend, moins il y a "
      "de lumière.", "résultat")
exact(3, 2, "attention Erreur fréquente", f"Oublier le facteur $k$ : « $E'(x) = {A3}\\,{EK3}$ » est faux. Cette expression est positive : elle donnerait une "
      f"fonction croissante, alors que la lumière ne peut pas augmenter avec la profondeur. En $0$, la pente vaut $E'(0) = {kq(A3 * K3)}$, et non ${A3}$.", "erreur")
exact(3, 3, "methode", f"On exprime $u_{{n+1}}$ en fonction de $u_n$. Comme $\\mathrm{{e}}^{{a + b}} = \\mathrm{{e}}^{{a}} \\times \\mathrm{{e}}^{{b}}$, on sépare "
      f"l’exposant ${kq(K3)}(n + 1) = {kq(K3)}n - {kq(-K3)}$ en deux.", "méthode")
exact(3, 3, "etape Exprimer u(n+1)", f"$$\n\\begin{{aligned}}\nu_{{n+1}} &= {A3}\\,{ex(kq(K3) + '(n + 1)')} \\\\\n&= {A3}\\,{ex(kq(K3) + 'n')} \\times {ex(kq(K3))} \\\\\n"
      f"&= {ex(kq(K3))} \\times u_n\n\\end{{aligned}}\n$$", "étape 1")
exact(3, 3, "etape La raison et le pourcentage", f"$(u_n)$ est géométrique de premier terme $u_0 = {A3}$ et de raison $q = {ex(kq(K3))} \\approx {dv(q4, 4)}$. "
      f"Multiplier par ${dv(q4, 4)} = 1 - {dv(1 - q4, 4)}$ revient à diminuer de ${dv(100 * (1 - q4), 2)}\\,\\%$.", "étape 2")
exact(3, 3, "resultat", f"La suite $(u_n)$ est géométrique de raison ${ex(kq(K3))} \\approx {dv(Q3, 3)}$ et de premier terme $u_0 = {A3}$. À chaque mètre de "
      f"descente, l’éclairement diminue d’environ ${dv(100 * BAISSE3, 1)}\\,\\%$.", "résultat")
exact(3, 3, "attention Erreur fréquente", f"Lire le pourcentage dans l’exposant : « l’éclairement baisse de ${kq(-100 * K3)}\\,\\%$ par mètre » est faux. Le "
      f"nombre ${kq(K3)}$ est le coefficient de $x$, pas le taux : on multiplie par ${ex(kq(K3))} \\approx {dv(Q3, 3)}$, ce qui fait baisser de "
      f"${dv(100 * BAISSE3, 1)}\\,\\%$.", "erreur")
exact(3, 4, "methode", f"La boucle avance de mètre en mètre **tant que** l’algue peut pousser, c’est-à-dire tant que ${A3}\\,{ex(kq(K3) + 'n')} \\geqslant {S3}$. "
      f"Elle s’arrête à la première profondeur entière où l’éclairement passe sous ${S3}\\,\\%$ : l’algue pousse jusqu’à la profondeur entière juste avant.",
      "méthode")
exact(3, 4, "etape Les dernières valeurs", f"$u_{{{N3 - 1}}} = {A3}\\,{ex(kq(K3 * (N3 - 1)))} \\approx {dv(U3(N3 - 1), 2)}$, qui est supérieur ou égal à ${S3}$, et "
      f"$u_{{{N3}}} = {A3}\\,{ex(kq(K3 * N3))} \\approx {dv(U3(N3), 2)}$, qui est inférieur à ${S3}$ : la fonction renvoie ${N3}$.", "étape 2")
exact(3, 4, "resultat", f"La fonction renvoie ${N3}$ : à ${N3}$ mètres, l’éclairement est inférieur à ${S3}\\,\\%$. L’algue peut pousser jusqu’à ${N3 - 1}$ mètres "
      "de profondeur.", "résultat")
exact(3, 4, "attention Erreur fréquente", f"Répondre ${N3}$ mètres : c’est la première profondeur entière où l’éclairement passe sous ${S3}\\,\\%$ "
      f"($u_{{{N3}}} \\approx {dv(U3(N3), 2)}$), donc où l’algue ne pousse plus. La dernière profondeur entière où elle pousse est ${N3 - 1}$ mètres "
      f"($u_{{{N3 - 1}}} \\approx {dv(U3(N3 - 1), 2)}$).", "erreur")
# exercice 4
EK4 = f"\\mathrm{{e}}^{{{kq(K4)}t}}"
V0 = -M4 * K4
VT1 = F4.subs(t, T1)
P4, O4 = TAN4
ok(V0 == P4 and O4 == CH4 and T_PLEIN == T1, "Ex4 : vitesse au départ, tangente pleine au même instant que la question 1")
epingle(f"On branche un téléphone dont la batterie est chargée à ${CH4}\\,\\%$. Le niveau de charge, en pourcentage, $t$ minutes après le branchement, est "
        f"modélisé par la fonction $f$ définie sur $[0\\,;{D4}]$ par $f(t) = {C4} - {M4}\\,{EK4}$.\n\n[IMAGE_16]\n\n", "Ex4 énoncé")
epingle(f"2. Calculer $f'(t)$. En déduire le sens de variation de $f$ sur $[0\\,;{D4}]$.\n", "Ex4 énoncé Q2")
epingle(f"3. Le nombre $f'(t)$ est la vitesse de charge, en pourcentage par minute. Calculer $f'(0)$, puis $f'({T1})$ arrondi à $0{{,}}01$. Déterminer une "
        f"équation de la tangente à la courbe de $f$ au point d’abscisse $0$, puis interpréter.\n", "Ex4 énoncé Q3")
epingle(f"4. On appelle charge manquante la quantité ${C4} - f(t)$. Montrer que, pour tout $t$ de $[0\\,;{T_FIN}]$, ${C4} - f(t + {PAS4}) = "
        f"\\mathrm{{e}}^{{-1}} \\times \\left({C4} - f(t)\\right)$. Interpréter ce résultat.\n", "Ex4 énoncé Q4")
epingle(f"5. Le téléphone signale que la batterie est chargée quand le niveau atteint ${S4}\\,\\%$. Compléter la fonction Python suivante pour qu’elle renvoie "
        f"le premier nombre entier de minutes $t$ tel que $f(t) \\geqslant {S4}$, puis donner ce nombre.\n\n```python\nfrom math import exp\n\ndef attente():\n"
        f"    t = 0\n    while ........ :\n        t = t + 1\n    return t\n```\n", "Ex4 énoncé Q5")
exact(4, 1, "methode", f"On remplace $t$ par $0$, puis par ${T1}$. On calcule d’abord l’exponentielle, puis le produit par ${M4}$, et on soustrait le tout à "
      f"${C4}$ : la multiplication passe avant la soustraction.", "méthode")
exact(4, 1, "etape Au branchement", f"$f(0) = {C4} - {M4}\\,\\mathrm{{e}}^{{0}} = {C4} - {M4} = {CH4}$.", "étape 1")
exact(4, 1, f"etape Après {T1} minutes", f"$$\n\\begin{{aligned}}\nf({T1}) &= {C4} - {M4}\\,\\mathrm{{e}}^{{{kq(K4)} \\times {T1}}} \\\\\n&= {C4} - {M4}\\,"
      f"{ex(kq(K4 * T1))} \\\\\n&\\approx {C4} - {dv(M4 * sp.exp(K4 * T1), 2)} \\approx {dv(VT1, 1)}\n\\end{{aligned}}\n$$", "étape 2")
exact(4, 1, "resultat", f"$f(0) = {CH4}$ : la batterie est bien chargée à ${CH4}\\,\\%$ au branchement. Après ${T1}$ minutes, elle est chargée à environ "
      f"${dv(VT1, 1)}\\,\\%$.", "résultat")
ok((C4 - M4) * sp.exp(K4 * T1) < CH4, "Ex4 Q1 erreur : la batterie se viderait")
exact(4, 1, "attention Erreur fréquente", f"Soustraire avant de multiplier : « $({C4} - {M4})\\,{ex(kq(K4 * T1))} = {C4 - M4}\\,{ex(kq(K4 * T1))} \\approx "
      f"{dv((C4 - M4) * sp.exp(K4 * T1), 1)}$ » est faux, et donnerait une batterie qui se vide pendant la charge. Dans ${C4} - {M4}\\,{ex(kq(K4 * T1))}$, on "
      f"calcule d’abord ${M4}\\,{ex(kq(K4 * T1))} \\approx {dv(M4 * sp.exp(K4 * T1), 2)}$.", "erreur")
exact(4, 2, "methode", f"La dérivée d’une constante est nulle et celle de $t \\mapsto \\mathrm{{e}}^{{kt}}$ est $t \\mapsto k\\,\\mathrm{{e}}^{{kt}}$, avec ici "
      f"$k = {kq(K4)}$. On étudie ensuite le signe de $f'(t)$.", "méthode")
exact(4, 2, "etape Dériver", f"$$\n\\begin{{aligned}}\nf'(t) &= 0 - {M4} \\times ({kq(K4)})\\,{EK4} \\\\\n&= {kq(V0)}\\,{EK4}\n\\end{{aligned}}\n$$", "étape 1")
exact(4, 2, "etape Le signe de f′(t)", f"Pour tout $t$, ${EK4} > 0$, donc $f'(t) = {kq(V0)}\\,{EK4} > 0$.", "étape 2")
exact(4, 2, "resultat", f"$f'(t) = {kq(V0)}\\,{EK4} > 0$ : la fonction $f$ est strictement croissante sur $[0\\,;{D4}]$. La batterie se charge sans arrêt.",
      "résultat")
exact(4, 2, "attention Erreur fréquente", f"Se tromper de signe : « $f'(t) = -{kq(V0)}\\,{EK4}$ » est faux, et ferait croire que la batterie se vide pendant "
      f"la charge. Le produit de deux nombres négatifs est positif : $-{M4} \\times ({kq(K4)}) = {kq(V0)}$.", "erreur")
exact(4, 3, "methode", f"On calcule $f'(0)$ et $f'({T1})$ avec $f'(t) = {kq(V0)}\\,{EK4}$. La tangente au point d’abscisse $0$ a pour équation "
      "$y = f'(0)(t - 0) + f(0)$.", "méthode")
exact(4, 3, "etape Les vitesses", f"$f'(0) = {kq(V0)}\\,\\mathrm{{e}}^{{0}} = {kq(V0)}$ et $f'({T1}) = {kq(V0)}\\,{ex(kq(K4 * T1))} \\approx {dv(FP4.subs(t, T1), 2)}$.",
      "étape 1")
exact(4, 3, "etape La tangente", f"$y = {P4}(t - 0) + {O4} = {P4}t + {O4}$. Elle atteindrait ${C4}$ pour ${P4}t + {O4} = {C4}$, soit $t = {T_PLEIN}$.", "étape 2")
exact(4, 3, "resultat", f"Au branchement, la batterie gagne ${kq(V0)}\\,\\%$ par minute ; après ${T1}$ minutes, seulement ${dv(FP4.subs(t, T1), 2)}\\,\\%$ par "
      f"minute environ : la charge ralentit. La tangente en $0$ a pour équation $y = {P4}t + {O4}$ : à vitesse constante, la batterie serait pleine en "
      f"${T_PLEIN}$ minutes, alors qu’elle n’est qu’à ${dv(F4.subs(t, T_PLEIN), 1)}\\,\\%$.", "résultat")
exact(4, 3, "attention Erreur fréquente", f"Oublier le terme $f(0)$ : « $y = {P4}t$ » est faux. Cette droite passe par l’origine, alors que la batterie est déjà "
      f"chargée à ${CH4}\\,\\%$ au branchement : la tangente passe par le point $(0\\,;{O4})$.", "erreur")
MOTS = {20: "Vingt", 10: "Dix", 30: "Trente"}
exact(4, 4, "methode", f"On exprime ${C4} - f(t)$, puis ${C4} - f(t + {PAS4})$, et on sépare l’exposant avec $\\mathrm{{e}}^{{a + b}} = \\mathrm{{e}}^{{a}} \\times "
      "\\mathrm{e}^{b}$.", "méthode")
exact(4, 4, "etape La charge manquante", f"$$\n\\begin{{aligned}}\n&{C4} - f(t) \\\\\n&= {C4} - \\left({C4} - {M4}\\,{EK4}\\right) \\\\\n&= {M4}\\,{EK4}\n"
      "\\end{aligned}\n$$", "étape 1")
exact(4, 4, f"etape {MOTS.get(PAS4, '??')} minutes plus tard", f"$$\n\\begin{{aligned}}\n&{C4} - f(t + {PAS4}) \\\\\n&= {M4}\\,{ex(kq(K4) + f'(t + {PAS4})')} \\\\\n"
      f"&= {M4}\\,{ex(kq(K4) + 't - 1')} \\\\\n&= \\mathrm{{e}}^{{-1}} \\times {M4}\\,{EK4} \\\\\n&= \\mathrm{{e}}^{{-1}} \\times \\left({C4} - f(t)\\right)\n"
      "\\end{aligned}\n$$", "étape 2")
exact(4, 4, "resultat", f"Pour tout $t$ de $[0\\,;{T_FIN}]$, ${C4} - f(t + {PAS4}) = \\mathrm{{e}}^{{-1}} \\times \\left({C4} - f(t)\\right)$ : toutes les "
      f"${PAS4}$ minutes, la charge manquante est divisée par $\\mathrm{{e}} \\approx 2{{,}}72$. Elle passe de ${M4}$ à environ ${dv(MANQ[1], 1)}$, puis "
      f"${dv(MANQ[2], 1)}$ et ${dv(MANQ[3], 1)}$.", "résultat")
exact(4, 4, "attention Erreur fréquente", f"Transformer une somme d’exposants en différence d’exponentielles : « ${ex(kq(K4) + 't - 1')} = {EK4} - "
      "\\mathrm{e}^{1}$ » est faux. Pour $t = 0$, cela donnerait $1 - \\mathrm{e} \\approx -1{,}72 < 0$, alors que $\\mathrm{e}^{-1} \\approx 0{,}37$ : une "
      "exponentielle est toujours positive.", "erreur")
exact(4, 5, "methode", f"La boucle avance de minute en minute **tant que** le niveau est encore sous ${S4}\\,\\%$, c’est-à-dire tant que "
      f"${C4} - {M4}\\,{EK4} < {S4}$. Elle s’arrête au premier entier $t$ tel que $f(t) \\geqslant {S4}$.", "méthode")
exact(4, 5, "etape Les valeurs autour du seuil", f"$f({T_SEUIL - 1}) = {C4} - {M4}\\,{ex(kq(K4 * (T_SEUIL - 1)))} \\approx {dv(F4.subs(t, T_SEUIL - 1), 2)}$, qui "
      f"est inférieur à ${S4}$, et $f({T_SEUIL}) = {C4} - {M4}\\,{ex(kq(K4 * T_SEUIL))} \\approx {dv(F4.subs(t, T_SEUIL), 2)}$, qui est supérieur ou égal à "
      f"${S4}$ : la fonction renvoie ${T_SEUIL}$.", "étape 2")
exact(4, 5, "resultat", f"La fonction renvoie ${T_SEUIL}$ : le téléphone signale que la batterie est chargée au bout de ${T_SEUIL}$ minutes.", "résultat")
ok(COND4.endswith(f" < {S4}") and COND4_FAUX == COND4.removesuffix(f" < {S4}") + f" >= {S4}", "Ex4 Q5 : condition fausse = condition d’arrêt")
exact(4, 5, "attention Erreur fréquente", f"Écrire la condition d’arrêt au lieu de la condition pour continuer : « `>= {S4}` » au lieu de `< {S4}` à la fin de la "
      f"ligne `while`. Comme $f(0) = {CH4}$, cette condition serait fausse dès le départ : la boucle ne tournerait pas et la fonction renverrait $0$ au "
      f"lieu de ${T_SEUIL}$.", "erreur")
for k_, q_, nom_, cond_ in ((3, 4, "profondeur", COND3), (4, 5, "attente", COND4)):
    v_ = "n" if nom_ == "profondeur" else "t"
    exact(k_, q_, "etape La fonction complétée", f"```python\nfrom math import exp\n\ndef {nom_}():\n    {v_} = 0\n    while {cond_}:\n        {v_} = {v_} + 1\n"
          f"    return {v_}\n```", "programme")
# en-tête, introduction, rappels, titres
epingle("4 exercices corrigés sur la fonction exponentielle en Première : propriétés, équations, dérivée de e^(kx), tangente, suites géométriques et "
        "type bac.", "description", TEXTE)
epingle("Simplifier avec les propriétés de l’exponentielle, résoudre des équations et des inéquations, dériver (ax + b)eˣ et e^(kx), étudier des "
        "variations et une tangente, relier e^(kn) aux suites géométriques : 4 exercices de Première corrigés pas à pas, jusqu’à un type bac sur la "
        "recharge d’une batterie, avec un schéma à chaque question.", "chapo", TEXTE)
epingle("4 exercices : propriétés, dérivée, suites, type bac", "résumé", TEXTE)
epingle("::: conseil Comment travailler avec ces exercices\n- Les exercices vont des **propriétés algébriques** de l’exponentielle jusqu’à un "
        "**exercice type bac**, en passant par l’**étude d’une fonction** et le lien avec les **suites géométriques**.\n- Cherchez chaque exercice "
        "**seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à "
        "éviter.\n- Pour chaque calcul, gardez en tête les deux réflexes du chapitre : **on travaille sur les exposants** (on les ajoute, on les "
        "soustrait, on les égale) et **une exponentielle est toujours strictement positive**.\n:::\n", "conseil")
epingle("::: rappel Les résultats du cours utilisés\n- Pour tous réels $a$ et $b$ et tout entier $n$ : $\\mathrm{e}^{a} \\times \\mathrm{e}^{b} = "
        "\\mathrm{e}^{a + b}$, $\\dfrac{\\mathrm{e}^{a}}{\\mathrm{e}^{b}} = \\mathrm{e}^{a - b}$, $\\mathrm{e}^{-a} = \\dfrac{1}{\\mathrm{e}^{a}}$, "
        "$\\left(\\mathrm{e}^{a}\\right)^n = \\mathrm{e}^{na}$ et $\\mathrm{e}^{0} = 1$.\n- Pour tout réel $x$, $\\mathrm{e}^{x} > 0$.\n- La fonction "
        "exponentielle est **strictement croissante** sur $\\mathbb{R}$ : $\\mathrm{e}^{a} = \\mathrm{e}^{b}$ équivaut à $a = b$, et "
        "$\\mathrm{e}^{a} < \\mathrm{e}^{b}$ équivaut à $a < b$.\n- La fonction exponentielle est sa propre dérivée : $\\left(\\mathrm{e}^{x}\\right)' = "
        "\\mathrm{e}^{x}$. Pour tout réel $k$, la dérivée de $x \\mapsto \\mathrm{e}^{kx}$ est $x \\mapsto k\\,\\mathrm{e}^{kx}$.\n- Dérivée d’un "
        "produit : $(uv)' = u'v + uv'$. Tangente au point d’abscisse $a$ : $y = f'(a)(x - a) + f(a)$.\n- Pour tout réel $k$, la suite définie par "
        "$u_n = \\mathrm{e}^{kn}$ est **géométrique de raison $\\mathrm{e}^{k}$**.\n:::\n", "rappel")
epingle("Le formulaire [exponentielle et logarithme](/ressources-gratuites/formulaires/exponentielle-logarithme/) rassemble les propriétés et les "
        "dérivées, celui des [dérivées](/ressources-gratuites/formulaires/derivees/) les formules de dérivation et celui des "
        "[suites](/ressources-gratuites/formulaires/suites/) les suites géométriques utilisées dans l’exercice 3. Pour revoir la dérivée d’un produit "
        "et les tableaux de variations, voir les [exercices corrigés de dérivation](/ressources-gratuites/exercices-corriges/derivation-premiere/) ; "
        "pour les boucles de seuil, les [exercices corrigés sur les suites](/ressources-gratuites/exercices-corriges/suites-premiere/). Pour aller "
        "plus loin, les [exercices corrigés sur l’exponentielle en Terminale](/ressources-gratuites/exercices-corriges/exponentielle-terminale/) "
        "ajoutent les limites et les croissances comparées.\n", "paragraphe des liens")
TITRES = ["Un produit d’exponentielles", "Une puissance et un quotient", "Une équation", "Une inéquation", "La dérivée d’un produit",
          "Signe de f′ et tableau de variations", "La tangente au point d’abscisse 0", "Le signe de f", "Deux valeurs de l’éclairement",
          "Le sens de variation", "Une suite géométrique", "La profondeur limite de l’algue", "Deux niveaux de charge", "Le sens de variation",
          "La vitesse de charge et la tangente", "La charge manquante", f"Le seuil de {S4} %"]
ok(re.findall(r"^#### Question \d : (.+)$", CORPS, re.M) == TITRES, f"titres des questions : {re.findall(r'^#### Question \d : (.+)$', CORPS, re.M)}")
ETAPES = ["Ajouter les exposants", "Vérifier avec x = 0", "La puissance", "Le quotient", "Égaler les exposants", "Résoudre et vérifier",
          "Comparer les exposants", "Les racines du trinôme", "Le signe du trinôme", "Dériver u et v", "Appliquer la formule et factoriser",
          "Signe de f′(x)", "Le maximum", "Calculer f(0) et f′(0)", "Écrire l’équation", "Résoudre f(x) = 0", "Le tableau de signes", "À la surface",
          f"À {X3_PT} mètres", "Dériver", "Le signe de E′(x)", "Exprimer u(n+1)", "La raison et le pourcentage", "La fonction complétée",
          "Les dernières valeurs", "Au branchement", f"Après {T1} minutes", "Dériver", "Le signe de f′(t)", "Les vitesses", "La tangente",
          "La charge manquante", f"{MOTS.get(PAS4, '??')} minutes plus tard", "La fonction complétée", "Les valeurs autour du seuil"]
ok(re.findall(r"^::: etape (.+)$", CORPS, re.M) == ETAPES, f"titres des étapes : {re.findall(r'^::: etape (.+)$', CORPS, re.M)}")
ok(re.findall(r"^\*([^*\n]+) · (\w[\w ]*) · (\d+) minutes\*$", CORPS, re.M) ==
   [("Propriétés algébriques, équations et inéquations", "Facile", "20"), ("Dérivée d’un produit, tableau de variations, tangente", "Moyen", "25"),
    ("Dérivée de e^(kx), sens de variation, suite géométrique, seuil", "Moyen", "25"), ("Modèle exponentiel, dérivée, tangente, seuil", "Type bac", "45")],
   "sous-titres, niveaux et durées")
FAQ_ATTENDUE = [
    ["Comment simplifier un produit ou un quotient d’exponentielles ?",
     "On ajoute les exposants pour un produit, on les soustrait pour un quotient et on les multiplie pour une puissance : e^a × e^b = e^(a + b), "
     "e^a / e^b = e^(a − b) et (e^a)^n = e^(na). Par exemple, e⁴ × e^(−1) = e³, e⁴ / e^(−1) = e⁵ et (e⁴)² = e⁸."],
    ["Comment résoudre une équation avec des exponentielles ?",
     "On écrit chaque membre sous la forme e^(…), puis on égale les exposants, car e^a = e^b équivaut à a = b. Par exemple, e^(5x − 1) = e^(2x + 8) "
     "donne 5x − 1 = 2x + 8, soit x = 3. Une équation comme e^x = −2 n’a pas de solution, car une exponentielle est toujours strictement positive."],
    ["Quelle est la dérivée de e^(kx) ?",
     "C’est k e^(kx) : on multiplie par le coefficient de x. Par exemple, la dérivée de e^(6x) est 6e^(6x) et celle de 7e^(−0,2x) est −1,4e^(−0,2x). "
     "Pour un produit comme (ax + b)e^x, on utilise la dérivée d’un produit, (uv)′ = u′v + uv′."],
    ["Pourquoi l’exponentielle est-elle toujours positive ?",
     "Pour tout réel x, e^x = (e^(x/2))², qui est un carré, et e^x n’est jamais nul, car e^x × e^(−x) = e⁰ = 1. Donc e^x > 0. C’est ce qui permet de "
     "dire qu’un produit (ax + b)e^x a le signe de ax + b : par exemple, (x − 4)e^x est négatif pour x < 4."],
    ["Quel lien entre la fonction exponentielle et les suites géométriques ?",
     "Pour un réel k, la suite définie par u_n = e^(kn) est géométrique de raison e^k, car e^(k(n + 1)) = e^(kn) × e^k. Par exemple, la suite "
     "u_n = e^(0,2n) a pour raison e^0,2 ≈ 1,221 : elle augmente d’environ 22,1 % à chaque rang."],
    ["Comment trouver un seuil sans logarithme en Première ?",
     "On calcule les termes un par un, à la calculatrice (mode tableau) ou avec une boucle while en Python, jusqu’à franchir le seuil. Par exemple, "
     "pour le premier entier n tel que e^(0,4n) > 50, on trouve e^3,6 ≈ 36,6 pour n = 9 puis e⁴ ≈ 54,6 pour n = 10 : c’est n = 10. En Terminale, "
     "le logarithme donnera la réponse directement."]]
FAQ_LUE = [[q_.replace("\u00a0", " "), r_.replace("\u00a0", " ")] for q_, r_ in INFO["faq"]]
ok(len(FAQ_LUE) == len(FAQ_ATTENDUE), "6 questions dans la FAQ")
for j_, (lue, attendue) in enumerate(zip(FAQ_LUE, FAQ_ATTENDUE)):
    ok(lue == attendue, f"FAQ {j_ + 1} : texte modifié ({lue})")
ok(sp.exp(4) * sp.exp(-1) == sp.exp(3) and sp.exp(4) / sp.exp(-1) == sp.exp(5) and sp.exp(4) ** 2 == sp.exp(8)
   and sp.solveset(sp.Eq(5 * x - 1, 2 * x + 8), x) == sp.FiniteSet(3) and sp.diff(7 * sp.exp(-sp.Rational(1, 5) * x), x) == -sp.Rational(7, 5) * sp.exp(-x / 5)
   and dv(sp.exp(sp.Rational(1, 5)), 3) == "1{,}221" and dv(100 * (sp.exp(sp.Rational(1, 5)) - 1), 1) == "22{,}1"
   and dv(sp.exp(sp.Rational(18, 5)), 1) == "36{,}6" and dv(sp.exp(4), 1) == "54{,}6" and sp.exp(sp.Rational(18, 5)) < 50 < sp.exp(4),
   "FAQ : exemples recalculés")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(Path(os.environ.get("EP_FIGURES", ICI / "figures"))))
try:
    import figures as FIG  # noqa: E402
except Exception as exc:     # le programme refuse de dessiner : la page ne peut pas être publiée
    ok(False, f"figures : le programme des figures refuse de dessiner ({type(exc).__name__} : {str(exc).splitlines()[0][:160]})")
    fin_si_erreur()

ok(FIG.EX1_A == (A1, A2) and FIG.EX1_B == (B_A, B_N, B_D) and FIG.EX1_EQ == (EQ1, EQ2) and FIG.EX1_INEQ == ((1, IN_B), IN_C), "figures : données de l’exercice 1")
ok(FIG.EX2 == (F2_C, F2_A), "figures : données de l’exercice 2")
ok(FIG.EX3 == (A3, Fr(str(K3)), S3, D3), "figures : données de l’exercice 3")
ok(FIG.EX4 == (C4, M4, Fr(str(K4)), S4, D4, PAS4), "figures : données de l’exercice 4")
figs = INFO["figures"]
noms = [f["nom"] for f in figs]
src = Path(FIG.__file__).read_text(encoding="utf-8")
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == noms, "ordre des figures : formulaire.md ≠ figures.py")
ok(len(noms) == 22 and all(n_ in FIG.FIGURES for n_ in noms), "22 figures")
CODES = [FIG.FIGURES[nom] for nom in noms]


def textes(i):
    nom = noms[i]
    return list(FIG.TOUS[nom].textes) if nom in FIG.TOUS else list(FIG.COURBES[nom]["repere"].textes) if nom in FIG.COURBES else []


def graduation(v):
    return f"${nbq(Fr(str(v)))}$" if float(v) == int(float(v)) else f"${kq(v)}$"


Y_EQ = EQ1[0] * X_EQ + EQ1[1]
DONNEES = {   # figures sur un repère : étiquettes, puis graduations, puis légende
    0: (["$a$", "$b$", "$\\mathrm{e}^{a}$", "$\\mathrm{e}^{b}$", "$y = \\mathrm{e}^{x}$"],
        ["si $a < b$, alors $\\mathrm{e}^{a} < \\mathrm{e}^{b}$ : la fonction est strictement croissante"]),
    3: ([f"$({nbq(X_EQ)}\\,;{nbq(Y_EQ)})$", f"$y = {aff(*EQ1)}$", f"$y = {aff(*EQ2)}$"], [f"les deux exposants sont égaux pour $x = {nbq(X_EQ)}$"]),
    4: ([f"$y = {IN_E}$", f"$y = {IN_C}$"], [f"en vert, ${IN_E} \\leqslant {IN_C}$ : $x$ entre ${nbq(R1)}$ et ${nbq(R2)}$"]),
    5: (["$\\mathcal{C}_f$"], []),
    7: ([f"${nbq(XM)}$", f"maximum $\\approx {dv(FMAX, 2)}$"], [f"tangente horizontale en $x = {nbq(XM)}$ : $f'\\left({nbq(XM)}\\right) = 0$"]),
    8: ([f"$A(0\\,;{O2})$", f"$T : y = {P2}x + {O2}$", "$\\mathcal{C}_f$"], []),
    9: ([f"${nbq(X0)}$", "$f(x) > 0$", "$f(x) < 0$"], [f"$f(x) = 0$ seulement pour $x = {nbq(X0)}$"]),
    11: ([f"$(0\\,;{A3})$", f"$({X3_PT}\\,;{dv(V3, 1)})$", "$y = E(x)$"], ["$x$ : profondeur en mètres ; $E(x)$ : éclairement en \\%"]),
    12: ([f"pente $E'(0) = {kq(A3 * K3)}$", "$y = E(x)$"], [f"$E'(x) = {kq(A3 * K3)}\\,{EK3} < 0$ : $E$ est décroissante"]),
    16: ([f"$(0\\,;{CH4})$", f"$({T1}\\,;{dv(VT1, 1)})$", f"${C4}\\,\\%$"], ["$t$ en minutes ; niveau de charge $f(t)$ en \\%"]),
    17: (["$f'(t) > 0$", f"$y = f'(t) = {kq(V0)}\\,{EK4}$"], ["la courbe de $f'$ est au-dessus de l’axe : $f$ est croissante"]),
    18: ([f"${dv(F4.subs(t, T_PLEIN), 1)}$", f"$y = {P4}t + {O4}$", f"${C4}\\,\\%$"], [f"à vitesse constante, la batterie serait pleine en ${T_PLEIN}$ min"]),
}
for i, (dd, ll) in DONNEES.items():
    tx = textes(i)
    r_ = FIG.COURBES[noms[i]]["repere"]
    grads = tx[len(dd):len(tx) - len(ll)]
    permis = [graduation(v) for v in r_.xt] + [graduation(v) for v in r_.yt]
    pos, suite = 0, True
    for g_ in grads:
        while pos < len(permis) and permis[pos] != g_:
            pos += 1
        suite = suite and pos < len(permis)
        pos += 1
    ok(tx[:len(dd)] == dd and tx[len(tx) - len(ll):] == ll if ll else tx[:len(dd)] == dd, f"figure {noms[i]} : textes {tx}")
    ok(suite and len(grads) >= 0.55 * len(permis), f"figure {noms[i]} : graduations {grads} (prévues {permis})")
SCHEMAS = {
    1: [f"${ex(aff(*A1))} \\times {ex(aff(*A2))}$", "on ajoute les exposants", f"$({aff(*A1)}) + ({aff(*A2)}) = {aff(*A_EXP)}$", "on garde la base e",
        f"$A = {ex(aff(*A_EXP))}$", f"pour $x = 0$ : ${ex(A1[1])} \\times {ex(A2[1])} = {ex(A1[1] + A2[1])}$"],
    2: [f"$\\dfrac{{\\left({ex(mono(B_A[0]))}\\right)^{{{B_N}}}}}{{{ex(aff(*B_D))}}}$", f"puissance : on multiplie par ${B_N}$",
        f"$\\dfrac{{{ex(P6)}}}{{{ex(aff(*B_D))}}}$", "quotient : on soustrait", f"${P6} - ({aff(*B_D)}) = {aff(*B_EXP)}$", "on enlève les parenthèses",
        f"$B = {ex(aff(*B_EXP))}$"],
    6: [f"$u(x) = {U2}$", "on dérive", f"$u'(x) = {F2_A}$", "$v(x) = \\mathrm{e}^{x}$", "on dérive", "$v'(x) = \\mathrm{e}^{x}$", "$(uv)' = u'v + uv'$",
        f"$f'(x) = {F2_A}{E_X} + ({U2}){E_X}$", f"$= ({UP2}){E_X}$"],
    10: [f"${m_}$ m" for m_ in range(0, D3 + 1, 10)] + ["profondeur $x$", "surface", "fond du lac"],
    13: [z_ for m_ in range(7) for z_ in (f"${dv(U3(m_), 1) if m_ else A3}$", f"$u_{{{m_}}}$")]
        + [f"$\\times {dv(Q3, 3)}$", f"d’une barre à la suivante : $\\times\\,{ex(kq(K3))} \\approx {dv(Q3, 3)}$"],
    14: [z_ for m_ in range(N3 - 4, N3 + 3) for z_ in (f"${dv(U3(m_), 2)}$", f"${m_}$ m")]
        + [f"${S3}\\,\\%$", f"l’algue pousse jusqu’à ${N3 - 1}$ m ; à ${N3}$ m, $u_{{{N3}}} \\approx {dv(U3(N3), 2)} < {S3}$"],
    15: [f"${CH4}\\,\\%$", "au branchement : $t = 0$ min"],
    19: [z_ for j_ in range(4) for z_ in (f"${dv(MANQ[j_], 1) if j_ else M4}$", f"$t = {j_ * PAS4}$")] + ["$\\div\\,\\mathrm{e}$"] * 3
        + [f"charge manquante ${C4} - f(t)$, toutes les ${PAS4}$ minutes"],
    20: [f"${kq(S4 - Fr(1, 2))}$", f"${S4}$", f"${kq(S4 + Fr(1, 2))}$", f"seuil ${S4}\\,\\%$", f"${dv(F4.subs(t, T_SEUIL - 1), 2)}$", f"$t = {T_SEUIL - 1}$",
         f"${dv(F4.subs(t, T_SEUIL), 2)}$", f"$t = {T_SEUIL}$", f"$f({T_SEUIL - 1}) < {S4}$ et $f({T_SEUIL}) \\geqslant {S4}$ : la fonction renvoie ${T_SEUIL}$"],
}
for i, attendu in SCHEMAS.items():
    ok(textes(i) == attendu, f"figure {noms[i]} : textes {textes(i)} au lieu de {attendu}")
ok(set(DONNEES) | set(SCHEMAS) == set(range(21)), "chaque figure a ses textes refaits")

# courbes : chaque point tracé est sur la bonne fonction
FONCTIONS = {0: {"courbe": sp.exp(x)}, 3: {"courbe": EQ1[0] * x + EQ1[1], "courbe2": EQ2[0] * x + EQ2[1]}, 4: {"courbe": x ** 2 + IN_B * x},
             5: {"courbe": F2}, 7: {"courbe": F2}, 8: {"courbe": F2, "courbe2": P2 * x + O2},
             9: {"otGreenDark, line width=1.35pt": F2, "otRed, line width=1.35pt": F2}, 11: {"courbe": E3}, 12: {"courbe": E3},
             16: {"courbe": F4}, 17: {"courbe": FP4}, 18: {"courbe": F4, "courbe2": P4 * t + O4}}
for i, fns in FONCTIONS.items():
    r_ = FIG.COURBES[noms[i]]["repere"]
    v = t if i >= 16 else x
    ok(sorted(st for st, _ in r_.trace) == sorted(fns), f"figure {noms[i]} : courbes {[st for st, _ in r_.trace]}")
    for st, pts in r_.trace:
        f_ = sp.lambdify(v, fns.get(st, sp.nan), "math")
        ok(all(abs(f_(px) - py) < 2e-3 * max(1, abs(py)) for px, py in pts), f"figure {noms[i]} : la courbe {st} n’est pas la bonne fonction")
    if i in (11, 12, 16, 17, 18):
        ok(min(p_[0] for _, pts in r_.trace[:1] for p_ in pts) >= 0, f"figure {noms[i]} : courbe tracée avant 0")
tr9 = dict(FIG.COURBES[noms[9]]["repere"].trace)
ok(max(p_[0] for p_ in tr9["otGreenDark, line width=1.35pt"]) <= float(X0) + 1e-9 and min(p_[0] for p_ in tr9["otRed, line width=1.35pt"]) >= float(X0) - 1e-9,
   "figure Ex2 Q4 : vert avant la racine, rouge après")
ok(all(F2.subs(x, p_[0]) >= -1e-9 for p_ in tr9["otGreenDark, line width=1.35pt"]) and all(F2.subs(x, p_[0]) <= 1e-9 for p_ in tr9["otRed, line width=1.35pt"][::20]),
   "figure Ex2 Q4 : la partie verte est positive, la rouge négative")
FIN3 = {11: D3, 12: D3, 16: D4, 17: D4, 18: D4}
for i, fin_ in FIN3.items():
    pts = FIG.COURBES[noms[i]]["repere"].trace[0][1] if i != 16 and i != 18 else dict(FIG.COURBES[noms[i]]["repere"].trace)["courbe"]
    ok(abs(pts[-1][0] - fin_) < 1e-6, f"figure {noms[i]} : courbe tracée jusqu’à {pts[-1][0]} au lieu de {fin_}")


def proche(a, b, tol=1e-6):
    return abs(float(a) - float(b)) <= tol


def points(i):
    return [(float(p_[0]), float(p_[1])) for p_ in FIG.COURBES[noms[i]]["repere"].points]


ok(points(0) == [(-0.5, math.exp(-0.5)), (1.5, math.exp(1.5))] and FIG.COURBES[noms[0]]["a"] < FIG.COURBES[noms[0]]["b"], "figure de méthode : a < b sur la courbe")
ok(points(3) == [(float(X_EQ), float(Y_EQ))], "figure Ex1 Q3 : point d’intersection")
ok(points(4) == [(float(R1), IN_C), (float(R2), IN_C)] and FIG.COURBES[noms[4]]["repere"].solutions == [(R1, R2)]
   and FIG.COURBES[noms[4]]["repere"].horizontales == [IN_C], "figure Ex1 Q4 : racines, droite et intervalle des solutions")
ok(len(points(7)) == 1 and proche(points(7)[0][0], XM) and proche(points(7)[0][1], FMAX, 1e-9), "figure Ex2 Q2 : maximum")
seg7 = FIG.COURBES[noms[7]]["repere"].segments
ok(len(seg7) == 1 and proche(seg7[0][1], FMAX, 1e-9) and proche(seg7[0][3], FMAX, 1e-9) and proche((seg7[0][0] + seg7[0][2]) / 2, XM),
   "figure Ex2 Q2 : tangente horizontale au maximum")
ok(points(8) == [(0, float(O2))], "figure Ex2 Q3 : point A")
ok(points(9) == [(float(X0), 0)], "figure Ex2 Q4 : racine")
ok(points(11) == [(0, A3), (X3_PT, float(V3))], "figure Ex3 Q1 : points")
seg12 = FIG.COURBES[noms[12]]["repere"].segments
ok(points(12) == [(0, A3)] and len(seg12) == 1 and seg12[0][:2] == (0, A3) and proche((seg12[0][3] - seg12[0][1]) / (seg12[0][2] - seg12[0][0]), A3 * K3),
   "figure Ex3 Q2 : tangente en 0 de pente E′(0)")
ok(len(points(16)) == 2 and points(16)[0] == (0, CH4) and points(16)[1][0] == T1 and proche(points(16)[1][1], VT1, 1e-9) and FIG.COURBES[noms[16]]["repere"].horizontales == [C4], "figure Ex4 Q1 : points et droite des 100 %")
ok(len(points(18)) == 3 and points(18)[:2] == [(0, CH4), (float(T_PLEIN), C4)] and points(18)[2][0] == float(T_PLEIN)
   and proche(points(18)[2][1], F4.subs(t, T_PLEIN), 1e-9)
   and FIG.COURBES[noms[18]]["repere"].horizontales == [C4], "figure Ex4 Q3 : tangente pleine en 20 min")
tan18 = dict(FIG.COURBES[noms[18]]["repere"].trace)["courbe2"]
ok(proche(tan18[0][0], 0) and proche(tan18[-1][0], T_PLEIN, 1e-4) and proche(tan18[-1][1], C4, 1e-3), "figure Ex4 Q3 : la tangente s’arrête à 100 %")
zone17 = FIG.COURBES[noms[17]]["repere"].zones
ok(len(zone17) == 1 and zone17[0][0] == 0 and zone17[0][1] == D4 and all(b_ == 0 and abs(h_ - float(FP4.subs(t, z_))) < 1e-9 for z_, h_, b_ in zone17[0][2]),
   "figure Ex4 Q2 : zone entre f′ et l’axe")
M_ = {i: FIG.TOUS[noms[i]].mesures for i in SCHEMAS}
ok(M_[1]["exposant"] == A_EXP and M_[2]["exposant"] == B_EXP and M_[6]["derivee"] == (F2_C + F2_A, F2_A), "figures Ex1 et Ex2 Q1 : calculs")
ok(M_[10]["echelle"][1] == D3 and len(re.findall(r"\\fill\[otNavy!\d+\]", CODES[10])) == 6, "figure du lac : profondeurs de 0 à 30 m, six couches")
for i, vals in ((13, [U3(m_) for m_ in range(7)]), (14, [U3(m_) for m_ in range(N3 - 4, N3 + 3)]), (19, MANQ)):
    bars = M_[i]["barres"]
    ok([round(float(v_), 9) for v_, _, _ in bars] == [round(float(v_), 9) for v_ in vals], f"figure {noms[i]} : valeurs des barres")
    ok(all(abs(h_ - float(v_) * M_[i]["echelle"]) < 1e-9 for v_, _, h_ in bars), f"figure {noms[i]} : barres à l’échelle")
ok(abs(M_[13]["raison"] - float(Q3)) < 1e-12, "figure Ex3 Q3 : raison")
ok(M_[14]["profondeurs"] == list(range(N3 - 4, N3 + 3)) and abs(M_[14]["seuil"] - S3 * M_[14]["echelle"]) < 1e-12, "figure Ex3 Q4 : profondeurs et seuil")
ok(len(re.findall(r"\\fill\[otGreen!35\]", CODES[14])) == sum(bool(U3(m_) >= S3) for m_ in range(N3 - 4, N3 + 3))
   and len(re.findall(r"\\fill\[otMuted!20\]", CODES[14])) == sum(bool(U3(m_) < S3) for m_ in range(N3 - 4, N3 + 3)), "figure Ex3 Q4 : barres vertes si l’algue pousse")
ok(M_[15]["charge"] == CH4 and abs(M_[15]["remplissage"] - CH4 / 100) < 1e-12, "figure Ex4 : batterie remplie à 20 %")
ok(M_[19]["temps"] == [j_ * PAS4 for j_ in range(4)] and CODES[19].count("\\div") == 3, "figure Ex4 Q4 : toutes les 20 minutes")
pts20 = M_[20]["points"]
lo20, ech20, x0_20, xs20 = M_[20]["axe"]
ok([p_[0] for p_ in pts20] == [T_SEUIL - 1, T_SEUIL] and all(abs(p_[1] - float(F4.subs(t, p_[0]))) < 1e-9 and abs(p_[2] - (x0_20 + (p_[1] - lo20) * ech20)) < 1e-9
                                                            for p_ in pts20) and abs(xs20 - (x0_20 + (S4 - lo20) * ech20)) < 1e-9, "figure Ex4 Q5 : points à l’échelle")
ok(f"\\fill[otRed] ({FIG.f3(pts20[0][2])},0)" in CODES[20] and f"\\fill[otGreen] ({FIG.f3(pts20[1][2])},0)" in CODES[20]
   or (f"\\fill[{FIG.ROUGE}] ({FIG.f3(pts20[0][2])},0)" in CODES[20] and f"\\fill[{FIG.VERT}] ({FIG.f3(pts20[1][2])},0)" in CODES[20]),
   "figure Ex4 Q5 : rouge sous le seuil, vert au-dessus")
ok(all(th in CODES[21] for th in ("Calculs et équations", "Dérivée et tangente", "La lumière sous l’eau", "Type bac : une batterie", "Fonction exponentielle",
                                  "Exercices corrigés · Première")), "carte : thèmes")
# les schémas des énoncés ne donnent pas les réponses
for i, interdits in ((0, [ex(aff(*A_EXP)), ex(aff(*B_EXP)), f"{nbq(R1)}\\,;{nbq(R2)}"]),
                     (5, [nbq(XM), frq(XM), dv(FMAX, 2), f"{P2}x + {O2}", nbq(X0), "1{,}5", "2{,}5"]),
                     (10, [dv(V3, 1), dv(Q3, 3), f"${N3 - 1}$"]),
                     (15, [dv(VT1, 1), f"${T_SEUIL}$", f"{P4}t + {O4}"])):
    alt_ = figs[i]["alt"].replace("\u00a0", " ")
    for z in interdits:
        ok(z not in " ".join(textes(i)) and z not in CODES[i], f"énoncé : le schéma {noms[i]} affiche {z}")
        ok(z.replace("{,}", ",").replace("$", "") not in alt_ or z == f"${N3 - 1}$", f"énoncé : le texte de l’image {noms[i]} donne {z}")
# textes des images, refaits à partir des données
ea = lambda v: f"{v}".replace("-", "−")
da = lambda v, d: dv(v, d).replace("{,}", ",")


def at(e_):
    """Exposant écrit dans un texte d’image : e^7, e^(−5), e^(5x + 2)."""
    s_ = str(e_).replace("-", "−")
    return f"e^{s_}" if re.fullmatch(r"\d+", s_) else f"e^({s_})"


aff_t = lambda a, b, v="x": aff(a, b, v).replace("-", "−")
fr_t = lambda v: f"{Fr(str(sp.Rational(v))).numerator}/{Fr(str(sp.Rational(v))).denominator}" if Fr(str(sp.Rational(v))).denominator != 1 else ea(int(v))
ALTS = [
    "Courbe de la fonction exponentielle, au-dessus de l’axe des abscisses : pour deux réels a < b, on lit e^a < e^b, car la fonction est strictement "
    "croissante",
    f"Produit de deux exponentielles : on ajoute les exposants, ({aff_t(*A1)}) + ({aff_t(*A2)}) = {aff_t(*A_EXP)}, donc A = {at(aff_t(*A_EXP))} ; "
    f"vérification avec x = 0 : {at(A1[1])} × {at(A2[1])} = {at(A1[1] + A2[1])}",
    f"La puissance multiplie l’exposant, ({at(mono(B_A[0]))})² = {at(P6)}, puis le quotient soustrait les exposants entre parenthèses, "
    f"{P6} − ({aff_t(*B_D)}) = {aff_t(*B_EXP)}, donc B = {at(aff_t(*B_EXP))}",
    f"Droites y = {aff_t(*EQ1)} et y = {aff_t(*EQ2)}, les deux exposants : elles se coupent au point ({fr_t(X_EQ)} ; {fr_t(Y_EQ)}), donc les exposants "
    f"sont égaux pour x = {fr_t(X_EQ)}",
    f"Parabole y = x² − {mono(-IN_B)} et droite y = {IN_C} : la parabole est sous la droite entre x = {fr_t(R1)} et x = {fr_t(R2)}, intervalle des "
    f"solutions [{fr_t(R1)} ; {fr_t(R2)}] marqué en vert sur l’axe",
    f"Courbe de la fonction f(x) = ({U2.replace('-', '−')})e^x : en partant de la gauche, elle monte depuis le voisinage de 0 jusqu’à un sommet, puis "
    "redescend et passe sous l’axe des abscisses",
    f"Dérivée du produit uv avec u(x) = {U2.replace('-', '−')} et v(x) = e^x : u′(x) = {ea(F2_A)}, v′(x) = e^x, donc f′(x) = {ea(F2_A)}e^x + "
    f"({U2.replace('-', '−')})e^x = ({UP2.replace('-', '−')})e^x",
    f"Courbe de f avec son maximum au point d’abscisse {fr_t(XM)} : f({fr_t(XM)}) = {fr_t(FM_C)}e^({fr_t(XM)}), environ {da(FMAX, 2)}, et une tangente "
    "horizontale en ce point",
    f"Courbe de f et sa tangente T au point A(0 ; {O2}), de coefficient directeur f′(0) = {P2} : T a pour équation y = {P2}x + {O2}",
    f"Courbe de f qui coupe l’axe des abscisses en x = {fr_t(X0)} : f(x) est positif avant {fr_t(X0)} (partie verte) et négatif après (partie rouge)",
    f"Coupe d’un lac éclairé par le soleil, avec une échelle des profondeurs de 0 à {D3} mètres : l’eau devient de plus en plus sombre en descendant, "
    "et une algue pousse sur le fond",
    f"Courbe de l’éclairement E(x) = {A3}e^({da(K3, 2).replace('-', '−')}x) pour x de 0 à {D3} mètres, avec les points (0 ; {A3}) et "
    f"({X3_PT} ; {da(V3, 1)})",
    f"Courbe décroissante de l’éclairement et sa tangente en 0, de coefficient directeur E′(0) = {ea(kq(A3 * K3))} : E′(x) = "
    f"{ea(kq(A3 * K3))}e^({da(K3, 2).replace('-', '−')}x) est toujours négatif",
    f"Diagramme en barres des éclairements u0 à u6 aux profondeurs entières de 0 à 6 mètres : chaque barre est la précédente multipliée par "
    f"e^({da(K3, 2).replace('-', '−')}), environ {da(Q3, 3)}",
    f"Barres des éclairements de {N3 - 4} à {N3 + 2} mètres et droite y = {S3} : u{N3 - 1} ≈ {da(U3(N3 - 1), 2)} est encore au-dessus de {S3} %, "
    f"u{N3} ≈ {da(U3(N3), 2)} est le premier en dessous ; l’algue pousse jusqu’à {N3 - 1} mètres",
    f"Batterie d’un téléphone chargée à {CH4} % au moment du branchement, à l’instant t = 0 minute, avec le câble de charge",
    f"Courbe du niveau de charge f(t) = {C4} − {M4}e^({da(K4, 2).replace('-', '−')}t) pour t de 0 à {D4} minutes, sous la droite des {C4} %, avec les "
    f"points (0 ; {CH4}) et ({T1} ; {da(VT1, 1)})",
    f"Courbe de la vitesse de charge f′(t) = {kq(V0)}e^({da(K4, 2).replace('-', '−')}t), au-dessus de l’axe des abscisses de t = 0 à {D4} : f′ est "
    "positive, donc f est croissante",
    f"Courbe de charge et sa tangente en t = 0, y = {P4}t + {O4}, qui atteindrait {C4} % en {T_PLEIN} minutes, alors que la batterie n’est qu’à "
    f"{da(F4.subs(t, T_PLEIN), 1)} % à t = {T_PLEIN}",
    f"Barres de la charge manquante {C4} − f(t) à t = 0, {PAS4}, {2 * PAS4} et {3 * PAS4} minutes : {M4}, puis environ {da(MANQ[1], 1)}, "
    f"{da(MANQ[2], 1)} et {da(MANQ[3], 1)} ; chaque barre est la précédente divisée par e",
    f"Zoom sur la courbe de charge près de {S4} % : f({T_SEUIL - 1}) ≈ {da(F4.subs(t, T_SEUIL - 1), 1)} est sous la droite y = {S4} et "
    f"f({T_SEUIL}) ≈ {da(F4.subs(t, T_SEUIL), 1)} au-dessus ; le seuil est atteint à {T_SEUIL} minutes",
    "Aperçu : exercices corrigés sur la fonction exponentielle en Première, avec la courbe de la fonction exponentielle et sa tangente en 0"]
ok(len(figs) == len(ALTS), "textes des images : 22 attendus")
for f_, attendu in zip(figs, ALTS):
    ok(f_["alt"].replace("\u00a0", " ") == attendu, f"texte de l’image {f_['nom']} : « {f_['alt']} » au lieu de « {attendu} »")
xs5 = [p_[0] for _, pts_ in FIG.COURBES[noms[5]]["repere"].trace for p_ in pts_]
ok(min(xs5) <= -4 and max(xs5) >= float(X0) + 0.25 and F2.subs(x, min(xs5)) < 0.2 and F2.subs(x, max(xs5)) < -5,
   f"figure de l’énoncé de l’exercice 2 : courbe de {min(xs5):.2f} à {max(xs5):.2f} (voisinage de 0 à gauche, sous l’axe à droite)")

# ---------------------------------------------------------------- 3 bis. Le dessin lui-même, relu dans le code TikZ
NUM = r"(-?\d+(?:\.\d+)?)"
TOL = 2e-4


def noeuds(i, axe=True):
    """(x, y, texte) de chaque étiquette posée en un point (du repère si axe)."""
    motif = r"^\s*\\node\[[^\]]*\] at \(" + ("axis cs:" if axe else "") + NUM + "," + NUM + r"\) \{(.*)\};$"
    return [(float(a), float(b), c) for a, b, c in re.findall(motif, CODES[i], re.M)]


def appels(i, macro, nb_args=2):
    motif = r"\\" + macro + r"(?:\[[^\]]*\])?" + r"\{" + NUM + r"\}" + (r"\{" + NUM + r"\}" if nb_args == 2 else "") + r"(?![\w{])"
    return [tuple(float(v) for v in (m if isinstance(m, tuple) else (m,))) for m in re.findall(motif, CODES[i])]


def memes(lus, attendus, tol=TOL):
    lus, attendus = sorted(lus), sorted(tuple(float(v) for v in p_) for p_ in attendus)
    return len(lus) == len(attendus) and all(abs(a - b) <= tol for p_, q_ in zip(lus, attendus) for a, b in zip(p_, q_))


def segs(i):
    return [(m[0], *map(float, m[1:])) for m in re.findall(r"\\draw\[([^\]]+)\] \(axis cs:" + NUM + "," + NUM + r"\) -- \(axis cs:" + NUM + ","
                                                            + NUM + r"\);", CODES[i])]


f_e = math.exp
f_2 = sp.lambdify(x, F2, "math")
f_3 = sp.lambdify(x, E3, "math")
f_4 = sp.lambdify(t, F4, "math")
fp_4 = sp.lambdify(t, FP4, "math")
d_1 = lambda v: EQ1[0] * v + EQ1[1]
d_2 = lambda v: EQ2[0] * v + EQ2[1]
par = lambda v: v ** 2 + IN_B * v
tan_2 = lambda v: float(P2) * v + float(O2)
tan_3 = lambda v: A3 + float(A3 * K3) * v
tan_4 = lambda v: float(P4) * v + float(O4)
en = lambda px, py: (lambda a, b: abs(a - float(px)) <= TOL and abs(b - float(py)) <= TOL)
sur = lambda f_: (lambda a, b: abs(b - f_(a)) <= 2e-3 * max(1, abs(b)))

# points, pointillés et intervalle des solutions dessinés
p0 = sorted(appels(0, "pnt"))
ok(len(p0) == 2 and p0[0][0] < p0[1][0] and all(abs(b - f_e(a)) < TOL * max(1, b) for a, b in p0), f"figure {noms[0]} : deux points a < b sur la courbe {p0}")
xa0, xb0 = (p0[0][0], p0[1][0]) if len(p0) == 2 else (0.0, 0.0)
PNT = {0: [(xa0, f_e(xa0)), (xb0, f_e(xb0))], 3: [(X_EQ, Y_EQ)], 4: [(R1, IN_C), (R2, IN_C)], 7: [(XM, FMAX)], 8: [(0, O2)], 9: [(X0, 0)],
       11: [(0, A3), (X3_PT, V3)], 12: [(0, A3)], 16: [(0, CH4), (T1, VT1)], 18: [(0, CH4), (T_PLEIN, F4.subs(t, T_PLEIN))]}
GUIDES = {0: [(xa0, f_e(xa0)), (xb0, f_e(xb0))], 3: [(X_EQ, Y_EQ)], 7: [(XM, FMAX)], 11: [(X3_PT, V3)], 16: [(T1, VT1)]}
for i in FONCTIONS:
    ok(memes(appels(i, "pnt"), PNT.get(i, [])), f"figure {noms[i]} : points dessinés {appels(i, 'pnt')}")
    ok(memes(appels(i, "guides"), GUIDES.get(i, [])), f"figure {noms[i]} : pointillés {appels(i, 'guides')}")
    ok(memes(appels(i, "guidev"), {4: [(R1, IN_C), (R2, IN_C)]}.get(i, [])), f"figure {noms[i]} : pointillés verticaux {appels(i, 'guidev')}")
    ok(memes(appels(i, "pntv"), {18: [(T_PLEIN, C4)]}.get(i, [])), f"figure {noms[i]} : points vides {appels(i, 'pntv')}")
    ok(memes(appels(i, "sol"), {4: [(R1, R2)]}.get(i, [])) and memes(appels(i, "borneF", 1), {4: [(R1,), (R2,)]}.get(i, [])),
       f"figure {noms[i]} : intervalle des solutions {appels(i, 'sol')}")
# courbes dessinées
for i, fns in FONCTIONS.items():
    plots = re.findall(r"\\addplot\[([^\]]+)\] coordinates \{([^}]*)\};", CODES[i])
    ok(sorted(st for st, _ in plots) == sorted(fns), f"figure {noms[i]} : courbes dessinées {[st for st, _ in plots]}")
    for st, co in plots:
        f_ = sp.lambdify(t if i >= 16 else x, fns.get(st, sp.nan), "math")
        pts = [tuple(map(float, p_)) for p_ in re.findall(r"\(" + NUM + "," + NUM + r"\)", co)]
        ok(len(pts) > 100 and all(abs(f_(a) - b) <= 3e-3 * max(1, abs(b)) for a, b in pts), f"figure {noms[i]} : la courbe dessinée {st} n’est pas la bonne")
# segments : tangentes, droites horizontales, pointillés
SEGS = {
    4: lambda s_: len(s_) == 1 and s_[0][2] == s_[0][4] == IN_C and s_[0][1] <= float(R1) - 1 and s_[0][3] >= float(R2) + 1,
    7: lambda s_: (len(s_) == 1 and proche(s_[0][2], FMAX, TOL) and proche(s_[0][4], FMAX, TOL) and proche((s_[0][1] + s_[0][3]) / 2, XM, TOL)
                   and s_[0][3] - s_[0][1] >= 1),
    12: lambda s_: len(s_) == 1 and s_[0][1:3] == (0, A3) and abs(s_[0][4] - tan_3(s_[0][3])) <= TOL and s_[0][3] >= 3,
    16: lambda s_: len(s_) == 1 and s_[0][1:] == (0, C4, s_[0][3], C4) and s_[0][3] >= D4,
    18: lambda s_: (len(s_) == 2 and s_[0][1:] == (0, C4, s_[0][3], C4) and s_[0][3] >= D4 and proche(s_[1][1], T_PLEIN, TOL)
                    and proche(s_[1][3], T_PLEIN, TOL) and proche(s_[1][2], F4.subs(t, T_PLEIN), TOL) and proche(s_[1][4], C4, TOL)),
}
for i in FONCTIONS:
    ok(SEGS.get(i, lambda s_: s_ == [])(segs(i)), f"figure {noms[i]} : segments dessinés {segs(i)}")
# chaque étiquette à sa place
LABELS = {
    0: {"$a$": en(xa0, 0), "$b$": en(xb0, 0), "$\\mathrm{e}^{a}$": en(0, f_e(xa0)), "$\\mathrm{e}^{b}$": en(0, f_e(xb0)), "$y = \\mathrm{e}^{x}$": sur(f_e)},
    3: {DONNEES[3][0][0]: en(X_EQ, Y_EQ), DONNEES[3][0][1]: sur(d_1), DONNEES[3][0][2]: sur(d_2)},
    4: {DONNEES[4][0][0]: sur(par), DONNEES[4][0][1]: lambda a, b: b == IN_C},
    5: {"$\\mathcal{C}_f$": sur(f_2)},
    7: {DONNEES[7][0][0]: en(XM, 0), DONNEES[7][0][1]: en(XM, FMAX)},
    8: {DONNEES[8][0][0]: en(0, O2), DONNEES[8][0][1]: sur(tan_2), "$\\mathcal{C}_f$": sur(f_2)},
    9: {DONNEES[9][0][0]: en(X0, 0), "$f(x) > 0$": lambda a, b: sur(f_2)(a, b) and b > 0.3, "$f(x) < 0$": lambda a, b: sur(f_2)(a, b) and b < -0.3},
    11: {DONNEES[11][0][0]: en(0, A3), DONNEES[11][0][1]: en(X3_PT, V3), "$y = E(x)$": sur(f_3)},
    12: {DONNEES[12][0][0]: lambda a, b: bool(segs(12)) and a >= 3 and abs(b - tan_3(a)) <= TOL and abs(a - segs(12)[0][3]) <= TOL, "$y = E(x)$": sur(f_3)},
    16: {DONNEES[16][0][0]: en(0, CH4), DONNEES[16][0][1]: en(T1, VT1), DONNEES[16][0][2]: lambda a, b: b == C4},
    17: {"$f'(t) > 0$": lambda a, b: 0 < b < fp_4(a), DONNEES[17][0][1]: sur(fp_4)},
    18: {DONNEES[18][0][0]: en(T_PLEIN, F4.subs(t, T_PLEIN)), DONNEES[18][0][1]: sur(tan_4), DONNEES[18][0][2]: lambda a, b: b == C4},
}
for i, attendus in LABELS.items():
    tete_ = re.search(r"xtick=\{([^}]*)\}, ytick=\{([^}]*)\}", CODES[i])
    xt_ = [float(v) for v in tete_.group(1).split(",")] if tete_ else []
    yt_ = [float(v) for v in tete_.group(2).split(",")] if tete_ else []
    r_ = FIG.COURBES[noms[i]]["repere"]
    ok(xt_ == [float(v) for v in r_.xt] and yt_ == [float(v) for v in r_.yt], f"figure {noms[i]} : graduations du repère")
    vus = []
    for a, b, txt in noeuds(i):
        if txt in attendus:
            ok(attendus[txt](a, b), f"figure {noms[i]} : étiquette {txt} mal placée en ({a} ; {b})")
            vus.append(txt)
        else:
            ok(any(txt == graduation(v) and en(v, 0)(a, b) for v in xt_) or any(txt == graduation(v) and en(0, v)(a, b) for v in yt_),
               f"figure {noms[i]} : étiquette {txt} en ({a} ; {b})")
    ok(sorted(vus) == sorted(attendus), f"figure {noms[i]} : étiquettes posées {vus}")
zone = re.findall(r"\\fill\[otGreen, fill opacity=[\d.]+\] (.*?) -- cycle;", CODES[17])
pts = [tuple(map(float, p_)) for p_ in re.findall(r"\(axis cs:" + NUM + "," + NUM + r"\)", zone[0])] if len(zone) == 1 else []
ok(len(pts) > 100 and all(abs(b) <= TOL or abs(b - fp_4(a)) <= 2e-3 * max(1, b) for a, b in pts) and min(a for a, _ in pts) == 0
   and max(a for a, _ in pts) == D4 and sum(abs(b) <= TOL for _, b in pts) * 2 == len(pts), "figure Ex4 Q2 : la zone verte va de l’axe à la courbe de f′, de 0 à 90")

# barres : hauteurs à l'échelle, valeurs et légendes au centre de chaque barre, couleurs
RECT = r"\\fill\[([^\]]+)\] \(" + NUM + r",0\) rectangle \(" + NUM + "," + NUM + r"\);"
for i, vals, dedans in ((13, [U3(m_) for m_ in range(7)], False), (14, [U3(m_) for m_ in range(N3 - 4, N3 + 3)], True), (19, MANQ, False)):
    rects = [(c, float(a), float(b), float(h)) for c, a, b, h in re.findall(RECT, CODES[i])]
    nd = noeuds(i, axe=False)
    ok(len(rects) == len(vals), f"figure {noms[i]} : {len(rects)} barres dessinées")
    if len(rects) != len(vals):
        continue
    ech = rects[0][3] / float(vals[0])
    ok(all(abs(h - float(v) * ech) <= 1.5e-3 for (_, _, _, h), v in zip(rects, vals)), f"figure {noms[i]} : barres dessinées à l’échelle")
    larg = {round(b - a, 3) for _, a, b, _ in rects}
    pas = {round(r2[1] - r1[1], 3) for r1, r2 in zip(rects, rects[1:])}
    ok(len(larg) == 1 and len(pas) == 1 and min(pas) > max(larg), f"figure {noms[i]} : barres de même largeur, régulièrement espacées")
    for k, ((c, a, b, h), v) in enumerate(zip(rects, vals)):
        haut, bas = SCHEMAS[i][2 * k], SCHEMAS[i][2 * k + 1]
        ok(any(txt == haut and abs(px - (a + b) / 2) < 2e-3 and abs(py - (h / 2 if dedans else h + 0.05)) < 2e-3 for px, py, txt in nd),
           f"figure {noms[i]} : valeur de la barre {k + 1}")
        ok(any(txt == bas and abs(px - (a + b) / 2) < 2e-3 and abs(py + 0.1) < 2e-3 for px, py, txt in nd), f"figure {noms[i]} : légende de la barre {k + 1}")
        if i == 14:
            ok((c == "otGreen!35") == bool(v >= S3), f"figure {noms[i]} : couleur de la barre {k + 1}")
    if i == 14:
        sl = re.findall(r"\\draw\[otRed[^\]]*\] \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", CODES[14])
        ok(len(sl) == 1 and abs(float(sl[0][1]) - S3 * ech) < 2e-3 and sl[0][1] == sl[0][3] and float(sl[0][0]) < rects[0][1] and float(sl[0][2]) > rects[-1][2]
           and any(txt == f"${S3}\\,\\%$" and abs(py - S3 * ech) < 2e-3 for px, py, txt in nd), "figure Ex3 Q4 : droite du seuil à l’échelle")
    if i == 19:
        fl = re.findall(r"\\draw\[otNavy, line width=0\.8pt, -\{Stealth\[length=2mm\]\}\] \(" + NUM + r",-0\.95\) -- \(" + NUM + r",-0\.95\);", CODES[19])
        ok(len(fl) == 3 and all(rects[k][1] < float(a) < float(b) < rects[k + 1][2] for k, (a, b) in enumerate(fl))
           and all(any(txt == "$\\div\\,\\mathrm{e}$" and float(a) < px < float(b) for px, py, txt in nd) for a, b in fl),
           "figure Ex4 Q4 : une flèche « ÷ e » entre deux barres voisines")
# axe gradué du seuil de charge
tr20 = [tuple(map(float, m)) for m in re.findall(r"\\draw\[otMuted, line width=0\.7pt\] \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", CODES[20])]
ok(len(tr20) == 11 and all(a == c and b == -d for a, b, c, d in tr20), "figure Ex4 Q5 : 11 graduations")
if len(tr20) == 11:
    xg = [a for a, _, _, _ in tr20]
    ok(all(abs((xg[k + 1] - xg[k]) - (xg[1] - xg[0])) < 2e-3 for k in range(10)) and [abs(b) == 0.13 for _, b, _, _ in tr20] == [k % 5 == 0 for k in range(11)],
       "figure Ex4 Q5 : graduations régulières, grandes tous les 0,5")
    lo_ = S4 - Fr(1, 2)
    X_ = lambda v: xg[0] + (float(v) - float(lo_)) * (xg[10] - xg[0])
    nd = noeuds(20, axe=False)
    for k in (0, 5, 10):
        ok(any(txt == f"${kq(lo_ + Fr(k, 10))}$" and abs(px - xg[k]) < 2e-3 for px, py, txt in nd), f"figure Ex4 Q5 : graduation {k}")
    rond = re.findall(r"\\fill\[(\w+)\] \(" + NUM + r",0\) circle", CODES[20])
    va_, vb_ = f_4(T_SEUIL - 1), f_4(T_SEUIL)
    ok(len(rond) == 2 and rond[0][0] == FIG.ROUGE and rond[1][0] == FIG.VERT and abs(float(rond[0][1]) - X_(va_)) < 2e-3 and abs(float(rond[1][1]) - X_(vb_)) < 2e-3,
       "figure Ex4 Q5 : f(41) en rouge et f(42) en vert, à leur place sur l’axe")
    for v_, tt in ((va_, T_SEUIL - 1), (vb_, T_SEUIL)):
        ok(any(txt == f"${dv(F4.subs(t, tt), 2)}$" and abs(px - X_(v_)) < 2e-3 for px, py, txt in nd)
           and any(txt == f"$t = {tt}$" and abs(px - X_(v_)) < 2e-3 for px, py, txt in nd), f"figure Ex4 Q5 : étiquettes de t = {tt}")
    pt20 = re.findall(r"\\draw\[otOrange, line width=1\.1pt, dash pattern=[^\]]*\] \(" + NUM + r",0\.000\) -- \(" + NUM + r",1\.750\);", CODES[20])
    ok(len(pt20) == 1 and pt20[0][0] == pt20[0][1] and abs(float(pt20[0][0]) - X_(S4)) < 2e-3
       and any(txt == f"seuil ${S4}\\,\\%$" and abs(px - X_(S4)) < 2e-3 for px, py, txt in nd), "figure Ex4 Q5 : seuil à 90 %")
# le lac : échelle des profondeurs régulière, fond à 30 m, six couches de 5 m de plus en plus sombres
nd = noeuds(10, axe=False)
gr10 = [tuple(map(float, m)) for m in re.findall(r"\\draw\[otMuted, line width=0\.8pt\] \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", CODES[10])]
ok(len(gr10) == D3 // 10 + 1 and all(b == d for _, b, _, d in gr10), "figure du lac : graduations")
if len(gr10) == D3 // 10 + 1 and gr10[1][1] < 0:
    p_m = -gr10[1][1] / 10
    ok(all(abs(b + m_ * 10 * p_m) < 2e-3 for m_, (_, b, _, _) in enumerate(gr10)), "figure du lac : graduations régulières")
    ok(all(any(txt == f"${10 * m_}$ m" and abs(py - b) < 2e-3 for px, py, txt in nd) for m_, (_, b, _, _) in enumerate(gr10)), "figure du lac : profondeurs écrites")
    fond = re.findall(r"\\draw\[otNavy, line width=0\.9pt\] \(" + NUM + r",0\) -- \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", CODES[10])
    ok(len(fond) == 1 and fond[0][2] == fond[0][4] and abs(float(fond[0][2]) + D3 * p_m) < 2e-3, "figure du lac : le fond est à 30 m")
    couches = re.findall(r"\\fill\[otNavy!(\d+)\] \(" + NUM + "," + NUM + r"\) rectangle \(" + NUM + "," + NUM + r"\);", CODES[10])
    ok(len(couches) == 6 and all(abs(float(c[2]) + k * 5 * p_m) < 2e-3 and abs(float(c[4]) + (k + 1) * 5 * p_m) < 2e-3 for k, c in enumerate(couches))
       and [int(c[0]) for c in couches] == sorted(int(c[0]) for c in couches) and len({c[0] for c in couches}) == 6,
       "figure du lac : six couches de 5 m, de plus en plus sombres")
# la batterie remplie à 20 %
cadre = re.search(r"\\draw\[otNavy, line width=1\.2pt, rounded corners=4pt\] \(0,0\) rectangle \(" + NUM + "," + NUM + r"\);", CODES[15])
rempli = re.search(r"\\fill\[otGreen!55, rounded corners=2pt\] \(0\.12,0\.12\) rectangle \(" + NUM + "," + NUM + r"\);", CODES[15])
ok(bool(cadre and rempli) and abs((float(rempli.group(1)) - 0.12) / (float(cadre.group(1)) - 0.24) - CH4 / 100) < 1e-3
   and abs(float(rempli.group(2)) - (float(cadre.group(2)) - 0.12)) < 1e-3, "figure de la batterie : remplie à 20 % (dessin)")
# calculs en boîtes : chaque calcul au centre de sa boîte, de haut en bas, et chaque flèche légendée entre deux boîtes
BOITE = r"\\draw\[[^\]]*rounded corners=4pt\] \(" + NUM + "," + NUM + r"\) rectangle \(" + NUM + "," + NUM + r"\);"
for i in (1, 2):
    bx = [tuple(map(float, b_)) for b_ in re.findall(BOITE, CODES[i])]
    nd = noeuds(i, axe=False)
    dans_ = SCHEMAS[i][0:2 * len(bx) - 1:2]
    entre_ = SCHEMAS[i][1:2 * len(bx) - 1:2]
    ok(len(bx) == (3 if i == 1 else 4) and all(b1[1] > b2[3] for b1, b2 in zip(bx, bx[1:])), f"figure {noms[i]} : boîtes de haut en bas")
    ok(all(any(txt == p_ and abs(px - (b_[0] + b_[2]) / 2) < 2e-3 and abs(py - (b_[1] + b_[3]) / 2) < 2e-3 for px, py, txt in nd) for b_, p_ in zip(bx, dans_)),
       f"figure {noms[i]} : chaque calcul au centre de sa boîte")
    ok(all(any(txt == p_ and b1[1] > py > b2[3] for px, py, txt in nd) for b1, b2, p_ in zip(bx, bx[1:], entre_)), f"figure {noms[i]} : légendes des flèches")
bx6 = [tuple(map(float, b_)) for b_ in re.findall(BOITE, CODES[6])]
nd6 = noeuds(6, axe=False)
ok(len(bx6) == 2 and len(nd6) == 9 and all(bx6[k][0] < nd6[3 * k + j][0] < bx6[k][2] and bx6[k][1] < nd6[3 * k + j][1] < bx6[k][3] for k in range(2) for j in range(3))
   and [txt for _, _, txt in nd6] == SCHEMAS[6] and all(py < min(b_[1] for b_ in bx6) for _, py, _ in nd6[6:]),
   "figure Ex2 Q1 : u et u′ dans la première boîte, v et v′ dans la seconde, la formule dessous")

# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["slug"] == ICI.name and INFO["vignette"] == "carte-exercices-exponentielle-premiere", "slug et vignette")
ok(INFO["section"] == "premiere" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 6, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["premiere/fonction-exponentielle"], "chapitre remplacé (redirection de l’ancienne page)")
ok(INFO["publie"] == "2026-12-11" and INFO["modifie"] >= INFO["publie"], "dates")
ok(len(INFO["motsCles"]) >= 10 and INFO["motsCles"][0] == "fonction exponentielle première exercices corrigés", "mots-clés")
ok(INFO["titre"] == "Exercices corrigés sur la fonction exponentielle : Première" and INFO["titreCourt"] == "Exponentielle (1re)"
   and INFO["theme"] == "Première · Fonction exponentielle", "titres")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
THEMES = ["Calculs, équations et inéquations", "Dérivée, variations et tangente", "La lumière sous l’eau", "La recharge d’une batterie"]
ok(re.findall(r"^\| \d \| ([^|]+) \|", CORPS, re.M) == [t_ + " " for t_ in THEMES] or re.findall(r"^\| \d \| ([^|]+?) \|", CORPS, re.M) == THEMES,
   "thèmes du tableau")
ok(re.findall(r"^## Exercice \d : (.+) \{Lycée\}$", CORPS, re.M) == THEMES, "thèmes du tableau = titres")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q_.stem for q_ in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == set(noms), f"images en trop : {pngs - set(noms)}")
for k, bloc_ex in EXOS.items():
    en, co = bloc_ex.split("[CORRECTION]")
    ok(en.count("[IMAGE_") == 1, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == (5 if k == 4 else 4), f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite_ in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite_ in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite_}")
        ok(qq.count("::: etape") >= 2 and qq.count("[IMAGE_") == 1 and qq.index("[IMAGE_") < qq.index("::: resultat") < qq.index("::: attention"),
           f"Ex{k} « {qq.splitlines()[0]} » : au moins 2 étapes, puis le schéma, le résultat et l’erreur fréquente")
        att = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", att) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[CORRECTION]") == CORPS.count("[FIN_CORRECTION]") == 4, "[CORRECTION] et [FIN_CORRECTION] par paires")
for k, bloc_ex in EXOS.items():
    fin_ = re.sub(r"\s*\[ABONNEMENT\]\s*$", "", bloc_ex) if k == 2 else bloc_ex
    ok(bloc_ex.count("[CORRECTION]") == bloc_ex.count("[FIN_CORRECTION]") == 1 and fin_.rstrip().endswith(":::\n\n[FIN_CORRECTION]")
       and "\n\n[CORRECTION]\n\n" in bloc_ex, f"Ex{k} : la correction est entre [CORRECTION] et [FIN_CORRECTION], seuls sur leur ligne")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
LIEES = ["formulaires/exponentielle-logarithme", "formulaires/derivees", "formulaires/suites", "exercices-corriges/derivation-premiere",
         "exercices-corriges/suites-premiere", "exercices-corriges/exponentielle-terminale"]
ok(INFO["liees"] == LIEES, "pages liées")
for chemin_ in LIEES:
    ok((FRONT / "contenu" / chemin_ / "formulaire.md").exists(), f"page liée introuvable : {chemin_}")
for chemin_ in ("formulaires/exponentielle-logarithme", "exercices-corriges/derivation-premiere", "exercices-corriges/suites-premiere",
                "exercices-corriges/exponentielle-terminale"):
    autre_ = (FRONT / "contenu" / chemin_ / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(autre_.split("\n---\n")[0].lstrip("-\n"))
    ok("exercices-corriges/exponentielle-premiere" in retour.get("liees", []), f"lien retour absent : {chemin_}")
    if chemin_ == "exercices-corriges/exponentielle-terminale":
        ok("/ressources-gratuites/exercices-corriges/exponentielle-premiere/" in autre_, "lien dans le texte de la page exponentielle-terminale")
liens = re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)
ok(len(liens) == 6, f"{len(liens)} liens dans le texte")
for lien in liens:
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), flags=re.S))
sans_code = re.sub(r"^::: tableau\n.*?^:::$", "", sans_code, flags=re.S | re.M)       # les tableaux sont écrits en LaTeX : f'(x)
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(not re.search(r"\d \d{3}", json.dumps(INFO, ensure_ascii=False)), "en-tête : espace insécable dans les milliers")
GUILL = re.findall(r"«[^»]*»", CORPS)
ok(len(GUILL) == len(re.findall(r"^#### Question ", CORPS, re.M)) and all(CORPS.rfind("::: attention Erreur fréquente", 0, CORPS.index(g_)) > CORPS.rfind("\n:::\n", 0, CORPS.index(g_)) for g_ in GUILL),
   f"guillemets seulement autour des valeurs fausses des erreurs fréquentes ({len(GUILL)})")
ok("brevet" not in TEXTE.lower() and "sweelco" not in TEXTE.lower(), "mots interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|leqslant|geqslant|mathcal|mathrm|mathbb|infty|left|right|approx|neq|mapsto|cup)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades : {f_[:40]}")
# exemples de cette page : absents des pages liées, du sujet de bac et du chapitre de la plateforme
AUTRES = [(FRONT / "contenu" / p_ / "formulaire.md") for p_ in LIEES + ["bac/sujet-bac-maths-corrige"]]
CH182 = FRONT / "cours" / "format_v1" / "chantier" / "1ere" / "182_fonction-exponentielle"
AUTRES += [CH182 / f_ for f_ in ("exercices.txt", "cours_170.txt", "fiche_79.txt", "quiz/quiz.py", "quiz/figures/figures.py")]


def plat(s):
    s = s.replace("\\mathrm{e}", "e").replace("\\,", "").replace("{,}", ",").replace("\\left", "").replace("\\right", "").replace("−", "-")
    return re.sub(r"\s+", "", s)


CONTEXTES = (r"\blac\b", r"\balgues?\b", "éclairement", "batterie", "téléphone", "recharge", "charge manquante")
DISTINCTS = [plat(z) for z in (ex(aff(*A1)), ex(aff(*A2)), ex(aff(*A_EXP)), ex(aff(*B_D)), ex(aff(*B_EXP)), ex(aff(*EQ1)), ex(aff(*EQ2)), IN_E, f"({U2})",
                               f"({UP2})", dv(FMAX, 2), dv(V3, 1), dv(VT1, 1), dv(Q3, 4), dv(FP4.subs(t, T1), 2), f"{kq(K3)}x", f"{kq(K4)}t",
                               f"{C4} - {M4}", "e^(5x − 1) = e^(2x + 8)", "e^(0,4n)")]
for fichier in AUTRES:
    ok(fichier.is_file(), f"page introuvable : {fichier}")
    if not fichier.is_file():
        continue
    autre = fichier.read_text(encoding="utf-8")
    if fichier.suffix == ".py":                  # commentaires et notice des programmes de figures : pas vus par l’élève
        autre = re.sub(r'\A\s*r?""".*?"""', "", re.sub(r"(?m)^\s*#.*$", "", autre), count=1, flags=re.S)
    for x_ in CONTEXTES:
        ok(not re.search(x_, autre, re.I), f"contexte de cette page déjà présent dans {fichier.parent.name}/{fichier.name} : {x_}")
    p_ = plat(autre)
    for z in DISTINCTS:
        ok(z not in p_, f"exemple de cette page déjà présent dans {fichier.parent.name}/{fichier.name} : {z}")
for deja in ("e^{6x}", "7\\,\\mathrm{e}", "0{,}2n", "0{,}4n", "(x - 4)"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")

print(f"{controles} contrôles ({NB_PAGE['nombres']} égalités de nombres, {NB_PAGE['identites']} identités, {NB_PAGE['equations']} équations et "
      f"{NB_PAGE['inequations']} inéquations à ensemble de solutions vérifié, {NB_PAGE['approx']} arrondis, {NB_PAGE['valeurs']} valeurs de variable, "
      f"{nb_tableaux} tableaux, {len(CODES_PY)} programmes exécutés), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
