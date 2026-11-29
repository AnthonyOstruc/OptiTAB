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


# ================================================================ contrôles propres à la notion 381
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig381", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions (texte et figures)
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 25, f"au moins 25 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- multiplications écrites (texte + figures)
PLAT_ = (TOUT + " " + TXT_FIG_).replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 100, f"au moins 100 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
ok(n_eq_ >= 35, f"écritures colorées ({n_eq_})")


def points_(nom, pale=False):
    f = F_[nom]
    if pale:
        return len(re_.findall(r"\\draw\[otMuted!70,line width=0.8pt,dash pattern=on 1.6pt off 1.2pt\] \(", f))
    return len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))


# ---------------------------------------------------------------- grilles coupées : points vifs / pâles selon la question
GRILLES_ = {3: (13, 4), 4: (18, 5), 5: (15, 7), 8: (14, 8), 9: (17, 3), 10: (12, 6)}
for k_, (L_, C_) in GRILLES_.items():
    r_ = L_ - 10
    if k_ not in (3, 4):
        ok(points_(f"ex{k_}_q1") == L_ * C_ and f"{{{10 * C_} + {r_ * C_} = {L_ * C_}}}" in F_[f"ex{k_}_q1"], f"ex{k_} Q1 : grille")
    ok(points_(f"ex{k_}_q2") == 10 * C_ and points_(f"ex{k_}_q2", True) == r_ * C_, f"ex{k_} Q2 : 10 groupes")
    ok(points_(f"ex{k_}_q3") == r_ * C_ and points_(f"ex{k_}_q3", True) == 10 * C_, f"ex{k_} Q3 : le reste")
    ok(points_(f"ex{k_}_q4", True) == r_ * C_ and f"il manque {r_} × {C_} = {r_ * C_}" in F_[f"ex{k_}_q4"], f"ex{k_} Q4 : il manque")
    ok(points_(f"ex{k_}_q5") == (L_ - 1) * C_ and points_(f"ex{k_}_q5", True) == C_, f"ex{k_} Q5 : un groupe retiré")
    ok(f"{r_ * C_}" in EXOS and f"{(L_ - 1) * C_}" in EXOS, f"ex{k_} : réponses écrites")
    x_ = float(re_.search(r"dash pattern=on 4pt off 2pt\] \(([-\d.]+),", F_[f"ex{k_}_q2"]).group(1))
    ok(abs(x_ - 9.5 * FM.PV - FM.GAP / 2) < 0.01, f"ex{k_} : coupe après la 10e colonne")
for nom_, lignes_ in (("ex3_q1", [(13, 4), (16, 3)]), ("ex4_q1", [(18, 5), (17, 4), (19, 6)]), ("c_parts", [(11, 9)])):
    v_ = [int(v) for v in re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark),anchor=center\][^{]*\{(\d+)\}", F_[nom_])]
    att_ = [x for L, C in lignes_ for x in (10 * C, (L - 10) * C, L * C)]
    ok(v_ == att_, f"{nom_} : cartes {v_} ≠ {att_}")
ok(points_("c_grille") == 32 and points_("c_dix") == 20 and points_("c_reste") == 12, "cours : 16 × 2")

# ---------------------------------------------------------------- fois 10 : tableau des rangs avant / après
CH_ = re_.compile(r"\\node\[big([CDU]),anchor=center\][^{]*\{(\d)\}")


def nombres_tableau_(nom):
    """Nombres lus dans les tableaux (une ligne de tableau = 3 cases consécutives du même y)."""
    lignes = {}
    for m in re_.finditer(r"\\node\[big([CDU]),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{(\d)\}", F_[nom]):
        lignes.setdefault(m.group(3), []).append((float(m.group(2)), m.group(1), m.group(4)))
    out = []
    for y in sorted(lignes, key=lambda v: -float(v)):
        cases = sorted(lignes[y])
        out.append(int("".join(ch for _, _, ch in cases)))
    return out


for k_, n_ in ((1, 37), (2, 24), (6, 45), (7, 25)):
    ok(nombres_tableau_(f"ex{k_}_q3") == [n_, 10 * n_], f"ex{k_} Q3 : glissement {nombres_tableau_(f'ex{k_}_q3')}")
    ok(nombres_tableau_(f"ex{k_}_q2") == [10 * n_], f"ex{k_} Q2 : tableau de {10 * n_}")
    ok(F_[f"ex{k_}_q2"].count("\\fill[colC!20]") == (10 * n_) // 100 and F_[f"ex{k_}_q2"].count("\\fill[colD!18]") == n_ % 10, f"ex{k_} Q2 : matériel")
    ok("{0\\\\unité}" in F_[f"ex{k_}_q5"], f"ex{k_} Q5 : 0 unité")
    v_ = [int(v) for v in re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark),anchor=center\][^{]*\{(\d+)\}", F_[f"ex{k_}_q4"])]
    ok(v_ == [10 * n_, 10 * n_ + 10], f"ex{k_} Q4 : {v_}")
ok(nombres_tableau_("ex1_q1") == [37, 370] and nombres_tableau_("ex7_q1") == [25, 250] and nombres_tableau_("c_glisse") == [43, 430], "glissements")
for nom_, paires_ in (("ex2_q1", [(24, 240), (60, 600), (99, 990)]), ("ex6_q1", [(45, 450), (28, 280)]), ("c_fois10", [(52, 520), (80, 800)])):
    txt_ = re_.findall(r"anchor=center\][^{]*\{([\d]+(?:\\textcolor\{otGreenDark\}\{0\})?)\}", F_[nom_])
    lu_ = [int(x.replace("\\textcolor{otGreenDark}{0}", "0")) for x in txt_]
    ok(lu_ == [x for p in paires_ for x in p], f"{nom_} : {lu_}")
ok(F_["en2"].count("{?}") == 3 and F_["en6"].count("{?}") == 2, "énoncés : nombres à trouver")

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
