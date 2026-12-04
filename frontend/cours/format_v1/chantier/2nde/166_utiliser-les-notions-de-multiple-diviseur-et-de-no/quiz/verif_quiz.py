# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Utiliser les notions de multiple, diviseur et de nombre premier » (mathématiques
Seconde, notion 166).

Tout est recalculé : sommes de chiffres, divisions euclidiennes (divmod), listes de diviseurs, parité testée sur
une plage d'entiers, calcul littéral de la démonstration (sympy), primalité, décompositions, plus grand diviseur
commun (gcd) et plus petit multiple commun, fractions irréductibles, damier compté case par case ; les deux
programmes Python sont EXÉCUTÉS ; les valeurs des figures sont relues dans POINTS ; données absentes du cours, des
exercices et de la fiche ; distracteurs = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM


def nb(t):
    """« $4\\,815$ » ou « $18$ cm » → 4815 / 18"""
    t = t.replace("\\,", "").replace("$", "").replace("cm", "").strip()
    return int(t)


def programme(texte):
    code = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(code) == 1, "un seul programme par énoncé"
    return code[0]


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def courtes(code):
    return all(len(ligne) <= 36 for ligne in code.split("\n"))


def premier(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def decimal(fr):
    q = fr.denominator
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return q == 1


def ppcm(a, b):
    return a * b // gcd(a, b)


def diviseurs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def decomposition(n):
    return [p for p, e in sorted(sp.factorint(n).items()) for _ in range(e)]


ENTIERS = range(-60, 61)

# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_163.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_134.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
nombres = set(re.findall(r"\d+", tout.replace("\\,", "")))
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(V.QUIZ["parties"]), "l'épreuve a une question dans chaque partie")
for n in ("4815", "247", "196", "127", "1176", "330", "462", "132", "390", "270", "420", "285", "117", "999"):
    V.ok(n not in nombres, f"le nombre {n} est absent du cours, des exercices et de la fiche")
for mot in ("arroseur", "gomme", "billes", "calots", "dalle", "carrel", "damier", "n^{3}", "10n"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(not any(s in FIG["ex_enonce"] for s in ("otGreen", "dalle", "rangée")), "ex_enonce : la salle seule, sans dalles ni vert")

# ================================================================ quiz 1
V.titre("Quiz 1 : multiples, diviseurs et parité")
vals = [nb(c) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [v % 9 == 0 for v in vals])
V.ok(vals == FM.A1 and 4815 == 9 * 535 and 5271 % 3 == 0 and 5271 % 9 != 0
     and all(s == sum(map(int, str(v))) for v, s in POINTS["a1"]), "a1 : sommes 15, 18, 17, 17 ; 5 271 multiple de 3 seulement")
V.ok(15 * 15 + 22 == 247 and 22 >= 15, "a2 : l'égalité de l'énoncé est juste, mais le reste 22 dépasse 15")
V.vf(Q["a2"], divmod(247, 15) == (15, 22))
V.ok(divmod(247, 15) == (16, 7) == POINTS["a2"], "a2 : 247 = 15 × 16 + 7")
d = diviseurs(196)
V.ok(d == POINTS["a3"] == [1, 2, 4, 7, 14, 28, 49, 98, 196], "a3 : diviseurs de 196")
V.saisies(Q["a3"], len(d), 0)


def nature(fn):
    v = [fn(n) for n in ENTIERS]
    if all(x % 4 == 0 for x in v):
        return 3
    if all(x % 2 == 0 for x in v) and all(x % 4 != 0 for x in v):
        return 0
    if all(x % 2 == 1 for x in v):
        return 1
    return 2


V.ok([nature(fn) for _, fn, _ in FM.A4] == [0, 1, 2, 3] and [g for g, _, _ in FM.A4] == Q["a4"]["gauche"],
     "a4 : 4n + 2 pair non multiple de 4, (2n + 1)² impair, n + 5 selon n, (2n)² multiple de 4 (n de −60 à 60)")
V.ok(POINTS["a4"] == [[fn(n) for n in range(4)] for _, fn, _ in FM.A4], "a4_corrige : valeurs du tableau")
k = sp.symbols("k", integer=True)
n_ = 2 * k + 1
V.ok(sp.expand(n_ ** 2 - 1 - (4 * k ** 2 + 4 * k)) == 0 and sp.expand(4 * k * (k + 1) - (4 * k ** 2 + 4 * k)) == 0,
     "a5 : (2k + 1)² − 1 = 4k² + 4k = 4k(k + 1)")
V.ok(all((n * n - 1) % 8 == 0 for n in range(-99, 100, 2)) and all((j * (j + 1)) % 2 == 0 for j in ENTIERS),
     "a5 : n² − 1 multiple de 8 pour n impair ; k(k + 1) toujours pair")
V.ok(all(v == n * n - 1 and v % 8 == 0 for n, v in POINTS["a5"]), "a5_corrige : 0, 8, 24, 48, 80")

# ================================================================ quiz 2
V.titre("Quiz 2 : nombres premiers et applications")
vals = [nb(c) for c in Q["b1"]["choix"]]
V.cle(Q["b1"], [premier(v) for v in vals])
V.ok((119, 133, 143) == (7 * 17, 7 * 19, 11 * 13) and 13 ** 2 > 127 > 11 ** 2
     and POINTS["b1"] == [127 % p for p in (2, 3, 5, 7, 11)], "b1 : décompositions des distracteurs ; restes de 127")
P = [p for p in range(2, 100) if premier(p)]
V.vf(Q["b2"], all((p + q) % 2 == 0 for p in P for q in P))
V.ok(POINTS["b2"] == [8, 18, 5], "b2_corrige : 3 + 5, 7 + 11, 2 + 3")
dec = decomposition(1176)
V.ok(dec == POINTS["b3"] == [2, 2, 2, 3, 7, 7] and 2 ** 3 * 3 * 7 ** 2 == 1176, "b3 : 1 176 = 2³ × 3 × 7²")
V.saisies(Q["b3"], dec.count(2), 0)
fr = F(330, 462)
V.cle(Q["b4"], [330 % 6 == 0 and 462 % 6 == 0, gcd(55, 77) == 1 and F(55, 77) == fr, gcd(330, 462) == 66,
                fr == F(5, 7), decimal(fr)])
V.ok(POINTS["b4"] == ([2, 3, 5, 11], [2, 3, 7, 11], 66), "b4_corrige : décompositions et 66")
V.saisies(Q["b5"], ppcm(18, 24), 0)
V.ok(POINTS["b5"] == 72 and 18 * 24 == 432 and gcd(18, 24) == 6 and 18 + 24 == 42, "b5 : 72 ; distracteurs 432, 6, 42")

# ================================================================ quiz 3
V.titre("Quiz 3 : partages, rendez-vous et réflexes")
vals = [nb(c) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [v == gcd(132, 88) for v in vals])
V.ok(POINTS["c1"] == (44, 3, 2) and ppcm(132, 88) == 264 and divmod(132, 88) == (1, 44),
     "c1 : 44 lots de 3 crayons et 2 gommes ; distracteur 264 = plus petit multiple commun")
V.vf(Q["c2"], all(n % 24 == 0 for n in range(1, 1000) if n % 4 == 0 and n % 6 == 0))
V.ok(POINTS["c2"] == [12, 24, 36, 48] and 12 % 24 != 0, "c2_corrige : multiples communs jusqu'à 48 ; contre-exemple 12")
q = Q["c3"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == "999" and courtes(code) and POINTS["c3"] == (999, 27, 1), "c3 : le programme affiche 999 (lignes ≤ 36 car.)")
V.saisies(q, int(aff), 0)
V.ok(37 * 28 == 1036 and 37 * 26 == 962, "c3 : distracteurs 1 036 (multiple suivant) et 962")
att = [f"${gcd(52, 78)}$ paquets", f"${ppcm(52, 78)}$ minutes", "$\\dfrac{2}{3}$", "$78 = 52 \\times 1 + 26$"]
V.ok(Q["c4"]["droite"] == att and F(52, 78) == F(2, 3) and divmod(78, 52) == (1, 26) and POINTS["c4"] == (26, 156, (1, 26)),
     "c4 : 26 paquets, 156 minutes, 2/3, 78 = 52 × 1 + 26")
tests = [lambda n: n * (n + 1) * (n + 2) % 3 == 0, lambda n: premier(2 * n + 1), lambda n: (n * n + 1) % 2 == 1,
         lambda n: (10 * n + 25) % 5 == 0, lambda n: (n ** 3 - n) % 2 == 0]
V.cle(Q["c5"], [all(t(n) for n in range(0, 300)) for t in tests])
V.ok(POINTS["c5"] == [True, False, False, True, True] and not premier(9) and not premier(1),
     "c5_corrige : verdicts du tableau ; contre-exemples 2n + 1 = 9 (n = 4), 1 (n = 0), n² + 1 = 2 (n = 1)")

# ================================================================ épreuve
V.titre("Épreuve : carreler une salle")
L, l = POINTS["salle"]
V.ok((L, l) == (390, 270), "salle de 390 cm sur 270 cm")
cs = [nb(c) for c in Q["x1"]["choix"]]
V.cle(Q["x1"], [L % c == 0 and l % c == 0 for c in cs])
V.ok(POINTS["x1"] == (0, 0, 26, 18) and 270 % 18 == 0 and 270 % 45 == 0 and 390 % 26 == 0,
     "x1 : 26 × 18 dalles de 15 cm ; chaque distracteur divise une seule dimension")
V.vf(Q["x2"], divmod(L, l) == (1, 120))
V.ok(POINTS["x2"] == (1, 120), "x2_corrige : 390 = 270 × 1 + 120")
V.ok(decomposition(270) == POINTS["x3"] == [2, 3, 3, 3, 5] and 2 * 27 * 5 == 2 * 9 * 15 == 27 * 10 == 270
     and not premier(27) and not premier(15) and not premier(10), "x3 : 270 = 2 × 3³ × 5 ; les autres écritures ont des facteurs non premiers")
V.cle(Q["x3"], [True, False, False, False])
V.saisies(Q["x4"], gcd(L, l), 0)
V.ok(POINTS["x4"] == 30 and ppcm(L, l) == 3510 and L % 120 == 30, "x4 : 30 cm ; distracteurs 3 510 (multiple), 120 (reste)")
vals = [nb(c) for c in Q["x5"]["choix"]]
V.cle(Q["x5"], [v == (L // 30) * (l // 30) for v in vals])
V.ok(POINTS["x5"] == 117 == L * l // 900 and 13 + 9 == 22, "x5 : 13 × 9 = 117 = 105 300 / 900 ; distracteur 22")
noires = sum((i + j) % 2 == 0 for i in range(13) for j in range(9))
noires15 = sum((i + j) % 2 == 0 for i in range(26) for j in range(18))
V.ok(POINTS["x6"] == (noires, 117 - noires) == (59, 58), "x6 : damier 13 × 9 : 59 noires, 58 blanches")
V.cle(Q["x6"], [117 % 2 == 1 and 13 % 2 == 1 and 9 % 2 == 1, noires == 117 - noires, (0 + 0) % 2 == (12 + 0) % 2,
                noires15 == 26 * 18 - noires15, (13 + 9) % 2 == 1])
q = Q["x7"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == str(gcd(L, l)) == str(POINTS["x7"]) and courtes(code), "x7 : le programme affiche 30 (lignes ≤ 36 car.)")
V.cle(q, [aff == "30", aff == "0", aff == str(ppcm(L, l)), aff == str(L % l)])
V.ok(divmod(285, 30) == (9, 15) and 420 % 30 == 0 and gcd(420, 285) == 15 and (420 // 15, 285 // 15) == (28, 19)
     and POINTS["x8"] == ((9, 15), 15) and decomposition(285) == [3, 5, 19] and decomposition(420) == [2, 2, 3, 5, 7],
     "x8 : 285 = 30 × 9 + 15 ; plus grand côté 15 cm (28 × 19)")
V.cle(Q["x8"], [285 % 30 != 0, False, False, False])

V.fin()
