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


# ================================================================ contrôles propres à la notion 514
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig514", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def conj_(f, oa):
    """Position algébrique de l'image (relation de conjugaison, sert seulement au contrôle)."""
    return 1 / (1 / f + 1 / oa)


def segs_(nom, style):
    t = FM.FIGURES[nom]
    m = re_.findall(r"\\draw\[" + style + r"\] \((-?[\d.]+),(-?[\d.]+)\) -- \((-?[\d.]+),(-?[\d.]+)\)", t)
    return [tuple(float(v) for v in s) for s in m]


def y_sur_(seg, x):
    x1, y1, x2, y2 = seg
    return y1 + (x - x1) * (y2 - y1) / (x2 - x1)


# ---------------------------------------------------------------- géométrie des constructions (rayons exacts)
for (f, oa, ab) in ((FM.F_C, FM.OA_C, FM.AB_C), (FM.F3, FM.OA3, FM.AB3), (FM.F4, FM.OA4, FM.AB4),
                    (FM.F5, FM.OA5, FM.AB5), (FM.F10, FM.OA10, FM.AB10)):
    oa2, a2b2 = FM.image_de(f, oa, ab)
    ok(abs(oa2 - conj_(f, oa)) < 1e-9, f"image_de position (f = {f}, OA = {oa})")
    ok(abs(a2b2 - ab * oa2 / oa) < 1e-9, f"image_de taille (f = {f}, OA = {oa})")
    # rayon parallèle à l'axe : de (0, AB) à F' puis B'
    ok(abs(ab * (1 - oa2 / f) - a2b2) < 1e-9, f"rayon parallèle par F' jusqu'à B' (f = {f})")
    # rayon par F : arrive sur la lentille à la hauteur de B'
    ok(abs(ab * f / (f + oa) - a2b2) < 1e-9, f"rayon par F ressort à la hauteur de B' (f = {f})")

# rayons uniques des schémas « œil, appareil, projecteur » : ils passent exactement par O et touchent l'image
for nom in ("ex6_cor", "ex7_cor", "ex8_cor", "ex11_cor", "ex12_cor"):
    lent = segs_(nom, "lent")[0]
    ray = segs_(nom, "ray")[0]
    img = segs_(nom, "image")[0]
    ok(abs(y_sur_(ray, lent[0])) < 0.005, f"{nom} : le rayon passe par le centre optique")
    ok(abs(y_sur_(ray, img[2]) - img[3]) < 0.005, f"{nom} : l'image touche le rayon")
    ok(img[3] * ray[1] < 0, f"{nom} : image renversée")

# ---------------------------------------------------------------- énoncés sans réponse
for nom in ("en3_rayons", "en4_image", "en5_banc", "en6_projecteur", "en7_oeil", "en8_photo", "en9_python",
            "en10_meme_taille", "en11_lecture", "en12_smartphone"):
    ok("[ray" not in FM.FIGURES[nom], f"{nom} : aucun rayon tracé")
for nom in ("en3_rayons", "en4_image", "en5_banc", "en9_python", "en11_lecture", "en12_smartphone", "en7_oeil", "en8_photo"):
    ok("[image]" not in FM.FIGURES[nom], f"{nom} : pas d'image")
ok("F$'$" not in FM.FIGURES["en2_foyers"] and "F$'$" not in FM.FIGURES["en10_meme_taille"], "en2, en10 : foyers non placés")
ok("convergente" not in FM.FIGURES["en1_lentilles"], "en1 : nature non donnée")
ok("bombe" not in FM.FIGURES["en11_lecture"] and "15{,}9" not in FM.FIGURES["en11_lecture"], "en11 : pas d'accommodation")

# ---------------------------------------------------------------- cours
oa2c, a2b2c = FM.image_de(FM.F_C, FM.OA_C, FM.AB_C)
egal(oa2c, 30, 0, "cours : image à 30 cm")
egal(a2b2c, -6.0, 1, "cours : image de 6,0 cm renversée")
egal(-6.0 / 3.0, -2, 0, "cours : gamma par les tailles")
egal(30 / -15, -2, 0, "cours : gamma par les positions")
egal(4.4 * 5, 22, 0, "cours : lecture à l'échelle (position)")
egal(1.3 * 5, 6.5, 1, "cours : lecture à l'échelle (taille)")
egal(conj_(10, -40), 13.3, 1, "cours : image réduite à 13,3 cm")
egal(13.3 / -40, -0.33, 2, "cours : gamma réduit")
egal(abs(conj_(10, -40) / -40) * 5.0, 1.7, 1, "cours : taille de l'image réduite")
egal(0.33 * 5.0, 1.7, 1, "cours : 0,33 x 5,0")
egal(8.0 * 0.017 / 100 * 1e3, 1.4, 1, "cours : maison sur la rétine (mm)")
sci(8.0 * 0.017 / 100, 1.4, 2, "cours : maison sur la rétine (m)")
pc = [b for b in BLOCS_PYTHON if "OA, OA2 = -15, 30" in b][0]
ok(lance(pc) == "1.0 -2.0\n2.0 -4.0\n3.0 -6.0", "programme du cours")
ok("```console\n1.0 -2.0\n2.0 -4.0\n3.0 -6.0\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercices 1 à 4
ok(FM.F1_MES == 8.0 and "8{,}0" in FM.FIGURES["ex1_cor2"], "ex1 : 8,0 cm sur le schéma")
ok(5.0 < 8.0, "ex1 : la lentille de 5,0 cm est plus convergente")
ok(FM.F2 == 5.0 and "5{,}0" in FM.FIGURES["en2_foyers"], "ex2 : f' = 5,0 cm sur le schéma")
egal(5.0 + 5.0, 10, 0, "ex2 FF'")
oa3, a3 = FM.image_de(FM.F3, FM.OA3, FM.AB3)
egal(oa3, 9.3, 1, "ex3 : B' à 9,3 cm")
egal(a3, -3.2, 1, "ex3 : B' 3,2 cm sous l'axe")
ok(FM.K3 == 2 and FM.F3 == 4.0, "ex3 : échelle 1 cm pour 2 cm, f' = 4,0 cm")
oa4, a4 = FM.image_de(FM.F4, FM.OA4, FM.AB4)
egal(oa4, 12, 0, "ex4 OA'")
egal(a4, -3.0, 1, "ex4 A'B'")
egal(oa4 / FM.K4, 5.0, 1, "ex4 mesure de OA' sur le schéma")
egal(-a4 / FM.K4, 1.25, 2, "ex4 mesure de A'B' sur le schéma")
egal(5.0 * 2.4, 12, 0, "ex4 conversion OA'")
egal(1.25 * 2.4, 3.0, 1, "ex4 conversion A'B'")
egal(-3.0 / 1.5, -2, 0, "ex4 gamma tailles")
egal(12 / -6.0, -2, 0, "ex4 gamma positions")
ok((FM.F4, FM.OA4, FM.AB4, FM.K4) == (4.0, -6.0, 1.5, 2.4), "ex4 données = énoncé")

# ---------------------------------------------------------------- exercices 5 à 8
egal(conj_(FM.F5, -20), 60, 0, "ex5 : f' = 15 cm donne bien l'écran à 60 cm")
oa5, a5 = FM.image_de(FM.F5, FM.OA5, FM.AB5)
egal(oa5, 60, 0, "ex5 OA'")
egal(a5, -12, 0, "ex5 A'B'")
egal(-12 / 4.0, -3, 0, "ex5 gamma tailles")
egal(60 / -20, -3, 0, "ex5 gamma positions")
egal(-20 / 60, -0.333, 3, "ex5 rapport inverse")
egal(FM.F5 / FM.K5, 1.5, 1, "ex5 F à 1,5 cm sur le schéma")
egal(oa5 / FM.K5, 6.0, 1, "ex5 B' à 6,0 cm sur le schéma")
egal(-a5 / FM.K5, 1.2, 1, "ex5 B' à 1,2 cm sous l'axe")
egal(3 * 6.0, 18, 0, "ex5 objet de 6,0 cm")
egal(conj_(10, -10.5), 210, 0, "ex6 écran à 2,10 m")
ok((FM.F6, FM.OA6) == (10.0, -10.5) or (FM.F6, FM.OA6) == (10, -10.5), "ex6 données = énoncé")
egal(10.5 - 10, 0.5, 1, "ex6 0,5 cm du foyer")
egal(210 / -10.5, -20, 0, "ex6 gamma")
egal(2.10 / 10.5, 0.2, 1, "ex6 erreur sans conversion")
egal(20 * 36, 720, 0, "ex6 largeur")
egal(20 * 24, 480, 0, "ex6 hauteur")
egal(20 * 20, 400, 0, "ex6 aire")
sci(10 * 0.017 / 50, 3.4, 2, "ex7 image de l'arbre")
egal(10 * 17 / 50, 3.4, 1, "ex7 erreur d'unités")
sci(10 * 0.017 / 100, 1.7, 2, "ex7 arbre à 100 m")
ok((FM.H7, FM.D7, FM.F7_MM) == (10, 50, 17) or (FM.H7, FM.D7, FM.F7_MM) == (10.0, 50.0, 17.0), "ex7 données = énoncé")
oa8 = conj_(50, -3000)
egal(oa8, 50.8, 1, "ex8 capteur à 50,8 mm")
egal(FM.OA2_8, 50.8, 1, "ex8 schéma")
egal(50.8 / -3000, -0.0169, 4, "ex8 gamma")
sci(50.8 / 3000, 1.69, 3, "ex8 gamma (écriture scientifique)")
egal(3000 / 50.8, 59, 0, "ex8 59 fois plus petite")
egal(0.01693 * 1800, 30.5, 1, "ex8 image")
egal(50.8 / 3000 * 1800, 30.5, 1, "ex8 image sans arrondi")
egal(0.0169 * 1.80, 0.03, 2, "ex8 erreur sans conversion")
ok(24 < 30.5 < 36, "ex8 tient seulement verticalement")
ok("30{,}5" in FM.FIGURES["ex8_cor2"], "ex8 schéma du capteur")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if "OA2 = [18, 12, 9, 7.5]" in b][0]
ok(lance(p9) == "-9 -2.0 -8.0\n-12 -1.0 -4.0\n-18 -0.5 -2.0\n-30 -0.25 -1.0", "ex9 sortie")
for oa, oa2 in zip(FM.OA9, FM.OA2_9):
    ok(abs(conj_(6.0, oa) - oa2) < 1e-9, f"ex9 mesure cohérente avec f' = 6,0 cm (OA = {oa})")
ok(FM.OA9 == [-9, -12, -18, -30] and FM.OA2_9 == [18, 12, 9, 7.5] and FM.AB9 == 4.0, "ex9 schéma = programme")
egal(18 / -9, -2.0, 1, "ex9 g1")
egal(12 / -12, -1.0, 1, "ex9 g2")
egal(9 / -18, -0.5, 1, "ex9 g3")
egal(7.5 / -30, -0.25, 2, "ex9 g4")
egal(2 * 6.0, 12, 0, "ex9 2f'")
ok("-9" in FM.FIGURES["ex9_cor1"] and "+18" in FM.FIGURES["ex9_cor1"], "ex9 schéma des distances algébriques")

# ---------------------------------------------------------------- exercices 10 à 12
egal(conj_(12, -24), 24, 0, "ex10 f' = 12 cm donne l'image à 24 cm")
oa10, a10 = FM.image_de(FM.F10, FM.OA10, FM.AB10)
egal(oa10, 24, 0, "ex10 schéma OA'")
egal(a10, -2.0, 1, "ex10 schéma A'B'")
egal(24 / -24, -1, 0, "ex10 gamma")
egal(24 / 2, 12, 0, "ex10 f'")
egal(24 + 24, 48, 0, "ex10 objet-écran")
egal(48 / 12, 4, 0, "ex10 4f'")
egal(2 * 8.0, 16, 0, "ex10 autre lentille")
egal(16 + 16, 32, 0, "ex10 autre lentille distance")
egal(3.0 * 17 / 250, 0.20, 2, "ex11 lettre sur la rétine")
egal(3.0 * 17 / 25, 2.0, 1, "ex11 erreur d'unités (10 fois)")
egal(conj_(15.9, -250), 17, 0, "ex11 f' de lecture redonne la rétine")
egal(1 / (1 / 17 + 1 / 250), 15.9, 1, "ex11 f' de lecture")
ok(FM.F11_LOIN == 17 and FM.F11_LECTURE == 15.9, "ex11 schéma = énoncé")
egal(conj_(4.0, -3400), 4.0, 1, "ex12 capteur pratiquement au foyer")
egal(3400 / 4.0, 850, 0, "ex12 850 fois f'")
sci(4.0 / 3400, 1.18, 3, "ex12 gamma")
egal(4.0 / 3400 * 1700, 2.0, 1, "ex12 image")
egal(1.18e-3 * 1700, 2.0, 1, "ex12 image avec gamma arrondi")
egal(4.0 / 3.4, 1.2, 1, "ex12 erreur d'unités")
egal(1.18e-3 * 1.70, 0.002, 3, "ex12 erreur 1,70 m")
egal(4.0 / -500, -0.008, 3, "ex12 gamma à 0,50 m")
egal(8.0e-3 * 1700, 13.6, 1, "ex12 image à 0,50 m")
ok(2.0 < FM.CAPTEUR12_MM < 13.6, "ex12 comparaisons au capteur")
ok((FM.F12_MM, FM.H12_M, FM.D12_M) == (4.0, 1.70, 3.4), "ex12 données = énoncé")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
oa2_, ab2_ = FM.image_de(FM.F_C, FM.OA_C, FM.AB_C)
egal(oa2_, 30, 6, "cours : OA' = 30 cm (schéma ajouté)")
egal(ab2_, -6.0, 6, "cours : A'B' = -6,0 cm")
egal(ab2_ / FM.AB_C, -2, 6, "cours : gamma = -2")
oa4_, _ = FM.image_de(FM.F4, FM.OA4, FM.AB4)
egal(oa4_, 12, 6, "ex4 : écran à 12 cm (schéma ajouté)")
egal(FM.F8_MM, 50, 0, "ex8 : capteur au foyer, 50 mm")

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
