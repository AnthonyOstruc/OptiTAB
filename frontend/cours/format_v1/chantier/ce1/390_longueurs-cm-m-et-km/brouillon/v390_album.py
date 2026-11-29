TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig390", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 20, f"calculs relus ({len(TOUS_)})")
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))
ok(len(calculs(TXT_FIG_)) >= 15, f"calculs des figures ({len(calculs(TXT_FIG_))})")

# ---------------------------------------------------------------- conversions écrites : « x m (et y cm) = z cm »
PLAT_ = (TOUT + " ; " + TXT_FIG_).replace("**", "").replace("\u00a0", "")
for m_, c_, z_ in re_.findall(r"(\d+) m et (\d+) cm (?:=|égale|font) (\d+) cm", PLAT_):
    ok(100 * int(m_) + int(c_) == int(z_), f"conversion fausse : {m_} m et {c_} cm = {z_} cm")
for m_, z_ in re_.findall(r"(?<![\d,])(\d+) m = (\d+) cm", PLAT_):
    ok(100 * int(m_) == int(z_), f"conversion fausse : {m_} m = {z_} cm")
ok("1 km = 1000 m" in PLAT_ and "1 m = 100 cm" in PLAT_, "relations m / cm / km")


# ---------------------------------------------------------------- règles : segment de a à b, longueur b − a
def segment_(nom):
    """Extrémités du segment bleu (en graduations) lues sur la figure."""
    m = re_.search(r"\\draw\[otNavy,line width=2\.2pt\] \(([-\d.]+),[-\d.]+\) -- \(([-\d.]+),", F_[nom])
    return (round(float(m.group(1)) / FM.U, 2), round(float(m.group(2)) / FM.U, 2)) if m else None


for nom_, (a_, b_) in {"en1": (1, 8), "ex1_q4": (1, 8), "ex3_q3": (0, 8), "ex3_q4": (0, 8), "ex6_q3": (0, 6.5), "ex6_q4": (0, 5), "en10": (2, 9),
                       "ex10_q2": (2, 9), "c_regle": (0, 6), "c_decale": (2, 8)}.items():
    ok(segment_(nom_) == (a_, b_), f"{nom_} : segment {segment_(nom_)} ≠ {(a_, b_)}")
for nom_, (a_, b_) in {"ex1_q4": (1, 8), "ex10_q2": (2, 9), "c_decale": (2, 8), "ex3_q4": (0, 8)}.items():
    ok(F_[nom_].count("\\fill[otGreenDark!18]") == b_ - a_, f"{nom_} : {b_ - a_} centimètres comptés")
ok(6 < 6.5 < 7, "5142 : segment entre 6 et 7")

# ---------------------------------------------------------------- bandes de mètres
for nom_, (m_, c_) in {"ex4_q1": (2, 0), "ex4_q2": (1, 47), "ex4_q3": (3, 0), "ex4_q4": (3, 5), "ex5_q2": (1, 8), "ex10_q3": (1, 25),
                       "c_convertir": (4, 0), "c_m_cm": (1, 30), "ex2_q4": (2, 0)}.items():
    f_ = F_[nom_]
    ok(f_.count("{1 m}") == m_ and (c_ == 0 or f"{{{c_} cm}}" in f_), f"{nom_} : {m_} m et {c_} cm dessinés")
    ok(f"{100 * m_ + c_} cm" in f_, f"{nom_} : total {100 * m_ + c_} cm écrit")

# ---------------------------------------------------------------- trajets et barres
ok("{450 m}" in F_["en8"] and "{350 m}" in F_["en8"] and 450 + 350 == 800 and 1000 - 800 == 200, "5144 : trajet")
ok(136 - 48 == 88 and 125 - 7 == 118 and 108 - 98 == 10, "problèmes")
for v_ in ("130 cm", "400 cm", "600 m"):
    ok(v_ not in EXOS, f"le cours réutilise {v_}")
