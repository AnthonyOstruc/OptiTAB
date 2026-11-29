TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig520", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)

Z_ = {"Li": 3, "Na": 11, "Mg": 12, "Cl": 17, "Ca": 20, "Fe": 26, "O": 8, "Cu": 29}


def electrons(sym, charge):
    return Z_[sym] - charge


# ---------------------------------------------------------------- ions dessinés : électrons recomptés
def electrons_dessines(nom):
    return [len(b) for b in re_.findall(r"((?:\\fill\[blue!70!black\][^\n]*\n)+)", FM.FIGURES[nom])]


ok([n.count("\n") for n in re_.findall(r"((?:\\fill\[blue!70!black\][^\n]*\n)+)", FM.FIGURES["c_ions"])] == [11, 10, 17, 18], "cours : électrons Na, Na+, Cl, Cl-")
for nom_ in ("en1_lithium", "ex1_cor"):
    ok([n.count("\n") for n in re_.findall(r"((?:\\fill\[blue!70!black\][^\n]*\n)+)", FM.FIGURES[nom_])] == [3, 2], f"{nom_} : 3 puis 2 électrons")
ok(FM.ION_NA == (11, 11, 10) and FM.ION_CL == (17, 17, 18) and FM.ION_LI == (3, 3, 2), "données des ions")

# ---------------------------------------------------------------- compositions d'ions
for nom_, Z, ne in FM.IONS7:
    sym = re_.match(r"([A-Z][a-z]?)", nom_).group(1)
    ch = re_.search(r"\^\{(\d?)([+-])\}", nom_)
    q = int(ch.group(1) or 1) * (1 if ch.group(2) == "+" else -1)
    ok(Z == Z_[sym] and ne == electrons(sym, q), f"ex7 : {nom_}")
    ok(f"${Z}$ protons et ${ne}$ électrons" in EXOS, f"ex7 : texte {nom_}")
egal(electrons("Mg", 2), 10, 0, "Mg2+")
egal(electrons("Fe", 3), 23, 0, "cours Fe3+")
egal(electrons("O", -2), 10, 0, "cours O2-")
egal(electrons("Cl", -1), 18, 0, "Cl-")
egal(electrons("Li", 1), 2, 0, "Li+")

# ---------------------------------------------------------------- pH
for nom_, ph_ in FM.PRODUITS:
    ok(f"{nom_} ${str(ph_).replace('.', '{,}')}$" in EXOS.replace(" : ", " ").replace("pH ", "") or str(ph_).replace(".", "{,}") in EXOS, f"ex2 : {nom_}")
ok(sorted(FM.PRODUITS, key=lambda t: t[1])[0][0] == "vinaigre", "le vinaigre est le plus acide")
ok([nom for nom, ph in FM.PRODUITS if ph > 7] == ["eau de mer", "eau de Javel"], "basiques : eau de mer, Javel")
ok([p for _, p in FM.DIL5] == [3.0, 4.0, 5.0, 6.0] and all(p < 7 for _, p in FM.DIL5), "ex5 : pH 3 → 6, toujours < 7")
ok(dict(FM.TEINTES)[3] and 3 in [p for p, _ in FM.TEINTES], "ex3 : teinte 3")
# piscine
egal(FM.PH6_MES - FM.PH6_CIBLE, 0.6, 1, "ex6 : baisse 0,6")
egal((FM.PH6_MES - FM.PH6_CIBLE) / FM.BAISSE6, 3, 0, "ex6 : 3 doses")
egal(3 * FM.DOSE6 * FM.V6 / 10, 1500, 0, "ex6 : 1 500 g")
ok(FM.PH6_MES > FM.PH6_MAX, "ex6 : hors plage")
# océans
ok(FM.OCEAN8[0] == (1850, 8.20) and FM.OCEAN8[-1] == (2025, 8.06), "ex8 : lectures")
egal(8.06 - 8.20, -0.14, 2, "ex8 : variation")
ok(all(a[1] > b[1] for a, b in zip(FM.OCEAN8, FM.OCEAN8[1:])), "ex8 : pH décroissant")
egal(10 ** 0.1, 1.26, 2, "ex8 : un quart d'ions H+ en plus pour -0,1")
# eau minérale
ok(FM.PH9 == 7.2 and [v for _, v in FM.ETIQ9] == [80, 26, 7, 12, 50], "ex9 : étiquette")
# aquarium
ok([n for n, a, b in FM.POISSONS11 if a <= FM.PH11 <= b] == ["néon", "scalaire"], "ex11 : néon et scalaire")
egal(FM.V11 / 40 * 5, 15, 0, "ex11 : 15 mL")
egal(FM.V11 * 1, 120, 0, "ex11 : 120 kg")
# déboucheur
egal(FM.RHO12 * FM.V12, 1.22, 2, "ex12 : 1,22 kg")
egal(FM.RHO12 * FM.V12 * FM.POURC12 / 100, 0.244, 3, "ex12 : 0,244 kg")
# cours
egal(electrons("Na", 1), 10, 0, "cours Na+")
ok("$2{,}6$" in COURS and "$11{,}5$" in COURS, "cours : pH du vinaigre et de l'eau de Javel")
