# -*- coding: utf-8 -*-
"""Vérification de la notion 452 « Intensité sonore et atténuation » : tous les calculs refaits (intensité,
niveaux en dB, addition de sources, atténuation géométrique et par absorption, exposition), programmes
exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import log, pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_453.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_391.txt").read_text(encoding="utf-8")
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


# cours
egal(niv(1e-6), 60, 0, "cours conversation")
egal(niv(2e-6), 63, 0, "cours deux conversations")
egal(10 * log10(2), 3, 0, "cours +3 dB")
egal(20 * log10(4), 12, 0, "cours 20 log 4")
egal(90 - 20 * log10(4), 78, 0, "cours 78 dB")
egal(20 * log10(2), 6, 0, "cours -6 dB")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
sortie = s.getvalue().strip()
ok(sortie == "1 89\n2 83\n4 77\n8 71\n16 65", f"cours programme : {sortie!r}")
ok("```console\n" + sortie + "\n```" in COURS, "console du cours")
egal(log10(1 / 1e-12), 12, 0, "cours rapport 10^12")
# ex1
egal(niv(3.2e-5), 75, 0, "ex1 75 dB")
sci(inten(90), 1.0, m="ex1 tondeuse")
# ex2
egal(niv(2 * inten(80)), 83, 0, "ex2 deux")
egal(niv(10 * inten(80)), 90, 0, "ex2 dix")
# ex3
I3 = 0.50 / (4 * 3.141592653589793 * 2.0 ** 2)
sci(I3, 9.9, m="ex3 I")
egal(niv(I3), 100, 0, "ex3 L 2 m")
egal(niv(I3 / 100), 80, 0, "ex3 L 20 m")
# ex4
egal(95 - 20 * log10(2), 89, 0, "ex4 10 m")
egal(95 - 20 * log10(10), 75, 0, "ex4 50 m")
egal(5.0 * 10 ** 1.25, 89, 0, "ex4 70 dB")
# ex5
egal(10 ** 2, 100, 0, "ex5 rapport")
egal(20 / 3, 6.67, 2, "ex5 divisions")
egal(8 / 2 ** (20 / 3), 0.079, 3, "ex5 h")
egal(8 / 2 ** (20 / 3) * 60, 4.7, 1, "ex5 min")
# ex6
egal(78 - 52, 26, 0, "ex6 A")
ok(round(10 ** 2.6, -2) == 400, "ex6 rapport")
# ex7
sci(inten(85), 3.16, 3, "ex7 I1")
sci(inten(80), 1.0, m="ex7 I2")
sci(inten(85) + inten(80), 4.16, 3, "ex7 I")
Lt = niv(inten(85) + inten(80))
egal(Lt, 86.2, 1, "ex7 L")
egal(86.2 - 80, 6.2, 1, "ex7 -scie")
egal(86.2 - 85, 1.2, 1, "ex7 -ponceuse")
egal(inten(85) / (inten(85) + inten(80)), 0.76, 2, "ex7 trois quarts")
# ex8
L1 = niv(0.5 / (4 * 3.141592653589793))
egal(L1, 106, 0, "ex8 L(1 m)")
sci(0.5 / (4 * 3.141592653589793), 4.0, m="ex8 I")
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "L = ..." in c][0]
ok(code8.splitlines()[6] == "    L = ...", "ex8 ligne 7")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    L = ...", "    L = 10*log10(P/(4*pi*r**2)/I0)"), {})
ok(s.getvalue().strip() == "200", f"ex8 sortie {s.getvalue()!r}")
ok("`200`" in EXOS and "    L = 10*log10(P/(4*pi*r**2)/I0)\n" in EXOS, "ex8 texte")
egal(10 ** 2.3, 199.5, 1, "ex8 r")
# ex9
egal(20 * log10(8), 18, 0, "ex9 A")
egal(80 - 20 * log10(8), 62, 0, "ex9 sans mur")
egal(80 - 20 * log10(8) - 15, 47, 0, "ex9 avec mur")
egal(80 - 9, 71, 0, "ex9 ligne")
# ex10
egal(inten(120), 1.0, 1, "ex10 I")
egal(4 * 3.141592653589793, 12.6, 1, "ex10 P")
egal(10 ** 1.75, 56, 0, "ex10 85 dB")
egal(10 ** 2.5, 316, 0, "ex10 portée")
egal(120 + 10 * log10(2), 123, 0, "ex10 deux sirènes")
egal(10 ** 2.65, 447, 0, "ex10 portée 2")
egal(447 / 316, 1.41, 2, "ex10 racine 2")
# ex11
sci(inten(80), 1.0, m="ex11 I")
ok(round(10 ** 3.5, -2) == 3200, "ex11 rapport")
# ex12
egal(104 + 10 * log10(4), 110, 0, "ex12 quatre")
egal(110 - 20 * log10(4), 98, 0, "ex12 40 m")
egal(10 * 10 ** 0.4, 25, 0, "ex12 distance")

# =================================================================== refonte du 2026-11-12
PI = 3.141592653589793
sci(1.0 / (4 * PI * 3.0 ** 2), 8.8, m="cours haut-parleur 1 W")
ok(1 / (4 * PI * 9) < 1, "cours")
egal(niv(inten(70) + inten(75)), 76.2, 1, "cours 70 + 75")
sci(inten(75), 3.16, 3, "cours I2")
sci(inten(70) + inten(75), 4.16, 3, "cours somme")
egal(20 * log10(5), 14, 0, "cours 20 log 5")
egal(90 - 14 - 30, 46, 0, "cours atténuations successives")
egal(8 / 2 ** ((94 - 85) / 3), 1, 0, "cours 94 dB")
egal(8 / 2 ** ((100 - 85) / 3) * 60, 15, 0, "cours 100 dB")
egal(5 * 4, 20, 0, "cours 5 dB/cm")
egal(log10(3.2), 0.51, 2, "ex1 log 3,2")
egal(niv(1.0), 120, 0, "ex1 douleur")
egal(10 ** (20 / 10), 100, 0, "ex2 cent scooters")
egal(2.0 * 10 ** 2, 200, 0, "ex3 60 dB")
egal(inten(100) * 4 * PI * 4.0 ** 2, 2.0, 1, "ex3 puissance")
egal(95 + 20 * log10(5), 109, 0, "ex4 ouvrier")
egal(8 / 2 ** 3, 1, 0, "ex5 baladeur")
egal(26 / 4.0, 6.5, 1, "ex6 par cm")
egal(6.5 * 6.0, 39, 0, "ex6 6 cm")
egal(round(10 ** 2.6, -2) ** 2, 160000, 0, "ex6 deux panneaux")
I_59 = 2 * inten(85) + inten(80)
sci(I_59, 7.32, 3, "ex7 deux scies")
egal(niv(I_59), 88.6, 1, "ex7 88,6")
L5W = niv(5.0 / (4 * PI))
egal(L5W, 116, 0, "ex8 116 dB")
egal(10 ** ((L5W - 60) / 20), 631, 0, "ex8 631 m")
egal(10 ** 0.5, 3.16, 2, "ex8 racine 10")
egal(71 - 55, 16, 0, "ex9 16 dB")
egal(71 - 15, 56, 0, "ex9 56 dB")
sci(inten(70), 1.0, m="ex10 I limite")
egal(316 ** 2 / 1e5, 1.0, 1, "ex10 316²")
egal(340 / 200, 1.7, 1, "ex11 λ")
egal(10 * 10 ** 1.25, 178, 0, "ex12 85 dB")
sci(inten(85), 3.16, 3, "cours I 85")
sci(4 * PI * 100, 1.26, 3, "cours surface 10 m")
egal(inten(85) * 4 * PI * 100, 0.40, 2, "cours P machine")
egal(niv(2 * inten(40)), 43, 0, "cours bruit de fond")
egal(log(10), 2.3, 1, "cours ln/log")
egal(niv(5.0e-8), 47, 0, "ex1 réfrigérateur")
egal(log10(5.0e4), 4.70, 2, "ex1 log")
egal(5.0 / 2 ** 0.5, 3.5, 1, "ex2 distance")
egal(100 - 20 * log10(2), 94, 0, "ex3 4 m")
egal((109 - 85) / 3, 8, 0, "ex4 tranches")
egal(8 / 2 ** 8, 0.031, 3, "ex4 h")
egal(8 / 2 ** 8 * 60, 1.9, 1, "ex4 min")
egal(10 ** 0.6, 4, 0, "ex5 facteur 4")
egal(8 / 2 ** ((88 - 85) / 3), 4, 0, "ex5 4 h")
egal(50 / 6.5, 7.7, 1, "ex6 épaisseur")
sci(inten(75) + inten(80), 1.32, 3, "ex7 capot somme")
egal(niv(inten(75) + inten(80)), 81.2, 1, "ex7 capot")
egal(10 ** 1.8, 63.1, 1, "ex8 70 dB")
egal(10 * 10 ** 1.25, 178, 0, "ex9 distance")
egal(10 ** ((126 - 70) / 20), 631, 0, "ex10 quatre sirènes")
ok(abs(2 * 316 - 631) < 2, "ex10 double portée")
sci(inten(55), 3.2, m="cours élève")
egal(10 * log10(30), 14.8, 1, "cours 10 log 30")
egal(55 + 10 * log10(30), 70, 0, "cours classe")
egal(10 ** 0.7, 5, 0, "ex9 facteur 5")
egal(10 ** 0.75, 5.6, 1, "ex10 5,6")
egal(0.079 * 60, 4.7, 1, "ex5 conversion")
egal(10 * log10(4), 6, 0, "ex10 +6 dB")
sci(inten(45), 3.2, m="ex11 I perçue")
egal(1e-4 / inten(45), 3162, 0, "ex11 rapport")
egal(20 * log10(30), 29.5, 1, "ex12 A 300 m")
egal(110 - 20 * log10(30), 80, 0, "ex12 riverain")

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
duree105 = 8 * 60 / 2 ** (20 / 3)
egal(duree105, 4.7, 1, "ex5 durée à 105 dB")
egal(120 / duree105, 25, 0, "ex5 dose par les durées")
egal(100 * 2 / 8, 25, 0, "ex5 dose par les énergies")
egal(120 / 4.7, 25.5, 1, "ex5 dose (valeurs écrites)")
ok(COURS.index("salle de classe") < COURS.index("## III. Atténuation"), "cours : exemple de la salle de classe dans la partie II")
egal(10 ** 2.6, 398, 0, "ex6 facteur 26 dB")
egal(10 ** 0.7, 5.0, 1, "ex9 facteur 7 dB")
for i, d in enumerate([480, 240, 120, 60, 30, 15, 7.5]):
    ok(abs(480 / 2 ** i - d) < 1e-9, f"figure des doses {d} min")
egal(90 - 20 * __import__("math").log10(5) - 30, 46, 0, "cours atténuations successives")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Intensité sonore et atténuation" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_453.txt').read_text(encoding='utf-8')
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

_ok("62 dB" not in FMR.FIGURES["en9_route"] and "47 dB" not in FMR.FIGURES["en9_route"], "ex. 9 : énoncé sans les niveaux à calculer")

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
_COURS = (_ICI / 'cours_453.txt').read_text(encoding='utf-8')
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
