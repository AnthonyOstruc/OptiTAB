# -*- coding: utf-8 -*-
"""Vérification de la notion 454 « Effet Doppler » : tous les calculs refaits (fréquences perçues, vitesse
au klaxon, radar, échographie, galaxie, mur du son, train miniature, radar météo, exoplanète), programmes
exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_455.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_393.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
from math import log10
I0 = 1e-12


def niv(i):
    return 10 * log10(i / I0)


def inten(l):
    return I0 * 10 ** (l / 10)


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


from math import sqrt, pi, cos
from math import radians
# cours
egal(90 / 3.6, 25, 0, "cours vitesse")
egal(440 * 340 / 315, 475, 0, "cours approche")
egal(440 * 340 / 365, 410, 0, "cours éloignement")
egal(475 - 410, 65, 0, "cours chute")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
sortie = s.getvalue().strip()
ok(sortie == "0 440 440\n10 453 427\n20 468 416\n30 483 404", f"cours programme : {sortie!r}")
ok("```console\n" + sortie + "\n```" in COURS, "console du cours")
# ex2
egal(30 * 3.6, 108, 0, "ex2 km/h")
fa2, fe2 = 200 * 340 / 310, 200 * 340 / 370
egal(fa2, 219, 0, "ex2 approche")
egal(fe2, 184, 0, "ex2 éloignement")
egal(fa2 - 200, 19, 0, "ex2 Δf +")
egal(fe2 - 200, -16, 0, "ex2 Δf -")
# ex4
vE4 = 340 * (476 - 410) / (476 + 410)
egal(vE4, 25.3, 1, "ex4 vE")
egal(vE4 * 3.6, 91, 0, "ex4 km/h")
egal(340 - vE4, 314.7, 1, "ex4 v - vE")
egal(476 * (340 - vE4) / 340, 441, 0, "ex4 fE")
# ex5
v5 = 4.0e3 * 3.00e8 / (2 * 24.125e9)
egal(v5, 24.9, 1, "ex5 v")
egal(v5 * 3.6, 90, 0, "ex5 km/h")
egal(90 - 5, 85, 0, "ex5 retenue")
sci(4.0e3 * 3.00e8, 1.2, m="ex5 numérateur")
sci(2 * 24.125e9, 4.825, 4, "ex5 dénominateur")
egal(1.2e12 / 4.825e10, 24.9, 1, "ex5 quotient")
# ex6
v6 = 1.3e3 * 1540 / (2 * 5.0e6 * cos(radians(60)))
egal(v6, 0.40, 2, "ex6 vs")
egal(1.2 / 0.40, 3, 0, "ex6 facteur")
egal(3 * 1.3, 3.9, 1, "ex6 Δf")
sci(2 * 5.0e6 * 0.50, 5.0, m="ex6 dénominateur")
# ex7
v7 = 3.00e8 * (662.9 - 656.3) / 656.3
sci(v7, 3.0, m="ex7 v")
egal(v7 / 1e3, 3017, 0, "ex7 km/s")
egal(3017 / 70, 43, 0, "ex7 Mpc")
egal(43 * 3.26, 140, 0, "ex7 Mal")
egal(v7 / 3e8, 0.01, 2, "ex7 v/c")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "vE = ..." in c][0]
ok(code8.splitlines()[4] == "    vE = ...", "ex8 ligne 5")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    vE = ...", "    vE = v * (fa - fe) / (fa + fe)"), {})
ok(s.getvalue().strip() == "25.3\n10.0\n42.9", f"ex8 sortie {s.getvalue()!r}")
ok("`25.3`, `10.0` et `42.9`" in EXOS and "    vE = v * (fa - fe) / (fa + fe)\n" in EXOS, "ex8 texte")
egal(25.3 * 3.6, 91, 0, "ex8 91")
egal(10.0 * 3.6, 36, 0, "ex8 36")
egal(42.9 * 3.6, 154, 0, "ex8 154")
egal(340 * 28 / 880, 10.8, 1, "ex8 sensibilité")
egal((10.8 - 10.0) / 10.0 * 100, 8, 0, "ex8 %")
# ex9
egal(440 * 340 / 170, 880, 0, "ex9 170")
egal(440 * 340 / 40, 3740, 0, "ex9 300")
egal(440 * 340 / 10, 14960, 0, "ex9 330")
# ex10
egal(343 * (1 - 2500 / 2537), 5.0, 1, "ex10 vE")
egal(2.0 / 0.40, 5.0, 1, "ex10 chrono")
egal(343 / 2537, 0.14, 2, "ex10 sensibilité")
# ex11
egal(3.00e8 / 2.8e9, 0.11, 2, "ex11 λ")
egal(2 * 2.8e9 * 20 / 3.00e8, 373, 0, "ex11 Δf")
egal(560 * 3.00e8 / (2 * 2.8e9), 30, 0, "ex11 v")
sci(560 / 2.8e9, 2, 1, "ex11 relatif")
sci(2 * 2.8e9, 5.6, m="ex11 dénominateur")
# ex12
sci(589.0 * 56 / 3.00e8, 1.1, m="ex12 Δλ")

# =================================================================== refonte du 2026-11-12
# cours
egal(440 * 350 / 340, 453, 0, "cours récepteur mobile")
egal(440 * 10 / 340, 12.9, 1, "cours approx 12,9")
egal(440 * 340 / 330 - 440, 13.3, 1, "cours exact 13,3")
egal(340 * 65 / 885, 25, 0, "cours ambulance retrouvée")
egal(340 * (1 - 1000 / 1030), 9.9, 1, "cours buzzer 9,9")
egal(340 * (1 - 1000 / 1030) * 3.6, 36, 0, "cours buzzer 36 km/h")
egal(1000 / 1030, 0.9709, 4, "cours rapport 0,9709")
egal(340 * (1 - 0.97), 10.2, 1, "cours arrondi 10,2")
egal(483 - 440, 43, 0, "cours +43")
egal(440 - 404, 36, 0, "cours -36")
sci(2 * 24.125e9 * 25 / 3.00e8, 4.0, m="cours radar")
egal(656.3 * 3.0e6 / 3.00e8, 6.6, 1, "cours galaxie Δλ")
egal(656.3 + 6.6, 662.9, 1, "cours galaxie λ")
sci(3.0e5 / 3.00e8, 1.0, m="cours Andromède v/c")
egal(656.3 * 1e-3, 0.66, 2, "cours Andromède Δλ")
egal(656.3 - 0.656, 655.6, 1, "cours Andromède λ")
egal(2 * 5.0e6 * 0.40 / 1540 / 1e3, 2.6, 1, "cours échographie")
egal(4000 / 343, 12, 0, "cours TP 12 Hz")
egal(100 / 12, 8, 0, "cours TP 8 %")
# exercices
egal(340 / 200, 1.70, 2, "ex2 λ")
egal(310 / 200, 1.55, 2, "ex2 λ devant")
egal(370 / 200, 1.85, 2, "ex2 λ derrière")
egal(340 / 1.55, 219, 0, "ex2 vérif")
egal(200 * 340 / 310, 219.4, 1, "ex2 219,4")
egal(200 * 340 / 370, 183.8, 1, "ex2 183,8")
egal(476 + 410, 886, 0, "ex4 somme")
egal(441 * 340 / (340 + 25.3), 410, 0, "ex4 vérif fe")
egal(340 + 25.3, 365.3, 1, "ex4 365,3")
v5b = 3.5e3 * 3.00e8 / 4.825e10
egal(v5b, 21.8, 1, "ex5 21,8")
egal(v5b * 3.6, 78, 0, "ex5 78 km/h")
egal(78 - 5, 73, 0, "ex5 73")
egal(5.0e6 / 2.0e4, 250, 0, "ex6 250 fois")
egal(cos(60), -0.95, 2, "ex6 cos 60 rad")
egal(1540 / 5.0e6 * 1e3, 0.31, 2, "ex6 λ mm")
egal(6.6 / 656.3 * 100, 1.006, 3, "ex7 rapport")
egal(13.2 / 6.6, 2, 0, "ex7 facteur 2")
sci(3.00e8 * 13.2 / 656.3, 6.0, m="ex7 v2")
egal(3.00e8 * 13.2 / 656.3 / 1e3 / 70, 86, 0, "ex7 d2")
egal(440 + 440 * 170 / 340, 660, 0, "ex9 approximation 660")
egal(340 / 440, 0.77, 2, "ex9 λ")
egal(10 / 440, 0.023, 3, "ex9 λR")
egal(340 * 440 / 10, 14960, 0, "ex9 vérif")
egal((340 / 440) / (10 / 440), 34, 0, "ex9 34 fois")
egal(2500 / 2537, 0.98542, 5, "ex10 rapport")
egal(1 - 2500 / 2537, 0.01458, 5, "ex10 1 - rapport")
egal(343 * 0.01, 3.4, 1, "ex10 arrondi 3,4")
egal((5.0 - 3.43) / 5.0 * 100, 31, 0, "ex10 erreur 30 %")
egal(0.14 / 5.0 * 100, 3, 0, "ex10 3 %")
egal(2537 - 2500, 37, 0, "ex10 37 Hz")
egal(500 * 5.0 / 343, 7, 0, "ex10 7 Hz")
egal(100 / (500 * 5.0 / 343), 14, 0, "ex10 14 %")
egal(3.00e8 / 2.8e9, 0.107, 3, "ex11 0,107")
sci(56 / 3.00e8, 1.9, m="ex12 v/c")
sci(589.0 * 1.9e-7, 1.1, m="ex12 Δλ arrondi")
egal(4.23 / 4, 1.1, 1, "ex12 premier maximum")
egal(4.23 * 5 / 4, 5.3, 1, "ex12 second maximum")
egal(4.23 / 2, 2.1, 1, "ex12 bleu début")
egal(4.23 * 1.5, 6.3, 1, "ex12 bleu 6,3")
egal(4.23 * 2, 8.5, 1, "ex12 bleu 8,5")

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
from math import pi as _pi
# 6088 Q6 : troisième loi de Kepler
G_, M_ = 6.67e-11, 2.2e30
T_ = 4.2 * 24 * 3600
egal(T_ / 1e5, 3.63, 2, "6088 Q6 période en s")
egal(G_ * M_ / 1e20, 1.47, 2, "6088 Q6 GM")
egal(T_ ** 2 / 1e11, 1.32, 2, "6088 Q6 T2")
a3 = G_ * M_ * T_ ** 2 / (4 * _pi ** 2)
egal(a3 / 1e29, 4.9, 1, "6088 Q6 a3")
a_ = a3 ** (1 / 3)
egal(a_ / 1e9, 7.9, 1, "6088 Q6 a")
egal(5.8e10 / a_, 7, 0, "6088 Q6 rapport Mercure")
egal(2 * _pi * a_ / T_ / 1e5, 1.4, 1, "6088 Q6 vitesse orbitale")
ok(abs(86400 ** (2 / 3) - 2000) < 100, "6088 Q6 facteur environ 2 000")
# figure de la moto
egal(340 / 200, 1.70, 2, "6078 lambda arrêt")
egal(310 / 200, 1.55, 2, "6078 lambda devant")
egal(370 / 200, 1.85, 2, "6078 lambda derrière")
# cours : exoplanète, décalage relatif
ok(56 / 3.00e8 < 1e-6, "cours exoplanète : décalage relatif inférieur à 1e-6")
ok("Détecter une exoplanète" in COURS, "cours : remarque exoplanète")
# 6080 EF : moyenne des deux paliers
egal((476 + 410) / 2, 443, 0, "6080 moyenne des paliers")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Effet Doppler" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_455.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_455.txt').read_text(encoding='utf-8')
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
