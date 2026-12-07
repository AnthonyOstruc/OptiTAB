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
A1 = x * (x + 4) - 4
ok(sp.expand(A1 - (x**2 + 4 * x - 4)) == 0, "ex1 aire")
ecrit(r"\mathcal{A} = x^2 + 4x - 4", "ex1 aire")
P1 = (x + 4) + (x - 2) + 2 + 2 + (x + 2) + x
ok(sp.expand(P1 - (4 * x + 8)) == 0, "ex1 périmètre (six côtés)")
ok(sp.expand(2 * (x + 4) + 2 * x - P1) == 0, "ex1 même périmètre que le rectangle")
ecrit("P = 4x + 8", "ex1 périmètre")
ok(A1.subs(x, 5) == 41 and P1.subs(x, 5) == 28, "ex1 x = 5")
ok(9 * 5 - 4 == 41, "ex1 contrôle 45 − 4")
ecrit(r"\mathcal{A} = 41", "ex1 aire 41")
ecrit("$P = 28$", "ex1 périmètre 28")
ok(sp.solve(sp.Eq(P1, 50), x) == [sp.Rational(21, 2)], "ex1 P = 50")
ecrit("x &= 10{,}5", "ex1 x = 10,5")

# ---------- Exercice 2 ----------
developpe("4*(3*x - 2)", "12x - 8", "ex2 A")
developpe("-3*(2*x - 5)", "-6x + 15", "ex2 B")
developpe("x*(2*x + 7)", "2x^2 + 7x", "ex2 C")
developpe("7*x - (2*x - 9)", "5x + 9", "ex2 D")
developpe("2*(x + 4) - 5*(x - 1)", "-3x + 13", "ex2 E")
E2 = 2 * (x + 4) - 5 * (x - 1)
ok(E2.subs(x, -2) == 19 and (-3 * x + 13).subs(x, -2) == 19, "ex2 contrôle x = −2")
ecrit("4 + 15 = 19", "ex2 contrôle")
ecrit("6 + 13 = 19", "ex2 contrôle")

# ---------- Exercice 3 ----------
developpe("(x + 3)*(x + 5)", "x^2 + 8x + 15", "ex3 F")
developpe("(2*x - 1)*(x + 4)", "2x^2 + 7x - 4", "ex3 G")
developpe("(3 - x)*(2*x + 1)", "-2x^2 + 5x + 3", "ex3 H")
developpe("(x + 2)*(x - 6)", "x^2 - 4x - 12", "ex3 I premier produit")
developpe("(x - 3)*(x + 1)", "x^2 - 2x - 3", "ex3 I second produit")
developpe("(x + 2)*(x - 6) - (x - 3)*(x + 1)", "-2x - 9", "ex3 I")
ok(sp.expand((x**2 - 4 * x - 12) - x**2 - 2 * x - 3) == -6 * x - 15, "ex3 erreur fréquente −6x − 15")
ecrit("-6x - 15", "ex3 erreur fréquente")

# ---------- Exercice 4 ----------
developpe("(x + 5)**2", "x^2 + 10x + 25", "ex4 J")
developpe("(3*x - 2)**2", "9x^2 - 12x + 4", "ex4 K")
developpe("(2*x + 7)*(2*x - 7)", "4x^2 - 49", "ex4 L")
developpe("(x - 4)**2", "x^2 - 8x + 16", "ex4 M identité")
developpe("(x - 4)**2 - (x + 1)*(x - 1)", "-8x + 17", "ex4 M")
ok(101**2 == 10201 and 99**2 == 9801 and 49 * 51 == 2499, "ex4 calcul mental")
for t in ("10\\,201", "9\\,801", "2\\,499", "10\\,001"):
    ecrit(t, "ex4 calcul mental")

# ---------- Exercice 5 ----------
factorise("6*x + 15", "3(2x + 5)", "ex5 N")
factorise("x**2 - 7*x", "x(x - 7)", "ex5 P")
factorise("10*x**2 + 4*x", "2x(5x + 2)", "ex5 Q")
factorise("(x + 2)*(3*x - 1) + (x + 2)*(x + 6)", "(x + 2)(4x + 5)", "ex5 R")
factorise("(2*x - 3)**2 - (2*x - 3)*(x + 1)", "(2x - 3)(x - 4)", "ex5 S")
factorise("x**2 - 49", "(x - 7)(x + 7)", "ex5 T")
factorise("9*x**2 - 25", "(3x - 5)(3x + 5)", "ex5 U")
factorise("(x + 1)**2 - 16", "(x - 3)(x + 5)", "ex5 V")
developpe("(2*x - 3)**2 - (2*x - 3)*(x + 1)", "2x^2 - 11x + 12", "ex5 vérification S")
ok(sp.factor(lx("2x^2 - 11x + 12")) == sp.factor((2 * x - 3) * (x - 4)), "ex5 S factorisation complète")
ok(sp.factor(10 * x**2 + 4 * x) == 2 * x * (5 * x + 2), "ex5 Q plus grand facteur commun")

# ---------- Exercice 6 ----------
solutions("(x - 3)(2x + 5) = 0", [3, "-5/2"], "ex6 1")
ecrit("-2{,}5", "ex6 1")
solutions("x(4x - 1) = 0", [0, "1/4"], "ex6 2")
ecrit("0{,}25", "ex6 2")
solutions("x^2 - 36 = 0", [6, -6], "ex6 3")
solutions("(2x + 1)^2 - 9 = 0", [1, -2], "ex6 4")
factorise("(2*x + 1)**2 - 9", "(2x - 2)(2x + 4)", "ex6 4 factorisation")
developpe("(2*x + 1)**2 - 9", "4x^2 + 4x - 8", "ex6 4 erreur fréquente (forme développée)")
solutions("3x^2 = 5x", [0, "5/3"], "ex6 5")
# courbe : extremum et valeurs aux bords du dessin
f6 = (x - 3) * (2 * x + 5)
ok(f6.subs(x, sp.Rational(1, 4)) == sp.Rational(-121, 8) and -16.5 < -121 / 8, "ex6 figure : minimum dans le cadre")
ok(max(f6.subs(x, -3.5), f6.subs(x, 4)) < 14.5, "ex6 figure : bords dans le cadre")

# ---------- Exercice 7 ----------
def programme(v):
    return (v + 4) * v + 4


ok(programme(3) == 25 and programme(-5) == 9, "ex7 programme 3 et −5")
ok(sp.expand(programme(x) - (x + 2) ** 2) == 0, "ex7 démonstration")
ecrit("x(x + 4) + 4 = x^2 + 4x + 4", "ex7 démonstration")
ok(sp.solve(sp.Eq(programme(x), 0), x) == [-2], "ex7 obtenir 0")
ok(sorted(sp.solve(sp.Eq(programme(x), 49), x)) == [-9, 5], "ex7 obtenir 49")
factorise("(x + 2)**2 - 49", "(x - 5)(x + 9)", "ex7 factorisation")
ok(programme(5) == 49 and programme(-9) == 49, "ex7 vérifications")
ok(7 * 7 + 4 == 53, "ex7 erreur fréquente 53")
# formules du tableur : =(A2+4)*A2+4 et =(A2+2)^2 ; l'erreur =A2+4*A2+4 donne 5x + 4
for v in (-5, -2, 0, 3, 7, 11):
    ok((v + 4) * v + 4 == (v + 2) ** 2, f"ex7 tableur v = {v}")
ok(sp.expand(x + 4 * x + 4) == 5 * x + 4, "ex7 erreur du tableur")
for t in ("=(A2+4)*A2+4", "=(A2+2)^2", "=A2+4*A2+4"):
    ecrit(t, "ex7 tableur")

# ---------- Exercice 8 ----------
ok(sp.expand(n + (n + 1) + (n + 2) - 3 * (n + 1)) == 0, "ex8 trois consécutifs")
ok(7 + 8 + 9 == 24 == 3 * 8, "ex8 exemple 24")
ok(8**2 - 7**2 == 15 == 7 + 8 and 13**2 - 12**2 == 25 == 12 + 13, "ex8 exemples carrés")
ok(sp.expand((n + 1) ** 2 - n**2 - (n + (n + 1))) == 0, "ex8 différence des carrés")
ok(sp.expand((2 * n - 1) * (2 * n + 1) + 1 - (2 * n) ** 2) == 0, "ex8 impairs consécutifs")
ok(7 * 9 + 1 == 64 == 8**2, "ex8 exemple 64")
ok((1 + 3) ** 2 == 16 and 1**2 + 9 == 10, "ex8 contre-exemple")
ok(sp.solve(sp.Eq((x + 3) ** 2, x**2 + 9), x) == [0], "ex8 égalité seulement pour x = 0")
# figure : la bande en L de l'exercice 8 compte n + (n + 1) cases (n = 7)
ok(8 * 8 - 7 * 7 == 15, "ex8 figure L")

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

print(f"{controles} contrôles, {len(erreurs)} erreur(s)")
for x_ in erreurs[:40]:
    print(" ✗", x_)
sys.exit(1 if erreurs else 0)
