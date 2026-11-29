# -*- coding: utf-8 -*-
"""Vérification de la notion 451 « Transferts thermiques et bilans » : tous les calculs refaits (flux,
résistances thermiques, loi de Newton, Stefan-Boltzmann, bilan de la Terre, albédo, bouteille isotherme),
programmes exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_452.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_390.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
from math import exp, log
sig = 5.67e-8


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
Rb = 0.20 / (1.75 * 10)
egal(Rb, 0.011, 3, "cours R béton")
egal(20 / Rb, 1750, 0, "cours Φ béton")
Rl = 0.10 / (0.040 * 10)
egal(Rl, 0.25, 2, "cours R laine")
egal(Rb + Rl, 0.26, 2, "cours R tot")
egal(20 / (Rb + Rl), 77, 0, "cours Φ isolé")
ok((20 / Rb) / (20 / (Rb + Rl)) > 20, "cours facteur > 20")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "27.6\n28.1", f"cours programme : {s.getvalue()!r}")
ok("```console\n27.6\n28.1\n```" in COURS, "console du cours")
egal(1361 / 4, 340, 0, "cours 340")
egal(0.70 * 340, 238, 0, "cours 238")
T0 = (238 / sig) ** 0.25
egal(T0, 255, 0, "cours T Terre")
egal(255 - 273, -18, 0, "cours θ Terre (avec 255 K)")
egal(288 - 255, 33, 0, "cours effet de serre")
# ex2
egal(3.6e6 / 3600, 1000, 0, "ex2 Φ")
sci(1500 * 7200, 1.08, 3, "ex2 Q")
egal(1.08e7 / 3.6e6, 3.0, 1, "ex2 kWh")
# ex3
R3 = 0.20 / (0.84 * 12)
egal(R3, 0.0198, 4, "ex3 R")
egal(12 / R3, 605, 0, "ex3 Φ")
sci(605 * 86400, 5.2, m="ex3 Q")
egal(605 * 86400 / 3.6e6, 14.5, 1, "ex3 kWh")
# ex4
R4 = 0.12 / (0.035 * 12)
egal(R4, 0.286, 3, "ex4 R2")
egal(0.0198 + R4, 0.306, 3, "ex4 R tot")
P4 = 12 / (R3 + R4)
egal(P4, 39, 0, "ex4 Φ")
egal(P4, 39.3, 1, "ex4 Φ 3 chiffres")
egal(605 / P4, 15, 0, "ex4 facteur")
egal(0.0198 * 39.3, 0.8, 1, "ex4 ΔT1")
egal(12 - 0.8, 11.2, 1, "ex4 ΔT2")
# ex5
tau5 = 0.20 * 4180 / 0.50
egal(tau5, 1672, 0, "ex5 τ")
egal(tau5 / 60, 28, 0, "ex5 τ min")
egal(20 + 60 * exp(-1200 / 1672), 49.3, 1, "ex5 T 20 min")
egal(tau5 * log(3), 1837, 0, "ex5 t 40")
egal(tau5 * log(3) / 60, 31, 0, "ex5 t min")
# ex6
egal(20 + 70 * exp(-1), 45.8, 1, "ex6 T(τ)")
egal(20 + 70 * exp(-3), 23.5, 1, "ex6 T 30")
egal(1 - exp(-1), 0.63, 2, "ex6 63 %")
# ex7
egal(33 + 273, 306, 0, "ex7 T")
egal(sig * 1.8 * 306 ** 4, 895, 0, "ex7 émise")
egal(sig * 1.8 * 293 ** 4, 752, 0, "ex7 reçue")
egal(895 - 752, 143, 0, "ex7 perdue")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "T = ..." in c][0]
ok(code8.splitlines()[3] == "    T = ...", "ex8 ligne 4")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    T = ...", "    T = T + (Text - T) * dt / tau"), {})
ok(s.getvalue().strip() == "31", f"ex8 sortie {s.getvalue()!r}")
ok("`31`" in EXOS and "    T = T + (Text - T) * dt / tau\n" in EXOS, "ex8 texte")
egal(log(3), 1.099, 3, "ex8 ln 3")
egal(28 * log(3), 30.8, 1, "ex8 exact")
egal(80 + (20 - 80) * 30 / 28, 15.7, 1, "ex8 pas de 30")
# ex9
egal(0.70 * 340, 238, 0, "ex9 absorbé")
egal((238 / sig) ** 0.25, 255, 0, "ex9 T")
# ex10
egal(1 / 6.7e-3, 149, 0, "ex10 1/R")
egal(150 * (19 - 5), 2100, 0, "ex10 Φ")
egal(2.1 * 24, 50.4, 1, "ex10 kWh")
egal(50.4 * 0.25, 12.60, 2, "ex10 coût")
egal(150 * 13, 1950, 0, "ex10 Φ'")
egal(150 / 2100 * 100, 7, 0, "ex10 %")
# ex11
egal((0.70 * 340 / sig) ** 0.25, 255, 0, "ex11 A 0,30")
egal(0.72 * 340, 245, 0, "ex11 245")
T28 = (0.72 * 340 / sig) ** 0.25
egal(T28, 256.3, 1, "ex11 A 0,28")
egal(T28 - (0.70 * 340 / sig) ** 0.25, 1.8, 1, "ex11 écart")
egal((0.70 * 340 / sig) ** 0.25, 254.5, 1, "ex11 Te")
egal(2 ** 0.25, 1.19, 2, "ex11 2^1/4")
egal(2 ** 0.25 * 254.5, 303, 0, "ex11 T sol")
egal(303 - 273, 30, 0, "ex11 °C")
# ex12
tau12 = 6 / log(70 / 55)
egal(tau12, 24.9, 1, "ex12 τ")
sci(24.9 * 3600, 8.96, 3, "ex12 τ s")
hS = 4180 / 8.96e4
egal(hS, 0.047, 3, "ex12 hS")
egal(1 / hS, 21, 0, "ex12 R")
egal(20 + 70 * exp(-24 / 24.9), 46.7, 1, "ex12 24 h")
egal(24.9 / 0.5, 50, 0, "ex12 facteur")

# =================================================================== refonte du 2026-11-12
tauC = 0.25 * 4180 / 0.75
egal(tauC, 1393, 0, "cours τ café")
egal(tauC / 60, 23, 0, "cours 23 min")
egal(20 + 60 * exp(-1), 42, 0, "cours café à τ")
egal(exp(-1) * 100, 37, 0, "cours 37 %")
egal(exp(-2) * 100, 14, 0, "cours 14 %")
egal(exp(-3) * 100, 5, 0, "cours 5 %")
PS = sig * 4 * pi * 6.96e8 ** 2 * 5772 ** 4
sci(PS, 3.8, m="cours puissance du Soleil")
sci(4 * pi * 1.496e11 ** 2, 2.81, 3, "cours sphère")
sci(PS / (4 * pi * 1.496e11 ** 2), 1.36, 3, "cours constante solaire")
# exercices
ok(6.0e4 * 2.0 == 1.2e5, "ex2 énergie")
egal(1.2e5 / 500, 240, 0, "ex2 durée")
Rbe = 0.20 / (1.75 * 12)
egal(Rbe, 0.0095, 4, "ex3 R béton")
sci(12 / Rbe, 1.26, 3, "ex3 Φ béton")
egal(1.75 / 0.84, 2.1, 1, "ex3 rapport")
egal(R4 / 0.0198, 14, 0, "ex4 près de quinze fois")
egal(605 - 39.3, 566, 0, "ex4 différence")
sci(566 * 86400, 4.9, m="ex4 énergie")
egal(566 * 86400 / 3.6e6, 13.6, 1, "ex4 kWh")
egal(0.20 * 4180, 836, 0, "ex5 m c")
egal((836 + 300) / 0.50, 2272, 0, "ex5 τ tasse")
egal(2272 / 60, 38, 0, "ex5 38 min")
egal(log(7), 1.95, 2, "ex6 ln 7")
egal(10 * log(7), 19.5, 1, "ex6 30 °C")
egal(2898 / 306, 9.5, 1, "ex7 Wien ~10 µm")
egal(sig * 1.8 * (301 ** 4 - 293 ** 4), 86, 0, "ex7 habillé")
egal(28 * log(3), 30.8, 1, "ex8 30,8")
sci(4 * pi * 6.37e6 ** 2, 5.10, 3, "ex9 surface")
sci(238 * 4 * pi * 6.37e6 ** 2, 1.21, 3, "ex9 puissance totale")
ok(238 * 4 * pi * 6.37e6 ** 2 / 1.9e13 > 1000, "ex9 milliers de fois")
egal(2100 / 2, 1050, 0, "ex10 R doublée")
egal((2.10 - 1.05) * 24, 25.2, 1, "ex10 économie kWh")
egal(25.2 * 0.25, 6.30, 2, "ex10 économie €")
egal((0.68 * 340 / sig) ** 0.25, 252.7, 1, "ex11 A 0,32")
egal((0.70 * 340 / sig) ** 0.25 - (0.68 * 340 / sig) ** 0.25, 1.8, 1, "ex11 −1,8 K")
egal(0.68 * 340, 231, 0, "ex11 231")
egal((1 - (0.68 / 0.70) ** 0.25) * 100, 0.7, 1, "ex11 0,7 %")
egal(log(70 / 40), 0.560, 3, "ex12 ln")
egal(24.9 * log(70 / 40), 13.9, 1, "ex12 sous 60 °C")
egal(1.75 / 0.15, 12, 0, "cours bois/béton")
ok(0.10 * 1.75 / 0.15 > 1, "cours plus d’un mètre de béton")
egal(605 / 39.3, 15, 0, "ex4 rapport flux")
egal(0.306 / 0.0198, 15, 0, "ex4 rapport résistances")
egal(60 * exp(-1200 / 1672), 29.3, 1, "ex5 écart")
egal(23.5 - 20, 3.5, 1, "ex6 écart restant")
sci(238 / sig, 4.20, 3, "ex9 T^4")
sci((238 / sig) ** 0.5, 6.48, 3, "ex9 racine")
egal(150 * 24 / 1000, 3.6, 1, "ex10 3,6 kWh")
egal(0.047 * 70, 3.3, 1, "ex12 3,3 W")
egal(2 ** 0.25, 1.19, 2, "ex11 facteur")
egal(70 * exp(-1), 25.8, 1, "ex6 25,8")
egal(6.30 * 100, 630, 0, "ex10 hiver")
egal((1 - 0.06) * 100, 94, 0, "ex11 océan")
egal((1 - 0.6) * 100, 40, 0, "ex11 glace")
egal(0.84 / 0.035, 24, 0, "ex4 24 fois")
egal((306**4 - 293**4) / (301**4 - 293**4), 1.7, 1, "ex7 1,7 fois")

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
from math import exp as _exp, log as _log  # noqa: E402
tau_m = 6.7e-3 * 2.0e7
egal(tau_m / 1e5, 1.34, 2, "ex10 tau maison (s)")
egal(tau_m / 3600, 37, 0, "ex10 tau maison (h)")
egal(5 + 14 * _exp(-8 / 37.2), 16.3, 1, "ex10 T après 8 h")
egal(_exp(-8 / 37.2), 0.81, 2, "ex10 exponentielle")
egal(5 + 14 * 0.81, 16.3, 1, "ex10 T (valeurs écrites)")
Rb, Rl = 0.20 / (1.75 * 10), 0.10 / (0.040 * 10)
phi_m = 20 / (Rb + Rl)
egal(Rb * phi_m, 0.9, 1, "cours chute dans le béton")
egal(Rl * phi_m, 19, 0, "cours chute dans la laine")
egal(2 * 238, 476, 0, "ex11 sol")
egal(_log(2), 0.69, 2, "ex7 ln 2")
egal(605 * 24, 14520, 0, "ex3 W·h")
egal(150 / 2100 * 100, 7, 0, "ex10 un degré de moins")
egal(1 / 14 * 100, 7, 0, "ex10 un quatorzième")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Transferts thermiques et bilans" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_452.txt').read_text(encoding='utf-8')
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

_ok("fl]" not in FMR.FIGURES["en3_mur"] and "flux" not in FMR.FIGURES["en3_mur"], "ex. 3 : énoncé sans le sens du flux")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
