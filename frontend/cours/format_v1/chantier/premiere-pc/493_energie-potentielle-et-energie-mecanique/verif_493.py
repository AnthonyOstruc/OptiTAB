# -*- coding: utf-8 -*-
"""Vérification de la notion 493 « Énergie potentielle et énergie mécanique » (Première) : tous les calculs
refaits (énergies potentielle, cinétique et mécanique, bilans avec frottements), programmes Python exécutés (versions
modifiées comprises), cohérence des figures ; structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_495.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_433.txt").read_text(encoding="utf-8")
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


from math import sqrt, cos, radians
g = 9.8


def ec(m, v):
    return 0.5 * m * v ** 2


def proche(x, att, tol, m):
    ok(abs(x - att) <= tol, f"{m} : {x} ≠ {att}")


# ---------------------------------------------------------------- cours
egal(2.0 * g * 6.0, 118, 0, "cours pot")
egal(2.0 * g * 3.0, 59, 0, "cours pot 3 m")
sci(70 * g * 2000, 1.4, 2, "cours sommet mer")
sci(70 * g * 800, 5.5, 2, "cours sommet refuge")
egal(100 * 0.5, 50, 0, "cours pente 30°")
egal(0.50 * g * 10, 49, 0, "cours bille Em")
egal(sqrt(2 * 49 / 0.50), 14, 0, "cours bille v")
egal(1.5 + 8.0 ** 2 / (2 * g), 4.8, 1, "cours balle lancée")
egal(sqrt(10 ** 2 + 2 * g * 30), 26, 0, "cours falaise")
egal(sqrt(2 * g * 5.0), 9.9, 1, "cours bosse")
egal(sqrt(5.0 ** 2 + 2 * g * 18), 19, 0, "cours wagon")
egal(1 - cos(radians(30)), 0.13, 2, "cours pendule h")
egal(sqrt(2 * g * (1 - cos(radians(30)))), 1.6, 1, "cours pendule v")
egal(60 * g * 40, 23520, 0, "cours skieuse A")
egal(ec(60, 20), 12000, 0, "cours skieuse B")
proche(12000 - 23520, -11500, 50, "cours skieuse ΔEm")
egal(11520 / 300, 38, 0, "cours skieuse f")
egal(0.050 * g * 1.00, 0.49, 2, "cours rebond 1")
egal(0.050 * g * 0.64, 0.31, 2, "cours rebond 2")
egal(1 - 0.64, 0.36, 2, "cours rebond 36 %")
sci(1000 * g * 100, 9.8, 2, "cours m3 d'eau")
egal(50 * 9.8e5 / 1e6, 49, 0, "cours centrale MW")
sci(800 * g * 30, 2.4, 2, "cours ascenseur")
egal(sqrt(2 * g * 20), 19.8, 1, "cours sans frottements")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("19.6 13.5", "0.98\n0.976\n0.956\n0.876"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
cours_prog = [c for c in blocs if "k = 0.10, 9.8, 0.002" in c][0]
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(cours_prog.replace("m, g, k = 0.10, 9.8, 0.002", "m, g, k = 0.10, 9.8, 0"), {})
ok(s_.getvalue().strip() == "19.6 19.6", "cours k = 0")
ok("`m, g, k = 0.10, 9.8, 0`" in TOUT and "`19.6 19.6`" in TOUT, "cours k = 0 cité")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(cours_prog, ns)
egal(-ns["v"], 16.4, 1, "cours vitesse avec frottements")
egal(19.6 - 13.5, 6.1, 1, "cours énergie dissipée")
prog10 = [c for c in blocs if "z = [2.00, 1.80, 1.23, 0.31]" in c][0]
modif = prog10.replace("for i in range(4):", "Em0 = m * g * z[0]\nfor i in range(4):").replace(
    "    print(round(Ec + Epp, 3))", "    print(round(Ec + Epp, 3), round(Em0 - Ec - Epp, 3))")
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(modif, {})
ok(s_.getvalue().strip() == "0.98 0.0\n0.976 0.004\n0.956 0.024\n0.876 0.104", "ex10 modifié : " + s_.getvalue())
ok("```console\n0.98 0.0\n0.976 0.004\n0.956 0.024\n0.876 0.104\n```" in TOUT, "ex10 console modifiée")
ok("`Em0 = m * g * z[0]`" in TOUT and "`Em0 - Ec - Epp`" in TOUT, "ex10 lignes citées")
# ---------------------------------------------------------------- exercice 1
egal(60 * g, 588, 0, "ex1 mg")
for z, e1, e2 in ((-3.0, -1764, 0), (0, 0, 1764), (15, 8820, 10584), (30, 17640, 19404)):
    egal(60 * g * z, e1, 0, f"ex1 sol {z}")
    egal(60 * g * (z + 3.0), e2, 0, f"ex1 parking {z}")
egal(17640 + 1764, 19404, 0, "ex1 Δ")
egal(588 * (-3.0 - 30), -19404, 0, "ex1 W")
egal(19404 / 30, 647, 0, "ex1 puissance")
# ---------------------------------------------------------------- exercice 2
egal(0.15 * g * 3.0, 4.41, 2, "ex2 Em")
egal(0.15 * g * 1.5, 2.21, 2, "ex2 Epp B")
egal(4.41 - 2.21, 2.20, 2, "ex2 Ec B")
egal(sqrt(2 * 2.205 / 0.15), 5.4, 1, "ex2 vB")
egal(sqrt(2 * 4.41 / 0.15), 7.7, 1, "ex2 vC")
egal(sqrt(2 * g * 3.0), 7.7, 1, "ex2 racine")
egal(2 * g * 3.0, 58.8, 1, "ex2 58,8")
# ---------------------------------------------------------------- exercice 3
egal(ec(0.20, 10), 10, 0, "ex3 Ec0")
egal(10 / (0.20 * g), 5.1, 1, "ex3 zmax")
egal(10 / g, 1.0, 1, "ex3 sommet")
egal(10 - g * 0.50, 5.1, 1, "ex3 v(0,5)")
egal(ec(0.20, 5.1), 2.6, 1, "ex3 Ec(0,5)")
egal(7.4 / 1.96, 3.8, 1, "ex3 z(0,5)")
egal(10 * 0.5 - 4.9 * 0.25, 3.8, 1, "ex3 z exact")
# ---------------------------------------------------------------- exercice 4
egal(ec(500, 2.0), 1000, 0, "ex4 Ec A")
egal(500 * g * 30, 147000, 0, "ex4 Epp A")
egal(148000 - 500 * g * 5, 123500, 0, "ex4 Ec B")
egal(sqrt(2 * 123500 / 500), 22, 0, "ex4 vB")
egal(sqrt(494) * 3.6, 80, 0, "ex4 km/h")
egal(sqrt(2 * g * 25), 22.1, 1, "ex4 erreur")
egal(sqrt(494), 22.2, 1, "ex4 22,2")
egal(148000 - 500 * g * 20, 50000, 0, "ex4 Ec C")
egal(sqrt(200), 14, 0, "ex4 vC")
egal(148000 - 500 * g * 12, 89200, 0, "ex4 Ec D")
egal(sqrt(356.8), 19, 0, "ex4 vD")
egal(148000 / (500 * g), 30.2, 1, "ex4 zmax")
egal(sqrt(2 * g * 1.0), 4.4, 1, "ex4 vmin")
# ---------------------------------------------------------------- exercice 5
h5 = 1.0 * (1 - cos(radians(30)))
egal(h5, 0.134, 3, "ex5 h")
egal(0.20 * g * h5, 0.26, 2, "ex5 Em")
egal(sqrt(2 * g * h5), 1.6, 1, "ex5 vB")
egal(1 - cos(radians(15)), 0.034, 3, "ex5 h'")
egal(0.20 * g * 0.034, 0.067, 3, "ex5 Epp'")
egal(0.263 - 0.067, 0.196, 3, "ex5 Ec'")
egal(sqrt(2 * 0.196 / 0.20), 1.4, 1, "ex5 v'")
egal((h5 - 0.034) / h5, 0.75, 2, "ex5 trois quarts")
egal(sqrt(2 * g * 0.50), 3.1, 1, "ex5 60°")
# ---------------------------------------------------------------- exercice 6
egal(ec(70, 9.5), 3159, 0, "ex6 Ec")
egal(9.5 ** 2 / (2 * g), 4.6, 1, "ex6 Δz")
egal(1.0 + 9.5 ** 2 / (2 * g), 5.6, 1, "ex6 zmax")
egal(6.0 - (1.0 + 9.5 ** 2 / (2 * g)), 0.40, 2, "ex6 écart")
egal(70 * g * 0.395, 271, 0, "ex6 énergie bras")
egal(81 / 19.6, 4.1, 1, "ex6 9 m/s")
egal(1.0 + 81 / 19.6, 5.1, 1, "ex6 zmax 9 m/s")
# ---------------------------------------------------------------- exercice 7
for h, e in ((1.00, 0.49), (0.64, 0.31), (0.41, 0.20), (0.26, 0.13)):
    egal(0.050 * g * h, e, 2, f"ex7 Em {h}")
egal(0.49 - 0.49 * 0.64, 0.18, 2, "ex7 perte")
egal(0.176 / 0.49, 0.36, 2, "ex7 part")
egal(0.41 / 0.64, 0.64, 2, "ex7 rapport 2")
egal(0.26 / 0.41, 0.63, 2, "ex7 rapport 3")
egal(sqrt(2 * g * 1.0), 4.4, 1, "ex7 avant")
egal(sqrt(2 * g * 0.64), 3.5, 1, "ex7 après")
egal(0.64 ** 4, 0.17, 2, "ex7 0,64^4")
egal(0.64 ** 5, 0.107, 3, "ex7 0,64^5")
egal(0.64 ** 6, 0.069, 3, "ex7 0,64^6")
# ---------------------------------------------------------------- exercice 8
egal(70 * g * 50, 34300, 0, "ex8 EmA")
egal(ec(70, 25), 21875, 0, "ex8 EmB")
egal(21875 - 34300, -12425, 0, "ex8 ΔEm")
egal(12425 / 200, 62, 0, "ex8 f")
egal(62 / (70 * g) * 100, 9, 0, "ex8 9 %")
egal(sqrt(2 * g * 50), 31, 0, "ex8 v sans")
egal(12425 / 34300, 0.36, 2, "ex8 part")
egal(25 / sqrt(2 * g * 50), 0.80, 2, "ex8 rapport v")
# ---------------------------------------------------------------- exercice 9
egal(1000 * g * 100, 980000, 0, "ex9 m3")
egal(sqrt(2 * 980000 / 1500) * 3.6, 130, 0, "ex9 voiture")
egal(sqrt(2 * g * 100), 44, 0, "ex9 v")
egal(44 * 3.6, 158, 0, "ex9 km/h")
egal(50 * 9.8e5, 4.9e7, 0, "ex9 P")
egal(0.85 * 49, 41.65, 2, "ex9 Pélec")
egal(49 - 41.65, 7.35, 2, "ex9 pertes")
sci(41.65 * 8760, 3.6, 2, "ex9 MWh")
sci(3.65e8 / 4500, 8.1, 2, "ex9 foyers")
egal(3.65e5 / 4500, 81, 0, "ex9 erreur foyers")
# ---------------------------------------------------------------- exercice 10
egal(0.980 - 0.876, 0.104, 3, "ex10 dissipée")
egal(2.00 - 0.31, 1.69, 2, "ex10 distance")
egal(0.104 / 1.69, 0.062, 3, "ex10 f")
egal(0.062 / 0.49 * 100, 13, 0, "ex10 %")
egal(sqrt(2 * g * 1.69), 5.8, 1, "ex10 v sans")
# ---------------------------------------------------------------- exercice 11
egal(50 * g * 3.0, 1470, 0, "ex11 EmA")
egal(ec(50, 7.0), 1225, 0, "ex11 EmB")
egal(50 * g * 2.0, 980, 0, "ex11 EmC")
egal(1470 + 245, 1715, 0, "ex11 nécessaire")
egal(sqrt(2 * 1715 / 50), 8.3, 1, "ex11 vB")
egal(1715 - 1225, 490, 0, "ex11 jambes")
egal(sqrt(2 * g * 3.0), 7.7, 1, "ex11 erreur")
# ---------------------------------------------------------------- exercice 12
egal(65 * g * 80, 50960, 0, "ex12 EmA")
egal(ec(65, 26), 21970, 0, "ex12 Ec B")
egal(65 * g * 35, 22295, 0, "ex12 Epp B")
egal(21970 + 22295, 44265, 0, "ex12 EmB")
egal(50960 - 44265, 6695, 0, "ex12 pertes")
egal(6695 / 100, 67, 0, "ex12 f")
egal(sqrt(2 * 44265 / 65), 37, 0, "ex12 vC")
egal(sqrt(26 ** 2 + 2 * g * 35), 37, 0, "ex12 vC bis")
egal(37 * 3.6, 133, 0, "ex12 km/h")
egal(sqrt(2 * g * 80), 40, 0, "ex12 sans frottements")
egal(sqrt(2 * g * 35), 26, 0, "ex12 erreur")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ('[("$z = 10$ m", 0, 49), ("$z = 5{,}0$ m", 24.5, 24.5), ("au sol", 49, 0)]',
           '[("en $A$", 0, 4.41), ("en $B$", 2.20, 2.21), ("en $C$", 4.41, 0)]', "M3, V3 = 0.20, 10.0",
           'PTS4 = [("A", 0.4, 30.0), ("B", 2.6, 5.0), ("C", 4.4, 20.0), ("D", 6.0, 12.0)]',
           "EM4 = 0.5 * 500 * 2.0 ** 2 + 500 * G * 30", "def pendule(theta=30", "H7 = [1.00 * 0.64 ** n",
           "Z10 = [2.00, 1.80, 1.23, 0.31]", "V10 = [0.00, 1.94, 3.76, 5.38]", '("$E_m(A)$", 23.5, "niv")',
           '("frottements", -11.5, "var"), ("$E_m(B)$", 12.0', '("$E_m(A)$", 34.3, "niv"), ("frottements", -12.4, "var"), ("$E_m(B)$", 21.9',
           '("$E_m(A)$", 1470, "niv")', '("$E_m(B)$", 1225, "niv")', '("$E_m(C)$", 980, "niv")',
           '("$E_m(A)$", 51.0, "niv")', '-6.7, "var"), ("$E_m(B)$", 44.3, "niv")', '("$E_m(C)$", 44.3, "niv")',
           'NIV1 = [("parking", -3.0), ("rez-de-chaussée", 0.0), ("$5^e$ étage", 15.0), ("$10^e$ étage", 30.0)]',
           "zt = (1.0 + 9.5 ** 2 / (2 * G)) * k", "$41{,}65$ MW", "$7{,}35$ MW", "{$100$ m}", "{$50$ m}",
           "{$45$ m}", "{$35$ m}"):
    ok(t_ in FIG, f"figure : {t_}")
egal(0.5 * 500 * 2.0 ** 2 + 500 * g * 30, 148000, 0, "figure EM4")
egal(34.3 - 12.4, 21.9, 1, "figure ex8")
egal(51.0 - 6.7, 44.3, 1, "figure ex12")
egal(23.5 - 11.5, 12.0, 1, "figure c_ski")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Énergie potentielle et énergie mécanique" in FICHE, "titre fiche")
ok("Titre: Énergie potentielle et énergie mécanique" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_495.txt').read_text(encoding='utf-8')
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
