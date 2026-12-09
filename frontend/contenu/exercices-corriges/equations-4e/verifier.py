# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les équations : 4e ».

    python -X utf8 contenu/exercices-corriges/equations-4e/verifier.py

1. Recalcule par le calcul formel (sympy, valeurs exactes) chaque relation
   écrite dans la page. Une relation sans inconnue est une égalité, un « ≠ »
   ou une inégalité entre nombres : elle est recalculée. Une relation avec
   l'inconnue x (ou n) est soit une identité (développement juste pour tout x),
   soit une équation : elle est résolue, et sa solution doit être l'une de
   celles de la question (les équations fausses ne sont admises que dans
   l'erreur fréquente, avec la valeur fausse annoncée). Dans un même bloc de
   calcul, toutes les équations ont la même solution (étapes équivalentes).
2. Refait chaque réponse de façon indépendante (fractions exactes), à partir
   des données de figures/figures.py.
3. Contrôle les schémas : balances chargées des masses de l'énoncé, sauts à
   l'échelle sur les droites graduées, étapes de résolution, barres de prix,
   rectangle, triangles et carrés à l'échelle ; ceux des énoncés ne donnent
   pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont la synthèse en dernier, pas d'outil,
   jamais « brevet » en 4e).
"""
import importlib.util
import json
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from PIL import Image
from sympy.parsing.sympy_parser import (implicit_multiplication, parse_expr, rationalize,
                                        standard_transformations)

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


def sans_erreur(k, q):
    return question(k, q).split("::: attention Erreur fréquente")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


# ---------------------------------------------------------------- 2. Réponses refaites indépendamment
x_ = sp.Symbol("x")
# Ex1
(a1, b1, c1, d1), (t1, t2) = FIG.EX1_TEST
VAL_G = {v: a1 * v + b1 for v in (t1, t2)}
VAL_D = {v: c1 * v + d1 for v in (t1, t2)}
ok((a1, b1, c1, d1, t1, t2) == (3, 5, 1, 1, -2, 4), "Ex1 Q1 : données 3x + 5 = x + 1, −2 et 4")
ok(VAL_G[t1] == VAL_D[t1] == -1 and VAL_G[t2] == 17 and VAL_D[t2] == 5, "Ex1 Q1 : −1 et −1, 17 et 5")
ok(F(d1 - b1, a1 - c1) == t1, "Ex1 Q1 : −2 est bien la seule solution")
(p1, r1), (p2, r2) = FIG.EX1_SIMPLES
S_ADD, S_SOUS = r1 - p1, r2 - p2
ok((p1, r1, p2, r2) == (7, 3, -5, -2) and S_ADD == -4 and S_SOUS == 3, "Ex1 Q2 : −4 et 3")
ok(r1 + p1 == 10 and 10 + p1 == 17, "Ex1 Q2 : erreur fréquente 10")
(m1, s1_), (dv, s2_) = FIG.EX1_PRODUIT
S_MUL, S_DIV = F(s1_, m1), s2_ * dv
ok((m1, s1_, dv, s2_) == (5, -35, 3, 6) and S_MUL == -7 and S_DIV == 18, "Ex1 Q3 : −7 et 18")
ok(s1_ - m1 == -40 and m1 * (-40) == -200 and F(s2_, dv) == 2, "Ex1 Q3 : erreurs fréquentes −40 et 2")
nb_, mb_, tot_ = FIG.EX1_BALANCE
S_BAL = F(tot_ - mb_, nb_)
ok((nb_, mb_, tot_) == (3, 2, 14) and S_BAL == 4 and tot_ - mb_ == 12, "Ex1 Q4 : 3x + 2 = 14, x = 4")
# Ex2
SOL2 = []
for q, lignes in enumerate(FIG.EX2):
    sols = set()
    for g, d in lignes:
        e = sp.sympify(re.sub(r"(\d)\s*([x(])", r"\1*\2", g).replace(")(", ")*(")) - sp.sympify(re.sub(r"(\d)\s*([x(])", r"\1*\2", d))
        sols.add(tuple(sp.solve(e, x_)))
    ok(len(sols) == 1, f"Ex2 Q{q + 1} : les lignes du schéma n'ont pas toutes la même solution {sols}")
    SOL2.append(next(iter(sols))[0])
ok(SOL2 == list(FIG.EX2_SOLUTIONS) == [4, -3, 7, -1], f"Ex2 : solutions {SOL2}")
ok(F(16, 10) == F(8, 5) and 7 * F(8, 5) - 4 == F("7.2") and 3 * F(8, 5) + 12 == F("16.8"), "Ex2 Q1 : erreur 1,6")
ok(5 - 2 * 3 == -1 and 3 * (5 - 2) == 9 and 5 + 8 == 13 and 2 * (3 * 7 + 1) - (7 - 4) == 41 and 4 * 7 + 5 == 33, "Ex2 : erreurs fréquentes")
# Ex3
k3, tot3 = FIG.EX3_AGES
TOM = F(tot3, k3 + 1)
LEA = k3 * TOM
ok(TOM == 8 and LEA == 24 and TOM + LEA == tot3, "Ex3 Q1 : 8 et 24 ans")
dr, per = FIG.EX3_RECT
LARG = F(per - 2 * dr, 4)
LONG = LARG + dr
ok(LARG == 7 and LONG == 12 and 2 * (LARG + LONG) == per, "Ex3 Q2 : 7 cm et 12 cm")
ok(F(per - dr, 2) == F(33, 2) and 2 * (F(33, 2) + F(33, 2) + dr) == 76, "Ex3 Q2 : erreur 16,5 et 76 cm")
pa, pb, pc = FIG.EX3_TARIFS
PLACES = F(pb, pa - pc)
ok(PLACES == 10 and pa * PLACES == pb + pc * PLACES == 90, "Ex3 Q3 : 10 places, 90 €")
ok(all(pa * n > pb + pc * n for n in (11, 12, 20)) and all(pa * n < pb + pc * n for n in (1, 8, 9)), "Ex3 Q3 : B moins cher au-delà de 10")
S84 = FIG.EX3_CONSECUTIFS
N1 = F(S84 - 3, 3)
ok(N1 == 27 and N1 + (N1 + 1) + (N1 + 2) == S84 and F(S84, 3) == 28, "Ex3 Q4 : 27, 28, 29, erreur 28")
# Ex4
(ta, tb), (ca, cb) = FIG.EX4_TRI, FIG.EX4_CAR
PT = lambda v: 3 * (ta * v + tb)  # noqa: E731
PC = lambda v: 4 * (ca * v + cb)  # noqa: E731
ok(PT(FIG.EX4_TEST) == 21 and PC(FIG.EX4_TEST) == 16, "Ex4 Q1 : 21 et 16 cm")
EGAL = F(4 * cb - 3 * tb, 3 * ta - 4 * ca)
ok(EGAL == 10 and PT(EGAL) == PC(EGAL) == 36 and EGAL > 1, "Ex4 Q3 : x = 10, 36 cm")
DOUBLE = F(-8 - 6, 3 - 8)
ok(DOUBLE == FIG.EX4_DOUBLE == F(14, 5) and PT(DOUBLE) == 2 * PC(DOUBLE) and PT(DOUBLE) == F("14.4") and PC(DOUBLE) == F("7.2") and DOUBLE > 1,
   "Ex4 Q4 : x = 2,8")
ok(PT(2) == 12 and PC(2) == 4 and 12 != 2 * 4 and 3 * 5 + 2 == 17, "Ex4 : erreurs fréquentes")

# ---------------------------------------------------------------- 1. Relations (sympy)
W = sp.Rational
n_ = sp.Symbol("n")
TR = standard_transformations + (implicit_multiplication, rationalize)
NOMMES = {"P_T": "(3*(x+2))", "P_C": "(4*(x-1))"}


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


def sympy_de(e):
    """Fragment LaTeX → expression exacte en x ou n, ou None (texte, autre lettre)."""
    e = e.strip().rstrip(".,")
    if not e or "\\text" in e:
        return None
    for nom_, val in NOMMES.items():
        e = e.replace(nom_, val)
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        e = commande(e, r"\\d?frac", 2, "(({0})/({1}))")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or "^" in e or re.search(r"[A-Za-mo-wyz]", e):
        return None
    if not re.fullmatch(r"[\dxn.\s+\-*/()]+", e):
        return None
    try:
        return parse_expr(e, local_dict={"x": x_, "n": n_}, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


def solutions(a, b):
    """'tout' (identité), 'vide' (égalité toujours fausse) ou la solution de a = b."""
    diff = sp.simplify(a - b)
    if diff == 0:
        return "tout"
    libres = diff.free_symbols
    if not libres:
        return "vide"
    s = sp.solve(diff, *libres)
    return F(int(s[0].p), int(s[0].q)) if len(s) == 1 and s[0].is_Rational else ("autre", tuple(s))


OPS = r"(=|<|>|\\neq|\\geqslant|\\leqslant)"
nb_numeriques = nb_differents = nb_equations = nb_identites = nb_fausses = 0


def relations_seg(seg, admis, ou, faux=frozenset()):
    """Contrôle chaque relation d'un segment ; renvoie la liste des solutions des équations rencontrées."""
    global nb_numeriques, nb_differents, nb_equations, nb_identites, nb_fausses
    sols = []
    morceaux = re.split(OPS, seg)
    textes = morceaux[0::2]
    valeurs = [sympy_de(t) for t in textes]
    for i, op in enumerate(morceaux[1::2]):
        a, b = valeurs[i], valeurs[i + 1]
        if a is None or b is None:
            continue
        quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
        if not (a.free_symbols or b.free_symbols):
            nb_numeriques += 1
            if op == "=":
                ok(a == b, f"égalité fausse, {quoi} ({a} ≠ {b})")
            elif op == r"\neq":
                nb_differents += 1
                ok(a != b, f"« ≠ » faux, {quoi}")
            else:
                ok({"<": a < b, ">": a > b, r"\geqslant": a >= b, r"\leqslant": a <= b}[op], f"inégalité fausse, {quoi}")
            continue
        if op != "=":
            continue
        s = solutions(a, b)
        if s == "tout":
            nb_identites += 1
            continue
        nb_equations += 1
        if s in admis:
            sols.append(s)
        elif s in faux:
            nb_fausses += 1
        else:
            ok(False, f"équation de solution inattendue {s}, {quoi}")
    return sols


def relations(texte, admis, ou, faux=frozenset(), blocs=True):
    """Toutes les relations d'un texte ; dans un bloc $$…$$, les équations ont toutes la même solution."""
    for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S):
        b2 = re.sub(r"\\(begin|end)\{aligned\}", " ", b)
        sols, prec, n_rel = [], None, 0
        for ligne in re.split(r"\\\\", b2):
            ligne = ligne.replace("&", " ").strip()
            if not ligne:
                continue
            if re.match(r"^(=|<|>|\\neq)", ligne) and prec is not None:
                ligne = prec + " " + ligne
            avant = nb_numeriques + nb_equations + nb_identites
            sols += relations_seg(ligne, admis, ou, faux)
            n_rel += nb_numeriques + nb_equations + nb_identites - avant
            prec = re.split(OPS, ligne)[-1]
        if blocs:
            ok(n_rel > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
            ok(len(set(sols)) <= 1, f"{ou} : étapes non équivalentes dans un bloc ({set(sols)}) : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, admis, ou, faux)


# Solutions admises par question (dans la correction juste) et valeurs fausses de l'erreur fréquente
BONNES = {
    (1, 1): {t1, t2}, (1, 2): {S_ADD, S_SOUS}, (1, 3): {S_MUL, S_DIV}, (1, 4): {S_BAL},
    (2, 1): {SOL2[0]}, (2, 2): {SOL2[1]}, (2, 3): {SOL2[2]}, (2, 4): {SOL2[3]},
    (3, 1): {TOM}, (3, 2): {LARG}, (3, 3): {PLACES}, (3, 4): {N1},
    (4, 1): {FIG.EX4_TEST}, (4, 2): {FIG.EX4_TEST}, (4, 3): {EGAL}, (4, 4): {DOUBLE},
}
FAUSSES = {
    (1, 1): set(), (1, 2): {F(10)}, (1, 3): {F(-40), F(2)}, (1, 4): {F(14, 3) - 2},
    (2, 1): {F(8, 5)}, (2, 2): {F(3)}, (2, 3): {"vide", F(5)}, (2, 4): {"vide", F(7)},
    (3, 1): set(), (3, 2): {F(33, 2)}, (3, 3): set(), (3, 4): {F(28)},
    (4, 1): set(), (4, 2): {"vide"}, (4, 3): {F(-2)}, (4, 4): {F(2)},
}
ENONCES_SOL = {1: {t1, S_ADD, S_SOUS, S_MUL, S_DIV}, 2: set(SOL2), 3: set(), 4: {FIG.EX4_TEST}}

relations(CORPS.split("## Exercice 1")[0], set(), "introduction")
for k in range(1, NB_EXOS + 1):
    relations(enonce(k), ENONCES_SOL[k], f"Ex{k} énoncé")
    for q in range(1, 5):
        relations(sans_erreur(k, q), BONNES[(k, q)], f"Ex{k} Q{q}")
        relations(erreur(k, q), BONNES[(k, q)], f"Ex{k} Q{q} erreur fréquente", faux=FAUSSES[(k, q)])
ok(nb_numeriques >= 60, f"seulement {nb_numeriques} relations numériques recalculées")
ok(nb_equations >= 70, f"seulement {nb_equations} équations résolues")
ok(nb_identites >= 6, f"seulement {nb_identites} développements contrôlés")
ok(nb_differents >= 3, f"seulement {nb_differents} « ≠ » contrôlés")
ok(nb_fausses >= 14, f"seulement {nb_fausses} équations fausses des erreurs fréquentes recalculées")
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        e_ = erreur(k, q)
        ok("\\neq" in e_ or re.search(r"\d+\$? cm|\$\d", e_), f"Ex{k} Q{q} : erreur fréquente sans calcul")

# rappel : les deux règles de développement
ok(sp.expand(sp.Symbol("k") * (sp.Symbol("a") + sp.Symbol("b"))) == sp.Symbol("k") * sp.Symbol("a") + sp.Symbol("k") * sp.Symbol("b")
   and sp.expand(-(sp.Symbol("a") - sp.Symbol("b"))) == -sp.Symbol("a") + sp.Symbol("b"), "rappel : développements")
ecrit("$k(a + b) = ka + kb$", CORPS, "rappel")
ecrit("$-(a - b) = -a + b$", CORPS, "rappel")

# Données des énoncés
for frag in ("$3x + 5 = x + 1$", "$x + 7 = 3$", "$x - 5 = -2$", "$5x = -35$", "$\\dfrac{x}{3} = 6$", "masse de $x$ kg"):
    ecrit(frag, enonce(1), "Ex1 : données")
lignes_enonce2 = re.findall(r"^\d\. \$(.+)\$$", enonce(2), re.M)
ok(lignes_enonce2 == [" = ".join(lg[0]) .replace(" - ", " - ") for lg in FIG.EX2], f"Ex2 : équations de l'énoncé {lignes_enonce2}")
for frag in (f"trois fois l’âge de Tom. À eux deux, ils ont ${tot3}$ ans", f"dépasse sa largeur de ${dr}$ cm", f"son périmètre est ${per}$ cm",
             f"le tarif A coûte ${pa}$ € la place", f"une carte à ${pb}$ €, puis chaque place coûte ${pc}$ €", f"est égale à ${S84}$"):
    ecrit(frag, enonce(3), "Ex3 : données")
for frag in ("strictement supérieur à $1$", "longueur $x + 2$", "longueur $x - 1$", f"pour $x = {FIG.EX4_TEST}$", "le double de celui du carré"):
    ecrit(frag, enonce(4), "Ex4 : données")

# Résultats écrits
ecrit(f"${t1}$ est solution de l’équation $3x + 5 = x + 1$, mais ${t2}$ n’en est pas une", resultat(1, 1), "Ex1 Q1")
ecrit(f"La solution de $x + 7 = 3$ est ${S_ADD}$, et celle de $x - 5 = -2$ est ${S_SOUS}$", resultat(1, 2), "Ex1 Q2")
ecrit(f"La solution de $5x = -35$ est ${S_MUL}$, et celle de $\\dfrac{{x}}{{3}} = 6$ est ${S_DIV}$", resultat(1, 3), "Ex1 Q3")
ecrit(f"$3x + 2 = 14$, et une boîte a une masse de ${S_BAL}$ kg", resultat(1, 4), "Ex1 Q4")
for q, s in enumerate(SOL2, 1):
    ecrit(f"a une seule solution : ${s}$.", resultat(2, q), f"Ex2 Q{q}")
    ecrit(f"${' = '.join(FIG.EX2[q - 1][0])}$", resultat(2, q), f"Ex2 Q{q} : équation rappelée")
ecrit(f"Tom a ${TOM}$ ans et Léa a ${LEA}$ ans", resultat(3, 1), "Ex3 Q1")
ecrit(f"${LARG}$ cm de largeur et ${LONG}$ cm de longueur", resultat(3, 2), "Ex3 Q2")
ecrit(f"pour ${PLACES}$ places : ${pa * PLACES}$ €", resultat(3, 3), "Ex3 Q3")
ecrit(f"${N1}$, ${N1 + 1}$ et ${N1 + 2}$", resultat(3, 4), "Ex3 Q4")
ecrit(f"périmètre de ${PT(FIG.EX4_TEST)}$ cm et le carré de ${PC(FIG.EX4_TEST)}$ cm", resultat(4, 1), "Ex4 Q1")
ecrit("$P_T = 3x + 6$ et $P_C = 4x - 4$", resultat(4, 2), "Ex4 Q2")
ecrit(f"pour $x = {EGAL}$, et ce périmètre vaut ${PT(EGAL)}$ cm", resultat(4, 3), "Ex4 Q3")
ecrit("pour $x = 2{,}8$", resultat(4, 4), "Ex4 Q4")
ecrit("On a bien $10 > 1$", question(4, 3), "Ex4 Q3 : condition x > 1")
ecrit("On a bien $2{,}8 > 1$", question(4, 4), "Ex4 Q4 : condition x > 1")
ecrit("ne vérifie pas $x > 1$", erreur(4, 3), "Ex4 Q3 : condition x > 1")

# FAQ (exemples différents de ceux des exercices et des pages liées)
faq = " ".join(r for _, r in INFO["faq"])
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")
ok(sp.solve(6 * x_ + 1 - (2 * x_ + 13), x_) == [3] and sp.solve(4 * x_ + 1 - 13, x_) == [3], "FAQ 1 : 6x + 1 = 2x + 13")
ecrit("6x + 1 = 2x + 13 donne 4x + 1 = 13 en soustrayant 2x, puis 4x = 12 et x = 3", faq, "FAQ 1")
ok(2 * 5 - 1 == 9 == 5 + 4 and 2 * 3 - 1 == 5 and 3 + 4 == 7, "FAQ 2 : 2x − 1 = x + 4")
ecrit("Pour 2x − 1 = x + 4, le nombre 5 donne 9 et 9", faq, "FAQ 2")
ecrit("Le nombre 3 donne 5 et 7", faq, "FAQ 2")
ok(sp.solve(x_ - 9 - 4, x_) == [13], "FAQ 3 : x − 9 = 4")
ecrit("x − 9 = 4 donne x = 13", faq, "FAQ 3")
ok(sp.solve(4 * (x_ + 3) - (2 * x_ + 20), x_) == [4] and sp.expand(-(x_ - 6)) == -x_ + 6, "FAQ 4")
ecrit("4(x + 3) = 2x + 20 devient 4x + 12 = 2x + 20, puis 2x = 8 et x = 4", faq, "FAQ 4")
ecrit("−(x − 6) = −x + 6", faq, "FAQ 4")
ok(sp.solve(x_ + 15 - 4 * x_, x_) == [5], "FAQ 5 : x + 15 = 4x")
ecrit("x + 15 = 4x, d’où 15 = 3x et x = 5", faq, "FAQ 5")
ok(sp.solve(3 * x_ + 2 - 11, x_) == [3] and sp.simplify(2 * x_ + 5 - (2 * x_ + 1)) == 4 and sp.expand(3 * (x_ + 1)) == 3 * x_ + 3, "FAQ 6")
for x__ in ("3x + 2 = 11", "2x + 5 = 2x + 1", "5 = 1", "3(x + 1) = 3x + 3"):
    ecrit(x__, faq, "FAQ 6")
for x__ in ("6x + 1", "2x + 13", "2x - 1 = x + 4", "x - 9 = 4", "4(x + 3)", "2x + 20", "-(x - 6)", "x + 15 = 4x", "3x + 2 = 11",
            "2x + 5 = 2x + 1", "3(x + 1)"):
    ok(x__ not in CORPS, f"la FAQ reprend un calcul des exercices : {x__}")
for page in ("formulaires/equations-inequations", "exercices-corriges/calcul-litteral-4e", "exercices-corriges/calcul-litteral-3e",
             "exercices-corriges/nombres-relatifs-4e", "exercices-corriges/perimetres-aires-6e"):
    autre = (FRONT / "contenu" / page / "formulaire.md").read_text(encoding="utf-8")
    for x__ in ("6x + 1 = 2x + 13", "2x − 1 = x + 4", "2x - 1 = x + 4", "x − 9 = 4", "x - 9 = 4", "4(x + 3) = 2x + 20", "x + 15 = 4x",
                "3x + 2 = 11", "2x + 5 = 2x + 1", "3x + 5 = x + 1", "7x - 4 = 3x + 12", "5 - 2x = 11", "3(x - 2) = x + 8",
                "2(3x + 1) - (x - 4)", "5x = -35", "3x + 2 = 14", "x + 3x = 32", "9x = 30 + 6x", "= 84", "3x + 6 = 4x - 4"):
        ok(x__ not in autre, f"exemple déjà présent dans {page} : {x__}")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
noms = [f["nom"] for f in INFO["figures"]]


def nb(motif, code):
    return len(re.findall(motif, code))


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


def f2(v):
    return f"{float(v):.3f}"


BOITE_X = r"\\filldraw\[fill=otNavy!18, draw=otNavy, line width=0.9pt, rounded corners=1.5pt\]"
POIDS_ = r"\\filldraw\[fill=otOrange!22"
FANTOME = r"\\draw\[otMuted, line width=0.8pt, dash pattern"
# Ex1 : balances
ok(nb(BOITE_X, figs[noms[0]]) == nb_ and nb(POIDS_, figs[noms[0]]) == mb_ + 1, f"schéma {noms[0]} : {nb_} boîtes, {mb_} masses de 1 kg et 14 kg")
ok(nb(r"\{\$1\$\}", figs[noms[0]]) == mb_ and nb(rf"\{{\${tot_}\$\}}", figs[noms[0]]) == 1, f"schéma {noms[0]} : masses écrites")
ok(nb(BOITE_X, figs[noms[4]]) == nb_ + 1 and nb(FANTOME, figs[noms[4]]) == 2 * mb_, f"schéma {noms[4]} : 2 + 2 masses retirées en pointillés")
ok(nb(rf"\{{\${tot_ - mb_}\$\}}", figs[noms[4]]) == 1 and nb(rf"\{{\${S_BAL}\$\}}", figs[noms[4]]) == 1, f"schéma {noms[4]} : 12 kg puis 4 kg")
ok(nb(r"\\draw\[otMuted, line width=2.2pt\]", figs[noms[4]]) == 2, f"schéma {noms[4]} : deux balances")
# Ex1 : droites graduées à l'échelle
X1 = lambda v: 0.45 + (v + 6) * 0.54  # noqa: E731
for v1, v2, y in ((S_ADD, r1, 0.9), (S_SOUS, r2, -1.3)):
    ecrit(f"({f2(X1(v1))},{f2(y + 0.08)}) .. controls", figs[noms[2]], f"schéma {noms[2]} : départ du saut en {v1}")
    ecrit(f".. ({f2(X1(v2))},{f2(y + 0.08)});", figs[noms[2]], f"schéma {noms[2]} : arrivée du saut en {v2}")
X2 = lambda v: 0.5 + (v + 35) * 0.2  # noqa: E731
for k in range(m1):
    ecrit(f"({f2(X2(S_MUL * k))},0.980) .. controls", figs[noms[3]], f"schéma {noms[3]} : saut {k + 1}")
ok(nb(r"\.\. controls", figs[noms[3]]) == m1 and abs(X2(S_MUL * m1) - X2(s1_)) < 1e-9, f"schéma {noms[3]} : {m1} sauts jusqu'à −35")
ecrit(f"\\fill[otRed] ({f2(X2(S_MUL))},0.900)", figs[noms[3]], f"schéma {noms[3]} : point en −7")
ok(nb(r"\{\$6\$\}", figs[noms[3]]) == dv, f"schéma {noms[3]} : {dv} barres de 6")
# Ex2 : étapes de résolution
for q in range(4):
    code = figs[noms[6 + q]]
    for g, d in FIG.EX2[q]:
        ecrit(f"{{${g}$}}", code, f"schéma {noms[6 + q]} : membre {g}")
        ecrit(f"{{${d}$}}", code, f"schéma {noms[6 + q]} : membre {d}")
    ok(nb(r"\$\\downarrow\$", code) == len(FIG.EX2[q]) - 1, f"schéma {noms[6 + q]} : une opération entre deux lignes")
    ok(FIG.EX2[q][-1] == ("x", str(SOL2[q])), f"schéma {noms[6 + q]} : dernière ligne x = {SOL2[q]}")
# Ex3 : barres, rectangle, tarifs, entiers
ok(nb(r"fill=otNavy!15", figs[noms[11]]) == 1 and nb(r"fill=otOrange!18", figs[noms[11]]) == k3, f"schéma {noms[11]} : 1 barre et {k3} barres")
ecrit(f"(0.900,0.600) rectangle ({f2(0.9 + float(LONG) * 0.36)},{f2(0.6 + float(LARG) * 0.36)})", figs[noms[12]], f"schéma {noms[12]} : 12 cm sur 7 cm à l'échelle")
for n_pl in (8, 10, 12):
    for prix in (pa * n_pl, pb + pc * n_pl):
        ok(nb(rf"rectangle \([\d.]+,{f2(prix * 0.028)}\)", figs[noms[13]]) >= 1 and f"{{${prix}$}}" in figs[noms[13]], f"schéma {noms[13]} : barre de {prix} €")
X3 = lambda v: 0.55 + (v - (N1 - 2)) * 1.05  # noqa: E731
for j in range(3):
    ecrit(f"({f2(X3(N1 + j))},0.800) circle (0.1)", figs[noms[14]], f"schéma {noms[14]} : point {N1 + j}")
# Ex4 : triangles et carrés à l'échelle
for i, (v, s_) in ((16, (FIG.EX4_TEST, 0.5)), (18, (EGAL, 0.26)), (19, (DOUBLE, 0.62))):
    ct_, cc_ = ta * v + tb, ca * v + cb
    ok(re.search(rf"-- \({f2(float(re.search(r'\(([\d.]+),0.550\) --', figs[noms[i]]).group(1)) + float(ct_) * s_)},0.550\)", figs[noms[i]]) is not None,
       f"schéma {noms[i]} : côté du triangle {ct_} à l'échelle")
    ok(re.search(rf"\(([\d.]+),0.550\) rectangle \(([\d.]+),{f2(0.55 + float(cc_) * s_)}\)", figs[noms[i]]) is not None,
       f"schéma {noms[i]} : côté du carré {cc_} à l'échelle")
ok(nb(r"fill=otNavy!15", figs[noms[17]]) == 3 + 4 and nb(r"fill=otOrange!22", figs[noms[17]]) == 3 and nb(r"pattern=north east lines", figs[noms[17]]) == 4,
   f"schéma {noms[17]} : 3 côtés x + 2 et 4 côtés x − 1")

# ce que les schémas écrivent, et relations recalculées comme celles de la page
for nom_, frag in {
        noms[1]: ["$3 \\times (-2) + 5 = -1$", "$(-2) + 1 = -1$", "$3 \\times 4 + 5 = 17$", "$4 + 1 = 5$", "$17 \\neq 5$"],
        noms[2]: ["$+7$", "$-5$", "$x = 3 - 7 = -4$", "$x = -2 + 5 = 3$"],
        noms[3]: ["$x = -35 \\div 5 = -7$", "$x = 3 \\times 6 = 18$"],
        noms[4]: ["$3x = 12$", "$x = 4$"],
        noms[11]: ["$x + 3x = 32$", "$4x = 32$", "$x = 8$", "Léa ${24}$ ans".replace("{24}", "24")],
        noms[12]: ["$x + 5 = 12$ cm", "$x = 7$ cm", "$P = 2 \\times (7 + 12) = 38$ cm", "$4x = 28$"],
        noms[13]: ["$9x = 30 + 6x$", "$3x = 30$", "$x = 10$", "$90$ €"],
        noms[14]: ["$3n + 3 = 84$", "$3n = 81$", "$n = 27$", "$27 + 28 + 29 = 84$"],
        noms[16]: ["$P = 3 \\times 7 = 21$ cm", "$P = 4 \\times 4 = 16$ cm", "$21 \\neq 16$"],
        noms[17]: ["$= 3x + 6$", "$= 4x - 4$", "$P_T = 3(x + 2) = 3x + 6$", "$P_C = 4(x - 1) = 4x - 4$"],
        noms[18]: ["$P = 3 \\times 12 = 36$ cm", "$P = 4 \\times 9 = 36$ cm", "$3x + 6 = 4x - 4$"],
        noms[19]: ["$P_T = 14{,}4$ cm", "$P_C = 7{,}2$ cm", "$3x + 6 = 8x - 8$", "$x = 2{,}8$", "$14{,}4 = 2 \\times 7{,}2$"]}.items():
    for x__ in frag:
        ecrit(x__, figs[nom_], f"schéma {nom_}")
QUESTION_DE = {1: (1, 1), 2: (1, 2), 3: (1, 3), 4: (1, 4), 6: (2, 1), 7: (2, 2), 8: (2, 3), 9: (2, 4),
               11: (3, 1), 12: (3, 2), 13: (3, 3), 14: (3, 4), 16: (4, 1), 17: (4, 2), 18: (4, 3), 19: (4, 4)}
avant_figs = nb_numeriques + nb_equations + nb_identites
for i, (k, q) in QUESTION_DE.items():
    avant = nb_numeriques + nb_equations + nb_identites
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[noms[i]])), BONNES[(k, q)], f"schéma {noms[i]}", blocs=False)
    ok(nb_numeriques + nb_equations + nb_identites > avant, f"schéma {noms[i]} : aucune relation recalculée")
ok(nb_numeriques + nb_equations + nb_identites - avant_figs >= 50, "trop peu de relations recalculées dans les schémas")

# les schémas des énoncés ne donnent pas la réponse
ENONCES = {noms[0]: ["$4$", "x =", "12"],
           noms[5]: ["x = 4", "x = -3", "x = 7", "x = -1", "solution"],
           noms[10]: ["$8$", "$24$", "$7$", "$12$", "$10$", "$27$", "$90$", "x ="],
           noms[15]: ["$5$", "$10$", "36", "2{,}8", "21", "16", "x ="]}
for nom_, interdits in ENONCES.items():
    aff = textes_affiches(figs[nom_])
    ok(len(aff) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x__ in interdits:
        ok(x__ not in aff, f"le schéma de l'énoncé {nom_} donne « {x__} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
for x__ in ("$32$ ans", "$P = 38$ cm", "$x + 5$", "$9$ € la place", "$30$ €", "$6$ € la place", "$84$"):
    ecrit(x__, textes_affiches(figs[noms[10]]), "données du schéma de l'Ex3")
for x__ in ("$x + 2$", "$x - 1$", "$x > 1$"):
    ecrit(x__, textes_affiches(figs[noms[15]]), "données du schéma de l'Ex4")

# textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        noms[0]: ["trois boîtes", "deux masses de 1 kg", "14 kg"], noms[1]: ["x = −2", "−1", "x = 4", "17 et 5"],
        noms[2]: ["avance de 7 depuis −4", "arriver à 3", "recule de 5 depuis 3", "arriver à −2"], noms[3]: ["−35", "−7", "x = 18"],
        noms[4]: ["12 kg", "4 kg"], noms[6]: ["7x − 4 = 3x + 12", "x = 4"], noms[7]: ["5 − 2x = 11", "x = −3"],
        noms[8]: ["3(x − 2) = x + 8", "x = 7"], noms[9]: ["2(3x + 1) − (x − 4) = 4x + 5", "x = −1"], noms[10]: ["38 cm"],
        noms[11]: ["32 ans"], noms[12]: ["7 cm", "12 cm", "2 × (7 + 12) = 38 cm"], noms[13]: ["8, 10 et 12 places", "90 €", "10 places"],
        noms[14]: ["n = 27", "n + 1 = 28", "n + 2 = 29"], noms[15]: ["x + 2", "x − 1"], noms[16]: ["x = 5", "7 cm", "21 cm", "4 cm", "16 cm"],
        noms[17]: ["3x + 6", "4x − 4"], noms[18]: ["x = 10", "12 cm", "9 cm", "36 cm"], noms[19]: ["x = 2,8", "4,8 cm", "14,4 cm", "1,8 cm", "7,2 cm"]}.items():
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
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs_info}, f"images en trop : {pngs - {f['nom'] for f in figs_info}}")
for k in range(1, NB_EXOS + 1):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l'énoncé")
    for q in range(1, 5):
        ok(re.search(r"\[IMAGE_\d+\]", question(k, q)) is not None, f"Ex{k} Q{q} : pas de schéma dans la correction")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok("brevet" not in TEXTE.lower(), "jamais « brevet » avant la 3e")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == NB_EXOS, f"{NB_EXOS} exercices")
ok(re.search(rf"## Exercice {NB_EXOS} : .*\{{Collège\}}\n\n\*[^*]*· Synthèse ·", CORPS) is not None, "le dernier exercice doit être la synthèse")
ok(CORPS.count("Synthèse") == 2, "« Synthèse » : niveau de l'exercice et tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([n.strip() for _, n in niveaux] == ["Facile", "Moyen", "Moyen", "Synthèse"], "tableau des exercices")
for k, th_ in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : {re.escape(th_.strip())} \{{Collège\}}$", CORPS, re.M) is not None, f"Ex{k} : thème du tableau ≠ titre")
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
cl4 = (FRONT / "contenu" / "exercices-corriges" / "calcul-litteral-4e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/equations-4e"' in cl4 and "(/ressources-gratuites/exercices-corriges/equations-4e/)" in cl4, "lien retour depuis calcul-litteral-4e")
eqi = (FRONT / "contenu" / "formulaires" / "equations-inequations" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/equations-4e"' in eqi, "lien retour depuis le formulaire des équations")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("'" not in json.dumps(INFO["figures"], ensure_ascii=False), "apostrophes typographiques (textes des images)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"][0] == "4e/equations-et-resolution-de-problemes", "chapitre principal en premier (redirection de l'ancienne page)")
ok(INFO["section"] == "4e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 6, "classe, niveau et ordre")
ok(b"\r\n" not in (ICI / "formulaire.md").read_bytes() and b"\r\n" not in (ICI / "figures" / "figures.py").read_bytes(), "fins de ligne LF")
for fichier in (ICI / "formulaire.md", ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
for m in re.finditer(r"\$([^$]+)\$", CORPS):
    ok(not re.search(r"(?<![\\A-Za-z])(imes|div|frac|dfrac|neq|times)\b", m.group(1).replace("\\times", "").replace("\\div", "")
                     .replace("\\dfrac", "").replace("\\frac", "").replace("\\neq", "")), f"commande LaTeX sans antislash : {m.group(1)[:40]}")

print(f"{controles} contrôles ({nq} questions, {nb_numeriques} relations numériques dont {nb_differents} « ≠ », {nb_equations} équations résolues "
      f"dont {nb_fausses} fausses (erreurs fréquentes), {nb_identites} développements), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
