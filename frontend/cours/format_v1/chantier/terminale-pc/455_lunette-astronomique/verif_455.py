# -*- coding: utf-8 -*-
"""Vérification de la notion 455 « Lunette astronomique » : tous les calculs refaits (focales, grossissements,
angles apparents, cratère, maquette, petits angles, cercle oculaire, Meudon, jumelles), programmes exécutés,
structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_456.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_394.txt").read_text(encoding="utf-8")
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
# cours
egal(900 / 10, 90, 0, "cours G")
egal(90 * 9.1e-3, 0.82, 2, "cours α'")
egal(degrees(90 * 9.1e-3), 47, 0, "cours degrés")
egal(degrees(9.1e-3), 0.5, 1, "cours Lune")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
sortie = s.getvalue().strip()
ok(sortie == "25 36.0 0.0079\n10 90.0 0.0198\n6 150.0 0.033", f"cours programme : {sortie!r}")
ok("```console\n" + sortie + "\n```" in COURS, "console du cours")
egal(0.033 / 3e-4, 110, 0, "cours 110 fois")
# ex1
egal(1 / 1.0, 1.0, 1, "ex1 fA")
egal(1 / 40 * 100, 2.5, 1, "ex1 fB cm")
egal(1.0 + 0.025, 1.025, 3, "ex1 longueur")
egal(1.0 / 0.025, 40, 0, "ex1 G")
# ex2
egal(50 * tan(radians(0.50)), 0.44, 2, "ex2 A1B1")
# ex4
egal(700 / 20, 35, 0, "ex4 G20")
egal(700 / 4, 175, 0, "ex4 G4")
egal(2 * 70, 140, 0, "ex4 Gmax")
egal(700 / 140, 5, 0, "ex4 oculaire")
# ex5
egal(degrees(9.0e-3), 0.52, 2, "ex5 degrés")
egal(35 * 9.0e-3, 0.32, 2, "ex5 α'")
egal(degrees(35 * 9.0e-3), 18, 0, "ex5 α' degrés")
egal(0.87 / 9.0e-3, 97, 0, "ex5 Gmax")
# ex6
sci(10 / 3.84e5, 2.6, m="ex6 α")
egal(3e-4 / 2.6e-5, 12, 0, "ex6 G")
egal(900 / 12, 75, 0, "ex6 oculaire")
# ex7
egal(1 / 5 * 100, 20, 0, "ex7 f 5δ")
egal(1 / 10 * 100, 10, 0, "ex7 f 10δ")
egal(1 / 20 * 100, 5.0, 1, "ex7 f 20δ")
egal(20 / 5.0, 4.0, 1, "ex7 G")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "a = ..." in c][0]
ok(code8.splitlines()[3] == "    a = ...", "ex8 ligne 4")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    a = ...", "    a = f1 / f2 * lune"), {})
sortie8 = s.getvalue().strip()
ok(sortie8 == "32 Lune entière\n25 Lune entière\n12 Lune entière\n9 trop grossi\n6 trop grossi", f"ex8 {sortie8!r}")
ok("```console\n" + sortie8 + "\n```" in EXOS and "    a = f1 / f2 * lune\n" in EXOS, "ex8 texte")
egal(900 / 9 * 9.0e-3, 0.90, 2, "ex8 9 mm")
egal(900 * 9.0e-3 / 0.87, 9.3, 1, "ex8 focale min")
# ex9
egal(6.0 / 2.0, 3.0, 1, "ex9 G")
A1B1 = 6.0 * tan(radians(10))
egal(A1B1, 1.06, 2, "ex9 A1B1")
egal(1.06 / 2.0, 0.53, 2, "ex9 tan")
ap = degrees(atan(A1B1 / 2.0))
egal(ap, 27.9, 1, "ex9 α'")
egal(ap / 10, 2.8, 1, "ex9 rapport")
# ex10
egal(900 + 10, 910, 0, "ex10 distance")
egal(1 / (1 / 10 - 1 / 910), 10.1, 1, "ex10 O2A'")
ok(abs((1 / 10 - 1 / 910) - 90 / 910) < 1e-12, "ex10 fraction")
egal(10.1 / 910, 0.011, 3, "ex10 γ")
egal(70 * 10.1 / 910, 0.78, 2, "ex10 d")
egal(70 / 90, 0.78, 2, "ex10 D/G")
# ex11
egal(16.2 / 0.020, 810, 0, "ex11 G")
egal(810 * 1.2e-4, 0.097, 3, "ex11 Mars")
egal(degrees(810 * 1.2e-4), 5.6, 1, "ex11 degrés")
ok(10 <= 5.6 / 0.52 < 11.5, "ex11 dix fois")
egal(810 * 9.0e-3, 7.3, 1, "ex11 Lune")
# ex12
egal(200 / 10, 20, 0, "ex12 oculaire")
egal(200 + 20, 220, 0, "ex12 longueur")
egal(50 / 10, 5, 0, "ex12 pupille")

# =================================================================== refonte du 2026-11-12
# cours
egal(1 / 5.0, 0.20, 2, "cours 5 δ")
egal(1 / 40 * 100, 2.5, 1, "cours 40 δ")
egal(900 * 9.1e-3, 8.2, 1, "cours image Lune")
egal(1 / 2.0, 0.50, 2, "cours 2 δ")
egal(1 / 50 * 100, 2.0, 1, "cours 50 δ")
egal(50 + 2.0, 52, 0, "cours longueur 52")
egal(50 / 2.0, 25, 0, "cours G 25")
egal((70 / 7) ** 2, 100, 0, "cours luminosité")
egal(radians(52), 0.91, 2, "cours 52°")
egal(0.91 / 9.1e-3, 100, 0, "cours Lune entière")
egal(400 / 20, 20, 0, "cours 80/400 G")
egal(80 / 20, 4.0, 1, "cours 80/400 d")
# exercices
egal(0.025 / 1.0, 0.025, 3, "ex1 retournée")
egal(radians(0.50) * 1e3, 8.7, 1, "ex2 radians")
egal(500 * 9.0e-3, 4.5, 1, "ex2 Lune")
egal(1200 / 15, 80, 0, "ex3 G 80")
egal(700 + 20, 720, 0, "ex4 longueur")
egal(175 * 9.0e-3, 1.6, 1, "ex5 175")
egal(700 / 97, 7.2, 1, "ex5 focale min")
egal(3e-4 / 90 * 1e6, 3.3, 1, "ex6 α min")
egal(3.33e-6 * 3.84e5, 1.3, 1, "ex6 1,3 km")
egal(900 / 32, 28.1, 1, "ex8 G32")
egal(900 / 32 * 9.0e-3, 0.25, 2, "ex8 a32")
egal(900 / 25 * 9.0e-3, 0.32, 2, "ex8 a25")
egal(900 / 12, 75, 0, "ex8 G12")
egal(900 / 12 * 9.0e-3, 0.68, 2, "ex8 a12")
egal(900 / 6 * 9.0e-3, 1.35, 2, "ex8 a6")
egal(tan(radians(10)), 0.176, 3, "ex9 tan 10")
egal(radians(27.9), 0.49, 2, "ex9 28° rad")
ok(0.08 < tan(radians(27.9)) / radians(27.9) - 1 < 0.09, "ex9 écart 8 %")
ok(tan(radians(0.5)) / radians(0.5) - 1 < 1e-4, "ex9 0,01 %")
egal(900 / 25, 36, 0, "ex10 G 25 mm")
egal(70 / 36, 1.9, 1, "ex10 1,9 mm")
egal(16.2 + 0.020, 16.22, 2, "ex11 longueur")
egal(16.2 / 2.0, 8.1, 1, "ex11 erreur 8,1")
ok(degrees(810 * 9.0e-3) > 400, "ex11 plus de 400°")
egal(100 / 10, 10, 0, "ex12 oiseau")
egal(1 / (1 / 10 - 1 / 30), 15, 0, "cours conjugaison")
egal(15 / -30, -0.5, 1, "cours γ")
sci(3474 / 3.84e5, 9.0, m="cours α Lune")
sci(1.4e5 / 6.3e8, 2.2, m="cours α Jupiter")
egal(9.0e-3 / 2.2e-4, 41, 0, "cours quarante fois")
egal(900 / 25, 36, 0, "cours fiche 36")
egal(900 / 6, 150, 0, "cours fiche 150")
egal(36 * 9.1e-3, 0.33, 2, "cours fiche 0,33")
egal(150 * 9.1e-3, 1.4, 1, "cours fiche 1,4")
egal(90 / 36, 2.5, 1, "cours fiche 2,5")
egal(90 / 150, 0.6, 1, "cours fiche 0,6")
egal(degrees(__import__("math").atan(40 * __import__("math").tan(9.0e-3))), 20, 0, "ex1 environ 20° (calcul exact)")
egal(500 * 8.7e-3, 4.4, 1, "ex2 approx")
egal(900 / 25, 36, 0, "ex3 36")
egal(1200 + 15, 1215, 0, "ex3 longueur")
egal(175 / 35, 5, 0, "ex4 5 fois")
egal(degrees(0.023 / 2.5), 0.53, 2, "ex5 pièce")
egal(700 / 7.2, 97, 0, "ex5 contrôle")
egal(12 * 2.6e-5 * 1e4, 3.1, 1, "ex6 contrôle")
egal(10 / 5.0, 2.0, 1, "ex7 autre choix")
egal(radians(10), 0.175, 3, "ex9 rad")
egal(6.0 * radians(10), 1.05, 2, "ex9 approx")
egal(23 / tan(radians(5.6)) / 10, 23, 0, "ex11 pièce")
sci(0.87 / 810, 1.1, m="ex11 champ ciel")
egal(9.0e-3 / (0.87 / 810), 8, 0, "ex11 huitième")
egal((120 / 60) ** 2, 4, 0, "cours quatre fois")
egal(910 / 10, 91, 0, "ex10 91 fois")
egal(810 / 40, 20, 0, "ex11 vingt fois")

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

# =================================================================== reprise du 2026-11-19
from math import atan as _atan, tan as _tan, degrees as _deg
# cours : angle de sortie exact pour la Lune avec G = 90
egal(90 * _tan(9.1e-3), 0.82, 2, "cours tan alpha' Lune")
egal(_deg(_atan(90 * _tan(9.1e-3))), 39, 0, "cours alpha' exact 39°")
# 6099 Q6 : diffraction et finesse des détails
th = 550e-9 / 0.83
sci(th, 6.6, m="6099 Q6 theta")
ok(abs(3e-4 / th - 450) < 10, "6099 Q6 G minimal environ 450")
egal(2 * 830, 1660, 0, "6099 Q6 G maximal utile")
egal(6.6e-7 / 1.2e-4 * 6800, 37, 0, "6099 Q6 plus petit détail")
egal(th / 1.2e-4 * 6800, 38, 0, "6099 Q6 détail (theta exact), environ 40 km")
# figure du champ
egal(35 * 9.0e-3, 0.32, 2, "figure champ G = 35")
egal(175 * 9.0e-3, 1.6, 1, "figure champ G = 175")
ok(COURS.count("[IMAGE_") == 5, "cours : 5 schémas")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Lunette astronomique" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_456.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_456.txt').read_text(encoding='utf-8')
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

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
