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


# ================================================================ contrôles propres à la notion 522
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_

spec_ = importlib.util.spec_from_file_location("fig522", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

PL_ = {n: (d, dist, rho, tell) for n, d, dist, rho, _, tell in FM.PLANETES}
C_ = FM.C_KMS
UA_ = 1.5e8
AL_ = 9.5e12

# ---------------------------------------------------------------- données des planètes
ok([n for n, *_ in FM.PLANETES] == ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"], "ordre des planètes")
ok([n for n, v in PL_.items() if v[3]] == ["Mercure", "Vénus", "Terre", "Mars"], "telluriques")
ok(all(PL_[a][1] < PL_[b][1] for a, b in zip(list(PL_)[:-1], list(PL_)[1:])), "distances croissantes")
ok(max(PL_, key=lambda n: PL_[n][0]) == "Jupiter", "Jupiter la plus grosse")
ok(max(PL_, key=lambda n: PL_[n][2]) == "Terre", "Terre la plus dense")
ok([n for n, v in PL_.items() if v[2] < 1] == ["Saturne"], "seule Saturne moins dense que l'eau")
egal(143000 / 12760, 11.2, 1, "Jupiter / Terre")
egal(PL_["Neptune"][1] / 150, 30, 0, "Neptune 30 ua")
egal(PL_["Mars"][1] / 150, 1.52, 2, "Mars 1,52 ua")
egal(5.2 * 150, 780, 0, "Jupiter 780 Mkm")
egal(PL_["Saturne"][1] / 150, 9.53, 2, "Saturne 9,53 ua")
egal(165 * 1.5e8 / 1e10, 2.475, 3, "Voyager 2,5e10 km")
egal(165 / 30, 5.5, 1, "Voyager 5,5 fois Neptune")
# figures : rayons à l'échelle, rapport Jupiter / Terre
r_ = {n: d / 2 * FM.K_PL for n, (d, *_) in PL_.items()}
egal(r_["Jupiter"] / r_["Terre"], 11.2, 1, "figure planètes : rapport des rayons")
egal(4.5e9 / (1 / FM.K_PL) / 100 / 100, 4.2, 1, "Neptune à l'échelle des tailles : ≈ 415 m (centaines de m)")
ok(min(b - a for a, b in zip(FM.X_PL, FM.X_PL[1:])) >= 0.849, "planètes espacées")

# ---------------------------------------------------------------- lumière
egal(1.5e8 / C_, 500, 0, "Soleil 500 s")
ok(divmod(500, 60) == (8, 20), "8 min 20 s")
egal(3.84e5 / C_, 1.28, 2, "Lune 1,28 s")
egal(3.0e5 * 365 * 24 * 3600 / 1e12, 9.46, 2, "année-lumière 9,46e12 km")
egal(365 * 24 * 3600 / 1e7, 3.15, 2, "un an 3,15e7 s")
egal(4.2 * AL_ / 1e13, 3.99, 2, "Proxima 4,0e13 km")
egal(2.25e8 / C_, 750, 0, "Mars 750 s")
egal(750 / 60, 12.5, 1, "12,5 min")
egal(2.25e8 / 3.84e5, 586, 0, "Mars / Lune 586")
egal(FM.D9_KM / C_, 2100, 0, "sonde 2 100 s")
egal(2100 / 60, 35, 0, "35 min")
egal(FM.D9_KM / UA_, 4.2, 1, "sonde 4,2 ua")
egal(5.2 - 1, 4.2, 1, "Terre entre Soleil et Jupiter")
egal(1.5e6 / C_, 5, 0, "Webb 5 s")
egal(8.6 * AL_ / 1e13, 8.17, 2, "Sirius 8,2e13 km")
egal(13.8 - 13, 0.8, 1, "0,8 milliard d'années")
ok(round(4.2 * AL_ / UA_, -4) == 270000, "Proxima ≈ 270 000 ua")
t_h = 4.0e13 / 6.0e4
egal(t_h / 1e8, 6.67, 2, "voyage 6,7e8 h")
ok(round(t_h / 8760, -3) == 76000, "voyage 76 000 ans")
ok(round(4.2 * AL_ / 6.0e4 / 8760, -3) == 76000, "voyage (valeur non arrondie) 76 000 ans")

# ---------------------------------------------------------------- tailles
egal(10 ** -10 / 10 ** -15, 1e5, 0, "atome / noyau")
egal(1.3e7 / 1e3, 1.3e4, 0, "Terre en km")
egal(1e21 / 1e13, 1e8, 0, "Voie lactée / système solaire")
ok([e for _, e, _ in FM.TAILLES] == sorted(e for _, e, _ in FM.TAILLES), "tailles rangées")
ok(-10 < math_.log10(3e-10) < -5, "molécule d'eau entre B et C")
ok([n for n, _, _ in FM.TAILLES2] == ["noyau", "atome", "cellule", "être humain", "Terre"], "ex2 : A à E")

# ---------------------------------------------------------------- éléments
ok(sum(p for _, p in FM.UNIVERS) == 100 and sum(p for _, p in FM.CORPS) == 100, "compositions à 100 %")
egal(74 + 24, 98, 0, "H + He")
egal(65 + 18 + 10 + 3, 96, 0, "O C H N")
egal(4 - 2, 2, 0, "hélium : 2 neutrons")

# ---------------------------------------------------------------- masses volumiques
egal(6.42e23 / 1.63e20, 3939, 0, "Mars 3 940 kg/m3")
egal(5.97e24 / 1.08e21, 5528, 0, "Terre 5 500 kg/m3")
egal(FM.FACT10 * FM.RHO_TERRE, 8.8, 1, "planète X 8,8")
ok(FM.FACT10 * FM.RHO_TERRE > 7.9, "X plus dense que le fer")
egal(5.5 / 1.6, 3.4, 1, "rapport tellurique / géante min")
egal(5.5 / 0.69, 8.0, 0, "rapport max ≈ 8")
egal(3.9 / 1.6, 2.4, 1, "rapport min ≈ 2")

# ---------------------------------------------------------------- maquette
pos_ = {n: u * FM.MAQ_M_PAR_UA for n, u in FM.UA_MAQ}
egal(pos_["Terre"], 2.0, 1, "maquette Terre")
egal(pos_["Mars"], 3.04, 2, "maquette Mars")
egal(pos_["Jupiter"], 10.4, 1, "maquette Jupiter")
egal(pos_["Saturne"], 19.08, 2, "maquette Saturne")
egal(pos_["Uranus"], 38.4, 1, "maquette Uranus")
egal(pos_["Neptune"], 60.2, 1, "maquette Neptune")
ok(pos_["Neptune"] < FM.COUR_M, "Neptune dans la cour")
egal(1.4e6 / 1.5e8, 0.0093, 4, "rapport Soleil")
egal(1.4e6 / 1.5e8 * 2, 0.0187, 4, "Soleil 1,9 cm")
egal(12760 / 1.5e8 * 2 * 1e4, 1.70, 2, "Terre 1,7e-4 m")

# ---------------------------------------------------------------- transfert Terre-Mars : demi-ellipse tangente aux deux orbites
egal(FM.C11 + FM.A11, round(FM.R_T11, 6), 6, "périhélie sur l'orbite terrestre")
egal(FM.C11 - FM.A11, round(-FM.R_M11, 6), 6, "aphélie sur l'orbite de Mars")
egal(math_.sqrt(FM.A11 ** 2 - FM.B11 ** 2), round(abs(FM.C11), 6), 6, "Soleil au foyer de l'ellipse")
egal(sum(FM.MOIS11), 30, 0, "mission 30 mois")
egal(30 / 12, 2.5, 1, "2,5 ans")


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
