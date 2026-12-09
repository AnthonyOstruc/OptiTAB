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
u = [1.0]
for _ in range(60):
    u.append(math.sqrt(u[-1] + 6))
ecrit(fr(u[1], 3), "ex2 u1")
ecrit(fr(u[2], 3), "ex2 u2")
ok(all(0 <= u[k] <= u[k + 1] <= 3 for k in range(60)), "ex2 encadrement 0 ⩽ un ⩽ un+1 ⩽ 3")
ok(abs(u[-1] - 3) < 1e-12, "ex2 limite 3")
l = sp.symbols("l")
ok(set(sp.solve(l ** 2 - l - 6, l)) == {3, -2}, "ex2 racines 3 et -2")
ok(sp.discriminant(l ** 2 - l - 6, l) == 25, "ex2 discriminant 25")
ok(math.sqrt(6) > 0 and math.sqrt(3 + 6) == 3, "ex2 f(0) et f(3)")

# ---------- Exercice 3 ----------
for k in range(1, 20001):
    v = 2 + math.cos(k) / k
    ok(2 - 1 / k <= v <= 2 + 1 / k, f"ex3 encadrement n={k}") if k % 997 == 1 else None
    if not (2 - 1 / k <= v <= 2 + 1 / k):
        erreurs.append(f"ex3 encadrement faux n={k}")
ok(all(k + math.cos(k) >= k - 1 for k in range(1, 10000)), "ex3 minoration")

# ---------- Exercice 4 ----------
u = [F(2000)]
for _ in range(40):
    u.append(F(9, 10) * u[-1] + 300)
ok(u[1] == 2100 and u[2] == 2190, "ex4 u1 u2")
ok(all(u[k] == 3000 - 1000 * F(9, 10) ** k for k in range(41)), "ex4 forme explicite")
ok(all((u[k + 1] - 3000) == F(9, 10) * (u[k] - 3000) for k in range(40)), "ex4 v géométrique")
s7 = math.log(0.1) / math.log(0.9)
ecrit(fr(s7, 2), "ex4 ln(0,1)/ln(0,9)")
ok(min(k for k in range(41) if u[k] >= 2900) == 22, "ex4 rang 22")
ecrit(fr(float(u[21]), 1), "ex4 u21")
ecrit(fr(float(u[22]), 1), "ex4 u22")
ecrit("2025 + 22 = 2047", "ex4 année 2047")
# programme Python du corrigé, exécuté tel quel
code = re.search(r"::: etape Le programme complété\n```python\n(.*?)```", TEXTE, re.S)
ok(code is not None, "ex4 programme Python présent")
if code:
    sortie = subprocess.run([sys.executable, "-c", code.group(1)], capture_output=True, text=True).stdout.strip()
    ok(sortie == "22", f"ex4 le programme affiche {sortie!r} au lieu de 22")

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
    ["500", "0,95", "120", "2000", "40"],
    ["5", "0,8", "0", "0,01", "30"],
    ["2000", "0,9", "300", "2900", "30"],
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

    ok(sorties[0]["seuil"] == {"trouve": True, "n": 31}, "simulateur : exemple des abonnés (31)")
    ok(sorties[0]["formule"].replace(" ", " ").endswith("2 400 − 1 900 × 0,95^n"), f"simulateur : formule des abonnés {sorties[0]['formule']}")
    ok(sorties[1]["seuil"] == {"trouve": True, "n": 28}, "simulateur : exemple de la balle (28)")
    # Le club de l'exercice 4 n'est plus un exemple de l'outil (il en donnerait la réponse),
    # mais le simulateur doit toujours retrouver ses résultats.
    ok(sorties[2]["seuil"] == {"trouve": True, "n": 22}, "simulateur : suite du club (22)")
    ok(sorties[2]["formule"].replace(" ", " ").endswith("3 000 − 1 000 × 0,9^n"), f"simulateur : formule du club {sorties[2]['formule']}")
    ok(sorties[4]["seuil"] == {"trouve": True, "n": 15}, "simulateur : placement 1,05 (15)")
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

EXAMEN = "Type bac"
# ---------------------------------------------------------------- Forme de la page (4 exercices, consigne du 07/12/2026)
from PIL import Image

INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b4 exercices\b", INFO[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("1234"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None,
       f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN,
   f"le dernier exercice, et lui seul, est « {EXAMEN} »")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
src_fig = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok(re.findall(r'^    "([^"]+)":', src_fig.split("FIGURES = {", 1)[1], re.M) == [f["nom"] for f in figs],
   "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
exos_forme = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos_forme), 2):
    k, txt = exos_forme[i], exos_forme[i + 1]
    posees = len(re.findall(r"^\d+\. ", txt.split("[CORRECTION]")[0], re.M))
    corrigees = len(re.findall(r"^#### Question ", txt, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for q in re.split(r"^#### ", txt.split("[CORRECTION]")[1].split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"Ex{k} « {q.splitlines()[0]} » : il manque {boite}")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
ok("Après l’exercice 3" in CORPS.split("## Exercice 1 :")[0], "conseil : place de l’outil")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", CORPS, flags=re.S))
ok("'" not in sans_code, "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")

print(f"{controles} contrôles, {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
