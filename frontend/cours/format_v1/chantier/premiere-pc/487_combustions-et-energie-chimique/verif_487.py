# -*- coding: utf-8 -*-
"""Vérification de la notion 487 « Combustions et énergie chimique » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_489.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_427.txt").read_text(encoding="utf-8")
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




# ---------------------------------------------------------------- équations écrites dans le chapitre
equations = []
for t_ in (COURS, FICHE, EXOS):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if " -> " in eq or " = " in eq:
            equations.append(eq)
    sans = re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S)
    prec = ""
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        eq = " ".join(x.strip() for x in re.findall(r"\\ce\{([^{}]*)\}", m.group(1)))
        if eq.startswith("-> ") or eq.startswith("= "):
            eq = prec + " " + eq
        prec = eq
        if (" -> " in eq or " = " in eq) and not eq.startswith(("->", "=")):
            equations.append(eq)
faux = sorted({e for e in equations if not bilan(e)})
ok(not faux, "équations non équilibrées :\n" + "\n".join(faux))
print(len(equations), "équations contrôlées")
for att in ("CH4 + 2 O2 -> CO2 + 2 H2O", "2 C8H18 + 25 O2 -> 16 CO2 + 18 H2O", "C2H6O + 3 O2 -> 2 CO2 + 3 H2O",
            "2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O", "C3H8 + 5 O2 -> 3 CO2 + 4 H2O", "C5H12 + 8 O2 -> 5 CO2 + 6 H2O",
            "2 H2 + O2 -> 2 H2O", "2 CH4 + 3 O2 -> 2 CO + 4 H2O", "CH4 + O2 -> C + 2 H2O", "2 CO + O2 -> 2 CO2"):
    ok(att in equations, f"équation absente : {att}")
# règle des alcanes
for n in range(1, 9):
    g = membre(f"2 C{n}H{2 * n + 2} + {3 * n + 1} O2")
    ok(g == membre(f"{2 * n} CO2 + {2 * n + 2} H2O"), f"règle des alcanes n={n}")
egal((3 * 3 + 1) / 2, 5, 0, "règle propane")
egal((3 * 5 + 1) / 2, 8, 0, "règle pentane")

# ---------------------------------------------------------------- masses molaires et pouvoirs calorifiques
MA = {"C": 12.0, "H": 1.0, "O": 16.0}
M = lambda f: sum(MA[a] * n for a, n in espece(f)[0].items())
for f, v in (("CH4", 16.0), ("C3H8", 44.0), ("C4H10", 58.0), ("C2H6O", 46.0), ("H2", 2.0), ("CO2", 44.0), ("H2O", 18.0)):
    egal(M(f), v, 1, f"M({f})")
egal(abs(-5070) / 114, 44.5, 1, "PC octane")
ok(abs(M("C8H18") - 114) < 0.5, "M octane")
egal(802 / 16.0, 50.1, 1, "PC méthane")
egal(50.1 / 3.6, 13.9, 1, "kWh du kg de méthane")
egal(2043 / 44.0, 46.4, 1, "PC propane")
egal(1235 / 46.0, 26.8, 1, "PC éthanol")
egal(2657 / 58.0, 45.8, 1, "PC butane")
ok(abs(241 / 2.0 - 120) < 1, "PC dihydrogène")
for nom, v in (("méthane", 50), ("propane", 46), ("butane", 46), ("essence", 44), ("éthanol", 27)):
    ok(f'("{nom}", {v})' in (ICI / "figures" / "figures.py").read_text(encoding="utf-8"), f"barre {nom}")

# ---------------------------------------------------------------- énergies de liaison
D = {"H-H": 436, "C-H": 415, "C-C": 348, "C-O": 356, "O-H": 463, "O=O": 498, "C=O": 804}
egal(4 * D["C-H"] + 2 * D["O=O"], 2656, 0, "méthane rompues")
egal(2 * D["C=O"] + 4 * D["O-H"], 3460, 0, "méthane formées")
egal(2656 - 3460, -804, 0, "méthane Er")
egal(2 / 802 * 100, 0.2, 1, "ex5 écart")
egal(2 * D["H-H"] + D["O=O"], 1370, 0, "H2 rompues")
egal(4 * D["O-H"], 1852, 0, "H2 formées")
egal((1370 - 1852) / 2, -241, 0, "H2 Er")
er = 5 * D["C-H"] + D["C-C"] + D["C-O"] + D["O-H"]
egal(er, 3242, 0, "éthanol liaisons")
egal(er + 3 * D["O=O"], 4736, 0, "éthanol rompues")
egal(4 * D["C=O"] + 6 * D["O-H"], 5994, 0, "éthanol formées")
egal((1258 - 1235) / 1235, 0.019, 3, "ex10 écart")
egal(1000 / 2.0 * 24.0 / 1000, 12, 0, "volume de 1 kg de H2 (m3)")
egal(120 / 50, 2.4, 1, "rapport H2/méthane")
for code_att in ("2656 3460\n-804", "4736 5994 -1258"):
    trouve = False
    for code in re.findall(r"```python\n(.*?)```", TOUT, re.S):
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == code_att
    ok(trouve, f"programme : {code_att!r}")
    ok("```console\n" + code_att + "\n```" in TOUT, f"console {code_att!r}")
for code in re.findall(r"```python\n(.*?)```", TOUT, re.S):
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")

# ---------------------------------------------------------------- cours : canette
egal(200 * 4.18 * 20.0, 16720, 0, "cours Q")
egal(16.7 / 1.20, 13.9, 1, "cours PC mesuré")
egal(44.0 / 0.802, 55, 0, "cours CO2 par MJ méthane")
egal(352 / 5.070, 69, 0, "cours CO2 par MJ octane")
egal(8 * 44.0, 352, 0, "cours 352 g")
# ---------------------------------------------------------------- exercice 3
egal(13 * 46.4, 603, 0, "ex3 Q")
egal(603 / 3.6, 168, 0, "ex3 kWh")
egal(603 / 17, 35.5, 1, "ex3 bois")
# ---------------------------------------------------------------- exercice 4
n = 10.0 / 46.0
egal(n, 0.217, 3, "ex4 n")
egal(3 * n, 0.652, 3, "ex4 n(O2)")
egal(3 * n * 24.0, 15.7, 1, "ex4 V(O2)")
egal(3 * n * 24.0 / 0.21, 74.5, 1, "ex4 V(air)")
egal(2 * n * 44.0, 19.1, 1, "ex4 m(CO2)")
egal(3 * n * 18.0, 11.7, 1, "ex4 m(H2O)")
egal(3 * n * 32.0, 20.9, 1, "ex4 m(O2)")
egal(10.0 + 3 * n * 32.0, 30.9, 1, "ex4 réactifs")
egal(n * 1235, 268, 0, "ex4 Q")
egal(10.0 * 26.8, 268, 0, "ex4 Q par PC")
# ---------------------------------------------------------------- exercice 7
egal(250 * 4.18 * 19.0, 19855, 0, "ex7 Q")
egal(148.62 - 147.21, 1.41, 2, "ex7 Δm")
egal(19.9 / 1.41, 14.1, 1, "ex7 PC")
egal((26.8 - 14.1) / 26.8, 0.47, 2, "ex7 écart")
egal(1.41 * 26.8, 37.8, 1, "ex7 libérée")
egal(37.8 - 19.9, 17.9, 1, "ex7 perdue")
# ---------------------------------------------------------------- exercice 8
egal(44.0 / 0.802, 54.9, 1, "ex8 méthane g/MJ")
egal(132 / 2.043, 64.6, 1, "ex8 propane g/MJ")
egal(15000 * 3.6, 54000, 0, "ex8 MJ")
egal(54000 * 54.9 / 1e6, 2.96, 2, "ex8 t méthane")
egal(54000 * 64.6 / 1e6, 3.49, 2, "ex8 t propane")
egal(54000 / 50.1, 1078, 0, "ex8 kg méthane")
egal(54000 / 46.4, 1164, 0, "ex8 kg propane")
egal((3.49 - 2.96) / 3.49 * 100, 15, 0, "ex8 15 %")
# ---------------------------------------------------------------- exercice 9
egal(802 - 283, 519, 0, "ex9 énergie")
egal(283 / 802, 0.35, 2, "ex9 part perdue")
# ---------------------------------------------------------------- exercice 11
ne, no = 790 / 46.0, 700 / 114
egal(ne, 17.2, 1, "ex11 n éthanol")
egal(no, 6.14, 2, "ex11 n octane")
egal(ne * 1235 / 1000, 21.2, 1, "ex11 MJ/L éthanol")
egal(no * 5070 / 1000, 31.1, 1, "ex11 MJ/L octane")
egal(31.1 / 21.2, 1.47, 2, "ex11 volume équivalent")
egal(2 * ne * 44.0, 1511, 0, "ex11 CO2/L éthanol")
egal(8 * no * 44.0, 2161, 0, "ex11 CO2/L octane")
egal(1511 / 21.2, 71.3, 1, "ex11 g/MJ éthanol")
egal(2161 / 31.13, 69.4, 1, "ex11 g/MJ octane")
egal(2 * ne * 44.0 / (ne * 1.235), 71.3, 1, "ex11 g/MJ éthanol exact")
egal(8 * no * 44.0 / (no * 5.070), 69.4, 1, "ex11 g/MJ octane exact")
# ---------------------------------------------------------------- exercice 12
egal(1000 * 4.18 * 85.0, 355300, 0, "ex12 Q")
nb = 17.0 / 58.0
egal(nb, 0.293, 3, "ex12 n")
egal(nb * 2657, 779, 0, "ex12 libérée")
egal(355 / 779, 0.46, 2, "ex12 rendement")
egal(779 - 355, 424, 0, "ex12 perdue")
egal(230 / 17.0, 13.5, 1, "ex12 litres")
egal(4 * nb * 44.0, 51.6, 1, "ex12 CO2 par litre")
egal(230 / 58.0, 3.97, 2, "ex12 n cartouche")
egal(4 * 230 / 58.0 * 44.0, 698, 0, "ex12 CO2 cartouche")
# ---------------------------------------------------------------- cohérence avec les figures
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ("diagramme(2656, 3460", "diagramme(1370, 1852", "diagramme(4736, 5994", "bandes(37.8, 19.9", "bandes(779, 355",
           '("méthane", 54.9', '("propane", 64.6', '("éthanol", 21.2', '("essence", 31.1', '("éthanol", 71.3',
           '("essence", 69.4', 'canette("250")'):
    ok(t_ in FIG, f"figure : {t_}")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Combustions et énergie chimique" in FICHE, "titre fiche")
ok("Titre: Combustions et énergie chimique" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_489.txt').read_text(encoding='utf-8')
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
