# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de probabilités : 3e ».

    python -X utf8 contenu/exercices-corriges/probabilites-3e/verifier.py

1. Recalcule par le calcul formel (sympy, valeurs exactes) chaque relation
   écrite dans la page, y compris celles qui contiennent des probabilités
   nommées (P(R), P(\\overline{V}), P(RR)…), des fréquences (f, f_{10}…) ou
   l'inconnue x : chaque nom est remplacé par sa valeur dans la question où il
   est écrit, ce qui contrôle chaque égalité, chaque « ≠ », chaque inégalité et
   chaque arrondi.
2. Refait chaque réponse par un dénombrement indépendant : couples de deux
   dés, tirages de boules et de jetons numérotés, avec et sans remise,
   nombres premiers (sympy), fréquences tirées des données de figures/figures.py.
3. Contrôle les schémas : nombre de billes et de jetons de chaque couleur,
   secteurs de la roue à la bonne mesure, cases mises en valeur dans le
   tableau des sommes, probabilités des arbres, barres et points à l'échelle,
   textes écrits sur les schémas, et ceux des énoncés ne donnent pas la réponse.
4. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type brevet en dernier, pas d'outil).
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


# ---------------------------------------------------------------- 2. Dénombrements indépendants
# Ex1 : le sac, la roue, les cartes
SAC = FIG.EX1_SAC
nR, nV, nB = SAC.count("R"), SAC.count("V"), SAC.count("B")
ok((nR, nV, nB) == (5, 7, 8) and len(SAC) == 20 and set(SAC) == {"R", "V", "B"}, "Ex1 : 5 rouges, 7 vertes, 8 bleues")
P_R1 = F(nR, len(SAC))
P_V1 = F(nV, len(SAC))
P_nonV1 = F(len(SAC) - nV, len(SAC))
ok(P_R1 == F(1, 4) and P_nonV1 == F(13, 20) == 1 - P_V1 and F(nR, len(SAC) - nR) == F(5, 15), "Ex1 Q1-Q2 : 1/4, 13/20, erreur 5/15")
ROUE = dict(FIG.EX1_ROUE)
ok(sum(ROUE.values()) == 360 and ROUE == {"orange": 135, "rouge": 90, "bleu": 90, "vert": 45}, "Ex1 Q3 : secteurs de 135°, 90°, 90°, 45°")
P_vert = F(ROUE["vert"], 360)
ok(P_vert == F(1, 8) and ROUE["orange"] == 3 * ROUE["vert"] and P_vert != F(1, len(ROUE)), "Ex1 Q3 : 1/8 et erreur 1/4")
PREMIERS = [n for n in range(1, FIG.EX1_CARTES + 1) if sp.isprime(n)]
ok(PREMIERS == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29] and all(FIG.premier(n) == sp.isprime(n) for n in range(1, 31)), "Ex1 Q4 : nombres premiers")
P_prem = F(len(PREMIERS), FIG.EX1_CARTES)
ok(P_prem == F(1, 3) and F(len(PREMIERS) + 1, 30) == F(11, 30) and F(len(PREMIERS) - 1, 30) == F(9, 30), "Ex1 Q4 : 1/3, erreurs 11/30 et 9/30")
ok(sp.divisor_count(21) > 2 and sp.divisor_count(27) > 2 and sp.divisor_count(1) == 1, "Ex1 Q4 : 21, 27 et 1 ne sont pas premiers")

# Ex2 : deux dés, urne avec et sans remise (boules numérotées)
COUPLES = list(itertools.product(range(1, 7), repeat=2))
somme = {s: sum(1 for a, b in COUPLES if a + b == s) for s in range(2, 13)}
ok(len(COUPLES) == 36 and somme[7] == 6 and somme[8] == 5 and somme[4] == 3 and somme[2] == 1 and len(somme) == 11, "Ex2 : 36 couples, 6, 5, 3, 1 cases")
P7, P8, P4 = F(somme[7], 36), F(somme[8], 36), F(somme[4], 36)
ok(P7 == F(1, 6) and P8 > P4 and P4 == F(1, 12), "Ex2 Q1-Q2 : 1/6, 5/36 > 3/36")
ok(len({tuple(sorted(c)) for c in COUPLES if sum(c) == 8}) == 3, "Ex2 Q2 : erreur, 3 façons sans ordre")
BOULES = ["R1", "R2", "N"]
ok("".join(b[0] for b in BOULES) == FIG.EX2_URNE, "Ex2 : urne de 2 rouges et 1 noire")
avec = list(itertools.product(BOULES, repeat=2))
sans = list(itertools.permutations(BOULES, 2))
RR_avec = F(sum(1 for a, b in avec if a[0] == b[0] == "R"), len(avec))
RR_sans = F(sum(1 for a, b in sans if a[0] == b[0] == "R"), len(sans))
ok(len(avec) == 9 and len(sans) == 6 and RR_avec == F(4, 9) and RR_sans == F(1, 3) and RR_sans < RR_avec, "Ex2 Q3-Q4 : 4/9 et 1/3")
for remise, tirages in ((True, avec), (False, sans)):
    p1, p2 = FIG.proba_urne(remise)
    for (c1, c2), v in p2.items():
        chemins = F(sum(1 for a, b in tirages if a[0] == c1 and b[0] == c2), len(tirages))
        ok(p1[c1] * v == chemins, f"arbre de l'urne ({'avec' if remise else 'sans'} remise) : chemin {c1}{c2}")
    ok(sum(p1[c1] * v for (c1, _), v in p2.items()) == 1, "arbre de l'urne : la somme des chemins vaut 1")

# Ex3 : fréquences
LANCERS = FIG.EX3_LANCERS
FREQ = {n: F(k, n) for n, k in LANCERS}
ok(all(k <= n for n, k in LANCERS) and all(a[0] < b[0] and a[1] <= b[1] for a, b in zip(LANCERS, LANCERS[1:])), "Ex3 : effectifs cumulés croissants")
ok(FREQ[10] == F(3, 10) and FREQ[5000] == F("0.1676") and abs(FREQ[5000] - F(1, 6)) < F(1, 1000), "Ex3 Q1 : 0,3 et 0,1676, à moins de 0,001 de 1/6")
ok(arrondi(F(5000, 838), 2) == F("5.97"), "Ex3 Q1 : erreur 5,97")
# un dé équilibré peut donner ces nombres de 6 : écart à la moyenne de moins de 3 écarts types à chaque étape
ok(all(abs(k - n / 6) < 3 * math.sqrt(n * 5 / 36) for n, k in LANCERS), "Ex3 : données plausibles pour un dé équilibré")
nP, kP = FIG.EX3_PUNAISE
fP = F(kP, nP)
ok(fP == F("0.61") and FIG.EX3_PUNAISE_PREVISION * fP == 1830, "Ex3 Q3 : 0,61 et 1 830")
nT, kT = FIG.EX3_AUTRE_DE
fT = F(kT, nT)
ok(arrondi(fT, 3) == F("0.233") and FREQ[10] > fT > FREQ[50], "Ex3 Q4 : 0,233, entre les fréquences de Noé après 10 et 50 lancers")
ok(abs(kT - nT / 6) < 2 * math.sqrt(nT * 5 / 36), "Ex3 Q4 : 14 six sur 60 reste dans les écarts normaux d'un dé équilibré")

# Ex4 : la loterie
G4, N4 = len(FIG.EX4_GAGNANTS), FIG.EX4_NB
ok(G4 == 12 and N4 == 40 and max(FIG.EX4_GAGNANTS) < N4, "Ex4 : 12 gagnants sur 40")
PG = F(G4, N4)
ok(PG == F("0.3") and F(G4, N4 - G4) == F(12, 28), "Ex4 Q1 : 0,3 et erreur 12/28")
recette = FIG.EX4_PRIX * FIG.EX4_PARTIES
lots = FIG.EX4_PARTIES * PG
ok(recette == 400 and lots == 60 and lots * FIG.EX4_LOT == 300 and recette - lots * FIG.EX4_LOT == 100, "Ex4 Q2 : 400, 60, 300, 100")
xs = sp.solve(sp.Eq(sp.Rational(G4) / (N4 + sp.Symbol("x")), sp.Rational(1, 4)))
X4 = int(xs[0])
ok(xs == [8] and FIG.EX4_CIBLE == F(1, 4), "Ex4 Q3 : x = 8")
JETONS = ["G"] * FIG.EX4_FIN["G"] + ["P"] * FIG.EX4_FIN["P"]
paires = list(itertools.permutations(range(len(JETONS)), 2))
GG = F(sum(1 for a, b in paires if JETONS[a] == JETONS[b] == "G"), len(paires))
PP = F(sum(1 for a, b in paires if JETONS[a] == JETONS[b] == "P"), len(paires))
ok(len(paires) == 90 and GG == F(1, 15) and PP == F(42, 90) and 1 - PP == F(8, 15), "Ex4 Q4 : 90 issues, 1/15, 8/15")
ok(F(3, 10) ** 2 == F(9, 100) != GG, "Ex4 Q4 : erreur avec remise 9/100")

# ---------------------------------------------------------------- 1. Relations (sympy)
W = sp.Rational


def R(x):
    x = F(x)
    return W(x.numerator, x.denominator)


CTX_EX = {
    1: {"P(R)": P_R1, "P(V)": P_V1, "P(\\overline{V})": P_nonV1, "P(\\text{vert})": P_vert, "P(\\text{premier})": P_prem},
    2: {"P(7)": P7, "P(8)": P8, "P(4)": P4, "P(R)": F(FIG.EX2_URNE.count("R"), len(FIG.EX2_URNE))},
    3: {"f_{10}": FREQ[10], "f_{5\\,000}": FREQ[5000], "P(6)": F(1, 6), "f": fP},
    4: {"P(G)": PG, "x": X4, "P(GG)": GG, "P(PP)": PP},
}
CTX_Q = {(2, 3): {"P(RR)": RR_avec}, (2, 4): {"P(RR)": RR_sans}, (4, 3): {"P(G)": F(G4, N4 + X4)}}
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
    """Fragment LaTeX → valeur exacte (probabilités et fréquences nommées remplacées par leur valeur), ou None."""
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
    try:
        return parse_expr(e, local_dict={f"nom{i}": R(ctx[k]) for i, k in enumerate(cles)}, transformations=TR)
    except Exception:  # noqa: BLE001 — tout fragment illisible est ignoré
        return None


OPS = r"(=|<|>|\\approx|\\neq)"
nb_relations = nb_differents = nb_noms = nb_arrondis = 0


def decimales(texte):
    """Nombre de décimales d'un nombre écrit seul (5{,}97 → 2 ; 36 → 0), None sinon."""
    m = re.fullmatch(r"\s*-?\d[\d\\,\s]*?(\{,\}(\d+))?\s*", texte)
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
        if re.search(r"P\(|f_|(?<![A-Za-z\\])[fx](?![A-Za-z])", textes[i] + textes[i + 1]):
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


for k in range(1, NB_EXOS + 1):
    relations(enonce(k), ctx_de(k), f"Ex{k} énoncé")
    nq = len(re.findall(r"^#### Question ", exo(k), re.M))
    for q in range(1, nq + 1):
        relations(question(k, q), ctx_de(k, q), f"Ex{k} Q{q}")
ok(nb_relations >= 100, f"seulement {nb_relations} relations recalculées dans la page")
ok(nb_noms >= 45, f"seulement {nb_noms} relations avec une probabilité, une fréquence ou x nommées")
ok(nb_differents >= 14, f"seulement {nb_differents} « ≠ » contrôlés (erreurs fréquentes)")
ok(nb_arrondis >= 4, f"seulement {nb_arrondis} arrondis contrôlés")
for m in re.finditer(r"\\approx\s*([^$]*)\$", CORPS):
    if m.group(1).strip():
        ok(decimales(m.group(1).split("\n")[0]) is not None, f"« ≈ » sans nombre : {m.group(0)[:40]}")
# chaque erreur fréquente contient un « ≠ » ou un calcul refait
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        e_ = erreur(k, q)
        ok("\\neq" in e_ or "\\dfrac" in e_ or "$" in e_, f"Ex{k} Q{q} : erreur fréquente sans calcul")

# Données des énoncés
for frag in ("$5$ billes rouges", "$7$ billes vertes", "$8$ billes bleues", "orange ($135°$)", "rouge ($90°$)", "bleu ($90°$)", "vert ($45°$)",
             "$30$ cartes numérotées de $1$ à $30$"):
    ecrit(frag, enonce(1), "Ex1 : données")
for frag in ("deux dés équilibrés à six faces", "somme égale à $7$", "somme égale à $8$", "somme égale à $4$", "$2$ boules rouges et $1$ boule noire",
             "**avec remise**", "**sans remise**"):
    ecrit(frag, enonce(2), "Ex2 : données")
lignes_donnees = re.findall(r"^\| \$([\d\\,]+)\$ \| \$(\d+)\$ \|$", enonce(3), re.M)
ok([(int(a.replace("\\,", "")), int(b)) for a, b in lignes_donnees] == LANCERS, "Ex3 : tableau de l'énoncé = données des schémas")
for frag in ("$800$ fois une punaise", "$488$ fois sur le dos", "$3\\,000$ lancers", "$60$ fois un autre dé", "$14$ fois le 6"):
    ecrit(frag, enonce(3), "Ex3 : données")
for frag in ("$12$ jetons gagnants et $28$ jetons perdants", "coûte $2$ €", "coûte $5$ €", "$200$ parties", "égale à $\\dfrac{1}{4}$",
             "$3$ jetons gagnants et $7$ jetons perdants", "**sans remettre**"):
    ecrit(frag, enonce(4), "Ex4 : données")
# tableau des fréquences de la question 2 de l'exercice 3 : chaque valeur est exacte
lignes_freq = re.findall(r"^\| \$([\d\\,]+)\$ \| \$([\d{},]+)\$ \|$", question(3, 2), re.M)
ok(len(lignes_freq) == len(LANCERS), "Ex3 Q2 : une fréquence par ligne")
for a, b in lignes_freq:
    n_ = int(a.replace("\\,", ""))
    ok(F(b.replace("{,}", ".")) == FREQ[n_], f"Ex3 Q2 : fréquence fausse pour {n_} lancers")

# « …, soit 0,25 » : chaque écriture décimale ou en pourcentage annoncée est égale (ou arrondie, avec « environ »)
nb_soit = 0
for k in range(1, NB_EXOS + 1):
    for q in range(1, 5):
        for m in re.finditer(r"\$([^$]+)\$, soit (environ )?\$([^$]+)\$", question(k, q)):
            if "{,}" not in m.group(3) and "\\%" not in m.group(3):
                continue   # « de 2 à 12, soit 11 sommes » : pas une écriture décimale
            nb_soit += 1
            gauche = sympy_de(re.split(OPS, m.group(1))[-1], ctx_de(k, q))
            droite = m.group(3).strip()
            pct = droite.endswith("\\%")
            droite = droite.replace("\\,\\%", "").replace("\\%", "").strip()
            b = sympy_de(droite, ctx_de(k, q))
            quoi = f"Ex{k} Q{q} : « {m.group(0)} »"
            if gauche is None or b is None:
                ok(False, f"{quoi} illisible")
                continue
            a = gauche * (100 if pct else 1)
            if m.group(2):
                d = decimales(droite)
                ok(d is not None and a != b and arrondi(F(int(a.p), int(a.q)), d) == F(int(b.p), int(b.q)), f"{quoi} : arrondi faux")
            else:
                ok(a == b, f"{quoi} : valeurs différentes")
ok(nb_soit >= 6, f"seulement {nb_soit} « soit » contrôlés")
# la liste des nombres premiers écrite dans la correction
m = re.search(r"::: etape Lister les nombres premiers de 1 à 30\n(.*?) : il y en a \$(\d+)\$", question(1, 4), re.S)
ok(m is not None and [int(x) for x in re.findall(r"\$(\d+)\$", m.group(1))] == PREMIERS and int(m.group(2)) == len(PREMIERS),
   "Ex1 Q4 : liste des nombres premiers de 1 à 30")
# les couples de dés écrits dans les corrections
m = re.search(r"La somme \$7\$ est obtenue par \$(\d+)\$ couples : (.*?)\.\n", question(2, 1))
couples7 = [tuple(map(int, c)) for c in re.findall(r"\$\((\d) ; (\d)\)\$", m.group(2))] if m else []
ok(m is not None and len(couples7) == int(m.group(1)) == somme[7] and set(couples7) == {c for c in COUPLES if sum(c) == 7},
   "Ex2 Q1 : les 6 couples de somme 7")
vus = re.findall(r"Somme \$(\d+)\$ : (.*?), soit \$(\d+)\$ cases", question(2, 2))
ok(len(vus) == 2, "Ex2 Q2 : couples des sommes 8 et 4")
for s_, liste, n_ in vus:
    cs = [tuple(map(int, c)) for c in re.findall(r"\$\((\d) ; (\d)\)\$", liste)]
    ok(len(cs) == int(n_) == somme[int(s_)] and set(cs) == {c for c in COUPLES if sum(c) == int(s_)}, f"Ex2 Q2 : couples de somme {s_}")


def issues(texte):
    return [x.replace("_", "") for x in re.findall(r"\$((?:R_\d|N)(?:R_\d|N))\$", texte)]


m = re.search(r"Les issues formées de deux boules rouges sont (.*?) : il y en a \$(\d+)\$ sur \$(\d+)\$", question(2, 3))
ok(m is not None and sorted(issues(m.group(1))) == sorted(a + b for a, b in avec if a[0] == b[0] == "R")
   and int(m.group(2)) == 4 and int(m.group(3)) == len(avec), "Ex2 Q3 : issues avec remise")
m = re.search(r"Les issues sont (.*?)\. Deux d’entre elles sont formées de deux boules rouges : (.*?)\.\n", question(2, 4))
ok(m is not None and sorted(issues(m.group(1))) == sorted(a + b for a, b in sans)
   and sorted(issues(m.group(2))) == sorted(a + b for a, b in sans if a[0] == b[0] == "R"), "Ex2 Q4 : issues sans remise")

# Résultats écrits
ecrit("$P(R) = \\dfrac{1}{4}$", resultat(1, 1), "Ex1 Q1")
ecrit("$P(\\overline{V}) = \\dfrac{13}{20}$", resultat(1, 2), "Ex1 Q2")
ecrit("vaut $\\dfrac{1}{8}$", resultat(1, 3), "Ex1 Q3")
ecrit("$P(\\text{premier}) = \\dfrac{1}{3}$", resultat(1, 4), "Ex1 Q4")
ecrit("Il y a $36$ issues", resultat(2, 1), "Ex2 Q1")
ecrit("**Léo**", resultat(2, 2), "Ex2 Q2")
ecrit("vaut $\\dfrac{4}{9}$", resultat(2, 3), "Ex2 Q3")
ecrit("vaut $\\dfrac{1}{3}$", resultat(2, 4), "Ex2 Q4")
ecrit("$0{,}1676$, soit environ $16{,}8\\,\\%$, après $5\\,000$ lancers", resultat(3, 1), "Ex3 Q1")
ecrit("**loi des grands nombres**", resultat(3, 2), "Ex3 Q2")
ecrit("environ $1\\,830$", resultat(3, 3), "Ex3 Q3")
ecrit("n’a **pas** raison", resultat(3, 4), "Ex3 Q4")
ecrit("vaut $0{,}3$", resultat(4, 1), "Ex4 Q1")
ecrit("environ $100$ €", resultat(4, 2), "Ex4 Q2")
ecrit("ajouter $8$ jetons perdants", resultat(4, 3), "Ex4 Q3")
ecrit("vaut $\\dfrac{1}{15}$", resultat(4, 4), "Ex4 Q4")
ecrit("vaut $\\dfrac{8}{15}$", resultat(4, 4), "Ex4 Q4")

# FAQ (exemples différents de ceux des exercices et des formulaires liés)
faq = " ".join(r for _, r in INFO["faq"])
ok(F(12, 32) == F(3, 8) == F("0.375") and 4 * 3 == 12, "FAQ 1")
ecrit("12/32 = 3/8, soit 0,375", faq, "FAQ 1")
ok(1 - F("0.42") == F("0.58"), "FAQ 2")
ecrit("1 − 0,42 = 0,58", faq, "FAQ 2")
ok(9 > 6 and 6 < 10, "FAQ 3")
ok(F(1, 2) * F(1, 2) == F(1, 4), "FAQ 4")
ecrit("1/2 × 1/2 = 1/4", faq, "FAQ 4")
ok(F(1, 4) * F(1, 4) == F(1, 16), "FAQ 6")
ecrit("1/4 × 1/4 = 1/16", faq, "FAQ 6")
for x_ in ("{12}{32}", "{3}{8}", "0{,}375", "0{,}42", "0{,}58", "{1}{16}", "\\dfrac{1}{2} \\times \\dfrac{1}{2}", "32 cartes"):
    ok(x_ not in CORPS, f"la FAQ reprend un calcul des exercices : {x_}")
for page in ("formulaires/probabilites", "formulaires/statistiques", "tables/nombres-premiers"):
    autre = (FRONT / "contenu" / page / "formulaire.md").read_text(encoding="utf-8")
    for x_ in ("12/32", "{12}{32}", "0,375", "0{,}375", "0,42", "0{,}42", "1/16", "{1}{16}", "32 cartes",
               "{5}{20}", "{13}{20}", "{45}{360}", "{10}{30}", "{6}{36}", "{5}{36}", "{4}{9}", "838", "488", "{12}{40}", "{1}{15}", "{8}{15}"):
        ok(x_ not in autre, f"exemple déjà présent dans {page} : {x_}")
ok(len(INFO["faq"]) == 6, "6 questions de FAQ")

# ---------------------------------------------------------------- 3. Schémas
figs = FIG.FIGURES
noms = [f["nom"] for f in INFO["figures"]]


def nb(motif, code):
    return len(re.findall(motif, code))


def textes_affiches(code):
    """Textes écrits sur un schéma (contenu des nœuds TikZ), sans le code de dessin."""
    return " | ".join(argument(code, m.end() - 1)[0] for m in re.finditer(r"node\s*(\[[^\]]*\])?\s*(at\s*\([^)]*\))?\s*\{", code))


# Ex1 : billes (vives ou pâles), secteurs de la roue, cartes
def billes(code):
    vives = {c: nb(rf"\\filldraw\[fill={FIG.COUL[c]}, ", code) for c in "RVB"}
    pales = {c: nb(rf"\\filldraw\[fill={FIG.COUL[c]}!22, ", code) for c in "RVB"}
    return vives, pales


v_, p_ = billes(figs[noms[0]])
ok(v_ == {"R": 5, "V": 7, "B": 8} and sum(p_.values()) == 0, f"schéma {noms[0]} : billes {v_}")
v_, p_ = billes(figs[noms[1]])
ok(v_ == {"R": 5, "V": 0, "B": 0} and p_ == {"R": 0, "V": 7, "B": 8}, f"schéma {noms[1]} : seules les 5 rouges sont vives")
v_, p_ = billes(figs[noms[2]])
ok(v_ == {"R": 5, "V": 0, "B": 8} and p_ == {"R": 0, "V": 7, "B": 0}, f"schéma {noms[2]} : les 13 billes non vertes sont vives")


def secteurs_dessines(code):
    return sorted(round(float(b) - float(a), 3) for ligne in code.splitlines() if ligne.startswith("\\fill[")
                  for a, b in re.findall(r"arc\[start angle=(-?[\d.]+), end angle=(-?[\d.]+)", ligne))


for i in (0, 3, 20):
    ok(secteurs_dessines(figs[noms[i]]) == [45, 90, 90, 135], f"schéma {noms[i]} : secteurs {secteurs_dessines(figs[noms[i]])}")
ok(nb(r"\\fill\[otGreenDark!70\]", figs[noms[3]]) == 1 and nb(r"!18\]", figs[noms[3]]) == 3, f"schéma {noms[3]} : seul le vert est vif")
for i in (0, 3):
    for ang in (135, 90, 45):
        ecrit(f"${ang}^{{\\circ}}$", textes_affiches(figs[noms[i]]), f"schéma {noms[i]} : angle {ang}°")
ok(nb(r"rounded corners=2pt\] ", figs[noms[0]]) == 30 and nb(r"rounded corners=2pt\] ", figs[noms[4]]) == 30, "schémas : 30 cartes")
ok(nb(r"fill=otGreen!35, draw=otGreenDark", figs[noms[4]]) == len(PREMIERS), f"schéma {noms[4]} : {len(PREMIERS)} cartes en vert")
for n_ in range(1, 31):
    ecrit(f"{{${n_}$}}", figs[noms[4]], f"schéma {noms[4]} : carte {n_}")
# les cartes vertes sont exactement les nombres premiers (dans l'ordre du dessin)
vertes = [int(m.group(1)) for m in re.finditer(r"fill=otGreen!35, draw=otGreenDark[^\n]*\n[^\n]*\{\$(\d+)\$\}", figs[noms[4]])]
ok(vertes == PREMIERS, f"schéma {noms[4]} : cartes vertes {vertes}")

# Ex2 : dés, urne, tableau des sommes, arbres
ok(nb(r"\\filldraw\[fill=otRed!15", figs[noms[5]]) == 1 and nb(r"\\filldraw\[fill=otNavy!15", figs[noms[5]]) == 1, f"schéma {noms[5]} : deux dés")
ok(nb(r"\\filldraw\[fill=otRed, ", figs[noms[5]]) == 2 and nb(r"\\filldraw\[fill=otInk, ", figs[noms[5]]) == 1, f"schéma {noms[5]} : 2 rouges, 1 noire")


def cases(code, couleur):
    """Sommes écrites dans les cases d'une couleur donnée du tableau des sommes."""
    return sorted(int(m.group(1)) for m in re.finditer(rf"fill={re.escape(couleur)}, draw=otRule[^\n]*\n[^\n]*\{{\$(\d+)\$\}}", code))


ok(cases(figs[noms[6]], "otGreen!35") == [7] * 6, f"schéma {noms[6]} : 6 cases de somme 7")
ok(cases(figs[noms[7]], "otOrange!35") == [8] * 5 and cases(figs[noms[7]], "otNavy!20") == [4] * 3, f"schéma {noms[7]} : 5 cases de 8, 3 cases de 4")
for i in (6, 7):
    tout = [int(x) for x in re.findall(r"draw=otRule, line width=0.6pt\] [^\n]*\n[^\n]*\{\$(\d+)\$\}", figs[noms[i]])]
    ok(sorted(tout) == sorted(a + b for a, b in COUPLES), f"schéma {noms[i]} : les 36 sommes")
for i, frags in ((8, ["$\\frac{2}{3}$", "$\\frac{1}{3}$", "$\\frac{4}{9}$", "$\\frac{2}{9}$", "$\\frac{1}{9}$"]),
                 (9, ["$\\frac{2}{3}$", "$\\frac{1}{3}$", "$\\frac{1}{2}$", "{$1$}"])):
    for x_ in frags:
        ecrit(x_, figs[noms[i]], f"schéma {noms[i]}")
ok("avec remise" in figs[noms[8]] and "sans remise" in figs[noms[9]], "arbres : avec / sans remise")

# Ex3 : barres et points à l'échelle
def barres_dessinees(code):
    """Hauteurs des barres (\\filldraw … rectangle) au-dessus de l'axe."""
    return [(float(m.group(1)), float(m.group(3)) - float(m.group(2)))
            for m in re.finditer(r"\\filldraw\[fill=otNavy!55[^\]]*\] \(([\d.]+),([\d.]+)\) rectangle \([\d.]+,([\d.]+)\)", code)]


h1 = barres_dessinees(figs[noms[11]])
ok(len(h1) == 2 and all(abs(h - float(v) * FIG.K3) < 2e-3 for (_, h), v in zip(h1, (FREQ[10], FREQ[5000]))), f"schéma {noms[11]} : barres {h1}")
h2 = barres_dessinees(figs[noms[12]])
ok(len(h2) == 6 and all(abs(h - float(FREQ[n_]) * FIG.K3) < 2e-3 for (_, h), (n_, _) in zip(h2, LANCERS)), f"schéma {noms[12]} : barres {h2}")
ecrit(f"(0.85,{FIG.f2(0.75 + FIG.K3 / 6)})", figs[noms[12]], f"schéma {noms[12]} : droite à 1/6")
m_ = re.search(r"fill=otNavy!22[^\]]*\] \(([\d.]+),[\d.]+\) rectangle \(([\d.]+),", figs[noms[13]])
m2_ = re.search(r"fill=otMuted!22[^\]]*\] \([\d.]+,[\d.]+\) rectangle \(([\d.]+),", figs[noms[13]])
ok(m_ and m2_ and abs((float(m_.group(2)) - float(m_.group(1))) / (float(m2_.group(1)) - float(m_.group(1))) - float(fP)) < 1e-3,
   f"schéma {noms[13]} : la part « sur le dos » vaut 488/800 de la bande")
points = [float(x) for x in re.findall(r"\\fill\[[^\]]+\] \(([\d.]+),[\d.]+\) circle \(2.6pt\)", figs[noms[14]])]
attendus = [FREQ[10], FREQ[50], FREQ[100], fT, FREQ[5000]]
ok(len(points) == 5 and all(abs(p - 3.0 - float(v) * 13) < 2e-3 for p, v in zip(points, attendus)), f"schéma {noms[14]} : points {points}")
ecrit(f"({FIG.f2(3.0 + 13 / 6)},0.750)", figs[noms[14]], f"schéma {noms[14]} : droite à 1/6")
for v, n_ in ((FREQ[10], 10), (FREQ[50], 50), (fT, 60), (FREQ[5000], 5000)):
    ecrit(f"${FIG.dec(v, 3)}$", figs[noms[14]], f"schéma {noms[14]} : fréquence pour {n_} lancers")
ok(FIG.dec(fT, 3) == "0{,}233" and FIG.dec(FREQ[5000], 3) == "0{,}168", "fréquences arrondies au millième (0,233 et 0,168)")
# punaise sur le côté : bord de la tête et pointe sur le sol, pointe perpendiculaire à la tête
r_, L_ = FIG.PUNAISE_D / 2, FIG.PUNAISE_L
a_ = math.atan2(L_, r_)
ok(abs(r_ * math.sin(a_) - L_ * math.cos(a_)) < 1e-12, "schéma de la punaise : appuyée sur le bord de la tête et sur la pointe")

# Ex4 : jetons, barres de la recette, arbre
def jetons_(code):
    return nb(r"fill=otOrange, draw=otOrange!70!black", code), nb(r"fill=otMuted!30, draw=otMuted,", code), nb(r"fill=otMuted!30, draw=otRed,", code)


ok(jetons_(figs[noms[15]]) == (12 + 1, 28 + 1, 0), f"schéma {noms[15]} : 12 gagnants et 28 perdants (plus la légende) {jetons_(figs[noms[15]])}")
ok(jetons_(figs[noms[16]]) == (12, 28, 0), f"schéma {noms[16]} : 12 gagnants et 28 perdants")
ok(jetons_(figs[noms[18]]) == (12, 28, X4), f"schéma {noms[18]} : 8 perdants ajoutés, entourés de rouge")
hb = [float(m.group(2)) - float(m.group(1)) for m in re.finditer(r"\\filldraw\[fill=ot(?:GreenDark|Orange)!55[^\]]*\] \([\d.]+,([\d.]+)\) rectangle \([\d.]+,([\d.]+)\)", figs[noms[17]])]
ok(len(hb) == 2 and abs(hb[0] / hb[1] - 400 / 300) < 1e-3, f"schéma {noms[17]} : barres de 400 € et 300 € proportionnelles")
for x_ in ("$\\frac{3}{10}$", "$\\frac{7}{10}$", "$\\frac{2}{9}$", "$\\frac{7}{9}$", "$\\frac{3}{9}$", "$\\frac{6}{9}$",
           "$\\frac{6}{90}$", "$\\frac{21}{90}$", "$\\frac{42}{90}$"):
    ecrit(x_, figs[noms[19]], f"schéma {noms[19]}")
feuilles = [F(int(a), int(b)) for a, b in re.findall(r"anchor=west[^\n]*\{\$\\frac\{(\d+)\}\{(\d+)\}\$\};", figs[noms[19]])]
ok(sorted(feuilles) == sorted([GG, F(21, 90), F(21, 90), PP]) and sum(feuilles) == 1, f"schéma {noms[19]} : feuilles {feuilles}")

# ce que les schémas écrivent, et relations recalculées comme celles de la page
for nom_, frag in {
        noms[1]: ["$P(R) = \\dfrac{5}{20} = \\dfrac{1}{4}$"], noms[2]: ["$P(\\overline{V}) = 1 - \\dfrac{7}{20} = \\dfrac{13}{20}$"],
        noms[3]: ["$P(\\text{vert}) = \\dfrac{45}{360} = \\dfrac{1}{8}$"], noms[4]: ["$P(\\text{premier}) = \\dfrac{10}{30} = \\dfrac{1}{3}$"],
        noms[6]: ["$P(7) = \\dfrac{6}{36} = \\dfrac{1}{6}$"], noms[7]: ["$P(8) = \\dfrac{5}{36}$", "$P(4) = \\dfrac{3}{36}$"],
        noms[8]: ["= \\dfrac{4}{9}$"], noms[9]: ["= \\dfrac{1}{3}$"],
        noms[11]: ["\\dfrac{838}{5\\,000}", "0{,}1676"], noms[12]: ["\\frac{1}{6} \\approx 0{,}167"],
        noms[13]: ["\\dfrac{488}{800} = 0{,}61", "1\\,830 fois"],
        noms[16]: ["\\dfrac{12}{40} = \\dfrac{3}{10}"], noms[17]: ["400 - 300 = 100"], noms[18]: ["\\dfrac{12}{48} = \\dfrac{1}{4}"],
        noms[19]: ["= \\dfrac{1}{15}$", "= \\dfrac{8}{15}$"]}.items():
    for x_ in frag:
        ecrit(x_, figs[nom_], f"schéma {nom_}")
QUESTION_DE = {1: (1, 1), 2: (1, 2), 3: (1, 3), 4: (1, 4), 6: (2, 1), 7: (2, 2), 8: (2, 3), 9: (2, 4),
               11: (3, 1), 12: (3, 2), 13: (3, 3), 14: (3, 4), 16: (4, 1), 17: (4, 2), 18: (4, 3), 19: (4, 4)}
for i, (k, q) in QUESTION_DE.items():
    avant = nb_relations
    relations(" ".join(f"${m}$" for m in re.findall(r"\$([^$]+)\$", figs[noms[i]])), ctx_de(k, q), f"schéma {noms[i]}", blocs=False)
    if "\\dfrac" in figs[noms[i]] or "\\approx" in figs[noms[i]]:
        ok(nb_relations > avant, f"schéma {noms[i]} : aucune relation recalculée")

# les schémas des énoncés ne donnent pas la réponse
ENONCES = {noms[0]: ["frac", "P(", "=", "premier"], noms[5]: ["frac", "P(", "=", "36"],
           noms[10]: ["frac", "P(", "=", "0{,}", "0,"], noms[15]: ["frac", "P(", "=", "0{,}3", "100", "400", "300", "48"]}
for nom_, interdits in ENONCES.items():
    aff = textes_affiches(figs[nom_])
    ok(len(aff) > 15, f"schéma de l'énoncé {nom_} : textes introuvables")
    for x_ in interdits:
        ok(x_ not in aff, f"le schéma de l'énoncé {nom_} donne « {x_} »")
for k in range(1, NB_EXOS + 1):
    for i in map(int, re.findall(r"\[IMAGE_(\d+)\]", enonce(k))):
        ok(noms[i - 1] in ENONCES, f"Ex{k} : l'image {noms[i - 1]} de l'énoncé n'est pas contrôlée comme énoncé")
ok(sum(len(re.findall(r"\[IMAGE_\d+\]", enonce(k))) for k in range(1, NB_EXOS + 1)) == len(ENONCES), "images des énoncés")
ecrit("une partie : 2 €", textes_affiches(figs[noms[15]]), "données du schéma de l'Ex4")
ecrit("un lot : 5 €", textes_affiches(figs[noms[15]]), "données du schéma de l'Ex4")

# textes des images
alts = {f["nom"]: f["alt"] for f in INFO["figures"]}
for nom_, attendus in {
        noms[0]: ["5 rouges, 7 vertes et 8 bleues", "135°, 90°, 90° et 45°", "30 cartes"], noms[1]: ["P(R) = 5/20 = 1/4"],
        noms[2]: ["1 − 7/20 = 13/20"], noms[3]: ["P(vert) = 45/360 = 1/8"], noms[4]: ["10 nombres premiers", "10/30 = 1/3"],
        noms[5]: ["2 boules rouges et 1 boule noire"], noms[6]: ["36 sommes", "P(7) = 6/36 = 1/6"], noms[7]: ["P(8) = 5/36", "P(4) = 3/36"],
        noms[8]: ["P(RR) = 2/3 × 2/3 = 4/9"], noms[9]: ["P(RR) = 2/3 × 1/2 = 1/3"], noms[11]: ["3/10 = 0,3", "838/5 000 = 0,1676"],
        noms[12]: ["1/6 ≈ 0,167"], noms[13]: ["488/800 = 0,61", "1 830"], noms[14]: ["0,233", "0,168"],
        noms[15]: ["12 jetons gagnants", "28 jetons perdants"], noms[16]: ["P(G) = 12/40 = 3/10 = 0,3"],
        noms[17]: ["200 × 2 = 400 €", "60 × 5 = 300 €", "100 €"], noms[18]: ["8 jetons perdants", "P(G) = 12/48 = 1/4"],
        noms[19]: ["P(GG) = 3/10 × 2/9 = 6/90 = 1/15", "1 − 42/90 = 8/15"]}.items():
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
retour = (FRONT / "contenu" / "exercices-corriges" / "arithmetique-3e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/probabilites-3e"' in retour and "(/ressources-gratuites/exercices-corriges/probabilites-3e/)" in retour,
   "lien retour depuis arithmetique-3e")
ok("’" in TEXTE and "'" not in re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$.+?\$\$", "", CORPS, flags=re.S)), "apostrophes typographiques")
ok("'" not in json.dumps({k: v for k, v in INFO.items() if k != "figures"}, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok("'" not in json.dumps(INFO["figures"], ensure_ascii=False), "apostrophes typographiques (textes des images)")
ok(re.search(rf"\b{NB_EXOS} exercices\b", INFO["description"]) and re.search(rf"\b{NB_EXOS} exercices\b", INFO["chapo"])
   and INFO["resume"].startswith(f"{NB_EXOS} exercices"), "nombre d'exercices annoncé")
ok(INFO["chapitresLies"][0] == "3e/probabilites", "chapitre principal en premier (redirection de l'ancienne page)")
ok(INFO["section"] == "3e" and INFO["niveaux"] == ["Collège"], "classe et niveau")
ok("brevet" not in " ".join(INFO["chapitresLies"]), "chapitres liés")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_noms} avec des noms, "
      f"{nb_differents} « ≠ » et {nb_arrondis} arrondis), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
