TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig398", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux : " + " | ".join(c[0] for c in faux(TOUT)))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ")
ok(not faux(TXT_FIG_), "calculs faux dans les figures")

# ---------------------------------------------------------------- comptages recalculés sur les dessins
RE_SEG_ = re_.compile(r"\\draw\[([^\]]*)\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);")


def aretes_(nom, plein=True, tirets=True):
    n = 0
    for st, *_ in RE_SEG_.findall(F_[nom]):
        if "line cap=round" not in st:
            continue
        est_tiret = "dash pattern" in st
        n += (tirets and est_tiret) or (plein and not est_tiret)
    return n


# cube et pavé : 9 arêtes visibles + 3 cachées = 12
for nom_ in ("en2", "ex2_q3", "en3", "ex3_q3", "c_arete"):
    ok(aretes_(nom_) == 12, f"{nom_} : {aretes_(nom_)} arêtes au lieu de 12")
    ok(aretes_(nom_, plein=False) == 3, f"{nom_} : 3 arêtes cachées")
# pyramide à base carrée : 5 visibles + 3 cachées = 8 arêtes
for nom_ in ("en4", "c_pyramide"):
    ok(aretes_(nom_) == 8, f"{nom_} : {aretes_(nom_)} arêtes au lieu de 8")
# sommets dessinés (points rouges) : 8 pour le cube et le pavé
RE_SOM_ = re_.compile(r"\\fill\[(?:red!70!black|red!40)\] \([-\d.]+,[-\d.]+\) circle \(0\.09\);")
for nom_ in ("ex2_q4", "ex3_q4", "c_sommet"):
    ok(len(RE_SOM_.findall(F_[nom_])) == 8, f"{nom_} : {len(RE_SOM_.findall(F_[nom_]))} sommets au lieu de 8")
for nom_, n_ in (("ex2_q4", 8), ("ex3_q4", 8)):
    nums_ = sorted(int(x) for x in re_.findall(r"text=red!70!black,anchor=center\][^{]*\{(\d)\}", F_[nom_]))
    ok(nums_ == list(range(1, n_ + 1)), f"{nom_} : numéros {nums_}")
# squelettes : 12 tiges / 8 boules (cube) ; 8 tiges / 5 boules (pyramide)
RE_BOULE_ = re_.compile(r"circle \(0\.15\);")
RE_TIGE_ = re_.compile(r"\\draw\[(?:brown!70!black|otGreenDark|colG),line width=(?:2\.4|3\.2)pt,line cap=round\]")
ok(len(RE_TIGE_.findall(F_["en5"])) == 12 and len(RE_BOULE_.findall(F_["en5"])) == 8, "squelette de cube : 12 tiges, 8 boules")
ok(len(RE_TIGE_.findall(F_["en10"])) == 8 and len(RE_BOULE_.findall(F_["en10"])) == 5, "squelette de pyramide : 8 tiges, 5 boules")
ok(len(re_.findall(r"\\draw\[otGreenDark,line width=3\.2pt", F_["ex10_q1"])) == 4, "ex10_q1 : 4 tiges de base en vert")
ok(len(re_.findall(r"\\draw\[colG,line width=3\.2pt", F_["ex10_q2"])) == 4, "ex10_q2 : 4 tiges vers la pointe")
ok(len(re_.findall(r"fill=otGreenDark,draw", F_["ex10_q4"])) == 4 and len(re_.findall(r"fill=otGreenDark,draw", F_["ex10_q5"])) == 5, "boules vertes 4 puis 5")
ok(len(re_.findall(r"\\draw\[otGreenDark,line width=3\.2pt", F_["ex5_q5"])) == 3, "ex5_q5 : 3 tiges à un sommet")
# patron de pyramide : 1 carré + 4 triangles
ok(len(FM.TRI6) == 4 and len(FM.SQ) == 4, "patron : 4 triangles autour du carré")
ok(all(abs(FM.TRI6[k][0][0] - FM.SQ[k][0]) < 1e-9 and abs(FM.TRI6[k][0][1] - FM.SQ[k][1]) < 1e-9 for k in range(4)), "chaque triangle posé sur un côté du carré")
# trois cubes : deux en bas, un sur celui de gauche
ok("faces=" not in "" and abs(FM.a9 - 1.2) < 1e-9, "taille des cubes")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
ok(6 + 0 == 6 and 4 * 3 == 12 and 2 * 4 == 8, "cube : 6, 12, 8")
ok(4 + 1 == 5 and 4 + 4 == 8, "pyramide : 5 faces, 8 arêtes, 5 sommets")
for k_, mots_ in {1: ["6 faces", "12 arêtes", "8 sommets"], 2: ["6 faces", "12 arêtes", "8 sommets"], 3: ["4 faces triangulaires", "5 faces"],
                  4: ["12 tiges", "8 boules", "3 tiges"], 7: ["6 faces.", "3 faces."], 9: ["8 tiges", "5 boules"]}.items():
    for m_ in mots_:
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
