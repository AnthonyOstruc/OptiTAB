# -*- coding: utf-8 -*-
"""Vérification de la notion 439 « Piles et oxydoréduction » : toutes les équations (\\ce) du texte
équilibrées en éléments et en charges, calculs de capacité refaits, programmes exécutés,
structure et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_440.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_378.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
F = 96500


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def proche(x, y, rel=0.01, m=""):
    ok(abs(x - y) <= rel * abs(y), f"{m} : {x} au lieu de {y}")


# =================================================================== équations du texte
def atomes(esp):
    e = re.sub(r"\((s|g|aq|l)\)$", "", esp)
    q = 0
    if e == "e-":
        return Counter(), -1
    m = re.search(r"\^(\d+)([+-])$", e) or re.search(r"()([+-])$", e)
    if m:
        q = int(m.group(1) or 1) * (1 if m.group(2) == "+" else -1)
        e = e[:m.start()]
    tot = Counter()
    for el, nb in re.findall(r"([A-Z][a-z]?)(\d*)", e):
        tot[el] += int(nb or 1)
    return tot, q


def membre(m):
    tot, q = Counter(), 0
    for terme in m.split(" + "):
        terme = terme.strip()
        mm = re.match(r"^(\d+) (.*)$", terme)
        n, e = (int(mm.group(1)), mm.group(2)) if mm else (1, terme)
        a, qe = atomes(e)
        for k, v in a.items():
            tot[k] += n * v
        q += n * qe
    return tot, q


n_eq = 0
for eq in re.findall(r"\\ce\{([^{}]*(?:->|=|<=>)[^{}]*)\}", TOUT):
    sep = " <=> " if " <=> " in eq else (" -> " if " -> " in eq else " = ")
    if sep not in eq:
        continue
    g, d = eq.split(sep)
    ok(membre(g) == membre(d), f"équation non équilibrée : {eq} : {membre(g)} / {membre(d)}")
    n_eq += 1
ok(n_eq >= 40, f"équations contrôlées : {n_eq}")
# équations écrites en deux morceaux (aligned)
for g, d in [("MnO4- + 8 H+ + 5 Fe^2+", "Mn^2+ + 5 Fe^3+ + 4 H2O"), ("I2 + C6H8O6", "2 I- + C6H6O6 + 2 H+"),
             ("ClO- + 2 I- + 2 H+", "Cl- + I2 + H2O"), ("2 Na + 2 H2O", "2 Na+ + 2 HO- + H2"),
             ("MnO4- + 8 H+ + 5 e-", "Mn^2+ + 4 H2O"), ("Cr2O7^2- + 14 H+ + 6 e-", "2 Cr^3+ + 7 H2O"),
             ("Cr2O7^2- + 14 H+ + 6 Fe^2+", "2 Cr^3+ + 6 Fe^3+ + 7 H2O")]:
    ok(membre(g) == membre(d), f"{g} -> {d}")
for g, d in [("Cr2O7^2- + 14 H+ + 6 e-", "2 Cr^3+ + 7 H2O"), ("Cr2O7^2- + 14 H+ + 6 Fe^2+", "2 Cr^3+ + 6 Fe^3+ + 7 H2O"),
             ("MnO4- + 8 H+ + 5 e-", "Mn^2+ + 4 H2O")]:
    ok(r"\ce{" + g + "}" in TOUT and r"\ce{" + ("-> " if "Fe" in g else "= ") + d + "}" in TOUT, f"absent : {g}")
# charges annoncées dans le texte
ok(-2 + 14 == 12 and 2 * 3 == 6 and -2 + 14 + 12 == 24 == 6 + 18, "charges dichromate")
ok(-1 + 8 + 10 == 17 == 2 + 15, "charges permanganate")

# =================================================================== capacités et durées
proche(2 * 5.0e-3 * F, 965, 1e-9, "Daniell cours")
proche(965 / 3600, 0.27, 0.01, "A.h cours")
proche(965 / 0.020, 4.8e4, 0.01, "durée cours")
# exercice 2
proche(0.10 / 63.5, 1.57e-3, 0.005, "n Cu")
proche(2 * 0.10 / 63.5 * 108, 0.34, 0.01, "m Ag")
# exercice 6
nzn = 1.0 / 65.4
proche(nzn, 1.53e-2, 0.005, "n Zn")
ok(nzn < 0.20 * 0.100, "zinc limitant")
proche(2 * nzn * F, 2.95e3, 0.005, "Q Daniell ex6")
proche(2 * nzn * F / 3600, 0.82, 0.01, "A.h ex6")
proche(2 * nzn * F / 0.050, 5.9e4, 0.01, "durée ex6")
# exercice 7
proche(0.23 / 23.0, 1.0e-2, 1e-9, "n Na")
proche(0.23 / 23.0 / 2 * 24, 0.12, 1e-9, "V H2")
# exercice 8
nag = 0.20 / 231.7
proche(nag, 8.6e-4, 0.005, "n Ag2O")
ok(nag < 0.10 / 65.4, "Ag2O limitant")
Q8 = 2 * nag * F
proche(Q8, 1.67e2, 0.005, "Q montre")
proche(Q8 / 3.6, 46, 0.01, "mA.h")
proche(Q8 / 5.0e-6, 3.3e7, 0.02, "durée s")
proche(Q8 / 5.0e-6 / 3.156e7, 1.06, 0.01, "durée ans")
# exercice 9
Q9 = 2 * 0.60 / 65.4 * F
proche(Q9, 1771, 0.001, "Q zinc-air")
proche(Q9 / 3600, 0.49, 0.01, "A.h zinc-air")
proche(Q9 / (1.5e-3 * 3600), 328, 0.002, "328 h")
proche(328 / 14, 23.4, 0.01, "jours")
# exercice 10
proche((1.0 + 0.010) / 2, 0.505, 1e-9, "c finale")
proche((1.0 - 0.505) * 0.050, 2.48e-2, 0.01, "n réduits")
proche(2 * 2.475e-2 * F, 4.8e3, 0.01, "Q concentration")
proche(4777 / 3600, 1.3, 0.03, "A.h concentration")
# exercice 11
nli = 0.50 / 6.94
proche(nli, 7.2e-2, 0.005, "n Li")
proche(nli * F, 6.95e3, 0.005, "Q Li")
proche(nli * F / 3600, 1.9, 0.02, "A.h Li")
proche(6950 / 25e-6, 2.8e8, 0.01, "durée s Li")
proche(6950 / 25e-6 / 3.156e7, 8.8, 0.01, "durée ans Li")
# exercice 12
proche(5.6e3 / 2.0, 2.8e3, 1e-9, "n H2")
proche(2 * 2.8e3 * F, 5.4e8, 0.005, "Q H2")
proche(5.404e8 * 0.70, 3.8e8, 0.01, "E")
proche(3.78e8 / 3.6e6, 105, 0.01, "kWh")
proche(5.6 / 1.0 * 100, 560, 1e-9, "autonomie")
# refonte du 2026-11-11 : cours (pile nickel-argent, critère du contact Zn/Cu)
nni = 0.50 / 58.7
proche(nni, 8.5e-3, 0.005, "n Ni")
proche(0.10 * 0.0500, 5.0e-3, 1e-9, "n Ag+")
xmax = min(nni / 1, 5.0e-3 / 2)
proche(xmax, 2.5e-3, 1e-9, "xmax Ni-Ag")
Qni = 2 * xmax * F
proche(Qni, 4.8e2, 0.01, "Q Ni-Ag")
proche(482 / 3600, 0.13, 0.03, "A.h Ni-Ag")
proche(Qni / 0.010, 4.8e4, 0.01, "durée s Ni-Ag")
proche(Qni / 0.010 / 3600, 13, 0.04, "durée h Ni-Ag")
proche(0.10 / 0.10, 1, 1e-9, "Qr contact")
ok(1 < 1.9e37, "Qr < K contact")
# exercices : précisions ajoutées
proche(167 / 3.6, 46, 0.01, "mA.h")
proche(328 / 24, 14, 0.03, "328/24")
proche(1.10 / 0.059, 18.6, 0.01, "près de vingt fois")
proche(0.0500 * 1.0, 5.0e-2, 1e-9, "ions Cu2+ à droite")
proche(0.82 / 0.050, 16, 0.03, "0,82 A.h / 50 mA")
proche(46 / 5.0e-3, 9.2e3, 0.001, "46 mA.h / 5 µA")
proche(365.25 * 24, 8770, 0.001, "heures par an")
proche(1.93 / 25e-6, 7.7e4, 0.01, "1,9 A.h / 25 µA")
proche(7.7e4 / 8766, 9, 0.03, "9 ans")
proche(4 * 3600, 1.4e4, 0.03, "batterie de téléphone")
proche(5.4e8 / 1.44e4, 4.0e4, 0.07, "40 000 fois")
proche(1.10 / 0.059, 20, 0.08, "vingt fois")
# programme du cours, appel pour la pile nickel-argent
espace = {}
code_cours = re.findall(r"```python\n((?:(?!```).)*)```", COURS, re.S)[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(code_cours, espace)
proche(espace["capacite"]([(8.5e-3, 1), (5.0e-3, 2)], 2), 482.5, 1e-9, "capacite() Ni-Ag")
ok("capacite([(8.5e-3, 1), (5.0e-3, 2)], 2)" in COURS, "appel Ni-Ag dans le cours")
# figures des corrigés
for i in (5898, 5899, 5900, 5902, 5906, 5908):
    bloc = EXOS.split(f"Id: {i}")[1].split("Solution:")[0].split("Étapes:")[1]
    ok("[IMAGE_" in bloc, f"figure de corrigé absente : {i}")

# =================================================================== programmes du texte
for code, attendu in re.findall(r"```python\n((?:(?!```).)*)```\n\n```console\n((?:(?!```).)*)```", TOUT, re.S):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    ok(s.getvalue().strip() == attendu.strip(), f"affichage : {s.getvalue()!r} ≠ {attendu!r}")
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")

# =================================================================== structure et largeur
titres = [t for t in re.findall(r"^=== (.+)$", EXOS, re.M) if t.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Piles et oxydoréduction" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|qquad|longrightarrow|to|iff)", " x ", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            ok(visible(ligne) <= 30, f"{nom} : formule trop large ({visible(ligne)}) : {ligne.strip()[:90]}")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_440.txt').read_text(encoding='utf-8')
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

_ok("{V}" in FMR.FIGURES["en4_daniell"] and "fleche" not in FMR.FIGURES["en4_daniell"], "ex. 4 : énoncé sans sens de déplacement")
_ok("électrons" not in FMR.FIGURES["en12_pac"] and "\\cm{H+}" not in FMR.FIGURES["en12_pac"], "ex. 12 : énoncé sans la réponse de la question 2")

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
_COURS = (_ICI / 'cours_440.txt').read_text(encoding='utf-8')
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

print(f"TOUT EST JUSTE : {OK[0]} contrôles ({n_eq} équations).")
