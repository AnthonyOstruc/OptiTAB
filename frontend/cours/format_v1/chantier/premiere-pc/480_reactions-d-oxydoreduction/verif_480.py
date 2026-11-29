# -*- coding: utf-8 -*-
"""Vérification de la notion 480 « Réactions d'oxydoréduction » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_482.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_420.txt").read_text(encoding="utf-8")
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


INTERMEDIAIRES = {  # étapes d'équilibrage volontairement incomplètes
    "MnO4- = Mn^2+",
    "Cr2O7^2- = 2 Cr^3+ + 7 H2O",
    "Cl2 = 2 Cl-",
    "2 H+ = H2",
    "2 ClO- = Cl2 + 2 H2O",
}
equations = []
for t_ in (COURS, FICHE, EXOS):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", m.group(1)))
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
faux = sorted({e for e in equations if not bilan(e)} - INTERMEDIAIRES)
ok(not faux, "équations non équilibrées :\n" + "\n".join(faux))
for e in equations:
    if " -> " in e:
        ok("e-" not in e.split(), f"électrons dans une équation de réaction : {e}")
print(len(equations), "équations contrôlées")
ok(len(equations) >= 120, f"seulement {len(equations)} équations trouvées")
for i_ in INTERMEDIAIRES:
    ok(i_ in equations, f"intermédiaire absent : {i_}")
# formules brutes (exercice 3, question 5)
ok(espece("CH3COOH")[0] == espece("C2H4O2")[0] and espece("CH3CH2OH")[0] == espece("C2H6O")[0], "formules brutes")
# ---------------------------------------------------------------- cours
egal(-1 + 8 + 10, 17, 0, "cours charges gauche")
egal(2 + 15, 17, 0, "cours charges droite")
egal(-1 + 8 - 5, 2, 0, "cours contrôle permanganate")
egal(4 * 2 + 4, 12, 0, "cours dioxygène gauche")
egal(4 * 3, 12, 0, "cours dioxygène droite")
egal(0.54 / 27.0, 0.020, 3, "cours n(Al)")
egal(1.5 * 0.020, 0.030, 3, "cours n(Cu)")
egal(0.030 * 63.5, 1.9, 1, "cours m(Cu)")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "17 17", f"cours programme : {s.getvalue()!r}")
ok("```console\n17 17\n```" in COURS, "console du cours")
# ---------------------------------------------------------------- ex2 lame de zinc
n2 = 0.100 * 0.0500
sci(n2, 5.0, m="ex2 n")
egal(n2 * 63.5, 0.318, 3, "ex2 m(Cu)")
egal(n2 * 65.4, 0.327, 3, "ex2 m(Zn)")
sci(2.00 / 65.4, 3.06, 3, "ex2 Q6 zinc de la lame")
egal(2.00 - 0.327 + 0.318, 1.99, 2, "ex2 Q6 masse finale")
ok(0.009 / 2.00 < 0.005, "ex2 Q6 moins de 0,5 %")
# ---------------------------------------------------------------- ex4 permanganate
n4 = 5.00e-2 * 0.0200
sci(n4, 1.0, m="ex4 n(Fe2+)")
sci(n4 / 5, 2.0, m="ex4 n(MnO4-)")
egal(n4 / 5 / 2.00e-2 * 1e3, 10.0, 1, "ex4 V")
# ---------------------------------------------------------------- ex5 diiode
n5 = 1.0e-2 * 0.0200
sci(n5, 2.0, m="ex5 n(I2)")
egal(2 * n5 / 2.0e-2 * 1e3, 20, 0, "ex5 V")
egal(n5 / 2.0e-2 * 1e3, 10, 0, "ex5 erreur 10 mL")
# ---------------------------------------------------------------- ex6 zinc et acide
egal(0.654 / 65.4, 0.0100, 4, "ex6 n(Zn)")
egal(0.654 / 65.4 * 24.0, 0.240, 3, "ex6 V")
# ---------------------------------------------------------------- ex8 Python
code8 = blocs[1].replace("qg = ...", "qg = qg + g[e] * q[e]")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8, {})
ok(s.getvalue().strip() == "-4 -4", f"ex8 : {s.getvalue()!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("g = {'I2': 1, 'S2O3--': 2}", "g = {'I2': 1, 'S2O3--': 1}"), {})
ok(s.getvalue().strip() == "-2 -4", f"ex8 Q4 : {s.getvalue()!r}")
ok("    qg = qg + g[e] * q[e]" in EXOS, "ex8 ligne complétée")
# ---------------------------------------------------------------- ex9 éthylotest
egal(-4 + 16, 12, 0, "ex9 charge")
sci(1.5 * 1.0e-5, 1.5, m="ex9 n(éthanol)")
sci(1.5e-5 * 46.0, 6.9, m="ex9 m")
# ---------------------------------------------------------------- ex10 Javel
sci(0.26 * 0.025, 6.5, m="ex10 n")
egal(0.26 * 0.025 * 24.0, 0.16, 2, "ex10 V")
# ---------------------------------------------------------------- ex11 zinc sacrificiel
egal(5000 / 65.4, 76.5, 1, "ex11 n(Zn)")
egal(2 * 76.5, 153, 0, "ex11 électrons")
sci(2 * 5000 / 65.4, 1.5, m="ex11 1,5e2")
# ---------------------------------------------------------------- ex12 complément de fer
sci(0.080 / 55.8, 1.43, 3, "ex12 n(Fe2+)")
sci(0.080 / 55.8 / 2, 7.2, m="ex12 n(H2O2)")
sci(7.2e-4 / 0.10, 7.2, m="ex12 V")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Réactions d'oxydoréduction" in FICHE, "titre fiche")
ok("Titre: Réactions d'oxydoréduction" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_482.txt').read_text(encoding='utf-8')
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
