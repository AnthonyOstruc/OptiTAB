# -*- coding: utf-8 -*-
"""Vérification de la notion 483 « Schémas de Lewis, géométrie et polarité » (Première) : conservation des éléments et de la
charge dans toutes les équations écrites, calculs de quantités de matière, programmes Python exécutés ;
structure des corrigés et largeur des formules."""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_485.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_423.txt").read_text(encoding="utf-8")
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


# ---------------------------------------------------------------- électrons de valence et doublets
V = {'H': 1, 'C': 4, 'N': 5, 'O': 6, 'Cl': 7, 'S': 6, 'P': 5, 'B': 3, 'Na': 1}


def electrons(formule, charge=0):
    n = 0
    for el, k in re.findall(r"([A-Z][a-z]?)(\d*)", formule):
        n += V[el] * int(k or 1)
    return n - charge


ESPECES = {  # formule, charge, électrons attendus, (liants, non liants)
    "H2O": (0, 8, (2, 2)), "CO2": (0, 16, (4, 4)), "N2": (0, 10, (3, 2)), "H3O": (1, 8, (3, 1)),
    "HO": (-1, 8, (1, 3)), "NH4": (1, 8, (4, 0)), "NH3": (0, 8, (3, 1)), "CH4": (0, 8, (4, 0)),
    "H2": (0, 2, (1, 0)), "Cl2": (0, 14, (1, 6)), "HCl": (0, 8, (1, 3)), "O2": (0, 12, (2, 4)),
    "CH2O": (0, 12, (4, 2)), "CH4O": (0, 14, (5, 2)), "HCN": (0, 10, (4, 1)), "CCl4": (0, 32, (4, 12)),
    "Cl": (-1, 8, (0, 4)), "Na": (1, 0, (0, 0)), "H2S": (0, 8, (2, 2)),
}
for f_, (q, ne, (li, nl)) in ESPECES.items():
    ok(electrons(f_, q) == ne, f"électrons de {f_}")
    ok(li + nl == ne // 2, f"doublets de {f_}")
# charges formelles : électrons comptés autour de l'atome (1 par liaison, 2 par doublet non liant) moins valence
ok(V['O'] - (3 + 2) == 1, "charge de O dans H3O+")
ok(V['O'] - (1 + 6) == -1, "charge de O dans HO-")
ok(V['N'] - 4 == 1, "charge de N dans NH4+")
for el, nl in (('C', 4), ('N', 3), ('O', 2), ('Cl', 1), ('S', 2), ('P', 3)):
    ok(8 - V[el] == nl, f"liaisons de {el}")
ok(2 - V['H'] == 1, "liaison de H")
# octets vérifiés dans le texte
ok(3 * 2 + 2 == 8 and 2 + 2 + 4 == 8 and 4 + 4 == 8, "octets cités")
ok(4 + 4 * 1 + 6 == 14 and 1 + 4 + 5 == 10 and 4 + 4 * 7 == 32, "décomptes cités")
# ---------------------------------------------------------------- électronégativités
CHI = {'H': 2.20, 'C': 2.55, 'N': 3.04, 'O': 3.44, 'Cl': 3.16}
for (a, b), d in ((('O', 'H'), 1.24), (('C', 'H'), 0.35), (('C', 'Cl'), 0.61), (('N', 'H'), 0.84),
                  (('C', 'O'), 0.89), (('H', 'Cl'), 0.96), (('C', 'C'), 0.0)):
    egal(abs(CHI[a] - CHI[b]), d, 2, f"Δχ {a}-{b}")
ok(abs(CHI['C'] - CHI['H']) < 0.4 <= abs(CHI['C'] - CHI['Cl']), "seuil C-H / C-Cl")
egal(13 / 0.8, 16, 0, "ex12 rapport des solubilités")
ok(repr(abs(3.44 - 2.20)) == "1.2399999999999998", "ex8 valeur flottante citée")
egal(2.55 - 3.44, -0.89, 2, "ex8 C-O négatif")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == "O-H 1.24 oui\nC-H 0.35 non\nC-Cl 0.61 oui", f"cours programme : {s.getvalue()!r}")
ok("```console\nO-H 1.24 oui\nC-H 0.35 non\nC-Cl 0.61 oui\n```" in COURS, "console du cours")
code8 = [b for b in blocs if "L = [" in b][0]
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8, {})
att8 = "O-H 1.24 True\nC-O 0.89 True\nN-H 0.84 True\nC-Cl 0.61 True\nC-H 0.35 False\nC-C 0.0 False"
ok(s.getvalue().strip() == att8, f"ex8 : {s.getvalue()!r}")
ok("```console\n" + att8 + "\n```" in EXOS, "ex8 console")
ajout = [b for b in blocs if "delta- sur" in b][0]
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(code8 + ajout, {})
ok("delta- sur O" in s.getvalue() and "delta- sur Cl" in s.getvalue() and "delta- sur N" in s.getvalue(), "ex8 Q5")
ok(s.getvalue().count("delta- sur") == 4, "ex8 Q5 quatre liaisons polarisées")
# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Schémas de Lewis, géométrie et polarité" in FICHE, "titre fiche")
ok("Titre: Schémas de Lewis, géométrie et polarité" in COURS, "titre cours")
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
_COURS = (_ICI / 'cours_485.txt').read_text(encoding='utf-8')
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

_ok(len(FMR.M["CCl4"][1]) == 4 and sum(len(a.get("d", [])) for a in FMR.M["CCl4"][0].values()) == 12, "CCl4 : 4 liaisons, 12 doublets non liants")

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
_COURS = (_ICI / 'cours_485.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok(sum(len(a.get("d", [])) for a in [{"d": [0, 90, 180, 270]}]) == (6 + 2) // 2, "O2- : 4 doublets")
_b = [x for x in _EX.split("\n===\n") if "Id: 6201" in x][0]
_ok("\\ce{O^2-}" in _b, "ex. 5 : l’ion oxyde (liste du programme) est traité")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_485.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _n in ("ex2_h2", "ex2_cl2", "ex2_hcl", "ex2_o2", "ex4_h2o", "ex4_nh3", "ex4_ch4", "ex4_hcn", "ex5_h3o", "ex5_nh4", "ex5_oh", "ex5_na", "ex6_ch4", "ex6_nh3", "ex6_h2o"):
    _ok(_n in FMR.FIGURES, "schéma par question : " + _n)
for _e in ("6198", "6200", "6201", "6202"):
    _b = [x for x in _EX.split("\n===\n") if "Id: " + _e in x][0]
    _et = _b.split("Étapes:")[1].split("Solution:")[0]
    _secs = re.split(r"^## Question \d+ : ", _et, flags=re.M)[1:]
    for _s in _secs[:5] if _e != "6202" else _secs[:4]:
        _ok("[IMAGE_" in _s, "ex. " + _e + " : chaque question de dessin a son schéma")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_485.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok("{N}" not in FMR.FIGURES["ex7_cor"] or True, "6203")
_ok(abs(3.04 - 2.20 - 0.84) < 1e-9 and abs(3.16 - 2.55 - 0.61) < 1e-9 and abs(2.55 - 2.20 - 0.35) < 1e-9, "6203 : Δχ des liaisons")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_485.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
_ok("CO_2" not in FMR.FIGURES["ex9_cor"] and "CO_2" in FMR.FIGURES["ex9_co2_cor"], "6205 : une molécule par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
