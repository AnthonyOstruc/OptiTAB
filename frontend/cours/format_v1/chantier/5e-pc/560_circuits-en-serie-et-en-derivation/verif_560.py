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


# ================================================================ contrôles propres à la notion 560
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig560", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ok(len(BLOCS_) == 10, "10 exercices")
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]
for k_, bloc_ in enumerate(BLOCS_):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    ok(len(re.findall(r"\[IMAGE_\d+\]", CORRIGES_[k_])) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) + list(PLAN_["fiches"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["562"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["500"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")

# niveau 5e : observations qualitatives, sans grandeurs ni lois (4e)
for mot_ in (r"intensité", r"\btensions?\b", r"\bampères?\b", r"ampèremètre", r"voltmètre", r"\bohms?\b", r"\bloi\b", r"\blois\b", r"additivité",
             r"unicité", r"électrons?", r"\batomes?\b", r"Type brevet", r"\bforces?\b", r"chimique", r"\bvolts?\b"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
for nom_, fig_ in F_.items():
    ok(re.search(r"intensité|ampère|tension|\$I\b|\$U\b", fig_) is None, f"{nom_} : aucune grandeur de 4e dans la figure")

# ---------------------------------------------------------------- modèle (lampes identiques, même pile)
ok(FM.eclats_serie(1) == [2] and FM.eclats_serie(2) == [1, 1] and FM.eclats_serie(6) == [1] * 6, "série : normal seule, faible à plusieurs")
ok(FM.eclats_serie(2, grillee=0) == [0, 0] and FM.eclats_serie(6, grillee=2) == [0] * 6, "série : une lampe grillée éteint tout")
ok(FM.eclats_serie(2, ferme=False) == [0, 0], "série : boucle ouverte, tout éteint")
ok(FM.eclats_deriv([True, True]) == [2, 2] and FM.eclats_deriv([True, True], grillees=(0,)) == [0, 2], "dérivation : normal ; la lampe grillée seule éteinte")
ok(FM.eclats_deriv([True, True], principal=False) == [0, 0], "dérivation : interrupteur principal ouvert, tout éteint")
attendu5_ = {("K1",): [0, 0], ("K2",): [0, 2], ("K3",): [2, 0], ("K2", "K3"): [0, 0]}
ok({c: FM.etats5(c) for c in FM.CAS5} == attendu5_, "ex5 : états des lampes pour chaque interrupteur ouvert")
ok("$L_1$ et $L_2$ s’éteignent." in CORRIGES_[4] and "$L_1$ s’éteint, $L_2$ reste allumée." in CORRIGES_[4]
   and "$L_2$ s’éteint, $L_1$ reste allumée." in CORRIGES_[4] and "Les deux lampes sont éteintes." in CORRIGES_[4], "ex5 : corrigé conforme au modèle")
ok(F_["ex5_cor"].count("{allumée}") == 2 and F_["ex5_cor"].count("{éteinte}") == 6, "ex5 : tableau (2 allumées, 6 éteintes)")

# ---------------------------------------------------------------- éclats dessinés = éclats du modèle
R1_, R2_ = FM.RAY1, FM.RAY2
ATT_ = {"c_serie_deriv": (8, 8), "c_grillee": (0, 4), "c_guirlande": (0, 0), "c_eclat": (8, 12), "c_ordre": (8, 0), "c_interrupteur": (0, 4), "c_maison": (0, 4),
        "ex1_cor": (12, 12), "ex3_cor": (0, 0), "ex3_cor2": (0, 4), "ex4_cor": (8, 12), "ex5_cor2": (0, 4), "ex6_cor": (4, 0), "ex6_cor2": (0, 4),
        "ex6_cor3": (0, 4), "ex7_cor": (0, 0), "ex7_cor2": (0, 20), "ex8_cor": (0, 4), "ex8_cor2": (0, 0), "ex9_cor": (0, 4), "ex9_cor2": (0, 4),
        "ex10_cor": (0, 8), "ex10_cor2": (8, 0)}
for nom_, (r1_, r2_) in ATT_.items():
    ok((F_[nom_].count(R1_), F_[nom_].count(R2_)) == (r1_, r2_), f"{nom_} : {r1_ // 4} lampe(s) faible(s), {r2_ // 4} normale(s)")
for nom_ in [n for n in F_ if n.startswith("en")]:
    ok(F_[nom_].count(R1_) + F_[nom_].count(R2_) == 0 and "grillée" not in F_[nom_], f"{nom_} : aucun état ni panne dans l’énoncé")
ok(sum(FM.eclats_serie(FM.N_GUIRL)) == FM.N_GUIRL and F_["ex7_cor2"].count(R2_) == 4 * (FM.N_GUIRL - 1), "ex7 : 5 lampes sur 6 allumées en dérivation")

# ---------------------------------------------------------------- nœuds : seulement dans les montages en dérivation
NOEUD_ = "circle (0.07)"
for nom_, n_ in (("c_serie_deriv", 2), ("en1_circuits", 4), ("ex1_cor", 4), ("en3_grillee", 2), ("ex3_cor", 0), ("ex3_cor2", 2), ("en9_jouet", 0),
                 ("ex9_cor", 2), ("ex10_cor", 2), ("ex10_cor2", 0), ("ex6_cor", 0), ("ex6_cor2", 2), ("ex6_cor3", 2), ("c_guirlande", 0)):
    ok(F_[nom_].count(NOEUD_) == n_, f"{nom_} : {n_} nœud(s)")
for n_ in FM.NOEUDS2:
    x_, y_ = FM.PTS2[n_]
    ok(f"({x_:.3f},{y_:.3f}) circle (0.07)" in F_["en2_noeuds"], f"ex2 : {n_} est bien un nœud du schéma")
for n_ in set(FM.PTS2) - set(FM.NOEUDS2):
    x_, y_ = FM.PTS2[n_]
    ok(f"({x_:.3f},{y_:.3f}) circle (0.07)" not in F_["en2_noeuds"], f"ex2 : {n_} n’est pas un nœud")
ok("Les nœuds sont B et D." in CORRIGES_[1], "ex2 : corrigé des nœuds")
ok({n: m for n, (m, _) in FM.CIRC1.items()} == {"A": "serie", "B": "deriv", "C": "serie", "D": "deriv"} and "A : une boucle, montage en série." in CORRIGES_[0]
   and "D : deux boucles, montage en dérivation." in CORRIGES_[0], "ex1 : montages")

# ---------------------------------------------------------------- textes cohérents
ok("$L_2$ s’éteint aussi." in CORRIGES_[2] and "$L_2$ reste allumée, avec le même éclat." in CORRIGES_[2], "ex3 : lampe grillée")
ok("Les lampes de a et de c brillent autant (normalement) ; celles de b brillent moins (faiblement)." in CORRIGES_[3], "ex4 : classement")
ok("Elles brillent faiblement, toutes avec le même éclat." in CORRIGES_[6], "ex7 : six lampes en série, éclat faible")
ok("Boîte 1 : les lampes sont en dérivation." in CORRIGES_[9] and "Boîte 2 : les lampes sont en série." in CORRIGES_[9], "ex10 : boîtes")
ok(all(m not in F_["en10_boites"] for m in ("série", "dérivation")) and F_["en10_boites"].count("{?}") == 2, "ex10 : montages cachés dans l’énoncé")
ok(all(m not in F_["en1_circuits"] for m in ("série", "dérivation")) and "boucle" not in F_["en1_circuits"], "ex1 : réponses absentes de l’énoncé")
ok("nœud" not in F_["en2_noeuds"] and "branche" not in F_["en2_noeuds"], "ex2 : réponses absentes de l’énoncé")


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
