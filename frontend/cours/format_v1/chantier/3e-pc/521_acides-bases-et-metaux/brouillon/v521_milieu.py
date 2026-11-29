TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig521", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- toutes les équations du texte sont ajustées
ce_ = re_.findall(r"\\ce\{([^{}]*)\}", TOUT)
eqs_ = []
for k_, e_ in enumerate(ce_):
    if e_.startswith("->"):
        eqs_[-1] = ce_[k_ - 1] + " " + e_
    elif "->" in e_:
        eqs_.append(e_)
FAUSSES_ = {"Zn + H+ -> Zn^2+ + H2", "Al + H+ -> Al^3+ + H2", "Fe + H+ -> Fe^2+ + H2", "Fe + 2 H+ -> Fe^3+ + H2"}
for e_ in eqs_:
    if e_ in FAUSSES_:
        ok(not bilan(e_), f"« {e_} » doit être non ajustée (exercice)")
    else:
        ok(bilan(e_), f"équation non ajustée : {e_}")
ok(len(eqs_) >= 15, f"{len(eqs_)} équations trouvées")
for e_ in ("Fe + 2 H+ -> Fe^2+ + H2", "Zn + 2 H+ -> Zn^2+ + H2", "2 Al + 6 H+ -> 2 Al^3+ + 3 H2", "H+ + HO- -> H2O"):
    ok(e_ in eqs_, f"équation présente : {e_}")
# propositions inversées (ajustées mais réactifs faux) : bien présentes et bien écartées
ok("2 Al^3+ + 3 H2 -> 2 Al + 6 H+" in eqs_ and "C est éliminée" in EXOS, "ex10 : C inversée")
ok("Zn^2+ + H2 -> Zn + 2 H+" in eqs_ and "C a les produits à la place des réactifs" in EXOS, "ex11 : C inversée")
ok("C’est la proposition B" in EXOS and "C’est l’équation B" in EXOS, "ex10/ex11 : B")

# ---------------------------------------------------------------- compositions d'ions
Z_ = {"Fe": 26, "Zn": 30, "Al": 13, "Mg": 12}
egal(Z_["Al"] - 3, 10, 0, "Al3+ : 10 électrons")
ok("$13$ protons et $10$ électrons" in EXOS, "ex10 : texte Al3+")

# ---------------------------------------------------------------- métaux
ok([n for n, _, att in FM.METAUX if not att] == ["cuivre"], "seul le cuivre n'est pas attaqué")

# ---------------------------------------------------------------- courbe de pH (ex5)
ok(FM.PH_C[0] == (0, 1.0) and FM.PH_C[-1][1] == 2.8, "ex5 : pH 1,0 → 2,8")
ok(min(t for t, p in FM.PH_C if p == 2.8) == 12, "ex5 : palier à 12 min")
ok(all(a[1] <= b[1] for a, b in zip(FM.PH_C, FM.PH_C[1:])), "ex5 : pH croissant")
ok(all(p < 7 for _, p in FM.PH_C), "ex5 : toujours acide")

# ---------------------------------------------------------------- indicateur (ex6)
ok([c for c, _, _ in FM.BBT] == ["jaune", "vert", "bleu"], "ex6 : couleurs BBT")

# ---------------------------------------------------------------- caillou (ex8)
ok([n for n, p in FM.SOLUTIONS8 if p < 7] == ["vinaigre"], "ex8 : seul le vinaigre est acide")

# ---------------------------------------------------------------- pluies et gouttière (ex9)
ok(FM.PH9_ACIDE < FM.PH9_NORMAL < 7, "ex9 : deux pluies acides")
egal(0.10 * FM.M9_GOUTTIERE, 180, 0, "ex9 : 180 g")
egal(0.10 * FM.M9_GOUTTIERE / FM.PERTE9, 60, 0, "ex9 : 60 ans")

# ---------------------------------------------------------------- ballon (ex11)
egal(FM.RHO_H2 * FM.V11_H2, 0.1992, 4, "ex11 : 0,199 2 g")
egal(round(FM.RHO_H2 * FM.V11_H2, 2), 0.20, 2, "ex11 : 0,20 g")
egal(FM.RHO_AIR * FM.V11_H2, 2.88, 2, "ex11 : 2,88 g")
egal(2.0 + round(FM.RHO_H2 * FM.V11_H2, 2), 2.2, 2, "ex11 : 2,2 g")
ok(2.0 + FM.RHO_H2 * FM.V11_H2 < FM.RHO_AIR * FM.V11_H2, "ex11 : le ballon s'élève")

# ---------------------------------------------------------------- soude (ex12)
egal(FM.RHO12 * FM.V12, 1.33, 2, "ex12 : 1,33 kg")
egal(FM.RHO12 * FM.V12 * FM.POURC12 / 100, 0.399, 3, "ex12 : 0,399 kg")
ok([s for s, p in (("S1", 12), ("S2", 9.5), ("S3", 8.5)) if 8 <= p <= 10] == ["S2", "S3"], "ex12 : S2 et S3")

# ---------------------------------------------------------------- cours
ok("$\\ce{Al + H+ -> Al^3+ + H2}$" in COURS, "cours : contre-exemple non ajusté")
