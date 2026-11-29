# -*- coding: utf-8 -*-
"""Vérification de la notion 132 (6e : les fractions comme nombres).

1. Toutes les égalités et inégalités numériques écrites dans le cours, la fiche et
   les exercices (formules $…$ et $$…$$, chaînes aligned, fractions \\dfrac) sont
   recalculées en rationnels exacts (sympy). Les erreurs d'élèves citées doivent être fausses.
2. Les réponses des exercices (liste explicite) sont recalculées en fractions exactes.
3. Figures : abscisses des points des demi-droites = fractions écrites dessous,
   divisions posées refaites pas à pas, guide-âne (points équidistants), barres
   (nombre de parts, longueurs), figures d'énoncé sans la réponse.
4. Structure : 10 exercices (3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse),
   10 gardés + 11 retirés = 21 Id en ligne, chaque corrigé complet, aucune mention
   du brevet, exemples du cours différents de ceux des exercices.

    python verif_132.py
"""
import json
import re
import sys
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

# ------------------------------------------------------------------ 1. égalités et inégalités du texte
def latex_vers_python(expr):
    e = expr
    e = e.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\ ", "").replace("\\quad", " ").replace("\\qquad", " ")
    e = e.replace("\\times", "*").replace("\\div", "/").replace("\\left", "").replace("\\right", "")
    prec = None
    while prec != e:
        prec = e
        e = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace("{", "(").replace("}", ")")
    e = e.replace("&", "").strip()
    return e


# erreurs citées volontairement dans les textes (elles doivent être fausses)
ERREURS_VOULUES = {
    r"3 \times \dfrac{3}{5} = 5",          # 3275, question 4 b (affirmation fausse à corriger)
    r"\dfrac{2}{3} = \dfrac{3}{4}",        # 3279, affirmation de Léa
    r"\dfrac{1}{3} = 0{,}33",              # fiche, erreur classique 4
    r"\dfrac{2}{3} = 0{,}67",              # 3278, erreur fréquente
}
SUR = re.compile(r"^[0-9.+\-*/() ]+$")


def eval_exacte(e):
    e = re.sub(r"(\d+(?:\.\d+)?)", r"Rational('\1')", e)
    return eval(e, {"Rational": Rational})


def relations(texte, ou):
    n = 0
    blocs = re.findall(r"\$\$(.*?)\$\$", texte, flags=re.S)
    reste = re.sub(r"\$\$.*?\$\$", " ", texte, flags=re.S)
    blocs += re.findall(r"\$([^$]+)\$", reste)
    # deux formules côte à côte (séparées par \quad ou \qqquad) : contrôlées séparément
    blocs = [p for b in blocs for p in re.split(r"\\q?quad", b)]
    for b in blocs:
        b = b.replace("\\begin{aligned}", "").replace("\\end{aligned}", "")
        lignes = [x for x in b.split("\\\\")] if "aligned" in b or "\\\\" in b else [b]
        # une chaîne aligned : on la recolle (les lignes commencent par « &= »)
        b = " ".join(lignes)
        if "\\ldots" in b or "\\approx" in b or "\\text" in b:
            continue
        if not re.search(r"=|\\lt|\\gt|\\neq", b):
            continue
        b2 = b.strip()
        if b2 in ERREURS_VOULUES:
            n += 1
            a, c = b2.split("=")
            check(eval_exacte(latex_vers_python(a)) != eval_exacte(latex_vers_python(c)), f"{ou} : l'erreur citée « {b2} » est en fait juste")
            continue
        # découpage en morceaux et opérateurs
        morceaux = re.split(r"(=|\\lt|\\gt|\\neq)", b2)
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
            bon = {"=": u == v, "\\lt": u < v, "\\gt": u > v, "\\neq": u != v}[op]
            check(bon, f"{ou} : relation fausse « {b2} » -> {vals}")
    return n


cours = (ICI / "cours_135.txt").read_text(encoding="utf-8")
fiche = (ICI / "fiche_203.txt").read_text(encoding="utf-8")
exos = (ICI / "exercices.txt").read_text(encoding="utf-8")
n_rel = relations(cours, "cours") + relations(fiche, "fiche") + relations(exos, "exercices")
check(n_rel >= 150, f"trop peu de relations contrôlées ({n_rel})")
print(f"égalités et inégalités recalculées dans les textes : {n_rel}")


# ------------------------------------------------------------------ 2. réponses (liste explicite)
def mixte(fr_):
    """(entier, fraction < 1) d'une fraction positive."""
    e = floor(fr_)
    return int(e), fr_ - e


def quotient_cherche(b, a):
    """Nombre qui, multiplié par b, donne a."""
    x = Q(a, b)
    check(b * x == a, f"quotient {a}/{b}")
    return x


def decimal_exact(fr_):
    """Vrai si la fraction irréductible a un dénominateur de la forme 2^m 5^n."""
    d = fr_.q
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


REP = [
    # ---- cours
    (quotient_cherche(4, 3), Q(3, 4)), (4 * Q(3, 4), 3), (quotient_cherche(7, 2), Q(2, 7)), (quotient_cherche(9, 5), Q(5, 9)),
    (quotient_cherche(6, 30), 5), (Q(10, 5), 2), (mixte(Q(11, 4)), (2, Q(3, 4))), (4 + Q(1, 3), Q(13, 3)),
    (3 * Q(4, 3), 4), (Q(6, 9), Q(2, 3)), (Q(15, 10), Q(3, 2)), (Q(3, 4), Q("0.75")), (Q(7, 5), Q("1.4")),
    (Q(7, 8), Q("0.875")), (Q(12, 4), 3), (Q(37, 100), Q("0.37")), (Q(125, 10), Q("12.5")),
    (Q(3, 4) * 20, 15), (Q(5, 6) * 18, 15), (Q(1, 3) * 5, Q(5, 3)),
    (3 * Q("0.333"), Q("0.999")), (Q(1, 4), Q("0.25")), (Q(3, 2), Q("1.5")), (Q(5, 2), Q("2.5")), (Q(4, 2), 2),
    # ---- 3272
    (Q(2, 3) < 1, True), (Q(7, 10) < 1, True), (Q(6, 8) < 1, True), (Q(5, 4) > 1, True), (Q(4 + 1, 4), Q(5, 4)),
    (Q(2, 4), Q(1, 2)), (Q(1, 2) + Q(1, 2), 1), (1 - Q(1, 4), Q(3, 4)), (Q(1, 2) + Q(1, 4), Q(3, 4)), (Q(3, 4) + Q(1, 4), 1),
    (Q(180, 360), Q(1, 2)),  # figure e : moitié coloriée (180°), trois secteurs de 60° = 1/6 chacun
    # ---- 3274
    (Q(3, 5), quotient_cherche(5, 3)), (5 * Q(3, 5), 3), (Q(15, 5), 3), (Q(3, 5), Q(6, 10)), (Q(6, 10), Q("0.6")),
    (5 * Q("0.6"), 3), (mixte(Q(7, 5)), (1, Q(2, 5))), (Q(7, 5) > 1, True),
    # ---- 3273
    (Q(5, 3) > 1, True), (Q(8, 3) > 1, True), (Q(6, 3), 2), (Q(7, 3) > 1, True), (Q(2, 3) < 1, True), (Q(1, 3) < 1, True),
    (mixte(Q(8, 3))[0], 2),
    # ---- 3275
    (quotient_cherche(4, 3), Q(3, 4)), (quotient_cherche(9, 2), Q(2, 9)), (quotient_cherche(6, 5), Q(5, 6)), (quotient_cherche(3, 10), Q(10, 3)),
    (quotient_cherche(5, 35), 7), (quotient_cherche(8, 2), Q("0.25")), (quotient_cherche(4, 6), Q("1.5")), (Q(2, 8), Q(1, 4)), (Q(6, 4), Q(3, 2)),
    (Q(13, 13), 1), (7 * Q(2, 7), 2), (3 * Q(3, 5), Q(9, 5)), (3 * Q(3, 5) != 5, True), (6 * Q("0.5"), 3), (Q(3, 6), Q("0.5")),
    (5 * Q(5, 2), Q("12.5")), (quotient_cherche(5, 2), Q("0.4")), (Q(7, 4), 1 + Q(3, 4)), (Q(7, 4), Q("1.75")), (4 * Q(7, 4), 7),
    (Q(1, 4) * 7, Q(7, 4)),
    # ---- 3285
    (Q(9, 7) > 1, True), (Q(5, 12) < 1, True), (Q(8, 8), 1), (Q(13, 10) > 1, True),
    (mixte(Q(9, 4)), (2, Q(1, 4))), (mixte(Q(17, 5)), (3, Q(2, 5))), (mixte(Q(23, 6)), (3, Q(5, 6))), (mixte(Q(30, 7)), (4, Q(2, 7))),
    (2 + Q(1, 3), Q(7, 3)), (5 + Q(3, 4), Q(23, 4)), (1 + Q(7, 10), Q(17, 10)), (Q(17, 10), Q("1.7")),
    (1 + Q(3, 4), Q(7, 4)), (Q(6, 4), 1 + Q(1, 2)), (mixte(Q(13, 4)), (3, Q(1, 4))), (Q(1, 4) * 100, 25), (Q(17, 5), 2 + Q(7, 5)),
    # ---- 3279
    (Q(3, 5), Q(6, 10)), (Q(1, 2), Q(5, 10)), (Q(2, 3), Q(8, 12)), (Q(5, 4), Q(15, 12)), (Q(7, 10), Q(70, 100)),
    (Q(4, 10), Q(2, 5)), (Q(9, 12), Q(3, 4)), (Q(15, 20), Q(3, 4)), (Q(14, 7), 2), (Q(2, 3) != Q(3, 4), True),
    # ---- 3278
    (Q(7, 10), Q("0.7")), (Q(45, 100), Q("0.45")), (Q(3, 1000), Q("0.003")), (Q(128, 100), Q("1.28")),
    (Q(9, 2), Q(45, 10)), (Q(45, 10), Q("4.5")), (Q(4, 5), Q("0.8")), (Q(7, 4), Q(175, 100)), (Q(11, 25), Q(44, 100)), (Q(44, 100), Q("0.44")),
    (Q(18, 6), 3), (Q(5, 8), Q("0.625")), (Q(28, 7), 4), (decimal_exact(Q(7, 3)), False), (Q(13, 20), Q("0.65")),
    (decimal_exact(Q(5, 8)), True), (decimal_exact(Q(13, 20)), True), (decimal_exact(Q(2, 3)), False), (decimal_exact(Q(5, 6)), False),
    (3 * Q("0.6"), Q("1.8")), (3 * Q("0.67"), Q("2.01")), (3 * Q("0.667"), Q("2.001")),
    (abs(Q(2, 3) - Q("0.67")) < Q(1, 200), True), (6 * Q("0.8333333333"), Q("4.9999999998")),
    # aucun chiffre d qui donne un produit 3 × d terminé par 0 (argument de la question 4)
    (all((3 * d) % 10 != 0 for d in range(1, 10)), True),
    # ---- 3280
    (divmod(30, 7), (4, 2)), (7 * Q(3, 7), 3), (4 * Q(3, 7), Q(12, 7)), (mixte(Q(12, 7)), (1, Q(5, 7))), (7 * Q("0.43"), Q("3.01")),
    (abs(Q(3, 7) - Q("0.43")) < Q(1, 200), True), (decimal_exact(Q(3, 7)), False),
    # ---- 3286
    (Q(2, 3) * 12, 8), (12 // 3, 4), (Q(3, 4) * 10, Q("7.5")), (10 / Q(4) * 3, Q("7.5")), (Q(3 * 10, 4), Q("7.5")),
    (Q(3, 7) * 28, 12), (1 - Q(3, 7), Q(4, 7)), (Q(4, 7) * 28, 16), (Q(2, 5) * 45, 18), (45 - 18, 27),
    (Q(9, 3) * 5, 15), (Q(9, 3) * 2, 6), (Q(3, 5) * 15, 9),
    # ---- 3291
    (Q(5, 2), Q(10, 4)), (mixte(Q(7, 4)), (1, Q(3, 4))), (Q(7, 4), Q("1.75")), (Q(10, 4) - Q(7, 4), Q(3, 4)), (Q(3, 4) * 1000, 750),
    (quotient_cherche(4, 5), Q(5, 4)), (Q(5, 4), Q("1.25")), (mixte(Q(5, 3)), (1, Q(2, 3))), (decimal_exact(Q(5, 3)), False),
    (Rational(round(Q(5, 3) * 1000), 1000), Q("1.667")), (Q(2, 5) * 30, 12), (30 - 12, 18), (30 * Q(1, 4), Q(30, 4)),
    (mixte(Q(30, 4)), (7, Q(1, 2))), (int(-(-Q(30, 4) // 1)), 8), (30 - 7 * 4, 2),
]
for i, (calc, attendu) in enumerate(REP):
    check(calc == attendu, f"réponse n° {i} : {calc} ≠ {attendu}")
print(f"réponses recalculées : {len(REP)}")

# ------------------------------------------------------------------ 3. figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402

FG = FIG.FIGURES
NUM = r"(-?[\d.]+)"


def points_droite(code):
    """[(x, lettre, num, den)] d'après la séquence point / lettre / fraction de droite()."""
    out = []
    pat = re.compile(r"\\fill\[([^\]]+)\] \(" + NUM + r",0\) circle \(2\.4pt\);\n"
                     r"\\node\[anchor=south[^\]]*\] at \([^)]*\) \{\$(\w)\$\};\n"
                     r"\\node\[anchor=north[^\]]*\] at \([^)]*\) \{\$\\dfrac\{(\d+)\}\{(\d+)\}\$")
    for m in pat.finditer(code):
        out.append((float(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
    return out


DROITES = {
    "cours_droite": (2.9, {"A": Q(3, 5), "B": Q(7, 5), "C": Q(10, 5)}),
    "ex3273_corrige": (2.05, {"A": Q(1, 3), "B": Q(5, 3), "C": Q(8, 3), "D": Q(2, 3), "E": Q(6, 3), "F": Q(7, 3)}),
    "ex3285_corrige": (2.05, {"P": Q(9, 4), "Q": Q(7, 4), "R": Q(6, 4)}),
    "ex3291_corrige": (1.9, {"F": Q(7, 4), "V": Q(10, 4)}),
}
for nom, (U, att) in DROITES.items():
    pts = points_droite(FG[nom])
    check(sorted(p[1] for p in pts) == sorted(att), f"{nom} : points {[p[1] for p in pts]} au lieu de {sorted(att)}")
    for x, lettre, a, b in pts:
        check(Q(a, b) == att.get(lettre), f"{nom} : {lettre} étiqueté {a}/{b}")
        check(abs(x - U * a / b) < 1e-3, f"{nom} : {lettre} mal placé (x = {x}, attendu {U * a / b})")
# énoncé 3273 : A, B, C placés sans fraction, aux bons endroits
for lettre, k in (("A", 1), ("B", 5), ("C", 8)):
    m = re.search(r"\\fill\[otNavy\] \(" + NUM + r",0\) circle \(2\.4pt\);\n\\node\[anchor=south[^\]]*\] at \([^)]*\) \{\$" + lettre + r"\$\}", FG["ex3273_enonce"])
    check(m is not None and abs(float(m.group(1)) - 2.05 * k / 3) < 1e-3, f"ex3273_enonce : point {lettre}")
check("dfrac" not in FG["ex3273_enonce"], "ex3273_enonce : une abscisse est écrite (réponse)")
check("circle (2.4pt)" not in FG["ex3285_enonce"], "ex3285_enonce : un point est déjà placé")
check("$F$" not in FG["ex3291_enonce"] and "$V$" not in FG["ex3291_enonce"], "ex3291_enonce : F ou V déjà placé")
check("otGreen" not in FG["ex3274_enonce"] and "otGreen" not in FG["ex3279_enonce"], "énoncés 3274 / 3279 : parts de la réponse coloriées")
check("dfrac" not in FG["ex3272_enonce"], "ex3272_enonce : fractions écrites")
check("M_" not in FG["ex3280_enonce"] and "$B$" not in FG["ex3280_enonce"], "ex3280_enonce : la réponse est dessinée")
check("15" not in FG["ex3286_banderole_enonce"] and "3$ m" not in FG["ex3286_banderole_enonce"], "banderole énoncé : réponse visible")
check("otGreen" not in FG["ex3275_enonce"], "ex3275_enonce : réponse visible")


# barres : nombre de parts et de parts coloriées
def cases(code, couleur):
    return len(re.findall(r"\\filldraw\[fill=" + re.escape(couleur) + r",part\]", code))


BLEU, VERT = FIG.BLEU, FIG.VERT
check(cases(FG["ex3279_corrige"], VERT) == 6 and cases(FG["ex3279_corrige"], BLEU) == 3, "ex3279_corrige : 3 cinquièmes / 6 dixièmes")
check(f"({FIG.f(4.9 * 3 / 5)},-1.25)" in FG["ex3279_corrige"], "ex3279_corrige : trait pointillé en 3/5")
check(cases(FG["ex3279_lea_corrige"], VERT) == 5, "ex3279_lea : 2 tiers + 3 quarts")
check(cases(FG["ex3274_corrige"], VERT) == 4, "ex3274_corrige : 3 cinquièmes (Nina) + 1 part (Tom)")
# longueur de la part de Tom = 3 cinquièmes de Nina : 3U/5 avec U = 2,3
check(f"rectangle ({FIG.f(3 * 1.85 / 5)},-0.95)" in FG["ex3274_corrige"], "ex3274_corrige : part de Tom ≠ 3/5 d'unité")
check(f"rectangle ({FIG.f(7 * .85 / 4)},0.6)" in FG["ex3275_corrige"], "ex3275_corrige : part verte ≠ 7/4")
check(cases(FG["cours_egales"], BLEU) == 1 + 2 + 4, "cours_egales : 1/2, 2/4, 4/8")
check(cases(FG["cours_representations"], BLEU) == 3 + 2 + 5, "cours_representations")
check(cases(FG["cours_mixte"], BLEU) == 11, "cours_mixte : 11 quarts")
check(cases(FG["ex3272_enonce"], BLEU) == 2 + 7 + 6 + 5 + 1, "ex3272_enonce : parts coloriées")
check(FG["ex3272_enonce"].count("filldraw") == 3 + 10 + 8 + 8 + 4, "ex3272_enonce : nombre de parts")
check(cases(FG["ex3272_quarts_corrige"], VERT) == 3, "ex3272 quarts")
check(FG["ex3286_oeufs_corrige"].count("ellipse") == 12 and FG["ex3286_oeufs_corrige"].count("fill=" + VERT + ",part") == 2, "œufs : 12 œufs, 2 groupes de 4 en vert")
check(FG["ex3286_banderole_corrige"].count("{$3$ m}") == 5, "banderole : 5 parts de 3 m")
check(cases(FG["ex3286_banderole_corrige"], BLEU) == 3 and "$9$ m" in FG["ex3286_banderole_enonce"], "banderole : 3 parts peintes = 9 m")
check(FG["cours_quantite"].count("{$5$ €}") == 4 and cases(FG["cours_quantite"], VERT) == 3, "cours_quantite : 4 × 5 €, 3 parts")
for nom, mots in {"ex3272_corrige": [r"\dfrac{2}{3}", r"\dfrac{7}{10}", r"\dfrac{6}{8}", r"\dfrac{5}{4}", r"\dfrac{1}{2}"],
                  "ex3291_corrige": [r"\dfrac{3}{4}$ km"], "ex3275_corrige": [r"\dfrac{7}{4} = 1 + \dfrac{3}{4}"],
                  "cours_mixte": [r"\dfrac{11}{4} = 2 + \dfrac{3}{4}"], "ex3286_oeufs_corrige": [r"2 \times 4 = 8"],
                  "ex3286_banderole_corrige": [r"5 \times 3 = 15", "$6$ m"]}.items():
    for m in mots:
        check(m in FG[nom], f"{nom} : « {m} » absent")


# guide-âne : points verts équidistants sur le segment, sur les droites 1 … k-1
def guide(nom, k, esp):
    code = FG[nom]
    seg = re.search(r"\\draw\[otNavy,line width=1\.6pt\] \(" + NUM + r",0\) -- \(" + NUM + "," + NUM + r"\);", code)
    check(seg is not None, f"{nom} : segment absent")
    xa, xb, yb = map(float, seg.groups())
    check(abs(yb - k * esp) < 1e-6, f"{nom} : B n'est pas sur la droite {k}")
    pts = [(float(a), float(b)) for a, b in re.findall(r"\\fill\[otGreenDark\] \(" + NUM + "," + NUM + r"\) circle", code)]
    check(len(pts) == k - 1, f"{nom} : {len(pts)} points de partage au lieu de {k - 1}")
    for i, (x, y) in enumerate(pts, start=1):
        check(abs(y - i * esp) < 1e-3 and abs(x - (xa + (xb - xa) * i / k)) < 1e-3, f"{nom} : point {i} mal placé")


guide("ex3280_corrige", 7, .62)
guide("cours_guide_ane", 3, .62)


# divisions posées : simulation pas à pas
def simule(a, b, n_dec):
    """Lignes (texte, p_fin, soustraction) de la division de l'entier a (< b) par b, avec n_dec zéros."""
    lignes = []
    reste = a
    for j in range(n_dec):
        courant = reste * 10
        p = n_dec - 1 - j
        if j > 0:
            lignes.append((str(courant), p, False))
        c = courant // b
        lignes.append((str(c * b), p, True))
        reste = courant - c * b
    lignes.append((str(reste), 0, False))
    return lignes


for nom, a, b, q in (("cours_division", 1, 3, r"0{,}333\ldots"), ("ex3278_division_corrige", 2, 3, r"0{,}666\ldots")):
    code = FG[nom]
    check(q in code, f"{nom} : quotient {q}")
    att = simule(a, b, 3)
    # p_fin des soustractions de la 1re étape : le chiffre est sous les dixièmes (p = 2)
    lu = []
    for m in re.finditer(r"\\node\[chiffre,text=([^\]]+)\] at \(" + NUM + "," + NUM + r"\) \{\$(\d)\$\};", code):
        lu.append((float(m.group(3)), float(m.group(2)), m.group(4)))
    lignes_lues = {}
    for y, x, ch in lu:
        if y < 0:
            lignes_lues.setdefault(round(-y / FIG.RH), []).append((x, ch))
    reconstruit = []
    for i in sorted(lignes_lues):
        cs = sorted(lignes_lues[i])
        txt = "".join(c for _, c in cs)
        pf = round(-cs[-1][0] / FIG.CW)
        moins = re.search(r"\{\$-\$\} *;", "") is not None
        reconstruit.append((txt, pf))
    check(reconstruit == [(t, p) for t, p, _ in att], f"{nom} : lignes {reconstruit} au lieu de {[(t, p) for t, p, _ in att]}")
    check(all(int(t) % b == 0 for t, _, m in att if m), f"{nom} : soustraction non multiple de {b}")
    check(att[-1][0] == str(a), f"{nom} : le reste {a} doit revenir")

# ------------------------------------------------------------------ 4. structure
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
ids_en_ligne = {e["id"] for e in meta["exercices"]}
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", exos, flags=re.M) if b.strip()]
ids_gardes = [int(re.search(r"^Id:\s*(\d+)", b, re.M).group(1)) for b in blocs]
retires = [int(m.group(1)) for m in re.finditer(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8"), re.M)]
check(len(blocs) == 10, f"{len(blocs)} exercices au lieu de 10")
check(len(retires) == 11, f"{len(retires)} retirés au lieu de 11")
check(set(ids_gardes) == ids_en_ligne and not set(ids_gardes) & set(retires) and not set(retires) & ids_en_ligne,
      "les 10 gardés doivent être en ligne et les 11 retirés n'y être plus")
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
    # chaque [IMAGE_N] a sa figure, figures d'énoncé dans l'énoncé, de corrigé dans les étapes
    for zone, txt in (("énoncé", en), ("étapes", et)):
        for n in re.findall(r"\[IMAGE_(\d+)\]", txt):
            fic = corr["exercices"].get(eid, {}).get(n, {}).get("fichier", "")
            check(fic != "", f"{t} : [IMAGE_{n}] sans figure")
            if zone == "énoncé":
                check("corrige" not in fic, f"{t} : figure de corrigé {fic} dans l'énoncé")
            else:
                check("enonce" not in fic, f"{t} : figure d'énoncé {fic} dans le corrigé")
tout = (cours + fiche + exos).lower()
check("brevet" not in tout, "mention du brevet")
check("\t" not in cours + fiche + exos, "tabulation dans un texte")
check(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", cours + fiche + exos), "caractère de contrôle")
check(cours.startswith("Titre: Les fractions comme nombres\n"), "titre du cours")
check(fiche.startswith("Titre: Résumé : Les fractions comme nombres\n"), "titre de la fiche")
for n in range(1, 9):
    check(f"[IMAGE_{n}]" in cours and str(n) in corr["cours"]["135"], f"cours : [IMAGE_{n}]")
# exemples du cours différents des exercices
for ex in (r"\dfrac{11}{4}", r"7 \times \ldots = 2", r"\dfrac{6}{9}", r"\dfrac{15}{10}", r"\dfrac{7}{8}", r"\dfrac{12}{4}",
           r"\dfrac{13}{3}", r"\dfrac{3}{5}$, $B$", r"de $20$ €", r"\dfrac{14}{10}", r"\dfrac{75}{100}", r"$18$ L"):
    check(ex not in exos, f"exemple du cours repris dans un exercice : {ex}")
# programme : aucune notion des classes suivantes (pas de lettre inconnue x, pas de produit en croix)
check("produit en croix" not in tout and "équation" not in tout, "notion hors programme de 6e")

print(f"\n{ok} contrôles réussis, {len(ko)} échec(s)")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
