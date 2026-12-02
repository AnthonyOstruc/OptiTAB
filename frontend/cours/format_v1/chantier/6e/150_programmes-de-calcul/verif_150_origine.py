# -*- coding: utf-8 -*-
"""Vérifications de la notion 150 (6e : Programmes de calcul) — calculs exacts (fractions).

    python verif_150.py
"""
import importlib.util
import re
from fractions import Fraction as Fr
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fig150", ICI / "figures" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
D = fig.DONNEES
ap, rem = fig.appliquer, fig.remonter

ok = 0
echecs = []


def verifie(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        echecs.append(msg)


def res(n, prog):
    return ap(n, prog)[-1]


# cours
pc = [("x", 3), ("+", 5), ("x", 2)]
verifie(ap(4, pc) == [4, 12, 17, 34] and res(Fr("2.5"), pc) == 25, "cours : programme du I")
p2 = [("x", 2), ("-", 1)]
verifie([res(x, p2) for x in (1, 3, Fr("4.5"), 10)] == [1, 5, 8, 19], "cours : tableau")
verifie((5 + 3) * 2 == 16 and 5 * 2 + 3 == 13 and 4 * 3 + 5 * 2 == 22, "cours : parenthèses")
verifie((6 + 2) * 5 == 40 and 6 * 5 + 2 == 32 and 40 - 32 == 10 - 2, "cours : ordre")
verifie(ap(5, D["P_COURS_REM"])[-1] == 51 and rem(51, D["P_COURS_REM"])[-1] == 5, "cours : remonter 51 → 5")
verifie(Fr(51, 2) - 7 == Fr("18.5"), "cours : erreur d'ordre")
verifie((11 + 4) * 2 == 30, "cours : barres")
verifie(2 * 3 + 5 == 11 and 4 * 3 + 5 == 17 and (26 - 5) / 3 == 7, "cours : location")

# 3822
p = [("x", 4), ("-", 3), ("x", 2)]
verifie(ap(5, p) == [5, 20, 17, 34] and res(1, p) == 2 and res(Fr("2.5"), p) == 14, "3822 : applications")
verifie(rem(0, p)[-1] == Fr(3, 4) and res(Fr(3, 4), p) == 0, "3822 : obtenir 0")
# 3823
A = [("+", 4), ("x", 5)]
B = [("x", 5), ("+", 4)]
for n in (0, Fr("1.5"), 3, 10):
    verifie(res(n, A) - res(n, B) == 16, "3823 : écart 16 pour %s" % n)
verifie(res(3, A) == 35 and res(3, B) == 19 and res(Fr("1.5"), A) == Fr("27.5") and res(Fr("1.5"), B) == Fr("11.5"), "3823 : valeurs")
# 3825
p = [("x", 2), ("-", 3)]
verifie([res(x, p) for x in (2, 5, Fr("7.5"), 10, 20)] == [1, 7, 12, 17, 37], "3825 : tableau")
verifie(rem(9, p)[-1] == 6 and rem(0, p)[-1] == Fr(3, 2), "3825 : remonter")
# 3824
verifie(D["ex3824"] == ["15", "30", "36", "9"] and rem(7, D["P24"])[-1] == 5, "3824")
# 3826
pa = D["P26_A"]
verifie(res(4, pa) == 10 and res(6, pa) == 13 and res(10, pa) == 19, "3826 : +8")
pb = [("x", 3), ("x", Fr(5, 3)), (":", 2)]
verifie(res(4, pb) == 10 and res(6, pb) == 15, "3826 : la proposition d'Inès échoue avec 6")
# 3828
for n in (5, 8, Fr("2.5"), 0, 100):
    verifie(res(n, D["P28"]) == n, "3828 : invariant %s" % n)
p = [("+", 6), ("x", 2), ("-", 6), (":", 2)]
verifie(all(res(n, p) == n + 3 for n in (5, 8, 0)), "3828 : variante + 3")
# 3829
verifie((5 * 4 - 1, (5 + 3) * 2, 5 * 2 + 3, (5 - 1) * 4) == (19, 16, 13, 16) and (6 + 3) * 2 == 18 and (6 - 1) * 4 == 20
        and (5 + 3) * 2 - 5 == 11, "3829")
# 3827
taxiA = lambda k: Fr(k) * Fr(3, 2) + 3
taxiB = lambda k: Fr(k) * 2
verifie(taxiA(4) == 9 and taxiA(10) == 18 and (24 - 3) / Fr(3, 2) == 14, "3827 : A")
verifie(taxiB(4) == 8 and taxiB(10) == 20 and taxiA(6) == taxiB(6) == 12 and taxiA(5) == Fr("10.5") and taxiA(7) == Fr("13.5"), "3827 : B")
# 3831
verifie(D["ex3831"] == ["9", "27", "35", "7"] and res(7, D["P31"]) == 9 and res(4, D["P31"]) == 4, "3831")
verifie(round(float((Fr("29.4") * 5 - 8) / 3), 1) == 46.3, "3831 : erreur de Léa")
# 3842
A = [("x", 2), ("+", 7)]
B = [("+", 2), ("x", 3)]
verifie([res(n, A) for n in range(5)] == [7, 9, 11, 13, 15] and [res(n, B) for n in range(5)] == [6, 9, 12, 15, 18], "3842 : tableau")
verifie(res(Fr(1, 2), A) == 8 and res(Fr(1, 2), B) == Fr("7.5"), "3842 : 0,5")

# textes
ex = (ICI / "exercices.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " ")
blocs = [x for x in ex.split("\n===\n") if "Énoncé:" in x]
verifie(len(blocs) == 10, "10 exercices")
ids = re.findall(r"^Id: (\d+)$", ex, re.M)
verifie(ids == ["3822", "3823", "3825", "3824", "3826", "3828", "3829", "3827", "3831", "3842"], "Id dans l'ordre")
ret = re.findall(r"^(\d+)", (ICI / "exercices_retires.txt").read_text(encoding="utf-8").replace("\u00a0", " ").replace("\u202f", " "), re.M)
verifie(len(ret) == 11 and not set(ret) & set(ids), "11 retirés, disjoints")
verifie("brevet" not in ex.lower() and "priorit" not in ex.lower(), "ni brevet ni priorités (5e)")
verifie(set(re.findall(r"^=== (\w+)", ex, re.M)) <= {"Découverte", "Entraînement", "Problème", "Synthèse"}, "types")

print(f"verif_150 : {ok} contrôles réussis, {len(echecs)} échec(s)")
for m in echecs:
    print("  ÉCHEC :", m)
raise SystemExit(1 if echecs else 0)
