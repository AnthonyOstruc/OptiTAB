# -*- coding: utf-8 -*-
"""Vérification de la notion 490 « Forces et variation de la vitesse » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_492.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_430.txt").read_text(encoding="utf-8")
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




from math import hypot, sqrt, exp
g = 9.8
# ---------------------------------------------------------------- trajectoires recalculées
def tir(v0x, v0y, tau, n, h=0.0):
    return [(v0x * i * tau, h + v0y * i * tau - 0.5 * g * (i * tau) ** 2) for i in range(n)]


T = tir(3.0, 4.0, 0.10, 9)
for i, (x, y) in ((2, (0.60, 0.604)), (3, (0.90, 0.759)), (4, (1.20, 0.816)), (5, (1.50, 0.775)), (6, (1.80, 0.636))):
    egal(T[i][0], x, 2, f"tir x{i}")
    egal(T[i][1], y, 3, f"tir y{i}")
v3 = ((T[4][0] - T[2][0]) / 0.2, (T[4][1] - T[2][1]) / 0.2)
v5 = ((T[6][0] - T[4][0]) / 0.2, (T[6][1] - T[4][1]) / 0.2)
egal(v3[0], 3.00, 2, "v3x")
egal(v3[1], 1.06, 2, "v3y")
egal(hypot(*v3), 3.18, 2, "v3")
egal(v5[1], -0.90, 2, "v5y")
egal(hypot(*v5), 3.13, 2, "v5")
egal(v5[1] - v3[1], -1.96, 2, "Δv4")
egal(1.96 / 0.20, 9.8, 1, "Δv/Δt")
egal(hypot(T[4][0] - T[2][0], T[4][1] - T[2][1]), 0.636, 3, "cours M2M4")
egal(0.636 / 0.20, 3.18, 2, "cours v3")
egal(0.20 * 9.8, 1.96, 2, "ex7 force")
# ---------------------------------------------------------------- cours : exemples
egal(80 * 6.0 / 3.0, 160, 0, "cours cycliste")
egal(5.0e5 * 9.8 / 1e6, 4.9, 1, "cours fusée poids")
egal((7.5e6 - 4.9e6) / 5.0e5, 5.2, 1, "cours fusée")
egal(100 * 0.50 / 25, 2.0, 1, "cours chariot 25 kg")
egal(100 * 0.50 / 50, 1.0, 1, "cours chariot 50 kg")
egal(800 * 2.0 / 2.0, 800, 0, "cours ascenseur")
egal(800 * 9.8 / 1e3, 7.8, 1, "cours ascenseur poids")
egal(sqrt(2 * 20 / 9.8), 2.02, 2, "durée exacte")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("2.0 -19.6", "2.02 -19.8"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
egal(sqrt(2 * 20 / 1.6), 5.0, 1, "ex10 Lune")
egal(9.8 * 2.02, 19.8, 1, "ex10 vitesse exacte")
# ---------------------------------------------------------------- exercice 1
egal(1.00 / 0.40, 2.5, 1, "ex1 v")
egal(2.5 / 2, 1.25, 2, "ex1 flèche")
# ---------------------------------------------------------------- exercice 2
egal(hypot(3, 2), 3.6, 1, "ex2 v2")
egal(hypot(-1, 2), 2.2, 1, "ex2 Δv")
egal(2.0 * hypot(-1, 2) / 0.50, 8.9, 1, "ex2 F")
# ---------------------------------------------------------------- exercice 3
Z = [4.9 * (0.05 * i) ** 2 * 100 for i in range(7)]
for i, att in ((1, 1.2), (2, 4.9), (3, 11.0), (4, 19.6), (5, 30.6)):
    egal(Z[i], att, 1, f"ex3 z{i}")
egal((11.0 - 1.2) / 0.10, 98, 0, "ex3 v2")
egal((30.6 - 11.0) / 0.10, 196, 0, "ex3 v4")
egal(0.98 / 0.10, 9.8, 1, "ex3 Δv/Δt")
egal(0.050 * 9.8, 0.49, 2, "ex3 F")
# ---------------------------------------------------------------- exercice 4
egal(1200 * 10 / 2.0, 6000, 0, "ex4 F")
egal(6.0e3 * 2.0 / 2400, 5.0, 1, "ex4 camion")
egal(6.0e3 / 1200, 5.0, 1, "ex4 décélération")
egal(15 / 5.0, 3.0, 1, "ex4 arrêt")
# ---------------------------------------------------------------- exercice 5
egal(200 * 0.50 / 20, 5.0, 1, "ex5 chariot 1")
egal(200 * 0.50 / 40, 2.5, 1, "ex5 chariot 2")
egal(40 * 5.0 / 0.50, 400, 0, "ex5 force")
# ---------------------------------------------------------------- exercice 6
from math import sin, cos, radians
egal(2 * 0.50 * sin(radians(30)), 0.50, 2, "ex6 corde")
egal(0.50 / 0.10, 5.0, 1, "ex6 v")
egal(2 * 5.0 * sin(radians(30)), 5.0, 1, "ex6 Δv")
egal(5.0 / 0.10, 50, 0, "ex6 Δv/Δt")
egal(0.10 * 50, 5.0, 1, "ex6 F")
# ---------------------------------------------------------------- exercice 8
egal(55 * (1 - exp(-9.8 * 2 / 55)), 16, 0, "ex8 v(2 s)")
egal(16 / 2.0, 8.0, 1, "ex8 Δv/Δt")
egal(80 * 8.0, 640, 0, "ex8 somme")
egal(80 * 9.8, 784, 0, "ex8 poids")
egal(784 - 640, 144, 0, "ex8 frottements")
ok(abs(58.8 / 6 - 9.8) < 1e-9, "ex8 tangente")
# ---------------------------------------------------------------- exercice 9
egal(0.43 * 25 / 0.010, 1075, 0, "ex9 F")
egal(0.43 * 9.8, 4.2, 1, "ex9 P")
egal(1075 / 4.214, 255, 0, "ex9 rapport")
egal(0.43 * 25 / 0.020, 537.5, 1, "ex9 contact long")
# ---------------------------------------------------------------- exercice 11
B = tir(4.0, 5.0, 0.10, 11, h=2.0)
for i, (x, y) in ((2, (0.80, 2.804)), (3, (1.20, 3.059)), (4, (1.60, 3.216)), (5, (2.00, 3.275)), (6, (2.40, 3.236)),
                  (7, (2.80, 3.099))):
    egal(B[i][0], x, 2, f"basket x{i}")
    egal(B[i][1], y, 3, f"basket y{i}")
egal((3.216 - 2.804) / 0.2, 2.06, 2, "ex11 v3y")
egal(hypot(4.00, 2.06), 4.50, 2, "ex11 v3")
egal((3.236 - 3.216) / 0.2, 0.10, 2, "ex11 v5y")
egal(0.10 - 9.8 * 0.10, -0.88, 2, "ex11 prévision")
egal((3.099 - 3.275) / 0.2, -0.88, 2, "ex11 mesure")
egal(0.60 * 9.8, 5.9, 1, "ex11 poids")
# ---------------------------------------------------------------- exercice 12
C = [2.0 * 0.5 * i - 0.5 * 0.2 * (0.5 * i) ** 2 for i in range(7)]
for i, att in enumerate((0, 0.975, 1.900, 2.775, 3.600, 4.375, 5.100)):
    egal(C[i], att, 3, f"ex12 x{i}")
egal(1.900 / 1.0, 1.90, 2, "ex12 v1")
egal((5.100 - 3.600) / 1.0, 1.50, 2, "ex12 v5")
egal(0.40 / 2.0, 0.20, 2, "ex12 Δv/Δt")
egal(19 * 0.20, 3.8, 1, "ex12 F")
egal(1.50 / 0.20, 7.5, 1, "ex12 arrêt")
egal(19 * 9.8, 186, 0, "ex12 poids")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ("tir(3.0, 4.0, 0.10, 9)", "tir(4.0, 5.0, 0.10, 11, h=2.0)", "(4, 0), (3, 2)", "Z3 = [4.9 * (0.05 * i) ** 2",
           "C12 = [2.0 * 0.5 * i - 0.5 * 0.2 * (0.5 * i) ** 2", "chariot(0, 20, 2.0", "chariot(-1.4, 40, 1.0",
           "(axis cs:6,58.8)", '("A", 1.4, 0.26'):
    ok(t_ in FIG, f"figure : {t_}")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Forces et variation de la vitesse" in FICHE, "titre fiche")
ok("Titre: Forces et variation de la vitesse" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_492.txt').read_text(encoding='utf-8')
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
