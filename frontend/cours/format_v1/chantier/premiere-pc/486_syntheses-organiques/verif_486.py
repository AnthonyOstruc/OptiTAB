# -*- coding: utf-8 -*-
"""Vérification de la notion 486 « Synthèses organiques » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_488.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_426.txt").read_text(encoding="utf-8")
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


# ---------------------------------------------------------------- équations chimiques (mhchem)
def espece(t):
    """'Cr2O7^2-' -> (Counter des atomes, charge)."""
    if t == "e-":
        return Counter(), -1
    if "^" in t:
        corps, c = t.split("^")
        q = int(c[:-1] or 1) * (1 if c[-1] == "+" else -1)
    elif t[-1] in "+-":
        corps, q = t[:-1], (1 if t[-1] == "+" else -1)
    else:
        corps, q = t, 0
    at = re.findall(r"([A-Z][a-z]?)(\d*)", corps)
    ok("".join(a + n for a, n in at) == corps, f"formule illisible : {t}")
    cpt = Counter()
    for a, n in at:
        cpt[a] += int(n or 1)
    return cpt, q


def membre(s):
    cpt, q = Counter(), 0
    for terme in s.split(" + "):
        terme = terme.strip()
        m = re.fullmatch(r"(\d+)\s+(\S+)", terme)
        k, sp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        c, qq = espece(sp)
        for a in c:
            cpt[a] += k * c[a]
        q += k * qq
    return cpt, q


def bilan(eq):
    g, d = re.split(r" -> | = ", eq)
    return membre(g) == membre(d)




from math import exp
# ---------------------------------------------------------------- équations écrites dans le chapitre
equations = []
for t_ in (COURS, FICHE, EXOS):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if " -> " in eq or " = " in eq:
            equations.append(eq)
    sans = re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S)
    prec = ""
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if eq.startswith("-> ") or eq.startswith("= "):
            eq = prec + " " + eq
        prec = eq
        if (" -> " in eq or " = " in eq) and not eq.startswith(("->", "=")):
            equations.append(eq)
faux = sorted({e for e in equations if not bilan(e)})
ok(not faux, "équations non équilibrées :\n" + "\n".join(faux))
print(len(equations), "équations contrôlées")
for att in ("C2H4O2 + C5H12O -> C7H14O2 + H2O", "CH3COOH + HCO3^- -> CH3COO^- + CO2 + H2O",
            "C7H6O3 + C4H6O3 -> C9H8O4 + C2H4O2", "C6H7NO + C4H6O3 -> C8H9NO2 + C2H4O2",
            "5 C7H8O + 4 MnO4^- + 12 H^+ -> 5 C7H6O2 + 4 Mn^2+ + 11 H2O"):
    ok(att in equations, f"équation absente : {att}")

# ---------------------------------------------------------------- masses molaires
MA = {"C": 12.0, "H": 1.0, "O": 16.0, "N": 14.0}
M = lambda f: sum(MA[a] * n for a, n in espece(f)[0].items())
for f, v in (("C7H8O", 108.0), ("C7H6O2", 122.0), ("C2H4O2", 60.0), ("C5H12O", 88.0), ("C7H14O2", 130.0),
             ("C7H6O3", 138.0), ("C4H6O3", 102.0), ("C9H8O4", 180.0), ("C6H7NO", 109.0), ("C8H9NO2", 151.0)):
    egal(M(f), v, 1, f"M({f})")


def brute(sd):
    t = sd.replace("-", "").replace("=", "")
    t = re.sub(r"\(([A-Za-z0-9]+)\)", r"\1", t)
    cpt = Counter()
    for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", t):
        cpt[a] += int(n or 1)
    return cpt


# formules semi-développées dessinées dans les figures
ok(brute("CH3-COOH") == espece("C2H4O2")[0], "acide éthanoïque")
ok(brute("HO-CH2-CH2-CH(CH3)-CH3") == espece("C5H12O")[0], "3-méthylbutan-1-ol")
ok(brute("CH3-CO-O-CH2-CH2-CH(CH3)-CH3") == espece("C7H14O2")[0], "ester de banane")
ok(brute("C6H5-CH2-OH") == espece("C7H8O")[0], "alcool benzylique")
ok(brute("C6H5-COOH") == espece("C7H6O2")[0], "acide benzoïque")

# ---------------------------------------------------------------- cours : aspirine
n1 = 3.00 / 138
n2 = 1.08 * 7.0 / 102
sci(n1, 2.17, 3, "cours n1")
sci(n2, 7.41, 3, "cours n2")
egal(min(n1, n2) * 180, 3.91, 2, "cours m_max")
egal(2.17e-2 * 180, 3.91, 2, "cours m_max arrondi")
egal(2.90 / (min(n1, n2) * 180), 0.74, 2, "cours rendement")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
ok(len(blocs) == 1, "un programme")
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(blocs[0], {})
ok(s_.getvalue().strip() == "3.91\n0.74", f"programme : {s_.getvalue()!r}")
ok("```console\n3.91\n0.74\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercice 3 : rapport frontal (et figure)
egal(4.2 / 6.0, 0.70, 2, "ex3 Rf")
ok(abs(2.7 / 3.8 - 0.70) < 0.015, "ex3 figure cohérente avec Rf")
# ---------------------------------------------------------------- exercice 4 : acide benzoïque
n0 = 2.16 / 108.0
sci(n0, 2.00, 3, "ex4 n0")
sci(n0 / 5, 4.00, 3, "ex4 xmax")
egal(n0 * 122.0, 2.44, 2, "ex4 m_max")
egal(1.71 / 2.44, 0.70, 2, "ex4 rendement")
# ---------------------------------------------------------------- exercice 6 : recristallisation
egal(56 / 1.7, 33, 0, "ex6 rapport")
egal(2.0 / 56 * 1000, 36, 0, "ex6 V_min mL")
egal(1.7 * 0.040, 0.068, 3, "ex6 perte à 0 °C")
egal(2.0 - 0.068, 1.9, 1, "ex6 récupéré")
egal(3.4 * 0.040, 0.14, 2, "ex6 perte à 20 °C")
egal(1.7 * 0.200, 0.34, 2, "ex6 perte 200 mL")
egal(0.34 / 2.0 * 100, 17, 0, "ex6 17 %")
egal(0.068 / 2.0 * 100, 3, 0, "ex6 3 %")
egal(1.7 * exp(0.0349 * 100), 56, 0, "figure solubilité 100 °C")
egal(1.7 * exp(0.0349 * 20), 3.4, 1, "figure solubilité 20 °C")
# ---------------------------------------------------------------- exercice 8 : arôme de banane
n1 = 1.05 * 20.0 / 60.0
m2 = 0.81 * 15.0
n2 = m2 / 88.0
egal(1.05 * 20.0, 21.0, 1, "ex8 m1")
egal(n1, 0.350, 3, "ex8 n1")
egal(m2, 12.15, 2, "ex8 m2")
egal(n2, 0.138, 3, "ex8 n2")
egal(n2 * 130.0, 17.9, 1, "ex8 m_max")
egal(0.138 * 130.0, 17.9, 1, "ex8 m_max arrondi")
egal(0.87 * 12.0, 10.4, 1, "ex8 m_exp")
egal(0.87 * 12.0 / (n2 * 130.0), 0.58, 2, "ex8 rendement")
egal(10.4 / 17.9, 0.58, 2, "ex8 rendement arrondi")
# ---------------------------------------------------------------- exercice 11 : aspirine
n1 = 2.76 / 138
n2 = 1.08 * 6.0 / 102
sci(n1, 2.00, 3, "ex11 n1")
sci(n2, 6.35, 3, "ex11 n2")
egal(n1 * 180, 3.60, 2, "ex11 m_max")
egal(2.52 / 3.60, 0.70, 2, "ex11 rendement")
egal(3.05 / 3.60, 0.85, 2, "ex11 rendement brut")
# ---------------------------------------------------------------- exercice 12 : paracétamol
n1 = 2.18 / 109
n2 = 1.08 * 3.0 / 102
sci(n1, 2.00, 3, "ex12 n1")
sci(n2, 3.18, 3, "ex12 n2")
egal(n1 * 151, 3.02, 2, "ex12 m_max")
egal(2.27 / 3.02, 0.75, 2, "ex12 rendement")
egal(n1 * 109, 2.18, 2, "ex12 piège")
ok(2.27 / 2.18 > 1, "ex12 piège > 1")
# ---------------------------------------------------------------- cohérence texte / figures
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ("kofler(122,", "kofler(131,", "kofler(135,", "kofler(169,", "(16, 77)", "(30, 118)", "rendement(2.44, 1.71",
           "rendement(3.02, 2.27", "rendement(17.9, 10.4", "rendement(3.60, 2.52"):
    ok(t_ in FIG, f"figure : {t_}")
ok("$131$ °C" in EXOS and "$135$ °C" in EXOS and "$169$ °C" in EXOS and "$118$ °C" in EXOS, "valeurs des figures citées")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Synthèses organiques" in FICHE, "titre fiche")
ok("Titre: Synthèses organiques" in COURS, "titre cours")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
ok("SWEELCO" not in TOUT.upper(), "marque")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")
    if "Id: " in bloc:
        ok(len(nums) >= 1, "exercice sans schéma : " + re.search(r"Id: (\S+)", bloc).group(1))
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
        ok("::: attention Erreur fréquente" in sec, f"{ident} Q{k} sans erreur fréquente")
ok("Erreur fréquente\nErreur fréquente" not in EXOS, "préfixe doublé")
for t_ in (COURS, FICHE, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large : {ligne}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|rightarrow|to|iff)\b", " x ", s)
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
_COURS = (_ICI / 'cours_488.txt').read_text(encoding='utf-8')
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
