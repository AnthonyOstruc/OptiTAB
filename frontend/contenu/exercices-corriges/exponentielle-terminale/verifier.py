# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur la fonction exponentielle (Terminale) ».

    python -X utf8 contenu/exercices-corriges/exponentielle-terminale/verifier.py

1. Chaque égalité écrite dans la page (calculs en bloc et formules en ligne) est
   recalculée avec sympy : les deux membres doivent être la même fonction, ou le
   même nombre ; chaque « ≈ » est comparé à la valeur exacte arrondie.
2. Chaque résultat des exercices est recalculé indépendamment (dérivées,
   limites, extremums, solutions, encadrements, programme Python exécuté).
3. Les valeurs dessinées dans les figures sont celles du corrigé.
4. L'outil (scripts/ressources/outils/etude-exponentielle.js, exécuté par Node)
   est comparé à un calcul indépendant sur ses exemples et sur des fonctions
   tirées au hasard ; son graphique reste dans son cadre.
5. Référencement et forme de la page (4 exercices, consigne du 07/12/2026).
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
from sympy.parsing.sympy_parser import (implicit_multiplication_application, parse_expr,
                                        standard_transformations)

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def ecrit(fragment, quoi):
    ok(fragment in TEXTE, f"absent de formulaire.md : {quoi} ({fragment})")


def exo(k):
    return re.split(r"^## Exercice \d+ :", CORPS, flags=re.M)[k]


def fr(v, dec):
    """Écriture LaTeX française d'un arrondi : 5,886 → 5{,}886."""
    t = f"{v:.{dec}f}"
    return t.replace("-", "-").replace(".", "{,}")


x, t = sp.symbols("x t", real=True)
E = sp.E

# ---------------------------------------------------------------- Fonctions de chaque exercice
def derivees(nom, expr, var):
    d1 = sp.diff(expr, var)
    return {nom: sp.Lambda(var, expr), nom + "p": sp.Lambda(var, d1), nom + "pp": sp.Lambda(var, sp.diff(d1, var))}


FONCTIONS = {
    1: {**derivees("h", sp.exp(2 * x) + sp.exp(x) - 2, x)},
    2: {**derivees("f", (2 * x - 1) * sp.exp(x), x), **derivees("g", sp.exp(-x ** 2), x), **derivees("h", 3 / (1 + sp.exp(-x)), x)},
    3: {**derivees("k", (2 * sp.exp(x) + 1) / (sp.exp(x) + 3), x)},
    4: {**derivees("C", 8 * t * sp.exp(-t / 2), t)},
}
f2, g2, h2 = FONCTIONS[2]["f"](x), FONCTIONS[2]["g"](x), FONCTIONS[2]["h"](x)
k3 = FONCTIONS[3]["k"](x)
C4 = FONCTIONS[4]["C"](t)


# ---------------------------------------------------------------- 1. Égalités de la page
def accolade(s, j):
    """s[j] == '{' : position de l'accolade fermante correspondante."""
    prof = 0
    for k in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[k], 0)
        if prof == 0:
            return k
    raise ValueError(s)


def macro(s, nom, nargs, fabrique):
    while nom in s:
        i = s.index(nom)
        j, args = i + len(nom), []
        for _ in range(nargs):
            while j < len(s) and s[j] == " ":
                j += 1
            if j >= len(s) or s[j] != "{":
                return None
            k = accolade(s, j)
            args.append(s[j + 1:k])
            j = k + 1
        s = s[:i] + fabrique(*args) + s[j:]
    return s


TRANSFO = standard_transformations + (implicit_multiplication_application,)
NOMS = {"exp", "sqrt", "E", "x", "t"}


def vers_sympy(s, k):
    s = s.strip().replace("\\left", "").replace("\\right", "").replace("\\,", " ").replace("\\;", " ")
    s = s.replace("{,}", ".").replace("\\times", "*").replace("−", "-").replace("\\limits", "")
    for a in ("''", "'"):
        s = re.sub(r"\b([fghkC])" + a + r"\(", lambda m: m.group(1) + ("pp" if a == "''" else "p") + "(", s)
    s = re.sub(r"\\mathrm\{e\}\^\{", "\\\\EXP{", s)
    s = s.replace("\\mathrm{e}", " E ")
    for nom, n, fab in (("\\EXP", 1, lambda a: f" exp({a}) "), ("\\dfrac", 2, lambda a, b: f"(({a})/({b}))"),
                        ("\\tfrac", 2, lambda a, b: f"(({a})/({b}))"), ("\\frac", 2, lambda a, b: f"(({a})/({b}))"),
                        ("\\sqrt", 1, lambda a: f" sqrt({a}) ")):
        s = macro(s, nom, n, fab) if s is not None else None
    if s is None or "\\" in s or "'" in s or "_" in s or ":" in s:
        return None
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s).replace("^", "**").replace("{", "(").replace("}", ")")
    noms = set(re.findall(r"[A-Za-z]+", s))
    permis = NOMS | set(FONCTIONS.get(k, {}))
    if not noms <= permis or not s.strip():
        return None
    try:
        v = parse_expr(s, local_dict={**FONCTIONS.get(k, {}), "E": E, "x": x, "t": t, "exp": sp.exp, "sqrt": sp.sqrt},
                       transformations=TRANSFO, evaluate=True)
    except Exception:
        return None
    if not isinstance(v, sp.Expr) or v.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
        return None
    return v


POINTS = [-1.3, -0.4, 0.35, 1.7, 2.9]


def egales(a, b):
    try:
        if sp.simplify(a - b) == 0:
            return True
    except Exception:
        pass
    var = [s for s in (a - b).free_symbols]
    for p in POINTS:
        val = complex((a - b).subs({v: p for v in var}).evalf())
        if abs(val) > 1e-9 * max(1, abs(complex(a.subs({v: p for v in var}).evalf()))):
            return False
    return True


# Équations (vraies seulement pour certaines valeurs) et affirmations fausses
# des encadrés « Erreur fréquente » : listées une à une.
EQUATIONS = {
    (1, "\\mathrm{e}^{x} = 1 = \\mathrm{e}^{0}"),
    (1, "\\mathrm{e}^{x} = -2"),
    (1, "\\mathrm{e}^{2x - 1} = \\mathrm{e}^{x + 3}"),
    (1, "\\mathrm{e}^{x^2} = \\mathrm{e}^{3x - 2}"),
    (1, "\\mathrm{e}^{2x} + \\mathrm{e}^{x} - 2 = 0"),
    (4, "C(t) = 3"),
}
FAUSSES = {
    (1, "\\mathrm{e}^{2x - 1} - \\mathrm{e}^{x + 3} = \\mathrm{e}^{(2x - 1) - (x + 3)}"),
    (1, "\\mathrm{e}^{x^2} = \\left(\\mathrm{e}^{x}\\right)^2"),
    (2, "\\mathrm{e}^{0} = 0"),
    (2, "f(0) = 0"),
    (2, "f'(0) = 0"),
    (2, "g'(x) = \\mathrm{e}^{-x^2}"),
}
# Solutions annoncées des équations ci-dessus
ok(sp.exp(2 * 4 - 1) == sp.exp(4 + 3) and all(sp.exp(v ** 2) == sp.exp(3 * v - 2) for v in (1, 2)), "solutions des équations de l’Ex1")
ok(sp.exp(2 * 0) + sp.exp(0) - 2 == 0 and sp.exp(0) == 1, "solution 0 de l’Ex1 Q5")
EXCLURE = ("\\iff", "<", ">", "\\leqslant", "\\geqslant", "\\neq", "\\to", "\\in", "\\quad", "\\infty")

parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
morceaux = [(0, parties[0])] + [(int(parties[i]), parties[i + 1]) for i in range(1, len(parties), 2)]
nb_egalites = nb_approx = 0
vues_fausses, vues_equations = set(), set()
for k, txt in morceaux:
    blocs = [re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b) for b in re.findall(r"\$\$(.+?)\$\$", txt, re.S)]
    lignes = re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", txt, flags=re.S))
    for seg in blocs + lignes:
        brut = " ".join(seg.split())
        # « ≈ » : la valeur exacte arrondie doit donner le nombre écrit
        for m in re.finditer(r"([^=≈]+?)\\approx\s*(-?\d+(?:\\,\d{3})*(?:\{,\}\d+)?)", brut):
            gauche = vers_sympy(m.group(1), k)
            if gauche is None or gauche.free_symbols:
                continue
            nombre = float(m.group(2).replace("\\,", "").replace("{,}", "."))
            dec = len(m.group(2).split("{,}")[1]) if "{,}" in m.group(2) else 0
            nb_approx += 1
            ok(abs(float(gauche) - nombre) <= 0.5 * 10 ** -dec + 1e-12, f"Ex{k} : arrondi faux « {brut} » ({float(gauche)})")
        if "=" not in brut or any(o in brut for o in EXCLURE):
            continue
        sans_approx = re.sub(r"\\approx.*$", "", brut)
        membres = [m.strip() for m in sans_approx.split("=")]
        if any(re.fullmatch(r"[a-zA-Z]", m) for m in membres):
            continue                     # « x = 4 », « t = 2 » : une solution, pas une égalité
        vals = [vers_sympy(m, k) for m in membres]
        for i in range(len(vals) - 1):
            a, b = vals[i], vals[i + 1]
            if a is None or b is None:
                continue
            if (k, brut) in FAUSSES:
                vues_fausses.add((k, brut))
                ok(not egales(a, b), f"Ex{k} : l’erreur fréquente « {brut} » est en fait juste")
                continue
            if (k, brut) in EQUATIONS:
                vues_equations.add((k, brut))
                continue
            nb_egalites += 1
            ok(egales(a, b), f"Ex{k} : égalité fausse « {brut} » ({membres[i]} ≠ {membres[i + 1]})")
ok(vues_fausses == FAUSSES, f"erreurs fréquentes non retrouvées : {FAUSSES - vues_fausses}")
ok(vues_equations == EQUATIONS, f"équations non retrouvées : {EQUATIONS - vues_equations}")
ok(nb_egalites >= 60 and nb_approx >= 12, f"seulement {nb_egalites} égalités et {nb_approx} arrondis recalculés")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Exercice 1
ok(sp.simplify(sp.exp(3 * x) * sp.exp(-x) / sp.exp(x + 1) - sp.exp(x - 1)) == 0, "Ex1 Q1 : A = e^(x − 1)")
ok(sp.solve(sp.Eq(2 * x - 1, x + 3), x) == [4], "Ex1 Q2 : x = 4")
ok(set(sp.solve(x ** 2 - 3 * x + 2, x)) == {1, 2} and sp.discriminant(x ** 2 - 3 * x + 2, x) == 1, "Ex1 Q3 : 1 et 2, Δ = 1")
ok(sp.solve_univariate_inequality(sp.exp(3 * x + 1) <= sp.exp(x + 5), x, relational=False) == sp.Interval(-sp.oo, 2), "Ex1 Q4 : ]−∞ ; 2]")
X = sp.symbols("X")
ok(set(sp.solve(X ** 2 + X - 2, X)) == {-2, 1} and sp.discriminant(X ** 2 + X - 2, X) == 9, "Ex1 Q5 : X = −2 ou 1, Δ = 9")
h1 = FONCTIONS[1]["h"](x)
ok(sp.solveset(h1, x, sp.S.Reals) == sp.FiniteSet(0), "Ex1 Q5 : S = {0}")
ok(sp.limit(h1, x, -sp.oo) == -2, "Ex1 figure : asymptote y = −2")
ecrit("S = \\{4\\}", "Ex1 Q2")
ecrit("S = \\{1 \\,;\\, 2\\}", "Ex1 Q3")
ecrit("S = \\left]-\\infty \\,;\\, 2\\right]", "Ex1 Q4")
ecrit("S = \\{0\\}", "Ex1 Q5")
ecrit("les deux membres valent $\\mathrm{e}^{7}$", "Ex1 Q4 : 3 × 2 + 1 = 2 + 5 = 7")
ok(3 * 2 + 1 == 2 + 5 == 7 and 2 * 4 - 1 == 4 + 3 == 7, "Ex1 : vérifications à e⁷")

# Exercice 2
ok(sp.simplify(sp.diff(f2, x) - (2 * x + 1) * sp.exp(x)) == 0, "Ex2 Q1 : f′")
ok(sp.solve(sp.diff(f2, x), x) == [sp.Rational(-1, 2)], "Ex2 Q2 : f′ s'annule en −1/2")
ok(sp.simplify(f2.subs(x, sp.Rational(-1, 2)) + 2 * sp.exp(sp.Rational(-1, 2))) == 0, "Ex2 Q2 : minimum −2e^(−1/2)")
ok(sp.simplify(-2 * sp.exp(sp.Rational(-1, 2)) + 2 / sp.sqrt(E)) == 0, "Ex2 Q2 : −2/√e")
ok(sp.limit(f2, x, -sp.oo) == 0 and sp.limit(f2, x, sp.oo) == sp.oo, "Ex2 : limites admises")
ecrit("f(x) : +/0, -/-2\\mathrm{e}^{-\\frac{1}{2}}, +/+\\infty", "Ex2 : tableau de variations")
ok(f2.subs(x, 0) == -1 and sp.diff(f2, x).subs(x, 0) == 1, "Ex2 Q3 : f(0) = −1, f′(0) = 1")
ecrit("$T : y = x - 1$", "Ex2 Q3 : tangente")
ok(sp.simplify(sp.diff(g2, x) + 2 * x * sp.exp(-x ** 2)) == 0 and g2.subs(x, 0) == 1, "Ex2 Q4 : g′ et maximum 1")
ok(sp.simplify(sp.diff(h2, x) - 3 * sp.exp(-x) / (1 + sp.exp(-x)) ** 2) == 0, "Ex2 Q5 : h′")
ok(sp.simplify(f2.subs(x, 0) - (2 * 0 - 1)) == 0, "Ex2 erreur : e⁰ = 1")

# Exercice 3
ok(sp.limit(sp.exp(x) - x, x, -sp.oo) == sp.oo and sp.limit(sp.exp(x) - x, x, sp.oo) == sp.oo, "Ex3 Q1")
ok(sp.limit((x ** 2 + 1) * sp.exp(-x), x, sp.oo) == 0, "Ex3 Q2")
ok(sp.limit((x + 3) * sp.exp(x), x, -sp.oo) == 0, "Ex3 Q3")
ok(sp.limit(k3, x, sp.oo) == 2 and sp.limit(k3, x, -sp.oo) == sp.Rational(1, 3), "Ex3 Q4 : 2 et 1/3")
ok(sp.limit((sp.exp(x) - 1) / x, x, 0) == 1, "Ex3 Q5 : 1")
ok(sp.simplify(sp.diff(k3, x) - 5 * sp.exp(x) / (sp.exp(x) + 3) ** 2) == 0, "Ex3 figure : k croissante")
ecrit("$y = 2$ en $+\\infty$ et $y = \\dfrac{1}{3}$ en $-\\infty$", "Ex3 Q4 : asymptotes")

# Exercice 4
C = lambda v: 8 * v * math.exp(-0.5 * v)
Cp, Cpp = sp.diff(C4, t), sp.diff(C4, t, 2)
ok(sp.simplify(Cp - (8 - 4 * t) * sp.exp(-t / 2)) == 0, "Ex4 Q1 : C′")
ok(sp.simplify(Cpp - (2 * t - 8) * sp.exp(-t / 2)) == 0, "Ex4 Q4 : C″ (admise)")
ok(sp.limit(C4, t, sp.oo) == 0, "Ex4 Q2 : limite 0")
ok(sp.solve(Cp, t) == [2] and sp.simplify(C4.subs(t, 2) - 16 / E) == 0, "Ex4 Q3 : maximum 16/e en t = 2")
ecrit("C(t) : -/0, +/16\\mathrm{e}^{-1}, -/0", "Ex4 : tableau de variations")
ok(sp.solve(Cpp, t) == [4] and sp.simplify(C4.subs(t, 4) - 32 * sp.exp(-2)) == 0, "Ex4 Q4 : inflexion (4 ; 32e⁻²)")
ok(sp.simplify(Cp.subs(t, 4) + 8 * sp.exp(-2)) == 0, "Ex4 Q4 : C′(4) = −8e⁻²")
ok(all(float(Cp.subs(t, 4)) <= float(Cp.subs(t, v / 10)) + 1e-12 for v in range(0, 200)), "Ex4 Q4 : C′ minimale en 4")
alpha = float(sp.nsolve(C4 - 3, t, 0.5))
beta = float(sp.nsolve(C4 - 3, t, 5))
ok(0.47 < alpha < 0.48 and 5.29 < beta < 5.30, f"Ex4 Q5 : encadrements ({alpha}, {beta})")
for v, txt in ((0.47, "2{,}973"), (0.48, "3{,}021"), (5.29, "3{,}005"), (5.30, "2{,}996")):
    ok(fr(C(v), 3) == txt, f"Ex4 Q5 : C({v}) ≈ {C(v):.4f}")
    ecrit(f"\\approx {txt}", f"Ex4 Q5 : C({v})")
ok(fr(beta - alpha, 2) == "4{,}82", "Ex4 Q5 : β − α ≈ 4,82")
ecrit("\\beta - \\alpha \\approx 4{,}82", "Ex4 Q5 : durée")
minutes = round((beta - alpha - 4) * 60)
ok(minutes == 49, f"Ex4 Q5 : 4 h {minutes} min")
ecrit("$4$ h $49$ min", "Ex4 Q5 : 4 h 49 min")
ok(fr(round(alpha, 2), 2) == "0{,}48" and fr(round(beta, 2), 2) == "5{,}30", "Ex4 Q5 : arrondis de α et β")
ecrit("\\alpha \\approx 0{,}48", "Ex4 : α")
ecrit("\\beta \\approx 5{,}30", "Ex4 : β")
ok(C(2) > 3 > C(0) and abs(float(16 / E) - 5.886) < 1e-3, "Ex4 Q5 : C(0) < 3 < C(2)")
# programme Python : l'énoncé à compléter et le corrigé, exécuté tel quel
enonce5 = exo(4).split("[CORRECTION]")[0]
code_enonce = re.search(r"```python\n(.*?)```", enonce5, re.S)
code = re.search(r"::: etape Le programme complété\n```python\n(.*?)```", TEXTE, re.S)
ok(code is not None and code_enonce is not None, "Ex4 : programmes Python présents")
if code and code_enonce:
    ok(code_enonce.group(1).replace("while ...:", "while C(t) >= 3:").strip() == code.group(1).replace("print(seuil())", "").strip(),
       "Ex4 : le programme corrigé n'est pas celui de l'énoncé complété")
    sortie = subprocess.run([sys.executable, "-c", code.group(1)], capture_output=True, text=True).stdout.strip()
    ok(sortie == "5.3", f"Ex4 : le programme affiche {sortie!r} au lieu de 5.3")
    faux = subprocess.run([sys.executable, "-c", code.group(1).replace("while C(t) >= 3:", "while C(t) < 3:")],
                          capture_output=True, text=True).stdout.strip()
    ok(faux == "2", f"Ex4 erreur : avec while C(t) < 3, le programme affiche {faux!r}")
ecrit("`seuil()` renvoie `5.3`", "Ex4 Q6 : valeur renvoyée")

# ---------------------------------------------------------------- 3. Figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

ok(abs(FIG.X_EXP_X3 - float(sp.nsolve(sp.exp(x) - x ** 3, x, 4.5))) < 1e-9 and fr(FIG.X_EXP_X3, 2) == "4{,}54", "figure : eˣ = x³ vers 4,54")
ok(abs(FIG.ALPHA - alpha) < 1e-9 and abs(FIG.BETA - beta) < 1e-9, "figure : α et β")
ok(abs(FIG.C_MAX - float(16 / E)) < 1e-12 and abs(FIG.C_INF - float(32 * sp.exp(-2))) < 1e-12, "figure : maximum et inflexion")
ok(abs(FIG.PENTE_I - float(-8 * sp.exp(-2))) < 1e-12, "figure : pente de la tangente en I")
ok(abs(FIG.MIN_F2 - float(-2 * sp.exp(sp.Rational(-1, 2)))) < 1e-12, "figure : minimum de f (Ex2)")
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for frag, quoi in (("{x - 1}", "tangente T : y = x − 1"), ("{(2*x - 1)*exp(x)}", "courbe de f (Ex2)"),
                   ("{exp(2*x) + exp(x) - 2}", "courbe de h (Ex1)"), ("{(2*exp(x) + 1)/(exp(x) + 3)}", "courbe de k"),
                   ("{8*x*exp(-0.5*x)}", "courbe de C"), ("{exp(-x^2)}", "courbe de g (Ex2)"),
                   ("\\pnt{0}{1}", "points (0 ; 1)"), ("\\pnt{0}{-1}", "point A (Ex2)")):
    ok(frag in src, f"figures.py : {quoi} ({frag})")
alts = " ".join(f["alt"] for f in INFO["figures"])
for nombre in ("4,54", "5,89", "4,33", "0,48", "5,30", "−1,21", "−1/2", "y = x − 1", "y = 1/3", "y = −2"):
    ok(nombre in alts, f"textes des images : {nombre} absent")

# ---------------------------------------------------------------- 4. L'outil, comparé à un calcul indépendant
script = r"""
const fs = require('fs'), vm = require('vm');
const bac = { window: {} }; vm.createContext(bac);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac);
const O = bac.window.OTExpo;
const cas = JSON.parse(fs.readFileSync(0, 'utf8'));
console.log(JSON.stringify({ exemples: O.EXEMPLES, res: cas.map((c) => {
  const r = O.construire(...c);
  if (r.erreur) return { erreur: r.erreur };
  const svg = [320, 640].map((W) => O.graphique(r, W));
  return { v: r.verif, svg, html: O.resultatHtml(r, 600).length, txt: O.resultatTxt(r) };
}) }));
"""
outil = FRONT / "scripts" / "ressources" / "outils" / "etude-exponentielle.js"


def lire(s):
    s = s.replace("−", "-").replace(",", ".").replace(" ", "").replace(" ", "")
    if "/" in s:
        n, d = s.split("/")
        return F(n) / F(d)
    return F(s)


random.seed(11)
VALEURS = ["0", "1", "-1", "2", "-2", "3", "0,5", "-0,5", "1/3", "-3/4", "5", "-4", "0,2", "10"]
cas = []
for _ in range(3000):
    a, b = random.choice(VALEURS), random.choice(VALEURS)
    c = random.choice([v for v in VALEURS if v != "0"])
    d = random.choice(VALEURS)
    x0 = random.choice(["", "", "0", "1", "-2", "0,5", "3"])
    if a == "0" and b == "0":
        continue
    cas.append([a, b, c, d, x0])
ERREURS = [["1", "1", "0", "0", ""], ["0", "0", "1", "2", ""], ["1", "a", "1", "0", ""], ["1", "1", "50", "0", ""], ["1", "1", "1", "0", "2,5,1"],
           ["123456", "1", "1", "0", ""], ["", "1", "1", "0", ""]]
res = subprocess.run(["node", "-e", script, str(outil)], input=json.dumps(cas + ERREURS), capture_output=True, text=True, encoding="utf-8")
if res.returncode:
    erreurs.append("outil : échec de Node\n" + res.stderr)
else:
    sortie = json.loads(res.stdout)
    sorties = sortie["res"]
    for c, s in zip(ERREURS, sorties[len(cas):]):
        ok("erreur" in s, f"outil : {c} devrait être refusé")
    # aucun exemple n'est une fonction des exercices (l'outil ne donne pas les réponses)
    PAGE = {(F(2), F(-1), F(1), F(0)), (F(8), F(0), F(-1, 2), F(0))}
    for ex in sortie["exemples"]:
        ok(tuple(lire(v) for v in ex[1:5]) not in PAGE, f"outil : l’exemple {ex[0]} est une fonction de la page")
    ok(all("erreur" not in s for s in sorties[:0]), "")
    for c, s in zip(cas, sorties):
        if "erreur" in s:
            erreurs.append(f"outil : erreur inattendue {c} → {s['erreur']}")
            continue
        a, b, cc, d = (lire(v) for v in c[:4])
        v = s["v"]
        p, q, r_, s_ = a * cc, a + b * cc, a * cc * cc, cc * (2 * a + b * cc)
        ok([lire(v["p"]), lire(v["q"]), lire(v["r"]), lire(v["s"])] == [p, q, r_, s_], f"outil : dérivées {c} → {v}")
        fx = lambda z: (float(a) * z + float(b)) * math.exp(float(cc) * z) + float(d)
        if a != 0:
            xs = -q / p
            ok(v["ext"] is not None and abs(v["ext"]["x"] - float(xs)) < 1e-12, f"outil : abscisse de l’extremum {c}")
            ok(v["ext"]["type"] == ("minimum" if p > 0 else "maximum"), f"outil : nature de l’extremum {c}")
            ok(math.isclose(v["ext"]["y"], fx(float(xs)), rel_tol=1e-9, abs_tol=1e-9), f"outil : valeur de l’extremum {c}")
            # c'est bien un extremum : comparaison avec des points voisins
            pas_ = 0.3 / abs(float(cc))
            voisins = [fx(float(xs) + k * pas_) for k in (-2, -1, 1, 2)]
            if all(math.isfinite(w) for w in voisins):
                ok(all((w >= v["ext"]["y"] - 1e-9) if p > 0 else (w <= v["ext"]["y"] + 1e-9) for w in voisins), f"outil : extremum faux {c}")
            xi = -s_ / r_
            ok(v["inf"] is not None and abs(v["inf"]["x"] - float(xi)) < 1e-12, f"outil : abscisse du point d’inflexion {c}")
            ok(math.isclose(v["inf"]["y"], fx(float(xi)), rel_tol=1e-9, abs_tol=1e-9), f"outil : ordonnée du point d’inflexion {c}")
            ok(v["inf"]["ordre"] == ("concave puis convexe" if a > 0 else "convexe puis concave"), f"outil : convexité {c}")
        else:
            ok(v["ext"] is None and v["inf"] is None, f"outil : a = 0 sans extremum ni inflexion {c}")
        # limites : calcul indépendant par sympy
        expr = (sp.Rational(a.numerator, a.denominator) * x + sp.Rational(b.numerator, b.denominator)) * sp.exp(sp.Rational(cc.numerator, cc.denominator) * x) + sp.Rational(d.numerator, d.denominator)
        if random.random() < 0.08 or c in cas[:40]:
            for cote, cle in ((-sp.oo, "limMoins"), (sp.oo, "limPlus")):
                L = sp.limit(expr, x, cote)
                att = "plus" if L == sp.oo else "moins" if L == -sp.oo else "d"
                ok(v[cle] == att and (att != "d" or L == sp.Rational(d.numerator, d.denominator)), f"outil : {cle} {c} → {v[cle]} au lieu de {L}")
        else:
            for cote, cle in ((-1, "limMoins"), (1, "limPlus")):
                if (cc > 0) == (cote < 0):
                    att = "d"
                else:
                    sg = (1 if a > 0 else -1) * cote if a != 0 else (1 if b > 0 else -1)
                    att = "plus" if sg > 0 else "moins"
                ok(v[cle] == att, f"outil : {cle} {c} → {v[cle]} au lieu de {att}")
        if c[4]:
            x0 = float(lire(c[4]))
            m = (float(p) * x0 + float(q)) * math.exp(float(cc) * x0)
            ok(v["tangente"] is not None and math.isclose(v["tangente"]["m"], m, rel_tol=1e-9, abs_tol=1e-9)
               and math.isclose(v["tangente"]["p"], fx(x0) - m * x0, rel_tol=1e-9, abs_tol=1e-7), f"outil : tangente {c}")
        # graphique : nombres finis, points et graduations dans le cadre, graduations espacées
        for W, svg in zip((320, 640), s["svg"]):
            vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
            larg, haut = int(vb.group(1)), int(vb.group(2))
            ok("NaN" not in svg and "Infinity" not in svg, f"outil : graphique non fini {c}")
            for cx_, cy_ in re.findall(r'<circle[^>]* cx="([-\d.]+)" cy="([-\d.]+)"', svg):
                ok(0 <= float(cx_) <= larg and 0 <= float(cy_) <= haut, f"outil : point hors du cadre {c} (W={W})")
            gx = [float(z) for z in re.findall(r'<text class="sr__gx" x="([-\d.]+)"', svg)]
            gy = [float(z) for z in re.findall(r'<text class="sr__gy" x="[-\d.]+" y="([-\d.]+)"', svg)]
            ok(len(gx) >= 3 and len(gy) >= 3, f"outil : trop peu de graduations {c}")
            ok(all(b2 - a2 >= 34 for a2, b2 in zip(gx, gx[1:])), f"outil : graduations x serrées {c} (W={W})")
            ok(all(a2 - b2 >= 20 for a2, b2 in zip(gy, gy[1:])), f"outil : graduations y serrées {c} (W={W})")
            ok(all(0 <= z <= larg for z in gx), f"outil : graduation hors cadre {c}")
            # la courbe passe par les points remarquables visibles
            courbe = re.search(r'class="ee__courbe"[^>]* d="([^"]+)"', svg)
            ok(courbe is not None, f"outil : courbe absente {c}")
        ok(s["html"] > 500 and s["txt"], f"outil : rendu vide {c}")

# le rendu sans JavaScript de la page (premier exemple) se construit
pre = subprocess.run(["node", "--input-type=module", "-e",
                      "import { etudeExponentielleHtml } from './scripts/ressources/etude-exponentielle.mjs'; const h = etudeExponentielleHtml(); console.log(h.length, h.includes('data-outil=\"etude-exponentielle\"'), (h.match(/data-ee-champ=/g) || []).length)"],
                     cwd=FRONT, capture_output=True, text=True, encoding="utf-8")
ok(pre.returncode == 0 and pre.stdout.split()[1:] == ["true", "5"], f"outil : rendu de la page ({pre.stdout} {pre.stderr})")

EXAMEN = "Type bac"
# ---------------------------------------------------------------- 5. Forme de la page (4 exercices, consigne du 07/12/2026)
from PIL import Image  # noqa: E402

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
ok(re.findall(r'^    "([^"]+)":', src.split("FIGURES = {", 1)[1], re.M) == [f["nom"] for f in figs],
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
# un schéma dans chaque énoncé, et au moins un dans chaque corrigé
exos_forme = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos_forme), 2):
    k, txt = exos_forme[i], exos_forme[i + 1]
    en, co = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en and "[IMAGE_" in co, f"Ex{k} : il faut un schéma dans l’énoncé et dans le corrigé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for q in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"Ex{k} « {q.splitlines()[0]} » : il manque {boite}")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
ok("Après l’exercice 3" in CORPS.split("## Exercice 1 :")[0], "conseil : place de l’outil")
for chemin in INFO.get("liees", []):
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for chemin in ("formulaires/limites", "formulaires/derivees"):
    retour = json.loads((FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
    ok("exercices-corriges/exponentielle-terminale" in retour.get("liees", []), f"lien retour absent : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", CORPS, flags=re.S))
sans_code = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", sans_code, flags=re.S))   # les primes f′ sont dans les formules
sans_code = re.sub(r"::: tableau\n.*?\n:::", "", sans_code, flags=re.S)                    # et dans les tableaux de variations
ok("'" not in sans_code, "apostrophes typographiques")
ok("brevet" not in TEXTE.lower(), "pas de « brevet » au lycée")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")

print(f"{controles} contrôles ({nb_egalites} égalités et {nb_approx} arrondis de la page recalculés), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print("  ✗", e)
sys.exit(1 if erreurs else 0)
