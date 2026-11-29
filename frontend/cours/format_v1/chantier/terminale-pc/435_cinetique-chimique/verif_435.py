# -*- coding: utf-8 -*-
"""Vérification de la notion 435 « Cinétique chimique » : chaque valeur numérique du cours,
de la fiche et des exercices est recalculée (sympy / math), et chaque programme Python
écrit dans le texte est exécuté tel quel, son affichage comparé à celui du texte."""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "figures"))
import cinetique_435 as D  # noqa: E402

COURS = (ICI / "cours_436.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_374.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = [m.group(0) for m in re.finditer(r"=== .*?\nId: (\S+)\n.*?(?=\n=== |\Z)", EXOS, re.S)]
assert len(BLOCS) == 12, len(BLOCS)
OK = [0]


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    OK[0] += 1


def proche(x, y, rel=0.02, msg=""):
    ok(abs(x - y) <= rel * abs(y) + 1e-12, f"{msg} : {x} au lieu de {y}")


def dans(texte, s, msg=""):
    ok(s in texte, f"absent : {s!r} {msg}")


def arrondi(x, n):
    """Arrondi décimal « à la française » d'un résultat affiché."""
    return round(x, n)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def blocs_code(texte):
    return re.findall(r"```python\n((?:(?!```).)*)```\n\n```console\n((?:(?!```).)*)```", texte, re.S)


# =================================================================== programmes Python (cours + ex 9 + ex 12)
for code, attendu in blocs_code(COURS) + blocs_code(EXOS):
    ok(executer(code) == attendu.strip(), f"affichage différent :\n{executer(code)}\n≠\n{attendu}")
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne de code trop longue pour le téléphone : {ligne!r}")
ok(len(blocs_code(COURS)) == 1 and len(blocs_code(EXOS)) == 2, "nombre de programmes exécutés")

# =================================================================== cours
k, t = sp.symbols("k t", positive=True)
R = sp.Function("R")
sol = sp.dsolve(sp.Eq(R(t).diff(t), -k * R(t)), R(t), ics={R(0): sp.Symbol("R0")})
ok(sp.simplify(sol.rhs - sp.Symbol("R0") * sp.exp(-k * t)) == 0, "solution de y' = -ky")
ok(sp.simplify(sp.solve(sp.Eq(sp.exp(-k * t), sp.Rational(1, 2)), t)[0] - sp.log(2) / k) == 0, "t1/2 = ln2/k")
# tangentes (k = 0,10 min-1) : à 0 et à 10 min, l'axe est coupé 10 min plus tard
c0, kk = D.TAN["c0"], D.TAN["k"]
ok(abs(c0 / (kk * c0) - 10) < 1e-12, "tangente à 0 coupe l'axe à 10 min")
y10 = c0 * math.exp(-1)
proche(y10, 3.68, 0.002, "[R](10)")
proche(kk * y10, 0.37, 0.01, "vitesse à 10 min")
dans(COURS, r"(10{,}0\,;\,3{,}7)")
dans(COURS, r"= -0{,}37\ \mathrm{mmol")
# programme du cours
V, C = D.vitesses_centrees(D.PY_COURS["t"], D.PY_COURS["c"])
kmoy = sum(v / c for v, c in zip(V, C)) / len(V)
proche(kmoy, 0.028, 0.02, "k du cours")
proche(math.log(2) / 0.028, 25, 0.02, "t1/2 du cours")
ok(D.PY_COURS["c"][5] == 5.0 and D.PY_COURS["t"][5] == 25, "[R] = 5,0 à 25 min")
# temps de demi-réaction de la figure c_demi
proche(D.produit_ordre1(D.DEMI["cf"], D.DEMI["k"], D.DEMI["t12"]), 4.0, 1e-9, "c_demi")
# ordre 1 : divisions successives
for i in (1, 2, 3):
    proche(D.ordre1(10, D.COURS["k"], 5 * i), 10 / 2 ** i, 1e-9, "c_ordre1")

# =================================================================== exercice 2
e2 = BLOCS[1]
proche(D.produit_ordre1(5, D.EX2["k"], 10), 2.5, 1e-9, "ex2 t1/2")
proche(D.produit_ordre1(5, D.EX2["k"], 20), 3.75, 1e-9, "ex2 [I2](20)")
dans(e2, r"\approx 3{,}8\ \mathrm{mmol")
proche(3.75 - 2.5, 1.25, 1e-9, "ex2 seconde période")
dans(e2, r"$1{,}3\ \mathrm{mmol")

# =================================================================== exercice 3
for e, t12 in D.EX3["t12"].items():
    ok(t12 in (12.0, 6.0, 4.0, 1.5), "ex3")
ok(D.EX3["t12"][1] / D.EX3["t12"][4] == 8, "ex3 rapport")

# =================================================================== exercice 4
e4 = BLOCS[3]
c0, kk = D.EX4["c0"], D.EX4["k"]
t12 = math.log(2) / kk
proche(t12, 13.86, 0.001, "ex4 t1/2")
proche(c0 / (kk * c0), 20, 1e-9, "T0 coupe à 20 min")
proche(t12 + 1 / kk, 33.86, 0.001, "T1/2 coupe à 34 min")
proche(kk * c0, 1.0, 1e-9, "v0")
proche(kk * c0 / 2, 0.5, 1e-9, "v(t1/2)")
dans(e4, r"\frac{0 - 10}{34 - 14}")
dans(e4, r"&= -0{,}50\ \mathrm{mmol")
proche(0.693 / 0.050, 13.86, 0.001, "ln2/k")

# =================================================================== exercice 5
e5 = BLOCS[4]
proche(D.EX5["n_H2O2"], 1.0e-4, 1e-9, "n(H2O2)")
proche(D.EX5["n_I"], 4.0e-3, 1e-9, "n(I-)")
proche(D.EX5["I2f"], 2.0e-3, 1e-9, "[I2]f")
proche(D.EX5["Af"], 0.50, 1e-9, "Af")
for tt, a in zip(D.EX5["t"], D.EX5["A"]):
    dans(e5, f"| ${tt}$ | ${str(a).replace('.', '{,}') if a else '0'}" if a else f"| ${tt}$ | $0$", "tableau ex5")
proche(0.250 / 250, 1.00e-3, 1e-9, "[I2](10)")
proche(0.375 / 250, 1.50e-3, 1e-9, "[I2](20)")
proche(0.484 / 250, 1.94e-3, 0.005, "[I2](50)")
tx = 2.0e-3 / D.EX5["v0"]
proche(tx, 14.4, 0.005, "tangente atteint 2,0 vers 14 min")
proche(2.0e-3 / 14, 1.4e-4, 0.03, "v_app(0)")
proche(2 * 1.4e-4, 2.8e-4, 1e-9, "v_disp(I-)")

# =================================================================== exercice 7
e7 = BLOCS[6]
proche(D.EX7["coef"], 5.00e-3, 1e-9, "coefficient 5,00e-3")
ok(D.EX7["VE"] == [16.0, 12.0, 9.0, 6.7, 5.0, 2.8, 1.6, 0.5], f"VE {D.EX7['VE']}")
for tt, v in zip(D.EX7["t"], D.EX7["VE"]):
    dans(e7, f"| ${tt}$ | ${str(v).replace('.', '{,}')}$ |")
proche(5.00e-3 * 16.0, 8.00e-2, 1e-9, "[H2O2]0")
proche(5.00e-3 * 5.0, 2.5e-2, 1e-9, "[H2O2](20)")
proche(12.0 / 16.0, 0.750, 1e-9, "q1")
proche(9.0 / 12.0, 0.750, 1e-9, "q2")
proche(6.7 / 9.0, 0.744, 0.001, "q3")
kk7 = -math.log(0.75) / 5
proche(kk7, 0.058, 0.01, "k ex7")
proche(math.log(2) / 0.058, 12, 0.01, "t1/2 ex7")
proche(D.EX7["t12"], 12, 1e-9, "modèle ex7")

# =================================================================== exercice 8
e8 = BLOCS[7]
ok(D.EX8["C"] == [3.6, 3.13, 2.38, 1.8, 1.36, 0.78], f"C {D.EX8['C']}")
lnC = [arrondi(math.log(c), 3) for c in D.EX8["C"]]
ok(lnC == [1.281, 1.141, 0.867, 0.588, 0.307, -0.248], f"ln C {lnC}")
for v in lnC:
    dans(e8, str(v).replace(".", "{,}"))
pente = (math.log(0.78) - math.log(3.60)) / 11
proche(-pente, 0.139, 0.002, "k caféine")
proche(math.log(2) / 0.139, 5.0, 0.01, "demi-vie caféine")
proche(math.exp(-0.139 * 5), 0.50, 0.01, "moitié à 23 h")
proche(math.log(10) / 0.139, 16.6, 0.003, "dixième")
proche(18 + 16.6 - 24, 10.6, 1e-9, "vers 10 h 30")

# =================================================================== exercice 9
e9 = BLOCS[8]
V9, C9 = D.vitesses_centrees(D.EX9["t"], D.EX9["c"])
proche(min(V9), 0.204, 0.01, "v min")
proche(max(V9), 0.454, 0.01, "v max")
proche(math.log(2) / 0.025, 27.7, 0.002, "t1/2 cristal violet")
ok(D.EX9["t"][7] == 28 and D.EX9["c"][7] == 9.93, "9,93 à 28 min")
dans(e9, r"$9{,}93\ \mathrm{\mu mol")

# =================================================================== exercice 10
e10 = BLOCS[9]
proche(D.EX10["nO2"], 2.00e-3, 1e-9, "n(O2)")
proche(D.EX10["nH2O2"], 4.00e-3, 1e-9, "n(H2O2)")
proche(D.EX10["c"], 0.200, 1e-9, "c(H2O2)")
proche(D.EX10["t12"]["B"] / D.EX10["t12"]["C"], 12, 1e-9, "douze fois")

# =================================================================== exercice 11
e11 = BLOCS[10]
n = math.log(300) / math.log(2)
proche(n, 8.23, 0.001, "nombre de demi-vies")
proche(n * 30, 247, 0.002, "durée disque neuf (min)")
proche(n * 30 / 60, 4.1, 0.01, "durée disque neuf (h)")
ok(2 ** 8 == 256 and 2 ** 9 == 512 and 2 ** 12 == 4096, "puissances de 2")
proche(3 / 4096, 7.3e-4, 0.01, "teneur à 6 h")
proche(3 / 256, 0.0117, 0.002, "teneur disque usagé")
ok(3 / 256 > 0.01, "au-dessus du seuil")
proche(n * 45, 370, 0.002, "durée disque usagé")

# =================================================================== exercice 12
e12 = BLOCS[11]
for tt, s in zip(D.EX12["t"], D.EX12["s"]):
    ok(f"{s:.3f}" in e12, f"σ({tt}) = {s:.3f} absent du programme")
proche(math.log(2) / 2.301e-3, 301, 0.002, "t1/2 à 25 °C")
proche(1.62 / 2, 0.81, 1e-9, "σ∞/2")
ok(D.EX12["t"][2] == 300 and abs(D.EX12["s"][2] - 0.809) < 1e-9, "0,809 à 300 s")
proche(math.log(2) / 100, 6.93e-3, 0.001, "k à 35 °C")
proche(301 / 100, 3.0, 0.01, "facteur 3")
# relation de Kohlrausch : σ/σ∞ = 1 - [RCl]/c0
Lam, c0s, r = sp.symbols("Lambda c0 r", positive=True)
ok(sp.simplify(Lam * (c0s - r) / (Lam * c0s) - (1 - r / c0s)) == 0, "Kohlrausch")

# =================================================================== équations équilibrées (éléments et charges)
def bilan(membre):
    total, charge = {}, 0
    for terme in membre.split(" + "):
        terme = terme.strip()
        m = re.match(r"^(\d+) (.*)$", terme)
        coef, esp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        esp = re.sub(r"\((s|g|aq|l)\)$", "", esp)
        q = 0
        # charge : « ^2- » (avec chapeau) ou simple « + » / « - » final ; MnO4- = MnO4 de charge -1
        mq = re.search(r"\^(\d+)([+-])$", esp) or re.search(r"()([+-])$", esp)
        if mq:
            q = int(mq.group(1) or 1) * (1 if mq.group(2) == "+" else -1)
            esp = esp[:mq.start()]
        for el, nb_ in re.findall(r"([A-Z][a-z]?)(\d*)", esp.replace("(CH3)3", "C3H9")):
            total[el] = total.get(el, 0) + coef * int(nb_ or 1)
        charge += coef * q
    return total, charge


EQUATIONS = [
    "S2O8^2- + 2 I- -> 2 SO4^2- + I2",
    "H2O2 + 2 I- + 2 H3O+ -> I2 + 4 H2O",
    "2 H2O2 -> 2 H2O + O2",
    "2 MnO4- + 5 H2O2 + 6 H3O+ -> 2 Mn^2+ + 5 O2 + 14 H2O",
    "2 MnO4- + 5 H2C2O4 + 6 H3O+ -> 2 Mn^2+ + 10 CO2 + 14 H2O",
    "Zn(s) + 2 H3O+ -> Zn^2+ + H2(g) + 2 H2O",
    "CH3COOC2H5 + HO- -> CH3COO- + C2H5OH",
    "(CH3)3CCl + 2 H2O -> (CH3)3COH + H3O+ + Cl-",
    "Ag+ + Cl- -> AgCl(s)",
]
for eq in EQUATIONS:
    g, d = eq.split(" -> ")
    ok(bilan(g) == bilan(d), f"équation non équilibrée : {eq} {bilan(g)} {bilan(d)}")

# =================================================================== cohérence générale
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 exercices")
titres = re.findall(r"^=== (.+)$", EXOS, re.M)
titres = [x for x in titres if x.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "titres uniques")
types = [x.split(" - ")[0] for x in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"progression {types}")
dans(FICHE, "Titre: Résumé : Cinétique chimique")
dans(COURS, "Fiche de synthèse dans l’onglet Fiches !")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_436.txt').read_text(encoding='utf-8')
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

_ok(abs(FMR._c8(6) - 1.80) < 0.01 and abs(FMR.T8_DIXIEME - 17.6) < 0.05, "ex. 8 : moitié à 6 h et dixième vers 17,6 h (schéma ajouté)")
_ok(abs(FMR._c8(1 + 0.693 / 0.139) - 1.80) < 0.01, "ex. 8 : demi-vie 5,0 h")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
