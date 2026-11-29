TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig382", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES


def plat_(s):
    return s.replace("**", "").replace("\u00a0", " ").replace("1 000", "1000").replace("1\\,000", "1000")


# ---------------------------------------------------------------- additions et soustractions (texte et figures)
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 60, f"au moins 60 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- multiplications (texte + figures)
PLAT_ = plat_(TOUT + " ; " + TXT_FIG_)
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 30, f"au moins 30 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")

# ---------------------------------------------------------------- toutes les phrases « la moitié de A est B » et « le double de A est B »
for a_, b_ in re_.findall(r"[Mm]oitié (?:correcte )?de (\d+) (?:est|:) (\d+)", PLAT_):
    ok(int(a_) == 2 * int(b_), f"moitié fausse : {a_} → {b_}")
for a_, b_ in re_.findall(r"[Dd]ouble de (\d+) (?:est|:) (\d+)", PLAT_):
    ok(2 * int(a_) == int(b_), f"double faux : {a_} → {b_}")
for a_, b_ in re_.findall(r"; de (\d+), (\d+)", PLAT_):
    ok(int(a_) == 2 * int(b_), f"liste de moitiés : {a_} → {b_}")
ok(len(re_.findall(r"[Mm]oitié (?:correcte )?de (\d+) (?:est|:) (\d+)", PLAT_)) >= 30, "phrases de moitiés relues")


# ---------------------------------------------------------------- bandes : deux parts égales, total = 2 × part
def bandes_(nom):
    """Lit chaque bande : les deux nombres dans les parts (style moy ou a) et le total au-dessus (cote)."""
    f = plat_(F_[nom])
    parts = re_.findall(r"\\node\[(?:moy|a),text=(?:otNavy|otGreenDark|otMuted),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{(\d+|\?)\};", f)
    tots = re_.findall(r"\\node\[(?:moy|a),text=(?:otNavy|otGreenDark|otMuted),anchor=south\] at \(([-\d.]+),([-\d.]+)\) \{(\d+|\?)\};", f)
    return parts, tots


n_b_ = 0
for nom_, f_ in F_.items():
    if "fill=otSky,draw=otNavy,line width=1.0pt" not in f_:
        continue
    parts_, tots_ = bandes_(nom_)
    ok(len(parts_) == 2 * len(tots_), f"{nom_} : {len(parts_)} parts pour {len(tots_)} bandes")
    for k_, (_, _, tot_) in enumerate(tots_):
        a_, b_ = parts_[2 * k_][2], parts_[2 * k_ + 1][2]
        ok(a_ == b_, f"{nom_} : parts inégales {a_} / {b_}")
        if "?" not in (a_, tot_):
            ok(int(tot_) == 2 * int(a_), f"{nom_} : {tot_} ≠ 2 × {a_}")
            n_b_ += 1
ok(n_b_ >= 50, f"bandes relues ({n_b_})")

# ---------------------------------------------------------------- décompositions en morceaux
for nom_, n_, mot_ in (("ex2_q1", 560, "moitié"), ("ex8_q1", 486, "moitié"), ("ex9_q1", 738, "moitié"), ("ex10_q1", 470, "moitié"),
                       ("c_moitie_parts", 840, "moitié"), ("c_double_parts", 34, "double")):
    f_ = F_[nom_]
    hauts_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+)\}", f_)]
    bas_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d+)\}", f_)]
    ok(sum(hauts_) == n_, f"{nom_} : morceaux {hauts_} ≠ {n_}")
    att_ = [v // 2 for v in hauts_] if mot_ == "moitié" else [2 * v for v in hauts_]
    ok(bas_ == att_ and (mot_ == "double" or all(v % 2 == 0 for v in hauts_)), f"{nom_} : {bas_}")
    ok(f"{{{mot_} de {n_} : {sum(bas_)}}}" in f_, f"{nom_} : total écrit")
ok(not re_.findall(r"\\node\[moy,text=otGreenDark", F_["en9"]), "en9 : moitiés cachées")

# ---------------------------------------------------------------- erreurs d’Aya et de Noé
for k_, n_, faux_ in ((2, 560, 281), (3, 26, 14), (5, 300, 151), (8, 486, 244), (9, 738, 370), (10, 470, 236)):
    ok(2 * faux_ != n_ and f"{{{faux_} + {faux_} = {2 * faux_}}}" in F_[f"ex{k_}_q5"], f"ex{k_} : erreur d’Aya")
for k_, b_, faux_ in ((1, 12, 25), (4, 150, 301), (7, 135, 271)):
    ok(faux_ % 2 == 1 and faux_ != 2 * b_ and f"{{{2 * b_}}}" in F_[f"ex{k_}_q5"], f"ex{k_} : erreur de Noé")

# ---------------------------------------------------------------- bonds de 25
for nom_, n_ in (("ex6_q1", 4), ("ex6_q3", 3), ("ex6_q4", 2), ("ex6_q5", 1)):
    vals_ = [int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", F_[nom_])]
    ok(vals_ == [25 * k for k in range(n_ + 1)], f"{nom_} : {vals_}")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
NOMBRES_EX_ = set(re_.findall(r"\d+", plat_(EXOS)))
for v_ in ("34", "68", "840", "420"):
    ok(f"de {v_} " not in plat_(EXOS) and f"{v_} + {v_}" not in plat_(EXOS), f"le cours réutilise {v_}")
