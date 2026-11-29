# -*- coding: utf-8 -*-
"""Début commun des scripts verif_<id>.py (assemblés par creer_verif.py).

Charge le cours, la fiche et les exercices du dossier de la notion, et fournit :
  ok(condition, message)          contrôle (arrêt au premier échec, avec le message)
  r(x, d)                         arrondi « demi vers le haut » à d décimales
  egal(x, attendu, d, message)    x arrondi à d décimales doit valoir attendu
  sci(x, mantisse, ch, message)   x en écriture scientifique : mantisse à ch chiffres significatifs
  bilan("2 H2 + O2 -> 2 H2O")     équation chimique équilibrée (éléments et charges)
Le milieu (propre à la notion) recalcule TOUTES les valeurs du texte ; la fin (verif_pied.py)
contrôle la structure et la largeur des formules, puis affiche « TOUT EST JUSTE : n contrôles. »
"""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = next(ICI.glob("cours_*.txt")).read_text(encoding="utf-8")
FICHE = next(ICI.glob("fiche_*.txt")).read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
TITRE = re.search(r"^Titre: (.+)$", COURS, re.M).group(1).strip()
OK = [0]


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} -> {r(x, d)} ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    ex = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** ex, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{ex}")


# ---------------------------------------------------------------- équations chimiques (mhchem)
def espece(t):
    """'Cr2O7^2-' -> (Counter des atomes, charge)."""
    if t == "e-":
        return Counter(), -1
    if "^" in t:
        corps, c = t.split("^")
        q = int(c[:-1] or 1) * (1 if c[-1] == "+" else -1)
    elif t[-1] in "+-":
        corps, q = t[:-1], (1 if t[-1] == "+" else -1)
    else:
        corps, q = t, 0
    at = re.findall(r"([A-Z][a-z]?)(\d*)", corps)
    ok("".join(a + n for a, n in at) == corps, f"formule illisible : {t}")
    cpt = Counter()
    for a, n in at:
        cpt[a] += int(n or 1)
    return cpt, q


def membre(s):
    cpt, q = Counter(), 0
    for terme in s.split(" + "):
        terme = terme.strip()
        m = re.fullmatch(r"(\d+)\s+(\S+)", terme)
        k, sp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        c, qq = espece(sp)
        for a in c:
            cpt[a] += k * c[a]
        q += k * qq
    return cpt, q


def bilan(eq):
    g, d = re.split(r" -> | = ", eq)
    return membre(g) == membre(d)


def lance(code):
    """Exécute un programme Python du texte et renvoie ce qu'il affiche."""
    with contextlib.redirect_stdout(io.StringIO()) as s_:
        exec(code, {})
    return s_.getvalue().strip()


BLOCS_PYTHON = re.findall(r"```python\n(.*?)```", TOUT, re.S)


# ================================================================ contrôles propres à la notion 84
# Notion 84 « Fonctions sinus et cosinus » — reprise du 25/11 (audit des types du bac).
# 10 exercices : 1 Découverte, 4 Entraînement, 4 Problème, 1 Type bac (1201, étude complète de fonction).
TYPES_ATTENDUS = ["Découverte"] + ["Entraînement"] * 4 + ["Problème"] * 4 + ["Type bac"]
# Consigne du 25/11 : figure dans l'énoncé seulement là où elle sert (cercle, courbe, figure géométrique).
SANS_FIGURE_ENONCE = {"1199", "1200", "1203", "1205", "1206", "1201"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_trigo.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.stdout.strip().endswith("TOUT EST JUSTE"), "verif_trigo.py : " + res.stdout[-600:] + res.stderr[-400:])

spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bloc_ex(cle):
    for b_ in EXOS.split("\n===\n"):
        if re.search(rf"^Id: {re.escape(cle)}$", b_, re.M):
            return b_
    raise AssertionError(f"exercice {cle} introuvable")


corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b_ in EXOS.split("\n===\n"):
    if "Id: " not in b_:
        continue
    cle = re.search(r"^Id: (\S+)$", b_, re.M).group(1)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b_)})
    ok(sorted(int(p) for p in corr["exercices"].get(cle, {})) == nums, f"{cle} : images du texte {nums} ≠ correspondance")
    for p, v in corr["exercices"].get(cle, {}).items():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{cle} : image absente {v['fichier']}")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    cles = sorted(int(p) for v in corr[genre].values() for p in v)
    ok(cles == nums, f"{genre} : images {nums} / correspondance {cles}")
# chaque question qui demande une lecture sur le cercle ou une symétrie a son schéma
for cle, q in (("1198", 1), ("1198", 2), ("1198", 3), ("1198", 4), ("1198", 5), ("1201", 2), ("1201", 6), ("1202", 1), ("1204", 1), ("1204", 2), ("1206", 1)):
    et = bloc_ex(cle).split("Étapes:")[1].split("Solution:")[0]
    sec = re.split(r"^## Question \d+ : ", et, flags=re.M)[q]
    ok("[IMAGE_" in sec, f"{cle} Q{q} : schéma attendu dans le corrigé")

x, a, b, T = sp.symbols("x a b T", real=True)
# ---------------------------------------------------------------- cours, parties VI à X
for aa in (2, 3, sp.Rational(1, 2), -3):
    TT = 2 * sp.pi / abs(aa)
    ok(sp.simplify(sp.sin(aa * (x + TT) + 1) - sp.sin(aa * x + 1)) == 0, f"période de sin({aa}x + 1)")
ok(2 * sp.pi / sp.Rational(1, 2) == 4 * sp.pi, "période 4 pi")
ok(sp.diff(x - sp.sin(x), x) == 1 - sp.cos(x) and sp.diff(sp.cos(x) - 1 + x ** 2 / 2, x) == x - sp.sin(x), "dérivées des fonctions différences")
ok(all(math.sin(v) <= v and math.cos(v) >= 1 - v * v / 2 for v in [k / 50 for k in range(0, 600)]), "sin x <= x et cos x >= 1 - x²/2")
Xs = sp.symbols("X")
ok(set(sp.solve(2 * Xs ** 2 - Xs - 1, Xs)) == {1, sp.Rational(-1, 2)} and (-1) ** 2 - 4 * 2 * (-1) == 9, "2X² - X - 1 = 0")
def zeros(fn, n=200000):
    """Zéros de fn sur [0 ; 2pi[ : changements de signe ou minima de |fn| proches de 0 (racines doubles)."""
    pas = 2 * math.pi / n
    vals = [fn(k * pas) for k in range(n + 1)]
    z = []
    for k in range(n):
        if vals[k] == 0 or vals[k] * vals[k + 1] < 0 or (abs(vals[k]) < 1e-8 and abs(vals[k]) <= abs(vals[k - 1]) and abs(vals[k]) <= abs(vals[k + 1])):
            r = k * pas
            if not z or r - z[-1] > 1e-3:
                z.append(r)
    return z
z = zeros(lambda v: 2 * math.cos(v) ** 2 - math.cos(v) - 1)
ok(len(z) == 3 and all(abs(u - w) < 1e-3 for u, w in zip(z, [0, 2 * math.pi / 3, 4 * math.pi / 3])), f"2cos²x - cos x - 1 = 0 : {z}")
z = zeros(lambda v: math.sin(v) + math.sqrt(3) / 2)
ok(len(z) == 2 and all(abs(u - w) < 1e-3 for u, w in zip(z, [4 * math.pi / 3, 5 * math.pi / 3])), f"sin x = -racine(3)/2 : {z}")
ok(all((math.sin(k / 1000) > 0.5) == (math.pi / 6 < k / 1000 < 5 * math.pi / 6) for k in range(6284) if abs(k / 1000 - math.pi / 6) > 1e-3 and abs(k / 1000 - 5 * math.pi / 6) > 1e-3), "sin x > 1/2")
for t in (0.3, 1.1, 2.5, -0.7):
    ok(abs(math.cos(math.pi - t) + math.cos(t)) < 1e-12 and abs(math.sin(math.pi - t) - math.sin(t)) < 1e-12, "angles associés pi - x")
    ok(abs(math.cos(math.pi + t) + math.cos(t)) < 1e-12 and abs(math.sin(math.pi + t) + math.sin(t)) < 1e-12, "angles associés pi + x")
    ok(abs(math.cos(math.pi / 2 - t) - math.sin(t)) < 1e-12 and abs(math.sin(math.pi / 2 - t) - math.cos(t)) < 1e-12, "angles associés pi/2 - x")
ok(sp.cos(5 * sp.pi / 6) == -sp.sqrt(3) / 2 and sp.sin(5 * sp.pi / 6) == sp.Rational(1, 2), "cos et sin de 5pi/6")
ok(sp.integrate(sp.sin(x), (x, 0, sp.pi)) == 2 and sp.integrate(sp.sin(x), (x, 0, 2 * sp.pi)) == 0, "intégrales de sin")
ok(sp.simplify(sp.diff(sp.sin(a * x + b) / a, x) - sp.cos(a * x + b)) == 0, "primitive de cos(ax + b)")
n = sp.symbols("n", positive=True)
ok(sp.limit(n * sp.sin(1 / n), n, sp.oo) == 1 and sp.limit(sp.cos(1 / n), n, sp.oo) == 1, "limites des suites")
ok([int(sp.sin(k * sp.pi / 2)) for k in range(8)] == [0, 1, 0, -1, 0, 1, 0, -1], "sin(n pi / 2) périodique de période 4")

# ---------------------------------------------------------------- erreurs fréquentes chiffrées et figures ajoutées
ok(sp.Rational(13, 3) - sp.Rational(1, 3) == 4, "13pi/3 = pi/3 + 4pi")
ok(sp.simplify((1 + sp.cos(sp.pi / 3)) * sp.sin(sp.pi / 3) - 3 * sp.sqrt(3) / 4) == 0, "aire maximale 3 racine(3)/4")
ok(abs(math.pi - 1 - 2.14) < 5e-3 and abs(-math.pi - 1 + 4.14) < 5e-3, "h(pi) et h(-pi)")
ok(math.cos(math.pi / 2 ** 0) == -1, "u_0 = -1")
f1201 = lambda t: math.cos(t) ** 2 + math.sin(t)
ok(abs(f1201(FM._X0) - f1201(math.pi - FM._X0)) < 1e-12 and abs(FM._FX0 - f1201(FM._X0)) < 1e-12, "figure symétrie 1201")
ok(abs(max(f1201(k / 1000) for k in range(6284)) - 1.25) < 1e-5 and abs(min(f1201(k / 1000) for k in range(6284)) + 1) < 1e-5, "extremums 5/4 et -1")
ok(all(abs(FM._ANG[k] - math.pi / 2 ** k) < 1e-15 for k in range(5)), "figure 1206")
ok("=== Type bac - Étude d’une fonction trigonométrique" in EXOS and "Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")


# ================================================================ fin commune (outils/chaine/verif_pied.py)
# Nombre et types d'exercices attendus : à adapter en tête du milieu si besoin, par exemple
#   TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2   (5e → CP, 10 exercices)
try:
    TYPES_ATTENDUS
except NameError:
    TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
n_exos = len(TYPES_ATTENDUS)
ok(len(titres) == n_exos and len(set(titres)) == n_exos, f"{n_exos} titres uniques attendus, {len(titres)} trouvés")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == TYPES_ATTENDUS, f"types : {types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == n_exos, "un Id par exercice")
ok(f"Titre: Résumé : {TITRE}" in FICHE, "titre de la fiche = « Résumé : » + titre du cours")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi à la fiche à la fin du cours")
ok("SWEELCO" not in TOUT.upper(), "jamais le nom SWEELCO")
ok("Erreur fréquente\nErreur fréquente" not in EXOS and "::: attention\nErreur fréquente :" not in EXOS,
   "format des erreurs fréquentes : « ::: attention Erreur fréquente »")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\S+)", bloc).group(1)
    enonce = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    etapes = bloc.split("Étapes:")[1].split("Solution:")[0]
    sol = bloc.split("Solution:")[1]
    ok(("[IMAGE_" in enonce) != (ident in SANS_FIGURE_ENONCE), f"{ident} : figure de l'énoncé (liste SANS_FIGURE_ENONCE)")
    ok("[IMAGE_" in etapes, f"{ident} : corrigé sans schéma")
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    sections = re.split(r"^## Question \d+ : ", etapes, flags=re.M)[1:]
    ok(nq == len(sections) == len(re.findall(r"^\d+\. ", sol, re.M)), f"{ident} : {nq} questions, corrigé et solution alignés")
    for k, sec in enumerate(sections, 1):
        ok(sec.count("::: methode") >= 1 and sec.count("::: etape") >= 1 and sec.count("::: resultat") == 1,
           f"{ident} Q{k} incomplète (méthode, étape, résultat)")
        ok(sec.index("::: methode") < sec.index("::: etape") < sec.index("::: resultat"), f"{ident} Q{k} ordre")
        ok("::: attention Erreur fréquente" in sec, f"{ident} Q{k} sans erreur fréquente")
    ok("::: retenir" in etapes, f"{ident} : pas de « retenir » à la fin des étapes")
for t_ in (COURS, FICHE, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large pour le téléphone : {ligne}")


# ---------------------------------------------------------------- largeur des formules et du code (téléphone)
def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|rightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi|varepsilon|ell)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp|sum)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


larges = []
for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            if visible(ligne) > 30:
                larges.append(f"{nom} ({visible(ligne)}) : {ligne.strip()[:110]}")
            OK[0] += 1
    sans = re.sub(r"```.*?```", "", re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S), flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        if visible(m.group(1)) > 28:
            larges.append(f"{nom} en ligne ({visible(m.group(1))}) : {m.group(1)[:110]}")
        OK[0] += 1
ok(not larges, "formules trop larges pour le téléphone :\n" + "\n".join(larges))
for code in BLOCS_PYTHON:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne de code trop longue (> 36) : {ligne!r}")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
