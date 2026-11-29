# -*- coding: utf-8 -*-
"""Vérification de la notion 443 « Stratégies de synthèse organique » : équations équilibrées, quantités,
rendements, équilibres d'estérification (second degré), économies d'atomes, rendements globaux, programmes
exécutés (y compris celui à compléter), structure et largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from collections import Counter
from math import sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_444.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_382.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def compter(f):
    f = f.replace("-", "").replace("=", "")
    tot, q = Counter(), 0
    m = re.search(r"([+-])$", f)

    def bloc(s, i):
        t = Counter()
        while i < len(s):
            ch = s[i]
            if ch == "(":
                sous, i = bloc(s, i + 1)
                mm = re.match(r"\d+", s[i:])
                k = int(mm.group()) if mm else 1
                i += len(mm.group()) if mm else 0
                for a, n in sous.items():
                    t[a] += k * n
            elif ch == ")":
                return t, i + 1
            else:
                mm = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
                t[mm.group(1)] += int(mm.group(2) or 1)
                i += len(mm.group())
        return t, i

    return bloc(f, 0)[0]


def membre(m):
    tot, q = Counter(), 0
    for terme in m.split(" + "):
        terme = terme.strip()
        mm = re.match(r"^(\d+) (.*)$", terme)
        n, e = (int(mm.group(1)), mm.group(2)) if mm else (1, terme)
        if e == "e-":  # électron (demi-équation)
            q -= n
            continue
        if e.endswith("+") or (e.endswith("-") and not e.endswith("--")):
            q += n * (1 if e.endswith("+") else -1)
            e = e[:-1]
        for a, k in compter(e).items():
            tot[a] += n * k
    return tot, q


n_eq = 0
for eq in re.findall(r"\\ce\{([^{}]*(?:->|<=>)[^{}]*)\}", TOUT):
    sep = " <=> " if " <=> " in eq else " -> "
    if sep not in eq or eq.strip().startswith(sep.strip()):
        continue
    g, d = eq.split(sep)
    ok(membre(g) == membre(d), f"équation non équilibrée : {eq} {membre(g)} {membre(d)}")
    n_eq += 1
ok(n_eq >= 5, f"équations contrôlées : {n_eq}")
# équations écrites en deux morceaux
ok(membre("CH3COOH + C2H5OH") == membre("CH3COOC2H5 + H2O"), "ex4 estérification (deux lignes)")
ok(membre("CH3-CH2-Cl + HO-") == membre("CH3-CH2-OH + Cl-"), "ex1 b (deux morceaux)")
ok(membre("CH3-CH=CH2 + HBr") == membre("CH3-CHBr-CH3"), "ex1 a (deux morceaux)")
ok(membre("CH3-CHOH-CH3") == membre("CH3-CH=CH2 + H2O"), "ex1 c (deux morceaux)")
ok(membre("CH3-COOH + HO-") == membre("CH3-COO- + H2O"), "ex1 d (deux morceaux)")
ok(membre("CH3-CH2-Br + HO-") == membre("CH3-CH2-OH + Br-"), "substitution (deux lignes)")

# =================================================================== cours : estérification
def x_eq(r_):
    a, b, c = 3, -4 * (1 + r_), 4 * r_
    return (-b - sqrt(b * b - 4 * a * c)) / (2 * a)


ok(r(x_eq(1), 2) == 0.67 and r(x_eq(3), 2) == 0.90, "cours 67 % et 90 %")

# =================================================================== exercice 3
m3 = 0.81 * 15.0
n3 = m3 / 88.0
ok(r(m3, 2) == 12.15 and r(n3, 3) == 0.138, "ex3 alcool")
ok(n3 < 0.20, "ex3 limitant")
ok(r(0.138 * 130.0, 1) == 17.9 and r(n3 * 130.0, 1) == 17.9, "ex3 m max")
ok(r(11.7 / (n3 * 130.0), 2) == 0.65, "ex3 rendement")

# =================================================================== exercice 4
ok(abs(x_eq(1) - 2 / 3) < 1e-12, "ex4 équimolaire")
ok(16 ** 2 - 4 * 3 * 12 == 112, "ex4 discriminant")
ok(r((16 - sqrt(112)) / 6, 2) == 0.90 and r((16 + sqrt(112)) / 6, 1) == 4.4, "ex4 racines")
x4 = (16 - sqrt(112)) / 6
ok(abs(x4 ** 2 / ((1 - x4) * (3 - x4)) - 4) < 1e-9, "ex4 vérification K")

# =================================================================== exercice 5
na = 5.0 / 138
nan = 7.0 * 1.08 / 102
ok(r(na * 100, 2) == 3.62 and r(nan * 100, 2) == 7.41, "ex5 quantités")
ok(r(3.62e-2 * 180, 2) == 6.52 and r(na * 180, 2) == 6.52, "ex5 m max")
ok(r(5.1 / (na * 180), 2) == 0.78, "ex5 rendement")

# =================================================================== exercice 6
ok(membre("C8H18") == membre("C4H10 + C4H8"), "ex6 craquage")

# =================================================================== exercice 7
ok(r(46.0 / (108.9 + 40.0), 2) == 0.31, "ex7 EA voie 1")
ok(46.0 / (28.0 + 18.0) == 1.0, "ex7 EA voie 2")
ok(r(108.9 + 40.0 - 46.0, 1) == 102.9 and r(102.9 / 46.0, 1) == 2.2, "ex7 déchets")
ok(r(22.99 + 79.90, 1) == 102.9, "ex7 M(NaBr) cohérente")

# =================================================================== exercice 8 : programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)


def executer(code):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    return s.getvalue().strip()


code1 = next(b for b in blocs if "total = ..." in b)
ok(code1.splitlines()[3] == "    total = ...", "ex8 ligne 4")
ok(executer(code1.replace("    total = ...", "    total = total * r")) == "0.581", "ex8 affichage 1")
code2 = next(b for b in blocs if "while" in b)
ok(executer(code2) == consoles[0].strip() == "6 0.531", "ex8 affichage 2")
ok(r(0.9 ** 7, 3) == 0.478, "ex8 sept étapes")

# =================================================================== exercice 9
ok(r(0.9 ** 5, 2) == 0.59, "ex9 rendement global")

# =================================================================== exercice 10
n1 = 3.0 / 109
n2 = 4.0 * 1.08 / 102
ok(r(n1 * 100, 2) == 2.75 and r(n2 * 100, 2) == 4.24 and n1 < n2, "ex10 quantités")
ok(r(n1 * 151, 2) == 4.16 and r(2.75e-2 * 151, 2) == 4.15, "ex10 m max")
ok(r(3.2 / (n1 * 151), 2) == 0.77, "ex10 rendement")
# 4-aminophénol + anhydride -> paracétamol + acide éthanoïque
ok(membre("HO-C6H4-NH2 + (CH3CO)2O") == membre("HO-C6H4-NH-CO-CH3 + CH3COOH"), "ex10 équation")

# =================================================================== exercice 11
ok(r(0.85 ** 6, 2) == 0.38 and r(0.85 ** 3, 2) == 0.61, "ex11 rendements")
ok(r(1 / 0.40 - 1, 1) == 1.5 and r(1 / 0.77 - 1, 2) == 0.30, "ex11 déchets")
ok(r((1 / 0.40 - 1) / (1 / 0.77 - 1), 0) == 5, "ex11 cinq fois moins")

# =================================================================== exercice 12
ok(r(0.90 * 0.85, 2) == 0.77, "ex12 rendement")
ok(membre("CH2=CH-CH3 + H2O") == membre("CH3-CH(OH)-CH3"), "ex12 R1")
ok(compter("CH3-COO-CH(CH3)2") + compter("H2O") == compter("CH3COOH") + compter("CH3-CH(OH)-CH3"), "ex12 ester")

# =================================================================== refonte du 2026-11-11 (cours et questions ajoutées)
ok(r(0.10 * 116, 1) == 11.6 and r(8.1 / 11.6, 2) == 0.70, "cours rendement éthanoate de butyle")
ok(r(0.90 * 0.80 * 0.67, 2) == 0.48, "cours chaîne éthène → ester")
ok(r(88.0 / (60.0 + 46.0), 2) == 0.83 and r(88.0 / (60.0 + 28.0), 2) == 1.00, "cours économie d'atomes ester")
ok(r(0.85 ** 3, 2) == 0.61 and r(0.85 ** 5, 2) == 0.44, "cours coût d'une protection")
ok(0.25 < (0.85 ** 3 - 0.85 ** 5) / 0.85 ** 3 < 0.30, "cours plus d'un quart")
ok(r(0.90 * 17.9, 1) == 16.1, "ex3 masse à 90 %")
ok(r(0.5 ** (1 / 10), 3) == 0.933, "ex8 rendement par étape pour 10 étapes")
ok(r(0.9 * 0.85, 3) == 0.765 and r(0.765 * 0.95, 4) == 0.7268 and r(0.7268 * 0.80, 3) == 0.581, "ex8 produits successifs")
ok(r(0.9 ** 6, 2) == 0.53 and r(0.9 ** 3, 2) == 0.73, "ex8 6 ou 3 étapes")
ok(r(0.53 / 0.73, 2) == 0.73, "ex8 un quart de réactifs en moins")
ok(r((108.9 + 40.0) / 46.0, 2) == 3.24 and r((28.0 + 18.0) / 46.0, 2) == 1.00, "ex7 masse de réactifs")
ok(r(1 / 0.31, 1) == 3.2, "ex7 inverse de l'EA")
ok(1.5 * 10000 == 15000 and 0.30 * 10000 == 3000 and 15000 - 3000 == 12000, "ex11 déchets annuels")
ok(r(0.61 / 0.38, 1) == 1.6, "ex11 1,6 fois")
ok(r(0.80 * 0.67, 2) == 0.54 and r(0.90 * 0.67, 2) == 0.60, "ex12 branches")
ok(90 - 59 == 31, "ex9 31 points")
ok(membre("C2H6O + H2O") == (lambda m: m)(membre("C2H4O2 + 4 H+ + 4 e-")), "ex6 demi-équation éthanol")

# =================================================================== structure et largeur
titres = [t for t in re.findall(r"^=== (.+)$", EXOS, re.M) if t.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Stratégies de synthèse organique" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")
ok(not re.search(r"\\ce\{-(?!>)[^{}]*[A-Za-z0-9)]-\}", TOUT), "tiret final mhchem lu comme une charge")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|qquad|longrightarrow|to|iff|rightleftharpoons)", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi)\b", "x", s)
    s = s.replace(r"\dots{}", "...")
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
_COURS = (_ICI / 'cours_444.txt').read_text(encoding='utf-8')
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

print(f"TOUT EST JUSTE : {OK[0]} contrôles ({n_eq} équations).")
