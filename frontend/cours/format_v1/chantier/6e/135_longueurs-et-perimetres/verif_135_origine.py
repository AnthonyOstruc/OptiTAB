# -*- coding: utf-8 -*-
"""Vérification de la notion 135 (6e : longueurs et périmètres).

1. Toutes les égalités et inégalités écrites dans le cours, la fiche et les exercices
   sont recalculées en rationnels exacts (sympy), AVEC LEURS UNITÉS : chaque longueur
   (km, hm, dam, m, dm, cm, mm) est ramenée en millimètres, donc chaque conversion
   écrite (« 2,5 km = 2 500 m », « 3 m 6 cm = 3,06 m »…) est contrôlée. Les erreurs
   citées volontairement (Léa, Hugo, fiche) doivent être fausses.
2. Les réponses des exercices et les exemples du cours sont recalculés (liste explicite).
3. Figures (figures/figures.py, DONNEES) : chaque côté des polygones et des plans,
   construits en vraie grandeur, est recalculé et comparé à l'énoncé ; règles graduées,
   points reportés au compas, sauts rangés, portail, ravitaillement ; les figures
   d'énoncé ne contiennent pas la réponse.
4. Structure : 10 exercices (3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse),
   10 gardés + 11 retirés = 21 Id en ligne, corrigés complets (méthode, étape, résultat,
   erreur fréquente ou à retenir), une partie par question, aucune mention du brevet,
   rien sur le cercle (π : notion 136), exemples du cours différents des exercices.

    python verif_135.py
"""
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

from sympy import Rational, ceiling

ICI = Path(__file__).resolve().parent
ok, ko = 0, []
Q = Rational


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        ko.append(msg)


# ------------------------------------------------------------------ 1. relations avec unités
MM = {"km": Q(10) ** 6, "hm": Q(10) ** 5, "dam": Q(10) ** 4, "m": Q(1000), "dm": Q(100), "cm": Q(10), "mm": Q(1)}

# erreurs citées volontairement : elles doivent être FAUSSES
ERREURS_VOULUES = {
    "2.6 m = 2.60 cm",          # 3381 : Léa
    "1 km 50 m = 1.50 km",      # 3381 : Hugo
    "2.4 m = 2.40 cm",          # fiche : erreur classique 2
    "3 m 6 cm = 3.6 m",         # fiche : erreur classique 3
}


def bloc_centre(m):
    """Formule centrée sur une seule ligne : une chaîne « aligned » (A = B \\ &= C) reste UNE chaîne
    A = B = C ; ailleurs, chaque \\ sépare deux formules."""
    c = m.group(1).replace("\n", " ")
    if "aligned" in c:
        return " " + c.replace("\\\\", " ") + " "
    return " " + " ; ".join(c.split("\\\\")) + " "


def normaliser(t):
    t = re.sub(r"\$\$(.*?)\$\$", bloc_centre, t, flags=re.S)
    t = t.replace("\\begin{aligned}", " ").replace("\\end{aligned}", " ").replace("&", " ")
    t = t.replace("$", " ")
    t = re.sub(r"\\(?:text|mathrm)\{([^{}]*)\}", r" \1 ", t)
    t = t.replace("{,}", ".").replace("\\,", "").replace("\\ ", " ").replace("~", " ")
    t = t.replace("\\times", "*").replace("\\div", "/").replace("\\left", "").replace("\\right", "")
    prec = None
    while prec != t:
        prec = t
        t = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", t)
    for a, b in (("\\lt", "<"), ("\\gt", ">"), ("\\le", "≤"), ("\\ge", "≥"), ("\\neq", "≠"), ("\\approx", "≈")):
        t = t.replace(a, " " + b + " ")
    return t


TOK = re.compile(r"(\d+(?:\.\d+)?)|([A-Za-zÀ-ÿ_\\^{}'’²]+)|([+\-*/()])|([=<>≤≥≠])|(\S)")


def tokens(ligne):
    out = []
    for m in TOK.finditer(ligne):
        n, w, op, rel, autre = m.groups()
        if n:
            out.append(("NUM", n))
        elif w:
            out.append(("UNIT", w) if w in MM else ("WORD", w))
        elif op:
            out.append(("OP", op))
        elif rel:
            out.append(("REL", rel))
        else:
            out.append(("WORD", autre))
    return out


def eval_terme(toks):
    """Renvoie (valeur, a_une_unite). Une unité multiplie le nombre qui la précède."""
    e, unite = [], False
    for i, (k, v) in enumerate(toks):
        if k == "NUM":
            e.append("Rational('%s')" % v)
        elif k == "OP":
            e.append(v)
        elif k == "UNIT":
            unite = True
            e.append("*Rational(%s)" % MM[v])
            if i + 1 < len(toks) and toks[i + 1][0] in ("NUM",):
                e.append("+")   # juxtaposition : « 3 m 6 cm »
    return eval("".join(e), {"Rational": Rational}), unite


OPS = {"=": lambda u, v: u == v, "<": lambda u, v: u < v, ">": lambda u, v: u > v,
       "≤": lambda u, v: u <= v, "≥": lambda u, v: u >= v, "≠": lambda u, v: u != v}
vues_erreurs = set()


def controler_run(run, ou):
    if not any(k == "REL" for k, _ in run):
        return 0
    termes, rels, cur = [], [], []
    for k, v in run:
        if k == "REL":
            termes.append(cur)
            rels.append(v)
            cur = []
        else:
            cur.append((k, v))
    termes.append(cur)
    while len(termes) > 1 and not termes[0]:
        termes.pop(0)
        rels.pop(0)
    while len(termes) > 1 and not termes[-1]:
        termes.pop()
        rels.pop()
    # nettoyage : parenthèses de texte non appariées ; terme coupé par un mot (« AB + BC + 55 »)
    def propre(t):
        t = list(t)
        while t and t[0] == ("OP", ")"):
            t.pop(0)
        while t and t[-1] == ("OP", "("):
            t.pop()
        ouv = sum(1 for x in t if x == ("OP", "(")) - sum(1 for x in t if x == ("OP", ")"))
        while ouv > 0 and t and t[0] == ("OP", "("):
            t.pop(0)
            ouv -= 1
        while ouv < 0 and t and t[-1] == ("OP", ")"):
            t.pop()
            ouv += 1
        return t
    termes = [propre(t) for t in termes]
    if len(termes) > 1 and termes[0] and termes[0][0][0] == "OP" and termes[0][0][1] in "+-*/":
        termes.pop(0)
        rels.pop(0)
    if len(termes) > 1 and termes[-1] and termes[-1][-1][0] == "OP" and termes[-1][-1][1] in "+-*/":
        termes.pop()
        rels.pop()
    if len(termes) < 2 or any(not t for t in termes):
        return 0
    texte = " ".join(" ".join(v for _, v in t) + (" " + r if j < len(rels) else "") for j, (t, r) in enumerate(zip(termes, rels + [""])))
    texte = re.sub(r"\s+", " ", texte).strip()
    try:
        evals = [eval_terme(t) for t in termes]
    except Exception as exc:  # noqa: BLE001
        ko.append(f"{ou} : formule illisible « {texte} » ({exc})")
        return 0
    facteurs = []
    for j, (val, u) in enumerate(evals):
        facteurs.append(None if u else "?")
    # terme sans unité : unité du terme avec unité qui suit (sinon qui précède)
    vals = []
    for j, (val, u) in enumerate(evals):
        if u:
            vals.append(val)
            continue
        f = None
        for t in termes[j + 1:] + list(reversed(termes[:j])):
            us = [v for k, v in t if k == "UNIT"]
            if us:
                f = MM[us[-1]]
                break
        vals.append(val * (f if f is not None else 1))
    juste = all(OPS[r](a, b) for a, r, b in zip(vals, rels, vals[1:]))
    if texte in ERREURS_VOULUES:
        vues_erreurs.add(texte)
        check(not juste, f"{ou} : l'erreur citée « {texte} » est en fait juste")
    else:
        check(juste, f"{ou} : relation fausse « {texte} »")
    return 1


def relations(texte, ou):
    n = 0
    for ligne in normaliser(texte).splitlines():
        ligne = re.sub(r"^\s*[-*]\s+", " ", ligne)   # puce de liste
        run = []
        for k, v in tokens(ligne) + [("WORD", "fin")]:
            if k == "WORD" or (k == "REL" and v == "≈"):
                if v != "…":   # « 1 m = 10 … » : égalité à compléter (énoncé), non contrôlée
                    n += controler_run(run, ou)
                run = []
            else:
                run.append((k, v))
    return n


cours = (ICI / "cours_137.txt").read_text(encoding="utf-8")
fiche = (ICI / "fiche_208.txt").read_text(encoding="utf-8")
exos = (ICI / "exercices.txt").read_text(encoding="utf-8")
n_rel = relations(cours, "cours") + relations(fiche, "fiche") + relations(exos, "exercices")
check(n_rel >= 225, f"trop peu de relations contrôlées ({n_rel})")
check(vues_erreurs == ERREURS_VOULUES, f"erreurs citées non trouvées : {ERREURS_VOULUES - vues_erreurs}")
print(f"égalités et inégalités recalculées (avec unités) : {n_rel}")

# test de mutation : une conversion fausse doit être détectée
_ko = len(ko)
relations("$3{,}5$ m $= 35$ cm", "mutation")
check(len(ko) == _ko + 1, "le test de mutation n'a pas détecté « 3,5 m = 35 cm »")
if len(ko) == _ko + 1:
    ko.pop()
_ko = len(ko)
relations("$$\n\\begin{aligned}\nP &= 2 + 3{,}5 \\\\\n&= 6\n\\end{aligned}\n$$", "mutation")
check(len(ko) == _ko + 1, "le test de mutation n'a pas détecté une chaîne aligned fausse")
if len(ko) == _ko + 1:
    ko.pop()
_ko = len(ko)
relations("$P = 5 + 3{,}5 + 4 = 13$", "mutation")
check(len(ko) == _ko + 1, "le test de mutation n'a pas détecté « 5 + 3,5 + 4 = 13 »")
if len(ko) == _ko + 1:
    ko.pop()


# ------------------------------------------------------------------ 2. réponses
def L_(v, u):
    """Longueur exacte en millimètres."""
    return Q(str(v)) * MM[u]


def conv(v, u1, u2):
    return L_(v, u1) / MM[u2]


R = []   # (calcul, attendu, libellé)


def rep(calc, att, lib):
    check(calc == Q(str(att)) if not isinstance(att, bool) else calc == att, f"réponse {lib} : {calc} au lieu de {att}")


# cours
rep(conv("4.2", "km", "m"), 4200, "cours 4,2 km")
rep(conv("1.3", "m", "cm"), 130, "cours 1,3 m")
rep(conv("0.75", "m", "mm"), 750, "cours 0,75 m")
rep(conv(58, "cm", "m"), "0.58", "cours 58 cm")
rep(conv(6, "mm", "m"), "0.006", "cours 6 mm")
rep(conv(3200, "m", "km"), "3.2", "cours 3 200 m")
rep(conv(7, "hm", "m"), 700, "cours 7 hm")
rep(conv(3, "dam", "m"), 30, "cours 3 dam")
rep(conv(46, "dm", "m"), "4.6", "cours 46 dm")
rep((L_(3, "m") + L_(6, "cm")) / MM["m"], "3.06", "cours 3 m 6 cm")
rep(conv("2.4", "m", "cm"), 240, "cours 2,4 m")
rep(Q("5.8") - 1, "4.8", "cours MN")
rep(conv("4.8", "cm", "mm"), 48, "cours MN en mm")
rep(conv("1.2", "m", "cm") - 98, 22, "cours 1,2 m et 98 cm")
rep(3 + Q("2.5") + 4 + conv(35, "mm", "cm"), 13, "cours KLMN")
rep(3 * Q("3.2"), "9.6", "cours triangle équilatéral")
rep(2 + 3 + Q("3.5"), "8.5", "cours RST")
rep(50 - (12 + 15 + Q("9.5")), "13.5", "cours enclos")
rep(8 + 6 + 7 - Q("1.5"), "19.5", "cours clôture")
# fiche
rep(conv("3.6", "km", "m"), 3600, "fiche 3,6 km")
rep(conv(85, "cm", "m"), "0.85", "fiche 85 cm")
rep((L_(5, "m") + L_(4, "cm")) / MM["m"], "5.04", "fiche 5 m 4 cm")
rep(Q("7.3") - 2, "5.3", "fiche AB")
check(conv("0.9", "m", "cm") == 90 and 90 > 87, "fiche 0,9 m > 87 cm")

# 3377
rep(Q(5) - 0, 5, "3377 AB")
rep(Q("7.5") - 1, "6.5", "3377 CD")
rep(conv(4.7, "cm", "mm") - conv(2, "cm", "mm"), 27, "3377 EF mm")
rep(conv(27, "mm", "cm"), "2.7", "3377 EF cm")
rep(5 + Q("6.5") + Q("2.7"), "14.2", "3377 périmètre")
cotes = sorted([Q(5), Q("6.5"), Q("2.7")])
check(cotes[2] < cotes[0] + cotes[1], "3377 : le triangle AB, CD, EF n'est pas constructible")
# 3378
for u, v in (("hm", 100), ("dam", 10), ("dm", "0.1"), ("cm", "0.01"), ("mm", "0.001")):
    rep(conv(1, u, "m"), v, f"3378 1 {u}")
for (u1, n, u2) in (("m", 10, "dm"), ("cm", 10, "mm"), ("hm", 10, "dam"), ("dm", "0.1", "m"), ("mm", "0.1", "cm")):
    rep(conv(1, u1, u2), n, f"3378 1 {u1} en {u2}")
# 3380
rep(5 + Q("3.5") + 4 + 3 + Q("4.5"), 20, "3380 périmètre")
rep(5 + Q("3.5") + 4 + 3 + Q("4.5") + 6, 26, "3380 calcul de Tom")
rep(Q(4 * 5), 20, "3380 carré")
# 3381
for v, u1, u2, att in (("2.5", "km", "m", 2500), (4, "hm", "m", 400), (7, "dam", "m", 70), (35, "dm", "m", "3.5"),
                       (245, "cm", "m", "2.45"), (8, "cm", "m", "0.08"), (1500, "mm", "m", "1.5"),
                       ("1.8", "m", "cm", 180), ("0.6", "m", "mm", 600), (4250, "m", "km", "4.25"), (75, "m", "dam", "7.5"),
                       (6, "cm", "mm", 60), (47, "mm", "cm", "4.7"), ("3.2", "dm", "cm", 32), (9, "cm", "dm", "0.9"),
                       ("2.6", "m", "cm", 260)):
    rep(conv(v, u1, u2), att, f"3381 {v} {u1} en {u2}")
rep((L_(2, "m") + L_(35, "cm")) / MM["m"], "2.35", "3381 2 m 35 cm")
rep((L_(1, "km") + L_(50, "m")) / MM["m"], 1050, "3381 1 km 50 m")
rep((L_(1, "km") + L_(50, "m")) / MM["km"], "1.05", "3381 1 km 50 m en km")
rep((L_(3, "cm") + L_(4, "mm")) / MM["mm"], 34, "3381 3 cm 4 mm")
# 3384
sauts = {"Inès": conv("3.42", "m", "cm"), "Malo": Q(335), "Sami": (L_(3, "m") + L_(8, "cm")) / MM["cm"],
         "Jade": conv(3450, "mm", "cm"), "Noé": conv("33.9", "dm", "cm")}
for nm, att in (("Inès", 342), ("Malo", 335), ("Sami", 308), ("Jade", 345), ("Noé", 339)):
    rep(sauts[nm], att, f"3384 {nm}")
ordre = [nm for nm, _ in sorted(sauts.items(), key=lambda kv: kv[1])]
check(ordre == ["Sami", "Malo", "Noé", "Inès", "Jade"], f"3384 ordre {ordre}")
rep(max(sauts.values()) - min(sauts.values()), 37, "3384 écart")
rep((L_(3, "m") + L_(8, "cm")) / MM["m"], "3.08", "3384 Sami en m")
check(conv("3.8", "m", "cm") > max(sauts.values()), "3384 : 3,8 m serait bien le plus long saut (argument de Sami)")
rep(conv(4, "m", "cm") - sauts["Jade"], 55, "3384 record")
check(Q(335) > Q("3.42") and sauts["Malo"] < sauts["Inès"], "3384 erreur fréquente")
# 3385
rep(Q("5.5") * 2 + 4, 15, "3385 triangle")
rep(6 * Q("2.5"), 15, "3385 hexagone")
rep(4 + conv(32, "mm", "cm") + conv("0.05", "m", "cm") + Q("3.8"), 16, "3385 EFGH")
rep(5 + Q("4.5") + 6 + Q("3.8"), "19.3", "3385 somme connue")
rep(24 - Q("19.3"), "4.7", "3385 côté manquant")
rep(Q("13.5") / 3, "4.5", "3385 triangle équilatéral")
# 3387
cumul, s = [], Q(0)
for v in ("2.5", "2", "3", "1.5"):
    s += Q(v)
    cumul.append(s)
check(cumul == [Q("2.5"), Q("4.5"), Q("7.5"), Q(9)], f"3387 graduations {cumul}")
check(Q(3) > Q("2.5"), "3387 CD > AB")
# 3390
rep(conv(120, "dm", "m"), 12, "3390 CD")
rep(conv("2.5", "dam", "m"), 25, "3390 DE")
P3390 = 32 + Q("18.5") + 12 + 25 + Q("14.5")
rep(P3390, 102, "3390 périmètre")
rep(P3390 - Q("3.5"), "98.5", "3390 grillage")
rep(Q("98.5") * Q("3.8"), "374.3", "3390 prix")
rep(Q(ceiling(Q("98.5"))), 99, "3390 mètres entiers")
rep(99 * Q("3.8"), "376.2", "3390 prix 99 m")
rep(99 - Q("98.5"), "0.5", "3390 reste")
# 3391
etapes = {"VM": conv("2.4", "km", "m"), "ML": Q(1800), "LC": conv("3.15", "km", "m"), "CF": Q(950), "FV": conv("1.7", "km", "m")}
for k_, att in (("VM", 2400), ("LC", 3150), ("FV", 1700)):
    rep(etapes[k_], att, f"3391 {k_}")
check([k_ for k_, _ in sorted(etapes.items(), key=lambda kv: kv[1])] == ["CF", "FV", "ML", "VM", "LC"], "3391 ordre")
tot = sum(etapes.values())
rep(tot, 10000, "3391 total")
rep(tot / 1000, 10, "3391 total km")
rep(etapes["LC"] + etapes["CF"], 4100, "3391 LC + CF")
rep(etapes["LC"] + etapes["CF"] - conv("2.6", "km", "m"), 1500, "3391 économie")
rep(tot - 1500, 8500, "3391 avec raccourci")
rep(conv(8500, "m", "cm") / 50, 17000, "3391 pas")
rep(Q(8500) * 2, 17000, "3391 pas (autre raisonnement)")
rep(Q(8500) / 50, 170, "3391 erreur fréquente")
# 3396
cotes96 = {"AB": conv("1.2", "hm", "m"), "BC": Q(95), "CD": conv(8, "dam", "m"), "DE": conv("0.11", "km", "m"), "EF": conv(750, "dm", "m")}
for k_, att in (("AB", 120), ("CD", 80), ("DE", 110), ("EF", 75)):
    rep(cotes96[k_], att, f"3396 {k_}")
check([k_ for k_, _ in sorted(cotes96.items(), key=lambda kv: kv[1])] == ["EF", "CD", "BC", "DE", "AB"], "3396 ordre")
rep(sum(cotes96.values()), 480, "3396 somme")
rep(550 - sum(cotes96.values()), 70, "3396 FA")
check(3 * 550 < 2000 and 4 * 550 >= 2000, "3396 tours")
rep(Q(ceiling(Q(2000, 550))), 4, "3396 nombre minimal de tours")
rep(Q(4 * 550, 1000), "2.2", "3396 distance en km")
rep(cotes96["DE"] / 2, 55, "3396 ravitaillement")
rep(cotes96["AB"] + cotes96["BC"] + cotes96["CD"] + 55, 350, "3396 distance au ravitaillement")
print("réponses recalculées : exactes")


# ------------------------------------------------------------------ 3. figures
spec = importlib.util.spec_from_file_location("fig135", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES
EPS = 1e-9


def d(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def cotes_ok(pts, attendus, lib):
    for (a, b), v in attendus.items():
        check(abs(d(pts[a], pts[b]) - float(v)) < EPS, f"figure {lib} : {a}{b} = {d(pts[a], pts[b]):.4f} au lieu de {v}")


def convexe(P):
    n = len(P)
    s = [(P[(i + 1) % n][0] - P[i][0]) * (P[(i + 2) % n][1] - P[(i + 1) % n][1])
         - (P[(i + 1) % n][1] - P[i][1]) * (P[(i + 2) % n][0] - P[(i + 1) % n][0]) for i in range(n)]
    return all(x > 0 for x in s) or all(x < 0 for x in s)


def segments_se_coupent(p1, p2, p3, p4):
    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return o(p1, p2, p3) * o(p1, p2, p4) < 0 and o(p3, p4, p1) * o(p3, p4, p2) < 0


k = D["cours_klmn"]
cotes_ok(k, {("K", "L"): 3, ("L", "M"): 2.5, ("M", "N"): 4, ("N", "K"): 3.5}, "cours KLMN")
check(convexe([k["K"], k["L"], k["M"], k["N"]]), "figure cours KLMN non convexe")
cotes_ok(D["cours_rst"], {("R", "S"): 2, ("S", "T"): 3, ("T", "R"): 3.5}, "cours RST")
check([v for _, v in D["cours_compas_points"]] == [0, 2, 5, 8.5], "figure cours : points reportés")
p = D["ex3380"]
cotes_ok(p, {("A", "B"): 5, ("B", "C"): 3.5, ("C", "D"): 4, ("D", "E"): 3, ("E", "A"): 4.5, ("A", "C"): 6}, "3380")
check(convexe([p[c] for c in "ABCDE"]), "figure 3380 non convexe")
t = D["ex3385_triangle"]
cotes_ok(t, {("A", "B"): 5.5, ("A", "C"): 5.5, ("B", "C"): 4}, "3385 triangle")
H = D["ex3385_hexagone"]
for i in range(6):
    check(abs(d(H[i], H[(i + 1) % 6]) - 2.5) < EPS, f"figure 3385 hexagone côté {i}")
q = D["ex3385_efgh"]
cotes_ok(q, {("E", "F"): 4, ("F", "G"): 3.2, ("G", "H"): 5, ("H", "E"): 3.8}, "3385 EFGH")
check(convexe([q[c] for c in "EFGH"]), "figure 3385 EFGH non convexe")
q = D["ex3387"]
cotes_ok(q, {("A", "B"): 2.5, ("B", "C"): 2, ("C", "D"): 3, ("D", "A"): 1.5}, "3387")
check(convexe([q[c] for c in "ABCD"]), "figure 3387 non convexe")
check([Q(str(v)) for _, v in D["ex3387_points"]] == [0] + cumul, "figure 3387 : points reportés")
q = D["ex3390"]
cotes_ok(q, {("A", "B"): 32, ("B", "C"): 18.5, ("C", "D"): 12, ("D", "E"): 25, ("E", "A"): 14.5}, "3390")
check(convexe([q[c] for c in "ABCDE"]), "figure 3390 non convexe")
a_, b_ = q["portail"]
check(abs(b_ - a_ - 3.5) < EPS and 0 < a_ < b_ < 32, "figure 3390 : portail")
q = D["ex3391"]
cotes_ok(q, {("V", "M"): 2.4, ("M", "L"): 1.8, ("L", "C"): 3.15, ("C", "F"): .95, ("F", "V"): 1.7, ("L", "F"): 2.6}, "3391")
cyc = [q[c] for c in "VMLCF"]
simple = True
for i in range(5):
    for j in range(5):
        if abs(i - j) > 1 and {i, j} != {0, 4}:
            if segments_se_coupent(cyc[i], cyc[(i + 1) % 5], cyc[j], cyc[(j + 1) % 5]):
                simple = False
check(simple, "figure 3391 : le circuit se recoupe")
q = D["ex3396"]
cotes_ok(q, {("A", "B"): 120, ("B", "C"): 95, ("C", "D"): 80, ("D", "E"): 110, ("E", "F"): 75, ("F", "A"): 70}, "3396")
check(convexe([q[c] for c in "ABCDEF"]), "figure 3396 non convexe")
r = q["ravito"]
check(abs(d(q["D"], r) - 55) < EPS and abs(d(r, q["E"]) - 55) < EPS, "figure 3396 : ravitaillement au milieu de [DE]")
check(D["regles"]["3377"] == [("A", "B", 0, 5), ("C", "D", 1, 7.5), ("E", "F", 2, 4.7)], "figure 3377 : segments")
check(D["regles"]["cours"] == [("M", "N", 1, 5.8)], "figure cours : segment MN")
check([v for _, v in D["ex3384"]] == sorted(sauts.values()) and [n for n, _ in D["ex3384"]] == ordre, "figure 3384 : sauts")

FG = fig.FIGURES
# les figures d'énoncé ne donnent pas la réponse
for nom, interdits in (("ex3377_enonce", ["6{,}5", "27$", "2{,}7", "AB ="]), ("ex3380_enonce", ["20", "P ="]),
                       ("ex3385_enonce_triangle_hexagone", ["15"]), ("ex3385_enonce_efgh", ["16", "3{,}2"]),
                       ("ex3387_enonce", ["accol", "2{,}5$~cm"]), ("ex3390_enonce", ["102", "98{,}5", "12$~m", "25$~m"]),
                       ("ex3391_enonce", ["10\\,000", "8{,}5"]), ("ex3396_enonce", ["70", "550", "ravitaillement"])):
    for x in interdits:
        check(x not in FG[nom], f"figure {nom} : contient la réponse « {x} »")
# les figures portent les données de l'énoncé
for nom, attendus in (("ex3390_enonce", ["$120$~dm", "$2{,}5$~dam", "$18{,}5$~m", "$14{,}5$~m", "$AB = 32$~m", "$3{,}5$~m"]),
                      ("ex3391_enonce", ["$2{,}4$~km", "$1\\,800$~m", "$3{,}15$~km", "$950$~m", "$1{,}7$~km", "$2{,}6$~km"]),
                      ("ex3396_enonce", ["$1{,}2$~hm", "$95$~m", "$8$~dam", "$0{,}11$~km", "$750$~dm"]),
                      ("ex3380_enonce", ["$5$~cm", "$3{,}5$~cm", "$4$~cm", "$3$~cm", "$4{,}5$~cm", "$6$~cm"]),
                      ("ex3385_enonce_efgh", ["$4$~cm", "$32$~mm", "$0{,}05$~m", "$3{,}8$~cm"]),
                      ("cours_klmn", ["$3$~cm", "$2{,}5$~cm", "$4$~cm", "$35$~mm"])):
    for x in attendus:
        check(x in FG[nom], f"figure {nom} : donnée « {x} » absente")
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for genre in corr.values():
    for places in genre.values():
        for v in places.values():
            check((ICI / "figures" / "images" / v["fichier"]).exists(), f"image absente {v['fichier']}")
print("figures : côtés, points et contenus contrôlés")


# ------------------------------------------------------------------ 4. structure
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", exos, flags=re.M) if b.strip()]
check(len(blocs) == 10, f"{len(blocs)} exercices au lieu de 10")
types = [b.splitlines()[0].replace("===", "").strip().split(" - ")[0] for b in blocs]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"],
      f"progression {types}")
ids = [int(re.search(r"^Id:\s*(\d+)", b, re.M).group(1)) for b in blocs]
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
en_ligne = {e["id"] for e in meta["exercices"]}
retires = {int(m.group(1)) for m in re.finditer(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8"), re.M)}
check(len(set(ids)) == 10 and set(ids) <= en_ligne, "Id gardés")
check(not (set(ids) & retires) and set(ids) == en_ligne and not (retires & en_ligne) and len(retires) == 11,
      "les 10 gardés doivent être en ligne et les 11 retirés n'y être plus")
for b in blocs:
    titre = b.splitlines()[0]
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    so = b.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", en, re.M))
    check(nq == len(re.findall(r"^## Question \d+", et, re.M)), f"{titre} : une partie de corrigé par question")
    check(nq == len(re.findall(r"^\d+\. ", so, re.M)), f"{titre} : une réponse courte par question")
    for bloc in ("::: methode", "::: etape", "::: resultat"):
        check(et.count(bloc) >= nq, f"{titre} : {bloc} manquant")
    check("::: attention" in et or "::: retenir" in et, f"{titre} : ni erreur fréquente ni « à retenir »")
    check(re.search(r"^Difficulté: (easy|medium|hard)$", b, re.M) is not None, f"{titre} : difficulté")
tout = cours + fiche + exos
check("brevet" not in tout.lower(), "mention du brevet")
check("\\pi" not in tout and "π" not in tout, "le cercle (π) relève de la notion 136")
check("tableau de conversion" not in tout.lower(), "tableau de conversion")
check(cours.startswith("Titre: Longueurs et périmètres") and fiche.startswith("Titre: Résumé : Longueurs et périmètres"), "titres")
# exemples du cours et de la fiche différents des exercices
for x in ("3{,}42", "98{,}5", "2{,}5$ km", "3{,}15", "1{,}2$ hm", "47$ mm", "7{,}5 - 1", "14{,}2", "19{,}3", "13{,}5 \\div 3"):
    check(x not in cours and x not in fiche, f"exemple du cours repris d'un exercice : {x}")

# ------------------------------------------------------------------ bilan
print(f"\n{ok} contrôles réussis, {len(ko)} échec(s)")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
