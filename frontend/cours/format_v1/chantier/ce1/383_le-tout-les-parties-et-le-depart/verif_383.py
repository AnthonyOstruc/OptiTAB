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


# ================================================================ contrôles propres à la notion 383
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig383", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))


# ---------------------------------------------------------------- schémas en barres : le tout = somme des parties
def barres_(nom):
    """Valeurs écrites dans les cases (barre du haut puis parties), « ? » compris, dans l’ordre du dessin."""
    return re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark|otMuted),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]+)\};", F_[nom])


SCHEMAS_ = {  # nom : (tout, parties)
    "c_tout": (480, [230, 250]), "c_somme": (281, [156, 125]), "c_retrait_barre": (115, [75, 40]), "c_ajout_barre": (210, [180, 30]),
    "c_changement": (90, [64, 26]),
}
for k_, tp_ in {1: (360, [145, 215]), 2: (412, [238, 174]), 3: (500, [367, 133]), 6: (125, [89, 36])}.items():
    for q_ in ("en", "q1", "q2"):
        SCHEMAS_[f"en{k_}" if q_ == "en" else f"ex{k_}_{q_}"] = tp_
for k_, tp_ in {4: (243, [186, 57]), 5: (302, [254, 48]), 8: (510, [384, 126]), 10: (340, [305, 35])}.items():
    SCHEMAS_[f"ex{k_}_q2"] = tp_
for nom_, (tout_, parts_) in SCHEMAS_.items():
    ok(tout_ == sum(parts_), f"{nom_} : données {tout_} ≠ {parts_}")
    cases_ = [c[2] for c in barres_(nom_)]
    attendu_ = [str(tout_)] + [str(p) for p in parts_]
    ok(len(cases_) >= 3 and all(c == a or c == "?" or c.startswith(a + " ") for c, a in zip(cases_[:3], attendu_)),
       f"{nom_} : cases {cases_[:3]} ≠ {attendu_}")
    ok(cases_[:3].count("?") <= 1, f"{nom_} : un seul « ? »")
    ys_ = sorted({round(float(c[1]), 2) for c in barres_(nom_)[:3]}, reverse=True)
    ok(len(ys_) == 2, f"{nom_} : deux étages de barres")

# ---------------------------------------------------------------- opérations posées : résultat (chiffres verts) = calcul
def vert_(nom):
    return "".join(re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d)\}", F_[nom]))[::-1]


POSEES_ = {"c_calcul": 250, "c_somme_posee": 281, "c_verifier": 115, "ex1_q3": 215, "ex1_q4": 360, "ex2_q3": 412, "ex2_q4": 238,
           "ex3_q3": 133, "ex3_q4": 500, "ex4_q3": 243, "ex5_q3": 254, "ex6_q3": 36, "ex6_q4": 125, "ex7_q2": 363, "ex7_q5": 363,
           "ex8_q3": 510, "ex9_q3": 165, "ex10_q3": 305}
for nom_, r_ in POSEES_.items():
    ok(vert_(nom_) == str(r_), f"{nom_} : résultat posé {vert_(nom_)} ≠ {r_}")

# ---------------------------------------------------------------- histoires sur une droite : départ, bond, arrivée
HIST_ = {"c_retrait": (115, -40), "c_ajout": (180, 30), "ex1_q5": (215, -10), "ex2_q5": (412, 8), "ex3_q5": (133, -20), "ex6_q5": (89, -10),
         "ex9_q1": (165, -25), "ex9_q4": (165, -25), "ex9_q5": (165, -30)}
for k_, (d_, c_, c5_) in {4: (243, -57, -50), 5: (254, 48, 50), 8: (510, -126, -100), 10: (305, 35, 40)}.items():
    HIST_.update({f"en{k_}": (d_, c_), f"ex{k_}_q1": (d_, c_), f"ex{k_}_q4": (d_, c_), f"ex{k_}_q5": (d_, c5_)})
for nom_, (d_, c_) in HIST_.items():
    f_ = F_[nom_]
    txt_ = f"{{+{c_}}}" if c_ > 0 else f"{{−{-c_}}}"
    ok(txt_ in f_, f"{nom_} : bond {txt_}")
    nombres_ = set(re_.findall(r"\{(\d+)\}", f_))
    ok(str(d_ + c_) in nombres_ or str(d_) in nombres_, f"{nom_} : nombres {nombres_}")
    if nom_.startswith("en") or nom_.endswith("_q1") or nom_ in ("c_retrait", "c_ajout"):
        ok(str(d_) not in nombres_ and "{?}" in f_, f"{nom_} : départ caché")
    if nom_.endswith(("_q4", "_q5")):
        ok(f"{{{d_ + c_}}}" in f_ and "otGreenDark" in f_, f"{nom_} : arrivée en vert")

# ---------------------------------------------------------------- 5080
ok(278 + 85 == 363 > 350 and 363 - 350 == 13, "album : données")
ok("{13}" in F_["ex7_q4"] and F_["ex7_q3"].count("$>$") == 1, "album : écart et comparaison")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
for v_ in ("480", "281", "115", "210", "90"):
    ok(v_ not in re_.findall(r"\d+", EXOS), f"le cours réutilise {v_}")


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
