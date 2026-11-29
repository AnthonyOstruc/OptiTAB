# Notion 87 « Dérivation et convexité » — reprise du 25/11 (audit des types du bac).
# 13 exercices : 1 Découverte, 5 Entraînement, 5 Problème, 2 Type bac.
TYPES_ATTENDUS = ["Découverte"] + ["Entraînement"] * 5 + ["Problème"] * 5 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"1253", "1261", "1257", "1262", "1254", "1256", "1260", "1259", "1255", "1258", "5252"}
SANS_FIGURE_CORRIGE = {"1262"}  # liste de dérivées à calculer : aucun schéma n'aide

import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_derivation.py")], capture_output=True, text=True, encoding="utf-8")
ok("Tous les contrôles sont bons." in res.stdout, "verif_derivation.py : " + res.stdout[-600:] + res.stderr[-400:])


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
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")

x = sp.symbols("x", real=True)
# ---------------------------------------------------------------- 1256 question 4 et courbe en cloche
g = sp.exp(-x ** 2 + 2 * x - 1)
ok(sp.simplify(g.subs(x, 2 - x) - g) == 0 and sp.expand(-x ** 2 + 2 * x - 1 + (x - 1) ** 2) == 0, "1256 : symétrie x = 1")
r = sp.solve(sp.diff(g, x, 2), x)
ok(sorted(r, key=float) == sorted([1 - sp.sqrt(2) / 2, 1 + sp.sqrt(2) / 2], key=float), "1256 : abscisses des points d’inflexion")
ok("4. Montrer que, pour tout réel $x$, $g(2 - x) = g(x)$." in bloc_ex("1256"), "1256 : question 4 dans l’énoncé")
# ---------------------------------------------------------------- 1254 : point anguleux en -1
k = lambda t: abs(math.sqrt(t + 2) - 1)
h = 1e-6
ok(abs((k(-1 + h) - k(-1)) / h - 0.5) < 1e-3 and abs((k(-1) - k(-1 - h)) / h + 0.5) < 1e-3, "1254 : pentes ±1/2 en -1")
ok(sp.simplify(x / (x - 2) + 2 - (3 * x - 4) / (x - 2)) == 0 and sp.simplify(x / (x - 2) - 1 - 2 / (x - 2)) == 0, "1254 : f o h et g o h")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
hh = (x ** 2 + 3 * x) * (2 * x - 1)
ok(sp.expand(sp.diff(hh, x)) == 6 * x ** 2 + 10 * x - 3 and sp.solve(sp.diff(hh, x, 2), x) == [sp.Rational(-5, 6)], "1257 : h' et inflexion")
ok(sp.limit((x ** 2 + 2) / (x - 3), x, 3, "-") == -sp.oo and sp.limit((x ** 2 + 2) / (x - 3), x, 3, "+") == sp.oo, "1257 : limites en 3")
f55 = x ** 3 - 6 * x ** 2 + 9 * x + 1
ok(f55.subs(x, 1) == 5 and f55.subs(x, 3) == 1 and sp.solve(sp.diff(f55, x, 2), x) == [2], "1255 : extremums et inflexion")
f58 = (x ** 2 + 4 * x + 3) / (x ** 2 - 1)
ok(sp.simplify(f58 - (x + 3) / (x - 1)) == 0 and sp.limit(f58, x, -1) == -1, "1258 : simplification et limite en -1")
ok(sp.expand((6 * x ** 2 - 1) * (x ** 2 + 1) - 2 * x * (2 * x ** 3 - x + 1)) == 2 * x ** 4 + 7 * x ** 2 - 2 * x - 1, "1262 Q5 : numérateur")
t = sp.symbols("t")
N = 10 / (1 + 9 * sp.exp(-t / 2))
ok(N.subs(t, 0) == 1 and sp.simplify(sp.diff(N, t) - 45 * sp.exp(-t / 2) / (1 + 9 * sp.exp(-t / 2)) ** 2) == 0, "5253 : N(0) et N'")
ok(sp.diff(sp.log(x), x, 2) == -1 / x ** 2 and sp.diff(sp.log(x), x).subs(x, sp.E) == 1 / sp.E, "5252 : ln'' et pente en e")
# ---------------------------------------------------------------- cours, parties VII à X
fx = x * sp.exp(-x)
ok(sp.simplify(sp.diff(fx, x) - (1 - x) * sp.exp(-x)) == 0 and sp.simplify(sp.diff(fx, x, 2) - (x - 2) * sp.exp(-x)) == 0, "cours : f' et f'' de x e^-x")
ok(sp.simplify(fx.subs(x, 2) - 2 / sp.E ** 2) == 0 and sp.simplify(fx.subs(x, 1) - 1 / sp.E) == 0, "cours : inflexion 2/e², maximum 1/e")
ok(sp.expand(x ** 3 - (3 * x - 2) - (x - 1) ** 2 * (x + 2)) == 0, "cours : x³ - 3x + 2 = (x - 1)²(x + 2)")
ok(sp.diff(x ** 4, x, 2).subs(x, 0) == 0 and sp.diff(x ** 3, x).subs(x, 0) == 0, "cours : contre-exemples x⁴ et x³")
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
