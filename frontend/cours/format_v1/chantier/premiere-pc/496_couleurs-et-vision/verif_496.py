# -*- coding: utf-8 -*-
"""Vérification de la notion 496 « Couleurs et vision » (Première) : synthèses additive et soustractive et couleurs
perçues recalculées à partir du module des figures, programmes Python exécutés (versions modifiées comprises),
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_498.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_436.txt").read_text(encoding="utf-8")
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
from math import exp

spec_ = importlib.util.spec_from_file_location("fig496", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
N, T = FM.compo_vers_nom, FM.TRANSMET


def additif(*couleurs):
    s_ = set()
    for c in couleurs:
        s_ |= T[c]
    return N(s_)


def filtres(lumiere, *fs):
    s_ = set(lumiere)
    for f in fs:
        s_ &= T[f]
    return N(s_)


def objet(eclairage, diffuse):
    return N(set(eclairage) & set(diffuse))


# ---------------------------------------------------------------- synthèse additive (cours, ex1, ex2, ex3, ex8)
ok(additif("R", "V") == "J" and additif("R", "B") == "M" and additif("V", "B") == "C", "additive : secondaires")
ok(additif("R", "V", "B") == "W", "additive : blanc")
ok(additif("J", "B") == "W" and additif("M", "V") == "W" and additif("C", "R") == "W", "complémentaires")
ok(N(set()) == "N", "absence de lumière : noir")
ok(additif("C", "B") != "W", "voisines non complémentaires")
ok(additif("V", "B") == "C", "ex2 éteindre le rouge : cyan")
ok(additif("R", "V", "B") == "W" and additif("V", "B") == "C" and additif("R", "B") == "M", "ex8 avec projecteur bleu")
# ---------------------------------------------------------------- synthèse soustractive (cours, ex3, ex4, ex11)
ok(filtres("RVB", "J") == "J" and filtres("RVB", "J", "C") == "V", "cours filtre jaune puis cyan")
ok(filtres("RVB", "J", "B") == "N", "cours jaune puis bleu : noir")
ok(filtres("RVB", "C", "M") == "B" and filtres("RVB", "M", "J") == "R", "soustractive : secondaires")
ok(filtres("RVB", "C", "M", "J") == "N", "soustractive : noir")
ok(filtres("RVB", "C") == "C" and filtres("RVB", "C", "J") == "V", "ex4 cyan puis jaune")
ok(filtres("RVB", "J", "C") == "V", "ex4 ordre inversé")
ok(filtres("RVB", "C", "R") == "N", "ex4 cyan puis rouge")
ok(filtres("RV", "M") == "R", "ex4 lumière jaune, filtre magenta")
ok(filtres("B", "R") == "N", "cours filtre rouge en lumière bleue")
ok(filtres("RVB", "C", "J") == "V" and filtres("RVB", "C", "M") == "B", "ex11 encres")
ok(filtres("B", "J") == "N" and filtres("B", "M") == "B", "ex11 affiche en lumière bleue")
ok(N(set("RVB") - set("V")) == "M", "ex3 solution absorbant le vert : magenta")
# ---------------------------------------------------------------- couleur des objets (cours, ex5, ex12)
ok(objet("RVB", "R") == "R" and objet("V", "R") == "N" and objet("RV", "R") == "R", "cours tomate")
ok(objet("RV", "B") == "N", "cours jean bleu en lumière jaune")
ok(objet("R", "V") == "N", "cours feuille en lumière rouge")
attendu5 = {("R", "RVB"): "R", ("R", "R"): "R", ("R", "V"): "N", ("R", "B"): "N",
            ("RV", "RVB"): "J", ("RV", "R"): "R", ("RV", "V"): "V", ("RV", "B"): "N",
            ("V", "RVB"): "V", ("V", "R"): "N", ("V", "V"): "V", ("V", "B"): "N"}
for (dif, ecl), att in attendu5.items():
    ok(objet(ecl, dif) == att, f"ex5 {dif} sous {ecl}")
ok([o[2] for o in FM.OBJ5] == ["R", "RV", "V"], "ex5 objets de la figure")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("[1, 0, 0]", "[0, 1, 0]"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
p10 = [c for c in blocs if "cyan = [0, 1, 1]" in c][0]
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(p10.replace("cyan = [0, 1, 1]", "cyan = [0, 0, 1]"), {})
ok(s_.getvalue().strip() == "[0, 0, 0]", "ex10 filtre bleu")
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec("L = [1, 1, 0]\nf = [1, 0, 1]\nprint([a*b for a, b in zip(L, f)])", {})
ok(s_.getvalue().strip() == "[1, 0, 0]", "ex10 magenta en lumière jaune")
# ---------------------------------------------------------------- nombres
egal(256 ** 3, 16777216, 0, "256^3")
sci(256 ** 3, 1.7, 2, "ex7 couleurs")
sci(1920 * 1080 * 3, 6.2, 2, "ex7 octets")
ok(FM.CODES7 == [(255, 0, 0), (255, 255, 0), (0, 255, 255), (255, 128, 0), (128, 128, 128), (0, 0, 0)], "ex7 codes")
ok(FM.NOMS7 == ["rouge", "jaune", "cyan", "orange", "gris", "noir"], "ex7 noms")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ('("S", 440, 28, "cB"), ("M", 535, 42, "cV"), ("L", 565, 48, "cR")', "exp(-((x-620)/45)^2)", "exp(-((x-589)/6)^2)",
           'chaine_filtres(["C", "J"]', 'chaine_filtres(["C", "R"]', 'chaine_filtres(["M"], lumiere="RV"',
           'chaine_filtres(["J", "C"]', '("RV", "pixel 1"), ("RB", "pixel 2"), ("RVB", "pixel 3"), ("", "pixel 4")'):
    ok(t_ in FIG, f"figure : {t_}")
egal(exp(-((650 - 535) / 42) ** 2), 0.0, 2, "ex9 M à 650 nm")
egal(exp(-((650 - 440) / 28) ** 2), 0.0, 2, "ex9 S à 650 nm")
ok(exp(-((650 - 565) / 48) ** 2) > 0.04, "ex9 L encore sensible à 650 nm")

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Couleurs et vision" in FICHE, "titre fiche")
ok("Titre: Couleurs et vision" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_498.txt').read_text(encoding='utf-8')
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
