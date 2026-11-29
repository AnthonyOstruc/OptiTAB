TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig512", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

# ---------------------------------------------------------------- énoncés sans réponse
ok("[rayon]" not in FM.FIGURES["en1_ombre"], "en1 : pas de rayons limites dans l'énoncé")
ok("violet!12" not in FM.FIGURES["en2_rayonnements"] and "UV" not in FM.FIGURES["en2_rayonnements"], "en2 : domaines absents")
ok("lumière blanche" not in FM.FIGURES["en3_lumieres"] and "monochromatique" not in FM.FIGURES["en3_lumieres"], "en3 : pas de conclusion")
ok("500 s" not in FM.FIGURES["en4_soleil"] and "1{,}28" not in FM.FIGURES["en4_soleil"], "en4 : durées absentes")
ok("Rigel" not in FM.FIGURES["en5_etoiles"] and "K" not in FM.FIGURES["en5_etoiles"].split("tikzpicture")[1].replace("Stealth", ""), "en5 : températures absentes")
ok("mêmes raies" not in FM.FIGURES["en6_spectres"], "en6 : identification absente")
ok("10^{16}" not in FM.FIGURES["en7_proxima"], "en7 : distance en m absente")
ok("[rayon]" not in FM.FIGURES["en8_chambre"] and "image" not in FM.FIGURES["en8_chambre"], "en8 : image absente")
ok("strontium" not in FM.FIGURES["en10_feux"], "en10 : éléments absents")
ok("aller" not in FM.FIGURES["en11_laser"], "en11 : trajet absent")
ok("oxygène" not in FM.FIGURES["en12_orion"], "en12 : identification absente")

# ---------------------------------------------------------------- couleurs des spectres
ok(FM.rgb(650)[0] > 200 and FM.rgb(650)[2] == 0, "650 nm rouge")
ok(FM.rgb(532)[1] > 200 and FM.rgb(532)[0] < FM.rgb(532)[1], "532 nm vert")
ok(FM.rgb(450)[2] > 200 and FM.rgb(450)[0] == 0, "450 nm bleu")
ok(FM.rgb(589)[0] > 200 and FM.rgb(589)[1] > 150 and FM.rgb(589)[2] == 0, "589 nm jaune-orangé")
ok(FM.rgb(546)[1] > 200, "546 nm vert")
ok(abs(FM.xl(800) - FM.xl(400) - 400 * FM.K_NM) < 1e-12, "axe des nm proportionnel")

# ---------------------------------------------------------------- corps chauds (maximum des profils)
def lmax_(T):
    return max(range(150, 3000), key=lambda l: FM.planck(l, T))


ok(230 <= lmax_(12000) <= 250, f"maximum de Rigel vers 240 nm ({lmax_(12000)})")
ok(490 <= lmax_(5800) <= 510, f"maximum du Soleil vers 500 nm ({lmax_(5800)})")
ok(820 <= lmax_(3500) <= 840, f"maximum de Bételgeuse vers 830 nm ({lmax_(3500)})")
ok(lmax_(3000) > lmax_(4500) > lmax_(6000), "cours : maximum vers le bleu quand T augmente")
ok(max(range(1000, 20000, 10), key=lambda l: FM.planck(l, 310)) // 1000 == 9, "corps humain vers 9 000 nm")

# ---------------------------------------------------------------- cours
egal(4.0 * 100 / 25, 16, 0, "cours ombre")
sci(8.6 * 9.46e15, 8.1, 2, "cours Sirius")
sci(656e-9, 6.56, 3, "cours conversion 656 nm")
sci(3.6e7 / 3.00e8, 1.2, 2, "cours satellite")
sci(FM.AL_M, 9.47, 3, "année-lumière avec c = 3,00e8")
sci(299792458 * FM.AN_S, 9.46, 3, "année-lumière avec c exacte")
pc = [b for b in BLOCS_PYTHON if "Neptune" in b][0]
ok(lance(pc) == "satellite 0.12\nMars 186.67\nNeptune 15000.0", "programme du cours")
ok("```console\nsatellite 0.12\nMars 186.67\nNeptune 15000.0\n```" in COURS, "console du cours")
ok(4.5e12 / 3e8 / 3600 > 4, "Neptune : plus de 4 h")
ok(FM.RAIES_H == [410, 434, 486, 656] and FM.RAIES_NA == [589], "raies H et Na")

# ---------------------------------------------------------------- exercice 1
egal(FM.D1_OMBRE, 40, 0, "ex1 ombre")
egal(10 * 120 / 20, 60, 0, "ex1 disque rapproché")
egal(120 / 30, 4, 0, "ex1 rapport")
egal(120 - 30, 90, 0, "ex1 distance disque-écran")
# ombre/pénombre de la source étendue (source ±0,2 ; objet ±0,25 ; k = 4)
_, (ob, oh, pb, ph) = FM.ombre(0, 0, 1.5, 0.5, 6.0, etendue=True)
ok(abs(ob + 0.4) < 1e-9 and abs(oh - 0.4) < 1e-9 and abs(pb + 1.6) < 1e-9 and abs(ph - 1.6) < 1e-9, f"ex1 ombre ±0,4 et pénombre ±1,6 ({ob}, {oh}, {pb}, {ph})")

# ---------------------------------------------------------------- exercices 2 à 4
ok([l for n, l in FM.RAD2] == [365, 450, 532, 650, 940], "ex2 radiations")
sci(532e-9, 5.32, 3, "ex2 conversion")
sci(650e-9, 6.50, 3, "ex3 conversion")
ok(FM.SPECTRES3[1][2] == (615, 645) and FM.SPECTRES3[2][2] == 650, "ex3 lectures = figure")
egal(FM.D_ST / FM.C_LUM, 500, 0, "ex4 Soleil")
egal(500 // 60, 8, 0, "ex4 minutes") ; egal(500 % 60, 20, 0, "ex4 secondes")
egal(FM.D_TL / FM.C_LUM, 1.28, 2, "ex4 Lune")
egal(500 + 1.28, 501, 0, "ex4 trajet total")

# ---------------------------------------------------------------- exercices 5 à 7
ok([T for n, T, e, c in FM.ETOILES5] == [12000, 3500, 5800], "ex5 profils A, B, C")
ok(FM.INCONNU6 == FM.RAIES_HG == [405, 436, 546, 577, 579], "ex6 lampe = mercure")
ok(656 not in FM.INCONNU6 and 486 not in FM.INCONNU6, "ex6 pas d'hydrogène")
ok(588 in FM.RAIES_HE, "ex6 raie jaune de l'hélium citée")
egal(365.25 * 24 * 3600 / 1e7, 3.156, 3, "ex7 secondes par an")
sci(4.2 * 9.46e15, 3.97, 3, "ex7 Proxima")
sci(4.0e16 / 1.7e4, 2.353, 4, "ex7 durée de la sonde")
sci(4.0e16 / 1.7e4 / 3.156e7, 7.5, 2, "ex7 en années")
sci(2.353e12 / 3.156e7, 7.5, 2, "ex7 en années depuis la valeur écrite")

# ---------------------------------------------------------------- exercice 8
egal(FM.H8_IMG, 6.0, 1, "ex8 image")
egal(12 * 15 / 20, 9.0, 1, "ex8 bougie rapprochée")
egal(6.0 * 0.15 / 30, 0.030, 3, "ex8 arbre")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if "def domaine" in b][0]
ok(lance(p9) == "365 UV\n589 visible\n940 IR", "ex9 sortie")
ok(lance(p9.replace("[365, 589, 940]", "[400, 800, 656]")) == "400 visible\n800 visible\n656 visible", "ex9 bornes et 656 nm")
ok(lance("print(589 * 1e-9)") == "5.89e-07", "ex9 conversion affichée")
ok(lance("print(10e-9)") == "1e-08", "ex9 erreur 10e-9")

# ---------------------------------------------------------------- exercice 10
ok([l for n, l in FM.FEUX10] == [650, 524, 589], "ex10 feux")
sci(450e-9, 4.50, 3, "ex10 cuivre")

# ---------------------------------------------------------------- exercice 11
sci(FM.C_LUM * FM.DT11, 7.68, 3, "ex11 aller-retour")
sci(FM.D11, 3.84, 3, "ex11 distance")
sci(3.00e8 * 1.0e-10 / 2, 1.5, 2, "ex11 précision")
egal(2.25e11 / 3.00e8, 750, 0, "ex11 Mars")
egal(750 // 60, 12, 0, "ex11 minutes"); egal(750 % 60, 30, 0, "ex11 secondes")

# ---------------------------------------------------------------- exercice 12
ok(all(l in FM.RAIES12 for l in FM.RAIES_H) and [l for l in FM.RAIES12 if l not in FM.RAIES_H] == [501], "ex12 raies")
sci(1344 * 9.46e15, 1.27, 3, "ex12 distance")
egal(1.344 * 9.46, 12.7, 1, "ex12 facteur intermédiaire")
