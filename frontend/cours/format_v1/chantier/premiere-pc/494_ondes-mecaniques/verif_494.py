# -*- coding: utf-8 -*-
"""Vérification de la notion 494 « Ondes mécaniques » (Première) : tous les calculs refaits (célérités, retards,
échos, périodes, longueurs d'onde), programmes Python exécutés (version modifiée comprise), cohérence des figures ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_496.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_434.txt").read_text(encoding="utf-8")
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


from math import sqrt, sin, pi

# ---------------------------------------------------------------- cours
egal(210 / 6.0, 35, 0, "cours ondes P")
egal(210 / 3.5, 60, 0, "cours ondes S")
sci(340 * 6.0, 2.0, 2, "cours orage")
egal(1500 * 0.040 / 2, 30, 0, "cours sondeur")
egal(80 / 8.0, 10, 0, "cours houle")
egal(340 / 440, 0.77, 2, "cours diapason air")
egal(1500 / 440, 3.4, 1, "cours diapason eau")
egal(1.2 / 0.40, 3.0, 1, "cours corde v")
egal(0.60 / 3.0, 0.20, 2, "cours corde retard")
egal(1.02 / 3.0e-3, 340, 0, "cours micros")
egal(331 + 0.6 * 20, 343, 0, "cours 20 °C")
sci(340 / 40e3, 8.5, 2, "cours radar")
egal(10 / 4, 2.5, 1, "cours période")
egal(1 / 2.5e-3, 400, 0, "cours fréquence")
egal(1.20 / 3, 0.40, 2, "cours vibreur λ")
egal(0.40 * 50, 20, 0, "cours vibreur v")
egal(0.80 / 0.40, 2, 0, "cours en phase")
egal(0.20 / 0.40, 0.5, 1, "cours opposition")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
sortie10 = "0.0 1.9\n0.3 -0.62\n0.6 -1.9\n0.9 0.62\n1.2 1.9\n1.5 -0.62\n1.8 -1.9"
for att in ("20 17.0\n440 0.773\n20000 0.017", sortie10):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
prog10 = [c for c in blocs if "t = 1.1" in c][0]
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(prog10.replace("t = 1.1", "t = 1.35"), {})
ok(s_.getvalue().split("\n")[:4] == ["0.0 -1.9", "0.3 0.62", "0.6 1.9", "0.9 -0.62"], "ex10 t = 1,35 : " + s_.getvalue())
ok("`t = 1.1`" in TOUT and "`t = 1.35`" in TOUT and "`lam = 1.20`" in TOUT, "ex10 code cité")
egal(340 / 20, 17, 0, "cours 17 m")
egal(340 / 20000 * 100, 1.7, 1, "cours 1,7 cm")
# ---------------------------------------------------------------- exercice 1
egal(6 * 0.50, 3.0, 1, "ex1 distance")
egal(3.0 / 0.25, 12, 0, "ex1 v")
egal(12 * 3.6, 43, 0, "ex1 km/h")
egal(360 / 12, 30, 0, "ex1 tour")
egal(4 * 0.50 / 12, 0.17, 2, "ex1 debout")
# ---------------------------------------------------------------- exercice 2
egal(1.45 - 0.70, 0.75, 2, "ex2 d")
egal(0.75 / 0.25, 3.0, 1, "ex2 v")
egal((3.0 - 1.45) / 3.0, 0.52, 2, "ex2 durée")
egal(0.25 + (3.0 - 1.45) / 3.0, 0.77, 2, "ex2 instant")
egal(1.5 / 3.0, 0.50, 2, "ex2 retard")
# ---------------------------------------------------------------- exercice 3
sci(1500 / 3.0e8, 5.0, 2, "ex3 lumière")
ok(3.0e8 / 340 > 8e5, "ex3 près d'un million")
egal(340 * 4.5, 1530, 0, "ex3 d")
egal(340 * 3, 1020, 0, "ex3 règle")
egal(340 * 1.5, 510, 0, "ex3 suivant")
# ---------------------------------------------------------------- exercice 4
egal(6.0 * 28, 168, 0, "ex4 P")
egal(3.5 * 48, 168, 0, "ex4 S")
egal(1 / 3.5 - 1 / 6.0, 0.119, 3, "ex4 différence")
egal(20 / (1 / 3.5 - 1 / 6.0), 168, 0, "ex4 écart")
egal(30 / (1 / 3.5 - 1 / 6.0), 252, 0, "ex4 autre station")
# ---------------------------------------------------------------- exercice 5
egal(0.85 / 2.5e-3, 340, 0, "ex5 v")
egal(0.85 / 2.6e-3, 327, 0, "ex5 min")
egal(0.85 / 2.4e-3, 354, 0, "ex5 max")
egal(0.1 / 2.5 * 100, 4, 0, "ex5 4 %")
sci(1.19 / 340, 3.5, 2, "ex5 recul")
egal(0.85 / 2.5, 0.34, 2, "ex5 erreur")
# ---------------------------------------------------------------- exercice 6
egal(3.0 * 20, 60, 0, "ex6 λ")
egal(1 / 6.2, 0.16, 2, "ex6 f")
egal(60 / 6.2, 9.7, 1, "ex6 v")
egal(60 / 6.2 * 3.6, 35, 0, "ex6 km/h")
egal(1000 / 9.68, 103, 0, "ex6 1 km")
# ---------------------------------------------------------------- exercice 7
egal(1.0 / 2.5, 0.40, 2, "ex7 T")
egal(3.0 / 2.5, 1.2, 1, "ex7 λ")
egal(1.2 / 0.40, 3.0, 1, "ex7 v")
egal(1 / 0.40, 2.5, 1, "ex7 f")
# ---------------------------------------------------------------- exercice 8
egal(1500 * 0.012 / 2, 9.0, 1, "ex8 poissons")
egal(1500 * 0.040 / 2, 30, 0, "ex8 fond")
egal(1500 / 5.0e4, 0.030, 3, "ex8 λ")
egal(1 / 0.040, 25, 0, "ex8 cadence")
egal(1500 * 12 / 2, 9000, 0, "ex8 erreur")
# ---------------------------------------------------------------- exercice 9
v9 = sqrt(9.8 * 4000)
egal(v9, 198, 0, "ex9 v large")
egal(v9 * 3.6, 713, 0, "ex9 km/h")
egal(v9 * 900 / 1000, 178, 0, "ex9 λ large")
sci(3.0e6 / v9, 1.5, 2, "ex9 durée")
egal(3.0e6 / v9 / 3600, 4.2, 1, "ex9 heures")
egal(sqrt(9.8 * 10), 9.9, 1, "ex9 v côte")
egal(sqrt(98) * 900 / 1000, 8.9, 1, "ex9 λ côte")
egal(178 / 8.9, 20, 0, "ex9 vingt fois")
egal(198 * 15 / 1000, 3, 0, "ex9 erreur minutes")
# ---------------------------------------------------------------- exercice 10
egal(2.4 * 0.50, 1.2, 1, "ex10 λ")
egal(2.4 * 1.1, 2.64, 2, "ex10 front")
egal(1.35 - 1.1, 0.25, 2, "ex10 demi-période")
# ---------------------------------------------------------------- exercice 11
egal(4.8 / 4, 1.2, 1, "ex11 λ")
egal(1.2e-2 * 20, 0.24, 2, "ex11 v")
egal(0.80e-2 * 20, 0.16, 2, "ex11 v'")
egal(0.30 / 0.24, 1.25, 2, "ex11 durée")
egal(1.25 * 20, 25, 0, "ex11 crêtes")
# ---------------------------------------------------------------- exercice 12
egal(340 * 5.0e-3 / 2, 0.85, 2, "ex12 d")
sci(340 / 40e3, 8.5, 2, "ex12 λ")
egal(2 * 0.30 / 340 * 1000, 1.8, 1, "ex12 seuil")
egal((340 - 331) / 0.6, 15, 0, "ex12 θ")
egal(331 * 5.0e-3 / 2, 0.83, 2, "ex12 d réelle")
egal(0.02 / 0.83 * 100, 2, 0, "ex12 %")
egal(340 * 5.0e-3, 1.70, 2, "ex12 erreur")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ("TP4, TS4 = 28.0, 48.0", "A10, T10, L10, t10 = 2.0, 0.50, 1.20, 1.1", "lam_cm = 1.2", "range(4, 8)", "range(10, 14)",
           '("$t_1 = 0$", 0.70), ("$t_2 = 0{,}25$ s", 1.45)', "lam = 60", "sin_t(T=0.40, A=2.0, xmax=1.0",
           "sin_x(lam=1.2, A=2.0, xmax=3.0", '(12, 0.45, "otNavy", "écho des poissons"), (40, 0.65',
           '("au large", 198, 178', '("près de la côte", 9.9, 8.9', '(1.0, "otOrange", "émission"), (6.0',
           '(0.0, "otNavy", "micro 1", 1.0), (-1.4, "otOrange", "micro 2", 3.5)', "4.5 * k", "bx = 75 * k"):
    ok(t_ in FIG, f"figure : {t_}")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Ondes mécaniques" in FICHE, "titre fiche")
ok("Titre: Ondes mécaniques" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_496.txt').read_text(encoding='utf-8')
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
