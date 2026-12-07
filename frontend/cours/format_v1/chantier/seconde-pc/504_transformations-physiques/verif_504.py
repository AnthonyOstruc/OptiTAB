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
_AVANT10 = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT10[0].read_text(encoding="utf-8") if _AVANT10 else EXOS_GARDES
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


# ================================================================ contrôles propres à la notion 504
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig504", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

LF, LV = FM.L_FUS, FM.L_VAP

# ---------------------------------------------------------------- triangle des changements d'état
NOMS_ATTENDUS = {("S", "L"): "fusion", ("L", "S"): "solidification", ("L", "G"): "vaporisation",
                 ("G", "L"): "liquéfaction", ("S", "G"): "sublimation", ("G", "S"): "condensation"}
for a, b, nom, endo in FM.CHANGEMENTS:
    ok(NOMS_ATTENDUS[(a, b)] == nom, f"changement {a}->{b} = {nom}")
    vers_gaz_ou_liquide = {"S": 0, "L": 1, "G": 2}
    ok(endo == (vers_gaz_ou_liquide[b] > vers_gaz_ou_liquide[a]), f"{nom} : endothermique si les entités s'éloignent")
inv = {(a, b): endo for a, b, _, endo in FM.CHANGEMENTS}
for (a, b), endo in inv.items():
    ok(inv[(b, a)] == (not endo), f"{a}->{b} et {b}->{a} de sens énergétiques opposés")
ok(sorted(FM.NUMEROS.values()) == [1, 2, 3, 4, 5, 6], "numéros du triangle")
ok(all(FM.NUMEROS[n] <= 3 for n in ("fusion", "vaporisation", "sublimation")), "numéros 1 à 3 = endothermiques")
lettre = {nom: l_ for (_, _, nom, _), l_ in zip(FM.CHANGEMENTS, FM.LETTRES1)}
ok(lettre == {"fusion": "A", "solidification": "B", "vaporisation": "C", "liquéfaction": "D", "sublimation": "E",
              "condensation": "F"}, "ex1 : lettres")
ok("A : fusion ; B : solidification." in EXOS and "C : vaporisation ; D : liquéfaction." in EXOS
   and "E : sublimation ; F : condensation." in EXOS, "ex1 : réponses cohérentes avec le schéma")
ok(FM.ORDRE2 == ["gaz", "solide", "liquide"], "ex2 : récipients")
ok([e for _, e in FM.SITUATIONS4] == [True, True, False, False], "ex4 : endo/exo")
ok(FM.EQ3[0].count("H_2O(g)") == 1 and "CO_2(s) \\rightarrow CO_2(g)" in FM.EQ3[1] and "H_2O(l) \\rightarrow H_2O(g)" in FM.EQ3[2], "ex3 : équations")

# ---------------------------------------------------------------- courbe de chauffage
pts = FM.points_courbe()
ok([round(q) for q, _ in pts] == [0, 42, 376, 794, 3054, 3094], "courbe : énergies cumulées")
ok([t for _, t in pts] == [-20.0, 0.0, 0.0, 100.0, 100.0, 120.0], "courbe : températures")
egal(pts[2][0] - pts[1][0], 334, 0, "palier de fusion 334 kJ")
egal(pts[4][0] - pts[3][0], 2260, 0, "palier de vaporisation 2 260 kJ")
egal((pts[4][0] - pts[3][0]) / (pts[2][0] - pts[1][0]), 6.8, 1, "palier de vaporisation presque 7 fois plus long")

# ---------------------------------------------------------------- cours
sci(1.0 * LF, 3.3, 2, "cours 1,0 kg de glace")
sci(0.250 * LV, 5.65, 3, "cours 250 g d'eau")
egal(LV / LF, 6.8, 1, "cours rapport 6,8")
sci(0.500 * 5.9e4, 3.0, 2, "cours étain")
egal(0.500 * 5.9e4 / 1000, 30, 0, "cours étain 30 kJ")
sci(1.13e5 / LV, 5.0, 2, "cours masse vaporisée")
egal(1.13e5 / LV * 1000, 50, 0, "cours 50 g")
sci(3.3e4 / 0.10, 3.3, 2, "cours mesure de L")
sci(LF / 1.0e3, 3.3, 2, "cours durée de fusion")
egal(LV / 1.0e3 / 60, 38, 0, "cours ébullition près de 38 min")
egal(1 / 0.92, 1.09, 2, "cours volume de la glace")
p_cours = [b_ for b_ in BLOCS_PYTHON if "Q_fus" in b_][0]
ok(lance(p_cours) == "0.1 33400 226000\n0.5 167000 1130000\n1.0 334000 2260000", "programme du cours")
ok("```console\n0.1 33400 226000\n0.5 167000 1130000\n1.0 334000 2260000\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercices 5 à 8
egal(FM.M5 * LF, 8350, 0, "ex5 énergie")
sci(FM.M5 * LF, 8.4, 2, "ex5 arrondi")
egal(5.0e4 / (FM.M5 * LF), 6.0, 1, "ex5 six glaçons")
egal(1 / FM.M5, 40, 0, "ex5 quarante fois moins qu'un kilogramme")
sci(FM.M6 * LV, 1.13, 3, "ex6 énergie")
egal(FM.M6 * LV / FM.P6, 565, 0, "ex6 durée (s)")
sci(FM.M6 * LV / FM.P6, 5.7, 2, "ex6 durée arrondie")
egal(FM.M6 * LV / FM.P6 / 60, 9.4, 1, "ex6 minutes")
sci(FM.P6 * 60, 1.2, 2, "ex6 énergie en une minute")
sci(FM.P6 * 60 / LV, 5.3, 2, "ex6 masse par minute")
ok(FM.COURBE7[1][1] == FM.COURBE7[2][1] == 69, "ex7 palier à 69 °C")
egal(FM.COURBE7[2][0] - FM.COURBE7[1][0], 5, 0, "ex7 durée du palier")
ok([n for n, t in FM.FUSIONS7 if t == 69] == ["acide stéarique"], "ex7 identification unique")
egal(30 * 300, 9000, 0, "ex7 énergie")
sci(9.0e3 / 0.045, 2.0, 2, "ex7 L de l'acide stéarique")
ok(abs(2.0e5 / 1.99e5 - 1) < 0.05, "ex7 valeur réaliste (199 kJ/kg)")
sci(FM.M8 * FM.L_VAP35, 7.2, 2, "ex8 énergie")
egal(FM.M8 * FM.L_VAP35 / 3600, 200, 0, "ex8 puissance")

# ---------------------------------------------------------------- exercices 9 à 12
p9 = [b_ for b_ in BLOCS_PYTHON if "vaporisation" in b_ and "for nom in L" in b_][0]
ok(lance(p9) == "fusion 167 kJ\nvaporisation 1130 kJ\n6.8", "ex9 sortie")
ok("```console\nfusion 167 kJ\nvaporisation 1130 kJ\n6.8\n```" in EXOS, "ex9 console")
ok(lance(p9.replace("m = 0.50", "m = 2.0")) == "fusion 668 kJ\nvaporisation 4520 kJ\n6.8", "ex9 avec 2,0 kg")
ok("```console\nfusion 668 kJ\nvaporisation 4520 kJ\n6.8\n```" in EXOS, "ex9 console 2,0 kg")
egal(FM.M9 * LF / 1000, 167, 0, "ex9 figure fusion")
egal(FM.M9 * LV / 1000, 1130, 0, "ex9 figure vaporisation")
sci(FM.M10 * FM.L_SUB_CO2, 1.1, 2, "ex10 énergie")
sci(FM.M10 * FM.L_SUB_CO2, 1.14, 3, "ex10 énergie intermédiaire")
egal(FM.L_SUB_CO2 / LF, 1.7, 1, "ex10 rapport")
sci(FM.M11 * LF, 6.68, 3, "ex11 énergie")
egal(FM.M11 * LF / FM.P11, 835, 0, "ex11 durée")
sci(FM.M11 * LF / FM.P11, 8.4, 2, "ex11 durée arrondie")
egal(FM.M11 * LF / FM.P11 / 60, 14, 0, "ex11 minutes")
egal(200 / 0.92, 217, 0, "ex11 volume de glace")
egal(200 / 0.92 - 200, 17, 0, "ex11 augmentation")
egal(FM.t_eb(FM.ALT12), 84, 0, "ex12 mont Blanc")
egal(FM.EBULLITION[-1][1], 71, 0, "ex12 Everest")
egal((86.7 - 80.1) / 2, 3.3, 1, "ex12 pente")
egal(86.7 - 3.3 * 0.81, 84, 0, "ex12 vérification")
sci(0.10 * 2.3e6, 2.3, 2, "ex12 énergie gaspillée")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
ok(len(FM.SOL24) == len(FM.LIQ24) == 24, "cours : même nombre de molécules avant et après la fusion")
ok(all(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 >= 0.26 - 1e-9 for i, a in enumerate(FM.LIQ24) for b in FM.LIQ24[i + 1:]), "molécules du liquide sans recouvrement")
ok(all(0.13 <= x <= 1.77 for x, _ in FM.LIQ24), "molécules dans le récipient")
egal(FM.V11_GLACE, 217, 0, "ex11 : volume de glace (schéma ajouté)")
ok("Fusion ou dissolution" in EXOS and "s’est dissous" in EXOS, "ex2 : question fusion / dissolution")
ok(EXOS.count("Barème : 10 points") == 2, "barème des deux Type examen")
for bloc_ in EXOS.split("\n===\n"):
    if "=== Type examen" in bloc_:
        pts_ = [int(p) for p in re.findall(r"^\d+\. \((\d+) points?\)", bloc_, re.M)]
        ok(sum(pts_) == 10 and len(pts_) == len(re.findall(r"^## Question \d+ : ", bloc_, re.M)), f"barème : {pts_}")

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
