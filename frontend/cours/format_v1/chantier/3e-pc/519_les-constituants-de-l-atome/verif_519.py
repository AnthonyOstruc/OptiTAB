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


# ================================================================ contrôles propres à la notion 519
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig519", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def particules_(nom, leg_e=True):
    """(protons, neutrons, électrons) dessinés, sans compter la légende."""
    f = FM.FIGURES[nom]
    p = f.count("ball color=red!75!black]") - 1
    n = f.count("ball color=otInk!45]") - 1
    e = f.count("\\fill[blue!70!black]") - (1 if leg_e else 0)
    return p, n, e


# ---------------------------------------------------------------- atomes dessinés = textes
ok(particules_("c_atome", leg_e=False) == (6, 6, 6), f"cours : carbone {particules_('c_atome', False)}")
for nom_ in ("en1_lithium", "ex1_cor"):
    ok(particules_(nom_) == (3, 4, 3), f"{nom_} : lithium {particules_(nom_)}")
for nom_ in ("en3_helium", "ex3_cor"):
    ok(particules_(nom_) == (2, 2, 2), f"{nom_} : hélium {particules_(nom_)}")
for nom_ in ("en9_sodium", "ex9_cor"):
    ok(particules_(nom_) == (11, 12, 11), f"{nom_} : sodium {particules_(nom_)}")

# ---------------------------------------------------------------- tableau périodique
ok(FM.ELEMENTS[7] == "O" and FM.ELEMENTS[10] == "Na" and FM.ELEMENTS[16] == "Cl" and FM.ELEMENTS[5] == "C", "tableau : O 8, Na 11, Cl 17, C 6")
ok(FM.ELEMENTS[2] == "Li" and FM.ELEMENTS[1] == "He" and FM.ELEMENTS[12] == "Al" and FM.ELEMENTS[17] == "Ar", "tableau : Li, He, Al, Ar")
ok(sum(1 for z in range(1, 19) if FM.POS[z][0] == 2) == 8, "tableau : 8 éléments dans la 3e ligne")
ok(len(set(FM.POS.values())) == 18, "tableau : cases distinctes")

# ---------------------------------------------------------------- compositions
for nom_, sym_, Z_, A_ in FM.ATOMES4:
    ok(f"${Z_}$ protons, ${A_ - Z_}$ neutrons et ${Z_}$ électrons" in EXOS, f"ex4 : {nom_}")
for (Z_, A_) in ((11, 23), (13, 27), (26, 56), (29, 63), (2, 4), (8, 16), (17, 35), (6, 12), (6, 14), (8, 18)):
    ok(A_ - Z_ >= 0, f"neutrons {Z_}/{A_}")
egal(23 - 11, 12, 0, "sodium : 12 neutrons")
egal(56 - 26, 30, 0, "fer : 30 neutrons")
egal(63 - 29, 34, 0, "cuivre : 34 neutrons")
egal(29 - 2, 27, 0, "Cu2+ : 27 électrons")
egal(FM.Z8 + FM.N8, 56, 0, "ex8 : A = 56")
egal(26 + 32, 58, 0, "ex8 : isotope 58")
egal(35 - 17, 18, 0, "cours : chlore 18 neutrons")

# ---------------------------------------------------------------- tailles et masses
egal(FM.D_ATOME / FM.D_NOYAU, 1e5, 0, "atome / noyau = 10^5")
egal(1 * 1e5 / 1e5, 1, 0, "1 cm × 10^5 = 1 km")
egal(3e-7 / 3e-10, 1000, 0, "feuille d'or : 1 000 atomes")
egal(8e-5 / 1e-10, 8e5, 0, "cheveu : 800 000 atomes")
egal(FM.M_P / FM.M_E, 1833, 0, "proton / électron")
egal(4 * FM.M_P * 1e27, 6.68, 2, "noyau d'hélium")
egal(2 * FM.M_E * 1e30, 1.82, 2, "deux électrons")
ok(abs(6.68e-27 / 1.82e-30 - 3670) < 1, "noyau / électrons hélium")
egal(12 * FM.M_P * 1e26, 2.0, 1, "atome de carbone")
egal(6 * FM.M_E * 1e30, 5.5, 1, "6 électrons")
egal(23 * FM.M_P * 1e26, 3.84, 2, "atome de sodium")
ok(round(FM.EP10 / FM.D_AL, -3) == 55000, "feuille d'aluminium : 55 000 atomes")
ok(round(2.9e-10 / 7e-15, -3) == 41000, "aluminium : noyau 41 000 fois plus petit")
egal(0.016e-3, FM.EP10, 7, "0,016 mm = 1,6 × 10^-5 m")
egal(FM.L11 * FM.S11, 1.5, 1, "fil : 1,5 cm³")
egal(FM.RHO_CU * 1.5, 13.44, 2, "fil : 13,44 g")
egal(FM.RHO_HE * FM.V12 * 1000, 1.8, 1, "ballon : 1,8 g d'hélium")
egal(FM.RHO_AIR * FM.V12 * 1000, 12, 0, "ballon : 12 g d'air")
egal(1.8 + 3.0, 4.8, 1, "ballon : 4,8 g")
ok(4.8 < 12, "le ballon s'envole")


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
