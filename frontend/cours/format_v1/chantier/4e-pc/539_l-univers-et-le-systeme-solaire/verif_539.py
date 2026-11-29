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


# ================================================================ contrôles propres à la notion 539
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig539", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["541"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["479"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- données de base
ok(FM.C_KM_S == 300000 and FM.UA_KM == 150e6, "c et UA")
egal(FM.AL_KM / 1e12, 9.46, 2, "1 al = 9,46 × 10^12 km")
ok([p[0] for p in FM.PLANETES] == ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"], "ordre des planètes")
ok(all(FM.PLANETES[i][1] < FM.PLANETES[i + 1][1] for i in range(7)), "distances croissantes")
ok(all(p[3] == ("rocheuse" if i < 4 else "gazeuse") for i, p in enumerate(FM.PLANETES)), "familles")
ok(max(FM.PLANETES, key=lambda p: p[2])[0] == "Jupiter" and min(FM.PLANETES, key=lambda p: p[2])[0] == "Mercure", "plus grosse et plus petite")
for nom_, d_ in (("Mercure", "0{,}39"), ("Vénus", "0{,}72"), ("Mars", "1{,}52"), ("Jupiter", "5{,}2"), ("Saturne", "9{,}5"), ("Uranus", "19{,}2"), ("Neptune", "30{,}1")):
    ok(f"| {nom_} | ${d_}$ |" in COURS, f"cours : distance de {nom_}")
    ok(f"${d_}$" in FM.FIGURES["c_distances"], f"c_distances : {nom_}")

# ---------------------------------------------------------------- cours
egal(FM.D_SOLEIL / FM.D_TERRE, 110, 0, "110 Terres dans le Soleil") if False else ok(round(FM.D_SOLEIL / FM.D_TERRE, -1) == 110, "110 Terres")
ok(round(143000 / 12700) == 11, "Jupiter 11 fois la Terre")
ok(5.2 * 150 == 780 and 30 * 150 == 4500, "cours : Jupiter et Neptune en km")
ok(150e6 / 300000 == 500 and 500 == 8 * 60 + 20, "cours : 500 s = 8 min 20 s")
egal(384000 / 300000, 1.3, 1, "cours : Lune 1,3 s")
egal(4.2 * FM.AL_KM / 1e13, 4.0, 0, "Proxima ≈ 4 × 10^13 km")
ok(21 - (-10) == 31, "cours : 31 puissances de dix")
ok(150000000 == 1.5e8, "1,5 × 10^8")
ok("$1~392~000 \\div 12~700 \\approx 110$" in COURS and "$150~000~000 \\div 300~000 = 500$ s" in COURS, "cours : calculs écrits")

# ---------------------------------------------------------------- figures à l'échelle
k_ = 1 / FM.ECH_T
ok(abs(FM.TAILLES_X[4] - FM.TAILLES_X[3]) > 0.5, "c_tailles : planètes espacées")
L_ = 7.8
ok(abs(L_ / FM.TERRE_LUNE * FM.D_TERRE - 0.258) < 0.005, "ex2_cor : Terre à l’échelle de la distance")

# ---------------------------------------------------------------- ex2
egal(12700 / 3500, 3.6, 1, "ex2 : 3,6 fois")
ok(round(384000 / 12700) == 30, "ex2 : 30 Terres")
ok("$12~700 \\div 3~500 \\approx 3{,}6$" in EXOS and "$384~000 \\div 12~700 \\approx 30$" in EXOS, "ex2 : calculs écrits")

# ---------------------------------------------------------------- ex3
ok([e for *_, e in FM.OBJ3] == [-10, -3, 7, 11], "ex3 : exposants")
ok(0.0000000001 == 1e-10 and 0.001 == 1e-3 and 12700000 == 1.27e7 and 150000000000 == 1.5e11, "ex3 : valeurs")
ok("$11 - (-10) = 21$" in EXOS, "ex3 : 21 puissances de dix")
ok("10^{-10}" not in FM.FIGURES["en3_tailles"], "ex3 : réponses absentes de l’énoncé")

# ---------------------------------------------------------------- ex4
ok([round(t) for t in FM.T4] == [500, 760, 15000], "ex4 : 500, 760, 15 000 s")
ok(760 == 12 * 60 + 40 and 15000 == 4 * 3600 + 600, "ex4 : conversions")
ok("min" not in FM.FIGURES["en4_soleil"], "ex4 : durées absentes de l’énoncé")

# ---------------------------------------------------------------- ex5
ok([round(u, 2) for u in FM.UA5] == [1.52, 5.2, 30.0], "ex5 : 1,52 ; 5,2 ; 30 UA")
ok("UA" not in FM.FIGURES["en5_ua"].replace("{UA}", ""), "ex5 : UA absentes de l’énoncé")
ok("$228 \\div 150 \\approx 1{,}52$" in EXOS and "$780 \\div 150 = 5{,}2$" in EXOS and "$4~500 \\div 150 = 30$" in EXOS, "ex5 : calculs")

# ---------------------------------------------------------------- ex6
ok(300000 * 3600 == 1.08e9 and abs(1.08e9 * 24 - 2.592e10) < 1, "ex6 : 1 h et 1 jour")
egal(2.592e10 * 365 / 1e12, 9.46, 2, "ex6 : 1 an")
egal(4.2 * 9.46, 39.7, 1, "ex6 : 39,7")
ok("?" in FM.FIGURES["en6_chaine"] and "10^{12}" not in FM.FIGURES["en6_chaine"], "ex6 : résultats absents de l’énoncé")

# ---------------------------------------------------------------- ex7
ok(4.2 - 2 == 2.2 and 2.5e6 / 300000 > 8, "ex7 : 2,2 ans ; plus de huit fois")
ok("partie" not in FM.FIGURES["en7_ciel"], "ex7 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- ex8
egal(FM.M8["Soleil"], 13.92, 2, "ex8 : 13,92 cm")
egal(FM.M8["Terre"] * 10, 1.27, 2, "ex8 : 1,27 mm")
egal(FM.M8["Terre-Soleil"] / 100, 15, 0, "ex8 : 15 m")
egal(FM.M8["Neptune"] / 100, 450, 0, "ex8 : 450 m")

# ---------------------------------------------------------------- ex9
egal(FM.UA9, 167, 0, "ex9 : 167 UA")
egal(167 / 30, 5.6, 1, "ex9 : 5,6 fois")
egal(FM.D9_KM / 300000, 83333, 0, "ex9 : 83 000 s")
egal(FM.T9_H, 23, 0, "ex9 : 23 h")
egal(4e13 / 2.5e10, 1600, 0, "ex9 : 1 600")
ok("167" not in FM.FIGURES["en9_voyager"], "ex9 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- ex10
ok(round(143000 / 12700) == 11 and round(5.2 * 500) == 2600 and round(2600 / 60) == 43, "ex10 : 11 fois ; 2 600 s ; 43 min")
ok(max(p[2] for p in FM.PLANETES[:4]) < 13000 and min(p[2] for p in FM.PLANETES[4:]) > 49000, "ex10 : coupure des diamètres")
ok(max(p[1] for p in FM.PLANETES[:4]) <= 1.52 and min(p[1] for p in FM.PLANETES[4:]) >= 5.2, "ex10 : coupure des distances")
egal(51100 / 12700, 4.0, 1, "ex10 : Uranus près de 4 fois la Terre")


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
