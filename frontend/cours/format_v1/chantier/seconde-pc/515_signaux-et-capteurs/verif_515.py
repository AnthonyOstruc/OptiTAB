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


# ================================================================ contrôles propres à la notion 515
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
from math import log as log_

spec_ = importlib.util.spec_from_file_location("fig515", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def theta_(R25B, R):
    """Température (°C) d'une CTN de résistance R (inverse du modèle des figures)."""
    R25, B = R25B
    return 1 / (1 / 298.15 + log_(R / R25) / B) - 273.15


def e_ldr_(R):
    return 10 * (R / 40.0) ** (-1 / 0.7)


# ---------------------------------------------------------------- conventions des schémas (physique)
cm = FM.FIGURES["c_mesure"]
ok("\\draw[courant] (0.400,1.400) -- (0.800,1.400);" in cm, "cours : courant vers la droite en sortant du + (en haut)")
ok("\\draw[tens] (2.720,-0.450) -- (2.720,0.450);" in cm, "cours : UR vers le haut, opposée au courant (descendant dans R)")
ok("\\draw[tens] (0.500,-0.450) -- (0.500,0.450);" in cm, "cours : UG vers le +, même sens que le courant dans G")
for nom in ("c_mesure", "en1_circuit", "ex1_cor", "en5_circuit", "en12_montage", "c_lois", "en4_circuit", "en2_circuit", "en11_circuit"):
    t = FM.FIGURES[nom]
    ok("\\node[legR,inner sep=0pt]" in t and "{$+$}" in t, f"{nom} : borne + du générateur marquée")
m4 = FM.FIGURES["ex4_cor"]
ok("\\draw[tens] (2.050,1.850) -- (1.150,1.850);" in m4, "ex4 : UR vers la gauche, courant vers la droite (convention récepteur)")
ok("\\draw[tens] (3.650,-0.450) -- (3.650,0.450);" in m4, "ex4 : UL vers le haut, courant descendant")
c2 = FM.FIGURES["ex1_cor2"]
for fl in ("(0.400,1.400) -- (0.800,1.400)", "(3.200,1.320) -- (3.200,0.920)", "(2.600,-1.400) -- (2.200,-1.400)", "(0.000,0.550) -- (0.000,0.950)"):
    ok(f"\\draw[courant] {fl};" in c2, f"ex1 : sens du courant {fl}")
l11 = FM.FIGURES["ex11_cor"]
ok("\\draw[courant] (0.950,-1.500) -- (0.550,-1.500);" in l11, "ex11 : courant de retour vers la borne -")
ok("\\draw[tens] (2.950,1.950) -- (2.050,1.950);" in l11, "ex11 : U1 opposée au courant dans R1")

# ---------------------------------------------------------------- énoncés sans réponse
ok("{A}" not in FM.FIGURES["en1_circuit"] and "{V}" not in FM.FIGURES["en1_circuit"], "en1 : appareils non nommés")
ok("0{,}25" not in FM.FIGURES["en2_circuit"] and "?" in FM.FIGURES["en2_circuit"], "en2 : I2 inconnue")
ok("?" in FM.FIGURES["en3_chaine"] and "thermistance" not in FM.FIGURES["en3_chaine"], "en3 : chaîne à compléter")
ok("5{,}4" not in FM.FIGURES["en4_circuit"] and "?" in FM.FIGURES["en4_circuit"], "en4 : UL inconnue")
for nom in ("en6_points", "en8_points", "en9_nuage", "en10_courbe"):
    ok("[courbe]" not in FM.FIGURES[nom] and "[lecture]" not in FM.FIGURES[nom], f"{nom} : points seuls")
ok("[lecture]" not in FM.FIGURES["en7_courbes"], "en7 : pas de point de fonctionnement")
ok("5{,}0" not in FM.FIGURES["en11_circuit"] and "7{,}0" not in FM.FIGURES["en11_circuit"], "en11 : tensions inconnues")
ok("[lecture]" not in FM.FIGURES["en12_courbe"], "en12 : pas de lecture")

# ---------------------------------------------------------------- cours
egal(125 / 1000, 0.125, 3, "cours : 125 mA")
egal(0.06 * 1000, 60, 0, "cours : 0,06 A")
egal(0.30 - 0.12, 0.18, 2, "cours : loi des nœuds")
egal(6.0 - 2.5, 3.5, 1, "cours : loi des mailles")
egal(FM.R_C * 0.005, 1.1, 1, "cours : triangle (bas)")
egal(FM.R_C * 0.025, 5.5, 1, "cours : triangle (haut)")
egal(4.4 / 0.020, 220, 0, "cours : R lue")
egal(220 * 0.025, 5.5, 1, "cours : U à 25 mA")
egal(220 * 25, 5500, 0, "cours : erreur d'unité")
egal(FM.lampe_c(0.10) / 0.10, 9.5, 1, "cours : lampe à 0,10 A")
egal(FM.lampe_c(0.30) / 0.30, 21.5, 1, "cours : lampe à 0,30 A")
egal(FM.P_C[0], 0.24, 2, "cours : point de fonctionnement I")
egal(FM.P_C[1], 4.0, 1, "cours : point de fonctionnement U")
egal(FM.E_PILE_C, 4.5, 1, "cours : pile à vide")
pc = [b for b in BLOCS_PYTHON if "U = [2.3, 4.4, 6.5, 8.8]" in b][0]
ok(lance(pc) == "0.01 230\n0.02 220\n0.03 217\n0.04 220\nR = 222", "programme du cours")
ok("```console\n0.01 230\n0.02 220\n0.03 217\n0.04 220\nR = 222\n```" in COURS, "console du cours")
for t, v in ((0, 33.6), (10, 20.2), (50, 3.6), (60, 2.5)):
    egal(FM.ctn(*FM.CTN_C, t), v, 1, f"cours : CTN à {t} °C")
egal(FM.ctn(*FM.CTN_C, 40), 5.3, 1, "cours : 5,3 kΩ à 40 °C")
egal(theta_(FM.CTN_C, 5.3), 40, 0, "cours : lecture 40 °C")

# ---------------------------------------------------------------- exercices 1 à 4
egal(0.18 * 1000, 180, 0, "ex1 mA")
egal(0.45 - 0.20, 0.25, 2, "ex2 I2")
egal(0.20 + 0.25, 0.45, 2, "ex2 nœud M")
egal(9.0 - 3.6, 5.4, 1, "ex4 UL")
egal(3.6 + 5.4, 9.0, 1, "ex4 série")
egal(9.0 + 3.6, 12.6, 1, "ex4 erreur")
egal(9.0 - 4.2, 4.8, 1, "ex4 avec L'")

# ---------------------------------------------------------------- exercices 5 à 8
egal(470 * 0.012, 5.64, 2, "ex5 U")
egal(470 * 12, 5640, 0, "ex5 erreur")
egal(9.0 / 470, 0.0191, 4, "ex5 I")
egal(9.0 / 470 * 1000, 19, 0, "ex5 I en mA")
egal(3.3 / 0.0070, 471, 0, "ex5 R mesurée")
ok(abs(470 * 0.0070 - 3.3) < 0.02, "ex5 point du schéma sur la droite")
for i, u in zip(FM.I6, FM.U6):
    ok(abs(u - 0.15 * i) <= 0.03, f"ex6 point ({i} mA) proche de la droite R = 150")
egal(0.74 / 0.005, 148, 0, "ex6 rapport 1")
egal(1.52 / 0.010, 152, 0, "ex6 rapport 2")
egal(3.74 / 0.025, 150, 0, "ex6 rapport 3")
egal(3.0 / 0.020, 150, 0, "ex6 R")
egal(3.0 / 20, 0.15, 2, "ex6 erreur")
egal(150 * 0.040, 6.0, 1, "ex6 40 mA")
egal(2 * 3.01, 6.02, 2, "ex6 double")
egal(4.5 / 150, 0.030, 3, "ex6 4,5 V")
egal(4.5 * 150, 675, 0, "ex6 erreur 2")
egal(FM.lampe_7(0.10), 0.70, 2, "ex7 lampe 0,10 A")
egal(FM.lampe_7(0.30), 4.5, 1, "ex7 lampe 0,30 A")
egal(0.70 / 0.10, 7.0, 1, "ex7 rapport 1")
egal(4.5 / 0.30, 15, 0, "ex7 rapport 2")
egal(FM.E_PILE_7, 6.0, 1, "ex7 pile à vide")
egal(FM.P_7[0], 0.31, 2, "ex7 P : I")
egal(FM.P_7[1], 4.8, 1, "ex7 P : U")
egal(4.8 / 0.31, 15, 0, "ex7 rapport en P")
for t_, rr_ in zip(FM.THETA_C, FM.R8_TABLE):
    egal(FM.ctn(*FM.CTN8, t_), rr_, 1, f"ex8 tableau à {t_} °C")
for (a, b), d in zip(zip(FM.R8_TABLE, FM.R8_TABLE[1:]), (5.0, 3.1, 1.8, 1.2, 0.8, 0.5)):
    egal(a - b, d, 1, f"ex8 écart {a} - {b}")
egal(theta_(FM.CTN8, 4.7), 25, 0, "ex8 aquarium")
egal(20 + 10 * (5.7 - 4.7) / (5.7 - 3.9), 26, 0, "ex8 erreur d'interpolation linéaire")
egal(2.35 / 0.00050, 4700, 0, "ex8 R par U/I")
egal(2.35 / 0.50, 4.7, 1, "ex8 erreur")

# ---------------------------------------------------------------- exercices 9 à 12
p9 = [b for b in BLOCS_PYTHON if "U = [3.4, 6.7, 10.3, 13.6]" in b][0]
ok(lance(p9) == "68\n17.0", "ex9 sortie")
ok(FM.I9 == [0.05, 0.10, 0.15, 0.20] and FM.U9 == [3.4, 6.7, 10.3, 13.6], "ex9 schéma = programme")
rs_ = [u / i for i, u in zip(FM.I9, FM.U9)]
for r_, v in zip(rs_, (68, 67, 68.7, 68)):
    egal(r_, v, 1 if v == 68.7 else 0, f"ex9 rapport {v}")
egal(sum(rs_) / 4, 67.9, 1, "ex9 moyenne")
egal(67.9 * 0.25, 17.0, 1, "ex9 prévision")
for e_, rr_ in zip(FM.E10, FM.R10_TABLE):
    egal(FM.ldr(e_), rr_, 1, f"ex10 point {e_} lux")
egal(FM.ldr(20), 25, 0, "ex10 seuil")
egal(e_ldr_(31.0), 14, 0, "ex10 éclairement pour 31 kΩ")
p10 = [b for b in BLOCS_PYTHON if "R = 31.0" in b][0]
ok(lance(p10) == "lampe allumée", "ex10 programme")
egal(20 * 0.25, 5.0, 1, "ex11 U1")
egal(12.0 - 5.0, 7.0, 1, "ex11 UL")
egal(7.0 / 50, 0.14, 2, "ex11 I2")
egal(0.25 - 0.14, 0.11, 2, "ex11 IL")
egal(12.0 / 70, 0.17, 2, "ex11 sans lampe I")
egal(20 * 12.0 / 70, 3.4, 1, "ex11 sans lampe U1")
egal(50 * 12.0 / 70, 8.6, 1, "ex11 sans lampe U2")
egal(3.4 + 8.6, 12.0, 1, "ex11 vérification")
egal(2.4 / 0.00060, 4000, 0, "ex12 R")
egal(2.4 / 0.60, 4.0, 1, "ex12 erreur")
egal(theta_(FM.CTN12, 4.0), 12, 0, "ex12 température")
egal(FM.ctn(*FM.CTN12, 10), 4.4, 1, "ex12 point 10 °C")
egal(FM.ctn(*FM.CTN12, 15), 3.5, 1, "ex12 point 15 °C")
egal(FM.ctn(*FM.CTN12, 0), 7.3, 1, "ex12 courbe à 0 °C")
egal(FM.ctn(*FM.CTN12, 40), 1.2, 1, "ex12 courbe à 40 °C")
egal(1.1 / 0.00050, 2200, 0, "ex12 R plus tard")
egal(theta_(FM.CTN12, 2.2), 25, 0, "ex12 25 °C")
ok(theta_(FM.CTN12, 4.0) < 15 < theta_(FM.CTN12, 2.2), "ex12 décisions du chauffage")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
p1_ = [b for b in BLOCS_PYTHON if "U = [2.3, 4.4, 6.5, 8.8]" in b][0]
p2_ = [b for b in BLOCS_PYTHON if "plt.plot(I, U, \"o\")" in b][0]
stub_ = "class plt:\n    plot = xlabel = ylabel = show = staticmethod(lambda *a, **k: None)\n"
ok(lance(p1_ + p2_.replace("import matplotlib.pyplot as plt", stub_)).endswith("R = 222"), "cours : le tracé du nuage s'exécute (tracé simulé)")
egal(FM.M_NUAGE, 222, 0, "cours : modèle U = 222 × I (schéma ajouté)")
ok(FM.I_NUAGE == [0.010, 0.020, 0.030, 0.040] and FM.U_NUAGE == [2.3, 4.4, 6.5, 8.8], "cours : figure = mesures du programme")

# ---------------------------------------------------------------- reprise du 27/11 (audit)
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
