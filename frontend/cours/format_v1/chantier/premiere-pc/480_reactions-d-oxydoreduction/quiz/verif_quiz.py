# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Réactions d'oxydoréduction » (physique-chimie Première, notion 480).

Chaque demi-équation est RECONSTRUITE à partir du seul couple Ox/Red (élément principal, H2O, H+, électrons) et
comparée à celle du quiz ; chaque équation des énoncés, corrigés et choix est contrôlée élément par élément et
charge par charge (outils/quiz_chimie.py) ; les équations volontairement fausses (erreurs fréquentes, distracteurs)
sont listées et doivent être déséquilibrées ; coefficients des bilans = PPCM des électrons ; quantités en fractions
exactes ; tests d'identification relus dans le cours ; figures relues (POINTS) ; énoncé sans vert ; données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from math import lcm
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree, espece  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def demi(ox, red):
    """Demi-équation en milieu acide reconstruite : (coef ox, coef red, H2O à droite, H+ à gauche, électrons)."""
    a_ox, z_ox = espece(ox)
    a_red, z_red = espece(red)
    autres = [e for e in a_ox if e not in ("O", "H")]
    if autres:
        X = autres[0]
        m = lcm(a_ox[X], a_red[X])
        p, q = m // a_ox[X], m // a_red[X]
    else:
        p = q = 1
    w = p * a_ox["O"] - q * a_red["O"]
    h = q * a_red["H"] + 2 * w - p * a_ox["H"]
    ne = p * z_ox + h - q * z_red
    return p, q, w, h, ne


def ecrire(ox, red):
    p, q, w, h, ne = demi(ox, red)
    g = [f"{p} {ox}" if p > 1 else ox] + ([f"{h} H+"] if h else []) + ([f"{ne} e-" if ne > 1 else "e-"] if ne else [])
    d = [f"{q} {red}" if q > 1 else red] + ([f"{w} H2O" if w > 1 else "H2O"] if w else [])
    return " + ".join(g) + " = " + " + ".join(d)


def norm(eq):
    return re.sub(r"\s+", " ", eq.replace("{", "").replace("}", "")).strip()


def nombre(tex):
    s = re.sub(r"\\ \\mathrm\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", tex)
    s = s.replace("$", "").replace(r"\,", "").replace("{,}", ".").replace(",", ".")
    m = re.search(r"(?<![A-Za-z_^\d.])(\d+(?:\.\d+)?)", s)
    return Fr(m.group(1))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_482.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_420.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours, "parties = titres du cours (I à IV)")
for mot in ("lithium", "BrO3", "bromate", "IO3", "iodate", "Sn^2+", "Au^3+", "Br2", "Co^3+", "O3 +", "ozone", "MnO2", "Scheele",
            "nitrate d'argent", "0{,}127", "107{,}9", "0{,}432", "magnésium", "0{,}243", "cémentation", "ferraille", "5{,}58", "6{,}35",
            "Cl2 + 2 Fe", "8{,}7"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(not any(s in FIG["ex_enonce"] for s in ("otGreen", "legV")), "figure d'énoncé « ex_enonce » sans vert")
textes = [EXO["contexte"]]
for q in V.QUESTIONS:
    textes += [q["enonce"], q["explication"]] + q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

# ================================================================ équations
V.titre("Équations et demi-équations (éléments et charges)")
FAUSSES = {"Br2 + e- = Br-", "Al + Ag+ -> Al^3+ + Ag", "Mg + H+ -> Mg^2+ + H2", "Fe + Cu^2+ + 2 e- -> Fe^2+ + Cu"}
eqs = sorted({norm(f) for t in textes for f in ce(t) if re.search(r"\s(=|->)\s", f)})
for e in eqs:
    if e in FAUSSES:
        V.ok(not equilibree(e), f"volontairement fausse (erreur fréquente ou distracteur) : {e}")
    else:
        V.ok(equilibree(e), e)
V.ok(FAUSSES <= set(eqs), "les quatre équations fausses sont bien présentes (et seulement elles)")
V.ok(len(eqs) >= 30, f"{len(eqs)} équations contrôlées")

# ================================================================ quiz 1
V.titre("Quiz 1 : oxydants, réducteurs et demi-équations")
p, q, w, h, ne = demi("Ag+", "Ag")
V.ok(ne == 1 and ecrire("Ag+", "Ag") in eqs, "a1 : Ag+ + e- = Ag : l'ion argent capte un électron")
V.cle(Q["a1"], ["capte" in c and "oxydant" in c and "réduit" in c for c in Q["a1"]["choix"]])
V.ok(demi("Li+", "Li")[4] == 1 and "Les **métaux** sont des **réducteurs**" in cours, "a2 : Li = Li+ + e- ; les métaux sont réducteurs (cours)")
V.vf(Q["a2"], False)
V.ok(ecrire("BrO3-", "Br-") == "BrO3- + 6 H+ + 6 e- = Br- + 3 H2O", "a3 : BrO3- + 6 H+ + 6 e- = Br- + 3 H2O")
V.saisies(Q["a3"], demi("BrO3-", "Br-")[4])
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    ox, red = [c.replace("{", "").replace("}", "") for c in ce(g)]
    V.ok(norm(ce(d)[0]) == ecrire(ox, red), f"a4 : {ox}/{red} → {ecrire(ox, red)}")
V.ok(len(set(Q["a4"]["droite"])) == 4, "a4 : quatre demi-équations distinctes")
p, q, w, h, ne = demi("IO3-", "I2")
V.ok((p, q, w, h, ne) == (2, 1, 6, 12, 10), "a5 : 2 IO3- + 12 H+ + 10 e- = I2 + 6 H2O")
V.cle(Q["a5"], [p == 2, w == 6, h == 6, False, ne == 10])  # choix 4 : on n'équilibre jamais avec O2

# ================================================================ quiz 2
V.titre("Quiz 2 : écrire l'équation d'une réaction")
V.ok("ils n’apparaissent **jamais** dans l’équation" in cours, "b1 : aucun électron dans l'équation (cours)")
V.cle(Q["b1"], [c.startswith("n'apparaissent pas") for c in Q["b1"]["choix"]])
V.ok(ecrire("O3", "O2") == norm(ce(Q["b2"]["enonce"])[-1]), "b2 : la demi-équation de l'ozone est celle reconstruite")
V.vf(Q["b2"], equilibree(ce(Q["b2"]["enonce"])[-1]))
n_cu = Fr("0.127") / Fr("63.5")
k = lcm(demi("Cu^2+", "Cu")[4], demi("Ag+", "Ag")[4]) // demi("Ag+", "Ag")[4]
m_ag = k * n_cu * Fr("107.9")
V.ok(n_cu == Fr("0.002") and k == 2, "b3 : 2,00 × 10^-3 mol de cuivre ; 2 Ag+ par Cu (PPCM des électrons)")
V.saisies(Q["b3"], m_ag, tol=Q["b3"]["tolerance"])
V.ok("2 Ag+" in ce(Q["b3"]["enonce"])[0] and equilibree(ce(Q["b3"]["enonce"])[0]), "b3 : l'équation de l'énoncé est équilibrée")
k4 = lcm(demi("Al^3+", "Al")[4], demi("Ag+", "Ag")[4])
V.ok(k4 == 3 and "Multiplier la réduction par $3$" in Q["b4"]["etapes"][2], "b4 : 3 électrons échangés, réduction × 3")
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == ["Écrire", "Écrire", "Multiplier", "Additionner", "Vérifier"]
     and "oxydation" in Q["b4"]["etapes"][0] and "réduction" in Q["b4"]["etapes"][1], "b4 : ordre des étapes")
bil4 = norm(ce(Q["b4"]["etapes"][3])[0])
V.ok(bil4 == "Al + 3 Ag+ -> Al^3+ + 3 Ag" and equilibree(bil4), "b4 : Al + 3 Ag+ -> Al^3+ + 3 Ag")
e_mn, e_cl = demi("MnO2", "Mn^2+")[4], demi("Cl2", "Cl-")[4]
bil5 = norm(ce(Q["b5"]["choix"][1])[0])
V.ok(ecrire("MnO2", "Mn^2+") == norm(ce(Q["b5"]["enonce"])[0]) and ecrire("Cl2", "Cl-") == norm(ce(Q["b5"]["enonce"])[1]),
     "b5 : demi-équations de l'énoncé = reconstruites")
n_mno2 = Fr("8.7") / Fr("87.0")
V.cle(Q["b5"], [
    True,  # Cl- cède des électrons (2 Cl- = Cl2 + 2 e-)
    equilibree(bil5) and bil5 == "MnO2 + 4 H+ + 2 Cl- -> Mn^2+ + Cl2 + 2 H2O",
    False,  # MnO2 capte les électrons : oxydant
    e_mn != e_cl,
    n_mno2 == Fr("0.10"),
])

# ================================================================ quiz 3
V.titre("Quiz 3 : reconnaître et exploiter")
TESTS = {"bleu": "Cu^2+", "vert": "Fe^2+", "rouille": "Fe^3+", "blanc": "Zn^2+"}
for coul, ion in TESTS.items():
    V.ok(f"\\ce{{{ion}}}$ un précipité {coul}" in cours or f"\\ce{{{ion}}}$ donnent un précipité {coul}" in cours, f"cours : {ion} → précipité {coul}")
V.cle(Q["c1"], [TESTS["bleu"] in c for c in Q["c1"]["choix"]])
k2 = lcm(demi("Cl2", "Cl-")[4], 1)  # Fe2+ = Fe3+ + e-
n_cl2 = Fr("0.050") / k2
V.ok(k2 == 2 and equilibree(norm(ce(Q["c2"]["enonce"])[0])), "c2 : 1 Cl2 pour 2 Fe2+")
V.saisies(Q["c2"], n_cl2 * Fr("24.0"), tol=Q["c2"]["tolerance"])
V.ok("\\ce{Zn + Cu^2+ -> Zn^2+ + Cu}" in cours, "c3 : Zn réduit Cu2+ (cours) ; l'inverse n'a pas lieu")
V.vf(Q["c3"], False)
obs = {"rouille": "Fe^3+", "détonation": "H2", "amidon": "I2", "blanc": "Zn^2+"}
for g, d in zip(Q["c4"]["gauche"], Q["c4"]["droite"]):
    cle = next(c for c in obs if c in g)
    V.ok(ce(d)[0] == obs[cle], f"c4 : {g} → {d}")
V.ok("détonation" in cours and "empois d’amidon" in cours, "c4 : tests du cours")
n_mg = Fr("0.243") / Fr("24.3")
V_h2 = n_mg * Fr("24.0")
eq_c5 = norm(ce(Q["c5"]["choix"][2])[0])
V.cle(Q["c5"], [True, True, equilibree(eq_c5), False, V_h2 == nombre(Q["c5"]["choix"][4].split("formé")[-1])])
V.ok(V_h2 == Fr("0.240") and equilibree("Mg + 2 H+ -> Mg^2+ + H2"), "c5 : 0,0100 mol → 0,240 L ; Mg + 2 H+ -> Mg^2+ + H2")

# ================================================================ épreuve
V.titre("Épreuve : la cémentation du cuivre")
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("2{,}0\\ \\mathrm{L}", "0{,}050", "55{,}8", "63{,}5", "précipité vert", "vert pâle")), "contexte : toutes les données")
V.cle(Q["x1"], ["captent" in c and "oxydants" in c for c in Q["x1"]["choix"]])
V.cle(Q["x2"], [TESTS["vert"] in c for c in Q["x2"]["choix"]])
k3 = lcm(demi("Cu^2+", "Cu")[4], demi("Fe^2+", "Fe")[4])
bilan = "Fe + Cu^2+ -> Fe^2+ + Cu"
V.ok(k3 == 2 and equilibree(bilan), "x3 : 2 électrons de chaque côté, Fe + Cu2+ -> Fe2+ + Cu")
V.cle(Q["x3"], [norm(ce(c)[0]) == bilan for c in Q["x3"]["choix"]])
V.ok(equilibree(norm(ce(Q["x3"]["choix"][2])[0])) and "Fe^3+" in Q["x3"]["choix"][2], "x3 : le distracteur Fe3+ est équilibré mais contredit le test")
n0 = Fr("0.050") * Fr("2.0")
V.saisies(Q["x4"], n0, tol=Q["x4"]["tolerance"])
V.saisies(Q["x5"], n0 * Fr("55.8"), tol=Q["x5"]["tolerance"])
mcu = n0 * Fr("63.5")
V.cle(Q["x6"], [nombre(c) == mcu for c in Q["x6"]["choix"]])
V.ok(nombre(Q["x6"]["choix"][1]) == Fr("3.18") and nombre(Q["x6"]["choix"][2]) == 2 * mcu, "x6 : distracteurs ÷ 2 (arrondi) et × 2")
V.vf(Q["x7"], True)
V.ok("Une solution d’ions fer(II) laissée à l’air jaunit" in cours and equilibree("4 Fe^2+ + O2 + 4 H+ -> 4 Fe^3+ + 2 H2O"), "x8 : oxydation à l'air (cours)")
V.cle(Q["x8"], [demi("Fe^2+", "Fe")[4] == 2, False, True, False, True])

# ================================================================ figures
V.titre("Figures")
P = POINTS
V.ok(P["a1"]["demi"] == [ecrire("Ag+", "Ag"), "Cu = Cu^2+ + 2 e-"] and equilibree(P["a1"]["demi"][1]), "a1_corrige : demi-équations")
V.ok(P["a2"]["demi"] == "Li = Li+ + e-" and equilibree(P["a2"]["demi"]), "a2_corrige : Li = Li+ + e-")
V.ok(P["a3"]["demi"] == ecrire("BrO3-", "Br-") and P["a3"]["electrons"] == 6, "a3_corrige : demi-équation reconstruite")
V.ok(P["a4"]["demi"] == [ecrire(o, r) for o, r in (("Sn^2+", "Sn"), ("Au^3+", "Au"), ("Br2", "Br-"), ("Co^3+", "Co^2+"))]
     and P["a4"]["e"] == [2, 3, 2, 1], "a4_corrige : électrons 2, 3, 2, 1")
V.ok(P["a5"]["demi"] == ecrire("IO3-", "I2"), "a5_corrige : demi-équation reconstruite")
for n in ("b1", "b4", "b5", "c5", "x3"):
    V.ok(equilibree(P[n]["bilan"]), f"{n}_corrige : {P[n]['bilan']} équilibrée")
V.ok(P["b2"]["demi"] == ecrire("O3", "O2"), "b2_corrige : ozone")
V.ok(abs(P["b3"]["mAg"] - float(m_ag)) < 1e-12 and "0{,}432" in FIG["b3_corrige"], "b3_corrige : 0,432 g")
V.ok(abs(P["b5"]["n"] - 0.10) < 1e-12, "b5_corrige : 0,10 mol")
V.ok(abs(P["c2"]["V"] - 0.60) < 1e-12 and "0{,}60" in FIG["c2_corrige"], "c2_corrige : 0,60 L")
V.ok(abs(P["c5"]["V"] - 0.240) < 1e-12 and "0{,}240" in FIG["c5_corrige"], "c5_corrige : 0,240 L")
V.ok(abs(P["x4"]["n"] - 0.10) < 1e-12 and abs(P["x5"]["m"] - 5.58) < 1e-9 and abs(P["x6"]["m"] - 6.35) < 1e-9, "x4-x6 : 0,10 mol ; 5,58 g ; 6,35 g")
V.ok(equilibree(P["x8"]["air"]) and equilibree(P["x8"]["zinc"]), "x8_corrige : équations équilibrées")
V.ok(P["epreuve"] == {"V": 2.0, "c": 0.050, "MFe": 55.8, "MCu": 63.5}, "ex_enonce : mêmes données que le contexte")
V.ok("Cu^2+" in FIG["c1_corrige"] and "Fe^2+" in FIG["x2_corrige"], "c1, x2 : tubes des tests")

V.fin()
