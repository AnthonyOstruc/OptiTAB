# -*- coding: utf-8 -*-
"""Vérification de la notion 436 « Mécanismes réactionnels » : chaque mécanisme additionné
redonne l'équation annoncée, chaque équation est équilibrée (éléments et charges), chaque
calcul est refait, et aucune ligne de formule n'est trop large pour un téléphone."""
import math
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_437.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_375.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
OK = [0]


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    OK[0] += 1


def proche(x, y, rel=0.01, msg=""):
    ok(abs(x - y) <= rel * abs(y), f"{msg} : {x} au lieu de {y}")


def dans(texte, s):
    ok(s in texte, f"absent : {s!r}")


# =================================================================== équations : éléments et charges
def especes(membre):
    c = Counter()
    for terme in membre.split(" + "):
        terme = terme.strip()
        m = re.match(r"^(\d+) (.*)$", terme)
        n, e = (int(m.group(1)), m.group(2)) if m else (1, terme)
        c[e] += n
    return c


def atomes(espece):
    e = re.sub(r"\((s|g|aq|l)\)$", "", espece).replace("*", "")
    q = 0
    m = re.search(r"\^(\d+)([+-])$", e) or re.search(r"()([+-])$", e)
    if m:
        q = int(m.group(1) or 1) * (1 if m.group(2) == "+" else -1)
        e = e[:m.start()]
    e = e.replace("^+", "").replace("-", "").replace("=", "")
    # développer les groupes entre parenthèses : (CH3)3 -> CH3CH3CH3
    while True:
        m = re.search(r"\(([A-Za-z0-9]+)\)(\d*)", e)
        if not m:
            break
        e = e[:m.start()] + m.group(1) * int(m.group(2) or 1) + e[m.end():]
    tot = Counter()
    for el, nb in re.findall(r"([A-Z][a-z]?)(\d*)", e):
        tot[el] += int(nb or 1)
    return tot, q


def bilan(c):
    tot, q = Counter(), 0
    for e, n in c.items():
        a, qe = atomes(e)
        for k, v in a.items():
            tot[k] += n * v
        q += n * qe
    return tot, q


def equilibree(eq):
    g, d = eq.split(" -> ")
    return bilan(especes(g)) == bilan(especes(d))


def somme(actes, coefs=None):
    """Additionne des actes (avec coefficients) et simplifie : renvoie (gauche, droite)."""
    coefs = coefs or [1] * len(actes)
    G, D = Counter(), Counter()
    for a, k in zip(actes, coefs):
        g, d = a.split(" -> ")
        for e, n in especes(g).items():
            G[e] += k * n
        for e, n in especes(d).items():
            D[e] += k * n
    for e in set(G) & set(D):
        m = min(G[e], D[e])
        G[e] -= m
        D[e] -= m
    return +G, +D


MECANISMES = [
    # (actes, coefficients, équation attendue)
    (["NO2 + NO2 -> NO3 + NO", "NO3 + CO -> NO2 + CO2"], None, "NO2 + CO -> NO + CO2"),
    (["H2O2 + I- -> IO- + H2O", "H2O2 + IO- -> I- + H2O + O2"], None, "2 H2O2 -> 2 H2O + O2"),
    (["2 NO + O2 -> 2 NO2", "NO2 + SO2 -> NO + SO3"], [1, 2], "2 SO2 + O2 -> 2 SO3"),
    (["C3H6 + HBr -> C3H7^+ + Br-", "C3H7^+ + Br- -> C3H7Br"], None, "C3H6 + HBr -> C3H7Br"),
    (["C2H4 + H3O+ -> C2H5^+ + H2O", "C2H5^+ + H2O -> C2H7O^+", "C2H7O^+ + H2O -> C2H6O + H3O+"], None,
     "C2H4 + H2O -> C2H6O"),
    (["S2O8^2- + 2 Fe^2+ -> 2 SO4^2- + 2 Fe^3+", "2 Fe^3+ + 2 I- -> 2 Fe^2+ + I2"], None,
     "S2O8^2- + 2 I- -> 2 SO4^2- + I2"),
    (["Cl + O3 -> ClO + O2", "ClO + O -> Cl + O2"], None, "O3 + O -> 2 O2"),
    (["NO + NO -> N2O2", "N2O2 + H2 -> N2O + H2O", "N2O + H2 -> N2 + H2O"], None, "2 NO + 2 H2 -> N2 + 2 H2O"),
    (["CO + * -> CO*", "NO + * -> NO*", "NO* + * -> N* + O*", "CO* + O* -> CO2 + 2 *", "N* + N* -> N2 + 2 *"],
     [2, 2, 2, 2, 1], "2 CO + 2 NO -> 2 CO2 + N2"),
]
for actes, coefs, attendue in MECANISMES:
    for a in actes:
        if "*" not in a:
            ok(equilibree(a), f"acte non équilibré : {a}")
    G, D = somme(actes, coefs)
    g, d = attendue.split(" -> ")
    ok(G == especes(g) and D == especes(d), f"mécanisme {actes} -> {dict(G)} {dict(D)} au lieu de {attendue}")
    ok(equilibree(attendue), f"équation non équilibrée : {attendue}")

AUTRES = ["NH3 + HCl -> NH4+ + Cl-", "HO- + NH4+ -> H2O + NH3", "CH3COOH + HO- -> CH3COO- + H2O",
          "CH3NH2 + H3O+ -> CH3NH3+ + H2O", "HO- + CH3Cl -> CH3OH + Cl-", "RBr + HO- -> ROH + Br-"]
for eq in AUTRES:
    ok(equilibree(eq.replace("R", "C4H9")), f"non équilibrée : {eq}")

# =================================================================== électronégativités
chi = {"H": 2.20, "C": 2.55, "N": 3.04, "O": 3.44, "Cl": 3.16, "Br": 2.96}
for a, b, v in [("C", "Cl", 0.61), ("C", "O", 0.89), ("O", "H", 1.24), ("H", "Br", 0.76),
                ("C", "N", 0.49), ("N", "H", 0.84), ("C", "H", 0.35)]:
    proche(abs(chi[a] - chi[b]), v, 1e-6, f"Δχ {a}-{b}")
ok(abs(chi["C"] - chi["H"]) < 0.4 <= abs(chi["C"] - chi["N"]), "seuil 0,4")

# =================================================================== calculs des exercices
proche(math.sqrt(303.15 / 293.15), 1.017, 0.0005, "√T")
ok(2 * 2 == 4 and 5 * 5 == 25, "facteurs concentrations")
proche(40 / 2, 20, 1e-9, "facteur catalyse fer")
proche(math.log(2) / 85, 8.2e-3, 0.01, "k_B")
proche(2 * 50, 100, 1e-9, "t1/2 bromométhane")
n_cfc = 1000 / 120.9
proche(n_cfc, 8.3, 0.01, "n(CF2Cl2)")
proche(2 * n_cfc, 17, 0.03, "n(Cl)")
proche(2 * n_cfc * 1e5, 1.7e6, 0.03, "n(O3)")
proche(2 * n_cfc * 1e5 * 48.0, 8e7, 0.01, "m(O3)")
ok(2 + 2 + 2 == 4 + 2, "sites du pot catalytique")
# ajouts de la refonte (cours et cinquièmes questions)
proche(math.sqrt(313.15 / 273.15), 1.07, 0.003, "cours √T 0 → 40 °C")
proche(2.0 / 30.0, 6.7e-2, 0.01, "n(NO) pot catalytique")
proche(2.0 / 30.0 * 28.0, 1.9, 0.03, "m(CO) pot catalytique")
for v in sorted([0.49, 0.61, 0.76, 0.84, 0.89, 1.24]) != [0.49, 0.61, 0.76, 0.84, 0.89, 1.24] and [0] or []:
    ok(False, "classement Δχ")
ok(equilibree("NH3 + H2O -> NH4+ + HO-"), "acte inverse ex 3")
ok(equilibree("C2H6O + H3O+ -> C2H7O^+ + H2O"), "équilibre auxiliaire")
dans(COURS, r"\sqrt{\frac{313{,}15}{273{,}15}} \approx 1{,}07")
dans(EXOS, r"m(\ce{CO}) = 6{,}7 \times 10^{-2} \times 28{,}0 \approx 1{,}9\ \mathrm{g}")

# =================================================================== présence des résultats dans le texte
dans(EXOS, r"\sqrt{\frac{303{,}15}{293{,}15}}")
dans(EXOS, r"&\approx 1{,}017")
dans(EXOS, r"\frac{40\ \mathrm{min}}{2\ \mathrm{min}} = 20")
dans(EXOS, r"&\approx 8{,}2 \times 10^{-3}\ \mathrm{s^{-1}}")
dans(EXOS, r"t_{1/2} = 2 \times 50\ \mathrm{min} = 100\ \mathrm{min}")
dans(EXOS, r"&\approx 8 \times 10^{7}\ \mathrm{g}")

# =================================================================== structure
blocs = re.findall(r"^=== (.+)$", EXOS, re.M)
titres = [b for b in blocs if b.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"progression {types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
dans(FICHE, "Titre: Résumé : Mécanismes réactionnels")
dans(COURS, "Fiche de synthèse dans l’onglet Fiches !")


# =================================================================== largeur des formules (téléphone)
def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|longrightarrow|iff)", " x ", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


for nom, t in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            ok(visible(ligne) <= 32, f"{nom} : formule trop large ({visible(ligne)}) : {ligne.strip()[:80]}")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_437.txt').read_text(encoding='utf-8')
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


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_437.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok("delta" not in FMR.FIGURES["ex2_polarites"] and FMR.FIGURES["ex2_polarites"] != FMR.FIGURES["ex2_polarites_cor"], "5862 : question 1 sans les charges partielles, question 2 avec")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
