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


# ================================================================ contrôles propres à la notion 394
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig394", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES
hm_ = FM.hm


def mn_(h, m=0):
    return 60 * h + m


# ---------------------------------------------------------------- types et calculs
ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- bonds des frises : la durée écrite = fin − début (en minutes)
SAUTS_ = {
    "c_frise": [((13, 45), (14, 0), "15 min"), ((14, 0), (14, 20), "20 min")],
    "c_fin": [((11, 10), (11, 30), "+ 20 min")], "c_debut": [((18, 0), (19, 0), "− 1 h")],
    "ex1_q2": [((9, 30), (10, 0), "30 min")], "ex1_q3": [((9, 30), (10, 0), "30 min"), ((10, 0), (10, 15), "15 min")],
    "ex1_q5": [((9, 30), (10, 15), "+ 45 min")],
    "ex4_q2": [((15, 45), (16, 0), "15 min")], "ex4_q3": [((15, 45), (16, 0), "15 min"), ((16, 0), (16, 15), "15 min")],
    "ex6_q3": [((10, 30), (11, 0), "30 min")], "ex6_q5": [((10, 30), (10, 45), "15 min")],
    "ex7_q1": [((14, 15), (15, 0), "45 min")], "ex7_q5": [((14, 15), (15, 0), "45 min"), ((15, 0), (15, 30), "30 min")],
    "ex8_q3": [((16, 30), (17, 30), "− 1 h")], "ex8_q4": [((16, 30), (17, 30), "+ 1 h")],
    "ex9_q2": [((8, 30), (9, 0), "30 min")], "ex9_q3": [((8, 30), (9, 0), "30 min"), ((9, 0), (9, 15), "15 min")],
    "ex9_q5": [((8, 30), (9, 0), "30 min"), ((9, 0), (9, 15), "15 min")],
    "ex10_q1": [((15, 45), (16, 0), "15 min")], "ex10_q2": [((15, 45), (16, 0), "15 min"), ((16, 0), (16, 30), "30 min")],
    "ex10_q5": [((15, 45), (16, 30), "− 45 min")],
}


def duree_(txt):
    m = re_.search(r"(\d+) (min|h)", txt)
    return int(m.group(1)) * (60 if m.group(2) == "h" else 1)


for nom_, lst_ in SAUTS_.items():
    f_ = F_[nom_]
    for a_, b_, txt_ in lst_:
        ok(mn_(*b_) - mn_(*a_) == duree_(txt_), f"{nom_} : de {a_} à {b_} ≠ {txt_}")
        ok(f"{{{hm_(mn_(*a_))}}}" in f_ and f"{{{hm_(mn_(*b_))}}}" in f_, f"{nom_} : horaires {hm_(mn_(*a_))} / {hm_(mn_(*b_))} absents")
        ok(f"{{{txt_}}}" in f_, f"{nom_} : bond « {txt_} » absent")
# bonds au-dessus (on avance) en bleu ou vert ; on recule : en rouge, en dessous
for nom_ in ("c_debut", "ex8_q3", "ex10_q5"):
    ok("draw=red!70!black" in F_[nom_], f"{nom_} : le recul doit être rouge")

# ---------------------------------------------------------------- totaux et conversions écrits dans les figures
for nom_, (tout_, parts_) in {"c_heure": (60, [15, 15, 15, 15]), "ex2_q1": (60, [15] * 4), "ex2_q2": (120, [60, 60]), "ex2_q3": (90, [60, 30]),
                              "ex3_q2": (120, [60, 60]), "ex3_q5": (130, [120, 10]), "ex7_q3": (75, [45, 30]), "ex7_q4": (75, [60, 15]),
                              "c_convertir": (80, [60, 20])}.items():
    ok(sum(parts_) == tout_ and f"{{{tout_} min}}" in F_[nom_], f"{nom_} : {parts_} ≠ {tout_}")
for nom_, (a_, b_) in {"c_comparer": (70, 60), "ex3_q3": (130, 120), "ex3_q4": (130, 120), "ex10_q4": (45, 30)}.items():
    ok(f"{{{a_}}}" in F_[nom_] and f"{{{b_}}}" in F_[nom_] and a_ > b_, f"{nom_} : barres {a_} et {b_}")
ok("{10}" in F_["ex3_q4"] and 130 - 120 == 10 and "{30}" not in F_["ex3_q4"], "ex3_q4 : écart 10")
ok("{15}" in F_["ex10_q4"] and 45 - 30 == 15, "ex10_q4 : écart 15")
ok("{10}" in F_["c_comparer"] and 70 - 60 == 10, "c_comparer : écart 10")

# ---------------------------------------------------------------- cadrans : la part colorée correspond à la durée annoncée
RE_SECT_ = re_.compile(r"arc\[start angle=(-?\d+),end angle=(-?\d+)")


def minutes_colorees_(nom):
    return sum((int(a) - int(b)) // 6 for a, b in RE_SECT_.findall(F_[nom]))


for nom_, m_ in {"ex4_q5": 30, "ex5_q1": 15, "ex5_q2": 30, "ex5_q3": 45, "ex5_q4": 45, "ex5_q5": 60, "ex6_q1": 30, "ex7_q2": 30}.items():
    ok(minutes_colorees_(nom_) == m_, f"{nom_} : {minutes_colorees_(nom_)} min colorées au lieu de {m_}")
ok(minutes_colorees_("c_quarts") == 15 + 30 + 45, "c_quarts")

# ---------------------------------------------------------------- horloges : aiguilles relues dans le dessin
RE_AIG_ = re_.compile(r"\\draw\[(colC|colD),line width=(3\.4|2\.2)pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);")
import math as math_  # noqa: E402


def lit_(nom):
    res = {}
    for col, _, x0, y0, x1, y1 in RE_AIG_.findall(F_[nom]):
        x0, y0, x1, y1 = map(float, (x0, y0, x1, y1))
        pas = (90 - math_.degrees(math_.atan2(y1 - y0, x1 - x0))) % 360
        res.setdefault((round(x0, 2), round(y0, 2)), {})["h" if col == "colC" else "m"] = pas / 30 if col == "colC" else round(pas / 6) % 60
    return res


for nom_, attendus_ in {"en1": [(9, 30), (10, 15)], "en4": [(3, 45), (4, 15)], "en6": [(10, 30)], "ex6_q4": [(11, 0)], "c_instant": [(8, 0)]}.items():
    lu_ = lit_(nom_)
    centres_ = sorted(lu_)
    ok(len(centres_) == len(attendus_), f"{nom_} : {len(centres_)} horloges")
    for c_, (h_, m_) in zip(centres_, attendus_):
        ok(lu_[c_]["m"] == m_ and abs(lu_[c_]["h"] - ((h_ % 12) + m_ / 60)) < 0.02, f"{nom_} : {lu_[c_]} au lieu de {h_} h {m_}")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
ok(mn_(10, 15) - mn_(9, 30) == 45 and "4. 45 min." in SOL_[0], "5173")
ok(2 * 60 == 120 and 60 + 30 == 90 and "3. 90 min." in SOL_[1], "5174")
ok(130 - 120 == 10 and "5. 2 h 10 min." in SOL_[2], "5175")
ok(mn_(16, 15) - mn_(15, 45) == 30 and "4. 30 min." in SOL_[3], "5176")
ok(15 + 30 == 45 and 60 - 45 == 15 and "5. 15 min." in SOL_[4], "5177")
ok(mn_(10, 30) + 30 == mn_(11, 0) and "4. 11 h." in SOL_[5], "5178")
ok(mn_(15, 0) - mn_(14, 15) == 45 and 45 + 30 == 75 and mn_(15, 0) + 30 == mn_(15, 30) and "5. 15 h 30." in SOL_[6], "5179")
ok(mn_(17, 30) - 60 == mn_(16, 30) and "3. 16 h 30." in SOL_[7], "5180")
ok(mn_(9, 15) - mn_(8, 30) == 45 and 915 - 830 == 85 and "4. 45 min." in SOL_[8], "5181")
ok(mn_(16, 30) - mn_(15, 45) == 45 and 45 - 30 == 15 and "5. 15 h 45." in SOL_[9], "6449")

# ---------------------------------------------------------------- le cours n’emprunte pas les horaires des exercices
for v_ in ("9 h 30", "10 h 15", "15 h 45", "16 h 15", "10 h 30", "14 h 15", "17 h 30", "16 h 30", "8 h 30", "9 h 15"):
    ok(v_ not in COURS and v_ not in FICHE, f"le cours réutilise {v_}")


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
