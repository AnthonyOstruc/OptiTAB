# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les nombres relatifs (4e) ».

    python -X utf8 contenu/exercices-corriges/nombres-relatifs-4e/verifier.py

1. Recalcule chaque relation numérique écrite dans la page (égalités,
   produits, quotients, crochets) en nombres exacts.
2. Refait chaque réponse par un calcul indépendant : produits et signes,
   pyramide, quotients et fractions, nombres manquants, températures,
   expressions A à E, scores du QCM, moyenne,
   seuil de 9 bonnes réponses ; contrôle la FAQ.
3. Contrôle les schémas sur leur source (figures/figures.py) : ce qu'ils
   dessinent est ce que dit la page, et les schémas des énoncés ne donnent pas
   la réponse.
4. Compare l'outil « Calcul pas à pas avec des nombres relatifs »
   (scripts/ressources/outils/calcul-relatifs.js, exécuté par Node) à un calcul
   exact indépendant sur des milliers de calculs tirés au hasard : valeur
   finale, chaque ligne intermédiaire égale à la valeur, une opération en moins
   au moins à chaque étape, ordre des priorités, refus des saisies impossibles ;
   vérifie que ses exemples ne sont pas des calculs de la page.
5. Référencement et forme (titre, description, images, boîtes de chaque
   question, liens, 4 exercices dont la synthèse en dernier, aucun « brevet »).
"""
import importlib.util
import json
import random
import re
import subprocess
import sys
from fractions import Fraction as F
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
    """Écriture de la page : -42 ; 3{,}5 ; 10\\,000 ; \\dfrac{3}{4}."""
    v = F(v)
    s = "-" if v < 0 else ""
    v = abs(v)
    if v.denominator == 1:
        n = str(v.numerator)
        return s + (f"{v.numerator:,}".replace(",", "\\,") if len(n) > 4 else n)
    if (10 ** 6 * v).denominator == 1:
        return s + f"{float(v):.6f}".rstrip("0").replace(".", "{,}")
    return s + f"\\dfrac{{{v.numerator}}}{{{v.denominator}}}"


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
    e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("{,}", ".")
         .replace("\\times", "*").replace("\\div", "/").replace("−", "-").replace("[", "(").replace("]", ")"))
    e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    if not e or not re.fullmatch(r"[\d.\s+\-*/()]+", e):
        return None
    try:
        return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", e), {"F": F})
    except (SyntaxError, ZeroDivisionError, TypeError):
        return None


VERIF = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b}
nb_relations = 0
blocs_page = [re.sub(r"\\(begin|end)\{aligned\}|&|\\\\|\{\}", " ", b) for b in re.findall(r"\$\$(.+?)\$\$", CORPS, re.S)]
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

ok(nb_relations >= 105, f"seulement {nb_relations} relations recalculées")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Exercice 1 : produits, signe, pyramide
for a, b, r in ((-7, 6, -42), (-4, -9, 36), (F("2.5"), -4, -10), (F("-0.5"), -12, 6)):
    ok(a * b == r, f"Ex1 Q1 : {a} × {b}")
    ecrit(f"$({tex(a)}) \\times {tex(b)} = {tex(r)}$" if a < 0 and b > 0 else
          f"${tex(a)} \\times ({tex(b)}) = {tex(r)}$" if a > 0 else
          f"$({tex(a)}) \\times ({tex(b)}) = {tex(r)}$", resultat(1, 1), "Ex1 Q1")


def produit(l):
    p = 1
    for v in l:
        p *= v
    return p


P, Q, R = produit(FIG.P_FACTEURS), produit(FIG.Q_FACTEURS), produit(FIG.R_FACTEURS)
ok(P == -120 and Q == 120 and R == 0, "Ex1 : P, Q, R")
ok(sum(v < 0 for v in FIG.P_FACTEURS) == 3 and sum(v < 0 for v in FIG.Q_FACTEURS) == 4, "Ex1 : nombre de facteurs négatifs")
for nom, l in (("P", FIG.P_FACTEURS), ("Q", FIG.Q_FACTEURS), ("R", FIG.R_FACTEURS)):
    ecrit(f"${nom} = " + " \\times ".join(f"({tex(v)})" if v < 0 else tex(v) for v in l) + "$", enonce(1), f"Ex1 : {nom} dans l'énoncé")
for paires, l in ((FIG.P_PAIRES, FIG.P_FACTEURS), (FIG.Q_PAIRES, FIG.Q_FACTEURS)):
    negs = [i for i, v in enumerate(l) if v < 0]
    groupes = [i for p in paires for i in p]
    ok(all(l[i] < 0 for i in groupes) and len(set(groupes)) == len(groupes) and len(negs) - len(groupes) == len(negs) % 2,
       "Ex1 : paires du schéma des signes")
ecrit("$P$ est négatif, $Q$ est positif, et $R = 0$", resultat(1, 2), "Ex1 Q2")
ecrit("$P = -120$ et $Q = 120$", resultat(1, 3), "Ex1 Q3")
pyr = FIG.PYRAMIDE
ok(pyr == [[-2, 3, -1, -2], [-6, -3, 2], [18, -6], [-108]], f"Ex1 : pyramide {pyr}")
ecrit("$-2$, $3$, $-1$, $-2$ ; puis $-6$, $-3$, $2$ ; puis $18$, $-6$ ; et $-108$ au sommet", resultat(1, 4), "Ex1 Q4")
for a, b in zip(pyr[0], pyr[0][1:]):
    ok(f"{tex(a) if a > 0 else '(' + tex(a) + ')'} \\times {tex(b) if b > 0 else '(' + tex(b) + ')'} = {tex(a * b)}" in question(1, 4), f"Ex1 Q4 : produit {a} × {b}")

# Exercice 2 : quotients, fractions, nombres manquants, températures
for a, b, r in ((-36, 4, -9), (-45, -9, 5), (56, -8, -7), (-7, -2, F("3.5"))):
    ok(F(a, b) == r, f"Ex2 Q1 : {a} ÷ {b}")
    ecrit(f"\\div {tex(b) if b > 0 else '(' + tex(b) + ')'} = {tex(r)}$", resultat(2, 1), f"Ex2 Q1 : {a} ÷ {b}")
for (n, d, signe), r in (((-15, -20, 1), F(3, 4)), ((21, -35, 1), F(-3, 5)), ((-8, 12, -1), F(2, 3))):
    ok(signe * F(n, d) == r, f"Ex2 Q2 : {n}/{d}")
ecrit("$\\dfrac{-15}{-20} = \\dfrac{3}{4}$ ; $\\dfrac{21}{-35} = -\\dfrac{3}{5}$ ; $-\\dfrac{-8}{12} = \\dfrac{2}{3}$", resultat(2, 2), "Ex2 Q2")
fac, prod = FIG.MANQUANT
ok(F(prod, fac) == -7 and F(-10) / F("-2.5") == 4 and 3 * -4 == -12, "Ex2 Q3 : nombres manquants")
ok(F(prod, fac) * fac == prod and 4 * F("-2.5") == -10 and F(-12, -4) == 3, "Ex2 Q3 : vérifications")
ecrit("$-7$, $4$ et $-12$", resultat(2, 3), "Ex2 Q3")
ecrit(f"$({tex(fac)}) \\times \\ldots = {prod}$", enonce(2), "Ex2 Q3 : énoncé et schéma")
(h0, t0), (h1, t1) = FIG.THERMO
ok((h0, t0, h1, t1) == (18, 6, 23, -9) and t1 - t0 == -15 and FIG.BAISSE == -3, "Ex2 : températures")
ok(FIG.temperature(21) == -3 and FIG.temperature(25) == -15 and min(h for h in range(18, 40) if FIG.temperature(h) <= -15) == 25,
   "Ex2 Q5 : 21 h et 1 h du matin")
ecrit("À 18 h, un thermomètre indique $6\\ \\text{°C}$ ; à 23 h, il indique $-9\\ \\text{°C}$", enonce(2), "Ex2 : énoncé")
ecrit("$-15\\ \\text{°C}$ en $5$ heures, soit $-3\\ \\text{°C}$ par heure", resultat(2, 4), "Ex2 Q4")
ecrit("À 21 h, le thermomètre indique $-3\\ \\text{°C}$. Il indiquera $-15\\ \\text{°C}$ à 1 h du matin", resultat(2, 5), "Ex2 Q5")

# Exercice 3 : priorités
a, b, c = FIG.A_EXPR
A_, B_ = a + b * c, (a + b) * c
da, db, dc, dd = FIG.ARBRE_D
C_ = F(18, -3) - (-2) * 7
D_ = F(da - db * dc, dd)
E_ = F(-4 * 6 + 3, -7)
ok((A_, B_, C_, D_, E_) == (-17, 8, 8, -2, 3), "Ex3 : A, B, C, D, E")
ok(FIG.valeurs_d() == (-12, 10, -2), "Ex3 : valeurs de l'arbre de D")
ecrit("$A = -17$ et $B = 8$", resultat(3, 1), "Ex3 Q1")
ecrit("$C = 8$", resultat(3, 2), "Ex3 Q2")
ecrit("$D = -2$", resultat(3, 3), "Ex3 Q3")
ecrit("$E = 3$", resultat(3, 4), "Ex3 Q4")
for nom, expr in (("A", "-5 + 3 \\times (-4)"), ("B", "(-5 + 3) \\times (-4)"), ("C", "18 \\div (-3) - (-2) \\times 7"),
                  ("D", "\\left[-2 - 3 \\times (-4)\\right] \\div (-5)"), ("E", "\\dfrac{-4 \\times 6 + 3}{-7}")):
    ecrit(f"${nom} = {expr}$", enonce(3), f"Ex3 : {nom} dans l'énoncé")
    ok(evalue(expr) == {"A": A_, "B": B_, "C": C_, "D": D_, "E": E_}[nom], f"Ex3 : valeur de {nom}")

# Exercice 4 : QCM
g = FIG.GRILLE_INES
nb, nm, nv = g.count("B"), g.count("M"), g.count("V")
ok(len(g) == FIG.NB_QUESTIONS == 20 and (nb, nm, nv) == (12, 6, 2), f"Ex4 : grille {nb}, {nm}, {nv}")
ok((FIG.BONNE, FIG.MAUVAISE, FIG.SANS) == (4, -3, 0), "Ex4 : barème")
s_ines = nb * FIG.BONNE + nm * FIG.MAUVAISE + nv * FIG.SANS
ok(s_ines == 30 and FIG.score_tout_repondu(8) == -4 and FIG.score_tout_repondu(9) == 3, "Ex4 Q1-Q2")
ecrit("$12$ bonnes réponses, $6$ mauvaises et $2$ questions sans réponse", question(4, 1), "Ex4 Q1 : décompte")
ecrit("Le score d’Inès est de $30$ points", resultat(4, 1), "Ex4 Q1")
ecrit("Le score de Hugo est de $-4$ points", resultat(4, 2), "Ex4 Q2")
ok(FIG.SCORES == [30, -4, 17, -11, 3] and F(sum(FIG.SCORES), 5) == 7, "Ex4 Q3 : moyenne")
ecrit("$30$ ; $-4$ ; $17$ ; $-11$ et $3$", enonce(4), "Ex4 Q3 : scores de l'énoncé")
ecrit("Le score moyen du groupe est de $7$ points", resultat(4, 3), "Ex4 Q3")
# chaque score du groupe est possible (bonnes + mauvaises ≤ 20)
for s in FIG.SCORES:
    ok(any(4 * bb - 3 * mm == s for bb in range(21) for mm in range(21 - bb)), f"Ex4 : score {s} impossible")
# Q4 : le plus petit nombre de bonnes réponses donnant un score positif, en répondant à tout
seuil = min(bb for bb in range(21) if FIG.score_tout_repondu(bb) > 0)
ok(seuil == 9 and all(FIG.score_tout_repondu(bb) < 0 for bb in range(9)), "Ex4 Q4 : seuil de 9")
ok(all(FIG.score_tout_repondu(bb + 1) - FIG.score_tout_repondu(bb) == 7 for bb in range(20)), "Ex4 Q4 : +7")
ok([FIG.score_tout_repondu(bb) for bb in FIG.BARRES] == [-18, -11, -4, 3, 10, 17], "Ex4 : diagramme")
ecrit("Oui, Hugo a raison", resultat(4, 4), "Ex4 Q4")
ecrit("$-11$ pour $7$ bonnes réponses, $-4$ pour $8$, $3$ pour $9$ et $10$ pour $10$", question(4, 4), "Ex4 Q4 : scores successifs")

# FAQ : exemples justes et différents des exercices
faq = " ".join(r for _, r in INFO["faq"])


def calc_texte(s):
    s = s.replace("−", "-").replace("×", "*").replace("÷", "/").replace("²", "**2").replace("⁵", "**5")
    return eval(re.sub(r"\d+", lambda m: f"F({m.group(0)})", s), {"F": F})


for chaine in re.findall(r"(?:[-−(]*\d[\d\s()×÷+−²⁵-]*=\s*)+[−-]?\d+", faq):
    morceaux = [mo.strip() for mo in chaine.split("=")]
    vs = [calc_texte(mo) for mo in morceaux]
    ok(all(v == vs[0] for v in vs), f"FAQ : « {chaine} »")
for frag in ("(−5) × (−8) = 40", "(−40) ÷ (−8) = 5", "(−63) ÷ (−9) = 7", "7 + 2 × (−5) = 7 + (−10) = −3", "−5² = −(5 × 5) = −25",
             "(−2)⁵ = −32", "4 − (−9) = 4 + 9 = 13", "10 ÷ (−2) − (−8) = −5 + 8 = 3"):
    ecrit(frag, faq, "FAQ")
ok(calc_texte("(−1) × (−2) × (−3) × 5") == -30, "FAQ : produit de quatre facteurs")
for v in ("−108", "−17", "−120", "3,5"):
    ok(v not in faq, f"FAQ : « {v} » donnerait une réponse d'exercice")

# ---------------------------------------------------------------- 3. Schémas
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
fig = FIG.FIGURES
ok("-108" not in fig["pyramide-de-produits-nombres-relatifs-a-completer"] and "$-6$" not in fig["pyramide-de-produits-nombres-relatifs-a-completer"],
   "schéma de l'énoncé 1 : la pyramide ne doit pas être remplie")
ok(all(f"${FIG.m(v)}$" in fig["pyramide-de-produits-nombres-relatifs-completee"] for r in pyr for v in r), "pyramide complétée")
ok(all(f"${FIG.m(v)}$" not in fig["arbre-de-calcul-expression-avec-nombres-relatifs"] for v in (-12, 10)),
   "schéma de l'énoncé 3 : l'arbre ne doit pas être rempli")
ok(all(f"${FIG.m(v)}$" in fig["arbre-de-calcul-complete-resultat-moins-2"] for v in (-12, 10, -2)), "arbre de D complété")
ok("score" not in fig["grille-de-reponses-qcm-bonnes-mauvaises-sans-reponse"], "schéma de l'énoncé 5 : pas de score")
ok("$-7$" not in fig["thermometres-6-degres-a-18-h-et-moins-9-degres-a-23-h"] and "$-3$" not in fig["thermometres-6-degres-a-18-h-et-moins-9-degres-a-23-h"].split("°C")[0],
   "schéma de l'énoncé 2 : pas de réponse")
ok("{$6$\\,°C}" in fig["thermometres-6-degres-a-18-h-et-moins-9-degres-a-23-h"] and "{$-9$\\,°C}" in fig["thermometres-6-degres-a-18-h-et-moins-9-degres-a-23-h"],
   "thermomètres : 6 °C et −9 °C")
ok("$42 \\div (-6) = -7$" in fig["nombre-manquant-multiplication-et-division-reciproques"], "schéma du nombre manquant")
ok("{$-3$\\,°C à 21 h}" in fig["baisse-de-temperature-moins-3-degres-par-heure"] and "$-15$\\,°C" in fig["baisse-de-temperature-moins-3-degres-par-heure"],
   "graphique des températures")
ok("$+48$" in fig["score-qcm-sur-une-droite-graduee-plus-48-moins-18"] and "$-18$" in fig["score-qcm-sur-une-droite-graduee-plus-48-moins-18"]
   and "score : $30$" in fig["score-qcm-sur-une-droite-graduee-plus-48-moins-18"], "droite graduée du score")
ok("moyenne : $7$" in fig["moyenne-de-scores-positifs-et-negatifs-droite-graduee"], "droite graduée de la moyenne")
ok("$A = -5 + 3 \\times (-4)$" in fig["priorites-operatoires-deux-arbres-de-calcul"] and "$B = (-5 + 3) \\times (-4)$" in fig["priorites-operatoires-deux-arbres-de-calcul"]
   and "$-17$" in fig["priorites-operatoires-deux-arbres-de-calcul"] and "{$8$}" in fig["priorites-operatoires-deux-arbres-de-calcul"], "deux arbres A et B")
for f in INFO["figures"]:
    ok(re.search(r"\d", f["alt"]) is not None or f.get("carte"), f"alt sans nombre : {f['nom']}")

# ---------------------------------------------------------------- 4. L'outil, comparé à un calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const R = bac.window.OTRelatifs
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map((c) => {
  const r = R.construire(c)
  const o = { html: R.resultatHtml(r), txt: R.resultatTxt(r) }
  if (r.erreur) { o.erreur = r.erreur; return o }
  o.valeur = r.verif.valeur
  o.lignes = r.verif.lignes
  o.titres = r.etapes.map((x) => x.titre)
  o.ops = r.etapes.map((x) => x.ops.map(R.texteBrut))
  return o
})
process.stdout.write(JSON.stringify({ exemples: R.EXEMPLES, out }))
"""
OUTIL = FRONT / "scripts" / "ressources" / "outils" / "calcul-relatifs.js"


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(OUTIL)], input=json.dumps(cas, ensure_ascii=False),
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


def fr(s):
    n, d = s.split("/")
    return F(int(n), int(d))


EXPOS = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def ligne_python(s):
    """Une ligne écrite par l'outil (−5 + (−12), (−3)², 13/3…) → valeur exacte, calculée par Python."""
    s = s.replace("\u202f", "").replace("−", "-").replace("×", "*").replace("÷", "/").replace("[", "(").replace("]", ")").replace(",", ".")
    s = re.sub(f"[{EXPOS}]+", lambda m: "**" + "".join(str(EXPOS.index(c)) for c in m.group(0)), s)
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", s), {"F": F})


def nb_operations(s):
    s = s.replace(" ", "").replace("−", "-")
    s = re.sub(r"\d+(?:,\d+)?/\d+", "N", s)            # une fraction écrite par l'outil est un nombre
    s = re.sub(r"(^|[(\[])\s*-(?=[\dN])", r"\1", s)    # signe d'un nombre, pas une opération
    return len(re.findall(r"[-+×÷]", s)) + len(re.findall(f"[{EXPOS}]+", s))


def groupes_ops(s):
    """Une parenthèse ou un crochet qui contient encore une opération."""
    s = re.sub(r"\(−?[\d, /]+\)", "N", s)
    s = re.sub(r"([(\[])−(?=\d)", r"\1", s)
    return re.search(r"[(\[][^()\[\]]*[−+×÷" + EXPOS + r"][^()\[\]]*[)\]]", s)


def hors_parentheses(s):
    avant = None
    while avant != s:
        avant = s
        s = re.sub(r"\([^()\[\]]*\)|\[[^()\[\]]*\]", "N", s)
    return s


# Calculs tirés au hasard : arbre, écriture (plusieurs façons de taper) et valeur exacte indépendante.
LIM = 10 ** 15


class Impossible(Exception):
    pass


def feuille():
    t = random.random()
    if t < 0.12:
        return ("n", F(0))
    if t < 0.25:
        return ("n", F(random.randint(-99, 99), 10))
    return ("n", F(random.randint(-15, 15)))


def arbre(prof):
    t = random.random()
    if prof == 0 or t < 0.28:
        return feuille()
    if t < 0.52:
        return ("op", random.choice("+-"), arbre(prof - 1), arbre(prof - 1))
    if t < 0.78:
        return ("op", random.choice("*/"), arbre(prof - 1), arbre(prof - 1))
    if t < 0.88:
        base = feuille() if random.random() < 0.6 else ("par", arbre(prof - 1))
        return ("pow", base, random.randint(0, 4))
    if t < 0.94:
        return ("neg", ("par", arbre(prof - 1)) if random.random() < 0.6 else ("pow", ("n", F(random.randint(1, 9))), random.randint(2, 3)))
    return ("par", arbre(prof - 1))


def val(n):
    k = n[0]
    if k == "n":
        return n[1]
    if k == "par":
        return val(n[1])
    if k == "neg":
        r = -val(n[1])
    elif k == "pow":
        b = val(n[1])
        if b == 0 and n[2] == 0:
            raise Impossible("0^0")
        r = b ** n[2]
    else:
        a, b = val(n[2]), val(n[3])
        if n[1] == "/" and b == 0:
            raise Impossible("division par 0")
        r = {"+": a + b, "-": a - b, "*": a * b, "/": a / b if b else None}[n[1]]
    if abs(r.numerator) > LIM or r.denominator > LIM:
        raise Impossible("trop grand")
    return r


PRIO = {"+": 1, "-": 1, "*": 2, "/": 2}


def nombre_txt(v, debut):
    s = f"{float(abs(v)):g}" if v.denominator != 1 else str(abs(v.numerator))
    s = s.replace(".", random.choice((",", ".")))
    if v < 0:
        s = random.choice(("−", "-")) + s
        if not debut or random.random() < 0.15:
            if not debut and random.random() < 0.1:
                return s                                  # 3 × −4 : accepté, réécrit avec parenthèses
            return "(" + s + ")"
    return s


def ecrire(n, debut=True, besoin=0):
    """Écriture avec les parenthèses nécessaires (besoin = priorité minimale sans parenthèses)."""
    k = n[0]
    if k == "n":
        return nombre_txt(n[1], debut)
    if k == "par":
        o, f = random.choice((("(", ")"), ("[", "]"))) if random.random() < 0.3 else ("(", ")")
        return o + ecrire(n[1], True, 0) + f
    if k == "pow":
        b = n[1]
        if b[0] == "n":
            bt = nombre_txt(b[1], True)
            if b[1] < 0 and not bt.startswith("("):
                bt = "(" + bt + ")"
        else:
            bt = ecrire(b, True, 0)
        return bt + random.choice((f"^{n[2]}", "^" + str(n[2]) if n[2] > 3 else "²³"[n[2] - 2] if n[2] >= 2 else f"^{n[2]}"))
    if k == "neg":
        s = random.choice(("−", "-")) + ecrire(n[1], False, 3)
        return s if debut else "(" + s + ")"
    o = n[1]
    p = PRIO[o]
    g = ecrire(n[2], debut, p)
    d = ecrire(n[3], False, p + 1)
    sym = {"+": "+", "-": random.choice(("−", "-")), "*": random.choice(("×", "*", "x")), "/": random.choice(("÷", "/", ":"))}[o]
    sp = random.choice(("", " "))
    s = g + sp + sym + sp + d
    if p < besoin:
        return "(" + s + ")"
    return s


def compte_ops(n):
    k = n[0]
    if k == "n":
        return 0
    if k == "par":
        return compte_ops(n[1])
    if k in ("neg", "pow"):
        return 1 + compte_ops(n[1])
    return 1 + compte_ops(n[2]) + compte_ops(n[3])


random.seed(11)
cas, attendus = [], []
while len(cas) < 3000:
    a = arbre(random.randint(1, 4))
    if compte_ops(a) == 0 or compte_ops(a) > 18:
        continue
    try:
        v = val(a)
    except Impossible as x:
        v = str(x)
    cas.append(ecrire(a))
    attendus.append(v)
res = outil(cas)
EXEMPLES, sorties = res["exemples"], res["out"]
nb_calculs = nb_lignes = nb_refus = 0
TITRES_ADD = ("L’addition", "La soustraction", "Les additions", "Les soustractions")
TITRES_MUL = ("La multiplication", "La division", "Les multiplications", "Les divisions")
for c, att, r in zip(cas, attendus, sorties):
    ok("NaN" not in r["html"] + r["txt"] and "undefined" not in r["html"] + r["txt"] and "Infinity" not in r["html"], f"outil : texte {c}")
    if isinstance(att, str):
        nb_refus += 1
        mot = {"division par 0": "Division par 0", "0^0": "0⁰", "trop grand": "trop grands"}[att]
        ok("erreur" in r and mot in r["erreur"], f"outil : « {c} » ({att}) accepté ou mal expliqué : {r.get('erreur')}")
        continue
    if "erreur" in r:
        ok(False, f"outil : « {c} » refusé à tort ({r['erreur']})")
        continue
    nb_calculs += 1
    ok(fr(r["valeur"]) == att, f"outil : « {c} » = {r['valeur']} au lieu de {att}")
    lignes = r["lignes"]
    for L in lignes:
        nb_lignes += 1
        try:
            ok(ligne_python(L) == att, f"outil : ligne « {L} » de « {c} » ne vaut pas {att}")
        except Exception as x:  # noqa: BLE001
            ok(False, f"outil : ligne illisible « {L} » ({x})")
    ops = [nb_operations(L) for L in lignes]
    ok(all(b < a for a, b in zip(ops, ops[1:])) and ops[-1] == 0, f"outil : étapes sans progrès pour « {c} » : {lignes}")
    ok(len(r["titres"]) == len(lignes) - 1 == len(r["ops"]) and all(r["ops"]), f"outil : étapes incomplètes pour « {c} »")
    for avant, titre in zip(lignes, r["titres"]):
        haut = hors_parentheses(avant)
        groupes = groupes_ops(avant)
        if titre.startswith(TITRES_ADD):
            ok(not re.search(f"[×÷{EXPOS}]", haut) and not groupes, f"outil : addition avant une priorité dans « {avant} » ({titre})")
        if titre.startswith(TITRES_MUL):
            ok(not re.search(f"[{EXPOS}]", haut) and not groupes, f"outil : multiplication avant une priorité dans « {avant} » ({titre})")
        if titre.startswith("Dans"):
            ok(groupes is not None, f"outil : « {titre} » sans parenthèse dans « {avant} »")
    ok(r["html"].count('<p class="cr__ligne">') == len(lignes) - 1
       and (r["txt"].startswith(lignes[0]) if len(lignes) > 1 else r["txt"].startswith("Aucune opération")), f"outil : rendu de « {c} »")
ok(nb_calculs >= 2400 and nb_refus >= 100, f"seulement {nb_calculs} calculs et {nb_refus} refus contrôlés")

ERREURS = {"": "Tapez un calcul", "3 +": "il manque un nombre", "(2 + 3": "parenthèse fermante", "2 + 3)": "en trop",
           "5 ÷ 0": "Division par 0", "0^0": "0⁰", "2^-1": "Exposant négatif", "2^13": "Exposant", "abc": "Caractère non reconnu",
           "()": "Parenthèses vides", "[2 + 3)": "doit être fermé", "1234567890123 + 1": "trop long", "99999999 ^ 3": "trop grands",
           "2 ×": "il manque un nombre", "× 2": "Un nombre manque", "(2)3": "Il manque une opération", "2^3^2": "Puissance de puissance",
           "2..5": "Virgule mal placée"}
r_err = outil(list(ERREURS))["out"]
for (saisie, mot), r in zip(ERREURS.items(), r_err):
    ok("erreur" in r and mot in r["erreur"], f"outil : saisie « {saisie} » : {r.get('erreur')}")

# Saisies acceptées et calculs de la page : l'outil écrit les mêmes lignes que les corrigés.
PAGE = {"-5 + 3 × (-4)": ["−5 + 3 × (−4)", "−5 + (−12)", "−17"],
        "(−5 + 3) × (−4)": ["(−5 + 3) × (−4)", "(−2) × (−4)", "8"],
        "18 ÷ (−3) − (−2) × 7": ["18 ÷ (−3) − (−2) × 7", "−6 − (−14)", "8"],
        "[−2 − 3 × (−4)] ÷ (−5)": ["[−2 − 3 × (−4)] ÷ (−5)", "[−2 − (−12)] ÷ (−5)", "10 ÷ (−5)", "−2"],
        "(-4 x 6 + 3) / (-7)": ["((−4) × 6 + 3) ÷ (−7)", "(−24 + 3) ÷ (−7)", "(−21) ÷ (−7)", "3"],
        "2 × (−3)² − 5 × (−3) + 1": ["2 × (−3)² − 5 × (−3) + 1", "2 × 9 − 5 × (−3) + 1", "18 − (−15) + 1", "33 + 1", "34"],
        "2 x -3": ["2 × (−3)", "−6"], "2(−3)": ["2 × (−3)", "−6"], "−4²": ["−4²", "−16"], "(−0,5) × (−12)": ["(−0,5) × (−12)", "6"],
        "12 * 3 / 8": ["12 × 3 ÷ 8", "36 ÷ 8", "4,5"], "10 ÷ 3": ["10 ÷ 3", "10/3"], "1000 × 100": ["1000 × 100", "100 000"]}
r_page = outil(list(PAGE))["out"]
for (saisie, lignes), r in zip(PAGE.items(), r_page):
    ok(r.get("lignes") == lignes, f"outil : « {saisie} » → {r.get('lignes')} au lieu de {lignes}")
ok("environ 3,333" in r_page[-2]["html"] and "cr__frac" in r_page[-2]["html"], "outil : quotient en fraction et valeur approchée")
ops_ex = " ".join(" ".join(x) for x in outil(["[5 − 2 × (−4)] ÷ (−3)"])["out"][0]["ops"])
ecrit("2 × (−4) = −8 : deux facteurs de signes contraires, donc le produit est négatif (2 × 4 = 8).", ops_ex, "outil : explication d'un produit")
ecrit("5 − (−8) = 5 + 8 = 13 : soustraire −8, c’est ajouter son opposé, 8.", ops_ex, "outil : explication d'une soustraction")

# Exemples de l'outil : justes, différents des calculs de la page
CALCULS_PAGE = {re.sub(r"\s", "", k.replace("-", "−").replace("x", "×").replace("*", "×").replace("/", "÷")) for k in PAGE}
r_ex = outil([e[1] for e in EXEMPLES])["out"]
ok(len(EXEMPLES) >= 5 and all("erreur" not in r for r in r_ex), "outil : exemples")
for e_, r in zip(EXEMPLES, r_ex):
    ok(re.sub(r"\s", "", e_[1]) not in CALCULS_PAGE, f"outil : l'exemple « {e_[1]} » est un calcul de la page")
    ok(fr(r["valeur"]) not in (F(-17), F(8), F(-2), F(3), F(34), F(-108)), f"outil : l'exemple « {e_[1]} » donne une réponse de la page")
ok(r_ex[0]["txt"] == "−7 + 2 × (−6) = −7 + (−12) = −19.", f"outil : premier exemple {r_ex[0]['txt']}")
ok(any("cr__frac" in r["html"] for r in r_ex) and any("<sup>" in r["html"] for r in r_ex) and any("[" in r["lignes"][0] for r in r_ex),
   "outil : les exemples montrent une fraction, une puissance et des crochets")
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'calcul-relatifs': {" in mjs and "calculRelatifsHtml" in mjs and INFO["outil"] == "calcul-relatifs", "outil déclaré")
pre = subprocess.run(["node", "--input-type=module", "-e",
                      "import { calculRelatifsHtml } from './scripts/ressources/calcul-relatifs.mjs'; process.stdout.write(calculRelatifsHtml())"],
                     cwd=FRONT, capture_output=True, text=True, encoding="utf-8")
ok(pre.returncode == 0 and r_ex[0]["html"] in pre.stdout, f"outil : HTML écrit au build {pre.stderr[:300]}")
ok(pre.stdout.count("data-cr-champ") == 1 and pre.stdout.count("data-cr-exemple=") == len(EXEMPLES) and pre.stdout.count("data-cr-touche=") == 10,
   "outil : champ, exemples et touches")
css = (FRONT / "scripts" / "ressources" / "exercices.css").read_bytes()
ok(css.count(b".cr__etapes {") == 1 and css.count(b".cr__frac {") == 1, "outil : style")

# ---------------------------------------------------------------- 5. Référencement et forme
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
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 4, "4 exercices")
ok(re.search(r"## Exercice 4 : [^\n]*\{Collège\}\n\n\*[^*]*· Synthèse ·", CORPS) is not None, "le dernier exercice doit être la synthèse")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
for k, niv in niveaux:
    ok(re.search(rf"## Exercice {k} :.*\n\n\*[^*]*· {niv.strip()} ·", CORPS) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
ok(len(niveaux) == 4 and niveaux[-1][1].strip() == "Synthèse", "tableau des exercices")
for k, th in re.findall(r"^\| (\d) \| ([^|]+) \| [^|]+ \|$", CORPS, re.M):
    ok(re.search(rf"^## Exercice {k} : {re.escape(th.strip())} \{{Collège\}}$", CORPS, re.M) is not None, f"Ex{k} : thème du tableau ≠ titre")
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
retour = (FRONT / "contenu" / "exercices-corriges" / "calcul-litteral-4e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/nombres-relatifs-4e"' in retour, "lien retour depuis calcul-litteral-4e")
ok("’" in TEXTE and "'" not in CORPS, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(r"\b4 exercices\b", INFO["description"]) and re.search(r"\b4 exercices\b", INFO["chapo"]) and INFO["resume"].startswith("4 exercices"),
   "nombre d'exercices annoncé")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées, "
      f"{nb_calculs} calculs de l'outil dont {nb_lignes} lignes recalculées, {nb_refus} refus), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
