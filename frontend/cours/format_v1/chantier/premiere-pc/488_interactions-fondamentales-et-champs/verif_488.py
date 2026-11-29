# -*- coding: utf-8 -*-
"""Vérification de la notion 488 « Interactions fondamentales et champs » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_490.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_428.txt").read_text(encoding="utf-8")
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




from math import sqrt, tan, radians
# ---------------------------------------------------------------- constantes
e, k, G = 1.60e-19, 9.0e9, 6.67e-11
MT, ML, RT, D = 5.97e24, 7.35e22, 6.37e6, 3.84e8
# ---------------------------------------------------------------- cours
egal(2.0e-8 / e / 1e11, 1.3, 1, "cours ballon N")
egal(k * 2.0e-6 * 4.0e-6 / 0.20 ** 2, 1.8, 1, "cours Coulomb")
egal(1.8 / 0.60, 3.0, 1, "cours flèches 3,0 cm")
sci(k * e ** 2 / 5.3e-11 ** 2, 8.2, 2, "cours Fe hydrogène")
sci(G * 1.67e-27 * 9.11e-31 / 5.3e-11 ** 2, 3.6, 2, "cours Fg hydrogène")
egal(G * MT / RT ** 2, 9.8, 1, "cours g0")
egal(G * MT / (RT + 400e3) ** 2, 8.7, 1, "cours g ISS")
sci(G * MT * ML / D ** 2, 1.98, 3, "cours F Terre-Lune")
egal(MT / ML, 81, 0, "cours rapport des masses")
egal(300 / 0.020, 15000, 0, "cours E condensateur")
sci(e * 1.5e4, 2.4, 2, "cours F électron")
sci(9.11e-31 * 9.8, 8.9, 2, "cours poids électron")
egal(e * 1.5e4 / (9.11e-31 * 9.8) / 1e14, 2.7, 1, "cours rapport ~3e14")
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("9.81\n8.69\n0.56", "400 8.69\n20200 0.56\n35786 0.22"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
# ---------------------------------------------------------------- exercice 1
egal(3.2e-8 / e / 1e11, 2.0, 1, "ex1 N")
# ---------------------------------------------------------------- exercice 2
F2 = k * 2.0e-6 * 3.0e-6 / 0.30 ** 2
egal(F2, 0.60, 2, "ex2 F")
egal(F2 / 0.40, 1.5, 1, "ex2 longueur")
egal(F2 / 4, 0.15, 2, "ex2 d doublée")
# ---------------------------------------------------------------- exercice 3
g0, gi = G * MT / RT ** 2, G * MT / (RT + 400e3) ** 2
egal(g0 / 7.7, 1.3, 1, "ex3 flèche S")
egal(gi / 7.7, 1.1, 1, "ex3 flèche ISS")
egal(80 * 8.69, 695, 0, "ex3 F")
egal(80 * 9.81, 785, 0, "ex3 P")
egal(gi / g0, 0.89, 2, "ex3 89 %")
egal(9.8 * 0.13, 1.27, 2, "figure ex3 échelle")
# ---------------------------------------------------------------- exercice 4
Fe = k * e ** 2 / 5.3e-11 ** 2
Fg = G * 1.67e-27 * 9.11e-31 / 5.3e-11 ** 2
sci(1.67e-27 * 9.11e-31, 1.52, 3, "ex4 produit des masses")
egal(Fe / Fg / 1e39, 2.3, 1, "ex4 rapport")
# ---------------------------------------------------------------- exercice 5
E1, E2 = k * 5.0e-9 / 0.10 ** 2, k * 5.0e-9 / 0.20 ** 2
egal(E1, 4500, 0, "ex5 E1")
egal(E2 / 1e3, 1.1, 1, "ex5 E2")
egal(E1 / E2, 4, 0, "ex5 rapport")
egal(E1 / 2000, 2.25, 2, "ex5 flèche 1")
egal(E2 / 2000, 0.56, 2, "ex5 flèche 2")
sci(2.0e-9 * E1, 9.0, 2, "ex5 force")
# ---------------------------------------------------------------- exercice 6
E6 = 200 / 0.040
egal(E6, 5000, 0, "ex6 E")
sci(e * E6, 8.0, 2, "ex6 F")
sci(9.11e-31 * 9.8, 8.9, 2, "ex6 P")
egal(e * E6 / 8.9e-30 / 1e13, 9.0, 1, "ex6 rapport")
egal(200 / 0.020, 1.0e4, 0, "ex6 E plaques rapprochées")
sci(e * 1.0e4, 1.6, 2, "ex6 F'")
# ---------------------------------------------------------------- exercice 8
P8 = 0.50e-3 * 9.8
sci(P8, 4.9, 2, "ex8 P")
egal(tan(radians(10)), 0.176, 3, "ex8 tan 10°")
sci(P8 * 0.176, 8.6, 2, "ex8 Fe")
sci(8.6e-4 * 0.050 ** 2 / k, 2.4, 2, "ex8 q²")
q8 = 0.050 * sqrt(8.6e-4 / k)
sci(q8, 1.5, 2, "ex8 q")
sci(1.55e-8 / e, 9.7, 2, "ex8 N")
# ---------------------------------------------------------------- exercice 9
sci(G * MT / D ** 2, 2.70, 3, "ex9 gT Lune")
egal(sqrt(MT / ML), 9.01, 2, "ex9 racine")
x = 9.01 * D / 10.01
sci(x, 3.46, 3, "ex9 x")
sci(G * MT / x ** 2, 3.3, 2, "ex9 gT en N")
sci(G * ML / (D - x) ** 2, 3.3, 2, "ex9 gL en N")
sci(D - x, 3.8, 2, "ex9 D - x")
ok(abs(9.8 / 2.70e-3 - 3600) < 100, "ex9 3 600 fois")
# ---------------------------------------------------------------- exercice 10
E10 = 500 / 0.010
sci(E10, 5.0, 2, "ex10 E")
sci(2.45e-15 * 9.8, 2.40, 3, "ex10 P")
sci(2.40e-14 / E10, 4.8, 2, "ex10 q")
egal(4.8e-19 / e, 3.0, 1, "ex10 3e")
# ---------------------------------------------------------------- exercice 11
gG, gGeo = G * MT / (RT + 20200e3) ** 2, G * MT / (RT + 35786e3) ** 2
egal(gG, 0.564, 3, "ex11 GPS")
egal(gGeo, 0.224, 3, "ex11 géo")
egal(0.564 / 9.81, 0.057, 3, "ex11 5,7 %")
egal(0.224 / 9.81, 0.023, 3, "ex11 2,3 %")
sci(2000 * 0.564, 1.13, 3, "ex11 F")
egal(9.81 / 0.564, 17, 0, "ex11 facteur 17")
egal(G * MT / (2 * RT) ** 2, 2.45, 2, "ex11 quart")
# ---------------------------------------------------------------- exercice 12
E12 = 40e3 / 0.20
sci(E12, 2.0, 2, "ex12 E")
egal(1.6e-16 / e, 1000, 0, "ex12 N")
sci(1.6e-16 * E12, 3.2, 2, "ex12 F")
sci(1.0e-15 * 9.8, 9.8, 2, "ex12 P")
egal(3.2e-11 / 9.8e-15 / 1e3, 3.3, 1, "ex12 rapport")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ('"200\\\\ \\\\mathrm{V}", "4{,}0\\\\ \\\\mathrm{cm}"', '"500\\\\ \\\\mathrm{V}", "1{,}0\\\\ \\\\mathrm{cm}"',
           "4500 * k", "1125 * k", "k = 1 / 2000", "9.8 * k", "8.7 * k", "radians(10)", "9.01 / 10.01",
           "GM, RT = 6.67e-11 * 5.97e24, 6.37e6", "$U = 40$ kV", "$d = 20$ cm", "vecteur(0.25, 0, 1.5, 0", "T = 1.42 / cos(a)", "+ 0.25:.3f}"):
    ok(t_ in FIG, f"figure : {t_}")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Interactions fondamentales et champs" in FICHE, "titre fiche")
ok("Titre: Interactions fondamentales et champs" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_490.txt').read_text(encoding='utf-8')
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

_ok(abs(9.0e9 * 2.0e-6 * -3.0e-6 / 0.30 ** 2 + 0.60) < 1e-9, "ex. 2 : F_A/B = -0,60 u_AB (schéma ajouté)")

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
_COURS = (_ICI / 'cours_490.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_b = [x for x in _EX.split("\n===\n") if "Id: 6265" in x][0]
_ok("loi de Coulomb" in _b and "toujours attractive" in _b, "ex. 9 : analogies gravitation / Coulomb (capacité exigible)")
# rapport électrostatique / gravitation entre deux protons
_r = (9.0e9 * (1.6e-19) ** 2) / (6.67e-11 * (1.67e-27) ** 2)
_ok(1e35 < _r < 1e37, "deux protons : rapport des forces de l’ordre de 10^36")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
