# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur le théorème de Thalès : 3e ».

    python -X utf8 contenu/exercices-corriges/thales-3e/verifier.py

1. Recalcule par le calcul formel (sympy) chaque relation écrite dans la page,
   y compris celles qui contiennent des longueurs nommées (AM, OU, SO′…) :
   chaque nom est remplacé par sa valeur dans l'exercice (ou la question) où il
   est écrit, ce qui contrôle chaque égalité de rapports, chaque produit en
   croix, chaque « ≠ » et chaque chaîne de calcul.
2. Refait chaque réponse par un calcul indépendant à partir des données de
   figures/figures.py (fractions exactes), ainsi que les erreurs fréquentes
   annoncées, la FAQ et les triangles rectangles (Pythagore).
3. Contrôle les schémas : ils sont dessinés à l'échelle et conformes à la page
   (parallèles, alignements, rapports), ce qu'ils écrivent est ce que dit la
   page, et ceux des énoncés ne donnent pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type brevet en dernier, pas d'outil).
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
NB_EXOS, NB_QUESTIONS = 4, 17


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


def tex(x):
    """Nombre décimal exact → écriture de la page (4{,}8 ; 250\\,000)."""
    x = F(x)
    ok(x.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 50, 100), f"{x} n'est pas un décimal simple")
    s = f"{float(x):.4f}".rstrip("0").rstrip(".")
    ent, _, dec = s.partition(".")
    if len(ent) > 3:
        ent = f"{int(ent):,}".replace(",", "\\,")
    return ent + ("{,}" + dec if dec else "")


# ---------------------------------------------------------------- données (figures.py) et réponses exactes
E1, E2 = FIG.EX1, FIG.EX2
k1 = E1["AM"] / E1["AB"]
AN, MN = E1["AM"] * E1["AC"] / E1["AB"], E1["AM"] * E1["BC"] / E1["AB"]
OU, RS = E2["OT"] * E2["OS"] / E2["OR"], E2["OR"] * E2["TU"] / E2["OT"]
Q1, Q2, Q3 = FIG.EX3_Q1, FIG.EX3_Q2, FIG.EX3_Q3
ES_PARA = Q2["ER"] / Q2["EF"] * Q2["EG"]
(ab, bc, ac), (de, ef, df) = FIG.EX4_ABC, FIG.EX4_DEF
cote, haut, haut2 = FIG.EX4_PYR
k3 = de / ab
kp = haut2 / haut
V = cote ** 2 * haut / 3
P5 = {k: F(v) for k, v in FIG.EX5.items()}
AC5 = F(math.isqrt(int(P5["AB"] ** 2 + P5["BC"] ** 2)))
k5 = P5["AE"] / P5["AB"]
DE5, AD5 = k5 * P5["BC"], k5 * AC5
TOTAL = P5["AB"] + P5["BC"] + AC5 + AD5 + DE5 + P5["AE"]
mn, sec = FIG.EX5_TEMPS
DUREE = mn + F(sec, 60)
VITESSE = (TOTAL / 1000) / (DUREE / 60)

# Longueurs nommées, par exercice (et par question quand un nom change de valeur)
CTX_EX1 = {**{k: v for k, v in E1.items()}, "AN": AN, "MN": MN, **E2, "OU": OU, "RS": RS}
CTX_EX2 = {**Q1, **Q2, **Q3}
CTX_EX2_Q4 = {**Q2, "ES": ES_PARA}
CTX_EX3 = {"AB": ab, "BC": bc, "AC": ac, "DE": de, "EF": ef, "DF": df, "SO": haut, "SO'": haut2, "OO'": haut - haut2}
CTX_EX4 = {**P5, "AC": AC5, "DE": DE5, "AD": AD5}

# ---------------------------------------------------------------- 1. Relations (sympy)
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
    """Fragment LaTeX → expression sympy (longueurs nommées remplacées par leur valeur), ou None."""
    e = e.strip().rstrip(".,")
    if not e:
        return None
    for nom_ in sorted(ctx, key=len, reverse=True):
        e = re.sub(rf"(?<![A-Za-z\\]){re.escape(nom_)}(?![A-Za-z'′])", f"({ctx[nom_]})", e)
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        e = commande(e, r"\\d?frac", 2, "(({0})/({1}))")
        e = commande(e, r"\\sqrt", 1, "sqrt(({0}))")
        e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    except (ValueError, IndexError):
        return None
    if "\\" in e or "{" in e or re.search(r"[A-Za-z]", e.replace("sqrt", "")):
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    try:
        return parse_expr(e, local_dict={"sqrt": sp.sqrt}, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


def aplatir(b):
    return re.sub(r"\\(begin|end)\{aligned\}|&|\\\\|\\quad", " ", b)


OPS = r"(=|<|>|\\approx|\\neq)"
nb_relations = nb_differents = nb_noms = 0


def relations_seg(seg, ctx, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_differents, nb_noms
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
        if re.search(r"[A-Z]{2}", textes[i] + textes[i + 1]):
            nb_noms += 1
        quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
        if op == "=":
            ok(sp.simplify(a - b) == 0, f"égalité fausse, {quoi} ({float(a)} ≠ {float(b)})")
        elif op == r"\neq":
            nb_differents += 1
            ok(sp.simplify(a - b) != 0, f"« ≠ » faux, {quoi}")
        elif op == r"\approx":
            ok(abs(float(a) - float(b)) < 0.05 and sp.simplify(a - b) != 0, f"valeur approchée fausse, {quoi}")
        else:
            ok({"<": float(a) < float(b), ">": float(a) > float(b)}[op], f"inégalité fausse, {quoi}")
    return n


def relations(texte, ctx, ou, blocs=True):
    """Toutes les relations d'un texte ; chaque bloc de calcul $$…$$ doit en contenir au moins une."""
    for b in re.findall(r"\$\$(.+?)\$\$", texte, re.S):
        n = relations_seg(aplatir(b), ctx, ou)
        if blocs:
            ok(n > 0, f"{ou} : bloc de calcul non contrôlé : {b.strip()[:60]}")
    for seg in re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", texte, flags=re.S)):
        relations_seg(seg, ctx, ou)


blocs_page = re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)
ok(all(len(re.findall(r"=", b)) >= 1 for b in blocs_page), "bloc de calcul sans relation")
for k, ctx in ((1, CTX_EX1), (2, CTX_EX2), (3, CTX_EX3), (4, CTX_EX4)):
    relations(enonce(k), ctx, f"Ex{k} énoncé")
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        relations(question(k, q), CTX_EX2_Q4 if (k, q) == (2, 4) else ctx, f"Ex{k} Q{q}")
ok(nb_relations >= 110, f"seulement {nb_relations} relations recalculées")
ok(nb_noms >= 45, f"seulement {nb_noms} relations avec des longueurs nommées")
ok(nb_differents >= 1, "le « ≠ » de l'exercice 2")
# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Exercice 1
ok(AN == 5 and MN == 7 and k1 == F(2, 3), "Ex1 : AN, MN, coefficient")
ecrit(f"AN = {tex(AN)}$ cm", resultat(1, 1), "Ex1 Q1")
ecrit(f"MN = {tex(MN)}$ cm", resultat(1, 2), "Ex1 Q2")
ecrit("\\dfrac{2}{3}", resultat(1, 2), "Ex1 Q2 coefficient")
ok(AN / E1["AC"] == k1 and MN / E1["BC"] == k1, "Ex1 : contrôle par les autres côtés")
ecrit(tex(E1["AB"] * E1["AC"] / E1["AM"]), erreur(1, 1), "Ex1 Q1 : produit en croix inversé")
ok(AN < E1["AC"], "Ex1 Q1 : AN plus court que AC")
ecrit(tex(E1["BC"] - (E1["AB"] - E1["AM"])), erreur(1, 2), "Ex1 Q2 : longueur diminuée de 2")
ok(E1["BC"] - (E1["AB"] - E1["AM"]) != MN, "Ex1 Q2 : l'erreur donne une autre valeur")
ok(OU == F("4.8") and RS == F("3.5"), "Ex1 : OU et RS")
ecrit(f"OU = {tex(OU)}$ cm", resultat(1, 3), "Ex1 Q3")
ecrit(f"RS = {tex(RS)}$ cm", resultat(1, 4), "Ex1 Q4")
ok(RS * E2["OT"] / E2["OR"] == E2["TU"], "Ex1 Q4 : contrôle par le coefficient 1,6")
# Exercice 2
r1, r2 = Q1["AM"] / Q1["AB"], Q1["AN"] / Q1["AC"]
ok(r1 == r2 == F(3, 5), "Ex2 Q1 : rapports égaux")
ok(Q1["AM"] * Q1["AC"] == Q1["AB"] * Q1["AN"] == 27, "Ex2 Q1 : produits en croix")
ok("ne sont pas" not in resultat(2, 1) and "sont parallèles" in resultat(2, 1), "Ex2 Q1 : conclusion")
r3, r4 = Q2["ER"] / Q2["EF"], Q2["ES"] / Q2["EG"]
ok(r3 != r4 and r3 == F(7, 10) and r4 == F(18, 25), "Ex2 Q2 : rapports différents")
ok(Q2["ER"] * Q2["EG"] == 14 and Q2["EF"] * Q2["ES"] == F("14.4"), "Ex2 Q2 : produits en croix")
ecrit("ne sont pas parallèles", resultat(2, 2), "Ex2 Q2 : conclusion")
ecrit(tex(r4 - r3), erreur(2, 2), "Ex2 Q2 : écart des rapports")
ok(Q3["OK"] / Q3["OP"] == Q3["OL"] / Q3["OQ"] == F(4, 5), "Ex2 Q3 : rapports égaux")
ok("ne sont pas" not in resultat(2, 3) and "sont parallèles" in resultat(2, 3), "Ex2 Q3 : conclusion")
ok(ES_PARA == F("3.5"), "Ex2 Q4 : ES")
ecrit(f"ES = {tex(ES_PARA)}$ cm", resultat(2, 4), "Ex2 Q4")
ecrit(f"{tex(Q2['ES'])} - {tex(ES_PARA)} = {tex(Q2['ES'] - ES_PARA)}", question(2, 4), "Ex2 Q4 : écart")
# Exercice 3
ok(ab ** 2 + bc ** 2 == ac ** 2 and de ** 2 + ef ** 2 == df ** 2, "Ex3 : les triangles sont bien rectangles (Pythagore)")
ok(de / ab == ef / bc == df / ac == F(3, 2), "Ex3 Q1 : coefficient 1,5")
ecrit("coefficient $1{,}5$", resultat(3, 1), "Ex3 Q1")
aire1, aire2 = ab * bc / 2, de * ef / 2
ok(aire1 == 30 and aire2 == aire1 * k3 ** 2 == F("67.5"), "Ex3 Q2 : aires")
ecrit(f"${tex(aire1)}$ cm²", resultat(3, 2), "Ex3 Q2")
ecrit(f"${tex(aire2)}$ cm²", resultat(3, 2), "Ex3 Q2")
ecrit(f"= {tex(aire1 * k3)}$ cm²", erreur(3, 2), "Ex3 Q2 : aire × 1,5")
ok(kp == F(1, 3), "Ex3 Q3 : coefficient 1/3")
ok(cote * kp == 3 and (cote * kp) ** 2 == 9 and cote ** 2 * kp ** 2 == 9, "Ex3 Q3 : section")
for frag in ("\\dfrac{1}{3}", "$3$ cm de côté", "$9$ cm²"):
    ecrit(frag, resultat(3, 3), "Ex3 Q3")
ecrit(f"\\dfrac{{{tex(haut2)}}}{{{tex(haut - haut2)}}}", erreur(3, 3), "Ex3 Q3 : rapport avec OO′")
ok(V == 324 and V * kp ** 3 == 12 and (cote * kp) ** 2 * haut2 / 3 == 12, "Ex3 Q4 : volumes")
ecrit(f"${tex(V)}$ cm³", resultat(3, 4), "Ex3 Q4")
ecrit(f"${tex(V * kp ** 3)}$ cm³", resultat(3, 4), "Ex3 Q4")
ecrit(f"${tex(V * kp ** 2)}$ cm³", erreur(3, 4), "Ex3 Q4 : volume × k²")
# Exercice 4
ok(AC5 ** 2 == P5["AB"] ** 2 + P5["BC"] ** 2 and AC5 == 500, "Ex4 Q1 : AC (racine exacte)")
ecrit(f"AC = {tex(AC5)}$ m", resultat(4, 1), "Ex4 Q1")
ecrit(f"{tex(P5['AB'] + P5['BC'])}$ m", erreur(4, 1), "Ex4 Q1 : somme sans les carrés")
ok(k5 == F(3, 2) and DE5 == 600 and AD5 == 750, "Ex4 Q3 : DE et AD")
ok(P5["AE"] ** 2 + DE5 ** 2 == AD5 ** 2, "Ex4 Q3 : AED est bien rectangle en E (Pythagore)")
ecrit(f"DE = {tex(DE5)}$ m", resultat(4, 3), "Ex4 Q3")
ecrit(f"AD = {tex(AD5)}$ m", resultat(4, 3), "Ex4 Q3")
ok(TOTAL == 3000, "Ex4 Q4 : longueur totale")
ecrit(f"${tex(TOTAL)}$ m, soit ${tex(TOTAL / 1000)}$ km", resultat(4, 4), "Ex4 Q4")
ecrit(tex(TOTAL - AC5), erreur(4, 4), "Ex4 Q4 : segment oublié")
ok(DUREE == F(25, 2) and VITESSE == F("14.4"), "Ex4 Q5 : vitesse")
ecrit(f"${tex(VITESSE)}$ km/h", resultat(4, 5), "Ex4 Q5")
ecrit(f"${mn}$ min ${sec}$ s $= {tex(DUREE)}$ min", question(4, 5), "Ex4 Q5 : conversion")
ok(60 / DUREE == F("4.8") and TOTAL / 1000 * 60 / DUREE == VITESSE, "Ex4 Q5 : contrôle 4,8")
faux = (TOTAL / 1000) / (F("12.3") / 60)
ok(round(float(faux), 1) == 14.6 and faux != VITESSE, "Ex4 Q5 : erreur 12,30 min")
ecrit("environ $14{,}6$ km/h", erreur(4, 5), "Ex4 Q5 : erreur 12,30 min")
ecrit("$AB = 300$ m, $BC = 400$ m et $AE = 450$ m", enonce(4), "Ex4 : données de l'énoncé")
ecrit(f"en ${mn}$ minutes et ${sec}$ secondes", enonce(4), "Ex4 : durée de l'énoncé")

# FAQ (exemples différents de ceux des exercices)
faq = " ".join(r for _, r in INFO["faq"])
ok(F(3) * 9 / 5 == F("5.4"), "FAQ : AN = 5,4")
ecrit("AN = 3 × 9 ÷ 5 = 5,4", faq, "FAQ 1")
ok(F(2, 5) == F("3.2") / 8 == F("0.4"), "FAQ 2")
ecrit("2/5 = 0,4 et 3,2/8 = 0,4", faq, "FAQ 2")
ok(F(3, 4) != F(5, 8) and 3 * 8 == 24 and 4 * 5 == 20, "FAQ 3")
ecrit("3/4 = 0,75 et 5/8 = 0,625", faq, "FAQ 3")
ecrit("3 × 8 = 24 et 4 × 5 = 20", faq, "FAQ 3")
ecrit("les aires sont multipliées par 4 et les volumes par 8", faq, "FAQ 5")
ok(all(b == 2 * a for a, b in zip((3, 4, 5), (6, 8, 10))), "FAQ 6")
for nombre in ("5{,}4", "0{,}625", "0{,}4$", "0{,}75"):
    ok(nombre not in CORPS, f"la FAQ reprend un nombre des exercices : {nombre}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES


def d(P, Q):
    return math.dist(P, Q)


def para(P, Q, R, S_):
    u, v = (Q[0] - P[0], Q[1] - P[1]), (S_[0] - R[0], S_[1] - R[1])
    return abs(u[0] * v[1] - u[1] * v[0]) < 1e-9 * max(1, d(P, Q) * d(R, S_))


def aligne_entre(P, O, Q):
    """O est sur le segment [PQ]."""
    return abs(d(P, O) + d(O, Q) - d(P, Q)) < 1e-9


def proche(a, b):
    return abs(a - float(b)) < 1e-9


# Ex1 : figures à l'échelle (s = unités par cm)
A, B, C, M, N = FIG.ex1_points()
s = d(A, B) / 6
for (P, Q), L in {(A, B): E1["AB"], (A, C): E1["AC"], (B, C): E1["BC"], (A, M): E1["AM"], (A, N): AN, (M, N): MN}.items():
    ok(proche(d(P, Q) / s, L), f"schéma Ex1 fig. 1 : longueur {L} mal dessinée")
ok(para(M, N, B, C) and aligne_entre(A, M, B) and aligne_entre(A, N, C), "schéma Ex1 fig. 1 : (MN) ∥ (BC), M ∈ [AB], N ∈ [AC]")
O, R, S_, T, U = FIG.ex2_figure()
s = d(O, R) / float(E2["OR"])
for (P, Q), L in {(O, T): E2["OT"], (O, S_): E2["OS"], (T, U): E2["TU"], (O, U): OU, (R, S_): RS}.items():
    ok(proche(d(P, Q) / s, L), f"schéma Ex1 fig. 2 : longueur {L} mal dessinée")
ok(para(R, S_, T, U) and aligne_entre(R, O, T) and aligne_entre(S_, O, U), "schéma Ex1 fig. 2 : papillon")
# Ex2 : rapports dessinés
A, B, C, M, N = FIG.ex3_q1_points()
ok(para(M, N, B, C) and proche(d(A, M) / d(A, B), r1), "schéma Ex2 fig. 1 : parallèles")
E, Fp, G, R, S_ = FIG.ex3_q2_points()
ok(not para(R, S_, Fp, G) and proche(d(E, R) / d(E, Fp), r3) and proche(d(E, S_) / d(E, G), r4), "schéma Ex2 fig. 2 : non parallèles")
O, K, L, P, Q = FIG.ex3_q3_points()
ok(para(K, L, P, Q) and aligne_entre(K, O, P) and aligne_entre(L, O, Q), "schéma Ex2 fig. 3 : papillon parallèle")
ok(proche(d(O, K) / d(O, P), Q3["OK"] / Q3["OP"]), "schéma Ex2 fig. 3 : rapport 0,8")
# Ex3 : triangles rectangles et pyramide
for cotes in (FIG.EX4_ABC, FIG.EX4_DEF):
    A, B, C = FIG.rectangle_en_b(cotes, 0.2, 0, 0)
    ok(proche(d(A, B) / d(B, C), cotes[0] / cotes[1]) and proche(d(A, C) / d(B, C), cotes[2] / cotes[1]), "schéma Ex3 : triangle rectangle")
I, J, K, L, O, S_, sect, Op = FIG.pyramide()
ok(all(proche(d(S_, X2) / d(S_, X), kp) for X, X2 in zip((I, J, K, L), sect)) and proche(d(S_, Op) / d(S_, O), kp), "schéma Ex3 : section au tiers")
ok(para(sect[0], sect[1], I, J) and para(sect[1], sect[2], J, K), "schéma Ex3 : section parallèle à la base")
# Ex4 : B, A, E alignés, C, A, D alignés, angles droits, longueurs à l'échelle
A, B, C, D, E = FIG.ex5_points()
s = d(A, B) / 300
ok(aligne_entre(B, A, E) and aligne_entre(C, A, D), "schéma Ex4 : alignements")
ok(abs((C[0] - B[0]) * (E[0] - B[0]) + (C[1] - B[1]) * (E[1] - B[1])) < 1e-12, "schéma Ex4 : angle droit en B")
ok(abs((D[0] - E[0]) * (B[0] - E[0]) + (D[1] - E[1]) * (B[1] - E[1])) < 1e-12, "schéma Ex4 : angle droit en E")
for (P, Q), Lg in {(B, C): 400, (A, E): 450, (A, C): AC5, (D, E): DE5, (A, D): AD5}.items():
    ok(proche(d(P, Q) / s, Lg), f"schéma Ex4 : longueur {Lg} mal dessinée")

# chaque « (XY) ∥ (ZW) » et « (XY) ⊥ (ZW) » écrit dans la page est vrai sur la figure de l'exercice
PTS = {1: dict(zip("ABCMN", FIG.ex1_points())) | dict(zip("ORSTU", FIG.ex2_figure())),
       2: dict(zip("ABCMN", FIG.ex3_q1_points())) | dict(zip("EFGRS", FIG.ex3_q2_points())) | dict(zip("OKLPQ", FIG.ex3_q3_points())),
       4: dict(zip("ABCDE", FIG.ex5_points()))}
nb_droites = 0
for k, pts in PTS.items():
    parties = [enonce(k)] + [question(k, q) for q in range(1, len(re.findall(r"^#### Question ", exo(k), re.M)) + 1)
                             if (k, q) != (2, 4)]  # Ex2 Q4 : « pour que (RS) ∥ (FG) », condition cherchée
    for texte in parties:
        for x1, x2, rel, y1, y2 in re.findall(r"\((\w)(\w)\) \\(parallel|perp) \((\w)(\w)\)", texte):
            nb_droites += 1
            P, Q, R_, S2 = pts[x1], pts[x2], pts[y1], pts[y2]
            if rel == "parallel":
                ok(para(P, Q, R_, S2), f"Ex{k} : ({x1}{x2}) ∥ ({y1}{y2}) est faux sur la figure")
            else:
                pv = (Q[0] - P[0]) * (S2[0] - R_[0]) + (Q[1] - P[1]) * (S2[1] - R_[1])
                ok(abs(pv) < 1e-9, f"Ex{k} : ({x1}{x2}) ⊥ ({y1}{y2}) est faux sur la figure")
ok(nb_droites >= 7,f"seulement {nb_droites} parallèles et perpendiculaires contrôlées")
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        "triangle-abc-droite-mn-parallele-a-bc-triangles-emboites": ["AM = 4 cm", "AB = 6 cm", "AC = 7,5 cm", "BC = 10,5 cm"],
        "configuration-papillon-droites-rt-et-su-secantes-en-o": ["OR = 2,5 cm", "OT = 4 cm", "OS = 3 cm", "TU = 5,6 cm"],
        "tableau-de-proportionnalite-thales-an-egal-5-cm": ["2/3", "4 × 7,5 ÷ 6 = 30 ÷ 6 = 5 cm"],
        "longueurs-calculees-an-5-cm-et-mn-7-cm": ["AN = 5 cm", "MN = 7 cm"],
        "papillon-calcul-de-ou-egal-4-8-cm": ["2,5/4 = 3/OU", "4 × 3 ÷ 2,5 = 4,8 cm"],
        "papillon-calcul-de-rs-egal-3-5-cm": ["2,5/4 = RS/5,6", "2,5 × 5,6 ÷ 4 = 3,5 cm"],
        "reciproque-de-thales-rapports-0-6-droites-mn-et-bc-paralleles": ["3,6/6 = 0,6", "4,5/7,5 = 0,6"],
        "rapports-0-7-et-0-72-droites-rs-et-fg-non-paralleles": ["0,7", "0,72", "ne sont pas parallèles"],
        "reciproque-papillon-rapports-0-8-droites-kl-et-pq-paralleles": ["2,4/3 = 0,8", "3,2/4 = 0,8"],
        "point-s-prime-a-3-5-cm-de-e-pour-que-rs-soit-parallele-a-fg": ["0,7 × 5 = 3,5 cm", "3,6 cm"],
        "triangles-rectangles-abc-5-12-13-et-def-7-5-18-19-5": ["AB = 5, BC = 12, AC = 13", "DE = 7,5, EF = 18, DF = 19,5"],
        "pyramide-a-base-carree-coupee-parallelement-a-sa-base": ["9 cm", "SO = 12 cm", "SO’ = 4 cm"],
        "triangles-semblables-rapports-des-cotes-egaux-a-1-5": ["7,5/5", "18/12", "19,5/13", "1,5"],
        "aire-multipliee-par-k-au-carre-30-cm2-et-67-5-cm2": ["30 cm²", "30 × 1,5² = 30 × 2,25 = 67,5 cm²"],
        "section-de-pyramide-carre-de-3-cm-de-cote-reduction-1-sur-3": ["4/12 = 1/3", "3 cm de côté", "9 cm²"],
        "volume-pyramide-324-cm3-et-petite-pyramide-12-cm3": ["9² × 12 ÷ 3 = 324 cm³", "324 ÷ 27 = 12 cm³"],
        "parcours-en-papillon-triangles-rectangles-abc-et-aed": ["AB = 300 m", "BC = 400 m", "AE = 450 m"],
        "pythagore-dans-abc-ac-egal-500-m": ["300² + 400² = 250 000", "AC = 500 m"],
        "thales-papillon-de-600-m-et-ad-750-m": ["450/300 = 1,5", "1,5 × 400 = 600 m", "1,5 × 500 = 750 m"],
        "longueur-totale-du-parcours-3-km": ["300, 400, 500, 750, 600 et 450 m", "3 000 m", "3 km"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")
# ce que les schémas écrivent
for nom_, frag in {
        "tableau-de-proportionnalite-thales-an-egal-5-cm": ["\\dfrac{4 \\times 7{,}5}{6} = \\dfrac{30}{6} = 5", "\\times \\dfrac{2}{3}"],
        "longueurs-calculees-an-5-cm-et-mn-7-cm": ["$AN = 5$ cm", "$MN = 7$ cm"],
        "papillon-calcul-de-ou-egal-4-8-cm": ["\\dfrac{2{,}5}{4} = \\dfrac{3}{OU}", "= 4{,}8$ cm"],
        "papillon-calcul-de-rs-egal-3-5-cm": ["\\dfrac{2{,}5}{4} = \\dfrac{RS}{5{,}6}", "= 3{,}5$ cm"],
        "reciproque-de-thales-rapports-0-6-droites-mn-et-bc-paralleles": ["\\dfrac{3{,}6}{6} = 0{,}6", "\\dfrac{4{,}5}{7{,}5} = 0{,}6"],
        "rapports-0-7-et-0-72-droites-rs-et-fg-non-paralleles": ["0{,}7 \\neq 0{,}72", "ne sont pas parallèles"],
        "reciproque-papillon-rapports-0-8-droites-kl-et-pq-paralleles": ["\\dfrac{2{,}4}{3} = 0{,}8", "\\dfrac{3{,}2}{4} = 0{,}8"],
        "point-s-prime-a-3-5-cm-de-e-pour-que-rs-soit-parallele-a-fg": ["0{,}7 \\times 5 = 3{,}5$ cm", "au lieu de $3{,}6$ cm"],
        "triangles-semblables-rapports-des-cotes-egaux-a-1-5": ["\\dfrac{7{,}5}{5} = 1{,}5", "\\dfrac{18}{12} = 1{,}5", "\\dfrac{19{,}5}{13} = 1{,}5"],
        "aire-multipliee-par-k-au-carre-30-cm2-et-67-5-cm2": ["30 \\times 1{,}5^2 = 30 \\times 2{,}25 = 67{,}5"],
        "section-de-pyramide-carre-de-3-cm-de-cote-reduction-1-sur-3": ["\\dfrac{4}{12} = \\dfrac{1}{3}", "9 \\times \\dfrac{1}{3} = 3", "3^2 = 9"],
        "volume-pyramide-324-cm3-et-petite-pyramide-12-cm3": ["\\dfrac{9^2 \\times 12}{3} = 324", "\\dfrac{324}{27} = 12"],
        "pythagore-dans-abc-ac-egal-500-m": ["300^2 + 400^2", "250\\,000", "$AC = 500$ m"],
        "thales-papillon-de-600-m-et-ad-750-m": ["\\dfrac{450}{300} = 1{,}5", "1{,}5 \\times 400 = 600", "1{,}5 \\times 500 = 750"],
        "longueur-totale-du-parcours-3-km": ["$300 + 400 + 500$", "750 + 600 + 450$", "3\\,000$ m $= 3$ km"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
# relations écrites dans les schémas : recalculées comme celles de la page
for nom_, ctx in {"tableau-de-proportionnalite-thales-an-egal-5-cm": CTX_EX1, "papillon-calcul-de-ou-egal-4-8-cm": CTX_EX1,
                  "papillon-calcul-de-rs-egal-3-5-cm": CTX_EX1, "reciproque-de-thales-rapports-0-6-droites-mn-et-bc-paralleles": CTX_EX2,
                  "rapports-0-7-et-0-72-droites-rs-et-fg-non-paralleles": CTX_EX2, "reciproque-papillon-rapports-0-8-droites-kl-et-pq-paralleles": CTX_EX2,
                  "point-s-prime-a-3-5-cm-de-e-pour-que-rs-soit-parallele-a-fg": {**CTX_EX2_Q4, "ES'": ES_PARA},
                  "triangles-semblables-rapports-des-cotes-egaux-a-1-5": CTX_EX3, "aire-multipliee-par-k-au-carre-30-cm2-et-67-5-cm2": CTX_EX3,
                  "section-de-pyramide-carre-de-3-cm-de-cote-reduction-1-sur-3": CTX_EX3, "volume-pyramide-324-cm3-et-petite-pyramide-12-cm3": CTX_EX3,
                  "pythagore-dans-abc-ac-egal-500-m": CTX_EX4, "thales-papillon-de-600-m-et-ad-750-m": CTX_EX4}.items():
    avant = nb_relations
    code = re.sub(r"\\color\{[^}]*\}", "", figs[nom_])
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", code)), ctx, f"schéma {nom_}")
    ok(nb_relations > avant, f"schéma {nom_} : aucune relation recalculée")
# les schémas des énoncés ne donnent pas la réponse
ENONCES = {"triangle-abc-droite-mn-parallele-a-bc-triangles-emboites": ["AN = 5", "MN = 7", "\\dfrac", "{2}{3}", "= 5", "= 7$"],
           "configuration-papillon-droites-rt-et-su-secantes-en-o": ["4{,}8", "3{,}5", "OU =", "RS =", "\\dfrac", "1{,}6"],
           "trois-figures-reciproque-de-thales-droites-paralleles-ou-non": ["0{,}6", "0{,}7", "0{,}8", "\\parallel", "parallèles", "3{,}5", "\\neq"],
           "triangles-rectangles-abc-5-12-13-et-def-7-5-18-19-5": ["1{,}5", "30", "67", "aire", "\\dfrac"],
           "pyramide-a-base-carree-coupee-parallelement-a-sa-base": ["324", "\\dfrac", "k =", "3$ cm", "9$ cm$^2", "V ="],
           "parcours-en-papillon-triangles-rectangles-abc-et-aed": ["500", "600", "750", "3\\,000", "km", "\\parallel", "14"]}


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


for nom_, interdits in ENONCES.items():
    affiche = textes_affiches(figs[nom_])
    ok(len(affiche) > 40, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in affiche, f"le schéma de l'énoncé {nom_} donne « {x_} »")
noms = [f["nom"] for f in INFO["figures"]]
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
# les données des énoncés de la page sont celles des schémas
for frag in ("$AM = 4$ cm", "$AB = 6$ cm", "$AC = 7{,}5$ cm", "$BC = 10{,}5$ cm", "$OR = 2{,}5$ cm", "$OT = 4$ cm", "$OS = 3$ cm", "$TU = 5{,}6$ cm"):
    ecrit(frag, enonce(1), "Ex1 : données")
    ecrit(frag, figs[noms[0]] + figs[noms[1]], "Ex1 : données des schémas")
for frag in ("AM = 3{,}6", "AB = 6", "AN = 4{,}5", "AC = 7{,}5", "ER = 2{,}8", "EF = 4", "ES = 3{,}6", "EG = 5",
             "OK = 2{,}4", "OP = 3", "OL = 3{,}2", "OQ = 4"):
    ecrit(frag, enonce(2), "Ex2 : données")
    ecrit(frag, figs[noms[8]], "Ex2 : données du schéma")
for frag in ("$AB = 5$ cm", "$BC = 12$ cm", "$AC = 13$ cm", "$DE = 7{,}5$ cm", "$EF = 18$ cm", "$DF = 19{,}5$ cm", "côté $9$ cm",
             "$SO = 12$ cm", "$SO' = 4$ cm"):
    ecrit(frag, enonce(3), "Ex3 : données")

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
    ok(re.search(r"\[IMAGE_\d+\]", exo(k).split("[CORRECTION]")[1]) is not None, f"Ex{k} : pas de schéma dans le corrigé")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == NB_EXOS, f"{NB_EXOS} exercices")
ok(re.search(rf"## Exercice {NB_EXOS} : Type brevet – .*\{{Collège\}}\n\n\*[^*]*· Type brevet ·", CORPS) is not None, "le dernier exercice doit être type brevet")
ok(CORPS.count("Type brevet") == 3, "« Type brevet » : titre, niveau, tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok(len(niveaux) == NB_EXOS and niveaux[-1][1].strip() == "Type brevet", "tableau des exercices")
for k, th_ in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : (Type brevet – )?{re.escape(th_.strip())} \{{Collège\}}$", CORPS, re.M) is not None, f"Ex{k} : thème du tableau ≠ titre")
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
retour = (FRONT / "contenu" / "exercices-corriges" / "fonctions-3e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/thales-3e"' in retour, "lien retour depuis fonctions-3e")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"][0] == "3e/theoreme-de-thales-et-triangles-semblables", "chapitre principal en premier (redirection de l'ancienne page)")
ok(INFO["section"] == "3e" and INFO["niveaux"] == ["Collège"], "classe et niveau")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_noms} avec des longueurs nommées "
      f"et {nb_differents} « ≠ »), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
