# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : fonctions qui en appellent d’autres, variables locales,
tableau de valeurs, balayage ; QCM, DS ; erreurs fréquentes). Les blocs de code sont exécutés ici avec les
valeurs annoncées dans le texte ; verif_notion_de_fonction.py contrôle le reste."""
import contextlib
import io
import random
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_220.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


def codes(texte):
    return [textwrap.dedent(b) for b in re.findall(r"```python\n(.*?)```", texte, re.S)]


def consoles(texte):
    return [b.strip() for b in re.findall(r"```console\n(.*?)```", texte, re.S)]


def executer(*blocs, tirages=None):
    ns = {}
    exec("from random import randint, random\nfrom math import sqrt, pi", ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for b in blocs:
            exec(b, ns)
    if tirages is not None:
        it = iter(tirages)
        ns["randint"] = lambda a, b: next(it)
    return ns, buf.getvalue()


# ---------------- cours : tous les blocs, dans l'ordre, et les sorties console annoncées
C, sortie = executer(*codes(COURS))
ok(C["val_abs"](-7) == 7 and C["val_abs"](4) == 4, "cours : val_abs")
ok(C["aire_carre"](5) == 25 and C["cadre"](3, 5) == 16, "cours : cadre(3, 5) = 16")
ok(C["dans"](3, 0, 10) is True and C["dans"](12, 0, 10) is False, "cours : dans")
ok(C["somme_entiers"](4) == 10 and C["somme_entiers"](100) == 5050, "cours : somme_entiers")
ok(C["balayage"](10) == 1.4 and C["balayage"](100) == 1.41 and 1.41 <= 2 ** 0.5 < 1.42, "cours : balayage")
ok(C["seuil"](1000) == 10 and 2 ** 9 == 512 and 2 ** 10 == 1024, "cours : seuil(1000)")
ok("a" not in C or not callable(C.get("a")), "cours : a est locale à aire_carre")
lignes = [l.strip() for l in sortie.strip().splitlines()]
attendu = "\n".join(consoles(COURS)).splitlines()
ok(lignes == [l.strip() for l in attendu], f"cours : sorties console {lignes} ≠ {attendu}")
random.seed(178)
f1, f2 = C["freq_succes"](0.3, 5000), C["freq_succes"](0.75, 5000)
ok(abs(f1 - 0.3) < 0.03 and abs(f2 - 0.75) < 0.03, "cours : freq_succes")
ok({C["urne"]() for _ in range(500)} == {"rouge", "bleue"} and {C["piece"]() for _ in range(200)} == {0, 1}, "cours : urne et piece")

# ---------------- QCM
b1 = bloc("7209")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b1) == list("abcbcbd"), "QCM : réponses a b c b c b d")
Q, _ = executer(*codes(b1.split("\nÉtapes:")[0]))
ok(Q["f"](3) == 5 and Q["g"](10, 3) == 4 and Q["g"](3, 10) == -17, "QCM Q1-Q2")
ok(Q["h"](5) == 10 and Q["compte"](10) == 3, "QCM Q6-Q7")
ok(2 * (3 - 1) == 4 and 5 + 10 == 15, "QCM : valeurs des erreurs fréquentes")

# ---------------- DS
b2 = bloc("7210")
enonce = codes(b2.split("\nÉtapes:")[0])
X, _ = executer(enonce[0], tirages=[4, 6, 5, 3])
ok(X["partie"]() == 1 and X["partie"]() == 0, "DS Q2 : 4 + 6 gagne, 5 + 3 perd")
issues = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b >= 10]
ok(issues == [(4, 6), (5, 5), (5, 6), (6, 4), (6, 5), (6, 6)] and F(len(issues), 36) == F(1, 6), "DS Q3")
X, _ = executer(enonce[0])
random.seed(2026)
fr = X["frequence"](20000)
ok(abs(fr - 1 / 6) < 0.01, f"DS Q4 : frequence(20000) = {fr}")
corr = [b for b in codes(b2.split("\nÉtapes:")[1]) if "def bilan" in b][0]
X, _ = executer(enonce[0], corr, tirages=[4, 6, 5, 3, 6, 6])
ok(X["bilan"](3) == -3 + 5 + 0 + 5, "DS Q5 : bilan avec tirages imposés")
X, _ = executer(enonce[0], corr)
random.seed(6000)
bi = X["bilan"](6000)
ok(abs(bi - (-1000)) < 250 and 5 * F(1, 6) - 1 == F(-1, 6) and 6000 * F(-1, 6) == -1000, f"DS Q6 : bilan(6000) = {bi}")

# ---------------- erreurs fréquentes (valeurs citées)
ok(3 * 4 + 1 == 13 and 10 + 1 == 11, "1936")
ok(3 * 4 - 1 == 11 and 2 * 5 - 7 == 3, "1937")
y = 1
y = y - 4 * 1
ok(y == -3 and y + 3 == 0 and 1 - 4 + 7 == 4, "1939 Q3-Q4")
ok([0, 10, 50, 0, 10] == [50 if t == 20 else 10 if t % 5 == 0 else 0 for t in (7, 10, 20, 3, 15)]
   and F(4, 20) == F(1, 5), "1943")
try:
    from random import random as rd
    rd < 0.7
    ok(False, "3741 Q2 : TypeError attendue")
except TypeError:
    ok(True, "3741 Q2")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("::: retenir") == 10, "un « À retenir » par exercice")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) <= 10 and EXOS.count("=== DS - ") == 1, "10 exercices au plus, un DS")
ok("stats_des" not in EXOS, "1941 (moyenne et écart type en Python, hors programme 2026) retiré")
retires = (ICI / "exercices_retires.txt").read_text(encoding="utf-8").split()
ok(retires == ["1938", "1941"] and not any(f"Id: {r}\n" in EXOS for r in retires), "exercices retirés")
ok("## III. Fonctions qui en appellent d’autres" in COURS and "## VI. Tableau de valeurs et balayage" in COURS
   and "## VII. Pour aller plus loin : moyenne et écart type" in COURS and "## VIII. Méthodes et erreurs fréquentes" in COURS,
   "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
