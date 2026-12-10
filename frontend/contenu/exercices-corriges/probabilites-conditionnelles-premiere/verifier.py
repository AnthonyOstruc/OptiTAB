# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de probabilités conditionnelles : 1re ».

    python -X utf8 contenu/exercices-corriges/probabilites-conditionnelles-premiere/verifier.py

1. Recalcule par le calcul formel (sympy, valeurs exactes) chaque relation
   écrite dans la page, y compris celles qui contiennent des probabilités
   nommées (P(D), P_D(S), P(\\overline{A} \\cap D)…) ou la lettre p de
   l'exercice 4 : chaque nom est remplacé par sa valeur dans la question où
   il est écrit (une expression en p à la question 4), ce qui contrôle chaque
   égalité, chaque « ≠ », chaque inégalité, chaque arrondi et chaque
   équivalence de l'inéquation (ensembles de solutions sur ]0 ; 1[).
2. Refait chaque réponse par un calcul indépendant : effectifs du tableau
   croisé recomptés élève par élève, population de 1 000 batteries, issues du
   dé, issues des deux tirs, population de 10 000 personnes.
3. Contrôle les schémas : aires de la mosaïque proportionnelles aux effectifs,
   cases calculées du tableau, probabilités et feuilles des arbres, chemins
   tracés en rouge, barres partagées à l'échelle, pastilles des événements
   sous les bonnes faces du dé, aires du carré unité, 20 malades sur 1 000,
   courbe de P_T(M) tracée point par point, textes des images, et les
   schémas des énoncés ne donnent pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type bac en dernier, pas d'outil).
"""
import importlib.util
import itertools
import json
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from PIL import Image
from sympy.parsing.sympy_parser import parse_expr, rationalize, standard_transformations

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
erreurs = []
controles = 0
NB_EXOS, NB_QUESTIONS = 4, 16


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def exo(k):
    blocs = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
    return blocs[2 * list(map(int, blocs[1::2])).index(k) + 2]


def enonce(k):
    return exo(k).split("[CORRECTION]")[0]


def question(k, q):
    corr = exo(k).split("[CORRECTION]")[1].split("[FIN_CORRECTION]")[0]
    return re.split(r"^#### Question ", corr, flags=re.M)[q]


def resultat(k, q):
    return question(k, q).split("::: resultat")[1].split(":::")[0]


def erreur(k, q):
    return question(k, q).split("::: attention Erreur fréquente")[1].split(":::")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


def arrondi(x, d):
    """Arrondi « au plus proche » (5 et plus : on monte), sans les surprises des flottants."""
    q = 10 ** d
    return F(math.floor(F(x) * q + F(1, 2)), q)


def dec(x):
    """Écriture décimale exacte à la française, comme dans la page (0{,}029)."""
    x = F(x)
    d = 0
    while (x * 10 ** d).denominator != 1:
        d += 1
        if d > 15:
            return f"(écriture décimale infinie : {x})"
    return f"{float(x):.{d}f}".replace(".", "{,}")


def pct(x):
    return F(x.rstrip("%").strip().replace(",", ".")) / 100


# ---------------------------------------------------------------- 2. Calculs indépendants
# Ex1 : les 600 élèves, recomptés un par un à partir des données de l'énoncé
m = re.search(r"Un lycée compte \$(\d+)\$ élèves, dont \$(\d+)\$ demi-pensionnaires\. Parmi les demi-pensionnaires, \$(\d+)\$ sont inscrits"
              r" à l’association sportive \(AS\) ; parmi les autres élèves, les externes, \$(\d+)\$ sont inscrits à l’AS\.", enonce(1))
ok(m is not None, "Ex1 : phrase des données")
N1, ND1, NDS1, NNDS1 = map(int, m.groups()) if m else (0, 0, 0, 0)
ok((N1, ND1, NDS1, NNDS1) == (FIG.EX1_TOTAL, FIG.EX1_D, FIG.EX1_DS, FIG.EX1_NDS), "Ex1 : données de l'énoncé = données des schémas")
ELEVES = [("D", "S")] * NDS1 + [("D", "-")] * (ND1 - NDS1) + [("-", "S")] * NNDS1 + [("-", "-")] * (N1 - ND1 - NNDS1)
ok(len(ELEVES) == 600, "Ex1 : 600 élèves")


def compte(f):
    return sum(1 for e in ELEVES if f(e))


TAB1 = [[compte(lambda e: e == ("D", "S")), compte(lambda e: e == ("-", "S")), compte(lambda e: e[1] == "S")],
        [compte(lambda e: e == ("D", "-")), compte(lambda e: e == ("-", "-")), compte(lambda e: e[1] == "-")],
        [compte(lambda e: e[0] == "D"), compte(lambda e: e[0] == "-"), len(ELEVES)]]
ok(TAB1 == [[108, 48, 156], [252, 192, 444], [360, 240, 600]] and TAB1 == FIG.tableau_ex1(), f"Ex1 : tableau {TAB1}")
P_D1 = F(TAB1[2][0], 600)
P_S1 = F(TAB1[0][2], 600)
P_DS1 = F(TAB1[0][0], 600)
PD_S1 = F(TAB1[0][0], TAB1[2][0])
PnD_S1 = F(TAB1[0][1], TAB1[2][1])
PS_D1 = F(TAB1[0][0], TAB1[0][2])
ok((P_D1, P_S1, P_DS1, PD_S1, PnD_S1, PS_D1) == (F(3, 5), F(13, 50), F(9, 50), F(3, 10), F(1, 5), F(9, 13)), "Ex1 : probabilités")
ok(P_DS1 != P_D1 * P_S1 and PD_S1 == P_DS1 / P_D1 and PD_S1 > PnD_S1 and PS_D1 > F(2, 3) and PS_D1 != PD_S1, "Ex1 : comparaisons")
ok(108 % 12 == 0 and 156 % 12 == 0 and math.gcd(108, 156) == 12, "Ex1 Q4 : simplification par 12 (le PGCD)")

# Ex2 : 1 000 batteries
m = re.search(r"\$(\d+)\\,\\%\$ du fournisseur \$A\$.*?Chez \$A\$, \$(\d+)\\,\\%\$ des batteries sont défectueuses ; chez \$B\$, \$(\d+)\\,\\%\$", enonce(2), re.S)
ok(m is not None, "Ex2 : phrase des données")
pA2, dA2, dB2 = (F(int(x), 100) for x in m.groups()) if m else (0, 0, 0)
ok((pA2, dA2, dB2) == (FIG.EX2_A, FIG.EX2_DA, FIG.EX2_DB), "Ex2 : données de l'énoncé = données des schémas")
NB2 = 1000
nA2 = int(NB2 * pA2)
defA2, defB2 = int(nA2 * dA2), int((NB2 - nA2) * dB2)
ok((nA2, defA2, defB2) == (700, 14, 15), "Ex2 : 700 batteries de A dont 14 défectueuses, 300 de B dont 15")
P_AD2, P_nAD2, P_D2 = F(defA2, NB2), F(defB2, NB2), F(defA2 + defB2, NB2)
PD_A2 = F(defA2, defA2 + defB2)
ok((P_AD2, P_nAD2, P_D2, PD_A2) == (F(14, 1000), F(15, 1000), F(29, 1000), F(14, 29)), "Ex2 : 0,014, 0,015, 0,029 et 14/29")
ok(F(2, 5) < PD_A2 < F(1, 2) and (dA2 + dB2) / 2 != P_D2 and pA2 + dA2 == F(72, 100), "Ex2 : moins de la moitié, erreurs 0,035 et 0,72")
ok(arrondi(PD_A2, 3) == F(483, 1000), "Ex2 Q4 : 0,483")

# Ex3 : le dé, E et F, l'archer
DE = range(1, 7)
A3, B3, C3 = {v for v in DE if v % 2 == 0}, {v for v in DE if v <= 4}, {v for v in DE if v >= 4}
ok((A3, B3, C3) == (FIG.EX3_A, FIG.EX3_B, FIG.EX3_C), "Ex3 : événements du dé")


def pr(ev):
    return F(len(ev), 6)


ok(pr(A3 & B3) == pr(A3) * pr(B3) and pr(A3 & C3) != pr(A3) * pr(C3), "Ex3 Q1 : A et B indépendants, A et C non")
ok(A3 & B3 == {2, 4} and A3 & C3 == {4, 6} and F(len(A3 & C3), len(C3)) == F(2, 3) > pr(A3), "Ex3 Q1 : intersections et P_C(A)")
m = re.search(r"\$P\(E\) = ([\d{},]+)\$ et \$P\(F\) = ([\d{},]+)\$", enonce(3))
PE3, PF3 = (F(x.replace("{,}", ".")) for x in m.groups()) if m else (0, 0)
ok((PE3, PF3) == (FIG.EX3_PA, FIG.EX3_PB), "Ex3 : P(E) et P(F) de l'énoncé = schémas")
PEF3 = PE3 * PF3
ok(PEF3 == F(1, 10) and PE3 + PF3 - PEF3 == F(55, 100) and PE3 + PF3 == F(65, 100), "Ex3 Q2 : 0,1, 0,55, erreur 0,65")
ok(PE3 - PEF3 == F(3, 10) == PE3 * (1 - PF3), "Ex3 Q3 : 0,3 = 0,4 × 0,75")
m = re.search(r"atteint la cible avec la probabilité \$([\d{},]+)\$", enonce(3))
T3 = F(m.group(1).replace("{,}", ".")) if m else 0
ok(T3 == FIG.EX3_TIR == F(4, 5), "Ex3 Q4 : tir réussi 0,8")
TIRS = {(a, b): (T3 if a else 1 - T3) * (T3 if b else 1 - T3) for a, b in itertools.product((True, False), repeat=2)}
UN3 = sum(v for (a, b), v in TIRS.items() if a != b)
AUMOINS3 = sum(v for (a, b), v in TIRS.items() if a or b)
ok(UN3 == F(32, 100) and AUMOINS3 == F(96, 100) == 1 - TIRS[(False, False)] and sum(TIRS.values()) == 1, "Ex3 Q4 : 0,32 et 0,96")
ok(2 * T3 > 1, "Ex3 Q4 : l'erreur 0,8 + 0,8 dépasse 1")

# Ex4 : 10 000 personnes
m = re.search(r"touche \$(\d+)\\,\\%\$ de la population.*?positif chez \$(\d+)\\,\\%\$ des personnes malades, et aussi, par erreur, chez \$(\d+)\\,\\%\$",
              enonce(4), re.S)
ok(m is not None, "Ex4 : phrase des données")
M4, S4, FP4 = (F(int(x), 100) for x in m.groups()) if m else (0, 0, 0)
ok((M4, S4, FP4) == (FIG.EX4_M, FIG.EX4_SENS, FIG.EX4_FP), "Ex4 : données de l'énoncé = données des schémas")
POP = 10000
mal = int(POP * M4)
vrais, faux = int(mal * S4), int((POP - mal) * FP4)
ok((mal, vrais, POP - mal, faux, vrais + faux) == (200, 190, 9800, 294, 484), "Ex4 : 200, 190, 9 800, 294, 484")
P_MT4, P_nMT4 = F(vrais, POP), F(faux, POP)
P_T4 = P_MT4 + P_nMT4
PT_M4 = F(vrais, vrais + faux)
ok((P_MT4, P_nMT4, P_T4) == (F(19, 1000), F(294, 10000), F(484, 10000)) and PT_M4 == P_MT4 / P_T4, "Ex4 : 0,019, 0,029 4, 0,048 4")
ok(arrondi(PT_M4, 3) == F(393, 1000) and PT_M4 < F(2, 5) and P_nMT4 > P_MT4, "Ex4 Q3 : 0,393, moins de 40 %, plus de faux positifs")
P = sp.Symbol("p")
W = sp.Rational


def R(x):
    x = F(x)
    return W(x.numerator, x.denominator)


PT_p = R(S4) * P + R(FP4) * (1 - P)
PTM_p = R(S4) * P / PT_p
ok(sp.simplify(PT_p - (W(92, 100) * P + W(3, 100))) == 0, "Ex4 Q4 : P(T) = 0,92p + 0,03")
SOL4 = sp.solveset(sp.Ge(PTM_p, W(1, 2)), P, sp.Interval.open(0, 1))
ok(SOL4 == sp.Interval.Ropen(W(3, 98), 1) and W(15, 1000) / W(49, 100) == W(3, 98), "Ex4 Q4 : p ⩾ 3/98")
ok(F(3, 98) == FIG.P_SEUIL and FIG.f_ppv(FIG.P_SEUIL) == F(1, 2) and FIG.f_ppv(M4) == PT_M4, "Ex4 Q4 : seuil de la figure")
ok(arrondi(F(3, 98), 3) == F(31, 1000) and arrondi(F(300, 98), 1) == F(31, 10), "Ex4 Q4 : 0,031 et 3,1 %")
ok(arrondi(FIG.f_ppv(F(1, 10)), 3) == F(779, 1000) and arrondi(F(1, 2) / S4, 2) == F(53, 100), "Ex4 Q4 : erreur 0,53 et contre-exemple 0,779")

# ---------------------------------------------------------------- 1. Relations (sympy)
CTX_EX = {
    1: {"P(D)": P_D1, "P(S)": P_S1, "P(D \\cap S)": P_DS1, "P_D(S)": PD_S1, "P_{\\overline{D}}(S)": PnD_S1, "P_S(D)": PS_D1},
    2: {"P(A)": pA2, "P(\\overline{A})": 1 - pA2, "P_A(D)": dA2, "P_{\\overline{A}}(D)": dB2, "P_A(\\overline{D})": 1 - dA2,
        "P_{\\overline{A}}(\\overline{D})": 1 - dB2, "P(A \\cap D)": P_AD2, "P(\\overline{A} \\cap D)": P_nAD2, "P(D)": P_D2, "P_D(A)": PD_A2},
    3: {"P(A)": pr(A3), "P(B)": pr(B3), "P(C)": pr(C3), "P(A \\cap B)": pr(A3 & B3), "P(A \\cap C)": pr(A3 & C3),
        "P_C(A)": F(len(A3 & C3), len(C3)), "P(E)": PE3, "P(F)": PF3, "P(E \\cap F)": PEF3, "P(E \\cup F)": PE3 + PF3 - PEF3,
        "P(\\overline{F})": 1 - PF3, "P(E \\cap \\overline{F})": PE3 - PEF3,
        "P(R_1 \\cap \\overline{R_2})": TIRS[(True, False)], "P(\\overline{R_1} \\cap R_2)": TIRS[(False, True)]},
    4: {"P(M)": M4, "P(\\overline{M})": 1 - M4, "P_M(T)": S4, "P_{\\overline{M}}(T)": FP4, "P_M(\\overline{T})": 1 - S4,
        "P_{\\overline{M}}(\\overline{T})": 1 - FP4, "P(M \\cap T)": P_MT4, "P(\\overline{M} \\cap T)": P_nMT4, "P(T)": P_T4, "P_T(M)": PT_M4},
}
EN_P = {"P(M \\cap T)": R(S4) * P, "P(\\overline{M} \\cap T)": R(FP4) * (1 - P), "P(T)": PT_p, "P_T(M)": PTM_p, "p": P}
CTX_Q = {(4, 4): EN_P}
CTX_ENONCE = {4: {**CTX_EX[4], "P_T(M)": PTM_p, "p": P}}
TR = standard_transformations + (rationalize,)


def argument(e, j):
    """Contenu de l'accolade ouverte en e[j] et position après elle."""
    if j >= len(e) or e[j] != "{":
        raise ValueError
    prof, k = 0, j
    while True:
        prof += {"{": 1, "}": -1}.get(e[k], 0)
        if prof == 0:
            return e[j + 1:k], k + 1
        k += 1


def commande(e, motif, n, gabarit):
    while True:
        m = re.search(motif, e)
        if not m:
            return e
        j, args = m.end(), []
        for _ in range(n):
            a, j = argument(e, j)
            args.append(a)
        e = e[:m.start()] + gabarit.format(*args) + e[j:]


def sympy_de(e, ctx):
    """Fragment LaTeX → valeur exacte (probabilités nommées et p remplacées par leur valeur), ou None."""
    e = e.strip().rstrip(".,")
    if not e:
        return None
    cles = list(ctx)
    for nom_ in sorted(cles, key=len, reverse=True):
        e = re.sub(rf"(?<![A-Za-z\\]){re.escape(nom_)}(?![A-Za-z_{{])", f"(nom{cles.index(nom_)})", e)
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        e = commande(e, r"\\d?frac", 2, "(({0})/({1}))")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or re.search(r"[A-Za-z]", re.sub(r"nom\d+", "", e)):
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    e = re.sub(r"(?<=[\d)])\s*\(", "*(", e)        # 0,95p → 0.95*(p)
    try:
        return parse_expr(e, local_dict={f"nom{i}": (v if isinstance(v, sp.Basic) else R(v)) for i, v in enumerate(ctx.values())},
                          transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


OPS = r"(=|<|>|\\approx|\\neq)"
nb_relations = nb_differents = nb_noms = nb_arrondis = nb_p = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (5{,}97 → 2 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*-?\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


def avec_p(x):
    return P in x.free_symbols


def relations_seg(seg, ctx, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_differents, nb_noms, nb_arrondis, nb_p
    n = 0
    morceaux = re.split(OPS, seg)
    textes = morceaux[0::2]
    valeurs = [sympy_de(t, ctx) for t in textes]
    for i, op in enumerate(morceaux[1::2]):
        a, b = valeurs[i], valeurs[i + 1]
        if a is None or b is None:
            continue
        sym = avec_p(a) or avec_p(b)
        if sym and op == "=" and (a == P or b == P):
            continue    # « avec p = 0,1 » : on donne une valeur à p
        n += 1
        nb_relations += 1
        nb_p += sym
        if re.search(r"P\(|P_|(?<![A-Za-z\\])p(?![A-Za-z])", textes[i] + textes[i + 1]):
            nb_noms += 1
        quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
        if op == "=":
            ok(sp.simplify(a - b) == 0, f"égalité fausse, {quoi} ({a} ≠ {b})")
        elif op == r"\neq":
            nb_differents += 1
            ok(sp.simplify(a - b) != 0, f"« ≠ » faux, {quoi}")
        elif op == r"\approx":
            d = decimales(textes[i + 1])
            ok(d is not None and not sym, f"valeur approchée sans nombre arrondi à droite, {quoi}")
            if d is not None and not sym:
                nb_arrondis += 1
                ok(a != b and b.is_Rational and arrondi(F(int(a.p), int(a.q)), d) == F(int(b.p), int(b.q)), f"arrondi faux, {quoi} ({float(a):.5f})")
        elif sym:
            rel = sp.Lt(a, b) if op == "<" else sp.Gt(a, b)
            ok(sp.solveset(rel, P, sp.Interval.open(0, 1)) == sp.Interval.open(0, 1), f"inégalité fausse pour une valeur de p de ]0 ; 1[, {quoi}")
        else:
            ok({"<": a < b, ">": a > b}[op], f"inégalité fausse, {quoi}")
    return n


nb_equivalences = 0


def bloc_equivalences(b, ctx, ou):
    """Bloc « … ⩾ … ⟺ … ⩾ … » : chaque ligne a le même ensemble de solutions sur ]0 ; 1[."""
    global nb_equivalences, nb_relations
    b = re.sub(r"\\(begin|end)\{aligned\}", " ", b).replace("&", " ").replace("\\\\", " ")
    sols = []
    for partie in b.split("\\iff"):
        g, _, d = partie.partition("\\geqslant")
        a, c = sympy_de(g, ctx), sympy_de(d, ctx)
        ok(a is not None and c is not None, f"{ou} : membre illisible dans « {partie.strip()} »")
        if a is not None and c is not None:
            sols.append(sp.solveset(sp.Ge(a, c), P, sp.Interval.open(0, 1)))
    ok(len(sols) >= 3 and all(s == SOL4 for s in sols), f"{ou} : équivalences fausses {sols}")
    nb_equivalences += len(sols) - 1
    nb_relations += len(sols) - 1
    return len(sols) - 1


def lignes_bloc(b):
    """Lignes d'un bloc $$…$$ ; une ligne « &= … » continue la précédente (son dernier membre)."""
    b = re.sub(r"\\(begin|end)\{aligned\}", " ", b)
    sortie, prec = [], None
    for ligne in re.split(r"\\\\", b):
        ligne = ligne.replace("&", " ").strip()
        if not ligne:
            continue
        if re.match(r"^(=|\\approx|\\neq|<|>)", ligne) and prec is not None:
            ligne = prec + " " + ligne
        sortie.append(ligne)
        prec = re.split(OPS, ligne)[-1]
    return sortie


def relations(texte, ctx, ou, blocs=True):
    """Toutes les relations d'un texte ; chaque bloc de calcul $$…$$ doit en contenir au moins une."""
    for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S):
        if "\\iff" in b:
            n = bloc_equivalences(b, ctx, ou)
        else:
            n = sum(relations_seg(ligne, ctx, ou) for ligne in lignes_bloc(b))
        if blocs:
            ok(n > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, ctx, ou)


def ctx_de(k, q=None):
    return {**CTX_EX[k], **CTX_Q.get((k, q), {})}


for k in range(1, NB_EXOS + 1):
    relations(enonce(k), CTX_ENONCE.get(k, ctx_de(k)), f"Ex{k} énoncé")
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        relations(question(k, q), ctx_de(k, q), f"Ex{k} Q{q}")
ok(nb_relations >= 165, f"seulement {nb_relations} relations recalculées dans la page")
ok(nb_noms >= 98, f"seulement {nb_noms} relations avec une probabilité nommée ou p")
ok(nb_p >= 12, f"seulement {nb_p} relations avec la lettre p")
ok(nb_equivalences == 3, f"{nb_equivalences} équivalences contrôlées (3 attendues)")
ok(nb_differents >= 16, f"seulement {nb_differents} « ≠ » contrôlés (erreurs fréquentes)")
ok(nb_arrondis >= 8, f"seulement {nb_arrondis} arrondis contrôlés")
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():
        ok(decimales(m.group(1).split("\n")[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")
# chaque erreur fréquente contient un « ≠ » ou un calcul refait
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        e_ = erreur(k, q)
        ok("\\neq" in e_ or "\\dfrac" in e_ or "=" in e_, f"Ex{k} Q{q} : erreur fréquente sans calcul")

# l'inéquation : le bloc existe, et sa dernière ligne donne bien 3/98
q44 = question(4, 4)
ok(q44.count("\\iff") == 3 and "p \\geqslant \\dfrac{0{,}015}{0{,}49}" in q44, "Ex4 Q4 : bloc de l'inéquation")
ecrit("Comme $0{,}92p + 0{,}03 > 0$", q44, "Ex4 Q4 : signe du dénominateur avant de multiplier")
ecrit("$\\dfrac{0{,}015}{0{,}49} = \\dfrac{3}{98} \\approx 0{,}031$", q44, "Ex4 Q4 : valeur du seuil")

# Données des énoncés (tableau à compléter)


def lignes_tableau(texte):
    sortie = []
    for l_ in texte.splitlines():
        if re.match(r"^\| (\$S\$|\$\\overline\{S\}\$|Total) \|", l_):
            sortie.append([c.strip() for c in l_.strip().strip("|").split("|")][1:])
    return sortie


def valeur(c):
    return int(c.strip("$").replace("\\,", "")) if c else None


T_EN = lignes_tableau(enonce(1))
ok(len(T_EN) == 3 and all(len(r) == 3 for r in T_EN), "Ex1 : tableau de l'énoncé (3 × 3)")
donnees = {(i, j) for i, r in enumerate(T_EN) for j, c in enumerate(r) if c}
ok(donnees == FIG.DONNES_EX1, f"Ex1 : cases données {sorted(donnees)} = cases non calculées du schéma")
ok(all(valeur(T_EN[i][j]) == TAB1[i][j] for i, j in donnees), "Ex1 : valeurs du tableau de l'énoncé")
T_CO = lignes_tableau(question(1, 1))
ok([[valeur(c) for c in r] for r in T_CO] == TAB1, "Ex1 Q1 : tableau complété")
for frag in ("600 - 360 &= 240", "108 + 48 &= 156", "600 - 156 &= 444", "360 - 108 &= 252", "240 - 48 &= 192"):
    ecrit(frag, question(1, 1), "Ex1 Q1 : calculs du tableau")
for frag in ("Sur $10\\,000$ personnes, $200$ sont malades et $190$ d’entre elles ont un test positif",
             "parmi les $9\\,800$ personnes saines, $294$ ont aussi un test positif", "$190 + 294 = 484$ tests positifs"):
    ecrit(frag, question(4, 3), "Ex4 Q3 : fréquences naturelles")
ecrit("Les quatre questions sont indépendantes.", enonce(3), "Ex3")
ecrit("avec $0 < p < 1$", enonce(4), "Ex4 : intervalle de p")

# « …, soit 2,9 % » : chaque écriture décimale ou en pourcentage annoncée est égale (ou arrondie, avec « environ »)
nb_soit = 0
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        for m in re.finditer(r"\$([^$]+)\$, soit (environ )?\$([^$]+)\$", question(k, q)):
            if "{,}" not in m.group(3) and "\\%" not in m.group(3):
                continue
            nb_soit += 1
            gauche = sympy_de(re.split(OPS, m.group(1))[-1], ctx_de(k, q))
            droite = m.group(3).strip()
            en_pct = droite.endswith("\\%")
            droite = droite.replace("\\,\\%", "").replace("\\%", "").strip()
            b = sympy_de(droite, ctx_de(k, q))
            quoi = f"Ex{k} Q{q} : « {m.group(0)} »"
            if gauche is None or b is None:
                ok(False, f"{quoi} illisible")
                continue
            a = gauche * (100 if en_pct else 1)
            if m.group(2):
                d = decimales(droite)
                ok(d is not None and a != b and arrondi(F(int(a.p), int(a.q)), d) == F(int(b.p), int(b.q)), f"{quoi} : arrondi faux")
            else:
                ok(a == b, f"{quoi} : valeurs différentes")
ok(nb_soit >= 6, f"seulement {nb_soit} « soit » contrôlés")

# Résultats écrits
for (k, q), frags in {
        (1, 1): ["Il y a $240$ externes et $156$ inscrits à l’AS", "$252$ demi-pensionnaires et $192$ externes"],
        (1, 2): ["$P(D) = 0{,}6$, $P(S) = 0{,}26$ et $P(D \\cap S) = 0{,}18$"],
        (1, 3): ["plus fréquente chez les demi-pensionnaires"], (1, 4): ["$P_S(D) = \\dfrac{9}{13}$", "plus des deux tiers"],
        (2, 1): ["$A$ ($0{,}7$) et $\\overline{A}$ ($0{,}3$)", "$D$ ($0{,}02$) et $\\overline{D}$ ($0{,}98$)", "$D$ ($0{,}05$) et $\\overline{D}$ ($0{,}95$)"],
        (2, 2): ["$P(A \\cap D) = 0{,}014$"], (2, 3): ["$P(D) = 0{,}029$"],
        (2, 4): ["$P_D(A) = \\dfrac{14}{29} \\approx 0{,}483$", "un peu moins de la moitié"],
        (3, 1): ["$A$ et $B$ sont indépendants", "$A$ et $C$ ne le sont pas", "$P_C(A) = \\dfrac{2}{3}$"],
        (3, 2): ["$P(E \\cap F) = 0{,}1$ et $P(E \\cup F) = 0{,}55$"], (3, 3): ["$E$ et $\\overline{F}$ sont indépendants"],
        (3, 4): ["exactement une fois avec la probabilité $0{,}32$", "au moins une fois avec la probabilité $0{,}96$"],
        (4, 1): ["$P(M \\cap T) = 0{,}019$"], (4, 2): ["$P(T) = 0{,}048\\,4$"],
        (4, 3): ["$P_T(M) \\approx 0{,}393$", "moins de $40\\,\\%$"],
        (4, 4): ["$P_T(M) = \\dfrac{0{,}95p}{0{,}92p + 0{,}03}$", "au moins égal à $\\dfrac{3}{98}$"]}.items():
    for frag in frags:
        ecrit(frag, resultat(k, q), f"Ex{k} Q{q} : résultat")
ok(TAB1[1][0] == 252 and TAB1[1][1] == 192, "Ex1 Q1 : cases du résultat")

# FAQ (exemples différents de ceux des exercices et des pages liées)
faq = " ".join(r for _, r in INFO["faq"])
ok(F("0.2") / F("0.5") == F("0.4"), "FAQ 1")
ecrit("P_A(B) = 0,2 / 0,5 = 0,4", faq, "FAQ 1")
ok(F("0.45") * F("0.2") == F("0.09"), "FAQ 2")
ecrit("0,45 × 0,2 = 0,09", faq, "FAQ 2")
ecrit("P_F(L) = 0,2", faq, "FAQ 2")
ok(1 - F("0.35") == F("0.65"), "FAQ 3")
ecrit("P_A(B̄) = 0,65", faq, "FAQ 3")
ok(F("0.12") + F("0.21") == F("0.33"), "FAQ 4")
ecrit("on obtient P(B) = 0,33", faq, "FAQ 4")
ok(F("0.5") * F("0.6") == F("0.3"), "FAQ 5")
ecrit("0,5 × 0,6 = 0,3", faq, "FAQ 5")
ok(F(350, 840) == F(5, 12) and 350 <= 840 <= 1200, "FAQ 6")
ecrit("350/840 = 5/12", faq, "FAQ 6")
for x_ in ("{0{,}2}{0{,}5}", "0{,}45", "0{,}35", "0{,}12", "0{,}21", "0{,}5 \\times 0{,}6", "{350}{840}", "{5}{12}"):
    ok(x_ not in CORPS, f"la FAQ reprend un calcul des exercices : {x_}")
for page in INFO["liees"]:
    autre = (FRONT / "contenu" / page / "formulaire.md").read_text(encoding="utf-8")
    for x_ in ("0,2 / 0,5", "0,45 × 0,2", "0,35", "0{,}35", "0,12 + 0,21", "0,5 × 0,6", "350/840", "{350}{840}",
               "{108}{360}", "{9}{13}", "{14}{29}", "0{,}014", "0{,}029", "0{,}048", "0{,}019", "{3}{98}", "0{,}4 \\times 0{,}25",
               "0{,}16 + 0{,}16", "0{,}96", "dépistage", "demi-pension", "batterie", "archer"):
        # un nombre n'est repris que s'il n'est pas le début d'un autre (« 0{,}96 » n'est pas « 0{,}969 »)
        ok(re.search(re.escape(x_) + r"(?!\d)", autre) is None, f"exemple déjà présent dans {page} : {x_}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
noms = [f["nom"] for f in INFO["figures"]]


def nb(motif, code):
    return len(re.findall(motif, code))


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


RECT = r"\(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\)"


def rects(motif, code):
    return [tuple(map(float, m.groups())) for m in re.finditer(motif + RECT, code)]


def aire(r):
    return (r[2] - r[0]) * (r[3] - r[1])


# Ex1 : mosaïque (aires proportionnelles aux effectifs), tableau
for i, montres, vifs, cadres in ((0, {108, 48}, 0, 0), (2, {108, 48, 252, 192}, 1, 1), (3, {108, 48, 252, 192}, 2, 2), (4, {108, 48}, 1, 0)):
    code = figs[noms[i]]
    cases_ = rects(r"\\filldraw\[fill=[^,]+, draw=otInk, line width=0.7pt\] ", code)
    eff = [aire(r) / (FIG.MW * FIG.MH) * 600 for r in cases_]
    attendu = [TAB1[0][0], TAB1[1][0], TAB1[0][1], TAB1[1][1]]
    ok(len(eff) == 4 and all(abs(e - a) < 0.3 for e, a in zip(eff, attendu)), f"schéma {noms[i]} : aires {[round(e, 1) for e in eff]} ≠ {attendu}")
    ok(abs((cases_[0][2] - cases_[0][0]) / FIG.MW - float(P_D1)) < 1e-3, f"schéma {noms[i]} : largeur de la colonne D")
    ok({int(x) for x in re.findall(r"\{\$(\d+)\$\}", code)} == montres, f"schéma {noms[i]} : effectifs écrits")
    ok(nb(r"fill=otGreen!35", code) == vifs, f"schéma {noms[i]} : {vifs} case(s) de l'AS mise(s) en valeur")
    ok(len(rects(r"\\draw\[otRed, line width=2pt\] ", code)) == cadres, f"schéma {noms[i]} : {cadres} colonne(s) encadrée(s)")
ok(nb(r"\\draw\[otRed, line width=2pt\] \([\d.]+,[\d.]+\) -- ", figs[noms[4]]) == 1, f"schéma {noms[4]} : contour des 156 élèves de l'AS")
cad = rects(r"\\draw\[otRed, line width=2pt\] ", figs[noms[2]])
ok(cad and abs(aire(cad[0]) / (FIG.MW * FIG.MH) - float(P_D1)) < 1e-3, f"schéma {noms[2]} : le cadre rouge entoure la colonne D")
case_tab = [(m.group(1), int(m.group(2))) for m in
            re.finditer(r"fill=(otOrange!18|white), draw=otRule[^\n]*\n[^\n]*\{\$(\d+)\$\}", figs[noms[1]])]
ok([v for _, v in case_tab] == [x for r in TAB1 for x in r], f"schéma {noms[1]} : valeurs du tableau")
ok([f_ == "otOrange!18" for f_, _ in case_tab] == [(i, j) not in donnees for i in range(3) for j in range(3)], f"schéma {noms[1]} : cases calculées en orange")

# Arbres : (probabilité, événement) dans l'ordre du dessin, et feuilles
EVT = re.compile(r"^(\\overline\{[A-Z](_\d)?\}|[A-Z](_\d)?)$")


def lire_arbre(code):
    toks = re.findall(r"\{\$([^$]*)\$\}", code)
    paires = [(toks[k - 1], t) for k, t in enumerate(toks) if EVT.match(t) and k > 0]
    feuilles = [t for k, t in enumerate(toks) if not EVT.match(t) and (k + 1 == len(toks) or not EVT.match(toks[k + 1]))]
    return paires, feuilles


def attendu_arbre(a, sa, sna, n1, n2):
    nn1, nn2 = rf"\overline{{{n1}}}", rf"\overline{{{n2}}}"
    return [(dec(a), n1), (dec(sa), n2), (dec(1 - sa), nn2), (dec(1 - a), nn1), (dec(sna), n2), (dec(1 - sna), nn2)]


ARBRES = {6: (pA2, dA2, dB2, "A", "D"), 7: (pA2, dA2, dB2, "A", "D"), 8: (pA2, dA2, dB2, "A", "D"), 14: (T3, T3, T3, "R_1", "R_2"),
          16: (M4, S4, FP4, "M", "T"), 17: (M4, S4, FP4, "M", "T")}
for i, (a, sa, sna, n1, n2) in ARBRES.items():
    paires, feuilles = lire_arbre(figs[noms[i]])
    ok(paires == attendu_arbre(a, sa, sna, n1, n2), f"schéma {noms[i]} : branches {paires}")
    p1, p2 = FIG.arbre_proba(a, sa, sna, n1, n2)
    ok(sum(p1.values()) == 1 and all(sum(v for (x, _), v in p2.items() if x == i1) == 1 for i1 in p1), f"schéma {noms[i]} : sommes des branches")
ROUGES = {6: 0, 7: 2, 8: 4, 14: 4, 16: 2, 17: 4}
for i, n_ in ROUGES.items():
    ok(nb(r"\\draw\[otRed, line width=1.6pt\]", figs[noms[i]]) == n_, f"schéma {noms[i]} : {n_} branches en rouge")
_, f14 = lire_arbre(figs[noms[14]])
ok(f14 == [dec(TIRS[(True, True)]), dec(TIRS[(True, False)]), dec(TIRS[(False, True)]), dec(TIRS[(False, False)])], f"schéma {noms[14]} : feuilles {f14}")
for i, feuille in ((7, "0{,}7 \\times 0{,}02 = 0{,}014"), (16, "0{,}02 \\times 0{,}95 = 0{,}019"), (17, "0{,}98 \\times 0{,}03 = 0{,}029\\,4")):
    ok(feuille in lire_arbre(figs[noms[i]])[1], f"schéma {noms[i]} : feuille du chemin")


def feuilles_couleur(code):
    """Textes écrits au bout des chemins (nœuds ancrés à l'ouest), avec leur couleur : rouge = chemin tracé en rouge."""
    return [(c, t) for c, t in re.findall(r"\\node\[anchor=west, text=([\w!]+), [^\]]*\] at \([^)]*\) \{\$([^$]*)\$\};", code)]


for i, rouges_ in {7: ["0{,}7 \\times 0{,}02 = 0{,}014"], 8: ["0{,}014", "0{,}3 \\times 0{,}05 = 0{,}015"], 14: ["0{,}16", "0{,}16"],
                   16: ["0{,}02 \\times 0{,}95 = 0{,}019"], 17: ["0{,}019", "0{,}98 \\times 0{,}03 = 0{,}029\\,4"]}.items():
    fc = feuilles_couleur(figs[noms[i]])
    ok([t for c, t in fc if c == "otRed"] == rouges_, f"schéma {noms[i]} : chemins rouges {fc}")
ok([t for c, t in feuilles_couleur(figs[noms[14]]) if c != "otRed"] == ["0{,}64", "0{,}04"], f"schéma {noms[14]} : chemins non rouges")

# Ex2 : batteries de l'énoncé, barre de la question 4
ok(nb(r"\\filldraw\[fill=otNavy!20", figs[noms[5]]) == 7 and nb(r"\\filldraw\[fill=otOrange!20", figs[noms[5]]) == 3, f"schéma {noms[5]} : 7 batteries A, 3 B")
for x_ in (f"{int(dA2 * 100)} \\% défectueuses", f"{int(dB2 * 100)} \\% défectueuses", "7 de A, 3 de B"):
    ecrit(x_, textes_affiches(figs[noms[5]]), f"schéma {noms[5]}")
bA = rects(r"\\filldraw\[fill=otNavy!25, draw=otNavy, line width=0.9pt\] ", figs[noms[9]])
bB = rects(r"\\filldraw\[fill=otOrange!25, draw=otOrange, line width=0.9pt\] ", figs[noms[9]])
ok(len(bA) == len(bB) == 1 and abs((bA[0][2] - bA[0][0]) / (bB[0][2] - bB[0][0]) - float(P_AD2 / P_nAD2)) < 1e-3, f"schéma {noms[9]} : barre 14 / 15")

# Ex3 : faces du dé, pastilles des événements, carré unité
for i in (10, 11):
    code = figs[noms[i]]
    faces = [float(m.group(1)) for m in re.finditer(r"\\filldraw\[fill=white, draw=otInk, line width=0.9pt, rounded corners=2.5pt\] \(([\d.]+),", code)]
    morceaux = re.split(r"\\filldraw\[fill=white, draw=otInk, line width=0.9pt, rounded corners=2.5pt\]", code)[1:]
    ok(len(faces) == 6 and [nb(r"circle \(1.5pt\)", mo) for mo in morceaux] == [1, 2, 3, 4, 5, 6], f"schéma {noms[i]} : les six faces")
    x0 = faces[0]

    def face_de(x):
        return round((x - x0 - FIG.DE_C / 2) / FIG.DE_PAS) + 1

    for coul, ens in (("otNavy", A3), ("otGreenDark", B3), ("otOrange", C3)):
        vus = {face_de(float(x)) for x in re.findall(rf"\\fill\[{coul}\] \(([\d.]+),[\d.]+\) circle \(0.11\)", code)}
        ok(vus == ens, f"schéma {noms[i]} : pastilles {coul} sous {sorted(vus)}")
fonds = rects(r"\\fill\[otRed!12\] ", figs[noms[11]])
ok({round((r[0] + 0.12 - 0.75) / FIG.DE_PAS) + 1 for r in fonds} == A3 & B3 and len(fonds) == 2, f"schéma {noms[11]} : A ∩ B mis en valeur")
C2 = FIG.CARRE ** 2
ok(len(rects(r"\\fill\[otRed!45\] ", figs[noms[12]])) == 1 and abs(aire(rects(r"\\fill\[otRed!45\] ", figs[noms[12]])[0]) / C2 - float(PEF3)) < 1e-3,
   f"schéma {noms[12]} : aire de E ∩ F")
ok(abs(sum(aire(r) for r in rects(r"\\fill\[otGreen!30\] ", figs[noms[12]])) / C2 - float(PE3 + PF3 - PEF3)) < 1e-3, f"schéma {noms[12]} : aire de E ∪ F")
ok(abs(sum(aire(r) for r in rects(r"\\fill\[otOrange!30\] ", figs[noms[13]])) / C2 - float(PE3 - PEF3)) < 1e-3, f"schéma {noms[13]} : aire de E ∩ non F")
for i in (12, 13):
    bE = rects(r"\\draw\[otNavy, line width=1.1pt\] ", figs[noms[i]])
    bF = rects(r"\\draw\[otGreenDark, line width=1.1pt\] ", figs[noms[i]])
    ok(abs(aire(bE[0]) / C2 - float(PE3)) < 1e-3 and abs(aire(bF[0]) / C2 - float(PF3)) < 1e-3, f"schéma {noms[i]} : bandes E (0,4) et F (0,25)")

# Ex4 : 20 malades sur 1 000, barre des tests positifs, courbe
ok(nb(r"\\fill\[otRed\] \([\d.]+,[\d.]+\) circle \(0.055\)", figs[noms[15]]) == int(1000 * M4)
   and nb(r"\\fill\[otMuted!45\] \([\d.]+,[\d.]+\) circle \(0.04\)", figs[noms[15]]) == 1000 - int(1000 * M4), f"schéma {noms[15]} : 20 malades sur 1 000")
pos = re.findall(r"\\fill\[[^\]]+\] \(([\d.]+),([\d.]+)\) circle \(0.0[45]5?\)", figs[noms[15]])
ok(len(set(pos)) == 1000, f"schéma {noms[15]} : 1 000 positions distinctes")
bV = rects(r"\\filldraw\[fill=otRed!25, draw=otRed, line width=0.9pt\] ", figs[noms[18]])
bS = rects(r"\\filldraw\[fill=otNavy!12, draw=otNavy, line width=0.9pt\] ", figs[noms[18]])
ok(len(bV) == len(bS) == 1 and abs((bV[0][2] - bV[0][0]) / (bS[0][2] - bS[0][0]) - vrais / faux) < 1e-3, f"schéma {noms[18]} : barre 190 / 294")
for x_ in (f"{vrais} malades", f"{faux} personnes saines", f"{vrais + faux} tests positifs"):
    ecrit(x_, textes_affiches(figs[noms[18]]), f"schéma {noms[18]}")
code = figs[noms[19]]
ligne = next(l_ for l_ in code.splitlines() if l_.startswith("\\draw[otNavy, line width=1.4pt]"))
pts = [(float(a), float(b)) for a, b in re.findall(r"\(([\d.]+),([\d.]+)\)", ligne)]
X0, Y0 = pts[0]
KX = (pts[-1][0] - X0) / 0.1
m = re.search(r"\(([\d.]+),([\d.]+)\) \{\$1\$\}", code)
KY = float(m.group(2)) - Y0 if m else 1
ok(len(pts) == 101 and abs(KX - 70) < 1e-2 and abs(KY - 3.2) < 1e-2, f"schéma {noms[19]} : repère")
ecarts = [abs((y - Y0) / KY - float(PTM_p.subs(P, W(round((x - X0) / KX * 1000), 1000)))) for x, y in pts]
ok(max(ecarts) < 2e-3, f"schéma {noms[19]} : courbe (écart {max(ecarts):.4f})")
for v in range(0, 11, 2):
    lab = "0" if v == 0 else dec(F(v, 100))
    m = re.search(rf"\(([\d.]+),[\d.]+\) \{{\${re.escape(lab)}\$\}}", code)
    ok(m is not None and abs(float(m.group(1)) - X0 - v / 100 * KX) < 2e-3, f"schéma {noms[19]} : graduation {lab}")
rouge = re.search(r"\\fill\[otRed\] \(([\d.]+),([\d.]+)\) circle", code)
orange = re.search(r"\\fill\[otOrange\] \(([\d.]+),([\d.]+)\) circle", code)
ok(rouge and abs(float(rouge.group(1)) - X0 - 3 / 98 * KX) < 2e-3 and abs(float(rouge.group(2)) - Y0 - KY / 2) < 2e-3, f"schéma {noms[19]} : point du seuil")
ok(orange and abs(float(orange.group(1)) - X0 - 0.02 * KX) < 2e-3 and abs(float(orange.group(2)) - Y0 - float(PT_M4) * KY) < 2e-3, f"schéma {noms[19]} : point p = 0,02")
for x_ in ("$p = 0{,}02$ : $P_T(M) \\approx 0{,}393$", "$P_T(M) = 0{,}5$ pour $p \\approx 0{,}031$"):
    ecrit(x_, textes_affiches(code), f"schéma {noms[19]}")


# ce que les schémas écrivent, recalculé comme la page (une ligne « = … » continue la précédente)
def maths_schema(code):
    sortie = []
    for s in re.findall(r"\$([^$]+)\$", code):
        if s.strip().startswith(("=", "\\approx")) and sortie:
            sortie[-1] += " " + s
        else:
            sortie.append(s)
    return sortie


QUESTION_DE = {1: (1, 1), 2: (1, 2), 3: (1, 3), 4: (1, 4), 6: (2, 1), 7: (2, 2), 8: (2, 3), 9: (2, 4),
               11: (3, 1), 12: (3, 2), 13: (3, 3), 14: (3, 4), 16: (4, 1), 17: (4, 2), 18: (4, 3)}
for i, (k, q) in QUESTION_DE.items():
    avant = nb_relations
    for s in maths_schema(figs[noms[i]]):
        relations_seg(s, ctx_de(k, q), f"schéma {noms[i]}")
    if i not in (1, 6):
        ok(nb_relations > avant, f"schéma {noms[i]} : aucune relation recalculée")
for nom_, frag in {
        noms[2]: ["$P(D \\cap S)$", "$= 0{,}18$"], noms[3]: ["$= \\dfrac{108}{360} = 0{,}3$", "$= \\dfrac{48}{240} = 0{,}2$"],
        noms[4]: ["$= \\dfrac{9}{13} \\approx 0{,}69$"], noms[8]: ["$P(D) = 0{,}014 + 0{,}015 = 0{,}029$"],
        noms[9]: ["\\dfrac{0{,}014}{0{,}029} = \\dfrac{14}{29} \\approx 0{,}483"],
        noms[11]: ["\\dfrac{1}{2} \\times \\dfrac{2}{3} = \\dfrac{1}{3} = P(A \\cap B)", "\\dfrac{1}{4} \\neq \\dfrac{1}{3}"],
        noms[12]: ["$= 0{,}4 \\times 0{,}25$", "$= 0{,}55$"], noms[13]: ["$= 0{,}4 \\times 0{,}75$"],
        noms[14]: ["$0{,}16 + 0{,}16 = 0{,}32$", "$1 - 0{,}04 = 0{,}96$"],
        noms[17]: ["$P(T) = 0{,}019 + 0{,}029\\,4 = 0{,}048\\,4$"], noms[18]: ["\\dfrac{0{,}019}{0{,}048\\,4} \\approx 0{,}393"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")

# les schémas des énoncés ne donnent pas la réponse
ENONCES = {noms[0]: ["frac", "P(", "=", "252", "192", "156", "444", "240", "0{,}", "0,"],
           noms[5]: ["frac", "P(", "=", "0{,}", "029", "014", "015", "483"],
           noms[10]: ["frac", "P(", "=", "cap", "0,32", "0,96", "0,64", "0,16", "0{,}"],
           noms[15]: ["frac", "P(", "=", "0{,}", "190", "294", "484", "393"]}
for nom_, interdits in ENONCES.items():
    aff = textes_affiches(figs[nom_])
    ok(len(aff) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in aff, f"le schéma de l'énoncé {nom_} donne « {x_} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
ecrit("tir réussi : 0,8", textes_affiches(figs[noms[10]]), "données du schéma de l'Ex3")
ecrit("1 000 personnes : 20 malades", textes_affiches(figs[noms[15]]), "données du schéma de l'Ex4")

# textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        noms[0]: ["600 élèves", "360 demi-pensionnaires", "108 et les 48"],
        noms[1]: ["108, 48 et 156", "252, 192 et 444", "360, 240 et 600", "en orange"],
        noms[2]: ["P(D) = 0,6", "P(S) = 0,26", "P(D ∩ S) = 0,18"],
        noms[3]: ["P_D(S) = 108/360 = 0,3", "P_D̄(S) = 48/240 = 0,2"], noms[4]: ["P_S(D) = 108/156 = 9/13 ≈ 0,69", "156 élèves"],
        noms[5]: ["7 viennent du fournisseur A", "dont 2 %", "dont 5 %"],
        noms[6]: ["A 0,7 et Ā 0,3", "D 0,02 et D̄ 0,98 après A", "D 0,05 et D̄ 0,95 après Ā", "somme 1"],
        noms[7]: ["P(A ∩ D) = 0,7 × 0,02 = 0,014"], noms[8]: ["0,3 × 0,05 = 0,015", "P(D) = 0,014 + 0,015 = 0,029"],
        noms[9]: ["P_D(A) = 0,014/0,029 = 14/29 ≈ 0,483"], noms[10]: ["(2, 4, 6)", "(1, 2, 3, 4)", "(4, 5, 6)", "0,8"],
        noms[11]: ["A ∩ B = {2 ; 4}", "1/2 × 2/3 = 1/3", "1/4 ≠ 1/3"], noms[12]: ["0,4 × 0,25 = 0,1", "P(E ∪ F) = 0,55"],
        noms[13]: ["0,4 − 0,1 = 0,3 = 0,4 × 0,75"], noms[14]: ["0,64, 0,16, 0,16 et 0,04", "0,16 + 0,16 = 0,32", "1 − 0,04 = 0,96"],
        noms[15]: ["Mille personnes", "20 malades", "2 %"],
        noms[16]: ["M 0,02 et M̄ 0,98", "T 0,95 et T̄ 0,05 après M", "T 0,03 et T̄ 0,97 après M̄", "0,02 × 0,95 = 0,019"],
        noms[17]: ["0,98 × 0,03 = 0,029 4", "P(T) = 0,048 4"],
        noms[18]: ["10 000 personnes", "484 tests positifs", "190 malades", "294 personnes saines", "0,019/0,048 4 ≈ 0,393"],
        noms[19]: ["0,95p/(0,92p + 0,03)", "environ 0,393 pour p = 0,02", "3/98 ≈ 0,031"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")

# ---------------------------------------------------------------- 4. Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs_info = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs_info))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs_info)} figures")
ok(figs_info[-1].get("carte") and figs_info[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok([f["nom"] for f in figs_info] == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
for f in figs_info:
    ok(len(f["alt"]) >= 60, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {p_.stem for p_ in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs_info}, f"images en trop : {pngs - {f['nom'] for f in figs_info}}")
for k in range(1, NB_EXOS + 1):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l'énoncé")
    for q in range(1, 5):
        ok(re.search(r"\[IMAGE_\d+\]", question(k, q)) is not None, f"Ex{k} Q{q} : pas de schéma dans la correction")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » sur une page de lycée")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == NB_EXOS, f"{NB_EXOS} exercices")
ok(re.search(rf"## Exercice {NB_EXOS} : [^\n]+ \{{Lycée\}}\n\n\*[^*]*· Type bac ·", CORPS) is not None, "le dernier exercice doit être type bac")
ok(CORPS.count("Type bac") == 2, "« Type bac » : niveau et tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([n.strip() for _, n in niveaux] == ["Facile", "Moyen", "Moyen", "Type bac"], "tableau des exercices")
for k, th_ in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : {re.escape(th_.strip())} \{{Lycée\}}$", CORPS, re.M) is not None, f"Ex{k} : thème du tableau ≠ titre")
nq = 0
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        nq += 1
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    posees = len(re.findall(r"^\d+\. ", txt.split("[CORRECTION]")[0], re.M))
    corrigees = len(re.findall(r"^#### Question ", txt, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
ok(nq == NB_QUESTIONS, f"{nq} questions corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1, "marqueur ABONNEMENT")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l'exercice 2")
ok("[OUTIL]" not in CORPS and "outil" not in INFO, "pas d'outil sur cette page (décision du 08/12)")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
for chemin in INFO["liees"]:
    ok(f"(/ressources-gratuites/{chemin}/)" in CORPS, f"page liée sans lien dans le texte : {chemin}")
retour = (FRONT / "contenu" / "exercices-corriges" / "probabilites-3e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/probabilites-conditionnelles-premiere"' in retour
   and "(/ressources-gratuites/exercices-corriges/probabilites-conditionnelles-premiere/)" in retour, "lien retour depuis probabilites-3e")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("'" not in json.dumps(INFO["figures"], ensure_ascii=False), "apostrophes typographiques (textes des images)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"] == ["premiere/probabilites-conditionnelles-et-independance", "terminale/probabilites-conditionnelles-et-independance"],
   "chapitre principal en premier (redirection de l'ancienne page)")
ok(INFO["section"] == "premiere" and INFO["niveaux"] == ["Lycée"], "classe et niveau")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_noms} avec des noms, {nb_p} avec p, "
      f"{nb_equivalences} équivalences, {nb_differents} « ≠ », {nb_arrondis} arrondis et {nb_soit} « soit »), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
