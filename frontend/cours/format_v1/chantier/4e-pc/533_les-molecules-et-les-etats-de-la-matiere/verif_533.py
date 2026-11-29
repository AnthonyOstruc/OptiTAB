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
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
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


# ================================================================ contrôles propres à la notion 533
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math as m_

spec_ = importlib.util.spec_from_file_location("fig533", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 4e : images et longueur du cours
ok(9000 <= len(COURS) <= 12500, f"cours de 4e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for bloc_ in EXOS.split("\n===\n"):
    if "Id: " not in bloc_:
        continue
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(PLAN_["exercices"][id_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in PLAN_["exercices"].values() for n in v), "texte de remplacement pour chaque figure")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e (notion de 3e)")

# ---------------------------------------------------------------- modèles : mêmes molécules avant / après
for nom_, t_ in FM.COMPTES.items():
    if nom_ != "ex4_hauteurs":
        ok(len(set(t_)) == 1, f"{nom_} : même nombre de molécules dans chaque dessin {t_}")
ok(FM.COMPTES["c_compression"] == (8, 8) and FM.COMPTES["ex3_cor"] == (8, 8), "seringues : 8 molécules d’air")
ok(FM.COMPTES["masse_fusion"] == (9, 9), "c_masse : 9 molécules")
ok(FM.COMPTES["c_volume"] == (12, 12) and FM.COMPTES["ex4_cor2"] == (12, 12) and FM.COMPTES["ex12_cor"] == (12, 12), "12 molécules")
ok(FM.COMPTES["ex5_cor2"] == (15, 15, 15), "ex5 : 15 molécules aux trois instants")
h_liq_, h_sol_ = FM.COMPTES["ex4_hauteurs"]
ok(h_sol_ < h_liq_, "cire : le solide occupe moins de place que le liquide dans le dessin")

# ---------------------------------------------------------------- cours
egal(FM.M_FLACON_C + FM.M_GLACE_C, 74.3, 1, "cours : 54,3 + 20,0 = 74,3 g")
ok("$54{,}3 + 20{,}0 = 74{,}3$" in COURS, "cours : calcul de la masse du flacon")
egal(FM.F_GLACE * 1000, 1090, 0, "cours : 1 L donne 1,09 L de glace")
egal(100 * FM.F_GLACE, 109, 0, "cours : 100 mL donnent 109 mL de glace")
egal(FM.N_GOUTTE / 1e21, 1.7, 1, "cours : 1,7e21 molécules par goutte")
egal(FM.N_GOUTTE / 1e18, 1700, 0, "cours : 1 700 milliards de milliards")
ok(1e-3 / FM.TAILLE > 3e6, "cours : plus de 3 millions de molécules par mm")
egal(FM.N_GOUTTE / (FM.V_GOUTTE / 18 * 6.02e23), 1.0, 1, "goutte : 1,7e21 cohérent avec 0,05 g d’eau")
ok(FM.C_PURE[1][1] == 0 and FM.C_PURE[2][1] == 0 and (FM.C_PURE[1][0], FM.C_PURE[2][0]) == (4, 13), "cours : palier de 4 à 13 min à 0 °C")
ok(all(FM.C_SALEE[i][1] > FM.C_SALEE[i + 1][1] for i in range(3)), "cours : l’eau salée n’a pas de palier")

# ---------------------------------------------------------------- ex1
egal(1.7 / 8, 0.21, 2, "ex1 : 1,7 / 8 = 0,21")
egal(FM.N_GOUTTE / FM.POP / 1e11, 2.1, 1, "ex1 : 2,1e11 par habitant")
egal(FM.N_GOUTTE / FM.POP / 1e9, 212.5, 1, "ex1 : environ 210 milliards")
egal(1e-3 / FM.TAILLE / 1e6, 3.3, 1, "ex1 : 3,3e6 molécules pour 1 mm")
egal(1 / 3, 0.33, 2, "ex1 : 0,33e7")

# ---------------------------------------------------------------- ex2, ex3
ok(FM.TITRES2[3].startswith("4. bac") and FM.REP2[1].startswith("2. liquéfaction"), "ex2 : vignettes et réponses alignées")
ok("2. liquéfaction" in FM.FIGURES["ex2_cor"] and "liquéfaction" not in FM.FIGURES["en2_cuisine"], "ex2 : réponses absentes de l’énoncé")
egal(FM.V3_AV / FM.V3_AP, 2, 0, "ex3 : volume divisé par 2")
ok("les mêmes $8$ molécules" in FM.FIGURES["ex3_cor"], "ex3 : les mêmes 8 molécules")

# ---------------------------------------------------------------- ex4
egal(FM.V4_S - FM.V4_L, -8, 0, "ex4 : -8 mL")
egal(FM.V4_L * FM.F_GLACE, 64.31, 2, "ex4 : 64,31 mL")
egal(round(FM.V4_L * FM.F_GLACE), 64, 0, "ex4 : environ 64 mL")
ok("? g" in FM.FIGURES["en4_cire"] and "51$ mL" not in FM.FIGURES["en4_cire"], "ex4 : réponses absentes de l’énoncé")
ok(f"${FM.fr(FM.M4)}$ g" in FM.FIGURES["ex4_cor"], "ex4 : 46,0 g dans le corrigé")
ok(abs(0.022 * FM.V4_S / (0.022 * FM.V4_L) - 51 / 59) < 1e-9, "ex4 : hauteurs des pots proportionnelles aux volumes")

# ---------------------------------------------------------------- ex5
c5_ = FM.C5
ok(c5_[1] == (4, 0) and c5_[2] == (12, 0), "ex5 : palier de 4 à 12 min à 0 °C")
egal(c5_[2][0] - c5_[1][0], 8, 0, "ex5 : 8 min")
pente_s_ = (c5_[1][1] - c5_[0][1]) / (c5_[1][0] - c5_[0][0])
pente_l_ = (c5_[3][1] - c5_[2][1]) / (c5_[3][0] - c5_[2][0])
egal(pente_s_, 4, 0, "ex5 : glace +4 °C/min")
egal(pente_l_, 2, 0, "ex5 : eau liquide +2 °C/min (capacité thermique environ double)")
egal(c5_[0][1] + pente_s_ * 2, -8, 0, "ex5 : -8 °C à 2 min (solide)")
egal(c5_[2][1] + pente_l_ * (16 - 12), 8, 0, "ex5 : 8 °C à 16 min (liquide)")
ok("$8$ min" in FM.FIGURES["ex5_cor"] and "$8$ min" not in FM.FIGURES["en5_courbe"], "ex5 : durée absente de l’énoncé")

# ---------------------------------------------------------------- ex6 (parfum)
egal(FM.M7_AV - FM.M7_AP, 0.6, 1, "ex6 : 0,6 g")
ok("$4$ m" in FM.FIGURES["en7_parfum"], "ex6 : 4 m dans la figure")

# ---------------------------------------------------------------- ex7 (lunettes)
ok((FM.T8_DEHORS, FM.T8_DEDANS) == (-2, 20), "ex7 : -2 °C et 20 °C")
ok("buée" in FM.FIGURES["en8_lunettes"], "ex7 : buée observée dans l’énoncé")

# ---------------------------------------------------------------- ex8 (sel)
sel_ = dict(FM.SEL10)
ok(sel_[0] == 0 and sel_[10] == -6 and sel_[20] == -13 and sel_[30] == -21, "ex8 : points du graphique")
egal(FM.M10_LU, 15.7, 1, "ex8 : lecture à -10 °C : 15,7 g")
egal(round(FM.M10_LU), 16, 0, "ex8 : environ 16 g")
BRINE_ = [(0, 0.0), (5, -3.0), (10, -6.6), (15, -10.9), (20, -16.5), (23.3, -21.1)]   # % en masse de NaCl, °C (tables ASHRAE)


def gel_(w):
    for (a_, ta_), (b_, tb_) in zip(BRINE_, BRINE_[1:]):
        if a_ <= w <= b_:
            return ta_ + (tb_ - ta_) * (w - a_) / (b_ - a_)
    raise ValueError(w)


for g_, t_ in FM.SEL10[1:]:
    w_ = g_ / (100 + g_) * 100
    ok(abs(t_ - gel_(w_)) <= 0.5, f"ex8 : {g_} g de sel : {t_} °C contre {gel_(w_):.1f} °C dans les tables")
ok("16$ g" in FM.FIGURES["ex10_cor"] and "16$ g" not in FM.FIGURES["en10_graphe"], "ex8 : lecture absente de l’énoncé")

# ---------------------------------------------------------------- ex9 (casserole)
egal(FM.M11_AV - FM.M11_AP, 70, 0, "ex9 : 70 g")

# ---------------------------------------------------------------- ex10 (carboglace)
egal(FM.V12_GAZ, 110, 0, "ex10 : 110 L")
egal(FM.V12_GAZ * 1000, 110000, 0, "ex10 : 110 000 cm³")
egal(FM.V12_GAZ * 1000 / FM.V12_BLOC, 846, 0, "ex10 : 846 fois")
egal(1 / 44 * 24.0, 0.55, 2, "ex10 : 0,55 L de CO2 gazeux par gramme à 20 °C")
egal(FM.M12 / 1.56, 128, 0, "ex10 : bloc de 200 g ≈ 130 cm³ (carboglace : 1,56 g/cm³)")
egal(FM.V12_BLOC ** (1 / 3), 5.1, 1, "ex10 : cube de 5,1 cm")
egal((FM.V12_GAZ * 1000) ** (1 / 3), 47.9, 1, "ex10 : cube de 48 cm")

# ---------------------------------------------------------------- données physiques
egal(1 / FM.F_GLACE, 0.917, 3, "glace : 0,917 kg/L")
egal(1 / FM.F_GLACE, 0.92, 2, "glace : environ 0,92 kg par litre")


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
