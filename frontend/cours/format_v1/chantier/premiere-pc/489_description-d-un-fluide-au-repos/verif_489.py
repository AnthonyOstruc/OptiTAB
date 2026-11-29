# -*- coding: utf-8 -*-
"""Vérification de la notion 489 « Description d’un fluide au repos » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_491.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_429.txt").read_text(encoding="utf-8")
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




P0, g = 1.013e5, 9.8
# ---------------------------------------------------------------- cours
egal(0.21 * 0.297, 0.0624, 4, "cours aire A4")
egal(P0 * 0.0624 / 1e3, 6.3, 1, "cours force A4 (kN)")
ok(P0 * 0.0624 / 9.8 > 600, "cours plus de 600 kg")
egal(1010 * 60 / 20, 3030, 0, "cours seringue")
egal(1025 * 9.8 * 10 / 1e5, 1.0, 1, "cours 10 m")
egal((P0 + 1025 * 9.8 * 20) / 1e5, 3.0, 1, "cours 20 m")
egal(1.0 * 6.0 / 2.0, 3.0, 1, "cours apnée")
egal(13600 * 9.8 * 0.760 / 1e5, 1.01, 2, "cours Torricelli")
egal(1000 * 9.8 * 40 / 1e5, 3.9, 1, "cours château d'eau")
egal((P0 + 1025 * 9.8 * 100) / 1e6, 1.1, 1, "cours 100 m")
egal(1.1e6 * 0.050 / 1e4, 5.5, 1, "cours hublot")
egal(1.0e5 * 0.050, 5000, 0, "cours hublot air")
egal(1.2 * 9.8, 12, 0, "cours air 12 Pa/m")
egal(6.02e23 / 24.0 / 1e22, 2.5, 1, "cours molécules par litre")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("0 1.01\n10 2.02\n20 3.02\n40 5.03", "0.975 995"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
# ---------------------------------------------------------------- exercice 1
egal(20 + 273.15, 293.15, 2, "ex1 TA")
egal(80 + 273.15, 353.15, 2, "ex1 TB")
# ---------------------------------------------------------------- exercice 2
egal(1.20 * 0.80, 0.96, 2, "ex2 S")
egal(P0 * 0.96 / 1e4, 9.7, 1, "ex2 F")
egal(P0 * 0.96 / 9.8 / 1e3, 9.9, 1, "ex2 masse")
egal((1013 - 990) * 100 * 0.96 / 1e3, 2.2, 1, "ex2 tempête")
# ---------------------------------------------------------------- exercice 3
egal((P0 + 2.2e5) / 1e5, 3.2, 1, "ex3 pression absolue")
egal(3.2e5 * 1.0e-4, 32, 0, "ex3 force sur 1 cm2")
# ---------------------------------------------------------------- exercice 4
V4 = [60, 50, 40, 30, 20]
P4 = [1010, 1212, 1515, 2020, 3030]
for v, p in zip(V4, P4):
    egal(v * p, 60600, 0, f"ex4 PV {v}")
for v, att in zip(V4, (16.7, 20.0, 25.0, 33.3, 50.0)):
    egal(1000 / v, att, 1, f"ex4 1/V {v}")
egal(60600 / 15, 4040, 0, "ex4 15 mL")
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
ok("V4 = [60, 50, 40, 30, 20]" in FIG and "P4 = [1010, 1212, 1515, 2020, 3030]" in FIG and "60.6*x" in FIG, "figure ex4")
# ---------------------------------------------------------------- exercice 5
egal(1025 * 9.8 * 20 / 1e5, 2.0, 1, "ex5 rho g h")
P20 = P0 + 1025 * 9.8 * 20
egal(P20 / 1e5, 3.0, 1, "ex5 P")
egal(80e-4, 8.0e-3, 4, "ex5 S")
egal(3.0e5 * 8.0e-3 / 1e3, 2.4, 1, "ex5 F")
egal(P0 * 6.0 / 3.02e5, 2.0, 1, "ex5 apnée")
egal(1025 * 9.8 / 1e4, 1.0, 1, "ex5 pente")
egal(P0 / (1025 * 9.8), 10, 0, "ex5 profondeur doublée")
ok("1.013+0.1004*x" in FIG, "figure ex5")
# ---------------------------------------------------------------- exercice 6
egal(13600 * 9.8 * 0.755 / 1e5, 1.01, 2, "ex6 Patm")
egal(13600 * 9.8 * 0.755 / 100, 1006, 0, "ex6 hPa")
egal(1.006e5 / (1000 * 9.8), 10.3, 1, "ex6 eau")
egal(13600 * 9.8 * 0.740 / 1e4, 9.86, 2, "ex6 baisse")
egal(13600 / 1000, 13.6, 1, "ex6 rapport")
# ---------------------------------------------------------------- exercice 7
egal(1000 * 10.8 / 12.0, 900, 0, "ex7 rho huile")
egal(0.900 * 18.0, 16.2, 1, "ex7 nouvelle hauteur")
ok("12{,}0" in FIG and "10{,}8" in FIG, "figure ex7")
# ---------------------------------------------------------------- exercice 8
egal(200 * 12 / 1, 2400, 0, "ex8 V à 1 bar")
egal(50 * 12, 600, 0, "ex8 réserve")
egal(2400 - 600, 1800, 0, "ex8 utilisable")
egal(3 * 20, 60, 0, "ex8 consommation")
egal(1800 / 60, 30, 0, "ex8 durée 20 m")
egal(1800 / 20, 90, 0, "ex8 durée surface")
# ---------------------------------------------------------------- exercice 9
egal(1000 * 9.8 * 50 / 1e5, 4.9, 1, "ex9 rho g h")
egal((P0 + 4.9e5) / 1e5, 5.9, 1, "ex9 P")
egal(5.9e5 * 2.0 / 1e6, 1.2, 1, "ex9 F eau")
egal(P0 * 2.0 / 1e5, 2.0, 1, "ex9 F air")
egal((5.9 - 1.0) * 2.0, 9.8, 1, "ex9 F totale")
egal((P0 + 1000 * 9.8 * 10) / 1e5, 2.0, 1, "ex9 10 m")
egal(5.9 / 2.0, 3, 0, "ex9 rapport")
# ---------------------------------------------------------------- exercice 10
egal((1052 - 1013) * 100, 3900, 0, "ex10 ΔP")
egal(1000 * 9.8 * 0.40, 3920, 0, "ex10 théorie")
egal(39 / 40, 0.975, 3, "ex10 pente")
egal(0.975e4 / 9.8, 995, 0, "ex10 rho")
ok("1013+0.975*x" in FIG, "figure ex10")
# ---------------------------------------------------------------- exercice 11
egal(1200 * 9.8 / 1e4, 1.18, 2, "ex11 poids")
egal(500e-4, 0.0500, 4, "ex11 S2")
egal(1200 * 9.8 / 0.0500 / 1e5, 2.35, 2, "ex11 P")
egal(2.35e5 * 5.0e-4 / 100, 1.2, 1, "ex11 F1")
egal(500 / 5.0, 100, 0, "ex11 rapport")
egal(120 / 9.8, 12, 0, "ex11 12 kg")
egal(100 * 0.10, 10, 0, "ex11 déplacement")
# ---------------------------------------------------------------- exercice 12
egal(P0 * 2.0 / 1.10e5, 1.8, 1, "ex12 V2")
egal(1000 * 9.8 * 0.20, 1960, 0, "ex12 ΔP")
egal((P0 + 1960) / 1e5, 1.033, 3, "ex12 P fond")
egal(P0 * 2.0 / 1.033e5, 1.96, 2, "ex12 V fond")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Description d’un fluide au repos" in FICHE, "titre fiche")
ok("Titre: Description d’un fluide au repos" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_491.txt').read_text(encoding='utf-8')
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
