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


# ================================================================ contrôles propres à la notion 526
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig526", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
g_ = 9.8

# ---------------------------------------------------------------- conservation de l'énergie dans les diagrammes chiffrés
recu, utile, perdu = FM.LAMPE_J
ok(recu == utile + perdu, "ex2 : 100 = 30 + 70")
egal(utile / recu, 0.30, 2, "ex2 : rendement 30 %")
egal(FM.E4 * FM.REND4, 450, 0, "ex4 : 450 J")
egal(FM.E4 * (1 - FM.REND4), 50, 0, "ex4 : 50 J")
egal(FM.E9 * FM.REND9, 200, 0, "ex9 : 200 J")
egal(FM.E9 * (1 - FM.REND9), 800, 0, "ex9 : 800 J")
egal(FM.MOTEUR_C[1] / FM.MOTEUR_C[0], 0.80, 2, "cours : moteur 80 %")
for n_, r_, u_ in FM.LAMPES6:
    ok(u_ < r_, f"ex6 : {n_} utile < reçue")
egal(100 - 5, 95, 0, "ex6 : 95 J")
egal(100 - 40, 60, 0, "ex6 : 60 J")
egal(40 / 5, 8, 0, "ex6 : 8 fois")
egal(40 / 0.05, 800, 0, "ex6 : 800 J")

# ---------------------------------------------------------------- formes d'énergie (exercice 1) et sources (exercice 3)
ok(FM.SITU1 == ["cinétique", "de position", "chimique", "lumineuse", "thermique", "électrique"], "ex1 : ordre A à F")
ok([n for n, r in FM.SOURCES3 if r] == ["Soleil", "vent", "eau des barrages", "bois"], "ex3 : renouvelables")
ok([i + 1 for i, (n, r) in enumerate(FM.SOURCES3) if not r] == [3, 4, 5], "ex3 : non renouvelables 3, 4, 5")

# ---------------------------------------------------------------- balle de tennis (ex7)
E7 = FM.M7 * g_ * FM.H7
egal(E7, 1.12, 2, "ex7 : 1,12 J")
egal(FM.M7 * g_ * 1.4, 0.78, 2, "ex7 : 0,78 J")
egal(E7 - FM.M7 * g_ * 1.4, 0.34, 2, "ex7 : 0,34 J")
egal(57 * g_ * 2.0, 1117, 0, "ex7 : erreur 1 117 J")

# ---------------------------------------------------------------- barrage (ex8 et cours)
E8 = FM.V8 * FM.RHO8 * g_ * FM.H8
egal(E8 / 1e6, 3.92, 2, "ex8 : 3,92e6 J")
egal(E8 * FM.REND8 / 1e6, 3.53, 2, "ex8 : 3,53e6 J")
egal(E8 * (1 - FM.REND8) / 1e6, 0.39, 2, "ex8 : 0,39e6 J")
egal(E8 * FM.REND8 / 3.6e6, 0.98, 2, "ex8 : 0,98 kWh")

# ---------------------------------------------------------------- perche (ex10)
Ec10 = 0.5 * FM.M10 * FM.V10 ** 2
egal(FM.V10 ** 2, 90.25, 2, "ex10 : 9,5²")
egal(Ec10, 3159, 0, "ex10 : 3 159 J")
egal(FM.M10 * g_ * (FM.H10_1 - FM.H10_0), 3087, 0, "ex10 : 3 087 J")
egal(0.5 * 70 * 9.5, 332.5, 1, "ex10 : erreur sans carré")

# ---------------------------------------------------------------- voiture électrique (ex11)
egal(50 / 15 * 100, 333, 0, "ex11 : 333 km")
egal(0.90 * 15, 13.5, 1, "ex11 : 13,5 kWh")
egal(15 - 13.5, 1.5, 1, "ex11 : 1,5 kWh")
egal(1.5 * 3.6e6 / 1e6, 5.4, 1, "ex11 : 5,4e6 J")
egal(15 / 50, 0.3, 1, "ex11 : erreur 0,3")
egal(3 - 1, 2, 0, "ex11 : Li+ 2 électrons")

# ---------------------------------------------------------------- chaudière (ex12)
E12 = FM.BESOIN12 / FM.REND12
egal(E12, 14118, 0, "ex12 : 14 118 kWh")
egal(E12 / FM.PCI12, 3529, 0, "ex12 : 3 529 kg")

# ---------------------------------------------------------------- cours
egal(0.057 * g_ * 2.0, 1.1, 1, "cours : balle 1,1 J")
egal(1000 * g_ * 400 / 1e6, 3.92, 2, "cours : barrage 3,92e6 J")
egal(200 / 0.20, 1000, 0, "cours : panneau 1 000 J")
egal(50 * 32e6 / 1e9, 1.6, 1, "cours : plein d'essence 1,6e9 J")
egal(0.1 * g_ * 1, 1.0, 1, "cours : pomme 1 J")

# ---------------------------------------------------------------- équations
ce_ = [e for e in re_.findall(r"\\ce\{([^{}]*)\}", TOUT) if "->" in e]
for e_ in ce_:
    ok(bilan(e_), f"équation non ajustée : {e_}")
ok("C + O2 -> CO2" in ce_, "ex12 : combustion du carbone")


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
