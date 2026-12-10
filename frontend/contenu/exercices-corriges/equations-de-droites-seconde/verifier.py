# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les équations de droites : Seconde ».

    python -X utf8 contenu/exercices-corriges/equations-de-droites-seconde/verifier.py

1. Chaque relation écrite dans la page ou dans la légende d'un schéma est relue
   avec sympy, membre à membre :
   - une relation entre nombres doit être vraie (égalité exacte, « ≠ », « < ») ;
   - une relation en x et y doit être l'équation d'une droite de l'exercice
     (droites refaites à partir des données des énoncés) ou une identité ;
   - une relation à une seule inconnue (x, y, p, c, m, a, b) doit donner une
     valeur attendue dans l'exercice ; « y = 3x + p » ou « 3x − 2y + c = 0 »
     doivent donner une droite de l'exercice pour la valeur trouvée ;
   - une affirmation fausse n'est admise que dans un encadré « Erreur
     fréquente », et seulement si elle est déclarée dans FAUSSES.
   Les calculs écrits en texte (FAQ, textes des images) sont recalculés aussi.
2. Chaque réponse est recalculée à partir des données (pentes, équations,
   appartenance, alignement, parallélisme, intersections, pièces, bougies),
   puis la phrase de résultat est cherchée dans la page.
3. Les schémas : données identiques à la page, chaque droite tracée et chaque
   point posé sur une droite de l'exercice, pièces et barres à l'échelle ;
   les schémas des énoncés et leurs textes ne donnent pas les réponses.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026 ;
   au lycée, le dernier exercice est « Type bac »).
"""
import json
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
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
SLUG = INFO["slug"]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")


sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

x, y = sp.symbols("x y", real=True)
PARAMS = {nom: sp.Symbol(nom, real=True) for nom in ("p", "c", "m", "a", "b", "k")}


def d(v):
    """Écriture LaTeX française d'un décimal exact : -0{,}5 ; 35{,}5 ; 2."""
    v = F(v)
    for k in range(7):
        if (v * 10 ** k).denominator == 1:
            return f"{float(v):.{k}f}".replace(".", "{,}")
    raise ValueError(v)


def pt(nom, p_):
    return f"${nom}({d(p_[0])}\\,;{d(p_[1])})$"


# ---------------------------------------------------------------- Les droites de chaque exercice, refaites
def ligne(a_, b_, c_):
    """Droite a x + b y + c = 0, normalisée (premier coefficient non nul égal à 1)."""
    a_, b_, c_ = F(a_), F(b_), F(c_)
    piv = a_ if a_ != 0 else b_
    return (a_ / piv, b_ / piv, c_ / piv)


def par2(P, Q):
    (x1, y1), (x2, y2) = P, Q
    return ligne(y2 - y1, -(x2 - x1), (x2 - x1) * y1 - (y2 - y1) * x1)


def reduite(L):
    a_, b_, c_ = L
    return (-a_ / b_, -c_ / b_)


def sur(L, P):
    return L[0] * F(P[0]) + L[1] * F(P[1]) + L[2] == 0


def inter(L1, L2):
    s = sp.solve([L1[0] * x + L1[1] * y + L1[2], L2[0] * x + L2[1] * y + L2[2]], [x, y], dict=True)
    return (F(str(s[0][x])), F(str(s[0][y]))) if len(s) == 1 and s[0].get(x) is not None and s[0].get(y) is not None else None


A, B, E, F_, G = FIG.EX1_A, FIG.EX1_B, FIG.EX1_E, FIG.EX1_F, FIG.EX1_G
C, D = FIG.EX1_C, FIG.EX1_D
AB = par2(A, B)
M_AB, P_AB = reduite(AB)
P_d = F(E[1]) - FIG.EX1_PENTE * F(E[0])
DD = ligne(FIG.EX1_PENTE, -1, P_d)
FG = par2(F_, G)
I1 = inter(AB, FG)
H, K, L, P = FIG.EX2_H, FIG.EX2_K, FIG.EX2_L, FIG.EX2_P
HK = par2(H, K)
U = (K[0] - H[0], K[1] - H[1])
HL = (L[0] - H[0], L[1] - H[1])
DP = ligne(*FIG.EX2_DPRIME)
V = (-FIG.EX2_DPRIME[1], FIG.EX2_DPRIME[0])
C_DELTA = -(U[1] * P[0] - U[0] * P[1])
DELTA = ligne(U[1], -U[0], C_DELTA)
LIG3 = {nom: ligne(a_, b_, -c_) for nom, (a_, b_, c_) in zip(("d_1", "d_2", "d_3", "d_4", "d_5", "d_6", "d_7", "d_8"),
                                                              FIG.EX3_Q1 + FIG.EX3_Q2 + FIG.EX3_PARA + FIG.EX3_CONF)}
NB, SOMME = FIG.EX3_PIECES, FIG.EX3_EUROS
T1, T2 = ligne(1, 1, -NB), ligne(1, 2, -SOMME)
(HA, VA), (HB, VB) = FIG.EX4_A, FIG.EX4_B
DA, DB = ligne(VA, 1, -HA), ligne(VB, 1, -HB)
LIGNES = {1: {AB, DD, FG}, 2: {HK, DP, DELTA}, 3: set(LIG3.values()) | {T1, T2}, 4: {DA, DB}}
X12, X34 = inter(LIG3["d_1"], LIG3["d_2"]), inter(LIG3["d_3"], LIG3["d_4"])
XT = inter(T1, T2)
XB = inter(DA, DB)
T_DOUBLE = F(2 * HA - HB) / F(2 * VA - VB)
# valeurs que peut prendre une inconnue, question par question (q = 0 : énoncé, toutes celles de l'exercice)
ATTQ = {(1, 1): {"m": {M_AB}, "p": {P_AB}}, (1, 3): {"p": {P_d}}, (1, 4): {"x": {I1[0]}, "y": {I1[1]}},
        (2, 1): {"c": set()}, (2, 3): {"a": {F(FIG.EX2_DPRIME[0])}, "b": {F(FIG.EX2_DPRIME[1])}}, (2, 4): {"c": {C_DELTA}},
        (3, 1): {"x": {X12[0]}, "y": {X12[1]}}, (3, 2): {"x": {X34[0]}, "y": {X34[1]}}, (3, 4): {"x": {XT[0]}, "y": {XT[1]}},
        (4, 3): {"x": {XB[0]}, "y": {XB[1]}}, (4, 4): {"x": {T_DOUBLE}}}


def att(k, q):
    if q:
        return ATTQ.get((k, q), {})
    res = {}
    for (k2, _), dct in ATTQ.items():
        if k2 == k:
            for nom, v in dct.items():
                res.setdefault(nom, set()).update(v)
    return res

# affirmations fausses, volontaires, des encadrés « Erreur fréquente »
FAUSSES = {
    (1, "-0{,}5 \\times (-6) = -3"),
    (1, "2 = 3 \\times 1 + p"), (1, "p = -1"), (1, "y = 3x - 1"),
    (1, "y = 3"),
    (2, "2x + 3y + c = 0"),
    (3, "x + 2x = 7"), (3, "3x = 7"), (3, "x = \\dfrac{7}{3}"),
    (3, "-9x + 12 = \\dfrac{5}{3}x - \\dfrac{13}{3}"),
    (3, "x + y = 71"),
    (4, "y = 1{,}5x + 24"),
    (4, "-1{,}5x - 0{,}75x = 18 - 24"), (4, "x = \\dfrac{8}{3}"),
    (4, "2 \\times (-0{,}75x + 18) = -1{,}5x + 24"), (4, "-1{,}5x + 36 = -1{,}5x + 24"), (4, "36 = 24"),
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


def vers_sympy(s):
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\big", "").replace("\\,", " ").replace("\\ ", " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("−", "-")
    for nom in ("\\dfrac", "\\frac"):
        s = macro(s, nom, 2, lambda a_, b_: f"(({a_})/({b_}))") if s is not None else None
    if s is None or not s.strip() or any(ch in s for ch in "\\'_:;[]"):
        return None
    s = s.replace("{", "(").replace("}", ")")
    s = re.sub(r"([A-Za-z])(?=[A-Za-z])", r"\1*", s)          # « mx », « ax » : produits de lettres
    noms = set(re.findall(r"[A-Za-z]+", s))
    locaux = {"x": x, "y": y, **PARAMS}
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
VRAI = {"=": lambda e: e == 0, "\\neq": lambda e: e != 0, "<": lambda e: e < 0, ">": lambda e: e > 0,
        "\\leqslant": lambda e: e <= 0, "\\geqslant": lambda e: e >= 0}


def lig_de(e):
    """Droite définie par l'expression affine e(x, y) = 0, sinon None."""
    e = sp.expand(e)
    try:
        po = sp.Poly(e, x, y)
    except sp.PolynomialError:
        return None
    if po.total_degree() != 1:
        return None
    a_, b_, c_ = (e.coeff(x), e.coeff(y), e.subs({x: 0, y: 0}))
    return ligne(F(str(a_)), F(str(b_)), F(str(c_)))


def formules(txt):
    """Formules d'un texte : blocs $$…$$ puis formules en ligne."""
    res = [" ".join(b.split()) for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S)]
    res += [" ".join(s.split()) for s in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    return res


stats = {"egalites": 0, "comparaisons": 0, "droites": 0, "valeurs": 0, "familles": 0, "identites": 0, "generales": 0, "illisibles": 0}
GENERALES, ILLISIBLES, vues_faux = [], [], set()


def paire(a_, op, b_, k, q):
    """Vrai / faux pour deux membres lus ; None si la relation est une formule générale."""
    e = sp.simplify(a_ - b_)
    libres = e.free_symbols
    if not libres:
        stats["egalites" if op == "=" else "comparaisons"] += 1
        return bool(VRAI[op](e))
    if op != "=":
        return False
    if e == 0:
        stats["identites"] += 1
        return True
    params = libres - {x, y}
    if not params:
        L_ = lig_de(e)
        if L_ is not None and L_ in LIGNES.get(k, set()):
            stats["droites"] += 1
            return True
        if len(libres) == 1:
            s_ = sp.solve(e, list(libres)[0])
            stats["valeurs"] += 1
            return len(s_) == 1 and F(str(s_[0])) in att(k, q).get(str(list(libres)[0]), set())
        return False
    if len(params) == 1:
        nom = str(list(params)[0])
        valeurs = att(k, q).get(nom)
        if valeurs is None:
            stats["generales"] += 1
            return None
        if libres == params:
            s_ = sp.solve(e, list(params)[0])
            stats["valeurs"] += 1
            return len(s_) == 1 and F(str(s_[0])) in valeurs
        stats["familles"] += 1
        return any(lig_de(e.subs(list(params)[0], sp.Rational(v.numerator, v.denominator))) in LIGNES.get(k, set()) for v in valeurs)
    stats["generales"] += 1
    return None


def relations(brut, k, ou, attention=False, q=0):
    if not re.search(OPS, brut):
        return
    morceaux = re.split(OPS, brut)
    membres, ops = morceaux[0::2], morceaux[1::2]
    vals = [vers_sympy(m_) for m_ in membres]
    juste = True
    if None in vals:
        stats["illisibles"] += 1
        ILLISIBLES.append(brut)
    generale = False
    for i, op in enumerate(ops):
        if vals[i] is None or vals[i + 1] is None:
            continue
        r_ = paire(vals[i], op, vals[i + 1], k, q)
        if r_ is None:
            generale = True
        elif not r_:
            juste = False
    if generale:
        GENERALES.append((k, brut))
    cle = (k, brut)
    if cle in FAUSSES:
        vues_faux.add(cle)
        ok(attention, f"{ou} : affirmation fausse « {brut} » hors de l’encadré « Erreur fréquente »")
        ok(not juste, f"{ou} : l’erreur fréquente « {brut} » est en fait juste")
    else:
        ok(juste, f"{ou} : relation fausse ou étrangère à l’exercice « {brut} »")


def parcourir(txt, k, ou, q=0):
    blocs_att = re.findall(r"::: attention Erreur fréquente\n(.*?)\n:::", txt, re.S)
    reste = re.sub(r"::: attention Erreur fréquente\n.*?\n:::", "\n", txt, flags=re.S)
    for bloc in blocs_att:
        for brut in formules(bloc):
            relations(brut, k, f"{ou} (erreur fréquente)", attention=True, q=q)
            points_et_vecteurs(brut, k, f"{ou} (erreur fréquente)")
    for brut in formules(reste):
        relations(brut, k, ou, q=q)
        points_et_vecteurs(brut, k, ou)


POINTS = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": F_, "G": G, "H": H, "K": K, "L": L, "P": P}
VEC = {"u": U, "v": V}
pstats = {"points": 0, "coordonnees": 0, "vecteurs": 0, "determinants": 0}
NBR = r"(-?\d+(?:\{,\}\d+)?)"


def entre(s, j):
    """Contenu des parenthèses ouvertes en s[j] (« \\big » toléré avant la fermante), et la position après."""
    prof = 0
    for i in range(j, len(s)):
        prof += {"(": 1, ")": -1}.get(s[i], 0)
        if prof == 0:
            return s[j + 1:i].removesuffix("\\big"), i + 1
    return None, len(s)


def vecteur(nom):
    if len(nom) == 2 and nom[0] in POINTS and (nom[1] in POINTS or nom[1] == "M"):
        a_ = POINTS[nom[0]]
        b_ = (x, y) if nom[1] == "M" else POINTS[nom[1]]
        return (sp.nsimplify(b_[0] - a_[0]), sp.nsimplify(b_[1] - a_[1]))
    return None


def points_et_vecteurs(f_, k, ou):
    for m_ in re.finditer(r"(?<![A-Za-z\\{}])([A-Z])\(" + NBR + r"\\,;" + NBR + r"\)", f_):
        pstats["points"] += 1
        ok(m_.group(1) in POINTS and (F(m_.group(2).replace("{,}", ".")), F(m_.group(3).replace("{,}", "."))) == tuple(map(F, POINTS[m_.group(1)])),
           f"{ou} : point {m_.group(0)} ≠ données")
    for m_ in re.finditer(r"(?<![A-Za-z}])\(" + NBR + r"\\,;" + NBR + r"\)", f_):
        if k:
            pstats["coordonnees"] += 1
            X, Y = F(m_.group(1).replace("{,}", ".")), F(m_.group(2).replace("{,}", "."))
            ok(any(sur(L_, (X, Y)) for L_ in LIGNES[k]), f"{ou} : le point {m_.group(0)} n’est sur aucune droite de l’exercice")
    for m_ in re.finditer(r"\\overrightarrow\{([A-Z]+)\}(?:\\big)?(?=\()", f_):
        dedans, _ = entre(f_, m_.end())
        if dedans is None or "\\,;" not in dedans:
            continue
        cx, cy = dedans.split("\\,;")
        attendu = vecteur(m_.group(1))
        lus = (vers_sympy(cx), vers_sympy(cy))
        pstats["vecteurs"] += 1
        ok(attendu is not None and None not in lus and sp.simplify(lus[0] - attendu[0]) == 0 and sp.simplify(lus[1] - attendu[1]) == 0,
           f"{ou} : vecteur {m_.group(1)}({cx} ; {cy}) ≠ données")
    for m_ in re.finditer(r"\\vec\{([uv])\}\(([^;()]*)\\,;([^;()]*)\)", f_):
        if re.search(r"[A-Za-z]", m_.group(2) + m_.group(3)):
            continue
        pstats["vecteurs"] += 1
        ok((F(m_.group(2)), F(m_.group(3))) == tuple(map(F, VEC[m_.group(1)])), f"{ou} : vecteur {m_.group(0)} ≠ données")
    for m_ in re.finditer(r"\\det(?:\\big)?(?=\()", f_):
        dedans, fin = entre(f_, m_.end())
        noms = re.findall(r"\\overrightarrow\{([A-Z]+)\}|\\vec\{([uv])\}", dedans or "")
        vs = [vecteur(a_) if a_ else tuple(map(sp.nsimplify, VEC[b_])) for a_, b_ in noms]
        suite = f_[fin:].removeprefix("\\big)").strip()
        ok(len(vs) == 2 and None not in vs and suite.startswith("="), f"{ou} : déterminant illisible « {f_} »")
        if len(vs) == 2 and None not in vs and suite.startswith("="):
            expr = vers_sympy(suite[1:].split("=")[0])
            pstats["determinants"] += 1
            ok(expr is not None and sp.simplify(expr - (vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0])) == 0, f"{ou} : déterminant faux « {f_} »")


# ---------------------------------------------------------------- 1. Chaque relation de la page
parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
parcourir(parties[0], 0, "introduction")
for i in range(1, len(parties), 2):
    k = int(parties[i])
    qs = re.split(r"^#### Question (\d+) :", parties[i + 1], flags=re.M)
    parcourir(qs[0], k, f"Ex{k} énoncé")
    for j in range(1, len(qs), 2):
        parcourir(qs[j + 1], k, f"Ex{k} Q{qs[j]}", int(qs[j]))
NB_PAGE = dict(stats)
ok(vues_faux == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_faux}")
VECTEURS = re.compile(r"\\overrightarrow|\\vec|\\det|_|'|;")
ok(all(VECTEURS.search(s_) for s_ in ILLISIBLES), f"formules illisibles : {[s_ for s_ in ILLISIBLES if not VECTEURS.search(s_)]}")
GEN_OK = {(0, "y = mx + p"), (0, "x = k"), (0, "ax + by + c = 0"), (1, "x = k"), (1, "y = mx + p"), (2, "ax + by + c = 0")}
ok(set(GENERALES) <= GEN_OK, f"formules générales non prévues : {set(GENERALES) - GEN_OK}")
ok(stats["egalites"] >= 63 and stats["droites"] >= 60 and stats["valeurs"] >= 45 and stats["comparaisons"] >= 14 and stats["familles"] >= 3,
   f"trop peu de relations lues : {stats}")


# ---------------------------------------------------------------- calculs écrits en texte (FAQ, textes des images)
texte_stats = {"FAQ": 0, "images": 0}
RUN = re.compile(r"[\d ,()×÷+−=≠<>]+")


def valeur_txt(s):
    s = s.strip().rstrip(",").strip()
    if not s or not re.search(r"\d", s) or re.search(r"[×÷+−(]$", s) or re.match(r"^[×÷+)]", s):
        return None
    e = s.replace("×", "*").replace("÷", "/").replace("−", "-")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    if s.count("(") != s.count(")") or "," in e:
        return None
    try:
        return sp.nsimplify(sp.sympify(e, rational=True), rational=True)
    except Exception:
        return None


def relations_texte(txt, ou, cle):
    for m_ in RUN.finditer(txt):
        run, debut, fin = m_.group(0), m_.start(), m_.end()
        if "=" not in run and "≠" not in run:
            continue
        cotes = re.split(r"(=|≠|<|>)", run)
        membres, ops = cotes[0::2], cotes[1::2]
        # « , » suivie d'une espace sépare deux propositions (la virgule décimale n'en a pas)
        membres[0], membres[-1] = membres[0].split(", ")[-1], membres[-1].split(", ")[0]
        premier, dernier = membres[0].strip(), membres[-1].strip()
        if not premier or re.match(r"[×÷+−] ", premier) or (run[0] != " " and debut > 0 and txt[debut - 1].isalpha()):
            membres, ops = membres[1:], ops[1:]      # le membre de gauche commence avant : « 3x − 2y − 1 = 0 »
        if membres and (not dernier or re.search(r"[×÷+−(]$", dernier) or (run[-1] != " " and fin < len(txt) and txt[fin].isalpha())):
            membres, ops = membres[:-1], ops[:-1]    # le membre de droite continue après : « 4 × 1 + p »
        for i, op in enumerate(ops):
            a_, b_ = valeur_txt(membres[i]), valeur_txt(membres[i + 1])
            ok(a_ is not None and b_ is not None, f"{ou} : calcul illisible « {run.strip()} »")
            if a_ is None or b_ is None:
                continue
            texte_stats[cle] += 1
            ok({"=": a_ == b_, "≠": a_ != b_, "<": a_ < b_, ">": a_ > b_}[op], f"{ou} : calcul faux « {run.strip()} »")


# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# données des énoncés = données des figures
ecrit(f"on donne les points {pt('A', A)}, {pt('B', B)}, {pt('E', E)}, {pt('F', F_)} et {pt('G', G)}.", "points de l’exercice 1")
ecrit(f"Les points {pt('C', C)} et {pt('D', D)} appartiennent-ils", "points C et D")
ecrit(f"la droite $d$ de pente ${FIG.EX1_PENTE}$ qui passe par le point $E$", "pente de d")
ecrit(f"on donne les points {pt('H', H)}, {pt('K', K)}, {pt('L', L)} et {pt('P', P)}, et la droite $d'$ d’équation $-6x + 4y + 17 = 0$", "données de l’exercice 2")
ok(FIG.EX2_DPRIME == (-6, 4, 17), "d′ : figure ≠ page")
ecrit(f"une tirelire contient ${NB}$ pièces, des pièces de $1$ € et des pièces de $2$ €, pour une somme de ${SOMME}$ €", "tirelire")
ecrit(f"La bougie A mesure ${HA}$ cm et raccourcit de ${d(VA)}$ cm chaque heure ; la bougie B mesure ${HB}$ cm et raccourcit de ${d(VB)}$ cm chaque heure", "bougies")
eq3 = {"d_1": "y = 2x", "d_2": "x + 3y = 7", "d_3": "3x + 2y = 4", "d_4": "5x - 3y = 13", "d_5": "2x - 4y = 6", "d_6": "-x + 2y = 1", "d_7": "x + 2y = 2", "d_8": "3x + 6y = 6"}
for nom, eq in eq3.items():
    ecrit(f"${nom}$ : ${eq}$", f"équation de {nom} dans l’énoncé")
    ok(lig_de(vers_sympy(eq.split("=")[0]) - vers_sympy(eq.split("=")[1])) == LIG3[nom], f"{nom} : énoncé ≠ figure")


def red_txt(L_):
    m_, p_ = reduite(L_)
    tm = "" if m_ == 1 else "-" if m_ == -1 else d(m_)
    return f"y = {tm}x {'+' if p_ >= 0 else '-'} {d(abs(p_))}"


# Exercice 1
ok((M_AB, P_AB) == (F(-1, 2), 2), "pente et ordonnée à l’origine de (AB)")
ecrit(f"La pente de $(AB)$ est ${d(M_AB)}$ et son équation réduite est ${red_txt(AB)}$.", "Ex1 Q1")
ok(sur(AB, C) and not sur(AB, D), "C sur (AB), D en dehors")
ecrit(f"Le point $C$ appartient à la droite $(AB)$, mais pas le point $D$ : le point de $(AB)$ d’abscisse ${d(D[0])}$ est $({d(D[0])}\\,;{d(M_AB * D[0] + P_AB)})$", "Ex1 Q2")
ecrit(f"une unité au-dessus de $D$", "Ex1 Q2 écart")
ok(M_AB * D[0] + P_AB - D[1] == 1, "écart d’une unité entre D et (AB)")
ecrit(f"La droite $d$ a pour équation réduite ${red_txt(DD)}$ : elle coupe l’axe des ordonnées au point $(0\\,;{d(P_d)})$.", "Ex1 Q3")
ok(sur(DD, E), "E sur d")
ok(F_[0] == G[0] and FG == ligne(1, 0, -F_[0]), "(FG) parallèle à l’axe des ordonnées")
ecrit(f"La droite $(FG)$ a pour équation $x = {F_[0]}$, et elle coupe $(AB)$ au point de coordonnées $({d(I1[0])}\\,;{d(I1[1])})$.", "Ex1 Q4")
# Exercice 2
ecrit(f"$\\overrightarrow{{HK}}({U[0]}\\,;{U[1]})$", "vecteur HK")
ok(HK == ligne(3, -2, -1), "équation de (HK)")
ecrit("la droite $(HK)$ a pour équation cartésienne $3x - 2y - 1 = 0$", "Ex2 Q1")
ecrit(f"$\\overrightarrow{{HL}}({HL[0]}\\,;{HL[1]})$", "vecteur HL")
ok(U[0] * HL[1] - U[1] * HL[0] == 0 and HL == (3 * U[0], 3 * U[1]), "H, K, L alignés et HL = 3 HK")
ok(CORPS.count("\\overrightarrow{HL} = 3\\,\\overrightarrow{HK}") == 1 and HL == (3 * U[0], 3 * U[1]), "HL = 3 HK écrit et juste")
ecrit("donc les points $H$, $K$ et $L$ sont alignés. D’ailleurs, $\\overrightarrow{HL} = 3\\,\\overrightarrow{HK}$.", "Ex2 Q2")
ok(V == (-4, -6) and U[0] * V[1] - U[1] * V[0] == 0 and not sur(DP, H), "(HK) et d′ strictement parallèles")
ecrit(f"$\\vec{{v}}({V[0]}\\,;{V[1]})$", "vecteur de d′")
ecrit("les droites sont strictement parallèles, et non confondues", "Ex2 Q3")
ok(C_DELTA == 10 and sur(DELTA, P) and reduite(DELTA) == (F(3, 2), 5), "Δ")
ecrit(f"La droite $\\Delta$ a pour équation cartésienne $3x - 2y + {C_DELTA}$ = 0".replace("$ = 0", " = 0$"), "Ex2 Q4 cartésienne")
ecrit(f"pour équation réduite ${red_txt(DELTA)}$ : sa pente est ${d(reduite(DELTA)[0])}$", "Ex2 Q4 réduite")
# Exercice 3
ok(reduite(LIG3["d_1"])[0] != reduite(LIG3["d_2"])[0] and X12 == (1, 2), "d1 et d2 sécantes en (1 ; 2)")
ecrit(f"elles se coupent au point de coordonnées $({d(X12[0])}\\,;{d(X12[1])})$", "Ex3 Q1")
ok(X34 == (2, -1), "d3 et d4 sécantes en (2 ; −1)")
ecrit(f"elles se coupent au point de coordonnées $({d(X34[0])}\\,;{d(X34[1])})$", "Ex3 Q2")
m5, p5 = reduite(LIG3["d_5"])
m6, p6 = reduite(LIG3["d_6"])
ok(m5 == m6 and p5 != p6 and LIG3["d_7"] == LIG3["d_8"], "d5 // d6 distinctes, d7 = d8")
ecrit(f"$d_5$ et $d_6$ ont la même pente ${d(m5)}$, mais des ordonnées à l’origine différentes : ${d(p5)} \\neq {d(p6)}$", "Ex3 Q3")
ecrit("Les droites $d_5$ et $d_6$ sont strictement parallèles : elles n’ont aucun point commun. Les droites $d_7$ et $d_8$ sont confondues", "Ex3 Q3 conclusion")
ok(XT == (FIG.UN, FIG.DEUX) == (21, 25) and XT[0] + XT[1] == NB and XT[0] + 2 * XT[1] == SOMME, "pièces")
ecrit(f"La tirelire contient ${XT[0]}$ pièces de $1$ € et ${XT[1]}$ pièces de $2$ €.", "Ex3 Q4")
# Exercice 4
ok((HA / VA, HB / VB) == (16, 24) == (FIG.DUREE_A, FIG.DUREE_B), "durées des bougies")
ecrit(f"La bougie A est entièrement consumée au bout de ${d(HA / VA)}$ h, la bougie B au bout de ${d(HB / VB)}$ h", "Ex4 Q1")
ecrit(f"$d_A$ : ${red_txt(DA)}$ et $d_B$ : ${red_txt(DB)}$, valables", "Ex4 Q2")
ok(XB == (FIG.T_EGAL, FIG.H_EGAL) == (8, 12), "même hauteur")
ecrit(f"Au bout de ${d(XB[0])}$ heures, les deux bougies mesurent ${d(XB[1])}$ cm", "Ex4 Q3")
ecrit(f"a pour coordonnées $({d(XB[0])}\\,;{d(XB[1])})$", "Ex4 Q3 point")
hA, hB = HA - VA * T_DOUBLE, HB - VB * T_DOUBLE
ok(T_DOUBLE == FIG.T_DOUBLE == F(40, 3) and hB == 2 * hA and 0 < T_DOUBLE < HA / VA, "B deux fois plus haute, avant la fin de A")
hh, mm = int(T_DOUBLE), (T_DOUBLE - int(T_DOUBLE)) * 60
ecrit(f"au bout de $\\dfrac{{{T_DOUBLE.numerator}}}{{{T_DOUBLE.denominator}}}$ h, soit ${hh}$ h ${d(mm)}$ min, avant que la bougie A soit consumée : elles mesurent alors ${d(hB)}$ cm et ${d(hA)}$ cm", "Ex4 Q4")
ok(2 * HA - 2 * VA * 0 != 0 and HA < 2 * HB, "A n’est jamais deux fois plus haute que B")

# ---------------------------------------------------------------- 3. Figures
N_ = list(FIG.FIGURES)
code = FIG.FIGURES
EXO = {nom: 1 + (i >= 5) + (i >= 10) + (i >= 16) for i, nom in enumerate(N_[:-1])}
ok([EXO[n_] for n_ in N_[:-1]].count(3) == 6 and [EXO[n_] for n_ in N_[:-1]].count(4) == 5, "répartition des figures")
QFIG = {nom: (0 if i in (0, 5, 10, 16) else i if i < 5 else i - 5 if i < 10 else min(i - 10, 4) if i < 16 else i - 16) for i, nom in enumerate(N_[:-1])}
ok([QFIG[n_] for n_ in N_[:-1]] == [0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 4, 0, 1, 2, 3, 4], "questions des figures")
for nom in N_[:-1]:
    ok("$$" not in code[nom], f"figure {nom} : « $$ » dans le code")
    for brut in formules(code[nom]):
        relations(brut, EXO[nom], f"figure {nom}", q=QFIG[nom])
        points_et_vecteurs(brut, EXO[nom], f"figure {nom}")
ok(pstats["points"] >= 24 and pstats["coordonnees"] >= 13 and pstats["vecteurs"] >= 16 and pstats["determinants"] >= 3, f"points et vecteurs lus : {pstats}")
ok(stats["egalites"] - NB_PAGE["egalites"] >= 20 and stats["droites"] - NB_PAGE["droites"] >= 28, f"figures : relations lues ({stats} / {NB_PAGE})")
SEG = re.compile(r"\\draw\[([^\]]*)\] \(axis cs:([-\d.]+),([-\d.]+)\) -- \(axis cs:([-\d.]+),([-\d.]+)\);")
PNT = re.compile(r"\\pntv?\[([^\]]*)\]\{([-\d.]+)\}\{([-\d.]+)\}")
TRAITS = ("courbe", "courbe2", "otNavy, line width=3.2pt", "dash pattern=on 4pt off 3pt", "Stealth")


def sur_num(L_, X, Y, eps=2e-4):
    return abs(float(L_[0]) * X + float(L_[1]) * Y + float(L_[2])) <= eps * max(1, abs(float(L_[0])) + abs(float(L_[1])))


traces = {}
for nom in N_[:-1]:
    k = EXO[nom]
    for st, x1, y1, x2, y2 in SEG.findall(code[nom]):
        if not any(t_ in st for t_ in TRAITS) or "otOrange" in st and "Stealth" not in st:
            continue
        X1, Y1, X2, Y2 = map(float, (x1, y1, x2, y2))
        bonnes = [L_ for L_ in LIGNES[k] if sur_num(L_, X1, Y1) and sur_num(L_, X2, Y2)]
        ok(bonnes, f"figure {nom} : trait ({x1} ; {y1}) – ({x2} ; {y2}) sur aucune droite de l’exercice")
        traces.setdefault(nom, set()).update(bonnes)
    for col, px, py in PNT.findall(code[nom]):
        X, Y = float(px), float(py)
        nommes = [A, B, C, D, E, F_, G] if k == 1 else [H, K, L, P] if k == 2 else []
        ok(any(sur_num(L_, X, Y) for L_ in LIGNES[k]) or any(abs(X - q[0]) + abs(Y - q[1]) < 1e-4 for q in nommes),
           f"figure {nom} : point ({px} ; {py}) ni sur une droite, ni un point de l’énoncé")
DOIT = {N_[1]: {AB}, N_[2]: {AB}, N_[3]: {DD}, N_[4]: {AB, FG}, N_[6]: {HK}, N_[7]: {HK}, N_[8]: {HK, DP}, N_[9]: {HK, DELTA},
        N_[11]: {LIG3["d_1"], LIG3["d_2"]}, N_[12]: {LIG3["d_3"], LIG3["d_4"]}, N_[13]: {LIG3["d_5"], LIG3["d_6"], LIG3["d_7"]},
        N_[14]: {T1, T2}, N_[18]: {DA, DB}, N_[19]: {DA, DB}}
for nom, lignes_ in DOIT.items():
    ok(lignes_ <= traces.get(nom, set()), f"figure {nom} : droite attendue non tracée")
for nom in (N_[0], N_[5]):
    ok(nom not in traces, f"énoncé : le schéma {nom} trace déjà une droite")
# intersections marquées en rouge à la bonne place
for nom, X_ in ((N_[4], I1), (N_[11], X12), (N_[12], X34), (N_[14], XT), (N_[19], XB)):
    ok(any(abs(float(px) - float(X_[0])) < 1e-4 and abs(float(py) - float(X_[1])) < 1e-4 for col, px, py in PNT.findall(code[nom]) if col == "otRed"),
       f"figure {nom} : point d’intersection absent")
# repères orthonormés (même unité sur les deux axes), sauf celui des bougies
for nom in N_[:-1]:
    for w_, h_, x0, x1, y0, y1 in re.findall(r"width=([\d.]+)cm, height=([\d.]+)cm, xmin=([-\d.]+), xmax=([-\d.]+), ymin=([-\d.]+), ymax=([-\d.]+)", code[nom]):
        if EXO[nom] != 4:
            ok(abs(float(w_) / (float(x1) - float(x0)) - float(h_) / (float(y1) - float(y0))) < 1e-6, f"figure {nom} : repère non orthonormé")
# pièces à l'échelle et en bon nombre ; barres des durées à l'échelle
ok(len(re.findall(r"circle \(0\.2325\);", code[N_[15]])) == XT[0] and len(re.findall(r"circle \(0\.2575\);", code[N_[15]])) == XT[1], "figure des pièces : nombres de pièces")
ok(abs(0.2575 / 0.2325 - 25.75 / 23.25) < 1e-9, "diamètres des pièces (23,25 mm et 25,75 mm)")
ok(f"rectangle ({float(HA / VA) * 0.3:.3f}," in code[N_[17]] and f"rectangle ({float(HB / VB) * 0.3:.3f}," in code[N_[17]], "barres des durées à l’échelle")
for nom, (rA, rB) in ((N_[16], (HA, HB)), (N_[20], (hA, hB))):
    hauts = [float(v) for v in re.findall(r"line width=0\.9pt\] \([\d.]+,0\) rectangle \([\d.]+,([\d.]+)\);", code[nom])]
    ok(len(hauts) == 2 and abs(hauts[0] - float(rA) * FIG.KB) < 2e-3 and abs(hauts[1] - float(rB) * FIG.KB) < 2e-3, f"figure {nom} : bougies hors d’échelle {hauts}")
def textes(code_):
    """Textes écrits sur une figure : contenu des nœuds « … {texte}; »."""
    res = []
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


# schémas des énoncés : aucune réponse dans les textes écrits, aucun tracé ni calcul dans le code
ENONCES = {N_[0]: ("y =", "pente", "(AB)", "courbe", "\\times"),
           N_[5]: ("y =", "3x", "(HK)", "courbe", "\\times", "Stealth"),
           N_[10]: (f"${XT[0]}$", f"${XT[1]}$", "21", "25", "\\times"),
           N_[16]: ("16", " h$", "$8$", "12", "\\dfrac", "40", "\\times", "\\div")}
for nom, interdits in ENONCES.items():
    ecrits = " | ".join(textes(code[nom]))
    ok(len(textes(code[nom])) >= 3, f"énoncé : textes de {nom} non lus")
    trouves = [z for z in interdits if z in ecrits or (z.startswith("\\") or z in ("courbe", "Stealth")) and z in code[nom]]
    ok(not trouves, f"énoncé : le schéma {nom} donne une réponse ({trouves})")
alts = {f_["nom"]: f_["alt"] for f_ in INFO["figures"]}
for nom, interdits in ((N_[0], ("y =", "pente", "(AB)")), (N_[5], ("y =", "3x", "(HK)", "aligné")), (N_[10], ("21", "25")), (N_[16], ("16", "24 h", "12", "8 h", "13 h"))):
    ok(not any(z in alts[nom] for z in interdits), f"énoncé : le texte de l’image {nom} donne une réponse ({[z for z in interdits if z in alts[nom]]})")
for f_ in INFO["figures"]:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 18, f"calculs des textes des images lus : {texte_stats}")
tous = " ".join(alts.values())
for frag in ("A(−2 ; 3), B(4 ; 0), E(1 ; −2), F(3 ; −1) et G(3 ; 4)", "m = −3 ÷ 6 = −0,5", "y = −0,5x + 2", "C(10 ; −3)", "D(−6 ; 4)", "(−6 ; 5)",
             "d : y = 3x − 5", "x = 3", "(3 ; 0,5)", "H(−1 ; −2), K(1 ; 1) et P(0 ; 5)", "HK(2 ; 3)", "3x − 2y − 1 = 0", "L(5 ; 7)", "HL(6 ; 9)",
             "−6x + 4y + 17 = 0", "v(−4 ; −6)", "3x − 2y + 10 = 0, soit y = 1,5x + 5", "46 pièces de 1 € et de 2 €, pour 71 €",
             "d1 : y = 2x et d2 : x + 3y = 7", "(1 ; 2)", "(2 ; −1)", "y = 0,5x − 1,5", "y = 0,5x + 0,5", "y = −0,5x + 1", "x + y = 46 et x + 2y = 71",
             "(21 ; 25)", "24 cm et perd 1,5 cm", "18 cm et perd 0,75 cm", "dA : y = −1,5x + 24 et dB : y = −0,75x + 18", "(8 ; 12)", "13 h 20 min",
             "4 cm et la bougie B 8 cm"):
    ok(frag in tous, f"textes des images : « {frag} » absent")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "seconde" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 4, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["seconde/representer-et-caracteriser-les-droites-du-plan"], "chapitre remplacé (redirection de l’ancienne page)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.search(r"^## Exercice 4 : (?!Type|Sujet)[^\n]+\{Lycée\}$", CORPS, re.M) is not None, "titre de l’exercice type bac sans préfixe")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » sur une page de lycée")
ok(not re.search(r"syst[eè]me", CORPS, re.I), "systèmes hors programme de Seconde 2026 : pas dans les exercices")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
for f_ in figs:
    ok(len(f_["alt"]) >= 15, f"alt trop court : {f_['nom']}")
    png = ICI / "figures" / "images" / (f_["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p_.stem for p_ in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f_["nom"] for f_ in figs}, f"images en trop : {pngs - {f_['nom'] for f_ in figs}}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == 4, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|\\neq|<)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok("[ABONNEMENT]" in CORPS and CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(not re.search(r"[₀-₉]", TEXTE), "pas d’indices Unicode (d1, d2 dans les titres)")
for chemin in INFO["liees"]:
    page = FRONT / "contenu" / chemin / "formulaire.md"
    ok(page.exists(), f"page liée introuvable : {chemin}")
    if page.exists():
        retour = json.loads(page.read_text(encoding="utf-8").split("---")[1])
        ok(f"exercices-corriges/{SLUG}" in retour.get("liees", []), f"lien retour absent : {chemin}")
ok(f"/ressources-gratuites/exercices-corriges/{SLUG}/" in
   (FRONT / "contenu" / "formulaires" / "fonctions-affines-equation-de-droite" / "formulaire.md").read_text(encoding="utf-8").split("---", 2)[2],
   "lien dans le texte du formulaire des fonctions affines")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
ok(not re.search(r"€\s?(?:par heure|de l[’']heure|/\s?h\b)", TEXTE), "aucun « € par heure » (lu comme un prix par le contrôle de cohérence)")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
tout_f = formules(CORPS)
ok(len(tout_f) > 400, f"formules lues : {len(tout_f)}")
for f_ in tout_f:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|approx|text|qquad|leqslant|geqslant|overrightarrow|vec|det)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
ok("%" not in re.sub(r"\\%", "", " ".join(tout_f)), "un « % » dans une formule doit s’écrire \\%")

# exemples de la FAQ : justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 10, f"calculs de la FAQ lus : {texte_stats}")
ok(sp.solve(4 * x - 5 - (-1), x) == [1] and 4 * 4 - 5 == 11 and F(-5, 4) == F(-125, 100) and F(15, 5) == 3, "FAQ : exemples refaits")
for ex_faq in ("(11 − (−1)) ÷ (4 − 1) = 12 ÷ 3 = 4", "y = 4x − 5", "4 × 4 − 5 = 11", "1 ÷ 4 = 0,25", "−5 ÷ 2 = −2,5", "4y = −5x + 8, puis y = −1,25x + 2",
               "x = 3", "2 ≠ −5", "4 × (−6) − 3 × (−8) = −24 + 24 = 0", "5x = 15, donc x = 3", "3 × 3 − 2 = 7", "(3 ; 7)", "−2 × 3 + 13 = 7", "rentrée 2026"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
for deja in ("4x - 5", "0{,}25", "-2{,}5", "5x + 4y", "-1{,}25", "-3x - 5", "-3x + 2", "(-8\\,;-6)", "-2x + 13", "(3\\,;7)", "(4\\,;11)"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# contextes : pas déjà dans les pages liées, ni dans le chapitre de Seconde de la plateforme
CHAPITRE = FRONT / "cours" / "format_v1" / "chantier" / "2nde" / "170_representer-et-caracteriser-les-droites-du-plan"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
autres += [(f"chapitre de Seconde : {n_}", (CHAPITRE / n_).read_text(encoding="utf-8")) for n_ in ("exercices.txt", "cours_226.txt", "fiche_140.txt") if (CHAPITRE / n_).exists()]
ok(len(autres) >= 7, "chapitre de Seconde de la plateforme introuvable")
for chemin, autre in autres:
    for propre in ("bougie", "tirelire", "pièces de", "consum", "3x - 2y - 1", "-6x + 4y + 17", "x + 3y = 7", "3x + 2y = 4", "5x - 3y = 13", "x + 2y = 71",
                   "y = 4x - 5", "5x + 4y - 8", "-2x + 13", "(-8\\,;-6)"):
        ok(propre not in autre, f"contexte déjà présent dans {chemin} : {propre}")

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, {stats['droites']} équations de droites, "
      f"{stats['valeurs']} inconnues résolues, {stats['familles']} familles, {stats['identites']} identités, {stats['generales']} formules générales, "
      f"{stats['illisibles']} avec vecteurs ou indices ; {texte_stats['FAQ'] + texte_stats['images']} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
