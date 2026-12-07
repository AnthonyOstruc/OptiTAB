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


# ================================================================ contrôles propres à la notion 520
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig520", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

Z_ = {"Li": 3, "Na": 11, "Mg": 12, "Cl": 17, "Ca": 20, "Fe": 26, "O": 8, "Cu": 29}


def electrons(sym, charge):
    return Z_[sym] - charge


# ---------------------------------------------------------------- ions dessinés : électrons recomptés
def electrons_dessines(nom):
    return [len(b) for b in re_.findall(r"((?:\\fill\[blue!70!black\][^\n]*\n)+)", FM.FIGURES[nom])]


ok([n.count("\n") for n in re_.findall(r"((?:\\fill\[blue!70!black\][^\n]*\n)+)", FM.FIGURES["c_ions"])] == [11, 10, 17, 18], "cours : électrons Na, Na+, Cl, Cl-")
for nom_ in ("en1_lithium", "ex1_cor"):
    ok([n.count("\n") for n in re_.findall(r"((?:\\fill\[blue!70!black\][^\n]*\n)+)", FM.FIGURES[nom_])] == [3, 2], f"{nom_} : 3 puis 2 électrons")
ok(FM.ION_NA == (11, 11, 10) and FM.ION_CL == (17, 17, 18) and FM.ION_LI == (3, 3, 2), "données des ions")

# ---------------------------------------------------------------- compositions d'ions
for nom_, Z, ne in FM.IONS7:
    sym = re_.match(r"([A-Z][a-z]?)", nom_).group(1)
    ch = re_.search(r"\^\{(\d?)([+-])\}", nom_)
    q = int(ch.group(1) or 1) * (1 if ch.group(2) == "+" else -1)
    ok(Z == Z_[sym] and ne == electrons(sym, q), f"ex7 : {nom_}")
    ok(f"${Z}$ protons et ${ne}$ électrons" in EXOS, f"ex7 : texte {nom_}")
egal(electrons("Mg", 2), 10, 0, "Mg2+")
egal(electrons("Fe", 3), 23, 0, "cours Fe3+")
egal(electrons("O", -2), 10, 0, "cours O2-")
egal(electrons("Cl", -1), 18, 0, "Cl-")
egal(electrons("Li", 1), 2, 0, "Li+")

# ---------------------------------------------------------------- pH
for nom_, ph_ in FM.PRODUITS:
    ok(f"{nom_} ${str(ph_).replace('.', '{,}')}$" in EXOS.replace(" : ", " ").replace("pH ", "") or str(ph_).replace(".", "{,}") in EXOS, f"ex2 : {nom_}")
ok(sorted(FM.PRODUITS, key=lambda t: t[1])[0][0] == "vinaigre", "le vinaigre est le plus acide")
ok([nom for nom, ph in FM.PRODUITS if ph > 7] == ["eau de mer", "eau de Javel"], "basiques : eau de mer, Javel")
ok([p for _, p in FM.DIL5] == [3.0, 4.0, 5.0, 6.0] and all(p < 7 for _, p in FM.DIL5), "ex5 : pH 3 → 6, toujours < 7")
ok(dict(FM.TEINTES)[3] and 3 in [p for p, _ in FM.TEINTES], "ex3 : teinte 3")
# piscine
egal(FM.PH6_MES - FM.PH6_CIBLE, 0.6, 1, "ex6 : baisse 0,6")
egal((FM.PH6_MES - FM.PH6_CIBLE) / FM.BAISSE6, 3, 0, "ex6 : 3 doses")
egal(3 * FM.DOSE6 * FM.V6 / 10, 1500, 0, "ex6 : 1 500 g")
ok(FM.PH6_MES > FM.PH6_MAX, "ex6 : hors plage")
# océans
ok(FM.OCEAN8[0] == (1850, 8.20) and FM.OCEAN8[-1] == (2025, 8.06), "ex8 : lectures")
egal(8.06 - 8.20, -0.14, 2, "ex8 : variation")
ok(all(a[1] > b[1] for a, b in zip(FM.OCEAN8, FM.OCEAN8[1:])), "ex8 : pH décroissant")
egal(10 ** 0.1, 1.26, 2, "ex8 : un quart d'ions H+ en plus pour -0,1")
# eau minérale
ok(FM.PH9 == 7.2 and [v for _, v in FM.ETIQ9] == [80, 26, 7, 12, 50], "ex9 : étiquette")
# aquarium
ok([n for n, a, b in FM.POISSONS11 if a <= FM.PH11 <= b] == ["néon", "scalaire"], "ex11 : néon et scalaire")
egal(FM.V11 / 40 * 5, 15, 0, "ex11 : 15 mL")
egal(FM.V11 * 1, 120, 0, "ex11 : 120 kg")
# déboucheur
egal(FM.RHO12 * FM.V12, 1.22, 2, "ex12 : 1,22 kg")
egal(FM.RHO12 * FM.V12 * FM.POURC12 / 100, 0.244, 3, "ex12 : 0,244 kg")
# cours
egal(electrons("Na", 1), 10, 0, "cours Na+")
ok("$2{,}6$" in COURS and "$11{,}5$" in COURS, "cours : pH du vinaigre et de l'eau de Javel")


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
