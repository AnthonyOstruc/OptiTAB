# -*- coding: utf-8 -*-
"""Vérification de la notion 437 « Décroissance radioactive » : conservation de A et de Z dans
toutes les équations nucléaires du texte, calculs refaits, programmes exécutés, structure et
largeur des formules pour le téléphone."""
import contextlib
import io
import math
import random
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_438.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_376.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
LN2 = math.log(2)


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def proche(x, y, rel=0.01, m=""):
    ok(abs(x - y) <= rel * abs(y), f"{m} : {x} au lieu de {y}")


def dans(t, s):
    ok(s in t, f"absent : {s!r}")


# =================================================================== équations nucléaires du texte
Z = {"H": 1, "He": 2, "B": 5, "C": 6, "N": 7, "O": 8, "F": 9, "Ne": 10, "Na": 11, "Mg": 12, "P": 15, "S": 16,
     "Co": 27, "Ni": 28, "I": 53, "Xe": 54, "Pb": 82, "Po": 84, "Rn": 86, "Ra": 88, "Th": 90, "U": 92, "Pu": 94}
NOYAU = r"\^\{(\d+)\}_\{(-?\d+)\}\\mathrm\{([A-Za-z]+)\}"
EQ = re.compile(r"(?<!\{\})\^\{(\d+)\}_\{(-?\d+)\}\\mathrm\{([A-Za-z]+)\} \\(?:longrightarrow|to) \{\}" + NOYAU
                + r" \+ \{\}" + NOYAU)
# réaction à deux réactifs (production du carbone 14) : X + Y -> Z + W
EQ2 = re.compile(NOYAU + r" \+ \{\}" + NOYAU + r" \\(?:longrightarrow|to) \{\}" + NOYAU + r" \+ \{\}" + NOYAU)
n_eq2 = 0
for m in EQ2.finditer(TOUT):
    g = m.groups()
    aa = [int(g[i]) for i in (0, 3, 6, 9)]
    zz = [int(g[i]) for i in (1, 4, 7, 10)]
    ok(aa[0] + aa[1] == aa[2] + aa[3] and zz[0] + zz[1] == zz[2] + zz[3], f"conservation fausse : {m.group(0)}")
    for i in (0, 3, 6, 9):
        x, z = g[i + 2], int(g[i + 1])
        ok({"n": 0, "p": 1}.get(x, Z.get(x)) == z, f"numéro atomique faux pour {x} : {z}")
    n_eq2 += 1
ok(n_eq2 >= 1, "réaction de production du carbone 14 trouvée")
n_eq = 0
for m in EQ.finditer(TOUT):
    a0, z0, x0, a1, z1, x1, a2, z2, x2 = m.groups()
    a0, z0, a1, z1, a2, z2 = map(int, (a0, z0, a1, z1, a2, z2))
    ok(a0 == a1 + a2 and z0 == z1 + z2, f"conservation fausse : {m.group(0)}")
    for a, z, x in ((a0, z0, x0), (a1, z1, x1), (a2, z2, x2)):
        if x != "e":
            ok(Z[x] == z, f"numéro atomique faux pour {x} : {z}")
    n_eq += 1
ok(n_eq >= 15, f"équations nucléaires trouvées : {n_eq}")

# chaîne U238 -> Pb206
ok(238 - 206 == 8 * 4 and 92 - 8 * 2 + 6 == 82, "chaîne 8 alpha 6 beta")

# =================================================================== loi de décroissance (sympy)
lam, t, N0 = sp.symbols("lambda t N0", positive=True)
Nf = sp.Function("N")
sol = sp.dsolve(sp.Eq(Nf(t).diff(t), -lam * Nf(t)), Nf(t), ics={Nf(0): N0})
ok(sp.simplify(sol.rhs - N0 * sp.exp(-lam * t)) == 0, "N = N0 exp(-λt)")
ok(sp.simplify(sp.solve(sp.Eq(sp.exp(-lam * t), sp.Rational(1, 2)), t)[0] - sp.log(2) / lam) == 0, "t1/2")

# =================================================================== cours
proche(math.log(100) / LN2, 6.64, 0.001, "ln100/ln2")
proche(math.log(100) / LN2 * 8.0, 53, 0.005, "iode 100")
proche(5700 / LN2 * math.log(0.23 / 0.058), 1.13e4, 0.01, "carbone 14 cours")

# =================================================================== exercices
# ex3 sodium 24
l3 = LN2 / (15 * 3600)
proche(LN2 / 15, 4.6e-2, 0.01, "λ h-1")
proche(l3, 1.3e-5, 0.02, "λ s-1")
proche(8.0e5 / 1.28e-5, 6.2e10, 0.01, "N0 Na")
# ex4 phosphore 32
l4 = LN2 / (14.3 * 86400)
proche(14.3 * 86400, 1.24e6, 0.005, "t1/2 P en s")
proche(l4, 5.6e-7, 0.01, "λ P")
proche(3.7e6 / 5.61e-7, 6.6e12, 0.01, "N0 P")
proche(2 ** (-30 / 14.3), 0.234, 0.005, "facteur 30 j")
proche(3.7e6 * 2 ** (-30 / 14.3), 8.6e5, 0.01, "A 30 j")
proche(math.log(100) / LN2 * 14.3, 95, 0.005, "1 %")
# ex5 iode 131
l5 = LN2 / (8 * 86400)
proche(l5, 1.0e-6, 0.01, "λ I")
proche(4.0e8 / l5, 4.0e14, 0.01, "N0 I")
proche(4.0e8 / l5 / 6.02e23 * 131, 8.7e-8, 0.01, "masse I")
# ex6 carbone 14
proche(5700 / LN2, 8224, 0.001, "t1/2/ln2")
proche(math.log(0.23 / 0.085), 0.995, 0.001, "ln")
proche(5700 / LN2 * math.log(0.23 / 0.085), 8.2e3, 0.01, "âge foyer")
ok(5700 < 8186 < 11400, "encadrement")
proche(66e6 / 5700, 11579, 0.001, "demi-vies dinosaures")
# ex7 radon
l7 = LN2 / (3.8 * 86400)
proche(l7, 2.1e-6, 0.01, "λ Rn")
proche(2.0e4 / 2.11e-6, 9.5e9, 0.01, "N Rn")
proche(math.log(4 / 3), 0.288, 0.002, "ln 4/3")
proche(3.8 / LN2 * math.log(4 / 3), 1.6, 0.02, "durée radon")
# ex8 simulation
proche(1000 * 0.9 ** 7, 478, 0.001, "N7")
proche(LN2 / -math.log(0.9), 6.6, 0.01, "t1/2 sim")
proche(-math.log(0.9), 0.105, 0.005, "λ sim")
# ex9 TEP
proche(2 ** (120 / 110), 2.13, 0.005, "facteur transport")
proche(300 * 2 ** (120 / 110), 6.4e2, 0.01, "A départ")
proche(math.log(300) / LN2 * 110, 905, 0.002, "durée 1 MBq")
# ex10 radioprotection
ok((2.0 / 0.50) ** 2 == 16 and 2 ** (1.0 / 0.25) == 16 and 2 ** (24 / 6.0) == 16, "facteurs 16")
# ex11 zircon
proche(4.47e9 / LN2, 6.45e9, 0.002, "t1/2/ln2 U")
proche(math.log(1.98), 0.683, 0.001, "ln 1,98")
proche(4.47e9 / LN2 * math.log(1.98), 4.4e9, 0.01, "âge zircon")
# ex12 plutonium
l12 = LN2 / (87.7 * 3.156e7)
Npu = 4800 / 238 * 6.02e23
proche(Npu, 1.21e25, 0.005, "N Pu")
proche(l12, 2.50e-10, 0.005, "λ Pu")
proche(l12 * Npu, 3.0e15, 0.02, "A Pu")
P = l12 * Npu * 5.59 * 1.602e-13
proche(P, 2.7e3, 0.02, "P thermique")
proche(110 / P, 0.04, 0.02, "rendement")
proche(2 ** (-14 / 87.7), 0.895, 0.001, "facteur 14 ans")
proche(110 * 2 ** (-14 / 87.7), 98, 0.01, "P 14 ans")


# =================================================================== refonte du 2026-11-11 (cours et questions ajoutées)
Nco = 1.0e-6 / 60 * 6.02e23
proche(Nco, 1.0e16, 0.01, "N cobalt")
lco = LN2 / (5.27 * 3.156e7)
proche(lco, 4.17e-9, 0.002, "λ cobalt")
proche(lco * Nco, 4.2e7, 0.01, "A cobalt")
proche(5700 / LN2, 8223, 0.0001, "t1/2/ln2 cours")
proche(math.log(0.23 / 0.058), 1.378, 0.001, "ln cours")
dans(COURS, r"\approx 4{,}17 \times 10^{-9}\ \mathrm{s^{-1}}")
dans(COURS, r"A = \lambda\,N \approx 4{,}2 \times 10^{7}\ \mathrm{Bq}")
# tracé de ln A (manganèse 56, t1/2 réelle 2,58 h)
proche(math.log(4.0e6), 15.20, 0.0002, "ln A0")
proche(15.20 - LN2 / 2.58 * 6.0, 13.59, 0.0005, "ln A à 6 h")
proche((13.59 - 15.20) / 6.0, -0.268, 0.002, "pente")
proche(0.693 / 0.268, 2.6, 0.01, "t1/2 Mn")
ok(2 ** 8 == 256 < 300 < 512 == 2 ** 9, "entre 8 et 9 demi-vies")
# ex1 : noyaux fils stables sur l'extrait du diagramme
ok(14 - 7 == 7 and 11 - 5 == 6, "N de N14 et B11")
# ex3 q5, ex5 q3 : trois demi-vies
ok(45 / 15 == 3 and 8.0e5 / 2 ** 3 == 1.0e5, "Na 45 h")
ok(24 / 8.0 == 3 and 4.0e8 / 2 ** 3 == 5.0e7, "I 24 j")
# ex6 : encadrement et second échantillon
proche(0.23 / 2, 0.115, 1e-9, "A après 1 t1/2")
proche(0.23 / 4, 0.058, 0.01, "A après 2 t1/2")
proche(5700 / LN2 * math.log(0.23 / 0.085), 8182, 0.001, "âge 1")
proche(math.log(0.23 / 0.080), 1.056, 0.001, "ln 2e échantillon")
t_b = 5700 / LN2 * math.log(0.23 / 0.080)
proche(t_b, 8.7e3, 0.01, "âge 2")
proche(t_b - 5700 / LN2 * math.log(0.23 / 0.085), 500, 0.02, "écart 500 ans")
proche((0.085 - 0.080) / 0.085, 0.06, 0.03, "6 %")
dans(EXOS, r"&\approx 8\,223 \times 0{,}995")
dans(EXOS, r"&\approx 8\,223 \times 1{,}056")
# ex7 : activité totale
ok(400 * 50 == 2.0e4, "activité cave")
# ex8 : fluctuations
ok(math.sqrt(100) == 10 and math.sqrt(1e20) == 1e10, "racines")
# ex10 : couches
ok(1.0 / 0.25 == 4, "4 couches")
# ex11 : écart avec l'âge de la Terre
t_z = 4.47e9 / LN2 * math.log(1.98)
proche(4.54e9 - t_z, 1.4e8, 0.05, "140 millions d'années")
proche(1 / 1.98, 0.505, 0.002, "N_U/N0")
# ex12 : énergie par désintégration, puissance à t1/2
proche(5.59 * 1.602e-13, 8.96e-13, 0.001, "E désintégration")
proche(l12 * Npu, 3.04e15, 0.005, "A Pu 3,04")
proche(3.04e15 * 8.96e-13, 2.7e3, 0.01, "P th")
ok(110 / 2 == 55, "55 W")
# figures des corrigés présentes dans les étapes
for i in (5873, 5875, 5878, 5880, 5881, 5883, 5884):
    bloc = EXOS.split(f"Id: {i}")[1].split("Solution:")[0].split("Étapes:")[1]
    ok("[IMAGE_" in bloc, f"figure de corrigé absente : {i}")

# =================================================================== programmes Python du texte
for code in re.findall(r"```python\n((?:(?!```).)*)```", TOUT, re.S):
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
    random.seed(1)
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    if "print(L[7])" in code:
        ok(400 < int(s.getvalue()) < 560, f"simulation : {s.getvalue()}")

# =================================================================== structure et largeur
titres = [x for x in re.findall(r"^=== (.+)$", EXOS, re.M) if x.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [x.split(" - ")[0] for x in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
dans(FICHE, "Titre: Résumé : Décroissance radioactive")
dans(COURS, "Fiche de synthèse dans l’onglet Fiches !")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"\{\}\^\{[^{}]*\}_\{[^{}]*\}", "", s)   # indices/exposants nucléaires : peu larges
    s = re.sub(r"\^\{[^{}]*\}_\{[^{}]*\}", "", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|longrightarrow|to|iff)", " x ", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            ok(visible(ligne) <= 28, f"{nom} : formule trop large ({visible(ligne)}) : {ligne.strip()[:90]}")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_438.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_438.txt').read_text(encoding='utf-8')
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
