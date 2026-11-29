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


# ================================================================ contrôles propres à la notion 82
# Notion 82 « Limites des fonctions » — reprise du 25/11 (audit des types du bac).
# 11 exercices : 2 Découverte, 7 Entraînement, 1 Problème (1192 réécrit), 1 Type bac (1197 réécrit, avec un vrai/faux).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 7 + ["Problème"] + ["Type bac"]
# Consigne du 25/11 : figure dans l'énoncé seulement là où elle sert (lecture graphique).
SANS_FIGURE_ENONCE = {"1188", "1189", "1190", "1195", "1194", "1196", "1191", "1193", "867"}

import importlib.util
import json
import math
import subprocess
import sys

import sympy as sp

res = subprocess.run([sys.executable, str(ICI / "verif_limites.py")], capture_output=True, text=True, encoding="utf-8")
ok(", 0 erreur(s)" in res.stdout and "réussis" in res.stdout, "verif_limites.py : " + res.stdout[-600:] + res.stderr[-400:])

spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bloc_ex(cle):
    for b_ in EXOS.split("\n===\n"):
        if re.search(rf"^Id: {re.escape(cle)}$", b_, re.M):
            return b_
    raise AssertionError(f"exercice {cle} introuvable")


def dans(cle, *morceaux):
    b_ = bloc_ex(cle)
    for m_ in morceaux:
        ok(m_ in b_, f"{cle} : texte attendu absent : {m_}")


def code_de(cle, marqueur):
    blocs_ = [c for c in re.findall(r"```python\n(.*?)```", bloc_ex(cle), re.S) if marqueur in c]
    ok(len(blocs_) == 1, f"{cle} : programme « {marqueur} » introuvable")
    env = {}
    exec(blocs_[0], env)
    return env


# ---------------------------------------------------------------- images et correspondance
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
    for v in corr[genre].values():
        for w in v.values():
            ok((ICI / "figures" / "images" / w["fichier"]).exists(), f"{genre} : image absente {w['fichier']}")
for nom in ("conc_enonce", "tb_enonce"):  # énoncés : aucune réponse dessinée
    ok("otGreenDark" not in FM.FIGURES[nom] and "guide" not in FM.FIGURES[nom], f"{nom} : réponse dessinée dans l'énoncé")

x, t, X = sp.symbols("x t X", real=True)

# ---------------------------------------------------------------- 1192 : C(t) = 10 t e^(-0,5 t)
C = 10 * t * sp.exp(-t / 2)
ok(sp.limit(C, t, sp.oo) == 0, "1192 : limite 0")
ok(sp.simplify(C.subs(t, 2 * X) - 20 * X * sp.exp(-X)) == 0, "1192 : C(t) = 20 X e^(-X)")
ok(sp.limit(X * sp.exp(-X), X, sp.oo) == 0, "1192 : X e^(-X) -> 0")
dC = sp.diff(C, t)
ok(sp.simplify(dC - 5 * (2 - t) * sp.exp(-t / 2)) == 0 and sp.solve(dC, t) == [2], "1192 : maximum en t = 2 (C décroissante après 2)")
Cf = lambda s: 10 * s * math.exp(-0.5 * s)
ok(Cf(0) == 0, "C(0)")
egal(Cf(2), 7.36, 2, "C(2)")
egal(20 * math.exp(-1), 7.36, 2, "20 e^-1")
for s_, v_ in ((13, 0.195), (14, 0.128), (15, 0.083)):
    egal(Cf(s_), v_, 3, f"C({s_})")
ok(Cf(2) > 0.1 and next(s for s in range(2, 60) if Cf(s) < 0.1) == 15, "premier entier : 15")
ok(code_de("1192", "while C(t) >= 0.1")["elimination"]() == 15, "programme 1192")
ok(abs(FM.C_MED(2) - 20 * math.exp(-1)) < 1e-12, "figure : maximum")
dans("1192", "| $13$ | $0{,}195$ |", "| $14$ | $0{,}128$ |", "| $15$ | $0{,}083$ |", "La fonction renvoie $15$", "$C(2) = 20\\,e^{-1} \\approx 7{,}36$")

# ---------------------------------------------------------------- 1197 : f(x) = (2e^x + 1)/(e^x - 1)
f = (2 * sp.exp(x) + 1) / (sp.exp(x) - 1)
ok(sp.limit(f, x, sp.oo) == 2 and sp.limit(f, x, -sp.oo) == -1, "1197 : limites en +-inf")
ok(sp.limit(f, x, 0, "+") == sp.oo and sp.limit(f, x, 0, "-") == -sp.oo, "1197 : limites en 0")
ok(sp.simplify(f - (2 + sp.exp(-x)) / (1 - sp.exp(-x))) == 0, "1197 : autre écriture")
ok(sp.simplify(f - 2 - 3 / (sp.exp(x) - 1)) == 0, "1197 : f - 2 = 3/(e^x - 1)")
ok(sp.simplify(f + 1 - 3 * sp.exp(x) / (sp.exp(x) - 1)) == 0, "1197 : f + 1")
for v_ in (-3, -1, -0.2, 0.2, 1, 3):
    fv = (2 * math.exp(v_) + 1) / (math.exp(v_) - 1)
    ok((fv > 2) == (v_ > 0) and (v_ > 0 or fv < -1), f"position en {v_}")
ok(abs(FM.F_TB(FM.X_DROITE) - 7) < 1e-9 and abs(FM.F_TB(FM.X_GAUCHE) + 5) < 1e-9, "figure : bornes des branches")
ok(sp.limit(sp.exp(1 / x), x, 0, "-") == 0 and sp.limit(sp.exp(1 / x), x, 0, "+") == sp.oo, "affirmation 1 (vrai)")
ok(sp.limit(2 * x - x, x, sp.oo) == sp.oo, "affirmation 2 (faux, contre-exemple)")
ok(sp.limit(sp.exp(x) - x ** 3, x, sp.oo) == sp.oo and sp.limit(x ** 3 / sp.exp(x), x, sp.oo) == 0, "affirmation 3 (vrai)")
ok(sp.expand(2 * sp.exp(x) + 1 - 2 * (sp.exp(x) - 1)) == 3, "réduction au même dénominateur")
reps = re.findall(r"^\d\. (Vrai|Faux) ", bloc_ex("1197").split("Solution:")[1], re.M)
ok(reps == ["Vrai", "Faux", "Vrai"], f"1197 : réponses vrai/faux {reps}")

# ---------------------------------------------------------------- cours, partie VIII
h = (3 * sp.exp(x) + 2) / (sp.exp(x) + 1)
ok(sp.limit(h, x, sp.oo) == 3 and sp.limit(h, x, -sp.oo) == 2, "cours : deux asymptotes")
ok(sp.simplify(h - (3 + 2 * sp.exp(-x)) / (1 + sp.exp(-x))) == 0, "cours : factorisation par e^x")
ok(sp.simplify((x * sp.exp(-2 * x)).subs(x, X / 2) - X * sp.exp(-X) / 2) == 0 and sp.limit(x * sp.exp(-2 * x), x, sp.oo) == 0, "cours : x e^(-2x)")
ok("[IMAGE_6]" in COURS and "## VIII. Méthodes du bac" in COURS, "cours : partie VIII")
ok("=== DS" not in EXOS and "Type examen" not in EXOS, "étiquettes « Type bac »")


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
