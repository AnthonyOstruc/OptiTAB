TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig375", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- tous les calculs écrits sont justes
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 30, f"au moins 30 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)


# ---------------------------------------------------------------- additions posées : chiffres du résultat et retenues
def chiffres_resultat_(nom):
    return "".join(re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d)\}", F_[nom]))


def retenues_(nom):
    return [int(v) for v in re_.findall(r"\\node\[petit,text=red!70!black,anchor=center\][^{]*\{(\d)\}", F_[nom])]


def attendues_(ops):
    out, r = [], 0
    n = max(3, len(str(sum(ops))))
    for k in range(n):
        s = r + sum((v // 10 ** k) % 10 for v in ops)
        r = s // 10
        if r and k + 1 < n:
            out.append(r)
    return out


CAS_ = {"c_sans_retenue": [352, 41], "c_centaines": [268, 155], "c_trois": [125, 46, 231], "c_zero": [254, 146], "c_mille": [563, 437]}
for n_, ops_ in {1: [234, 125], 2: [405, 78], 3: [368, 247], 4: [642, 358], 5: [579, 321], 6: [186, 47, 238], 7: [234, 7],
                 8: [278, 146], 9: [185, 76, 239], 10: [307, 286]}.items():
    CAS_[f"ex{n_}_q4"] = ops_
    tot_ = sum(ops_)
    ok(chiffres_resultat_(f"ex{n_}_q2") == str(tot_)[-1], f"ex{n_} Q2 : chiffre des unités")
    ok(chiffres_resultat_(f"ex{n_}_q3") == str(tot_)[-2:][::-1], f"ex{n_} Q3 : unités et dizaines")
    ok(chiffres_resultat_(f"en{n_}") == "" and "{" + str(tot_) not in F_[f"en{n_}"], f"en{n_} : pas de résultat")
    ok(f"{tot_ if tot_ < 1000 else '1 000'}" in EXOS.replace("\u00a0", " "), f"ex{n_} : total {tot_} écrit")
for nom_, ops_ in CAS_.items():
    tot_ = sum(ops_)
    ok(chiffres_resultat_(nom_) == str(tot_)[::-1], f"{nom_} : résultat {tot_} ({chiffres_resultat_(nom_)})")
    ok(sorted(retenues_(nom_)) == sorted(attendues_(ops_)), f"{nom_} : retenues {retenues_(nom_)} ≠ {attendues_(ops_)}")
ok(268 + 155 == 423 and 352 + 41 == 393, "cours")
