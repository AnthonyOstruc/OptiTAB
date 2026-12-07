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


# ================================================================ contrôles propres à la notion 525
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_
import re as re_

spec_ = importlib.util.spec_from_file_location("fig525", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
g_ = 9.8


def longueurs(nom):
    L = []
    for m in re_.finditer(r"\\draw\[f[RVOB]\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FM.FIGURES[nom]):
        x1, y1, x2, y2 = map(float, m.groups())
        L.append(round(math_.hypot(x2 - x1, y2 - y1), 2))
    return sorted(L)


# ---------------------------------------------------------------- poids vers le centre de la Terre
for m in re_.finditer(r"\\draw\[fR\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FM.FIGURES["ex3_cor"]):
    x1, y1, x2, y2 = map(float, m.groups())
    ok(abs(x1 * (y2 - y1) - y1 * (x2 - x1)) < 0.01 and math_.hypot(x2, y2) < math_.hypot(x1, y1), "ex3 : flèche alignée sur le centre et dirigée vers lui")

# ---------------------------------------------------------------- longueurs des flèches
ok(longueurs("ex2_cor") == [round(FM.M_2 * g_ / FM.ECH_2, 2)], "ex2 : flèche")
egal(FM.M_2 * g_, 63.7, 1, "ex2 : 63,7 N")
egal(FM.M_2 * g_ / FM.ECH_2, 3.2, 1, "ex2 : 3,2 cm")
egal(4.0 * g_, 39.2, 1, "ex2 : 39,2 N")
egal(2.5 * g_, 24.5, 1, "ex2 : 24,5 N")
ok(longueurs("ex5_cor") == sorted([round(150 * g_ / 500, 2), round(150 * 1.6 / 500, 2)]), "ex5 : flèches")
egal(150 * g_, 1470, 0, "ex5 : 1 470 N")
egal(150 * 1.6, 240, 0, "ex5 : 240 N")
egal(1470 / 240, 6.1, 1, "ex5 : 6,1")
egal(1470 / 500, 2.9, 1, "ex5 : 2,9 cm")
egal(240 / 500, 0.5, 1, "ex5 : 0,5 cm")
egal(240 / g_, 24.5, 1, "ex5 : enfant de 25 kg")
ok(longueurs("ex7_cor")[0] == longueurs("ex7_cor")[1], "ex7 : flèches égales")
ok(longueurs("ex8_cor") == [round(2 * 450 * g_ / 4000, 2)], "ex8 : flèche")
ok(longueurs("ex12_cor") == [round(75 * g_ / 250, 2)], "ex12 : flèche")
ok(longueurs("ex11_cor")[0] == longueurs("ex11_cor")[1], "ex11 : portance = poids")
for nom_ in ("en2_cartable", "en3_globe", "en5_astronaute", "en7_terrelune", "en8_grue", "en9_abri", "en11_avion", "en12_elastique"):
    ok(longueurs(nom_) == [], f"{nom_} : aucune force dans l’énoncé")

# ---------------------------------------------------------------- ex1, ex4, ex6
egal(2.0 * g_, 19.6, 1, "ex1 : 19,6 N")
egal(2.0 * 1.6, 3.2, 1, "ex1 : 3,2 N")
egal(1.00 / 0.100, 10.0, 1, "ex4 : 10,0")
egal(1.95 / 0.200, 9.75, 2, "ex4 : 9,75")
ok(all(9.6 <= p / (m / 1000) <= 10.0 for m, p in FM.MESURES_4), "ex4 : quotients entre 9,6 et 10")
egal(0.75 / g_, 0.077, 3, "ex4 : 0,077 kg")
ok(all(abs(p - m * g_) < 0.12 for m, p in FM.MESURES_C), "cours : mesures cohérentes")
gd_ = dict(FM.G_ASTRES)
egal(1025 * gd_["Mars"], 3792.5, 1, "ex6 : 3 792,5 N")
egal(1025 * g_, 10045, 0, "ex6 : 10 045 N")
egal(1025 * gd_["Jupiter"], 25420, 0, "ex6 : 25 420 N")
ok(min(gd_, key=gd_.get) == "Lune" and max(gd_, key=gd_.get) == "Jupiter", "ex6 : extrêmes")

# ---------------------------------------------------------------- gravitation
egal(FM.M_TERRE * FM.M_LUNE / 1e47, 4.39, 2, "ex7 : produit des masses")
egal(FM.D_TL ** 2 / 1e17, 1.47, 2, "ex7 : d²")
egal(4.39 / 1.47, 2.99, 2, "ex7 : quotient des valeurs arrondies 2,99e30")
egal(FM.F_TL / 1e20, 2.0, 1, "ex7 : 2,0e20 N")
egal(FM.F_TL / 4 / 1e19, 5.0, 1, "ex7 : 5,0e19 N")
egal(2.0e30 * 5.97e24 / 1e55, 1.19, 2, "cours : produit Soleil-Terre")
egal(6.67e-11 * 2.0e30 * 5.97e24 / (1.5e11) ** 2 / 1e22, 3.5, 1, "cours : Soleil-Terre 3,5e22 N")
egal(6.67e-11 * 50 * 50 / 1e-7, 1.7, 1, "cours : deux élèves 1,7e-7 N")
egal(FM.F_12, 736, 0, "ex12 : 736 N")
egal(6.67e-11 * FM.M_TERRE * 75 / 1e16, 2.99, 2, "ex12 : numérateur")
egal(FM.R_TERRE ** 2 / 1e13, 4.06, 2, "ex12 : R²")
egal(75 * g_, 735, 0, "ex12 : 735 N")
egal(735 / 250, 2.9, 1, "ex12 : 2,9 cm")
egal(110 * g_, 1078, 0, "ex12 : 1 078 N")

# ---------------------------------------------------------------- grue, neige, planète, avion
egal(450 * g_, 4410, 0, "ex8 : 4 410 N")
egal(3 * 4410, 13230, 0, "ex8 : 13 230 N")
egal(12000 / g_, 1224, 0, "ex8 : 1 224 kg")
egal(8820 / 4000, 2.2, 1, "ex8 : 2,2 cm")
egal(FM.S_9 * FM.E_9, 1.8, 1, "ex9 : 1,8 m³")
egal(FM.S_9 * FM.E_9 * FM.RHO_9, 270, 0, "ex9 : 270 kg")
egal(270 * g_, 2646, 0, "ex9 : 2 646 N")
egal(FM.MAX_9 / g_, 204, 0, "ex9 : 204 kg")
egal(204 / 150, 1.36, 2, "ex9 : 1,36 m³")
egal(1.36 / 6.0, 0.23, 2, "ex9 : 0,23 m")
egal(30 * 2000 / 2646, 23, 0, "ex9 : règle de trois 23 cm")
egal(FM.LECT_10 / FM.M_10, 3.7, 1, "ex10 : 3,7 N/kg")
egal(FM.M_10 * g_, 49, 0, "ex10 : 49 N")
egal(FM.V_EAU_11 * 1.0 + FM.M_VIDE_11, 18500, 0, "ex11 : 18 500 kg")
egal(18500 * g_, 181300, 0, "ex11 : 181 300 N")
egal(150 / 3.6, 41.7, 1, "ex11 : 41,7 m/s")
egal(41.7 * 12, 500, 0, "ex11 : 500 m")

# ---------------------------------------------------------------- cours
egal(50 * g_, 490, 0, "cours : 490 N")
egal(147 / g_, 15, 0, "cours : 15 kg")
egal(0.250 * g_, 2.45, 2, "cours : 2,45 N")
egal(1025 * 3.7, 3792.5, 1, "cours : rover")
egal(270 * g_, 2646, 0, "cours : neige")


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
