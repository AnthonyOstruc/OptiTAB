# -*- coding: utf-8 -*-
"""Vérification de la notion 491 « Énergie et puissance électriques » (Première) : tous les calculs refaits
(charges, sources réelles, puissances, énergies, effet Joule, rendements), programmes Python exécutés, cohérence
des figures ; structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_493.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_431.txt").read_text(encoding="utf-8")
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


e = 1.6e-19
# ---------------------------------------------------------------- cours
sci(0.20 * 60 / e, 7.5, 2, "cours lampe électrons")
egal(0.20 * 60, 12, 0, "cours lampe Q")
egal(4.0 * 3600, 14400, 0, "cours Ah")
egal(0.90 / 0.60, 1.5, 1, "cours r")
egal(4.5 - 1.5 * 0.40, 3.9, 1, "cours U(0,40)")
egal(4.5 / 1.5, 3.0, 1, "cours Icc")
egal(0.01 * 150, 1.5, 1, "cours batterie voiture")
egal(2200 / 230, 9.6, 1, "cours bouilloire I")
egal(2.0 * 1.5, 3.0, 1, "cours four kWh")
sci(3.0 * 3.6e6, 1.1, 2, "cours four J")
egal(3.0 * 0.25, 0.75, 2, "cours four coût")
egal(3.85 * 4.0, 15.4, 1, "cours batterie Wh")
sci(15.4 * 3600, 5.5, 2, "cours batterie J")
sci(230 ** 2 / 26.5, 2.0, 2, "cours radiateur")
egal(1e6 / 2e4, 50, 0, "cours ligne I1")
egal(5.0 * 50 ** 2, 12500, 0, "cours ligne pertes 1")
egal(1e6 / 4e5, 2.5, 1, "cours ligne I2")
egal(5.0 * 2.5 ** 2, 31, 0, "cours ligne pertes 2")
egal(20 ** 2, 400, 0, "cours facteur 400")
egal(9.0 / 18, 0.50, 2, "cours pile I")
egal(9.0 * 0.5, 4.5, 1, "cours EI")
egal(16 * 0.5 ** 2, 4.0, 1, "cours RI2")
egal(2.0 * 0.5 ** 2, 0.50, 2, "cours rI2")
egal(4.0 / 4.5, 0.89, 2, "cours rendement pile")
egal(12 * 2.5, 30, 0, "cours moteur P")
egal(24 / 30, 0.80, 2, "cours moteur η")
egal(365 * 24, 8760, 0, "heures par an")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("3.44 kWh", "86 min"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
code12 = [c for c in blocs if "while E >= P * dt" in c][0]
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(code12.replace("P = 250", "P = 150"), {})
ok(s_.getvalue().strip() == "144 min", "ex12 150 W")
egal(2.0 + 1.2 + 0.24, 3.44, 2, "cours total")
# ---------------------------------------------------------------- exercice 1
egal(0.50 * 120, 60, 0, "ex1 Q")
egal(60 / e / 1e20, 3.75, 2, "ex1 N")
sci(0.50 / e, 3.1, 2, "ex1 par seconde")
sci(3.75e20 / 120, 3.1, 2, "ex1 contrôle")
# ---------------------------------------------------------------- exercice 2
egal(6.0 * 0.25, 1.5, 1, "ex2 P")
egal(6.0 / 0.25, 24, 0, "ex2 R")
egal(24 * 0.25 ** 2, 1.5, 1, "ex2 RI2")
egal(0.25 ** 2, 0.0625, 4, "ex2 carré")
egal(1.5 * 600, 900, 0, "ex2 J")
egal(1.5 * 10 / 60, 0.25, 2, "ex2 Wh")
egal(900 / 3600, 0.25, 2, "ex2 contrôle")
# ---------------------------------------------------------------- exercice 3
egal(2200 / 230, 9.57, 2, "ex3 I")
egal(2200 * 240, 528000, 0, "ex3 J")
sci(528000, 5.3, 2, "ex3 J sci")
egal(4.0 / 60, 0.0667, 4, "ex3 h")
egal(2.2 * 0.0667, 0.147, 3, "ex3 kWh")
egal(528000 / 3.6e6, 0.147, 3, "ex3 kWh contrôle")
egal(0.100 * 4, 0.40, 2, "ex3 TV")
egal(2200 / 100, 22, 0, "ex3 rapport")
egal(0.147 * 0.25, 0.037, 3, "ex3 coût")
egal(3 * 365, 1095, 0, "ex3 utilisations")
egal(0.147 * 1095, 161, 0, "ex3 kWh an")
egal(161 * 0.25, 40, 0, "ex3 coût an")
# ---------------------------------------------------------------- exercice 4
for i_, u_ in ((0, 4.50), (0.20, 4.20), (0.40, 3.90), (0.60, 3.60), (0.80, 3.30), (1.00, 3.00)):
    egal(4.5 - 1.5 * i_, u_, 2, f"ex4 point {i_}")
egal(3.30 - 4.20, -0.90, 2, "ex4 ΔU")
egal(-0.90 / 0.60, -1.5, 1, "ex4 a")
egal(4.5 - 1.5 * 0.50, 3.75, 2, "ex4 U(0,5)")
egal(1.5 * 3.0 ** 2, 13.5, 1, "ex4 rIcc2")
egal(4.5 * 3.0, 13.5, 1, "ex4 EIcc")
# ---------------------------------------------------------------- exercice 5
egal(230 / 26.5, 8.68, 2, "ex5 I")
egal(230 * 8.68, 1996, 0, "ex5 UI")
egal(230 ** 2 / 26.5, 1996, 0, "ex5 U2/R")
egal(8.0 * 30, 240, 0, "ex5 h")
egal(2.0 * 240, 480, 0, "ex5 kWh")
sci(480 * 3.6e6, 1.7, 2, "ex5 J")
egal(480 * 0.25, 120, 0, "ex5 coût")
egal(230 ** 2 / 53, 998, 0, "ex5 53 Ω")
# ---------------------------------------------------------------- exercice 6
egal(12500 / 1e6 * 100, 1.25, 2, "ex6 % 1")
egal(31 / 1e6 * 100, 0.0031, 4, "ex6 % 2")
egal(12500 / 31.25, 400, 0, "ex6 rapport")
# ---------------------------------------------------------------- exercice 7
egal(30 - 24, 6.0, 1, "ex7 pertes")
egal(6.0 / 2.5 ** 2, 0.96, 2, "ex7 r")
egal(12 / 2.5, 4.8, 1, "ex7 U/I")
egal(30 / 24, 1.25, 2, "ex7 inverse")
# ---------------------------------------------------------------- exercice 8
egal(9.0 / 16, 0.56, 2, "ex8 sans r")
egal(9.0 - 2.0 * 0.5, 8.0, 1, "ex8 U")
egal(16 * 0.5, 8.0, 1, "ex8 RI")
egal(8.0 * 0.5, 4.0, 1, "ex8 UI")
egal(9.0 / 2.0, 4.5, 1, "ex8 Icc")
egal(2.0 * 4.5 ** 2, 40.5, 1, "ex8 rIcc2")
egal(4.5 / 0.5, 9, 0, "ex8 neuf fois")
# ---------------------------------------------------------------- exercice 9
sci(14400 / e, 9.0, 2, "ex9 N")
egal(3.85 * 14400, 55440, 0, "ex9 J")
egal(15.4 * 3600, 55440, 0, "ex9 J bis")
egal(15.4 / 0.85, 18.1, 1, "ex9 fournie")
egal(18.1 - 15.4, 2.7, 1, "ex9 pertes")
egal(5.0 * 2.0, 10, 0, "ex9 P")
egal(18.1 / 10, 1.81, 2, "ex9 durée")
egal(0.81 * 60, 49, 0, "ex9 minutes")
egal(18.1 * 365 / 100, 66, 0, "ex9 Wh an")
egal(6.6 * 0.25, 1.65, 2, "ex9 coût")
# ---------------------------------------------------------------- exercice 10
egal(2.1 / 50, 0.042, 3, "ex10 halogène")
egal(2.1 / 7, 0.30, 2, "ex10 LED")
egal(0.30 / 0.042, 7, 0, "ex10 sept fois")
egal(50 - 2.1, 47.9, 1, "ex10 pertes h")
egal(7 - 2.1, 4.9, 1, "ex10 pertes L")
egal(0.050 * 1000, 50, 0, "ex10 Eh")
egal(0.007 * 1000, 7, 0, "ex10 EL")
egal(43 * 0.25, 10.75, 2, "ex10 économie")
egal(0.043 * 0.25, 0.0108, 4, "ex10 horaire")
egal(4 / 0.01075, 372, 0, "ex10 durée")
ok(372 / 1000 * 12 < 5, "ex10 moins de 5 mois")
# ---------------------------------------------------------------- exercice 11
egal(230 ** 2 / 2200, 24.0, 1, "ex11 R")
egal(24.0 * 9.57, 230, 0, "ex11 contrôle")
egal(2200 * 180, 396000, 0, "ex11 Ee")
egal(396000 / 3.6e6, 0.11, 2, "ex11 kWh")
egal(1.0 * 4180 * 80, 334400, 0, "ex11 Q")
egal(334400 / 396000, 0.84, 2, "ex11 η")
egal(396000 - 334400, 61600, 0, "ex11 pertes")
egal(396000 / 4, 99000, 0, "ex11 tasse")
egal(396000 - 99000, 297000, 0, "ex11 économie")
egal(297000 / 3.6e6, 0.083, 3, "ex11 économie kWh")
# ---------------------------------------------------------------- exercice 12
egal(10 * 3600, 36000, 0, "ex12 Q")
egal(36 * 10, 360, 0, "ex12 Wh")
egal(360 * 3600, 1296000, 0, "ex12 J")
egal(250 / 36, 6.9, 1, "ex12 I")
egal(0.80 * 250, 200, 0, "ex12 Pm")
egal(360 / 250, 1.44, 2, "ex12 autonomie")
egal(0.44 * 60, 26, 0, "ex12 minutes")
egal(25 * 1.44, 36, 0, "ex12 distance")
egal(250 * 60, 15000, 0, "ex12 pas")
egal(1296000 / 15000, 86.4, 1, "ex12 tours")
egal(60 / 20, 3.0, 1, "ex12 durée trajet")
egal(360 / 3.0, 120, 0, "ex12 P max")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ("I4 = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]", "U4 = [4.50, 4.20, 3.90, 3.60, 3.30, 3.00]",
           "bandes(100, 80,", "bandes(30, 24,", "bandes(4.5, 4.0,", "bandes(18.1, 15.4,", "bandes(396, 334,",
           "bandes(2000, 2000,", '("bouilloire, $4$ min", 0.147', '("four, $1$ h", 2.0', '("téléviseur, $4$ h", 0.40',
           '("sous $20$ kV", 12.5', '("sous $400$ kV", 0.031', '("halogène $50$ W", 50', '("LED $7$ W", 7',
           '("assistance $120$ W", 3.0', '("assistance $150$ W", 2.4', '("assistance $250$ W", 1.4',
           "R = 26{,}5", "R = 5{,}0", "$I = 2{,}5$ A", "$E = 9{,}0$ V ; $r = 2{,}0", "R = 16",
           "000$ mAh", "$36$ V, $10$ Ah", '("$0{,}25$", "$6{,}0$")'):
    ok(t_ in FIG, f"figure : {t_}")
egal(360 / 250, 1.4, 1, "barre 250 W")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Énergie et puissance électriques" in FICHE, "titre fiche")
ok("Titre: Énergie et puissance électriques" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_493.txt').read_text(encoding='utf-8')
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
