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


# ================================================================ contrôles propres à la notion 87
# Notion 87 « Dérivation et convexité » — reprise du 25/11 (audit des types du bac).
# 13 exercices : 1 Découverte, 5 Entraînement, 5 Problème, 2 Type bac.
TYPES_ATTENDUS = ["Découverte"] + ["Entraînement"] * 5 + ["Problème"] * 5 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"1253", "1261", "1257", "1262", "1254", "1256", "1260", "1259", "1255", "1258", "5252"}
SANS_FIGURE_CORRIGE = {"1262"}  # liste de dérivées à calculer : aucun schéma n'aide

import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_derivation.py")], capture_output=True, text=True, encoding="utf-8")
ok("Tous les contrôles sont bons." in res.stdout, "verif_derivation.py : " + res.stdout[-600:] + res.stderr[-400:])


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
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")

x = sp.symbols("x", real=True)
# ---------------------------------------------------------------- 1256 question 4 et courbe en cloche
g = sp.exp(-x ** 2 + 2 * x - 1)
ok(sp.simplify(g.subs(x, 2 - x) - g) == 0 and sp.expand(-x ** 2 + 2 * x - 1 + (x - 1) ** 2) == 0, "1256 : symétrie x = 1")
r = sp.solve(sp.diff(g, x, 2), x)
ok(sorted(r, key=float) == sorted([1 - sp.sqrt(2) / 2, 1 + sp.sqrt(2) / 2], key=float), "1256 : abscisses des points d’inflexion")
ok("4. Montrer que, pour tout réel $x$, $g(2 - x) = g(x)$." in bloc_ex("1256"), "1256 : question 4 dans l’énoncé")
# ---------------------------------------------------------------- 1254 : point anguleux en -1
k = lambda t: abs(math.sqrt(t + 2) - 1)
h = 1e-6
ok(abs((k(-1 + h) - k(-1)) / h - 0.5) < 1e-3 and abs((k(-1) - k(-1 - h)) / h + 0.5) < 1e-3, "1254 : pentes ±1/2 en -1")
ok(sp.simplify(x / (x - 2) + 2 - (3 * x - 4) / (x - 2)) == 0 and sp.simplify(x / (x - 2) - 1 - 2 / (x - 2)) == 0, "1254 : f o h et g o h")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
hh = (x ** 2 + 3 * x) * (2 * x - 1)
ok(sp.expand(sp.diff(hh, x)) == 6 * x ** 2 + 10 * x - 3 and sp.solve(sp.diff(hh, x, 2), x) == [sp.Rational(-5, 6)], "1257 : h' et inflexion")
ok(sp.limit((x ** 2 + 2) / (x - 3), x, 3, "-") == -sp.oo and sp.limit((x ** 2 + 2) / (x - 3), x, 3, "+") == sp.oo, "1257 : limites en 3")
f55 = x ** 3 - 6 * x ** 2 + 9 * x + 1
ok(f55.subs(x, 1) == 5 and f55.subs(x, 3) == 1 and sp.solve(sp.diff(f55, x, 2), x) == [2], "1255 : extremums et inflexion")
f58 = (x ** 2 + 4 * x + 3) / (x ** 2 - 1)
ok(sp.simplify(f58 - (x + 3) / (x - 1)) == 0 and sp.limit(f58, x, -1) == -1, "1258 : simplification et limite en -1")
ok(sp.expand((6 * x ** 2 - 1) * (x ** 2 + 1) - 2 * x * (2 * x ** 3 - x + 1)) == 2 * x ** 4 + 7 * x ** 2 - 2 * x - 1, "1262 Q5 : numérateur")
t = sp.symbols("t")
N = 10 / (1 + 9 * sp.exp(-t / 2))
ok(N.subs(t, 0) == 1 and sp.simplify(sp.diff(N, t) - 45 * sp.exp(-t / 2) / (1 + 9 * sp.exp(-t / 2)) ** 2) == 0, "5253 : N(0) et N'")
ok(sp.diff(sp.log(x), x, 2) == -1 / x ** 2 and sp.diff(sp.log(x), x).subs(x, sp.E) == 1 / sp.E, "5252 : ln'' et pente en e")
# ---------------------------------------------------------------- cours, parties VII à X
fx = x * sp.exp(-x)
ok(sp.simplify(sp.diff(fx, x) - (1 - x) * sp.exp(-x)) == 0 and sp.simplify(sp.diff(fx, x, 2) - (x - 2) * sp.exp(-x)) == 0, "cours : f' et f'' de x e^-x")
ok(sp.simplify(fx.subs(x, 2) - 2 / sp.E ** 2) == 0 and sp.simplify(fx.subs(x, 1) - 1 / sp.E) == 0, "cours : inflexion 2/e², maximum 1/e")
ok(sp.expand(x ** 3 - (3 * x - 2) - (x - 1) ** 2 * (x + 2)) == 0, "cours : x³ - 3x + 2 = (x - 1)²(x + 2)")
ok(sp.diff(x ** 4, x, 2).subs(x, 0) == 0 and sp.diff(x ** 3, x).subs(x, 0) == 0, "cours : contre-exemples x⁴ et x³")
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")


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
    ok("[IMAGE_" in etapes or ident in globals().get("SANS_FIGURE_CORRIGE", set()), f"{ident} : corrigé sans schéma")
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
