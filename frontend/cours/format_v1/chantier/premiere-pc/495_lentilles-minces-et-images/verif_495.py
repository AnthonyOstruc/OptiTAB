# -*- coding: utf-8 -*-
"""Vérification de la notion 495 « Lentilles minces et images » (Première) : tous les calculs refaits (conjugaison,
grandissement, vergences, œil), programmes Python exécutés, cohérence des figures ; structure des corrigés et largeur
des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_497.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_435.txt").read_text(encoding="utf-8")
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


from math import cos, radians


def ima(OA, f):
    return 1 / (1 / f + 1 / OA)


# ---------------------------------------------------------------- cours
egal(1 / 0.20, 5.0, 1, "cours vergence")
egal(ima(-30, 20), 60, 0, "cours image réelle")
egal(60 / -30, -2.0, 1, "cours γ réelle")
egal(ima(-12, 20), -30, 0, "cours loupe")
egal(-30 / -12, 2.5, 1, "cours γ loupe")
egal(ima(-40, 20), 40, 0, "cours 2f'")
egal(ima(-5000, 50), 50.5, 1, "cours appareil")
egal(1 / 5.0, 0.20, 2, "cours graphique")
egal(1 / (1 / 17 + 1 / 250), 15.9, 1, "cours lecture")
egal(2.0 * -2, -4.0, 1, "cours taille image")
egal(ima(-0.10, 0.20), -0.20, 2, "cours python loupe")
egal(-0.20 / -0.10, 2.0, 1, "cours python γ")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("-1.0 0.25 -0.25\n-0.4 0.4 -1.0\n-0.25 1.0 -4.0", "-0.3 0.15 -0.5\n-0.15 0.3 -2.0\n-0.05 -0.1 2.0"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
p10 = [c for c in blocs if "f = 0.10" in c][0]
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(p10.replace("[-0.30, -0.15, -0.05]", "[-0.10]"), {})
    ok(False, "ex10 : division par zéro attendue")
except ZeroDivisionError:
    ok(True, "")
ok("`OAp = 1 / (1/f + 1/OA)`" in TOUT, "ex10 ligne citée")
# ---------------------------------------------------------------- exercice 1
egal(1.8 * 5, 9.0, 1, "ex1 f'")
egal(1 / 0.090, 11, 0, "ex1 C")
# ---------------------------------------------------------------- exercice 2
egal(ima(-6.0, 2.0), 3.0, 1, "ex2 OA'")
egal(3.0 / -6.0, -0.50, 2, "ex2 γ")
egal(-0.50 * 2.0, -1.0, 1, "ex2 A'B'")
# ---------------------------------------------------------------- exercice 3
egal(1 / 0.040, 25, 0, "ex3 C")
egal(1 / 2.5, 0.40, 2, "ex3 lunettes")
egal(25 / 2.5, 10, 0, "ex3 dix fois")
# ---------------------------------------------------------------- exercice 4
egal(ima(-15, 10), 30, 0, "ex4 OA'")
egal(30 / -15, -2.0, 1, "ex4 γ")
egal(1 / (1 / 20 - 1 / 10), -20, 0, "ex4 écran 20 cm")
# ---------------------------------------------------------------- exercice 5
egal(ima(-3.0, 5.0), -7.5, 1, "ex5 OA'")
egal(-7.5 / -3.0, 2.5, 1, "ex5 γ")
egal(2.5 * 2.0, 5.0, 1, "ex5 taille")
egal(ima(-0.9, 1.5), -2.25, 2, "ex5 dessin")
egal(2.25 * 3.33, 7.5, 1, "ex5 échelle")
egal(ima(-8.0, 5.0), 13.3, 1, "ex5 8 cm")
egal(13.33 / -8.0, -1.7, 1, "ex5 γ 8 cm")
# ---------------------------------------------------------------- exercice 6
egal(1 / (1 / 300 - 1 / 10), -10.3, 1, "ex6 OA")
egal(300 / (1 / (1 / 300 - 1 / 10)), -29, 0, "ex6 γ")
egal(29 * 24, 696, 0, "ex6 taille")
egal(30 * 24, 720, 0, "ex6 erreur")
egal(1 / (1 / 500 - 1 / 10), -10.2, 1, "ex6 OA 5 m")
egal(500 / (1 / (1 / 500 - 1 / 10)), -49, 0, "ex6 γ 5 m")
egal(49 * 24 / 1000, 1.2, 1, "ex6 taille 5 m")
# ---------------------------------------------------------------- exercice 7
egal(1 / 0.017, 58.8, 1, "ex7 C repos")
egal(1 / 0.017 + 1 / 0.25, 62.8, 1, "ex7 C lecture")
egal(1 / (1 / 0.017 + 1 / 0.25) * 1000, 15.9, 1, "ex7 f'")
egal(62.8 - 58.8, 4.0, 1, "ex7 accommodation")
egal(1 / 0.017 + 1 / 0.10, 68.8, 1, "ex7 enfant C")
egal(1 / (1 / 0.017 + 1 / 0.10) * 1000, 14.5, 1, "ex7 enfant f'")
# ---------------------------------------------------------------- exercice 8
for oa, ap in ((-0.200, 0.333), (-0.250, 0.250), (-0.300, 0.214), (-0.400, 0.182), (-0.500, 0.167), (-0.800, 0.148)):
    egal(ima(oa, 0.125), ap, 3, f"ex8 {oa}")
egal(1 / -0.200, -5.00, 2, "ex8 1/OA")
egal(1 / 0.333, 3.00, 2, "ex8 1/OA'")
egal(1 / 8.0, 0.125, 3, "ex8 f'")
# ---------------------------------------------------------------- exercice 9
egal(1 / 50 - 1 / 2000, 0.0195, 4, "ex9 inverse")
egal(ima(-2000, 50), 51.3, 1, "ex9 OA'")
egal(ima(-2000, 50) / -2000, -0.0256, 4, "ex9 γ")
egal(0.0256 * 1800, 46, 0, "ex9 hauteur")
egal(24 / 1800, 0.0133, 4, "ex9 γ max")
egal(50 / (24 / 1800) / 1000, 3.8, 1, "ex9 distance")
egal(24 / 1800 * 2000, 27, 0, "ex9 f' grand-angle")
# ---------------------------------------------------------------- exercice 10
egal(10 - 1 / 0.30, 6.67, 2, "ex10 inverse")
egal(1 / (10 + 1 / 0.30), 0.075, 3, "ex10 erreur")
# ---------------------------------------------------------------- exercice 11
egal(1 / -1.0 - 1 / -0.25, 3.0, 1, "ex11 C")
egal(1 / 3.0, 0.33, 2, "ex11 f'")
egal(-1.0 / -0.25, 4.0, 1, "ex11 γ")
# ---------------------------------------------------------------- exercice 12
egal(ima(-25000, 4.0), 4.0006, 4, "ex12 OA'")
sci(4.0 / -25000, -1.6, 2, "ex12 γ")
egal(-1.6e-4 * 10000, -1.6, 1, "ex12 A'B'")
egal(4.8 / 1.6e-4 / 1000, 30, 0, "ex12 arbre max")
egal(ima(-100, 4.0), 4.17, 2, "ex12 fleur")
egal(4.17 - 4.00, 0.17, 2, "ex12 déplacement")
egal(4.17 / -100, -0.042, 3, "ex12 γ fleur")
egal(0.042 * 30, 1.3, 1, "ex12 image fleur")
ok(10 / 0.03 > 300 and 25 / 0.10 == 250, "ex12 rapports")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ("montage(2.0, -6.0, 2.0, -6.6", "montage(1.0, -1.5, 0.4", "montage(1.5, -0.9, 0.5", "f = 4.0",
           "OA8 = [-0.200, -0.250, -0.300, -0.400, -0.500, -0.800]", "F8 = 0.125", "{x+8}",
           "xs = [-0.30, -0.15, -0.05]", "$1{,}0$ m (punctum proximum)", "image : $46$ mm", "$1{,}6$ mm",
           "$0{,}70$ m", "$f' = 10$ cm", "$f' = 50$ mm", "$f' = 4{,}0$ mm", "$f' = 5{,}0$ cm"):
    ok(t_ in FIG, f"figure : {t_}")
egal(ima(-1.5, 1.0), 3.0, 1, "figure ex4")
egal(ima(-2.4, 1.6) / -2.4, -2.0, 1, "figure c_reelle")
egal(ima(-0.96, 1.6) / -0.96, 2.5, 1, "figure c_virtuelle")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Lentilles minces et images" in FICHE, "titre fiche")
ok("Titre: Lentilles minces et images" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_497.txt').read_text(encoding='utf-8')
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
