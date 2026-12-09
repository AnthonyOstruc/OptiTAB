# -*- coding: utf-8 -*-
"""Vérification des calculs de la page « Exercices corrigés de calcul littéral (3e) ».

    python -X utf8 contenu/exercices-corriges/calcul-litteral-3e/verifier.py

1. Recalcule avec sympy chaque développement, factorisation et équation de
   l'énoncé et du corrigé, et contrôle que le résultat est bien écrit dans
   formulaire.md.
2. Compare l'outil « Développer, réduire et vérifier »
   (scripts/ressources/outils/developper-reduire.js, exécuté par Node) à sympy
   sur des milliers d'expressions tirées au hasard : forme réduite exacte, et
   CHAQUE ligne intermédiaire affichée doit rester égale à l'expression.
"""
import json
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
x, n = sp.symbols("x n")


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in TEXTE, f"absent de formulaire.md : {quoi} ({fragment})")


def lx(s):
    """« 2x^2 + 7x - 4 » (écriture de la page) → expression sympy."""
    s = s.replace("\\times", "*").replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d)\s*([xn(])", r"\1*\2", s)
    s = re.sub(r"\)\s*\(", ")*(", s)
    s = re.sub(r"([xn])\s*\(", r"\1*(", s)
    s = s.replace("^", "**")
    return sp.sympify(s, locals={"x": x, "n": n})


def developpe(depart, resultat, quoi):
    """depart (sympy) = resultat (chaîne de la page), et resultat écrit dans la page."""
    ok(sp.expand(lx(depart) - lx(resultat)) == 0, f"{quoi} : {depart} ≠ {resultat}")
    ecrit(resultat, quoi)


def factorise(depart, resultat, quoi):
    ok(sp.expand(lx(depart) - lx(resultat)) == 0, f"{quoi} : {depart} ≠ {resultat}")
    ecrit(resultat, quoi)


def solutions(equation, attendues, quoi):
    g, d = equation.split("=")
    s = sp.solve(sp.Eq(lx(g), lx(d)), x)
    ok(sorted(s) == sorted(sp.nsimplify(a) for a in attendues), f"{quoi} : solutions {s} ≠ {attendues}")


# ---------- Exercice 1 ----------
developpe("(x + 5)**2", "x^2 + 10x + 25", "ex1 J")
developpe("(3*x - 2)**2", "9x^2 - 12x + 4", "ex1 K")
developpe("(2*x + 7)*(2*x - 7)", "4x^2 - 49", "ex1 L")
developpe("(x - 4)**2", "x^2 - 8x + 16", "ex1 M identité")
developpe("(x - 4)**2 - (x + 1)*(x - 1)", "-8x + 17", "ex1 M")
ok(101**2 == 10201 and 99**2 == 9801 and 49 * 51 == 2499, "ex1 calcul mental")
for t in ("10\\,201", "9\\,801", "2\\,499", "10\\,001"):
    ecrit(t, "ex1 calcul mental")

# ---------- Exercice 2 ----------
factorise("6*x + 15", "3(2x + 5)", "ex2 N")
factorise("x**2 - 7*x", "x(x - 7)", "ex2 P")
factorise("10*x**2 + 4*x", "2x(5x + 2)", "ex2 Q")
factorise("(x + 2)*(3*x - 1) + (x + 2)*(x + 6)", "(x + 2)(4x + 5)", "ex2 R")
factorise("(2*x - 3)**2 - (2*x - 3)*(x + 1)", "(2x - 3)(x - 4)", "ex2 S")
factorise("x**2 - 49", "(x - 7)(x + 7)", "ex2 T")
factorise("9*x**2 - 25", "(3x - 5)(3x + 5)", "ex2 U")
factorise("(x + 1)**2 - 16", "(x - 3)(x + 5)", "ex2 V")
developpe("(2*x - 3)**2 - (2*x - 3)*(x + 1)", "2x^2 - 11x + 12", "ex2 vérification S")
ok(sp.factor(lx("2x^2 - 11x + 12")) == sp.factor((2 * x - 3) * (x - 4)), "ex2 S factorisation complète")
ok(sp.factor(10 * x**2 + 4 * x) == 2 * x * (5 * x + 2), "ex2 Q plus grand facteur commun")

# ---------- Exercice 3 ----------
solutions("(x - 3)(2x + 5) = 0", [3, "-5/2"], "ex3 1")
ecrit("-2{,}5", "ex3 1")
solutions("x(4x - 1) = 0", [0, "1/4"], "ex3 2")
ecrit("0{,}25", "ex3 2")
solutions("x^2 - 36 = 0", [6, -6], "ex3 3")
solutions("(2x + 1)^2 - 9 = 0", [1, -2], "ex3 4")
factorise("(2*x + 1)**2 - 9", "(2x - 2)(2x + 4)", "ex3 4 factorisation")
developpe("(2*x + 1)**2 - 9", "4x^2 + 4x - 8", "ex3 4 erreur fréquente (forme développée)")
solutions("3x^2 = 5x", [0, "5/3"], "ex3 5")
# courbe : extremum et valeurs aux bords du dessin
f6 = (x - 3) * (2 * x + 5)
ok(f6.subs(x, sp.Rational(1, 4)) == sp.Rational(-121, 8) and -16.5 < -121 / 8, "ex3 figure : minimum dans le cadre")
ok(max(f6.subs(x, -3.5), f6.subs(x, 4)) < 14.5, "ex3 figure : bords dans le cadre")

# ---------- Exercice 4 ----------
def programme(v):
    return (v + 4) * v + 4


ok(programme(3) == 25 and programme(-5) == 9, "ex4 programme 3 et −5")
ok(sp.expand(programme(x) - (x + 2) ** 2) == 0, "ex4 démonstration")
ecrit("x(x + 4) + 4 = x^2 + 4x + 4", "ex4 démonstration")
ok(sp.solve(sp.Eq(programme(x), 0), x) == [-2], "ex4 obtenir 0")
ok(sorted(sp.solve(sp.Eq(programme(x), 49), x)) == [-9, 5], "ex4 obtenir 49")
factorise("(x + 2)**2 - 49", "(x - 5)(x + 9)", "ex4 factorisation")
ok(programme(5) == 49 and programme(-9) == 49, "ex4 vérifications")
ok(7 * 7 + 4 == 53, "ex4 erreur fréquente 53")
# formules du tableur : =(A2+4)*A2+4 et =(A2+2)^2 ; l'erreur =A2+4*A2+4 donne 5x + 4
for v in (-5, -2, 0, 3, 7, 11):
    ok((v + 4) * v + 4 == (v + 2) ** 2, f"ex4 tableur v = {v}")
ok(sp.expand(x + 4 * x + 4) == 5 * x + 4, "ex4 erreur du tableur")
for t in ("=(A2+4)*A2+4", "=(A2+2)^2", "=A2+4*A2+4"):
    ecrit(t, "ex4 tableur")

# ---------- FAQ ----------
for depart, res in [("(2*x - 1)*(x + 4)", "2x² + 7x − 4"), ("(x + 5)**2", "x² + 10x + 25"),
                    ("(3*x - 2)**2", "9x² − 12x + 4"), ("(2*x + 7)*(2*x - 7)", "4x² − 49")]:
    ecrit(res, "FAQ")
    ok(sp.expand(sp.sympify(depart, locals={"x": x}) - lx(res.replace("²", "^2").replace("−", "-"))) == 0, f"FAQ {res}")

# ---------- L'outil, comparé à sympy ----------
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const D = bac.window.OTDevelopper
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const fr = (c) => c[0].toString() + '/' + c[1].toString()
const out = cas.map(([a, b]) => {
  const r = D.construire(a, b)
  if (r.erreur) return { erreur: r.erreur }
  const p = r.lu.p.map(fr)
  // chaque ligne affichée (version texte), relue par l'outil, doit donner le même polynôme
  const lignes = r.devTxt.lignes.map((l) => { const x = D.lire(l); return x.erreur ? 'ERREUR ' + l : x.p.map(fr) })
  return { p, lignes, final: D.polyTxt(r.lu.p, r.devTxt.L, false), verdict: r.reponse ? { egal: r.reponse.egal, forme: r.reponse.forme } : null }
})
process.stdout.write(JSON.stringify(out))
"""


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(FRONT / "scripts" / "ressources" / "outils" / "developper-reduire.js")],
                       input=json.dumps(cas, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def coefs(expr):
    p = sp.Poly(sp.expand(expr), x)
    c = [F(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in reversed(p.all_coeffs())]
    while c and c[-1] == 0:
        c.pop()
    return [f"{q.numerator}/{q.denominator}" for q in c]


def ecriture(v):
    """Coefficient pour la saisie : entier, décimal à virgule ou fraction."""
    if v.denominator == 1:
        return str(v.numerator)
    if v.denominator in (2, 4, 5, 10):
        return str(float(v)).replace(".", ",")
    return f"({v.numerator}/{v.denominator})"


rnd = random.Random(20261207)
VALEURS = [F(k) for k in range(-9, 10)] + [F(1, 2), F(-3, 2), F(5, 2), F(1, 3), F(-2, 3)]


def binome():
    a = rnd.choice([v for v in VALEURS if v != 0])
    b = rnd.choice([v for v in VALEURS if v != 0])
    if rnd.random() < 0.25:
        a, b = b, a                                   # (3 − x), (5 + 2x)
        txt = f"{ecriture(a)} {'+' if b > 0 else '−'} {ecriture(abs(b)) if abs(b) != 1 else ''}x"
        return a + b * x, f"({txt})"
    coef = "" if a == 1 else "−" if a == -1 else ecriture(a)
    return a * x + b, f"({coef}x {'+' if b > 0 else '−'} {ecriture(abs(b))})"


def terme():
    k = rnd.choice([v for v in VALEURS if v != 0][:19])
    kt = "" if k == 1 else ecriture(k)
    choix = rnd.random()
    if choix < 0.25:
        e1, t1 = binome()
        return k * e1, f"{kt}{t1}"
    if choix < 0.55:
        e1, t1 = binome()
        e2, t2 = binome()
        return e1 * e2, f"{t1}{t2}"
    if choix < 0.75:
        e1, t1 = binome()
        return e1**2, f"{t1}²"
    if choix < 0.85:
        e1, t1 = binome()
        e2, t2 = binome()
        return k * e1 * e2, f"{kt}{t1}{t2}"
    deg = rnd.choice([0, 1, 2])
    return k * x**deg, (ecriture(k) if deg == 0 else f"{'' if k == 1 else '−' if k == -1 else ecriture(k)}x{'²' if deg == 2 else ''}")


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
# réponses : la bonne forme développée, une forme factorisée, une réponse fausse
for _ in range(600):
    e1, t1 = binome()
    e2, t2 = binome()
    juste = sp.expand(e1 * e2)
    dev = " + ".join(f"({c})*x^{k}" for k, c in enumerate(sp.Poly(juste, x).all_coeffs()[::-1]))
    cas.append([f"{t1}{t2}", t1 + t2])
    attendus.append(("egal", e1 * e2))
    faux = juste + rnd.choice([1, -1, x, -x])
    cas.append([f"{t1}{t2}", str(faux).replace("**", "^").replace("*", "")])
    attendus.append(("faux", e1 * e2))

res = outil(cas)
for (saisie, rep), att, r in zip(cas, attendus, res):
    if "erreur" in r:
        ok(False, f"outil : erreur sur {saisie} ({r['erreur']})")
        continue
    cible = att[1] if isinstance(att, tuple) else att
    ok(r["p"] == coefs(cible), f"outil : {saisie} → {r['final']}")
    for lg in r["lignes"]:
        ok(lg == r["p"], f"outil : ligne intermédiaire fausse pour {saisie} ({lg})")
    if isinstance(att, tuple):
        ok(r["verdict"] is not None and r["verdict"]["egal"] == (att[0] == "egal"), f"outil : verdict faux pour {saisie} | {rep}")

# exemples de l'outil et expressions de la page : forme finale écrite comme dans la correction
page = [("(2x − 1)(x + 4)", "2x² + 7x − 4"), ("2(x + 4) − 5(x − 1)", "−3x + 13"),
        ("(x + 2)(x − 6) − (x − 3)(x + 1)", "−2x − 9"), ("(3x − 2)²", "9x² − 12x + 4"),
        ("x² − 49", "x² − 49"), ("(x + 5)²", "x² + 10x + 25"), ("7x − (2x − 9)", "5x + 9"),
        ("(3 − x)(2x + 1)", "−2x² + 5x + 3"), ("(x − 4)² − (x + 1)(x − 1)", "−8x + 17"),
        ("(2x − 3)² − (2x − 3)(x + 1)", "2x² − 11x + 12")]
for (a, attendu), r in zip(page, outil([[a, ""] for a, _ in page])):
    ok(r.get("final") == attendu, f"outil : {a} affiche {r.get('final')} au lieu de {attendu}")
verdicts = outil([["x² − 49", "(x − 7)(x + 7)"], ["(x + 5)²", "x² + 25"], ["(2x − 1)(x + 4)", "2x² + 8x − x − 4"],
                  ["(2x − 1)(x + 4)", "2x² + 7x − 4"], ["x + y", ""], ["2x + 1 = 3", ""]])
ok(verdicts[0]["verdict"] == {"egal": True, "forme": "factorisee"}, "outil : factorisation reconnue")
ok(verdicts[1]["verdict"]["egal"] is False, "outil : erreur (x + 5)² = x² + 25 repérée")
ok(verdicts[2]["verdict"] == {"egal": True, "forme": "a-reduire"}, "outil : réponse non réduite repérée")
ok(verdicts[3]["verdict"] == {"egal": True, "forme": "reduite"}, "outil : réponse juste")
ok("erreur" in verdicts[4] and "erreur" in verdicts[5], "outil : saisies refusées")

EXAMEN = "Type brevet"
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
for x_ in erreurs[:40]:
    print(" ✗", x_)
sys.exit(1 if erreurs else 0)
