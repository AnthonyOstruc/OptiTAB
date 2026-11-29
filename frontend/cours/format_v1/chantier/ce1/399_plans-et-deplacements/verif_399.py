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


# ================================================================ contrôles propres à la notion 399
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig399", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
ok(re_.findall(r"^Id: (\d+)", EXOS, re_.M) == ["5218", "5219", "5220", "5223", "5221", "5222", "5225", "5224", "5226", "6490"], "ordre des Id inchangé")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux")
OK[0] += len(TOUS_)

# ---------------------------------------------------------------- simulateur : avancer / tourner (quart de tour sur place)
DIRS_ = ["haut", "droite", "bas", "gauche"]
VEC_ = {"haut": (0, 1), "droite": (1, 0), "bas": (0, -1), "gauche": (-1, 0)}


def joue_(dep, d, prog):
    i, j = dep
    for ins in prog:
        if ins == "D":
            d = DIRS_[(DIRS_.index(d) + 1) % 4]
        elif ins == "G":
            d = DIRS_[(DIRS_.index(d) - 1) % 4]
        else:
            i, j = i + ins * VEC_[d][0], j + ins * VEC_[d][1]
    return (i, j), d


RE_PION_ = re_.compile(r"\\filldraw\[fill=([^,]+),draw=otInk!70,line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) circle \(0\.2\);\n\\fill\[white\] \(([-\d.]+),([-\d.]+)\)")


def pions_(nom):
    """[(case, direction)] des pions dessinés, lus dans la figure (centre du disque + pointe de la flèche blanche)."""
    res = []
    for _, x, y, px, py in RE_PION_.findall(F_[nom]):
        x, y, px, py = map(float, (x, y, px, py))
        a = math_.degrees(math_.atan2(py - y, px - x)) % 360
        d = {0: "droite", 90: "haut", 180: "gauche", 270: "bas"}[round(a / 90) * 90 % 360]
        res.append(((round(x / FM.S - 0.5), round(y / FM.S - 0.5)), d))
    return res


CAS_ = {  # nom de figure finale : (départ, regard, programme, attendu lu dans la solution)
    "ex1_q5": ((1, 0), "haut", [2, "D", 1]),
    "ex5_q4": ((1, 1), "droite", ["D", 1]),
    "ex6_q5": ((0, 0), "haut", [2, "D", 3, "D", 2]),
    "ex8_q4": ((0, 0), "haut", [1, "D", 2, "D", 1, "D", 2, "D"]),
    "ex10_q5": ((0, 0), "droite", [2, "G", 1, "D", 1]),
}
for nom_, (dep_, d_, prog_) in CAS_.items():
    fin_ = joue_(dep_, d_, prog_)
    ok(fin_ in pions_(nom_), f"{nom_} : arrivée calculée {fin_} ≠ pion dessiné {pions_(nom_)}")
# résultats écrits dans les solutions
ok(joue_((1, 0), "haut", [2, "D", 1]) == ((2, 2), "droite"), "5218 : 2 au-dessus, 1 à droite")
ok(joue_((1, 1), "droite", ["D"])[1] == "bas" and joue_((1, 1), "droite", ["G"])[1] == "haut", "5221 : bas, puis haut à gauche")
ok(joue_((0, 0), "haut", [2, "D", 3, "D", 2]) == ((3, 0), "bas"), "5222 : 3 à droite, même ligne, regard en bas")
ok(joue_((0, 0), "haut", [1, "D", 2, "D", 1, "D", 2, "D"]) == ((0, 0), "haut"), "5224 : retour au départ, regard en haut")
ok(joue_((0, 0), "gauche", ["D"])[1] == "haut", "5226 : regard à gauche, tourne à droite → haut")
ok(joue_((0, 0), "droite", [2, "G", 1, "D", 1]) == ((3, 1), "droite"), "6490 : 3 à droite, 1 au-dessus, regard à droite")
# étapes intermédiaires dessinées
for nom_, (dep_, d_, prog_) in {"ex1_q2": ((1, 0), "haut", [2]), "ex1_q3": ((1, 0), "haut", [2, "D"]), "ex6_q1": ((0, 0), "haut", [2]),
                                "ex6_q2": ((0, 0), "haut", [2, "D", 3]), "ex6_q3": ((0, 0), "haut", [2, "D", 3, "D", 2]),
                                "ex10_q2": ((0, 0), "droite", [2]), "ex10_q3": ((0, 0), "droite", [2, "G"]),
                                "ex10_q4": ((0, 0), "droite", [2, "G", 1, "D", 1]), "ex5_q2": ((1, 1), "droite", ["D"]),
                                "ex5_q5": ((1, 1), "droite", ["G"]), "ex9_q4": ((1, 1), "gauche", ["D"]),
                                "ex8_q1": ((0, 0), "haut", [1, "D", 2]), "ex8_q2": ((0, 0), "haut", [1, "D", 2, "D", 1, "D", 2])}.items():
    fin_ = joue_(dep_, d_, prog_)
    ok(fin_ in pions_(nom_), f"{nom_} : étape {fin_} ≠ {pions_(nom_)}")
# programme d’exemple 5223 : au plus 10 instructions et 3 virages
P4 = FM.P4
virages_ = sum(1 for k in range(1, len(P4) - 1)
               if (P4[k][0] - P4[k - 1][0], P4[k][1] - P4[k - 1][1]) != (P4[k + 1][0] - P4[k][0], P4[k + 1][1] - P4[k][1]))
ok(virages_ <= 3 and 2 * (len(P4) - 1) - 1 <= 10, f"5223 : {virages_} virages")
ok("{7 instructions}" in F_["ex4_q4"] and "{3 virages}" in F_["ex4_q4"], "5223 : programme compté")
prog_ex = re_.findall(r"\{(avance de \d|tourne à (?:droite|gauche))\}", F_["ex4_q4"])
ok(len(prog_ex) == 7 and sum(p.startswith("tourne") for p in prog_ex) == 3, f"5223 : programme dessiné {prog_ex}")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["Vers le haut", "2 cases", "Non.", "2 cases au-dessus et 1 à droite"], 4: ["Vers le bas", "Une case vers le bas", "Vers le haut"],
                  5: ["2 cases au-dessus", "3 cases à droite du départ, en regardant vers le bas"], 7: ["Au point de départ", "4 virages et 4 déplacements"],
                  9: ["2 cases à droite de D", "3 cases à droite et 1 au-dessus de D"]}.items():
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
