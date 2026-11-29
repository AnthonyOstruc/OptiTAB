# -*- coding: utf-8 -*-
"""Vérification de la notion 457 « Circuit RC et capteurs capacitifs » : tous les calculs refaits (charges,
temps caractéristiques, charge et décharge, défibrillateur, capteurs tactile, de niveau et accéléromètre,
flash), programmes exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_458.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_396.txt").read_text(encoding="utf-8")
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
# cours
egal(1.0e4 * 1.0e-4, 1.0, 1, "cours τ")
egal(5.0 * 0.63, 3.2, 1, "cours 63 %")
egal(1 - exp(-1), 0.63, 2, "cours 63")
egal(exp(-1), 0.37, 2, "cours 37")
ok(1 - exp(-5) > 0.99, "cours 5τ")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "3.16", f"cours programme : {s.getvalue()!r}")
ok("```console\n3.16\n```" in COURS, "console du cours")
egal(5.0 * (1 - exp(-1)), 3.16, 2, "cours exact")
# ex1
sci(470e-6 * 12, 5.6, m="ex1 q")
sci(0.50e-3 * 10, 5.0, m="ex1 q2")
egal(5.0e-3 / 470e-6, 10.6, 1, "ex1 u")
# ex2
egal(2.2e3 * 10e-6 * 1000, 22, 0, "ex2 τ ms")
egal(6.0 * (1 - exp(-1)), 3.8, 1, "ex2 u(τ)")
egal(5 * 22, 110, 0, "ex2 5τ")
# ex4
egal(0.63 * 5.0, 3.2, 1, "ex4 63 %")
egal(0.47 / 1.0e3 * 1e6, 470, 0, "ex4 C µF")
egal(5 * 0.47, 2.4, 1, "ex4 5τ")
# ex5
egal(4.7e3 * 1.0e-3, 4.7, 1, "ex5 τ")
egal(9.0 * exp(-10 / 4.7), 1.07, 2, "ex5 u(10)")
egal(log(9), 2.20, 2, "ex5 ln 9")
egal(4.7 * log(9), 10.3, 1, "ex5 t")
# ex6
egal(150e-6 * 2000, 0.30, 2, "ex6 q")
sci(50 * 150e-6, 7.5, m="ex6 τ")
egal(5 * 7.5, 38, 0, "ex6 5τ")
egal(2000 / 50, 40, 0, "ex6 i0")
# ex7
egal(1.0e6 * 10e-12 * 1e6, 10, 0, "ex7 τ0")
egal(1.0e6 * 15e-12 * 1e6, 15, 0, "ex7 τ")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "u = ..." in c][0]
ok(code8.splitlines()[3] == "    u = ...", "ex8 ligne 4")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    u = ...", "    u = u - u / (R * C) * dt"), {})
ok(s.getvalue().strip() == "10.3", f"ex8 sortie {s.getvalue()!r}")
ok("`10.3`" in EXOS and "    u = u - u / (R * C) * dt\n" in EXOS, "ex8 texte")
charge = code8.replace("u, t, dt = U0, 0.0, 0.01", "u, t, dt = 0.0, 0.0, 0.01").replace("while u > 1.0:", "while u < 8.0:").replace("    u = ...", "    u = u + (9.0 - u) / (R * C) * dt")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(charge, {})
ok(s.getvalue().strip() == "10.3", f"ex8 charge {s.getvalue()!r}")
# ex9
egal(12 / 100, 0.12, 2, "ex9 i0")
# ex10
egal((250 - 50) / 1.00, 200, 0, "ex10 k")
egal(130e-6 / 1.0e6 * 1e12, 130, 0, "ex10 C")
egal((130 - 50) / 200, 0.40, 2, "ex10 h")
egal(50 + 200 * 0.50, 150, 0, "ex10 C moitié")
egal(1.0e6 * 150e-12 * 1e6, 150, 0, "ex10 τ")
# ex11
C0 = 8.85e-12 * 1.0e-7 / 2.0e-6
sci(C0, 4.4, m="ex11 C0")
egal(C0 * 2.0 / 1.9 * 1e12, 0.47, 2, "ex11 C")
egal((2.0 / 1.9 - 1) * 100, 5, 0, "ex11 %")
egal((C0 * 2.0 / 1.9 - C0) * 1e12, 0.02, 2, "ex11 ΔC")
# ex12
sci(100e-6 * 300, 3.0, m="ex12 q")
sci(2.0 * 100e-6, 2.0, m="ex12 τ1")
egal(5 * 2.0e-4 * 1e3, 1.0, 1, "ex12 éclair ms")
egal(1.0e4 * 100e-6, 1.0, 1, "ex12 τ2")

# =================================================================== refonte du 2026-11-12
# cours
egal(2.0e-3 * 5.0, 0.010, 3, "cours q")
sci(1.0e-2 / 1.60e-19, 6.3, m="cours électrons")
sci(8.85e-12 * 1.0e-4 / 1.0e-4, 8.9, m="cours C plan")
egal(log(5), 1.61, 2, "cours ln 5")
egal(0.80 / log(5), 0.50, 2, "cours τ un point")
egal(5.0 * (1 - exp(-0.80 / 0.497)), 4.0, 1, "cours contrôle 4,0 V")
egal(1.0e6 * 2.0e-12 * 1e6, 2.0, 1, "cours tactile 2 µs")
egal(1.0e6 * 3.0e-12 * 1e6, 3.0, 1, "cours tactile 3 µs")
# exercices
sci(470e-6 * 12, 5.64, 3, "ex1 5,64")
sci(5.0e-3 / 1.60e-19, 3.1, m="ex1 électrons")
egal(log(2), 0.69, 2, "ex2 0,69 τ")
egal(1 - exp(-5), 0.993, 3, "ex2 99,3 %")
sci(0.10 / 10e-6, 1.0, m="ex2 R")
egal(5.0 / 1.0e3 * 1e3, 5.0, 1, "ex4 imax mA")
egal(10 / 4.7, 2.13, 2, "ex5 rapport")
egal(exp(-10 / 4.7), 0.119, 3, "ex5 exp")
egal(exp(-5) * 100, 0.7, 1, "ex5 0,7 %")
egal(40 * exp(-1), 15, 0, "ex6 i(τ)")
sci(100e-6 / 10e-12, 1.0, m="ex7 R")
egal(log(9), 2.197, 3, "ex8 ln 9")
egal(210e-6 / 1.0e6 * 1e12, 210, 0, "ex10 C 210")
egal((210 - 50) / 200, 0.80, 2, "ex10 h 0,80")
egal(C0 * 2.0 / 2.1 * 1e12, 0.42, 2, "ex11 C inverse")
egal((2.0 / 2.1 - 1) * 100, -5, 0, "ex11 -5 %")
egal(300 / 2.0, 150, 0, "ex12 150 A")
egal(1.0e4 / 2.0, 5000, 0, "ex12 rapport")
egal(300 * exp(-2), 41, 0, "ex12 41 V")
egal(exp(-2) * 100, 14, 0, "ex12 14 %")
egal(2.0e-3 / 4.0 * 1e3, 0.50, 2, "cours pente q(t)")
egal(47e3 * 220e-6, 10.3, 1, "cours décharge τ")
egal(20 / 10.34, 1.9, 1, "cours 1,9 τ")
egal(12 * exp(-20 / 10.34), 1.7, 1, "cours 1,7 V")
ok(12 * exp(-20 / 10.34) / 12 < 0.15, "cours moins de 15 %")
egal((200 - 180) / (70 - 30), 0.5, 1, "cours humidité pente")
egal(30 + (190 - 180) / 0.5, 50, 0, "cours humidité 50 %")
egal(6.0 * (1 - exp(-5)), 5.96, 2, "ex2 5τ")
egal(5.0 * exp(-1), 1.8, 1, "ex4 i(τ)")
egal(10 / 4.7, 2.1, 1, "ex5 2,1 τ")
egal(exp(-10 / 4.7) * 100, 12, 0, "ex5 12 %")
egal(10.3 / 0.01, 1030, 0, "ex8 pas")
egal(0.12 * exp(-1), 0.044, 3, "ex9 i(τ)")
egal(3.0e-2 / 0.30, 0.10, 2, "ex12 dix fois")
egal(2000 / 300, 6.7, 1, "ex12 sept fois")
egal(1.0 / 2.0e-4, 5000, 0, "ex12 5000")
egal(300 * 150, 45000, 0, "ex12 45 kW")
egal(100e-6 * 2.0 * 1e3, 0.20, 2, "cours i = C du/dt")
egal(3.125e16 / 6.02e23 * 1e8, 5, 0, "ex1 mol")
egal(5.0 * (1 - exp(-5)), 4.97, 2, "ex4 4,97")
egal(log(9), 2.2, 1, "ex5 2,2 τ")
egal(40 * exp(-5), 0.27, 2, "ex6 5τ")
egal(9.0 - 9.0 / 4.7 * 0.01, 8.98, 2, "ex8 premier pas")
egal(50 + 200 * 0.40, 130, 0, "ex10 contrôle")
egal(0.632 * 300, 190, 0, "ex12 190 V")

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
# 6122 Q6 : précision de la jauge
Rk = 1.0e6 * 200e-12
egal(Rk * 1e4, 2.0, 1, "6122 Q6 R k = 2,0e-4 s/m")
egal(1e-6 / Rk * 1e3, 5, 0, "6122 Q6 précision 5 mm")
egal(1.0e-3 / 200e-12 / 1e6, 5.0, 1, "6122 Q6 R = 5,0 MOhm")
# 6118 : énergie du défibrillateur (ne dépend pas de la durée)
egal(0.5 * 150e-6 * 2000 ** 2, 300, 0, "6118 énergie stockée 300 J")
# 6124 : rapport des temps caractéristiques
egal(1.0 / 2.0e-4, 5000, 0, "6124 tau2 / tau1")
# 6123 : capteur au repos, poids de l'armature mobile
ok("déplacée par son poids" in EXOS, "6123 Q4 rigueur : armature déplacée par son poids")
ok("cinq mille fois plus rapide" in EXOS[EXOS.index("## Question 3 : Recharge"):], "6124 comparaison placée à la question 3")
# figure de l'accéléromètre différentiel et des capteurs
ok("[IMAGE_" in COURS[COURS.index("## IV."):], "cours : schéma des capteurs dans la partie IV")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Circuit RC et capteurs capacitifs" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_458.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_458.txt').read_text(encoding='utf-8')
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
