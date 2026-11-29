TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig379", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions du texte
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)

# ---------------------------------------------------------------- toutes les multiplications écrites (« a × b = c » et « c = a × b »)
PLAT_ = TOUT.replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
ok(len(MULT_) >= 80, f"au moins 80 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")
for c_, a_, b_ in re_.findall(r"(?<![\d,×] )(\d+) = (\d+) × (\d+)(?![\d,])", PLAT_):
    ok(int(a_) * int(b_) == int(c_), f"écriture fausse : {c_} = {a_} × {b_}")

# ---------------------------------------------------------------- figures : écriture et nombre d’objets dessinés
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")


def objets_(nom):
    """Objets dessinés et non retirés : points, cubes, feutres (capuchons), verres."""
    f = F_[nom]
    return (len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!35,draw=(?:otNavy|otGreenDark),line width=0.9pt,rounded corners=1pt\]", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!70,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!18,draw=(?:otNavy|otGreenDark),line width=0.9pt,line join=round\]", f)))


def barres_(nom):
    return F_[nom].count("\\fill[colD!18]")


AVEC_DESSIN_ = [n for n in F_ if n.startswith("ex") or n in ("c_trois",)]
CHAINES_ = [n for n in F_ if r"\node[petit,text=otNavy,anchor=south]" in F_[n]]
SANS_COMPTE_ = {"ex2_q1", "ex3_q1", "ex6_q1"} | set(CHAINES_)
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        if "?" in (a_, b_, c_):
            continue
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
        if nom_ in AVEC_DESSIN_ and nom_ not in SANS_COMPTE_:
            ok(objets_(nom_) == int(c_), f"{nom_} : {objets_(nom_)} objets dessinés pour {a_} × {b_} = {c_}")
ok(n_eq_ >= 50, f"au moins 50 écritures dans les figures ({n_eq_})")
ok(objets_("ex2_q1") == 16 + 18 + 28 and objets_("ex6_q1") == 24 + 35 + 18, "petits rectangles des questions 1")
ok(objets_("ex3_q1") == 45 and barres_("ex3_q1") == 6 + 3 and barres_("c_dix") == 7, "barres de dizaines")
ok(objets_("en1") == 20 and objets_("en7") == 40 and objets_("en8") == 30 and objets_("en10") == 18, "objets des énoncés")
ok(objets_("c_trois") == 9, "cours : 3 × 3")

# ---------------------------------------------------------------- chaînes de cartes : doubles et « + un groupe »
ok(len(CHAINES_) == 9, f"9 chaînes ({CHAINES_})")
for nom_ in [n for n in CHAINES_ if n != "en5"]:
    f_ = F_[nom_]
    vals_ = [int(v) for v in re_.findall(r"\\node\[moy,text=(?:otNavy|otGreenDark),anchor=center\][^{]*\{(\d+)\}", f_)]
    fl_ = re_.findall(r"\\node\[petit,text=otNavy,anchor=south\][^{]*\{(double|\+ \d+)\}", f_)
    ok(len(vals_) == len(fl_) + 1 and len(fl_) >= 1, f"{nom_} : chaîne {vals_} {fl_}")
    for k_, fl1_ in enumerate(fl_):
        attendu_ = 2 * vals_[k_] if fl1_ == "double" else vals_[k_] + int(fl1_[2:])
        ok(vals_[k_ + 1] == attendu_, f"{nom_} : {vals_[k_]} {fl1_} ≠ {vals_[k_ + 1]}")
    leg_ = re_.findall(r"\\node\[petit,text=otNavy,anchor=north\][^{]*\{(\d+) × (\d+)\}", f_)
    ok(len(leg_) == len(vals_) and all(int(a) * int(b) == v for (a, b), v in zip(leg_, vals_)), f"{nom_} : légendes {leg_}")
    e_ = ECR_.findall(f_)
    ok(len(e_) == 1 and int(e_[0][2]) == vals_[-1], f"{nom_} : écriture finale")

# ---------------------------------------------------------------- tables sur une ligne graduée
for nom_, b_ in (("c_table2", 2), ("c_table4", 4), ("c_table5", 5), ("c_table10", 10), ("ex4_q1", 3)):
    f_ = F_[nom_]
    vals_ = [int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", f_)]
    ok(vals_ == [b_ * k for k in range(11)], f"{nom_} : graduations {vals_}")
    ok(f_.count(f"{{+{b_}}}") == 1 and f_.count(r"\draw[flG]") == 10, f"{nom_} : 10 bonds de {b_}")
ok([int(v) for v in re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", F_["en4"])] == [0], "en4 : seul 0 est écrit")
ok("0 ; 3 ; 6 ; 9 ; 12 ; 15 ; 18 ; 21 ; 24 ; 27 ; 30" in EXOS and [3 * k for k in range(11)] == [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30], "ex4 : table écrite")
f_ = F_["c_facteur"]
ok(re_.findall(r"\\node\[a,anchor=north\][^{]*\{(\d+)\}", f_) == [str(4 * k) for k in range(9)] and 8 * 4 == 32, "cours : 8 bonds de 4")
f_ = F_["c_lien"]
v2_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+)\}", f_)]
v4_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d+)\}", f_)]
ok(v2_ == [2, 4, 6, 8, 10] and v4_ == [2 * v for v in v2_], f"cours : tables de 2 et 4 {v2_} {v4_}")

# ---------------------------------------------------------------- énoncés : pas de réponse
for nom_ in ("en2", "en3", "en9"):
    ok(" = " not in F_[nom_] and not ECR_.findall(F_[nom_]), f"{nom_} : pas de réponse")
ok(all(x_ in F_["en6"] for x_ in ("{4 × ? = 24}", "{? × 5 = 35}", "{18 = 3 × ?}")), "en6 : trois nombres cachés")
ok("{?}" in F_["en5"] and "{18}" not in F_["en5"] and "{36}" not in F_["en5"], "en5 : doubles à trouver")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les produits des exercices
PROD_EX_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", EXOS.replace("**", ""))}
PROD_CO_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", COURS.replace("**", ""))}
ok(not (PROD_CO_ & PROD_EX_), f"cours et exercices partagent {PROD_CO_ & PROD_EX_}")
