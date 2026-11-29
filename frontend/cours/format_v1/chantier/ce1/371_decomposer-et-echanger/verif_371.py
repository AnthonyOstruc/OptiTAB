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


# ================================================================ contrôles propres à la notion 371
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_album import chiffres_tableau, compteurs, pieces, val  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig371", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES


def tab_(nom, n):
    ok(chiffres_tableau(F_[nom]) == list(f"{n:03d}"), f"{nom} : tableau de {n} ({chiffres_tableau(F_[nom])})")


def rang_(nom, *attendus):
    """Les compteurs dessinés, dans l’ordre, et la même valeur pour chaque rangement de trois cartes."""
    ok(compteurs(F_[nom]) == list(attendus), f"{nom} : compteurs {compteurs(F_[nom])} ≠ {list(attendus)}")


# ---------------------------------------------------------------- cours
ok(pieces(F_["c_decomp"]) == (3, 5, 2) and val(3, 5, 2) == 352, "cours : 352")
tab_("c_tab352", 352)
rang_("c_13u", 13, 1, 3)
ok(13 == 10 * 1 + 3, "cours : 13 unités")
rang_("c_11d", 11, 1, 1)
ok(val(0, 11, 0) == val(1, 1, 0), "cours : 11 dizaines")
rang_("c_sans_plaque", 2, 0, 8, 0, 20, 8)
ok(val(2, 0, 8) == val(0, 20, 8) == 208, "cours : 208")
tab_("c_chiffre", 467)
ok(467 // 10 == 46 and (467 // 10) % 10 == 6, "cours : 46 dizaines, chiffre 6")
rang_("c_ranger", 3, 12, 4, 4, 2, 4)
ok(val(3, 12, 4) == val(4, 2, 4) == 424, "cours : 424")

# ---------------------------------------------------------------- exercices
ok(pieces(F_["en1"]) == (4, 1, 6), "en1 : 416")
tab_("ex1_q1", 416)
rang_("ex1_q2", 4, 1, 6, 3, 11, 6)
rang_("ex1_q3", 0, 41, 6)
ok(val(4, 1, 6) == val(3, 11, 6) == val(0, 41, 6) == 416 and val(3, 1, 16) == 326, "ex1 valeurs")
rang_("en2", 5, 12, 7)
rang_("ex2_q2", 5, 12, 7, 6, 2, 7)
tab_("ex2_q3", 627)
ok(val(5, 12, 7) == val(6, 2, 7) == 627 and 12 * 10 == 120, "ex2 valeurs")
ok(F_["en3"].count("\\fill[colD!18]") == 28, "en3 : 28 barres")
ok(pieces(F_["ex3_q2"]) == (2, 8, 0), "ex3 : 2 plaques, 8 barres")
tab_("ex3_q3", 280)
tab_("ex3_q4", 270)
ok(28 * 10 == 280 and 280 - 10 == 270, "ex3 valeurs")
tab_("ex4_q1", 305)
rang_("ex4_q2", 0, 30, 5)
rang_("ex4_q3", 2, 10, 5)
ok(val(0, 30, 5) == val(2, 10, 5) == 305 and val(0, 3, 5) == 35, "ex4 valeurs")
ok(pieces(F_["en5"]) == (2, 9, 14), "en5 : 2, 9, 14")
rang_("ex5_q1", 2, 9, 14, 2, 10, 4)
rang_("ex5_q3", 2, 10, 4, 3, 0, 4)
tab_("ex5_q4", 304)
ok(val(2, 9, 14) == val(2, 10, 4) == val(3, 0, 4) == 304, "ex5 valeurs")
rang_("en6", 5, 8, 3)
for nom_ in ("ex6_q1", "ex6_q2", "ex6_q3"):
    tab_(nom_, 583)
rang_("ex6_q4", 5, 8, 3, 4, 18, 3)
ok(583 // 10 == 58 and 583 % 10 == 3 and 583 // 100 == 5 and 583 % 100 == 83 and val(4, 18, 3) == 583, "ex6 valeurs")
for nom_, r_ in (("ex7_q1", (2, 3, 6)), ("ex7_q2", (1, 13, 6)), ("ex7_q3", (0, 23, 6)), ("ex7_q4", (2, 2, 16))):
    rang_(nom_, *r_)
    ok(val(*r_) == 236, f"{nom_} : 236")
rang_("en8", 4, 8, 17)
rang_("ex8_q1", 4, 8, 17, 4, 9, 7)
rang_("ex8_q2", 4, 9, 7)
tab_("ex8_q3", 497)
rang_("ex8_q4", 4, 97)
ok(val(4, 8, 17) == val(4, 9, 7) == val(4, 0, 97) == 497, "ex8 valeurs")
rang_("en9", 4, 7, 0)
tab_("ex9_q1", 470)
rang_("ex9_q3", 4, 0, 7)
rang_("ex9_q4", 0, 40, 7)
ok(val(4, 7, 0) == 470 and val(4, 0, 7) == val(0, 40, 7) == val(3, 10, 7) == 407, "ex9 valeurs")
rang_("en10", 1, 24, 15)
rang_("ex10_q1", 24)
rang_("ex10_q3", 1, 24, 15, 3, 5, 5)
rang_("ex10_q4", 2, 15, 5)
ok(val(1, 24, 15) == val(3, 5, 5) == val(2, 15, 5) == 355 and val(0, 35, 5) == 355, "ex10 valeurs")
ok("100 + 240 + 15 = 355" in F_["ex10_q2"], "ex10 : addition")

# ---------------------------------------------------------------- énoncés sans réponse
for nom_, interdit_ in (("en1", "{416}"), ("en2", "{627}"), ("en3", "{280}"), ("en4", "{30}"), ("en5", "{304}"),
                        ("en6", "{58}"), ("en7", "{13}"), ("en8", "{497}"), ("en9", "{470}"), ("en10", "{3}")):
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
