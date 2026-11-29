# -*- coding: utf-8 -*-
"""Vérification de la notion 445 « Deuxième loi de Newton » : tous les calculs refaits (projections,
accélérations, forces, vitesse limite par l'expression exacte et par la méthode d'Euler du programme),
programme exécuté, structure, largeur des formules (centrées et en ligne)."""
import contextlib
import io
import re
from math import cos, radians, sin, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_446.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_384.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
OK = [0]
g = 9.81


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} -> {r(x, d)} ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    e = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** e, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{e}")


# =================================================================== cours
egal(g * sin(radians(20)), 3.4, 1, "cours a pente")
egal(60 * (g + 1.5), 679, 0, "cours ascenseur")

# =================================================================== exercice 3
egal(19 * 0.20, 3.8, 1, "ex3 f")

# =================================================================== exercice 4
for a, R_, kg in ((1.5, 679, 69), (0, 589, 60), (-1.5, 499, 51)):
    egal(60 * (g + a), R_, 0, f"ex4 R {a}")
    egal(60 * (g + a) / g, kg, 0, f"ex4 affichage {a}")
egal(g + 1.5, 11.31, 2, "ex4 g+a")
egal(g - 1.5, 8.31, 2, "ex4 g-a")

# =================================================================== exercice 5
a5 = g * sin(radians(20))
egal(a5, 3.4, 1, "ex5 a")
egal(a5, 3.36, 2, "ex5 a (2 décimales)")
egal(80 * g * cos(radians(20)), 737, 0, "ex5 R")
egal(a5 - 60 / 80, 2.6, 1, "ex5 a avec frottement")
egal(80 * g * sin(radians(20)), 268, 0, "ex5 frottements totaux")

# =================================================================== exercice 6
v6 = 100 / 3.6
egal(v6, 27.8, 1, "ex6 v")
egal(v6 / 10, 2.8, 1, "ex6 a")
sci(1200 * v6 / 10, 3.3, m="ex6 somme des forces")
sci(1200 * v6 / 10 + 500, 3.8, m="ex6 force motrice")

# =================================================================== exercice 7
sci(7.8e5 * g, 7.7, m="ex7 poids")
ok(1.3e7 > 7.8e5 * g, "ex7 décollage")
sci(7.8e5 * g, 7.65, 3, "ex7 poids 3 chiffres")
egal((1.3e7 - 7.8e5 * g) / 7.8e5, 6.9, 1, "ex7 a")

# =================================================================== exercice 8 (programme)
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
consoles = re.findall(r"```console\n(.*?)```", TOUT, re.S)
with contextlib.redirect_stdout(io.StringIO()) as s:
    exec(blocs[0], {})
ok(s.getvalue().strip() == consoles[0].strip(), f"ex8 affichage : {s.getvalue()!r}")
ok(blocs[0].splitlines()[4] == "    v = v + a * dt", "ex8 ligne 5")
egal(60 * 0.5, 30, 0, "ex8 date")
egal(sqrt(80 * g / 0.25), 56.0, 1, "ex8 v lim")
egal(56.0 * 3.6, 202, 0, "ex8 km/h")
egal(80 * g, 785, 0, "ex8 poids")

# =================================================================== exercice 9
egal(72 / 3.6, 20, 0, "ex9 v")
egal(20 ** 2 / 50, 8.0, 1, "ex9 a")
sci(1000 * 8.0, 8.0, m="ex9 F")
sci(0.70 * 1000 * g, 6.9, m="ex9 Fmax")
vmax = sqrt(0.70 * g * 50)
egal(vmax, 18.5, 1, "ex9 vmax")
egal(vmax * 3.6, 67, 0, "ex9 vmax km/h")
egal(sqrt(2), 1.4, 1, "ex9 racine de 2")
egal(vmax * 3.6 / sqrt(2), 47, 0, "ex9 route mouillée")

# =================================================================== exercice 10
egal(150 / 50, 3.0, 1, "ex10 a1")
egal(150 / 75, 2.0, 1, "ex10 a2")
egal(3.0 * 0.40, 1.2, 1, "ex10 v1")
egal(2.0 * 0.40, 0.80, 2, "ex10 v2")
ok(r(50 * 1.2, 0) == r(75 * 0.80, 0) == 60, "ex10 quantités de mouvement")

# =================================================================== exercice 11
v11 = 1358 / 3.6
egal(v11, 377, 0, "ex11 v")
egal(v11 / 9.7, 39, 0, "ex11 durée")
sci(118 * 9.7, 1.1, m="ex11 frottement")

# =================================================================== exercice 12
al, be, m = radians(15), radians(30), 75
egal(m * g * sin(al), 190, 0, "ex12 mg sin")
T = (m * g * sin(al) + 40) / cos(be)
egal(T, 266, 0, "ex12 T")
egal(m * g * cos(al), 711, 0, "ex12 mg cos")
egal(T * sin(be), 133, 0, "ex12 T sin")
egal(m * g * cos(al) - T * sin(be), 578, 0, "ex12 R")

# =================================================================== refonte du 2026-11-11 : cours
egal((200 - 120) / 40, 2.0, 1, "cours caisse a")
egal(40 * g, 392, 0, "cours caisse R")
ok(3.0 * 10 == 1.0 * 30 and 10 + 30 == 40, "cours haltère 10/30 cm")
sci(1200 * 100 / 3.6 / 10, 3.3, m="cours voiture somme des forces")
egal(90 * 100 / 3.6 / 10, 250, 0, "cours vélo")
egal(sqrt(3 ** 2 + 4 ** 2), 5, 0, "cours somme vectorielle")
egal(15 ** 2 / 80, 2.8, 1, "cours virage a")
sci(1200 * 15 ** 2 / 80, 3.4, m="cours virage F")
egal(20 * g * sin(radians(30)), 98, 0, "cours caisse pente f")
egal(20 * g * cos(radians(30)), 170, 0, "cours caisse pente R")
egal(0.10 * g, 0.98, 2, "cours Euler v1")
egal(g - 0.020 / 0.010 * 0.98, 7.85, 2, "cours Euler a2")
egal(0.010 * g / 0.020, 4.9, 1, "cours v_lim bille")

# =================================================================== refonte : exercices
ok(2.0 * 10 == 0.50 * 40 and 10 + 40 == 50, "ex1 haltère 10/40")
a3 = 2.9 / 19
egal(a3, 0.15, 2, "ex3 a balayage")
egal(2.0 ** 2 / (2 * a3), 13, 0, "ex3 d balayage")
egal(2.0 / 0.20, 10, 0, "ex3 durée")
egal(2.0 ** 2 / (2 * 0.20), 10, 0, "ex3 distance")
egal(3.0 / 1.5, 2.0, 1, "ex4 durée démarrage")
egal(3.0 ** 2 / (2 * 1.5), 3.0, 1, "ex4 hauteur")
a5f = g * sin(radians(20)) - 60 / 80
egal(a5f, 2.61, 2, "ex5 a 2 décimales")
egal(sqrt(2 * a5f * 50), 16.1, 1, "ex5 v 50 m")
egal(sqrt(2 * a5f * 50) * 3.6, 58, 0, "ex5 km/h")
egal(sqrt(2 * g * sin(radians(20)) * 50), 18, 0, "ex5 sans frottement")
v6 = 100 / 3.6
egal(v6 / 10, 2.8, 1, "ex6 a")
egal(v6, 27.8, 1, "ex6 v")
Fm = 1200 * v6 / 10 + 500
sci(Fm, 3.8, m="ex6 Fm")
egal((Fm - 500) / 1500, 2.2, 1, "ex6 a chargée")
egal(v6 / ((Fm - 500) / 1500), 12.5, 1, "ex6 durée chargée")
dec = v6 ** 2 / 80
egal(dec, 9.6, 1, "ex6 décélération")
egal(dec, 9.65, 2, "ex6 décélération 2 déc")
sci(1200 * dec, 1.2, m="ex6 freinage")
egal(1200 * dec / Fm, 3, 0, "ex6 trois fois")
m7, F7 = 7.8e5, 1.3e7
sci(m7 * g, 7.7, m="ex7 poids")
a7 = (F7 - m7 * g) / m7
egal(a7, 6.9, 1, "ex7 a")
egal(a7, 6.86, 2, "ex7 a 2 déc")
egal(F7 / 3.9e5 - g, 23.5, 1, "ex7 a mi-masse")
ok((F7 / 3.9e5 - g) / a7 > 3, "ex7 plus que triplé")
egal(F7 / 3.9e5, 33.3, 1, "ex7 F/m")
egal((F7 / 3.9e5 - g) / g, 2.4, 1, "ex7 en g")
sci(80 * (g + a7), 1.3, m="ex7 siège")
egal((g + a7) / g, 1.7, 1, "ex7 rapport")
egal(g + a7, 16.7, 1, "ex7 g+a")
egal(sqrt(80 * g / 0.25), 56.0, 1, "ex8 v_lim")
egal(80 * g, 785, 0, "ex8 frottement")
egal(56.0 * 3.6, 202, 0, "ex8 km/h")
egal(sqrt(80 * g / 30), 5.1, 1, "ex8 v_lim parachute")
egal(sqrt(80 * g / 30) * 3.6, 18, 0, "ex8 parachute km/h")
egal(80 * g / 30 / (2 * g), 1.3, 1, "ex8 hauteur équivalente")
egal(20 ** 2 / 50, 8.0, 1, "ex9 a")
sci(0.70 * 1000 * g, 6.9, m="ex9 Fmax")
egal(sqrt(0.70 * g * 50), 18.5, 1, "ex9 vmax")
egal(sqrt(0.70 * g * 50) * 3.6, 67, 0, "ex9 vmax km/h")
egal(sqrt(0.70 * g * 50) * 3.6 / sqrt(2), 47, 0, "ex9 mouillée")
egal(0.70 * g, 6.87, 2, "ex9 0,70 g")
egal(25 ** 2 / (0.70 * g), 91, 0, "ex9 rayon minimal")
ok(1.2 * 3.0 + 0.80 * 3.0 == 6.0, "ex10 écart")
sci(v11 ** 2 / (2 * 9.7), 7.3, m="ex11 hauteur chute libre")
egal(((6371 + 39) / (6371 + 32)) ** 2 - 1, 0.002, 3, "ex11 variation de g")
T6 = (m * g * sin(al) + 40 + m * 0.50) / cos(be)
egal(T6, 309, 0, "ex12 T au départ")
egal(m * 0.50, 37.5, 1, "ex12 m a")
ok(EXOS.count("```console\n56.0\n```") == 1, "console du programme")

# programme de l'exercice 8 exécuté
blocs_py = re.findall(r"```python\n(.*?)```", EXOS, re.S)
ok(len(blocs_py) == 1, "un seul programme")
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(blocs_py[0], {})
ok(tampon.getvalue().strip() == "56.0", f"sortie du programme : {tampon.getvalue()!r}")

# chaque exercice : questions numérotées = sections du corrigé, chaque section complète
for bloc in EXOS.split("\n===\n"):
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\d+)", bloc).group(1)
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

# =================================================================== reprise du 2026-11-19
# cours : caisse poussée, voiture et remorque, Euler
egal((200 - 120) / 40, 2.0, 1, "cours caisse a")
egal(3200 / 1600, 2.0, 1, "cours attelage a")
egal(400 * 2.0, 800, 0, "cours attelage T")
ok(3200 - 800 == 1200 * 2.0, "cours attelage contrôle voiture")
vb = 0.0
for _ in range(25):
    vb = vb + (9.81 - 2.0 * vb) * 0.1
egal(vb, 4.9, 1, "cours Euler : v après 2,5 s proche de v_lim")
egal(0.010 * 9.81 / 0.020, 4.9, 1, "cours v_lim bille")
# exercice 6, question 7 : remorque
Fm6 = 1200 * (100 / 3.6) / 10 + 500
egal(Fm6 / 1600, 2.40, 2, "ex6 a avec remorque")
egal(400 * Fm6 / 1600, 958, 0, "ex6 T attelage")
egal(1200 * Fm6 / 1600, 2875, 0, "ex6 contrôle voiture")
egal(3833 - 958, 2875, 0, "ex6 contrôle (valeurs écrites)")
egal(Fm6 / 1200, 3.2, 1, "ex6 a sans remorque ni frottement")
egal(3833 / 1500, 2.6, 1, "ex6 erreur fréquente")
# exercice 9, question 7 : virage relevé
from math import atan, degrees  # noqa: E402
tanth = 20 ** 2 / (9.81 * 50)
egal(tanth, 0.82, 2, "ex9 tan theta")
egal(degrees(atan(tanth)), 39, 0, "ex9 theta")
# erreurs fréquentes chiffrées
egal(80 * (1.3e7 - 7.8e5 * 9.81) / 7.8e5, 549, 0, "ex7 R = m a")
egal(1358 / 9.7, 140, 0, "ex11 sans conversion")
egal(3.0 * 2.0, 6.0, 1, "ex4 h = v t (erreur)")
egal(50 * 1.2 + 75 * 0.80, 120, 0, "ex10 somme des normes")

# =================================================================== structure et largeur
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
ok(len(titres) == 12 and len(set(titres)) == 12, "12 titres uniques")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2, f"{types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == 12, "12 Id")
ok("Titre: Résumé : Deuxième loi de Newton" in FICHE, "titre fiche")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi fiche")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp)\b", "fff", s)   # s’affichent sur trois lettres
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
_COURS = (_ICI / 'cours_446.txt').read_text(encoding='utf-8')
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

_ok(abs(FMR.R7 - 1.33e3) < 10 and abs(FMR.R7 / FMR.P7 - 1.7) < 0.02, "ex. 7 : R = 1,3e3 N = 1,7 P (schéma ajouté)")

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
_COURS = (_ICI / 'cours_446.txt').read_text(encoding='utf-8')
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

for _n in ("en3_curling", "en4_ascenseur", "en9_virage"):
    _ok("vec{P}" not in FMR.FIGURES[_n] and "vec{R}" not in FMR.FIGURES[_n] and "vec{a}" not in FMR.FIGURES[_n], "énoncé sans les forces : " + _n)

for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
