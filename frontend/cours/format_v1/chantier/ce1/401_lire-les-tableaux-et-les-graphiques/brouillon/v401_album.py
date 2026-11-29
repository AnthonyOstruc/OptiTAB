TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig401", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
ok(re_.findall(r"^Id: (\d+)", EXOS, re_.M) == ["5238", "5236", "5237", "5241", "5240", "5239", "5243", "5244", "5242", "6600"], "ordre des Id inchangé")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))

# ---------------------------------------------------------------- les données des figures sont celles des énoncés
ok(FM.DEP == [[8, 10], [5, 7]] and EXOS.count("| À pied | 8 | 10 |\n| À vélo | 5 | 7 |") == 5, "tableau des déplacements")
ok(FM.VOTES == [4, 3, 6] and "hauteurs 4, 3 et 6" in EXOS, "votes 4, 3, 6")
ok(FM.BIB == [[3, 5], [4, 2]] and "| BD | 3 | 5 |\n| Albums | 4 | 2 |" in EXOS and sum(map(sum, FM.BIB)) == 14, "bibliothèque : 14 élèves")
# résultats calculés
lu_, ma_ = FM.DEP[0][0] + FM.DEP[1][0], FM.DEP[0][1] + FM.DEP[1][1]
ok((lu_, ma_, ma_ - lu_, FM.DEP[1][1] - FM.DEP[1][0]) == (13, 17, 4, 2), "13, 17, écart 4, vélo +2")
ok(sum(FM.VOTES) == 13 and FM.VOTES[2] - FM.VOTES[1] == 3 and sum(FM.VOTES) + 2 == 15, "13 votes, écart 3, 15")
ok(FM.BIB[0][0] + FM.BIB[1][0] == 7 and FM.BIB[0][1] + FM.BIB[1][1] == 7 and FM.BIB[0][1] - FM.BIB[0][0] == 2, "équipes 7 et 7, BD +2")

# ---------------------------------------------------------------- la case verte est la bonne case
RE_VERT_ = re_.compile(r"\\node\[moy,text=otGreenDark,text height=0\.36cm,text depth=0\.1cm,anchor=center\] at \([-\d.]+,[-\d.]+\) \{(\d+)\};")
for nom_, v_ in {"ex2_q1": 7, "ex1_q4": 7, "ex8_q1": 5, "ex10_q1": 5, "ex10_q2": 4, "c_case": 9}.items():
    ok(RE_VERT_.findall(F_[nom_]) == [str(v_)], f"{nom_} : case verte {RE_VERT_.findall(F_[nom_])} au lieu de {v_}")

# ---------------------------------------------------------------- diagrammes : cases recomptées
RE_CASE_ = re_.compile(r"\\filldraw\[fill=([^,]+)!35,draw=[^,]+,line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);")


def barres_(nom, x_max=None):
    par_x = {}
    for _, x1, y1, x2, y2 in RE_CASE_.findall(F_[nom]):
        xc = round((float(x1) + float(x2)) / 2, 2)
        if x_max is None or xc < x_max:
            par_x[xc] = par_x.get(xc, 0) + 1
    return [par_x[k] for k in sorted(par_x)]


for nom_ in ("en4", "ex4_q1", "ex5_q1", "ex6_q1", "ex7_q1"):
    ok(barres_(nom_) == [4, 3, 6], f"{nom_} : barres {barres_(nom_)}")
ok(barres_("ex4_q5") == [4, 5, 6] and sum(barres_("ex4_q5")) == 15, "nouveau vote : Dessin 5, total 15")
ok(len(re_.findall(r"fill=colC!35", F_["ex4_q5"])) == 2, "2 cases ajoutées en orange")
ok(barres_("c_graphique") == [5, 2, 4] and sum(barres_("c_graphique")) == 11, "cours : 5, 2, 4 ; 11")
ok(barres_("en7", 4.9) == [4, 3, 6], "graphique sans noms : 4, 3, 6")
ok(F_["ex7_q1"].count("{?}") == 3, "trois barres sans nom")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_ in (0, 1, 2, 8):
    for m_ in ("13 élèves.", "17 élèves.", "7 élèves.", "Mardi, avec 2 élèves de plus.", "4 élèves."):
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
for k_ in (3, 4, 5):
    for m_ in ("3 votes.", "13 personnes.", "Ballon : 6 votes ; Dessin : 3 votes.", "4 votes.", "15 votes."):
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
ok("5 élèves" in SOL_[7] and "17 élèves" in SOL_[7], "5244")
ok("Équipe B, avec 2 élèves de plus." in SOL_[9], "6600")
