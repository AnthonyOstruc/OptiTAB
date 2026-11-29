TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig501", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

MN, ME, E = 1.67e-27, 9.11e-31, 1.60e-19


def conf_txt(Z):
    """Configuration telle qu'elle est écrite dans les textes : $1s^2\\,2s^2\\,2p^4$."""
    return "\\,".join(f"{nom}^{n}" for nom, n in FM.configuration(Z))


# ---------------------------------------------------------------- outils des figures
ok(FM.configuration(18) == [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6)], "configuration de l'argon")
for Z in range(1, 19):
    ok(sum(n for _, n in FM.configuration(Z)) == Z, f"somme des électrons = Z pour Z = {Z}")
    p, j = FM.position(Z)
    col = int(FM.COLONNES[j])
    v = FM.valence(Z)
    nmax = max(int(nom[0]) for nom, _ in FM.configuration(Z))
    ok(p == nmax, f"période = couche externe pour Z = {Z}")
    if Z == 2:
        ok(col == 18 and v == 2, "hélium en colonne 18 avec 2 électrons de valence")
    elif col <= 2:
        ok(v == col, f"colonne {col} : {v} électrons de valence (Z = {Z})")
    else:
        ok(v == col - 10, f"colonne {col} : {v} électrons de valence (Z = {Z})")
ok([FM.SYMBOLES[z] for z in (1, 6, 7, 8, 11, 12, 13, 14, 17, 18)] == ["H", "C", "N", "O", "Na", "Mg", "Al", "Si", "Cl", "Ar"], "symboles")
for zs, nom in ((FM.FAMILLES["alcalins"][0], "alcalins"), (FM.FAMILLES["halogènes"][0], "halogènes"), (FM.FAMILLES["gaz nobles"][0], "gaz nobles")):
    ok(len({FM.position(z)[1] for z in zs}) == 1, f"{nom} : une seule colonne")
ok(1 not in FM.FAMILLES["alcalins"][0], "H n'est pas coloré comme un alcalin")

# noyaux dessinés : le nombre de sphères de chaque couleur est le bon
for Z, N in ((6, 6), (FM.Z1, FM.N1)) + tuple((z, n) for _, z, n in FM.NOYAUX3):
    ok(FM.compte_noyau(Z, N) == (Z, N), f"noyau dessiné {Z} p / {N} n")
ok((FM.Z1, FM.N1) == (3, 4), "ex1 : lithium 7")
ok(FM.NOYAUX3 == [("A", 6, 6), ("B", 7, 7), ("C", 6, 8), ("D", 6, 7)], "ex3 : noyaux A à D")
ok(FM.NOYAUX2 == [("O", 8, 16), ("Ca", 20, 40), ("Cl", 17, 35), ("Fe", 26, 56)], "ex2 : cartes")
ok(FM.CASES7 == {"A": 7, "B": 13, "C": 9, "D": 4}, "ex7 : cases")
ok([FM.position(z) for z in (7, 13, 9, 4)] == [(2, 4), (3, 2), (2, 6), (2, 1)], "ex7 : positions des cases")
ok([FM.COLONNES[FM.position(z)[1]] for z in (7, 13, 9, 4)] == ["15", "13", "17", "2"], "ex7 : colonnes")

# ---------------------------------------------------------------- cours
egal(MN / ME, 1833, 0, "électron 1 800 fois plus léger")
sci(11 * E, 1.76, 3, "cours charge du noyau de sodium")
egal(23 - 11, 12, 0, "cours sodium : neutrons")
sci(12 * MN, 2.00, 3, "cours masse du carbone 12")
sci(6 * ME, 5.47, 3, "cours masse des électrons du carbone")
egal(12 * MN / (6 * ME), 3666, 0, "cours rapport carbone")
ok(3500 < 12 * MN / (6 * ME) < 3750, "cours : environ 3 700")
sci(1.2e-4 / 2.00e-26, 6.0, 2, "cours mine de crayon")
sci(5.3e-11 / 8.4e-16, 6.3, 2, "cours hydrogène : rapport des rayons")
egal(1 * 6.3e4 / 1000, 63, 0, "cours : bille de 1 mm -> 63 m")
egal(1e-10 / 1e-15, 1e5, 0, "cours : 10^5")
ok("$1s^2\\,2s^2\\,2p^4$" in COURS and conf_txt(8) == "1s^2\\,2s^2\\,2p^4", "cours configuration de l'oxygène")
ok(conf_txt(11) in COURS and conf_txt(15) in COURS, "cours configurations sodium et phosphore")
ok(FM.valence(8) == 6 and FM.valence(11) == 1 and FM.valence(15) == 5, "cours électrons de valence O, Na, P")
egal(16 - 10, 6, 0, "cours colonne 16 -> 6 électrons de valence")
ok(sum(n for _, n in FM.configuration(8)) == 8 and FM.position(8) == (2, 5), "cours : période 2 colonne 16 = oxygène")
egal(35 - 17, 18, 0, "cours chlore 35")
egal(37 - 17, 20, 0, "cours chlore 37")
p_cours = [b_ for b_ in BLOCS_PYTHON if "places" in b_][0]
ok(lance(p_cours) == "1s2 2s2 2p6 3s2 3p5", "programme du cours")
ok("```console\n1s2 2s2 2p6 3s2 3p5\n```" in COURS, "console du cours")
for z in range(1, 19):
    attendu = " ".join(f"{nom}{n}" for nom, n in FM.configuration(z))
    ok(lance(p_cours.replace("Z = 17", f"Z = {z}")) == attendu, f"programme du cours pour Z = {z}")
ok(FM.valence(17) == 7, "cours chlore : 7 électrons de valence")

# ---------------------------------------------------------------- exercice 1
sci(3 * E, 4.80, 3, "ex1 charge du noyau")
ok("$^{7}_{3}\\text{Li}$" in EXOS, "ex1 écriture")

# ---------------------------------------------------------------- exercice 2
for sym, Z, A in FM.NOYAUX2:
    ok(f"$^{{{A}}}_{{{Z}}}\\text{{{sym}}}$" in EXOS, f"ex2 écriture {sym}")
ok([A - Z for _, Z, A in FM.NOYAUX2] == [8, 20, 18, 30], "ex2 neutrons")
egal(20 + 24, 44, 0, "ex2 calcium 44")

# ---------------------------------------------------------------- exercice 3
ok([z + n for _, z, n in FM.NOYAUX3] == [12, 14, 14, 13], "ex3 nombres de masse")

# ---------------------------------------------------------------- exercice 4
m4 = FM.A4 * FM.M_NUCLEON
sci(m4, 4.51, 3, "ex4 masse du noyau")
egal(27 * 1.67, 45.09, 2, "ex4 produit")
sci(FM.Z4 * FM.M_ELECTRON, 1.18, 3, "ex4 masse des électrons")
sci(m4 / (FM.Z4 * FM.M_ELECTRON), 3.8, 2, "ex4 rapport")
n4 = FM.M4_FEUILLE / 4.51e-26
sci(n4, 2.2, 2, "ex4 nombre d'atomes")
sci(1.0 / 4.51e-26, 2.2, 2, "ex4 erreur en grammes (10^25)")
ok(1.0 / 4.51e-26 > 1e25, "ex4 erreur : 10^25")
sci(2.2e22 / 3.15e7, 7.0, 2, "ex4 années")
ok(45000 < 7.0e14 / 1.4e10 < 55000, "ex4 environ 50 000 fois l'âge de l'Univers")
egal(27 - 13, 14, 0, "ex4 neutrons")

# ---------------------------------------------------------------- exercice 5
sci(FM.R5_ATOME / FM.R5_NOYAU, 2.0, 2, "ex5 rapport des rayons")
egal(2.0e4 * 5 / 1000, 100, 0, "ex5 bille de 5 mm -> 100 m")
ok(4 * MN / ME > 7000, "ex5 particule alpha des milliers de fois plus lourde qu'un électron")

# ---------------------------------------------------------------- exercice 6
for Z in FM.Z6:
    ok(conf_txt(Z) in EXOS, f"ex6 configuration Z = {Z}")
ok([FM.valence(z) for z in FM.Z6] == [4, 2, 6, 8], "ex6 électrons de valence")
egal(2 + 2 + 8 + 2 + 2, 16, 0, "ex6 erreur de l'élève : somme 16")

# ---------------------------------------------------------------- exercice 7
for z in (7, 13, 9, 4):
    ok(conf_txt(z) in EXOS, f"ex7 configuration Z = {z}")
ok([FM.valence(z) for z in (7, 13, 9, 4)] == [5, 3, 7, 2], "ex7 électrons de valence")
ok(FM.position(17)[1] == FM.position(9)[1], "ex7 fluor et chlore même colonne")

# ---------------------------------------------------------------- exercice 8
for z in (3, 11, 9, 17, 2, 10, 18):
    ok(conf_txt(z) in EXOS, f"ex8 configuration Z = {z}")
ok([FM.valence(z) for z in (3, 11, 9, 17, 2, 10, 18)] == [1, 1, 7, 7, 2, 8, 8], "ex8 électrons de valence")

# ---------------------------------------------------------------- exercice 9 (programme)
p9 = [b_ for b_ in BLOCS_PYTHON if "m_nucleon" in b_][0]
ok(lance(p9) == "34\n1.05e-25\n3982", "ex9 sortie")
ok("```console\n34\n1.05e-25\n3982\n```" in EXOS, "ex9 console")
ok(lance(p9.replace("A = 63", "A = 197").replace("Z = 29", "Z = 79")) == "118\n3.29e-25\n4571", "ex9 or")
ok("```console\n118\n3.29e-25\n4571\n```" in EXOS, "ex9 console or")
sci(29 * ME, 2.64, 3, "ex9 masse des électrons")
ok(100 / 3982 < 0.03, "ex9 moins de 0,03 %")
ok((FM.Z9, FM.A9) == (29, 63), "ex9 figure")

# ---------------------------------------------------------------- exercice 10
egal(FM.Q10 / E, 12, 0, "ex10 Z")
egal(FM.M10 / MN, 24.0, 1, "ex10 A")
sci(12 * E, 1.92, 3, "ex10 cohérence charge")
sci(24 * MN + 12 * ME, 4.01, 3, "ex10 cohérence masse")
ok(FM.SYMBOLES[12] == "Mg", "ex10 magnésium")
egal(26 - 12, 14, 0, "ex10 magnésium 26")

# ---------------------------------------------------------------- exercice 11
ok(conf_txt(14) in EXOS and conf_txt(6) in EXOS, "ex11 configurations")
ok(FM.valence(14) == 4 == FM.valence(6), "ex11 4 électrons de valence")
ok(FM.position(14) == (3, 3) and FM.COLONNES[3] == "14", "ex11 période 3 colonne 14")
sci(FM.A11 * MN, 4.68, 3, "ex11 masse d'un atome")
sci(FM.M11_PLAQUE / 4.68e-26, 4.9, 2, "ex11 nombre d'atomes")

# ---------------------------------------------------------------- exercice 12
ok(abs(sum(a for _, a in FM.ISOTOPES12) - 100) < 1e-9, "ex12 proportions : 100 %")
ok([a - FM.Z12 for a, _ in FM.ISOTOPES12] == [10, 11, 12], "ex12 neutrons")
ok(conf_txt(10) in EXOS and FM.valence(10) == 8, "ex12 configuration")
ok(FM.position(10) == (2, 7), "ex12 période 2 colonne 18")
sci(20 * MN, 3.34, 3, "ex12 masse d'un atome")
sci(FM.M12_TUBE / 3.34e-26, 6.0, 2, "ex12 nombre d'atomes")
ok(FM.ISOTOPES12[0][1] > 90, "ex12 plus de 90 % de néon 20")
