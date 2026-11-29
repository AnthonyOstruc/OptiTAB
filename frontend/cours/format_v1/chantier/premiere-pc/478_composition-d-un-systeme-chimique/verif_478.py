# -*- coding: utf-8 -*-
"""Vérification de la notion 478 « Composition d’un système chimique » (Première) : masses molaires,
quantités de matière, volume molaire, concentrations, dilution, mélanges ; programmes exécutés ;
structure et largeur des formules."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_480.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_418.txt").read_text(encoding="utf-8")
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
NA = 6.02e23
# cours
egal(12 * 12.0 + 22 * 1.0 + 11 * 16.0, 342.0, 1, "cours saccharose M")
sci(10.0 / 342.0, 2.92, 3, "cours saccharose n")
sci(10.0 / 342.0 * NA, 1.76, 3, "cours saccharose N")
sci(1.0 / 24.0, 4.2, m="cours O2 n")
egal(1.0 / 24.0 * 32.0, 1.3, 1, "cours O2 m")
egal(5.85 / 58.5, 0.100, 3, "cours NaCl n")
egal(0.100 / 0.5000, 0.200, 3, "cours NaCl c")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "194.0 0.0004124", f"cours programme : {s.getvalue()!r}")
ok("```console\n194.0 0.0004124\n```" in COURS, "console du cours")
sci(0.080 / 194.0 * NA, 2.5, m="cours caféine N")
# ex1
egal(2 * 1.0 + 16.0, 18.0, 1, "ex1 eau")
egal(12.0 + 2 * 16.0, 44.0, 1, "ex1 CO2")
egal(6 * 12.0 + 12 * 1.0 + 6 * 16.0, 180.0, 1, "ex1 glucose")
egal(32.1 + 4 * 16.0, 96.1, 1, "ex1 sulfate")
egal(23.0 + 35.5, 58.5, 1, "ex1 NaCl")
# ex2
sci(2.92e-2 * NA, 1.76, 3, "ex2 N")
sci(12 * 1.76e22, 2.11, 3, "ex2 C")
# ex3
egal(5.0 / 24.0, 0.21, 2, "ex3 n")
egal(5.0 / 24.0 * 4.0, 0.83, 2, "ex3 m")
egal(5.0 / 24.0 * 44.0, 9.2, 1, "ex3 CO2")
# ex4
egal(2 * 12.0 + 6 * 1.0 + 16.0, 46.0, 1, "ex4 M")
egal(0.79 * 25.0, 19.8, 1, "ex4 m")
egal(19.8 / 46.0, 0.43, 2, "ex4 n")
sci(0.43 * NA, 2.6, m="ex4 N")
# ex5
sci(5.00e-2 * 0.2500, 1.25, 3, "ex5 n")
egal(1.25e-2 * 249.6, 3.12, 2, "ex5 m")
egal(5.00e-2 * 249.6, 12.5, 1, "ex5 t")
egal(3.12 / 0.2500, 12.5, 1, "ex5 t bis")
# ex6
egal(0.200 / 2.00e-2, 10, 0, "ex6 F")
egal(100.0 / 10, 10.0, 1, "ex6 V0")
# ex7
egal(4.0 * 5.0 * 2.5, 50, 0, "ex7 V")
nt = 5.0e4 / 24.0
sci(nt, 2.1, m="ex7 n")
egal(0.21 * 2083, 437, 0, "ex7 O2")
egal(0.78 * 2083, 1625, 0, "ex7 N2")
egal(437 * 32.0 / 1000, 14, 0, "ex7 m O2")
egal(1625 * 28.0 / 1000, 46, 0, "ex7 m N2")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "M = ..." in c][0]
ok(code8.splitlines()[5] == "    M = ...", "ex8 ligne 6")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    M = ...", "    M = M + aspirine[el] * M_at[el]"), {})
ok(s.getvalue().strip() == "180.0 0.002778", f"ex8 sortie {s.getvalue()!r}")
ok("`180.0 0.002778`" in EXOS and "    M = M + aspirine[el] * M_at[el]\n" in EXOS, "ex8 texte")
sci(0.500 / 180.0, 2.78, 3, "ex8 n")
sci(2.78e-3 * NA, 1.67, 3, "ex8 N")
# ex9
sci(0.180 / 24.0, 7.5, m="ex9 A")
sci(0.33 / 44.0, 7.5, m="ex9 B")
# ex10
egal(1000 * 0.009, 9.0, 1, "ex10 t")
egal(9.0 / 58.5, 0.154, 3, "ex10 c")
egal(9.0 * 0.500, 4.5, 1, "ex10 m")
sci(4.5 / 58.5, 7.7, m="ex10 n")
sci(7.7e-2 * NA, 4.6, m="ex10 N")
# ex11
egal(8 * 12.0 + 10 * 1.0 + 4 * 14.0 + 2 * 16.0, 194.0, 1, "ex11 M")
sci(0.080 / 194.0, 4.1, m="ex11 n")
sci(4.12e-4 / 0.250, 1.6, m="ex11 c")
egal(0.080 / 0.250, 0.32, 2, "ex11 t")
egal(400 / 80, 5, 0, "ex11 adulte")
egal(3 * 50 / 80, 1.9, 1, "ex11 ado")
# ex12
egal(4 * 12.0 + 10 * 1.0, 58.0, 1, "ex12 M")
egal(13000 / 58.0, 224, 0, "ex12 n")
sci(224 * 24.0, 5.4, m="ex12 V")
egal(58.0 / 24.0, 2.4, 1, "ex12 butane")
egal(29 / 24.0, 1.2, 1, "ex12 air")

# =================================================================== refonte du 2026-11-12
# cours
sci(0.050 / 18.0, 2.78, 3, "cours goutte n")
sci(0.050 / 18.0 * NA, 1.67, 3, "cours goutte N")
egal(6 * 12.0 + 8 * 1.0 + 6 * 16.0, 176.0, 1, "cours vitamine C")
egal(1.00 * 10.0 / 18.0, 0.556, 3, "cours eau 10 mL")
egal(0.500 / 2.50e-2, 20, 0, "cours F 20")
egal(100.0 / 20, 5.00, 2, "cours V0 5 mL")
sci(6.3 / 63.5, 9.9, m="cours cuivre")
sci(3.7 / 65.4, 5.7, m="cours zinc")
sci(1.0 / 24.0, 4.2, m="cours air n")
sci(0.21 * 4.17e-2, 8.8, m="cours air O2")
# exercices
egal(72.0 + 12.0 + 96.0, 180.0, 1, "ex1 glucose détail")
egal(2.92e-2 / 0.200, 0.146, 3, "ex2 c")
egal(12 * 2.92e-2, 0.35, 2, "ex2 mol C")
egal(1.0 / 4.0, 0.25, 2, "ex3 n 1 g")
egal(0.25 * 24.0, 6.0, 1, "ex3 V")
egal(0.79 * 25.0, 19.75, 2, "ex4 19,75")
egal(46.0 / 0.79, 58, 0, "ex4 V 1 mol")
egal(2.00e-2 * 0.1000 * 1e3, 2.00, 2, "ex6 n mmol")
egal(2.00e-3 * 58.5, 0.117, 3, "ex6 m")
egal(5.0e4 / 24.0, 2083, 0, "ex7 2083")
egal(2083 * 29 / 1000, 60, 0, "ex7 masse air")
egal(108 + 8 + 64, 180, 0, "ex8 détail")
egal(8 * 12.0 + 9 * 1.0 + 14.0 + 2 * 16.0, 151.0, 1, "ex8 paracétamol")
sci(7.5e-3 * NA, 4.5, m="ex9 N")
egal(96.0 + 10.0 + 56.0 + 32.0, 194.0, 1, "ex11 détail")
egal(4.12e-4 / 0.250 * 194.0, 0.32, 2, "ex11 contrôle t")
sci(4.12e-4 * NA, 2.5, m="ex11 N")
egal(5.4e3 / 30, 180, 0, "ex12 deux cents fois")
egal(1000 * 0.018, 18, 0, "ex12 18 L")
egal(18 / 24.0, 0.75, 2, "ex12 0,75 mol")
egal(0.75 * 58.0, 44, 0, "ex12 44 g")
egal(63.5 + 32.1 + 4 * 16.0 + 5 * 18.0, 249.6, 1, "cours hydraté")
egal(50 / 180.0, 0.28, 2, "cours glucose")
egal(0.146 * 342.0, 50, 0, "ex2 50 g/L")
egal(0.208 * 29, 6.0, 1, "ex3 air déplacé")
egal(0.43 * 24.0, 10, 0, "ex4 10 L")
egal(10.3e3 / 25, 412, 0, "ex4 400 fois")
egal(0.200 * 10.0, 2.00, 2, "ex6 c0V0")
egal(0.0200 * 100.0, 2.00, 2, "ex6 c1V1")
sci(2083 * NA, 1.3, m="ex7 molécules")
egal(437 + 1625, 2062, 0, "ex7 somme")
egal((2083 - 2062) / 2083 * 100, 1, 0, "ex7 1 %")
egal(46 / 60 * 100, 77, 0, "ex7 trois quarts")
egal(0.154 * 58.5, 9.0, 1, "ex10 contrôle t")
sci(0.154 * 0.500, 7.7, m="ex10 contrôle n")
egal(400 / 150, 2.7, 1, "ex11 deux fois")
egal(44 / 13000 * 100, 0.3, 1, "ex12 0,3 %")
egal(32.1 / 96.1 * 3, 1.0, 1, "ex1 un tiers")
sci(22 * 1.76e22, 3.9, m="ex2 H")
egal(44.0 / 24.0, 1.8, 1, "ex3 1,8 g")
egal(4.0 / 24.0, 0.17, 2, "ex3 0,17 g")
egal(1 / 0.43, 2.3, 1, "ex4 2,3")
egal(58 / 25, 2.3, 1, "ex4 2,3 bis")
egal(9 * 12.0 + 8 * 1.0, 116.0, 1, "ex8 116")
egal(1000 - 9, 991, 0, "ex10 eau")
egal(13 / 0.58, 22, 0, "ex12 22 L")

# chaque exercice : questions numérotées = sections du corrigé, chaque section complète
for bloc in EXOS.split("\n===\n"):
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\S+)", bloc).group(1)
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
        ok("::: attention Erreur fréquente" in sec, f"{ident} Q{k} sans erreur fréquente (mise à niveau du 20/11)")

# mise à niveau du 2026-11-20 : un schéma dans chaque énoncé et un dans chaque corrigé
for bloc in EXOS.split("\n===\n"):
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\S+)", bloc).group(1)
    ok("[IMAGE_1]" in bloc.split("Étapes:")[0], f"{ident} : énoncé sans schéma")
    ok("[IMAGE_2]" in bloc.split("Étapes:")[1].split("Solution:")[0], f"{ident} : corrigé sans schéma")
ok("Erreur fréquente\nErreur fréquente" not in EXOS and "::: attention\nErreur fréquente :" not in EXOS, "format des erreurs fréquentes")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Composition d’un système chimique" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_480.txt').read_text(encoding='utf-8')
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
