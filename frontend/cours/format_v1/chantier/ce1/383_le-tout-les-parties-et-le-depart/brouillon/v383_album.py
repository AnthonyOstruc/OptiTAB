TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig383", ICI / "figures" / "figures.py")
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


# ---------------------------------------------------------------- schémas en barres : le tout = somme des parties
def barres_(nom):
    """Valeurs écrites dans les cases (barre du haut puis parties), « ? » compris, dans l’ordre du dessin."""
    return re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark|otMuted),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]+)\};", F_[nom])


SCHEMAS_ = {  # nom : (tout, parties)
    "c_tout": (480, [230, 250]), "c_somme": (281, [156, 125]), "c_retrait_barre": (115, [75, 40]), "c_ajout_barre": (210, [180, 30]),
    "c_changement": (90, [64, 26]),
}
for k_, tp_ in {1: (360, [145, 215]), 2: (412, [238, 174]), 3: (500, [367, 133]), 6: (125, [89, 36])}.items():
    for q_ in ("en", "q1", "q2"):
        SCHEMAS_[f"en{k_}" if q_ == "en" else f"ex{k_}_{q_}"] = tp_
for k_, tp_ in {4: (243, [186, 57]), 5: (302, [254, 48]), 8: (510, [384, 126]), 10: (340, [305, 35])}.items():
    SCHEMAS_[f"ex{k_}_q2"] = tp_
for nom_, (tout_, parts_) in SCHEMAS_.items():
    ok(tout_ == sum(parts_), f"{nom_} : données {tout_} ≠ {parts_}")
    cases_ = [c[2] for c in barres_(nom_)]
    attendu_ = [str(tout_)] + [str(p) for p in parts_]
    ok(len(cases_) >= 3 and all(c == a or c == "?" or c.startswith(a + " ") for c, a in zip(cases_[:3], attendu_)),
       f"{nom_} : cases {cases_[:3]} ≠ {attendu_}")
    ok(cases_[:3].count("?") <= 1, f"{nom_} : un seul « ? »")
    ys_ = sorted({round(float(c[1]), 2) for c in barres_(nom_)[:3]}, reverse=True)
    ok(len(ys_) == 2, f"{nom_} : deux étages de barres")

# ---------------------------------------------------------------- opérations posées : résultat (chiffres verts) = calcul
def vert_(nom):
    return "".join(re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d)\}", F_[nom]))[::-1]


POSEES_ = {"c_calcul": 250, "c_somme_posee": 281, "c_verifier": 115, "ex1_q3": 215, "ex1_q4": 360, "ex2_q3": 412, "ex2_q4": 238,
           "ex3_q3": 133, "ex3_q4": 500, "ex4_q3": 243, "ex5_q3": 254, "ex6_q3": 36, "ex6_q4": 125, "ex7_q2": 363, "ex7_q5": 363,
           "ex8_q3": 510, "ex9_q3": 165, "ex10_q3": 305}
for nom_, r_ in POSEES_.items():
    ok(vert_(nom_) == str(r_), f"{nom_} : résultat posé {vert_(nom_)} ≠ {r_}")

# ---------------------------------------------------------------- histoires sur une droite : départ, bond, arrivée
HIST_ = {"c_retrait": (115, -40), "c_ajout": (180, 30), "ex1_q5": (215, -10), "ex2_q5": (412, 8), "ex3_q5": (133, -20), "ex6_q5": (89, -10),
         "ex9_q1": (165, -25), "ex9_q4": (165, -25), "ex9_q5": (165, -30)}
for k_, (d_, c_, c5_) in {4: (243, -57, -50), 5: (254, 48, 50), 8: (510, -126, -100), 10: (305, 35, 40)}.items():
    HIST_.update({f"en{k_}": (d_, c_), f"ex{k_}_q1": (d_, c_), f"ex{k_}_q4": (d_, c_), f"ex{k_}_q5": (d_, c5_)})
for nom_, (d_, c_) in HIST_.items():
    f_ = F_[nom_]
    txt_ = f"{{+{c_}}}" if c_ > 0 else f"{{−{-c_}}}"
    ok(txt_ in f_, f"{nom_} : bond {txt_}")
    nombres_ = set(re_.findall(r"\{(\d+)\}", f_))
    ok(str(d_ + c_) in nombres_ or str(d_) in nombres_, f"{nom_} : nombres {nombres_}")
    if nom_.startswith("en") or nom_.endswith("_q1") or nom_ in ("c_retrait", "c_ajout"):
        ok(str(d_) not in nombres_ and "{?}" in f_, f"{nom_} : départ caché")
    if nom_.endswith(("_q4", "_q5")):
        ok(f"{{{d_ + c_}}}" in f_ and "otGreenDark" in f_, f"{nom_} : arrivée en vert")

# ---------------------------------------------------------------- 5080
ok(278 + 85 == 363 > 350 and 363 - 350 == 13, "album : données")
ok("{13}" in F_["ex7_q4"] and F_["ex7_q3"].count("$>$") == 1, "album : écart et comparaison")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
for v_ in ("480", "281", "115", "210", "90"):
    ok(v_ not in re_.findall(r"\d+", EXOS), f"le cours réutilise {v_}")
