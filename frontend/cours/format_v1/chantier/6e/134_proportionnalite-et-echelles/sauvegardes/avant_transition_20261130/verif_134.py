# -*- coding: utf-8 -*-
"""Vérification de la notion 134 (6e : proportionnalité et échelles).

1. Toutes les égalités et inégalités numériques écrites dans le cours, la fiche et les
   exercices (formules $…$ et $$…$$, chaînes aligned) sont recalculées en rationnels
   exacts (sympy). Les erreurs citées volontairement doivent être fausses.
2. Les réponses des 10 exercices sont recalculées de façon indépendante.
3. Figures : chaque tableau de figures.py est relu ; les tableaux proportionnels ont
   un rapport constant égal au coefficient affiché, les flèches × k / ÷ k sont justes,
   les contre-exemples ne sont pas proportionnels ; plans et cartes dessinés à
   l'échelle (longueurs de la figure = longueurs du plan × U) ; valeurs des corrigés.
4. Structure : 10 exercices (3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse),
   10 gardés + 11 retirés = 21 Id en ligne, chaque corrigé complet, aucune mention du
   brevet, aucun pourcentage (notion 285), pas de « produit en croix », images
   déclarées, exemples du cours différents de ceux des exercices.

    python verif_134.py
"""
import importlib.util
import json
import math
import re
from pathlib import Path

from sympy import Rational, floor

ICI = Path(__file__).resolve().parent
ok, ko = 0, []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        ko.append(msg)


Q = Rational


def d(x):
    """Nombre décimal exact à partir d'une écriture « 2,40 » ou « 2.4 »."""
    return Rational(str(x).replace(",", ".").replace(" ", ""))


# ------------------------------------------------------------------ 1. égalités et inégalités du texte
def latex_vers_python(expr):
    e = expr
    e = e.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\ ", "")
    e = e.replace("\\times", "*").replace("\\div", "/").replace("\\left", "").replace("\\right", "")
    prec = None
    while prec != e:
        prec = e
        e = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace("{", "(").replace("}", ")")
    e = e.replace("&", "").strip()
    return e


ERREURS_VOULUES = set()          # aucune égalité fausse n'est écrite en formule
SUR = re.compile(r"^[0-9.+\-*/() ]+$")
OPS = {"=": lambda u, v: u == v, "\\lt": lambda u, v: u < v, "<": lambda u, v: u < v,
       "\\gt": lambda u, v: u > v, "\\le": lambda u, v: u <= v, "\\neq": lambda u, v: u != v}


def eval_exacte(e):
    e = re.sub(r"(\d+(?:\.\d+)?)", r"Rational('\1')", e)
    return eval(e, {"Rational": Rational})


def relations(texte, ou):
    n = 0
    blocs = re.findall(r"\$\$(.*?)\$\$", texte, flags=re.S)
    reste = re.sub(r"\$\$.*?\$\$", " ", texte, flags=re.S)
    blocs += re.findall(r"\$([^$]+)\$", reste)
    blocs = [p for b in blocs for p in re.split(r"\\q?quad|\\text\{[^}]*\}|\\longrightarrow", b)]
    for b in blocs:
        b = b.replace("\\begin{aligned}", "").replace("\\end{aligned}", "")
        b = " ".join(b.split("\\\\"))
        if "\\ldots" in b or "\\approx" in b:
            continue
        if not re.search(r"=|\\lt|\\gt|\\le|\\neq|<", b):
            continue
        b2 = b.strip()
        morceaux = re.split(r"(=|\\lt|\\gt|\\le|\\neq|<)", b2)
        termes = [latex_vers_python(m) for m in morceaux[0::2]]
        ops = morceaux[1::2]
        if any(not m or not SUR.match(m) or m.lstrip()[0] in "*/" for m in termes):
            continue
        try:
            vals = [eval_exacte(m) for m in termes]
        except Exception as exc:  # noqa: BLE001
            ko.append(f"{ou} : formule illisible « {b2} » ({exc})")
            continue
        n += 1
        for (u, op, v) in zip(vals, ops, vals[1:]):
            check(OPS[op](u, v), f"{ou} : relation fausse « {b2} » -> {vals}")
    return n


def lire(nom):
    """Texte du fichier ; les espaces insécables (unités collées aux nombres) deviennent des espaces."""
    return (ICI / nom).read_text(encoding="utf-8").replace(" ", " ")


cours = lire("cours_136.txt")
fiche = lire("fiche_207.txt")
exos = lire("exercices.txt")
n_rel = relations(cours, "cours") + relations(fiche, "fiche") + relations(exos, "exercices")
check(n_rel >= 120, f"trop peu de relations contrôlées ({n_rel})")
print(f"égalités et inégalités recalculées dans les textes : {n_rel}")

# Test de mutation : une égalité fausse doit être détectée.
avant = len(ko)
relations(r"$3 \times 2{,}70 = 8{,}20$", "mutation")
check(len(ko) == avant + 1, "le contrôle des relations ne détecte pas une égalité fausse")
if len(ko) == avant + 1:
    ko.pop()


# ------------------------------------------------------------------ 2. réponses des exercices
def proportionnel(xs, ys):
    """Vrai si ys = k × xs avec le même k pour toutes les colonnes ; renvoie (bool, rapports)."""
    r = [Q(y) / Q(x) for x, y in zip(xs, ys)]
    return len(set(r)) == 1, r


def bloc(id_):
    m = re.search(r"=== [^\n]*\nId: %s\n(.*?)\n===\n" % id_, exos, flags=re.S)
    check(m is not None, f"bloc {id_} introuvable")
    return m.group(0) if m else ""


def contient(id_, *morceaux):
    b = bloc(id_)
    for m in morceaux:
        check(m in b, f"{id_} : « {m} » absent du corrigé")


# 3357 : reconnaître
tom = d("3.20")
check(2 * tom == d("6.40") and 4 * tom == d("12.80") and 4 * tom == 2 * (2 * tom), "3357 Q1 tomates")
taxi = lambda km: 4 + 2 * km  # noqa: E731
check(taxi(1) == 6 and taxi(2) == 8 and taxi(2) != 2 * taxi(1), "3357 Q2 taxi")
check(Q(128, 100) != 2 * 1, "3357 Q3 taille")
p, r = proportionnel([2, 5, 8], [3, d("7.5"), 12])
check(p and r[0] == d("1.5"), "3357 Q4 stylos proportionnels à 1,50")
p, r = proportionnel([1, 6, 12], [d("1.2"), 6, d("10.8")])
check(not p and r == [d("1.2"), 1, d("0.9")] and 6 * d("1.2") == d("7.2"), "3357 Q5 bouteilles")
contient(3357, "$1{,}50$ €", "= 7{,}20$ €")

# 3359 : croissants (4 pour 3,60 €), sans prix unitaire
c4 = d("3.60")
prix_c = lambda n: c4 * n / 4  # noqa: E731
check(prix_c(8) == 2 * c4 == d("7.2") and prix_c(12) == 3 * c4 == d("10.8"), "3359 Q1")
check(prix_c(2) == c4 / 2 == d("1.8"), "3359 Q2")
check(prix_c(14) == prix_c(12) + prix_c(2) == d("12.6"), "3359 Q3")
check(prix_c(10) == 9 and d("7.2") + d("1.8") == 9, "3359 Q4 : 10 croissants pour 9 €")
check(prix_c(6) == d("5.4") and c4 + 2 == d("5.6") and prix_c(6) != d("5.6"), "3359 Q5 erreur de Lucie")
contient(3359, "$12{,}60$ €", "$10$ croissants", "$5{,}40$ €")

# 3362 : classeurs (5 pour 13,50 €)
u = d("13.5") / 5
check(u == d("2.7") and 3 * u == d("8.1") and 7 * u == d("18.9"), "3362 Q1-Q2")
nmax = int(floor(Q(30) / u))
check(nmax == 11 and 11 * u == d("29.7") and 12 * u == d("32.4") and 30 - 11 * u == d("0.3"), "3362 Q4")
contient(3362, "$11$ classeurs", "$0{,}30$ €")

# 3363 : clémentines (2 kg pour 5,60 €)
k = d("5.6") / 2
check(k == d("2.8"), "3363 prix au kilo")
for m, pr in ((4, "11.2"), (1, "2.8"), ("0.5", "1.4"), (7, "19.6"), ("2.5", "7")):
    check(d(m) * k == d(pr), f"3363 : {m} kg -> {pr} €")
check(d("11.2") + d("5.6") + d("2.8") == d("19.6"), "3363 Q3 addition")
check(Q(28) / k == 10 and 5 * d("5.6") == 28, "3363 Q5 : 10 kg")
check(d("5.6") + d("0.5") == d("6.1"), "3363 erreur citée (6,10 €)")
contient(3363, "$2{,}80$ € le kilo", "$10$ kg")

# 3356 : recette pour 6 personnes
rec = {"chocolat": 180, "oeufs": 3, "sucre": 120, "beurre": 90, "farine": 60}
for nb in (2, 4, 10):
    q = {i: Q(v) * nb / 6 for i, v in rec.items()}
    check(all(x == int(x) for x in q.values()), f"3356 : quantités entières pour {nb} personnes")
    b = bloc(3356)
    for i, v in q.items():
        motif = f"${int(v)}$ g de {i}" if i not in ("oeufs",) else f"${int(v)}$ œuf"
        if i == "oeufs":
            check(motif in b, f"3356 : {nb} personnes, œufs = {v}")
check({i: Q(v) * 2 / 6 for i, v in rec.items()} == {"chocolat": 60, "oeufs": 1, "sucre": 40, "beurre": 30, "farine": 20}, "3356 Q1")
check({i: Q(v) * 10 / 6 for i, v in rec.items()} == {"chocolat": 300, "oeufs": 5, "sucre": 200, "beurre": 150, "farine": 100}, "3356 Q3")
check(Q(90, 6) == 15 and Q(75) / 15 == 5, "3356 Q4 : 5 personnes")
contient(3356, "$300$ g de chocolat, $5$ œufs, $200$ g de sucre, $150$ g de beurre et $100$ g de farine", "$5$ personnes au maximum")

# 3364 : carte, 1 cm -> 500 m
cm = [3, d("2.4"), d("4.6")]
reel = [c * 500 for c in cm]
check(reel == [1500, 1200, 2300] and sum(reel) == 5000 and sum(cm) == 10, "3364 Q2-Q3")
check(Q(3500) / 500 == 7 and 500 * 100 == 50000, "3364 Q4-Q5")
contient(3364, r"$VC = 1\,500$ m", r"$\dfrac{1}{50\,000}$", "$7$ cm sur la carte")

# 3366 : plan 1/200
e = Q(200, 100)
check(e == 2 and 9 * e == 18 and 6 * e == 12 and 3 * e == 6 and 2 * e == 4 and d("1.5") * e == 3, "3366 Q1-Q3")
check(Q(3) / e == d("1.5") and d("2.4") / e == d("1.2"), "3366 Q4")
check(2 * (18 + 12) == 60 and 2 * (9 + 6) * e == 60, "3366 Q5")
contient(3366, "$18$ m sur $12$ m", "$1{,}5$ cm sur $1{,}2$ cm", "$60$ m de grillage")

# 3376 : riz
kg = {"500g": 2 * d("1.3"), "2kg": d("4.8") / 2, "vrac": d("2.5")}
check(kg == {"500g": d("2.6"), "2kg": d("2.4"), "vrac": d("2.5")}, "3376 Q1")
check(min(kg, key=kg.get) == "2kg", "3376 Q2")
check(4 * d("1.3") == d("5.2") and d("5.2") != d("4.8"), "3376 Q3")
achats = {"a": 3 * d("2.5"), "b": 6 * d("1.3"), "c": d("4.8") + 2 * d("1.3"), "d": d("4.8") + d("2.5")}
check(achats == {"a": d("7.5"), "b": d("7.8"), "c": d("7.4"), "d": d("7.3")}, "3376 Q4 prix")
check(min(achats, key=achats.get) == "d", "3376 Q4 le moins cher")
# chaque achat fait bien 3 kg
check(3 == 6 * Q(1, 2) == 2 + 2 * Q(1, 2) == 2 + 1, "3376 : chaque achat fait 3 kg")
contient(3376, "L'achat d) est le moins cher : $7{,}30$ €")

# 3369 : 4 km en 15 min
v = Q(4, 15)                         # km par minute
dist = lambda mn: v * mn             # noqa: E731
check([dist(t) for t in (30, 45, 60, 90)] == [8, 12, 16, 24], "3369 Q1-Q3")
check(Q(20) / v == 75 and Q(28) / v == 105, "3369 Q4-Q5 durées (75 et 105 min)")
dep = 9 * 60 + 40
check(dep + 105 == 11 * 60 + 25 and dep + 105 + 20 == 11 * 60 + 45, "3369 heures d'arrivée")
check(Q(3, 2) * 60 == 90 and d("1.30") * 60 != 90, "3369 erreur 1 h 30 = 1,5 h")
contient(3369, "$16$ kilomètres par heure", "$1$ h $15$ min", "$11$ h $25$", "$11$ h $45$")

# 3375 : citronnade
f6 = Q(48, 8)
check(f6 == 6 and 6 * 6 == 36 and 6 * 120 == 720 and 6 * d("1.5") == 9, "3375 Q1")
filets = Q(36, 4)
cit = filets * d("1.8")
suc = Q(720, 1000) * d("1.5")
check(filets == 9 and cit == d("16.2") and suc == d("1.08") and cit + suc == d("17.28"), "3375 Q2")
check(d("1.5") / 10 == d("0.15") and 7 * d("0.15") == d("1.05") and d("0.15") / 5 == d("0.03"), "3375 Q2 sucre par étapes")
ben = lambda n: n * d("0.6") - (Q(n, 8) * 6 / 4 * d("1.8") + Q(n, 8) * 120 / 1000 * d("1.5")) - 5  # noqa: E731
check(ben(48) == d("6.52") and ben(96) == d("18.04") and ben(96) != 2 * ben(48) and 2 * ben(48) == d("13.04"), "3375 Q3-Q4")
check(Q(96, 8) * 6 == 72 and Q(72, 4) == 18 and 18 * d("1.8") + d("1.44") * d("1.5") == d("34.56"), "3375 Q4 détail")
check(d("6.5") * 4 == 26 and Q(3, 4) == d("0.75") and Q(2, 4) == d("0.5"), "3375 Q5")
contient(3375, "$6{,}52$ €", "$18{,}04$ €", "$26$ m du portail", "$0{,}75$ cm sur $0{,}5$ cm")

# Cours et fiche : valeurs
check(2 * d("2.4") == d("4.8") and 3 * d("2.4") == d("7.2") and 5 * d("2.4") == 12, "cours : pommes")
check(proportionnel([2, 3, 5], [d("2.2"), d("3.3"), d("5.5")])[0], "cours : baguettes proportionnelles")
check(10 + 3 == 13 and 10 + 2 * 3 == 16 and 16 != 2 * 13, "cours : piscine")
check(4 * d("1.2") == d("4.8"), "cours : lot de gâteaux")
check(d("4.5") * 2 == 9 and d("4.5") / 3 == d("1.5") and d("4.5") + d("1.5") == 6, "cours : fromage")
check(d("2.7") / 6 == d("0.45") and 10 * d("0.45") == d("4.5") and 14 * d("0.45") == d("6.3"), "cours : yaourts")
check(Q(72, 2) == 36 and 72 + 36 == 108 and Q(72, 10) * 15 == 108, "cours : cinéma")
check(Q(5, 2) == d("2.5") and 2 * 5 + d("2.5") == d("12.5"), "cours : marcheur")
check(6 * 20 == 120 and Q(50, 20) == d("2.5") and 20 * 100 == 2000, "cours : parc")
check(d("1.5") * 2 == 3, "cours : fourmi")


# ------------------------------------------------------------------ 3. figures
spec = importlib.util.spec_from_file_location("fig134", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
F = fig.FIGURES


def cellules(nom):
    """Valeurs des cases d'un tableau (dans l'ordre d'écriture) : liste de Rational."""
    vals = re.findall(r"\\node\[text=[^\]]*\] at \([^)]*\) \{\$([0-9{},\\ ]+)\$\};", F[nom])
    return [d(v.replace("{,}", ",").replace("\\,", "")) for v in vals]


def lignes(nom, ncol):
    c = cellules(nom)
    return [c[i:i + ncol] for i in range(0, len(c), ncol)]


def fleches(nom):
    return re.findall(r"\{\$\\(times|div) ([0-9{},]+)\$\}", F[nom])


def verifier_tableau(nom, ncol, coef=None, prop=True):
    L = lignes(nom, ncol)
    x, y = L[0], L[1]
    p, r = proportionnel(x, y)
    check(p == prop, f"{nom} : proportionnalité attendue = {prop}, rapports {r}")
    if coef is not None:
        check(p and r[0] == d(coef), f"{nom} : coefficient {coef} ≠ {r}")
    return L


verifier_tableau("cours_pommes", 4, "2.4")
verifier_tableau("cours_fromage", 4, "0.015")
verifier_tableau("cours_yaourts", 4, "0.45")
L = verifier_tableau("ex3357_stylos", 3, "1.5")
check(L[2] == [d("1.5")] * 3, "ex3357_stylos : 3e ligne")
L = verifier_tableau("ex3357_bouteilles", 3, prop=False)
check(L[2] == [y / x for x, y in zip(L[0], L[1])], "ex3357_bouteilles : prix unitaires")
verifier_tableau("ex3359_corrige", 5, "0.9")
verifier_tableau("ex3362_corrige", 4, "2.7")
verifier_tableau("ex3363_corrige", 4, "2.8")
verifier_tableau("ex3356_corrige", 4, "30")
verifier_tableau("ex3369_corrige", 5, Q(4, 15))


# Flèches entre colonnes : (figure, ncol, [(i, j, op, k)]) — op appliqué à la 1re ligne
def verifier_fleches(nom, ncol, attendu):
    L = lignes(nom, ncol)
    fl = fleches(nom)
    for (i, j, op, kk) in attendu:
        k_ = d(kk)
        for ligne in L[:2]:
            res = ligne[i] * k_ if op == "times" else ligne[i] / k_
            check(res == ligne[j], f"{nom} : flèche {op} {kk} de la colonne {i} à {j}")
        check((op, kk.replace(".", "{,}")) in fl, f"{nom} : flèche {op} {kk} non dessinée")


verifier_fleches("cours_fromage", 4, [(1, 0, "times", "2"), (1, 2, "div", "3")])
verifier_fleches("cours_yaourts", 4, [(0, 1, "div", "6"), (1, 2, "times", "10")])
verifier_fleches("ex3359_corrige", 5, [(1, 0, "div", "2"), (1, 2, "times", "2"), (1, 3, "times", "3")])
verifier_fleches("ex3362_corrige", 4, [(0, 1, "div", "5"), (1, 2, "times", "3"), (1, 3, "times", "7")])
verifier_fleches("ex3363_corrige", 4, [(0, 1, "times", "2"), (0, 2, "div", "2"), (2, 3, "div", "2")])
verifier_fleches("ex3356_corrige", 4, [(0, 1, "div", "3"), (1, 2, "times", "2")])
verifier_fleches("ex3369_corrige", 5, [(0, 1, "times", "2"), (0, 2, "times", "3"), (0, 3, "times", "4")])
# colonnes obtenues par addition
L = lignes("cours_fromage", 4)
check(L[0][3] == L[0][1] + L[0][2] and L[1][3] == L[1][1] + L[1][2], "cours_fromage : 400 = 300 + 100")
L = lignes("ex3359_corrige", 5)
check(L[0][4] == L[0][3] + L[0][0] and L[1][4] == L[1][3] + L[1][0], "ex3359 : 14 = 12 + 2")
L = lignes("ex3356_corrige", 4)
check(L[0][3] == L[0][0] + L[0][2] and L[1][3] == L[1][0] + L[1][2], "ex3356 : 10 = 6 + 4")
L = lignes("ex3369_corrige", 5)
check(L[0][4] == L[0][3] + L[0][1] and L[1][4] == L[1][3] + L[1][1], "ex3369 : 90 = 60 + 30")
# coefficients latéraux affichés
for nom, kk in (("cours_pommes", "2{,}40"), ("cours_yaourts", "0{,}45"), ("ex3357_stylos", "1{,}50"),
                ("ex3362_corrige", "2{,}70"), ("ex3363_corrige", "2{,}80")):
    check(r"$\times %s$" % kk in F[nom], f"{nom} : coefficient affiché")
# un énoncé ne contient pas de vert ; un corrigé de tableau contient du vert
for nom in F:
    if nom.endswith("_enonce") or nom.endswith("_recette") or nom.startswith("cours_"):
        check("otGreenDark" not in F[nom] or nom == "cours_parc", f"{nom} : réponse en vert dans une figure d'énoncé ou de cours")
for nom in ("ex3359_corrige", "ex3362_corrige", "ex3363_corrige", "ex3356_corrige", "ex3369_corrige",
            "ex3364_corrige", "ex3366_corrige", "ex3376_corrige", "ex3375_corrige"):
    check("otGreenDark" in F[nom], f"{nom} : pas d'élément vert")
check("otGreenDark" not in F["cours_parc"], "cours_parc : vert inattendu")


# Plans et cartes à l'échelle : longueurs relues dans le TikZ
def rect_dims(code):
    return [(abs(float(a) - float(c)), abs(float(b) - float(e_)))
            for a, b, c, e_ in re.findall(r"\\draw\[otNavy,line width=[0-9.]+pt\] \(([-0-9.]+),([-0-9.]+)\) rectangle \(([-0-9.]+),([-0-9.]+)\);", code)]


def proche(a, b, tol=2e-3):
    return abs(a - b) < tol


U = .9
dims = rect_dims(F["cours_parc"])
check(any(proche(w, 6 * U) and proche(h, 4 * U) for w, h in dims), "cours_parc : parc 6 cm sur 4 cm")
check("ellipse (%.3f and" % (2.5 * U / 2) in F["cours_parc"], "cours_parc : étang de 2,5 cm")
check(re.search(r"rectangle \(%.3f,-1\.360\)" % U, F["cours_parc"]) is not None, "cours_parc : barre d'échelle de 1 cm")

U = .6
for nom in ("ex3366_enonce", "ex3366_corrige"):
    dims = rect_dims(F[nom])
    check(any(proche(w, 9 * U) and proche(h, 6 * U) for w, h in dims), f"{nom} : jardin 9 × 6 cm")
    check(any(proche(w, 3 * U) and proche(h, 2 * U) for w, h in dims), f"{nom} : potager 3 × 2 cm")
    check("circle (%.3f)" % (1.5 * U / 2) in F[nom], f"{nom} : bassin 1,5 cm")
m = re.search(r"\\draw\[otGreenDark,line width=1pt\] \(([-0-9.]+),([-0-9.]+)\) rectangle \(([-0-9.]+),([-0-9.]+)\);", F["ex3366_corrige"])
check(m is not None and proche(float(m.group(3)) - float(m.group(1)), 1.5 * U) and proche(float(m.group(4)) - float(m.group(2)), 1.2 * U),
      "ex3366_corrige : abri 1,5 cm × 1,2 cm sur le plan")

U = .78
for nom in ("ex3364_enonce", "ex3364_corrige"):
    m = re.search(r"\\draw\[otOrange!85!black,line width=1.5pt,line join=round\] (.*?);", F[nom])
    pts = [tuple(map(float, p)) for p in re.findall(r"\(([-0-9.]+),([-0-9.]+)\)", m.group(1))]
    longs = [math.dist(a, b) / U for a, b in zip(pts, pts[1:])]
    check(all(abs(x - y) < 5e-3 for x, y in zip(longs, (3, 2.4, 4.6))), f"{nom} : tronçons à l'échelle {longs}")

U = .62
for nom in ("ex3375_enonce", "ex3375_corrige"):
    m = re.search(r"dash pattern=on 3pt off 2pt\] \(([-0-9.]+),([-0-9.]+)\) -- \(([-0-9.]+),([-0-9.]+)\);", F[nom])
    lg = math.dist((float(m.group(1)), float(m.group(2))), (float(m.group(3)), float(m.group(4)))) / U
    check(abs(lg - 6.5) < 5e-3, f"{nom} : PS = {lg} cm au lieu de 6,5 cm")
m = re.search(r"\\draw\[otGreenDark,line width=.9pt\] \(([-0-9.]+),([-0-9.]+)\) rectangle \(([-0-9.]+),([-0-9.]+)\);", F["ex3375_corrige"])
check(m is not None and proche(float(m.group(3)) - float(m.group(1)), .75 * U) and proche(float(m.group(4)) - float(m.group(2)), .5 * U),
      "ex3375_corrige : stand 0,75 × 0,5 cm")
for nom, txt in (("ex3364_enonce", "500 m"), ("ex3375_enonce", "4 m"), ("cours_parc", "20 m")):
    check("{%s}" % txt in F[nom], f"{nom} : échelle graphique « {txt} »")
# énoncés sans la réponse
for nom, interdit in (("ex3364_enonce", r"1\,500"), ("ex3366_enonce", "$18$"), ("ex3375_enonce", "26"),
                      ("ex3376_enonce", "7{,}30")):
    check(interdit not in F[nom], f"{nom} : la réponse « {interdit} » apparaît dans l'énoncé")
# barres 3376 : valeurs = prix calculés
vals = re.findall(r"\{\$(7\{,\}[0-9]0)\$ €\}", F["ex3376_corrige"])
check([d(v.replace("{,}", ",")) for v in vals] == [achats[k] for k in "abcd"], f"ex3376_corrige : barres {vals}")
# recettes
check(all(s in F["ex3356_recette"] for s in (r"$180$ g", r"$3$", r"$120$ g", r"$90$ g", r"$60$ g")), "recette du gâteau")
check(all(s in F["ex3375_recette"] for s in (r"$6$", r"$120$ g", r"$1{,}5$ L", "pour 8 verres")), "recette de la citronnade")


# ------------------------------------------------------------------ 4. structure
blocs = re.findall(r"=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)\n===\n", exos, flags=re.S)
check(len(blocs) == 10, f"{len(blocs)} exercices au lieu de 10")
types = [t.split(" - ")[0] for t, _, _, _ in blocs]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"], f"progression {types}")
titres = [t for t, _, _, _ in blocs]
check(len(set(titres)) == 10, "titres en double")
gardes = {int(i) for _, i, _, _ in blocs}
retires = {int(l.split()[0]) for l in (ICI / "exercices_retires.txt").read_text(encoding="utf-8").splitlines()
           if l.strip() and not l.startswith("#")}
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
en_ligne = {e["id"] for e in meta["exercices"]}
check(len(retires) == 11 and not (gardes & retires) and gardes == en_ligne and not (retires & en_ligne),
      "les 10 gardés doivent être en ligne et les 11 retirés n'y être plus")
for titre, id_, diff, corps in blocs:
    check(diff in ("easy", "medium", "hard"), f"{id_} : difficulté {diff}")
    parties = re.split(r"\n(Étapes|Solution):\n", corps)
    check(len(parties) == 5, f"{id_} : rubriques Énoncé / Étapes / Solution")
    if len(parties) != 5:
        continue
    enonce, etapes, solution = parties[0].strip().removeprefix("Énoncé:"), parties[2], parties[4]
    nq = len(re.findall(r"^\d+\. ", enonce, flags=re.M))
    check(nq >= 3, f"{id_} : moins de 3 questions")
    check(len(re.findall(r"^## Question \d+ :", etapes, flags=re.M)) == nq, f"{id_} : une partie de corrigé par question")
    check(etapes.count("::: methode") >= nq and etapes.count("::: resultat") >= nq, f"{id_} : méthode et résultat à chaque question")
    check("::: attention" in etapes or "::: retenir" in etapes, f"{id_} : ni erreur fréquente ni « À retenir »")
    check(len(re.findall(r"^\d+\. ", solution, flags=re.M)) == nq, f"{id_} : solution courte incomplète")
    for t in (enonce, etapes, solution):
        check(t.lstrip().startswith("<!-- optitab:1 -->"), f"{id_} : marqueur v1 manquant")
tout = cours + fiche + exos
check("brevet" not in tout.lower(), "mention du brevet")
check("%" not in tout and "pourcentage" not in tout.lower(), "pourcentage : notion 285")
check("produit en croix" not in tout.lower(), "produit en croix (non enseigné en 6e)")

# images : chaque [IMAGE_n] est déclarée, et chaque déclaration est utilisée
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
imgs = ICI / "figures" / "images"


def images_de(texte):
    return {m for m in re.findall(r"^\[IMAGE_(\d+)\]$", texte, flags=re.M)}


check(images_de(cours) == set(corr["cours"]["136"]), "cours : images déclarées")
check(images_de(fiche) == set(corr["fiches"]["207"]), "fiche : images déclarées")
for _, id_, _, corps in blocs:
    check(images_de(corps) == set(corr["exercices"].get(id_, {})), f"{id_} : images déclarées")
for zone in corr.values():
    for places in zone.values():
        for e_ in places.values():
            check((imgs / e_["fichier"]).exists(), f"image absente : {e_['fichier']}")
            check(len(e_["alt"]) >= 15, f"alt trop court : {e_['fichier']}")

# exemples du cours différents de ceux des exercices
for mot in ("pommes", "fromage", "yaourt", "baguette", "piscine", "cinéma", "marcheur", "parc", "fourmi"):
    check(re.search(r"\b%ss?\b" % mot, exos.lower()) is None,
          f"l'exemple du cours « {mot} » réapparaît dans les exercices")
for mot in ("tomate", "croissant", "classeur", "clémentine", "chocolat", "riz", "vélo", "citron"):
    check(mot not in cours.lower(), f"l'exemple d'exercice « {mot} » apparaît dans le cours")

print(f"contrôles : {ok + len(ko)} ; réussis : {ok} ; échecs : {len(ko)}")
for m in ko:
    print("  ÉCHEC :", m)
raise SystemExit(1 if ko else 0)
