# -*- coding: utf-8 -*-
"""Vérification de la notion 453 « Diffraction et interférences » : tous les calculs refaits (angle de
diffraction, tache centrale, différences de marche, interfranges, lumière blanche, incertitude, houle,
enceintes), programmes exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_454.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_392.txt").read_text(encoding="utf-8")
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
# cours
sci(633e-9 / 0.10e-3, 6.3, m="cours θ")
egal(2 * 2.0 * 633e-9 / 0.10e-3 * 100, 2.5, 1, "cours L cm")
sci(532e-9 * 1.5 / 0.20e-3, 4.0, m="cours i")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
sortie = s.getvalue().strip()
ok(sortie == "0 2.0\n1.57 1.41\n3.14 0.0", f"cours programme : {sortie!r}")
ok("```console\n" + sortie + "\n```" in COURS, "console du cours")
# ex1
egal(30 / 20, 1.5, 1, "ex1 port")
egal(0.90 / 0.68, 1.3, 1, "ex1 porte")
sci(0.90 / 600e-9, 1.5, m="ex1 lumière")
# ex2
sci(650e-9 / 0.10e-3, 6.5, m="ex2 θ")
sci(2 * 2.0 * 6.5e-3, 2.6, m="ex2 L")
egal(2.6 / 2, 1.3, 1, "ex2 fente double")
# ex3
egal(340 / 850, 0.40, 2, "ex3 λ")
egal(0.80 / 0.40, 2, 0, "ex3 M")
egal(0.60 / 0.40, 1.5, 1, "ex3 N")
# ex4
for a, L in zip([40, 60, 80, 100, 120], [40.0, 26.5, 20.0, 16.0, 13.3]):
    ok(abs(2 * 532e-9 * 1.50 / (a * 1e-6) * 1000 - L) < 0.2, f"ex4 mesure {a}")
for a, v in zip([40, 60, 80, 100], [2.50, 1.67, 1.25, 1.00]):
    egal(1 / (a * 1e-6) / 1e4, v, 2, f"ex4 1/a {a}")
egal(1 / 120e-6 / 1e3, 8.33, 2, "ex4 1/a 120")
egal(40.0e-3 / 2.5e4 * 1e6, 1.6, 1, "ex4 pente")
sci(1.6e-6 / (2 * 1.50), 5.3, m="ex4 λ")
egal(abs(530 - 532) / 532 * 100, 0.4, 1, "ex4 écart")
# ex5
sci(2 * 650e-9 * 2.00 / 2.6e-2, 1.0, m="ex5 a")
# ex6
sci(633e-9 * 2.0 / 0.25e-3, 5.1, m="ex6 i")
egal(10 * 633e-9 * 2.0 / 0.25e-3 * 1000, 50.6, 1, "ex6 10 i")
egal(532e-9 * 2.0 / 0.25e-3 * 1000, 4.3, 1, "ex6 vert")
egal(2 * 633e-9 * 2.0 / 0.25e-3 * 1000, 10.1, 1, "ex6 b/2")
# ex7
egal(0.30 / 20 * 100, 1.5, 1, "ex7 λ cm")
egal(3.0 / 1.5, 2, 0, "ex7 M")
egal(2.25 / 1.5, 1.5, 1, "ex7 N")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "s = ..." in c][0]
ok(code8.splitlines()[5] == "        s = ...", "ex8 ligne 6")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("        s = ...", "        s = sin(x) + sin(x + phi)"), {})
ok(s.getvalue().strip() == "1.0", f"ex8 sortie {s.getvalue()!r}")
ok("`1.0`" in EXOS and "        s = sin(x) + sin(x + phi)\n" in EXOS, "ex8 texte")
ok(abs(2 * pi * 200 / 600 - 2 * pi / 3) < 1e-12, "ex8 φ")
ok(abs(2 * abs(cos(pi / 3)) - 1) < 1e-12, "ex8 formule")
# ex9
egal(700e-9 * 1.2 / 0.30e-3 * 1000, 2.8, 1, "ex9 rouge")
egal(400e-9 * 1.2 / 0.30e-3 * 1000, 1.6, 1, "ex9 violet")
egal(4 * 2.8, 11.2, 1, "ex9 coïncidence R")
egal(7 * 1.6, 11.2, 1, "ex9 coïncidence V")
# ex10
lam = 4.75e-3 * 0.200e-3 / 1.80
egal(lam * 1e9, 528, 0, "ex10 λ")
egal(0.05 / 4.75, 0.011, 3, "ex10 u(i)/i")
egal(0.005 / 0.200, 0.025, 3, "ex10 u(b)/b")
egal(0.01 / 1.80, 0.006, 3, "ex10 u(D)/D")
rel = sqrt((0.05 / 4.75) ** 2 + 0.025 ** 2 + (0.01 / 1.80) ** 2)
egal(rel, 0.028, 3, "ex10 relative")
egal(rel * lam * 1e9, 15, 0, "ex10 u(λ)")
ok(abs(532 - 528) <= 15, "ex10 compatible vert")
# ex11
egal(12 * 8.0, 96, 0, "ex11 λ")
egal(96 / 120, 0.80, 2, "ex11 θ")
egal(0.80 * 180 / pi, 46, 0, "ex11 degrés")
egal(96 / 60, 1.6, 1, "ex11 θ'")
# ex12
egal(340 / 680, 0.50, 2, "ex12 λ")
egal(0.50 * 6.0 / 1.5, 2.0, 1, "ex12 λD/b")

# =================================================================== refonte du 2026-11-12
egal(340 / 500, 0.68, 2, "cours son 500 Hz")
sci(0.9 / 0.6e-6, 1.5, m="cours porte")
sci(2 * 650e-9 * 2.50 / 3.25e-2, 1.0, m="cours fil")
egal(340 / 1700, 0.20, 2, "cours 1 700 Hz")
egal(0.50 / 0.20, 2.5, 1, "cours δ/λ")
egal(0.90 / 0.034, 26, 0, "ex1 son aigu")
egal(6.5e-3 * 180 / pi, 0.37, 2, "ex2 degrés")
egal(2 * 3.0 * 6.5e-3 * 100, 3.9, 1, "ex2 écran 3 m")
egal(0.10 / 0.40, 0.25, 2, "ex3 P")
egal(2 * 532e-9 * 1.50 / 50e-6 * 1000, 32, 0, "ex4 50 µm")
egal(2 * 532e-9 * 2.00 / 1.0e-4 * 100, 2.1, 1, "ex5 vert")
egal(2.5 * 633e-9 * 2.0 / 0.25e-3 * 1000, 12.7, 1, "ex6 3e frange sombre")
egal(0.5 / 50 * 100, 1, 0, "ex6 1 %")
egal(0.5 / 5 * 100, 10, 0, "ex6 10 %")
egal(0.30 / 40 * 100, 0.75, 2, "ex7 λ'")
egal(3.0 / 0.75, 4, 0, "ex7 M'")
egal(2.25 / 0.75, 3, 0, "ex7 N'")
ok(abs(2 * pi * 300 / 600 - pi) < 1e-12, "ex8 δ = 300 nm")
egal(550e-9 * 1.2 / 0.30e-3 * 1000, 2.2, 1, "ex9 vert")
rel2 = sqrt((0.05 / 4.75) ** 2 + (0.001 / 0.200) ** 2 + (0.01 / 1.80) ** 2)
egal(rel2, 0.013, 3, "ex10 relative 2")
egal(rel2 * lam * 1e9, 7, 0, "ex10 u(λ) 2")
egal(0.05 / 4.75, 0.0105, 4, "ex10 0,0105")
egal(0.01 / 1.80, 0.0056, 4, "ex10 0,0056")
egal(528 - 15, 513, 0, "ex10 borne basse")
egal(528 + 15, 543, 0, "ex10 borne haute")
egal(30 / 120, 0.25, 2, "ex11 houle courte")
egal(0.25 * 180 / pi, 14, 0, "ex11 14°")
egal(340 / 340 * 6.0 / 1.5, 4.0, 1, "ex12 λD/b 340 Hz")
egal(0.5 * 4.0, 2.0, 1, "ex12 premier minimum")
egal(3.0e8 / 2.4e9, 0.125, 3, "cours Wi-Fi λ")
egal(6.25 / 12.5, 0.5, 1, "cours Wi-Fi rapport")
sci(100 * 600e-9, 6.0, m="ex1 60 µm")
sci(2 * 405e-9 * 2.0 / 0.10e-3, 1.6, m="ex2 bleu")
egal(1.00 / 0.40, 2.5, 1, "ex3 Q")
sci(2 * 532e-9 * 1.50, 1.60, 3, "ex4 pente attendue")
egal(2 * 650e-9 * 2.00 / 50e-6 * 100, 5.2, 1, "ex5 fil 50 µm")
egal(15 / (633e-9 * 2.0 / 0.25e-3 * 1000), 2.96, 2, "ex6 k max")
egal(1.5 / 2, 0.75, 2, "ex7 λ/2")
egal(2 * abs(cos(pi / 4)), 1.41, 2, "ex8 quadrature")
egal(0.5 * 2.8, 1.4, 1, "ex9 sombre rouge")
egal(1.4 / 1.6, 0.88, 2, "ex9 0,88")
rel3 = sqrt((0.05 / 4.75 / 2) ** 2 + 0.025 ** 2 + (0.01 / 1.80) ** 2)
egal(rel3, 0.026, 3, "ex10 vingt interfranges")
egal(rel3 * lam * 1e9, 14, 0, "ex10 u 14 nm")
egal(0.05 / 4.75 / 2, 0.0053, 4, "ex10 0,0053")
egal(96 / 0.1, 960, 0, "ex11 passe 960 m")
egal(4.4e-3 * 0.30e-3 / 2.0 * 1e9, 660, 0, "cours lecture franges")
ok(abs(__import__("math").tan(0.17) / 0.17 - 1) < 0.011, "cours 1 % à 0,17 rad")
ok(abs(__import__("math").tan(6.3e-3) / 6.3e-3 - 1) < 1e-4, "cours 0,01 %")
egal(0.17 * 180 / pi, 10, 0, "cours 10°")
egal(120 / 96, 1.25, 2, "ex11 1,25")
egal(532 / 633, 0.84, 2, "ex6 0,84")
egal(abs(528 - 532) / 15, 0.3, 1, "ex10 écart normalisé")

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
from math import degrees as _deg
# cours : franges dans la tache de diffraction
Lc = 2 * 650e-9 * 2.0 / 0.10e-3
ic = 650e-9 * 2.0 / 0.40e-3
egal(Lc * 1e3, 26, 0, "cours exemple L")
egal(ic * 1e3, 3.25, 2, "cours exemple i")
egal(Lc / ic, 8, 0, "cours exemple L/i = 2b/a")
ok(max(k for k in range(10) if k * ic < Lc / 2 - 1e-9) == 3, "cours exemple : franges k de -3 à 3")
ok("combien de franges dans la tache de diffraction" in COURS, "cours : exemple résolu des franges dans la tache")
# ex6 (6070) question 8
L8 = 2 * 633e-9 * 2.0 / 50e-6
i8 = 633e-9 * 2.0 / 0.25e-3
egal(L8 * 1e3, 50.6, 1, "6070 Q8 tache")
egal(L8 / i8, 10, 0, "6070 Q8 rapport")
ok(sum(1 for k in range(-10, 11) if abs(k * i8) < L8 / 2 - 1e-9) == 9, "6070 Q8 neuf franges")
# ex1 (6065) figure des rapports
egal(30 / 20, 1.5, 1, "6065 houle")
egal(0.90 / 0.68, 1.3, 1, "6065 son grave")
egal(0.90 / 0.034, 26, 0, "6065 son aigu")
egal(0.90 / 600e-9 / 1e6, 1.5, 1, "6065 lumière")
# ex11 (6075) figure de la houle
egal(_deg(96 / 120), 46, 0, "6075 angle 96 m")
egal(_deg(30 / 120), 14, 0, "6075 angle 30 m")
# erreurs fréquentes remises à la bonne question
for eid, q, mot in ((6069, 2, "cent fois trop petit"), (6073, 2, "elle est blanche"), (6074, 2, "plus petit que la somme")):
    b = EXOS[EXOS.index("Id: %d" % eid):]
    b = b[:b.index("\n===")] if "\n===" in b else b
    qq = b[b.index("## Question %d :" % q):]
    qq = qq[:qq.index("## Question %d :" % (q + 1))]
    ok(mot in qq, "%d : erreur fréquente à la question %d" % (eid, q))

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Diffraction et interférences" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_454.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_454.txt').read_text(encoding='utf-8')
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

for _n in ("en2_fente", "en5_cheveu", "en6_young"):
    _ok("fill[laser]" not in FMR.FIGURES[_n] and "theta" not in FMR.FIGURES[_n], "énoncé sans la figure observée : " + _n)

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
_COURS = (_ICI / 'cours_454.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_b = [x for x in _EX.split("\n===\n") if "Id: 6070" in x][0]
_ok("Établir l’expression de l’interfrange" in _b and "x_k = \\dfrac{k\\,\\lambda\\,D}{b}" in _b, "ex. 6 : l’interfrange est établi (capacité exigible)")
_ok(abs(633e-9 * 2.0 / 0.25e-3 - 5.06e-3) < 1e-5, "ex. 6 : i = 5,1 mm")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
