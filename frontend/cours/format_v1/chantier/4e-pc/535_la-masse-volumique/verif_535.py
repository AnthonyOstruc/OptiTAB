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


# ================================================================ contrôles propres à la notion 535
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig535", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
R_ = FM.RHO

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
ok(all(n in PLAN_["alt"] for v in PLAN_["exercices"].values() for n in v), "texte de remplacement pour chaque figure")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e")

# ---------------------------------------------------------------- cours
for m_, masse_ in (("bois de pin", 4.0), ("aluminium", 21.6), ("fer", 63.2)):
    egal(R_[m_] * FM.V_CUBE_C, masse_, 1, f"cours : cube de {m_}")
egal(FM.M_ETH_C, 39.5, 1, "cours : 39,5 g d’éthanol")
egal(39.5 / 50, 0.79, 2, "cours : 0,79 g/mL")
egal(FM.M_CAILLOU / (FM.V2_C - FM.V1_C), 2.7, 1, "cours : caillou 2,7 g/cm³")
egal(0.92 * 2, 1.84, 2, "cours : 1,84 kg d’huile")
egal(1 / 0.79, 1.27, 2, "cours : 1,27 L pour 1 kg d’éthanol")
egal(2.7 * 1000, 2700, 0, "cours : 2 700 kg/m³")
egal(1.2 / 1000, 0.0012, 4, "cours : air 0,0012 g/cm³")
egal(1.0 / 0.0012, 833, 0, "cours : presque mille fois moins que l’eau")
egal(20 * 2.7, 54, 0, "cours : 20 cm³ d’aluminium : 54 g")
egal(R_["liège"] * 100, 24, 0, "cours : liège immergé à 24 %")
egal(R_["glace"] * 100, 92, 0, "cours : glaçon immergé à 92 %")
ok(R_["miel"] > R_["eau"] > R_["huile"] > 0.24, "colonne : ordre des couches")
ok(R_["huile"] < 0.95 < R_["eau"], "colonne : le plastique entre l’huile et l’eau")
egal((0.95 - 0.92) / (1.0 - 0.92), 0.375, 3, "colonne : 37,5 % du plastique dans l’eau")
for nom_, valeur_ in (("liège", 0.24), ("aluminium", 2.7), ("fer", 7.9), ("cuivre", 8.9), ("plomb", 11.3), ("or", 19.3)):
    ok(abs(R_[nom_] - valeur_) < 1e-9, f"table : {nom_}")

# ---------------------------------------------------------------- ex1
egal(FM.V1, 27, 0, "ex1 : 27 cm³")
egal(FM.M1["A"] / 27, 2.7, 1, "ex1 : A 2,7")
egal(FM.M1["B"] / 27, 8.9, 1, "ex1 : B 8,9")
egal(FM.M1["C"] / 27, 0.24, 2, "ex1 : C 0,24")
egal(7.9 * 27, 213.3, 1, "ex1 : 213,3 g de fer")
ok("g/cm³" not in FM.FIGURES["en1_cubes"] and "aluminium" not in FM.FIGURES["en1_cubes"], "ex1 : énoncé sans les réponses")

# ---------------------------------------------------------------- ex2
egal(FM.M2_H, 36.8, 1, "ex2 : 36,8 g")
egal(FM.M2_H / FM.V2_H, 0.92, 2, "ex2 : 0,92 g/mL")
ok("étape" not in FM.FIGURES["en2_huile"], "ex2 : ordre absent de l’énoncé")

# ---------------------------------------------------------------- ex3
egal(1.15 * 200, 230, 0, "ex3 : 230 g")
egal(FM.RHO_OEUF / FM.RHO_SALEE, 0.90, 2, "ex3 : 90 % immergé")
egal(1.0 / FM.RHO_MORTE, 0.81, 2, "ex3 : environ 80 % du corps immergé")
ok(FM.RHO_OEUF > 1.0 and FM.RHO_OEUF < FM.RHO_SALEE, "ex3 : l’œuf coule dans l’eau douce, flotte dans l’eau salée")

# ---------------------------------------------------------------- ex4
egal(FM.V4_2 - FM.V4_1, 10, 0, "ex4 : 10 cm³")
egal(FM.M4 / 10, 7.9, 1, "ex4 : 7,9 g/cm³")
egal(7.9 * 1000, 7900, 0, "ex4 : 7 900 kg/m³")

# ---------------------------------------------------------------- ex5
ok(all(abs(m - 1.26 * v) < 0.06 for v, m in zip(FM.V5, FM.M5)), "ex5 : points sur la droite 1,26 V")
egal(1.26 * 40, 50.4, 1, "ex5 : 50,4 g")
egal(1.26 * 250, 315, 0, "ex5 : 315 g")
egal(1000 / 1.26, 794, 0, "ex5 : 794 mL")
ok("50{,}4" not in FM.FIGURES["en5_graphe"], "ex5 : lecture absente de l’énoncé")

# ---------------------------------------------------------------- ex6
egal(FM.V6, 48, 0, "ex6 : 48 cm³")
egal(FM.M6_FAUX / FM.V6, 11.4, 1, "ex6 : 11,4 g/cm³")
egal(19.3 * 48, 926.4, 1, "ex6 : 926 g d’or")
ok(abs(FM.M6_FAUX / FM.V6 - R_["plomb"]) < 0.1, "ex6 : proche du plomb")

# ---------------------------------------------------------------- ex7
egal(100 * 1.4 + 100 * 1.0 + 100 * 0.92, 332, 0, "ex7 : 332 g")
ok(2.5 > R_["miel"], "ex7 : la bille de verre va au fond")

# ---------------------------------------------------------------- ex8
egal(0.92 / 1.03, 0.89, 2, "ex8 : 89 %")
egal(FM.COMPTES["iceberg"], 0.893, 3, "ex8 : surface de l’iceberg sous l’eau conforme")
egal(20000 * 10, 200000, 0, "ex8 : 200 000 m³")
egal(920 * 200000 / 1000, 184000, 0, "ex8 : 184 000 t")
egal(1 - 0.92 / 1.03, 0.107, 3, "ex8 : environ 10 % visible")

# ---------------------------------------------------------------- ex9
egal(30 * 1000 * 0.75, 22500, 0, "ex9 : 22 500 kg d’essence")
egal(30 * 1000 * 1.03, 30900, 0, "ex9 : 30 900 kg de lait")
egal(25000 / 1.03, 24272, 0, "ex9 : 24 272 L")
egal(FM.V9_LAIT_MAX, 24.2, 1, "ex9 : 24,2 m³")

# ---------------------------------------------------------------- ex10
egal(FM.V10_BLOC, 0.25, 2, "ex10 : 0,25 m³")
egal(FM.RHO10_BATEAU, 400, 0, "ex10 : 400 kg/m³")
egal(400 / 1000, 0.4, 1, "ex10 : 40 %")

# ---------------------------------------------------------------- ajouts du cours et des corrigés
egal(1.03 * 24200, 24926, 0, "ex9 : vérification 24 926 kg")
egal(FM.V10_BLOC ** (1 / 3) * 100, 63, 0, "ex10 : cube de 63 cm")
egal(0.4 * 5, 2, 0, "ex10 : 2 m³ immergés")
egal(1.15 * 200 - 200, 30, 0, "ex3 : 30 g de sel")
egal(72.9 * 7.9 / 2.7, 213.3, 1, "ex1 : environ trois fois plus")
egal(54 / 20, 2.7, 1, "cours : lecture graphique 2,7")
egal(0.166, 0.17, 2, "cours : hélium 0,17 g/L")
egal(0.958, 0.96, 2, "cours : eau à 100 °C : 0,96 g/cm³")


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
