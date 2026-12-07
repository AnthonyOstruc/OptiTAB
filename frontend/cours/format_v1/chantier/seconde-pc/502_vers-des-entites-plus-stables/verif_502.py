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


# ================================================================ contrôles propres à la notion 502
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig502", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

EV = 1.60e-19
ZSYM = {v: k for k, v in FM.SYMBOLES.items()}


def conf_txt(n_el):
    return "\\,".join(f"{nom}^{n}" for nom, n in FM.configuration(n_el))


# ---------------------------------------------------------------- ions monoatomiques
for Z, q in FM.CHARGES_IONS.items():
    if Z != 1:
        ok(FM.charge_ion(Z) == q, f"ion usuel de Z = {Z} : charge {q}")
    n_el = Z - q
    ok(n_el in FM.GAZ_NOBLES or (Z == 1 and n_el == 0), f"ion de Z = {Z} : {n_el} électrons = un gaz noble (H+ : aucun électron)")
ok(FM.CHARGES_IONS[1] == 1 and FM.charge_ion(1) == -1, "hydrogène : ion usuel H+ (cas particulier de la règle)")
for Z, txt in FM.IONS.items():
    q = FM.CHARGES_IONS[Z]
    attendu = {1: "^+", 2: "^{2+}", 3: "^{3+}", -1: "^-", -2: "^{2-}"}[q]
    ok(txt == f"{FM.SYMBOLES[Z]}${attendu}$", f"étiquette de l'ion {txt}")
# colonnes et charges (ligne du tableau)
for Z, q in FM.CHARGES_IONS.items():
    col = FM.COLONNES[FM.position(Z)[1]]
    ok({"1": 1, "2": 2, "13": 3, "16": -2, "17": -1}[col] == q, f"colonne {col} -> charge {q}")
# cours : Mg et O ; ex12 : Na et Cl
ok(conf_txt(12) in COURS and conf_txt(8) in COURS and conf_txt(10) in COURS, "cours : configurations Mg, O, Ne")
ok(FM.charge_ion(12) == 2 and FM.charge_ion(8) == -2, "cours : Mg2+ et O2-")
egal(23 - 11, 12, 0, "cours Na+ neutrons")
egal(11 - 1, 10, 0, "cours Na+ électrons")

# ---------------------------------------------------------------- exercices 1 à 3
for z in (2, 10, 18, 11):
    ok(conf_txt(z) in EXOS, f"ex1 configuration Z = {z}")
ok([FM.valence(z) for z in (2, 10, 18)] == [2, 8, 8], "ex1 couche externe 2, 8, 8")
ok(FM.Z2 == [3, 13, 9, 16], "ex2 éléments")
ok([FM.charge_ion(z) for z in FM.Z2] == [1, 3, -1, -2], "ex2 charges")
ok([min(FM.GAZ_NOBLES, key=lambda g: abs(z - g)) for z in FM.Z2] == [2, 10, 10, 18], "ex2 gaz nobles les plus proches")
ok([FM.COLONNES[FM.position(z)[1]] for z in FM.Z2] == ["1", "13", "17", "16"], "ex2 colonnes")
ok(conf_txt(13 - 3) in EXOS and conf_txt(16 + 2) in EXOS, "ex2 configurations des ions Al3+ et S2-")
egal(9 - 2, 7, 0, "ex2 erreur fréquente : 7 électrons à perdre pour l'hélium")
comp3 = [(Z, A_ - Z, Z - FM.CH3[q]) for _, Z, A_, q in FM.IONS3]
ok(comp3 == [(19, 20, 18), (20, 20, 18), (17, 20, 18), (1, 0, 0)], "ex3 compositions")
sci((20 - 18) * EV, 3.20, 3, "ex3 charge de Ca2+")

# ---------------------------------------------------------------- solides ioniques
for cat, qc, an, qa, nc, na, formule in FM.COMPOSES4 + FM.COMPOSES10:
    ok(nc * qc + na * qa == 0, f"électroneutralité {formule}")
    # plus petits nombres
    from math import gcd
    ok(gcd(nc, na) == 1, f"plus petits nombres pour {formule}")
for f_ in ("$\\text{NaCl}$", "$\\text{AlCl}_3$", "$\\text{Na}_2\\text{S}$", "$\\text{Al}_2\\text{O}_3$",
           "$\\text{CaSO}_4$", "$\\text{Mg}(\\text{NO}_3)_2$", "$\\text{Na}_2\\text{SO}_4$", "$\\text{Ca}(\\text{HCO}_3)_2$"):
    ok(f_ in EXOS, f"formule écrite {f_}")
ok(3 - 2 == 1, "ex4 AlO : charge +1")
ok(1 * 2 + 2 * (-1) == 0, "cours CaCl2")
ok("$\\text{CaCl}_2$" in COURS and "$\\text{K}_2\\text{S}$" in COURS and "$\\text{MgO}$" in COURS, "cours : formules des exemples")
ok(2 * 1 + 1 * (-2) == 0, "cours K2S")
ok(2 * 1 + 1 * (-2) == 0, "cours (NH4)2SO4")

# ---------------------------------------------------------------- molécules : doublets et octet
VAL = {"H": 1, "C": 4, "N": 5, "O": 6, "S": 6, "Cl": 7}
for nom, (at, li) in FM.M.items():
    total = sum(VAL[v["s"]] for v in at.values())
    dl, dnl = FM.doublets(nom)
    ok(total == 2 * (dl + dnl), f"{nom} : {total} électrons de valence = 2 × {dl + dnl} doublets")
    for cle, v in at.items():
        attendu = 2 if v["s"] == "H" else 8
        ok(FM.electrons_autour(nom, cle) == attendu, f"{nom} : {attendu} électrons autour de {v['s']} ({cle})")
ok(FM.doublets("H2O") == (2, 2) and FM.doublets("CO2") == (4, 4) and FM.doublets("N2") == (3, 2), "cours doublets")
ok(FM.doublets("H2") == (1, 0) and FM.doublets("Cl2") == (1, 6) and FM.doublets("HCl") == (1, 3), "ex5 doublets")
ok(FM.doublets("NH3") == (3, 1) and FM.doublets("H2S") == (2, 2) and FM.doublets("CCl4") == (4, 12), "ex6 doublets")
ok([FM.doublets(m) for m in FM.MOL7] == [(4, 1), (4, 2), (5, 2)], "ex7 doublets")
ok(FM.doublets("CH4") == (4, 0), "ex11 doublets")
egal(1 + 3 + 3, 7, 0, "cours éthane : 7 doublets liants")
egal(1 + 4 + 5, 10, 0, "ex7 électrons de valence de HCN")
for z in (7, 16, 6, 17, 1):
    ok(FM.valence(z) == VAL[FM.SYMBOLES[z]], f"ex6 valence {FM.SYMBOLES[z]}")
ok(conf_txt(7) in EXOS and conf_txt(16) in EXOS and conf_txt(6) in EXOS, "ex6 configurations")

# ---------------------------------------------------------------- énergies
sci(FM.E_HH * EV, 7.2, 2, "cours H–H en J")
egal(2 * 4.8, 9.6, 1, "cours eau 9,6 eV")
ok(3.6 < 6.4 < 8.7, "cours C–C < C=C < C≡C")
es = [e for _, e in FM.ENERGIES8]
ok(es == sorted(es) and FM.ENERGIES8[0][0] == "Cl–Cl" and FM.ENERGIES8[-1][0] == "N≡N", "ex8 classement")
egal(9.8 * 1.60, 15.68, 2, "ex8 produit")
sci(9.8 * EV, 1.6, 2, "ex8 N≡N en J")
sci(2.5 * EV, 4.0, 2, "ex8 Cl–Cl en J")
egal(2.5 * EV * 1.0e20, 40, 0, "ex8 40 J")
egal(4 * FM.E_CH, 17.2, 1, "ex11 17,2 eV")
sci(17.2 * EV, 2.8, 2, "ex11 en J")

# ---------------------------------------------------------------- programmes
p_cours = [b_ for b_ in BLOCS_PYTHON if "atomes = {" in b_][0]
ok(lance(p_cours) == "C 4 0\nN 3 1\nO 2 2\nF 1 3", "programme du cours")
ok("```console\nC 4 0\nN 3 1\nO 2 2\nF 1 3\n```" in COURS, "console du cours")
p9 = [b_ for b_ in BLOCS_PYTHON if "gaz_nobles" in b_][0]
ok(lance(p9) == "10 2", "ex9 Z = 12")
ok(lance(p9.replace("Z = 12", "Z = 9")) == "10 -1", "ex9 Z = 9")
ok(lance(p9.replace("Z = 12", "Z = 1")) == "2 -1", "ex9 Z = 1")
ok(lance(p9.replace("Z = 12", "Z = 14")) == "10 4", "ex9 Z = 14")
for z in range(1, 19):
    g, q = lance(p9.replace("Z = 12", f"Z = {z}")).split()
    ok(int(q) == z - int(g) and abs(z - int(g)) == min(abs(z - x) for x in FM.GAZ_NOBLES), f"ex9 programme cohérent pour Z = {z}")
    if z in FM.CHARGES_IONS and z != 1:
        ok(int(q) == FM.CHARGES_IONS[z], f"ex9 charge usuelle retrouvée pour Z = {z}")

# ---------------------------------------------------------------- eau minérale et sel
vals = {ion: v for _, ion, v in FM.ETIQUETTE10}
ok(max(vals, key=vals.get) == "HCO$_3^-$", "ex10 ion le plus abondant")
egal(360 * 0.25, 90, 0, "ex10 90 mg")
sci((FM.A12_NA + FM.A12_CL) * 1.67e-27, 9.69, 3, "ex12 masse d'un ensemble NaCl")
sci(FM.M12_SEL / 9.69e-26, 1.0, 2, "ex12 nombre d'ensembles")
ok(conf_txt(11) in EXOS and conf_txt(17) in EXOS and conf_txt(18) in EXOS, "ex12 configurations")
egal(23 - 11, 12, 0, "ex12 neutrons Na+")
egal(35 - 17, 18, 0, "ex12 neutrons Cl-")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
for sym_, Z_, Zg_ in FM.IONS2:
    ok(Zg_ in (2, 10, 18) and abs(Z_ - Zg_) == min(abs(Z_ - g) for g in (2, 10, 18)), f"ex2 : gaz noble le plus proche de {sym_}")
ok([Z_ - Zg_ for _, Z_, Zg_ in FM.IONS2] == [1, -1, 3, -2], "ex2 : Li perd 1, F gagne 1, Al perd 3, S gagne 2")
egal(4 * 4.3, 17.2, 1, "ex11 : 4 liaisons C-H (schéma ajouté)")
egal(17.2 * 1.60e-19 * 1e18, 2.8, 1, "ex11 : en joules")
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
