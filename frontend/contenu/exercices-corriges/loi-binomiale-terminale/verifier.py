# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur la loi binomiale (Terminale) ».

    python -X utf8 contenu/exercices-corriges/loi-binomiale-terminale/verifier.py

1. Chaque relation écrite dans la page (calculs en bloc, formules en ligne) et
   dans les schémas est recalculée avec sympy, en valeurs exactes : chaque
   P(X = k), P(X ⩽ k), P(X ⩾ k), E(X), V(X), σ(X) est remplacé par sa valeur
   tirée de la loi de l'exercice, elle-même refaite à partir des seules données
   de l'énoncé ; les événements de l'exercice 4 (A, W, A ∩ W, P_W(A)…) aussi.
   Une égalité doit être exacte, une comparaison vraie, chaque « ≈ » doit être
   la valeur exacte arrondie, chaque chaîne « ⟺ » doit garder les mêmes
   solutions à chaque maillon.
2. Chaque réponse est recalculée autrement (énumération des chemins de l'arbre,
   sommes de la loi, recherche du seuil par boucle, conditionnelle).
3. Les schémas : données, barres à l'échelle exacte, textes affichés contrôlés
   comme la page, énoncés sans les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026).
"""
import itertools
import json
import math
import re
import sys
import warnings
from fractions import Fraction
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr, rationalize,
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


R = sp.Rational
n = sp.Symbol("n", positive=True)        # nombre d'élèves interrogés (exercice 4, question 4)
X = sp.Symbol("X")                       # X dans l'expression de la note N (exercice 2, question 4)

# ---------------------------------------------------------------- Données des énoncés, et seulement elles
EX1 = (3, R(7, 10))                      # trois lancers francs, réussite 0,7
EX2 = (8, R(1, 4))                       # 8 questions, une bonne réponse sur 4
BAREME = (1, R(1, 2))                    # +1 par bonne réponse, −0,5 par mauvaise
EX3 = (40, R(3, 100))                    # 40 composants, 3 % de défectueux
PA, PA_W, PNA_W = R(25, 100), R(76, 100), R(28, 100)
P_W = PA * PA_W + (1 - PA) * PNA_W       # probabilités totales
EX4 = (15, P_W)
LOIS = {1: EX1, 2: EX2, 3: EX3, 4: EX4}


def loi(nn, pp):
    return [sp.binomial(nn, j) * pp ** j * (1 - pp) ** (nn - j) for j in range(nn + 1)]


def P_(k, op, v):
    nn, pp = LOIS[k]
    L = loi(nn, pp)
    idx = {"=": [v], "\\leqslant": range(0, v + 1), "<": range(0, v),
           "\\geqslant": range(v, nn + 1), ">": range(v + 1, nn + 1)}[op]
    return sum((L[j] for j in idx if 0 <= j <= nn), R(0))


N2 = BAREME[0] * X - BAREME[1] * (EX2[0] - X)                      # la note N en fonction de X
EN2 = sum(N2.subs(X, j) * pj for j, pj in enumerate(loi(*EX2)))    # E(N) sans la linéarité
EV4 = {                                  # R : la graine est de l'année ; G : elle germe
    r"P_{\overline{R}}(\overline{G})": 1 - PNA_W,
    r"P_{\overline{R}}(G)": PNA_W,
    r"P_R(\overline{G})": 1 - PA_W,
    r"P_R(G)": PA_W,
    r"P_G(R)": PA * PA_W / P_W,
    r"P(\overline{R} \cap G)": (1 - PA) * PNA_W,
    r"P(R \cap G)": PA * PA_W,
    r"P(\overline{R})": 1 - PA,
    r"P(R)": PA,
    r"P(G)": P_W,
    r"P(Y = 0)": (1 - P_W) ** n,
    r"P(Y \geqslant 1)": 1 - (1 - P_W) ** n,
}
PX_RE = re.compile(r"P\(X\s*(=|\\leqslant|\\geqslant|<|>)\s*(\d+)\)")
CHEMIN_RE = re.compile(r"P\(((?:S|\\overline\{S\})(?:\\,(?:S|\\overline\{S\}))+)\)")


def chemin(mot, p):
    return sp.prod([p if c == "S" else 1 - p for c in mot.split("\\,")])


def probas(s, k):
    """Remplace chaque probabilité, espérance… de l'exercice k par sa valeur exacte."""
    if k == 0:
        return s
    nn, pp = LOIS[k]
    if k == 1:
        s = CHEMIN_RE.sub(lambda m: f"({chemin(m.group(1), pp)})", s)
    if k == 4:
        for cle in sorted(EV4, key=len, reverse=True):
            s = s.replace(cle, f"({EV4[cle]})")
    s = PX_RE.sub(lambda m: f"({P_(k, m.group(1), int(m.group(2)))})", s)
    s = s.replace("E(X)", f"({nn * pp})").replace("V(X)", f"({nn * pp * (1 - pp)})")
    s = s.replace("\\sigma(X)", f"(sqrt({nn * pp * (1 - pp)}))")
    if k == 2:
        s = s.replace("E(N)", f"({EN2})")
    return s


NOMMES_Q = {(2, 4): {"X": X, "N": N2}}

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


TRANSFO = standard_transformations + (implicit_multiplication_application, rationalize)


def vers_sympy(s, ctx):
    s = re.sub(r"(\d)\\,(\d)", r"\1\2", s).replace("\\ ", " ")
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\,", " ").replace("\\;", " ")
    s = s.replace("\\quad", " ").replace("{}", " ").replace("{,}", ".").replace("\\times", "*").replace("−", "-")
    s = re.sub(r"\\ln ([0-9.]+)", r" log(\1) ", s).replace("\\ln", " log ")
    for nom, nb, fab in (("\\dbinom", 2, lambda a, b: f" binomial({a},{b}) "), ("\\binom", 2, lambda a, b: f" binomial({a},{b}) "),
                         ("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))"),
                         ("\\sqrt", 1, lambda a: f" sqrt({a}) ")):
        s = macro(s, nom, nb, fab) if s is not None else None
    if s is None or any(c in s for c in "\\'_:[];%"):
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+[0-9]*", s))
    locaux = {**ctx, "n": n, "binomial": sp.binomial, "sqrt": sp.sqrt, "log": sp.log}
    if not noms <= set(locaux) or not s.strip():
        return None
    try:
        v = parse_expr(s, local_dict=locaux, transformations=TRANSFO, evaluate=True)
    except Exception:
        return None
    if not isinstance(v, sp.Expr) or v.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
        return None
    return v


def egales(a, b):
    if sp.simplify(a - b) == 0:
        return True
    for p in (1, 3.5, 13.5, 14, 22.25):
        va = complex(a.subs({s: p for s in a.free_symbols}).evalf(30))
        vb = complex(b.subs({s: p for s in b.free_symbols}).evalf(30))
        if abs(va - vb) > 1e-12 * max(1, abs(va)):
            return False
    return True


def compare(a, op, b):
    va, vb = float(sp.N(a, 30)), float(sp.N(b, 30))
    return {"=": abs(va - vb) <= 1e-12 * max(1, abs(va)), "<": va < vb, ">": va > vb,
            "\\leqslant": va <= vb + 1e-12, "\\geqslant": va >= vb - 1e-12, "\\neq": abs(va - vb) > 1e-12}[op]


OPS = r"(=|<|>|\\leqslant|\\geqslant|\\approx|\\neq)"
NOMBRE = r"-?\d+(?:\\,\d{3})*(?:\{,\}\d+(?:\\,\d+)*)?"
PASSER = {"X", "k", "n", "p", "x"}
GRILLE_N = [j / 4 for j in range(1, 161)]
# Affirmations fausses des encadrés « Erreur fréquente » : chacune doit être réellement fausse
FAUSSES = {(3, "P(X \\geqslant 2) = 1 - P(X = 2)")}
LOIS_ECRITES = {1: {(3, R(7, 10))}, 2: {(8, R(1, 4))}, 3: {(40, R(3, 100))}, 4: {(15, P_W), ("n", P_W)}}

nb = {"egalites": 0, "approx": 0, "comparaisons": 0, "maillons": 0, "probas": 0}
vues_fausses = set()


def decimal(txt):
    return R(txt.replace("{,}", ".").replace("\\,", "").replace(" ", ""))


def relations(brut, k, q, ctx, ou):
    """Contrôle une formule écrite (page ou schéma) de l'exercice k, question q."""
    for m in re.finditer(r"\\mathcal\{B\}\((\d+|n)\\,;([0-9{},]+)\)", brut):
        par = (int(m.group(1)) if m.group(1).isdigit() else "n", decimal(m.group(2)))
        ok(par in LOIS_ECRITES.get(k, set()), f"{ou} : loi {m.group(0)} ≠ loi de l’exercice {k}")
    nb["probas"] += len(PX_RE.findall(brut)) + len(CHEMIN_RE.findall(brut)) + (sum(brut.count(c) for c in EV4) if k == 4 else 0)
    if (k, brut) in FAUSSES:
        vues_fausses.add((k, brut))
        prof = [brut[:j].count("(") - brut[:j].count(")") for j in range(len(brut))]
        coupe = next(j for j in range(len(brut)) if brut.startswith(" = ", j) and prof[j] == 0)
        g, d = brut[:coupe], brut[coupe + 3:]
        a, b = vers_sympy(probas(g, k), ctx), vers_sympy(probas(d, k), ctx)
        ok(a is not None and b is not None and not egales(a, b), f"{ou} : l’erreur fréquente « {brut} » est en fait juste")
        return
    s = probas(brut, k)
    if "\\iff" in s:
        maillons = [m_.strip() for m_ in s.split("\\iff")]
        verites = []
        for m_ in maillons:
            parts = re.split(r"(\\leqslant|\\geqslant|<|>)", m_)
            a = vers_sympy(parts[0], ctx) if len(parts) == 3 else None
            b = vers_sympy(parts[2], ctx) if len(parts) == 3 else None
            if a is None or b is None:
                ok(False, f"{ou} : maillon illisible « {m_} »")
                return
            verites.append(tuple(compare(a.subs(n, z), parts[1], b.subs(n, z)) for z in GRILLE_N))
        ok(len(set(verites)) == 1 and len(set(verites[0])) == 2, f"{ou} : chaîne d’équivalences fausse « {brut} »")
        nb["maillons"] += len(maillons) - 1
        return
    # « ≈ » : la valeur exacte arrondie doit donner le nombre écrit
    for m in re.finditer(r"([^=≈<>]+?)\\approx\s*(" + NOMBRE + ")", s):
        gauche = vers_sympy(re.split(r"\\leqslant|\\geqslant", m.group(1))[-1], ctx)
        if gauche is None or gauche.free_symbols:
            continue
        ecrit_ = m.group(2).replace("\\,", "")
        nombre = float(ecrit_.replace("{,}", "."))
        dec = len(ecrit_.split("{,}")[1]) if "{,}" in ecrit_ else 0
        nb["approx"] += 1
        ok(abs(float(sp.N(gauche, 30)) - nombre) <= 0.5 * 10 ** -dec + 1e-12, f"{ou} : arrondi faux « {brut} » ({float(sp.N(gauche))})")
    if not re.search(OPS, s):
        return
    morceaux_ = re.split(OPS, s)
    membres, ops = morceaux_[0::2], morceaux_[1::2]
    vals = [vers_sympy(m_, ctx) for m_ in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if op == "\\approx" or membres[i].strip() in PASSER or membres[i + 1].strip() in PASSER or a is None or b is None:
            continue
        if op == "=":
            nb["egalites"] += 1
            ok(egales(a, b), f"{ou} : égalité fausse « {brut} » ({membres[i]} ≠ {membres[i + 1]})")
        elif not a.free_symbols and not b.free_symbols:
            nb["comparaisons"] += 1
            ok(compare(a, op, b), f"{ou} : comparaison fausse « {brut} »")


def enonces_bloc(b):
    """Un bloc aligné : une ligne qui commence par « & » ou par « ⟺ » continue la précédente."""
    b = re.sub(r"\\(begin|end)\{aligned\}", " ", b)
    stmts = []
    for ligne in b.split("\\\\"):
        lig = " ".join(ligne.split())
        if not lig:
            continue
        if (lig.startswith("&") or lig.startswith("\\iff")) and stmts:
            stmts[-1] += " " + lig
        else:
            stmts.append(lig)
    return [" ".join(s_.replace("&", " ").split()) for s_ in stmts]


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux = [(0, 0, parties[0])]
for i in range(1, len(parties), 2):
    k = int(parties[i])
    qs = re.split(r"^#### Question (\d+) :", parties[i + 1], flags=re.M)
    morceaux.append((k, 0, qs[0]))
    morceaux += [(k, int(qs[j]), qs[j + 1]) for j in range(1, len(qs), 2)]
for k, q, txt in morceaux:
    ctx = NOMMES_Q.get((k, q), {})
    blocs = [s_ for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S) for s_ in enonces_bloc(b)]
    lignes = [" ".join(s_.split()) for s_ in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    for brut in blocs + lignes:
        relations(brut, k, q, ctx, f"Ex{k} Q{q}")
ok(vues_fausses == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_fausses}")
NB_PAGE = dict(nb)
ok(nb["egalites"] >= 113 and nb["approx"] >= 37 and nb["comparaisons"] >= 6 and nb["probas"] >= 90 and nb["maillons"] == 3,
   f"seulement {nb['egalites']} égalités, {nb['approx']} arrondis, {nb['comparaisons']} comparaisons, {nb['probas']} probabilités, "
   f"{nb['maillons']} équivalences lues")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée autrement
# Exercice 1 : les 8 chemins de l'arbre, énumérés
p1 = EX1[1]
chemins = list(itertools.product("SE", repeat=3))
proba_chemin = {c: sp.prod([p1 if x_ == "S" else 1 - p1 for x_ in c]) for c in chemins}
ok(len(chemins) == 2 ** 3 == 8 and sum(proba_chemin.values()) == 1, "Ex1 : 8 chemins, somme 1")
ok(proba_chemin[("S", "S", "E")] == R(147, 1000), "Ex1 Q1 : 0,147")
deux = [c for c in chemins if c.count("S") == 2]
ok(len(deux) == 3 == sp.binomial(3, 2) and sum(proba_chemin[c] for c in deux) == R(441, 1000), "Ex1 Q2 : 3 chemins, 0,441")
loi1 = [sum(proba_chemin[c] for c in chemins if c.count("S") == j) for j in range(4)]
ok(loi1 == loi(*EX1) == [R(27, 1000), R(189, 1000), R(441, 1000), R(343, 1000)], "Ex1 Q3 : loi par l’arbre = formule")
ok(sum(j * loi1[j] for j in range(4)) == R(21, 10) == 3 * p1 and loi1[2] + loi1[3] == R(784, 1000), "Ex1 Q4 : 2,1 et 0,784")
ok(R(7, 10) * R(3, 10) ** 2 == R(63, 1000) and R(27 + 63 + 147 + 343, 1000) == R(58, 100), "Ex1 : erreur fréquente 0,58")
tableau = re.findall(r"^\| \$(\d)\$ \| \$([0-9{},]+)\$ \|$", CORPS, re.M)
ok([(int(a), decimal(b)) for a, b in tableau] == list(enumerate(loi1)), f"Ex1 : tableau de la loi {tableau}")
ecrit("$X$ suit la loi binomiale $\\mathcal{B}(3\\,;0{,}7)$", "Ex1 Q3 : résultat")

# Exercice 2 : p = une bonne réponse sur 4
n2, p2 = EX2
L2 = loi(n2, p2)
ok(p2 == R(1, 4) and sp.binomial(8, 2) == 28 == 8 * 7 / 2, "Ex2 : p et 28")
ok(f"{float(L2[2]):.3f}" == "0.311" and f"{float(L2[0]):.3f}" == "0.100" and f"{float(1 - L2[0]):.3f}" == "0.900", "Ex2 Q2-Q3")
ok(f"{float(sum(L2[:4])):.3f}" == "0.886" and f"{float(sum(L2[4:])):.3f}" == "0.114" and f"{float(sum(L2[5:])):.3f}" == "0.027",
   "Ex2 Q3 : au moins 4 et au moins 5")
ok(f"{float(p2 ** 2 * (1 - p2) ** 6):.3f}" == "0.011", "Ex2 Q2 : erreur fréquente")
ok(sum(j * L2[j] for j in range(9)) == 2 and sum((j - 2) ** 2 * L2[j] for j in range(9)) == R(3, 2), "Ex2 Q4 : E et V par la loi")
ok(EN2 == -1 and sp.expand(N2) == R(3, 2) * X - 4, "Ex2 Q4 : E(N) = −1 et N = 1,5X − 4")
ok(round(1 / float(sum(L2[4:]))) == 9, "Ex2 Q3 : environ une chance sur neuf")
ecrit("$X$ suit la loi binomiale $\\mathcal{B}(8\\,;0{,}25)$.", "Ex2 Q1 : résultat")

# Exercice 3
n3, p3 = EX3
L3 = loi(n3, p3)
cumul3 = [sum(L3[:j + 1]) for j in range(n3 + 1)]
ok([f"{float(v):.3f}" for v in L3[:4]] == ["0.296", "0.366", "0.221", "0.086"], "Ex3 Q1 : P(X = 0…3)")
ok(max(L3) == L3[1], "Ex3 Q3 : la plus grande probabilité est P(X = 1)")
ok([f"{float(v):.3f}" for v in cumul3[1:5]] == ["0.662", "0.882", "0.969", "0.993"], "Ex3 : probabilités cumulées")
seuil3 = next(j for j in range(n3 + 1) if cumul3[j] >= R(95, 100))
ok(seuil3 == 3, f"Ex3 Q3 : seuil {seuil3}")
ok(f"{float(1 - cumul3[1]):.3f}" == "0.338" and f"{float(1 - L3[2]):.3f}" == "0.779", "Ex3 Q2 et son erreur fréquente")
ok(f"{float(p3 * (1 - p3) ** 39):.3f}" == "0.009", "Ex3 Q1 : erreur fréquente")
pp5 = 1 - cumul3[4]
ok(f"{float(pp5):.3f}" == "0.007" and pp5 < R(1, 100) and n3 * p3 == R(6, 5) and 5 > 4 * n3 * p3, "Ex3 Q4 : 0,007, 1,2, plus de 4 fois")
ecrit("Le plus petit entier est $k = 3$", "Ex3 Q3 : résultat")

# Exercice 4
ok(P_W == R(2, 5) and PA * PA_W == R(19, 100) and (1 - PA) * PNA_W == R(21, 100), "Ex4 Q1 : 0,19 + 0,21 = 0,4")
ok(PA * PA_W / P_W == R(475, 1000) and (PA_W + PNA_W) / 2 == R(52, 100), "Ex4 Q2 : 0,475 ; erreur fréquente 0,52")
L4 = loi(*EX4)
ok(f"{float(L4[6]):.3f}" == "0.207" and sp.binomial(15, 6) == 5005 and max(L4) == L4[6], "Ex4 Q3 : P(X = 6), mode")
ok(f"{float(sum(L4[:4])):.3f}" == "0.091" and f"{float(sum(L4[4:])):.3f}" == "0.909" and 15 * P_W == 6, "Ex4 Q3 : 0,909 et E = 6")
seuil4 = next(j for j in range(1, 200) if 1 - (1 - P_W) ** j >= R(999, 1000))
ok(seuil4 == 14 and f"{math.log(0.001) / math.log(0.6):.2f}" == "13.52", f"Ex4 Q4 : seuil {seuil4}")
ok(15 * PA == R(15, 4), "Ex4 Q3 : erreur fréquente 3,75")
ecrit("le plus petit entier cherché est $n = 14$", "Ex4 Q4 : résultat")
ecrit("$X$ suit la loi $\\mathcal{B}(15\\,;0{,}4)$", "Ex4 Q3 : loi")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402


def fr(v):
    v = sp.Rational(v)
    return Fraction(int(v.p), int(v.q))


ok(FIG.EX1 == (3, fr(EX1[1])) and FIG.EX2 == (8, fr(EX2[1])) and FIG.EX2_BAREME == (1, fr(BAREME[1]))
   and FIG.EX3 == (40, fr(EX3[1])) and FIG.EX3_SEUIL == Fraction(95, 100) and FIG.EX3_OBS == 5
   and (FIG.EX4_A, FIG.EX4_WA, FIG.EX4_WNA) == (fr(PA), fr(PA_W), fr(PNA_W)) and FIG.EX4_N == 15
   and FIG.EX4_SEUIL == (Fraction(1, 1000), seuil4) and FIG.P_W == fr(P_W), "figure : données de la page")
for nn, pp in (EX1, EX2, EX3, EX4):
    ok(FIG.loi(nn, fr(pp)) == [fr(v) for v in loi(nn, pp)], f"figure : loi B({nn} ; {pp}) mal calculée")
figs = INFO["figures"]
noms = [f["nom"] for f in figs]
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == noms, "ordre des figures : formulaire.md ≠ figures.py")
CODES = [FIG.FIGURES[nom] for nom in noms]
NB_FIG = {"egalites": 0}
avant = dict(nb)
for i, code in enumerate(CODES[:20]):
    k, q = i // 5 + 1, i % 5
    for contenu in re.findall(r"\\node\[[^\]]*\] at \([^)]*\) \{(.*)\};", code):
        for brut in re.findall(r"\$([^$]+)\$", contenu):
            relations(" ".join(brut.split()), k, q, NOMMES_Q.get((k, q), {}), f"figure {noms[i]}")
ok(nb["egalites"] - avant["egalites"] >= 22 and nb["approx"] - avant["approx"] >= 12,
   f"figures : seulement {nb['egalites'] - avant['egalites']} égalités et {nb['approx'] - avant['approx']} arrondis lus")


def barres(code, y0=0.0):
    hs = []
    for m in re.finditer(r"\\filldraw\[fill=[^\]]*!55[^\]]*\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)", code):
        if abs(float(m.group(2)) - y0) < 1e-9:
            hs.append(float(m.group(4)) - float(m.group(2)))
    return hs


def a_l_echelle(nom, valeurs, k_y, y0=0.0):
    attendu = [float(v) * k_y for v in valeurs if float(v) * k_y > 0.004]
    vu = barres(FIG.FIGURES[nom], y0)
    ok(len(vu) == len(attendu) and all(abs(a - b) < 0.0015 for a, b in zip(vu, attendu)), f"figure {nom} : barres pas à l’échelle")


a_l_echelle(noms[3], loi1, 7.0)
a_l_echelle(noms[4], loi1, 7.0)
for i in (7, 8, 9):
    a_l_echelle(noms[i], L2, 9.0)
a_l_echelle(noms[11], L3[:9], 8.0)
a_l_echelle(noms[12], L3[:9], 8.0)
a_l_echelle(noms[13], cumul3[:7], 3.6)
a_l_echelle(noms[14], L3[:9], 6.0, 3.9)
a_l_echelle(noms[14], L3[4:9], 80.0)
a_l_echelle(noms[18], L4, 12.0)
a_l_echelle(noms[19], [(1 - P_W) ** j for j in range(10, 17)], 500.0)
ok(float(sum(L3[9:])) * 8.0 < 0.004, "figure : au-delà de k = 8, les barres de B(40 ; 0,03) seraient invisibles")
for i, frag, quoi in ((13, "(0.6,3.420) -- (7.6,3.420)", "ligne 0,95"), (19, "(0.6,0.500) -- (7.6,0.500)", "ligne 0,001"),
                      (17, "rectangle (3.420,1.6)", "R ∩ G = 0,19 / 0,4 de la bande"), (15, "rectangle (2.100,2.2)", "graines de l’année = 25 % de la bande")):
    ok(frag in CODES[i], f"figure {noms[i]} : {quoi}")
ok(abs(3.420 - 7.2 * float(PA * PA_W / P_W)) < 1e-9 and abs(2.100 - 8.4 * float(PA)) < 1e-9 and abs(3.420 - 3.6 * 0.95) < 1e-9,
   "figures : proportions des bandes et des lignes")
ok(CODES[0].count("réussi : $0{,}7$") == 3, "figure : trois lancers à 0,7")
ok(CODES[5].count("rounded corners=1.5pt") == 32, "figure : 8 questions × 4 cases")
ok(CODES[6].count("circle (0.3)") == 8, "figure : 8 épreuves")
ok(CODES[10].count("\\filldraw[fill=otNavy!18") == 40, "figure : 40 composants")
for i in (1, 2):
    ok(CODES[i].count("\\overline{S}$}") + CODES[i].count("{$S$}") == 14, f"figure {noms[i]} : 14 nœuds dans l’arbre")
ok(CODES[1].count("otRed, line width=1.6pt") == 3, "figure : le chemin rouge S S S̄ (3 branches)")
ok(CODES[2].count("otRed, line width=1.6pt") == 8, "figure : les trois chemins rouges (8 branches distinctes)")
alts = " ".join(f["alt"] for f in figs)
for nombre in ("0,147", "2³ = 8", "3 × 0,147 = 0,441", "0,027", "0,189", "0,343", "0,784", "E(X) = 2,1", "B(8 ; 0,25)", "28 × 0,25² × 0,75⁶ ≈ 0,311",
               "0,75⁸ ≈ 0,100", "≈ 0,900", "√1,5 ≈ 1,22", "0,296", "0,366", "0,662", "0,338", "0,882", "0,969", "≈ 0,007", "0,19 + 0,21 = 0,4",
               "0,19 / 0,4 = 0,475", "B(15 ; 0,4)", "≈ 0,207", "E(X) = 6", "0,0013", "0,0008", "n = 14", "P(X ⩽ 3)"):
    ok(nombre in alts, f"textes des images : {nombre} absent")
# les schémas des énoncés ne donnent pas les réponses
for i, interdits in ((0, ("0,147", "0,441", "2,1", "B(3", "0,784")), (5, ("0,25", "B(8", "0,311", "0,900")),
                     (10, ("B(40", "0,296", "0,366", "1,2", "0,007")), (15, ("0,4", "0,19", "0,475", "B(15"))):
    ok(not any(z in figs[i]["alt"] for z in interdits), f"énoncé : l’image {noms[i]} donne une réponse")
    for z in interdits:
        z_tex = z.replace(",", "{,}")
        ok(z_tex not in CODES[i], f"énoncé : le schéma {noms[i]} affiche {z}")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "terminale" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 6, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["terminale/schema-de-bernoulli-et-loi-binomiale"], "chapitre remplacé (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN,
   f"le dernier exercice, et lui seul, est « {EXAMEN} »")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == set(noms), f"images en trop : {pngs - set(noms)}")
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
for chemin_ in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin_ / "formulaire.md").exists(), f"page liée introuvable : {chemin_}")
for chemin_ in ("formulaires/lois-de-probabilite", "formulaires/probabilites", "formulaires/combinatoire",
                "exercices-corriges/probabilites-conditionnelles-premiere"):
    retour = json.loads((FRONT / "contenu" / chemin_ / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/loi-binomiale-terminale" in retour.get("liees", []), f"lien retour absent : {chemin_}")
ok("/ressources-gratuites/exercices-corriges/loi-binomiale-terminale/" in
   (FRONT / "contenu" / "exercices-corriges" / "probabilites-conditionnelles-premiere" / "formulaire.md").read_text(encoding="utf-8"),
   "lien dans le texte de la page probabilites-conditionnelles-premiere")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", CORPS, flags=re.S))
sans_code = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", sans_code, flags=re.S))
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
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|dbinom|binom|times|sqrt|leqslant|geqslant|mathcal|overline|sigma|ln|iff|cap)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
# exemples de la FAQ : justes, et différents de ceux des exercices et des pages liées
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(sp.binomial(6, 2) * R(1, 2) ** 6 == R(15, 64) and f"{15 / 64:.3f}" == "0.234", "FAQ : 15/64 ≈ 0,234")
ok(50 * R(2, 10) == 10 and 10 * R(8, 10) == 8 and f"{math.sqrt(8):.2f}" == "2.83", "FAQ : B(50 ; 0,2)")
ok(f"{1 - (5 / 6) ** 4:.3f}" == "0.518", "FAQ : 1 − (5/6)⁴")
ok(f"{math.log(0.1) / math.log(5 / 6):.1f}" == "12.6" and next(j for j in range(1, 99) if 1 - R(5, 6) ** j >= R(9, 10)) == 13, "FAQ : 13 lancers")
ok(sum(sp.binomial(6, j) for j in (0, 1)) * R(1, 2) ** 6 == R(7, 64) and f"{7 / 64:.3f}" == "0.109", "FAQ : 7/64 ≈ 0,109")
for ex_faq in ("on lance 6 fois une pièce équilibrée", "P(X = 2) = 15 × 0,5² × 0,5⁴ = 15/64 ≈ 0,234", "E(X) = 50 × 0,2 = 10",
               "V(X) = 10 × 0,8 = 8", "σ(X) = √8 ≈ 2,83", "1 − (5/6)⁴ ≈ 0,518", "n ⩾ ln 0,1 / ln(5/6) ≈ 12,6", "au moins 13 fois",
               "binomFdp(n, p, k)", "binomFRép(n, p, k)", "BinomialPD et BinomialCD", "P(X ⩽ 1) = 7/64 ≈ 0,109"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("\\mathcal{B}(6", "\\mathcal{B}(50", "5/6", "{5}{6}", "pièce", "dé ", "\\mathcal{B}(10", "\\mathcal{B}(20", "0{,}84",
             "0{,}16", "\\dbinom{8}{3}", "(a + b)^4", "n = 10"):
    ok(deja not in CORPS, f"exemple de la FAQ ou d’une page liée repris dans les exercices : {deja}")
for page in INFO["liees"]:
    autre = (FRONT / "contenu" / page / "formulaire.md").read_text(encoding="utf-8")
    for x_ in ("B(6 ; 0,5)", "B(50 ; 0,2)", "\\mathcal{B}(6", "\\mathcal{B}(50", "(5/6)", "15/64", "7/64", "lancers francs", "QCM",
               "composants", "graines de tomates", "germe", "0{,}147", "0{,}441", "0{,}311", "0{,}475"):
        ok(x_ not in autre, f"exemple de cette page déjà présent dans {page} : {x_}")

print(f"{controles} contrôles ({NB_PAGE['probas']} probabilités remplacées par leur valeur, {NB_PAGE['egalites']} égalités, "
      f"{NB_PAGE['comparaisons']} comparaisons, {NB_PAGE['approx']} arrondis, {NB_PAGE['maillons']} équivalences dans la page ; "
      f"{nb['egalites'] - NB_PAGE['egalites']} égalités et {nb['approx'] - NB_PAGE['approx']} arrondis dans les schémas), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
