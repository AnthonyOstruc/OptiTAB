# -*- coding: utf-8 -*-
"""Vérification de la notion 456 « Photons et effet photoélectrique » : tous les calculs refaits (énergies
de photons, flux, seuils, énergies cinétiques, constante de Planck, rendements, DEL, hydrogène), programmes
exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_457.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_395.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
from math import log10
I0 = 1e-12


def niv(i):
    return 10 * log10(i / I0)


def inten(l):
    return I0 * 10 ** (l / 10)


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


from math import sqrt, pi, cos
from math import radians
from math import tan, atan, degrees
h, c, e = 6.63e-34, 3.00e8, 1.60e-19


def Eph(lam_nm):
    return h * c / (lam_nm * 1e-9)


# cours
sci(Eph(650), 3.06, 3, "cours laser E")
egal(Eph(650) / e, 1.91, 2, "cours laser eV")
sci(1.0e-3 / 3.06e-19, 3.3, m="cours laser N")
egal(h * c / (4.3 * e) * 1e9, 289, 0, "cours zinc")
egal(h * c / (1.9 * e) * 1e9, 654, 0, "cours césium")
egal(1.6 * 1000, 1600, 0, "cours panneau P")
egal(320 / 1600, 0.20, 2, "cours η")
egal(Eph(800) / e, 1.6, 1, "cours visible min")
egal(Eph(400) / e, 3.1, 1, "cours visible max")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
sortie = s.getvalue().strip()
ok(sortie == "400 1.21\n500 0.59\n600 0.17\n700 pas d'effet", f"cours programme : {sortie!r}")
ok("```console\n" + sortie + "\n```" in COURS, "console du cours")
sci(h * c, 1.99, 3, "hc")
egal(1.99e-25 / (4.3 * e) * 1e9, 289, 0, "zinc avec hc arrondi")
egal(1.99e-25 / (1.89 * e) * 1e9, 658, 0, "Hα avec hc arrondi")
sci(1.99e-25 / 650e-9, 3.06, 3, "laser avec hc arrondi")
sci(1.99e-25 / 700e-9, 2.84, 3, "rouge avec hc arrondi")
egal(1.99e-25 / 3.2e-19 * 1e9, 622, 0, "2 eV avec hc arrondi")
# ex1
sci(Eph(700), 2.84, 3, "ex1 rouge J")
egal(2.84e-19 / e, 1.78, 2, "ex1 rouge eV")
sci(Eph(400), 4.97, 3, "ex1 violet J")
egal(Eph(400) / e, 3.11, 2, "ex1 violet eV")
egal(Eph(250) / e, 4.97, 2, "ex1 UV")
# ex2
sci(Eph(532), 3.74, 3, "ex2 E")
sci(5.0e-3 / 3.74e-19, 1.3, m="ex2 N")
egal(5.0e-3 * 60, 0.30, 2, "ex2 minute")
# ex3
sci(2.0 * e, 3.2, m="ex3 E J")
egal(h * c / 3.2e-19 * 1e9, 622, 0, "ex3 λ")
sci(3.2e-19 / h, 4.8, m="ex3 ν")
egal(h * c / (10 * e) * 1e9, 124, 0, "ex3 λ UV")
sci(10 * e / h, 2.4, m="ex3 ν UV")
# ex4
egal(Eph(254) / e, 4.89, 2, "ex4 E")
egal(4.89 - 4.3, 0.6, 1, "ex4 Ec")
ok(Eph(400) / e < 4.3, "ex4 visible")
# ex5
egal(3.11 - 1.9, 1.21, 2, "ex5 Ec")
egal(1.21 * 1.60, 1.94, 2, "ex5 Ec J")
sci(sqrt(2 * 1.94e-19 / 9.11e-31), 6.5, m="ex5 v")
# ex6
for nu, ec in zip([6.0, 7.0, 8.0, 9.0, 10.0], [0.19, 0.60, 1.02, 1.43, 1.84]):
    egal(h * nu * 1e14 / e - 2.3, ec, 2, f"ex6 point {nu}")
egal((1.84 - 0.19) / 4.0, 0.413, 3, "ex6 pente")
sci(0.413 * 1.60e-19 / 1e14, 6.6, m="ex6 h")
egal(0.19 / 0.413, 0.46, 2, "ex6 décalage")
egal(6.0 - 0.46, 5.54, 2, "ex6 seuil")
egal(0.413 * 5.54, 2.3, 1, "ex6 W")
# ex7
egal(1000 * 1.65, 1650, 0, "ex7 Plum")
egal(36 * 9.5, 342, 0, "ex7 Pel")
egal(342 / 1650, 0.21, 2, "ex7 η")
egal(0.342 * 5, 1.7, 1, "ex7 kWh")
egal(1650 - 342, 1308, 0, "ex7 pertes")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "Ec = ..." in c][0]
ok(code8.splitlines()[4] == "    Ec = ...", "ex8 ligne 5")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    Ec = ...", "    Ec = round(E - W, 2)"), {})
ok(s.getvalue().strip() == sortie, f"ex8 sortie {s.getvalue()!r}")
ok("```console\n" + sortie + "\n```" in EXOS and "    Ec = round(E - W, 2)\n" in EXOS, "ex8 texte")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    Ec = ...", "    Ec = round(E - W, 2)").replace("W = 1.9", "W = 4.3"), {})
ok(s.getvalue().count("pas d'effet") == 4, "ex8 zinc")
# ex10
E10 = Eph(550)
sci(E10, 3.62, 3, "ex10 E")
egal(E10 / e, 2.26, 2, "ex10 eV")
sci(1.0 / 3.62e-19, 2.8, m="ex10 N")
sci(0.80 * 1.0 / 3.62e-19, 2.2, m="ex10 Ne")
egal(0.80 / E10 * e, 0.35, 2, "ex10 I")
egal(0.50 * 0.354, 0.18, 2, "ex10 Pel")
egal(0.50 / 2.26, 0.22, 2, "ex10 limite")
# ex11
egal(Eph(470) / e, 2.64, 2, "ex11 bleue")
egal(Eph(630) / e, 1.97, 2, "ex11 rouge")
egal(Eph(940) / e, 1.32, 2, "ex11 IR")
egal(3.0 * 0.020, 0.060, 3, "ex11 Pel")
sci(Eph(470), 4.23, 3, "ex11 E bleue")
sci(2.0e16 * 4.23e-19, 8.5, m="ex11 Plum")
egal(8.5e-3 / 0.060, 0.14, 2, "ex11 η")
# ex12
egal(-13.6 / 4, -3.40, 2, "ex12 E2")
egal(-13.6 / 9, -1.51, 2, "ex12 E3")
egal(-13.6 / 9 + 13.6 / 4, 1.89, 2, "ex12 Hα")
egal(h * c / (1.89 * e) * 1e9, 658, 0, "ex12 λ Hα")
egal(13.6 - 3.4, 10.2, 1, "ex12 UV")
egal(h * c / (10.2 * e) * 1e9, 122, 0, "ex12 λ UV")
egal(10.2 - 1.9, 8.3, 1, "ex12 Ec")

# =================================================================== refonte du 2026-11-12
# cours
sci(1.99e-25 / 450e-9, 4.42, 3, "cours 450 nm J")
egal(1.99e-25 / 450e-9 / e, 2.76, 2, "cours 450 nm eV")
egal(2.76 - 1.9, 0.86, 2, "cours Ec")
sci(0.86 * e, 1.38, 3, "cours Ec J")
sci(sqrt(2 * 1.38e-19 / 9.11e-31), 5.5, m="cours v")
sci(1.0e-6 / e, 6.3, m="cours électrons par seconde")
# exercices
sci(3.00e8 / 700e-9, 4.29, 3, "ex1 ν")
sci(h * 4.29e14, 2.84, 3, "ex1 hν")
egal(400 / 250, 1.6, 1, "ex1 rapport")
egal(3.108 * 1.6, 4.97, 2, "ex1 UV par rapport")
egal(Eph(400) / e, 3.108, 3, "ex1 3,108")
egal(5.0e-3 / 3.74e-19 / 1e16, 1.34, 2, "ex2 1,34")
sci(1.34e16 * 60, 8.0, m="ex2 minute N")
sci(0.30 / 3.74e-19, 8.0, m="ex2 minute N bis")
egal(622 / 5, 124, 0, "ex3 /5")
sci(5 * 4.8e14, 2.4, m="ex3 ×5")
egal(2.0 - 1.9, 0.1, 1, "ex3 césium")
sci(4.3 * e, 6.9, m="ex4 W J")
sci(1.99e-25 / 254e-9, 7.83, 3, "ex4 E J")
egal(7.83e-19 / e, 4.89, 2, "ex4 E eV")
egal(4.894 - 4.3, 0.594, 3, "ex4 Ec")
sci(0.594 * e, 9.5, m="ex4 Ec J")
sci(sqrt(2 * 9.5e-20 / 9.11e-31), 4.6, m="ex4 v")
egal(h * c / (1.9 * e) * 1e9, 654, 0, "ex5 seuil")
sci(h * c, 1.989, 4, "ex5 hc")
sci(1.9 * e, 3.04, 3, "ex5 W J")
egal(1.989e-25 / 3.04e-19 * 1e9, 654, 0, "ex5 calcul affiché")
egal(sqrt(1.6e-19) * 1e10, 4.0, 1, "ex5 facteur")
egal(6.0 - 0.46, 5.54, 2, "ex6 5,54")
ok(5.0 < 5.54, "ex6 5,0 sous le seuil")
egal(342 / 1650, 0.207, 3, "ex7 0,207")
egal(h * c / e * 1e9, 1243, 0, "ex8 1243")
egal(1243 / 500, 2.49, 2, "ex8 500")
egal(1243 / 600, 2.07, 2, "ex8 600")
egal(1243 / 700, 1.78, 2, "ex8 700")
sci(1.99e-25 / 654e-9, 3.04, 3, "ex9 W J")
egal(1.99e-25 / 654e-9 / e, 1.90, 2, "ex9 W eV")
sci(1.99e-25 / 600e-9, 3.32, 3, "ex9 E J")
egal(1.99e-25 / 600e-9 / e, 2.07, 2, "ex9 E eV")
egal(2.07 - 1.90, 0.17, 2, "ex9 Ec")
egal(1 / 3.62e-19 / 1e18, 2.76, 2, "ex10 2,76")
egal(0.80 * 2.76, 2.21, 2, "ex10 2,21")
egal(2.21e18 * e, 0.354, 3, "ex10 0,354")
egal(1.99e-25 / (2.1 * e) * 1e9, 592, 0, "ex11 592 nm")
egal(1.99e-25 / (13.6 * e) * 1e9, 91, 0, "ex12 ionisation")
sci(1000 / 3.62e-19, 2.8, m="cours Soleil photons")
egal(h * c / (2.3 * e) * 1e9, 540, 0, "cours potassium")
egal(h * c / (4.7 * e) * 1e9, 264, 0, "cours cuivre")
egal(h * c / (4.3 * e) * 1e9, 289, 0, "cours zinc exact")
egal(0.320 * 5, 1.6, 1, "cours journée")
egal(700 / 400, 1.75, 2, "ex1 rapport λ")
egal(3.11 / 1.78, 1.75, 2, "ex1 rapport E")
egal(3.74e-19 / e, 2.34, 2, "ex2 eV")
egal(0.30 / (0.1 * 9.81), 0.31, 2, "ex2 pomme 30 cm")
egal(1.9 / (h / e) / 1e14, 4.6, 1, "ex6 césium seuil")

# chaque exercice : questions numérotées = sections du corrigé, chaque section complète
for bloc in EXOS.split("\n===\n"):
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\d+)", bloc).group(1)
    enonce = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    etapes = bloc.split("Étapes:")[1].split("Solution:")[0]
    sol = bloc.split("Solution:")[1]
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    sections = re.split(r"^## Question \d+ : ", etapes, flags=re.M)[1:]
    ok(nq == len(sections) == len(re.findall(r"^\d+\. ", sol, re.M)), f"{ident} : {nq} questions")
    for k, sec in enumerate(sections, 1):
        ok(sec.count("::: methode") >= 1 and sec.count("::: etape") >= 1 and sec.count("::: resultat") == 1,
           f"{ident} Q{k} incomplète")
        ok(sec.index("::: methode") < sec.index("::: etape") < sec.index("::: resultat"), f"{ident} Q{k} ordre")
# tableaux : 3 colonnes au plus (téléphone)
for t_ in (COURS, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large : {ligne}")

# =================================================================== reprise du 2026-11-19
from math import sqrt as _sqrt
# 6105 Q3 : facteur d'erreur si Ec en eV
v_vrai = _sqrt(2 * 1.21 * 1.60e-19 / 9.11e-31)
v_faux = _sqrt(2 * 1.21 / 9.11e-31)
egal(v_faux / v_vrai / 1e9, 2.5, 1, "6105 facteur 2,5e9")
ok(v_faux > 3.00e8, "6105 vitesse fausse supérieure à c")
# 6109 Q6 : retard prévu par le modèle ondulatoire
Pcapt = 1.0e-3 * 1e-19
Wcs = 1.99e-25 / 654e-9
sci(Wcs, 3.04, 3, "6109 W césium")
dt = Wcs / Pcapt
egal(dt / 1e3, 3.0, 1, "6109 durée 3e3 s")
ok(45 < dt / 60 < 55, "6109 environ 50 min")
egal(3e3 / 1e-9 / 1e12, 3, 0, "6109 rapport 3e12")
# 6112 Q3 : écart 0,01 eV
egal(1.9 - (13.6 / 4 - 13.6 / 9), 0.01, 2, "6112 écart Halpha / césium")
# figures : bilan chiffré et partage
egal(1.9 + 1.21, 3.11, 2, "figure bilan 6105")
egal(2.26 - 0.50, 1.76, 2, "figure partage 6110")
egal(100 * 0.50 / 2.26, 22, 0, "figure partage 22 %")
for n, E in ((1, -13.6), (2, -3.40), (3, -1.51)):
    egal(-13.6 / n ** 2, E, 2, f"niveau n = {n}")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Photons et effet photoélectrique" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp)\b", "fff", s)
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
ok(not larges, "formules trop larges :\n" + "\n".join(larges))


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_457.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_457.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_457.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_b = [x for x in _EX.split("\n===\n") if "Id: 6104" in x][0]
_ok("cellule photoélectrique" in _b.lower() and "circuit est ouvert" in _b, "ex. 4 : le fonctionnement de la cellule photoélectrique est expliqué (capacité exigible)")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
