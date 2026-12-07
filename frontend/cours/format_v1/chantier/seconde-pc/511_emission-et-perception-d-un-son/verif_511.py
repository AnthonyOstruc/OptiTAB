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


# ================================================================ contrôles propres à la notion 511
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
from math import log10 as log10_

spec_ = importlib.util.spec_from_file_location("fig511", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- énoncés sans réponse
for nom in ("en2_diapason", "en6_signaux", "en11_caisse"):
    ok("[cote]" not in FM.FIGURES[nom], f"{nom} : aucune cote (réponse) dans l'énoncé")
ok("green!18" not in FM.FIGURES["en3_domaines"] and "infrasons" not in FM.FIGURES["en3_domaines"], "en3 : domaines absents de l'énoncé")
ok("[cote] (" in FM.FIGURES["en4_vitesse"] and "Delta t" not in FM.FIGURES["en4_vitesse"], "en4 : distance donnée, retard non affiché")
ok("green!20" not in FM.FIGURES["en7_niveaux"], "en7 : zones de danger absentes de l'énoncé")
ok("aller" not in FM.FIGURES["en8_sonar"] and "aller" not in FM.FIGURES["en10_chauvesouris"], "en8, en10 : trajets absents de l'énoncé")

# ---------------------------------------------------------------- cours
egal(FM.T_C, 2.0, 1, "cours période")
egal(FM.F_C, 500, 0, "cours fréquence")
egal(8 * 0.5, 4.0, 1, "cours 2T")
egal(1 / 2.0e-3, 500, 0, "cours 1 / T")
egal(1.70 / 5.0e-3, 340, 0, "cours vitesse mesurée")
egal(2 * 170 / 340, 1.0, 1, "cours écho de la falaise")
ok(5900 / 340 > 17 and round(1500 / 340) == 4, "cours tableau des vitesses")
egal(1 / 440 * 1000, 2.27, 2, "cours période du la")
egal(1500 * 0.060 / 2, 45, 0, "cours sondeur")
egal(340 * 0.060 / 2, 10, 0, "cours sondeur avec la vitesse de l'air")
egal(80 + 3, 83, 0, "cours deux enceintes")
egal(10 * log10_(10), 10, 0, "cours dix enceintes")
egal(8 / 2, 4, 0, "cours atelier 88 dB")
egal(88 - 20, 68, 0, "cours atelier avec protections")
pc = [b for b in BLOCS_PYTHON if "0.0025" in b][0]
ok(lance(pc) == "5.0 200\n2.5 400\n1.0 1000", "programme du cours")
ok("```console\n5.0 200\n2.5 400\n1.0 1000\n```" in COURS, "console du cours")
ok(abs(FM.xf(20) - FM.K_DEC * log10_(20)) < 1e-12 and abs(FM.xf(2e4) - FM.K_DEC * log10_(2e4)) < 1e-12, "cours : échelle logarithmique")
for nom, f in (("(a) diapason", 440), ("(c) flûte", 880)):
    ok(f"{nom}\\\\${f}$ Hz" in FM.FIGURES["c_hauteur_timbre"], f"cours : légende {nom}")

# ---------------------------------------------------------------- exercice 2
egal(FM.T2_DIV * 2, 9.1, 1, "ex2 deux périodes en divisions")
egal(9.1 * 0.5, 4.55, 2, "ex2 2T")
egal(4.55 / 2, 2.275, 3, "ex2 T")
egal(1 / 2.275e-3, 440, 0, "ex2 fréquence")
egal(FM.A2_DIV * FM.SENS2, 1.5, 1, "ex2 amplitude")
egal(1 / 880 * 1000, 1.14, 2, "ex2 période 880 Hz")
egal(10 * 0.5 / 1.136, 4.4, 1, "ex2 périodes visibles à 880 Hz")
egal(10 * 0.5 / 2.27, 2.2, 1, "ex2 périodes visibles à 440 Hz")

# ---------------------------------------------------------------- exercice 3
sci(1 / 2e6, 5, 1, "ex3 période échographie")
ok([f for f, n, r in FM.SOURCES3] == [5, 440, 2.5e4, 2e6], "ex3 sources = énoncé")

# ---------------------------------------------------------------- exercice 4
egal(FM.V4, 340, 0, "ex4 vitesse")
egal(FM.T_B4 - FM.T_A4, 3.0, 1, "ex4 retard sur la figure")
egal(2.04 / 340 * 1000, 6.0, 1, "ex4 distance doublée")
egal(1.02 / 1500 * 1000, 0.68, 2, "ex4 dans l'eau")
egal(0.1 / 3.0 * 100, 3, 0, "ex4 erreur relative 1")
egal(0.1 / 6.0 * 100, 1.7, 1, "ex4 erreur relative 2")

# ---------------------------------------------------------------- exercice 5
egal(FM.D5, 2040, 0, "ex5 distance")
sci(2040 / 3.00e8, 6.8, 2, "ex5 trajet de la lumière")
egal(6.0 / 3, 2.0, 1, "ex5 règle des guides")
egal(1000 / 3, 333, 0, "ex5 un tiers de km")
egal(340 * 3.0, 1020, 0, "ex5 orage plus proche")

# ---------------------------------------------------------------- exercice 6
egal(3 * 1000 / FM.F6["A"] / FM.BASE6, 7.7, 1, "ex6 3 périodes de A sur la figure")
egal(6 * 1000 / FM.F6["C"] / FM.BASE6, 7.7, 1, "ex6 6 périodes de C sur la figure")
egal(7.7 / 3, 2.57, 2, "ex6 T_A")
egal(round(1 / (7.7 / 3 * 1e-3), -1), 390, 0, "ex6 f_A")
egal(7.7 / 6, 1.28, 2, "ex6 T_C")
egal(round(1 / (7.7 / 6 * 1e-3), -1), 780, 0, "ex6 f_C")

# ---------------------------------------------------------------- exercice 7
ok([v for v, n in FM.NIV7] == [40, 70, 80, 91, 106, 120], "ex7 niveaux = énoncé")
ok(all(d == 480 / 2 ** k for k, (L, d) in enumerate(FM.DUREES7)) and [L for L, d in FM.DUREES7] == [85, 88, 91, 94, 97, 100], "ex7 durées")
egal(480 / 2 ** ((91 - 85) // 3) / 60, 2, 0, "ex7 tondeuse")
egal(480 / 2 ** ((106 - 85) // 3), 3.75, 2, "ex7 concert")
egal(106 - 20, 86, 0, "ex7 bouchons")
egal(480 / 2 ** ((94 - 85) // 3) / 60, 1, 0, "ex7 deux tondeuses")

# ---------------------------------------------------------------- exercice 8
sci(1 / 50e3, 2.0, 2, "ex8 période")
egal(1500 * 0.40, 600, 0, "ex8 aller-retour")
egal(FM.V_EAU * FM.DT_ECHO8 / 2, 300, 0, "ex8 profondeur")
egal(FM.PROF8, 300, 0, "ex8 profondeur de la figure")
egal(1500 * 0.12 / 2, 90, 0, "ex8 poissons")
egal(FM.PROF8 * FM.DT_BANC8 / FM.DT_ECHO8, 90, 0, "ex8 poissons sur la figure")
egal(340 * 0.40 / 2, 68, 0, "ex8 erreur de vitesse")
egal(1500 / 340, 4.4, 1, "ex8 rapport des vitesses")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if '"sol": 392' in b][0]
ok(lance(p9) == "do 3.82\nmi 3.03\nsol 2.55\nla 2.27", "ex9 sortie")
p9b = p9.rstrip("\n") + "\n    print(nom, 2 * notes[nom])\n"
ok(lance(p9b).split("\n")[-1] == "la 880", "ex9 ligne ajoutée")
ok(FM.NOTES9 == {"do": 262, "mi": 330, "sol": 392, "la": 440}, "ex9 notes de la figure")
egal(1 / (2 * 440) * 1e6, 1136, 0, "ex9 demi-période")

# ---------------------------------------------------------------- exercice 10
egal(FM.D10, 2.04, 2, "ex10 distance")
egal(340 * 0.050 / 2, 8.5, 1, "ex10 portée")
egal(340 * 0.050, 17, 0, "ex10 portée sans diviser")
egal(2 * 1.02 / 340 * 1000, 6.0, 1, "ex10 insecte plus proche")
egal(FM.PERIODE_CRIS10 * 1000, 50, 0, "ex10 cri suivant")

# ---------------------------------------------------------------- exercice 11
egal(2 * FM.T11_DIV, 7.8, 1, "ex11 deux périodes sur la figure")
egal(1 / 3.9e-3, 256, 0, "ex11 fréquence")
egal(FM.A11_SEUL * FM.SENS11, 0.20, 2, "ex11 amplitude sans caisse")
egal(FM.A11_CAISSE * FM.SENS11, 0.50, 2, "ex11 amplitude avec caisse")
egal(2.0 / 4000 * 1000, 0.50, 2, "ex11 bois")
egal(2.0 / 340 * 1000, 5.9, 1, "ex11 air")

# ---------------------------------------------------------------- exercice 12
egal(FM.DT12, 0.50, 2, "ex12 décalage")
egal(480 / 2 ** ((97 - 85) // 3), 30, 0, "ex12 à 97 dB")
egal(480 / 2 ** ((103 - 85) // 3), 7.5, 1, "ex12 près de la scène")
egal(FM.NIV12_LOIN - FM.BOUCHONS12, 77, 0, "ex12 bouchons")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
egal(2 * FM.D_FALAISE / FM.V_SON_C, 1.0, 1, "cours : écho de la falaise (schéma ajouté)")
egal(1 / 440 * 1000, 2.27, 2, "cours : période du la (microcontrôleur)")
ok("microcontrôleur" in COURS, "cours : microcontrôleur cité")

# ---------------------------------------------------------------- reprise du 27/11 (audit)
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
