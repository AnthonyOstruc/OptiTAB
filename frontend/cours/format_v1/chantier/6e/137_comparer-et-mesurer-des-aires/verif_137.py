# -*- coding: utf-8 -*-
"""Vérification de la notion 137 (6e : comparer et mesurer des aires).

1. Toutes les égalités et inégalités numériques écrites dans le cours, la fiche et les
   exercices (formules $…$ et $$…$$, chaînes aligned) sont recalculées en rationnels
   exacts (sympy) ; test de mutation (une égalité fausse doit être détectée).
2. Les réponses des 10 exercices sont recalculées de façon indépendante et retrouvées
   dans les corrigés.
3. Figures (DONNEES de figures/figures.py) : aires par la formule du lacet, comptage
   des carreaux entiers et des demi-carreaux (chaque morceau est bien DANS la figure,
   et leur aire totale est celle de la figure, donc ils la pavent), dominos et grands
   carrés qui pavent S, périmètres des figures sur quadrillage, calque de C inclus dans
   D, découpages-recollements de même aire, plans et murs cohérents avec l'énoncé,
   textes des figures égaux aux réponses.
4. Structure : 10 exercices (3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse),
   10 gardés + 11 retirés = 21 Id en ligne, corrigés complets (méthode, étape,
   résultat, erreur fréquente), aucune mention du brevet, rien hors programme de 6e
   (pas de formule du triangle ni du disque, pas de conversion m² -> cm² directe, pas
   de tableau de conversion), exemples du cours différents de ceux des exercices.

    python verif_137.py
"""
import importlib.util
import json
import re
from pathlib import Path

from sympy import Rational, Polygon, Point, Segment

ICI = Path(__file__).resolve().parent
ok, ko = 0, []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        ko.append(msg)


def d(x):
    return Rational(str(x).replace(",", ".").replace(" ", ""))


# ------------------------------------------------------------------ 1. égalités et inégalités du texte
def latex_vers_python(expr):
    e = expr
    e = re.sub(r"\\ ?\\text\{[^{}]*\}\^2", "", e)          # unités d'aire écrites en formule
    e = re.sub(r"\\ ?\\text\{[^{}]*\}", "", e)
    e = e.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\ ", "")
    e = e.replace("\\times", "*").replace("\\div", "/").replace("\\left", "").replace("\\right", "")
    prec = None
    while prec != e:
        prec = e
        e = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace("{", "(").replace("}", ")")
    e = e.replace("&", "").strip()
    return e


SUR = re.compile(r"^[0-9.+\-*/() ]+$")
OPS = {"=": lambda u, v: u == v, "<": lambda u, v: u < v, "\\lt": lambda u, v: u < v,
       "\\gt": lambda u, v: u > v, "\\le": lambda u, v: u <= v, "\\neq": lambda u, v: u != v}


def eval_exacte(e):
    e = re.sub(r"(\d+(?:\.\d+)?)", r"Rational('\1')", e)
    return eval(e, {"Rational": Rational})


def relations(texte, ou):
    """Recalcule chaque relation entre deux membres numériques consécutifs."""
    n = 0
    blocs = re.findall(r"\$\$(.*?)\$\$", texte, flags=re.S)
    reste = re.sub(r"\$\$.*?\$\$", " ", texte, flags=re.S)
    blocs += re.findall(r"\$([^$]+)\$", reste)
    blocs = [p for b in blocs for p in re.split(r"\\q?quad|\\longrightarrow", b)]
    for b in blocs:
        b = b.replace("\\begin{aligned}", "").replace("\\end{aligned}", "")
        lignes = b.split("\\\\")
        # chaîne aligned : « a &= b \\ &= c » -> a = b = c
        b = " ".join(lignes)
        if "\\approx" in b:
            continue
        morceaux = re.split(r"(=|\\lt|\\gt|\\le|\\neq|<)", b)
        bruts = morceaux[0::2]
        unites = [re.findall(r"\\text\{([^{}]*)\}", m) for m in bruts]
        termes = [latex_vers_python(m) for m in bruts]
        ops = morceaux[1::2]
        for k, (u, op, v) in enumerate(zip(termes, ops, termes[1:])):
            if not u or not v or not SUR.match(u) or not SUR.match(v):
                continue
            if unites[k] and unites[k + 1] and unites[k] != unites[k + 1]:
                continue  # conversion (1 dm² = 100 cm²) : contrôlée à part
            try:
                a, c = eval_exacte(u), eval_exacte(v)
            except Exception as exc:  # noqa: BLE001
                ko.append(f"{ou} : formule illisible « {b.strip()} » ({exc})")
                continue
            n += 1
            check(OPS[op](a, c), f"{ou} : relation fausse « {u} {op} {v} » dans « {b.strip()} »")
    return n


def lire(nom):
    return (ICI / nom).read_text(encoding="utf-8").replace("\u00a0", " ")


cours = lire("cours_145.txt")
fiche = lire("fiche_209.txt")
exos = lire("exercices.txt")
n_rel = relations(cours, "cours") + relations(fiche, "fiche") + relations(exos, "exercices")
check(n_rel >= 150, f"trop peu de relations contrôlées ({n_rel})")
print(f"égalités et inégalités recalculées dans les textes : {n_rel}")

avant = len(ko)
relations(r"$4 \times 3{,}5 = 15$", "mutation")
relations(r"$$\begin{aligned} 13 - 1{,}89 &= 11{,}11 \\ &= 9{,}9 \end{aligned}$$", "mutation")
check(len(ko) == avant + 2, "le contrôle des relations ne détecte pas une égalité fausse")
del ko[avant:]


# ------------------------------------------------------------------ 2. réponses des exercices
def bloc(id_):
    m = re.search(r"=== [^\n]*\nId: %s\n(.*?)\n===\n" % id_, exos + "\n", flags=re.S)
    check(m is not None, f"bloc {id_} introuvable")
    return m.group(0) if m else ""


def contient(id_, *morceaux):
    b = bloc(id_)
    for m in morceaux:
        check(m in b, f"{id_} : « {m} » absent")


def solution(id_):
    b = bloc(id_)
    return b.split("Solution:", 1)[1] if "Solution:" in b else ""


# 3399 : quadrillage (vérifié aussi par les figures)
contient(3399, "$7$ cm²", "$4 + 1 = 5$", "$4 + 2 = 6$", r"$3 \times 2 = 6$", "$B < C = D < A$")

# 3402 : unités u, v (2u), w (4u), t (u/2)
S = 4 + 4 + 2 + 2
check(S == 12 and S / Rational(2) == 6 and S / Rational(4) == 3 and S * 2 == 24 and 9 * 2 == 18, "3402 mesures")
contient(3402, r"$12\,u$", r"$6\,v$", r"$3\,w$", r"$24\,t$", r"$9 \times 2 = 18\,u$")

# 3401 : conversions (facteur 100 entre unités voisines)
conv = [(d(4) * 100, 400), (d("2.6") * 100, 260), (d("0.45") * 100, 45), (d(850) / 100, d("8.5")),
        (d(37) / 100, d("0.37")), (d(7) / 100, d("0.07"))]
for k, (a, b) in enumerate(conv):
    check(a == b, f"3401 conversion {k}")
check(5 * 100 == 500 and 5 * 10 == 50, "3401 erreur de Yanis")
check(d("2.8") * 100 == 280 and d("2.95") * 100 == 295 and 280 < 295 < 305, "3401 rangement")
# ordres de grandeur annoncés (valeurs réelles approchées)
check(3 * 2 == 6, "3401 timbre 3 cm x 2 cm")
check(abs(Rational(105 * 68) - 7000) < 200, "3401 terrain de football ~ 7 000 m²")
contient(3401, "a) $6$ cm² ; b) $4$ dm² ; c) $7\\,000$ m² ; d) $105$ km² ; e) $2$ mm²",
         "a) $400$ cm² ; b) $260$ dm² ; c) $45$ cm² ; d) $8{,}5$ dm² ; e) $0{,}37$ m² ; f) $0{,}07$ dm²")

# 3404 : formules
check(7 * 4 == 28 and 6 * 6 == 36 and d("3.5") * d("2.4") == d("8.4"), "3404 Q2-Q3")
check(15 * 6 == 90 and Rational(90, 100) == d("0.9") and d("1.5") * d("0.6") == d("0.9"), "3404 Q4")
check(Rational(45, 9) == 5 and 7 * 7 == 49, "3404 Q5-Q6")
contient(3404, "$28$ cm²", "$36$ cm²", "$8{,}4$ m²", "$0{,}9$ m²", "$5$ cm", "$7$ cm")

# 3406 : terrasse en L et cadre
B, Lg, R, T = 11, 7, 3, 5
H, V = B - T, Lg - R
check((H, V) == (6, 4), "3406 longueurs manquantes")
check(B * R + T * V == 53 and B * Lg - H * V == 53, "3406 aire du L par les deux méthodes")
check(30 * 24 - 22 * 16 == 368 and (30 - 22) == (24 - 16) == 8, "3406 cadre (bords de 4 cm)")
contient(3406, "$33 + 20 = 53$", "$77 - 24 = 53$", "$720 - 352 = 368$")

# 3411 : voir figures ; réponses
contient(3411, "| Aire (en cm²) | $12$ | $12$ | $10$ | $8$ |", "| Périmètre (en cm) | $14$ | $16$ | $14$ | $18$ |")

# 3417 : carrelage
check(4 * d("3.5") == 14 and 14 * 100 == 1400 and 5 * 5 == 25 and Rational(1400, 25) == 56, "3417 Q1-Q3")
check(Rational(400, 50) == 8 and Rational(350, 50) == 7 and 7 * 8 == 56, "3417 Q4")
boites = next(n for n in range(1, 20) if 10 * n >= 56)
check(boites == 6 and 10 * boites - 56 == 4 and boites * d("18.90") == d("113.40"), "3417 Q5")
contient(3417, "$6$ boîtes", "$4$ carreaux", "$113{,}40$ €")

# 3403 : mur
mur = 5 * d("2.6")
porte = d("0.9") * d("2.1")
fen = d("1.2") * 1
peindre = mur - porte - fen
check(mur == 13 and porte == d("1.89") and fen == d("1.2") and peindre == d("9.91"), "3403 Q1-Q3")
check(9 * 21 == 189, "3403 porte en dm²")
deux = 2 * peindre
pots = next(n for n in range(1, 20) if 5 * n >= deux)
check(deux == d("19.82") and pots == 4 and 3 * 5 < deux and pots * d("23.50") == 94, "3403 Q4-Q5")
contient(3403, "$4$ pots", "$94$ €", "$9{,}91$ m²")

# 3400 : jardin
jardin, potager, massif = 12 * 8, 5 * 3, 8
pelouse = jardin - potager - massif
sachets = next(n for n in range(1, 20) if 20 * n >= pelouse)
check(jardin == 96 and pelouse == 73 and sachets == 4, "3400 Q1-Q5")
check(15 * 100 == 1500 and Rational(1500, 25) == 60 and (50 // 5) * (30 // 5) == 60, "3400 Q6 salades")
check(d("7.5") * 2 == 15 and 2 * (5 + 3) == 16 and 2 * (d("7.5") + 2) == 19, "3400 Q7")
contient(3400, "$73$ m²", "$4$ sachets", "$60$ salades", "$19$ m de bordure")

# 3398 : comparaisons (voir figures)
contient(3398, "**même aire**", "**plus petite**", "Noé a **tort**")

# ------------------------------------------------------------------ 3. figures
spec = importlib.util.spec_from_file_location("fig137", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
DON, FIG = fig.DONNEES, fig.FIGURES


def R_(p):
    return (Rational(str(p[0])), Rational(str(p[1])))


def aire(pts):
    s = 0
    pts = [R_(p) for p in pts]
    for k in range(len(pts)):
        x1, y1 = pts[k]
        x2, y2 = pts[(k + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def dedans(pt, poly):
    """Point strictement intérieur ou sur le bord du polygone (sympy, exact)."""
    pg = Polygon(*[Point(*R_(p)) for p in poly])
    P_ = Point(*R_(pt))
    return pg.encloses_point(P_) or any(s.contains(P_) for s in pg.sides)


def centre(pts):
    pts = [R_(p) for p in pts]
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def pavage(nom, poly, entiers, demis, attendu):
    """Les carreaux entiers et demi-carreaux sont DANS la figure et ont la même aire totale qu'elle."""
    a = aire(poly)
    check(a == attendu, f"{nom} : aire de la figure {a} ≠ {attendu}")
    total = len(entiers) + Rational(len(demis), 2)
    check(total == attendu, f"{nom} : {len(entiers)} carreaux + {len(demis)} demi-carreaux ≠ {attendu}")
    check(len(set(entiers)) == len(entiers), f"{nom} : carreau compté deux fois")
    for (i, j) in entiers:
        check(all(dedans(c, poly) for c in [(i + Rational(1, 4), j + Rational(1, 4)), (i + Rational(3, 4), j + Rational(3, 4)),
                                             (i + Rational(1, 4), j + Rational(3, 4)), (i + Rational(3, 4), j + Rational(1, 4))]),
              f"{nom} : carreau {(i, j)} hors de la figure")
    for t in demis:
        check(aire(t) == Rational(1, 2), f"{nom} : {t} n'est pas un demi-carreau")
        check(dedans(centre(t), poly), f"{nom} : demi-carreau {t} hors de la figure")
        cellule = (min(p[0] for p in t), min(p[1] for p in t))
        check(cellule not in entiers, f"{nom} : demi-carreau dans un carreau déjà compté")
    return a


pavage("cours_pavage", DON["cours_pavage"]["poly"], DON["cours_pavage"]["entiers"], DON["cours_pavage"]["demis"], 8)
for n, att in (("A", 7), ("B", 5), ("C", 6), ("D", 6)):
    poly, ent, dem = DON["ex3399"][n]
    pavage(f"ex3399 {n}", poly, ent, dem, att)
    check(f"$%d$ cm²" % att in FIG["ex3399_corrige"], f"ex3399 : texte {att} cm² absent de la figure")
j = DON["ex3400"]
pavage("ex3400 massif", j["massif"], j["entiers"], j["demis"], 8)
check(aire(j["jardin"]) == 96 and aire(j["potager"]) == 15, "ex3400 jardin et potager")
check(all(dedans(p, j["jardin"]) for p in j["potager"] + j["massif"]), "ex3400 : potager ou massif hors du jardin")
check(max(p[0] for p in j["potager"]) <= min(p[0] for p in j["massif"]), "ex3400 : potager et massif se chevauchent")
for t in ("$15$ m²", "$73$ m²", "$8$ m²", "$12$ m", "$8$ m"):
    check(t in FIG["ex3400_corrige"], f"ex3400 corrigé : « {t} » absent")

# 3402 : S, dominos, grands carrés
s = DON["ex3402"]
check(aire(s["S"]) == 12 and len(s["cells"]) == 12 and len(set(s["cells"])) == 12, "ex3402 : S = 12 carreaux")
pavage("ex3402 S", s["S"], s["cells"], [], 12)
for nom_p, pieces, taille in (("dominos", s["dominos"], 2), ("grands carrés", s["grands"], 4)):
    couvert = []
    for r in pieces:
        check(aire(r) == taille, f"ex3402 : une pièce des {nom_p} n'a pas {taille} carreaux")
        x0, y0 = int(min(p[0] for p in r)), int(min(p[1] for p in r))
        x1, y1 = int(max(p[0] for p in r)), int(max(p[1] for p in r))
        couvert += [(i, jj) for jj in range(y0, y1) for i in range(x0, x1)]
    check(sorted(couvert) == sorted(s["cells"]), f"ex3402 : les {nom_p} ne pavent pas exactement S")
    check(len(pieces) == 12 // taille, f"ex3402 : nombre de {nom_p}")

# 3411 : aires et périmètres
res = {"E": (12, 14), "F": (12, 16), "G": (10, 14), "H": (8, 18)}
for n, poly in DON["ex3411"].items():
    a = aire(poly)
    per = sum(abs(R_(poly[(k + 1) % len(poly)])[0] - R_(poly[k])[0]) + abs(R_(poly[(k + 1) % len(poly)])[1] - R_(poly[k])[1])
              for k in range(len(poly)))
    check((a, per) == res[n], f"ex3411 {n} : aire {a}, périmètre {per} ≠ {res[n]}")
    check(f"$%d$ cm²" % res[n][0] in FIG["ex3411_corrige"] and f"$%d$ cm" % res[n][1] in FIG["ex3411_corrige"],
          f"ex3411 {n} : valeurs absentes de la figure")

# 3398 : découpages et superposition
x = DON["ex3398"]
check(aire(x["A"]) == aire(x["B"]) == 8, "ex3398 : A et B n'ont pas la même aire")
tri = [(0, 8.6), (1, 8.6), (0, 10.6)]
reste_A = [(1, 8.6), (4, 8.6), (4, 10.6), (0, 10.6)]
check(aire(tri) + aire(reste_A) == aire(x["A"]), "ex3398 : découpage de A")
check(aire([(9, 8.6), (10, 8.6), (9, 10.6)]) == aire(tri), "ex3398 : morceau déplacé de même aire")
check(aire(x["B"]) == aire(reste_A) + aire(tri), "ex3398 : B = mêmes morceaux")
Cc = [(p[0] + x["dec"], p[1]) for p in x["C"]]
check(all(dedans(p, x["D"]) and Polygon(*[Point(*R_(q)) for q in x["D"]]).encloses_point(Point(*R_(p))) for p in Cc),
      "ex3398 : le calque de C ne tient pas dans D")
check(Polygon(*[Point(*R_(q)) for q in x["D"]]).is_convex() and Polygon(*[Point(*R_(q)) for q in x["C"]]).is_convex(),
      "ex3398 : C et D doivent être convexes pour conclure à l'inclusion")
check(aire(x["C"]) < aire(x["D"]), "ex3398 : aire C < aire D")
check(aire(x["E"]) == aire(x["F"]) == 4, "ex3398 : E et F n'ont pas la même aire")
check(aire([(7, 0), (9, 0), (7, 2)]) == aire([(0, 0), (2, 2), (0, 2)]) == 2, "ex3398 : demi-carré déplacé")
check(max(p[0] for p in x["B"]) - min(p[0] for p in x["B"]) > max(p[0] for p in x["A"]) - min(p[0] for p in x["A"]),
      "ex3398 : B doit être plus longue que A (affirmation de Noé)")

# cours : comparer, unités, composée, aire / périmètre
c = DON["cours_comparer"]
check(all(Polygon(*[Point(*R_(q)) for q in c["Q"]]).encloses_point(Point(*R_(p))) for p in c["P"])
      and Polygon(*[Point(*R_(q)) for q in c["Q"]]).is_convex(), "cours : P n'est pas dans Q")
check(aire(c["chevron"]) == 8, "cours : la flèche n'a pas l'aire du rectangle 4 x 2")
check(DON["cours_unites"]["rectangle"] == (4, 2) and 4 * 2 == 8 and 8 // DON["cours_unites"]["domino"] == 4, "cours : unités")
check(aire(DON["cours_composee"]["L"]) == 23 and 7 * 2 + 3 * 3 == 23 and 7 * 5 - 4 * 3 == 23, "cours : figure en L")
for (L_, l_), (a, p) in zip(DON["cours_aire_perimetre"]["formes"], [(6, 10), (6, 14), (9, 12), (5, 12)]):
    check(L_ * l_ == a and 2 * (L_ + l_) == p, f"cours : aire / périmètre {L_} x {l_}")
    check(f"$%d$ cm² ; $P = %d$ cm" % (a, p) in FIG["cours_aire_perimetre"], f"cours : légende {a} / {p} absente")
check(DON["cours_rectangle"] == {"L": 5, "l": 3} and "$3 \\times 5 = 15$ cm²" in FIG["cours_rectangle"], "cours : rectangle 5 x 3")

# 3406 : figure du L = données de l'énoncé
check(DON["ex3406"]["L"] == [(0, 0), (11, 0), (11, 3), (5, 3), (5, 7), (0, 7)], "ex3406 : L de la figure")
check(aire(DON["ex3406"]["L"]) == 53, "ex3406 : aire du L (figure)")
for t in ("$11$ m", "$7$ m", "$3$ m", "$5$ m", "$30$ cm", "$24$ cm", "$22$ cm", "$16$ cm"):
    check(t in FIG["ex3406_enonce"], f"ex3406 énoncé : cote « {t} » absente")
for t in ("$33$ m²", "$20$ m²", "$24$ m²", "$77$ m²", "$6$ m", "$4$ m"):
    check(t in FIG["ex3406_corrige_L"], f"ex3406 corrigé : « {t} » absent")
check("$6$ m" not in FIG["ex3406_enonce"] and "$4$ m" not in FIG["ex3406_enonce"], "ex3406 : l'énoncé donne la réponse")

# 3404, 3417, 3403 : figures cotées à l'échelle
e = DON["ex3404"]
check(e["A"][:2] == (7, 4) and e["B"][0] == 6 and e["C"][:2] == (3.5, 2.4) and e["D"][:2] == (1.5, 0.6), "ex3404 : cotes")
p = DON["ex3417"]
check(p["piece"] == (4, 3.5) and d(4) / d(p["carreau"]) == 8 and d("3.5") / d(p["carreau"]) == 7, "ex3417 : pavage 8 x 7")
check("$8$ carreaux" in FIG["ex3417_corrige"] and "$7$ carreaux" in FIG["ex3417_corrige"]
      and "carreaux" not in FIG["ex3417_enonce"].replace("un carreau", ""), "ex3417 : textes des figures")
m = DON["ex3403"]
po, fe = m["porte"], m["fenetre"]
check(m["mur"] == (5, 2.6), "ex3403 : mur")
check(d(po[2]) - d(po[0]) == d("0.9") and d(po[3]) - d(po[1]) == d("2.1"), "ex3403 : porte 90 cm x 2,10 m")
check(d(fe[2]) - d(fe[0]) == d("1.2") and d(fe[3]) - d(fe[1]) == 1, "ex3403 : fenêtre 1,20 m x 1 m")
check(0 <= po[0] and po[2] < fe[0] and fe[2] <= 5 and fe[3] <= d("2.6") and po[3] <= d("2.6"), "ex3403 : porte et fenêtre dans le mur, séparées")
check("= 9{,}91$ m²" in FIG["ex3403_corrige"] and "$1{,}89$ m²" in FIG["ex3403_corrige"], "ex3403 : corrigé")
# égalités entre unités écrites dans le cours (1 dm² = 10 × 10 cm² = 100 cm², etc.)
for u1, u2 in (("dm", "cm"), ("m", "dm")):
    check(r"1\ \text{%s}^2 = 10 \times 10\ \text{%s}^2 = 100\ \text{%s}^2" % (u1, u2, u2) in cours, f"cours : 1 {u1}² = 100 {u2}²")
    check(r"1\ \text{%s}^2 = \dfrac{1}{100}\ \text{%s}^2 = 0{,}01\ \text{%s}^2" % (u2, u1, u1) in cours, f"cours : 1 {u2}² = 0,01 {u1}²")
    check(Rational(1, 100) == d("0.01") and 10 * 10 == 100, "facteur 100")
# conversions écrites en une seule formule ($a\ \text{u}^2 = b\ \text{v}^2$) : facteur 10 (longueurs)
# ou 100 (aires) entre unités voisines
EN_CM = {"m": 100, "dm": 10, "cm": 1}
NOMBRE = r"(?<![{}\w,])(?<!\\times )(\d+(?:\{,\}\d+)?(?:\\,\d{3})*)"
VOULUES = {("1", "dm", "10", "cm"), ("5", "dm", "50", "cm")}   # erreurs citées (attention du cours, Yanis)
n_conv = 0
for txt in (cours, fiche, exos):
    for a, ua, sq_a, b, ub, sq_b in re.findall(NOMBRE + r"\\ \\text\{(m|dm|cm)\}(\^2)? = " + NOMBRE + r"\\ \\text\{(m|dm|cm)\}(\^2)?", txt):
        va, vb = eval_exacte(latex_vers_python(a)), eval_exacte(latex_vers_python(b))
        k = Rational(EN_CM[ua], EN_CM[ub]) ** (2 if sq_a else 1)
        juste = bool(sq_a) == bool(sq_b) and va * k == vb
        if (a, ua, b, ub) in VOULUES:
            check(not juste and sq_a and sq_b, f"erreur citée {a} {ua}² = {b} {ub}² : devrait être fausse")
        else:
            check(juste, f"conversion fausse : {a} {ua}{sq_a} = {b} {ub}{sq_b}")
        n_conv += 1
check(n_conv >= 30, f"trop peu de conversions contrôlées ({n_conv})")
print(f"conversions d'unités recalculées : {n_conv}")
check("$9{,}91$" not in FIG["ex3403_enonce"], "ex3403 : l'énoncé donne la réponse")
for nom in FIG:
    if nom.endswith("_enonce"):
        cor = nom.replace("_enonce", "_corrige")
        check("otGreenDark" not in FIG[nom] or nom in ("ex3402_enonce",), f"{nom} : élément de réponse (vert) dans l'énoncé")

# ------------------------------------------------------------------ 4. structure
blocs = [b for b in re.split(r"^===[ \t]*$", exos, flags=re.M) if b.strip()]
ids = [int(m) for m in re.findall(r"^Id: (\d+)$", exos, flags=re.M)]
check(len(ids) == 10 and len(set(ids)) == 10, f"{len(ids)} exercices (10 attendus)")
titres = re.findall(r"^=== (.+)$", exos, flags=re.M)
types = [t.split(" - ")[0] for t in titres]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"], f"progression {types}")
check(len(set(titres)) == 10, "titres en double")
retires = [int(l.split()[0]) for l in (ICI / "exercices_retires.txt").read_text(encoding="utf-8").splitlines()
           if l.strip() and not l.startswith("#")]
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
en_ligne = {e["id"] for e in meta["exercices"]}
check(set(ids) == en_ligne and not set(retires) & set(ids) and not set(retires) & en_ligne,
      "Id gardés = Id en ligne, aucun Id retiré encore en ligne")
for b in blocs:
    m = re.search(r"^Id: (\d+)$", b, flags=re.M)
    if not m:
        continue
    i = m.group(1)
    etapes = b.split("Étapes:", 1)[1].split("Solution:", 1)[0] if "Étapes:" in b else ""
    nq = len(re.findall(r"^\d+\. ", b.split("Énoncé:", 1)[1].split("Étapes:", 1)[0], flags=re.M))
    nqe = len(re.findall(r"^## Question \d+", etapes, flags=re.M))
    check(nq == nqe and nq >= 4, f"{i} : {nq} questions dans l'énoncé, {nqe} dans le corrigé")
    check(etapes.count("::: methode") >= nqe and etapes.count("::: resultat") >= nqe and "::: etape" in etapes,
          f"{i} : corrigé incomplet (méthode / étape / résultat)")
    check("::: attention Erreur fréquente" in etapes or "::: retenir" in etapes, f"{i} : pas d'erreur fréquente")
    nsol = len(re.findall(r"^\d+\. ", b.split("Solution:", 1)[1], flags=re.M)) if "Solution:" in b else 0
    check(nsol == nq, f"{i} : Solution courte incomplète ({nsol}/{nq})")
    check(b.count("<!-- optitab:1 -->") == 3, f"{i} : marqueurs v1")

tout = cours + fiche + exos
check(not re.search(r"brevet", tout, flags=re.I), "mention du brevet")
check(not re.search(r"\\pi|π|disque|triangle rectangle", tout), "notion hors programme de 6e (disque, triangle)")
check(not re.search(r"10\\,000|10 000 cm", tout), "conversion m² -> cm² directe (hors programme)")
check("tableau de conversion" not in tout, "tableau de conversion (déconseillé en 6e)")
check("Comparer et mesurer des aires" in cours.splitlines()[0], "titre du cours")
# exemples du cours différents des exercices
for ex_cours in (r"$3{,}7$", "$52$", r"$0{,}8$", r"2{,}5 \times 1{,}2", r"7 \times 5 - 4 \times 3", r"8 \times 4 = 32", "punaise", "Lyon", "étagère de $2$"):
    check(ex_cours not in exos, f"exemple du cours repris dans un exercice : {ex_cours}")
# images déclarées
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for genre, objs in corr.items():
    for oid, pos in objs.items():
        for k, v in pos.items():
            check((ICI / "figures" / "images" / v["fichier"]).exists(), f"{genre} {oid} : {v['fichier']} manquante")
            check(v["fichier"][:-4] in FIG, f"{v['fichier']} : pas dans figures.py")

print(f"{ok} contrôles réussis, {len(ko)} échec(s)")
for k in ko:
    print("  ✗", k)
raise SystemExit(1 if ko else 0)
