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


# ================================================================ contrôles propres à la notion 561
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig561", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["563"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["501"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")

# niveau 5e : ni vitesse de la lumière, ni année-lumière (4e), ni réflexion / réfraction
for mot_ in (r"vitesse de la lumière", r"année-lumière", r"années-lumière", r"km/s", r"300~000", r"réfraction", r"réfléchi", r"réflexion", r"photons?",
             r"\bondes?\b", r"Type brevet", r"\batomes?\b", r"\bforces?\b"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")

# ---------------------------------------------------------------- rayons : jamais au départ d'un œil
R_RAY = r"\\draw\[rayon[R]?\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\)"
R_OEIL = r"\\filldraw\[fill=white,draw=otInk!80,line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) \.\. controls"


def rayons_(nom):
    return [tuple(float(v) for v in m) for m in re.findall(R_RAY, F_[nom])]


def yeux_(nom):
    return [(float(x) + 0.3, float(y)) for x, y in re.findall(R_OEIL, F_[nom])]


n_ray_ = 0
for nom_ in F_:
    for x1, y1, x2, y2 in rayons_(nom_):
        n_ray_ += 1
        for ex_, ey_ in yeux_(nom_):
            ok(math.hypot(x1 - ex_, y1 - ey_) > 0.45, f"{nom_} : aucun rayon ne part d’un œil")
ok(n_ray_ >= 50, f"rayons contrôlés ({n_ray_})")
for nom_ in ("en2_lune", "en4_cartons", "en5_obstacle", "en7_chambre", "en9_espace", "en10_stenope", "en1_objets", "en3_montage", "en6_faisceaux", "en8_laser"):
    ok(not rayons_(nom_) and "diffus" not in F_[nom_], f"{nom_} : aucun rayon dans l’énoncé")


def depuis_(nom, k, p, d=0.6):
    x1, y1, _, _ = rayons_(nom)[k]
    return math.hypot(x1 - p[0], y1 - p[1]) <= d


def vers_(nom, k, p, d=0.6):
    _, _, x2, y2 = rayons_(nom)[k]
    return math.hypot(x2 - p[0], y2 - p[1]) <= d


# chaîne source → objet → œil
for nom_ in ("c_voir", "ex1_cor2"):
    ok(len(rayons_(nom_)) == 2 and depuis_(nom_, 0, (0.0, 2.0)) and vers_(nom_, 0, (2.6, 0.55)) and depuis_(nom_, 1, (2.6, 0.55)) and vers_(nom_, 1, (5.3, 1.4)),
       f"{nom_} : lampe → livre → œil")
ok(len(rayons_("ex2_cor")) == 2 and depuis_("ex2_cor", 0, (0.0, 1.5), 0.8) and vers_("ex2_cor", 0, (3.5, 1.5)) and depuis_("ex2_cor", 1, (3.5, 1.5))
   and vers_("ex2_cor", 1, (6.3, 0.6)), "ex2 : Soleil → Lune → œil")
ok(len(rayons_("ex9_cor")) == 2 and depuis_("ex9_cor", 0, (0.0, 1.2), 0.8) and vers_("ex9_cor", 0, (2.6, 2.2)) and depuis_("ex9_cor", 1, (2.6, 2.2))
   and vers_("ex9_cor", 1, (5.6, 1.2), 0.5), "ex9 : Soleil → Vénus → Terre")
ok(len(rayons_("ex7_cor")) == 2 and depuis_("ex7_cor", 0, (1.0, 2.2)) and vers_("ex7_cor", 0, (3.0, 1.3)) and depuis_("ex7_cor", 1, (3.0, 1.3)), "ex7 : lampe → livre → Tom")
ok("fill=white,draw=otInk!75,line width=0.7pt] (0.000,0.000) circle (0.24)" in F_["en7_chambre"] and "fill=yellow!60" in F_["ex7_cor"], "ex7 : lampe éteinte puis allumée")

# ---------------------------------------------------------------- obstacle : visibilité calculée
ok({n: FM.voit5(n) for n in FM.YEUX5} == {"1": True, "2": False, "3": True}, "ex5 : les yeux 1 et 3 voient la lampe, pas l’œil 2")
R5_ = rayons_("ex5_cor")
ok(len(R5_) == 3, "ex5 : trois rayons")
for (n_, (ex_, ey_)), (x1, y1, x2, y2) in zip(FM.YEUX5.items(), R5_):
    ok(math.hypot(x1 - FM.L5[0], y1 - FM.L5[1]) < 0.35, f"ex5 : rayon {n_} issu de la lampe")
    if FM.voit5(n_):
        ok(abs(math.hypot(x2 - ex_, y2 - ey_) - 0.32) < 0.01, f"ex5 : le rayon atteint l’œil {n_}")
    else:
        ok(abs(x2 - (FM.CARTON5[0][0] - 0.08)) < 0.01 and FM.CARTON5[0][1] <= y2 <= FM.CARTON5[1][1], f"ex5 : le rayon vers l’œil {n_} s’arrête sur le carton")
    ok(abs((y2 - FM.L5[1]) * (ex_ - FM.L5[0]) - (ey_ - FM.L5[1]) * (x2 - FM.L5[0])) < 0.02, f"ex5 : rayon {n_} aligné lampe-œil")
ok("Les observateurs 1 et 3 voient la lampe ; l’observateur 2 ne la voit pas." in CORRIGES_[4], "ex5 : corrigé conforme")

# ---------------------------------------------------------------- cartons alignés / décalés
RA_ = rayons_("ex4_cor")
ok(len(RA_) == 2 and RA_[0][2] > 5.0 and RA_[1][2] < 3.0 and all(abs(r[1] - r[3]) < 1e-6 for r in RA_), "ex4 : A jusqu’à l’œil, B arrêté au carton du milieu, rayons horizontaux")

# ---------------------------------------------------------------- classements
SRC_ = {n.replace("\\\\", " ") for n, s in FM.OBJ1 if s}
ok(SRC_ == {"Soleil", "bougie allumée", "écran allumé"}, "ex1 : sources primaires")
for k_, (n_, s_) in enumerate(FM.OBJ1):
    ok(f"{k_ + 1}. {n_.replace(chr(92) * 2, ' ')}" in F_["ex1_cor"], f"ex1 : {n_} dans le tableau")
ok("Sources primaires : 1, 3, 5 ; objets diffusants : 2, 4, 6." in CORRIGES_[0], "ex1 : bilan")
for n_, t_ in FM.MAT3:
    ok(n_.split(" ")[-1] in ENONCES_[2], f"ex3 : {n_} dans l’énoncé")
col_ = {"transparent": 0, "translucide": 1, "opaque": 2}
ok([t for _, t in FM.MAT3].count("transparent") == 2 and [t for _, t in FM.MAT3].count("opaque") == 2, "ex3 : deux objets par catégorie")
for nom_ in ("en1_objets", "en3_montage"):
    ok(all(m not in F_[nom_] for m in ("source", "diffusant", "transparent", "translucide", "opaque")), f"{nom_} : réponses absentes de l’énoncé")

# ---------------------------------------------------------------- chambre noire (sténopé)
IM_ = FM.image10()
ok(IM_["haut"][1] < IM_["bas"][1], "ex10 : image renversée (le haut de la flamme arrive en bas)")
ok(IM_["bas"][1] - IM_["haut"][1] < FM.BOUGIE10[1][1] - FM.BOUGIE10[0][1], "ex10 : image plus petite que la bougie")
for (x1, y1, x2, y2) in rayons_("ex10_cor"):
    tx_, ty_ = FM.TROU10
    ok(abs((ty_ - y1) * (x2 - x1) - (y2 - y1) * (tx_ - x1)) < 0.02, "ex10 : chaque rayon passe par le trou en ligne droite")
ok(len(rayons_("ex10_cor")) == 2, "ex10 : deux rayons")
ok("L’image est renversée, et plus petite que la bougie." in CORRIGES_[9], "ex10 : corrigé conforme")

# ---------------------------------------------------------------- faisceaux
ok(F_["ex6_cor"].count("\\draw[rayonR]") == 1 and F_["ex6_cor"].count("\\draw[rayon]") == 6, "ex6 : un rayon laser, 3 rayons divergents, 3 parallèles")
PAR_ = [r for r in rayons_("ex6_cor") if r[0] > 5.3]
ok(len(PAR_) == 3 and len({round((r[3] - r[1]) / (r[2] - r[0]), 6) for r in PAR_}) == 1, "ex6 : les rayons C sont parallèles")
DIV_ = [r for r in rayons_("ex6_cor") if 2.9 < r[0] < 3.1]
ok(len(DIV_) == 3 and len({round((r[3] - r[1]) / (r[2] - r[0]), 6) for r in DIV_}) == 3, "ex6 : les rayons B divergent d’un même point")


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
