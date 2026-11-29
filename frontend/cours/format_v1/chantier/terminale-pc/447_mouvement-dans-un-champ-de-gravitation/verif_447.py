# -*- coding: utf-8 -*-
"""Vérification de la notion 447 « Mouvement dans un champ de gravitation » : troisième loi de Kepler
établie par sympy, tous les calculs refaits, positions de l'exercice 10 recalculées par l'équation de Kepler,
programmes exécutés (y compris celui à compléter), structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import cos, dist, pi, sin, sqrt
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_448.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_386.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
G, MT, RT = 6.67e-11, 5.97e24, 6.37e6


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r_(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r_(x, d) == attendu, f"{m} : {x} -> {r_(x, d)} ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    ex = int(f"{x:e}".split("e")[1])
    ok(r_(x / 10 ** ex, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{ex}")


# =================================================================== cours (sympy)
Gs, Ms, rs = sp.symbols("G M r", positive=True)
vs = sp.sqrt(Gs * Ms / rs)
Ts = 2 * sp.pi * rs / vs
ok(sp.simplify(Ts ** 2 / rs ** 3 - 4 * sp.pi ** 2 / (Gs * Ms)) == 0, "cours troisième loi")
v_l = sqrt(G * MT / 3.84e8)
sci(v_l, 1.02, 3, "cours v Lune")
sci(2 * pi * 3.84e8 / v_l, 2.37, 3, "cours T Lune")
egal(2 * pi * 3.84e8 / v_l / 86400, 27.4, 1, "cours T jours")
r_geo = (G * MT * 86164 ** 2 / (4 * pi ** 2)) ** (1 / 3)
egal(r_geo / 1e5, 421, 0, "cours r géo (42 100 km)")
egal((r_geo - RT) / 1e5, 358, 0, "cours altitude géo (35 800 km)")

# =================================================================== exercice 1
sci(G * MT * 7.35e22 / 3.84e8 ** 2, 2.0, m="ex1 F")
sci(G * MT / 3.84e8 ** 2, 2.7, m="ex1 a")
egal(9.81 / (G * MT / 3.84e8 ** 2), 3633, 0, "ex1 rapport ≈ 3 600")
egal(3.84e8 / RT, 60, 0, "ex1 60 fois")

# =================================================================== exercice 2
r2 = RT + 800e3
sci(sqrt(G * MT / r2), 7.45, 3, "ex2 v")
T2 = 2 * pi * r2 / sqrt(G * MT / r2)
sci(T2, 6.05, 3, "ex2 T")
egal(T2 / 60, 101, 0, "ex2 minutes")

# =================================================================== exercice 4
sci(r_geo, 4.21, 3, "ex4 r")
sci(2 * pi * r_geo / 86164, 3.07, 3, "ex4 v")

# =================================================================== exercice 5
T5 = 1.769 * 86400
sci(T5, 1.528, 4, "ex5 T")
MJ = 4 * pi ** 2 * 4.22e8 ** 3 / (G * T5 ** 2)
sci(MJ, 1.90, 3, "ex5 MJ")
egal(MJ / MT, 319, 0, "ex5 rapport (≈ 320)")
egal(4.22e5 * (3.551 / 1.769) ** (2 / 3) / 1e3, 672, 0, "ex5 Europe")

# =================================================================== exercice 6
egal(76 ** 2, 5776, 0, "ex6 T²")
egal(5776 ** (1 / 3), 17.9, 1, "ex6 a")
egal(2 * 5776 ** (1 / 3) - 0.59, 35.3, 1, "ex6 aphélie")

# =================================================================== exercice 7
T7 = 11 * 3600 + 58 * 60
egal(T7, 43080, 0, "ex7 T")
r7 = (G * MT * T7 ** 2 / (4 * pi ** 2)) ** (1 / 3)
sci(r7, 2.66, 3, "ex7 r")
egal((r7 - RT) / 1e5, 202, 0, "ex7 altitude (20 200 km)")
sci(2 * pi * r7 / T7, 3.87, 3, "ex7 v")
egal(2 ** (2 / 3), 1.59, 2, "ex7 2^(2/3)")
egal(4.215e7 / 2.655e7, 1.59, 2, "ex7 rapport")

# =================================================================== programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)


def executer(code):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    return s.getvalue().strip()


ok(executer(blocs[0]) == consoles[0].strip(), "cours programme")
code8 = next(b for b in blocs if "k = ..." in b)
ok(code8.splitlines()[7] == "    k = ...", "ex8 ligne 8")
sortie8 = executer(code8.replace("    k = ...", "    k = T[i]**2 / a[i]**3"))
ok([l.split()[-1] for l in sortie8.splitlines()] == ["1.002", "1.001", "1.0", "1.0", "0.999"], f"ex8 {sortie8!r}")
egal(30.07 ** 1.5, 165, 0, "ex8 Neptune")
code10 = next(b for b in blocs if "def aire" in b)
ok(executer(code10) == "0.0249\n0.0251", f"ex10 {executer(code10)!r}")

# =================================================================== exercice 9
TP = 7.65 * 3600
egal(TP, 27540, 0, "ex9 T")
sci(4 * pi ** 2 * 9.38e6 ** 3 / (G * TP ** 2), 6.4, m="ex9 M Mars")
TD = 7.65 * (23460 / 9380) ** 1.5
egal(TD, 30.3, 1, "ex9 T Deimos")
sci(2 * pi * 9.38e6 / TP, 2.14, 3, "ex9 v Phobos")
sci(2 * pi * 2.346e7 / (30.3 * 3600), 1.35, 3, "ex9 v Deimos")

# =================================================================== exercice 10 (équation de Kepler)
def pos(t, e=0.6):
    M = 2 * pi * t
    E = M
    for _ in range(80):
        E = E - (E - e * sin(E) - M) / (1 - e * cos(E))
    return (cos(E) - e, sqrt(1 - e * e) * sin(E))


ok(all(abs(u - v) < 6e-5 for u, v in zip(pos(0.01), (0.3878, 0.1244))), "ex10 P'")
ok(all(abs(u - v) < 6e-5 for u, v in zip(pos(0.51), (-1.5992, -0.0314))), "ex10 A'")
egal(0.400 * 0.1244 / 2, 0.0249, 4, "ex10 aire à la main")
egal(dist((0.4, 0.0), (0.3878, 0.1244)), 0.125, 3, "ex10 PP'")
egal(dist((-1.6, 0.0), (-1.5992, -0.0314)), 0.0314, 4, "ex10 AA'")
egal(dist((0.4, 0.0), (0.3878, 0.1244)) / dist((-1.6, 0.0), (-1.5992, -0.0314)), 4.0, 1, "ex10 rapport")

# =================================================================== exercice 11
r11 = RT + 540e3
v11 = sqrt(G * MT / r11)
sci(v11, 7.59, 3, "ex11 v")
T11 = 2 * pi * r11 / v11
sci(T11, 5.72, 3, "ex11 T")
egal(T11 / 60, 95, 0, "ex11 minutes")
egal(86400 / T11, 15, 0, "ex11 tours")
F11 = G * MT * 11e3 / r11 ** 2
sci(F11, 9.2, m="ex11 F")
sci(11e3 * 9.81, 1.08, 3, "ex11 P sol")
egal((1 - F11 / (11e3 * 9.81)) * 100, 15, 0, "ex11 baisse 15 %")

# =================================================================== exercice 12
UA = 1.496e11
for nom, T, a, k in (("b", 1.511, 0.01154, 3.31), ("e", 6.10, 0.02925, 3.32), ("h", 18.77, 0.0619, 3.31)):
    sci((T * 86400) ** 2 / (a * UA) ** 3, k, 3, f"ex12 rapport {nom}")
sci(1.511 * 86400, 1.306, 4, "ex12 T b")
sci(0.01154 * UA, 1.726, 4, "ex12 r b")
M12 = 4 * pi ** 2 / (G * 3.31e-18)
sci(M12, 1.79, 3, "ex12 M")
egal(M12 / 1.99e30, 0.09, 2, "ex12 M/Msoleil")
re_ = 0.02925 * UA
Te = 6.10 * 86400
sci(re_, 4.38, 3, "ex12 r e")
sci(Te, 5.27, 3, "ex12 T e")
sci(2 * pi * re_ / Te, 5.22, 3, "ex12 v e")
egal(0.0619 * (30 / 18.77) ** (2 / 3), 0.0846, 4, "ex12 huitième planète")

# =================================================================== refonte du 2026-11-11 : cours
GMT = G * MT
egal(GMT / RT ** 2, 9.81, 2, "cours g0")
egal(GMT / 6.77e6 ** 2, 8.69, 2, "cours g ISS")
egal(GMT / 6.77e6 ** 2 / (GMT / RT ** 2) * 100, 89, 0, "cours 89 %")
ok(abs(RT + 400e3 - 6.77e6) < 1, "cours r ISS")
v_iss = sqrt(GMT / 6.77e6)
sci(v_iss, 7.67, 3, "cours v ISS")
egal(v_iss * 3.6 / 100, 276, 0, "cours 27 600 km/h")
T_iss = 2 * pi * 6.77e6 / v_iss
sci(T_iss, 5.55, 3, "cours T ISS")
egal(T_iss / 60, 92, 0, "cours 92 min")
egal(86400 / T_iss, 16, 0, "cours près de 16 tours")
TS = 365.25 * 86400
sci(TS, 3.156, 4, "cours T Terre")
MS = 4 * pi ** 2 * 1.496e11 ** 3 / (G * TS ** 2)
sci(MS, 1.99, 3, "cours M Soleil")
ok(MS / MT > 3e5, "cours plus de 300 000 Terres")
egal(1.524 ** 1.5, 1.88, 2, "cours Mars")

# =================================================================== refonte : exercices
egal(3.84e8 / RT, 60, 0, "ex1 rapport des distances")
egal(9.81 / 2.70e-3 / 100, 36, 0, "ex1 ≈ 3 600")
sci(GMT * 7.35e22, 2.93, 3, "ex1 numérateur")
sci(3.84e8 ** 2, 1.47, 3, "ex1 r²")
egal(86400 / T2, 14, 0, "ex2 tours par jour")
egal(sqrt(r2 / 800e3), 3.0, 1, "ex2 trois fois trop grande")
sci(v_iss, 7.67, 3, "ex2 v ISS")
egal(sqrt(GMT / r2) / (2 * pi * r_geo / 86164), 2.4, 1, "ex4 deux fois et demie")
egal(2 * (r_geo - RT) / 3.00e8, 0.24, 2, "ex4 aller-retour")
ok(abs((r_geo - RT) - 3.58e7) < 1e5, "ex4 h 3,58e7")
sci(2 * pi * 4.22e8 / T5, 1.73, 3, "ex5 v Io")
egal(5776 ** (1 / 3), 17.9, 1, "ex6 a")
egal((2 * 5776 ** (1 / 3) - 0.59) / 0.59, 60, 0, "ex6 rapport des vitesses")
egal(35.3 / 0.59, 60, 0, "ex6 rapport affiché")
egal(3.00e8 * 1e-6, 300, 0, "ex7 erreur de 300 m")
egal(84.0 ** (2 / 3), 19.2, 1, "ex8 Uranus")
ok(executer("print(84.0**(2/3))") == str(84.0 ** (2 / 3)), "ex8 ligne Uranus")
egal(MT / (4 * pi ** 2 * 9.38e6 ** 3 / (G * TP ** 2)), 9, 0, "ex9 dix fois moins")
egal((24.6 / 7.65) ** (2 / 3), 2.18, 2, "ex9 facteur")
sci(9380 * (24.6 / 7.65) ** (2 / 3), 2.04, 3, "ex9 aréostationnaire")
sci(4 * pi ** 2 * 9.38e6 ** 3, 3.26, 3, "ex9 numérateur")
sci(G * TP ** 2, 5.06, 3, "ex9 dénominateur")
egal((0.0251 - 0.0249) / 0.025 * 100, 1, 0, "ex10 écart 1 %")
egal(GMT / r11 ** 2, 8.3, 1, "ex11 g")
egal(v11 ** 2 / r11, 8.3, 1, "ex11 a")
egal(r11 / 1e6, 6.91, 2, "ex11 r")
egal(M12 / 1.99e30, 0.090, 3, "ex12 rapport des masses")
egal(6.10 * sqrt(M12 / 1.99e30), 1.83, 2, "ex12 période autour du Soleil")
ok(6.10 / (6.10 * sqrt(M12 / 1.99e30)) > 3, "ex12 plus de trois fois")
egal(9.81 / 2.7e-3, 3633, 0, "ex1 rapport exact")
# compléments du cours et des corrigés
egal(G * 7.35e22 / 1.737e6 ** 2, 1.6, 1, "cours g Lune")
egal(9.81 / (G * 7.35e22 / 1.737e6 ** 2), 6, 0, "cours six fois moins")
egal(1.017 / 0.983, 1.035, 3, "cours rapport périhélie/aphélie")
egal(30.3 / 29.3, 1.03, 2, "cours vitesses Terre")
egal(35800 / 400, 90, 0, "cours 90 fois plus haut")
ok((1 - RT / r_geo) / 2 > 0.40, "cours plus de 40 % visible")
egal(42100 / 6770, 6.2, 1, "cours rapport des rayons")
egal(sqrt(42100 / 6770), 2.5, 1, "cours facteur des vitesses")
egal(sqrt(42100 / 6770) * 3.07, 7.7, 1, "cours v ISS par rapport")
egal(17.9 ** 3, 5735, 0, "ex6 vérification")
ok(abs(30.07 ** 3 - 27190) < 5, "ex8 30,07³")
ok(abs(165 ** 2 / 30.07 ** 3 - 1) < 0.002, "ex8 0,2 %")
egal(84.0 ** 2 / 3, 2352, 0, "ex8 piège des parenthèses")
egal(42100 / 6370, 6.6, 1, "ex4 six rayons")
egal(v11 * 3.6 / 100, 273, 0, "ex11 27 300 km/h")
egal(58 / 60, 0.967, 3, "ex7 minutes en heures")
ok(sqrt(G * MT / r2) > 2 * pi * r7 / T7 > 2 * pi * r_geo / 86164, "ex7 vitesse intermédiaire")
egal((2 * pi * re_ / Te) / 3.0e4, 1.7, 1, "ex12 presque deux fois")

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
egal(360 * 6050 / 86164, 25.3, 1, "ex2 angle de rotation entre deux passages")
egal(round(40000 * 25.3 / 360, -2), 2800, 0, "ex2 décalage à l'équateur")
ok(abs(14 * 360 * 6050 / 86164 - 360) < 10, "ex2 quatorze passages : presque un tour")
egal(6050 / 60, 101, 0, "ex2 période en minutes")
egal(2 ** (2 / 3), 1.59, 2, "ex7 2^(2/3)")
# figure de la comète de Halley : demi-grand axe et grand axe
egal((0.59 + 35.3) / 2 * 2, 35.9, 1, "ex6 grand axe")
egal(30.07 ** 1.5, 165, 0, "ex8 Neptune")
egal(84.0 ** (2 / 3), 19.2, 1, "ex8 Uranus")
egal(9.537 ** 1.5, 29.5, 1, "figure Saturne")

# =================================================================== structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Mouvement dans un champ de gravitation" in FICHE, "titre fiche")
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
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi)\b", "x", s)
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
_COURS = (_ICI / 'cours_448.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_448.txt').read_text(encoding='utf-8')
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

for _n in ("en1_terre_lune", "en2_satellite", "en11_hubble"):
    _ok("vecV" not in FMR.FIGURES[_n] and "vec{" not in FMR.FIGURES[_n], "énoncé sans vecteur : " + _n)

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
