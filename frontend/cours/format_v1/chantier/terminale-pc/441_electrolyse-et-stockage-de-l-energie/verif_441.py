# -*- coding: utf-8 -*-
"""Vérification de la notion 441 « Électrolyse et stockage de l'énergie » : équations (\\ce) équilibrées
en éléments et en charges, tous les calculs refaits, programmes exécutés (y compris celui à compléter),
structure et largeur des formules."""
import contextlib
import io
import re
import sys
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "figures"))
from elec_441 import F, M, RHO, VM, n_e  # noqa: E402

COURS = (ICI / "cours_442.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_380.txt").read_text(encoding="utf-8")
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
    ok(r(x, d) == attendu, f"{m} : {x} arrondi à {d} décimales ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    e = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** e, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{e}")


# =================================================================== équations
def atomes(esp):
    e = esp
    if e == "e-":
        return Counter(), -1
    q = 0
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
for eq in re.findall(r"\\ce\{([^{}]*(?:->|<=>)[^{}]*)\}", TOUT):
    sep = " <=> " if " <=> " in eq else " -> "
    if sep not in eq or eq.strip().startswith(sep.strip()):
        continue
    g, d = eq.split(sep)
    ok(membre(g) == membre(d), f"équation non équilibrée : {eq}")
    n_eq += 1
ok(n_eq >= 40, f"équations contrôlées : {n_eq}")
ok(membre("Pb + PbO2 + 4 H+ + 2 SO4^2-") == membre("2 PbSO4 + 2 H2O"), "plomb (deux lignes)")
# bilans par addition des demi-équations
ok(membre("4 Al^3+ + 6 O^2- + 3 C") == membre("4 Al + 3 CO2"), "Hall-Héroult")

# =================================================================== cours
ne = n_e(1.2, 1800)
sci(ne, 2.24, 3, "cours n(e)")
sci(ne / 2, 1.12, 3, "cours n(Cu)")
egal(ne / 2 * M["Cu"], 0.71, 2, "cours m(Cu)")

# =================================================================== exercice 3
egal(0.50 * 1200, 600, 0, "ex3 Q")
sci(n_e(0.5, 1200), 6.2, m="ex3 n(e)")
sci(n_e(0.5, 1200), 6.22, 3, "ex3 n(e) 3 chiffres")
egal(n_e(0.5, 1200) * M["Ag"], 0.67, 2, "ex3 m")
egal(n_e(1.0, 1200) * M["Ag"], 1.3, 1, "ex3 m double")

# =================================================================== exercice 4
V4 = 12.0 * 10e-4
egal(V4, 0.012, 3, "ex4 V")
m4 = RHO["Cu"] * V4
egal(m4, 0.108, 3, "ex4 m")
egal(m4, 0.1075, 4, "ex4 m 4 décimales")
sci(m4 / M["Cu"], 1.69, 3, "ex4 n(Cu)")
sci(2 * m4 / M["Cu"], 3.39, 3, "ex4 n(e)")
t4 = 2 * m4 / M["Cu"] * F / 0.25
egal(t4, 1307, 0, "ex4 durée")
egal(t4 / 60, 22, 0, "ex4 minutes")

# =================================================================== exercice 5
ne5 = n_e(0.80, 600)
sci(ne5, 4.97, 3, "ex5 n(e)")
sci(ne5 / 2, 2.49, 3, "ex5 n(H2)")
egal(ne5 / 2 * VM * 1000, 59.7, 1, "ex5 V(H2)")
sci(ne5 / 4, 1.24, 3, "ex5 n(O2)")
egal(ne5 / 4 * VM * 1000, 29.8, 1, "ex5 V(O2)")
egal(58 / 29, 2.0, 1, "ex5 rapport")
egal(abs(58 - 59.7) / 59.7, 0.03, 2, "ex5 écart")

# =================================================================== exercice 6
Q6 = 60 * 3600
egal(Q6, 216000, 0, "ex6 Q")
egal(Q6 / F, 2.24, 2, "ex6 n(e)")
egal(Q6 / F / 2, 1.12, 2, "ex6 n(Pb)")
egal(Q6 / F / 2 * M["Pb"], 232, 0, "ex6 m(Pb)")
sci(12 * Q6, 2.6, m="ex6 E")
egal(12 * Q6 / 3.6e6, 0.72, 2, "ex6 kWh")

# =================================================================== exercice 7
V7 = 0.50e4 * 8.0e-4
egal(V7, 4.0, 1, "ex7 V")
m7 = RHO["Zn"] * V7
egal(m7, 28.6, 1, "ex7 m")
egal(m7 / M["Zn"], 0.437, 3, "ex7 n(Zn)")
egal(2 * m7 / M["Zn"], 0.873, 3, "ex7 n(e)")
t7 = 2 * m7 / M["Zn"] * F / 50
egal(t7, 1686, 0, "ex7 durée")
sci(t7, 1.69, 3, "ex7 durée sci")
egal(t7 / 60, 28, 0, "ex7 minutes")
sci(t7 / 0.80, 2.11, 3, "ex7 durée réelle")
egal(t7 / 0.80 / 60, 35, 0, "ex7 minutes réelles")

# =================================================================== exercice 8
for I, t, t9 in ((0.5, 1789, 1987), (1.0, 894, 994), (2.0, 447, 497)):
    d = 1.0 / M["Ag"] * F / I
    egal(d, t, 0, f"ex8 {I}")
    egal(d / 0.9, t9, 0, f"ex8 rendement {I}")
egal(894 / 60, 15, 0, "ex8 minutes")

# =================================================================== exercice 9
ne9 = n_e(2.5e4, 86400)
sci(ne9, 2.24, 3, "ex9 n(e)")
sci(ne9 / 2, 1.12, 3, "ex9 n(Cu)")
m9 = ne9 / 2 * M["Cu"]
sci(m9, 7.1, m="ex9 m g")
egal(m9 / 1000, 711, 0, "ex9 kg")
E9 = 0.30 * 2.5e4 * 86400
sci(E9, 6.5, m="ex9 E")
sci(E9, 6.48, 3, "ex9 E 3 chiffres")
egal(E9 / 3.6e6, 180, 0, "ex9 kWh")
sci(180 / 0.711, 2.5, m="ex9 kWh/t")

# =================================================================== exercice 10
ne10 = n_e(3.5e5, 86400)
sci(ne10, 3.13, 3, "ex10 n(e)")
sci(ne10 / 3, 1.04, 3, "ex10 n(Al)")
m10 = ne10 / 3 * M["Al"]
sci(m10, 2.82, 3, "ex10 m")
sci(ne10 / 4, 7.83, 3, "ex10 n(CO2)")
sci(ne10 / 4 * M["CO2"], 3.4, m="ex10 m(CO2)")
E10 = 4.2 * 3.5e5 * 86400
sci(E10, 1.27, 3, "ex10 E")
egal(E10 / 3.6e9, 35.3, 1, "ex10 MWh")
egal(35.3 / 2.82, 12.5, 1, "ex10 MWh/t")
egal(0.05 * 12.5, 0.6, 1, "ex10 recyclage")

# =================================================================== exercice 11
ne11 = n_e(500, 3600)
egal(ne11, 18.7, 1, "ex11 n(e)")
egal(ne11 / 2, 9.33, 2, "ex11 n(H2)")
egal(ne11 / 2 * M["H2"], 18.7, 1, "ex11 m cellule")
egal(ne11 / 2 * M["H2"], 18.65, 2, "ex11 m cellule 2 décimales")
egal(100 * ne11 / 2 * M["H2"] / 1000, 1.87, 2, "ex11 m totale")
egal(180 * 500 * 3600 / 3.6e6, 90, 0, "ex11 kWh")
sci(180 * 500 * 3600, 3.24, 3, "ex11 J")
egal(1.865 * 33.3, 62.1, 1, "ex11 énergie H2")
egal(62.1 / 90, 0.69, 2, "ex11 eta1")
egal(0.69 * 0.90 * 0.50, 0.31, 2, "ex11 eta global")

# =================================================================== exercice 12
E12 = 60e3 * 3600
sci(E12, 2.16, 3, "ex12 E")
Q12 = E12 / 400
egal(Q12, 5.4e5, 0, "ex12 Q")
egal(Q12 / 3600, 150, 0, "ex12 A.h")
egal(Q12 / 125, 4320, 0, "ex12 durée")
egal(Q12 / 125 / 3600, 1.2, 1, "ex12 h")
egal(Q12 / F, 5.60, 2, "ex12 n(Li) cellule")
egal(400 / 3.7, 108, 0, "ex12 cellules")
egal(108 * Q12 / F, 604, 0, "ex12 n total")
sci(108 * Q12 / F * M["Li"], 4.2, m="ex12 m(Li)")

# =================================================================== refonte du 2026-11-11 (cours et compléments)
egal(1.0e-3 / (0.10 * 0.20 ** 2), 0.25, 2, "cours Qr électrolyse")
ok(0.25 > 1e-25, "cours Qr > K")
n_h2 = 1.0 / 24
egal(n_h2, 0.042, 3, "cours n(H2) 1 L")
egal(2 * n_h2, 0.083, 3, "cours n(e) 1 L")
t_h2 = 2 * n_h2 * F / 2.0
sci(t_h2, 4.0, m="cours durée 1 L")
egal(t_h2 / 60, 67, 0, "cours 67 min")
egal(0.90 * 0.71, 0.64, 2, "cours rendement faradique")
egal(0.95 * 0.95, 0.90, 2, "cours batterie")
egal(0.90 * 10, 9.0, 1, "cours 9 kWh")
egal(0.70 * 0.90 * 0.50, 0.32, 2, "cours chaîne H2")
egal(0.50 * 1200 / 60 / 60 * 60, 10, 0, "ex3 erreur Q en minutes")
egal(0.50 * 20, 10, 0, "ex3 10 C")
egal(894 / 60, 14.9, 1, "ex8 14,9 min")
ok(3.4e6 > 2.82e6, "ex10 CO2 > Al")
egal(0.05 * 12.5, 0.6, 1, "ex10 0,6 MWh")
egal(3.85 * 4.000 * 3600, 55440, 0, "cours batterie téléphone J")
egal(3.85 * 4.000 * 3600 / 3600, 15.4, 1, "cours 15 Wh")
egal(0.873 / 0.80, 1.09, 2, "ex7 électrons réels")
egal(1.0 / 107.9 * 96500 / 0.5, 1789, 0, "ex8 vérification")
egal(59.7 / 29.8, 2.0, 1, "ex5 rapport attendu")
egal(2.6e6 / 3.6e6, 0.72, 2, "ex6 conversion")
egal(150 / 125, 1.2, 1, "ex12 A.h / A")
egal(12.5e3 / 250, 50, 0, "ex9 cinquante fois")
egal(3.4 / 2.82, 1.2, 1, "ex10 CO2 par tonne")
sci(n_e(0.5, 1200) * 6.02e23, 3.7, m="ex3 nombre d'électrons")
egal(100 * n_e(500, 3600) / 2, 933, 0, "ex11 mol H2")
egal(100 * n_e(500, 3600) / 2 * 24 / 1000, 22.4, 1, "ex11 m3")
# figures des corrigés
for i in (5922, 5924, 5925, 5926, 5932):
    bloc = EXOS.split(f"Id: {i}")[1].split("Solution:")[0].split("Étapes:")[1]
    ok("[IMAGE_" in bloc, f"figure de corrigé absente : {i}")

# =================================================================== programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
ok(len(blocs) == 4, f"{len(blocs)} blocs Python")
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")


def executer(code):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    return s.getvalue().strip()


consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)
ok(len(consoles) == 2, "2 sorties console")
ok(executer(blocs[0]) == consoles[0].strip(), f"cours : {executer(blocs[0])!r}")
code8 = next(b for b in blocs if "return ..." in b)
ok(code8.splitlines()[5] == "    return ...", "ex8 ligne 6")
ok(executer(code8.replace("    return ...", "    return n_e * F / I")) == consoles[1].strip(), "ex8 affichage")
sortie9 = executer(code8.replace("    return ...", "    return n_e * F / (0.9 * I)"))
ok(sortie9 == "0.5 1987\n1.0 994\n2.0 497", f"ex8 rendement : {sortie9!r}")
ok("    return n_e * F / I\n" in EXOS and "    return n_e * F / (0.9 * I)\n" in EXOS, "ex8 lignes du corrigé")

# =================================================================== structure et largeur
titres = [t for t in re.findall(r"^=== (.+)$", EXOS, re.M) if t.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Électrolyse et stockage de l'énergie" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|qquad|longrightarrow|to|iff)", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi)\b", "x", s)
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
ok(not larges, "formules trop larges :\n" + "\n".join(larges))
# formules en ligne : au-delà d'environ 28 caractères visibles, MathJax les rétrécit sur téléphone
for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    sans = re.sub(r"```.*?```", "", re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S), flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        if visible(m.group(1)) > 28:
            larges.append(f"{nom} en ligne ({visible(m.group(1))}) : {m.group(1)[:110]}")
        OK[0] += 1
ok(not larges, "formules en ligne trop larges :\n" + "\n".join(larges))


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_442.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_442.txt').read_text(encoding='utf-8')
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
