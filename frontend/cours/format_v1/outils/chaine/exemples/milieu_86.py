# Notion 86 « Fonction logarithme népérien » — reprise du 25/11 (audit des types du bac).
# 10 exercices : 2 Découverte, 4 Entraînement, 3 Problème, 1 Type bac (1252 + partie B : suite u_(n+1) = ln u_n + 2).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"]
SANS_FIGURE_ENONCE = {"1244", "1243", "1245", "1247", "1248", "1249", "1250", "1246", "1251"}
SANS_FIGURE_CORRIGE = {"1243"}  # simplifications algébriques : aucun schéma n'aide

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_logarithme.py")], capture_output=True, text=True, encoding="utf-8")
ok("\n0 échec(s)" in res.stdout, "verif_logarithme.py : " + res.stdout[-600:] + res.stderr[-400:])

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
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
ok("otGreenDark" not in FM.FIGURES["ex1252_enonce_g"], "énoncé 1252 : rien de construit")

x = sp.symbols("x", positive=True)
# ---------------------------------------------------------------- 1252, partie B
g = lambda v: math.log(v) + 2
f = lambda v: math.log(v) - v + 2
beta = FM.BETA_86
ok(abs(f(beta)) < 1e-12 and abs(g(beta) - beta) < 1e-12 and 3.1 < beta < 3.2, "beta : f(beta) = 0, g(beta) = beta")
alpha = 0.1585943395630393
ok(abs(f(alpha)) < 1e-12 and alpha < 1, "alpha < 1")
u = [1.0]
for _ in range(40):
    u.append(g(u[-1]))
ok(u[1] == 2 and all(1 <= u[i] <= u[i + 1] <= beta for i in range(40)) and abs(u[-1] - beta) < 1e-12, "1 <= u_n <= u_(n+1) <= beta, limite beta")
for i, (val, ec) in {6: (3.14102, 0.00353), 7: (3.14455, 0.00112), 8: (3.14567, 0.00036)}.items():
    egal(u[i], val, 5, f"u_{i}")
    egal(u[i + 1] - u[i], ec, 5, f"u_{i + 1} - u_{i}")
env = {}
exec([c for c in re.findall(r"```python\n(.*?)```", bloc_ex("1252"), re.S) if "while log(u) + 2 - u >= e" in c][0], env)
n_, u_ = env["approx"](0.001)
ok(n_ == 8 and round(u_, 3) == 3.146, f"approx(0.001) = {n_}, {u_}")
ok(all(abs(FM._U[k] - u[k]) < 1e-12 for k in range(7)), "figure escalier")
ok(sp.diff(sp.log(x) - x + 2, x) == 1 / x - 1 and sp.log(1) - 1 + 2 == 1, "1252 partie A")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
ok(sp.log(sp.sqrt(sp.E)) == sp.Rational(1, 2) and sp.log(sp.E ** sp.Rational(1, 3)) == sp.Rational(1, 3), "1244")
ok(sp.Rational(16, 9) * sp.Rational(3, 4) == sp.Rational(4, 3) and 2 ** 3 * 5 ** 2 == 200, "1243")
ok(sp.simplify(sp.diff(sp.log(x) / x ** 2, x) - (1 - 2 * sp.log(x)) / x ** 3) == 0, "1246 Q4")
ok(sorted(sp.solve(x ** 2 - 9, x)) == [3], "1247 Q4 : solution positive 3")
egal(math.log(0.05) / math.log(0.9), 28.4, 1, "seuil 0,9^n")
ok(0.9 ** 28 >= 0.05 > 0.9 ** 29, "0,9^28 et 0,9^29")
egal(0.9 ** 28, 0.0523, 4, "0,9^28")
egal(0.9 ** 29, 0.0471, 4, "0,9^29")
egal(math.log(2) / math.log(1.03), 23.4, 1, "doublement à 3 %")
envc = {}
exec([c for c in re.findall(r"```python\n(.*?)```", COURS, re.S) if "def seuil" in c][0], envc)
ok(envc["seuil"]() == 29, "cours : seuil() = 29")
# ---------------------------------------------------------------- cours
ok(sp.diff(sp.log(x), x, 2) == -1 / x ** 2, "ln'' = -1/x²")
ok(all(math.log(k / 10) <= k / 10 - 1 + 1e-15 for k in range(1, 100)), "ln x <= x - 1")
fx = sp.log(x) / x
ok(sp.simplify(sp.diff(fx, x) - (1 - sp.log(x)) / x ** 2) == 0 and sp.simplify(fx.subs(x, sp.E) - 1 / sp.E) == 0, "ln x / x : maximum 1/e en e")
fz = x - 2 * sp.log(x)
ok(sp.simplify(sp.diff(fz, x) - (x - 2) / x) == 0 and abs(float(fz.subs(x, 2)) - 0.61) < 0.005 and float(fz.subs(x, 2)) > 0, "x - 2 ln x : minimum 2 - 2 ln 2")
ok(sp.limit(sp.log(x) / x ** 3, x, sp.oo) == 0 and sp.limit(x ** 2 * sp.log(x), x, 0, "+") == 0, "croissances comparées généralisées")
ok(sp.limit(sp.log(1 + 1 / x), x, sp.oo) == 0, "ln(1 + 1/x) -> 0")
ok(math.log(1.01) <= 0.01, "ln(1,01) <= 0,01")
ok("=== Type bac - Fonction logarithme, équation et suite récurrente" in EXOS and "Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
