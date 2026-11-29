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


# ================================================================ contrôles propres à la notion 379
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig379", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions du texte
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)

# ---------------------------------------------------------------- toutes les multiplications écrites (« a × b = c » et « c = a × b »)
PLAT_ = TOUT.replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 80, f"au moins 80 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")
for c_, a_, b_ in re_.findall(r"(?<![\d,×] )(\d+) = (\d+) × (\d+)(?![\d,])", PLAT_):
    ok(int(a_) * int(b_) == int(c_), f"écriture fausse : {c_} = {a_} × {b_}")

# ---------------------------------------------------------------- figures : écriture et nombre d’objets dessinés
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")


def objets_(nom):
    """Objets dessinés et non retirés : points, cubes, feutres (capuchons), verres."""
    f = F_[nom]
    return (len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!35,draw=(?:otNavy|otGreenDark),line width=0.9pt,rounded corners=1pt\]", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!70,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!18,draw=(?:otNavy|otGreenDark),line width=0.9pt,line join=round\]", f)))


def barres_(nom):
    return F_[nom].count("\\fill[colD!18]")


AVEC_DESSIN_ = [n for n in F_ if n.startswith("ex") or n in ("c_trois",)]
CHAINES_ = [n for n in F_ if r"\node[petit,text=otNavy,anchor=south]" in F_[n]]
SANS_COMPTE_ = {"ex2_q1", "ex3_q1", "ex6_q1"} | set(CHAINES_)
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        if "?" in (a_, b_, c_):
            continue
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
        if nom_ in AVEC_DESSIN_ and nom_ not in SANS_COMPTE_:
            ok(objets_(nom_) == int(c_), f"{nom_} : {objets_(nom_)} objets dessinés pour {a_} × {b_} = {c_}")
ok(n_eq_ >= 50, f"au moins 50 écritures dans les figures ({n_eq_})")
ok(objets_("ex2_q1") == 16 + 18 + 28 and objets_("ex6_q1") == 24 + 35 + 18, "petits rectangles des questions 1")
ok(objets_("ex3_q1") == 45 and barres_("ex3_q1") == 6 + 3 and barres_("c_dix") == 7, "barres de dizaines")
ok(objets_("en1") == 20 and objets_("en7") == 40 and objets_("en8") == 30 and objets_("en10") == 18, "objets des énoncés")
ok(objets_("c_trois") == 9, "cours : 3 × 3")

# ---------------------------------------------------------------- chaînes de cartes : doubles et « + un groupe »
ok(len(CHAINES_) == 9, f"9 chaînes ({CHAINES_})")
for nom_ in [n for n in CHAINES_ if n != "en5"]:
    f_ = F_[nom_]
    vals_ = [int(v) for v in re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark),anchor=center\][^{]*\{(\d+)\}", f_)]
    fl_ = re_.findall(r"\\node\[petit,text=otNavy,anchor=south\][^{]*\{(double|\+ \d+)\}", f_)
    ok(len(vals_) == len(fl_) + 1 and len(fl_) >= 1, f"{nom_} : chaîne {vals_} {fl_}")
    for k_, fl1_ in enumerate(fl_):
        attendu_ = 2 * vals_[k_] if fl1_ == "double" else vals_[k_] + int(fl1_[2:])
        ok(vals_[k_ + 1] == attendu_, f"{nom_} : {vals_[k_]} {fl1_} ≠ {vals_[k_ + 1]}")
    leg_ = re_.findall(r"\\node\[petit,text=otNavy,anchor=north\][^{]*\{(\d+) × (\d+)\}", f_)
    ok(len(leg_) == len(vals_) and all(int(a) * int(b) == v for (a, b), v in zip(leg_, vals_)), f"{nom_} : légendes {leg_}")
    e_ = ECR_.findall(f_)
    ok(len(e_) == 1 and int(e_[0][2]) == vals_[-1], f"{nom_} : écriture finale")

# ---------------------------------------------------------------- tables sur une ligne graduée
for nom_, b_ in (("c_table2", 2), ("c_table4", 4), ("c_table5", 5), ("c_table10", 10), ("ex4_q1", 3)):
    f_ = F_[nom_]
    vals_ = [int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", f_)]
    ok(vals_ == [b_ * k for k in range(11)], f"{nom_} : graduations {vals_}")
    ok(f_.count(f"{{+{b_}}}") == 1 and f_.count(r"\draw[flG]") == 10, f"{nom_} : 10 bonds de {b_}")
ok([int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", F_["en4"])] == [0], "en4 : seul 0 est écrit")
ok("0 ; 3 ; 6 ; 9 ; 12 ; 15 ; 18 ; 21 ; 24 ; 27 ; 30" in EXOS and [3 * k for k in range(11)] == [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30], "ex4 : table écrite")
f_ = F_["c_facteur"]
ok(re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", f_) == [str(4 * k) for k in range(9)] and 8 * 4 == 32, "cours : 8 bonds de 4")
f_ = F_["c_lien"]
v2_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+)\}", f_)]
v4_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d+)\}", f_)]
ok(v2_ == [2, 4, 6, 8, 10] and v4_ == [2 * v for v in v2_], f"cours : tables de 2 et 4 {v2_} {v4_}")

# ---------------------------------------------------------------- énoncés : pas de réponse
for nom_ in ("en2", "en3", "en9"):
    ok(" = " not in F_[nom_] and not ECR_.findall(F_[nom_]), f"{nom_} : pas de réponse")
ok(all(x_ in F_["en6"] for x_ in ("{4 × ? = 24}", "{? × 5 = 35}", "{18 = 3 × ?}")), "en6 : trois nombres cachés")
ok("{?}" in F_["en5"] and "{18}" not in F_["en5"] and "{36}" not in F_["en5"], "en5 : doubles à trouver")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les produits des exercices
PROD_EX_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", EXOS.replace("**", ""))}
PROD_CO_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", COURS.replace("**", ""))}
ok(not (PROD_CO_ & PROD_EX_), f"cours et exercices partagent {PROD_CO_ & PROD_EX_}")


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
