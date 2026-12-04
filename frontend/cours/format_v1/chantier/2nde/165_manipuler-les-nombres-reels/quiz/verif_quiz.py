# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Manipuler les nombres réels » (mathématiques Seconde, notion 165).

Tout est recalculé en fractions exactes : nature des nombres (fraction irréductible, facteurs 2 et 5 du
dénominateur), écriture périodique, intersections et réunions testées point par point sur une grille fine,
distances et inéquations avec valeur absolue, troncatures et arrondis (centième, millième, dixième, chiffres
significatifs), encadrement de √7 par les carrés ; les deux programmes Python sont EXÉCUTÉS (affichages comparés
au texte, version corrigée du x8) ; les valeurs des figures sont relues dans POINTS ; données absentes du cours,
des exercices et de la fiche ; distracteurs = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from fractions import Fraction as F
from math import floor, isqrt, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
FM = V.FIGM


def nb(t):
    """« $-1{,}5$ » → -1.5"""
    return float(t.strip("$").replace("{,}", ".").replace("\\,", "").replace(" ", ""))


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


def decimal(fr):
    """Une fraction est décimale si le dénominateur irréductible n'a que 2 et 5 comme facteurs premiers."""
    q = fr.denominator
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return q == 1


def troncature(fr, n):
    return F(floor(fr * 10 ** n), 10 ** n)


def arrondi(fr, n):
    return F(floor(fr * 10 ** n + F(1, 2)), 10 ** n)


def premier(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def dans(v, a, b, ga, db):
    """v dans l'intervalle de a à b (None = infini), ga / db : bornes incluses."""
    ok_g = True if a is None else (v >= a if ga else v > a)
    ok_d = True if b is None else (v <= b if db else v < b)
    return ok_g and ok_d


GRILLE = [F(i, 4) for i in range(-40, 41)]


def textes_figure(n):
    return " ".join(re.findall(r"\{([^{}]*)\};", FIG[n]))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_160.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_133.txt").read_text(encoding="utf-8")
tout = (cours + exos + fiche).lower()
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les cinq parties du cours")
V.ok({q["partie"] for q in EXO["questions"]} == set(V.QUIZ["parties"]), "l'épreuve a une question dans chaque partie")
for mot in ("21}{28}", "9}{40}", "0{,}135", "randonn", "chambre froide", "53}{3}", "sqrt{7}", "0{,}030", "12{,}4",
            "x + 4|", "x + 3|", "5 / 3", "3{,}5]", "capteur", "5}{37}", "0{,}285", "2{,}645", "round(", "int(", "-18"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "text=otGreenDark")), f"figure d'énoncé « {n} » sans vert")
V.ok(not any(s in textes_figure("a5_enonce") for s in ("sqrt", "entier", "exclu", "inclus", "7}{2}")),
     "a5_enonce : seulement l'intervalle et sa borne 3,5, aucune réponse")

# ================================================================ quiz 1
V.titre("Quiz 1 : ensembles de nombres et intervalles")
x = F(21, 28)
V.ok(x == F(3, 4) and POINTS["a1"] == x and decimal(x) and x.denominator != 1 and x == F(75, 100),
     "a1 : 21/28 = 3/4 = 0,75, décimal non entier")
V.cle(Q["a1"], [False, True, False, False])
V.ok(not decimal(F(1, 3)) and "1}{3}" in FIG["a1_corrige"] and "sqrt{2}" in FIG["a1_corrige"],
     "a1_corrige : exemples 1/3 (rationnel non décimal) et √2 (irrationnel) bien placés")
x = F(9, 40)
V.vf(Q["a2"], decimal(x))
V.ok(x == F(225, 1000) and 40 == 2 ** 3 * 5 and POINTS["a2"] == x, "a2 : 9/40 = 225/1 000 = 0,225")
x = F(135, 999)
V.ok(x == F(5, 37) and POINTS["a3"] == x and abs(float(x) - 0.135135135) < 1e-9 and 999 == 27 * 37 and 135 == 27 * 5,
     "a3 : 0,135 135… = 135/999 = 5/37")
V.saisies(Q["a3"], x.denominator, 0)
for i, (op, I, J, R, txt) in enumerate(FM.A4):
    calc = [(dans(v, *I) and dans(v, *J)) if op == "$\\cap$" else (dans(v, *I) or dans(v, *J)) for v in GRILLE]
    attendu = [False] * len(GRILLE) if R is None else [dans(v, *R) for v in GRILLE]
    V.ok(calc == attendu and txt == Q["a4"]["droite"][i], f"a4 ligne {i + 1} : résultat {txt} vérifié point par point")
I = [(-2, 3, True, True), (0, 5, False, False), (None, 1, True, False), (1, 4, True, True)]
V.ok([(r[1], r[2]) for r in FM.A4] == [(I[0], I[1]), (I[0], I[1]), (I[2], I[3]), ((None, 1, True, True), I[3])],
     "a4 : intervalles de la figure = ceux de l'énoncé (crochets compris)")
a, b = POINTS["a5"]
dans_I = lambda v: a < v <= b  # noqa: E731
entiers = [n for n in range(-10, 10) if dans_I(n)]
V.cle(Q["a5"], [dans_I(-2), (a, b) == (-2, 3.5), dans_I(sqrt(10)), len(entiers) == 6, dans_I(F(7, 2))])
V.ok(entiers == [-1, 0, 1, 2, 3] and "{$3{,}5$}" in FIG["a5_enonce"], "a5 : 5 entiers (−1 à 3) ; borne 3,5 lisible")

# ================================================================ quiz 2
V.titre("Quiz 2 : valeur absolue et encadrement")
d = abs(F(4) - F(-5, 2))
V.ok(d == F(13, 2) and POINTS["b1"] == 6.5, "b1 : |4 − (−2,5)| = 6,5")
V.cle(Q["b1"], [nb(c) == d for c in Q["b1"]["choix"]])
V.ok(4 - 2.5 == 1.5, "b1 : distracteur 1,5 = oubli du signe")
V.vf(Q["b2"], any(abs(v + 4) == -2 for v in GRILLE))
ent = [n for n in range(-20, 20) if abs(n + 3) < 2.5]
V.ok(ent == POINTS["b3"] == [-5, -4, -3, -2, -1], "b3 : entiers −5 à −1")
V.saisies(Q["b3"], len(ent), 0)
V.ok(len([n for n in range(-20, 20) if abs(n + 3) <= 2.5]) == 5 and len([n for n in range(-20, 20) if abs(n - 3) < 2.5]) == 5,
     "b3 : (distracteurs) même nombre avec ≤ ; centre 3 donne aussi 5, mais d'autres entiers")
sol = [v for v in GRILLE if abs(v + F(5, 2)) >= F(3, 2)]
V.ok(sol == [v for v in GRILLE if v <= -4 or v >= -1] and POINTS["b4"] == (-4, -1),
     "b4 : |x + 2,5| ≥ 1,5 ⇔ x ≤ −4 ou x ≥ −1 (grille)")
V.ok("$-2{,}5 - 1{,}5 = -4$" in Q["b4"]["etapes"][2] and "$-2{,}5 + 1{,}5 = -1$" in Q["b4"]["etapes"][2]
     and "{]{-\\infty}\\,;-4]} \\cup {[-1\\,;+\\infty[}" in Q["b4"]["etapes"][4], "b4 : étapes 3 et 5 justes")
r7 = sqrt(7)
V.ok(f"{r7:.9f}" == "2.645751311" and POINTS["b5"] == r7 and "2{,}645\\,751\\,311" in Q["b5"]["enonce"],
     "b5 : affichage de la calculatrice = √7")
V.ok(F(2645, 1000) ** 2 == F(6996025, 10 ** 6) and F(2646, 1000) ** 2 == F(7001316, 10 ** 6),
     "b5 : 2,645² = 6,996 025 et 2,646² = 7,001 316 (corrigé)")
V.cle(Q["b5"], [round(r7, 2) == 2.65, floor(r7 * 100) / 100 == 2.65, 2.645 <= r7 <= 2.646,
                float(f"{r7:.2g}") == 2.6, isqrt(7) ** 2 == 7])

# ================================================================ quiz 3
V.titre("Quiz 3 : arrondir sans se tromper")
V.cle(Q["c1"], [nb(c) == len("03040".lstrip("0")) for c in Q["c1"]["choix"]])
V.vf(Q["c2"], decimal(F(1, 3)))
V.ok("1}{3}" in FIG["c2_corrige"] and "\\pi" in FIG["c2_corrige"], "c2_corrige : contre-exemple 1/3 en vert, π hors de ℚ")
v = F(124, 10) / F(19, 6)
V.ok(abs(float(v) - 3.9158) < 1e-4 and abs(POINTS["c3"] - float(v)) < 1e-12 and round(float(v), 2) == 3.92,
     "c3 : v = 74,4/19 ≈ 3,915 8 → 3,92 km/h")
V.saisies(Q["c3"], 3.92, 0.004)
V.ok(12.4 / 3.1 == 4.0, "c3 : distracteur 4,00 = durée prise à 3,10 h")
x = F(2, 7)
attendus = [troncature(x, 2), arrondi(x, 2), arrondi(x, 3), troncature(x, 3)]
V.ok([F(nb(t)).limit_denominator(1000) for t in Q["c4"]["droite"]] == attendus,
     "c4 : 0,28 ; 0,29 ; 0,286 ; 0,285 recalculés")
q = Q["c5"]
code = programme(q["enonce"])
aff = executer(code)
V.ok(aff == "1.66 1.67" and "`1.66 1.67`" in q["enonce"] and courtes(code), "c5 : le programme affiche bien 1.66 1.67 (lignes ≤ 36 car.)")
x = F(5, 3)
t5, a5 = troncature(x, 2), arrondi(x, 2)
ex = {}
exec("x = 1.234\nt = int(x * 100) / 100\na = round(x, 2)", ex)
V.cle(q, [t5 == F(166, 100), a5 == F(167, 100), decimal(x), t5 <= x < t5 + F(1, 100), not (ex["a"] == ex["t"])])
V.ok(ex["a"] == ex["t"] == 1.23, "c5 : contre-exemple x = 1.234 (t = a = 1.23) cité au corrigé")

# ================================================================ épreuve
V.titre("Épreuve : la chambre froide")
R = FM.RELEVES
V.ok(R == [-19.6, -17.2, -20.8, -15.5, -16.9, -21.0] and all(f"${t:.1f}$".replace(".", "{,}") in FIG["ex_enonce"] for t in R),
     "ex_enonce : les six relevés figurent dans le tableau")
conf = lambda t: abs(F(str(t)) + 18) <= F(5, 2)  # noqa: E731
V.cle(Q["x1"], [c == "$[-20{,}5\\,;-15{,}5]$" for c in Q["x1"]["choix"]])
V.ok(all(conf(v) == (-20.5 <= v <= -15.5) for v in (-21, -20.5, -20.4, -18, -15.6, -15.5, -15.4)),
     "x1 : |θ + 18| ≤ 2,5 ⇔ θ ∈ [−20,5 ; −15,5]")
V.vf(Q["x2"], conf(-15.5))
n_ok = sum(conf(t) for t in R)
V.ok(POINTS["x3"] == [conf(t) for t in R] and n_ok == 4, "x3 : 4 relevés conformes (−19,6 ; −17,2 ; −15,5 ; −16,9)")
V.saisies(Q["x3"], n_ok, 0)
e4 = abs(F("-20.8") + 18)
V.ok(e4 == F("2.8") and POINTS["x4"] == abs(-20.8 + 18) and R[2] == -20.8, "x4 : écart 2,8 pour le relevé de 3 h")
V.cle(Q["x4"], [e4 == F("2.8") and not conf(-20.8), False, False, False])
V.ok(20.8 + 18 == 38.8, "x4 : distracteur 38,8 = −20,8 − 18 en valeur absolue")
m = F(-53, 3)
V.ok(premier(53) and POINTS["x5"] == m, "x5 : 53 premier, fraction irréductible")
V.cle(Q["x5"], [True, decimal(m), abs(m + 18) <= F(5, 2), m.denominator == 1, not decimal(m)])
V.ok(abs(m + 18) == F(1, 3), "x5 : |m' + 18| = 1/3")
V.cle(Q["x6"], [nb(c) == float(arrondi(m, 1)) for c in Q["x6"]["choix"]])
V.ok(arrondi(m, 1) == F(-177, 10) and -troncature(-m, 1) == F(-176, 10),
     "x6 : arrondi −17,7 ; distracteur −17,6 = troncature")
d7, d6 = POINTS["x6"]
V.ok(abs(d7 - 1 / 30) < 1e-9 and abs(d6 - 2 / 30) < 1e-9, "x6_corrige : distances 0,033 et 0,067")
inter = [v for v in GRILLE * 1 if dans(v - 18, F(-41, 2), F(-31, 2), True, True) and v - 18 <= -17]
V.ok(inter == [v for v in GRILLE if dans(v - 18, F(-41, 2), -17, True, True)], "x7 : intersection = [−20,5 ; −17]")
V.cle(Q["x7"], [c == "$[-20{,}5\\,;-17]$" for c in Q["x7"]["choix"]])
q = Q["x8"]
code = programme(q["enonce"])
aff = executer(code)
corrige = executer(code.replace("< 2.5", "<= 2.5"))
V.ok(aff == "3" and "Il affiche `3`" in q["enonce"] and corrige == "4" and courtes(code),
     "x8 : le programme affiche 3 ; avec <= il affiche 4 (lignes ≤ 36 car.)")
V.ok(eval(code.split("\nn =")[0].replace("R = ", "")) == R, "x8 : la liste du programme = les six relevés")
V.ok([(abs(t + 18) < 2.5, abs(t + 18) <= 2.5) for t in R] == POINTS["x8"]
     and [i for i, (a_, b_) in enumerate(POINTS["x8"]) if a_ != b_] == [3], "x8_corrige : seul −15,5 change de verdict")
V.cle(q, [True, conf(-20.8), False, False])

V.fin()
