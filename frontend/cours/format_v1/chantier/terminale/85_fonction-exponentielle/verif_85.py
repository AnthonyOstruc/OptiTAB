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


# ================================================================ contrôles propres à la notion 85
# Notion 85 « Fonction exponentielle : rappels et compléments » — reprise du 25/11 (audit des types du bac).
# 13 exercices : 3 Découverte, 3 Entraînement, 6 Problème, 1 Type bac (1216 réécrit : lecture graphique, convexité, TVI).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 6 + ["Type bac"]
SANS_FIGURE_ENONCE = {"1210", "1209", "1208", "1212", "1217", "1218", "1213", "1211", "1220", "1214", "1219", "1215"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_fonction_exponentielle.py")], capture_output=True, text=True, encoding="utf-8")
ok("TOUT EST JUSTE" in res.stdout, "verif_fonction_exponentielle.py : " + res.stdout[-600:] + res.stderr[-400:])

spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bloc_ex(cle):
    for b_ in EXOS.split("\n===\n"):
        if re.search(rf"^Id: {re.escape(cle)}$", b_, re.M):
            return b_
    raise AssertionError(f"exercice {cle} introuvable")


def dans(cle, *morceaux):
    for m_ in morceaux:
        ok(m_ in bloc_ex(cle), f"{cle} : texte attendu absent : {m_}")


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
et1216 = bloc_ex("1216").split("Étapes:")[1].split("Solution:")[0]
for q in (1, 6, 7):
    ok("[IMAGE_" in re.split(r"^## Question \d+ : ", et1216, flags=re.M)[q], f"1216 Q{q} : schéma attendu")
ok("otGreen" not in FM.FIGURES["tb85_enonce"].replace("otGreen, line width=1.1pt, domain=-1:3.2] {2-x}", "").replace("text=otGreenDark,inner sep=1.5pt] at (axis cs:3.2,-0.3) {$T$}", ""), "énoncé 1216 : aucune réponse dessinée")

x = sp.symbols("x", real=True)
# ---------------------------------------------------------------- 1216 : f(x) = (x + 2) e^(-x)
f = (x + 2) * sp.exp(-x)
ok(f.subs(x, 0) == 2 and sp.diff(f, x).subs(x, 0) == -1, "f(0) = 2 et f'(0) = -1")
ok(2 - 2 == 0 and (0 - 2) / (2 - 0) == -1, "T passe par A(0 ; 2) et B(2 ; 0), pente -1")
ok(sp.limit(f, x, -sp.oo) == -sp.oo and sp.limit(f, x, sp.oo) == 0, "limites de f")
ok(sp.simplify(sp.diff(f, x) + (x + 1) * sp.exp(-x)) == 0, "f'(x) = -(x + 1)e^(-x)")
ok(sp.simplify(sp.diff(f, x, 2) - x * sp.exp(-x)) == 0, "f''(x) = x e^(-x)")
ok(sp.simplify(f.subs(x, -1) - sp.E) == 0, "maximum f(-1) = e")
g = lambda v: (v + 2) * math.exp(-v)
for v in [k / 10 for k in range(-20, 60)]:
    if v != 0:
        ok((g(v) - (2 - v) > 0) == (v > 0), f"position par rapport à T en {v}")
ok(g(-1.9) < 1 < g(-1.8) and g(1.1) > 1 > g(1.2), "encadrements de alpha et beta")
egal(g(1.1), 1.032, 3, "f(1,1)")
egal(g(1.2), 0.964, 3, "f(1,2)")
ok(abs(g(FM._ALPHA) - 1) < 1e-9 and abs(g(FM._BETA) - 1) < 1e-9, "figure : alpha et beta")
ok(abs(FM.F_TB(0) - 2) < 1e-12, "figure : A")
dans("1216", "=== Type bac - Lecture graphique, convexité et équation f(x) = 1", "$f(1{,}1) \\approx 1{,}032 \\gt 1$")

# ---------------------------------------------------------------- cours, parties VI à IX
gc = (1 - x) * sp.exp(x)
ok(sp.simplify(sp.diff(gc, x) + x * sp.exp(x)) == 0 and sp.simplify(sp.diff(gc, x, 2) + (x + 1) * sp.exp(x)) == 0, "cours : g' et g''")
ok(sp.simplify(gc.subs(x, -1) - 2 / sp.E) == 0 and sp.diff(gc, x).subs(x, -1) == sp.exp(-1), "cours : tangente d’inflexion")
X = sp.symbols("X")
ok(set(sp.solve(X ** 2 - 5 * X + 4, X)) == {1, 4} and sp.expand((sp.exp(x) - 1) * (sp.exp(x) - 4)) == sp.exp(2 * x) - 5 * sp.exp(x) + 4, "cours : X² - 5X + 4")
h = lambda v: math.exp(2 * v) - 5 * math.exp(v) + 4
ok(all((h(k / 100) < 0) == (0 < k / 100 < math.log(4)) for k in range(-300, 300) if abs(k / 100) > 1e-9 and abs(k / 100 - math.log(4)) > 1e-3), "cours : inéquation ]0 ; ln 4[")
egal(10 * math.log(4), 13.9, 1, "10 ln 4")
env = {}
exec([c for c in re.findall(r"```python\n(.*?)```", COURS, re.S) if "def seuil" in c][0], env)
ok(env["seuil"]() == 14 and 500 * math.exp(1.3) <= 2000 < 500 * math.exp(1.4), "cours : seuil = 14")
k = sp.symbols("k", positive=True)
fk = x * sp.exp(-k * x)
ok(sp.simplify(sp.diff(fk, x) - (1 - k * x) * sp.exp(-k * x)) == 0 and sp.simplify(fk.subs(x, 1 / k) - 1 / (k * sp.E)) == 0, "cours : famille f_k")
ok(sp.diff(sp.exp(-x ** 2), x, 2).subs(x, 0) == -2, "cours : e^(-x²) concave en 0")
ok(all(math.exp(v / 10) >= v / 10 + 1 and math.exp(v / 10) > v / 10 for v in range(-100, 100)), "cours : e^x >= x + 1 > x")
# ---------------------------------------------------------------- erreurs fréquentes chiffrées
ok(abs(1000 * math.e - 2718) < 1 and abs(50 * math.log(10) - 115.1) < 0.05, "1219 : N(50) et 50 ln 10")
ok(sp.simplify(sp.exp(1 - 2) - 1 / sp.E) == 0 and sp.simplify((x ** 2 * sp.exp(-x)).subs(x, 2) - 4 / sp.E ** 2) == 0, "1214 et 1215 : valeurs")
ok(set(sp.solve(X ** 2 - 3 * X + 2, X)) == {1, 2}, "1211 : X = 1 ou X = 2")
ok("=== Entraînement - Équations avec exponentielle et logarithme" in EXOS and "Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")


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
