# -*- coding: utf-8 -*-
"""Vérifications du quiz « Variables aléatoires réelles » (notion 161).

Toutes les réponses refaites en fractions exactes (sympy) : lois (somme 1), événements, arbre de la pièce,
lecture du diagramme, espérances, König-Huygens, variances, transformations affines, programme Python exécuté
(loi déduite du code, moyenne d'une grande simulation), intervalles 2σ/√n ; épreuve de la roue (loi déduite
des secteurs de la figure, espérance, écart type, mise équitable, finale 2G − 6, simulation de 400 parties).
Distracteurs reproduits, figures relues (POINTS = calcul), énoncés sans vert, données absentes du cours,
des exercices et de la fiche.

    python verif_quiz.py
"""
import random
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, x  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
R = sp.Rational


def E(loi):
    return sum(p * v for v, p in loi)


def E2(loi):
    return sum(p * v * v for v, p in loi)


def Var(loi):
    return sp.simplify(E2(loi) - E(loi) ** 2)


def Var_def(loi):
    m = E(loi)
    return sp.simplify(sum(p * (v - m) ** 2 for v, p in loi))


def dec(s):
    """« $0{,}35$ » → 7/20."""
    return sp.nsimplify(s.replace("$", "").replace("{,}", ".").replace(",", ".").replace("−", "-").strip(), rational=True)


def proche(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_162.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_85.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V", "VI"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("au plus $3$", "$0{,}15$ | $0{,}4$", "truquée", "bonnes réponses", "$0{,}25$ ; $0{,}2$ ; $0{,}15$", "-10$ avec",
            "$30$ avec", "$E(X^2) = 25$", "$-3$ ou $9$", "$-1$ ou $3$", "V(X + 5)", "-2X + 7", "3X + 1", "randint(1, 5)",
            "\\sigma = 5", "kermesse", "roue", "secteur", "mise de $4$", "2G - 6"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS = ("legV", "otGreen", "otGreenDark!80")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS), "épreuve : figure du contexte sans aucun style vert")
V.ok("0{,}25" not in FIG["a5_enonce"].split("yticklabels")[1].split("]")[1] if "yticklabels" in FIG["a5_enonce"] else True,
     "a5 : l'énoncé ne porte pas les probabilités au-dessus des bâtons (lecture demandée)")
V.ok("PF" not in FIG["a3_enonce"] and "0{,}48" not in FIG["a3_enonce"] and "0{,}24" not in FIG["a3_enonce"],
     "a3 : l'arbre de l'énoncé ne donne ni les chemins ni leurs probabilités")
V.ok("E =" not in FIG["b5_enonce"] and "sigma" not in FIG["b5_enonce"], "b5 : l'énoncé ne donne ni espérance ni écart type")

# ================================================================ quiz 1
V.titre("Quiz 1 : variable aléatoire et loi")
q = Q["a1"]
V.vf(q, False)                                   # « au plus 3 » = {X ≤ 3} ≠ {X ≥ 3}
V.ok("leqslant 3" in q["explication"] and "leqslant 3" in FIG["a1_corrige"], "a1 : {X ⩽ 3} dans le corrigé et la figure")

q = Q["a2"]
p = 1 - (R(15, 100) + R(4, 10) + R(1, 10))
V.ok(p == R(35, 100) and proche(POINTS["a2"]["somme"], 1), "a2 : p = 0,35 et la loi de la figure somme à 1")
V.saisies(q, p)
V.ok(R(15, 100) + R(4, 10) + R(1, 10) == R(65, 100), "a2 : distracteur 0,65 reproduit")

q = Q["a3"]
pp = R(6, 10)
loi = {0: (1 - pp) ** 2, 1: 2 * pp * (1 - pp), 2: pp ** 2}
V.cle(q, [dec(c) == loi[1] for c in q["choix"]])
V.ok(loi[1] == R(48, 100) and sum(loi.values()) == 1 and proche(POINTS["a3"]["X1"], 0.48), "a3 : P(X = 1) = 0,48 (calcul et figure), loi de somme 1")
V.ok(pp * (1 - pp) == R(24, 100) and pp ** 2 == R(36, 100), "a3 : distracteurs 0,24 (un chemin) et 0,36 (PP)")

q = Q["a4"]
vals = range(6)
ens = {"geq": {v for v in vals if v >= 3}, "leq": {v for v in vals if v <= 3}, "gt": {v for v in vals if v > 3}, "lt": {v for v in vals if v < 3}}
cles = ["geq", "leq", "gt", "lt"]
V.ok([re.search(r"\\(geqslant|leqslant|gt|lt) ", d).group(1).replace("slant", "") for d in q["droite"]] == cles,
     "a4 : ordre des événements (≥, ≤, >, <) aligné sur les phrases")
V.ok(len({frozenset(s) for s in ens.values()}) == 4, "a4 : quatre événements distincts (association unique)")

q = Q["a5"]
A5 = [(1, R(1, 10)), (2, R(3, 10)), (3, R(1, 4)), (4, R(1, 5)), (5, R(3, 20))]
P = dict((v, p) for v, p in A5)
V.ok(sum(P.values()) == 1 and proche(POINTS["a5"]["somme"], 1), "a5 : la loi du diagramme somme à 1")
V.ok([(v, float(p)) for v, p in A5] == [(x_, p_) for x_, p_ in FM.A5], "a5 : figure = loi vérifiée")
V.cle(q, [P[3] == R(1, 4), P[1] + P[2] == R(2, 5), P[4] + P[5] == R(35, 100), P[4] + P[5] == R(1, 5),
          max(P, key=P.get) == 5])

# ================================================================ quiz 2
V.titre("Quiz 2 : espérance, variance et écart type")
q = Q["b1"]
loi = [(-10, R(3, 4)), (30, R(1, 4))]
V.vf(q, E(loi) == 10)
V.ok(E(loi) == 0 and (-10 + 30) / 2 == 10, "b1 : E(X) = 0 ; distracteur 10 = moyenne simple")

q = Q["b2"]
loi = [(-2, R(1, 2)), (3, R(3, 10)), (8, R(1, 5))]
V.ok(sum(p for _, p in loi) == 1 and E(loi) == R(3, 2), "b2 : loi de somme 1, E(X) = 1,5")
V.saisies(q, E(loi))
V.ok(R(-2 + 3 + 8, 3) == 3 and E([(2, R(1, 2)), (3, R(3, 10)), (8, R(1, 5))]) == R(7, 2), "b2 : distracteurs 3 (moyenne simple) et 3,5 (signe oublié) reproduits")

q = Q["b3"]
loi = [(0, R(1, 4)), (2, R(1, 2)), (4, R(1, 4))]
V.ok(E(loi) == 2 and E2(loi) == 6 and Var(loi) == 2 == Var_def(loi), "b3 : E = 2, E(X²) = 6, V = 2 (König = définition)")
V.ok(POINTS["b3"] == {"E": 2, "E2": 6.0} and len(q["etapes"]) == 4, "b3 : figure et 4 étapes")

q = Q["b4"]
s = sp.sqrt(25 - 3 ** 2)
V.cle(q, [sp.simplify(sp.sympify(c.replace("$", "").replace("\\sqrt{22}", "sqrt(22)")) - s) == 0 for c in q["choix"]])
V.ok(s == 4, "b4 : σ = √(25 − 9) = 4")

q = Q["b5"]
Rl = [(-3, R(3, 4)), (9, R(1, 4))]
Sl = [(-1, R(3, 4)), (3, R(1, 4))]
sR, sS = sp.sqrt(Var(Rl)), sp.sqrt(Var(Sl))
V.ok(Var(Rl) == 27 == Var_def(Rl) and Var(Sl) == 3 and sR == 3 * sp.sqrt(3) and sS == sp.sqrt(3), "b5 : V(R) = 27, V(S) = 3")
V.ok([(v * 3, p) for v, p in Sl] == Rl, "b5 : R = 3S")
V.cle(q, [E(Rl) == 0 and E(Sl) == 0, sR == 3 * sS, sS < sR, E(Rl) > 0, Var(Rl) == 3 * Var(Sl)])
V.ok("-3, 9" in FIG["b5_enonce"].replace("{", "").replace("}", "") or ("-3" in FIG["b5_enonce"] and "9" in FIG["b5_enonce"]), "b5 : la figure porte les valeurs -3 et 9")

# ================================================================ quiz 3
V.titre("Quiz 3 : transformation affine et simulation")
q = Q["c1"]
ex = [(0, R(1, 2)), (6, R(1, 2))]
V.ok(Var(ex) == 9 and Var([(v + 5, p) for v, p in ex]) == 9, "c1 : exemple de la figure, V(X) = V(X + 5) = 9")
V.vf(q, Var([(v + 5, p) for v, p in ex]) == 14)

q = Q["c2"]
VY = (-2) ** 2 * 3 ** 2
V.ok(VY == 36 and -2 * 9 + 7 == -11, "c2 : V(Y) = 36 ; distracteur −11 reproduit")
V.saisies(q, sp.Integer(VY))

q = Q["c3"]
EY, sY = 3 * R(-1, 2) + 1, abs(3) * 2
V.ok(EY == R(-1, 2) and sY == 6, "c3 : E(Y) = −0,5 et σ(Y) = 6")
lus = [tuple(dec(t) for t in re.findall(r"= (-?[\d{},]+)\$", c)) for c in q["choix"]]
V.cle(q, [l == (EY, sY) for l in lus])

q = Q["c4"]
code = re.search(r"```python\n(.*?)```", q["enonce"], re.S).group(1)
env = {}
exec(code, env)
loi = [(7, R(1, 5)), (-1, R(4, 5))]
V.ok(E(loi) == R(3, 5), "c4 : E = 7/5 − 4/5 = 0,6")
random.seed(12)
m = env["moyenne"](200000)
V.ok(abs(m - 0.6) < 0.03, f"c4 : le programme exécuté donne une moyenne de {m:.4f} sur 200 000 parties (proche de 0,6)")
V.saisies(q, E(loi))
V.ok(proche(POINTS["c4"]["finale"], 0.6, 0.06), "c4 : la simulation de la figure finit près de 0,6")

q = Q["c5"]
h100, h400 = 2 * 5 / sp.sqrt(100), 2 * 5 / sp.sqrt(400)
V.ok(h100 == 1 and h400 == R(1, 2), "c5 : 2σ/√n = 1 (n = 100) et 0,5 (n = 400)")
V.cle(q, [h100 == 1, (2 - h100, 2 + h100) == (1, 3), h400 == h100 / 2, False, 2 * 5 / sp.sqrt(200) == h100 / 2])

# ================================================================ épreuve
V.titre("Épreuve : la roue de la kermesse")
SECT = FM.SECTEURS
V.ok(len(SECT) == 10 and SECT.count(20) == 1 and SECT.count(5) == 2 and SECT.count(0) == 7 and FM.MISE == 4,
     "roue de la figure : 10 secteurs (1 × 20 €, 2 × 5 €, 7 × 0 €), mise 4 € = énoncé")
G = [(g, R(SECT.count(g), 10)) for g in sorted(set(SECT))]
N = [(g - 4, p) for g, p in G]
q = Q["x1"]
vals = sorted(v for v, _ in N)
V.cle(q, [sorted(int(t) for t in re.findall(r"-?\d+", c.replace("$", ""))) == vals for c in q["choix"]])

q = Q["x2"]
pg = sum(p for v, p in N if v >= 1)
V.ok(pg == R(3, 10), "x2 : P(N ⩾ 1) = 0,3")
V.saisies(q, pg)

q = Q["x3"]
V.ok(E(N) == -1 and E(G) == 3 and proche(POINTS["x5"]["E"], -1), "x3 : E(N) = −1 = E(G) − 4")
V.saisies(q, E(N))
V.ok(abs(R(-4 + 1 + 16, 3) - R(433, 100)) < R(1, 100), "x3 : distracteur 4,33 (moyenne simple) reproduit")

q = Q["x4"]
V.cle(q, [E(N) < 0, False, E(N) > 0, E(N) == 0])

q = Q["x5"]
V.ok(E2(N) == 37 and Var(N) == 36 == Var_def(N) and proche(POINTS["x5"]["E2"], 37), "x5 : E(N²) = 37, V(N) = 36 (König = définition)")
V.saisies(q, sp.sqrt(Var(N)))
V.ok(E2(N) + 1 == 38, "x5 : distracteur 38 (signe) reproduit")

q = Q["x6"]
mm = sp.Symbol("m")
V.ok(sp.solve(E(G) - mm, mm) == [3], "x6 : E(G) − m = 0 ⇔ m = 3")
V.saisies(q, sp.Integer(3))

q = Q["x7"]
Np = [(2 * g - 6, p) for g, p in G]
V.ok(Var(G) == Var(N) == 36, "x7 : V(G) = V(N) = 36")
V.ok(E(Np) == 0 and Var(Np) == 144 and sp.sqrt(Var(Np)) == 12 and proche(POINTS["x7"]["E"], 0), "x7 : E(N') = 0, V = 144, σ = 12 (loi directe)")
V.ok(sorted(v for v, _ in Np) == [-6, 4, 34], "x7 : valeurs −6, 4, 34")
V.cle(q, [E(Np) == 0, Var(Np) == 144, sp.sqrt(Var(Np)) == 12, Var(Np) == 66, sp.sqrt(Var(Np)) == 6])
V.ok(2 * 36 - 6 == 66, "x7 : distracteur 66 = 2V − 6 reproduit")

q = Q["x8"]
h = 2 * sp.sqrt(Var(N)) / sp.sqrt(400)
bonne = (E(N) - h, E(N) + h)
V.ok(h == R(3, 5) and bonne == (R(-8, 5), R(-2, 5)), "x8 : 2σ/√n = 0,6, intervalle [−1,6 ; −0,4]")
inter = [tuple(dec(t) for t in re.findall(r"-?\d+(?:\{,\}\d+)?", c.replace("$", ""))) for c in q["choix"]]
V.cle(q, [i == bonne for i in inter])
V.ok(inter[1] == (E(N) - h / 2, E(N) + h / 2) and inter[2] == (E(N) - 12, E(N) + 12) and inter[3] == (3 - h, 3 + h),
     "x8 : distracteurs σ/√n, 2σ sans √n et centré sur E(G) reproduits")

V.fin()
