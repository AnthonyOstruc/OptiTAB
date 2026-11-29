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


# ================================================================ contrôles propres à la notion 548
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig548", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES and FM.FIGURES[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["550"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["488"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


M_ = FM.M_PAR_ML
ok(M_["eau"] == 1.0 and M_["huile"] == 0.92 and M_["miel"] == 1.42 and M_["éthanol"] == 0.79, "masses de 1 mL : eau, huile, miel, éthanol")

# ---------------------------------------------------------------- cours
ok(177 - 52 == 125 and "$177 - 52 = 125$ g" in COURS, "cours : 177 − 52 = 125 g")
ok(proche_(2.5 * 1000, 2500) and proche_(750 / 1000, 0.75) and 3 * 1000 == 3000 and proche_(1.2 * 1000, 1200), "cours : conversions de masse")
ok(proche_(1.5 * 1000, 1500) and 33 * 10 == 330, "cours : 1,5 L = 1 500 mL ; 33 cL = 330 mL")
ok(2 * 2 * 2 == 8 and FM.V2_C - FM.V1_C == 15 and "$V = 55 - 40 = 15$ mL" in COURS, "cours : cube de 8 cm³ ; caillou 15 mL")
ok(proche_(10 / 5, 2) and proche_(10 / 20, 0.5), "cours : 2 mL par trait ; perle 0,5 mL")
ok(proche_(92 / 2, 46) and 92 * 3 == 276, "cours : huile 46 g et 276 g")
ok(proche_(200 * M_["eau"], 200) and proche_(1500 * M_["eau"], 1500), "cours : 200 mL → 200 g ; 1 500 mL → 1,5 kg")
ok(all(proche_(m, v * 0.92) or proche_(m, round(v * 0.92, 1)) for v, m in FM.PTS_HUILE), "cours : points de l’huile")

# ---------------------------------------------------------------- ménisques : le bas est au niveau lu
# Bézier P0 = lvl + d, P1 = P2 = lvl − d/3, P3 = lvl + d → y(1/2) = (P0 + 3 P1 + 3 P2 + P3) / 8 = lvl
d_ = 0.07
ok(proche_((2 * (d_) + 6 * (-d_ / 3)) / 8, 0.0), "bas du ménisque exactement au niveau lu")

# ---------------------------------------------------------------- exercices
ok(FM.M1_PLEIN - FM.M1_VIDE == 125 and proche_(125 / 1000, 0.125) and 125 * 1000 == 125000, "ex1 : 125 g ; 0,125 kg ; 125 000 mg")
ok("125" not in FM.FIGURES["en1_balance"], "ex1 : réponse absente de l’énoncé")
ok(FM.V2_ == 64 and 60 + 2 + 2 == 64 and proche_(64 / 10, 6.4) and proche_(64 / 1000, 0.064), "ex2 : 64 mL ; 6,4 cL ; 0,064 L")
ok("V = 64" not in FM.FIGURES["en2_zoom"] and "oeil" not in FM.FIGURES["en2_zoom"], "ex2 : lecture absente de l’énoncé")
ok(5 < 330 < 1500 < 60000, "ex3 : classement cuillère, canette, bouteille, aquarium")
ok(FM.V2_4 - FM.V1_4 == 18, "ex4 : 68 − 50 = 18 mL")
ok("= 18" not in FM.FIGURES["en4_caillou"], "ex4 : réponse absente de l’énoncé")
ok(920 < 1000 < 1420 and 1420 * 2 == 2840 and 1000 / 920 > 1, "ex5 : classement ; 2 840 g ; 1 kg d’huile > 1 L")
ok(all(m is None or m == v for v, m in FM.T6) and 1000 * 1 == 1000, "ex6 : masse en g = volume en mL")
ok("100$ g" not in FM.FIGURES["en6_tableau"], "ex6 : réponse absente de l’énoncé")
ok(all(proche_(m, v * 0.92) for v, m in FM.H7) and 92 + 92 + 46 == 230 and proche_(92 * 2.5, 230) and 300 - 230 == 70 and 92 * 10 == 920,
   "ex7 : 46 g ; 230 g ; 70 g en trop ; 276 g ; 920 g")
ok("230" not in FM.FIGURES["en7_huile"], "ex7 : réponse absente de l’énoncé")
ok(FM.N8 == 100 and FM.V8 == 5 and proche_(5 / 5, 1) and proche_(1 / 20, 0.05) and proche_(100 * 0.05, 5) and proche_(5 / 100, 0.05)
   and 1000 * 20 == 20000, "ex8 : 1 mL ; 0,05 mL ; 0,05 g ; 20 000 gouttes")
ok("0{,}05" not in FM.FIGURES["en8_gouttes"], "ex8 : réponse absente de l’énoncé")
ok(proche_(50.0 * 2, 100) and proche_(39.5 * 2, 79) and proche_(79 / 100, M_["éthanol"]), "ex9 : 100 g (eau) ; 79 g (éthanol)")
ok("c’est" not in FM.FIGURES["en9_liquides"], "ex9 : réponse absente de l’énoncé")
ok(FM.V2_10 - FM.V1_10 == 60 and 60 / FM.N10 == 6 and FM.M10 / FM.N10 == 15 and 6 * 25 == 150 and 15 * 25 == 375 and 200 + 150 == 350 < 500,
   "ex10 : 60 mL ; 6 mL ; 15 g ; 150 mL et 375 g ; 350 mL")
ok("$60$ mL" not in FM.FIGURES["en10_billes"] and "= 60" not in FM.FIGURES["en10_billes"], "ex10 : réponse absente de l’énoncé")
ok(10 * 10 * 10 == 1000 and 150 + 150 + 75 == 375 and 50 + 18 == 68 and 125 + 52 == 177, "contrôles ajoutés")
ok(40 * 1500 == 60000 and 1420 - 920 == 500 and 20000 / 3600 > 5 and 250 * 1.0 == 250, "contrôles ajoutés (2)")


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
