# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés de calcul littéral (4e) ».

    python -X utf8 contenu/exercices-corriges/calcul-litteral-4e/verifier.py

1. Recalcule avec sympy chaque réduction, développement, factorisation, valeur
   et preuve de l'énoncé, du corrigé et de la FAQ, et contrôle que le résultat
   est bien écrit dans formulaire.md.
2. Contrôle les schémas (découpages, nombres de cases et de points, jardin).
3. Compare l'outil « Développer, réduire et vérifier » en mode 4e
   (scripts/ressources/outils/developper-reduire.js, exécuté par Node) à sympy
   sur des milliers d'expressions : forme réduite exacte, CHAQUE ligne
   intermédiaire égale à l'expression, et aucune identité remarquable (3e).
"""
import importlib.util
import json
import random
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from PIL import Image

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0
x, n, p = sp.symbols("x n p")


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in TEXTE, f"absent de formulaire.md : {quoi} ({fragment})")


def lx(s):
    """« 2x^2 + 7x - 4 » (écriture de la page) → expression sympy."""
    s = s.replace("\\times", "*").replace("{", "(").replace("}", ")").replace("−", "-")
    s = re.sub(r"(\d)\s*([xnp(])", r"\1*\2", s)
    s = re.sub(r"\)\s*\(", ")*(", s)
    s = re.sub(r"([xnp])\s*\(", r"\1*(", s)
    s = s.replace("^", "**")
    return sp.sympify(s, locals={"x": x, "n": n, "p": p})


def meme(a, b, quoi):
    ok(sp.expand(lx(a) - lx(b)) == 0, f"{quoi} : {a} ≠ {b}")


def val(expr, v):
    return lx(expr).subs(x, sp.nsimplify(v))


# ---------------------------------------------------------------- Exercice 1
ok(val("3x - 5", 4) == 7 and val("3(x - 5)", 4) == -3, "Ex1 A et B")
ecrit("&= 12 - 5 = 7", "Ex1 A")
ecrit("&= 3 \\times (-1) = -3", "Ex1 B")
ok(val("2x^2 - 3x + 1", -2) == 15, "Ex1 C")
ecrit("&= 2 \\times 4 + 6 + 1 \\\\\n&= 15", "Ex1 C")
meme("2(x + 3) + 2x", "4x + 6", "Ex1 périmètre")
ecrit("&= 2x + 6 + 2x \\\\\n&= 4x + 6", "Ex1 périmètre")
ok(val("4x + 6", "2.5") == 16 and 2 * (5.5 + 2.5) == 16, "Ex1 P(2,5)")
ok(val("4x + 3", 1) != val("4x + 6", 1), "Ex1 erreur")

# ---------------------------------------------------------------- Exercice 2
meme("5x + 3 - 2x + 7", "3x + 10", "Ex2 D")
ecrit("$D = 3x + 10$", "Ex2 D")
meme("4x^2 + 3x - x^2 - 5x", "3x^2 - 2x", "Ex2 E")
ecrit("$E = 3x^2 - 2x$", "Ex2 E")
meme("3x * 4x", "12x^2", "Ex2 F")
meme("2 * x * 5", "10x", "Ex2 G")
meme("x + x + x", "3x", "Ex2 H")
meme("x * x * x", "x^3", "Ex2 K")
ok(val("3x", 2) == 6 and val("x^3", 2) == 8, "Ex2 x = 2")
ok(val("3x + 2", 2) == 8 and val("5x", 2) == 10, "Ex2 Noé x = 2")
ok(val("3x + 2", 1) == val("5x", 1) == 5, "Ex2 Noé x = 1 (piège)")

# ---------------------------------------------------------------- Exercice 3
meme("3(x + 4)", "3x + 12", "Ex3 aire")
for dep, res, nom in [("5(2x - 3)", "10x - 15", "A"), ("-4(x - 6)", "-4x + 24", "B"), ("x(x + 7)", "x^2 + 7x", "C"),
                      ("2x(3x - 5)", "6x^2 - 10x", "D"), ("7 - (2x - 5)", "-2x + 12", "E"),
                      ("3(x + 2) - 2(x - 4)", "x + 14", "F")]:
    meme(dep, res, f"Ex3 {nom}")
    ecrit(f"&= {res}", f"Ex3 {nom}")
ok(val("3(x + 2) - 2(x - 4)", 1) == 15 == val("x + 14", 1), "Ex3 contrôle F")
ecrit("9 + 6 = 15", "Ex3 contrôle")

# ---------------------------------------------------------------- Exercice 4
for dep, res, nom in [("6x + 18", "6(x + 3)", "G"), ("15x - 10", "5(3x - 2)", "H"), ("x^2 + 4x", "x(x + 4)", "I"),
                      ("7x + 7", "7(x + 1)", "J"), ("12x^2 - 8x", "4x(3x - 2)", "K")]:
    meme(dep, res, f"Ex4 {nom}")
    ecrit(f"= {res}$.", f"Ex4 {nom}")
    # le facteur mis devant est le plus grand possible (pgcd des coefficients et puissance de x)
    ok(sp.factor_terms(lx(dep)) == lx(res) or sp.simplify(sp.factor_terms(lx(dep)) - lx(res)) == 0, f"Ex4 {nom} : facteur commun maximal")
ok(23 * 46 + 23 * 54 == 23 * 100 == 2300, "Ex4 2 300")
ok(round(8.6 * 27 - 8.6 * 17, 9) == 86, "Ex4 86")
ok(43 * 101 == 4343 and 26 * 99 == 2574 and 2600 - 1 == 2599, "Ex4 développer")
for frag in ("&= 2\\,300", "&= 86", "&= 4\\,343", "&= 2\\,574"):
    ecrit(frag, "Ex4 résultats")

# ---------------------------------------------------------------- Exercice 5
meme("(x + 5)(x + 2)", "x^2 + 7x + 10", "Ex5 aire")
ecrit("&= x^2 + 7x + 10", "Ex5")
for dep, mil, res, nom in [("(x + 3)(x - 4)", "x^2 - 4x + 3x - 12", "x^2 - x - 12", "L"),
                           ("(2x - 1)(3x + 5)", "6x^2 + 10x - 3x - 5", "6x^2 + 7x - 5", "M"),
                           ("(4 - x)(2x + 3)", "8x + 12 - 2x^2 - 3x", "-2x^2 + 5x + 12", "N"),
                           ("(x + 6)^2", "x^2 + 6x + 6x + 36", "x^2 + 12x + 36", "P")]:
    meme(dep, mil, f"Ex5 {nom} (ligne des produits)")
    meme(dep, res, f"Ex5 {nom}")
    ecrit(f"&= {mil}", f"Ex5 {nom}")
    ecrit(f"&= {res}", f"Ex5 {nom}")
ok(val("(x + 6)^2", 1) == 49 and val("x^2 + 36", 1) == 37, "Ex5 Inès")
ok(val("(2x - 1)(3x + 5)", 2) == 33 == val("6x^2 + 7x - 5", 2), "Ex5 contrôle M")
ecrit("= 3 \\times 11 = 33", "Ex5 contrôle")
ecrit("= 24 + 14 - 5 = 33", "Ex5 contrôle")
ok(val("6x^2 + 7x - 5", 0) == -5, "Ex5 x = 0")

# ---------------------------------------------------------------- Exercice 6
def prog_a(v):
    etapes = [v]
    etapes.append(etapes[-1] * 4)
    etapes.append(etapes[-1] + 6)
    etapes.append(etapes[-1] / 2)
    etapes.append(etapes[-1] - v)
    return etapes


ok(prog_a(F(5)) == [5, 20, 26, 13, 8] and 5 + 3 == 8, "Ex6 avec 5")
ok(prog_a(F(-2)) == [-2, -8, -2, -1, 1] and -2 + 3 == 1, "Ex6 avec −2")
ecrit("$13 - 5 = 8$", "Ex6")
ecrit("$-1 - (-2) = 1$", "Ex6")
ok(sp.simplify((4 * x + 6) / 2 - x - (x + 3)) == 0, "Ex6 preuve")
ok(prog_a(F(47)) == [47, 188, 194, 97, 50], "Ex6 47")
ecrit("$97 - 47 = 50$", "Ex6 47")
ok([prog_a(F(v))[-1] for v in (-2, 0, 5, 12)] == [1, 3, 8, 15], "Ex6 tableur")
ecrit("$1$, $3$, $8$ et $15$", "Ex6 tableur")
ok(3 * 5 + 3 == 18 and 4 * 5 + 6 / 2 - 5 == 18, "Ex6 formule sans parenthèses")
ecrit("`=(4*A2+6)/2-A2`", "Ex6 formule")

# ---------------------------------------------------------------- Exercice 7
S5 = sum(n + k for k in range(5))
ok(sp.expand(S5 - 5 * (n + 2)) == 0, "Ex7 cinq consécutifs")
ecrit("&= 5n + 10 \\\\\n&= 5(n + 2)", "Ex7 somme")
ok(sum(range(7, 12)) == 45 == 5 * 9 and sum(range(1, 6)) == 15, "Ex7 exemples")
ok(sp.expand((2 * n + 1) + (2 * p + 1) - 2 * (n + p + 1)) == 0, "Ex7 impairs")
ok(9 + 7 == 16 == 2 * (4 + 3 + 1), "Ex7 exemple 9 + 7 (n = 4, p = 3 comme le schéma)")
ok(sp.expand(2 * (x + 5) - 2 * x) == 10, "Ex7 Q3")
meme("(x + 1)(x + 2)", "x^2 + 3x + 2", "Ex7 Q4")
ok(val("(x + 1)(x + 2)", 1) == 6 and val("x^2 + 2", 1) == 3, "Ex7 Q4 contre-exemple")
ok(val("(x + 1)(x + 2)", 0) == val("x^2 + 2", 0) == 2, "Ex7 Q4 piège x = 0")
ok(F(1, 2) ** 2 == F(1, 4) < F(1, 2), "Ex7 Q5")

# ---------------------------------------------------------------- Exercice 8 (et son schéma)
spec = importlib.util.spec_from_file_location("figures_4e", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
X8, AV, AH = sp.nsimplify(FIG.X8), sp.nsimplify(FIG.AV), sp.nsimplify(FIG.AH)
ok(0 < AV and AV + 1 < X8 and 0 < AH and AH + 1 < X8, "Ex8 : allées dans le jardin")
union = X8 * 1 + X8 * 1 - 1 * 1
ok(union == 2 * X8 - 1, "Ex8 aire des allées sur le schéma")
c = X8 - 1
morceaux = [AV * AH, (c - AV) * AH, AV * (c - AH), (c - AV) * (c - AH)]
ok(sum(morceaux) == c ** 2 == X8 ** 2 - union, "Ex8 parties fleuries = carré de côté x − 1")
meme("x^2 - (2x - 1)", "x^2 - 2x + 1", "Ex8 aire fleurie")
meme("(x - 1)(x - 1)", "x^2 - 2x + 1", "Ex8 carré")
ecrit("&= x^2 - x - x + 1", "Ex8 développement")
ok(val("2x - 1", 9) == 17 and val("x^2 - 2x + 1", 9) == 64 == 8 ** 2 and 17 + 64 == 81, "Ex8 x = 9")
ok(sp.solve(sp.Eq(2 * x - 1, 25), x) == [13], "Ex8 x = 13")
ecrit("donc $x = 13$", "Ex8")

# ---------------------------------------------------------------- Schémas
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
cinq = FIG.cinq_consecutifs()
ok(cinq.count("\\filldraw") == 2 * (5 * FIG.N7 + 10), f"Ex7 schéma : {cinq.count(chr(92) + 'filldraw')} cases au lieu de {2 * (5 * FIG.N7 + 10)}")
imp = FIG.deux_impairs()
ok(imp.count(f"circle ({FIG.R7})") == (2 * 4 + 1) + (2 * 3 + 1) + 2 * (4 + 3 + 1), "Ex7 schéma des points")
deux = FIG.double_aire(True)
for txt in ("$x \\times x = x^2$", "$5x$", "$x \\times 2 = 2x$", "$10$"):
    ok(txt in deux, f"Ex5 schéma : {txt}")
ok(abs(FIG.L1 / FIG.W1 - (3.6 + 3) / 3.6) < 1e-9, "Ex1 schéma : proportions")
ok("$3 \\times x = 3x$" in FIG.simple_corrige() and "$3 \\times 4 = 12$" in FIG.simple_corrige(), "Ex3 schéma")
ok("$6x$" in FIG.factoriser_corrige() and "$18$" in FIG.factoriser_corrige(), "Ex4 schéma")
prog = FIG.programme_expressions()
for e in ("$4x + 6$", "$(4x + 6) \\div 2 = 2x + 3$", "$2x + 3 - x = x + 3$"):
    ok(e in prog, f"Ex6 schéma : {e}")
tab = FIG.tableur()
ok(all(f"${v}$" in tab for v in ("-2", "0", "5", "12")), "Ex6 tableur : nombres de la colonne A")

# ---------------------------------------------------------------- Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
    ok(f'"{f["nom"]}":' in src, f"figure absente de figures.py : {f['nom']}")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit en 4e")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 8, "8 exercices")
ok(re.search(r"## Exercice 8 :.*\n\n\*[^*]*· Synthèse ·", CORPS) is not None, "le dernier exercice doit être une « Synthèse »")
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
faq = " ".join(r for _, r in INFO["faq"])
for dep, res in [("5x + 3 − 2x + 7", "3x + 10"), ("5(2x − 3)", "10x − 15"), ("−4(x − 6)", "−4x + 24"),
                 ("(x + 5)(x + 2)", "x² + 7x + 10"), ("(x + 6)²", "x² + 12x + 36"), ("6x + 18", "6(x + 3)"),
                 ("x² + 4x", "x(x + 4)"), ("7x + 7", "7(x + 1)")]:
    ok(f"{dep} = " in faq and res in faq, f"FAQ : {dep}")
    ok(sp.expand(lx(dep.replace("²", "^2")) - lx(res.replace("²", "^2"))) == 0, f"FAQ faux : {dep} = {res}")

# ---------------------------------------------------------------- L'outil en mode 4e, comparé à sympy
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const D = bac.window.OTDevelopper
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const fr = (c) => c[0].toString() + '/' + c[1].toString()
const out = cas.map(([a, b]) => {
  const r = D.construire(a, b, '4e')
  if (r.erreur) return { erreur: r.erreur }
  const lignes = r.devTxt.lignes.map((l) => { const x = D.lire(l); return x.erreur ? 'ERREUR ' + l : x.p.map(fr) })
  return { p: r.lu.p.map(fr), lignes, details: r.devTxt.details.join(' | '), html: D.resultatHtml(r),
           final: D.polyTxt(r.lu.p, r.devTxt.L, false),
           verdict: r.reponse ? { egal: r.reponse.egal, forme: r.reponse.forme, indice: r.reponse.indice || '' } : null }
})
process.stdout.write(JSON.stringify({ out, exemples: D.exemples('4e') }))
"""


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(FRONT / "scripts" / "ressources" / "outils" / "developper-reduire.js")],
                       input=json.dumps(cas, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def coefs(expr):
    po = sp.Poly(sp.expand(expr), x)
    c = [F(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in reversed(po.all_coeffs())]
    while c and c[-1] == 0:
        c.pop()
    return [f"{q.numerator}/{q.denominator}" for q in c]


def ecriture(v):
    if v.denominator == 1:
        return str(v.numerator)
    if v.denominator in (2, 4, 5, 10):
        return str(float(v)).replace(".", ",")
    return f"({v.numerator}/{v.denominator})"


rnd = random.Random(20261208)
VALEURS = [F(k) for k in range(-9, 10)] + [F(1, 2), F(-3, 2), F(5, 2)]


def binome():
    a = rnd.choice([v for v in VALEURS if v != 0])
    b = rnd.choice([v for v in VALEURS if v != 0])
    if rnd.random() < 0.25:
        txt = f"{ecriture(b)} {'+' if a > 0 else '−'} {ecriture(abs(a)) if abs(a) != 1 else ''}x"
        return a * x + b, f"({txt})"
    coef = "" if a == 1 else "−" if a == -1 else ecriture(a)
    return a * x + b, f"({coef}x {'+' if b > 0 else '−'} {ecriture(abs(b))})"


def terme():
    k = rnd.choice([v for v in VALEURS if v != 0])
    kt = "" if k == 1 else "−" if k == -1 else ecriture(k)
    choix = rnd.random()
    if choix < 0.3:
        e1, t1 = binome()
        return k * e1, f"{kt}{t1}"
    if choix < 0.6:
        e1, t1 = binome()
        e2, t2 = binome()
        return e1 * e2, f"{t1}{t2}"
    if choix < 0.8:
        e1, t1 = binome()
        return e1 ** 2, f"{t1}²"
    deg = rnd.choice([0, 1, 2])
    return k * x ** deg, (ecriture(k) if deg == 0 else f"{kt}x{'²' if deg == 2 else ''}")


def expression():
    total, txt = 0, ""
    for i in range(rnd.randint(1, 3)):
        e1, t1 = terme()
        signe = rnd.choice([1, -1])
        if i == 0:
            total, txt = signe * e1, ("−" if signe < 0 else "") + t1
        else:
            total += signe * e1
            txt += (" − " if signe < 0 else " + ") + t1
    return total, txt


cas, attendus = [], []
for _ in range(3000):
    e1, t1 = expression()
    cas.append([t1, ""])
    attendus.append(e1)
for _ in range(500):
    e1, t1 = binome()
    e2, t2 = binome()
    cas.append([f"{t1}{t2}", t1 + t2])
    attendus.append(("egal", e1 * e2))
    faux = sp.expand(e1 * e2) + rnd.choice([1, -1, x, -x])
    cas.append([f"{t1}{t2}", str(faux).replace("**", "^").replace("*", "")])
    attendus.append(("faux", e1 * e2))

res = outil(cas)
for (saisie, rep), att, r in zip(cas, attendus, res["out"]):
    if "erreur" in r:
        ok(False, f"outil : erreur sur {saisie} ({r['erreur']})")
        continue
    cible = att[1] if isinstance(att, tuple) else att
    ok(r["p"] == coefs(cible), f"outil : {saisie} → {r['final']}")
    for lg in r["lignes"]:
        ok(lg == r["p"], f"outil : ligne intermédiaire fausse pour {saisie} ({lg})")
    ok("identité" not in r["details"] and "identité" not in r["html"], f"outil 4e : identité remarquable affichée pour {saisie}")
    if isinstance(att, tuple):
        ok(r["verdict"] is not None and r["verdict"]["egal"] == (att[0] == "egal"), f"outil : verdict faux pour {saisie} | {rep}")

# exemples de l'outil (4e) : ni expression ni réponse de la page, résultats attendus
ex4 = res["exemples"]
attendu_ex = {"(x + 5)(x − 3)": "x² + 2x − 15", "4(2x − 3) − 3(x − 5)": "5x + 3", "9 − (4x − 7)": "−4x + 16",
              "(2x + 3)²": "4x² + 12x + 9", "18x² − 12x": "18x² − 12x", "(x + 4)²": "x² + 8x + 16"}
r_ex = outil([[e, r] for _, e, r in ex4])["out"]
for (lib, e, rep), r in zip(ex4, r_ex):
    ok(r.get("final") == attendu_ex.get(e), f"exemple « {lib} » : {e} → {r.get('final')}")
    ok(e not in CORPS, f"exemple « {lib} » déjà dans les exercices : {e}")
ok(r_ex[4]["verdict"] == {"egal": True, "forme": "factorisee", "indice": ""}, "exemple : factorisation reconnue")
ok(r_ex[5]["verdict"]["egal"] is False and "quatre produits" in r_ex[5]["verdict"]["indice"], "exemple : indice de 4e pour (x + 4)²")
ok("(2x + 3) × (2x + 3)" in r_ex[3]["details"], "exemple : carré développé comme un produit")
# expressions de la page, telles que la correction les écrit
page = [("5(2x − 3)", "10x − 15"), ("−4(x − 6)", "−4x + 24"), ("2x(3x − 5)", "6x² − 10x"), ("7 − (2x − 5)", "−2x + 12"),
        ("3(x + 2) − 2(x − 4)", "x + 14"), ("(x + 3)(x − 4)", "x² − x − 12"), ("(2x − 1)(3x + 5)", "6x² + 7x − 5"),
        ("(4 − x)(2x + 3)", "−2x² + 5x + 12"), ("(x + 6)²", "x² + 12x + 36"), ("(x − 1)(x − 1)", "x² − 2x + 1")]
for (a, attendu), r in zip(page, outil([[a, ""] for a, _ in page])["out"]):
    ok(r.get("final") == attendu, f"outil : {a} affiche {r.get('final')} au lieu de {attendu}")
# le rendu de l'outil dans la page (HTML de départ) est bien celui de la 4e
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'developper-reduire-4e'" in mjs and "niveau: '4e'" in mjs, "outil 4e déclaré dans outils.mjs")

print(f"{controles} contrôles, {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
