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


# ================================================================ contrôles propres à la notion 532
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as m_

spec_ = importlib.util.spec_from_file_location("fig532", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
C_ = FM.C_LUM

# ---------------------------------------------------------------- données des figures
ok((FM.C_LUM, FM.V_FIBRE, FM.V_SON) == (3.0e8, 2.0e8, 340), "vitesses")
ok(FM.T_LUNE == 2.56 and FM.D4 == 1.5e11 and FM.T6 == 40e-9, "figures ex4, ex5, ex6")
ok((FM.D8, FM.T8_ATT) == (1.8e11, 7) and (FM.D9, FM.ALT9) == (6.0e6, 3.6e7), "ex8, ex9")
ok((FM.D10, FM.T10_ECLATS) == (3400.0, 5.0) and FM.ALT11 == 815e3 and (FM.E12, FM.P12) == (20.0, 5.0), "ex10 à ex12")
ok(FM.COULEURS[0].startswith("violet") and FM.COULEURS[-1].startswith("red"), "spectre : du violet au rouge")

# ---------------------------------------------------------------- cours
egal(1.5e11 / C_, 500, 0, "cours : 500 s")
egal(500 // 60, 8, 0, "cours : 8 min")
egal(500 % 60, 20, 0, "cours : 20 s")
egal(C_ * 2.56 / 2 / 1e8, 3.84, 2, "cours : 3,84e8 m")
egal(C_ * 365.25 * 24 * 3600 / 1e15, 9.5, 1, "cours : année-lumière 9,5e15 m")
ok(800000 < C_ / 340 < 1e6, "cours : presque un million de fois")
egal(300000 * 1000, C_, 0, "cours : 300 000 km/s")

# ---------------------------------------------------------------- géométrie des ombres (rayons tangents)
d_ = m_.hypot(2.4, 0.0)
a_ = m_.asin(0.45 / d_)
ok(5.4 * m_.tan(a_) > 0.45, "ombre portée plus grande que l'objet")
d2_ = 1.5
ok(m_.asin(0.45 / d2_) > a_, "objet plus proche : rayons plus écartés, ombre plus grande")

# ---------------------------------------------------------------- ex4
egal(150e6 * 1e3 / 1e11, 1.5, 1, "ex4 : 1,5e11 m")
egal(FM.D4 / C_, 500, 0, "ex4 : 500 s")
egal(3.84e8 / C_, 1.28, 2, "ex4 : 1,28 s")
ok(round(1.5e11 / 3.84e8, -1) == 390, "ex4 : 390 fois")

# ---------------------------------------------------------------- ex5
egal(C_ * FM.T_LUNE / 2 / 1e8, 3.84, 2, "ex5 : 3,84e8 m")
egal(C_ * FM.T_LUNE / 2 / 1000, 384000, 0, "ex5 : 384 000 km")
egal(C_ * FM.T_LUNE / 1000, 768000, 0, "ex5 : erreur 768 000 km")

# ---------------------------------------------------------------- ex6
egal(FM.T6 / 1e-8, 4.0, 1, "ex6 : 4,0e-8 s")
egal(C_ * FM.T6 / 2, 6.0, 1, "ex6 : 6,0 m")
egal(2 * 9.0 / C_ * 1e9, 60, 0, "ex6 : 60 ns")
egal(2 * 6.0 / 340, 0.035, 3, "ex6 : 0,035 s")
ok(800000 < (2 * 6.0 / 340) / FM.T6 < 1e6, "ex6 : près d'un million de fois")
egal(C_ * 1e-9, 0.30, 2, "ex6 : 30 cm par ns")
egal(C_ * 1e-9 / 2, 0.15, 2, "ex6 : 15 cm d'erreur")

# ---------------------------------------------------------------- ex8
egal(FM.D8 / C_, 600, 0, "ex8 : 600 s")
egal(FM.D8 / C_ / 60, 10, 0, "ex8 : 10 min")
egal(10 - FM.T8_ATT, 3, 0, "ex8 : 3 min")
egal(2 * 10, 20, 0, "ex8 : 20 min")
egal(5.6e10 / C_, 187, 0, "ex8 : 187 s")
egal(5.6e10 / C_ / 60, 3, 0, "ex8 : environ 3 min")

# ---------------------------------------------------------------- ex9
egal(C_ / FM.V_FIBRE, 1.5, 1, "ex9 : 1,5")
egal(FM.D9 / FM.V_FIBRE, 0.030, 3, "ex9 : 30 ms")
egal(2 * FM.ALT9 / C_, 0.24, 2, "ex9 : 0,24 s")
egal((2 * FM.ALT9 / C_) / (FM.D9 / FM.V_FIBRE), 8, 0, "ex9 : 8 fois")
egal(2 * FM.ALT9 / FM.D9, 12, 0, "ex9 : 12 fois plus long")

# ---------------------------------------------------------------- ex10
egal(FM.D10 / C_ * 1e6, 11, 0, "ex10 : 11 µs")
egal(FM.D10 / C_ / 1e-5, 1.1, 1, "ex10 : 1,1e-5 s")
egal(FM.D10 / FM.V_SON, 10, 0, "ex10 : 10 s")
egal(60 / FM.T10_ECLATS, 12, 0, "ex10 : 12 éclats")

# ---------------------------------------------------------------- ex11
egal(2 * FM.ALT11 / C_ * 1000, 5.43, 2, "ex11 : 5,43 ms")
egal(FM.ALT11 / C_ * 1000, 2.72, 2, "ex11 : erreur 2,72 ms")
egal(2 * 1.0 / C_ / 1e-9, 6.7, 1, "ex11 : 6,7 ns")

# ---------------------------------------------------------------- ex12
egal(FM.E12 / FM.P12, 4.0, 1, "ex12 : 4,0 h")

# ---------------------------------------------------------------- figures et réponses absentes des énoncés
ok("$t = 500$ s" in FM.FIGURES["ex4_cor"] and "$t = " not in FM.FIGURES["en4_soleil"], "figure ex4")
ok("approx 384" in FM.FIGURES["ex5_cor"] and "approx 384" not in FM.FIGURES["en5_lune"], "figure ex5")
ok("= 6{,}0$ m" in FM.FIGURES["ex6_cor"] and "6{,}0$ m" not in FM.FIGURES["en6_telemetre"], "figure ex6")
ok("$600$ s" in FM.FIGURES["ex8_cor"] and "$600$" not in FM.FIGURES["en8_mars"], "figure ex8")
ok("30$ ms" in FM.FIGURES["ex9_cor"] and "ms" not in FM.FIGURES["en9_fibre"], "figure ex9")
ok("$815$ km" in FM.FIGURES["ex11_cor"] and "$815$" not in FM.FIGURES["en11_satellite"], "figure ex11")
ok("correct" in FM.FIGURES["ex2_cor"] and "correct" not in FM.FIGURES["en2_schemas"], "figure ex2")

egal(300000 / 40000, 7.5, 1, "cours : 7,5 tours de la Terre")
egal(1e11 / 1e8, 1000, 0, "cours : puissances de dix")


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
