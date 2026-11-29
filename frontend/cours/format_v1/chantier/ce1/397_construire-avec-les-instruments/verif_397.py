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


# ================================================================ contrôles propres à la notion 397
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig397", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)


def ang_(S, A, B):
    u = (A[0] - S[0], A[1] - S[1])
    v = (B[0] - S[0], B[1] - S[1])
    return math_.degrees(math_.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / (math_.hypot(*u) * math_.hypot(*v))))))


def rect_ok_(pts, L, l, nom):
    A, B, C, D = pts
    ok(abs(math_.dist(A, B) - L) < 1e-9 and abs(math_.dist(C, D) - L) < 1e-9, f"{nom} : côtés de {L} cm")
    ok(abs(math_.dist(B, C) - l) < 1e-9 and abs(math_.dist(D, A) - l) < 1e-9, f"{nom} : côtés de {l} cm")
    for k in range(4):
        ok(abs(ang_(pts[k], pts[k - 1], pts[(k + 1) % 4]) - 90) < 1e-6, f"{nom} : angle droit en {'ABCD'[k]}")


# ---------------------------------------------------------------- constructions en vraie grandeur
rect_ok_((FM.A0, FM.B0, FM.C0, FM.D0), 6, 3, "cours 6 × 3")
rect_ok_((FM.A2, FM.B2, FM.C2, FM.D2), 5, 3, "5201 : 5 × 3")
rect_ok_((FM.A3, FM.B3, FM.C3, FM.D3), 4, 2, "5202 : 4 × 2")
rect_ok_((FM.A5, FM.B5, FM.C5, FM.D5), 3, 3, "5204 : carré de 3")
rect_ok_((FM.A7, FM.B7, FM.C7, FM.D7), 6, 2, "5206 : 6 × 2")
rect_ok_((FM.A9, FM.B9, FM.C9, FM.D9), 5, 2, "5208 : 5 × 2")
rect_ok_((FM.A10, FM.B10, FM.C10, FM.D10), 4, 4, "6464 : carré de 4")
ok(math_.dist(FM.A4, FM.B4) == 4 and math_.dist(FM.A4, FM.C4) == 3 and abs(ang_(FM.A4, FM.B4, FM.C4) - 90) < 1e-9, "5203 : triangle 4 × 3 rectangle en A")
ok(math_.dist(FM.TA0, FM.TB0) == 5 and math_.dist(FM.TA0, FM.TC0) == 2 and abs(ang_(FM.TA0, FM.TB0, FM.TC0) - 90) < 1e-9, "cours : triangle 5 × 2")
ok(math_.dist(FM.B10, FM.C10f) == 3 and math_.dist(FM.B10, FM.C10) == 4, "6464 : le faux C est à 3 cm, le vrai à 4 cm")
# le cercle de centre A passant par D (5206) : rayon AD = 2
ok("circle (2.0)" in F_["ex7_q5"] and math_.dist(FM.A7, FM.D7) == 2, "5206 : cercle de rayon AD = 2 cm")
ok("circle (1.5)" in F_["c_cercle"] and math_.dist(FM.RA, FM.RD) == 1.5, "cours : cercle de rayon AD")

# ---------------------------------------------------------------- quadrillages : déplacements en carreaux
P1 = FM.P1
car = FM.CAR
ok(round((P1[1][0] - P1[0][0]) / car) == 2 and round((P1[1][1] - P1[0][1]) / car) == 2, "5200 : A → B = 2 à droite, 2 en haut")
ok(round((P1[2][0] - P1[1][0]) / car) == 2 and round((P1[2][1] - P1[1][1]) / car) == -2, "5200 : B → C = 2 à droite, 2 en bas")
c_ = [math_.dist(P1[k], P1[(k + 1) % 4]) for k in range(4)]
ok(max(c_) - min(c_) < 1e-9 and all(abs(ang_(P1[k], P1[k - 1], P1[(k + 1) % 4]) - 90) < 1e-6 for k in range(4)), "5200 : c’est un carré")
ok(round((FM.TB6[0] - FM.TA6[0]) / car) == 4 and FM.TB6[1] == FM.TA6[1], "5205 : A → B = 4 carreaux")
ok(round((FM.TC6[1] - FM.TA6[1]) / car) == 3 and FM.TC6[0] == FM.TA6[0], "5205 : A → C = 3 carreaux")
ok(round((FM.TB6b[0] - FM.TA6b[0]) / car) == 4 and round((FM.TC6b[1] - FM.TA6b[1]) / car) == 3, "5205 : copie identique")
for nom_, nb_ in (("ex1_q1", ("{2}", "{2}")), ("ex1_q2", ("{2}",)), ("ex6_q3", ("{4}",))):
    for m_ in nb_:
        ok(m_ in F_[nom_], f"{nom_} : déplacement {m_} écrit")
# Lina : 4 côtés égaux
L8 = FM.L8
c8 = [math_.dist(L8[k], L8[(k + 1) % 4]) for k in range(4)]
ok(max(c8) - min(c8) < 0.05, f"5207 : 4 côtés égaux {c8}")

# ---------------------------------------------------------------- longueurs écrites
for nom_, mots_ in {"ex2_q1": ["{5 cm}"], "ex2_q2": ["{3 cm}"], "ex2_q3": ["{3 cm}"], "ex3_q2": ["{2 cm}"], "ex3_q3": ["{4 cm}"],
                    "ex4_q3": ["{3 cm}"], "ex7_q4": ["{2 cm}"], "ex10_q1": ["{4 cm}"], "ex10_q5": ["{3 cm}"]}.items():
    for m_ in mots_:
        ok(m_ in F_[nom_], f"{nom_} : {m_} absent")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["2 carreaux à droite et 2 vers le haut", "2 vers le bas"], 1: ["AB de 5 cm", "AD de 3 cm"], 2: ["2 cm.", "4 cm."],
                  5: ["4 carreaux.", "3 carreaux."], 6: ["6 cm, 2 cm, 6 cm et 2 cm", "2 cm, de A jusqu’à D"], 9: ["4 cm.", "et non 3 cm"]}.items():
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
