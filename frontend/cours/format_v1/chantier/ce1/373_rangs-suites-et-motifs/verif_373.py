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


# ================================================================ contrôles propres à la notion 373
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig373", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES
L_ = FM.lettre_au_rang

# ---------------------------------------------------------------- motifs
for r_, l_ in ((39, "A"), (38, "B"), (40, "B"), (41, "A")):
    ok(L_("AB", r_) == l_, f"motif AB rang {r_}")
for r_, l_ in ((60, "C"), (59, "B"), (61, "A"), (63, "C"), (14, "B")):
    ok(L_("ABC", r_) == l_, f"motif ABC rang {r_}")
for r_, l_ in ((30, "B"), (31, "A")):
    ok(L_("AAB", r_) == l_, f"motif AAB rang {r_}")
ok(sum(1 for r_ in range(1, 31) if L_("AAB", r_) == "B") == 10, "10 B dans les 30 premières places")
ok(sum(1 for r_ in range(1, 32) if L_("AAB", r_) == "A") == 21, "21 A dans les 31 premières places")
# la lettre entourée sur chaque extrait est bien la bonne
import re as re_
for nom_, motif_, debut_, rang_ in (("ex1_q2", "AB", 37, 39), ("ex1_q3", "AB", 37, 38), ("ex1_q4", "AB", 37, 40), ("ex1_q5", "AB", 37, 41),
                                    ("ex4_q2", "ABC", 58, 60), ("ex4_q3", "ABC", 58, 59), ("ex4_q4", "ABC", 58, 61), ("ex4_q5", "ABC", 58, 63),
                                    ("ex10_q2", "AAB", 28, 30), ("ex10_q3", "AAB", 28, 31)):
    x_ = (rang_ - debut_) * 0.82
    ok(f"\\draw[red!70!black,line width=1.4pt] ({x_:.3f},0.000) circle" in F_[nom_], f"{nom_} : le rang {rang_} est entouré")
    ok(f"{{{rang_}}}" in F_[nom_], f"{nom_} : le rang {rang_} est écrit")

# ---------------------------------------------------------------- rangs et files
ok(63 - 1 == 62 and 69 + 1 == 70 and len(range(64, 71)) == 7, "ex2")
ok(100 - 1 == 99 and len(range(101, 106)) == 5 and 100 + 1 == 101, "ex3")
ok(100 - 37 == 63 and 37 - 1 == 36 and 36 + 1 + 63 == 100 and 100 - 36 == 64, "ex9")
ok(4 + 1 + 3 == 8, "cours : 4 + 1 + 3 = 8")
for nom_, devant_, derriere_ in (("c_devant", 4, 3), ("ex2_q1", 62, 0), ("ex2_q4", 69, 0), ("ex3_q3", 99, 0), ("ex3_q5", 100, 0),
                                 ("ex9_q5", 35, 64)):
    if devant_:
        ok(f"{devant_} devant" in F_[nom_], f"{nom_} : {devant_} devant")
    if derriere_:
        ok(f"{derriere_} derrière" in F_[nom_], f"{nom_} : {derriere_} derrière")
ok("63 derrière" in F_["ex9_q1"] and "36 devant" in F_["ex9_q2"], "ex9 accolades")

# ---------------------------------------------------------------- suites
ok(FM.S5 == [125 + 10 * k for k in range(5)] and 165 + 10 == 175, "ex5")
ok(FM.S6 == [2 * 2 ** k for k in range(6)] and 64 * 2 == 128, "ex6")
ok(FM.S7 == [1 + 2 * k for k in range(12)] and FM.S7[11] == 23 and 23 + 2 == 25, "ex7")
ok(FM.S8 == [1, 2, 4, 7, 11, 16, 22] and all(FM.S8[k + 1] - FM.S8[k] == k + 1 for k in range(6)) and 22 + 7 == 29, "ex8")
ok([40 + 5 * k for k in range(5)] == [40, 45, 50, 55, 60] and [3 * 2 ** k for k in range(5)] == [3, 6, 12, 24, 48], "cours suites")
ok([2, 3, 5, 8, 12] == [2 + sum(range(1, k + 1)) for k in range(5)], "cours : pas qui grandissent")
for nom_, interdit_ in (("en5", "{155}"), ("en6", "{32}"), ("en7", "{23}"), ("en8", "{16}"), ("en1", "red!70"), ("en4", "red!70"), ("en10", "red!70")):
    ok(interdit_ not in F_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")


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
