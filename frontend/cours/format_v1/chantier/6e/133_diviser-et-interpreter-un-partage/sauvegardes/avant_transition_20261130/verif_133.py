# -*- coding: utf-8 -*-
"""Vérification de la notion 133 (6e : diviser et interpréter un partage).

1. Toutes les égalités et inégalités numériques écrites dans le cours, la fiche et
   les exercices (formules $…$ et $$…$$, chaînes aligned, \\dfrac) sont recalculées
   en rationnels exacts (sympy). Les erreurs citées volontairement doivent être fausses.
2. Les réponses des exercices (liste explicite) sont recalculées : divisions
   euclidiennes (a = bq + r, 0 <= r < b), quotients décimaux, arrondis,
   interprétations (q, q + 1, reste, ce qui manque), diviseurs, critères.
3. Figures : chaque division posée est refaite pas à pas indépendamment
   (lignes de la figure = produits et restes partiels), quotient et reste écrits ;
   paquets, tables, pages, cars, salades, rectangles et barres comptés ;
   figure d'énoncé sans la réponse.
4. Structure : 10 exercices (3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse),
   10 gardés + 11 retirés = 21 Id en ligne, chaque corrigé complet, aucune mention
   du brevet, critères par 3 et 9 seulement en « Pour aller plus loin »,
   exemples du cours différents de ceux des exercices.

    python verif_133.py
"""
import json
import re
import sys
from pathlib import Path

from sympy import Rational, divisors, floor, ceiling

ICI = Path(__file__).resolve().parent
ok, ko = 0, []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        ko.append(msg)


Q = Rational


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


# erreurs citées volontairement (elles doivent être fausses)
ERREURS_VOULUES = {
    r"3 \times 3{,}33 = 10",            # 3261, question 4 c (affirmation à réfuter)
    r"10 \div 3 = 3{,}33",              # 3261, erreur fréquente
    r"\dfrac{25}{6} = 4{,}17",          # fiche, erreur classique 4
}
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
    blocs = [p for b in blocs for p in re.split(r"\\q?quad|\\text\{[^}]*\}", b)]
    for b in blocs:
        b = b.replace("\\begin{aligned}", "").replace("\\end{aligned}", "")
        b = " ".join(b.split("\\\\"))
        if "\\ldots" in b or "\\approx" in b:
            continue
        if not re.search(r"=|\\lt|\\gt|\\le|\\neq|<", b):
            continue
        b2 = b.strip()
        if b2 in ERREURS_VOULUES:
            n += 1
            a, c = b2.split("=")
            check(eval_exacte(latex_vers_python(a)) != eval_exacte(latex_vers_python(c)), f"{ou} : l'erreur citée « {b2} » est en fait juste")
            continue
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


cours = (ICI / "cours_279.txt").read_text(encoding="utf-8")
fiche = (ICI / "fiche_202.txt").read_text(encoding="utf-8")
exos = (ICI / "exercices.txt").read_text(encoding="utf-8")
n_rel = relations(cours, "cours") + relations(fiche, "fiche") + relations(exos, "exercices")
check(n_rel >= 150, f"trop peu de relations contrôlées ({n_rel})")
print(f"égalités et inégalités recalculées dans les textes : {n_rel}")


# ------------------------------------------------------------------ 2. réponses
def euc(a, b):
    """Division euclidienne contrôlée : (q, r) avec a = bq + r et 0 <= r < b."""
    q, r = int(floor(Q(a, b))), a - b * int(floor(Q(a, b)))
    check(a == b * q + r and 0 <= r < b, f"division euclidienne {a} / {b}")
    return q, r


def contenants(a, b):
    """Nombre de groupes pour TOUT ranger : q + 1 si r > 0."""
    return int(ceiling(Q(a, b)))


def arrondi(x, n):
    """Arrondi au 10^-n le plus proche (x positif)."""
    return Q(int(floor(Q(x) * 10 ** n + Q(1, 2))), 10 ** n)


def div2(n):
    return n % 10 in (0, 2, 4, 6, 8)


def div5(n):
    return n % 10 in (0, 5)


def div10(n):
    return n % 10 == 0


REP = [
    # ---- cours et fiche
    (Q(35, 5), 7), (euc(29, 6), (4, 5)), (6 * 3 + 11, 29), (euc(853, 4), (213, 1)), (euc(875, 23), (38, 1)),
    ([23 * k for k in range(1, 5)], [23, 46, 69, 92]), (euc(87, 23), (3, 18)), (23 * 8, 184),
    (euc(1845, 9), (205, 0)), (int(floor(Q(2026, 45))), 45), (euc(2026, 45), (45, 1)),
    (euc(102, 8), (12, 6)), (contenants(102, 8), 13), (8 - 6, 2), (euc(200, 60), (3, 20)),
    (Q(29, 6), 4 + Q(5, 6)), (Q(13, 4), Q("3.25")), (euc(13, 4), (3, 1)), (euc(10, 4), (2, 2)), (Q(20, 4), 5),
    (Q(2, 8), Q("0.25")), (euc(200, 30), (6, 20)), (arrondi(Q(25, 6), 2), Q("4.17")), (Q("4.17") * 6, Q("25.02")),
    (Q("4.16") * 6 <= 25, True), (euc(63, 7), (9, 0)), (euc(65, 7), (9, 2)), (euc(98, 7), (14, 0)),
    ((div2(3470), div5(3470), div10(3470)), (True, True, True)), ((div2(2515), div5(2515), div10(2515)), (False, True, False)),
    (divisors(18), [1, 2, 3, 6, 9, 18]), (euc(150, 12), (12, 6)), (12 - 6, 6),
    # ---- 3251
    (Q(48, 6), 8), (Q(84, 4), 21), (Q(90, 15), 6), (Q(56, 7), 8),
    # ---- 3253
    (euc(47, 6), (7, 5)), (6 * 7 <= 47 < 6 * 8, True), (6 * 6 + 11, 47), (11 >= 6, True), (6 - 5, 1), (47 + 1, 6 * 8),
    # ---- 3256
    (euc(917, 4), (229, 1)), (euc(1432, 7), (204, 4)), (euc(6048, 8), (756, 0)), (7 * 24 + 4, 172), (7 * 200, 1400),
    # ---- 3258
    ([24 * k for k in range(1, 10)], [24, 48, 72, 96, 120, 144, 168, 192, 216]), (euc(1000, 24), (41, 16)),
    (euc(3785, 37), (102, 11)), (int(floor(Q(7000, 58))), 120), (str(float(Q(7000, 58)))[:8], "120.6896"),
    (euc(7000, 58), (120, 40)), (euc(1010, 24), (42, 2)), (24 * 41 + 26, 1010),
    # ---- 3260
    (euc(250, 12), (20, 10)), (contenants(250, 12), 21), (12 - 10, 2), (euc(295, 18), (16, 7)),
    (euc(200, 15), (13, 5)), (euc(500, 60), (8, 20)), (euc(157, 6), (26, 1)),
    # ---- 3262
    ([(div2(n), div5(n), div10(n)) for n in (345, 1270, 8006, 735, 4441)],
     [(False, True, False), (True, True, True), (True, False, False), (False, True, False), (False, False, False)]),
    (euc(91, 7), (13, 0)), (euc(100, 8), (12, 4)), (euc(132, 6), (22, 0)), (euc(252, 9), (28, 0)),
    (divisors(28), [1, 2, 4, 7, 14, 28]), (euc(28, 3), (9, 1)), (euc(28, 5), (5, 3)), (euc(28, 6), (4, 4)),
    ([d for d in range(2, 11) if 36 % d == 0], [2, 3, 4, 6, 9]), ([36 // d for d in (2, 3, 4, 6, 9)], [18, 12, 9, 6, 4]),
    (euc(36, 5), (7, 1)), (euc(36, 7), (5, 1)), (euc(36, 8), (4, 4)), (euc(6, 4), (1, 2)),
    # ---- 3261
    (euc(23, 4), (5, 3)), (euc(30, 4), (7, 2)), (Q(23, 4), Q("5.75")), (Q("5.75") * 4, 23), (Q("1.8") / 8, Q("0.225")),
    (euc(18, 8), (2, 2)), (euc(20, 8), (2, 4)), (euc(40, 8), (5, 0)), (Q("0.225") * 100, Q("22.5")),
    (euc(180, 25), (7, 5)), (euc(10, 3), (3, 1)), (arrondi(Q(10, 3), 2), Q("3.33")), (3 * Q("3.33"), Q("9.99")),
    (Q("3.33") < Q(10, 3) < Q("3.34"), True), (int(floor(Q(10, 3) * 1000)) % 10, 3),
    # ---- 3267
    (214 + 18, 232), (euc(232, 56), (4, 8)), (contenants(232, 56), 5), (5 * 56 - 232, 48), (56 - 8, 48),
    ([56 * k for k in range(1, 6)], [56, 112, 168, 224, 280]), (euc(214, 9), (23, 7)), (contenants(214, 9), 24),
    (str(float(Q(1550, 214)))[:6], "7.2429"), (arrondi(Q(1550, 214), 2), Q("7.24")), (Q("7.24") * 214, Q("1549.36")),
    (1550 - Q("1549.36"), Q("0.64")), (Q("7.25") * 214, Q("1551.5")), (Q("7.25") * 214 >= 1550, True),
    (int(ceiling(Q(1550, 214) * 100)), 725), (euc(95, 60), (1, 35)), (8 * 60 + 10 + 95, 9 * 60 + 45),
    # ---- 3268
    ([d for d in range(5, 11) if 84 % d == 0], [6, 7]), (84 // 6, 14), (84 // 7, 12), (euc(84, 8), (10, 4)), (euc(84, 9), (9, 3)),
    ([n for n in range(100, 151) if n % 10 == 0 and n % 7 == 0], [140]),
    ([euc(n, 7) for n in (100, 110, 120, 130, 140, 150)], [(14, 2), (15, 5), (17, 1), (18, 4), (20, 0), (21, 3)]),
    (140 // 10, 14), (140 // 7, 20), (Q("13.5") / 6, Q("2.25")), (euc(13, 6), (2, 1)), (euc(15, 6), (2, 3)),
    (euc(30, 6), (5, 0)), (euc(158, 12), (13, 2)), (12 - 2, 10), (158 + 10, 12 * 14),
    # ---- 3271
    (euc(347, 25), (13, 22)), (euc(34, 25), (1, 9)), (euc(97, 25), (3, 22)), (contenants(347, 25), 14), (25 * 13, 325),
    (14 * 25 - 347, 3), (euc(420, 8), (52, 4)), (euc(20, 8), (2, 4)), (Q(5000, 400), Q("12.5")), (euc(5000, 400), (12, 200)),
    (Q(200, 400), Q(1, 2)), (Q(2082, 4), Q("520.5")), (Q("520.5") * 4, 2082),
    ([d for d in (3, 4, 5, 6) if 45 % d == 0], [3, 5]), (45 // 3, 15), (45 // 5, 9), (euc(45, 4), (11, 1)), (euc(45, 6), (7, 3)),
]
for i, (calc, attendu) in enumerate(REP):
    check(calc == attendu, f"réponse n° {i} : {calc} ≠ {attendu}")
print(f"réponses recalculées : {len(REP)}")

# ------------------------------------------------------------------ 3. figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

FG = FIG.FIGURES
NUM = r"(-?[\d.]+)"


def lignes_division(code):
    """Lignes de chiffres (y < 0) de la figure, de haut en bas : [(texte, x_du_dernier_chiffre, couleur)]."""
    lu = {}
    for m in re.finditer(r"\\node\[chiffre,text=([^\],]+)[^\]]*\] at \(" + NUM + "," + NUM + r"\) \{\$(\d)\$\};", code):
        coul, x, y, c = m.group(1), float(m.group(2)), float(m.group(3)), m.group(4)
        if y < 0:
            lu.setdefault(round(-y / FIG.RH), []).append((x, c, coul))
    out = []
    for i in sorted(lu):
        cs = sorted(lu[i])
        out.append(("".join(c for _, c, _ in cs), cs[-1][0], cs[-1][2]))
    return out


def simulation(dividende, b, zeros):
    """Division posée refaite indépendamment : lignes attendues (texte) et quotient."""
    ent, dec = (dividende.split(",") + [""])[:2]
    ch = [int(c) for c in ent + dec] + [0] * zeros
    i, p = 0, ch[0]
    while p < b and i < len(ch) - 1:
        i += 1
        p = p * 10 + ch[i]
    lignes, premier, qch = [], True, []
    while True:
        c, r = divmod(p, b)
        qch.append((i, c))
        if c > 0:
            if not premier:
                lignes.append(str(p))
            lignes.append(str(c * b))
        premier = False
        if i == len(ch) - 1:
            break
        i += 1
        p = r * 10 + ch[i]
    lignes.append(str(r))
    k = len(ent)
    q = sum(Q(c) * Q(10) ** (k - 1 - j) for j, c in qch)
    return lignes, q, Q(r) * Q(10) ** (k - len(ch))


DIVISIONS = {
    # nom : (dividende, diviseur, zéros ajoutés, quotient écrit, quotient exact attendu, reste attendu)
    "cours_division_annotee": ("853", 4, 0, "213", Q(213), Q(1)),
    "cours_division_23": ("875", 23, 0, "38", Q(38), Q(1)),
    "cours_division_decimale": ("25", 6, 4, r"4{,}1666\ldots", None, None),
    "ex3256_a_corrige": ("917", 4, 0, "229", Q(229), Q(1)),
    "ex3256_b_corrige": ("1432", 7, 0, "204", Q(204), Q(4)),
    "ex3256_c_corrige": ("6048", 8, 0, "756", Q(756), Q(0)),
    "ex3258_a_corrige": ("1000", 24, 0, "41", Q(41), Q(16)),
    "ex3258_b_corrige": ("3785", 37, 0, "102", Q(102), Q(11)),
    "ex3261_jus_corrige": ("1,8", 8, 2, r"0{,}225", Q("0.225"), Q(0)),
    "ex3261_ruban_corrige": ("10", 3, 3, r"3{,}333\ldots", None, None),
    "ex3267_division_corrige": ("232", 56, 0, "4", Q(4), Q(8)),
    "ex3271_dossards_corrige": ("347", 25, 0, "13", Q(13), Q(22)),
    "ex3271_dons_corrige": ("2082", 4, 1, r"520{,}5", Q("520.5"), Q(0)),
}
for nom, (a, b, z, qtxt, qatt, ratt) in DIVISIONS.items():
    code = FG[nom]
    att, q, r = simulation(a, b, z)
    lues = lignes_division(code)
    check([t for t, _, _ in lues] == att, f"{nom} : lignes {[t for t, _, _ in lues]} au lieu de {att}")
    check(("{$%s$}" % qtxt) in code, f"{nom} : quotient « {qtxt} » non écrit")
    check(("{$%d$}" % b) in code, f"{nom} : diviseur {b} non écrit")
    # chaque ligne de soustraction est un multiple du diviseur ; dernière ligne = reste < b
    # lignes : produit, nombre partiel, produit, …, reste ; partiel - produit = reste suivant
    check(all(int(t) % b == 0 for t in att[0:-1:2]), f"{nom} : produit non multiple de {b}")
    check(all(0 <= int(p) - int(m) < b for p, m in zip(att[1:-1:2], att[2:-1:2])), f"{nom} : soustraction partielle fausse")
    check(int(att[-1]) < b, f"{nom} : reste {att[-1]} trop grand")
    valeur = Q(int(a.replace(",", "")), 10 ** len((a.split(",") + [""])[1]))
    check(q * b + r == valeur, f"{nom} : q × b + r ≠ dividende")
    if qatt is not None:
        check(q == qatt and r == ratt, f"{nom} : quotient {q}, reste {r}")
        if "," not in a and z == 0:
            eg = "$%s = %d \\times %s + %d$" % (FIG.grand(a), b, qtxt, int(ratt))
            check(eg in code, f"{nom} : égalité « {eg} » absente")
    # quotient et reste en vert dans les corrigés, en bleu dans le cours
    coul = "otGreenDark" if nom.startswith("ex") else "otNavy"
    if qatt is not None:
        check(lues[-1][2] == coul, f"{nom} : reste en {lues[-1][2]} au lieu de {coul}")
        check(("text=%s,font" % coul) in code, f"{nom} : quotient pas en {coul}")
# divisions qui ne s'arrêtent pas : le reste revient (cycle) et le quotient affiché est juste
for nom, a, b, z, qdeb in (("cours_division_decimale", "25", 6, 4, Q("4.1666")), ("ex3261_ruban_corrige", "10", 3, 3, Q("3.333"))):
    att, q, r = simulation(a, b, z)
    check(q == qdeb, f"{nom} : quotient tronqué {q}")
    check(Q(int(a)) / b - q > 0 and Q(int(a)) / b - q < Q(1, 10 ** z), f"{nom} : troncature")
    check(att.count(att[-3]) >= 2, f"{nom} : le reste ne revient pas")
    check("otOrange" in FG[nom], f"{nom} : restes répétés non signalés en orange")
check(all(f"cours_division_annotee" for _ in [0]) and all(m in FG["cours_division_annotee"] for m in ("{dividende}", "{diviseur}", "{quotient}", "{reste}")), "potence annotée : un nom manque")


# paquets : nombre de jetons dans les paquets et dans le reste
def jetons(code, coul):
    return len(re.findall(r"\\fill\[" + re.escape(coul) + r"\] \([^)]*\) circle \([\d.]+pt\);", code))


def cadres(code, coul):
    return len(re.findall(r"\\draw\[" + re.escape(coul) + r",line width=\.8pt,rounded corners=4pt", code))


for nom, total, taille, coul in (("cours_paquets", 29, 6, "otNavy"), ("ex3253_corrige", 47, 6, "otGreenDark")):
    q, r = divmod(total, taille)
    check(cadres(FG[nom], coul) == q, f"{nom} : {cadres(FG[nom], coul)} paquets au lieu de {q}")
    check(jetons(FG[nom], "otNavy") == q * taille and jetons(FG[nom], "otOrange") == r, f"{nom} : jetons")
    check(f"${total} = {taille} \\times {q} + {r}$" in FG[nom], f"{nom} : égalité")
# énoncé 3253 : 47 billes, un sachet vide, rien de la réponse
check(jetons(FG["ex3253_enonce"], "otNavy") == 47, "ex3253_enonce : 47 billes")
check("otGreen" not in FG["ex3253_enonce"] and "otOrange" not in FG["ex3253_enonce"] and "times" not in FG["ex3253_enonce"], "ex3253_enonce : réponse visible")
check(FG["ex3253_enonce"].count("fill=white] (") == 6, "ex3253_enonce : sachet de 6 places")
# tables : 12 tables de 8 + 6 personnes + 2 places libres
code = FG["cours_tables"]
check(jetons(code, "otNavy") == 96 and jetons(code, "otOrange") == 6, "cours_tables : personnes assises")
check(code.count("fill=white] (") == 2 and code.count("rounded corners=2pt,fill=otSky") == 13, "cours_tables : 13 tables, 2 places libres")
check(96 + 6 == 102, "cours_tables : total 102")
# album : 20 pages de 12 + 10 photos
code = FG["ex3260_corrige"]
check(code.count(r"\fill[otGreen!70]") == 240 and code.count(r"\fill[otOrange]") == 10, "ex3260 : photos")
check(code.count("otMuted,line width=.6pt,fill=white") == 21, "ex3260 : 21 pages")
# cars : 4 pleins + 8 personnes, 48 places libres, longueurs proportionnelles
code = FG["ex3267_cars_corrige"]
check(code.count("{$56$ personnes}") == 4 and "{$8$}" in code and "{$48$ places libres}" in code, "ex3267_cars : étiquettes")
check("rectangle (5.6," in code and "rectangle (0.8," in code, "ex3267_cars : longueurs 56 et 8")
# salades : 84 dans chaque disposition, 14 + 12 rangs encadrés
code = FG["ex3268_corrige"]
check(code.count("circle (3.3pt)") == 2 * 84, "ex3268 : 2 × 84 salades")
check(code.count("rounded corners=3pt") == 14 + 12, "ex3268 : 26 rangs")
# rectangles de 28
code = FG["ex3262_corrige"]
for l, h in ((28, 1), (14, 2), (7, 4)):
    check(f"$28 = {l} \\times {h}$" in code and l * h == 28, f"ex3262 : rectangle {l} × {h}")
check("$1$ ; $2$ ; $4$ ; $7$ ; $14$ ; $28$" in code, "ex3262 : liste des diviseurs")


# barres
def parts(code, fond):
    return len(re.findall(r"\\filldraw\[fill=" + re.escape(fond) + r",", code))


check(parts(FG["ex3251_corrige"], "otGreen!12") == 6 and FG["ex3251_corrige"].count(r"{$\mathbf{8}$}") == 6, "ex3251 a : 6 parts de 8")
check(parts(FG["ex3251_corrige"], "otSky") == 8 and FG["ex3251_corrige"].count("{$6$}") == 8, "ex3251 b : 8 parts de 6")
check(parts(FG["cours_deux_sens"], "otSky") == 5 + 4 and FG["cours_deux_sens"].count("{?}") == 5, "cours_deux_sens")
code = FG["ex3261_verres_corrige"]
check(parts(code, "otGreen!12") == 7 and code.count("{$25$}") == 7 and "otOrange!25" in code, "ex3261 verres : 7 × 25 + 5")
check(f"rectangle ({FIG.f(7 * 25 * .031 + 5 * .031)},.7)" in code, "ex3261 verres : longueur du reste")
code = FG["ex3271_tours_corrige"]
check(parts(code, "otGreen!12") == 12, "ex3271 tours : 12 tours")
check(f"rectangle ({FIG.f(5000 * .00105)},.6)" in code, "ex3271 tours : demi-tour de 200 m")
# figures d'énoncé : aucune autre ; figures de corrigé nommées « corrige »
for nom in FG:
    check(nom.startswith("cours_") or nom.endswith("_enonce") or nom.endswith("_corrige"), f"nom de figure {nom}")

# ------------------------------------------------------------------ 4. structure
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
ids_en_ligne = {e["id"] for e in meta["exercices"]}
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", exos, flags=re.M) if b.strip()]
ids_gardes = [int(re.search(r"^Id:\s*(\d+)", b, re.M).group(1)) for b in blocs]
retires = [int(m.group(1)) for m in re.finditer(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8"), re.M)]
check(len(blocs) == 10, f"{len(blocs)} exercices au lieu de 10")
check(len(retires) == 11, f"{len(retires)} retirés au lieu de 11")
check(set(ids_gardes) == ids_en_ligne and not set(ids_gardes) & set(retires) and not set(retires) & ids_en_ligne,
      "les 10 gardés doivent être en ligne et les retirés n'y être plus")
types = [b.splitlines()[0].replace("===", "").strip().split(" - ")[0] for b in blocs]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["Synthèse"], f"progression {types}")
titres = [b.splitlines()[0] for b in blocs]
check(len(set(titres)) == 10, "titres en double")
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b in blocs:
    t = b.splitlines()[0]
    eid = re.search(r"^Id:\s*(\d+)", b, re.M).group(1)
    en = b.split("Énoncé:")[1].split("Étapes:")[0]
    et = b.split("Étapes:")[1].split("Solution:")[0]
    nq_enonce = len(re.findall(r"^\d+\. ", en, re.M))
    nq_etapes = len(re.findall(r"^## Question \d+", et, re.M))
    check(nq_enonce == nq_etapes, f"{t} : {nq_enonce} questions, {nq_etapes} corrigées")
    check(et.count("::: methode") >= nq_etapes and et.count("::: resultat") >= nq_etapes, f"{t} : méthode / résultat manquant")
    check(et.count("::: etape") >= nq_etapes, f"{t} : une question sans étape")
    check("::: attention" in et or "::: retenir" in et, f"{t} : ni erreur fréquente ni « À retenir »")
    sol = b.split("Solution:")[1]
    check(len(re.findall(r"^\d+\. ", sol, re.M)) == nq_enonce, f"{t} : solution incomplète")
    check(re.search(r"^Difficulté: (easy|medium|hard)$", b, re.M) is not None, f"{t} : difficulté")
    for zone, txt in (("énoncé", en), ("étapes", et)):
        for n in re.findall(r"\[IMAGE_(\d+)\]", txt):
            fic = corr["exercices"].get(eid, {}).get(n, {}).get("fichier", "")
            check(fic != "", f"{t} : [IMAGE_{n}] sans figure")
            if zone == "énoncé":
                check("corrige" not in fic, f"{t} : figure de corrigé {fic} dans l'énoncé")
            else:
                check("enonce" not in fic, f"{t} : figure d'énoncé {fic} dans le corrigé")
    # toutes les figures déclarées pour cet exercice sont appelées
    for n in corr["exercices"].get(eid, {}):
        check(f"[IMAGE_{n}]" in b, f"{t} : figure {n} déclarée mais non appelée")
tout = (cours + fiche + exos).lower()
check("brevet" not in tout, "mention du brevet")
check("\t" not in cours + fiche + exos, "tabulation dans un texte")
check(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", cours + fiche + exos), "caractère de contrôle")
check(cours.startswith("Titre: Diviser et interpréter un partage\n"), "titre du cours")
check(fiche.startswith("Titre: Résumé : Diviser et interpréter un partage\n"), "titre de la fiche")
for n in range(1, 7):
    check(f"[IMAGE_{n}]" in cours and str(n) in corr["cours"]["279"], f"cours : [IMAGE_{n}]")
for n in range(1, 3):
    check(f"[IMAGE_{n}]" in fiche and str(n) in corr["fiches"]["202"], f"fiche : [IMAGE_{n}]")
# programme de 6e : critères par 3 et 9 seulement en « Pour aller plus loin » (cours), jamais dans les exercices
check("somme des chiffres" not in exos.lower(), "critère par 3 ou 9 dans un exercice")
check(cours.count("somme des chiffres") == 1 and "Pour aller plus loin" in cours, "critères 3 et 9 hors « Pour aller plus loin »")
check("produit en croix" not in tout and "équation" not in tout, "notion hors programme de 6e")
# exemples du cours différents des exercices
for ex in ("853", "875", r"$29$ jetons", "$35$ billes", r"1\,845", r"2\,026", "$102$ personnes", r"$13$ €", r"25 \div 6", r"$2$ L",
           r"63 = 7", r"65 = 7", r"98 = 7", r"3\,470", r"2\,515", "$18$ :", "$150$ cahiers", "$200$ min", "cahiers"):
    check(ex not in exos, f"exemple du cours repris dans un exercice : {ex}")

print(f"\n{ok} contrôles réussis, {len(ko)} échec(s)")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
