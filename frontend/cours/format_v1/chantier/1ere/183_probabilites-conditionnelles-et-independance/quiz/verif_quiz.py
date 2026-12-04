# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Probabilités conditionnelles et indépendance » (notion 183).

Toutes les réponses refaites en fractions exactes : tableau croisé, chemins d'arbres, probabilités totales
(trois fournisseurs, deux urnes), indépendance (dé à 12 faces énuméré, P(A ∪ B)), inversion (filtre anti-spam),
tirages sans remise énumérés, deux épreuves indépendantes, arbres de Bernoulli énumérés (archer, ampoules) ;
épreuve des vélos. Programmes des énoncés EXÉCUTÉS (simulations de 200 000 essais), lignes de code ≤ 38 caractères,
distracteurs reproduits, figures relues (POINTS), énoncés sans vert, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import random
import re
import sys
from fractions import Fraction as Fr
from itertools import permutations, product
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS


def d(s):
    """Fraction exacte depuis « 0,35 », « 0.35 », « $0{,}35$ » ou « 3/16 »."""
    s = str(s).strip("$").replace("{,}", ".").replace(",", ".").replace(r"\,\%", "").strip()
    return Fr(s)


def R(fr):
    return sp.Rational(fr.numerator, fr.denominator)


def proche(u, v, tol=1e-9):
    return abs(float(u) - float(v)) <= tol


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_171.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_83.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI", "VII", "VIII"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("médiathèque", "bandes dessinées", "fidélité", "fournisseur", "U_1", "0{,}25", "12$ faces",
            "spam", "boules vertes", "jaunes", "archer", "ampoule", "vélo", "essai()", "0{,}064", "0{,}784"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "guideV", "flV")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or "otGreenDark" in FIG[q["figure_corrige"]] for q in V.QUESTIONS),
     "chaque figure de corrigé porte la réponse en vert")
avec = [q["id"] for q in V.QUESTIONS if q.get("figure_corrige")]
V.ok(len(avec) >= 22, f"schémas dans {len(avec)} corrigés (sans schéma : x6, dont le code est l'image)")
V.ok(all(q.get("figure") for q in V.QUESTIONS if "figure" in q["enonce"] and "(figure)" in q["enonce"]),
     "énoncés qui citent une figure : figure fournie")
V.ok(Q["a3"].get("figure") == "a3_enonce" and "\\ldots" in FIG["a3_enonce"], "a3 : arbre de l'énoncé fourni, branches à compléter")
codes = [re.search(r"```python\n(.*?)```", q["enonce"], re.S).group(1) for q in V.QUESTIONS if "```python" in q["enonce"]]
longues = [l for c in codes for l in c.split("\n") if len(l) > 38]
V.ok(len(codes) == 2 and not longues, f"2 programmes, lignes ≤ 38 caractères (téléphone) {longues}")

# ================================================================ quiz 1
V.titre("Quiz 1 : conditionnelle, arbres, probabilités totales")
T = {("A", "L"): 54, ("A", "nL"): 126, ("J", "L"): 66, ("J", "nL"): 54}
nA, nJ, nL = T["A", "L"] + T["A", "nL"], T["J", "L"] + T["J", "nL"], T["A", "L"] + T["J", "L"]
V.ok((nA, nJ, nL, sum(T.values())) == (180, 120, 120, 300) and POINTS["a1"] == {"A": 180, "AL": 54, "L": 120, "total": 300},
     "a1 : tableau cohérent (180, 120, 120, 300) ; figure")
for cle_, val in (("$54$", 54), ("$126$", 126), ("$66$", 66), ("$180$", 180), ("$300$", 300)):
    V.ok(cle_ in Q["a1"]["enonce"], f"a1 : {val} dans le tableau de l'énoncé")
V.ok(Fr(54, 180) == d("0.3") and Fr(54, 120) == d("0.45"), "a1 : P_A(L) = 0,3 ; P_L(A) = 0,45")
V.vf(Q["a1"], Fr(T["A", "L"], nA) == Fr(54, 120))

V.ok("parmi les clients qui paient par carte" in Q["a2"]["enonce"], "a2 : phrase « parmi … » (condition C)")
V.cle(Q["a2"], [c == r"$P_C(F) = 0{,}7$" for c in Q["a2"]["choix"]])

pA, pAB, pAbB = d("0.45"), d("0.2"), d("0.6")
V.ok(POINTS["a3"] == {"PA": 0.45, "PAB": 0.2, "PAbB": 0.6} and all(t in FIG["a3_enonce"] for t in ("0{,}45", "0{,}2", "0{,}6")),
     "a3 : données de la figure")
rep3 = (1 - pA) * pAbB
V.ok(rep3 == d("0.33") and [pA * pAbB, pA * pAB, pA * pAB + rep3] == [d("0.27"), d("0.09"), d("0.42")],
     "a3 : 0,33 ; distracteurs 0,27 (branche A), 0,09, 0,42 (= P(B))")
V.saisies(Q["a3"], R(rep3))

four = [(d("0.5"), d("0.01")), (d("0.3"), d("0.02")), (d("0.2"), d("0.05"))]
PD = sum(p * q for p, q in four)
V.ok(sum(p for p, _ in four) == 1 and PD == d("0.021"), "a4 : partition (0,5 + 0,3 + 0,2 = 1) ; P(D) = 0,021")
V.ok([p * q for p, q in four] == [d("0.005"), d("0.006"), d("0.01")] and "0{,}021" in Q["a4"]["etapes"][-1]
     and all(proche(a, float(p * q)) for a, (p, q) in zip(POINTS["a4"]["chemins"], four)), "a4 : chemins 0,005 ; 0,006 ; 0,01 ; figure")
V.ok(proche(sum(Fr(k, 100) for k in (1, 2, 5)) / 3, 0.0267, 1e-4), "a4 : l'erreur « moyenne des taux » donne ≈ 2,7 %")

u = {("U1", "G"): d("0.4") * d("0.5"), ("U1", "nG"): d("0.4") * d("0.5"),
     ("U2", "G"): d("0.6") * d("0.25"), ("U2", "nG"): d("0.6") * d("0.75")}
PG = u["U1", "G"] + u["U2", "G"]
V.cle(Q["a5"], [PG == d("0.35"), d("0.5") == d("0.2"), u["U2", "nG"] == d("0.45"), sum(u.values()) == 1, PG == d("0.75")])
V.ok(all(proche(POINTS["a5"]["chemins"][(n, g)], float(u[k]))
         for (n, g), k in zip([("U_1", "G"), ("U_1", r"\overline{G}"), ("U_2", "G"), ("U_2", r"\overline{G}")], u)),
     "a5 : figure (chemins 0,2 ; 0,2 ; 0,15 ; 0,45)")

# ================================================================ quiz 2
V.titre("Quiz 2 : inversion, indépendance")
pA1, pB1 = d("0.4"), d("0.7")
pAbarB = (pB1 - pA1 * pB1) / (1 - pA1)
V.ok(pAbarB == d("0.7") and proche(POINTS["b1"]["PAbarB"], 0.7), "b1 : P_Ā(B) = 0,7 aussi (arbre de la figure)")
V.vf(Q["b1"], pA1 * pB1 == pA1 * pB1 and pA1 * pB1 == d("0.28"))

om = range(1, 13)
A2 = {k for k in om if k % 2 == 0}
B2 = {k for k in om if k % 3 == 0}
pA2, pB2, pAB2 = Fr(len(A2), 12), Fr(len(B2), 12), Fr(len(A2 & B2), 12)
indep, incomp = pAB2 == pA2 * pB2, not (A2 & B2)
V.ok((pA2, pB2, pAB2) == (Fr(1, 2), Fr(1, 3), Fr(1, 6)) and A2 & B2 == {6, 12}, "b2 : 1/2, 1/3, A ∩ B = {6 ; 12}")
V.cle(Q["b2"], [indep and not incomp, incomp and not indep, not indep and not incomp, indep and incomp])
V.ok(POINTS["b2"] == {"A": sorted(A2), "B": sorted(B2)}, "b2 : figure")

pS, pSI, pnSI = d("0.2"), d("0.9"), d("0.05")
pSnI = pS * pSI
pI = pSnI + (1 - pS) * pnSI
pIS = pSnI / pI
V.ok(pSnI == d("0.18") and pI == d("0.22") and pIS == Fr(9, 11) and round(float(pIS), 3) == 0.818,
     "b3 : 0,18 ; 0,22 ; 9/11 ≈ 0,818")
V.ok(all(t in " ".join(Q["b3"]["etapes"]) for t in ("0{,}18", "0{,}22", r"\dfrac{9}{11}", "0{,}818")), "b3 : étapes cohérentes")
V.ok(proche(POINTS["b3"]["chemins"]["S"], 0.18) and proche(POINTS["b3"]["chemins"][r"\overline{S}"], 0.04), "b3 : figure")

pA4, pB4 = d("0.3"), d("0.8")
union = pA4 + pB4 - pA4 * pB4
V.ok(union == d("0.86") and 1 - (1 - pA4) * (1 - pB4) == union, "b4 : P(A ∪ B) = 0,86 = 1 − 0,7 × 0,2")
V.saisies(Q["b4"], R(union))
V.ok([pA4 + pB4, pA4 * pB4, (1 - pA4) * (1 - pB4)] == [d("1.1"), d("0.24"), d("0.14")], "b4 : distracteurs 1,1 ; 0,24 ; 0,14")
V.ok(all(proche(a, b) for a, b in zip(POINTS["b4"]["cases"], (0.24, 0.06, 0.56, 0.14))), "b4 : figure (tableau des produits)")

V.cle(Q["b5"], [pSI == d("0.9"), pIS == d("0.9"), pI == d("0.22"), round(float(1 - pIS), 2) == 0.18, pnSI == d("0.95")])
V.ok(POINTS["b5"] == {"classes": 22, "spams_classes": 18} and Fr(18, 22) == pIS, "b5 : figure (100 courriels : 22 classés, 18 spams)")

# ================================================================ quiz 3
V.titre("Quiz 3 : épreuves indépendantes, simulation, Bernoulli")
urne = ["V"] * 4 + ["J"] * 2
tirs = list(permutations(range(6), 2))
pV1V2 = Fr(sum(1 for i, j in tirs if urne[i] == "V" and urne[j] == "V"), sum(1 for i, j in tirs if urne[i] == "V"))
pJ1V2 = Fr(sum(1 for i, j in tirs if urne[i] == "J" and urne[j] == "V"), sum(1 for i, j in tirs if urne[i] == "J"))
V.ok(pV1V2 == Fr(3, 5) and pJ1V2 == Fr(4, 5) and POINTS["c1"] == {"PV1V2": (3, 5), "PJ1V2": (4, 5)},
     "c1 : énumération : P_V1(V2) = 3/5, P_J1(V2) = 4/5 ; figure")
V.vf(Q["c1"], pV1V2 == pJ1V2)

pj = Fr(1, 4)
issues = {(a, b): (pj if a else 1 - pj) * (pj if b else 1 - pj) for a, b in product((True, False), repeat=2)}
une = sum(p for (a, b), p in issues.items() if a != b)
V.ok(une == Fr(3, 8) and [Fr(*c) for c in POINTS["c2"]["cases"]] == [issues[True, True], issues[True, False], issues[False, True], issues[False, False]],
     "c2 : exactement une = 3/8 ; figure (1/16, 3/16, 3/16, 9/16)")
V.saisies(Q["c2"], R(une))
V.ok([Fr(1, 4), Fr(3, 16), Fr(1, 16), Fr(9, 16)] == [d("0.25"), d("0.1875"), d("0.0625"), d("0.5625")], "c2 : distracteurs reproduits")

code_c3 = re.search(r"```python\n(.*?)```", Q["c3"]["enonce"], re.S).group(1)
env = {}
exec(code_c3, env)
random.seed(183)
freq = sum(env["essai"]() for _ in range(200000)) / 200000
V.ok(abs(freq - 0.15) < 0.005, f"c3 : programme exécuté, fréquence {freq:.4f} ≈ 0,15")
V.cle(Q["c3"], [d(c) == d("0.3") * d("0.5") for c in Q["c3"]["choix"]])
V.ok([d(c) for c in Q["c3"]["choix"][1:]] == [d("0.8"), d("0.65"), d("0.3")] and d("0.3") + d("0.5") - d("0.15") == d("0.65")
     and proche(POINTS["c3"]["aire"], 0.15), "c3 : distracteurs somme, « or », 0,3 ; figure")

p4 = d("0.4")
ch4 = {s: p4 ** s.count("S") * (1 - p4) ** s.count("E") for s in ("".join(t) for t in product("SE", repeat=3))}
ev4 = [ch4["SSS"], ch4["EEE"], sum(p for s, p in ch4.items() if s.count("S") == 1), 1 - ch4["EEE"]]
V.ok(ev4 == [d("0.064"), d("0.216"), d("0.432"), d("0.784")] and sum(ch4.values()) == 1, "c4 : 0,064 ; 0,216 ; 0,432 ; 0,784 (8 chemins énumérés)")
V.ok([d(x) for x in Q["c4"]["droite"]] == ev4, "c4 : chaque événement associé à sa probabilité")
V.ok(len(set(ev4)) == 4 and all(proche(POINTS["c4"]["feuilles"][s], float(ch4[s])) for s in ch4), "c4 : valeurs distinctes ; figure")

p5 = d("0.1")
ch5 = {s: p5 ** s.count("D") * (1 - p5) ** s.count("N") for s in ("".join(t) for t in product("DN", repeat=4))}
aucune, une5 = ch5["NNNN"], sum(p for s, p in ch5.items() if s.count("D") == 1)
V.cle(Q["c5"], [round(float(aucune), 3) == 0.656, round(float(1 - aucune), 3) == 0.344, 1 - aucune == 4 * p5,
                une5 == p5 * (1 - p5) ** 3, len(ch5) == 16])
V.ok(une5 == Fr(2916, 10000) and proche(POINTS["c5"]["aucune"], float(aucune)) and proche(POINTS["c5"]["une"], float(une5)),
     "c5 : exactement une = 0,2916 ; figure")

# ================================================================ épreuve
V.titre("Épreuve : les vélos")
pE, pER, pnER = d("0.4"), d("0.15"), d("0.05")
pEnR = pE * pER
pnEnR = (1 - pE) * pnER
pR = pEnR + pnEnR
pRE = pEnR / pR
V.ok(all(t in V.QUIZ["quiz"][3]["contexte"] for t in (r"$40\,\%$", r"$15\,\%$", r"$5\,\%$")), "contexte : 40 %, 15 %, 5 %")
V.ok(r"\ldots" in FIG["ex_enonce"] and "0{,}15" not in FIG["ex_enonce"], "contexte : arbre à compléter (sans les valeurs)")
V.ok("parmi** les vélos électriques" in Q["x1"]["explication"], "x1 : « parmi les vélos électriques » → condition E")
V.cle(Q["x1"], [c == "$P_E(R)$" for c in Q["x1"]["choix"]])
V.ok(pEnR == d("0.06"), "x2 : P(E ∩ R) = 0,06")
V.saisies(Q["x2"], R(pEnR))
V.ok([pER, pE, pE + pER, pE * pnER] == [d("0.15"), d("0.4"), d("0.55"), d("0.02")], "x2 : distracteurs 0,15 ; 0,4 ; 0,55 ; 0,02")
V.cle(Q["x3"], [d(c) == pR for c in Q["x3"]["choix"]])
V.ok(pR == d("0.09") and [d(c) for c in Q["x3"]["choix"][1:]] == [pER + pnER, pEnR, (pER + pnER) / 2], "x3 : 0,09 ; distracteurs 0,2 ; 0,06 ; 0,1")
V.ok(pRE == Fr(2, 3), "x4 : P_R(E) = 2/3")
V.saisies(Q["x4"], R(pRE))
V.ok(POINTS["x4"] == {"retours": 9, "retours_E": 6} and Fr(6, 9) == pRE, "x4 : figure (100 vélos : 9 retours dont 6 électriques)")
V.vf(Q["x5"], pEnR == pE * pR)
V.ok(pE * pR == d("0.036") and proche(POINTS["x5"]["produit"], 0.036) and proche(POINTS["x5"]["inter"], 0.06), "x5 : 0,036 ≠ 0,06 ; figure")

code_x6 = re.search(r"```python\n(.*?)```", Q["x6"]["enonce"], re.S).group(1)
V.ok(code_x6.count("...") == 1, "x6 : un seul trou dans le programme")
freqs = []
for c in Q["x6"]["choix"]:
    env = {}
    exec(code_x6.replace("...", c.strip("`")), env)
    random.seed(1830)
    sims = [env["velo"]() for _ in range(200000)]
    fR = sum(r for _, r in sims) / len(sims)
    fRE = sum(1 for e, r in sims if e and r) / max(1, sum(r for _, r in sims))
    freqs.append((fR, fRE))
V.cle(Q["x6"], [abs(fR - float(pR)) < 0.004 and abs(fRE - float(pRE)) < 0.02 for fR, fRE in freqs])
V.ok(abs(freqs[0][0] - 0.09) < 0.004, f"x6 : simulation avec 0.05 : fréquence des retours {freqs[0][0]:.4f} ≈ 0,09 (corrigé)")

aucun = (1 - pER) ** 3
V.ok(1 - aucun == d("0.385875") and round(float(1 - aucun), 3) == 0.386 and proche(POINTS["x7"]["aucun"], float(aucun)),
     "x7 : 1 − 0,85³ = 0,385875 ≈ 0,386 ; figure")
V.ok(Q["x7"]["tolerance"] == 0.0005, "x7 : tolérance au millième")
V.saisies(Q["x7"], R(1 - aucun), tol=0.0005)
ch7 = {s: pER ** s.count("R") * (1 - pER) ** s.count("N") for s in ("".join(t) for t in product("RN", repeat=3))}
V.ok([3 * pER, round(float(aucun), 3), round(float(ch7["RRR"]), 3), round(float(sum(p for s, p in ch7.items() if s.count("R") == 1)), 3)]
     == [d("0.45"), 0.614, 0.003, 0.325], "x7 : distracteurs 0,45 ; 0,614 ; 0,003 ; 0,325")

V.cle(Q["x8"], [pRE == Fr(2, 3), pER == Fr(2, 3), pRE > pE, pnEnR == d("0.03"), pRE == d("0.15")])
V.ok(proche(POINTS["x8"]["PRE"], float(pRE)) and all(proche(POINTS["x"]["chemins"][k], v) for k, v in (("E", 0.06), (r"\overline{E}", 0.03))),
     "x8 : figure ; arbres x2, x3")

V.fin()
