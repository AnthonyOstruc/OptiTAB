# Notion 85 « Fonction exponentielle : rappels et compléments » — reprise du 25/11 (audit des types du bac).
# 13 exercices : 3 Découverte, 3 Entraînement, 6 Problème, 1 Type bac (1216 réécrit : lecture graphique, convexité, TVI).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 6 + ["Type bac"]
SANS_FIGURE_ENONCE = {"1210", "1209", "1208", "1212", "1217", "1218", "1213", "1211", "1220", "1214", "1219", "1215"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_fonction_exponentielle.py")], capture_output=True, text=True, encoding="utf-8")
ok("TOUT EST JUSTE" in res.stdout, "verif_fonction_exponentielle.py : " + res.stdout[-600:] + res.stderr[-400:])

spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bloc_ex(cle):
    for b_ in EXOS.split("\n===\n"):
        if re.search(rf"^Id: {re.escape(cle)}$", b_, re.M):
            return b_
    raise AssertionError(f"exercice {cle} introuvable")


def dans(cle, *morceaux):
    for m_ in morceaux:
        ok(m_ in bloc_ex(cle), f"{cle} : texte attendu absent : {m_}")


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
et1216 = bloc_ex("1216").split("Étapes:")[1].split("Solution:")[0]
for q in (1, 6, 7):
    ok("[IMAGE_" in re.split(r"^## Question \d+ : ", et1216, flags=re.M)[q], f"1216 Q{q} : schéma attendu")
ok("otGreen" not in FM.FIGURES["tb85_enonce"].replace("otGreen, line width=1.1pt, domain=-1:3.2] {2-x}", "").replace("text=otGreenDark,inner sep=1.5pt] at (axis cs:3.2,-0.3) {$T$}", ""), "énoncé 1216 : aucune réponse dessinée")

x = sp.symbols("x", real=True)
# ---------------------------------------------------------------- 1216 : f(x) = (x + 2) e^(-x)
f = (x + 2) * sp.exp(-x)
ok(f.subs(x, 0) == 2 and sp.diff(f, x).subs(x, 0) == -1, "f(0) = 2 et f'(0) = -1")
ok(2 - 2 == 0 and (0 - 2) / (2 - 0) == -1, "T passe par A(0 ; 2) et B(2 ; 0), pente -1")
ok(sp.limit(f, x, -sp.oo) == -sp.oo and sp.limit(f, x, sp.oo) == 0, "limites de f")
ok(sp.simplify(sp.diff(f, x) + (x + 1) * sp.exp(-x)) == 0, "f'(x) = -(x + 1)e^(-x)")
ok(sp.simplify(sp.diff(f, x, 2) - x * sp.exp(-x)) == 0, "f''(x) = x e^(-x)")
ok(sp.simplify(f.subs(x, -1) - sp.E) == 0, "maximum f(-1) = e")
g = lambda v: (v + 2) * math.exp(-v)
for v in [k / 10 for k in range(-20, 60)]:
    if v != 0:
        ok((g(v) - (2 - v) > 0) == (v > 0), f"position par rapport à T en {v}")
ok(g(-1.9) < 1 < g(-1.8) and g(1.1) > 1 > g(1.2), "encadrements de alpha et beta")
egal(g(1.1), 1.032, 3, "f(1,1)")
egal(g(1.2), 0.964, 3, "f(1,2)")
ok(abs(g(FM._ALPHA) - 1) < 1e-9 and abs(g(FM._BETA) - 1) < 1e-9, "figure : alpha et beta")
ok(abs(FM.F_TB(0) - 2) < 1e-12, "figure : A")
dans("1216", "=== Type bac - Lecture graphique, convexité et équation f(x) = 1", "$f(1{,}1) \\approx 1{,}032 \\gt 1$")

# ---------------------------------------------------------------- cours, parties VI à IX
gc = (1 - x) * sp.exp(x)
ok(sp.simplify(sp.diff(gc, x) + x * sp.exp(x)) == 0 and sp.simplify(sp.diff(gc, x, 2) + (x + 1) * sp.exp(x)) == 0, "cours : g' et g''")
ok(sp.simplify(gc.subs(x, -1) - 2 / sp.E) == 0 and sp.diff(gc, x).subs(x, -1) == sp.exp(-1), "cours : tangente d’inflexion")
X = sp.symbols("X")
ok(set(sp.solve(X ** 2 - 5 * X + 4, X)) == {1, 4} and sp.expand((sp.exp(x) - 1) * (sp.exp(x) - 4)) == sp.exp(2 * x) - 5 * sp.exp(x) + 4, "cours : X² - 5X + 4")
h = lambda v: math.exp(2 * v) - 5 * math.exp(v) + 4
ok(all((h(k / 100) < 0) == (0 < k / 100 < math.log(4)) for k in range(-300, 300) if abs(k / 100) > 1e-9 and abs(k / 100 - math.log(4)) > 1e-3), "cours : inéquation ]0 ; ln 4[")
egal(10 * math.log(4), 13.9, 1, "10 ln 4")
env = {}
exec([c for c in re.findall(r"```python\n(.*?)```", COURS, re.S) if "def seuil" in c][0], env)
ok(env["seuil"]() == 14 and 500 * math.exp(1.3) <= 2000 < 500 * math.exp(1.4), "cours : seuil = 14")
k = sp.symbols("k", positive=True)
fk = x * sp.exp(-k * x)
ok(sp.simplify(sp.diff(fk, x) - (1 - k * x) * sp.exp(-k * x)) == 0 and sp.simplify(fk.subs(x, 1 / k) - 1 / (k * sp.E)) == 0, "cours : famille f_k")
ok(sp.diff(sp.exp(-x ** 2), x, 2).subs(x, 0) == -2, "cours : e^(-x²) concave en 0")
ok(all(math.exp(v / 10) >= v / 10 + 1 and math.exp(v / 10) > v / 10 for v in range(-100, 100)), "cours : e^x >= x + 1 > x")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
ok(abs(1000 * math.e - 2718) < 1 and abs(50 * math.log(10) - 115.1) < 0.05, "1219 : N(50) et 50 ln 10")
ok(sp.simplify(sp.exp(1 - 2) - 1 / sp.E) == 0 and sp.simplify((x ** 2 * sp.exp(-x)).subs(x, 2) - 4 / sp.E ** 2) == 0, "1214 et 1215 : valeurs")
ok(set(sp.solve(X ** 2 - 3 * X + 2, X)) == {1, 2}, "1211 : X = 1 ou X = 2")
ok("=== Entraînement - Équations avec exponentielle et logarithme" in EXOS and "Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
