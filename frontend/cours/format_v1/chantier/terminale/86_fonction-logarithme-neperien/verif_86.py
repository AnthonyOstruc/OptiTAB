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


# ================================================================ contrôles propres à la notion 86
# Notion 86 « Fonction logarithme népérien » — reprise du 25/11 (audit des types du bac).
# 10 exercices : 2 Découverte, 4 Entraînement, 3 Problème, 1 Type bac (1252 + partie B : suite u_(n+1) = ln u_n + 2).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"]
SANS_FIGURE_ENONCE = {"1244", "1243", "1245", "1247", "1248", "1249", "1250", "1246", "1251"}
SANS_FIGURE_CORRIGE = {"1243"}  # simplifications algébriques : aucun schéma n'aide

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_logarithme.py")], capture_output=True, text=True, encoding="utf-8")
ok("\n0 échec(s)" in res.stdout, "verif_logarithme.py : " + res.stdout[-600:] + res.stderr[-400:])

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
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
ok("otGreenDark" not in FM.FIGURES["ex1252_enonce_g"], "énoncé 1252 : rien de construit")

x = sp.symbols("x", positive=True)
# ---------------------------------------------------------------- 1252, partie B
g = lambda v: math.log(v) + 2
f = lambda v: math.log(v) - v + 2
beta = FM.BETA_86
ok(abs(f(beta)) < 1e-12 and abs(g(beta) - beta) < 1e-12 and 3.1 < beta < 3.2, "beta : f(beta) = 0, g(beta) = beta")
alpha = 0.1585943395630393
ok(abs(f(alpha)) < 1e-12 and alpha < 1, "alpha < 1")
u = [1.0]
for _ in range(40):
    u.append(g(u[-1]))
ok(u[1] == 2 and all(1 <= u[i] <= u[i + 1] <= beta for i in range(40)) and abs(u[-1] - beta) < 1e-12, "1 <= u_n <= u_(n+1) <= beta, limite beta")
for i, (val, ec) in {6: (3.14102, 0.00353), 7: (3.14455, 0.00112), 8: (3.14567, 0.00036)}.items():
    egal(u[i], val, 5, f"u_{i}")
    egal(u[i + 1] - u[i], ec, 5, f"u_{i + 1} - u_{i}")
env = {}
exec([c for c in re.findall(r"```python\n(.*?)```", bloc_ex("1252"), re.S) if "while log(u) + 2 - u >= e" in c][0], env)
n_, u_ = env["approx"](0.001)
ok(n_ == 8 and round(u_, 3) == 3.146, f"approx(0.001) = {n_}, {u_}")
ok(all(abs(FM._U[k] - u[k]) < 1e-12 for k in range(7)), "figure escalier")
ok(sp.diff(sp.log(x) - x + 2, x) == 1 / x - 1 and sp.log(1) - 1 + 2 == 1, "1252 partie A")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
ok(sp.log(sp.sqrt(sp.E)) == sp.Rational(1, 2) and sp.log(sp.E ** sp.Rational(1, 3)) == sp.Rational(1, 3), "1244")
ok(sp.Rational(16, 9) * sp.Rational(3, 4) == sp.Rational(4, 3) and 2 ** 3 * 5 ** 2 == 200, "1243")
ok(sp.simplify(sp.diff(sp.log(x) / x ** 2, x) - (1 - 2 * sp.log(x)) / x ** 3) == 0, "1246 Q4")
ok(sorted(sp.solve(x ** 2 - 9, x)) == [3], "1247 Q4 : solution positive 3")
egal(math.log(0.05) / math.log(0.9), 28.4, 1, "seuil 0,9^n")
ok(0.9 ** 28 >= 0.05 > 0.9 ** 29, "0,9^28 et 0,9^29")
egal(0.9 ** 28, 0.0523, 4, "0,9^28")
egal(0.9 ** 29, 0.0471, 4, "0,9^29")
egal(math.log(2) / math.log(1.03), 23.4, 1, "doublement à 3 %")
envc = {}
exec([c for c in re.findall(r"```python\n(.*?)```", COURS, re.S) if "def seuil" in c][0], envc)
ok(envc["seuil"]() == 29, "cours : seuil() = 29")
# ---------------------------------------------------------------- cours
ok(sp.diff(sp.log(x), x, 2) == -1 / x ** 2, "ln'' = -1/x²")
ok(all(math.log(k / 10) <= k / 10 - 1 + 1e-15 for k in range(1, 100)), "ln x <= x - 1")
fx = sp.log(x) / x
ok(sp.simplify(sp.diff(fx, x) - (1 - sp.log(x)) / x ** 2) == 0 and sp.simplify(fx.subs(x, sp.E) - 1 / sp.E) == 0, "ln x / x : maximum 1/e en e")
fz = x - 2 * sp.log(x)
ok(sp.simplify(sp.diff(fz, x) - (x - 2) / x) == 0 and abs(float(fz.subs(x, 2)) - 0.61) < 0.005 and float(fz.subs(x, 2)) > 0, "x - 2 ln x : minimum 2 - 2 ln 2")
ok(sp.limit(sp.log(x) / x ** 3, x, sp.oo) == 0 and sp.limit(x ** 2 * sp.log(x), x, 0, "+") == 0, "croissances comparées généralisées")
ok(sp.limit(sp.log(1 + 1 / x), x, sp.oo) == 0, "ln(1 + 1/x) -> 0")
ok(math.log(1.01) <= 0.01, "ln(1,01) <= 0,01")
ok("=== Type bac - Fonction logarithme, équation et suite récurrente" in EXOS and "Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")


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
