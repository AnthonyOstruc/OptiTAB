# -*- coding: utf-8 -*-
"""Vérifications du quiz « Mécanismes réactionnels » (notion 436).

Chaque équation écrite est contrôlée (éléments et charges, outils/quiz_chimie.py) ; la somme des actes de chaque
mécanisme est recalculée espèce par espèce et comparée au bilan ; intermédiaires et catalyseurs sont déduits
automatiquement (formé puis consommé / consommé puis régénéré) ; Δχ, facteurs de chocs recalculés.

    python verif_quiz.py
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
CHI = {"H": 2.20, "C": 2.55, "N": 3.04, "O": 3.44, "Cl": 3.16, "Br": 2.96}
I_FORMULE = "C4H9O3-"


def equations(texte):
    parts, res = ce(texte), []
    for f in parts:
        if f.lstrip().startswith(("->", "=", "<=>")) and res:
            res[-1] = res[-1] + " " + f
        else:
            res.append(f)
    return [f for f in res if "->" in f]


def membre(m):
    """« 2 NO2 + NO3 » -> Counter({'NO2': 2, 'NO3': 1})."""
    c = Counter()
    for t in re.split(r"\s\+\s", m.strip()):
        k = re.match(r"(\d+)\s*(.*)", t.strip())
        n, e = (int(k.group(1)), k.group(2)) if k else (1, t.strip())
        c[e] += n
    return c


def bilan(actes):
    """actes : [(gauche, droite, multiplicité)] -> (réactifs nets, produits nets, intermédiaires, catalyseurs)."""
    g, d = Counter(), Counter()
    premier_role = {}
    for gauche, droite, k in actes:
        mg, md = membre(gauche), membre(droite)
        for e in mg:
            premier_role.setdefault(e, "consommé")
        for e in md:
            premier_role.setdefault(e, "formé")
        for e, n in mg.items():
            g[e] += k * n
        for e, n in md.items():
            d[e] += k * n
    net = {e: d[e] - g[e] for e in set(g) | set(d)}
    reac = Counter({e: -v for e, v in net.items() if v < 0})
    prod = Counter({e: v for e, v in net.items() if v > 0})
    nuls = [e for e, v in net.items() if v == 0]
    inter = sorted(e for e in nuls if premier_role[e] == "formé")
    cata = sorted(e for e in nuls if premier_role[e] == "consommé")
    return reac, prod, inter, cata


V.titre("structure")
V.structure()

V.titre("équations écrites (éléments et charges)")
eqs = []
for q in V.QUIZ["quiz"]:
    for x in q["questions"]:
        eqs += equations(x["enonce"])
eqs += equations(EXO["contexte"])
for f in eqs:
    f2 = re.sub(r"(?<![A-Za-z])I(?![a-z0-9])", I_FORMULE, f)
    V.ok(equilibree(f2), f)
V.ok(len(eqs) >= 12, f"{len(eqs)} équations contrôlées")

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], sum(membre("4 HBr + O2").values()) <= 2)

V.titre("a3, a4 — décomposition de N2O5")
actes = [(a.split("->")[0], a.split("->")[1], 1) for a in equations(Q["a3"]["enonce"])]
reac2, prod2, inter, cata = bilan([(g, d, 2 if i == 0 else 1) for i, (g, d, _) in enumerate(actes)])
V.ok(reac2 == Counter({"N2O5": 2}) and prod2 == Counter({"NO2": 4, "O2": 1}), f"bilan {dict(reac2)} -> {dict(prod2)}")
V.ok(sorted(inter) == ["NO", "NO3"] and not cata, f"intermédiaires {inter} (acte 1 compté deux fois)")
r1, p1, _, _ = bilan(actes)
V.ok(r1["NO3"] == 1, "sans multiplier l'acte 1, NO3 ne se compense pas")
V.cle(Q["a3"], [True, False, False, False])
V.ok(POINTS["a3"]["bilan"] == "2 N2O5 -> 4 NO2 + O2" and equilibree(POINTS["a3"]["bilan"]), "bilan équilibré")

V.titre("a5 — électronégativités")
d_cbr = CHI["Br"] - CHI["C"]
d_oh = CHI["O"] - CHI["H"]
d_ch = CHI["C"] - CHI["H"]
V.ok(abs(d_cbr - 0.41) < 1e-9 and abs(d_oh - 1.24) < 1e-9 and abs(d_ch - 0.35) < 1e-9, "Δχ = 0,41 ; 1,24 ; 0,35")
V.cle(Q["a5"], [d_cbr >= 0.4, False, True, d_oh >= 0.4, d_ch >= 0.4])

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], True)

V.titre("b3, b4 — substitution sur le chloroéthane")
V.ok(abs(CHI["Cl"] - CHI["C"] - 0.61) < 1e-9, "Δχ(C-Cl) = 0,61")
V.cle(Q["b3"], [True, False, False, False])
V.ok("flecheV" in FIG["b3_corrige"] and "flecheV" not in FIG["b3_enonce"], "énoncé sans flèche, corrigé avec flèches vertes")
V.ok(FIG["b3_corrige"].count("flecheV") == 2, "deux flèches courbes")

V.titre("b5 — H2O + HBr")
V.ok(FIG["b5_corrige"].count("flecheV") == 2, "deux flèches courbes")
V.cle(Q["b5"], [True, True, False, True, False])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], True)

V.titre("c3 — NO et l'ozone")
actes = [(a.split("->")[0], a.split("->")[1], 1) for a in equations(Q["c3"]["enonce"])]
reac, prod, inter, cata = bilan(actes)
V.ok(reac == Counter({"O3": 1, "O": 1}) and prod == Counter({"O2": 2}), f"bilan {dict(reac)} -> {dict(prod)}")
V.ok(inter == ["NO2"] and cata == ["NO"], f"intermédiaire {inter}, catalyseur {cata}")
attendu = {"O3": "réactif", "NO": "catalyseur", "NO2": "intermédiaire réactionnel", "O2": "produit"}
V.ok([attendu[re.search(r"\\ce\{(.*)\}", g).group(1)] for g in Q["c3"]["gauche"]] == Q["c3"]["droite"], "rôles")

V.titre("c4 — dilution 4 fois")
nA, nB, nA2, nB2 = POINTS["c4"]
V.ok((nA * nB) // (nA2 * nB2) == 16 and nA / nA2 == 4 and nB / nB2 == 4, "figure : 64 paires -> 4 paires")
V.saisies(Q["c4"], 4 * 4, tol=0.01)

V.titre("c5")
r = math.sqrt(353.15 / 293.15)
V.ok(abs(r - 1.10) < 0.005, f"rapport des fréquences {r:.4f}")
V.cle(Q["c5"], [abs(r - 1.10) < 0.005, 5 * 5 == 25, False, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — saponification")
ctx = [re.sub(r"(?<![A-Za-z])I(?![a-z0-9])", "I", f) for f in equations(EXO["contexte"])]
bil, actes_txt = ctx[0], ctx[1:]
V.ok(len(actes_txt) == 3, "trois actes")
actes = [(a.split("->")[0], a.split("->")[1], 1) for a in actes_txt]
reac, prod, inter, cata = bilan(actes)
V.ok(reac == membre(bil.split("->")[0]) and prod == membre(bil.split("->")[1]), "la somme des actes redonne l'équation")
V.ok(sorted(inter) == sorted(["I", "CH3COOH", "C2H5O-"]) and not cata, f"intermédiaires {inter}")
V.ok(abs(CHI["O"] - CHI["C"] - 0.89) < 1e-9, "Δχ(C-O) = 0,89")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], "C2H5O-" in inter)
V.cle(Q["x3"], [True, False, False, False])
V.ok(FIG["x3_corrige"].count("flecheV") == 2 and "flecheV" not in FIG["x3_enonce"], "x3 : deux flèches au corrigé seulement")
V.saisies(Q["x5"], len(inter), tol=0.01)
V.cle(Q["x6"], [True, False, False, False])
V.ok(FIG["x6_corrige"].count("flecheV") == 2, "x6 : deux flèches")
V.saisies(Q["x7"], 3 * 2, tol=0.01)
charges = []
for g, d, _ in actes:
    from quiz_chimie import membre as mch  # noqa: E402
    gg = mch(re.sub(r"(?<![A-Za-z])I(?![a-z0-9])", I_FORMULE, g))[1]
    dd = mch(re.sub(r"(?<![A-Za-z])I(?![a-z0-9])", I_FORMULE, d))[1]
    charges.append((gg, dd))
V.ok(all(a == b == -1 for a, b in charges), f"charges par acte {charges}")
V.cle(Q["x8"], [True, "HO-" in cata, True, False, all(a == b == -1 for a, b in charges)])

V.fin()
