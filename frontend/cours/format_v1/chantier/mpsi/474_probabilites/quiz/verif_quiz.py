# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Probabilités » (MPSI, notion 474).

Toutes les probabilités sont recalculées en fractions exactes, en énumérant les univers (codes, ordres d'essai des
clés, couples de lancers, suites d'épreuves de Bernoulli) et par les formules du cours ; loi exacte de la somme de
100 lancers par convolution ; affirmations générales testées sur de nombreuses lois (et réfutées par un
contre-exemple explicite) ; choix, paires et étapes relus dans l'ordre ; valeurs des figures relues dans POINTS ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import itertools as it
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
C = math.comb
R5 = range(1, 6)
CPL = list(it.product(R5, repeat=2))


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "dbinom", BS + "binom").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|"), (BS + "bigl", ""), (BS + "bigr", ""),
                   (BS + "big", ""), (BS + "Big", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def nombre(s):
    """Valeur exacte d'un choix : entier, décimal à virgule ou fraction \\frac{a}{b}."""
    t = norm(s)
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", t)
    if m:
        return (-1 if m.group(1) else 1) * Fr(int(m.group(2)), int(m.group(3)))
    return Fr(t.replace("{,}", ".").replace(",", "."))


def proba(univers, ev):
    """univers : dict issue -> poids (Fraction) ; ev : prédicat."""
    return sum(p for w, p in univers.items() if ev(w))


U2 = {w: Fr(1, 25) for w in CPL}

# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne|somme|inégalité|variable|loi)|"
                     r"\*\*(Le|La) dernier", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang_re.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q["id"] for q in V.QUESTIONS for e in q.get("etapes", []) if not e.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_475.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_413.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P8 = V.QUIZ["parties"]
V.ok(len(P8) == 8 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P8)) and "## IX." not in cours,
     "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P8[0:3], P8[3:5], P8[5:8]], "les trois quiz se partagent les huit parties (3 + 2 + 3)")
V.ok([bl["duree"] for bl in QZ] == [9, 8, 9], "durées : 9 min pour trois parties, 8 min pour deux")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P8, "l'épreuve porte sur les huit parties")
V.ok([q["partie"] for q in EXO["questions"]] == P8, "l'épreuve a une question par partie, dans l'ordre du cours (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple (pas de formule brute)")
vfs = [q["reponse"] for q in V.QUESTIONS if q["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
tout_txt = enonces + " ".join(q["explication"] for q in V.QUESTIONS)
DONNEES = [
    r"digicode", r"\{0, 1, \dots, 9\}^3", r"proportionnelle à $5 - k$", r"$6$ clés", r"P(A) = 0{,}6", r"P(A \cap B) = 0{,}2",
    r"le bus avec la probabilité $\dfrac{3}{5}$", r"$\dfrac{1}{10}$ si elle prend le vélo", r"\mathcal{B}\left(5, \dfrac{1}{3}\right)",
    r"P(A) = 0{,}3", r"$0{,}25$ | $0{,}15$", r"P(Y = 1) = 0{,}6", r"\{1, 2, 5, 6\}", r"\{1, 3, 5, 7\}",
    r"\mathcal{B}\left(3, \frac{1}{4}\right)", r"$-1$, $2$ et $5$", r"\mathrm{V}(5 - 2X)", r"\mathrm{E}\left(2^X\right)",
    r"$0$, $2$ et $5$", r"d'espérance $10$ et de variance $4$", r"$5$ secteurs", r"(S = 6)", r"au moins un $5$",
    r"\dfrac{19}{5}", r"X_{100}", r"|T - 300| \ge 40",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"\{P, F\}^3", r"quatre faces", r"\dfrac{k}{21}", r"52\,;\,0{,}9", r"Pólya", r"trois portes", r"Ehrenfest",
        r"Monte-Carlo", r"Valeurs distinctes", r"ticket de grattage"]
V.ok(all(norm(d) in norm(tout) for d in deja) and not [d for d in deja if norm(d) in norm(tout_txt)],
     "exemples relevés dans les sources (trois lancers d'une pièce, dés à quatre faces, dé truqué en k/21, surréservation, "
     "urne de Pólya, trois portes, Ehrenfest, Monte-Carlo, valeurs distinctes, ticket de grattage) : aucun n'est repris")

# ================================================================ quiz 1
V.titre("Quiz 1 : modèle, probabilités et conditionnement")
codes = list(it.product(range(10), repeat=3))
z1 = sum(1 for c in codes if c.count(0) == 1)
c_a1 = [int(nombre(c)) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [c == z1 for c in c_a1])
V.ok(z1 == 243 == 3 * 9 * 9 and c_a1[1:] == [9 ** 2, 3 * 10 ** 2, sum(1 for c in codes if 0 in c)]
     and POINTS["a1"] == (243, 81, 271), "a1 : 243 codes à un seul zéro (énumération des 1000) ; 81, 300, 271 = erreurs expliquées ; tableau")
pa2 = {k: Fr(5 - k, sum(5 - j for j in range(1, 5))) for k in range(1, 5)}
V.vf(Q["a2"], pa2[2] + pa2[4] == Fr(2, 5))
V.ok(sum(pa2.values()) == 1 and pa2[1] == Fr(1, 10) * 4 and Fr(2, 4) != Fr(2, 5) and POINTS["a2"] == (1, Fr(2, 5)),
     "a2 : c = 1/10, P(pair) = 3/10 + 1/10 = 2/5 (et non 1/2 : zones non équiprobables) ; diagramme")
ordres = list(it.permutations(range(6)))
p3 = Fr(sum(1 for o in ordres if o[2] == 0), len(ordres))
V.saisies(Q["a3"], sp.Rational(p3.numerator, p3.denominator))
V.ok(p3 == Fr(5, 6) * Fr(4, 5) * Fr(1, 4) == Fr(1, 6) and Fr(5, 6) ** 2 * Fr(1, 6) == Fr(25, 216) and POINTS["a3"] == p3,
     "a3 : 1/6 par énumération des 720 ordres d'essai et par les probabilités composées ; 25/216 = avec remise ; schéma")
UA4 = {"A": Fr(4, 10), "AB": Fr(2, 10), "B": Fr(3, 10), "-": Fr(1, 10)}
inA, inB = (lambda w: "A" in w), (lambda w: "B" in w)
v4 = [proba(UA4, lambda w: inA(w) or inB(w)), proba(UA4, lambda w: inA(w) and not inB(w)),
      proba(UA4, lambda w: not inA(w) and not inB(w)), proba(UA4, lambda w: not inA(w) or not inB(w))]
V.ok(proba(UA4, inA) == Fr(6, 10) and proba(UA4, inB) == Fr(5, 10) and proba(UA4, lambda w: inA(w) and inB(w)) == Fr(2, 10)
     and [nombre(d) for d in Q["a4"]["droite"]] == v4 and len(set(v4)) == 4 and POINTS["a4"] == tuple(v4),
     "a4 : 0,9 ; 0,4 ; 0,1 ; 0,8 sur un univers à quatre issues qui réalise les données (paires dans l'ordre) ; diagramme")
UA5 = {("B", "R"): Fr(3, 5) * Fr(1, 4), ("B", "-"): Fr(3, 5) * Fr(3, 4), ("V", "R"): Fr(2, 5) * Fr(1, 10), ("V", "-"): Fr(2, 5) * Fr(9, 10)}
pR = proba(UA5, lambda w: w[1] == "R")
pBR = proba(UA5, lambda w: w == ("B", "R"))
pB_R = pBR / pR
pR_B = pBR / proba(UA5, lambda w: w[0] == "B")
pV_nR = proba(UA5, lambda w: w == ("V", "-")) / (1 - pR)
V.cle(Q["a5"], [pR == Fr(19, 100), pB_R == Fr(15, 19), pBR == Fr(1, 4), pV_nR == Fr(4, 9), pB_R == pR_B])
V.ok(pBR == Fr(3, 20) and pR_B == Fr(1, 4) and POINTS["a5"] == (pR, pB_R, pV_nR),
     "a5 : P(R) = 19/100, P(B | R) = 15/19, P(B ∩ R) = 3/20, P(V | R̄) = 4/9 sur l'univers de l'arbre ; arbre")

# ================================================================ quiz 2
V.titre("Quiz 2 : lois, couples et indépendance")
suites = list(it.product(range(3), repeat=5))
p2 = Fr(sum(1 for s_ in suites if s_.count(0) == 2), len(suites))
c_b1 = [nombre(c) for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [c == p2 for c in c_b1])
V.ok(p2 == Fr(80, 243) == C(5, 2) * Fr(1, 3) ** 2 * Fr(2, 3) ** 3 and c_b1[1] == Fr(1, 3) ** 2 * Fr(2, 3) ** 3
     and c_b1[2] == C(5, 2) * Fr(1, 3) ** 3 * Fr(2, 3) ** 2 and POINTS["b1"][2] == p2 == POINTS["b1"][1]
     and sum(POINTS["b1"]) == 1, "b1 : 80/243 par énumération des 3⁵ suites (succès = 1 issue sur 3) ; 8/243 sans coefficient, "
     "40/243 exposants échangés ; P(X = 1) = P(X = 2) ; diagramme")
V.vf(Q["b2"], 0 == Fr(3, 10) * Fr(4, 10))
V.ok(POINTS["b2"] == (0, Fr(12, 100)), "b2 : P(A ∩ B) = 0 ≠ 0,12 ; schéma")
L3 = {(0, 0): Fr(10, 100), (0, 1): Fr(20, 100), (1, 0): Fr(25, 100), (1, 1): Fr(15, 100), (2, 0): Fr(5, 100), (2, 1): Fr(25, 100)}
tab_ok = all(norm(f"| $X = {x}$ | ${float(L3[(x, 0)]):.2f}$ | ${float(L3[(x, 1)]):.2f}$ |".replace(".", "{,}"))
             in norm(Q["b3"]["enonce"]) for x in range(3))
pY1 = proba(L3, lambda w: w[1] == 1)
cond = L3[(1, 1)] / pY1
V.saisies(Q["b3"], 0.25, 0)
V.ok(tab_ok and sum(L3.values()) == 1 and cond == Fr(1, 4) and L3[(1, 1)] / proba(L3, lambda w: w[0] == 1) == Fr(3, 8)
     and [L3[(x, 1)] / pY1 for x in range(3)] == [Fr(1, 3), Fr(1, 4), Fr(5, 12)] and POINTS["b3"] == (pY1, cond, Fr(4, 10)),
     "b3 : tableau de l'énoncé relu, P(Y = 1) = 0,6, loi conditionnelle (1/3, 1/4, 5/12) ; 0,375 = mauvais conditionnement ; tableau")
px, py = {1: Fr(3, 10), 0: Fr(7, 10)}, {1: Fr(6, 10), 0: Fr(4, 10)}
U4 = {(x, y): px[x] * py[y] for x in (0, 1) for y in (0, 1)}
v_b4 = [proba(U4, lambda w: w == (1, 1)), proba(U4, lambda w: w == (0, 0)), proba(U4, lambda w: sum(w) == 1), proba(U4, lambda w: max(w) == 1)]
V.ok([nombre(d) for d in Q["b4"]["droite"]] == v_b4 == [Fr(18, 100), Fr(28, 100), Fr(54, 100), Fr(72, 100)]
     and POINTS["b4"] == tuple(v_b4), "b4 : 0,18 ; 0,28 ; 0,54 ; 0,72 sur la loi produit (paires dans l'ordre) ; tableau")


def mutuel(univ, evs):
    return all(proba(univ, lambda w: all(w in e for e in sous)) == math.prod((proba(univ, lambda w, e=e: w in e) for e in sous), start=Fr(1))
               for r in range(2, len(evs) + 1) for sous in it.combinations(evs, r))


def deux_a_deux(univ, evs):
    return all(mutuel(univ, list(c)) for c in it.combinations(evs, 2))


U8 = {w: Fr(1, 8) for w in range(1, 9)}
U4b = {w: Fr(1, 4) for w in range(1, 5)}
ctr = [{1, 2}, {1, 3}, {2, 3}]
s0 = not (deux_a_deux(U4b, ctr) and not mutuel(U4b, ctr))
s1 = mutuel(U8, [{1, 2, 3, 4}, {1, 2, 5, 6}, {1, 3, 5, 7}])
UXY = {(x, y): Fr(1, 4) for x in (0, 1) for y in (0, 1)}
s2 = proba(UXY, lambda w: w[0] != w[1]) == 0
random.seed(474)
s3 = True
for _ in range(30):
    vx = random.sample(range(-3, 4), 3)
    vy = random.sample(range(-3, 4), 3)
    qx = [Fr(random.randint(1, 5)) for _ in vx]
    qy = [Fr(random.randint(1, 5)) for _ in vy]
    qx = [q / sum(qx) for q in qx]
    qy = [q / sum(qy) for q in qy]
    J = {}
    for x, a in zip(vx, qx):
        for y, b in zip(vy, qy):
            k = (x * x, sp.exp(y))
            J[k] = J.get(k, 0) + a * b
    mx = {u: sum(p for (u2, _), p in J.items() if u2 == u) for u, _ in J}
    my = {v: sum(p for (_, v2), p in J.items() if v2 == v) for _, v in J}
    s3 = s3 and all(J.get((u, v), 0) == mx[u] * my[v] for u in mx for v in my)
B14 = list(it.product((0, 1, 2, 3), repeat=7))
loiS = {}
for s_ in B14:
    k = sum(1 for t in s_[:3] if t == 0) + sum(1 for t in s_[3:] if t == 0)
    loiS[k] = loiS.get(k, 0) + Fr(1, 4 ** 7)
s4 = all(loiS[k] == C(7, k) * Fr(1, 4) ** k * Fr(3, 4) ** (7 - k) for k in range(8))
V.cle(Q["b5"], [s0, s1, s2, s3, s4])
V.ok(deux_a_deux(U4b, ctr) and not mutuel(U4b, ctr) and POINTS["b5"] == ([2, 2, 2], 1),
     "b5 : {1, 2}, {1, 3}, {2, 3} indépendants deux à deux mais pas mutuellement ; les trois parties de {1, …, 8} vérifient "
     "toutes les formules produit ; X², e^Y testées sur 30 lois produits ; X + Y par énumération des 4⁷ suites ; tableau")

# ================================================================ quiz 3
V.titre("Quiz 3 : espérance, variance et concentration")
loi1 = {-1: Fr(5, 10), 2: Fr(3, 10), 5: Fr(2, 10)}
E1 = sum(x * p for x, p in loi1.items())
c_c1 = [nombre(c) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [c == E1 for c in c_c1])
V.ok(E1 == Fr(11, 10) and c_c1[1] == Fr(-1 + 2 + 5, 3) and c_c1[2] == sum(abs(x) * p for x, p in loi1.items())
     and c_c1[3] == sum(x * x * p for x, p in loi1.items()) and POINTS["c1"] == E1,
     "c1 : E(X) = 1,1 ; 2 = moyenne simple, 2,1 = signe oublié, 6,7 = E(X²) ; tableau")
Xc2 = {-2: Fr(1, 2), 2: Fr(1, 2)}


def var(loi):
    m = sum(x * p for x, p in loi.items())
    return sum((x - m) ** 2 * p for x, p in loi.items())


V.vf(Q["c2"], var({5 - 2 * x: p for x, p in Xc2.items()}) == 16)
V.ok(var(Xc2) == 4 and POINTS["c2"] == 16, "c2 : V(5 − 2X) = 16 vérifié sur X = ±2 (variance 4) ; schéma")
loi3 = {k: Fr(1, 4) for k in range(4)}
E2X = sum(Fr(2 ** k) * p for k, p in loi3.items())
loiY = {}
for k, p in loi3.items():
    loiY[2 ** k] = loiY.get(2 ** k, 0) + p
V.saisies(Q["c3"], sp.Rational(15, 4))
V.ok(E2X == Fr(15, 4) == sum(y * p for y, p in loiY.items()) and abs(2 ** 1.5 - 2.83) < 0.01 and POINTS["c3"] == E2X,
     "c3 : 15/4 par la formule de transfert et par la loi de 2^X ; 2^{1,5} ≈ 2,83 refusé ; tableau")
loi4 = {0: Fr(1, 2), 2: Fr(1, 4), 5: Fr(1, 4)}
m4 = sum(x * p for x, p in loi4.items())
V4 = var(loi4)
et_c4 = Q["c4"]["etapes"]
V.ok(m4 == Fr(7, 4) and V4 == Fr(67, 16) == sum(x * x * p for x, p in loi4.items()) - m4 ** 2
     and sum(x * x * p for x, p in loi4.items()) == Fr(29, 4)
     and [Fr(49, 32), Fr(1, 64), Fr(169, 64)] == [(x - m4) ** 2 * loi4[x] for x in (0, 2, 5)]
     and [e.split()[0] for e in et_c4] == ["Calculer", "Écrire", "Faire", "Prendre"]
     and "\\dfrac{7}{4}.$" in et_c4[0] and "\\dfrac{13}{4}.$" in et_c4[1] and "\\dfrac{67}{16}.$" in et_c4[2]
     and "\\sqrt{67}" in et_c4[3] and abs(math.sqrt(67) / 4 - 2.05) < 0.005 and POINTS["c4"] == (m4, V4),
     "c4 : E = 7/4, écarts −7/4, 1/4, 13/4, V = 67/16 (aussi par König-Huygens), σ = √67/4 ≈ 2,05 ; étapes dans l'ordre ; tableau")


def lois_10_4(n=400):
    """Lois à trois valeurs positives, d'espérance 10 et de variance 4 (moment d'ordre 2 : 104)."""
    random.seed(10)
    res = []
    while len(res) < n:
        a, b, c = sorted(random.sample(range(0, 61), 3))
        M = sp.Matrix([[1, 1, 1], [a, b, c], [a * a, b * b, c * c]])
        sol = M.LUsolve(sp.Matrix([1, 10, 104]))
        if all(s_ >= 0 for s_ in sol):
            res.append({a: Fr(int(sol[0].p), int(sol[0].q)), b: Fr(int(sol[1].p), int(sol[1].q)), c: Fr(int(sol[2].p), int(sol[2].q))})
    return res


LS = lois_10_4() + [{8: Fr(1, 2), 12: Fr(1, 2)}, {10 - 2: Fr(1, 2), 10 + 2: Fr(1, 2)}]
V.ok(all(sum(l.values()) == 1 and sum(x * p for x, p in l.items()) == 10 and var(l) == 4 for l in LS),
     f"c5 : {len(LS)} lois positives d'espérance 10 et de variance 4 construites")
t0 = all(proba(l, lambda x: abs(x - 10) < 5) <= Fr(4, 25) for l in LS)
t1 = all(proba(l, lambda x: x >= 40) <= Fr(1, 4) for l in LS)
t2 = all(proba(l, lambda x: abs(x - 10) >= 5) <= Fr(4, 25) for l in LS)
t3 = all(proba(l, lambda x: abs(x - 10) >= 2) <= Fr(1, 2) for l in LS)
t4 = all(proba(l, lambda x: 6 < x < 14) >= Fr(3, 4) for l in LS)
V.cle(Q["c5"], [t0, t1, t2, t3, t4])
ce = {8: Fr(1, 2), 12: Fr(1, 2)}
V.ok(proba(ce, lambda x: abs(x - 10) < 5) == 1 and proba(ce, lambda x: abs(x - 10) >= 2) == 1
     and POINTS["c5"] == (Fr(1, 4), Fr(4, 25), Fr(3, 4)),
     "c5 : Markov et Bienaymé-Tchebychev vérifiés sur toutes ces lois ; contre-exemple 8 ou 12 pour les deux fausses ; droite graduée")

# ================================================================ épreuve
V.titre("Épreuve : la roue à cinq secteurs")
n6 = sum(1 for w in CPL if sum(w) == 6)
c_x1 = [int(nombre(c)) for c in EQ["x1"]["choix"]]
V.cle(EQ["x1"], [c == n6 for c in c_x1])
V.ok(n6 == 5 and c_x1[1] == len({frozenset(w) for w in CPL if sum(w) == 6}) and POINTS["x1"] == 5,
     "x1 : 5 couples ordonnés de somme 6 ; 3 = paires non ordonnées ; tableau")
p5 = proba(U2, lambda w: 5 in w)
V.vf(EQ["x2"], p5 == Fr(2, 5))
V.ok(p5 == Fr(9, 25) == 1 - Fr(16, 25) and POINTS["x2"] == (16, 9), "x2 : P(au moins un 5) = 9/25 ≠ 2/5 ; tableau")
pP = proba(U2, lambda w: sum(w) % 2 == 0)
pII = proba(U2, lambda w: w[0] % 2 == 1 and w[1] % 2 == 1)
V.saisies(EQ["x3"], sp.Rational(9, 13))
V.ok(pP == Fr(13, 25) and pII / pP == Fr(9, 13) and POINTS["x3"] == (9, 4, Fr(9, 13)),
     "x3 : P(deux impairs | S paire) = (9/25)/(13/25) = 9/13 ; tableau")
loiM = {k: proba(U2, lambda w, k=k: max(w) == k) for k in R5}
V.ok([norm(g) for g in EQ["x4"]["gauche"]] == [norm(f"$(M = {k})$") for k in (2, 3, 4, 5)]
     and [nombre(d) for d in EQ["x4"]["droite"]] == [loiM[k] for k in (2, 3, 4, 5)] == [Fr(2 * k - 1, 25) for k in (2, 3, 4, 5)]
     and POINTS["x4"] == loiM, "x4 : P(M = k) = (2k − 1)/25 par énumération (paires dans l'ordre) ; tableau")
A5 = lambda w: w[0] == 1  # noqa: E731
evs5 = [lambda w: sum(w) == 6, lambda w: sum(w) == 5, lambda w: max(w) == 5, lambda w: sum(w) <= 3]
indep = [proba(U2, lambda w, e=e: A5(w) and e(w)) == proba(U2, A5) * proba(U2, e) for e in evs5]
V.cle(EQ["x5"], indep)
V.ok(all(proba(U2, lambda w, x=x: w[0] == x and sum(w) == 6) == Fr(1, 25) for x in R5)
     and POINTS["x5"] == (Fr(1, 25), Fr(1, 5), Fr(1, 5)),
     "x5 : seul (S = 6) est indépendant de (X₁ = 1) ; P(S = 6 | X₁ = x) = 1/5 pour tout x ; tableau")
EM = sum(max(w) * p for w, p in U2.items())
Em = sum(min(w) * p for w, p in U2.items())
EP = sum(w[0] * w[1] * p for w, p in U2.items())
E2 = sum(w[0] ** 2 * p for w, p in U2.items())
Ei = sum(Fr(1, w[0]) * p for w, p in U2.items())
E1_ = sum(w[0] * p for w, p in U2.items())
V.cle(EQ["x6"], [EM == Fr(19, 5), E2 == E1_ ** 2 == 9, Em == Fr(11, 5), EP == 9, Ei == Fr(1, 3)])
V.ok(E2 == 11 and Ei == Fr(137, 300) and EM + Em == 6 and POINTS["x6"] == (EM, Em, EP, E2, Ei),
     "x6 : E(M) = 19/5, E(min) = 11/5, E(X₁X₂) = 9 justes ; E(X₁²) = 11, E(1/X₁) = 137/300 ; tableau")
LT = FM.loi_somme(100)
ET = sum(t * p for t, p in LT.items())
VT = sum((t - ET) ** 2 * p for t, p in LT.items())
V.saisies(EQ["x7"], int(VT), 0)
V.ok(sum(LT.values()) == 1 and ET == 300 and VT == 200 == 100 * (E2 - E1_ ** 2) and POINTS["x7"] == (2, 200),
     "x7 : V(T) = 200 calculée sur la loi exacte de T (convolution de 100 lancers) ; tableau")
q40 = proba(LT, lambda t: abs(t - 300) >= 40)
q10 = proba(LT, lambda t: abs(t - 300) >= 10)
q400 = proba(LT, lambda t: t >= 400)
eps = Fr(1, 10)
y4 = all(Fr(2, n) / eps ** 2 > Fr(2, n + 1) / eps ** 2 for n in range(1, 50)) and Fr(2, 10 ** 6) / eps ** 2 < Fr(1, 1000)
V.cle(EQ["x8"], [q40 <= Fr(1, 8), q10 <= Fr(1, 5), q400 <= Fr(3, 4), LT[300] >= Fr(1, 10), y4])
V.ok(abs(float(q10) - 0.50) < 0.005 and abs(float(LT[300]) - 0.028) < 0.0005 and abs(float(q40) - 0.005) < 0.0005
     and abs(float(1 - q40) - 0.995) < 0.0005 and POINTS["x8"] == (q40, q10, LT[300]),
     "x8 : sur la loi exacte de T, P(|T − 300| ≥ 40) ≈ 0,005, P(|T/100 − 3| ≥ 0,1) ≈ 0,50, P(T = 300) ≈ 0,028 "
     "(valeurs écrites dans le corrigé) ; borne 2/(nε²) → 0 ; figure")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
