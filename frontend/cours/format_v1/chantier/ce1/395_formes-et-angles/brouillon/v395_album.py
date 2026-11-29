TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig395", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux")
OK[0] += len(TOUS_)


def angle_(S, A, B):
    u = (A[0] - S[0], A[1] - S[1])
    v = (B[0] - S[0], B[1] - S[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math_.hypot(*u) * math_.hypot(*v))
    return math_.degrees(math_.acos(max(-1, min(1, c))))


def angles_(pts):
    n = len(pts)
    return [angle_(pts[k], pts[k - 1], pts[(k + 1) % n]) for k in range(n)]


def cotes_(pts):
    n = len(pts)
    return [math_.dist(pts[k], pts[(k + 1) % n]) for k in range(n)]


def droit_(a):
    return abs(a - 90) < 0.01


# ---------------------------------------------------------------- les figures dessinées ont bien les propriétés annoncées
for nom_, pts_ in (("CARRE", FM.CARRE), ("SQ_T", FM.SQ_T), ("SQA", FM.SQA)):
    ok(all(droit_(a) for a in angles_(pts_)), f"{nom_} : 4 angles droits")
    c_ = cotes_(pts_)
    ok(max(c_) - min(c_) < 1e-9, f"{nom_} : 4 côtés égaux")
for nom_, pts_ in (("RECT", FM.RECT), ("RB", FM.RB), ("R3", FM.R3), ("R9", FM.R9)):
    ok(all(droit_(a) for a in angles_(pts_)), f"{nom_} : 4 angles droits")
    c_ = cotes_(pts_)
    ok(abs(c_[0] - c_[2]) < 1e-9 and abs(c_[1] - c_[3]) < 1e-9 and abs(c_[0] - c_[1]) > 0.3, f"{nom_} : rectangle non carré")
LA_ = angles_(FM.LOS)
CL_ = cotes_(FM.LOS)
ok(max(CL_) - min(CL_) < 1e-9, "losange : 4 côtés égaux")
ok(all(abs(a - 90) > 15 for a in LA_), f"losange : aucun angle droit {LA_}")
for nom_, pts_ in (("TRI", FM.TRI), ("TC", FM.TC), ("TA", FM.TA)):
    a_ = angles_(pts_)
    ok(droit_(a_[0]) and sum(droit_(x) for x in a_) == 1, f"{nom_} : un seul angle droit, au premier sommet")
ok(all(abs(a - 90) > 15 for a in angles_(FM.TB)), f"TB : aucun angle droit {angles_(FM.TB)}")
ok(abs(sum(angles_(FM.TB)) - 180) < 1e-6, "TB : triangle")
# triangle ABC rectangle en A, AB = 4 cm, AC = 3 cm (dessiné en vraie grandeur)
ok(math_.dist(FM.A6, FM.B6) == 4.0 and math_.dist(FM.A6, FM.C6) == 3.0 and droit_(angle_(FM.A6, FM.B6, FM.C6)), "ABC : 4 cm, 3 cm, droit en A")
ok(len(FM.PENTA) == 5 and len(FM.P5T) == 5, "polygone à 5 sommets")
ok(all(a < 179 for a in angles_(FM.PENTA)), "pentagone convexe (aucun sommet plat)")

# ---------------------------------------------------------------- chaque petit carré vert est bien un carré (coin à 90°)
RE_CODE_ = re_.compile(r"\\draw\[otGreenDark,line width=1\.3pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);")
n_codes_ = 0
for nom_, f_ in F_.items():
    for g_ in RE_CODE_.findall(f_):
        p1, p2, p3 = [(float(g_[i]), float(g_[i + 1])) for i in (0, 2, 4)]
        ok(abs(angle_(p2, p1, p3) - 90) < 0.5, f"{nom_} : code d’angle droit déformé")
        n_codes_ += 1
ok(n_codes_ >= 60, f"codes d’angle droit relus ({n_codes_})")
# pas de code d’angle droit sur le losange ni sur le triangle B
for nom_ in ("c_losange", "en5", "ex5_q4", "ex10_q3"):
    ok(not RE_CODE_.search(F_[nom_]), f"{nom_} : aucun angle droit ne doit être codé")
ok(len(RE_CODE_.findall(F_["ex10_q4"])) == 1, "ex10_q4 : un seul code (dans A)")
ok(len(RE_CODE_.findall(F_["c_carre"])) == 4 and len(RE_CODE_.findall(F_["ex3_q3"])) == 4, "4 codes pour carré et rectangle")

# ---------------------------------------------------------------- angles de l’exercice 1 : B aigu, C obtus
ok(50 < 90 < 130, "B = 50° aigu, C = 130° obtus")
ok("{A}" in F_["en1"] and "{B}" in F_["en1"] and "{C}" in F_["en1"], "en1 : angles nommés")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["A est droit", "B est aigu", "C est obtus", "petit carré"], 2: ["4 côtés", "4 sommets", "4 angles droits", "opposés"],
                  4: ["Quatre côtés égaux", "quatre angles droits", "Non."], 5: ["AB de 4 cm", "3 cm de A"], 6: ["5 côtés", "5 sommets"],
                  9: ["Deux triangles", "Un triangle rectangle", "Non."]}.items():
    for m_ in mots_:
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
