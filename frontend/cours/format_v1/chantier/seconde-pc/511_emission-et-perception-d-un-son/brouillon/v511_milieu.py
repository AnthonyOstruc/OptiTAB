TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
from math import log10 as log10_

spec_ = importlib.util.spec_from_file_location("fig511", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- énoncés sans réponse
for nom in ("en2_diapason", "en6_signaux", "en11_caisse"):
    ok("[cote]" not in FM.FIGURES[nom], f"{nom} : aucune cote (réponse) dans l'énoncé")
ok("green!18" not in FM.FIGURES["en3_domaines"] and "infrasons" not in FM.FIGURES["en3_domaines"], "en3 : domaines absents de l'énoncé")
ok("[cote] (" in FM.FIGURES["en4_vitesse"] and "Delta t" not in FM.FIGURES["en4_vitesse"], "en4 : distance donnée, retard non affiché")
ok("green!20" not in FM.FIGURES["en7_niveaux"], "en7 : zones de danger absentes de l'énoncé")
ok("aller" not in FM.FIGURES["en8_sonar"] and "aller" not in FM.FIGURES["en10_chauvesouris"], "en8, en10 : trajets absents de l'énoncé")

# ---------------------------------------------------------------- cours
egal(FM.T_C, 2.0, 1, "cours période")
egal(FM.F_C, 500, 0, "cours fréquence")
egal(8 * 0.5, 4.0, 1, "cours 2T")
egal(1 / 2.0e-3, 500, 0, "cours 1 / T")
egal(1.70 / 5.0e-3, 340, 0, "cours vitesse mesurée")
egal(2 * 170 / 340, 1.0, 1, "cours écho de la falaise")
ok(5900 / 340 > 17 and round(1500 / 340) == 4, "cours tableau des vitesses")
egal(1 / 440 * 1000, 2.27, 2, "cours période du la")
egal(1500 * 0.060 / 2, 45, 0, "cours sondeur")
egal(340 * 0.060 / 2, 10, 0, "cours sondeur avec la vitesse de l'air")
egal(80 + 3, 83, 0, "cours deux enceintes")
egal(10 * log10_(10), 10, 0, "cours dix enceintes")
egal(8 / 2, 4, 0, "cours atelier 88 dB")
egal(88 - 20, 68, 0, "cours atelier avec protections")
pc = [b for b in BLOCS_PYTHON if "0.0025" in b][0]
ok(lance(pc) == "5.0 200\n2.5 400\n1.0 1000", "programme du cours")
ok("```console\n5.0 200\n2.5 400\n1.0 1000\n```" in COURS, "console du cours")
ok(abs(FM.xf(20) - FM.K_DEC * log10_(20)) < 1e-12 and abs(FM.xf(2e4) - FM.K_DEC * log10_(2e4)) < 1e-12, "cours : échelle logarithmique")
for nom, f in (("(a) diapason", 440), ("(c) flûte", 880)):
    ok(f"{nom}\\\\${f}$ Hz" in FM.FIGURES["c_hauteur_timbre"], f"cours : légende {nom}")

# ---------------------------------------------------------------- exercice 2
egal(FM.T2_DIV * 2, 9.1, 1, "ex2 deux périodes en divisions")
egal(9.1 * 0.5, 4.55, 2, "ex2 2T")
egal(4.55 / 2, 2.275, 3, "ex2 T")
egal(1 / 2.275e-3, 440, 0, "ex2 fréquence")
egal(FM.A2_DIV * FM.SENS2, 1.5, 1, "ex2 amplitude")
egal(1 / 880 * 1000, 1.14, 2, "ex2 période 880 Hz")
egal(10 * 0.5 / 1.136, 4.4, 1, "ex2 périodes visibles à 880 Hz")
egal(10 * 0.5 / 2.27, 2.2, 1, "ex2 périodes visibles à 440 Hz")

# ---------------------------------------------------------------- exercice 3
sci(1 / 2e6, 5, 1, "ex3 période échographie")
ok([f for f, n, r in FM.SOURCES3] == [5, 440, 2.5e4, 2e6], "ex3 sources = énoncé")

# ---------------------------------------------------------------- exercice 4
egal(FM.V4, 340, 0, "ex4 vitesse")
egal(FM.T_B4 - FM.T_A4, 3.0, 1, "ex4 retard sur la figure")
egal(2.04 / 340 * 1000, 6.0, 1, "ex4 distance doublée")
egal(1.02 / 1500 * 1000, 0.68, 2, "ex4 dans l'eau")
egal(0.1 / 3.0 * 100, 3, 0, "ex4 erreur relative 1")
egal(0.1 / 6.0 * 100, 1.7, 1, "ex4 erreur relative 2")

# ---------------------------------------------------------------- exercice 5
egal(FM.D5, 2040, 0, "ex5 distance")
sci(2040 / 3.00e8, 6.8, 2, "ex5 trajet de la lumière")
egal(6.0 / 3, 2.0, 1, "ex5 règle des guides")
egal(1000 / 3, 333, 0, "ex5 un tiers de km")
egal(340 * 3.0, 1020, 0, "ex5 orage plus proche")

# ---------------------------------------------------------------- exercice 6
egal(3 * 1000 / FM.F6["A"] / FM.BASE6, 7.7, 1, "ex6 3 périodes de A sur la figure")
egal(6 * 1000 / FM.F6["C"] / FM.BASE6, 7.7, 1, "ex6 6 périodes de C sur la figure")
egal(7.7 / 3, 2.57, 2, "ex6 T_A")
egal(round(1 / (7.7 / 3 * 1e-3), -1), 390, 0, "ex6 f_A")
egal(7.7 / 6, 1.28, 2, "ex6 T_C")
egal(round(1 / (7.7 / 6 * 1e-3), -1), 780, 0, "ex6 f_C")

# ---------------------------------------------------------------- exercice 7
ok([v for v, n in FM.NIV7] == [40, 70, 80, 91, 106, 120], "ex7 niveaux = énoncé")
ok(all(d == 480 / 2 ** k for k, (L, d) in enumerate(FM.DUREES7)) and [L for L, d in FM.DUREES7] == [85, 88, 91, 94, 97, 100], "ex7 durées")
egal(480 / 2 ** ((91 - 85) // 3) / 60, 2, 0, "ex7 tondeuse")
egal(480 / 2 ** ((106 - 85) // 3), 3.75, 2, "ex7 concert")
egal(106 - 20, 86, 0, "ex7 bouchons")
egal(480 / 2 ** ((94 - 85) // 3) / 60, 1, 0, "ex7 deux tondeuses")

# ---------------------------------------------------------------- exercice 8
sci(1 / 50e3, 2.0, 2, "ex8 période")
egal(1500 * 0.40, 600, 0, "ex8 aller-retour")
egal(FM.V_EAU * FM.DT_ECHO8 / 2, 300, 0, "ex8 profondeur")
egal(FM.PROF8, 300, 0, "ex8 profondeur de la figure")
egal(1500 * 0.12 / 2, 90, 0, "ex8 poissons")
egal(FM.PROF8 * FM.DT_BANC8 / FM.DT_ECHO8, 90, 0, "ex8 poissons sur la figure")
egal(340 * 0.40 / 2, 68, 0, "ex8 erreur de vitesse")
egal(1500 / 340, 4.4, 1, "ex8 rapport des vitesses")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if '"sol": 392' in b][0]
ok(lance(p9) == "do 3.82\nmi 3.03\nsol 2.55\nla 2.27", "ex9 sortie")
p9b = p9.rstrip("\n") + "\n    print(nom, 2 * notes[nom])\n"
ok(lance(p9b).split("\n")[-1] == "la 880", "ex9 ligne ajoutée")
ok(FM.NOTES9 == {"do": 262, "mi": 330, "sol": 392, "la": 440}, "ex9 notes de la figure")
egal(1 / (2 * 440) * 1e6, 1136, 0, "ex9 demi-période")

# ---------------------------------------------------------------- exercice 10
egal(FM.D10, 2.04, 2, "ex10 distance")
egal(340 * 0.050 / 2, 8.5, 1, "ex10 portée")
egal(340 * 0.050, 17, 0, "ex10 portée sans diviser")
egal(2 * 1.02 / 340 * 1000, 6.0, 1, "ex10 insecte plus proche")
egal(FM.PERIODE_CRIS10 * 1000, 50, 0, "ex10 cri suivant")

# ---------------------------------------------------------------- exercice 11
egal(2 * FM.T11_DIV, 7.8, 1, "ex11 deux périodes sur la figure")
egal(1 / 3.9e-3, 256, 0, "ex11 fréquence")
egal(FM.A11_SEUL * FM.SENS11, 0.20, 2, "ex11 amplitude sans caisse")
egal(FM.A11_CAISSE * FM.SENS11, 0.50, 2, "ex11 amplitude avec caisse")
egal(2.0 / 4000 * 1000, 0.50, 2, "ex11 bois")
egal(2.0 / 340 * 1000, 5.9, 1, "ex11 air")

# ---------------------------------------------------------------- exercice 12
egal(FM.DT12, 0.50, 2, "ex12 décalage")
egal(480 / 2 ** ((97 - 85) // 3), 30, 0, "ex12 à 97 dB")
egal(480 / 2 ** ((103 - 85) // 3), 7.5, 1, "ex12 près de la scène")
egal(FM.NIV12_LOIN - FM.BOUCHONS12, 77, 0, "ex12 bouchons")
