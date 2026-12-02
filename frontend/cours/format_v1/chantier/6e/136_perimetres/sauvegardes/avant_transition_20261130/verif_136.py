# -*- coding: utf-8 -*-
r"""Vérification mathématique et structurelle de la notion 136 (6e : Périmètres).

    python verif_136.py

1. Toutes les chaînes de calcul des textes (cours, fiche, énoncés, corrigés, solutions)
   sont relues : chaque « = » est vérifié en rationnels exacts (sympy), chaque « ≈ »
   avec une tolérance relative de 0,1 % (écart entre 3,14 et π), chaque « < », « ≤ »…
   est vérifié ; « 3,1538… » est contrôlé comme une troncature.
2. Les valeurs écrites dans les figures et dans les textes en prose sont recalculées.
3. Structure : 10 exercices, Id, types et progression, rubriques des corrigés, images
   d'énoncé sans la réponse, aucune mention du brevet.
Code de sortie 0 seulement si tout est bon.
"""
import json
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
R = sp.Rational
PI = sp.pi
ok, ko = [0], []


def check(cond, msg):
    if cond:
        ok[0] += 1
    else:
        ko.append(msg)


def lire(nom):
    t = (ICI / nom).read_text(encoding="utf-8")
    return t


# ====================================================================== 1. chaînes de calcul
RELS = [r"\leqslant", r"\geqslant", r"\approx", r"\leq", r"\geq", r"\neq", r"\le", r"\ge", "=", "<", ">"]
REL_RE = re.compile("(" + "|".join(re.escape(r) for r in RELS) + ")")
UNITE_RE = re.compile(r"\\text\{\s*(mm|cm|dm|m|km|m²|cm²)\s*\}")


def expr(s):
    """Côté d'une chaîne -> (valeur sympy, tronqué) ou None si ce n'est pas un calcul numérique."""
    s = s.strip().strip("&").strip()
    tronque = "\\ldots" in s
    s = s.replace("\\ldots", "")
    s = s.replace("{,}", ".").replace("\\,", "").replace("\\;", "").replace("\\!", "")
    s = s.replace("\\times", "*").replace("\\div", "/").replace("\\left(", "(").replace("\\right)", ")")
    s = s.replace("\\pi", " pi ").replace("−", "-").replace("\\quad", " ")
    s = s.strip().rstrip(".,;").strip()
    if not s or not re.fullmatch(r"[0-9.+\-*/() pi]+", s) or not re.search(r"\d", s):
        return None
    s = re.sub(r"(\d+\.\d+|\d+)", lambda m: "R('%s')" % m.group(1), s)
    try:
        v = eval(s, {"R": R, "pi": PI})
    except Exception:
        return None
    return sp.nsimplify(v) if not v.has(PI) else v, tronque


def decimales(s):
    s = s.replace("{,}", ".").replace("\\ldots", "")
    m = re.search(r"\.(\d+)\s*$", s.strip())
    return len(m.group(1)) if m else 0


def verifier_chaine(chaine, ou):
    """chaine : texte LaTeX sans délimiteurs, déjà débarrassé des unités."""
    morceaux = REL_RE.split(chaine)
    cotes = morceaux[0::2]
    rels = morceaux[1::2]
    vals = [expr(c) for c in cotes]
    n = 0
    for i, rel in enumerate(rels):
        a, b = vals[i], vals[i + 1]
        if a is None or b is None:
            continue
        (va, ta), (vb, tb) = a, b
        fa, fb = float(va), float(vb)
        txt = f"{ou} : « {cotes[i].strip()} {rel} {cotes[i + 1].strip()} »"
        n += 1
        if ta or tb:
            # troncature : la valeur exacte commence par les chiffres écrits
            exact, ecrit, cote_ecrit = (fa, fb, cotes[i + 1]) if tb else (fb, fa, cotes[i])
            k = decimales(cote_ecrit)
            check(ecrit <= exact + 1e-12 and exact < ecrit + 10 ** (-k) + 1e-12, "troncature fausse " + txt)
        elif rel == "=":
            check(sp.simplify(va - vb) == 0, "égalité fausse " + txt)
        elif rel == r"\approx":
            check(abs(fa - fb) <= 1e-3 * max(abs(fa), abs(fb)) + 1e-9, "approximation fausse " + txt)
        elif rel == "<":
            check(fa < fb, "inégalité fausse " + txt)
        elif rel == ">":
            check(fa > fb, "inégalité fausse " + txt)
        elif rel in (r"\leqslant", r"\leq", r"\le"):
            check(fa <= fb, "inégalité fausse " + txt)
        elif rel in (r"\geqslant", r"\geq", r"\ge"):
            check(fa >= fb, "inégalité fausse " + txt)
        elif rel == r"\neq":
            check(fa != fb, "différence fausse " + txt)
    return n


def formules(texte):
    """Formules du texte : blocs $$…$$ puis $…$ en ligne."""
    out = []
    for m in re.finditer(r"\$\$(.+?)\$\$", texte, re.S):
        out.append(m.group(1))
    reste = re.sub(r"\$\$(.+?)\$\$", " ", texte, flags=re.S)
    for m in re.finditer(r"\$(.+?)\$", reste, re.S):
        out.append(m.group(1))
    return out


def chaines(formule):
    f = formule.replace("\\begin{aligned}", "").replace("\\end{aligned}", "")
    f = f.replace("\\qquad", "  ").replace("\\text{ou}", " ; ")
    unites = set(UNITE_RE.findall(f))
    if len(unites) > 1:
        return []          # ex. 1 m = 100 cm : changement d'unité, contrôlé à part
    f = UNITE_RE.sub("", f)
    res = []
    for ligne in re.split(r"\\\\", f):
        l = ligne.strip()
        if not l:
            continue
        l2 = l.lstrip("&").strip()
        if res and REL_RE.match(l2.replace("&", "")):
            res[-1] += " " + l.replace("&", "")
        else:
            res.append(l.replace("&", ""))
    out = []
    for c in res:
        out += [x for x in re.split(r"\\quad;\\quad|;", c) if x.strip()]
    return out


fichiers = ["cours_144.txt", "fiche_225.txt", "exercices.txt"]
n_chaines = 0
for nom in fichiers:
    t = lire(nom)
    for k, fo in enumerate(formules(t)):
        for c in chaines(fo):
            n_chaines += verifier_chaine(c, nom)
check(n_chaines >= 150, f"trop peu de relations vérifiées automatiquement ({n_chaines})")

# ====================================================================== 2. valeurs explicites
p = R("3.14")


def eq(a, b, msg):
    check(sp.simplify(sp.nsimplify(a) - sp.nsimplify(b)) == 0, f"{msg} : {a} ≠ {b}")


def proche(a, b, msg, tol=1e-9):
    check(abs(float(a) - float(b)) <= tol, f"{msg} : {float(a)} ≠ {float(b)}")


def arrondi(x, k):
    return sp.Float(sp.floor(sp.N(x, 30) * 10 ** k + R(1, 2)) / 10 ** k, 30)


# --- cours
eq(4 * R("3.5"), 14, "cours carré 3,5")
eq(2 * (12 + R("7.5")), 39, "cours rectangle 12 × 7,5")
eq(R(30, 4), R("7.5"), "cours côté du carré de périmètre 30")
eq(R(50, 2) - 16, 9, "cours largeur")
eq(R("31.5") / 10, R("3.15"), "cours couvercle")
eq(R("94.2") / 30, R("3.14"), "cours tambour")
eq(p * 5, R("15.7"), "cours rayon 2,5")
proche(arrondi(PI * 12, 1), R("37.7"), "cours D = 12 m arrondi")
proche(sp.floor(PI * 12 * 1000) / 1000, R("37.699"), "cours π × 12 affiché")
eq(p * 6 / 2, R("9.42"), "cours demi-cercle 6")
eq(p * 6 / 2 + 6, R("15.42"), "cours demi-disque 6")
eq(2 * p * 3 / 4, R("4.71"), "cours quart de cercle 3")
eq(2 * p * 3 / 4 + 6, R("10.71"), "cours quart de disque 3")
eq(p * R("1.2") / 2, R("1.884"), "cours fenêtre demi-cercle")
eq(R("1.5") + R("1.2") + R("1.5") + R("1.884"), R("6.084"), "cours fenêtre")
eq(2 * p * 3, R("18.84"), "cours bassin")
check(37 * R("0.5") < 2 * p * 3 <= 38 * R("0.5"), "cours bassin : 38 dalles est le premier nombre suffisant")
check(37 * R("0.5") < 2 * PI * 3 <= 38 * R("0.5"), "cours bassin : 38 dalles aussi avec π")
eq(10 * R("0.5"), 5, "cours 10 dalles = 5 m")
# fiche
eq(R(26, 2) - R("8.5"), R("4.5"), "fiche largeur")
eq(p * 8, R("25.12"), "fiche rayon 4")
check(abs(float(PI) - 3.14) < 0.005, "3,14 est l'arrondi de π au centième")

# --- 3761
eq(4 * 7, 28, "3761 carré"); eq(2 * (9 + 4), 26, "3761 rectangle"); eq(9 * 4, 36, "3761 aire")
eq(28 - 26, 2, "3761 écart")
# --- 3762
mesures = [(R("2.6"), R("8.2"), R("3.15")), (R("7.5"), R("23.6"), R("3.15")), (24, R("75.4"), R("3.14"))]
for D, P_, q in mesures:
    proche(arrondi(P_ / D, 2), q, f"3762 arrondi de {P_}/{D}")
    check(abs(float(P_ - PI * D)) < 0.06, f"3762 mesure {P_} plausible pour D = {D} (π × D = {float(PI * D):.3f})")
eq(2 * R("75.4"), R("150.8"), "3762 plat"); eq(3 * 24, 72, "3762 trois diamètres")
eq(R("75.4") - 72, R("3.4"), "3762 reste")
check(abs(float(PI * 48) - 150.8) < 0.01, "3762 plat cohérent avec π × 48")
# --- 3765
eq(2 * 3, 6, "3765 diamètre C1"); eq(R(7, 2), R("3.5"), "3765 rayon C2")
eq(p * 6, R("18.84"), "3765 P1"); proche(arrondi(PI * 7, 1), 22, "3765 P2 arrondi au dixième")
proche(sp.floor(PI * 7 * 1000) / 1000, R("21.991"), "3765 π × 7 affiché")
eq(p * 3, R("9.42"), "3765 erreur de Mia"); eq(2 * R("9.42"), R("18.84"), "3765 Mia moitié")
eq(p * 12, R("37.68"), "3765 C3"); eq(2 * R("18.84"), R("37.68"), "3765 C3 proportionnalité")
# --- 3763
eq(R(34, 4), R("8.5"), "3763 Q1"); eq(R(46, 2) - 14, 9, "3763 Q2"); eq(2 * (14 + 9), 46, "3763 Q2 vérif")
eq(R(100, 2) - 18, 32, "3763 Q3"); eq(2 * (32 + 18), 100, "3763 Q3 vérif")
eq(2 * (11 + 5), 32, "3763 Q4"); eq(R(32, 4), 8, "3763 Q4 côté")
# --- nouveau-9
eq(p * 10 / 2, R("15.7"), "n1 demi-cercle"); eq(R("15.7") + 10, R("25.7"), "n1 demi-disque")
eq(2 * p * 4 / 4, R("6.28"), "n1 quart"); eq(R("6.28") + 8, R("14.28"), "n1 quart de disque")
eq(p * 10, R("31.4"), "n1 erreur de Tom (31,4 ÷ 2)")
# --- 3764
eq(3 * 4 + p * 4 / 2, R("18.28"), "3764 fig 1")
eq(2 * 10 + p * 6, R("38.84"), "3764 fig 2")
eq(8 + 5 + 5 + (8 - 4) + p * 4 / 2, R("28.28"), "3764 fig 3")
eq(R("28.28") - 2 * (8 + 5), R("2.28"), "3764 écart"); eq(p * 4 / 2 - 4, R("2.28"), "3764 écart arc − segment")
check(8 * 5 - PI * 2 ** 2 / 2 < 8 * 5, "3764 la surface diminue")
# --- 3766
arc = p * 20 / 2
eq(arc, R("31.4"), "3766 demi-cercle")
pose = 30 + 30 + 20 + arc - 4
eq(pose, R("107.4"), "3766 grillage")
check(4 * 25 < pose <= 5 * 25, "3766 5 rouleaux")
eq(5 * 25 - pose, R("17.6"), "3766 reste"); eq(5 * R("39.90"), R("199.5"), "3766 prix")
pose_pi = 80 + PI * 10 - 4
check(4 * 25 < pose_pi <= 5 * 25, "3766 5 rouleaux avec π")
proche(arrondi(pose_pi, 2), R("107.42"), "3766 longueur avec π"); proche(arrondi(PI * 10, 3), R("31.416"), "3766 π × 10")
# --- 3767
liste = [(a, 10 - a) for a in range(1, 10) if a <= 10 - a]
check(liste == [(1, 9), (2, 8), (3, 7), (4, 6), (5, 5)], "3767 liste des rectangles")
check([a * b for a, b in liste] == [9, 16, 21, 24, 25], "3767 aires")
check(all(2 * (a + b) == 20 for a, b in liste), "3767 périmètres")
# --- nouveau-10
tour = p * 70
eq(tour, R("219.8"), "n2 un tour"); eq(100 * tour / 100, R("219.8"), "n2 100 tours en m")
eq(700 * tour / 100, R("1538.6"), "n2 700 tours"); check(700 * tour / 100 > 1500, "n2 Sarah arrivée")
check(700 * PI * 70 / 100 > 1500, "n2 Sarah arrivée aussi avec π")
eq(p * 35, R("109.9"), "n2 tricycle"); eq(200 * p * 35, 100 * tour, "n2 200 tours = même distance")
# --- 3760
tourA = 170 + p * 73
tourB = 170 + p * R("73.6")
eq(p * 73, R("229.22"), "3760 A"); eq(tourA, R("399.22"), "3760 tour A"); check(tourA < 400, "3760 A non homologuée")
check(170 + PI * 73 < 400, "3760 A non homologuée aussi avec π")
eq(p * R("73.6"), R("231.104"), "3760 B"); eq(tourB, R("401.104"), "3760 tour B")
check(400 <= tourB <= R("402.3"), "3760 B homologuée"); check(400 <= 170 + PI * R("73.6") <= R("402.3"), "3760 B homologuée avec π")
proche(arrondi(170 + PI * R("73.6"), 2), R("401.22"), "3760 tour B avec π")
eq(2 * (85 + R("73.6")), R("317.2"), "3760 pelouse"); eq(2 * R("73.6"), R("147.2"), "3760 deux largeurs")
check(2 * R("73.6") < p * R("73.6"), "3760 2D < πD")
check(401 < tourB <= 402, "3760 402 éléments de bordure")

# ====================================================================== 3. figures (valeurs écrites)
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402
code = "\n".join(FIG.FIGURES.values())
for val in ["28", "26", "75{,}4", "3{,}4", "18{,}84", "22{,}0", "8{,}5", "15{,}7", "25{,}7", "6{,}28", "14{,}28",
            "18{,}28", "38{,}84", "28{,}28", "31{,}4", "107{,}4", "219{,}8", "401{,}1", "9{,}42", "15{,}42",
            "4{,}71", "10{,}71", "1{,}884"]:
    check(("$%s$" % val) in code or (" %s " % val) in code or ("%s$" % val) in code, f"figure : valeur {val} absente")
for nom, fig in FIG.FIGURES.items():
    if nom.endswith("_enonce"):
        for interdit in ["28 cm", "26$ cm", "18{,}84", "22{,}0", "8{,}5$ cm", "9$ m", "15{,}7", "6{,}28", "107{,}4",
                         "219{,}8", "401", "399", "otGreenDark"]:
            check(interdit not in fig, f"figure d'énoncé {nom} : contient « {interdit} » (réponse ou vert)")
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))

# ====================================================================== 4. structure des exercices
ex = lire("exercices.txt")
blocs = [b.strip() for b in re.split(r"^===[ \t]*$", ex, flags=re.M) if b.strip()]
check(len(blocs) == 10, f"{len(blocs)} exercices au lieu de 10")
ids, types = [], []
for b in blocs:
    titre = b.splitlines()[0].replace("===", "").strip()
    eid = re.search(r"^Id:\s*(\S+)", b, re.M).group(1)
    ids.append(eid)
    types.append(titre.split(" - ")[0])
    check(titre.count(" - ") == 1 and " - Périmètres - " not in titre, f"titre « {titre} » : « Type - Sujet » sans le nom du chapitre")
    en = b[b.index("Énoncé:"):b.index("Étapes:")]
    et = b[b.index("Étapes:"):b.index("Solution:")]
    so = b[b.index("Solution:"):]
    nq = len(re.findall(r"^\d+\. ", en, re.M))
    nqe = len(re.findall(r"^## Question \d+", et, re.M))
    nqs = len(re.findall(r"^\d+\. ", so, re.M))
    check(nq == nqe == nqs, f"{eid} : {nq} questions, {nqe} corrigés, {nqs} solutions")
    for part in re.split(r"^## Question \d+", et, flags=re.M)[1:]:
        check("::: methode" in part and "::: etape" in part and "::: resultat" in part,
              f"{eid} : une question sans méthode / étape / résultat")
    check("::: attention" in et or "::: retenir" in et, f"{eid} : ni erreur fréquente ni « À retenir »")
    for n in re.findall(r"\[IMAGE_(\d+)\]", en):
        fic = corr["exercices"][eid][n]["fichier"]
        check("enonce" in fic, f"{eid} : l'énoncé appelle une figure de corrigé ({fic})")
    for n in re.findall(r"\[IMAGE_(\d+)\]", et):
        fic = corr["exercices"][eid][n]["fichier"]
        check("corrige" in fic, f"{eid} : le corrigé appelle une figure d'énoncé ({fic})")
    check(len(re.findall(r"^Difficulté:", b, re.M)) == 1, f"{eid} : difficulté")
check(types == ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 3 + ["Synthèse"],
      f"progression des types : {types}")
meta = json.loads((ICI / "source_en_ligne" / "meta.json").read_text(encoding="utf-8"))
en_ligne = sorted(str(e["id"]) for e in meta["exercices"])
check(sorted(i for i in ids if i.isdigit()) == en_ligne, "les 10 Id en ligne sont tous gardés")
check(not [i for i in ids if not i.isdigit()], "plus aucun exercice « nouveau-N » : les 10 sont en ligne")
tout = "".join(lire(n) for n in fichiers)
check("brevet" not in tout.lower(), "mention du brevet")
check("=== " not in lire("cours_144.txt"), "cours")
# exemples du cours différents des exercices (données clés)
cours = lire("cours_144.txt") + lire("fiche_225.txt")
for d in ["côté $7$", "$34$ cm", "rayon $3$ cm,", "diamètre $7$", "diamètre $10$", "rayon $4$ cm", "$70$ cm", "$73{,}6$"]:
    check(d not in cours, f"le cours reprend une donnée d'exercice : {d}")

print(f"verif_136 : {ok[0]} contrôles réussis, {len(ko)} échec(s) ; {n_chaines} relations lues dans les textes")
for m in ko:
    print("  ✗", m)
sys.exit(1 if ko else 0)
