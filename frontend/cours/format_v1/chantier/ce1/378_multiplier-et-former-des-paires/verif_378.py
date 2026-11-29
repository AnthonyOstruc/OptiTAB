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


# ================================================================ contrôles propres à la notion 378
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig378", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions du texte
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)

# ---------------------------------------------------------------- toutes les multiplications écrites
PLAT_ = TOUT.replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
for a_, b_, c_, d_, e_ in re_.findall(r"(\d+) × (\d+) = (\d+) × (\d+) = (\d+)", PLAT_):
    ok(int(a_) * int(b_) == int(c_) * int(d_) == int(e_), f"chaîne fausse : {a_} × {b_} = {c_} × {d_} = {e_}")
ok(len(MULT_) >= 60, f"au moins 60 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")

# ---------------------------------------------------------------- figures : écriture et nombre d’objets dessinés
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")


def objets_(nom):
    """Objets dessinés et non retirés (points, cubes, bracelets)."""
    f = F_[nom]
    return (len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!35,draw=(?:otNavy|otGreenDark),line width=0.9pt,rounded corners=1pt\]", f))
            + len(re_.findall(r"\\draw\[(?:otNavy|otGreenDark),line width=2.2pt\]", f)))


SANS_COMPTE_ = {"c_pas_egaux", "c_addition", "ex6_q1", "en2"}
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        if "?" in (a_, b_, c_):
            continue
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
        if nom_ not in SANS_COMPTE_:
            ok(objets_(nom_) == int(c_), f"{nom_} : {objets_(nom_)} objets dessinés pour {a_} × {b_} = {c_}")
ok(n_eq_ >= 40, f"au moins 40 écritures dans les figures ({n_eq_})")
ok(objets_("en1") == 24 and objets_("en2") == 28 and objets_("en7") == 24 and objets_("en8") == 17 and objets_("en10") == 16,
   "nombre d’objets des énoncés")
ok(objets_("en9") == 24 and objets_("en3") == 0, "énoncés 3 et 9")
ok(objets_("ex6_q1") == 8, "ex6 Q1 : 8 objets (1 × 8), rien pour 0 × 6 et 5 × 0")

# ---------------------------------------------------------------- figures de paires : « k paires » et « seul »
PAIRES_ = {"c_impair": 13, "c_pair": 14, "ex8_q1": 17, "ex8_q2": 18, "ex8_q3": 16, "ex8_q4": 19, "ex10_q2": 16, "ex10_q3": 17,
           "ex10_q5": 18}
for nom_, n_ in PAIRES_.items():
    f_ = F_[nom_]
    ok(objets_(nom_) == n_, f"{nom_} : {objets_(nom_)} objets au lieu de {n_}")
    p_ = re_.search(r"\{(\d+) paires?\}", f_)
    ok(p_ and int(p_.group(1)) == n_ // 2, f"{nom_} : nombre de paires")
    ok(("{seul}" in f_) == (n_ % 2 == 1), f"{nom_} : objet seul")
    ok(f_.count("draw=colG") == 0 and f_.count("\\draw[colG,") == n_ // 2, f"{nom_} : paires entourées")

# ---------------------------------------------------------------- pair / impair : couleur du chiffre des unités et étiquette
PAR_ = re_.compile(r"\{(\d*)\\textcolor\{(otGreenDark|red!70!black)\}\{\\underline\{(\d)\}\}\}")
n_par_ = 0
for nom_, f_ in F_.items():
    trouves_ = PAR_.findall(f_)
    for debut_, col_, u_ in trouves_:
        n_par_ += 1
        ok((col_ == "otGreenDark") == (int(u_) % 2 == 0), f"{nom_} : couleur du chiffre {debut_}{u_}")
    if trouves_:
        etiq_ = re_.findall(r"\{(pair|impair)\}", f_)
        ok(etiq_ == ["pair" if int(u_) % 2 == 0 else "impair" for _, _, u_ in trouves_], f"{nom_} : étiquettes pair / impair")
ok(n_par_ >= 10, f"cartes pair / impair ({n_par_})")
for nom_ in ("en4",):
    ok(not PAR_.findall(F_[nom_]) and "{pair}" not in F_[nom_], "en4 : pas de réponse dans l’énoncé")

# ---------------------------------------------------------------- décompositions en paires (exercice 4)
for nom_, n_, total_ in (("ex4_q2", 124, "62 paires, 0 seul"), ("ex4_q3", 305, "152 paires et 1 seul"), ("ex4_q5", 912, "456 paires")):
    f_ = F_[nom_]
    morceaux_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+)\}", f_)]
    seuls_ = len(re_.findall(r"\\node\[moy,text=red!70!black,anchor=center\][^{]*\{1\}", f_))
    paires_ = [int(v) for v in re_.findall(r"\{(\d+)\\\\paires\}", f_)]
    ok(sum(morceaux_) + seuls_ == n_ and seuls_ == n_ % 2, f"{nom_} : morceaux {morceaux_}")
    ok(all(m % 2 == 0 for m in morceaux_) and paires_ == [m // 2 for m in morceaux_], f"{nom_} : paires {paires_}")
    ok(sum(paires_) == n_ // 2 and total_ in f_, f"{nom_} : total")
    ok(f"{n_ // 2} paires" in EXOS, f"{nom_} : réponse écrite")
ok("50 + 10 + 2 = 62" in EXOS and "150 + 2 = 152" in EXOS and "450 + 6 = 456" in EXOS, "sommes des paires")

# ---------------------------------------------------------------- suites de 2 en 2
for nom_ in ("ex5_q1", "ex5_q5", "c_suite", "ex5_q2", "ex5_q3"):
    vals_ = [int(v) for v in re_.findall(r"\{(\d{2,3})\};", F_[nom_])]
    ok(len(vals_) >= 3 and all(v % 2 == 0 for v in vals_) and all(b - a == 2 for a, b in zip(vals_, vals_[1:])), f"{nom_} : {vals_}")
ok([int(v) for v in re_.findall(r"\{(\d{3})\};", F_["ex5_q1"])] == list(range(768, 779, 2)), "ex5 : liste 768 → 778")
ok(len(range(768, 779, 2)) == 6 and "**6 nombres**" in EXOS, "ex5 : 6 nombres")
ok(773 % 2 == 1 and 780 == 778 + 2 and 766 == 768 - 2, "ex5 : 773, 780, 766")

# ---------------------------------------------------------------- réponses des paires dans le texte
ok(17 // 2 == 8 and 17 % 2 == 1 and "8 paires et 1 cube seul" in EXOS, "ex8 Q1")
ok(18 // 2 == 9 and 16 // 2 == 8 and 19 // 2 == 9 and 19 % 2 == 1, "ex8 Q2 à Q4")
ok(16 // 2 == 8 and "8 paires et 1 bracelet seul" in EXOS and "18 bracelets, soit 9 paires" in EXOS, "ex10")
ok(13 // 2 == 6 and "13 = 6 paires et 1 seul" in COURS and 14 // 2 == 7 and "14 = 7 paires" in COURS, "cours : paires")
ok(256 % 2 == 0 and 347 % 2 == 1, "cours : 256 pair, 347 impair")
ok(all(n % 2 == 0 for n in (124, 678, 912)) and all(n % 2 == 1 for n in (305, 911, 679)), "ex4 : parités")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
PRODUITS_EXOS_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", EXOS.replace("**", ""))}
PRODUITS_COURS_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", COURS.replace("**", ""))}
ok(not (PRODUITS_COURS_ & PRODUITS_EXOS_), f"cours et exercices partagent {PRODUITS_COURS_ & PRODUITS_EXOS_}")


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
