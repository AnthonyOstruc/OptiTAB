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


# ================================================================ contrôles propres à la notion 88
# Notion 88 « Primitives » — reprise du 25/11 (audit des types du bac).
# 12 exercices : 3 Découverte, 7 Entraînement, 1 Problème, 1 Type bac (1230 réécrit : vérifier une primitive, vrai ou faux).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 7 + ["Problème"] + ["Type bac"]
SANS_FIGURE_ENONCE = {"1221", "1222", "1223", "1224", "1228", "1226", "1227", "1229", "1225", "1230"}
SANS_FIGURE_CORRIGE = {"1222", "1228", "1226", "1227", "1229", "1225"}  # listes de calculs de primitives

import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_primitives.py")], capture_output=True, text=True, encoding="utf-8")
ok("TOUT EST JUSTE" in res.stdout, "verif_primitives.py : " + res.stdout[-600:] + res.stderr[-400:])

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
xp = sp.symbols("xp", positive=True)
d = lambda F, f, var=x: sp.simplify(sp.diff(F, var) - f) == 0
# ---------------------------------------------------------------- 1230 (type bac)
ok(d(x * sp.exp(x), (x + 1) * sp.exp(x)) and (x * sp.exp(x) + 2).subs(x, 0) == 2, "1230 Q1-Q2")
ok(d(xp * sp.log(xp) - xp, sp.log(xp), xp) and (xp * sp.log(xp) - xp + 1).subs(xp, 1) == 0, "1230 Q3")
ok(sp.diff(2 * sp.exp(2 * x), x) == 4 * sp.exp(2 * x) and d(sp.exp(2 * x) / 2, sp.exp(2 * x)), "1230 affirmation 1 (faux)")
ok(sp.simplify(sp.diff(sp.sin(x) ** 2, x) - sp.diff(-sp.cos(x) ** 2, x)) == 0 and sp.simplify(sp.sin(x) ** 2 + sp.cos(x) ** 2) == 1, "1230 affirmation 2 (vrai)")
ok(not d(sp.log(x ** 2 + 1), 1 / (x ** 2 + 1)) and d(sp.log(x ** 2 + 1), 2 * x / (x ** 2 + 1)), "1230 affirmation 4 (faux)")
reps = re.findall(r"^\d\. (Vrai|Faux) :", [b for b in EXOS.split("\n===\n") if "Id: 1230" in b][0].split("Solution:")[1], re.M)
ok(reps == ["Faux", "Vrai", "Vrai", "Faux"], f"1230 : vrai/faux {reps}")
# ---------------------------------------------------------------- cours, parties VII à XII
ok(d((x - 1) * sp.exp(x), x * sp.exp(x)) and d(sp.log(1 + sp.exp(x)), sp.exp(x) / (1 + sp.exp(x))), "cours VII")
ok(d(x ** 3 / 3 - x, x ** 2 - 1), "cours VIII")
egal(math.sqrt(20 / 4.9), 2.0, 1, "cours IX : durée de chute")
ok(d(x ** 2 + x + 3, 2 * x + 1) and (x ** 2 + x + 3).subs(x, 0) == 3, "cours XI")
ok(d(sp.exp(x ** 2) / 2, x * sp.exp(x ** 2)), "cours XII : x e^(x²)")
u = sp.Function("u")(x)
ok(d(-1 / u, sp.diff(u, x) / u ** 2) and d(2 * sp.sqrt(u), sp.diff(u, x) / sp.sqrt(u)) and d(u ** 4 / 4, sp.diff(u, x) * u ** 3), "cours XII : formes composées")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
ok(d(-1 / (6 * (3 * x + 1) ** 2), 1 / (3 * x + 1) ** 3), "1224 Q3")
ok(sp.simplify(xp / sp.sqrt(xp + 1) - (sp.sqrt(xp + 1) - 1 / sp.sqrt(xp + 1))) == 0, "1229 Q3 : décomposition")
ok(d(sp.Rational(2, 5) * xp ** 2 * sp.sqrt(xp), xp * sp.sqrt(xp), xp), "1229 Q1")
t = sp.symbols("t")
V = 500 - 400 * sp.exp(-t / 10)
ok(V.subs(t, 0) == 100 and d(V, 40 * sp.exp(-t / 10), t) and abs(float(sp.solve(sp.Eq(V, 400), t)[0]) - 10 * math.log(4)) < 1e-12, "5255 : V(0), V' et t = 10 ln 4")
egal(float(V.subs(t, 10) - V.subs(t, 5)), 95.5, 1, "5255 : volume entre 5 et 10 min")
ok(d((x ** 2 - 2 * x + 2) * sp.exp(x), x ** 2 * sp.exp(x)), "1227 Q1")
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
