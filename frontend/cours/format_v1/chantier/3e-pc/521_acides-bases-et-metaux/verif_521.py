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


# ================================================================ contrôles propres à la notion 521
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig521", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- toutes les équations du texte sont ajustées
ce_ = re_.findall(r"\\ce\{([^{}]*)\}", TOUT)
eqs_ = []
for k_, e_ in enumerate(ce_):
    if e_.startswith("->"):
        eqs_[-1] = ce_[k_ - 1] + " " + e_
    elif "->" in e_:
        eqs_.append(e_)
FAUSSES_ = {"Zn + H+ -> Zn^2+ + H2", "Al + H+ -> Al^3+ + H2", "Fe + H+ -> Fe^2+ + H2", "Fe + 2 H+ -> Fe^3+ + H2"}
for e_ in eqs_:
    if e_ in FAUSSES_:
        ok(not bilan(e_), f"« {e_} » doit être non ajustée (exercice)")
    else:
        ok(bilan(e_), f"équation non ajustée : {e_}")
ok(len(eqs_) >= 15, f"{len(eqs_)} équations trouvées")
for e_ in ("Fe + 2 H+ -> Fe^2+ + H2", "Zn + 2 H+ -> Zn^2+ + H2", "2 Al + 6 H+ -> 2 Al^3+ + 3 H2", "H+ + HO- -> H2O"):
    ok(e_ in eqs_, f"équation présente : {e_}")
# propositions inversées (ajustées mais réactifs faux) : bien présentes et bien écartées
ok("2 Al^3+ + 3 H2 -> 2 Al + 6 H+" in eqs_ and "C est éliminée" in EXOS, "ex10 : C inversée")
ok("Zn^2+ + H2 -> Zn + 2 H+" in eqs_ and "C a les produits à la place des réactifs" in EXOS, "ex11 : C inversée")
ok("C’est la proposition B" in EXOS and "C’est l’équation B" in EXOS, "ex10/ex11 : B")

# ---------------------------------------------------------------- compositions d'ions
Z_ = {"Fe": 26, "Zn": 30, "Al": 13, "Mg": 12}
egal(Z_["Al"] - 3, 10, 0, "Al3+ : 10 électrons")
ok("$13$ protons et $10$ électrons" in EXOS, "ex10 : texte Al3+")

# ---------------------------------------------------------------- métaux
ok([n for n, _, att in FM.METAUX if not att] == ["cuivre"], "seul le cuivre n'est pas attaqué")

# ---------------------------------------------------------------- courbe de pH (ex5)
ok(FM.PH_C[0] == (0, 1.0) and FM.PH_C[-1][1] == 2.8, "ex5 : pH 1,0 → 2,8")
ok(min(t for t, p in FM.PH_C if p == 2.8) == 12, "ex5 : palier à 12 min")
ok(all(a[1] <= b[1] for a, b in zip(FM.PH_C, FM.PH_C[1:])), "ex5 : pH croissant")
ok(all(p < 7 for _, p in FM.PH_C), "ex5 : toujours acide")

# ---------------------------------------------------------------- indicateur (ex6)
ok([c for c, _, _ in FM.BBT] == ["jaune", "vert", "bleu"], "ex6 : couleurs BBT")

# ---------------------------------------------------------------- caillou (ex8)
ok([n for n, p in FM.SOLUTIONS8 if p < 7] == ["vinaigre"], "ex8 : seul le vinaigre est acide")

# ---------------------------------------------------------------- pluies et gouttière (ex9)
ok(FM.PH9_ACIDE < FM.PH9_NORMAL < 7, "ex9 : deux pluies acides")
egal(0.10 * FM.M9_GOUTTIERE, 180, 0, "ex9 : 180 g")
egal(0.10 * FM.M9_GOUTTIERE / FM.PERTE9, 60, 0, "ex9 : 60 ans")

# ---------------------------------------------------------------- ballon (ex11)
egal(FM.RHO_H2 * FM.V11_H2, 0.1992, 4, "ex11 : 0,199 2 g")
egal(round(FM.RHO_H2 * FM.V11_H2, 2), 0.20, 2, "ex11 : 0,20 g")
egal(FM.RHO_AIR * FM.V11_H2, 2.88, 2, "ex11 : 2,88 g")
egal(2.0 + round(FM.RHO_H2 * FM.V11_H2, 2), 2.2, 2, "ex11 : 2,2 g")
ok(2.0 + FM.RHO_H2 * FM.V11_H2 < FM.RHO_AIR * FM.V11_H2, "ex11 : le ballon s'élève")

# ---------------------------------------------------------------- soude (ex12)
egal(FM.RHO12 * FM.V12, 1.33, 2, "ex12 : 1,33 kg")
egal(FM.RHO12 * FM.V12 * FM.POURC12 / 100, 0.399, 3, "ex12 : 0,399 kg")
ok([s for s, p in (("S1", 12), ("S2", 9.5), ("S3", 8.5)) if 8 <= p <= 10] == ["S2", "S3"], "ex12 : S2 et S3")

# ---------------------------------------------------------------- cours
ok("$\\ce{Al + H+ -> Al^3+ + H2}$" in COURS, "cours : contre-exemple non ajusté")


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
