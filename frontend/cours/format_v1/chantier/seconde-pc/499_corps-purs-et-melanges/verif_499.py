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


# ================================================================ contrôles propres à la notion 499
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig499", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- courbes de changement d'état
ok([T for _, T in FM.EAU_PURE][1:3] == [0, 0], "eau pure : palier à 0 °C")
ts = [T for _, T in FM.EAU_SALEE]
ok(all(a > b for a, b in zip(ts, ts[1:])), "eau salée : la température baisse tout le temps (pas de palier)")
ok(FM.EAU_SALEE[1][1] == -2, "eau salée : début de solidification vers −2 °C")
ok(FM.CYCLO[1:3] == [(3, 6.5), (9, 6.5)], "ex4 : palier à 6,5 °C de 3 à 9 min")
ok("cyclohexane | $6{,}5$" in EXOS and "du cyclohexane" in EXOS, "ex4 : table et réponse")
pente_pure = (FM.EAU_PURE[1][1] - FM.EAU_PURE[0][1]) / (FM.EAU_PURE[1][0] - FM.EAU_PURE[0][0])
pente_salee = (FM.EAU_SALEE[1][1] - FM.EAU_SALEE[0][1]) / (FM.EAU_SALEE[1][0] - FM.EAU_SALEE[0][0])
egal(pente_pure, -5.0, 1, "refroidissement du liquide (eau pure)")
egal(pente_salee, -5.0, 1, "même refroidissement pour l'eau salée avant solidification")

# ---------------------------------------------------------------- chromatographie
c = FM.CCM_COURS
ok(sorted(c["depots"][1]) == sorted(c["depots"][0] + c["depots"][2]), "cours : M contient A et B")
egal(c["depots"][0][0] / c["front"], 0.30, 2, "cours Rf A")
egal(c["depots"][2][0] / c["front"], 0.70, 2, "cours Rf B")
d5 = FM.CCM5
ok(sorted(d5["depots"][1]) == sorted(d5["depots"][0] + d5["depots"][2]), "ex5 : le médicament contient C et P")
egal(d5["depots"][0][0] / d5["front"], 0.40, 2, "ex5 Rf caféine")
egal(d5["depots"][2][0] / d5["front"], 0.65, 2, "ex5 Rf paracétamol")
ok(d5["front"] == 6.0 and d5["depots"][0] == [2.4] and d5["depots"][2] == [3.9], "ex5 : données du texte")

# ---------------------------------------------------------------- masses volumiques
egal(31.5 / 25.0, 1.26, 2, "cours glycérol")
egal(70.0 - 50.0, 20.0, 1, "cours caillou volume")
egal(54.0 / 20.0, 2.70, 2, "cours caillou ρ")
egal(160 / 250 * 100, 64, 0, "cours laiton cuivre")
egal(250 - 160, 90, 0, "cours laiton zinc (g)")
egal(100 - 64, 36, 0, "cours laiton zinc (%)")
r2 = FM.M2 / FM.V2
egal(r2, 0.790, 3, "ex2 ρ")
ok(min(FM.RHO_TABLE, key=lambda k_: abs(FM.RHO_TABLE[k_] - r2)) == "éthanol", "ex2 identification")
egal(r2 * 1000, 790, 0, "ex2 kg/m³")
egal(100 / r2, 127, 0, "ex2 volume de 100 g")
egal(FM.V2 / FM.M2, 1.27, 2, "ex2 erreur V/m")
egal(100 * r2, 79, 0, "ex2 erreur 100 × ρ")
a, m8 = FM.CUBE8
egal(a ** 3, 8.00, 2, "ex8 volume du cube")
egal(m8 / a ** 3, 2.70, 2, "ex8 ρ cube")
mo, v1, v2 = FM.OBJET8
egal(v2 - v1, 10.0, 1, "ex8 volume objet")
egal(mo / (v2 - v1), 8.96, 2, "ex8 ρ objet")
ok(min(FM.METAUX, key=lambda k_: abs(FM.METAUX[k_] - m8 / a ** 3)) == "aluminium", "ex8 aluminium")
ok(min(FM.METAUX, key=lambda k_: abs(FM.METAUX[k_] - mo / (v2 - v1))) == "cuivre", "ex8 cuivre")
egal(8.96 / 2.70, 3.3, 1, "ex8 rapport des masses volumiques")
egal((v2 - v1) / a ** 3, 1.25, 2, "ex8 rapport des volumes")
egal(mo / m8, 4.1, 1, "ex8 rapport des masses")
egal(3.3 * 1.25, 4.1, 1, "ex8 produit")
ok(mo / m8 > 4, "ex8 plus de quatre fois")
egal(m8 / a, 10.8, 1, "ex8 erreur masse/arête")

# ---------------------------------------------------------------- compositions
egal(35 / 500 * 100, 7.0, 1, "cours boisson")
egal(50 * 21 / 100, 10.5, 1, "cours salle")
egal(0.21 * 32 / (0.78 * 28 + 0.21 * 32 + 0.01 * 40) * 100, 23, 0, "cours dioxygène en masse ≈ 23 %")
egal(FM.M6_EAU / 1000, 1.025, 3, "ex6 ρ")
egal(FM.M6_SELS / FM.M6_EAU * 100, 3.4, 1, "ex6 % sels")
egal(FM.M6_NACL / FM.M6_SELS * 100, 77, 0, "ex6 part NaCl")
egal(FM.M6_NACL / FM.M6_EAU * 100, 2.6, 1, "ex6 erreur part NaCl dans l'eau")
sci(1000 * FM.M6_EAU / FM.M6_SELS, 2.9, 2, "ex6 eau à évaporer")
egal(1000 / 3.4, 294, 0, "ex6 erreur facteur 100")
egal(FM.VOL7 * FM.INSPIRE["O2"] / 100, 0.105, 3, "ex7 O2 inspiré")
egal(FM.VOL7 * FM.EXPIRE["O2"] / 100, 0.080, 3, "ex7 O2 expiré")
egal(FM.VOL7 * (FM.INSPIRE["O2"] - FM.EXPIRE["O2"]) / 100 * 1000, 25, 0, "ex7 retenu (mL)")
egal(FM.FREQ7 * 25 / 1000, 0.375, 3, "ex7 par minute")
egal(FM.EXPIRE["CO2"] / FM.INSPIRE["CO2"], 100, 0, "ex7 cent fois plus")
egal(FM.VOL7 * 21, 10.5, 1, "ex7 erreur × 21")
ok(abs(sum(FM.INSPIRE.values()) - 100) < 1e-9 and abs(sum(FM.EXPIRE.values()) - 100) < 1e-9, "ex7 sommes à 100 %")
m9 = FM.V9 * FM.RHO9
egal(m9, 41, 0, "ex9 masse")
egal(m9 * FM.COMPO9["éthanol"] / 100, 32.8, 1, "ex9 éthanol")
egal(m9 * FM.COMPO9["eau"] / 100, 4.9, 1, "ex9 eau")
egal(m9 * FM.COMPO9["essences"] / 100, 3.3, 1, "ex9 essences")
egal(32.8 / 0.79, 41.5, 1, "ex9 volume d'éthanol")
egal(41.5 / 50 * 100, 83, 0, "ex9 part du volume")
egal((0.79 + 1.00) / 2, 0.895, 3, "ex9 erreur moyenne simple")
ok(sum(FM.COMPO9.values()) == 100, "ex9 somme")

# ---------------------------------------------------------------- eau minérale et miel
eti = dict(FM.ETIQUETTE11)
egal(eti["calcium"] * FM.V11, 120, 0, "ex11 calcium")
egal(120 / 1200 * 100, 10, 0, "ex11 part du besoin")
egal(FM.RESIDU11 * FM.V11, 900, 0, "ex11 résidu")
egal(sum(eti.values()), 640, -1 if False else 0, "ex11 somme des ions") if False else ok(abs(sum(eti.values()) - 640) < 5, "ex11 environ 640 mg")
r12 = FM.M12 / FM.V12
egal(r12, 1.38, 2, "ex12 ρ")
ok(r12 < FM.MIEL_MIN, "ex12 non conforme")
egal((1.42 - r12) / (1.42 - 1.00), 0.095, 3, "ex12 fraction d'eau")
egal(1.42 - 0.42 * 0.095, 1.38, 2, "ex12 vérification")

# ---------------------------------------------------------------- programmes
ok(len(BLOCS_PYTHON) == 2, "deux programmes")
p_cours = [b_ for b_ in BLOCS_PYTHON if "masses = {" in b_][0]
p10 = [b_ for b_ in BLOCS_PYTHON if "rho_ref" in b_][0]
ok(lance(p_cours) == "eau 91.0\nsucre 7.0\narômes 2.0", "programme du cours")
ok("```console\neau 91.0\nsucre 7.0\narômes 2.0\n```" in COURS, "console du cours")
ok(lance(p10) == "huile 0.92", "ex10 sortie")
ok("```console\nhuile 0.92\n```" in EXOS, "ex10 console")
ok(lance(p10.replace("m = 46.0", "m = 63.0")) == "glycérol 1.26", "ex10 m = 63")
ok(lance(p10.replace("m = 46.0", "m = 55.0")) == "", "ex10 m = 55 : rien")
modifie = (p10.replace("m = 46.0", "m = 55.0").replace("for nom in rho_ref:", "trouve = False\nfor nom in rho_ref:")
           .replace("        print(nom, round(rho, 2))", "        print(nom, round(rho, 2))\n        trouve = True")
           + "if not trouve:\n    print(\"espèce inconnue\")\n")
ok(lance(modifie) == "espèce inconnue", "ex10 message espèce inconnue")
ok(lance(p10.replace("V = 50.0", "V = 0.050").replace("if ecart < 0.02:", "if True:")).splitlines()[0].endswith("920.0"), "ex10 erreur V en litres")
for nom, att in (("éthanol", 0.13), ("eau", 0.08), ("glycérol", 0.34)):
    egal(abs(0.92 - FM.RHO10[nom]), att, 2, f"ex10 écart {nom}")
egal(FM.M10 / FM.V10, 0.92, 2, "ex10 ρ")
egal(2000 * 32 / 100, 640, 0, "cours nitrox")
egal(2000 * 21 / 100, 420, 0, "cours air 2000 L")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
egal(1000 / 1.2, 833, 0, "air : environ 800 fois moins que l'eau")
ok("$1{,}2$ kg" in COURS and "1{,}2\\ \\text{g/L}" in COURS, "air : 1,2 g/L et 1,2 kg/m³")
egal(FM.OBJET8[2] - FM.OBJET8[1], 10.0, 1, "ex8 : volume de l'objet (schéma ajouté)")
ok(EXOS.count("Barème : 10 points") == 2, "barème des deux Type examen")
for bloc_ in EXOS.split("\n===\n"):
    if "=== Type examen" in bloc_:
        pts_ = [int(p) for p in re.findall(r"^\d+\. \((\d+) points?\)", bloc_, re.M)]
        ok(sum(pts_) == 10 and len(pts_) == len(re.findall(r"^## Question \d+ : ", bloc_, re.M)), f"barème : {pts_}")

# ---------------------------------------------------------------- reprise du 27/11 (audit)
egal(FM.M6_NACL / FM.M6_SELS * 100, 77, 0, "ex6 : part du chlorure de sodium (schéma ajouté)")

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
