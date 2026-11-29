# -*- coding: utf-8 -*-
"""Vérification de la notion 450 « Premier principe de la thermodynamique » : tous les calculs refaits
(ΔU = W + Q, m c Δθ, calorimétrie, bouilloire, chauffe-eau, freinage, Joule, glaçons, bain), programmes
exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_451.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_389.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
ce = 4180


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


# cours
egal(150 - 50, 100, 0, "cours gaz")
sci(1.5 * ce * 80, 5.0, m="cours bouilloire")
egal(1.5 * ce * 80 / 2000, 250.8, 1, "cours durée")
egal((0.2 * 20 + 0.1 * 80) / 0.3, 40, 0, "cours mélange")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "251", f"cours programme : {s.getvalue()!r}")
ok("```console\n251\n```" in COURS, "console du cours")
# ex1
egal(200 - 80, 120, 0, "ex1")
# ex3
sci(0.250 * ce * 50, 5.2, m="ex3 eau")
sci(0.250 * 385 * 50, 4.8, m="ex3 cuivre")
egal(4180 / 385, 11, 0, "ex3 rapport")
# ex4
dU4 = 1.2 * ce * 85
sci(dU4, 4.26, 3, "ex4 ΔU")
sci(2200 * 210, 4.62, 3, "ex4 W")
egal(4.26 / 4.62, 0.92, 2, "ex4 rendement")
sci(4.62e5 - 4.26e5, 3.6, m="ex4 pertes")
egal(4.26e5 / 2200, 194, 0, "ex4 durée")
ok(194 - 180 == 14, "ex4 3 min 14 s")
# ex5
egal(0 - 30, -30, 0, "ex5")
# ex6
egal((0.3 * 18 + 0.2 * 65) / 0.5, 36.8, 1, "ex6 θf")
egal(0.300 * ce * 17.5, 21945, 0, "ex6 a")
egal(0.200 * ce * 29.5, 24662, 0, "ex6 b")
C6 = (24662 - 21945) / 17.5
egal(C6, 155, 0, "ex6 C")
egal(155 / ce, 0.037, 3, "ex6 valeur en eau")
egal(35.5 - 18, 17.5, 1, "ex6 Δθ froid")
egal(65 - 35.5, 29.5, 1, "ex6 Δθ chaud")
# ex7
egal(round(0.200 * ce * 11.1, -1), 9280, 0, "ex7 Q eau")
egal(9280 / (0.150 * 68.9), 898, 0, "ex7 c")
egal(100 - 31.1, 68.9, 1, "ex7 Δθ")
# ex8
sci(200 * ce * 45, 3.76, 3, "ex8 ΔU")
egal(3.762e7 / 3000, 12540, 0, "ex8 durée s")
egal(12540 / 60, 209, 0, "ex8 durée min")
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "theta = ..." in c][0]
ok(code8.splitlines()[3] == "    theta = ...", "ex8 ligne 4")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    theta = ...", "    theta = theta + P*dt/(m*c)"), {})
ok(s.getvalue().strip() == "210.0", f"ex8 sortie {s.getvalue()!r}")
ok("`210.0`" in EXOS and "    theta = theta + P*dt/(m*c)\n" in EXOS, "ex8 texte")
egal(3.762e7 / 3.6e6, 10.45, 2, "ex8 kWh")
egal(10.45 * 0.20, 2.09, 2, "ex8 coût")
# ex9
Ec = 0.5 * 1200 * (90 / 3.6) ** 2
sci(Ec, 3.75, 3, "ex9 Ec")
egal(Ec / (24 * 460), 34, 0, "ex9 Δθ")
# ex10
egal(10 * 9.81 * 2.0, 196, 0, "ex10 W")
egal(20 * 10 * 9.81 * 2.0, 3924, 0, "ex10 W tot")
egal(3924 / (0.50 * ce), 1.9, 1, "ex10 Δθ")
# ex11
egal(0.040 * 334e3, 13360, 0, "ex11 fusion")
egal(0.250 * ce * 25, 26125, 0, "ex11 soda")
egal(26125 - 13360, 12765, 0, "ex11 différence")
th11 = 12765 / (0.290 * ce)
egal(th11, 10.5, 1, "ex11 θf")
egal(0.250 * 25 / 0.290, 21.6, 1, "ex11 eau")
egal(25 - 10.5, 14.5, 1, "ex11 baisse 1")
egal(25 - 21.6, 3.4, 1, "ex11 baisse 2")
ok(14.5 / 3.4 > 4, "ex11 plus de quatre fois")
# ex12
mc = 150 * 23 / 45
egal(mc, 76.7, 1, "ex12 mc")
egal(150 - mc, 73.3, 1, "ex12 mf")
egal(23 * 150, 3450, 0, "ex12 3450")
dU12 = 76.7 * ce * 45
sci(dU12, 1.44, 3, "ex12 ΔU")
egal(1.44e7 / 3.6e6, 4.0, 1, "ex12 kWh")
egal(4.0 * 0.25, 1.00, 2, "ex12 coût")
egal(40 * 23 / 45, 20.4, 1, "ex12 douche L")
egal(40 * 23 / 45 * ce * 45 / 3.6e6, 1.07, 2, "ex12 douche kWh")
egal(1.07 * 0.25, 0.27, 2, "ex12 douche coût")
egal(150 / 40, 3.75, 2, "ex12 rapport")

# =================================================================== refonte du 2026-11-11
egal(9.81 * 100 / ce, 0.23, 2, "cours cascade")
egal(334e3 / ce, 80, 0, "cours fusion = 80 °C")
egal(-50 + 50, 0, 0, "ex1 Q6")
egal(0.5 * 0.430 * 25 ** 2, 134, 0, "ex2 Ec ballon")
egal(0.250 * 385 * 50 / (ce * 50), 0.023, 3, "ex3 masse d’eau équivalente")
egal(0.250 * 385 * 50, 4812.5, 1, "ex3 4 812,5 J")
sci(1500 * 7200, 1.1, m="cours radiateur")
egal(1500 * 7200 / 3.6e6, 3.0, 1, "cours 3 kWh")
sci(0.500 * 334e3, 1.67, 3, "cours fusion 500 g")
sci(0.500 * 4180 * 20, 4.18, 3, "cours réchauffement")
sci(0.500 * 334e3 + 0.500 * 4180 * 20, 2.09, 3, "cours total glace")
egal(0.500 * 334e3 / (0.500 * 334e3 + 0.500 * 4180 * 20) * 100, 80, 0, "cours 80 %")
egal(0.300 * 4180, 1254, 0, "cours 1 254")
egal(0.100 * 444, 44.4, 1, "cours 44,4")
egal((1254 * 20 + 44.4 * 90) / 1298.4, 22.4, 1, "cours fer")
egal(24662 - 21945, 2717, 0, "ex6 2 717")
egal(0.250 * 25, 6.25, 2, "ex11 6,25")
egal(4.62e5 / 3.6e6, 0.128, 3, "ex4 kWh")
egal(4.62e5 / 3.6e6 * 0.25, 0.03, 2, "ex4 coût")
egal(3 * 60 + 30, 210, 0, "ex4 210 s")
egal(-30, -30, 0, "ex5 Q lente")
egal(0.250 * ce, 1045, 0, "ex6 0,250 c")
th6 = ((1045 + 155) * 20 + 1045 * 60) / (2 * 1045 + 155)
egal(th6, 38.6, 1, "ex6 prévision")
egal(1045 + 155, 1200, 0, "ex6 1 200")
egal(2 * 1045 + 155, 2245, 0, "ex6 2 245")
egal(898 / 897 - 1, 0.001, 3, "ex7 0,1 %")
egal(0.200 * ce, 836, 0, "ex7 836")
egal(0.150 * 385, 57.75, 2, "ex7 57,75")
egal((836 * 20 + 57.75 * 100) / (836 + 57.75), 25.2, 1, "ex7 cuivre")
egal(12540 / 0.90, 13933, 0, "ex8 rendement s")
egal(12540 / 0.90 / 60, 232, 0, "ex8 rendement min")
ok(divmod(round(12540 / 0.90 / 60), 60) == (3, 52), "ex8 3 h 52")
EP = 1200 * 9.81 * 500
sci(EP, 5.9, m="ex9 col énergie")
egal(EP / (24 * 460), 533, 0, "ex9 col Δθ")
egal(EP / Ec, 16, 0, "ex9 près de seize fois")
egal(0.50 * ce * 1.0, 2090, 0, "ex10 2 090 J")
egal(2090 / (10 * 9.81 * 2.0), 10.7, 1, "ex10 10,7")
ok(int(2090 / (10 * 9.81 * 2.0)) + 1 == 11, "ex10 11 descentes")
egal(26125 / 334e3, 0.078, 3, "ex11 masse de glace")
ok(3 * 20 < 78 <= 4 * 20, "ex11 4 glaçons")
egal(0.040 * 334e3 / 1000, 13.4, 1, "ex11 barre fusion")
egal(0.040 * ce * th11 / 1000, 1.8, 1, "ex11 barre eau de fonte")
egal(0.250 * ce * (25 - th11) / 1000, 15.1, 1, "ex11 barre soda")
egal(1.44e7 / 3000, 4800, 0, "ex12 durée")
egal(4800 / 60, 80, 0, "ex12 80 min")
ok(abs(22 * mc - 23 * (150 - mc)) < 1e-9, "ex12 bilan")

# chaque exercice : questions numérotées = sections du corrigé, chaque section complète
for bloc in EXOS.split("\n===\n"):
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\d+)", bloc).group(1)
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

# =================================================================== reprise du 2026-11-19
E_direct = 150 * 4180 * (38 - 15)
mc55 = 150 * 23 / 40
egal(E_direct / 1e7, 1.44, 2, "ex12 chauffage direct")
egal(mc55, 86, 0, "ex12 eau chaude à 55 °C")
egal(mc55 * 4180 * 40 / 1e7, 1.44, 2, "ex12 énergie à 55 °C")
ok(abs(mc55 * 4180 * 40 - E_direct) < 1e-6, "ex12 même énergie")
ok(abs(3450 / 45 * 4180 * 45 - E_direct) < 1e-6, "ex12 même énergie à 60 °C")
egal(3.6 ** 2, 13, 0, "ex9 facteur km/h")
egal(0.5 / 1.9 * 100, 26, 0, "ex10 erreur relative au demi-degré")
egal(0.5 * 334, 167, 0, "cours fusion 500 g")
egal(167 + 0.5 * 4.18 * 20, 208.8, 1, "cours 20 °C")
egal(167 + 0.5 * 4.18 * 100, 376, 0, "cours 100 °C")
egal((0.2 * 20 + 0.1 * 80) / 0.3, 40, 0, "cours équilibre du mélange")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Premier principe de la thermodynamique" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp)\b", "fff", s)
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
_COURS = (_ICI / 'cours_451.txt').read_text(encoding='utf-8')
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


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_451.txt').read_text(encoding='utf-8')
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
