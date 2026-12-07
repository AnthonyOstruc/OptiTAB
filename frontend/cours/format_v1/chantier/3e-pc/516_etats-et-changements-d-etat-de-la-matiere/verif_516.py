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


# ================================================================ contrôles propres à la notion 516
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig516", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def palier(pts):
    """(début, fin, température) de la partie horizontale d'une courbe, ou None."""
    for (t1, a), (t2, b) in zip(pts, pts[1:]):
        if a == b:
            return t1, t2, a
    return None


def valeur(pts, t):
    for (t1, a), (t2, b) in zip(pts, pts[1:]):
        if t1 <= t <= t2:
            return a + (b - a) * (t - t1) / (t2 - t1)
    raise ValueError(t)


def etat(t, tf, te):
    return "solide" if t < tf else ("liquide" if t < te else "gaz")


# ---------------------------------------------------------------- triangle : lettres de l'exercice 2
noms_ = {l: c[2] for l, c in zip(FM.LETTRES2, FM.CHANGEMENTS)}
ok(noms_ == {"A": "fusion", "B": "solidification", "C": "vaporisation", "D": "liquéfaction", "E": "sublimation", "F": "condensation"},
   "ex2 : lettres du triangle")
ok("A : fusion ; B : solidification." in EXOS and "C : vaporisation ; D : liquéfaction." in EXOS and "E : sublimation ; F : condensation." in EXOS,
   "ex2 : réponses = schéma")
ok("la flèche F" in EXOS and "la flèche D" in EXOS, "ex2 : givre F, buée D")
ok(FM.ORDRE1 == ["liquide", "gaz", "solide"], "ex1 : A liquide, B gaz, C solide")

# ---------------------------------------------------------------- cours
ok(palier(FM.C_PURE) == (4, 14, 0) and palier(FM.C_SALEE) is None, "cours : palier eau pure 4 → 14 min à 0 °C, pas de palier eau salée")
ok("$14 - 4 = 10$ min" in COURS, "cours : durée du palier")
egal(FM.M_TOTAL_C, 68.6, 1, "cours : masse totale")
ok("$68{,}6$ g" in COURS and "$48{,}6$ g" in COURS, "cours : masses écrites")
egal(68.6 - 48.6, 20.0, 1, "cours : masse du glaçon")
egal(2.0 * 1.09, 2.18, 2, "cours : bouteille de 2 L")
egal(2.18 - 2.0, 0.18, 2, "cours : augmentation de volume")

# ---------------------------------------------------------------- exercice 3
egal(FM.M_TOTAL3, 91.5, 1, "ex3 : total")
egal(FM.M_TOTAL3 - FM.M_FLACON3, 30.0, 1, "ex3 : glaçon")
egal(FM.V_GLACE3, 32.7, 1, "ex3 : volume du glaçon = 30,0 × 1,09")
egal(32.7 - 30.0, 2.7, 1, "ex3 : diminution de volume")
ok("? g" in FM.FIGURES["en3_balance"] and "91{,}5" in FM.FIGURES["ex3_cor"], "ex3 : réponse absente de l'énoncé, présente au corrigé")

# ---------------------------------------------------------------- exercice 4
ok(FM.C4[0] == (0, 20) and palier(FM.C4[4:]) == (8, 10, 100) and FM.C4[-1] == (14, 100), "ex4 : courbe")
egal((100 - 20) / 8, 10, 0, "ex4 : 10 °C par minute")
for t_, th_ in FM.C4[:5]:
    ok(th_ == 20 + 10 * t_, f"ex4 : point ({t_}, {th_}) sur la droite")
egal(14 - 8, 6, 0, "ex4 : durée observée")

# ---------------------------------------------------------------- exercice 5
ok(palier(FM.C5A) == (3, 11, 0) and palier(FM.C5B) is None, "ex5 : palier A 3 → 11 min, pas de palier B")
ok(FM.C5B[1] == (4, -3), "ex5 : changement de pente de B à -3 °C")
egal(11 - 3, 8, 0, "ex5 : durée")
ok(valeur(FM.C5A, 8) == 0 and valeur(FM.C5A, 13) < 0, "ex5 : états à 8 et 13 min")

# ---------------------------------------------------------------- exercice 6
ok(palier(FM.C6) == (6, 15, 63) and FM.C6[0] == (0, 90), "ex6 : palier 6 → 15 min à 63 °C")
ok([t for n, t in FM.FUSIONS6 if t == 63] == [63] and dict(FM.FUSIONS6)["acide palmitique"] == 63, "ex6 : identification")
for n_, t_ in FM.FUSIONS6:
    ok(f"| {n_} | ${t_}$ °C |" in EXOS, f"ex6 : tableau {n_}")
egal(15 - 6, 9, 0, "ex6 : durée")

# ---------------------------------------------------------------- exercice 7
egal(FM.V_EAU7 * 1000, 480, 0, "ex7 : masse")
egal(FM.V_GLACE7, 0.5232, 4, "ex7 : volume de glace")
egal(FM.V_GLACE7, 0.52, 2, "ex7 : arrondi")
ok(FM.V_GLACE7 > FM.V_BOUT7, "ex7 : la glace dépasse")
egal(0.52 - 0.50, 0.02, 2, "ex7 : dépassement")

# ---------------------------------------------------------------- exercice 8
for k_, m_ in FM.M8.items():
    ok(m_[0] == 400 and min(m_) >= FM.M_SEC8, f"ex8 : courbe {k_}")
ok(FM.M8["C"].index(150) == 2 and FM.M8["B"].index(150) == 3 and min(FM.M8["A"]) == 200, "ex8 : C sec à 2 h, B à 3 h, A à 200 g")
ok(FM.SEC8 == {"C": 2, "B": 3}, "ex8 : repères du corrigé")
egal(400 - 150, 250, 0, "ex8 : eau au départ")
egal(400 - FM.M8["A"][-1], 200, 0, "ex8 : eau évaporée A")
egal(FM.M8["A"][-1] - 150, 50, 0, "ex8 : eau restante A")

# ---------------------------------------------------------------- exercice 9
ok(palier(FM.C9) == (10, 40, 0) and FM.C9[0] == (0, 20) and FM.C9[-1] == (55, -18), "ex9 : courbe")
egal(40 - 10, 30, 0, "ex9 : durée")
ok(valeur(FM.C9, 25) == 0, "ex9 : à 25 min, sur le palier")
egal(FM.N_GLACONS9 * FM.M_GLACON9, 300, 0, "ex9 : masse d'eau")

# ---------------------------------------------------------------- exercice 10
ok((FM.T_GEL_PURE, FM.T_GEL_SALEE, FM.T_ROUTE, FM.T_FROID) == (0, -10, -3, -15), "ex10 : températures")
ok(FM.T_ROUTE < FM.T_GEL_PURE and FM.T_ROUTE > FM.T_GEL_SALEE and FM.T_FROID < FM.T_GEL_SALEE, "ex10 : comparaisons")

# ---------------------------------------------------------------- exercice 12
tab_ = {n: (f, e) for n, f, e in FM.ESPECES12}
for n_, (f_, e_) in tab_.items():
    ok(f"| {n_} | ${f_}$ °C | ${e_:,}$ °C |".replace(",", "\\,") in EXOS, f"ex12 : tableau {n_}")
ok(etat(20, *tab_["gallium"]) == "solide" and etat(37, *tab_["gallium"]) == "liquide", "ex12 : gallium 20 / 37 °C")
ok([etat(20, *tab_[n]) for n in ("mercure", "eau", "éthanol")] == ["liquide"] * 3, "ex12 : liquides à 20 °C")
ok([n for n, (f, e) in tab_.items() if etat(90, f, e) == "gaz"] == ["éthanol"], "ex12 : seul l'éthanol est gazeux à 90 °C")
ok((FM.T_SALLE, FM.T_MAIN) == (20, 37), "ex12 : températures salle / main")
# cours : tableau des températures
for n_, f_, e_ in (("eau", "0", "100"), ("éthanol", "-114", "78"), ("mercure", "-39", "357")):
    ok(f"| {n_} | ${f_}$ °C | ${e_}$ °C |" in COURS, f"cours : tableau {n_}")
ok(etat(20, -114, 78) == "liquide" and etat(90, -114, 78) == "gaz", "cours : éthanol à 20 et 90 °C")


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
