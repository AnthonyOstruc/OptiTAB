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


# ================================================================ contrôles propres à la notion 555
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig555", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES
P_ = FM.P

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
ok(len(PLAN_["cours"]["557"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["495"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
# niveau 5e : pas de puissances de dix, pas d'année-lumière ni de vitesse de la lumière (4e), pas de « force » ni de gravitation
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bmolécules?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet", r"10\^", r"année-lumière", r"années-lumière",
             r"vitesse de la lumière", r"gravitation", r"\bgalaxie"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- données astronomiques
noms_ = [n for n, *_ in FM.PLANETES]
ok(noms_ == ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"], "ordre des huit planètes")
ok(all(a[1] < b[1] for a, b in zip(FM.PLANETES, FM.PLANETES[1:])), "distances au Soleil croissantes")
ok(all(a[3] < b[3] for a, b in zip(FM.PLANETES, FM.PLANETES[1:])), "durées de révolution croissantes avec la distance")
ok([t for *_, t, _ in FM.PLANETES] == ["rocheuse"] * 4 + ["gazeuse"] * 4, "quatre rocheuses puis quatre gazeuses")
ok(max(FM.PLANETES, key=lambda r: r[2])[0] == "Jupiter" and min(FM.PLANETES, key=lambda r: r[2])[0] == "Mercure", "Jupiter la plus grosse, Mercure la plus petite")
ok(P_["Terre"]["ua"] == 1 and FM.UA_KM == 150, "1 ua = distance Terre – Soleil ≈ 150 millions de km")
ok(abs(FM.SOLEIL_D / P_["Terre"]["diam"] - 109) < 1 and abs(P_["Jupiter"]["diam"] / P_["Terre"]["diam"] - 11) < 0.1, "Soleil ≈ 109 Terres ; Jupiter ≈ 11 Terres")
ok(abs(FM.TERRE_LUNE - 384400) < 1 and abs(P_["Mars"]["rev"] - 687) < 1 and P_["Terre"]["rev"] == 365, "Terre – Lune 384 400 km ; année de Mars 687 j")

# ---------------------------------------------------------------- figures à l'échelle
for n in noms_:
    r_ = FM.r_ech(P_[n]["diam"])
    ok(f"circle ({r_:.3f})" in F_["c_tailles"], f"c_tailles : {n} dessinée avec un rayon de {r_:.3f} cm (1 cm pour 65 000 km)")
    if P_[n]["type"] == "gazeuse":
        ok(f"({P_[n]['ua'] * FM.CM_UA:.3f},0) circle (0.05)" in F_["c_distances"], f"c_distances : {n} placée à {P_[n]['ua']} ua × 0,24 cm")
ok("65~000" in F_["c_tailles"] and FM.KM_CM_T == 65000, "c_tailles : échelle annoncée = échelle utilisée")
ok(all(("non respectées" in F_[f]) for f in ("c_systeme", "en1_ordre", "c_lune", "en8_lune")), "schémas hors échelle signalés")
ok(abs(FM.r_ech(FM.D6["Jupiter"], 60000) / FM.r_ech(FM.D6["Terre"], 60000) - 11) < 0.1, "en6 : Jupiter dessinée 11 fois plus grande que la Terre")
# comète : Soleil au foyer, queue à l'opposé du Soleil
ok(abs(FM.C10 - (FM.A10 ** 2 - FM.B10 ** 2) ** 0.5) < 1e-9 and FM.A10 - FM.C10 > 0.3, "ex10 : le Soleil est au foyer de l’ellipse ; périhélie hors du disque solaire")
d10_ = [((FM.C10 + FM.A10 * math.cos(math.radians(t))) ** 2 + (FM.B10 * math.sin(math.radians(t))) ** 2) ** 0.5 for t in FM.T10]
ok(d10_[2] < d10_[1] < d10_[0], "ex10 : position 3 la plus proche du Soleil, position 1 la plus lointaine")
ok("cyan!12" not in F_["en10_comete"] and F_["ex10_cor"].count("cyan!12") == 2, "ex10 : pas de queue dans l’énoncé ; queues seulement près du Soleil dans le corrigé")
# rotation de la Terre : demi-tour en 12 h
ok("A" in F_["ex3_cor2"] and F_["ex3_cor2"].count("filldraw[fill=red!75!black") == 2, "ex3 : A et B échangent leur côté après 12 h")

# ---------------------------------------------------------------- calculs des exercices
ok([d * 150 for _, d in FM.UA4] == [225.0, 780.0, 1425.0, 4500] and "$1~425$" in CORRIGES_[3], "ex4 : 225, 780, 1 425, 4 500 millions de km")
ok(round(365 / 88, 1) == 4.1 and round(687 / 365, 1) == 1.9, "ex5 : 365 ÷ 88 ≈ 4,1 ; 687 ÷ 365 ≈ 1,9")
ok(round(140000 / 12700) == 11 and round(1400000 / 12700, -1) == 110 and round(12700 / 3500, 1) == 3.6, "ex6 : rapports 11 ; 110 ; 3,6")
ok(30.1 > FM.COULOIR > 19.2 and round(5.2 - 1.5, 1) == 3.7 and round(3.7 * 150) == 555, "ex7 : Neptune hors du couloir ; 3,7 m ; 555 millions de km")
ok(round(365 / 27, 1) == 13.5 and round(150000000 / 384000, -1) == 390, "ex8 : 13,5 tours ; 390 fois")
ok(1.5 * 150 == 225 and round(6800 / 12700, 2) == 0.54, "ex9 : 225 millions de km ; 0,54")
ok(1986 - 1910 == 76 and 1986 + 76 == 2062, "ex10 : 76 ans ; 2062")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(n not in F_["en1_ordre"] for n in noms_), "ex1 : noms des planètes absents de l’énoncé")
ok(all(m not in F_["en2_objets"] for m in ("étoile", "satellite", "planète")), "ex2 : natures absentes du schéma")
ok(all(m not in F_["en3_jour"] for m in ("jour", "nuit")), "ex3 : jour / nuit absents du schéma de l’énoncé")
ok("225" not in ENONCES_[3] + F_["en4_ua"] and "Jupiter" not in F_["en7_maquette"], "ex4, ex7 : résultats absents des énoncés")
ok("$390$" not in ENONCES_[7] and "$225$" not in ENONCES_[8] + F_["en9_mars"] and "$76$" not in ENONCES_[9], "ex8 à ex10 : résultats absents des énoncés")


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
