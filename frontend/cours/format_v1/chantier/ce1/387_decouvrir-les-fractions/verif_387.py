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


# ================================================================ contrôles propres à la notion 387
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig387", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES
NOMS_ = {2: "un demi", 3: "un tiers", 4: "un quart", 5: "un cinquième", 6: "un sixième", 8: "un huitième", 10: "un dixième"}
PL_ = {2: "demis", 3: "tiers", 4: "quarts", 5: "cinquièmes", 6: "sixièmes", 8: "huitièmes", 10: "dixièmes"}

# ---------------------------------------------------------------- texte : chaque fraction écrite est suivie de son bon nom
paires_ = re_.findall(r"\$\\frac\{(\d+)\}\{(\d+)\}\$ : \*{0,2}(un \w+)", TOUT)
ok(len(paires_) >= 12, f"fractions nommées relues ({len(paires_)})")
for k_, n_, nom_ in paires_:
    ok(k_ == "1" and NOMS_[int(n_)] == nom_, f"fraction 1/{n_} nommée « {nom_} »")
for m_, pl_ in re_.findall(r"(\d+) (demis|tiers|quarts|cinquièmes|sixièmes|huitièmes|dixièmes) (?:refont|=|font|:)", TOUT):
    n_ = {v: k for k, v in PL_.items()}[pl_]
    ok(int(m_) == n_, f"{m_} {pl_} refont le tout ?")


# ---------------------------------------------------------------- figures : bandes partagées en n parts égales, parts coloriées
def bande_(nom):
    """Nombre de parts (traits intérieurs + 1), parts coloriées, et égalité des parts."""
    f = F_[nom]
    traits = [float(x) for x in re_.findall(r"\\draw\[otNavy,line width=1.0pt\] \(([-\d.]+),[-\d.]+\) -- \(\1,", f)]
    col = len(re_.findall(r"\\fill\[colG!38\] \([-\d.]+,[-\d.]+\) rectangle", f))
    return traits, col


def egales_(xs, w):
    bords = [0.0] + sorted(set(xs)) + [w]
    long = [b - a for a, b in zip(bords, bords[1:])]
    return all(abs(l - long[0]) < 0.01 for l in long)


ATT_ = {}  # nom : (parts, coloriées)
for k_, n_ in {1: 5, 2: 2, 3: 3, 4: 5, 5: 10, 6: 6, 9: 8}.items():
    ATT_.update({f"ex{k_}_q4": (n_, n_)})
    if k_ not in (4, 5):
        ATT_[f"ex{k_}_q1"] = (n_, 1)
ATT_.update({"en1": (5, 1), "en3": (3, 0), "en6": (6, 1), "en9": (8, 0), "ex7_q3": (4, 0), "ex7_q4": (4, 1), "ex7_q5": (4, 4), "c_recouvrir": (4, 4)})
for nom_, (n_, c_) in ATT_.items():
    tr_, col_ = bande_(nom_)
    ok(len(set(tr_)) == n_ - 1 and egales_(tr_, FM.WB), f"{nom_} : {len(set(tr_)) + 1} parts égales au lieu de {n_}")
    ok(col_ == c_, f"{nom_} : {col_} parts coloriées au lieu de {c_}")
    if nom_.endswith("_q1") and c_ == 1:
        ok(f"\\frac{{\\text{{1}}}}{{\\text{{{n_}}}}}" in F_[nom_] and f"{{{NOMS_[n_]}}}" in F_[nom_], f"{nom_} : fraction et nom")
    if c_ == n_ and n_ > 1:
        ok(f"{{{n_} {PL_[n_]} = le tout}}" in F_[nom_], f"{nom_} : « {n_} {PL_[n_]} = le tout »")
for k_, n_ in {1: 5, 2: 2, 3: 3, 4: 5, 5: 10, 6: 6, 9: 8}.items():
    for q_ in ("q2", "q3"):
        ok(f"\\frac{{\\text{{1}}}}{{\\text{{{n_}}}}}" in F_[f"ex{k_}_{q_}"], f"ex{k_} {q_} : fraction 1/{n_}")
    ok(f"{{{n_} parts égales" in F_[f"ex{k_}_q2"] and "{1 part choisie}" in F_[f"ex{k_}_q3"], f"ex{k_} : lecture")
    tr_, _ = bande_(f"ex{k_}_q5")
    ok(f"des {PL_[n_]}}}" in F_[f"ex{k_}_q5"], f"ex{k_} Q5 : nom au pluriel")

# ---------------------------------------------------------------- disques et verres
for nom_, n_, c_ in (("c_tiers", 3, 1), ("c_disque", 6, 1), ("en10", 4, 1), ("ex10_q3", 4, 1), ("ex10_q4", 4, 4)):
    f_ = F_[nom_]
    ok(len(re_.findall(r"\\draw\[otNavy,line width=1.0pt\] \(0\.000,0\.000\) -- ", f_)) == n_, f"{nom_} : {n_} rayons")
    ok(f_.count("\\fill[colG!38]") == c_, f"{nom_} : secteurs coloriés")
ok(F_["ex8_q1"].count("\\fill[colD!30]") == 4 and F_["ex8_q1"].count("\\text{4}") == 4, "5117 : 4 verres, un quart chacun")
ok(F_["ex8_q5"].count("\\fill[colD!30]") == 3 and F_["ex8_q5"].count("\\text{3}") == 3, "5117 : 3 verres, un tiers chacun")
niv_ = re_.findall(r"\\fill\[colD!30\] \([-\d.]+,0\.000\) rectangle \([-\d.]+,([-\d.]+)\)", F_["ex8_q1"])
ok(len(set(niv_)) == 1, "5117 : verres remplis pareil")
niv_ = re_.findall(r"\\fill\[colD!30\] \([-\d.]+,0\.000\) rectangle \([-\d.]+,([-\d.]+)\)", F_["ex8_q3"])
ok(len(set(niv_)) == 4, "5117 : verres inégaux dans la question 3")
ok("une part sur quatre parts égales reste un quart" in EXOS, "6430 Q5")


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
    ok("[IMAGE_" in enonce, f"{ident} : énoncé sans schéma")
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
