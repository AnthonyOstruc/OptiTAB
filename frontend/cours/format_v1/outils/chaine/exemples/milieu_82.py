# Notion 82 « Limites des fonctions » — reprise du 25/11 (audit des types du bac).
# 11 exercices : 2 Découverte, 7 Entraînement, 1 Problème (1192 réécrit), 1 Type bac (1197 réécrit, avec un vrai/faux).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 7 + ["Problème"] + ["Type bac"]
# Consigne du 25/11 : figure dans l'énoncé seulement là où elle sert (lecture graphique).
SANS_FIGURE_ENONCE = {"1188", "1189", "1190", "1195", "1194", "1196", "1191", "1193", "867"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_limites.py")], capture_output=True, text=True, encoding="utf-8")
ok(", 0 erreur(s)" in res.stdout and "réussis" in res.stdout, "verif_limites.py : " + res.stdout[-600:] + res.stderr[-400:])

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


def code_de(cle, marqueur):
    blocs_ = [c for c in re.findall(r"```python\n(.*?)```", bloc_ex(cle), re.S) if marqueur in c]
    ok(len(blocs_) == 1, f"{cle} : programme « {marqueur} » introuvable")
    env = {}
    exec(blocs_[0], env)
    return env


# ---------------------------------------------------------------- images et correspondance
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
    for v in corr[genre].values():
        for w in v.values():
            ok((ICI / "figures" / "images" / w["fichier"]).exists(), f"{genre} : image absente {w['fichier']}")
for nom in ("conc_enonce", "tb_enonce"):  # énoncés : aucune réponse dessinée
    ok("otGreenDark" not in FM.FIGURES[nom] and "guide" not in FM.FIGURES[nom], f"{nom} : réponse dessinée dans l'énoncé")

x, t, X = sp.symbols("x t X", real=True)

# ---------------------------------------------------------------- 1192 : C(t) = 10 t e^(-0,5 t)
C = 10 * t * sp.exp(-t / 2)
ok(sp.limit(C, t, sp.oo) == 0, "1192 : limite 0")
ok(sp.simplify(C.subs(t, 2 * X) - 20 * X * sp.exp(-X)) == 0, "1192 : C(t) = 20 X e^(-X)")
ok(sp.limit(X * sp.exp(-X), X, sp.oo) == 0, "1192 : X e^(-X) -> 0")
dC = sp.diff(C, t)
ok(sp.simplify(dC - 5 * (2 - t) * sp.exp(-t / 2)) == 0 and sp.solve(dC, t) == [2], "1192 : maximum en t = 2 (C décroissante après 2)")
Cf = lambda s: 10 * s * math.exp(-0.5 * s)
ok(Cf(0) == 0, "C(0)")
egal(Cf(2), 7.36, 2, "C(2)")
egal(20 * math.exp(-1), 7.36, 2, "20 e^-1")
for s_, v_ in ((13, 0.195), (14, 0.128), (15, 0.083)):
    egal(Cf(s_), v_, 3, f"C({s_})")
ok(Cf(2) > 0.1 and next(s for s in range(2, 60) if Cf(s) < 0.1) == 15, "premier entier : 15")
ok(code_de("1192", "while C(t) >= 0.1")["elimination"]() == 15, "programme 1192")
ok(abs(FM.C_MED(2) - 20 * math.exp(-1)) < 1e-12, "figure : maximum")
dans("1192", "| $13$ | $0{,}195$ |", "| $14$ | $0{,}128$ |", "| $15$ | $0{,}083$ |", "La fonction renvoie $15$", "$C(2) = 20\\,e^{-1} \\approx 7{,}36$")

# ---------------------------------------------------------------- 1197 : f(x) = (2e^x + 1)/(e^x - 1)
f = (2 * sp.exp(x) + 1) / (sp.exp(x) - 1)
ok(sp.limit(f, x, sp.oo) == 2 and sp.limit(f, x, -sp.oo) == -1, "1197 : limites en +-inf")
ok(sp.limit(f, x, 0, "+") == sp.oo and sp.limit(f, x, 0, "-") == -sp.oo, "1197 : limites en 0")
ok(sp.simplify(f - (2 + sp.exp(-x)) / (1 - sp.exp(-x))) == 0, "1197 : autre écriture")
ok(sp.simplify(f - 2 - 3 / (sp.exp(x) - 1)) == 0, "1197 : f - 2 = 3/(e^x - 1)")
ok(sp.simplify(f + 1 - 3 * sp.exp(x) / (sp.exp(x) - 1)) == 0, "1197 : f + 1")
for v_ in (-3, -1, -0.2, 0.2, 1, 3):
    fv = (2 * math.exp(v_) + 1) / (math.exp(v_) - 1)
    ok((fv > 2) == (v_ > 0) and (v_ > 0 or fv < -1), f"position en {v_}")
ok(abs(FM.F_TB(FM.X_DROITE) - 7) < 1e-9 and abs(FM.F_TB(FM.X_GAUCHE) + 5) < 1e-9, "figure : bornes des branches")
ok(sp.limit(sp.exp(1 / x), x, 0, "-") == 0 and sp.limit(sp.exp(1 / x), x, 0, "+") == sp.oo, "affirmation 1 (vrai)")
ok(sp.limit(2 * x - x, x, sp.oo) == sp.oo, "affirmation 2 (faux, contre-exemple)")
ok(sp.limit(sp.exp(x) - x ** 3, x, sp.oo) == sp.oo and sp.limit(x ** 3 / sp.exp(x), x, sp.oo) == 0, "affirmation 3 (vrai)")
ok(sp.expand(2 * sp.exp(x) + 1 - 2 * (sp.exp(x) - 1)) == 3, "réduction au même dénominateur")
reps = re.findall(r"^\d\. (Vrai|Faux) ", bloc_ex("1197").split("Solution:")[1], re.M)
ok(reps == ["Vrai", "Faux", "Vrai"], f"1197 : réponses vrai/faux {reps}")

# ---------------------------------------------------------------- cours, partie VIII
h = (3 * sp.exp(x) + 2) / (sp.exp(x) + 1)
ok(sp.limit(h, x, sp.oo) == 3 and sp.limit(h, x, -sp.oo) == 2, "cours : deux asymptotes")
ok(sp.simplify(h - (3 + 2 * sp.exp(-x)) / (1 + sp.exp(-x))) == 0, "cours : factorisation par e^x")
ok(sp.simplify((x * sp.exp(-2 * x)).subs(x, X / 2) - X * sp.exp(-X) / 2) == 0 and sp.limit(x * sp.exp(-2 * x), x, sp.oo) == 0, "cours : x e^(-2x)")
ok("[IMAGE_6]" in COURS and "## VIII. Méthodes du bac" in COURS, "cours : partie VIII")
ok("=== DS" not in EXOS and "Type examen" not in EXOS, "étiquettes « Type bac »")
