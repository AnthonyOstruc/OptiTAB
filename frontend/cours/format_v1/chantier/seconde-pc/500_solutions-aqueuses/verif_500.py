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


# ================================================================ contrôles propres à la notion 500
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig500", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def rho_sel(c):
    """Masse volumique (g/mL) d'une solution de chlorure de sodium de concentration c (g/L), droite des figures."""
    return 1 + FM.PENTE_SEL * c


# ---------------------------------------------------------------- données des figures
for c, r_ in FM.GAMME_SEL:
    egal(rho_sel(c), r_, 3, f"point d'étalonnage {c} g/L sur la droite")
egal((1.035 - 1) / FM.PENTE_SEL, 50, 0, "cours : 1,035 g/mL -> 50 g/L")
egal((FM.RHO_SAUMURE - 1) / FM.PENTE_SEL, 70, 0, "ex11 : 1,049 g/mL -> 70 g/L")
teintes = [int(FM.teinte(c).split("!")[1]) for c in FM.ECHELLE6]
ok(all(a < b for a, b in zip(teintes, teintes[1:])), "échelle : plus concentré = plus foncé")
ok(sorted(FM.ECHELLE_COURS + [FM.INCONNU_COURS]).index(FM.INCONNU_COURS) == 2, "cours : S entre 4 et 6 mg/L")
ok(4 < FM.INCONNU_COURS < 6, "cours : 4 < C < 6")
ok(6 < FM.INCONNU6 < 8, "ex6 : 6 < C < 8")
ok("entre celles des étalons à $4$ et à $6$ mg/L" in COURS and "C_m \\approx 5" in COURS, "cours : encadrement écrit")
ordre = [l_ for _, l_ in sorted(zip(FM.ORDRE4, "ABCDE"))]
ok("".join(ordre) == "BDEAC", f"ex4 : ordre {''.join(ordre)}")
ok("B, D, E, A, C" in EXOS, "ex4 : ordre écrit")
ok("$1\\,035$ g" in FM.FIGURES["en3_eau_salee"], "ex3 : balance à 1 035 g")
ok("$0{,}18$ g" in FM.FIGURES["en12_serum"], "ex12 : résidu 0,18 g")
ok("$100$ g de sel" in FM.FIGURES["en7_saturation"] and "$250$ mL" in FM.FIGURES["en7_saturation"], "ex7 : données du schéma")

# ---------------------------------------------------------------- cours
egal(360 * 0.500, 180, 0, "cours solubilité du sel dans 500 mL")
egal(12 / 0.400, 30, 0, "cours eau sucrée")
egal(30 * 0.050, 1.5, 1, "cours masse dans 50 mL")
egal(rho_sel(30) * 1000, 1021, 0, "cours eau salée à 30 g/L : 1 021 g/L")
egal(0.080 * 1000, 80, 0, "cours mg/L")
egal(40 * 0.0500, 2.0, 1, "cours glucose")
egal(60 / 3.0, 20, 0, "cours facteur 20")
egal(200.0 / 20, 10.0, 1, "cours V0")
egal(60 * 10.0, 3.0 * 200.0, 0, "cours conservation C0V0 = C1V1")
egal(200 + 10, 210, 0, "cours volume faux")
ok("$1\\,021$ g" in COURS and "$C_m = 30\\ \\text{g/L}$" in COURS and "Diluer vingt fois" in COURS, "cours : exemples modifiés présents")
egal(2.0 / 1000, 0.0020, 4, "cours : trois dilutions au dixième")
egal(27 / 0.250, 108, 0, "cours boisson sucrée")
egal(108 / 1000, 0.108, 3, "cours g/mL")
egal(360 * 0.100, 36, 0, "cours saturation : 36 g")
egal(50 - 36, 14, 0, "cours saturation : 14 g au fond")
ok(30 < 36, "cours : 30 g se dissolvent")
egal(250.0 / 5.0, 50, 0, "cours F avec la verrerie")
egal(4.0 / 50, 0.080, 3, "cours C1 = 0,080 g/L")
egal(20 / 4, 5, 0, "cours échelle F")
egal(10.0 / 5, 2.0, 1, "cours échelle V0")
egal((1.028 - 1) / FM.PENTE_SEL, 40, 0, "cours saumure diluée : 40 g/L")
egal(2 * 40, 80, 0, "cours saumure : 80 g/L")
ok(lance("C = 2.0\nfor etape in range(1, 6):\n    C = C / 5\n    print(etape)\n") == "1\n2\n3\n4\n5", "cours range(1, 6)")

# ---------------------------------------------------------------- exercice 2
c2 = FM.M2 / (FM.V2 / 1000)
egal(c2, 20, 0, "ex2 Cm")
egal(c2 * 1.00, 20, 0, "ex2 un litre")
egal(c2 * 0.150, 3.0, 1, "ex2 verre de 150 mL")
egal(FM.M2 / FM.V2, 0.02, 2, "ex2 erreur V en mL")

# ---------------------------------------------------------------- exercice 3
egal(FM.M3_SEL / FM.V3, 50.0, 1, "ex3 Cm")
egal(FM.M3_SOL / FM.V3, 1035, 0, "ex3 ρ en g/L")
egal(FM.M3_SOL / 1000, 1.035, 3, "ex3 ρ en g/mL")
egal(FM.M3_SOL - FM.M3_SEL, 985, 0, "ex3 masse d'eau")
egal(rho_sel(50), 1.035, 3, "ex3 accord avec la droite d'étalonnage")
egal(rho_sel(100), 1.07, 2, "ex3 solution deux fois plus concentrée")
egal(1.07 / 1.035, 1.03, 2, "ex3 hausse d'environ 3 %")

# ---------------------------------------------------------------- exercice 4
egal(15 * 0.1000, 1.5, 1, "ex4 masse de glucose")
ok("$1{,}5$ g de glucose" in FM.FIGURES["en4_etapes"], "ex4 schéma : 1,5 g")

# ---------------------------------------------------------------- exercice 5
F5 = FM.C5_MERE / FM.C5_FILLE
egal(F5, 10, 0, "ex5 F")
egal(FM.C5_FILLE / FM.C5_MERE, 0.10, 2, "ex5 erreur F inversé")
egal(FM.V5_FILLE / F5, 10.0, 1, "ex5 V0")
egal(FM.V5_FILLE * F5, 1000, 0, "ex5 erreur multiplier")
egal(FM.C5_FILLE * FM.V5_FILLE / FM.C5_MERE, 10.0, 1, "ex5 autre méthode")
egal(FM.C5_MERE * 0.0100, 0.50, 2, "ex5 masse prélevée")
egal(FM.C5_FILLE * 0.1000, 0.50, 2, "ex5 masse dans la fille")
egal(FM.V5_FILLE / 20, 5.0, 1, "ex5 vingt fois")
egal(FM.C5_MERE / 20, 2.5, 1, "ex5 concentration vingt fois moindre")
egal(100 * 2.0, 4 * 50.0, 0, "ex6 conservation")
egal(90 / 0.250, 360, 0, "ex7 vérification")
egal(0.020 * 50, 1.00, 2, "ex8 vérification C1 × F")
egal(4 * 5.0, 20, 0, "ex2 quatre fois")
egal(150 / 250, 0.6, 1, "ex2 fraction du verre")
egal(0.6 * 5.0, 3.0, 1, "ex2 vérification")

# ---------------------------------------------------------------- exercice 6
egal(100 / 4, 25, 0, "ex6 F")
egal(50.0 / 25, 2.0, 1, "ex6 V0")
egal((6 + 8) / 2, 7, 0, "ex6 milieu")

# ---------------------------------------------------------------- exercice 7
mmax = FM.SOLUB_SEL * FM.V7_EAU
egal(mmax, 90, 0, "ex7 masse maximale de sel")
egal(FM.M7_SEL - mmax, 10, 0, "ex7 sel non dissous")
egal(FM.SOLUB_SUCRE * FM.V7_EAU, 500, 0, "ex7 sucre maximal")
ok(FM.SOLUB_SUCRE / FM.SOLUB_SEL > 5, "ex7 plus de cinq fois")
egal((FM.M7_SEL - mmax) / FM.SOLUB_SEL, 0.028, 3, "ex7 eau à ajouter (L)")
egal((FM.M7_SEL - mmax) / FM.SOLUB_SEL * 1000, 28, 0, "ex7 eau à ajouter (mL)")
egal(10 * 360, 3600, 0, "ex7 erreur produit")

# ---------------------------------------------------------------- exercice 8
egal(FM.C8_MERE * FM.V8_MERE / 1000, 0.100, 3, "ex8 masse pesée")
F8 = FM.C8_MERE / FM.C8_FILLE
egal(F8, 50, 0, "ex8 F")
egal(FM.C8_MERE / 0.20, 5, 0, "ex8 erreur virgule")
egal(FM.V8_FILLE / F8, 1.00, 2, "ex8 V0")
egal(FM.C8_MERE * 1.00, FM.C8_FILLE * FM.V8_FILLE, 2, "ex8 C0V0 = C1V1")
sci(FM.C8_MERE * 0.00100, 1.00, 3, "ex8 masse dans le prélèvement")
sci(FM.C8_FILLE * FM.V8_FILLE / 1000, 1.0, 2, "ex8 masse dans la fille")

# ---------------------------------------------------------------- exercice 9 (programme)
p9 = [b_ for b_ in BLOCS_PYTHON if "gamme = [" in b_ and "if C > Cm" not in b_][0]
p9b = [b_ for b_ in BLOCS_PYTHON if "if C > Cm" in b_][0]
sortie9 = "10.0 5.0\n20.0 10.0\n40.0 20.0\n60.0 30.0"
ok(lance(p9) == sortie9, "ex9 sortie du programme")
ok("```console\n" + sortie9 + "\n```" in EXOS, "ex9 console écrite")
ok(list(FM.GAMME9) == [10.0, 20.0, 40.0, 60.0] and FM.CM9 == 100.0 and FM.VF9 == 50.0, "ex9 figure = programme")
egal(FM.CM9 / 40, 2.5, 1, "ex9 F à 40 g/L")
egal(FM.VF9 / 2.5, 20.0, 1, "ex9 V0 à 40 g/L")
p9_120 = p9.replace("60.0]", "60.0, 120.0]")
ok(lance(p9_120).splitlines()[-1] == "120.0 60.0", "ex9 ligne 120.0 60.0")
complet = p9_120.split("for C in gamme:")[0] + p9b
ok(lance(complet) == sortie9 + "\n120.0 impossible", "ex9 programme modifié")
egal(FM.CM9 * FM.VF9 / 10.0, 500, 0, "ex9 erreur formule inversée")

# ---------------------------------------------------------------- exercice 10
egal(1 + 7, FM.F10, 0, "ex10 F")
egal(FM.C10_SIROP / FM.F10, 110, 0, "ex10 concentration")
egal(FM.V10_VERRE / FM.F10, 30, 0, "ex10 volume de sirop")
egal(FM.V10_VERRE - 30, 210, 0, "ex10 eau")
egal(210 / 30, 7, 0, "ex10 sept fois")
egal(110 * FM.V10_VERRE / 1000, 26.4, 1, "ex10 sucre (boisson)")
egal(FM.C10_SIROP * 0.030, 26.4, 1, "ex10 sucre (sirop)")
egal(240 / 7, 34, 0, "ex10 erreur 240/7")
egal(110 * 240, 26400, 0, "ex10 erreur mL")
egal(FM.C10_SIROP / 16, 55, 0, "ex10 dilution 1 + 15")
egal(55 * 0.240, 13.2, 1, "ex10 sucre dilué")
ok(26.4 > 25, "ex10 dépasse 25 g")

# ---------------------------------------------------------------- exercice 11
r11 = 20.98 / 20.00
egal(r11, FM.RHO_SAUMURE, 3, "ex11 ρ mesurée = celle de la figure")
egal((r11 - 1) / FM.PENTE_SEL, 70, 0, "ex11 concentration")
ok((1.05 - 1) / FM.PENTE_SEL - 70 > 1, "ex11 arrondi à 1,05 : plus de 1 g/L d'écart")
egal(40 * 0.1000, 4.0, 1, "ex11 étalon à 40 g/L")
egal(rho_sel(20) - 1, 0.014, 3, "ex11 0,014 g/mL tous les 20 g/L")
egal(0.049 / 0.014, 3.5, 1, "ex11 3,5 fois")
egal(3.5 * 20, 70, 0, "ex11 70 g/L")
ok(60 <= 70 <= 80, "ex11 conforme")
egal(70 * 2.0, 140, 0, "ex11 masse pour 2,0 L")
ok(140 > 250 / 2, "ex11 plus de la moitié d'un paquet de 250 g")

# ---------------------------------------------------------------- exercice 12
egal(FM.C12 * FM.V12_POCHE / 1000, 4.5, 1, "ex12 sel dans la poche")
egal(FM.C12 * 1.00, 9.0, 1, "ex12 un litre")
egal(FM.C12_STOCK / FM.C12, 10, 0, "ex12 F")
egal(250.0 / 10, 25.0, 1, "ex12 V0")
egal(250 + 25, 275, 0, "ex12 erreur volume")
egal(FM.M12_RESIDU / (FM.V12_EVAP / 1000), 9.0, 1, "ex12 contrôle")
egal(FM.M12_RESIDU / FM.V12_EVAP, 0.009, 3, "ex12 en g/mL")
egal(rho_sel(9.0), 1.006, 3, "ex12 ρ du sérum")
egal(rho_sel(8.1), 1.0057, 4, "ex12 ρ à 8,1 g/L")
egal(9.0 * 0.9, 8.1, 1, "ex12 10 % de moins")
ok(rho_sel(9.0) - rho_sel(8.1) < 0.001, "ex12 écart inférieur à 0,001 g/mL")

# ---------------------------------------------------------------- programme du cours
ok(len(BLOCS_PYTHON) == 3, "trois programmes (cours, ex9, ex9 modifié)")
p_cours = [b_ for b_ in BLOCS_PYTHON if "for etape" in b_][0]
ok(lance(p_cours) == "1 0.2\n2 0.02\n3 0.002", "programme du cours")
ok("```console\n1 0.2\n2 0.02\n3 0.002\n```" in COURS, "console du cours")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
ok(FM.ECHELLE6_FINE.count(FM.INCONNU6) == 1, "ex6 : S dans l'échelle resserrée (schéma ajouté)")
egal(1035 - 50.0, 985, 0, "ex3 : masse d'eau (schéma ajouté)")
egal(90 / 9.0 * 25.0, 250.0, 1, "ex12 : dilution du schéma ajouté")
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
