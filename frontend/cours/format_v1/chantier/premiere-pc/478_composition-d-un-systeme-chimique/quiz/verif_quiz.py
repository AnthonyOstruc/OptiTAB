# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Composition d'un système chimique » (physique-chimie Première, notion 478).

Masses molaires recalculées à partir des formules (lecteur \ce{…} de outils/quiz_chimie.py, parenthèses comprises) ;
toutes les réponses refaites en fractions exactes (n = m/M, n = V/Vm, c = n/V, c0V0 = c1V1, N = n × NA) ; chaque
choix numérique relu et comparé au calcul ; équations de dissolution contrôlées (éléments et charges) ; figures
relues (POINTS) ; énoncé sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree, espece  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]

MA = {"H": Fr("1.0"), "C": Fr("12.0"), "N": Fr("14.0"), "O": Fr("16.0"), "Na": Fr("23.0"), "S": Fr("32.1"),
      "Ca": Fr("40.1"), "Cu": Fr("63.5"), "Fe": Fr("55.8"), "K": Fr("39.1"), "Mn": Fr("54.9")}
NA = Fr("6.02e23")
VM = Fr("24.0")


def M(formule):
    at, _ = espece(formule)
    return sum(MA[e] * k for e, k in at.items())


def nombre(tex):
    r"""Valeur exacte d'un nombre écrit en LaTeX : « $3{,}01 \times 10^{23}\ \mathrm{mol}$ », « $6\,250$ »."""
    s = re.sub(r"\\ \\mathrm\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", tex)
    s = s.replace("$", "").replace(r"\,", "").replace("{,}", ".").replace(",", ".")
    s = s.split("=")[-1]  # la valeur suit le dernier signe =
    m = re.search(r"(?<![A-Za-z_^\d.])(\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{(-?\d+)\})?", s)
    v = Fr(m.group(1))
    return v * Fr(10) ** int(m.group(2)) if m.group(2) else v


def proche(a, b, rel=Fr(1, 100)):
    """Égalité à l'arrondi de l'énoncé près (1 %)."""
    return abs(Fr(a) - Fr(b)) <= rel * abs(Fr(b))


def exact(a, b):
    return Fr(a) == Fr(b)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_480.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_418.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours, "parties = titres du cours (I à V)")
for mot in ("CO(NH2)2", "ibuprof", "Ca(OH)2", "NaOH", "Na2SO4", "CH4", "permanganate", "KMnO4", "4{,}8", "3{,}01", "0{,}300",
            "200{,}0", "0{,}80", "4{,}4", "1{,}58", "158", "clou", "3{,}6", "3{,}16", "technicien"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(not any(s in FIG["ex_enonce"] for s in ("otGreen", "legV")), "figure d'énoncé « ex_enonce » sans vert")
textes = [EXO["contexte"]] + [q["enonce"] + q["explication"] + " ".join(q.get("choix", [])) for q in V.QUESTIONS]
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

V.titre("Équations de dissolution (éléments et charges)")
eqs = sorted({f.replace("{", "").replace("}", "") for t in textes for f in ce(t) if "->" in f})
for e in eqs:
    V.ok(equilibree(e), e)
V.ok(len(eqs) >= 2, f"{len(eqs)} équations contrôlées")

# ================================================================ quiz 1
V.titre("Quiz 1 : la mole et la masse molaire")
n_a1 = Fr("3.01e23") / NA
V.ok(n_a1 == Fr(1, 2), "a1 : n = N / NA = 0,500 mol")
V.cle(Q["a1"], [proche(nombre(c), n_a1) for c in Q["a1"]["choix"]])
V.ok(proche(nombre(Q["a1"]["choix"][1]), Fr("3.01e23") * NA) and proche(nombre(Q["a1"]["choix"][2]), 1 / n_a1),
     "a1 : distracteurs = produit N × NA et inverse")
V.ok("mol^{-1}" in cours and re.search(r"sans unité|nombre sans unité", cours + fiche) is not None, "a2 : N sans unité (cours)")
V.vf(Q["a2"], False)

M_uree = M("CO(NH2)2")
V.ok(M_uree == 60, f"a3 : M(CO(NH2)2) = {float(M_uree)}")
V.saisies(Q["a3"], M_uree, tol=Q["a3"]["tolerance"])
V.ok(M("CONH2") == 44 and "44" in Q["a3"]["refusees"], "a3 : 44 (indice 2 oublié) est refusé")

ech = []
for g in Q["a4"]["gauche"]:
    m = nombre(g)
    f = ce(g)[0]
    ech.append((f, m, m / M(f)))
for (f, m, n), d in zip(ech, Q["a4"]["droite"]):
    V.ok(exact(nombre(d), n), f"a4 : {m} g de {f} → n = {float(n)} mol, associé à {d}")
V.ok(len(set(Q["a4"]["droite"])) == 4, "a4 : quatre quantités distinctes")

V.cle(Q["a5"], [
    M("Na+") == M("Na") == Fr(23),
    False,  # 400 mg = 0,400 g : n = 0,400 / 206,0 et non 400 / 206,0
    M("Ca(OH)2") == nombre(Q["a5"]["choix"][2].split("=")[-1]),
    M("H2") == Fr("1.0"),
    M("Cu") == Fr("63.5"),
])
V.ok(M("H2") == 2, "a5 : une mole de H2 pèse 2,0 g, pas 1,0 g")
V.ok(r"\dfrac{400}{206{,}0}" in Q["a5"]["choix"][1] and "0{,}400" in Q["a5"]["explication"], "a5 : piège des milligrammes corrigé avec 0,400 g")

# ================================================================ quiz 2
V.titre("Quiz 2 : gaz et solutions")
n_b1 = Fr("3.6") / VM
V.ok(n_b1 == Fr("0.15"), "b1 : n = 3,6 / 24,0 = 0,15 mol")
V.cle(Q["b1"], [proche(nombre(c), n_b1) for c in Q["b1"]["choix"]])
V.ok(proche(nombre(Q["b1"]["choix"][1]), Fr("3.6") * VM, Fr(1, 50)) and proche(nombre(Q["b1"]["choix"][2]), Fr("3.6") / Fr("22.4"), Fr(1, 50))
     and proche(nombre(Q["b1"]["choix"][3]), VM / Fr("3.6"), Fr(1, 50)), "b1 : distracteurs = V × Vm, V / 22,4, Vm / V")
V.ok("24{,}0" in cours, "b2 : même volume molaire pour tous les gaz (cours)")
V.vf(Q["b2"], True)

n_b3 = Fr("3.00") / Fr("40.0")
c_b3 = n_b3 / Fr("0.2500")
V.ok(M("NaOH") == 40 and c_b3 == Fr("0.3"), "b3 : M(NaOH) = 40,0 ; c = 0,300 mol/L")
V.saisies(Q["b3"], c_b3, tol=Q["b3"]["tolerance"])

mots = ("Calculer", "Peser", "Introduire", "Remplir", "Compléter")
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == list(mots), "b4 : calculer, peser, introduire, dissoudre, compléter")

c_b5 = Fr("0.050")
t_b5 = c_b5 * M("Na2SO4")
V.ok(M("Na2SO4") == Fr("142.1"), "b5 : M(Na2SO4) = 142,1")
V.cle(Q["b5"], [
    exact(nombre(Q["b5"]["choix"][0]), 2 * c_b5),
    exact(nombre(Q["b5"]["choix"][1]), c_b5),
    exact(nombre(Q["b5"]["choix"][2]), 2 * c_b5),
    round(float(t_b5), 1) == float(nombre(Q["b5"]["choix"][3])),
    False,  # t (soluté) ≠ ρ (toute la solution)
])

# ================================================================ quiz 3
V.titre("Quiz 3 : dilution et mélanges")
V0_c1 = Fr("250.0") / 25
V.cle(Q["c1"], [exact(nombre(c), V0_c1) for c in Q["c1"]["choix"]])
c_c2 = Fr("0.80") * Fr("5.0") / Fr("200.0")
V.ok(c_c2 == Fr("0.02"), "c2 : c1 = 0,80 × 5,0 / 200,0 = 0,020 mol/L")
V.saisies(Q["c2"], c_c2, tol=Q["c2"]["tolerance"])
V.ok(any(exact(lire_v, Fr("0.80") * 200 / 5) for lire_v in [nombre(s) for s in Q["c2"]["refusees"]]), "c2 : volumes inversés (32) refusé")

nFe, nS = Fr(5) / M("Fe"), Fr(5) / M("S")
V.ok(round(float(nFe), 3) == 0.090 and round(float(nS), 2) == 0.16, "c3 : 0,090 mol de fer, 0,16 mol de soufre")
V.vf(Q["c3"], nFe == nS)

attendu = {"solide": r"\dfrac{m}{M}", "liquide": r"\rho", "gaz": r"V_{\mathrm{m}}", "soluté": r"c \times V"}
for g, d in zip(Q["c4"]["gauche"], Q["c4"]["droite"]):
    cle = next(k for k in attendu if k in g.lower())
    V.ok(attendu[cle] in d, f"c4 : {g} → {d}")

ntot = Fr("4.8") / VM
nCO2, nN2 = ntot / 4, 3 * ntot / 4
mCO2, mN2 = nCO2 * M("CO2"), nN2 * M("N2")
V.cle(Q["c5"], [
    exact(nombre(Q["c5"]["choix"][0]), ntot),
    exact(nombre(Q["c5"]["choix"][1]), nCO2),
    mCO2 / (mCO2 + mN2) == Fr(1, 4),
    exact(nombre(Q["c5"]["choix"][3]), mN2),
    Fr("22.4") == VM,
])
V.ok(round(float(100 * mCO2 / (mCO2 + mN2))) == 34, f"c5 : CO2 = {float(100 * mCO2 / (mCO2 + mN2)):.1f} % en masse")

# ================================================================ épreuve
V.titre("Épreuve : la solution de permanganate")
ctx = EXO["contexte"]
for t in ("500{,}0", "2{,}00 \\times 10^{-2}", "100{,}0", "5{,}00 \\times 10^{-4}", "39{,}1", "54{,}9", "16{,}0", "6{,}02 \\times 10^{23}"):
    V.ok(t in ctx, f"contexte : « {t} »")
MK = M("KMnO4")
c0, V_0, c1, V1 = Fr("2.00e-2"), Fr("0.5000"), Fr("5.00e-4"), Fr("0.1000")
V.ok(MK == 158, f"x1 : M(KMnO4) = {float(MK)}")
V.cle(Q["x1"], [exact(nombre(c), MK) for c in Q["x1"]["choix"]])
V.ok(exact(nombre(Q["x1"]["choix"][1]), M("KMnO")) and exact(nombre(Q["x1"]["choix"][2]), M("KMn")), "x1 : distracteurs = indice 4 oublié, oxygène oublié")
n0 = c0 * V_0
V.saisies(Q["x2"], n0, tol=Q["x2"]["tolerance"])
m0 = n0 * MK
V.ok(m0 == Fr("1.58"), "x3 : m = 1,58 g")
V.saisies(Q["x3"], m0, tol=Q["x3"]["tolerance"])
V.ok(Q["x4"]["bonne"] == 0 and "fiole jaugée" in Q["x4"]["choix"][0] and not any("fiole" in c for c in Q["x4"]["choix"][1:]),
     "x4 : seule la fiole jaugée donne un volume précis")
F = c0 / c1
V0 = 1000 * V1 / F
V.ok(F == 40 and V0 == Fr("2.5"), "x5 : F = 40, V0 = 2,50 mL")
V.cle(Q["x5"], [exact(nombre(c), V0) for c in Q["x5"]["choix"]])
n_pre, n_S1 = c0 * V0 / 1000, c1 * V1
V.ok(n_pre == n_S1 == nombre("5{,}00 \\times 10^{-5}"), "x6 : 5,00 × 10^-5 mol prélevées = dans S1")
V.vf(Q["x6"], n_pre == n_S1 == nombre(Q["x6"]["enonce"].split("soit")[-1]))
N_S1 = n_S1 * NA
V.cle(Q["x7"], [proche(nombre(c), N_S1) for c in Q["x7"]["choix"]])
t0 = c0 * MK
V.ok(t0 == Fr("3.16") and m0 / V_0 == t0, "x8 : t = c0 × M = m / V = 3,16 g/L")
V.cle(Q["x8"], [
    exact(nombre(Q["x8"]["choix"][0]), m0),
    exact(nombre(Q["x8"]["choix"][1]), c0),
    exact(nombre(Q["x8"]["choix"][2]), t0),
    exact(nombre(Q["x8"]["choix"][3]), 2 * n0),
    False,  # 3,16 g/L : soluté seul, pas la masse volumique de la solution
])

# ================================================================ figures
V.titre("Figures")
P = POINTS
V.ok(P["a1"]["n"] == 0.5 and "0{,}500" in FIG["a1_corrige"], "a1_corrige : 0,500 mol")
V.ok(P["a3"]["M"] == 60 and P["a3"]["atomes"] == {"C": 1, "O": 1, "N": 2, "H": 4} and "60{,}0" in FIG["a3_corrige"], "a3_corrige : 1 C, 1 O, 2 N, 4 H, 60,0")
V.ok(all(abs(a - float(n)) < 1e-12 for a, (_, _, n) in zip(P["a4"]["n"], ech)), "a4_corrige : mêmes quantités que la question")
V.ok(abs(P["a5"]["MCaOH2"] - 74.1) < 1e-9 and P["a5"]["MH2"] == 2.0, "a5_corrige : 74,1 et 2,0")
V.ok(abs(P["b1"]["n"] - 0.15) < 1e-12 and "0{,}15" in FIG["b1_corrige"], "b1_corrige : 0,15 mol")
V.ok(P["b2"]["molecules"] == 9 and FIG["b2_corrige"].count("circle (0.08)") == 9, "b2_corrige : 9 molécules de chaque côté")
V.ok(abs(P["b3"]["n"] - 0.075) < 1e-12 and abs(P["b3"]["c"] - 0.3) < 1e-12 and "7{,}50" in FIG["b3_corrige"], "b3_corrige : 7,50 × 10^-2 mol → 0,300")
V.ok(abs(P["b5"]["Na"] - 0.1) < 1e-12 and abs(P["b5"]["M"] - 142.1) < 1e-9, "b5_corrige : 0,10 et 142,1")
V.ok(abs(P["c1"]["V0"] - 10) < 1e-12 and "10{,}0" in FIG["c1_corrige"], "c1_corrige : 10,0 mL")
V.ok(abs(P["c2"]["c1"] - 0.02) < 1e-12 and abs(P["c2"]["n"] - 4e-3) < 1e-15 and "4{,}0" in FIG["c2_corrige"], "c2_corrige : 4,0 × 10^-3 mol → 0,020")
V.ok(abs(P["c3"]["nFe"] - float(nFe)) < 1e-12 and abs(P["c3"]["nS"] - float(nS)) < 1e-12, "c3_corrige : 0,090 et 0,16")
V.ok(abs(P["c5"]["mN2"] - 4.2) < 1e-9 and abs(P["c5"]["mCO2"] - 2.2) < 1e-9 and "34" in FIG["c5_corrige"], "c5_corrige : 2,2 g / 4,2 g, 34 %")
V.ok(abs(P["x1"]["M"] - 158.0) < 1e-9 and "158{,}0" in FIG["x1_corrige"], "x1_corrige : 158,0")
V.ok(abs(P["x2"]["n"] - 0.01) < 1e-15 and abs(P["x3"]["m"] - 1.58) < 1e-12, "x2, x3 : 1,00 × 10^-2 mol et 1,58 g")
V.ok(P["x5"]["F"] == 40 and P["x5"]["V0"] == 2.5 and "2{,}50" in FIG["x5_corrige"], "x5_corrige : F = 40, 2,50 mL")
V.ok(abs(P["x6"]["n0"] - P["x6"]["n1"]) < 1e-18, "x6_corrige : même quantité avant et après dilution")
V.ok(abs(P["x7"]["N"] / 3.01e19 - 1) < 1e-9 and abs(P["x8"]["t"] - 3.16) < 1e-12, "x7, x8 : 3,01 × 10^19 ions, 3,16 g/L")
V.ok(P["epreuve"]["c0"] == 2.00e-2 and P["epreuve"]["c1"] == 5.00e-4, "ex_enonce : mêmes données que le contexte")
V.ok(all(t in FIG["ex_enonce"] for t in ("500{,}0", "100{,}0")) and "2{,}50" not in FIG["ex_enonce"], "ex_enonce : volumes donnés, V0 non révélé")

V.fin()
