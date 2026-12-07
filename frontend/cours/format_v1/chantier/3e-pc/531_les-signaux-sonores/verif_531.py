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
EXOS_GARDES = (ICI / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT[0].read_text(encoding="utf-8") if _AVANT else EXOS_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", EXOS_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in EXOS for b in _BLOCS_GARDES), \
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"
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


# ================================================================ contrôles propres à la notion 531
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig531", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
VA, VE, C = FM.V_AIR, FM.V_EAU, 3e8

# ---------------------------------------------------------------- données des figures
ok((VA, VE) == (340, 1500), "vitesses du son")
ok(FM.T_C == 2.5 and FM.F1 == 440 and FM.T4 == 6.0 and FM.T5 == (4.0, 1.0), "figures cours, ex1, ex4, ex5")
ok(FM.D6 == (3.0, 40.0) and FM.SEUIL6 == 0.10, "ex6")
ok([v for _, v, _ in FM.NIVEAUX7] == [80, 103, 78] and (FM.SEUIL_DANGER, FM.SEUIL_DOULEUR) == (85, 120), "ex7")
ok((FM.F8, FM.T8, FM.ALERTE8) == (40000, 0.0030, 0.30), "ex8")
ok((FM.T9_BANC, FM.T9_FOND) == (0.040, 0.12) and (FM.F10, FM.T10) == (100000, 0.020), "ex9, ex10")
ok((FM.D11, FM.L11, FM.P11, FM.H11) == (170.0, 105, 10.0, 3.0), "ex11")
ok((FM.F12, FM.T12_EAU, FM.M12) == (20, 20.0, 150000.0), "ex12")
ok([f for f, _ in FM.SONS3] == [15, 120, 440, 3500, 50000, 120000], "ex3")
ok([v for _, v, _ in FM.NIVEAUX_C] == [30, 60, 75, 105, 130], "cours : niveaux")

# ---------------------------------------------------------------- cours
egal(VA * 6, 2040, 0, "cours : orage 2 040 m")
egal(1000 / VA, 3, 0, "cours : 3 s par km")
ok(800000 < C / VA < 1e6, "cours : presque un million de fois")
egal(40 / VA, 0.12, 2, "cours : départ 0,12 s")
egal(1 / 0.0025, 400, 0, "cours : 400 Hz")
egal(1 / (FM.T_C / 1000), 400, 0, "cours : figure 400 Hz")
egal(25 * 1000, 25000, 0, "cours : 25 kHz")
egal(VE * 0.060 / 2, 45, 0, "cours : sonar 45 m")
egal(FM.PROF_C, 45, 0, "cours : profondeur de la figure")
egal(80 + 3, 83, 0, "cours : deux sources de 80 dB")
egal(1 / 1000 * 1000, 1, 0, "cours : 1 ms")
egal(VA * 2 / 2, 340, 0, "cours : falaise 340 m")

# ---------------------------------------------------------------- ex1
egal(1 / FM.F1 * 1000, 2.3, 1, "ex1 : 2,3 ms")
ok(20 < FM.F1 < 20000, "ex1 : audible")

# ---------------------------------------------------------------- ex3
egal(3.5 * 1000, 3500, 0, "ex3 : 3 500 Hz")
ok([f < 20 for f, _ in FM.SONS3] == [True] + [False] * 5, "ex3 : un infrason")
ok([f > 20000 for f, _ in FM.SONS3] == [False] * 4 + [True] * 2, "ex3 : deux ultrasons")
ok(50000 > 45000 > 25000 > 20000, "ex3 : chien")

# ---------------------------------------------------------------- ex4
egal(VA * FM.T4, 2040, 0, "ex4 : 2 040 m")
egal(2040 / C * 1e6, 6.8, 1, "ex4 : 6,8 µs")
egal(VA * 3, 1020, 0, "ex4 : 1 020 m")
egal(1000 / VA, 2.9, 1, "ex4 : 2,9 s")

# ---------------------------------------------------------------- ex5
egal(1 / (FM.T5[0] / 1000), 250, 0, "ex5 : 250 Hz")
egal(1 / (FM.T5[1] / 1000), 1000, 0, "ex5 : 1 000 Hz")
egal(1 / 50000 * 1e6, 20, 0, "ex5 : 20 µs")

# ---------------------------------------------------------------- ex6
egal(FM.D6[0] / VA, 0.009, 3, "ex6 : 0,009 s")
egal(FM.D6[1] / VA, 0.12, 2, "ex6 : 0,12 s")
egal(FM.D6[1] / VA, 0.118, 3, "ex6 : 0,118 s")
egal((FM.D6[1] - FM.D6[0]) / VA, 0.11, 2, "ex6 : écart 0,11 s")
ok((FM.D6[1] - FM.D6[0]) / VA > FM.SEUIL6, "ex6 : écart supérieur à 0,100 s")
egal(1 / VA, 0.003, 3, "ex6 : 0,003 s")
ok(10 < (FM.D6[1] / VA) / (FM.D6[0] / VA) < 14, "ex6 : plus de dix fois")

# ---------------------------------------------------------------- ex7
egal((103 - 85) / 3, 6, 0, "ex7 : 6 paliers")
egal(8 * 60 / 2 ** 6, 7.5, 1, "ex7 : 7,5 min")
egal(103 - 25, 78, 0, "ex7 : 78 dB")

# ---------------------------------------------------------------- ex8
egal(1 / FM.F8 * 1e6, 25, 0, "ex8 : 25 µs")
egal(VA * FM.T8 / 2, 0.51, 2, "ex8 : 0,51 m")
egal(2 * FM.ALERTE8 / VA * 1000, 1.8, 1, "ex8 : 1,8 ms")
egal(VA * 3.0 / 2, 510, 0, "ex8 : erreur 510")

# ---------------------------------------------------------------- ex9
egal(VE * FM.T9_BANC / 2, 30, 0, "ex9 : 30 m")
egal(VE * FM.T9_FOND / 2, 90, 0, "ex9 : 90 m")
egal(VA * FM.T9_FOND / 2, 20.4, 1, "ex9 : erreur 20,4 m")
egal(90 / 20.4, 4.4, 1, "ex9 : 4,4 fois")
egal(2 * 120 / VE, 0.16, 2, "ex9 : 0,16 s")
egal(120 / VE, 0.08, 2, "ex9 : 0,08 s")
ok(VE / VA > 4, "ex9 : plus de quatre fois")

# ---------------------------------------------------------------- ex10
egal(1 / FM.F10 * 1e6, 10, 0, "ex10 : 10 µs")
egal(VE * FM.T10 / 2, 15, 0, "ex10 : 15 m")
egal(VE * 20 / 2, 15000, 0, "ex10 : erreur 15 000 m")
egal(2 * 30 / VE, 0.040, 3, "ex10 : 40 ms")

# ---------------------------------------------------------------- ex11
egal(FM.D11 / VA, 0.5, 1, "ex11 : 0,5 s")
ok(20 < 41 and 16000 < 20000, "ex11 : audibles")
ok(FM.L11 > FM.SEUIL_DANGER, "ex11 : dangereux")
egal(FM.P11 * FM.H11, 30, 0, "ex11 : 30 kWh")

# ---------------------------------------------------------------- ex12
egal(1 / FM.F12, 0.05, 2, "ex12 : 0,05 s")
egal(VE * FM.T12_EAU, 30000, 0, "ex12 : 30 000 m")
egal(30000 / VA, 88, 0, "ex12 : 88 s")
egal(FM.M12 * 9.8 / 1e6, 1.47, 2, "ex12 : 1,47e6 N")
egal(150 * 9.8, 1470, 0, "ex12 : erreur 1 470 N")

# ---------------------------------------------------------------- figures et réponses absentes des énoncés
ok("2\\,040" in FM.FIGURES["ex4_cor"] and "2\\,040" not in FM.FIGURES["en4_orage"], "figure ex4")
ok("$T = 4{,}0$ ms" in FM.FIGURES["ex5_cor"] and "$T = " not in FM.FIGURES["en5_oscillos"], "figure ex5")
ok("0{,}51" in FM.FIGURES["ex8_cor"] and "0{,}51" not in FM.FIGURES["en8_radar"], "figure ex8")
ok("$30$ m" in FM.FIGURES["ex9_cor"] and "$90$ m" in FM.FIGURES["ex9_cor"] and "$90$ m" not in FM.FIGURES["en9_sonar"], "figure ex9")
ok("$d = 15$ m" in FM.FIGURES["ex10_cor"] and "15$ m" not in FM.FIGURES["en10_dauphin"], "figure ex10")
ok("0{,}5" in FM.FIGURES["ex11_cor"] and "0{,}5" not in FM.FIGURES["en11_concert"], "figure ex11")
ok("30$ km" in FM.FIGURES["ex12_cor"] and "km" not in FM.FIGURES["en12_baleine"], "figure ex12")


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
