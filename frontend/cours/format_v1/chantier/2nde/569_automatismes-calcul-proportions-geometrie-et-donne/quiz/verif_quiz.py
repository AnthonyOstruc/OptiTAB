# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Automatismes : calcul, proportions, géométrie et données » (Seconde, notion 569).

Chaque calcul est refait en valeurs exactes (fractions) ; les développements sont contrôlés avec sympy ; les
équations sont résolues ; les choix des QCM et des cases à cocher sont relus dans le texte (nombres, couples,
fractions) puis comparés au calcul ; les distracteurs sont rattachés à l'erreur qu'ils représentent ; les lectures
graphiques (profil, courbes) sont recalculées et balayées finement ; la figure de Thalès est contrôlée (parallèle,
échelle) ; valeurs des figures relues dans POINTS ; figures d'énoncé sans vert ni réponse ; données absentes du
cours, des exercices et de la fiche.

    python verif_quiz.py
"""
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
x = sp.Symbol("x")


def textes(code):
    return [t.replace("\\strut ", "") for t in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def nombre(t):
    """Premier nombre écrit dans un texte (espaces fines et virgule décimale françaises)."""
    t = t.replace(BS + ",", "").replace("{,}", ".").replace("−", "-")
    m = re.search(r"-?\d+(?:\.\d+)?", t)
    return Fr(m.group(0)) if m else None


def nombres(t):
    t = t.replace(BS + ",", "").replace("{,}", ".").replace("−", "-")
    return [Fr(v) for v in re.findall(r"-?\d+(?:\.\d+)?", t)]


def frac(t):
    m = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$", t.strip())
    return Fr(int(m.group(1)), int(m.group(2)))


def expr(t):
    t = t.strip().strip("$").replace("^", "**").replace(")(", ")*(")
    t = re.sub(r"(\d)x", r"\1*x", t)
    t = re.sub(r"x\(", "x*(", t)
    return sp.sympify(t, locals={"x": x})


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_571.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_509.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P8 = V.QUIZ["parties"]
V.ok(len(P8) == 8 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P8)) and "## IX." not in cours,
     "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([b["parties"] for b in QZ] == [P8[0:3], P8[3:5], P8[5:8]], "les trois quiz se partagent les huit parties (3 + 2 + 3)")
for b in QZ:
    types = [q["type"] for q in b["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {b['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in b["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {b['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == P8[1:8], "l'épreuve porte sur les parties II à VIII")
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
DONNEES = ["\\dfrac{5}{8} + \\dfrac{1}{6}", "0{,}000\\,35", "7x - 4 = 3x + 10", "(x - 6)^2", "(x + 6)(x - 6)", "x(x - 6)",
           "coûte $140$ €", "augmente de $15\\,\\%$", "3{,}7\\ \\mathrm{m^2}", "$7$ cm, $24$ cm et $25$ cm", "$252$ km/h",
           "rayon $2$ et de hauteur $5$", "rayon $3$ et de hauteur $4$", "Boule de rayon $3$", "base carrée de côté $6$",
           "AD = 4", "AB = 10", "BC = 15", "2x^2 - 5", "$4$ boules rouges", "$14$ (coefficient $3$)",
           "\\dfrac{3}{5} + \\dfrac{1}{2}", "(x - 7)^2", "$2{,}1$ h", "250\\ \\mathrm{cm^3}", "hausses successives de $10\\,\\%$",
           "AB = 400", "BC = 750", "$300$ inscrits", "$360$ en 2026", "$144$ élèves", "inscription est de $8$ €",
           "$1$ h $12$ min", "$14$, $9$, $23$", "$5$ € par inscrit", "$400$ € de la mairie", "$2\\,600$ €"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
for mot in ("course", "inscrit", "altitude", "vélo", "parcours", "mairie"):
    V.ok(mot not in tout.lower(), f"« {mot} » absent du cours, des exercices et de la fiche")

# ================================================================ quiz 1
V.titre("Quiz 1 : calcul, équations, pourcentages")
s1 = Fr(5, 8) + Fr(1, 6)
c1 = [frac(c) for c in Q["a1"]["choix"]]
V.cle(Q["a1"], [c == s1 for c in c1])
V.ok(s1 == Fr(19, 24) == POINTS["a1"] and c1[1:] == [Fr(5 + 1, 8 + 6), Fr(5 + 1, 8 * 6), Fr(5 + 1, 8)],
     "a1 : 19/24 ; distracteurs = (5+1)/(8+6), (5+1)/(8×6), (5+1)/8")

n2 = Fr(35, 100000)
V.vf(Q["a2"], n2 == Fr(35, 10) * Fr(1, 10 ** 4) and 1 <= Fr(35, 10) < 10)
V.ok(Fr(35, 10) * Fr(1, 10 ** 3) == Fr(35, 10000) != n2 and POINTS["a2"] == (n2, Fr(35, 10), -4),
     "a2 : 3,5 × 10⁻⁴ = 0,000 35 ; 3,5 × 10⁻³ = 0,003 5 (erreur fréquente)")

sol3 = sp.solve(sp.Eq(7 * x - 4, 3 * x + 10), x)
V.ok(sol3 == [sp.Rational(7, 2)] and POINTS["a3"] == Fr(7, 2), "a3 : 7x − 4 = 3x + 10 a pour solution 7/2")
V.saisies(Q["a3"], 3.5, 0)
V.ok(Fr(10 - 4, 4) == Fr(3, 2) and Fr(10, 4) == Fr(5, 2), "a3 : 1,5 (−4 mal passé) et 2,5 (−4 oublié) refusés à bon droit")

g4 = [sp.expand(expr(g)) for g in Q["a4"]["gauche"]]
d4 = [sp.expand(expr(d)) for d in Q["a4"]["droite"]]
V.ok(all(sp.simplify(a - b) == 0 for a, b in zip(g4, d4)) and len(set(d4)) == 4, f"a4 : développements associés dans l'ordre {d4}")
V.ok(sp.expand((x + 6) ** 2) - (x ** 2 + 36) == 12 * x, "a4 : sans double produit il manque 12x (erreur fréquente)")

p0 = Fr(140)
k1, k2 = Fr(115, 100), Fr(85, 100)
p1, p2 = p0 * k1, p0 * k1 * k2
v5 = [p2 == p0, k1 * k2 == Fr(9775, 10000), 1 - k1 * k2 == Fr(225, 10000), p1 == 161, 1 - p0 / p1 == Fr(15, 100)]
V.cle(Q["a5"], v5)
V.ok(p2 == Fr(13685, 100) and abs(float(1 - p0 / p1) - 0.1304) < 1e-3 and POINTS["a5"] == (p1, p2, k1 * k2),
     "a5 : 161 €, puis 136,85 € ; il faudrait une baisse d'environ 13 % pour revenir à 140 €")

# ================================================================ quiz 2
V.titre("Quiz 2 : unités et géométrie")
cm2 = Fr(37, 10) * 100 * 100
V.cle(Q["b1"], [nombre(c) == cm2 for c in Q["b1"]["choix"]])
V.ok(cm2 == 37000 == POINTS["b1"] and nombre(Q["b1"]["choix"][1]) == Fr(37, 10) * 100, "b1 : 37 000 cm² ; 370 = conversion de longueur")

V.vf(Q["b2"], 7 ** 2 + 24 ** 2 == 25 ** 2)
V.ok(POINTS["b2"] == (625, 625) and 7 + 24 != 25, "b2 : 49 + 576 = 625 = 25²")

v3 = Fr(252 * 1000, 3600)
V.saisies(Q["b3"], v3, 0)
V.ok(v3 == 70 == POINTS["b3"] and Fr(252) * Fr(36, 10) == Fr(9072, 10) and Fr(252, 60) == Fr(42, 10),
     "b3 : 70 m/s ; 907,2 (× 3,6) et 4,2 (÷ 60) refusés")

vols = [(Fr(1) * 2 ** 2 * 5, True), (Fr(1, 3) * 3 ** 2 * 4, True), (Fr(4, 3) * 3 ** 3, True), (Fr(1, 3) * 6 ** 2 * 5, False)]
lus = [(nombre(d), "pi" in d) for d in Q["b4"]["droite"]]
V.ok(lus == vols == POINTS["b4"], f"b4 : volumes 20π, 12π, 36π, 60 associés dans l'ordre {lus}")
V.ok(3 ** 2 * 4 == 36 and 6 ** 2 * 5 == 180, "b4 : sans le facteur 1/3, 36π et 180 (erreur fréquente)")

AD, AB, BC = 4, 10, 15
r5 = Fr(AD, AB)
DE = r5 * BC
v5b = [DE == 6, r5 == DE / BC, Fr(AD, AB - AD) == DE / BC, Fr(3) / r5 == Fr(15, 2), r5 > 1]
V.cle(Q["b5"], v5b)
A5, B5_, C5_, D5, E5 = FM.A_5, FM.B_5, FM.C_5, FM.D_5, FM.E_5
V.ok(abs(D5[1] - E5[1]) < 1e-9 and abs(B5_[1] - C5_[1]) < 1e-9 and abs(math.dist(A5, B5_) - AB * FM.K5) < 1e-9
     and abs(math.dist(B5_, C5_) - BC * FM.K5) < 1e-9 and abs(math.dist(A5, D5) - AD * FM.K5) < 1e-9
     and abs(math.dist(D5, E5) - float(DE) * FM.K5) < 1e-9 and POINTS["b5"] == (r5, DE, Fr(15, 2)),
     "b5 : figure à l'échelle (AD = 4, AB = 10, BC = 15, DE = 6), (DE) parallèle à (BC)")
V.ok(not any("DE = " in t for t in textes(FIG["b5_enonce"])), "b5_enonce : DE n'est pas donné")

# ================================================================ quiz 3
V.titre("Quiz 3 : graphiques, données, réflexes")


def f1(v):
    return 2 * v * v - 5


couples = [tuple(nombres(c)) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [f1(a) == b for a, b in couples])
V.ok(couples[1] == (-3, 2 * (-9) - 5) and f1(13) == 333 and f1(3) == 13 and POINTS["c1"] == (-3, 13),
     "c1 : f(−3) = 13 ; (−3 ; −23) vient de (−3)² = −9")

rouges, bleues, blanches = 4, 6, 2
pr = Fr(rouges, rouges + bleues + blanches)
V.vf(Q["c2"], pr == Fr(1, 2))
V.ok(pr == Fr(1, 3) and Fr(rouges, bleues + blanches) == Fr(1, 2) and POINTS["c2"] == (pr, Fr(1, 2)),
     "c2 : P(rouge) = 4/12 = 1/3 ; 4/8 = 1/2 est l'erreur annoncée")

notes = [(14, 3), (8, 2), (11, 1)]
moy = Fr(sum(n * c for n, c in notes), sum(c for _n, c in notes))
V.saisies(Q["c3"], moy, 0)
V.ok(moy == Fr(23, 2) == POINTS["c3"] and Fr(14 + 8 + 11, 3) == 11 and Fr(69, 3) == 23, "c3 : 69/6 = 11,5 ; 11 et 23 refusés")

ant4 = sorted(sp.solve(sp.Eq(-(x - 1) ** 2 + 6, 2), x))
et4 = Q["c4"]["etapes"]
V.ok(ant4 == [-1, 3] and POINTS["c4"] == [-1, 3] and "$-1$ et $3$" in et4[-1], "c4 : antécédents de 2 : −1 et 3 (résolution exacte)")
V.ok(all(k in e for k, e in zip(["Repérer", "Tracer", "Marquer", "Lire", "Conclure"], et4)) and "ordonnées" in et4[0],
     "c4 : étapes dans l'ordre de la méthode (on part de l'axe des ordonnées)")
V.ok(-(2 - 1) ** 2 + 6 == 5, "c4 : l'image de 2 vaut 5 (erreur fréquente)")

v5c = [Fr(3, 5) + Fr(1, 2) == Fr(4, 7), sp.expand((x - 7) ** 2) == x ** 2 - 14 * x + 49, Fr(1, 10) * 60 == 6,
       Fr(250, 1000) == Fr(25, 100), Fr(11, 10) ** 2 == Fr(12, 10)]
V.cle(Q["c5"], v5c)
V.ok(Fr(3, 5) + Fr(1, 2) == Fr(11, 10) and Fr(11, 10) ** 2 == Fr(121, 100) and POINTS["c5"] == v5c, "c5 : 11/10 ; 1,21 ; verdicts du schéma")

# ================================================================ épreuve
V.titre("Épreuve : la course solidaire")
ctx = EXO["contexte"]
ab = int(re.search(r"AB = (\d+)\$ m", ctx).group(1))
bc = int(re.search(r"BC = (\d+)\$ m", ctx).group(1))
ac2 = ab * ab + bc * bc
ac = math.isqrt(ac2)
V.ok((ab, bc) == (400, 750) and ac * ac == ac2 and ac == 850 and POINTS["ex"] == (400, 750, 850, 2000),
     "Pythagore exact : AC = 850 m (722 500 est un carré parfait)")
tex = textes(FIG["ex_enonce"])
V.ok(any("400" in t for t in tex) and any("750" in t for t in tex) and not any("850" in t or "2\\,000" in t for t in tex),
     "ex_enonce : 400 m et 750 m ; ni AC ni le tour")

lx1 = [nombre(c) for c in Q["x1"]["choix"]]
V.cle(Q["x1"], [v == ac for v in lx1])
V.ok(lx1[1] == ab + bc and abs(math.sqrt(bc * bc - ab * ab) - float(lx1[2])) < 1 and lx1[3] == Fr(ab + bc, 2),
     "x1 : distracteurs 400 + 750, √(750² − 400²) ≈ 634, moyenne 575")

tour = ab + bc + ac
V.vf(Q["x2"], tour == 2000)

t3 = 1 + Fr(12, 60)
v3x = Fr(6 * tour, 1000) / t3
V.saisies(Q["x3"], v3x, 0)
V.ok(v3x == 10 == POINTS["x3"][1] and abs(12 / 1.12 - 10.7) < 0.05 and abs(10 / 3.6 - 2.8) < 0.05, "x3 : 12 km en 1,2 h ; 10,7 (1,12 h) et 2,8 (m/s) refusés")

n0, n1, sec, droit = 300, 360, 144, 8
V.ok(all(s in ctx for s in ("$300$ inscrits", "$360$ en 2026", "$144$ élèves", "$8$ €")), "contexte : 300, 360, 144 et 8 €")
tx = Fr(n1 - n0, n0)
calc4 = [tx * 100, Fr(sec, n1) * 100, droit * Fr(75, 100), n1 * (1 + tx)]
V.ok([nombre(d) for d in Q["x4"]["droite"]] == calc4 == [20, 40, 6, 432] and POINTS["x4"][1] == Fr(2, 5),
     "x4 : +20 %, 40 %, 6 €, 432 associés dans l'ordre")
V.ok(Fr(60, 360) != tx, "x4 : 60/360 ≈ 16,7 % (diviser par l'arrivée) est bien faux")

prof = FM.PROFIL
alt = FM.alt
pas = [Fr(k, 1000) for k in range(0, 2001)]
racines = []
for a, b in zip(pas, pas[1:]):
    fa, fb = Fr(alt(a)) - 40, Fr(alt(b)) - 40
    if fa == 0 and a not in racines:
        racines.append(a)
    elif fa * fb < 0:
        racines.append(None)
V.ok(racines == [Fr(1, 4), Fr(1)] and POINTS["x5"] == [0.25, 1], f"x5 : balayage au millième : altitude 40 m en {racines}")
km = [set(nombres(c)) if "km" in c else None for c in Q["x5"]["choix"]]
V.cle(Q["x5"], [k == {Fr(1, 4), Fr(1)} for k in km])
V.ok(max(prof, key=lambda p: p[1]) == (0.5, 50), "x5 : 0,5 km est l'abscisse du maximum (distracteur)")

tps = [int(v) for v in re.findall(r"\$(\d+)\$", Q["x6"]["enonce"].split(":")[1].split("Calculer")[0])]
r6 = sorted(tps)
nn = len(r6)
q1, q3 = r6[math.ceil(nn / 4) - 1], r6[math.ceil(3 * nn / 4) - 1]
med = Fr(r6[nn // 2 - 1] + r6[nn // 2], 2)
V.ok(tps == FM.TEMPS and nn == 10 and (q1, q3) == (11, 17) and med == 13 and POINTS["x6"] == (r6, 11, 17, med),
     "x6 : série rangée, Q1 = 11 (rang 3), Q3 = 17 (rang 8), médiane 13")
V.saisies(Q["x6"], q3 - q1, 0)
V.ok(max(tps) - min(tps) == 15, "x6 : l'étendue 15 est refusée")

et7 = Q["x7"]["etapes"]
n7 = sp.solve(sp.Eq(5 * x + 400, 2600), x)
V.ok(n7 == [440] and POINTS["x7"] == 440 and all(k in e for k, e in zip(["On note", "On écrit", "On soustrait", "On divise", "Contrôle"], et7))
     and "2\\,200" in et7[2] and "440" in et7[3], "x7 : 5n + 400 = 2 600, 5n = 2 200, n = 440, étapes dans l'ordre")
V.ok(Fr(2600, 5) - 400 == 120 and 5 * 120 + 400 == 1000, "x7 : diviser trop tôt donne 120 (erreur fréquente)")

v8 = [n1 * Fr(12, 10) * Fr(8, 10) == n1, Fr(10, 1) / Fr(36, 10) < 3, med == 12, ac > ab and ac > bc, 1 + Fr(12, 60) == Fr(12, 10)]
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == v8 and n1 * Fr(96, 100) == Fr(3456, 10), "x8 : 345,6 inscrits ; verdicts du schéma")

V.fin()
