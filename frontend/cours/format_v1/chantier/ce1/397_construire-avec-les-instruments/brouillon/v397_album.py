TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig397", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)


def ang_(S, A, B):
    u = (A[0] - S[0], A[1] - S[1])
    v = (B[0] - S[0], B[1] - S[1])
    return math_.degrees(math_.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / (math_.hypot(*u) * math_.hypot(*v))))))


def rect_ok_(pts, L, l, nom):
    A, B, C, D = pts
    ok(abs(math_.dist(A, B) - L) < 1e-9 and abs(math_.dist(C, D) - L) < 1e-9, f"{nom} : côtés de {L} cm")
    ok(abs(math_.dist(B, C) - l) < 1e-9 and abs(math_.dist(D, A) - l) < 1e-9, f"{nom} : côtés de {l} cm")
    for k in range(4):
        ok(abs(ang_(pts[k], pts[k - 1], pts[(k + 1) % 4]) - 90) < 1e-6, f"{nom} : angle droit en {'ABCD'[k]}")


# ---------------------------------------------------------------- constructions en vraie grandeur
rect_ok_((FM.A0, FM.B0, FM.C0, FM.D0), 6, 3, "cours 6 × 3")
rect_ok_((FM.A2, FM.B2, FM.C2, FM.D2), 5, 3, "5201 : 5 × 3")
rect_ok_((FM.A3, FM.B3, FM.C3, FM.D3), 4, 2, "5202 : 4 × 2")
rect_ok_((FM.A5, FM.B5, FM.C5, FM.D5), 3, 3, "5204 : carré de 3")
rect_ok_((FM.A7, FM.B7, FM.C7, FM.D7), 6, 2, "5206 : 6 × 2")
rect_ok_((FM.A9, FM.B9, FM.C9, FM.D9), 5, 2, "5208 : 5 × 2")
rect_ok_((FM.A10, FM.B10, FM.C10, FM.D10), 4, 4, "6464 : carré de 4")
ok(math_.dist(FM.A4, FM.B4) == 4 and math_.dist(FM.A4, FM.C4) == 3 and abs(ang_(FM.A4, FM.B4, FM.C4) - 90) < 1e-9, "5203 : triangle 4 × 3 rectangle en A")
ok(math_.dist(FM.TA0, FM.TB0) == 5 and math_.dist(FM.TA0, FM.TC0) == 2 and abs(ang_(FM.TA0, FM.TB0, FM.TC0) - 90) < 1e-9, "cours : triangle 5 × 2")
ok(math_.dist(FM.B10, FM.C10f) == 3 and math_.dist(FM.B10, FM.C10) == 4, "6464 : le faux C est à 3 cm, le vrai à 4 cm")
# le cercle de centre A passant par D (5206) : rayon AD = 2
ok("circle (2.0)" in F_["ex7_q5"] and math_.dist(FM.A7, FM.D7) == 2, "5206 : cercle de rayon AD = 2 cm")
ok("circle (1.5)" in F_["c_cercle"] and math_.dist(FM.RA, FM.RD) == 1.5, "cours : cercle de rayon AD")

# ---------------------------------------------------------------- quadrillages : déplacements en carreaux
P1 = FM.P1
car = FM.CAR
ok(round((P1[1][0] - P1[0][0]) / car) == 2 and round((P1[1][1] - P1[0][1]) / car) == 2, "5200 : A → B = 2 à droite, 2 en haut")
ok(round((P1[2][0] - P1[1][0]) / car) == 2 and round((P1[2][1] - P1[1][1]) / car) == -2, "5200 : B → C = 2 à droite, 2 en bas")
c_ = [math_.dist(P1[k], P1[(k + 1) % 4]) for k in range(4)]
ok(max(c_) - min(c_) < 1e-9 and all(abs(ang_(P1[k], P1[k - 1], P1[(k + 1) % 4]) - 90) < 1e-6 for k in range(4)), "5200 : c’est un carré")
ok(round((FM.TB6[0] - FM.TA6[0]) / car) == 4 and FM.TB6[1] == FM.TA6[1], "5205 : A → B = 4 carreaux")
ok(round((FM.TC6[1] - FM.TA6[1]) / car) == 3 and FM.TC6[0] == FM.TA6[0], "5205 : A → C = 3 carreaux")
ok(round((FM.TB6b[0] - FM.TA6b[0]) / car) == 4 and round((FM.TC6b[1] - FM.TA6b[1]) / car) == 3, "5205 : copie identique")
for nom_, nb_ in (("ex1_q1", ("{2}", "{2}")), ("ex1_q2", ("{2}",)), ("ex6_q3", ("{4}",))):
    for m_ in nb_:
        ok(m_ in F_[nom_], f"{nom_} : déplacement {m_} écrit")
# Lina : 4 côtés égaux
L8 = FM.L8
c8 = [math_.dist(L8[k], L8[(k + 1) % 4]) for k in range(4)]
ok(max(c8) - min(c8) < 0.05, f"5207 : 4 côtés égaux {c8}")

# ---------------------------------------------------------------- longueurs écrites
for nom_, mots_ in {"ex2_q1": ["{5 cm}"], "ex2_q2": ["{3 cm}"], "ex2_q3": ["{3 cm}"], "ex3_q2": ["{2 cm}"], "ex3_q3": ["{4 cm}"],
                    "ex4_q3": ["{3 cm}"], "ex7_q4": ["{2 cm}"], "ex10_q1": ["{4 cm}"], "ex10_q5": ["{3 cm}"]}.items():
    for m_ in mots_:
        ok(m_ in F_[nom_], f"{nom_} : {m_} absent")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["2 carreaux à droite et 2 vers le haut", "2 vers le bas"], 1: ["AB de 5 cm", "AD de 3 cm"], 2: ["2 cm.", "4 cm."],
                  5: ["4 carreaux.", "3 carreaux."], 6: ["6 cm, 2 cm, 6 cm et 2 cm", "2 cm, de A jusqu’à D"], 9: ["4 cm.", "et non 3 cm"]}.items():
    for m_ in mots_:
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
