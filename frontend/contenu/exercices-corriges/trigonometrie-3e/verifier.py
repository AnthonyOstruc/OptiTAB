# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de trigonométrie : 3e ».

    python -X utf8 contenu/exercices-corriges/trigonometrie-3e/verifier.py

1. Recalcule par le calcul formel (sympy, 50 chiffres) chaque relation écrite
   dans la page, y compris celles qui contiennent des longueurs nommées (AB,
   D'H…), des angles nommés (l'angle ABC écrit avec \\widehat), des cosinus,
   sinus et tangentes en degrés et les touches inverses de la calculatrice :
   chaque nom est remplacé par sa valeur dans l'exercice où il est écrit, ce
   qui contrôle chaque égalité, chaque « ≠ », chaque inégalité et chaque
   arrondi (« ≈ 9,2 » doit être l'arrondi exact au dixième).
2. Refait chaque réponse par un calcul indépendant (module math, à partir des
   données de figures/figures.py), ainsi que les erreurs fréquentes annoncées
   et la FAQ.
3. Contrôle les schémas : triangles à l'échelle, angles droits là où la page
   les place (et seulement là), angles de la bonne mesure (y compris chaque arc
   dessiné), ce qu'ils écrivent est ce que dit la page, et ceux des énoncés ne
   donnent pas la réponse.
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


def affiche(x, d):
    """Ce qu'affiche la calculatrice, coupé à d décimales (9,192… pour 12 cos 40°)."""
    return f"{math.floor(float(x) * 10 ** d) / 10 ** d:.{d}f}"


def R(x):
    x = F(x)
    return sp.Rational(x.numerator, x.denominator)


# fonctions en degrés, exactes (sympy) et numériques (math)
def cosd(x):
    return sp.cos(x * sp.pi / 180)


def sind(x):
    return sp.sin(x * sp.pi / 180)


def tand(x):
    return sp.tan(x * sp.pi / 180)


def acosd(x):
    return sp.acos(x) * 180 / sp.pi


def asind(x):
    return sp.asin(x) * 180 / sp.pi


def atand(x):
    return sp.atan(x) * 180 / sp.pi


def c(x):
    return math.cos(math.radians(x))


def s(x):
    return math.sin(math.radians(x))


def t_(x):
    return math.tan(math.radians(x))


def ac(x):
    return math.degrees(math.acos(x))


def as_(x):
    return math.degrees(math.asin(x))


def at(x):
    return math.degrees(math.atan(x))


# ---------------------------------------------------------------- données (figures.py) et contextes exacts
A1, D1, G1, K1 = FIG.EX1_ABC, FIG.EX1_DEF, FIG.EX1_GHI, FIG.EX1_KLM
P2, S2, V2, E2 = FIG.EX2_PQR, FIG.EX2_STU, FIG.EX2_VWX, FIG.EX2_EFG
ECH, ARB, RAM, TOI = FIG.EX3_ECHELLE, FIG.EX3_ARBRE, FIG.EX3_RAMPE, FIG.EX3_TOIT
T4 = FIG.EX4
W = "^"   # préfixe des angles nommés dans les contextes : "^ABC" pour l'angle ABC

CTX_EX1 = {
    "BC": R(A1["BC"]), W + "ABC": A1["angle"], "AB": R(A1["BC"]) * cosd(A1["angle"]), "AC": R(A1["BC"]) * sind(A1["angle"]),
    "DF": R(D1["DF"]), W + "EDF": D1["angle"], "EF": R(D1["DF"]) * sind(D1["angle"]), "DE": R(D1["DF"]) * cosd(D1["angle"]),
    "GH": R(G1["GH"]), W + "HGI": G1["angle"], "HI": R(G1["GH"]) * tand(G1["angle"]), "GI": R(G1["GH"]) / cosd(G1["angle"]),
    "KL": R(K1["KL"]), W + "LKM": K1["angle"], "KM": R(K1["KL"]) / cosd(K1["angle"]), "LM": R(K1["KL"]) * tand(K1["angle"]),
}
EFp = sp.sqrt(R(E2["EG"]) ** 2 + R(E2["FG"]) ** 2)
CTX_EX2 = {
    "PQ": R(P2["PQ"]), "PR": R(P2["PR"]), "QR": sp.sqrt(R(P2["PR"]) ** 2 - R(P2["PQ"]) ** 2), W + "QPR": acosd(R(P2["PQ"]) / R(P2["PR"])),
    "TU": R(S2["TU"]), "SU": R(S2["SU"]), "ST": sp.sqrt(R(S2["SU"]) ** 2 - R(S2["TU"]) ** 2), W + "TSU": asind(R(S2["TU"]) / R(S2["SU"])),
    W + "TUS": 90 - asind(R(S2["TU"]) / R(S2["SU"])),
    "VW": R(V2["VW"]), "WX": R(V2["WX"]), "VX": sp.sqrt(R(V2["VW"]) ** 2 + R(V2["WX"]) ** 2), W + "WVX": atand(R(V2["WX"]) / R(V2["VW"])),
    W + "VXW": 90 - atand(R(V2["WX"]) / R(V2["VW"])), W + "VWX": 90,
    "EG": R(E2["EG"]), "FG": R(E2["FG"]), "EF": EFp, W + "FEG": atand(R(E2["FG"]) / R(E2["EG"])),
    W + "EFG": 90 - atand(R(E2["FG"]) / R(E2["EG"])),
}
RU3 = sp.sqrt(R(RAM["RT"]) ** 2 - R(RAM["TU"]) ** 2)
CTX_EX3 = {
    "PH": R(ECH["PH"]), W + "MPH": ECH["angle"], "MH": R(ECH["PH"]) * sind(ECH["angle"]), "PM": R(ECH["PH"]) * cosd(ECH["angle"]),
    "OA": R(ARB["OA"]), W + "AOS": ARB["angle"], "AS": R(ARB["OA"]) * tand(ARB["angle"]),
    "RT": R(RAM["RT"]), "TU": R(RAM["TU"]), "RU": RU3, W + "TRU": asind(R(RAM["TU"]) / R(RAM["RT"])),
    "KL": R(TOI["KL"]), "KI": R(TOI["KL"]) / 2, W + "NKI": TOI["angle"], "KN": R(TOI["KL"]) / 2 / cosd(TOI["angle"]),
    "IN": R(TOI["KL"]) / 2 * tand(TOI["angle"]),
}
DH4 = R(T4["depart"] - T4["arrivee"])
CTX_EX4 = {
    "DH": DH4, "HA": R(T4["HA"]), "DA": sp.sqrt(DH4 ** 2 + R(T4["HA"]) ** 2), W + "DAH": atand(DH4 / R(T4["HA"])),
    W + "ADH": 90 - atand(DH4 / R(T4["HA"])), W + "D'AH": T4["nouvel_angle"], "D'H": R(T4["HA"]) * tand(T4["nouvel_angle"]),
}
ok(len(CTX_EX1) == 16 and len(CTX_EX2) == 20 and len(CTX_EX3) == 16 and len(CTX_EX4) == 7,
   "contextes : un nom répété dans un exercice changerait de valeur")

# ---------------------------------------------------------------- 1. Relations (sympy)
TR = standard_transformations + (rationalize,)
FONCTIONS = {"sqrt": sp.sqrt, "cosd": cosd, "sind": sind, "tand": tand, "acosd": acosd, "asind": asind, "atand": atand}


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
    """Fragment LaTeX → expression sympy (angles et longueurs nommés remplacés par leur valeur), ou None."""
    e = e.strip().rstrip(".,")
    if not e:
        return None
    e = e.replace("^{\\circ}", "").replace("°", "")
    # chaque angle ou longueur nommé devient un jeton « nomK », relu par sympy avec sa valeur exacte
    cles = list(ctx)
    e = re.sub(r"\\widehat\{([^{}]*)\}", lambda m: f"(nom{cles.index(W + m.group(1))})" if W + m.group(1) in ctx else "§", e)
    for nom_ in sorted((k for k in ctx if not k.startswith(W)), key=len, reverse=True):
        e = re.sub(rf"(?<![A-Za-z\\']){re.escape(nom_)}(?![A-Za-z'′])", f"(nom{cles.index(nom_)})", e)
    try:
        e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
             .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
        for f_ in ("cos", "sin", "tan"):
            e = e.replace(f"\\{f_}^{{-1}}", f"a{f_}d").replace(f"\\{f_}", f"{f_}d")
        e = commande(e, r"\\d?frac", 2, "(({0})/({1}))")
        e = commande(e, r"\\sqrt", 1, "sqrt(({0}))")
        e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    except (ValueError, IndexError):
        return None
    reste = re.sub(r"nom\d+", "", e)
    for f_ in sorted(FONCTIONS, key=len, reverse=True):
        reste = reste.replace(f_, "")
    if "\\" in e or "{" in e or re.search(r"[A-Za-z]", reste):
        return None
    if not re.fullmatch(r"[\w.\s+\-*/()]+", e):
        return None
    try:
        return parse_expr(e, local_dict={**FONCTIONS, **{f"nom{i}": sp.sympify(ctx[k]) for i, k in enumerate(cles)}}, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


def nul(x):
    return abs(sp.N(x, 50)) < sp.Float("1e-40")


OPS = r"(=|<|>|\\approx|\\neq)"
nb_relations = nb_differents = nb_noms = nb_arrondis = nb_trigo = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (8{,}1 → 1 ; 36 → 0 ; 56{,}3° → 1), None sinon."""
    texte = texte.replace("^{\\circ}", "").replace("°", "")
    m = re.fullmatch(r"\s*-?\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
    return (len(m.group(2)) if m.group(2) else 0) if m else None


def relations_seg(seg, ctx, ou):
    """Contrôle chaque relation d'un segment ; renvoie le nombre de relations recalculées."""
    global nb_relations, nb_differents, nb_noms, nb_arrondis, nb_trigo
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
        if re.search(r"[A-Z]{2}|\\widehat", textes[i] + textes[i + 1]):
            nb_noms += 1
        if re.search(r"\\(cos|sin|tan)", textes[i] + textes[i + 1]):
            nb_trigo += 1
        quoi = f"{ou} : {textes[i].strip()} {op} {textes[i + 1].strip()}"
        if op == "=":
            ok(nul(a - b), f"égalité fausse, {quoi} ({float(a)} ≠ {float(b)})")
        elif op == r"\neq":
            nb_differents += 1
            ok(not nul(a - b), f"« ≠ » faux, {quoi}")
        elif op == r"\approx":
            d = decimales(textes[i + 1])
            ok(d is not None, f"valeur approchée sans nombre arrondi à droite, {quoi}")
            if d is not None:
                nb_arrondis += 1
                ok(not nul(a - b) and b.is_Rational and arrondi(float(sp.N(a, 30)), d) == F(int(b.p), int(b.q)),
                   f"arrondi faux, {quoi} (valeur {float(a):.5f})")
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
ok(nb_relations >= 160, f"seulement {nb_relations} relations recalculées dans la page")
ok(nb_noms >= 110, f"seulement {nb_noms} relations avec des longueurs ou des angles nommés dans la page")
ok(nb_trigo >= 72, f"seulement {nb_trigo} relations avec cos, sin ou tan dans la page")
ok(nb_differents >= 4, "les « ≠ » des erreurs fréquentes (Ex1 Q2 et Q3, Ex2 Q1 et Q2)")
ok(nb_arrondis >= 46, f"seulement {nb_arrondis} arrondis contrôlés dans la page")
# chaque « ≈ » de la page est suivi d'un nombre (et chaque arrondi annoncé est contrôlé ci-dessus)
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():
        ok(decimales(m.group(1).split("\n")[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")
# pas d'angle en radians : chaque cos, sin, tan d'une mesure porte le signe degré
for m in re.finditer(r"\\(cos|sin|tan)\((\d[^)]*)\)", CORPS):
    ok("°" in m.group(2), f"angle sans degré : {m.group(0)}")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée (module math)
AB1 = float(A1["BC"]) * c(A1["angle"])
EF1 = float(D1["DF"]) * s(D1["angle"])
HI1 = float(G1["GH"]) * t_(G1["angle"])
KM1 = float(K1["KL"]) / c(K1["angle"])
ok(arrondi(AB1, 1) == F("9.2") and affiche(AB1, 3) == "9.192" and AB1 < A1["BC"], "Ex1 Q1 : AB ≈ 9,2")
ok(12 * math.cos(40) < 0 and round(12 * math.cos(40)) == -8, "Ex1 Q1 : erreur en radians ≈ −8")
ecrit("environ $-8$", erreur(1, 1), "Ex1 Q1 : erreur")
ecrit("$AB \\approx 9{,}2$ cm", resultat(1, 1), "Ex1 Q1")
ok(arrondi(EF1, 1) == F("3.5") and arrondi(float(D1["DF"]) * c(D1["angle"]), 1) == F("6.6"), "Ex1 Q2 : 3,5 et erreur 6,6")
ecrit("$EF \\approx 3{,}5$ cm", resultat(1, 2), "Ex1 Q2")
ok(arrondi(HI1, 1) == F("7.7") and arrondi(float(G1["GH"]) / t_(G1["angle"]), 1) == F("4.7") and HI1 > G1["GH"], "Ex1 Q3 : 7,7 et erreur 4,7")
ecrit("$HI \\approx 7{,}7$ cm", resultat(1, 3), "Ex1 Q3")
ok(arrondi(KM1, 1) == F("5.7") and arrondi(float(K1["KL"]) * c(K1["angle"]), 1) == F("4.0") and float(K1["KL"]) * c(K1["angle"]) < K1["KL"],
   "Ex1 Q4 : 5,7 et erreur 4,0 < 4,8")
ecrit("$KM \\approx 5{,}7$ cm", resultat(1, 4), "Ex1 Q4")
QPR = ac(float(P2["PQ"] / P2["PR"]))
TSU = as_(float(S2["TU"] / S2["SU"]))
WVX = at(float(V2["WX"] / V2["VW"]))
EF2 = math.hypot(float(E2["EG"]), float(E2["FG"]))
FEG = at(float(E2["FG"] / E2["EG"]))
ok(arrondi(QPR, 1) == F("56.3") and affiche(QPR, 2) == "56.25" and P2["PR"] / P2["PQ"] > 1, "Ex2 Q1 : 56,3° et 9/5 > 1")
ecrit("$\\widehat{QPR} \\approx 56{,}3°$", resultat(2, 1), "Ex2 Q1")
ok(arrondi(TSU, 1) == F("35.7") and arrondi(90 - TSU, 1) == F("54.3") and arrondi(ac(float(S2["TU"] / S2["SU"])), 1) == F("54.3"),
   "Ex2 Q2 : 35,7° et erreur 54,3°")
ecrit("$\\widehat{TSU} \\approx 35{,}7°$", resultat(2, 2), "Ex2 Q2")
ok(arrondi(WVX, 1) == F("32.0") and affiche(WVX, 3) == "32.005" and arrondi(90 - WVX, 1) == F("58.0"), "Ex2 Q3 : 32,0° et 58,0°")
ecrit("$\\widehat{WVX} \\approx 32{,}0°$ et $\\widehat{VXW} \\approx 58{,}0°$", resultat(2, 3), "Ex2 Q3")
ok(F(E2["EG"]) ** 2 + F(E2["FG"]) ** 2 == F("53.29") == F("7.3") ** 2, "Ex2 Q4 : EF = 7,3 exactement")
ok(arrondi(FEG, 1) == F("48.9") and arrondi(ac(float(E2["EG"]) / EF2), 1) == F("48.9") and arrondi(90 - FEG, 1) == F("41.1"),
   "Ex2 Q4 : 48,9° (tangente et cosinus) et erreur 41,1°")
ecrit("$EF = 7{,}3$ cm et $\\widehat{FEG} \\approx 48{,}9°$", resultat(2, 4), "Ex2 Q4")
MH3 = float(ECH["PH"]) * s(ECH["angle"])
AS3 = float(ARB["OA"]) * t_(ARB["angle"])
TRU = as_(float(RAM["TU"] / RAM["RT"]))
KN3 = float(TOI["KL"]) / 2 / c(TOI["angle"])
ok(arrondi(MH3, 2) == F("4.23") and arrondi(float(ECH["PH"]) * c(ECH["angle"]), 2) == F("1.54"), "Ex3 Q1 : 4,23 m et erreur 1,54 m")
ecrit("$MH \\approx 4{,}23$ m", resultat(3, 1), "Ex3 Q1")
ok(arrondi(AS3, 2) == F("13.56") and arrondi(AS3 + float(ARB["yeux"]), 1) == F("15.2") and arrondi(AS3, 1) == F("13.6"), "Ex3 Q2 : 15,2 m et erreur 13,6 m")
ecrit("$AS + 1{,}6 \\approx 15{,}2$ m", resultat(3, 2), "Ex3 Q2")
ecrit("$13{,}6$ m", erreur(3, 2), "Ex3 Q2 : erreur")
ok(arrondi(TRU, 1) == F("20.1") and arrondi(at(float(RAM["TU"] / RAM["RT"])), 1) == F("19.0"), "Ex3 Q3 : 20,1° et erreur 19,0°")
ecrit("$\\widehat{TRU} \\approx 20{,}1°$", resultat(3, 3), "Ex3 Q3")
ok(arrondi(KN3, 2) == F("5.20") and arrondi(float(TOI["KL"]) / c(TOI["angle"]), 2) == F("10.39"), "Ex3 Q4 : 5,20 m et erreur 10,39 m")
ecrit("$KN \\approx 5{,}20$ m", resultat(3, 4), "Ex3 Q4")
DH = float(T4["depart"] - T4["arrivee"])
DA4 = math.hypot(DH, float(T4["HA"]))
DAH = at(DH / float(T4["HA"]))
PENTE = F(T4["depart"] - T4["arrivee"]) / F(T4["HA"]) * 100
DpH = float(T4["HA"]) * t_(T4["nouvel_angle"])
ok(DH == 12 and arrondi(DA4, 1) == F("76.0") and arrondi(math.hypot(float(T4["depart"]), float(T4["HA"])), 1) == F("76.3"), "Ex4 Q1 : 76,0 m et erreur 76,3 m")
ecrit("$DA \\approx 76{,}0$ m", resultat(4, 1), "Ex4 Q1")
ok(arrondi(DAH, 1) == F("9.1") and arrondi(at(float(T4["HA"]) / DH), 1) == F("80.9"), "Ex4 Q2 : 9,1° et erreur 80,9°")
ecrit("$\\widehat{DAH} \\approx 9{,}1°$", resultat(4, 2), "Ex4 Q2")
lo, hi = FIG.EX4_PENTE
ok(PENTE == 16 and not (lo <= PENTE <= hi), "Ex4 Q3 : 16 %, non conforme")
ecrit("**pas conforme**", resultat(4, 3), "Ex4 Q3")
ecrit(f"entre ${lo}\\,\\%$ et ${hi}\\,\\%$", enonce(4), "Ex4 : règlement")
ok(arrondi(12 / 76, 3) == F("0.158") and arrondi(1200 / 76, 1) == F("15.8") and arrondi(DH / DA4 * 100, 1) == F("15.8"), "Ex4 Q3 : erreur 15,8 %")
ok(arrondi(DpH, 3) == F("7.883") and arrondi(DpH + float(T4["arrivee"]), 2) == F("9.88"), "Ex4 Q4 : 9,88 m")
ok(lo < arrondi(DpH / float(T4["HA"]) * 100, 1) == F("10.5") < hi, "Ex4 Q4 : nouvelle pente 10,5 %, conforme")
ecrit("$2 + D'H \\approx 9{,}88$ m", resultat(4, 4), "Ex4 Q4")
ecrit("environ $10{,}5\\,\\%$", resultat(4, 4), "Ex4 Q4")
ecrit("est conforme", resultat(4, 4), "Ex4 Q4")
# Données des énoncés
for frag in ("$BC = 12$ cm", "$\\widehat{ABC} = 40°$", "$DF = 7{,}5$ cm", "$\\widehat{EDF} = 28°$", "$GH = 6$ cm", "$\\widehat{HGI} = 52°$",
             "$KL = 4{,}8$ cm", "$\\widehat{LKM} = 33°$", "rectangle en $A$", "rectangle en $E$", "rectangle en $H$", "rectangle en $L$"):
    ecrit(frag, enonce(1), "Ex1 : données")
for frag in ("$PQ = 5$ cm", "$PR = 9$ cm", "$TU = 3{,}5$ cm", "$SU = 6$ cm", "$VW = 8$ cm", "$WX = 5$ cm", "$EG = 4{,}8$ cm", "$FG = 5{,}5$ cm",
             "rectangle en $Q$", "rectangle en $T$", "rectangle en $W$", "rectangle en $G$"):
    ecrit(frag, enonce(2), "Ex2 : données")
for frag in ("de $4{,}5$ m", "$\\widehat{MPH} = 70°$", "à $18$ m", "à $1{,}6$ m", "$\\widehat{AOS} = 37°$", "de $3{,}2$ m", "$TU = 1{,}1$ m",
             "$KL = 9$ m", "angle de $30°$"):
    ecrit(frag, enonce(3), "Ex3 : données")
for frag in ("à $14$ m du sol", "à $2$ m du sol", "distants de $75$ m", "angle de $6°$"):
    ecrit(frag, enonce(4), "Ex4 : données")

# FAQ (exemples différents de ceux des exercices et des formulaires liés)
faq = " ".join(r for _, r in INFO["faq"])
ok(arrondi(20 * c(25), 1) == F("18.1"), "FAQ 2")
ecrit("20 × cos(25°) ≈ 18,1 cm", faq, "FAQ 2")
ok(arrondi(as_(0.4), 1) == F("23.6"), "FAQ 3")
ecrit("si sin(x) = 0,4, alors x ≈ 23,6°", faq, "FAQ 3")
ok(arrondi(5 / s(42), 1) == F("7.5") and 5 / s(42) > 5, "FAQ 4")
ecrit("h = 5 ÷ sin(42°) ≈ 7,5 cm", faq, "FAQ 4")
ok(F(6, 80) == F("0.075") and arrondi(at(0.075), 1) == F("4.3") and at(1) == 45, "FAQ 5")
ecrit("6 ÷ 80 = 0,075, soit 7,5 %", faq, "FAQ 5")
ecrit("tan⁻¹(0,075) ≈ 4,3°", faq, "FAQ 5")
ok(F(9, 41) ** 2 + F(40, 41) ** 2 == 1 and 41 ** 2 == 1681 and 1681 - 81 == 1600, "FAQ 6")
ecrit("1 − 81/1 681 = 1 600/1 681", faq, "FAQ 6")
for nombre in ("cos(25", "sin(42", "0{,}075", "1\\,681", "9/41", "{9}{41}", "18{,}1", "23{,}6"):
    ok(nombre not in CORPS, f"la FAQ reprend un calcul des exercices : {nombre}")
for page in ("formulaires/pythagore-thales-trigonometrie", "formulaires/trigonometrie", "tables/table-trigonometrique"):
    autre = (FRONT / "contenu" / page / "formulaire.md").read_text(encoding="utf-8")
    for x_ in ("18,1", "23,6", "7,5 cm", "4,3°", "1 681", "9/41", "9{,}2", "3{,}5$ cm", "7{,}7", "5{,}7", "56{,}3", "35{,}7", "48{,}9", "53{,}29",
               "4{,}23", "15{,}2", "20{,}1", "5{,}20", "5\\,769", "76{,}0", "9{,}1"):
        ok(x_ not in autre, f"exemple déjà présent dans {page} : {x_}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES


def d(P, Q):
    return math.dist(P, Q)


def proche(a, b, tol=1e-9):
    return abs(float(a) - float(b)) < tol


def droit_en(V, P, Q):
    return abs((P[0] - V[0]) * (Q[0] - V[0]) + (P[1] - V[1]) * (Q[1] - V[1])) < 1e-9 * max(1, d(V, P) * d(V, Q))


def angle(V, P, Q):
    """Mesure en degrés de l'angle PVQ."""
    u, v = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))


def a_l_echelle(paires, quoi):
    """Les longueurs dessinées sont proportionnelles aux longueurs annoncées."""
    (P0, Q0), L0 = paires[0]
    k = d(P0, Q0) / float(L0)
    for (P, Q), L in paires:
        ok(proche(d(P, Q) / k, L), f"schéma {quoi} : longueur {float(L)} mal dessinée")


def angles_droits(pts, attendus, quoi):
    """Angle droit exactement aux sommets attendus (un triangle a au plus un angle droit)."""
    noms_ = list(pts)
    for i, v in enumerate(noms_):
        p, q = [noms_[j] for j in range(len(noms_)) if j != i]
        ok(droit_en(pts[v], pts[p], pts[q]) == (v in attendus), f"schéma {quoi} : angle en {v}")


# Ex1 : rectangles là où la page le dit, angle de la bonne mesure, longueurs à l'échelle
A, B, C = FIG.ex1_abc(1)
angles_droits({"A": A, "B": B, "C": C}, "A", "Ex1 ABC")
ok(proche(angle(B, A, C), A1["angle"]) and proche(d(B, C), A1["BC"]), "schéma Ex1 ABC : 40° et BC = 12")
a_l_echelle([((B, C), A1["BC"]), ((A, B), AB1)], "Ex1 ABC")
D, E, Fp = FIG.ex1_def(1)
angles_droits({"D": D, "E": E, "F": Fp}, "E", "Ex1 DEF")
ok(proche(angle(D, E, Fp), D1["angle"]) and proche(d(D, Fp), D1["DF"]) and proche(d(E, Fp), EF1), "schéma Ex1 DEF : 28°, DF et EF")
Gp, H, I = FIG.ex1_ghi(1)
angles_droits({"G": Gp, "H": H, "I": I}, "H", "Ex1 GHI")
ok(proche(angle(Gp, H, I), G1["angle"]) and proche(d(Gp, H), G1["GH"]) and proche(d(H, I), HI1), "schéma Ex1 GHI : 52°, GH et HI")
K, L, M = FIG.ex1_klm(1)
angles_droits({"K": K, "L": L, "M": M}, "L", "Ex1 KLM")
ok(proche(angle(K, L, M), K1["angle"]) and proche(d(K, L), K1["KL"]) and proche(d(K, M), KM1), "schéma Ex1 KLM : 33°, KL et KM")
ok(abs(K[1] - L[1]) > 0.5, "schéma Ex1 KLM : le triangle est bien tourné")
# Ex2
P, Q, Rr = FIG.ex2_pqr(1)
angles_droits({"P": P, "Q": Q, "R": Rr}, "Q", "Ex2 PQR")
ok(proche(d(P, Q), P2["PQ"]) and proche(d(P, Rr), P2["PR"]) and proche(angle(P, Q, Rr), QPR), "schéma Ex2 PQR")
S, T, U = FIG.ex2_stu(1)
angles_droits({"S": S, "T": T, "U": U}, "T", "Ex2 STU")
ok(proche(d(T, U), S2["TU"]) and proche(d(S, U), S2["SU"]) and proche(angle(S, T, U), TSU), "schéma Ex2 STU")
V, Wp, X = FIG.ex2_vwx(1)
angles_droits({"V": V, "W": Wp, "X": X}, "W", "Ex2 VWX")
ok(proche(d(V, Wp), V2["VW"]) and proche(d(Wp, X), V2["WX"]) and proche(angle(V, Wp, X), WVX) and proche(angle(X, Wp, V), 90 - WVX), "schéma Ex2 VWX")
E, Fp, G = FIG.ex2_efg(1)
angles_droits({"E": E, "F": Fp, "G": G}, "G", "Ex2 EFG")
ok(proche(d(E, G), E2["EG"]) and proche(d(Fp, G), E2["FG"]) and proche(d(E, Fp), F("7.3")) and proche(angle(E, Fp, G), FEG), "schéma Ex2 EFG")
bis = FIG.bissectrice(E, G, Fp)
ok(proche(bis[0], 0) and proche(bis[1], -1), "schéma Ex2 EFG : bissectrice de l'angle en E verticale (la mesure y tient)")
# Ex3
P, M, H = FIG.echelle_pts(1, 0)
angles_droits({"P": P, "M": M, "H": H}, "M", "Ex3 échelle")
ok(proche(P[1], M[1]) and proche(M[0], H[0]) and proche(d(P, H), ECH["PH"]) and proche(angle(P, M, H), ECH["angle"]),
   "schéma Ex3 : sol horizontal, mur vertical, échelle de 4,5 m à 70°")
O, A, S = FIG.arbre_pts(1, 0)
angles_droits({"O": O, "A": A, "S": S}, "A", "Ex3 arbre")
ok(proche(O[1], ARB["yeux"]) and proche(A[1], O[1]) and proche(d(O, A), ARB["OA"]) and proche(angle(O, A, S), ARB["angle"])
   and proche(d(A, S), AS3) and proche(S[1], AS3 + float(ARB["yeux"])), "schéma Ex3 : arbre, yeux à 1,6 m, 18 m, 37°")
Rr, U, T = FIG.rampe_pts(1, 0, 0)
angles_droits({"R": Rr, "U": U, "T": T}, "U", "Ex3 rampe")
ok(proche(Rr[1], U[1]) and proche(d(Rr, T), RAM["RT"]) and proche(d(U, T), RAM["TU"]) and proche(angle(Rr, U, T), TRU), "schéma Ex3 : rampe")
K, L, N, I = FIG.toit_pts(1, 0, 0)
ok(proche(K[1], L[1]) and proche(d(K, L), TOI["KL"]) and proche(d(K, N), d(L, N)) and proche(d(K, I), d(I, L)) and droit_en(I, K, N)
   and proche(angle(K, L, N), TOI["angle"]) and proche(angle(L, K, N), TOI["angle"]) and proche(d(K, N), KN3), "schéma Ex3 : toit isocèle à 30°")
# Ex4 : même échelle sur les deux axes (1 m → 1 mm), triangle DHA rectangle en H
D, H, A = FIG.tyro_pts()
ok(proche(D[1], T4["depart"] * FIG.S4) and proche(H[1], T4["arrivee"] * FIG.S4) and proche(A[1], H[1]) and proche(D[0], H[0])
   and proche(d(H, A), T4["HA"] * FIG.S4) and droit_en(H, D, A) and proche(angle(A, H, D), DAH), "schéma Ex4 : tyrolienne à l'échelle")
ecrit(f"(0.000,{FIG.f2((float(T4['arrivee']) + DpH) * FIG.S4)})", figs["tyrolienne-nouveau-depart-angle-6-degres-9-88-m"], "schéma Ex4 Q4 : D′ à 9,88 m")
ok(FIG.S4 == 0.1, "schéma Ex4 : échelle annoncée 1 mm pour 1 m")


# chaque arc d'angle dessiné a la mesure de l'angle qu'il marque
def arcs(code):
    """Mesures des arcs tracés (lignes \\draw ; chaque arc est aussi rempli par une ligne \\fill, ignorée)."""
    return sorted(round(float(b) - float(a), 1) for ligne in code.splitlines() if ligne.startswith("\\draw")
                  for a, b in re.findall(r"arc\[start angle=(-?[\d.]+), end angle=(-?[\d.]+)", ligne))


noms = [f["nom"] for f in INFO["figures"]]
ARCS = {noms[0]: [40, 28, 52, 33], noms[1]: [40], noms[2]: [28], noms[3]: [52], noms[4]: [33],
        noms[5]: [QPR, TSU, WVX, FEG], noms[6]: [QPR], noms[7]: [TSU], noms[8]: [WVX, 90 - WVX], noms[9]: [FEG],
        noms[10]: [70, 37, TRU, 30, 30], noms[11]: [70], noms[12]: [37], noms[13]: [TRU], noms[14]: [30],
        noms[15]: [], noms[16]: [], noms[17]: [DAH], noms[18]: [], noms[19]: [T4["nouvel_angle"]]}
for nom_, attendus in ARCS.items():
    ok(arcs(figs[nom_]) == sorted(round(float(x), 1) for x in attendus), f"schéma {nom_} : arcs {arcs(figs[nom_])} au lieu de {attendus}")

alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        noms[0]: ["BC = 12 cm", "40°", "DF = 7,5 cm", "28°", "GH = 6 cm", "52°", "KL = 4,8 cm", "33°"],
        noms[1]: ["AB = 12 × cos(40°) ≈ 9,2 cm"], noms[2]: ["EF = 7,5 × sin(28°) ≈ 3,5 cm"], noms[3]: ["HI = 6 × tan(52°) ≈ 7,7 cm"],
        noms[4]: ["KM = 4,8 ÷ cos(33°) ≈ 5,7 cm"],
        noms[5]: ["PQ = 5 cm", "PR = 9 cm", "TU = 3,5 cm", "SU = 6 cm", "VW = 8 cm", "WX = 5 cm", "EG = 4,8 cm", "FG = 5,5 cm"],
        noms[6]: ["5/9", "56,3°"], noms[7]: ["3,5/6", "35,7°"], noms[8]: ["5/8", "32,0°", "58,0°"], noms[9]: ["√53,29 = 7,3 cm", "48,9°"],
        noms[10]: ["4,5 m", "70°", "37°", "18 m", "1,6 m", "3,2 m", "1,1 m", "9 m", "30°"],
        noms[11]: ["MH = 4,5 × sin(70°) ≈ 4,23 m"], noms[12]: ["AS = 18 × tan(37°) ≈ 13,56 m", "15,2 m"], noms[13]: ["1,1/3,2", "20,1°"],
        noms[14]: ["KI = 9 ÷ 2 = 4,5 m", "KN = 4,5 ÷ cos(30°) ≈ 5,20 m"], noms[15]: ["14 m", "2 m", "75 m"],
        noms[16]: ["DH = 14 − 2 = 12 m", "12² + 75² = 5 769", "DA ≈ 76,0 m"], noms[17]: ["12/75", "9,1°"],
        noms[18]: ["12/75 = 0,16", "16 %", "12 %"], noms[19]: ["D′H = 75 × tan(6°) ≈ 7,88 m", "2 + 7,88 = 9,88 m"]}.items():
    for a_txt in attendus:
        ecrit(a_txt, alts[nom_], f"texte de l'image {nom_}")
# ce que les schémas écrivent
for nom_, frag in {
        noms[1]: ["\\dfrac{AB}{12}", "$AB = 12 \\times \\cos(40^{\\circ})$", "$AB \\approx 9{,}2$"],
        noms[2]: ["\\dfrac{EF}{7{,}5}", "$EF = 7{,}5 \\times \\sin(28^{\\circ})$", "$EF \\approx 3{,}5$"],
        noms[3]: ["\\dfrac{HI}{6}", "$HI = 6 \\times \\tan(52^{\\circ})$", "$HI \\approx 7{,}7$"],
        noms[4]: ["\\dfrac{4{,}8}{KM}", "\\dfrac{4{,}8}{\\cos(33^{\\circ})}", "$KM \\approx 5{,}7$"],
        noms[6]: ["\\dfrac{5}{9}", "\\approx 56{,}3^{\\circ}"], noms[7]: ["\\dfrac{3{,}5}{6}", "\\approx 35{,}7^{\\circ}"],
        noms[8]: ["\\dfrac{5}{8}", "\\approx 32{,}0^{\\circ}", "\\approx 58{,}0^{\\circ}"],
        noms[9]: ["= 53{,}29$", "= 7{,}3$", "\\dfrac{5{,}5}{4{,}8}", "\\approx 48{,}9^{\\circ}"],
        noms[11]: ["\\dfrac{MH}{4{,}5}", "$MH \\approx 4{,}23$ m"], noms[12]: ["\\approx 13{,}56$ m", "\\approx 15{,}2$ m"],
        noms[13]: ["\\dfrac{1{,}1}{3{,}2}", "\\approx 20{,}1^{\\circ}"], noms[14]: ["4{,}5$ m", "\\approx 5{,}20$ m"],
        noms[16]: ["$DH = 14 - 2 = 12$ m", "= 5\\,769$", "\\approx 76{,}0$ m"], noms[17]: ["\\dfrac{12}{75}", "\\approx 9{,}1^{\\circ}"],
        noms[18]: ["= 0{,}16$", "16\\,\\%", "non conforme"], noms[19]: ["\\approx 7{,}88$ m", "2 + 7{,}88 = 9{,}88$ m"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
# relations écrites dans les schémas : recalculées comme celles de la page
for i, nom_ in enumerate(noms[:-1]):
    k = 1 if i < 5 else 2 if i < 10 else 3 if i < 15 else 4
    avant = nb_relations
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[nom_])), CTX[k], f"schéma {nom_}")
    if re.search(r"\\approx|\\dfrac", figs[nom_]) and nom_ not in (noms[0], noms[5], noms[10], noms[15]):
        ok(nb_relations > avant, f"schéma {nom_} : aucune relation recalculée")
# les schémas des énoncés ne donnent pas la réponse
ENONCES = {noms[0]: ["9{,}2", "3{,}5", "7{,}7", "5{,}7", "\\cos", "\\sin", "\\tan", "\\approx", "\\dfrac"],
           noms[5]: ["56", "35{,}7", "32", "58", "48{,}9", "7{,}3", "\\approx", "\\cos", "\\sin", "\\tan", "^{\\circ}"],
           noms[10]: ["4{,}23", "13{,}56", "15{,}2", "20{,}1", "5{,}20", "1{,}54", "\\approx", "\\sin", "\\tan", "\\cos"],
           noms[15]: ["12", "76", "9{,}1", "16", "9{,}88", "\\%", "\\approx", "\\tan"]}


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


for nom_, interdits in ENONCES.items():
    aff = textes_affiches(figs[nom_])
    ok(len(aff) > 20, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in aff, f"le schéma de l'énoncé {nom_} donne « {x_} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
# les données des énoncés sont écrites sur les schémas des énoncés
for nom_, frag in {noms[0]: ["$12$", "$7{,}5$", "$6$", "$4{,}8$", "$40^{\\circ}$", "$28^{\\circ}$", "$52^{\\circ}$", "$33^{\\circ}$"],
                   noms[5]: ["$5$", "$9$", "$3{,}5$", "$6$", "$8$", "$4{,}8$", "$5{,}5$"],
                   noms[10]: ["$4{,}5$ m", "$70^{\\circ}$", "$18$ m", "$1{,}6$ m", "$37^{\\circ}$", "$3{,}2$ m", "$1{,}1$ m", "$9$ m", "$30^{\\circ}$"],
                   noms[15]: ["$14$ m", "$2$ m", "$75$ m"]}.items():
    for x_ in frag:
        ecrit(x_, textes_affiches(figs[nom_]), f"données du schéma {nom_}")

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
    corr = exo(k).split("[CORRECTION]")[1]
    for q in range(1, 5):
        ok(re.search(r"\[IMAGE_\d+\]", question(k, q)) is not None, f"Ex{k} Q{q} : pas de schéma dans la correction")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == NB_EXOS, f"{NB_EXOS} exercices")
ok(re.search(rf"## Exercice {NB_EXOS} : Type brevet – .*\{{Collège\}}\n\n\*[^*]*· Type brevet ·", CORPS) is not None, "le dernier exercice doit être type brevet")
ok(CORPS.count("Type brevet") == 3, "« Type brevet » : titre, niveau, tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([n.strip() for _, n in niveaux] == ["Facile", "Moyen", "Moyen", "Type brevet"], "tableau des exercices")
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
for chemin in INFO["liees"]:
    ok(f"(/ressources-gratuites/{chemin}/)" in CORPS, f"page liée sans lien dans le texte : {chemin}")
retour = (FRONT / "contenu" / "exercices-corriges" / "thales-3e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/trigonometrie-3e"' in retour, "lien retour depuis thales-3e")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("'" not in json.dumps(INFO["figures"], ensure_ascii=False), "apostrophes typographiques (textes des images)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"][0] == "3e/trigonometrie-du-triangle-rectangle", "chapitre principal en premier (redirection de l'ancienne page)")
ok(INFO["section"] == "3e" and INFO["niveaux"] == ["Collège"], "classe et niveau")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_noms} avec des noms, "
      f"{nb_trigo} avec cos, sin ou tan, {nb_differents} « ≠ » et {nb_arrondis} arrondis), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
