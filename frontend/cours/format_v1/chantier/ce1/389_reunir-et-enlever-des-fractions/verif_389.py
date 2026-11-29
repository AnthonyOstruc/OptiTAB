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


# ================================================================ contrôles propres à la notion 389
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
from fractions import Fraction as Fr_

spec_ = importlib.util.spec_from_file_location("fig389", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs de fractions écrits dans le texte
OPS_ = re_.findall(r"\\frac\{(\d+)\}\{(\d+)\}([+-])\\frac\{(\d+)\}\{(\d+)\}=(?:\\frac\{(\d+)\}\{(\d+)\}|(1))", TOUT)
ok(len(OPS_) >= 30, f"calculs de fractions relus ({len(OPS_)})")
for a_, n1_, op_, b_, n2_, r_, n3_, un_ in OPS_:
    ok(n1_ == n2_ and (un_ or n3_ == n1_), f"dénominateurs différents : {a_}/{n1_} {op_} {b_}/{n2_}")
    v_ = Fr_(int(a_), int(n1_)) + (Fr_(int(b_), int(n2_)) if op_ == "+" else -Fr_(int(b_), int(n2_)))
    ok(v_ == (1 if un_ else Fr_(int(r_), int(n3_))), f"calcul faux : {a_}/{n1_} {op_} {b_}/{n2_}")
import sys as sys_
sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(calculs(TOUT))

# ---------------------------------------------------------------- figures : parts violettes, bleues, barrées, complément
def parts_(nom):
    f = F_[nom]
    return (f.count("\\fill[colG!38]"), f.count("\\fill[colD!35]") + f.count("\\fill[otGreenDark!35]"),
            f.count("\\draw[red!70!black,line width=1.4pt]"), f.count("\\fill[otGreenDark!18]"))


FIGEQ_ = re_.compile(r"\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\} \\textcolor\{otMuted\}\{([+−])\} \\textcolor\{[^}]+\}\{\$\\displaystyle"
                     r"\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\} \\textcolor\{otMuted\}\{=\} (?:\\textcolor\{[^}]+\}\{\$\\displaystyle\\frac\{\\text\{(\d+)\}\}"
                     r"\{\\text\{(\d+)\}\}\$\}|\\textcolor\{otGreenDark\}\{(1)\})")
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, n1_, op_, b_, n2_, r_, n3_, un_ in FIGEQ_.findall(f_):
        v_ = Fr_(int(a_), int(n1_)) + (Fr_(int(b_), int(n2_)) if op_ == "+" else -Fr_(int(b_), int(n2_)))
        ok(n1_ == n2_ and v_ == (1 if un_ else Fr_(int(r_), int(n3_))), f"{nom_} : {a_}/{n1_} {op_} {b_}/{n2_}")
        n_eq_ += 1
ok(n_eq_ >= 25, f"calculs dessinés ({n_eq_})")

SERIES_ = {1: (6, 1, 3, "+"), 2: (8, 2, 3, "+"), 3: (6, 5, 2, "-"), 5: (4, 3, 1, "+"), 6: (10, 4, 3, "+"), 8: (4, 1, 2, "+"), 10: (8, 7, 2, "-")}
for k_, (n_, a_, b_, op_) in SERIES_.items():
    r_ = a_ + b_ if op_ == "+" else a_ - b_
    att_ = (a_, b_, 0, 0) if op_ == "+" else (a_, 0, b_, 0)
    ok(parts_(f"ex{k_}_q2") == att_, f"ex{k_} Q2 : {parts_(f'ex{k_}_q2')} ≠ {att_}")
    p4_ = parts_(f"ex{k_}_q4")
    ok(p4_[3] == n_ - (a_ + b_ if op_ == "+" else a_), f"ex{k_} Q4 : complément dessiné {p4_[3]}")
    ok(f"{{\\text{{{n_ - r_}}}}}{{\\text{{{n_}}}}}" in F_[f"ex{k_}_q5"] or n_ - r_ == 0, f"ex{k_} Q5 : complément écrit")
    ok(len(re_.findall(r"\\draw\[otNavy,line width=1\.0pt\]", F_[f"ex{k_}_q1"])) == n_ - 1, f"ex{k_} Q1 : {n_} parts")
ok(parts_("ex7_q2")[1] == 3 and F_["ex7_q2"].count("\\fill[red!25]") == 7, "5134 : 3 bleues, 7 rouges")
ok(parts_("ex4_q2")[3] == 3 and parts_("ex4_q3")[3] == 5, "5131 : compléments dessinés")
ok(parts_("c_enlever") == (4, 0, 2, 0) and parts_("c_complement") == (2, 0, 0, 1), "cours : enlever et compléter")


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
