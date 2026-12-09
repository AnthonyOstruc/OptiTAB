# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les suites (1re) ».

    python -X utf8 contenu/exercices-corriges/suites-premiere/verifier.py

1. Recalcule chaque relation numérique écrite dans la page (égalités, valeurs
   approchées, inégalités) en nombres exacts, et chaque transformation
   d'expression en n ou en x par le calcul formel (sympy).
2. Refait chaque réponse par un calcul indépendant à partir des données de
   figures/figures.py : gobelets et placard, raison à partir de deux termes,
   rebonds et seuil, sommes, contrats A et B (la fonction
   Python de la page est exécutée), totaux sur 10 ans ; contrôle la FAQ.
3. Contrôle les schémas : ce qu'ils écrivent est ce que dit la page, et ceux
   des énoncés ne donnent pas la réponse.
4. Compare le « Calculateur de suite arithmétique ou géométrique »
   (scripts/ressources/outils/suite-arith-geo.js, exécuté par Node) à un calcul
   exact indépendant sur des milliers de suites tirées au hasard : terme
   général, terme de rang n, somme (additionnée terme à terme), raison et u0 à
   partir de deux termes, racines exactes, sens de variation (contrôlé sur les
   termes eux-mêmes), chaque égalité écrite recalculée, jamais « = » devant une
   valeur arrondie, refus des saisies impossibles ; ses exemples ne donnent
   aucune réponse de la page.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont le type bac en dernier).
"""
import importlib.util
import json
import math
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
SRC_FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
spec = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
fig = FIG.FIGURES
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


def ecrit(fragment, ou, quoi):
    ok(fragment in ou, f"{quoi} : « {fragment} » absent")


def tex(v):
    """Écriture de la page : -5 ; 13{,}5 ; 1\\,800 ; 2\\,059."""
    v = F(v)
    s = "-" if v < 0 else ""
    v = abs(v)
    ent = v.numerator // v.denominator
    e = f"{ent:,}".replace(",", "\\,")
    if v.denominator == 1:
        return s + e
    assert (10 ** 6 * v).denominator == 1, v
    dec = f"{float(v - ent):.6f}"[2:].rstrip("0")
    return s + e + "{,}" + dec


def arrondi(v, d):
    """Arrondi au plus proche (moitié vers le haut), en nombres exacts."""
    p = F(10) ** d
    return F(math.floor(F(v) * p + F(1, 2))) / p


# ---------------------------------------------------------------- 1. Relations numériques
def evalue(e):
    e = e.strip()
    try:
        while True:
            m = re.search(r"\\d?frac", e)
            if not m:
                break
            i, j = m.start(), m.end()
            args = []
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
    except IndexError:
        return None
    e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
         .replace("\\times", "*").replace("\\div", "/").replace("−", "-"))
    e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    if not e.strip() or not re.fullmatch(r"[\d.\s+\-*/()]+", e):
        return None
    try:
        return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", e), {"F": F})
    except (SyntaxError, ZeroDivisionError, TypeError):
        return None


def decimales(txt):
    """Nombre de décimales d'un nombre écrit seul (1\\,856{,}58 → 2), sinon None."""
    m = re.fullmatch(r"\s*-?[\d\\,]+(?:\{,\}(\d+))?\s*", txt)
    return None if not m else len(m.group(1) or "")


def proche(a, b, ta, tb):
    d = decimales(tb)
    if d is None:
        d = decimales(ta)
    if d is None:
        return abs(a - b) <= F(1, 1000) * max(abs(a), abs(b))
    return abs(a - b) <= F(1, 2) * F(10) ** -d


OPS = r"(=|<|>|\\approx|\\leqslant|\\geqslant)"
VERIF = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b,
         "\\leqslant": lambda a, b: a <= b, "\\geqslant": lambda a, b: a >= b}
nb_relations = 0
blocs_page = [b for b in re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)]
ok(all(len(re.findall(r"=|\\leqslant|\\iff|\\approx", b)) >= 2 for b in blocs_page), "bloc de calcul sans relation")
blocs_plats = [re.sub(r"\\(begin|end)\{aligned\}|&|\\\\|\{\}(?=\s)", " ", b) for b in blocs_page]
segments = blocs_plats + re.findall(r"\$([^$]+)\$", re.sub(r"\$\$.+?\$\$", " ", CORPS, flags=re.S))
for seg in segments:
    for partie in re.split(r"\\iff|;", seg):
        morceaux = re.split(OPS, partie)
        if len(morceaux) < 3:
            continue
        textes = morceaux[0::2]
        valeurs = [evalue(m) for m in textes]
        for i, op in enumerate(morceaux[1::2]):
            a, b = valeurs[i], valeurs[i + 1]
            if a is None or b is None:
                continue
            nb_relations += 1
            if op == "\\approx":
                ok(proche(a, b, textes[i], textes[i + 1]), f"valeur approchée fausse : {textes[i].strip()} ≈ {textes[i + 1].strip()} ({float(a)})")
            else:
                ok(VERIF[op](a, b), f"relation fausse dans « {partie.strip()} » : {a} {op} {b}")
ok(nb_relations >= 50, f"seulement {nb_relations} relations recalculées")

# ---------------------------------------------------------------- 2a. Calculs littéraux (sympy)
n, x = sp.symbols("n x")
R_ = sp.Rational


def meme(*exprs):
    return all(sp.simplify(a - b) == 0 for a, b in zip(exprs, exprs[1:]))


nb_identites = 0


def identite(cond, quoi):
    global nb_identites
    nb_identites += 1
    ok(cond, quoi)


# Ex1 Q3 : h(n) = h1 + (n − 1) × 1,5 = 12 + 1,5n − 1,5 = 10,5 + 1,5n
identite(meme(12 + (n - 1) * R_(3, 2), 12 + R_(3, 2) * n - R_(3, 2), R_(21, 2) + R_(3, 2) * n), "Ex1 Q3 : terme général")
ecrit("h_n &= h_1 + (n - 1) \\times 1{,}5 \\\\\n&= 12 + 1{,}5n - 1{,}5 \\\\\n&= 10{,}5 + 1{,}5n", question(1, 3), "Ex1 Q3 : calcul écrit")
ok(all(FIG.h_gob(k) == F(21, 2) + F(3, 2) * k for k in range(1, 300)), "Ex1 : h(n) = 10,5 + 1,5n pour tout n")
# Ex1 Q4 : 10,5 + 1,5n ⩽ 46 ⟺ 1,5n ⩽ 35,5
ok(FIG.PLACARD - F(21, 2) == F(71, 2), "Ex1 Q4 : 46 − 10,5 = 35,5")
ecrit("& 10{,}5 + 1{,}5n \\leqslant 46 \\\\\n\\iff{} & 1{,}5n \\leqslant 35{,}5", question(1, 4), "Ex1 Q4 : inéquation")
# Ex4 Q2 : expressions explicites
ok(all(FIG.a_sal(k) == 1800 + 50 * k and FIG.b_sal(k) == 1750 * F(103, 100) ** k for k in range(40)), "Ex4 : a(n) et b(n)")
# FAQ : u(n) = 4n + 1 et u(n) = n² + n
identite(meme((4 * (n + 1) + 1) - (4 * n + 1), 4), "FAQ : 4n + 1")
identite(meme(((n + 1) ** 2 + n + 1) - (n ** 2 + n), 2 * n + 2), "FAQ : n² + n")

# ---------------------------------------------------------------- 2b. Chaque réponse, recalculée
# Exercice 1 : gobelets
ok(FIG.GOBELET == 12 and FIG.AJOUT == F(3, 2) and FIG.PLACARD == 46, "Ex1 : données")
ecrit("Un gobelet seul mesure $12$ cm de haut, et chaque gobelet ajouté fait monter la pile de $1{,}5$ cm", enonce(1), "Ex1 : énoncé")
ecrit("un placard de $46$ cm de haut", enonce(1), "Ex1 : énoncé (placard)")
ecrit(f"$v_4 = {FIG.V4}$ et $v_9 = {FIG.V9}$", enonce(1), "Ex1 : énoncé (v4, v9)")
h = [FIG.h_gob(k) for k in range(1, 5)]
ok(h == [12, F(27, 2), 15, F(33, 2)], "Ex1 Q1 : h1 à h4")
ecrit(f"$h_2 = {tex(h[1])}$ cm, $h_3 = {tex(h[2])}$ cm et $h_4 = {tex(h[3])}$ cm", resultat(1, 1), "Ex1 Q1")
ecrit("raison $r = 1{,}5$ et de premier terme $h_1 = 12$", resultat(1, 2), "Ex1 Q2")
ok(FIG.h_gob(30) == F(111, 2), "Ex1 Q3 : h30")
ecrit("$h_n = 10{,}5 + 1{,}5n$, et une pile de $30$ gobelets mesure $55{,}5$ cm", resultat(1, 3), "Ex1 Q3")
ok(12 + F(3, 2) == F(27, 2), "Ex1 Q3 : erreur fréquente (h1 = 13,5)")
nmax = max(k for k in range(1, 200) if FIG.h_gob(k) <= FIG.PLACARD)
ok(nmax == 23 and FIG.h_gob(23) == 45 and FIG.h_gob(24) == F(93, 2), "Ex1 Q4 : 23 gobelets")
ecrit(f"au plus ${nmax}$ gobelets", resultat(1, 4), "Ex1 Q4")
ok(FIG.R_V == 4 and FIG.v_arith(0) == -5 and FIG.v_arith(4) == FIG.V4 and FIG.v_arith(9) == FIG.V9, "Ex1 Q5 : r et v0")
ok(all(FIG.v_arith(k) == -5 + 4 * k for k in range(30)), "Ex1 Q5 : v(n) = −5 + 4n")
ecrit("$r = 4$ et $v_0 = -5$ ; ainsi $v_n = -5 + 4n$", resultat(1, 5), "Ex1 Q5")

# Exercice 2 : balle
ok(FIG.BALLE_H0 == 2 and FIG.BALLE_Q == F(4, 5) and FIG.SEUIL_BALLE == F(1, 10), "Ex2 : données")
ecrit("d’une hauteur de $2$ m. À chaque rebond, elle remonte à $80\\,\\%$ de la hauteur précédente", enonce(2), "Ex2 : énoncé")
hb = [FIG.h_balle(k) for k in range(4)]
ok(hb == [2, F(8, 5), F(32, 25), F(128, 125)], "Ex2 Q1")
ecrit(f"$h_1 = {tex(hb[1])}$ m, $h_2 = {tex(hb[2])}$ m et $h_3 = {tex(hb[3])}$ m", resultat(2, 1), "Ex2 Q1")
ecrit("raison $q = 0{,}8$ et de premier terme $h_0 = 2$. La hauteur baisse de $20\\,\\%$", resultat(2, 2), "Ex2 Q2")
ok(arrondi(FIG.h_balle(10), 4) == F("0.2147") and arrondi(FIG.h_balle(10), 2) == F("0.21"), "Ex2 Q3 : h10")
ecrit("$h_n = 2 \\times 0{,}8^n$ et $h_{10} \\approx 0{,}21$ m : après $10$ rebonds, la balle remonte à environ $21$ cm", resultat(2, 3), "Ex2 Q3")
rang_balle = min(k for k in range(100) if FIG.h_balle(k) < FIG.SEUIL_BALLE)
ok(rang_balle == 14 and all(FIG.h_balle(k + 1) < FIG.h_balle(k) for k in range(40)), "Ex2 Q4 : 14e rebond")
ok(arrondi(FIG.h_balle(13), 3) == F("0.110") and arrondi(FIG.h_balle(14), 3) == F("0.088"), "Ex2 Q4 : h13 et h14")
ecrit(f"À partir du ${rang_balle}$e rebond", resultat(2, 4), "Ex2 Q4")
ok(F(FIG.W5, FIG.W2) == 8 == FIG.Q_W ** 3 and FIG.w_geo(0) == 3 and FIG.w_geo(5) == FIG.W5, "Ex2 Q5 : q et w0")
ok(all(FIG.w_geo(k) == 3 * 2 ** k for k in range(30)), "Ex2 Q5 : w(n) = 3 × 2^n")
ecrit(f"$w_2 = {FIG.W2}$ et $w_5 = {FIG.W5}$", enonce(2), "Ex2 : énoncé (w2, w5)")
ecrit("$q = 2$ et $w_0 = 3$ ; ainsi $w_n = 3 \\times 2^n$", resultat(2, 5), "Ex2 Q5")

# Exercice 3 : sommes (additionnées terme à terme)
ok(sum(range(1, 101)) == 5050 == F(100 * 101, 2) and 2 * 5050 == 10100 and 50 * 101 == 5050, "Ex3 Q1")
ecrit("$S = 5\\,050$.", resultat(3, 1), "Ex3 Q1")
d4 = [FIG.d_course(k) for k in range(1, FIG.SEMAINES + 1)]
ok(FIG.D1 == 3 and FIG.R_D == F(1, 2) and d4[-1] == F(17, 2) and sum(d4) == 69 and len(d4) == 12, "Ex3 Q2")
ecrit("Lina court $3$ km la première semaine, puis $0{,}5$ km de plus chaque semaine", enonce(3), "Ex3 : énoncé")
ecrit("Lina court $8{,}5$ km la $12$e semaine et $69$ km en tout", resultat(3, 2), "Ex3 Q2")
ok(sum(2 ** k for k in range(11)) == 2047 and 2 ** 10 == 1024, "Ex3 Q3")
ecrit("$T = 2\\,047$.", resultat(3, 3), "Ex3 Q3")
ins = [FIG.inscrits(k) for k in range(1, FIG.SEM_INS + 1)]
ok(ins == [64, 96, 144, 216, 324, 486, 729] and sum(ins) == 2059 and F(3, 2) ** 7 == F("17.0859375"), "Ex3 Q4")
ecrit("$64$, $96$, $144$, $216$, $324$, $486$ et $729$", question(3, 4), "Ex3 Q4 : les 7 termes")
ecrit("l’application compte $2\\,059$ inscrits", resultat(3, 4), "Ex3 Q4")
ecrit("Une application compte $64$ inscrits la première semaine", enonce(3), "Ex3 : énoncé (inscrits)")

# Exercice 4 : contrats
ok(FIG.A0 == 1800 and FIG.RA == 50 and FIG.B0S == 1750 and FIG.QS == F(103, 100) and FIG.ANNEE0 == 2026, "Ex4 : données")
ecrit("**Contrat A** : un salaire mensuel de $1\\,800$ € la première année, augmenté de $50$ € chaque année", enonce(4), "Ex4 : énoncé A")
ecrit("**Contrat B** : un salaire mensuel de $1\\,750$ € la première année, augmenté de $3\\,\\%$ chaque année", enonce(4), "Ex4 : énoncé B")
ok([FIG.a_sal(1), FIG.a_sal(2)] == [1850, 1900] and FIG.b_sal(1) == F("1802.5") and FIG.b_sal(2) == F("1856.575"), "Ex4 Q1")
ok(arrondi(FIG.b_sal(2), 2) == F("1856.58"), "Ex4 Q1 : arrondi de b2")
ecrit("$a_1 = 1\\,850$ €, $a_2 = 1\\,900$ €, $b_1 = 1\\,802{,}50$ € et $b_2 \\approx 1\\,856{,}58$ €", resultat(4, 1), "Ex4 Q1")
ok(F(3, 100) * 1750 == F("52.5"), "Ex4 Q1 : erreur fréquente (52,50 €)")
ecrit("$a_n = 1\\,800 + 50n$ et $b_n = 1\\,750 \\times 1{,}03^n$", resultat(4, 2), "Ex4 Q2")
# Q3 : la fonction Python de la page, exécutée ; l'énoncé est la même fonction avec deux trous
codes = re.findall(r"```python\n(.*?)```", exo(4), re.S)
ok(len(codes) == 2, "Ex4 : deux blocs Python (énoncé, corrigé)")
if len(codes) == 2:
    trou, complet = codes
    ok(trou.replace("a = ........", "a = a + 50").replace("b = ........", "b = b * 1.03") == complet, "Ex4 Q3 : le corrigé complète exactement les trous")
    env = {}
    exec(complet, env)
    ok(env["seuil"]() == 7, "Ex4 Q3 : la fonction renvoie 7")
rang5 = min(k for k in range(100) if FIG.b_sal(k) > FIG.a_sal(k))
ok(rang5 == 7 and all(FIG.a_sal(k) > FIG.b_sal(k) for k in range(7)), "Ex4 Q3 : B dépasse A au rang 7")
ok(FIG.a_sal(6) == 2100 and arrondi(FIG.b_sal(6), 2) == F("2089.59") and FIG.a_sal(7) == 2150 and arrondi(FIG.b_sal(7), 2) == F("2152.28"), "Ex4 Q3 : a6, b6, a7, b7")
ecrit("$a_6 = 2\\,100$ et $b_6 \\approx 2\\,089{,}59$", question(4, 3), "Ex4 Q3 : rang 6")
ecrit("$a_7 = 2\\,150$ et $b_7 \\approx 2\\,152{,}28$", question(4, 3), "Ex4 Q3 : rang 7")
ecrit(f"l’année $2026 + 7 = {FIG.ANNEE0 + rang5}$", resultat(4, 3), "Ex4 Q3")
sA = sum(FIG.a_sal(k) for k in range(10))
sB = sum(FIG.b_sal(k) for k in range(10))
ok(sA == 20250 and 12 * sA == 243000 and FIG.a_sal(9) == 2250, "Ex4 Q4 : contrat A")
ok(sB == 1750 * (1 - F(103, 100) ** 10) / (1 - F(103, 100)), "Ex4 Q4 : formule de la somme B")
ok(arrondi(sB, 2) == F("20061.79") and arrondi(12 * sB, 0) == 240741 and arrondi(12 * sA - 12 * sB, 0) == 2259, "Ex4 Q4 : contrat B et écart")
ecrit("le contrat A rapporte $243\\,000$ € et le contrat B environ $240\\,741$ €", resultat(4, 4), "Ex4 Q4")
ecrit("rapporte environ $2\\,259$ € de plus", resultat(4, 4), "Ex4 Q4 : écart")

# FAQ : exemples justes et différents des exercices
faq = " ".join(r for _, r in INFO["faq"])
ok(len(INFO["faq"]) == 6, "FAQ : 6 questions")
ecrit("u(n) = 4n + 1 donne u(n+1) − u(n) = 4", faq, "FAQ : 4n + 1")
ecrit("une hausse de 5 % correspond à q = 1,05, une baisse de 10 % à q = 0,9", faq, "FAQ : pourcentages")
ok(1 + F(5, 100) == F("1.05") and 1 - F(10, 100) == F("0.9"), "FAQ : 1,05 et 0,9")
ecrit("avec u(2) = 5 et u(7) = 20, r = (20 − 5) ÷ (7 − 2) = 3", faq, "FAQ : raison arithmétique")
ok(F(20 - 5, 7 - 2) == 3, "FAQ : r = 3")
ecrit("avec u(1) = 6 et u(4) = 48, q³ = 48 ÷ 6 = 8, donc q = 2", faq, "FAQ : raison géométrique")
ok(F(48, 6) == 8 == 2 ** 3, "FAQ : q = 2")
ecrit("1 + 2 + … + 50 = 50 × (1 + 50) ÷ 2 = 1 275", faq, "FAQ : somme arithmétique")
ok(sum(range(1, 51)) == 1275 == F(50 * 51, 2), "FAQ : 1 275")
ecrit("3 × (1 − 2⁵) ÷ (1 − 2) = 93", faq, "FAQ : somme géométrique")
ok(3 + 6 + 12 + 24 + 48 == 93 == F(3 * (1 - 2 ** 5), 1 - 2), "FAQ : 93")
ecrit("u(n) = n² + n donne u(n+1) − u(n) = 2n + 2 > 0", faq, "FAQ : sens de variation")
ok((5, 20, 2, 7) != (FIG.V4, FIG.V9, 4, 9) and (6, 48) != (FIG.W2, FIG.W5), "FAQ : exemples différents des exercices")

# ---------------------------------------------------------------- 3. Schémas
ok(list(fig) == [f["nom"] for f in INFO["figures"]], "ordre des figures : formulaire.md ≠ figures.py")
f1, f2, f3_, f4 = (fig[k] for k in list(fig)[:4])
for frag in ("{$12$ cm}", "{$h_2 = \\,?$}", "{$h_3 = \\,?$}", "{$1{,}5$ cm\\\\de plus}"):
    ecrit(frag, f1, "schéma de l’énoncé 1")
ok(not re.search(r"13\{,\}5|16\{,\}5|\$15\$|10\{,\}5", f1), "schéma de l’énoncé 1 : il donne une réponse")
for k in range(1, 5):
    ecrit(f"{{${tex(FIG.h_gob(k))}$ cm}}", f2, f"schéma des gobelets : h{k}")
ok(f2.count("{$+1{,}5$}") == 3, "schéma des gobelets : trois « +1,5 »")
for frag in ("placard : $46$ cm", "{$h_{23} = 45$}", "{$h_{24} = 46{,}5$}", "$h_n = 10{,}5 + 1{,}5n$"):
    ecrit(frag, f3_, "schéma du placard")
nuage = re.search(r"coordinates \{([^}]*)\}", f3_).group(1)
pts = [(F(a), F(b)) for a, b in re.findall(r"\(([\d.]+),([\d.]+)\)", nuage)]
ok(len(pts) == 24 and all(y == FIG.h_gob(int(xx)) for xx, y in pts), "schéma du placard : points de la suite")
ok("(axis cs:23,45)" in f3_ and "(axis cs:24,46.5)" in f3_ and "(axis cs:0,46) -- (axis cs:27,46)" in f3_, "schéma du placard : h23, h24 et le placard")
for frag in ("{$-5$}", "{$11$}", "{$31$}", "$5r = 31 - 11 = 20$, donc $r = 4$", "$v_0 = 11 - 4 \\times 4 = -5$"):
    ecrit(frag, f4, "frise de (v_n)")
ok(f4.count("{$+r$}") == 5 and f4.count("{$-4$}") == 4, "frise de (v_n) : 5 bonds puis 4 bonds")
f5, f6, f7, f8 = (fig[k] for k in list(fig)[4:8])
ecrit("{$h_0 = 2$ m}", f5, "schéma de l’énoncé 2")
ecrit("$80\\,\\%$ de la hauteur précédente", f5, "schéma de l’énoncé 2")
ok(not re.search(r"0\{,\}8|1\{,\}6|1\{,\}28|1\{,\}024", f5), "schéma de l’énoncé 2 : il donne une réponse")
for k in range(4):
    ecrit(f"{{${tex(FIG.h_balle(k))}$ m}}", f6, f"rebonds : h{k}")
ok(f6.count("{$\\times 0{,}8$}") == 3, "rebonds : trois « × 0,8 »")
for frag in ("$10$ cm $= 0{,}1$ m", "$h_{13} \\approx 0{,}110$", "$h_{14} \\approx 0{,}088$"):
    ecrit(frag, f7, "seuil des rebonds")
for k in range(6):
    ecrit(f"{{${FIG.w_geo(k)}$}}", f8, f"raison géométrique : w{k}")
for frag in ("$12 \\times q^3 = 96$, donc $q^3 = 8$ et $q = 2$", "$w_0 = 12 \\div 2^2 = 3$"):
    ecrit(frag, f8, "raison géométrique")
ok(f8.count("{$\\times q$}") == 3 and f8.count("{$\\div 2$}") == 2, "raison géométrique : 3 flèches × q, 2 retours ÷ 2")
f13, f14, f15, f16 = (fig[k] for k in list(fig)[8:12])
for frag in ("{$3$}", "{$3{,}5$}", "{$4$}", "$+0{,}5$ km"):
    ecrit(frag, f13, "schéma de l’énoncé 3")
ok(not re.search(r"8\{,\}5|69|5\{,\}75|\$5\\,050\$|2\\,047|2\\,059", f13), "schéma de l’énoncé 3 : il donne une réponse")
ok(sum(range(1, 9)) == 36 == F(8 * 9, 2), "escaliers : 1 + … + 8 = 36")
for frag in ("$2S = 8 \\times 9 = 72$", "$S = \\dfrac{8 \\times 9}{2} = 36$"):
    ecrit(frag, f14, "escaliers")
ok(d4[0] + d4[-1] == F(23, 2) and 12 * F(23, 2) == 138 and F(138, 2) == 69, "somme de la course : paires")
ecrit("$2 \\times$ somme $= 12 \\times 11{,}5 = 138$, donc somme $= 69$ km", f15, "somme de la course")
pos = [f16.find(f"{{${v}$}}") for v in ins]
ok(all(p >= 0 for p in pos) and pos == sorted(pos), "inscrits : les 7 barres dans l’ordre")
ecrit("total : $2\\,059$ inscrits", f16, "inscrits")
f17, f18, f19 = (fig[k] for k in list(fig)[12:15])
for frag in ("$1\\,800$ € par mois", "$+\\,50$ € chaque année", "$1\\,750$ € par mois", "$+\\,3\\,\\%$ chaque année"):
    ecrit(frag, f17, "schéma de l’énoncé 4")
ok(not re.search(r"2033|1\{,\}03|n = 7|243|240", f17), "schéma de l’énoncé 4 : il donne une réponse")
for frag in ("$a_n = 1\\,800 + 50n$", "$b_n = 1\\,750 \\times 1{,}03^n$", "$n = 7$", "$2033$"):
    ecrit(frag, f18, "croisement des salaires")
ecarts5 = [arrondi(FIG.a_sal(k) - FIG.b_sal(k), 0) for k in range(10)]
ok(ecarts5 == [50, 48, 43, 38, 30, 21, 10, -2, -17, -33], f"écarts mensuels : {ecarts5}")
pos = [f19.find(f"{{${int(v)}$}}") for v in ecarts5]
ok(all(p >= 0 for p in pos) and pos == sorted(pos), "écarts mensuels : barres dans l’ordre")
ecrit("$\\approx 2\\,259$ €", f19, "écarts mensuels : total")
for f in INFO["figures"]:
    ok(re.search(r"\d", f["alt"]) is not None or f.get("carte"), f"alt sans nombre : {f['nom']}")
ok("2 259" in INFO["figures"][14]["alt"] and "2033" in INFO["figures"][13]["alt"] and "2 059" in INFO["figures"][11]["alt"], "alts : valeurs")

# ---------------------------------------------------------------- 4. Le calculateur, comparé à un calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const A = bac.window.OTArithGeo
const f = (a) => a ? a[0].toString() + '/' + a[1].toString() : null
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map(([mode, type, c]) => {
  const R = A.construire(mode, type, c)
  const o = { html: A.resultatHtml(R, 640), txt: A.resultatTxt(R) }
  if (R.erreur) { o.erreur = R.erreur; o.faux = R.faux; return o }
  o.formule = A.texteBrut(R.formule)
  o.nature = A.texteBrut(R.nature)
  o.sens = R.sens.code
  o.lignes = (R.mode === 'raison' ? [R.terme, R.somme] : R.blocs).map((b) => b.lignes.map(A.texteBrut))
  o.etapes = (R.etapes || []).map(A.texteBrut)
  o.termes = R.termes.map((t) => [t.k, f(t.v), t.x])
  o.dernier = R.dernier ? [R.dernier.k, f(R.dernier.v)] : null
  if (R.mode === 'raison') { o.terme = f(R.terme.valeur); o.somme = f(R.somme.valeur) }
  else { o.raison = f(R.raison); o.u0 = f(R.u0); o.exacte = R.exacte; o.raisonX = R.raisonX; o.u0X = R.u0X }
  return o
})
process.stdout.write(JSON.stringify({ exemples: A.EXEMPLES, out }))
"""
OUTIL = FRONT / "scripts" / "ressources" / "outils" / "suite-arith-geo.js"


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(OUTIL)], input=json.dumps(cas, ensure_ascii=False),
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def fr(s):
    a, b = s.split("/")
    return F(int(a), int(b))


def scientifique_court(a):
    """a > 0 décimal, au plus 6 chiffres significatifs (4 × 10^−7, 3 × 10^20) ?"""
    d = a.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1 or a == 0:
        return False
    k = 0
    while (a * 10 ** k).denominator != 1:
        k += 1
    return len(str((a * 10 ** k).numerator).rstrip("0")) <= 6


def court(v):
    """La valeur s'écrit-elle exactement : au plus 6 décimales, fraction courte, ou 6 chiffres en puissance de 10 ?"""
    a = abs(F(v))
    for k in range(7):
        if (a * 10 ** k).denominator == 1:
            return len(str((a * 10 ** k).numerator)) - k <= 16 or scientifique_court(a)
    return (len(str(a.numerator)) <= 6 and len(str(a.denominator)) <= 6) or scientifique_court(a)


def saisissable(texte, v):
    """Le calculateur accepte la saisie : lisible (15 chiffres au plus par nombre) et valeur qui s'écrit exactement."""
    m = re.fullmatch(r"[-−]?(\d+)(?:[.,](\d+))?(?:/(\d+)(?:[.,](\d+))?)?", texte.strip())
    if not m:
        return False
    a, b, c_, d = (g or "" for g in m.groups())
    return len(a + b) <= 15 and len(c_ + d) <= 15 and court(v)


def num_txt(s):
    """Un morceau de ligne écrit par le calculateur (1 000 × 1,04^10, (1/3), 6,5 × 10^−10) → valeur exacte, ou None."""
    s = s.strip().replace("\u202f", "").replace("\u00a0", "")
    s = s.replace("−", "-").replace("×", "*").replace("÷", "/").replace(",", ".")
    s = re.sub(r"\^\(([^()]*)\)", r"**(\1)", s)
    s = re.sub(r"\^(-?\d+)", r"**(\1)", s)
    s = s.replace(" ", "")
    if not s or not re.fullmatch(r"[\d.()+\-*/]+", s):
        return None
    try:
        return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", s), {"F": F})
    except (SyntaxError, ZeroDivisionError, TypeError):
        return None


def tolere(texte_arrondi):
    """Écart permis par l'arrondi affiché : 4 décimales, ou 4 chiffres en notation scientifique."""
    t = texte_arrondi.replace("\u202f", "")
    if "10^" in t:
        return ("rel", F(5, 10000))
    m = re.search(r",(\d+)\s*$", t)
    return ("abs", F(1, 2) * F(10) ** -(len(m.group(1)) if m else 0))


def assez_proche(vrai, lu, texte):
    genre, tol = tolere(texte)
    vrai, lu = F(vrai), F(lu)
    return abs(vrai - lu) <= (tol * abs(vrai) * F(1001, 1000) if genre == "rel" else tol * F(1001, 1000))


def chaines(ligne, quoi):
    """Chaque « a = b » d'une ligne est exact, chaque « a ≈ b » est un vrai arrondi de a."""
    global nb_egalites
    morceaux = re.split(r" (=|≈) ", ligne)
    for i in range(0, len(morceaux) - 2, 2):
        a, op, b = num_txt(morceaux[i]), morceaux[i + 1], num_txt(morceaux[i + 2])
        if a is None or b is None:
            continue
        nb_egalites += 1
        if op == "=":
            ok(a == b, f"{quoi} : « {morceaux[i]} = {morceaux[i + 2]} » est faux ({float(a)} ≠ {float(b)})")
        else:
            ok(a != b and assez_proche(a, b, morceaux[i + 2]), f"{quoi} : « {morceaux[i]} ≈ {morceaux[i + 2]} » ({float(a)})")


def fin_de_ligne(ligne, vrai, quoi):
    """Dernier morceau d'une ligne : « = valeur » exacte si elle s'écrit exactement, sinon « ≈ arrondi »."""
    m = re.search(r" (=|≈) ([^=≈]+)$", ligne)
    if not m:
        ok(False, f"{quoi} : pas de valeur finale dans « {ligne} »")
        return
    op, txt = m.group(1), m.group(2)
    lu = num_txt(txt)
    ok(lu is not None, f"{quoi} : valeur illisible « {txt} »")
    if lu is None:
        return
    if op == "=":
        ok(lu == vrai and court(vrai), f"{quoi} : « = {txt} » au lieu de {vrai}")
    else:
        # « ≈ » seulement si la valeur ne s'écrit pas exactement, ou après sa fraction exacte (= 1/7 ≈ 0,1429)
        ok(not court(vrai) or re.search(r" = −?[\d ]+/\d+ ≈ [^=≈]+$", ligne), f"{quoi} : « ≈ » inutile pour {vrai}")
        ok(assez_proche(vrai, lu, txt), f"{quoi} : « ≈ {txt} » pour {float(vrai)}")


def formule_val(txt, nn):
    t = re.split(r" (?:=|≈) ", txt, maxsplit=1)[1]
    t = t.replace("\u202f", "").replace("−", "-").replace("×", "*").replace(",", ".")
    t = re.sub(r"\^\(n - 1\)", "**(n-1)", t).replace("^n", "**n")
    t = re.sub(r"\^(-?\d+)", r"**(\1)", t)
    t = re.sub(r"(\d|\))n", r"\1*n", t).replace(" ", "")
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", t), {"F": F, "n": nn})


def sens_termes(ts):
    d = [b - a for a, b in zip(ts, ts[1:])]
    if all(v == 0 for v in d):
        return "constante"
    if all(v > 0 for v in d):
        return "croissante"
    if all(v < 0 for v in d):
        return "decroissante"
    if all(v >= 0 for v in d):
        return "croissante-large"
    if all(v <= 0 for v in d):
        return "decroissante-large"
    return "alternee"


def cartes(html):
    return [(int(k), v) for k, v in re.findall(r'<div class="ag__terme(?: ag__terme--dernier)?"><dt><i>u</i><sub>(\d+)</sub></dt><dd>(.*?)</dd></div>', html)]


def carte_ok(lu, vrai, quoi):
    lu = re.sub(r"<sup>(.*?)</sup>", r"^\1", lu)
    if lu.startswith("≈ "):
        v = num_txt(lu[2:])
        ok(v is not None and assez_proche(vrai, v, lu) and (F(vrai) != v), f"{quoi} : carte « {lu} » pour {float(vrai)}")
    else:
        ok(num_txt(lu) == vrai, f"{quoi} : carte « {lu} » au lieu de {vrai}")


def texte_nombre(v):
    """Écriture d'une saisie d'élève : 2,5 ou 2.5 ; −3 ou -3 ; 1/3 ; parfois avec des espaces."""
    a = abs(v)
    s = None
    for k in range(7):
        if (a * 10 ** k).denominator == 1:
            ent = (a * 10 ** k).numerator
            s = str(ent) if k == 0 else f"{ent // 10 ** k}{random.choice(',.')}{ent % 10 ** k:0{k}d}"
            break
    if s is None:
        s = f"{a.numerator}/{a.denominator}"
    if v < 0:
        s = random.choice(("-", "−")) + s
    return random.choice(("", " ")) + s + random.choice(("", " "))


def nombre_hasard():
    t = random.random()
    if t < 0.35:
        return F(random.randint(-30, 30))
    if t < 0.6:
        return F(random.randint(-400, 400), 10)
    if t < 0.75:
        return F(random.randint(-4000, 4000), 100)
    if t < 0.95:
        return F(random.randint(-30, 30), random.randint(2, 12))
    return F(random.randint(-10 ** 7, 10 ** 7), random.randint(10 ** 6, 10 ** 7))   # souvent trop longue : refusée


QS = [F(0), F(1), F(-1), F(2), F(3), F(1, 2), F(104, 100), F(4, 5), F(3, 2), F(-2), F(-1, 2), F(2, 3), F(-1, 3),
      F(11, 10), F(95, 100), F(5, 4), F(-3, 2), F(7, 3), F(1, 10)]
random.seed(7)
cas, attendus = [], []
# Mode « premier terme et raison »
while len(cas) < 2500:
    typ = random.choice(("arith", "geo"))
    p = random.choice((0, 1))
    u = nombre_hasard() if random.random() < 0.93 else F(0)
    r = (random.choice(QS) if random.random() < 0.7 else nombre_hasard()) if typ == "geo" else nombre_hasard()
    maxi = 1000 if typ == "arith" else 200
    nn = random.choice((p, p + 1, random.randint(p, 12), random.randint(p, 40), random.randint(p, maxi)))
    if typ == "geo" and abs(r) > 2 and nn > 60:
        nn = random.randint(p, 60)
    cas.append(["raison", typ, {"p": str(p), "u": texte_nombre(u), "r": texte_nombre(r), "n": str(nn)}])
    attendus.append((typ, p, u, r, nn))
# Mode « deux termes » : souvent construits à partir d'une vraie suite (racines exactes), parfois au hasard
while len(cas) < 5000:
    typ = random.choice(("arith", "geo"))
    i, j = random.randint(0, 12), random.randint(0, 25)
    if i == j:
        continue
    if random.random() < 0.6:
        u0 = nombre_hasard()
        if typ == "arith":
            r = nombre_hasard()
            ui, uj = u0 + i * r, u0 + j * r
        else:
            q = random.choice([v for v in QS if v != 0])
            u0 = u0 or F(1)
            ui, uj = u0 * q ** i, u0 * q ** j
    else:
        ui, uj = nombre_hasard(), nombre_hasard()
    cas.append(["deux", typ, {"i": str(i), "ui": texte_nombre(ui), "j": str(j), "uj": texte_nombre(uj)}])
    attendus.append((typ, i, ui, j, uj))
res = outil(cas)
EXEMPLES, sorties = res["exemples"], res["out"]
nb_suites = nb_refus = nb_egalites = nb_approchees = 0
for c, att, o in zip(cas, attendus, sorties):
    quoi = f"outil {c[0]}/{c[1]} {json.dumps(c[2], ensure_ascii=False)}"
    ok(not re.search(r"NaN|undefined|Infinity|null", o["html"] + o["txt"]), f"{quoi} : texte")
    ok("<table" not in o["html"], f"{quoi} : tableau HTML")
    typ = att[0]
    if c[0] == "raison":
        _, p, u, r, nn = att
        if not saisissable(c[2]["u"], u):
            ok("Vérifiez le premier terme" in o.get("erreur", ""), f"{quoi} : premier terme trop long accepté")
            nb_refus += 1
            continue
        if not saisissable(c[2]["r"], r):
            ok("Vérifiez la raison" in o.get("erreur", ""), f"{quoi} : raison trop longue acceptée")
            nb_refus += 1
            continue
        if abs(u) > 10 ** 9 or abs(r) > 10 ** 9:
            ok("au plus un milliard" in o.get("erreur", ""), f"{quoi} : nombre trop grand accepté")
            nb_refus += 1
            continue
        if "erreur" in o:
            ok(False, f"{quoi} : refusé à tort ({o['erreur']})")
            continue
        nb_suites += 1
        termes = [u + (k - p) * r if typ == "arith" else u * r ** (k - p) for k in range(p, nn + 1)]
        ok(fr(o["terme"]) == termes[-1], f"{quoi} : terme {o['terme']} au lieu de {termes[-1]}")
        ok(fr(o["somme"]) == sum(termes), f"{quoi} : somme {o['somme']} au lieu de {sum(termes)}")
        fin_de_ligne(o["lignes"][0][-1], termes[-1], f"{quoi} (terme)")
        fin_de_ligne(o["lignes"][1][-1], sum(termes), f"{quoi} (somme)")
        debut = [u + k * r if typ == "arith" else u * r ** k for k in range(12)]
        ok(o["sens"] == sens_termes(debut), f"{quoi} : sens {o['sens']} au lieu de {sens_termes(debut)}")
        u0 = u - p * r
        signe = " = " if typ == "geo" or court(u0) else " ≈ "
        ok(o["formule"].startswith("un" + signe), f"{quoi} : formule « {o['formule']} » (signe attendu{signe})")
        for k in range(p, p + 11):
            vrai = u + (k - p) * r if typ == "arith" else u * r ** (k - p)
            try:
                lu = formule_val(o["formule"], k)
            except Exception as e:  # noqa: BLE001
                ok(False, f"{quoi} : formule illisible « {o['formule']} » ({e})")
                break
            if signe == " = ":
                ok(lu == vrai, f"{quoi} : la formule donne {lu} au rang {k} au lieu de {vrai}")
            else:
                ok(abs(lu - vrai) <= F(1, 1000) * (k + 1) * max(1, abs(vrai)), f"{quoi} : formule approchée au rang {k}")
        attendu_cartes = [(k, termes[k - p]) for k in range(p, min(nn, p + 10) + 1)]
        if nn > p + 10:
            attendu_cartes.append((nn, termes[-1]))
        lus = cartes(o["html"])
        ok([k for k, _ in lus] == [k for k, _ in attendu_cartes], f"{quoi} : rangs des cartes {[k for k, _ in lus]}")
        for (k, v), (_, vrai) in zip(lus, attendu_cartes):
            carte_ok(v, vrai, f"{quoi} u{k}")
        for ligne in o["lignes"][0] + o["lignes"][1] + o["etapes"]:
            chaines(ligne, quoi)
    else:
        _, i, ui, j, uj = att
        if not (saisissable(c[2]["ui"], ui) and saisissable(c[2]["uj"], uj)):
            ok("Vérifiez la valeur des termes" in o.get("erreur", ""), f"{quoi} : terme trop long accepté")
            nb_refus += 1
            continue
        if abs(ui) > 10 ** 9 or abs(uj) > 10 ** 9:
            ok("au plus un milliard" in o.get("erreur", ""), f"{quoi} : nombre trop grand accepté")
            nb_refus += 1
            continue
        if i > j:
            i, j, ui, uj = j, i, uj, ui
        k = j - i
        if typ == "arith":
            r = (uj - ui) / k
            u0 = ui - i * r
            q = None
        else:
            if ui == 0 or uj == 0:
                ok("non nuls" in o.get("erreur", ""), f"{quoi} : terme nul accepté")
                nb_refus += 1
                continue
            rho = uj / ui
            if k % 2 == 0 and rho < 0:
                ok("impossible" in o.get("erreur", ""), f"{quoi} : q^{k} < 0 accepté")
                nb_refus += 1
                continue
            a_, ea = sp.integer_nthroot(abs(rho.numerator), k)
            b_, eb = sp.integer_nthroot(rho.denominator, k)
            q = (-1 if rho < 0 else 1) * F(int(a_), int(b_)) if ea and eb else None
            r = q
            u0 = ui / q ** i if q is not None else None
        if "erreur" in o:
            ok(False, f"{quoi} : refusé à tort ({o['erreur']})")
            continue
        nb_suites += 1
        if typ == "arith" or q is not None:
            ok(o["exacte"] and fr(o["raison"]) == r and fr(o["u0"]) == u0, f"{quoi} : raison {o['raison']} et u0 {o['u0']} au lieu de {r} et {u0}")
            debut = [u0 + kk * r if typ == "arith" else u0 * r ** kk for kk in range(12)]
            ok((u0 + i * r if typ == "arith" else u0 * r ** i) == ui and (u0 + j * r if typ == "arith" else u0 * r ** j) == uj, f"{quoi} : la suite trouvée ne passe pas par les deux termes")
            signe = " = " if court(u0) and court(r) else " ≈ "
            ok(o["formule"].startswith("un" + signe), f"{quoi} : formule « {o['formule']} » (signe attendu{signe})")
            for kk in range(11):
                try:
                    lu = formule_val(o["formule"], kk)
                except Exception as e:  # noqa: BLE001
                    ok(False, f"{quoi} : formule illisible « {o['formule']} » ({e})")
                    break
                if signe == " = ":
                    ok(lu == debut[kk], f"{quoi} : la formule donne {lu} au rang {kk}")
                else:
                    ok(abs(lu - debut[kk]) <= F(1, 1000) * (kk + 1) * max(1, abs(debut[kk])), f"{quoi} : formule approchée au rang {kk}")
            fin_de_ligne(o["lignes"][1][-1], u0, f"{quoi} (u0)") if i > 0 else ok("c’est l’un des deux termes donnés" in o["lignes"][1][-1], f"{quoi} : u0 donné")
            for (kk, v), vrai in zip(cartes(o["html"]), debut):
                carte_ok(v, vrai, f"{quoi} u{kk}")
        else:
            nb_approchees += 1
            qx = (-1 if rho < 0 else 1) * float(abs(rho)) ** (1 / k)
            x0 = float(ui) / qx ** i
            ok(not o["exacte"] and math.isclose(o["raisonX"], qx, rel_tol=1e-9) and math.isclose(o["u0X"], x0, rel_tol=1e-9), f"{quoi} : raison approchée {o['raisonX']} au lieu de {qx}")
            ok(o["formule"].startswith("un ≈ ") and "n’est pas" in " ".join(o["lignes"][0]) and "arrondie" in " ".join(o["lignes"][0]), f"{quoi} : la page doit dire que la raison est arrondie")
            debut = [x0 * qx ** kk for kk in range(12)]
            for kk in range(11):
                lu = float(formule_val(o["formule"], kk))
                ok(math.isclose(lu, debut[kk], rel_tol=2e-3, abs_tol=1e-9), f"{quoi} : formule approchée au rang {kk} : {lu} pour {debut[kk]}")
            for (kk, v), vrai in zip(cartes(o["html"]), debut):
                v = re.sub(r"<sup>(.*?)</sup>", r"^\1", v)
                lu = num_txt(v[2:]) if v.startswith("≈ ") else None
                ok(lu is not None and math.isclose(float(lu), vrai, rel_tol=1e-3, abs_tol=6e-5), f"{quoi} u{kk} : carte « {v} » pour {vrai}")
        ok(len(cartes(o["html"])) == 11, f"{quoi} : 11 cartes")
        ok(o["sens"] == sens_termes(debut), f"{quoi} : sens {o['sens']} au lieu de {sens_termes(debut)}")
        for ligne in o["lignes"][0] + o["lignes"][1]:
            chaines(ligne, quoi)
    ok(("n’est ni" in o["txt"]) == (o["sens"] == "alternee"), f"{quoi} : « est ni » / « n’est ni »")
ok(nb_suites >= 3500 and nb_refus >= 150 and nb_approchees >= 100 and nb_egalites >= 8000,
   f"seulement {nb_suites} suites, {nb_refus} refus, {nb_approchees} raisons approchées et {nb_egalites} égalités contrôlées")

ERREURS = [
    (["raison", "arith", {"p": "0", "u": "", "r": "3", "n": "5"}], "Vérifiez le premier terme", "u"),
    (["raison", "arith", {"p": "0", "u": "2", "r": "abc", "n": "5"}], "Vérifiez la raison", "r"),
    (["raison", "geo", {"p": "0", "u": "2", "r": "1,1234567", "n": "5"}], "au plus 6 décimales", "r"),
    (["raison", "geo", {"p": "0", "u": "1/1234567", "r": "2", "n": "5"}], "Vérifiez le premier terme", "u"),
    (["raison", "arith", {"p": "0", "u": "2", "r": "1/0", "n": "5"}], "Vérifiez la raison", "r"),
    (["raison", "arith", {"p": "0", "u": "2", "r": "3/-2", "n": "5"}], "Vérifiez la raison", "r"),
    (["raison", "arith", {"p": "0", "u": "1/2/3", "r": "1", "n": "5"}], "Vérifiez le premier terme", "u"),
    (["raison", "arith", {"p": "0", "u": "2e9", "r": "1", "n": "5"}], "Vérifiez le premier terme", "u"),
    (["raison", "arith", {"p": "0", "u": "2", "r": "3", "n": "2,5"}], "Le rang n doit être un nombre entier de 0 à 1000", "n"),
    (["raison", "arith", {"p": "1", "u": "2", "r": "3", "n": "0"}], "Le rang n doit être un nombre entier de 1 à 1000", "n"),
    (["raison", "geo", {"p": "0", "u": "2", "r": "3", "n": "201"}], "de 0 à 200", "n"),
    (["raison", "arith", {"p": "0", "u": "2000000000", "r": "3", "n": "5"}], "au plus un milliard", "u"),
    (["deux", "arith", {"i": "3", "ui": "2", "j": "3", "uj": "5"}], "Choisissez deux rangs différents", "j"),
    (["deux", "arith", {"i": "", "ui": "2", "j": "3", "uj": "5"}], "Les rangs doivent être des nombres entiers de 0 à 1000", "i"),
    (["deux", "geo", {"i": "0", "ui": "2", "j": "201", "uj": "8"}], "de 0 à 200", "j"),
    (["deux", "geo", {"i": "0", "ui": "0", "j": "3", "uj": "5"}], "deux termes non nuls", "ui"),
    (["deux", "geo", {"i": "0", "ui": "2", "j": "2", "uj": "-8"}], "une puissance paire n’est jamais négative", None),
    (["deux", "arith", {"i": "0", "ui": "2,1234567", "j": "2", "uj": "8"}], "au plus 6 décimales", "ui"),
]
r_err = outil([c for c, _, _ in ERREURS])["out"]
for (c, mot, champ), o in zip(ERREURS, r_err):
    ok(mot in o.get("erreur", ""), f"outil : saisie {c[2]} : {o.get('erreur')}")
    ok(champ is None or (o.get("faux") or {}).get(champ), f"outil : saisie {c[2]} : champ {champ} pas signalé")
    ok('class="sr__erreur"' in o["html"], f"outil : saisie {c[2]} : message affiché")

# Les exemples : justes, variés, et aucun ne donne une réponse ni ne reprend une donnée de la page
r_ex = outil([[e_[1], e_[2], e_[3]] for e_ in EXEMPLES])["out"]
ok(len(EXEMPLES) == 6 and all("erreur" not in o for o in r_ex), "outil : exemples valides")
ok(r_ex[0]["txt"] == "Suite arithmétique de raison r = 3 et de premier terme u0 = 5. un = 5 + 3n. Terme de rang 10 = 35. Somme des 11 termes = 220. La suite est strictement croissante.",
   f"outil : premier exemple {r_ex[0]['txt']}")
REPONSES = {F(v) for v in (4, -5, 2, 3, "0.8", "1.5", "10.5", "55.5", 23, 14, 5050, 69, "8.5", 2047, 2059, 7, 2033, 243000, 1275, 93, 21, "0.21")}
DONNEES_RAISON = {("arith", F(12), F("1.5")), ("arith", F(3), F("0.5")), ("arith", F(1800), F(50)), ("geo", F(2), F("0.8")),
                  ("geo", F(64), F("1.5")), ("geo", F(1750), F("1.03")), ("geo", F(1), F(2)), ("geo", F(-3), F("1.5"))}
DONNEES_DEUX = {(4, F(11), 9, F(31)), (2, F(12), 5, F(96)), (2, F(5), 7, F(20)), (1, F(6), 4, F(48))}
RAISONS_PAGE = {"arith": ({F(4), F(3)}, {F(-5), F(-1)}), "geo": ({F(2)}, {F(3)})}
for e_, o in zip(EXEMPLES, r_ex):
    lib, mode, typ, c = e_
    if mode == "raison":
        u, r = num_txt(c["u"]), num_txt(c["r"])
        ok((typ, u, r) not in DONNEES_RAISON, f"outil : l’exemple « {lib} » reprend une suite de la page")
        ok(fr(o["terme"]) not in REPONSES and fr(o["somme"]) not in REPONSES, f"outil : l’exemple « {lib} » donne une réponse de la page")
    else:
        ok((int(c["i"]), num_txt(c["ui"]), int(c["j"]), num_txt(c["uj"])) not in DONNEES_DEUX, f"outil : l’exemple « {lib} » reprend des termes de la page")
        raisons, premiers = RAISONS_PAGE[typ]
        ok(fr(o["raison"]) not in raisons and fr(o["u0"]) not in premiers, f"outil : l’exemple « {lib} » donne une réponse de la page")
ok({e_[2] for e_ in EXEMPLES} == {"arith", "geo"} and {e_[1] for e_ in EXEMPLES} == {"raison", "deux"}
   and any("≈" in o["txt"] for o in r_ex) and any(o["sens"] == "decroissante" for o in r_ex), "outil : exemples variés")
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'suite-arith-geo': {" in mjs and "suiteArithGeoHtml" in mjs and INFO["outil"] == "suite-arith-geo", "outil déclaré")
pre = subprocess.run(["node", "--input-type=module", "-e",
                      "import { suiteArithGeoHtml } from './scripts/ressources/suite-arith-geo.mjs'; process.stdout.write(suiteArithGeoHtml())"],
                     cwd=FRONT, capture_output=True, text=True, encoding="utf-8")
ok(pre.returncode == 0 and r_ex[0]["html"] in pre.stdout, f"outil : HTML écrit au build {pre.stderr[:300]}")
ok(pre.stdout.count("data-ag-champ=") == 8 and pre.stdout.count("data-ag-exemple=") == len(EXEMPLES) and pre.stdout.count("data-ag-groupe=") == 2
   and pre.stdout.count('class="ag__lib"') == 3, "outil : champs, exemples, groupes et libellés")
ok("<table" not in pre.stdout, "outil : pas de tableau HTML")
css = (FRONT / "scripts" / "ressources" / "exercices.css").read_bytes()
ok(css.count(b".ag__choix {") >= 1 and all(css.count(s) == 1 for s in (b".ag__lib {", b".ag__termes {", b".ag__terme--dernier {")), "outil : style")

# ---------------------------------------------------------------- 5. Référencement et forme
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs))) and appels == sorted(appels), f"appels d’images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
    ok(f'"{f["nom"]}":' in SRC_FIG, f"figure absente de figures.py : {f['nom']}")
pngs = {q.stem for q in (ICI / "figures" / "images").glob("*.png")}
ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
for k in range(1, 5):
    ok(re.search(r"\[IMAGE_\d+\]", enonce(k)) is not None, f"Ex{k} : pas de schéma dans l’énoncé")
    ok(re.search(r"\[IMAGE_\d+\]", exo(k).split("[CORRECTION]")[1]) is not None, f"Ex{k} : pas de schéma dans le corrigé")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok("brevet" not in TEXTE.lower(), "« brevet » : page de lycée")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
ok(len(re.findall(r"^## Exercice \d+ : [^\n]* \{Lycée\}$", CORPS, re.M)) == 4, "niveau {Lycée} de chaque exercice")
ok(re.search(r"## Exercice 4 : [^\n]*\{Lycée\}\n\n\*[^*]*· Type bac ·", CORPS) is not None, "le dernier exercice doit être le type bac")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l’exercice")
ok(len(niveaux) == 4 and [v.strip() for _, v in niveaux] == ["Facile", "Facile", "Moyen", "Type bac"], "tableau des exercices")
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
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
ecrit("Après l’exercice 3, un **calculateur gratuit**", CORPS.split("## Exercice 1 :")[0], "conseil : place de l’outil")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
for retour in ("exercices-corriges/suites-terminale", "formulaires/suites"):
    autre = (FRONT / "contenu" / retour / "formulaire.md").read_text(encoding="utf-8")
    ok('"exercices-corriges/suites-premiere"' in autre, f"lien retour depuis {retour}")
sans_code = re.sub(r"\$[^$]*\$", "", re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```|\$\$.*?\$\$", "", CORPS, flags=re.S)))   # f'(x) : prime des maths
ok("’" in TEXTE and "'" not in sans_code, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(r"\b4 exercices\b", INFO["description"]) and re.search(r"\b4 exercices\b", INFO["chapo"]) and INFO["resume"].startswith("4 exercices"),
   "nombre d’exercices annoncé")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées, {nb_identites} identités, "
      f"{nb_suites} suites du calculateur dont {nb_approchees} à raison approchée, {nb_egalites} égalités écrites recalculées, {nb_refus} refus), "
      f"{len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
