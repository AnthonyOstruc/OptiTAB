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


# ================================================================ contrôles propres à la notion 534
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig534", ICI / "figures" / "figures.py")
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
ok(all(n in FM.FIGURES for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in PLAN_["exercices"].values() for n in v), "texte de remplacement pour chaque figure")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e (notion de 3e)")
ok(re.search(r"\b(O_?2|N_?2|CO_?2)\b", TOUT.replace("\\ce", "")) is None, "pas de formules chimiques avant le chapitre « atomes »")

# ---------------------------------------------------------------- modèles
ok(FM.COMPTES["c_modele_air"] == (12, 3), "cours : 12 + 3 molécules (4 pour 1)")
ok(FM.COMPTES["ex1_cor2"] == (8, 2) and FM.COMPTES["en3_C"] == (8, 2) and FM.COMPTES["en3_D"] == (5, 5), "ex1, ex3 : nombres de molécules")
ok(FM.COMPTES["c_pression"] == (8, 8) and FM.COMPTES["ex4_cor2"] == (8, 8), "seringues : mêmes 8 molécules avant / après")
ok(FM.COMPTES["ex9_dedans_71"] == FM.COMPTES["ex9_dedans_72"] == 6, "ex9 : les mêmes 6 molécules dans le sachet")
ok(FM.COMPTES["ex9_dehors_71"] > FM.COMPTES["ex9_dehors_72"], "ex9 : moins de molécules dehors en altitude")
ok(FM.COMPTES["ex9_sachet_72"] > FM.COMPTES["ex9_sachet_71"], "ex9 : le sachet est plus gros en altitude")
egal(FM.COMPTES["c_modele_air"][0] / FM.COMPTES["c_modele_air"][1], 4, 0, "4 pour 1")
egal(78 / 21, 3.7, 1, "78 % est environ 4 fois 21 %")

# ---------------------------------------------------------------- cours
egal(5 * 21 / 100, 1.05, 2, "cours : 1,05 L de dioxygène")
egal(5 * 78 / 100, 3.9, 1, "cours : 3,9 L de diazote")
egal(FM.M2_AP, 603.6, 1, "cours : 603,6 g")
egal((FM.M2_AP - FM.M2_AV) / FM.V2_AJOUT, 1.2, 1, "cours : 1,2 g par litre")
egal(30000 * 1.2 / 1000, 36, 0, "cours : 36 kg d’air dans 30 m³")
egal(2.5 * 1000, 2500, 0, "cours : 2,5 bar = 2 500 hPa")
egal(1.204, FM.L_AIR, 1, "air sec à 20 °C et 1 013 hPa : 1,204 g/L")
ok([a for a, _, _ in FM.ALT] == [0, 2000, 4808, 8849], "altitudes")
for h_, p_ in ((2000, 795), (4808, 553)):
    ok(abs(dict((a, b) for a, b, _ in FM.ALT)[h_] - p_) <= 10, f"pression à {h_} m proche de l’atmosphère type")
ok(abs(dict((a, b) for a, b, _ in FM.ALT)[8849] - 333) <= 10, "Everest : environ 330 hPa (mesures)")
ok(FM.O2_SOL[2] == (20, 9.1) and FM.O2_SOL[0] == (0, 14.6), "cours : 9,1 et 14,6 mg/L")

# ---------------------------------------------------------------- ex1
egal(FM.V_SALLE, 200, 0, "ex1 : 200 m³")
ok(FM.V1 == {"diazote": 156.0, "dioxygène": 42.0, "autres": 2.0}, "ex1 : 156, 42, 2 m³")
egal(sum(FM.V1.values()), 200, 0, "ex1 : somme 200")
egal(10 * 78 / 100, 7.8, 1, "ex1 : 7,8 ≈ 8")
egal(10 * 21 / 100, 2.1, 1, "ex1 : 2,1 ≈ 2")

# ---------------------------------------------------------------- ex2
egal(FM.M2E_AP, 263.0, 1, "ex2 : 263,0 g")
egal(FM.M2E_AP - FM.M2E_AV, 3.0, 1, "ex2 : 3,0 g")
egal((FM.M2E_AP - FM.M2E_AV) / FM.V2E, 1.2, 1, "ex2 : 1,2 g/L")
egal(FM.M_SALLE, 240, 0, "ex2 : 240 kg")
ok("? g" in FM.FIGURES["en2_ballon"] and "263" not in FM.FIGURES["en2_ballon"], "ex2 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- ex4
ok(all(v * p == 60000 for v, p in zip(FM.V4, FM.P4)), "ex4 : p × V = 60 000")
egal(60000 / 20, 3000, 0, "ex4 : 3 000 hPa à 20 mL")
egal(FM.P4[-1] / FM.P4[0], 2, 0, "ex4 : pression doublée")
ok("1\\,000$ hPa" in FM.FIGURES["en4_seringue"] and "2\\,000" not in FM.FIGURES["en4_seringue"], "ex4 : énoncé sans les réponses")

# ---------------------------------------------------------------- ex5
egal(FM.P5_BAR * 1000, 3500, 0, "ex5 : 3 500 hPa")
egal(3500 / 1013, 3.5, 1, "ex5 : 3,5 fois")
egal(FM.V5_POMPE * FM.L_AIR, 6.0, 1, "ex5 : 6,0 g")
ok("3\\,500" not in FM.FIGURES["en5_pneu"] and "3\\,500" in FM.FIGURES["ex5_cor"], "ex5 : conversion seulement dans le corrigé")

# ---------------------------------------------------------------- ex6
egal(FM.M6_AV - FM.M6_AP, 0.22, 2, "ex6 : 0,22 g")
egal((FM.M6_AV - FM.M6_AP) / (FM.V6 / 1000), 1.22, 2, "ex6 : 1,22 g/L")
ok("$180$ mL de gaz" in FM.FIGURES["ex6_cor"] and "mL de gaz" not in FM.FIGURES["en6_recueil"], "ex6 : lecture absente de l’énoncé")
egal(2.75 - FM.V6 * 2.0 / 250, 1.31, 2, "ex6 : niveau tracé à 180 mL")

# ---------------------------------------------------------------- ex7
egal(FM.interp(FM.CO2_SOL, 5), 2.835, 3, "ex7 : 2,8 g/L à 5 °C")
egal(FM.interp(FM.CO2_SOL, 30), 1.26, 2, "ex7 : 1,3 g/L à 30 °C")
egal(2.8 / 1.3, 2.2, 1, "ex7 : 2,2 fois")
egal(1.5 * 2.8, 4.2, 1, "ex7 : 4,2 g")
ok(all(a[1] > b[1] for a, b in zip(FM.CO2_SOL, FM.CO2_SOL[1:])), "ex7 : solubilité décroissante")

# ---------------------------------------------------------------- ex8
egal(FM.V8_AQUA * 9.1, 546, 0, "ex8 : 546 mg")
egal(FM.T8_LIMITE, 35, 0, "ex8 : 35 °C")
ok("$35$ °C" in FM.FIGURES["ex8_cor"] and "35" not in FM.FIGURES["en8_courbe"], "ex8 : réponse absente de l’énoncé")

# ---------------------------------------------------------------- ex9
egal(FM.P9_HAUT / FM.P9_BAS * 100, 79, 0, "ex9 : 79 %")
egal(1.2 * FM.P9_HAUT / FM.P9_BAS, 0.95, 2, "ex9 : 0,95 g par litre")

# ---------------------------------------------------------------- ex10
egal(FM.V10_RESP * FM.F10, 7.5, 1, "ex10 : 7,5 L/min")
egal(7.5 * (FM.O2_IN - FM.O2_EX) / 100, 0.375, 3, "ex10 : 0,375 L de dioxygène")
egal(7.5 * FM.CO2_EX / 100, 0.3, 1, "ex10 : 0,3 L de dioxyde de carbone par minute")
egal(0.3 * 60 * FM.N10, 540, 0, "ex10 : 540 L")
egal(0.54 / FM.V_SALLE * 100, 0.27, 2, "ex10 : +0,27 %")
egal(0.27 / 0.04, 6.75, 2, "ex10 : près de 7 fois")
ok("se trouble" in FM.FIGURES["ex10_cor"] and "trouble" not in FM.FIGURES["en10_chaux"], "ex10 : résultat absent de l’énoncé")

egal(1.204 * 293.15 / 373.15, 0.95, 2, "cours : air à 100 °C : 0,95 g par litre")
ok("$200$ bar" in COURS and r"$1\,030$ hPa" in COURS and "$980$ hPa" in COURS, "cours : valeurs plongée et météo")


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
