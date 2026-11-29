# -*- coding: utf-8 -*-
"""Vérification de la notion 440 « Force des acides et des bases » : équations (\\ce) équilibrées,
tous les calculs refaits (pH, Ka, fractions, tampon, titrage), programmes exécutés (y compris ceux
à compléter, avec la ligne du corrigé), structure et largeur des formules."""
import contextlib
import io
import re
import sys
from collections import Counter
from math import log10, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI / "figures"))
from acides_440 import (E7, GLY, INDICATEURS, PKA_ETHANOIQUE, PKA_HCLO, PKA_LACTIQUE, PKA_NH4,  # noqa: E402
                        frac_acide, fractions_glycine, h_melange, ph, ph_ammoniac_par_acide)

COURS = (ICI / "cours_441.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_379.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    """Arrondi « scolaire » à d décimales."""
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} arrondi à {d} décimales ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    """x écrit mant × 10^e avec ch chiffres significatifs."""
    e = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** e, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{e}")


def ok_texte(*morceaux):
    for t in morceaux:
        ok(t in TOUT, f"absent du texte : {t}")


# =================================================================== équations du texte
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
    if sep not in eq or eq.startswith(sep.strip()):
        continue
    g, d = eq.split(sep)
    ok(membre(g) == membre(d), f"équation non équilibrée : {eq}")
    n_eq += 1
ok(n_eq >= 15, f"équations contrôlées : {n_eq}")
ok(membre("C6H5COOH + H2O") == membre("C6H5COO- + H3O+"), "benzoïque (deux lignes)")
ok(membre("ClCH2COOH + H2O") == membre("ClCH2COO- + H3O+"), "chloroéthanoïque (deux lignes)")

# =================================================================== cours
egal(-log10(1e-14), 14, 0, "pKe")
sci(1e-14 / 1e-12, 1.0, m="cours [HO-] pH 12")
egal(14 + log10(1e-2), 12.0, 1, "cours soude")
h = 10 ** -3.4
sci(h, 4.0, m="cours [H3O+] éthanoïque")
sci(1e-2 - 4.0e-4, 9.6, m="cours [AH]")
ka = (4.0e-4) ** 2 / 9.6e-3
sci(ka, 1.7, m="cours Ka")
egal(-log10(ka), 4.8, 1, "cours pKa")
ok(6.0 < 7.1 - 1 + 0.2 and 7.6 < 7.1 + 1, "BBT zone réelle dans pKa ± 1 environ")

# =================================================================== exercice 1
sci(10 ** -3.0, 1.0, m="ex1 H3O+")
sci(1e-14 / 1e-3, 1.0, m="ex1 HO-")
sci(1e-14 / 2.5e-3, 4.0, m="ex1 Q3")
egal(-log10(4.0e-12), 11.4, 1, "ex1 pH")
sci(sqrt(2.4e-14), 1.5, m="ex1 37 °C")
egal(-log10(sqrt(2.4e-14)), 6.8, 1, "ex1 pH 37 °C")

# =================================================================== exercice 2
sci(10 ** -2.9, 1.3, m="ex2 méthanoïque")
egal(10 ** -2.9 / 1e-2, 0.13, 2, "ex2 tau méthanoïque")
sci(10 ** -3.4, 4.0, m="ex2 éthanoïque")
egal(10 ** -3.4 / 1e-2, 0.040, 3, "ex2 tau éthanoïque")
egal(100 * (1 - 10 ** -3.4 / 1e-2), 96, 0, "ex2 96 %")
egal(14 + log10(5.0e-3), 11.7, 1, "ex2 soude")

# =================================================================== exercice 3
sci(10 ** -9.2, 6.3, m="ex3 Ka")
egal(10 ** (10.2 - 9.2), 10, 0, "ex3 rapport")
ok(7.4 < PKA_NH4 < 11.5 and PKA_ETHANOIQUE < PKA_NH4, "ex3 prédominance")

# =================================================================== exercice 4
h4 = 10 ** -3.10
sci(h4, 7.9, m="ex4 xf")
sci(1e-2 - h4, 9.2, m="ex4 AH")
ka4 = h4 ** 2 / (1e-2 - h4)
sci(ka4, 6.9, m="ex4 Ka")
egal(-log10(ka4), 4.16, 2, "ex4 pKa")
egal(100 * h4 / 1e-2, 8, 0, "ex4 8 %")
for p, hh, kk, pk in ((3.05, 8.9, 8.7, 4.06), (3.15, 7.1, 5.4, 4.27)):
    hx = 10 ** -p
    kx = hx ** 2 / (1e-2 - hx)
    sci(hx, hh, m=f"ex4 h {p}")
    sci(kx, kk, m=f"ex4 Ka {p}")
    egal(-log10(kx), pk, 2, f"ex4 pKa {p}")
ok(4.06 < 4.2 < 4.27, "ex4 compatible")

# =================================================================== exercice 5
ka5 = 10 ** -2.9
sci(ka5, 1.26, 3, "ex5 Ka")
sci(ka5 * 1e-2, 1.26, 3, "ex5 Ka c")
sci(ka5 ** 2, 1.58, 3, "ex5 Ka²")
ok_texte(r"1{,}58 \times 10^{-6}", r"5{,}04 \times 10^{-5}", r"5{,}19 \times 10^{-5}", r"7{,}21 \times 10^{-3}")
sci(4 * ka5 * 1e-2, 5.04, 3, "ex5 4Kac")
d5 = ka5 ** 2 + 4 * ka5 * 1e-2
sci(d5, 5.19, 3, "ex5 delta")
sci(sqrt(d5), 7.21, 3, "ex5 racine")
x5 = (-ka5 + sqrt(d5)) / 2
sci(x5, 2.97, 3, "ex5 x")
ok(abs((7.21e-3 - 1.26e-3) / 2 - x5) < 1e-5, "ex5 cohérence des valeurs arrondies")
egal(-log10(x5), 2.53, 2, "ex5 pH")
egal(x5 / 1e-2, 0.30, 2, "ex5 tau")
ok(abs(ph(h_melange(acides_faibles=[(1e-2, ka5)])) - (-log10(x5))) < 0.01, "ex5 autoprotolyse négligeable")

# =================================================================== exercice 6
egal(PKA_HCLO, 7.5, 1, "ex6 pKa")
egal(100 * frac_acide(7.2, PKA_HCLO), 67, 0, "ex6 7,2")
egal(10 ** 0.5, 3.16, 2, "ex6 rapport")
egal(100 * frac_acide(8.0, PKA_HCLO), 24, 0, "ex6 8,0")
ok(frac_acide(5, PKA_HCLO) > 0.99, "ex6 pH 5")

# =================================================================== exercice 7
ve = E7["cb"] * E7["vb"] / E7["ca"]
egal(ve, 10.0, 1, "ex7 VE")
phe = ph_ammoniac_par_acide(ve)
egal(phe, 5.3, 1, "ex7 pHE")
zones = {n: (pk - 1, pk + 1) for n, pk, _, _ in INDICATEURS}
for n, (a, b) in zones.items():
    ok(f"${r(a, 1):.1f}$".replace(".", "{,}") in EXOS and f"${r(b, 1):.1f}$".replace(".", "{,}") in EXOS, f"zone {n}")
ok([n for n, (a, b) in zones.items() if a <= phe <= b] == ["rouge de méthyle"], "ex7 seul indicateur adapté")
# phénolphtaléine traversée entre ~1 et ~9 mL
v_haut = next(v / 100 for v in range(1, 1000) if ph_ammoniac_par_acide(v / 100) < 10.4)
v_bas = next(v / 100 for v in range(1, 1000) if ph_ammoniac_par_acide(v / 100) < 8.4)
ok(0.4 < v_haut < 1.5 and 8.0 < v_bas < 9.2, f"ex7 phénolphtaléine {v_haut} {v_bas}")
egal(ph_ammoniac_par_acide(0), 11.1, 1, "ex7 pH initial (texte alternatif)")

# =================================================================== exercice 8
ka8 = 10 ** -4.8
for c, p, t, pa in ((1e-1, 2.90, 0.013, 2.90), (1e-2, 3.41, 0.039, 3.40), (1e-3, 3.93, 0.118, 3.90),
                    (1e-4, 4.49, 0.327, 4.40)):
    x = (-ka8 + sqrt(ka8 ** 2 + 4 * ka8 * c)) / 2
    egal(-log10(x), p, 2, f"ex8 pH {c}")
    egal(x / c, t, 3, f"ex8 tau {c}")
    egal(0.5 * (4.8 - log10(c)), pa, 2, f"ex8 approx {c}")
ok(abs(3.93 - 3.90) <= 0.05 < abs(4.49 - 4.40), "ex8 validité")

# =================================================================== exercice 9
egal(0.10 * 82.0, 8.20, 2, "ex9 masse")
egal(0.10 * 60.0, 6.00, 2, "ex9 masse acide")
egal(6.00 / 1.05, 5.71, 2, "ex9 volume")
egal(4.8 + log10(0.090 / 0.110), 4.71, 2, "ex9 acide")
egal(4.8 + log10(0.110 / 0.090), 4.89, 2, "ex9 base")
egal(-log10(0.010 / 1.0), 2.0, 1, "ex9 eau")
ok(r(4.8 - (4.8 + log10(0.090 / 0.110)), 2) == 0.09, "ex9 variation 0,09")

# =================================================================== exercice 10
for p, v in ((2.9, 90.9), (3.9, 50.0), (4.9, 9.1)):
    egal(100 * frac_acide(p, PKA_LACTIQUE), v, 1, f"ex10 {p}")
egal(100 * frac_acide(7.0, PKA_LACTIQUE), 0.08, 2, "ex10 pH 7")

# =================================================================== exercice 11
egal(6.1 + log10(24 / 1.2), 7.40, 2, "ex11 A")
egal(6.1 + log10(18 / 1.5), 7.18, 2, "ex11 B")
egal(24 / 1.2, 20, 0, "ex11 rapport A")
egal(18 / 1.5, 12, 0, "ex11 rapport B")

# =================================================================== exercice 12
egal(10 ** (1.5 - GLY[0]), 0.16, 2, "ex12 rapport")
egal(1 / 10 ** (1.5 - GLY[0]), 6, 0, "ex12 six fois")
egal(100 / (1 + 0.16), 86, 0, "ex12 86 %")
g = fractions_glycine(1.5)
ok(g[0] > g[1] > g[2], "ex12 estomac")
g = fractions_glycine(7.4)
ok(g[1] > 0.99, "ex12 sang")
for pk, (i, j) in zip(GLY, ((0, 1), (1, 2))):
    f = fractions_glycine(pk)
    ok(abs(f[i] - f[j]) < 0.01 and abs(f[i] - 0.5) < 0.02, f"ex12 croisement {pk}")

# =================================================================== refonte du 2026-11-11 (cours et compléments)
egal(-log10(sqrt(1e-14)), 7.0, 1, "cours eau pure")
egal(-log10(1e-2 / 10), 3.0, 1, "cours dilution acide fort")
egal(-log10(1e-8), 8.0, 1, "cours limite 1e-8")
sci(10 ** (9.2 - 4.8), 2.5, m="cours K éthanoïque + ammoniac")
ok(10 ** 4.4 > 1e4, "cours quasi totale")
egal(100 / 11, 9.1, 1, "cours 9 %")
egal(100 * frac_acide(5.8, 4.8), 9.1, 1, "cours 5,8")
egal(100 * frac_acide(6.8, 4.8), 1.0, 0, "cours 1 %")
egal(9.2 + log10(0.050 / 0.10), 8.9, 1, "cours tampon NH4+")
egal(9.2 + log10(0.060 / 0.090), 9.0, 1, "cours tampon après HO-")
ok(0.08 < (9.2 + log10(0.060 / 0.090)) - (9.2 + log10(0.050 / 0.10)) < 0.15, "cours +0,1")
egal(14 + log10(0.010), 12.0, 1, "cours soude dans l'eau")
for c_ in (1e-1, 1e-2, 1e-3):
    pass
x1 = (-1.8e-4 + sqrt(1.8e-4 ** 2 + 4 * 1.8e-4 * 1e-1)) / 2
x2 = (-1.8e-4 + sqrt(1.8e-4 ** 2 + 4 * 1.8e-4 * 1e-2)) / 2
x3 = (-1.8e-4 + sqrt(1.8e-4 ** 2 + 4 * 1.8e-4 * 1e-3)) / 2
ok(0.5 <= r(log10(x1 / x2), 2) <= 0.6 and 0.5 <= r(log10(x2 / x3), 2) <= 0.6, "cours +0,5 à 0,6")
# exercices : compléments
egal(-log10(2.5e-3), 2.6, 1, "ex1 erreur -log[HO-]")
egal(-log10(5.0e-3), 2.3, 1, "ex2 erreur -log c")
egal(100 / 10 ** 0.5, 32, 0, "ex6 erreur 100/3,16")
egal(10 ** -1.8, 0.016, 3, "ex3 sang")
egal(1 / 10 ** -1.8, 63, 0, "ex3 60 fois")
egal(10 ** -3.10 / 1e-2, 0.079, 3, "ex4 tau")
egal(4.49 - 2.90, 1.59, 2, "ex8 +1,59")
egal(100 * frac_acide(4.4, PKA_LACTIQUE), 24, 0, "ex10 pH 4,4")
ok((4.27 - 4.06) / 2 > 0.1 and (4.27 - 4.06) / 2 < 0.11, "ex4 ±0,1")
egal(10 ** -3.4 / 1e-2 * 100, 4, 0, "ex5 4 %")
ok(18 / 1.5 == 12 and 24 / 1.2 == 20, "ex11 rapports")
# figures des corrigés
for i in (5911, 5914, 5915, 5918, 5919, 5920):
    bloc = EXOS.split(f"Id: {i}")[1].split("Solution:")[0].split("Étapes:")[1]
    ok("[IMAGE_" in bloc, f"figure de corrigé absente : {i}")

# =================================================================== programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
ok(len(blocs) == 6, f"{len(blocs)} blocs Python")
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")


def executer(code):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    return s.getvalue().strip()


consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)
ok(len(consoles) == 2, "2 sorties console")
# cours : taux d'avancement
ok(executer(blocs[0]) == consoles[0].strip(), f"cours : {executer(blocs[0])!r}")
# exercice 8 : programme complété avec la ligne du corrigé
code8 = next(b for b in blocs if "x = ..." in b)
ligne8 = re.search(r"```python\n(    x = \(-Ka \+ sqrt\(d\)\) / 2)\n```", EXOS).group(1)
ok(code8.splitlines()[5] == "    x = ...", "ex8 ligne 6")
ok(executer(code8.replace("    x = ...", ligne8)) == consoles[1].strip(), "ex8 affichage")
# exercice 10 et cours : calcul des pourcentages (sans tracer)
import numpy as np  # noqa: E402
code10 = next(b for b in blocs if "AH = ..." in b)
lignes10 = code10.splitlines()
ok(lignes10[5] == "AH = ..." and lignes10[6] == "A = ...", "ex10 lignes 6 et 7")
rep10 = re.search(r"```python\n(AH = .*)\n(A = .*)\n```", EXOS)
env = {"np": np, "pKa": 3.9, "pH": np.array([2.9, 3.9, 4.9])}
exec(rep10.group(1) + "\n" + rep10.group(2), env)
ok(np.allclose(env["AH"], [100 / 1.1, 50, 100 / 11]) and np.allclose(env["A"] + env["AH"], 100), "ex10 calcul")
code_c = next(b for b in blocs if "pKa = 4.8" in b)
env = {}
exec(code_c.replace("import matplotlib.pyplot as plt", "").split("plt.plot")[0], env)
ok(abs(env["AH"][np.argmin(abs(env["pH"] - 4.8))] - 50) < 2, "cours tracé")

# =================================================================== structure et largeur
titres = [t for t in re.findall(r"^=== (.+)$", EXOS, re.M) if t.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Force des acides et des bases" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
ok("$\\mathrm{p}K_{\\mathrm{A}} = 7{,}1$" in COURS, "BBT")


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


larges = []
for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            if visible(ligne) > 30:
                larges.append(f"{nom} ({visible(ligne)}) : {ligne.strip()[:110]}")
            OK[0] += 1
ok(not larges, "formules trop larges :\n" + "\n".join(larges))


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_441.txt').read_text(encoding='utf-8')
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
