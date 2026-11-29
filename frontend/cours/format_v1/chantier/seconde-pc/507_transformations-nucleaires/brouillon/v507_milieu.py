TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig507", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def bilan_nuc(cote):
    return sum(c * A for c, A, Z in cote), sum(c * Z for c, A, Z in cote)


# ---------------------------------------------------------------- équations nucléaires : conservation de A et de Z
EQS = {  # nom : (avant, après) ; terme = (coefficient, A, Z)
    "cours radium 226": ([(1, 226, 88)], [(1, 222, 86), (1, 4, 2)]),
    "cours strontium 90": ([(1, 90, 38)], [(1, 90, 39), (1, 0, -1)]),
    "cours fission Ba/Kr": ([(1, 235, 92), (1, 1, 0)], [(1, 141, 56), (1, 92, 36), (3, 1, 0)]),
    "cours fusion D-D": ([(2, 2, 1)], [(1, 3, 2), (1, 1, 0)]),
    "cours et ex3, ex11 Soleil": ([(4, 1, 1)], [(1, 4, 2), (2, 0, 1)]),
    "cours carbone 14": ([(1, 14, 6)], [(1, 14, 7), (1, 0, -1)]),
    "cours tritium": ([(1, 3, 1)], [(1, 3, 2), (1, 0, -1)]),
    "ex2 (c) et ex8 D-T": ([(1, 2, 1), (1, 3, 1)], [(1, 4, 2), (1, 1, 0)]),
    "ex2 (d) et ex9 uranium 238": ([(1, 238, 92)], [(1, 234, 90), (1, 4, 2)]),
    "ex10 fluor 18": ([(1, 18, 9)], [(1, 18, 8), (1, 0, 1)]),
    "ex12 fission Ba/Kr": ([(1, 235, 92), (1, 1, 0)], [(1, 144, 56), (1, 89, 36), (3, 1, 0)]),
}
for nom, (av, ap) in EQS.items():
    ok(bilan_nuc(av) == bilan_nuc(ap), f"équation {nom} : {bilan_nuc(av)} / {bilan_nuc(ap)}")
# ex4 : particules manquantes du schéma
for reac, prod, manq in FM.EQ4:
    av = [(c, A, Z) for c, A, Z, _ in reac]
    ap = [(c, A, Z) for c, A, Z, _ in prod + [manq]]
    ok(bilan_nuc(av) == bilan_nuc(ap), f"ex4 : {reac} -> {prod} + {manq}")
ok([m[1:] for m in [e[2] for e in FM.EQ4]] == [(4, 2, "He"), (0, -1, "e"), (0, 1, "e"), (1, 0, "n")] and FM.EQ4[3][2][0] == 2, "ex4 réponses")
ok(236 - (94 + 140) == 2 and 92 - (38 + 54) == 0, "ex4 (d) deux neutrons")
ok(236 - (144 + 89) == 3, "ex12 x = 3")
# écritures présentes dans les textes
for m_ in ("{}^{226}_{88}\\text{Ra} \\rightarrow {}^{222}_{86}\\text{Rn} + {}^{4}_{2}\\text{He}",
           "{}^{90}_{38}\\text{Sr} \\rightarrow {}^{90}_{39}\\text{Y} + {}^{0}_{-1}\\text{e}",
           "{}^{141}_{56}\\text{Ba} + {}^{92}_{36}\\text{Kr} + 3\\,{}^{1}_{0}\\text{n}",
           "{}^{2}_{1}\\text{H} + {}^{2}_{1}\\text{H} \\rightarrow {}^{3}_{2}\\text{He} + {}^{1}_{0}\\text{n}",
           "4\\,{}^{1}_{1}\\text{H} \\rightarrow {}^{4}_{2}\\text{He} + 2\\,{}^{0}_{1}\\text{e}"):
    ok(m_ in COURS, f"cours : {m_}")
for m_ in ("{}^{2}_{1}\\text{H} + {}^{3}_{1}\\text{H} \\rightarrow {}^{4}_{2}\\text{He} + {}^{1}_{0}\\text{n}",
           "{}^{238}_{92}\\text{U} \\rightarrow {}^{234}_{90}\\text{Th} + {}^{4}_{2}\\text{He}",
           "{}^{18}_{9}\\text{F} \\rightarrow {}^{18}_{8}\\text{O} + {}^{0}_{1}\\text{e}",
           "{}^{144}_{56}\\text{Ba} + {}^{89}_{36}\\text{Kr} + x\\,{}^{1}_{0}\\text{n}",
           "{}^{60}_{27}\\text{Co} \\rightarrow {}^{60}_{28}\\text{Ni} + {}^{0}_{-1}\\text{e}",
           "{}^{15}_{8}\\text{O} \\rightarrow {}^{15}_{7}\\text{N} + {}^{0}_{1}\\text{e}"):
    ok(m_ in EXOS, f"exercices : {m_}")

# ---------------------------------------------------------------- noyaux dessinés : nombre exact de protons et de neutrons
for A in range(1, 20):
    for Z in range(0, A + 1):
        ok(FM.sortes(A, Z).count("p") == Z, f"répartition {A}, {Z}")
    ok(len(set((round(x, 4), round(y, 4)) for x, y in FM.positions(A, 0.2))) == A, f"positions distinctes {A}")
ATTENDU = {  # figure : (protons, neutrons), légende comprise
    "c_isotopes": (3 + 1, 3 + 1), "en1_carbone": (18 + 1, 21 + 1), "ex1_cor": (18 + 1, 21 + 1),
    "en10_fluor": (18 + 1, 19 + 1), "ex10_cor": (18 + 1, 19 + 1), "en8_iter": (4 + 1, 6 + 1), "ex8_cor": (4 + 1, 6 + 1),
    "en11_soleil": (6 + 1, 2 + 1), "ex11_cor": (6 + 1, 2 + 1), "en9_alpha": (2, 2), "ex9_cor": (2, 2),
    "c_fission": (0, 4), "en12_chaine": (0, 10), "ex12_cor": (0, 2),
}
for nom, att in ATTENDU.items():
    ok(FM.compter(FM.FIGURES[nom]) == att, f"{nom} : {FM.compter(FM.FIGURES[nom])} ≠ {att}")
ok(FM.ISO_C == [(12, 6), (13, 6), (14, 6)] and FM.ISO_F == [(18, 9), (19, 9)], "isotopes dessinés")
# gros noyaux à l’échelle des nucléons
egal(FM.rayon(235) / FM.R_NUC, 6.17, 2, "rayon de l'uranium 235 en rayons de nucléon")
for A in (235, 141, 92, 238, 234):
    ok(f"circle ({FM.rayon(A):.3f})" in FM.FIGURES["c_fission"] + FM.FIGURES["en9_alpha"], f"rayon dessiné pour A = {A}")
ok(FM.rayon(141) > FM.rayon(92) and FM.rayon(235) > FM.rayon(141), "tailles relatives des noyaux")

# ---------------------------------------------------------------- exercice 2 : classement
ok([e[2].split(" ")[0] for e in FM.ECRITURES2] == ["physique", "chimique", "nucléaire", "nucléaire"], "ex2 classement")
ok(2 + 3 == 4 + 1 == 5 and 1 + 1 == 2 + 0 and 234 + 4 == 238 and 90 + 2 == 92, "ex2 bilans")

# ---------------------------------------------------------------- exercice 5 : uranium
ok(FM.U5 == {"naturel": 0.7, "enrichi": 4.0}, "ex5 pourcentages")
egal(1000 * 0.7 / 100, 7, 0, "ex5 naturel")
egal(1000 * 4.0 / 100, 40, 0, "ex5 enrichi")
egal(40 / 7, 5.7, 1, "ex5 facteur")
ok(238 - 92 == 146 and 235 - 92 == 143, "ex5 neutrons")
for p_ in FM.U5.values():
    ok(f"rectangle ({FM.L5 - FM.L5 * p_ / 100:.3f}" in FM.FIGURES["en5_uranium"], f"ex5 barre à l'échelle {p_} %")
ok("$7$ g/kg" in FM.FIGURES["ex5_cor"] and "$40$ g/kg" in FM.FIGURES["ex5_cor"], "ex5 corrigé : masses")

# ---------------------------------------------------------------- exercice 7 : uranium et pétrole
egal(FM.M_PETROLE, 1952, 0, "ex7 masse de pétrole")
sci(FM.M_PETROLE, 2.0, 2, "ex7 2,0e3 kg")
egal(FM.M_PETROLE / FM.M_BARIL, 14.46, 2, "ex7 barils")
ok(FM.N_BARILS == 14, "ex7 14 barils dessinés")
ok(FM.FIGURES["ex7_cor"].count("fill=otInk!65,draw=otInk!85") == FM.N_BARILS, "ex7 : 14 barils dans la figure")
egal(2000 / 135, 14.8, 1, "ex7 erreur fréquente")
sci(8.2e10 * 1000 / 4.2e7, 2, 1, "ex7 rapport par kilogramme")
sci(8.2e10 / 4.2e7, 2, 1, "ex7 erreur 2e3")
sci(4.2e7 / 8.2e10, 5, 1, "ex7 quotient inverse")
sci(2.0e8 * 4.2e7, 8.4, 2, "ex7 énergie du pétrolier")
sci(8.4e15 / 8.2e10, 1.0, 2, "ex7 masse d'uranium (g)")

# ---------------------------------------------------------------- exercice 8 : ITER
m_couple = 3.34e-27 + 5.01e-27
sci(m_couple, 8.35, 3, "ex8 masse d'un couple")
N8 = 1.0e-3 / m_couple
sci(N8, 1.2, 2, "ex8 nombre de couples")
E8 = N8 * 2.8e-12
sci(E8, 3.4, 2, "ex8 énergie")
egal(E8 / 8.2e10, 4, 0, "ex8 comparaison")
sci(1e23 * 2.8e-12, 2.8, 2, "ex8 erreur fréquente")
ok(0.15 < 1 - 2.8e11 / E8 < 0.2, "ex8 : près de 20 %")

# ---------------------------------------------------------------- exercice 11 : le Soleil
N11 = 3.8e26 / 4.3e-12
sci(N11, 8.8, 2, "ex11 réactions par seconde")
sci(4 * 1.67e-27, 6.68, 3, "ex11 masse de 4 noyaux")
M11 = N11 * 4 * 1.67e-27
sci(M11, 5.9, 2, "ex11 masse par seconde")
sci(M11 / 1e3, 5.9, 2, "ex11 tonnes")
sci(M11 / 2.0e30, 3, 1, "ex11 fraction")
T11 = 0.10 * 2.0e30 / M11
sci(T11, 3.4, 2, "ex11 durée (s)")
sci(T11 / 3.15e7, 1.1, 2, "ex11 durée (ans)")

# ---------------------------------------------------------------- exercice 12 : réaction en chaîne
ok([3 ** (n - 1) for n in (1, 2, 3, 4)] == [1, 3, 9, 27] and 3 ** 9 == 19683, "ex12 étapes")
N12 = 3.9e9 / 3.2e-11
sci(N12, 1.2, 2, "ex12 fissions par seconde")
M12 = N12 * 3.90e-25
sci(M12, 4.8, 2, "ex12 masse par seconde")
egal(M12 * 86400, 4.1, 1, "ex12 masse par jour")

# ---------------------------------------------------------------- cours
sci(5.2e-13 / 1.5e-18, 3.5, 2, "cours rapport fusion / combustion")
ok(abs(5.2e-13 / 1.5e-18 - 350000) / 350000 < 0.02, "cours 350 000 fois")
ok(56 - 26 == 30, "cours fer 56")
pc = [b_ for b_ in BLOCS_PYTHON if "avant = [(235, 92), (1, 0)]" in b_][0]
ok(lance(pc) == "236 236 True\n92 92 True", "programme du cours")
ok("```console\n236 236 True\n92 92 True\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- exercice 9 (Python)
p9 = [b_ for b_ in BLOCS_PYTHON if "part = {" in b_][0]
ok(lance(p9) == "4 2 hélium", "ex9 sortie")
ok("```console\n4 2 hélium\n```" in EXOS, "ex9 console")
p9c = p9.replace("avant = [(238, 92)]", "avant = [(14, 6)]").replace("apres = [(234, 90)]", "apres = [(14, 7)]")
ok(lance(p9c) == "0 -1 électron", "ex9 carbone 14")
ok("```console\n0 -1 électron\n```" in EXOS, "ex9 console carbone")
try:
    lance(p9.replace("apres = [(234, 90)]", "apres = [(236, 92)]"))
    erreur9 = False
except KeyError:
    erreur9 = True
ok(erreur9, "ex9 : (2, 0) provoque une erreur")
ok(True, "fin")
