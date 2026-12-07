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


# ================================================================ contrôles propres à la notion 501
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig501", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

MN, ME, E = 1.67e-27, 9.11e-31, 1.60e-19


def conf_txt(Z):
    """Configuration telle qu'elle est écrite dans les textes : $1s^2\\,2s^2\\,2p^4$."""
    return "\\,".join(f"{nom}^{n}" for nom, n in FM.configuration(Z))


# ---------------------------------------------------------------- outils des figures
ok(FM.configuration(18) == [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6)], "configuration de l'argon")
for Z in range(1, 19):
    ok(sum(n for _, n in FM.configuration(Z)) == Z, f"somme des électrons = Z pour Z = {Z}")
    p, j = FM.position(Z)
    col = int(FM.COLONNES[j])
    v = FM.valence(Z)
    nmax = max(int(nom[0]) for nom, _ in FM.configuration(Z))
    ok(p == nmax, f"période = couche externe pour Z = {Z}")
    if Z == 2:
        ok(col == 18 and v == 2, "hélium en colonne 18 avec 2 électrons de valence")
    elif col <= 2:
        ok(v == col, f"colonne {col} : {v} électrons de valence (Z = {Z})")
    else:
        ok(v == col - 10, f"colonne {col} : {v} électrons de valence (Z = {Z})")
ok([FM.SYMBOLES[z] for z in (1, 6, 7, 8, 11, 12, 13, 14, 17, 18)] == ["H", "C", "N", "O", "Na", "Mg", "Al", "Si", "Cl", "Ar"], "symboles")
for zs, nom in ((FM.FAMILLES["alcalins"][0], "alcalins"), (FM.FAMILLES["halogènes"][0], "halogènes"), (FM.FAMILLES["gaz nobles"][0], "gaz nobles")):
    ok(len({FM.position(z)[1] for z in zs}) == 1, f"{nom} : une seule colonne")
ok(1 not in FM.FAMILLES["alcalins"][0], "H n'est pas coloré comme un alcalin")

# noyaux dessinés : le nombre de sphères de chaque couleur est le bon
for Z, N in ((6, 6), (FM.Z1, FM.N1)) + tuple((z, n) for _, z, n in FM.NOYAUX3):
    ok(FM.compte_noyau(Z, N) == (Z, N), f"noyau dessiné {Z} p / {N} n")
ok((FM.Z1, FM.N1) == (3, 4), "ex1 : lithium 7")
ok(FM.NOYAUX3 == [("A", 6, 6), ("B", 7, 7), ("C", 6, 8), ("D", 6, 7)], "ex3 : noyaux A à D")
ok(FM.NOYAUX2 == [("O", 8, 16), ("Ca", 20, 40), ("Cl", 17, 35), ("Fe", 26, 56)], "ex2 : cartes")
ok(FM.CASES7 == {"A": 7, "B": 13, "C": 9, "D": 4}, "ex7 : cases")
ok([FM.position(z) for z in (7, 13, 9, 4)] == [(2, 4), (3, 2), (2, 6), (2, 1)], "ex7 : positions des cases")
ok([FM.COLONNES[FM.position(z)[1]] for z in (7, 13, 9, 4)] == ["15", "13", "17", "2"], "ex7 : colonnes")

# ---------------------------------------------------------------- cours
egal(MN / ME, 1833, 0, "électron 1 800 fois plus léger")
sci(11 * E, 1.76, 3, "cours charge du noyau de sodium")
egal(23 - 11, 12, 0, "cours sodium : neutrons")
sci(12 * MN, 2.00, 3, "cours masse du carbone 12")
sci(6 * ME, 5.47, 3, "cours masse des électrons du carbone")
egal(12 * MN / (6 * ME), 3666, 0, "cours rapport carbone")
ok(3500 < 12 * MN / (6 * ME) < 3750, "cours : environ 3 700")
sci(1.2e-4 / 2.00e-26, 6.0, 2, "cours mine de crayon")
sci(5.3e-11 / 8.4e-16, 6.3, 2, "cours hydrogène : rapport des rayons")
egal(1 * 6.3e4 / 1000, 63, 0, "cours : bille de 1 mm -> 63 m")
egal(1e-10 / 1e-15, 1e5, 0, "cours : 10^5")
ok("$1s^2\\,2s^2\\,2p^4$" in COURS and conf_txt(8) == "1s^2\\,2s^2\\,2p^4", "cours configuration de l'oxygène")
ok(conf_txt(11) in COURS and conf_txt(15) in COURS, "cours configurations sodium et phosphore")
ok(FM.valence(8) == 6 and FM.valence(11) == 1 and FM.valence(15) == 5, "cours électrons de valence O, Na, P")
egal(16 - 10, 6, 0, "cours colonne 16 -> 6 électrons de valence")
ok(sum(n for _, n in FM.configuration(8)) == 8 and FM.position(8) == (2, 5), "cours : période 2 colonne 16 = oxygène")
egal(35 - 17, 18, 0, "cours chlore 35")
egal(37 - 17, 20, 0, "cours chlore 37")
p_cours = [b_ for b_ in BLOCS_PYTHON if "places" in b_][0]
ok(lance(p_cours) == "1s2 2s2 2p6 3s2 3p5", "programme du cours")
ok("```console\n1s2 2s2 2p6 3s2 3p5\n```" in COURS, "console du cours")
for z in range(1, 19):
    attendu = " ".join(f"{nom}{n}" for nom, n in FM.configuration(z))
    ok(lance(p_cours.replace("Z = 17", f"Z = {z}")) == attendu, f"programme du cours pour Z = {z}")
ok(FM.valence(17) == 7, "cours chlore : 7 électrons de valence")

# ---------------------------------------------------------------- exercice 1
sci(3 * E, 4.80, 3, "ex1 charge du noyau")
ok("$^{7}_{3}\\text{Li}$" in EXOS, "ex1 écriture")

# ---------------------------------------------------------------- exercice 2
for sym, Z, A in FM.NOYAUX2:
    ok(f"$^{{{A}}}_{{{Z}}}\\text{{{sym}}}$" in EXOS, f"ex2 écriture {sym}")
ok([A - Z for _, Z, A in FM.NOYAUX2] == [8, 20, 18, 30], "ex2 neutrons")
egal(20 + 24, 44, 0, "ex2 calcium 44")

# ---------------------------------------------------------------- exercice 3
ok([z + n for _, z, n in FM.NOYAUX3] == [12, 14, 14, 13], "ex3 nombres de masse")

# ---------------------------------------------------------------- exercice 4
m4 = FM.A4 * FM.M_NUCLEON
sci(m4, 4.51, 3, "ex4 masse du noyau")
egal(27 * 1.67, 45.09, 2, "ex4 produit")
sci(FM.Z4 * FM.M_ELECTRON, 1.18, 3, "ex4 masse des électrons")
sci(m4 / (FM.Z4 * FM.M_ELECTRON), 3.8, 2, "ex4 rapport")
n4 = FM.M4_FEUILLE / 4.51e-26
sci(n4, 2.2, 2, "ex4 nombre d'atomes")
sci(1.0 / 4.51e-26, 2.2, 2, "ex4 erreur en grammes (10^25)")
ok(1.0 / 4.51e-26 > 1e25, "ex4 erreur : 10^25")
sci(2.2e22 / 3.15e7, 7.0, 2, "ex4 années")
ok(45000 < 7.0e14 / 1.4e10 < 55000, "ex4 environ 50 000 fois l'âge de l'Univers")
egal(27 - 13, 14, 0, "ex4 neutrons")

# ---------------------------------------------------------------- exercice 5
sci(FM.R5_ATOME / FM.R5_NOYAU, 2.0, 2, "ex5 rapport des rayons")
egal(2.0e4 * 5 / 1000, 100, 0, "ex5 bille de 5 mm -> 100 m")
ok(4 * MN / ME > 7000, "ex5 particule alpha des milliers de fois plus lourde qu'un électron")

# ---------------------------------------------------------------- exercice 6
for Z in FM.Z6:
    ok(conf_txt(Z) in EXOS, f"ex6 configuration Z = {Z}")
ok([FM.valence(z) for z in FM.Z6] == [4, 2, 6, 8], "ex6 électrons de valence")
egal(2 + 2 + 8 + 2 + 2, 16, 0, "ex6 erreur de l'élève : somme 16")

# ---------------------------------------------------------------- exercice 7
for z in (7, 13, 9, 4):
    ok(conf_txt(z) in EXOS, f"ex7 configuration Z = {z}")
ok([FM.valence(z) for z in (7, 13, 9, 4)] == [5, 3, 7, 2], "ex7 électrons de valence")
ok(FM.position(17)[1] == FM.position(9)[1], "ex7 fluor et chlore même colonne")

# ---------------------------------------------------------------- exercice 8
for z in (3, 11, 9, 17, 2, 10, 18):
    ok(conf_txt(z) in EXOS, f"ex8 configuration Z = {z}")
ok([FM.valence(z) for z in (3, 11, 9, 17, 2, 10, 18)] == [1, 1, 7, 7, 2, 8, 8], "ex8 électrons de valence")

# ---------------------------------------------------------------- exercice 9 (programme)
p9 = [b_ for b_ in BLOCS_PYTHON if "m_nucleon" in b_][0]
ok(lance(p9) == "34\n1.05e-25\n3982", "ex9 sortie")
ok("```console\n34\n1.05e-25\n3982\n```" in EXOS, "ex9 console")
ok(lance(p9.replace("A = 63", "A = 197").replace("Z = 29", "Z = 79")) == "118\n3.29e-25\n4571", "ex9 or")
ok("```console\n118\n3.29e-25\n4571\n```" in EXOS, "ex9 console or")
sci(29 * ME, 2.64, 3, "ex9 masse des électrons")
ok(100 / 3982 < 0.03, "ex9 moins de 0,03 %")
ok((FM.Z9, FM.A9) == (29, 63), "ex9 figure")

# ---------------------------------------------------------------- exercice 10
egal(FM.Q10 / E, 12, 0, "ex10 Z")
egal(FM.M10 / MN, 24.0, 1, "ex10 A")
sci(12 * E, 1.92, 3, "ex10 cohérence charge")
sci(24 * MN + 12 * ME, 4.01, 3, "ex10 cohérence masse")
ok(FM.SYMBOLES[12] == "Mg", "ex10 magnésium")
egal(26 - 12, 14, 0, "ex10 magnésium 26")

# ---------------------------------------------------------------- exercice 11
ok(conf_txt(14) in EXOS and conf_txt(6) in EXOS, "ex11 configurations")
ok(FM.valence(14) == 4 == FM.valence(6), "ex11 4 électrons de valence")
ok(FM.position(14) == (3, 3) and FM.COLONNES[3] == "14", "ex11 période 3 colonne 14")
sci(FM.A11 * MN, 4.68, 3, "ex11 masse d'un atome")
sci(FM.M11_PLAQUE / 4.68e-26, 4.9, 2, "ex11 nombre d'atomes")

# ---------------------------------------------------------------- exercice 12
ok(abs(sum(a for _, a in FM.ISOTOPES12) - 100) < 1e-9, "ex12 proportions : 100 %")
ok([a - FM.Z12 for a, _ in FM.ISOTOPES12] == [10, 11, 12], "ex12 neutrons")
ok(conf_txt(10) in EXOS and FM.valence(10) == 8, "ex12 configuration")
ok(FM.position(10) == (2, 7), "ex12 période 2 colonne 18")
sci(20 * MN, 3.34, 3, "ex12 masse d'un atome")
sci(FM.M12_TUBE / 3.34e-26, 6.0, 2, "ex12 nombre d'atomes")
ok(FM.ISOTOPES12[0][1] > 90, "ex12 plus de 90 % de néon 20")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
ok(all(FM.bloc(Z) == ("s" if FM.position(Z)[1] in (0, 1) or Z == 2 else "p") for Z in range(1, 19)), "blocs s et p = colonnes 1-2 / 13-18 (He : s)")
ok(FM.configuration(12)[-1] == ("3s", 2) and FM.configuration(17)[-1] == ("3p", 5), "cours : Mg en 3s, Cl en 3p")
ok(FM.compte_noyau(1, 1) == (1, 1) and FM.compte_noyau(1, 2) == (1, 2) and FM.compte_noyau(1, 0) == (1, 0), "isotopes de l'hydrogène dessinés")
egal(1.4e-10 / 7.0e-15 * 5e-3, 100, 0, "ex5 : 100 m (schéma ajouté)")
ok(105 < 200 and 68 < 200 and (105 / 2) ** 2 + (68 / 2) ** 2 < 100 ** 2, "ex5 : le terrain tient dans la sphère")
ok(FM.position(6)[1] == FM.position(14)[1] == 3 and FM.valence(6) == FM.valence(14) == 4, "ex11 : C et Si colonne 14")
ok(FM.position(10)[1] == 7, "ex12 : néon colonne 18")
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
