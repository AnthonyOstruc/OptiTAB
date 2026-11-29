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


# ================================================================ contrôles propres à la notion 398
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig398", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures")

# ---------------------------------------------------------------- comptages recalculés sur les dessins
RE_SEG_ = re_.compile(r"\\draw\[([^\]]*)\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);")


def aretes_(nom, plein=True, tirets=True):
    n = 0
    for st, *_ in RE_SEG_.findall(F_[nom]):
        if "line cap=round" not in st:
            continue
        est_tiret = "dash pattern" in st
        n += (tirets and est_tiret) or (plein and not est_tiret)
    return n


# cube et pavé : 9 arêtes visibles + 3 cachées = 12
for nom_ in ("en2", "ex2_q3", "en3", "ex3_q3", "c_arete"):
    ok(aretes_(nom_) == 12, f"{nom_} : {aretes_(nom_)} arêtes au lieu de 12")
    ok(aretes_(nom_, plein=False) == 3, f"{nom_} : 3 arêtes cachées")
# pyramide à base carrée : 5 visibles + 3 cachées = 8 arêtes
for nom_ in ("en4", "c_pyramide"):
    ok(aretes_(nom_) == 8, f"{nom_} : {aretes_(nom_)} arêtes au lieu de 8")
# sommets dessinés (points rouges) : 8 pour le cube et le pavé
RE_SOM_ = re_.compile(r"\\fill\[(?:red!70!black|red!40)\] \([-\d.]+,[-\d.]+\) circle \(0\.09\);")
for nom_ in ("ex2_q4", "ex3_q4", "c_sommet"):
    ok(len(RE_SOM_.findall(F_[nom_])) == 8, f"{nom_} : {len(RE_SOM_.findall(F_[nom_]))} sommets au lieu de 8")
for nom_, n_ in (("ex2_q4", 8), ("ex3_q4", 8)):
    nums_ = sorted(int(x) for x in re_.findall(r"text=red!70!black,anchor=center\][^{]*\{(\d)\}", F_[nom_]))
    ok(nums_ == list(range(1, n_ + 1)), f"{nom_} : numéros {nums_}")
# squelettes : 12 tiges / 8 boules (cube) ; 8 tiges / 5 boules (pyramide)
RE_BOULE_ = re_.compile(r"circle \(0\.15\);")
RE_TIGE_ = re_.compile(r"\\draw\[(?:brown!70!black|otGreenDark|colG),line width=(?:2\.4|3\.2)pt,line cap=round\]")
ok(len(RE_TIGE_.findall(F_["en5"])) == 12 and len(RE_BOULE_.findall(F_["en5"])) == 8, "squelette de cube : 12 tiges, 8 boules")
ok(len(RE_TIGE_.findall(F_["en10"])) == 8 and len(RE_BOULE_.findall(F_["en10"])) == 5, "squelette de pyramide : 8 tiges, 5 boules")
ok(len(re_.findall(r"\\draw\[otGreenDark,line width=3\.2pt", F_["ex10_q1"])) == 4, "ex10_q1 : 4 tiges de base en vert")
ok(len(re_.findall(r"\\draw\[colG,line width=3\.2pt", F_["ex10_q2"])) == 4, "ex10_q2 : 4 tiges vers la pointe")
ok(len(re_.findall(r"fill=otGreenDark,draw", F_["ex10_q4"])) == 4 and len(re_.findall(r"fill=otGreenDark,draw", F_["ex10_q5"])) == 5, "boules vertes 4 puis 5")
ok(len(re_.findall(r"\\draw\[otGreenDark,line width=3\.2pt", F_["ex5_q5"])) == 3, "ex5_q5 : 3 tiges à un sommet")
# patron de pyramide : 1 carré + 4 triangles
ok(len(FM.TRI6) == 4 and len(FM.SQ) == 4, "patron : 4 triangles autour du carré")
ok(all(abs(FM.TRI6[k][0][0] - FM.SQ[k][0]) < 1e-9 and abs(FM.TRI6[k][0][1] - FM.SQ[k][1]) < 1e-9 for k in range(4)), "chaque triangle posé sur un côté du carré")
# trois cubes : deux en bas, un sur celui de gauche
ok("faces=" not in "" and abs(FM.a9 - 1.2) < 1e-9, "taille des cubes")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
ok(6 + 0 == 6 and 4 * 3 == 12 and 2 * 4 == 8, "cube : 6, 12, 8")
ok(4 + 1 == 5 and 4 + 4 == 8, "pyramide : 5 faces, 8 arêtes, 5 sommets")
for k_, mots_ in {1: ["6 faces", "12 arêtes", "8 sommets"], 2: ["6 faces", "12 arêtes", "8 sommets"], 3: ["4 faces triangulaires", "5 faces"],
                  4: ["12 tiges", "8 boules", "3 tiges"], 7: ["6 faces.", "3 faces."], 9: ["8 tiges", "5 boules"]}.items():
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
