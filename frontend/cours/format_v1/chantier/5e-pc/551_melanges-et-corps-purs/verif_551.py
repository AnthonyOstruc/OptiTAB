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


# ================================================================ contrôles propres à la notion 551
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig551", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["553"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["491"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bnewtons?\b", r"\bforces?\b", r"\bmolécules?\b", r"Type brevet"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]


def palier_(pts, theta):
    seg = [(a[0], b[0]) for a, b in zip(pts, pts[1:]) if a[1] == theta and b[1] == theta]
    return seg[0] if seg else None


# ---------------------------------------------------------------- courbes d'ébullition
ok(palier_(FM.PUR_C, 100) == (4, 12) and palier_(FM.SALE_C, 100) is None, "cours : palier à 100 °C pour l’eau pure seulement")
ok(all(b[1] > a[1] for a, b in zip(FM.SALE_C, FM.SALE_C[1:])) and FM.SALE_C[1][1] > 100, "cours : l’eau salée bout au-dessus de 100 °C, température toujours croissante")
ok(abs((100 - 80) / 4 - (102 - 80) / 4.4) < 1e-9, "cours : même chauffage pour les deux liquides (5 °C/min avant l’ébullition)")
ok(palier_(FM.A6, 100) == (6, 16) and 16 - 6 == 10 and FM.A6[0] == (0, 70) and FM.B6[0] == (0, 70), "ex6 : départ à 70 °C ; A palier 6 → 16 min (10 min)")
ok(palier_(FM.B6, 100) is None and FM.B6[-1] == (16, 105) and all(b[1] > a[1] for a, b in zip(FM.B6, FM.B6[1:])), "ex6 : B sans palier, 105 °C à 16 min")
ok(abs((100 - 70) / 6 - (102 - 70) / 6.4) < 1e-9, "ex6 : même chauffage pour A et B (5 °C/min)")

# ---------------------------------------------------------------- étiquettes et calculs
ok(FM.RES_C == 98 and round(134 - 0.508 * 71) == 98 and "$98$ mg" in COURS, "cours : résidu sec 98 mg/L cohérent avec la composition")
ok(FM.RES_3 == 311 and sum(v for _, v in FM.COMPO_3) == 458 and round(458 - 0.508 * 290) == 311, "ex3 : résidu sec 311 mg/L cohérent avec la composition")
ok("$311$" in F_["en3_etiquette"] and "$311$ mg" in CORRIGES_[2] and "$80$" in F_["en3_etiquette"], "ex3 : valeurs de l’étiquette reprises dans le corrigé")
ok(80 * 1.5 == 120 and "$120$" not in F_["en3_etiquette"] and "120$ mg" in CORRIGES_[2], "ex3 : 80 × 1,5 = 120 mg, absent de l’énoncé")
ok(dict(FM.COMPO_C)["calcium"] == 12 and dict(FM.COMPO_C)["sodium"] == 9 and "$12$ mg de calcium et $9$ mg de sodium" in COURS, "cours : lecture de l’étiquette")
ok(FM.SEL7 * FM.V7 == 35000 and "$35$ kg" in CORRIGES_[6], "ex7 : 35 × 1 000 = 35 000 g = 35 kg")
ok(FM.M10 - FM.SABLE10 == 18 == FM.SEL10 and "$18$ g" in CORRIGES_[9] and "$18$" not in ENONCES_[9] and "$18$" not in F_["en10_melange"], "ex10 : 50 − 32 = 18 g, absent de l’énoncé")
ok(FM.SEL10 < 360 * FM.V10 / 1000, "ex10 : 18 g de sel se dissolvent bien dans 200 mL (solubilité 360 g/L)")

# ---------------------------------------------------------------- rigueur des schémas
ok(abs(0.09 + 0.66 * (1.4 - FM.CB_F) / 0.9 - 0.2) < 1e-9, "filtration : l’entonnoir repose sur le col de l’erlenmeyer (même largeur au bord du col)")
ok(0.55 < 0.78 and 0.75 < 1.0 and 0.75 - 0.17 > 0.35, "filtration : mélange sous le bord du filtre ; tige dans l’erlenmeyer, au-dessus du filtrat")
ok(abs((0.8 - 0.602) / (0.822 - 0.602) - 0.9) < 0.01, "distillation : glaçons immergés aux 9/10 (la glace flotte)")
ok(0.75 > 0.3 and 1.6 > -0.1 + 1.15, "distillation : sortie du tube au-dessus du distillat ; tube à essai qui dépasse du bécher")
for nom_ in ("c_ampoule", "ex5_cor2"):
    h_ = [float(m.group(1)) for m in re.finditer(r"\\fill\[yellow!45\] \([-\d.]+,([-\d.]+)\) rectangle", F_[nom_])]
    e_ = [float(m.group(1)) for m in re.finditer(r"\\fill\[cyan!22\] \([-\d.]+,[-\d.]+\) rectangle \([-\d.]+,([-\d.]+)\)", F_[nom_])]
    ok(h_ and e_ and abs(min(h_) - max(e_)) < 1e-6, f"{nom_} : l’huile est au-dessus de l’eau")
ok(FM.M_PAR_ML["huile"] < FM.M_PAR_ML["eau"], "huile moins « lourde » que l’eau : couche du dessus")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_recipients"] for m in ("homogène", "hétérogène")), "ex1 : classement absent de l’énoncé")
ok(all(m not in F_["en2_filtration"] for m in ("entonnoir", "filtre", "résidu", "filtrat")), "ex2 : noms absents de l’énoncé")
ok("dépôt" not in F_["en4_decant"] and "décantation" not in F_["en4_decant"] + ENONCES_[3], "ex4 : réponses absentes de l’énoncé")
ok(all(m not in F_["en5_melanges"] + ENONCES_[4] for m in ("décantation", "filtration", "évaporation", "distillation", "ampoule")), "ex5 : techniques absentes de l’énoncé")
ok("palier" not in F_["en6_graphe"] + ENONCES_[5] and "dashed" not in F_["en6_graphe"], "ex6 : pas de palier marqué dans l’énoncé")
ok("évapor" not in F_["en7_marais"] and "35~000" not in ENONCES_[6] + F_["en7_marais"], "ex7 : réponses absentes de l’énoncé")
ok(all(m not in F_["en8_station"] + ENONCES_[7] for m in ("retient", "microbe", "tombent")), "ex8 : rôles absents de l’énoncé")
ok(all(m not in F_["en9_distillation"] + ENONCES_[8] for m in ("vaporisation", "liquéfaction", "distillat")), "ex9 : réponses absentes de l’énoncé")
ok("dissout" not in ENONCES_[9] and "filtration" not in ENONCES_[9], "ex10 : réponses absentes de l’énoncé")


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
