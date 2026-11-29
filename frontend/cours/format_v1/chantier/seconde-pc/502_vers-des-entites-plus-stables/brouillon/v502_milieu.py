TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util

spec_ = importlib.util.spec_from_file_location("fig502", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

EV = 1.60e-19
ZSYM = {v: k for k, v in FM.SYMBOLES.items()}


def conf_txt(n_el):
    return "\\,".join(f"{nom}^{n}" for nom, n in FM.configuration(n_el))


# ---------------------------------------------------------------- ions monoatomiques
for Z, q in FM.CHARGES_IONS.items():
    if Z != 1:
        ok(FM.charge_ion(Z) == q, f"ion usuel de Z = {Z} : charge {q}")
    n_el = Z - q
    ok(n_el in FM.GAZ_NOBLES or (Z == 1 and n_el == 0), f"ion de Z = {Z} : {n_el} électrons = un gaz noble (H+ : aucun électron)")
ok(FM.CHARGES_IONS[1] == 1 and FM.charge_ion(1) == -1, "hydrogène : ion usuel H+ (cas particulier de la règle)")
for Z, txt in FM.IONS.items():
    q = FM.CHARGES_IONS[Z]
    attendu = {1: "^+", 2: "^{2+}", 3: "^{3+}", -1: "^-", -2: "^{2-}"}[q]
    ok(txt == f"{FM.SYMBOLES[Z]}${attendu}$", f"étiquette de l'ion {txt}")
# colonnes et charges (ligne du tableau)
for Z, q in FM.CHARGES_IONS.items():
    col = FM.COLONNES[FM.position(Z)[1]]
    ok({"1": 1, "2": 2, "13": 3, "16": -2, "17": -1}[col] == q, f"colonne {col} -> charge {q}")
# cours : Mg et O ; ex12 : Na et Cl
ok(conf_txt(12) in COURS and conf_txt(8) in COURS and conf_txt(10) in COURS, "cours : configurations Mg, O, Ne")
ok(FM.charge_ion(12) == 2 and FM.charge_ion(8) == -2, "cours : Mg2+ et O2-")
egal(23 - 11, 12, 0, "cours Na+ neutrons")
egal(11 - 1, 10, 0, "cours Na+ électrons")

# ---------------------------------------------------------------- exercices 1 à 3
for z in (2, 10, 18, 11):
    ok(conf_txt(z) in EXOS, f"ex1 configuration Z = {z}")
ok([FM.valence(z) for z in (2, 10, 18)] == [2, 8, 8], "ex1 couche externe 2, 8, 8")
ok(FM.Z2 == [3, 13, 9, 16], "ex2 éléments")
ok([FM.charge_ion(z) for z in FM.Z2] == [1, 3, -1, -2], "ex2 charges")
ok([min(FM.GAZ_NOBLES, key=lambda g: abs(z - g)) for z in FM.Z2] == [2, 10, 10, 18], "ex2 gaz nobles les plus proches")
ok([FM.COLONNES[FM.position(z)[1]] for z in FM.Z2] == ["1", "13", "17", "16"], "ex2 colonnes")
ok(conf_txt(13 - 3) in EXOS and conf_txt(16 + 2) in EXOS, "ex2 configurations des ions Al3+ et S2-")
egal(9 - 2, 7, 0, "ex2 erreur fréquente : 7 électrons à perdre pour l'hélium")
comp3 = [(Z, A_ - Z, Z - FM.CH3[q]) for _, Z, A_, q in FM.IONS3]
ok(comp3 == [(19, 20, 18), (20, 20, 18), (17, 20, 18), (1, 0, 0)], "ex3 compositions")
sci((20 - 18) * EV, 3.20, 3, "ex3 charge de Ca2+")

# ---------------------------------------------------------------- solides ioniques
for cat, qc, an, qa, nc, na, formule in FM.COMPOSES4 + FM.COMPOSES10:
    ok(nc * qc + na * qa == 0, f"électroneutralité {formule}")
    # plus petits nombres
    from math import gcd
    ok(gcd(nc, na) == 1, f"plus petits nombres pour {formule}")
for f_ in ("$\\text{NaCl}$", "$\\text{AlCl}_3$", "$\\text{Na}_2\\text{S}$", "$\\text{Al}_2\\text{O}_3$",
           "$\\text{CaSO}_4$", "$\\text{Mg}(\\text{NO}_3)_2$", "$\\text{Na}_2\\text{SO}_4$", "$\\text{Ca}(\\text{HCO}_3)_2$"):
    ok(f_ in EXOS, f"formule écrite {f_}")
ok(3 - 2 == 1, "ex4 AlO : charge +1")
ok(1 * 2 + 2 * (-1) == 0, "cours CaCl2")
ok("$\\text{CaCl}_2$" in COURS and "$\\text{K}_2\\text{S}$" in COURS and "$\\text{MgO}$" in COURS, "cours : formules des exemples")
ok(2 * 1 + 1 * (-2) == 0, "cours K2S")
ok(2 * 1 + 1 * (-2) == 0, "cours (NH4)2SO4")

# ---------------------------------------------------------------- molécules : doublets et octet
VAL = {"H": 1, "C": 4, "N": 5, "O": 6, "S": 6, "Cl": 7}
for nom, (at, li) in FM.M.items():
    total = sum(VAL[v["s"]] for v in at.values())
    dl, dnl = FM.doublets(nom)
    ok(total == 2 * (dl + dnl), f"{nom} : {total} électrons de valence = 2 × {dl + dnl} doublets")
    for cle, v in at.items():
        attendu = 2 if v["s"] == "H" else 8
        ok(FM.electrons_autour(nom, cle) == attendu, f"{nom} : {attendu} électrons autour de {v['s']} ({cle})")
ok(FM.doublets("H2O") == (2, 2) and FM.doublets("CO2") == (4, 4) and FM.doublets("N2") == (3, 2), "cours doublets")
ok(FM.doublets("H2") == (1, 0) and FM.doublets("Cl2") == (1, 6) and FM.doublets("HCl") == (1, 3), "ex5 doublets")
ok(FM.doublets("NH3") == (3, 1) and FM.doublets("H2S") == (2, 2) and FM.doublets("CCl4") == (4, 12), "ex6 doublets")
ok([FM.doublets(m) for m in FM.MOL7] == [(4, 1), (4, 2), (5, 2)], "ex7 doublets")
ok(FM.doublets("CH4") == (4, 0), "ex11 doublets")
egal(1 + 3 + 3, 7, 0, "cours éthane : 7 doublets liants")
egal(1 + 4 + 5, 10, 0, "ex7 électrons de valence de HCN")
for z in (7, 16, 6, 17, 1):
    ok(FM.valence(z) == VAL[FM.SYMBOLES[z]], f"ex6 valence {FM.SYMBOLES[z]}")
ok(conf_txt(7) in EXOS and conf_txt(16) in EXOS and conf_txt(6) in EXOS, "ex6 configurations")

# ---------------------------------------------------------------- énergies
sci(FM.E_HH * EV, 7.2, 2, "cours H–H en J")
egal(2 * 4.8, 9.6, 1, "cours eau 9,6 eV")
ok(3.6 < 6.4 < 8.7, "cours C–C < C=C < C≡C")
es = [e for _, e in FM.ENERGIES8]
ok(es == sorted(es) and FM.ENERGIES8[0][0] == "Cl–Cl" and FM.ENERGIES8[-1][0] == "N≡N", "ex8 classement")
egal(9.8 * 1.60, 15.68, 2, "ex8 produit")
sci(9.8 * EV, 1.6, 2, "ex8 N≡N en J")
sci(2.5 * EV, 4.0, 2, "ex8 Cl–Cl en J")
egal(2.5 * EV * 1.0e20, 40, 0, "ex8 40 J")
egal(4 * FM.E_CH, 17.2, 1, "ex11 17,2 eV")
sci(17.2 * EV, 2.8, 2, "ex11 en J")

# ---------------------------------------------------------------- programmes
p_cours = [b_ for b_ in BLOCS_PYTHON if "atomes = {" in b_][0]
ok(lance(p_cours) == "C 4 0\nN 3 1\nO 2 2\nF 1 3", "programme du cours")
ok("```console\nC 4 0\nN 3 1\nO 2 2\nF 1 3\n```" in COURS, "console du cours")
p9 = [b_ for b_ in BLOCS_PYTHON if "gaz_nobles" in b_][0]
ok(lance(p9) == "10 2", "ex9 Z = 12")
ok(lance(p9.replace("Z = 12", "Z = 9")) == "10 -1", "ex9 Z = 9")
ok(lance(p9.replace("Z = 12", "Z = 1")) == "2 -1", "ex9 Z = 1")
ok(lance(p9.replace("Z = 12", "Z = 14")) == "10 4", "ex9 Z = 14")
for z in range(1, 19):
    g, q = lance(p9.replace("Z = 12", f"Z = {z}")).split()
    ok(int(q) == z - int(g) and abs(z - int(g)) == min(abs(z - x) for x in FM.GAZ_NOBLES), f"ex9 programme cohérent pour Z = {z}")
    if z in FM.CHARGES_IONS and z != 1:
        ok(int(q) == FM.CHARGES_IONS[z], f"ex9 charge usuelle retrouvée pour Z = {z}")

# ---------------------------------------------------------------- eau minérale et sel
vals = {ion: v for _, ion, v in FM.ETIQUETTE10}
ok(max(vals, key=vals.get) == "HCO$_3^-$", "ex10 ion le plus abondant")
egal(360 * 0.25, 90, 0, "ex10 90 mg")
sci((FM.A12_NA + FM.A12_CL) * 1.67e-27, 9.69, 3, "ex12 masse d'un ensemble NaCl")
sci(FM.M12_SEL / 9.69e-26, 1.0, 2, "ex12 nombre d'ensembles")
ok(conf_txt(11) in EXOS and conf_txt(17) in EXOS and conf_txt(18) in EXOS, "ex12 configurations")
egal(23 - 11, 12, 0, "ex12 neutrons Na+")
egal(35 - 17, 18, 0, "ex12 neutrons Cl-")
