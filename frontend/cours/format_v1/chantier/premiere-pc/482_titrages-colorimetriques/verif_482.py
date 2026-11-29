# -*- coding: utf-8 -*-
"""Vérification de la notion 482 « Titrages colorimétriques » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_484.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_422.txt").read_text(encoding="utf-8")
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
ok(len(equations) >= 18, f"seulement {len(equations)} équations")
ok("MnO4- + 8 H+ + 5 Fe^2+ -> Mn^2+ + 5 Fe^3+ + 4 H2O" in equations, "équation recollée de l’exercice 3")
# ---------------------------------------------------------------- cours
nE = 2.00e-2 * 12.5e-3
sci(nE, 2.50, 3, "cours nE")
sci(5 * nE, 1.25, 3, "cours n(Fe2+)")
egal(5 * nE / 10.0e-3, 0.125, 3, "cours c1")
egal(0.0200 * 5.0, 0.10, 2, "cours MnO4- à 5 mL")
egal(1.25 - 5 * 0.10, 0.75, 2, "cours Fe2+ à 5 mL")
egal(0.0200 * 20.0, 0.40, 2, "cours MnO4- à 20 mL")
egal(1.25 / 5, 0.25, 2, "cours MnO4- consommés")
egal(0.40 - 0.25, 0.15, 2, "cours excès")
sci(0.100 * 8.0e-3, 8.0, m="cours thiosulfate")
sci(0.100 * 8.0e-3 / 2, 4.0, m="cours diiode")
sci(0.100 * 8.0e-3 / 2 / 10.0e-3, 4.0, m="cours c(I2)")
sci(1.00e-2 * 14.1e-3, 1.41, 3, "cours vitamine C prise")
sci(20 * 1.41e-4, 2.82, 3, "cours vitamine C fiole")
egal(2.82e-3 * 176.1 * 1e3, 497, 0, "cours masse")
egal(abs(497 - 500) / 500 * 100, 0.6, 1, "cours écart")
egal(0.05 / 5 * 100, 1, 0, "cours 1 %")
egal(0.05 / 15 * 100, 0.3, 1, "cours 0,3 %")
# ---------------------------------------------------------------- ex2
egal(5.00e-2 * 20.0e-3, 1.00e-3, 5, "ex2 n")
egal(5.00e-2 * 20.0, 1.00, 2, "ex2 erreur 1 mol")
egal(1.00e-3 / 5 / 2.00e-2 * 1e3, 10.0, 1, "ex2 VE")
egal(1.00e-3 / 2.00e-2 * 1e3, 50.0, 1, "ex2 erreur 50 mL")
sci(2.00e-2 * 15.0e-3, 3.00, 3, "ex2 versés à 15 mL")
sci(3.00e-4 - 2.00e-4, 1.00, 3, "ex2 excès")
# ---------------------------------------------------------------- ex3
egal(12.80 - 0.60, 12.20, 2, "ex3 VE")
sci(2.00e-2 * 12.20e-3, 2.44, 3, "ex3 nE")
sci(5 * 2.44e-4, 1.22, 3, "ex3 n(Fe)")
egal(1.22e-3 / 10.0e-3, 0.122, 3, "ex3 c1")
egal(5 * 2.00e-2 * 12.80 / 10.0, 0.128, 3, "ex3 erreur")
egal((0.128 - 0.122) / 0.122 * 100, 5, 0, "ex3 5 %")
egal(0.60 / 12.20 * 100, 5, 0, "ex3 0,60 sur 12")
# ---------------------------------------------------------------- ex4
sci(2.00e-2 * 17.6e-3, 3.52, 3, "ex4 nE")
sci(2.5 * 3.52e-4, 8.80, 3, "ex4 n(H2O2)")
sci(8.80e-4 / 10.0e-3, 8.80, 3, "ex4 c1")
egal(10 * 8.80e-2, 0.880, 3, "ex4 c0")
egal(0.880 / 2, 0.440, 3, "ex4 n(O2)")
egal(0.440 * 22.4, 9.9, 1, "ex4 volume")
egal(abs(9.9 - 10) / 10 * 100, 1, 0, "ex4 écart")
# ---------------------------------------------------------------- ex5
sci(5.00e-2 * 8.40e-3, 4.20, 3, "ex5 nE")
sci(4.20e-4 / 2, 2.10, 3, "ex5 n(I2)")
sci(2.10e-4 / 20.0e-3, 1.05, 3, "ex5 c1")
egal(1.05e-2 * 253.8, 2.66, 2, "ex5 Cm")
egal(2 * 126.9, 253.8, 1, "ex5 M(I2)")
# ---------------------------------------------------------------- ex6
sci(2.00e-3 * 14.3e-3, 2.86, 3, "ex6 nE")
sci(5 * 2.86e-5, 1.43, 3, "ex6 prise")
sci(10 * 1.43e-4, 1.43, 3, "ex6 gélule")
egal(1.43e-3 * 55.8 * 1e3, 79.8, 1, "ex6 masse")
egal(abs(79.794 - 80) / 80 * 100, 0.3, 1, "ex6 écart")
# ---------------------------------------------------------------- ex8
code8 = blocs_py = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs_py:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
code8 = [b for b in blocs_py if "nFe = 1.25" in b][0]
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8, {})
attendu = "0 Fe2+ restant 1.25\n5 Fe2+ restant 0.75\n10 Fe2+ restant 0.25\n15 MnO4- en excès 0.05\n20 MnO4- en excès 0.15"
ok(s.getvalue().strip() == attendu, f"ex8 : {s.getvalue()!r}")
ok("```console\n" + attendu + "\n```" in EXOS, "ex8 console")
code8b = code8.replace("for V in range(0, 21, 5):", "for k in range(0, 41):\n    V = k / 2")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8b, {})
ok("12.5 Fe2+ restant 0.0" in s.getvalue(), "ex8 pas de 0,5 mL")
try:
    exec("range(0, 21, 0.5)", {})
    ok(False, "range décimal")
except TypeError:
    OK[0] += 1
egal(1.25 / (5 * 0.0200), 12.5, 1, "ex8 VE")
# ---------------------------------------------------------------- ex9
sci(1.00e-2 * 6.1e-3, 6.1, m="ex9 nE")
sci(6.1e-5 / 25.0e-3, 2.44, 3, "ex9 c")
egal(2.44e-3 * 64.1 * 1e3, 156, 0, "ex9 Cm")
ok(156 < 200, "ex9 conforme")
# ---------------------------------------------------------------- ex10
sci(2.00e-2 * 3.2e-3, 6.4, m="ex10 nE")
sci(6.4e-5 / 50.0e-3, 1.28, 3, "ex10 c")
egal(1.28e-3 * 35.5 * 1e3, 45, 0, "ex10 Cm")
egal(1.28e-3 * 35.5 * 1e3, 45.4, 1, "ex10 Cm 45,4")
egal(abs(45.4 - 45) / 45 * 100, 1, 0, "ex10 écart")
# ---------------------------------------------------------------- ex11
sci(5.00e-3 * 9.1e-3, 4.55, 3, "ex11 nE")
sci(4.55e-5 / 20.0e-3, 2.28, 3, "ex11 c")
egal(2.275e-3 * 176.1, 0.401, 3, "ex11 Cm")
egal(0.401 * 0.100 * 1e3, 40, 0, "ex11 masse")
egal(7.3 / 9.1, 0.80, 2, "ex11 rapport")
egal(40 * 0.80, 32, 0, "ex11 32 mg")
egal((2.275 - 2) / 2.275 * 100, 12, 0, "ex11 12 %")
# ---------------------------------------------------------------- ex12
sci(0.1261 / 126.1, 1.00, 3, "ex12 n fiole")
sci(1.00e-3 / 10, 1.00, 3, "ex12 prise")
sci(2 / 5 * 1.00e-4, 4.00, 3, "ex12 nE")
sci(4.00e-5 / 19.6e-3, 2.04, 3, "ex12 c")
egal(abs(2.04 - 2.00) / 2.00 * 100, 2, 0, "ex12 écart")
egal(4.00e-5 / 2.00e-3 * 1e3, 20.0, 1, "ex12 V attendu")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Titrages colorimétriques" in FICHE, "titre fiche")
ok("Titre: Titrages colorimétriques" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_484.txt').read_text(encoding='utf-8')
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
