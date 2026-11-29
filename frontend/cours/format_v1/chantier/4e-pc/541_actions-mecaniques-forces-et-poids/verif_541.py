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


# ================================================================ contrôles propres à la notion 541
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig541", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 4e
ok(9000 <= len(COURS) <= 12500, f"cours de 4e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for bloc_ in EXOS.split("\n===\n"):
    if "Id: " not in bloc_:
        continue
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(PLAN_["exercices"][id_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES and FM.FIGURES[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["543"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["481"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- données
ok(FM.G_T == 9.8 and FM.G_L == 1.6 and FM.G_M == 3.7, "valeurs de g")
ok("$g = 9{,}8$ N/kg" in COURS and "$g = 1{,}6$ N/kg" in COURS, "cours : g")

# ---------------------------------------------------------------- figures : rigueur des forces
# flèches de poids vers le bas, actions de support ou de fil vers le haut, longueurs à l'échelle
def fleches_(nom_, col_):
    return [(float(a), float(b), float(c), float(d)) for a, b, c, d in
            re.findall(r"\\draw\[" + re.escape(col_) + r",line width=[\d.]+pt,-\{Stealth\[length=3mm\]\}\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\)", FM.FIGURES[nom_])]


for nom_ in ("c_poids", "c_terre_lune", "c_livre", "ex2_cor2", "ex4_cor2", "ex5_cor2", "ex7_cor", "ex9_cor2"):
    fl_ = fleches_(nom_, FM.COL_P)
    ok(fl_ and all(abs(x1 - x2) < 1e-6 and y2 < y1 for x1, y1, x2, y2 in fl_), f"{nom_} : poids vertical vers le bas")
for nom_ in ("c_livre", "ex2_cor2", "ex7_cor", "ex9_cor2"):
    fl_ = fleches_(nom_, FM.COL_S)
    ok(fl_ and all(abs(x1 - x2) < 1e-6 and y2 > y1 for x1, y1, x2, y2 in fl_), f"{nom_} : support ou fil vertical vers le haut")
    lp_ = [y1 - y2 for x1, y1, x2, y2 in fleches_(nom_, FM.COL_P)]
    ls_ = [y2 - y1 for x1, y1, x2, y2 in fl_]
    ok(abs(lp_[0] - ls_[0]) < 0.01, f"{nom_} : les deux forces ont la même longueur")
lg_ = lambda nom_, col_: [round(y1 - y2, 2) for x1, y1, x2, y2 in fleches_(nom_, col_)]
ok(lg_("c_poids", FM.COL_P) == [2.45], "c_poids : 4,9 N à 1 cm pour 2 N")
ok(lg_("c_terre_lune", FM.COL_P) == [3.92, 0.64], "c_terre_lune : 784 N et 128 N à 1 cm pour 200 N")
ok(lg_("c_livre", FM.COL_P) == [1.96], "c_livre : 9,8 N à 1 cm pour 5 N")
ok(lg_("ex2_cor2", FM.COL_P) == [1.96], "ex2 : 3,92 N à 1 cm pour 2 N")
ok(lg_("ex4_cor2", FM.COL_P) == [2.45], "ex4 : 49 N à 1 cm pour 20 N")
ok(lg_("ex5_cor2", FM.COL_P) == [2.94, 0.48], "ex5 : 1 176 N et 192 N à 1 cm pour 400 N")
ok(lg_("ex7_cor", FM.COL_P) == [2.94], "ex7 : 117,6 N à 1 cm pour 40 N")
ok(lg_("ex9_cor2", FM.COL_P) == [2.45], "ex9 : 490 N à 1 cm pour 200 N")
ok([round(x2 - x1, 2) for x1, y1, x2, y2 in fleches_("en3_caisse", FM.COL_F)] == [3.0], "ex3 : flèche de 3 cm")

# ---------------------------------------------------------------- calculs
egal(0.5 * 9.8, 4.9, 1, "cours : 4,9 N")
egal(0.25 * 9.8, 2.45, 2, "cours : 2,45 N")
egal(80 * 9.8, 784, 0, "cours : 784 N")
egal(80 * 1.6, 128, 0, "cours : 128 N")
egal(50 * 9.8, 490, 0, "490 N")
ok(150 / 50 == 3 and 100 / 50 == 2 and 3 * 50 == 150, "ex3 : 3 cm, 2 cm, 150 N")
egal(0.4 * 9.8, 3.92, 2, "ex2 : 3,92 N")
egal(5 * 9.8, 49, 0, "ex4 : 49 N")
egal(45 * 9.8, 441, 0, "ex4 : 441 N")
egal(1200 * 9.8, 11760, 0, "ex4 : 11 760 N")
ok(441 / 49 == 9, "ex4 : 9 fois")
egal(120 * 9.8, 1176, 0, "ex5 : 1 176 N")
egal(120 * 1.6, 192, 0, "ex5 : 192 N")
egal(1176 / 192, 6.1, 1, "ex5 : 6,1")
egal(9.8 / 1.6, 6.1, 1, "ex5 : rapport des g")
for m_, p_ in FM.MES6:
    ok(abs(p_ / (m_ / 1000) - 9.8) < 0.06, f"ex6 : {m_} g donne environ 9,8 N/kg")
egal(sum(p_ / (m_ / 1000) for m_, p_ in FM.MES6) / 5, 9.8, 1, "ex6 : moyenne 9,8")
egal(0.75 * 9.8, 7.35, 2, "ex6 : 7,35 N")
egal(12 * 9.8, 117.6, 1, "ex7 : 117,6 N")
egal(117.6 / 40, 2.94, 2, "ex7 : 2,94 cm")
egal(6 * 9.8, 58.8, 1, "ex7 : 58,8 N")
egal(1025 * 9.8, 10045, 0, "ex8 : 10 045 N")
egal(1025 * 3.7, 3792.5, 1, "ex8 : 3 792,5 N")
egal(10045 / 3792.5, 2.6, 1, "ex8 : 2,6")
egal(55 * 9.8, 539, 0, "ex9 : 539 N")
egal(128 / 9.8, 13, 0, "ex10 : 13 kg")
ok(abs(FM.AFF10 - 80 * 1.6 / 9.8) < 1e-9, "ex10 : affichage")

# ---------------------------------------------------------------- énoncés sans réponse
ok("contact" not in FM.FIGURES["en1_situations"] and "distance" not in FM.FIGURES["en1_situations"], "ex1 : types absents de l’énoncé")
ok(FM.COL_P not in FM.FIGURES["en2_lampe"] and FM.COL_P not in FM.FIGURES["en7_puits"] and FM.COL_P not in FM.FIGURES["en9_chaise"], "énoncés : pas de flèche de poids")
ok("150" not in FM.FIGURES["en3_caisse"], "ex3 : valeur absente de l’énoncé")
ok("N}" not in FM.FIGURES["en4_objets"] and "N}" not in FM.FIGURES["en5_lune"], "ex4/ex5 : poids absents des énoncés")
ok("13" not in FM.FIGURES["en10_pese"].replace("0.13", ""), "ex10 : affichage absent de l’énoncé")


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
