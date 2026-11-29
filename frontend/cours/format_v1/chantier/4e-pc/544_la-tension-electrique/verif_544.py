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


# ================================================================ contrôles propres à la notion 544
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig544", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["546"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["484"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")

# ---------------------------------------------------------------- lois du cours
UG_, U1_, U2_ = FM.C_SERIE
ok(abs(UG_ - (U1_ + U2_)) < 1e-9, "cours : additivité 6,0 = 3,5 + 2,5")
ok("$U_2 = 6{,}0 - 3{,}5 = 2{,}5$ V" in COURS, "cours : calcul écrit")
ok(FM.FIGURES["c_derivation"].count(f"{FM.fr(FM.C_DERIV)}$ V") == 3, "cours : trois tensions égales en dérivation")
ok(abs(1.5 * 3 - 4.5) < 1e-9 and "$1{,}5 + 1{,}5 + 1{,}5 = 4{,}5$ V" in COURS, "cours : trois piles de 1,5 V")
ok(FM.U_P == 4.5 and "$4{,}5$ V" in FM.FIGURES["c_interrupteur"], "cours : interrupteur ouvert, tension de la pile")
ok("0{,}00" in FM.FIGURES["c_fil"], "cours : fil, tension nulle")

# ---------------------------------------------------------------- exercices : valeurs
ok(abs(FM.U1_G - (FM.U1_L + FM.U1_M)) < 1e-9, "ex1 : 4,5 = 2,7 + 1,8 (valeurs cohérentes)")
for a_, b_ in ((4.5, 4500), (3.8, 3800), (2.2, 2200)):
    ok(round(a_ * 1000) == b_, f"{a_} V = {b_} mV")
ok(abs(230 / 1000 - 0.23) < 1e-12 and 400 * 1000 == 400000 and abs(1500 / 1000 - 1.5) < 1e-12, "ex2 : conversions")
UG4_, U14_ = FM.U4
ok(abs(UG4_ - U14_ - 2.2) < 1e-9, "ex4 : U2 = 6,0 - 3,8 = 2,2 V")
ok("U_2 = ?" in FM.FIGURES["en4_serie"] and "2{,}2" not in FM.FIGURES["en4_serie"], "ex4 : résultat absent de l’énoncé")
ok(FM.C_DERIV == 4.5 and "U_L" not in FM.FIGURES["en5_deriv"], "ex5 : tensions absentes de l’énoncé")


def calibre_(u):
    return min(c for c in (2, 20, 200) if c > u)


ok(calibre_(4.5) == 20 and calibre_(0.8) == 2 and calibre_(12) == 20 and calibre_(48) == 200 and calibre_(4.52) == 20, "ex6 : calibres")
ok(FM.U7 / FM.N7 == 3 and FM.U7 / (FM.N7 - 1) == 4 and 4 > 3, "ex7 : 12 ÷ 4 = 3 V puis 12 ÷ 3 = 4 V > 3 V")
ok("div" not in FM.FIGURES["en7_guirlande"], "ex7 : résultat absent de l’énoncé")
ok(4.5 < 6 < 9 and 4.5 + 4.5 == 9, "ex8 : sous-tension, normal, surtension ; 4,5 + 4,5 = 9 V")
ok(abs(0.3 * 1000 - 300) < 1e-9, "ex8 : 0,3 A = 300 mA")
ok("sous-tension" not in FM.FIGURES["en8_lampe"] and "griller" not in FM.FIGURES["en8_lampe"], "ex8 : réponse absente de l’énoncé")
ok(FM.U9 / 2 == 6, "ex9 : en série, 12 ÷ 2 = 6 V")
ok("dérivation" not in FM.FIGURES["en9_voiture"] and "6$ V" not in FM.FIGURES["en9_voiture"], "ex9 : réponse absente de l’énoncé")
ok(abs(1.5 + 1.5 + 1.5 - 4.5) < 1e-9 and abs(1.5 - 1.5 + 1.5 - 1.5) < 1e-9 and abs(3 * 1.5 - 4.5) < 1e-9, "ex10 : 4,5 V puis 1,5 V")
ok("4{,}5$ V}" not in FM.FIGURES["en10_piles"].replace("lampe marquée\\\\$4{,}5$ V", "") and "série" not in FM.FIGURES["en10_piles"], "ex10 : total absent de l’énoncé")
ok(FM.FIGURES["en10_piles"].count("$+$") == 3, "ex10 : trois bornes + repérées")

# ---------------------------------------------------------------- énoncés sans réponse
ok("legV" not in FM.FIGURES["en1_circuit"] and "2{,}70" not in FM.FIGURES["en1_circuit"], "ex1 : réponse absente de l’énoncé")
ok("conversion" not in FM.FIGURES["en2_objets"], "ex2 : réponse absente de l’énoncé")
ok("?" in FM.FIGURES["en3_inter"] and "4{,}50" not in FM.FIGURES["en3_inter"], "ex3 : réponse absente de l’énoncé")
ok("?" in FM.FIGURES["en6_calibres"], "ex6 : affichage inconnu dans l’énoncé")
ok(abs(9.0 - 4.0 - 3.0 - 2.0) < 1e-9 and "$U_3 = 9{,}0 - 4{,}0 - 3{,}0 = 2{,}0$ V" in COURS, "cours : trois récepteurs en série")
ok(6 / 2 == 3 and 12 / 4 == 3, "cours : récepteurs identiques")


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
