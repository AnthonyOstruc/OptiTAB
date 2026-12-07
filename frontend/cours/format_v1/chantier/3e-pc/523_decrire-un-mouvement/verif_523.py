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


# ================================================================ contrôles propres à la notion 523
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as math_

spec_ = importlib.util.spec_from_file_location("fig523", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def ecarts(xs):
    return [round(b - a, 6) for a, b in zip(xs, xs[1:])]


# ---------------------------------------------------------------- chronophotographies du cours
e_ = {k: ecarts(v) for k, v in FM.CHRONO.items()}
ok(len(set(e_["uniforme"])) == 1, "uniforme : écarts égaux")
ok(all(a < b for a, b in zip(e_["accéléré"], e_["accéléré"][1:])), "accéléré : écarts croissants")
ok(all(a > b for a, b in zip(e_["ralenti"], e_["ralenti"][1:])), "ralenti : écarts décroissants")
ok(min(min(v) for v in e_.values()) > 0.16, "points séparés (diamètre 0,16)")
# trajectoires
pa_ = [FM.para(i) for i in range(9)]
d_ = [math_.dist(a, b) for a, b in zip(pa_, pa_[1:])]
ok(all(a > b for a, b in zip(d_[:4], d_[1:4])) and all(a < b for a, b in zip(d_[4:], d_[5:])), "ballon : ralenti puis accéléré")
yc_ = [2.5 - 0.15 * i - 0.045 * i * i for i in range(7)]
ok(all(a < b for a, b in zip(ecarts([-y for y in yc_]), ecarts([-y for y in yc_])[1:])), "bille : accélérée")

# ---------------------------------------------------------------- palet (ex3)
ok(ecarts(FM.P3) == [2.0, 1.8, 1.6, 1.4, 1.2], "palet : écarts")
egal(FM.P3[-1] - FM.P3[0], 8.0, 1, "palet : 8,0 m")
egal(8.0 / 5, 1.6, 1, "palet : 1,6 m/s")
egal(1.6 * 3.6, 5.8, 1, "palet : 5,8 km/h")

# ---------------------------------------------------------------- 100 m (ex4)
egal(FM.D4 / FM.T4, 8.26, 2, "100 m : 8,26 m/s")
egal(FM.D4 / FM.T4 * 3.6, 29.8, 1, "100 m : 29,8 km/h")
egal(400 / (FM.D4 / FM.T4), 48.4, 1, "400 m : 48,4 s")
egal(12.1 / 100, 0.121, 3, "erreur 0,121")
egal(8.26 / 3.6, 2.3, 1, "erreur 2,3 km/h")

# ---------------------------------------------------------------- vélo (ex5)
ok(FM.V_VELO == [(0, 0), (20, 6), (80, 6), (100, 0)], "vélo : points")
egal(6 * 3.6, 21.6, 1, "vélo : 21,6 km/h")
egal(6 * (80 - 20), 360, 0, "vélo : 360 m")

# ---------------------------------------------------------------- durées (ex6)
dur_ = [d / v for _, d, v in FM.TRAJETS6]
egal(dur_[0], 0.5, 1, "coureur 0,5 h")
egal(dur_[1] * 60, 9.6, 1, "voiture 9,6 min")
egal(0.6 * 60, 36, 0, "36 s")
egal(dur_[2], 1.43, 2, "TGV 1,43 h")
egal((dur_[2] - 1) * 60, 26, 0, "TGV 26 min")
egal(1.43 * 300, 429, 0, "vérification 429 km")
ok((8 * 60 + 15 + 86) == 9 * 60 + 41, "arrivée 9 h 41")
egal(300 / 430, 0.7, 1, "erreur 0,7 h")

# ---------------------------------------------------------------- station (ex7)
d7 = 2 * math_.pi * FM.R_ORB7
egal(d7, 42537, 0, "orbite 42 537 km")
ok(round(d7 / (FM.T7_MIN / 60), -2) == 27700, "station 27 700 km/h")
ok(round(d7 / (FM.T7_MIN / 60) / 3.6, -2) == 7700, "station 7 706 m/s")
egal(1440 / FM.T7_MIN, 15.7, 1, "15,7 tours")
egal(FM.R_ORB7 - FM.R_TERRE7, 400, 0, "altitude 400 km")

# ---------------------------------------------------------------- kayak (ex8)
g8 = ecarts(FM.K8)
ok([round(g, 1) for g in g8] == [1.4, 2.1, 2.5, 2.5, 2.5, 2.5], f"kayak : écarts {g8}")
egal(FM.K8[-1], 13.5, 1, "kayak : 13,5 m")
egal(13.5 / 6, 2.25, 2, "kayak : 2,25 m/s")
egal(2.5 * 3.6, 9, 0, "kayak : 9 km/h")
egal(2.5 / 3.6, 0.7, 1, "erreur 0,7 km/h")

# ---------------------------------------------------------------- radar (ex9)
egal(FM.D9 / FM.T9A, 16.7, 1, "A : 16,7 m/s")
egal(FM.D9 / FM.T9A * 3.6, 60, 0, "A : 60 km/h")
egal(17 * 3.6, 61.2, 1, "arrondi trop tôt 61,2")
egal(FM.D9 / FM.T9B, 12.5, 1, "B : 12,5 m/s")
egal(FM.D9 / FM.T9B * 3.6, 45, 0, "B : 45 km/h")
egal(FM.LIM9 / 3.6, 13.9, 1, "50 km/h = 13,9 m/s")
egal(FM.D9 / (FM.LIM9 / 3.6), 1.8, 1, "1,8 s")
egal(1.5 / 25, 0.06, 2, "erreur 0,06")

# ---------------------------------------------------------------- marathon (ex10)
ok(FM.D10 == [(0, 0), (30, 10)], "marathon : points")
egal(10 / 0.5, 20, 0, "20 km/h")
egal(25 * 0.5, 12.5, 1, "12,5 km à 25 km/h")
egal(42.195 / 20, 2.11, 2, "2,11 h")
egal((42.195 / 20 - 2) * 60, 6.6, 1, "6,6 min")
egal(20 / 3.6, 5.6, 1, "5,6 m/s")
egal(20 * 3.6, 72, 0, "erreur 72")
egal(10 / 30, 0.33, 2, "0,33 km/min")

# ---------------------------------------------------------------- parachute (ex11)
egal(FM.v11(12), 50, 0, "50 m/s à 12 s")
egal(FM.v11(30), 50, 0, "palier")
egal(FM.v11(50), 5, 0, "5 m/s à 50 s")
egal(FM.v11(65), 5, 0, "5 m/s ensuite")
egal(50 * 3.6, 180, 0, "180 km/h")
egal(50 * (45 - 12), 1650, 0, "1 650 m")
chute_ = sum(FM.v11(k / 1000) for k in range(50000)) / 1000
ok(abs(chute_ - 2187.5) < 1, "distance parcourue en 50 s ≈ 2 188 m")
ok(abs(4000 - chute_ - 1800) < 20, "≈ 1 800 m du sol à 50 s")
egal(1800 / 5, 360, 0, "360 s")

# ---------------------------------------------------------------- ascenseur (ex12)
pts = FM.V_ASC
aire_ = sum((t2 - t1) * (v1 + v2) / 2 for (t1, v1), (t2, v2) in zip(pts, pts[1:]))
egal(aire_, 272, 0, "hauteur 272 m (aire sous la courbe)")
egal(8 * 3.6, 28.8, 1, "28,8 km/h")
egal(8 * 30, 240, 0, "240 m")
egal(272 / 38, 7.16, 2, "7,16 m/s")
# vélo : distance totale cohérente
egal(sum((t2 - t1) * (v1 + v2) / 2 for (t1, v1), (t2, v2) in zip(FM.V_VELO, FM.V_VELO[1:])), 480, 0, "vélo : 480 m au total")

# ---------------------------------------------------------------- cours
egal(10 * 30, 300, 0, "cours : tramway 300 m")
egal(10 * 3.6, 36, 0, "cours : 36 km/h")
egal(90 / 3.6, 25, 0, "cours : 25 m/s")
egal(45 / 1.5, 30, 0, "cours : 30 km/h")
egal(9 / 4.5, 2, 0, "cours : 2 h")
egal(2 * math_.pi * 384000 / 1e6, 2.41, 2, "cours : Lune 2,41e6 km")
egal(2.41e6 / 655, 3679, 0, "cours : Lune 3 700 km/h")
egal(27.3 * 24, 655, 0, "cours : 655 h")
egal(2 * math_.pi * 30, 188, 0, "cours : grande roue 188 m")
egal(188 / 600, 0.31, 2, "cours : 0,31 m/s")
egal(300 / 3.6, 83, 0, "cours : TGV 83 m/s")
egal(450 / 300, 1.5, 1, "cours : 1,5 h")
egal(30 * 3.6, 108, 0, "cours : guépard 108 km/h")
egal(6.0 / 2.0, 3.0, 1, "cours : palet 3,0 m/s")
egal(5 / 0.5, 10, 0, "cours : coureur 10 km/h")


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
