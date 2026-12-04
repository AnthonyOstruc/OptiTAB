# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Arithmétique dans l'ensemble des entiers relatifs » (MPSI, notion 464).

Tout est recalculé sur les entiers, sans approximation : divisions euclidiennes (divmod), PGCD et PPCM
(math.gcd, valuations par sympy.factorint), algorithme d'Euclide et sa version étendue, équations
diophantiennes par balayage exhaustif, congruences et inverses (pow(a, -1, n)), petit théorème de Fermat sur des
plages d'entiers, affirmations générales testées sur de larges plages et contre-exemples explicites ; valeurs des
figures relues dans POINTS ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
PLAGE = range(-300, 301)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def etendu(a, b):
    """Euclide étendu, indépendant de figures.py : (d, u, v) avec a u + b v = d = a ∧ b."""
    r0, u0, v0, r1, u1, v1 = a, 1, 0, b, 0, 1
    while r1:
        q = r0 // r1
        r0, u0, v0, r1, u1, v1 = r1, u1, v1, r0 - q * r1, u0 - q * u1, v0 - q * v1
    return r0, u0, v0


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
rang = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                  r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne)", re.I)
V.ok(not [q["id"] for q in V.QUESTIONS if rang.search(q["explication"] + q["enonce"])],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_465.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_403.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P5[0:2], P5[2:4], P5[4:5]], "les trois quiz se partagent les cinq parties (2 + 2 + 1)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q["partie"] for q in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "mid", "|")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["de $-47$ par $6$", "84 \\wedge 126", "943 \\wedge 667", "24 \\wedge 36", "n^3 - n", "3b - 2c", "l'entier $360$",
           "9x + 14y = 1", "n^2 + n", "720 = 2^4 \\times 3^2 \\times 5", "378 = 2 \\times 3^3 \\times 7", "3^{40}",
           "-23 \\equiv 5\\ [7]", "7u \\equiv 1\\ [25]", "2^{20}", "2^{28}", "inverse modulo $15$", "n^7 - n",
           "n^2 + 1", "p = 29", "12x \\equiv 5\\ [29]", "12^{2027}", "12^{28} \\equiv 1\\ [29]"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok(norm("-17 = 5 \\times (-4) + 3") in norm(cours) and norm("12x \\equiv 18\\ [30]") in norm(exos)
     and norm("2^{2026} \\equiv 2^{10}") in norm(cours),
     "sources relevées : −17 = 5 × (−4) + 3 et 2²⁰²⁶ modulo 13 (cours), 12x ≡ 18 [30] (exercices) ; le quiz prend d'autres données")

# ================================================================ quiz 1
V.titre("Quiz 1 : divisibilité, division euclidienne et PGCD")
qr = divmod(-47, 6)
V.cle(Q["a1"], [qr == (-8, 1), qr == (-7, -5), qr == (-7, 5), qr == (8, 1)])
V.ok(qr == (-8, 1) and -47 == 6 * -8 + 1 and divmod(47, 6) == (7, 5) and -47 == 6 * -7 - 5 and POINTS["a1"] == qr,
     "a1 : −47 = 6 × (−8) + 1 ; 47 = 6 × 7 + 5 donne un reste −5 (non euclidien) ; droite graduée du schéma")
V.vf(Q["a2"], math.gcd(84, 126) == 42)
V.ok(sp.factorint(84) == {2: 2, 3: 1, 7: 1} and sp.factorint(126) == {2: 1, 3: 2, 7: 1} and 126 == 1 * 84 + 42
     and math.lcm(84, 126) == 252 and 84 == 2 * 42 and 126 == 3 * 42 and POINTS["a2"] == 42,
     "a2 : 84 = 2² × 3 × 7, 126 = 2 × 3² × 7, 126 = 84 + 42, PPCM 252 ; blocs de 42 du schéma")
a, b, div3 = 943, 667, []
while b:
    div3.append((a, b, a // b, a % b))
    a, b = b, a % b
V.saisies(Q["a3"], a, 0)
V.ok(a == 23 and div3 == [(943, 667, 1, 276), (667, 276, 2, 115), (276, 115, 2, 46), (115, 46, 2, 23), (46, 23, 2, 0)]
     and 943 == 23 * 41 and 667 == 23 * 29 and math.gcd(41, 29) == 1
     and POINTS["a3"] == (23, [list(l) for l in div3]), "a3 : les cinq divisions du corrigé et du tableau ; 943 = 23 × 41, 667 = 23 × 29")
V.ok(math.gcd(24, 36) == 12 and math.lcm(24, 36) == 72 and math.gcd(-24, 0) == 24
     and all(math.gcd(7 * k, 5 * k) == k for k in range(1, 500)) and 12 * 72 == 864 == 24 * 36
     and Q["a4"]["gauche"] == ["$24 \\wedge 36$", "$24 \\vee 36$", "$(-24) \\wedge 0$", "$7k \\wedge 5k$"]
     and Q["a4"]["droite"] == ["$12$", "$72$", "$24$", "$k$"] and POINTS["a4"] == (12, 72),
     "a4 : 12, 72, 24, k, paires relues dans l'ordre ; tableau des valuations")
trois = [(a_, k * a_, l * a_) for a_ in range(1, 25) for k in range(-9, 10) for l in range(-9, 10)]
v5 = [all((n ** 3 - n) % 6 == 0 for n in PLAGE),
      all((3 * b_ - 2 * c_) % a_ == 0 for a_, b_, c_ in trois),
      not ((2 * 3) % 6 == 0 and (2 % 6 == 0 or 3 % 6 == 0)),
      not (2 % -2 == 0 and -2 % 2 == 0 and 2 == -2),
      all(n * n % 4 in (0, 1) for n in PLAGE)]
V.cle(Q["a5"], [v5[0], v5[1], False, False, v5[4]])
V.ok(v5 == [True, True, True, True, True] and POINTS["a5"] == ([0] * 6, [0, 1, 0, 1, 0, 1]),
     "a5 : n³ − n multiple de 6 et n² ≡ 0 ou 1 [4] sur [−300 ; 300] ; contre-exemples 6 | 2 × 3 et 2, −2 ; tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : premiers entre eux et nombres premiers")
nd = sp.divisor_count(360)
V.cle(Q["b1"], [nd == c for c in (24, 6, 9, 12)])
V.ok(sp.factorint(360) == {2: 3, 3: 2, 5: 1} and nd == 24 == (3 + 1) * (2 + 1) * (1 + 1) and 3 * 2 * 1 == 6
     and POINTS["b1"] == sorted(sp.divisors(360)), "b1 : 360 = 2³ × 3² × 5, 24 diviseurs, tous dans le tableau du schéma")
gauss = all(c_ % a_ == 0 for a_ in range(1, 40) for b_ in range(-40, 41) for c_ in range(-40, 41)
            if math.gcd(a_, b_) == 1 and (b_ * c_) % a_ == 0)
V.vf(Q["b2"], gauss)
V.ok(gauss and math.gcd(9, 4) == 1 and math.gcd(14, 9) == 1 and math.gcd(6, 4) == 2 and (4 * 3) % 6 == 0 and 3 % 6 != 0
     and POINTS["b2"] == [(9, 4), (14, 9), (6, 4)], "b2 : lemme de Gauss vérifié exhaustivement ; contre-exemple 6 | 4 × 3, 6 ∤ 3")
x0s = [x_ for x_ in range(14) if (1 - 9 * x_) % 14 == 0]
V.saisies(Q["b3"], x0s[0], 0)
sols3 = {(x_, (1 - 9 * x_) // 14) for x_ in PLAGE if (1 - 9 * x_) % 14 == 0}
V.ok(x0s == [11] and 9 * 11 + 14 * -7 == 1 and 9 * 11 == 99 == 7 * 14 + 1
     and sols3 == {(11 + 14 * k, -7 - 9 * k) for k in range(-30, 30) if -300 <= 11 + 14 * k <= 300}
     and (-3, 2) in sols3 and all(9 * x_ + 14 * y_ == 1 for x_, y_ in POINTS["b3"]) and POINTS["b3"][2] == (11, -7),
     "b3 : x₀ = 11, y₀ = −7 ; solutions (11 + 14k, −7 − 9k), (−3, 2) pour k = −1 ; points du schéma")
n_ = sp.symbols("n", integer=True)
V.ok([q_.split()[0] for q_ in Q["b4"]["etapes"]] == ["Soit", "$d$", "$d$", "Donc"]
     and "2\\left(n^2 + n\\right) - n(2n + 1) = n" in Q["b4"]["etapes"][1] and "(2n + 1) - 2n = 1" in Q["b4"]["etapes"][2]
     and sp.expand(2 * (n_ ** 2 + n_) - n_ * (2 * n_ + 1)) == n_
     and all(math.gcd(m * m + m, 2 * m + 1) == 1 for m in range(0, 2000))
     and POINTS["b4"] == [(m, 1) for m in range(1, 6)], "b4 : 2(n² + n) − n(2n + 1) = n, puis 1 ; PGCD 1 jusqu'à n = 2 000 ; étapes dans l'ordre")
g5, m5 = math.gcd(720, 378), math.lcm(720, 378)
v3 = sp.multiplicity(3, 720 * 378)
kmin = min(k for k in range(1, 1000) if sp.sqrt(720 * k).is_integer)
V.cle(Q["b5"], [g5 == 18, m5 == 15120, v3 == 5, (378 ** 2) % 720 == 0, kmin == 20])
V.ok(sp.factorint(720) == {2: 4, 3: 2, 5: 1} and sp.factorint(378) == {2: 1, 3: 3, 7: 1} and g5 * m5 == 272160 == 720 * 378
     and kmin == 5 and 720 * 5 == 3600 == 60 ** 2 and sp.factorint(378 ** 2) == {2: 2, 3: 6, 7: 2} and POINTS["b5"] == (18, 15120, 5),
     "b5 : 18, 15 120, v₃ = 5, 720 ∤ 378², k = 5 (3 600 = 60²) ; tableau des valuations")

# ================================================================ quiz 3
V.titre("Quiz 3 : congruences")
r1 = pow(3, 40, 8)
V.cle(Q["c1"], [r1 == c for c in (1, 3, 0, 7)])
V.ok(r1 == 1 and 9 % 8 == 1 and len(str(3 ** 40)) == 20 and [pow(3, k, 8) for k in range(8)] == [1, 3] * 4
     and POINTS["c1"] == [1, 3, 1, 3, 1, 1], "c1 : 3² ≡ 1 [8], 3⁴⁰ a 20 chiffres, restes 1, 3 alternés ; tableau")
V.vf(Q["c2"], (-23 - 5) % 7 == 0)
V.ok(-23 - 5 == -28 == 7 * -4 and divmod(-23, 7) == (-4, 5) and 23 % 7 == 2 and (-2) % 7 == 5 and POINTS["c2"] == (-4, 5, 2),
     "c2 : −28 = 7 × (−4) ; −23 = 7 × (−4) + 5 ; 23 ≡ 2 et −23 ≡ −2 ≡ 5 [7] ; horloge")
u3 = pow(7, -1, 25)
V.saisies(Q["c3"], u3, 0)
V.ok(u3 == 18 and etendu(25, 7) == (1, 2, -7) and 25 == 3 * 7 + 4 and 7 == 1 * 4 + 3 and 4 == 1 * 3 + 1
     and 7 * 18 == 126 == 5 * 25 + 1 and POINTS["c3"][1] == 18 and POINTS["c3"][0][-1][:3] == (1, 2, -7)
     and all(r_ == 25 * u_ + 7 * v_ for r_, u_, v_, _ in POINTS["c3"][0]),
     "c3 : 1 = 2 × 25 − 7 × 7, inverse 18 ; chaque ligne du tableau vérifie r = 25u + 7v")
V.ok(Q["c4"]["gauche"] == ["$2^{20}$", "$2^{21}$", "$2^{25}$", "$2^{28}$"] and Q["c4"]["droite"] == ["$1$", "$2$", "$10$", "$3$"]
     and [pow(2, k, 11) for k in (20, 21, 25, 28)] == [1, 2, 10, 3] and pow(2, 10, 11) == 1
     and 32 == 2 * 11 + 10 and 256 == 23 * 11 + 3, "c4 : 2²⁰ → 1, 2²¹ → 2, 2²⁵ → 10, 2²⁸ → 3 (paires relues dans l'ordre)")
V.ok(POINTS["c4"] == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6] and min(k for k in range(1, 11) if pow(2, k, 11) == 1) == 10,
     "c4 : cycle 1, 2, 4, 8, 5, 10, 9, 7, 3, 6 de longueur 10 (schéma)")
v5c = [all(any(a_ * u_ % n % n == 1 % n for u_ in range(n)) for n in range(2, 60) for a_ in range(-60, 61) if math.gcd(a_, n) == 1),
       any(6 * u_ % 15 == 1 for u_ in range(15)),
       not ((2 * 3 - 4 * 3) % 6 == 0 and 3 % 6 != 0 and (2 - 4) % 6 != 0),
       all((n ** 7 - n) % 7 == 0 for n in PLAGE),
       all((n * n + 1) % 3 != 0 for n in PLAGE)]
V.cle(Q["c5"], v5c)
V.ok(v5c == [True, False, False, True, True] and math.gcd(6, 15) == 3
     and POINTS["c5"] == {a_: (pow(a_, -1, 15) if math.gcd(a_, 15) == 1 else None) for a_ in range(1, 15)},
     "c5 : inverses si a ∧ n = 1, 6 sans inverse modulo 15, 2 × 3 ≡ 4 × 3 [6], Fermat pour 7, n² + 1 modulo 3 ; tableau des inverses")

# ================================================================ épreuve
V.titre("Épreuve : l'inverse de 12 modulo 29")
pr = [d for d in sp.primerange(2, 30) if d * d <= 29]
V.cle(Q["x1"], [pr == [2, 3, 5], pr == [2, 3, 5, 7], pr == [2, 3, 5, 7, 11, 13], pr == [3, 5]])
V.ok(sp.isprime(29) and all(29 % d for d in pr) and 7 * 7 == 49 > 29 and POINTS["x1"] == [(2, 1), (3, 2), (5, 4)],
     "x1 : 29 premier ; on teste 2, 3, 5 (7² = 49 > 29) ; tableau")
V.vf(Q["x2"], divmod(29, 12) == (2, 5))
V.ok(29 == 12 * 3 - 7 and POINTS["x2"] == (2, 5), "x2 : 29 = 12 × 2 + 5 (29 = 12 × 3 − 7 n'est pas euclidien) ; droite graduée")
d3, u3_, v3_ = etendu(29, 12)
V.saisies(Q["x3"], (1 - 29 * 5) // 12, 0)
V.ok((d3, u3_, v3_) == (1, 5, -12) and (1 - 29 * 5) % 12 == 0 and 29 * 5 + 12 * 12 == 289
     and all(r_ == 29 * u_ + 12 * v_ for r_, u_, v_, _ in POINTS["x3"]) and POINTS["x3"][-1][:3] == (1, 5, -12),
     "x3 : v = −144/12 = −12 ; Euclide étendu donne (5, −12) ; v = 12 donnerait 289 ; tableau")
egal4 = [29 == 2 * 12 + 5, 12 == 2 * 5 + 2, 5 == 2 * 2 + 1, 5 - 2 * 2 == 1, 5 * 5 - 2 * 12 == 1,
         5 * (29 - 2 * 12) - 2 * 12 == 1, 5 * 29 - 12 * 12 == 1]
V.ok(all(egal4) and [q_.split()[0] for q_ in Q["x4"]["etapes"]] == ["Division", "Division", "Division", "Remontée", "Remontée"],
     "x4 : les cinq égalités sont justes et viennent dans l'ordre (descente puis remontée)")
sols5 = {(x_, (1 - 29 * x_) // 12) for x_ in PLAGE if (1 - 29 * x_) % 12 == 0}
inv5 = {y_ for y_ in PLAGE if (12 * y_) % 29 == 1}
V.ok(math.gcd(29, 12) == 1 and math.lcm(29, 12) == 348
     and sols5 == {(5 + 12 * k, -12 - 29 * k) for k in range(-30, 30) if -300 <= 5 + 12 * k <= 300}
     and inv5 == {17 + 29 * k for k in range(-20, 20) if -300 <= 17 + 29 * k <= 300}
     and Q["x5"]["droite"] == ["$1$", "$348$", "$(5 + 12k,\\ -12 - 29k)$, $k \\in \\mathbb{Z}$", "$y = 17 + 29k$, $k \\in \\mathbb{Z}$"]
     and POINTS["x5"] == [1, 1, 1, 1], "x5 : PGCD 1, PPCM 348, solutions (5 + 12k, −12 − 29k), inverses 17 + 29k (balayage) ; tableau")
r6 = pow(12, 2027, 29)
V.saisies(Q["x6"], r6, 0)
V.ok(r6 == 17 and 2027 == 28 * 72 + 11 and 144 == 4 * 29 + 28 and pow(12, 11, 29) == 17 and (-12) % 29 == 17
     and POINTS["x6"] == (28, 17, 17, (72, 11)), "x6 : 2027 = 28 × 72 + 11, 12² ≡ −1, 12¹¹ ≡ −12 ≡ 17 [29] ; tableau")
ordre12 = min(k for k in range(1, 29) if pow(12, k, 29) == 1)
v7 = [pow(12, 28, 29) == 1, pow(12, 2, 29) == 28, 12 * 12 % 29 == 1, all(pow(n, 29, 29) == n % 29 for n in PLAGE),
      pow(12, 14, 29) == 1]
V.cle(Q["x7"], v7)
V.ok(ordre12 == 4 and pow(12, 14, 29) == 28 and 12 * 17 % 29 == 1 and POINTS["x7"] == [1, 12, 28, 17],
     "x7 : ordre de 12 modulo 29 = 4, 12¹⁴ ≡ −1, inverse 17 ; cycle du schéma")
sols8 = [x_ for x_ in range(29) if 12 * x_ % 29 == 5]
V.cle(Q["x8"], [sols8 == [27], sols8 == [17], sols8 == [5], sols8 == []])
V.ok(17 * 5 == 85 == 2 * 29 + 27 and 12 * 27 == 324 == 11 * 29 + 5
     and POINTS["x8"] == [(-2, 5), (27, 5), (56, 5), (5, 2), (17, 1)], "x8 : x ≡ 85 ≡ 27 [29], 12 × 27 = 324 = 11 × 29 + 5 ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
