TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
from math import asin as asin_, degrees as degrees_, radians as radians_, sin as sin_

spec_ = importlib.util.spec_from_file_location("fig513", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def i2_(n1, n2, i1):
    return degrees_(asin_(n1 * sin_(radians_(i1)) / n2))


# ---------------------------------------------------------------- énoncés sans réponse
ok("[rayR]" not in FM.FIGURES["en1_miroir"] and "$r$" not in FM.FIGURES["en1_miroir"], "en1 : pas de rayon réfléchi")
ok("incident" not in FM.FIGURES["en2_vocabulaire"], "en2 : pas de noms")
ok("10^{8}" not in FM.FIGURES["en3_indices"].replace("3{,}00 \\times 10^{8}", ""), "en3 : vitesses absentes")
ok("[rayF] (0,0)" not in FM.FIGURES["en4_eau"], "en4 : pas de rayon réfracté")
ok("dfrac" not in FM.FIGURES["en5_plexi"], "en5 : indice non calculé")
ok("[rayF] (0,0)" not in FM.FIGURES["en6_eau_air"], "en6 : pas de rayon réfracté")
ok("rouge" not in FM.FIGURES["en8_prisme"], "en8 : pas de dispersion")
ok("47{,}8" not in FM.FIGURES["en9_python"], "en9 : pas de résultats")
ok("image" not in FM.FIGURES["en10_poisson"], "en10 : pas d'image")
ok("40{,}6" not in FM.FIGURES["en11_goutte"], "en11 : pas d'angles réfractés")
ok("32{,}1" not in FM.FIGURES["en12_aquarium"], "en12 : pas d'angles réfractés")

# ---------------------------------------------------------------- géométrie
for i1 in (10, 30, 50, 70):
    ok(abs(FM.refr(1.0, 1.33, i1) - i2_(1.0, 1.33, i1)) < 1e-12, f"refr cohérent ({i1})")
ok(FM.refr(1.33, 1.0, 60) is None, "pas de rayon réfracté au-delà de la limite")
# périscope : chaque miroir « \ » renvoie la lumière avec une rotation de 90°
for (x1, y1, x2, y2) in FM.MIROIRS_PERISCOPE:
    ok(x2 > x1 and y2 < y1 and abs((y1 - y2) - (x2 - x1)) < 1e-9, "périscope : miroirs « \\ » à 45°")
# prisme : le violet est plus dévié que le rouge à la sortie
_, _, _, t_r, _ = FM.trajet_prisme(700)
_, _, _, t_v, _ = FM.trajet_prisme(410)
ok(t_v[1] < t_r[1], "prisme : violet plus dévié vers la base")
ok(FM.n_flint(410) > FM.n_flint(700), "indice plus grand pour le violet")
egal(FM.n_flint(700), 1.727, 3, "indice flint rouge")
egal(FM.n_flint(410), 1.777, 3, "indice flint violet")
egal(FM.n_eau(700), 1.331, 3, "indice eau rouge")
egal(FM.n_eau(400), 1.345, 3, "indice eau violet")
# poisson : le point de la surface respecte la loi
from math import atan as atan_
a_ = degrees_(atan_((FM.XP10 - FM.POISSON10[0]) / -FM.POISSON10[1]))
b_ = degrees_(atan_((FM.OEIL10[0] - FM.XP10) / FM.OEIL10[1]))
ok(abs(1.33 * sin_(radians_(a_)) - sin_(radians_(b_))) < 1e-6, "poisson : loi respectée au point de la surface")
egal(a_, 38.8, 1, "poisson : angle dans l'eau = énoncé")
egal(b_, 56.5, 1, "poisson : angle dans l'air")

# ---------------------------------------------------------------- cours
egal(FM.I2_C, 35.2, 1, "cours air vers eau")
egal(sin_(radians_(50)) / 1.33, 0.576, 3, "cours sinus")
egal(3.00e8 / 1.36 / 1e8, 2.21, 2, "cours éthanol")
egal(1.50 * sin_(radians_(25)), 0.634, 3, "cours verre vers air sinus")
egal(i2_(1.50, 1.00, 25), 39.3, 1, "cours verre vers air")
egal(1 / 0.75, 1.33, 2, "cours indice de l'eau")
egal(sin_(30), -0.988, 3, "cours sinus de 30 radians")
egal(1.5 * sin_(radians_(30)) / 1.33, 0.564, 3, "cours verre vers eau sinus")
egal(i2_(1.5, 1.33, 30), 34.3, 1, "cours verre vers eau")
egal(sin_(radians_(45)) / sin_(radians_(27.0)), 1.56, 2, "cours indice d'un verre")
egal(i2_(1.0, 1.777, 40), 21.2, 1, "cours flint violet")
egal(i2_(1.0, 1.727, 40), 21.9, 1, "cours flint rouge")
pc = [b for b in BLOCS_PYTHON if "n1, n2 = 1.00, 1.50" in b][0]
ok(lance(pc) == "0 0.0\n30 19.5\n60 35.3", "programme du cours")
ok("```console\n0 0.0\n30 19.5\n60 35.3\n```" in COURS, "console du cours")
pts = [(sin_(radians_(i)), sin_(radians_(FM.refr(1.0, 1.33, i)))) for i in FM.I1_MES_C]
ok(all(abs(y / x - 1 / 1.33) < 1e-9 for x, y in pts), "cours : droite de pente 1/1,33")

# ---------------------------------------------------------------- exercices 1 à 4
egal(90 - FM.I_MIROIR, 55, 0, "ex1 angle avec la surface")
egal(FM.I2_2, 28.1, 1, "ex2 réfraction")
egal(sin_(radians_(45)) / 1.5, 0.471, 3, "ex2 sinus")
egal(1.5 * sin_(radians_(45)), 1.06, 2, "ex2 sinus inversé")
for n, v in ((1.33, 2.26), (1.50, 2.00), (2.42, 1.24)):
    egal(3.00e8 / n / 1e8, v, 2, f"ex3 vitesse n = {n}")
egal(3.00e8 / 2.4 / 1e8, 1.25, 2, "ex3 erreur d'arrondi")
egal(3.00e8 / 0.8 / 1e8, 3.75, 2, "ex3 indice impossible")
egal(FM.I2_4, 28.9, 1, "ex4 réfraction")
egal(sin_(radians_(40)) / 1.33, 0.483, 3, "ex4 sinus")
egal(sin_(40), 0.745, 3, "ex4 sinus de 40 radians")

# ---------------------------------------------------------------- exercices 5 à 8
egal(sin_(radians_(60)) / sin_(radians_(35.3)), 1.50, 2, "ex5 indice")
egal(sin_(radians_(35.3)), 0.578, 3, "ex5 sinus 35,3")
egal(i2_(1.0, 1.5, 30), 19.5, 1, "ex5 incidence 30°")
egal(35.3 / 2, 17.7, 1, "ex5 erreur proportionnelle")
egal(i2_(1.5, 1.0, 35.3), 60, 0, "ex5 sortie")
egal(FM.I2_6, 41.7, 1, "ex6 réfraction")
egal(i2_(1.0, 1.33, 41.7), 30, 0, "ex6 retour inverse")
egal(1.33 * sin_(radians_(45)), 0.940, 3, "ex6 incidence 45°")
egal(i2_(1.33, 1.0, 45), 70, 0, "ex6 angle presque rasant")
ok(FM.MESURES7 == [(10, 6.5), (20, 13.0), (30, 19.5), (40, 25.5), (50, 30.5), (60, 35.5), (70, 39.0)], "ex7 mesures = tableau")
egal(sin_(radians_(19.5)), 0.334, 3, "ex7 sin 19,5")
egal(sin_(radians_(70)), 0.940, 3, "ex7 sin 70")
egal(sin_(radians_(39.0)), 0.629, 3, "ex7 sin 39")
sx = sum(sin_(radians_(a)) * sin_(radians_(b)) for a, b in FM.MESURES7) / sum(sin_(radians_(a)) ** 2 for a, _ in FM.MESURES7)
ok(0.66 < sx < 0.672, f"ex7 pente des mesures ({sx:.4f})")
egal(0.60 / 0.90, 0.667, 3, "ex7 pente")
egal(1 / 0.667, 1.50, 2, "ex7 indice")
egal(6.5 / 10, 0.65, 2, "ex7 rapport des angles 1")
egal(39.0 / 70, 0.56, 2, "ex7 rapport des angles 2")
egal(i2_(1.0, 1.727, 50), 26.3, 1, "ex8 rouge")
egal(i2_(1.0, 1.777, 50), 25.5, 1, "ex8 violet")
ok(FM.N8 == {"rouge": 1.727, "violet": 1.777}, "ex8 indices = énoncé")

# ---------------------------------------------------------------- exercice 9
p9 = [b for b in BLOCS_PYTHON if "[20, 40, 60, 80]" in b][0]
ok(lance(p9) == "20 14.9\n40 28.9\n60 40.6\n80 47.8", "ex9 sortie")
p9b = p9.replace("n1, n2 = 1.00, 1.33", "n1, n2 = 1.33, 1.00").replace("[20, 40, 60, 80]", "[20, 40]")
ok(lance(p9b) == "20 27.1\n40 58.7", "ex9 indices échangés")
egal(1.33 * sin_(radians_(60)), 1.15, 2, "ex9 sinus impossible")
egal(sin_(20), 0.913, 3, "ex9 sinus de 20 radians")
egal(14.9 / 20, 0.75, 2, "ex9 rapport 1")
egal(47.8 / 80, 0.60, 2, "ex9 rapport 2")

# ---------------------------------------------------------------- exercices 10 à 12
egal(1.33 * sin_(radians_(38.8)), 0.833, 3, "ex10 sinus")
egal(i2_(1.33, 1.0, 38.8), 56.4, 1, "ex10 angle dans l air")
egal(i2_(1.0, 1.331, 60), 40.6, 1, "ex11 rouge")
egal(i2_(1.0, 1.345, 60), 40.1, 1, "ex11 violet")
egal(3e8 / 1.331 / 1e8, 2.25, 2, "ex11 vitesse rouge")
egal(3e8 / 1.345 / 1e8, 2.23, 2, "ex11 vitesse violet")
egal(i2_(1.0, 1.5, 45), 28.1, 1, "ex12 verre")
egal(i2_(1.5, 1.33, i2_(1.0, 1.5, 45)), 32.1, 1, "ex12 eau")
egal(i2_(1.0, 1.33, 45), 32.1, 1, "ex12 sans plaque")
egal(1.5 * sin_(radians_(28.1)), 0.707, 3, "ex12 n sin i verre")
egal(1.33 * sin_(radians_(32.1)), 0.707, 3, "ex12 n sin i eau")
