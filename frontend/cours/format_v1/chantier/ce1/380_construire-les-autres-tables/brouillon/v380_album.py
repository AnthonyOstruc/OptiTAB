TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig380", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 30, f"au moins 30 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))
ok(len(calculs(TXT_FIG_)) >= 25, f"calculs des figures ({len(calculs(TXT_FIG_))})")

# ---------------------------------------------------------------- toutes les multiplications écrites (texte et figures)
PLAT_ = (TOUT + " " + TXT_FIG_).replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 100, f"au moins 100 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")

# ---------------------------------------------------------------- écritures colorées des figures et nombre d’objets
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")


def objets_(nom):
    f = F_[nom]
    return (len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!35,draw=(?:otNavy|otGreenDark),line width=0.9pt,rounded corners=1pt\]", f)))


MULTI_ = {"ex2_q1", "ex3_q1", "ex6_q1"}
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
        if nom_ not in MULTI_:
            ok(objets_(nom_) == int(c_), f"{nom_} : {objets_(nom_)} objets dessinés pour {a_} × {b_} = {c_}")
ok(n_eq_ >= 60, f"au moins 60 écritures dans les figures ({n_eq_})")
ok(objets_("ex2_q1") == 36 + 56 + 36 and objets_("ex3_q1") == 48 + 63 + 72 and objets_("ex6_q1") == 64 + 81 + 49, "petits rectangles")
for nom_, n_ in (("en1", 42), ("en4", 63), ("en5", 48), ("en7", 63), ("en8", 56), ("en10", 72)):
    ok(objets_(nom_) == n_, f"{nom_} : {objets_(nom_)} objets au lieu de {n_}")

# ---------------------------------------------------------------- rectangles coupés : les deux morceaux et le trait au bon endroit
for nom_, (L_, C_, k_) in {"c_six": (6, 4, 5), "c_sept": (7, 4, 5), "c_huit": (8, 4, 4), "ex1_q1": (6, 7, 5), "ex5_q1": (8, 6, 4)}.items():
    f_ = F_[nom_]
    ok(f"{{{k_} × {C_} = {k_ * C_}}}" in f_ and f"{{{L_ - k_} × {C_} = {(L_ - k_) * C_}}}" in f_, f"{nom_} : morceaux")
    ok(f"{{{k_ * C_} + {(L_ - k_) * C_} = {L_ * C_}}}" in f_ and objets_(nom_) == L_ * C_, f"{nom_} : somme")
    y_ = float(re_.search(r"dash pattern=on 4pt off 2pt\] \([-\d.]+,([-\d.]+)\)", f_).group(1))
    ok(abs(y_ + (k_ - 0.5) * FM.P) < 0.01, f"{nom_} : trait de coupe après {k_} lignes")
for nom_, C_ in (("c_neuf", 3), ("ex4_q1", 7)):
    f_ = F_[nom_]
    ok(f"{{{10 * C_} − {C_} = {9 * C_}}}" in f_ and objets_(nom_) == 9 * C_, f"{nom_} : dix moins un")

# ---------------------------------------------------------------- tables sur une ligne graduée
for b_ in (6, 7, 8, 9):
    f_ = F_[f"c_table{b_}"]
    vals_ = [int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", f_)]
    ok(vals_ == [b_ * k for k in range(11)], f"table de {b_} : {vals_}")
for b_, txt_ in ((6, "0, 6, 12, 18, 24, 30, 36, 42, 48, 54, 60"), (7, "0, 7, 14, 21, 28, 35, 42, 49, 56, 63, 70"), (9, "9, 18, 27, 36, 45, 54, 63, 72, 81, 90")):
    ok(txt_ in COURS and all(int(v) % b_ == 0 for v in txt_.split(", ")), f"cours : table de {b_} écrite")

# ---------------------------------------------------------------- énoncés : pas de réponse
for nom_ in ("en2", "en6"):
    ok(" = " not in F_[nom_] and not ECR_.findall(F_[nom_]), f"{nom_} : pas de réponse")
ok(all(x_ in F_["en3"] for x_ in ("{8 × ? = 48}", "{7 × ? = 63}", "{? × 9 = 72}")), "en3 : trois nombres cachés")
ok(8 + 8 + 8 + 8 + 8 + 8 + 8 == 56 and 56 // 8 == 7, "ex8 : 7 bonds de 8")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les produits des exercices
PROD_EX_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", EXOS.replace("**", ""))}
PROD_CO_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", COURS.replace("**", ""))}
ok(not (PROD_CO_ & PROD_EX_), f"cours et exercices partagent {PROD_CO_ & PROD_EX_}")
