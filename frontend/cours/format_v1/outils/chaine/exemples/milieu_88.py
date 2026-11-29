# Notion 88 « Primitives » — reprise du 25/11 (audit des types du bac).
# 12 exercices : 3 Découverte, 7 Entraînement, 1 Problème, 1 Type bac (1230 réécrit : vérifier une primitive, vrai ou faux).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 7 + ["Problème"] + ["Type bac"]
SANS_FIGURE_ENONCE = {"1221", "1222", "1223", "1224", "1228", "1226", "1227", "1229", "1225", "1230"}
SANS_FIGURE_CORRIGE = {"1222", "1228", "1226", "1227", "1229", "1225"}  # listes de calculs de primitives

import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_primitives.py")], capture_output=True, text=True, encoding="utf-8")
ok("TOUT EST JUSTE" in res.stdout, "verif_primitives.py : " + res.stdout[-600:] + res.stderr[-400:])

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
xp = sp.symbols("xp", positive=True)
d = lambda F, f, var=x: sp.simplify(sp.diff(F, var) - f) == 0
# ---------------------------------------------------------------- 1230 (type bac)
ok(d(x * sp.exp(x), (x + 1) * sp.exp(x)) and (x * sp.exp(x) + 2).subs(x, 0) == 2, "1230 Q1-Q2")
ok(d(xp * sp.log(xp) - xp, sp.log(xp), xp) and (xp * sp.log(xp) - xp + 1).subs(xp, 1) == 0, "1230 Q3")
ok(sp.diff(2 * sp.exp(2 * x), x) == 4 * sp.exp(2 * x) and d(sp.exp(2 * x) / 2, sp.exp(2 * x)), "1230 affirmation 1 (faux)")
ok(sp.simplify(sp.diff(sp.sin(x) ** 2, x) - sp.diff(-sp.cos(x) ** 2, x)) == 0 and sp.simplify(sp.sin(x) ** 2 + sp.cos(x) ** 2) == 1, "1230 affirmation 2 (vrai)")
ok(not d(sp.log(x ** 2 + 1), 1 / (x ** 2 + 1)) and d(sp.log(x ** 2 + 1), 2 * x / (x ** 2 + 1)), "1230 affirmation 4 (faux)")
reps = re.findall(r"^\d\. (Vrai|Faux) :", [b for b in EXOS.split("\n===\n") if "Id: 1230" in b][0].split("Solution:")[1], re.M)
ok(reps == ["Faux", "Vrai", "Vrai", "Faux"], f"1230 : vrai/faux {reps}")
# ---------------------------------------------------------------- cours, parties VII à XII
ok(d((x - 1) * sp.exp(x), x * sp.exp(x)) and d(sp.log(1 + sp.exp(x)), sp.exp(x) / (1 + sp.exp(x))), "cours VII")
ok(d(x ** 3 / 3 - x, x ** 2 - 1), "cours VIII")
egal(math.sqrt(20 / 4.9), 2.0, 1, "cours IX : durée de chute")
ok(d(x ** 2 + x + 3, 2 * x + 1) and (x ** 2 + x + 3).subs(x, 0) == 3, "cours XI")
ok(d(sp.exp(x ** 2) / 2, x * sp.exp(x ** 2)), "cours XII : x e^(x²)")
u = sp.Function("u")(x)
ok(d(-1 / u, sp.diff(u, x) / u ** 2) and d(2 * sp.sqrt(u), sp.diff(u, x) / sp.sqrt(u)) and d(u ** 4 / 4, sp.diff(u, x) * u ** 3), "cours XII : formes composées")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
ok(d(-1 / (6 * (3 * x + 1) ** 2), 1 / (3 * x + 1) ** 3), "1224 Q3")
ok(sp.simplify(xp / sp.sqrt(xp + 1) - (sp.sqrt(xp + 1) - 1 / sp.sqrt(xp + 1))) == 0, "1229 Q3 : décomposition")
ok(d(sp.Rational(2, 5) * xp ** 2 * sp.sqrt(xp), xp * sp.sqrt(xp), xp), "1229 Q1")
t = sp.symbols("t")
V = 500 - 400 * sp.exp(-t / 10)
ok(V.subs(t, 0) == 100 and d(V, 40 * sp.exp(-t / 10), t) and abs(float(sp.solve(sp.Eq(V, 400), t)[0]) - 10 * math.log(4)) < 1e-12, "5255 : V(0), V' et t = 10 ln 4")
egal(float(V.subs(t, 10) - V.subs(t, 5)), 95.5, 1, "5255 : volume entre 5 et 10 min")
ok(d((x ** 2 - 2 * x + 2) * sp.exp(x), x ** 2 * sp.exp(x)), "1227 Q1")
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
