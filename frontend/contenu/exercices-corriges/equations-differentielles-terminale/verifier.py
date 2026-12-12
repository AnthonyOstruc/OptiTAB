# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les équations différentielles : Terminale ».

    python -X utf8 contenu/exercices-corriges/equations-differentielles-terminale/verifier.py

1. Chaque relation écrite dans la page ou sur un schéma est relue avec sympy,
   membre à membre (exponentielle, logarithme, limites, intégrales compris) :
   - une égalité entre nombres ou entre expressions doit être vraie ; les noms
     f, g, h, u, L, v, V et d sont remplacés par les fonctions de l'exercice,
     refaites à partir des données des énoncés ;
   - une équation différentielle écrite (« y' + 5y = 0 », « 3y' = -2y + 8 »…)
     doit être une de celles de la question, sous une forme équivalente ;
   - « y = … » et « x ↦ … » doivent être solutions d'une équation de la
     question (pour toute valeur de C), ou une droite du schéma de la question ;
   - les inconnues C, c, m et p doivent prendre les valeurs de la question ;
   - « ≈ » doit être l'arrondi juste au nombre de décimales écrit ;
   - une inégalité en x ou en t est vraie pour tout réel, ou bien a pour
     solutions exactement celles de la question ; les « ⟺ » relient des
     relations de mêmes solutions.
2. Chaque réponse est recalculée à partir des données, puis cherchée dans la
   phrase de résultat de sa question ; les phrases que les relations ne
   suffisent pas à contrôler sont refaites avec les données (test de mutation).
3. Les schémas : chaque courbe suit sa fonction, chaque courbe grise est une
   solution de la famille annoncée (C recalculé sur le tracé), chaque segment
   du champ de directions a la pente donnée par l'équation, les droites, points,
   tangente, aire et écarts sont aux bonnes valeurs, les truites, la barre et
   la barre des altitudes sont à l'échelle, les forces partent de G ; les
   schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   au lycée, le dernier exercice est « Type bac »).
"""
import json
import math
import os
import re
import sys
import warnings
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr,
                                        standard_transformations)

warnings.filterwarnings("ignore")
ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
# ED_TEXTE / ED_FIGURES : autre texte ou autres figures à contrôler (tests de mutation)
TEXTE = Path(os.environ.get("ED_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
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
        if os.environ.get("ED_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


def ecrit(fragment, quoi, ou=None):
    ok(fragment in (CORPS if ou is None else ou), f"absent de la page : {quoi} ({fragment})")


sys.path.insert(0, str(Path(os.environ.get("ED_FIGURES", ICI / "figures"))))
import figures as FIG  # noqa: E402

x, t = sp.symbols("x t", real=True)
Cs, cs, ms, ps = sp.symbols("C c m p", real=True)
a_, b_, k_ = sp.symbols("a b k", real=True)
R = sp.Rational
oo = sp.oo


def Q(v):
    v = F(v)
    return R(v.numerator, v.denominator)


# ---------------------------------------------------------------- Données refaites à partir des énoncés
fA, fk = FIG.EX1_F                     # f(x) = 3e^{-5x}, et (E1) : y' + 5y = 0, soit y' = -5y
a2, b2 = FIG.EX1_E2                    # (E2) : y' = -4y + 10
g0 = FIG.EX1_G0
e3p, e3y, e3s = FIG.EX1_E3             # (E3) : 3y' + 2y = 8
a3, b3 = R(-e3y, e3p), R(e3s, e3p)
e2y, e2m, e2p = FIG.EX2_E              # (E) : y' + 2y = 6x + 1
f20 = FIG.EX2_F0
K3, LM, L0 = Q(FIG.EX3_K), FIG.EX3_LMAX, FIG.EX3_L0      # L' = 0,25(64 - L), L(0) = 4
T3, S3 = FIG.EX3_T, FIG.EX3_SEUIL
G4, K4 = FIG.EX4_G, Q(FIG.EX4_K)                          # v' = 10 - 0,2v, v(0) = 0
S4, T4, ALT, OUV = FIG.EX4_SEUIL, FIG.EX4_T, FIG.EX4_ALT, FIG.EX4_OUV

# équations différentielles, sous la forme y' = a y + g(variable)
EDO = {"E1": (sp.Integer(fk), sp.Integer(0), x), "E2": (sp.Integer(a2), sp.Integer(b2), x), "E2h": (sp.Integer(a2), sp.Integer(0), x),
       "E3": (a3, b3, x), "E3h": (a3, sp.Integer(0), x),
       "E": (sp.Integer(-e2y), e2m * x + e2p, x), "E0": (sp.Integer(-e2y), sp.Integer(0), x),
       "F": (-K3, K3 * LM, t), "Fh": (-K3, sp.Integer(0), t),
       "V": (-K4, sp.Integer(G4), t), "Vh": (-K4, sp.Integer(0), t)}


def generale(nom):
    """Solutions de l'équation, par sympy (dsolve), avec la constante C."""
    a, g, v = EDO[nom]
    y_ = sp.Function("y")
    s_ = sp.dsolve(sp.Eq(y_(v).diff(v), a * y_(v) + g), y_(v)).rhs
    return sp.expand(s_.subs(sp.Symbol("C1"), Cs))


def resout(e, nom):
    a, g, v = EDO[nom]
    return sp.simplify(sp.diff(e, v) - a * e - g) == 0


SOLG = {n_: generale(n_) for n_ in EDO}
# exercice 1
f1 = fA * sp.exp(fk * x)
c12 = -R(b2, a2)
C13 = g0 - c12
g1 = C13 * sp.exp(a2 * x) + c12
c14 = -b3 / a3
h1 = sp.exp(-e3y * x) + R(e3s, e3y)          # la faute : oublier de diviser par 3 (y' = -2y + 8), avec C = 1
# exercice 2
m2 = R(e2m, e2y)
p2 = (e2p - m2) / e2y
u2 = m2 * x + p2
C23 = f20 - p2
f2 = C23 * sp.exp(-e2y * x) + u2
# exercice 3
c32 = -EDO["F"][1] / EDO["F"][0]
C32 = L0 - c32
L3 = C32 * sp.exp(-K3 * t) + c32
# exercice 4
c41 = -EDO["V"][1] / EDO["V"][0]
C41 = 0 - c41
v4 = C41 * sp.exp(-K4 * t) + c41
V4 = c41 * t - C41 / K4 * sp.exp(-K4 * t)
s_ = sp.Symbol("s", real=True)
d4 = sp.integrate(v4.subs(t, s_), (s_, 0, t))
ok(resout(f1, "E1") and resout(g1, "E2") and g1.subs(x, 0) == g0 and resout(c14, "E3") and not resout(h1, "E3"), "ex1 : solutions refaites")
ok(resout(u2, "E") and resout(f2, "E") and f2.subs(x, 0) == f20, "ex2 : solutions refaites")
ok(resout(L3, "F") and L3.subs(t, 0) == L0 and c32 == LM, "ex3 : solution refaite")
ok(resout(v4, "V") and v4.subs(t, 0) == 0 and sp.simplify(sp.diff(V4, t) - v4) == 0, "ex4 : solution et primitive refaites")
ok(sp.simplify(SOLG["E2"] - (Cs * sp.exp(a2 * x) + c12)) == 0 and sp.simplify(SOLG["E"] - (Cs * sp.exp(-e2y * x) + u2)) == 0
   and sp.simplify(SOLG["F"] - (Cs * sp.exp(-K3 * t) + c32)) == 0 and sp.simplify(SOLG["V"] - (Cs * sp.exp(-K4 * t) + c41)) == 0,
   "solutions générales : dsolve = solution constante + C e^{at}")
# seuils
SEUIL3 = sp.solveset(L3 > S3, t, sp.S.Reals)
SEUIL4 = sp.solveset(v4 > S4, t, sp.S.Reals)
ok(isinstance(SEUIL3, sp.Interval) and abs(float(SEUIL3.inf) - 4 * math.log(30 / 7)) < 1e-12 and SEUIL3.sup == oo, f"ex3 : seuil {SEUIL3}")
ok(isinstance(SEUIL4, sp.Interval) and abs(float(SEUIL4.inf) - 5 * math.log(10)) < 1e-12 and SEUIL4.sup == oo, f"ex4 : seuil {SEUIL4}")
D15 = d4.subs(t, T4)
ok(sp.simplify(D15 - (500 + 250 * sp.exp(-3))) == 0, "ex4 : d(15) = 500 + 250e^{-3}")

# équations de chaque question (la première est celle de la question)
EDO_Q = {(1, 0): ["E1", "E2", "E3"], (1, 1): ["E1"], (1, 2): ["E2", "E2h"], (1, 3): ["E2"], (1, 4): ["E3", "E3h"]}
for q in range(0, 5):
    EDO_Q[(2, q)] = ["E", "E0"]
    EDO_Q[(3, q)] = ["F", "Fh"]
for q in range(0, 6):
    EDO_Q[(4, q)] = ["V", "Vh"]
# valeurs attendues des inconnues de chaque question
ATT = {(1, 1): {Cs: sp.Integer(fA)}, (1, 2): {cs: c12}, (1, 3): {Cs: C13}, (2, 1): {ms: m2, ps: p2}, (2, 3): {Cs: C23},
       (3, 2): {cs: c32, Cs: C32}, (4, 1): {cs: c41, Cs: C41}}
# ensembles de solutions attendus des inégalités
ENS = {(3, 4): SEUIL3, (4, 3): SEUIL4}
# droites des schémas qui ne sont pas des solutions : seuils et tangente
TANG4 = sp.diff(v4, t).subs(t, 0) * t
DROITES = {(3, 4): [sp.Integer(S3)], (4, 2): [TANG4], (4, 3): [sp.Integer(S4)]}
ok(TANG4 == G4 * t, "ex4 : tangente à l’origine y = 10t")
VAR = {0: x, 1: x, 2: x, 3: t, 4: t}


def noms(k, q):
    if k == 1:
        return {"f": f1, "g": g1, "h": h1}
    if k == 2:
        return {"u": ms * x + ps, "f": f2} if q in (0, 1) else {"u": u2, "f": f2}
    if k == 3:
        return {"L": L3}
    if k == 4:
        return {"v": v4, "V": V4, "d": d4}
    return {}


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


TRANSFO = standard_transformations + (implicit_multiplication_application,)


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


def vers_sympy(s, k, q, ab=None):
    """Un membre écrit en LaTeX → expression sympy (None si illisible)."""
    v = VAR[k]
    s = " ".join(s.split())
    for z in ("\\left", "\\right", "\\displaystyle", "\\limits", "\\,", "\\;", "\\!", "\\big", "\\Big"):
        s = s.replace(z, "")
    s = s.replace("\\ ", " ").replace("{,}", ".").replace("\\times", "*").replace("\\cdot", "*").replace("\\div", "/").replace("−", "-")
    s = s.replace("\\mathrm{e}", "E").strip()
    lim = integ = None
    m_ = re.match(r"^\\lim_\{([xt]) \\to \+\\infty\}\s*(.*)$", s)
    if m_:
        lim, s = m_.group(1), m_.group(2)
    m_ = re.match(r"^\\int_\{([^{}]*)\}\^\{([^{}]*)\}\s*(.*?)\s*\\mathrm\{d\}([xt])$", s)
    if m_:
        integ, s = (m_.group(1), m_.group(2), m_.group(4)), m_.group(3)
    s = re.sub(r"\\ln\s*", "log", s)
    for nom in ("\\dfrac", "\\frac"):
        s = macro(s, nom, 2, lambda p_, q_: f"(({p_})/({q_}))")
    if s is None or not s.strip() or "\\" in s or re.search(r"[:;_]", s):
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s)
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    fonctions = {}
    for nom, e in noms(k, q).items():
        fonctions[f"DER{nom}"] = (lambda a, e=e: sp.diff(e, v).subs(v, a))
        fonctions[f"FUN{nom}"] = (lambda a, e=e: e.subs(v, a))
        s = re.sub(rf"(?<![A-Za-z]){nom}'\(", f"DER{nom}(", s)
        s = re.sub(rf"(?<![A-Za-z]){nom}\(", f"FUN{nom}(", s)
        s = re.sub(rf"(?<![A-Za-z]){nom}'(?![A-Za-z(])", f"DER{nom}({v})", s)
        s = re.sub(rf"(?<![A-Za-z]){nom}(?![A-Za-z(])", f"FUN{nom}({v})", s)
    s = re.sub(rf"(?<![A-Za-z])y\({v}\)", "Y", s)
    s = re.sub(r"(?<![A-Za-z])y'", "YP", s)
    s = re.sub(r"(?<![A-Za-z])y(?![A-Za-z(])", "Y", s)
    s = derivees(s)
    if s is None or "'" in s:
        return None
    s = re.sub(r"(?<![\w.])(\d+\.\d+)", lambda m__: f"Rational('{m__.group(1)}')", s)
    lettres = set(re.findall(r"[A-Za-z]+", s)) - set(fonctions) - {"E", "log", "Y", "YP", "DIFF", "Rational"}
    if not all(re.fullmatch(r"[xtCcmpabkE]+", z_) for z_ in lettres):
        return None
    Yf = sp.Function("y")(v)
    loc = {"x": x, "t": t, "C": Cs, "c": cs, "m": ms, "p": ps, "a": a_, "b": b_, "k": k_, "E": sp.E, "log": sp.log,
           "Y": Yf, "YP": sp.Derivative(Yf, v), "DIFF": (lambda e: sp.diff(e, v)), "Rational": sp.Rational, **fonctions}
    try:
        e = parse_expr(s, local_dict=loc, transformations=TRANSFO)
    except Exception:
        return None
    if not isinstance(e, sp.Expr):
        return None
    if lim:
        e = sp.limit(e, {"x": x, "t": t}[lim], oo)
    if integ:
        bornes = [vers_sympy(z_, k, q) for z_ in integ[:2]]
        if None in bornes:
            return None
        e = sp.integrate(e, ({"x": x, "t": t}[integ[2]], bornes[0], bornes[1]))
    if ab:
        e = e.subs(ab)
    return e


OPS = r"(\\iff|\\neq|\\leqslant|\\geqslant|\\leq|\\geq|\\approx|=|<|>)"
stats = {"nombres": 0, "identites": 0, "edo": 0, "solutions": 0, "inconnues": 0, "approx": 0, "differents": 0,
         "inegalites": 0, "equivalences": 0, "generales": 0, "affectations": 0, "illisibles": 0, "centrees": 0, "mapsto": 0}
ILLISIBLES, GENERALES = [], set()
# formules générales admises (paramètres a, b, k libres)
GEN_OK = {"y' = ay", "y' = ay + b", "y' = ay + f", "a \\neq 0", "a < 0", "a > 0", "k \\neq 0", "y = c", "ac + b = 0",
          "x \\mapsto C\\mathrm{e}^{ax}", "x \\mapsto -\\dfrac{b}{a}", "x \\mapsto C\\mathrm{e}^{ax} - \\dfrac{b}{a}",
          "\\lim\\limits_{x \\to +\\infty} \\mathrm{e}^{ax} = 0", "\\lim\\limits_{x \\to +\\infty} \\mathrm{e}^{ax} = +\\infty"}


def decimales(brut):
    m_ = re.search(r"\{,\}(\d+)\s*$", brut.strip())
    return len(m_.group(1)) if m_ else 0


def Yde(v):
    return sp.Function("y")(v)


def lineaire(diff, v):
    """diff = α y' + β y + γ → (α, β, γ), ou None si ce n'est pas linéaire en y."""
    Yf = Yde(v)
    D = sp.Derivative(Yf, v)
    e = sp.expand(diff)
    al = e.coeff(D)
    reste = sp.expand(e - al * D)
    be = reste.coeff(Yf)
    ga = sp.expand(reste - be * Yf)
    if ga.has(Yf) or al.has(Yf) or be.has(Yf) or ga.has(D):
        return None
    return al, be, ga


def edo_ou_solution(g, d, k, q, ou, brut):
    v = VAR[k]
    lin = lineaire(g - d, v)
    if lin is None:
        ok(False, f"{ou} : équation en y illisible « {brut} »")
        return None
    al, be, ga = lin
    if al != 0:
        a, gg = sp.simplify(-be / al), sp.simplify(-ga / al)
        stats["edo"] += 1
        bons = [n_ for n_ in EDO_Q.get((k, q), []) if sp.simplify(a - EDO[n_][0]) == 0 and sp.simplify(gg - EDO[n_][1]) == 0]
        ok(bool(bons), f"{ou} : équation différentielle étrangère à la question « {brut} » (y' = {a}·y + {gg})")
        return ("edo", a, gg)
    if be == 0:
        ok(False, f"{ou} : relation en y vide « {brut} »")
        return None
    sol = sp.simplify(-ga / be)
    stats["solutions"] += 1
    bons = [n_ for n_ in EDO_Q.get((k, q), []) if resout(sol, n_)]
    droite = any(sp.simplify(sol - dr) == 0 for dr in DROITES.get((k, q), []))
    ok(bool(bons) or droite, f"{ou} : « {brut} » : {sol} n’est solution d’aucune équation de la question")
    return ("sol", sol)


def inegalite(diff, op, k, q, ou, brut):
    """diff op 0, avec op parmi <, >, ≤, ≥."""
    v = VAR[k]
    stats["inegalites"] += 1
    if not diff.free_symbols:
        sens = {"<": diff < 0, ">": diff > 0, "\\leq": diff <= 0, "\\leqslant": diff <= 0, "\\geq": diff >= 0, "\\geqslant": diff >= 0}[op]
        ok(bool(sens), f"{ou} : inégalité fausse « {brut} »")
        return None
    if diff.free_symbols - {v}:
        ok(False, f"{ou} : inégalité générale non prévue « {brut} »")
        return None
    pos = {"<": (-diff).is_positive, ">": diff.is_positive, "\\leq": (-diff).is_nonnegative, "\\leqslant": (-diff).is_nonnegative,
           "\\geq": diff.is_nonnegative, "\\geqslant": diff.is_nonnegative}[op]
    if pos:
        return sp.S.Reals
    rel = {"<": diff < 0, ">": diff > 0, "\\leq": diff <= 0, "\\leqslant": diff <= 0, "\\geq": diff >= 0, "\\geqslant": diff >= 0}[op]
    ens = sp.solveset(rel, v, sp.S.Reals)
    attendu = ENS.get((k, q))
    ok(attendu is not None and meme_ensemble(ens, attendu), f"{ou} : « {brut} » : solutions {ens}, attendues {attendu}")
    return ens


def meme_ensemble(e1, e2):
    if e1 == e2:
        return True
    if isinstance(e1, sp.Interval) and isinstance(e2, sp.Interval):
        return (e1.left_open, e1.right_open) == (e2.left_open, e2.right_open) and \
            all((p_ == q_) or (p_.is_finite and q_.is_finite and abs(float(p_) - float(q_)) < 1e-12) for p_, q_ in ((e1.inf, e2.inf), (e1.sup, e2.sup)))
    return False


def segment(seg, k, q, ab, ou, brut):
    """Une relation simple (un seul signe) d'une équivalence : renvoie son « sens » pour comparer."""
    m2_ = re.split(OPS, seg)
    if len(m2_) != 3:
        ok(False, f"{ou} : équivalence illisible « {brut} »")
        return None
    g, op, d = vers_sympy(m2_[0], k, q, ab), m2_[1], vers_sympy(m2_[2], k, q, ab)
    if g is None or d is None:
        ok(False, f"{ou} : équivalence illisible « {brut} »")
        return None
    v = VAR[k]
    if g.has(Yde(v)) or d.has(Yde(v)):
        r_ = edo_ou_solution(g, d, k, q, ou, brut)
        return r_[:3] if r_ and r_[0] == "edo" else r_
    diff = sp.simplify(g - d)
    inc = diff.free_symbols & {Cs, cs, ms, ps}
    if op == "=" and inc:
        att = ATT.get((k, q), {})
        ok(inc <= set(att) and sp.simplify(diff.subs(att)) == 0, f"{ou} : « {seg.strip()} » faux pour {att}")
        sym = sorted(inc, key=str)[0]
        return ("inc", sym, sp.solveset(diff, sym))
    if op in ("<", ">", "\\leq", "\\geq", "\\leqslant", "\\geqslant"):
        return ("ens", inegalite(diff, op, k, q, ou, brut))
    if op == "=" and v in diff.free_symbols:
        return ("ens", sp.solveset(diff, v, sp.S.Reals))
    ok(False, f"{ou} : équivalence illisible « {brut} »")
    return None


def relations(brut, k, q, ctx, ou):
    brut = re.sub(r"^\(?[EF](?:_\{?\d\}?)?\)?\s*:\s*", "", brut.strip())
    if brut in GEN_OK:
        stats["generales"] += 1
        GENERALES.add(brut)
        return
    if "\\mapsto" in brut:
        var_, expr = brut.split("\\mapsto", 1)
        e = vers_sympy(expr, k, q, ctx["ab"])
        stats["mapsto"] += 1
        ok(e is not None and var_.strip() == str(VAR[k]), f"{ou} : fonction illisible « {brut} »")
        if e is not None:
            ok(any(resout(e, n_) for n_ in EDO_Q.get((k, q), [])), f"{ou} : « {brut} » n’est solution d’aucune équation de la question")
        return
    if not re.search(OPS, brut) or re.search(r"\\in\b|\\mathbb|;|\\mathcal", brut):
        return
    if any(not m_.strip() for m_ in re.split(OPS, brut)[0::2]):
        return                    # « C = » suivi d’une liste : légende
    segments = re.split(r"\\iff", brut)
    if len(segments) > 1:
        sens = [segment(sg, k, q, ctx["ab"], ou, brut) for sg in segments]
        stats["equivalences"] += 1
        if None in sens:
            return
        ok(all(s__[0] == sens[0][0] for s__ in sens), f"{ou} : équivalence entre relations de natures différentes « {brut} »")
        if sens[0][0] == "edo":
            ok(all(sp.simplify(s__[1] - sens[0][1]) == 0 and sp.simplify(s__[2] - sens[0][2]) == 0 for s__ in sens),
               f"{ou} : « {brut} » : équations différentielles non équivalentes")
        elif sens[0][0] in ("inc", "ens"):
            ok(all(meme_ensemble(s__[-1], sens[0][-1]) for s__ in sens), f"{ou} : « {brut} » : solutions différentes {[s__[-1] for s__ in sens]}")
        return
    morceaux = re.split(OPS, brut)
    membres, ops = morceaux[0::2], morceaux[1::2]
    if len(ops) == 1 and ops[0] == "=" and membres[0].strip() in ("a", "b", "C", "c", "m", "p", "x", "t"):
        nom_ = membres[0].strip()
        val = vers_sympy(membres[1], k, q)
        stats["affectations"] += 1
        if nom_ in ("x", "t"):
            ok(val is not None and not val.free_symbols, f"{ou} : valeur illisible « {brut} »")
            return
        if nom_ in ("a", "b"):
            edo_ = EDO[EDO_Q[(k, q)][0]] if EDO_Q.get((k, q)) else None
            attendu = None if edo_ is None else (edo_[0] if nom_ == "a" else edo_[1])
            ok(val is not None and attendu is not None and sp.simplify(val - attendu) == 0, f"{ou} : {brut} ≠ coefficient de l’équation ({attendu})")
            if val is not None:
                ctx["ab"][{"a": a_, "b": b_}[nom_]] = val
            return
        sym = {"C": Cs, "c": cs, "m": ms, "p": ps}[nom_]
        ok(val is not None and sym in ATT.get((k, q), {}) and sp.simplify(val - ATT[(k, q)][sym]) == 0,
           f"{ou} : {brut} ≠ valeur attendue ({ATT.get((k, q), {}).get(sym)})")
        return
    vals = [vers_sympy(m_, k, q, ctx["ab"]) for m_ in membres]
    if None in vals:
        stats["illisibles"] += 1
        ILLISIBLES.append(f"{ou} : {brut}")
        return
    v = VAR[k]
    for i, op in enumerate(ops):
        g, d = vals[i], vals[i + 1]
        if g.has(Yde(v)) or d.has(Yde(v)):
            if sp.simplify(sp.expand(g - d)) == 0 and op == "=":
                stats["identites"] += 1
                continue
            ok(op == "=", f"{ou} : relation en y inattendue « {brut} »")
            edo_ou_solution(g, d, k, q, ou, brut)
            continue
        diff = sp.simplify(sp.expand(g - d))
        fs = diff.free_symbols
        if op == "=":
            if diff == 0:
                stats["identites" if (g.free_symbols or d.free_symbols) else "nombres"] += 1
                continue
            if fs & {a_, b_, k_}:
                ok(False, f"{ou} : formule générale non prévue « {brut} »")
                continue
            if fs & {Cs, cs, ms, ps}:
                att = ATT.get((k, q), {})
                stats["inconnues"] += 1
                ok(fs & {Cs, cs, ms, ps} <= set(att) and sp.simplify(diff.subs(att)) == 0, f"{ou} : « {brut} » faux pour {att}")
                continue
            ok(False, f"{ou} : égalité fausse « {brut} » (écart {diff})")
        elif op == "\\neq":
            stats["differents"] += 1
            ok(diff != 0 and not (fs & {Cs, cs, ms, ps, a_, b_}), f"{ou} : « {brut} » : les deux membres sont égaux")
        elif op == "\\approx":
            stats["approx"] += 1
            n_ = decimales(membres[i + 1])
            ok(not fs and abs(float(diff)) <= 0.5 * 10 ** -n_ + 1e-9, f"{ou} : valeur approchée fausse « {brut} » (écart {float(diff) if not fs else fs})")
        else:
            if fs & {a_, b_, k_, Cs, cs}:
                ok(False, f"{ou} : inégalité générale non prévue « {brut} »")
                continue
            if membres[i].strip() == str(v) or membres[i + 1].strip() == str(v):
                if diff.free_symbols == {v} and (k, q) not in ENS:
                    ok(sp.simplify(diff - v) == 0 and op in ("\\geqslant", "\\geq"), f"{ou} : domaine inattendu « {brut} »")
                    continue
            inegalite(diff, op, k, q, ou, brut)


def blocs(txt):
    return [b for b in re.split(r"\n\s*\n|\n(?=::: )|\n:::\n", txt) if b.strip()]


FORMULE = r"\$\$(.+?)\$\$|\$([^$]+)\$"


def formules(txt):
    return [" ".join((m_.group(1) or m_.group(2)).split()) for m_ in re.finditer(FORMULE, txt, re.S)]


def chaines(centree):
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


def parcourir(txt, k, q, ou, ctx=None):
    ctx = ctx or {"ab": {}}
    for bloc in blocs(txt):
        for m_ in re.finditer(FORMULE, bloc, re.S):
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
ok(GENERALES <= GEN_OK, f"formules générales : {GENERALES - GEN_OK}")
ok(not ILLISIBLES, f"formules illisibles : {ILLISIBLES}")
NB_PAGE = dict(stats)

ok(stats["nombres"] >= 50 and stats["identites"] >= 45 and stats["edo"] >= 20 and stats["solutions"] >= 6 and stats["inconnues"] >= 18
   and stats["approx"] >= 14 and stats["differents"] >= 7 and stats["inegalites"] >= 25 and stats["equivalences"] >= 8
   and stats["mapsto"] >= 14 and stats["centrees"] >= 19 and stats["affectations"] >= 20, f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée ; phrases refaites
def question(k, q):
    corr = EXOS[k].split("[CORRECTION]", 1)[1]
    for qq in re.split(r"^#### Question ", corr, flags=re.M)[1:]:
        if qq.startswith(f"{q} "):
            return qq
    return ""


def resultat(k, q):
    m_ = re.search(r"::: resultat\n(.*?)\n:::", question(k, q), re.S)
    return m_.group(1) if m_ else ""


def enonce(k):
    return EXOS[k].split("[CORRECTION]", 1)[0]


def nq(v):
    """Nombre exact (Rational) écrit comme dans la page : 2{,}5, -\\dfrac{2}{3}…"""
    v = sp.Rational(v)
    return FIG.nb(F(int(v.p), int(v.q)))


def expo(a, v):
    """Exposant écrit comme dans la page : -5x, -0{,}25t, -\\frac{2}{3}x."""
    a = sp.Rational(a)
    signe = "-" if a < 0 else ""
    if abs(a) == 1:
        return f"{signe}{v}"
    return f"{signe}{nq(abs(a)).replace(chr(92) + 'dfrac', chr(92) + 'frac')}{v}"


def ex(a, v):
    return f"\\mathrm{{e}}^{{{expo(a, v)}}}"


def ar(v, d):
    return FIG.arr(float(v), d)


def lin_(m, p, v="x"):
    m, p = sp.Rational(m), sp.Rational(p)
    s = f"{'' if m == 1 else '-' if m == -1 else nq(m)}{v}"
    return s + ("" if p == 0 else f" + {nq(p)}" if p > 0 else f" - {nq(-p)}")


U = lambda s: s.replace("-", "−")
# exercice 1
ecrit(f"$(E_1) : y' + {-fk}y = 0$ et $(E_2) : y' = {a2}y + {b2}$", "Ex1 énoncé : équations")
ecrit(f"la fonction $f$ définie sur $\\mathbb{{R}}$ par $f(x) = {fA}{ex(fk, 'x')}$ est solution de $(E_1)$", "Ex1 énoncé Q1")
ecrit(f"la solution $g$ de $(E_2)$ telle que $g(0) = {g0}$", "Ex1 énoncé Q3")
ecrit(f"Résoudre l’équation différentielle $(E_3) : {e3p}y' + {e3y}y = {e3s}$.", "Ex1 énoncé Q4")
ecrit(f"$f'(x) + {-fk}f(x) = 0$ pour tout réel $x$ : $f$ est solution de $(E_1)$. Les solutions de $(E_1)$ sont les fonctions "
      f"$x \\mapsto C{ex(fk, 'x')}$, $C \\in \\mathbb{{R}}$.", "Ex1 Q1 résultat", resultat(1, 1))
ecrit(f"La solution constante de $(E_2)$ est $x \\mapsto {nq(c12)}$. Les solutions de $(E_2)$ sont les fonctions $x \\mapsto C{ex(a2, 'x')} + "
      f"{nq(c12)}$, $C \\in \\mathbb{{R}}$.", "Ex1 Q2 résultat", resultat(1, 2))
ecrit(f"$g(x) = {nq(c12)} - {nq(-C13)}{ex(a2, 'x')}$ et $\\lim\\limits_{{x \\to +\\infty}} g(x) = {nq(c12)}$ : la courbe de $g$ se rapproche de la droite "
      f"d’équation $y = {nq(c12)}$.", "Ex1 Q3 résultat", resultat(1, 3))
ecrit(f"Les solutions de $(E_3)$ sont les fonctions $x \\mapsto C{ex(a3, 'x')} + {nq(c14)}$, où $C$ est un réel.", "Ex1 Q4 résultat", resultat(1, 4))
# exercice 2
ecrit(f"$(E) : y' + {e2y}y = {e2m}x + {e2p}$, d’inconnue $y$", "Ex2 énoncé : équation")
ecrit(f"Déterminer la solution $f$ de $(E)$ telle que $f(0) = {f20}$.", "Ex2 énoncé Q3")
ecrit(f"$(E_0) : y' + {e2y}y = 0$", "Ex2 énoncé Q2")
ecrit(f"$m = {nq(m2)}$ et $p = {nq(p2)}$ : la fonction $u$ définie par $u(x) = {lin_(m2, p2)}$ est solution de $(E)$.", "Ex2 Q1 résultat", resultat(2, 1))
ecrit(f"Les solutions de $(E)$ sont les fonctions $x \\mapsto C{ex(-e2y, 'x')} + {lin_(m2, p2)}$, où $C$ est un réel. Leurs courbes se rapprochent "
      f"toutes de la droite d’équation $y = {lin_(m2, p2)}$.", "Ex2 Q2 résultat", resultat(2, 2))
ecrit(f"$f(x) = {nq(C23)}{ex(-e2y, 'x')} + {lin_(m2, p2)}$ pour tout réel $x$.", "Ex2 Q3 résultat", resultat(2, 3))
ecrit(f"l’écart $f(x) - u(x) = {nq(C23)}{ex(-e2y, 'x')}$ tend vers $0$ en $+\\infty$", "Ex2 Q4 résultat", resultat(2, 4))
ok(C23 > 0, "Ex2 Q4 : C > 0, donc la courbe est au-dessus de la droite")
ecrit("$\\mathcal{C}$ est au-dessus de $D$ sur $\\mathbb{R}$", "Ex2 Q4 : position", resultat(2, 4))
# exercice 3
ecrit(f"pour tout $t \\geqslant 0$, $L'(t) = {nq(K3)}\\,({LM} - L(t))$. À la mise en bassin, la truite mesure ${L0}$ cm.", "Ex3 énoncé : modèle")
ecrit(f"ce qu’il reste à grandir pour atteindre ${LM}$ cm, avec le coefficient ${nq(K3)}$", "Ex3 énoncé : coefficient")
ecrit(f"1. Montrer que $L$ est la solution de $(F) : y' = {nq(-K3)}y + {nq(K3 * LM)}$ telle que $L(0) = {L0}$.", "Ex3 énoncé Q1")
ecrit(f"puis en déduire que $L(t) = {c32} - {-C32}{ex(-K3, 't')}$ pour tout $t \\geqslant 0$.", "Ex3 énoncé Q2")
ecrit(f"Donner la longueur de la truite au bout de ${T3}$ ans, au millimètre près.", "Ex3 énoncé Q3")
ecrit(f"Au bout de combien de temps la truite dépasse-t-elle ${S3}$ cm ?", "Ex3 énoncé Q4")
ecrit(f"$L$ est la solution de $(F) : y' = {nq(-K3)}y + {nq(K3 * LM)}$ telle que $L(0) = {L0}$.", "Ex3 Q1 résultat", resultat(3, 1))
ecrit(f"Pour tout $t \\geqslant 0$, $L(t) = {c32} - {-C32}{ex(-K3, 't')}$.", "Ex3 Q2 résultat", resultat(3, 2))
L4 = L3.subs(t, T3)
ecrit(f"$L$ est strictement croissante et $\\lim\\limits_{{t \\to +\\infty}} L(t) = {c32}$ : la truite grandit toujours, sans jamais atteindre ${c32}$ cm. "
      f"Au bout de ${T3}$ ans, elle mesure environ ${ar(L4, 1)}$ cm.", "Ex3 Q3 résultat", resultat(3, 3))
r3 = sp.Rational(LM - L0, LM - S3)
t3 = float(SEUIL3.inf)
mois3 = round((t3 - int(t3)) * 12)
ok(abs(float(sp.log(r3) / K3) - t3) < 1e-12, "Ex3 Q4 : seuil = 4 ln(30/7)")
ecrit(f"La truite dépasse ${S3}$ cm pour $t > {1 / K3}\\ln\\left(\\dfrac{{{r3.p}}}{{{r3.q}}}\\right)$, c’est-à-dire au bout d’environ ${ar(t3, 2)}$ ans, "
      f"soit ${int(t3)}$ ans et ${mois3}$ mois.", "Ex3 Q4 résultat", resultat(3, 4))
# exercice 4
ecrit(f"Un parachutiste saute d’un hélicoptère immobile à ${nq(ALT)}$ m d’altitude.", "Ex4 énoncé : altitude")
ecrit(f"$(E) : y' = {G4} - {nq(K4)}y$ telle que $v(0) = 0$.", "Ex4 énoncé : équation")
ecrit(f"1. Résoudre $(E)$, puis montrer que, pour tout $t \\geqslant 0$, $v(t) = {c41} - {-C41}{ex(-K4, 't')}$.", "Ex4 énoncé Q1")
ecrit(f"3. À partir de quel instant la vitesse dépasse-t-elle ${S4}$ m/s ?", "Ex4 énoncé Q3")
ecrit(f"4. La distance parcourue entre les instants $0$ et ${T4}$ est $d({T4}) = \\displaystyle\\int_{{0}}^{{{T4}}} v(t)\\,\\mathrm{{d}}t$.", "Ex4 énoncé Q4")
ecrit(f"5. Le parachute doit être ouvert avant de descendre sous ${nq(OUV)}$ m d’altitude. Le parachutiste l’ouvre au bout de ${T4}$ s", "Ex4 énoncé Q5")
ecrit(f"Les solutions de $(E)$ sont les fonctions $t \\mapsto C{ex(-K4, 't')} + {c41}$, $C \\in \\mathbb{{R}}$, et $v(t) = {c41} - {-C41}{ex(-K4, 't')}$ "
      f"pour tout $t \\geqslant 0$.", "Ex4 Q1 résultat", resultat(4, 1))
kmh = c41 * R(36, 10)
ecrit(f"La vitesse augmente toujours et se rapproche de ${c41}$ m/s, soit ${kmh}$ km/h, sans l’atteindre. Au départ, $v'(0) = {G4}$ : la tangente à "
      f"l’origine a pour équation $y = {G4}t$, comme pour une chute sans frottement.", "Ex4 Q2 résultat", resultat(4, 2))
r4 = c41 / (c41 - S4)
t4 = float(SEUIL4.inf)
ok(abs(float(sp.log(r4) / K4) - t4) < 1e-12, "Ex4 Q3 : seuil = 5 ln 10")
ecrit(f"La vitesse dépasse ${S4}$ m/s pour $t > {1 / K4}\\ln({r4})$, c’est-à-dire après environ ${ar(t4, 2)}$ s.", "Ex4 Q3 résultat", resultat(4, 3))
cst4, coef4, ex4 = c41 * T4 + C41 / K4, -C41 / K4, -K4 * T4
ok(sp.simplify(cst4 + coef4 * sp.exp(ex4) - D15) == 0, "Ex4 Q4 : d(15) refait")
ecrit(f"$d({T4}) = {cst4} + {coef4}\\mathrm{{e}}^{{{ex4}}} \\approx {ar(D15, 2)}$ m : c’est l’aire sous la courbe de $v$ entre $0$ et ${T4}$.",
      "Ex4 Q4 résultat", resultat(4, 4))
alt15 = ALT - D15
ok(alt15 < OUV, "Ex4 Q5 : il est sous la limite")
ecrit(f"Non : au bout de ${T4}$ s, il est à environ ${ar(alt15, 2)}$ m d’altitude, soit environ ${ar(OUV - alt15, 2)}$ m sous la limite de ${nq(OUV)}$ m.",
      "Ex4 Q5 résultat", resultat(4, 5))

# ---------------------------------------------------------------- 2 bis. Phrases épinglées (refaites à partir des données)
# Fautes que les contrôles de relations ne voient pas (un « ≠ » qui reste vrai, un numéro de question, un
# indice d'équation, une borne d'intervalle, le texte d'en-tête ou de la FAQ) : chaque phrase est réécrite ici
# à partir des données et doit figurer telle quelle, une seule fois, dans la page (tests de mutation du 11/12/2026).
def epingle(fragment, quoi, ou=None):
    ou = CORPS if ou is None else ou
    ok(ou.count(fragment) == 1, f"phrase épinglée absente ou en double : {quoi} ({fragment})")


E1x, E2x, E0x = ex(fk, "x"), ex(a2, "x"), ex(-e2y, "x")
E3t, E4t = ex(-K3, "t"), ex(-K4, "t")
LIM = "\\lim\\limits_{%s \\to +\\infty}"
# en-tête et FAQ
epingle("4 exercices corrigés d’équations différentielles en Terminale : y′ = ay + b, second membre affine, croissance d’une truite et parachutiste type bac.",
        "description", TEXTE)
epingle("Résoudre y′ = ay et y′ = ay + b, trouver une solution particulière affine,", "chapo", TEXTE)
epingle("4 exercices : y′ = ay + b, second membre, modélisation, type bac", "résumé", TEXTE)
epingle("Pour a ≠ 0, on cherche d’abord la solution constante c, qui vérifie 0 = ac + b, soit c = −b/a, puis on lui ajoute les solutions Ce^(ax) de y′ = ay.",
        "FAQ 1 : méthode", TEXTE)
epingle("On cherche une fonction affine u(x) = mx + p, puis on identifie les coefficients.", "FAQ 3 : méthode", TEXTE)
epingle("Que deviennent les solutions de y′ = ay + b quand x tend vers +∞ ?", "FAQ 4 : question", TEXTE)
epingle("Si a < 0, e^(ax) tend vers 0 : toutes les solutions se rapprochent de la solution constante −b/a.", "FAQ 4 : a < 0", TEXTE)
epingle("Si a > 0, elles s’en éloignent, sauf la solution constante elle-même.", "FAQ 4 : a > 0", TEXTE)
# introduction et liens
epingle("Un réflexe à prendre dès l’exercice 1 : quand vous avez trouvé une solution, **dérivez-la et remplacez** dans l’équation.", "conseil de l’introduction")
epingle("- **Second membre** : si $u$ est une solution de $y' = ay + f$, les solutions de cette équation sont les fonctions $u + z$, où $z$ est "
        "une solution de $y' = ay$.", "rappel : second membre")
epingle("sert au calcul de distance de l’exercice 4,", "lien vers les primitives")
epingle("*Équations y′ = ay et y′ = ay + b, solution constante, condition initiale · Facile · 20 minutes*", "sous-titre de l’exercice 1")
epingle("*Solution particulière, solutions de y′ = ay + f, condition initiale, position relative · Moyen · 25 minutes*", "sous-titre de l’exercice 2")
# exercice 1 : énoncé
epingle(f"1. Vérifier que la fonction $f$ définie sur $\\mathbb{{R}}$ par $f(x) = {fA}{E1x}$ est solution de $(E_1)$, puis donner toutes les solutions de $(E_1)$.",
        "Ex1 énoncé Q1 complet")
epingle("2. Déterminer la solution constante de $(E_2)$, puis toutes les solutions de $(E_2)$.", "Ex1 énoncé Q2 complet")
epingle(f"3. Déterminer la solution $g$ de $(E_2)$ telle que $g(0) = {g0}$, puis sa limite en $+\\infty$.", "Ex1 énoncé Q3 complet")
epingle(f"4. Résoudre l’équation différentielle $(E_3) : {e3p}y' + {e3y}y = {e3s}$.", "Ex1 énoncé Q4 complet")
# exercice 1 : corrigé
epingle(f"Ensuite, $(E_1)$ s’écrit $y' = {fk}y$ : c’est la forme $y' = ay$, avec $a = {fk}$.", "Ex1 Q1 méthode")
epingle(f"= 0\n\\end{{aligned}}\n$$\ndonc $f$ est solution de $(E_1)$.", "Ex1 Q1 conclusion du calcul")
epingle(f"$(E_1)$ équivaut à $y' = {fk}y$. Ses solutions sont les fonctions $x \\mapsto C{E1x}$, où $C$ est un réel ; $f$ est celle obtenue avec $C = {fA}$.",
        "Ex1 Q1 étape")
ok(sp.diff(sp.exp(-fk * x), x) + (-fk) * sp.exp(-fk * x) == 2 * (-fk) * sp.exp(-fk * x), "Ex1 Q1 erreur : (e^{5x})' + 5e^{5x} = 10e^{5x}")
epingle(f"Oublier le signe en passant ${-fk}y$ de l’autre côté : $(E_1)$ s’écrit $y' = {fk}y$, avec $a = {fk}$. L’exponentielle de ${-fk}x$ ne convient "
        f"pas, car $\\left(\\mathrm{{e}}^{{{-fk}x}}\\right)' + {-fk}\\mathrm{{e}}^{{{-fk}x}} = {-2 * fk}\\mathrm{{e}}^{{{-fk}x}} \\neq 0$.", "Ex1 Q1 erreur")
epingle(f"elle est solution de $(E_2)$ si et seulement si $0 = {a2}c + {b2}$. On lui ajoute ensuite les solutions de $y' = {a2}y$, l’équation sans le terme constant.",
        "Ex1 Q2 méthode")
epingle(f"La fonction constante égale à ${nq(c12)}$ est solution de $(E_2)$.", "Ex1 Q2 solution constante")
ok(-a2 * c12 == b2, "Ex1 Q2 : -4(y - 2,5) = -4y + 10")
epingle(f"Une fonction $y$ est solution de $(E_2)$ si et seulement si $y - {nq(c12)}$ est solution de $y' = {a2}y$, car $(y - {nq(c12)})' = y'$ et "
        f"${a2}(y - {nq(c12)}) = {a2}y + {b2}$. Donc $y(x) - {nq(c12)} = C{E2x}$, soit $y(x) = C{E2x} + {nq(c12)}$.", "Ex1 Q2 étape")
ba = R(b2, a2)
epingle(f"avec $a = {a2}$ et $b = {b2}$, $\\dfrac{{b}}{{a}} = {nq(ba)}$, et ${a2} \\times ({nq(ba)}) + {b2} = {nq(a2 * ba + b2)} \\neq 0$, alors que "
        f"${a2} \\times {nq(c12)} + {b2} = 0$.", "Ex1 Q2 erreur")
epingle(f"D’après la question 2, $g(x) = C{E2x} + {nq(c12)}$ pour un certain réel $C$. La condition $g(0) = {g0}$ donne une équation d’inconnue $C$. "
        f"Pour la limite, on utilise ${LIM % 'x'} {E2x} = 0$.", "Ex1 Q3 méthode")
epingle(f"${LIM % 'x'} {E2x} = 0$, donc ${LIM % 'x'} g(x) = {nq(c12)}$.", "Ex1 Q3 limite")
epingle(f"Oublier la solution constante en calculant $g(0)$ : $g(0) = C + {nq(c12)}$, et non $C$. Sans elle, on garderait la fonction constante "
        f"$x \\mapsto {nq(c12)}$, qui ne vérifie pas la condition, car ${nq(c12)} \\neq {g0}$.", "Ex1 Q3 erreur")
epingle(f"On divise par ${e3p}$ pour se ramener à la forme $y' = ay + b$, puis on applique le cours", "Ex1 Q4 méthode")
epingle("::: etape La forme y′ = ay + b\n", "Ex1 Q4 titre d’étape")
hh = sp.exp(-e3y * x) + R(e3s, e3y)
ok(sp.expand(e3p * sp.diff(hh, x) + e3y * hh) == (-e3p * e3y + e3y) * sp.exp(-e3y * x) + e3s, "Ex1 Q4 erreur : 3h' + 2h refait")
epingle(f"Oublier de diviser par ${e3p}$ : la fonction $h$ définie par $h(x) = {ex(-e3y, 'x')} + {nq(R(e3s, e3y))}$ n’est pas solution, car\n$$\n"
        f"\\begin{{aligned}}\n&{e3p}h'(x) + {e3y}h(x) \\\\\n&= {-e3p * e3y}{ex(-e3y, 'x')} + {e3y}{ex(-e3y, 'x')} + {e3y * R(e3s, e3y)} \\\\\n"
        f"&= {-e3p * e3y + e3y}{ex(-e3y, 'x')} + {e3s} \\neq {e3s}\n\\end{{aligned}}\n$$", "Ex1 Q4 erreur")
# exercice 2 : énoncé
epingle("1. Déterminer deux réels $m$ et $p$ tels que la fonction $u$ définie sur $\\mathbb{R}$ par $u(x) = mx + p$ soit solution de $(E)$.", "Ex2 énoncé Q1")
epingle(f"2. Démontrer qu’une fonction $y$ est solution de $(E)$ si et seulement si $y - u$ est solution de $(E_0) : y' + {e2y}y = 0$. "
        f"En déduire les solutions de $(E)$.", "Ex2 énoncé Q2")
epingle(f"3. Déterminer la solution $f$ de $(E)$ telle que $f(0) = {f20}$.", "Ex2 énoncé Q3 complet")
epingle("4. On note $\\mathcal{C}$ la courbe de $f$ et $D$ la droite qui représente $u$. Étudier la position de $\\mathcal{C}$ par rapport à $D$, "
        "puis la limite de $f(x) - u(x)$ en $+\\infty$.", "Ex2 énoncé Q4")
# exercice 2 : corrigé
mf, pf = nq(m2), nq(R(e2p, e2y))               # la faute : u(x) = 3x + 0,5, sans le terme u'
ok(e2y * (m2 * x + R(e2p, e2y)) == e2m * x + e2p and m2 + e2m * x + e2p != e2m * x + e2p, "Ex2 Q1 erreur refaite")
epingle(f"Oublier le terme $u'(x) = m$ : on chercherait seulement ${e2y}({mf}x + {pf}) = {e2m}x + {e2p}$. Or $({mf}x + {pf})' = {mf}$ : avec la dérivée, "
        f"le premier membre vaut ${mf} + {e2m}x + {e2p} = {e2m}x + {nq(m2 + e2p)} \\neq {e2m}x + {e2p}$.", "Ex2 Q1 erreur")
epingle(f"On se ramène ainsi à $(E_0)$, de la forme $y' = ay$ avec $a = {-e2y}$.", "Ex2 Q2 méthode")
epingle(f"Comme $u'(x) + {e2y}u(x) = {e2m}x + {e2p}$ pour tout $x$, une fonction $y$ vérifie $(E)$ si et seulement si $y' + {e2y}y = u' + {e2y}u$, "
        f"c’est-à-dire $(y - u)' + {e2y}(y - u) = 0$ : $y - u$ est solution de $(E_0)$.", "Ex2 Q2 étape")
epingle(f"$(E_0)$ s’écrit $y' = {-e2y}y$ : ses solutions sont les fonctions $x \\mapsto C{E0x}$, $C \\in \\mathbb{{R}}$.", "Ex2 Q2 solutions de (E0)")
epingle(f"Oublier la solution particulière : les fonctions $x \\mapsto C{E0x}$ sont les solutions de $(E_0)$, pas de $(E)$. Par exemple, "
        f"$\\left({E0x}\\right)' + {e2y}{E0x} = 0 \\neq {e2m}x + {e2p}$.", "Ex2 Q2 erreur")
epingle(f"$f(0) = C\\mathrm{{e}}^{{0}} + {nq(m2)} \\times 0 - {nq(-p2)} = C - {nq(-p2)}$, donc $C - {nq(-p2)} = {f20}$ et $C = {nq(C23)}$.", "Ex2 Q3 étape")
epingle(f"Oublier la partie affine en calculant $f(0)$ : $u(0) = {nq(p2)}$, donc $f(0) = C - {nq(-p2)}$, et la condition donne $C = {nq(C23)}$.", "Ex2 Q3 erreur")
epingle("On étudie le signe de la différence $f(x) - u(x)$ : si elle est positive, $\\mathcal{C}$ est au-dessus de $D$.", "Ex2 Q4 méthode")
epingle(f"Pour tout réel $x$, ${E0x} > 0$, donc ${nq(C23)}{E0x} > 0$ et $f(x) > u(x)$.", "Ex2 Q4 signe")
epingle(f"${LIM % 'x'} {E0x} = 0$, donc ${LIM % 'x'} \\left(f(x) - u(x)\\right) = 0$.", "Ex2 Q4 limite")
epingle(f"Par exemple, pour $x = 1$, $f(1) - u(1) = {nq(C23)}\\mathrm{{e}}^{{{-e2y}}} \\approx {ar(C23 * sp.exp(-e2y), 2)} > 0$.", "Ex2 Q4 erreur")
# exercice 3
epingle(f"2. Résoudre $(F)$, puis en déduire que $L(t) = {c32} - {-C32}{E3t}$ pour tout $t \\geqslant 0$.", "Ex3 énoncé Q2 complet")
epingle(f"3. Étudier le sens de variation de $L$ et sa limite en $+\\infty$, puis interpréter. Donner la longueur de la truite au bout de ${T3}$ ans, "
        f"au millimètre près.", "Ex3 énoncé Q3 complet")
epingle(f"4. Au bout de combien de temps la truite dépasse-t-elle ${S3}$ cm ?", "Ex3 énoncé Q4 complet")
epingle(f"À la mise en bassin, $t = 0$ et la truite mesure ${L0}$ cm : $L(0) = {L0}$.", "Ex3 Q1 condition initiale")
epingle(f"On dérive $L$ pour son sens de variation, on utilise ${LIM % 't'} {E3t} = 0$ pour la limite, puis on calcule $L({T3})$.", "Ex3 Q3 méthode")
epingle("$L$ est donc strictement croissante sur $[0\\,;+\\infty[$.", "Ex3 Q3 variations")
epingle(f"${LIM % 't'} {E3t} = 0$, donc ${LIM % 't'} L(t) = {c32}$.", "Ex3 Q3 limite")
epingle(f"$L({T3}) = {c32} - {-C32}\\mathrm{{e}}^{{{-K3 * T3}}} \\approx {ar(L4, 2)}$, soit ${ar(L4, 1)}$ cm au millimètre près.", "Ex3 Q3 longueur")
epingle(f"On résout l’inéquation $L(t) > {S3}$ : on isole l’exponentielle, puis on applique la fonction $\\ln$, strictement croissante sur $]0\\,;+\\infty[$.",
        "Ex3 Q4 méthode")
dlr = f"\\ln\\left(\\dfrac{{{r3.p}}}{{{r3.q}}}\\right)"
inv = f"\\ln\\left(\\dfrac{{{r3.q}}}{{{r3.p}}}\\right)"
epingle(f"${1 / K3}{dlr} \\approx {ar(t3, 2)}$ et ${ar(t3 - int(t3), 2)} \\times 12 \\approx {ar(round(t3 - int(t3), 2) * 12, 1)}$ : la durée est d’environ "
        f"${int(t3)}$ ans et ${mois3}$ mois.", "Ex3 Q4 conversion en mois")
epingle(f"Garder le sens de l’inégalité en divisant par ${nq(-K3)}$, un nombre négatif : ${nq(-K3)}t < {inv}$ donne $t > {-1 / K3}{inv}$, et "
        f"${-1 / K3}{inv} = {1 / K3}{dlr}$.", "Ex3 Q4 erreur")
# exercice 4
epingle(f"$v$ est la solution sur $[0\\,;+\\infty[$ de l’équation différentielle $(E) : y' = {G4} - {nq(K4)}y$ telle que $v(0) = 0$.", "Ex4 énoncé : intervalle")
epingle("2. Étudier le sens de variation de $v$ et sa limite en $+\\infty$. Interpréter le résultat, en km/h.", "Ex4 énoncé Q2")
epingle(f"On étudie le signe de $v'(t)$, puis la limite de ${E4t}$ en $+\\infty$. Pour convertir des m/s en km/h, on multiplie par $3{{,}}6$, car une heure "
        f"dure $3\\,600$ s et $3\\,600 \\div 1\\,000 = 3{{,}}6$.", "Ex4 Q2 méthode")
epingle("$v$ est donc strictement croissante sur $[0\\,;+\\infty[$.", "Ex4 Q2 variations")
epingle(f"${LIM % 't'} {E4t} = 0$, donc ${LIM % 't'} v(t) = {c41}$.", "Ex4 Q2 limite")
epingle(f"${c41} \\times 3{{,}}6 = {kmh}$ : la vitesse limite est de ${kmh}$ km/h.", "Ex4 Q2 conversion")
epingle(f"Croire que le parachutiste atteint ${c41}$ m/s : ${E4t} > 0$ pour tout $t$, donc $v(t) < {c41}$. Par exemple, "
        f"$v(20) = {c41} - {-C41}\\mathrm{{e}}^{{{-K4 * 20}}} \\approx {ar(v4.subs(t, 20), 2)}$.", "Ex4 Q2 erreur")
epingle(f"Garder le sens de l’inégalité en divisant par ${nq(-K4)}$ : on obtiendrait des instants où la vitesse est en fait plus petite. Par exemple, "
        f"$v(5) = {c41} - {-C41}\\mathrm{{e}}^{{{-K4 * 5}}} \\approx {ar(v4.subs(t, 5), 2)} < {S4}$.", "Ex4 Q3 erreur")
epingle(f"On cherche une primitive $V$ de $v$, puis $d({T4}) = V({T4}) - V(0)$. Une primitive de $\\mathrm{{e}}^{{kt}}$, avec $k \\neq 0$, est "
        f"$\\dfrac{{1}}{{k}}\\mathrm{{e}}^{{kt}}$.", "Ex4 Q4 méthode")
ok(sp.diff(coef4 * sp.exp(-K4 * t), t) == C41 * sp.exp(-K4 * t), "Ex4 Q4 erreur : (250e^{-0,2t})' = -50e^{-0,2t}")
epingle(f"Se tromper de signe dans la primitive : $\\left({-coef4}{E4t}\\right)' = {-C41}{E4t} \\neq {C41}{E4t}$. C’est "
        f"$\\left({coef4}{E4t}\\right)' = {C41}{E4t}$ qui convient.", "Ex4 Q4 erreur")
epingle(f"Au bout de ${T4}$ s, le parachutiste est descendu de $d({T4})$ mètres : son altitude est ${nq(ALT)} - d({T4})$. On la compare à l’altitude limite.",
        "Ex4 Q5 méthode")
ok(ALT - cst4 == OUV, "Ex4 Q5 : 1 500 - 500 = 1 000")
E15 = f"{coef4}\\mathrm{{e}}^{{{ex4}}}"
epingle(f"${E15} > 0$, donc ${nq(ALT - cst4)} - {E15} < {nq(OUV)}$ : il est trop bas de ${E15} \\approx {ar(coef4 * sp.exp(ex4), 2)}$ m.", "Ex4 Q5 comparaison")
epingle(f"Comparer la distance parcourue à la limite : ${ar(D15, 2)} < {nq(OUV)}$ ne prouve rien. C’est l’altitude, ${nq(ALT)} - d({T4}) \\approx {ar(alt15, 2)}$, "
        f"qu’il faut comparer à ${nq(OUV)}$.", "Ex4 Q5 erreur")


# titres des questions, des étapes et durées
TITRES = ["Vérifier que f est solution de (E₁)", "La solution constante et les solutions de (E₂)", f"La solution g telle que g(0) = {g0}",
          f"Résoudre {e3p}y′ + {e3y}y = {e3s}", "La solution particulière affine u", "Les solutions de (E)", f"La solution f telle que f(0) = {f20}",
          "La position de 𝒞 par rapport à D", "L’équation vérifiée par L", "Les solutions de (F) et l’expression de L",
          f"Variations, limite et longueur au bout de {T3} ans", f"Quand la truite dépasse-t-elle {S3} cm ?", "Résoudre (E) et trouver v",
          "Variations et vitesse limite", f"Le seuil de {S4} m/s", f"La distance parcourue en {T4} s", "L’altitude à l’ouverture du parachute"]
ok(re.findall(r"^#### Question \d : (.+)$", CORPS, re.M) == TITRES, f"titres des questions : {re.findall(r'^#### Question \d : (.+)$', CORPS, re.M)}")
ok([l_ for l_ in re.findall(r"^::: etape (.+)$", CORPS, re.M) if re.search(r"[0-9₀-₉]", l_)] ==
   ["Le remplacement dans (E₁)", f"Le calcul de u′ + {e2y}u", "Les solutions de (E₀)", f"La longueur au bout de {T3} ans", "La condition v(0) = 0",
    f"L’altitude au bout de {T4} s"],
   f"titres des étapes : {[l_ for l_ in re.findall(r'^::: etape (.+)$', CORPS, re.M) if re.search(r'[0-9₀-₉]', l_)]}")
for q_ex in re.split(r"^#### Question ", CORPS, flags=re.M)[1:]:
    t_et = re.findall(r"^::: etape (.+)$", q_ex.split("[FIN_CORRECTION]")[0], re.M)
    ok(len(set(t_et)) == len(t_et), f"titres d’étapes en double : {t_et}")
ok(re.findall(r"· (\d+) minutes\*$", CORPS, re.M) == ["20", "25", "25", "45"], "durées des exercices")


# ---------------------------------------------------------------- 3. Figures
N_ = list(FIG.FIGURES)
figs = INFO["figures"]
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
QFIG = [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4),
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5)]
ok(len(QFIG) == len(N_) - 1, "une figure par énoncé et par question, plus la carte")
QDE = dict(zip(N_, QFIG))
# les appels [IMAGE_n] tombent dans l'énoncé ou la question de leur figure
for nom, (k, q) in QDE.items():
    n_img = N_.index(nom) + 1
    morceau = enonce(k) if q == 0 else question(k, q)
    ok(f"[IMAGE_{n_img}]" in morceau, f"figure {nom} : appelée hors de sa question (Ex{k} Q{q})")


def textes_fig(nom):
    s_ = FIG.TOUS.get(nom)
    if s_ is not None:
        return list(s_.textes)
    return list(FIG.COURBES[nom]["repere"].textes)


nb_fig = dict(stats)
FAM_EDO = {"E1": "E1", "E2": "E2", "E": "E", "L": "F", "V": "V"}
for nom, (k, q) in QDE.items():
    ctx = {"ab": {}}
    for t_ in textes_fig(nom):
        for brut in formules(t_):
            if brut == "C = 0":
                # légende « pour C = 0 » : la courbe verte est la solution de la famille pour C = 0
                dct_ = FIG.COURBES[nom]
                gen0 = SOLG[FAM_EDO[dct_["familles"][0][0]]].subs(Cs, 0)
                vert = [sp.sympify(f_, locals={"x": x, "t": t}) for f_ in dct_["fonctions"]] + [sp.nsimplify(d_) for d_ in dct_["droites"]]
                ok(any(sp.simplify(gen0 - e) == 0 for e in vert), f"figure {nom} : la courbe pour C = 0 n’est pas tracée")
                stats["affectations"] += 1
                continue
            relations(brut, k, q, ctx, f"figure {nom}")
ok(stats["edo"] - nb_fig["edo"] >= 3 and stats["solutions"] - nb_fig["solutions"] >= 12 and stats["mapsto"] - nb_fig["mapsto"] >= 5
   and stats["inconnues"] + stats["affectations"] - nb_fig["inconnues"] - nb_fig["affectations"] >= 6, f"figures : relations lues ({stats} / {nb_fig})")
ok(not ILLISIBLES, f"formules illisibles sur les schémas : {ILLISIBLES}")

# courbes : chaque tracé suit une fonction de la question ou une solution de la famille annoncée
FAM_EDO = {"E1": "E1", "E2": "E2", "E": "E", "L": "F", "V": "V"}
FONCS = {sp.srepr(sp.simplify(e)): e for e in (f1, g1, u2, f2, L3, v4)}
fstats = {"traces": 0, "familles": 0, "points": 0, "segments": 0, "graduations": 0}
for nom, dct in FIG.COURBES.items():
    k, q = QDE[nom]
    v = VAR[k]
    r_ = dct["repere"]
    fs = [sp.sympify(f_, locals={"x": x, "t": t}) for f_ in dct["fonctions"]]
    for f_ in fs:
        ok(any(sp.simplify(f_ - e) == 0 for e in (f1, g1, u2, f2, L3, v4)), f"courbe {nom} : {f_} n’est pas une fonction de la page")
    fam = dct["familles"]
    ok(len(fam) <= 1, f"courbe {nom} : une seule famille par schéma")
    vus_c = []
    for style, pts in r_.trace:
        fstats["traces"] += 1
        ok(len(pts) > 100, f"courbe {nom} : tracé trop grossier")
        if style == FIG.FAMILLE:
            ok(bool(fam), f"courbe {nom} : courbe grise sans famille annoncée")
            if not fam:
                continue
            gen = SOLG[FAM_EDO[fam[0][0]]]
            part, base = gen.subs(Cs, 0), sp.diff(gen, Cs)
            X0, Y0 = max(pts, key=lambda p_: abs(float(base.subs(v, p_[0]))))
            Cfit = (Y0 - float(part.subs(v, X0))) / float(base.subs(v, X0))
            ok(all(abs(float(gen.subs({Cs: Cfit, v: X}) - Y)) < 2e-3 for X, Y in pts[::9]), f"courbe {nom} : une courbe grise n’est pas une solution")
            vus_c.append(round(Cfit, 6))
            fstats["familles"] += 1
        else:
            ok(any(all(abs(float(f_.subs(v, X)) - Y) < 2e-3 for X, Y in pts[::9]) for f_ in fs), f"courbe {nom} : un tracé ne suit aucune fonction")
            if fs:
                a_t, b_t = pts[0][0], pts[-1][0]
                ok(a_t <= r_.x0 + 0.25 * (r_.x1 - r_.x0) and b_t >= r_.x0 + 0.7 * (r_.x1 - r_.x0), f"courbe {nom} : tracé trop court")
    if fam:
        ok(sorted(vus_c) == sorted(float(c_) for c_ in fam[0][1]), f"courbe {nom} : valeurs de C tracées {vus_c} ≠ annoncées {fam[0][1]}")
        leg = [t_ for t_ in r_.textes if "pour $C =$" in t_]
        ok(len(leg) == 1 and leg[0].endswith(FIG.liste_c(fam[0][1])), f"courbe {nom} : légende des valeurs de C")
        ok(", ".join(f"${nq(c_)}$" for c_ in fam[0][1][:-1]) + f" et ${nq(fam[0][1][-1])}$" in (leg[0] if leg else "")
           or leg and leg[0].endswith(FIG.liste_c(fam[0][1])), f"courbe {nom} : liste des C")
    # droites horizontales : solutions constantes ou seuils, toutes annoncées
    dr = [sp.nsimplify(d_) for d_ in dct["droites"]]
    ok(sorted(map(float, r_.horizontales)) == sorted(map(float, dr)), f"courbe {nom} : droites tracées {r_.horizontales} ≠ annoncées {dr}")
    for d_ in dr:
        ok(any(resout(sp.Integer(0) + d_, n_) for n_ in EDO_Q[(k, q)]) or any(sp.simplify(d_ - z_) == 0 for z_ in DROITES.get((k, q), [])),
           f"courbe {nom} : la droite y = {d_} n’est ni une solution ni un seuil de la question")
    # points marqués : sur une courbe ou une droite du schéma, à leur valeur exacte
    tang = dct.get("tangente")
    for (X, Y) in dct["points"]:
        fstats["points"] += 1
        sur = [abs(float(f_.subs(v, X)) - float(Y)) < 1e-9 for f_ in fs] + [abs(float(d_) - float(Y)) < 1e-9 for d_ in dr]
        if tang:
            sur.append(abs(tang[1] * float(X) + tang[0] - float(Y)) < 1e-9)
        ok(sum(sur) >= (2 if (k, q) in ENS or tang else 1), f"courbe {nom} : le point ({X} ; {Y}) n’est ni sur une courbe ni à une intersection")
        ok(f"{{{FIG.r4(X)}}}{{{FIG.r4(Y)}}}" in "\n".join(r_.traits), f"courbe {nom} : point ({X} ; {Y}) non dessiné")
        ok(r_.x0 < float(X) < r_.x1 and r_.y0 < float(Y) < r_.y1, f"courbe {nom} : point hors du cadre")
    # traits de lecture : ils mènent à un point marqué ; partie de l'axe : l'ensemble des solutions de l'inéquation
    tr_ = "\n".join(r_.traits)
    for g_ in re.findall(r"\\guide[sv]\{([-\d.]+)\}\{([-\d.]+)\}", tr_):
        ok(g_ in [(FIG.r4(X), FIG.r4(Y)) for X, Y in dct["points"]], f"courbe {nom} : trait de lecture {g_} qui ne mène à aucun point marqué")
    sols_ = re.findall(r"\\sol\{([-\d.]+)\}\{([-\d.]+)\}", tr_)
    ok(len(sols_) == (1 if (k, q) in ENS else 0), f"courbe {nom} : partie de l’axe marquée {sols_}")
    for a__, b__ in sols_:
        fin_ = max(p_[0] for _, pts_ in r_.trace for p_ in pts_)
        ok(abs(float(a__) - float(ENS[(k, q)].inf)) < 1e-4 and abs(float(b__) - fin_) < 1e-9,
           f"courbe {nom} : la partie marquée de l’axe ({a__} ; {b__}) n’est pas l’ensemble des solutions {ENS[(k, q)]}")
    # nombres écrits : graduations, coordonnées des points, droites, arrondis annoncés
    permis = [float(w) for w in r_.xt + r_.yt] + [float(p_[i]) for p_ in dct["points"] for i in (0, 1)] + [float(d_) for d_ in dr]
    arrondis = dct.get("arrondis", {})
    for t_ in r_.textes:
        if "pour $C =$" in t_:
            continue                    # légende : relue avec la famille
        for brut in formules(t_):
            if re.search(r"=|\\mapsto|\\approx|[a-zA-Z]", brut.replace("\\,", "").replace("{,}", "")):
                continue
            for morceau in re.split(r"\\,;|;", brut.strip("()").replace("\\left", "").replace("\\right", "")):
                val = vers_sympy(morceau, k, q)
                ok(val is not None and not val.free_symbols, f"courbe {nom} : nombre illisible {morceau}")
                if val is None or val.free_symbols:
                    continue
                fstats["graduations"] += 1
                n_ = decimales(morceau)
                juste = any(abs(float(val) - w) < 1e-9 for w in permis) or any(
                    abs(float(val) - float(av)) <= 0.5 * 10 ** -n_ + 1e-9 and n_ == nd for av, nd in arrondis.items())
                ok(juste, f"courbe {nom} : nombre écrit {morceau} ni graduation ni valeur du schéma")
ok(fstats["traces"] >= 30 and fstats["familles"] == 4 + 4 + 4 + 4 + 3 and fstats["points"] >= 10 and fstats["graduations"] >= 70, f"courbes lues : {fstats}")

# champ de directions : chaque segment a la pente donnée par l'équation, centré sur son point
C_CH = FIG.COURBES[N_[5]]
r_ = C_CH["repere"]
a_E, g_E, _ = EDO["E"]
pente = sp.sympify(C_CH["pente"], locals={"x": x, "y": sp.Symbol("y")})
ok(sp.simplify(pente - (a_E * sp.Symbol("y") + g_E)) == 0, "champ : pente = 6x + 1 − 2y")
y_s = sp.Symbol("y")
pentes_ecrites = [b_ for t_ in r_.textes for b_ in formules(t_) if "x" in b_ and "y" in b_ and "M" not in b_]
ok(len(pentes_ecrites) == 1 and sp.simplify(parse_expr(pentes_ecrites[0].replace("{,}", "."), local_dict={"x": x, "y": y_s},
   transformations=standard_transformations + (implicit_multiplication_application,)) - (a_E * y_s + g_E)) == 0,
   f"champ : pente écrite sous le schéma {pentes_ecrites}")
kx, ky = r_.w / (r_.x1 - r_.x0), r_.h / (r_.y1 - r_.y0)
for (X, Y, xa, ya, xb, yb) in r_.champ_segs:
    fstats["segments"] += 1
    p_ = float(a_E * Y + g_E.subs(x, X))
    ok(abs((yb - ya) - p_ * (xb - xa)) < 1e-9 and abs((xa + xb) / 2 - X) < 1e-12 and abs((ya + yb) / 2 - Y) < 1e-12,
       f"champ : segment en ({X} ; {Y}) de mauvaise pente")
    ok(abs(math.hypot((xb - xa) * kx, (yb - ya) * ky) - 0.3) < 1e-9, f"champ : segment en ({X} ; {Y}) de mauvaise longueur")
ok(fstats["segments"] >= 180, f"champ : {fstats['segments']} segments")
# tangente à l'origine (exercice 4, question 2) : du point (0 ; v(0)), de pente v'(0)
C42 = FIG.COURBES[N_[17]]
ok(C42["tangente"] == (0, G4) and sp.diff(v4, t).subs(t, 0) == C42["tangente"][1] and v4.subs(t, 0) == C42["tangente"][0], "tangente : y = 10t")
seg_t = [s__ for s__ in C42["repere"].segments if s__[0] == 0 and s__[1] == 0]
ok(len(seg_t) == 1 and abs(seg_t[0][3] - G4 * seg_t[0][2]) < 1e-9 and abs(seg_t[0][3] - float(c41)) < 1e-9, "tangente : tracée de l’origine jusqu’à y = 50")
# aire sous la courbe de v (exercice 4, question 4)
C44 = FIG.COURBES[N_[19]]
zone = C44["repere"].zones
ok(len(zone) == 1 and C44["zone"] == (0, T4) and zone[0][0] == 0 and zone[0][1] == T4, "aire : de 0 à 15")
ok(all(abs(h_ - float(v4.subs(t, X))) < 1e-9 and b__ == 0 for X, h_, b__ in zone[0][2]), "aire : entre la courbe de v et l’axe")
# écarts (exercice 2, question 4) : de la droite à la courbe
C24 = FIG.COURBES[N_[9]]
ecarts = [s__ for s__ in C24["repere"].segments if "Stealth" in s__[4]]
ok(sorted(e_[0] for e_ in ecarts) == sorted(float(z_) for z_ in C24["ecarts"]) and
   all(e_[0] == e_[2] and abs(e_[1] - float(u2.subs(x, e_[0]))) < 1e-9 and abs(e_[3] - float(f2.subs(x, e_[0]))) < 1e-9 for e_ in ecarts),
   "écarts : segments verticaux de la droite D à la courbe de f")

# schémas sans repère
S14 = FIG.TOUS[N_[4]]
ok(S14.mesures["coefficients"] == (F(int(a3.p), int(a3.q)), F(int(b3.p), int(b3.q)), F(int(c14.p), int(c14.q))), "Ex1 Q4 : a, b et −b/a")
ok(S14.textes[:3] == [f"${e3p}y' + {e3y}y = {e3s}$", f"${e3p}y' = -{e3y}y + {e3s}$", f"$y' = {nq(a3)}y + {nq(b3)}$"], f"Ex1 Q4 : étapes {S14.textes[:3]}")
S21 = FIG.TOUS[N_[6]]
u_sym = ms * x + ps
lignes_t = S21.mesures["tableau"]
expr_g = sp.expand(sp.diff(u_sym, x) + e2y * u_sym)
ok(lignes_t[0][0] == f"$u'(x) + {e2y}u(x)$" and lignes_t[1][0] == f"${e2m}x + {e2p}$", "Ex2 Q1 : en-têtes du tableau")
for (tete, (cx, cc)), e_ in zip(lignes_t, (expr_g, e2m * x + e2p)):
    lu_x, lu_c = vers_sympy(cx.strip("$"), 2, 1), vers_sympy(cc.strip("$"), 2, 1)
    ok(lu_x is not None and lu_c is not None and sp.expand(lu_x - e_.coeff(x)) == 0 and sp.expand(lu_c - e_.subs(x, 0)) == 0,
       f"Ex2 Q1 : cases de la ligne {tete}")
S30 = FIG.TOUS[N_[10]]
k_t = S30.mesures["echelle"]
ok(S30.mesures["truites"] == [(LM * k_t, LM), (L0 * k_t, L0)] or all(abs(d_ - r__ * k_t) < 1e-9 for d_, r__ in S30.mesures["truites"]), "truites à l’échelle")
ok([r__ for _, r__ in S30.mesures["truites"]] == [LM, L0], "truites : 64 cm et 4 cm")
tikz30 = S30.tikz()
for v_ in range(0, 71, 5):
    ok(f"({FIG.f3(v_ * k_t)},0.000) -- ({FIG.f3(v_ * k_t)},-" in tikz30, f"règle : graduation {v_} mal placée")
    if v_ % 10 == 0:
        ok(f"at ({FIG.f3(v_ * k_t)},{FIG.f3(-0.2)}) {{${v_}$}}" in tikz30, f"règle : nombre {v_} pas sous sa graduation")
for long_, y0_ in ((LM, 2.05), (L0, 0.42)):
    ok(f"({FIG.f3(long_ * k_t)},{FIG.f3(y0_)})" in tikz30, f"truite de {long_} cm : museau mal placé")
ok(f"taille maximale : ${LM}$ cm" in S30.textes and f"à la mise en bassin : ${L0}$ cm" in S30.textes, "truites : textes")
S31 = FIG.TOUS[N_[11]]
ok(S31.mesures["barre"] == (LM * k_t, k_t) and f"rectangle ({FIG.f3(LM * k_t)},0.550)" in S31.tikz(), "barre de 64 cm à l’échelle")
rects_ = [(float(a__), float(c__)) for a__, _, c__, _ in re.findall(r"\(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)", S31.tikz())]
xm_ = [c__ for a__, c__ in rects_ if a__ == 0 and abs(c__ - round(LM * k_t, 3)) > 1e-9]
ok(len(rects_) == 3 and rects_.count((0.0, round(LM * k_t, 3))) == 1 and len(xm_) == 1 and (xm_[0], round(LM * k_t, 3)) in rects_,
   f"barre de 64 cm : contour et deux parties à l’échelle {rects_}")
S40 = FIG.TOUS[N_[15]]
fo = S40.mesures["forces"]
(gP, bP, cP), (gF, bF, cF) = fo["P"], fo["f"]
ok(gP == gF == fo["G"] and bP[0] == gP[0] and bF[0] == gF[0] and bP[1] < gP[1] < bF[1], "forces : verticales, depuis G, P vers le bas et f vers le haut")
ok(abs(bP[1] - gP[1]) > abs(bF[1] - gF[1]) and cP != cF, "forces : P plus long que f (la vitesse augmente encore), couleurs différentes")
tikz40 = S40.tikz()
ok(f"(0.000,0.000) -- (0.000,{FIG.f3(bP[1])})" in tikz40 and f"(0.000,0.000) -- (0.000,{FIG.f3(bF[1])})" in tikz40, "forces : flèches dessinées depuis G")
S45 = FIG.TOUS[N_[20]]
b45 = S45.mesures["barre"]
e45 = 6.0 / ALT
ok(abs(b45["e"] - e45) < 1e-15 and abs(b45["dist"] - float(D15)) < 1e-9 and abs(b45["alt"] - float(alt15)) < 1e-9, "altitudes : données refaites")
tikz45 = S45.tikz()
ok(f"rectangle (0.550,{FIG.f3(ALT * e45)})" in tikz45 and f"(0.000,{FIG.f3(float(alt15) * e45)}) -- (0.550,{FIG.f3(float(alt15) * e45)})" in tikz45
   and f"({FIG.f3(-0.15)},{FIG.f3(OUV * e45)})" in tikz45, "altitudes : barre, trait de l’altitude et limite à l’échelle")
za, zb, ez, Y0z = b45["zoom"]
ok(za < float(alt15) < OUV < zb, "zoom : l’altitude et la limite sont dans le zoom")
ok(f"({FIG.f3(1.75)},{FIG.f3(Y0z + (float(alt15) - za) * ez)}) -- ({FIG.f3(1.75 + 0.7)},{FIG.f3(Y0z + (float(alt15) - za) * ez)})" in tikz45
   and f"({FIG.f3(1.75 - 0.12)},{FIG.f3(Y0z + (OUV - za) * ez)})" in tikz45, "zoom : altitude et limite à l’échelle du zoom")
for txt_ in (f"saut à ${nq(ALT)}$ m", f"$d({T4}) \\approx {ar(D15, 2)}$ m", f"${ar(OUV - alt15, 2)}$ m", f"limite : ${nq(OUV)}$ m",
             f"au bout de ${T4}$ s :\\\\${ar(alt15, 2)}$ m"):
    ok(txt_ in S45.textes, f"altitudes : texte {txt_} absent")

# schémas des énoncés : aucune réponse
ENONCES = {N_[0]: ("-4", "2{,}5", "-5x", "\\mathrm{e}^{-"), N_[5]: ("3x - 1", "\\mathrm{e}", "C"), N_[10]: ("60\\mathrm", "- 60", "41{,}9", "5{,}82", "\\mathrm{e}", "L(t) ="),
           N_[15]: ("50", "180", "11{,}51", "512", "\\mathrm{e}", "45")}
for nom, interdits in ENONCES.items():
    ecr = " | ".join(textes_fig(nom))
    ok(len(textes_fig(nom)) >= 3, f"énoncé : textes de {nom} non lus")
    ok(not [z for z in interdits if z in ecr], f"énoncé : le schéma {nom} donne une réponse ({[z for z in interdits if z in ecr]})")
alts = {f_["nom"]: f_["alt"] for f_ in figs}
for nom, interdits in ((N_[0], ("−4", "2,5", "−5x")), (N_[5], ("3x − 1", "e^(", "Ce")), (N_[10], ("− 60", "60e", "41,9", "5,82", "e^(", "50 cm")),
                       (N_[15], ("50", "180", "11,51", "512", "e^", "45"))):
    ok(not [z for z in interdits if z in alts[nom]], f"énoncé : le texte de l’image {nom} donne une réponse")


# textes des images, refaits à partir des données
def T(v):
    """Nombre en texte simple : 2,5 ; −40 ; 1 500 (espace insécable)."""
    v = sp.Rational(v)
    if v.q == 1:
        n_ = abs(int(v))
        s__ = f"{n_:,}".replace(",", "\u00a0")
        return ("−" if v < 0 else "") + s__
    return U(FIG.nb(F(int(v.p), int(v.q))).replace("{,}", ","))


def TE(a, v):
    """e^(−5x), e^(−0,25t)."""
    return f"e^({T(a)}{v})" if abs(a) != 1 else f"e^({'−' if a < 0 else ''}{v})"


def liste_t(Cs_):
    return ", ".join(T(c_) for c_ in Cs_[:-1]) + f" et {T(Cs_[-1])}"


def arr_t(v, d):
    return ar(v, d).replace("{,}", ",").replace("\\,", "\u00a0")


ALTS = [
    "Méthode en quatre étapes pour résoudre y′ = ay + b : écrire l’équation sous cette forme, chercher la solution constante y = c avec ac + b = 0, "
    "lui ajouter les solutions Ce^(ax) de y′ = ay, puis trouver C avec la condition initiale",
    f"Courbes des solutions x ↦ C{TE(fk, 'x')} de y′ + {-fk}y = 0 pour C = {liste_t(FIG.FAM_Q1)}, en gris, et courbe de f(x) = {fA}{TE(fk, 'x')}, en bleu, "
    f"qui passe par le point (0 ; {fA}) ; toutes se rapprochent de l’axe des abscisses",
    f"Courbes des solutions x ↦ C{TE(a2, 'x')} + {T(c12)} de y′ = {T(a2)}y + {b2} pour C = {liste_t(FIG.FAM_Q2)} : elles se rapprochent toutes de la "
    f"droite horizontale y = {T(c12)}, la solution constante, tracée en vert",
    f"Courbe de g(x) = {T(c12)} − {T(-C13)}{TE(a2, 'x')} : elle passe par l’origine, monte et se rapproche de la droite y = {T(c12)} sans l’atteindre",
    f"Trois étapes pour écrire {e3p}y′ + {e3y}y = {e3s} sous la forme y′ = ay + b : {e3p}y′ = −{e3y}y + {e3s}, puis y′ = −{e3y}/{e3p} y + {e3s}/{e3p}, "
    f"donc a = −{e3y}/{e3p}, b = {e3s}/{e3p} et la solution constante vaut −b/a = {T(c14)}",
    f"Champ de directions de l’équation y′ + {e2y}y = {e2m}x + {e2p} : en chaque point M(x ; y) d’une grille, un petit segment de pente "
    f"{e2m}x + {e2p} − {e2y}y donne la direction de la tangente à la solution qui passe par M",
    f"Tableau des coefficients : u′(x) + {e2y}u(x) a pour coefficient de x {e2y}m et pour constante m + {e2y}p, le second membre {e2m}x + {e2p} a pour "
    f"coefficients {e2m} et {e2p} ; on identifie {e2y}m = {e2m}, donc m = {T(m2)}, et m + {e2y}p = {e2p}, donc p = {T(p2)}",
    f"Courbes des solutions x ↦ C{TE(-e2y, 'x')} + {U(lin_(m2, p2))} pour C = {liste_t(FIG.FAM_EX2)}, en gris : elles se rapprochent toutes de la droite "
    f"y = {U(lin_(m2, p2))}, courbe de la solution particulière u, en vert",
    f"Courbe de f(x) = {T(C23)}{TE(-e2y, 'x')} + {U(lin_(m2, p2))}, qui passe par le point (0 ; {f20})",
    f"Courbe 𝒞 de f et droite D d’équation y = {U(lin_(m2, p2))} : 𝒞 est toujours au-dessus de D, et l’écart vertical {T(C23)}{TE(-e2y, 'x')}, "
    f"marqué en orange pour x = {T(FIG.ECARTS_EX2[0])}, x = {T(Q(FIG.ECARTS_EX2[1]))} et x = {T(FIG.ECARTS_EX2[2])}, diminue vers 0",
    f"Règle graduée de 0 à 70 cm : une truite de {L0} cm à la mise en bassin et, en pointillés, le contour d’une truite de {LM} cm, sa taille maximale, "
    "dessinées à la même échelle",
    f"Barre de {LM} cm partagée en deux : la longueur déjà atteinte L(t) et ce qui reste à grandir, {LM} − L(t) ; la vitesse de croissance vaut "
    f"L′(t) = {T(K3)}({LM} − L(t)) = {T(-K3)}L(t) + {T(K3 * LM)}",
    f"Courbes des solutions t ↦ C{TE(-K3, 't')} + {c32} pour C = {liste_t(FIG.FAM_EX3)}, en gris, droite y = {c32} en vert et courbe de L, en bleu, "
    f"qui part du point (0 ; {L0})",
    f"Courbe de L(t) = {c32} − {-C32}{TE(-K3, 't')} : au point d’abscisse {T3}, L({T3}) ≈ {arr_t(L4, 1)} ; la courbe monte et se rapproche de la droite y = {c32}",
    f"La courbe de L coupe la droite y = {S3} au point d’abscisse t ≈ {arr_t(t3, 2)} ; la truite dépasse {S3} cm pour t > {arr_t(t3, 2)}, partie de l’axe "
    "marquée en vert",
    "Parachutiste en chute, à plat ventre : son poids P, vertical vers le bas, et le frottement de l’air f, vertical vers le haut et plus court, sont "
    "dessinés à partir de son centre de gravité G ; la vitesse v(t) est dirigée vers le bas",
    f"Courbes des solutions t ↦ C{TE(-K4, 't')} + {c41} pour C = {liste_t(FIG.FAM_EX4)}, en gris, droite y = {c41} en vert et courbe de la vitesse v, "
    "en bleu, qui part de l’origine",
    f"Courbe de v(t) = {c41} − {-C41}{TE(-K4, 't')} avec sa tangente à l’origine, la droite y = {G4}t, qui coupe l’asymptote y = {c41} au point "
    f"({c41 / G4} ; {c41})",
    f"La courbe de v coupe la droite y = {S4} au point d’abscisse t ≈ {arr_t(t4, 2)} ; la vitesse dépasse {S4} m/s pour t > {arr_t(t4, 2)}, partie de l’axe "
    "marquée en vert",
    f"Aire sous la courbe de la vitesse v entre t = 0 et t = {T4}, colorée en vert : elle mesure la distance parcourue d({T4}) ≈ {arr_t(D15, 2)} m",
    f"Barre des altitudes, de {T(ALT)} m au sol, à l’échelle : au bout de {T4} s, le parachutiste a parcouru d({T4}) ≈ {arr_t(D15, 2)} m et se trouve à "
    f"{arr_t(alt15, 2)} m ; le zoom montre qu’il est {arr_t(OUV - alt15, 2)} m sous l’altitude limite de {T(OUV)} m",
    "Aperçu : exercices corrigés sur les équations différentielles en Terminale, avec une famille de solutions qui se rapprochent de la solution constante",
]
ok(len(ALTS) == len(figs), "un texte refait par image")
for f_, attendu in zip(figs, ALTS):
    ok(f_["alt"] == attendu, f"texte de l’image {f_['nom']} :\n      écrit   : {f_['alt']}\n      attendu : {attendu}")

# FAQ : chaque exemple relu, avec ses liens (références arrière)
FAQ_T = " ".join(r_ for _, r_ in INFO["faq"])
n_faq = 0
m_ = re.search(r"Par exemple, pour y′ = (\d+)y − (\d+) : 0 = \1c − \2 donne c = (\d+), et les solutions sont les fonctions x ↦ Ce\^\(\1x\) \+ \3, "
               r"où C est un réel\.", FAQ_T)
ok(m_ is not None and int(m_.group(3)) * int(m_.group(1)) == int(m_.group(2)), "FAQ 1 : solution constante")
m_ = re.search(r"la solution de y′ = (\d+)y telle que y\(0\) = (\d+) est x ↦ \2e\^\(\1x\), car Ce\^0 = C, donc C = \2\.", FAQ_T)
ok(m_ is not None, "FAQ 2 : condition initiale")
m_ = re.search(r"Pour y′ = (\d+)y − (\d+)x : u′\(x\) = m et \1u\(x\) − \2x = \(\1m − \2\)x \+ \1p, donc \1m − \2 = 0 et m = \1p, soit m = (\d+) et "
               r"p = (\d+,\d+)\. Les solutions sont alors x ↦ Ce\^\(\1x\) \+ \3x \+ \4\.", FAQ_T)
if m_:
    A_, B_, M_, P_ = int(m_.group(1)), int(m_.group(2)), int(m_.group(3)), R(m_.group(4).replace(",", "."))
    uu = M_ * x + P_
ok(m_ is not None and sp.expand(sp.diff(uu, x) - (A_ * uu - B_ * x)) == 0, "FAQ 3 : solution particulière affine")
m_ = re.search(r"Pour y′ = −(\d+,\d+)y \+ (\d+), elles tendent toutes vers \2/\1 = (\d+,\d+)\.", FAQ_T)
ok(m_ is not None and R(m_.group(2)) / R(m_.group(1).replace(",", ".")) == R(m_.group(3).replace(",", ".")), "FAQ 4 : limite")
ok("Si a < 0, e^(ax) tend vers 0 : toutes les solutions se rapprochent de la solution constante −b/a." in FAQ_T, "FAQ 4 : règle")
m_ = re.search(r"Pour h\(x\) = (\d+)e\^\((\d+)x\) − (\d+) et y′ = \2y \+ (\d+) : h′\(x\) = (\d+)e\^\(\2x\) et \2h\(x\) \+ \4 = \5e\^\(\2x\) − (\d+) \+ \4 = "
               r"\5e\^\(\2x\), donc h est bien solution\.", FAQ_T)
if m_:
    hA, hk, hB, hD, h5, h6 = map(int, m_.groups())
ok(m_ is not None and h5 == hk * hA and h6 == hk * hB and hk * hB == hD, "FAQ 5 : vérification d’une solution")
for deja in ("y' = 3y - 6", "y' = 6y", "5y - 10x", "-0{,}4y + 3", "4\\mathrm{e}^{2x} - 1"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")

# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "terminale" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 8, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["terminale/equations-differentielles"], "chapitre remplacé (redirection de l’ancienne page)")
ok(INFO["titreSeo"].lower().startswith("équations différentielles terminale") and "équations différentielles" in INFO["description"], "mots cherchés en tête")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux] == ["Facile", "Moyen", "Moyen", "Type bac"], "niveaux : Facile, Moyen, Moyen, Type bac")
themes = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
titres_ex = re.findall(r"^## Exercice \d : (.+) \{Lycée\}$", CORPS, re.M)
ok([th.strip() for th in themes] == titres_ex, f"tableau : thèmes ≠ titres des exercices ({themes} / {titres_ex})")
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
ok(pngs == {f_["nom"] for f_ in figs}, f"images en trop ou manquantes : {pngs ^ {f_['nom'] for f_ in figs}}")
for k, txt in EXOS.items():
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == (5 if k == 4 else 4), f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") >= 2, f"Ex{k} « {qq.splitlines()[0]} » : au moins deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|\\neq|<|>|\\approx)[^$]*\$", attention, re.S) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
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
ok("'" not in re.sub(r"y'|u'|v'|f'|h'|g'|L'|V'|\)'", "", json.dumps(INFO, ensure_ascii=False)), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(not re.search(r"\d \d{3}\b", json.dumps(INFO, ensure_ascii=False)), "milliers séparés par une espace insécable")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(b"\r\n" not in octets, f"{fichier.name} : fins de ligne LF")
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
tout_f = formules(CORPS)
ok(len(tout_f) > 300, f"formules lues : {len(tout_f)}")
for f_ in tout_f:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant|iff|sqrt|varnothing|mathbb|mathrm|ln|lim|limits|infty|mapsto|int)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("(") == f_.count(")") and f_.count("{") == f_.count("}"), f"parenthèses ou accolades déséquilibrées : {f_[:50]}")
    ok(not re.search(r"\\mathrm\{e\}\^(?!\{)", f_) and "e^{" not in f_.replace("\\mathrm{e}^{", ""), f"exponentielle mal écrite : {f_[:50]}")
# lien vers le formulaire : le sujet de bac cité en texte existe
ok((FRONT / "contenu" / "bac" / "sujet-bac-maths-corrige" / "formulaire.md").exists(), "sujet de bac cité introuvable")

# calculs propres à cette page : absents des pages liées, du sujet de bac et du chapitre 90 de la plateforme
CHAPITRE = FRONT / "cours" / "format_v1" / "chantier" / "terminale" / "90_equations-differentielles"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"] + ["bac/sujet-bac-maths-corrige"]]
autres += [(f"chapitre 90 : {n_}", (CHAPITRE / n_).read_text(encoding="utf-8")) for n_ in ("exercices.txt", "cours_92.txt", "fiche_38.txt", "quiz/quiz.py")
           if (CHAPITRE / n_).exists()]
ok(len(autres) >= 10, "chapitre 90 de la plateforme introuvable")
for chemin, autre in autres:
    for propre in ("y' + 5y = 0", "3\\mathrm{e}^{-5x}", "-4y + 10", "3y' + 2y = 8", "y' + 2y = 6x + 1", "truite", "parachut", "0{,}25\\,(64",
                   "10 - 0{,}2y", "y' = 3y - 6", "y' = 5y - 10x", "-0{,}4y + 3", "4\\mathrm{e}^{2x} - 1"):
        ok(propre not in autre, f"calcul déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['nombres']} égalités entre nombres, {stats['identites']} identités, {stats['edo']} équations différentielles, "
      f"{stats['solutions']} solutions, {stats['mapsto']} familles x ↦ …, {stats['inconnues'] + stats['affectations']} valeurs de C, c, m, p, a, b, "
      f"{stats['approx']} valeurs approchées, {stats['inegalites']} inégalités, {stats['equivalences']} équivalences ; {fstats['traces']} tracés dont "
      f"{fstats['familles']} solutions grises, {fstats['segments']} segments du champ, {fstats['graduations']} nombres des repères), {len(erreurs)} erreur(s)")
for e_ in erreurs[:60]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
