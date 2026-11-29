# Notion 81 « Limites et convergence des suites » — reprise du 25/11 (audit des types d'exercices du bac).
# 14 exercices : 2 Découverte, 6 Entraînement, 3 Problème, 3 Type bac (chapitre déjà en ligne, complété).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 6 + ["Problème"] * 3 + ["Type bac"] * 3
# Consigne du propriétaire (25/11) : « des figures là où c'est nécessaire, pas obligé que tous les exercices en aient ».
# Énoncés sans figure : calculs de limites et récurrences (une figure n'apporterait rien ou donnerait la réponse).
SANS_FIGURE_ENONCE = {"1162", "1163", "1167", "1164", "1165", "1166", "1169", "1168", "7129", "7130"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

# ---------------------------------------------------------------- anciens contrôles (sympy) toujours justes
res = subprocess.run([sys.executable, str(ICI / "verif_limites_suites.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.stdout.strip().endswith("TOUT EST JUSTE"), "verif_limites_suites.py : " + res.stdout[-400:] + res.stderr[-400:])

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


# ---------------------------------------------------------------- figures et correspondance des images
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b_ in EXOS.split("\n===\n"):
    if "Id: " not in b_:
        continue
    cle = re.search(r"^Id: (\S+)$", b_, re.M).group(1)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b_)})
    ok(sorted(int(p) for p in corr["exercices"].get(cle, {})) == nums, f"{cle} : images du texte {nums} ≠ correspondance")
    for p, v in corr["exercices"].get(cle, {}).items():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{cle} : image absente {v['fichier']}")
        ok(len(v["alt"]) >= 40, f"{cle} : texte de remplacement trop court ({v['fichier']})")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    cles = sorted(int(p) for v in corr[genre].values() for p in v)
    ok(cles == nums or set(nums) <= set(cles), f"{genre} : images {nums} / correspondance {cles}")
ok(corr["exercices"]["1170"]["1"]["fichier"] == "enonce_pb.png" and corr["exercices"]["1170"]["2"]["fichier"] == "escalier_pb.png", "1170 : figures")
ok([corr["exercices"]["1171"][k]["fichier"] for k in "123"] == ["enonce_ds.png", "escalier_ds.png", "ds_gend.png"], "1171 : figures")
for nom in ("enonce_pb", "enonce_ds", "enonce_homog", "enonce_vf_droite"):  # énoncés : rien de construit
    ok("otGreenDark,line width=1.1pt" not in FM.FIGURES[nom] and r"\draw[guide]" not in FM.FIGURES[nom], f"{nom} : réponse dessinée dans l'énoncé")

# ---------------------------------------------------------------- cours, partie VII : u_{n+1} = 0,6 u_n + 4, u_0 = 2
u = 2.0
for i in range(13):
    ok(abs(u - (10 - 8 * 0.6 ** i)) < 1e-12 and abs(FM.U_AUX[i] - u) < 1e-12, f"cours VII : u_{i}")
    u = 0.6 * u + 4
ok(abs(0.6 * 10 + 4 - 10) < 1e-12, "cours VII : point fixe 10")
x = sp.symbols("x")
a_, b_, u0_ = sp.symbols("a b u0")
l_ = b_ / (1 - a_)
ok(sp.simplify((a_ * (u0_) + b_ - l_) - a_ * (u0_ - l_)) == 0, "cours VII : v_{n+1} = a v_n")
ok("$u_n = 10 - 8 \\times 0{,}6^n$" in COURS and "$v_0 = -8$" in COURS, "cours VII : textes")

# ---------------------------------------------------------------- nouveau-1 : abonnés
u = [20.0]
for _ in range(40):
    u.append(0.85 * u[-1] + 6)
egal(u[1], 23, 6, "u1")
egal(u[2], 25.55, 6, "u2")
for i in range(41):
    ok(abs(u[i] - (40 - 20 * 0.85 ** i)) < 1e-9, f"forme explicite u_{i}")
    ok(abs((u[i] - 40) - (-20) * 0.85 ** i) < 1e-9, f"v_{i} géométrique")
    if i < 40:
        ok(abs((u[i + 1] - u[i]) - 3 * 0.85 ** i) < 1e-9 and u[i + 1] > u[i], f"u_(n+1) - u_n = 3 × 0,85^n ({i})")
    ok(u[i] < 40, "u_n < 40")
for i, p_, v_ in ((17, 0.0631, 38.738), (18, 0.0536, 38.927), (19, 0.0456, 39.088)):
    egal(0.85 ** i, p_, 4, f"0,85^{i}")
    egal(u[i], v_, 3, f"u_{i}")
premier = next(i for i in range(41) if u[i] > 39)
ok(premier == 19 and 2026 + premier == 2045, "premier rang u_n > 39")
ok(code_de("7129", "while u <= 39")["premier_rang"]() == 19, "programme des abonnés")
egal(math.log(0.05) / math.log(0.85), 18.4, 1, "ln 0,05 / ln 0,85")
ok(0.15 * 40 == 6, "équilibre 40")
ok(all(abs(FM.U_AB[i] - u[i]) < 1e-9 for i in range(31)), "figure abonnes_nuage")
dans("7129", "$u_1 = 23$, $u_2 = 25{,}55$", "$v_0 = u_0 - 40 = 20 - 40 = -20$", "| $18$ | $0{,}053\\,6$ | $38{,}927$ |", "l’année $2026 + 19 = 2045$")
ok("u_{18}\\approx38{,}93" in FM.FIGURES["abonnes_nuage"] and "u_{19}\\approx39{,}09" in FM.FIGURES["abonnes_nuage"], "étiquettes de la figure")
egal(u[18], 38.93, 2, "u18 (figure)")
egal(u[19], 39.09, 2, "u19 (figure)")

# ---------------------------------------------------------------- nouveau-2 : Bernoulli, comparaison, w_n
for a in (0.001, 0.02, 0.5, 1, 2, 7):
    for n in range(60):
        ok((1 + a) ** n >= 1 + n * a - 1e-12, f"Bernoulli a={a}, n={n}")
k_, a_s = sp.symbols("k a", positive=True)
ok(sp.expand((1 + k_ * a_s) * (1 + a_s) - (1 + (k_ + 1) * a_s + k_ * a_s ** 2)) == 0, "développement de l'hérédité")
ok(1.02 ** 35 < 2 <= 1.02 ** 36, "plus petit rang 36")
ok(next(n for n in range(100) if 1.02 ** n >= 2) == 36, "rang 36")
ok(next(n for n in range(100) if 1 + 0.02 * n >= 2 - 1e-12) == 50, "Bernoulli : rang 50")
egal(1.02 ** 35, 1.9999, 4, "1,02^35")
egal(1.02 ** 36, 2.0399, 4, "1,02^36")
egal(1.02 ** 50, 2.6916, 4, "1,02^50")
dans("7130", "| $35$ | $1{,}999\\,9$ |", "| $36$ | $2{,}039\\,9$ |", "| $50$ | $2{,}691\\,6$ |")
w = [1.0]
for _ in range(300):
    w.append(w[-1] + 1 / w[-1])
for i in range(300):
    ok(w[i] >= 1 and w[i + 1] > w[i] and w[i + 1] ** 2 >= w[i] ** 2 + 2 - 1e-9 and w[i] ** 2 >= 1 + 2 * i - 1e-9, f"w_{i}")
ok(all(abs(FM.W_PB[i] - w[i]) < 1e-12 for i in range(21)), "figure w_racine")
wn = sp.symbols("w", positive=True)
ok(sp.expand((wn + 1 / wn) ** 2 - (wn ** 2 + 2 + 1 / wn ** 2)) == 0, "carré de w_(n+1)")
ok(all(math.sqrt(i) + math.cos(i) >= math.sqrt(i) - 1 for i in range(500)), "sqrt n + cos n")

# ---------------------------------------------------------------- nouveau-3 : f(x) = 5 - 4/(x + 1)
f = lambda t: 5 - 4 / (t + 1)
L = 2 + math.sqrt(5)
u = [1.0]
for _ in range(30):
    u.append(f(u[-1]))
ok(u[1] == 3 and u[2] == 4, "u1 = 3, u2 = 4")
ok(all(1 <= u[i] <= u[i + 1] <= 5 and u[i] <= L for i in range(29)), "1 <= u_n <= u_(n+1) <= 5")
ok(sp.simplify(sp.diff(5 - 4 / (x + 1), x) - 4 / (x + 1) ** 2) == 0, "f'")
ok(sp.Rational(13, 3) == 5 - sp.Rational(4, 6), "f(5) = 13/3")
lv = sp.symbols("l")
ok(set(sp.solve(sp.Eq(5 - 4 / (lv + 1), lv), lv)) == {2 - sp.sqrt(5), 2 + sp.sqrt(5)}, "solutions de f(l) = l")
ok(sp.expand((lv + 1) * 5 - 4 - lv * (lv + 1) + (lv ** 2 - 4 * lv - 1)) == 0, "équation l^2 - 4l - 1 = 0")
ok((-4) ** 2 - 4 * 1 * (-1) == 20, "discriminant 20")
egal(2 - math.sqrt(5), -0.24, 2, "2 - racine 5")
egal(L, 4.236, 3, "l")
egal(L, 4.24, 2, "l (2 déc.)")
for i, (ui, ec) in {4: (4.23077, 0.0053), 5: (4.23529, 0.00077), 6: (4.23596, 0.00011), 7: (4.23605, 0.000016)}.items():
    egal(u[i], ui, 5, f"u_{i}")
    ok(float(f"{L - u[i]:.2g}") == ec, f"écart au rang {i} : {L - u[i]:.3g} ≠ {ec}")
env = code_de("7131", "while 2 + sqrt(5) - u >= e")
ok(env["rang"](0.001) == 5 and env["rang"](0.0001) == 7, "rang(0.001) = 5, rang(0.0001) = 7")
ok(next(i for i in range(30) if L - u[i] < 1e-3) == 5 and next(i for i in range(30) if L - u[i] < 1e-4) == 7, "seuils")
egal(1 / (4 / (L + 1) ** 2), 6.85, 2, "rapport des écarts (environ 7)")
ok(all(6.5 < (L - u[i]) / (L - u[i + 1]) < 7.5 for i in range(3, 9)), "écart divisé par environ 7")
ok(abs(FM.L_HOM - L) < 1e-12 and FM.T_HOM[:3] == [1.0, 3.0, 4.0], "figure escalier_homog")
dans("7131", "`rang(0.001)` renvoie $5$ et `rang(0.0001)` renvoie $7$", "$\\ell = 2 + \\sqrt{5} \\approx 4{,}236$")

# ---------------------------------------------------------------- nouveau-4 : vrai ou faux
cex = [2 - 1 / (i + 1) for i in range(200)]
ok(all(cex[i] < cex[i + 1] < 2 < 3 for i in range(199)), "affirmation 1 : contre-exemple croissant, majoré par 3")
ok(abs(cex[-1] - 2) < 0.01, "affirmation 1 : limite 2")
ex2 = [2 + 3 * (-1) ** i / (i + 2) for i in range(200)]
ok(all(abs(ex2[i] - 2) <= 3 / (i + 1) for i in range(200)), "figure de l'affirmation 2 : termes dans l'entonnoir")
nn = sp.symbols("n", positive=True, integer=True)
ok(sp.limit((1 + 5 ** nn) / (2 + 3 ** nn), nn, sp.oo) == sp.oo, "affirmation 3 : limite +infini")
ok(sp.simplify((1 + 5 ** nn) / (2 + 3 ** nn) - (sp.Rational(5, 3)) ** nn * (1 + 5 ** -nn) / (1 + 2 * 3 ** -nn)) == 0, "affirmation 3 : factorisation")
g = lambda t: 0.5 * t + 1
ok(g(0) == 1 and g(2) == 2 and g(4) == 3 and g(6) == 4, "affirmation 4 : points de la droite")
t = [6.0]
for _ in range(40):
    t.append(g(t[-1]))
ok(t[1] == 4 < t[0] and t[2] == 3 and all(t[i + 1] < t[i] for i in range(40)) and abs(t[-1] - 2) < 1e-9, "affirmation 4 : décroissante vers 2")
ok(FM.T_VF[:3] == [6.0, 4.0, 3.0], "figure escalier_vf")
ok(all(3 ** i >= 1 + 2 * i for i in range(80)), "affirmation 5")
ok(sp.expand(3 * (1 + 2 * k_) - (3 + 6 * k_)) == 0 and sp.expand(3 + 2 * k_ - (1 + 2 * (k_ + 1))) == 0, "affirmation 5 : hérédité")
reps = re.findall(r"^\d\. (Vrai|Faux) :", bloc_ex("7132").split("Solution:")[1], re.M)
ok(reps == ["Faux", "Vrai", "Faux", "Faux", "Vrai"], f"vrai/faux : {reps}")

# ---------------------------------------------------------------- 1170 (question 1 ajoutée) et 1171 (question 9 ajoutée)
v = [0.0]
for _ in range(3):
    v.append((v[-1] + 3) / 4)
ok(v[1] == 0.75 and v[2] == 0.9375, "1171 : v1, v2")
dans("1171", "$v_1 = \\dfrac{3}{4}$", "$v_2 = \\dfrac{0{,}75 + 3}{4} = 0{,}937\\,5$", "=== Type bac - Limites, gendarmes et suite récurrente")
ok("=== DS" not in EXOS and "Type examen" not in EXOS, "étiquettes : « Type bac »")
dans("1170", "1. Construire sur l’axe des abscisses les termes $u_1$ et $u_2$", "## Question 5 : Algorithme de seuil")
ok(code_de("1170", "while 2 - u >= e")["seuil"](0.001) == 6, "1170 : seuil(0.001) = 6")
ok(len(re.findall(r"::: attention Erreur fréquente", EXOS)) >= 70, "erreurs fréquentes")
