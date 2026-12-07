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


# ================================================================ contrôles propres à la notion 517
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig517", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- cours
egal(FM.M_BECHER_C + FM.M_EAU_C + FM.M_SEL_C, 305.0, 1, "cours : 305,0 g")
ok("$305{,}0$ g" in COURS and "$10{,}0$ g de sel dans $200{,}0$ g" in COURS, "cours : masses de la dissolution")
egal(300 + 15, 315, 0, "cours : 315 g")
egal(360 * 0.20, 72, 0, "cours : 72 g")
egal(100 - 72, 28, 0, "cours : 28 g")
egal(FM.M_C / FM.V_C, 0.79, 2, "cours : éthanol 0,79")
egal(62.0 - 50.0, 12.0, 1, "cours : caillou 12,0 mL")
egal(32.4 / 12.0, 2.70, 2, "cours : aluminium")
egal(2.70 * 50, 135, 0, "cours : lingot 135 g")
egal(81 / 90, 0.90, 2, "cours : bougie")
egal(50 * 1000, 50000, 0, "cours : piscine")
ok(FM.position(FM.COUCHES_C, 0.24) == "huile" and FM.position(FM.COUCHES_C, 0.96) == "eau" and FM.position(FM.COUCHES_C, 2.50) is None,
   "cours : bouchon sur l'huile, perle sur l'eau, bille au fond")
for n_, r_ in (("éthanol", "0{,}79"), ("huile", "0{,}92"), ("eau", "1{,}00"), ("aluminium", "2{,}70"), ("fer", "7{,}87"), ("or", "19{,}3")):
    ok(f"| {n_} | ${r_}$ |" in COURS, f"cours : tableau {n_}")

# ---------------------------------------------------------------- exercices 1 à 4
ok([v[3] for v in FM.VERRES1] == ["homogène", "hétérogène", "hétérogène", "homogène"], "ex1 : réponses du schéma")
egal(FM.M_EAU2 + FM.M_SUCRE2, 270.0, 1, "ex2 : 270,0 g")
egal(FM.SOLU_SUCRE * 0.250, 500, 0, "ex2 : 500 g max")
egal(FM.M3 / FM.V3, 0.92, 2, "ex3 : huile 0,92")
egal(50.0 / 46.0, 1.09, 2, "ex3 : erreur fréquente 1,09")
egal(0.92 * 1000, 920, 0, "ex3 : 920 g")
egal(FM.V4_APRES - FM.V4_AVANT, 20.0, 1, "ex4 : volume")
egal(FM.M4 / 20.0, 7.87, 2, "ex4 : fer")
ok(min(FM.METAUX4, key=lambda k: abs(FM.METAUX4[k] - FM.M4 / 20.0)) == "fer", "ex4 : identification")
egal(2.70 * 20.0, 54.0, 1, "ex4 : aluminium 54,0 g")
for n_, r_ in FM.METAUX4.items():
    ok(f"| {n_} | ${str(r_).replace('.', '{,}')}" in EXOS, f"ex4 : tableau {n_}")

# ---------------------------------------------------------------- exercices 5 à 8
egal(FM.M_DISSOUS5, 90, 0, "ex5 : 90 g")
egal(FM.RESTE5, 10, 0, "ex5 : 10 g")
egal(250 + 90, 340, 0, "ex5 : 340 g")
egal(100 / 360, 0.278, 3, "ex5 : 0,278 L")
egal(278 - 250, 28, 0, "ex5 : 28 mL de plus")
egal(FM.L6 * FM.l6 * FM.H6, 144, 0, "ex6 : volume")
egal(FM.RHO_AIR * 144, 172.8, 1, "ex6 : masse d'air")
egal(1000 * 144, 144000, 0, "ex6 : eau")
egal(1000 / 1.2, 833, 0, "ex6 : rapport")
egal(144000 / 172.8, 833, 0, "ex6 : rapport des masses")
ok([n for n, *_ in FM.COUCHES8] == ["miel", "eau", "huile"] and all(a[1] > b[1] for a, b in zip(FM.COUCHES8, FM.COUCHES8[1:])),
   "ex8 : couches de bas en haut par masse volumique décroissante")
pos8 = {n: FM.position(FM.COUCHES8, r) for n, r, *_ in FM.OBJETS8}
ok(pos8 == {"bille d’acier": None, "raisin sec": "miel", "perle en plastique": "eau", "bouchon": "huile"}, f"ex8 : positions {pos8}")

# ---------------------------------------------------------------- exercices 9 à 12
egal(FM.V9_APRES - FM.V9_AVANT, 60, 0, "ex9 : volume")
egal(FM.M9 / 60, 10.5, 1, "ex9 : argent")
ok(min(FM.METAUX9, key=lambda k: abs(FM.METAUX9[k] - FM.M9 / 60)) == "argent", "ex9 : identification")
egal(19.3 * 60, 1158, 0, "ex9 : en or")
egal(FM.RHO_MER * FM.V10, 3.075, 3, "ex10 : 3,075 kg")
egal(FM.SEL_MER * FM.V10, 105, 0, "ex10 : 105 g")
egal(1025 - 1000, 25, 0, "ex10 : 25 g")
egal(FM.M11_PLEIN - FM.M11_VIDE, 50.4, 1, "ex11 : masse")
egal((FM.M11_PLEIN - FM.M11_VIDE) / FM.V11, 1.26, 2, "ex11 : glycérol")
egal(FM.M11_PLEIN / FM.V11, 3.81, 2, "ex11 : erreur fréquente")
ok(min(FM.RHO11, key=lambda k: abs(FM.RHO11[k] - 1.26)) == "glycérol", "ex11 : identification")
tot12_ = FM.M_EAU12 + FM.M_SUCRE12 + FM.M_SEL12
egal(tot12_, 531.5, 1, "ex12 : masse")
egal(tot12_ / FM.V12, 1.022, 3, "ex12 : masse volumique")
egal(2000 * 0.5, 1000, 0, "ex12 : sucre max")
egal(360 * 0.5, 180, 0, "ex12 : sel max")
ok(0.92 < 1.02, "ex12 : le glaçon flotte")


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
