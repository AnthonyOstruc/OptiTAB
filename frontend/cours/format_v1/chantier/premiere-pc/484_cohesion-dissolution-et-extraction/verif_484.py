# -*- coding: utf-8 -*-
"""Vérification de la notion 484 « Cohésion, dissolution et extraction » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_486.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_424.txt").read_text(encoding="utf-8")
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
    return re.sub(r"\(([A-Za-z0-9]+)\)(\d+)", lambda m: m.group(1) * int(m.group(2)), corps)


def membre2(s):
    cpt, q = Counter(), 0
    for terme in s.split(" + "):
        terme = re.sub(r"\((s|aq|l|g)\)$", "", terme.strip())
        m = re.fullmatch(r"(\d+)\s+(\S+)", terme)
        k, sp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        sp = re.sub(r"\((s|aq|l|g)\)$", "", sp)
        c, qq = espece(developpe(sp))
        for a in c:
            cpt[a] += k * c[a]
        q += k * qq
    return cpt, q


def bilan(eq):
    g, d = re.split(r" -> | = ", eq)
    return membre2(g) == membre2(d)


equations = []
for t_ in (COURS, FICHE, EXOS):
    prec = ""
    for m in re.finditer(r"\$([^$\n]+)\$", re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S)):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if eq.startswith("-> "):
            eq = prec + " " + eq
        prec = eq
        if " -> " in eq and not eq.startswith("->"):
            equations.append(eq)
faux = sorted({e for e in equations if not bilan(e)})
ok(not faux, "équations non équilibrées :\n" + "\n".join(faux))
print(len(equations), "équations contrôlées")
ok(len(equations) >= 20, f"seulement {len(equations)} équations")
ok(all("(s)" in e.split(" -> ")[0] or "(aq)" in e.split(" -> ")[0] for e in equations), "états indiqués")
# ---------------------------------------------------------------- cours
egal(2.84 / 142.0, 0.0200, 4, "cours n(Na2SO4)")
egal(0.0200 / 0.2000, 0.100, 3, "cours c")
egal(2 * 0.100, 0.200, 3, "cours [Na+]")
egal(1.11 / 111.0, 0.0100, 4, "cours n(CaCl2)")
egal(0.0100 / 0.1000, 0.100, 3, "cours c(CaCl2)")
# ---------------------------------------------------------------- exercices
egal(2.69 / 134.5, 0.0200, 4, "ex4 n")
egal(0.0200 / 0.2500, 0.0800, 4, "ex4 c")
egal(2 * 0.0800, 0.160, 3, "ex4 Cl-")
egal(0.160 / 10, 0.0160, 4, "ex4 dilution")
egal(360 * 0.250, 90, 0, "ex5 masse max")
egal(100 - 90, 10, 0, "ex5 reste")
egal(100 - (-60), 160, 0, "ex7 écart")
egal(140 / 22, 6, 0, "ex11 six fois")
c1, c2, c3 = 2.6 / 58.5 * 1e3, 1.5 / 74.6 * 1e3, 2.9 / 294.1 * 1e3
egal(c1, 44.4, 1, "ex12 c1")
egal(c2, 20.1, 1, "ex12 c2")
egal(c3, 9.86, 2, "ex12 c3")
egal(c1 + 3 * c3, 74.0, 1, "ex12 Na+")
egal(c1 + c2, 64.6, 1, "ex12 Cl-")
egal(c1 + 3 * c3 + c2, 94.1, 1, "ex12 charges +")
ok(abs((c1 + 3 * c3 + c2) - (c1 + c2 + 3 * c3)) < 1e-9, "ex12 neutralité exacte")
egal(64.6 + 3 * 9.86, 94.2, 1, "ex12 charges - arrondies")
egal(13.5 / 180.0 * 1e3, 75, 0, "ex12 glucose")
for v, ref in ((74.0, 75), (20.1, 20), (64.6, 65), (9.86, 10), (75, 75)):
    ok(abs(v - ref) / ref < 0.02, f"ex12 écart {v}")
# ---------------------------------------------------------------- programme
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
code8 = blocs[0]
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8, {})
att = "Al3+ 0.1\nSO4 2- 0.15\ncharge 0.0"
ok(s.getvalue().strip() == att, f"ex8 : {s.getvalue()!r}")
ok("```console\n" + att + "\n```" in EXOS, "ex8 console")
code8b = code8.replace("c = 0.050", "c = 0.020").replace("ions = {'Al3+': (2, 3),\n        'SO4 2-': (3, -2)}", "ions = {'Fe3+': (1, 3), 'Cl-': (3, -1)}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8b, {})
ok(s.getvalue().strip() == "Fe3+ 0.02\nCl- 0.06\ncharge 0.0", f"ex8 FeCl3 : {s.getvalue()!r}")
ok(repr(3 * 0.050) == "0.15000000000000002", "ex8 valeur flottante citée")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Cohésion, dissolution et extraction" in FICHE, "titre fiche")
ok("Titre: Cohésion, dissolution et extraction" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_486.txt').read_text(encoding='utf-8')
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

_ok("hydrophile" not in FMR.FIGURES["en10_stearate"] and "lipophile" not in FMR.FIGURES["en10_stearate"], "ex. 10 : énoncé sans la réponse de la question 2")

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
_COURS = (_ICI / 'cours_486.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_b = [x for x in _EX.split("\n===\n") if "Id: 6218" in x][0]
_ok("tensioactifs" in _b and "lécithine" in _b, "ex. 10 : applications des tensioactifs (capacité exigible)")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
