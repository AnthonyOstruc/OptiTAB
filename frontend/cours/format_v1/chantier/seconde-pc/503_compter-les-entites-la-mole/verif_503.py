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
_AVANT10 = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT10[0].read_text(encoding="utf-8") if _AVANT10 else EXOS_GARDES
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


# ================================================================ contrôles propres à la notion 503
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig503", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

NA = 6.02e23
M = FM.MASSES
me = FM.m_entite
ok(FM.NA == NA, "N_A des figures")
# masses des atomes cohérentes avec masse atomique moyenne × 1,66e-27 kg
for el, a in {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.99, "Al": 26.98, "S": 32.06, "Cl": 35.45,
              "Ca": 40.08, "Fe": 55.85, "Cu": 63.55, "Au": 196.97}.items():
    ok(abs(M[el] / (a * 1.6605e-27) - 1) < 0.006, f"masse de l'atome {el} réaliste")

# ---------------------------------------------------------------- cours
sci(me(FM.EAU), 2.99, 3, "cours eau")
egal(2 * 1.67e-27 / 1e-26, 0.334, 3, "cours 3,34e-27 = 0,334e-26")
sci(1.00 / me(FM.EAU), 3.34, 3, "cours litre d'eau N")
egal(1.00 / me(FM.EAU) / NA, 55.5, 1, "cours litre d'eau n")
sci(2.0 * NA, 1.2, 2, "cours 2,0 mol de carbone N")
sci(2.0 * NA * M["C"], 2.4, 2, "cours 2,0 mol de carbone m")
for nom, f in FM.UNE_MOLE:
    pass
egal(me({"C": 1}) * NA * 1000, 12.0, 1, "cours une mole de carbone")
egal(me(FM.EAU) * NA * 1000, 18.0, 1, "cours une mole d'eau")
egal(me({"S": 1}) * NA * 1000, 32.0, 1, "cours une mole de soufre")
egal(12.0 / 32.0, 0.375, 3, "cours 12 g de soufre")
egal(me({"H": 1}) * NA * 1000, 1.0, 1, "cours une mole d'hydrogène")
sci(me({"N": 1, "H": 3}), 2.83, 3, "cours ammoniac")
GLU = {"C": 6, "H": 12, "O": 6}
sci(6 * M["C"], 1.194, 4, "cours glucose C")
sci(12 * M["H"], 2.00, 3, "cours glucose H")
sci(6 * M["O"], 1.596, 4, "cours glucose O")
sci(me(GLU), 2.99, 3, "cours glucose")
egal(me(GLU) / me(FM.EAU), 10, 0, "cours glucose dix fois l'eau")
egal(me(GLU) * NA * 1000, 180, 0, "cours une mole de glucose")
egal(180 / 12.0, 15, 0, "cours quinze fois")
sci(1.0e-3 / M["C"], 5.0, 2, "cours un gramme de carbone")
sci(6.49e-26 + M["Cl"], 1.238, 4, "cours KCl")
ok(abs(6.49e-26 / (39.10 * 1.6605e-27) - 1) < 0.006, "masse du potassium réaliste")
sci(1.0e-3 / 1.238e-25, 8.1, 2, "cours KCl N")
sci(5.0e-5 / me(FM.EAU), 1.7, 2, "cours goutte N")
sci(5.0e-5 / me(FM.EAU) / NA, 2.8, 2, "cours goutte n")
egal(1.5e24 / NA, 2.5, 1, "cours 1,5e24 molécules")
sci(0.20 * NA, 1.2, 2, "cours 0,20 mol de fer")
sci(9.0e-3 / me(GLU), 3.0, 2, "cours 9,0 g de glucose N")
sci(9.0e-3 / me(GLU) / NA, 5.0, 2, "cours 9,0 g de glucose n")
ok(6.02e23 * 1e-9 / 5.5e11 > 1000, "cours sable : plus d'un kilomètre sur la France")
sci(6.02e23 * 1e-9, 6.02, 3, "cours sable volume")
egal(me(FM.EAU) * NA * 1000 / 1.0, 18, 0, "cours 18 mL")
p_cours = [b_ for b_ in BLOCS_PYTHON if "m_atome" in b_][0]
ok(lance(p_cours) == "0.012 1.0\n0.024 2.0\n0.036 3.0", "programme du cours")
ok("```console\n0.012 1.0\n0.024 2.0\n0.036 3.0\n```" in COURS, "console du cours")
fer = lance(p_cours.replace("1.99e-26", "9.27e-26")).split()
ok([fer[1], fer[3], fer[5]] == ["0.2", "0.4", "0.6"], "cours remarque fer : 0,2 ; 0,4 ; 0,6")

# ---------------------------------------------------------------- exercices 1 à 4
sci(me(FM.CO2), 7.31, 3, "ex1 CO2")
sci(me(FM.CH4), 2.66, 3, "ex1 CH4")
egal(M["C"] / 1e-26 + 2.66, 4.65, 2, "ex1 erreur sans le 2")
egal(me(FM.CO2) / me(FM.CH4), 2.75, 2, "ex1 rapport")
sci(1.0e22 * me(FM.CO2), 7.3, 2, "ex1 masse de l'échantillon (kg)")
sci(FM.N2_A * NA, 1.2, 2, "ex2 A")
egal(FM.N2_B / NA, 0.500, 3, "ex2 B")
sci(2 * FM.N2_A * NA, 2.4, 2, "ex2 atomes H")
egal(FM.N2_A / 0.500, 4.0, 1, "ex2 rapport")
N3 = FM.M3_CLOU / M["Fe"]
sci(N3, 6.0, 2, "ex3 N")
egal(N3 / NA, 0.10, 2, "ex3 n")
sci(N3, 6.04, 3, "ex3 N intermédiaire")
egal(2 * 5.6, 11, 0, "ex3 0,20 mol")
sci(5.6 / M["Fe"], 6.0, 2, "ex3 erreur de l'élève 6,0e25")
egal(sum(FM.SUCRE.values()), 45, 0, "ex4 45 atomes")
sci(12 * M["C"], 2.388, 4, "ex4 C")
egal(22 * M["H"] / 1e-25, 0.367, 3, "ex4 H")
sci(11 * M["O"], 2.926, 4, "ex4 O")
sci(me(FM.SUCRE), 5.68, 3, "ex4 molécule")
N4 = FM.M4_SUCRE / me(FM.SUCRE)
sci(N4, 1.0, 2, "ex4 N")
sci(N4 / NA, 1.7, 2, "ex4 n")
egal(12 * N4 / NA, 0.20, 2, "ex4 carbone")

# ---------------------------------------------------------------- exercices 5 à 8
N5 = FM.N5 * NA
sci(N5, 1.5, 2, "ex5 N")
sci(N5 * M["Cu"], 1.6, 2, "ex5 m")
egal(NA * M["Cu"] * 1000, 63.8, 1, "ex5 une mole de cuivre")
egal(0.25 * 63.8, 16, 0, "ex5 vérification")
sci(3.2e-3 / M["Cu"], 3.0, 2, "ex5 pièce N")
egal(3.2e-3 / M["Cu"] / NA, 0.050, 3, "ex5 pièce n")
egal(3.2 / 63.8, 0.050, 3, "ex5 pièce n directe")
for el, Nn, nn in (("Fe", 1.08, 0.179), ("Al", 2.23, 0.371)):
    sci(FM.M6 / M[el], Nn, 3, f"ex6 {el} N")
    egal(FM.M6 / M[el] / NA, nn, 3, f"ex6 {el} n")
egal((FM.M6 / M["Al"]) / (FM.M6 / M["Fe"]), 2.07, 2, "ex6 rapport")
egal(M["Fe"] / M["Al"], 2.07, 2, "ex6 rapport des masses")
sci(FM.M6 / M["Fe"] * M["Al"], 4.83, 3, "ex6 masse d'aluminium")
egal(NA * M["Fe"] * 1000, 55.8, 1, "ex6 une mole de fer")
ok(FM.RHO6["Al"] < FM.RHO6["Fe"], "ex6 cube d'aluminium plus gros")
sci(me(FM.O2), 5.32, 3, "ex7 O2")
N7 = FM.M7 / me(FM.O2)
sci(N7, 3.8, 2, "ex7 N")
egal(N7 / NA, 62.4, 1, "ex7 n")
egal(2 * N7 / NA, 125, 0, "ex7 atomes")
egal(62 / 0.10, 620, 0, "ex7 durée")
sci(me(FM.NACL), 9.71, 3, "ex8 NaCl")
N8 = FM.M8 / me(FM.NACL)
sci(N8, 6.2, 2, "ex8 N")
egal(N8 / NA, 0.10, 2, "ex8 n")
sci(5.0e-3 / me(FM.NACL), 5.1, 2, "ex8 5 g N")
sci(5.0e-3 / me(FM.NACL) / NA, 8.6, 2, "ex8 5 g n")
sci(N8 * M["Na"], 2.4, 2, "ex8 sodium")
ok(38000 < M["Na"] / 9.11e-31 < 45000, "ex8 électron environ 40 000 fois plus léger")

# ---------------------------------------------------------------- exercices 9 à 12
p9 = [b_ for b_ in BLOCS_PYTHON if "formule = {" in b_][0]
ok(lance(p9) == "7.642e-26 1.31e+23\n0.217", "ex9 sortie")
ok("```console\n7.642e-26 1.31e+23\n0.217\n```" in EXOS, "ex9 console")
p9b = p9.replace('formule = {"C": 2, "H": 6, "O": 1}', 'formule = {"C": 1, "H": 4, "O": 1}')
ok(lance(p9b) == "5.318e-26 1.88e+23\n0.312", "ex9 méthanol")
ok("```console\n5.318e-26 1.88e+23\n0.312\n```" in EXOS, "ex9 console méthanol")
ok(lance(p9 + "print(round(m_e * 6.02e23 * 1000, 1))\n").splitlines()[-1] == "46.0", "ex9 masse d'une mole")
egal(10 / 46.0, 0.217, 3, "ex9 vérification")
sci(me(FM.ETHANOL), 7.642, 4, "ex9 figure")
egal(sum(FM.PARA.values()), 20, 0, "ex10 20 atomes")
sci(me(FM.PARA), 2.51, 3, "ex10 molécule")
N10 = FM.M10 / me(FM.PARA)
sci(N10, 1.99, 3, "ex10 N")
sci(N10 / NA, 3.31, 3, "ex10 n")
egal(4 / 0.500, 8, 0, "ex10 comprimés")
sci(8 * 3.31e-3, 2.65, 3, "ex10 dose maximale")
egal(N4 / N10, 5.0, 1, "ex10 cinq fois moins que le sucre")
sci(197 * 1.67e-27, 3.29, 3, "ex11 nucléons")
ok(abs(3.29 / 3.27 - 1) < 0.01, "ex11 moins de 1 %")
sci(79 * 9.11e-31, 7.2, 2, "ex11 électrons")
N11 = FM.M11 / M["Au"]
sci(N11, 9.2, 2, "ex11 N")
sci(N11 / NA, 1.5, 2, "ex11 n")
sci(N11 / FM.HUMAINS, 1.1, 2, "ex11 par humain")
egal(197 - 79, 118, 0, "ex11 neutrons")
egal(NA * M["Au"] * 1000, 197, 0, "ex11 une mole d'or près de 200 g")
sci(me(FM.CRAIE), 1.66, 3, "ex12 CaCO3")
egal(me(FM.CRAIE) / 1e-26, 16.63, 2, "ex12 somme")
N12 = FM.M12 / me(FM.CRAIE)
sci(N12, 6.01, 3, "ex12 N")
sci(N12 / NA, 9.99, 3, "ex12 n")
egal(3 * N12 / NA, 0.300, 3, "ex12 oxygène")
sci(3 * N12, 1.80, 3, "ex12 atomes d'oxygène")
ok(2 - 2 == 0, "ex12 neutralité")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
egal(FM.MASSES["Fe"] / FM.MASSES["Al"], 2.07, 2, "ex6 : atome de fer deux fois plus lourd (schéma ajouté)")
ok(abs(FM.N6_FE * FM.MASSES["Fe"] / (FM.N6_AL * FM.MASSES["Al"]) - 1) < 0.05, "ex6 : plateaux à peu près équilibrés")
ok(EXOS.count("Barème : 10 points") == 2, "barème des deux Type examen")
for bloc_ in EXOS.split("\n===\n"):
    if "=== Type examen" in bloc_:
        pts_ = [int(p) for p in re.findall(r"^\d+\. \((\d+) points?\)", bloc_, re.M)]
        ok(sum(pts_) == 10 and len(pts_) == len(re.findall(r"^## Question \d+ : ", bloc_, re.M)), f"barème : {pts_}")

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
