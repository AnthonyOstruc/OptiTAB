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


# ================================================================ contrôles propres à la notion 512
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig512", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- énoncés sans réponse
ok("[rayon]" not in FM.FIGURES["en1_ombre"], "en1 : pas de rayons limites dans l'énoncé")
ok("violet!12" not in FM.FIGURES["en2_rayonnements"] and "UV" not in FM.FIGURES["en2_rayonnements"], "en2 : domaines absents")
ok("lumière blanche" not in FM.FIGURES["en3_lumieres"] and "monochromatique" not in FM.FIGURES["en3_lumieres"], "en3 : pas de conclusion")
ok("500 s" not in FM.FIGURES["en4_soleil"] and "1{,}28" not in FM.FIGURES["en4_soleil"], "en4 : durées absentes")
ok("Rigel" not in FM.FIGURES["en5_etoiles"] and "K" not in FM.FIGURES["en5_etoiles"].split("tikzpicture")[1].replace("Stealth", ""), "en5 : températures absentes")
ok("mêmes raies" not in FM.FIGURES["en6_spectres"], "en6 : identification absente")
ok("10^{16}" not in FM.FIGURES["en7_proxima"], "en7 : distance en m absente")
ok("[rayon]" not in FM.FIGURES["en8_chambre"] and "image" not in FM.FIGURES["en8_chambre"], "en8 : image absente")
ok("strontium" not in FM.FIGURES["en10_feux"], "en10 : éléments absents")
ok("aller" not in FM.FIGURES["en11_laser"], "en11 : trajet absent")
ok("oxygène" not in FM.FIGURES["en12_orion"], "en12 : identification absente")

# ---------------------------------------------------------------- couleurs des spectres
ok(FM.rgb(650)[0] > 200 and FM.rgb(650)[2] == 0, "650 nm rouge")
ok(FM.rgb(532)[1] > 200 and FM.rgb(532)[0] < FM.rgb(532)[1], "532 nm vert")
ok(FM.rgb(450)[2] > 200 and FM.rgb(450)[0] == 0, "450 nm bleu")
ok(FM.rgb(589)[0] > 200 and FM.rgb(589)[1] > 150 and FM.rgb(589)[2] == 0, "589 nm jaune-orangé")
ok(FM.rgb(546)[1] > 200, "546 nm vert")
ok(abs(FM.xl(800) - FM.xl(400) - 400 * FM.K_NM) < 1e-12, "axe des nm proportionnel")

# ---------------------------------------------------------------- corps chauds (maximum des profils)
def lmax_(T):
    return max(range(150, 3000), key=lambda l: FM.planck(l, T))


ok(230 <= lmax_(12000) <= 250, f"maximum de Rigel vers 240 nm ({lmax_(12000)})")
ok(490 <= lmax_(5800) <= 510, f"maximum du Soleil vers 500 nm ({lmax_(5800)})")
ok(820 <= lmax_(3500) <= 840, f"maximum de Bételgeuse vers 830 nm ({lmax_(3500)})")
ok(lmax_(3000) > lmax_(4500) > lmax_(6000), "cours : maximum vers le bleu quand T augmente")
ok(max(range(1000, 20000, 10), key=lambda l: FM.planck(l, 310)) // 1000 == 9, "corps humain vers 9 000 nm")

# ---------------------------------------------------------------- cours
egal(4.0 * 100 / 25, 16, 0, "cours ombre")
sci(8.6 * 9.46e15, 8.1, 2, "cours Sirius")
sci(656e-9, 6.56, 3, "cours conversion 656 nm")
sci(3.6e7 / 3.00e8, 1.2, 2, "cours satellite")
sci(FM.AL_M, 9.47, 3, "année-lumière avec c = 3,00e8")
sci(299792458 * FM.AN_S, 9.46, 3, "année-lumière avec c exacte")
pc = [b for b in BLOCS_PYTHON if "Neptune" in b][0]
ok(lance(pc) == "satellite 0.12\nMars 186.67\nNeptune 15000.0", "programme du cours")
ok("```console\nsatellite 0.12\nMars 186.67\nNeptune 15000.0\n```" in COURS, "console du cours")
ok(4.5e12 / 3e8 / 3600 > 4, "Neptune : plus de 4 h")
ok(FM.RAIES_H == [410, 434, 486, 656] and FM.RAIES_NA == [589], "raies H et Na")

# ---------------------------------------------------------------- exercice 1
egal(FM.D1_OMBRE, 40, 0, "ex1 ombre")
egal(10 * 120 / 20, 60, 0, "ex1 disque rapproché")
egal(120 / 30, 4, 0, "ex1 rapport")
egal(120 - 30, 90, 0, "ex1 distance disque-écran")
# ombre/pénombre de la source étendue (source ±0,2 ; objet ±0,25 ; k = 4)
_, (ob, oh, pb, ph) = FM.ombre(0, 0, 1.5, 0.5, 6.0, etendue=True)
ok(abs(ob + 0.4) < 1e-9 and abs(oh - 0.4) < 1e-9 and abs(pb + 1.6) < 1e-9 and abs(ph - 1.6) < 1e-9, f"ex1 ombre ±0,4 et pénombre ±1,6 ({ob}, {oh}, {pb}, {ph})")

# ---------------------------------------------------------------- exercices 2 à 4
ok([l for n, l in FM.RAD2] == [365, 450, 532, 650, 940], "ex2 radiations")
sci(532e-9, 5.32, 3, "ex2 conversion")
sci(650e-9, 6.50, 3, "ex3 conversion")
ok(FM.SPECTRES3[1][2] == (615, 645) and FM.SPECTRES3[2][2] == 650, "ex3 lectures = figure")
egal(FM.D_ST / FM.C_LUM, 500, 0, "ex4 Soleil")
egal(500 // 60, 8, 0, "ex4 minutes") ; egal(500 % 60, 20, 0, "ex4 secondes")
egal(FM.D_TL / FM.C_LUM, 1.28, 2, "ex4 Lune")
egal(500 + 1.28, 501, 0, "ex4 trajet total")

# ---------------------------------------------------------------- exercices 5 à 7
ok([T for n, T, e, c in FM.ETOILES5] == [12000, 3500, 5800], "ex5 profils A, B, C")
ok(FM.INCONNU6 == FM.RAIES_HG == [405, 436, 546, 577, 579], "ex6 lampe = mercure")
ok(656 not in FM.INCONNU6 and 486 not in FM.INCONNU6, "ex6 pas d'hydrogène")
ok(588 in FM.RAIES_HE, "ex6 raie jaune de l'hélium citée")
egal(365.25 * 24 * 3600 / 1e7, 3.156, 3, "ex7 secondes par an")
sci(4.2 * 9.46e15, 3.97, 3, "ex7 Proxima")
sci(4.0e16 / 1.7e4, 2.353, 4, "ex7 durée de la sonde")
sci(4.0e16 / 1.7e4 / 3.156e7, 7.5, 2, "ex7 en années")
sci(2.353e12 / 3.156e7, 7.5, 2, "ex7 en années depuis la valeur écrite")

# ---------------------------------------------------------------- exercice 8
egal(FM.H8_IMG, 6.0, 1, "ex8 image")
egal(12 * 15 / 20, 9.0, 1, "ex8 bougie rapprochée")
egal(6.0 * 0.15 / 30, 0.030, 3, "ex8 arbre")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if "def domaine" in b][0]
ok(lance(p9) == "365 UV\n589 visible\n940 IR", "ex9 sortie")
ok(lance(p9.replace("[365, 589, 940]", "[400, 800, 656]")) == "400 visible\n800 visible\n656 visible", "ex9 bornes et 656 nm")
ok(lance("print(589 * 1e-9)") == "5.89e-07", "ex9 conversion affichée")
ok(lance("print(10e-9)") == "1e-08", "ex9 erreur 10e-9")

# ---------------------------------------------------------------- exercice 10
ok([l for n, l in FM.FEUX10] == [650, 524, 589], "ex10 feux")
sci(450e-9, 4.50, 3, "ex10 cuivre")

# ---------------------------------------------------------------- exercice 11
sci(FM.C_LUM * FM.DT11, 7.68, 3, "ex11 aller-retour")
sci(FM.D11, 3.84, 3, "ex11 distance")
sci(3.00e8 * 1.0e-10 / 2, 1.5, 2, "ex11 précision")
egal(2.25e11 / 3.00e8, 750, 0, "ex11 Mars")
egal(750 // 60, 12, 0, "ex11 minutes"); egal(750 % 60, 30, 0, "ex11 secondes")

# ---------------------------------------------------------------- exercice 12
ok(all(l in FM.RAIES12 for l in FM.RAIES_H) and [l for l in FM.RAIES12 if l not in FM.RAIES_H] == [501], "ex12 raies")
sci(1344 * 9.46e15, 1.27, 3, "ex12 distance")
egal(1.344 * 9.46, 12.7, 1, "ex12 facteur intermédiaire")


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
