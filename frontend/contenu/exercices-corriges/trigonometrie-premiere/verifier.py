# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de trigonométrie : Première ».

    python -X utf8 -B contenu/exercices-corriges/trigonometrie-premiere/verifier.py

0. Les données sont relues dans les énoncés de la page, et seulement là ; chaque réponse est
   recalculée avec sympy (conversions, arcs, réels de ]−π ; π], valeurs exactes, angles associés,
   équations résolues sur leur intervalle, horloge).
1. Chaque relation écrite dans la page est recalculée en valeurs exactes : égalité exacte (ou à 40
   chiffres pour les cosinus et sinus), identité (testée en de nombreux points), comparaison vraie,
   « ≈ » égal à la valeur exacte arrondie, équation ou inéquation avec exactement l'ensemble de
   solutions attendu sur son intervalle, valeur donnée à x, θ, m ou α prévue.
2. Les phrases (énoncés, méthodes, étapes, résultats, erreurs fréquentes, tableau des valeurs
   remarquables, FAQ) sont réécrites à partir des données et doivent figurer telles quelles, une
   seule fois (tests de mutation).
3. Les schémas : données, points du cercle à leur angle exact, arcs, droites, textes refaits,
   énoncés sans les réponses, textes des images ; 3 bis : le dessin relu dans le code TikZ.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026), liens retour, exemples
   non repris des pages liées ni du chapitre de la plateforme.

Variables d'environnement (tests de mutation) : TP_TEXTE (autre texte), TP_FIGURES (autre dossier
de figures), TP_ARRET=1 (s'arrêter à la première faute).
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
mpmath.mp.dps = 50
ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = Path(os.environ.get("TP_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].lstrip("-\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)
        if os.environ.get("TP_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


def fin_si_erreur():
    if erreurs:
        print("\n".join(erreurs[:40]))
        sys.exit(1)


def epingle(fragment, quoi, ou=None):
    ou = CORPS if ou is None else ou
    ok(ou.count(fragment) == 1, f"phrase absente ou en double : {quoi} ({fragment[:90]})")


def sub(modele, **valeurs):
    """Texte de la page avec des trous @NOM@ remplis par les valeurs calculées."""
    for nom, v in valeurs.items():
        modele = modele.replace(f"@{nom}@", str(v))
    ok("@" not in modele, f"trou non rempli : {modele[:60]}")
    return modele


x, th, m_, al = sp.symbols("x theta m alpha", real=True)
PI = sp.pi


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
CTX = {}          # (k, q) → noms définis : fonctions (expression, variable) et constantes
FONCS = {"cos": sp.cos, "sin": sp.sin, "sqrt": sp.sqrt, "cossq": lambda z: sp.cos(z) ** 2, "sinsq": lambda z: sp.sin(z) ** 2}


def vers_sympy(s, k, q):
    """Un membre écrit en LaTeX → expression sympy ; None si illisible."""
    s = " ".join(s.split())
    for z in ("\\left", "\\right", "\\big"):
        s = s.replace(z, "")
    s = re.sub(r"(\d)\\,(\d{3})(?!\d)", r"\1\2", s)
    for z in ("\\,", "\\;", "\\!", "\\ "):
        s = s.replace(z, " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\cdot", "*").replace("−", "-")
    s = s.replace("^\\circ", " * DEG ")
    s = re.sub(r"\\(cos|sin)\^2", r" \1sq ", s)
    for a_, b_ in (("\\cos", " cos "), ("\\sin", " sin "), ("\\pi", " pi "), ("\\theta", " theta "), ("\\alpha", " alpha ")):
        s = s.replace(a_, b_)
    s = macro(s, "\\sqrt", 1, lambda a_: f" sqrt({a_}) ")
    for nom in ("\\dfrac", "\\frac"):
        s = macro(s, nom, 2, lambda p_, q_: f"(({p_})/({q_}))")
    if s is None or not s.strip() or "\\" in s or re.search(r"[:;_\[\]%']", s):
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s)
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    ctx = CTX.get((k, q), {})
    fonctions = {}
    for nom, val in ctx.items():
        if isinstance(val, tuple):
            e, v = val
            fonctions[f"FUN{nom}"] = (lambda z, e=e, v=v: e.subs(v, z))
            s = re.sub(rf"(?<![A-Za-z]){nom}\(", f"FUN{nom}(", s)
    s = re.sub(r"(?<![\w.])(\d+\.\d+)", lambda m__: f" Rational('{m__.group(1)}') ", s)
    s = re.sub(r"\)\s*\(", ")*(", s)
    constantes = {nom: sp.sympify(val) for nom, val in ctx.items() if not isinstance(val, tuple) and not nom.startswith("_")}
    lettres = set(re.findall(r"[A-Za-z]+", s)) - set(fonctions) - set(FONCS) - {"pi", "DEG", "Rational"}
    if not lettres <= {"x", "theta", "m", "alpha"} | set(constantes):
        return None
    loc = {"x": x, "theta": th, "m": m_, "alpha": al, "pi": PI, "DEG": PI / 180, "Rational": sp.Rational, **FONCS, **fonctions, **constantes}
    try:
        e = parse_expr(s, local_dict=loc, transformations=TRANSFO)
    except Exception:
        return None
    if not isinstance(e, sp.Expr) or e.has(sp.nan):
        return None
    return e


def lu(motif, quoi):
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée introuvable dans l’énoncé : {quoi}")
    fin_si_erreur()
    return m.groups()


def dec_lu(s):
    return Fr(s.replace("{,}", "."))


def dec(v):
    """Fraction décimale en LaTeX : 3{,}5 ; -0{,}4 ; 20."""
    v = Fr(v)
    k = 0
    while (v * 10 ** k).denominator != 1:
        k += 1
    return f"{float(v):.{k}f}".replace(".", "{,}")


def dv(v, d):
    """Valeur approchée à d décimales, en LaTeX (milliers séparés par \\,)."""
    s = f"{float(v):.{d}f}"
    ent, _, frac = s.partition(".")
    neg = ent.startswith("-")
    ent = ent.lstrip("-")
    if len(ent) > 3:
        ent = ent[:-3] + "\\," + ent[-3:]
    return ("-" if neg else "") + ent + ("{,}" + frac if frac else "")


def frq(v):
    """Fraction en LaTeX : 3 ; -\\dfrac{15}{17}."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def tpi(k):
    """k × π en LaTeX : 0, \\pi, 6\\pi, -\\dfrac{3\\pi}{4}…"""
    k = Fr(k)
    if k == 0:
        return "0"
    a_, b_ = abs(k).numerator, abs(k).denominator
    num = r"\pi" if a_ == 1 else rf"{a_}\pi"
    return ("-" if k < 0 else "") + (num if b_ == 1 else rf"\dfrac{{{num}}}{{{b_}}}")


def tpd(n_, d_):
    """\\dfrac{n\\pi}{d} sans simplifier (n > 0)."""
    return rf"\dfrac{{{'' if n_ == 1 else n_}\pi}}{{{d_}}}"


def tex(v):
    """Valeur exacte (rationnel ou a√b/c) en LaTeX : -\\dfrac{\\sqrt{3}}{2}."""
    v = sp.nsimplify(v)
    if v.is_Rational:
        return frq(Fr(int(v.p), int(v.q)))
    signe = "-" if v < 0 else ""
    num, den = sp.fraction(sp.together(abs(v)))
    c_, r_ = num.as_coeff_Mul()
    rac = rf"\sqrt{{{r_ ** 2}}}" if c_ == 1 else rf"{c_}\sqrt{{{r_ ** 2}}}"
    return signe + (rac if den == 1 else rf"\dfrac{{{rac}}}{{{den}}}")


def egal(a, b):
    """Égalité exacte, ou à 40 chiffres pour les expressions trigonométriques."""
    d = sp.simplify(a - b)
    if d == 0:
        return True
    return abs(sp.N(a - b, 60)) < sp.Float(10) ** -40


def memes_ensembles(s1, s2):
    """Deux ensembles finis de réels égaux (valeurs comparées à 40 chiffres)."""
    if not (isinstance(s1, sp.FiniteSet) or s1 == sp.S.EmptySet) or not (isinstance(s2, sp.FiniteSet) or s2 == sp.S.EmptySet):
        return s1 == s2
    v1 = sorted(sp.N(z, 50) for z in s1)
    v2 = sorted(sp.N(z, 50) for z in s2)
    return len(v1) == len(v2) and all(abs(a - b) < sp.Float(10) ** -40 for a, b in zip(v1, v2))


# ---------------------------------------------------------------- 0. Données des énoncés, réponses recalculées
I_ = sp.Interval


def reduit(k):
    """Multiple de π ramené dans ]−1 ; 1] : réel de ]−π ; π] de même point image."""
    k = Fr(k)
    while k > 1:
        k -= 2
    while k <= -1:
        k += 2
    return k


DEG1, N2, D2 = map(int, lu(r"1\. Convertir \$(\d+)\^\\circ\$ en radians, puis \$\\dfrac\{(\d+)\\pi\}\{(\d+)\}\$ radian en degrés\.", "Ex1 Q1"))
RAYON, ARC = map(int, lu(r"2\. Sur un cercle de rayon \$(\d+)\$ cm, un arc mesure \$(\d+)\$ cm\.", "Ex1 Q2"))
m1 = lu(r"3\. Trouver le réel de l’intervalle \$\\left\]-\\pi\\,;\\pi\\right\]\$ qui a le même point image que \$\\dfrac\{(\d+)\\pi\}\{(\d+)\}\$, puis celui qui a le "
        r"même point image que \$-\\dfrac\{(\d+)\\pi\}\{(\d+)\}\$\.", "Ex1 Q3")
REEL_M, REEL_N = Fr(int(m1[0]), int(m1[1])), -Fr(int(m1[2]), int(m1[3]))
ok(REEL_M.denominator == int(m1[1]) and REEL_N.denominator == int(m1[3]), "Ex1 Q3 : fractions irréductibles")
RAD1 = Fr(DEG1, 180)
DEG2 = Fr(N2, D2) * 180
G1 = math.gcd(DEG1, 180)
ALPHA = Fr(ARC, RAYON)
KM, KN = reduit(REEL_M), reduit(REEL_N)
TM, TN = REEL_M - KM, REEL_N - KN
ok(TM.denominator == 1 and TN.denominator == 1 and TM % 2 == 0 and TN % 2 == 0, "Ex1 Q3 : nombres entiers de tours")
ok(KM == Fr(-1, 4) and KN == Fr(5, 6), "Ex1 Q3 : les phrases supposent −π/4 (symétrique de π/4) et 5π/6 = π − π/6")
COS_M, SIN_M = sp.cos(KM * PI), sp.sin(KM * PI)
COS_N, SIN_N = sp.cos(KN * PI), sp.sin(KN * PI)

S_K, S_N, S_D, C_N, C_D = lu(r"1\. Calculer les valeurs exactes de \$\\sin\\left\((-?)\\dfrac\{(\d+)\\pi\}\{(\d+)\}\\right\)\$ et de \$\\cos\\dfrac\{(\d+)\\pi\}\{(\d+)\}\$\.",
                             "Ex2 Q1")
K_SIN = (-1 if S_K else 1) * Fr(int(S_N), int(S_D))
K_COS = Fr(int(C_N), int(C_D))
ok(K_SIN == Fr(-3, 4) and reduit(K_COS) == Fr(-2, 3), "Ex2 Q1 : les phrases supposent −3π/4 et un réel associé à −2π/3")
V_SIN, V_COS = sp.sin(K_SIN * PI), sp.cos(K_COS * PI)
T_COS = K_COS - reduit(K_COS)
D_A, D_B, D_C = map(int, lu(r"2\. Calculer \$D = \\sin\^2\\dfrac\{\\pi\}\{(\d+)\} \+ \\sin\^2\\dfrac\{(\d+)\\pi\}\{(\d+)\}\$\.", "Ex2 Q2"))
DA, DB = Fr(1, D_A), Fr(D_B, D_C)
ok(DA + DB == Fr(1, 2), "Ex2 Q2 : les deux réels ont pour somme π/2")
VAL_D = sp.sin(DA * PI) ** 2 + sp.sin(DB * PI) ** 2
ok(egal(VAL_D, 1), "Ex2 Q2 : D = 1")
SX_N, SX_D = map(int, lu(r"4\. Soit \$x\$ un réel de \$\\left\[\\dfrac\{\\pi\}\{2\}\\,;\\pi\\right\]\$ tel que \$\\sin x = \\dfrac\{(\d+)\}\{(\d+)\}\$\.", "Ex2 Q4"))
SX = Fr(SX_N, SX_D)
C2 = 1 - SX ** 2
CX = -sp.sqrt(sp.Rational(C2.numerator, C2.denominator))
ok(CX.is_Rational, "Ex2 Q4 : cosinus rationnel (triplet pythagoricien)")
CX = Fr(int(sp.numer(CX)), int(sp.denom(CX)))
X24 = PI - sp.asin(sp.Rational(SX.numerator, SX.denominator))
ok(egal(sp.cos(X24), sp.Rational(CX.numerator, CX.denominator)), "Ex2 Q4 : cos x")
B_EXPR = sp.cos(-x) + sp.sin(PI + x) + sp.cos(PI - x) + sp.sin(PI / 2 - x)
epingle("$$\n\\begin{aligned}\nB(x) = {}&\\cos(-x) + \\sin(\\pi + x) \\\\\n&+ \\cos(\\pi - x) + \\sin\\left(\\dfrac{\\pi}{2} - x\\right)\n\\end{aligned}\n$$", "Ex2 : B(x)")
ok(sp.simplify(B_EXPR - (sp.cos(x) - sp.sin(x))) == 0, "Ex2 Q3 : B(x) = cos x − sin x")

E3_LIGNES = re.findall(r"^(\d)\. Résoudre dans \$(\\left[\]\[][^$]*\\right[\]\[])\$ l’équation \$([^$]+) = 0\$\.$|^(\d)\. Résoudre dans \$(\\left[\]\[][^$]*\\right[\]\[])\$ l’équation \$([^$]+) = ([^$]+)\$\.$",
                       CORPS.split("## Exercice 3")[1].split("[CORRECTION]")[0], re.M)
ok(len(E3_LIGNES) == 4, f"Ex3 : {len(E3_LIGNES)} équations lues")
DOM3 = {"\\left]-\\pi\\,;\\pi\\right]": I_.Lopen(-PI, PI), "\\left[0\\,;2\\pi\\right[": I_.Ropen(0, 2 * PI), "\\left[0\\,;4\\pi\\right[": I_.Ropen(0, 4 * PI)}
EQ3, SOL3, DOMS3 = {}, {}, {}
for ligne in E3_LIGNES:
    q_ = int(ligne[0] or ligne[3])
    dom_t = ligne[1] or ligne[4]
    g_, d_ = (ligne[2], "0") if ligne[0] else (ligne[5], ligne[6])
    ok(dom_t in DOM3, f"Ex3 Q{q_} : intervalle {dom_t}")
    g, d = vers_sympy(g_, 3, 0), vers_sympy(d_, 3, 0)
    ok(isinstance(g, sp.Expr) and isinstance(d, sp.Expr), f"Ex3 Q{q_} : équation illisible")
    fin_si_erreur()
    EQ3[q_], DOMS3[q_] = (g_, d_), DOM3[dom_t]
    SOL3[q_] = sp.solveset(sp.Eq(g, d), x, DOM3[dom_t])
    ok(isinstance(SOL3[q_], sp.FiniteSet), f"Ex3 Q{q_} : ensemble de solutions")
fin_si_erreur()
SOL3K = {q_: sorted(Fr(str(sp.nsimplify(z / PI))) for z in s_) for q_, s_ in SOL3.items()}
ok(SOL3K == {1: [Fr(1, 3), Fr(2, 3)], 2: [Fr(3, 4), Fr(5, 4)], 3: [Fr(-2, 3), Fr(1, 2), Fr(2, 3)], 4: [Fr(1, 3), Fr(5, 3), Fr(7, 3), Fr(11, 3)]},
   f"Ex3 : les phrases supposent ces solutions {SOL3K}")

H0, RA = map(dec_lu, lu(r"L’horloge d’une gare a un cadran circulaire dont le centre \$O\$ est à \$(\d+\{,\}\d+)\$ m du sol\. Sa grande aiguille, celle des "
                        r"minutes, mesure \$(\d+\{,\}\d+)\$ m : elle fait un tour complet en \$60\$ minutes, dans le sens des aiguilles d’une montre\.", "Ex4"))
M1, = map(int, lu(r"De quel angle tourne-t-elle en \$(\d+)\$ minutes \?", "Ex4 Q1"))
ok(re.search(rf"parcouru par le point \$A\$ pendant ces \${M1}\$ minutes, au centimètre près\.", CORPS) is not None, "Ex4 Q1 : même durée")
M2, = map(int, lu(r"2\. Calculer \$\\theta\$ pour \$m = (\d+)\$, puis les coordonnées exactes du point \$A\$ à cet instant\.", "Ex4 Q2"))
HH, MA, HH2, MB = map(int, lu(r"Calculer cette hauteur à \$(\d+)\$ h \$(\d+)\$, puis à \$(\d+)\$ h \$(\d+)\$\.", "Ex4 Q3"))
ok(HH == HH2 and MA == M2, "Ex4 Q3 : même heure, et 10 h 20 correspond à la question 2")
SEUIL, = map(dec_lu, lu(r"pour lesquelles le point \$A\$ est à \$(\d+\{,\}\d+)\$ m du sol\.", "Ex4 Q4"))
ok(f"pendant combien de minutes le point $A$ est-il à plus de ${dec(SEUIL)}$ m du sol ?" in CORPS, "Ex4 Q5 : même seuil")
THETA = lambda mm: PI / 2 - PI * mm / 30
H_ = lambda mm: sp.Rational(str(H0)) + sp.Rational(str(RA)) * sp.sin(THETA(mm))
ANG1 = Fr(M1, 30)
ARC1 = sp.Rational(str(RA)) * ANG1 * PI
SIN4 = (SEUIL - H0) / RA
ok(SIN4 == Fr(1, 2), "Ex4 Q4 : sin θ = 1/2")
SOL4 = sp.solveset(sp.Eq(H_(m_), sp.Rational(str(SEUIL))), m_, I_.Ropen(0, 60))
ok(SOL4 == sp.FiniteSet(10, 50), f"Ex4 Q4 : solutions {SOL4}")
DUREE = sp.solveset(H_(m_) > sp.Rational(str(SEUIL)), m_, I_.Ropen(0, 60))
ok(DUREE == sp.Union(I_.Ropen(0, 10), I_.open(50, 60)), f"Ex4 Q5 : ensemble {DUREE}")
DUREE_MIN = int(DUREE.measure)
ok(DUREE_MIN == 20, "Ex4 Q5 : 20 minutes")
ok(egal(H_(M2), sp.Rational(31, 10)) and egal(H_(MB), sp.Rational(7, 2)), "Ex4 Q3 : hauteurs")


# ---------------------------------------------------------------- 1. Chaque relation de la page
for q in range(6):
    for k in range(5):
        CTX[(k, q)] = {}
for q in range(6):
    CTX[(2, q)]["B"] = (B_EXPR, x)
CTX[(2, 2)]["D"] = VAL_D
DOMX = I_(-10, 10)
DOMAINES = {(2, 4): I_(PI / 2, PI), (3, 1): DOMS3[1], (3, 2): DOMS3[2], (3, 3): DOMS3[3], (3, 4): DOMS3[4]}
DOM_TH = I_.Lopen(-3 * PI / 2, PI / 2)      # θ quand m parcourt [0 ; 60[
DOM_M = I_.Ropen(0, 60)
FS = sp.FiniteSet
ENS = {   # ensembles de solutions permis (en plus du domaine entier) : c = correction, a = erreur fréquente, e = énoncé
    (2, 4, "c"): [FS(X24), sp.S.EmptySet],
    (2, 4, "a"): [FS(X24)], (2, 4, "e"): [FS(X24)],
    (3, 1, "c"): [SOL3[1]], (3, 1, "e"): [SOL3[1]],
    (3, 2, "c"): [SOL3[2]], (3, 2, "e"): [SOL3[2]],
    (3, 3, "c"): [SOL3[3], FS(-2 * PI / 3, 2 * PI / 3), FS(PI / 2)], (3, 3, "e"): [SOL3[3]],
    (3, 4, "c"): [SOL3[4]], (3, 4, "e"): [SOL3[4]],
    (4, 4, "c"): [FS(PI / 6, -7 * PI / 6)],
    (4, 5, "c"): [sp.Union(I_.open(-3 * PI / 2, -7 * PI / 6), I_.Lopen(PI / 6, PI / 2))],
}
VALEURS = {   # valeurs données à une lettre (« pour x = π/2 », « θ = −π/6 », « m = 50 »)
    (1, 2, "c"): {"alpha": {sp.Rational(3, 2)}},
    (2, 3, "a"): {"x": {PI / 2}}, (3, 3, "a"): {"x": {PI / 2}},
    (4, 2, "e"): {"m": {M2}}, (4, 2, "c"): {"theta": {THETA(M2)}, "m": {M2}},
    (4, 3, "c"): {"m": {M2}, "theta": {THETA(M2), THETA(MB)}},
    (4, 4, "c"): {"theta": {PI / 6, 5 * PI / 6, -7 * PI / 6}, "m": {10, 50}},
    (4, 4, "a"): {"m": {50}, "theta": {-7 * PI / 6}},
    (4, 5, "c"): {"m": {0, 10, 50, 60}}, (4, 5, "a"): {"m": {50, 60}},
}
GEN_OK = {"\\ell = R\\alpha", "\\alpha = \\dfrac{\\ell}{R}", "\\cos x = a", "\\sin x = a", "h = 3{,}5 + 0{,}8\\sin\\theta",
          "\\theta = \\dfrac{\\pi}{2} - \\dfrac{\\pi m}{30}", "m = 15 - \\dfrac{30\\theta}{\\pi}"}
OPS = r"(\\neq|\\leqslant|\\geqslant|\\approx|=|<|>)"
stats = {"nombres": 0, "identites": 0, "equations": 0, "inequations": 0, "approx": 0, "comparaisons": 0, "valeurs": 0, "generales": 0, "centrees": 0}
ILLISIBLES, GENERALES = [], set()


def decimales(brut):
    m__ = re.search(r"(\d+)(?:\{,\}(\d+))?\s*(\^\\circ)?\s*$", brut.strip())
    return len(m__.group(2)) if m__ and m__.group(2) else 0


def numerique(e):
    return mpmath.mpf(str(sp.N(e, 60)))


def identite(d):
    symb = sorted(d.free_symbols, key=str)
    f_ = sp.lambdify(symb, d, "mpmath")
    rnd = random.Random(7)
    for _ in range(12):
        if abs(f_(*[mpmath.mpf(rnd.randint(-30, 30)) / 8 + mpmath.mpf(1) / 7 for _ in symb])) > mpmath.mpf(10) ** -30:
            return False
    return True


def vrai(diff, op):
    return {"<": diff < 0, ">": diff > 0, "\\leqslant": diff <= 0, "\\geqslant": diff >= 0}[op]


def ensemble_ineq(g, op, d, var, dom, attendu):
    """L'inéquation g op d (en var) est vraie exactement sur attendu : points de contrôle, bords et voisins des bords."""
    a0, b0 = float(dom.inf), float(dom.sup)
    pts = [mpmath.mpf(a0) + (mpmath.mpf(b0) - a0) * i / 400 for i in range(401)]
    bords = []
    for s_ in (attendu.args if isinstance(attendu, sp.Union) else [attendu]):
        if isinstance(s_, sp.Interval):
            bords += [s_.inf, s_.sup]
    for z in bords:
        pts += [numerique(z) + mpmath.mpf(10) ** -12, numerique(z) - mpmath.mpf(10) ** -12]
    gl = sp.lambdify(var, g - d, "mpmath")
    for z in pts:
        zs = sp.Float(str(z), 50)
        if not dom.contains(zs):
            continue
        if bool(vrai(gl(z), op)) != bool(attendu.contains(zs) == sp.true):
            return False
    for z in bords:                       # aux bords, en valeur exacte
        if dom.contains(z) == sp.true:
            ecart = sp.simplify((g - d).subs(var, z))
            if bool(vrai(ecart, op)) != bool(attendu.contains(z) == sp.true):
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
    if any(not m__.strip() for m__ in membres):
        ok(False, f"{ou} : membre vide « {brut} »")
        return
    tete = membres[0].strip().replace("\\theta", "theta").replace("\\alpha", "alpha")
    if all(o_ == "=" for o_ in ops) and tete in ("x", "theta", "m", "alpha"):
        vals = [vers_sympy(m__, k, q) for m__ in membres[1:]]
        stats["valeurs"] += 1
        permis = VALEURS.get((k, q, zone), {}).get(tete, set())
        ok(all(isinstance(v, sp.Expr) and not v.free_symbols for v in vals) and all(egal(v, vals[-1]) for v in vals)
           and any(egal(vals[-1], p_) for p_ in permis), f"{ou} : valeur non prévue « {brut} » (prévues : {permis})")
        return
    vals = [vers_sympy(m__, k, q) for m__ in membres]
    if any(v is None for v in vals):
        ILLISIBLES.append(f"{ou} : {brut}")
        return
    ref = None
    for i, op in enumerate(ops):
        g, d = vals[i], vals[i + 1]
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
                ok(egal(g, d), f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} ≠ {membres[i + 1].strip()})")
            else:
                stats["comparaisons"] += 1
                ok(vrai(numerique(g) - numerique(d), op) if op != "\\neq" else not egal(g, d), f"{ou} : comparaison fausse « {brut} »")
            continue
        if op == "=" and identite(g - d):
            stats["identites"] += 1
            continue
        if len(libres) != 1:
            ok(False, f"{ou} : relation fausse ou non prévue « {brut} » ({membres[i].strip()} {op} {membres[i + 1].strip()})")
            continue
        var = next(iter(libres))
        dom = DOM_TH if var == th else DOM_M if var == m_ else DOMAINES.get((k, q), DOMX)
        attendus = ENS.get((k, q, zone), []) + [dom]
        if op == "=":
            stats["equations"] += 1
            sol = sp.solveset(sp.Eq(g, d), var, dom)
            ok(any(memes_ensembles(sol, s_) for s_ in attendus),
               f"{ou} : « {membres[i].strip()} = {membres[i + 1].strip()} » a pour solutions {sol}, attendu {ENS.get((k, q, zone))}")
        else:
            stats["inequations"] += 1
            ok(any(ensemble_ineq(g, op, d, var, dom, s_) for s_ in attendus),
               f"{ou} : « {membres[i].strip()} {op} {membres[i + 1].strip()} » n’a pas l’ensemble de solutions attendu {ENS.get((k, q, zone))}")


def sans_guillemets(txt):
    return re.sub(r"«[^»]*»", " ", txt)


def chaines(centree):
    c = centree.strip()
    ok(c.startswith("\\begin{aligned}") and c.endswith("\\end{aligned}"), f"formule centrée sans aligned : « {c[:60]} »")
    c = c.removeprefix("\\begin{aligned}").removesuffix("\\end{aligned}")
    res = []
    for ligne in c.split("\\\\"):
        l_ = " ".join(ligne.replace("&", " ").replace("{}", "").split())
        if res and (re.match(r"(=|\\neq|\\leqslant|\\geqslant|<|>|\\approx)", l_) or l_.startswith("+ ")):
            res[-1] += " " + l_
        else:
            res.append(l_)
    return res


def parcourir(txt, k, q, zone, ou):
    for m__ in re.finditer(r"\$\$(.+?)\$\$|\$([^$]+)\$", sans_guillemets(txt), re.S):
        if m__.group(1) is not None:
            stats["centrees"] += 1
            for ch in chaines(m__.group(1)):
                relation(ch, k, q, zone, ou)
        else:
            ok("\n\n" not in m__.group(2), f"{ou} : formule ouverte et jamais fermée")
            relation(" ".join(m__.group(2).split()), k, q, zone, ou)


tete_page, *reste_page = re.split(r"^## Exercice ", CORPS, flags=re.M)
parcourir(tete_page, 0, 0, "c", "introduction")
EXOS = {}
for bloc_ex in reste_page:
    k = int(bloc_ex.split(" ", 1)[0])
    EXOS[k] = bloc_ex
    enonce, corrige = bloc_ex.split("[CORRECTION]", 1)
    avant, *items = re.split(r"^(?=\d\. )", enonce, flags=re.M)
    parcourir(avant, k, 0, "e", f"Ex{k} énoncé")
    for it in items:
        parcourir(it, k, int(it[0]), "e", f"Ex{k} énoncé Q{it[0]}")
    for qq in re.split(r"^#### Question ", corrige.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        q = int(qq.split(" ", 1)[0])
        corps_q, _, att = qq.partition("::: attention Erreur fréquente")
        parcourir(corps_q, k, q, "c", f"Ex{k} Q{q}")
        parcourir(att, k, q, "a", f"Ex{k} Q{q} erreur")
ok(sorted(EXOS) == [1, 2, 3, 4], "exercices 1 à 4")
ok(GENERALES == GEN_OK, f"formules générales : {GEN_OK - GENERALES} absentes")
ok(not ILLISIBLES, f"formules illisibles : {ILLISIBLES}")
NB_PAGE = dict(stats)
ok(stats["nombres"] >= 130 and stats["identites"] >= 4 and stats["equations"] >= 26 and stats["inequations"] >= 8 and stats["approx"] >= 12
   and stats["valeurs"] >= 28 and stats["generales"] >= 12 and stats["centrees"] == 24, f"relations lues : {stats}")


# ---------------------------------------------------------------- 2. Phrases refaites à partir des données
def morceaux_questions():
    for k_, bloc_ex in EXOS.items():
        enonce, corrige = bloc_ex.split("[CORRECTION]", 1)
        yield k_, 0, enonce
        for qq in re.split(r"^#### Question ", corrige.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
            yield k_, int(qq.split(" ", 1)[0]), qq


def question(k, q):
    for k_, q_, txt in morceaux_questions():
        if (k_, q_) == (k, q):
            return txt
    return ""


def boite(k, q, nom):
    m__ = re.findall(rf"^::: {re.escape(nom)}\n(.*?)\n:::$", question(k, q), re.S | re.M)
    return m__[0] if len(m__) == 1 else f"{len(m__)} boîtes"


BOITES = {}      # (k, q) → noms des encadrés vérifiés, dans l’ordre


def exact(k, q, nom, attendu, quoi=None):
    BOITES.setdefault((k, q), []).append(nom)
    lu_ = boite(k, q, nom)
    ok(lu_ == attendu, f"Ex{k} Q{q} {quoi or nom} : « {lu_} » au lieu de « {attendu} »")


MOTS = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq"}
INTER = r"$\left]-\pi\,;\pi\right]$"
P = dict(DEG1=DEG1, RAD1=tpi(RAD1), G=G1, A=DEG1 // G1, B=180 // G1, R2=tpd(N2, D2), N2=N2, D2=D2, P2=N2 * 180, P2T=dv(N2 * 180, 0), DEG2=dec(DEG2),
         FAUX1=dv(DEG1 * 180 / sp.pi, 0))
# exercice 1
ok(DEG1 % G1 == 0 and DEG2.denominator <= 2 and DEG1 < 180 and DEG2 < 180, "Ex1 Q1 : angles de moins d’un demi-tour")
exact(1, 1, "methode", r"Un demi-tour mesure $180^\circ$, soit $\pi$ radians. Pour passer des degrés aux radians, on multiplie par $\dfrac{\pi}{180}$ ; pour "
      r"passer des radians aux degrés, on multiplie par $\dfrac{180}{\pi}$.")
exact(1, 1, f"etape De {DEG1}° en radians", sub("$$\n\\begin{aligned}\n&@DEG1@ \\times \\dfrac{\\pi}{180} = \\dfrac{@DEG1@\\pi}{180} \\\\\n&= @RAD1@\n"
                                              "\\end{aligned}\n$$\n\nOn a simplifié par $@G@$ : $@DEG1@ = @G@ \\times @A@$ et $180 = @G@ \\times @B@$.", **P))
exact(1, 1, f"etape De {N2}π/{D2} radian en degrés", sub("$$\n\\begin{aligned}\n&@R2@ \\times \\dfrac{180}{\\pi} = \\dfrac{@N2@ \\times 180}{@D2@} \\\\\n"
                                                         "&= \\dfrac{@P2T@}{@D2@} = @DEG2@\n\\end{aligned}\n$$", **P))
exact(1, 1, "resultat", sub("$@DEG1@^\\circ = @RAD1@$ radian, et $@R2@$ radian correspond à $@DEG2@^\\circ$.", **P))
exact(1, 1, "attention Erreur fréquente", sub("Multiplier par le mauvais quotient : « $@DEG1@ \\times \\dfrac{180}{\\pi} \\approx @FAUX1@$ » n’a pas de sens, car un "
                                              "angle de moins d’un demi-tour mesure moins de $\\pi \\approx 3{,}14$ radians.", **P))
ok(ALPHA * 180 == int(ALPHA * 180) and ARC < sp.pi * RAYON / 2 and ALPHA * 180 / sp.pi > 80, "Ex1 Q2 : l’arc est un peu plus court que le quart du cercle")
P.update(L=ARC, R=RAYON, AL=dec(ALPHA), AL180=int(ALPHA * 180), ALD=dv(ALPHA * 180 / sp.pi, 1), QT=tpi(Fr(RAYON, 2)), QTV=dv(sp.pi * RAYON / 2, 2),
         FA=dv(Fr(RAYON, ARC), 2), FL=dv(Fr(RAYON * RAYON, ARC), 2))
exact(1, 2, "methode", r"Sur un cercle de rayon $R$, un angle au centre de $\alpha$ radians intercepte un arc de longueur $\ell = R\alpha$ : un angle de $1$ "
      r"radian intercepte un arc de la longueur du rayon. Donc $\alpha = \dfrac{\ell}{R}$, avec $\ell$ et $R$ dans la même unité.")
exact(1, 2, "etape L’angle en radians", sub("$\\alpha = \\dfrac{@L@}{@R@} = @AL@$ radian.", **P))
exact(1, 2, "etape L’angle en degrés", sub("$$\n\\begin{aligned}\n&@AL@ \\times \\dfrac{180}{\\pi} = \\dfrac{@AL180@}{\\pi} \\\\\n&\\approx @ALD@\n\\end{aligned}\n$$", **P))
exact(1, 2, "etape Contrôler l’ordre de grandeur", sub("Le quart du cercle mesure $\\dfrac{2\\pi \\times @R@}{4} = @QT@ \\approx @QTV@$ cm : l’arc de $@L@$ cm est "
                                                     "un peu plus court, donc $\\alpha$ est un peu plus petit qu’un angle droit.", **P))
exact(1, 2, "resultat", sub("$\\alpha = @AL@$ radian, soit environ $@ALD@^\\circ$.", **P))
exact(1, 2, "attention Erreur fréquente", sub("Diviser dans le mauvais sens : « $\\alpha = \\dfrac{@R@}{@L@} \\approx @FA@$ » radian donnerait un arc de longueur "
                                              "$@R@ \\times \\dfrac{@R@}{@L@} \\approx @FL@$ cm, et non $@L@$ cm.", **P))
P.update(XM=tpd(REEL_M.numerator, REEL_M.denominator), XMT=tpd(int(TM * REEL_M.denominator), REEL_M.denominator), KMA=tpd(int(-KM * REEL_M.denominator), REEL_M.denominator),
         TM=tpi(TM), TM2=int(TM / 2), MTM=MOTS[int(TM / 2)], KM=tpi(KM), MKM=tpi(-KM),
         XN=tpd(-REEL_N.numerator, REEL_N.denominator), XNT=tpd(int(-TN * REEL_N.denominator), REEL_N.denominator), KNA=tpd(int(KN * REEL_N.denominator), REEL_N.denominator),
         TN=tpi(TN), TN2=int(TN / 2), MTN=MOTS[int(-TN / 2)], KN=tpi(KN), IMP=tpi(TM - 1), FAUX3=tpi(REEL_M - (TM - 1)), INTER=INTER)
ok(REEL_M - (TM - 1) == KM + 1 and (TM - 1) % 2 == 1, "Ex1 Q3 erreur : un nombre impair de fois π")
exact(1, 3, "methode", "Deux réels qui diffèrent d’un multiple de $2\\pi$, c’est-à-dire d’un nombre entier de tours, ont le même point image. On écrit donc le réel "
      "sous la forme $x + 2k\\pi$, avec $k$ entier et $x$ dans $\\left]-\\pi\\,;\\pi\\right]$ : on cherche le multiple de $2\\pi$ le plus proche du réel.")
exact(1, 3, f"etape Pour {REEL_M.numerator}π/{REEL_M.denominator}",
      sub("$$\n\\begin{aligned}\n@XM@ &= @XMT@ - @KMA@ \\\\\n&= @TM@ - @KMA@\n\\end{aligned}\n$$\n\nOr $@TM@ = @TM2@ \\times 2\\pi$ : ce sont @MTM@ tours complets. "
          "Donc $@XM@$ a le même point image que $@KM@$, qui est bien dans @INTER@.", **P))
exact(1, 3, f"etape Pour −{-REEL_N.numerator}π/{REEL_N.denominator}",
      sub("$$\n\\begin{aligned}\n-@XN@ &= -@XNT@ + @KNA@ \\\\\n&= @TN@ + @KNA@\n\\end{aligned}\n$$\n\nOr $@TN@ = @TN2@ \\times 2\\pi$ : ce sont @MTN@ tours dans le "
          "sens indirect. Donc $-@XN@$ a le même point image que $@KN@$, qui est bien dans @INTER@.", **P))
exact(1, 3, "resultat", sub("$@XM@$ a le même point image que $@KM@$, et $-@XN@$ le même point image que $@KN@$.", **P))
exact(1, 3, "attention Erreur fréquente", sub("Retirer un nombre impair de fois $\\pi$ : « $@XM@ - @IMP@ = @FAUX3@$ » est faux, car $@IMP@$ n’est pas un nombre entier "
                                              "de tours. Le point image de $@FAUX3@$ est en haut à gauche du cercle, symétrique par rapport à $O$ de celui de $@KM@$, "
                                              "car $@KM@ + \\pi = @FAUX3@$.", **P))
P.update(CM=tex(COS_M), SM=tex(SIN_M), MSM=tex(-SIN_M), CN=tex(COS_N), MCN=tex(-COS_N), SN=tex(SIN_N), BN=tpi(1 - KN), CNA=dv(COS_N, 2))
ok(egal(COS_M, sp.cos(-KM * PI)) and egal(SIN_M, -sp.sin(-KM * PI)) and egal(COS_N, -sp.cos((1 - KN) * PI)) and egal(SIN_N, sp.sin((1 - KN) * PI)), "Ex1 Q4 : symétries")
exact(1, 4, "methode", "Le point image d’un réel $x$ a pour coordonnées $(\\cos x\\,;\\sin x)$. On remplace chaque réel par celui de $\\left]-\\pi\\,;\\pi\\right]$ "
      "trouvé à la question 3, puis on se ramène à une valeur remarquable grâce aux symétries du cercle.")
exact(1, 4, "etape Le point M", sub("$M$ est le point image de $@KM@$, symétrique de celui de $@MKM@$ par rapport à l’axe des abscisses :\n\n$$\n\\begin{aligned}\n"
                                    "\\cos\\left(@KM@\\right) &= \\cos@MKM@ = @CM@ \\\\\n\\sin\\left(@KM@\\right) &= -\\sin@MKM@ = @SM@\n\\end{aligned}\n$$", **P))
exact(1, 4, "etape Le point N", sub("$N$ est le point image de $@KN@ = \\pi - @BN@$, symétrique de celui de $@BN@$ par rapport à l’axe des ordonnées :\n\n$$\n"
                                    "\\begin{aligned}\n\\cos@KN@ &= -\\cos@BN@ = @CN@ \\\\\n\\sin@KN@ &= \\sin@BN@ = @SN@\n\\end{aligned}\n$$", **P))
exact(1, 4, "resultat", sub("$M\\left(@CM@\\,;@SM@\\right)$ et $N\\left(@CN@\\,;@SN@\\right)$.", **P))
exact(1, 4, "attention Erreur fréquente", sub("Inverser le cosinus et le sinus : « $N\\left(@SN@\\,;@CN@\\right)$ » est faux. Le cosinus est l’abscisse : "
                                              "$\\cos@KN@ = @CN@ \\approx @CNA@$ est négatif, car $N$ est à gauche de l’axe des ordonnées.", **P))
# exercice 2
BS = 1 - abs(K_SIN)
KC = reduit(K_COS)
P.update(KS=tpi(K_SIN), AKS=tpi(-K_SIN), BS=tpi(BS), VS=tex(V_SIN), MVS=tex(-V_SIN), VSA=dv(V_SIN, 2), KCO=tpi(K_COS), TCO=tpi(T_COS), MTC=MOTS[int(T_COS / 2)],
         KC=tpi(KC), AKC=tpi(-KC), BC=tpi(1 + KC), VC=tex(V_COS))
ok(K_SIN < 0 and egal(V_SIN, -sp.sin(BS * PI)) and egal(V_COS, -sp.cos((1 + KC) * PI)) and T_COS == 4, "Ex2 Q1 : chaînes de calcul")
exact(2, 1, "methode", "On se ramène à une valeur remarquable de $\\left[0\\,;\\dfrac{\\pi}{2}\\right]$ : on retire d’abord des tours de $2\\pi$ si besoin, puis on "
      "utilise les angles associés. Le schéma du cercle permet de contrôler le signe.")
exact(2, 1, f"etape Le sinus de −{abs(K_SIN).numerator}π/{abs(K_SIN).denominator}",
      sub("On utilise $\\sin(-x) = -\\sin x$, puis $@AKS@ = \\pi - @BS@$ :\n\n$$\n\\begin{aligned}\n\\sin\\left(@KS@\\right) &= -\\sin@AKS@ \\\\\n"
          "&= -\\sin\\left(\\pi - @BS@\\right) \\\\\n&= -\\sin@BS@ = @VS@\n\\end{aligned}\n$$", **P))
exact(2, 1, f"etape Le cosinus de {K_COS.numerator}π/{K_COS.denominator}",
      sub("On retire @MTC@ tours : $@KCO@ = @TCO@ - @AKC@$. Puis on utilise $\\cos(-x) = \\cos x$ et $@AKC@ = \\pi - @BC@$ :\n\n$$\n\\begin{aligned}\n"
          "\\cos@KCO@ &= \\cos\\left(@KC@\\right) \\\\\n&= \\cos@AKC@ \\\\\n&= \\cos\\left(\\pi - @BC@\\right) \\\\\n&= -\\cos@BC@ = @VC@\n\\end{aligned}\n$$", **P))
exact(2, 1, "resultat", sub("$\\sin\\left(@KS@\\right) = @VS@$ et $\\cos@KCO@ = @VC@$.", **P))
exact(2, 1, "attention Erreur fréquente", sub("Oublier le signe : « $\\sin\\left(@KS@\\right) = @MVS@$ » est faux. Le point image de $@KS@$ est sous l’axe des "
                                              "abscisses, où le sinus est négatif : $@VS@ \\approx @VSA@$.", **P))
DEN = math.lcm(2, D_A)
P.update(DA=tpi(DA), DB=tpi(DB), D1=tpd(DEN // 2, DEN), D2_=tpd(DEN // D_A, DEN), S2A=dv(sp.sin(DA * PI) ** 2, 3), S2B=dv(sp.sin(DB * PI) ** 2, 3),
         S2F=dv(2 * sp.sin(DA * PI) ** 2, 2))
ok(Fr(DEN // 2 - DEN // D_A, DEN) == DB, "Ex2 Q2 : différence des fractions")
exact(2, 2, "methode", "On cherche un lien entre les deux réels : ici, leur somme vaut $\\dfrac{\\pi}{2}$. La formule $\\sin\\left(\\dfrac{\\pi}{2} - x\\right) = \\cos x$ "
      "change alors le second sinus en cosinus, et on conclut avec $\\cos^2 x + \\sin^2 x = 1$.")
exact(2, 2, "etape Le lien entre les deux réels", sub("$$\n\\begin{aligned}\n\\dfrac{\\pi}{2} - @DA@ &= @D1@ - @D2_@ \\\\\n&= @DB@\n\\end{aligned}\n$$\n\nDonc :\n\n"
                                                    "$$\n\\begin{aligned}\n\\sin@DB@ &= \\sin\\left(\\dfrac{\\pi}{2} - @DA@\\right) \\\\\n&= \\cos@DA@\n"
                                                    "\\end{aligned}\n$$", **P))
exact(2, 2, "etape La relation fondamentale", sub("$$\n\\begin{aligned}\nD &= \\sin^2@DA@ + \\cos^2@DA@ \\\\\n&= 1\n\\end{aligned}\n$$", **P))
exact(2, 2, "etape Contrôler à la calculatrice", sub("$\\sin^2@DA@ \\approx @S2A@$ et $\\sin^2@DB@ \\approx @S2B@$ : la somme vaut bien $1$.", **P))
exact(2, 2, "resultat", "$D = 1$.")
exact(2, 2, "attention Erreur fréquente", sub("Écrire « $\\sin@DB@ = \\sin@DA@$ » : on trouverait $2\\sin^2@DA@ \\approx @S2F@$ au lieu de $1$. C’est "
                                              "$\\sin\\left(\\dfrac{\\pi}{2} - x\\right) = \\cos x$ qui s’applique ici, et non $\\sin(\\pi - x) = \\sin x$.", **P))
exact(2, 3, "methode", "On transforme chaque terme avec la formule d’angle associé qui convient, puis on réduit. On contrôle le résultat avec une valeur simple de $x$.")
exact(2, 3, "etape Chaque terme", "$$\n\\begin{aligned}\n\\cos(-x) &= \\cos x \\\\\n\\sin(\\pi + x) &= -\\sin x \\\\\n\\cos(\\pi - x) &= -\\cos x \\\\\n"
      "\\sin\\left(\\dfrac{\\pi}{2} - x\\right) &= \\cos x\n\\end{aligned}\n$$")
exact(2, 3, "etape Réduire", "$$\n\\begin{aligned}\nB(x) &= \\cos x - \\sin x - \\cos x + \\cos x \\\\\n&= \\cos x - \\sin x\n\\end{aligned}\n$$")
exact(2, 3, "etape Contrôler avec x = 0", "$$\n\\begin{aligned}\nB(0) &= \\cos 0 + \\sin\\pi + \\cos\\pi + \\sin\\dfrac{\\pi}{2} \\\\\n&= 1 + 0 - 1 + 1 = 1\n"
      "\\end{aligned}\n$$\n\nEt $\\cos 0 - \\sin 0 = 1 - 0 = 1$ : les deux valeurs sont égales.")
exact(2, 3, "resultat", "Pour tout réel $x$, $B(x) = \\cos x - \\sin x$.")
exact(2, 3, "attention Erreur fréquente", "Écrire « $\\sin(\\pi + x) = \\sin x$ » : on obtiendrait $\\cos x + \\sin x$, ce qui est faux. Pour $x = \\dfrac{\\pi}{2}$, on a "
      "$B\\left(\\dfrac{\\pi}{2}\\right) = 0 - 1 - 0 + 0 = -1$, alors que $\\cos\\dfrac{\\pi}{2} + \\sin\\dfrac{\\pi}{2} = 1$.")
ok(egal(B_EXPR.subs(x, PI / 2), -1) and egal(B_EXPR.subs(x, 0), 1), "Ex2 Q3 : valeurs de contrôle")
P.update(SX=frq(SX), SX2=frq(SX ** 2), C2=frq(C2), CXA=frq(-CX), CX=frq(CX), MSX=frq(-SX), SXD2=SX_D ** 2)
exact(2, 4, "methode", "La relation $\\cos^2 x + \\sin^2 x = 1$ donne $\\cos^2 x$, donc $\\cos x$ au signe près. Le signe se lit sur le cercle : pour "
      "$x \\in \\left[\\dfrac{\\pi}{2}\\,;\\pi\\right]$, le point image est à gauche de l’axe des ordonnées, donc $\\cos x \\leqslant 0$.")
exact(2, 4, "etape Le carré du cosinus", sub("$$\n\\begin{aligned}\n\\cos^2 x &= 1 - \\sin^2 x \\\\\n&= 1 - \\left(@SX@\\right)^2 = 1 - @SX2@ \\\\\n&= @C2@\n"
                                             "\\end{aligned}\n$$", **P))
exact(2, 4, "etape Le signe", sub("Comme $@C2@ = \\left(@CXA@\\right)^2$, on a $\\cos x = @CXA@$ ou $\\cos x = @CX@$. Or $\\cos x \\leqslant 0$, donc $\\cos x = @CX@$.", **P))
exact(2, 4, "etape Les angles associés", sub("$$\n\\begin{aligned}\n\\cos(\\pi - x) &= -\\cos x = @CXA@ \\\\\n\\sin(\\pi + x) &= -\\sin x = @MSX@\n"
                                             "\\end{aligned}\n$$", **P))
exact(2, 4, "resultat", sub("$\\cos x = @CX@$, $\\cos(\\pi - x) = @CXA@$ et $\\sin(\\pi + x) = @MSX@$.", **P))
exact(2, 4, "attention Erreur fréquente", sub("Garder le signe $+$ : « $\\cos x = @CXA@$ » est faux, car le cosinus est négatif pour $x$ entre "
                                              "$\\dfrac{\\pi}{2}$ et $\\pi$. Avec la bonne valeur, on vérifie : $\\left(@CX@\\right)^2 + \\left(@SX@\\right)^2 = "
                                              "\\dfrac{@SXD2@}{@SXD2@} = 1$.", **P))
# exercice 3
S31 = [tpi(z) for z in SOL3K[1]]
V31 = tex(sp.sin(SOL3K[1][0] * PI))
exact(3, 1, "methode", sub("On isole $\\sin x$, puis on cherche sur le cercle les points d’ordonnée $@V@$ : ils sont sur une droite horizontale et symétriques par "
                           "rapport à l’axe des ordonnées. Si $\\alpha$ est une solution, l’autre est $\\pi - \\alpha$, car $\\sin(\\pi - \\alpha) = \\sin\\alpha$.", V=V31))
exact(3, 1, "etape Isoler sin x", sub("$@E@ = 0$ équivaut à $\\sin x = @V@$.", E=EQ3[1][0], V=V31))
exact(3, 1, "etape Lire les solutions", sub("On sait que $\\sin@A@ = @V@$. L’autre point du cercle de même ordonnée est le point image de $\\pi - @A@ = @B@$. Ces deux "
                                            "réels sont dans $\\left]-\\pi\\,;\\pi\\right]$, et il n’y en a pas d’autre : la droite horizontale ne coupe le cercle qu’en "
                                            "deux points.", A=S31[0], B=S31[1], V=V31))
exact(3, 1, "resultat", sub("$S = \\left\\{@A@\\,;@B@\\right\\}$.", A=S31[0], B=S31[1]))
exact(3, 1, "attention Erreur fréquente", sub("Ne garder qu’une solution : « $S = \\left\\{@A@\\right\\}$ » oublie le second point d’ordonnée $@V@$. Pourtant, "
                                              "$\\sin@B@ = \\sin\\left(\\pi - @A@\\right) = @V@$.", A=S31[0], B=S31[1], V=V31))
ok(SOL3K[1][1] == 1 - SOL3K[1][0], "Ex3 Q1 : α et π − α")
S32 = [tpi(z) for z in SOL3K[2]]
V32 = tex(sp.cos(SOL3K[2][0] * PI))
B32 = tpi(1 - SOL3K[2][0])
ok(SOL3K[2][1] == 2 - SOL3K[2][0] and EQ3[2][0] == "\\sqrt{2}\\cos x + 1", "Ex3 Q2 : α et 2π − α")
exact(3, 2, "methode", sub("On isole $\\cos x$, puis on cherche les points d’abscisse $@V@$ : ils sont sur une droite verticale et symétriques par rapport à l’axe "
                           "des abscisses. Si $\\alpha$ est une solution, le point symétrique est celui de $-\\alpha$ ; dans $\\left[0\\,;2\\pi\\right[$, on prend "
                           "$2\\pi - \\alpha$.", V=V32))
exact(3, 2, "etape Isoler cos x", sub("$@E@ = 0$ équivaut à $\\cos x = -\\dfrac{1}{\\sqrt{2}}$, soit $\\cos x = @V@$.", E=EQ3[2][0], V=V32))
exact(3, 2, "etape Lire les solutions", sub("$@A@ = \\pi - @B@$, donc $\\cos@A@ = -\\cos@B@ = @V@$. Le point symétrique par rapport à l’axe des abscisses est le "
                                            "point image de $-@A@$, qui n’est pas dans $\\left[0\\,;2\\pi\\right[$ : on ajoute un tour, $-@A@ + 2\\pi = @C@$.",
                                            A=S32[0], B=B32, C=S32[1], V=V32))
exact(3, 2, "resultat", sub("$S = \\left\\{@A@\\,;@B@\\right\\}$.", A=S32[0], B=S32[1]))
exact(3, 2, "attention Erreur fréquente", sub("Garder $-@A@$ : « $S = \\left\\{-@A@\\,;@A@\\right\\}$ » est l’ensemble des solutions dans "
                                              "$\\left]-\\pi\\,;\\pi\\right]$, pas dans $\\left[0\\,;2\\pi\\right[$. Il faut ajouter un tour : $-@A@ + 2\\pi = @C@$.",
                                              A=S32[0], C=S32[1]))
S33 = [tpi(z) for z in SOL3K[3]]
A33 = SOL3K[3][2]
V33 = tex(sp.cos(A33 * PI))
ok(EQ3[3][0] == "(2\\cos x + 1)(\\sin x - 1)" and SOL3K[3] == [-A33, Fr(1, 2), A33], "Ex3 Q3 : facteurs")
exact(3, 3, "methode", "Un produit est nul si et seulement si l’un de ses facteurs est nul : on résout deux équations, puis on réunit leurs solutions.")
exact(3, 3, "etape Le premier facteur", sub("$2\\cos x + 1 = 0$ équivaut à $\\cos x = @V@$. Comme $\\cos@A@ = \\cos\\left(\\pi - @B@\\right) = @V@$, les solutions dans "
                                            "$\\left]-\\pi\\,;\\pi\\right]$ sont $@A@$ et $-@A@$, deux points symétriques par rapport à l’axe des abscisses.",
                                            A=tpi(A33), B=tpi(1 - A33), V=V33))
exact(3, 3, "etape Le second facteur", "$\\sin x - 1 = 0$ équivaut à $\\sin x = 1$ : un seul point du cercle a pour ordonnée $1$, le point image de $\\dfrac{\\pi}{2}$.")
exact(3, 3, "resultat", sub("$S = \\left\\{@A@\\,;@B@\\,;@C@\\right\\}$.", A=S33[0], B=S33[1], C=S33[2]))
exact(3, 3, "attention Erreur fréquente", sub("Oublier un facteur : « $S = \\left\\{@A@\\,;@C@\\right\\}$ » oublie $@B@$. Pourtant, pour $x = @B@$, le produit vaut "
                                              "$(2 \\times 0 + 1) \\times (1 - 1) = 0$.", A=S33[0], B=S33[1], C=S33[2]))
S34 = [tpi(z) for z in SOL3K[4]]
ok(EQ3[4] == ("2\\cos x", "1") and SOL3K[4][1] == 2 - SOL3K[4][0] and SOL3K[4][2:] == [z + 2 for z in SOL3K[4][:2]], "Ex3 Q4 : deux tours")
exact(3, 4, "methode", "L’intervalle $\\left[0\\,;4\\pi\\right[$ correspond à deux tours de cercle. On résout d’abord dans $\\left[0\\,;2\\pi\\right[$, le premier "
      "tour, puis on ajoute $2\\pi$ à chaque solution pour le second tour.")
exact(3, 4, "etape Le premier tour", sub("$2\\cos x = 1$ équivaut à $\\cos x = \\dfrac{1}{2}$. Dans $\\left[0\\,;2\\pi\\right[$, les solutions sont $@A@$ et "
                                         "$2\\pi - @A@ = @B@$.", A=S34[0], B=S34[1]))
exact(3, 4, "etape Le second tour", sub("$$\n\\begin{aligned}\n@A@ + 2\\pi &= @C@ \\\\\n@B@ + 2\\pi &= @D@\n\\end{aligned}\n$$\n\nCes deux réels sont bien "
                                        "inférieurs à $4\\pi = \\dfrac{12\\pi}{3}$.", A=S34[0], B=S34[1], C=S34[2], D=S34[3]))
exact(3, 4, "resultat", sub("$S = \\left\\{@A@\\,;@B@\\,;@C@\\,;@D@\\right\\}$.", A=S34[0], B=S34[1], C=S34[2], D=S34[3]))
exact(3, 4, "attention Erreur fréquente", sub("S’arrêter au premier tour : « $S = \\left\\{@A@\\,;@B@\\right\\}$ » oublie le second tour. Par exemple, "
                                              "$\\cos@C@ = \\cos\\left(@A@ + 2\\pi\\right) = \\dfrac{1}{2}$.", A=S34[0], B=S34[1], C=S34[2]))
# exercice 4
ok(RA * 5 == 4 and ANG1 == Fr(5, 6) and RA / 2 == Fr(2, 5) and M2 % 5 == 0 and MB % 5 == 0, "Ex4 : nombres supposés par les phrases")
P4 = dict(H0=dec(H0), RA=dec(RA), M1=M1, A1=tpd(M1, 30), ANG1=tpi(ANG1), DEG4=M1 * 6, ARCN=tpd(int(RA * ANG1.numerator), ANG1.denominator), ARC=tpi(RA * ANG1),
          ARCV=dv(ARC1, 2), F120=dec(RA * M1 * 6), M2=M2, T2A=tpd(M2, 30), T2B=tpi(Fr(M2, 30)), T2C=tpd(3, 6), T2D=tpd(int(Fr(M2, 30) * 6), 6),
          TH2=tpi(Fr(1, 2) - Fr(M2, 30)), RA2=dec(RA / 2), RA2V=dv(sp.Rational(str(RA / 2)) * sp.sqrt(3), 2), FT=tpi(Fr(1, 2) + Fr(M2, 30)),
          CH2=M2 // 5, HH=HH, MB=MB, T3A=tpd(MB, 30), T3B=tpi(Fr(MB, 30)), TH3=tpi(Fr(1, 2) - Fr(MB, 30)), CH3=MB // 5,
          H2=dec(H0 - RA / 2), SE=dec(SEUIL), SER=dec(SEUIL - H0))
ok(Fr(M2, 30) * 6 == int(Fr(M2, 30) * 6) and Fr(1, 2) - Fr(M2, 30) == Fr(-1, 6) and Fr(1, 2) - Fr(MB, 30) == -1 and Fr(1, 2) + Fr(M2, 30) == Fr(7, 6),
   "Ex4 Q2 et Q3 : angles supposés par les phrases")
exact(4, 1, "methode", sub("La grande aiguille fait un tour, soit $2\\pi$ radians, en $60$ minutes : l’angle balayé est proportionnel au temps. Le point $A$ décrit un "
                           "cercle de rayon $@RA@$ m, et un angle au centre de $\\alpha$ radians intercepte un arc de $@RA@\\alpha$ mètres.", **P4))
exact(4, 1, "etape L’angle par minute", "$\\dfrac{2\\pi}{60} = \\dfrac{\\pi}{30}$ : l’aiguille tourne de $\\dfrac{\\pi}{30}$ radian par minute.")
exact(4, 1, f"etape L’angle en {M1} minutes", sub("$@M1@ \\times \\dfrac{\\pi}{30} = @A1@ = @ANG1@$ radian, soit $@DEG4@^\\circ$.", **P4))
exact(4, 1, "etape La longueur de l’arc", sub("$$\n\\begin{aligned}\n@RA@ \\times @ANG1@ &= @ARCN@ = @ARC@ \\\\\n&\\approx @ARCV@\n\\end{aligned}\n$$", **P4))
exact(4, 1, "resultat", sub("En $@M1@$ minutes, l’aiguille tourne de $@ANG1@$ radian, et le point $A$ parcourt un arc de $@ARC@ \\approx @ARCV@$ m.", **P4))
exact(4, 1, "attention Erreur fréquente", sub("Utiliser l’angle en degrés : « $@RA@ \\times @DEG4@ = @F120@$ m » est absurde, car la formule $\\ell = R\\alpha$ n’est "
                                              "valable qu’avec un angle $\\alpha$ en radians. Ici, $@DEG4@^\\circ = @ANG1@$ radian.", **P4))
exact(4, 2, "methode", "On remplace $m$ par $20$ dans l’expression de $\\theta$, puis on calcule $\\cos\\theta$ et $\\sin\\theta$ avec les valeurs remarquables et les "
      "formules $\\cos(-x) = \\cos x$ et $\\sin(-x) = -\\sin x$.".replace("$20$", f"${M2}$"))
exact(4, 2, "etape L’angle θ", sub("$$\n\\begin{aligned}\n\\theta &= \\dfrac{\\pi}{2} - @T2A@ = \\dfrac{\\pi}{2} - @T2B@ \\\\\n&= @T2C@ - @T2D@ = @TH2@\n\\end{aligned}\n$$", **P4))
exact(4, 2, "etape Les coordonnées", sub("$$\n\\begin{aligned}\n@RA@\\cos\\left(@TH2@\\right) &= @RA@ \\times \\dfrac{\\sqrt{3}}{2} \\\\\n&= @RA2@\\sqrt{3} \\\\\n"
                                         "@RA@\\sin\\left(@TH2@\\right) &= @RA@ \\times \\left(-\\dfrac{1}{2}\\right) \\\\\n&= -@RA2@\n\\end{aligned}\n$$", **P4))
exact(4, 2, "resultat", sub("Pour $m = @M2@$, $\\theta = @TH2@$ et $A\\left(@RA2@\\sqrt{3}\\,;-@RA2@\\right)$, avec $@RA2@\\sqrt{3} \\approx @RA2V@$.", **P4))
exact(4, 2, "attention Erreur fréquente", sub("Tourner dans le sens direct : « $\\theta = \\dfrac{\\pi}{2} + @T2B@ = @FT@$ » placerait $A$ à gauche du centre, avec une "
                                              "abscisse $@RA@\\cos@FT@ = -@RA2@\\sqrt{3}$. Or, à $@M2@$ minutes, l’aiguille pointe vers le chiffre $@CH2@$ du cadran, à "
                                              "droite.", **P4))
exact(4, 3, "methode", sub("L’axe des ordonnées est vertical, orienté vers le haut, avec l’origine en $O$ : l’ordonnée $@RA@\\sin\\theta$ de $A$ est sa hauteur "
                           "au-dessus de $O$, négative si $A$ est plus bas que $O$. Il suffit d’ajouter la hauteur de $O$ au-dessus du sol.", **P4))
exact(4, 3, "etape La formule", sub("$O$ est à $@H0@$ m du sol, donc $h = @H0@ + @RA@\\sin\\theta$.", **P4))
exact(4, 3, f"etape À {HH} h {M2}", sub("$m = @M2@$, donc $\\theta = @TH2@$ d’après la question 2, et la hauteur vaut $@H0@ + @RA@ \\times \\left(-\\dfrac{1}{2}\\right) = "
                                       "@H0@ - @RA2@ = @H2@$ m.", **P4))
exact(4, 3, f"etape À {HH} h {MB}", sub("$$\n\\begin{aligned}\n\\theta &= \\dfrac{\\pi}{2} - @T3A@ = \\dfrac{\\pi}{2} - \\dfrac{3\\pi}{2} \\\\\n&= @TH3@\n"
                                       "\\end{aligned}\n$$\n\nComme $\\sin(-\\pi) = 0$, la hauteur vaut $@H0@ + @RA@ \\times 0 = @H0@$ m : l’aiguille est horizontale et "
                                       "pointe vers le chiffre $@CH3@$.", **P4))
exact(4, 3, "resultat", sub("$h = @H0@ + @RA@\\sin\\theta$. À $@HH@$ h $@M2@$, le point $A$ est à $@H2@$ m du sol, et à $@HH@$ h $@MB@$, à $@H0@$ m.", **P4))
exact(4, 3, "attention Erreur fréquente", sub("Oublier la hauteur du centre : « $@RA@\\sin\\theta = -@RA2@$ m » à $@HH@$ h $@M2@$ ne peut pas être une hauteur "
                                              "au-dessus du sol, puisque ce nombre est négatif. Il faut ajouter les $@H0@$ m de $O$ : $@H0@ - @RA2@ = @H2@$ m.", **P4))
exact(4, 4, "methode", "On traduit la condition par une équation en $\\theta$, on la résout sur le cercle, puis on revient à $m$ : $\\theta = \\dfrac{\\pi}{2} - "
      "\\dfrac{\\pi m}{30}$ équivaut à $m = 15 - \\dfrac{30\\theta}{\\pi}$. Les réels $\\theta$ et $\\theta + 2k\\pi$ donnent la même position de l’aiguille : on "
      "choisit celui qui donne $m$ dans $\\left[0\\,;60\\right[$.")
exact(4, 4, "etape L’équation en θ", sub("$@H0@ + @RA@\\sin\\theta = @SE@$ équivaut à $@RA@\\sin\\theta = @SER@$, soit $\\sin\\theta = \\dfrac{1}{2}$.", **P4))
exact(4, 4, "etape Les deux points du cercle", "$\\sin\\dfrac{\\pi}{6} = \\dfrac{1}{2}$ et $\\sin\\dfrac{5\\pi}{6} = \\sin\\left(\\pi - \\dfrac{\\pi}{6}\\right) = "
      "\\dfrac{1}{2}$ : les solutions sont $\\theta = \\dfrac{\\pi}{6}$ et $\\theta = \\dfrac{5\\pi}{6}$, à un nombre entier de tours près.")
exact(4, 4, "etape Revenir aux minutes", "$$\n\\begin{aligned}\n15 - \\dfrac{30}{\\pi} \\times \\dfrac{\\pi}{6} &= 15 - 5 = 10 \\\\\n15 - \\dfrac{30}{\\pi} \\times "
      "\\dfrac{5\\pi}{6} &= 15 - 25 = -10\n\\end{aligned}\n$$\n\nLa valeur $-10$ n’est pas dans $\\left[0\\,;60\\right[$. Avec un tour de moins, $\\theta = "
      "\\dfrac{5\\pi}{6} - 2\\pi = -\\dfrac{7\\pi}{6}$, on trouve $m = -10 + 60 = 50$.")
exact(4, 4, "resultat", sub("Le point $A$ est à $@SE@$ m du sol pour $m = 10$ et pour $m = 50$, c’est-à-dire $10$ minutes après l’heure pile et $10$ minutes avant.", **P4))
exact(4, 4, "attention Erreur fréquente", sub("Ne garder qu’une solution : « $m = 10$ » seul oublie le second point du cercle d’ordonnée $@SER@$. Pour $m = 50$, "
                                              "$\\theta = \\dfrac{\\pi}{2} - \\dfrac{50\\pi}{30} = -\\dfrac{7\\pi}{6}$ et $\\sin\\left(-\\dfrac{7\\pi}{6}\\right) = "
                                              "\\dfrac{1}{2}$ : la hauteur vaut aussi $@SE@$ m.", **P4))
exact(4, 5, "methode", sub("Le point $A$ est à plus de $@SE@$ m du sol lorsque $\\sin\\theta > \\dfrac{1}{2}$, c’est-à-dire sur l’arc du cercle situé au-dessus de la "
                           "droite horizontale d’ordonnée $@SER@$. On mesure cet arc en radians, puis on le convertit en minutes, à raison de $\\dfrac{\\pi}{30}$ "
                           "radian par minute.", **P4))
exact(4, 5, "etape L’arc au-dessus de la droite", sub("Les points du cercle d’ordonnée supérieure à $@SER@$ forment l’arc qui va de $\\dfrac{\\pi}{6}$ à "
                                                      "$\\dfrac{5\\pi}{6}$ en passant par $\\dfrac{\\pi}{2}$, le haut du cadran. Cet arc mesure $\\dfrac{5\\pi}{6} - "
                                                      "\\dfrac{\\pi}{6} = \\dfrac{4\\pi}{6} = \\dfrac{2\\pi}{3}$ radian.", **P4))
exact(4, 5, "etape Convertir en minutes", "$\\dfrac{2\\pi}{3} \\div \\dfrac{\\pi}{30} = \\dfrac{2\\pi}{3} \\times \\dfrac{30}{\\pi} = 20$ minutes. On le retrouve avec la "
      "question 4 : de $m = 50$ à $m = 60$, puis de $m = 0$ à $m = 10$, soit $10 + 10 = 20$ minutes.")
exact(4, 5, "resultat", sub("Sur un tour complet, le point $A$ est à plus de $@SE@$ m du sol pendant $20$ minutes : de $m = 0$ à $m = 10$, puis de $m = 50$ à "
                            "$m = 60$.", **P4))
exact(4, 5, "attention Erreur fréquente", "Ne compter qu’un morceau : « $10$ minutes » oublie la fin du tour, de $m = 50$ à $m = 60$. Le total vaut $10 + 10 = 20$ "
      "minutes, soit le tiers d’un tour, comme l’arc de $\\dfrac{2\\pi}{3}$ sur un tour de $2\\pi$.")

# ---------------------------------------------------------------- 2 bis. Encadrés, titres, énoncés, introduction et FAQ refaits en entier
for (k, q), noms_ in BOITES.items():
    lus_ = re.findall(r"^::: (\S.*)$", question(k, q), re.M)
    ok(lus_ == noms_, f"Ex{k} Q{q} : encadrés {lus_} au lieu de {noms_}")
ok(sorted(BOITES) == sorted((k_, q_) for k_, q_, _ in morceaux_questions() if q_), "chaque question a tous ses encadrés vérifiés")


def tpi_t(k):
    """k × π en texte : π, 6π, 11π/12, −π/4."""
    k = Fr(k)
    if k == 0:
        return "0"
    a_, b_ = abs(k).numerator, abs(k).denominator
    num = "π" if a_ == 1 else f"{a_}π"
    return ("−" if k < 0 else "") + (num if b_ == 1 else f"{num}/{b_}")


def frac_t(v):
    v = Fr(v)
    return ("−" if v < 0 else "") + (str(abs(v.numerator)) if v.denominator == 1 else f"{abs(v.numerator)}/{v.denominator}")


def tex_t(v):
    """Valeur exacte en texte : √2/2, −√3/2, 1/2."""
    v = sp.nsimplify(v)
    if v.is_Rational:
        return frac_t(Fr(int(v.p), int(v.q)))
    num, den = sp.fraction(sp.together(abs(v)))
    c_, r_ = num.as_coeff_Mul()
    rac = f"√{r_ ** 2}" if c_ == 1 else f"{c_}√{r_ ** 2}"
    return ("−" if v < 0 else "") + (rac if den == 1 else f"{rac}/{den}")


dec_t = lambda v: dec(v).replace("{,}", ",").replace("-", "−")
dv_t = lambda v, d: dv(v, d).replace("{,}", ",").replace("\\,", "\u202f").replace("-", "−")
theta = lambda mm: Fr(1, 2) - Fr(mm, 30)          # θ en multiple de π
M_SOL = sorted(int(z) for z in SOL4)
ok(M_SOL == [10, 50] and [reduit(theta(z)) for z in M_SOL] == [Fr(1, 6), Fr(5, 6)] and theta(M_SOL[1]) == Fr(-7, 6), "Ex4 Q4 : θ des deux instants")

TITRES_Q = {1: ["Degrés et radians", "La longueur d’un arc", "Le réel associé dans ]−π ; π]", "Les coordonnées de M et de N"],
            2: ["Deux valeurs exactes", "Une somme de deux carrés", "Simplifier une expression", "Du sinus au cosinus"],
            3: ["Une équation en sinus", "Une équation en cosinus", "Une équation produit", "Une équation sur deux tours"],
            4: [f"L’angle et l’arc en {M1} minutes", f"La position de l’aiguille à {M2} minutes", "La hauteur de l’extrémité de l’aiguille",
                f"Les instants où A est à {dec_t(SEUIL)} m du sol", f"Le temps passé au-dessus de {dec_t(SEUIL)} m"]}
for k, titres_ in TITRES_Q.items():
    ok(re.findall(r"^#### Question (\d+) : (.+)$", EXOS[k], re.M) == [(str(i_ + 1), t_) for i_, t_ in enumerate(titres_)],
       f"Ex{k} : titres des questions {re.findall(r'^#### Question (.+)$', EXOS[k], re.M)}")

TXT_DOM = {v_: t_ for t_, v_ in DOM3.items()}
ENONCES = {
    1: sub("1 : Radians, arcs et points images {Lycée}\n\n*Degrés et radians, longueur d’arc, points images · Facile · 20 minutes*\n\n"
           "Le cercle trigonométrique est le cercle de centre $O$ et de rayon $1$, orienté dans le sens inverse des aiguilles d’une montre (le sens direct). "
           "Le schéma montre comment on enroule la droite des réels autour de ce cercle, à partir du point $I(1\\,;0)$ : chaque réel a ainsi un point image "
           "sur le cercle.\n\n[IMAGE_1]\n\n"
           "1. Convertir $@DEG1@^\\circ$ en radians, puis $@R2@$ radian en degrés.\n"
           "2. Sur un cercle de rayon $@R@$ cm, un arc mesure $@L@$ cm. Calculer, en radians, l’angle au centre $\\alpha$ qui intercepte cet arc, puis en donner "
           "une valeur approchée en degrés au dixième.\n"
           "3. Trouver le réel de l’intervalle $\\left]-\\pi\\,;\\pi\\right]$ qui a le même point image que $@XM@$, puis celui qui a le même point image que "
           "$-@XN@$.\n"
           "4. On note $M$ le point image de $@XM@$ et $N$ celui de $-@XN@$. Donner les coordonnées exactes de $M$ et de $N$.\n\n", **P),
    2: sub("2 : Valeurs exactes et angles associés {Lycée}\n\n*Valeurs remarquables, angles associés, relation cos² x + sin² x = 1 · Moyen · 25 minutes*\n\n"
           "Le schéma montre les points images de $x$, $-x$, $\\pi - x$ et $\\pi + x$ : ils sont symétriques par rapport aux axes ou au centre $O$, ce qui "
           "donne les formules des angles associés. Pour tout réel $x$, on pose :\n\n$$\n\\begin{aligned}\nB(x) = {}&\\cos(-x) + \\sin(\\pi + x) \\\\\n"
           "&+ \\cos(\\pi - x) + \\sin\\left(\\dfrac{\\pi}{2} - x\\right)\n\\end{aligned}\n$$\n\n[IMAGE_6]\n\n"
           "1. Calculer les valeurs exactes de $\\sin\\left(@KS@\\right)$ et de $\\cos@KCO@$.\n"
           "2. Calculer $D = \\sin^2@DA@ + \\sin^2@DB@$.\n"
           "3. Simplifier $B(x)$.\n"
           "4. Soit $x$ un réel de $\\left[\\dfrac{\\pi}{2}\\,;\\pi\\right]$ tel que $\\sin x = @SX@$. Calculer $\\cos x$, puis $\\cos(\\pi - x)$ et "
           "$\\sin(\\pi + x)$.\n\n", **P),
    3: "3 : Équations sur le cercle {Lycée}\n\n*Équations cos x = a et sin x = a · Moyen · 25 minutes*\n\n"
       "Pour résoudre $\\cos x = a$, on cherche sur le cercle trigonométrique les points d’abscisse $a$ : ils sont sur une droite verticale. Pour résoudre "
       "$\\sin x = a$, on cherche les points d’ordonnée $a$ : ils sont sur une droite horizontale. Le schéma montre les deux cas pour un nombre $a$ compris "
       "entre $-1$ et $1$.\n\n[IMAGE_11]\n\n"
       + "".join(f"{q_}. Résoudre dans ${TXT_DOM[DOMS3[q_]]}$ l’équation ${EQ3[q_][0]} = {EQ3[q_][1]}$.\n" for q_ in range(1, 5)) + "\n",
    4: sub("4 : L’horloge de la gare {Lycée}\n\n*Cercle trigonométrique, longueur d’arc, équation sin θ = a · Type bac · 40 minutes*\n\n"
           "L’horloge d’une gare a un cadran circulaire dont le centre $O$ est à $@H0@$ m du sol. Sa grande aiguille, celle des minutes, mesure $@RA@$ m : "
           "elle fait un tour complet en $60$ minutes, dans le sens des aiguilles d’une montre. À chaque heure pile, elle est verticale et pointe vers le haut.\n\n"
           "On repère l’extrémité $A$ de la grande aiguille dans un repère orthonormé d’origine $O$, d’unité le mètre, dont l’axe des abscisses est horizontal "
           "et orienté vers la droite, et l’axe des ordonnées vertical et orienté vers le haut. On admet que, $m$ minutes après l’heure pile, avec "
           "$0 \\leqslant m < 60$, le point $A$ a pour coordonnées $\\left(@RA@\\cos\\theta\\,;@RA@\\sin\\theta\\right)$, où $\\theta = \\dfrac{\\pi}{2} - "
           "\\dfrac{\\pi m}{30}$.\n\n[IMAGE_16]\n\n"
           "1. Justifier que la grande aiguille tourne de $\\dfrac{\\pi}{30}$ radian par minute. De quel angle tourne-t-elle en $@M1@$ minutes ? Calculer la "
           "longueur de l’arc de cercle parcouru par le point $A$ pendant ces $@M1@$ minutes, au centimètre près.\n"
           "2. Calculer $\\theta$ pour $m = @M2@$, puis les coordonnées exactes du point $A$ à cet instant.\n"
           "3. Justifier que la hauteur du point $A$ au-dessus du sol est $h = @H0@ + @RA@\\sin\\theta$, en mètres. Calculer cette hauteur à $@HH@$ h $@M2@$, "
           "puis à $@HH@$ h $@MB@$.\n"
           "4. Déterminer les valeurs de $m$, dans $\\left[0\\,;60\\right[$, pour lesquelles le point $A$ est à $@SE@$ m du sol.\n"
           "5. Sur un tour complet, pendant combien de minutes le point $A$ est-il à plus de $@SE@$ m du sol ?\n\n", **P4),
}
for k, attendu in ENONCES.items():
    lu_ = EXOS[k].split("[CORRECTION]")[0]
    ok(lu_ == attendu, f"Ex{k} : énoncé « {lu_[:2000]} » au lieu de « {attendu[:2000]} »")

TABLEAU_V = ["| Degrés | Radians | $\\cos x$ | $\\sin x$ |", "|---|---|---|---|"]
for d_ in (0, 30, 45, 60, 90):
    a_ = Fr(d_, 180)
    TABLEAU_V.append(f"| ${d_}^\\circ$ | ${tpi(a_)}$ | ${tex(sp.cos(a_ * PI))}$ | ${tex(sp.sin(a_ * PI))}$ |")
TETE = "\n\n".join([
    r"""::: conseil Comment travailler avec ces exercices
- Les exercices vont des **conversions entre degrés et radians** jusqu’à un **exercice type bac**, en passant par les **valeurs exactes**, les **angles associés** et les **équations** sur le cercle.
- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape, le résultat et l’erreur fréquente à éviter.
- Pour chaque calcul, gardez un réflexe : **dessiner le cercle trigonométrique**. Il donne le signe du cosinus et du sinus, et il montre combien une équation a de solutions.
:::""",
    r"""| Exercice | Thème | Niveau |
|---|---|---|
| 1 | Radians, arcs et points images | Facile |
| 2 | Valeurs exactes et angles associés | Moyen |
| 3 | Équations sur le cercle | Moyen |
| 4 | L’horloge de la gare | Type bac |""",
    r"""::: rappel Les résultats du cours utilisés
- Un demi-tour mesure $180^\circ$, soit $\pi$ radians. Sur un cercle de rayon $R$, un angle au centre de $\alpha$ radians intercepte un arc de longueur $\ell = R\alpha$.
- Le cercle trigonométrique a pour centre $O$ et pour rayon $1$ ; il est orienté dans le sens inverse des aiguilles d’une montre. Chaque réel $x$ a un point image $M$ sur ce cercle, et les réels $x$ et $x + 2k\pi$, avec $k$ entier, ont le même point image.
- Le point image de $x$ a pour coordonnées $(\cos x\,;\sin x)$. Donc $-1 \leqslant \cos x \leqslant 1$, $-1 \leqslant \sin x \leqslant 1$ et $\cos^2 x + \sin^2 x = 1$.
- Angles associés : $\cos(-x) = \cos x$ et $\sin(-x) = -\sin x$ ; $\cos(\pi - x) = -\cos x$ et $\sin(\pi - x) = \sin x$ ; $\cos(\pi + x) = -\cos x$ et $\sin(\pi + x) = -\sin x$ ; $\cos\left(\dfrac{\pi}{2} - x\right) = \sin x$ et $\sin\left(\dfrac{\pi}{2} - x\right) = \cos x$.
:::""",
    "Les valeurs remarquables, à connaître par cœur :",
    "\n".join(TABLEAU_V),
    "Le [formulaire de trigonométrie](/ressources-gratuites/formulaires/trigonometrie/) rassemble le cercle, les valeurs remarquables et les angles associés, et "
    "celui de [Pythagore, Thalès et trigonométrie](/ressources-gratuites/formulaires/pythagore-thales-trigonometrie/) le cosinus et le sinus dans un triangle "
    "rectangle. Pour revoir ces bases, voir les [exercices corrigés de trigonométrie de 3e](/ressources-gratuites/exercices-corriges/trigonometrie-3e/). Le "
    "cosinus sert aussi à calculer un produit scalaire : voir le [formulaire du produit scalaire](/ressources-gratuites/formulaires/produit-scalaire/) et les "
    "[exercices corrigés sur le produit scalaire](/ressources-gratuites/exercices-corriges/produit-scalaire-premiere/)."])
ok(tete_page.strip() == TETE, f"introduction de la page : « {tete_page.strip()[:3000]} »")
ok(all(egal(sp.cos(Fr(d_, 180) * PI) ** 2 + sp.sin(Fr(d_, 180) * PI) ** 2, 1) for d_ in (0, 30, 45, 60, 90)), "tableau des valeurs : cos² + sin² = 1")

# FAQ : chaque exemple recalculé
F_DEG, F_RAD = 105, Fr(7, 10)
F_REEL = Fr(-29, 3)
F_TOURS = F_REEL - reduit(F_REEL)
F_ASSOC = Fr(9, 10)
F_COS = Fr(28, 100)
F_SIN2 = 1 - F_COS ** 2
F_SIN = Fr(int(sp.sqrt(F_SIN2.numerator)), int(sp.sqrt(F_SIN2.denominator)))
ok(F_SIN ** 2 == F_SIN2 and F_TOURS.denominator == 1 and F_TOURS % 2 == 0 and (F_RAD * 180).denominator == 1, "FAQ : nombres exacts")
ok(egal(sp.cos(F_ASSOC * PI), -sp.cos((1 - F_ASSOC) * PI)), "FAQ : angle associé")
F_SOL = sorted(Fr(str(sp.nsimplify(z / PI))) for z in sp.solveset(sp.Eq(sp.cos(x), sp.sqrt(2) / 2), x, I_.Lopen(-PI, PI)))
ok(F_SOL == [Fr(-1, 4), Fr(1, 4)], f"FAQ : cos x = √2/2 donne {F_SOL}")
FAQ_ATTENDUE = [
    ["Comment convertir des degrés en radians ?",
     f"On multiplie par π/180, car un demi-tour mesure 180°, soit π radians. Par exemple, {F_DEG}° = {F_DEG}π/180 = {tpi_t(Fr(F_DEG, 180))} radian. Dans "
     f"l’autre sens, on multiplie par 180/π : {tpi_t(F_RAD)} radian = {F_RAD.numerator} × 180/{F_RAD.denominator} = {int(F_RAD * 180)}°."],
    ["Qu’est-ce que le cercle trigonométrique ?",
     "C’est le cercle de centre O et de rayon 1, orienté dans le sens inverse des aiguilles d’une montre. On y enroule la droite des réels à partir du point "
     "I(1 ; 0) : chaque réel x a un point image M, de coordonnées (cos x ; sin x). Comme le cercle mesure 2π, les réels x et x + 2π ont le même point image."],
    ["Comment trouver le réel de ]−π ; π] qui a le même point image ?",
     f"On ajoute ou on retire un nombre entier de tours, c’est-à-dire un multiple de 2π. Par exemple, {tpi_t(F_REEL)} = "
     f"−{int(-F_TOURS * F_REEL.denominator)}π/{F_REEL.denominator} + {tpi_t(reduit(F_REEL))} = {tpi_t(F_TOURS)} + {tpi_t(reduit(F_REEL))}, et "
     f"{tpi_t(F_TOURS)} correspond à {MOTS[int(-F_TOURS / 2)]} tours : le réel {tpi_t(F_REEL)} a le même point image que {tpi_t(reduit(F_REEL))}."],
    ["Quelles sont les formules des angles associés ?",
     "cos(−x) = cos x et sin(−x) = −sin x ; cos(π − x) = −cos x et sin(π − x) = sin x ; cos(π + x) = −cos x et sin(π + x) = −sin x ; cos(π/2 − x) = sin x "
     f"et sin(π/2 − x) = cos x. Par exemple, cos({tpi_t(F_ASSOC)}) = cos(π − {tpi_t(1 - F_ASSOC)}) = −cos({tpi_t(1 - F_ASSOC)}). Un schéma du cercle permet "
     "de les retrouver."],
    ["Comment résoudre une équation cos x = a ou sin x = a ?",
     "Si a est compris entre −1 et 1, on cherche un réel α tel que cos α = a, ou sin α = a. Les solutions de cos x = a sont α et −α, celles de sin x = a sont "
     f"α et π − α, à un nombre entier de tours près. Par exemple, dans ]−π ; π], cos x = √2/2 a pour solutions {tpi_t(F_SOL[1])} et {tpi_t(F_SOL[0])}. Si "
     "a > 1 ou a < −1, il n’y a aucune solution."],
    ["Comment calculer sin x quand on connaît cos x ?",
     f"On utilise la relation cos²x + sin²x = 1, puis le signe lu sur le cercle. Par exemple, si cos x = {dec_t(F_COS)}, alors sin²x = 1 − {dec_t(F_COS ** 2)} "
     f"= {dec_t(F_SIN2)}, donc sin x = {dec_t(F_SIN)} ou sin x = −{dec_t(F_SIN)}. Si de plus x ∈ [0 ; π], le point image est au-dessus de l’axe des "
     f"abscisses et sin x = {dec_t(F_SIN)}."],
]
ok(INFO["faq"] == FAQ_ATTENDUE, f"FAQ : {[r_ for r_, a_ in zip(INFO['faq'], FAQ_ATTENDUE) if r_ != a_][:1]}")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(Path(os.environ.get("TP_FIGURES", ICI / "figures"))))
try:
    import figures as FIG  # noqa: E402
except Exception as exc:     # le programme refuse de dessiner : la page ne peut pas être publiée
    ok(False, f"figures : le programme des figures refuse de dessiner ({type(exc).__name__} : {str(exc).splitlines()[0][:160] if str(exc) else ''})")
    fin_si_erreur()

ok(FIG.EX1_DEG == DEG1 and FIG.EX1_RAD == Fr(N2, D2) and FIG.EX1_ARC == (ARC, RAYON) and FIG.EX1_REELS == (REEL_M, REEL_N), "figures : données de l’exercice 1")
ok(FIG.EX2_SIN == K_SIN and FIG.EX2_COS == K_COS and FIG.EX2_D == (DA, DB) and FIG.EX2_SINX == SX, "figures : données de l’exercice 2")
ok(FIG.EX3_Q1 == SOL3K[1][0] and FIG.EX3_Q2 == SOL3K[2][0] and FIG.EX3_Q3 == (A33, Fr(1, 2)) and FIG.EX3_Q4 == SOL3K[4][0], "figures : données de l’exercice 3")
ok(FIG.EX4_H0 == H0 and FIG.EX4_R == RA and FIG.EX4_M == (M1, M2, MB) and FIG.EX4_SEUIL == SEUIL, "figures : données de l’exercice 4")
figs = INFO["figures"]
noms = [f["nom"] for f in figs]
src = Path(FIG.__file__).read_text(encoding="utf-8")
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == noms, "ordre des figures : formulaire.md ≠ figures.py")
ok(len(noms) == 22 and all(n_ in FIG.FIGURES for n_ in noms), "22 figures")
ok(sorted(FIG.TOUS) == sorted(noms[:-1]), "21 schémas relus (la carte à part)")
fin_si_erreur()
CODES = [FIG.FIGURES[nom] for nom in noms]
S_ = [FIG.TOUS[nom] for nom in noms[:-1]]
M_ = [s_.mesures for s_ in S_]
ENO = {0: 1, 5: 2, 10: 3, 15: 4}           # schéma de l’énoncé → exercice

# textes de chaque schéma, refaits depuis la page
S34 = [tpi(z) for z in SOL3K[4]]
TERMES = [(r"$\cos(-x)$", r"$\cos x$", "symétrie d’axe (Ox)"), (r"$\sin(\pi + x)$", r"$-\sin x$", "symétrie de centre O"),
          (r"$\cos(\pi - x)$", r"$-\cos x$", "symétrie d’axe (Oy)"), (r"$\sin\left(\dfrac{\pi}{2} - x\right)$", r"$\cos x$", "symétrie d’axe $y = x$")]
REDUIT_B = r"$B(x) = \cos x - \sin x - \cos x + \cos x = \cos x - \sin x$"
TEXTES = [
    ["$O$", "$I$", "$-1$", "$1$", "$2$", "droite des réels", "image de $1$", "image de $2$"],
    [r"$0^\circ$", r"$180^\circ = \pi$", f"${DEG1}^\\circ$", f"$= {tpi(RAD1)}$ rad", r"$0^\circ$", r"$180^\circ = \pi$", f"${tpi(Fr(N2, D2))}$ rad",
     f"$= {dec(DEG2)}^\\circ$"],
    ["$O$", r"$\alpha$", f"${RAYON}$ cm", f"${ARC}$ cm", f"$\\alpha = \\dfrac{{{ARC}}}{{{RAYON}}} = {dec(ALPHA)}$ rad $\\approx {dv(ALPHA * 180 / sp.pi, 1)}^\\circ$"],
    ["$O$", "$I$", "$M$", "$N$", f"${tpi(KM)}$", f"${tpi(KN)}$",
     f"${tpi(REEL_M)} = {tpi(TM)} {'-' if KM < 0 else '+'} {tpi(abs(KM))}$ : {MOTS[int(TM / 2)]} tours, puis ${tpi(KM)}$",
     f"${tpi(REEL_N)} = {tpi(TN)} {'-' if KN < 0 else '+'} {tpi(abs(KN))}$ : {MOTS[int(-TN / 2)]} tours en arrière, puis ${tpi(KN)}$"],
    ["$O$", "$M$", "$N$", f"${tex(COS_M)}$", f"${tex(SIN_M)}$", f"${tex(COS_N)}$", f"${tex(SIN_N)}$"],
    ["$O$", "$x$", "$-x$", r"$\pi - x$", r"$\pi + x$", "$x$"],
    ["$O$", "$P$", "$Q$", f"${tex(V_SIN)}$", f"${tex(V_COS)}$", f"$P$ : point image de ${tpi(K_SIN)}$",
     f"$Q$ : point image de ${tpi(K_COS)} = {tpi(T_COS)} {'-' if KC < 0 else '+'} {tpi(abs(KC))}$"],
    ["$O$", "$y = x$", f"${tpi(DA)}$", f"${tpi(DB)}$", f"$\\cos{tpi(DA)}$", f"$\\sin{tpi(DB)}$"],
    [t_ for terme in TERMES for t_ in terme] + [REDUIT_B],
    ["$O$", "$x$", f"${frq(SX)}$", f"$\\cos x = {frq(CX)}$", "$1$", "point image de $x$"],
    [r"$\alpha$", r"$-\alpha$", "$a$", r"$\cos x = a$", r"$\alpha$", r"$\pi - \alpha$", "$a$", r"$\sin x = a$"],
    ["$O$", f"${S31[0]}$", f"${S31[1]}$", f"${V31}$"],
    ["$O$", f"${S32[0]}$", f"${S32[1]}$", f"${V32}$", "$0$"],
    ["$O$", f"${S33[2]}$", f"${S33[0]}$", f"${S33[1]}$", f"${V33}$", f"$\\cos x = {V33}$ : deux points", "$\\sin x = 1$ : un seul point"],
    [f"${tpi(k_)}$" for k_ in range(5)] + [r"$\big[$", r"$\big[$"] + [f"${z}$" for z in S34] + [r"$+\,2\pi$", r"$+\,2\pi$", "premier tour", "second tour"],
    ["$A$", "$O$", f"${dec(RA)}$ m", f"${dec(H0)}$ m", "sol"],
    ["$3$", "$6$", "$9$", f"${tpi(ANG1)}$", f"arc $\\approx {dv(ARC1, 2)}$ m",
     f"en ${M1}$ minutes : ${M1} \\times \\dfrac{{\\pi}}{{30}} = {tpi(ANG1)}$ rad $= {M1 * 6}^\\circ$"],
    ["$O$", f"${M2}$ min", "$A$", f"${tpi(theta(M2))}$", f"${dec(RA / 2)}\\sqrt{{3}}$", f"$-{dec(RA / 2)}$"],
    [f"${dv(H_(M2), 1)}$ m", f"${HH}$ h ${M2}$", f"${dec(Fr(str(sp.nsimplify(H_(MB)))))}$ m", f"${HH}$ h ${MB}$", "$O$", "sol"],
    [f"${dec(SEUIL)}$ m", f"${M_SOL[0]}$ min", f"${M_SOL[1]}$ min", "$O$",
     f"$\\theta = {tpi(theta(M_SOL[0]))}$ : $m = {M_SOL[0]}$ ; $\\theta = {tpi(reduit(theta(M_SOL[1])))} - 2\\pi = {tpi(theta(M_SOL[1]))}$ : $m = {M_SOL[1]}$"],
    ["$O$", f"${dec(SEUIL)}$ m", f"${tpi(Fr(DUREE_MIN, 30))}$ rad", f"${DUREE_MIN}$ min",
     f"de $m = {M_SOL[1]}$ à $60$, puis de $0$ à ${M_SOL[0]}$ : ${DUREE_MIN}$ minutes"],
]
ok(len(TEXTES) == 21, "21 listes de textes")
for i, attendu in enumerate(TEXTES):
    ok(S_[i].textes == attendu, f"figure {noms[i]} : textes {S_[i].textes} au lieu de {attendu}")
    ok(not any(re.search(r"\d\.\d", t_) for t_ in S_[i].textes), f"figure {noms[i]} : virgule décimale")
ok(egal(H_(M2), sp.Rational(str(dv(H_(M2), 1)).replace("{,}", "."))), "Ex4 Q3 : 3,1 m exact")

# Ex2 Q3 : chaque terme, sa transformation et la symétrie qui la justifie
SYM = {"symétrie d’axe (Ox)": lambda c_, s_: (c_, -s_), "symétrie de centre O": lambda c_, s_: (-c_, -s_), "symétrie d’axe (Oy)": lambda c_, s_: (-c_, s_),
       "symétrie d’axe $y = x$": lambda c_, s_: (s_, c_)}
ok([(t_, i_) for t_, i_, _, _ in FIG.TERMES_B] == [(t_, i_) for t_, i_, _ in TERMES] and M_[8]["termes"] == [(t_, i_) for t_, i_, _ in TERMES], "Ex2 Q3 : termes du schéma")
somme_ = 0
for terme, image, sym in TERMES:
    f_ = re.fullmatch(r"\$\\(cos|sin)(.*)\$", terme)
    arg = vers_sympy(f_.group(2), 0, 0)
    e_t, e_i = vers_sympy(terme.strip("$"), 0, 0), vers_sympy(image.strip("$"), 0, 0)
    ok(sp.simplify(e_t - e_i) == 0, f"Ex2 Q3 : {terme} = {image}")
    c_, s_ = SYM[sym](sp.cos(x), sp.sin(x))
    ok(sp.simplify(c_ - sp.cos(arg)) == 0 and sp.simplify(s_ - sp.sin(arg)) == 0, f"Ex2 Q3 : {sym} envoie x sur {arg}")
    somme_ += e_t
ok(sp.simplify(somme_ - B_EXPR) == 0, "Ex2 Q3 : les quatre termes font B(x)")
g_, d_ = REDUIT_B.strip("$").split(" = ", 1)[1].rsplit(" = ", 1)
ok(sp.simplify(vers_sympy(g_, 0, 0) - B_EXPR) == 0 and sp.simplify(vers_sympy(d_, 0, 0) - B_EXPR) == 0, "Ex2 Q3 : réduction du schéma")

# points du cercle : à leur angle exact, sur leur cercle
A_GEN, X_GEN = FIG.A_GEN, FIG.X_GEN
ok(0.2 < X_GEN < PI / 4 - 0.1 and 0.2 < A_GEN < 0.6 and abs(X_GEN - math.pi / 6) > 0.05 and abs(A_GEN - 0.5) > 0.04,
   "schémas de méthode : x et a quelconques (pas une valeur remarquable)")
POINTS = {
    0: {"image_1": 1, "image_2": 2},
    3: {"M": KM * PI, "N": KN * PI}, 4: {"M": KM * PI, "N": KN * PI},
    5: {"x": X_GEN, "-x": -X_GEN, "pi-x": PI - X_GEN, "pi+x": PI + X_GEN},
    6: {"P": K_SIN * PI, "Q": KC * PI}, 7: {"A": DA * PI, "B": DB * PI}, 9: {"P": X24},
    10: {"alpha_c": sp.acos(A_GEN), "-alpha_c": -sp.acos(A_GEN), "alpha_s": sp.asin(A_GEN), "pi-alpha_s": PI - sp.asin(A_GEN)},
    11: {"S1": SOL3K[1][0] * PI, "S2": SOL3K[1][1] * PI}, 12: {"S1": SOL3K[2][0] * PI, "S2": SOL3K[2][1] * PI},
    13: {"S1": A33 * PI, "S2": -A33 * PI, "S3": PI / 2},
    14: {f"x_{z}": z * PI for z in SOL3K[4]},
    17: {"A": theta(M2) * PI},
    19: {"m10": reduit(theta(M_SOL[0])) * PI, "m50": reduit(theta(M_SOL[1])) * PI},
    20: {"m10": sp.asin(sp.Rational(SIN4.numerator, SIN4.denominator)), "m50": PI - sp.asin(sp.Rational(SIN4.numerator, SIN4.denominator))},
}
for i in range(21):
    pts_ = {cle: (a_, px, py, c_) for cle, a_, px, py, c_ in M_[i]["points"]}
    ok(len(pts_) == len(M_[i]["points"]) and set(pts_) == set(POINTS.get(i, {})), f"figure {noms[i]} : points {sorted(pts_)}")
    for cle, attendu in POINTS.get(i, {}).items():
        if cle not in pts_:
            continue
        a_, px, py, c_ = pts_[cle]
        ok(abs(a_ - float(attendu)) < 1e-9, f"figure {noms[i]} : point {cle} à l’angle {a_:.4f} au lieu de {float(attendu):.4f}")
        if c_ is not None:
            ok(abs(px - (c_[0] + c_[2] * math.cos(a_))) < 1e-9 and abs(py - (c_[1] + c_[2] * math.sin(a_))) < 1e-9, f"figure {noms[i]} : point {cle} hors du cercle")
for z in SOL3K[4]:
    p_ = [p for p in M_[14]["points"] if p[0] == f"x_{z}"]
    ok(len(p_) == 1 and abs(p_[0][2] - float(z) * 2.0) < 1e-9 and p_[0][3] == 0.0, f"figure {noms[14]} : solution {z}π à sa place (π = 2 cm)")

# arcs : de l’angle de départ à l’angle d’arrivée, sur le bon cercle
ARCS = {0: [("enroule_1", 0, 1), ("enroule_2", 1, 2)], 1: [(f"angle_${DEG1}^\\circ$", 0, DEG1 * PI / 180), (f"angle_${tpi(Fr(N2, D2))}$ rad", 0, Fr(N2, D2) * PI)],
        2: [("arc_6cm", 0, ALPHA)], 3: [("arc_M", 0, KM * PI), ("arc_N", 0, KN * PI)], 16: [("arc_25", PI / 2, theta(M1) * PI)],
        20: [("au_dessus", sp.asin(sp.Rational(1, 2)), PI - sp.asin(sp.Rational(1, 2)))]}
for i in range(21):
    lus_ = [(cle, a0, a1) for cle, a0, a1, _, _ in M_[i]["arcs"] if cle != "tour_20"]
    att_ = ARCS.get(i, [])
    ok([c_ for c_, _, _ in lus_] == [c_ for c_, _, _ in att_] and all(abs(a0 - float(b0)) < 1e-9 and abs(a1 - float(b1)) < 1e-9 for (_, a0, a1), (_, b0, b1) in zip(lus_, att_)),
       f"figure {noms[i]} : arcs {lus_}")
ok(float(sp.asin(sp.Rational(SIN4.numerator, SIN4.denominator))) == float(sp.asin(sp.Rational(1, 2))), "Ex4 Q5 : arc au-dessus de la droite d’ordonnée 1/2")
ok(abs((M_[20]["arc"][1] - M_[20]["arc"][0]) * 30 / math.pi - DUREE_MIN) < 1e-9, "Ex4 Q5 : l’arc vert dure 20 minutes")
ok(all(abs(r_ - M_[0]["cercles"][0][2]) < 1e-12 for _, _, _, r_, _ in M_[0]["arcs"]), "énoncé de l’exercice 1 : arcs sur le cercle")
t20 = [a for a in M_[17]["arcs"] if a[0] == "tour_20"]
ok(len(t20) == 1 and abs(t20[0][1] - math.pi / 2) < 1e-9 and float(theta(M2) * PI) < t20[0][2] < float(theta(M2) * PI) + 0.25,
   f"figure {noms[17]} : flèche des 20 minutes de π/2 jusqu’à A, dans le sens des aiguilles")

# droites d’abscisse ou d’ordonnée donnée
DROITES = {10: [("v_a", "v", A_GEN), ("h_a", "h", A_GEN)], 11: [("h", "h", sp.sin(SOL3K[1][0] * PI))], 12: [("v", "v", sp.cos(SOL3K[2][0] * PI))],
           13: [("v", "v", sp.cos(A33 * PI)), ("h", "h", 1)], 19: [("h", "h", SIN4)], 20: [("h", "h", SIN4)]}
for i in range(21):
    lus_ = [(cle, sens, v_) for cle, sens, v_, _, _ in M_[i]["droites"]]
    att_ = DROITES.get(i, [])
    ok([(c_, s_) for c_, s_, _ in lus_] == [(c_, s_) for c_, s_, _ in att_] and all(abs(v_ - float(w_)) < 1e-9 for (_, _, v_), (_, _, w_) in zip(lus_, att_)),
       f"figure {noms[i]} : droites {lus_}")
    for cle, sens, v_, xy_, c_ in M_[i]["droites"]:
        ok(abs(xy_ - ((c_[0] if sens == "v" else c_[1]) + v_ * c_[2])) < 1e-9, f"figure {noms[i]} : droite {cle} mal placée")
S_SIN, S_COS = sp.symbols("S_SIN S_COS")
for q_, f_, droite_ in ((1, sp.sin, (11, "h")), (2, sp.cos, (12, "v"))):
    eq_ = (vers_sympy(EQ3[q_][0], 3, 0) - vers_sympy(EQ3[q_][1], 3, 0)).subs(f_(x), S_SIN)
    v_ = sp.solve(eq_, S_SIN)
    lu_ = [v__ for c__, s__, v__, _, _ in M_[droite_[0]]["droites"] if s__ == droite_[1]]
    ok(len(v_) == 1 and len(lu_) == 1 and abs(lu_[0] - float(v_[0])) < 1e-12, f"Ex3 Q{q_} : la droite du schéma est à {lu_}, l’équation donne {v_}")
eq_ = vers_sympy(EQ3[3][0], 3, 0)
ok(sp.simplify(eq_ - (2 * sp.cos(x) + 1) * (sp.sin(x) - 1)) == 0 and all(abs(a__ - b__) < 1e-12 for a__, b__ in zip(sorted(v__ for _, _, v__, _, _ in M_[13]["droites"]), (-0.5, 1.0))) and len(M_[13]["droites"]) == 2,
   "Ex3 Q3 : droites cos x = −1/2 et sin x = 1")

# étiquettes : près de leur point, ou à son abscisse / son ordonnée
def noeuds_de(i, texte):
    return [(nx, ny) for nx, ny, t_ in M_[i]["noeuds"] if t_ == texte]


PROCHE = {3: [("$M$", "M"), ("$N$", "N")], 4: [("$M$", "M"), ("$N$", "N")],
          5: [("$x$", "x"), ("$-x$", "-x"), (r"$\pi - x$", "pi-x"), (r"$\pi + x$", "pi+x")], 6: [("$P$", "P"), ("$Q$", "Q")],
          7: [(f"${tpi(DA)}$", "A"), (f"${tpi(DB)}$", "B")],
          10: [(r"$\alpha$", "alpha_c"), (r"$-\alpha$", "-alpha_c"), (r"$\alpha$", "alpha_s"), (r"$\pi - \alpha$", "pi-alpha_s")],
          11: [(f"${S31[0]}$", "S1"), (f"${S31[1]}$", "S2")], 12: [(f"${S32[0]}$", "S1"), (f"${S32[1]}$", "S2")],
          13: [(f"${S33[2]}$", "S1"), (f"${S33[0]}$", "S2"), (f"${S33[1]}$", "S3")], 17: [("$A$", "A")],
          19: [(f"${M_SOL[0]}$ min", "m10"), (f"${M_SOL[1]}$ min", "m50")]}
for i, liste in PROCHE.items():
    pts_ = {cle: (px, py) for cle, _, px, py, _ in M_[i]["points"]}
    for texte, cle in liste:
        bons = [(nx, ny) for nx, ny in noeuds_de(i, texte)
                if cle in pts_ and math.dist((nx, ny), pts_[cle]) < 0.75 and min(pts_, key=lambda c_: math.dist((nx, ny), pts_[c_])) == cle]
        ok(len(bons) >= 1, f"figure {noms[i]} : étiquette {texte} loin du point {cle}")
ALIGNE = {4: [(f"${tex(COS_M)}$", 0, "M"), (f"${tex(SIN_M)}$", 1, "M"), (f"${tex(COS_N)}$", 0, "N"), (f"${tex(SIN_N)}$", 1, "N")],
          6: [(f"${tex(V_SIN)}$", 1, "P"), (f"${tex(V_COS)}$", 0, "Q")], 11: [(f"${V31}$", 1, "S1")], 12: [(f"${V32}$", 0, "S1")],
          13: [(f"${V33}$", 0, "S1")], 17: [(f"${dec(RA / 2)}\\sqrt{{3}}$", 0, "A"), (f"$-{dec(RA / 2)}$", 1, "A")]}
for i, liste in ALIGNE.items():
    pts_ = {cle: (px, py) for cle, _, px, py, _ in M_[i]["points"]}
    for texte, axe, cle in liste:
        nd_ = noeuds_de(i, texte)
        ok(len(nd_) == 1 and cle in pts_ and abs(nd_[0][axe] - pts_[cle][axe]) < 0.15 and abs(nd_[0][1 - axe]) < 0.15,
           f"figure {noms[i]} : {texte} n’est pas sur l’axe, en face du point {cle}")
# demi-longueurs écrites au milieu des segments (Ex2 Q2 et Q4)
R7, R9 = M_[7]["cercles"][0][2], M_[9]["cercles"][0][2]
ok(abs(M_[7]["longueurs"][0] - float(sp.cos(DA * PI))) < 1e-9 and abs(M_[7]["longueurs"][1] - float(sp.sin(DB * PI))) < 1e-9
   and abs(M_[7]["longueurs"][0] - M_[7]["longueurs"][1]) < 1e-12, "Ex2 Q2 : cos(π/7) et sin(5π/14) de même longueur")
nc_, ns_ = noeuds_de(7, f"$\\cos{tpi(DA)}$"), noeuds_de(7, f"$\\sin{tpi(DB)}$")
ok(len(nc_) == len(ns_) == 1 and abs(nc_[0][0] - R7 * M_[7]["longueurs"][0] / 2) < 1e-6 and abs(ns_[0][1] - R7 * M_[7]["longueurs"][1] / 2) < 1e-6,
   "Ex2 Q2 : noms au milieu des segments")
ok(abs(M_[9]["triangle"][0] - float(CX)) < 1e-9 and abs(M_[9]["triangle"][1] - float(SX)) < 1e-9, "Ex2 Q4 : triangle de côtés 15/17 et 8/17")
n8_, n15_ = noeuds_de(9, f"${frq(SX)}$"), noeuds_de(9, f"$\\cos x = {frq(CX)}$")
ok(len(n8_) == len(n15_) == 1 and abs(n8_[0][1] - R9 * float(SX) / 2) < 1e-6 and abs(n15_[0][0] - R9 * float(CX) / 2) < 1e-6
   and n8_[0][0] > R9 * float(CX) and n15_[0][1] < 0, "Ex2 Q4 : longueurs écrites le long des côtés")

# données mesurées dans les schémas
ok(M_[0]["graduations"] == [-1, 0, 1, 2], "énoncé de l’exercice 1 : graduations")
ok([(round(a_, 12), b_) for a_, b_ in ((float(DEG1 * PI / 180), M_[1]["angles"][0][1]), (float(Fr(N2, D2) * PI), M_[1]["angles"][1][1]))]
   == [(round(b_, 12), b_) for _, b_ in M_[1]["angles"]] and M_[1]["angles"][0][0] == DEG1 and M_[1]["angles"][1][0] == Fr(N2, D2), "Ex1 Q1 : angles dessinés")
ech_, R2_, al_ = M_[2]["echelle"]
ok(abs(R2_ - RAYON * ech_) < 1e-12 and abs(al_ - float(ALPHA)) < 1e-12, "Ex1 Q2 : rayon à l’échelle et angle de 1,5 rad")
ok(M_[3]["tours"] == [(REEL_M, TM, KM), (REEL_N, TN, KN)], "Ex1 Q3 : tours retirés")
ok(all(abs(a_ - float(b_)) < 1e-12 for (_, *ab), bb in zip(M_[4]["coordonnees"], ((COS_M, SIN_M), (COS_N, SIN_N))) for a_, b_ in zip(ab, bb)),
   "Ex1 Q4 : coordonnées")
ok(M_[6]["valeurs"][0][:2] == ("P", "sin") and M_[6]["valeurs"][1][:2] == ("Q", "cos") and abs(M_[6]["valeurs"][0][2] - float(V_SIN)) < 1e-12
   and abs(M_[6]["valeurs"][1][2] - float(V_COS)) < 1e-12, "Ex2 Q1 : valeurs lues")
k_, h0_, r_, Rd_ = M_[15]["horloge"]
ok(abs(h0_ - float(H0) * k_) < 1e-12 and abs(r_ - float(RA) * k_) < 1e-12 and r_ < 0.9 * Rd_ and h0_ - Rd_ > 2 * Rd_, "énoncé de l’horloge : à l’échelle")
ok(M_[16]["horloge"][0] == M1 and abs(M_[16]["horloge"][1] - math.pi / 2) < 1e-12 and abs(M_[16]["horloge"][2] - float(theta(M1) * PI)) < 1e-12
   and abs(M_[16]["horloge"][1] - M_[16]["horloge"][2] - float(ANG1 * PI)) < 1e-12, "Ex4 Q1 : l’aiguille tourne de 5π/6 dans le sens des aiguilles")
ok(M_[17]["horloge"][0] == M2 and abs(M_[17]["horloge"][2] - float(RA * sp.cos(theta(M2) * PI))) < 1e-12
   and abs(M_[17]["horloge"][3] - float(RA * sp.sin(theta(M2) * PI))) < 1e-12, "Ex4 Q2 : coordonnées de A")
ok([m__ for m__, _, _, _ in M_[18]["hauteurs"]] == [M2, MB] and all(abs(a_ - float(theta(m__) * PI)) < 1e-12 and abs(y_ - float(H_(m__))) < 1e-9
                                                                 and abs(h_ - float(H_(m__))) < 1e-12 for m__, a_, y_, h_ in M_[18]["hauteurs"]),
   "Ex4 Q3 : hauteurs dessinées à l’échelle")
ok(abs(M_[18]["echelle"][1] - float(H0) * M_[18]["echelle"][0]) < 1e-12, "Ex4 Q3 : centre à 3,5 m")
ok(abs(M_[19]["seuil"][0] - float(SIN4)) < 1e-12 and abs(M_[20]["arc"][0] - math.asin(float(SIN4))) < 1e-12, "Ex4 Q4 et Q5 : droite des 3,9 m")

# énoncés : les schémas ne donnent aucune réponse
INTERDITS = {0: [tpi(RAD1), dec(DEG2), dec(ALPHA), tpi(KM), tpi(KN), "$M$", "$N$", tex(SIN_M), tex(COS_N)],
             5: [tex(V_SIN), tex(V_COS), frq(CX), "\\cos x - \\sin x", "$D", "$1$"],
             10: S31 + S32 + S33 + S34 + [V31, V32, V33, "\\pi}", "\\sqrt"],
             15: [tpi(ANG1), dv(ARC1, 2), tpi(theta(M2)), dec(RA / 2), dv(H_(M2), 1), "min", "\\theta", f"${M_SOL[0]}$", f"${M_SOL[1]}$", "20"]}
for i, interdits in INTERDITS.items():
    for z in interdits:
        ok(not any(z in t_ for t_ in S_[i].textes), f"énoncé de l’exercice {ENO[i]} : le schéma donne une réponse ({z})")
ok(not M_[5]["arcs"] and not M_[10]["arcs"] and not M_[15].get("hauteurs"), "énoncés : pas de réponse dessinée")


def quart(k):
    c_, s_ = sp.cos(k * PI), sp.sin(k * PI)
    return f"en {'haut' if s_ > 0 else 'bas'} à {'droite' if c_ > 0 else 'gauche'}"


S3T = {q_: [tpi_t(z) for z in SOL3K[q_]] for q_ in SOL3K}
ALTS = [
    "Cercle trigonométrique de centre O et de rayon 1, avec la droite des réels tangente au point I(1 ; 0) : en l’enroulant dans le sens direct, les réels 1 "
    "et 2 viennent se placer sur le cercle, au bout d’arcs de longueur 1 et 2 depuis I",
    f"Deux demi-cercles : un angle de {DEG1}°, soit {tpi_t(RAD1)} radian, et un angle de {tpi_t(Fr(N2, D2))} radian, soit {dec_t(DEG2)}°, comparés au "
    "demi-tour de 180°, soit π radians",
    f"Cercle de rayon {RAYON} cm et arc de {ARC} cm en vert, intercepté par un angle au centre α = {ARC}/{RAYON} = {dec_t(ALPHA)} radian, environ "
    f"{dv_t(ALPHA * 180 / sp.pi, 1)}°, un peu moins qu’un angle droit",
    f"Cercle trigonométrique : {tpi_t(REEL_M)} = {tpi_t(TM)} − {tpi_t(-KM)} a le même point image M que {tpi_t(KM)}, {quart(KM)}, et {tpi_t(REEL_N)} = "
    f"{tpi_t(TN)} + {tpi_t(KN)} le même point image N que {tpi_t(KN)}, {quart(KN)}",
    f"Points M et N du cercle trigonométrique avec leurs projections sur les axes : M({tex_t(COS_M)} ; {tex_t(SIN_M)}) et N({tex_t(COS_N)} ; {tex_t(SIN_N)})",
    "Cercle trigonométrique avec les points images de x, −x, π − x et π + x : ils forment un rectangle, symétrique par rapport aux deux axes et au centre O",
    f"Cercle trigonométrique : le point image P de {tpi_t(K_SIN)} a pour ordonnée {tex_t(V_SIN)}, et le point image Q de {tpi_t(K_COS)}, le même que celui "
    f"de {tpi_t(KC)}, a pour abscisse {tex_t(V_COS)}",
    f"Points images de {tpi_t(DA)} et de {tpi_t(DB)}, symétriques par rapport à la droite y = x : l’ordonnée du second, sin({tpi_t(DB)}), est égale à "
    f"l’abscisse du premier, cos({tpi_t(DA)})",
    "Les quatre termes de B(x) transformés par les angles associés : cos(−x) = cos x, sin(π + x) = −sin x, cos(π − x) = −cos x et sin(π/2 − x) = cos x, dont "
    "la somme vaut cos x − sin x",
    f"Point image de x dans le quart en haut à gauche du cercle trigonométrique, avec un triangle rectangle de côtés {frac_t(-CX)} et {frac_t(SX)} et "
    f"d’hypoténuse 1 : sin x = {frac_t(SX)} et cos x = {frac_t(CX)}",
    "Deux cercles trigonométriques : à gauche, la droite verticale d’abscisse a coupe le cercle en deux points symétriques par rapport à l’axe des "
    "abscisses ; à droite, la droite horizontale d’ordonnée a coupe le cercle en deux points symétriques par rapport à l’axe des ordonnées",
    f"La droite horizontale d’ordonnée {tex_t(sp.sin(SOL3K[1][0] * PI))} coupe le cercle trigonométrique aux points images de {S3T[1][0]} et de {S3T[1][1]}",
    f"La droite verticale d’abscisse {tex_t(sp.cos(SOL3K[2][0] * PI))} coupe le cercle trigonométrique aux points images de {S3T[2][0]} et de {S3T[2][1]}, "
    "quand on parcourt le cercle de 0 à 2π",
    f"Sur le cercle trigonométrique, la droite verticale d’abscisse {tex_t(sp.cos(A33 * PI))} donne les points images de {tpi_t(A33)} et de {tpi_t(-A33)}, "
    "et la droite horizontale d’ordonnée 1 touche le cercle au seul point image de π/2",
    f"Droite des réels de 0 à 4π, graduée tous les π/3 : les solutions {S3T[4][0]} et {S3T[4][1]} sur le premier tour, puis {S3T[4][2]} et {S3T[4][3]} sur "
    "le second, en ajoutant 2π",
    f"Horloge de gare sur un poteau : le centre O du cadran est à {dec_t(H0)} m du sol, la grande aiguille mesure {dec_t(RA)} m et pointe vers le haut à "
    "l’heure pile ; elle tourne dans le sens des aiguilles d’une montre",
    f"Cadran de l’horloge : en {M1} minutes, la grande aiguille balaie un angle de {tpi_t(ANG1)} radian, soit {M1 * 6}°, et son extrémité parcourt un arc "
    f"de {tpi_t(RA * ANG1)} ≈ {dv_t(ARC1, 2)} m",
    f"Repère d’origine O : à {M2} minutes, θ = {tpi_t(theta(M2))} et l’extrémité de l’aiguille est au point A({dec_t(RA / 2)}√3 ; −{dec_t(RA / 2)}), avec "
    "ses projections sur les axes",
    f"Deux positions de l’aiguille au-dessus du sol : à {HH} h {M2}, son extrémité est à {dv_t(H_(M2), 1)} m du sol, "
    f"{dv_t(sp.Rational(str(H0)) - H_(M2), 1)} m sous le centre ; à {HH} h {MB}, l’aiguille est horizontale et son extrémité est à {dv_t(H_(MB), 1)} m",
    f"La droite horizontale à {dec_t(SEUIL)} m du sol, {dec_t(SEUIL - H0)} m au-dessus de O, coupe le cercle décrit par l’extrémité de l’aiguille aux "
    f"positions de {M_SOL[0]} minutes, θ = {tpi_t(theta(M_SOL[0]))}, et de {M_SOL[1]} minutes, θ = {tpi_t(theta(M_SOL[1]))}",
    f"Arc du cadran situé au-dessus de la droite des {dec_t(SEUIL)} m, en vert : il va de {M_SOL[1]} à {M_SOL[0]} minutes en passant par le haut, mesure "
    f"{tpi_t(Fr(DUREE_MIN, 30))} radian et dure {DUREE_MIN} minutes",
    "Aperçu : exercices corrigés de trigonométrie en Première, avec le cercle trigonométrique, un point image et ses coordonnées cos x et sin x",
]
ok(len(figs) == len(ALTS), "textes des images : 22 attendus")
for f_, attendu in zip(figs, ALTS):
    ok(f_["alt"] == attendu, f"texte de l’image {f_['nom']} : « {f_['alt']} » au lieu de « {attendu} »")
ok(sp.Rational(str(H0)) - H_(MB) == 0 and egal(sp.sin(theta(MB) * PI), 0), "Ex4 Q3 : aiguille horizontale à 10 h 45")

# ---------------------------------------------------------------- 3 bis. Le dessin lui-même, relu dans le code TikZ
NUM = r"(-?\d+(?:\.\d+)?)"
STYLE = r"\\draw\[((?:[^\[\]]|\[[^\]]*\])+)\]"     # style, flèches Stealth[…] comprises
TOL = 6e-4


def tikz_noeuds(i):
    motif = r"^\\node\[anchor=([^,\]]+), text=([^,\]]+), font=(.*?), inner sep=1\.3pt[^\]]*\] at \(" + NUM + "," + NUM + r"\) \{(.*)\};$"
    return [(float(a_), float(b_), t_) for _, _, _, a_, b_, t_ in re.findall(motif, CODES[i], re.M)]


def tikz_ronds(i):
    return [(c_, float(a_), float(b_), r_) for c_, a_, b_, r_ in re.findall(r"\\fill\[([^\]]+)\] \(" + NUM + "," + NUM + r"\) circle \((2\.4|2\.6)pt\);", CODES[i])]


def tikz_cercles(i):
    return [(float(a_), float(b_), float(r_)) for _, a_, b_, r_ in re.findall(r"\\draw\[([^\]]+)\] \(" + NUM + "," + NUM + r"\) circle \(" + NUM + r"\);", CODES[i])]


def tikz_arcs(i):
    motif = STYLE + r" \(" + NUM + "," + NUM + r"\) arc\[start angle=" + NUM + ", end angle=" + NUM + ", radius=" + NUM + r"\];"
    return [(st, *map(float, v_)) for st, *v_ in re.findall(motif, CODES[i])]


def tikz_segments(i):
    motif = STYLE + r" \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);"
    return [(st, *map(float, v_)) for st, *v_ in re.findall(motif, CODES[i])]


pres = lambda a_, b_, tol=TOL: abs(a_ - b_) <= tol
for i in range(21):
    nd_ = tikz_noeuds(i)
    ok(len(nd_) == len(M_[i]["noeuds"]) and all(t1 == t2 and pres(x1, x2) and pres(y1, y2) for (x1, y1, t1), (x2, y2, t2) in zip(nd_, M_[i]["noeuds"])),
       f"figure {noms[i]} : étiquettes du dessin ≠ étiquettes relues")
    ok(CODES[i].count("\\node[") == len(nd_), f"figure {noms[i]} : étiquette illisible")
    ronds = tikz_ronds(i)
    attendus = [(px, py) for _, _, px, py, _ in M_[i]["points"]]
    if i == 18:                                  # extrémités des deux aiguilles
        attendus += [(0.0 + float(RA) * M_[18]["echelle"][0] * math.cos(a_), M_[18]["echelle"][0] * y_) for _, a_, y_, _ in M_[18]["hauteurs"]]
    ok(len(ronds) == len(attendus) and all(any(pres(px, a_) and pres(py, b_) for _, a_, b_, _ in ronds) for px, py in attendus),
       f"figure {noms[i]} : points dessinés {[(a_, b_) for _, a_, b_, _ in ronds]} au lieu de {attendus}")
    cer_ = tikz_cercles(i)
    ok(all(any(pres(cx, a_) and pres(cy, b_) and pres(R, r_) for a_, b_, r_ in cer_) for cx, cy, R in M_[i]["cercles"]), f"figure {noms[i]} : cercle mal dessiné")
    arcs_ = tikz_arcs(i)
    for cle, a0, a1, r, (cx, cy) in M_[i]["arcs"]:
        ok(any(pres(x0, cx + r * math.cos(a0)) and pres(y0, cy + r * math.sin(a0)) and pres(d0, math.degrees(a0), 2e-3) and pres(d1, math.degrees(a1), 2e-3)
               and pres(rr, r) for _, x0, y0, d0, d1, rr in arcs_), f"figure {noms[i]} : arc {cle} mal dessiné")
    seg_ = tikz_segments(i)
    for cle, sens, v_, xy_, (cx, cy, R) in M_[i]["droites"]:
        ok(any(pres(x1, x2) and pres(x1, xy_) and y1 < cy - R * math.sqrt(1 - v_ * v_) - 0.1 + 1e-9 and y2 > cy + R * math.sqrt(1 - v_ * v_) + 0.1 - 1e-9
               for _, x1, y1, x2, y2 in seg_) if sens == "v" else
           any(pres(y1, y2) and pres(y1, xy_) and x1 <= cx - R * math.sqrt(max(0, 1 - v_ * v_)) - 1e-9 + 1e-3 and x2 >= cx + R * math.sqrt(max(0, 1 - v_ * v_)) - 1e-3
               for _, x1, y1, x2, y2 in seg_), f"figure {noms[i]} : droite {cle} mal dessinée")
# énoncé de l’exercice 1 : la droite des réels, tangente en I, s’enroule sans glisser
R0 = M_[0]["cercles"][0][2]
seg0 = tikz_segments(0)
ok(any(pres(x1, R0) and pres(x2, R0) and y1 < -R0 and y2 > 2 * R0 for st, x1, y1, x2, y2 in seg0 if "Stealth" in st), "énoncé Ex1 : droite des réels tangente en I")
for k0, k1, coul in ((0, 1, FIG.VERT), (1, 2, FIG.ORANGE)):
    ok(any(st.startswith(coul) and pres(x1, R0) and pres(x2, R0) and pres(y1, k0 * R0) and pres(y2, k1 * R0) for st, x1, y1, x2, y2 in seg0),
       f"énoncé Ex1 : segment [{k0} ; {k1}] de la droite")
    ok(any(st.startswith(coul) and pres(d0, math.degrees(k0), 2e-3) and pres(d1, math.degrees(k1), 2e-3) and pres(rr, R0) for st, _, _, d0, d1, rr in tikz_arcs(0)),
       f"énoncé Ex1 : arc de longueur 1 de {k0} à {k1}, même couleur que le segment")
for k_ in (-1, 0, 1, 2):
    ok(any(pres(y1, k_ * R0) and pres(y2, k_ * R0) and pres(x1, R0 - 0.08) and pres(x2, R0 + 0.08) for _, x1, y1, x2, y2 in seg0), f"énoncé Ex1 : graduation {k_}")
    ok(k_ == 0 or any(t_ == f"${k_}$" and pres(ny, k_ * R0) and nx > R0 for nx, ny, t_ in tikz_noeuds(0)), f"énoncé Ex1 : nombre {k_} à sa graduation")
# Ex1 Q1 : les angles dessinés depuis le centre de chaque demi-cercle
seg1 = tikz_segments(1)
R1_ = [r_ for _, _, r_ in tikz_cercles(1)] or [1.62]
for (_, a_), ox in zip(M_[1]["angles"], (0.0, 2 * 1.62 + 1.25)):
    ok(any(pres(x1, ox) and pres(y1, 0) and pres(x2, ox + 1.62 * math.cos(a_)) and pres(y2, 1.62 * math.sin(a_)) for _, x1, y1, x2, y2 in seg1),
       f"Ex1 Q1 : côté de l’angle {math.degrees(a_):.1f}°")
ok(any("start angle=0, end angle=180, radius=1.620" in l_ for l_ in CODES[1].splitlines()) and CODES[1].count("end angle=180, radius=1.620") == 2, "Ex1 Q1 : deux demi-cercles")
# Ex1 Q2 : le rayon de 4 cm et l’arc de 6 cm à la même échelle
seg2 = tikz_segments(2)
ech_, R2_, al_ = M_[2]["echelle"]
ok(any(pres(x1, 0) and pres(y1, 0) and pres(x2, R2_) and pres(y2, 0) for _, x1, y1, x2, y2 in seg2)
   and any(pres(x1, 0) and pres(y1, 0) and pres(x2, R2_ * math.cos(al_)) and pres(y2, R2_ * math.sin(al_)) for _, x1, y1, x2, y2 in seg2), "Ex1 Q2 : rayons")
ok(abs(R2_ * al_ - ARC * ech_) < 1e-9, "Ex1 Q2 : arc de 6 cm à l’échelle")
# Ex1 Q4, Ex2 Q1, Ex4 Q2 : projections en pointillés jusqu’aux axes
for i, cles in ((4, ("M", "N")), (6, ("P", "Q")), (17, ("A",))):
    pts_ = {cle: (px, py) for cle, _, px, py, _ in M_[i]["points"]}
    gd_ = [(x1, y1, x2, y2) for st, x1, y1, x2, y2 in tikz_segments(i) if st == "guide"]
    for cle in cles:
        px, py = pts_[cle]
        vx = any(pres(x1, px) and pres(y1, py) and pres(x2, px) and pres(y2, 0) for x1, y1, x2, y2 in gd_)
        vy = any(pres(x1, px) and pres(y1, py) and pres(x2, 0) and pres(y2, py) for x1, y1, x2, y2 in gd_)
        besoin = {"P": (False, True), "Q": (True, False)}.get(cle, (True, True)) if i == 6 else (True, True)
        ok((vx or not besoin[0]) and (vy or not besoin[1]) and (vx, vy) == besoin, f"figure {noms[i]} : projections de {cle}")
# Ex2 : rectangle des quatre points associés
coins = [(M_[5]["cercles"][0][2] * math.cos(a_), M_[5]["cercles"][0][2] * math.sin(a_)) for a_ in (X_GEN, math.pi - X_GEN, math.pi + X_GEN, -X_GEN, X_GEN)]
ok(" -- ".join(f"({FIG.f3(a_)},{FIG.f3(b_)})" for a_, b_ in coins) in CODES[5], "énoncé Ex2 : rectangle des points x, π − x, π + x, −x")
# Ex2 Q2 : les deux segments verts de même longueur
vert7 = [(x1, y1, x2, y2) for st, x1, y1, x2, y2 in tikz_segments(7) if st.startswith(FIG.VERT)]
ok(len(vert7) == 2 and pres(abs(vert7[0][2]), abs(vert7[1][3])) and pres(abs(vert7[0][2]), R7 * float(sp.cos(DA * PI))), "Ex2 Q2 : segments verts égaux")
# Ex2 Q4 : le triangle rectangle
x9, y9 = R9 * float(CX), R9 * float(SX)
ok(f"\\fill[otSky] (0,0) -- ({FIG.f3(x9)},0) -- ({FIG.f3(x9)},{FIG.f3(y9)}) -- cycle;" in CODES[9], "Ex2 Q4 : triangle dessiné")
# Ex3 Q4 : solutions sur la droite graduée, flèches + 2π
gr14 = [(nx, t_) for nx, ny, t_ in tikz_noeuds(14) if ny < 0 and t_.startswith("$") and "\\big" not in t_]
ok(all(any(t_ == f"${tpi(k_)}$" and pres(nx, 2.0 * k_) for nx, t_ in gr14) for k_ in range(5)), "Ex3 Q4 : graduations 0 à 4π")
ok(all(any(t_ == f"${tpi(z)}$" and pres(nx, 2.0 * float(z)) and ny > 0 for nx, ny, t_ in tikz_noeuds(14)) for z in SOL3K[4]), "Ex3 Q4 : solutions écrites")
fl14 = re.findall(r"\(" + NUM + r",0\.95\) \.\. controls .*? \.\. \(" + NUM + r",0\.95\);", CODES[14])
att14 = sorted((2.0 * float(SOL3K[4][j]), 2.0 * float(SOL3K[4][j + 2])) for j in range(2))
ok(len(fl14) == 2 and all(pres(float(a_), c_) and pres(float(b_), d_) for (a_, b_), (c_, d_) in zip(sorted(fl14, key=lambda z: float(z[0])), att14)),
   "Ex3 Q4 : flèches + 2π")
ok(len(re.findall(r"\\draw\[otMuted, line width=0\.7pt\]", CODES[14])) == 13, "Ex3 Q4 : 13 graduations, tous les π/3")
# horloges : cadran, aiguilles, chiffres
for i in (15, 16, 18, 19, 20):
    ok(CODES[i].count("line width=0.9pt] (") >= 12 and len(re.findall(r"\\draw\[otNavy, line width=0\.9pt\]", CODES[i])) == 12
       and len(re.findall(r"\\draw\[otNavy, line width=0\.35pt\]", CODES[i])) == 48, f"figure {noms[i]} : 60 graduations dont 12 marquées")
for nx, ny, t_ in tikz_noeuds(16):
    if re.fullmatch(r"\$(3|6|9)\$", t_):
        h_ = int(t_.strip("$"))
        ok(pres(math.atan2(ny, nx) % (2 * math.pi), (math.pi / 2 - h_ * math.pi / 6) % (2 * math.pi), 2e-3), f"Ex4 Q1 : chiffre {h_} mal placé")
k_, h0_, r_, Rd_ = M_[15]["horloge"]
ok(any(pres(x1, 0) and pres(y1, h0_) and pres(x2, 0) and pres(y2, h0_ + r_) for st, x1, y1, x2, y2 in tikz_segments(15) if "2.2pt" in st),
   "énoncé de l’horloge : aiguille verticale vers le haut")
ok(any(st == "cote" and pres(y1, 0) and pres(y2, h0_) for st, x1, y1, x2, y2 in tikz_segments(15)), "énoncé de l’horloge : cote de 3,5 m")
a1_ = float(theta(M1) * PI)
ok(any(pres(x1, 0) and pres(y1, 0) and pres(x2, 2.2 * math.cos(a1_)) and pres(y2, 2.2 * math.sin(a1_)) for st, x1, y1, x2, y2 in tikz_segments(16) if "2.2pt" in st),
   "Ex4 Q1 : aiguille à 25 minutes")
kk_, h18 = M_[18]["echelle"]
for m__, a_, y_, _ in M_[18]["hauteurs"]:
    xa_, ya_ = float(RA) * kk_ * math.cos(a_), kk_ * y_
    ok(any(pres(x1, 0) and pres(y1, h18) and pres(x2, xa_) and pres(y2, ya_) for st, x1, y1, x2, y2 in tikz_segments(18) if "2.2pt" in st), f"Ex4 Q3 : aiguille à {m__} min")
    ok(any(st == "cote" and pres(y1, 0) and pres(y2, ya_) for st, x1, y1, x2, y2 in tikz_segments(18)), f"Ex4 Q3 : cote de la hauteur à {m__} min")
# cadrans : 12 traits des heures (plus longs) et 48 des minutes, tous les π/30 en partant du haut
CENTRES = {15: (0.0, M_[15]["horloge"][1]), 16: (0.0, 0.0), 18: (0.0, M_[18]["echelle"][1]), 19: (0.0, 0.0), 20: (0.0, 0.0)}
for i, (cx, cy) in CENTRES.items():
    for ep_, pas_ in (("0.9", 6), ("0.35", 30)):
        tr_ = [(x1, y1, x2, y2) for st, x1, y1, x2, y2 in tikz_segments(i) if st == f"otNavy, line width={ep_}pt"]
        ang_ = sorted(round((math.pi / 2 - math.atan2(y2 - cy, x2 - cx)) % (2 * math.pi) / (2 * math.pi / 60), 6) for x1, y1, x2, y2 in tr_)
        att_ = [float(j) for j in range(60) if (j % 5 == 0) == (pas_ == 6)]
        ok(len(ang_) == len(att_) and all(abs(u_ - v_) < 1e-2 for u_, v_ in zip(ang_, att_)), f"figure {noms[i]} : traits du cadran ({ep_} pt) mal placés")
        ok(all(abs(math.atan2(y1 - cy, x1 - cx) - math.atan2(y2 - cy, x2 - cx)) < 2e-3 or abs(abs(math.atan2(y1 - cy, x1 - cx) - math.atan2(y2 - cy, x2 - cx)) - 2 * math.pi) < 2e-3
               for x1, y1, x2, y2 in tr_), f"figure {noms[i]} : traits du cadran non dirigés vers le centre")
        long_ = [math.dist((x1, y1), (x2, y2)) for x1, y1, x2, y2 in tr_]
        ok(max(long_) - min(long_) < 3e-3, f"figure {noms[i]} : traits du cadran ({ep_} pt) de longueurs différentes")
        if ep_ == "0.9":
            long_h = long_
        else:
            ok(min(long_h) > 1.5 * max(long_), f"figure {noms[i]} : traits des heures plus longs que ceux des minutes")
# énoncé de l’horloge : la flèche tourne dans le sens des aiguilles d’une montre
fl15 = [(d0, d1) for st, _, _, d0, d1, _ in tikz_arcs(15) if "Stealth" in st]
ok(len(fl15) == 1 and fl15[0][1] < fl15[0][0], "énoncé de l’horloge : la flèche doit tourner dans le sens des aiguilles d’une montre")
# Ex4 Q1 : le secteur balayé va de 12 h à la position de l’aiguille
ok(f"arc[start angle=90, end angle={math.degrees(a1_):.3f}, radius={FIG.f3(2.2)}] -- cycle;" in CODES[16], "Ex4 Q1 : secteur balayé")
# Ex3 Q4 : graduations plus hautes aux multiples de π
gr_ = [(x1, y2 - y1) for st, x1, y1, x2, y2 in tikz_segments(14) if st == "otMuted, line width=0.7pt"]
ok(all(pres(h_, 0.32 if round(x1 / (2 / 3)) % 3 == 0 else 0.18) and pres(x1, round(x1 / (2 / 3)) * 2 / 3) for x1, h_ in gr_), "Ex3 Q4 : graduations")
# la carte
CARTE = CODES[21]
ok(re.findall(r"\{([^{}]+)\};", CARTE) == ["Trigonométrie", "Exercices corrigés · Première", "Radians et points images", "Angles associés",
                                            "Équations sur le cercle", "Type bac : une horloge"], "carte : textes")
pc_ = re.search(r"\\fill\[otNavy\] \(" + NUM + "," + NUM + r"\) circle \(0\.075\);", CARTE)
ok(pc_ is not None and pres(float(pc_.group(1)), 6.95 + 1.35 * math.cos(math.pi / 3), 2e-3) and pres(float(pc_.group(2)), 2.35 + 1.35 * math.sin(math.pi / 3), 2e-3),
   "carte : point du cercle")
seg_c = re.findall(r"\\draw\[(otGreenDark|otOrange!85!black), line width=2\.2pt\] \(" + NUM + "," + NUM + r"\) -- \(" + NUM + "," + NUM + r"\);", CARTE)
if pc_:
    pxc, pyc = float(pc_.group(1)), float(pc_.group(2))
    ok(len(seg_c) == 2 and seg_c[0][0] == "otGreenDark" and pres(float(seg_c[0][1]), 6.95) and pres(float(seg_c[0][3]), pxc, 2e-3) and pres(float(seg_c[0][2]), float(seg_c[0][4]))
       and seg_c[1][0] == "otOrange!85!black" and pres(float(seg_c[1][1]), float(seg_c[1][3])) and pres(float(seg_c[1][4]), pyc, 2e-3),
       f"carte : cos en vert (horizontal) et sin en orange (vertical) {seg_c}")

# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["slug"] == ICI.name and INFO["vignette"] == "carte-exercices-trigonometrie-premiere", "slug et vignette")
ok(INFO["section"] == "premiere" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 7, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["premiere/fonctions-trigonometriques"], "chapitre remplacé (redirection de l’ancienne page)")
ok(INFO["publie"] == "2026-12-11" and INFO["modifie"] >= INFO["publie"], "dates")
ok(len(INFO["motsCles"]) >= 10 and INFO["motsCles"][0] == "trigonométrie première exercices corrigés" and len(set(INFO["motsCles"])) == len(INFO["motsCles"]),
   "mots-clés")
ok(INFO["titre"] == "Exercices corrigés de trigonométrie : Première" and INFO["titreCourt"] == "Trigonométrie (1re)"
   and INFO["theme"] == "Première · Trigonométrie" and INFO["titreSeo"] == "Trigonométrie Première : exercices corrigés, cercle, radians", "titres")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
THEMES = ["Radians, arcs et points images", "Valeurs exactes et angles associés", "Équations sur le cercle", "L’horloge de la gare"]
ok(re.findall(r"^\| \d \| ([^|]+?) \|", CORPS, re.M) == THEMES and re.findall(r"^## Exercice \d : (.+) \{Lycée\}$", CORPS, re.M) == THEMES, "thèmes du tableau = titres")
appels_ = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels_ == list(range(1, len(figs))), f"appels d'images {appels_} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : ") and not any(f.get("carte") for f in figs[:-1]),
   "la carte doit être la dernière figure")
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
LIEES = ["formulaires/trigonometrie", "formulaires/pythagore-thales-trigonometrie", "formulaires/produit-scalaire", "exercices-corriges/trigonometrie-3e",
         "exercices-corriges/produit-scalaire-premiere"]
ok(INFO["liees"] == LIEES, "pages liées")
for chemin_ in LIEES:
    ok((FRONT / "contenu" / chemin_ / "formulaire.md").exists(), f"page liée introuvable : {chemin_}")
    ok(f"(/ressources-gratuites/{chemin_}/)" in CORPS, f"page liée sans lien dans le texte : {chemin_}")
for chemin_ in ("formulaires/trigonometrie", "exercices-corriges/trigonometrie-3e", "exercices-corriges/produit-scalaire-premiere"):
    autre_ = (FRONT / "contenu" / chemin_ / "formulaire.md").read_text(encoding="utf-8")
    retour = json.loads(autre_.split("\n---\n")[0].lstrip("-\n"))
    ok("exercices-corriges/trigonometrie-premiere" in retour.get("liees", []), f"lien retour absent : {chemin_}")
    if chemin_ == "exercices-corriges/trigonometrie-3e":
        ok("/ressources-gratuites/exercices-corriges/trigonometrie-premiere/" in autre_, "lien dans le texte de la page trigonometrie-3e")
liens = re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)
ok(len(liens) == 5, f"{len(liens)} liens dans le texte")
for lien in liens:
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(not re.search(r"\d \d{3}", json.dumps(INFO, ensure_ascii=False)), "en-tête : espace insécable dans les milliers")
GUILL = re.findall(r"«[^»]*»", CORPS)
ok(len(GUILL) == len(re.findall(r"^#### Question ", CORPS, re.M)) == 17
   and all(CORPS.rfind("::: attention Erreur fréquente", 0, CORPS.index(g_)) > CORPS.rfind("\n:::\n", 0, CORPS.index(g_)) for g_ in GUILL)
   and all(boite(k_, q_, "attention Erreur fréquente").count("«") == 1 for k_, q_, _ in morceaux_questions() if q_),
   f"guillemets : une seule paire, dans l’erreur fréquente de chaque question ({len(GUILL)})")
ok("brevet" not in TEXTE.lower() and "sweelco" not in TEXTE.lower() and "OPTITAB" not in TEXTE, "mots interdits")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 300, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|times|leqslant|geqslant|mathcal|mathrm|mathbb|infty|left|right|approx|neq|mapsto|cup|sqrt|pi|cos|sin)\b", f_),
       f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("\\left") == f_.count("\\right"), f"accolades ou délimiteurs : {f_[:40]}")
# exemples de cette page : absents des pages liées, du sujet de bac et du chapitre de la plateforme
AUTRES = [(FRONT / "contenu" / p_ / "formulaire.md") for p_ in LIEES + ["bac/sujet-bac-maths-corrige", "formulaires/courbes-fonctions-usuelles",
                                                                       "exercices-corriges/vecteurs-seconde"]]
CH157 = FRONT / "cours" / "format_v1" / "chantier" / "1ere" / "157_trigonometrie"
AUTRES += [CH157 / f_ for f_ in ("exercices.txt", "exercices_retires.txt", "cours_157.txt", "fiche_81.txt", "quiz/quiz.py", "quiz/figures/figures.py",
                                 "figures/figures.py")]


def plat(s):
    s = s.replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac").replace("\\left", "").replace("\\right", "").replace("{,}", ",").replace("−", "-")
    return re.sub(r"\s+", "", s.replace("\\,", "").replace("\\;", ""))


CONTEXTES = (r"\bhorloge", r"\bgare\b", r"grande aiguille", r"\bcadran")
DISTINCTS = [plat(z) for z in (f"{DEG1}^\\circ", tpd(N2, D2), tpd(REEL_M.numerator, REEL_M.denominator), tpd(-REEL_N.numerator, REEL_N.denominator),
                               tpd(K_COS.numerator, K_COS.denominator), tpd(DB.numerator, DB.denominator), frq(SX), frq(-CX), EQ3[1][0], EQ3[2][0], EQ3[3][0],
                               f"{tpi_t(REEL_M)}", f"{tpi_t(-REEL_N)}", f"{tpi_t(K_COS)}", f"{tpi_t(DB)}", frac_t(SX), "π/7",
                               f"{F_DEG}^\\circ", f"{F_DEG}°", tpi_t(Fr(F_DEG, 180)), tpi_t(F_RAD), tpi_t(F_REEL), tpi_t(F_ASSOC), dec(F_COS), dec_t(F_COS))]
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
for deja in ("105", "\\dfrac{7\\pi}{12}", "126", "29\\pi", "\\dfrac{9\\pi}{10}", "0{,}28", "0{,}96"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")

print(f"{controles} contrôles ({NB_PAGE['nombres']} égalités de nombres, {NB_PAGE['identites']} identités, {NB_PAGE['equations']} équations et "
      f"{NB_PAGE['inequations']} inéquations à ensemble de solutions vérifié, {NB_PAGE['approx']} arrondis, {NB_PAGE['valeurs']} valeurs de variable, "
      f"{NB_PAGE['centrees']} formules centrées, 22 figures mesurées), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
