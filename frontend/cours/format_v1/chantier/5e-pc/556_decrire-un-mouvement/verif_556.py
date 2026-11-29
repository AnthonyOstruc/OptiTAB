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


# ================================================================ contrôles propres à la notion 556
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig556", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["558"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["496"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bmolécules?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet", r"\brelativit"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
# v = d / t seulement pour calculer v : jamais d = v × t ni t = d / v
for mot_ in (r"d\s*=\s*v", r"t\s*=\s*\\?d", r"t\s*=\s*\\dfrac\{d\}", r"\\times\s*t\b", r"v\s*\\times"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de calcul de d ou de t (« {mot_} »)")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- chronophotographies : écarts
def ecarts_(pos):
    return [round(b - a, 6) for a, b in zip(pos, pos[1:])]


ok(len(set(ecarts_(FM.CHRONO["uniforme"]))) == 1, "chrono uniforme : écarts égaux")
ok(all(b > a for a, b in zip(ecarts_(FM.CHRONO["accéléré"]), ecarts_(FM.CHRONO["accéléré"])[1:])), "chrono accéléré : écarts strictement croissants")
ok(all(b < a for a, b in zip(ecarts_(FM.CHRONO["ralenti"]), ecarts_(FM.CHRONO["ralenti"])[1:])), "chrono ralenti : écarts strictement décroissants")
ok(FM.CHR4 == ("accéléré", "uniforme", "ralenti"), "ex4 : A accéléré, B uniforme, C ralenti")
ok(ecarts_(FM.POS3) == [1] * 5 and 5 * FM.TAU3 == 2.5 and 5 / 2.5 == 2, "ex3 : écarts de 1 m ; 2,5 s ; 2 m/s")
e8_ = ecarts_(FM.POS8)
ok(FM.POS8[-1] == 100 and len(FM.POS8) == 11 and e8_[:3] == [5, 9, 11] and e8_[3:9] == [11] * 6 and e8_[9] == 9, "ex8 : accélère (5, 9, 11), 11 m/s de 3 à 9 s, 9 m la dernière seconde")
ok(all(str(FM.POS8[i]) in F_["en8_sprint"] for i in range(0, 11, 2)), "ex8 : tableau de l’énoncé cohérent avec les positions")
for p_ in FM.POS8:
    ok(f"$ {p_}" not in "" and str(p_) in ENONCES_[7], f"ex8 : la position {p_} m figure dans l’énoncé")

# ---------------------------------------------------------------- vitesses et conversions
ok([d / t for _, d, t in FM.EX5] == [15, 4, 300] and 300 / 15 == 20, "ex5 : 15, 4, 300 km/h ; 20 fois")
ok(72000 / 3600 == 20 and abs(72 / 3.6 - 20) < 1e-9 and abs(10 * 3.6 - 36) < 1e-9, "ex6 : 72 km/h = 20 m/s ; 10 m/s = 36 km/h")
ok(FM.D7 / 0.5 == 24 and FM.T7_MIN == 30, "ex7 : 12 km en 0,5 h = 24 km/h")
ok(100 / 10 == 10 and abs(11 * 3.6 - 39.6) < 1e-9, "ex8 : 10 m/s ; 11 m/s = 39,6 km/h")
ok(FM.D9 / FM.T9 == 250 and round(250 / 3.6) == 69, "ex9 : 250 km/h ≈ 69 m/s")
ok(FM.PER10 / FM.T10 == 0.5 and abs(0.5 * 3.6 - 1.8) < 1e-9 and 5 * 60 == FM.T10, "ex10 : 300 s ; 0,5 m/s ; 1,8 km/h")
ok(36000 / 3600 == 10 and "$36~000 \\div 3~600 = 10$ m/s" in F_["c_conversion"], "cours : 36 km/h = 10 m/s")
ok(150 / 2 == 75 and 400 / 80 == 5 and "$v = 150 \\div 2 = 75$ km/h" in COURS, "cours : 75 km/h ; 5 m/s")

# ---------------------------------------------------------------- compteurs : aiguille sur la bonne valeur
for nom_, v_ in (("c_compteur", 50), ("en6_compteur", 72), ("ex7_cor2", 40)):
    a_ = math.radians(FM.angle_v(v_))
    R_ = 1.3
    ok(f"-- ({0.55 * R_ * math.cos(a_):.3f},{0.55 * R_ * math.sin(a_):.3f});" in F_[nom_], f"{nom_} : aiguille sur {v_} km/h")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en2_scenes"] for m in ("rectiligne", "circulaire", "curviligne", "dashed")), "ex2 : trajectoires absentes de l’énoncé")
ok(all(m not in F_["en4_chronos"] for m in ("écarts", "vitesse", "accéléré")), "ex4 : réponses absentes de l’énoncé")
ok("km/h" not in F_["en5_trajets"] and "$15$" not in ENONCES_[4], "ex5 : vitesses absentes de l’énoncé")
ok("$20$ m/s" not in ENONCES_[5] and "$24$" not in ENONCES_[6] + F_["en7_bus"], "ex6, ex7 : résultats absents des énoncés")
ok("$250$" not in ENONCES_[8] + F_["en9_tgv"] and "$0{,}5$ m/s" not in ENONCES_[9] and "trajectoire" not in F_["en10_roue"], "ex9, ex10 : résultats absents des énoncés")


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
