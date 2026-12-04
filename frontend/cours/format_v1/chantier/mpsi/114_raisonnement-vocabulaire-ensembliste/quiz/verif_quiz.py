# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Raisonnement et vocabulaire ensembliste » (MPSI, notion 114).

Les tables de vérité sont recalculées ; chaque négation proposée est comparée, dans tous les modèles finis d'une
petite taille, à la négation de l'énoncé (ce qui distingue chaque distracteur) ; les équations sont résolues avec
sympy ; les récurrences sont calculées sur de nombreux rangs ; les ensembles (opérations, produit cartésien, images
réciproques, classes) sont calculés ; les propriétés des relations sont testées sur des intervalles d'entiers ; la
moitié entière et g sont calculées jusqu'à plusieurs milliers ; valeurs des figures relues dans POINTS ; figures
d'énoncé sans vert ni réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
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
x, y = sp.symbols("x y")


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def ensemble(t):
    """Ensemble d'entiers écrit « $\\{2, 6\\}$ » ; ∅ pour « \\varnothing »."""
    if "varnothing" in t:
        return set()
    m = re.search(r"\\\{([^}]*)\\\}", t)
    return {int(v) for v in re.findall(r"-?\d+", m.group(1))}


def intervalle(t):
    m = re.fullmatch(r"\$\[(-?\d+)\\,;(-?\d+)\]\$", t.strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


def moitie(n):
    return n // 2


def g(n):
    k = 0
    while n:
        n, k = n // 2, k + 1
    return k


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_479.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_417.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P6[0:2], P6[2:4], P6[4:6]], "les trois quiz se partagent les six parties (2 + 2 + 2)")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == [P6[0], P6[1], P6[2], P6[4], P6[5]], "l'épreuve porte sur les parties I, II, III, V et VI")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30, "épreuve : 30 min au plus")


# --- données absentes des sources
def norm(t):
    t = t.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for a, b in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                 (BS + ",", ""), (BS + ";", ""), (BS + " ", "")):
        t = t.replace(a, b)
    return re.sub(r"\s+", "", t)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["est minorée", "(2 \\gt 3) \\Rightarrow (\\pi = 3)", "(P \\text{ ou } Q) \\Rightarrow R", "\\sqrt{3}",
           "x + y \\gt 2", "n^2 + n", "f(x) + 2f(-x) = x^2", "\\sqrt{2x + 8} = x", "u_{n+2} = 5u_{n+1} - 6u_n",
           "u_0 = 2", "10^n + 1", "u_{n+1} = u_0 + u_1 + \\dots + u_n", "A = \\{1, 2, 4, 6\\}", "B = \\{2, 3, 6, 7\\}",
           "E = \\{0, 1, 2\\}", "F = \\{p, q, r, s\\}", "x^2 - 2x", "n \\mapsto 2n + 1", "\\{1, 2, \\dots, 20\\}",
           "\\dfrac{2x + 1}{x - 1}", "b = 2^k a", "\\left\\lfloor \\dfrac{n}{2} \\right\\rfloor", "f(11) = 5",
           "f(12) = 6", "g(11) = 4"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("minorée", "lfloor \\dfrac{n}{2}", "puissance de $2$"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")

# ================================================================ quiz 1
V.titre("Quiz 1 : logique et modes de raisonnement")
# a1 : la négation proposée, comparée dans tous les modèles finis (x ∈ {0, 1, 2}, m ∈ {1, 2, 3}, f à valeurs dans 0..4)
X1, M1 = range(3), range(1, 4)
choix1 = [
    lambda fv: all(any(fv[t] < m for t in X1) for m in M1),
    lambda fv: any(all(fv[t] < m for t in X1) for m in M1),
    lambda fv: all(any(fv[t] <= m for t in X1) for m in M1),
    lambda fv: all(all(fv[t] < m for t in X1) for m in M1),
]
fonctions = list(itertools.product(range(5), repeat=3))
minoree = [any(all(fv[t] >= m for t in X1) for m in M1) for fv in fonctions]
equiv = [all(c(fv) == (not mi) for fv, mi in zip(fonctions, minoree)) for c in choix1]
V.cle(Q["a1"], equiv)
e1 = Q["a1"]["enonce"]
V.ok("\\exists m \\in \\mathbb{R},\\ \\forall x \\in \\mathbb{R},\\ f(x) \\ge m" in e1
     and Q["a1"]["choix"][0] == "$\\forall m \\in \\mathbb{R},\\ \\exists x \\in \\mathbb{R},\\ f(x) \\lt m$",
     "a1 : la formule de l'énoncé et sa négation mécanique (∃ ↔ ∀, ≥ → <) sont celles qu'on teste")
V.ok(POINTS["a1"] == (("exists", "forall", ">="), ("forall", "exists", "<")), "a1 : schéma : ∃ ∀ ≥ devient ∀ ∃ <")

P2, Q2 = 2 > 3, math.pi == 3
V.vf(Q["a2"], (not P2) or Q2)
table2 = [(not p) or q for p, q in itertools.product([True, False], repeat=2)]
V.ok(POINTS["a2"] == table2 == [True, False, True, True] and not P2 and not Q2, "a2 : table de P ⇒ Q ; ici P et Q fausses")

faux3 = sum(1 for p, q, r in itertools.product([True, False], repeat=3) if not ((not (p or q)) or r))
V.saisies(Q["a3"], faux3, 0)
V.ok(faux3 == 3 == POINTS["a3"], "a3 : 3 lignes fausses (schéma compris)")
V.ok(sum(1 for p, q, r in itertools.product([True, False], repeat=3) if (p != q) and not r) == 2,
     "a3 : avec un « ou » exclusif on trouverait 2 (erreur fréquente)")

g4, d4 = Q["a4"]["gauche"], Q["a4"]["droite"]
V.ok("sqrt{3}" in g4[0] and "absurde" in d4[0] and "x + y" in g4[1] and "contraposition" in d4[1]
     and "n^2 + n" in g4[2] and "cas" in d4[2] and "f(-x)" in g4[3] and "analyse" in d4[3],
     "a4 : énoncés et raisonnements associés dans l'ordre")
V.ok(sp.sqrt(3).is_rational is False and all((n * n + n) % 2 == 0 for n in range(-300, 300)),
     "a4 : √3 irrationnel ; n² + n toujours pair")
grille4 = [Fr(k, 4) for k in range(-20, 21)]
V.ok(all((a > 1 or b > 1) for a in grille4 for b in grille4 if a + b > 2) and not (2 > 1 and 2 + (-5) > 2),
     "a4 : x + y > 2 ⇒ x > 1 ou y > 1 sur une grille ; la réciproque tombe avec (2 ; −5)")
fa, fb = sp.symbols("fa fb")
s4 = sp.solve([fa + 2 * fb - x ** 2, fb + 2 * fa - x ** 2], [fa, fb])
V.ok(sp.simplify(s4[fa] - x ** 2 / 3) == 0 and sp.simplify(x ** 2 / 3 + 2 * (-x) ** 2 / 3 - x ** 2) == 0,
     "a4 : l'analyse donne f(x) = x²/3, et la synthèse vérifie")

cands5 = sorted(sp.solve(x ** 2 - 2 * x - 8, x))
sols5 = sorted(s for s in cands5 if sp.sqrt(2 * s + 8) == s)
sol_sympy = sorted(sp.solveset(sp.Eq(sp.sqrt(2 * x + 8), x), x, sp.Interval(-4, sp.oo)))
V.ok(cands5 == [-2, 4] and sols5 == [4] == sol_sympy and POINTS["a5"] == ([-2, 4], [4]),
     "a5 : candidats −2 et 4, seule solution 4 (sympy et schéma)")
V.cle(Q["a5"], [all(s ** 2 - 2 * s - 8 == 0 for s in sols5), set(sols5) == {-2, 4}, set(cands5) > set(sols5),
                 set(sols5) == {4}, set(cands5) == set(sols5)])

# ================================================================ quiz 2
V.titre("Quiz 2 : récurrence et ensembles")
u = [2, 5]
for _ in range(40):
    u.append(5 * u[-1] - 6 * u[-2])
V.ok(all(u[n] == 2 ** n + 3 ** n for n in range(len(u))) and POINTS["b1"] == u[:6],
     "b1 : u_n = 2^n + 3^n sur 42 rangs ; valeurs du schéma")
V.ok(sorted(sp.roots(x ** 2 - 5 * x + 6)) == [2, 3] and Q["b1"]["choix"][Q["b1"]["bonne"]] == "Une récurrence double",
     "b1 : équation caractéristique de racines 2 et 3 ; clé : récurrence double")

V.vf(Q["b2"], all((10 ** n + 1) % 9 == 0 for n in range(200)))
V.ok(all(10 ** (n + 1) + 1 == 10 * (10 ** n + 1) - 9 for n in range(200)) and all((10 ** n + 1) % 9 == 2 for n in range(200)),
     "b2 : hérédité juste, mais reste 2 à tous les rangs")
V.ok(POINTS["b2"] == ([10 ** n + 1 for n in range(5)], [2] * 5), "b2 : tableau du schéma")

v3 = [1]
for _ in range(40):
    v3.append(sum(v3))
V.saisies(Q["b3"], v3[7], 0)
V.ok(v3[7] == 64 and all(v3[n] == 2 ** (n - 1) for n in range(1, 41)) and POINTS["b3"] == v3[:8],
     "b3 : u_n = 2^(n−1) pour 1 ≤ n ≤ 40, u_7 = 64 ; schéma")

E4 = set(range(1, 9))
m4 = re.search(r"A = \\\{([^}]*)\\\}\$ et \$B = \\\{([^}]*)\\\}", Q["b4"]["enonce"])
A4, B4 = ({int(v) for v in m4.group(k).split(",")} for k in (1, 2))
calc4 = [A4 & B4, A4 - B4, E4 - (A4 | B4), (E4 - A4) & B4]
V.ok([ensemble(d) for d in Q["b4"]["droite"]] == calc4 and POINTS["b4"] == tuple(sorted(c) for c in calc4),
     f"b4 : ensembles calculés et associés dans l'ordre {calc4}")
V.ok(sorted((E4 - A4) | (E4 - B4)) == [1, 3, 4, 5, 7, 8], "b4 : complémentaire de l'intersection (erreur fréquente)")

E5, F5 = [0, 1, 2], ["p", "q", "r", "s"]
prod5 = set(itertools.product(E5, F5))
V.cle(Q["b5"], [len(prod5) == 12, ("p", 0) in prod5, 2 ** len(prod5) == 4096, {(0, b) for b in F5} <= prod5,
                prod5 == set(itertools.product(F5, E5))])
V.ok(POINTS["b5"] == (12, 4096), "b5 : 12 couples, 4 096 parties (schéma)")

# ================================================================ quiz 3
V.titre("Quiz 3 : applications et relations")
f1 = x ** 2 - 2 * x
dom = sp.Interval(-1, 2)
im1 = (sp.minimum(f1, x, dom), sp.maximum(f1, x, dom))
V.cle(Q["c1"], [intervalle(c) == im1 for c in Q["c1"]["choix"]])
V.ok(im1 == (-1, 3) and POINTS["c1"] == (-1.0, 3.0) and intervalle(Q["c1"]["choix"][1]) == tuple(sorted((f1.subs(x, -1), f1.subs(x, 2))))
     and ensemble(Q["c1"]["choix"][3]) == {0, 3}, "c1 : image [−1 ; 3] ; distracteurs : images des bornes")

Z = range(-200, 200)
img2 = {2 * n + 1 for n in Z}
inj2 = len(img2) == len(Z)
surj2 = all(v in img2 for v in range(-150, 150))
V.vf(Q["c2"], inj2 and surj2)
V.ok(inj2 and not surj2 and 0 not in img2 and POINTS["c2"][1] == [-2, 0, 2, 4], "c2 : injective, pas surjective (pairs sans antécédent)")

E3 = range(1, 21)
R3 = lambda a, b: (a - b) % 6 == 0  # noqa: E731
eq3 = all(R3(a, a) for a in E3) and all(R3(b, a) for a in E3 for b in E3 if R3(a, b)) \
    and all(R3(a, c) for a in E3 for b in E3 for c in E3 if R3(a, b) and R3(b, c))
cl2 = [b for b in E3 if R3(2, b)]
V.saisies(Q["c3"], len(cl2), 0)
V.ok(eq3 and cl2 == [2, 8, 14, 20] and sum(len(c) for c in POINTS["c3"]) == 20 and POINTS["c3"][1] == cl2,
     "c3 : relation d'équivalence ; cl(2) = {2, 8, 14, 20} ; partition de E")

f4 = (2 * x + 1) / (x - 1)
inv4 = sp.solve(sp.Eq(f4, y), x)
V.ok(len(inv4) == 1 and sp.simplify(inv4[0] - (y + 1) / (y - 2)) == 0, "c4 : unique solution x = (y + 1)/(y − 2)")
V.ok(sp.simplify(f4.subs(x, (y + 1) / (y - 2)) - y) == 0 and sp.simplify(((y + 1) / (y - 2)).subs(y, f4) - x) == 0,
     "c4 : f ∘ f⁻¹ = Id et f⁻¹ ∘ f = Id")
V.ok(sp.solve(sp.Eq(f4, 2), x) == [] and sp.solve(sp.Eq((y + 1) / (y - 2), 1), y) == [],
     "c4 : 2 n'a pas d'antécédent ; la solution n'est jamais 1")
V.ok(sp.expand(2 * x + 1 - y * (x - 1) + ((y - 2) * x - (y + 1))) == 0 and POINTS["c4"] == (5.0, 2.0),
     "c4 : étape 2 : 2x + 1 = y(x − 1) ⟺ (y − 2)x = y + 1 ; schéma f(2) = 5")
et4 = Q["c4"]["etapes"]
V.ok("Fixer $y" in et4[0] and "(y - 2)x = y + 1" in et4[1] and "dfrac{y + 1}{y - 2}" in et4[2] and "x \\ne 1" in et4[3]
     and "bijective" in et4[4], "c4 : étapes dans l'ordre logique")


def R5(a, b):
    if b % a:
        return False
    q = b // a
    return q & (q - 1) == 0


N5 = range(1, 61)
refl5 = all(R5(a, a) for a in N5)
sym5 = all(R5(b, a) for a in N5 for b in N5 if R5(a, b))
anti5 = all(a == b for a in N5 for b in N5 if R5(a, b) and R5(b, a))
trans5 = all(R5(a, c) for a in N5 for b in N5 for c in N5 if R5(a, b) and R5(b, c))
total5 = all(R5(a, b) or R5(b, a) for a in N5 for b in N5)
V.cle(Q["c5"], [refl5, sym5, refl5 and anti5 and trans5, total5, R5(3, 24)])
V.ok(not R5(1, 3) and not R5(3, 1) and POINTS["c5"] == [[1, 2, 4, 8], [3, 6, 12, 24]]
     and all(R5(a, b) for ch in POINTS["c5"] for a, b in zip(ch, ch[1:])), "c5 : 1 et 3 non comparables ; chaînes du schéma")

# ================================================================ épreuve
V.titre("Épreuve : la moitié entière")
ctx = EXO["contexte"]
V.ok(moitie(11) == 5 and moitie(12) == 6 and g(11) == 4 and POINTS["ex"] == ([11, 5, 2, 1, 0], 4),
     "contexte : f(11) = 5, f(12) = 6, g(11) = 4 (11 → 5 → 2 → 1 → 0)")
tex = textes(FIG["ex_enonce"])
V.ok(not any(s in " ".join(tex) for s in ("6, 7", "512", "8, 9", "20")), "ex_enonce : aucune réponse dans le schéma du contexte")

N = range(0, 5000)
pre3 = [n for n in N if moitie(n) == 3]
V.cle(Q["x1"], [ensemble(c) == set(pre3) for c in Q["x1"]["choix"]])
V.ok(pre3 == [6, 7] == POINTS["x1"] and ensemble(Q["x1"]["choix"][2]) == {moitie(3)}, "x1 : f⁻¹({3}) = {6, 7} ; {1} = f({3})")

img = {moitie(n) for n in range(0, 4002)}
V.vf(Q["x2"], all(p in img for p in range(0, 2000)))
V.ok(all(moitie(2 * p) == p == moitie(2 * p + 1) for p in range(2000)) and POINTS["x2"] is True,
     "x2 : f(2p) = f(2p + 1) = p : surjective, non injective")

pre9 = [n for n in N if moitie(n) <= 9]
V.saisies(Q["x3"], len(pre9), 0)
V.ok(pre9 == list(range(20)) and POINTS["x3"] == 20 and moitie(19) == 9, "x3 : f⁻¹({0, …, 9}) = {0, …, 19}")

g4x, d4x = Q["x4"]["gauche"], Q["x4"]["droite"]
fcts = list(itertools.product(range(3), repeat=3))
inj = [all(a == b for a in range(3) for b in range(3) if h[a] == h[b]) for h in fcts]
ninj = [any(h[a] == h[b] and a != b for a in range(3) for b in range(3)) for h in fcts]
surj = [all(any(h[a] == p for a in range(3)) for p in range(3)) for h in fcts]
nsurj = [any(all(h[a] != p for a in range(3)) for p in range(3)) for h in fcts]
V.ok(all(a != b for a, b in zip(inj, ninj)) and all(a != b for a, b in zip(surj, nsurj)) and any(inj) and any(ninj),
     "x4 : dans les 27 applications de {0, 1, 2} dans lui-même, chaque négation est bien la négation")
V.ok(g4x == ["$f$ est injective", "$f$ est surjective", "$f$ n'est pas injective", "$f$ n'est pas surjective"]
     and "\\Rightarrow n = m" in d4x[0] and d4x[1].startswith("$\\forall p") and "\\exists n" in d4x[1]
     and d4x[2].startswith("$\\exists (n, m)") and "n \\ne m" in d4x[2] and d4x[3].startswith("$\\exists p")
     and "\\forall n" in d4x[3] and "f(n) \\ne p" in d4x[3], "x4 : écritures associées dans l'ordre")
V.ok(moitie(6) == moitie(7), "x4 : f(6) = f(7), le témoin cité dans le corrigé")

cl9 = [m for m in N if moitie(m) == moitie(9)]
N6 = range(0, 60)
RR = lambda a, b: moitie(a) == moitie(b)  # noqa: E731
eqR = all(RR(a, a) for a in N6) and all(RR(b, a) for a in N6 for b in N6 if RR(a, b)) \
    and all(RR(a, c) for a in N6 for b in N6 for c in N6 if RR(a, b) and RR(b, c))
V.cle(Q["x5"], [ensemble(c) == set(cl9) for c in Q["x5"]["choix"]])
V.ok(eqR and cl9 == [8, 9] == POINTS["x5"] and moitie(10) != moitie(9), "x5 : R équivalence, cl(9) = {8, 9}")

V.ok(all(2 ** (g(n) - 1) <= n < 2 ** g(n) for n in range(1, 20000)), "x6 : 2^(g(n)−1) ≤ n < 2^g(n) pour n < 20 000")
V.ok(all(1 <= moitie(n + 1) <= n and g(n + 1) == 1 + g(moitie(n + 1)) for n in range(1, 20000))
     and all(moitie(n + 1) < n for n in range(2, 20000)), "x6 : m = f(n + 1) ∈ [1 ; n], g(n + 1) = 1 + g(m), et m < n dès n ≥ 2")
V.ok(all(2 * moitie(n + 1) <= n + 1 <= 2 * moitie(n + 1) + 1 for n in range(20000)), "x6 : 2m ≤ n + 1 ≤ 2m + 1")
et6 = Q["x6"]["etapes"]
V.ok(et6[0].startswith("Poser $P(n)$") and et6[1].startswith("Initialisation") and "pour tout $k$" in et6[2]
     and "m = f(n + 1)" in et6[3] and "2m" in et6[4] and POINTS["x6"] == (13, 6, 4, 3), "x6 : étapes dans l'ordre ; schéma 13 → 6")

min10 = min(n for n in range(1, 5000) if g(n) == 10)
V.saisies(Q["x7"], min10, 0)
V.ok(min10 == 512 == POINTS["x7"] and g(1024) == 11 and g(511) == 9 and g(1023) == 10, "x7 : 512 ; g(1 024) = 11, g(511) = 9")

anti = all(a == b for a in N6 for b in N6 if RR(a, b) and RR(b, a))
paires = {frozenset(m for m in range(0, 200) if moitie(m) == p) for p in range(100)}
partition = all(len(c) == 2 for c in paires) and set().union(*paires) == set(range(200)) and sum(len(c) for c in paires) == 200
v8 = [moitie(6) == moitie(7), all(moitie(2 * p) == p for p in range(1000)), anti, partition,
      all(moitie(n + 1) == n for n in range(1, 100))]
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == v8, "x8 : verdicts du schéma")

# ================================================================ figures
V.titre("Figures")
t_c4 = " ".join(textes(FIG["c4_enonce"]))
V.ok("y = 5" not in t_c4 and "f^{-1}" not in t_c4 and "y = 2" in t_c4 and "x = 1" in t_c4,
     "c4_enonce : asymptotes seulement, aucune étape de la résolution")
larg = []
for nom, code in FIG.items():
    for t in textes(code):
        if "\\lt" in t or "\\gt" in t:
            larg.append(nom)
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(all(f"$({a}, {b})$" in FIG["b5_corrige"] for a in E5 for b in F5) and "(p, 0)" in FIG["b5_corrige"]
     and FM.F_B5 == F5 and FM.E_B5 == E5, "b5_corrige : les 12 couples de E × F de l'énoncé, et (p, 0)")
V.ok(sorted(FM.A_B4) == sorted(A4) and sorted(FM.B_B4) == sorted(B4), "b4_corrige : mêmes ensembles A et B que l'énoncé")

V.fin()
