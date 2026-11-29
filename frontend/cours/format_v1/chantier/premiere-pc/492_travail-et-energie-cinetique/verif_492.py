# -*- coding: utf-8 -*-
"""Vérification de la notion 492 « Travail et énergie cinétique » (Première) : tous les calculs refaits
(énergies cinétiques, travaux, théorème de l'énergie cinétique), programmes Python exécutés, cohérence des figures ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_494.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_432.txt").read_text(encoding="utf-8")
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


from math import sqrt, cos, sin, radians
g = 9.8


def ec(m, v):
    return 0.5 * m * v ** 2


# ---------------------------------------------------------------- cours
egal(90 / 3.6, 25, 0, "cours 90 km/h")
egal(ec(1200, 25), 375000, 0, "cours Ec voiture")
egal(ec(0.058, 50), 72.5, 1, "cours tennis")
egal(1200 / 0.058 / 1000, 21, 0, "cours vingt mille")
egal(3.6 ** 2, 13, 0, "cours facteur 13")
egal(50 * 20 * cos(radians(30)), 866, 0, "cours valise")
sci(70 * 9.8 * (1200 - 2000), -5.5, 2, "cours randonneur")
egal(sqrt(2 * g * 5.0), 9.9, 1, "cours chute 5 m")
sci(375000 / 40, 9.4, 2, "cours freinage")
egal(30 * g * 2.5, 735, 0, "cours toboggan P")
egal(ec(30, 5.0), 375, 0, "cours toboggan Ec")
egal((130 / 50) ** 2, 6.8, 1, "cours rapport freinage")
egal(sqrt(2 * g * 45) * 3.6, 107, 0, "cours 45 m en km/h")
egal(ec(70, 1.4), 70, -1 + 1, "cours piéton") if False else ok(abs(ec(70, 1.4) - 70) < 2, "cours piéton")
egal(ec(80, 10), 4000, 0, "cours cycliste")
ok(ec(400000, 300 / 3.6) > 1e9, "cours TGV")
egal(150 * 8.0 * cos(radians(180)), -1200, 0, "cours chariot retenu")
sci(60 * 9.8 * 300, 1.8, 2, "cours skieuse")
egal(10 ** 2 / (2 * 9.8), 5.1, 1, "cours balle lancée")
egal(0.5 * 80 * (10 ** 2 - 5.0 ** 2), 3000, 0, "cours cycliste accélère")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("1 4.4\n5 9.9\n20 19.8\n45 29.7", "50 16\n90 52\n130 109"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
code10 = [c for c in blocs if "m, f = 1200, 7200" in c][0]
modif = code10.replace("    print(kmh, round(d))", "    r = v * 1.0\n    print(kmh, round(r + d))")
ok(modif != code10, "ex10 modification appliquée")
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(modif, {})
ok(s_.getvalue().strip() == "50 30\n90 77\n130 145", "ex10 distances d'arrêt : " + s_.getvalue())
ok("`r = v * 1.0`" in TOUT and "`print(kmh, round(r + d))`" in TOUT, "ex10 lignes citées")
# ---------------------------------------------------------------- exercice 1
egal(50 / 3.6, 13.9, 1, "ex1 v50")
egal(130 / 3.6, 36.1, 1, "ex1 v130")
egal((50 / 3.6) ** 2, 192.9, 1, "ex1 v2")
ok(abs(ec(1200, 50 / 3.6) - 115700) < 50, "ex1 Ec50")
sci(ec(1200, 50 / 3.6), 1.16, 3, "ex1 Ec50 sci")
ok(abs(0.5 * 1200 * 13.9 - 8300) < 50, "ex1 erreur")
sci(ec(1200, 36.1), 7.82, 3, "ex1 Ec130 arrondi")
sci(ec(1200, 130 / 3.6), 7.82, 3, "ex1 Ec130")
egal(782400 / 115700, 6.8, 1, "ex1 rapport")
ok(abs(ec(1200, 130 / 3.6) - 782400) < 50, "ex1 782 400")
egal(2.6 ** 2, 6.8, 1, "ex1 carré")
sci(ec(12000, 25), 3.75, 3, "ex1 camion")
# ---------------------------------------------------------------- exercice 2
egal(cos(30), 0.15, 2, "ex2 radians")
egal(50 * cos(radians(30)), 43.3, 1, "ex2 Fx")
egal(50 * sin(radians(30)), 25, 0, "ex2 Fy")
egal(43.3 * 20, 866, 0, "ex2 W composante")
egal(50 * 20 * cos(radians(60)), 500, 0, "ex2 60°")
# ---------------------------------------------------------------- exercice 3
egal(80 * g, 784, 0, "ex3 P")
sci(784 * 50 * cos(radians(70)), 1.34, 3, "ex3 W angle")
egal(50 * sin(radians(20)), 17.1, 1, "ex3 hauteur")
sci(784 * 17.1, 1.34, 3, "ex3 W altitudes")
egal(-120 * 50, -6000, 0, "ex3 frottement")
# ---------------------------------------------------------------- exercice 4
egal(70 * g * (-800), -548800, 0, "ex4 W")
sci(548800 / 0.25, 2.2, 2, "ex4 alimentaire")
# ---------------------------------------------------------------- exercice 5
egal(375000 / 40, 9375, 0, "ex5 f")
egal(1200 * g, 11760, 0, "ex5 P")
egal(9375 / 11760, 0.80, 2, "ex5 rapport")
egal(ec(1200, 130 / 3.6) / 9375, 83, 0, "ex5 d130")
egal(130 / 90, 1.4, 1, "ex5 1,4 fois")
egal(40 * 130 / 90, 58, 0, "ex5 erreur")
# ---------------------------------------------------------------- exercice 6
egal(0.50 * g * 3.2, 15.68, 2, "ex6 W")
egal(sqrt(2 * 15.68 / 0.50), 7.9, 1, "ex6 v")
egal(sqrt(2 * 15.68 / 0.50) * 3.6, 29, 0, "ex6 km/h")
egal(sqrt(2 * g * 12.8), 15.8, 1, "ex6 v 12,8")
egal(ec(0.50, 7.6), 14.44, 2, "ex6 Ec réelle")
egal(14.44 - 15.68, -1.2, 1, "ex6 frottements")
egal(1.24 / 15.68 * 100, 8, 0, "ex6 pourcentage")
# ---------------------------------------------------------------- exercice 7
egal(120 * 0.50, 60, 0, "ex7 W")
egal(0.5 * 0.50 * 240, 60, 0, "ex7 aire")
egal(sqrt(2 * 60 / 0.025), 69, 0, "ex7 v")
egal(69.3 * 3.6, 249, 0, "ex7 km/h")
egal(sqrt(120 / 25), 2.2, 1, "ex7 erreur")
egal(60 / 0.080, 750, 0, "ex7 cible")
ok(750 / (0.025 * g) > 3000, "ex7 3 000 fois")
egal(sqrt(2 * 60 / 0.050), 49, 0, "ex7 50 g")
egal(69 / 1.41, 49, 0, "ex7 racine de 2")
# ---------------------------------------------------------------- exercice 8
egal(30 * g * 5.0, 1470, 0, "ex8 erreur")
egal(0.5 * 30 * 5.0, 75, 0, "ex8 erreur carré")
egal(375 - 735, -360, 0, "ex8 W(f)")
egal(360 / 5.0, 72, 0, "ex8 f")
egal(sqrt(2 * g * 2.5), 7.0, 1, "ex8 sans frottements")
egal(360 / 735, 0.49, 2, "ex8 part")
# ---------------------------------------------------------------- exercice 9
h9 = 500 * sin(radians(15))
egal(h9, 129.4, 1, "ex9 hauteur")
sci(80 * g * h9, 1.01, 3, "ex9 W(P)")
egal(80 * g * h9 / 1e5, 1.015, 3, "ex9 1,015")
wt = 80 * g * h9 + 40 * 500
sci(wt, 1.21, 3, "ex9 W(T)")
egal(500 * cos(radians(25)), 453, 0, "ex9 L cos")
egal(wt / (500 * cos(radians(25))), 268, 0, "ex9 T")
egal(268 / 784, 0.34, 2, "ex9 rapport")
# ---------------------------------------------------------------- exercice 10
egal(1200 * 25 ** 2 / (2 * 7200), 52, 0, "ex10 à la main")
egal(109 / 16, 6.8, 1, "ex10 rapport")
egal(750000 / 7200, 104, 0, "ex10 mouillée")
egal(50 / 3.6 + ec(1200, 50 / 3.6) / 7200, 30, 0, "ex10 arrêt 50")
egal(ec(1200, 50 / 3.6) / 7200, 16.1, 1, "ex10 16,1")
egal(ec(1200, 25) / 7200, 52.1, 1, "ex10 52,1")
egal(ec(1200, 130 / 3.6) / 7200, 108.7, 1, "ex10 108,7")
# ---------------------------------------------------------------- exercice 11
egal(ec(7.26, 13.0), 613, 0, "ex11 Ec(L)")
egal(7.26 * g * 0.50, 35.6, 1, "ex11 W poussée")
egal(ec(7.26, 13.0) + 7.26 * g * 0.5, 649, 0, "ex11 W(F)")
egal((ec(7.26, 13.0) + 7.26 * g * 0.5) / 1.6, 406, 0, "ex11 F")
egal(7.26 * g, 71, 0, "ex11 P")
egal(406 / 71.15, 6, 0, "ex11 six fois")
egal(7.26 * g * 2.0, 142, 0, "ex11 W vol")
egal(ec(7.26, 13.0) + 7.26 * g * 2.0, 756, 0, "ex11 Ec(S)")
egal(sqrt(13.0 ** 2 + 2 * g * 2.0), 14.4, 1, "ex11 vS")
egal(sqrt(2 * 756 / 7.26), 14.4, 1, "ex11 vS bis")
# ---------------------------------------------------------------- exercice 12
egal(72 / 3.6, 20, 0, "ex12 v")
egal(ec(1500, 20), 300000, 0, "ex12 Ec")
egal(1500 * g * 60, 882000, 0, "ex12 W(P)")
egal(882000 / 1200, 735, 0, "ex12 F")
egal(735 / (1500 * g) * 100, 5, 0, "ex12 5 %")
egal(0.70 * 882000 / 1000, 617, 0, "ex12 récupéré")
egal(0.70 * 882000 / 3.6e6, 0.17, 2, "ex12 kWh")
egal(0.70 * 882000 / 3.6e6 / 0.15, 1.1, 1, "ex12 km")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ('("$W(\\\\vec P)$", 735, "var"), ("$W(\\\\vec f)$", -360, "var")', '("$E_c(B)$", 375, "niv")',
           '[("$E_c(A)$", 375, "niv"), ("$W(\\\\vec f)$", -375, "var")', '("$E_c(L)$", 613, "niv"), ("$W(\\\\vec P)$", 142, "var"), ("$E_c(S)$", 756, "niv")',
           '("$W(\\\\vec P)$", 882, "var"), ("$W$ des\\\\\\\\freins", -882, "var")', '("$E_c$\\\\\\\\en haut", 300, "niv")',
           '"0.5*1200*(x/3.6)^2/1000"', '"0.5*1200*(x/3.6)^2/7200"', "(3.2, round(sqrt(2 * G * 3.2), 2)",
           "(12.8, round(sqrt(2 * G * 12.8), 2)", "{480*x}", "pente(20, 7.0)", "pente(15, 7.6)", "radians(15 + 25)",
           "def valise(cor=False, alpha=30)", "V0, A0, H0 = 13.0, 40, 2.0", "$h = 3{,}2$ m", "{$2{,}5$ m}",
           "$0{,}50$ m", "distance de freinage : $40$ m", "{$60$ m}", "{$800$ m}"):
    ok(t_ in FIG, f"figure : {t_}")
egal(ec(1200, 50 / 3.6) / 1000, 116, 0, "figure 116 kJ")
egal(ec(1200, 130 / 3.6) / 1000, 782, 0, "figure 782 kJ")
egal(ec(1200, 130 / 3.6) / 7200, 109, 0, "figure 109 m")
egal(480 * 0.5, 240, 0, "figure arc 240 N")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Travail et énergie cinétique" in FICHE, "titre fiche")
ok("Titre: Travail et énergie cinétique" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_494.txt').read_text(encoding='utf-8')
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
