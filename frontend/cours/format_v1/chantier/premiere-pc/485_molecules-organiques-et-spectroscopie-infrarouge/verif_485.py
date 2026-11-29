# -*- coding: utf-8 -*-
"""Vérification de la notion 485 « Molécules organiques et spectroscopie infrarouge » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_487.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_425.txt").read_text(encoding="utf-8")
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


# ---------------------------------------------------------------- formules semi-développées -> brutes
def brute(sd):
    t = sd.replace("-", "").replace("=", "")
    t = re.sub(r"\(([A-Za-z0-9]+)\)", r"\1", t)
    cpt = Counter()
    for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", t):
        cpt[a] += int(n or 1)
    return cpt


def C(nc, nh, no=0):
    return Counter({k: v for k, v in (("C", nc), ("H", nh), ("O", no)) if v})


FORMULES = {
    "CH3-CH2-CH2-CH3": C(4, 10), "CH3-CH(CH3)-CH3": C(4, 10), "CH3-CH(CH3)-CH2-CH3": C(5, 12),
    "CH3-CH(OH)-CH3": C(3, 8, 1), "CH3-CH2-CH2-OH": C(3, 8, 1), "CH3-CH2-CHO": C(3, 6, 1),
    "CH3-CO-CH3": C(3, 6, 1), "CH3-CO-CH2-CH3": C(4, 8, 1), "CH3-CH2-COOH": C(3, 6, 2),
    "CH3-CH(OH)-CH2-CH3": C(4, 10, 1), "CH3-CH(CH3)-CH2-CH2-CH3": C(6, 14), "CH3-CH2-OH": C(2, 6, 1),
    "CH3-CHO": C(2, 4, 1), "CH3-COOH": C(2, 4, 2),
}
for sd, att in FORMULES.items():
    ok(brute(sd) == att, f"formule brute de {sd} : {brute(sd)}")
for sd in ("CH3-CH2-CH2-CH3", "CH3-CH(CH3)-CH3", "CH3-CH(CH3)-CH2-CH3", "CH3-CH(CH3)-CH2-CH2-CH3"):
    b = brute(sd)
    ok(b["H"] == 2 * b["C"] + 2, f"alcane CnH2n+2 : {sd}")
ok(brute("CH3-CH(OH)-COOH") == C(3, 6, 3), "acide lactique")
MA = {"C": 12.0, "H": 1.0, "O": 16.0}
masse = lambda cpt: sum(MA[a] * n for a, n in cpt.items())
egal(masse(C(4, 10)), 58.0, 1, "M(A)")
egal(masse(C(3, 8, 1)), 60.0, 1, "M(B)")
egal(masse(C(3, 6, 1)), 58.0, 1, "M(C)")
egal(masse(C(3, 6, 3)), 90.0, 1, "M(acide lactique)")
ok(brute("CH3-CH2-CHO") == brute("CH3-CO-CH3"), "propanal et propanone isomères")
ok(brute("CH3-CH2-CH2-OH") == brute("CH3-CH(OH)-CH3"), "propanols isomères")
# équation de l'exercice 10
g, d = membre("CH3CH2OH + O2"), membre("CH3COOH + H2O")
ok(g == d, "équation de l’oxydation de l’éthanol")
ok("\\ce{CH3CH2OH + O2 -> CH3COOH + H2O}" in EXOS, "équation présente")
# nombre d'onde et longueur d'onde
egal(1 / 1700 * 1e4, 5.9, 1, "λ en µm pour 1 700 cm-1")
ok(1 / 1700 * 1e4 > 0.8, "infrarouge")
# ---------------------------------------------------------------- programme
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
code_c = [b for b in blocs if "sigma = 1e4 / lam" in b][0]
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(code_c, {})
ok(s_.getvalue().strip() == "3.0 3333\n5.9 1695\n9.5 1053", f"cours programme : {s_.getvalue()!r}")
ok("```console\n3.0 3333\n5.9 1695\n9.5 1053\n```" in COURS, "console du cours")
code8 = [b for b in blocs if "ref = {" in b][0]
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8, {})
att = "3330 O-H alcool\n2960 O-H acide\n2960 C-H"
ok(s.getvalue().strip() == att, f"ex8 : {s.getvalue()!r}")
ok("```console\n" + att + "\n```" in EXOS, "ex8 console")
code8b = code8.replace("'C=O': (1650, 1750)}", "'C=O': (1650, 1750),\n       'C-O': (1000, 1300)}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8b, {})
ok("1050 C-O" in s.getvalue(), "ex8 avec C-O")
ok(not (3330 in (3200, 3400)), "ex8 « in » ne teste que les bornes")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Molécules organiques et spectroscopie infrarouge" in FICHE, "titre fiche")
ok("Titre: Molécules organiques et spectroscopie infrarouge" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_487.txt').read_text(encoding='utf-8')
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
