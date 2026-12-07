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


# ================================================================ contrôles propres à la notion 529
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig529", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- données des figures
ok(FM.ANNEAUX["47"][:3] == ("yellow!85!orange", "violet!80!black", "black"), "anneaux 47 Ω : jaune violet noir")
ok(FM.ANNEAUX["2k2"][:3] == ("red!80!black",) * 3, "anneaux 2,2 kΩ : rouge rouge rouge")
ok(FM.C_EFFET == (0.30, 0.18) and FM.R_C == 100 and FM.I3 == (0.25, 0.16), "figures cours et ex3")
ok(FM.R4 == 220 and FM.R6 == 47 and FM.U7 == 6.0 and (FM.U8, FM.I8, FM.R8_FIL, FM.R8_GROS) == (12.0, 4.0, 0.4, 0.1), "figures ex4 à ex8")
ok((FM.U5_G, FM.U5_D, FM.I5_MAX) == (9.0, 2.0, 0.020) and FM.R5_CHOIX == (100, 330, 470), "données ex5")
ok((FM.U10, FM.R10, FM.N10) == (12.0, 1.2, 8) and (FM.U11, FM.I11_0, FM.I11, FM.U11_C) == (12.0, 1.75, 1.5, 3.0), "ex10, ex11")
ok(FM.U12 == 5.0 and FM.LDR12 == (("nuit", 100.0), ("pénombre", 10.0), ("plein jour", 1.0)) and FM.SEUIL12 == 0.10, "ex12")

# ---------------------------------------------------------------- cours
for i_, u_ in FM.MESURES_C:
    ok(abs(u_ - FM.R_C * i_) <= 0.11, f"cours : mesure {i_} A proche de la droite")
egal(FM.R_C * 0.035, 3.5, 1, "cours : 3,5 V")
egal(2.2 * 1000, 2200, 0, "cours : 2 200 Ω")
egal(470 / 1000, 0.47, 2, "cours : 0,47 kΩ")
egal(4.4 / 220, 0.020, 3, "cours : 0,020 A")
egal(6.0 / 0.030, 200, 0, "cours : 200 Ω")
egal(220 * 20, 4400, 0, "cours : erreur 4 400 V")
egal(47 * 0.19, 8.9, 1, "cours : 8,9 V")
egal(5.0 / 1000 * 1000, 5, 0, "cours : 5 mA le jour")
egal(5.0 / 100000 * 1000, 0.05, 2, "cours : 0,05 mA la nuit")
for i_, u_, q_ in ((0.010, 1.0, 100), (0.020, 2.1, 105), (0.030, 2.9, 97), (0.040, 4.0, 100)):
    egal(u_ / i_, q_, 0, f"cours : tableau U/I pour {i_} A")
    ok((i_, u_) in FM.MESURES_C, f"cours : tableau = mesures de la figure ({i_} A)")
egal(230 / 26.5, 8.7, 1, "cours : radiateur 8,7 A")
egal(47 * 0.050, 2.4, 1, "cours : 2,4 V")
egal(100 * 0.050, 5.0, 1, "cours : 5,0 V")
egal(5.0 / 6000 * 1000, 0.83, 2, "cours : 0,83 mA")
egal(5.0 / 5300 * 1000, 0.94, 2, "cours : 0,94 mA")
egal(230 / 2000, 0.115, 3, "cours : 0,115 A")
egal(230 / 2000 * 1000, 115, 0, "cours : 115 mA")

# ---------------------------------------------------------------- ex1
egal(FM.R1_KOHM * 1000, 2200, 0, "ex1 : 2 200 Ω")
egal(22 * 10 ** 2, 2200, 0, "ex1 : code rouge rouge rouge")

# ---------------------------------------------------------------- ex2
egal(100 * 0.050, 5.0, 1, "ex2 : A 5,0 V")
egal(4.4 / 220, 0.020, 3, "ex2 : B 0,020 A")
egal(6.0 / 0.030, 200, 0, "ex2 : C 200 Ω")
egal(100 / 0.050, 2000, 0, "ex2 : erreur 2 000")
egal(220 / 4.4, 50, 0, "ex2 : erreur 50")
egal(6.0 / 30, 0.2, 1, "ex2 : erreur 0,2 Ω")
egal(220 * 0.020, 4.4, 1, "ex2 : 4,4 V")
ok("$U = 5{,}0$ V" in FM.FIGURES["ex2_cor"] and "$I = 0{,}020$ A" in FM.FIGURES["ex2_cor"] and "$R = 200$ Ω" in FM.FIGURES["ex2_cor"], "figure ex2_cor")

# ---------------------------------------------------------------- ex3
egal(FM.I3[0] - FM.I3[1], 0.09, 2, "ex3 : 0,09 A")
egal((FM.I3[0] - FM.I3[1]) / FM.I3[0] * 100, 36, 0, "ex3 : 36 %")

# ---------------------------------------------------------------- ex4
egal(45 / 1000, 0.045, 3, "ex4 : 0,045 A")
egal(10.0 / 0.045, 222, 0, "ex4 : 222 Ω")
for i_, u_ in FM.MESURES4:
    ok(abs(u_ / i_ - 220) < 10, f"ex4 : point {u_} V cohérent avec 220 Ω")
egal(220 * 0.030, 6.6, 1, "ex4 : 6,6 V")
egal(9.0 / 220, 0.041, 3, "ex4 : 0,041 A")
ok(37 < 9.0 / 220 * 1000 < 45, "ex4 : entre 37 et 45 mA")

# ---------------------------------------------------------------- ex5
egal(FM.U5_G - FM.U5_D, 7.0, 1, "ex5 : 7,0 V")
egal(7.0 / 0.020, 350, 0, "ex5 : 350 Ω")
egal(9.0 / 0.020, 450, 0, "ex5 : erreur 450 Ω")
egal(7.0 / 330 * 1000, 21, 0, "ex5 : 21 mA avec 330 Ω")
egal(7.0 / 470, 0.015, 3, "ex5 : 0,015 A")
egal(7.0 / 470 * 1000, 14.9, 1, "ex5 : 14,9 mA (figure)")
egal(7.0 / 100, 0.070, 3, "ex5 : 70 mA")
ok(7.0 / 100 / 0.020 > 3, "ex5 : plus de trois fois")

# ---------------------------------------------------------------- ex6
egal(47 * 0.19, 8.93, 2, "ex6 : 8,93 V")
egal(4.7 / 47, 0.10, 2, "ex6 : 0,10 A")
egal(94 * 0.19, 17.9, 1, "ex6 : 17,9 V")

# ---------------------------------------------------------------- ex7
ok([i for _, i in FM.MESURES7] == sorted([i for _, i in FM.MESURES7], reverse=True), "ex7 : I décroît")
egal(20 * 0.17, 3.4, 1, "ex7 : 3,4 V")
egal(FM.U7 - 3.4, 2.6, 1, "ex7 : 2,6 V")
egal(6.0 / 0.30, 20, 0, "ex7 : 20 Ω")
egal(2.6 / 0.17, 15, 0, "ex7 : 15 Ω")
for r_, i_ in FM.MESURES7:
    ok(FM.U7 - r_ * i_ > 0, f"ex7 : tension de lampe positive pour R = {r_}")

# ---------------------------------------------------------------- ex8
egal(FM.R8_FIL * FM.I8, 1.6, 1, "ex8 : 1,6 V")
egal(2 * FM.R8_FIL * FM.I8, 3.2, 1, "ex8 : 3,2 V")
egal(FM.U8 - 2 * FM.R8_FIL * FM.I8, 8.8, 1, "ex8 : 8,8 V")
ok(8.8 < 10.5, "ex8 : pompe mal alimentée")
egal(2 * FM.R8_GROS * FM.I8, 0.8, 1, "ex8 : 0,8 V")
egal(FM.U8 - 2 * FM.R8_GROS * FM.I8, 11.2, 1, "ex8 : 11,2 V")
ok(11.2 > 10.5, "ex8 : pompe bien alimentée")

# ---------------------------------------------------------------- ex9
egal(FM.ctn(37), 6.0, 1, "ex9 : 6,0 kΩ à 37 °C")
egal(FM.ctn(40), 5.3, 1, "ex9 : 5,3 kΩ à 40 °C")
egal(FM.ctn(18), 14, 0, "ex9 : environ 14 kΩ à 18 °C")
egal(FM.ctn(45), 4, 0, "ex9 : environ 4 kΩ à 45 °C")
egal(5.0 / 6000 * 1000, 0.83, 2, "ex9 : 0,83 mA")
ok(round(5.0 / 0.00094, -2) == 5300, "ex9 : 5 300 Ω")
t_ = min(range(300, 460), key=lambda k: abs(FM.ctn(k / 10) - 5.0 / 0.94))
egal(t_ / 10, 40, 0, "ex9 : environ 40 °C")

# ---------------------------------------------------------------- ex10
egal(FM.U10 / FM.R10, 10, 0, "ex10 : 10 A")
ok(FM.U10 / FM.R10 < 15, "ex10 : fusible tient")
egal(FM.N10 - 1, 7, 0, "ex10 : 7 fils")

# ---------------------------------------------------------------- ex11
egal(FM.U11_C / FM.I11, 2.0, 1, "ex11 : 2,0 Ω")
egal(FM.U11 - FM.U11_C, 9.0, 1, "ex11 : 9,0 V")
ok(FM.I11 < FM.I11_0, "ex11 : l'intensité diminue")
ok(bilan("2 Cu + O2 -> 2 CuO"), "ex11 : équation ajustée")
ok(not bilan("Cu + O2 -> CuO"), "ex11 : l'équation fausse n'est pas ajustée")

# ---------------------------------------------------------------- ex12
I12_ = {n: FM.U12 / r for n, r in FM.LDR12}
egal(I12_["plein jour"], 5.0, 1, "ex12 : 5,0 mA")
egal(I12_["nuit"], 0.05, 2, "ex12 : 0,05 mA")
egal(I12_["pénombre"], 0.50, 2, "ex12 : 0,50 mA")
ok(I12_["nuit"] < FM.SEUIL12 < I12_["pénombre"], "ex12 : allumé la nuit, éteint dans la pénombre")

# ---------------------------------------------------------------- équations et réponses absentes des énoncés
for e_ in [e for e in re_.findall(r"\\ce\{([^{}]*)\}", TOUT) if "->" in e and e != "Cu + O2 -> CuO"]:
    ok(bilan(e_), f"équation non ajustée : {e_}")
ok("470" not in FM.FIGURES["en5_del"] and "6{,}6" not in FM.FIGURES["en4_mesures"], "réponses absentes des énoncés ex4, ex5")
ok("0{,}16" not in FM.FIGURES["en3_ajout"] and "9{,}0" not in FM.FIGURES["en11_cosse"], "réponses absentes des énoncés ex3, ex11")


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
