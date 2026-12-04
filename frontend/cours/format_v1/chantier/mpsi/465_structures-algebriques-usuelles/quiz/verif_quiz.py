# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Structures algébriques usuelles » (MPSI, notion 465).

Tout est recalculé : tables de lois sur des plages d'entiers ou de rationnels (fractions exactes), permutations
de {1, 2, 3} composées une à une, calcul formel par sympy (associativité, factorisations, conjugués, matrices
2 × 2), entiers de Gauss pour z⁴ ∈ ℝ, noyaux par résolution exacte, sous-groupes de (G, ⋆) testés sur des
échantillons et par contre-exemples explicites ; valeurs des figures relues dans POINTS ; données absentes du
cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import cmath
import itertools
import math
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
BS = chr(92)
ENT = range(-30, 31)
RAT = sorted({Fr(p, q) for p in range(-9, 13) for q in range(1, 7)})


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def star(x, y):
    return x + y + x * y


def compo(p, q):
    """Permutation p ∘ q de {1, 2, 3} (tuples d'images)."""
    return tuple(p[q[i] - 1] for i in range(3))


def inverse(p):
    r = [0, 0, 0]
    for i in range(3):
        r[p[i] - 1] = i + 1
    return tuple(r)


S3 = list(itertools.permutations((1, 2, 3)))
ID = (1, 2, 3)
SIG, TAU = (2, 1, 3), (1, 3, 2)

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
cours = (dossier / "cours_466.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_404.txt").read_text(encoding="utf-8")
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
DONNEES = ["x \\star y = 2x + y", "x \\star y = x + y - 3", "\\{2^n \\mid n \\in \\mathbb{Z}\\}", "ab = ca",
           "(\\mathbb{R}^*, \\times) \\times (\\mathbb{Z}, +)", "z^4 \\in \\mathbb{R}", "4\\mathbb{Z} \\cap 6\\mathbb{Z} = 12\\mathbb{Z}",
           "f(3) = 8", "\\mathrm{e}^{4\\mathrm{i}t}", "z \\mapsto z^3", "n \\mapsto \\mathrm{i}^n", "x \\mapsto x^3",
           "x \\mapsto 2x", "(2\\mathbb{Z}, +)", "a + b\\sqrt{3}", "\\dfrac{a}{3}", "\\mathbb{Z}[\\sqrt{7}]", "8 + 3\\sqrt{7}",
           "x \\mapsto 3x", "x \\star y = x + y + xy", "x \\star x = 8", "1^{\\star 5}", "x \\top y = x + y + 1", "2^n - 1",
           "\\mathbb{Q} \\cap G"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok(norm("\\mathbb{Q}[\\sqrt{2}]") in norm(cours) and "u \\oplus v" in exos and norm("x^2 = e") in norm(cours),
     "sources relevées : ℚ[√2] (cours), la loi ⊕ sur ]−1 ; 1[ (exercices), x² = e cité comme propriété (cours) ; "
     "le quiz prend ℤ[√3], ℤ[√7] et la loi x + y + xy")

# ================================================================ quiz 1
V.titre("Quiz 1 : lois de composition et groupes")
loi1 = lambda x, y: 2 * x + y
com1 = all(loi1(x, y) == loi1(y, x) for x in ENT for y in ENT)
ass1 = all(loi1(loi1(x, y), z) == loi1(x, loi1(y, z)) for x in range(-6, 7) for y in range(-6, 7) for z in range(-6, 7))
V.cle(Q["a1"], [not com1 and not ass1, com1 and not ass1, ass1 and not com1, ass1 and com1])
V.ok(loi1(1, 0) == 2 and loi1(0, 1) == 1 and loi1(loi1(1, 0), 0) == 4 and loi1(1, loi1(0, 0)) == 2
     and loi1(loi1(0, 0), 0) == loi1(0, loi1(0, 0)) and POINTS["a1"] == [[0, 1, 2], [2, 3, 4], [4, 5, 6]],
     "a1 : 1 ⋆ 0 = 2 ≠ 0 ⋆ 1 = 1 ; (1 ⋆ 0) ⋆ 0 = 4 ≠ 1 ⋆ (0 ⋆ 0) = 2 ; table du schéma")
E2 = {Fr(2) ** n for n in range(-40, 41)}
grp2 = (all(Fr(2) ** m * Fr(2) ** n == Fr(2) ** (m + n) for m in range(-20, 21) for n in range(-20, 21))
        and Fr(1) in E2 and all(1 / Fr(2) ** n == Fr(2) ** -n for n in range(-20, 21)))
V.vf(Q["a2"], grp2)
V.ok(grp2 and Fr(1, 2) not in {Fr(2) ** n for n in range(0, 40)}
     and POINTS["a2"] == ([Fr(1)] * 7, [Fr(2) ** n for n in range(-3, 4)]),
     "a2 : produit, neutre 2⁰ = 1, inverses 2⁻ⁿ ; {2ⁿ, n ∈ ℕ} ne contient pas 1/2 ; échelle du schéma")
loi3 = lambda x, y: x + y - 3
neutres3 = [e_ for e_ in ENT if all(loi3(x, e_) == x == loi3(e_, x) for x in ENT)]
inv10 = [y for y in range(-100, 101) if loi3(10, y) == neutres3[0] == loi3(y, 10)]
V.saisies(Q["a3"], inv10[0], 0)
V.ok(neutres3 == [3] and inv10 == [-4] and all(loi3(x, 6 - x) == 3 for x in ENT)
     and all(loi3(loi3(x, y), z) == loi3(x, loi3(y, z)) for x in range(-5, 6) for y in range(-5, 6) for z in range(-5, 6))
     and POINTS["a3"] == (5, 5, 3, 3), "a3 : neutre 3, inverse de x = 6 − x, inverse de 10 = −4 ; loi associative ; droite du schéma")
K = list(itertools.product((0, 1), repeat=3))
add2 = lambda u, v: tuple((a_ + b_) % 2 for a_, b_ in zip(u, v))
V.ok([q_.split()[0] for q_ in Q["a4"]["etapes"]] == ["Soient", "En", "Puis,", "Comme"]
     and "xyxy = e" in Q["a4"]["etapes"][0] and "yxy = x" in Q["a4"]["etapes"][1] and "yx = xy" in Q["a4"]["etapes"][2]
     and all(add2(x, x) == (0, 0, 0) for x in K) and all(add2(x, y) == add2(y, x) for x in K for y in K)
     and any(compo(compo(SIG, TAU), compo(SIG, TAU)) != ID for _ in [0])
     and POINTS["a4"] == (True, True),
     "a4 : étapes dans l'ordre ; contrôle dans (ℤ/2ℤ)³ ; dans S₃, (στ)² ≠ Id : l'hypothèse x² = e y est fausse")
a_, b_, c_ = SIG, TAU, compo(compo(SIG, TAU), SIG)
v5 = [all(not (compo(a, b) == compo(c, a)) or b == c for a in S3 for b in S3 for c in S3),
      all([x for x in S3 if compo(x, a) == b] == [compo(b, inverse(a))] for a in S3 for b in S3),
      all(compo(compo(a, b), compo(a, b)) == compo(compo(a, a), compo(b, b)) for a in S3 for b in S3),
      any(compo(a, b) != compo(b, a) for a in S3 for b in S3),
      all((1 * x, 0 + n) == (x, n) and (x * 1, n + 0) == (x, n) for x in (Fr(-3), Fr(1, 2), Fr(7)) for n in ENT)]
V.cle(Q["a5"], v5)
V.ok(v5 == [False, True, False, True, True] and compo(c_, a_) == compo(a_, b_) and c_ != b_
     and compo(SIG, TAU)[0] == 2 and compo(TAU, SIG)[0] == 3
     and compo(compo(SIG, TAU), compo(SIG, TAU)) != ID == compo(compo(SIG, SIG), compo(TAU, TAU))
     and POINTS["a5"] == ({1: 2, 2: 3, 3: 1}, {1: 3, 2: 1, 3: 2}),
     "a5 : c = στσ vérifie ca = ab, c ≠ b ; xa = b ⟺ x = ba⁻¹ ; (στ)² ≠ σ²τ² = Id ; στ(1) = 2, τσ(1) = 3 ; tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : sous-groupes et morphismes")


def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gpow(z, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, z)
    return r


GA = [(a, b) for a in range(-5, 6) for b in range(-5, 6) if (a, b) != (0, 0)]
H1 = [z for z in GA if gpow(z, 4)[1] == 0]
# z w⁻¹ = z w̄ / |w|² : (z w⁻¹)⁴ est réel si et seulement si (z w̄)⁴ l'est
sg1 = gpow((1, 0), 4)[1] == 0 and all(gpow(gmul(z, (w[0], -w[1])), 4)[1] == 0 for z in H1 for w in H1)
sg2 = abs(1) == 2
sg3 = gmul((1, 1), (1, 1))[0] > 0
sg4 = abs(1 / Fr(1, 2)) <= 1
V.cle(Q["b1"], [sg1, sg2, sg3, sg4])
V.ok(sg1 and set(H1) == {z for z in GA if z[0] == 0 or z[1] == 0 or abs(z[0]) == abs(z[1])}
     and gmul((1, 1), (1, 1)) == (0, 2) and gpow((-1, 1), 4) == (-4, 0)
     and all(abs(w.imag) < 1e-12 for w in POINTS["b1"][0]) and abs(POINTS["b1"][1] - (-4)) < 1e-12,
     "b1 : z⁴ réel ⟺ arg z multiple de π/4 (entiers de Gauss) ; stable par z w⁻¹ ; (1 + i)² = 2i ; (−1 + i)⁴ = −4")
M = range(-300, 301)
V.vf(Q["b2"], {n for n in M if n % 4 == 0 and n % 6 == 0} == {n for n in M if n % 12 == 0})
V.ok(math.lcm(4, 6) == 12 and 24 % 12 == 0 and POINTS["b2"] == [0, 12, 24], "b2 : PPCM(4, 6) = 12 ; multiples communs du schéma")
f1 = [r for r in sp.solve(sp.Symbol("u") ** 3 - 8) if r.is_real]
V.saisies(Q["b3"], int(f1[0] ** 5), 0)
V.ok(f1 == [2] and 2 ** 5 == 32 and Fr(8) * Fr(5, 3) != 32 and POINTS["b3"] == [Fr(2) ** n for n in range(-1, 6)],
     "b3 : f(1)³ = 8 a pour seule solution réelle 2, f(5) = 2⁵ = 32 ; tableau de f(n) = 2ⁿ")
t_ = sp.Symbol("t", real=True)
noy_e = all(sp.simplify(sp.exp(4 * sp.I * k * sp.pi / 2) - 1) == 0 for k in range(-6, 7)) and all(
    sp.simplify(sp.exp(4 * sp.I * v) - 1) != 0 for v in (sp.pi / 4, sp.pi / 3, sp.Rational(1, 2)))
z_ = sp.Symbol("z")
noy_z = set(sp.solve(z_ ** 3 - 1, z_)) == {1, sp.Rational(-1, 2) - sp.sqrt(3) * sp.I / 2, sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2}
noy_i = [n for n in range(-40, 41) if sp.I ** n == 1] == [n for n in range(-40, 41) if n % 4 == 0]
noy_x = set(sp.solve(sp.Symbol("x") ** 2 - 1)) == {-1, 1}
V.ok(noy_e and noy_z and noy_i and noy_x
     and Q["b4"]["droite"] == ["$\\dfrac{\\pi}{2}\\mathbb{Z}$", "$\\mathbb{U}_3$", "$4\\mathbb{Z}$", "$\\{-1, 1\\}$"]
     and [g.split(",")[0] for g in Q["b4"]["gauche"]] == ["$t \\mapsto \\mathrm{e}^{4\\mathrm{i}t}$", "$z \\mapsto z^3$",
                                                          "$n \\mapsto \\mathrm{i}^n$", "$x \\mapsto x^2$"]
     and all(v < 1e-12 for v in POINTS["b4"][0]) and all(abs(w - 1) < 1e-12 for w in POINTS["b4"][1])
     and POINTS["b4"][2] == [1, 1j, -1, -1j, 1] and POINTS["b4"][3] == [1, 1],
     "b4 : noyaux (π/2)ℤ, 𝕌₃, 4ℤ, {−1, 1} (résolutions exactes), paires relues dans l'ordre ; tableau")
x_, y_ = sp.symbols("x y")
cube = sp.expand((x_ + y_) ** 3 - x_ ** 3 - y_ ** 3) == 0
double = sp.expand(2 * (x_ + y_) - 2 * x_ - 2 * y_) == 0 and sp.solve(2 * x_ - y_, x_) == [y_ / 2]
iso = all(2 * (m + n) == 2 * m + 2 * n for m in ENT for n in ENT) and sorted(2 * n for n in range(-30, 31)) == [
    k for k in range(-60, 61) if k % 2 == 0]
consta = all(ID == compo(ID, ID) for _ in ENT) and any(compo(a, b) != compo(b, a) for a in S3 for b in S3)
ker5 = all((a - b) % 4 == 0 for a in ENT for b in ENT if sp.I ** a == sp.I ** b)
V.cle(Q["b5"], [cube, double, iso, not consta, ker5])
V.ok(not cube and double and iso and consta and ker5 and 2 ** 3 == 8 != 1 + 1 and POINTS["b5"] == [(n, 2 * n) for n in range(-2, 3)],
     "b5 : (1 + 1)³ = 8 ≠ 2 ; 2x bijective ; n ↦ 2n bijective de ℤ sur 2ℤ ; morphisme constant vers S₃ ; "
     "f(a) = f(b) ⟹ a − b ∈ Ker (avec iⁿ) ; schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : anneaux et corps")
r3, r7 = sp.sqrt(3), sp.sqrt(7)
a, b, c, d = sp.symbols("a b c d", integer=True)
prod3 = sp.expand((a + b * r3) * (c + d * r3))
sa1 = (prod3.coeff(r3, 0) - (a * c + 3 * b * d) == 0 and sp.expand(prod3.coeff(r3, 1) - (a * d + b * c)) == 0)
sa2 = all((Fr(p, 3) * Fr(q, 3) * 3).denominator == 1 for p in range(-9, 10) for q in range(-9, 10))
sa3 = 1 % 3 == 0
sa4 = (0 - 1) >= 0
V.cle(Q["c1"], [sa1, sa2, sa3, sa4])
V.ok(sa1 and Fr(1, 3) * Fr(1, 3) == Fr(1, 9) and (Fr(1, 9) * 3).denominator == 3
     and POINTS["c1"] == ([(2 * 1 + 3 * 1 * -2, 2 * -2 + 1 * 1), (-1 * 4 + 3 * 3 * 1, -1 * 1 + 3 * 4)], Fr(1, 3), 1, -1),
     "c1 : (a + b√3)(c + d√3) = (ac + 3bd) + (ad + bc)√3 ; 1/9 ∉ {a/3} ; 1 ∉ 3ℤ ; −1 ∉ ℝ₊ ; tableau")
V.vf(Q["c2"], (lambda x: 1)(0) == 0)
V.ok(POINTS["c2"] == (0, 0, 0, 0, 1), "c2 : f(0) = g(0) = 0 donne (f − g)(0) = (fg)(0) = 0, mais la constante 1 vaut 1 en 0")
inv7 = sp.radsimp(1 / (8 + 3 * r7))
V.saisies(Q["c3"], int(sp.expand(inv7).coeff(r7, 1)), 0)
V.ok(sp.expand(inv7 - (8 - 3 * r7)) == 0 and sp.expand((8 + 3 * r7) * (8 - 3 * r7)) == 1 and 64 - 63 == 1
     and not sp.sqrt(7).is_rational and POINTS["c3"] == (64, -24, 24, -63, 1),
     "c3 : (8 + 3√7)(8 − 3√7) = 64 − 63 = 1, b = −3 ; tableau des quatre produits")
corps7 = all(len({a_ * x % 7 for x in range(7)}) == 7 for a_ in range(1, 7))
non_int6 = 2 * 3 % 6 == 0 and len({2 * x % 6 for x in range(6)}) < 6
V.ok([q_.split()[0] for q_ in Q["c4"]["etapes"]] == ["Soit", "Si", "$A$", "$1$"] and corps7 and non_int6
     and 1 not in {2 * x for x in ENT} and POINTS["c4"] == [(1, 1), (2, 4), (3, 5), (4, 2), (5, 3), (6, 6)],
     "c4 : étapes dans l'ordre ; dans ℤ/7ℤ, x ↦ ax bijective pour a ≠ 0 ; ℤ/6ℤ non intègre ; x ↦ 2x non surjective sur ℤ")
A2, B2 = sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]])
binome = (A2 + B2) ** 2 == A2 ** 2 + 2 * A2 * B2 + B2 ** 2
# morphisme d'anneaux de ℤ dans ℤ/5ℤ : les inversibles ±1 ont des images inversibles
inv_morph = all(any((n % 5) * k % 5 == 1 for k in range(5)) for n in (-1, 1))
integ = all(sp.expand((p + q * r3) * (s + t * r3)) != 0 for p, q, s, t in itertools.product(range(-3, 4), repeat=4)
            if (p, q) != (0, 0) and (s, t) != (0, 0))
morph3 = 3 * 1 == 1 and 3 * (2 * 2) == (3 * 2) * (3 * 2)
Pinv = sp.Matrix([[2, 1], [1, 1]])
Bx = sp.Matrix(2, 2, sp.symbols("b0:4"))
simpl = sp.solve(list(Pinv * Bx), list(Bx)) == {s_: 0 for s_ in Bx}
V.cle(Q["c5"], [binome, inv_morph, integ, morph3, simpl])
V.ok(not binome and A2 * B2 != B2 * A2 and integ and not morph3 and simpl and Pinv.det() == 1
     and POINTS["c5"] == (((1, 0), (0, 0)), ((0, 0), (0, 1))),
     "c5 : dans M₂(ℝ), ab ≠ ba et (a + b)² ≠ a² + 2ab + b² ; ℤ[√3] sans diviseur de zéro ; 3 × 1 ≠ 1 ; P inversible, PB = 0 ⟹ B = 0")

# ================================================================ épreuve
V.titre("Épreuve : la loi x + y + xy")
x, y, z = sp.symbols("x y z")
st = lambda u, v: u + v + u * v
fact = [sp.expand(c_ - (1 + st(x, y))) == 0 for c_ in ((1 + x) * (1 + y), (1 + x) + (1 + y), 1 + x * y, (1 - x) * (1 - y))]
V.cle(Q["x1"], fact)
V.ok(fact == [True, False, False, False] and st(-2, 0) == -2 and POINTS["x1"] == [0, 0, 0],
     "x1 : 1 + x ⋆ y = (1 + x)(1 + y) (développement) ; (−2) ⋆ 0 = −2 hors de G ; modèle d'aire")
neutre = sp.expand(st(x, 0) - x) == 0 and sp.expand(st(0, x) - x) == 0 and 0 > -1
V.vf(Q["x2"], neutre)
V.ok(neutre and sp.expand(st(x, 1) - (2 * x + 1)) == 0 and sp.solve(2 * x + 1 - x, x) == [-1]
     and POINTS["x2"] == ([(0, 1), (1, 2), (2, 3)], [Fr(-1, 2), 0, 3]), "x2 : x ⋆ 0 = x ; x ⋆ 1 = 2x + 1 ; φ(0) = 1 (schéma)")
sol3 = sorted(sp.solve(st(x, x) - 8, x))
V.saisies(Q["x3"], [s_ for s_ in sol3 if s_ > -1][0], 0)
V.ok(sol3 == [-4, 2] and st(2, 2) == 8 and POINTS["x3"] == (8, 8, [-4, 2]),
     "x3 : (1 + x)² = 9, solutions réelles −4 et 2, seule 2 est dans G ; courbe du schéma")
inv_x = 1 / (1 + x) - 1
V.ok([q_.split()[0] for q_ in Q["x4"]["etapes"]] == ["Interne", "Associative", "Neutre", "Inverse"]
     and sp.expand(st(st(x, y), z) - st(x, st(y, z))) == 0 and sp.simplify(st(x, inv_x)) == 0 and sp.simplify(st(inv_x, x)) == 0
     and sp.simplify(inv_x + x / (1 + x)) == 0 and all(v == 0 for v in POINTS["x4"][0]) and all(v == 0 for v in POINTS["x4"][1])
     and all(POINTS["x4"][2]), "x4 : associativité, inverse 1/(1 + x) − 1 = −x/(1 + x) (calcul formel), étapes dans l'ordre ; tableau")
phi = lambda u: 1 + u
V.ok(Q["x5"]["droite"] == ["$1$", "$\\varphi(x)\\,\\varphi(y)$", "$t - 1$", "$\\{0\\}$"] and phi(0) == 1
     and sp.expand(phi(st(x, y)) - phi(x) * phi(y)) == 0 and all(phi(t - 1) == t for t in RAT if t > 0)
     and [u for u in RAT if u > -1 and phi(u) == 1] == [0] and POINTS["x5"] == ([(0, 1), (2, 3)], [0, 2]),
     "x5 : φ(0) = 1, φ(x ⋆ y) = φ(x)φ(y), φ⁻¹(t) = t − 1, Ker φ = {0} (paires relues dans l'ordre) ; graphe")
p6 = 1
for _ in range(4):
    p6 = st(p6, 1)
V.saisies(Q["x6"], p6, 0)
V.ok(p6 == 31 == 2 ** 5 - 1 and POINTS["x6"] == ([1, 3, 7, 15, 31], [2, 4, 8, 16, 32]),
     "x6 : 1, 3, 7, 15, 31 = 2⁵ − 1 ; tableau des puissances")
invs = lambda u: Fr(1) / (1 + u) - 1
G_R = [u for u in RAT if u > -1]
h0 = all(invs(u) <= 0 for u in G_R if u <= 0)
pw = {Fr(2) ** n - 1 for n in range(-12, 13)}
h1 = (all(st(Fr(2) ** m - 1, Fr(2) ** n - 1) == Fr(2) ** (m + n) - 1 for m in range(-6, 7) for n in range(-6, 7))
      and all(invs(Fr(2) ** n - 1) == Fr(2) ** -n - 1 for n in range(-6, 7)) and Fr(0) in pw)
h2 = all(invs(Fr(n)) in {Fr(k) for k in range(0, 100)} for n in range(0, 10))
h3 = all(st(u, v) > -1 and isinstance(st(u, v), Fr) for u in G_R for v in G_R) and all(invs(u) > -1 for u in G_R)
h4 = all(abs(st(u, v)) < 1 for u in G_R if abs(u) < 1 for v in G_R if abs(v) < 1)
V.cle(Q["x7"], [h0, h1, h2, h3, h4])
V.ok(invs(Fr(-1, 2)) == 1 and invs(Fr(1)) == Fr(-1, 2) and st(Fr(1, 2), Fr(1, 2)) == Fr(5, 4)
     and POINTS["x7"] == (1, Fr(-1, 2), Fr(5, 4), Fr(9, 4)),
     "x7 : inverses de −1/2 et de 1, 1/2 ⋆ 1/2 = 5/4 ; sous-groupes {2ⁿ − 1} et ℚ ∩ G (tableau des images par φ)")
top = lambda u, v: u + v + 1
psi = lambda u: u - 1
transp = sp.expand(psi(x + y) - top(psi(x), psi(y))) == 0 and sp.expand(psi(x * y) - st(psi(x), psi(y))) == 0
ECH = [Fr(-7), Fr(-3, 2), Fr(-1), Fr(-1, 2), Fr(0), Fr(1, 3), Fr(4)]
inversibles = [u for u in ECH if u != -1 and st(u, invs(u)) == 0] + [u for u in ECH if u == -1 and any(st(u, v) == 0 for v in RAT)]
V.cle(Q["x8"], [inversibles == [u for u in ECH if u != -1], inversibles == [u for u in ECH if u != 0],
                inversibles == [u for u in ECH if u > -1], inversibles == ECH])
V.ok(transp and psi(0) == -1 and psi(1) == 0 and all(top(u, -1) == u and st(u, 0) == u for u in ECH)
     and all(st(Fr(-1), v) == -1 for v in RAT) and POINTS["x8"][2] == [-1] * 4 and POINTS["x8"][4] == [(-1, 0), (0, 0)],
     "x8 : t ↦ t − 1 transporte + en ⊤ et × en ⋆ ; zéro −1, un 0 ; (−1) ⋆ y = −1 jamais 0 ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q['id']}_corrige" for q in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
