# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de puissances : 4e ».

    python -X utf8 contenu/exercices-corriges/puissances-4e/verifier.py

1. Recalcule par le calcul formel (sympy, valeurs exactes) chaque relation
   écrite dans la page : puissances (^), fractions, écritures décimales, et les
   nombres nommés (E, F, A…, t, n, N, C) remplacés par leur valeur dans
   l'exercice ou la question où ils sont écrits. Chaque égalité, chaque « ≠ »,
   chaque inégalité et chaque arrondi est contrôlé ; les trois égalités du
   « vrai ou faux » sont comparées à la réponse annoncée.
2. Refait chaque réponse de façon indépendante (fractions exactes) : écritures
   scientifiques retrouvées par recherche de l'exposant, rangs parcourus par
   la virgule, conversions d'octets, division euclidienne des secondes.
3. Contrôle les schémas : 81 carreaux et cube de 5 × 5 × 5, chiffres du
   tableau de numération, zéros et facteurs dessinés, barres et axe
   logarithmique à l'échelle, Terre et Lune à l'échelle, sauts de la virgule,
   cadran, textes écrits ; ceux des énoncés ne donnent pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont la synthèse en dernier, pas d'outil,
   jamais « brevet » en 4e).
"""
import importlib.util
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


def scientifique(x):
    """(a, n) avec x = a × 10^n et 1 ≤ a < 10, en fractions exactes (recherche de n, sans logarithme)."""
    x = F(x)
    if x <= 0:
        raise ValueError(f"écriture scientifique d'un nombre non positif : {x}")
    n = 0
    while x / F(10) ** n >= 10:
        n += 1
    while x / F(10) ** n < 1:
        n -= 1
    return x / F(10) ** n, n


def fr(x):
    """Écriture française LaTeX d'un nombre décimal exact : 384\\,000 ; 0{,}000\\,008 ; 1{,}28."""
    x = F(x)
    signe = "-" if x < 0 else ""
    x = abs(x)
    d = 0
    while (x * 10 ** d).denominator != 1:
        d += 1
        if d > 15:
            raise ValueError(f"écriture décimale infinie : {x}")
    ent, dec = divmod(int(x * 10 ** d), 10 ** d)
    s = str(ent)
    g = []
    while s:
        g.insert(0, s[-3:])
        s = s[:-3]
    out = "\\,".join(g)
    if d:
        ds = str(dec).rjust(d, "0")
        out += "{,}" + "\\,".join(ds[i:i + 3] for i in range(0, d, 3))
    return signe + out


# ---------------------------------------------------------------- 2. Réponses refaites indépendamment
P = F(10)
# Ex1
(b1, e1), (b2, e2), (b3, e3) = FIG.EX1_A, FIG.EX1_B, FIG.EX1_C
ok((b1, e1, b2, e2, b3, e3) == (3, 4, 5, 3, -2, 6), "Ex1 : données 3^4, 5^3, (-2)^6")
V3_4, V5_3 = b1 ** e1, b2 ** e2
ok(V3_4 == 81 == 9 * 9 and V5_3 == 125 == 25 * 5 and V3_4 != b1 * e1 == 12 and V5_3 != b2 * e2, "Ex1 Q1 : 81 et 125, erreurs 12 et 15")
M2_6, M2_6s, M3_3 = b3 ** e3, -(abs(b3) ** e3), (-3) ** 3
ok(M2_6 == 64 and M2_6s == -64 and M3_3 == -27 and ((-2) * (-2)) ** 3 == 64, "Ex1 Q2 : 64, -64, -27")
E1, F1 = 5 + 2 * 3 ** 2, (5 + 2) * 3 ** 2
ok(E1 == 23 and F1 == 63 and (5 + 2) * 9 == 63 != E1 and 2 * 3 ** 2 != (2 * 3) ** 2, "Ex1 Q3 : E = 23, F = 63")
ok(P ** 7 == 10_000_000 and P ** -5 == F(1, 100_000) and F(2) ** -3 == F(1, 8) == F("0.125"), "Ex1 Q4 : 10^7, 10^-5, 2^-3")
# Ex2
A2, B2, C2, D2, E2 = P ** 4 * P ** 6, P ** 9 / P ** 3, P ** 2 * P ** -5, (P ** 3) ** 4, P ** 3 / P ** 8
ok((A2, B2, C2, D2, E2) == (P ** 10, P ** 6, P ** -3, P ** 12, P ** -5), "Ex2 Q1-Q2 : 10^10, 10^6, 10^-3, 10^12, 10^-5")
ok(A2 != P ** 24 and B2 != P ** 3 and D2 != P ** 7 and E2 != P ** 5, "Ex2 Q1-Q2 : erreurs fréquentes")
ok(2 ** 3 * 2 ** 4 == 2 ** 7 == 128 and F(7 ** 8, 7 ** 5) == 7 ** 3 == 343 and (5 ** 2) ** 3 == 5 ** 6 and 2 ** 7 != 4 ** 7, "Ex2 Q3")
VF = [("2^{3} + 2^{4} = 2^{7}", 2 ** 3 + 2 ** 4 == 2 ** 7), ("3^{2} \\times 3^{3} = 3^{5}", 3 ** 2 * 3 ** 3 == 3 ** 5),
      ("(2 \\times 5)^{3} = 2^{3} \\times 5^{3}", (2 * 5) ** 3 == 2 ** 3 * 5 ** 3)]
ok([v for _, v in VF] == [False, True, True], "Ex2 Q4 : faux, vrai, vrai")
# Ex3
LUNE, GLOB, LUM = FIG.EX3_LUNE, FIG.EX3_GLOBULE, FIG.EX3_C
SCI_LUNE, SCI_GLOB = scientifique(LUNE), scientifique(GLOB)
ok(SCI_LUNE == (F("3.84"), 5) and SCI_GLOB == (8, -6), f"Ex3 Q1 : {SCI_LUNE}, {SCI_GLOB}")
ok(F("3.84") * P ** 3 != LUNE and 384 * P ** 3 == LUNE and not (1 <= 384 < 10), "Ex3 Q1 : erreurs fréquentes")
ok(F("2.5") * P ** 4 == 25_000 and F("9.1") * P ** -3 == F("0.0091") and scientifique(47 * P ** 3) == (F("4.7"), 4), "Ex3 Q2")
ok(F("2.5") * P ** 4 != 250_000 and F("4.7") * P ** 2 != 47 * P ** 3, "Ex3 Q2 : erreurs fréquentes")
T3 = F(LUNE, LUM)
ok(T3 == F("1.28") and LUM == 3 * P ** 5 and arrondi(F(LUM, LUNE), 2) == F("0.78"), "Ex3 Q3 : 1,28 s, erreur 0,78")
N3 = F(1, 100) / GLOB
ok(N3 == 1250 and 1 / GLOB == 125_000 == 100 * N3, "Ex3 Q4 : 1 250, erreur 125 000")
ok((FIG.EX3_D_TERRE, FIG.EX3_D_LUNE) == (12742, 3474), "Ex3 : diamètres de la Terre et de la Lune")
# Ex4
GO, MO, TO = P ** 9, P ** 6, P ** 12
C4 = FIG.EX4_TEL * GO
ok(scientifique(C4) == (F("1.28"), 11) and P ** 11 < C4 < P ** 12, "Ex4 Q1 : 1,28 × 10^11")
N4 = C4 / (FIG.EX4_PHOTO * MO)
ok(N4 == 32_000 and scientifique(N4) == (F("3.2"), 4) and F(FIG.EX4_TEL, FIG.EX4_PHOTO) == 32, "Ex4 Q2 : 32 000, erreur 32")
T4 = C4 / (FIG.EX4_DEBIT * MO)
ok(T4 == 3200 and divmod(int(T4), 60) == (53, 20) and arrondi(T4 / 60, 2) == F("53.33"), "Ex4 Q3 : 3 200 s = 53 min 20 s")
Q4 = FIG.EX4_DISQUE * TO / C4
RESTE = FIG.EX4_DISQUE * TO / GO - math.floor(Q4) * FIG.EX4_TEL
ok(Q4 == F("15.625") and math.floor(Q4) == 15 and RESTE == 80 and 16 * FIG.EX4_TEL * GO > FIG.EX4_DISQUE * TO, "Ex4 Q4 : 15 sauvegardes, 80 Go")

# ---------------------------------------------------------------- 1. Relations (sympy)
W = sp.Rational


def R(x):
    x = F(x)
    return W(x.numerator, x.denominator)


CTX_EX = {
    1: {"E": E1, "F": F1},
    2: {"A": A2, "B": B2, "C": C2, "D": D2, "E": E2},
    3: {"d": LUNE, "v": LUM, "t": T3, "n": N3},
    4: {"C": C4, "N": N4, "t": T4},
}
CTX_Q = {}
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
    """Fragment LaTeX → valeur exacte (nombres nommés remplacés par leur valeur), ou None."""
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
        e = commande(e, r"\^", 1, "**({0})")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or "^" in e or re.search(r"[A-Za-z]", re.sub(r"nom\d+", "", e)):
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    try:
        return parse_expr(e, local_dict={f"nom{i}": R(ctx[k]) for i, k in enumerate(cles)}, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


OPS = r"(=|<|>|\\approx|\\neq)"
nb_relations = nb_differents = nb_noms = nb_arrondis = nb_puissances = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (5{,}97 → 2 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*-?\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


def relations_seg(seg, ctx, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_differents, nb_noms, nb_arrondis, nb_puissances
    n = 0
    morceaux = re.split(OPS, seg)
    textes = morceaux[0::2]
    valeurs = [sympy_de(t, ctx) for t in textes]
    for i, op in enumerate(morceaux[1::2]):
        a, b = valeurs[i], valeurs[i + 1]
        if a is None or b is None:
            continue
        n += 1
        nb_relations += 1
        if "^" in textes[i] + textes[i + 1]:
            nb_puissances += 1
        if re.search(r"(?<![A-Za-z\\])[A-Fntvd](?![A-Za-z])|(?<![A-Za-z\\])N(?![A-Za-z])", textes[i] + textes[i + 1]):
            nb_noms += 1
        quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
        if op == "=":
            ok(a == b, f"égalité fausse, {quoi} ({a} ≠ {b})")
        elif op == r"\neq":
            nb_differents += 1
            ok(a != b, f"« ≠ » faux, {quoi}")
        elif op == r"\approx":
            d = decimales(textes[i + 1])
            ok(d is not None, f"valeur approchée sans nombre arrondi à droite, {quoi}")
            if d is not None:
                nb_arrondis += 1
                ok(a != b and b.is_Rational and arrondi(F(int(a.p), int(a.q)), d) == F(int(b.p), int(b.q)), f"arrondi faux, {quoi} ({float(a):.5f})")
        else:
            ok({"<": a < b, ">": a > b}[op], f"inégalité fausse, {quoi}")
    return n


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
        n = sum(relations_seg(ligne, ctx, ou) for ligne in lignes_bloc(b))
        if blocs:
            ok(n > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, ctx, ou)


def ctx_de(k, q=None):
    return {**CTX_EX[k], **CTX_Q.get((k, q), {})}


# le « vrai ou faux » de l'exercice 2 : chaque égalité proposée est comparée à la réponse annoncée
ligne_vf = re.search(r"^4\. Les égalités suivantes.*$", enonce(2), re.M)
ok(ligne_vf is not None, "Ex2 : question 4 (vrai ou faux) introuvable")
for expr, vraie in VF:
    ok(f"${expr}$" in ligne_vf.group(0), f"Ex2 Q4 : égalité « {expr} » absente de l'énoncé")
    g, d = expr.split(" = ")
    a, b = sympy_de(g, {}), sympy_de(d, {})
    ok(a is not None and b is not None and (a == b) == vraie, f"Ex2 Q4 : « {expr} » devrait être {'vraie' if vraie else 'fausse'}")
lettres = re.findall(r"\*\*(vraie|fausse)\*\*", resultat(2, 4))
ok(lettres == ["vraie" if v else "fausse" for _, v in VF], f"Ex2 Q4 : réponses annoncées {lettres}")

for k in range(1, NB_EXOS + 1):
    texte_enonce = enonce(k).replace(ligne_vf.group(0), "") if k == 2 else enonce(k)
    relations(texte_enonce, ctx_de(k), f"Ex{k} énoncé")
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        relations(question(k, q), ctx_de(k, q), f"Ex{k} Q{q}")
ok(nb_relations >= 120, f"seulement {nb_relations} relations recalculées dans la page")
ok(nb_puissances >= 70, f"seulement {nb_puissances} relations avec des puissances")
ok(nb_noms >= 20, f"seulement {nb_noms} relations avec un nombre nommé")
ok(nb_differents >= 20, f"seulement {nb_differents} « ≠ » contrôlés (erreurs fréquentes)")
ok(nb_arrondis >= 3, f"seulement {nb_arrondis} arrondis contrôlés")
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():
        ok(decimales(m.group(1).split("\n")[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        e_ = erreur(k, q)
        ok("\\neq" in e_ or "\\approx" in e_ or ">" in e_, f"Ex{k} Q{q} : erreur fréquente sans calcul contrôlé")

# Données des énoncés
for frag in (f"${b1}^{{{e1}}}$ et ${b2}^{{{e2}}}$", f"$({b3})^{{{e3}}}$, $-{abs(b3)}^{{{e3}}}$ et $(-3)^{{3}}$",
             "$E = 5 + 2 \\times 3^{2}$", "$F = (5 + 2) \\times 3^{2}$", "$10^{7}$, de $10^{-5}$ et de $2^{-3}$"):
    ecrit(frag, enonce(1), "Ex1 : données")
for frag in ("$A = 10^{4} \\times 10^{6}$", "$B = \\dfrac{10^{9}}{10^{3}}$", "$C = 10^{2} \\times 10^{-5}$", "$D = (10^{3})^{4}$",
             "$E = \\dfrac{10^{3}}{10^{8}}$", "$2^{3} \\times 2^{4}$, $\\dfrac{7^{8}}{7^{5}}$ et $(5^{2})^{3}$"):
    ecrit(frag, enonce(2), "Ex2 : données")
for frag in (f"${fr(LUNE)}$ km", f"${fr(GLOB)}$ m", f"${fr(LUM)}$ km en une seconde", "$2{,}5 \\times 10^{4}$", "$9{,}1 \\times 10^{-3}$",
             "$47 \\times 10^{3}$", "sur $1$ cm"):
    ecrit(frag, enonce(3), "Ex3 : données")
for frag in (f"${FIG.EX4_TEL}$ Go", f"${FIG.EX4_PHOTO}$ Mo", f"${FIG.EX4_DISQUE}$ To", f"${FIG.EX4_DEBIT}$ Mo par seconde",
             "$1$ Mo $= 10^{6}$ octets", "$1$ Go $= 10^{9}$ octets", "$1$ To $= 10^{12}$ octets"):
    ecrit(frag, enonce(4), "Ex4 : données")

# rangs parcourus par la virgule, annoncés dans les corrections
ecrit(f"recule de ${SCI_LUNE[1]}$ rangs", question(3, 1), "Ex3 Q1 : rangs de 384 000")
ecrit(f"avance de ${-SCI_GLOB[1]}$ rangs", question(3, 1), "Ex3 Q1 : rangs de 0,000 008")
ecrit("la virgule avance de $4$ rangs", question(3, 2), "Ex3 Q2 : rangs de 2,5 × 10^4")
ecrit("elle recule de $3$ rangs", question(3, 2), "Ex3 Q2 : rangs de 9,1 × 10^-3")
ecrit("$0{,}32$ n’est pas compris entre $1$ et $10$", question(4, 2), "Ex4 Q2 : 0,32 n'est pas une écriture scientifique")
ok(not (1 <= F("0.32") < 10) and not (1 <= 47 < 10), "Ex3 Q2 / Ex4 Q2 : premiers facteurs hors de [1 ; 10[")
ecrit("Le nombre de facteurs négatifs, $6$, est pair", question(1, 2), "Ex1 Q2 : parité")
ok(e3 % 2 == 0 and 3 % 2 == 1, "Ex1 Q2 : 6 facteurs (pair), 3 facteurs (impair)")
ecrit("il en reste $8 - 5 = 3$", question(2, 3), "Ex2 Q3")

# Résultats écrits
ecrit("$3^{4} = 81$ et $5^{3} = 125$", resultat(1, 1), "Ex1 Q1")
ecrit("$(-2)^{6} = 64$, $-2^{6} = -64$ et $(-3)^{3} = -27$", resultat(1, 2), "Ex1 Q2")
ecrit("$E = 23$ et $F = 63$", resultat(1, 3), "Ex1 Q3")
ecrit("$2^{-3} = 0{,}125$", resultat(1, 4), "Ex1 Q4")
ecrit("$A = 10^{10}$, $B = 10^{6}$ et $C = 10^{-3}$", resultat(2, 1), "Ex2 Q1")
ecrit("$D = 10^{12}$ et $E = 10^{-5}$", resultat(2, 2), "Ex2 Q2")
ecrit("$(5^{2})^{3} = 5^{6}$", resultat(2, 3), "Ex2 Q3")
ecrit(f"${fr(LUNE)} = {fr(SCI_LUNE[0])} \\times 10^{{{SCI_LUNE[1]}}}$", resultat(3, 1), "Ex3 Q1")
ecrit(f"${fr(GLOB)} = {fr(SCI_GLOB[0])} \\times 10^{{{SCI_GLOB[1]}}}$", resultat(3, 1), "Ex3 Q1")
ecrit("$47 \\times 10^{3} = 4{,}7 \\times 10^{4}$", resultat(3, 2), "Ex3 Q2")
ecrit(f"environ ${fr(T3)}$ seconde", resultat(3, 3), "Ex3 Q3")
ecrit(f"environ ${fr(N3)}$ globules", resultat(3, 4), "Ex3 Q4")
ecrit("$C = 1{,}28 \\times 10^{11}$ octets", resultat(4, 1), "Ex4 Q1")
ecrit(f"${fr(N4)}$ photos", resultat(4, 2), "Ex4 Q2")
ecrit(f"${fr(T4)}$ s, c’est-à-dire $53$ min $20$ s", resultat(4, 3), "Ex4 Q3")
ecrit(f"${math.floor(Q4)}$ sauvegardes complètes, et il reste alors ${RESTE}$ Go", resultat(4, 4), "Ex4 Q4")

# FAQ (exemples différents de ceux des exercices et des pages liées)
faq = " ".join(r for _, r in INFO["faq"])
ok(6 ** 3 == 216 and 6 * 3 == 18, "FAQ 1")
ecrit("6³ = 6 × 6 × 6 = 216", faq, "FAQ 1")
ok((-4) ** 2 == 16 and -(4 ** 2) == -16, "FAQ 2")
ecrit("(−4)² = (−4) × (−4) = 16", faq, "FAQ 2")
ecrit("−4² = −(4 × 4) = −16", faq, "FAQ 2")
ok(F(5) ** -2 == F(1, 25) == F("0.04"), "FAQ 3")
ecrit("5⁻² = 1/5² = 1/25 = 0,04", faq, "FAQ 3")
ok(P ** 5 * P ** 3 == P ** 8 and P ** -4 / P ** 2 == P ** -6 and (P ** 2) ** 5 == P ** 10, "FAQ 4")
for x_ in ("10⁵ × 10³ = 10⁸", "10⁻⁴ ÷ 10² = 10⁻⁶", "(10²)⁵ = 10¹⁰"):
    ecrit(x_, faq, "FAQ 4")
ok(scientifique(52_000) == (F("5.2"), 4) and scientifique(F("0.0007")) == (7, -4), "FAQ 5")
ecrit("52 000 = 5,2 × 10⁴", faq, "FAQ 5")
ecrit("0,000 7 = 7 × 10⁻⁴", faq, "FAQ 5")
ok(F(9 ** 2, 9 ** 2) == 9 ** 0 == 1 and 10 ** 0 == 1, "FAQ 6")
ecrit("9²/9² = 9²⁻² = 9⁰", faq, "FAQ 6")
for x_ in ("6^{3}", "216", "(-4)^{2}", "4^{2}", "5^{-2}", "{1}{25}", "0{,}04", "10^{5} \\times 10^{3}", "10^{-4}", "(10^{2})^{5}",
           "52\\,000", "0{,}000\\,7", "9^{0}", "9^{2}"):
    ok(x_ not in CORPS, f"la FAQ reprend un calcul des exercices : {x_}")
for page in ("tables/puissances-de-10-prefixes", "formulaires/identites-remarquables-puissances", "methodes/priorites-de-calcul"):
    autre = (FRONT / "contenu" / page / "formulaire.md").read_text(encoding="utf-8")
    for x_ in ("216", "(−4)²", "(-4)^{2}", "5⁻²", "5^{-2}", "52 000", "52\\,000", "0,000 7", "0{,}000\\,7", "9⁰", "9^{0}",
               "384\\,000", "384 000", "0{,}000\\,008", "0,000 008", "1{,}28", "1,28", "2{,}5 \\times 10^{4}", "9{,}1", "47 \\times 10",
               "{10^{9}}{10^{3}}", "(10^{3})^{4}", "{7^{8}}{7^{5}}", "2^{3} \\times 2^{4}", "(-2)^{6}", "(-3)^{3}", "globule", "128 Go"):
        ok(x_ not in autre, f"exemple déjà présent dans {page} : {x_}")
relatifs = (FRONT / "contenu" / "exercices-corriges" / "nombres-relatifs-4e" / "formulaire.md").read_text(encoding="utf-8")
for x_ in ("(-2)^{6}", "(-3)^{3}", "(−4)²", "-2^{6}"):
    ok(x_ not in relatifs, f"exemple déjà présent dans nombres-relatifs-4e : {x_}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
noms = [f["nom"] for f in INFO["figures"]]


def nb(motif, code):
    return len(re.findall(motif, code))


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


# Ex1 : carreaux, cube, facteurs (−2), tableau de numération
ok(nb(r"\\filldraw\[fill=otNavy!22, draw=otNavy", figs[noms[1]]) == V3_4, f"schéma {noms[1]} : {V3_4} carreaux")
ok(nb(r"\\draw\[otGreenDark, line width=0.45pt\]", figs[noms[1]]) == 3 * (b2 + 1), f"schéma {noms[1]} : cube quadrillé {b2} × {b2} × {b2}")
# une seule formule : 6 facteurs (−2), 3 accolades de deux facteurs, chacune marquée +4 = (−2) × (−2)
paires_ = re.findall(r"\\underbrace\{\\color\{otInk\}([^{}]*)\}_\{\\textstyle \+4\}", figs[noms[2]])
ok(len(paires_) == e3 // 2 and all(p_.count("(-2)") == 2 for p_ in paires_) and (-2) * (-2) == 4, f"schéma {noms[2]} : 6 facteurs, 3 paires")
# énoncé : crochet de (−2)^6 mesuré sur « (−2) », celui de −2^6 sur le seul « 2 » (entre « − » et « −2 »)
ok(re.search(r"\(fin2\) at \(3\.400,1\.600\) \{\$\\phantom\{\(-2\)\}\$\}", figs[noms[0]]) is not None
   and re.search(r"\(deb0\) at \(3\.400,0\.300\) \{\$\\phantom\{-\}\$\}", figs[noms[0]]) is not None
   and re.search(r"\(fin0\) at \(3\.400,0\.300\) \{\$\\phantom\{-2\}\$\}", figs[noms[0]]) is not None
   and "{$(-2)^{6}$}" in figs[noms[0]] and "{$-2^{6}$}" in figs[noms[0]], f"schéma {noms[0]} : crochets sous (−2) et sous 2")
ok(len(FIG.LIGNE_10P7) == len(FIG.LIGNE_10M5) == 13, "tableau de numération : 13 colonnes")
val7 = sum(d * P ** (7 - i) for i, d in enumerate(FIG.LIGNE_10P7) if d is not None)
val5 = sum(d * P ** (7 - i) for i, d in enumerate(FIG.LIGNE_10M5) if d is not None)
ok(val7 == P ** 7 and val5 == P ** -5, f"schéma {noms[4]} : lignes du tableau {val7}, {val5}")
ok(FIG.LIGNE_10M5.index(0) == 7 and all(d is None for d in FIG.LIGNE_10P7[8:]), f"schéma {noms[4]} : unités et décimales à leur place")
chiffres_tab = nb(r"font=\\fontsize\{12\}\{14\}\\selectfont, inner sep=1.3pt\] at", figs[noms[4]])
ok(chiffres_tab == sum(d is not None for d in FIG.LIGNE_10P7 + FIG.LIGNE_10M5), f"schéma {noms[4]} : {chiffres_tab} chiffres écrits")
for c_ in ("$10^{7}$", "$1$", "$10^{-1}$", "$10^{-5}$"):
    ecrit("{" + c_ + "}", figs[noms[4]], f"schéma {noms[4]} : colonne {c_}")

# Ex2 : zéros et facteurs dessinés
ok(nb(r"fill=otNavy!15, draw=otNavy", figs[noms[6]]) == 4 + 4 and nb(r"fill=otOrange!15, draw=otOrange", figs[noms[6]]) == 6 + 6,
   f"schéma {noms[6]} : 4 + 6 zéros, puis 10 zéros")
ok(nb(r"\{\$0\$\}", figs[noms[6]]) == 4 + 6 + 10 and nb(r"\{\$1\$\}", figs[noms[6]]) == 3, f"schéma {noms[6]} : chiffres de 10 000, 1 000 000 et 10^10")
ok(nb(r"fill=otNavy!15", figs[noms[7]]) == 6 and nb(r"fill=otOrange!15", figs[noms[7]]) == 6 and nb(r"\{\$0\$\}", figs[noms[7]]) == 3 * 4,
   f"schéma {noms[7]} : 4 groupes de 3 zéros")
ok(nb(r"fill=otNavy!15", figs[noms[8]]) == 3 and nb(r"fill=otOrange!15", figs[noms[8]]) == 4, f"schéma {noms[8]} : 3 puis 4 facteurs égaux à 2")
ok(nb(r"fill=otGreenDark!15", figs[noms[8]]) == 8 + 5 and nb(r"\\draw\[otRed, line width=1.1pt\]", figs[noms[8]]) == 5 + 5,
   f"schéma {noms[8]} : 8 et 5 facteurs 7, dont 5 + 5 barrés")
larg = [float(m.group(1)) - 0.3 for m in re.finditer(r"\\filldraw\[fill=ot(?:Orange|Navy)!45[^\]]*\] \(0.3,[\d.]+\) rectangle \(([\d.]+),", figs[noms[9]])]
ok(len(larg) == 2 and abs(larg[0] - 24 / 20) < 2e-3 and abs(larg[1] - 128 / 20) < 2e-3, f"schéma {noms[9]} : barres de 24 et 128 à l'échelle {larg}")

# Ex3 : Terre et Lune à l'échelle, sauts de la virgule, globules
for i in (10, 13):
    rT = float(re.search(r"\\fill\[otNavy\] \([\d.]+,[\d.]+\) circle \(([\d.]+)\)", figs[noms[i]]).group(1))
    rL = float(re.search(r"\\fill\[otMuted\] \([\d.]+,[\d.]+\) circle \(([\d.]+)\)", figs[noms[i]]).group(1))
    xs = [float(x) for x in re.findall(r"\\fill\[ot(?:Navy|Muted)\] \(([\d.]+),[\d.]+\) circle \(0\.", figs[noms[i]])]
    dist = xs[1] - xs[0]
    ok(abs(rT / dist - FIG.EX3_D_TERRE / 2 / LUNE) < 2e-4 and abs(rL / dist - FIG.EX3_D_LUNE / 2 / LUNE) < 2e-4,
       f"schéma {noms[i]} : Terre et Lune à l'échelle ({rT}, {rL}, {dist})")
ok(nb(r"\\draw\[otNavy, line width=0.8pt, -\{Stealth\[length=1.4mm\]\}\][^\n]*bend left=60", figs[noms[11]]) == SCI_LUNE[1]
   and nb(r"\\draw\[otRed, line width=0.8pt, -\{Stealth\[length=1.4mm\]\}\][^\n]*bend left=60", figs[noms[11]]) == -SCI_GLOB[1],
   f"schéma {noms[11]} : 5 et 6 sauts de la virgule")
ok(nb(r"\\draw\[otGreenDark, line width=0.8pt, -\{Stealth[^\n]*bend left=60", figs[noms[12]]) == 4
   and nb(r"\\draw\[otOrange!85!black, line width=0.8pt, -\{Stealth[^\n]*bend left=60", figs[noms[12]]) == 3, f"schéma {noms[12]} : 4 et 3 sauts")
for i, nombres in ((11, list("384000") + list("0000008")), (12, list("25000") + list("00091"))):
    vus = re.findall(r"\{\$(\d)\$\}", figs[noms[i]])
    ok(vus == nombres, f"schéma {noms[i]} : chiffres {''.join(vus)}")
ok(nb(r"\\fill\[otRed!70\]", figs[noms[14]]) == FIG.ZOOM_GLOBULES, f"schéma {noms[14]} : {FIG.ZOOM_GLOBULES} globules")
ecrit(f"({0.3 + FIG.ZOOM_GLOBULES * float(GLOB) * 100:.4f},2.5)", figs[noms[14]], f"schéma {noms[14]} : agrandissement de 12 × 8 µm")
ok(nb(r"\\fill\[otRed!70\] \([-\d.]+,[-\d.]+\) circle \(0.420\)", figs[noms[10]]) == 1, f"schéma {noms[10]} : un globule")

# Ex4 : axe logarithmique, cadran, barre du disque
for i, valeurs in ((16, [GO, C4]), (17, [FIG.EX4_PHOTO * MO, C4])):
    pts = [float(x) for x in re.findall(r"\\fill\[[^\]]+\] \(([\d.]+),[\d.]+\) circle \(2.6pt\)", figs[noms[i]])]
    ok(len(pts) == 2 and all(abs(p - (0.45 + (math.log10(v) - 6) * 1.3)) < 2e-3 for p, v in zip(pts, valeurs)), f"schéma {noms[i]} : points {pts}")
    ticks = [float(x) for x in re.findall(r"\\draw\[otInk, line width=0.8pt\] \(([\d.]+),[\d.]+\) --", figs[noms[i]])]
    ok(len(ticks) == 7 and all(abs(b - a - 1.3) < 2e-3 for a, b in zip(ticks, ticks[1:])), f"schéma {noms[i]} : 7 graduations régulières")
ok(FIG.LOG_X0 == 0.45 and FIG.LOG_PAS == 1.3 and FIG.LOG_E0 == 6, "axe logarithmique : origine et pas")
ok(C4 / GO == 128 and C4 / (FIG.EX4_PHOTO * MO) == 32_000, "flèches de l'axe : × 128 et × 32 000")
ecrit("$\\times 128$", figs[noms[16]], f"schéma {noms[16]}")
ecrit("$\\times 32\\,000$", figs[noms[17]], f"schéma {noms[17]}")
ang = 90 - 360 * T4 / 3600
ecrit(f"end angle={float(ang):.3f}", figs[noms[18]], f"schéma {noms[18]} : secteur de 53 min 20 s")
ok(nb(r"\\draw\[otInk, line width=0.8pt\]", figs[noms[18]]) == 12, f"schéma {noms[18]} : 12 graduations de 5 min")
blocs_ = [(float(a), float(b)) for a, b in re.findall(r"\\filldraw\[fill=otNavy!\d+, draw=otNavy, line width=0.4pt\] \(([\d.]+),2.0\) rectangle \(([\d.]+),2.6\)", figs[noms[19]])]
reste_ = re.search(r"draw=otOrange, line width=0.8pt\] \(([\d.]+),2.0\) rectangle \(([\d.]+),2.6\)", figs[noms[19]])
ok(len(blocs_) == 15 and all(abs(b - a - 128 / 250) < 2e-3 for a, b in blocs_) and reste_
   and abs(float(reste_.group(2)) - float(reste_.group(1)) - 80 / 250) < 2e-3 and abs(float(reste_.group(2)) - 0.3 - 2000 / 250) < 3e-3,
   f"schéma {noms[19]} : 15 blocs de 128 Go et 80 Go sur 2 000 Go")
ok(FIG.EX4_DISQUE * TO / GO == 2000, "2 To = 2 000 Go")

# ce que les schémas écrivent, et relations recalculées comme celles de la page
for nom_, frag in {
        noms[1]: ["$3^{4} = 81$", "$5^{3} = 125$", "9 blocs de 9 carreaux", "5 couches de 25 cubes"],
        noms[2]: ["$(-2)^{6} = 4 \\times 4 \\times 4 = 64$", "= -64$", "$(-3)^{3} = 9 \\times (-3) = -27$"],
        noms[3]: ["$5 + 18 = 23$", "$7 \\times 9 = 63$"], noms[4]: ["$10^{7} = 10\\,000\\,000$", "$10^{-5} = 0{,}000\\,01$", "= 0{,}125$"],
        noms[6]: ["= 10^{10}$", "= 10^{6}$", "= 10^{-3}$"], noms[7]: ["= 10^{12}$", "= 10^{-5}$"], noms[8]: ["= 2^{7} = 128$", "= 7^{3}"],
        noms[9]: ["\\neq 2^{7}$ : faux", "= 3^{5}$ : vrai", "= 1\\,000$ : vrai"],
        noms[11]: ["$= 3{,}84 \\times 10^{5}$", "$= 8 \\times 10^{-6}$", "recule de 5 rangs", "avance de 6 rangs"],
        noms[12]: ["= 25\\,000$", "= 0{,}009\\,1$", "= 4{,}7 \\times 10^{4}$", "avance de 4 rangs", "recule de 3 rangs"],
        noms[13]: ["= 1{,}28$ s"], noms[14]: ["= 1\\,250$ globules", "1 cm"],
        noms[16]: ["= 1{,}28 \\times 10^{11}$ octets"], noms[17]: ["= 3{,}2 \\times 10^{4}$"],
        noms[18]: ["= 3\\,200$ s", "= 53$ min $20$ s"], noms[19]: ["= 15{,}625$", "15 sauvegardes complètes, il reste 80 Go"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
QUESTION_DE = {1: (1, 1), 2: (1, 2), 3: (1, 3), 4: (1, 4), 6: (2, 1), 7: (2, 2), 8: (2, 3), 9: (2, 4),
               11: (3, 1), 12: (3, 2), 13: (3, 3), 14: (3, 4), 16: (4, 1), 17: (4, 2), 18: (4, 3), 19: (4, 4)}
avant_figs = nb_relations
for i, (k, q) in QUESTION_DE.items():
    avant = nb_relations
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[noms[i]])), ctx_de(k, q), f"schéma {noms[i]}", blocs=False)
    ok(nb_relations > avant or i in (11, 16), f"schéma {noms[i]} : aucune relation recalculée")
ok(nb_relations - avant_figs >= 40, f"seulement {nb_relations - avant_figs} relations recalculées dans les schémas")

# les schémas des énoncés ne donnent pas la réponse
ENONCES = {noms[0]: ["=", "81", "64", "23", "63"],
           noms[5]: ["10^{10}", "10^{6}", "10^{12}", "10^{-3}", "10^{-5}", "2^{7}", "128", "343", "vrai", "faux"],
           noms[10]: ["=", "10^{5}", "10^{-6}", "1{,}28", "1\\,250", "3{,}84"],
           noms[15]: ["10^{11}", "32", "3\\,200", "53", "15", "80", "1{,}28"]}
for nom_, interdits in ENONCES.items():
    aff = textes_affiches(figs[nom_])
    ok(len(aff) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in aff, f"le schéma de l'énoncé {nom_} donne « {x_} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
for x_ in ("128", "Go", "une photo : 4 Mo", "40 Mo/s", "2 To", "1 Go = $10^{9}$ octets", "1 Mo = $10^{6}$ octets", "1 To = $10^{12}$ octets"):
    ecrit(x_, textes_affiches(figs[noms[15]]), "données du schéma de l'Ex4")
for x_ in ("$384\\,000$ km", "$0{,}000\\,008$ m"):
    ecrit(x_, textes_affiches(figs[noms[10]]), "données du schéma de l'Ex3")

# textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        noms[0]: ["3⁴", "(−2)⁶ et −2⁶"], noms[1]: ["3⁴ = 81", "9 blocs de 9 carreaux", "5³ = 125", "5 × 5 × 5"],
        noms[2]: ["(−2)⁶ = 4 × 4 × 4 = 64", "−2⁶ = −64", "(−3)³ = −27"], noms[3]: ["E = 5 + 2 × 3² = 5 + 18 = 23", "F = (5 + 2) × 3² = 7 × 9 = 63"],
        noms[4]: ["10⁷ = 10 000 000", "10⁻⁵ = 0,000 01", "2⁻³ = 1/2³ = 1/8 = 0,125"], noms[5]: ["10³ = 10 × 10 × 10 = 1 000"],
        noms[6]: ["10⁴ × 10⁶ = 10¹⁰", "10⁹/10³ = 10⁶", "10² × 10⁻⁵ = 10⁻³"], noms[7]: ["(10³)⁴ = 10¹²", "10³/10⁸ = 10⁻⁵"],
        noms[8]: ["2⁷ = 128", "7³ = 343"], noms[9]: ["2³ + 2⁴ = 24", "2⁷ = 128", "2³ + 2⁴ ≠ 2⁷"],
        noms[10]: ["384 000 km", "0,000 008 m"], noms[11]: ["5 rangs : 3,84 × 10⁵", "6 rangs : 8 × 10⁻⁶"],
        noms[12]: ["2,5 × 10⁴ = 25 000", "9,1 × 10⁻³ = 0,009 1", "47 × 10³ = 4,7 × 10⁴"], noms[13]: ["3,84 × 10⁵ km", "3 × 10⁵ km", "1,28 s"],
        noms[14]: ["8 × 10⁻⁶ m", "10⁻²/(8 × 10⁻⁶) = 1 250"], noms[15]: ["128 Go", "4 Mo", "40 Mo/s", "2 To"],
        noms[16]: ["128 × 10⁹ = 1,28 × 10¹¹ octets"], noms[17]: ["32 000", "1,28 × 10¹¹/(4 × 10⁶) = 3,2 × 10⁴"],
        noms[18]: ["53 min 20 s", "3 200 s"], noms[19]: ["15 sauvegardes de 128 Go", "80 Go", "15,625"]}.items():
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
ok('"exercices-corriges/puissances-4e"' in relatifs and "(/ressources-gratuites/exercices-corriges/puissances-4e/)" in relatifs,
   "lien retour depuis nombres-relatifs-4e")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("'" not in json.dumps(INFO["figures"], ensure_ascii=False), "apostrophes typographiques (textes des images)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"][0] == "4e/puissances-et-notation-scientifique", "chapitre principal en premier (redirection de l'ancienne page)")
ok(INFO["section"] == "4e" and INFO["niveaux"] == ["Collège"] and INFO["ordre"] == 5, "classe, niveau et ordre")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_puissances} avec des puissances, "
      f"{nb_noms} avec des noms, {nb_differents} « ≠ » et {nb_arrondis} arrondis), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
