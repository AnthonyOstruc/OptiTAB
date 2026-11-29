TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig384", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- barres : grand, petit, écart cohérents ; longueurs dans le bon ordre
CASE_ = re_.compile(r"rectangle \(([-\d.]+),([-\d.]+)\);\n\\node\[moy,text=(?:otNavy|otGreenDark|otMuted),anchor=center\][^{]*\{([^{}]*)\};")
DUOS_ = {"c_barres": (150, 120), "c_ecart": (150, 120), "c_plus": (90, 75), "c_moins": (90, 75), "c_egal": (64, 64), "c_change": (150, 125),
         "en6": (125, 125), "ex6_q1": (125, 125), "ex6_q5": (130, 125), "ex8_q1": (63, 54), "ex8_q5": (63, 59)}
for k_, (g_, p_) in {1: (153, 125), 2: (238, 196), 3: (221, 175), 4: (304, 226), 5: (140, 95), 7: (50, 38), 9: (240, 185), 10: (103, 86)}.items():
    for q_ in ("en", "q1", "q2"):
        if not (k_ == 9 and q_ == "q2"):
            DUOS_[f"en{k_}" if q_ == "en" else f"ex{k_}_{q_}"] = (g_, p_)
    DUOS_[f"ex{k_}_q5"] = (g_, p_ + 5)
n_duo_ = 0
for nom_, (g_, p_) in DUOS_.items():
    f_ = F_[nom_]
    vals_ = re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark|otMuted),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};", f_)
    lus_ = [v[2].replace(" cm", "").replace(" €", "") for v in vals_]
    att_ = [str(g_), str(p_)] + ([str(g_ - p_)] if g_ > p_ else [])
    ok(len(lus_) >= len(att_) and all(a == b or a == "?" for a, b in zip(lus_, att_)), f"{nom_} : barres {lus_} ≠ {att_}")
    ok(lus_[:len(att_)].count("?") <= 1, f"{nom_} : un seul « ? »")
    xs_ = [float(x) for x in re_.findall(r"\) rectangle \(([-\d.]+),", f_)]
    ok(xs_ and abs(xs_[0] - FM.W) < 0.01, f"{nom_} : barre du grand")
    if g_ > p_:
        ok(len(xs_) >= 2 and xs_[1] < FM.W - 1.0, f"{nom_} : la petite barre est plus courte")
    else:
        ok(len(xs_) >= 2 and abs(xs_[1] - FM.W) < 0.01, f"{nom_} : barres égales")
    n_duo_ += 1
ok(n_duo_ >= 35, f"duos relus ({n_duo_})")
for k_, (g_, p_) in {1: (153, 125), 2: (238, 196), 3: (221, 175), 4: (304, 226), 5: (140, 95), 7: (50, 38), 9: (240, 185), 10: (103, 86)}.items():
    ok(f"écart {g_ - p_ - 5}" in F_[f"ex{k_}_q5"] and f"{g_ - p_ - 5}" in EXOS, f"ex{k_} Q5 : écart diminué de 5")


# ---------------------------------------------------------------- opérations posées
def vert_(nom):
    return "".join(re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d)\}", F_[nom]))[::-1]


POSEES_ = {"c_ecart_pose": 30, "c_plus_pose": 90, "c_moins_pose": 75, "c_verifier": 150, "ex1_q3": 153, "ex1_q4": 28, "ex2_q3": 42, "ex2_q4": 238,
           "ex3_q3": 221, "ex3_q4": 46, "ex4_q3": 226, "ex4_q4": 304, "ex5_q3": 45, "ex5_q4": 140, "ex7_q3": 50, "ex7_q4": 12, "ex8_q3": 54,
           "ex8_q4": 63, "ex9_q3": 55, "ex9_q4": 240, "ex10_q3": 17, "ex10_q4": 103}
for nom_, r_ in POSEES_.items():
    ok(vert_(nom_).lstrip("0") == str(r_), f"{nom_} : résultat posé {vert_(nom_)} ≠ {r_}")
ok(63 + 9 == 72 and 63 - 9 == 54 and "pas 72" in F_["ex8_q3"], "5090 : l’erreur de Lina")
ok(125 - 125 == 0 and 130 - 125 == 5, "5088")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
for v_ in ("150", "120", "75", "90", "64"):
    ok(v_ not in re_.findall(r"\d+", EXOS), f"le cours réutilise {v_}")
