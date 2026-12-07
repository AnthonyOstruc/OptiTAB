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


# ================================================================ contrôles propres à la notion 524
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_
import re as re_

spec_ = importlib.util.spec_from_file_location("fig524", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def longueurs(nom):
    """Longueurs (cm) des segments fléchés de forces dessinés dans une figure."""
    L = []
    for m in re_.finditer(r"\\draw\[f[RVOBM]\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FM.FIGURES[nom]):
        x1, y1, x2, y2 = map(float, m.groups())
        L.append(round(math_.hypot(x2 - x1, y2 - y1), 2))
    return sorted(L)


# ---------------------------------------------------------------- longueurs des flèches = valeur / échelle
ok(longueurs("c_force") == [3.0], "cours : 30 N → 3 cm")
ok(longueurs("c_equilibre") == [2.0, 2.0], "cours : livre 2 cm")
ok(longueurs("en2_luge") == [3.0] and FM.F_2 / FM.ECH_2 == 3, "ex2 : 3 cm = 60 N")
ok(longueurs("en4_caisse") == [1.5, 1.5, 3.0, 3.0], "ex4 : longueurs")
egal(3 * FM.ECH_4, 300, 0, "ex4 : 300 N")
egal(1.5 * FM.ECH_4, 150, 0, "ex4 : 150 N")
ok(longueurs("ex5_cor") == sorted([3.0, 0.5, round(math_.hypot(*FM.VENT_5) / FM.ECH_5, 2)]), "ex5 : longueurs")
egal(FM.T_5 / FM.ECH_5, 3, 0, "ex5 : 3 cm")
egal(FM.P_5 / FM.ECH_5, 0.5, 1, "ex5 : 0,5 cm")
ok(FM.VENT_5[0] > 0 and FM.VENT_5[1] > 0, "ex5 : vent vers le haut et à l’opposé de l’enfant")
egal(12 * 4, 48, 0, "ex5 : erreur 48 cm")
ok(longueurs("ex6_cor") == [1.2, 1.2], "ex6 : flèches égales")
egal(40 / 40, 1, 0, "ex6 : 1 cm")
egal(FM.LECT_7, 4.5, 1, "ex7 : lecture")
egal(4.5 / 1.5, 3, 0, "ex7 : 3 cm")
egal(2 * 4.5, 9, 0, "ex7 : 9 N")
egal(FM.P_8 / FM.ECH_8, 1.5, 2, "ex8 : poids 1,5 cm")
egal(FM.F_8 / FM.ECH_8, 1.75, 2, "ex8 : poussée 1,75 cm")
egal(5000 / FM.ECH_8, 1.25, 2, "ex8 : schéma B 1,25 cm")
ok(longueurs("en8_montgolfiere") == sorted([1.75, 1.5, 1.25, 1.5, 1.75, 1.5]), "ex8 : longueurs des trois schémas")
egal(FM.P_9 / FM.ECH_9, 3, 0, "ex9 : 3 cm")
egal(FM.T_9 / FM.ECH_9, 0.75, 2, "ex9 : 0,75 cm")
ok(longueurs("ex9_cor") == [0.75, 0.75, 3.0, 3.0], "ex9 : longueurs")
egal(1 * FM.ECH_9 - FM.T_9, 20, 0, "ex9 : erreur de 20 N")
egal(FM.P_10 / FM.ECH_10, 2.8, 1, "ex10 : 2,8 cm")
egal(FM.A_10 / FM.ECH_10, 3, 0, "ex10 : 3 cm")
egal((FM.A_10 - FM.P_10) / FM.PLOMB_10, 5, 0, "ex10 : 5 plombs")
egal(FM.F_11 / FM.ECH_11, 3, 0, "ex11 : 3 cm")
egal(FM.P_11 / FM.ECH_11, 1.75, 2, "ex11 : 1,75 cm")
egal(FM.F_11 / FM.P_11, 1.7, 1, "ex11 : 1,7")
ok(longueurs("en11_fusee") == sorted([3.0, 1.75, 1.75, 3.0, 3.0, 1.75]), "ex11 : longueurs")
egal(FM.P_12 / FM.ECH_12, 3, 0, "ex12 : 3 cm")
ok(FM.P_12 < FM.TMAX_12, "ex12 : le câble tient")
egal(1025 * 7.0, 7175, 0, "ex12 : 7 175 kg")
egal(FM.P_12 - 70000, 20000, 0, "ex12 : 20 000 N")
egal(60 / 30, 2, 0, "ex2 : 2 cm")
egal(30 / 10, 3, 0, "cours : 3 cm")
egal(4.5 * 10, 45, 0, "cours : 45 N")
egal(60 / 20, 3, 0, "cours : cartable 3 cm")
egal(900 - 850, 50, 0, "cours : 50 N")

# ---------------------------------------------------------------- énoncés : pas de force dessinée là où il faut la tracer
for nom_ in ("en5_cerf", "en6_skates", "en9_luge", "en10_plongeur", "en12_sousmarin"):
    ok(longueurs(nom_) == [], f"{nom_} : aucune force dans l’énoncé")

# ---------------------------------------------------------------- équations
ce_ = [e for e in re_.findall(r"\\ce\{([^{}]*)\}", TOUT) if "->" in e]
for e_ in ce_:
    ok(bilan(e_), f"équation non ajustée : {e_}")
ok("2 H2 + O2 -> 2 H2O" in ce_, "ex11 : combustion du dihydrogène")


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
