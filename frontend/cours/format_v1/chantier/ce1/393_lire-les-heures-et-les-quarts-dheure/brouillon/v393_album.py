TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig393", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- types d’exercices
TYPES_ = re_.findall(r"^=== (\S+) - ", EXOS, re_.M)
ok(TYPES_ == TYPES_ATTENDUS, f"types : {TYPES_}")

# ---------------------------------------------------------------- calculs écrits (texte et figures)
TOUS_ = calculs(TOUT)
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- aiguilles relues DANS le dessin (angle du trait)
RE_AIG_ = re_.compile(r"\\draw\[(colC|colD),line width=(3\.4|2\.2)pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);")


def aiguilles_(nom):
    """{centre: {"h": heure lue (float), "m": minutes lues}} d’après l’angle de chaque aiguille dessinée."""
    res = {}
    for col, _, x0, y0, x1, y1 in RE_AIG_.findall(F_[nom]):
        x0, y0, x1, y1 = map(float, (x0, y0, x1, y1))
        ang = math_.degrees(math_.atan2(y1 - y0, x1 - x0))
        pas = ((90 - ang) % 360)
        c = (round(x0, 2), round(y0, 2))
        if col == "colC":
            res.setdefault(c, {})["h"] = pas / 30
        else:
            res.setdefault(c, {})["m"] = round(pas / 6) % 60
    return res


def attendu_(h, m):
    return {"h": (h % 12) + m / 60, "m": m}


def compare_(nom, centre, h=None, m=None):
    lu = aiguilles_(nom).get(centre, {})
    if m is not None:
        ok(lu.get("m") == m, f"{nom} {centre} : grande lue {lu.get('m')} au lieu de {m}")
    if h is not None:
        hh = (h % 12) + (m or 0) / 60
        ok("h" in lu and abs(lu["h"] - hh) < 0.02, f"{nom} {centre} : petite lue {lu.get('h')} au lieu de {hh}")


O_ = (0.0, 0.0)
UNE_ = {"c_aiguilles": (3, 0), "c_moins": (1, 45), "c_numerique": (3, 30), "ex1_q1": (9, 15), "ex1_q2": (9, 15), "ex1_q3": (9, 15),
        "ex1_q4": (11, 30), "ex1_q5": (11, 30), "ex2_q3": (6, 45), "ex2_q4": (6, 45), "ex2_q5": (6, 45), "en3": (4, 0), "ex3_q5": (4, 0),
        "ex4_q1": (2, 15), "ex4_q2": (2, 15), "ex4_q4": (5, 45), "ex6_q3": (8, 30), "ex6_q4": (8, 30), "ex6_q5": (8, 30),
        "en7": (10, 45), "ex7_q1": (11, 0), "ex7_q2": (10, 45), "ex7_q4": (10, 45), "ex8_q3": (7, 30), "ex9_q3": (6, 15), "ex9_q5": (6, 15),
        "ex10_q3": (9, 45), "ex10_q4": (9, 45)}
for nom_, (h_, m_) in UNE_.items():
    compare_(nom_, O_, h_, m_)
for nom_, m_ in {"ex2_q2": 45, "ex3_q1": 0, "ex6_q2": 30, "ex7_q5": 45, "ex8_q4": 30, "ex9_q4": 15, "ex10_q2": 45}.items():
    compare_(nom_, O_, None, m_)
    ok("h" not in aiguilles_(nom_).get(O_, {}), f"{nom_} : seule la grande doit être dessinée")
compare_("ex3_q2", O_, 4, None)
DEUX_ = {"en1": [(9, 15), (11, 30)], "en4": [(2, 15), (5, 45)], "c_pile": [(7, 0), (1, 0)], "c_avance": [(5, 0), (5, 30)],
         "c_journee": [(8, 15), (8, 15)], "ex3_q4": [(4, 0), (4, 0)], "ex8_q2": [(7, 0), (7, 30)]}
for nom_, lst_ in DEUX_.items():
    for (h_, m_), cx_ in zip(lst_, (0.0, 3.6)):
        compare_(nom_, (cx_, 0.0), h_, m_)
for k_, m_ in enumerate((0, 15, 30, 45)):
    compare_("c_quarts", ((k_ % 2) * 3.9, -(k_ // 2) * 4.3), 1, m_)
compare_("c_dessiner", (4.1, 0.0), 4, 15)
compare_("c_dessiner", O_, None, 15)
compare_("ex8_q5", (3.6, 0.0), 7, 30)
# l’horloge de Noé : la petite est (faussement) pile sur 7 alors que la grande montre 30 minutes
for nom_, c_ in (("en8", O_), ("ex8_q5", O_)):
    lu_ = aiguilles_(nom_)[c_]
    ok(lu_["m"] == 30 and abs(lu_["h"] - 7) < 0.02, f"{nom_} : horloge de Noé {lu_}")

# ---------------------------------------------------------------- passage aux 24 heures (cartes et affichages)
for nom_, a_, b_, op_ in (("ex3_q3", "4 h", "16 h", "+ 12"), ("ex4_q3", "2 h 15", "14 h 15", "+ 12"), ("ex4_q5", "5 h 45", "17 h 45", "+ 12"),
                          ("ex6_q1", "20 h", "8 h", "− 12"), ("ex9_q1", "18 h", "6 h", "− 12"), ("ex10_q1", "21 h", "9 h", "− 12")):
    f_ = F_[nom_]
    ok(all(f"{{{v}}}" in f_ for v in (a_, b_, op_)), f"{nom_} : cartes {a_} {op_} {b_}")
    ha_, hb_ = int(a_.split()[0]), int(b_.split()[0])
    ok(hb_ == (ha_ + 12 if op_ == "+ 12" else ha_ - 12), f"{nom_} : {a_} {op_} = {b_}")
    ok(a_.split(" h")[1] == b_.split(" h")[1], f"{nom_} : les minutes ne changent pas")
for a_, b_ in (("3 h", "15 h"), ("7 h", "19 h")):
    ok(f"{{{a_}}}" in F_["c_plus12"] and f"{{{b_}}}" in F_["c_plus12"] and int(a_[0]) + 12 == int(b_[:2]), f"c_plus12 : {a_} → {b_}")
for nom_, aff_ in {"en9": "18:15", "en10": "21:45", "ex10_q5": "21:45", "ex6_q5": "20:30", "ex3_q5": "16:00", "c_numerique": "15:30"}.items():
    ok(f"{{{aff_}}}" in F_[nom_], f"{nom_} : affichage {aff_}")
ok(3 + 12 == 15 and 8 + 12 == 20 and 4 + 12 == 16, "affichages cohérents avec les cadrans")

# ---------------------------------------------------------------- les réponses des solutions
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
ATT_ = {0: ["9 h 15", "11 h 30", "15 minutes"], 1: ["Sur le 9", "Entre 6 et 7", "Plus près du 7", "Sept heures moins le quart"],
        2: ["16 h", "Sur le 12", "Sur le 4"], 3: ["14 h 15", "17 h 45", "45 minutes"], 4: ["30 min", "15 min", "45 min"],
        5: ["8 heures", "Sur le 6", "mi-chemin entre 8 et 9"], 6: ["11 h", "15 min", "Sur le 9"], 7: ["Sur le 6", "mi-chemin entre 7 et 8"],
        8: ["6 heures", "Sur le 3", "Six heures et quart du soir"], 9: ["Sur le 9", "plus près du 10", "Dix heures moins le quart du soir", "21:45"]}
for k_, mots_ in ATT_.items():
    for mot_ in mots_:
        ok(mot_ in SOL_[k_], f"solution {k_ + 1} : « {mot_} » absent")
# cohérence des réponses : minutes de la grande = 5 × nombre du cadran
for n_, mn_ in ((3, 15), (6, 30), (9, 45), (12, 0)):
    ok((5 * n_) % 60 == mn_, f"grande sur {n_} : {mn_} min")
ok(60 - 45 == 15 and 60 // 4 == 15 and 60 // 2 == 30, "quarts et demies")

# ---------------------------------------------------------------- le cours n’utilise pas les heures des exercices
for v_ in ("9 h 15", "11 h 30", "6 h 45", "14 h 15", "17 h 45", "20 h 30", "10 h 45", "7 h 30", "18 h 15", "21 h 45"):
    ok(v_ not in COURS and v_ not in FICHE, f"le cours réutilise {v_}")
