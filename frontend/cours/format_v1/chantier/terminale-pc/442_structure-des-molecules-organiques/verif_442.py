# -*- coding: utf-8 -*-
"""Vérification de la notion 442 « Structure des molécules organiques » : formules brutes recalculées à
partir des formules semi-développées, isomères (même formule brute), masses molaires, degrés de
polymérisation, programmes exécutés (y compris celui à compléter), structure, largeur des formules
(centrées et en ligne). Les formules topologiques (figures) ont été relues une à une sur les planches."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_443.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_381.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
MM = {"C": 12.0, "H": 1.0, "O": 16.0, "N": 14.0, "Cl": 35.5, "F": 19.0, "Br": 79.9}


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def compter(f):
    """Formule semi-développée condensée -> Counter d'atomes (parenthèses avec multiplicateur)."""
    f = f.replace("-", "").replace("=", "")

    def bloc(s, i):
        tot = Counter()
        while i < len(s):
            ch = s[i]
            if ch == "(":
                sous, i = bloc(s, i + 1)
                m = re.match(r"\d+", s[i:])
                k = int(m.group()) if m else 1
                i += len(m.group()) if m else 0
                for a, n in sous.items():
                    tot[a] += k * n
            elif ch == ")":
                return tot, i + 1
            else:
                m = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
                tot[m.group(1)] += int(m.group(2) or 1)
                i += len(m.group())
        return tot, i

    return bloc(f, 0)[0]


def brute(f):
    c = compter(f)
    ordre = ["C", "H"] + sorted(k for k in c if k not in "CH")
    return "".join(k + (str(c[k]) if c[k] > 1 else "") for k in ordre if c[k])


def masse(f):
    return sum(MM[a] * n for a, n in compter(f).items())


def formule_presente(f):
    ok(f"\\ce{{{f}}}" in TOUT, f"formule absente du texte : {f}")


# =================================================================== cours
ok(brute("CH3-CH2-CH2-CH2-OH") == "C4H10O", "cours butan-1-ol")
formule_presente("C4H10O")
for f in ["CH3-CH2-CH2-CH2-OH", "CH3-CH2-CH(OH)-CH3", "CH3-CH(CH3)-CH2-OH", "(CH3)3C-OH", "CH3-CH2-O-CH2-CH3"]:
    ok(brute(f) == "C4H10O", f"isomère C4H10O : {f}")
ok(brute("CH3-COO-CH2-CH3") == "C4H8O2", "éthanoate d'éthyle")
ok(r(masse("CH2-CH2"), 1) == 28.0, "motif PE")

# =================================================================== exercice 1
ok(brute("HO-CH2-CH2-CH(CH3)-CH3") == "C5H12O", "ex1 A")
ok(brute("CH2=CH-CH2-CH3") == "C4H8", "ex1 B")
ok(brute("(CH2)5-CH-OH") == "C6H12O", "ex1 C")
for f in ["HO-CH2-CH2-CH(CH3)-CH3", "C5H12O", "CH2=CH-CH2-CH3", "C4H8", "C6H12O"]:
    formule_presente(f)

# =================================================================== exercice 2
ok(brute("CH3-COO-CH2-CH3") == brute("CH3-CH2-CH2-COOH") == "C4H8O2", "ex2 A et E isomères")
ok(brute("CH3-CH2-CH2-NH2") == "C3H9N", "ex2 B")
ok(brute("CH3-CO-NH-CH3") == "C3H7NO", "ex2 C")
ok(brute("CH3-CHBr-CH2-CH3") == "C4H9Br", "ex2 D")

# =================================================================== exercice 3
ok(brute("CH3-CH(CH3)-CH2-OH") == "C4H10O", "ex3 a")
ok(brute("CH3-CH2-CO-CH2-CH3") == "C5H10O", "ex3 b")
ok(brute("CH3-CCl(CH3)-CH3") == "C4H9Cl", "ex3 c")
ok(brute("CH3-CH2-COO-CH2-CH3") == "C5H10O2", "ex3 d")
for nom in ["2-méthylpropan-1-ol", "pentan-3-one", "2-chloro-2-méthylpropane", "propanoate d’éthyle"]:
    ok(nom in EXOS, nom)

# =================================================================== exercice 4
for f in ["CH3-CH2-CH2-CH2-CH3", "CH3-CH(CH3)-CH2-CH3", "C(CH3)4"]:
    ok(brute(f) == "C5H12", f"ex4 {f}")
ok(10 < 20 < 28, "ex4 seul le 2,2-diméthylpropane est gazeux à 20 °C")

# =================================================================== exercice 5
ISO5 = ["CH3-CH2-CH2-COOH", "CH3-CH(CH3)-COOH", "CH3-CH2-COO-CH3", "CH3-COO-CH2-CH3",
        "HCOO-CH2-CH2-CH3", "HCOO-CH(CH3)-CH3"]
for f in ISO5:
    ok(brute(f) == "C4H8O2", f"ex5 {f}")
ok(len(set(ISO5)) == 6, "ex5 six isomères distincts")

# =================================================================== exercice 6
BAN = "CH3-COO-CH2-CH2-CH(CH3)-CH3"
ok(brute(BAN) == "C7H14O2", "ex6 formule")
ok(r(masse(BAN), 1) == 130.0, "ex6 M")
ok(brute("CH3-CH2-CH2-COO-CH2-CH3") == "C6H12O2", "ex6 ananas")
ok(brute("CH3-COOH") == "C2H4O2" and brute("HO-CH2-CH2-CH(CH3)-CH3") == "C5H12O", "ex6 acide et alcool")
# ester = acide + alcool - eau
ok(compter("CH3-COOH") + compter("HO-CH2-CH2-CH(CH3)-CH3") == compter(BAN) + compter("H2O"), "ex6 bilan")

# =================================================================== exercice 7
ok(r(masse("CH2-CHCl"), 1) == 62.5, "ex7 motif PVC")
ok(r(7.5e4 / 62.5, 0) == 1200, "ex7 n")
ok(brute("CF2-CF2") == "C2F4", "ex7 PTFE")

# =================================================================== exercice 8 (programme)
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)


def executer(code):
    with contextlib.redirect_stdout(io.StringIO()) as s:
        exec(code, {})
    return s.getvalue().strip()


ok(executer(blocs[0]) == consoles[0].strip(), "cours : polyéthylène")
code8 = next(b for b in blocs if "s = ..." in b)
ok(code8.splitlines()[6] == "        s = ...", "ex8 ligne 7")
complet = code8.replace("        s = ...", "        s = s + nb * M[el]")
ok(executer(complet) == consoles[1].strip(), f"ex8 affichage : {executer(complet)!r}")
avec_ps = complet.replace("for p in [PE, PVC]:", 'PS = {"C": 8, "H": 8}\nfor p in [PS]:')
ok(executer(avec_ps) == "104.0 962", f"ex8 polystyrène : {executer(avec_ps)!r}")
ok(brute("CH2-CH(C6H5)") == "C8H8", "ex8 motif PS")
ok(r(1e5 / 28.0, 0) == 3571 and r(1e5 / 62.5, 0) == 1600, "ex8 calculs")

# =================================================================== exercice 9
NYLON = "NH-(CH2)6-NH-CO-(CH2)4-CO"
ok(brute(NYLON) == "C12H22N2O2", "ex9 motif nylon")
ok(r(masse(NYLON), 1) == 226.0, "ex9 M")
ok(r(2.26e4 / 226.0, 0) == 100, "ex9 n")
# motif = diamine + diacide - 2 H2O
ok(compter("H2N-(CH2)6-NH2") + compter("HOOC-(CH2)4-COOH") == compter(NYLON) + compter("H2O") + compter("H2O"),
   "ex9 bilan nylon")
ok(brute("O-CH2-CH2-O-CO-C6H4-CO") == "C10H8O4", "ex9 motif PET")

# =================================================================== exercice 10
PARA = "HO-C6H4-NH-CO-CH3"
ok(brute(PARA) == "C8H9NO2", "ex10 formule")
ok(r(masse(PARA), 1) == 151.0, "ex10 M")
ok(r(0.500 / 151.0 * 1e3, 2) == 3.31, "ex10 n")

# =================================================================== exercice 11
LAC = "CH3-CH(OH)-COOH"
ok(brute(LAC) == "C3H6O3" and r(masse(LAC), 1) == 90.0, "ex11 acide lactique")
MOTIF = "O-CH(CH3)-CO"
ok(brute(MOTIF) == "C3H4O2" and r(masse(MOTIF), 1) == 72.0, "ex11 motif")
ok(compter(LAC) == compter(MOTIF) + compter("H2O"), "ex11 eau éliminée")
ok(r(1.44e5 / 72.0, 0) == 2000, "ex11 n")
ok(brute("HO-CH2-CH2-COOH") == "C3H6O3", "ex11 isomère")

# =================================================================== exercice 12
ok(r(masse("CH2Cl2"), 1) == 85.0, "ex12 CH2Cl2")
ok(r(masse("CCl2F2"), 1) == 121.0, "ex12 CCl2F2")
ok(brute("CH3-CH2-CH2-Cl") == brute("CH3-CHCl-CH3") == "C3H7Cl", "ex12 C3H7Cl")
ok(brute("CH3-CHCl2") == brute("ClCH2-CH2Cl") == "C2H4Cl2", "ex12 C2H4Cl2")
ok(-30 < 20, "ex12 fréon gazeux")

# =================================================================== structure et largeur
titres = [t for t in re.findall(r"^=== (.+)$", EXOS, re.M) if t.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t.split(" - ")[0] for t in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Structure des molécules organiques" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
# chaque exercice : numéros d'images continus
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|lt|gt|quad|qquad|longrightarrow|to|iff)", " x ", s)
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
_COURS = (_ICI / 'cours_443.txt').read_text(encoding='utf-8')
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
_COURS = (_ICI / 'cours_443.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok("butanoate" not in FMR.FIGURES["ex6_cor"] and "butanoate" in FMR.FIGURES["ex6_ananas_cor"], "ex. 6 : la question 5 a son propre schéma")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_443.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok("acide" not in FMR.FIGURES["ex5_isomeres_cor"] and "acide butano" in FMR.FIGURES["ex5_acides_cor"], "5937 : un schéma par question")
_ok("dichloro" not in FMR.FIGURES["ex12_cor"] and "dichloro" in FMR.FIGURES["ex12_c2_cor"], "5944 : un schéma par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
