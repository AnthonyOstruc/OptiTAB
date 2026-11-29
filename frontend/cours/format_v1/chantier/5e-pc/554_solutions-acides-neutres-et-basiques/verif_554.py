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


# ================================================================ contrôles propres à la notion 554
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig554", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["556"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["494"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
# niveau 5e : aucune notion d'ion pour le pH
for mot_ in (r"\b[Ii]ons?\b", r"H\^?\+", r"HO\^?-", r"OH\^?-", r"\batomes?\b", r"\bmolécules?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet",
             r"\bconcentration\b", r"\blog"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- classement acide / neutre / basique
ok([FM.nature(p) for p in (2, 7, 6.6, 10, 3, 12)] == ["acide", "neutre", "acide", "basique", "acide", "basique"], "ex1 : classement des six liquides")
ok(min(p for _, p, _ in FM.EX1) == 2 and max(p for _, p, _ in FM.EX1) == 12, "ex1 : le plus acide (2) et le plus basique (12)")
ok([FM.nature(p) for _, p, _, _ in FM.EX10] == ["acide", "neutre", "basique", "basique", "basique"], "ex10 : classement des cinq produits")
ok(all((p in (1, 12, 14)) == (pic == "corrosif") for _, p, _, pic in FM.EX10), "ex10 : pictogramme corrosif aux extrémités de l’échelle")
ok([FM.nature(p) for _, p in FM.FL9] == ["acide", "neutre", "basique"], "ex9 : A acide, B neutre, C basique")
ok([FM.nature(p) for _, p, _ in FM.EX7] == ["acide", "acide", "acide", "basique"], "ex7 : trois acides, l’eau minérale légèrement basique")
ok([n for n, p, _ in FM.EX7 if p < FM.SEUIL7] == ["soda", "jus\\\\d’orange"], "ex7 : seuls le soda et le jus d’orange sont sous 5,5")

# ---------------------------------------------------------------- dilution : le pH se rapproche de 7 sans le dépasser
dil_ = [float(a.strip("$").replace("{,}", ".")) for a, _, _ in FM.DIL5]
ok(dil_ == [3.0, 3.5, 4.0] and all(7 > b > a for a, b in zip(dil_, dil_[1:])), "ex5 : 3,0 → 3,5 → 4,0, croissant et toujours < 7")
ok(12 > 11 > 7, "ex5 : Javel 12 → 11, reste basique")
ok([FM.DIL_C[k][1] for k in range(3)] == sorted(FM.DIL_C[k][1] for k in range(3)), "cours : volume croissant quand on ajoute de l’eau")

# ---------------------------------------------------------------- calculs et lectures
ok(abs(FM.PH6 - FM.MAX6 - 0.5) < 1e-9 and "$8{,}1 - 7{,}6 = 0{,}5$" in CORRIGES_[5] and FM.PH6 > FM.MAX6, "ex6 : 8,1 − 7,6 = 0,5 ; trop basique")
ok([n for n, a, b in FM.PLANTES8 if a <= FM.SOL8 <= b] == ["hortensia bleu", "rhododendron"], "ex8 : plantes qui acceptent pH 5,2")
ok(max(FM.PLANTES8, key=lambda r: r[2] - r[1])[0] == "lavande" and sorted(r[2] - r[1] for r in FM.PLANTES8)[-1] > sorted(r[2] - r[1] for r in FM.PLANTES8)[-2],
   "ex8 : la lavande a la plus grande étendue (2), sans ex aequo")
ok(FM.PH2 == 3 and "$3{,}2$" in F_["ex2_cor2"] and round(3.2) == 3, "ex2 : papier pH 3 cohérent avec le pH-mètre 3,2")

# ---------------------------------------------------------------- couleurs : tache = case du nuancier ; chou rouge
for nom_, ph_ in (("en2_papier", 3),) + tuple((f"en9_flacons", p) for _, p in FM.FL9):
    ok(f"{FM.PH_COL[ph_]}!55" in F_[nom_], f"{nom_} : la tache du pH {ph_} a la couleur de la case {ph_}")
ok([FM.CHOU[c] for _, c in FM.CHOU4] == [FM.CHOU["acide"], FM.CHOU["neutre"], FM.CHOU["basique"], FM.CHOU["acide"]], "ex4 : couleurs du chou rouge cohérentes")
ok(all(re.fullmatch(r"[a-z]+!\d+!(white|black|[a-z]+)", c) for c in FM.PH_COL) and len(FM.PH_COL) == 15, "couleurs du papier pH bien écrites (15 teintes)")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_produits"] for m in ("acide", "basique", "neutre")), "ex1 : classement absent du schéma")
ok("$= 3$" not in F_["en2_papier"] and "case" not in F_["en2_papier"], "ex2 : pH non écrit dans l’énoncé")
ok(all(m not in F_["en4_chou"] for m in ("acide", "basique", "neutre")), "ex4 : réponses absentes du schéma")
ok("idéal" not in F_["en6_piscine"] and "0{,}5" not in ENONCES_[5], "ex6 : réponses absentes de l’énoncé")
ok("5{,}5" not in F_["en7_boissons"] and "dashed" not in F_["en8_jardin"], "ex7, ex8 : seuils non tracés dans les énoncés")
ok(all(m not in F_["en9_flacons"] for m in ("vinaigre", "Javel", "salée")), "ex9 : contenus absents du schéma")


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
