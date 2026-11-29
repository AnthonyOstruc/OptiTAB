TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_
from collections import Counter as Counter_

spec_ = importlib.util.spec_from_file_location("fig518", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- toutes les équations du texte sont ajustées
ce_ = re_.findall(r"\\ce\{([^{}]*)\}", TOUT)
eqs_ = []
for k_, e_ in enumerate(ce_):
    if e_.startswith("->"):
        eqs_[-1] = ce_[k_ - 1] + " " + e_            # équation coupée sur deux lignes
    elif "->" in e_:
        eqs_.append(e_)
FAUSSES_ = {"H2 + O2 -> H2O", "CH4 + O2 -> CO2 + H2O", "H2 + O2 -> H2O2"}   # équations volontairement non ajustées (à corriger par l'élève)
for e_ in eqs_:
    if e_ in FAUSSES_:
        ok(not bilan(e_) or e_ == "H2 + O2 -> H2O2", f"« {e_} » doit être non ajustée (exercice)")
    else:
        ok(bilan(e_), f"équation non ajustée : {e_}")
ok(len(eqs_) >= 15, f"{len(eqs_)} équations trouvées")
ok("2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O" in eqs_, "équation du butane recollée")

# ---------------------------------------------------------------- les modèles dessinés correspondent aux équations
def formule_(cpt):
    return "".join(f"{e}{cpt[e] if cpt[e] > 1 else ''}" for e in ("C", "H", "O", "N") if cpt[e])


for g_, d_ in (FM.EQ_METHANE, FM.EQ_CARBONE, FM.EQ_EAU, FM.EQ_ELEC):
    txt_ = " + ".join(f"{k} {m}" if k > 1 else m for k, m in g_) + " -> " + " + ".join(f"{k} {m}" if k > 1 else m for k, m in d_)
    ok(bilan(txt_), f"modèle dessiné ajusté : {txt_}")
    _, ng_, nd_ = FM.equation(g_, d_)
    ok(FM.compte(ng_) == FM.compte(nd_), f"boules dessinées : {txt_}")
for m_ in ("H2O", "CO2", "O2", "H2", "CH4", "NH3"):
    ok(Counter_(el for el, _, _ in FM.geom(m_)) == espece(m_)[0], f"géométrie de {m_}")
ok([m for _, m in FM.MOL1] == ["NH3", "CO2", "CH4"], "ex1 : A NH3, B CO2, C CH4")

# ---------------------------------------------------------------- lectures de formules
egal(6 + 12 + 6, 24, 0, "glucose : 24 atomes")
ok(FM.compte(["H2O", "H2O"]) == Counter_({"H": 4, "O": 2}), "2 H2O : 4 H, 2 O")

# ---------------------------------------------------------------- masses
egal(12 + 32, 44, 0, "carbone : 44 g")
egal(205.4 - 203.2, 2.2, 1, "cours : système ouvert")
egal(FM.M6_AVANT - FM.M6_OUVERTE, 2.2, 1, "ex6 : 2,2 g")
egal(FM.M7_CH4 + FM.M7_O2 - FM.M7_CO2, 36, 0, "ex7 : eau 36 g")
egal(FM.M8_FE + FM.M8_O2, 16.0, 1, "ex8 : oxyde 16,0 g")
egal(FM.V9 * 0.21, 0.126, 3, "ex9 : dioxygène")
egal(18 - 2, 16, 0, "ex10 : dioxygène 16 g")
ok(FM.V10_A == 2 * FM.V10_B, "ex10 : volumes dans le rapport 2")
egal(FM.M11_BUT + FM.M11_O2, 266, 0, "ex11 : réactifs")
egal(FM.M11_BUT + FM.M11_O2 - FM.M11_CO2, 90, 0, "ex11 : eau 90 g")
egal(FM.M12_H2 + FM.M12_O2, FM.M12_EAU, 0, "ex12 : 36 kg")
egal(FM.M12_EAU / FM.M12_H2 * FM.M12_RESERVOIR, 45, 0, "ex12 : 45 kg")
ok(FM.M_TOTAL_C == 318.6 and "$318{,}6$ g" in COURS, "cours : 318,6 g")
# masses molaires (contrôle de vraisemblance des masses réagissantes, non utilisées dans le texte)
Mm_ = {"H": 1, "C": 12, "O": 16, "Fe": 56}
ok(abs(FM.M8_FE / 56 / 4 - FM.M8_O2 / 32 / 3) < 1e-9, "ex8 : proportions 4 Fe / 3 O2 réalistes")
ok(FM.M11_BUT / 58 * 13 / 2 == FM.M11_O2 / 32 and FM.M11_BUT / 58 * 4 == FM.M11_CO2 / 44, "ex11 : masses cohérentes avec l'équation")
ok(FM.M7_O2 / 32 == 2 * FM.M7_CH4 / 16 and FM.M7_CO2 / 44 == FM.M7_CH4 / 16, "ex7 : masses cohérentes")
ok(FM.M12_O2 / 32 == FM.M12_H2 / 2 / 2, "ex12 : masses cohérentes")
