TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math as m_

spec_ = importlib.util.spec_from_file_location("fig533", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- consignes 4e : images et longueur du cours
ok(9000 <= len(COURS) <= 12500, f"cours de 4e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for bloc_ in EXOS.split("\n===\n"):
    if "Id: " not in bloc_:
        continue
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(PLAN_["exercices"][id_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in FM.FIGURES for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in PLAN_["exercices"].values() for n in v), "texte de remplacement pour chaque figure")
ok(re.search(r"\b[Ii]ons?\b", TOUT) is None, "pas d’ions en 4e (notion de 3e)")

# ---------------------------------------------------------------- modèles : mêmes molécules avant / après
for nom_, t_ in FM.COMPTES.items():
    if nom_ != "ex4_hauteurs":
        ok(len(set(t_)) == 1, f"{nom_} : même nombre de molécules dans chaque dessin {t_}")
ok(FM.COMPTES["c_compression"] == (8, 8) and FM.COMPTES["ex3_cor"] == (8, 8), "seringues : 8 molécules d’air")
ok(FM.COMPTES["masse_fusion"] == (9, 9), "c_masse : 9 molécules")
ok(FM.COMPTES["c_volume"] == (12, 12) and FM.COMPTES["ex4_cor2"] == (12, 12) and FM.COMPTES["ex12_cor"] == (12, 12), "12 molécules")
ok(FM.COMPTES["ex5_cor2"] == (15, 15, 15), "ex5 : 15 molécules aux trois instants")
h_liq_, h_sol_ = FM.COMPTES["ex4_hauteurs"]
ok(h_sol_ < h_liq_, "cire : le solide occupe moins de place que le liquide dans le dessin")

# ---------------------------------------------------------------- cours
egal(FM.M_FLACON_C + FM.M_GLACE_C, 74.3, 1, "cours : 54,3 + 20,0 = 74,3 g")
ok("$54{,}3 + 20{,}0 = 74{,}3$" in COURS, "cours : calcul de la masse du flacon")
egal(FM.F_GLACE * 1000, 1090, 0, "cours : 1 L donne 1,09 L de glace")
egal(100 * FM.F_GLACE, 109, 0, "cours : 100 mL donnent 109 mL de glace")
egal(FM.N_GOUTTE / 1e21, 1.7, 1, "cours : 1,7e21 molécules par goutte")
egal(FM.N_GOUTTE / 1e18, 1700, 0, "cours : 1 700 milliards de milliards")
ok(1e-3 / FM.TAILLE > 3e6, "cours : plus de 3 millions de molécules par mm")
egal(FM.N_GOUTTE / (FM.V_GOUTTE / 18 * 6.02e23), 1.0, 1, "goutte : 1,7e21 cohérent avec 0,05 g d’eau")
ok(FM.C_PURE[1][1] == 0 and FM.C_PURE[2][1] == 0 and (FM.C_PURE[1][0], FM.C_PURE[2][0]) == (4, 13), "cours : palier de 4 à 13 min à 0 °C")
ok(all(FM.C_SALEE[i][1] > FM.C_SALEE[i + 1][1] for i in range(3)), "cours : l’eau salée n’a pas de palier")

# ---------------------------------------------------------------- ex1
egal(1.7 / 8, 0.21, 2, "ex1 : 1,7 / 8 = 0,21")
egal(FM.N_GOUTTE / FM.POP / 1e11, 2.1, 1, "ex1 : 2,1e11 par habitant")
egal(FM.N_GOUTTE / FM.POP / 1e9, 212.5, 1, "ex1 : environ 210 milliards")
egal(1e-3 / FM.TAILLE / 1e6, 3.3, 1, "ex1 : 3,3e6 molécules pour 1 mm")
egal(1 / 3, 0.33, 2, "ex1 : 0,33e7")

# ---------------------------------------------------------------- ex2, ex3
ok(FM.TITRES2[3].startswith("4. bac") and FM.REP2[1].startswith("2. liquéfaction"), "ex2 : vignettes et réponses alignées")
ok("2. liquéfaction" in FM.FIGURES["ex2_cor"] and "liquéfaction" not in FM.FIGURES["en2_cuisine"], "ex2 : réponses absentes de l’énoncé")
egal(FM.V3_AV / FM.V3_AP, 2, 0, "ex3 : volume divisé par 2")
ok("les mêmes $8$ molécules" in FM.FIGURES["ex3_cor"], "ex3 : les mêmes 8 molécules")

# ---------------------------------------------------------------- ex4
egal(FM.V4_S - FM.V4_L, -8, 0, "ex4 : -8 mL")
egal(FM.V4_L * FM.F_GLACE, 64.31, 2, "ex4 : 64,31 mL")
egal(round(FM.V4_L * FM.F_GLACE), 64, 0, "ex4 : environ 64 mL")
ok("? g" in FM.FIGURES["en4_cire"] and "51$ mL" not in FM.FIGURES["en4_cire"], "ex4 : réponses absentes de l’énoncé")
ok(f"${FM.fr(FM.M4)}$ g" in FM.FIGURES["ex4_cor"], "ex4 : 46,0 g dans le corrigé")
ok(abs(0.022 * FM.V4_S / (0.022 * FM.V4_L) - 51 / 59) < 1e-9, "ex4 : hauteurs des pots proportionnelles aux volumes")

# ---------------------------------------------------------------- ex5
c5_ = FM.C5
ok(c5_[1] == (4, 0) and c5_[2] == (12, 0), "ex5 : palier de 4 à 12 min à 0 °C")
egal(c5_[2][0] - c5_[1][0], 8, 0, "ex5 : 8 min")
pente_s_ = (c5_[1][1] - c5_[0][1]) / (c5_[1][0] - c5_[0][0])
pente_l_ = (c5_[3][1] - c5_[2][1]) / (c5_[3][0] - c5_[2][0])
egal(pente_s_, 4, 0, "ex5 : glace +4 °C/min")
egal(pente_l_, 2, 0, "ex5 : eau liquide +2 °C/min (capacité thermique environ double)")
egal(c5_[0][1] + pente_s_ * 2, -8, 0, "ex5 : -8 °C à 2 min (solide)")
egal(c5_[2][1] + pente_l_ * (16 - 12), 8, 0, "ex5 : 8 °C à 16 min (liquide)")
ok("$8$ min" in FM.FIGURES["ex5_cor"] and "$8$ min" not in FM.FIGURES["en5_courbe"], "ex5 : durée absente de l’énoncé")

# ---------------------------------------------------------------- ex6 (parfum)
egal(FM.M7_AV - FM.M7_AP, 0.6, 1, "ex6 : 0,6 g")
ok("$4$ m" in FM.FIGURES["en7_parfum"], "ex6 : 4 m dans la figure")

# ---------------------------------------------------------------- ex7 (lunettes)
ok((FM.T8_DEHORS, FM.T8_DEDANS) == (-2, 20), "ex7 : -2 °C et 20 °C")
ok("buée" in FM.FIGURES["en8_lunettes"], "ex7 : buée observée dans l’énoncé")

# ---------------------------------------------------------------- ex8 (sel)
sel_ = dict(FM.SEL10)
ok(sel_[0] == 0 and sel_[10] == -6 and sel_[20] == -13 and sel_[30] == -21, "ex8 : points du graphique")
egal(FM.M10_LU, 15.7, 1, "ex8 : lecture à -10 °C : 15,7 g")
egal(round(FM.M10_LU), 16, 0, "ex8 : environ 16 g")
BRINE_ = [(0, 0.0), (5, -3.0), (10, -6.6), (15, -10.9), (20, -16.5), (23.3, -21.1)]   # % en masse de NaCl, °C (tables ASHRAE)


def gel_(w):
    for (a_, ta_), (b_, tb_) in zip(BRINE_, BRINE_[1:]):
        if a_ <= w <= b_:
            return ta_ + (tb_ - ta_) * (w - a_) / (b_ - a_)
    raise ValueError(w)


for g_, t_ in FM.SEL10[1:]:
    w_ = g_ / (100 + g_) * 100
    ok(abs(t_ - gel_(w_)) <= 0.5, f"ex8 : {g_} g de sel : {t_} °C contre {gel_(w_):.1f} °C dans les tables")
ok("16$ g" in FM.FIGURES["ex10_cor"] and "16$ g" not in FM.FIGURES["en10_graphe"], "ex8 : lecture absente de l’énoncé")

# ---------------------------------------------------------------- ex9 (casserole)
egal(FM.M11_AV - FM.M11_AP, 70, 0, "ex9 : 70 g")

# ---------------------------------------------------------------- ex10 (carboglace)
egal(FM.V12_GAZ, 110, 0, "ex10 : 110 L")
egal(FM.V12_GAZ * 1000, 110000, 0, "ex10 : 110 000 cm³")
egal(FM.V12_GAZ * 1000 / FM.V12_BLOC, 846, 0, "ex10 : 846 fois")
egal(1 / 44 * 24.0, 0.55, 2, "ex10 : 0,55 L de CO2 gazeux par gramme à 20 °C")
egal(FM.M12 / 1.56, 128, 0, "ex10 : bloc de 200 g ≈ 130 cm³ (carboglace : 1,56 g/cm³)")
egal(FM.V12_BLOC ** (1 / 3), 5.1, 1, "ex10 : cube de 5,1 cm")
egal((FM.V12_GAZ * 1000) ** (1 / 3), 47.9, 1, "ex10 : cube de 48 cm")

# ---------------------------------------------------------------- données physiques
egal(1 / FM.F_GLACE, 0.917, 3, "glace : 0,917 kg/L")
egal(1 / FM.F_GLACE, 0.92, 2, "glace : environ 0,92 kg par litre")
