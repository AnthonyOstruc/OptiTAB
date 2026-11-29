# -*- coding: utf-8 -*-
"""Vérification de la notion 498 « Mesures et incertitudes » (Première) : statistiques recalculées sur les séries
des figures, incertitudes composées, écarts normalisés, programmes Python exécutés et modifiés ; structure des
corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_500.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_438.txt").read_text(encoding="utf-8")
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



import importlib.util
from math import sqrt, pi
import statistics as st_

spec_ = importlib.util.spec_from_file_location("fig498", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def S_(v):
    m_ = st_.mean(v)
    s2 = st_.stdev(v)
    return m_, s2, s2 / sqrt(len(v))


def un_chiffre(u_):
    """Arrondi usuel à un chiffre significatif."""
    from math import floor, log10
    e_ = floor(log10(u_))
    return float(f"{round(u_ / 10 ** e_ + 1e-9) * 10 ** e_:.10g}")


# ---------------------------------------------------------------- cours : série du pendule, thermomètre, fiole, écritures
m_, s2, u_ = S_(FM.T_COURS)
egal(m_, 1.435, 3, "cours moyenne")
egal(s2, 0.016, 3, "cours σ")
egal(s2, 0.0158, 4, "cours σ précis")
egal(u_, 0.005, 3, "cours u")
ok(FM.T_COURS == [1.42, 1.45, 1.41, 1.44, 1.43, 1.46, 1.42, 1.44, 1.43, 1.45], "cours série = figure")
ok("$1{,}42$ ; $1{,}45$ ; $1{,}41$ ; $1{,}44$ ; $1{,}43$ ; $1{,}46$ ; $1{,}42$ ; $1{,}44$ ; $1{,}43$ ; $1{,}45$" in COURS, "cours série écrite")
egal(1 / sqrt(12), 0.29, 2, "1/√12")
ok(un_chiffre(1 / sqrt(12)) == 0.3, "thermomètre 0,3")
egal(0.1 / sqrt(3), 0.06, 2, "fiole 0,06")
ok(un_chiffre(0.0237) == 0.02 and round(12.3476, 2) == 12.35, "écriture m")
egal(0.02 / 0.02, 1.0, 1, "cours z1")
egal(0.11 / 0.03, 3.7, 1, "cours z2")
egal(sqrt(2) / sqrt(12), 0.41, 2, "règle u(L)")
egal(0.41 / 83, 0.005, 3, "relative règle")
# ---------------------------------------------------------------- ex1 cibles
ok(FM.CIBLES["A"][:2] == (0.0, 0.0) and FM.CIBLES["C"][:2] == (0.0, 0.0), "A et C centrées")
ok(FM.CIBLES["B"][2] < 0.2 and FM.CIBLES["A"][2] < 0.2, "A et B serrées")
ok(FM.CIBLES["C"][2] > 0.4 and FM.CIBLES["D"][2] > 0.4, "C et D étalées")
ok(FM.CIBLES["B"][:2] != (0.0, 0.0) and FM.CIBLES["D"][:2] != (0.0, 0.0), "B et D décalées")
# ---------------------------------------------------------------- ex2
m_, s2, u_ = S_(FM.T_PEND)
egal(sum(FM.T_PEND), 12.03, 2, "ex2 somme")
egal(m_, 2.005, 3, "ex2 moyenne")
egal(s2, 0.019, 3, "ex2 σ")
egal(s2, 0.0187, 4, "ex2 σ précis")
egal(0.0187 / sqrt(6), 0.0076, 4, "ex2 u")
ok(un_chiffre(u_) == 0.008, "ex2 u arrondi")
egal(m_ - 0.019, 1.986, 3, "ex2 bas")
egal(m_ + 0.019, 2.024, 3, "ex2 haut")
# ---------------------------------------------------------------- ex3
egal(0.05 / sqrt(12), 0.01, 2, "ex3 burette")
egal((1 / sqrt(12)) / (0.05 / sqrt(12)), 20, 0, "ex3 rapport")
# ---------------------------------------------------------------- ex4
cpt = [FM.CHUTE.count(v) for v in range(448, 456)]
ok(cpt == [1, 2, 3, 5, 5, 2, 1, 1], f"ex4 effectifs {cpt}")
ok(sum(FM.CHUTE) == 9026 and len(FM.CHUTE) == 20, "ex4 somme")
m_, s2, u_ = S_(FM.CHUTE)
egal(m_, 451.3, 1, "ex4 moyenne")
egal(s2, 1.7, 1, "ex4 σ")
egal(1.7 / sqrt(20), 0.38, 2, "ex4 u")
ok(un_chiffre(u_) == 0.4, "ex4 u arrondi")
egal(1000 * sqrt(2 * 1.000 / 9.81), 451.5, 1, "ex4 théorie")
egal(abs(451.3 - 451.5) / 0.4, 0.5, 1, "ex4 z")
egal(abs(m_ - 451.5) / u_, 0.5, 1, "ex4 z non arrondi")
egal(sqrt(20), 4.5, 1, "ex4 racine de 20")
# ---------------------------------------------------------------- ex5
zs = [abs(x - FM.REF5) / u for _, x, u in FM.GROUPES5]
for z_, att in zip(zs, (1.00, 3.67, 0.40, 2.25)):
    egal(z_, att, 2, "ex5 z")
ok([z_ <= 2 for z_ in zs] == [True, False, True, False], "ex5 compatibles 1 et 3")
ok(min(FM.GROUPES5, key=lambda g_: g_[2])[0] == "1", "ex5 plus précis")
# ---------------------------------------------------------------- ex6
m1, s1, u1 = S_(FM.MANUEL)
m2, s2b, u2 = S_(FM.CELLULE)
egal(m1, 0.465, 3, "ex6 m chrono")
egal(s1, 0.052, 3, "ex6 σ chrono")
egal(m2, 0.4516, 4, "ex6 m cellules")
egal(s2b, 0.00052, 5, "ex6 σ cellules")
egal(0.052 / sqrt(10), 0.016, 3, "ex6 u1")
egal(0.00052 / sqrt(10), 0.00016, 5, "ex6 u2")
ok(un_chiffre(u1) == 0.02 and un_chiffre(u2) == 0.0002, "ex6 arrondis")
egal(m1, 0.47, 2, "ex6 arrondi 0,47")
egal(abs(m1 - 0.4515) / u1, 0.8, 1, "ex6 z1")
egal(abs(m2 - 0.4515) / u2, 0.6, 1, "ex6 z2")
ok(95 < s1 / s2b < 105, "ex6 cent fois")
ok(min(FM.MANUEL) == 0.38 and max(FM.MANUEL) == 0.55, "ex6 étendue")
ok(set(FM.CELLULE) == {0.451, 0.452}, "ex6 cellules 0,451 ou 0,452")
# ---------------------------------------------------------------- ex7
ok((FM.X1, FM.X2) == (12, 95), "ex7 lectures")
egal(sqrt(0.29 ** 2 + 0.29 ** 2), 0.41, 2, "ex7 u(L)")
egal(0.41 / 830, 0.0005, 4, "ex7 ruban")
# ---------------------------------------------------------------- ex8
egal(1.17 / 58.5, 0.0200, 4, "ex8 n")
egal(0.0200 / 0.1000, 0.200, 3, "ex8 C")
egal(0.01 / 1.17, 0.0085, 4, "ex8 rel m")
egal(0.08 / 100.0, 0.0008, 4, "ex8 rel V")
egal(sqrt(0.0085 ** 2 + 0.0008 ** 2), 0.0085, 4, "ex8 rel C")
egal(0.0085 * 0.200, 0.0017, 4, "ex8 u(C)")
# ---------------------------------------------------------------- ex9
ok((FM.L9, FM.UL9, FM.T10, FM.UT10) == (0.995, 0.003, 20.05, 0.10), "ex9 données figure")
T_ = FM.T10 / 10
g_ = 4 * pi ** 2 * FM.L9 / T_ ** 2
egal(g_, 9.77, 2, "ex9 g")
egal(0.3 / 99.5, 0.0030, 4, "ex9 rel L")
egal(2 * 0.010 / 2.005, 0.0100, 4, "ex9 rel T")
egal(sqrt(0.0030 ** 2 + 0.0100 ** 2), 0.0104, 4, "ex9 rel g")
egal(0.0104 * 9.77, 0.10, 2, "ex9 u(g)")
r9 = sqrt((FM.UL9 / FM.L9) ** 2 + (2 * FM.UT10 / 10 / T_) ** 2)
egal(abs(g_ - 9.81) / (g_ * r9), 0.4, 1, "ex9 z")
egal(4 * pi ** 2 * 99.5 / T_ ** 2, 977, 0, "ex9 erreur cm")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
ok(len(blocs) == 2, "deux programmes")
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")


def lance(code):
    with contextlib.redirect_stdout(io.StringIO()) as s_:
        exec(code, {})
    return s_.getvalue().strip()


p_cours = [b_ for b_ in blocs if "T = [" in b_][0]
p10 = [b_ for b_ in blocs if "stdev" in b_][0]
ok(lance(p_cours) == "1.435 0.016 0.005", "programme du cours")
ok("```console\n1.435 0.016 0.005\n```" in COURS, "console cours")
ok(lance(p10) == "9.81 0.031 0.011", "ex10 sortie")
ok("```console\n9.81 0.031 0.011\n```" in EXOS, "console ex10")
ok(lance(p10.replace("9.84, 9.77]", "9.84, 9.77, 10.20]")) == "9.85 0.133 0.044", "ex10 valeur aberrante")
ok(lance(p10 + "z = abs(m - 9.81) / u\nprint(round(z, 1))\n").splitlines()[-1] == "0.0", "ex10 z")
ok(sorted(FM.G10) == sorted([9.78, 9.83, 9.80, 9.86, 9.79, 9.81, 9.84, 9.77]), "ex10 figure = programme")
egal(0.133 / 0.031, 4.3, 1, "ex10 plus de quatre fois")
# ---------------------------------------------------------------- ex11
ok(abs(sum(FM.VE) - 150.2) < 1e-9 and len(FM.VE) == 12, "ex11 somme")
m_, s2, u_ = S_(FM.VE)
egal(m_, 12.517, 3, "ex11 moyenne")
egal(s2, 0.14, 2, "ex11 σ")
egal(0.14 / sqrt(12), 0.04, 2, "ex11 u")
C11 = 0.100 * 12.517 / 10.0
egal(C11, 0.1252, 4, "ex11 C")
egal(0.100 * 10.0 / 12.517, 0.0799, 4, "ex11 inversion")
egal(sqrt(0.0032 ** 2 + 0.0020 ** 2 + 0.0100 ** 2), 0.0107, 4, "ex11 rel")
egal(0.0107 * 0.1252, 0.0013, 4, "ex11 u(C)")
egal(abs(0.12517 - 0.125) / 0.00134, 0.1, 1, "ex11 z")
egal(0.0100 / 0.0032, 3, 0, "ex11 trois fois")
# ---------------------------------------------------------------- ex12
ok((FM.D12, FM.UD12, FM.DT12, FM.UDT12) == (1.020, 0.005, 2.98, 0.02), "ex12 données figure")
c12 = 1.020 / 2.98e-3
egal(c12, 342.3, 1, "ex12 c")
egal(0.005 / 1.020, 0.0049, 4, "ex12 rel d")
egal(0.02 / 2.98, 0.0067, 4, "ex12 rel Δt")
egal(sqrt(0.0049 ** 2 + 0.0067 ** 2), 0.0083, 4, "ex12 rel c")
egal(0.0083 * 342.3, 2.8, 1, "ex12 u(c)")
egal(abs(c12 - 343) / (c12 * sqrt((0.005 / 1.020) ** 2 + (0.02 / 2.98) ** 2)), 0.25, 2, "ex12 z")
egal(1.020 / 2.98, 0.342, 3, "ex12 erreur ms")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Mesures et incertitudes" in FICHE, "titre fiche")
ok("Titre: Mesures et incertitudes" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_500.txt').read_text(encoding='utf-8')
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

_ok("œil" not in FMR.FIGURES["en3_eprouvette"] and "ménisque" not in FMR.FIGURES["en3_eprouvette"], "ex. 3 : l’énoncé ne donne plus la réponse de la question 1")

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
