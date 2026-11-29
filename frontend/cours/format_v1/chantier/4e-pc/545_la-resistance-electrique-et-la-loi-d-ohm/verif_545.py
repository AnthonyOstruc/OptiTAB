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


# ================================================================ contrôles propres à la notion 545
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig545", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 4e
ok(9000 <= len(COURS) <= 12500, f"cours de 4e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES and FM.FIGURES[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["547"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["485"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


# ---------------------------------------------------------------- cours
ok(FM.I_A > FM.I_B and "$0{,}30$ A" in COURS and "$0{,}12$ A" in COURS, "cours : la résistance diminue l’intensité (0,30 → 0,12 A)")
ok(proche_(220 * 0.020, 4.4) and "$U = 220 \\times 0{,}020 = 4{,}4$ V" in COURS, "cours : 220 × 0,020 = 4,4 V")
ok(proche_(6.0 / 150, 0.040) and "$I = 6{,}0 \\div 150 = 0{,}040$ A" in COURS, "cours : 6,0 ÷ 150 = 0,040 A")
ok(proche_(9.0 / 0.045, 200) and "$R = 9{,}0 \\div 0{,}045 = 200~\\Omega$" in COURS, "cours : 9,0 ÷ 0,045 = 200 Ω")
ok(proche_(4.5 - 3.0, 1.5) and proche_(1.5 / 0.20, 7.5) and "$R = 1{,}5 \\div 0{,}20 = 7{,}5~\\Omega$" in COURS, "cours : lampe adaptée, 7,5 Ω")
ok(proche_(3.0 / 0.030, 100) and all(proche_(u, FM.R_C * i / 1000) for i, u in FM.PTS_C), "cours : caractéristique de 100 Ω")
ok(220 * 20 == 4400, "cours : contre-exemple 220 × 20 = 4 400")
ok(proche_(4.7 * 1000, 4700) and proche_(2200 / 1000, 2.2) and proche_(0.5 * 1e6, 500000), "cours : conversions")
# code des couleurs : rouge (2), rouge (2), marron (× 10) = 220 Ω ; jaune (4), violet (7), marron (× 10) = 470 Ω
CODE_ = {"rouge": 2, "jaune": 4, "violet": 7}
ok((CODE_["rouge"] * 10 + CODE_["rouge"]) * 10 == 220 and "0{,}220" in FM.FIGURES["c_ohmmetre"], "c_ohmmetre : anneaux et affichage = 220 Ω")
ok(FM.BANDES2[:3] == ("jaune", "violet", "brun") and (CODE_["jaune"] * 10 + CODE_["violet"]) * 10 == 470, "ex2 : anneaux = 470 Ω")

# ---------------------------------------------------------------- exercices
ok(FM.I1_A > FM.I1_B and proche_(FM.I1_A - FM.I1_B, 0.12), "ex1 : 0,30 − 0,18 = 0,12 A")
ok("otOrange" not in FM.FIGURES["en1_circuits"], "ex1 : lampes non allumées dans l’énoncé")
ok(proche_(0.470 * 1000, 470) and proche_(4.7 * 1000, 4700) and proche_(2200 / 1000, 2.2), "ex2 : 470 Ω, 4 700 Ω, 2,2 kΩ")
ok("470~" not in FM.FIGURES["en2_ohmmetre"], "ex2 : réponse absente de l’énoncé")
ok(proche_(FM.R4 * FM.I4, 4.4) and proche_(FM.R4 * 0.030, 6.6) and proche_(5.5 / FM.R4, 0.025), "ex4 : 4,4 V ; 6,6 V ; 25 mA")
ok(proche_(6.6 / 4.4, 1.5), "ex4 : rapport 1,5")
ok("4{,}40" not in FM.FIGURES["en4_montage"] and "?" in FM.FIGURES["en4_montage"], "ex4 : réponse absente de l’énoncé")
ok(proche_(FM.U5 / FM.I5, 120) and proche_(FM.U5 / FM.I5b, 500) and proche_(6.0 / 0.12, 50) and proche_(6.0 / 50.0, 0.12), "ex5 : 120 Ω, 500 Ω et erreurs")
ok("120~" not in FM.FIGURES["en5_mesures"], "ex5 : réponse absente de l’énoncé")
ok(all(proche_(u, FM.R6 * i / 1000) for i, u in FM.PTS6) and proche_(3.0 / 0.020, 150) and proche_(4.5 / 0.030, 150), "ex6 : 150 Ω")
ok(proche_(FM.R6 * 0.060, 9.0) and proche_(3.0 / 20, 0.15), "ex6 : 9,0 V et erreur 0,15")
ok("dashed" not in FM.FIGURES["en6_graphe"], "ex6 : pas de lecture dans l’énoncé")
UR7_ = FM.U7_G - FM.U7_D
ok(proche_(UR7_, 2.5) and proche_(UR7_ / FM.I7_D, 125) and proche_(FM.U7_G / FM.I7_D, 225), "ex7 : 2,5 V ; 125 Ω ; erreur 225 Ω")
ok(proche_(UR7_ / 100, 0.025) and round(UR7_ / 150 * 1000) == 17 and UR7_ / 150 < FM.I7_D < UR7_ / 100, "ex7 : 25 mA et 17 mA")
ok("2{,}5" not in FM.FIGURES["en7_del"], "ex7 : réponse absente de l’énoncé")
ok(all(proche_(u / (i / 1000), FM.R8) for u, i in FM.MES8 if i), "ex8 : U ÷ I = 100 Ω pour chaque mesure")
ok(proche_(9.0 / FM.R8, 0.090) and proche_(3.0 / 30, 0.1) and proche_(9.0 / 6.0, 1.5), "ex8 : 90 mA")
ok("100~" not in FM.FIGURES["en8_tableau"], "ex8 : réponse absente de l’énoncé")
ok(proche_(FM.U9 / FM.R9, 5) and proche_(FM.R9 / FM.U9, 0.2) and 3 * 5 < FM.DISJ9 < 4 * 5, "ex9 : 5 A ; 15 A < 16 A < 20 A")
ok("5$ A" not in FM.FIGURES["en9_radiateur"], "ex9 : réponse absente de l’énoncé")
ok(proche_(FM.U10 / FM.R10_M, 0.115) and proche_(FM.U10 / FM.R10_S, 0.0046), "ex10 : 115 mA et 4,6 mA")
ok(proche_(115 / 4.6, 25) and 3.5 < 115 / FM.SEUIL10 < 4, "ex10 : 25 fois plus ; presque 4 fois le seuil")
ok("115$" not in FM.FIGURES["en10_danger"], "ex10 : réponse absente de l’énoncé")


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
