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


# ================================================================ contrôles propres à la notion 388
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
from fractions import Fraction as Fr_

spec_ = importlib.util.spec_from_file_location("fig388", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- toutes les comparaisons écrites dans le texte
CMP_ = re_.findall(r"\\frac\{(\d+)\}\{(\d+)\}\s*([<>=])\s*(?:\\frac\{(\d+)\}\{(\d+)\}|(1))", TOUT)
ok(len(CMP_) >= 20, f"comparaisons relues ({len(CMP_)})")
for a_, b_, s_, c_, d_, un_ in CMP_:
    x_, y_ = Fr_(int(a_), int(b_)), (Fr_(1) if un_ else Fr_(int(c_), int(d_)))
    ok({"<": x_ < y_, ">": x_ > y_, "=": x_ == y_}[s_], f"comparaison fausse : {a_}/{b_} {s_} {y_}")
for a_, b_ in re_.findall(r"\\frac\{(\d+)\}\{(\d+)\}\$ = (?:\*\*)?1", TOUT):
    ok(a_ == b_, f"{a_}/{b_} = 1 ?")
NOMBRES_ = {"trois huitièmes": (3, 8), "trois quarts": (3, 4), "deux cinquièmes": (2, 5), "cinq cinquièmes": (5, 5), "six sixièmes": (6, 6)}
for mot_, (k_, n_) in NOMBRES_.items():
    if mot_ in TOUT:
        ok(f"\\frac{{{k_}}}{{{n_}}}" in TOUT or mot_ in COURS, f"« {mot_} »")

# ---------------------------------------------------------------- comparaisons écrites dans les figures = bandes dessinées
FIGCMP_ = re_.compile(r"\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\} \\textcolor\{otGreenDark\}\{\$([<>=])\$\} "
                      r"(?:\\textcolor\{otGreenDark\}\{\$\\displaystyle\\frac\{\\text\{(\d+)\}\}\{\\text\{(\d+)\}\}\$\}|\\textcolor\{otGreenDark\}\{(1)\})")
n_fig_ = 0
for nom_, f_ in F_.items():
    for a_, b_, s_, c_, d_, un_ in FIGCMP_.findall(f_):
        x_, y_ = Fr_(int(a_), int(b_)), (Fr_(1) if un_ else Fr_(int(c_), int(d_)))
        ok({"<": x_ < y_, ">": x_ > y_, "=": x_ == y_}[s_], f"{nom_} : {a_}/{b_} {s_} {y_}")
        n_fig_ += 1
ok(n_fig_ >= 15, f"comparaisons dessinées ({n_fig_})")


def bandes_(nom):
    """Pour chaque bande dessinée (de gauche à droite à x = 0) : (nombre de parts, nombre de parts coloriées)."""
    f = F_[nom]
    out = []
    for y in sorted({float(v) for v in re_.findall(r"\\draw\[otNavy,line width=1\.4pt\] \(0\.000,([-\d.]+)\) rectangle", f)}, reverse=True):
        traits = re_.findall(rf"\\draw\[otNavy,line width=1\.0pt\] \(([-\d.]+),{y:.3f}\) -- ", f)
        col = re_.findall(rf"\\fill\[colG!38\] \([-\d.]+,{y:.3f}\) rectangle", f)
        out.append((len(traits) + 1, len(col)))
    return out


ATT_ = {"ex1_q1": [(8, 3)], "ex2_q1": [(4, 3)], "ex3_q1": [(6, 2), (6, 5), (8, 4), (8, 3)], "ex4_q1": [(3, 1), (6, 1)],
        "ex5_q1": [(5, 1), (10, 1), (8, 1), (4, 1)], "ex7_q1": [(10, 7), (10, 4)], "ex9_q1": [(4, 2), (2, 1)], "ex10_q2": [(5, 2), (5, 4)],
        "ex10_q3": [(4, 1), (8, 1)], "ex6_q1": [(5, 5)], "ex6_q5": [(8, 8)], "ex9_q2": [(4, 4)], "ex9_q3": [(2, 2)], "c_meme_den": [(6, 3), (6, 5)],
        "c_num1": [(3, 1), (4, 1)], "c_egal": [(4, 2), (2, 1)], "c_tout": [(6, 6)], "ex1_q5": [(8, 3)], "ex2_q5": [(4, 3)], "ex6_q4": [(5, 4)]}
for nom_, att_ in ATT_.items():
    ok(bandes_(nom_)[:len(att_)] == att_, f"{nom_} : bandes {bandes_(nom_)} ≠ {att_}")
for nom_, r_ in (("ex1_q5", 5), ("ex2_q5", 1), ("ex6_q4", 1), ("c_reste", 1)):
    ok(f"il reste {r_} part" in F_[nom_] and F_[nom_].count("\\fill[otGreenDark!18]") == r_, f"{nom_} : parts restantes")
ok("{pas la même taille}" in F_["ex8_q1"], "5126 : touts différents")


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
