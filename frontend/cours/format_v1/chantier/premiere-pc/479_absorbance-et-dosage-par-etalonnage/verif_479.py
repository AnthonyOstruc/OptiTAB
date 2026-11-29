# -*- coding: utf-8 -*-
"""Vérification de la notion 479 « Absorbance et dosage par étalonnage » (Première) : loi de Beer-Lambert,
gammes d'étalonnage, dosages spectrophotométriques et conductimétriques ; programmes exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from math import log10
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_481.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_419.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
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


# ---------------------------------------------------------------- cours
egal(2.3e3 * 1.0 * 1.5e-4, 0.35, 2, "cours permanganate A")
egal(0.69 / 300 * 1e3, 2.3, 1, "cours k")
for c, a in [(50, 0.12), (100, 0.23), (200, 0.46), (300, 0.69)]:
    egal(0.0023 * c, a, 2, f"cours point {c}")
egal(0.35 / 0.0023, 152, 0, "cours inconnue")
ok(abs(10 ** -1 - 0.1) < 1e-12 and abs(10 ** -2 - 0.01) < 1e-12, "cours A=1 et A=2")
egal(0.315 / 0.126, 2.5, 1, "cours sel c")
egal(2.5e-3 * 58.5, 0.15, 2, "cours sel t")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "50 10.0\n100 20.0\n200 40.0\n300 60.0", f"cours programme : {s.getvalue()!r}")
ok("```console\n50 10.0\n100 20.0\n200 40.0\n300 60.0\n```" in COURS, "console du cours")
# ---------------------------------------------------------------- ex1 à ex3
egal(2.3e3 * 1.00 * 2.0e-4, 0.46, 2, "ex2 A")
sci(0.69 / 2.3e3, 3.0, m="ex2 c")
egal(0.69 / 0.46, 1.5, 1, "ex2 1,5")
egal(2.3e3 * 2.00 * 2.0e-4, 0.92, 2, "ex2 cuve 2 cm")
ok(390 < 10 ** 2.6 < 410, "ex2 un quatre-centième")
egal(2.6 / 4, 0.65, 2, "ex2 dilution")
for c, v in [(1.0e-4, 5.0), (2.0e-4, 10.0), (4.0e-4, 20.0), (6.0e-4, 30.0)]:
    egal(c * 50.0 / 1.00e-3, v, 1, f"ex3 V0 {c}")
# ---------------------------------------------------------------- ex4 tartrazine
P4 = [(10, 0.27), (20, 0.54), (30, 0.80), (40, 1.07), (50, 1.34)]
for c, a in P4:
    ok(abs(a / c - 0.0268) < 0.0004, f"ex4 quotient {c}")
egal(0.80 / 30, 0.0267, 4, "ex4 0,0267")
egal(1.07 / 40, 0.0268, 4, "ex4 0,0268")
egal(1.34 / 50, 0.0268, 4, "ex4 k")
egal(0.67 / 0.0268, 25.0, 1, "ex4 c dilué")
egal(5 * 25.0, 125, 0, "ex4 sirop")
egal(1.25e-4 * 534.4 * 1e3, 67, 0, "ex4 mg/L")
# ---------------------------------------------------------------- ex5
egal(0.59 - 0.05, 0.54, 2, "ex5 blanc")
egal((0.59 - 0.54) / 0.54 * 100, 9, 0, "ex5 9 %")
egal(2.68e4 * 1.00 * 2.0e-5, 0.54, 2, "ex5 A 430")
egal(6.0e3 * 1.00 * 2.0e-5, 0.12, 2, "ex5 A 480")
egal(0.536 / 0.12, 4.5, 1, "ex5 4,5 fois")
egal(0.01 / 0.536 * 100, 1.9, 1, "ex5 1,9 %")
egal(0.01 / 0.12 * 100, 8.3, 1, "ex5 8,3 %")
# ---------------------------------------------------------------- ex6
for c, a, q in [(0.10, 0.12, 1.2), (0.20, 0.24, 1.2), (0.40, 0.48, 1.2), (0.80, 0.95, 1.19), (1.60, 1.62, 1.01)]:
    egal(a / c, q, 2 if q in (1.19, 1.01) else 1, f"ex6 quotient {c}")
egal((1.2 - 1.62 / 1.60) / 1.2 * 100, 16, 0, "ex6 16 %")
egal(1.2 * 1.60, 1.9, 1, "ex6 1,9")
egal(2.3 / 4, 0.6, 1, "ex6 dilution")
# ---------------------------------------------------------------- ex7 bouillon
S7 = [(1.0, 0.126), (2.0, 0.251), (3.0, 0.378), (4.0, 0.503), (5.0, 0.629)]
for c, s_ in S7:
    ok(abs(0.1257 * c - s_) < 0.002, f"ex7 étalon {c}")
egal(0.629 / 5.0, 0.126, 3, "ex7 k")
egal(0.440 / 0.1257, 3.50, 2, "ex7 c dilué")
egal(50 * 3.50, 175, 0, "ex7 bouillon")
egal(0.175 * 58.5, 10.2, 1, "ex7 t")
egal(10.24 * 0.250, 2.6, 1, "ex7 bol")
# ---------------------------------------------------------------- ex8 Python
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "den = ..." in c][0]
ok(code8.splitlines()[5] == "    den = ...", "ex8 ligne 6")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    den = ...", "    den = den + c[i] ** 2"), {})
ok(s.getvalue().strip() == "0.02678 25.0", f"ex8 sortie {s.getvalue()!r}")
ok("`0.02678 25.0`" in EXOS and "    den = den + c[i] ** 2\n" in EXOS, "ex8 texte")
k8 = sum(c * a for c, a in P4) / sum(c * c for c, _ in P4)
ok(max(abs(a - k8 * c) for c, a in P4) < 0.005, "ex8 écarts < 0,005")
egal(0.27 - k8 * 10, 0.002, 3, "ex8 écart 10")
egal(0.80 - k8 * 30, -0.003, 3, "ex8 écart 30")
# ---------------------------------------------------------------- ex9 diiode
for c, a in [(0.2, 0.15), (0.4, 0.30), (0.6, 0.45), (0.8, 0.60), (1.0, 0.75)]:
    egal(a / c, 0.75, 2, f"ex9 quotient {c}")
sci(10 / 253.8, 3.9, m="ex9 attendu")
egal(0.75 * 39, 29, 0, "ex9 A attendu")
egal(0.30 / 0.75, 0.40, 2, "ex9 c dilué")
egal(100 * 0.40, 40, 0, "ex9 c")
egal(4.0e-2 * 253.8, 10.2, 1, "ex9 t")
egal((10.152 - 10) / 10 * 100, 1.5, 1, "ex9 écart")
egal(40 * 253.8, 10152, 0, "ex9 absurde")
# ---------------------------------------------------------------- ex10 sérum
egal(9.0 / 58.5, 0.15, 2, "ex10 ordre de grandeur")
egal(0.387 / 0.126, 3.07, 2, "ex10 c dilué 0,126")
egal(0.387 / 0.1257, 3.08, 2, "ex10 c dilué")
egal(50 * 3.08, 154, 0, "ex10 sérum")
egal(0.154 * 58.5, 9.0, 1, "ex10 t")
# ---------------------------------------------------------------- ex11 E133
sci(0.52 / 1.30e5, 4.0, m="ex11 c")
egal(4.0e-6 * 792.8 * 1e3, 3.2, 1, "ex11 mg/L")
egal(3.17 * 0.50, 1.6, 1, "ex11 bouteille")
egal(6 * 50, 300, 0, "ex11 DJA")
ok(185 < 300 / 1.585 < 195, "ex11 bouteilles")
# ---------------------------------------------------------------- ex12 eau de mer
egal(35 / 58.5, 0.6, 1, "ex12 ordre")
egal(0.755 / 0.126, 6.0, 1, "ex12 c dilué")
egal(100 * 6.0, 600, 0, "ex12 c")
egal(0.600 * 58.5, 35.1, 1, "ex12 salinité")

sci(0.65 / 1.30e5, 5.0, m="cours bleu c")
egal(1e-3 / 1e-2, 0.1, 1, "cours 1 mS/cm = 0,1 S/m")
egal(0.46 / 2.3e-3, 200, 0, "cours dilution 200")
egal(10 * 200 / 1000, 2.0, 1, "cours dilution 2,0 mmol")
egal(10 ** -0.46, 0.35, 2, "ex2 un tiers")
egal(2.68e4 / 6.0e3, 4.5, 1, "ex5 rapport ε")
egal(1.2e3 * 1.00 * 0.40e-3, 0.48, 2, "ex6 contrôle")
egal(0.1257 * 175, 22, 0, "ex7 sans dilution")
egal(0.02 / 0.27 * 100, 7, 0, "ex8 7 %")
ok(10 * 0.02 / 5500 / k8 * 100 < 0.2, "ex8 0,1 %")
egal(375 / 67, 5.6, 1, "ex4 DJA tartrazine")
egal(35 / 9, 3.9, 1, "ex12 quatre fois")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Absorbance et dosage par étalonnage" in FICHE, "titre fiche")
ok("Titre: Absorbance et dosage par étalonnage" in COURS, "titre cours")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")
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
ok("::: attention\nErreur fréquente :" not in EXOS, "format des erreurs fréquentes")
for t_ in (COURS, FICHE, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large : {ligne}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|to|iff)\b", " x ", s)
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
ok(not larges, "formules trop larges :\n" + "\n".join(larges))


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_481.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_481.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok("Kohlrausch" not in _EX, "niveau Première : la loi de Kohlrausch (Terminale) n’est plus exigée dans les exercices")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
