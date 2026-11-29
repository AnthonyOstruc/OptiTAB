# -*- coding: utf-8 -*-
"""Vérification de la notion 449 « Modèle du gaz parfait » : tous les calculs refaits (pV = nRT, volume
molaire, masse volumique, Mariotte, plongée, ballon-sonde, zéro absolu, aérosol, coussin gonflable),
programmes exécutés, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import pi, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_450.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_388.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
R = 8.314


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


# cours : pneu et programme Z
sci(3.2e5 * 318 / 288, 3.5, m="cours pneu")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
sortie = s.getvalue().strip()
ok(sortie == "1 1.0\n50 0.98\n100 0.98\n200 1.04\n400 1.26", f"cours Z : {sortie!r}")
ok("```console\n" + sortie + "\n```" in COURS, "console du cours")
egal(8.314 * 273.15 / 1.013e5 * 1000, 22.4, 1, "Vm 0 °C")
egal(8.314 * 293.15 / 1.013e5 * 1000, 24.1, 1, "Vm 20 °C")
# ex2
n2 = 2.0e5 * 1.0e-2 / (R * 293.15)
egal(n2, 0.82, 2, "ex2 n")
sci(2.0e5 * 333.15 / 293.15, 2.3, m="ex2 p2")
# ex3
sci(8.314 * 273.15 / 1.013e5, 2.24, 3, "ex3 Vm m3")
egal(4.0 / 4.0 * 24.06, 24, 0, "ex3 hélium")
# ex4
p4 = 3.2e5 * 318.15 / 288.15
sci(p4, 3.5, m="ex4 p2")
egal((p4 / 3.2e5 - 1) * 100, 10, 0, "ex4 %")
# ex5
r1 = 1.013e5 * 0.029 / (R * 293.15)
r2 = 0.70e5 * 0.029 / (R * 268.15)
egal(r1, 1.21, 2, "ex5 rho mer")
egal(r2, 0.91, 2, "ex5 rho mont Blanc")
egal((1 - r2 / r1) * 100, 24, 0, "ex5 %")
# ex6
pv = [v * p for v, p in [(60, 1013), (50, 1216), (40, 1520), (30, 2027), (20, 3040)]]
ok(pv == [60780, 60800, 60800, 60810, 60800], f"ex6 pV {pv}")
ok((max(pv) - min(pv)) / 60800 < 0.001, "ex6 < 0,1 %")
sci(sum(pv) / 5, 6.08, 3, "ex6 moyenne")
sci(1.013e5 * 60e-6 / (R * 293.15), 2.5, m="ex6 n")
# ex7
egal(2.0e7 * 1.2e-2 / (R * 293.15), 98, 0, "ex7 n")
egal(12 * 200, 2400, 0, "ex7 V")
egal(2400 / (20 * 4), 30, 0, "ex7 durée")
# ex8
code8 = [c for c in re.findall(r"```python\n(.*?)```", EXOS, re.S) if "Z = ..." in c][0]
ok(code8.splitlines()[5] == "    Z = ...", "ex8 ligne 6")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8.replace("    Z = ...", "    Z = p * 1e5 * v / (R * T)"), {})
ok(s.getvalue().strip() == sortie, "ex8 sortie")
ok("$1.0$ ; $0.98$ ; $0.98$ ; $1.04$ ; $1.26$" in EXOS, "ex8 énoncé")
# ex9
V2 = 4.0 * 1.013 / 0.265 * 223.15 / 288.15
egal(V2, 11.8, 1, "ex9 V2")
egal(1.013 / 0.265, 3.8, 1, "ex9 facteur p")
egal(223.15 / 288.15, 0.77, 2, "ex9 facteur T")
# ex10
a = (1.366e5 - 1.000e5) / 100
egal(a, 366, 0, "ex10 pente")
egal(-1.000e5 / a, -273, 0, "ex10 zéro absolu")
# ex11
sci(3.0e5 * 323.15 / 293.15, 3.3, m="ex11 p50")
T11 = 293.15 * 1.0e6 / 3.0e5
egal(T11, 977, 0, "ex11 T")
egal(T11 - 273.15, 704, 0, "ex11 θ")
# ex12
n12 = 1.3e5 * 60e-3 / (R * 303.15)
egal(n12, 3.1, 1, "ex12 n")
egal(n12, 3.09, 2, "ex12 n 3 chiffres")
egal(2 / 3 * 3.09, 2.06, 2, "ex12 NaN3")
egal(2.06 * 65.0, 134, 0, "ex12 masse")

# produits intermédiaires
sci(2.0e5 * 1.0e-2, 2.0, m="pV ex2")
sci(1.013e5 * 0.029, 2.94, 3, m="pM ex5")
sci(0.70e5 * 0.029, 2.03, 3, m="pM ex5 b")
egal(1.013e5 * 60e-6, 6.08, 2, "pV ex6")
sci(2.0e7 * 1.2e-2, 2.4, m="pV ex7")
sci(1.3e5 * 60e-3, 7.8, m="pV ex12")

# =================================================================== refonte du 2026-11-11
NA = 6.02e23
n1L = 1.013e5 * 1e-3 / (R * 293.15)
egal(n1L, 0.042, 3, "cours 1 L : mol")
sci(n1L * NA, 2.5, m="cours 1 L : molécules")
egal(313.15 / 293.15, 1.07, 2, "cours rapport 40/20 °C")
nP = 1.013e5 * 50 / (R * 293.15)
sci(nP, 2.08, 3, "cours pièce n")
egal(nP * 0.029, 60, 0, "cours pièce masse")
egal(2.0 * 3.0 / 1.0 * 293.15 / 277.15, 6.3, 1, "cours bulle")
ok(2.0 * 3.0 * 293.15 / 277.15 > 3 * 2.0, "cours plus que triplé")
ok(1.013e5 * 2.5e-3 / (R * 293.15) < 0.2, "cours ballon de baudruche ~ 0,1 mol")
# exercices
egal(n2 * NA / 1e23, 4.9, 1, "ex2 molécules")
egal(n2 * 29, 24, 0, "ex2 masse")
egal(n2, 0.821, 3, "ex2 n 3 chiffres")
egal(4.0 / 24.1, 0.17, 2, "ex3 ρ hélium")
egal(r1 / (4.0 / 24.06), 7, 0, "ex3 sept fois")
sci(3.2e5 * 288.15 / 318.15, 2.9, m="ex4 lendemain")
ok(abs(1.013e5 * 29 / (R * 293.15) - 1210) < 10, "ex5 piège")
egal(r2 / r1, 0.76, 2, "ex5 rapport")
rE = 0.33e5 * 0.029 / (R * 253.15)
egal(rE, 0.45, 2, "ex5 Everest")
egal(rE / r1, 0.38, 2, "ex5 38 %")
egal(60800 / 15 / 1000, 4.05, 2, "ex6 15 mL")
egal(98 * 0.029, 2.8, 1, "ex7 masse d’air")
egal(6.0 * 4, 24, 0, "ex7 poumons")
sci(R * 273.15 / 4.0e7, 5.68, 3, "ex8 Vm parfait")
egal(7.13e-5 / (R * 273.15 / 4.0e7), 1.26, 2, "ex8 rapport")
p9 = 1.013e5 * 4.0 / 10 * 233.15 / 288.15
egal(p9 / 1e5, 0.33, 2, "ex9 éclatement")
egal(p9 / 1.013e5, 0.32, 2, "ex9 tiers")
egal((1.000e5 + 366 * (-50)) / 1e5, 0.817, 3, "ex10 −50 °C")
egal(20 * 10 / 3, 67, 0, "ex11 piège")
egal(3.0e5 * 4.0e-4, 120, 0, "ex11 pV")
egal(120 / (R * 293.15) * 100, 4.9, 1, "ex11 n")
egal(2.06 * 23.0, 47.4, 1, "ex12 Na")
egal(3.09 * 28.0, 86.5, 1, "ex12 N2")
egal(2.06 * 23.0 + 3.09 * 28.0, 134, 0, "ex12 conservation")
# compléments
egal(1.013e5 / 9.81 / 1000, 10, 0, "cours dix tonnes")
egal(1.013e5 * 0.029 / (R * 373.15), 0.95, 2, "cours air à 100 °C")
egal((4.0 - 1.0) * 2.0 / 0.20, 30, 0, "cours coups de pompe")
egal(40 / 293.15 * 100, 14, 0, "ex2 14 %")
egal(2 * 10 / 24, 0.8, 1, "ex2 ordre de grandeur")
egal(29 / 24.1, 1.2, 1, "ex3 air g/L")
egal(29 / 4.0, 7, 0, "ex3 rapport 7")
egal(3.5 - 3.2, 0.3, 1, "ex4 0,3 bar")
egal(2400 / 20, 120, 0, "ex7 surface 120 min")
egal(373.15 / 273.15, 1.366, 3, "ex10 rapport des T")
egal(1.013 / 0.265, 3.82, 2, "ex9 3,82")
egal(223.15 / 288.15, 0.774, 3, "ex9 0,774")
egal(1.013 / 0.265 * 223.15 / 288.15, 2.96, 2, "ex9 produit")
egal(4.0 * 2.96, 11.8, 1, "ex9 11,8")
egal(60 / 24, 2.5, 1, "ex12 ordre de grandeur")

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
rho_sol = 1.013e5 * 0.029 / (8.314 * 288.15)
rho_10 = 0.265e5 * 0.029 / (8.314 * 223.15)
V_10 = 4.0 * (1.013 / 0.265) * (223.15 / 288.15)
egal(rho_sol, 1.23, 2, "ex9 rho air au sol")
egal(rho_10, 0.414, 3, "ex9 rho air à 10 km")
egal(rho_sol * 4.0 * 9.81, 48, 0, "ex9 poussée au sol")
egal(rho_10 * V_10 * 9.81, 48, 0, "ex9 poussée à 10 km")
ok(abs(rho_sol * 4.0 - rho_10 * V_10) < 1e-9, "ex9 masse d'air déplacé constante")
egal(1.23 * 4.0 * 9.81, 48, 0, "ex9 poussée (valeurs écrites)")
egal(0.414 * 11.8 * 9.81, 48, 0, "ex9 poussée à 10 km (valeurs écrites)")
egal(1 - 5.68 / 7.13, 0.20, 2, "ex8 modèle 20 % sous la mesure")
egal(2400 / (8.314 * 293.15), 0.98, 2, "ex7 erreur bar x L")
egal(0.821 * 0.029, 0.024, 3, "ex2 masse en kg")
egal(0.366e5 / 100, 366, 0, "ex10 pente")
for prof, p_, V_ in ((0, 1, 24), (10, 2, 12), (20, 3, 8), (30, 4, 6)):
    ok(p_ * V_ == 24, f"figure plongée {prof} m")

# structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Modèle du gaz parfait" in FICHE, "titre fiche")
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
_COURS = (_ICI / 'cours_450.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_450.txt').read_text(encoding='utf-8')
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
