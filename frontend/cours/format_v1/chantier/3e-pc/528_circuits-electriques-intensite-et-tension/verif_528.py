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


# ================================================================ contrôles propres à la notion 528
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig528", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- données des figures = données des textes
ok(FM.C_NOEUDS == (0.30, 0.18, 0.12) and FM.C_SERIE == (6.0, 3.5, 2.5) and FM.C_DERIV == 4.5, "figures du cours")
ok(FM.I3 == 0.25 and (FM.I4, FM.I4_L) == (0.45, 0.12) and (FM.U5_G, FM.U5_M) == (9.0, 5.6), "figures ex3 à ex5")
ok((FM.U6, FM.I6) == (4.5, (0.20, 0.30)) and (FM.U7, FM.N7, FM.I7, FM.I7_B) == (24.0, 10, 0.15, 0.10), "figures ex6, ex7")
ok(FM.I8 == (("radiateur", 8.7), ("bouilloire", 9.6), ("ordinateur", 0.6)) and FM.IMAX8 == 16, "figures ex8")
ok((FM.U9, FM.I9_L, FM.N9, FM.I9_P, FM.FUS9, FM.I9_C) == (12.0, 0.40, 3, 2.5, 5.0, 2.0), "données ex9")
ok(FM.U10 == 6.0 and (FM.I11, FM.I11_F, FM.I11_G) == (3.0, 1.2, 0.3), "figures ex10, ex11")
ok((FM.U12_P, FM.N12, FM.U12_D, FM.I12) == (1.5, 3, 3.2, 0.020), "figures ex12")

# ---------------------------------------------------------------- cours
I_, I1_, I2_ = FM.C_NOEUDS
egal(I1_ + I2_, I_, 2, "cours : loi des nœuds 0,30 = 0,18 + 0,12")
UG_, U1_, U2_ = FM.C_SERIE
egal(UG_ - U1_, U2_, 1, "cours : 6,0 − 3,5 = 2,5")
egal(0.25 * 1000, 250, 0, "cours : 250 mA")
egal(0.15 - 0.12, 0.03, 2, "cours : 0,03 A")
egal((0.15 - 0.12) * 1000, 30, 0, "cours : 30 mA")
egal(0.2 + 50 / 1000, 0.25, 2, "cours : 0,2 A + 50 mA = 0,25 A")
egal(8.7 + 9.6, 18.3, 1, "cours : multiprise 18,3 A")
ok(8.7 + 9.6 > 16, "cours : surcharge")
egal(12 - 8.9, 3.1, 1, "cours : 12 − 8,9 = 3,1 V")
egal(3 * 1.5, 4.5, 1, "cours : 3 piles de 1,5 V")

# ---------------------------------------------------------------- ex3 : ampèremètre
egal(FM.I3 * 1000, 250, 0, "ex3 : 250 mA")

# ---------------------------------------------------------------- ex4 : maquette de train
egal(FM.I4 - FM.I4_L, 0.33, 2, "ex4 : I2 = 0,33 A")
egal((FM.I4 - FM.I4_L) * 1000, 330, 0, "ex4 : 330 mA")
egal(FM.I4_L * 1000, 120, 0, "ex4 : 120 mA")
ok(2.5 < (FM.I4 - FM.I4_L) / FM.I4_L < 3, "ex4 : presque trois fois")
egal(FM.I4_L + FM.I4_L + (FM.I4 - FM.I4_L), 0.57, 2, "ex4 : 0,57 A")

# ---------------------------------------------------------------- ex5 : additivité
egal(FM.U5_G - FM.U5_M, 3.4, 1, "ex5 : U_L = 3,4 V")
egal(3.4 + 5.6, 9.0, 1, "ex5 : vérification")

# ---------------------------------------------------------------- ex6 : dérivation
egal(sum(FM.I6), 0.50, 2, "ex6 : 0,50 A")
egal(sum(FM.I6) * 1000, 500, 0, "ex6 : 500 mA")
egal(FM.U6 / 2, 2.25, 2, "ex6 : erreur 2,25 V")
egal(0 + FM.I6[1], 0.30, 2, "ex6 : 0,30 A")

# ---------------------------------------------------------------- ex7 : guirlandes
egal(FM.U7 / FM.N7, 2.4, 1, "ex7 : 2,4 V")
egal(FM.N7 * FM.I7_B, 1.0, 1, "ex7 : 1,0 A")
egal(FM.U7 / (FM.U7 / FM.N7), 10, 6, "ex7 : 10 fois trop de tension")
egal(FM.N7 - 1, 9, 0, "ex7 : 9 autres lampes")

# ---------------------------------------------------------------- ex8 : multiprise
tot8 = sum(i for _, i in FM.I8)
egal(tot8, 18.9, 1, "ex8 : 18,9 A")
ok(tot8 > FM.IMAX8, "ex8 : surcharge")
egal(8.7 + 0.6, 9.3, 1, "ex8 : 9,3 A sans la bouilloire")
ok(8.7 + 0.6 < 16, "ex8 : sous 16 A")

# ---------------------------------------------------------------- ex9 : fourgon
egal(FM.N9 * FM.I9_L, 1.2, 1, "ex9 : 1,2 A")
egal(FM.N9 * FM.I9_L + FM.I9_P, 3.7, 1, "ex9 : 3,7 A")
ok(FM.N9 * FM.I9_L + FM.I9_P < FM.FUS9, "ex9 : fusible tient")
egal(FM.N9 * FM.I9_L + FM.I9_P + FM.I9_C, 5.7, 1, "ex9 : 5,7 A")
ok(FM.N9 * FM.I9_L + FM.I9_P + FM.I9_C > FM.FUS9, "ex9 : fusible fond")

# ---------------------------------------------------------------- ex10 : court-circuit
egal(FM.U10 / 2, 3.0, 1, "ex10 : 3,0 V")
egal(FM.U10 - 0, 6.0, 1, "ex10 : 6,0 V")

# ---------------------------------------------------------------- ex11 : voilier
egal(FM.I11 - FM.I11_F - FM.I11_G, 1.5, 1, "ex11 : pompe 1,5 A")
egal(FM.I11_F + FM.I11_G, 1.5, 1, "ex11 : pompe arrêtée 1,5 A")
egal(1.2 + 0.3 + 1.5, 3.0, 1, "ex11 : vérification")

# ---------------------------------------------------------------- ex12 : lampe frontale
egal(FM.N12 * FM.U12_P, 4.5, 1, "ex12 : 4,5 V")
egal(FM.N12 * FM.U12_P - FM.U12_D, 1.3, 1, "ex12 : U_R = 1,3 V")
egal(20 / 1000, FM.I12, 3, "ex12 : 0,020 A")
egal(1.3 + 3.2, 4.5, 1, "ex12 : vérification")

# ---------------------------------------------------------------- valeurs écrites dans les figures
ok("$I = 0{,}30$ A" in FM.FIGURES["c_noeuds"] and "$I_1 = 0{,}18$ A" in FM.FIGURES["c_noeuds"] and "$I_2 = 0{,}12$ A" in FM.FIGURES["c_noeuds"], "figure c_noeuds")
ok("$U_2 = 2{,}5$ V" in FM.FIGURES["c_tensions"] and "$U_1 = 4{,}5$ V" in FM.FIGURES["c_tensions"], "figure c_tensions")
ok("$0{,}33$ A" in FM.FIGURES["ex4_cor"] and "$0{,}33$ A" not in FM.FIGURES["en4_train"], "figure ex4 : réponse absente de l'énoncé")
ok("$U_L = 3{,}4$ V" in FM.FIGURES["ex5_cor"] and "3{,}4" not in FM.FIGURES["en5_tensions"], "figure ex5")
ok("$I = 0{,}50$ A" in FM.FIGURES["ex6_cor"] and "0{,}50" not in FM.FIGURES["en6_derivation"], "figure ex6")
ok("18{,}9" in FM.FIGURES["ex8_cor"] and "18{,}9" not in FM.FIGURES["en8_multiprise"], "figure ex8")
ok("$1{,}5$ A" in FM.FIGURES["ex11_cor"] and "$1{,}5$ A" not in FM.FIGURES["en11_voilier"], "figure ex11")
ok("$U_R = 1{,}3$ V" in FM.FIGURES["ex12_cor"] and "1{,}3" not in FM.FIGURES["en12_frontale"], "figure ex12")
ok("$0{,}25$ A" in FM.FIGURES["ex3_cor"] and FM.FIGURES["en3_ampere"].count("$0{,}25$ A") == 1, "figure ex3 : position 2 inconnue dans l'énoncé")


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
