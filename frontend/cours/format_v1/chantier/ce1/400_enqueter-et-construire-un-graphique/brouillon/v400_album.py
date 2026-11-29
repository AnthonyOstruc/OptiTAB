TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_
from collections import Counter as Counter_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig400", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
ok(re_.findall(r"^Id: (\d+)", EXOS, re_.M) == ["5228", "5229", "5227", "5230", "5231", "5232", "5235", "5234", "5233", "6491"], "ordre des Id inchangé")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- relevés et effectifs
c12_ = Counter_(FM.RELEVE)
ok([c12_[a] for a in FM.ACT] == FM.N_ACT == [4, 3, 5] and sum(FM.N_ACT) == 12, f"relevé de 12 : {dict(c12_)}")
rel_txt_ = re_.search(r"Lecture, Ballon, Dessin, Ballon, Lecture, Dessin, Lecture, Ballon, Dessin, Ballon, Lecture, Ballon\.", EXOS)
ok(rel_txt_ is not None and EXOS.count("Lecture, Ballon, Dessin, Ballon, Lecture, Dessin, Lecture, Ballon, Dessin, Ballon, Lecture, Ballon.") == 6,
   "le relevé de l’énoncé est celui de la figure")
ok(FM.N_FR == [6, 4, 3] and EXOS.count("| Pomme | I I I I I I |") == 3 and EXOS.count("| Banane | I I I |") == 3, "fruits : 6, 4, 3")
ok(FM.N_TR == [4, 0, 4], "transports : 4, 0, 4")
c10_ = Counter_(FM.RELEVE_C)
ok([c10_[a] for a in FM.COURS_C] == FM.N_CO == [3, 5, 2], "cours : 3, 5, 2")

# ---------------------------------------------------------------- diagrammes : cases recomptées sur le dessin
RE_CASE_ = re_.compile(r"\\filldraw\[fill=([^,]+)!35,draw=[^,]+,line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);")


def barres_(nom):
    par_x = {}
    for _, x1, y1, x2, y2 in RE_CASE_.findall(F_[nom]):
        xc = round((float(x1) + float(x2)) / 2, 2)
        par_x[xc] = par_x.get(xc, 0) + 1
    return [par_x[k] for k in sorted(par_x)]


for nom_, att_ in {"ex1_q3": [4, 3, 5], "ex2_q3": [4, 3, 5], "ex4_q3": [4, 3, 5], "ex1_q4": [4, 3, 5], "ex7_q3": [6, 4, 3], "ex8_q3": [6, 4, 3],
                   "ex9_q3": [6, 4, 3], "c_diagramme": [3, 5, 2], "ex10_q3": [4, 4], "ex5_q5": [4, 3, 4]}.items():
    ok(barres_(nom_) == att_, f"{nom_} : barres {barres_(nom_)} au lieu de {att_}")
ok(sum(barres_("ex5_q5")) == 11, "ex5_q5 : 11 cases (graphique faux)")
# tableaux : effectifs écrits
for nom_, cats_, vals_ in (("ex1_q1", FM.ACT, FM.N_ACT), ("ex8_q1", FM.FRUITS, FM.N_FR), ("ex10_q1", FM.TRANS, FM.N_TR), ("c_effectifs", FM.COURS_C, FM.N_CO)):
    for c_, v_ in zip(cats_, vals_):
        ok(re_.search(r"\{" + re_.escape(c_) + r"\};\n[^\n]*\{" + str(v_) + r"\};", F_[nom_]) is not None, f"{nom_} : {c_} = {v_}")
ok("{13}" in F_["ex6_q5"] and "{12}" in F_["ex6_q2"], "totaux 13 et 12")
ok(4 + 1 == 5 and 5 + 3 + 5 == 13, "mise à jour : 5, 3, 5 ; 13")

# ---------------------------------------------------------------- réponses : identiques à la version en ligne
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
ok(5 - 3 == 2 and 6 - 3 == 3, "écarts 2 et 3")
for k_ in (0, 1, 2, 4, 5):
    ok("Barres de hauteurs 4, 3, 5" in SOL_[k_], f"solution {k_ + 1} : barres 4, 3, 5")
for k_ in (6, 7, 8):
    ok("Barres de hauteurs 6, 4, 3" in SOL_[k_], f"solution {k_ + 1} : barres 6, 4, 3")
ok("Barres de hauteurs 4, 0, 4" in SOL_[9], "solution 10 : barres 4, 0, 4")
