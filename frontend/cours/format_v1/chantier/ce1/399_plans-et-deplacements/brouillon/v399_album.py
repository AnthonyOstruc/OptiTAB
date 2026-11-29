TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import math as math_
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig399", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

ok(re_.findall(r"^=== (\S+) - ", EXOS, re_.M) == TYPES_ATTENDUS, "types d’exercices")
ok(re_.findall(r"^Id: (\d+)", EXOS, re_.M) == ["5218", "5219", "5220", "5223", "5221", "5222", "5225", "5224", "5226", "6490"], "ordre des Id inchangé")
TOUS_ = calculs(TOUT)
ok(not faux(TOUT), "calculs faux")
OK[0] += len(TOUS_)

# ---------------------------------------------------------------- simulateur : avancer / tourner (quart de tour sur place)
DIRS_ = ["haut", "droite", "bas", "gauche"]
VEC_ = {"haut": (0, 1), "droite": (1, 0), "bas": (0, -1), "gauche": (-1, 0)}


def joue_(dep, d, prog):
    i, j = dep
    for ins in prog:
        if ins == "D":
            d = DIRS_[(DIRS_.index(d) + 1) % 4]
        elif ins == "G":
            d = DIRS_[(DIRS_.index(d) - 1) % 4]
        else:
            i, j = i + ins * VEC_[d][0], j + ins * VEC_[d][1]
    return (i, j), d


RE_PION_ = re_.compile(r"\\filldraw\[fill=([^,]+),draw=otInk!70,line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) circle \(0\.2\);\n\\fill\[white\] \(([-\d.]+),([-\d.]+)\)")


def pions_(nom):
    """[(case, direction)] des pions dessinés, lus dans la figure (centre du disque + pointe de la flèche blanche)."""
    res = []
    for _, x, y, px, py in RE_PION_.findall(F_[nom]):
        x, y, px, py = map(float, (x, y, px, py))
        a = math_.degrees(math_.atan2(py - y, px - x)) % 360
        d = {0: "droite", 90: "haut", 180: "gauche", 270: "bas"}[round(a / 90) * 90 % 360]
        res.append(((round(x / FM.S - 0.5), round(y / FM.S - 0.5)), d))
    return res


CAS_ = {  # nom de figure finale : (départ, regard, programme, attendu lu dans la solution)
    "ex1_q5": ((1, 0), "haut", [2, "D", 1]),
    "ex5_q4": ((1, 1), "droite", ["D", 1]),
    "ex6_q5": ((0, 0), "haut", [2, "D", 3, "D", 2]),
    "ex8_q4": ((0, 0), "haut", [1, "D", 2, "D", 1, "D", 2, "D"]),
    "ex10_q5": ((0, 0), "droite", [2, "G", 1, "D", 1]),
}
for nom_, (dep_, d_, prog_) in CAS_.items():
    fin_ = joue_(dep_, d_, prog_)
    ok(fin_ in pions_(nom_), f"{nom_} : arrivée calculée {fin_} ≠ pion dessiné {pions_(nom_)}")
# résultats écrits dans les solutions
ok(joue_((1, 0), "haut", [2, "D", 1]) == ((2, 2), "droite"), "5218 : 2 au-dessus, 1 à droite")
ok(joue_((1, 1), "droite", ["D"])[1] == "bas" and joue_((1, 1), "droite", ["G"])[1] == "haut", "5221 : bas, puis haut à gauche")
ok(joue_((0, 0), "haut", [2, "D", 3, "D", 2]) == ((3, 0), "bas"), "5222 : 3 à droite, même ligne, regard en bas")
ok(joue_((0, 0), "haut", [1, "D", 2, "D", 1, "D", 2, "D"]) == ((0, 0), "haut"), "5224 : retour au départ, regard en haut")
ok(joue_((0, 0), "gauche", ["D"])[1] == "haut", "5226 : regard à gauche, tourne à droite → haut")
ok(joue_((0, 0), "droite", [2, "G", 1, "D", 1]) == ((3, 1), "droite"), "6490 : 3 à droite, 1 au-dessus, regard à droite")
# étapes intermédiaires dessinées
for nom_, (dep_, d_, prog_) in {"ex1_q2": ((1, 0), "haut", [2]), "ex1_q3": ((1, 0), "haut", [2, "D"]), "ex6_q1": ((0, 0), "haut", [2]),
                                "ex6_q2": ((0, 0), "haut", [2, "D", 3]), "ex6_q3": ((0, 0), "haut", [2, "D", 3, "D", 2]),
                                "ex10_q2": ((0, 0), "droite", [2]), "ex10_q3": ((0, 0), "droite", [2, "G"]),
                                "ex10_q4": ((0, 0), "droite", [2, "G", 1, "D", 1]), "ex5_q2": ((1, 1), "droite", ["D"]),
                                "ex5_q5": ((1, 1), "droite", ["G"]), "ex9_q4": ((1, 1), "gauche", ["D"]),
                                "ex8_q1": ((0, 0), "haut", [1, "D", 2]), "ex8_q2": ((0, 0), "haut", [1, "D", 2, "D", 1, "D", 2])}.items():
    fin_ = joue_(dep_, d_, prog_)
    ok(fin_ in pions_(nom_), f"{nom_} : étape {fin_} ≠ {pions_(nom_)}")
# programme d’exemple 5223 : au plus 10 instructions et 3 virages
P4 = FM.P4
virages_ = sum(1 for k in range(1, len(P4) - 1)
               if (P4[k][0] - P4[k - 1][0], P4[k][1] - P4[k - 1][1]) != (P4[k + 1][0] - P4[k][0], P4[k + 1][1] - P4[k][1]))
ok(virages_ <= 3 and 2 * (len(P4) - 1) - 1 <= 10, f"5223 : {virages_} virages")
ok("{7 instructions}" in F_["ex4_q4"] and "{3 virages}" in F_["ex4_q4"], "5223 : programme compté")
prog_ex = re_.findall(r"\{(avance de \d|tourne à (?:droite|gauche))\}", F_["ex4_q4"])
ok(len(prog_ex) == 7 and sum(p.startswith("tourne") for p in prog_ex) == 3, f"5223 : programme dessiné {prog_ex}")

# ---------------------------------------------------------------- réponses
SOL_ = re_.findall(r"Solution:\n<!-- optitab:1 -->\n(.*?)\n\n===", EXOS, re_.S)
ok(len(SOL_) == 10, "10 solutions")
for k_, mots_ in {0: ["Vers le haut", "2 cases", "Non.", "2 cases au-dessus et 1 à droite"], 4: ["Vers le bas", "Une case vers le bas", "Vers le haut"],
                  5: ["2 cases au-dessus", "3 cases à droite du départ, en regardant vers le bas"], 7: ["Au point de départ", "4 virages et 4 déplacements"],
                  9: ["2 cases à droite de D", "3 cases à droite et 1 au-dessus de D"]}.items():
    for m_ in mots_:
        ok(m_ in SOL_[k_], f"solution {k_ + 1} : « {m_} »")
