# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de dénombrement : Terminale ».

    python -X utf8 -B contenu/exercices-corriges/denombrement-terminale/verifier.py

0. Les données sont relues dans les énoncés de la page, et seulement là ;
   chaque réponse est recomptée par énumération (itertools : suites,
   listes, choix, placements des 9 amis un par un) quand c'est faisable, sinon
   par une autre formule (Vandermonde, symétrie, boucle sur n).
1. Chaque relation écrite dans la page et dans les schémas est recalculée avec
   sympy en valeurs exactes (factorielles, k parmi n, fractions, puissances,
   « ⋯ » développés) : une égalité doit être exacte, une comparaison vraie,
   chaque « ≈ » la valeur exacte arrondie (écriture scientifique comprise),
   chaque chaîne « ⟺ » doit garder les mêmes solutions à chaque maillon.
2. Les phrases de réponse sont réécrites à partir des données recomptées et
   doivent figurer telles quelles, une seule fois (tests de mutation).
3. Les schémas : données, nombres affichés, barres et courbe à l'échelle,
   énoncés sans les réponses, textes des images.
4. Référencement et forme de la page (4 exercices, consigne du 08/12/2026),
   liens retour, exemples non repris des pages liées ni du chapitre.

Variables d'environnement (tests de mutation) : DN_TEXTE (autre texte),
DN_FIGURES (autre dossier de figures), DN_ARRET=1 (s'arrêter à la première faute).
"""
import itertools
import json
import math
import os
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
TEXTE = Path(os.environ.get("DN_TEXTE", ICI / "formulaire.md")).read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("\n---\n")[0].lstrip("-\n"))
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)
        if os.environ.get("DN_ARRET"):          # tests de mutation : s'arrêter à la première faute
            print("ERREUR :", quoi)
            sys.exit(1)


def epingle(fragment, quoi, ou=None):
    ou = CORPS if ou is None else ou
    ok(ou.count(fragment) == 1, f"phrase absente ou en double : {quoi} ({fragment})")


R = sp.Rational
c_, perm_, fact = math.comb, math.perm, math.factorial


def esp(v):
    """Entier écrit comme dans la page : 1\\,906\\,884."""
    return f"{int(v):,}".replace(",", "\\,")


def dec(v, d):
    """Valeur approchée à d décimales, écrite comme dans la page : 0{,}430."""
    return f"{float(v):.{d}f}".replace(".", "{,}")


def lu(motif, quoi, groupe=1, n=None):
    m = re.search(motif, CORPS)
    ok(m is not None, f"donnée introuvable dans l’énoncé : {quoi}")
    if m is None:
        print("\n".join(erreurs))
        sys.exit(1)
    return int(m.group(groupe)) if n is None else tuple(int(m.group(j)) for j in n)


# ---------------------------------------------------------------- 0. Données des énoncés, réponses recomptées
N1 = lu(r"La playlist de Jade contient \$(\d+)\$ chansons différentes\.", "Ex1 : nombre de chansons")
KR = lu(r"Combien de suites de \$(\d+)\$ chansons peut-on entendre \?", "Ex1 Q1 : longueur des suites")
ok(re.search(rf"il en choisit une au hasard parmi les \${N1}\$, éventuellement la même\.", CORPS) is not None, "Ex1 Q1 : avec répétition")
ok(re.search(rf"le lecteur joue les \${N1}\$ chansons, chacune une seule fois\.", CORPS) is not None, "Ex1 Q2 : toutes les chansons, sans répétition")
KA = lu(r"combien y a-t-il de possibilités pour les \$(\d+)\$ premières chansons jouées, dans l’ordre \?", "Ex1 Q3")
KF = lu(r"Jade marque \$(\d+)\$ chansons de la playlist comme favorites, sans ordre\. Combien de choix de \$(\d+)\$ favorites", "Ex1 Q4")
ok(lu(r"Combien de choix de \$(\d+)\$ favorites sont possibles \?", "Ex1 Q4 bis") == KF, "Ex1 Q4 : même nombre de favorites")
K2, N2, NL, NV = lu(r"le client choisit \$(\d+)\$ garnitures différentes parmi les \$(\d+)\$ de la carte, \$(\d+)\$ légumes et \$(\d+)\$ viandes\.",
                    "Ex2 : garnitures", n=(1, 2, 3, 4))
ok(NL + NV == N2, "Ex2 : légumes + viandes = garnitures de la carte")
V2 = lu(r"2\. Combien de ces pizzas ont exactement \$(\d+)\$ viandes \?", "Ex2 Q2")
ok(re.search(r"3\. Combien de ces pizzas ont au moins une viande \?", CORPS) is not None, "Ex2 Q3")
GL = lu(r"le client peut prendre autant de garnitures qu’il veut parmi les \$(\d+)\$, chacune au plus une fois, et même aucune\.", "Ex2 Q4")
ok(GL == N2, "Ex2 Q4 : les mêmes garnitures")
GM = lu(r"Combien ont au moins \$(\d+)\$ garnitures \?", "Ex2 Q4 : au moins")
AMIS = lu(r"Neuf amis, dont Inès et Malik, ont réservé \$(\d+)\$ sièges côte à côte", "Ex3 : sièges réservés")
ok(AMIS == 9 and lu(r"De combien de façons les \$(\d+)\$ amis peuvent-ils s’asseoir \?", "Ex3 Q1") == AMIS, "Ex3 : neuf amis, neuf sièges")
S12 = lu(r"ils trouvent une rangée de \$(\d+)\$ sièges libres et s’y installent tous les \$(\d+)\$, trois sièges restant vides\.", "Ex3 Q4")
ok(lu(r"s’y installent tous les \$(\d+)\$, trois", "Ex3 Q4 bis") == AMIS and S12 - AMIS == 3, "Ex3 Q4 : trois sièges vides")
K4, N4, C4 = lu(r"cocher \$(\d+)\$ numéros différents parmi \$(\d+)\$ et \$1\$ numéro chance parmi \$(\d+)\$\.", "Ex4 : grille", n=(1, 2, 3))
ok(lu(r"Au tirage, \$(\d+)\$ numéros parmi \$(\d+)\$ et \$1\$ numéro chance parmi \$(\d+)\$ sont tirés au hasard", "Ex4 : tirage", n=(1, 2, 3))
   == (K4, N4, C4), "Ex4 : le tirage a la même forme que la grille")
B3 = lu(r"Montrer que la probabilité \$p\$ d’avoir exactement \$(\d+)\$ bons numéros", "Ex4 Q3")
m_ = re.search(r"le plus petit entier \$n\$ tel que \$P\(X \\geqslant 1\) \\geqslant (\d+)\{,\}(\d+)\$", CORPS)
ok(m_ is not None, "Ex4 Q5 : seuil")
SEUIL = Fraction(int(m_.group(1) + m_.group(2)), 10 ** len(m_.group(2))) if m_ else Fraction(3, 4)

# exercice 1 : énumération
E1 = {1: sum(1 for _ in itertools.product(range(N1), repeat=KR)), 2: fact(N1),
      3: sum(1 for _ in itertools.permutations(range(N1), KA)), 4: sum(1 for _ in itertools.combinations(range(N1), KF))}
ok(E1[2] == math.prod(range(1, N1 + 1)) and E1[3] == fact(N1) // fact(N1 - KA) and E1[4] * fact(KF) == E1[3] and KA == KF,
   "Ex1 : 13!, arrangements et combinaisons recomptés")
# exercice 2 : énumération des pizzas (V = viande, L = légume)
CARTE = ["L"] * NL + ["V"] * NV
PIZZAS = list(itertools.combinations(range(N2), K2))
nv = lambda pz: sum(CARTE[i] == "V" for i in pz)
PARTS2 = [sum(1 for pz in PIZZAS if nv(pz) == j) for j in range(K2 + 1)]
TOUTES = list(itertools.product((0, 1), repeat=N2))
E2 = {1: len(PIZZAS), 2: PARTS2[V2], 3: sum(PARTS2[1:]), 4: len(TOUTES), "4b": sum(1 for t_ in TOUTES if sum(t_) >= GM)}
FAUX23 = sum(1 for v in range(NL, N2) for _ in itertools.combinations([i for i in range(N2) if i != v], K2 - 1))
ok(E2[1] == c_(N2, K2) and E2[3] == E2[1] - c_(NL, K2) and E2[4] == 2 ** N2 and E2["4b"] == 2 ** N2 - 1 - N2, "Ex2 : pizzas recomptées")
# exercice 3 : les 9! placements, un par un (Inès = 0, Malik = 1)
PL = 0
COTE = 0
for pl in itertools.permutations(range(AMIS)):
    PL += 1
    COTE += abs(pl.index(0) - pl.index(1)) == 1
E3 = {1: PL, 2: COTE, 3: PL - COTE, 4: perm_(S12, AMIS)}
ok(E3[1] == fact(AMIS) and E3[2] == 2 * fact(AMIS - 1) and E3[4] == c_(S12, AMIS) * fact(AMIS) == fact(S12) // fact(S12 - AMIS),
   "Ex3 : placements recomptés")
FR3 = Fraction(E3[3], E3[1])
# exercice 4
G5 = c_(N4, K4)
ok(sum(c_(K4, j) * c_(N4 - K4, K4 - j) for j in range(K4 + 1)) == G5 and G5 == perm_(N4, K4) // fact(K4), "Ex4 : Vandermonde")
E4 = {1: G5 * C4, 2: Fraction(1, G5 * C4), 3: Fraction(c_(K4, B3) * c_(N4 - K4, K4 - B3), G5), 4: 1 - Fraction(c_(N4 - K4, K4), G5)}
P3 = E4[3]
ok(0 < SEUIL < 1 and 0 < P3 < 1, "Ex4 Q5 : seuil et probabilité entre 0 et 1")
SEUIL = SEUIL if 0 < SEUIL < 1 else Fraction(3, 4)
NMIN = next((n_ for n_ in range(1, 10 ** 5) if 1 - (1 - float(P3)) ** n_ >= float(SEUIL)), 10 ** 5)
ok(NMIN < 10 ** 5 and 1 - (1 - P3) ** NMIN >= SEUIL, "Ex4 Q5 : plus petit entier introuvable")
N_REEL = math.log(1 - float(SEUIL)) / math.log(1 - float(P3))
ok(NMIN == math.ceil(N_REEL) and 1 - (1 - P3) ** (NMIN - 1) < SEUIL, "Ex4 Q5 : plus petit entier, par boucle")

# ---------------------------------------------------------------- 1. Chaque relation de la page et des schémas
Pn = sp.Symbol("p")
nS = sp.Symbol("n", positive=True)
CTX_P = {"p": R(P3.numerator, P3.denominator)}
CTX = {(4, 0): CTX_P, (4, 3): CTX_P, (4, 5): CTX_P}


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


def suspension(s):
    """Développe « a × ⋯ × b » (facteurs consécutifs) et « 1 + n + n(n−1)/2 + ⋯ + 1 » (une ligne du triangle de Pascal)."""
    def produit(m):
        a, b = int(m.group(1)), int(m.group(2))
        return " \\times ".join(str(v) for v in range(a, b - 1, -1)) if a > b + 1 else "??"
    s = re.sub(r"(\d+) \\times \\dots \\times (\d+)", produit, s)

    def ligne(m):
        n_ = int(m.group(1))
        return " + ".join(str(c_(n_, k)) for k in range(n_ + 1)) if int(m.group(2)) == c_(n_, 2) else "??"
    return re.sub(r"1 \+ (\d+) \+ (\d+) \+ \\dots \+ 1(?!\d)", ligne, s)


TRANSFO = standard_transformations + (implicit_multiplication_application, rationalize)


def vers_sympy(s, ctx):
    s = re.sub(r"(\d)\\,(\d)", r"\1\2", s)
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\,", " ").replace("\\ ", " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("−", "-")
    s = s.replace("\\ln", " log ")
    for nom, nb_, fab in (("\\dbinom", 2, lambda a, b: f" binomial({a},{b}) "), ("\\binom", 2, lambda a, b: f" binomial({a},{b}) "),
                          ("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))")):
        s = macro(s, nom, nb_, fab) if s is not None else None
    if s is None or any(c in s for c in "\\'_:[];%?"):
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+[0-9]*", s))
    locaux = {**ctx, "n": nS, "k": sp.Symbol("k", positive=True), "binomial": sp.binomial, "log": sp.log}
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
    if a.free_symbols or b.free_symbols:
        for z in (2, 3, 5, 7, 11):
            va = a.subs({s_: z for s_ in a.free_symbols})
            vb = b.subs({s_: z for s_ in b.free_symbols})
            if abs(complex(sp.N(va - vb, 40))) > 1e-20 * max(1, abs(complex(sp.N(va, 40)))):
                return False
        return True
    return sp.simplify(a - b) == 0


def compare(a, op, b):
    va, vb = sp.N(a, 60), sp.N(b, 60)
    return {"<": va < vb, ">": va > vb, "\\leqslant": va <= vb, "\\geqslant": va >= vb, "\\neq": va != vb}[op]


OPS = r"(=|<|>|\\leqslant|\\geqslant|\\approx|\\neq)"
NOMBRE = r"-?\d+(?:\\,\d{3})*(?:\{,\}\d+)?"
PASSER = {"n", "k", "p", "X", "A", "B", "C", "x", "y"}
GRILLE_N = list(range(1, 601))
nb = {"egalites": 0, "approx": 0, "comparaisons": 0, "maillons": 0, "factorielles": 0, "binomiaux": 0}


def probas(s):
    return s.replace("P(X \\geqslant 1)", "(1 - (1 - p)^n)").replace("P(X = 0)", "((1 - p)^n)")


def relations(brut, k, q, ou):
    ctx = CTX.get((k, q), {})
    nb["factorielles"] += brut.count("!")
    nb["binomiaux"] += brut.count("binom")
    s = suspension(probas(brut))
    ok("??" not in s, f"{ou} : points de suspension mal placés « {brut} »")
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
            verites.append(tuple(compare(a.subs(nS, z), parts[1], b.subs(nS, z)) for z in GRILLE_N))
        ok(len(set(verites)) == 1 and len(set(verites[0])) == 2, f"{ou} : chaîne d’équivalences fausse « {brut} »")
        nb["maillons"] += len(maillons) - 1
        return
    for m in re.finditer(r"([^=≈<>]+?)\\approx\s*(" + NOMBRE + r")(\s*\\times\s*10\^\{(-?\d+)\})?", s):
        gauche = vers_sympy(re.split(r"\\leqslant|\\geqslant", m.group(1))[-1], ctx)
        if gauche is None or gauche.free_symbols:
            continue
        ecrit_ = m.group(2).replace("\\,", "")
        e10 = int(m.group(4)) if m.group(4) else 0
        nombre = float(ecrit_.replace("{,}", "."))
        d_ = len(ecrit_.split("{,}")[1]) if "{,}" in ecrit_ else 0
        nb["approx"] += 1
        ok(abs(float(sp.N(gauche, 40)) / 10 ** e10 - nombre) <= 0.5 * 10 ** -d_ + 1e-12, f"{ou} : arrondi faux « {brut} » ({float(sp.N(gauche))})")
    if not re.search(OPS, s):
        return
    morceaux_ = re.split(OPS, s)
    membres, ops = morceaux_[0::2], morceaux_[1::2]
    vals = [vers_sympy(m_, ctx) for m_ in membres]
    for i, op in enumerate(ops):
        a, b = vals[i], vals[i + 1]
        if op == "\\approx":
            continue
        if membres[i].strip() in PASSER or membres[i + 1].strip() in PASSER or a is None or b is None:
            continue
        if op == "=":
            nb["egalites"] += 1
            ok(egales(a, b), f"{ou} : égalité fausse « {brut} » ({membres[i].strip()} ≠ {membres[i + 1].strip()})")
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
    return [" ".join(s_.replace("&", " ").replace("\\iff\\ ", "\\iff ").split()) for s_ in stmts]


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux = [(0, 0, parties[0])]
for i in range(1, len(parties), 2):
    k = int(parties[i])
    qs = re.split(r"^#### Question (\d+) :", parties[i + 1], flags=re.M)
    morceaux.append((k, 0, qs[0]))
    morceaux += [(k, int(qs[j]), qs[j + 1]) for j in range(1, len(qs), 2)]
for k, q, txt in morceaux:
    blocs = [s_ for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S) for s_ in enonces_bloc(b)]
    lignes = [" ".join(s_.split()) for s_ in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))]
    for brut in blocs + lignes:
        relations(brut, k, q, f"Ex{k} Q{q}")
NB_PAGE = dict(nb)
ok(nb["egalites"] >= 82 and nb["approx"] >= 12 and nb["comparaisons"] >= 6 and nb["maillons"] == 4 and nb["factorielles"] >= 55
   and nb["binomiaux"] >= 29, f"page : seulement {nb} lus")


def question(k, q):
    for k_, q_, txt in morceaux:
        if (k_, q_) == (k, q):
            return txt
    return ""


def resultat(k, q):
    m = re.search(r"::: resultat\n(.*?)\n:::", question(k, q), re.S)
    return m.group(1) if m else ""


def attention(k, q):
    m = re.search(r"::: attention Erreur fréquente\n(.*?)\n:::", question(k, q), re.S)
    return m.group(1) if m else ""


# ---------------------------------------------------------------- 2. Réponses et phrases refaites à partir des données
# exercice 1
epingle(f"On peut entendre ${N1}^{KR} = {esp(E1[1])}$ suites de ${KR}$ chansons.", "Ex1 Q1 résultat", resultat(1, 1))
epingle(f"Il y a ${N1}! = {esp(E1[2])}$ ordres de lecture possibles, plus de six milliards.", "Ex1 Q2 résultat", resultat(1, 2))
ok(6 * 10 ** 9 < E1[2] < 7 * 10 ** 9, "Ex1 Q2 : plus de six milliards")
epingle(f"Il y a ${N1} \\times {N1 - 1} \\times {N1 - 2} = {esp(E1[3])}$ débuts de lecture possibles.", "Ex1 Q3 résultat", resultat(1, 3))
epingle(f"Il y a $\\dbinom{{{N1}}}{{{KF}}} = {E1[4]}$ choix de ${KF}$ favorites.", "Ex1 Q4 résultat", resultat(1, 4))
epingle(f"Inverser la base et l’exposant : ${KR}^{{{N1}}} = {esp(KR ** N1)}$ ne compte pas des suites de ${KR}$ chansons. La base est le nombre de choix "
        f"à chaque rang, ${N1}$, et l’exposant le nombre de rangs, ${KR}$.", "Ex1 Q1 erreur", attention(1, 1))
ok(round(N1 ** N1 / fact(N1), -2) == 48600, "Ex1 Q2 erreur : 13¹³/13! ≈ 48 600")
epingle(f"${N1}^{{{N1}}} \\approx {dec(N1 ** N1 / 10 ** 14, 1)} \\times 10^{{14}}$ est environ ${esp(round(N1 ** N1 / fact(N1), -2))}$ fois plus grand "
        f"que ${N1}!$.", "Ex1 Q2 erreur", attention(1, 2))
epingle(f"Diviser par ${KA}!$ au lieu de ${N1 - KA}!$ : $\\dfrac{{{N1}!}}{{{KA}!}} = {esp(fact(N1) // fact(KA))}$. Dans $\\dfrac{{n!}}{{(n - k)!}}$, on divise "
        f"par la factorielle du nombre de chansons non choisies, ici ${N1} - {KA} = {N1 - KA}$.", "Ex1 Q3 erreur", attention(1, 3))
epingle(f"Répondre ${esp(E1[3])}$ : c’est le nombre de listes ordonnées. Chaque choix y est compté ${fact(KF)}$ fois, par exemple $ABC$ et $CBA$ sont "
        f"le même choix de favorites.", "Ex1 Q4 erreur", attention(1, 4))
ok(sorted("".join(p_) for p_ in itertools.permutations("ABC")) == sorted(re.findall(r"\$([ABC]{3})\$", question(1, 4))[:6]), "Ex1 Q4 : les 6 ordres")
epingle(f"$13^4 = (13^2)^2 = 169^2 = {esp(E1[1])}$.".replace("13", str(N1)).replace("169", str(N1 * N1)).replace("^4", f"^{KR}"), "Ex1 Q1 calcul")
epingle(f"{N1}! &= {N1} \\times {N1 - 1} \\times {N1 - 2} \\times \\dots \\times 1 \\\\\n&= {esp(E1[2])}", "Ex1 Q2 calcul")
epingle(f"\\dfrac{{{N1}!}}{{{N1 - KA}!}} &= {N1} \\times {N1 - 1} \\times {N1 - 2} \\\\\n&= {esp(E1[3])}", "Ex1 Q3 calcul")
epingle(f"\\dbinom{{{N1}}}{{{KF}}} &= \\dfrac{{{esp(E1[3])}}}{{{KF}!}} = \\dfrac{{{esp(E1[3])}}}{{{fact(KF)}}} \\\\\n&= {E1[4]}", "Ex1 Q4 calcul")
# exercice 2
epingle(f"On peut composer $\\dbinom{{{N2}}}{{{K2}}} = {E2[1]}$ pizzas du jour différentes.", "Ex2 Q1 résultat", resultat(2, 1))
epingle(f"$\\dbinom{{{NV}}}{{{V2}}} \\times \\dbinom{{{NL}}}{{{K2 - V2}}} = {E2[2]}$ pizzas ont exactement ${V2}$ viandes.", "Ex2 Q2 résultat", resultat(2, 2))
epingle(f"${E2[1]} - \\dbinom{{{NL}}}{{{K2}}} = {E2[3]}$ pizzas ont au moins une viande.", "Ex2 Q3 résultat", resultat(2, 3))
epingle(f"On peut composer $2^{{{N2}}} = {esp(E2[4])}$ pizzas, dont ${esp(E2['4b'])}$ ont au moins ${GM}$ garnitures.", "Ex2 Q4 résultat", resultat(2, 4))
A23 = perm_(N2, K2)
epingle(f"Répondre ${A23}$ : jambon, olives, poivrons et poivrons, jambon, olives donnent la même pizza. Chaque pizza est comptée ${K2}! = {fact(K2)}$ fois "
        f"dans les ${A23}$ listes.", "Ex2 Q1 erreur", attention(2, 1))
epingle(f"Additionner les deux choix : ${c_(NV, V2)} + {NL} = {c_(NV, V2) + NL}$. Pour chacun des ${c_(NV, V2)}$ couples de viandes, on peut prendre "
        f"n’importe lequel des ${NL}$ légumes : il faut multiplier.", "Ex2 Q2 erreur", attention(2, 2))
ok(FAUX23 == NV * c_(N2 - 1, K2 - 1) and FAUX23 > E2[1], "Ex2 Q3 erreur : 225 > 165, recompté")
epingle(f"Choisir d’abord une viande, puis ${K2 - 1}$ garnitures parmi les ${N2 - 1}$ autres : ${NV} \\times \\dbinom{{{N2 - 1}}}{{{K2 - 1}}} = {FAUX23}$, "
        f"plus que les ${E2[1]}$ pizzas !", "Ex2 Q3 erreur", attention(2, 3))
epingle(f"Écrire ${N2}^2 = {N2 ** 2}$ au lieu de $2^{{{N2}}}$ : il y a $2$ choix, mettre ou non, pour chacune des ${N2}$ garnitures, donc $2$ multiplié "
        f"${N2}$ fois par lui-même.", "Ex2 Q4 erreur", attention(2, 4))
epingle(f"${N2} \\times {N2 - 1} \\times {N2 - 2} = {A23}$ façons de choisir ${K2}$ garnitures l’une après l’autre.", "Ex2 Q1 étape")
epingle(f"\\dbinom{{{N2}}}{{{K2}}} &= \\dfrac{{{A23}}}{{{K2}!}} = \\dfrac{{{A23}}}{{{fact(K2)}}} \\\\\n&= {E2[1]}", "Ex2 Q1 calcul")
epingle(f"$\\dbinom{{{NV}}}{{{V2}}} = \\dfrac{{{NV} \\times {NV - 1}}}{{2}} = {c_(NV, V2)}$ choix de ${V2}$ viandes parmi ${NV}$.", "Ex2 Q2 viandes")
epingle(f"$\\dbinom{{{NL}}}{{1}} = {NL}$ choix de $1$ légume parmi ${NL}$.", "Ex2 Q2 légume")
epingle(f"${c_(NV, V2)} \\times {NL} = {E2[2]}$.", "Ex2 Q2 produit")
epingle(f"$\\dbinom{{{NL}}}{{{K2}}} = \\dfrac{{{NL} \\times {NL - 1} \\times {NL - 2}}}{{{fact(K2)}}} = {PARTS2[0]}$ pizzas n’ont que des légumes.", "Ex2 Q3 étape")
epingle(f"${E2[1]} - {PARTS2[0]} = {E2[3]}$.", "Ex2 Q3 complémentaire")
epingle(f"&= {PARTS2[1]} + {PARTS2[2]} + {PARTS2[3]} \\\\\n&= {E2[3]}", "Ex2 Q3 vérification")
epingle(f"$2^{{{N2}}} = {esp(E2[4])}$ pizzas, en comptant la pizza sans garniture.", "Ex2 Q4 étape")
epingle(f"$\\dbinom{{{N2}}}{{0}} = 1$ pizza n’a aucune garniture et $\\dbinom{{{N2}}}{{1}} = {N2}$ pizzas en ont une seule : "
        f"${esp(E2[4])} - 1 - {N2} = {esp(E2['4b'])}$.", "Ex2 Q4 au moins 2")
# exercice 3
epingle(f"Les ${AMIS}$ amis peuvent s’asseoir de ${AMIS}! = {esp(E3[1])}$ façons.", "Ex3 Q1 résultat", resultat(3, 1))
epingle(f"$2 \\times {AMIS - 1}! = {esp(E3[2])}$ placements mettent Inès et Malik côte à côte.", "Ex3 Q2 résultat", resultat(3, 2))
ok(FR3 == Fraction(7, 9) and round(100 * float(FR3)) == 78, "Ex3 Q3 : 7/9 ≈ 78 %")
epingle(f"${esp(E3[3])}$ placements séparent Inès et Malik, soit $\\dfrac{{{FR3.numerator}}}{{{FR3.denominator}}}$ des placements, environ "
        f"${round(100 * float(FR3))}\\,\\%$.", "Ex3 Q3 résultat", resultat(3, 3))
epingle(f"Il y a $\\dfrac{{{S12}!}}{{{S12 - AMIS}!}} = {esp(E3[4])}$ placements possibles.", "Ex3 Q4 résultat", resultat(3, 4))
epingle(f"Calculer ${AMIS}^{AMIS} = {esp(AMIS ** AMIS)}$ : ce serait le cas si un même ami pouvait occuper plusieurs sièges.", "Ex3 Q1 erreur", attention(3, 1))
epingle(f"Oublier l’ordre dans le bloc : ${AMIS - 1}! = {esp(fact(AMIS - 1))}$ compte seulement les placements où Inès est à gauche de Malik. "
        f"Il faut multiplier par $2$.", "Ex3 Q2 erreur", attention(3, 2))
epingle(f"Croire qu’ils sont séparés une fois sur deux, soit ${esp(E3[1] // 2)}$ placements", "Ex3 Q3 erreur", attention(3, 3))
epingle(f"parmi les ${AMIS - 1}$ sièges qui restent.", "Ex3 Q3 erreur : sièges restants", attention(3, 3))
epingle(f"Calculer $\\dbinom{{{S12}}}{{{AMIS}}} = {c_(S12, AMIS)}$ : ce nombre compte seulement les ensembles de ${AMIS}$ sièges occupés, sans dire qui "
        f"s’assoit où. Pour chacun, il reste à placer les ${AMIS}$ amis : ${c_(S12, AMIS)} \\times {AMIS}! = {esp(E3[4])}$.", "Ex3 Q4 erreur", attention(3, 4))
epingle(f"${AMIS}$ amis peuvent prendre le premier siège, puis ${AMIS - 1}$ le deuxième,", "Ex3 Q1 étape")
epingle(f"{AMIS}! &= {AMIS} \\times {AMIS - 1} \\times {AMIS - 2} \\times \\dots \\times 1 \\\\\n&= {esp(E3[1])}", "Ex3 Q1 calcul")
epingle(f"On range alors ${AMIS - 1}$ objets, le bloc et les ${AMIS - 2}$ autres amis,", "Ex3 Q2 méthode")
epingle(f"Le bloc et les ${AMIS - 2}$ autres amis se rangent dans la rangée comme ${AMIS - 1}$ objets : ${AMIS - 1}! = {esp(fact(AMIS - 1))}$ rangements.",
        "Ex3 Q2 étape")
epingle(f"$2 \\times {AMIS - 1}! = 2 \\times {esp(fact(AMIS - 1))} = {esp(E3[2])}$.", "Ex3 Q2 produit")
epingle(f"{AMIS}! - 2 \\times {AMIS - 1}! &= {esp(E3[1])} - {esp(E3[2])} \\\\\n&= {esp(E3[3])}", "Ex3 Q3 complémentaire")
epingle(f"Comme ${AMIS}! = {AMIS} \\times {AMIS - 1}!$, on a ${AMIS}! - 2 \\times {AMIS - 1}! = {AMIS - 2} \\times {AMIS - 1}!$, donc", "Ex3 Q3 proportion")
epingle(f"\\dfrac{{{esp(E3[3])}}}{{{esp(E3[1])}}} = \\dfrac{{{AMIS - 2} \\times {AMIS - 1}!}}{{{AMIS} \\times {AMIS - 1}!}} = \\dfrac{{{AMIS - 2}}}{{{AMIS}}}",
        "Ex3 Q3 fraction")
epingle(f"on compte les arrangements de ${AMIS}$ sièges parmi ${S12}$, soit $\\dfrac{{{S12}!}}{{({S12} - {AMIS})!}} = \\dfrac{{{S12}!}}{{{S12 - AMIS}!}}$.",
        "Ex3 Q4 méthode")
epingle(f"Le premier ami a ${S12}$ sièges possibles, le deuxième ${S12 - 1}$, et ainsi de suite jusqu’au neuvième, qui en a ${S12} - {AMIS - 1} = "
        f"{S12 - AMIS + 1}$.", "Ex3 Q4 étape")
epingle(f"\\dfrac{{{S12}!}}{{{S12 - AMIS}!}} &= {S12} \\times {S12 - 1} \\times {S12 - 2} \\times \\dots \\times {S12 - AMIS + 1} \\\\\n&= {esp(E3[4])}",
        "Ex3 Q4 calcul")
# exercice 4
epingle(f"On peut jouer $\\dbinom{{{N4}}}{{{K4}}} \\times {C4} = {esp(E4[1])}$ grilles différentes.", "Ex4 Q1 résultat", resultat(4, 1))
epingle(f"La probabilité de gagner le premier rang est $\\dfrac{{1}}{{{esp(E4[1])}}} \\approx 5{{,}}2 \\times 10^{{-8}}$, environ $5$ chances sur $100$ millions.",
        "Ex4 Q2 résultat", resultat(4, 2))
ok(round(float(E4[2]) * 1e8) == 5, "Ex4 Q2 : environ 5 chances sur 100 millions")
epingle(f"$p = \\dfrac{{{esp(c_(K4, B3) * c_(N4 - K4, K4 - B3))}}}{{{esp(G5)}}} \\approx {dec(P3, 5)}$ : un peu moins d’une chance sur $200$.",
        "Ex4 Q3 résultat", resultat(4, 3))
ok(200 < 1 / P3 < 205, "Ex4 Q3 : un peu moins d’une chance sur 200")
epingle(f"La probabilité d’avoir au moins un bon numéro est environ ${dec(E4[4], 3)}$ : moins d’une grille sur deux.", "Ex4 Q4 résultat", resultat(4, 4))
ok(E4[4] < Fraction(1, 2), "Ex4 Q4 : moins d’une grille sur deux")
ok(NMIN / 52 > 5, "Ex4 Q5 : plus de 5 ans")
epingle(f"$X$ suit la loi binomiale $\\mathcal{{B}}(n\\,;p)$. Il faut jouer au moins $n = {NMIN}$ semaines, soit plus de $5$ ans, pour avoir au moins "
        f"${round(100 * float(SEUIL))}\\,\\%$ de chances d’obtenir une fois exactement ${B3}$ bons numéros.", "Ex4 Q5 résultat", resultat(4, 5))
epingle(f"Oublier de diviser par ${K4}!$ : le produit ${N4} \\times {N4 - 1} \\times \\dots \\times {N4 - K4 + 1} = {esp(perm_(N4, K4))}$ compte les numéros "
        f"dans l’ordre où on les coche", "Ex4 Q1 erreur", attention(4, 1))
epingle(f"$\\dfrac{{1}}{{{esp(G5)}}} + \\dfrac{{1}}{{{C4}}} \\approx 0{{,}}1$ donnerait une chance sur ${C4}$ de gagner ! Il faut réussir les deux à la fois : "
        f"on multiplie, $\\dfrac{{1}}{{{esp(G5)}}} \\times \\dfrac{{1}}{{{C4}}}$.", "Ex4 Q2 erreur", attention(4, 2))
epingle(f"Oublier les ${K4 - B3}$ autres numéros : $\\dbinom{{{K4}}}{{{B3}}} = {c_(K4, B3)}$ compte seulement les choix des ${B3}$ bons numéros. Un tirage "
        f"contient ${K4}$ numéros : les ${K4 - B3}$ derniers sont pris parmi les ${N4 - K4}$ autres, d’où le facteur "
        f"$\\dbinom{{{N4 - K4}}}{{{K4 - B3}}} = {c_(N4 - K4, K4 - B3)}$.", "Ex4 Q3 erreur", attention(4, 3))
ok(K4 * Fraction(K4, N4) > E4[4], "Ex4 Q4 erreur : 25/49 > 0,430")
epingle(f"Additionner $\\dfrac{{{K4}}}{{{N4}}}$ pour chacun des ${K4}$ numéros cochés : ${K4} \\times \\dfrac{{{K4}}}{{{N4}}} = \\dfrac{{{K4 * K4}}}{{{N4}}} "
        f"\\approx {dec(Fraction(K4 * K4, N4), 3)}$.", "Ex4 Q4 erreur", attention(4, 4))
epingle(f"on obtiendrait $n \\leqslant {dec(N_REEL, 1)}$, c’est-à-dire les durées trop courtes. Par exemple, pour $n = 100$, "
        f"$1 - (1 - p)^{{100}} \\approx {dec(1 - (1 - P3) ** 100, 3)} < {dec(SEUIL, 2)}$.", "Ex4 Q5 erreur", attention(4, 5))
epingle(f"\\dbinom{{{N4}}}{{{K4}}} &= \\dfrac{{{' \\times '.join(str(v) for v in range(N4, N4 - K4, -1))}}}{{{K4}!}} \\\\\n"
        f"&= \\dfrac{{{esp(perm_(N4, K4))}}}{{{fact(K4)}}} \\\\\n&= {esp(G5)}", "Ex4 Q1 calcul")
epingle(f"${C4}$ choix pour le numéro chance, donc ${esp(G5)} \\times {C4} = {esp(E4[1])}$ grilles.", "Ex4 Q1 numéro chance")
epingle(f"Les ${esp(E4[1])}$ tirages possibles sont équiprobables, et un seul correspond à la grille jouée", "Ex4 Q2 méthode")
epingle(f"$\\dfrac{{1}}{{{esp(E4[1])}}} \\approx 5{{,}}2 \\times 10^{{-8}}$.", "Ex4 Q2 étape")
epingle(f"Parmi les ${N4}$ numéros, ${K4}$ sont les bons numéros et ${N4 - K4}$ sont les autres. Avoir exactement ${B3}$ bons numéros, c’est tirer "
        f"${B3}$ numéros parmi les ${K4}$ bons et ${K4 - B3}$ parmi les ${N4 - K4}$ autres.", "Ex4 Q3 méthode")
epingle(f"$\\dbinom{{{K4}}}{{{B3}}} \\times \\dbinom{{{N4 - K4}}}{{{K4 - B3}}} = {c_(K4, B3)} \\times {c_(N4 - K4, K4 - B3)} = "
        f"{esp(c_(K4, B3) * c_(N4 - K4, K4 - B3))}$ tirages.", "Ex4 Q3 étape")
epingle(f"$p = \\dfrac{{{esp(c_(K4, B3) * c_(N4 - K4, K4 - B3))}}}{{{esp(G5)}}}$, puis en donner une valeur approchée à $10^{{-5}}$ près.", "Ex4 énoncé Q3")
epingle(f"les ${K4}$ numéros tirés sont alors parmi les ${N4 - K4}$ autres.", "Ex4 Q4 méthode")
epingle(f"$\\dbinom{{{N4 - K4}}}{{{K4}}} = {esp(c_(N4 - K4, K4))}$ tirages ne contiennent aucun des ${K4}$ bons numéros.", "Ex4 Q4 étape")
epingle(f"1 - \\dfrac{{{esp(c_(N4 - K4, K4))}}}{{{esp(G5)}}} &= \\dfrac{{{esp(G5 - c_(N4 - K4, K4))}}}{{{esp(G5)}}} \\\\\n&\\approx {dec(E4[4], 3)}",
        "Ex4 Q4 calcul")
epingle(f"$X$ suit la loi binomiale $\\mathcal{{B}}(n\\,;p)$, avec $p = \\dfrac{{{esp(c_(K4, B3) * c_(N4 - K4, K4 - B3))}}}{{{esp(G5)}}}$. "
        f"Donc $P(X = 0) = (1 - p)^n$.", "Ex4 Q5 loi")
epingle(f"$\\dfrac{{\\ln({dec(1 - SEUIL, 2)})}}{{\\ln(1 - p)}} \\approx {dec(N_REEL, 1)}$, donc $n = {NMIN}$. Vérification : "
        f"$1 - (1 - p)^{{{NMIN - 1}}} \\approx {dec(1 - (1 - P3) ** (NMIN - 1), 4)} < {dec(SEUIL, 2)}$ et "
        f"$1 - (1 - p)^{{{NMIN}}} \\approx {dec(1 - (1 - P3) ** NMIN, 4)} \\geqslant {dec(SEUIL, 2)}$.", "Ex4 Q5 plus petit entier")
epingle(f"&P(X \\geqslant 1) \\geqslant {dec(SEUIL, 2)} \\\\\n\\iff\\ &1 - (1 - p)^n \\geqslant {dec(SEUIL, 2)} \\\\\n"
        f"\\iff\\ &(1 - p)^n \\leqslant {dec(1 - SEUIL, 2)} \\\\\n\\iff\\ &n\\ln(1 - p) \\leqslant \\ln({dec(1 - SEUIL, 2)}) \\\\\n"
        f"\\iff\\ &n \\geqslant \\dfrac{{\\ln({dec(1 - SEUIL, 2)})}}{{\\ln(1 - p)}}", "Ex4 Q5 inéquation")
# énoncés et méthodes : chaque phrase refaite à partir des données (tests de mutation du 11/12)
MOTS = {3: "trois", 4: "quatre", 9: "neuf", 12: "douze", 13: "treize"}
mot = lambda v: MOTS.get(v, "??")
NUM3 = c_(K4, B3) * c_(N4 - K4, K4 - B3)
epingle(f"La playlist de Jade contient ${N1}$ chansons différentes. Pour chaque question, on se demande d’abord si l’ordre compte et si une même "
        f"chanson peut revenir : le schéma rappelle quel nombre calculer dans chaque cas.\n\n[IMAGE_1]\n\n", "Ex1 énoncé")
epingle(f"1. Le lecteur est en lecture aléatoire avec répétition : après chaque chanson, il en choisit une au hasard parmi les ${N1}$, éventuellement "
        f"la même. Combien de suites de ${KR}$ chansons peut-on entendre ?\n", "Ex1 énoncé Q1")
epingle(f"2. En lecture aléatoire sans répétition, le lecteur joue les ${N1}$ chansons, chacune une seule fois. Combien d’ordres de lecture sont "
        f"possibles ?\n", "Ex1 énoncé Q2")
epingle(f"3. Toujours sans répétition, combien y a-t-il de possibilités pour les ${KA}$ premières chansons jouées, dans l’ordre ?\n", "Ex1 énoncé Q3")
epingle(f"4. Jade marque ${KF}$ chansons de la playlist comme favorites, sans ordre. Combien de choix de ${KF}$ favorites sont possibles ?\n",
        "Ex1 énoncé Q4")
epingle(f"L’ordre compte (c’est une suite) et une chanson peut revenir : on compte des ${KR}$-uplets de l’ensemble des ${N1}$ chansons. "
        f"Il y en a ${N1}^{KR}$.\n", "Ex1 Q1 méthode")
epingle(f"Pour chacun des ${KR}$ rangs, le lecteur a ${N1}$ choix, quelle que soit la chanson précédente : on multiplie les nombres de choix.\n",
        "Ex1 Q1 étape")
epingle(f"Les ${N1}$ chansons sont toutes jouées, une seule fois chacune, et l’ordre compte : on compte les permutations de ${N1}$ éléments, "
        f"soit ${N1}!$.\n", "Ex1 Q2 méthode")
epingle(f"${N1}$ choix pour la première chanson, ${N1 - 1}$ pour la deuxième, et ainsi de suite jusqu’à un seul choix pour la dernière.\n",
        "Ex1 Q2 étape")
epingle(f"Calculer ${N1}^{{{N1}}}$ : on compterait des suites où une chanson revient, alors qu’ici chacune est jouée une seule fois. ",
        "Ex1 Q2 erreur, début", attention(1, 2))
epingle(f"L’ordre compte et les chansons sont distinctes : on compte des arrangements de ${KA}$ chansons parmi ${N1}$, soit "
        f"$\\dfrac{{{N1}!}}{{({N1} - {KA})!}} = \\dfrac{{{N1}!}}{{{N1 - KA}!}}$.\n", "Ex1 Q3 méthode")
epingle(f"${N1}$ choix pour la première chanson, ${N1 - 1}$ pour la deuxième, ${N1 - 2}$ pour la troisième : on s’arrête après ${KA}$ facteurs.\n",
        "Ex1 Q3 étape")
epingle(f"L’ordre ne compte plus : un choix de ${KF}$ favorites est une combinaison de ${KF}$ chansons parmi ${N1}$. On part des ${esp(E1[3])}$ "
        f"listes ordonnées de la question 3, puis on divise par le nombre d’ordres d’un même choix.\n", "Ex1 Q4 méthode")
epingle(f"Un même choix de ${KF}$ chansons $A$, $B$, $C$ donne ${KF}! = {fact(KF)}$ listes ordonnées : $ABC$, $ACB$, $BAC$, $BCA$, $CAB$ et $CBA$.\n",
        "Ex1 Q4 étape")
epingle(f"Une pizzeria propose une pizza du jour : sur la base tomate et mozzarella, le client choisit ${K2}$ garnitures différentes parmi les "
        f"${N2}$ de la carte, ${NL}$ légumes et ${NV}$ viandes. L’ordre dans lequel il choisit les garnitures ne compte pas.\n\n[IMAGE_6]\n\n", "Ex2 énoncé")
epingle("1. Combien de pizzas du jour différentes peut-on composer ?\n", "Ex2 énoncé Q1")
epingle(f"2. Combien de ces pizzas ont exactement ${V2}$ viandes ?\n", "Ex2 énoncé Q2")
epingle("3. Combien de ces pizzas ont au moins une viande ?\n", "Ex2 énoncé Q3")
epingle(f"4. Le samedi, le client peut prendre autant de garnitures qu’il veut parmi les ${GL}$, chacune au plus une fois, et même aucune. "
        f"Combien de pizzas différentes peut-on alors composer ? Combien ont au moins ${GM}$ garnitures ?\n", "Ex2 énoncé Q4")
epingle(f"Une pizza du jour est un ensemble de ${K2}$ garnitures parmi ${N2}$ : c’est une combinaison. On compte d’abord les listes ordonnées, "
        f"puis on divise par ${K2}!$, le nombre d’ordres d’une même pizza.\n", "Ex2 Q1 méthode")
ok(K2 - V2 == 1, "Ex2 Q2 : un seul légume")
epingle(f"Une pizza avec exactement ${V2}$ viandes a ${V2}$ viandes et ${K2 - V2}$ légume. On choisit les viandes, puis le légume : les deux choix "
        f"se font l’un après l’autre, donc on multiplie.\n", "Ex2 Q2 méthode")
epingle(f"Le contraire de au moins une viande est aucune viande, c’est-à-dire ${K2}$ légumes. On compte les pizzas sans viande, puis on les "
        f"retire du total : c’est le passage au complémentaire.\n", "Ex2 Q3 méthode")
ok(K2 == 3, "Ex2 Q3 : une, deux ou trois viandes")
epingle(f"En comptant selon le nombre de viandes, une, deux ou trois :\n$$\n\\begin{{aligned}}\n&\\dbinom{{{NV}}}{{1}}\\dbinom{{{NL}}}{{2}} + "
        f"\\dbinom{{{NV}}}{{2}}\\dbinom{{{NL}}}{{1}} + \\dbinom{{{NV}}}{{3}} \\\\\n&= {PARTS2[1]} + ", "Ex2 Q3 vérification, première ligne")
ok(PARTS2[1:] == [c_(NV, 1) * c_(NL, 2), c_(NV, 2) * c_(NL, 1), c_(NV, 3)], "Ex2 Q3 vérification : termes recomptés")
epingle("Une pizza avec jambon et chorizo est comptée deux fois, une fois par viande choisie en premier.\n", "Ex2 Q3 erreur, fin", attention(2, 3) + "\n")
ok(GM == 2, "Ex2 Q4 : on retire les pizzas à 0 ou 1 garniture")
epingle(f"Pour chacune des ${N2}$ garnitures, on décide de la mettre ou non : $2$ choix par garniture, donc $2^{{{N2}}}$ pizzas. C’est le nombre de "
        f"parties d’un ensemble à ${N2}$ éléments. On retire ensuite les pizzas à $0$ ou $1$ garniture.\n", "Ex2 Q4 méthode")
epingle(f"pizzas, en comptant la pizza sans garniture. C’est aussi la somme des $\\dbinom{{{N2}}}{{k}}$, pour $k$ allant de $0$ à ${N2}$.\n",
        "Ex2 Q4 somme des k parmi n")
epingle(f"{mot(AMIS).capitalize()} amis, dont Inès et Malik, ont réservé ${AMIS}$ sièges côte à côte dans une même rangée d’un cinéma.\n\n[IMAGE_11]\n\n",
        "Ex3 énoncé")
epingle(f"1. De combien de façons les ${AMIS}$ amis peuvent-ils s’asseoir ?\n", "Ex3 énoncé Q1")
epingle("2. Inès et Malik veulent être côte à côte. Combien de placements le permettent ?\n", "Ex3 énoncé Q2")
epingle("3. Combien de placements séparent Inès et Malik ? Quelle proportion des placements cela représente-t-il ?\n", "Ex3 énoncé Q3")
epingle(f"4. À la séance suivante, ils trouvent une rangée de ${S12}$ sièges libres et s’y installent tous les ${AMIS}$, {mot(S12 - AMIS)} sièges "
        f"restant vides. Combien de placements sont possibles ?\n", "Ex3 énoncé Q4")
epingle(f"Placer les ${AMIS}$ amis sur les ${AMIS}$ sièges, c’est les ranger dans un ordre : on compte les permutations de ${AMIS}$ éléments, "
        f"soit ${AMIS}!$.\n", "Ex3 Q1 méthode")
epingle(f"le deuxième, et ainsi de suite jusqu’au dernier siège, qui revient au seul ami encore debout.\n", "Ex3 Q1 étape, fin")
epingle("Une fois assis, un ami n’est plus disponible : le nombre de choix diminue de $1$ à chaque siège.\n", "Ex3 Q1 erreur, fin",
        attention(3, 1) + "\n")
epingle(f"On colle Inès et Malik en un bloc. On range alors ${AMIS - 1}$ objets, le bloc et les ${AMIS - 2}$ autres amis, puis on choisit l’ordre "
        f"d’Inès et de Malik dans le bloc.\n", "Ex3 Q2 méthode complète")
epingle("Dans le bloc, Inès est à gauche ou à droite de Malik : $2$ ordres.\n", "Ex3 Q2 ordre dans le bloc")
epingle(f"Être séparés est le contraire d’être côte à côte : on retire les placements de la question 2 du total de la question 1. La proportion est "
        f"le quotient par ${AMIS}!$.\n", "Ex3 Q3 méthode")
epingle(f"placements : être côte à côte est bien plus rare, car Malik n’a qu’un ou deux sièges voisins de celui d’Inès parmi les ${AMIS - 1}$ sièges "
        f"qui restent.\n", "Ex3 Q3 erreur, fin", attention(3, 3) + "\n")
epingle(f"Chaque ami prend un siège différent parmi les ${S12}$, et l’ordre compte, car on sait qui est assis où : on compte les arrangements",
        "Ex3 Q4 méthode, début")
epingle(f"Dans un jeu de tirage, jouer une grille consiste à cocher ${K4}$ numéros différents parmi ${N4}$ et $1$ numéro chance parmi ${C4}$. "
        f"Au tirage, ${K4}$ numéros parmi ${N4}$ et $1$ numéro chance parmi ${C4}$ sont tirés au hasard ; tous les tirages sont équiprobables. "
        f"Les numéros cochés sont appelés les bons numéros s’ils sont tirés.\n\n[IMAGE_16]\n\n", "Ex4 énoncé")
epingle("1. Combien de grilles différentes peut-on jouer ?\n", "Ex4 énoncé Q1")
epingle(f"2. On gagne le premier rang avec les ${K4}$ bons numéros et le bon numéro chance. Quelle est la probabilité de gagner le premier rang "
        f"avec une grille ? En donner une valeur approchée en écriture scientifique.\n", "Ex4 énoncé Q2")
epingle(f"3. Dans la suite, on ne tient plus compte du numéro chance. Montrer que la probabilité $p$ d’avoir exactement ${B3}$ bons numéros avec "
        f"une grille est $p = \\dfrac{{{esp(NUM3)}}}{{{esp(G5)}}}$, puis", "Ex4 énoncé Q3, début")
epingle("4. Quelle est la probabilité d’avoir au moins un bon numéro avec une grille ? Arrondir à $10^{-3}$ près.\n", "Ex4 énoncé Q4")
epingle(f"5. Hugo joue une grille par semaine pendant $n$ semaines, les tirages étant indépendants. On note $X$ le nombre de semaines où il a "
        f"exactement ${B3}$ bons numéros. Justifier que $X$ suit une loi binomiale, puis déterminer le plus petit entier $n$ tel que "
        f"$P(X \\geqslant 1) \\geqslant {dec(SEUIL, 2)}$.\n", "Ex4 énoncé Q5")
epingle(f"Une grille, c’est un ensemble de ${K4}$ numéros parmi ${N4}$, sans ordre, puis un numéro chance parmi ${C4}$. Les deux choix se font "
        f"l’un après l’autre : on multiplie.\n", "Ex4 Q1 méthode")
epingle(f"un seul correspond à la grille jouée : la probabilité est le quotient de $1$ par le nombre de tirages.\n", "Ex4 Q2 méthode, fin")
epingle(f"Un seul tirage donne les ${K4}$ bons numéros et le bon numéro chance : celui de la grille jouée.\n", "Ex4 Q2 cas favorables")
epingle(f"p &= \\dfrac{{{esp(NUM3)}}}{{{esp(G5)}}} \\\\\n&\\approx {dec(P3, 5)}\n", "Ex4 Q3 calcul")
epingle(f"Le contraire de au moins un bon numéro est aucun bon numéro : les ${K4}$ numéros tirés sont alors parmi les ${N4 - K4}$ autres. "
        f"On calcule cette probabilité, puis on la retire de $1$.\n", "Ex4 Q4 méthode complète")
epingle(f"Chaque semaine est une épreuve à deux issues, exactement ${B3}$ bons numéros ou non, de même probabilité $p$, et les $n$ épreuves sont "
        f"indépendantes : $X$ suit une loi binomiale. On passe par le contraire, $P(X \\geqslant 1) = 1 - P(X = 0)$, puis on résout l’inéquation "
        f"avec le logarithme.\n", "Ex4 Q5 méthode")
ok(0 < 1 - P3 < 1 and math.log(1 - P3) < 0, "Ex4 Q5 : 0 < 1 − p < 1")
epingle("Comme $0 < 1 - p < 1$, on a $\\ln(1 - p) < 0$ :\n$$", "Ex4 Q5 signe du logarithme")
epingle("Garder le sens de l’inégalité en divisant par $\\ln(1 - p)$, un nombre négatif : on obtiendrait", "Ex4 Q5 erreur, début", attention(4, 5))
epingle("- **Principe multiplicatif** : si un choix se fait en plusieurs étapes, avec $n_1$ possibilités pour la première, $n_2$ pour la deuxième, "
        "et ainsi de suite, le nombre total de choix est le produit $n_1 \\times n_2 \\times \\dots$\n", "rappel : principe multiplicatif")
# questions fréquentes : texte exact (les exemples sont recalculés plus bas)
FAQ_ATTENDUE = [
    ["Comment savoir s’il faut une combinaison ou un arrangement ?",
     "On se demande si l’ordre compte. S’il compte (un podium, un code, un classement), on compte des arrangements ; sinon (un groupe, une sélection), "
     "des combinaisons. Par exemple, élire un président et un trésorier parmi 10 personnes donne 10 × 9 = 90 possibilités, mais choisir un binôme "
     "n’en donne que 90/2 = 45, car chaque binôme correspond à 2 ordres."],
    ["Comment calculer k parmi n à la main ?",
     "On écrit k facteurs en descendant à partir de n, puis on divise par k!. Par exemple, 4 parmi 9 vaut (9 × 8 × 7 × 6)/(4 × 3 × 2 × 1) = "
     "3 024/24 = 126. On peut aussi utiliser la symétrie : k parmi n est égal à n − k parmi n."],
    ["Quelle différence entre un k-uplet et un arrangement ?",
     "Dans un k-uplet, un élément peut revenir : un ensemble à n éléments a n^k k-uplets. Dans un arrangement, les k éléments sont distincts : "
     "il y en a n!/(n − k)!. Par exemple, avec 6 couleurs, on peut peindre un drapeau de 3 bandes de 6³ = 216 façons si deux bandes peuvent avoir "
     "la même couleur, et de 6 × 5 × 4 = 120 façons sinon."],
    ["Combien un ensemble à n éléments a-t-il de parties ?",
     "Il en a 2^n : pour chaque élément, on choisit de le prendre ou non, soit 2 choix multipliés n fois. C’est aussi la somme des k parmi n, "
     "pour k allant de 0 à n. Par exemple, avec 6 options proposées sur une voiture, on peut composer 2⁶ = 64 équipements différents, en comptant "
     "la voiture sans option."],
    ["Comment calculer une probabilité par dénombrement ?",
     "Quand toutes les issues sont équiprobables, la probabilité d’un événement est le nombre d’issues favorables divisé par le nombre d’issues "
     "possibles. Il faut les compter de la même façon, toutes avec ordre ou toutes sans ordre. Par exemple, en choisissant au hasard 2 élèves "
     "parmi 10, dont 4 filles, la probabilité d’avoir 2 filles est (2 parmi 4)/(2 parmi 10) = 6/45 = 2/15."],
    ["Le dénombrement tombe-t-il au bac ?",
     "Oui : il fait partie du programme de spécialité de Terminale. Au bac, il sert surtout à calculer des probabilités (tirages simultanés, codes, "
     "grilles) et à justifier les coefficients de la loi binomiale, qui sont des k parmi n, comme dans l’exercice type bac de cette page."]]
FAQ_LUE = [[q_.replace("\u00a0", " "), r_.replace("\u00a0", " ")] for q_, r_ in INFO["faq"]]
for j_, (lue, attendue) in enumerate(itertools.zip_longest(FAQ_LUE, FAQ_ATTENDUE)):
    ok(lue == attendue, f"FAQ {j_ + 1} : texte modifié ({lue})")
ok(10 * 9 // 2 == 45 and perm_(6, 3) == 6 * 5 * 4 and 2 ** 6 == 64 and 6 ** 3 == 216, "FAQ : exemples recalculés")
# en-tête, introduction, rappels, titres
epingle("4 exercices corrigés de dénombrement en Terminale : k-uplets, permutations, arrangements, combinaisons k parmi n et probabilités type bac, "
        "pas à pas.", "description", TEXTE)
epingle("4 exercices de Terminale corrigés pas à pas, avec un schéma à chaque question.", "chapo", TEXTE)
epingle("4 exercices : k-uplets, permutations, combinaisons, type bac", "résumé", TEXTE)
epingle("Un ensemble à $n$ éléments a $n^k$ **$k$-uplets** (l’ordre compte, un élément peut revenir), $\\dfrac{n!}{(n - k)!}$ **arrangements** de $k$ "
        "éléments distincts et $n!$ **permutations**.", "rappel : k-uplets, arrangements, permutations")
epingle("est $\\dbinom{n}{k} = \\dfrac{n!}{k!\\,(n - k)!}$.", "rappel : k parmi n")
epingle("Un ensemble à $n$ éléments a $2^n$ **parties**, et la somme des $\\dbinom{n}{k}$, pour $k$ allant de $0$ à $n$, vaut $2^n$.", "rappel : parties")
epingle("celui des [lois de probabilité](/ressources-gratuites/formulaires/lois-de-probabilite/) donne la loi binomiale utilisée dans l’exercice 4,", "lien loi binomiale")
epingle("Avant chaque calcul, posez-vous les deux questions du schéma de l’exercice 1", "conseil")
TITRES = [f"Suites de {KR} chansons avec répétition", f"L’ordre des {N1} chansons", f"Les {KA} premières chansons", f"Le choix de {KF} favorites",
          "Le nombre de pizzas du jour", f"Exactement {V2} viandes", "Au moins une viande", "Autant de garnitures qu’on veut",
          f"Les placements des {AMIS} amis", "Inès et Malik côte à côte", "Inès et Malik séparés", f"Une rangée de {S12} sièges",
          "Le nombre de grilles", "Le premier rang", f"Exactement {B3} bons numéros", "Au moins un bon numéro", f"Le seuil de {dec(SEUIL, 2).replace('{,}', ',')}"]
ok(re.findall(r"^#### Question \d : (.+)$", CORPS, re.M) == TITRES, f"titres des questions : {re.findall(r'^#### Question \d : (.+)$', CORPS, re.M)}")
ok([l_ for l_ in re.findall(r"^::: etape (.+)$", CORPS, re.M) if re.search(r"\d", l_)] == [f"Au moins {GM} garnitures", f"Le rangement des {AMIS - 1} objets", f"Les {K4} numéros"],
   "titres des étapes avec un nombre")
ok(re.findall(r"^::: etape (Au moins \d+ garnitures)$", CORPS, re.M) == [f"Au moins {GM} garnitures"], "titre d’étape : au moins 2 garnitures")
ok(re.findall(r"^\*([^*\n]+) · (\w[\w ]*) · (\d+) minutes\*$", CORPS, re.M) ==
   [("k-uplets, permutations, arrangements, combinaisons", "Facile", "20"),
    ("Combinaisons, principe multiplicatif, complémentaire, parties d’un ensemble", "Moyen", "25"),
    ("Permutations, bloc, complémentaire, arrangements", "Moyen", "25"),
    ("Combinaisons, probabilités, complémentaire, loi binomiale, seuil", "Type bac", "45")], "sous-titres, niveaux et durées")
for q_ex in re.split(r"^#### Question ", CORPS, flags=re.M)[1:]:
    t_et = re.findall(r"^::: etape (.+)$", q_ex.split("[FIN_CORRECTION]")[0], re.M)
    ok(len(set(t_et)) == len(t_et), f"titres d’étapes en double : {t_et}")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(Path(os.environ.get("DN_FIGURES", ICI / "figures"))))
import figures as FIG  # noqa: E402

ok((FIG.N_CHANSONS, FIG.K_REP, FIG.K_ARR, FIG.K_COMP) == (N1, KR, KA, KF), "figures : données de l’exercice 1")
ok((len(FIG.LEGUMES), len(FIG.VIANDES), FIG.K_PIZZA) == (NL, NV, K2), "figures : données de l’exercice 2")
ok((FIG.AMIS, FIG.SIEGES2) == (AMIS, S12), "figures : données de l’exercice 3")
ok(FIG.GRILLE == (N4, K4, C4) and FIG.SEUIL == SEUIL and FIG.P3 == P3, "figures : données de l’exercice 4")
figs = INFO["figures"]
noms = [f["nom"] for f in figs]
src = (Path(FIG.__file__)).read_text(encoding="utf-8")
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == noms, "ordre des figures : formulaire.md ≠ figures.py")
ok(len(noms) == 22 and all(n_ in FIG.FIGURES for n_ in noms), "22 figures")
CODES = [FIG.FIGURES[nom] for nom in noms]
PLACE = [(1, q) for q in range(5)] + [(2, q) for q in range(5)] + [(3, q) for q in range(5)] + [(4, q) for q in range(6)]
avant = dict(nb)
for i, code in enumerate(CODES[:21]):
    k, q = PLACE[i]
    for contenu in re.findall(r"\\node\[[^\]]*\] at \([^)]*\) \{(.*)\};", code):
        for brut in re.findall(r"\$([^$]+)\$", contenu):
            relations(" ".join(brut.split()), k, q, f"figure {noms[i]}")
ok(nb["egalites"] - avant["egalites"] >= 24 and nb["approx"] - avant["approx"] >= 1,
   f"figures : seulement {nb['egalites'] - avant['egalites']} égalités et {nb['approx'] - avant['approx']} arrondis lus")
M = {nom: FIG.TOUS[nom].mesures for nom in noms if nom in FIG.TOUS}


def textes(i):
    return " ".join(FIG.TOUS[noms[i]].textes) if noms[i] in FIG.TOUS else ""


# exercice 1
ok(M[noms[0]]["feuilles"] == ["n^k", "n!/(n-k)!", "binom(n,k)"] and textes(0).count("oui") == 2 and textes(0).count("non") == 2, "arbre de méthode")
ok("L’ordre compte-t-il ?" in textes(0) and "Un élément peut-il revenir ?" in textes(0), "arbre : les deux questions")
BOITES = M[noms[0]]["boites"]


def boite_en(pt, haut):
    """Titre de la boîte dont le bord (haut ou bas) touche le point pt."""
    for x0, x1, y0, y1, titre in BOITES:
        if x0 <= pt[0] <= x1 and abs(pt[1] - (y1 if haut else y0)) <= 0.1:
            return titre
    return None


ok([(t_, boite_en(a, False), boite_en(b, True)) for t_, a, b in M[noms[0]]["fleches"]] ==
   [("oui", "L’ordre compte-t-il ?", "Un élément peut-il revenir ?"), ("non", "L’ordre compte-t-il ?", r"\textbf{Combinaisons}"),
    ("oui", "Un élément peut-il revenir ?", r"\textbf{$k$-uplets}"), ("non", "Un élément peut-il revenir ?", r"\textbf{Arrangements}")],
   "arbre : chaque flèche oui / non va de la bonne question à la bonne formule")
for titre, formule in ((r"\textbf{$k$-uplets}", r"$n^k$"), (r"\textbf{Arrangements}", r"$\dfrac{n!}{(n - k)!}$\\si $k = n$ : $n!$"),
                       (r"\textbf{Combinaisons}", r"$\dbinom{n}{k}$")):
    ok(re.search(re.escape(titre) + r"\\\\\\fontsize\{12\.5\}\{17\}\\selectfont" + re.escape(formule), textes(0)) is not None,
       f"arbre : la feuille {titre} doit donner {formule}")
ok(f"$= {A23}$ listes ordonnées" in CODES[6] and f"{{$= {E2[2]}$}}" in CODES[7], "figures Ex2 Q1 et Q2 : résultats affichés")
ok(M[noms[1]]["cases"] == [[N1] * KR] and M[noms[1]]["resultat"] == E1[1], "figure Ex1 Q1 : cases")
ok(M[noms[2]]["cases"] == [list(range(N1, 0, -1))] and M[noms[2]]["resultat"] == E1[2], "figure Ex1 Q2 : cases")
ok(M[noms[3]]["cases"] == [[N1 - j for j in range(KA)]] and M[noms[3]]["resultat"] == E1[3], "figure Ex1 Q3 : cases")
ok(sorted(M[noms[4]]["ordres"]) == sorted("".join(p_) for p_ in itertools.permutations("ABC")) and M[noms[4]]["resultat"] == E1[4], "figure Ex1 Q4 : 6 ordres")
ok(f"${E1[4]}$ choix $\\times$ ${fact(KF)}$ ordres $= {esp(E1[3])}$ listes" in CODES[4] and f"{{${KF}$ favorites}}" in CODES[4], "figure Ex1 Q4 : textes")
# exercice 2
ok(M[noms[5]]["legumes"] == list(FIG.LEGUMES) and M[noms[5]]["viandes"] == list(FIG.VIANDES)
   and all(f"{{{x_.capitalize()}}}" in CODES[5] for x_ in FIG.LEGUMES + FIG.VIANDES), "figure : carte de la pizzeria")
ok(all(x_ in CORPS for x_ in ("jambon", "olives", "poivrons", "chorizo")) and {"jambon", "olives", "poivrons", "chorizo"} <= set(FIG.LEGUMES + FIG.VIANDES)
   and {"jambon", "chorizo"} <= set(FIG.VIANDES), "garnitures citées dans les corrigés : sur la carte, et jambon, chorizo sont des viandes")
ok(M[noms[6]]["cases"] == [[N2 - j for j in range(K2)]] and M[noms[6]]["resultat"] == E2[1], "figure Ex2 Q1")
ok(M[noms[7]]["groupes"] == [(NV, V2), (NL, K2 - V2)] and M[noms[7]]["resultat"] == E2[2], "figure Ex2 Q2 : groupes")
ok(CODES[7].count("circle (0.17)") == NV + NL and CODES[7].count("!85] (") == K2, "figure Ex2 Q2 : jetons et choix coloriés")


def barre_ok(i, attendu, L=7.2):
    faites = M[noms[i]]["barre"]
    ok([v for v, _, _ in faites] == attendu and abs(faites[0][1]) < 1e-9 and abs(faites[-1][2] - L) < 1e-9
       and all(abs((xb - xa) - L * v / sum(attendu)) < 1e-9 for v, xa, xb in faites)
       and all(abs(faites[j][2] - faites[j + 1][1]) < 1e-9 for j in range(len(faites) - 1)), f"figure {noms[i]} : barre pas à l’échelle")
    for v, xa, xb in faites:
        ok(f"({FIG.f3(xa)},0.000) rectangle ({FIG.f3(xb)}," in CODES[i], f"figure {noms[i]} : part {v} mal dessinée")


barre_ok(8, PARTS2)
ok(M[noms[8]]["parts"] == PARTS2 and all(f"{n_} : ${v}$" in CODES[8] for n_, v in zip(["aucune viande", "1 viande", "2 viandes", "3 viandes"], PARTS2)),
   "figure Ex2 Q3 : légende")
ok(f"au moins une viande : ${E2[3]}$" in CODES[8] and f"les ${E2[1]}$ pizzas du jour" in CODES[8], "figure Ex2 Q3 : accolades")
H = M[noms[9]]["barres"]
ok([(k_, v) for k_, v, _ in H] == [(k_, c_(N2, k_)) for k_ in range(N2 + 1)] and all(abs(h - v * 3.0 / max(c_(N2, j) for j in range(N2 + 1))) < 1e-12 for _, v, h in H),
   "figure Ex2 Q4 : barres de k parmi 11, à l’échelle")
ok(all(f"rectangle ({FIG.f3(k_ * 0.62 + 0.46)},{FIG.f3(h)})" in CODES[9] for k_, _, h in H), "figure Ex2 Q4 : hauteurs dessinées")
ok(sum(v for _, v, _ in H) == E2[4] and CODES[9].count(r"\fill[otMuted!45]") == GM and CODES[9].count(r"\fill[otNavy!70]") == N2 + 1 - GM, "figure Ex2 Q4 : la somme des barres vaut 2^11, 0 et 1 en gris")
# exercice 3
ok(M[noms[10]]["sieges"] == AMIS and CODES[10].count("rounded corners=3pt") == AMIS, "figure : 9 sièges dans l’énoncé")
ok(M[noms[11]]["sieges"] == list(range(AMIS, 0, -1)) and FIG.TOUS[noms[11]].textes[:AMIS] == [f"${AMIS - j}$" for j in range(AMIS)],
   "figure Ex3 Q1 : choix siège par siège")
ok(M[noms[12]]["bloc"][1] - M[noms[12]]["bloc"][0] == 1 and M[noms[12]]["objets"] == AMIS - 1 and M[noms[12]]["resultat"] == E3[2] and CODES[12].count("otOrange!25") == 4, "figure Ex3 Q2 : bloc de 2 sièges")
barre_ok(13, [E3[2], E3[3]])
ok(f"{{${FIG.nb(1 - FR3)}$}}" in CODES[13] and f"{{${FIG.nb(FR3)}$}}" in CODES[13], "figure Ex3 Q3 : fractions 2/9 et 7/9")
ok(M[noms[14]]["sieges"] == (S12, AMIS, S12 - AMIS) and M[noms[14]]["facteurs"] == list(range(S12, S12 - AMIS, -1)), "figure Ex3 Q4")
ok(FIG.TOUS[noms[14]].textes[:AMIS] == [f"${j}$" for j in range(1, AMIS + 1)] and CODES[14].count("otNavy!14") == 2 * AMIS and CODES[14].count("rounded corners=3pt") == S12, "figure Ex3 Q4 : 9 sièges occupés sur 12")
# exercice 4
g_ = M[noms[15]]["grille"]
ok(g_[0] == N4 and g_[1] == C4 and len(set(g_[2])) == K4 and all(1 <= v <= N4 for v in g_[2]) and 1 <= g_[3] <= C4, "figure : grille du jeu")
ok(CODES[15].count("fill=otRed!22") == K4 + 1 and all(f"{{${v}$}}" in CODES[15] for v in range(1, N4 + 1)), "figure : grille complète, 6 cases cochées")
ok(M[noms[16]]["resultat"] == E4[1] and M[noms[17]]["proba"] == (1, E4[1]), "figures Ex4 Q1 et Q2")
ok(M[noms[18]]["groupes"] == [(K4, B3), (N4 - K4, K4 - B3)] and M[noms[18]]["resultat"] == c_(K4, B3) * c_(N4 - K4, K4 - B3), "figure Ex4 Q3 : groupes")
barre_ok(19, [c_(N4 - K4, K4), G5 - c_(N4 - K4, K4)])
ok(f"\\approx {dec(1 - E4[4], 3)}" in CODES[19] and f"\\approx {dec(E4[4], 3)}" in CODES[19], "figure Ex4 Q4 : proportions")
fig5 = FIG.COURBES[noms[20]]
r_ = fig5["repere"]
ok(all(abs(y - (1 - (1 - float(P3)) ** x)) < 1e-9 for _, pts in r_.trace for x, y in pts) and len(r_.trace) == 1, "figure Ex4 Q5 : courbe 1 − (1 − p)^n")
ok(r_.horizontales == [1, SEUIL] and abs(r_.points[0][0] - N_REEL) < 1e-9 and r_.points[0][1] == SEUIL, "figure Ex4 Q5 : seuil et point")
ok(f"{{${dec(N_REEL, 1)}$}}" in CODES[20] and f"{{$y = {dec(SEUIL, 2)}$}}" in CODES[20], "figure Ex4 Q5 : étiquettes")
ok("xlabel={$n$}" in CODES[20], "figure Ex4 Q5 : axe des n")
ok(all("{" + t_ + "}" in CODES[21] for t_ in ("Dénombrement", "Exercices corrigés · Terminale", "Ordre et répétitions", "Combinaisons avec conditions",
                                            "Permutations au cinéma", "Type bac : jeu de tirage")), "carte : titre et thèmes")
# tous les textes de chaque schéma, réécrits ici à partir des données lues dans la page
GR = r"\fontsize{12.5}{17}\selectfont"
X_ = r"$\times$"


def cases_t(vals, signe=True):
    out = []
    for j, v in enumerate(vals):
        out.append(f"${v}$")
        if signe and j < len(vals) - 1:
            out.append(X_)
    return out


def rang(j):
    return f"{j}\\textsuperscript{{{'re' if j == 1 else 'e'}}}"


def frac_t(fr):
    return f"$\\dfrac{{{fr.numerator}}}{{{fr.denominator}}}$"


def sci(v, d):
    e = math.floor(math.log10(v))
    return f"{round(v / 10 ** e, d):.{d}f}".replace(".", "{,}") + f" \\times 10^{{{e}}}"


fois = lambda vals: " \\times ".join(str(v) for v in vals)
A4 = c_(N4 - K4, K4)
ATTENDU = {
    0: [r"\textbf{$k$-uplets}\\" + GR + r"$n^k$", r"\textbf{Arrangements}\\" + GR + r"$\dfrac{n!}{(n - k)!}$\\si $k = n$ : $n!$",
        r"\textbf{Combinaisons}\\" + GR + r"$\dbinom{n}{k}$", "Un élément peut-il revenir ?", "L’ordre compte-t-il ?",
        "On choisit $k$ éléments parmi $n$", "oui", "non", "oui", "non"],
    1: cases_t([N1] * KR) + [rang(j) for j in range(1, KR + 1)]
       + ["rang de la chanson", f"une chanson peut revenir : ${N1}$ choix à chaque rang", f"${fois([N1] * KR)} = {N1}^{KR} = {esp(E1[1])}$"],
    2: cases_t(list(range(N1, 0, -1)), False) + [rang(1), rang(N1), "chansons encore possibles à chaque rang",
                                                 f"${N1} \\times {N1 - 1} \\times \\dots \\times 1 = {N1}! = {esp(E1[2])}$"],
    3: cases_t([N1 - j for j in range(KA)]) + [rang(j) for j in range(1, KA + 1)]
       + ["rang de la chanson", "une chanson de moins à chaque rang", f"${fois([N1 - j for j in range(KA)])} = {esp(E1[3])}$"],
    4: [f"${KF}$ favorites", "$\\{" + ",\\ ".join("ABC"[:KF]) + "\\}$"] + ["$" + "\\ ".join(p_) + "$" for p_ in itertools.permutations("ABC"[:KF])]
       + [f"${KF}! = {fact(KF)}$\\\\ordres", "$A$, $B$, $C$ : trois chansons de la playlist",
          f"${esp(E1[4])}$ choix $\\times$ ${fact(KF)}$ ordres $= {esp(E1[3])}$ listes"],
    5: [r"\textbf{Garnitures au choix}", f"\\textbf{{Légumes (${NL}$)}}"] + [x_.capitalize() for x_ in FIG.LEGUMES]
       + [f"\\textbf{{Viandes (${NV}$)}}"] + [x_.capitalize() for x_ in FIG.VIANDES],
    6: cases_t([N2 - j for j in range(K2)]) + [f"$= {esp(A23)}$ listes ordonnées", f"chaque pizza est comptée ${K2}! = {fact(K2)}$ fois",
                                               f"$\\dbinom{{{N2}}}{{{K2}}} = \\dfrac{{{esp(A23)}}}{{{fact(K2)}}} = {esp(E2[1])}$ pizzas du jour"],
    7: [f"${NV}$ viandes", f"${NL}$ légumes", X_, f"$\\dbinom{{{NV}}}{{{V2}}} = {c_(NV, V2)}$",
        f"$\\dbinom{{{NL}}}{{{K2 - V2}}} = {c_(NL, K2 - V2)}$", f"$= {E2[2]}$"],
    8: [f"${v}$" for v in PARTS2 if 7.2 * v / E2[1] > 0.6] + [f"au moins une viande : ${E2[3]}$", f"les ${E2[1]}$ pizzas du jour, à l’échelle"]
       + [f"{n_} : ${v}$" for n_, v in zip(["aucune viande"] + [f"{j} viande{'s' if j > 1 else ''}" for j in range(1, K2 + 1)], PARTS2)],
    9: [t_ for k_ in range(N2 + 1) for t_ in (f"${c_(N2, k_)}$", f"${k_}$")]
       + ["nombre $k$ de garnitures", f"en tout : ${c_(N2, 0)} + {c_(N2, 1)} + {c_(N2, 2)} + \\dots + {c_(N2, N2)} = 2^{{{N2}}} = {esp(E2[4])}$",
          f"en gris, $0$ ou $1$ garniture : ${c_(N2, 0)} + {c_(N2, 1)} = {c_(N2, 0) + c_(N2, 1)}$"],
    10: [f"${j}$" for j in range(1, AMIS + 1)] + ["écran", f"${AMIS}$ sièges réservés, côte à côte"],
    11: [f"${AMIS - j}$" for j in range(AMIS)] + ["choix pour chaque siège, de gauche à droite",
                                                  f"${AMIS} \\times {AMIS - 1} \\times \\dots \\times 1 = {AMIS}! = {esp(E3[1])}$"],
    12: ["$I$", "$M$", "le bloc", f"le bloc et ${AMIS - 2}$ amis : ${AMIS - 1}$ places à donner", r"dans le bloc : $I\,M$ ou $M\,I$",
         f"$2 \\times {AMIS - 1}! = {esp(E3[2])}$"],
    13: [frac_t(1 - FR3), frac_t(FR3), f"côte à côte\\\\${esp(E3[2])}$", f"séparés\\\\${esp(E3[3])}$",
         f"les ${AMIS}! = {esp(E3[1])}$ placements, à l’échelle"],
    14: [f"${j}$" for j in range(1, AMIS + 1)] + ["écran", r"exemple : l’ami n\textsuperscript{o} $k$ sur le siège marqué $k$",
                                                  "choix de chaque ami, l’un après l’autre :", f"${fois(range(S12, S12 - AMIS, -1))}$",
                                                  f"$= \\dfrac{{{S12}!}}{{{S12 - AMIS}!}} = {esp(E3[4])}$"],
    15: [f"${N4}$ numéros"] + [f"${j}$" for j in range(1, N4 + 1)] + [f"${C4}$ numéros chance"] + [f"${j}$" for j in range(1, C4 + 1)]
        + [f"en rouge, une grille jouée : ${K4}$ numéros", "et $1$ numéro chance"],
    16: [f"${K4}$ numéros parmi ${N4}$", f"$\\dbinom{{{N4}}}{{{K4}}} = {esp(G5)}$", X_, "$1$ numéro chance", f"parmi ${C4}$ : ${C4}$ choix",
         f"${esp(G5)} \\times {C4} = {esp(E4[1])}$ grilles"],
    17: ["$1$ cas favorable : la grille jouée", f"${esp(E4[1])}$ cas équiprobables",
         f"$p = \\dfrac{{1}}{{{esp(E4[1])}}} \\approx {sci(1 / E4[1], 1)}$"],
    18: [f"${K4}$ bons numéros", f"${N4 - K4}$ autres numéros", X_, f"$\\dbinom{{{K4}}}{{{B3}}} = {c_(K4, B3)}$",
         f"$\\dbinom{{{N4 - K4}}}{{{K4 - B3}}} = {c_(N4 - K4, K4 - B3)}$",
         f"${c_(K4, B3)} \\times {c_(N4 - K4, K4 - B3)} = {esp(c_(K4, B3) * c_(N4 - K4, K4 - B3))}$ choix de ${K4}$ numéros"],
    19: [f"$\\approx {dec(1 - E4[4], 3)}$", f"$\\approx {dec(E4[4], 3)}$", f"aucun bon numéro\\\\${esp(A4)}$", f"au moins un\\\\${esp(G5 - A4)}$",
         f"les ${esp(G5)}$ choix de ${K4}$ numéros"],
}
for i, liste in ATTENDU.items():
    vus = FIG.TOUS[noms[i]].textes if noms[i] in FIG.TOUS else []
    ok(vus == liste, f"figure {noms[i]} : textes {[t_ for t_ in vus if t_ not in liste][:3]} au lieu de {[t_ for t_ in liste if t_ not in vus][:3]}"
       if sorted(vus) != sorted(liste) else f"figure {noms[i]} : textes dans le mauvais ordre")
ok(len(ATTENDU) == 20 and sum(len(v) for v in ATTENDU.values()) >= 250, "textes des schémas : relecture complète")
# accolades : chacune couvre exactement les parts de la barre qu'elle nomme
for i, quoi in ((8, [(1, None, f"au moins une viande : ${E2[3]}$"), (0, None, f"les ${E2[1]}$ pizzas du jour, à l’échelle")]),
                (13, [(0, 0, f"côte à côte\\\\${esp(E3[2])}$"), (1, 1, f"séparés\\\\${esp(E3[3])}$"), (0, None, f"les ${AMIS}! = {esp(E3[1])}$ placements, à l’échelle")]),
                (19, [(0, 0, f"aucun bon numéro\\\\${esp(A4)}$"), (1, 1, f"au moins un\\\\${esp(G5 - A4)}$"), (0, None, f"les ${esp(G5)}$ choix de ${K4}$ numéros")])):
    parts = M[noms[i]]["barre"]
    attendues = [(parts[a][1], parts[-1 if b is None else b][2], t_) for a, b, t_ in quoi]
    vues = M[noms[i]]["accolades"]
    ok(len(vues) == len(attendues) and all(abs(xa - ya) < 1e-9 and abs(xb - yb) < 1e-9 and t1 == t2 for (xa, xb, t1), (ya, yb, t2) in zip(vues, attendues)),
       f"figure {noms[i]} : une accolade ne couvre pas les bonnes parts")
# le cadre « le bloc » entoure les deux sièges d'Inès et Malik, et eux seuls
b0 = M[noms[12]]["bloc"][0]
cadre = re.search(r"\\draw\[otOrange!85!black, line width=1\.1pt, rounded corners=4pt\] \(([-\d.]+),[-\d.]+\) rectangle \(([-\d.]+),[-\d.]+\);", CODES[12])
ok(cadre is not None, "figure Ex3 Q2 : cadre du bloc")
if cadre:
    xa_, xb_ = float(cadre.group(1)), float(cadre.group(2))
    P_, L_ = FIG.PAS_SIEGE, 0.62
    ok((b0 - 1) * P_ + L_ + 0.04 < xa_ < b0 * P_ - 0.04 and (b0 + 1) * P_ + L_ + 0.04 < xb_ < (b0 + 2) * P_ - 0.04,
       "figure Ex3 Q2 : le cadre du bloc doit entourer deux sièges exactement")
ok(f"\\guidev{{{FIG.r4(N_REEL)}}}{{{FIG.r4(SEUIL)}}}" in CODES[20] and f"\\pnt[{FIG.VERT}]{{{FIG.r4(N_REEL)}}}{{{FIG.r4(SEUIL)}}}" in CODES[20],
   "figure Ex4 Q5 : pointillés et point au seuil")
ok(r"$y = 1 - (1 - p)^n$" in fig5["repere"].textes and r"{$y = 1 - (1 - p)^n$}" in CODES[20], "figure Ex4 Q5 : nom de la courbe")
# les schémas des énoncés ne donnent pas les réponses
for i, interdits in ((0, (E1[1], E1[2], E1[3], E1[4])), (5, (E2[1], E2[2], E2[3], E2[4], E2["4b"], A23)),
                     (10, (E3[1], E3[2], E3[3], E3[4])), (15, (E4[1], G5, c_(K4, B3) * c_(N4 - K4, K4 - B3), c_(N4 - K4, K4)))):
    for z in interdits:
        ok(not re.search(rf"(?<![\d,]){z}(?!\d)", figs[i]["alt"].replace("\u00a0", "")), f"énoncé : l’image {noms[i]} donne la réponse {z}")
        ok(not re.search(rf"(?<![\d,]){esp(z)}(?![\d])", textes(i)), f"énoncé : le schéma {noms[i]} affiche {z}")
# textes des images
alts = " ".join(f["alt"] for f in figs).replace("\u00a0", " ")
for nombre in (f"= {esp(E1[1])} suites".replace("\\,", " "), f"{N1}! = 6 227 020 800", f"13 × 12 × 11 = {esp(E1[3])}".replace("\\,", " "),
               "286 choix × 6 ordres = 1 716 listes", "990/6 = 165", "soit 60 pizzas", "20 sans viande, 75 avec une viande, 60 avec deux et 10 avec trois",
               "au moins une viande : 145", "1, 11, 55, 165, 330, 462, 462, 330, 165, 55, 11 et 1", "= 2 048", "9! = 362 880", "2 × 8! = 80 640",
               "80 640 côte à côte, soit 2/9, et 282 240 séparés, soit 7/9", "12!/3! = 79 833 600", "1 906 884 choix", "19 068 840 grilles",
               "p = 1/19 068 840, environ 5,2 × 10^(−8)", "10 × 946 = 9 460", "1 086 008 sans aucun bon numéro, environ 0,570",
               "820 876 avec au moins un bon numéro, environ 0,430", "n ≈ 278,7", "au moins 279 semaines"):
    ok(nombre in alts, f"textes des images : {nombre} absent")
ok(sum(PARTS2) == E2[1] and PARTS2 == [20, 75, 60, 10] and dec(N_REEL, 1) == "278{,}7" and NMIN == 279, "textes des images : valeurs recomptées")
ok(f"{dec(c_(N4 - K4, K4) / G5, 3)}" == "0{,}570" and esp(E4[1]) == "19\\,068\\,840", "textes des images : arrondis")
# chaque texte d’image en entier, refait à partir des données (tests de mutation du 11/12)
ea = lambda v: f"{int(v):,}".replace(",", " ")
da = lambda v, d: f"{float(v):.{d}f}".replace(".", ",")
X8 = math.floor(math.log10(float(E4[2])))
COTE_FR = Fraction(E3[2], E3[1])
COTE_N = math.isqrt(N4)
ok(COTE_N * COTE_N == N4, "Ex4 : la grille est un carré")
ALTS = [
    "Arbre pour choisir la formule de dénombrement : si l’ordre ne compte pas, combinaisons k parmi n ; s’il compte et qu’un élément peut revenir, "
    "k-uplets, n puissance k ; s’il compte sans répétition, arrangements n!/(n − k)!, et n! si k = n",
    f"{mot(KR).capitalize()} cases de {N1} choix chacune, une par rang de chanson, car une chanson peut revenir : {' × '.join([str(N1)] * KR)} = "
    f"{N1} puissance {KR} = {ea(E1[1])} suites",
    f"{mot(N1).capitalize()} cases numérotées de {N1} à 1 : le nombre de chansons encore possibles à chaque rang de lecture, dont le produit vaut "
    f"{N1}! = {ea(E1[2])}",
    f"{mot(KA).capitalize()} cases de {N1}, {N1 - 1} et {N1 - 2} choix pour les {mot(KA)} premières chansons jouées : {N1} × {N1 - 1} × {N1 - 2} = "
    f"{ea(E1[3])}",
    f"Un choix de {KF} chansons favorites A, B, C donne {fact(KF)} listes ordonnées ABC, ACB, BAC, BCA, CAB et CBA : {E1[4]} choix × {fact(KF)} "
    f"ordres = {ea(E1[3])} listes",
    f"Carte de la pizzeria : {NL} légumes ({', '.join(FIG.LEGUMES)}) et {NV} viandes ({', '.join(FIG.VIANDES)})",
    f"{N2} × {N2 - 1} × {N2 - 2} = {A23} listes ordonnées de {K2} garnitures ; chaque pizza y est comptée {K2}! = {fact(K2)} fois, d’où "
    f"{A23}/{fact(K2)} = {E2[1]} pizzas du jour",
    f"Groupe de {NV} viandes dont {V2} choisies et groupe de {NL} légumes dont {K2 - V2} choisi : {c_(NV, V2)} choix de viandes multipliés par "
    f"{NL} choix de légume, soit {E2[2]} pizzas",
    f"Barre à l’échelle des {E2[1]} pizzas du jour, partagée selon le nombre de viandes : {PARTS2[0]} sans viande, {PARTS2[1]} avec une viande, "
    f"{PARTS2[2]} avec deux et {PARTS2[3]} avec trois ; au moins une viande : {E2[3]}",
    f"Diagramme en barres du nombre de pizzas selon le nombre k de garnitures, de 0 à {N2} : {', '.join(str(c_(N2, j)) for j in range(N2))} "
    f"et {c_(N2, N2)}, dont la somme vaut 2 puissance {N2} = {ea(E2[4])}",
    f"Rangée de {AMIS} sièges de cinéma côte à côte, numérotés de 1 à {AMIS}, face à l’écran",
    f"Les {AMIS} sièges portent le nombre d’amis encore debout quand on les remplit de gauche à droite, de {AMIS} à 1 : {AMIS}! = {ea(E3[1])} "
    f"placements",
    f"Inès et Malik collés en un bloc sur deux sièges voisins : le bloc et les {AMIS - 2} autres amis font {AMIS - 1} places à donner, et le bloc "
    f"a 2 ordres, d’où 2 × {AMIS - 1}! = {ea(E3[2])}",
    f"Barre à l’échelle des {AMIS}! = {ea(E3[1])} placements : {ea(E3[2])} côte à côte, soit {COTE_FR}, et {ea(E3[3])} séparés, soit {FR3}",
    f"Rangée de {S12} sièges dont {AMIS} occupés par les amis numérotés et {S12 - AMIS} vides : "
    f"{' × '.join(str(v) for v in range(S12, S12 - AMIS, -1))} = {S12}!/{S12 - AMIS}! = {ea(E3[4])} placements",
    f"Grille du jeu : {N4} numéros en {COTE_N} lignes de {COTE_N} et {C4} numéros chance ; en exemple, une grille jouée avec {K4} numéros et "
    f"1 numéro chance cochés en rouge",
    f"{K4} numéros parmi {N4}, soit {ea(G5)} choix, multipliés par les {C4} choix du numéro chance : {ea(E4[1])} grilles",
    f"Un cas favorable, la grille jouée, sur {ea(E4[1])} cas équiprobables : p = 1/{ea(E4[1])}, environ {da(float(E4[2]) / 10 ** X8, 1)} × "
    f"10^({X8})".replace("(-", "(−"),
    f"Groupe des {K4} bons numéros dont {B3} tirés et groupe des {N4 - K4} autres numéros dont {K4 - B3} tirés : {c_(K4, B3)} × "
    f"{ea(c_(N4 - K4, K4 - B3))} = {ea(NUM3)} choix avec exactement {B3} bons numéros",
    f"Barre à l’échelle des {ea(G5)} choix de {K4} numéros : {ea(c_(N4 - K4, K4))} sans aucun bon numéro, environ {da(c_(N4 - K4, K4) / G5, 3)}, "
    f"et {ea(G5 - c_(N4 - K4, K4))} avec au moins un bon numéro, environ {da(E4[4], 3)}",
    f"Courbe de n ↦ 1 − (1 − p)^n, croissante vers 1, et droite y = {da(SEUIL, 2)} : elles se coupent pour n ≈ {da(N_REEL, 1)}, donc il faut "
    f"au moins {NMIN} semaines",
    "Aperçu : exercices corrigés de dénombrement en Terminale, avec trois cases A, B, C et le coefficient binomial k parmi n"]
ok(len(figs) == len(ALTS), "textes des images : 22 attendus")
for f_, attendu in zip(figs, ALTS):
    ok(f_["alt"].replace(" ", " ") == attendu, f"texte de l’image {f_['nom']} : « {f_['alt']} » au lieu de « {attendu} »")

# ---------------------------------------------------------------- 4. Forme de la page (4 exercices, consigne du 08/12/2026)
from PIL import Image  # noqa: E402

EXAMEN = "Type bac"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["slug"] == ICI.name and INFO["vignette"] == "carte-exercices-denombrement-terminale", "slug et vignette")
ok(INFO["section"] == "terminale" and INFO["niveaux"] == ["Lycée"] and INFO["ordre"] == 9, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["terminale/combinatoire-et-denombrement"], "chapitre remplacé (redirection de l’ancienne page)")
ok(INFO["publie"] == "2026-12-11" and INFO["modifie"] >= INFO["publie"], "dates")
ok(len(INFO["motsCles"]) >= 10 and INFO["motsCles"][0] == "dénombrement terminale exercices corrigés", "mots-clés")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok(re.findall(r"^\| \d \| ([^|]+) \|", CORPS, re.M) == [t_ for t_ in ("Ordre et répétitions dans une playlist", "Combinaisons avec conditions",
                                                                        "Permutations au cinéma", "Probabilités sur un jeu de tirage")]
   and re.findall(r"^## Exercice \d : (.+) \{Lycée\}$", CORPS, re.M) == ["Ordre et répétitions dans une playlist", "Combinaisons avec conditions",
                                                                       "Permutations au cinéma", "Probabilités sur un jeu de tirage"], "thèmes du tableau = titres")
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
exos_forme = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos_forme), 2):
    k, txt = exos_forme[i], exos_forme[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok(en.count("[IMAGE_") == 1, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees == (5 if k == "4" else 4), f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") >= 2 and qq.count("[IMAGE_") == 1 and qq.index("[IMAGE_") < qq.index("::: resultat") < qq.index("::: attention"),
           f"Ex{k} « {qq.splitlines()[0]} » : au moins 2 étapes, puis le schéma, le résultat et l’erreur fréquente")
        att = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*\$", att) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(INFO["liees"] == ["formulaires/combinatoire", "formulaires/lois-de-probabilite", "formulaires/probabilites", "exercices-corriges/loi-binomiale-terminale",
                     "exercices-corriges/probabilites-conditionnelles-premiere"], "pages liées")
for chemin_ in INFO["liees"]:
    ok((FRONT / "contenu" / chemin_ / "formulaire.md").exists(), f"page liée introuvable : {chemin_}")
for chemin_ in ("formulaires/combinatoire", "exercices-corriges/loi-binomiale-terminale"):
    retour = json.loads((FRONT / "contenu" / chemin_ / "formulaire.md").read_text(encoding="utf-8").split("\n---\n")[0].lstrip("-\n"))
    ok("exercices-corriges/denombrement-terminale" in retour.get("liees", []), f"lien retour absent : {chemin_}")
ok("/ressources-gratuites/exercices-corriges/denombrement-terminale/" in
   (FRONT / "contenu" / "exercices-corriges" / "loi-binomiale-terminale" / "formulaire.md").read_text(encoding="utf-8"),
   "lien dans le texte de la page loi-binomiale-terminale")
liens = re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS)
ok(len(liens) == 6, f"{len(liens)} liens dans le texte")
for lien in liens:
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S))
ok("'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(not re.search(r"\d \d{3}", json.dumps(INFO, ensure_ascii=False)), "en-tête : espace insécable dans les milliers")
ok(not re.search(r"[«»]", CORPS), "pas de guillemets dans le texte (réservés aux valeurs fausses)")
ok("brevet" not in TEXTE.lower() and "sweelco" not in TEXTE.lower() and "loto" not in TEXTE.lower() and "boule" not in TEXTE.lower()
   and "euromillions" not in TEXTE.lower(), "mots interdits (brevet, marque d’un jeu)")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S) + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
ok(len(formules) > 250, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|dbinom|binom|times|leqslant|geqslant|mathcal|ln|iff|dots)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}"), f"accolades : {f_[:40]}")
# exemples de la FAQ : justes, et différents de ceux des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"]).replace("\u00a0", " ")
ok(10 * 9 == 90 and c_(10, 2) == 45 and perm_(9, 4) == 3024 and c_(9, 4) == 126 and 3024 // 24 == 126 and 6 ** 3 == 216 and perm_(6, 3) == 120
   and 2 ** 6 == 64 and Fraction(c_(4, 2), c_(10, 2)) == Fraction(2, 15) and c_(4, 2) == 6, "FAQ : calculs")
for ex_faq in ("10 × 9 = 90", "90/2 = 45", "(9 × 8 × 7 × 6)/(4 × 3 × 2 × 1) = 3 024/24 = 126", "6³ = 216", "6 × 5 × 4 = 120", "2⁶ = 64",
               "(2 parmi 4)/(2 parmi 10) = 6/45 = 2/15", "k parmi n est égal à n − k parmi n"):
    ok(ex_faq in faq, f"FAQ : {ex_faq} absent")
ok(len(INFO["faq"]) == 6, "6 questions dans la FAQ")
for deja in ("président", "trésorier", "binôme", "drapeau", "option", "filles", "\\dbinom{9}{4}", "126", "216", "3\\,024", "{2}{15}"):
    ok(deja not in CORPS, f"exemple de la FAQ repris dans les exercices : {deja}")
# exemples de cette page : absents des pages liées, du sujet de bac et du chapitre de la plateforme
AUTRES = [(FRONT / "contenu" / p_ / "formulaire.md") for p_ in INFO["liees"] + ["bac/sujet-bac-maths-corrige"]]
CH95 = FRONT / "cours" / "format_v1" / "chantier" / "terminale" / "95_combinatoire-et-denombrement"
AUTRES += [CH95 / f_ for f_ in ("exercices.txt", "cours_94.txt", "fiche_39.txt")] + sorted((CH95 / "quiz").glob("*"))
CONTEXTES = ("playlist", "pizza", "garniture", "cinéma", "Inès", "Malik", "Jade", "numéro chance", "favorites")
DISTINCTS = (E1[1], E1[3], E2[3], E2["4b"], E3[2], E3[3], E3[4], E4[1], G5, c_(N4 - K4, K4), G5 - c_(N4 - K4, K4),
             c_(K4, B3) * c_(N4 - K4, K4 - B3), KR ** N1, fact(N1) // fact(KA), AMIS ** AMIS, perm_(N4, K4))
for fichier in AUTRES:
    if not fichier.is_file():
        ok(fichier.suffix != ".md", f"page introuvable : {fichier}")
        continue
    autre = fichier.read_text(encoding="utf-8")
    plat = re.sub(r"\\,|\u202f|\u00a0|(?<=\d) (?=\d{3})", "", autre)
    for x_ in CONTEXTES:
        ok(x_.lower() not in autre.lower(), f"contexte de cette page déjà présent dans {fichier.parent.name}/{fichier.name} : {x_}")
    for v in DISTINCTS:
        ok(not re.search(rf"(?<![\d,.]){v}(?![\d])", plat), f"résultat de cette page déjà présent dans {fichier.parent.name}/{fichier.name} : {v}")

print(f"{controles} contrôles ({NB_PAGE['egalites']} égalités, {NB_PAGE['comparaisons']} comparaisons, {NB_PAGE['approx']} arrondis, "
      f"{NB_PAGE['maillons']} équivalences, {NB_PAGE['factorielles']} factorielles et {NB_PAGE['binomiaux']} k parmi n dans la page ; "
      f"{nb['egalites'] - NB_PAGE['egalites']} égalités et {nb['approx'] - NB_PAGE['approx']} arrondis dans les schémas ; "
      f"{PL} placements énumérés), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
