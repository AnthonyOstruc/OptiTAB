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


# ================================================================ contrôles propres à la notion 558
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig558", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]
for k_, bloc_ in enumerate(BLOCS_):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    ok(len(re.findall(r"\[IMAGE_\d+\]", CORRIGES_[k_])) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) + list(PLAN_["fiches"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["560"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["498"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for t_ in ENONCES_:
    ok(all(len([c for c in l.split("|") if c.strip()]) <= 4 for l in t_.splitlines() if l.startswith("|")), "tableaux d’énoncé : au plus 4 colonnes (téléphone)")

# niveau 5e : ni énergie chimique, ni joule, ni E = P × t, ni force
for mot_ in (r"chimique", r"\bjoules?\b", r"\bkWh\b", r"kilowattheure", r"E\s*=\s*P", r"P\s*\\times\s*t", r"\b[Ff]orces?\b", r"\bnewtons?\b",
             r"énergie nucléaire", r"énergie de position", r"cinétique", r"potentielle", r"conservation de l’énergie", r"\batomes?\b", r"\bmolécules?\b",
             r"Type brevet", r"\brendement"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
for nom_, fig_ in F_.items():
    ok(re.search(r"chimique|joule|kWh|\bforce", fig_) is None, f"{nom_} : aucun vocabulaire hors programme dans la figure")

# ---------------------------------------------------------------- couleurs : une couleur par forme d'énergie, partout
FORMES_ = {"électrique": "blue!65!black", "lumineuse": "orange!85!black", "thermique": "red!75!black", "de mouvement": "otGreenDark"}
ok(FM.COUL == FORMES_, "code couleur des formes d’énergie")
nb_lab_ = 0
for nom_, fig_ in F_.items():
    for col_, forme_ in re.findall(r"text=([^,\]]+),anchor=[a-z ]+\] at \([^)]*\) \{énergie(?:\\\\| )(électrique|lumineuse|thermique|de mouvement)", fig_):
        nb_lab_ += 1
        ok(col_ == FORMES_[forme_], f"{nom_} : « énergie {forme_} » écrite en {FORMES_[forme_]} ({col_})")
ok(nb_lab_ >= 40, f"légendes d’énergie colorées contrôlées ({nb_lab_})")


# ---------------------------------------------------------------- diagrammes : reçue, utile, perdue
def diag_ok(nom, recue, sorties):
    f = F_[nom]
    ok(f"énergie\\\\{recue}" in f, f"{nom} : énergie reçue {recue}")
    for forme, st in sorties:
        ok(f"énergie\\\\{forme}\\\\({st})" in f, f"{nom} : énergie {forme} ({st})")
    ok(f.count("-{Stealth[length=2.8mm]}") == 1 + len(sorties), f"{nom} : {1 + len(sorties)} flèches")


for nom_ in ("c_diag_lampe", "ex3_cor"):
    diag_ok(nom_, "électrique", [("lumineuse", "utile"), ("thermique", "perdue")])
for nom_ in ("c_diag_moteur", "ex10_cor"):
    diag_ok(nom_, "électrique", [("de mouvement", "utile"), ("thermique", "perdue")])
diag_ok("ex4_cor2", "de mouvement", [("électrique", "utile"), ("thermique", "perdue")])
diag_ok("ex8_cor2", "lumineuse", [("électrique", "utile"), ("thermique", "perdue")])
diag_ok("ex7_cor2", "lumineuse", [("thermique", "la boîte chauffe")])
for nom_ in ("c_chaine", "ex5_cor"):
    f_ = F_[nom_]
    ok(all(m in f_ for m in ("{cycliste}", "{dynamo}", "{lampe du vélo}", "énergie de mouvement}", "énergie électrique}", "énergie\\\\lumineuse\\\\(utile)",
                             "énergie\\\\thermique\\\\(perdue)")), f"{nom_} : chaîne cycliste → dynamo → lampe complète")
    ok(f_.index("{cycliste}") < f_.index("{dynamo}") < f_.index("{lampe du vélo}"), f"{nom_} : maillons dans l’ordre")
ok(all(m in F_["ex9_cor"] for m in ("{eau qui descend}", "{turbine et alternateur}", "{lampe de la maison}", "énergie de mouvement}", "énergie électrique}")),
   "ex9 : chaîne du barrage complète")
ok("{radiateur}" in F_["ex8_cor"] and "énergie\\\\thermique\\\\(utile)" in F_["ex8_cor"], "ex8 : la chaleur du radiateur est utile")

# ---------------------------------------------------------------- sources : classement juste
RENOUV_ = {"le Soleil": True, "le pétrole": False, "le vent": True, "le charbon": False, "l’eau d’un barrage": True, "le gaz naturel": False}
ok(dict(FM.SRC2) == RENOUV_, "ex2 : classement renouvelable / non renouvelable des six sources")
for k_, (nom_, ren_) in enumerate(FM.SRC2):
    ok(f"{k_ + 1}. {nom_}\\\\{'renouvelable' if ren_ else 'non renouvelable'}" in F_["ex2_cor"], f"ex2_cor : {nom_} bien classé")
ok(sum(RENOUV_.values()) == 3 and "$3$ sources renouvelables sur $6$" in CORRIGES_[1], "ex2 : 3 sources renouvelables sur 6")
ok("{le bois}" in F_["c_sources"] and F_["c_sources"].index("{le bois}") > F_["c_sources"].index("{l’eau des rivières}"), "cours : le bois parmi les renouvelables")

# ---------------------------------------------------------------- puissances
ok([v for _, v in FM.PUISS] == sorted(v for _, v in FM.PUISS), "c_puissance : appareils rangés par puissance croissante")
for n_, p_ in FM.PUISS:
    ok(f"${FM.nb(p_)}$ W" in F_["c_puissance"] and f"${FM.nb(p_)}$ W" in COURS, f"c_puissance : {n_} {p_} W (figure et cours)")
APP_ = dict(FM.APP6)
ok(APP_ == {"bouilloire": 2000, "lampe": 10, "télévision": 100, "aspirateur": 800}, "ex6 : valeurs des plaques")
for n_, p_ in FM.APP6:
    ok(f"{n_.upper()}" in F_["en6_plaques"] and f"${FM.nb(p_)}$ W" in F_["en6_plaques"] and f"${FM.nb(p_)}$ W" in F_["ex6_cor"], f"ex6 : {n_} {p_} W (énoncé et corrigé)")
rang_ = [n for n, _ in sorted(FM.APP6, key=lambda r: r[1])]
ok(rang_ == ["lampe", "télévision", "aspirateur", "bouilloire"] and "Lampe, télévision, aspirateur, bouilloire." in CORRIGES_[5], "ex6 : classement")
ok(APP_["télévision"] / APP_["lampe"] == 10 and "$10$ fois plus puissante" in CORRIGES_[5], "ex6 : télévision = 10 × lampe")
ok(APP_["bouilloire"] / 1000 == 2 and "$2$ kW" in CORRIGES_[5], "ex6 : 2 000 W = 2 kW")
ok(max(APP_, key=APP_.get) == "bouilloire", "ex6 : la bouilloire est la plus puissante")
ok(FM.P10_MOTEUR / FM.P10_CYCLISTE == 2.5 and "$2{,}5$ fois plus puissant" in CORRIGES_[9], "ex10 : moteur = 2,5 × cycliste")
ok(f"${FM.P10_MOTEUR}$ W" in ENONCES_[9] and f"${FM.P10_CYCLISTE}$ W" in ENONCES_[9], "ex10 : puissances dans l’énoncé")
ok("$60$ W" in F_["ex3_cor2"] and "$8$ W" in F_["ex3_cor2"] and "$60$ W" in ENONCES_[2] and "$8$ W" in ENONCES_[2], "ex3 : 60 W et 8 W")

# ---------------------------------------------------------------- boîtes noire et blanche
ok(FM.NOIRE[0][1] == FM.BLANCHE[0][1] == 20, "ex7 : même température de départ")
d_noire_, d_blanche_ = FM.NOIRE[-1][1] - FM.NOIRE[0][1], FM.BLANCHE[-1][1] - FM.BLANCHE[0][1]
ok((d_noire_, d_blanche_) == (18, 7), "ex7 : augmentations 18 °C et 7 °C")
ok(f"${d_noire_}$ °C" in CORRIGES_[6] and f"${d_blanche_}$ °C" in CORRIGES_[6], "ex7 : augmentations dans le corrigé")
ok(all(a[1] > b[1] for a, b in zip(FM.NOIRE[1:], FM.BLANCHE[1:])), "ex7 : la boîte noire toujours plus chaude après le départ")
for (t_, a_), (_, b_) in zip(FM.NOIRE, FM.BLANCHE):
    ok(f"| ${t_}$ | ${FM.fr(a_, 1) if a_ % 1 else int(a_)}$ | ${FM.fr(b_, 1) if b_ % 1 else int(b_)}$ |" in ENONCES_[6], f"ex7 : relevé à {t_} min dans l’énoncé")
ok(all(FM.NOIRE[i][1] < FM.NOIRE[i + 1][1] and FM.BLANCHE[i][1] < FM.BLANCHE[i + 1][1] for i in range(len(FM.NOIRE) - 1)), "ex7 : températures croissantes")
ok("$38$ °C (noire) et $27$ °C (blanche)" in F_["ex7_cor"], "ex7 : lecture finale du graphique")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_situations"] for m in ("thermique", "lumineuse", "électrique", "mouvement", "énergie")), "ex1 : formes absentes du schéma")
ok("renouvelable" not in F_["en2_sources"], "ex2 : classement absent du schéma")
ok(all(m not in F_["en3_lampe"] for m in ("électrique", "lumineuse", "thermique", "utile", "perdue")), "ex3 : diagramme vide dans l’énoncé")
ok(all(c_ not in F_["en3_lampe"] for c_ in FORMES_.values()), "ex3 : flèches non colorées dans l’énoncé")
ok(all(m not in F_["en4_convertisseurs"] for m in ("électrique", "lumineuse", "thermique", "mouvement", "\\to")), "ex4 : conversions absentes du schéma")
ok(all(m not in F_["en5_dynamo"] + F_["en8_maison"] + F_["en9_barrage"] + F_["en10_velo"] for m in ("électrique", "lumineuse", "thermique", "mouvement")),
   "ex5, ex8, ex9, ex10 : formes d’énergie absentes des schémas")
ok("°C" not in F_["en7_boites"].replace("indiquent $20$ °C", ""), "ex7 : seule la température de départ figure sur le schéma")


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
