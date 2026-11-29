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


# ================================================================ contrôles propres à la notion 540
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig540", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["542"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["480"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- cours
ok(30 / 1.5 == 20 and 100 / 12.5 == 8 and 90 * 2 == 180 and 150 / 100 == 1.5, "cours : exemples")
egal(10 * 3.6, 36, 0, "10 m/s = 36 km/h")
egal(72 / 3.6, 20, 0, "72 km/h = 20 m/s")
ok(45 / 60 == 0.75, "45 min = 0,75 h")
ok(15 / 10 == 1.5 and FM.FIGURES["c_graphe"].count("(10,15)") == 1, "c_graphe : 15 m en 10 s")
ok("$v = 30 \\div 1{,}5 = 20$ km/h" in COURS and "$v = 100 \\div 12{,}5 = 8$ m/s" in COURS, "cours : calculs écrits")

# chronophotographies : uniforme, accéléré, ralenti
d_ = lambda pos: [round(b - a, 6) for a, b in zip(pos, pos[1:])]
ok(len(set(d_(FM.CH_UNI))) == 1, "uniforme : écarts égaux")
ok(all(a < b for a, b in zip(d_(FM.CH_ACC), d_(FM.CH_ACC)[1:])), "accéléré : écarts croissants")
ok(all(a > b for a, b in zip(d_(FM.CH_RAL), d_(FM.CH_RAL)[1:])), "ralenti : écarts décroissants")
ok(min(d_(FM.CH_ACC) + d_(FM.CH_RAL)) >= 0.3, "points distincts (écart ≥ 0,3)")
ok("$0{,}3$ ; $0{,}5$ ; $0{,}7$ ; $0{,}9$ ; $1{,}1$ ; $1{,}3$" in EXOS and "$1{,}5$ ; $1{,}3$ ; $1{,}1$ ; $0{,}9$ ; $0{,}7$ ; $0{,}5$" in EXOS, "ex3 : écarts écrits")
ok("uniforme" not in FM.FIGURES["en3_chrono"], "ex3 : réponses absentes de l’énoncé")

# ---------------------------------------------------------------- ex1 / ex2
ok("immobile" not in FM.FIGURES["en1_bus"], "ex1 : réponse absente de l’énoncé")
ok("rectiligne" not in FM.FIGURES["en2_situations"] and "dashed" not in FM.FIGURES["en2_situations"], "ex2 : trajectoires absentes de l’énoncé")

# ---------------------------------------------------------------- ex4
ok(FM.V4_I == 4 and abs(FM.V4_I * 3.6 - 14.4) < 1e-9 and FM.V4_V == 20, "ex4 : 4 m/s, 14,4 km/h, 20 km/h")
egal(20 - 14.4, 5.6, 1, "ex4 : 5,6 km/h")

# ---------------------------------------------------------------- ex5
ok(300 * 2 == 600 and 300 * 1.5 == 450 and 750 / 250 == 3 and 750 / 300 == 2.5, "ex5 : distances et durées")
egal(300 / 3.6, 83.3, 1, "ex5 : 83,3 m/s")
egal(300 * 3.6, 1080, 0, "ex5 : erreur 1 080 m/s")

# ---------------------------------------------------------------- ex6
egal(FM.P6, 188.4, 1, "ex6 : 188,4 m")
egal(FM.P6 / FM.T6, 0.31, 2, "ex6 : 0,31 m/s")
ok("vitesse en A" not in FM.FIGURES["en6_roue"], "ex6 : vitesses absentes de l’énoncé")

# ---------------------------------------------------------------- ex7
ok((33 * 60 + 55) - (32 * 60 + 10) == FM.DT7 == 105, "ex7 : 105 s")
egal(FM.V7_MS, 25.7, 1, "ex7 : 25,7 m/s")
egal(FM.V7_KMH, 92.6, 1, "ex7 : 92,6 km/h")
egal(FM.V7_RET, 87.6, 1, "ex7 : 87,6 km/h")
ok(FM.V7_RET < FM.LIM7 < FM.V7_KMH, "ex7 : pas d’infraction après la marge")
egal(25.7 * 3.6, 92.5, 1, "ex7 : erreur d’arrondi 92,5")
egal(26 * 3.6, 93.6, 1, "ex7 : erreur d’arrondi 93,6")
ok("92" not in FM.FIGURES["en7_troncon"], "ex7 : résultat absent de l’énoncé")

# ---------------------------------------------------------------- ex8
ok(d_(FM.POS8) == [0.5, 1.0, 1.5, 1.5, 1.5, 1.5], "ex8 : écarts")
ok([round(v, 6) for v in FM.V8] == [1, 2, 3, 3, 3, 3], "ex8 : vitesses")
egal(3 * 3.6, 10.8, 1, "ex8 : 10,8 km/h")
egal(FM.POS8[-1] / (6 * FM.DT8), 2.5, 1, "ex8 : 2,5 m/s")

# ---------------------------------------------------------------- ex9
egal(FM.P9 / 1e6, 942, 0, "ex9 : 942 millions de km")
ok(FM.H9 == 8760, "ex9 : 8 760 h")
egal(FM.V9_KMH, 107534, 0, "ex9 : vitesse en km/h")
ok(round(FM.V9_KMH, -2) == 107500, "ex9 : 107 500 km/h")
egal(FM.V9_KMS, 30, 0, "ex9 : 30 km/s")

# ---------------------------------------------------------------- ex10
p_ = FM.PTS10
ok((p_[1][1] - p_[0][1]) / ((p_[1][0] - p_[0][0]) / 60) == 12, "ex10 : 12 km/h")
ok(p_[2][1] == p_[1][1], "ex10 : arrêt")
ok((p_[3][1] - p_[2][1]) / ((p_[3][0] - p_[2][0]) / 60) == 20, "ex10 : 20 km/h")
ok(p_[3][1] / (p_[3][0] / 60) == 14 and (12 + 20) / 2 == 16, "ex10 : 14 km/h et non 16")
ok("phase" not in FM.FIGURES["en10_graphe"], "ex10 : phases absentes de l’énoncé")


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
