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


# ================================================================ contrôles propres à la notion 547
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math
import json as js_

spec_ = importlib.util.spec_from_file_location("fig547", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["549"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["487"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")
ok("Type brevet" not in TOUT, "pas de « Type brevet » avant la 3e")


def proche_(a, b, tol=1e-9):
    return abs(a - b) < tol


C_ = FM.C_LUM
AN_ = 365 * 24 * 3600
AL_ = C_ * AN_
ok(C_ == 300000 and AN_ == 31536000 and AL_ == 9460800000000, "1 an = 31 536 000 s ; 1 a.l. = 9 460 800 000 000 km")
ok(round(AL_ / 1e12, 2) == 9.46, "1 a.l. ≈ 9,46 × 10^12 km")

# ---------------------------------------------------------------- cours
ok(proche_(FM.D_SOLEIL / C_, 500) and 8 * 60 + 20 == 500, "cours : Soleil 500 s = 8 min 20 s")
ok(proche_(FM.D_LUNE / C_, 1.28) and proche_(FM.D_LUNE * 1000, 3.84e8), "cours : Lune 1,28 s ; 3,84 × 10^8 m")
ok(300000000 / 340 > 800000, "cours : près d’un million de fois plus rapide que le son")
ok(round(4.2 * 9.46, 1) == 39.7 and round(4.2 * 9.46 / 10) == 4, "cours : Proxima ≈ 4 × 10^13 km")
ok(2026 - 8.6 > 2017 and 2026 - 8.6 < 2018, "cours / ex8 : lumière de Sirius partie vers 2017")

# ---------------------------------------------------------------- ombre : rayons tangents calculés
S_, Cb_, r_ = (0.0, 1.2), (2.8, 1.2), 0.55
a_ = math.asin(r_ / math.hypot(Cb_[0] - S_[0], Cb_[1] - S_[1]))
ok(0.15 < a_ < 0.25, "c_ombre : demi-angle du cône d’ombre cohérent")
a2_ = math.asin(r_ / 2.0)
ok(a2_ > a_, "lampe plus proche : rayons plus écartés, ombre plus grande")

# ---------------------------------------------------------------- exercices
ok([n for n, src in FM.OBJ1 if src].__len__() == 4 and [i + 1 for i, (n, src) in enumerate(FM.OBJ1) if not src] == [2, 4], "ex1 : sources 1, 3, 5, 6 ; diffusants 2, 4")
ok("rayon" not in FM.FIGURES["en2_lune"], "ex2 : aucun rayon dans l’énoncé")
ok("rayon" not in FM.FIGURES["en3_cartons"], "ex3 : aucun rayon dans l’énoncé")
ok(round(FM.D_SOLEIL / FM.D_LUNE) == 391 or round(FM.D_SOLEIL / FM.D_LUNE, -1) == 390, "ex4 : Soleil environ 390 fois plus loin")
ok("1{,}28" not in FM.FIGURES["en4_distances"] and "500" not in FM.FIGURES["en4_distances"], "ex4 : réponse absente de l’énoncé")
ok("ombre" not in FM.FIGURES["en5_ombre"], "ex5 : ombres absentes de l’énoncé")
ok(60 * 60 == 3600 and 3600 * 24 == 86400 and 86400 * 365 == 31536000, "ex6 : 3 600 ; 86 400 ; 31 536 000 s")
ok(proche_(4.2 * 9.46, 39.732) and round(4.2 * 9.46 / 10, 2) == 3.97, "ex6 : Proxima 3,97 × 10^13 km")
ok(proche_(C_ * FM.T7, 768000) and proche_(C_ * FM.T7 / 2, 384000) and proche_(C_ * FM.T7 / 2, FM.D_LUNE), "ex7 : 768 000 km ; 384 000 km")
ok(proche_(FM.T7 / 2, 1.28), "ex7 : aller seul 1,28 s")
ok("384" not in FM.FIGURES["en7_laser"], "ex7 : réponse absente de l’énoncé")
ok(round(8.6 * 9.46, 1) == 81.4 and round(8.6 * 9.46 / 10, 2) == 8.14, "ex8 : Sirius 8,14 × 10^13 km")
ok("ultraviolet" not in FM.FIGURES["en9_spectre"] and "infrarouge" not in FM.FIGURES["en9_spectre"], "ex9 : noms absents de l’énoncé")
ok(proche_(FM.D10 / C_, 750) and 12 * 60 + 30 == 750 and proche_(750 / 60, 12.5), "ex10 : 750 s = 12 min 30 s")
ok(2 * 750 == 1500 and 1500 / 60 == 25, "ex10 : aller-retour 25 min")
ok(round(FM.D_LUNE / C_, 1) == 1.3 and round(2 * FM.D_LUNE / C_, 1) == 2.6, "ex10 : Lune 1,3 s ; 2,6 s")
ok("750" not in FM.FIGURES["en10_mars"], "ex10 : réponse absente de l’énoncé")
ok(300000 / 40000 > 7, "ex4 : plus de 7 fois le tour de la Terre en une seconde")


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
