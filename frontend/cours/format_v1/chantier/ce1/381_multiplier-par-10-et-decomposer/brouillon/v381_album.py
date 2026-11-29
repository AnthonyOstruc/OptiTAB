TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig381", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions (texte et figures)
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 25, f"au moins 25 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- multiplications écrites (texte + figures)
PLAT_ = (TOUT + " " + TXT_FIG_).replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 100, f"au moins 100 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
ok(n_eq_ >= 35, f"écritures colorées ({n_eq_})")


def points_(nom, pale=False):
    f = F_[nom]
    if pale:
        return len(re_.findall(r"\\draw\[otMuted!70,line width=0.8pt,dash pattern=on 1.6pt off 1.2pt\] \(", f))
    return len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))


# ---------------------------------------------------------------- grilles coupées : points vifs / pâles selon la question
GRILLES_ = {3: (13, 4), 4: (18, 5), 5: (15, 7), 8: (14, 8), 9: (17, 3), 10: (12, 6)}
for k_, (L_, C_) in GRILLES_.items():
    r_ = L_ - 10
    if k_ not in (3, 4):
        ok(points_(f"ex{k_}_q1") == L_ * C_ and f"{{{10 * C_} + {r_ * C_} = {L_ * C_}}}" in F_[f"ex{k_}_q1"], f"ex{k_} Q1 : grille")
    ok(points_(f"ex{k_}_q2") == 10 * C_ and points_(f"ex{k_}_q2", True) == r_ * C_, f"ex{k_} Q2 : 10 groupes")
    ok(points_(f"ex{k_}_q3") == r_ * C_ and points_(f"ex{k_}_q3", True) == 10 * C_, f"ex{k_} Q3 : le reste")
    ok(points_(f"ex{k_}_q4", True) == r_ * C_ and f"il manque {r_} × {C_} = {r_ * C_}" in F_[f"ex{k_}_q4"], f"ex{k_} Q4 : il manque")
    ok(points_(f"ex{k_}_q5") == (L_ - 1) * C_ and points_(f"ex{k_}_q5", True) == C_, f"ex{k_} Q5 : un groupe retiré")
    ok(f"{r_ * C_}" in EXOS and f"{(L_ - 1) * C_}" in EXOS, f"ex{k_} : réponses écrites")
    x_ = float(re_.search(r"dash pattern=on 4pt off 2pt\] \(([-\d.]+),", F_[f"ex{k_}_q2"]).group(1))
    ok(abs(x_ - 9.5 * FM.PV - FM.GAP / 2) < 0.01, f"ex{k_} : coupe après la 10e colonne")
for nom_, lignes_ in (("ex3_q1", [(13, 4), (16, 3)]), ("ex4_q1", [(18, 5), (17, 4), (19, 6)]), ("c_parts", [(11, 9)])):
    v_ = [int(v) for v in re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark),anchor=center\][^{]*\{(\d+)\}", F_[nom_])]
    att_ = [x for L, C in lignes_ for x in (10 * C, (L - 10) * C, L * C)]
    ok(v_ == att_, f"{nom_} : cartes {v_} ≠ {att_}")
ok(points_("c_grille") == 32 and points_("c_dix") == 20 and points_("c_reste") == 12, "cours : 16 × 2")

# ---------------------------------------------------------------- fois 10 : tableau des rangs avant / après
CH_ = re_.compile(r"\\node\[big([CDU]),anchor=center\][^{]*\{(\d)\}")


def nombres_tableau_(nom):
    """Nombres lus dans les tableaux (une ligne de tableau = 3 cases consécutives du même y)."""
    lignes = {}
    for m in re_.finditer(r"\\node\[big([CDU]),anchor=center\] at \(([-\d.]+),([-\d.]+)\) \{(\d)\}", F_[nom]):
        lignes.setdefault(m.group(3), []).append((float(m.group(2)), m.group(1), m.group(4)))
    out = []
    for y in sorted(lignes, key=lambda v: -float(v)):
        cases = sorted(lignes[y])
        out.append(int("".join(ch for _, _, ch in cases)))
    return out


for k_, n_ in ((1, 37), (2, 24), (6, 45), (7, 25)):
    ok(nombres_tableau_(f"ex{k_}_q3") == [n_, 10 * n_], f"ex{k_} Q3 : glissement {nombres_tableau_(f'ex{k_}_q3')}")
    ok(nombres_tableau_(f"ex{k_}_q2") == [10 * n_], f"ex{k_} Q2 : tableau de {10 * n_}")
    ok(F_[f"ex{k_}_q2"].count("\\fill[colC!20]") == (10 * n_) // 100 and F_[f"ex{k_}_q2"].count("\\fill[colD!18]") == n_ % 10, f"ex{k_} Q2 : matériel")
    ok("{0\\\\unité}" in F_[f"ex{k_}_q5"], f"ex{k_} Q5 : 0 unité")
    v_ = [int(v) for v in re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark),anchor=center\][^{]*\{(\d+)\}", F_[f"ex{k_}_q4"])]
    ok(v_ == [10 * n_, 10 * n_ + 10], f"ex{k_} Q4 : {v_}")
ok(nombres_tableau_("ex1_q1") == [37, 370] and nombres_tableau_("ex7_q1") == [25, 250] and nombres_tableau_("c_glisse") == [43, 430], "glissements")
for nom_, paires_ in (("ex2_q1", [(24, 240), (60, 600), (99, 990)]), ("ex6_q1", [(45, 450), (28, 280)]), ("c_fois10", [(52, 520), (80, 800)])):
    txt_ = re_.findall(r"anchor=center\][^{]*\{([\d]+(?:\\textcolor\{otGreenDark\}\{0\})?)\}", F_[nom_])
    lu_ = [int(x.replace("\\textcolor{otGreenDark}{0}", "0")) for x in txt_]
    ok(lu_ == [x for p in paires_ for x in p], f"{nom_} : {lu_}")
ok(F_["en2"].count("{?}") == 3 and F_["en6"].count("{?}") == 2, "énoncés : nombres à trouver")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les produits des exercices
PROD_EX_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", EXOS.replace("**", ""))}
PROD_CO_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", COURS.replace("**", ""))}
ok(not (PROD_CO_ & PROD_EX_), f"cours et exercices partagent {PROD_CO_ & PROD_EX_}")
