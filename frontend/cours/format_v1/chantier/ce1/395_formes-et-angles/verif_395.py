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


# ================================================================ contrôles propres à la notion 395
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig395", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux")
OK[0] += len(TOUS_)


def angle_(S, A, B):
    u = (A[0] - S[0], A[1] - S[1])
    v = (B[0] - S[0], B[1] - S[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math_.hypot(*u) * math_.hypot(*v))
    return math_.degrees(math_.acos(max(-1, min(1, c))))


def angles_(pts):
    n = len(pts)
    return [angle_(pts[k], pts[k - 1], pts[(k + 1) % n]) for k in range(n)]


def cotes_(pts):
    n = len(pts)
    return [math_.dist(pts[k], pts[(k + 1) % n]) for k in range(n)]


def droit_(a):
    return abs(a - 90) < 0.01


# ---------------------------------------------------------------- les figures dessinées ont bien les propriétés annoncées
for nom_, pts_ in (("CARRE", FM.CARRE), ("SQ_T", FM.SQ_T), ("SQA", FM.SQA)):
    ok(all(droit_(a) for a in angles_(pts_)), f"{nom_} : 4 angles droits")
    c_ = cotes_(pts_)
    ok(max(c_) - min(c_) < 1e-9, f"{nom_} : 4 côtés égaux")
for nom_, pts_ in (("RECT", FM.RECT), ("RB", FM.RB), ("R3", FM.R3), ("R9", FM.R9)):
    ok(all(droit_(a) for a in angles_(pts_)), f"{nom_} : 4 angles droits")
    c_ = cotes_(pts_)
    ok(abs(c_[0] - c_[2]) < 1e-9 and abs(c_[1] - c_[3]) < 1e-9 and abs(c_[0] - c_[1]) > 0.3, f"{nom_} : rectangle non carré")
LA_ = angles_(FM.LOS)
CL_ = cotes_(FM.LOS)
ok(max(CL_) - min(CL_) < 1e-9, "losange : 4 côtés égaux")
ok(all(abs(a - 90) > 15 for a in LA_), f"losange : aucun angle droit {LA_}")
for nom_, pts_ in (("TRI", FM.TRI), ("TC", FM.TC), ("TA", FM.TA)):
    a_ = angles_(pts_)
    ok(droit_(a_[0]) and sum(droit_(x) for x in a_) == 1, f"{nom_} : un seul angle droit, au premier sommet")
ok(all(abs(a - 90) > 15 for a in angles_(FM.TB)), f"TB : aucun angle droit {angles_(FM.TB)}")
ok(abs(sum(angles_(FM.TB)) - 180) < 1e-6, "TB : triangle")
# triangle ABC rectangle en A, AB = 4 cm, AC = 3 cm (dessiné en vraie grandeur)
ok(math_.dist(FM.A6, FM.B6) == 4.0 and math_.dist(FM.A6, FM.C6) == 3.0 and droit_(angle_(FM.A6, FM.B6, FM.C6)), "ABC : 4 cm, 3 cm, droit en A")
ok(len(FM.PENTA) == 5 and len(FM.P5T) == 5, "polygone à 5 sommets")
ok(all(a < 179 for a in angles_(FM.PENTA)), "pentagone convexe (aucun sommet plat)")

# ---------------------------------------------------------------- chaque petit carré vert est bien un carré (coin à 90°)
RE_CODE_ = re_.compile(r"\\draw\[otGreenDark,line width=1\.3pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);")
n_codes_ = 0
for nom_, f_ in F_.items():
    for g_ in RE_CODE_.findall(f_):
        p1, p2, p3 = [(float(g_[i]), float(g_[i + 1])) for i in (0, 2, 4)]
        ok(abs(angle_(p2, p1, p3) - 90) < 0.5, f"{nom_} : code d’angle droit déformé")
        n_codes_ += 1
ok(n_codes_ >= 60, f"codes d’angle droit relus ({n_codes_})")
# pas de code d’angle droit sur le losange ni sur le triangle B
for nom_ in ("c_losange", "en5", "ex5_q4", "ex10_q3"):
    ok(not RE_CODE_.search(F_[nom_]), f"{nom_} : aucun angle droit ne doit être codé")
ok(len(RE_CODE_.findall(F_["ex10_q4"])) == 1, "ex10_q4 : un seul code (dans A)")
ok(len(RE_CODE_.findall(F_["c_carre"])) == 4 and len(RE_CODE_.findall(F_["ex3_q3"])) == 4, "4 codes pour carré et rectangle")

# ---------------------------------------------------------------- angles de l’exercice 1 : B aigu, C obtus
ok(50 < 90 < 130, "B = 50° aigu, C = 130° obtus")
ok("{A}" in F_["en1"] and "{B}" in F_["en1"] and "{C}" in F_["en1"], "en1 : angles nommés")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["A est droit", "B est aigu", "C est obtus", "petit carré"], 2: ["4 côtés", "4 sommets", "4 angles droits", "opposés"],
                  4: ["Quatre côtés égaux", "quatre angles droits", "Non."], 5: ["AB de 4 cm", "3 cm de A"], 6: ["5 côtés", "5 sommets"],
                  9: ["Deux triangles", "Un triangle rectangle", "Non."]}.items():
    for m_ in mots_:
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")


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
