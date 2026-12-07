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


# ================================================================ contrôles propres à la notion 573
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
from math import sqrt as rac_

spec_ = importlib.util.spec_from_file_location("fig573", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def frv_(x, nd):
    return f"{x:.{nd}f}".replace(".", "{,}")


def liste_(v, nd):
    """Écriture d'une série dans le texte : $a$ ; $b$ ; …"""
    return " ; ".join(f"${frv_(x, nd)}$" for x in v)


def st_(v):
    return FM.stats(v)


# ---------------------------------------------------------------- les séries du texte = celles des figures
ok(liste_(FM.MAIN, 2) in COURS, "cours : série à la main")
ok(liste_(FM.DESCENTE, 2) in EXOS, "ex1 : série")
ok(liste_(FM.MANU, 2) in EXOS and liste_(FM.VIDEO, 2) in EXOS, "ex5 : séries")
ok(liste_(FM.RAMETTE, 1) in EXOS, "ex6 : série")
ok(liste_(FM.FILTRE, 2) in EXOS, "ex7 : série")
ok(liste_(FM.V_SON, 1) in EXOS, "ex8 : vitesses")
ok(liste_(FM.RHO, 2) in EXOS, "ex11 : série")
ok(liste_(FM.PIP, 2) in EXOS and liste_(FM.EPR, 1) in EXOS, "ex12 : séries")
ok(all(0.638 <= x <= 0.640 for x in FM.CAPTEUR), "cours : capteur entre 0,638 et 0,640 s")
ok("t = [0.82, 0.85, 0.83, 0.85,\n     0.84, 0.86, 0.84, 0.85,\n     0.83, 0.84, 0.85, 0.84]" in EXOS
   and FM.CELL == [0.82, 0.85, 0.83, 0.85, 0.84, 0.86, 0.84, 0.85, 0.83, 0.84, 0.85, 0.84], "ex10 : liste du programme = figure")
ok("t = [0.62, 0.66, 0.65, 0.68,\n     0.63, 0.64, 0.66, 0.70,\n     0.64, 0.65, 0.61, 0.66]" in COURS, "cours : liste du programme = série")
ok([v for v in FM.EBUL] == [99.6, 100.1, 99.8, 99.9, 100.2, 99.7, 100.0, 99.9], "ex4 : série du tableur")

# ---------------------------------------------------------------- énoncés sans la réponse
ok("otOrange!80!black,line width=1.2pt" not in FM.FIGURES["en1_axe"], "en1 : pas de moyenne")
ok("otOrange" not in FM.FIGURES["en2_histo"], "en2 : histogramme sans réponse")
ok("MOYENNE" not in FM.FIGURES["en4_tableur"] and FM.FIGURES["en4_tableur"].count("{?}") == 6, "en4 : formules et effectifs à trouver")
ok("otOrange" not in FM.FIGURES["en5_series"], "en5 : pas de moyenne ni de bande")
ok("otNavy,line width=1.2pt" not in FM.FIGURES["en9_groupes"], "en9 : résultats à placer")
ok("lecture" in FM.FIGURES["en6_ramette"] and "50{,}0" not in FM.FIGURES["en6_ramette"], "en6 : pas de résultat")
ok("cor" not in "".join(k for k in FM.FIGURES if k.startswith("en")), "noms des figures d'énoncé")
ok("50{,}0$ mL" not in FM.FIGURES["en11_eprouvettes"], "en11 : lectures dans le texte, pas de calcul")

# ---------------------------------------------------------------- cours
m_, s_, u_ = st_(FM.MAIN)
egal(sum(FM.MAIN), 7.80, 2, "cours : somme")
egal(m_, 0.650, 3, "cours : moyenne")
egal(s_, 0.0249, 4, "cours : écart-type")
egal(s_, 0.025, 3, "cours : écart-type arrondi")
egal(0.0249 / rac_(12), 0.0072, 4, "cours : u")
egal(max(FM.MAIN) - min(FM.MAIN), 0.09, 2, "cours : étendue")
ok(FM.effectifs(FM.MAIN, 0.60, 0.02, 6) == [1, 2, 4, 3, 1, 1], "cours : effectifs")
egal(0.650 - 0.025, 0.625, 3, "cours : moyenne − σ")
egal(0.650 + 0.025, 0.675, 3, "cours : moyenne + σ")
ok(sum(1 for x in FM.MAIN if m_ - s_ <= x <= m_ + s_) == 8, "cours : 8 mesures sur 12 dans la bande")
mc_, sc_, uc_ = st_(FM.CAPTEUR)
egal(mc_, 0.639, 3, "cours : moyenne capteur")
egal(sc_, 0.0007, 4, "cours : écart-type capteur")
egal(0.0007 / rac_(12), 0.0002, 4, "cours : u capteur")
ok(30 < s_ / sc_ < 40, "cours : plus de trente fois plus précis")
egal(2.21 / 100, 0.0221, 4, "cours : grain de riz")
egal(0.0072, 0.007, 3, "cours : u arrondie")
egal(0.26, 0.3, 1, "cours : u = 0,26 arrondie")
egal(152.374, 152.4, 1, "cours : m arrondie")
egal(0.0498, 0.05, 2, "cours : u = 0,0498 arrondie")
egal(3.4021, 3.40, 2, "cours : v arrondie")
ok(FM.REF_C == r(mc_, 3), "cours : référence = moyenne du capteur")
ecA_ = 0.650 - FM.REF_C
egal(ecA_, 0.011, 3, "cours : écart élève A")
ok(1.4 <= ecA_ / 0.007 <= 1.7, "cours : environ une fois et demie u")
ecB_ = 0.718 - FM.REF_C
egal(ecB_, 0.079, 3, "cours : écart élève B")
ok(19 <= ecB_ / 0.004 <= 21, "cours : environ vingt fois u")
ok(abs(ecA_) <= 2 * 0.007 and abs(ecB_) > 2 * 0.004, "cours : A en accord, B en désaccord")
pc_ = [b for b in BLOCS_PYTHON if "0.62, 0.66, 0.65, 0.68" in b][0]
ok(lance(pc_) == "0.65 0.025 0.007", "cours : sortie du programme")
ok("```console\n0.65 0.025 0.007\n```" in COURS, "cours : bloc console")
ok(FM.significatifs("0,650") == [2, 3, 4] and len(FM.significatifs("0,0072")) == 2 and len(FM.significatifs("12,30")) == 4,
   "cours : chiffres significatifs")
ok(len(COURS) >= 14000, f"cours trop court : {len(COURS)}")

# ---------------------------------------------------------------- ex1 à ex4
egal(sum(FM.DESCENTE), 10.00, 2, "ex1 : somme")
egal(st_(FM.DESCENTE)[0], 1.250, 3, "ex1 : moyenne")
egal(max(FM.DESCENTE) - min(FM.DESCENTE), 0.04, 2, "ex1 : étendue")
ok(FM.DESCENTE.count(1.25) == 4 and all(FM.DESCENTE.count(x) == 1 for x in FM.DESCENTE if x != 1.25), "ex1 : valeur la plus fréquente")
mr_, sr_, ur_ = st_(FM.REACTION)
ok(FM.effectifs(FM.REACTION, 200, 10, 6) == [1, 3, 5, 7, 3, 1], "ex2 : effectifs")
ok(len(FM.REACTION) == 20 and sum(1 for x in FM.REACTION if x < 220) == 4, "ex2 : 4 mesures < 220 ms")
egal(4 / 20, 0.20, 2, "ex2 : proportion")
egal(mr_, 230.55, 2, "ex2 : moyenne")
egal(sr_, 11.6, 1, "ex2 : écart-type")
egal(230.55 - 11.6, 219, 0, "ex2 : borne basse")
egal(230.55 + 11.6, 242, 0, "ex2 : borne haute")
egal(11.6 / rac_(20), 2.6, 1, "ex2 : u")
egal(2.6, 3, 0, "ex2 : u arrondie")
egal(230.55, 231, 0, "ex2 : moyenne arrondie")
ok(sum(1 for x in FM.REACTION if 219 <= x <= 242) >= 12, "ex2 : la plupart dans la bande")
for chaine_, n_ in (("24,30", 4), ("1,38", 3), ("0,052", 2), ("21,5", 3)):
    ok(len(FM.significatifs(chaine_)) == n_, f"ex3 : {chaine_}")
ok([a[3] for a in FM.AFF] == [4, 3, 2, 3], "ex3 : figure")
egal(0.052 * 1000, 52, 0, "ex3 : mA")
egal(24.30 / 1000, 0.0243, 4, "ex3 : kg")
me_, se_, ue_ = st_(FM.EBUL)
ok(FM.effectifs(FM.EBUL, 99.6, 0.2, 4) == [2, 3, 2, 1], "ex4 : effectifs")
egal(me_, 99.90, 2, "ex4 : moyenne")
egal(se_, 0.20, 2, "ex4 : écart-type")
egal(0.20 / rac_(8), 0.071, 3, "ex4 : u")
egal(100.0 - 99.90, 0.10, 2, "ex4 : écart")
ok(1.3 <= 0.10 / 0.0707 <= 1.6 and 0.10 <= 2 * 0.0707, "ex4 : accord, environ 1,5 u")

# ---------------------------------------------------------------- ex5 à ex8
ma_, sa_, ua_ = st_(FM.MANU)
mb_, sb_, ub_ = st_(FM.VIDEO)
egal(max(FM.MANU) - min(FM.MANU), 0.18, 2, "ex5 : étendue chrono")
egal(max(FM.VIDEO) - min(FM.VIDEO), 0.02, 2, "ex5 : étendue vidéo")
egal(sa_, 0.056, 3, "ex5 : σ chrono")
egal(sb_, 0.0074, 4, "ex5 : σ vidéo")
egal(0.056 / rac_(10), 0.018, 3, "ex5 : u chrono")
egal(0.0074 / rac_(10), 0.0023, 4, "ex5 : u vidéo")
egal(ma_, 1.379, 3, "ex5 : moyenne chrono")
egal(mb_, 1.381, 3, "ex5 : moyenne vidéo")
egal(1.379, 1.38, 2, "ex5 : arrondi")
egal(0.056 / 0.0074, 7.6, 1, "ex5 : rapport")
egal(0.18 / 0.02, 9, 0, "ex5 : neuf fois")
mf_, sf_, uf_ = st_(FM.FILTRE)
egal(sum(FM.RAMETTE), 500.0, 1, "ex6 : somme")
egal(st_(FM.RAMETTE)[0], 50.0, 1, "ex6 : moyenne")
egal(st_(FM.RAMETTE)[1], 0.58, 2, "ex6 : σ")
egal(0.58 / rac_(10), 0.18, 2, "ex6 : u")
egal(50.0 / FM.N_FEUILLES, 0.1000, 4, "ex6 : épaisseur")
egal(0.2 / FM.N_FEUILLES, 0.0004, 4, "ex6 : u(e)")
egal(sum(FM.FILTRE), 4.55, 2, "ex7 : somme")
egal(mf_, 1.1375, 4, "ex7 : moyenne")
egal(sf_, 0.040, 3, "ex7 : σ")
egal(0.040 / rac_(4), 0.020, 3, "ex7 : u4")
egal(1.1375, 1.14, 2, "ex7 : arrondi")
egal(0.040 / rac_(16), 0.010, 3, "ex7 : u16")
egal(0.040 / 0.005, 8, 0, "ex7 : racine de n")
egal(0.040 / rac_(64), 0.005, 3, "ex7 : u64")
egal(FM.SIG_FILTRE, 0.040, 3, "ex7 : courbe")
mv_, sv_, uv_ = st_(FM.V_SON)
egal(FM.D_SON / (4.41e-3), 340.1, 1, "ex8 : groupe 1")
egal(1.50 / 4.41, 0.340, 3, "ex8 : erreur de conversion")
egal(sum(FM.V_SON), 2735.2, 1, "ex8 : somme")
egal(mv_, 341.9, 1, "ex8 : moyenne")
egal(sv_, 3.5, 1, "ex8 : σ")
egal(3.5 / rac_(8), 1.2, 1, "ex8 : u")
egal(341.9, 342, 0, "ex8 : arrondi")
ok(abs(FM.REF_SON - 342) <= 2 * 1, "ex8 : accord")
ok(min(FM.V_SON) == 336.3, "ex8 : groupe le plus éloigné")

# ---------------------------------------------------------------- ex9 à ex12
for (nom_, x_, u__), bornes_ in zip(FM.SERUM, ((8.8, 9.0), (9.5, 9.7), (8.2, 9.0))):
    egal(x_ - u__, bornes_[0], 1, f"ex9 : {nom_} borne basse")
    egal(x_ + u__, bornes_[1], 1, f"ex9 : {nom_} borne haute")
accords_ = [abs(x_ - FM.REF_SERUM) <= 2 * u__ + 1e-9 for _, x_, u__ in FM.SERUM]
ok(accords_ == [True, False, True], "ex9 : accords")
egal(abs(9.6 - 9.0) / 0.1, 6, 0, "ex9 : six u")
egal(9.0 * 0.1000, 0.9, 1, "ex9 : masse de sel dans 100 mL")
p10_ = [b for b in BLOCS_PYTHON if "0.82, 0.85, 0.83, 0.85" in b][0]
ok(lance(p10_) == "12 0.842\n0.011 0.003", "ex10 : sortie du programme")
ok("```console\n12 0.842\n0.011 0.003\n```" in EXOS, "ex10 : bloc console")
ligne_ = [b for b in BLOCS_PYTHON if b.startswith("print(round(max(t)")][0]
ok(lance(p10_ + ligne_).splitlines()[-1] == "0.04", "ex10 : étendue affichée")
ok(lance("t = [0.82, 0.86]\nprint(max(t) - min(t))") == "0.040000000000000036", "ex10 : affichage sans arrondi")
mc10_, sc10_, uc10_ = st_(FM.CELL)
egal(mc10_, 0.842, 3, "ex10 : moyenne")
egal(uc10_, 0.003, 3, "ex10 : u")
egal(FM.V11B - FM.V11A, 12.0, 1, "ex11 : volume")
egal(FM.M11 / (FM.V11B - FM.V11A), 7.78, 2, "ex11 : groupe 1")
ok(r(FM.M11 / (FM.V11B - FM.V11A), 2) == FM.RHO[0], "ex11 : groupe 1 = première valeur")
mrh_, srh_, urh_ = st_(FM.RHO)
egal(sum(FM.RHO), 62.83, 2, "ex11 : somme")
egal(mrh_, 7.854, 3, "ex11 : moyenne")
egal(srh_, 0.047, 3, "ex11 : σ")
egal(0.047 / rac_(8), 0.017, 3, "ex11 : u")
egal(7.854, 7.85, 2, "ex11 : arrondi")
egal((8.50 - 7.85) / 0.02, 32.5, 1, "ex11 : laiton à plus de trente u")
ok(abs(FM.HAUT_CYL * (1 / 0.09) * 0.8 ** 2 - 12.0) < 1e-9, "ex11 : cylindre dessiné à l'échelle (12 mL)")
mp_, sp_, up_ = st_(FM.PIP)
mq_, sq_, uq_ = st_(FM.EPR)
egal(sp_, 0.013, 3, "ex12 : σ pipette")
egal(sq_, 0.23, 2, "ex12 : σ éprouvette")
egal(mp_, 9.998, 3, "ex12 : moyenne pipette")
egal(mq_, 10.03, 2, "ex12 : moyenne éprouvette")
egal(max(FM.PIP) - min(FM.PIP), 0.04, 2, "ex12 : étendue pipette")
egal(max(FM.EPR) - min(FM.EPR), 0.7, 1, "ex12 : étendue éprouvette")
egal(0.013 / rac_(10), 0.004, 3, "ex12 : u pipette")
egal(0.23 / rac_(10), 0.07, 2, "ex12 : u éprouvette")
egal(10.00 - 9.998, 0.002, 3, "ex12 : écart pipette")
ok(abs(10.03 - 10.00) < 0.07 / 2, "ex12 : écart éprouvette < u/2")
egal(0.23 / 10 * 100, 2, 0, "ex12 : 2 %")
egal(0.013 / 10 * 100, 0.1, 1, "ex12 : 0,1 %")
egal(0.23 / 0.013, 18, 0, "ex12 : dix-huit fois")
ok(EXOS.count("Barème : 10 points") == 2, "barème des deux Type examen")
for bloc_ in EXOS.split("\n===\n"):
    if "=== Type examen" in bloc_:
        pts_ = [int(p) for p in re.findall(r"^\d+\. \((\d+) points?\)", bloc_, re.M)]
        ok(sum(pts_) == 10 and len(pts_) == 5, f"barème : {pts_}")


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
    # Une matrice s’affiche ligne sous ligne : sa largeur est celle de sa ligne la plus large, entre parenthèses
    # (correctif du 26/11 : avant, toutes les lignes étaient comptées bout à bout, plus le mot « pmatrix »).
    s = re.sub(r"\\begin\{([pbvBV]?matrix)\}(.*?)\\end\{\1\}",
               lambda m: "(" + max(m.group(2).split("\\\\"), key=lambda l: len(re.sub(r"\s|&", "", l))).replace("&", " ") + ")", s, flags=re.S)
    s = re.sub(r"\\(begin|end)\{[a-zA-Z*]+\}", "", s)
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
