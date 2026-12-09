# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur le théorème de Pythagore : 4e ».

    python -X utf8 contenu/exercices-corriges/pythagore-4e/verifier.py

1. Recalcule par le calcul formel (sympy) chaque relation écrite dans la page,
   y compris celles qui contiennent des longueurs nommées (BC, OS, GI′…) :
   chaque nom est remplacé par sa valeur dans l'exercice où il est écrit, ce
   qui contrôle chaque égalité de Pythagore, chaque « ≠ », chaque chaîne de
   calcul et chaque arrondi (« ≈ 8,1 » doit être l'arrondi exact au dixième).
2. Refait chaque réponse par un calcul indépendant à partir des données de
   figures/figures.py (fractions exactes), ainsi que les erreurs fréquentes
   annoncées et la FAQ.
3. Contrôle les schémas : ils sont dessinés à l'échelle, les angles droits sont
   là où la page les place (et seulement là), ce qu'ils écrivent est ce que dit
   la page, et ceux des énoncés ne donnent pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont la synthèse en dernier, pas de brevet
   avant la 3e, pas d'outil).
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


def affiche(x, d=3):
    """Ce qu'affiche la calculatrice, coupé à d décimales (8,062… pour √65)."""
    return f"{math.floor(float(x) * 10 ** d) / 10 ** d:.{d}f}"


def R(x):
    x = F(x)
    return sp.Rational(x.numerator, x.denominator)


# ---------------------------------------------------------------- données (figures.py) et réponses exactes
A1, E1, R1, K1 = FIG.EX1_ABC, FIG.EX1_EFG, FIG.EX1_RST, FIG.EX1_KLM
BC1 = sp.sqrt(R(A1["AB"] ** 2 + A1["AC"] ** 2))
FG1 = sp.sqrt(R(E1["EG"] ** 2 - E1["EF"] ** 2))
RT1 = sp.sqrt(R(R1["RS"] ** 2 + R1["ST"] ** 2))
LM1 = sp.sqrt(R(K1["KM"] ** 2 - K1["KL"] ** 2))
D2, G2, J2, ET = FIG.EX2_DEF, FIG.EX2_GHI, FIG.EX2_JKL, FIG.EX2_ETAGERE
GIp = sp.sqrt(R(G2["GH"] ** 2 + G2["HI"] ** 2))
ECH, ECR, TER, POUCE = FIG.EX3_ECHELLE, FIG.EX3_ECRAN, FIG.EX3_TERRAIN, FIG.EX3_POUCE
OS3 = sp.sqrt(R(ECH["PS"] ** 2 - ECH["OP"] ** 2))
AC3 = sp.sqrt(R(ECR["AB"] ** 2 + ECR["BC"] ** 2))
EG3 = sp.sqrt(R(TER["EF"] ** 2 + TER["FG"] ** 2))
P4 = FIG.EX4
BD4 = sp.sqrt(R(P4["AB"] ** 2 + P4["AD"] ** 2))
PERIM = P4["AB"] + P4["BC"] + P4["CD"] + P4["AD"]
AIRE_ABD = P4["AB"] * P4["AD"] / 2
AIRE_BCD = F(int(BD4)) * P4["BC"] / 2
AIRE = AIRE_ABD + AIRE_BCD
ROULEAUX = math.ceil(PERIM / FIG.EX4_ROULEAU)
SACHETS = math.ceil(AIRE / FIG.EX4_SACHET)

# Longueurs nommées, par exercice
CTX_EX1 = {**{k: R(v) for k, v in A1.items()}, "BC": BC1, **{k: R(v) for k, v in E1.items()}, "FG": FG1,
           **{k: R(v) for k, v in R1.items()}, "RT": RT1, **{k: R(v) for k, v in K1.items()}, "LM": LM1}
CTX_EX2 = {**{k: R(v) for d_ in (D2, G2, J2, ET) for k, v in d_.items()}, "GI'": GIp}
CTX_EX3 = {**{k: R(v) for d_ in (ECH, ECR, TER) for k, v in d_.items()}, "OS": OS3, "AC": AC3, "EG": EG3}
CTX_EX4 = {**{k: R(v) for k, v in P4.items()}, "DA": R(P4["AD"]), "BD": BD4}
ok(len(CTX_EX1) == 12 and len(CTX_EX2) == 13 and len(CTX_EX3) == 9, "contextes : un nom répété dans un exercice changerait de valeur")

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


OPS = r"(=|<|>|\\approx|\\neq)"
nb_relations = nb_differents = nb_noms = nb_arrondis = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (8{,}1 → 1 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


def relations_seg(seg, ctx, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_differents, nb_noms, nb_arrondis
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
            d = decimales(textes[i + 1])
            ok(d is not None, f"valeur approchée sans nombre arrondi à droite, {quoi}")
            if d is not None:
                nb_arrondis += 1
                ok(sp.simplify(a - b) != 0 and arrondi(float(a), d) == F(str(b)),
                   f"arrondi faux, {quoi} (valeur {float(a):.4f})")
        else:
            ok({"<": float(a) < float(b), ">": float(a) > float(b)}[op], f"inégalité fausse, {quoi}")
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


CTX = {1: CTX_EX1, 2: CTX_EX2, 3: CTX_EX3, 4: CTX_EX4}
for k, ctx in CTX.items():
    relations(enonce(k), ctx, f"Ex{k} énoncé")
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        relations(question(k, q), ctx, f"Ex{k} Q{q}")
ok(nb_relations >= 161, f"seulement {nb_relations} relations recalculées dans la page")
ok(nb_noms >= 96, f"seulement {nb_noms} relations avec des longueurs nommées dans la page")
ok(nb_differents >= 2, "les « ≠ » de l'exercice 2 (question 2)")
ok(nb_arrondis >= 13, f"seulement {nb_arrondis} arrondis contrôlés dans la page")
# chaque « ≈ » de la page est suivi d'un nombre (et chaque arrondi annoncé est contrôlé ci-dessus)
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():  # « le signe $\approx$ » : le symbole cité seul, pas un calcul
        ok(decimales(m.group(1).split("\n")[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Exercice 1
ok(BC1 == 10 and FG1 == 12, "Ex1 Q1-Q2 : BC = 10 et FG = 12")
ecrit("$BC = 10$ cm", resultat(1, 1), "Ex1 Q1")
ecrit("$FG = 12$ cm", resultat(1, 2), "Ex1 Q2")
ok(A1["AB"] + A1["AC"] == 14 and BC1 < 14, "Ex1 Q1 : erreur 6 + 8 = 14")
ecrit("$6 + 8 = 14$ cm", erreur(1, 1), "Ex1 Q1 : erreur")
ok(arrondi(math.sqrt(E1["EG"] ** 2 + E1["EF"] ** 2), 1) == F("13.9") and math.sqrt(194) > E1["EG"], "Ex1 Q2 : erreur 13,9 > 13")
ecrit("$\\sqrt{194} \\approx 13{,}9$ cm", erreur(1, 2), "Ex1 Q2 : erreur")
ok(RT1 ** 2 == 65 and not RT1.is_rational and arrondi(float(RT1), 1) == F("8.1"), "Ex1 Q3 : RT = √65 ≈ 8,1")
ecrit("$RT = \\sqrt{65}$ cm", resultat(1, 3), "Ex1 Q3")
ecrit("$RT \\approx 8{,}1$ cm", resultat(1, 3), "Ex1 Q3")
ecrit("$8{,}062\\ldots$", question(1, 3), "Ex1 Q3 : affichage de la calculatrice")
ok(affiche(RT1) == "8.062", "Ex1 Q3 : 8,062…")
ok(LM1 ** 2 == 45 and not LM1.is_rational and arrondi(float(LM1), 1) == F("6.7"), "Ex1 Q4 : LM = √45 ≈ 6,7")
ok(affiche(LM1) == "6.708", "Ex1 Q4 : 6,708…")
ecrit("$LM = \\sqrt{45}$ cm", resultat(1, 4), "Ex1 Q4")
ecrit("$LM \\approx 6{,}7$ cm", resultat(1, 4), "Ex1 Q4")
ok(K1["KM"] ** 2 + K1["KL"] ** 2 == 117 and arrondi(math.sqrt(117), 1) == F("10.8") and math.sqrt(117) > K1["KM"], "Ex1 Q4 : erreur 10,8")
# Exercice 2
ok(D2["DF"] ** 2 == D2["DE"] ** 2 + D2["EF"] ** 2 == 289, "Ex2 Q1 : DEF rectangle")
ok(D2["DF"] == max(D2.values()), "Ex2 Q1 : DF est le plus long côté")
ecrit("rectangle en $E$", resultat(2, 1), "Ex2 Q1")
ok(G2["GI"] ** 2 == 121 and G2["GH"] ** 2 + G2["HI"] ** 2 == 113, "Ex2 Q2 : 121 et 113")
ecrit("n’est pas rectangle", resultat(2, 2), "Ex2 Q2")
ok(arrondi(float(GIp), 1) == F("10.6"), "Ex2 Q2 : GI′ ≈ 10,6")
angle_h = math.degrees(math.acos(float((G2["GH"] ** 2 + G2["HI"] ** 2 - G2["GI"] ** 2) / (2 * G2["GH"] * G2["HI"]))))
ok(round(angle_h) == 94, f"Ex2 Q2 : angle en H ({angle_h:.2f}°)")
ecrit("environ $94°$", erreur(2, 2), "Ex2 Q2 : angle en H")
ok(J2["JL"] ** 2 == J2["JK"] ** 2 + J2["KL"] ** 2 == F("8.41"), "Ex2 Q3 : JKL rectangle")
ok(J2["JL"] == max(J2.values()), "Ex2 Q3 : JL est le plus long côté")
ecrit("rectangle en $K$", resultat(2, 3), "Ex2 Q3")
ok(ET["MN"] ** 2 == ET["AM"] ** 2 + ET["AN"] ** 2 == 10000, "Ex2 Q4 : AMN rectangle en A")
ok(all(v * 5 / ET["MN"] == w for v, w in zip((ET["AM"], ET["AN"], ET["MN"]), (3, 4, 5))), "Ex2 Q4 : proportionnels à 3, 4, 5")
ecrit("perpendiculaire au mur", resultat(2, 4), "Ex2 Q4")
# Exercice 3
ok(OS3 == F("4.8"), "Ex3 Q1 : OS = 4,8")
ecrit("$OS = 4{,}8$ m", resultat(3, 1), "Ex3 Q1")
ok(arrondi(math.sqrt(26.96), 1) == F("5.2") and math.sqrt(26.96) > ECH["PS"], "Ex3 Q1 : erreur 5,2 > 5")
ok(AC3 ** 2 == 8425 and arrondi(float(AC3), 1) == F("91.8") and affiche(AC3) == "91.787", "Ex3 Q2 : AC ≈ 91,8")
ecrit("$AC \\approx 91{,}8$ cm", resultat(3, 2), "Ex3 Q2")
ecrit("$91{,}787\\ldots$", question(3, 2), "Ex3 Q2 : affichage de la calculatrice")
pouces_exact = float(AC3) / float(POUCE)
ok(round(pouces_exact) == 36 and arrondi(pouces_exact, 1) == F("36.1") and arrondi(91.8 / 2.54, 1) == F("36.1"), "Ex3 Q3 : 36 pouces")
ecrit("$36$ pouces", resultat(3, 3), "Ex3 Q3")
ok(round(91.8 * 2.54) == 233, "Ex3 Q3 : erreur 233")
ok(EG3 == 130 and TER["EF"] + TER["FG"] == 170 and 170 - EG3 == 40, "Ex3 Q4 : 130, 170, 40")
for frag in ("$130$ m", "$170$ m", "$40$ m de moins"):
    ecrit(frag, resultat(3, 4), "Ex3 Q4")
# Exercice 4
ok(BD4 == 15, "Ex4 Q1 : BD = 15")
ecrit("$BD = 15$ m", resultat(4, 1), "Ex4 Q1")
ok(P4["CD"] ** 2 == BD4 ** 2 + P4["BC"] ** 2 == 625 and P4["CD"] > max(BD4, P4["BC"]), "Ex4 Q2 : BCD rectangle en B")
ecrit("rectangle en $B$", resultat(4, 2), "Ex4 Q2")
ok(PERIM == 66 and ROULEAUX == 7 and (ROULEAUX - 1) * FIG.EX4_ROULEAU < PERIM, "Ex4 Q3 : 66 m, 7 rouleaux")
ecrit(f"${PERIM}$ m", resultat(4, 3), "Ex4 Q3")
ecrit(f"${ROULEAUX}$ rouleaux", resultat(4, 3), "Ex4 Q3")
ecrit(f"$66 + 15 = {PERIM + 15}$ m", erreur(4, 3), "Ex4 Q3 : erreur diagonale")
ok(AIRE_ABD == 54 and AIRE_BCD == 150 and AIRE == 204 and SACHETS == 11, "Ex4 Q4 : aires et sachets")
ecrit(f"${AIRE}$ m²", resultat(4, 4), "Ex4 Q4")
ecrit(f"${SACHETS}$ sachets", resultat(4, 4), "Ex4 Q4")
ok(P4["AB"] * P4["AD"] == 2 * AIRE_ABD == 108, "Ex4 Q4 : erreur 108 = double")
ecrit("$9 \\times 12 = 108$ m²", erreur(4, 4), "Ex4 Q4 : erreur")
# Données des énoncés
for frag in ("$AB = 6$ cm", "$AC = 8$ cm", "$EF = 5$ cm", "$EG = 13$ cm", "$RS = 4$ cm", "$ST = 7$ cm", "$KL = 6$ cm", "$KM = 9$ cm"):
    ecrit(frag, enonce(1), "Ex1 : données")
for frag in ("$DE = 8$", "$EF = 15$", "$DF = 17$", "$GH = 7$", "$HI = 8$", "$GI = 11$", "$JK = 2$", "$KL = 2{,}1$", "$JL = 2{,}9$",
             "à $60$ cm", "à $80$ cm", "$1$ m entre $M$ et $N$"):
    ecrit(frag, enonce(2), "Ex2 : données")
for frag in ("de $5$ m", "à $1{,}4$ m", "$80$ cm de large", "$45$ cm de haut", "$1$ pouce $= 2{,}54$ cm", "$EF = 120$ m", "$FG = 50$ m"):
    ecrit(frag, enonce(3), "Ex3 : données")
for frag in ("$AB = 9$ m", "$AD = 12$ m", "$BC = 20$ m", "$CD = 25$ m", "rouleaux de $10$ m", "semer $20$ m²", "rectangle en $A$"):
    ecrit(frag, enonce(4), "Ex4 : données")
ok(FIG.EX4_ROULEAU == 10 and FIG.EX4_SACHET == 20, "Ex4 : rouleau et sachet")

# FAQ (exemples différents de ceux des exercices)
faq = " ".join(r for _, r in INFO["faq"])
ok(9 + 16 == 25 == 5 ** 2, "FAQ 1")
ecrit("BC² = 9 + 16 = 25, donc BC = 5 cm", faq, "FAQ 1")
ok(26 ** 2 - 24 ** 2 == 676 - 576 == 100 == 10 ** 2, "FAQ 2")
ecrit("26² − 24² = 676 − 576 = 100", faq, "FAQ 2")
ok(29 ** 2 == 841 == 20 ** 2 + 21 ** 2 and 20 ** 2 == 400 and 21 ** 2 == 441, "FAQ 3")
ecrit("29² = 841 et 20² + 21² = 400 + 441 = 841", faq, "FAQ 3")
ok(6 ** 2 == 36 and 4 ** 2 + 5 ** 2 == 41, "FAQ 4")
ecrit("6² = 36 et 4² + 5² = 16 + 25 = 41", faq, "FAQ 4")
ok(arrondi(math.sqrt(50), 1) == F("7.1") and arrondi(math.sqrt(50), 2) == F("7.07")
   and arrondi(math.sqrt(40), 1) == F("6.3") and arrondi(math.sqrt(40), 2) == F("6.32"), "FAQ 5")
ecrit("√50 ≈ 7,07 s’arrondit à 7,1 et √40 ≈ 6,32 s’arrondit à 6,3", faq, "FAQ 5")
ok(35 ** 2 + 12 ** 2 == 1225 + 144 == 1369 == 37 ** 2 and F(127) / F("2.54") == 50, "FAQ 6")
ecrit("d² = 1 225 + 144 = 1 369, donc d = 37 cm", faq, "FAQ 6")
ecrit("127 cm font 50 pouces", faq, "FAQ 6")
for nombre in ("9 + 16", "676", "841", "16 + 25", "7{,}07", "1\\,369", "127"):
    ok(nombre not in CORPS, f"la FAQ reprend un calcul des exercices : {nombre}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES


def d(P, Q):
    return math.dist(P, Q)


def proche(a, b):
    return abs(a - float(b)) < 1e-9


def droit_en(V, P, Q):
    return abs((P[0] - V[0]) * (Q[0] - V[0]) + (P[1] - V[1]) * (Q[1] - V[1])) < 1e-9 * max(1, d(V, P) * d(V, Q))


def a_l_echelle(paires, quoi):
    """Les longueurs dessinées sont proportionnelles aux longueurs annoncées."""
    (P0, Q0), L0 = paires[0]
    s = d(P0, Q0) / float(L0)
    for (P, Q), L in paires:
        ok(proche(d(P, Q) / s, L), f"schéma {quoi} : longueur {float(L)} mal dessinée")


def angles_droits(pts, attendus, quoi):
    """Angle droit exactement aux sommets attendus (un triangle a au plus un angle droit)."""
    noms_ = list(pts)
    for i, v in enumerate(noms_):
        p, q = [noms_[j] for j in range(len(noms_)) if j != i]
        ok(droit_en(pts[v], pts[p], pts[q]) == (v in attendus), f"schéma {quoi} : angle en {v}")


# Ex1 : les quatre triangles, rectangles là où la page le dit, à l'échelle
A, B, C = FIG.ex1_abc(0.3)
angles_droits({"A": A, "B": B, "C": C}, "A", "Ex1 ABC")
a_l_echelle([((A, B), A1["AB"]), ((A, C), A1["AC"]), ((B, C), BC1)], "Ex1 ABC")
E, Fp, G = FIG.ex1_efg(0.3)
angles_droits({"E": E, "F": Fp, "G": G}, "F", "Ex1 EFG")
a_l_echelle([((E, Fp), E1["EF"]), ((E, G), E1["EG"]), ((Fp, G), FG1)], "Ex1 EFG")
Rr, S, T = FIG.ex1_rst(0.3)
angles_droits({"R": Rr, "S": S, "T": T}, "S", "Ex1 RST")
a_l_echelle([((Rr, S), R1["RS"]), ((S, T), R1["ST"]), ((Rr, T), float(RT1))], "Ex1 RST")
K, L, M = FIG.ex1_klm(0.3)
angles_droits({"K": K, "L": L, "M": M}, "L", "Ex1 KLM")
a_l_echelle([((K, L), K1["KL"]), ((K, M), K1["KM"]), ((L, M), float(LM1))], "Ex1 KLM")
ok(abs(K[1] - L[1]) > 0.1, "schéma Ex1 KLM : le triangle est bien tourné")
# Ex2 : DEF et JKL rectangles (en E, en K), GHI non rectangle ; I′ ; l'étagère
D_, E_, F_ = FIG.ex2_def(0.2)
angles_droits({"D": D_, "E": E_, "F": F_}, "E", "Ex2 DEF")
a_l_echelle([((D_, E_), D2["DE"]), ((E_, F_), D2["EF"]), ((D_, F_), D2["DF"])], "Ex2 DEF")
G_, H_, I_ = FIG.ex2_ghi(0.27)
angles_droits({"G": G_, "H": H_, "I": I_}, "", "Ex2 GHI")
a_l_echelle([((G_, H_), G2["GH"]), ((H_, I_), G2["HI"]), ((G_, I_), G2["GI"])], "Ex2 GHI")
Ip = FIG.ex2_ghi_angle_droit(G_, H_, I_)
ok(droit_en(H_, G_, Ip) and proche(d(H_, Ip), d(H_, I_)) and proche(d(G_, Ip) / d(G_, H_), float(GIp) / float(G2["GH"])), "schéma Ex2 : I′")
J_, K_, L_ = FIG.ex2_jkl(1.25)
angles_droits({"J": J_, "K": K_, "L": L_}, "K", "Ex2 JKL")
a_l_echelle([((J_, K_), J2["JK"]), ((K_, L_), J2["KL"]), ((J_, L_), J2["JL"])], "Ex2 JKL")
A, M, N = FIG.ex2_etagere_points()
ok(droit_en(A, M, N) and abs(M[0] - A[0]) < 1e-12 and abs(N[1] - A[1]) < 1e-12, "schéma Ex2 : mur vertical, étagère horizontale")
a_l_echelle([((A, M), ET["AM"]), ((A, N), ET["AN"]), ((M, N), ET["MN"])], "Ex2 étagère")
# Ex3 : échelle, écran, terrain
O, P, S = FIG.ex3_echelle_points()
ok(droit_en(O, P, S) and abs(O[1] - P[1]) < 1e-12, "schéma Ex3 : mur perpendiculaire au sol")
a_l_echelle([((P, S), ECH["PS"]), ((O, P), ECH["OP"]), ((O, S), OS3)], "Ex3 échelle")
A, B, C, D = FIG.ex3_ecran_points()
ok(all(droit_en(*x) for x in ((A, B, D), (B, A, C), (C, B, D), (D, A, C))), "schéma Ex3 : écran rectangle")
a_l_echelle([((A, B), ECR["AB"]), ((B, C), ECR["BC"]), ((A, C), float(AC3))], "Ex3 écran")
E, Fp, G, H = FIG.ex3_terrain_points()
ok(all(droit_en(*x) for x in ((E, Fp, H), (Fp, E, G), (G, Fp, H), (H, E, G))), "schéma Ex3 : terrain rectangle")
a_l_echelle([((E, Fp), TER["EF"]), ((Fp, G), TER["FG"]), ((E, G), EG3)], "Ex3 terrain")
# Ex4 : le massif
A, B, C, D = FIG.ex4_points()
ok(droit_en(A, B, D) and droit_en(B, C, D), "schéma Ex4 : angles droits en A (ABD) et en B (BCD)")
ok(not droit_en(C, B, D) and not droit_en(B, A, C), "schéma Ex4 : pas d'angle droit en B ni en C dans ABCD")
ok(droit_en(D, A, C), "schéma Ex4 : angle droit en D (conséquence des données : trapèze rectangle), non marqué")
a_l_echelle([((A, B), P4["AB"]), ((A, D), P4["AD"]), ((B, C), P4["BC"]), ((C, D), P4["CD"]), ((B, D), BD4)], "Ex4")

alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        "quatre-triangles-rectangles-abc-efg-rst-klm-longueur-a-calculer": ["AB = 6 cm", "AC = 8 cm", "EF = 5 cm", "EG = 13 cm",
                                                                            "RS = 4 cm", "ST = 7 cm", "KL = 6 cm", "KM = 9 cm"],
        "carres-construits-sur-les-cotes-36-plus-64-egale-100": ["36 + 64 = 100", "BC = 10 cm"],
        "cote-de-l-angle-droit-fg-egal-12-cm-hypotenuse-13-cm": ["169 − 25 = 144", "FG = √144 = 12 cm"],
        "hypotenuse-rt-racine-de-65-environ-8-1-cm": ["16 + 49 = 65", "RT = √65 ≈ 8,1 cm"],
        "cote-lm-racine-de-45-environ-6-7-cm-triangle-tourne": ["81 − 36 = 45", "LM = √45 ≈ 6,7 cm"],
        "trois-triangles-def-ghi-jkl-sont-ils-rectangles": ["8, 15 et 17", "7, 8 et 11", "2, 2,1 et 2,9"],
        "etagere-fixee-au-mur-60-cm-80-cm-et-1-m": ["60 cm", "80 cm", "1 m"],
        "reciproque-de-pythagore-triangle-def-rectangle-en-e": ["DF² = 289", "64 + 225 = 289", "rectangle en E"],
        "triangle-ghi-pas-rectangle-121-different-de-113": ["GI² = 121", "49 + 64 = 113", "121 ≠ 113", "√113 ≈ 10,6 cm"],
        "triangle-jkl-rectangle-en-k-8-41-egal-4-plus-4-41": ["2,9² = 8,41", "4 + 4,41 = 8,41", "rectangle en K"],
        "etagere-perpendiculaire-au-mur-60-80-100-cm": ["MN = 100 cm", "3 600 + 6 400 = 10 000", "rectangle en A"],
        "echelle-de-5-m-contre-un-mur-pied-a-1-4-m": ["5 m", "1,4 m"],
        "ecran-de-television-80-cm-sur-45-cm-diagonale": ["80 cm", "45 cm", "1 pouce = 2,54 cm"],
        "terrain-rectangulaire-120-m-sur-50-m-raccourci-en-diagonale": ["120 m sur 50 m"],
        "hauteur-atteinte-par-l-echelle-4-8-m": ["25 − 1,96 = 23,04", "OS = √23,04 = 4,8 m"],
        "diagonale-de-l-ecran-91-8-cm-soit-36-pouces": ["6 400 + 2 025 = 8 425", "AC ≈ 91,8 cm", "91,8 ÷ 2,54 ≈ 36 pouces"],
        "diagonale-du-terrain-130-m-gain-de-40-m": ["14 400 + 2 500 = 16 900", "EG = 130 m", "120 + 50 = 170 m", "40 m de moins"],
        "massif-de-fleurs-abcd-triangle-abd-rectangle-en-a": ["AB = 9 m", "AD = 12 m", "BC = 20 m", "CD = 25 m", "rectangle en A"],
        "diagonale-bd-egale-15-m-dans-le-triangle-abd": ["81 + 144 = 225", "BD = √225 = 15 m"],
        "triangle-bcd-rectangle-en-b-625-egal-225-plus-400": ["CD² = 625", "225 + 400 = 625", "rectangle en B"],
        "perimetre-du-massif-66-m-7-rouleaux-de-bordure": ["9 + 20 + 25 + 12 = 66 m", "66 ÷ 10 = 6,6", "7 rouleaux"],
        "aire-du-massif-54-plus-150-egale-204-m2": ["9 × 12 ÷ 2 = 54 m²", "15 × 20 ÷ 2 = 150 m²", "54 + 150 = 204 m²"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")
# ce que les schémas écrivent
for nom_, frag in {
        "carres-construits-sur-les-cotes-36-plus-64-egale-100": ["$AB^2 = 6^2 = 36$", "$AC^2 = 8^2 = 64$", "$BC^2 = 36 + 64 = 100$", "= 10$ cm"],
        "cote-de-l-angle-droit-fg-egal-12-cm-hypotenuse-13-cm": ["$FG^2 = 169 - 25 = 144$", "= 12$ cm"],
        "hypotenuse-rt-racine-de-65-environ-8-1-cm": ["16 + 49 = 65$", "\\approx 8{,}1$ cm"],
        "cote-lm-racine-de-45-environ-6-7-cm-triangle-tourne": ["81 - 36 = 45$", "\\approx 6{,}7$ cm"],
        "reciproque-de-pythagore-triangle-def-rectangle-en-e": ["$DF^2 = 17^2 = 289$", "64 + 225 = 289$", "rectangle en $E$"],
        "triangle-ghi-pas-rectangle-121-different-de-113": ["$GI^2 = 11^2 = 121$", "49 + 64 = 113$", "$121 \\neq 113$", "\\approx 10{,}6$"],
        "triangle-jkl-rectangle-en-k-8-41-egal-4-plus-4-41": ["2{,}9^2 = 8{,}41$", "4 + 4{,}41 = 8{,}41$", "rectangle en $K$"],
        "etagere-perpendiculaire-au-mur-60-80-100-cm": ["$MN = 100$ cm", "10\\,000$", "angle droit en $A$"],
        "hauteur-atteinte-par-l-echelle-4-8-m": ["25 - 1{,}96 = 23{,}04$", "= 4{,}8$ m"],
        "diagonale-de-l-ecran-91-8-cm-soit-36-pouces": ["6\\,400 + 2\\,025$", "\\approx 91{,}8$ cm", "\\approx 36$ pouces"],
        "diagonale-du-terrain-130-m-gain-de-40-m": ["= 16\\,900$", "= 130$ m", "= 170$ m", "170 - 130 = 40$ m"],
        "diagonale-bd-egale-15-m-dans-le-triangle-abd": ["81 + 144 = 225$", "= 15$ m"],
        "triangle-bcd-rectangle-en-b-625-egal-225-plus-400": ["$CD^2 = 25^2 = 625$", "225 + 400 = 625$", "rectangle en $B$"],
        "perimetre-du-massif-66-m-7-rouleaux-de-bordure": ["9 + 20 + 25 + 12 = 66$ m", "$66 \\div 10 = 6{,}6$", "$7$ rouleaux"],
        "aire-du-massif-54-plus-150-egale-204-m2": ["= 54$ m²", "= 150$ m²", "$54 + 150 = 204$ m²"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
# relations écrites dans les schémas : recalculées comme celles de la page
noms = [f["nom"] for f in INFO["figures"]]
for i, nom_ in enumerate(noms[:-1]):
    k = 1 if i < 5 else 2 if i < 11 else 3 if i < 17 else 4
    avant = nb_relations
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[nom_])), CTX[k], f"schéma {nom_}")
    if re.search(r"\^2|\\neq|\\div", figs[nom_]):
        ok(nb_relations > avant, f"schéma {nom_} : aucune relation recalculée")
# les schémas des énoncés ne donnent pas la réponse
ENONCES = {"quatre-triangles-rectangles-abc-efg-rst-klm-longueur-a-calculer": ["10", "12", "\\sqrt", "8{,}1", "6{,}7", "65", "45", "^2"],
           "trois-triangles-def-ghi-jkl-sont-ils-rectangles": ["rectangle", "289", "121", "113", "8{,}41", "\\neq", "^2"],
           "etagere-fixee-au-mur-60-cm-80-cm-et-1-m": ["100", "10\\,000", "rectangle", "perpendiculaire", "droit", "^2"],
           "echelle-de-5-m-contre-un-mur-pied-a-1-4-m": ["4{,}8", "23{,}04", "\\sqrt", "^2"],
           "ecran-de-television-80-cm-sur-45-cm-diagonale": ["91", "36", "8\\,425", "\\sqrt", "^2"],
           "terrain-rectangulaire-120-m-sur-50-m-raccourci-en-diagonale": ["130", "170", "40", "16\\,900", "\\sqrt", "^2"],
           "massif-de-fleurs-abcd-triangle-abd-rectangle-en-a": ["15", "625", "66", "204", "rouleau", "^2", "rectangle en"]}


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


for nom_, interdits in ENONCES.items():
    affiche = textes_affiches(figs[nom_])
    ok(len(affiche) > 20, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in affiche, f"le schéma de l'énoncé {nom_} donne « {x_} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
# les données des énoncés sont écrites sur les schémas des énoncés
for nom_, frag in {noms[0]: ["$6$", "$8$", "$5$", "$13$", "$4$", "$7$", "$9$"],
                   noms[5]: ["$8$", "$15$", "$17$", "$7$", "$11$", "$2$", "$2{,}1$", "$2{,}9$"],
                   noms[6]: ["$60$ cm", "$80$ cm", "$1$ m"],
                   noms[11]: ["$5$ m", "$1{,}4$ m"],
                   noms[12]: ["$80$ cm", "$45$ cm", "2{,}54$ cm"],
                   noms[13]: ["$120$ m", "$50$ m"],
                   noms[17]: ["$9$ m", "$12$ m", "$20$ m", "$25$ m"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"données du schéma {nom_}")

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
ok("brevet" not in TEXTE.lower(), "pas de « brevet » avant la 3e")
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
retour = (FRONT / "contenu" / "exercices-corriges" / "thales-3e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/pythagore-4e"' in retour, "lien retour depuis thales-3e")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"][0] == "4e/theoreme-de-pythagore", "chapitre principal en premier (redirection de l'ancienne page)")
ok("4e/carres-et-racines-carrees" not in INFO["chapitresLies"], "le chapitre « carrés et racines carrées » reste redirigé vers sa table")
ok(INFO["section"] == "4e" and INFO["niveaux"] == ["Collège"], "classe et niveau")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_noms} avec des longueurs nommées, "
      f"{nb_differents} « ≠ » et {nb_arrondis} arrondis), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
