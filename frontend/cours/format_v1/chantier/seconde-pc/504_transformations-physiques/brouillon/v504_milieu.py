TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig504", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

LF, LV = FM.L_FUS, FM.L_VAP

# ---------------------------------------------------------------- triangle des changements d'état
NOMS_ATTENDUS = {("S", "L"): "fusion", ("L", "S"): "solidification", ("L", "G"): "vaporisation",
                 ("G", "L"): "liquéfaction", ("S", "G"): "sublimation", ("G", "S"): "condensation"}
for a, b, nom, endo in FM.CHANGEMENTS:
    ok(NOMS_ATTENDUS[(a, b)] == nom, f"changement {a}->{b} = {nom}")
    vers_gaz_ou_liquide = {"S": 0, "L": 1, "G": 2}
    ok(endo == (vers_gaz_ou_liquide[b] > vers_gaz_ou_liquide[a]), f"{nom} : endothermique si les entités s'éloignent")
inv = {(a, b): endo for a, b, _, endo in FM.CHANGEMENTS}
for (a, b), endo in inv.items():
    ok(inv[(b, a)] == (not endo), f"{a}->{b} et {b}->{a} de sens énergétiques opposés")
ok(sorted(FM.NUMEROS.values()) == [1, 2, 3, 4, 5, 6], "numéros du triangle")
ok(all(FM.NUMEROS[n] <= 3 for n in ("fusion", "vaporisation", "sublimation")), "numéros 1 à 3 = endothermiques")
lettre = {nom: l_ for (_, _, nom, _), l_ in zip(FM.CHANGEMENTS, FM.LETTRES1)}
ok(lettre == {"fusion": "A", "solidification": "B", "vaporisation": "C", "liquéfaction": "D", "sublimation": "E",
              "condensation": "F"}, "ex1 : lettres")
ok("A : fusion ; B : solidification." in EXOS and "C : vaporisation ; D : liquéfaction." in EXOS
   and "E : sublimation ; F : condensation." in EXOS, "ex1 : réponses cohérentes avec le schéma")
ok(FM.ORDRE2 == ["gaz", "solide", "liquide"], "ex2 : récipients")
ok([e for _, e in FM.SITUATIONS4] == [True, True, False, False], "ex4 : endo/exo")
ok(FM.EQ3[0].count("H_2O(g)") == 1 and "CO_2(s) \\rightarrow CO_2(g)" in FM.EQ3[1] and "H_2O(l) \\rightarrow H_2O(g)" in FM.EQ3[2], "ex3 : équations")

# ---------------------------------------------------------------- courbe de chauffage
pts = FM.points_courbe()
ok([round(q) for q, _ in pts] == [0, 42, 376, 794, 3054, 3094], "courbe : énergies cumulées")
ok([t for _, t in pts] == [-20.0, 0.0, 0.0, 100.0, 100.0, 120.0], "courbe : températures")
egal(pts[2][0] - pts[1][0], 334, 0, "palier de fusion 334 kJ")
egal(pts[4][0] - pts[3][0], 2260, 0, "palier de vaporisation 2 260 kJ")
egal((pts[4][0] - pts[3][0]) / (pts[2][0] - pts[1][0]), 6.8, 1, "palier de vaporisation presque 7 fois plus long")

# ---------------------------------------------------------------- cours
sci(1.0 * LF, 3.3, 2, "cours 1,0 kg de glace")
sci(0.250 * LV, 5.65, 3, "cours 250 g d'eau")
egal(LV / LF, 6.8, 1, "cours rapport 6,8")
sci(0.500 * 5.9e4, 3.0, 2, "cours étain")
egal(0.500 * 5.9e4 / 1000, 30, 0, "cours étain 30 kJ")
sci(1.13e5 / LV, 5.0, 2, "cours masse vaporisée")
egal(1.13e5 / LV * 1000, 50, 0, "cours 50 g")
sci(3.3e4 / 0.10, 3.3, 2, "cours mesure de L")
sci(LF / 1.0e3, 3.3, 2, "cours durée de fusion")
egal(LV / 1.0e3 / 60, 38, 0, "cours ébullition près de 38 min")
egal(1 / 0.92, 1.09, 2, "cours volume de la glace")
p_cours = [b_ for b_ in BLOCS_PYTHON if "Q_fus" in b_][0]
ok(lance(p_cours) == "0.1 33400 226000\n0.5 167000 1130000\n1.0 334000 2260000", "programme du cours")
ok("```console\n0.1 33400 226000\n0.5 167000 1130000\n1.0 334000 2260000\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercices 5 à 8
egal(FM.M5 * LF, 8350, 0, "ex5 énergie")
sci(FM.M5 * LF, 8.4, 2, "ex5 arrondi")
egal(5.0e4 / (FM.M5 * LF), 6.0, 1, "ex5 six glaçons")
egal(1 / FM.M5, 40, 0, "ex5 quarante fois moins qu'un kilogramme")
sci(FM.M6 * LV, 1.13, 3, "ex6 énergie")
egal(FM.M6 * LV / FM.P6, 565, 0, "ex6 durée (s)")
sci(FM.M6 * LV / FM.P6, 5.7, 2, "ex6 durée arrondie")
egal(FM.M6 * LV / FM.P6 / 60, 9.4, 1, "ex6 minutes")
sci(FM.P6 * 60, 1.2, 2, "ex6 énergie en une minute")
sci(FM.P6 * 60 / LV, 5.3, 2, "ex6 masse par minute")
ok(FM.COURBE7[1][1] == FM.COURBE7[2][1] == 69, "ex7 palier à 69 °C")
egal(FM.COURBE7[2][0] - FM.COURBE7[1][0], 5, 0, "ex7 durée du palier")
ok([n for n, t in FM.FUSIONS7 if t == 69] == ["acide stéarique"], "ex7 identification unique")
egal(30 * 300, 9000, 0, "ex7 énergie")
sci(9.0e3 / 0.045, 2.0, 2, "ex7 L de l'acide stéarique")
ok(abs(2.0e5 / 1.99e5 - 1) < 0.05, "ex7 valeur réaliste (199 kJ/kg)")
sci(FM.M8 * FM.L_VAP35, 7.2, 2, "ex8 énergie")
egal(FM.M8 * FM.L_VAP35 / 3600, 200, 0, "ex8 puissance")

# ---------------------------------------------------------------- exercices 9 à 12
p9 = [b_ for b_ in BLOCS_PYTHON if "vaporisation" in b_ and "for nom in L" in b_][0]
ok(lance(p9) == "fusion 167 kJ\nvaporisation 1130 kJ\n6.8", "ex9 sortie")
ok("```console\nfusion 167 kJ\nvaporisation 1130 kJ\n6.8\n```" in EXOS, "ex9 console")
ok(lance(p9.replace("m = 0.50", "m = 2.0")) == "fusion 668 kJ\nvaporisation 4520 kJ\n6.8", "ex9 avec 2,0 kg")
ok("```console\nfusion 668 kJ\nvaporisation 4520 kJ\n6.8\n```" in EXOS, "ex9 console 2,0 kg")
egal(FM.M9 * LF / 1000, 167, 0, "ex9 figure fusion")
egal(FM.M9 * LV / 1000, 1130, 0, "ex9 figure vaporisation")
sci(FM.M10 * FM.L_SUB_CO2, 1.1, 2, "ex10 énergie")
sci(FM.M10 * FM.L_SUB_CO2, 1.14, 3, "ex10 énergie intermédiaire")
egal(FM.L_SUB_CO2 / LF, 1.7, 1, "ex10 rapport")
sci(FM.M11 * LF, 6.68, 3, "ex11 énergie")
egal(FM.M11 * LF / FM.P11, 835, 0, "ex11 durée")
sci(FM.M11 * LF / FM.P11, 8.4, 2, "ex11 durée arrondie")
egal(FM.M11 * LF / FM.P11 / 60, 14, 0, "ex11 minutes")
egal(200 / 0.92, 217, 0, "ex11 volume de glace")
egal(200 / 0.92 - 200, 17, 0, "ex11 augmentation")
egal(FM.t_eb(FM.ALT12), 84, 0, "ex12 mont Blanc")
egal(FM.EBULLITION[-1][1], 71, 0, "ex12 Everest")
egal((86.7 - 80.1) / 2, 3.3, 1, "ex12 pente")
egal(86.7 - 3.3 * 0.81, 84, 0, "ex12 vérification")
sci(0.10 * 2.3e6, 2.3, 2, "ex12 énergie gaspillée")
