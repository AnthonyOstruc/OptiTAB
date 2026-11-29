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


# ================================================================ contrôles propres à la notion 370
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig370", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

UNITES_ = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
           "treize", "quatorze", "quinze", "seize"]
DIZ_ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def moins_de_cent_(n):
    if n < 17:
        return UNITES_[n]
    if n < 20:
        return "dix-" + UNITES_[n - 10]
    d, u = divmod(n, 10)
    if d in DIZ_:
        return DIZ_[d] + ("" if u == 0 else "-et-un" if u == 1 else "-" + UNITES_[u])
    if d == 7:
        return "soixante-" + ("et-onze" if u == 1 else moins_de_cent_(10 + u))
    if d == 8:
        return "quatre-vingts" if u == 0 else "quatre-vingt-" + UNITES_[u]
    return "quatre-vingt-" + moins_de_cent_(10 + u)


def lettres_(n):
    """Orthographe rectifiée de 1990 (traits d’union partout), comme dans les programmes de l’école."""
    if n == 1000:
        return "mille"
    c, r = divmod(n, 100)
    if c == 0:
        return moins_de_cent_(r)
    debut = "cent" if c == 1 else UNITES_[c] + "-cent" + ("s" if r == 0 else "")
    return debut if r == 0 else debut + "-" + moins_de_cent_(r)


ok(lettres_(80) == "quatre-vingts" and lettres_(83) == "quatre-vingt-trois" and lettres_(200) == "deux-cents", "fonction lettres")
ok(lettres_(205) == "deux-cent-cinq" and lettres_(71) == "soixante-et-onze" and lettres_(91) == "quatre-vingt-onze", "fonction lettres 2")

# ---------------------------------------------------------------- chaque nombre écrit en lettres est juste
BAS_ = TOUT.lower()
for n_ in (368, 304, 200, 205, 80, 83, 325, 107, 460, 902, 180, 508, 790, 1000, 215, 381, 600, 427, 405, 614):
    ok(lettres_(n_) in BAS_, f"{n_} écrit « {lettres_(n_)} » quelque part")
for faux_ in ("quatre-vingts-un", "quatre-vingts-trois", "quatre-cents-vingt", "dix-cinq", "dix-quatre", "neuf-dix", "milles"):
    i_ = BAS_.find(faux_)
    while i_ != -1:
        ok(BAS_.rfind("«", 0, i_) > BAS_.rfind("»", 0, i_), f"« {faux_} » n’apparaît que cité comme erreur")
        i_ = BAS_.find(faux_, i_ + 1)

# ---------------------------------------------------------------- calculs du cours et des exercices
egal(300 + 60 + 8, 368, 0, "cours 368")
ok(FM.decomp(368) == (3, 6, 8) and FM.decomp(304) == (3, 0, 4), "cours décompositions")
ok("300 + 60 + 8 = 368" in FM.FIGURES["c_compter"], "cours : addition sur le schéma")
egal(10 * 100, 1000, 0, "10 centaines")
egal(325 + 10, 335, 0, "ex1 une barre de plus")
ok(FM.decomp(325) == (3, 2, 5), "ex1")
for n_, d_ in ((107, (1, 0, 7)), (460, (4, 6, 0)), (902, (9, 0, 2)), (427, (4, 2, 7)), (472, (4, 7, 2)), (405, (4, 0, 5)), (614, (6, 1, 4)), (604, (6, 0, 4))):
    ok(FM.decomp(n_) == d_, f"décomposition de {n_}")
egal(400 + 20 + 7, 427, 0, "ex7 stock A")
egal(400 + 70 + 2, 472, 0, "ex7 stock B")
egal(4 + 2 + 7, 13, 0, "ex7 erreur citée")
egal(10 * 10, 100, 0, "ex8 barres")
egal(1000 - 1, 999, 0, "ex5 avant 1 000")
egal(799 + 1, 800, 0, "ex5 après 799")
ok([397 + k for k in range(5)] == [397, 398, 399, 400, 401], "ex5 suite 1")
ok([598 + k for k in range(5)] == [598, 599, 600, 601, 602], "ex5 suite 2")
ok([250 + 100 * k for k in range(5)] == [250, 350, 450, 550, 650], "ex6 suite 1")
ok([125 + 100 * k for k in range(5)] == [125, 225, 325, 425, 525], "ex6 suite 2")
ok([125 + 100 * k for k in range(4)] == [125, 225, 325, 425], "cours de 100 en 100")

# ---------------------------------------------------------------- schémas : bonnes données, énoncés sans réponse
FIG_ = FM.FIGURES


def chiffres_tableau_(nom):
    import re
    return re.findall(r"\\node\[big[CDU]?,anchor=center\][^{]*\{(\d|\?)\}", FIG_[nom])


for nom_, n_ in (("c_tableau", 368), ("ex1_q2", 325), ("ex2_q1", 107), ("ex2_q2", 460), ("ex2_q3", 902), ("ex9_q2", 405),
                 ("ex10_q1", 614), ("ex10_q3", 604)):
    ok(chiffres_tableau_(nom_) == list(f"{n_:03d}"), f"{nom_} : tableau de {n_} ({chiffres_tableau_(nom_)})")
ok(FIG_["en1"].count("\\fill[colC!20]") == 3 and FIG_["en1"].count("\\fill[colD!18]") == 2 and FIG_["en1"].count("fill=colU!28") == 5, "en1 : 3 plaques, 2 barres, 5 cubes")
ok(FIG_["ex1_q4"].count("\\fill[colD!18]") == 3, "ex1 Q4 : 3 barres")
ok(FIG_["c_zero"].count("\\fill[colC!20]") == 3 and FIG_["c_zero"].count("\\fill[colD!18]") == 0 and FIG_["c_zero"].count("fill=colU!28") == 4, "cours : 3 plaques, 0 barre, 4 cubes")
ok(FIG_["ex9_q1"].count("\\fill[colC!20]") == 4 and FIG_["ex9_q1"].count("fill=colU!28") == 5, "ex9 : 4 plaques, 5 cubes")
ok(FIG_["en8"].count("\\fill[colC!20]") == 10 and FIG_["c_mille"].count("\\fill[colC!20]") == 10, "dix plaques")
ok(FIG_["c_compter"].count("\\fill[colC!20]") == 3 and FIG_["c_compter"].count("\\fill[colD!18]") == 6 and FIG_["c_compter"].count("fill=colU!28") == 8, "cours : 368")
ok(FIG_["en7"].count("{100}") == 8 and FIG_["en7"].count("{10}") == 9, "en7 : boîtes des deux stocks")
for nom_, interdit_ in (("en1", "325"), ("en2", "107"), ("en3", "quatre"), ("en4", "deux-cent"), ("en5", "399"), ("en6", "450"),
                        ("en7", "427"), ("en8", "1\\,000"), ("en9", "405"), ("en10", "614")):
    cle_ = interdit_ if interdit_[0].isalpha() else "{" + interdit_ + "}"
    ok(cle_ not in FIG_[nom_], f"{nom_} : la réponse n’est pas sur le schéma")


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
