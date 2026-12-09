# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les fonctions (3e) ».

    python -X utf8 contenu/exercices-corriges/fonctions-3e/verifier.py

1. Recalcule chaque relation numérique écrite dans la page (égalités,
   fractions, produits) en nombres exacts, et compare les expressions en x
   (développements, factorisations) en de nombreux points.
2. Refait chaque réponse par un calcul indépendant :
   images et antécédents, lecture graphique (racines exactes), fonction
   linéaire et pourcentages, fonction affine par deux points, comparaison des
   trois tarifs sur chaque nombre de séances.
3. Contrôle les schémas sur leur source (figures/figures.py) : ce qu'ils
   dessinent est ce que dit la page, et les schémas des énoncés ne donnent
   pas la réponse.
4. Compare l'outil « Fonction affine passant par deux points »
   (scripts/ressources/outils/fonction-affine.js, exécuté par Node) à un
   calcul exact indépendant sur des milliers de saisies ; contrôle son dessin
   (rien hors du cadre) et vérifie que ses exemples ne donnent aucune réponse
   de la page.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type brevet en dernier).
"""
import importlib.util
import json
import random
import re
import subprocess
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from PIL import Image

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def exo(k):
    blocs = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
    return blocs[2 * list(map(int, blocs[1::2])).index(k) + 2]


def enonce(k):
    return exo(k).split("[CORRECTION]")[0]


def question(k, q):
    corr = exo(k).split("[CORRECTION]")[1]
    return re.split(r"^#### Question ", corr, flags=re.M)[q]


def resultat(k, q):
    return question(k, q).split("::: resultat")[1].split(":::")[0]


def erreur_freq(k, q):
    return question(k, q).split("::: attention Erreur fréquente")[1].split(":::")[0]


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


def tex(v):
    """Écriture de la page : -1{,}5 ; 51 ; \\dfrac{5}{3}."""
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    if (10 ** 6 * v).denominator == 1:
        s = f"{float(v):.6f}".rstrip("0")
        return s.replace(".", "{,}")
    return f"\\dfrac{{{v.numerator}}}{{{v.denominator}}}"


# ---------------------------------------------------------------- 1. Relations numériques et expressions
OPS = r"(<|>|=)"


def evalue(e):
    e = e.strip()
    while "\\dfrac" in e:
        i = e.index("\\dfrac")
        args, j = [], i + len("\\dfrac")
        for _ in range(2):
            if j >= len(e) or e[j] != "{":
                return None
            prof, k = 0, j
            while True:
                prof += {"{": 1, "}": -1}.get(e[k], 0)
                if prof == 0:
                    break
                k += 1
            args.append(e[j + 1:k])
            j = k + 1
        e = e[:i] + f"(({args[0]})/({args[1]}))" + e[j:]
    e = e.replace("\\,", "").replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("−", "-")
    e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    if not e or not re.fullmatch(r"[\d.\s+\-*/()]+", e):
        return None
    try:
        return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", e), {"F": F})
    except (SyntaxError, ZeroDivisionError, TypeError):
        return None


VERIF = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b}
nb_relations = 0
blocs_page = [re.sub(r"\\(begin|end)\{aligned\}|&|\\\\", " ", b) for b in re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)]
ok(all(b.count("=") >= 2 for b in blocs_page), "bloc de calcul sans égalité")
segments = blocs_page + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
for seg in segments:
    morceaux = re.split(OPS, seg)
    if len(morceaux) < 3:
        continue
    valeurs = [evalue(m) for m in morceaux[0::2]]
    for i, op in enumerate(morceaux[1::2]):
        a, b = valeurs[i], valeurs[i + 1]
        if a is None or b is None:
            continue
        nb_relations += 1
        ok(VERIF[op](a, b), f"relation fausse dans « {seg.strip()} » : {a} {op} {b}")


def en_python(s):
    """Expression en x écrite comme dans la page → code Python exact."""
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\left", "").replace("\\right", "").replace(" ", "")
    s = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = s.replace("^", "**")
    s = re.sub(r"(\d)(x|\()", r"\1*\2", s)
    s = re.sub(r"\)(x|\(|\d)", r")*\1", s)
    s = re.sub(r"x\(", "x*(", s)
    return re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", s)


def valeur(expr, x):
    return eval(en_python(expr), {"F": F, "x": F(x)})


POINTS = [-7, -5, -2, -1, 0, 1, 2, 3, F(5, 3), F(-7, 4), 11]


def egales(e1, e2):
    return all(valeur(e1, x) == valeur(e2, x) for x in POINTS)


# Les lignes de calcul avec x (développements) : chaque membre est la même expression.
nb_identites = 0
for b in blocs_page:
    membres = [m.strip() for m in b.split("=")]
    if any(re.search(r"f\(|p\(|a\b|\\dfrac\{f", m) for m in membres[1:]):
        continue
    if "x" not in b or b.count("=") > 3:
        continue
    exprs = membres[1:]
    if exprs and all(re.fullmatch(r"[\dx+\-*()^{},.\\a-z \t\n]+", m) for m in exprs):
        for e1, e2 in zip(exprs, exprs[1:]):
            nb_identites += 1
            ok(egales(e1, e2), f"identité fausse : {e1} = {e2}")
ok(egales("x - \\dfrac{15}{100} \\times x", "0{,}85x") and egales("x - 0{,}15x", "0{,}85x"), "Ex2 : p(x) = 0,85x")
nb_identites += 1
ok(nb_relations >= 28 and nb_identites >= 3, f"seulement {nb_relations} relations et {nb_identites} identités recalculées")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Exercice 1 : lecture graphique (h(x) = x² − 2x − 3 sur [−2 ; 4], formule non donnée à l'élève)
a2, b2 = FIG.H_DOMAINE


def antecedents_h(y):
    """Solutions exactes de x² − 2x − 3 = y dans le domaine : x = 1 ± √(4 + y)."""
    d = 4 + y
    if d < 0:
        return []
    r = isqrt(d)
    assert r * r == d
    return sorted(x for x in {1 - r, 1 + r} if a2 <= x <= b2)


ok((FIG.h(0), FIG.h(3)) == (-3, 0), "Ex1 Q1")
ecrit("$h(0) = -3$ et $h(3) = 0$", resultat(1, 1), "Ex1 Q1")
ok(antecedents_h(-3) == [0, 2], "Ex1 Q2")
ecrit("$-3$ a deux antécédents par $h$ : $0$ et $2$", resultat(1, 2), "Ex1 Q2")
ok(antecedents_h(0) == [-1, 3], "Ex1 Q3")
ecrit("$h(x) = 0$ pour $x = -1$ et pour $x = 3$", resultat(1, 3), "Ex1 Q3")
ok((antecedents_h(5), antecedents_h(-4), antecedents_h(-5)) == ([-2, 4], [1], []), "Ex1 Q4")
ecrit("$5$ a deux antécédents, $-2$ et $4$ ; $-4$ en a un seul, $1$ ; $-5$ n’en a aucun", resultat(1, 4), "Ex1 Q4")
ok(FIG.h(a2) == FIG.h(b2) == 5 and FIG.h(1) == -4 and all(FIG.h(F(k, 100)) >= -4 for k in range(-200, 401)),
   "Ex1 Q4 : extrémités en 5, minimum −4 en 1")
ecrit("$-2$ et $4$", enonce(1), "Ex1 : domaine")
ce, cl, cc = FIG.courbe_h("enonce"), FIG.courbe_h("lecture"), FIG.courbe_h("compter")
for c in (ce, cl, cc):
    ok("{x^2 - 2*x - 3}" in c and f"domain={a2}:{b2}" in c, "Ex1 : la courbe tracée est celle de h")
ok(all(FIG.h(x) == x * x - 2 * x - 3 for x in range(-5, 6)), "Ex1 : h dans figures.py")
ok("seuil" not in ce and "\\pnt[" not in ce, "Ex1 schéma de l'énoncé : aucune lecture donnée")
for x, y in ((0, -3), (2, -3), (3, 0)):
    ecrit(f"{{{x}}}{{{y}}}", cl, f"Ex1 schéma de lecture : point ({x} ; {y})")
ecrit("les antécédents de $-3$ sont $0$ et $2$", cl, "Ex1 schéma de lecture : légende")
ecrit("$h(3) = 0$", cl, "Ex1 schéma de lecture : légende")
for y, coul, txt in FIG.H_DROITES:
    n = len(antecedents_h(y))
    ok(txt == {2: "deux points", 1: "un point", 0: "aucun point"}[n], f"Ex1 schéma : droite {y} « {txt} »")
    ok(cc.count(f"\\pnt[{coul}]") == n, f"Ex1 schéma : points de la droite {y}")

# Exercice 2 : fonction linéaire et pourcentages
a3 = F(-6, 4)
ok(a3 == FIG.COEF_LIN == F("-1.5"), "Ex2 Q1 : coefficient")
ecrit("$f(4) = -6$", enonce(2), "Ex2 énoncé")
ecrit(f"$f(x) = {tex(a3)}x$ : le coefficient est ${tex(a3)}$, et $f(-2) = {tex(a3 * -2)}$", resultat(2, 1), "Ex2 Q1")
lin = FIG.lineaire()
ok("{-1.5*x}" in lin and "$f(4) = -6$ et $f(-2) = 3$" in lin and FIG.LIN_POINTS == [4, -2], "Ex2 schéma de la droite")
ok(F(4, -6) != a3, "Ex2 Q1 : erreur fréquente (quotient inversé)")
r3 = FIG.REMISE
ok(r3 == 1 - F(15, 100) == F("0.85"), "Ex2 Q2")
ecrit("$p(x) = 0{,}85x$ : $p$ est une **fonction linéaire** de coefficient $0{,}85$", resultat(2, 2), "Ex2 Q2")
ok(r3 * 60 == 51 and F("0.15") * 60 == 9 and 60 - 9 == 51, "Ex2 Q3")
ecrit("L’article coûte $51$ € pendant les soldes", resultat(2, 3), "Ex2 Q3")
ok(F(34) / r3 == 40 and r3 * 40 == 34, "Ex2 Q4")
ecrit("Avant les soldes, l’article coûtait $40$ €", resultat(2, 4), "Ex2 Q4")
ok(34 * F("1.15") == F("39.10") != 40, "Ex2 Q4 : erreur fréquente (34 × 1,15)")
so = FIG.soldes()
ok("{0.85*x}" in so and "$p(60) = 51$" in so and "$p(40) = 34$" in so, "Ex2 schéma des soldes")
ok([x for x, _ in FIG.SOLDES] == [60, 40], "Ex2 schéma : 60 € et 40 €")
et = FIG.etiquette()
ok("-15\\,\\%" in et and "0{,}85" not in et and "0.85" not in et, "Ex2 schéma de l'énoncé : pas de réponse")

# Exercice 3 : fonction affine par deux points
(xa, ya), (xb, yb) = FIG.POINT_A, FIG.POINT_B
ok(((xa, ya), (xb, yb)) == ((2, 1), (5, 10)), "Ex3 : points")
ecrit(f"$f({xa}) = {ya}$ et $f({xb}) = {yb}$", enonce(3), "Ex3 énoncé")
ecrit(f"$A({xa}\\,;\\,{ya})$ et $B({xb}\\,;\\,{yb})$", enonce(3), "Ex3 énoncé")
a4 = F(yb - ya, xb - xa)
b4 = ya - a4 * xa
ok((a4, b4) == (3, -5), "Ex3 Q1 Q2")
ecrit(f"$a = {a4}$", resultat(3, 1), "Ex3 Q1")
ecrit(f"$b = {b4}$, donc $f(x) = 3x - 5$", resultat(3, 2), "Ex3 Q2")
ok(a4 * xb + b4 == yb, "Ex3 Q2 : vérification avec B")


def f4(x):
    return a4 * F(x) + b4


ok(f4(FIG.IMAGE_DEMANDEE) == -8, "Ex3 Q3")
ecrit("L’image de $-1$ par $f$ est $-8$", resultat(3, 3), "Ex3 Q3")
ok(-3 + 5 == 2, "Ex3 Q3 : erreur fréquente")
x0 = -b4 / a4
ok(x0 == F(5, 3) and f4(x0) == 0, "Ex3 Q4")
ecrit("L’antécédent de $0$ par $f$ est $\\dfrac{5}{3}$, environ $1{,}67$", resultat(3, 4), "Ex3 Q4")
ok(round(float(x0), 2) == 1.67 and f4(F("1.7")) == F("0.1"), "Ex3 Q4 : arrondi et erreur fréquente")
ok(f4(10) == 25, "Ex3 Q5")
ecrit("$f(10) = 25$ : le point $C(10\\,;\\,25)$ appartient à la droite $(AB)$", resultat(3, 5), "Ex3 Q5")
dc, de = FIG.deux_points(True), FIG.deux_points(False)
for frag in ("$y = 3x - 5$", "\\dfrac{9}{3} = 3", "$b = -5$", "$f(-1) = -8$", "\\dfrac{5}{3}", "$+3$", "$+9$", "{3.0*x + -5.0}"):
    ecrit(frag, dc, "Ex3 schéma corrigé")
ok("addplot" not in de and "3x" not in de and "A(2\\,;\\,1)" in de and "B(5\\,;\\,10)" in de, "Ex3 schéma de l'énoncé : les points seuls")

# Exercice 4 : trois tarifs
T = FIG.TARIFS
ok(T == {"A": (9, 0), "B": (4, 60), "C": (0, 180)}, "Ex4 : tarifs")
for frag in ("**Tarif A** : $9$ € par séance", "un abonnement de $60$ € pour l’année, puis $4$ € par séance",
             "un forfait de $180$ € pour l’année"):
    ecrit(frag, enonce(4), "Ex4 énoncé")
ok([FIG.tarif(n, 10) for n in "ABC"] == [90, 100, 180], "Ex4 Q1")
ecrit("on paie $90$ € avec le tarif A, $100$ € avec le tarif B et $180$ € avec le tarif C", resultat(4, 1), "Ex4 Q1")
ok(4 * 10 == 40, "Ex4 Q1 : erreur fréquente")
ecrit("$A(x) = 9x$, $B(x) = 4x + 60$ et $C(x) = 180$", question(4, 2), "Ex4 Q2")
ok([n for n in "ABC" if T[n][1] == 0] == ["A"], "Ex4 Q2 : seul A est linéaire")
ecrit("$A$ est linéaire", resultat(4, 2), "Ex4 Q2")
ok(FIG.TARIF_DE == {"d1": "B", "d2": "C", "d3": "A"}, "Ex4 Q3 : droites")
ok(T[FIG.TARIF_DE["d2"]][0] == 0 and T[FIG.TARIF_DE["d3"]][1] == 0 and T[FIG.TARIF_DE["d1"]][1] == 60, "Ex4 Q3 : indices")
ecrit("$d_1$ représente le tarif B, $d_2$ le tarif C et $d_3$ le tarif A", resultat(4, 3), "Ex4 Q3")
x45 = F(T["B"][1] - T["A"][1], T["A"][0] - T["B"][0])
ok(x45 == 12 and FIG.tarif("A", 12) == FIG.tarif("B", 12) == 108, "Ex4 Q4")
ecrit("La solution est $12$ : pour $12$ séances, les tarifs A et B coûtent le même prix, $108$ €", resultat(4, 4), "Ex4 Q4")
ok(9 + 4 == 13, "Ex4 Q4 : erreur fréquente")
n5 = 2 * 10
prix5 = {n: FIG.tarif(n, n5) for n in "ABC"}
ok(prix5 == {"A": 180, "B": 140, "C": 180} and min(prix5, key=prix5.get) == "B", "Ex4 Q5")
ecrit("Léa doit choisir le tarif B : il lui coûte $140$ €, soit $40$ € de moins que les tarifs A et C", resultat(4, 5), "Ex4 Q5")
for n in range(0, 61):
    p = {t: FIG.tarif(t, n) for t in "ABC"}
    m = min(p.values())
    moins_chers = {t for t in "ABC" if p[t] == m}
    attendu = {"A"} if n < 12 else {"A", "B"} if n == 12 else {"B"} if n < 30 else {"B", "C"} if n == 30 else {"C"}
    ok(moins_chers == attendu, f"Ex4 Q6 : {n} séances → {moins_chers}")
ok(FIG.tarif("B", 30) == FIG.tarif("C", 30) == 180, "Ex4 Q6 : intersection (30 ; 180)")
for frag in ("Moins de $12$ séances : le tarif A", "Entre $12$ et $30$ séances : le tarif B", "Plus de $30$ séances : le tarif C"):
    ecrit(frag, resultat(4, 6), "Ex4 Q6")
plus_cher_A = [n for n in range(0, 61) if FIG.tarif("A", n) > max(FIG.tarif("B", n), FIG.tarif("C", n))]
ok(plus_cher_A[0] == 21 and plus_cher_A == list(range(21, 61)) and 9 * 21 == 189, "Ex4 Q6 : erreur fréquente (21 séances)")
tc, te = FIG.tarifs(True), FIG.tarifs(False)
ok("(12\\,;\\,108)" in tc and "(30\\,;\\,180)" in tc, "Ex4 schéma corrigé : intersections")
for nom, x0_, x1_ in (("A", 0, 12), ("B", 12, 30), ("C", 30, 41)):
    ecrit(f"(axis cs:{x0_ + 0.3},-55) -- (axis cs:{x1_ - 0.3},-55)", tc, f"Ex4 schéma corrigé : bande du tarif {nom}")
    ecrit(f"{{tarif {nom}}}", tc, f"Ex4 schéma corrigé : tarif {nom}")
ok("108" not in te and "tarif A" not in te and "guidev" not in te, "Ex4 schéma de l'énoncé : pas de réponse")
for nom, t in FIG.TARIF_DE.items():
    ecrit(f"{{{T[t][0]}*x + {T[t][1]}}}", te, f"Ex4 schéma : droite {nom}")

# FAQ : exemples justes et différents des exercices
faq = " ".join(r for _, r in INFO["faq"])
ok(2 * 4 + 3 == 11, "FAQ : image de 4 par 2x + 3")
ok(F(11 - 5, 4 - 1) == 2 and 2 * 1 + 3 == 5 and 2 * 4 + 3 == 11, "FAQ : f(1) = 5, f(4) = 11")
ok(1 - F(20, 100) == F("0.8") and 1 + F(5, 100) == F("1.05"), "FAQ : pourcentages")
for frag in ("2 × 4 + 3 = 11", "a = (11 − 5) ÷ (4 − 1) = 2", "2 × 1 + b = 5 donne b = 3", "x ↦ 0,8x", "x ↦ 1,05x"):
    ecrit(frag, faq, "FAQ")
for v in ("3x − 5", "0,85", "108", "−1,5", "9x", "4x + 60"):
    ok(v not in faq, f"FAQ : « {v} » donnerait une réponse d'exercice")

# ---------------------------------------------------------------- 4. L'outil, comparé à un calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const A = bac.window.OTAffine
const s = (f) => f ? f[0].toString() + '/' + f[1].toString() : null
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map(([v, W]) => {
  const r = A.construire(...v)
  const o = { html: A.resultatHtml(r, W), txt: A.resultatTxt(r) }
  if (r.erreur) { o.erreur = r.erreur; return o }
  o.a = s(r.a); o.b = s(r.b)
  if (r.image) o.image = s(r.image.y)
  if (r.antecedent) o.ant = r.antecedent.tous ? 'tous' : r.antecedent.aucun ? 'aucun' : s(r.antecedent.x)
  return o
})
process.stdout.write(JSON.stringify({ exemples: A.EXEMPLES, out }))
"""
OUTIL = FRONT / "scripts" / "ressources" / "outils" / "fonction-affine.js"


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(OUTIL)], input=json.dumps(cas, ensure_ascii=False),
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def lire(s):
    """Lecture indépendante d'une saisie : décimal (virgule ou point), négatif, fraction."""
    s = re.sub(r"[\s\u202f\u00a0]", "", s).replace("−", "-")
    if not s:
        return None
    m = re.fullmatch(r"([-+]?\d+(?:[.,]\d+)?)(?:/(\+?\d+(?:[.,]\d+)?))?", s)
    if not m:
        return None
    n = F(m.group(1).replace(",", "."))
    if m.group(2) is None:
        return n
    d = F(m.group(2).replace(",", "."))
    return None if d == 0 else n / d


def fr(s):
    n, d = s.split("/")
    return F(int(n), int(d))


def nombre_saisi():
    t = random.random()
    if t < 0.45:
        v = random.randint(-30, 30)
        return str(v), F(v)
    if t < 0.7:
        v = F(random.randint(-3000, 3000), 100)
        txt = f"{float(v):.2f}".rstrip("0").rstrip(".")
        txt = txt.replace(".", random.choice((",", ".")))
        return txt.replace("-", random.choice(("-", "−"))), F(txt.replace(",", ".").replace("−", "-"))
    if t < 0.9:
        n, d = random.randint(-40, 40), random.randint(1, 12)
        return f"{n}/{d}", F(n, d)
    v = random.randint(-10 ** 6, 10 ** 6)
    return str(v), F(v)


random.seed(7)
cas, attendus = [], []
for _ in range(3000):
    (sxa, xa_), (sya, ya_), (sxb, xb_), (syb, yb_) = (nombre_saisi() for _ in range(4))
    if random.random() < 0.08:
        sxb, xb_ = sxa, xa_                       # même abscisse : refus
    if random.random() < 0.08:
        syb, yb_ = sya, ya_                       # fonction constante
    sx0, x0_ = nombre_saisi() if random.random() < 0.7 else ("", None)
    sy0, y0_ = nombre_saisi() if random.random() < 0.7 else ("", None)
    cas.append([[sxa, sya, sxb, syb, sx0, sy0], random.choice((300, 380, 560, 640))])
    attendus.append((xa_, ya_, xb_, yb_, x0_, y0_))
PAGE = [("2", "1", "5", "10", "-1", "0"), ("0", "60", "10", "100", "", ""), ("0", "0", "4", "-6", "-2", ""),
        ("60", "51", "40", "34", "", "34"), ("12", "108", "30", "180", "", "")]
for v in PAGE:
    cas.append([list(v), 560])
    attendus.append(tuple(lire(t) if t else None for t in v))
res = outil(cas)
EXEMPLES, sorties = res["exemples"], res["out"]
nb_graphes = 0
for (v, W), att, r in zip(cas, attendus, sorties):
    xa_, ya_, xb_, yb_, x0_, y0_ = att
    ok("NaN" not in r["html"] + r["txt"] and "undefined" not in r["html"] + r["txt"] and "Infinity" not in r["html"],
       f"outil : texte {v}")
    if xa_ == xb_:
        ok("erreur" in r and ("verticale" in r["erreur"] if ya_ != yb_ else "confondus" in r["erreur"]), f"outil : {v} accepté à tort")
        continue
    if any(abs(t) > 10 ** 9 for t in att if t is not None):
        ok("erreur" in r, f"outil : {v} trop grand accepté")
        continue
    if "erreur" in r:
        ok(False, f"outil : {v} refusé à tort ({r['erreur']})")
        continue
    a_ = (yb_ - ya_) / (xb_ - xa_)
    b_ = ya_ - a_ * xa_
    ok(fr(r["a"]) == a_ and fr(r["b"]) == b_, f"outil : {v} → a = {r['a']}, b = {r['b']} au lieu de {a_}, {b_}")
    if x0_ is not None:
        ok(fr(r.get("image", "0/1")) == a_ * x0_ + b_ and "image" in r, f"outil : image de {x0_} pour {v}")
    else:
        ok("image" not in r, f"outil : image non demandée pour {v}")
    if y0_ is not None:
        if a_ == 0:
            ok(r.get("ant") == ("tous" if y0_ == b_ else "aucun"), f"outil : antécédent (constante) pour {v}")
        else:
            ok(r.get("ant") not in (None, "tous", "aucun") and fr(r["ant"]) == (y0_ - b_) / a_, f"outil : antécédent pour {v}")
    # le dessin : un seul SVG, rien hors du cadre
    svg = re.search(r'<svg class="sr__svg" viewBox="0 0 (\d+) (\d+)"', r["html"])
    ok(svg is not None and r["html"].count("<svg") == 1, f"outil : graphique absent pour {v}")
    if svg:
        nb_graphes += 1
        Wv, Hv = int(svg.group(1)), int(svg.group(2))
        for cx, cy in re.findall(r'<circle class="fa__pt[^"]*" cx="([-\d.]+)" cy="([-\d.]+)"', r["html"]):
            ok(0 <= float(cx) <= Wv and 0 <= float(cy) <= Hv, f"outil : point hors du cadre pour {v}")
        for tx, ty in re.findall(r'<text class="fa__nom" x="([-\d.]+)" y="([-\d.]+)"', r["html"]):
            ok(6 <= float(tx) <= Wv - 6 and 10 <= float(ty) <= Hv, f"outil : nom de point hors du cadre pour {v} ({tx}, {ty})")
        ok(len(re.findall(r'class="fa__nom"', r["html"])) == 2 and r["html"].count('class="fa__droite"') == 1, f"outil : dessin incomplet {v}")
        textes_x = [float(x) for x in re.findall(r'<text class="sr__gx" x="([-\d.]+)"', r["html"])]
        ok(len(textes_x) >= 3 and min(b - a for a, b in zip(textes_x, textes_x[1:])) >= 34, f"outil : graduations serrées pour {v}")
ok(nb_graphes >= 2400, f"seulement {nb_graphes} graphiques contrôlés")
for v in (["", "1", "2", "3", "", ""], ["a", "1", "2", "3", "", ""], ["1/0", "1", "2", "3", "", ""], ["1", "2", "3", "4", "x", ""],
          ["1", "2", "3", "4", "", "1/-2"], ["1,2,3", "1", "2", "3", "", ""], ["2", "1", "2", "5", "", ""], ["2", "3", "2", "3", "", ""],
          ["1", "2", "2000000000", "3", "", ""]):
    r = outil([[v, 560]])["out"][0]
    ok("erreur" in r, f"outil : saisie {v} acceptée")
r = outil([[["1 000", "2", "2 000", "4", "", ""], 560]])["out"][0]
ok(r.get("a") == "1/500", "outil : espace des milliers accepté")
# exemple de la page (Ex3) : l'outil retrouve 3x − 5
ok(sorties[len(cas) - len(PAGE)]["a"] == "3/1" and sorties[len(cas) - len(PAGE)]["b"] == "-5/1", "outil : exercice 3 retrouvé")

# exemples de l'outil : justes, différents des fonctions de la page
FONCTIONS_PAGE = {(F(3), F(-5)), (F(-3, 2), F(0)), (F(85, 100), F(0)), (F(9), F(0)), (F(4), F(60)), (F(0), F(180)),
                  (F(2), F(3)), (F(4, 5), F(0)), (F(21, 20), F(0))}
r_ex = outil([[e[1:], 560] for e in EXEMPLES])["out"]
ok(len(EXEMPLES) >= 5 and "erreur" in r_ex[-1] and all("erreur" not in r for r in r_ex[:-1]), "outil : exemples")
for e_, r in zip(EXEMPLES[:-1], r_ex[:-1]):
    ok((fr(r["a"]), fr(r["b"])) not in FONCTIONS_PAGE, f"outil : l'exemple « {e_[0]} » est une fonction de la page")
ok(r_ex[0]["txt"] == "f(x) = −2x + 3 : a = −2, b = 3. Image de 5 : −7. Antécédent de −1 : 2.", f"outil : premier exemple {r_ex[0]['txt']}")
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'fonction-affine': {" in mjs and "fonctionAffineHtml" in mjs and INFO["outil"] == "fonction-affine", "outil déclaré")
pre = subprocess.run(["node", "--input-type=module", "-e",
                      "import { fonctionAffineHtml } from './scripts/ressources/fonction-affine.mjs'; process.stdout.write(fonctionAffineHtml())"],
                     cwd=FRONT, capture_output=True, text=True, encoding="utf-8")
ok(pre.returncode == 0 and r_ex[0]["html"].split("<figure")[0] in pre.stdout, f"outil : HTML écrit au build {pre.stderr[:300]}")
ok(pre.stdout.count('data-fa-champ=') == 6 and pre.stdout.count("data-fa-exemple=") == len(EXEMPLES), "outil : champs et exemples")

# ---------------------------------------------------------------- 5. Référencement et forme
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs))) and appels == sorted(appels), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
ok([f["nom"] for f in figs] == list(FIG.FIGURES), "ordre des figures : formulaire.md ≠ figures.py")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
    ok(f'"{f["nom"]}":' in src, f"figure absente de figures.py : {f['nom']}")
pngs = {p.stem for p in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
for k in range(1, 5):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l'énoncé")
    ok(re.search(r"\[IMAGE_\d+\]", exo(k).split("[CORRECTION]")[1]) is not None, f"Ex{k} : pas de schéma dans le corrigé")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
ok(re.search(r"## Exercice 4 : Type brevet – .*\n\n\*[^*]*· Type brevet ·", CORPS) is not None, "le dernier exercice doit être type brevet")
ok(CORPS.count("Type brevet") == 3, "« Type brevet » : titre, niveau, tableau")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok(len(niveaux) == 4, "tableau des exercices")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : (Type brevet – )?{re.escape(th.strip())} \{{Collège\}}$", CORPS, re.M) is not None,
       f"Ex{k} : thème du tableau ≠ titre")
nq = 0
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        nq += 1
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    posees = len(re.findall(r"^\d+\. ", txt.split("[CORRECTION]")[0], re.M))
    corrigees = len(re.findall(r"^#### Question ", txt, re.M))
    ok(posees == corrigees, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l'exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
ecrit("Après l’exercice 3, un **outil gratuit**", CORPS, "conseil : place de l'outil")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
ok("’" in TEXTE and "'" not in CORPS, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(r"\b4 exercices\b", INFO["description"]) and re.search(r"\b4 exercices\b", INFO["chapo"]) and INFO["resume"].startswith("4 exercices"),
   "nombre d'exercices annoncé")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées, {nb_identites} identités en x, "
      f"{nb_graphes} graphiques de l'outil), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
