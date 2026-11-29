# Notion 83 « Continuité des fonctions » — reprise du 25/11 (audit des types du bac).
# 11 exercices : 3 Découverte, 5 Entraînement, 2 Problème, 1 Type bac (5555, ex-« Type examen »).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 5 + ["Problème"] * 2 + ["Type bac"]
# Consigne du 25/11 : figure dans l'énoncé seulement là où elle sert (lecture graphique, construction).
SANS_FIGURE_ENONCE = {"868", "870", "872", "869", "871", "5552", "5553", "5555"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_continuite.py")], capture_output=True, text=True, encoding="utf-8")
ok("tout est juste" in res.stdout, "verif_continuite.py : " + res.stdout[-600:] + res.stderr[-400:])

spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bloc_ex(cle):
    for b_ in EXOS.split("\n===\n"):
        if re.search(rf"^Id: {re.escape(cle)}$", b_, re.M):
            return b_
    raise AssertionError(f"exercice {cle} introuvable")


def dans(cle, *morceaux):
    b_ = bloc_ex(cle)
    for m_ in morceaux:
        ok(m_ in b_, f"{cle} : texte attendu absent : {m_}")


corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b_ in EXOS.split("\n===\n"):
    if "Id: " not in b_:
        continue
    cle = re.search(r"^Id: (\S+)$", b_, re.M).group(1)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b_)})
    ok(sorted(int(p) for p in corr["exercices"].get(cle, {})) == nums, f"{cle} : images du texte {nums} ≠ correspondance")
    for p, v in corr["exercices"].get(cle, {}).items():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{cle} : image absente {v['fichier']}")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    cles = sorted(int(p) for v in corr[genre].values() for p in v)
    ok(cles == nums, f"{genre} : images {nums} / correspondance {cles}")

x = sp.symbols("x", real=True)
a, b = sp.symbols("a b", real=True)

# ---------------------------------------------------------------- cours, partie V
f3 = x ** 3 - 3 * x + 1
ok(sp.expand(sp.diff(f3, x) - 3 * (x - 1) * (x + 1)) == 0 and f3.subs(x, -1) == 3 and f3.subs(x, 1) == -1, "cours : x^3 - 3x + 1")
racines = sorted(float(r) for r in sp.Poly(f3, x).nroots())
ok(len(racines) == 3 and racines[0] < -1 < racines[1] < 1 < racines[2], "cours : une racine par intervalle")
ok(all(abs(r - s) < 1e-9 for r, s in zip(racines, FM.RACINES_3)), "figure cours_trois_solutions")
g3 = lambda t: t ** 3 + t - 1
for t, v in ((0.6, -0.184), (0.7, 0.043), (0.68, -0.006), (0.69, 0.019)):
    egal(g3(t), v, 3, f"balayage f({t})")
ok(2 ** 10 == 1024, "2^10")
gA = lambda t: t * t - 4 + 2 * math.log(t)
ok(gA(1.71) < 0 < gA(1.72), "g(1,71) < 0 < g(1,72)")
ok(sp.simplify(sp.diff(x ** 2 - 4 + 2 * sp.log(x), x) - (2 * x + 2 / x)) == 0, "g'(x)")
ok("$2^{10} = 1\\,024$" in COURS and "[IMAGE_6]" in COURS, "cours : textes")

# ---------------------------------------------------------------- 5552 question 4 : raccord avec e^(2x)
h_g, h_d = a * x + b, sp.exp(2 * x)
ok(sp.solve(sp.Eq(h_g.subs(x, 0), h_d.subs(x, 0)), b) == [1], "5552 Q4 : b = 1")
ok(sp.solve(sp.Eq(sp.diff(h_g, x), sp.diff(h_d, x).subs(x, 0)), a) == [2], "5552 Q4 : a = 2")
dans("5552", "4. a) $b = 1$ ; b) $a = 2$.")
# erreurs fréquentes chiffrées
ok(2.5 + 1.6 * 10 == 18.5 and abs((30.5 - 6.5) / 1.2 - 20) < 1e-12 and abs(1.2 * 10 + 6.5 - 18.5) < 1e-12, "taxi : 18,50 euros, 20 km")
ok(sp.simplify(sp.diff((5 * x + 4) / (x + 2), x) - 6 / (x + 2) ** 2) == 0, "5554 : f'")
f53 = 2 * x ** 3 - 3 * x ** 2 - 1
ok(f53.subs(x, 0) == -1 and f53.subs(x, 1) == -2 and sp.expand(sp.diff(f53, x) - 6 * x * (x - 1)) == 0, "5553 : f(0), f(1), f'")
ok(sp.expand((x - 2) * (x ** 2 + 2 * x + 4)) == x ** 3 - 8, "872 : factorisation")
ok(sp.limit((sp.cos(x) - x).subs(x, sp.pi / 2), x, 0) == -sp.pi / 2, "869 : f(pi/2)")

# ---------------------------------------------------------------- 5555 « Type bac »
dans("5555", "=== Type bac - Fonction auxiliaire, TVI et minimum", "9. Déterminer le nombre de solutions", "## Question 9 : ")
ok("Type examen" not in EXOS and "=== DS" not in EXOS and "::: point" not in bloc_ex("5555"), "étiquettes et blocs")
fB = x / 2 + (1 - sp.log(x)) / x
ok(sp.simplify(sp.diff(fB, x) - (x ** 2 - 4 + 2 * sp.log(x)) / (2 * x ** 2)) == 0, "5555 : f'(x) = g(x)/(2x^2)")
ok(sp.limit(fB, x, 0, "+") == sp.oo and sp.limit(fB, x, sp.oo) == sp.oo, "5555 : limites de f")
