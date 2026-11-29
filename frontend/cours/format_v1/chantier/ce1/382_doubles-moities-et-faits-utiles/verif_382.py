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


# ================================================================ contrôles propres à la notion 382
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig382", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES


def plat_(s):
    return s.replace("**", "").replace("\u00a0", " ").replace("1 000", "1000").replace("1\\,000", "1000")


# ---------------------------------------------------------------- additions et soustractions (texte et figures)
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 60, f"au moins 60 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- multiplications (texte + figures)
PLAT_ = plat_(TOUT + " ; " + TXT_FIG_)
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 30, f"au moins 30 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")

# ---------------------------------------------------------------- toutes les phrases « la moitié de A est B » et « le double de A est B »
for a_, b_ in re_.findall(r"[Mm]oitié (?:correcte )?de (\d+) (?:est|:) (\d+)", PLAT_):
    ok(int(a_) == 2 * int(b_), f"moitié fausse : {a_} → {b_}")
for a_, b_ in re_.findall(r"[Dd]ouble de (\d+) (?:est|:) (\d+)", PLAT_):
    ok(2 * int(a_) == int(b_), f"double faux : {a_} → {b_}")
for a_, b_ in re_.findall(r"; de (\d+), (\d+)", PLAT_):
    ok(int(a_) == 2 * int(b_), f"liste de moitiés : {a_} → {b_}")
ok(len(re_.findall(r"[Mm]oitié (?:correcte )?de (\d+) (?:est|:) (\d+)", PLAT_)) >= 30, "phrases de moitiés relues")


# ---------------------------------------------------------------- bandes : deux parts égales, total = 2 × part
def bandes_(nom):
    """Lit chaque bande : les deux nombres dans les parts (style moy ou a) et le total au-dessus (cote)."""
    f = plat_(F_[nom])
    parts = re_.findall(r"\\node\[(?:moy|a),text=(?:otNavy|otGreenDark|otMuted),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{(\d+|\?)\};", f)
    tots = re_.findall(r"\\node\[(?:moy|a),text=(?:otNavy|otGreenDark|otMuted),anchor=south\] at \(([-\d.]+),([-\d.]+)\) \{(\d+|\?)\};", f)
    return parts, tots


n_b_ = 0
for nom_, f_ in F_.items():
    if "fill=otSky,draw=otNavy,line width=1.0pt" not in f_:
        continue
    parts_, tots_ = bandes_(nom_)
    ok(len(parts_) == 2 * len(tots_), f"{nom_} : {len(parts_)} parts pour {len(tots_)} bandes")
    for k_, (_, _, tot_) in enumerate(tots_):
        a_, b_ = parts_[2 * k_][2], parts_[2 * k_ + 1][2]
        ok(a_ == b_, f"{nom_} : parts inégales {a_} / {b_}")
        if "?" not in (a_, tot_):
            ok(int(tot_) == 2 * int(a_), f"{nom_} : {tot_} ≠ 2 × {a_}")
            n_b_ += 1
ok(n_b_ >= 50, f"bandes relues ({n_b_})")

# ---------------------------------------------------------------- décompositions en morceaux
for nom_, n_, mot_ in (("ex2_q1", 560, "moitié"), ("ex8_q1", 486, "moitié"), ("ex9_q1", 738, "moitié"), ("ex10_q1", 470, "moitié"),
                       ("c_moitie_parts", 840, "moitié"), ("c_double_parts", 34, "double")):
    f_ = F_[nom_]
    hauts_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+)\}", f_)]
    bas_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d+)\}", f_)]
    ok(sum(hauts_) == n_, f"{nom_} : morceaux {hauts_} ≠ {n_}")
    att_ = [v // 2 for v in hauts_] if mot_ == "moitié" else [2 * v for v in hauts_]
    ok(bas_ == att_ and (mot_ == "double" or all(v % 2 == 0 for v in hauts_)), f"{nom_} : {bas_}")
    ok(f"{{{mot_} de {n_} : {sum(bas_)}}}" in f_, f"{nom_} : total écrit")
ok(not re_.findall(r"\\node\[moy,text=otGreenDark", F_["en9"]), "en9 : moitiés cachées")

# ---------------------------------------------------------------- erreurs d’Aya et de Noé
for k_, n_, faux_ in ((2, 560, 281), (3, 26, 14), (5, 300, 151), (8, 486, 244), (9, 738, 370), (10, 470, 236)):
    ok(2 * faux_ != n_ and f"{{{faux_} + {faux_} = {2 * faux_}}}" in F_[f"ex{k_}_q5"], f"ex{k_} : erreur d’Aya")
for k_, b_, faux_ in ((1, 12, 25), (4, 150, 301), (7, 135, 271)):
    ok(faux_ % 2 == 1 and faux_ != 2 * b_ and f"{{{2 * b_}}}" in F_[f"ex{k_}_q5"], f"ex{k_} : erreur de Noé")

# ---------------------------------------------------------------- bonds de 25
for nom_, n_ in (("ex6_q1", 4), ("ex6_q3", 3), ("ex6_q4", 2), ("ex6_q5", 1)):
    vals_ = [int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", F_[nom_])]
    ok(vals_ == [25 * k for k in range(n_ + 1)], f"{nom_} : {vals_}")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
NOMBRES_EX_ = set(re_.findall(r"\d+", plat_(EXOS)))
for v_ in ("34", "68", "840", "420"):
    ok(f"de {v_} " not in plat_(EXOS) and f"{v_} + {v_}" not in plat_(EXOS), f"le cours réutilise {v_}")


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
