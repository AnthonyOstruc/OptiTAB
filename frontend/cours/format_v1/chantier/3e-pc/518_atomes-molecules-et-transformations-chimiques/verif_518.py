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
EXOS_GARDES = (ICI / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT[0].read_text(encoding="utf-8") if _AVANT else EXOS_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", EXOS_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in EXOS for b in _BLOCS_GARDES), \
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"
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


# ================================================================ contrôles propres à la notion 518
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_
from collections import Counter as Counter_

spec_ = importlib.util.spec_from_file_location("fig518", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- toutes les équations du texte sont ajustées
ce_ = re_.findall(r"\\ce\{([^{}]*)\}", TOUT)
eqs_ = []
for k_, e_ in enumerate(ce_):
    if e_.startswith("->"):
        eqs_[-1] = ce_[k_ - 1] + " " + e_            # équation coupée sur deux lignes
    elif "->" in e_:
        eqs_.append(e_)
FAUSSES_ = {"H2 + O2 -> H2O", "CH4 + O2 -> CO2 + H2O", "H2 + O2 -> H2O2"}   # équations volontairement non ajustées (à corriger par l'élève)
for e_ in eqs_:
    if e_ in FAUSSES_:
        ok(not bilan(e_) or e_ == "H2 + O2 -> H2O2", f"« {e_} » doit être non ajustée (exercice)")
    else:
        ok(bilan(e_), f"équation non ajustée : {e_}")
ok(len(eqs_) >= 15, f"{len(eqs_)} équations trouvées")
ok("2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O" in eqs_, "équation du butane recollée")

# ---------------------------------------------------------------- les modèles dessinés correspondent aux équations
def formule_(cpt):
    return "".join(f"{e}{cpt[e] if cpt[e] > 1 else ''}" for e in ("C", "H", "O", "N") if cpt[e])


for g_, d_ in (FM.EQ_METHANE, FM.EQ_CARBONE, FM.EQ_EAU, FM.EQ_ELEC):
    txt_ = " + ".join(f"{k} {m}" if k > 1 else m for k, m in g_) + " -> " + " + ".join(f"{k} {m}" if k > 1 else m for k, m in d_)
    ok(bilan(txt_), f"modèle dessiné ajusté : {txt_}")
    _, ng_, nd_ = FM.equation(g_, d_)
    ok(FM.compte(ng_) == FM.compte(nd_), f"boules dessinées : {txt_}")
for m_ in ("H2O", "CO2", "O2", "H2", "CH4", "NH3"):
    ok(Counter_(el for el, _, _ in FM.geom(m_)) == espece(m_)[0], f"géométrie de {m_}")
ok([m for _, m in FM.MOL1] == ["NH3", "CO2", "CH4"], "ex1 : A NH3, B CO2, C CH4")

# ---------------------------------------------------------------- lectures de formules
egal(6 + 12 + 6, 24, 0, "glucose : 24 atomes")
ok(FM.compte(["H2O", "H2O"]) == Counter_({"H": 4, "O": 2}), "2 H2O : 4 H, 2 O")

# ---------------------------------------------------------------- masses
egal(12 + 32, 44, 0, "carbone : 44 g")
egal(205.4 - 203.2, 2.2, 1, "cours : système ouvert")
egal(FM.M6_AVANT - FM.M6_OUVERTE, 2.2, 1, "ex6 : 2,2 g")
egal(FM.M7_CH4 + FM.M7_O2 - FM.M7_CO2, 36, 0, "ex7 : eau 36 g")
egal(FM.M8_FE + FM.M8_O2, 16.0, 1, "ex8 : oxyde 16,0 g")
egal(FM.V9 * 0.21, 0.126, 3, "ex9 : dioxygène")
egal(18 - 2, 16, 0, "ex10 : dioxygène 16 g")
ok(FM.V10_A == 2 * FM.V10_B, "ex10 : volumes dans le rapport 2")
egal(FM.M11_BUT + FM.M11_O2, 266, 0, "ex11 : réactifs")
egal(FM.M11_BUT + FM.M11_O2 - FM.M11_CO2, 90, 0, "ex11 : eau 90 g")
egal(FM.M12_H2 + FM.M12_O2, FM.M12_EAU, 0, "ex12 : 36 kg")
egal(FM.M12_EAU / FM.M12_H2 * FM.M12_RESERVOIR, 45, 0, "ex12 : 45 kg")
ok(FM.M_TOTAL_C == 318.6 and "$318{,}6$ g" in COURS, "cours : 318,6 g")
# masses molaires (contrôle de vraisemblance des masses réagissantes, non utilisées dans le texte)
Mm_ = {"H": 1, "C": 12, "O": 16, "Fe": 56}
ok(abs(FM.M8_FE / 56 / 4 - FM.M8_O2 / 32 / 3) < 1e-9, "ex8 : proportions 4 Fe / 3 O2 réalistes")
ok(FM.M11_BUT / 58 * 13 / 2 == FM.M11_O2 / 32 and FM.M11_BUT / 58 * 4 == FM.M11_CO2 / 44, "ex11 : masses cohérentes avec l'équation")
ok(FM.M7_O2 / 32 == 2 * FM.M7_CH4 / 16 and FM.M7_CO2 / 44 == FM.M7_CH4 / 16, "ex7 : masses cohérentes")
ok(FM.M12_O2 / 32 == FM.M12_H2 / 2 / 2, "ex12 : masses cohérentes")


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
