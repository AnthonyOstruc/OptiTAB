# -*- coding: utf-8 -*-
"""Vérification de la notion 481 « Avancement et bilan de matière » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_483.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_421.txt").read_text(encoding="utf-8")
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


def developpe(corps):
    """Fe(OH)3 -> FeOHOHOH."""
    return re.sub(r"\(([A-Za-z0-9]+)\)(\d+)", lambda m: m.group(1) * int(m.group(2)), corps)


def espece2(t):
    if "(" in t:
        return espece(developpe(t))
    return espece(t)


def membre2(s):
    cpt, q = Counter(), 0
    for terme in s.split(" + "):
        terme = terme.strip()
        m = re.fullmatch(r"(\d+)\s+(\S+)", terme)
        k, sp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        c, qq = espece2(sp)
        for a in c:
            cpt[a] += k * c[a]
        q += k * qq
    return cpt, q


def bilan(eq):
    g, d = re.split(r" -> | = ", eq)
    return membre2(g) == membre2(d)


equations = []
for t_ in (COURS, FICHE, EXOS):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if " -> " in eq or " = " in eq:
            equations.append(eq)
    sans = re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if " -> " in eq or " = " in eq:
            equations.append(eq)
faux = sorted({e for e in equations if not bilan(e)})
ok(not faux, "équations non équilibrées :\n" + "\n".join(faux))
print(len(equations), "équations contrôlées")
ok(len(equations) >= 18, f"seulement {len(equations)} équations")
# ---------------------------------------------------------------- cours
ini = membre2("2 CH4 + 5 O2")
fin = membre2("2 CO2 + 4 H2O + O2")
ok(ini == fin and ini[0]["C"] == 2 and ini[0]["H"] == 8 and ini[0]["O"] == 10, "cours atomes du schéma")
egal(0.50 / 1, 0.50, 2, "cours hyp CH4")
egal(1.6 / 2, 0.80, 2, "cours hyp O2")
egal(1.6 - 2 * 0.50, 0.60, 2, "cours O2 final")
egal(2 * 0.50, 1.0, 1, "cours H2O final et stœchiométrique")
ok(1.6 / 2 < 1.0 / 1, "cours contre-exemple")
egal(2.43 / 24.3, 0.100, 3, "cours n(Mg)")
egal(0.60 / 24.0, 0.025, 3, "cours n(O2)")
egal(0.100 / 2, 0.050, 3, "cours hyp Mg")
egal(0.050 * 24.3, 1.2, 1, "cours m(Mg) restant")
egal(0.050 * 40.3, 2.0, 1, "cours m(MgO)")
egal(0.10 * 10.0, 1.0, 1, "cours n(Fe3+)")
egal(0.12 * 20.0, 2.4, 1, "cours n(HO-)")
egal(2.4 / 3, 0.80, 2, "cours hyp HO-")
egal(1.0 - 0.80, 0.20, 2, "cours Fe3+ restant")
sci(0.048 / 24.0, 2.0, m="cours H2")
egal(1.0 - 0.33, 0.67, 2, "cours ester")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "xmax = 0.5\nCH4 : 0.0\nO2 : 0.6\nCO2 : 0.5\nH2O : 1.0", f"cours programme : {s.getvalue()!r}")
ok("```console\nxmax = 0.5\nCH4 : 0.0\nO2 : 0.6\nCO2 : 0.5\nH2O : 1.0\n```" in COURS, "console du cours")
ok(repr(1.6 - 2 * 0.5) == "0.6000000000000001", "cours valeur flottante citée")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0].replace("nA, nB = 0.50, 1.6", "nA, nB = 1.0, 1.6"), {})
ok(s.getvalue().startswith("xmax = 0.8\n"), "cours nA = 1.0")
# ---------------------------------------------------------------- ex1
ok(6 / 2 == 3 and 4 - 3 == 1, "ex1 molécules")
ok(membre2("6 CO + 4 O2") == membre2("6 CO2 + O2"), "ex1 atomes")
ok(membre2("6 CO + 4 O2")[0]["O"] == 14, "ex1 14 oxygènes")
egal(6.0 / 2, 3.0, 1, "ex1 hyp")
egal(6.0 * 2, 12, 0, "ex1 erreur 12")
# ---------------------------------------------------------------- ex2
egal(1.5 / 5, 0.30, 2, "ex2 hyp O2")
egal(1.5 - 5 * 0.20, 0.50, 2, "ex2 O2 final")
egal(3 * 0.20, 0.60, 2, "ex2 CO2")
egal(4 * 0.20, 0.80, 2, "ex2 H2O")
egal(0.60 * 44.0, 26, 0, "ex2 masse")
egal(0.20 * 44.0, 8.8, 1, "ex2 erreur")
egal(5 * 0.20, 1.0, 1, "ex2 stœchiométrique")
# ---------------------------------------------------------------- ex3
nFe, nS = 2.8 / 55.8, 2.0 / 32.1
sci(nFe, 5.02, 3, "ex3 n(Fe)")
sci(nS, 6.23, 3, "ex3 n(S)")
ok(nFe < nS, "ex3 fer limitant")
sci(6.23e-2 - 5.02e-2, 1.21, 3, "ex3 S restant")
egal(1.21e-2 * 32.1, 0.39, 2, "ex3 m(S)")
egal(5.02e-2 * 87.9, 4.41, 2, "ex3 m(FeS)")
egal(4.41 + 0.39, 4.80, 2, "ex3 bilan")
# ---------------------------------------------------------------- ex4
sci(0.327 / 65.4, 5.00, 3, "ex4 n(Zn)")
egal(0.100 * 50.0, 5.00, 2, "ex4 n(H+)")
egal(5.00 / 2, 2.50, 2, "ex4 xmax")
egal(2.50e-3 * 24.0, 0.0600, 4, "ex4 V")
egal(2.50e-3 * 65.4, 0.164, 3, "ex4 m(Zn)")
egal(2 * 5.00 / 0.100, 100, 0, "ex4 V acide")
# ---------------------------------------------------------------- ex5
egal(5.0e-2 * 20.0, 1.0, 1, "ex5 Ag+")
egal(8.0e-2 * 10.0, 0.80, 2, "ex5 Cl-")
egal(0.80e-3 * 143.4, 0.115, 3, "ex5 m")
egal(0.80 * 143.4, 115, 0, "ex5 erreur")
sci(0.20 / 30.0, 6.7, m="ex5 [Ag+]")
# ---------------------------------------------------------------- ex6
egal(2 * 12.0 + 6 * 1.0 + 16.0, 46.0, 1, "ex6 M")
egal(2.3 / 46.0, 0.050, 3, "ex6 n")
egal(3 * 0.050, 0.15, 2, "ex6 O2")
egal(0.15 * 24.0, 3.6, 1, "ex6 V O2")
egal(3.6 / 0.20, 18, 0, "ex6 air")
nO2 = 2.0 / 24.0
sci(nO2, 8.3, m="ex6 n(O2)")
sci(nO2 / 3, 2.8, m="ex6 xmax")
sci(nO2 / 3, 2.78, 3, "ex6 xmax 3 chiffres")
sci(0.050 - nO2 / 3, 2.2, m="ex6 éthanol")
sci(2 * nO2 / 3, 5.6, m="ex6 CO2")
sci(3 * nO2 / 3, 8.3, m="ex6 H2O")
# ---------------------------------------------------------------- ex7
egal(4.5 / 3, 1.5, 1, "ex7 xmax")
egal(2.0 - 1.5, 0.5, 1, "ex7 N2")
egal(2 * 1.5, 3.0, 1, "ex7 NH3")
# ---------------------------------------------------------------- ex8
code8 = blocs[1]
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8, {})
ok(s.getvalue().strip() == "6 0 2", f"ex8 : {s.getvalue()!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("nA, nB = 12, 20", "nA, nB = 12, 17"), {})
ok(s.getvalue().strip() == "6 0 -1", f"ex8 nB = 17 : {s.getvalue()!r}")
egal(min(12 / 2, 17 / 3), 5.67, 2, "ex8 min")
egal(12 - 2 * 17 / 3, 0.67, 2, "ex8 Al restant")
egal(3 * 6, 18, 0, "ex8 cuivre formé")
ok("xmax = min(nA / a, nB / b)" in EXOS, "ex8 ligne proposée")
# ---------------------------------------------------------------- ex9
egal(130 / 65.0, 2.00, 2, "ex9 n")
egal(3 * 1.00 * 24.0, 72.0, 1, "ex9 V")
egal(2.00 * 23.0, 46.0, 1, "ex9 Na")
egal(2 * 2.00 / 10, 0.400, 3, "ex9 KNO3")
egal(0.400 * 101.1, 40.4, 1, "ex9 m KNO3")
egal(2.00 / 10, 0.200, 3, "ex9 x2")
egal(3.20 * 24.0, 76.8, 1, "ex9 V total")
# ---------------------------------------------------------------- ex10
egal(0.33 / 0.50, 0.66, 2, "ex10 rapport 1")
egal(0.45 / 0.50, 0.90, 2, "ex10 rapport 2")
egal(0.50 - 0.33, 0.17, 2, "ex10 restants")
# ---------------------------------------------------------------- ex11
n11 = 200 / 159.6
egal(54.0 / 27.0, 2.00, 2, "ex11 Al")
egal(n11, 1.253, 3, "ex11 Fe2O3")
egal(2 * 55.8, 111.6, 1, "ex11 Fe")
egal((n11 - 1.00) * 159.6, 40.4, 1, "ex11 Fe2O3 restant")
egal(111.6 + 102.0 + 40.4, 254.0, 1, "ex11 bilan")
egal(2 * n11 * 27.0, 67.7, 1, "ex11 stœchiométrique")
egal(0.25 * 159.6, 39.9, 1, "ex11 erreur d’arrondi")
# ---------------------------------------------------------------- ex12
sci(0.500 / 100.1, 5.00, 3, "ex12 CaCO3")
sci(0.20 * 20.0e-3, 4.0, m="ex12 H+")
sci(4.0e-3 / 2, 2.0, m="ex12 xmax")
egal(2.0e-3 * 44.0, 0.088, 3, "ex12 Δm attendue")
sci(0.085 / 44.0, 1.9, m="ex12 xf")
egal(0.085 / 44.0 / 2.0e-3, 0.97, 2, "ex12 rapport")
egal(2 * 5.00e-3 / 0.20 * 1e3, 50, 0, "ex12 V")
egal(5.00e-3 / 0.20 * 1e3, 25, 0, "ex12 erreur")
sci(5.00e-3 - 2.0e-3, 3.0, m="ex12 CaCO3 restant")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Avancement et bilan de matière" in FICHE, "titre fiche")
ok("Titre: Avancement et bilan de matière" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_483.txt').read_text(encoding='utf-8')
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
