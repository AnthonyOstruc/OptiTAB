# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les fractions (4e) ».

    python -X utf8 contenu/exercices-corriges/fractions-4e/verifier.py

1. Recalcule en nombres exacts chaque relation écrite dans la page (égalités,
   inégalités, et les « ≠ » des erreurs fréquentes, qui doivent être vraiment
   différents).
2. Refait chaque réponse par un calcul indépendant : les expressions A à J
   sont relues dans les énoncés et recalculées, puis comparées aux résultats ;
   réservoir, trajet, tarte, inverses, bouteilles et dépenses de Léa sont
   recalculés à partir des données des schémas ; chaque fraction d'un résultat
   est irréductible ; les erreurs fréquentes chiffrées donnent bien un autre
   nombre ; contrôle la FAQ (exemples justes et différents des exercices).
3. Contrôle les schémas sur leur source (figures/figures.py) : ce qu'ils
   dessinent est ce que dit la page, et les schémas des énoncés ne donnent pas
   la réponse.
4. Compare l'outil « Calcul pas à pas avec des fractions »
   (scripts/ressources/outils/calcul-fractions.js, exécuté par Node) à un calcul
   exact indépendant sur des milliers de calculs tirés au hasard : valeur
   finale, chaque ligne intermédiaire égale à la valeur, une opération en moins
   à chaque étape, ordre des priorités, chaque résultat intermédiaire
   irréductible, écriture décimale exacte ou valeur approchée juste, refus des
   saisies impossibles ; l'outil écrit les mêmes lignes que les corrigés ; ses
   exemples ne sont pas des calculs de la page.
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
from math import gcd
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


tex = FIG.tex          # 5 ; -\dfrac{3}{4}


# ---------------------------------------------------------------- 1. Relations numériques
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
    e = (e.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("\\;", "").replace("{,}", ".")
         .replace("\\times", "*").replace("\\div", "/").replace("−", "-").replace("[", "(").replace("]", ")"))
    e = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", e).replace("^", "**")
    if not e or not re.fullmatch(r"[\d.\s+\-*/()]+", e):
        return None
    try:
        return eval(re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", e), {"F": F})
    except (SyntaxError, ZeroDivisionError, TypeError):
        return None


OPS = r"(<|>|=|\\neq)"
VERIF = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b, "\\neq": lambda a, b: a != b}
nb_relations = nb_differents = 0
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
        nb_differents += op == "\\neq"
        ok(VERIF[op](a, b), f"relation fausse dans « {seg.strip()} » : {a} {op} {b}")
ok(nb_relations >= 90 and nb_differents >= 3,f"seulement {nb_relations} relations et {nb_differents} « ≠ » recalculés")

# ---------------------------------------------------------------- 2. Chaque réponse, recalculée
# Les expressions A à J : relues dans les énoncés, recalculées, comparées au résultat de la question.
EXPRS = {}
for k in range(1, 5):
    for q, (lettre, expr) in enumerate(re.findall(r"^\d+\. \$([A-Z]) = (.+?)\$$", enonce(k), re.M), start=1):
        EXPRS[lettre] = (k, q, expr, evalue(expr))
ok(sorted(EXPRS) == list("ABCDEFGHIJ"), f"expressions trouvées : {sorted(EXPRS)}")
for lettre, (k, q, expr, v) in EXPRS.items():
    ok(v is not None, f"{lettre} illisible : {expr}")
    if v is None:
        continue
    if lettre in "HIJ":
        q += 1                       # exercice 3 : la question 1 porte sur les inverses
    ok(question(k, q).startswith(f"{q} : Calculer {lettre}"), f"{lettre} : titre de la question {k}.{q}")
    ecrit(f"${lettre} = {tex(v)}$", resultat(k, q), f"{lettre} = {v}")
# … et les mêmes valeurs à partir des données des schémas
a, b = FIG.A_TERMES
ok(EXPRS["A"][3] == a + b, "A : schéma ≠ énoncé")
ok(EXPRS["J"][3] == 10, "J = 10")

# Exercice 1, question 5 : le réservoir
rempli, ajout = FIG.RESERVOIR
ecrit(f"rempli aux ${tex(rempli)}$", enonce(1), "Ex1 : réservoir")
ecrit("d’un tiers de sa capacité", enonce(1), "Ex1 : un tiers")
ok(ajout == F(1, 3), "Ex1 : un tiers = 1/3")
ecrit(f"rempli aux ${tex(rempli + ajout)}$", resultat(1, 5), "Ex1 Q5 : partie remplie")
ecrit(f"${tex(1 - rempli - ajout)}$ vide", resultat(1, 5), "Ex1 Q5 : partie vide")
ok(rempli + ajout != rempli + ajout * rempli, "Ex1 Q5 : l'erreur fréquente change le résultat")

# Exercice 2 : trajet et tarte
km, part = FIG.TRAJET
ecrit(f"${km}$ km", enonce(2), "Ex2 : trajet")
ecrit(f"les ${tex(part)}$ du trajet", enonce(2), "Ex2 : fraction du trajet")
ecrit(f"Il a parcouru ${part * km}$ km ; il lui reste ${km - part * km}$ km.", resultat(2, 4), "Ex2 Q4")
ok(F(km, part.numerator) * part.denominator == 75 != part * km, "Ex2 Q4 : erreur fréquente (75 km)")
reste, mange = FIG.TARTE
ecrit(f"Il reste les ${tex(reste)}$ d’une tarte. Tom mange les ${tex(mange)}$ de ce reste.", enonce(2), "Ex2 : tarte")
ok(mange * reste == F(1, 2), "Ex2 Q5 : 2/3 × 3/4 = 1/2")
ecrit("la **moitié** de la tarte entière ; il en reste $\\dfrac{1}{4}$", resultat(2, 5), "Ex2 Q5")
ok(reste - mange * reste == F(1, 4), "Ex2 Q5 : reste 1/4")

# Exercice 3 : inverses et bouteilles
inv = FIG.INVERSES
ecrit("$\\dfrac{4}{7}$ ; $-3$ ; $\\dfrac{1}{5}$ et $0{,}25$", enonce(3), "Ex3 : nombres dont on cherche l'inverse")
ok([F(4, 7), F(-3), F(1, 5), F("0.25")] == inv, "Ex3 : schéma des inverses ≠ énoncé")
ecrit("Les inverses sont " + " ; ".join(f"${tex(1 / v)}$" for v in inv[:3]) + f" et ${tex(1 / inv[3])}$.", resultat(3, 1), "Ex3 Q1")
ok(all(v * (1 / v) == 1 and (v > 0) == (1 / v > 0) for v in inv), "Ex3 Q1 : produits et signes")
litres, cont = FIG.BIDON
ecrit(f"bidon de ${litres}$ litres", enonce(3), "Ex3 : bidon")
ecrit(f"bouteilles de ${tex(cont)}$ de litre", enonce(3), "Ex3 : bouteilles")
ok((litres / cont).denominator == 1, "Ex3 Q5 : le bidon se vide exactement")
ecrit(f"On remplit ${int(litres / cont)}$ bouteilles pleines.", resultat(3, 5), "Ex3 Q5")
ok(litres * cont == 9 != litres / cont, "Ex3 Q5 : erreur fréquente (multiplier)")
ok(F(6, 5) * F(10, 9) != EXPRS["H"][3] and F(-4, 9) * F(-3, 2) != EXPRS["I"][3], "Ex3 : erreurs fréquentes de H et I")

# Exercice 4 : Léa
livre, pjeu, fin = FIG.LEA
v = FIG.lea()
ecrit(f"Elle dépense d’abord ${tex(livre)}$ de cette somme pour acheter un livre, puis les ${tex(pjeu)}$ de ce qui lui reste "
      f"pour acheter un jeu. Il lui reste alors ${fin}$ €.", enonce(4), "Ex4 : énoncé")
ecrit(f"il lui reste ${tex(v['apres_livre'])}$ de la somme reçue", resultat(4, 1), "Ex4 Q1")
ecrit(f"${tex(v['jeu'])}$ de la somme reçue", resultat(4, 2), "Ex4 Q2")
ok(v["jeu"] == F(1, 2), "Ex4 Q2 : le jeu coûte la moitié")
ecrit(f"les ${tex(v['depense'])}$ de la somme reçue ; il lui en reste ${tex(v['reste'])}$", resultat(4, 3), "Ex4 Q3")
ecrit(f"Léa avait reçu ${v['somme']}$ €.", resultat(4, 4), "Ex4 Q4")
ecrit(f"Le livre coûte ${v['prix_livre']}$ € et le jeu ${v['prix_jeu']}$ €", resultat(4, 5), "Ex4 Q5")
ok(v["somme"] - v["prix_livre"] == 50 and pjeu * 50 == v["prix_jeu"] and 50 - v["prix_jeu"] == fin, "Ex4 Q5 : relecture de l'énoncé")
ok(livre + pjeu != v["depense"] and F(1, 3) * fin != v["somme"], "Ex4 : erreurs fréquentes")

# Chaque fraction d'un résultat est irréductible
nb_irred = 0
for k in range(1, 5):
    for q in range(1, len(re.findall(r"^#### Question ", exo(k), re.M)) + 1):
        for n_, d_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", resultat(k, q)):
            nb_irred += 1
            ok(gcd(int(n_), int(d_)) == 1, f"Ex{k} Q{q} : {n_}/{d_} n'est pas irréductible")
ok(nb_irred >= 17,f"seulement {nb_irred} fractions de résultat contrôlées")

# FAQ : exemples justes et différents des exercices
faq = " ".join(r for _, r in INFO["faq"])


def calc_texte(s):
    s = s.replace("−", "-").replace("×", "*").replace("÷", "/")
    return eval(re.sub(r"(\d+)/(\d+)|(\d+)", lambda m: f"F({m.group(1)},{m.group(2)})" if m.group(1) else f"F({m.group(3)})", s), {"F": F})


nb_faq = 0
for chaine in re.findall(r"(?:[(\d][\d\s/()×÷+−]*=\s*)+−?\d+(?:/\d+)?", faq):
    morceaux = [mo.strip() for mo in chaine.split("=")]
    vs = [calc_texte(mo) for mo in morceaux]
    nb_faq += 1
    ok(all(x == vs[0] for x in vs), f"FAQ : « {chaine} »")
ok(nb_faq >= 7, f"FAQ : {nb_faq} calculs")
for frag in ("5/6 + 3/8 = 20/24 + 9/24 = 29/24", "4/15 × 5/8 = (4 × 5)/(15 × 8) = 20/120 = 1/6", "4/5 ÷ 6/7 = 4/5 × 7/6 = 28/30 = 14/15",
             "2/7 × 63 = 63 ÷ 7 × 2 = 18", "2/3 × 3/5 = 2/5", "2/7 + 3/7 × 7/9 = 2/7 + 1/3 = 13/21", "(2/7 + 3/7) × 7/9 = 5/7 × 7/9 = 5/9"):
    ecrit(frag, faq, "FAQ")
ok(F(2, 9) * F(9, 2) == 1 and F(-8) * F(-1, 8) == 1 and F("0.5") * 2 == 1, "FAQ : inverses")
for calc in ("2/3 + 5/6", "3/4 − 5/6", "3/4 × 8/9", "5/6 ÷ 10/9", "12 ÷ 3/4", "6 ÷ 3/5", "3/8 + 1/3", "2/3 × 3/4", "3/5 × 5/6", "1/6 + 1/2"):
    ok(calc not in faq, f"FAQ : « {calc} » est un calcul de la page")

# ---------------------------------------------------------------- 3. Schémas
src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
fig = FIG.FIGURES
e1 = fig["reservoir-eau-de-pluie-rempli-aux-trois-huitiemes"]
maths_e1 = " ".join(re.findall(r"\$([^$]+)\$", e1))
ok("\\dfrac{3}{8}" in maths_e1 and "\\dfrac{1}{3}" in maths_e1 and not re.search(r"24|17", maths_e1), "schéma de l'énoncé 1 : données sans réponse")
ok(e1.count("otNavy!60, line width=0.6pt") == 7, "schéma de l'énoncé 1 : gradué en huitièmes")
c1 = fig["addition-de-fractions-deux-tiers-plus-cinq-sixiemes-en-barres"]
ok("\\dfrac{9}{6}" in c1 and "\\dfrac{3}{6} = \\dfrac{1}{2}" in c1 and "\\dfrac{4}{6}" in c1, "barres de A")
c2 = fig["multiples-de-4-et-de-6-denominateur-commun-12"]
ok("$12$ : le plus petit multiple commun de $4$ et de $6$" in c2 and c2.count("{$12$}") == 2 and c2.count("{$24$}") == 2, "multiples de 4 et de 6")
c3 = fig["reservoir-en-vingt-quatriemes-dix-sept-remplis-sept-vides"]
ok(all(s in c3 for s in ("\\dfrac{3}{8} = \\dfrac{9}{24}", "\\dfrac{1}{3} = \\dfrac{8}{24}", "\\dfrac{7}{24}", "\\dfrac{17}{24}")), "réservoir en 24es")
e2 = fig["tarte-dont-il-reste-les-trois-quarts"]
ok("\\dfrac{3}{4}" in e2 and "\\dfrac{2}{3}" in e2 and "\\dfrac{1}{2}" not in e2 and "\\dfrac{1}{4}" not in e2, "schéma de l'énoncé 2 : sans réponse")
c4 = fig["trois-cinquiemes-de-45-km-bande-de-5-parts"]
ok("3 \\times 9 = 27" in c4 and "reste : $18$ km" in c4 and c4.count("{$9$ km}") == 5, "bande du trajet")
c5 = fig["deux-tiers-des-trois-quarts-d-une-tarte-modele-d-aire"]
ok("\\dfrac{6}{12} = \\dfrac{1}{2}" in c5 and "\\dfrac{3}{12} = \\dfrac{1}{4}" in c5, "modèle d'aire")
e3 = fig["bidon-de-12-litres-et-bouteille-de-trois-quarts-de-litre"]
ok("{$12$ L}" in e3 and "\\dfrac{3}{4}" in e3 and "16" not in e3, "schéma de l'énoncé 3 : sans réponse")
c6 = fig["un-nombre-et-son-inverse-produit-egal-a-1"]
ok(all(f"{{${tex(1 / x)}$}}" in c6 for x in inv) and c6.count("= 1$}") == 4, "inverses et produits")
c7 = fig["seize-bouteilles-de-trois-quarts-de-litre-dans-12-litres"]
ok("$16$ bonds" in c7 and "12 \\div \\dfrac{3}{4} = 16" in c7 and c7.count("controls") == 16, "droite des 16 bouteilles")
e5 = fig["depenses-de-lea-livre-un-sixieme-jeu-trois-cinquiemes-du-reste"]
ok("\\dfrac{1}{6}" in e5 and "\\dfrac{3}{5}" in e5 and "$20$ €" in e5 and not re.search(r"\$(60|10|30)\$|\\dfrac\{1\}\{[23]\}", e5),
   "schéma de l'énoncé 5 : sans réponse")
c10 = fig["bande-en-sixiemes-livre-jeu-et-reste"]
ok("\\dfrac{3}{6} = \\dfrac{1}{2}" in c10 and "\\dfrac{2}{6} = \\dfrac{1}{3}" in c10 and "\\dfrac{5}{6}" in c10, "bande en sixièmes")
c11 = fig["bande-en-sixiemes-10-euros-par-part-somme-60-euros"]
ok("6 \\times 10 = 60" in c11 and "3 \\times 10 = 30" in c11 and "2 \\times 10 = 20" in c11 and c11.count("{$10$ €}") == 6, "bande à 10 € la part")
for f in INFO["figures"]:
    ok(re.search(r"\d", f["alt"]) is not None or f.get("carte"), f"alt sans nombre : {f['nom']}")

# ---------------------------------------------------------------- 4. L'outil, comparé à un calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const R = bac.window.OTFractions
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map((c) => {
  const r = R.construire(c)
  const o = { html: R.resultatHtml(r), txt: R.resultatTxt(r) }
  if (r.erreur) { o.erreur = r.erreur; return o }
  o.valeur = r.verif.valeur
  o.lignes = r.verif.lignes
  o.titres = r.etapes.map((x) => x.titre)
  o.ops = r.etapes.map((x) => x.ops.map(R.texteBrut))
  o.decimal = r.decimal
  o.approx = r.approx
  return o
})
process.stdout.write(JSON.stringify({ exemples: R.EXEMPLES, out }))
"""
OUTIL = FRONT / "scripts" / "ressources" / "outils" / "calcul-fractions.js"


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
    """Une ligne écrite par l'outil (1/3 + 3/4, (−2/3)², 5/7 ÷ 5/14…) → valeur exacte calculée par Python.
    « a/b » entre deux entiers est un nombre (barre de fraction) ; la division s'écrit ÷."""
    s = s.replace("\u202f", "").replace("−", "-").replace("×", "*").replace("÷", "/").replace("[", "(").replace("]", ")")
    s = re.sub(f"[{EXPOS}]+", lambda m: "**" + "".join(str(EXPOS.index(c)) for c in m.group(0)), s)
    return eval(re.sub(r"(\d+)/(\d+)|(\d+)", lambda m: f"F({m.group(1)},{m.group(2)})" if m.group(1) else f"F({m.group(3)})", s), {"F": F})


def nb_operations(s):
    s = s.replace(" ", "").replace("\u202f", "").replace("−", "-")
    s = re.sub(r"\d+/\d+", "N", s)                      # une fraction est un nombre
    s = re.sub(r"(^|[(\[])\s*-(?=[\dN])", r"\1", s)    # signe d'un nombre, pas une opération
    return len(re.findall(r"[-+×÷]", s)) + len(re.findall(f"[{EXPOS}]+", s))


def groupes_ops(s):
    """Une parenthèse ou un crochet qui contient encore une opération."""
    s = re.sub(r"\(−?[\d/\u202f]+\)", "N", s)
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
    if t < 0.08:
        return ("n", F(0))
    if t < 0.40:
        return ("n", F(random.randint(-12, 12)))
    d = random.randint(2, 15)
    return ("lit", random.randint(-14, 14) or 1, d)        # a/b tel quel, parfois non simplifié


def arbre(prof):
    t = random.random()
    if prof == 0 or t < 0.25:
        return feuille()
    if t < 0.52:
        return ("op", random.choice("+-"), arbre(prof - 1), arbre(prof - 1))
    if t < 0.80:
        return ("op", random.choice("*/"), arbre(prof - 1), arbre(prof - 1))
    if t < 0.90:
        base = feuille() if random.random() < 0.6 else ("par", arbre(prof - 1))
        return ("pow", base, random.randint(0, 3))
    if t < 0.95:
        if random.random() < 0.6:
            return ("neg", ("par", arbre(prof - 1)))
        base = ("n", F(random.randint(1, 9))) if random.random() < 0.5 else ("lit", random.randint(1, 9), random.randint(2, 9))
        return ("neg", ("pow", base, random.randint(2, 3)))
    return ("par", arbre(prof - 1))


def val(n):
    k = n[0]
    if k == "n":
        return n[1]
    if k == "lit":
        return F(n[1], n[2])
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


def signe():
    return random.choice(("−", "-"))


def nombre_txt(n, debut):
    if n[0] == "n":
        v = n[1]
        s = str(abs(v.numerator))
        neg = v < 0
    else:
        s = f"{abs(n[1])}/{n[2]}"
        neg = n[1] < 0
    if neg:
        s = signe() + s
        if not debut or random.random() < 0.12:
            if not debut and random.random() < 0.1:
                return s                                  # 2 × −3/4 : accepté, réécrit avec parenthèses
            return "(" + s + ")"
    return s


def ecrire(n, debut=True, besoin=0):
    """Écriture avec les parenthèses nécessaires (besoin = priorité minimale sans parenthèses)."""
    k = n[0]
    if k in ("n", "lit"):
        return nombre_txt(n, debut)
    if k == "par":
        o, f = random.choice((("(", ")"), ("[", "]"))) if random.random() < 0.25 else ("(", ")")
        return o + ecrire(n[1], True, 0) + f
    if k == "pow":
        b = n[1]
        if b[0] == "n":
            bt = nombre_txt(b, True)
            if b[1] < 0 and not bt.startswith("("):
                bt = "(" + bt + ")"
        elif b[0] == "lit":
            bt = "(" + nombre_txt(b, True) + ")"          # (2/3)² : une fraction se met entre parenthèses
        else:
            bt = ecrire(b, True, 0)
        e = n[2]
        return bt + (random.choice((f"^{e}", "²")) if e == 2 else random.choice((f"^{e}", "³")) if e == 3 else f"^{e}")
    if k == "neg":
        s = signe() + ecrire(n[1], False, 3)
        return s if debut else "(" + s + ")"
    o = n[1]
    p = PRIO[o]
    g = ecrire(n[2], debut, p)
    d = ecrire(n[3], False, p + 1)
    if o == "/":
        sym = random.choice(("÷", ":", "/")) if d.startswith("(") else random.choice(("÷", ":"))
    else:
        sym = {"+": "+", "-": signe(), "*": random.choice(("×", "*", "x"))}[o]
    sp = random.choice(("", " "))
    s = g + sp + sym + sp + d
    return "(" + s + ")" if p < besoin else s


def compte_ops(n):
    k = n[0]
    if k in ("n", "lit"):
        return 0
    if k == "par":
        return compte_ops(n[1])
    if k in ("neg", "pow"):
        return 1 + compte_ops(n[1])
    return 1 + compte_ops(n[2]) + compte_ops(n[3])


def num_txt(t):
    """Nombre écrit par l'outil (−17 412,346) → valeur exacte."""
    return F(re.sub(r"\s", "", t).replace("−", "-").replace(",", "."))


def irreductibles(html):
    """Les résultats nouveaux d'une ligne (surlignés) : chaque fraction doit être irréductible."""
    for mk in re.findall(r'<mark class="cr__nv">(.*?)</mark>', html):
        for n_, d_ in re.findall(r'<span class="cr__frac"><span>([\d\u202f]+)</span><span>([\d\u202f]+)</span></span>', mk):
            yield int(n_.replace("\u202f", "")), int(d_.replace("\u202f", ""))


def raisons(n):
    """Toutes les impossibilités d'un calcul : s'il y en a plusieurs, l'outil peut signaler l'une ou l'autre."""
    r = set()
    for e in {"par": [n[1]] if n[0] == "par" else [], "neg": [n[1]] if n[0] == "neg" else [], "pow": [n[1]] if n[0] == "pow" else [],
              "op": [n[2], n[3]] if n[0] == "op" else []}.get(n[0], []):
        r |= raisons(e)
    if not r:
        try:
            val(n)
        except Impossible as x:
            r.add(str(x))
    return r


random.seed(7)
cas, attendus = [], []
while len(cas) < 3000:
    a = arbre(random.randint(1, 4))
    if compte_ops(a) == 0 or compte_ops(a) > 14:
        continue
    try:
        v = val(a)
    except Impossible:
        v = raisons(a)
    cas.append(ecrire(a))
    attendus.append(v)
res = outil(cas)
EXEMPLES, sorties = res["exemples"], res["out"]
nb_calculs = nb_lignes = nb_refus = nb_nv = nb_dec = nb_approx = 0
TITRES_ADD = ("L’addition", "La soustraction", "Les additions", "Les soustractions")
TITRES_MUL = ("La multiplication", "La division", "Les multiplications", "Les divisions")
for c, att, r in zip(cas, attendus, sorties):
    ok("NaN" not in r["html"] + r["txt"] and "undefined" not in r["html"] + r["txt"] and "Infinity" not in r["html"], f"outil : texte {c}")
    # milliers séparés par une espace fine insécable : jamais une espace ordinaire entre deux chiffres
    ok(not re.search(r"\d[  ]\d", r["html"] + r["txt"]), f"outil : espace ordinaire dans un nombre pour « {c} »")
    if isinstance(att, set):
        nb_refus += 1
        mots = [{"division par 0": "Division par 0", "0^0": "0⁰", "trop grand": "trop grands"}[x] for x in att]
        ok(att and "erreur" in r and any(mo in r["erreur"] for mo in mots), f"outil : « {c} » ({att}) accepté ou mal expliqué : {r.get('erreur')}")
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
    # la dernière ligne : un entier ou une fraction irréductible
    fin_l = lignes[-1].replace("\u202f", "").replace("−", "-")
    ok(re.fullmatch(r"-?\d+(/\d+)?", fin_l) is not None and (att.denominator == 1) == ("/" not in fin_l), f"outil : fin « {lignes[-1]} »")
    ops = [nb_operations(L) for L in lignes]
    progres = all(b < a or (b == a == 0 and t == "On simplifie la fraction") for a, b, t in zip(ops, ops[1:], r["titres"]))
    ok(progres and ops[-1] == 0, f"outil : étapes sans progrès pour « {c} » : {lignes}")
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
    for n_, d_ in irreductibles(r["html"]):
        nb_nv += 1
        ok(gcd(n_, d_) == 1, f"outil : résultat {n_}/{d_} non simplifié dans « {c} »")
    if att.denominator != 1:
        if r["decimal"]:
            nb_dec += 1
            ok(F(r["decimal"].replace("\u202f", "").replace("−", "-").replace(",", ".")) == att, f"outil : « soit {r['decimal']} » pour {att}")
        else:
            nb_approx += 1
            d2 = att.denominator
            for p in (2, 5):
                while d2 % p == 0:
                    d2 //= p
            ok(d2 != 1 and abs(F(r["approx"].replace("\u202f", "").replace("−", "-").replace(",", ".")) - att) <= F(1, 2000),
               f"outil : « environ {r['approx']} » pour {att}")
    else:
        ok(not r["decimal"] and not r["approx"], f"outil : écriture décimale inutile pour {att}")
    ok(r["html"].count('<p class="cr__ligne">') == len(lignes) - 1
       and (r["txt"].startswith(lignes[0]) if len(lignes) > 1 else r["txt"].startswith("Aucune opération")), f"outil : rendu de « {c} »")
ok(nb_calculs >= 2300 and nb_refus >= 60 and nb_nv >= 2000 and nb_dec >= 200 and nb_approx >= 1000,
   f"seulement {nb_calculs} calculs, {nb_refus} refus, {nb_nv} résultats, {nb_dec} décimaux et {nb_approx} valeurs approchées contrôlés")

ERREURS = {"": "Tapez un calcul", "3/": "il manque un nombre", "(2/3 + 1": "parenthèse fermante", "2/3 + 1)": "en trop",
           "5 ÷ 0": "Division par 0", "5 ÷ (1/2 − 1/2)": "Division par 0", "3/0": "Dénominateur nul", "2/3²": "entre parenthèses",
           "0,5 + 1/4": "nombre décimal", "2^-1": "Exposant négatif", "2^7": "Exposant", "abc": "Caractère non reconnu",
           "()": "Parenthèses vides", "[2 + 3)": "doit être fermé", "1234567890/7": "Nombre trop long", "0^0": "0⁰",
           "999999999^6": "trop grands", "2 ×": "il manque un nombre", "× 2": "Un nombre manque", "(2/3)4": "Il manque une opération",
           "2^3^2": "Puissance de puissance", "2..5": "Virgule mal placée", "1/2 + 1/" + "+1" * 30: "30 nombres au plus"}
r_err = outil(list(ERREURS))["out"]
for (saisie, mot), r in zip(ERREURS.items(), r_err):
    ok("erreur" in r and mot in r["erreur"], f"outil : saisie « {saisie[:30]} » : {r.get('erreur')}")

# Calculs de la page : l'outil écrit les mêmes lignes que les corrigés.
PAGE = {"2/3 + 5/6": ["2/3 + 5/6", "3/2"], "3/4 − 5/6": ["3/4 − 5/6", "−1/12"], "−7/10 + 4/15": ["−7/10 + 4/15", "−13/30"],
        "2 − 3/7": ["2 − 3/7", "11/7"], "3/8 + 1/3": ["3/8 + 1/3", "17/24"], "1 - 17/24": ["1 − 17/24", "7/24"],
        "3/4 × 8/9": ["3/4 × 8/9", "2/3"], "-6/35 * 14/9": ["−6/35 × 14/9", "−4/15"], "7 x 4/21": ["7 × 4/21", "4/3"],
        "3/5 × 45": ["3/5 × 45", "27"], "2/3 × 3/4": ["2/3 × 3/4", "1/2"],
        "5/6 ÷ 10/9": ["5/6 ÷ 10/9", "3/4"], "−4/9 : 2/3": ["−4/9 ÷ 2/3", "−2/3"], "6 ÷ 3/5": ["6 ÷ 3/5", "10"], "12 ÷ 3/4": ["12 ÷ 3/4", "16"],
        "1/2 + 3/2 × 5/9": ["1/2 + 3/2 × 5/9", "1/2 + 5/6", "4/3"], "(1/2 + 3/2) × 5/9": ["(1/2 + 3/2) × 5/9", "2 × 5/9", "10/9"],
        "(2/3 - 1/4)/(5/6)": ["(2/3 − 1/4) ÷ 5/6", "5/12 ÷ 5/6", "1/2"],
        "1 − 2/5 × (3 − 1/2)": ["1 − 2/5 × (3 − 1/2)", "1 − 2/5 × 5/2", "1 − 1", "0"],
        "3/5 × 5/6": ["3/5 × 5/6", "1/2"], "1/6 + 1/2": ["1/6 + 1/2", "2/3"], "20 ÷ 1/3": ["20 ÷ 1/3", "60"], "6/8": ["6/8", "3/4"]}
r_page = outil(list(PAGE))["out"]
for (saisie, lignes), r in zip(PAGE.items(), r_page):
    ok(r.get("lignes") == lignes, f"outil : « {saisie} » → {r.get('lignes')} au lieu de {lignes}")
ops_page = {s: " ".join(" ".join(x) for x in r.get("ops", [])) for s, r in zip(PAGE, r_page)}
ecrit("3/4 − 5/6 = 9/12 − 10/12 = (9 − 10)/12 = −1/12", ops_page["3/4 − 5/6"], "outil : différence")
ecrit("le plus petit multiple commun de 4 et 6", ops_page["3/4 − 5/6"], "outil : dénominateur commun")
ecrit("2 − 3/7 = 14/7 − 3/7", ops_page["2 − 3/7"], "outil : entier en fraction")
ecrit("diviser par 3/4, c’est multiplier par son inverse 4/3", ops_page["12 ÷ 3/4"], "outil : inverse")
ecrit("un seul des deux nombres est négatif, donc le produit est négatif", ops_page["-6/35 * 14/9"], "outil : signe d'un produit")
ecrit("6/8 = (3 × 2)/(4 × 2) = 3/4 : on divise le numérateur et le dénominateur par 2", ops_page["6/8"], "outil : simplification")
ok("soit 0,75" in r_page[-1]["html"] and "environ 1,333" in r_page[list(PAGE).index("1/2 + 3/2 × 5/9")]["html"], "outil : écriture décimale et valeur approchée")

# Exemples de l'outil : justes, différents des calculs de la page et de ses réponses
norme = lambda s: re.sub(r"\s", "", s.replace("-", "−").replace("x", "×").replace("*", "×").replace(":", "÷"))  # noqa: E731
CALCULS_PAGE = {norme(k) for k in PAGE} | {norme(lg[0]) for lg in PAGE.values()}
REPONSES = {F(3, 2), F(-1, 12), F(-13, 30), F(11, 7), F(17, 24), F(7, 24), F(2, 3), F(-4, 15), F(4, 3), F(27), F(18), F(1, 2), F(1, 4),
            F(7, 4), F(-1, 3), F(5), F(4), F(3, 4), F(-2, 3), F(10), F(16), F(10, 9), F(0), F(5, 6), F(1, 3), F(60), F(30), F(20)}
r_ex = outil([e_[1] for e_ in EXEMPLES])["out"]
ok(len(EXEMPLES) >= 5 and all("erreur" not in r for r in r_ex), "outil : exemples")
for e_, r in zip(EXEMPLES, r_ex):
    ok(norme(e_[1]) not in CALCULS_PAGE, f"outil : l'exemple « {e_[1]} » est un calcul de la page")
    ok(fr(r["valeur"]) not in REPONSES, f"outil : l'exemple « {e_[1]} » donne une réponse de la page ({r['valeur']})")
ok(r_ex[0]["txt"].startswith("3/4 + 1/6 = 11/12."), f"outil : premier exemple {r_ex[0]['txt']}")
ok(any("÷" in r["lignes"][0] for r in r_ex) and any("(" in r["lignes"][0] for r in r_ex) and any(r["lignes"][0].startswith("−") for r in r_ex),
   "outil : les exemples montrent une division, des parenthèses et un nombre négatif")
mjs = (FRONT / "scripts" / "ressources" / "outils.mjs").read_text(encoding="utf-8")
ok("'calcul-fractions': {" in mjs and "calculFractionsHtml" in mjs and INFO["outil"] == "calcul-fractions", "outil déclaré")
pre = subprocess.run(["node", "--input-type=module", "-e",
                      "import { calculFractionsHtml } from './scripts/ressources/calcul-fractions.mjs'; process.stdout.write(calculFractionsHtml())"],
                     cwd=FRONT, capture_output=True, text=True, encoding="utf-8")
ok(pre.returncode == 0 and r_ex[0]["html"] in pre.stdout, f"outil : HTML écrit au build {pre.stderr[:300]}")
ok(pre.stdout.count("data-cf-champ") == 1 and pre.stdout.count("data-cf-exemple=") == len(EXEMPLES) and pre.stdout.count("data-cf-touche=") == 8,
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
ok(nq == 20, f"{nq} questions corrigées")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l'exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
ecrit("Après l’exercice 3, un **outil gratuit**", CORPS, "conseil : place de l'outil")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
retour = (FRONT / "contenu" / "exercices-corriges" / "nombres-relatifs-4e" / "formulaire.md").read_text(encoding="utf-8")
ok('"exercices-corriges/fractions-4e"' in retour, "lien retour depuis nombres-relatifs-4e")
methode = (FRONT / "contenu" / "methodes" / "calculer-avec-des-fractions" / "formulaire.md").read_text(encoding="utf-8")
ok('"4e/fractions-et-nombres-premiers"' in methode, "la méthode des fractions partage le chapitre de 4e (lien automatique vers cette page)")
ok("’" in TEXTE and "'" not in CORPS, "apostrophes typographiques")
ok("'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques (en-tête)")
ok(re.search(r"\b4 exercices\b", INFO["description"]) and re.search(r"\b4 exercices\b", INFO["chapo"]) and INFO["resume"].startswith("4 exercices"),
   "nombre d'exercices annoncé")

print(f"{controles} contrôles ({nq} questions, {nb_relations} relations recalculées dont {nb_differents} « ≠ », {len(EXPRS)} expressions, "
      f"{nb_irred} fractions de résultat, {nb_calculs} calculs de l'outil dont {nb_lignes} lignes et {nb_nv} résultats recalculés, "
      f"{nb_dec} écritures décimales, {nb_approx} valeurs approchées, {nb_refus} refus), {len(erreurs)} erreur(s)")
for e in erreurs[:40]:
    print(" ✗", e)
sys.exit(1 if erreurs else 0)
