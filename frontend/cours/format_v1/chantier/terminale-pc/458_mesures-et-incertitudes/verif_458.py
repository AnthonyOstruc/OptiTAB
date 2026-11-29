# -*- coding: utf-8 -*-
"""Vérification de la notion 458 « Mesures et incertitudes » : tous les calculs refaits (moyennes, écarts-types,
incertitudes de type A et B, écritures, incertitudes composées, écarts normalisés), simulations de
Monte-Carlo exécutées, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_459.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_397.txt").read_text(encoding="utf-8")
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


from math import exp, log
from statistics import mean, stdev
# cours
egal(1 / sqrt(12), 0.3, 1, "cours règle")
v0 = 1.000 / 0.452
egal(v0, 2.212, 3, "cours v")
rv = sqrt(0.002 ** 2 + (0.005 / 0.452) ** 2)
egal(rv, 0.011, 3, "cours relative")
egal(rv * v0, 0.025, 3, "cours u(v)")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "2.213 0.025", f"cours programme : {s.getvalue()!r}")
ok("```console\n2.213 0.025\n```" in COURS, "console du cours")
ok(abs(0.0326 - 0.04) < 0.01 and 0.04 >= 0.0326, "cours arrondi par excès")
# ex1
T = [1.42, 1.45, 1.41, 1.44, 1.43, 1.46, 1.42, 1.44, 1.43, 1.44]
egal(sum(T), 14.34, 2, "ex1 somme")
egal(mean(T), 1.434, 3, "ex1 moyenne")
egal(stdev(T), 0.015, 3, "ex1 s")
egal(0.015 / sqrt(10), 0.005, 3, "ex1 u")
# ex2
egal(0.01 / sqrt(3), 0.006, 3, "ex2 balance")
egal(0.03 / sqrt(3), 0.02, 2, "ex2 pipette")
# ex3
egal(0.0326 / 9.785 * 100, 0.3, 1, "ex3 g %")
egal(0.00081 / 0.05237 * 100, 1.5, 1, "ex3 c %")
egal(2.9 / 342.5 * 100, 0.8, 1, "ex3 v %")
# ex4
egal(abs(9.75 - 9.81) / 0.04, 1.5, 1, "ex4 z1")
egal(abs(2.95 - 3.00) / 0.01, 5, 0, "ex4 z2")
# ex5
rho = 25.42 / 9.4
egal(rho, 2.704, 3, "ex5 ρ")
egal(0.01 / 25.42, 0.0004, 4, "ex5 rel m")
egal(0.1 / 9.4, 0.0106, 4, "ex5 rel V")
r5 = sqrt((0.01 / 25.42) ** 2 + (0.1 / 9.4) ** 2)
egal(r5, 0.0106, 4, "ex5 rel ρ")
egal(r5 * rho, 0.03, 2, "ex5 u")
egal(abs(rho - 2.70) / 0.03, 0.1, 1, "ex5 z")
ok((0.1 / 9.4) / (0.01 / 25.42) > 25, "ex5 plus de 25 fois")
# ex6
egal(0.021 / sqrt(50), 0.003, 3, "ex6 u")
egal(sqrt(50), 7, 0, "ex6 racine")
egal(sum(n for _, n in [(0.40, 3), (0.42, 10), (0.44, 19), (0.46, 12), (0.48, 6)]), 50, 0, "ex6 effectif")
# ex7
egal(25.4 - 24.9, 0.5, 1, "ex7 e")
egal(sqrt(0.1 ** 2 + 0.1 ** 2), 0.14, 2, "ex7 u")
egal(0.14 / 0.5 * 100, 28, 0, "ex7 %")
egal(10.2 / 20, 0.51, 2, "ex7 feuille")
egal(0.1 / 20, 0.005, 3, "ex7 u feuille")
egal(0.005 / 0.51 * 100, 1, 0, "ex7 % feuille")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "r.append(...)" in c][0]
ok(code8.splitlines()[7] == "    r.append(...)", "ex8 ligne 8")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("r.append(...)", "r.append(m / V)"), {})
ok(s.getvalue().strip() == "2.705 0.029", f"ex8 sortie {s.getvalue()!r}")
ok("`2.705 0.029`" in EXOS and "    r.append(m / V)\n" in EXOS, "ex8 texte")
egal(r5 * rho, 0.029, 3, "ex8 formule")
# ex9
I9 = [10, 20, 30, 40, 50]
U9 = [0.99, 1.96, 2.98, 3.94, 4.93]
a9 = sum(i * u for i, u in zip(I9, U9)) / sum(i * i for i in I9) * 1000
egal(a9, 98.7, 1, "ex9 pente")
egal(abs(98.7 - 100) / 1.2, 1.1, 1, "ex9 z")
egal(5 / sqrt(3), 2.9, 1, "ex9 tolérance")
# ex10
egal(14.20 / 10, 1.420, 3, "ex10 T")
g = 4 * pi ** 2 * 0.500 / 1.420 ** 2
egal(g, 9.79, 2, "ex10 g")
egal(2 * 0.010 / 1.420, 0.014, 3, "ex10 rel T")
rg = sqrt((0.002 / 0.5) ** 2 + (2 * 0.010 / 1.420) ** 2)
egal(rg, 0.015, 3, "ex10 rel g")
ok(0.14 < rg * g <= 0.15, "ex10 u(g) arrondi par excès à 0,15")
egal(abs(9.79 - 9.81) / 0.15, 0.1, 1, "ex10 z")
# ex11
c = 0.100 * 12.4 / 20.0
egal(c, 0.0620, 4, "ex11 c")
egal(0.05 / 12.4, 0.004, 3, "ex11 rel VE")
egal(0.03 / 20.0, 0.0015, 4, "ex11 rel V0")
rc = sqrt(0.010 ** 2 + (0.05 / 12.4) ** 2 + (0.03 / 20.0) ** 2)
egal(rc, 0.011, 3, "ex11 rel")
egal(rc * c, 0.0007, 4, "ex11 u")
egal(abs(c - 0.0600) / 0.0007, 2.9, 1, "ex11 z")
# ex12
vs = 1.000 / 2.92e-3
egal(vs, 342.5, 1, "ex12 v")
egal(0.02 / 2.92, 0.0068, 4, "ex12 rel Δt")
rv12 = sqrt(0.005 ** 2 + (0.02 / 2.92) ** 2)
egal(rv12, 0.0085, 4, "ex12 rel")
egal(rv12 * vs, 2.9, 1, "ex12 u")
egal(abs(342.5 - 343) / 2.9, 0.2, 1, "ex12 z")

# =================================================================== refonte du 2026-11-12
# cours
S5 = [2.31, 2.35, 2.29, 2.33, 2.32]
egal(sum(S5), 11.60, 2, "cours somme 5")
egal(mean(S5), 2.320, 3, "cours moyenne 5")
egal(stdev(S5), 0.022, 3, "cours s 5")
egal(0.022 / sqrt(5), 0.010, 3, "cours u 5")
ok(0.022 / (0.022 / sqrt(5)) > 2, "cours plus de deux fois")
egal(0.01 / sqrt(12), 0.003, 3, "cours chronomètre")
egal(0.01 / 1.50 * 100, 0.7, 1, "cours L %")
egal(0.1 / 2.0 * 100, 5, 0, "cours d %")
egal(abs(9.62 - 9.81) / 0.05, 3.8, 1, "cours z 3,8")
# exercices
egal(1.74 - mean(T), 0.31, 2, "ex1 écart")
egal((1.74 - mean(T)) / 0.015, 20, 0, "ex1 20 fois")
ok(max(abs(x - mean(T)) for x in T) < 0.03, "ex1 0,03")
egal(sqrt(12), 3.46, 2, "ex2 racine 12")
egal(0.03 / sqrt(3), 0.017, 3, "ex2 0,017")
egal(0.03 / sqrt(3) / 20.00 * 100, 0.09, 2, "ex2 %")
egal(0.0326 * 1000, 32.6, 1, "ex3 deux chiffres")
egal(abs(9.75 - 9.81) / 0.02, 3, 0, "ex4 z 3")
egal((4.51 - rho) / 0.03, 60, 0, "ex5 titane")
egal((0.1 / 9.4) / (0.01 / 25.42), 27, 0, "ex5 27")
egal((2.90 - 2.70) / 0.03, 6.7, 1, "ex5 z 6,7")
egal(sqrt(50), 7.07, 2, "ex6 7,07")
egal(0.1 * sqrt(2), 0.14, 2, "ex7 √2")
egal(0.1 / 100 / 0.51 * 100, 0.2, 1, "ex7 100 feuilles")
for i9, u9, rr in zip(I9, U9, [99, 98, 99, 98.5, 98.6]):
    egal(u9 / (i9 * 1e-3), rr, 0 if rr in (99, 98) else 1, f"ex9 rapport {i9}")
egal(4 * pi ** 2, 39.48, 2, "ex10 4π²")
egal(1.420 ** 2, 2.016, 3, "ex10 T²")
egal(rg * 9.79, 0.143, 3, "ex10 u(g)")
egal(rg, 0.0146, 4, "ex10 0,0146")
egal(sqrt(0.005 ** 2 + (0.02 / 2.92) ** 2), 0.0085, 4, "ex12 rel")
egal(0.0085 * 342.5, 2.9, 1, "ex12 u")
egal(abs(342.5 - 343) / 2.9, 0.2, 1, "ex12 z")
egal(0.005 / 2.000, 0.0025, 4, "ex12 d2")
egal(0.02 / 5.83, 0.0034, 4, "ex12 Δt2")
egal(sqrt(0.0025 ** 2 + (0.02 / 5.83) ** 2) * 100, 0.42, 2, "ex12 0,42 %")
egal(2.000 / 5.83e-3, 343, 0, "ex12 v2")
egal(0.1 / sqrt(12), 0.029, 3, "cours burette lecture")
egal(sqrt(2) * 0.1 / sqrt(12), 0.041, 3, "cours burette volume")
egal(12.3 + 8.6, 20.9, 1, "cours somme")
egal(sqrt(2) * 0.03, 0.042, 3, "cours somme u")
egal(0.1 / 20.0 * 100, 0.5, 1, "cours d %")
egal(2 * 0.1 / 20.0 * 100, 1.0, 1, "cours A %")
egal(sqrt(10), 3.2, 1, "ex1 √10")
egal(0.005 / 1.434 * 100, 0.3, 1, "ex1 %")
egal(0.5 / sqrt(12), 0.14, 2, "ex2 éprouvette")
egal(0.5 / sqrt(12) / 20 * 100, 0.7, 1, "ex2 éprouvette %")
egal((0.5 / sqrt(12) / 20) / (0.03 / sqrt(3) / 20), 8, 0, "ex2 huit fois")
ok((0.2 - 0.14) / 0.14 > 0.40, "ex3 plus de 40 %")
egal(9.75 - 2 * 0.04, 9.67, 2, "ex4 bas")
egal(9.75 + 2 * 0.04, 9.83, 2, "ex4 haut")
egal(2.70 - 0.06, 2.64, 2, "ex5 bas")
egal(2.70 + 0.06, 2.76, 2, "ex5 haut")
egal(3 + 10 + 19 + 12 + 6, 50, 0, "ex6 effectifs")
egal(0.003 / 0.452 * 100, 0.7, 1, "ex6 %")
egal(0.452 - 0.006, 0.446, 3, "ex6 bas")
egal(1.2 / 98.7 * 100, 1.2, 1, "ex9 %")
egal(98.7 - 2.4, 96.3, 1, "ex9 bas")
egal(98.7 + 2.4, 101.1, 1, "ex9 haut")
egal(sqrt(1.2 ** 2 + 2.9 ** 2), 3.1, 1, "ex9 combinée")
egal(1.3 / sqrt(1.2 ** 2 + 2.9 ** 2), 0.4, 1, "ex9 z 0,4")
egal(0.010 / 1.420 * 100, 0.7, 1, "ex10 %")
egal(0.10 / 1.420 * 100, 7, 0, "ex10 une oscillation")
ok(2 * 0.10 / 1.420 * 100 > 14, "ex10 plus de 14 %")
ok(0.010 ** 2 / 0.011 ** 2 > 0.8, "ex11 80 %")
egal(0.0620 - 0.0014, 0.0606, 4, "ex11 bas")
egal(sqrt(0.002 ** 2 + (0.05 / 12.4) ** 2 + 0.0015 ** 2) * 0.062, 0.0003, 4, "ex11 0,0003")
egal(342.5 - 2 * 2.9, 336.7, 1, "ex12 bas")
egal(342.5 + 2 * 2.9, 348.3, 1, "ex12 haut")
egal(0.04 / sqrt(0.15 ** 2 + 0.04 ** 2), 0.3, 1, "cours deux mesures")
egal(sqrt(0.15 ** 2 + 0.04 ** 2), 0.155, 3, "cours 0,155")
egal(0.0007 / 0.0620 * 100, 1.1, 1, "ex11 %")
egal(2 * 0.010 / 1.420 * 100, 1.4, 1, "ex10 1,4 %")
egal(0.021 / 7.07, 0.0030, 4, "ex6 0,0030")
egal(0.1 / 30 * 100, 0.3, 1, "ex5 30 mL")
egal(1 / sqrt(2 * 100) * 100, 7, 0, "ex8 100 tirages")
egal(1 / sqrt(2 * 100000) * 100, 0.2, 1, "ex8 100000 tirages")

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
for t_ in (COURS, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large : {ligne}")

# =================================================================== reprise du 2026-11-19
from math import sqrt as _sqrt
# 6130 Q6 : mesure contre théorie
tth = _sqrt(2 * 1.00 / 9.81)
egal(tth, 0.4515, 4, "6130 Q6 t théorique")
uth = 0.5 * 0.005 / 1.00 * tth
egal(uth * 1e3, 1.1, 1, "6130 Q6 u(t_th)")
z6 = abs(0.452 - 0.4515) / _sqrt(0.003 ** 2 + 0.0011 ** 2)
egal(z6, 0.2, 1, "6130 Q6 z")
egal(0.021 / 0.0011, 19, 0, "6130 Q6 racine de n")
ok(abs(19 ** 2 - 360) <= 2, "6130 Q6 n de l'ordre de 360")
# figure de la série du pendule
T = [1.42, 1.45, 1.41, 1.44, 1.43, 1.46, 1.42, 1.44, 1.43, 1.44]
egal(sum(T) / 10, 1.434, 3, "série du pendule : moyenne")
moy = sum(T) / 10
sd = _sqrt(sum((t - moy) ** 2 for t in T) / 9)
egal(sd, 0.015, 3, "série du pendule : écart-type")
ok(max(abs(t - moy) for t in T) < 3 * sd, "toutes les valeurs dans la zone moyenne +/- 3 s")
ok((1.74 - moy) / sd > 20, "1,74 s : plus de 20 écarts-types")
ok("modèle : $U = a" in open(ICI / "figures" / "figures.py", encoding="utf-8").read(), "figure d'Ohm : modèle sans ambiguïté d'unité")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Mesures et incertitudes" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_459.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_459.txt').read_text(encoding='utf-8')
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
