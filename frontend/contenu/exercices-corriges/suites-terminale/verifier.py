# -*- coding: utf-8 -*-
"""Vérification des nombres de la page « Exercices corrigés sur les suites (Terminale) ».

    python -X utf8 contenu/exercices-corriges/suites-terminale/verifier.py

Recalcule chaque résultat de l'énoncé et du corrigé (fractions exactes, sympy
pour les limites), contrôle qu'il est bien écrit dans formulaire.md, puis
compare le simulateur (scripts/ressources/outils/suite-recurrente.js, exécuté
par Node) au calcul exact sur les exemples et sur des suites tirées au hasard.
"""
import json
import math
import random
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in TEXTE, f"absent de formulaire.md : {quoi} ({fragment})")


def fr(x, dec):
    """Écriture LaTeX française d'un arrondi : 2,646 → 2{,}646 ; 2 890,6 → 2\\,890{,}6."""
    t = f"{x:.{dec}f}"
    ent, _, d = t.partition(".")
    signe = "-" if ent.startswith("-") else ""
    ent = ent.lstrip("-")
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    groupes.insert(0, ent)
    return signe + "\\,".join(groupes) + ("{,}" + d if d else "")


n = sp.symbols("n", positive=True, integer=True)

# ---------- Exercice 1 ----------
for k in range(1, 301):
    ok(sum(2 * i - 1 for i in range(1, k + 1)) == k * k, f"ex1 somme des impairs n={k}")
ok(sum(range(1, 100, 2)) == 2500, "ex1 1+3+…+99")
ecrit("50^2 = 2\\,500", "ex1 résultat 2 500")
ecrit("99^2 = 9\\,801", "ex1 erreur 9 801")
ok(99 ** 2 == 9801, "ex1 99²")

# ---------- Exercice 2 ----------
for a in [F(1, 100), F(1, 2), F(3), F(7, 3)]:
    for k in range(0, 40):
        ok((1 + a) ** k >= 1 + k * a, f"ex2 Bernoulli a={a} n={k}")
ok(abs(1.01 ** 100 - 2.70481) < 1e-4, "ex2 1,01^100")
ecrit("1{,}01^{100} \\approx 2{,}705", "ex2 valeur 2,705")
# figure : 1 + 0,2n ⩾ 3 dès n = 10, et 1,2^n au-dessus
ok(min(k for k in range(50) if 1 + F(2, 10) * k >= 3) == 10, "ex2 figure rang 10")
ok(all(F(12, 10) ** k >= 1 + F(2, 10) * k for k in range(60)), "ex2 figure 1,2^n au-dessus")

# ---------- Exercice 3 ----------
u = [1.0]
for _ in range(60):
    u.append(math.sqrt(u[-1] + 6))
ecrit(fr(u[1], 3), "ex3 u1")
ecrit(fr(u[2], 3), "ex3 u2")
ok(all(0 <= u[k] <= u[k + 1] <= 3 for k in range(60)), "ex3 encadrement 0 ⩽ un ⩽ un+1 ⩽ 3")
ok(abs(u[-1] - 3) < 1e-12, "ex3 limite 3")
l = sp.symbols("l")
ok(set(sp.solve(l ** 2 - l - 6, l)) == {3, -2}, "ex3 racines 3 et -2")
ok(sp.discriminant(l ** 2 - l - 6, l) == 25, "ex3 discriminant 25")
ok(math.sqrt(6) > 0 and math.sqrt(3 + 6) == 3, "ex3 f(0) et f(3)")

# ---------- Exercice 4 ----------
ok(sp.limit((3 * n ** 2 - n + 1) / (2 * n ** 2 + 5), n, sp.oo) == sp.Rational(3, 2), "ex4 limite 3/2")
ok(sp.limit(sp.sqrt(n ** 2 + n) - n, n, sp.oo) == sp.Rational(1, 2), "ex4 limite 1/2")
ok(sp.limit((2 ** n - 3 ** n) / (3 ** n + 1), n, sp.oo) == -1, "ex4 limite -1")
ok(sp.simplify((sp.sqrt(n ** 2 + n) - n) - 1 / (sp.sqrt(1 + 1 / n) + 1)) == 0, "ex4 quantité conjuguée")
ok(abs(math.sqrt(2) - 1 - 0.414) < 1e-3, "ex4 figure v1 ≈ 0,41")

# ---------- Exercice 5 ----------
for k in range(1, 20001):
    v = 2 + math.cos(k) / k
    ok(2 - 1 / k <= v <= 2 + 1 / k, f"ex5 encadrement n={k}") if k % 997 == 1 else None
    if not (2 - 1 / k <= v <= 2 + 1 / k):
        erreurs.append(f"ex5 encadrement faux n={k}")
ok(all(k + math.cos(k) >= k - 1 for k in range(1, 10000)), "ex5 minoration")

# ---------- Exercice 6 ----------
h = [5 * F(4, 5) ** k for k in range(40)]
ok(h[1] == 4 and h[2] == F(16, 5) and h[3] == F(64, 25), "ex6 h1 h2 h3")
ecrit("$h_1 = 4$, $h_2 = 3{,}2$ et $h_3 = 2{,}56$", "ex6 premières hauteurs")
seuil = math.log(0.002) / math.log(0.8)
ecrit(fr(seuil, 2), "ex6 ln(0,002)/ln(0,8)")
premier = min(k for k in range(1, 40) if h[k] < F(1, 100))
ok(premier == 28, "ex6 premier rebond < 1 cm")
ecrit("**28ᵉ rebond**", "ex6 réponse 28")
ecrit(fr(float(h[27]), 4), "ex6 h27 en m")
ecrit(fr(float(h[28]), 4), "ex6 h28 en m")
ecrit(fr(float(h[27]) * 100, 2) + "$ cm", "ex6 h27 en cm")
ecrit(fr(float(h[28]) * 100, 2) + "$ cm", "ex6 h28 en cm")
for k in range(0, 30):
    D = 5 + 2 * sum(h[1:k + 1])
    ok(D == 45 - 40 * F(4, 5) ** k, f"ex6 distance D{k}")
ok(sum(h[1:11]) == 20 * (1 - F(4, 5) ** 10), "ex6 somme géométrique")

# ---------- Exercice 7 ----------
u = [F(2000)]
for _ in range(40):
    u.append(F(9, 10) * u[-1] + 300)
ok(u[1] == 2100 and u[2] == 2190, "ex7 u1 u2")
ok(all(u[k] == 3000 - 1000 * F(9, 10) ** k for k in range(41)), "ex7 forme explicite")
ok(all((u[k + 1] - 3000) == F(9, 10) * (u[k] - 3000) for k in range(40)), "ex7 v géométrique")
s7 = math.log(0.1) / math.log(0.9)
ecrit(fr(s7, 2), "ex7 ln(0,1)/ln(0,9)")
ok(min(k for k in range(41) if u[k] >= 2900) == 22, "ex7 rang 22")
ecrit(fr(float(u[21]), 1), "ex7 u21")
ecrit(fr(float(u[22]), 1), "ex7 u22")
ecrit("2025 + 22 = 2047", "ex7 année 2047")
# programme Python du corrigé, exécuté tel quel
code = re.search(r"::: etape Le programme complété\n```python\n(.*?)```", TEXTE, re.S)
ok(code is not None, "ex7 programme Python présent")
if code:
    sortie = subprocess.run([sys.executable, "-c", code.group(1)], capture_output=True, text=True).stdout.strip()
    ok(sortie == "22", f"ex7 le programme affiche {sortie!r} au lieu de 22")

# ---------- Exercice 8 ----------
u = [F(1)]
for _ in range(60):
    u.append(u[-1] / (1 + u[-1]))
ok(u[1] == F(1, 2) and u[2] == F(1, 3) and u[3] == F(1, 4), "ex8 premiers termes")
ok(all(u[k] == F(1, k + 1) for k in range(61)), "ex8 un = 1/(n+1)")
ok(all(1 / u[k + 1] - 1 / u[k] == 1 for k in range(60)), "ex8 v arithmétique de raison 1")

# ---------- Simulateur (Node) ----------
script = r"""
const fs = require('fs'), vm = require('vm');
const bac = { window: {} }; vm.createContext(bac);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac);
const S = bac.window.OTSuite;
const cas = JSON.parse(fs.readFileSync(0, 'utf8'));
const t = (h) => String(h).replace(/<sup>/g, '^').replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>');
console.log(JSON.stringify(cas.map((c) => {
  const r = S.construire(...c);
  if (r.erreur) return { erreur: r.erreur };
  return { formule: t(r.formule), limite: r.limite.type, valeur: r.limite.valeur ? r.limite.valeur.map(String) : null,
    variation: r.variation, termes: r.termes, seuil: r.seuilRes ? { trouve: r.seuilRes.trouve, n: r.seuilRes.n } : null,
    html: S.resultatHtml(r, 600).length };
})));
"""
outil = FRONT / "scripts" / "ressources" / "outils" / "suite-recurrente.js"
random.seed(7)
cas = [
    ["2000", "0,9", "300", "2900", "30"],
    ["5", "0,8", "0", "0,01", "30"],
    ["2", "1", "3", "50", "20"],
    ["1000", "1,05", "0", "2000", "20"],
    ["10", "-0,5", "6", "", "15"],
]
for _ in range(400):
    a = random.choice(["0,5", "0,9", "1,1", "-0,5", "1", "2", "0,25", "-1", "1/3", "-2", "0"])
    cas.append([str(random.randint(-50, 50)), a, str(random.randint(-20, 20)), str(random.randint(-200, 200)), "25"])
res = subprocess.run(["node", "-e", script, str(outil)], input=json.dumps(cas), capture_output=True, text=True, encoding="utf-8")
if res.returncode:
    erreurs.append("simulateur : échec de Node\n" + res.stderr)
else:
    sorties = json.loads(res.stdout)

    def lire(s):
        s = s.replace(",", ".")
        return F(s) if "/" not in s else F(s.split("/")[0]) / F(s.split("/")[1])

    ok(sorties[0]["seuil"] == {"trouve": True, "n": 22}, "simulateur : exemple du club (22)")
    ok(sorties[0]["formule"].replace(" ", " ").endswith("3 000 − 1 000 × 0,9^n"), f"simulateur : formule du club {sorties[0]['formule']}")
    ok(sorties[1]["seuil"] == {"trouve": True, "n": 28}, "simulateur : exemple de la balle (28)")
    ok(sorties[3]["seuil"] == {"trouve": True, "n": 15}, "simulateur : placement 1,05 (15)")
    for c, s in zip(cas, sorties):
        if "erreur" in s:
            erreurs.append(f"simulateur : erreur inattendue {c} → {s['erreur']}")
            continue
        u0, a, b, S = lire(c[0]), lire(c[1]), lire(c[2]), (lire(c[3]) if c[3] else None)
        # termes exacts et termes flottants « comme Python »
        ex, fl = [u0], [float(u0)]
        for _ in range(int(c[4]) - 1):
            ex.append(a * ex[-1] + b)
            fl.append(float(a) * fl[-1] + float(b))
        ok(len(s["termes"]) == len(fl) and all(x == y for x, y in zip(s["termes"], fl)), f"simulateur : termes {c}")
        ok(all(abs(float(x) - y) <= 1e-6 * max(1, abs(float(x))) for x, y in zip(ex, s["termes"])), f"simulateur : termes exacts {c}")
        # limite
        if a == 1:
            attendu = "finie" if b == 0 else ("plus" if b > 0 else "moins")
        elif a == 0:
            attendu = "finie"
        else:
            L = b / (1 - a)
            if u0 == L or abs(a) < 1:
                attendu = "finie"
            elif a <= -1:
                attendu = "aucune"
            else:
                attendu = "plus" if u0 > L else "moins"
        ok(s["limite"] == attendu, f"simulateur : limite {c} → {s['limite']} au lieu de {attendu}")
        # seuil : premier rang trouvé par la boucle Python équivalente
        if S is not None:
            # 5 000 rangs au plus ici (le simulateur va jusqu'à un million) : au-delà,
            # on vérifie seulement que le simulateur ne trouve pas un rang plus petit.
            monter = float(u0) < float(S)
            v, k, trouve = float(u0), 0, float(u0) == float(S)
            while not trouve and k < 5_000:
                v = float(a) * v + float(b)
                k += 1
                if not math.isfinite(v):
                    break
                if (v >= float(S)) if monter else (v <= float(S)):
                    trouve = True
            if trouve and k > 0 and attendu == "finie" and a not in (0, 1) and S == b / (1 - a) and u0 != S:
                trouve = False
            if trouve:
                ok(s["seuil"] == {"trouve": True, "n": k}, f"simulateur : seuil {c} → {s['seuil']} au lieu du rang {k}")
            else:
                ok(not s["seuil"]["trouve"] or s["seuil"]["n"] > 5_000, f"simulateur : seuil {c} → {s['seuil']}, jamais atteint attendu")

print(f"{controles} contrôles, {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
