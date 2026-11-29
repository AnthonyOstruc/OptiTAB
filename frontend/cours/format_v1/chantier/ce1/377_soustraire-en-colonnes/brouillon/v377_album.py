TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig377", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)


def vert_(nom):
    return "".join(re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d)\}", F_[nom]))


def rouges_(nom):
    return [int(v) for v in re_.findall(r"\\node\[a,text=red!70!black,anchor=center\][^{]*\{(\d+)\}", F_[nom])]


def barres_(nom):
    return F_[nom].count("\\ooalign{")


def echanges_(a, b):
    """Valeurs du haut après échanges, colonne par colonne (méthode écrite indépendamment de l’outil de dessin)."""
    n = max(3, len(str(a)))
    d = [(a // 10 ** k) % 10 for k in range(n)]
    e = [(b // 10 ** k) % 10 for k in range(n)]
    modif = {}
    for k in range(n):
        if d[k] < e[k]:
            j = k + 1
            while d[j] == 0:
                j += 1
            d[j] -= 1
            modif[j] = d[j]
            for i in range(k + 1, j):
                d[i] = 9
                modif[i] = 9
            d[k] += 10
            modif[k] = d[k]
    return modif


for n_, (a_, b_) in FM.OPS.items():
    d_ = a_ - b_
    ok(vert_(f"ex{n_}_q4") == str(d_)[::-1], f"ex{n_} : résultat {d_} ({vert_(f'ex{n_}_q4')})")
    ok(vert_(f"ex{n_}_q2") == str(d_)[-1], f"ex{n_} Q2 : chiffre des unités")
    ok(vert_(f"ex{n_}_q3") == str(d_)[-2:][::-1], f"ex{n_} Q3 : unités et dizaines")
    attendu_ = echanges_(a_, b_)
    ok(sorted(rouges_(f"ex{n_}_q4")) == sorted(attendu_.values()), f"ex{n_} : échanges {rouges_(f'ex{n_}_q4')} ≠ {attendu_}")
    ok(barres_(f"ex{n_}_q4") == len(attendu_), f"ex{n_} : chiffres barrés")
    ok(f"{d_ if d_ < 1000 else d_} + {b_} = " in EXOS.replace("\u00a0", " "), f"ex{n_} : vérification écrite")
    if n_ != 9:
        ok(vert_(f"en{n_}") == "" and rouges_(f"en{n_}") == [], f"en{n_} : grille vide")
for nom_, (a_, b_) in (("c_sans", (586, 243)), ("c_centaines", (432, 158)), ("c_zero", (503, 167)), ("c_mille", (1000, 462))):
    ok(vert_(nom_) == str(a_ - b_)[::-1], f"{nom_} : résultat")
    ok(sorted(rouges_(nom_)) == sorted(echanges_(a_, b_).values()), f"{nom_} : échanges")
ok(366 + 168 == 534 != 402, "ex9 : le résultat de Noé est faux")
