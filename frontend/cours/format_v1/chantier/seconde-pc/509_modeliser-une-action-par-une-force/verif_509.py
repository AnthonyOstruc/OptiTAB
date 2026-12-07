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


# ================================================================ contrôles propres à la notion 509
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
import re as re_
from math import sqrt as sqrt_

spec_ = importlib.util.spec_from_file_location("fig509", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
RE_F = r"\\draw\[(fP|fR|fT|fG|fA)\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)"


def forces(nom):
    """(style, origine, extrémité, longueur) de chaque flèche de force d’une figure."""
    res = []
    for st, a, b, c, d in re_.findall(RE_F, FM.FIGURES[nom]):
        a, b, c, d = map(float, (a, b, c, d))
        res.append((st, (a, b), (c, d), sqrt_((c - a) ** 2 + (d - b) ** 2)))
    return res


def longueurs(nom):
    return sorted(f[3] for f in forces(nom))


def proche(mesures, attendues):
    attendues = sorted(attendues)
    return len(mesures) == len(attendues) and all(abs(a - b) < 0.006 for a, b in zip(mesures, attendues))


g_ = FM.G_T
# ---------------------------------------------------------------- aucune force dans les schémas d’énoncé
for nom in FM.FIGURES:
    if nom.startswith("en"):
        ok(forces(nom) == [], f"{nom} : aucune force dans l'énoncé")

# ---------------------------------------------------------------- cours
ok(proche(longueurs("c_caract"), [3.0]), "cours : corde 150 N -> 3,0 cm")
egal(FM.F_CAISSE / FM.ECH_CAISSE, 3.0, 1, "cours 150 / 50")
Lb, Ll = FM.M_LIVRE * g_ / FM.ECH_C, FM.M_LAMPE * g_ / FM.ECH_C
egal(FM.M_LIVRE * g_, 11.8, 1, "cours poids du livre")
egal(FM.M_LAMPE * g_, 7.8, 1, "cours poids de la lampe")
ok(proche(longueurs("c_forces"), sorted([round(Lb, 2)] * 2 + [round(Ll, 2)] * 2)), f"cours : flèches {longueurs('c_forces')}")
egal(FM.Y_G_LAMPE, 1.185, 3, "cours : centre de gravité du trapèze")
for st, o, e, L in forces("c_forces"):
    if st == "fP":
        ok(e[1] < o[1] and abs(e[0] - o[0]) < 1e-6, "cours : poids vertical vers le bas")
        ok((abs(o[0] - 1.0) < 1e-6 and abs(o[1] - 0.25) < 1e-6) or abs(o[1] - FM.Y_G_LAMPE) < 1e-3, "cours : poids appliqué en G")
    if st == "fR":
        ok(abs(o[1]) < 1e-6 and abs(o[0] - 1.0) < 1e-6 and e[1] > 0, "cours : R au centre de la surface de contact, vers le haut")
    if st == "fT":
        ok(abs(o[1] - 1.6) < 1e-6 and e[1] > o[1], "cours : T au point d'attache, vers le haut")
sci(FM.F_TS, 3.5, 2, "cours Soleil-Terre")
sci(1.99e30 * 5.97e24, 1.19, 3, "cours produit des masses")
sci(1.99e30 * 5.97e24 / (1.50e11) ** 2, 5.28, 3, "cours masses / d²")
ok(proche(longueurs("c_reciproques"), [round(FM.F_TS / FM.ECH_TS, 2)] * 2), "cours : deux forces réciproques de même longueur")
sci(6.67e-11 * 70 * 70 / 1 ** 2, 3, 1, "cours deux personnes")
egal(8.0 * g_, 78, 0, "cours cartable")
egal(78 / 20, 3.9, 1, "cours cartable flèche")
egal(2.0 * g_, 19.6, 1, "cours melon")
egal(2.0 * 1.6, 3.2, 1, "cours melon Lune")
pc = [b for b in BLOCS_PYTHON if '"Mars": 3.7' in b][0]
ok(lance(pc) == "Terre 19.6\nLune 3.2\nMars 7.4", "programme du cours")
ok("```console\nTerre 19.6\nLune 3.2\nMars 7.4\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercices 2 à 4
egal(FM.M_LAMPE2 * g_, 14.7, 1, "ex2 poids")
ok(proche(longueurs("ex2_cor"), [round(FM.M_LAMPE2 * g_ / FM.ECH2, 2)] * 2) and abs(FM.M_LAMPE2 * g_ / FM.ECH2 - 0.98) < 0.005, "ex2 flèches 0,98 cm")
egal(FM.Y_G_LAMPE2, 1.233, 3, "ex2 centre de gravité du triangle")
ok(proche(longueurs("ex3_cor"), [3.0]) and FM.F3 / FM.ECH3 == 3.0, "ex3 flèche 3,0 cm")
egal(FM.M_ASTRO * g_, 1176, 0, "ex4 Terre")
egal(FM.M_ASTRO * FM.G_LUNE, 192, 0, "ex4 Lune")
egal(1176 / 192, 6.1, 1, "ex4 rapport")
ok(proche(longueurs("ex4_cor"), [round(192 / FM.ECH4, 2), round(1176 / FM.ECH4, 2)]), f"ex4 flèches {longueurs('ex4_cor')}")
egal(1176 - 192, 984, 0, "ex4 erreur fréquente")

# ---------------------------------------------------------------- exercice 5
sci(5.97e24 * 7.35e22, 4.39, 3, "ex5 produit")
sci((3.84e8) ** 2, 1.47, 3, "ex5 d²")
sci(5.97e24 * 7.35e22 / (3.84e8) ** 2, 2.98, 3, "ex5 quotient")
sci(FM.F_TL, 1.98, 3, "ex5 force")
sci(FM.F_TL / 4, 5.0, 2, "ex5 distance doublée")
ok(proche(longueurs("ex5_cor"), [round(FM.F_TL / FM.ECH_TL, 2)] * 2), "ex5 flèches")

# ---------------------------------------------------------------- exercice 6
sci(6.67e-11 * 5.97e24, 3.98, 3, "ex6 GM")
sci((6.38e6) ** 2, 4.07, 3, "ex6 R²")
egal(FM.F6, 685, 0, "ex6 force")
egal(70 * g_, 686, 0, "ex6 poids")
ok(abs(686 - FM.F6) / 686 < 0.002, "ex6 écart inférieur à 0,2 %")
egal(6.67e-11 * 5.97e24 / (6.38e6) ** 2, 9.78, 2, "ex6 g")
gE = 6.67e-11 * 5.97e24 / (6.38e6 + 8850) ** 2
egal(gE, 9.76, 2, "ex6 g Everest")
egal(70 * gE, 683, 0, "ex6 poids Everest")
ok(0.002 < 1 - gE / 9.7827 < 0.004, "ex6 environ 0,3 %")
ok(proche(longueurs("ex6_cor"), [round(FM.F6 / FM.ECH6, 2)]), "ex6 flèche 1,71 cm")

# ---------------------------------------------------------------- exercice 7
ok(proche(longueurs("ex7_cor"), [0.75, 0.75]), "ex7 flèches")
f7 = forces("ex7_cor")
ok(all(abs(f[1][0] - FM.C7[0]) < 1e-6 and abs(f[1][1] - FM.C7[1]) < 1e-6 for f in f7), "ex7 : les deux forces partent du point de contact")
ok(sorted(f[2][0] - f[1][0] > 0 for f in f7) == [False, True], "ex7 : sens opposés")

# ---------------------------------------------------------------- exercice 8 : statique sur la pente
egal(FM.M8 * g_, 49, 0, "ex8 poids")
egal(49 / 40, 1.23, 2, "ex8 longueur")
G8, H8, s_h = FM.point_appui8()
ok(0 < s_h < FM.COTE8[0], "ex8 : H est bien sur la face d'appui")
for st, o, e, L in forces("ex8_cor"):
    ok(abs(e[0] - o[0]) < 1e-6, "ex8 : forces verticales")
    if st == "fP":
        ok(abs(o[0] - G8[0]) < 2e-3 and abs(o[1] - G8[1]) < 2e-3 and e[1] < o[1], "ex8 : P en G vers le bas")
    else:
        ok(abs(o[0] - H8[0]) < 2e-3 and abs(o[1] - H8[1]) < 2e-3 and e[1] > o[1], "ex8 : R depuis H, sous G, vers le haut")
ok(abs(H8[0] - G8[0]) < 1e-9, "ex8 : H à la verticale de G")
ok(proche(longueurs("ex8_cor"), [1.225, 1.225]), f"ex8 flèches {longueurs('ex8_cor')}")
ok("interC" in FM.FIGURES["ex8_cor2"] and "interD" in FM.FIGURES["ex8_cor2"], "ex8 diagramme")

# ---------------------------------------------------------------- exercice 9 (Python)
p9 = [b for b in BLOCS_PYTHON if "36000e3" in b][0]
ok(lance(p9) == "0.0 9783\n400.0 8662\n36000.0 222", "ex9 sortie")
ok("```console\n0.0 9783\n400.0 8662\n36000.0 222\n```" in EXOS, "ex9 console")
ok([round(f) for f in FM.F9] == [9783, 8662, 222], "ex9 figure = programme")
egal((9783 - 8662) / 9783, 0.115, 3, "ex9 diminution")
egal(9783 / 222, 44, 0, "ex9 rapport")
egal((42.38 / 6.38) ** 2, 44, 0, "ex9 rapport des distances")

# ---------------------------------------------------------------- exercice 10
egal(FM.M10 * g_, 5.9, 1, "ex10 poids")
ok(proche(longueurs("ex10_cor"), [round(FM.M10 * g_ / FM.ECH10, 2)] * 3), "ex10 flèches")
ok("interC" in FM.FIGURES["ex10_cor2"], "ex10 diagramme")

# ---------------------------------------------------------------- exercice 11
egal((6.38e6 + 400e3) / 1e6, 6.78, 2, "ex11 distance")
sci((6.78e6) ** 2, 4.60, 3, "ex11 d²")
sci(FM.F_ISS, 3.6, 2, "ex11 force")
sci(4.2e5 * g_, 4.1, 2, "ex11 poids au sol")
egal(FM.F_ISS / (4.2e5 * g_), 0.88, 2, "ex11 rapport")
ok(proche(longueurs("ex11_cor"), [round(FM.F_ISS / FM.ECH11, 2)] * 2) and abs(FM.F_ISS / FM.ECH11 - 0.91) < 0.005, "ex11 flèches 0,91 cm")

# ---------------------------------------------------------------- exercice 12
sci(6.67e-11 * 6.42e23, 4.28, 3, "ex12 GM")
sci((3.39e6) ** 2, 1.15, 3, "ex12 R²")
egal(FM.G_MARS, 3.73, 2, "ex12 g Mars")
sci(FM.P_MARS, 3.82, 3, "ex12 poids Mars")
sci(1025 * g_, 1.00, 3, "ex12 poids Terre")
egal(1025 * g_ / FM.P_MARS, 2.6, 1, "ex12 rapport")
ok(proche(longueurs("ex12_cor"), [round(FM.P_MARS / FM.ECH12, 2)] * 3), "ex12 trois flèches de même longueur")
egal(FM.P_MARS / FM.ECH12, 0.76, 2, "ex12 0,76 cm")
ok("interC" in FM.FIGURES["ex12_cor2"] and "interD" in FM.FIGURES["ex12_cor2"], "ex12 diagramme à deux actions")
ok(True, "fin")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
egal(FM.F_NAGEUR / FM.ECH_NAGEUR, 2.0, 1, "cours : flèches de 2 cm pour 400 N (schéma ajouté)")
t_ = FM.FIGURES["c_nageur"]
ok("\\draw[fA] (0,0) -- (-2.00,0);" in t_ and "\\draw[fR] (0,0) -- (2.00,0);" in t_, "cours : deux forces opposées depuis le point de contact")
egal(FM.M_CARTABLE * FM.G_T, 78, 0, "cours : poids du cartable")
egal(FM.M_CARTABLE * FM.G_T / FM.ECH_CARTABLE, 3.9, 1, "cours : 3,9 cm")
ok("(0.000,-3.920)" in FM.FIGURES["c_cartable"], "cours : flèche du poids depuis G, vers le bas")
egal(FM.M_LAMPE2 * FM.G_T / FM.ECH2, 0.98, 2, "ex2 : 0,98 cm (schéma ajouté)")
egal((6.38e6 + 4.0e5) / 1e6, 6.78, 2, "ex11 : distance au centre")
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
