# Notion 84 « Fonctions sinus et cosinus » — reprise du 25/11 (audit des types du bac).
# 10 exercices : 1 Découverte, 4 Entraînement, 4 Problème, 1 Type bac (1201, étude complète de fonction).
TYPES_ATTENDUS = ["Découverte"] + ["Entraînement"] * 4 + ["Problème"] * 4 + ["Type bac"]
# Consigne du 25/11 : figure dans l'énoncé seulement là où elle sert (cercle, courbe, figure géométrique).
SANS_FIGURE_ENONCE = {"1199", "1200", "1203", "1205", "1206", "1201"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_trigo.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.stdout.strip().endswith("TOUT EST JUSTE"), "verif_trigo.py : " + res.stdout[-600:] + res.stderr[-400:])

spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bloc_ex(cle):
    for b_ in EXOS.split("\n===\n"):
        if re.search(rf"^Id: {re.escape(cle)}$", b_, re.M):
            return b_
    raise AssertionError(f"exercice {cle} introuvable")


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
# chaque question qui demande une lecture sur le cercle ou une symétrie a son schéma
for cle, q in (("1198", 1), ("1198", 2), ("1198", 3), ("1198", 4), ("1198", 5), ("1201", 2), ("1201", 6), ("1202", 1), ("1204", 1), ("1204", 2), ("1206", 1)):
    et = bloc_ex(cle).split("Étapes:")[1].split("Solution:")[0]
    sec = re.split(r"^## Question \d+ : ", et, flags=re.M)[q]
    ok("[IMAGE_" in sec, f"{cle} Q{q} : schéma attendu dans le corrigé")

x, a, b, T = sp.symbols("x a b T", real=True)
# ---------------------------------------------------------------- cours, parties VI à X
for aa in (2, 3, sp.Rational(1, 2), -3):
    TT = 2 * sp.pi / abs(aa)
    ok(sp.simplify(sp.sin(aa * (x + TT) + 1) - sp.sin(aa * x + 1)) == 0, f"période de sin({aa}x + 1)")
ok(2 * sp.pi / sp.Rational(1, 2) == 4 * sp.pi, "période 4 pi")
ok(sp.diff(x - sp.sin(x), x) == 1 - sp.cos(x) and sp.diff(sp.cos(x) - 1 + x ** 2 / 2, x) == x - sp.sin(x), "dérivées des fonctions différences")
ok(all(math.sin(v) <= v and math.cos(v) >= 1 - v * v / 2 for v in [k / 50 for k in range(0, 600)]), "sin x <= x et cos x >= 1 - x²/2")
Xs = sp.symbols("X")
ok(set(sp.solve(2 * Xs ** 2 - Xs - 1, Xs)) == {1, sp.Rational(-1, 2)} and (-1) ** 2 - 4 * 2 * (-1) == 9, "2X² - X - 1 = 0")
def zeros(fn, n=200000):
    """Zéros de fn sur [0 ; 2pi[ : changements de signe ou minima de |fn| proches de 0 (racines doubles)."""
    pas = 2 * math.pi / n
    vals = [fn(k * pas) for k in range(n + 1)]
    z = []
    for k in range(n):
        if vals[k] == 0 or vals[k] * vals[k + 1] < 0 or (abs(vals[k]) < 1e-8 and abs(vals[k]) <= abs(vals[k - 1]) and abs(vals[k]) <= abs(vals[k + 1])):
            r = k * pas
            if not z or r - z[-1] > 1e-3:
                z.append(r)
    return z
z = zeros(lambda v: 2 * math.cos(v) ** 2 - math.cos(v) - 1)
ok(len(z) == 3 and all(abs(u - w) < 1e-3 for u, w in zip(z, [0, 2 * math.pi / 3, 4 * math.pi / 3])), f"2cos²x - cos x - 1 = 0 : {z}")
z = zeros(lambda v: math.sin(v) + math.sqrt(3) / 2)
ok(len(z) == 2 and all(abs(u - w) < 1e-3 for u, w in zip(z, [4 * math.pi / 3, 5 * math.pi / 3])), f"sin x = -racine(3)/2 : {z}")
ok(all((math.sin(k / 1000) > 0.5) == (math.pi / 6 < k / 1000 < 5 * math.pi / 6) for k in range(6284) if abs(k / 1000 - math.pi / 6) > 1e-3 and abs(k / 1000 - 5 * math.pi / 6) > 1e-3), "sin x > 1/2")
for t in (0.3, 1.1, 2.5, -0.7):
    ok(abs(math.cos(math.pi - t) + math.cos(t)) < 1e-12 and abs(math.sin(math.pi - t) - math.sin(t)) < 1e-12, "angles associés pi - x")
    ok(abs(math.cos(math.pi + t) + math.cos(t)) < 1e-12 and abs(math.sin(math.pi + t) + math.sin(t)) < 1e-12, "angles associés pi + x")
    ok(abs(math.cos(math.pi / 2 - t) - math.sin(t)) < 1e-12 and abs(math.sin(math.pi / 2 - t) - math.cos(t)) < 1e-12, "angles associés pi/2 - x")
ok(sp.cos(5 * sp.pi / 6) == -sp.sqrt(3) / 2 and sp.sin(5 * sp.pi / 6) == sp.Rational(1, 2), "cos et sin de 5pi/6")
ok(sp.integrate(sp.sin(x), (x, 0, sp.pi)) == 2 and sp.integrate(sp.sin(x), (x, 0, 2 * sp.pi)) == 0, "intégrales de sin")
ok(sp.simplify(sp.diff(sp.sin(a * x + b) / a, x) - sp.cos(a * x + b)) == 0, "primitive de cos(ax + b)")
n = sp.symbols("n", positive=True)
ok(sp.limit(n * sp.sin(1 / n), n, sp.oo) == 1 and sp.limit(sp.cos(1 / n), n, sp.oo) == 1, "limites des suites")
ok([int(sp.sin(k * sp.pi / 2)) for k in range(8)] == [0, 1, 0, -1, 0, 1, 0, -1], "sin(n pi / 2) périodique de période 4")

# ---------------------------------------------------------------- erreurs fréquentes chiffrées et figures ajoutées
ok(sp.Rational(13, 3) - sp.Rational(1, 3) == 4, "13pi/3 = pi/3 + 4pi")
ok(sp.simplify((1 + sp.cos(sp.pi / 3)) * sp.sin(sp.pi / 3) - 3 * sp.sqrt(3) / 4) == 0, "aire maximale 3 racine(3)/4")
ok(abs(math.pi - 1 - 2.14) < 5e-3 and abs(-math.pi - 1 + 4.14) < 5e-3, "h(pi) et h(-pi)")
ok(math.cos(math.pi / 2 ** 0) == -1, "u_0 = -1")
f1201 = lambda t: math.cos(t) ** 2 + math.sin(t)
ok(abs(f1201(FM._X0) - f1201(math.pi - FM._X0)) < 1e-12 and abs(FM._FX0 - f1201(FM._X0)) < 1e-12, "figure symétrie 1201")
ok(abs(max(f1201(k / 1000) for k in range(6284)) - 1.25) < 1e-5 and abs(min(f1201(k / 1000) for k in range(6284)) + 1) < 1e-5, "extremums 5/4 et -1")
ok(all(abs(FM._ANG[k] - math.pi / 2 ** k) < 1e-15 for k in range(5)), "figure 1206")
ok("=== Type bac - Étude d’une fonction trigonométrique" in EXOS and "Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
