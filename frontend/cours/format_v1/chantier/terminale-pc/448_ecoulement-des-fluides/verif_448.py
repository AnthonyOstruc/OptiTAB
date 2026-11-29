# -*- coding: utf-8 -*-
"""Vérification de la notion 448 « Écoulement des fluides » : tous les calculs refaits (poussée, débits,
Bernoulli, Torricelli, Venturi, Pitot, montgolfière), programme à compléter exécuté et comparé à la durée
exacte, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_449.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_387.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
g = 9.81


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
egal(1000 * 1.0e-3 * g, 9.8, 1, "cours bois")
# ex1
egal(1000 * g * 0.10, 981, 0, "ex1 Δp")
egal(981 * 0.010, 9.81, 2, "ex1 force")
# ex2
egal(0.060 * g, 0.59, 2, "ex2 poussée")
egal(0.060 / 1000 * 1e6, 60, 0, "ex2 volume cm3")
egal(1000 / 60, 16.7, 1, "ex2 masse volumique")
# ex3
S1 = pi * 0.01 ** 2
sci(S1, 3.14, 3, "ex3 S1")
sci(S1 * 1.0, 3.1, m="ex3 débit")
egal(S1 * 1000, 0.31, 2, "ex3 L/s")
egal((20 / 5.0) ** 2, 16, 0, "ex3 v2")
egal(10e-3 / S1, 32, 0, "ex3 durée")
# ex4
egal(0.50 * 4.0, 2.0, 1, "ex4 v2")
dP = 0.5 * 1000 * (2.0 ** 2 - 0.5 ** 2)
egal(dP, 1875, 0, "ex4 ΔP")
sci(dP, 1.9, m="ex4 ΔP arrondi")
egal(dP / (1000 * g), 0.19, 2, "ex4 Δh")
# ex5
v5 = sqrt(2 * g * 0.80)
egal(v5, 4.0, 1, "ex5 v")
egal(v5, 3.96, 2, "ex5 v 2 décimales")
sci(pi * 0.005 ** 2 * v5, 3.1, m="ex5 débit")
# ex6
egal(1.20 * 5.0 * g, 58.9, 1, "ex6 Π")
egal(0.17 * 5.0, 0.85, 2, "ex6 masse hélium")
egal(2.85 * g, 28.0, 1, "ex6 P")
egal((58.86 - 27.96) / 2.85, 11, 0, "ex6 a")
# ex7
egal(0.30 * 4, 1.2, 1, "ex7 v2")
egal(0.5 * 1060 * (1.2 ** 2 - 0.30 ** 2), 716, 0, "ex7 ΔP")
egal(716 / 133, 5.4, 1, "ex7 mmHg")

# ex8 (programme)
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
code8 = blocs[0]
ok(code8.splitlines()[6] == "    h = ...", "ex8 ligne 7")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    h = ...", "    h = h - s / S * v * dt"), {})
ok(s.getvalue().strip() == "1125", f"ex8 affichage {s.getvalue()!r}")
ok("`1125`" in EXOS and "    h = h - s / S * v * dt\n" in EXOS, "ex8 texte")
Texact = 0.50 / 2.0e-4 * sqrt(2 * 1.0 / g)
egal(Texact, 1129, 0, "ex8 durée exacte")
egal(sqrt(2 / g), 0.452, 3, "ex8 racine")
ok(abs(1125 - Texact) / Texact < 0.01, "ex8 écart < 1 %")
egal(1125 / 60, 19, 0, "ex8 minutes")
# ex9
egal(1000 * g * 0.100, 981, 0, "ex9 ΔP")
v1 = sqrt(981 / 7500)
egal(v1, 0.362, 3, "ex9 v1")
sci(12e-4 * v1, 4.3, m="ex9 débit")
egal(12e-4 * v1 * 1000, 0.43, 2, "ex9 L/s")
egal(10 / (12e-4 * v1 * 1000), 23, 0, "ex9 10 L")
# ex10
sci(1.013e5 + 1000 * g * 30, 3.96, 3, "ex10 p")
egal(sqrt(2 * g * 30), 24, 0, "ex10 v")
# ex11
v11 = sqrt(2 * 12e3 / 0.41)
egal(v11, 242, 0, "ex11 v")
egal(v11 * 3.6, 871, 0, "ex11 km/h (≈ 870)")
v11b = sqrt(24e3 / 1.225)
egal(v11b, 140, 0, "ex11 v sol")
egal(v11b * 3.6, 504, 0, "ex11 km/h sol (≈ 500)")
# ex12
ri = 1.225 * 288 / 373
egal(ri, 0.946, 3, "ex12 ρ int")
sci(1.225 * 2500 * g, 3.00, 3, "ex12 Π")
egal((1.225 - ri) * 2500, 698, 0, "ex12 masse soulevable")
sci((698 - 500) * g, 1.9, m="ex12 force nette")
egal(500 + ri * 2500, 2865, 0, "ex12 masse totale")
egal(ri * 2500, 2365, 0, "ex12 air chaud")
egal(1940 / 2865, 0.68, 2, "ex12 a")

# =================================================================== refonte du 2026-11-11 : cours
egal(917 / 1025, 0.89, 2, "cours iceberg")
egal((20 / 0.40) ** 2, 2500, 0, "cours seringue sections")
egal(1.0e-2 * 2500, 25, 0, "cours seringue v")
egal(25 * 3.6, 90, 0, "cours seringue km/h")
egal(0.40 * 10 / 2.5, 1.6, 1, "cours Venturi v2")
sci(500 * (1.6 ** 2 - 0.40 ** 2), 1.2, m="cours Venturi Δp")
egal(1200 / (1000 * g), 0.12, 2, "cours Venturi Δh")
egal(sqrt(2 * g * 1.25), 5.0, 1, "cours Torricelli")

# =================================================================== refonte : exercices
egal(600 * 1.0e-3 * g, 5.9, 1, "ex1 poids du bois")
egal(10 * 600 / 1000, 6.0, 1, "ex1 hauteur immergée")
egal(1000 / 19.3, 51.8, 1, "ex2 volume or pur")
egal((1000 - 1000 / 19.3) / 1000, 0.948, 3, "ex2 indication or pur")
egal(1000 * S1, 0.31, 2, "ex3 débit massique")
egal(16 ** 2 / (2 * g), 13, 0, "ex3 hauteur du jet")
egal(4.0e-4 * 0.50 * 1000, 0.20, 2, "ex4 débit L/s")
egal(2.0 ** 2 - 0.5 ** 2, 3.75, 2, "ex4 v2² − v1²")
egal((2.0 - 0.5) ** 2, 2.25, 2, "ex4 piège")
egal(pi * 0.005 ** 2 * v5 * 60000, 19, 0, "ex5 19 L/min")
t5 = sqrt(2 * 0.50 / g)
egal(t5, 0.32, 2, "ex5 durée de chute")
egal(t5, 0.319, 3, "ex5 durée 3 déc")
egal(v5 * t5, 1.3, 1, "ex5 portée")
egal(1.20 * 5.0, 6.0, 1, "ex6 masse max totale")
egal(1.20 * 5.0 - 0.85, 5.2, 1, "ex6 charge utile")
egal(2.0 + 0.85, 2.85, 2, "ex6 masse totale")
egal(58.9 / 28.0, 2.1, 1, "ex6 rapport Π/P")
sci(pi * 3.0e-3 ** 2 * 0.30, 8.5, m="ex7 débit")
egal(pi * 3.0e-3 ** 2 * 0.30 * 1000 * 60, 0.51, 2, "ex7 L/min")
egal((1129 - 1125) / 1129 * 100, 0.4, 1, "ex8 écart 0,4 %")
egal(sqrt(0.5), 0.707, 3, "ex8 racine de 0,5")
egal(Texact * (1 - sqrt(0.5)), 331, 0, "ex8 moitié")
egal(1 - sqrt(0.5), 0.293, 3, "ex8 facteur")
egal(Texact - Texact * (1 - sqrt(0.5)), 798, 0, "ex8 seconde moitié (≈ 800)")
egal(4 * 10.0, 40, 0, "ex9 débit doublé")
egal(12 / 3.0, 4, 0, "ex9 rapport des sections")
egal(2.0e5 / (1000 * g), 20.4, 1, "ex10 hauteur minimale")
egal(1000 * g * 10 / 1e5, 0.98, 2, "ex10 10 m ≈ 1 bar")
egal(0.5 * 1.225 * 80 ** 2, 3920, 0, "ex11 Δp décollage")
sci(0.5 * 1.225 * 80 ** 2, 3.9, m="ex11 Δp arrondi")
egal(0.5 * 1.225 * 80 ** 2 / 1.013e5 * 100, 4, 0, "ex11 4 %")
egal(sqrt(3), 1.7, 1, "ex11 racine de 3")
egal(1.225 - 500 / 2500, 1.025, 3, "ex12 ρ limite")
egal(288 * 1.225 / 1.025, 344, 0, "ex12 T limite")
egal(288 * 1.225 / 1.025 - 273, 71, 0, "ex12 θ limite")
egal(1.225 * 2500 * g / 1e4, 3.00, 2, "ex12 Π (contrôle)")
# compléments
egal(30 / 2500, 0.012, 3, "cours rocher V")
egal(30 * g, 294, 0, "cours rocher P")
egal(1000 * 0.012 * g, 118, 0, "cours rocher Π")
egal(30 * g - 1000 * 0.012 * g, 177, 0, "cours poids apparent")
egal((30 * g - 1000 * 0.012 * g) / g, 18, 0, "cours 18 kg")
sci(1000 * g * 12, 1.2, m="cours immeuble")
ok(981 / 1.013e5 < 0.01, "ex1 moins de 1 %")
egal(1000 / 19.3, 52, 0, "ex2 52 cm3")
egal(sqrt(2 * g * 0.20), 2.0, 1, "ex5 jet à 20 cm")
egal(2.0e-4 / 0.50 * sqrt(2 * g * 1.0) * 1000, 1.8, 1, "ex8 1,8 mm/s")
sci(1000 * g * 30, 2.94, 3, "ex10 surpression")
egal(sqrt(1000), 32, 0, "ex11 facteur 32")
egal(1.225 * 288 / 273, 1.29, 2, "ex12 air à 0 °C")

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
from math import sqrt as _sq  # noqa: E402
H5 = 1.30
egal(2 * _sq((H5 - 0.65) * 0.65), 1.30, 2, "ex5 portée maximale")
egal(2 * _sq((H5 - 0.30) * 0.30), 1.10, 2, "ex5 trou à 0,30 m")
egal(2 * _sq((H5 - 1.00) * 1.00), 1.10, 2, "ex5 trou à 1,00 m")
egal(2 * _sq((H5 - 0.50) * 0.50), 1.3, 1, "ex5 cohérence avec la question 5")
egal(_sq(2 * 9.81 * (H5 - 0.50)) * _sq(2 * 0.50 / 9.81), 1.265, 3, "ex5 portée par v t")
# erreurs fréquentes chiffrées
egal(1875 / 1000, 1.9, 1, "ex4 oubli de g")
egal(2 / 9.81, 0.204, 3, "ex8 2h/g")
egal(_sq(2 / 9.81), 0.452, 3, "ex8 racine")
egal(344 - 273, 71, 0, "ex12 conversion en Celsius")
# figures
egal(30 * 9.81 - 1000 * 0.012 * 9.81, 177, 0, "cours poids apparent du rocher (figure)")
egal((20 / 5.0) ** 2, 16, 0, "ex3 rapport des sections")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Écoulement des fluides" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_449.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_449.txt').read_text(encoding='utf-8')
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

_ok("16 m/s" not in FMR.FIGURES["en3_buse"] and "1{,}2" not in FMR.FIGURES["en7_artere"] and "24" not in FMR.FIGURES["en10_chateau"], "énoncés sans les résultats")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
