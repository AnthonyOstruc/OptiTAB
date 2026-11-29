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


# ================================================================ contrôles propres à la notion 562
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import datetime as dt_
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig562", ICI / "figures" / "figures.py")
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
ok(len(PLAN_["cours"]["564"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["502"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for t_ in ENONCES_:
    ok(all(len([c for c in l.split("|") if c.strip()]) <= 4 for l in t_.splitlines() if l.startswith("|")), "tableaux d’énoncé : au plus 4 colonnes")
for mot_ in (r"vitesse de la lumière", r"année-lumière", r"réfraction", r"gravitation", r"\bforces?\b", r"Type brevet", r"\batomes?\b", r"km/s"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")

# ---------------------------------------------------------------- taille des ombres
O_ = {n: FM.ombre_carton(x) for n, x in FM.POS2.items()}
H_ = {n: o[1] - o[0] for n, o in O_.items()}
ok(H_["A"] < H_["B"] < H_["C"], "ex2 : ombre croissante de A à C (lampe de plus en plus proche)")
ok(all(h > FM.CARTE[2] - FM.CARTE[1] for h in H_.values()), "ex2 : ombre toujours plus grande que le carton")
ok("De la plus petite à la plus grande ombre : A, B, C." in CORRIGES_[1], "ex2 : classement")
for n_, (o1, o2) in O_.items():
    ok(f"{o2:.3f}" in F_["ex2_cor"] and f"{o1:.3f}" in F_["ex2_cor"], f"ex2_cor : ombre dessinée pour la lampe en {n_}")
ok(F_["en2_positions"].count("line width=3.2pt") == 0 and "otInk!12" not in F_["en2_positions"], "ex2 : aucune ombre dans l’énoncé")
# théâtre d'ombres : deux fois plus près, ombre deux fois plus grande
ok(abs(FM.taille7(FM.POS7["près"]) / FM.taille7(FM.POS7["loin"]) - 2) < 1e-9 and FM.POS7["loin"] == 2 * FM.POS7["près"], "ex7 : deux fois plus près, ombre deux fois plus grande")
ok("L’ombre devient deux fois plus grande." in CORRIGES_[6], "ex7 : corrigé")

# ---------------------------------------------------------------- ombre du bâton
L_ = {m: FM.longueur_ombre(h) for m, h in FM.HAUTEURS4.items()}
ok(L_["soir"] > L_["matin"] > L_["midi"], "ex4 : ombre la plus longue le soir, la plus courte à midi")
ok(max(L_, key=L_.get) == "soir" and min(L_, key=L_.get) == "midi", "ex4 : extrêmes")
ok("Le soir, car le Soleil est le plus bas ($20$°)." in CORRIGES_[3] and "À midi, car le Soleil est le plus haut." in CORRIGES_[3], "ex4 : corrigé")
for m_, h_ in FM.HAUTEURS4.items():
    ok(f"${h_}$°" in ENONCES_[3], f"ex4 : hauteur du Soleil {m_} dans l’énoncé")
    ok(f"{2.6 + (1 if m_ != 'soir' else -1) * L_[m_]:.3f},0.02)" in F_["ex4_cor"], f"ex4_cor : ombre de longueur H / tan h le {m_}")
ok("line width=3pt" not in F_["en4_journee"] and "rayon" not in F_["en4_journee"], "ex4 : ni ombre ni rayon dans l’énoncé")
ok(F_["en4_journee"].count("(-1.00,0.00) -- (6.00,0.00)") == 3, "ex4 : le même sol dans les trois vignettes de l’énoncé")

# ---------------------------------------------------------------- phases
R_LIT = r"\\fill\[yellow!30\] \(([-\d.]+),([-\d.]+)\) --"


def cote_eclaire(theta):
    s = FM.phase_icone(0, 0, 1, theta)
    xs = [float(a) for a, b in re.findall(r"\(([-\d.]+),([-\d.]+)\)", s.split("\\fill[yellow!30]")[1].split(";")[0])] if "yellow!30" in s else []
    return xs


for th_ in (30, 45, 90, 135):
    ok(min(cote_eclaire(th_)) > -1.001 and sum(cote_eclaire(th_)) / len(cote_eclaire(th_)) > 0, f"phase {th_}° : éclairée à droite (Lune croissante)")
for th_ in (225, 270, 315):
    ok(sum(cote_eclaire(th_)) / len(cote_eclaire(th_)) < 0, f"phase {th_}° : éclairée à gauche (Lune décroissante)")
ok(cote_eclaire(0) == [], "nouvelle lune : aucune partie éclairée")
fr_ = [FM.fraction_eclairee(th) for _, th, _ in FM.PHASES]
ok(fr_[:5] == sorted(fr_[:5]) and fr_[4:] == sorted(fr_[4:], reverse=True), "phases : fraction éclairée croissante puis décroissante")
ok([j for _, _, j in FM.PHASES] == sorted(j for _, _, j in FM.PHASES) and FM.PHASES[4][2] == 15, "phases : jours croissants, pleine lune vers le jour 15")
ok({l: FM.NOMS_TH[th] for l, th in FM.LETTRES3} == {"A": "pleine lune", "B": "premier quartier", "C": "dernier croissant", "D": "lune gibbeuse"}, "ex3 : noms des phases")
ok("".join(l for l, th in sorted(FM.LETTRES3, key=lambda r: r[1])) == "BADC" and "B, A, D, C." in CORRIGES_[2], "ex3 : ordre du cycle")
ok("lettre" not in F_["en3_phases"] and all(m not in F_["en3_phases"] for m in ("lune", "quartier", "croissant")), "ex3 : noms absents de l’énoncé")
# vue de dessus : angle Soleil-Terre-Lune -> phase
noms5_ = [FM.NOMS_TH[(phi - 180) % 360] for phi in FM.POS5]
ok(noms5_ == ["nouvelle lune", "premier quartier", "pleine lune", "dernier quartier"], "ex5 : phases des positions 1 à 4")
for k_, n_ in enumerate(noms5_):
    ok(f"{{{k_ + 1}}}" in F_["ex5_cor2"] and f"{{{n_}}}" in F_["ex5_cor2"], f"ex5 : position {k_ + 1} = {n_}")
ok(len(re.findall(R_LIT, F_["ex5_cor"])) == 3 and len(re.findall(R_LIT, F_["en5_orbite"])) == 0, "ex5 : phases vues dessinées dans le corrigé seulement")
ok("En position 1 : la nouvelle lune." in CORRIGES_[4] and "En position 3 : la pleine lune." in CORRIGES_[4], "ex5 : corrigé")

# ---------------------------------------------------------------- calendrier
d1_ = dt_.datetime(2026, 3, FM.NL1[0], FM.NL1[1])
d2_ = dt_.datetime(2026, 3, FM.NL2[0], FM.NL2[1])
ok((d2_ - d1_) == dt_.timedelta(days=29, hours=12) and FM.CYCLE_H == 708, "ex8 : 29 jours et 12 heures entre les deux nouvelles lunes")
ok(d2_ + (d2_ - d1_) == dt_.datetime(2026, 4, 29, 20), "ex8 : nouvelle lune suivante le 29 avril à 20 h")
ok("Le 29 avril vers 20 h." in CORRIGES_[7] and "$29{,}5$ jours" in CORRIGES_[7], "ex8 : corrigé")
ok([th for _, th in FM.CAL8] == [0, 90, 180, 270, 0], "ex8 : phases du calendrier")
ok(abs((dt_.datetime(2026, 3, 16) - d1_).days - 14.75) < 1, "ex8 : pleine lune au milieu du cycle")

# ---------------------------------------------------------------- éclipses
pl_s, X_s = FM.dans_cone(FM.ECL_S)
pl_l, X_l = FM.dans_cone(FM.ECL_L)
xT_, rT_ = FM.ECL_S["Terre"]
ok(not pl_s and xT_ - rT_ < X_s < xT_ + rT_, "éclipse de Soleil : la pointe de l’ombre de la Lune atteint une petite région de la Terre")
ok(pl_l, "éclipse de Lune : la Lune est entièrement dans le cône d’ombre de la Terre")
ok(FM.ECL_S["Soleil"][0] < FM.ECL_S["Lune"][0] < FM.ECL_S["Terre"][0], "éclipse de Soleil : Lune au milieu")
ok(FM.ECL_L["Soleil"][0] < FM.ECL_L["Terre"][0] < FM.ECL_L["Lune"][0], "éclipse de Lune : Terre au milieu")
for nom_ in ("en6_alignements", "en9_eclipse_lune", "en10_eclipse_soleil"):
    ok("\\fill[otInk!80]" not in F_[nom_] and "yellow!30" not in F_[nom_], f"{nom_} : ni cône d’ombre ni face éclairée dans l’énoncé")
for nom_ in ("c_eclipse_soleil", "c_eclipse_lune", "ex6_cor", "ex9_cor", "ex10_cor"):
    ok("\\fill[otInk!80]" in F_[nom_], f"{nom_} : cône d’ombre dessiné")
ok(F_["c_eclipse_lune"].count("fill=otInk!55,draw=otInk!80") == 1, "éclipse de Lune : la Lune dans l’ombre n’a aucune face éclairée")
ok(round(FM.D_SOLEIL / FM.D_LUNE, -2) == 400 and round(FM.DIST_SOLEIL / FM.DIST_LUNE, -1) == 390, "ex10 : rapports 400 et 390")
ok("$1~392~000 \\div 3~474 \\approx 400{,}7$" in CORRIGES_[9] and "$150~000~000 \\div 384~000 \\approx 390{,}6$" in CORRIGES_[9], "ex10 : calculs")
ok(abs(FM.D_SOLEIL / FM.D_LUNE - 400.7) < 0.05 and abs(FM.DIST_SOLEIL / FM.DIST_LUNE - 390.6) < 0.05, "ex10 : décimales des calculs")

# ---------------------------------------------------------------- zones d'ombre
ok(all(m not in F_["en1_zones"] for m in ("ombre", "cône", "éclairée")) and all(f"{{{k}}}" in F_["en1_zones"] for k in range(1, 5)), "ex1 : zones numérotées, noms absents")
ok(all(m in F_["ex1_cor"] for m in ("ombre propre", "cône", "ombre\\\\portée")), "ex1 : zones nommées dans le corrigé")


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
