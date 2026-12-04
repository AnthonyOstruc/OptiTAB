# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Nombres complexes » (MPSI, notion 460).

Formes algébriques, modules et arguments recalculés par sympy (expand_complex, Abs, arg) ; ensembles de points
(cercles, disque, médiatrice) par identités en x, y réels ; affirmations « pour tout z du disque » par balayage
fin du disque ; identités trigonométriques par simplification et sur une grille de réels ; équations par
sympy.solve ; e^z = −3i par comptage des k ; similitude par calcul du point fixe et de f(z) − ω ; épreuve :
racines de z³ + 6z + 20, quotient (c − a)/(b − a), triangle, cercle circonscrit, puissances de 3 + 3i en
entiers de Gauss, bilan ; valeurs des figures relues dans POINTS ; figure d'énoncé sans vert ni réponse ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import cmath
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, vert  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
BS = chr(92)
I, PI = sp.I, sp.pi
z = sp.symbols("z")
X, Y = sp.symbols("X Y", real=True)
t = sp.symbols("t", real=True)


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def egal(u, v):
    return sp.simplify(sp.expand_complex(sp.sympify(u) - sp.sympify(v))) == 0


def cx(s):
    """Complexe écrit en LaTeX simple : « -2 + 2\\mathrm{i} », « \\sqrt{3} + \\mathrm{i} », « -2\\mathrm{i} »."""
    s = s.replace("\\mathrm{i}", "*I").replace("\\sqrt{3}", "sqrt(3)").replace("−", "-")
    s = re.sub(r"(?<![\d)])\*I", "I", s)
    return sp.sympify(s)


def expo(s):
    """Forme trigonométrique « $3\\sqrt{2}\\,\\mathrm{e}^{-\\mathrm{i}\\pi/4}$ » → valeur exacte."""
    m = re.fullmatch(r"\$(\d+)?(?:\\sqrt\{(\d+)\})?(?:\\,)?\\mathrm\{e\}\^\{(-?)(\d*)\\mathrm\{i\}\\pi/(\d+)\}\$", s)
    assert m, s
    r = (int(m.group(1)) if m.group(1) else 1) * (sp.sqrt(int(m.group(2))) if m.group(2) else 1)
    ang = (-1 if m.group(3) else 1) * sp.Rational(int(m.group(4) or 1), int(m.group(5))) * PI
    return r * sp.exp(I * ang)


def frac_pi(s):
    m = re.fullmatch(r"\$(-?)\\dfrac\{(\d*)\\pi\}\{(\d+)\}\$", s)
    assert m, s
    return (-1 if m.group(1) else 1) * Fr(int(m.group(2) or 1), int(m.group(3)))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] and "\n3. **" in q["explication"]
         for q in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q["explication"] or "figure)" in q["explication"] for q in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q.get("figure_corrige") in FIG for q in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_461.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_399.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P8 = V.QUIZ["parties"]
V.ok(len(P8) == 8 and all(f"## {r}. {p}" in cours for r, p in zip(romains, P8)) and "## IX." not in cours,
     "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P8[0:2], P8[2:4], P8[4:8]], "les trois quiz se partagent les huit parties (2 + 2 + 4)")
for bl in QZ:
    types = [q["type"] for q in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q["niveau"][0] for q in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
V.ok(EXO["parties"] == [P8[3], P8[4], P8[5], P8[7]], "l'épreuve porte sur les parties IV, V, VI et VIII")
V.ok({q["partie"] for q in EXO["questions"]} == set(EXO["parties"]) and len(EXO["questions"]) == 8,
     "l'épreuve a au moins une question dans chacune de ses parties (8 questions)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")


# --- données absentes des sources
def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "mathrm{i}", "i"), (BS + "mathrm{e}", "e"), (BS + "left", ""), (BS + "right", ""),
                   (BS + ",", ""), (BS + ";", ""), (BS + " ", ""), (BS + "displaystyle", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


enonces = " ".join(q["enonce"] + " " + " ".join(q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", []))
                   for q in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = ["\\frac{1 + 3\\mathrm{i}}{1 + \\mathrm{i}}", "\\mathrm{i}^{10}", "(5 - 12\\mathrm{i})^2", "(1 + \\mathrm{i})^6",
           "|z + 1 - 3\\mathrm{i}| = 2", "|z + 2\\mathrm{i}| \\lt 3", "|z - 2\\mathrm{i}| = |z + 2|", "|3z - 6| = 6",
           "|z + 3\\mathrm{i}|", "\\sqrt{3} - 3\\mathrm{i}", "\\mathrm{e}^{5\\mathrm{i}\\pi/12}", "\\cos t\\,\\sin^2 t",
           "(1 - \\mathrm{i})^3", "-3\\,\\mathrm{e}^{\\mathrm{i}\\pi/5}", "\\dfrac{\\mathrm{i}}{1 - \\mathrm{i}}",
           "1 + \\mathrm{e}^{\\mathrm{i}\\pi/3}", "\\mathrm{e}^{\\mathrm{i}t} + \\mathrm{e}^{3\\mathrm{i}t}", "\\sin(4t) - \\sin(2t)",
           "z^2 + 4z + 8", "z^6 = 1", "\\mathrm{e}^z = -3\\mathrm{i}", "z^3 = 8\\mathrm{i}", "(1 - \\mathrm{i})z + 2\\mathrm{i}",
           "z^3 + 6z + 20", "z^2 - 2z + 10", "28 - 96\\mathrm{i}", "-8 + 6\\mathrm{i}"]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
V.ok(norm("z^3 - 3z^2 + 4z - 2") in norm(cours) and "1+2i" not in norm(EXO["contexte"]) and "1+2i" not in norm(Q["x3"]["enonce"]),
     "épreuve : polynôme différent de celui du cours (z³ − 3z² + 4z − 2), racines différentes de 1 ± 2i")

# ================================================================ quiz 1
V.titre("Quiz 1 : forme algébrique, conjugué et module")
q1 = sp.expand_complex((1 + 3 * I) / (1 + I))
V.ok([cx(c[1:-1]) for c in Q["a1"]["choix"]] == [2 + I, -1 + 2 * I, 4 + 2 * I, 4], "a1 : choix relus")
V.cle(Q["a1"], [egal(q1, cx(c[1:-1])) for c in Q["a1"]["choix"]])
V.ok(egal((1 + 3 * I) * (1 - I), 4 + 2 * I) and sp.Abs(1 + 3 * I) / sp.Abs(1 + I) == sp.Abs(2 + I)
     and POINTS["a1"] == [(1, 3), (1, 1), (2, 1)], "a1 : (1 + 3i)(1 − i) = 4 + 2i ; modules √10/√2 = √5 ; points du schéma")
s2 = sum(I ** k for k in range(11))
V.vf(Q["a2"], egal(s2, I))
V.ok(egal((1 - I ** 10) / (1 - I), 1 + I) and abs(POINTS["a2"][-1] - 1j) < 1e-12 and abs(POINTS["a2"][7]) < 1e-12
     and len(POINTS["a2"]) == 11, "a2 : avec i¹⁰ au numérateur on trouverait 1 + i ; huit pas ramènent en O ; schéma")
m3 = sp.Abs((5 - 12 * I) ** 2 / (1 + I) ** 6)
V.saisies(Q["a3"], m3, 0.001)
V.ok(m3 == sp.Rational(169, 8) and POINTS["a3"] == (13.0, math.sqrt(2)) and sp.Rational(169, 2 ** 6) == sp.Rational(169, 64),
     "a3 : 169/8 ; |5 − 12i| = 13 et |1 + i| = √2 (schéma) ; |1 + i| = 2 donnerait 169/64")
zz = X + I * Y
cond4 = [sp.Abs(zz + 1 - 3 * I) ** 2 - 4, sp.Abs(zz + 2 * I) ** 2 - 9, sp.Abs(zz - 2 * I) ** 2 - sp.Abs(zz + 2) ** 2,
         sp.Abs(3 * zz - 6) ** 2 - 36]
attendu4 = [(X + 1) ** 2 + (Y - 3) ** 2 - 4, X ** 2 + (Y + 2) ** 2 - 9, -4 * (X + Y), 9 * ((X - 2) ** 2 + Y ** 2 - 4)]
V.ok(all(sp.expand(c - e) == 0 for c, e in zip(cond4, attendu4)),
     "a4 : cercle (x + 1)² + (y − 3)² = 4, disque x² + (y + 2)² < 9, droite x + y = 0, cercle (x − 2)² + y² = 4")
d4 = Q["a4"]["droite"]
V.ok("cercle" in d4[0] and "-1 + 3\\mathrm{i}" in d4[0] and "rayon $2$" in d4[0]
     and "disque ouvert" in d4[1] and "-2\\mathrm{i}" in d4[1] and "rayon $3$" in d4[1]
     and "y = -x" in d4[2] and "cercle" in d4[3] and "\\Omega(2)" in d4[3] and "rayon $2$" in d4[3]
     and "\\lt" in Q["a4"]["gauche"][1], "a4 : ensembles associés dans l'ordre (inégalité stricte → disque ouvert)")
V.ok(POINTS["a4"] == [((-1, 3), 2), ((0, -2), 3), (1, -1), ((2, 0), 2)], "a4 : centres, rayons et direction du schéma")
disque5 = [cmath.rect(2 * i / 80, 2 * math.pi * j / 720) for i in range(81) for j in range(720)]
e = 1e-9
v5 = [all(w.real <= 1 + e for w in disque5), all(abs(w + 3j) <= 5 + e for w in disque5),
      all(abs(w + 3j) >= 3 - e for w in disque5), all(abs(w - 4) >= 2 - e for w in disque5),
      all(abs(w ** 3 - 2) <= 10 + e for w in disque5)]
V.cle(Q["a5"], v5)
V.ok(abs(abs(2j + 3j) - 5) < e and abs(abs(2 - 4) - 2) < e and abs(abs((-2) ** 3 - 2) - 10) < e and abs(-2j + 3j) == 1,
     "a5 : bornes 5, 2 et 10 atteintes (z = 2i, 2, −2) ; contre-exemples z = 2 et z = −2i")
tx5 = " ".join(textes(FIG["a5_enonce"]))
V.ok(POINTS["a5"] == [(4, 0), (0, -3)] and not vert(FIG["a5_enonce"]) and not any(m in tx5 for m in ("vrai", "faux", "$5$", "$1$")),
     "a5 : énoncé sans vert ni distance donnée ; points 4 et −3i")

# ================================================================ quiz 2
V.titre("Quiz 2 : module 1 et forme trigonométrique")
zb1 = sp.sqrt(3) - 3 * I
V.ok(sp.Abs(zb1) == 2 * sp.sqrt(3) and sp.arg(zb1) == -PI / 3, "b1 : module 2√3 et argument −π/3 (sympy)")
V.cle(Q["b1"], [egal(expo(c), zb1) for c in Q["b1"]["choix"]])
V.ok(abs(POINTS["b1"][2] - 2 * math.sqrt(3)) < 1e-12 and abs(POINTS["b1"][3] + math.pi / 3) < 1e-12
     and egal(2 * sp.sqrt(3) * sp.exp(-I * PI / 6), 3 - sp.sqrt(3) * I), "b1 : schéma ; −π/6 donnerait 3 − √3 i (erreur fréquente)")
p2 = sp.exp(5 * I * PI / 12) * sp.exp(I * PI / 4)
V.vf(Q["b2"], egal(p2, -sp.Rational(1, 2) + sp.sqrt(3) / 2 * I))
V.ok(abs(POINTS["b2"][0] - 2 * math.pi / 3) < 1e-12 and abs(complex(*POINTS["b2"][1]) - cmath.exp(2j * math.pi / 3)) < 1e-9,
     "b2 : angle 2π/3 et point du schéma")
al, be = sp.symbols("al be")
sol3 = sp.solve([sp.cos(t0) * sp.sin(t0) ** 2 - al * sp.cos(t0) - be * sp.cos(3 * t0) for t0 in (PI / 3, PI / 5)], [al, be])
V.saisies(Q["b3"], sp.nsimplify(sp.simplify(sol3[be])), 0.001)
V.ok(sp.simplify(sp.cos(t) * sp.sin(t) ** 2 - (sp.cos(t) - sp.cos(3 * t)) / 4) == 0 and sp.simplify(sol3[al] - sp.Rational(1, 4)) == 0
     and sp.simplify(sol3[be] + sp.Rational(1, 4)) == 0, "b3 : cos t sin² t = (cos t − cos 3t)/4 pour tout t ; α = 1/4, β = −1/4")
V.ok(POINTS["b3"] < 1e-12 and egal((2 * I) ** 2, -4), "b3 : le schéma vérifie la somme des deux courbes ; (2i)² = −4")
z4 = [(1 - I) ** 3, -3 * sp.exp(I * PI / 5), I / (1 - I), 1 + sp.exp(I * PI / 3)]
args4 = [Fr(str(sp.nsimplify(sp.simplify(sp.arg(sp.expand_complex(w))) / PI))) for w in z4]
V.ok([frac_pi(d) for d in Q["b4"]["droite"]] == args4 == POINTS["b4"],
     f"b4 : arguments principaux calculés et associés dans l'ordre {[str(a) for a in args4]} (π) ; schéma")
V.ok(all(-1 < a <= 1 for a in args4) and egal((1 - I) ** 3, -2 - 2 * I) and egal(I / (1 - I), (-1 + I) / 2)
     and egal(1 + sp.exp(I * PI / 3), sp.sqrt(3) * sp.exp(I * PI / 6)), "b4 : dans ]−π ; π] ; égalités des étiquettes du schéma")
grille = [i / 37 for i in range(-300, 301)]
grille_n0 = [u for u in grille if abs(math.sin(u / 2)) > 1e-3]
v5b = [all(abs(cmath.exp(1j * u) + cmath.exp(3j * u) - 2 * math.cos(u) * cmath.exp(2j * u)) < 1e-12 for u in grille),
       all(abs(math.sin(4 * u) - math.sin(2 * u) - 2 * math.cos(3 * u) * math.sin(u)) < 1e-12 for u in grille),
       all(abs(abs(1 + cmath.exp(1j * u)) - 2 * math.cos(u / 2)) < 1e-12 for u in grille),
       all(abs(math.cos(3 * u) - 4 * math.cos(u) ** 3 + 3 * math.cos(u)) < 1e-12 for u in grille),
       all(abs(sum(math.cos(kk * u) for kk in range(m + 1)) - math.sin((m + 1) * u / 2) / math.sin(u / 2)) < 1e-9
           for m in range(1, 12) for u in grille_n0)]
V.cle(Q["b5"], v5b)
V.ok(all(abs(sum(math.cos(kk * u) for kk in range(m + 1))
             - math.sin((m + 1) * u / 2) * math.cos(m * u / 2) / math.sin(u / 2)) < 1e-9 for m in range(1, 12) for u in grille_n0)
     and abs(2 * math.cos(2 * math.pi / 3) + 1) < 1e-12 and abs(1 / math.sin(math.pi / 4) - math.sqrt(2)) < 1e-12,
     "b5 : formule du cours (avec cos(nt/2)) juste ; contre-exemples t = 4π/3 et (n, t) = (1, π/2)")
V.ok(POINTS["b5"] == v5b, "b5 : verdicts du schéma")

# ================================================================ quiz 3
V.titre("Quiz 3 : équations, racines n-ièmes et géométrie")
r1 = set(sp.solve(z ** 2 + 4 * z + 8, z))
ch1 = [set(cx(m) for m in re.findall(r"\$([^$]*)\$", c)) if "aucune" not in c else set() for c in Q["c1"]["choix"]]
V.ok(ch1 == [{-2 - 2 * I, -2 + 2 * I}, {2 - 2 * I, 2 + 2 * I}, {-2 - 4 * I, -2 + 4 * I}, set()], "c1 : choix relus")
V.cle(Q["c1"], [c == r1 for c in ch1])
V.ok(POINTS["c1"] == [(-2, 2), (-2, -2)] and 4 ** 2 - 4 * 8 == -16, "c1 : Δ = −16 ; points du schéma")
r2 = sp.solve(z ** 6 - 1, z)
V.vf(Q["c2"], len(r2) == 2)
V.ok(len(r2) == 6 and sum(1 for w in r2 if w.is_real) == 2 and egal(sum(r2), 0)
     and all(abs(complex(*p) ** 6 - 1) < 1e-6 and abs(abs(complex(*p)) - 1) < 1e-8 for p in POINTS["c2"]) and len(set(POINTS["c2"])) == 6,
     "c2 : six solutions, deux réelles, somme nulle ; six points distincts du cercle unité")
ims3 = [-math.pi / 2 + 2 * kk * math.pi for kk in range(-20, 21)]
n3 = sum(1 for y in ims3 if 0 <= y <= 20)
V.saisies(Q["c3"], n3, 0)
V.ok(n3 == 3 and all(abs(cmath.exp(complex(math.log(3), y)) + 3j) < 1e-9 for y in ims3)
     and [round(y, 9) for y in POINTS["c3"]] == [round(y, 9) for y in ims3 if 0 <= y <= 20],
     "c3 : 3 solutions (k = 1, 2, 3) ; chacune vérifie e^z = −3i ; schéma")
V.ok(abs(cmath.log(-3j) - complex(math.log(3), -math.pi / 2)) < 1e-12, "c3 : −3i = 3 e^{−iπ/2}")
r4 = set(sp.solve(z ** 3 - 8 * I, z))
et4 = Q["c4"]["etapes"]
sols4 = {cx(m) for m in re.findall(r"\$([^$]*)\$", et4[3])}
V.ok({sp.nsimplify(sp.expand_complex(w)) for w in r4} == sols4 == {sp.sqrt(3) + I, -sp.sqrt(3) + I, -2 * I},
     "c4 : solutions de z³ = 8i (sympy) = celles de la dernière étape")
V.ok(et4[0].startswith("Écrire") and et4[1].startswith("Trouver") and et4[2].startswith("Obtenir") and et4[3].startswith("Passer")
     and egal(8 * sp.exp(I * PI / 2), 8 * I) and egal((2 * sp.exp(I * PI / 6)) ** 3, 8 * I), "c4 : étapes dans l'ordre logique ; z₀³ = 8i")
V.ok({complex(p) for p in POINTS["c4"]} == {complex(round(math.sqrt(3), 9), 1), complex(round(-math.sqrt(3), 9), 1), complex(0, -2)},
     "c4 : sommets du triangle du schéma")
f = lambda w: (1 - I) * w + 2 * I  # noqa: E731
pf = sp.solve(sp.Eq(f(z), z), z)
random.seed(460)
alea = [complex(random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(2000)]
fn = lambda w: (1 - 1j) * w + 2j  # noqa: E731
v5c = [abs(abs(1 - 1j) - 1) < 1e-12,
       pf == [2],
       pf == [2] and egal(sp.sqrt(2) * sp.exp(-I * PI / 4), 1 - I) and sp.expand(f(z) - 2 - (1 - I) * (z - 2)) == 0,
       all(abs(abs(fn(cmath.exp(1j * u)) - 2j) - 1) < 1e-9 for u in grille),
       all(abs((fn(w) - w) / (2 - w) - 1j) < 1e-9 for w in alea if abs(w - 2) > 1e-6)]
V.cle(Q["c5"], v5c)
V.ok(all(abs(abs(fn(cmath.exp(1j * u)) - 2j) - math.sqrt(2)) < 1e-9 for u in grille), "c5 : l'image du cercle unité a pour rayon √2")
V.ok(POINTS["c5"] == [(3.0, 3.0), (5.0, -1.0)] and FM.f_sim(1 + 2j) == 3 + 3j, "c5 : M₁(1 + 2i) ↦ 3 + 3i, M₂(4 + i) ↦ 5 − i (schéma)")

# ================================================================ épreuve
V.titre("Épreuve : P(z) = z³ + 6z + 20")
P = z ** 3 + 6 * z + 20
racines = sp.solve(P, z)
a_, b_, c_ = -2, 1 + 3 * I, 1 - 3 * I
V.ok(set(racines) == {a_, b_, c_} and sp.im(b_) > 0, "les racines de P sont −2, 1 + 3i et 1 − 3i (sympy) ; B a une ordonnée > 0")
V.cle(Q["x1"], [P.subs(z, cx(c[1:-1])) == 0 for c in Q["x1"]["choix"]])
V.ok([cx(c[1:-1]) for c in Q["x1"]["choix"]] == [-2, 2, -1, I] and [sp.expand(P.subs(z, v)) for v in (-2, 2, -1, I)] == [0, 40, 13, 20 + 5 * I]
     and [complex(v) for v in POINTS["x1"]] == [0, 40, 13, 20 + 5j], "x1 : choix relus ; P(−2) = 0, P(2) = 40, P(−1) = 13, P(i) = 20 + 5i (schéma)")
V.ok(8 - 12 + 20 == 16 and sp.diff(P.subs(z, X), X) == 3 * X ** 2 + 6, "x1 : l'erreur (−2)³ = 8 donne 16 ; P' > 0 sur ℝ (une seule racine réelle)")
V.vf(Q["x2"], sp.expand((z + 2) * (z ** 2 - 2 * z + 10) - P) == 0)
V.ok(P.subs(z, 1) == 27 and POINTS["x2"] == (-2, 10), "x2 : P(1) = 27 = 3 × 9 ; β = −2, γ = 10 (schéma)")
r3 = sp.solve(z ** 2 - 2 * z + 10, z)
beta3 = max(sp.im(w) for w in r3)
V.saisies(Q["x3"], beta3, 0)
V.ok(set(r3) == {b_, c_} and beta3 == 3 and sp.expand((2 + 6 * I) * (2 - 6 * I)) == 40 and POINTS["x3"] == [-2, 1 + 3j, 1 - 3j],
     "x3 : β = 3 ; oublier de diviser par 2 donne un produit 40 ≠ 10 ; points du schéma")
g4, d4x = Q["x4"]["gauche"], Q["x4"]["droite"]
val4 = [b_ - a_, c_ - a_, b_ - c_, sp.simplify((c_ - a_) / (b_ - a_))]
V.ok(g4 == ["$b - a$", "$c - a$", "$b - c$", "$\\dfrac{c - a}{b - a}$"], "x4 : complexes relus")
V.ok(all(egal(expo(d), v) for d, v in zip(d4x, val4)) and len({sp.simplify(expo(d)) for d in d4x}) == 4,
     f"x4 : formes trigonométriques associées dans l'ordre ({val4})")
V.ok(egal(val4[3], -I) and egal((b_ - a_) / (c_ - a_), I) and [complex(v) for v in POINTS["x4"]] == [3 + 3j, 3 - 3j, 6j],
     "x4 : (c − a)/(b − a) = −i ; l'inverse vaut i (erreur fréquente) ; vecteurs du schéma")
AB, AC, BC = sp.Abs(b_ - a_), sp.Abs(c_ - a_), sp.Abs(b_ - c_)
droit_A = sp.re((b_ - a_) * sp.conjugate(c_ - a_)) == 0
droit_B = sp.re((a_ - b_) * sp.conjugate(c_ - b_)) == 0
V.cle(Q["x5"], [droit_A and AB == AC, AB == AC == BC, droit_B and AB != BC, AB == AC and not droit_A])
V.ok(AB == AC == 3 * sp.sqrt(2) and BC == 6 and AB ** 2 + AC ** 2 == BC ** 2
     and all(abs(u - v) < 1e-12 for u, v in zip(POINTS["x5"], (3 * math.sqrt(2), 3 * math.sqrt(2), 6.0))),
     "x5 : AB = AC = 3√2, BC = 6, Pythagore ; longueurs du schéma")
om = (b_ + c_) / 2
V.ok(om == 1 and sp.Abs(a_ - om) == sp.Abs(b_ - om) == sp.Abs(c_ - om) == 3, "x6 : centre Ω(1), rayon 3 : |a − 1| = |b − 1| = |c − 1| = 3")
et6 = Q["x6"]["etapes"]
V.ok(et6[0].startswith("Le triangle") and et6[1].startswith("Son hypoténuse") and et6[2].startswith("Le centre")
     and et6[3].startswith("Le rayon") and et6[4].startswith("Conclure") and "|z - 1| = 3" in et6[4], "x6 : étapes dans l'ordre logique")
g6 = (a_ + b_ + c_) / 3
V.ok(g6 == 0 and sp.Abs(a_ - g6) == 2 and sp.Abs(b_ - g6) == sp.sqrt(10)
     and POINTS["x6"][0] == (1, 0) and POINTS["x6"][1] == 3.0 and all(abs(d - 3) < 1e-12 for d in POINTS["x6"][2]),
     "x6 : le centre de gravité 0 n'est pas équidistant (2 et √10) ; cercle du schéma")
puiss = [sp.expand((b_ - a_) ** m) for m in range(1, 17)]
n7 = next(m for m, w in enumerate(puiss, 1) if sp.im(w) == 0 and sp.re(w) < 0)
V.saisies(Q["x7"], n7, 0)
V.ok(n7 == 4 and puiss[3] == -324 and puiss[7] == 104976 and puiss[1] == 18 * I
     and [m for m, w in enumerate(puiss, 1) if sp.im(w) == 0 and sp.re(w) < 0] == [4, 12],
     "x7 : (3 + 3i)⁴ = −324, (3 + 3i)⁸ = 104 976 > 0, (3 + 3i)² = 18i ; n ≡ 4 [8]")
V.ok(all(abs(complex(p) - complex(w)) < 1e-6 for p, w in zip(POINTS["x7"], puiss[:8])), "x7 : puissances du schéma")
d8 = 4
v8 = [egal(d8 - c_, b_ - a_) and egal((c_ - a_) / (b_ - a_), -I),
      egal(b_ ** 2, -8 + 6 * I) and egal(c_ ** 2, -8 + 6 * I),
      egal(sp.exp(sp.log(3 * sp.sqrt(2)) + I * PI / 4), b_ - a_)
      and abs(cmath.log(3 + 3j) - complex(math.log(3 * math.sqrt(2)), math.pi / 4)) < 1e-12,
      egal(b_ ** 4, 28 - 96 * I),
      egal(a_ + I * (b_ - a_), c_)]
V.cle(Q["x8"], v8)
V.ok(POINTS["x8"] == v8 and egal(c_ ** 2, -8 - 6 * I) and egal(a_ - I * (b_ - a_), c_),
     "x8 : verdicts du schéma ; c² = −8 − 6i ; la rotation d'angle −π/2 envoie B sur C")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(all(abs(FM.P_ep(w)) < 1e-9 for w in (-2, 1 + 3j, 1 - 3j)) and (FM.A_, FM.B_, FM.C_) == ((-2, 0), (1, 3), (1, -3)),
     "les figures de l'épreuve placent bien les racines de z³ + 6z + 20")
V.ok([q for _, q in FM.B4] == args4 and len(FM.X8) == 5 and len(FM.X5B) == 5, "données des figures b4, b5 et x8 relues")

V.fin()
